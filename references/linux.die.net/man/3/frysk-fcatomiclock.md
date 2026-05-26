---
title: "frysk-fcatomiclock(3): lock file - Linux man page"
source: "https://linux.die.net/man/3/frysk-fcatomiclock"
---

# frysk-fcatomiclock(3) - Linux man page

## Name

FcAtomicLock - lock a file

## Synopsis

**#include <fontconfig.h>**

FcBool FcAtomicLock (FcAtomic * *atomic **);***

## Description

Attempts to lock the file referenced by *atomic* . Returns FcFalse if the file is locked by another process, else returns FcTrue and leaves the file locked.

## Version

Fontconfig version 2.4.2