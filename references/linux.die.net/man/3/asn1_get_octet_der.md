---
title: "asn1_get_octet_der(3): API function - Linux man page"
source: "https://linux.die.net/man/3/asn1_get_octet_der"
---

# asn1_get_octet_der(3) - Linux man page

## Name

asn1_get_octet_der - API function

## Synopsis

**#include <libtasn1.h>**

**int asn1_get_octet_der(const unsigned char *** *der* **, int** *der_len* **, int *** *ret_len* **, unsigned char *** *str* **, int** *str_size* **, int *** *str_len* **);**

## Arguments

const unsigned char * der
: DER data to decode containing the OCTET SEQUENCE.

int der_len
: Length of DER data to decode.

int * ret_len
: Output variable containing the length of the DER data.

unsigned char * str
: Pre-allocated output buffer to put decoded OCTET SEQUENCE in.

int str_size
: Length of pre-allocated output buffer.

int * str_len
: Output variable containing the length of the OCTET SEQUENCE.

## Description

Extract an OCTET SEQUENCE from DER data.

## Return Value

Returns ASN1_SUCCESS on success, or an error.

## Copyright

Copyright © 2006, 2007, 2008, 2009 Free Software Foundation, Inc..  
Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.

## See Also

The full documentation for **libtasn1** is maintained as a Texinfo manual. If the **info** and **libtasn1** programs are properly installed at your site, the command

**info libtasn1**

should give you access to the complete manual.