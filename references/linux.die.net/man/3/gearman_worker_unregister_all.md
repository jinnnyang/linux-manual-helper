---
title: gearman_worker_unregister_all(3) - Linux man page
source: "https://linux.die.net/man/3/gearman_worker_unregister_all"
---

# gearman_worker_unregister_all(3) - Linux man page

## Name

gearman_worker_unregister_all - Worker Declarations

## Synopsis

**#include <libgearman/gearman.h>**

**gearman_return_t gearman_worker_unregister_all(gearman_worker_st *worker);**

## Description

Unregister all functions with job servers. *

## Parameters

[in] worker Structure previously initialized with
: gearman_worker_create() or gearman_worker_clone().

## Return Value

Standard gearman return value.

## See Also

The Gearman homepage: [http://www.gearman.org/](http://www.gearman.org/)

## Bugs

Bugs should be reported at [https://bugs.launchpad.net/gearmand](https://bugs.launchpad.net/gearmand)

## Copying

Copyright © 2008 Brian Aker, Eric Day. All rights reserved.

Use and distribution licensed under the BSD license. See the COPYING file in the original source for full text.