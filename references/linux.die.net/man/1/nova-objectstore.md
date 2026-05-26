---
title: "nova-objectstore(1): Cloud controller fabric - Linux man page"
source: "https://linux.die.net/man/1/nova-objectstore"
---

# nova-objectstore(1) - Linux man page

## Name

nova-objectstore - Cloud controller fabric

## Nova Objectstore Server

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

: nova-objectstore [options]

**DESCRIPTION**

Implementation of an S3-like storage server based on local files.

Useful to test features that will eventually run on S3, or if you want to run something locally that was once running on S3.

We don't support all the features of S3, but it does work with the standard S3 client for the most basic semantics.

Used for testing when do not have OpenStack Swift installed.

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