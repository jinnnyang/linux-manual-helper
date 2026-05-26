---
title: "cdb_datalen(3): length of data - Linux man page"
source: "https://linux.die.net/man/3/cdb_datalen"
---

# cdb_datalen(3) - Linux man page

## Name

cdb_datalen - get length of data

## Syntax

**#include <cdb.h>**

unsigned int cdb_datalen(struct cdb * *c* );

## Description

**cdb_datalen** returns the length of the data associated with the last key you looked up with cdb_find or cdb_findnext.

Use cdb_datapos to get the position of the data.

## See Also

***[cdb_datapos](https://linux.die.net/man/3/cdb_datapos)** (3)* , ***[cdb_keylen](https://linux.die.net/man/3/cdb_keylen)** (3)* , ***[cdb_keypos](https://linux.die.net/man/3/cdb_keypos)** (3)*