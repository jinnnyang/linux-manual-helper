---
title: gearman_worker_add_function(3) - Linux man page
source: "https://linux.die.net/man/3/gearman_worker_add_function"
---

# gearman_worker_add_function(3) - Linux man page

## Name

gearman_worker_add_function - Worker Declarations

## Synopsis

**#include <libgearman/gearman.h>**

**gearman_return_t gearman_worker_add_function(gearman_worker_st** **worker* **, const char** **function_name* **, uint32_t** *timeout* **, gearman_worker_fn** **function* **, void *context);**

## Description

Register and add callback function for worker. To remove functions that have been added, call gearman_worker_unregister() or gearman_worker_unregister_all(). *

## Parameters

[in] worker Structure previously initialized with
: gearman_worker_create() or gearman_worker_clone().

[in] function_name Function name to register.
[in] timeout Optional timeout (in seconds) that specifies the maximum
: time a job should. This is enforced on the job server. A value of 0 means an infinite time.

[in] function Function to run when there is a job ready.
[in] context Argument to pass into the callback function.

## Return Value

Standard gearman return value.

## See Also

The Gearman homepage: [http://www.gearman.org/](http://www.gearman.org/)

## Bugs

Bugs should be reported at [https://bugs.launchpad.net/gearmand](https://bugs.launchpad.net/gearmand)

## Copying

Copyright © 2008 Brian Aker, Eric Day. All rights reserved.

Use and distribution licensed under the BSD license. See the COPYING file in the original source for full text.