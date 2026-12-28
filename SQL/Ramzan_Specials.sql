-- create database ramzan_special;
-- show databases
use ramzan_special;
/*
create table Arders(
	invoice_no int(20) primary key auto_increment,
	pid int unique,
	pname varchar(50) not null,
	pqty decimal(15,2) not null check(pqty>0 and pqty<=100),
	pprice decimal(10,2) not null check(pprice>0),
	cust_id char(10) not null,
	cust_city varchar(60) not null default "Malegaon",
	dop timestamp default current_timestamp) auto_increment=910700;
*/
describe Arders;

-- 1. --
-- INSERT INTO Arders(pid,pname,pqty,pprice,cust_id) values(100,"Angoori",10,50,"A10002");
-- SELECT * FROM Arders

-- 2. --
-- select pname, pprice from Arders 

-- 3. --
-- SELECT * FROM Arders
-- where cust_city='Mumbai'

-- 4. --
-- select pname, pprice from Arders
-- where cust_city='Mumbai'

-- 5. --
-- select invoice_no, cust_id from Arders
-- where cust_id='A10793' and cust_city='Mumbai';

-- 6. --
-- SELECT * FROM Arders
-- where pqty<=5;

-- 7. --
-- SELECT * FROM Arders
-- ORDER BY pid asc;

-- 8. --
-- SELECT * FROM Arders
-- ORDER BY pqty desc, pprice asc;

-- 9. --
-- SELECT * FROM Arders
-- LIMIT 3;

