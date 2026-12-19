"""Create and verify a directory manifest of SHA-256 file hashes."""
import argparse
import hashlib
import json
from pathlib import Path


def digest(path):
    h = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            h.update(block)
    return h.hexdigest()


def snapshot(folder, manifest):
    if not folder.is_dir():
        raise ValueError("Expected a directory.")
    result = {}
    for path in sorted(folder.iterdir()):
        if path.is_symlink() or getattr(path, "is_junction", lambda: False)():
            continue
        if path.is_dir():
            for name, value in snapshot(path, manifest).items():
                result[f"{path.name}/{name}"] = value
        elif path.is_file() and path.resolve() != manifest.resolve():
            result[path.name] = digest(path)
    return result


def compare(old, new):
    if not isinstance(old, dict):
        raise ValueError("Expected a JSON manifest.")
    return dict(added=sorted(new.keys() - old.keys()), removed=sorted(old.keys() - new.keys()),
                changed=sorted(k for k in new.keys() & old.keys() if old[k] != new[k]))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=["create", "verify"])
    parser.add_argument("folder", type=Path)
    parser.add_argument("manifest", type=Path)
    args = parser.parse_args()
    current = snapshot(args.folder, args.manifest)
    if args.action == "create":
        with args.manifest.open("x", encoding="utf-8") as stream:
            json.dump(current, stream, indent=2)
        print(f"Recorded {len(current)} files.")
    else:
        changes = compare(json.loads(args.manifest.read_text(encoding="utf-8-sig")), current)
        print(json.dumps(changes, indent=2))
        if any(changes.values()):
            raise SystemExit(1)


if __name__ == "__main__":
    try:
        main()
    except (ValueError, OSError) as error:
        raise SystemExit(f"Error: {error}") from None
    except (EOFError, KeyboardInterrupt):
        raise SystemExit("Cancelled.") from None
