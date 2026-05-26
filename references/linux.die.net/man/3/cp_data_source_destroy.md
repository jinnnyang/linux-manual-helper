---
title: cp_data_source_destroy(3) - Linux man page
source: "https://linux.die.net/man/3/cp_data_source_destroy"
---

# cp_data_source_destroy(3) - Linux man page

## Name

cp_data_source_destroy - release a database connection factory

## Synopsis

#include <cprops/db.h>

**void cp_data_source_destroy(cp_data_source *** *data_source* **);**

## Description

**cp_data_source_destroy** releases the memory associated with a **cp_data_source** connection factory.

## See Also

***[cp_dbms_get_data_source](https://linux.die.net/man/3/cp_dbms_get_data_source)** (3)* , ***[cp_db_postgres](https://linux.die.net/man/3/cp_db_postgres)** (3)* , ***[cp_db_mysql](https://linux.die.net/man/3/cp_db_mysql)** (3)*

## Referenced By

**[cp_dbms](https://linux.die.net/man/3/cp_dbms)** (3)