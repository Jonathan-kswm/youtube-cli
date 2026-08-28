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

## Install on PATH

To run `ytdown` from anywhere while still developing it, install it as an
editable uv tool:

```
uv tool install --editable .
uv tool update-shell   # one-time: adds ~/.local/bin to your shell profile
```

Because the install is editable, the `ytdown` command points at the working-tree
source. Plain code edits are picked up automatically with no reinstall.

Re-run `uv tool install --editable . --reinstall` only when something structural
changes:

- dependencies are added or bumped in `pyproject.toml`
- the entry point in `[project.scripts]` is renamed or retargeted
- the required Python version changes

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
