---
title: make_encmap(1) - Linux man page
source: "https://linux.die.net/man/1/make_encmap"
---

# make_encmap(1) - Linux man page

## Name

make_encmap - create an XML representation from an Unicode mapping file

## Synopsis

**make_encmap** *name file*

## Description

**make_encmap** creates a XML encmap file with a given name from an Unicode mapping file, received e.g. from [ftp://ftp.unicode.org](ftp://ftp.unicode.org/). The result by default is output to *stdout* .

## Options

There are no options you can use.

## Examples

The following example shows the usage of **make_encmap** for the ISO/IEC 8859-15 table.

**wget [ftp://ftp.unicode.org/Public/MAPPINGS/ISO8859/8859-15.TXT](ftp://ftp.unicode.org/Public/MAPPINGS/ISO8859/8859-15.TXT) make_encmap 8859-15 8859-15.TXT > 8859-15.encmap**

## See Also

**[compile_encoding](https://linux.die.net/man/1/compile_encoding)** (1), *XML::Encoding* (3pm)

## Authors

This manual page was written by Daniel Leidert <[daniel.leidert@wgdd.de](mailto:daniel.leidert@wgdd.de)> for the Debian project (but may be used by others).