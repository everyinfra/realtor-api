"""Realtor API 示例（Realtor API in Python）。

  python main.py listings "Austin, TX" --out listings.csv  # 搜房源 / search listings
  python main.py property "<房源链接>" --out property.json # 房源详情 / listing detail
  python main.py agents "Austin, TX" --out agents.csv      # 找经纪人 / find agents
"""
import argparse

from everyinfra import fetch, report

SORTS = ["bedrooms_desc", "lot_size_desc", "newest", "photo_count_desc", "price_desc", "recently_sold", "recently_updated", "sold_price_desc"]


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="cmd", required=True)
    l = sub.add_parser("listings", help="按邮编或城市搜房源 / search listings")
    l.add_argument("keyword")
    l.add_argument("--status", help="for_sale / for_rent / sold")
    l.add_argument("--sort", choices=SORTS, help="排序 / sort order")
    pr = sub.add_parser("property", help="房源详情 / one listing")
    pr.add_argument("url")
    ag = sub.add_parser("agents", help="按城市找经纪人 / find agents")
    ag.add_argument("keyword")
    for x in (l, pr, ag):
        x.add_argument("--out", help="存成 .csv 或 .json / write .csv or .json")
    a = p.parse_args()

    if a.cmd == "listings":
        params = {"keyword": a.keyword, **({"status": a.status} if a.status else {}), **({"sort": a.sort} if a.sort else {})}
        rows, charged = fetch("property_search", params)
    elif a.cmd == "property":
        rows, charged = fetch("property_detail", {"url": a.url})
    else:
        rows, charged = fetch("search", {"keyword": a.keyword})
    report(rows, charged, a.out)


if __name__ == "__main__":
    main()
