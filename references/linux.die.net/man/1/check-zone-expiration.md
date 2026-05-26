---
title: check-zone-expiration(1) - Linux man page
source: "https://linux.die.net/man/1/check-zone-expiration"
---

# check-zone-expiration(1) - Linux man page

## Name

check-zone-expiration

## Synopsis

# check-zone-expiration dnssec-tools.org paypal.com dnssec-tools.org will expire in 26 days, 2 hours, 16 minutes, 36 seconds paypal.com will expire in 12 days, 17 hours, 7 minutes, 1 second

# check-zone-expiration -m 1123200 dnssec-tools.org paypal.com paypal.com will expire in 12 days, 17 hours, 6 minutes, 22 seconds

## Description

The check-zone-exiration script reports how long until a zone will expire by querying for the zone's (top level) RRSIG and calculating how much time is left before the signatures will no longer be valid. It will then report how much time is left in human readable form.

If the -m switch is provided with a time argument (in seconds), it will only print output for zones that have less than that time left.

## Options

-m STRING

--minimum-reporting=STRING
: Minimum reporting time, or else be silent for the zone

## Copyright

Copyright 2012-2012 SPARTA , Inc. All rights reserved. See the COPYING file included with the DNSSEC-Tools package for details.

## Author

Wes Hardaker, [hardaker@tislabs.com](mailto:hardaker@tislabs.com)

## See Also

****[donuts](https://linux.die.net/man/1/donuts)** (1)**