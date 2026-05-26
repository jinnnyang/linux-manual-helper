---
title: "asn1_octet_der(3): API function - Linux man page"
source: "https://linux.die.net/man/3/asn1_octet_der"
---

# asn1_octet_der(3) - Linux man page

## Name

asn1_octet_der - API function

## Synopsis

**#include <libtasn1.h>**

**void asn1_octet_der(const unsigned char *** *str* **, int** *str_len* **, unsigned char *** *der* **, int *** *der_len* **);**

## Arguments

const unsigned char * str
: OCTET string.

int str_len
: STR length (str[0]..str[str_len-1]).

unsigned char * der
: string returned.

int * der_len
: number of meaningful bytes of DER (der[0]..der[ans_len-1]).

## Description

Creates the DER coding for an OCTET type (length included).

## Copyright

Copyright © 2006, 2007, 2008, 2009 Free Software Foundation, Inc..  
Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.

## See Also

The full documentation for **libtasn1** is maintained as a Texinfo manual. If the **info** and **libtasn1** programs are properly installed at your site, the command

**info libtasn1**

should give you access to the complete manual.