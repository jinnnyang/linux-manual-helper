---
title: vol_id(8) - Linux man page
source: "https://linux.die.net/man/8/vol_id"
---

# vol_id(8) - Linux man page

## Name

vol_id - probe filesystem type and read label and uuid

## Synopsis

**vol_id** [ **--export** ] [ **-t** ] [ **-l** ] [ **-u** ] [ *device* ]

## Description

**vol_id** is usually called from a udev rule, to provide udev with the filesystem type, the label and the uuid of a volume. **vol_id** supports all common filesystem formats and detects various raid setups to prevent the recognition of raid members as a volume with a filesystem.

## Options

**--export**

: print all values in key/value format to import them into the environment.

**-t**

print the filesystem type

**-l**

print the label of a volume

**-u**

print the uuid of a volume

## Environment

**UDEV_LOG**

: Set the syslog priority.

## Exit Status

**vol_id** will only return successful if the value asked for is not empty. All trailing whitespace will be removed, spaces replaced by underscore and slashes ignored.

## Author

Written by Kay Sievers <[kay.sievers@vrfy.org](mailto:kay.sievers@vrfy.org)>

## See Also

**[udev](https://linux.die.net/man/7/udev)** (7)