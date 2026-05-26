---
title: remctl_error(3) - Linux man page
source: "https://linux.die.net/man/3/remctl_error"
---

# remctl_error(3) - Linux man page

## Name

remctl_error - Retrieve the error from a failed remctl operation

## Synopsis

#include <remctl.h>

const char * **remctl_error** (struct remctl * *r* );

## Description

*remctl_error()* returns the error from a previously failed remctl operation. Its only argument is a remctl struct as returned by *remctl_new()* . If the previous remctl operation was successful, returns the constant string "No error".

The caller may not modify the returned string. The string may even be stored in read-only memory and attempting to modify it may cause a memory fault. The returned pointer will be invalidated by the next call to any remctl API function with the same client object, other than *remctl_error()* .

## Return Value

*remctl_error()* returns either the previous error or the constant string "No error". It will never return NULL .

## See Also

**[remctl_new](https://linux.die.net/man/3/remctl_new)** (3), **[remctl_open](https://linux.die.net/man/3/remctl_open)** (3), **[remctl_command](https://linux.die.net/man/3/remctl_command)** (3), **[remctl_commandv](https://linux.die.net/man/3/remctl_commandv)** (3), **[remctl_output](https://linux.die.net/man/3/remctl_output)** (3)

The current version of the remctl library and complete details of the remctl protocol are available from its web page at <[http://www.eyrie.org/~eagle/software/remctl/](http://www.eyrie.org/~eagle/software/remctl/)>.

## Author

Russ Allbery <[rra@stanford.edu](mailto:rra@stanford.edu)>

## Copyright And License

Copyright 2007, 2009 The Board of Trustees of the Leland Stanford Junior University

Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved. This file is offered as-is, without any warranty.

## Referenced By

**[remctl_noop](https://linux.die.net/man/3/remctl_noop)** (3), **[remctl_set_ccache](https://linux.die.net/man/3/remctl_set_ccache)** (3), **[remctl_set_source_ip](https://linux.die.net/man/3/remctl_set_source_ip)** (3), **[remctl_set_timeout](https://linux.die.net/man/3/remctl_set_timeout)** (3)