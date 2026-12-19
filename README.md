# SHA-256 File Integrity Monitor

Create a directory manifest and identify added, removed or modified files using SHA-256.

## Quick start

Use Python 3.12 or later. This project uses only the Python standard library. These examples use the Windows Python launcher. On Linux and macOS, replace `py` with `python3`.

```powershell
git clone https://github.com/yaswantpandey/sha256-file-integrity.git
cd sha256-file-integrity
py main.py create example baseline.json
py main.py verify example baseline.json
```

The first command records the bundled `example` folder. The second should return three empty lists. Edit `example/note.txt` and repeat verification to see the file listed under `changed`.

## Working with the results

Keep the baseline separate from the files and protect it against changes. Creation refuses to overwrite a manifest. Verification exits with code 1 for changes or errors. Symbolic links and junctions are skipped.

## Tests

Run the tests from the repository root.

```powershell
py -B -m unittest discover -v
```
