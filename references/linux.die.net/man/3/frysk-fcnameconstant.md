---
title: frysk-fcnameconstant(3) - Linux man page
source: "https://linux.die.net/man/3/frysk-fcnameconstant"
---

# frysk-fcnameconstant(3) - Linux man page

## Name

FcNameConstant - Get the value for a symbolic constant

## Synopsis

**#include <fontconfig.h>**

FcBool FcNameConstant (FcChar8 * *string **, int * *result **);******

## Description

Returns whether a symbolic constant with name *string* is registered, placing the value of the constant in *result* if present.

## Version

Fontconfig version 2.4.2