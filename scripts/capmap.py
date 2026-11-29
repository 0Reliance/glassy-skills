import re,json,glob,sys
root=sys.argv[1]
idx=open(f'{root}/server/mcp/index.js').read()
st=idx.index('CLOUD_GATED_TOOL_NAMES = Object.freeze([')
gated=re.findall(r"'(glassy_[a-z_]+)'",idx[st:idx.index('])',st)])
vault=['glassy_vault_read','glassy_vault_append','glassy_obsidian_proxy','glassy_obsidian_query']
tools=[]
for f in sorted(glob.glob(f'{root}/server/mcp/tools/*.mjs')):
    s=open(f).read()
    for m in re.finditer(r"name:\s*'(glassy_[a-z_]+)'",s):
        name=m.group(1)
        d=re.search(r"description:\s*(['\"`])((?:(?!\1)[^\\]|\\.)*)\1",s[m.end():m.end()+6000])
        desc=d.group(2).replace("\\'","'") if d else ''
        first=re.split(r'(?<=[.!?])\s',desc,maxsplit=1)[0]
        tools.append({'tool':name,'file':f.split('/')[-1],'does':first,
          'where':'self-host only' if name in gated else ('self-host with Obsidian connected' if name in vault else 'cloud and self-host')})
seen=set();out=[]
for t in tools:
    if t['tool'] in seen: continue
    seen.add(t['tool']);out.append(t)
print(json.dumps({'schema':'glassy-skills.capabilities/v1','read_from':'glassy server/mcp (tools/*.mjs, index.js CLOUD_GATED_TOOL_NAMES)','count':len(out),'tools':out},indent=2))
