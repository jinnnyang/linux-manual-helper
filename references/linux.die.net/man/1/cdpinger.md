---
title: cdpinger(1) - Linux man page
source: "https://linux.die.net/man/1/cdpinger"
---

# cdpinger(1) - Linux man page

## Name

cdpinger -- notifier for cd insertion and removal events

## Synopsis

**cdpinger** <device>

## Description

**cdpinger** is a program that informs ***[ltspfsd](https://linux.die.net/man/1/ltspfsd)** (1)* that a cd has been inserted or removed. This program is not intended to be run manually, but by udev scripts from the ltspfsd package installed on a thin client.

## See Also

***[ltspfs](https://linux.die.net/man/1/ltspfs)** (1)* , ***[ltspfsd](https://linux.die.net/man/1/ltspfsd)** (1)*

## Author

This manual page was written by Vagrant Cascadian [vagrant@freegeek.org](mailto:vagrant@freegeek.org) for the **Debian** system (but may be used by others). Permission is granted to copy, distribute and/or modify this document under the terms of the GNU General Public License, Version 2 any later version published by the Free Software Foundation.

On Debian systems, the complete text of the GNU General Public License can be found in /usr/share/common-licenses/GPL.