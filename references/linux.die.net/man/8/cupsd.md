---
title: "cupsd(8): cups scheduler - Linux man page"
source: "https://linux.die.net/man/8/cupsd"
---

# cupsd(8) - Linux man page

## Name

cupsd - cups scheduler

## Synopsis

**cupsd** [ -c *config-file* ] [ -f ] [ -F ] [ -h ] [ -l ] [ -t ]

## Description

*cupsd* is the scheduler for CUPS. It implements a printing system based upon the Internet Printing Protocol, version 2.1. If no options are specified on the command-line then the default configuration file */etc/cups/cupsd.conf* will be used.

## Options

-c config-file
: Uses the named configuration file.

-f
: Run *cupsd* in the foreground; the default is to run in the background as a "daemon".

-F
: Run *cupsd* in the foreground but detach the process from the controlling terminal and current directory. This is useful for running *cupsd* from ***[init](https://linux.die.net/man/8/init)** (8)* .

-h
: Shows the program usage.

-l
: This option is passed to *cupsd* when it is run from ***launchd** (8)* .

-t
: Test the configuration file for syntax errors.

## Compatibility

*cupsd* implements all of the required IPP/2.1 attributes and operations. It also implements several CUPS-specific administration operations.

## See Also

***[backend](https://linux.die.net/man/7/backend)** (7)* , ***[classes.conf](https://linux.die.net/man/5/classes.conf)** (5)* , ***[cups-deviced](https://linux.die.net/man/8/cups-deviced)** (8)* , ***[cups-driverd](https://linux.die.net/man/8/cups-driverd)** (8)* , ***[cups-lpd](https://linux.die.net/man/8/cups-lpd)** (8)* , ***[cups-polld](https://linux.die.net/man/8/cups-polld)** (8)* , ***[cupsd.conf](https://linux.die.net/man/5/cupsd.conf)** (5)* , ***[filter](https://linux.die.net/man/7/filter)** (7)* , ***launchd** (8)* , ***[mime.convs](https://linux.die.net/man/5/mime.convs)** (5)* , ***[mime.types](https://linux.die.net/man/5/mime.types)** (5)* , ***[printers.conf](https://linux.die.net/man/5/printers.conf)** (5)* ,  
http://localhost:631/help

## Copyright

Copyright 2007-2009 by Apple Inc.

## Referenced By

**[backend](https://linux.die.net/man/1/backend)** (1), **[cupsctl](https://linux.die.net/man/8/cupsctl)** (8), **[cupsd_selinux](https://linux.die.net/man/8/cupsd_selinux)** (8), **[drv](https://linux.die.net/man/7/drv)** (7), **[filter](https://linux.die.net/man/1/filter)** (1), **[gs-pcl3](https://linux.die.net/man/1/gs-pcl3)** (1), **[jetpipe](https://linux.die.net/man/8/jetpipe)** (8), **[mailto.conf](https://linux.die.net/man/5/mailto.conf)** (5), **[notifier](https://linux.die.net/man/7/notifier)** (7), **[subscriptions.conf](https://linux.die.net/man/5/subscriptions.conf)** (5)