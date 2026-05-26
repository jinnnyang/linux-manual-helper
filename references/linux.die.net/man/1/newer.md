---
title: "newer(1): compare file modification times - Linux man page"
source: "https://linux.die.net/man/1/newer"
---

# newer(1) - Linux man page

## Name

newer - compare file modification times

## Synopsis

**newer** [ *option* ] *src1* [ *src2 ... srcN* ] *target*

## Description

Exit successfully if files *src1 ... srcN* exist and at least one of them is not older than *target* . Also exit successfully if *target* doesn't exist.

## Options

**newer** accepts the following options:

**--help**

Print help message and exit.
**--quiet, -q**
: Do not print any output, including error messages.

**--version**
: Print version information and exit.

**--verbose, -v**
: List missing source files. This is the default.