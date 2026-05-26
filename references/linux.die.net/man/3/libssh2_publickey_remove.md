---
title: libssh2_publickey_remove(3) - Linux man page
source: "https://linux.die.net/man/3/libssh2_publickey_remove"
---

# libssh2_publickey_remove(3) - Linux man page

## Name

libssh2_publickey_remove - convenience macro for ***[libssh2_publickey_remove_ex](https://linux.die.net/man/3/libssh2_publickey_remove_ex)** (3)* calls

## Synopsis

#include <libssh2.h>

int libssh2_publickey_remove(LIBSSH2_PUBLICKEY *pkey, const unsigned char *name, unsigned long name_len,  
const unsigned char *blob, unsigned long blob_len);

## Description

This is a macro defined in a public libssh2 header file that is using the underlying function ***[libssh2_publickey_remove_ex](https://linux.die.net/man/3/libssh2_publickey_remove_ex)** (3)* .

## Return Value

See ***[libssh2_publickey_remove_ex](https://linux.die.net/man/3/libssh2_publickey_remove_ex)** (3)*

## Errors

See ***[libssh2_publickey_remove_ex](https://linux.die.net/man/3/libssh2_publickey_remove_ex)** (3)*

## See Also

*****[libssh2_publickey_remove_ex](https://linux.die.net/man/3/libssh2_publickey_remove_ex)** (3)***