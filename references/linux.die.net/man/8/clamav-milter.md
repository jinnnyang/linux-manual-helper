---
title: clamav-milter(8) - Linux man page
source: "https://linux.die.net/man/8/clamav-milter"
---

# clamav-milter(8) - Linux man page

## Name

clamav-milter - milter compatible mail scanner

## Synopsis

clamav-milter [options]

## Description

Clamav-milter is a filter for *****sendmail** (1)*** mail server. It uses a mail scanning engine built into *****[clamd](https://linux.die.net/man/8/clamd)** (8)*** .

Clamav-milter can use load balancing and fault tolerant techniques to connect to more than one ***[clamd](https://linux.die.net/man/8/clamd)** (8)* server and seamlessly hot-swap to even the load between different machines and to keep scanning for viruses even when a server goes down.

## Options

**-h, --help**
: Output help information and exit.

**-V, --version**
: Print the version number and exit.

**-c FILE, --config-file=FILE**
: Read configuration from FILE.

## Files

/etc/clamav-milter.conf

## Author

aCaB <[acab@clamav.net](mailto:acab@clamav.net)>

## See Also

***sendmail** (8)* , ***[clamav-milter.conf](https://linux.die.net/man/5/clamav-milter.conf)** (5)* , ***[clamd](https://linux.die.net/man/8/clamd)** (8)* , ***[clamd.conf](https://linux.die.net/man/5/clamd.conf)** (5)*