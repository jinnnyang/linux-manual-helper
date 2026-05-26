---
title: "uuidgen(1): utility to create new UUID value - Linux man page"
source: "https://linux.die.net/man/1/uuidgen"
---

# uuidgen(1) - Linux man page

## Name

uuidgen - command-line utility to create a new UUID value

## Synopsis

**uuidgen** [ **-r** | **-t** ]

## Description

The **uuidgen** program creates (and prints) a new universally unique identifier (UUID) using the ***[libuuid](https://linux.die.net/man/3/libuuid)** (3)* library. The new UUID can reasonably be considered unique among all UUIDs created on the local system, and among UUIDs created on other systems in the past and in the future.

There are two types of UUID's which **uuidgen** can generate: time-based UUID's and random-based UUID's. By default **uuidgen** will generate a random-based UUID if a high-quality random number generator is present. Otherwise, it will chose a time-based UUID. It is possible to force the generation of one of these two UUID types by using the **-r** or **-t** options.

## Options

**-r**
: Generate a random-based UUID. This method creates a UUID consisting mostly of random bits. It requires that the operating system have a high quality random number generator, such as */dev/random* .

**-t**
: Generate a time-based UUID. This method creates a UUID based on the system clock plus the system's ethernet hardware address, if present.

## Conforming to

OSF DCE 1.1

## Author

**uuidgen** was written by Andreas Dilger for libuuid.

## Availability

The uuidgen command is part of the util-linux-ng package and is available from [ftp://ftp.kernel.org/pub/linux/utils/util-linux-ng/](ftp://ftp.kernel.org/pub/linux/utils/util-linux-ng/).

## See Also

***[libuuid](https://linux.die.net/man/3/libuuid)** (3)*

## Referenced By

**[mkqdisk](https://linux.die.net/man/8/mkqdisk)** (8), **[uuid_generate](https://linux.die.net/man/3/uuid_generate)** (3), **[uuidd](https://linux.die.net/man/8/uuidd)** (8)