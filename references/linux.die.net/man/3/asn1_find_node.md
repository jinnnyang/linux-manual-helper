---
title: "asn1_find_node(3): API function - Linux man page"
source: "https://linux.die.net/man/3/asn1_find_node"
---

# asn1_find_node(3) - Linux man page

## Name

asn1_find_node - API function

## Synopsis

**#include <libtasn1.h>**

**ASN1_TYPE asn1_find_node(ASN1_TYPE** *pointer* **, const char *** *name* **);**

## Arguments

ASN1_TYPE pointer
: NODE_ASN element pointer.

const char * name
: null terminated string with the element's name to find.

## Description

Searches for an element called NAME starting from POINTER. The name is composed by differents identifiers separated by dots. When *POINTER has a name, the first identifier must be the name of *POINTER, otherwise it must be the name of one child of *POINTER.

## Return Value

the searching result. NULL if not found.

## Copyright

Copyright © 2006, 2007, 2008, 2009 Free Software Foundation, Inc..  
Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.

## See Also

The full documentation for **libtasn1** is maintained as a Texinfo manual. If the **info** and **libtasn1** programs are properly installed at your site, the command

**info libtasn1**

should give you access to the complete manual.