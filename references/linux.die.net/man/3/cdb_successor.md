---
title: "cdb_successor(3): find next record - Linux man page"
source: "https://linux.die.net/man/3/cdb_successor"
---

# cdb_successor(3) - Linux man page

## Name

cdb_successor - find next record

## Syntax

**#include <cdb.h>**

int cdb_successor(struct cdb * *c* ,char * *key* ,unsigned long int *klen* );

## Description

**cdb_successor** finds the record that follows *key* . If *key* is NULL, cdb_successor finds the first record.

**NOTE!** The database must not contain keys with more than one associated record or this API will lead to infinite loops! Use cdb_firstkey and cdb_nextkey instead.

You can use cdb_datapos or cdb_keypos to get *position* and cdb_datalen and cdb_keylen to get *len* .

## See Also

***[cdb_firstkey](https://linux.die.net/man/3/cdb_firstkey)** (3)* , ***[cdb_nextkey](https://linux.die.net/man/3/cdb_nextkey)** (3)*