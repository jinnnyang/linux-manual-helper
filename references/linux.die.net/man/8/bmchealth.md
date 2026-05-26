---
title: "bmchealth(8): BMC health - Linux man page"
source: "https://linux.die.net/man/8/bmchealth"
---

# bmchealth(8) - Linux man page

## Name

bmchealth - show BMC health

## Synopsis

**bmchealth [-hx -N node -U user -P/-R pswd -ETVF]**

## Description

*bmchealth* is a program that uses IPMI commands to show the health of the BMC. This utility can use either the /dev/ipmi0 driver from OpenIPMI, the /dev/imb driver from Intel, the /dev/ipmikcs driver from valinux, direct user-space IOs, or the IPMI LAN interface if -N.

## Options

Command line options are described below.

-h
: Check the health of the HotSwap Controller also.

-x
: Causes extra debug messages to be displayed.

-N nodename
: Nodename or IP address of the remote target system. If a nodename is specified, IPMI LAN interface is used. Otherwise the local system management interface is used.

-P/-R rmt_pswd
: Remote password for the nodename given. The default is a null password.

-U rmt_user
: Remote username for the nodename given. The default is a null username.

-E
: Use the remote password from Environment variable IPMI_PASSWORD.

-F drv_t
: Force the driver type to one of the followng: imb, va, open, gnu, landesk, lan2, lan, kcs, smb. The default is to detect any available driver type and use it.

-T
: Use a specified IPMI LAN Authentication Type: 0=None, 1=MD2, 2=MD5, 4=Straight Password, 5=OEM.

-V
: Use a specified IPMI LAN privilege level. 1=Callback level, 2=User level, 3=Operator level, 4=Administrator level (default), 5=OEM level.

-Y
: Yes, do prompt the user for the IPMI LAN remote password. Alternatives for the password are -E or -P.

## See Also

***[alarms](https://linux.die.net/man/8/alarms)** (8) **[fruconfig](https://linux.die.net/man/8/fruconfig)** (8) **[getevent](https://linux.die.net/man/8/getevent)** (8) **[hwreset](https://linux.die.net/man/8/hwreset)** (8) **[icmd](https://linux.die.net/man/8/icmd)** (8) **[pefconfig](https://linux.die.net/man/8/pefconfig)** (8) **[sensor](https://linux.die.net/man/8/sensor)** (8) **[showsel](https://linux.die.net/man/8/showsel)** (8) **[tmconfig](https://linux.die.net/man/8/tmconfig)** (8) **[wdt](https://linux.die.net/man/8/wdt)** (8)*

## Warnings

See [http://ipmiutil.sourceforge.net/](http://ipmiutil.sourceforge.net/) for the latest version of alarms and any bug fix list.

## Copyright

Copyright © 2001-2006 Intel Corp.

See the file COPYING in the distribution for more details regarding redistribution.

This utility is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY.

## Author

Andy Cress <[arcress@users.sourceforge.net](mailto:arcress@users.sourceforge.net)>

## Referenced By

**[isolconsole](https://linux.die.net/man/8/isolconsole)** (8)