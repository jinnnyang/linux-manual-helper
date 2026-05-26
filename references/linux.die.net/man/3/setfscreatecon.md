---
title: setfscreatecon(3) - Linux man page
source: "https://linux.die.net/man/3/setfscreatecon"
---

# setfscreatecon(3) - Linux man page

## Name

getfscreatecon, setfscreatecon - get or set the SELinux security context used for creating a new file system object.

## Synopsis

**#include <selinux/selinux.h>**

**int getfscreatecon(security_context_t *** *con* **);**

**int setfscreatecon(security_context_t** *context* **);**

## Description

**getfscreatecon** retrieves the context used for creating a new file system object. This returned context should be freed with freecon if non-NULL. getfscreatecon sets *con to NULL if no fscreate context has been explicitly set by the program (i.e. using the default policy behavior).

**setfscreatecon** sets the context used for creating a new file system object. NULL can be passed to setfscreatecon to reset to the default policy behavior. The fscreate context is automatically reset after the next execve, so a program doesn't need to explicitly sanitize it upon startup.

setfscreatecon can be applied prior to library functions that internally perform an file creation, in order to set an file context on the objects.

Note: Signal handlers that perform an setfscreate must take care to save, reset, and restore the fscreate context to avoid unexpected behavior.

## Return Value

On error -1 is returned. On success 0 is returned.

## See Also

***[selinux](https://linux.die.net/man/8/selinux)** (8)* , ***[freecon](https://linux.die.net/man/3/freecon)** (3)* , ***[getcon](https://linux.die.net/man/3/getcon)** (3)* , ***[getexeccon](https://linux.die.net/man/3/getexeccon)** (3)*

## Referenced By

**[getfilecon](https://linux.die.net/man/3/getfilecon)** (3), **[matchpathcon](https://linux.die.net/man/3/matchpathcon)** (3), **[matchpathcon_checkmatches](https://linux.die.net/man/3/matchpathcon_checkmatches)** (3), **[selinux_file_context_verify](https://linux.die.net/man/3/selinux_file_context_verify)** (3), **[selinux_lsetfilecon_default](https://linux.die.net/man/3/selinux_lsetfilecon_default)** (3), **[set_matchpathcon_printf](https://linux.die.net/man/3/set_matchpathcon_printf)** (3), **[setfilecon](https://linux.die.net/man/3/setfilecon)** (3)