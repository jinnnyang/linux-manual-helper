---
title: "snmpa_local_db(3): SNMP built-in database - Linux man pagetemu"
source: "https://linux.die.net/man/3/snmpa_local_db"
---

# snmpa_local_db(3) - Linux man page

## Name

snmpa_local_db - The SNMP built-in database

## Description

'9wuvb$&56533>!=|vqc)!273794&4*'76455ptpf/%72;27?45!=wu}a($160016>7&bgipf+!3=04170:%9aihwc)!7277?606'9wuvb$&03134576*>bgipf+!3=062650%9szqa*'7631??13$?ebkpb$&031031;5*>bgipf+!3=25>14;%9aihwc)!7253:043'9efotm(&2056474=&>`dopb/%!=nehu`/!361>5109&>rwvf+!3=37>00:%95u"]" data-creative-load-listener=""> temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESENq8MDEG4_5_3pqi4FFXwXE&pixel=true) ![https://img.kwcdn.com/product/fancy/90aca99a-2ed6-4ca9-abfa-c9c3f714eb76.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/90aca99a-2ed6-4ca9-abfa-c9c3f714eb76.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/0dba79443be04f109bd6fb2128ce4a7c-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/0dba79443be04f109bd6fb2128ce4a7c-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/182de8ad-9a84-4667-b31b-326063c902d3.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/182de8ad-9a84-4667-b31b-326063c902d3.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/babc11714b7540ab98936611467c5392-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/babc11714b7540ab98936611467c5392-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1)

The module *snmpa_local_db* contains functions for implementing tables (and variables) using the SNMP built-in database. The database exists in two instances, one volatile and one persistent. The volatile database is implemented with ets. The persistent database is implemented with dets.

There is a scaling problem with this database.

> *
> : Insertions and deletions are inefficient for large tables.

This problem is best solved by using Mnesia instead.

The following functions describe the interface to *snmpa_local_db* . Each function has a Mnesia equivalent. The argument *NameDb* is a tuple *{Name, Db}* where *Name* is the symbolic name of the managed object (as defined in the MIB), and *Db* is either *volatile* or *persistent* . *mnesia* is not possible since all these functions are *snmpa_local_db* specific.

## Common Data Types

In the functions defined below, the following types are used:

> *
> : *NameDb = {Name, Db}*
> 
> *
> : *Name = atom(), Db = volatile | persistent*
> 
> *
> : *RowIndex = [int()]*
> 
> *
> : *Cols = [Col] | [{Col, Value}], Col = int(), Value = term()*

where *RowIndex* denotes the last part of the OID, that specifies the index of the row in the table. *Cols* is a list of column numbers in case of a get operation, and a list of column numbers and values in case of a set operation.

## Exports

dump() -> ok | {error, Reason}

> Types:
> : 
>   Reason = term()

> This function can be used to manually dump the database to file.

match(NameDb, Pattern)

> Performs an ets/dets matching on the table. See Stdlib documentation, module ets, for a description of *Pattern* and the return values.

print()  
print(TableName)  
print(TableName, Db)

> Types:
> : 
>   TableName = atom()

> Prints the contents of the database on screen. This is useful for debugging since the *STANDARD-MIB* and *OTP-SNMPEA-MIB* (and maybe your own MIBs) are stored in *snmpa_local_db* .
> 
> *TableName* is an atom for a table in the database. When no name is supplied, the whole database is shown.

table_create(NameDb) -> bool()

> Creates a table. If the table already exist, the old copy is destroyed.
> 
> Returns *false* if the *NameDb* argument is incorrectly specified, *true* otherwise.

table_create_row(NameDb, RowIndex, Row) -> bool()

> Types:
> : 
>   Row = {Val1, Val2, ..., ValN}  
>   Val1 = Val2 = ... = ValN = term()

> Creates a row in a table. *Row* is a tuple with values for all columns, including the index columns.

table_delete(NameDb) -> void()

> Deletes a table.

table_delete_row(NameDb, RowIndex) -> bool()

> Deletes the row in the table.

table_exists(NameDb) -> bool()

> Checks if a table exists.

table_get_row(NameDb, RowIndex) -> Row | undefined

> Types:
> : 
>   Row = {Val1, Val2, ..., ValN}  
>   Val1 = Val2 = ... = ValN = term()

> *Row* is a tuple with values for all columns, including the index columns.

## See Also

***[ets](https://linux.die.net/man/3/ets)** (3)* , ***[dets](https://linux.die.net/man/3/dets)** (3)* , ***[snmp_generic](https://linux.die.net/man/3/snmp_generic)** (3)*