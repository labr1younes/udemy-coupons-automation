import requests
from lxml import html

BASE_URL = "https://cdn.real.discount/api/courses"


def fetch_extra_description(url, xpath_expr="/html/body/div[1]/div[2]/div/div/main/div[1]/div/div/div[3]/div/div[1]"):
    """
    Fetch the course page HTML and extract additional description text using XPath.
    Returns the extracted string or None if not found.
    """
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()

        tree = html.fromstring(response.content)
        nodes = tree.xpath(xpath_expr)

        # Extract all text inside the target node(s)
        extracted = " ".join([n.text_content().strip() for n in nodes if n is not None])
        return extracted if extracted else None

    except Exception as e:
        print(f"[ERROR] Failed to fetch extra description from {url}: {e}")
        return None


def get_all_courses(category="Development", limit=14, max_pages=1):
    """
    Fetch raw courses from the API for the given category.
    max_pages limits how many pages to fetch (default: 1).
    """
    courses = []
    for page in range(1, max_pages + 1):
        params = {
            "page": page,
            "limit": limit,
            "sortBy": "sale_start",
            "category": category
        }
        try:
            response = requests.get(BASE_URL, params=params, timeout=10)
            response.raise_for_status()

            data = response.json()
            items = data.get("items", [])
            courses.extend(items)

        except Exception as e:
            print(f"[ERROR] Failed to fetch page {page}: {e}")
            continue

    return courses


def cleaner(items):
    """
    Keep only required fields, skip ads,
    and enrich the description by scraping extra HTML content.
    """
    cleaned = []

    for item in items:
        if item.get("type") == "ad":
            continue

        description = fetch_extra_description(item.get("url"))

        cleaned.append({
            "title": item.get("name"),
            "description": description or item.get("description", ""),
            "url": item.get("url"),
            "image": item.get("image"),
            "store": item.get("store"),
            "category": item.get("category"),
            "subcategory": item.get("subcategory"),
            "sale_price": item.get("sale_price"),
            "source": "real.discount"
        })

    return cleaned


def get_coupons_site1(category="Development", limit=14, max_pages=1):
    """
    Main entrypoint: Get cleaned courses from Real.Discount.
    Returns a list of dictionaries ready for DB insertion.
    """
    raw_courses = get_all_courses(category, limit, max_pages)
    return cleaner(raw_courses)
