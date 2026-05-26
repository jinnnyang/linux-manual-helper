---
title: gearman_worker_set_context(3) - Linux man page
source: "https://linux.die.net/man/3/gearman_worker_set_context"
---

# gearman_worker_set_context(3) - Linux man page

## Name

gearman_worker_set_context - Worker Declarations

## Synopsis

**#include <libgearman/gearman.h>**

**void gearman_worker_set_context(gearman_worker_st** **worker* **, void *context);**

## Description

Set the application context for a worker. *

## Parameters

[in] worker Structure previously initialized with
: gearman_worker_create() or gearman_worker_clone().

[in] context Application context to set.

## See Also

The Gearman homepage: [http://www.gearman.org/](http://www.gearman.org/)

## Bugs

Bugs should be reported at [https://bugs.launchpad.net/gearmand](https://bugs.launchpad.net/gearmand)

## Copying

Copyright © 2008 Brian Aker, Eric Day. All rights reserved.

Use and distribution licensed under the BSD license. See the COPYING file in the original source for full text.