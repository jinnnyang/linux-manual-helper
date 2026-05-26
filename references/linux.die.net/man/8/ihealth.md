---
title: ihealth(8) - Linux man page
source: "https://linux.die.net/man/8/ihealth"
---

# ihealth(8) - Linux man page

## Name

ipmiutil health- show IPMI health

## Synopsis

**ipmiutil health [-ifhglmnopqsx -N node -U user -P/-R pswd -EFJTVY]**

## Description

*ipmiutil* health is a program that uses IPMI commands to show the health of the BMC. This utility can use either the /dev/ipmi0 driver from OpenIPMI, the /dev/imb driver from Intel, the /dev/ipmikcs driver from valinux, direct user-space IOs, or the IPMI LAN interface if -N.

## Options

Command line options are described below.

-c
: Show canonical, delimited output.

-f
: Show the FRUSDR version also.

-g
: Show the IPMI GUID of this system. The GUID is a read-only unique identifier.

-h
: Check the health of the HotSwap Controller also.

-l
: Show the IPMI LAN channel statistics also.

-m 002000
: Target a specific MC (e.g. bus 00, sa 20, lun 00). This could be used for PICMG or ATCA blade systems. The trailing character, if present, indicates SMI addressing if 's', or IPMB addressing if 'i' or not present.

-n string
: Set the System Name to this string in the IPMI System Information.

-o string
: Set the Primary Operating System to this string in the IPMI System Information.

-p 1
: Set the chassis Power restore policy, governing the desired behavior when power was lost and is restored. Values: 0 = stay off, 1 = last state, 2 = always on.

-q string
: Set the Secondary Operating System to this string in the IPMI System Information.

-s
: Show the IPMI Session information also.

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
: Force the driver type to one of the followng: imb, va, open, gnu, landesk, lan, lan2, lan2i, kcs, smb. Note that lan2i means lan2 with intelplus. The default is to detect any available driver type and use it.

-J
: Use the specified LanPlus cipher suite (0 thru 14): 0=none/none/none, 1=sha1/none/none, 2=sha1/sha1/none, 3=sha1/sha1/cbc128, 4=sha1/sha1/xrc4_128, 5=sha1/sha1/xrc4_40, 6=md5/none/none, ... 14=md5/md5/xrc4_40. Default is 3.

-T
: Use a specified IPMI LAN Authentication Type: 0=None, 1=MD2, 2=MD5, 4=Straight Password, 5=OEM.

-V
: Use a specified IPMI LAN privilege level. 1=Callback level, 2=User level, 3=Operator level, 4=Administrator level (default), 5=OEM level.

-Y
: Yes, do prompt the user for the IPMI LAN remote password. Alternatives for the password are -E or -P.

## See Also

***[ipmiutil](https://linux.die.net/man/8/ipmiutil)** (8) **[ialarms](https://linux.die.net/man/8/ialarms)** (8) **[iconfig](https://linux.die.net/man/8/iconfig)** (8) **[icmd](https://linux.die.net/man/8/icmd)** (8) **[idiscover](https://linux.die.net/man/8/idiscover)** (8) **[ievents](https://linux.die.net/man/8/ievents)** (8) **[ifru](https://linux.die.net/man/8/ifru)** (8) **[igetevent](https://linux.die.net/man/8/igetevent)** (8) **[ilan](https://linux.die.net/man/8/ilan)** (8) **[ireset](https://linux.die.net/man/8/ireset)** (8) **[isel](https://linux.die.net/man/8/isel)** (8) **[isensor](https://linux.die.net/man/8/isensor)** (8) **[iserial](https://linux.die.net/man/8/iserial)** (8) **[isol](https://linux.die.net/man/8/isol)** (8) **[iwdt](https://linux.die.net/man/8/iwdt)** (8)*

## Warnings

See [http://ipmiutil.sourceforge.net/](http://ipmiutil.sourceforge.net/) for the latest version of ipmiutil and any bug fix list.

## Copyright

Copyright © 2009 Kontron America, Inc.

See the file COPYING in the distribution for more details regarding redistribution.

This utility is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY.

## Author

Andy Cress <arcress at users.sourceforge.net>

## Referenced By

**[idcmi](https://linux.die.net/man/8/idcmi)** (8), **[idelloem](https://linux.die.net/man/8/idelloem)** (8), **[iekanalyzer](https://linux.die.net/man/8/iekanalyzer)** (8), **[ifirewall](https://linux.die.net/man/8/ifirewall)** (8), **[ifwum](https://linux.die.net/man/8/ifwum)** (8), **[ihpm](https://linux.die.net/man/8/ihpm)** (8), **[ipicmg](https://linux.die.net/man/8/ipicmg)** (8), **[ipmi_port](https://linux.die.net/man/8/ipmi_port)** (8), **[isunoem](https://linux.die.net/man/8/isunoem)** (8), **[itsol](https://linux.die.net/man/8/itsol)** (8)