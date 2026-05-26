---
title: "gearman_task_recv_data(3): Task Declarations - Linux man page"
source: "https://linux.die.net/man/3/gearman_task_recv_data"
---

# gearman_task_recv_data(3) - Linux man page

## Name

gearman_task_recv_data - Task Declarations

## Synopsis

**#include <libgearman/gearman.h>**

**size_t gearman_task_recv_data(gearman_task_st** **task* **, void** **data* **, size_t** *data_size* **, gearman_return_t *ret_ptr);**

## Description

Read result data into a buffer for a task.

## See Also

The Gearman homepage: [http://www.gearman.org/](http://www.gearman.org/)

## Bugs

Bugs should be reported at [https://bugs.launchpad.net/gearmand](https://bugs.launchpad.net/gearmand)

## Copying

Copyright © 2008 Brian Aker, Eric Day. All rights reserved.

Use and distribution licensed under the BSD license. See the COPYING file in the original source for full text.