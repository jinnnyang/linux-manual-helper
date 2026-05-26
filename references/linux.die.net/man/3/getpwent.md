---
title: "getpwent(3): password file entry - Linux man page"
source: "https://linux.die.net/man/3/getpwent"
---

# getpwent(3) - Linux man page

## Name

getpwent, setpwent, endpwent - get password file entry

## Synopsis

```
#include <sys/types.h>
#include <pwd.h>

struct passwd *getpwent(void);

void setpwent(void);

void endpwent(void);
```

Feature Test Macro Requirements for glibc (see **[feature_test_macros](https://linux.die.net/man/7/feature_test_macros)** (7)):

**getpwent** (), **setpwent** (), **endpwent** ():
: _BSD_SOURCE || _SVID_SOURCE || _XOPEN_SOURCE >= 500 || _XOPEN_SOURCE && _XOPEN_SOURCE_EXTENDED

## Description

The **getpwent** () function returns a pointer to a structure containing the broken-out fields of a record from the password database (e.g., the local password file */etc/passwd* , NIS, and LDAP). The first time **getpwent** () is called, it returns the first entry; thereafter, it returns successive entries.

The **setpwent** () function rewinds to the beginning of the password database.

The **endpwent** () function is used to close the password database after all processing has been performed.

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

The **getpwent** () function returns a pointer to a *passwd* structure, or NULL if there are no more entries or an error occurs. If an error occurs, *errno* is set appropriately. If one wants to check *errno* after the call, it should be set to zero before the call.

The return value may point to a static area, and may be overwritten by subsequent calls to **getpwent** (), **[getpwnam](https://linux.die.net/man/3/getpwnam)** (3), or **[getpwuid](https://linux.die.net/man/3/getpwuid)** (3). (Do not pass the returned pointer to **[free](https://linux.die.net/man/3/free)** (3).)

## Errors

**EINTR**

A signal was caught.

**EIO**

I/O error.

**EMFILE**

The maximum number ( **OPEN_MAX** ) of files was open already in the calling process.

**ENFILE**

The maximum number of files was open already in the system.

**ENOMEM**

Insufficient memory to allocate *passwd* structure.

**ERANGE**

Insufficient buffer space supplied.

## Files

*/etc/passwd*

: local password database file

## Conforming To

SVr4, 4.3BSD, POSIX.1-2001. The *pw_gecos* field is not specified in POSIX, but is present on most implementations.

## See Also

**[fgetpwent](https://linux.die.net/man/3/fgetpwent)** (3), **[getpw](https://linux.die.net/man/3/getpw)** (3), **[getpwent_r](https://linux.die.net/man/3/getpwent_r)** (3), **[getpwnam](https://linux.die.net/man/3/getpwnam)** (3), **[getpwuid](https://linux.die.net/man/3/getpwuid)** (3), **[putpwent](https://linux.die.net/man/3/putpwent)** (3), **[passwd](https://linux.die.net/man/5/passwd)** (5)

## Referenced By

**[fgetpwent_r](https://linux.die.net/man/3/fgetpwent_r)** (3), **[gentoo](https://linux.die.net/man/1/gentoo)** (1), **[getaliasent](https://linux.die.net/man/3/getaliasent)** (3), **[getent](https://linux.die.net/man/1/getent)** (1), **[getspnam](https://linux.die.net/man/3/getspnam)** (3), **[hlfsd](https://linux.die.net/man/8/hlfsd)** (8), **[nss](https://linux.die.net/man/5/nss)** (5), **[nsswitch.conf](https://linux.die.net/man/5/nsswitch.conf)** (5), **[saslauthd](https://linux.die.net/man/8/saslauthd)** (8), **[shadow](https://linux.die.net/man/3/shadow)** (3), **[winbindd](https://linux.die.net/man/8/winbindd)** (8), **[xs](https://linux.die.net/man/1/xs)** (1), **[xscreensaver](https://linux.die.net/man/1/xscreensaver)** (1)