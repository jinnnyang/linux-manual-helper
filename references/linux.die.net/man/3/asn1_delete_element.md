---
title: asn1_delete_element(3) - Linux man page
source: "https://linux.die.net/man/3/asn1_delete_element"
---

# asn1_delete_element(3) - Linux man page

## Name

asn1_delete_element - Deletes the element of a structure.

## Synopsis

**#include <libtasn1.h>**

**asn1_retCode asn1_delete_element(ASN1_TYPE** *structure* **, const char *** *element_name* **);**

## Arguments

ASN1_TYPE structure
: pointer to the structure that contains the element you want to delete.

const char * element_name
: element's name you want to delete.

## Description

Deletes the element named * *element_name* inside * *structure* .

## Returns

## Asn1_success

Everything OK.

## Asn1_element_not_found

The name element was not found.

## Copyright

Copyright © 2006, 2007, 2008, 2009 Free Software Foundation, Inc..  
Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.

## See Also

The full documentation for **libtasn1** is maintained as a Texinfo manual. If the **info** and **libtasn1** programs are properly installed at your site, the command

**info libtasn1**

should give you access to the complete manual.