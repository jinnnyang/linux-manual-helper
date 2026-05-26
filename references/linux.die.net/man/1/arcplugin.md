---
title: "arcplugin(1): ARC plugin management utility - Linux man page"
source: "https://linux.die.net/man/1/arcplugin"
---

# arcplugin(1) - Linux man page

## Name

arcplugin - ARC plugin management utility

## Description

The **arcplugin** command prints description of ARC plugin or creates Arc Plugin Descriptor (APD) file.

## Synopsis

**arcplugin [-c] plugin_path [plugin_path [...]]**

## Options

**-h**
: Prints help message and exits

**-c**
: If specified then APD file is created using same name as ARC plugin with suffix replaced with .apd.

**-r**
: If specified operation is fully recursive

**plugin_path**
: full path to ARC plugin loadable module file or directory containing such modules. In last case operation will recurse once into that directory. For fully recursive operation use -r.

## Reporting Bugs

Report bugs to [http://bugzilla.nordugrid.org](http://bugzilla.nordugrid.org/)

## Copyright

APACHE

LICENSE Version 2.0

## Author

Aleksandr Konstantinov <[aleksandr.konstantnov@fys.uio.no](mailto:aleksandr.konstantnov@fys.uio.no)>