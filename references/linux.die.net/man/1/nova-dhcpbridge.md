---
title: "nova-dhcpbridge(1): Cloud controller fabric - Linux man page"
source: "https://linux.die.net/man/1/nova-dhcpbridge"
---

# nova-dhcpbridge(1) - Linux man page

## Name

nova-dhcpbridge - Cloud controller fabric

## Handles Lease Database Updates From Dhcp Servers

**Author**

*[openstack@lists.launchpad.net](mailto:openstack@lists.launchpad.net)*

**Date**

2012-09-27
**Copyright**
: OpenStack LLC

**Version**
: 2012.1

**Manual section**
: 1

**Manual group**
: cloud computing

**SYNOPSIS**

: nova-dhcpbridge [options]

**DESCRIPTION**

Handles lease database updates from DHCP servers. Used whenever nova is managing DHCP (vlan and flatDHCP). nova-dhcpbridge should not be run as a daemon.

**OPTIONS**

: **General options**

**FILES**

• /etc/nova/nova.conf

• /etc/nova/api-paste.ini

• /etc/nova/policy.json

• /etc/nova/rootwrap.conf

• /etc/nova/rootwrap.d/

**SEE ALSO**

• *OpenStack Nova*

• *OpenStack Nova*

**BUGS**

• Nova is sourced in Launchpad so you can view current bugs at *OpenStack Nova*

## Author

OpenStack

## Copyright

2010-present, OpenStack, LLC