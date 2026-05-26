---
title: safenet(8) - Linux man page
source: "https://linux.die.net/man/8/safenet"
---

# safenet(8) - Linux man page

## Name

safenet - Driver for SafeNet compatible UPS equipment

## Note

This man page only documents the hardware-specific features of the safenet driver. For information about the core driver, see **[nutupsdrv](https://linux.die.net/man/8/nutupsdrv)** (8).

## Supported Hardware

This driver supports UPS equipment which can be controlled via SafeNet v1.0 for Windows (serial interface only).

## Extra Arguments

This driver supports the following optional settings in the **[ups.conf](https://linux.die.net/man/5/ups.conf)** (5) file:

**manufacturer=** *value*

: Autodetection of this parameter is not possible yet (and it probably never will be). Therefore, this user-defined string accepts any name. The default is *unknown* .

**modelname=** *value*
: Like manufacturer above. The default is *unknown* .

**serialnumber=** *value*
: Like manufacturer above. The default is *unknown* .

**ondelay=** *value*
: Time to wait before switching on the UPS (minutes). Defaults to 1 minute.

**offdelay=** *value*
: Time to wait before shutting down the UPS (seconds). Defaults to 30 seconds.

## Upscmd

This driver supports some instant commands (see **[upscmd](https://linux.die.net/man/8/upscmd)** (8)):

**test.battery.start**

: Start UPS self test

**test.battery.stop**
: Cancel UPS self test

**test.failure.start**
: Start simulated power failure

**test.failure.stop**
: Cancel simulated power failure

**beeper.enable**
: Enable the UPS beeper

**beeper.mute**
: Temporarily mute the UPS beeper

**beeper.toggle**
: Toggle the UPS beeper

**shutdown.return**
: Turn off the load and wait for the power to return. Uses the timer defined by **offdelay** .

**shutdown.reboot**
: Turn off the load and return. Uses the timers defined by **offdelay** and **ondelay** .

## Known Problems

If you run the **shutdown.return** command with mains present, the output may stay on or switch off and not back on again. The **shutdown.reboot** command will unconditionally switch on the load again (with or without mains present).

If the driver is called with the *-k* option (or through **upsdrvctl shutdown** ) it tries to detect which command should be used in an attempt to stay off until mains is present again or to cycle the output if the power returned in the mean time. This isn't bullet-proof, and you should be prepared that the power will either not be shutdown, or that it doesn't return when the power comes back.

## Author

Arjen de Korte <adkorte-guest at alioth.debian.org>

## See Also

**The core driver:**

**[nutupsdrv](https://linux.die.net/man/8/nutupsdrv)** (8)

**Internet resources:**

The NUT (Network UPS Tools) home page: [http://www.networkupstools.org/](http://www.networkupstools.org/)

## Referenced By

**[upsd](https://linux.die.net/man/8/upsd)** (8)