---
title: rapiconfig(1) - Linux man page
source: "https://linux.die.net/man/1/rapiconfig"
---

# rapiconfig(1) - Linux man page

## Name

rapiconfig - upload an XML config file to a SynCE connected device

## Synopsis

**rapiconfig** [-d *LEVEL* ] [-h] [-p] [-m] *FILENAME*

## Description

**rapiconfig** uploads an XML config file to a device connected via SynCE.

## Options

-d *LEVEL*
: Set debug log level:

0 - No logging (default)
1 - Errors only
2 - Errors and warnings
3 - Everything
-h
: Display help message.

-p
: Process the document.

-m
: Return metadata.

*FILENAME*
: Name of the XML configuration document.

## Author

David Eriksson <[twogood@users.sourceforge.net](mailto:twogood@users.sourceforge.net)>.

## See Also

***[synce](https://linux.die.net/man/1/synce)** (1)*