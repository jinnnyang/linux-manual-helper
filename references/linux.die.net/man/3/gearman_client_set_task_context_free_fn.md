---
title: gearman_client_set_task_context_free_fn(3) - Linux man page
source: "https://linux.die.net/man/3/gearman_client_set_task_context_free_fn"
---

# gearman_client_set_task_context_free_fn(3) - Linux man page

## Name

gearman_client_set_task_context_free_fn - Concurrent Task Interface

## Synopsis

**#include <libgearman/gearman.h>**

**void gearman_client_set_task_context_free_fn(gearman_client_st** **client* **, gearman_task_context_free_fn *function);**

## Description

Set function to call when tasks are being cleaned up so applications can clean up the task context. *

## Parameters

[in] client Structure previously initialized with
: gearman_client_create() or gearman_client_clone().

[in] function Function to call to clean up task context.

## See Also

The Gearman homepage: [http://www.gearman.org/](http://www.gearman.org/)

## Bugs

Bugs should be reported at [https://bugs.launchpad.net/gearmand](https://bugs.launchpad.net/gearmand)

## Copying

Copyright © 2008 Brian Aker, Eric Day. All rights reserved.

Use and distribution licensed under the BSD license. See the COPYING file in the original source for full text.