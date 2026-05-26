---
title: asn1_strerror(3) - Linux man page
source: "https://linux.die.net/man/3/asn1_strerror"
---

# asn1_strerror(3) - Linux man page

## Name

asn1_strerror - Returns a string with a description of an error

## Synopsis

**#include <libtasn1.h>**

**const char * asn1_strerror(asn1_retCode** *error* **);**

## Arguments

asn1_retCode error
: is an error returned by a libtasn1 function.

## Description

This function is similar to strerror. The only difference is that it accepts an error (number) returned by a libtasn1 function.

This function replaces **libtasn1_strerror()** in older libtasn1.

## Returns

Pointer to static zero-terminated string describing error code.

## Since

1.6

## Copyright

Copyright © 2006, 2007, 2008, 2009 Free Software Foundation, Inc..  
Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.

## See Also

The full documentation for **libtasn1** is maintained as a Texinfo manual. If the **info** and **libtasn1** programs are properly installed at your site, the command

**info libtasn1**

should give you access to the complete manual.