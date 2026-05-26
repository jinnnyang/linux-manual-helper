---
title: "cdb_free(3): close constant databased - Linux man page"
source: "https://linux.die.net/man/3/cdb_free"
---

# cdb_free(3) - Linux man page

## Name

cdb_free - close a constant databased

## Syntax

**#include <cdb.h>**

int cdb_free(struct cdb * *c* );

## Description

**cdb_free** removes any memory mapping that cdb_init might have established.

It will not close the file descriptor that you passed to cdb_init or attempt to call free() on the struct cdb pointer.

## See Also

***cdb_free** (3)* , ***[cdb_read](https://linux.die.net/man/3/cdb_read)** (3)* , ***[cdb_find](https://linux.die.net/man/3/cdb_find)** (3)* , ***cdbmake** (1)*

## Referenced By

**[cdb_init](https://linux.die.net/man/3/cdb_init)** (3)