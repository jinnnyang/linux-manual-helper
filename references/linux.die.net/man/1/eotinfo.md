---
title: "eotinfo(1): data from EOT file in readable way - Linux man page"
source: "https://linux.die.net/man/1/eotinfo"
---

# eotinfo(1) - Linux man page

## Name

eotinfo - display data from an EOT file in a readable way

## Synopsis

**eotinfo** [ *EOT-file* ]

## Description

The **eotinfo** command displays information on standard output about the given EOT file. If no argument is given, it reads the EOT file from standard input.

EOT (Embedded OpenType) is a binary format and this program decodes most of the information in the EOT header. It does not read the actual font data, only the EOT header.

## See Also

***[mkeot](https://linux.die.net/man/1/mkeot)** (1)* , **EOT** (see [http://www.w3.org/Submission/2008/01/](http://www.w3.org/Submission/2008/01/))

## Bugs

**eotinfo** may display incorrect names for fonts that have non-ASCII characters in their names.

The list of Unicode ranges and the list of Windows Code Pages is currently incomplete.