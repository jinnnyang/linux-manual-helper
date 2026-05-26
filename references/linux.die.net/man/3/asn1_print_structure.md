---
title: asn1_print_structure(3) - Linux man page
source: "https://linux.die.net/man/3/asn1_print_structure"
---

# asn1_print_structure(3) - Linux man page

## Name

asn1_print_structure - Prints on the standard output the structure's tree

## Synopsis

**#include <libtasn1.h>**

**void asn1_print_structure(FILE *** *out* **, ASN1_TYPE** *structure* **, const char *** *name* **, int** *mode* **);**

## Arguments

FILE * out
: pointer to the output file (e.g. stdout).

ASN1_TYPE structure
: pointer to the structure that you want to visit.

const char * name
: an element of the structure

int mode
: specify how much of the structure to print, can be **ASN1_PRINT_NAME** , **ASN1_PRINT_NAME_TYPE** , **ASN1_PRINT_NAME_TYPE_VALUE** , or **ASN1_PRINT_ALL** .

## Description

Prints on the *out* file descriptor the structure's tree starting from the *name* element inside the structure *structure* .

## Copyright

Copyright © 2006, 2007, 2008, 2009 Free Software Foundation, Inc..  
Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.

## See Also

The full documentation for **libtasn1** is maintained as a Texinfo manual. If the **info** and **libtasn1** programs are properly installed at your site, the command

**info libtasn1**

should give you access to the complete manual.