---
title: synce-matchmaker(1) - Linux man page
source: "https://linux.die.net/man/1/synce-matchmaker"
---

# synce-matchmaker(1) - Linux man page

## Name

synce-matchmaker - Configure/view a device's partnership status

## Synopsis

**synce-matchmaker** [status|create|replace *INDEX* ]

## Description

**synce-matchmaker** is used to control a device's partnership status. It can show the current status, create a new partnership or update existing partnerships.

## Options

status
: Show the partnership status for the device. (Default)

create
: Create a partnership with the device.

replace *INDEX*
: Replace a partnership on the device ( *INDEX* is 1 or 2).

## Author

This manual page was written by Jonathan McDowell <[noodles@earth.li](mailto:noodles@earth.li)>

## See Also

***[synce](https://linux.die.net/man/1/synce)** (1)*