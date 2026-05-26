---
title: udevsettle(8) - Linux man page
source: "https://linux.die.net/man/8/udevsettle"
---

# udevsettle(8) - Linux man page

## Name

udevsettle - wait until queued kernel/udev events are handled

## Synopsis

**udevsettle** [ **--timeout=** *seconds* ]

## Description

Waits watching the udev event queue and exits if all current events are handled.

## Options

**--timeout=** *seconds*

: maximum seconds to wait for the queue to become empty.

## Environment

**UDEV_LOG**

: Overrides the syslog priority specified in the config file.

## Author

Written by Kay Sievers <[kay.sievers@vrfy.org](mailto:kay.sievers@vrfy.org)>.

## See Also

**[udev](https://linux.die.net/man/7/udev)** (7)