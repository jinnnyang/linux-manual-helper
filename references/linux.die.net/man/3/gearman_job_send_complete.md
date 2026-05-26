---
title: "gearman_job_send_complete(3): Job Declarations - Linux man page"
source: "https://linux.die.net/man/3/gearman_job_send_complete"
---

# gearman_job_send_complete(3) - Linux man page

## Name

gearman_job_send_complete - Job Declarations

## Synopsis

**#include <libgearman/gearman.h>**

**gearman_return_t gearman_job_send_complete(gearman_job_st** **job* **, const void** **result* **, size_t result_size);**

## Description

Send result and complete status for a job.

## See Also

The Gearman homepage: [http://www.gearman.org/](http://www.gearman.org/)

## Bugs

Bugs should be reported at [https://bugs.launchpad.net/gearmand](https://bugs.launchpad.net/gearmand)

## Copying

Copyright © 2008 Brian Aker, Eric Day. All rights reserved.

Use and distribution licensed under the BSD license. See the COPYING file in the original source for full text.