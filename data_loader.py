from typing import Any
from table import Table

class DataLoader:
    def __init__(self, path: str):
        self.path = path

    def load_table(self) -> Table:
        return Table.from_csv(self.path)
