---
title: "getgrent(3): group file entry - Linux man page"
source: "https://linux.die.net/man/3/getgrent"
---

# getgrent(3) - Linux man page

## Name

getgrent, setgrent, endgrent - get group file entry

## Synopsis

```
#include <sys/types.h>
#include <grp.h>

struct group *getgrent(void);

void setgrent(void);

void endgrent(void);
```

Feature Test Macro Requirements for glibc (see **[feature_test_macros](https://linux.die.net/man/7/feature_test_macros)** (7)):

**setgrent** ():
: _SVID_SOURCE || _BSD_SOURCE || _XOPEN_SOURCE >= 500 || _XOPEN_SOURCE && _XOPEN_SOURCE_EXTENDED ||  
  /* Since glibc 2.12: */ _POSIX_C_SOURCE >= 200809L

**getgrent** (), **endgrent** ():
: _SVID_SOURCE || _BSD_SOURCE || _XOPEN_SOURCE >= 500 || _XOPEN_SOURCE && _XOPEN_SOURCE_EXTENDED

## Description

The **getgrent** () function returns a pointer to a structure containing the broken-out fields of a record in the group database (e.g., the local group file */etc/group* , NIS, and LDAP). The first time **getgrent** () is called, it returns the first entry; thereafter, it returns successive entries.

The **setgrent** () function rewinds to the beginning of the group database, to allow repeated scans.

The **endgrent** () function is used to close the group database after all processing has been performed.

The *group* structure is defined in *<[grp.h](https://linux.die.net/include/grp.h)>* as follows:

: 
  ```
  struct group {
      char   *gr_name;       /* group name */
      char   *gr_passwd;     /* group password */
      gid_t   gr_gid;        /* group ID */
      char  **gr_mem;        /* group members */
  };
  ```

For more information about the fields of this structure, see **[group](https://linux.die.net/man/5/group)** (5).

## Return Value

The **getgrent** () function returns a pointer to a *group* structure, or NULL if there are no more entries or an error occurs.

Upon error, *errno* may be set. If one wants to check *errno* after the call, it should be set to zero before the call.

The return value may point to a static area, and may be overwritten by subsequent calls to **getgrent** (), **[getgrgid](https://linux.die.net/man/3/getgrgid)** (3), or **[getgrnam](https://linux.die.net/man/3/getgrnam)** (3). (Do not pass the returned pointer to **[free](https://linux.die.net/man/3/free)** (3).)

## Errors

**EINTR**

A signal was caught.

**EIO**

I/O error.

**EMFILE**

The calling process already has too many open files.

**ENFILE**

Too many open files in the system.

**ENOMEM**

Insufficient memory to allocate *group* structure.

**ERANGE**

Insufficient buffer space supplied.

## Files

*/etc/group*

: local group database file

## Conforming To

SVr4, 4.3BSD, POSIX.1-2001.

## See Also

**[fgetgrent](https://linux.die.net/man/3/fgetgrent)** (3), **[getgrent_r](https://linux.die.net/man/3/getgrent_r)** (3), **[getgrgid](https://linux.die.net/man/3/getgrgid)** (3), **[getgrnam](https://linux.die.net/man/3/getgrnam)** (3), **[getgrouplist](https://linux.die.net/man/3/getgrouplist)** (3), **[putgrent](https://linux.die.net/man/3/putgrent)** (3), **[group](https://linux.die.net/man/5/group)** (5)

## Referenced By

**[fgetgrent_r](https://linux.die.net/man/3/fgetgrent_r)** (3), **[gentoo](https://linux.die.net/man/1/gentoo)** (1), **[getaliasent](https://linux.die.net/man/3/getaliasent)** (3), **[getent](https://linux.die.net/man/1/getent)** (1), **[hlfsd](https://linux.die.net/man/8/hlfsd)** (8), **[nss](https://linux.die.net/man/5/nss)** (5), **[nsswitch.conf](https://linux.die.net/man/5/nsswitch.conf)** (5), **[winbindd](https://linux.die.net/man/8/winbindd)** (8)