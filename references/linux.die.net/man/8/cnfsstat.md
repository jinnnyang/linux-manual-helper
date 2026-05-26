---
title: "cnfsstat(8): usage of cycbuffs - Linux man page"
source: "https://linux.die.net/man/8/cnfsstat"
---

# cnfsstat(8) - Linux man page

## Name

cnfsstat - show usage of cycbuffs

## Synopsis

**cnfsstat** [ **-a** ] [ **-c CLASS** ] [ **-h** ] [ **-l** [ seconds ] ] [ **-m BUFFER** ] [ **-P** ] [ **-p** ] [ **-s** ]

## Description

*Cnfsstat* reads *<pathetc* in inn.conf>/cycbuff.conf and *<pathetc* in inn.conf>/storage.conf to determine which cycbuffs are available, read the specified cycbuffs, and shows their usage status.

*Cnfsstat* can be invoked from ***[rc.news](https://linux.die.net/man/8/rc.news)** (8)* , if *<docnfsstat* in inn.conf> is ''true'', and the result is written to ***[syslog](https://linux.die.net/man/3/syslog)** (3)* .

## Options

**-a**
: *Cnfsstat* prints also the age of the oldest article in the cycbuff.

**-c CLASS**
: *Cnfsstat* prints information only for the specified class.

**-h**
: *Cnfsstat* prints usage information.

**-l [ seconds ]**
: *Cnfsstat* prints a status snapshot every *seconds* , and only exits if there is an error. The default interval is 600 seconds.

**-m BUFFER**
: *Cnfsstat* prints information about the specified buffer in a format suitable for mrtg.

**-P**
: *Cnfsstat* writes PID into *<pathrun in inn.conf>/cnfsstat.pid* .

**-p**
: *Cnfsstat* prints an mrtg config file.

**-s**
: *Cnfsstat* writes output to ***[syslog](https://linux.die.net/man/3/syslog)** (3)* instead of standard output.

## History

Written by Katsuhiro Kondou <[kondou@nec.co.jp](mailto:kondou@nec.co.jp)> for InterNetNews. This is revision 5909, dated 2002-12-03.

## See Also

***[cycbuff.conf](https://linux.die.net/man/5/cycbuff.conf)** (5)* , ***[inn.conf](https://linux.die.net/man/5/inn.conf)** (5)* , ***[rc.news](https://linux.die.net/man/8/rc.news)** (8)* , ***[storage.conf](https://linux.die.net/man/5/storage.conf)** (5)* .