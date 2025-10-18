
# -*- coding: utf-8 -*-
"""
Домашнее задание "Python и БД. ORM" (решение)
"""
from __future__ import annotations
import argparse
import json
import os

import sqlalchemy
from sqlalchemy.orm import sessionmaker
from sqlalchemy import select

from models import create_tables, Publisher, Book, Shop, Stock, Sale

DB_NAME = os.getenv("DB_NAME", "books_db")
DB_USER = os.getenv("DB_USER", "postgres")
DB_PASSWORD = os.getenv("DB_PASSWORD", "postgres")
DB_HOST = os.getenv("DB_HOST", "localhost")
DB_PORT = int(os.getenv("DB_PORT", "5432"))

DSN = f"postgresql+psycopg2://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_NAME}"

def seed_from_json(session, json_path: str) -> None:
    model_map = {
        'publisher': Publisher,
        'shop': Shop,
        'book': Book,
        'stock': Stock,
        'sale': Sale,
    }
    with open(json_path, 'r', encoding='utf-8') as fd:
        data = json.load(fd)
    for record in data:
        model_cls = model_map[record['model']]
        obj = model_cls(id=record['pk'], **record['fields'])
        session.add(obj)
    session.commit()

def find_shops_for_publisher(session, publisher_name=None, publisher_id=None):
    stmt = (
        select(Book.title, Shop.name, Sale.price, Sale.date_sale, Sale.count)
        .join(Publisher, Book.id_publisher == Publisher.id)
        .join(Stock, Stock.id_book == Book.id)
        .join(Shop, Shop.id == Stock.id_shop)
        .join(Sale, Sale.id_stock == Stock.id)
    )
    if publisher_name:
        stmt = stmt.where(Publisher.name == publisher_name)
    if publisher_id:
        stmt = stmt.where(Publisher.id == publisher_id)
    stmt = stmt.order_by(Shop.name, Book.title, Sale.date_sale)
    return session.execute(stmt).all()

def main():
    parser = argparse.ArgumentParser(description="ORM demo")
    parser.add_argument("--recreate", action="store_true")
    parser.add_argument("--seed", type=str)
    group = parser.add_mutually_exclusive_group()
    group.add_argument("--publisher", type=str)
    group.add_argument("--publisher-id", type=int)
    args = parser.parse_args()

    engine = sqlalchemy.create_engine(DSN)
    Session = sessionmaker(bind=engine)
    session = Session()

    try:
        if args.recreate:
            create_tables(engine, drop=True)
        if args.seed:
            seed_from_json(session, args.seed)
        if args.publisher or args.publisher_id:
            rows = find_shops_for_publisher(session, args.publisher, args.publisher_id)
            for title, shop, price, date_sale, count in rows:
                print(f"{title:30} | {shop:15} | {price:>8} | {date_sale:%Y-%m-%d} | x{count}")
        else:
            print("Готово. Используйте флаги --publisher/--publisher-id для запроса.")
    finally:
        session.close()
        engine.dispose()

if __name__ == "__main__":
    main()
