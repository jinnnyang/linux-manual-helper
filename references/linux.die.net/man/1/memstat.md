---
title: memstat(1) - Linux man page
source: "https://linux.die.net/man/1/memstat"
---

# memstat(1) - Linux man page

## Name

memstat - Display the operating status of a single or group of memcached servers

## Synopsis

```
memstat [options]
```

## Description

**memstat** dumps the state of **[memcached](https://linux.die.net/man/1/memcached)** (1) servers. It displays all data to stdout.

You can specify servers via the **--servers** option or via the environment variable "MEMCACHED_SERVERS".

For a full list of operations run the tool with the **--help** option.

## Home

To find out more information please check: <[http://tangent.org/552/libmemcached.html](http://tangent.org/552/libmemcached.html)>

## Author

Brian Aker, <[brian@tangent.org](mailto:brian@tangent.org)>

Mark Atwood, <[mark@fallenpegasus.com](mailto:mark@fallenpegasus.com)>

## See Also

**[memcached](https://linux.die.net/man/1/memcached)** (1) **libmemcached** (3)