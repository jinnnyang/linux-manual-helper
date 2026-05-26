---
title: metacam(1) - Linux man page
source: "https://linux.die.net/man/1/metacam"
---

# metacam(1) - Linux man page

## Name

metacam - extract EXIF information from digital camera files

## Synopsis

**metacam** [ **-v** | **-a** ] [ *FILE* ]...

## Description

**metacam** supports all standard EXIF fields in addition to (known) vendor specific blocks from Nikon, Olympus and Canon.

## Options

**-h** , **--help**
: Output help information and exit.

**-v** , **--verbose**
: Output unknown tags too.

**-a** , **--all**
: Output ALL tags (implies -v).

## Authors

Daniel Stephens <[daniel@cheeseplant.org](mailto:daniel@cheeseplant.org)>  
Manual page by Alp Toker <[alp@atoker.com](mailto:alp@atoker.com)>