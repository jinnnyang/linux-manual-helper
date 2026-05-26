---
title: "pk-device-rebind(1): Device software reloader - Linux man page"
source: "https://linux.die.net/man/1/pk-device-rebind"
---

# pk-device-rebind(1) - Linux man page

## Name

pk-device-rebind - Device software reloader

## Synopsis

**pk-device-rebind** [ **--help** ]

## Description

This manual page documents briefly the **pk-device-rebind** command.

**pk-device-rebind** is the command line client for reloading devices after firmware has been installed.

## Options

This program follows the usual GNU command line syntax, with long options starting with two dashes ('-'). A summary of options is included below.

**--help**

: Show summary of options.

**--verbose**
: Show extra debugging information.

**--simulate**
: Don't actually poke the hardware, only simulate what would be done.

## Return Values

**0**

: Success, the device was reloaded

**1**
: Failed with miscellaneous internal error.

**3**
: Arguments incorrect.

**4**
: Failed to write to device.

## See Also

**packagekitd** (1). **udev** (1).

## Author

This manual page was written by Richard Hughes [richard@hughsie.com](mailto:richard@hughsie.com).

## Copyright

Copyright © 2009 Richard Hughes