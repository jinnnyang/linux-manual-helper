---
title: cp_db_connection_set_autocommit(3) - Linux man page
source: "https://linux.die.net/man/3/cp_db_connection_set_autocommit"
---

# cp_db_connection_set_autocommit(3) - Linux man page

## Name

cp_db_connection_set_autocommit - set a connection's autocommit behavior

## Synopsis

#include <cprops/db.h>

**void cp_db_connection_set_autocommit(cp_db_connection *** *conn* **, int** *state* **);**

## Description

**cp_db_connection_set_autocommit** sets autocommit off if *state* is zero or on if it is non-zero.