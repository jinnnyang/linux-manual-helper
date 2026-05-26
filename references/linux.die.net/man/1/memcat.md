---
title: "memcat(1): Copy set of keys to stdout - Linux man page"
source: "https://linux.die.net/man/1/memcat"
---

# memcat(1) - Linux man page

## Name

memcat - Copy a set of keys to stdout

## Synopsis

```
memcat [options] key key ...
```

## Description

**memcat** outputs to stdout the value a single or mutiple set of keys stored in a **[memcached](https://linux.die.net/man/1/memcached)** (1) server.

It is similar to the standard UNIX **[cat](https://linux.die.net/man/1/cat)** (1) utility.

You can specify servers via the **--servers** option or via the environment variable "MEMCACHED_SERVERS".

For a full list of operations run the tool with the **--help** option.

## Home

To find out more information please check: <[http://tangent.org/552/libmemcached.html](http://tangent.org/552/libmemcached.html)>

## Author

Brian Aker, <[brian@tangent.org](mailto:brian@tangent.org)>

Mark Atwood <[mark@fallenpegasus.com](mailto:mark@fallenpegasus.com)>

## See Also

**[memcached](https://linux.die.net/man/1/memcached)** (1) **libmemcached** (3)