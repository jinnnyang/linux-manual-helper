---
title: ldbrename(1) - Linux man page
source: "https://linux.die.net/man/1/ldbrename"
---

# ldbrename(1) - Linux man page

## Name

ldbrename - Edit LDB databases using your favorite editor

## Synopsis

**ldbrename** [-h] [-o options] {olddn} {newdb}

## Description

ldbrename is a utility that allows you to rename trees in an LDB database based by DN. This utility takes two arguments: the original DN name of the top element and the DN to change it to.

## Options

-h

: Show list of available options.

-H <ldb-url>
: LDB URL to connect to. See **[ldb](https://linux.die.net/man/3/ldb)** (3) for details.

-o options
: Extra ldb options, such as modules.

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