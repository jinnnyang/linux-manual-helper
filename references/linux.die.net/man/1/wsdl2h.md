---
title: "wsdl2h(1): gSOAP WSDL parser for C/C++ - Linux man page"
source: "https://linux.die.net/man/1/wsdl2h"
---

# wsdl2h(1) - Linux man page

## Name

wsdl2h - the gSOAP WSDL parser for C and C++

## Synopsis

**wsdl2h** [ *OPTIONS* ] *SOURCE* ...

## Description

Please see /usr/share/doc/gsoap/soapdoc2.html for details.

Converts a **WSDL** or **XSD** input file, or from an HTTP address, *SOURCE* to a declaration file that can be parsed by ***[soapcpp2](https://linux.die.net/man/1/soapcpp2)** (1)* . If no *SOURCE* argument is specified, read from standard input.

## Options

**-a**
: Generate indexed struct names for local elements with anonymous types.

**-c**
: Generate C source code.

**-d**
: Use DOM to populate **xs** : *any* , **xs** : *anyType* and **xs** : *anyAttribute* .

**-e**
: Don not qualify enum names.

**-f**
: Generate flat C++ class hierarchy.

**-g**
: Generate global top-level element declarations.

**-h**
: Display help info

**-I *path***
: Use *path* to find files.

**-j**
: Don not generate **SOAP_ENV__Header** and **SOAP_ENV__Detail** definitions.

**-k**
: Don not generate **SOAP_ENV__Header** mustUnderstand qualifiers.

**-l**
: Display license information.

**-m**
: Use **xsd.h** module to import primitive types.

**-n *name***
: Use *name* as the base namespace prefix instead of **ns** .

**-N *name***
: Use *name* as the base namespace prefix for service namespaces.

**-o *file***
: Output to file *file* .

**-p**
: Create polymorphic types with C++ inheritance from base **xsd__anyType** .

**-P**
: Do not create polymorphic types with C++ inheritance from **xsd__anyType** .

**-q *name***
: Use *name* for the C++ namespace of all declarations.

**-r *host*** [: *port* [: *uid* : *pwd* ]]
: Connect via proxy *host* , *port* and proxy credentials.

**-s**
: Don not generate STL code (no **std::string** and no **std::vector** ).

**-t *file***
: Use type map file *file* instead of the default file **typemap.dat** .

**-u**
: Don not generate unions.

**-v**
: Verbose output.

**-w**
: Always wrap response parameters in a response struct (<=1.1.4 behaviour).

**-x**
: Do not generate **_XML** *any* / *anyAttribute* extensibility elements.

**-y**
: Generate typedef synonyms for structs and enums.

**-z1**
: Compatibility with 2.7.6e: Generate pointer-based arrays.

**-z2**
: Compatibility with 2.7.15: Qualify element/attribute referenced members.

**-_**
: Do not generate _USCORE (replace with UNICODE _x005f).

## See Also

***[soapcpp2](https://linux.die.net/man/1/soapcpp2)** (1)* ,

## Author

This manual page was written by Thomas Wana <[greuff@debian.org](mailto:greuff@debian.org)>, for the Debian project (but may be used by others).