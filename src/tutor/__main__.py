"""Allow `python -m tutor ...` as an alternative to the `tutor` script."""

from .cli import main

if __name__ == "__main__":
    raise SystemExit(main())
