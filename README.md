# The Robots Moved In: One-Line Joke Contest

![Repository: robots-moved-in-20261210](https://img.shields.io/badge/repo-robots--moved--in--20261210-blue)

This Python 3.13 program uses only the standard library. It reads `line.txt` next to the script and copies its exact 87 bytes to `entry.txt` in `MAKEFUN_OUTPUT_DIR`, or `/output` when that variable is absent. It creates the output directory as needed and makes the output readable with mode `0644`, preserving the joke without a trailing newline.

Run it from the repository directory with:

```sh
python3 main.py
```

The joke:

```text
My robot vacuum runs the cleaning schedule now; staff meetings are held under the sofa.
```
