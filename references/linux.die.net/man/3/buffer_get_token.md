---
title: "buffer_get_token(3): read token from buffer - Linux man page"
source: "https://linux.die.net/man/3/buffer_get_token"
---

# buffer_get_token(3) - Linux man page

## Name

buffer_get_token - read token from buffer

## Syntax

**#include <buffer.h>**

ssize_t **buffer_get_token** (buffer* *b* ,char* *x* ,size_t *len* , const char* *charset* ,size_t *setlen* );

## Description

buffer_get_token copies data from *b* to *x* [0], *x* [1], ..., *x* [ *len* -1] until *len* bytes have been copied or one of *charset* [0], *charset* [1], ..., *charset* [ *setlen* ] equals the last byte that was read. buffer_get_token returns the number of bytes read or -1 on error (setting *errno* appropriately).

## See Also

***[buffer_init](https://linux.die.net/man/3/buffer_init)** (3)* , ***[buffer_feed](https://linux.die.net/man/3/buffer_feed)** (3)* , ***[buffer_peek](https://linux.die.net/man/3/buffer_peek)** (3)* , ***[buffer_seek](https://linux.die.net/man/3/buffer_seek)** (3)* , ***[buffer](https://linux.die.net/man/3/buffer)** (3)*

## Referenced By

**[buffer_get_new_token_sa](https://linux.die.net/man/3/buffer_get_new_token_sa)** (3), **[buffer_get_new_token_sa_pred](https://linux.die.net/man/3/buffer_get_new_token_sa_pred)** (3), **[buffer_get_token_sa](https://linux.die.net/man/3/buffer_get_token_sa)** (3), **[buffer_get_token_sa_pred](https://linux.die.net/man/3/buffer_get_token_sa_pred)** (3)