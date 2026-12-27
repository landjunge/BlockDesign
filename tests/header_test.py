"""Check the real editor response with a temporary module identity."""
from http.server import ThreadingHTTPServer
from pathlib import Path
import sys
import threading
from types import SimpleNamespace
import unittest
from urllib.request import urlopen

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from server import Handler


class ProductHeader(unittest.TestCase):
    def test_module_version_is_escaped_in_both_entry_points(self):
        with ThreadingHTTPServer(("127.0.0.1", 0), Handler) as server:
            server.host = SimpleNamespace(manifest=SimpleNamespace(version="7.8.9<test>"))
            worker = threading.Thread(target=server.serve_forever)
            worker.start()
            try:
                for path in ("/", "/index.html"):
                    with urlopen(f"http://127.0.0.1:{server.server_port}{path}", timeout=5) as response:
                        page = response.read().decode()
                    self.assertIn('<span class="family-version">v7.8.9&lt;test&gt;</span>', page)
                    self.assertNotIn("7.8.9", page.split("</title>")[0])
                del server.host
                with urlopen(f"http://127.0.0.1:{server.server_port}/", timeout=5) as response:
                    import json
                    version = json.loads((Path(__file__).resolve().parents[1] / "module.json").read_text())["version"]
                    self.assertIn(f'<span class="family-version">v{version}</span>', response.read().decode())
            finally:
                server.shutdown()
                worker.join()


if __name__ == "__main__":
    unittest.main()
