---
title: "dvicopy(1): produce modified copy of DVI file - Linux man page"
source: "https://linux.die.net/man/1/dvicopy"
---

# dvicopy(1) - Linux man page

## Name

dvicopy - produce modified copy of DVI file

## Synopsis

**dvicopy** [ *options* ] [ *infile* [ *outfile* ]]

## Description

This manual page is not meant to be exhaustive. The complete documentation for this version of TX can be found in the info file or manual *Web2C: A TeX implementation* .

**dvicopy** reads a DVI file, expands any references to virtual fonts to base fonts, and writes the resulting DVI file. Thus you can use virtual fonts even if your DVI processor does not support them, by passing the documents through **dvicopy** first.

## See Also

***[dviselect](https://linux.die.net/man/1/dviselect)** (1)*

## Referenced By

**[dvihp](https://linux.die.net/man/1/dvihp)** (1), **[dvilj4](https://linux.die.net/man/1/dvilj4)** (1)