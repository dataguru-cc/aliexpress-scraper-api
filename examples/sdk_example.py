"""AliExpress scraper API: DataGuru Python SDK example.

Runs DataGuru's AliExpress APIs and prints the JSON they return:
  - AliExpress Product Search: $0.0018 per successful request ($1.80 per 1,000)

Setup:
    pip install -r requirements.txt
    export DATAGURU_API_KEY="your key"   # free credit at https://dashboard.dataguru.cc

Run:
    python examples/sdk_example.py            # every API below
    python examples/sdk_example.py aliexpress-product-search
"""
import json
import sys
from pathlib import Path

from dataguru import DataGuru, DataGuruError

def aliexpress_product_search(dg):
    """AliExpress Product Search: Search AliExpress by keyword and get matching products with titles, prices, discounts, ratings, units sold, images, and shipping details."""
    return dg.call(
        "aliexpress-product-search",
        query="bluetooth headphones",
    )


EXAMPLES = {
    "aliexpress-product-search": aliexpress_product_search,
}
DEFAULT = ['aliexpress-product-search']


def main(names):
    out = Path("output")
    out.mkdir(exist_ok=True)
    with DataGuru() as dg:  # reads DATAGURU_API_KEY
        for name in names:
            data = EXAMPLES[name](dg)
            (out / f"{name}.json").write_text(json.dumps(data, indent=2, ensure_ascii=False))
            print(f"{name}: saved output/{name}.json")
            print(json.dumps(data, indent=2, ensure_ascii=False)[:1500])


if __name__ == "__main__":
    names = sys.argv[1:] or DEFAULT
    unknown = [n for n in names if n not in EXAMPLES]
    if unknown:
        sys.exit(f"Unknown API {unknown}. Choose from: {', '.join(EXAMPLES)}")
    try:
        main(names)
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
