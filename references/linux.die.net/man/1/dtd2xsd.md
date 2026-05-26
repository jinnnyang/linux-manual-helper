---
title: dtd2xsd(1) - Linux man page
source: "https://linux.die.net/man/1/dtd2xsd"
---

# dtd2xsd(1) - Linux man page

## Name

dtd2xsd - XML Schema generator from XML document that contains DTD.

## Synopsis

**dtd2xsd** [options] *instance-xmlfile optional-xsdfile*

## Description

dtd2xsd generates an XML schema document from a document type definition (DTD). Right now you have to specify instance XML file that references or contains DTD. DTD itself is not readable with this tiny tool.

By default, it outputs resulting XML schema to console. If optional-xsdfile parameter is specified, it outputs the result to the specified file.

## Author

Atsushi Enomoto <[atsushi@ximian.com](mailto:atsushi@ximian.com)>

## See Also

***[mono](https://linux.die.net/man/1/mono)** (1)*