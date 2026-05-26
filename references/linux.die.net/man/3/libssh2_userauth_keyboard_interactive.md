---
title: libssh2_userauth_keyboard_interactive(3) - Linux man page
source: "https://linux.die.net/man/3/libssh2_userauth_keyboard_interactive"
---

# libssh2_userauth_keyboard_interactive(3) - Linux man page

## Name

libssh2_userauth_keyboard_interactive - convenience macro for ***[libssh2_userauth_keyboard_interactive_ex](https://linux.die.net/man/3/libssh2_userauth_keyboard_interactive_ex)** (3)* calls

## Synopsis

#include <libssh2.h>

```
int
libssh2_userauth_keyboard_interactive(LIBSSH2_SESSION* session,
                                      const char *username,
           LIBSSH2_USERAUTH_KBDINT_RESPONSE_FUNC((*response_callback)));
```

## Description

This is a macro defined in a public libssh2 header file that is using the underlying function ***[libssh2_userauth_keyboard_interactive_ex](https://linux.die.net/man/3/libssh2_userauth_keyboard_interactive_ex)** (3)* .

## Return Value

See ***[libssh2_userauth_keyboard_interactive_ex](https://linux.die.net/man/3/libssh2_userauth_keyboard_interactive_ex)** (3)*

## Errors

See ***[libssh2_userauth_keyboard_interactive_ex](https://linux.die.net/man/3/libssh2_userauth_keyboard_interactive_ex)** (3)*

## See Also

****[libssh2_userauth_keyboard_interactive_ex](https://linux.die.net/man/3/libssh2_userauth_keyboard_interactive_ex)** (3)**