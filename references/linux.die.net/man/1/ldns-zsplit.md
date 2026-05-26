---
title: "ldns-zsplit(1): split up zone file - Linux man page"
source: "https://linux.die.net/man/1/ldns-zsplit"
---

# ldns-zsplit(1) - Linux man page

## Name

ldns-zsplit - split up a zone file

## Synopsis

**ldns-zsplit** [ *OPTIONS* ] *zonefile*

## Description

## Options

**-n NUMBER**
: Split after NUMBER RRs, **ldns-zsplit** will not split in the middle of an RRs.

Each part is saved with a numerical suffix, starting with .000. The largest suffix is thus .999.

**-o ORIGIN**
: use ORIGIN as origin when reading the zonefile.

**-z**
: Sort the zone before splitting.

## Author

Written by the ldns team as an example for ldns usage.

## Reporting Bugs

Report bugs to <[ldns-team@nlnetlabs.nl](mailto:ldns-team@nlnetlabs.nl)>.

## Copyright

Copyright © 2005, 2006 NLnet Labs. This is free software. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.