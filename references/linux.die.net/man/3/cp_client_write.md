---
title: "cp_client_write(3): from tcp connection - Linux man page"
source: "https://linux.die.net/man/3/cp_client_write"
---

# cp_client_write(3) - Linux man page

## Name

cp_client_write, cp_client_write_string - write from a tcp connection

## Synopsis

#include <cprops/client.h>

**int cp_client_write(cp_client *** *client* **, char *** *buf* **, int** *len* **);**

**int cp_client_write_string(cp_client *** *client* **, cp_string *** *str* **);**

## Description

**cp_client_write** attempts to write *len* bytes to the connection associated with the cp_client *client* from the buffer *buf* . **cp_client_write_string** attempts to write the cp_string *str* to the client.

## Return Value

the number of bytes successfully written on success or -1 on error.

## See Also

***[cp_client_read](https://linux.die.net/man/3/cp_client_read)** (3)*

## Referenced By

**[cp_client](https://linux.die.net/man/3/cp_client)** (3)