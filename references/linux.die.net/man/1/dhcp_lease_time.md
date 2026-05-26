---
title: dhcp_lease_time(1) - Linux man page
source: "https://linux.die.net/man/1/dhcp_lease_time"
---

# dhcp_lease_time(1) - Linux man page

## Name

dhcp_lease_time - Query remaining time of a lease on a the local dnsmasq DHCP server.

## Synopsis

**dhcp_lease_time <address>**

## Description

Send a DHCPINFORM message to a dnsmasq server running on the local host and print (to stdout) the time remaining in any lease for the given address. The time is given as string printed to stdout.

If an error occurs or no lease exists for the given address, nothing is sent to stdout a message is sent to stderr and a non-zero error code is returned.

Requires dnsmasq 2.40 or later and may not work with other DHCP servers.

The address argument is a dotted-quad IP addresses and mandatory.

## See Also

***[dnsmasq](https://linux.die.net/man/8/dnsmasq)** (8)*

## Author

This manual page was written by Simon Kelley <[simon@thekelleys.org.uk](mailto:simon@thekelleys.org.uk)>.