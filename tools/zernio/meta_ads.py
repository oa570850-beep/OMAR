"""Meta Ads through the Zernio API v2, read-only.

    pip install -r tools/zernio/requirements.txt
    python tools/zernio/meta_ads.py connect                     # prints authUrl
    python tools/zernio/meta_ads.py status CONNECTION_ID
    python tools/zernio/meta_ads.py complete CONNECTION_ID OPTION_ID...
    python tools/zernio/meta_ads.py campaigns [--from 2026-01-01] [--to 2026-12-31]

ZERNIO_API_KEY comes from the environment, or from .env at the repo root.
The Meta login asks for ads_read only, so Zernio refuses every ad write.
"""
import argparse
import os
from pathlib import Path

from zernio import Zernio

ENV_FILE = Path(__file__).resolve().parents[2] / ".env"


def api_key():
    key = os.environ.get("ZERNIO_API_KEY")
    if not key and ENV_FILE.exists():
        for line in ENV_FILE.read_text().splitlines():
            name, _, value = line.partition("=")
            if name.strip() == "ZERNIO_API_KEY":
                key = value.strip().strip("\"'")
    if not key:
        raise SystemExit("ZERNIO_API_KEY is not set (environment or .env)")
    return key


def show_connection(conn):
    print("connection:", conn["id"])
    print("status:", conn["status"])
    if conn.get("authUrl"):
        print("authUrl:", conn["authUrl"])
    for option in conn.get("options") or []:
        print("option:", option["id"], option.get("name"))
    if conn.get("accountIds"):
        print("accountIds:", ", ".join(conn["accountIds"]))
    if conn.get("error"):
        print("error:", conn["error"])


def connect(client, args):
    profiles = client.v2.profiles.list_profiles()["data"]
    profile = next((p for p in profiles if p["isDefault"]), None)
    if not profile:
        raise SystemExit("No default Zernio profile found")
    show_connection(client.v2.connections.create_connection(body={
        "platform": "metaads",
        "profileId": profile["id"],
        "access": "ads_read",
        "force": True,  # open the login with no Facebook account connected yet
    }))


def status(client, args):
    show_connection(client.v2.connections.get_connection(connection_id=args.connection_id))


def complete(client, args):
    show_connection(client.v2.connections.complete_connection(
        connection_id=args.connection_id, body={"optionIds": args.option_ids}))


def campaigns(client, args):
    query = {"platform": "facebook", "limit": 100}
    if args.from_date:
        query["fromDate"] = args.from_date
    if args.to_date:
        query["toDate"] = args.to_date
    count = 0
    while True:
        page = client.v2.ads.list_ad_account_campaigns(ad_account_id="all", query=query)
        for c in page["data"]:
            count += 1
            m = c.get("metrics") or {}
            print(f'\n{c["campaignName"]}  [{c["status"]}]  {c["platformCampaignId"]}')
            print(f'  spend {m.get("spend", 0)} {c.get("currency") or ""}'
                  f' | impressions {m.get("impressions", 0)} | reach {m.get("reach", 0)}'
                  f' | clicks {m.get("clicks", 0)} | conversions {m.get("conversions", 0)}')
            for action, n in sorted((m.get("actions") or {}).items()):
                print(f"    {action}: {n}")
        cursor = page["pagination"]["nextCursor"]
        if not cursor:
            break
        query["cursor"] = cursor
    print(f"\n{count} campaign(s)")


def main():
    parser = argparse.ArgumentParser(description="Read Meta Ads through Zernio API v2")
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("connect").set_defaults(run=connect)
    p = sub.add_parser("status")
    p.add_argument("connection_id")
    p.set_defaults(run=status)
    p = sub.add_parser("complete")
    p.add_argument("connection_id")
    p.add_argument("option_ids", nargs="+")
    p.set_defaults(run=complete)
    p = sub.add_parser("campaigns")
    p.add_argument("--from", dest="from_date")
    p.add_argument("--to", dest="to_date")
    p.set_defaults(run=campaigns)
    args = parser.parse_args()
    args.run(Zernio(api_key=api_key()), args)


if __name__ == "__main__":
    main()
