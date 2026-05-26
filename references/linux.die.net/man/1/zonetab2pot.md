---
title: zonetab2pot.py(1) - Linux man page
source: "https://linux.die.net/man/1/zonetab2pot.py"
---

# zonetab2pot.py(1) - Linux man page

## Name

zonetab2pot.py - Converts a timezone list to a PO file template.

## Synopsis

**zonetab2pot.py** [ *timezone-list* ]

## Description

**zonetab2pot.py** reads the timezone list given on the command-line and converts it to a gettext message file (PO-file) template containing the names of the individual timezones.

The given timezone list should be in the same format as the system zone.tab. If no timezone list is specified on the command-line, */usr/share/zoneinfo/zone.tab* will be used.

The new PO-file template will be written to standard output.

This utility is part of the KDE Software Development Kit.

## Authors

zonetab2pot.py was written by Lukas Tinkl<[lukas@kde.org](mailto:lukas@kde.org)>

This manual page was prepared by Ben Burton<[bab@debian.org](mailto:bab@debian.org)>

## Author

Ben Burton.