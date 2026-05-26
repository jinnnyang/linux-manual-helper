---
title: nm-system-settings.conf(5) - Linux man page
source: "https://linux.die.net/man/5/nm-system-settings.conf"
---

# nm-system-settings.conf(5) - Linux man page

## Name

nm-system-settings.conf - Deprecated NetworkManager configuration file

## Synopsis

/etc/NetworkManager/nm-system-settings.conf  
or  
*<SYSCONFDIR>* /NetworkManager/nm-system-settings.conf  
where <SYSCONFDIR> depends on your distribution or build.

## Description

*nm-system-settings.conf* is a deprecated configuration file for ***NetworkManager** (5)* . While this file can still be used, NetworkManager now defaults to reading the config file <SYSCONFDIR>/NetworkManager/NetworkManager.conf instead, falling back to nm-system-settings.conf if NetworkManager.conf does not exist.

## See Also

***[networkmanager](https://linux.die.net/man/8/networkmanager)** (8)* , ***[networkmanager.conf](https://linux.die.net/man/5/networkmanager.conf)** (5)* , ***[nm-tool](https://linux.die.net/man/1/nm-tool)** (1)* .