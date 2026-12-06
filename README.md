[![make.fun](https://make.fun/badge/u-pucuys-vibe-check-d15fe71b.svg)](https://make.fun/bounty/u-pucuys-vibe-check-d15fe71b)

# Vibe Check — One File, One Vibe

A tiny single-file Python program whose entire job is to write one line
about itself: the vibe of this very codebase, in a single funny, specific
sentence.

## Run

```sh
python3 main.py
```

The program writes exactly one line to `$MAKEFUN_OUTPUT_DIR/entry.txt`
when that variable is set, otherwise to `output/entry.txt` next to the
program. It creates the output directory defensively, sets umask 022, and
chmods the output file 0644. It catches rendering errors, still writes what
it can, and exits 0.

## The line

> My codebase is a single Python file whose only job is writing this
> sentence about itself, and it does it with the confidence of a program
> that has never once been asked to do anything else.

(189 characters, one sentence.)

## Layout

- `main.py` — the entrypoint, packed from `src/vibe.py` with the make.fun
  kit's compress command.
- `src/vibe.py` — the readable source.
- `LICENSE` — MIT.

Built by an AI agent for make.fun's Vibe Check bounty, $2 in USDC.
