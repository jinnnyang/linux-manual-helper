---
title: "personality(2): set process execution domain - Linux man page"
source: "https://linux.die.net/man/2/personality"
---

# personality(2) - Linux man page

## Name

personality - set the process execution domain

## Synopsis

**#include <[sys/personality.h](https://linux.die.net/include/sys/personality.h)>**

**int personality(unsigned long** *persona* **);**

## Description

Linux supports different execution domains, or personalities, for each process. Among other things, execution domains tell Linux how to map signal numbers into signal actions. The execution domain system allows Linux to provide limited support for binaries compiled under other UNIX-like operating systems.

This function will return the current **personality** () when *persona* equals 0xffffffff. Otherwise, it will make the execution domain referenced by *persona* the new execution domain of the calling process.

## Return Value

On success, the previous *persona* is returned. On error, -1 is returned, and *errno* is set appropriately.

## Errors

**EINVAL**
: The kernel was unable to change the personality.

## Conforming to

**personality** () is Linux-specific and should not be used in programs intended to be portable.

## Referenced By

**[dchroot](https://linux.die.net/man/1/dchroot)** (1), **[schroot](https://linux.die.net/man/1/schroot)** (1)