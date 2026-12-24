import runpy
import threading
import urllib.request
from functools import partial
from http.server import ThreadingHTTPServer
from pathlib import Path

from packer.server import CorsHandler

REPO = Path(__file__).resolve().parents[1]
BRAND = REPO / "site" / "brand"


def test_committed_copies_match_the_masters():
    # site/ is not a package, so the generator is loaded by path
    copies = runpy.run_path(str(BRAND / "make_copies.py"))["copies"]()
    assert len(copies) == 4
    for filename, data in copies.items():
        assert b"currentColor" not in data
        assert (BRAND / filename).read_bytes() == data, f"{filename}: run python site/brand/make_copies.py"


def test_site_serves_the_svgs():
    server = ThreadingHTTPServer(("127.0.0.1", 0), partial(CorsHandler, directory=str(REPO)))
    thread = threading.Thread(target=server.serve_forever)
    thread.start()
    try:
        url = f"http://127.0.0.1:{server.server_address[1]}/site/brand/strudel-pack-favicon.svg"
        with urllib.request.urlopen(url, timeout=5) as response:
            assert response.status == 200
            assert response.headers["Content-Type"] == "image/svg+xml"
            assert response.read() == (BRAND / "strudel-pack-favicon.svg").read_bytes()
    finally:
        server.shutdown()
        server.server_close()
        thread.join()
