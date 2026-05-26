---
title: upscli_splitaddr(3) - Linux man page
source: "https://linux.die.net/man/3/upscli_splitaddr"
---

# upscli_splitaddr(3) - Linux man page

## Name

upscli_splitaddr - split a listening address into its components

## Synopsis

```
#include <upsclient.h>

int upscli_splitaddr(const char *buf, char **hostname,
                               int *port)
```

## Description

The **upscli_splitaddr()** function takes a pointer to the raw UPS definition *buf* and returns pointers to dynamically allocated memory in *upsname* and *hostname* . It also copies the port number into *port* .

## Formatting

A listening address definition is specified according to this format:

: 
  ```
  <hostname>[:<port>]
  ```

Definitions without an explicit port value receive the default value of 3493.

## Memory Usage

You must **[free](https://linux.die.net/man/3/free)** (3) the pointer *hostname* when you are done with it to avoid memory leaks.

## Return Value

The **upscli_splitaddr()** function returns 0 on success, or -1 if an error occurs.

## See Also

**[upscli_fd](https://linux.die.net/man/3/upscli_fd)** (3), **[upscli_get](https://linux.die.net/man/3/upscli_get)** (3), **[upscli_readline](https://linux.die.net/man/3/upscli_readline)** (3), **[upscli_sendline](https://linux.die.net/man/3/upscli_sendline)** (3), **[upscli_splitname](https://linux.die.net/man/3/upscli_splitname)** (3), **[upscli_ssl](https://linux.die.net/man/3/upscli_ssl)** (3), **[upscli_strerror](https://linux.die.net/man/3/upscli_strerror)** (3), **[upscli_upserror](https://linux.die.net/man/3/upscli_upserror)** (3)

## Referenced By

**[upscli_connect](https://linux.die.net/man/3/upscli_connect)** (3), **[upsclient](https://linux.die.net/man/3/upsclient)** (3)