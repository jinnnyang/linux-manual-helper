---
title: "iob_new(3): create new I/O batch - Linux man page"
source: "https://linux.die.net/man/3/iob_new"
---

# iob_new(3) - Linux man page

## Name

iob_new - create new I/O batch

## Syntax

**#include <iob.h>**

io_batch* **iob_new** (int hint_entries);

## Description

iob_new creates a new I/O batch with enough space allocated for *hint_entries* entries (buffers or files). This is purely a performance hint, if you are unsure just pass 1.

You can add buffers, strings and files to an I/O batch and then send it all at once using iob_send.

The benefit of the I/O batch API is that it exploits platform specific APIs like FreeBSD's sendfile. The file contents will always be sent in a way that allows the operating systems to perform zero copy TCP, and the buffers will always be sent using as few syscalls as possible and avoiding unnecessary copying (using writev).

## Return Value

iob_new returns a pointer to an I/O batch data structure. If there was a memory allocation error, it returns NULL instead.

## See Also

***[iob_reset](https://linux.die.net/man/3/iob_reset)** (3)* , ***[iob_send](https://linux.die.net/man/3/iob_send)** (3)* , ***[iob_addbuf](https://linux.die.net/man/3/iob_addbuf)** (3)* , ***[iob_adds_free](https://linux.die.net/man/3/iob_adds_free)** (3)* , ***[iob_addfile](https://linux.die.net/man/3/iob_addfile)** (3)*

## Referenced By

**[iob_free](https://linux.die.net/man/3/iob_free)** (3)