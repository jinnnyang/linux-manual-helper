---
title: utime(2) - Linux man page
source: "https://linux.die.net/man/2/utime"
---

# utime(2) - Linux man page

## Name

utime, utimes - change file last access and modification times

## Synopsis

```
#include <sys/types.h>
#include <utime.h>

int utime(const char *  filename  , const struct utimbuf *  times  );

#include <sys/time.h>

int utimes(const char *  filename  , const struct timeval   times  [2]);
```

## Description

The **utime** () system call changes the access and modification times of the inode specified by *filename* to the *actime* and *modtime* fields of *times* respectively.

If *times* is NULL, then the access and modification times of the file are set to the current time.

Changing timestamps is permitted when: either the process has appropriate privileges, or the effective user ID equals the user ID of the file, or *times* is NULL and the process has write permission for the file.

The *utimbuf* structure is:

: 
  ```
  struct utimbuf {
      time_t actime;       /* access time */
      time_t modtime;      /* modification time */
  };
  ```

The **utime** () system call allows specification of timestamps with a resolution of 1 second.

The **utimes** () system call is similar, but the *times* argument refers to an array rather than a structure. The elements of this array are *timeval* structures, which allow a precision of 1 microsecond for specifying timestamps. The *timeval* structure is:
: 
  ```
  struct timeval {
      long tv_sec;        /* seconds */
      long tv_usec;       /* microseconds */
  };
  ```

*times* [0] specifies the new access time, and *times* [1] specifies the new modification time. If *times* is NULL, then analogously to **utime** (), the access and modification times of the file are set to the current time.

## Return Value

On success, zero is returned. On error, -1 is returned, and *errno* is set appropriately.

## Errors

**EACCES**

Search permission is denied for one of the directories in the path prefix of *path* (see also **[path_resolution](https://linux.die.net/man/7/path_resolution)** (7)).

**EACCES**

*times* is NULL, the caller's effective user ID does not match the owner of the file, the caller does not have write access to the file, and the caller is not privileged (Linux: does not have either the **CAP_DAC_OVERRIDE** or the **CAP_FOWNER** capability).

**ENOENT**

*filename* does not exist.

**EPERM**

*times* is not NULL, the caller's effective UID does not match the owner of the file, and the caller is not privileged (Linux: does not have the **CAP_FOWNER** capability).

**EROFS**

*path* resides on a read-only file system.

## Conforming To

**utime** (): SVr4, POSIX.1-2001. POSIX.1-2008 marks **utime** () as obsolete. **  
utimes** (): 4.3BSD, POSIX.1-2001.

## Notes

Linux does not allow changing the timestamps on an immutable file, or setting the timestamps to something other than the current time on an append-only file.

In libc4 and libc5, **utimes** () is just a wrapper for **utime** () and hence does not allow a subsecond resolution.

## See Also

**[chattr](https://linux.die.net/man/1/chattr)** (1), **[futimesat](https://linux.die.net/man/2/futimesat)** (2), **[stat](https://linux.die.net/man/2/stat)** (2), **[utimensat](https://linux.die.net/man/2/utimensat)** (2), **[futimens](https://linux.die.net/man/3/futimens)** (3), **[futimes](https://linux.die.net/man/3/futimes)** (3)

## Referenced By

**[capabilities](https://linux.die.net/man/7/capabilities)** (7), **[explain](https://linux.die.net/man/1/explain)** (1), **[explain](https://linux.die.net/man/3/explain)** (3), **[explain_utime](https://linux.die.net/man/3/explain_utime)** (3), **[explain_utime_or_die](https://linux.die.net/man/3/explain_utime_or_die)** (3), **[file](https://linux.die.net/man/1/file)** (1), **[indent](https://linux.die.net/man/1/indent)** (1), **[libmagic](https://linux.die.net/man/3/libmagic)** (3), **[localtime](https://linux.die.net/man/3/localtime)** (3), **[mount](https://linux.die.net/man/8/mount)** (8), **[perlfunc](https://linux.die.net/man/1/perlfunc)** (1), **[perltoc](https://linux.die.net/man/1/perltoc)** (1), **[spax](https://linux.die.net/man/1/spax)** (1), **[tar_extract_regfile](https://linux.die.net/man/3/tar_extract_regfile)** (3), **[time](https://linux.die.net/man/7/time)** (7)