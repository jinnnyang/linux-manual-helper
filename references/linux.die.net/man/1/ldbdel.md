---
title: "ldbdel(1): program for deleting LDB records - Linux man page"
source: "https://linux.die.net/man/1/ldbdel"
---

# ldbdel(1) - Linux man page

## Name

ldbdel - Command-line program for deleting LDB records

## Synopsis

**ldbdel** [-h] [-H LDB-URL] [dn] [...]

## Description

ldbdel deletes records from an **[ldb](https://linux.die.net/man/3/ldb)** (3) database. It deletes the records identified by the dn's specified on the command-line.

ldbdel uses either the database that is specified with the -H option or the database specified by the LDB_URL environment variable.

## Options

-h

: Show list of available options.

-H <ldb-url>
: LDB URL to connect to. See **[ldb](https://linux.die.net/man/3/ldb)** (3) for details.

## Environment

LDB_URL

: LDB URL to connect to (can be overrided by using the -H command-line option.)

## Version

This man page is correct for version 4.0 of the Samba suite.

## See Also

**[ldb](https://linux.die.net/man/3/ldb)** (3), ldbmodify, ldbadd, **[ldif](https://linux.die.net/man/5/ldif)** (5)

## Author

ldb was written by **Andrew Tridgell** [1] .

If you wish to report a problem or make a suggestion then please see the **[http://ldb.samba.org/](http://ldb.samba.org/)** web site for current contact and maintainer information.

ldbdel was written by Andrew Tridgell.

This manpage was written by Jelmer Vernooij.

## Notes

1.

Andrew Tridgell
: [http://samba.org/~tridge/](http://samba.org/~tridge/)

## Referenced By

**[ldb3edit](https://linux.die.net/man/1/ldb3edit)** (1), **[ldbedit](https://linux.die.net/man/1/ldbedit)** (1)