---
title: tripplitesu(8) - Linux man page
source: "https://linux.die.net/man/8/tripplitesu"
---

# tripplitesu(8) - Linux man page

## Name

tripplitesu - Driver for Tripp-Lite SmartOnline (SU) UPS equipment

## Note

This man page only documents the hardware-specific features of the tripplitesu driver. For information about the core driver, see **[nutupsdrv](https://linux.die.net/man/8/nutupsdrv)** (8).

## Supported Hardware

This driver supports the Tripp Lite SmartOnline family (via the serial port).

## Extra Arguments

This driver supports the following optional settings in the **[ups.conf](https://linux.die.net/man/5/ups.conf)** (5):

**lowbatt** = *num*

: Set the low battery warning threshold in percent at which shutdown is initiated by **[upsmon](https://linux.die.net/man/8/upsmon)** (8). By default, the UPS may not report low battery until there are only a few seconds left. Common values are around 25-30.

## Author

Allan N. Hessenflow <[allanh@kallisti.com](mailto:allanh@kallisti.com)>

## See Also

**The core driver:**

**[nutupsdrv](https://linux.die.net/man/8/nutupsdrv)** (8)

**Other drivers for Tripp-Lite hardware:**

**[tripplite](https://linux.die.net/man/8/tripplite)** (8), **[tripplite_usb](https://linux.die.net/man/8/tripplite_usb)** (8), **[usbhid-ups](https://linux.die.net/man/8/usbhid-ups)** (8)

**Internet resources:**

The NUT (Network UPS Tools) home page: [http://www.networkupstools.org/](http://www.networkupstools.org/)

## Referenced By

**[upsd](https://linux.die.net/man/8/upsd)** (8)