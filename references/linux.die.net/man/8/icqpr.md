---
title: "icqpr(8): ICQ proxy - Linux man page"
source: "https://linux.die.net/man/8/icqpr"
---

# icqpr(8) - Linux man page

## Name

**icqpr** - ICQ (AOL OSCAR) proxy

## Synopsis

**icqpr** [ **-d** ] *[* **-l** *[* **[** *@* **]** *logfile* **]]** *[* **-i** *internal_ip] [* **-e** *external_ip] local_port* remote_host remote_port

## Description

**icqpr** forwards ICQ connections from local to remote ICQ host. Most usual is **icqpr 5190 login.icq.com 5190**

## Options

**-I**
: Inetd mode. Standalone service only.

**-d**
: Daemonise. Detach service from console and run in the background.

**-t**
: Be silenT. Do not log start/stop/accept error records.

**-e**
: External address. IP address of interface proxy should initiate connections from. By default system will deside which address to use in accordance with routing table.

**-i**
: Internal address. IP address proxy accepts connections to. By default connection to any interface is accepted. It's usually unsafe.

**-l**
: Log. By default logging is to stdout. If *logfile* is specified logging is to file. Under Unix, if ' *@* ' preceeds *logfile* , syslog is used for logging.

## Arguments

*local_port*
: - port icqpr accepts connection

*remote_host*
: - IP address of the host connection is forwarded to

*remote_port*
: - remote port connection is forwarded to

## Clients

You can use any ICQ/AOL client where server address configuration is supported or spoof login server name (e.g. login.icq.com) with IP address of proxy server via DNS record or hosts file. Use *internal_ip* and *local_port* as a destination in client application. Connection is forwarded to *remote_host* : *remote_port*

## Bugs

Report all bugs to **[3proxy@security.nnov.ru](mailto:3proxy@security.nnov.ru)**

## See Also

**[3proxy](https://linux.die.net/man/8/3proxy)** (8), ***[proxy](https://linux.die.net/man/8/proxy)** (8)* , ***[ftppr](https://linux.die.net/man/8/ftppr)** (8)* , ***[socks](https://linux.die.net/man/8/socks)** (8)* , ***[pop3p](https://linux.die.net/man/8/pop3p)** (8)* , ***[udppm](https://linux.die.net/man/8/udppm)** (8)* , ***[syslogd](https://linux.die.net/man/8/syslogd)** (8)* ,  
[http://3proxy.ru/](http://3proxy.ru/)

## Authors

3proxy is designed by 3APA3A ( *[3APA3A@security.nnov.ru](mailto:3APA3A@security.nnov.ru)* ), Vladimir Dubrovin ( *[vlad@sandy.ru](mailto:vlad@sandy.ru)* )