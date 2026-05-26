---
title: solis(8) - Linux man page
source: "https://linux.die.net/man/8/solis"
---

# solis(8) - Linux man page

## Name

solis - Driver for Brazilian Microsol SOLIS UPS equipment

## Note

This man page only documents the hardware-specific features of the solis driver. For information about the core driver, see **[nutupsdrv](https://linux.die.net/man/8/nutupsdrv)** (8).

## Supported Hardware

This driver has been tested with :

: • Solis 1000 VA
: • Solis 1500 VA
: • Solis 2000 VA
: • Solis 3000 VA

All Solis models are sinusoidal on-line

## Extra Arguments

This driver support the following extra optional settings in the **[ups.conf](https://linux.die.net/man/5/ups.conf)** (5).

**battext = n** - (default = 0, no extra battery, where n = Ampere*hour )

**prgshut = 1** - (default = 0, no programable shutdown )

## Commands

• shutdown.return - Shut down in .3 minutes and restart in .3 minutes

: • shutdown.stayoff - Shut down in .3 minutes and do not return

## Author

Silvino B. Magalhães <[sbm2yk@gmail.com](mailto:sbm2yk@gmail.com)>

## See Also

**The core driver:**

**[nutupsdrv](https://linux.die.net/man/8/nutupsdrv)** (8)

**Internet resources:**

The NUT (Network UPS Tools) home page: [http://www.networkupstools.org/](http://www.networkupstools.org/)