---
title: geoiplookup6(1) - Linux man page
source: "https://linux.die.net/man/1/geoiplookup6"
---

# geoiplookup6(1) - Linux man page

## Name

geouplookup6 - look up country using IP Address or hostname

## Synopsis

geouplookup6 [-d directory] [-f filename] [-v] <ipaddress|hostname>

## Description

geouplookup6 uses the GeoIP library and database to find the Country that an IP address or hostname originates from. You must install a database suitable for geoiplookup6. IE: GeoIPv6.dat

For example:

*geouplookup6 2001:4860:0:1001::68*

*geoiplookup6 ipv6.google.com*

will find the Country that 2001:4860:0:1001::68 originates from, in the following format:

*US, United States*

## Options

-f

Specify a custom path to a single GeoIP datafile.

-d

Specify a custom directory containing GeoIP **datafile** (s). By default geouplookup6 looks in /usr/share/GeoIP

-v

Lists the date and build number for the GeoIP **datafile** (s).

## Author

Written by T.J. Mather

## Reporting Bugs

Report bugs to <[support@maxmind.com](mailto:support@maxmind.com)>

## Copyright

Copyright © 2008 MaxMind LLC

This is free software; see the source for copying conditions. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.

## See Also

**[geoipupdate](https://linux.die.net/man/1/geoipupdate)** (1), **[nslookup](https://linux.die.net/man/1/nslookup)** (1).