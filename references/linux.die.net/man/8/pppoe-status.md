---
title: "pppoe-status(8): report on status of PPPoE link - Linux man page"
source: "https://linux.die.net/man/8/pppoe-status"
---

# pppoe-status(8) - Linux man page

## Name

pppoe-status - Shell script to report on status of PPPoE link

## Synopsis

**pppoe-status** [ *config_file* ]

## Description

**pppoe-status** is a shell script which checks the status of the PPPoE link established by the Roaring Penguin user-space PPPoE client. If you omit *config_file* , the default file **/etc/sysconfig/network-scripts/ifcfg-ppp0** is used.

## Author

**pppoe-status** was written by David F. Skoll <[dfs@roaringpenguin.com](mailto:dfs@roaringpenguin.com)>.

The **pppoe** home page is [http://www.roaringpenguin.com/pppoe/](http://www.roaringpenguin.com/pppoe/).

## See Also

**[pppoe](https://linux.die.net/man/8/pppoe)** (8), **[pppoe-start](https://linux.die.net/man/8/pppoe-start)** (8), **[pppoe-connect](https://linux.die.net/man/8/pppoe-connect)** (8), **[pppd](https://linux.die.net/man/8/pppd)** (8), **[pppoe.conf](https://linux.die.net/man/5/pppoe.conf)** (5), **[pppoe-setup](https://linux.die.net/man/8/pppoe-setup)** (8), **[pppoe-stop](https://linux.die.net/man/8/pppoe-stop)** (8), **[pppoe-sniff](https://linux.die.net/man/8/pppoe-sniff)** (8), **[pppoe-relay](https://linux.die.net/man/8/pppoe-relay)** (8), **[pppoe-server](https://linux.die.net/man/8/pppoe-server)** (8)