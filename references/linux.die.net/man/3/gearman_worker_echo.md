---
title: "gearman_worker_echo(3): Worker Declarations - Linux man page"
source: "https://linux.die.net/man/3/gearman_worker_echo"
---

# gearman_worker_echo(3) - Linux man page

## Name

gearman_worker_echo - Worker Declarations

## Synopsis

**#include <libgearman/gearman.h>**

**gearman_return_t gearman_worker_echo(gearman_worker_st** **worker* **, const void** **workload* **, size_t workload_size);**

## Description

Send data to all job servers to see if they echo it back. This is a test function to see if job servers are responding properly. *

## Parameters

[in] worker Structure previously initialized with
: gearman_worker_create() or gearman_worker_clone().

[in] workload The workload to ask the server to echo back.
[in] workload_size Size of the workload.

## Return Value

Standard gearman return value.

## See Also

The Gearman homepage: [http://www.gearman.org/](http://www.gearman.org/)

## Bugs

Bugs should be reported at [https://bugs.launchpad.net/gearmand](https://bugs.launchpad.net/gearmand)

## Copying

Copyright © 2008 Brian Aker, Eric Day. All rights reserved.

Use and distribution licensed under the BSD license. See the COPYING file in the original source for full text.