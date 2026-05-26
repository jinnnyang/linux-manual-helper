---
title: "swappo(1): swap msgid/msgstr fields in PO file - Linux man page"
source: "https://linux.die.net/man/1/swappo"
---

# swappo(1) - Linux man page

## Name

swappo - swap msgid and msgstr fields in a PO file

## Synopsis

**swappo** [ *filename.po* ]

## Description

**swappo** reads the given PO-file and swaps the msgid and msgstr fields for every message. The result is a new PO-file that translates in the opposite direction. For example, if PO-file translates from English to French, the new PO-file will translate from French to English.

The new PO-file will be written to standard output. The old PO-file will remain untouched.

This utility is part of the KDE Software Development Kit

## See Also

**[po2xml](https://linux.die.net/man/1/po2xml)** (1), **[split2po](https://linux.die.net/man/1/split2po)** (1), **[transxx](https://linux.die.net/man/1/transxx)** (1), **[xml2pot](https://linux.die.net/man/1/xml2pot)** (1)

## Authors

The PO-XML tools were written by Stephan Kulow <[coolo@kde.org](mailto:coolo@kde.org)>

This manual page was prepared by Ben Burton<[bab@debian.org](mailto:bab@debian.org)>

## Author

Ben Burton.