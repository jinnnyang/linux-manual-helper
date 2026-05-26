---
title: soapcpp2(1) - Linux man page
source: "https://linux.die.net/man/1/soapcpp2"
---

# soapcpp2(1) - Linux man page

## Name

soapcpp2 - the gSOAP Stub and Skeleton Compiler for C and C++

## Synopsis

**soapcpp2** [ *OPTIONS* ] *INPUT*

## Description

Please see /usr/share/doc/gsoap/soapdoc2.html for details.

Create stubs and client and server code from input *INPUT* or standard input if *INPUT* is not specified.

## Options

**-1**
: Generate SOAP 1.1 bindings.

**-2**
: Generate SOAP 1.2 bindings.

**-C**
: Generate client-side code only.

**-S**
: Generate server-side code only.

**-T**
: Generate server-side auto-test code.

**-L**
: Do not generate **soapClientLib** / **soapServerLib** .

**-a**
: Use **SOAPAction** HTTP/WSA header to invoke server-side operations.

**-b**
: Serialize byte arrays char[N] as string.

**-c**
: Generate C source code.

**-d *path***
: Use *path* to save files.

**-e**
: Generate SOAP RPC encoding style bindings.

**-h**
: Display help info.

**-i**
: Generate service proxies and objects inherited from **soap** struct.

**-I *path***
: use **path** (s) for **#import** .

**-l**
: Generate linkable modules (experimental).

**-m**
: Generate Matlab(tm) code for MEX compiler.

**-n**
: Use service name to rename service functions and namespace table.

**-p *name***
: Save files with new prefix *name* instead of **soap** .

**-q *name***
: Use *name* as the C++ namespace of all declarations.

**-s**
: Generate deserialization code with strict XML validation checks.

**-t**
: Generate code for fully **xsi:type** typed SOAP/XML messaging.

**-v**
: Display version info.

**-w**
: Do not generate WSDL and schema files.

**-x**
: Do not generate sample XML message files.

## See Also

***[wsdl2h](https://linux.die.net/man/1/wsdl2h)** (1)* .

## Author

This manual page was written by Thomas Wana <[greuff@debian.org](mailto:greuff@debian.org)>, for the Debian project (but may be used by others).