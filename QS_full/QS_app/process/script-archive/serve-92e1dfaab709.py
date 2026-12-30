"""Serve Questionnaire Atlas and its parent source evidence on localhost."""

import argparse
import functools
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--port", type=int, default=8765)
    args = parser.parse_args()
    root = Path(__file__).resolve().parent.parent
    handler = functools.partial(SimpleHTTPRequestHandler, directory=str(root))
    with ThreadingHTTPServer(("127.0.0.1", args.port), handler) as server:
        print(
            f"Questionnaire Atlas is ready at http://127.0.0.1:{args.port}/QS_app/",
            flush=True,
        )
        server.serve_forever()


if __name__ == "__main__":
    main()
