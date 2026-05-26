---
title: "cdb_init(3): open constant database - Linux man page"
source: "https://linux.die.net/man/3/cdb_init"
---

# cdb_init(3) - Linux man page

## Name

cdb_init - open a constant database

## Syntax

**#include <cdb.h>**

int cdb_init(struct cdb * *c* ,int *fd* );

## Description

**cdb_init** places information about *fd* into a struct cdb variable *c* . *fd* has to be a seekable file previously opened for reading.

On systems that support mmap, cdb_init will try to map the whole constant database into memory.

The inverse operation to cdb_init is cdb_free.

## See Also

***[cdb_free](https://linux.die.net/man/3/cdb_free)** (3)* , ***[cdb_read](https://linux.die.net/man/3/cdb_read)** (3)* , ***[cdb_find](https://linux.die.net/man/3/cdb_find)** (3)* , ***cdbmake** (1)*