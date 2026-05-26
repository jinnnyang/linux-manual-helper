---
title: "adsl-stop(8): shut down PPPoE link - Linux man page"
source: "https://linux.die.net/man/8/adsl-stop"
---

# adsl-stop(8) - Linux man page

## Name

adsl-stop - Shell script to shut down a PPPoE link

## Synopsis

**adsl-stop** [ *config_file* ]

## Description

**adsl-stop** is a shell script which stops the Roaring Penguin user-space PPPoE client. If you omit *config_file* , the default file **/etc/sysconfig/network-scripts/ifcfg-ppp0** is used.

## Author

**adsl-stop** was written by David F. Skoll <[dfs@roaringpenguin.com](mailto:dfs@roaringpenguin.com)>.

The **pppoe** home page is [http://www.roaringpenguin.com/pppoe/](http://www.roaringpenguin.com/pppoe/).

## See Also

**[pppoe](https://linux.die.net/man/8/pppoe)** (8), **[adsl-start](https://linux.die.net/man/8/adsl-start)** (8), **[adsl-connect](https://linux.die.net/man/8/adsl-connect)** (8), **[pppd](https://linux.die.net/man/8/pppd)** (8), **[pppoe.conf](https://linux.die.net/man/5/pppoe.conf)** (5), **[adsl-setup](https://linux.die.net/man/8/adsl-setup)** (8), **[adsl-status](https://linux.die.net/man/8/adsl-status)** (8), **[pppoe-sniff](https://linux.die.net/man/8/pppoe-sniff)** (8), **[pppoe-relay](https://linux.die.net/man/8/pppoe-relay)** (8), **[pppoe-server](https://linux.die.net/man/8/pppoe-server)** (8)