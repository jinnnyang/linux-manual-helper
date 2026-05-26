---
title: richcomm_usb(8) - Linux man page
source: "https://linux.die.net/man/8/richcomm_usb"
---

# richcomm_usb(8) - Linux man page

## Name

richcomm_usb - Driver UPS equipment using Richcomm dry-contact to USB solution

## Note

This man page only documents the specific features of the richcomm_usb driver. For information about the core driver, see **[nutupsdrv](https://linux.die.net/man/8/nutupsdrv)** (8).

## Supported Hardware

The Richcomm dry-contact to USB solution is a generic interface that is used to upgrade an existing (RS-232) contact closure UPS interface to USB. As such, all the limitations of the underlying contact closure interface apply. This means that you will only get the essentials in ups.status: OL, OB, and LB. See also **[genericups](https://linux.die.net/man/8/genericups)** (8).

## Bugs

Most contact-closure UPSes will not power down the load if the line power is present. This can create a race when using slave **[upsmon](https://linux.die.net/man/8/upsmon)** (8) systems. See the **[upsmon](https://linux.die.net/man/8/upsmon)** (8) man page for more information.

The solution to both of these problems is to upgrade to a smart protocol UPS of some kind that allows detection and proper load cycling on command.

## Authors

Peter van Valderen <p.v.valderen at probu.nl>, Dirk Teurlings <dirk at upexia.nl>

## See Also

**The core driver:**

**[nutupsdrv](https://linux.die.net/man/8/nutupsdrv)** (8)

**The generic serial driver:**

**[genericups](https://linux.die.net/man/8/genericups)** (8)

**Internet resources:**

The NUT (Network UPS Tools) home page: [http://www.networkupstools.org/](http://www.networkupstools.org/)