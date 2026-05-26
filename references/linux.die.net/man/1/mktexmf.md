---
title: "mktexmf(1): create Metafont source file - Linux man page"
source: "https://linux.die.net/man/1/mktexmf"
---

# mktexmf(1) - Linux man page

## Name

mktexmf - create a Metafont source file

## Synopsis

**mktexmf** *font*

## Description

This manual page is not meant to be exhaustive. The complete documentation for this version of TeX can be found in the info file or manual *Kpathsea: A library for path searching* .

**mktexmf** is used to generate the Metafont source file for *font* , if possible. For example, *ecrm1200* or *cmr11* .

The name of the generated file is printed on standard output.

**mktexmf** is typically called by other programs, rather than from the command line.

## Options

**mktexmf** accepts the following options:

**--help**

Print help message and exit.
**--version**
: Print version information and exit.

## See Also

**[mktexpk](https://linux.die.net/man/1/mktexpk)** (1), **[mktextfm](https://linux.die.net/man/1/mktextfm)** (1).

## Referenced By

**[dvisvgm](https://linux.die.net/man/1/dvisvgm)** (1), **[kpsewhich](https://linux.die.net/man/1/kpsewhich)** (1)