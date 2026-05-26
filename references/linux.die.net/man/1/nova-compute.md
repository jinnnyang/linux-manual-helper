---
title: "nova-compute(1): Cloud controller fabric - Linux man page"
source: "https://linux.die.net/man/1/nova-compute"
---

# nova-compute(1) - Linux man page

## Name

nova-compute - Cloud controller fabric

## Nova Compute Server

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

: nova-compute [options]

**DESCRIPTION**

Handles all processes relating to instances (guest vms). nova-compute is responsible for building a disk image, launching it via the underlying virtualization driver, responding to calls to check its state, attaching persistent storage, and terminating it.

**OPTIONS**

: **General options**

**FILES**

• /etc/nova/nova.conf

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