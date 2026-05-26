---
title: "lsusb(8): USB devices - Linux man page"
source: "https://linux.die.net/man/8/lsusb"
---

# lsusb(8) - Linux man page

## Name

lsusb - list USB devices

## Synopsis

**lsusb** [ *options* ]

## Description

**lsusb** is a utility for displaying information about USB buses in the system and the devices connected to them.

## Options

**-v, --verbose**

: Tells *lsusb* to be verbose and display detailed information about the devices shown. This includes configuration descriptors for the device's current speed. Class descriptors will be shown, when available, for USB device classes including hub, audio, HID, communications, and chipcard.

**-s** [[ *bus* ] **:** ][ *devnum* ]
: Show only devices in specified *bus* and/or *devnum.* Both ID's are given in decimal and may be omitted.

**-d** [ *vendor* ] **:** [ *product* ]
: Show only devices with the specified vendor and product ID. Both ID's are given in hexadecimal.

**-D** *device*
: Do not scan the /dev/bus/usb directory, instead display only information about the device whose device file is given. The device file should be something like /dev/bus/usb/001/001. This option displays detailed information like the **v** option; you must be root to do this.

**-t**

Tells *lsusb* to dump the physical USB device hierarchy as a tree. This overrides the **v** option.
**-V, --version**
: Print version information on standard output, then exit successfully.

## Return Value

If the specified device is not found, a non-zero exit code is returned.

## Files

**/usr/share/hwdata/usb.ids**

: A list of all known USB ID's (vendors, products, classes, subclasses and protocols).

## See Also

**[lspci](https://linux.die.net/man/8/lspci)** (8), **[usbview](https://linux.die.net/man/8/usbview)** (8).

## Author

Thomas Sailer, <[sailer@ife.ee.ethz.ch](mailto:sailer@ife.ee.ethz.ch)>.

## Referenced By

**[dstat](https://linux.die.net/man/1/dstat)** (1), **[fpga_load](https://linux.die.net/man/8/fpga_load)** (8), **[lshw](https://linux.die.net/man/1/lshw)** (1), **[tripplite_usb](https://linux.die.net/man/8/tripplite_usb)** (8), **[usb-devices](https://linux.die.net/man/1/usb-devices)** (1), **[usbmodules](https://linux.die.net/man/8/usbmodules)** (8), **[xorg.conf](https://linux.die.net/man/5/xorg.conf)** (5)