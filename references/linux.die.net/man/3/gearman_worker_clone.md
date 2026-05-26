---
title: "gearman_worker_clone(3): Worker Declarations - Linux man page"
source: "https://linux.die.net/man/3/gearman_worker_clone"
---

# gearman_worker_clone(3) - Linux man page

## Name

gearman_worker_clone - Worker Declarations

## Synopsis

**#include <libgearman/gearman.h>**

**gearman_worker_st *gearman_worker_clone(gearman_worker_st** **worker* **, const gearman_worker_st *from);**

## Description

Clone a worker structure. *

## Parameters

[in] worker Caller allocated structure, or NULL to allocate one.
[in] from Structure to use as a source to clone from.

## Return Value

Same return as gearman_worker_create().

## See Also

The Gearman homepage: [http://www.gearman.org/](http://www.gearman.org/)

## Bugs

Bugs should be reported at [https://bugs.launchpad.net/gearmand](https://bugs.launchpad.net/gearmand)

## Copying

Copyright © 2008 Brian Aker, Eric Day. All rights reserved.

Use and distribution licensed under the BSD license. See the COPYING file in the original source for full text.