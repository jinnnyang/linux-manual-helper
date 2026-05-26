---
title: ldns-resolver(1) - Linux man page
source: "https://linux.die.net/man/1/ldns-resolver"
---

# ldns-resolver(1) - Linux man page

## Name

ldns-resolver - tries to create a resolver from a resolv.conf file.

## Synopsis

**ldns-resolver**

*file*

## Description

**ldns-resolver** tries to create a resolver from a resolv.conf file. This is only useful to test the library for robusteness with input data.

## Options

**ldns-resolver** takes a filename of the resolv.conf file as input. For example *ldns-resolver /etc/resolv.conf* will show if the file can be parsed successfully.

## Author

Written by the ldns team as an example for ldns usage.

## Reporting Bugs

Report bugs to <[ldns-team@nlnetlabs.nl](mailto:ldns-team@nlnetlabs.nl)>.

## Copyright

Copyright © 2005 NLnet Labs. This is free software. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.