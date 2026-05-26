---
title: asn1_read_value(3) - Linux man page
source: "https://linux.die.net/man/3/asn1_read_value"
---

# asn1_read_value(3) - Linux man page

## Name

asn1_read_value - Returns the value of one element inside a structure

## Synopsis

**#include <libtasn1.h>**

**asn1_retCode asn1_read_value(ASN1_TYPE** *root* **, const char *** *name* **, void *** *ivalue* **, int *** *len* **);**

## Arguments

ASN1_TYPE root
: pointer to a structure.

const char * name
: the name of the element inside a structure that you want to read.

void * ivalue
: vector that will contain the element's content, must be a pointer to memory cells already allocated.

int * len
: number of bytes of *value: value[0]..value[len-1]. Initialy holds the sizeof value.

## Description

Returns the value of one element inside a structure.

If an element is OPTIONAL and the function "read_value" returns **ASN1_ELEMENT_NOT_FOUND** , it means that this element wasn't present in the der encoding that created the structure. The first element of a SEQUENCE_OF or SET_OF is named "?1". The second one "?2" and so on.

## Integer

VALUE will contain a two's complement form integer.

integer=-1 -> value[0]=0xFF , len=1. integer=1 -> value[0]=0x01 , len=1.

## Enumerated

As INTEGER (but only with not negative numbers).

## Boolean

VALUE will be the null terminated string "TRUE" or "FALSE" and LEN=5 or LEN=6.

## Object Identifier

VALUE will be a null terminated string with each number separated by a dot (i.e. "1.2.3.543.1").

LEN = strlen(VALUE)+1

## Utctime

VALUE will be a null terminated string in one of these formats: "YYMMDDhhmmss+hh'mm'" or "YYMMDDhhmmss-hh'mm'". LEN=strlen(VALUE)+1.

## Generalizedtime

VALUE will be a null terminated string in the same format used to set the value.

## Octet String

VALUE will contain the octet string and LEN will be the number of octets.

## Generalstring

VALUE will contain the generalstring and LEN will be the number of octets.

## Bit String

VALUE will contain the bit string organized by bytes and LEN will be the number of bits.

## Choice

If NAME indicates a choice type, VALUE will specify the alternative selected.

## Any

If NAME indicates an any type, VALUE will indicate the DER encoding of the structure actually used.

## Returns

## Asn1_success

Set value OK.

## Asn1_element_not_found

NAME is not a valid element.

## Asn1_value_not_found

There isn't any value for the element selected.

## Asn1_mem_error

The value vector isn't big enough to store the result. In this case LEN will contain the number of bytes needed.

## Copyright

Copyright © 2006, 2007, 2008, 2009 Free Software Foundation, Inc..  
Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.

## See Also

The full documentation for **libtasn1** is maintained as a Texinfo manual. If the **info** and **libtasn1** programs are properly installed at your site, the command

**info libtasn1**

should give you access to the complete manual.