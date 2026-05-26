---
title: "ldns-zcat(1): reunite split up zone files - Linux man page"
source: "https://linux.die.net/man/1/ldns-zcat"
---

# ldns-zcat(1) - Linux man page

## Name

ldns-zcat - reunite (z)split up a zone files

## Synopsis

**ldns-zcat** *zonefiles*

## Description

**ldns-zcat** will read in a bunch of (z)split up zonefiles and creates a new larger zone file. The SOA record in the first part is used as the SOA record in the generated zone.

The resulted zone file is printed to standard output.

## Options

**-o ORIGIN**
: use ORIGIN when reading in the zone

## Author

Written by the ldns team as an example for ldns usage.

## Reporting Bugs

Report bugs to <[ldns-team@nlnetlabs.nl](mailto:ldns-team@nlnetlabs.nl)>.

## Copyright

Copyright © 2005, 2006 NLnet Labs. This is free software. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.