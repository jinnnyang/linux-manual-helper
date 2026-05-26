---
title: "idn2_strerror(3): API function - Linux man page"
source: "https://linux.die.net/man/3/idn2_strerror"
---

# idn2_strerror(3) - Linux man page

## Name

idn2_strerror - API function

## Synopsis

**#include <idn2.h>**

**const char * idn2_strerror(int** *rc* **);**

## Arguments

int rc
: return code from another libidn2 function.

## Description

Convert internal libidn2 error code to a humanly readable string. The returned pointer must not be de-allocated by the caller.

## Return Value

A humanly readable string describing error.

## See Also

The full documentation for **libidn2** is maintained as a Texinfo manual. If the **info** and **libidn2** programs are properly installed at your site, the command

**info libidn2**

should give you access to the complete manual.