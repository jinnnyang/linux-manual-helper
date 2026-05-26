---
title: asn1_parser2array(3) - Linux man page
source: "https://linux.die.net/man/3/asn1_parser2array"
---

# asn1_parser2array(3) - Linux man page

## Name

asn1_parser2array - function that generates a C structure from an ASN1 file

## Synopsis

**#include <libtasn1.h>**

**int asn1_parser2array(const char *** *inputFileName* **, const char *** *outputFileName* **, const char *** *vectorName* **, char *** *errorDescription* **);**

## Arguments

const char * inputFileName
: specify the path and the name of file that contains ASN.1 declarations.

const char * outputFileName
: specify the path and the name of file that will contain the C vector definition.

const char * vectorName
: specify the name of the C vector.

char * errorDescription
: return the error description or an empty string if success.

## Description

Creates a file containing a C vector to use to manage the definitions included in *INPUTFILENAME file. If *INPUTFILENAME is "/aa/bb/xx.yy" and OUTPUTFILENAME is NULL, the file created is "/aa/bb/xx_asn1_tab.c". If VECTORNAME is NULL the vector name will be "xx_asn1_tab".

## Returns

## Asn1_success

The file has a correct syntax and every identifier is known.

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