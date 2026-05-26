---
title: ares_free_data(3) - Linux man page
source: "https://linux.die.net/man/3/ares_free_data"
---

# ares_free_data(3) - Linux man page

## Name

ares_free_data - Free data allocated by several c-ares functions

## Synopsis

```
#include <ares.h>void ares_free_data(void *dataptr)
cc file.c -lcares
```

## Description

The *****ares_free_data** (3)*** function frees one or more data structures allocated and returned by several c-ares functions. Specifically the data returned by the following list of functions must be deallocated using this function.

*****ares_get_servers** (3)***
: When used to free the data returned by ***ares_get_servers** (3)* this will free the whole linked list of ares_addr_node structures returned by ***ares_get_servers** (3)* .

*****[ares_parse_srv_reply](https://linux.die.net/man/3/ares_parse_srv_reply)** (3)***
: When used to free the data returned by ***[ares_parse_srv_reply](https://linux.die.net/man/3/ares_parse_srv_reply)** (3)* this will free the whole linked list of ares_srv_reply structures returned by ***[ares_parse_srv_reply](https://linux.die.net/man/3/ares_parse_srv_reply)** (3)* , along with any additional storage associated with those structures.

*****[ares_parse_txt_reply](https://linux.die.net/man/3/ares_parse_txt_reply)** (3)***
: When used to free the data returned by ***[ares_parse_txt_reply](https://linux.die.net/man/3/ares_parse_txt_reply)** (3)* this will free the whole linked list of ares_txt_reply structures returned by ***[ares_parse_txt_reply](https://linux.die.net/man/3/ares_parse_txt_reply)** (3)* , along with any additional storage associated with those structures.

## Return Value

The ares_free_data() function does not return a value.

## Availability

This function was first introduced in c-ares version 1.7.0.

## See Also

*****ares_get_servers** (3)*** **,** *****[ares_parse_srv_reply](https://linux.die.net/man/3/ares_parse_srv_reply)** (3)*** **,** *****[ares_parse_txt_reply](https://linux.die.net/man/3/ares_parse_txt_reply)** (3)***

## Author

Yang Tse

Copyright 1998 by the Massachusetts Institute of Technology.  
Copyright © 2004-2010 by Daniel Stenberg.