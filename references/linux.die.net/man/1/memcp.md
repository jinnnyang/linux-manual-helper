---
title: memcp(1) - Linux man page
source: "https://linux.die.net/man/1/memcp"
---

# memcp(1) - Linux man page

## Name

memcp - Copies files to a collection of memcached servers

## Synopsis

```
memcp [options] file file <servers>
```

## Description

**memcp** copies one or more files into **[memcached](https://linux.die.net/man/1/memcached)** (1) servers. It is similar to the standard UNIX **[cp](https://linux.die.net/man/1/cp)** (1) command.

The key names will be the names of the files, without any directory path part.

You can specify servers via the **--servers** option or via the environment variable "MEMCACHED_SERVERS". If you specify neither of these, the final value in the command line list is the name of a **server** (s).

For a full list of operations run the tool with the **--help** option.

## Home

To find out more information please check: <[http://tangent.org/552/libmemcached.html](http://tangent.org/552/libmemcached.html)>

## Author

Brian Aker, <[brian@tangent.org](mailto:brian@tangent.org)>

Mark Atwood, <[mark@fallenpegasus.com](mailto:mark@fallenpegasus.com)>

## See Also

**[memcached](https://linux.die.net/man/1/memcached)** (1) **libmemcached** (3)