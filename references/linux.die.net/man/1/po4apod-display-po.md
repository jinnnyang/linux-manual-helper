---
title: po4apod-display-po(1) - Linux man page
source: "https://linux.die.net/man/1/po4apod-display-po"
---

# po4apod-display-po(1) - Linux man page

## Name

po4apod-display-po - man display of a translated POD file according to a PO

## Synopsis

**po4apod-display-po -p** *PO_FILE* **-m** *POD_FILE* [ **-o** *PO4A_OPT* ]

## Description

**po4apod-display-po** can be used by a translator who wants to check how the man page, generated from a POD file, being translated in a PO will be displayed. Generally, POD file is only available in source package or embedded in Perl script.

## Options

**-p** *PO_FILE*

: The PO file containing the translations.

**-m** *POD_FILE*
: The original POD file used by po4a to generate PO file.

**-o** *PO4A_OPT*
: Some options to pass to **[po4a-translate](https://linux.die.net/man/1/po4a-translate)** (1).

## See Also

**[po4aman-display-po](https://linux.die.net/man/1/po4aman-display-po)** (1)

## Author

Florentin Duneau