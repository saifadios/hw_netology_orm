
# -*- coding: utf-8 -*-
"""
SQLAlchemy ORM models for "Publisher – Book – Shop – Stock – Sale".
"""
from __future__ import annotations
from datetime import datetime
from typing import Optional

from sqlalchemy import (
    Column, Integer, String, ForeignKey, DateTime, Numeric
)
from sqlalchemy.orm import declarative_base, relationship

Base = declarative_base()

class Publisher(Base):
    __tablename__ = "publisher"
    id = Column(Integer, primary_key=True)
    name = Column(String(120), unique=True, nullable=False)

    books = relationship("Book", back_populates="publisher", cascade="all, delete")

    def __repr__(self) -> str:
        return f"<Publisher id={self.id} name={self.name!r}>"

class Book(Base):
    __tablename__ = "book"
    id = Column(Integer, primary_key=True)
    title = Column(String(240), nullable=False)
    id_publisher = Column(Integer, ForeignKey("publisher.id"), nullable=False)

    publisher = relationship("Publisher", back_populates="books")
    stocks = relationship("Stock", back_populates="book", cascade="all, delete")

    def __repr__(self) -> str:
        return f"<Book id={self.id} title={self.title!r} pub_id={self.id_publisher}>"

class Shop(Base):
    __tablename__ = "shop"
    id = Column(Integer, primary_key=True)
    name = Column(String(120), unique=True, nullable=False)

    stocks = relationship("Stock", back_populates="shop", cascade="all, delete")

    def __repr__(self) -> str:
        return f"<Shop id={self.id} name={self.name!r}>"

class Stock(Base):
    __tablename__ = "stock"
    id = Column(Integer, primary_key=True)
    id_book = Column(Integer, ForeignKey("book.id"), nullable=False)
    id_shop = Column(Integer, ForeignKey("shop.id"), nullable=False)
    count = Column(Integer, nullable=False, default=0)

    book = relationship("Book", back_populates="stocks")
    shop = relationship("Shop", back_populates="stocks")
    sales = relationship("Sale", back_populates="stock", cascade="all, delete")

    def __repr__(self) -> str:
        return f"<Stock id={self.id} book={self.id_book} shop={self.id_shop} count={self.count}>"

class Sale(Base):
    __tablename__ = "sale"
    id = Column(Integer, primary_key=True)
    price = Column(Numeric(10, 2), nullable=False)
    date_sale = Column(DateTime, nullable=False, default=datetime.utcnow)
    id_stock = Column(Integer, ForeignKey("stock.id"), nullable=False)
    count = Column(Integer, nullable=False, default=1)

    stock = relationship("Stock", back_populates="sales")

    def __repr__(self) -> str:
        return f"<Sale id={self.id} price={self.price} date={self.date_sale:%Y-%m-%d %H:%M} stock={self.id_stock} count={self.count}>"

def create_tables(engine, drop: bool = False) -> None:
    if drop:
        Base.metadata.drop_all(engine)
    Base.metadata.create_all(engine)
