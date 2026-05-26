---
title: libssh2_sftp_symlink(3) - Linux man page
source: "https://linux.die.net/man/3/libssh2_sftp_symlink"
---

# libssh2_sftp_symlink(3) - Linux man page

## Name

libssh2_sftp_symlink - convenience macro for ***[libssh2_sftp_symlink_ex](https://linux.die.net/man/3/libssh2_sftp_symlink_ex)** (3)*

## Synopsis

```
#include <libssh2.h>

#define libssh2_sftp_symlink(sftp, orig, linkpath) \
    libssh2_sftp_symlink_ex((sftp), (orig), strlen(orig), (linkpath), \
                            strlen(linkpath), LIBSSH2_SFTP_SYMLINK)
```

## Description

This is a macro defined in a public libssh2 header file that is using the underlying function ***[libssh2_sftp_symlink_ex](https://linux.die.net/man/3/libssh2_sftp_symlink_ex)** (3)* .

## Return Value

See ***[libssh2_sftp_symlink_ex](https://linux.die.net/man/3/libssh2_sftp_symlink_ex)** (3)*

## Errors

See ***[libssh2_sftp_symlink_ex](https://linux.die.net/man/3/libssh2_sftp_symlink_ex)** (3)*

## See Also

****[libssh2_sftp_symlink_ex](https://linux.die.net/man/3/libssh2_sftp_symlink_ex)** (3)**