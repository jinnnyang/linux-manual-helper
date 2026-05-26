---
title: ares_free_hostent(3) - Linux man page
source: "https://linux.die.net/man/3/ares_free_hostent"
---

# ares_free_hostent(3) - Linux man page

## Name

ares_free_hostent - Free host structure allocated by ares functions

## Synopsis

```
#include <ares.h>void ares_free_hostent(struct hostent *host)
```

## Description

The *ares_free_hostent* function frees a **struct hostent** allocated by one of the functions ***[ares_parse_a_reply](https://linux.die.net/man/3/ares_parse_a_reply)** (3)* , ***[ares_parse_aaaa_reply](https://linux.die.net/man/3/ares_parse_aaaa_reply)** (3)* , or ***[ares_parse_ptr_reply](https://linux.die.net/man/3/ares_parse_ptr_reply)** (3)* .

## Notes

It is not necessary (and is not correct) to free the host structure passed to the callback functions for ***[ares_gethostbyname](https://linux.die.net/man/3/ares_gethostbyname)** (3)* or ***[ares_gethostbyaddr](https://linux.die.net/man/3/ares_gethostbyaddr)** (3)* . c-ares will automatically free such host structures when the callback returns.

## See Also

***[ares_parse_a_reply](https://linux.die.net/man/3/ares_parse_a_reply)** (3)* , ***[ares_parse_aaaa_reply](https://linux.die.net/man/3/ares_parse_aaaa_reply)** (3)* , ***[ares_parse_ptr_reply](https://linux.die.net/man/3/ares_parse_ptr_reply)** (3)* , ***[ares_parse_ns_reply](https://linux.die.net/man/3/ares_parse_ns_reply)** (3)*

## Author

Greg Hudson, MIT Information Systems  
Copyright 1998 by the Massachusetts Institute of Technology.

## Referenced By

**[ares_gethostbyname_file](https://linux.die.net/man/3/ares_gethostbyname_file)** (3)