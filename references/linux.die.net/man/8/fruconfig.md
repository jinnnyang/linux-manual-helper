---
title: "fruconfig(8): Field Replacable Unit config data - Linux man page"
source: "https://linux.die.net/man/8/fruconfig"
---

# fruconfig(8) - Linux man page

## Name

fruconfig - show Field Replacable Unit configuration data

## Synopsis

**fruconfig [-abmsx -N node -U user -P/-R pswd -ETVF]**

## Description

*fruconfig* is a program that uses IPMI commands to show FRU configuration data and optionally write an asset tag string into the FRU data. Setting the asset tag is a function that can be used to uniquely identify the unit, even if the storage devices are removed or changed. This utility can use either the /dev/ipmi0 driver from OpenIPMI, the /dev/imb driver from Intel, the /dev/ipmikcs driver from valinux, direct user-space IOs, or the IPMI LAN interface if -N.

## Options

Command line options are described below.

-a asset_string
: This option specifies an asset tag string to be written to the baseboard FRU Product area. The asset tag length is limited by the existing FRU Product data, but is usually allowed up to 16 characters.

-b
: Only show the Baseboard FRU data. The default behavior is to also scan for any SDR FRU data or DIMM SPD data referenced by the SDRs.

-m 002000
: Show FRU for a specific MC (e.g. bus 00, sa 20, lun 00). This would be used for PICMG or ATCA blade systems.

-s serial_num
: This option specifies a serial number string to be written to the baseboard FRU Product area. The serial number can be any string up to 16 characters.

-x
: Causes eXtra debug messages to be displayed.

-N nodename
: Nodename or IP address of the remote target system. If a nodename is specified, IPMI LAN interface is used. Otherwise the local system management interface is used.

-U rmt_user
: Remote username for the nodename given. The default is a null username.

-P/-R rmt_pswd
: Remote password for the nodename given. The default is a null password.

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

***[alarms](https://linux.die.net/man/8/alarms)** (8) **[bmchealth](https://linux.die.net/man/8/bmchealth)** (8) **[getevent](https://linux.die.net/man/8/getevent)** (8) **[hwreset](https://linux.die.net/man/8/hwreset)** (8) **[icmd](https://linux.die.net/man/8/icmd)** (8) **[pefconfig](https://linux.die.net/man/8/pefconfig)** (8) **[sensor](https://linux.die.net/man/8/sensor)** (8) **[showsel](https://linux.die.net/man/8/showsel)** (8) **[tmconfig](https://linux.die.net/man/8/tmconfig)** (8) **[wdt](https://linux.die.net/man/8/wdt)** (8)*

## Warnings

See [http://ipmiutil.sourceforge.net/](http://ipmiutil.sourceforge.net/) for the latest version of fruconfig and any bug fix list.

## Copyright

Copyright © 2001-2003 Intel Corp.

See the file COPYING in the distribution for more details regarding redistribution.

This utility is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY.

## Author

Andy Cress <[arcress@users.sourceforge.net](mailto:arcress@users.sourceforge.net)>

## Referenced By

**[isolconsole](https://linux.die.net/man/8/isolconsole)** (8)