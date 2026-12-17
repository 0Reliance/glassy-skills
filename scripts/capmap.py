"""Build capabilities.json from a glassy checkout: every MCP tool, what it does, where it works, its parameters.

Usage: python3 scripts/capmap.py <path to glassy checkout> > capabilities.json
"""
import glob, json, os, re, subprocess, sys

root = sys.argv[1]
idx = open(f'{root}/server/mcp/index.js').read()
st = idx.index('CLOUD_GATED_TOOL_NAMES = Object.freeze([')
gated = set(re.findall(r"'(glassy_[a-z_]+)'", idx[st:idx.index('])', st)]))
vault = {'glassy_vault_read', 'glassy_vault_append', 'glassy_obsidian_proxy', 'glassy_obsidian_query'}
note_types = json.load(open(f'{root}/shared/noteTypes.json'))['NOTE_TYPES']


def js_string(src, start):
    """Read a JS string expression ('a' + 'b' + "c" + `d`) starting at src[start]; return its text."""
    out, i = [], start
    while True:
        while i < len(src) and src[i] in ' \n\t+(': i += 1
        if i >= len(src) or src[i] not in "'\"`": break
        q = src[i]; i += 1; buf = []
        while i < len(src) and src[i] != q:
            if src[i] == '\\' and i + 1 < len(src):
                nxt = src[i + 1]
                if nxt == 'u' and re.match(r'[0-9a-fA-F]{4}', src[i + 2:i + 6]):
                    buf.append(chr(int(src[i + 2:i + 6], 16))); i += 6; continue
                buf.append({'n': '\n', 't': '\t'}.get(nxt, nxt)); i += 2; continue
            buf.append(src[i]); i += 1
        out.append(''.join(buf)); i += 1
        j = i
        while j < len(src) and src[j] in ' \n\t': j += 1
        if j >= len(src) or src[j] != '+': break
        i = j
    return ''.join(out)


def params_of(s):
    so = s.find('schema = z.object(')
    if so < 0: return []
    body = s[so:]
    allk = list(re.finditer(r"^( +)([a-zA-Z_]+):\s*(?:completable\()?z\.(\w+)\(", body, re.M))
    if not allk: return []
    top = min(len(k.group(1)) for k in allk)
    keys = [k for k in allk if len(k.group(1)) == top]
    out = []
    for i, pm in enumerate(keys):
        _, key, kind = pm.groups()
        end = keys[i + 1].start() if i + 1 < len(keys) else pm.end() + 3000
        seg = body[pm.end():end]
        item = {'name': key, 'type': kind,
                'required': not ('.optional()' in seg or '.default(' in seg)}
        if kind == 'enum':
            m = re.match(r"\[([^\]]*)\]", seg)
            if m: item['values'] = [v.strip(" '\"\n") for v in m.group(1).split(',') if v.strip()]
            elif 'NOTE_TYPES' in seg: item['values'] = note_types
        d = re.search(r"\.describe\(", seg)
        if d: item['about'] = js_string(seg, d.end())
        out.append(item)
    return out


def constants():
    """Named values the tool texts interpolate (`${REACH_NOTE}`, `${MAX_PER_WINDOW}`), so the
    descriptions agents read here carry the words and numbers, not the placeholders."""
    vals = {}
    policy = json.load(open(f'{root}/shared/agentPolicy.json'))
    files = glob.glob(f'{root}/server/mcp/**/*.mjs', recursive=True) + glob.glob(f'{root}/server/mcp/*.js') \
        + glob.glob(f'{root}/server/utils/noteTags.js')
    for f in files:
        src = open(f).read()
        for m in re.finditer(r"(?:export\s+)?const\s+([A-Z][A-Z0-9_]+)\s*=\s*", src):
            rest = src[m.end():]
            num = re.match(r"(\d+)\b", rest)
            if num:
                vals.setdefault(m.group(1), num.group(1)); continue
            if rest[:1] in "'\"`":
                vals.setdefault(m.group(1), js_string(src, m.end())); continue
            shared = re.match(r"(\w+)\.(\w+)\b(?!\.)", rest)
            if shared and os.path.exists(f'{root}/shared/{shared.group(1)}.json'):
                v = json.load(open(f'{root}/shared/{shared.group(1)}.json')).get(shared.group(2))
                if isinstance(v, (int, float, str)): vals.setdefault(m.group(1), str(v)); continue
            pol = re.match(r"agentPolicyRows\.(\w+)\.(\w+)", rest)
            if pol:
                rows = policy.get('rows', policy)
                v = rows.get(pol.group(1), {}).get(pol.group(2))
                if v is not None: vals.setdefault(m.group(1), str(v))
    return vals


CONST = None


def fill(text):
    global CONST
    if CONST is None: CONST = constants()
    def sub(m):
        name = m.group(1).split('.')[-1]
        if name in CONST: return CONST[name]
        print(f'capmap: left unresolved: ${{{m.group(1)}}}', file=sys.stderr)
        return m.group(0)
    return re.sub(r"\$\{([A-Za-z_][\w.]*)\}", sub, text)


tools, seen = [], set()
for f in sorted(glob.glob(f'{root}/server/mcp/tools/*.mjs')):
    s = open(f).read()
    for m in re.finditer(r"name:\s*'(glassy_[a-z_]+)'", s):
        name = m.group(1)
        if name in seen: continue
        seen.add(name)
        d = re.search(r"description:\s*", s[m.end():m.end() + 8000])
        desc = js_string(s, m.end() + d.end()) if d else ''
        tools.append({
            'tool': name, 'file': f.split('/')[-1],
            'where': 'self-host only' if name in gated else ('needs a connected Obsidian vault' if name in vault else 'cloud and self-host'),
            'description': fill(desc), 'params': [dict(p, about=fill(p['about'])) if 'about' in p else p for p in params_of(s)]})

try:
    ver = subprocess.run(['git', '-C', root, 'describe', '--tags', '--match', 'v*', '--always'], capture_output=True, text=True).stdout.strip()
except Exception:
    ver = 'unknown'
print(json.dumps({
    'schema': 'glassy-skills.capabilities/v1',
    'glassy_version_read': ver,
    'read_from': 'glassy server/mcp/tools/*.mjs and server/mcp/index.js (CLOUD_GATED_TOOL_NAMES)',
    'how_to_regenerate': 'python3 scripts/capmap.py <path to a glassy checkout> > capabilities.json',
    'notes': [
        'Our cloud serves 42 tools; the 13 marked self-host only are refused there with a message naming where they work.',
        'The four Obsidian tools are served everywhere but need a connected Obsidian vault, which in practice means a Glassy you run.',
        'A board is a canvas note (type "canvas") holding one self-contained HTML page; see the glassy_note_create description.',
    ],
    'count': len(tools), 'tools': tools}, indent=2, ensure_ascii=False))
