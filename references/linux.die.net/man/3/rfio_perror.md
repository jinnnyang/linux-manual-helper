---
title: rfio_perror(3) - Linux man page
source: "https://linux.die.net/man/3/rfio_perror"
---

# rfio_perror(3) - Linux man page

## Name

rfio_perror - print error message corresponding to the last RFIO function failure

## Synopsis

**#include <[sys/types.h](https://linux.die.net/include/sys/types.h)>**  
**#include "rfio_api.h"**

**void rfio_perror (const char *** *umsg* **);**

**int rfio_serrno ();**

**char *rfio_serror ();**

## Description

**rfio_serrno** gets error code corresponding to the last RFIO function failure (local or remote). **rfio_serror** gets error message corresponding to the last RFIO function failure (local or remote). **rfio_perror** produces a message on standard error describing the last RFIO error. The message is prefixed with *umsg* followed by a colon and a blank.

## Return Value

**rfio_serrno** returns the last error code: **errno** , **serrno** or **rfio_errno** . **rfio_serror** returns a pointer to the error string.

## Author

**LCG Grid Deployment** Team

## Referenced By

**[rfio_fopen](https://linux.die.net/man/3/rfio_fopen)** (3)