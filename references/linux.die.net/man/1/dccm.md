---
title: "dccm(1): Handle SynCE connection - Linux man page"
source: "https://linux.die.net/man/1/dccm"
---

# dccm(1) - Linux man page

## Name

dccm - Handle SynCE connection.

## Synopsis

**dccm** [-d *LEVEL* ] [-f] [-h] [-p *password* ]

## Description

**dccm** handles the SynCE connection.

This daemon should be run by the same user as will run any tools that connect to the device.

## Options

-d *LEVEL*
: Set debug log level:

0 - No logging (default)
1 - Errors only
2 - Errors and warnings
3 - Everything
-f
: Run in foreground. If this paramter is not specified, dccm will fork into the background.

-h
: Display help message.

-p *password*
: Use the specified password when connecting to a password-protected device.

## Author

This manual page was written by David Eriksson <[twogood@users.sourceforge.net](mailto:twogood@users.sourceforge.net)>.

## See Also

***[synce](https://linux.die.net/man/1/synce)** (1)*

## Referenced By

**[synce-sound](https://linux.die.net/man/1/synce-sound)** (1)