---
title: asn1_parser2tree(3) - Linux man page
source: "https://linux.die.net/man/3/asn1_parser2tree"
---

# asn1_parser2tree(3) - Linux man page

## Name

asn1_parser2tree - function used to start the parse algorithm.

## Synopsis

**#include <libtasn1.h>**

**asn1_retCode asn1_parser2tree(const char *** *file_name* **, ASN1_TYPE *** *definitions* **, char *** *errorDescription* **);**

## Arguments

const char * file_name
: specify the path and the name of file that contains ASN.1 declarations.

ASN1_TYPE * definitions
: return the pointer to the structure created from "file_name" ASN.1 declarations.

char * errorDescription
: return the error description or an empty string if success.

## Description

Creates the structures needed to manage the definitions included in *FILE_NAME file.

## Returns

## Asn1_success

The file has a correct syntax and every identifier is known.

## Asn1_element_not_empty

*POINTER not ASN1_TYPE_EMPTY.

## Asn1_file_not_found

An error occured while opening FILE_NAME.

## Asn1_syntax_error

The syntax is not correct.

## Asn1_identifier_not_found

In the file there is an identifier that is not defined.

## Asn1_name_too_long

In the file there is an identifier whith more than ASN1_MAX_NAME_SIZE characters.

## Copyright

Copyright © 2006, 2007, 2008, 2009 Free Software Foundation, Inc..  
Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.

## See Also

The full documentation for **libtasn1** is maintained as a Texinfo manual. If the **info** and **libtasn1** programs are properly installed at your site, the command

**info libtasn1**

should give you access to the complete manual.