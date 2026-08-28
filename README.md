# youtube-cli

Download a YouTube video as mp4.

```
ytdown "https://www.youtube.com/watch?v=VIDEO_ID"
```

## Setup

```
git clone <repo> && cd youtube-cli
uv sync
```

`ffmpeg` and a JavaScript runtime (Node) are pulled in as wheels, so no system
installs are needed.

## Unquoted URLs (zsh)

zsh treats the `?` in a watch URL as a glob and aborts before `ytdown` runs. Add
this to `~/.zshrc`:

```sh
alias ytdown='noglob ytdown'
```

Then single-video URLs work without quotes:

```
ytdown https://www.youtube.com/watch?v=VIDEO_ID
ytdown https://youtu.be/VIDEO_ID
```

URLs containing `&` (playlist / index params) must still be quoted — `&` is a
shell operator, not something the tool can control.

## Tests

```
uv run pytest
```
