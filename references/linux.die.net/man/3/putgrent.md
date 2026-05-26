---
title: "putgrent(3): group database entry to file - Linux man page"
source: "https://linux.die.net/man/3/putgrent"
---

# putgrent(3) - Linux man page

## Name

putgrent - write a group database entry to a file

## Synopsis

**#define _GNU_SOURCE** /* See **[feature_test_macros](https://linux.die.net/man/7/feature_test_macros)** (7) */ **  
#include <[grp.h](https://linux.die.net/include/grp.h)>**

**int putgrent(const struct group *** *grp* **, FILE *** *fp* **);**

## Description

The **putgrent** () function is the counterpart for **[fgetgrent](https://linux.die.net/man/3/fgetgrent)** (3). The function writes the content of the provided *struct group* into the file pointed to by *fp* . The list of group members must be NULL-terminated or NULL-initialized.

The *struct group* is defined as follows:

: 
  ```
  struct group {
      char   *gr_name;      /* group name */
      char   *gr_passwd;    /* group password */
      gid_t   gr_gid;       /* group ID */
      char  **gr_mem;       /* group members */
  };
  ```

## Return Value

The function returns zero on success, and a nonzero value on error.

## Conforming To

This function is a GNU extension.

## See Also

**[fgetgrent](https://linux.die.net/man/3/fgetgrent)** (3), **[getgrent](https://linux.die.net/man/3/getgrent)** (3), **[group](https://linux.die.net/man/5/group)** (5)

## Referenced By

**[fgetgrent_r](https://linux.die.net/man/3/fgetgrent_r)** (3)