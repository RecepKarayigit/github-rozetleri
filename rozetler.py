"""Bir GitHub profilinde görünen rozetleri (achievements) listeler.

Kullanım: python rozetler.py <kullanıcı adı> [--json]
"""
import argparse
import json
import re
import sys
from urllib.parse import quote
from urllib.request import Request, urlopen

_CARD = re.compile(r'data-achievement-slug="([^"]+)"')
_TIER = re.compile(r'achievement-tier-label--\w+[^>]*>\s*x(\d+)\s*<')


def parse(html):
    """Sayfadaki rozetler: [(ad, kademe)]. Kademe etiketi yoksa 1."""
    parts = _CARD.split(html)
    badges = []
    for slug, body in zip(parts[1::2], parts[2::2]):
        tier = _TIER.search(body)
        badges.append((slug, int(tier.group(1)) if tier else 1))
    return badges


def fetch(user):
    url = f"https://github.com/{quote(user, safe='')}?tab=achievements"
    request = Request(url, headers={"User-Agent": "github-rozetleri"})
    with urlopen(request, timeout=20) as response:
        return response.read().decode("utf-8")


def main():
    parser = argparse.ArgumentParser(description="GitHub rozetlerini listeler")
    parser.add_argument("user", help="GitHub kullanıcı adı")
    parser.add_argument("--json", action="store_true", help="JSON olarak yaz")
    args = parser.parse_args()
    try:
        badges = parse(fetch(args.user))
    except OSError as error:
        sys.exit(f"Sayfa okunamadı: {error}")
    if args.json:
        print(json.dumps([{"slug": s, "tier": t} for s, t in badges]))
        return
    if not badges:
        print("Görünen rozet yok.")
    for slug, tier in badges:
        print(f"{slug} x{tier}")


if __name__ == "__main__":
    main()