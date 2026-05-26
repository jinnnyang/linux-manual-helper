---
title: "ldns-update(1): send dynamic update packet - Linux man page"
source: "https://linux.die.net/man/1/ldns-update"
---

# ldns-update(1) - Linux man page

## Name

ldns-update - send a dynamic update packet

## Synopsis

**ldns-update** [ *zone* ] *ip* [ *tsig_name tsig_als tsig_hmac* ]

## Description

**ldns-update** is used to send a dynamic update packet.

## Options

**zone**

Use this zone instead of trying to read it from the zonefile's SOA record.

**ip**

Send the update to this IP address
**tsig_name tsig_alg tsig_hmac**
: Use TSIG (rfc2845) to authenticate.

## Example

ldns-update my.example.org 1.2.3.4

## Author

Written by Jakob Schlyter and Håkan Olsson, as an addition to the ldns library from NLnet Labs.

## Reporting Bugs

Report bugs to <[ldns-team@nlnetlabs.nl](mailto:ldns-team@nlnetlabs.nl)>.

## Copyright

Copyright © 2005 NLnet Labs. This is free software. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.