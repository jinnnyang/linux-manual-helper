---
title: "vdprintf(3): print to file descriptor - Linux man page"
source: "https://linux.die.net/man/3/vdprintf"
---

# vdprintf(3) - Linux man page

## Name

dprintf, vdprintf - print to a file descriptor

## Synopsis

**#include <[stdio.h](https://linux.die.net/include/stdio.h)>**

**int dprintf(int** *fd* **, const char *** *format* **, ...);**

**int vdprintf(int** *fd* **, const char *** *format* **, va_list** *ap* **);**

Feature Test Macro Requirements for glibc (see **[feature_test_macros](https://linux.die.net/man/7/feature_test_macros)** (7)):

**dprintf** (), **vdprintf** ():
: Since glibc 2.10:
: _XOPEN_SOURCE >= 700 || _POSIX_C_SOURCE >= 200809L
: Before glibc 2.10:
: _GNU_SOURCE

## Description

The functions **dprintf** () and **vdprintf** () (as found in the glibc2 library) are exact analogs of **[fprintf](https://linux.die.net/man/3/fprintf)** (3) and **[vfprintf](https://linux.die.net/man/3/vfprintf)** (3), except that they output to a file descriptor *fd* instead of to a *stdio* stream.

## Conforming To

These functions are GNU extensions that are nowadays specified in POSIX.1-2008.

## See Also

**[printf](https://linux.die.net/man/3/printf)** (3)