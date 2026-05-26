---
title: liebert-esp2(8) - Linux man page
source: "https://linux.die.net/man/8/liebert-esp2"
---

# liebert-esp2(8) - Linux man page

## Name

liebert-esp2 - Driver for Liebert UPS, using the ESP-II serial protocol

## Note

This man page only documents the hardware-specific features of the liebert-esp2 driver. For information about the core driver, see **[nutupsdrv](https://linux.die.net/man/8/nutupsdrv)** (8).

## Supported Hardware

This is an experimental driver. You have been warned.

## Extra Arguments

This driver supports the following optional settings in **[ups.conf](https://linux.die.net/man/5/ups.conf)** (5):

**baudrate=** *num*

: Set the speed of the serial connection - 1200, 2400 (default), 4800, 9600 or 19200.

## Author

Richard Gregory <R.Gregory at liverpool.ac.uk>, Arjen de Korte <adkorte-guest at alioth.debian.org>

## See Also

**The core driver:**

**[nutupsdrv](https://linux.die.net/man/8/nutupsdrv)** (8)

**Internet resources:**

The NUT (Network UPS Tools) home page: [http://www.networkupstools.org/](http://www.networkupstools.org/)