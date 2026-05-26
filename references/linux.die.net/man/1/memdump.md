---
title: "memdump(1): Dump list of keys from server - Linux man page"
source: "https://linux.die.net/man/1/memdump"
---

# memdump(1) - Linux man page

## Name

memdump - Dump a list of keys from a server.

## Synopsis

```
memdump [options]
```

## Description

**memdump** currently dumps a list of "keys" from all servers that it is told to fetch from. Because memcached does not guarentee to provide all keys it is not possible to get a complete "dump".

For a full list of operations run the tool with the **--help** option.

## Home

To find out more information please check: <[http://tangent.org/552/libmemcached.html](http://tangent.org/552/libmemcached.html)>

## Author

Brian Aker, <[brian@tangent.org](mailto:brian@tangent.org)>

## See Also

**[memcached](https://linux.die.net/man/1/memcached)** (1) **libmemcached** (3)