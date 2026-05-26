---
title: "hostname(7): hostname resolution description - Linux man page"
source: "https://linux.die.net/man/7/hostname"
---

# hostname(7) - Linux man page

## Name

hostname - hostname resolution description

## Description

Hostnames are domains, where a domain is a hierarchical, dot-separated list of subdomains; for example, the machine monet, in the Berkeley subdomain of the EDU domain would be represented as "monet.Berkeley.EDU".

Hostnames are often used with network client and server programs, which must generally translate the name to an address for use. (This task is generally performed by either ***[getaddrinfo](https://linux.die.net/man/3/getaddrinfo)** (3)* or the obsolete ***[gethostbyname](https://linux.die.net/man/3/gethostbyname)** (3)* .) Hostnames are resolved by the Internet name resolver in the following fashion.

If the name consists of a single component, that is, contains no dot, and if the environment variable **HOSTALIASES** is set to the name of a file, that file is searched for any string matching the input hostname. The file should consist of lines made up of two white-space separated strings, the first of which is the hostname alias, and the second of which is the complete hostname to be substituted for that alias. If a case-insensitive match is found between the hostname to be resolved and the first field of a line in the file, the substituted name is looked up with no further processing.

If the input name ends with a trailing dot, the trailing dot is removed, and the remaining name is looked up with no further processing.

If the input name does not end with a trailing dot, it is looked up by searching through a list of domains until a match is found. The default search list includes first the local domain, then its parent domains with at least 2 name components (longest first). For example, in the domain CS.Berkeley.EDU, the name lithium.CChem will be checked first as lithium.CChem.CS.Berkeley.EDU and then as lithium.CChem.Berkeley.EDU. Lithium.CChem.EDU will not be tried, as there is only one component remaining from the local domain. The search path can be changed from the default by a system-wide configuration file (see ***[resolver](https://linux.die.net/man/5/resolver)** (5)* ).

## See Also

***[gethostbyname](https://linux.die.net/man/3/gethostbyname)** (3)* , ***[resolver](https://linux.die.net/man/5/resolver)** (5)* , ***[mailaddr](https://linux.die.net/man/7/mailaddr)** (7)* , ***[named](https://linux.die.net/man/8/named)** (8)*

## Referenced By

**[getaddrinfo_a](https://linux.die.net/man/3/getaddrinfo_a)** (3), **[getnameinfo](https://linux.die.net/man/3/getnameinfo)** (3), **[host.conf](https://linux.die.net/man/5/host.conf)** (5), **[hosts](https://linux.die.net/man/5/hosts)** (5), **[libbind-getaddrinfo](https://linux.die.net/man/3/libbind-getaddrinfo)** (3), **[libbind-gethostbyname](https://linux.die.net/man/3/libbind-gethostbyname)** (3), **[libbind-getipnodebyname](https://linux.die.net/man/3/libbind-getipnodebyname)** (3), **[libbind-getnameinfo](https://linux.die.net/man/3/libbind-getnameinfo)** (3), **[libbind-resolver](https://linux.die.net/man/3/libbind-resolver)** (3), **[libbind-resolver](https://linux.die.net/man/5/libbind-resolver)** (5), **[res_query](https://linux.die.net/man/3/res_query)** (3), **[sm-notify](https://linux.die.net/man/8/sm-notify)** (8)