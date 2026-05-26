---
title: "remctl_new(3): Create new remctl client - Linux man page"
source: "https://linux.die.net/man/3/remctl_new"
---

# remctl_new(3) - Linux man page

## Name

remctl_new - Create a new remctl client

## Synopsis

#include <remctl.h>

struct remctl * **remctl_new** (void);

## Description

*remctl_new()* creates a new remctl client. The resulting remctl struct is opaque from the perspective of the caller, but should be the first argument to all subsequent calls into the remctl API . Normally, the next call after *remctl_new()* would be *remctl_open()* to connect to a remote server.

The resulting struct should be freed by calling *remctl_close()* .

## Return Value

*remctl_new()* returns a pointer to an opaque remctl struct on success and NULL on failure. If it returns NULL , errno will be set to an appropriate error code (normally ENOMEM ).

## See Also

**[remctl_open](https://linux.die.net/man/3/remctl_open)** (3), **[remctl_command](https://linux.die.net/man/3/remctl_command)** (3), **[remctl_commandv](https://linux.die.net/man/3/remctl_commandv)** (3), **[remctl_output](https://linux.die.net/man/3/remctl_output)** (3), **[remctl_close](https://linux.die.net/man/3/remctl_close)** (3)

The current version of the remctl library and complete details of the remctl protocol are available from its web page at <[http://www.eyrie.org/~eagle/software/remctl/](http://www.eyrie.org/~eagle/software/remctl/)>.

## Author

Russ Allbery <[rra@stanford.edu](mailto:rra@stanford.edu)>

## Copyright And License

Copyright 2007, 2009 The Board of Trustees of the Leland Stanford Junior University

Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved. This file is offered as-is, without any warranty.

## Referenced By

**[remctl_error](https://linux.die.net/man/3/remctl_error)** (3), **[remctl_noop](https://linux.die.net/man/3/remctl_noop)** (3), **[remctl_result_free](https://linux.die.net/man/3/remctl_result_free)** (3), **[remctl_set_ccache](https://linux.die.net/man/3/remctl_set_ccache)** (3), **[remctl_set_source_ip](https://linux.die.net/man/3/remctl_set_source_ip)** (3), **[remctl_set_timeout](https://linux.die.net/man/3/remctl_set_timeout)** (3)