---
title: tar_block_write(3) - Linux man page
source: "https://linux.die.net/man/3/tar_block_write"
---

# tar_block_write(3) - Linux man page

## Name

tar_block_read, tar_block_write - macros to call read and write functions for the correct tar archive type

## Synopsis

**#include <libtar.h>**

**int tar_block_read(TAR *** *t* **, char *** *buf* **);**

**int tar_block_write(TAR *** *t* **, char *** *buf* **);**

## Version

This man page documents version 1.2 of **libtar** .

## Description

The **tar_block_read** () and **tar_block_write** () macros call the read and write functions for the tar archive type associated with the *TAR* handle *t* . This type is set when the *TAR* handle is created using **tar_open** ().

## Return Value

These macros return the same values as the corresponding read and write functions.

## See Also

***[read](https://linux.die.net/man/2/read)** (2)* , ***[write](https://linux.die.net/man/2/write)** (2)* , ***[tar_open](https://linux.die.net/man/3/tar_open)** (3)*

## Referenced By

**[th_write](https://linux.die.net/man/3/th_write)** (3)