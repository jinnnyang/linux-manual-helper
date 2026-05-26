---
title: "asn1_bit_der(3): API function - Linux man page"
source: "https://linux.die.net/man/3/asn1_bit_der"
---

# asn1_bit_der(3) - Linux man page

## Name

asn1_bit_der - API function

## Synopsis

**#include <libtasn1.h>**

**void asn1_bit_der(const unsigned char *** *str* **, int** *bit_len* **, unsigned char *** *der* **, int *** *der_len* **);**

## Arguments

const unsigned char * str
: BIT string.

int bit_len
: number of meaningful bits in STR.

unsigned char * der
: string returned.

int * der_len
: number of meaningful bytes of DER (der[0]..der[ans_len-1]).

## Description

Creates the DER coding for a BIT STRING type (length and pad included).

## Copyright

Copyright © 2006, 2007, 2008, 2009 Free Software Foundation, Inc..  
Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.

## See Also

The full documentation for **libtasn1** is maintained as a Texinfo manual. If the **info** and **libtasn1** programs are properly installed at your site, the command

**info libtasn1**

should give you access to the complete manual.