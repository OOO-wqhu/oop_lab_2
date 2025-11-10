from typing import List, Dict, Callable, Any
import csv

ALIAS_MAP = {
    'lat': 'latitude',
    'latitude': 'latitude',
    'lon': 'longitude',
    'long': 'longitude',
    'longitude': 'longitude',
    'temp': 'temperature',
    'temperature': 'temperature',
    'temperaturec': 'temperature',
    'city': 'city',
    'town': 'city',
    'country': 'country'
}

def normalize_header(h: str) -> str:
    if h is None:
        return h
    key = h.strip().lower().replace(' ', '').replace('_','')
    return ALIAS_MAP.get(key, key)

class Table:
    def __init__(self, headers: List[str], rows: List[Dict[str, Any]]):
        self.headers = headers
        self.rows = rows

    @classmethod
    def from_csv(cls, path: str, encoding='utf-8'):
        with open(path, newline='', encoding=encoding) as f:
            reader = csv.DictReader(f)
            raw_fieldnames = reader.fieldnames or []
            header_map = {}
            for h in raw_fieldnames:
                header_map[h] = normalize_header(h)
            headers = list(header_map.values())
            rows = []
            for raw in reader:
                r = {}
                for orig, val in raw.items():
                    norm = header_map.get(orig)
                    if val is None:
                        r[norm] = None
                        continue
                    v = val.strip()
                    if v == '':
                        r[norm] = None
                        continue
                    try:
                        if '.' in v:
                            num = float(v)
                        else:
                            num = int(v)
                        r[norm] = num
                    except:
                        r[norm] = v
                rows.append(r)
        return cls(headers, rows)

    def __len__(self):
        return len(self.rows)

    def max(self, column: str):
        vals = [r[column] for r in self.rows if r.get(column) is not None]
        return max(vals) if vals else None

    def min(self, column: str):
        vals = [r[column] for r in self.rows if r.get(column) is not None]
        return min(vals) if vals else None

    def where(self, predicate: Callable[[Dict[str,Any]], bool]):
        return Table(self.headers, [r for r in self.rows if predicate(r)])

    def select(self, *columns: str):
        headers = list(columns)
        rows = [{c: r.get(c) for c in columns} for r in self.rows]
        return Table(headers, rows)

    def to_list(self):
        return self.rows

    def first(self):
        return self.rows[0] if self.rows else None

    def __repr__(self):
        return f"Table(rows={len(self.rows)}, headers={self.headers})"
