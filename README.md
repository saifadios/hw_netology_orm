
# Python и БД. ORM — решение
Модели `Publisher`, `Book`, `Shop`, `Stock`, `Sale` на SQLAlchemy + запрос по издателю.

## Старт
```bash
pip install -r requirements.txt
python main.py --recreate --seed fixtures/tests_data.json
python main.py --publisher "Питер"
# или
python main.py --publisher-id 1
```
