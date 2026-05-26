---
title: dmp(1) - Linux man page
source: "https://linux.die.net/man/1/dmp"
---

# dmp(1) - Linux man page

## Name

dmp - translate Troff output to low-level MetaPost input

## Synopsis

**dmp** [ *option* ] *ditrofffile* [ *mpxfile* ]

## Description

This manual page is not meant to be exhaustive. The complete documentation for this version of TeX can be found in the info file or manual *Web2C: A TeX implementation* .

The **dmp** program generates MetaPost source code from the *ditrofffile* . The generated code is written in *mpxfile* if it is specified, and to standard output otherwise.

**dmp** is typically called from scripts like **makempx** , not from the command line.

## Options

**dmp** accepts the following options:

**--help**

Print help message and exit.
**--version**
: Print version information and exit.

## See Also

**[mpost](https://linux.die.net/man/1/mpost)** (1), **[makempx](https://linux.die.net/man/1/makempx)** (1).