---
title: "imvirt(1): detects several virtualizations - Linux man page"
source: "https://linux.die.net/man/1/imvirt"
---

# imvirt(1) - Linux man page

## Name

imvirt - detects several virtualizations

## Synopsis

**imvirt**

## Description

This manual page documents briefly the **imvirt** script. **imvirt** tries to detect if it runs on a physical machine or on a virtualized one. If it detects that it is a virtualized one it also tries to find out which virtualization technology is used.

## Usage

**imvirt** does not need any arguments. But there is at the moment a restriction if you do not call this script with the administrative root user, because **imvirt** also uses **dmidecode** to determine the used virtualization technology. **dmidecode** itself needs root privileges to accesss /dev/mem. So on you have to wrap **imvirt** with sudo if you want to detect every virtualization technology.

## See Also

***[dmidecode](https://linux.die.net/man/8/dmidecode)** (8)*

## Author

This manual page was written by Patrick Matth[:a]i <[patrick.matthaei@web.de](mailto:patrick.matthaei@web.de)> for imvirt. Permission is granted to copy, distribute and/or modify this document under the terms of the GNU General Public License, Version 2 any later version published by the Free Software Foundation.