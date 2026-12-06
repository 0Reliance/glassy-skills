# Where a self-hosted Glassy gets the words for voice notes

**For:** you run your own Glassy and want recordings, including long ones from a phone or tablet, to come back with their words.

**You end with:** every recording in the Voice studio and in Listen notes with its transcript and timed lines, made by AI you chose.

Glassy keeps every recording whatever happens. Before a recording starts, the recorder says where its words will come from ("Transcribes with: …"). It picks the first of these that is set up:

| Order | Where the words are made | What you do | Good for |
|---|---|---|---|
| 1 | A key a person saved (OpenAI or Gemini) | Settings → Workspace → API keys | Anyone with a key; best accuracy for little effort |
| 2 | Your own Whisper server (this folder) | Run it, then point Glassy at it | A backup, or Whisper with no key and no cloud |
| 3 | Your Ollama, with a model that hears audio | Pull one such model in Ollama (for example Gemma 4 E2B) | Self-hosts that already run Ollama: no key, nothing new to run |
| 4 | Whisper in the browser | Settings → Local AI Models | A computer only; short recordings |

Phones and tablets use 1–3: they upload the recording and your Glassy makes the words. A long recording is saved first and transcribed in parts of about five minutes; its card says "Words on the way…" until they arrive. With nothing set up, the recording is still kept, and **Transcribe** in the Voice studio makes its words once you set one of these up.

## The natural choice: your Ollama

If your Glassy already uses Ollama, pull a model that hears audio on the machine that runs Ollama. Glassy finds it by itself; to pin one, set `OLLAMA_TRANSCRIPTION_MODEL` in your Glassy's settings file. It needs a recent Ollama, one that can transcribe. Check the recorder's line: it should say "your own server (Ollama)".

## The optional Whisper server

`compose.yml` here runs [Speaches](https://github.com/speaches-ai/speaches), an open-source server that answers the same way OpenAI's transcription service does, on your own machine. The steps are in the file's comments. It listens only on the machine it runs on and has no sign-in, so keep it that way: don't open its port to your network or the internet.

Glassy tries it before Ollama. A key a person saved still comes first, because a person's own choice wins.

**Private by default:** recordings can hold anything said aloud. With a key, the audio goes to that company to be transcribed; with your Ollama or your own Whisper server it never leaves machines you run. Never put passwords, ID numbers, or full card or account numbers in a recording; for a reference that works like an account number, say the last four digits at most.

**Works with:** a Glassy you run. On our cloud, words come from your own key or Glassy AI you bought; there is no server to set up.

**Without AI:** record anyway. The audio is kept and plays back; type the words yourself when you edit the recording.

**After a week:** open the Voice studio. Recent recordings, short and long, show their transcript; none still says "Words on the way…".
