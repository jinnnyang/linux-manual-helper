---
title: "ldbadd(1): utility for adding records to LDB - Linux man page"
source: "https://linux.die.net/man/1/ldbadd"
---

# ldbadd(1) - Linux man page

## Name

ldbadd - Command-line utility for adding records to an LDB

## Synopsis

**ldbadd** [-h] [-H LDB-URL] [ldif-file1] [ldif-file2] [...]

## Description

ldbadd adds records to an **[ldb](https://linux.die.net/man/3/ldb)** (3) database. It reads the **[ldif](https://linux.die.net/man/5/ldif)** (5) files specified on the command line and adds the records from these files to the LDB database, which is specified by the -H option or the LDB_URL environment variable.

If - is specified as a ldb file, the ldif input is read from standard input.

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

**[ldb](https://linux.die.net/man/3/ldb)** (3), ldbmodify, ldbdel, **[ldif](https://linux.die.net/man/5/ldif)** (5)

## Author

ldb was written by **Andrew Tridgell** [1] .

If you wish to report a problem or make a suggestion then please see the **[http://ldb.samba.org/](http://ldb.samba.org/)** web site for current contact and maintainer information.

This manpage was written by Jelmer Vernooij.

## Notes

1.

Andrew Tridgell
: [http://samba.org/~tridge/](http://samba.org/~tridge/)