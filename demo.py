import sqlite3

db = sqlite3.connect(":memory:")
db.executescript("""
create table customers (id text primary key, segment text, email text);
create table receipt_lines (
  receipt text, line integer, customer text, cents integer, primary key(receipt,line)
);
insert into customers values ('C1','member','synthetic@example.invalid');
insert into receipt_lines values ('R1',1,'C1',500),('R1',2,'C1',200),
 ('R2',1,'C1',-100),('R3',1,'unknown',300);
create view approved_sales as
select coalesce(segment,'unassigned') as segment,
       sum(case when cents>0 then cents else 0 end) as gross_cents,
       sum(case when cents<0 then -cents else 0 end) as refund_cents,
       sum(cents) as net_cents,
       count(distinct receipt) as receipts
from receipt_lines left join customers on customer=customers.id
group by coalesce(segment,'unassigned');
""")
query = db.execute("select * from approved_sales order by segment")
assert [x[0] for x in query.description] == [
    'segment','gross_cents','refund_cents','net_cents','receipts']
rows = query.fetchall()
assert rows == [('member',700,100,600,2),('unassigned',300,0,300,1)]
for row in rows:
    print(row)
