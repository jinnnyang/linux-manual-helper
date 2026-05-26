---
title: gearman_worker_remove_servers(3) - Linux man page
source: "https://linux.die.net/man/3/gearman_worker_remove_servers"
---

# gearman_worker_remove_servers(3) - Linux man page

## Name

gearman_worker_remove_servers - Worker Declarations

## Synopsis

**#include <libgearman/gearman.h>**

**void gearman_worker_remove_servers(gearman_worker_st *worker);**

## Description

Remove all servers currently associated with the worker. *

## Parameters

[in] worker Structure previously initialized with
: gearman_worker_create() or gearman_worker_clone().

## See Also

The Gearman homepage: [http://www.gearman.org/](http://www.gearman.org/)

## Bugs

Bugs should be reported at [https://bugs.launchpad.net/gearmand](https://bugs.launchpad.net/gearmand)

## Copying

Copyright © 2008 Brian Aker, Eric Day. All rights reserved.

Use and distribution licensed under the BSD license. See the COPYING file in the original source for full text.