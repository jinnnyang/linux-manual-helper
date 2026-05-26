---
title: "pg_lo_creat(7): create large object - Linux man page"
source: "https://linux.die.net/man/7/pg_lo_creat"
---

# pg_lo_creat(7) - Linux man page

## Name

pg_lo_creat - create a large object

## Synopsis

```
pg_lo_creat  conn mode
```

## Description

**pg_lo_creat** creates a large object.

## Arguments

*conn*

The handle of a connection to the database in which to create the large object.

*mode*

The access mode for the large object. It can be any or'ing together of INV_READ and INV_WRITE. The ''or'' operator is |. For example:
: [pg_lo_creat $conn "INV_READ|INV_WRITE"]

## Return Value

The OID of the large object created.