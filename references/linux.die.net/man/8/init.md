---
title: "init(8): Upstart process management daemon - Linux man page"
source: "https://linux.die.net/man/8/init"
---

# init(8) - Linux man page

## Name

init - Upstart process management daemon

## Synopsis

**init** [ *OPTION* ]...

## Description

**init** is the parent of all processes on the system, it is executed by the kernel and is responsible for starting all other processes; it is the parent of all processes whose natural parents have died and it is responsible for reaping those when they die.

Processes managed by **init** are known as jobs and are defined by files in the */etc/init* directory. See ***[init](https://linux.die.net/man/5/init)** (5)* for more details on configuring Upstart.

### Events

***init** (8)* is an event-based init daemon. This means that jobs will be automatically started and stopped by changes that occur to the system state, including as a result of jobs starting and stopping.

This is different to dependency-based init daemons which start a specified set of goal jobs, and resolve the order in which they should be started and other jobs required by iterating their dependencies.

For more information on starting and stopping jobs, as well as emitting events that will automatically start and stop jobs, see the manual page for the ***[initctl](https://linux.die.net/man/8/initctl)** (8)* tool.

The primary event is the ***[startup](https://linux.die.net/man/7/startup)** (7)* event, emitted when the daemon has finished loading its configuration. Other useful events are the ***[starting](https://linux.die.net/man/7/starting)** (7)* , ***[started](https://linux.die.net/man/7/started)** (7)* , ***[stopping](https://linux.die.net/man/7/stopping)** (7)* and ***[stopped](https://linux.die.net/man/7/stopped)** (7)* events emitted as jobs change state.

### System V compatibility

The Upstart ***init** (8)* daemon does not keep track of runlevels itself, instead they are implemented entirely by its userspace tools. The event emitted to signify a change of runlevel is the ***[runlevel](https://linux.die.net/man/7/runlevel)** (7)* event. For more information see its manual page.

## Options

Options are passed to ***init** (8)* by placing them on the kernel command-line.

**--verbose**
: Outputs verbose messages about job state changes and event emissions to the system console or log, useful for debugging boot.

## Notes

**init** is not normally executed by a user process, and expects to have a process id of 1. If this is not the case, it will actually execute ***[telinit](https://linux.die.net/man/8/telinit)** (8)* and pass all arguments to that. See that manual page for further details.

## Files

*/etc/init.conf*

*/etc/init/*.conf*

## Author

Written by Scott James Remnant < **[scott@netsplit.com](mailto:scott@netsplit.com)** >

## Reporting Bugs

Report bugs at < ***[https://launchpad.net/upstart/+bugs](https://launchpad.net/upstart/+bugs)*** >

## Copyright

Copyright © 2010 Canonical Ltd.  
This is free software; see the source for copying conditions. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.

## See Also

***[init](https://linux.die.net/man/5/init)** (5) **[initctl](https://linux.die.net/man/8/initctl)** (8) **[telinit](https://linux.die.net/man/8/telinit)** (8) **[runlevel](https://linux.die.net/man/7/runlevel)** (7) **[startup](https://linux.die.net/man/7/startup)** (7) **[starting](https://linux.die.net/man/7/starting)** (7) **[started](https://linux.die.net/man/7/started)** (7) **[stopping](https://linux.die.net/man/7/stopping)** (7) **[stopped](https://linux.die.net/man/7/stopped)** (7)*

## Referenced By

**[ac](https://linux.die.net/man/1/ac)** (1), **[agetty](https://linux.die.net/man/8/agetty)** (8), **[boot](https://linux.die.net/man/7/boot)** (7), **[callback](https://linux.die.net/man/8/callback)** (8), **[cap_get_proc](https://linux.die.net/man/3/cap_get_proc)** (3), **[capset](https://linux.die.net/man/2/capset)** (2), **[change_console](https://linux.die.net/man/8/change_console)** (8), **[chkconfig](https://linux.die.net/man/8/chkconfig)** (8), **[clone](https://linux.die.net/man/2/clone)** (2), **[console](https://linux.die.net/man/4/console)** (4), **[control-alt-delete](https://linux.die.net/man/7/control-alt-delete)** (7), **[ctrlaltdel](https://linux.die.net/man/8/ctrlaltdel)** (8), **[cupsd](https://linux.die.net/man/8/cupsd)** (8), **[distccd](https://linux.die.net/man/1/distccd)** (1), **[efax](https://linux.die.net/man/1/efax)** (1), **[fax](https://linux.die.net/man/1/fax)** (1), **[fetchmail](https://linux.die.net/man/1/fetchmail)** (1), **[init_selinux](https://linux.die.net/man/8/init_selinux)** (8), **[initscript](https://linux.die.net/man/5/initscript)** (5), **[inittab](https://linux.die.net/man/5/inittab)** (5), **[keyboard-request](https://linux.die.net/man/7/keyboard-request)** (7), **[klogd](https://linux.die.net/man/8/klogd)** (8), **[last](https://linux.die.net/man/1/last)** (1), **[login](https://linux.die.net/man/1/login)** (1), **[mpadvise](https://linux.die.net/man/3/mpadvise)** (3), **[netdump](https://linux.die.net/man/8/netdump)** (8), **[netplugd](https://linux.die.net/man/8/netplugd)** (8), **[pidof](https://linux.die.net/man/8/pidof)** (8), **[power-status-changed](https://linux.die.net/man/7/power-status-changed)** (7), **[proc](https://linux.die.net/man/5/proc)** (5), **[procinfo](https://linux.die.net/man/8/procinfo)** (8), **[proofd](https://linux.die.net/man/1/proofd)** (1), **[ps](https://linux.die.net/man/1/ps)** (1), **[ptrace](https://linux.die.net/man/2/ptrace)** (2), **[rootd](https://linux.die.net/man/1/rootd)** (1), **[rsyslogd](https://linux.die.net/man/8/rsyslogd)** (8), **[runlevel](https://linux.die.net/man/8/runlevel)** (8), **[schroot-setup](https://linux.die.net/man/5/schroot-setup)** (5), **[shutdown](https://linux.die.net/man/8/shutdown)** (8), **[status](https://linux.die.net/man/8/status)** (8), **[sulogin](https://linux.die.net/man/8/sulogin)** (8), **[swapon](https://linux.die.net/man/8/swapon)** (8), **[switch_root](https://linux.die.net/man/8/switch_root)** (8), **[syslogd](https://linux.die.net/man/8/syslogd)** (8), **[ttyslot](https://linux.die.net/man/3/ttyslot)** (3), **[utmp](https://linux.die.net/man/5/utmp)** (5), **[vhangup](https://linux.die.net/man/2/vhangup)** (2), **[wait](https://linux.die.net/man/2/wait)** (2), **[xdm](https://linux.die.net/man/1/xdm)** (1), **[xproofd](https://linux.die.net/man/1/xproofd)** (1), **[xserver](https://linux.die.net/man/1/xserver)** (1)