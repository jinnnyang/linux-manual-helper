---
title: gearman_worker_add_server(3) - Linux man page
source: "https://linux.die.net/man/3/gearman_worker_add_server"
---

# gearman_worker_add_server(3) - Linux man page

## Name

gearman_worker_add_server - Worker Declarations

## Synopsis

**#include <libgearman/gearman.h>**

**gearman_return_t gearman_worker_add_server(gearman_worker_st** **worker* **, const char** **host* **, in_port_t port);**

## Description

Add a job server to a worker. This goes into a list of servers that can be used to run tasks. No socket I/O happens here, it is just added to a list. *

## Parameters

[in] worker Structure previously initialized with
: gearman_worker_create() or gearman_worker_clone().

[in] host Hostname or IP address (IPv4 or IPv6) of the server to add.
[in] port Port of the server to add.

## Return Value

Standard gearman return value.

## See Also

The Gearman homepage: [http://www.gearman.org/](http://www.gearman.org/)

## Bugs

Bugs should be reported at [https://bugs.launchpad.net/gearmand](https://bugs.launchpad.net/gearmand)

## Copying

Copyright © 2008 Brian Aker, Eric Day. All rights reserved.

Use and distribution licensed under the BSD license. See the COPYING file in the original source for full text.