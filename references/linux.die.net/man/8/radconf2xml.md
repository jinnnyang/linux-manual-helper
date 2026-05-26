---
title: "radconf2xml(8): converts radiusd.conf to XML - Linux man page"
source: "https://linux.die.net/man/8/radconf2xml"
---

# radconf2xml(8) - Linux man page

## Name

radconf2xml - converts radiusd.conf to XML

## Synopsis

**radconf2xml** [ **-d** *raddb_dir* ] [ **-h** ] [ **-n** *name* ] [ **-o** *out_file* ]

## Description

**radconf2xml** reads the radiusd configuration file specified by *raddb_dir* / *name* .conf and converts it to XML format. The result is written to *out_file* which by default is stdout.

## Options

-d *raddb_dir*
: The radius configuration directory (typically /etc/raddb).

-d *name*
: The name of the configuration file without the .conf extension. Defaults to radiusd.

-h
: Print usage help information.

-d *out_file*
: The output file the XML formatted file will be written to. Defaults to stdout.

## See Also

***[radiusd](https://linux.die.net/man/8/radiusd)** (8)* ,

## Authors

Alan DeKok <[aland@deployingradius.com](mailto:aland@deployingradius.com)>