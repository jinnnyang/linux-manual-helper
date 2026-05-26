---
title: "getpw(3): reconstruct password line entry - Linux man page"
source: "https://linux.die.net/man/3/getpw"
---

# getpw(3) - Linux man page

## Name

getpw - reconstruct password line entry

## Synopsis

```
#define _GNU_SOURCE              /* See  feature_test_macros (7) */
 #include <sys/types.h>
#include <pwd.h>

int getpw(uid_t   uid  , char *  buf  );
```

## Description

The **getpw** () function reconstructs the password line entry for the given user ID *uid* in the buffer *buf* . The returned buffer contains a line of format

: **name:passwd:uid:gid:gecos:dir:shell**

The *passwd* structure is defined in *<[pwd.h](https://linux.die.net/include/pwd.h)>* as follows:
: 
  ```
  struct passwd {
      char   *pw_name;       /* username */
      char   *pw_passwd;     /* user password */
      uid_t   pw_uid;        /* user ID */
      gid_t   pw_gid;        /* group ID */
      char   *pw_gecos;      /* user information */
      char   *pw_dir;        /* home directory */
      char   *pw_shell;      /* shell program */
  };
  ```

For more information about the fields of this structure, see **[passwd](https://linux.die.net/man/5/passwd)** (5).

## Return Value

The **getpw** () function returns 0 on success; on error, it returns -1, and *errno* is set to indicate the error.

## Errors

**EINVAL**

*buf* is NULL.

**ENOENT**

No user corresponding to *uid* .

**ENOMEM**

Insufficient memory to allocate *passwd* structure.

## Files

*/etc/passwd*

: password database file

## Conforming To

SVr2.

## Bugs

The **getpw** () function is dangerous as it may overflow the provided buffer *buf* . It is obsoleted by **[getpwuid](https://linux.die.net/man/3/getpwuid)** (3).

## See Also

**[endpwent](https://linux.die.net/man/3/endpwent)** (3), **[fgetpwent](https://linux.die.net/man/3/fgetpwent)** (3), **[getpwent](https://linux.die.net/man/3/getpwent)** (3), **[getpwnam](https://linux.die.net/man/3/getpwnam)** (3), **[getpwuid](https://linux.die.net/man/3/getpwuid)** (3), **[putpwent](https://linux.die.net/man/3/putpwent)** (3), **[setpwent](https://linux.die.net/man/3/setpwent)** (3), **[passwd](https://linux.die.net/man/5/passwd)** (5)

## Referenced By

**[fgetpwent_r](https://linux.die.net/man/3/fgetpwent_r)** (3)