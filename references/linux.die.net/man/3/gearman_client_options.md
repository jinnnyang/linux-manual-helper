---
title: "gearman_client_options(3): Client Declarations - Linux man page"
source: "https://linux.die.net/man/3/gearman_client_options"
---

# gearman_client_options(3) - Linux man page

## Name

gearman_client_options - Client Declarations

## Synopsis

**#include <libgearman/gearman.h>**

**gearman_client_options_t gearman_client_options(const gearman_client_st *client);**

## Description

Get options for a client structure. *

## Parameters

[in] client Structure previously initialized with
: gearman_client_create() or gearman_client_clone().

## Return Value

Options set for the client structure.

## See Also

The Gearman homepage: [http://www.gearman.org/](http://www.gearman.org/)

## Bugs

Bugs should be reported at [https://bugs.launchpad.net/gearmand](https://bugs.launchpad.net/gearmand)

## Copying

Copyright © 2008 Brian Aker, Eric Day. All rights reserved.

Use and distribution licensed under the BSD license. See the COPYING file in the original source for full text.