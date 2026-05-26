---
title: iw(8) - Linux man page
source: "https://linux.die.net/man/8/iw"
---

# iw(8) - Linux man page

## Name

iw - show / manipulate wireless devices and their configuration

## Synopsis

**iw** [ *OPTIONS* ] { **help** | *OBJECT COMMAND* }

*OBJECT* := { **dev** | **phy** | **reg** }

*OPTIONS* := { --version | --debug }

## Options

**--version**

: print version information and exit.

**--debug**
: enable netlink message debugging.

## Iw - Command Syntax

*OBJECT*

**dev <interface name>**
: - network interface.

**phy <phy name>**
: - wireless hardware device (by name).

**phy#<phy index>**
: - wireless hardware device (by index).

**reg**

- regulatory agent.

*COMMAND*

Specifies the action to perform on the object. The set of possible actions depends on the object type. **iw help** will print all supported commands.

## See Also

**[ip](https://linux.die.net/man/8/ip)** (8), **[crda](https://linux.die.net/man/8/crda)** (8), **[regdbdump](https://linux.die.net/man/8/regdbdump)** (8), **[regulatory.bin](https://linux.die.net/man/5/regulatory.bin)** (5)

**[http://wireless.kernel.org/en/users/Documentation/iw](http://wireless.kernel.org/en/users/Documentation/iw)**