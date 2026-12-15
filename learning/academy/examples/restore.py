import sqlite3
import tempfile
import time
from contextlib import closing
from pathlib import Path

with tempfile.TemporaryDirectory() as folder:
    root = Path(folder)
    with closing(sqlite3.connect(root / "source.db")) as src, closing(sqlite3.connect(root / "backup.db")) as backup:
        src.execute("create table items(id integer primary key)")
        src.executemany("insert into items values (?)", [(1,), (2,), (3,)])
        src.commit()
        src.backup(backup)
        src.execute("delete from items where id=1")
        src.commit()
        start = time.monotonic()
        with closing(sqlite3.connect(root / "restored.db")) as restored:
            backup.backup(restored)
            assert restored.execute("pragma integrity_check").fetchone() == ("ok",)
            assert restored.execute("select count(*) from items").fetchone() == (3,)
        print(f"restore verified: 3 rows, {time.monotonic()-start:.4f}s")
