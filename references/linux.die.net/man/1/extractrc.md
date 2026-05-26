---
title: extractrc(1) - Linux man page
source: "https://linux.die.net/man/1/extractrc"
---

# extractrc(1) - Linux man page

## Name

extractrc - Extract message strings from UI and GUI-RC files

## Synopsis

**extractrc** [ *filename* ]

## Description

**extractrc** finds all text tags and other message strings in the given files and writes the corresponding i18n() calls to standard output so that xgettext can parse them.

It understands both (Qt™/KDE) designer's UI files and XML GUI-RC files.

This utility is part of the KDE Software Development Kit.

## Author

Ben Burton.