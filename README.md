# moodplayer

tell it how you feel. it finds something to listen to.

## how it works

you pass a mood as an argument → groq figures out what to search for → yt-dlp finds it on soundcloud → mpv plays it.

```
python main.py "tired and it's 3am"
```

## stack

- **groq** (llama-3.3-70b-versatile) — mood → search query
- **yt-dlp** — soundcloud scraping, no api needed
- **mpv** — playback

## setup

**dependencies:**

```bash
uv add groq yt-dlp python-dotenv
```

mpv via your package manager:

```bash
yay -S mpv
```

**api key:**

get a free groq key at [console.groq.com](https://console.groq.com), then:

```bash
echo "GROQ_API_KEY=your_key_here" > .env
```

## usage

```bash
python main.py "anxious and can't sleep"
python main.py "happy it's friday"
python main.py "need to focus"
```
