# AliExpress Scraper API

Scrape AliExpress with a JSON API. This repo has working Python examples for DataGuru's AliExpress scraper API: AliExpress Product Search.

[DataGuru](https://dataguru.cc) runs the scraping, proxies, retries and parsing, and returns clean JSON. You pay only for successful requests, from $0.0009 per request, out of a prepaid balance: no subscription. New accounts get $1.00 of free credit.

## AliExpress APIs

| API | What it returns | Price | Page |
| --- | --- | --- | --- |
| [AliExpress Product Search](#aliexpress-product-search) | Search AliExpress by keyword and get matching products with titles, prices, discounts, ratings, units sold, images, and shipping details. | $0.0009 | [https://dataguru.cc/apis/aliexpress-product-search/](https://dataguru.cc/apis/aliexpress-product-search/) |

## Quick start

1. Create a free account and an API key at [dashboard.dataguru.cc](https://dashboard.dataguru.cc).
2. Install and run:

```bash
git clone https://github.com/dataguru-cc/aliexpress-scraper-api.git
cd aliexpress-scraper-api
pip install -r requirements.txt
export DATAGURU_API_KEY="your key"
python examples/sdk_example.py aliexpress-product-search
```

## Examples

Every example covers all 1 AliExpress API. Pass an API name to run just one; with no name each script runs them all, and each call is billed at the price above.

| File | Style | Run |
| --- | --- | --- |
| [`examples/sdk_example.py`](examples/sdk_example.py) | [DataGuru Python SDK](https://github.com/dataguru-cc/dataguru-python) (`pip install dataguru-sdk`), one function per API, saves JSON to `output/` | `python examples/sdk_example.py` |
| [`examples/requests_example.py`](examples/requests_example.py) | Plain `requests`, synchronous | `python examples/requests_example.py` |
| [`examples/async_example.py`](examples/async_example.py) | `asyncio` + `httpx`, concurrent with a limit | `python examples/async_example.py` |
| [`examples/scrapy_spider.py`](examples/scrapy_spider.py) | Scrapy spider, items to JSON/CSV | `scrapy runspider examples/scrapy_spider.py -O aliexpress.json` |

All requests use the header `Authorization: Api-Key YOUR_API_KEY`. Errors return `{"success": false, "error": {"code", "message", "request_id"}}`, with HTTP 402 when the balance runs out and 429 (with `Retry-After`) when rate limited. Failed requests are not charged.

## API reference

### AliExpress Product Search

Search AliExpress by keyword and get matching products with titles, prices, discounts, ratings, units sold, images, and shipping details.

- Endpoint: `POST https://api.dataguru.cc/api/v1/aliexpress/products/search`
- Price: $0.0009 per successful request ($0.90 per 1,000)
- Rate limit: 100 requests/minute
- Page and live playground: https://dataguru.cc/apis/aliexpress-product-search/
- Documentation: https://dataguru.cc/documentation/aliexpress-product-search/

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `limit` | integer | no | Maximum number of search results to return (up to 60). Default: `24`. |
| `location` | string | no | Two-letter country code (default US). Prices, currency and title language follow this country. |
| `query` | string | yes | Search keywords, e.g. "bluetooth headphones" |

**Response fields:** `query`, `total_results`, `returned_results`, `result_type`, `related_searches`, `results`, plus `_metadata`

```bash
curl -X POST "https://api.dataguru.cc/api/v1/aliexpress/products/search" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"query": "bluetooth headphones"}'
```

<details><summary>Response schema</summary>

Values are type placeholders from the API's published schema, not real data.

```json
{
  "query": "phone case",
  "total_results": 83678,
  "returned_results": 24,
  "related_searches": [
    "glass phone case",
    "medical phone case",
    "fashion phone case",
    "lg phone case",
    "india phone case"
  ],
  "results": [
    {
      "product_id": "3256812962226302",
      "title": "Sanrio Melody Kuromi Cinnamoroll Floral Clear Case for iPhone 17 Air 16 15 14 Plus 13 12 11 Pro Max X XS XR SE 2020 7 8 Silicone",
      "url": "https://www.aliexpress.com/item/3256812962226302.html",
      "price": {
        "current_price": 1.09,
        "formatted_price": "US $1.09",
        "discount_percent": 86,
        "currency": "USD"
      },
      "rating": {
        "average_rating": 4.9
      },
      "units_sold": "755 sold",
      "image": "https://ae-pic-a1.aliexpress-media.com/kf/S2e1597f7fc014a9a89e185cdb423fc21u.jpg",
      "images": [
        "https://ae-pic-a1.aliexpress-media.com/kf/S2e1597f7fc014a9a89e185cdb423fc21u.jpg",
        "https://ae-pic-a1.aliexpress-media.com/kf/Sde0d27dadb9d44a9908df1a8dfb6b4ae3.jpg",
        "https://ae-pic-a1.aliexpress-media.com/kf/S5cac7b3040064a40bc74faa80f89f22dZ.jpg",
        "https://ae-pic-a1.aliexpress-media.com/kf/Sc04fdbbb00184243844ee0e07836df0cE.jpg",
        "https://ae-pic-a1.aliexpress-media.com/kf/S72b5499e402f44abbfe02df4bd142229j.jpg"
      ],
      "free_shipping": true,
      "delivery_estimate": "Fastest delivery in 7 days",
      "attributes": [
        "Sanrio",
        "Transparent",
        "Phone Cases",
        "iPhone 14 Pro Max",
        "X500 Pro Max"
      ],
      "badges": [
        "$6.86 saved",
        "New shoppers - $6.86",
        "Extra 2% off with coins"
      ],
      "sponsored": false
    },
    {
      "product_id": "3256813091598934",
      "title": "INS Korean Simple Blue Pink Bow Girl Mirror Cute Phone Case For iPhone 17 16 15 Pro Max 14 13 12 11 XS XR X 7 8 Plus TPU Cover",
      "url": "https://www.aliexpress.com/item/3256813091598934.html",
      "price": {
        "current_price": 1.09,
        "formatted_price": "US $1.09",
        "discount_percent": 71,
        "currency": "USD"
      },
      "rating": {
        "average_rating": 4.9
      },
      "units_sold": "1K+ sold",
      "image": "https://ae-pic-a1.aliexpress-media.com/kf/Sd58da08b5ba94a8ca1e95899d8680f30s.jpg",
      "images": [
        "https://ae-pic-a1.aliexpress-media.com/kf/Sd58da08b5ba94a8ca1e95899d8680f30s.jpg",
        "https://ae-pic-a1.aliexpress-media.com/kf/S17686058394849e99cb322522b477d59v.jpg",
        "https://ae-pic-a1.aliexpress-media.com/kf/Sab2748204c3248eca4969fa2a19b44e0x.jpg",
        "https://ae-pic-a1.aliexpress-media.com/kf/S79ed6022f3aa443ba29ff93f513328bcd.jpg",
        "https://ae-pic-a1.aliexpress-media.com/kf/S2d4be4d6d4ff4264ad2261a9cba086aaw.jpg"
      ],
      "free_shipping": true,
      "delivery_estimate": "Fastest delivery in 7 days",
      "attributes": [
        "iPhone17",
        "iPhone17 Pro",
        "iPhone17 Pro Max",
        "APPLE",
        "Plastic"
      ],
      "badges": [
        "$2.68 saved",
        "New shoppers - $2.68",
        "Extra 2% off with coins"
      ],
      "sponsored": false
    },
    {
      "product_id": "3256812317475150",
      "title": "Luxury Leopard Print Plush Phone Case For Samsung Galaxy Z Flip 8 3 4 5 7 FE With Love Heart Pendant Shockproof Protective Cover",
      "url": "https://www.aliexpress.com/item/3256812317475150.html",
      "price": {
        "current_price": 1.09,
        "formatted_price": "US $1.09",
        "discount_percent": 91,
        "currency": "USD"
      },
      "rating": {
        "average_rating": null
      },
      "units_sold": "46 sold",
      "image": "https://ae-pic-a1.aliexpress-media.com/kf/Sdc7c7ad160ae4780b38d1bd57d5a8fb4s.jpg",
      "images": [
        "https://ae-pic-a1.aliexpress-media.com/kf/Sdc7c7ad160ae4780b38d1bd57d5a8fb4s.jpg",
        "https://ae-pic-a1.aliexpress-media.com/kf/S4d586e2b231740ef9658a1ea1857c969d.jpg",
        "https://ae-pic-a1.aliexpress-media.com/kf/Sd09832efc3f94b2084f92aa1d6bc611b3.jpg",
        "https://ae-pic-a1.aliexpress-media.com/kf/Sd036ccabf8df4b32bf188c44000ea9bej.jpg",
        "https://ae-pic-a1.aliexpress-media.com/kf/S92618041817f42c289e72f0b882ad914B.jpg"
      ],
      "free_shipping": true,
      "delivery_estimate": "Fastest delivery in 7 days",
      "attributes": [
        "SAMSUNG",
        "iPhone Cases",
        "Phone Cases",
        "Plush",
        "With Lanyard Accessory"
      ],
      "badges": [
        "$11.34 saved",
        "New shoppers - $11.34",
        "Save $11.34",
        "Extra 1% off with coins"
      ],
      "sponsored": false
    }
  ],
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "AliExpress Product Search",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

</details>

## More

- Python SDK and examples for all DataGuru APIs: [github.com/dataguru-cc/dataguru-python](https://github.com/dataguru-cc/dataguru-python) ([docs](https://dataguru-python.readthedocs.io/))
- Every API, with a live playground: [https://dataguru.cc/apis/](https://dataguru.cc/apis/)
- Use DataGuru from Claude, ChatGPT or Cursor through the MCP server: [https://dataguru.cc/mcp/](https://dataguru.cc/mcp/)
- Run thousands of inputs from a CSV at half price with batch jobs: [https://dataguru.cc/documentation/](https://dataguru.cc/documentation/)
- Other scraper APIs: [1688](https://github.com/dataguru-cc/1688-scraper-api), [Airbnb](https://github.com/dataguru-cc/airbnb-scraper-api), [Alibaba](https://github.com/dataguru-cc/alibaba-scraper-api), [Amazon](https://github.com/dataguru-cc/amazon-scraper-api), [Apple App Store](https://github.com/dataguru-cc/apple-app-store-scraper-api), [arXiv](https://github.com/dataguru-cc/arxiv-scraper-api), [ASOS](https://github.com/dataguru-cc/asos-scraper-api), [Best Buy](https://github.com/dataguru-cc/best-buy-scraper-api), [Booking.com](https://github.com/dataguru-cc/booking-scraper-api), [Brave Search](https://github.com/dataguru-cc/brave-search-scraper-api), [CA State Bar](https://github.com/dataguru-cc/california-state-bar-scraper-api), [Capterra](https://github.com/dataguru-cc/capterra-scraper-api), [CoinGecko](https://github.com/dataguru-cc/coingecko-scraper-api), [CoinMarketCap](https://github.com/dataguru-cc/coinmarketcap-scraper-api), [Companies House](https://github.com/dataguru-cc/companies-house-scraper-api), [Costco](https://github.com/dataguru-cc/costco-scraper-api), [CourtListener](https://github.com/dataguru-cc/courtlistener-scraper-api), [Crunchbase](https://github.com/dataguru-cc/crunchbase-scraper-api), [Direct Macro](https://github.com/dataguru-cc/direct-macro-scraper-api), [Discord](https://github.com/dataguru-cc/discord-scraper-api), [DoorDash](https://github.com/dataguru-cc/doordash-scraper-api), [eBay](https://github.com/dataguru-cc/ebay-scraper-api), [Etsy](https://github.com/dataguru-cc/etsy-scraper-api), [Expedia](https://github.com/dataguru-cc/expedia-scraper-api), [Fiverr](https://github.com/dataguru-cc/fiverr-scraper-api), [FL Attorneys](https://github.com/dataguru-cc/florida-attorneys-scraper-api), [Flipkart](https://github.com/dataguru-cc/flipkart-scraper-api), [GitHub](https://github.com/dataguru-cc/github-scraper-api), [Glassdoor](https://github.com/dataguru-cc/glassdoor-scraper-api), [Google Flights](https://github.com/dataguru-cc/google-flights-scraper-api), [Google Patents](https://github.com/dataguru-cc/google-patents-scraper-api), [Google Play](https://github.com/dataguru-cc/google-play-scraper-api), [Google Scholar](https://github.com/dataguru-cc/google-scholar-scraper-api), [Google Search](https://github.com/dataguru-cc/google-search-scraper-api), [Grubhub](https://github.com/dataguru-cc/grubhub-scraper-api), [Home Depot](https://github.com/dataguru-cc/home-depot-scraper-api), [Hotels.com](https://github.com/dataguru-cc/hotels-com-scraper-api), [Instagram](https://github.com/dataguru-cc/instagram-scraper-api), [Investing.com](https://github.com/dataguru-cc/investing-com-scraper-api), [Justia](https://github.com/dataguru-cc/justia-scraper-api), [Kayak](https://github.com/dataguru-cc/kayak-scraper-api), [Kick](https://github.com/dataguru-cc/kick-scraper-api), [Lazada](https://github.com/dataguru-cc/lazada-scraper-api), [LinkedIn](https://github.com/dataguru-cc/linkedin-scraper-api), [MarketWatch](https://github.com/dataguru-cc/marketwatch-scraper-api), [Mercado Libre](https://github.com/dataguru-cc/mercado-libre-scraper-api), [Monster](https://github.com/dataguru-cc/monster-scraper-api), [NY Attorneys](https://github.com/dataguru-cc/new-york-attorneys-scraper-api), [OpenCorporates](https://github.com/dataguru-cc/opencorporates-scraper-api), [OpenTable](https://github.com/dataguru-cc/opentable-scraper-api), [PACER](https://github.com/dataguru-cc/pacer-scraper-api), [Pennsylvania Attorneys](https://github.com/dataguru-cc/pennsylvania-attorneys-scraper-api), [PitchBook](https://github.com/dataguru-cc/pitchbook-scraper-api), [Product Hunt](https://github.com/dataguru-cc/product-hunt-scraper-api), [PubMed](https://github.com/dataguru-cc/pubmed-scraper-api), [Reddit](https://github.com/dataguru-cc/reddit-scraper-api), [Redfin](https://github.com/dataguru-cc/redfin-scraper-api), [Resy](https://github.com/dataguru-cc/resy-scraper-api), [Rightmove](https://github.com/dataguru-cc/rightmove-scraper-api), [SEC EDGAR](https://github.com/dataguru-cc/sec-edgar-scraper-api), [Seeking Alpha](https://github.com/dataguru-cc/seeking-alpha-scraper-api), [SHEIN](https://github.com/dataguru-cc/shein-scraper-api), [Shopee](https://github.com/dataguru-cc/shopee-scraper-api), [Skyscanner](https://github.com/dataguru-cc/skyscanner-scraper-api), [Stack Overflow](https://github.com/dataguru-cc/stack-overflow-scraper-api), [State Bar of Texas](https://github.com/dataguru-cc/state-bar-of-texas-scraper-api), [Taobao](https://github.com/dataguru-cc/taobao-scraper-api), [Target](https://github.com/dataguru-cc/target-scraper-api), [TikTok](https://github.com/dataguru-cc/tiktok-scraper-api), [TradingView](https://github.com/dataguru-cc/tradingview-scraper-api), [TripAdvisor](https://github.com/dataguru-cc/tripadvisor-scraper-api), [Trulia](https://github.com/dataguru-cc/trulia-scraper-api), [TrustRadius](https://github.com/dataguru-cc/trustradius-scraper-api), [Twitch](https://github.com/dataguru-cc/twitch-scraper-api), [Uber Eats](https://github.com/dataguru-cc/uber-eats-scraper-api), [Upwork](https://github.com/dataguru-cc/upwork-scraper-api), [USPTO](https://github.com/dataguru-cc/uspto-scraper-api), [Vrbo](https://github.com/dataguru-cc/vrbo-scraper-api), [Walmart](https://github.com/dataguru-cc/walmart-scraper-api), [Wayfair](https://github.com/dataguru-cc/wayfair-scraper-api), [WIPO](https://github.com/dataguru-cc/wipo-scraper-api), [X (Twitter)](https://github.com/dataguru-cc/twitter-scraper-api), [Yahoo Finance](https://github.com/dataguru-cc/yahoo-finance-scraper-api), [Yelp](https://github.com/dataguru-cc/yelp-scraper-api), [YouTube](https://github.com/dataguru-cc/youtube-scraper-api), [Zillow](https://github.com/dataguru-cc/zillow-scraper-api), [ZoomInfo](https://github.com/dataguru-cc/zoominfo-scraper-api), [Zoopla](https://github.com/dataguru-cc/zoopla-scraper-api)

## License

The example code is MIT licensed. Use of the DataGuru API is subject to the [terms of service](https://dataguru.cc/terms/).
