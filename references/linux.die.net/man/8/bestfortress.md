---
title: bestfortress(8) - Linux man page
source: "https://linux.die.net/man/8/bestfortress"
---

# bestfortress(8) - Linux man page

## Name

bestfortress - Driver for old Best Fortress UPS equipment

## Note

This man page only documents the hardware-specific features of the bestfortress driver. For information about the core driver, see **[nutupsdrv](https://linux.die.net/man/8/nutupsdrv)** (8).

## Supported Hardware

This driver supports old Best Fortress UPS equipment using a serial connection.

## Extra Arguments

This driver supports the following optional settings in the **[ups.conf](https://linux.die.net/man/5/ups.conf)** (5):

**baudrate** = *num*

: Set the speed of the serial connection - 1200, 2400, 4800 or 9600.

**max_load** = *VA*
: Set the full-scale value of the **ups.load** variable.

## Author

Holger Dietze <[holger.dietze@advis.de](mailto:holger.dietze@advis.de)>, Stuart D. Gathman <[stuart@bmsi.com](mailto:stuart@bmsi.com)>

## See Also

**The core driver:**

**[nutupsdrv](https://linux.die.net/man/8/nutupsdrv)** (8)

**The newer Best Power drivers:**

**[bestups](https://linux.die.net/man/8/bestups)** (8), **[bestuferrups](https://linux.die.net/man/8/bestuferrups)** (8), **[bestfcom](https://linux.die.net/man/8/bestfcom)** (8)

**Internet resources:**

The NUT (Network UPS Tools) home page: [http://www.networkupstools.org/](http://www.networkupstools.org/)