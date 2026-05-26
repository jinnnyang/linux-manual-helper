---
title: asn1_array2tree(3) - Linux man page
source: "https://linux.die.net/man/3/asn1_array2tree"
---

# asn1_array2tree(3) - Linux man page

## Name

asn1_array2tree - Creates the structures needed to manage the ASN1 definitions.

## Synopsis

**#include <libtasn1.h>**

**asn1_retCode asn1_array2tree(const ASN1_ARRAY_TYPE *** *array* **, ASN1_TYPE *** *definitions* **, char *** *errorDescription* **);**

## Arguments

const ASN1_ARRAY_TYPE * array
: specify the array that contains ASN.1 declarations

ASN1_TYPE * definitions
: return the pointer to the structure created by *ARRAY ASN.1 declarations

char * errorDescription
: return the error description.

## Description

Creates the structures needed to manage the ASN.1 definitions. *array* is a vector created by **asn1_parser2array()** .

## Returns

## Asn1_success

Structure created correctly.

## Asn1_element_not_empty

* *definitions* not ASN1_TYPE_EMPTY.

## Asn1_identifier_not_found

In the file there is an identifier that is not defined (see *errorDescription* for more information).

## Asn1_array_error

The array pointed by *array* is wrong.

## Copyright

Copyright © 2006, 2007, 2008, 2009 Free Software Foundation, Inc..  
Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.

## See Also

The full documentation for **libtasn1** is maintained as a Texinfo manual. If the **info** and **libtasn1** programs are properly installed at your site, the command

**info libtasn1**

should give you access to the complete manual.