---
title: "glance-manage(1): Glance Management Utility - Linux man page"
source: "https://linux.die.net/man/1/glance-manage"
---

# glance-manage(1) - Linux man page

## Name

glance-manage - Glance Management Utility

## Glance Management Utility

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

: glance-manage [options]

**DESCRIPTION**

glance-manage is a utility for managing and configuring a Glance installation. One important use of glance-manage is to setup the database. To do this run:

```
glance-manage db_sync
```

**OPTIONS**

: **General options**
: **-v, --verbose**
: Print more verbose output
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