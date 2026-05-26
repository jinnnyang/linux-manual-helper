---
title: ldns-rrsig(1) - Linux man page
source: "https://linux.die.net/man/1/ldns-rrsig"
---

# ldns-rrsig(1) - Linux man page

## Name

ldns-rrsig - print out the inception and expiration dates in human readable form

## Synopsis

**ldns-rrsig** *domain* [ *type* ]

## Description

**ldns-rrsig** is used to print the expiration and inception date of a RRSIG. The first argument is a domain name. **ldns-rrsig** will query the authoritative servers for that domain to get a list of RRSIGs. It will then print out the inception and experiration dates for the RRSIG covering the SOA record.

If the second argument **type** is given the RRSIG covering that type will be shown.

## Author

Written by the ldns team as an example for ldns usage.

## Reporting Bugs

Report bugs to <[ldns-team@nlnetlabs.nl](mailto:ldns-team@nlnetlabs.nl)>.

## Copyright

Copyright © 2005 NLnet Labs. This is free software. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.