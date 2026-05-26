---
title: "cdb_keylen(3): length of key - Linux man page"
source: "https://linux.die.net/man/3/cdb_keylen"
---

# cdb_keylen(3) - Linux man page

## Name

cdb_keylen - get length of key

## Syntax

**#include <cdb.h>**

unsigned int cdb_keylen(struct cdb * *c* );

## Description

**cdb_keylen** returns the length of the key cdb_firstkey or cdb_nextkey found.

Use cdb_keypos to get the position of the key.

## See Also

***[cdb_keypos](https://linux.die.net/man/3/cdb_keypos)** (3)* , ***[cdb_datalen](https://linux.die.net/man/3/cdb_datalen)** (3)* , ***[cdb_datapos](https://linux.die.net/man/3/cdb_datapos)** (3)*