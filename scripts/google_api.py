#!/usr/bin/env python3
"""Call the read-only Google APIs that seo-improve needs.

Usage:
    google_api.py --project ID [--body FILE] [--out FILE] URL

Sends POST when --body is given, GET otherwise.
"""
import argparse
import re
import subprocess
import sys
import urllib.error
import urllib.request

# Why not rely on OAuth scopes: gcloud refuses to log in without the broad
# cloud-platform scope, so the read-only limit has to be enforced here.
ALLOWED = [
    ("GET", r"https://searchconsole\.googleapis\.com/webmasters/v3/sites"),
    ("POST", r"https://searchconsole\.googleapis\.com/webmasters/v3/sites/[^/?#]+/searchAnalytics/query"),
    ("POST", r"https://searchconsole\.googleapis\.com/v1/urlInspection/index:inspect"),
    ("POST", r"https://analyticsdata\.googleapis\.com/v1beta/properties/[0-9]+:runReport"),
]


class NoRedirect(urllib.request.HTTPRedirectHandler):
    # Why not follow redirects: urllib would resend the token to the new host.
    def redirect_request(self, *args, **kwargs):
        return None


def is_allowed(method, url):
    return any(method == m and re.fullmatch(p, url) for m, p in ALLOWED)


def access_token():
    try:
        result = subprocess.run(
            ["gcloud", "auth", "application-default", "print-access-token"],
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True,
        )
    except FileNotFoundError:
        sys.exit("gcloud not found in PATH")
    if result.returncode != 0:
        sys.exit("gcloud could not issue a token:\n" + result.stderr)
    return result.stdout.strip()


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--project", required=True)
    parser.add_argument("--body")
    parser.add_argument("--out")
    parser.add_argument("url")
    args = parser.parse_args()

    method = "POST" if args.body else "GET"
    if not is_allowed(method, args.url):
        sys.exit(f"Not an allowed read-only endpoint: {method} {args.url}")

    body = None
    if args.body:
        with open(args.body, "rb") as f:
            body = f.read()
    request = urllib.request.Request(
        args.url,
        data=body,
        method=method,
        headers={
            "Authorization": "Bearer " + access_token(),
            "Content-Type": "application/json",
            "x-goog-user-project": args.project,
        },
    )
    try:
        with urllib.request.build_opener(NoRedirect).open(request, timeout=60) as response:
            data = response.read()
    except urllib.error.HTTPError as e:
        sys.exit(f"HTTP {e.code}\n{e.read().decode('utf-8', 'replace')}")
    except urllib.error.URLError as e:
        sys.exit(f"Request failed: {e.reason}")

    if args.out:
        with open(args.out, "wb") as f:
            f.write(data)
    else:
        sys.stdout.write(data.decode("utf-8"))


if __name__ == "__main__":
    main()
