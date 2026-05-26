---
title: "gearman_task_free(3): Task Declarations - Linux man page"
source: "https://linux.die.net/man/3/gearman_task_free"
---

# gearman_task_free(3) - Linux man page

## Name

gearman_task_free - Task Declarations

## Synopsis

**#include <libgearman/gearman.h>**

**void gearman_task_free(gearman_task_st *task);**

## Description

Free a task structure. *

## Parameters

[in] task Structure previously initialized with one of the
: gearman_client_add_task() functions.

## See Also

The Gearman homepage: [http://www.gearman.org/](http://www.gearman.org/)

## Bugs

Bugs should be reported at [https://bugs.launchpad.net/gearmand](https://bugs.launchpad.net/gearmand)

## Copying

Copyright © 2008 Brian Aker, Eric Day. All rights reserved.

Use and distribution licensed under the BSD license. See the COPYING file in the original source for full text.