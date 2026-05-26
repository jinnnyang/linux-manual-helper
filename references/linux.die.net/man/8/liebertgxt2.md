---
title: liebertgxt2(8) - Linux man page
source: "https://linux.die.net/man/8/liebertgxt2"
---

# liebertgxt2(8) - Linux man page

## Name

liebertgxt2 - Driver for Liebert GXT2 UPS, using the ESP2 serial protocol

## Note

This man page only documents the hardware-specific features of the liebertgxt2 driver. For information about the core driver, see ***[nutupsdrv](https://linux.die.net/man/8/nutupsdrv)** (8)* .

## Supported Hardware

liebertgxt2 is experimental and will recognize only those models known to work. The driver will report the model it finds and abort if it is unknown. modelname= in ups.conf can be used to force the driver to accept the model as supported.

The driver is incomplete but supports the numerious information fields and fields necessary to make the driver useful. Potentially useful features that aren't supported are shutdown and battery test - or any command that instructs the UPS to take some action.

## Cabling

This driver expects to see 2400 baud serial data at the TX/RX pins. This driver was tested with an original cable.

## Extra Arguments

This driver supports the following optional settings in the ***[ups.conf](https://linux.die.net/man/5/ups.conf)** (5)* :

modelname= *model*
: Force the model name of *model* to be a supported model, giving you the chance to try this driver with your Liebert UPS.

## Bugs

Action commands are not supported, that includes battery test and shutdown.

## Author

Richard Gregory <r.gregory liv ac uk>. With additional information from Spiros Ioannou.

## See Also

### The core driver:

***[nutupsdrv](https://linux.die.net/man/8/nutupsdrv)** (8)*

### Internet resources:

The NUT (Network UPS Tools) home page: [http://www.networkupstools.org/](http://www.networkupstools.org/)

Partial description of the ESP2 protocol: [http://www.csc.liv.ac.uk/~greg/projects/liebertserial/](http://www.csc.liv.ac.uk/~greg/projects/liebertserial/)