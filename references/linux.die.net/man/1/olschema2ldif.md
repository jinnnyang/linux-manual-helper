---
title: olschema2ldif(1) - Linux man page
source: "https://linux.die.net/man/1/olschema2ldif"
---

# olschema2ldif(1) - Linux man page

## Name

oLschema2ldif - Converts LDAP schema's to LDB-compatible LDIF

## Synopsis

**oLschema2ldif** [-I INPUT-FILE] [-O OUTPUT-FILE]

## Description

oLschema2ldif is a simple tool that converts standard OpenLDAP schema files to a LDIF format that is understood by LDB.

## Options

-I input-file

: OpenLDAP schema to read. If none are specified, the schema file will be read from standard input.

-O output-file
: File to write ldif version of schema to.

## Version

This man page is correct for version 4.0 of the Samba suite.

## See Also

**ldb** (7), ldbmodify, ldbdel, **[ldif](https://linux.die.net/man/5/ldif)** (5)

## Author

ldb was written by **Andrew Tridgell** [1] . oLschema2ldif was written by **Simo Sorce** [2] .

If you wish to report a problem or make a suggestion then please see the **[http://ldb.samba.org/](http://ldb.samba.org/)** web site for current contact and maintainer information.

## Notes

1.

Andrew Tridgell
: [http://samba.org/~tridge/](http://samba.org/~tridge/)

2.

Simo Sorce
: [mailto:idra@samba.org](mailto:idra@samba.org)