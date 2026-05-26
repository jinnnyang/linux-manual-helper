---
title: "services(5): Internet network services list - Linux man page"
source: "https://linux.die.net/man/5/services"
---

# services(5) - Linux man page

## Name

services - Internet network services list

## Description

**services** is a plain ASCII file providing a mapping between human-friendly textual names for internet services, and their underlying assigned port numbers and protocol types. Every networking program should look into this file to get the port number (and protocol) for its service. The C library routines ***[getservent](https://linux.die.net/man/3/getservent)** (3)* , ***[getservbyname](https://linux.die.net/man/3/getservbyname)** (3)* , ***[getservbyport](https://linux.die.net/man/3/getservbyport)** (3)* , ***[setservent](https://linux.die.net/man/3/setservent)** (3)* , and ***[endservent](https://linux.die.net/man/3/endservent)** (3)* support querying this file from programs.

Port numbers are assigned by the IANA (Internet Assigned Numbers Authority), and their current policy is to assign both TCP and UDP protocols when assigning a port number. Therefore, most entries will have two entries, even for TCP-only services.

Port numbers below 1024 (so-called "low numbered" ports) can only be bound to by root (see ***[bind](https://linux.die.net/man/2/bind)** (2)* , ***[tcp](https://linux.die.net/man/7/tcp)** (7)* , and ***[udp](https://linux.die.net/man/7/udp)** (7)* ). This is so clients connecting to low numbered ports can trust that the service running on the port is the standard implementation, and not a rogue service run by a user of the machine. Well-known port numbers specified by the IANA are normally located in this root-only space.

The presence of an entry for a service in the **services** file does not necessarily mean that the service is currently running on the machine. See ***inetd.conf** (5)* for the configuration of Internet services offered. Note that not all networking services are started by ***inetd** (8)* , and so won't appear in ***inetd.conf** (5)* . In particular, news (NNTP) and mail (SMTP) servers are often initialized from the system boot scripts.

The location of the **services** file is defined by **_PATH_SERVICES** in *<[netdb.h](https://linux.die.net/include/netdb.h)>* . This is usually set to */etc/services* .

Each line describes one service, and is of the form:

*service-name port **/ *protocol**** [ *aliases ...* ]
where:
*service-name*
: is the friendly name the service is known by and looked up under. It is case sensitive. Often, the client program is named after the *service-name* .

*port*
: is the port number (in decimal) to use for this service.

*protocol*
: is the type of protocol to be used. This field should match an entry in the ***[protocols](https://linux.die.net/man/5/protocols)** (5)* file. Typical values include **tcp** and **udp** .

*aliases*
: is an optional space or tab separated list of other names for this service. Again, the names are case sensitive.

Either spaces or tabs may be used to separate the fields.

Comments are started by the hash sign (#) and continue until the end of the line. Blank lines are skipped.

The *service-name* should begin in the first column of the file, since leading spaces are not stripped. *service-names* can be any printable characters excluding space and tab. However, a conservative choice of characters should be used to minimize compatibility problems. E.g., a-z, 0-9, and hyphen (-) would seem a sensible choice.

Lines not matching this format should not be present in the file. (Currently, they are silently skipped by ***[getservent](https://linux.die.net/man/3/getservent)** (3)* , ***[getservbyname](https://linux.die.net/man/3/getservbyname)** (3)* , and ***[getservbyport](https://linux.die.net/man/3/getservbyport)** (3)* . However, this behavior should not be relied on.)

This file might be distributed over a network using a network-wide naming service like Yellow Pages/NIS or BIND/Hesiod.

A sample **services** file might look like this:

> ```
> netstat         15/tcp
> qotd            17/tcp          quote
> msp             18/tcp          # message send protocol
> msp             18/udp          # message send protocol
> chargen         19/tcp          ttytst source
> chargen         19/udp          ttytst source
> ftp             21/tcp
> # 22 - unassigned
> telnet          23/tcp
> ```

## Files

*/etc/services*
: The Internet network services list

*<[netdb.h](https://linux.die.net/include/netdb.h)>*
: Definition of **_PATH_SERVICES**

## See Also

***[listen](https://linux.die.net/man/2/listen)** (2)* , ***[endservent](https://linux.die.net/man/3/endservent)** (3)* , ***[getservbyname](https://linux.die.net/man/3/getservbyname)** (3)* , ***[getservbyport](https://linux.die.net/man/3/getservbyport)** (3)* , ***[getservent](https://linux.die.net/man/3/getservent)** (3)* , ***[setservent](https://linux.die.net/man/3/setservent)** (3)* , ***inetd.conf** (5)* , ***[protocols](https://linux.die.net/man/5/protocols)** (5)* , ***inetd** (8)*

Assigned Numbers RFC, most recently RFC 1700, (AKA STD0002).

## Referenced By

**[dsniff](https://linux.die.net/man/8/dsniff)** (8), **[ftpd](https://linux.die.net/man/8/ftpd)** (8), **[getaddrinfo](https://linux.die.net/man/3/getaddrinfo)** (3), **[getnameinfo](https://linux.die.net/man/3/getnameinfo)** (3), **[getservbyname_r](https://linux.die.net/man/3/getservbyname_r)** (3), **[gftp](https://linux.die.net/man/1/gftp)** (1), **[ipopd](https://linux.die.net/man/8/ipopd)** (8), **[libbind-getaddrinfo](https://linux.die.net/man/3/libbind-getaddrinfo)** (3), **[libbind-getnameinfo](https://linux.die.net/man/3/libbind-getnameinfo)** (3), **[libbind-irs.conf](https://linux.die.net/man/5/libbind-irs.conf)** (5), **[libxradius](https://linux.die.net/man/3/libxradius)** (3), **[rexecd](https://linux.die.net/man/8/rexecd)** (8), **[rlogind](https://linux.die.net/man/8/rlogind)** (8), **[rpc.rquotad](https://linux.die.net/man/8/rpc.rquotad)** (8), **[rshd](https://linux.die.net/man/8/rshd)** (8), **[rsyslogd](https://linux.die.net/man/8/rsyslogd)** (8), **[rwhod](https://linux.die.net/man/8/rwhod)** (8), **[shorewall-accounting](https://linux.die.net/man/5/shorewall-accounting)** (5), **[shorewall-blacklist](https://linux.die.net/man/5/shorewall-blacklist)** (5), **[shorewall-masq](https://linux.die.net/man/5/shorewall-masq)** (5), **[shorewall-netmap](https://linux.die.net/man/5/shorewall-netmap)** (5), **[shorewall-rules](https://linux.die.net/man/5/shorewall-rules)** (5), **[shorewall-secmarks](https://linux.die.net/man/5/shorewall-secmarks)** (5), **[shorewall-tcfilters](https://linux.die.net/man/5/shorewall-tcfilters)** (5), **[shorewall-tcrules](https://linux.die.net/man/5/shorewall-tcrules)** (5), **[shorewall6-accounting](https://linux.die.net/man/5/shorewall6-accounting)** (5), **[shorewall6-blacklist](https://linux.die.net/man/5/shorewall6-blacklist)** (5), **[shorewall6-netmap](https://linux.die.net/man/5/shorewall6-netmap)** (5), **[shorewall6-rules](https://linux.die.net/man/5/shorewall6-rules)** (5), **[shorewall6-secmarks](https://linux.die.net/man/5/shorewall6-secmarks)** (5), **[shorewall6-tcfilters](https://linux.die.net/man/5/shorewall6-tcfilters)** (5), **[shorewall6-tcrules](https://linux.die.net/man/5/shorewall6-tcrules)** (5), **[snmpnetstat](https://linux.die.net/man/1/snmpnetstat)** (1), **[sserver](https://linux.die.net/man/8/sserver)** (8), **[syslogd](https://linux.die.net/man/8/syslogd)** (8), **[telnetd](https://linux.die.net/man/8/telnetd)** (8), **[tnftp](https://linux.die.net/man/1/tnftp)** (1)