---
title: "gearman_job_take_workload(3): Job Declarations - Linux man page"
source: "https://linux.die.net/man/3/gearman_job_take_workload"
---

# gearman_job_take_workload(3) - Linux man page

## Name

gearman_job_take_workload - Job Declarations

## Synopsis

**#include <libgearman/gearman.h>**

**void *gearman_job_take_workload(gearman_job_st** **job* **, size_t *data_size);**

## Description

Take allocated workload from job. After this, the caller is responsible for free()ing the memory.

## See Also

The Gearman homepage: [http://www.gearman.org/](http://www.gearman.org/)

## Bugs

Bugs should be reported at [https://bugs.launchpad.net/gearmand](https://bugs.launchpad.net/gearmand)

## Copying

Copyright © 2008 Brian Aker, Eric Day. All rights reserved.

Use and distribution licensed under the BSD license. See the COPYING file in the original source for full text.