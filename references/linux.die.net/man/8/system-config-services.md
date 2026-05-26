---
title: system-config-services(8) - Linux man page
source: "https://linux.die.net/man/8/system-config-services"
---

# system-config-services(8) - Linux man page

## Name

system-config-services - Service Configuration Utility

## Synopsis

system-config-services

## Description

This is a graphical tool for enabling and disabling services (including xinetd services). Functionality to start, stop, and restart services is also included.

## Options

None

## Files

```
/usr/bin/system-config-services
/usr/share/system-config-services/*
```

## Examples

To run this program simply type:

system-config-services

## See Also

***[chkconfig](https://linux.die.net/man/8/chkconfig)** (8) **[ntsysv](https://linux.die.net/man/8/ntsysv)** (8)*

## Bugs

- Some services will not start or stop properly if started anywhere but the console (system-config-services will appear to hang in these instances). This is not a bug in system-config-services, but in the individual services.

- Some services are incredibly hard to detect if they are running or not. While there are workarounds present to deal with these, it can't be guaranteed that they're detected properly. Please file bugs against the system-config-services component at [http://bugzilla.redhat.com](http://bugzilla.redhat.com/) if you encounter such services.

## Authors

```
Tim Powers <timp@redhat.com>
Bill Nottingham <notting@redhat.com>
Dan Walsh <dwalsh@redhat.com>
Nils Philippsen <nphilipp@redhat.com>
```