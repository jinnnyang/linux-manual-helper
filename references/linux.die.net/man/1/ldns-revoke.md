---
title: "ldns-revoke(1): sets revoke bit of DNSKEY - Linux man page"
source: "https://linux.die.net/man/1/ldns-revoke"
---

# ldns-revoke(1) - Linux man page

## Name

ldns-revoke - sets the revoke bit of a DNSKEY

## Synopsis

**ldns-revoke** *file*

## Description

**ldns-revoke** is used to revoke a public DNSKEY RR. When run it will read *file* with a DNSKEY RR in it, sets the revoke bit and write back the output to *file* .

## Options

**-n**
: Write the result to stdout instead of a file

## Author

Written by the ldns team as an example for ldns usage.

## Reporting Bugs

Report bugs to <[ldns-team@nlnetlabs.nl](mailto:ldns-team@nlnetlabs.nl)>.

## Copyright

Copyright © 2008 NLnet Labs. This is free software. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.