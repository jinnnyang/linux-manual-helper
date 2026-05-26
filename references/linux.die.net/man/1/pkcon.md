---
title: "pkcon(1): PackageKit console client - Linux man page"
source: "https://linux.die.net/man/1/pkcon"
---

# pkcon(1) - Linux man page

## Name

pkcon - PackageKit console client

## Synopsis

**pkcon** [ **search** ] [ **debug install** ] [ **remove** ]

## Description

This manual page documents briefly the **pkcon** command.

**pkcon** is the command line client for PackageKit.

## Return Values

**0**

: Success

**1**
: Failed with miscellaneous internal error.

**3**
: Failed with syntax error, or failed to parse command.

**4**
: Failed as a file or directory was not found.

**5**
: Nothing useful was done.

## See Also

pkmon (1).

The programs are documented fully on [http://www.packagekit.org](http://www.packagekit.org/).

## Author

This manual page was written by Richard Hughes [richard@hughsie.com](mailto:richard@hughsie.com).

## Author

**Richard Hughes**

: Author.

## Copyright

Copyright © 2007 Richard Hughes

## Referenced By

**[pk-debuginfo-install](https://linux.die.net/man/1/pk-debuginfo-install)** (1), **[pkgenpack](https://linux.die.net/man/1/pkgenpack)** (1)