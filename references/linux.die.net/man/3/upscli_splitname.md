---
title: upscli_splitname(3) - Linux man page
source: "https://linux.die.net/man/3/upscli_splitname"
---

# upscli_splitname(3) - Linux man page

## Name

upscli_splitname - split a UPS definition into its components

## Synopsis

```
#include <upsclient.h>

int upscli_splitname(const char *buf, char **upsname,
                               char **hostname, int *port)
```

## Description

The **upscli_splitname()** function takes a pointer to the raw UPS definition *buf* and returns pointers to dynamically allocated memory in *upsname* and *hostname* . It also copies the port number into *port* .

## Formatting

A UPS definition is specified according to this format:

: 
  ```
  <upsname>[@<hostname>[:<port>]]
  ```

When the UPS name is not given, this function will print an error to stderr and return -1 without changing anything.

Definitions without an explicit port value receive the default value of 3493. The default hostname is "localhost".

## Memory Usage

You must **[free](https://linux.die.net/man/3/free)** (3) the pointers to *upsname* and *hostname* when you are done with them to avoid memory leaks.

## Return Value

The **upscli_splitname()** function returns 0 on success, or -1 if an error occurs.

## See Also

**[upscli_fd](https://linux.die.net/man/3/upscli_fd)** (3), **[upscli_get](https://linux.die.net/man/3/upscli_get)** (3), **[upscli_readline](https://linux.die.net/man/3/upscli_readline)** (3), **[upscli_sendline](https://linux.die.net/man/3/upscli_sendline)** (3), **[upscli_splitaddr](https://linux.die.net/man/3/upscli_splitaddr)** (3), **[upscli_ssl](https://linux.die.net/man/3/upscli_ssl)** (3), **[upscli_strerror](https://linux.die.net/man/3/upscli_strerror)** (3), **[upscli_upserror](https://linux.die.net/man/3/upscli_upserror)** (3)

## Referenced By

**[upscli_connect](https://linux.die.net/man/3/upscli_connect)** (3), **[upsclient](https://linux.die.net/man/3/upsclient)** (3)