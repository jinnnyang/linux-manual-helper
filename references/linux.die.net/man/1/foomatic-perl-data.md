---
title: foomatic-perl-data(1) - Linux man page
source: "https://linux.die.net/man/1/foomatic-perl-data"
---

# foomatic-perl-data(1) - Linux man page

## Name

foomatic-perl-data - generate Perl data structures from XML

## Synopsis

**foomatic-perl-data** [ *-O* ] [ *-C* ] [ *-P* ] [ *-D* ] [ *-o option=setting* ] [ *-o ...* ] [ *-v* ] [ *filename* ]

**Options**

**-O** Parse overview XML data

**-C** Parse printer/driver combo XML data (default)

**-P** Parse printer entry XML data

**-D** Parse driver entry XML data

**-o** *option=setting* Default option settings for the generated Perl data (combo only)

**-v** Verbose (debug) mode

**filename** Read input from a file and not from standard input

## Exit Status

**foomatic-perl-data** returns ...

## Author

Manfred Wassmann < *[manolo@NCC-1701.B.Shuttle.de](mailto:manolo@ncc-1701.b.shuttle.de)* > for the foomatic project using output from the associated binary.

## Bugs

This manpage needs editing.