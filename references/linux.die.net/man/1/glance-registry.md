---
title: "glance-registry(1): Glance Registry Server - Linux man page"
source: "https://linux.die.net/man/1/glance-registry"
---

# glance-registry(1) - Linux man page

## Name

glance-registry - Glance Registry Server

## Server For The Glance Registry Service

**Author**

*[glance@lists.launchpad.net](mailto:glance@lists.launchpad.net)*

**Date**

2010-11-16
**Copyright**
: OpenStack LLC

**Version**
: 0.1.2

**Manual section**
: 1

**Manual group**
: cloud computing

**SYNOPSIS**

: glance-registry [options]

**DESCRIPTION**

glance-registry is a server daemon that serves image metadata through a REST-like API.

**OPTIONS**

: **General options**
: **-v, --verbose**
: Print more verbose output
: **--registry_host=HOST**
: Address of host running glance-registry. Defaults to *0.0.0.0* .
: **--registry_port=PORT**
: Port that glance-registry listens on. Defaults to *9191* .
: **--sql_connection=CONN_STRING**
: A proper SQLAlchemy connection string as described *here*

**FILES**

None

**SEE ALSO**

• *OpenStack Glance*

**BUGS**

• Glance is sourced in Launchpad so you can view current bugs at *OpenStack Glance*

## Author

OpenStack

## Copyright

2010-present, OpenStack, LLC.