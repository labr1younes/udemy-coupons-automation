from sqlalchemy import Column, Integer, String, Text, Float, DateTime
from sqlalchemy.orm import declarative_base
from datetime import datetime

Base = declarative_base()


class Coupon(Base):
    __tablename__ = "coupons"

    id = Column(Integer, primary_key=True, autoincrement=True)
    title = Column(String(500))  # short text
    description = Column(Text)  # long text
    image = Column(Text)  # image URL
    url = Column(String(500), unique=True)  # coupon or course URL
    store = Column(String(100))  # store name (e.g., Udemy)
    category = Column(String(100))  # main category
    subcategory = Column(String(100))  # subcategory
    sale_price = Column(Float)  # sale price if available
    created_at = Column(DateTime, default=datetime.utcnow)  # timestamp
    source = Column(String(500))
