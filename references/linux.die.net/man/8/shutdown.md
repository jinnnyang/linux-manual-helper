---
title: "shutdown(8): bring system down - Linux man page"
source: "https://linux.die.net/man/8/shutdown"
---

# shutdown(8) - Linux man page

## Name

shutdown - bring the system down

## Synopsis

**shutdown** [ *OPTION* ]... *TIME* [ *MESSAGE* ]

## Description

**shutdown** arranges for the system to be brought down in a safe way. All logged-in users are notified that the system is going down and, within the last five minutes of *TIME* , new logins are prevented.

*TIME* may have different formats, the most common is simply the word ' *now* ' which will bring the system down immediately. Other valid formats are *+m* , where *m* is the number of minutes to wait until shutting down and *hh:mm* which specifies the time on the 24hr clock.

Once *TIME* has elapsed, **shutdown** sends a request to the ***[init](https://linux.die.net/man/8/init)** (8)* daemon to bring the system down into the appropriate runlevel.

This is performed by emitting the ***[runlevel](https://linux.die.net/man/7/runlevel)** (7)* event, which includes the new runlevel in the **RUNLEVEL** environment variable as well as the previous runlevel (obtained from the environment or from */var/run/utmp* ) in the **PREVLEVEL** variable. An additional **INIT_HALT** variable may be set, this will contain the value *HALT* when bringing the system down for halt and *POWEROFF* when bringing the system down for power off.

## Options

**-r**
: Requests that the system be rebooted after it has been brought down.

**-h**
: Requests that the system be either halted or powered off after it has been brought down, with the choice as to which left up to the system.

**-H**
: Requests that the system be halted after it has been brought down.

**-P**
: Requests that the system be powered off after it has been brought down.

**-c**
: Cancels a running shutdown. *TIME* is not specified with this option, the first argument is *MESSAGE.*

**-k**
: Only send out the warning messages and disable logins, do not actually bring the system down.

## Environment

**RUNLEVEL**
: **shutdown** will read the current runlevel from this environment variable if set in preference to reading from */var/run/utmp*

## Files

*/var/run/utmp*
: Where the current runlevel will be read from; this file will also be updated with the new runlevel.

*/var/log/wtmp*
: A new runlevel record will be appended to this file for the new runlevel.

## Notes

The Upstart ***[init](https://linux.die.net/man/8/init)** (8)* daemon does not keep track of runlevels itself, instead they are implemented entirely by its userspace tools.

See ***[runlevel](https://linux.die.net/man/7/runlevel)** (7)* for more details.

## Author

Written by Scott James Remnant < **[scott@netsplit.com](mailto:scott@netsplit.com)** >

## Reporting Bugs

Report bugs at < ***[https://launchpad.net/upstart/+bugs](https://launchpad.net/upstart/+bugs)*** >

## Copyright

Copyright © 2009 Canonical Ltd.  
This is free software; see the source for copying conditions. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.

## See Also

***[runlevel](https://linux.die.net/man/7/runlevel)** (7) **[init](https://linux.die.net/man/8/init)** (8) **[telinit](https://linux.die.net/man/8/telinit)** (8) **[reboot](https://linux.die.net/man/8/reboot)** (8)*

## Referenced By

**[apccontrol](https://linux.die.net/man/8/apccontrol)** (8), **[boot](https://linux.die.net/man/7/boot)** (7), **[control-alt-delete](https://linux.die.net/man/7/control-alt-delete)** (7), **[last](https://linux.die.net/man/1/last)** (1), **[login](https://linux.die.net/man/1/login)** (1), **[nologin](https://linux.die.net/man/5/nologin)** (5), **[pidof](https://linux.die.net/man/8/pidof)** (8), **[runlevel](https://linux.die.net/man/8/runlevel)** (8), **[shutdown_selinux](https://linux.die.net/man/8/shutdown_selinux)** (8), **[status](https://linux.die.net/man/8/status)** (8), **[sudo](https://linux.die.net/man/8/sudo)** (8), **[sync](https://linux.die.net/man/8/sync)** (8)