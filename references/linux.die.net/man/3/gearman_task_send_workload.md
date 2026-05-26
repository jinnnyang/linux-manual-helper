---
title: gearman_task_send_workload(3) - Linux man page
source: "https://linux.die.net/man/3/gearman_task_send_workload"
---

# gearman_task_send_workload(3) - Linux man page

## Name

gearman_task_send_workload - Task Declarations

## Synopsis

**#include <libgearman/gearman.h>**

**size_t gearman_task_send_workload(gearman_task_st** **task* **, const void** **workload* **, size_t** *workload_size* **, gearman_return_t *ret_ptr);**

## Description

Send packet workload for a task.

## See Also

The Gearman homepage: [http://www.gearman.org/](http://www.gearman.org/)

## Bugs

Bugs should be reported at [https://bugs.launchpad.net/gearmand](https://bugs.launchpad.net/gearmand)

## Copying

Copyright © 2008 Brian Aker, Eric Day. All rights reserved.

Use and distribution licensed under the BSD license. See the COPYING file in the original source for full text.