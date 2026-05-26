---
title: th_print_long_ls(3) - Linux man page
source: "https://linux.die.net/man/3/th_print_long_ls"
---

# th_print_long_ls(3) - Linux man page

## Name

th_print, th_print_long_ls - print out information about a tar file header

## Synopsis

**#include <libtar.h>**

**void th_print_long_ls(TAR *** *t* **);**

**void th_print(TAR *** *t* **);**

## Version

This man page documents version 1.2 of **libtar** .

## Description

The **th_print_long_ls** () function prints a line to *stdout* which describes the file pointed to by the current file header associated with the *TAR* handle *t* . The output is similar to that of "ls -l".

The **th_print** () function prints the value of each field of the current file header associated with the *TAR* handle *t* to *stdout* . This is mainly used for debugging purposes.

## See Also

***[tar_open](https://linux.die.net/man/3/tar_open)** (3)* , ***[th_read](https://linux.die.net/man/3/th_read)** (3)*