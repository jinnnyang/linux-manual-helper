---
title: "waproamd.conf(5): waproamd config file - Linux man page"
source: "https://linux.die.net/man/5/waproamd.conf"
---

# waproamd.conf(5) - Linux man page

## Name

waproamd.conf - waproamd configuration file

## Synopsis

**/etc/waproamd/waproamd.conf**

## Description

waproamd.conf is the configuration file for waproamd. It is a shell script that is sourced by the init script starting the daemon. It shall be used to set environment variables which are interpreted by the init script:

## Options

**INTERFACES**
: Specifies the wireless network interfaces to monitor. It has to contain a space seperated list of network interfaces names. Most users will probably use "wlan0" or "eth0" here, however you may add additional interfaces for monitoring more than one device. A special value is supported as well: "auto" will enable a more or less working automatic detection of available network devices. This won't make you happy when using network module auto loading, since it cannot detect currently unloaded network devices.

**ARGS**
: Additional command line arguments for waproamd invocation. See *****[waproamd](https://linux.die.net/man/8/waproamd)** (8)*** for further information.

**ARGS_** *iface*
: If specified for an interface this variable takes precedence over ARGS. This may be useful if more than one network device is present.

## See Also

*****[waproamd](https://linux.die.net/man/8/waproamd)** (8)***

## Comments

This man page was written using *****xmltoman** (1)*** by Oliver Kurth.