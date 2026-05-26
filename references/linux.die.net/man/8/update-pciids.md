---
title: update-pciids(8) - Linux man page
source: "https://linux.die.net/man/8/update-pciids"
---

# update-pciids(8) - Linux man page

## Name

update-pciids - download new version of the PCI ID list

## Synopsis

**update-pciids** [ **-q** ]

## Description

**update-pciids** fetches the current version of the pci.ids file from the primary distribution site and installs it.

This utility requires curl, wget or lynx to be installed. If gzip or bzip2 are available, it automatically downloads the compressed version of the list.

## Options

**-q**

Be quiet and do not report anything except errors.

## Files

**/usr/share/hwdata/pci.ids**

: Here we install the new list.

## See Also

**[lspci](https://linux.die.net/man/8/lspci)** (8), **[setpci](https://linux.die.net/man/8/setpci)** (8)

## Author

The PCI Utilities are maintained by Martin Mares <[mj@ucw.cz](mailto:mj@ucw.cz)>.