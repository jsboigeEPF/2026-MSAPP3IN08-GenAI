"""Point d'entrée unique : `python -m injlab <serve|campaign>`."""
from __future__ import annotations

import sys


def main(argv: list[str] | None = None) -> int:
    argv = list(sys.argv[1:] if argv is None else argv)
    command = argv[0] if argv else "serve"
    rest = argv[1:]

    if command == "serve":
        from .server import main as serve_main

        sys.argv = ["injlab serve", *rest]
        return serve_main()
    if command == "campaign":
        from .campaign import main as campaign_main

        sys.argv = ["injlab campaign", *rest]
        return campaign_main()

    print(__doc__)
    print("commandes : serve | campaign")
    return 2


if __name__ == "__main__":  # pragma: no cover
    raise SystemExit(main())
