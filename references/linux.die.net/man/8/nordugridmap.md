---
title: "nordugridmap(8): ARC grid-mapfile generator - Linux man page"
source: "https://linux.die.net/man/8/nordugridmap"
---

# nordugridmap(8) - Linux man page

## Name

nordugridmap - ARC grid-mapfile generator

## Synopsis

**nordugridmap** [ **-t** , **--test** ] [ **-c** , **--config** *FILE* ] [ **-h** , **--help** ]

## Description

nordugridmap is usually run as a crontab entry in order to automatically generate **mapfile** (s). For configuration information consult the arc.conf.template

## Options

**-t** , **--test**
: Print the filter generated from the configuration file and other debug informations including used configuration settings. In this case the **grid-mapfile** (s) is not created.

**-c** , **--config *FILE***
: Specifies the configuration file, by the default the /etc/arc.conf is used. nordugridmap processes all the [vo] blocks from the arc.conf.

**-h** , **--help**
: Show help options

## Reporting Bugs

Report bugs to [http://bugzilla.nordugrid.org/](http://bugzilla.nordugrid.org/)

## Copyright

APACHE LICENSE Version 2.0

## Files

**/etc/arc.conf**

## Author

Anders Waananen <[waananen@nbi.dk](mailto:waananen@nbi.dk)>