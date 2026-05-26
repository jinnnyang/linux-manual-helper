---
title: "pppoe-stop(8): shut down PPPoE link - Linux man page"
source: "https://linux.die.net/man/8/pppoe-stop"
---

# pppoe-stop(8) - Linux man page

## Name

pppoe-stop - Shell script to shut down a PPPoE link

## Synopsis

**pppoe-stop** [ *config_file* ]

## Description

**pppoe-stop** is a shell script which stops the Roaring Penguin user-space PPPoE client. If you omit *config_file* , the default file **/etc/sysconfig/network-scripts/ifcfg-ppp0** is used.

## Author

**pppoe-stop** was written by David F. Skoll <[dfs@roaringpenguin.com](mailto:dfs@roaringpenguin.com)>.

The **pppoe** home page is [http://www.roaringpenguin.com/pppoe/](http://www.roaringpenguin.com/pppoe/).

## See Also

**[pppoe](https://linux.die.net/man/8/pppoe)** (8), **[pppoe-start](https://linux.die.net/man/8/pppoe-start)** (8), **[pppoe-connect](https://linux.die.net/man/8/pppoe-connect)** (8), **[pppd](https://linux.die.net/man/8/pppd)** (8), **[pppoe.conf](https://linux.die.net/man/5/pppoe.conf)** (5), **[pppoe-setup](https://linux.die.net/man/8/pppoe-setup)** (8), **[pppoe-status](https://linux.die.net/man/8/pppoe-status)** (8), **[pppoe-sniff](https://linux.die.net/man/8/pppoe-sniff)** (8), **[pppoe-relay](https://linux.die.net/man/8/pppoe-relay)** (8), **[pppoe-server](https://linux.die.net/man/8/pppoe-server)** (8)