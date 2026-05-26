---
title: docb_xml_check(3) - Linux man page
source: "https://linux.die.net/man/3/docb_xml_check"
---

# docb_xml_check(3) - Linux man page

## Name

docb_xml_check - Validate XML documentation source code

## Description

*docb_xml_check* contains functions for validating XML documentation source code.

## Exports

validate(File) -> ok | error | {error, badfile}

> Types:
> : 
>   File = string()

> Validates the XML documentation source code in *File* . The *.xml* extension can be omitted.
> 
> Returns *ok* if successful, otherwise error information is printed and the function returns *error* . If *File* does not exist, *{error, badfile}* is returned.