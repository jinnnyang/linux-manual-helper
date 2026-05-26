---
title: "asn1_length_der(3): API function - Linux man page"
source: "https://linux.die.net/man/3/asn1_length_der"
---

# asn1_length_der(3) - Linux man page

## Name

asn1_length_der - API function

## Synopsis

**#include <libtasn1.h>**

**void asn1_length_der(unsigned long int** *len* **, unsigned char *** *ans* **, int *** *ans_len* **);**

## Arguments

unsigned long int len
: value to convert.

unsigned char * ans
: string returned.

int * ans_len
: number of meaningful bytes of ANS (ans[0]..ans[ans_len-1]).

## Description

Creates the DER coding for the LEN parameter (only the length). The *ans* buffer is pre-allocated and must have room for the output.

## Copyright

Copyright © 2006, 2007, 2008, 2009 Free Software Foundation, Inc..  
Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.

## See Also

The full documentation for **libtasn1** is maintained as a Texinfo manual. If the **info** and **libtasn1** programs are properly installed at your site, the command

**info libtasn1**

should give you access to the complete manual.