---
title: libssh2_sftp_realpath(3) - Linux man page
source: "https://linux.die.net/man/3/libssh2_sftp_realpath"
---

# libssh2_sftp_realpath(3) - Linux man page

## Name

libssh2_sftp_realpath - convenience macro for ***[libssh2_sftp_symlink_ex](https://linux.die.net/man/3/libssh2_sftp_symlink_ex)** (3)*

## Synopsis

```
#include <libssh2.h>

#define libssh2_sftp_realpath(sftp, path, target, maxlen) \
  libssh2_sftp_symlink_ex((sftp), (path), strlen(path), (target), (maxlen), \
                          LIBSSH2_SFTP_REALPATH)
```

## Description

This is a macro defined in a public libssh2 header file that is using the underlying function ***[libssh2_sftp_symlink_ex](https://linux.die.net/man/3/libssh2_sftp_symlink_ex)** (3)* .

## Return Value

See ***[libssh2_sftp_symlink_ex](https://linux.die.net/man/3/libssh2_sftp_symlink_ex)** (3)*

## Errors

See ***[libssh2_sftp_symlink_ex](https://linux.die.net/man/3/libssh2_sftp_symlink_ex)** (3)*

## See Also

****[libssh2_sftp_symlink_ex](https://linux.die.net/man/3/libssh2_sftp_symlink_ex)** (3)**