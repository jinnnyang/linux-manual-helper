---
title: "addrinfo(1): perform DNS lookups from scripts - Linux man page"
source: "https://linux.die.net/man/1/addrinfo"
---

# addrinfo(1) - Linux man page

## Name

addrinfo, nameinfo - perform DNS lookups from scripts

## Synopsis

**addrinfo** [ **-46mnr** ] [ **HOSTNAMES** ] **nameinfo** [ **-46n** ] [ **HOSTNAMES** ]

## Descripton

Write addresses or canonical hostname of specified names to the standard output. If no names are specified via the command line, they are read from the standard input.

## Options

**-4** or **--ipv4**

: Only try to perform IPv4 lookups.

**-4** or **--ipv4**
: Only try to perform IPv6 lookups.

**-h** or **--help**
: Display some help and exit.

**-m** or **--multiple**
: Normally, if a name yields multiple results, only the first one is printed. With this optional parameter, all results will be printed on a single line, separated by spaces.

**-n** or **--numeric**
: Prevent forward hostname lookup. This ensures that the input names are numeric addresses, which do not need to be looked up. Typically used along with the --reverse option to convert numerical addresses to canonical hostnames.

**-r** or **--reverse**
: Perform a reverse DNS lookup (enabled implicitly with **addrinfo** ). **addrinfo** prints numerical resolved addresses by default instead.

**--version**
: Display program version and license and exit.

## See Also

**[host](https://linux.die.net/man/1/host)** (1), **[getaddrinfo](https://linux.die.net/man/3/getaddrinfo)** (3), **[getnameinfo](https://linux.die.net/man/3/getnameinfo)** (3), **[resolv.conf](https://linux.die.net/man/5/resolv.conf)** (5)

## Author

Rémi Denis-Courmont <rdenis at simphalempin.com>

$Id: addrinfo.1 295 2006-09-13 18:17:36Z remi $