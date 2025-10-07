from scrapers.realdiscount_scraper import get_coupons_site1
from database.db import Session, init_db
from database.models import Coupon


def main():
    init_db()
    session = Session()

    # Scrape
    courses = get_coupons_site1(category="Development", limit=10, max_pages=2)
    print(f"Fetched {len(courses)} coupons")

    # Save to DB
    for c in courses:
        # check duplicates by url
        exists = session.query(Coupon).filter_by(url=c["url"]).first()
        if not exists:
            coupon = Coupon(**c)  # Convert dict → Coupon
            session.add(coupon)

    session.commit()
    print("Saved to DB ✅")


if __name__ == "__main__":
    main()
