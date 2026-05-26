---
title: transxx(1) - Linux man page
source: "https://linux.die.net/man/1/transxx"
---

# transxx(1) - Linux man page

## Name

transxx - Create a pseudo translated PO file from a PO template file

## Synopsis

**transxx** [ *template.pot* ]

## Description

**transxx** is a command-line tool that produces a basic fleshed-out PO-file from a PO-template file. Some of the formatting and structure of the msgid strings will be copied to the msgstr strings, but otherwise text will be translated to ''xx''.

The fleshed-out PO-file is sent to standard output.

Running your software with the language ''xx'' will quickly show you any user visible strings that are not translatable.

This utility is part of the KDE Software Development Kit.

## Authors

The PO-XML tools were written by Stephan Kulow <[coolo@kde.org](mailto:coolo@kde.org)>

This manual page was prepared by Ben Burton<[bab@debian.org](mailto:bab@debian.org)>

## Author

Ben Burton.

## Referenced By

**[po2xml](https://linux.die.net/man/1/po2xml)** (1), **[split2po](https://linux.die.net/man/1/split2po)** (1), **[swappo](https://linux.die.net/man/1/swappo)** (1), **[xml2pot](https://linux.die.net/man/1/xml2pot)** (1)