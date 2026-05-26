---
title: "libipmiconsole(3): IPMI SOL library - Linux man page"
source: "https://linux.die.net/man/3/libipmiconsole"
---

# libipmiconsole(3) - Linux man page

## Name

libipmiconsole - IPMI SOL library

## Synopsis

**#include <ipmiconsole.h>**

**int ipmiconsole_engine_init(unsigned int thread_count, unsigned int debug_flags);**

**int ipmiconsole_engine_submit(ipmiconsole_ctx_t c, Ipmiconsole_callback callback, void *callback_arg);**

**int ipmiconsole_engine_submit_block(ipmiconsole_ctx_t c);**

**void ipmiconsole_engine_teardown(int cleanup_sol_sessions);**

**ipmiconsole_ctx_t ipmiconsole_ctx_create(char *hostname, struct ipmiconsole_ipmi_config *ipmi_config, struct ipmiconsole_protocol_config *protocol_config);**

**int ipmiconsole_ctx_errnum(ipmiconsole_ctx_t c);**

**char *ipmiconsole_ctx_strerror(int errnum);**

**ipmiconsole_ctx_status_t ipmiconsole_ctx_status(ipmiconsole_ctx_t c);**

**int ipmiconsole_ctx_fd(ipmiconsole_ctx_t c);**

**int ipmiconsole_ctx_generate_break(ipmiconsole_ctx_t c);**

**int ipmiconsole_ctx_destroy(ipmiconsole_ctx_t c);**

## Description

**Libipmiconsole** implements a high level serial-over-lan (SOL) API for remote console access. It can be used to establish and manage multiple IPMI 2.0 SOL sessions. The goal of this library is to abstract away all of the underlying IPMI/SOL details away from the user into a relatively simple file descriptor interface.

## Files

/usr/include/ipmiconsole.h

## Reporting Bugs

Report bugs to <[freeipmi-users@gnu.org](mailto:freeipmi-users@gnu.org)> or <[freeipmi-devel@gnu.org](mailto:freeipmi-devel@gnu.org)>.

## Copyright

Copyright © 2007-2008 Lawrence Livermore National Security, LLC.  
Copyright © 2006-2007 The Regents of the University of California.

This library is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.

## See Also

**[ipmiconsole](https://linux.die.net/man/8/ipmiconsole)** (8)

[http://www.gnu.org/software/freeipmi/](http://www.gnu.org/software/freeipmi/)

## Referenced By

**[freeipmi](https://linux.die.net/man/7/freeipmi)** (7), **[libfreeipmi](https://linux.die.net/man/3/libfreeipmi)** (3)