---
title: "cdb_datapos(3): position of data - Linux man page"
source: "https://linux.die.net/man/3/cdb_datapos"
---

# cdb_datapos(3) - Linux man page

## Name

cdb_datapos - get position of data

## Syntax

**#include <cdb.h>**

uint32 cdb_datapos(struct cdb * *c* );

## Description

**cdb_datapos** returns the position of the data associated with the last key you looked up using cdb_find or cdb_findnext.

Use cdb_datalen to get the length of the data.

## See Also

***[cdb_datalen](https://linux.die.net/man/3/cdb_datalen)** (3)* , ***[cdb_keypos](https://linux.die.net/man/3/cdb_keypos)** (3)* , ***[cdb_keylen](https://linux.die.net/man/3/cdb_keylen)** (3)*