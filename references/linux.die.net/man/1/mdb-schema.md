---
title: "mdb-schema(1): make schema creation DDL - Linux man page"
source: "https://linux.die.net/man/1/mdb-schema"
---

# mdb-schema(1) - Linux man page

## Name

**mdb-schema** - Generate schema creation DDL

## Synopsis

```
mdb-schema [ -N  <namespace>] [ -S ] [ -T  <table>] <database> [<backend>]
```

## Description

mdb-schema is a utility program distributed with MDB Tools.

It produces DDL (data definition language) output for the given database. This can be passed to another database to create a replica of the original access table format.

## Options

**-N**

Prefix identifiers with namespace

**-S**

Sanitize names (replace spaces etc. with underscore)

**-T**

Single table option. Create schema for this table only.
**backend**
: Specifies target DDL dialect. Supported values are access, sybase, oracle, and postgres. If not specified the generated DDL will be in access format.

## Notes

## History

mdb-schema first appeared in MDB Tools 0.1

## Authors

The mdb-schema utility was written by Brian Bruns

## Bugs

Relationships and other features may not be supported by all databases. Access datatypes are mapped to their closest counterparts in the target backend. This may not always yield an exact fit.