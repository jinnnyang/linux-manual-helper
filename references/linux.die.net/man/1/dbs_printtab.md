---
title: dbs_printtab(1) - Linux man page
source: "https://linux.die.net/man/1/dbs_printtab"
---

# dbs_printtab(1) - Linux man page

## Name

dbs_printtab - Prints SQL table data on standard output

## Description

dbs_printtab is an utility to print SQL table data on standard output. dbs_printtab asks for a password if necessary.

## Command Line Parameters

Required command line parameters are the DBI driver ("Pg" for Postgres or "mysql" for MySQL), the database name and the table name. The fourth parameter is optionally and specifies the database user and/or the host where the database resides ("racke", "[racke@linuxia.de](mailto:racke@linuxia.de)" or "@linuxia.de").

## Command Line Options

**-c=COLUMN[,COLUMN], --columns=COLUMN[,COLUMN]**

The output is restricted to the given COLUMN arguments.

**--sort=KEY[,KEY]**

The output is sorted by the KEY arguments.

## Bugs

msql is not fully supported.

## Author

Stefan Hornburg (Racke), [racke@linuxia.de](mailto:racke@linuxia.de)

## See Also

**[perl](https://linux.die.net/man/1/perl)** (1), *DBIx::Easy* (3)