---
title: "usbview(8): info on USB devices - Linux man page"
source: "https://linux.die.net/man/8/usbview"
---

# usbview(8) - Linux man page

## Name

usbview - display information on USB devices

## Synopsis

**usbview**

## Description

**usbview** provides a graphical summary of USB devices connected to the system. Detailed information may be displayed by selecting individual devices in the tree display. Red items are those that have no driver associated with them.

## Options

No command line options are accepted by **usbview.**

## Files

**/proc/bus/usb/devices**
: Kernel file providing information on USB devices attached to the machine.

## See Also

***[lsusb](https://linux.die.net/man/8/lsusb)** (8)* , ***[lspci](https://linux.die.net/man/8/lspci)** (8)* .

## Author

**usbview** was written by Greg Kroah-Hartman <[greg@kroah.com](mailto:greg@kroah.com)>. This manual page was written by Mark Brown <[broonie@sirena.org.uk](mailto:broonie@sirena.org.uk)>, for the Debian GNU/Linux system (but may be used freely by others).

## Referenced By

**[usb-devices](https://linux.die.net/man/1/usb-devices)** (1)