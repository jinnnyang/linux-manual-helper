---
title: "pg_lo_import(7): import large object from file - Linux man page"
source: "https://linux.die.net/man/7/pg_lo_import"
---

# pg_lo_import(7) - Linux man page

## Name

pg_lo_import - import a large object from a file

## Synopsis

```
pg_lo_import  conn filename
```

## Description

**pg_lo_import** reads the specified file and places the contents into a new large object.

## Arguments

*conn*

The handle of a connection to the database in which to create the large object.
*filename*
: Specified the file from which to import the data.

## Return Value

The OID of the large object created.

## Notes

**pg_lo_import** must be called within a **BEGIN** / **COMMIT** transaction block.