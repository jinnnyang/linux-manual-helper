---
title: "drop_schema(7): remove schema - Linux man page"
source: "https://linux.die.net/man/7/drop_schema"
---

# drop_schema(7) - Linux man page

## Name

DROP SCHEMA - remove a schema

## Synopsis

```
DROP SCHEMA [ IF EXISTS ]  name  [, ...] [ CASCADE | RESTRICT ]
```

## Description

**DROP SCHEMA** removes schemas from the database.

A schema can only be dropped by its owner or a superuser. Note that the owner can drop the schema (and thereby all contained objects) even if he does not own some of the objects within the schema.

## Parameters

**IF EXISTS**

: Do not throw an error if the schema does not exist. A notice is issued in this case.

*name*

The name of a schema.
**CASCADE**
: Automatically drop objects (tables, functions, etc.) that are contained in the schema.

**RESTRICT**
: Refuse to drop the schema if it contains any objects. This is the default.

## Examples

To remove schema mystuff from the database, along with everything it contains:

```
DROP SCHEMA mystuff CASCADE;
```

## Compatibility

**DROP SCHEMA** is fully conforming with the SQL standard, except that the standard only allows one schema to be dropped per command, and apart from the IF EXISTS option, which is a PostgreSQL extension.

## See Also

ALTER SCHEMA [ **[alter_schema](https://linux.die.net/man/7/alter_schema)** (7)], CREATE SCHEMA [ **[create_schema](https://linux.die.net/man/7/create_schema)** (7)]