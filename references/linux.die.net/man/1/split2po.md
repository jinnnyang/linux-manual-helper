---
title: split2po(1) - Linux man page
source: "https://linux.die.net/man/1/split2po"
---

# split2po(1) - Linux man page

## Name

split2po - Creates a po file from two DocBook XML files

## Synopsis

**split2po** { *Original-XMLTranslated-XML* }

## Description

**split2po** is a command-line tool that takes the two given DocBook XML files and produces a **gettext** message file (PO-file) that represents the changes between them. The resulting PO-file is sent to standard output.

*translated-XML* must be the result of translating *original-XML* into another language. It is this translation that the resulting PO-file will represent.

This utility is part of the KDE Software Development Kit.

## See Also

**[po2xml](https://linux.die.net/man/1/po2xml)** (1), **[swappo](https://linux.die.net/man/1/swappo)** (1), **[transxx](https://linux.die.net/man/1/transxx)** (1), **[xml2pot](https://linux.die.net/man/1/xml2pot)** (1)

## Authors

The PO XML tools were written by Stephan Kulow <[coolo@kde.org](mailto:coolo@kde.org)>

This manual page was prepared by Ben Burton<[bab@debian.org](mailto:bab@debian.org)>

## Author

Ben Burton.