---
title: mkrfc2734(1) - Linux man page
source: "https://linux.die.net/man/1/mkrfc2734"
---

# mkrfc2734(1) - Linux man page

## Name

mkrfc2734 - Make Linux 2.4 IP over IEEE 1394 capable.

## Synopsis

**mkrfc2734**

## Description

**mkrfc2734** adds entries to the Linux IEEE 1394 Configuration ROM to describe itself to other nodes on the bus as being capable of performing IP over IEEE 1394 (RFC 2734) duties. This utility is not necessary for Linux 2.6 as there is a kernel configuration option to enable this. This command takes no arguments and requires raw1394 kernel module, libraw1394 library, and /dev/raw1394 device file. Also, it makes absolutely no sense to run this unless you have also loaded the eth1394 kernel module--the bits that do the real work!

## Authors

**mkrfc2734** and this man page was written by Dan Dennedy <[dan@dennedy.org](mailto:dan@dennedy.org)>.