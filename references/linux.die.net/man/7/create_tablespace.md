---
title: "create_tablespace(7): define new tablespace - Linux man page"
source: "https://linux.die.net/man/7/create_tablespace"
---

# create_tablespace(7) - Linux man page

## Name

CREATE TABLESPACE - define a new tablespace

## Synopsis

```
CREATE TABLESPACE  tablespacename  [ OWNER  username  ] LOCATION ' directory '
```

## Description

**CREATE TABLESPACE** registers a new cluster-wide tablespace. The tablespace name must be distinct from the name of any existing tablespace in the database cluster.

A tablespace allows superusers to define an alternative location on the file system where the data files containing database objects (such as tables and indexes) can reside.

A user with appropriate privileges can pass *tablespacename* to **CREATE DATABASE** , **CREATE TABLE** , **CREATE INDEX** or **ADD CONSTRAINT** to have the data files for these objects stored within the specified tablespace.

## Parameters

*tablespacename*

: The name of a tablespace to be created. The name cannot begin with pg_, as such names are reserved for system tablespaces.

*username*
: The name of the user who will own the tablespace. If omitted, defaults to the user executing the command. Only superusers can create tablespaces, but they can assign ownership of tablespaces to non-superusers.

*directory*
: The directory that will be used for the tablespace. The directory must be empty and must be owned by the PostgreSQL system user. The directory must be specified by an absolute path name.

## Notes

Tablespaces are only supported on systems that support symbolic links.

**CREATE TABLESPACE** cannot be executed inside a transaction block.

## Examples

Create a tablespace dbspace at /data/dbs:

```
CREATE TABLESPACE dbspace LOCATION '/data/dbs';
```

Create a tablespace indexspace at /data/indexes owned by user genevieve:

```
CREATE TABLESPACE indexspace OWNER genevieve LOCATION '/data/indexes';
```

## Compatibility

**CREATE TABLESPACE** is a PostgreSQL extension.

## See Also

CREATE DATABASE [ **[create_database](https://linux.die.net/man/7/create_database)** (7)], CREATE TABLE [ **[create_table](https://linux.die.net/man/7/create_table)** (7)], CREATE INDEX [ **[create_index](https://linux.die.net/man/7/create_index)** (7)], DROP TABLESPACE [ **[drop_tablespace](https://linux.die.net/man/7/drop_tablespace)** (7)], ALTER TABLESPACE [ **[alter_tablespace](https://linux.die.net/man/7/alter_tablespace)** (7)]

## Referenced By

**[alter_database](https://linux.die.net/man/7/alter_database)** (7), **[alter_index](https://linux.die.net/man/7/alter_index)** (7), **[alter_table](https://linux.die.net/man/7/alter_table)** (7)