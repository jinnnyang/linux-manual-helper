---
title: "bglpp(1): Scheme Pretty Printer - Linux man page"
source: "https://linux.die.net/man/1/bglpp"
---

# bglpp(1) - Linux man page

## Name

bglpp - a Scheme Pretty Printer

## Synopsis

**bglpp** [ options ] *sourcefile*

## Description

**bglpp** reads *sourcefile* one at a time and pretty print them. Normally **bglpp** output its result on the standard output device.

## Options

**-o <file>**
: Output files to *file* .

**-comment**
: Don't output any Scheme comments.

**-upper**
: Translate identifiers to upper case.

**-lower**
: Translate identifiers to lower case.

**-w<width>**
: Set output device column *width* .

## Example

To pretty print the file ''foo.scm'' translating identifier to lower case, for an output device with 50 columns:

''bglpp foo.scm -w50 -lower''.

## See Also

***[bigloo](https://linux.die.net/man/1/bigloo)** (1)* , ***[indent](https://linux.die.net/man/1/indent)** (1)* , ***cb** (1)*

## Author

Manuel SERRANO, [Manuel.Serrano@inria.fr](mailto:Manuel.Serrano@inria.fr)

## Referenced By

**[bglafile](https://linux.die.net/man/1/bglafile)** (1), **[bgldepend](https://linux.die.net/man/1/bgldepend)** (1), **[bgljfile](https://linux.die.net/man/1/bgljfile)** (1)