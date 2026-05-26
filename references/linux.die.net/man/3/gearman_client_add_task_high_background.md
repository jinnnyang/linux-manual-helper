---
title: gearman_client_add_task_high_background(3) - Linux man page
source: "https://linux.die.net/man/3/gearman_client_add_task_high_background"
---

# gearman_client_add_task_high_background(3) - Linux man page

## Name

gearman_client_add_task_high_background - Concurrent Task Interface

## Synopsis

**#include <libgearman/gearman.h>**

**gearman_task_st * gearman_client_add_task_high_background(gearman_client_st** **client* **, gearman_task_st** **task* **, void** **context* **, const char** **function_name* **, const char** **unique* **, const void** **workload* **, size_t** *workload_size* **, gearman_return_t *ret_ptr);**

## Description

Add a high priority background task to be run in parallel. See gearman_client_add_task() for details.

## See Also

The Gearman homepage: [http://www.gearman.org/](http://www.gearman.org/)

## Bugs

Bugs should be reported at [https://bugs.launchpad.net/gearmand](https://bugs.launchpad.net/gearmand)

## Copying

Copyright © 2008 Brian Aker, Eric Day. All rights reserved.

Use and distribution licensed under the BSD license. See the COPYING file in the original source for full text.