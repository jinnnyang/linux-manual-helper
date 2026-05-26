---
title: gearman_client_run_tasks(3) - Linux man page
source: "https://linux.die.net/man/3/gearman_client_run_tasks"
---

# gearman_client_run_tasks(3) - Linux man page

## Name

gearman_client_run_tasks - Concurrent Task Interface

## Synopsis

**#include <libgearman/gearman.h>**

**gearman_return_t gearman_client_run_tasks(gearman_client_st *client);**

## Description

Run tasks that have been added in parallel. *

## Parameters

[in] client Structure previously initialized with
: gearman_client_create() or gearman_client_clone().

## Return Value

Standard gearman return value.

## See Also

The Gearman homepage: [http://www.gearman.org/](http://www.gearman.org/)

## Bugs

Bugs should be reported at [https://bugs.launchpad.net/gearmand](https://bugs.launchpad.net/gearmand)

## Copying

Copyright © 2008 Brian Aker, Eric Day. All rights reserved.

Use and distribution licensed under the BSD license. See the COPYING file in the original source for full text.