---
title: "pg_lo_unlink(7): delete large object - Linux man page"
source: "https://linux.die.net/man/7/pg_lo_unlink"
---

# pg_lo_unlink(7) - Linux man page

## Name

pg_lo_unlink - delete a large object

## Synopsis

```
pg_lo_unlink  conn loid
```

## Description

**pg_lo_unlink** deletes the specified large object.

## Arguments

*conn*

The handle of a connection to the database in which the large object exists.

*loid*

The OID of the large object.

## Return Value

None