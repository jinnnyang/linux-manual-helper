---
title: "idn2_strerror_name(3): API function - Linux man page"
source: "https://linux.die.net/man/3/idn2_strerror_name"
---

# idn2_strerror_name(3) - Linux man page

## Name

idn2_strerror_name - API function

## Synopsis

**#include <idn2.h>**

**const char * idn2_strerror_name(int** *rc* **);**

## Arguments

int rc
: return code from another libidn2 function.

## Description

Convert internal libidn2 error code to a string corresponding to internal header file symbols. For example, idn2_strerror_name(IDN2_MALLOC) will return the string "IDN2_MALLOC".

The caller must not attempt to de-allocate the returned string.

## Return Value

A string corresponding to error code symbol.

## See Also

The full documentation for **libidn2** is maintained as a Texinfo manual. If the **info** and **libidn2** programs are properly installed at your site, the command

**info libidn2**

should give you access to the complete manual.