import sqlite3
from contextlib import closing
with closing(sqlite3.connect(":memory:")) as c:
    c.execute("create table events(id text primary key, amount integer not null)")
    for event in [("A",10),("B",20),("A",10)]:
        with c:
            c.execute("insert into events values (?,?) on conflict(id) do nothing", event)
    count, total = c.execute("select count(*),sum(amount) from events").fetchone()
    assert (count,total)==(2,30)
    print(f"events={count} total={total}")
