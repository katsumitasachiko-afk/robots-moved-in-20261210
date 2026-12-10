# Validation

All checks passed. Tests used `python3` 3.12.3 in this environment; Python 3.13 was not installed.

Commands run from `/home/hatch/workspace/makefun/robots-moved-in-20261210`:

```sh
MAKEFUN_OUTPUT_DIR="/home/hatch/workspace/makefun/robots-moved-in-20261210/.validation-output-a" python3 repo/main.py
MAKEFUN_OUTPUT_DIR="/home/hatch/workspace/makefun/robots-moved-in-20261210/.validation-output-b" python3 repo/main.py
wc -c repo/line.txt .validation-output-a/entry.txt .validation-output-b/entry.txt
cmp repo/line.txt .validation-output-a/entry.txt
cmp .validation-output-a/entry.txt .validation-output-b/entry.txt
```

Results:

- `repo/line.txt`: **87 bytes**, with no trailing newline.
- First `entry.txt`: **87 bytes**; `cmp` against `repo/line.txt` succeeded.
- Second `entry.txt`: **87 bytes**; `cmp` against the first output succeeded, confirming deterministic output.
- The output contains no CR or LF bytes and therefore is a single line without a terminating newline.
- Output mode: **0644**.
- The exact joke bytes and `owner.json` contents were also checked successfully.

The two temporary output directories were removed after validation.
