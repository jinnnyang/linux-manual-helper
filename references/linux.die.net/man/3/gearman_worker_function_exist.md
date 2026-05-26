---
title: gearman_worker_function_exist(3) - Linux man page
source: "https://linux.die.net/man/3/gearman_worker_function_exist"
---

# gearman_worker_function_exist(3) - Linux man page

## Name

gearman_worker_function_exist - Worker Declarations

## Synopsis

**#include <libgearman/gearman.h>**

**bool gearman_worker_function_exist(gearman_worker_st** **worker* **, const char** **function_name* **, size_t function_length);**

## Description

See if a function exists in the server. It will not return true if the function is currently being de-allocated.

## Parameters

[in] worker gearman_worker_st that will be used.
[in] function_name Function name for search.
[in] function_length Length of function name.

## Return Value

bool

## See Also

The Gearman homepage: [http://www.gearman.org/](http://www.gearman.org/)

## Bugs

Bugs should be reported at [https://bugs.launchpad.net/gearmand](https://bugs.launchpad.net/gearmand)

## Copying

Copyright © 2008 Brian Aker, Eric Day. All rights reserved.

Use and distribution licensed under the BSD license. See the COPYING file in the original source for full text.