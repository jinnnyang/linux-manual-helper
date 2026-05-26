---
title: "gearman_client_wait(3): Client Declarations - Linux man page"
source: "https://linux.die.net/man/3/gearman_client_wait"
---

# gearman_client_wait(3) - Linux man page

## Name

gearman_client_wait - Client Declarations

## Synopsis

**#include <libgearman/gearman.h>**

**gearman_return_t gearman_client_wait(gearman_client_st *client);**

## Description

When in non-blocking I/O mode, wait for activity from one of the servers. *

## Parameters

[in] client Structure previously initialized with
: gearman_client_create() or gearman_client_clone().

## Return Value

Standard gearman return value.

## See Also

The Gearman homepage: [http://www.gearman.org/](http://www.gearman.org/)

## Bugs

Bugs should be reported at [https://bugs.launchpad.net/gearmand](https://bugs.launchpad.net/gearmand)

## Copying

Copyright © 2008 Brian Aker, Eric Day. All rights reserved.

Use and distribution licensed under the BSD license. See the COPYING file in the original source for full text.