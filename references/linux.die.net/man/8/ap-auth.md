---
title: "ap-auth(8): AP authorized MAC change utility - Linux man page"
source: "https://linux.die.net/man/8/ap-auth"
---

# ap-auth(8) - Linux man page

## Name

ap-auth - AP authorized MAC change utility

## Synopsis

**ap-auth -i** *ip* **-c** *community* **-u** *filename* **-d** *filename*

## Description

**ap-auth** A command line utility to change the list of authorised MAC addresses. It has only support for ATMEL410.

-d filename - download list of authorised MAC addresses from AP to a file -u filename - upload list of authorised MAC addresses from a file to AP

## Options

**-i ip**
: AP ip address

**-c community**
: SNMP community string

**-d filename**
: download list of authorised MAC addresses from AP to a file

**-u filename**
: 
  upload list of authorised MAC addresses from a file to AP

## Author

Roman Festchook <[roma@polesye.net](mailto:roma@polesye.net)> Teemu Kiviniemi teemuki at fotokone.fi

[http://ap-utils.polesye.net](http://ap-utils.polesye.net/)

## See Also

***[ap-config](https://linux.die.net/man/8/ap-config)** (8)* , ***[ap-trapd](https://linux.die.net/man/8/ap-trapd)** (8)* , ***[ap-gl](https://linux.die.net/man/8/ap-gl)** (8)* , ***[ap-mrtg](https://linux.die.net/man/8/ap-mrtg)** (8)*

## Referenced By

**[ap-tftp](https://linux.die.net/man/8/ap-tftp)** (8)