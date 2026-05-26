---
title: belkin(8) - Linux man page
source: "https://linux.die.net/man/8/belkin"
---

# belkin(8) - Linux man page

## Name

belkin - Driver for Belkin serial UPS equipment

## Note

This man page only documents the hardware-specific features of the belkin driver. For information about the core driver, see **[nutupsdrv](https://linux.die.net/man/8/nutupsdrv)** (8).

## Supported Hardware

The **belkin** driver is known to support the Regulator Pro 525 (F6C525-SER). Other similar models such as the 425 and 625 should also work.

The Trust UPS and older Belkin units are not supported.

## Extra Arguments

This driver does not support any extra settings in the **[ups.conf](https://linux.die.net/man/5/ups.conf)** (5).

## Bugs

There are dragons lurking within the protocol to this UPS. I have one that essentially behaves like a glorified power strip due to some invasive probing on my part. Don't mess with it directly.

: 
  **Note**
  
  the driver doesn't go anywhere near these character sequences, so it won't zap your UPS. I only mention this here as yet another reminder of the perils of closed hardware.

## See Also

**The core driver:**

**[nutupsdrv](https://linux.die.net/man/8/nutupsdrv)** (8)

**Internet resources:**

The NUT (Network UPS Tools) home page: [http://www.networkupstools.org/](http://www.networkupstools.org/)

## Referenced By

**[belkinunv](https://linux.die.net/man/8/belkinunv)** (8), **[upsd](https://linux.die.net/man/8/upsd)** (8)