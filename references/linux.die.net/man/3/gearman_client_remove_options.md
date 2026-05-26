---
title: gearman_client_remove_options(3) - Linux man page
source: "https://linux.die.net/man/3/gearman_client_remove_options"
---

# gearman_client_remove_options(3) - Linux man page

## Name

gearman_client_remove_options - Client Declarations

## Synopsis

**#include <libgearman/gearman.h>**

**void gearman_client_remove_options(gearman_client_st** **client* **, gearman_client_options_t options);**

## Description

Remove options for a client structure. *

## Parameters

[in] client Structure previously initialized with
: gearman_client_create() or gearman_client_clone().

[in] options Available options for client structures.

## See Also

The Gearman homepage: [http://www.gearman.org/](http://www.gearman.org/)

## Bugs

Bugs should be reported at [https://bugs.launchpad.net/gearmand](https://bugs.launchpad.net/gearmand)

## Copying

Copyright © 2008 Brian Aker, Eric Day. All rights reserved.

Use and distribution licensed under the BSD license. See the COPYING file in the original source for full text.