---
title: "reboot(8): reboot/stop system - Linux man page"
source: "https://linux.die.net/man/8/reboot"
---

# reboot(8) - Linux man page

## Name

reboot, halt, poweroff - reboot or stop the system

## Synopsis

**reboot** [ *OPTION* ]...

**halt** [ *OPTION* ]...

**poweroff** [ *OPTION* ]...

## Description

These programs allow a system administrator to **reboot** , **halt** or **poweroff** the system.

When called with *--force* or when in runlevel **0** or **6** , this tool invokes the ***[reboot](https://linux.die.net/man/2/reboot)** (2)* system call itself and directly reboots the system. Otherwise this simply invokes the ***[shutdown](https://linux.die.net/man/8/shutdown)** (8)* tool with the appropriate arguments.

Before invoking ***[reboot](https://linux.die.net/man/2/reboot)** (2)* , a shutdown time record is first written to */var/log/wtmp*

## Options

**-f** , **--force**
: Does not invoke ***[shutdown](https://linux.die.net/man/8/shutdown)** (8)* and instead performs the actual action you would expect from the name.

**-p** , **--poweroff**
: Instructs the **halt** command to instead behave as **poweroff** .

**-w** , **--wtmp-only**
: Does not call *****[shutdown](https://linux.die.net/man/8/shutdown)** (8)*** or the *****[reboot](https://linux.die.net/man/2/reboot)** (2)*** system call and instead only writes the shutdown record to */var/log/wtmp*

**--verbose**
: Outputs slightly more verbose messages when rebooting, useful for debugging problems with shutdown.

## Environment

**RUNLEVEL**
: **reboot** will read the current runlevel from this environment variable if set in preference to reading from */var/run/utmp*

## Files

*/var/run/utmp*
: Where the current runlevel will be read from; this file will also be updated with the runlevel record being replaced by a shutdown time record.

*/var/log/wtmp*
: A new runlevel record for the shutdown time will be appended to this file.

## Author

Written by Scott James Remnant < **[scott@netsplit.com](mailto:scott@netsplit.com)** >

## Reporting Bugs

Report bugs at < ***[https://launchpad.net/upstart/+bugs](https://launchpad.net/upstart/+bugs)*** >

## Copyright

Copyright © 2009 Canonical Ltd.  
This is free software; see the source for copying conditions. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.

## See Also

***[shutdown](https://linux.die.net/man/8/shutdown)** (8) **[telinit](https://linux.die.net/man/8/telinit)** (8) **[runlevel](https://linux.die.net/man/8/runlevel)** (8)*

## Referenced By

**[killall5](https://linux.die.net/man/8/killall5)** (8), **[pidof](https://linux.die.net/man/8/pidof)** (8), **[sudo](https://linux.die.net/man/8/sudo)** (8), **[sync](https://linux.die.net/man/8/sync)** (8)