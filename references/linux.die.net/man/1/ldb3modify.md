---
title: "ldb3modify(1): Modify records in LDB database - Linux man page"
source: "https://linux.die.net/man/1/ldb3modify"
---

# ldb3modify(1) - Linux man page

## Name

ldbmodify - Modify records in a LDB database

## Synopsis

ldbmodify [-H LDB-URL] [ldif-file]

## Description

ldbmodify changes, adds and deletes records in a LDB database. The changes that should be made to the LDB database are read from the specified LDIF-file. If - is specified as the filename, input is read from stdin.

For now, see **[ldapmodify](https://linux.die.net/man/1/ldapmodify)** (1) for details on the LDIF file format.

## Options

-H <ldb-url>

: LDB URL to connect to. See **ldb** (7) for details.

## Environment

LDB_URL

: LDB URL to connect to (can be overrided by using the -H command-line option.)

## Version

This man page is correct for version 4.0 of the Samba suite.

## See Also

**ldb** (7), ldbedit

## Author

ldb was written by Andrew Tridgell.

If you wish to report a problem or make a suggestion then please see the : [http://ldb.samba.org/](http://ldb.samba.org/) web site for current contact and maintainer information.

This manpage was written by Jelmer Vernooij.