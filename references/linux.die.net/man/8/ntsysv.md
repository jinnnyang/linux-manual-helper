---
title: ntsysv(8) - Linux man page
source: "https://linux.die.net/man/8/ntsysv"
---

# ntsysv(8) - Linux man page

## Name

ntsysv - simple interface for configuring runlevels

## Synopsis

**ntsysv** [--back] [--level <levels>]

## Description

**ntsysv** is a simple interface for configuring runlevel services which are also configurable through **chkconfig** . By default, it configures the current runlevel. If the user would like to configure other runlevels, those levels can be specified on the command line by listing the levels after **--level** , without any spaces. For example, the option *--level 016* edits runlevels 0, 1, and 6.

A service is considered to be started in the runlevel set if it is started in any of the runlevels which are being edited.

The **ntsysv** window normally contains a **Cancel** button. If **--back** is specified, a **Back** button appears instead.

## Return Codes

**ntsysv** returns 0 on success, 2 on error, and 1 if the user cancelled (or backed out of) the program.

## See Also

**[chkconfig](https://linux.die.net/man/8/chkconfig)** (8),

## Author

```
Erik Troan <ewt@redhat.com>
```

## Referenced By

**[service](https://linux.die.net/man/8/service)** (8), **[sys-unconfig](https://linux.die.net/man/8/sys-unconfig)** (8), **[system-config-services](https://linux.die.net/man/8/system-config-services)** (8)