---
title: "drop_database(7): remove database - Linux man page"
source: "https://linux.die.net/man/7/drop_database"
---

# drop_database(7) - Linux man page

## Name

DROP DATABASE - remove a database

## Synopsis

```
DROP DATABASE [ IF EXISTS ]  name
```

## Description

**DROP DATABASE** drops a database. It removes the catalog entries for the database and deletes the directory containing the data. It can only be executed by the database owner. Also, it cannot be executed while you or anyone else are connected to the target database. (Connect to postgres or any other database to issue this command.)

**DROP DATABASE** cannot be undone. Use it with care!

## Parameters

**IF EXISTS**

: Do not throw an error if the database does not exist. A notice is issued in this case.

*name*

The name of the database to remove.

## Notes

**DROP DATABASE** cannot be executed inside a transaction block.

This command cannot be executed while connected to the target database. Thus, it might be more convenient to use the program dropdb [ **[dropdb](https://linux.die.net/man/1/dropdb)** (1)] instead, which is a wrapper around this command.

## Compatibility

There is no **DROP DATABASE** statement in the SQL standard.

## See Also

CREATE DATABASE [ **[create_database](https://linux.die.net/man/7/create_database)** (7)]

## Referenced By

**[alter_database](https://linux.die.net/man/7/alter_database)** (7)