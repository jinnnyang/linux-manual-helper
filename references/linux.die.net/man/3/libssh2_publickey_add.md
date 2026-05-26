---
title: libssh2_publickey_add(3) - Linux man page
source: "https://linux.die.net/man/3/libssh2_publickey_add"
---

# libssh2_publickey_add(3) - Linux man page

## Name

libssh2_publickey_add - convenience macro for ***[libssh2_publickey_add_ex](https://linux.die.net/man/3/libssh2_publickey_add_ex)** (3)* calls

## Synopsis

#include <libssh2.h>

int libssh2_publickey_add(LIBSSH2_PUBLICKEY *pkey, const unsigned char *name,  
const unsigned char *blob, unsigned long blob_len, char overwrite,  
unsigned long num_attrs, const libssh2_publickey_attribute attrs[]);

## Description

This is a macro defined in a public libssh2 header file that is using the underlying function ***[libssh2_publickey_add_ex](https://linux.die.net/man/3/libssh2_publickey_add_ex)** (3)* .

## Return Value

See ***[libssh2_publickey_add_ex](https://linux.die.net/man/3/libssh2_publickey_add_ex)** (3)*

## Errors

See ***[libssh2_publickey_add_ex](https://linux.die.net/man/3/libssh2_publickey_add_ex)** (3)*

## See Also

*****[libssh2_publickey_add_ex](https://linux.die.net/man/3/libssh2_publickey_add_ex)** (3)***