---
title: ldb3search(1) - Linux man page
source: "https://linux.die.net/man/1/ldb3search"
---

# ldb3search(1) - Linux man page

## Name

ldbsearch - Search for records in a LDB database

## Synopsis

ldbsearch [-h] [-s base|one|sub] [-b basedn] [-i] [-H LDB-URL] [expression] [attributes]

## Description

ldbsearch searches a LDB database for records matching the specified expression (see the **[ldapsearch](https://linux.die.net/man/1/ldapsearch)** (1) manpage for a description of the expression format). For each record, the specified attributes are printed.

## Options

-h

: Show list of available options.

-H <ldb-url>
: LDB URL to connect to. See **ldb** (7) for details.

-s one|sub|base
: Search scope to use. One-level, subtree or base.

-i
: Read search expressions from stdin.

-b basedn
: Specify Base DN to use.

## Environment

LDB_URL

: LDB URL to connect to (can be overrided by using the -H command-line option.)

## Version

This man page is correct for version 4.0 of the Samba suite.

## See Also

**ldb** (7), **[ldbedit](https://linux.die.net/man/1/ldbedit)** (1)

## Author

ldb was written by Andrew Tridgell.

If you wish to report a problem or make a suggestion then please see the : [http://ldb.samba.org/](http://ldb.samba.org/) web site for current contact and maintainer information.

This manpage was written by Jelmer Vernooij.