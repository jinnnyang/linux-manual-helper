---
title: "memflush(1): Reset server/list of servers - Linux man page"
source: "https://linux.die.net/man/1/memflush"
---

# memflush(1) - Linux man page

## Name

memflush - Reset a server or list of servers

## Synopsis

```
memflush [options]
```

## Description

**memflush** resets the contents of **[memcached](https://linux.die.net/man/1/memcached)** (1) servers. This means all data in these servers will be deleted.

You can specify servers via the **--servers** option or via the environment variable "MEMCACHED_SERVERS".

For a full list of operations run the tool with the **--help** option.

## Home

To find out more information please check: <[http://tangent.org/552/libmemcached.html](http://tangent.org/552/libmemcached.html)>

## Author

Brian Aker, <[brian@tangent.org](mailto:brian@tangent.org)>

Mark Atwood <[mark@fallenpegasus.com](mailto:mark@fallenpegasus.com)>

## See Also

**[memcached](https://linux.die.net/man/1/memcached)** (1) **libmemcached** (3)