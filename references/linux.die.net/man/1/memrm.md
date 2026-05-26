---
title: memrm(1) - Linux man page
source: "https://linux.die.net/man/1/memrm"
---

# memrm(1) - Linux man page

## Name

memrm - Remove a **key** (s) from a collection of memcached servers

## Synopsis

```
memrm [options] key key ...
```

## Description

**memrm** removes items, specified by key, from **[memcached](https://linux.die.net/man/1/memcached)** (1) servers.

You can specify servers via the **--servers** option or via the environment variable "MEMCACHED_SERVERS".

For a full list of operations run the tool with the **--help** option.

## Home

To find out more information please check: <[http://tangent.org/552/libmemcached.html](http://tangent.org/552/libmemcached.html)>

## Author

Brian Aker, <[brian@tangent.org](mailto:brian@tangent.org)>

Mark Atwood, <[mark@fallenpegasus.com](mailto:mark@fallenpegasus.com)>

## See Also

**[memcached](https://linux.die.net/man/1/memcached)** (1) **libmemcached** (3)