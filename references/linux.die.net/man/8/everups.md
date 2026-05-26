---
title: "everups(8): Driver for Ever UPS models - Linux man page"
source: "https://linux.die.net/man/8/everups"
---

# everups(8) - Linux man page

## Name

everups - Driver for Ever UPS models

## Note

This man page only documents the hardware-specific features of the everups driver. For information about the core driver, see **[nutupsdrv](https://linux.die.net/man/8/nutupsdrv)** (8).

## Supported Hardware

This driver should recognize the NET *-DPC and AP *-PRO models.

## Extra Arguments

This driver does not support any extra settings in the **[ups.conf](https://linux.die.net/man/5/ups.conf)** (5).

## Bugs

This UPS can only switch off the load if it's running on battery. This means you may be vulnerable to power races if your shutdown scripts don't sleep and force a reboot.

## Author

Bartek Szady <[bszx@bszxdomain.edu.eu.org](mailto:bszx@bszxdomain.edu.eu.org)>

## See Also

**The core driver:**

**[nutupsdrv](https://linux.die.net/man/8/nutupsdrv)** (8)

**Internet resources:**

The NUT (Network UPS Tools) home page: [http://www.networkupstools.org/](http://www.networkupstools.org/)

## Referenced By

**[upsd](https://linux.die.net/man/8/upsd)** (8)