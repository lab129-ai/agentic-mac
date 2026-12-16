"""Corner shop, an invented web shop to practise with. Run: PORT=3000 python3 shop.py"""

import html
import os
import re
from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import parse_qs, urlparse

PRODUCTS = [
    {"name": "Bread", "price": 3.20},
    {"name": "Käse", "price": 4.50},
    {"name": "Müsli", "price": 3.90},
    {"name": "Apples", "price": 2.10},
    {"name": "Coffee", "price": 6.80},
]


def search(query):
    words = re.sub(r"[^a-z0-9 ]", "", query.lower())
    return [p for p in PRODUCTS if words in p["name"].lower()]


def page(query=""):
    rows = "".join(f"<li>{html.escape(p['name'])}: {p['price']:.2f} EUR</li>" for p in search(query))
    return (
        "<!doctype html><meta charset='utf-8'><title>Corner shop</title><h1>Corner shop</h1>"
        f"<form><input name='q' value='{html.escape(query, quote=True)}'><button>Search</button></form><ul>{rows}</ul>"
    )


class Shop(BaseHTTPRequestHandler):
    def do_GET(self):
        query = parse_qs(urlparse(self.path).query).get("q", [""])[0]
        body = page(query).encode()
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.end_headers()
        self.wfile.write(body)


if __name__ == "__main__":
    port = int(os.environ.get("PORT", "3000"))
    print(f"http://localhost:{port}")
    HTTPServer(("127.0.0.1", port), Shop).serve_forever()
