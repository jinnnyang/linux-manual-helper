---
title: ldns-nsec3-hash(1) - Linux man page
source: "https://linux.die.net/man/1/ldns-nsec3-hash"
---

# ldns-nsec3-hash(1) - Linux man page

## Name

ldns-nsec3-hash - print out the NSEC3 hash for a domain name

## Synopsis

**ldns-nsec3-hash** *<domain_name>*

## Description

**ldns-nsec3-hash** is used to print out the NSEC3 hash for the given domain name.

## Options

**-a** *number*
: Use the given algorithm number for the hash calculation. Defaults to 1 (SHA-1).

**-s** *salt*
: Use the given salt for the hash calculation. Salt value should be in hexadecimal format.

**-t** *count*
: Use count iterations for the hash calculation.

## Author

Written by the ldns team as an example for ldns usage.

## Reporting Bugs

Report bugs to <[ldns-team@nlnetlabs.nl](mailto:ldns-team@nlnetlabs.nl)>.

## Copyright

Copyright © 2008 NLnet Labs. This is free software. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.