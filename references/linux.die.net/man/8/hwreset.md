---
title: "hwreset(8): perform hardware reset on system - Linux man page"
source: "https://linux.die.net/man/8/hwreset"
---

# hwreset(8) - Linux man page

## Name

hwreset - perform a hardware reset on the system

## Synopsis

**hwreset [-dcnorsx -N node -U user -P/-R pswd -ETVF]**

## Description

*hwreset* is a program that uses IPMI commands to perform a hardware reset of the chassis, or boot to a specific device. This utility can use either the /dev/ipmi0 driver from OpenIPMI, the /dev/imb driver from Intel, the /dev/ipmikcs driver from valinux, direct user-space IOs, or the IPMI LAN interface if -N.

## Options

Command line options are described below.

-c
: Power Cycle the system chassis

-d
: Power Down the system chassis

-u
: Power Up the system chassis

-n
: Send NMI to the system

-p
: Reboots to PXE network boot, for this reboot only.

-o
: Do a soft shutdown of the OS, and then reset. Note that remote soft shutdown (-o -N) requires getevent -a on the target server.

-D
: Do a soft shutdown of the OS, and then power down. Note that remote soft shutdown (-o -N) requires getevent -a on the target server.

-s
: Do a hard reset and reboot to the Service Partition, for this reboot only. Reboots to the default if no service partition is configured.

-b
: Do a hard reset and reboot to the BIOS Setup menu, for this reboot only.

-e
: Reboots to EFI, if EFI boot is enabled, for this reboot only.

-f
: Reboots to Floppy/Removable, for this reboot only.

-h
: Reboots to a Hard Disk, for this reboot only.

-m
: Reboots to CDROM Media, for this reboot only.

-p
: Reboots to PXE

-r
: Hard Reset the system chassis (default action)

-s
: Reset and boot to the Service Partition

-w
: Wait for BMC ready after a reset before exiting the utility.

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

***[alarms](https://linux.die.net/man/8/alarms)** (8) **[bmchealth](https://linux.die.net/man/8/bmchealth)** (8) **[fruconfig](https://linux.die.net/man/8/fruconfig)** (8) **[getevent](https://linux.die.net/man/8/getevent)** (8) **[icmd](https://linux.die.net/man/8/icmd)** (8) **[pefconfig](https://linux.die.net/man/8/pefconfig)** (8) **[sensor](https://linux.die.net/man/8/sensor)** (8) **[showsel](https://linux.die.net/man/8/showsel)** (8) **[tmconfig](https://linux.die.net/man/8/tmconfig)** (8) **[wdt](https://linux.die.net/man/8/wdt)** (8)*

## Warnings

See [http://ipmiutil.sourceforge.net/](http://ipmiutil.sourceforge.net/) for the latest version of hwreset and any bug fix list.

## Copyright

Copyright © 2001-2003 Intel Corp.

See the file COPYING in the distribution for more details regarding redistribution.

This utility is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY.

## Author

Andy Cress <[arcress@users.sourceforge.net](mailto:arcress@users.sourceforge.net)>

## Referenced By

**[isolconsole](https://linux.die.net/man/8/isolconsole)** (8)