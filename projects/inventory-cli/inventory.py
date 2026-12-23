import argparse
import sqlite3
from contextlib import closing


def init(db):
    db.execute('CREATE TABLE IF NOT EXISTS stock (sku TEXT PRIMARY KEY, name TEXT NOT NULL, quantity INTEGER NOT NULL CHECK(quantity >= 0))')


def add(db, sku, name, quantity):
    if not sku.strip() or not name.strip() or quantity < 0:
        raise ValueError('Невалидни данни')
    with db:
        db.execute('INSERT INTO stock VALUES (?, ?, ?)', (sku, name, quantity))


def move(db, sku, delta):
    with db:
        result = db.execute('UPDATE stock SET quantity = quantity + ? WHERE sku = ? AND quantity + ? >= 0', (delta, sku, delta))
        if result.rowcount != 1:
            raise ValueError('Непознат артикул или недостатъчна наличност')


def main():
    parser = argparse.ArgumentParser(description='Складови наличности')
    parser.add_argument('--db', default='inventory.db')
    commands = parser.add_subparsers(dest='command', required=True)
    p = commands.add_parser('add')
    p.add_argument('sku'); p.add_argument('name'); p.add_argument('quantity', type=int)
    p = commands.add_parser('move')
    p.add_argument('sku'); p.add_argument('delta', type=int)
    commands.add_parser('list')
    p = commands.add_parser('low'); p.add_argument('threshold', type=int)
    args = parser.parse_args()
    try:
        with closing(sqlite3.connect(args.db)) as db:
            init(db)
            if args.command == 'add':
                add(db, args.sku, args.name, args.quantity)
            elif args.command == 'move':
                move(db, args.sku, args.delta)
            else:
                rows = db.execute('SELECT * FROM stock ORDER BY sku') if args.command == 'list' else db.execute('SELECT * FROM stock WHERE quantity <= ? ORDER BY quantity, sku', (args.threshold,))
                for sku, name, quantity in rows:
                    print(f'{sku}\t{name}\t{quantity}')
    except (ValueError, sqlite3.Error) as exc:
        parser.exit(1, f'{exc}\n')


if __name__ == '__main__':
    main()
