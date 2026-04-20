from __future__ import annotations

import argparse
import os
from pathlib import Path


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Run the Crater Explorer FastAPI app (backend + UI)."
    )
    parser.add_argument(
        "--variant",
        choices=["server", "moonshot"],
        default="server",
        help="Which app variant to run (default: server).",
    )
    parser.add_argument("--host", default="127.0.0.1", help="Bind host.")
    parser.add_argument("--port", type=int, default=8000, help="Bind port.")
    parser.add_argument(
        "--reload",
        action="store_true",
        help="Enable auto-reload (dev only).",
    )
    args = parser.parse_args()

    repo_root = Path(__file__).resolve().parent
    os.chdir(repo_root)

    app_import = "server.main:app" if args.variant == "server" else "Moonshot.main:app"

    import uvicorn

    uvicorn.run(app_import, host=args.host, port=args.port, reload=args.reload)


if __name__ == "__main__":
    main()

