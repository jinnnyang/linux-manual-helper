---
title: "sfparse(1): string file parse - Linux man page"
source: "https://linux.die.net/man/1/sfparse"
---

# sfparse(1) - Linux man page

## Name

sfparse - string file parse

## Synopsis

**sfparse** [ *--utf8* | *--unicode* ] *filename*

## Description

This tool has two different functions. When invoked with just a filename as argument, it checks that a file is a valid strings-file, which basically amounts to seeing whether the file is in proper serialized NSDictionary format (type " *defaults plist* " for info on this).

On the other hand, if one of the two options is given, no such checking is performed, but the file IS converted into the named encoding.

## Options

**--unicode** - convert an ASCII or UTF8 file to Unicode

**--utf8** - convert an ASCII or Unicode to UTF8

## History

Written in 1999.

This manual page first appeared in gnustep-base 1.9.2 (March 2004).

## Authors

**sfparse** was written by Richard Frith-McDonald <[rfm@gnu.org](mailto:rfm@gnu.org)>