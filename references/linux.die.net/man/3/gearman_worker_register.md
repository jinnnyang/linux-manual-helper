---
title: "gearman_worker_register(3): Worker Declarations - Linux man page"
source: "https://linux.die.net/man/3/gearman_worker_register"
---

# gearman_worker_register(3) - Linux man page

## Name

gearman_worker_register - Worker Declarations

## Synopsis

**#include <libgearman/gearman.h>**

**gearman_return_t gearman_worker_register(gearman_worker_st** **worker* **, const char** **function_name* **, uint32_t timeout);**

## Description

Register function with job servers with an optional timeout. The timeout specifies how many seconds the server will wait before marking a job as failed. If timeout is zero, there is no timeout. *

## Parameters

[in] worker Structure previously initialized with
: gearman_worker_create() or gearman_worker_clone().

[in] function_name Function name to register.
[in] timeout Optional timeout (in seconds) that specifies the maximum
: time a job should. This is enforced on the job server. A value of 0 means an infinite time.

## Return Value

Standard gearman return value.

## See Also

The Gearman homepage: [http://www.gearman.org/](http://www.gearman.org/)

## Bugs

Bugs should be reported at [https://bugs.launchpad.net/gearmand](https://bugs.launchpad.net/gearmand)

## Copying

Copyright © 2008 Brian Aker, Eric Day. All rights reserved.

Use and distribution licensed under the BSD license. See the COPYING file in the original source for full text.