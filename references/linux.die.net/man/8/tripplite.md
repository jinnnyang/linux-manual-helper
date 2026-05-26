---
title: tripplite(8) - Linux man page
source: "https://linux.die.net/man/8/tripplite"
---

# tripplite(8) - Linux man page

## Name

tripplite - Driver for Tripp-Lite SmartPro UPS equipment

## Note

This man page only documents the hardware-specific features of the tripplite driver. For information about the core driver, see **[nutupsdrv](https://linux.die.net/man/8/nutupsdrv)** (8).

## Supported Hardware

This driver should work on the SmartPro line, including the SMART700 and SMART700SER. It only supports SmartPro models that communicate using the serial port.

## Extra Arguments

This driver supports the following optional settings in the **[ups.conf](https://linux.die.net/man/5/ups.conf)** (5):

**offdelay** = *num*

: Time to wait before the UPS is turned off after the kill power command is sent. The default value is 64 (in seconds).

**rebootdelay** = *num*
: Set the timer before the UPS is cycled after the reboot command is sent. The default value is 64 (in seconds).

**startdelay** = *num*
: Set the time that the UPS waits before it turns itself back on after a reboot command. The default value is 60 (in seconds).

## Known Issues And Bugs

Battery charge information may not be correct for all UPSes. It is tuned to be correct for a SMART700SER. Other models may not provide correct information. Information from the manufacturer would be helpful.

## Authors

Rickard E. (Rik) Faith, Nicholas Kain

## See Also

**The core driver:**

**[nutupsdrv](https://linux.die.net/man/8/nutupsdrv)** (8)

**Other drivers for Tripp-Lite hardware:**

**[tripplitesu](https://linux.die.net/man/8/tripplitesu)** (8), **[tripplite_usb](https://linux.die.net/man/8/tripplite_usb)** (8), **[usbhid-ups](https://linux.die.net/man/8/usbhid-ups)** (8)

**Internet resources:**

The NUT (Network UPS Tools) home page: [http://www.networkupstools.org/](http://www.networkupstools.org/)

## Referenced By

**[upsd](https://linux.die.net/man/8/upsd)** (8)