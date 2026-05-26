---
title: "cdb_keypos(3): position of key - Linux man page"
source: "https://linux.die.net/man/3/cdb_keypos"
---

# cdb_keypos(3) - Linux man page

## Name

cdb_keypos - get position of key

## Syntax

**#include <cdb.h>**

uint32 cdb_keypos(struct cdb * *c* );

## Description

**cdb_keypos** returns the position of the key cdb_firstkey or cdb_nextkey found.

Use cdb_keylen to get the length of the key.

## See Also

***[cdb_keylen](https://linux.die.net/man/3/cdb_keylen)** (3)* , ***[cdb_datapos](https://linux.die.net/man/3/cdb_datapos)** (3)* , ***[cdb_datalen](https://linux.die.net/man/3/cdb_datalen)** (3)*