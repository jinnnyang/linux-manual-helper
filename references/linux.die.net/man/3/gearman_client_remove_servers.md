---
title: gearman_client_remove_servers(3) - Linux man page
source: "https://linux.die.net/man/3/gearman_client_remove_servers"
---

# gearman_client_remove_servers(3) - Linux man page

## Name

gearman_client_remove_servers - Client Declarations

## Synopsis

**#include <libgearman/gearman.h>**

**void gearman_client_remove_servers(gearman_client_st *client);**

## Description

Remove all servers currently associated with the client. *

## Parameters

[in] client Structure previously initialized with
: gearman_client_create() or gearman_client_clone().

## See Also

The Gearman homepage: [http://www.gearman.org/](http://www.gearman.org/)

## Bugs

Bugs should be reported at [https://bugs.launchpad.net/gearmand](https://bugs.launchpad.net/gearmand)

## Copying

Copyright © 2008 Brian Aker, Eric Day. All rights reserved.

Use and distribution licensed under the BSD license. See the COPYING file in the original source for full text.