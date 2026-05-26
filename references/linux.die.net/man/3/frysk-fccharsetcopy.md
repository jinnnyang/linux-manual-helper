---
title: "frysk-fccharsetcopy(3): Copy charset - Linux man page"
source: "https://linux.die.net/man/3/frysk-fccharsetcopy"
---

# frysk-fccharsetcopy(3) - Linux man page

## Name

FcCharSetCopy - Copy a charset

## Synopsis

**#include <fontconfig.h>**

FcCharSet * FcCharSetCopy (FcCharSet * *src **);***

## Description

Makes a copy of *src* ; note that this may not actually do anything more than increment the reference count on *src* .

## Version

Fontconfig version 2.4.2