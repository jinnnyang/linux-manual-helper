---
title: memslap(1) - Linux man page
source: "https://linux.die.net/man/1/memslap"
---

# memslap(1) - Linux man page

## Name

memslap - Load testing and benchmarking tool for memcached

## Synopsis

```
memslap [options]
```

## Description

**memslap** is a load generation and benchmark tool for **[memcached](https://linux.die.net/man/1/memcached)** (1) servers. It simulates loads on memcached server clusters.

You can specify servers via the **--servers** option or via the environment variable "MEMCACHED_SERVERS".

For a full list of operations run the tool with the **--help** option.

## Home

To find out more information please check: <[http://tangent.org/552/libmemcached.html](http://tangent.org/552/libmemcached.html)>

## Author

Brian Aker, <[brian@tangent.org](mailto:brian@tangent.org)>

## See Also

**[memcached](https://linux.die.net/man/1/memcached)** (1) **libmemcached** (3)