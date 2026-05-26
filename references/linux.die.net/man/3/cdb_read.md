---
title: "cdb_read(3): read bytes from constant database - Linux man page"
source: "https://linux.die.net/man/3/cdb_read"
---

# cdb_read(3) - Linux man page

## Name

cdb_read - read bytes from a constant database

## Syntax

**#include <cdb.h>**  
**#include <uint32.h>**

int cdb_read(struct cdb * *c* ,char * *buf* ,unsigned long int *len* ,uint32 *position* );

## Description

**cdb_read** reads *len* bytes starting at *position* from *c* to buf. You can use cdb_datapos or cdb_keypos to get *position* and cdb_datalen and cdb_keylen to get *len* .

*buf* needs to point to a memory region large enough to hold *len* bytes.

## Return Value

**cdb_read** returns 0 if everything went well, or -1 on error (setting *errno* appropriately.

## See Also

***[cdb_find](https://linux.die.net/man/3/cdb_find)** (3)* , ***[cdb_init](https://linux.die.net/man/3/cdb_init)** (3)* , ***[cdb_free](https://linux.die.net/man/3/cdb_free)** (3)* , ***cdbmake** (1)*