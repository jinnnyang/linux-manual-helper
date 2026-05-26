---
title: "dbs_empty(1): Empty SQL Databases - Linux man page"
source: "https://linux.die.net/man/1/dbs_empty"
---

# dbs_empty(1) - Linux man page

## Name

dbs_empty - Empty SQL Databases

## Description

dbs_empty is an utility that **completely erases** any data from a given SQL database.

## Command Line Parameters

Required command line parameters are the DBI driver ("Pg" for Postgres or "mysql" for MySQL) and the database name. The third parameter is optionally and specifies the database user and/or the host where the database resides ("racke", "[racke@linuxia.de](mailto:racke@linuxia.de)" or "@linuxia.de").

## Command Line Options

**--exclude-matching-tables=REGEXP**

Excludes any table matching the regular expression REGEXP from dumping.

**-t, --tables**

Remove tables from database too.

## Author

Stefan Hornburg (Racke), [racke@linuxia.de](mailto:racke@linuxia.de)

## See Also

**[perl](https://linux.die.net/man/1/perl)** (1), *DBIx::Easy* (3)