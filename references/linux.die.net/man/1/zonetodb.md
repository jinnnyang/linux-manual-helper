---
title: "zonetodb(1): make PostgreSQL table from zone - Linux man page"
source: "https://linux.die.net/man/1/zonetodb"
---

# zonetodb(1) - Linux man page

## Name

zonetodb - Generate a PostgreSQL table from a zone.

## Synopsis

**zonetodb origin file dbname dbtable**

## Description

zonetodb parses DNS zone file and creates table in selected database for use with PostgreSQL BIND SDB driver.

**zone**

> Zone origin, eg "pgdb.net."

**file**

> Master zone database file, eg. pgdb.net.db

**dbname**

> Name of PostgreSQL database (database must exist)

**dbtable**

> Name of table in database

## Exit Status

Exits with 0 on success or 1 on failure.

## See Also

***[named](https://linux.die.net/man/8/named)** (8)*

## Copyright

Copyright © 2004, 2005, 2007-2009 Internet Systems Consortium, Inc. ("ISC")  
Copyright © 2000, 2001 Internet Software Consortium.