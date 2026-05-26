---
title: "gearman_parse_servers(3): Gearman Declarations - Linux man page"
source: "https://linux.die.net/man/3/gearman_parse_servers"
---

# gearman_parse_servers(3) - Linux man page

## Name

gearman_parse_servers - Gearman Declarations

## Synopsis

**#include <libgearman/gearman.h>**

**gearman_return_t gearman_parse_servers(const char** **servers* **, gearman_parse_server_fn** **callback* **, void *context);**

## Description

Utility function used for parsing server lists. *

## Parameters

[in] servers String containing a list of servers to parse.
[in] callback Function to call for each server that is found.
[in] context Argument to pass along with callback function.

## Return Value

Standard Gearman return value.

## See Also

The Gearman homepage: [http://www.gearman.org/](http://www.gearman.org/)

## Bugs

Bugs should be reported at [https://bugs.launchpad.net/gearmand](https://bugs.launchpad.net/gearmand)

## Copying

Copyright © 2008 Brian Aker, Eric Day. All rights reserved.

Use and distribution licensed under the BSD license. See the COPYING file in the original source for full text.