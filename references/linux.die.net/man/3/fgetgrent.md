---
title: "fgetgrent(3): group file entry - Linux man page"
source: "https://linux.die.net/man/3/fgetgrent"
---

# fgetgrent(3) - Linux man page

## Name

fgetgrent - get group file entry

## Synopsis

```
#include <stdio.h>
#include <sys/types.h>
#include <grp.h>

struct group *fgetgrent(FILE *  stream  );
```

Feature Test Macro Requirements for glibc (see **[feature_test_macros](https://linux.die.net/man/7/feature_test_macros)** (7)):

**fgetgrent** (): _SVID_SOURCE

## Description

The **fgetgrent** () function returns a pointer to a structure containing the group information from the file referred to by *stream* . The first time it is called it returns the first entry; thereafter, it returns successive entries. The file referred to by *stream* must have the same format as */etc/group* (see **[group](https://linux.die.net/man/5/group)** (5)).

The *group* structure is defined in *<[grp.h](https://linux.die.net/include/grp.h)>* as follows:

: 
  ```
  struct group {
      char   *gr_name;        /* group name */
      char   *gr_passwd;      /* group password */
      gid_t   gr_gid;         /* group ID */
      char  **gr_mem;         /* group members */
  };
  ```

## Return Value

The **fgetgrent** () function returns a pointer to a *group* structure, or NULL if there are no more entries or an error occurs.

## Errors

**ENOMEM**

Insufficient memory to allocate *group* structure.

## Conforming To

SVr4.

## See Also

**[endgrent](https://linux.die.net/man/3/endgrent)** (3), **[fgetgrent_r](https://linux.die.net/man/3/fgetgrent_r)** (3), **[fopen](https://linux.die.net/man/3/fopen)** (3), **[getgrent](https://linux.die.net/man/3/getgrent)** (3), **[getgrgid](https://linux.die.net/man/3/getgrgid)** (3), **[getgrnam](https://linux.die.net/man/3/getgrnam)** (3), **[putgrent](https://linux.die.net/man/3/putgrent)** (3), **[setgrent](https://linux.die.net/man/3/setgrent)** (3), **[group](https://linux.die.net/man/5/group)** (5)