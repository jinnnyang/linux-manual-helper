---
title: udevtrigger(8) - Linux man page
source: "https://linux.die.net/man/8/udevtrigger"
---

# udevtrigger(8) - Linux man page

## Name

udevtrigger - request kernel devices events for coldplug

## Synopsis

**udevtrigger** [ **--verbose** ] [ **--dry-run** ]

## Description

Trigger kernel device uevents to replay missing events at system coldplug.

## Options

**--verbose**

: print out the devices found in sysfs.

**--dry-run**
: don't actually trigger the event.

## Environment

**UDEV_LOG**

: Overrides the syslog priority specified in the config file.

## Author

Written by Kay Sievers <[kay.sievers@vrfy.org](mailto:kay.sievers@vrfy.org)> and Hannes Reinecke <[hare@suse.de](mailto:hare@suse.de)>.

## See Also

**[udev](https://linux.die.net/man/7/udev)** (7)