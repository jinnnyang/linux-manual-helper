---
title: asn1_find_structure_from_oid(3) - Linux man page
source: "https://linux.die.net/man/3/asn1_find_structure_from_oid"
---

# asn1_find_structure_from_oid(3) - Linux man page

## Name

asn1_find_structure_from_oid - Locate structure defined by a specific OID.

## Synopsis

**#include <libtasn1.h>**

**const char * asn1_find_structure_from_oid(ASN1_TYPE** *definitions* **, const char *** *oidValue* **);**

## Arguments

ASN1_TYPE definitions
: ASN1 definitions

const char * oidValue
: value of the OID to search (e.g. "1.2.3.4").

## Description

Search the structure that is defined just after an OID definition.

## Returns

NULL when OIDVALUE not found, otherwise the pointer to a constant string that contains the element name defined just after the OID.

## Copyright

Copyright © 2006, 2007, 2008, 2009 Free Software Foundation, Inc..  
Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.

## See Also

The full documentation for **libtasn1** is maintained as a Texinfo manual. If the **info** and **libtasn1** programs are properly installed at your site, the command

**info libtasn1**

should give you access to the complete manual.