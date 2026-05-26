---
title: asn1_create_element(3) - Linux man page
source: "https://linux.die.net/man/3/asn1_create_element"
---

# asn1_create_element(3) - Linux man page

## Name

asn1_create_element - Creates a structure of type SOURCE_NAME.

## Synopsis

**#include <libtasn1.h>**

**asn1_retCode asn1_create_element(ASN1_TYPE** *definitions* **, const char *** *source_name* **, ASN1_TYPE *** *element* **);**

## Arguments

ASN1_TYPE definitions
: pointer to the structure returned by "parser_asn1" function

const char * source_name
: the name of the type of the new structure (must be inside p_structure).

ASN1_TYPE * element
: pointer to the structure created.

## Description

Creates a structure of type *source_name* . Example using "pkix.asn":

rc = asn1_create_structure(cert_def, "PKIX1.Certificate", certptr);

## Returns

## Asn1_success

Creation OK.

## Asn1_element_not_found

SOURCE_NAME isn't known

## Copyright

Copyright © 2006, 2007, 2008, 2009 Free Software Foundation, Inc..  
Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.

## See Also

The full documentation for **libtasn1** is maintained as a Texinfo manual. If the **info** and **libtasn1** programs are properly installed at your site, the command

**info libtasn1**

should give you access to the complete manual.