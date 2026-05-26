---
title: "pppoe-start(8): bring up PPPoE link - Linux man page"
source: "https://linux.die.net/man/8/pppoe-start"
---

# pppoe-start(8) - Linux man page

## Name

pppoe-start - Shell script to bring up a PPPoE link

## Synopsis

**pppoe-start** [ *config_file* ]

**pppoe-start** *interface user* [ *config_file* ]

## Description

**pppoe-start** is a shell script which starts the Roaring Penguin user-space PPPoE client. If you omit *config_file* , the default file **/etc/sysconfig/network-scripts/ifcfg-ppp0** is used. If you supply *interface* and *user* , then they override the Ethernet interface and user-name settings in the configuration file.

## Author

**pppoe-start** was written by David F. Skoll <[dfs@roaringpenguin.com](mailto:dfs@roaringpenguin.com)>.

The **pppoe** home page is [http://www.roaringpenguin.com/pppoe/](http://www.roaringpenguin.com/pppoe/).

## See Also

**[pppoe](https://linux.die.net/man/8/pppoe)** (8), **[pppoe-stop](https://linux.die.net/man/8/pppoe-stop)** (8), **[pppoe-connect](https://linux.die.net/man/8/pppoe-connect)** (8), **[pppd](https://linux.die.net/man/8/pppd)** (8), **[pppoe.conf](https://linux.die.net/man/5/pppoe.conf)** (5), **[pppoe-setup](https://linux.die.net/man/8/pppoe-setup)** (8), **[pppoe-status](https://linux.die.net/man/8/pppoe-status)** (8), **[pppoe-sniff](https://linux.die.net/man/8/pppoe-sniff)** (8), **[pppoe-relay](https://linux.die.net/man/8/pppoe-relay)** (8), **[pppoe-server](https://linux.die.net/man/8/pppoe-server)** (8)