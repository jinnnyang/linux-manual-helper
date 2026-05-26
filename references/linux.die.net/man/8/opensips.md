---
title: opensips(8) - Linux man pagetemu
source: "https://linux.die.net/man/8/opensips"
---

# opensips(8) - Linux man page

## Name

opensips - flexible and roboust SIP (RFC3261, RFC3263) server for Voice over IP (VoIP)

## Synopsis

'9wuvb$&56533>!=|vqc)!273794&4*'76455ptpf/%72;27?45!=wu}a($160016>7&bgipf+!3=04170:%9aihwc)!7277?606'9wuvb$&03134576*>bgipf+!3=062650%9szqa*'7631??13$?ebkpb$&031031;5*>bgipf+!3=25>14;%9aihwc)!7253:043'9efotm(&2056474=&>`dopb/%!=nehu`/!361>5109&>rwvf+!3=37>00:%95u"]" data-creative-load-listener=""> temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEJL4Yqv6S8eg6AoUiYAKP2c&pixel=true) ![https://img.kwcdn.com/product/open/0dba79443be04f109bd6fb2128ce4a7c-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/0dba79443be04f109bd6fb2128ce4a7c-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/182de8ad-9a84-4667-b31b-326063c902d3.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/182de8ad-9a84-4667-b31b-326063c902d3.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/3fb93b6d-4bfe-4314-b9ae-1fe545f69151.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/3fb93b6d-4bfe-4314-b9ae-1fe545f69151.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/6861dde8-c473-4a54-a17a-592e4f9f9318.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/6861dde8-c473-4a54-a17a-592e4f9f9318.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)

**opensips** [ **-hcCrRvdDEVT** ] [ **-f** *config-file* ] [ **-l** *address* ] [ **-n** *processes-no* ] [ **-N** *tcp processes-no* ] [ **-b** *max_rcv_buf_size* ] [ **-m** *shared_mem_size* ] [ **-w** *working-dir* ] [ **-W** *method* ] [ **-t** *chroot-dir* ] [ **-u** *uid* ] [ **-g** *gid* ] [ **-P** *pid-file* ] [ **-i** *fifo-path* ] [ **-x** *socket-path* ]

## Description

**OpenSIPS** is a SIP-based VoIP server running on most Unix-like operating systems. It supports UDP, TCP and TLS transport layers. Among its features:

*

SIP Proxy Server, SIP Registrar Server, SIP Redirect Server, SIP Location Server, SIP Application Server

*

Call Processing Language (RFC3880)

*

ENUM support

*

server side NAT traversal

*

load balancing

*

AAA with database (MySQL, Postgres, Unixodbc) or RADIUS backend

*

audio, video, instant messaging and pressence

## Options

**-h**

Displays a short usage description, including all available options.

**-c**

Checks the config file and displays the aliases and listen interface list.

**-C**

Similar to -c but in addition checks the flags of exported functions from included route blocks.

**-r**

Uses dns to check if it is necessary to add a "received=" field to a via.

**-R**

Same as **-r** but uses reverse dns.

**-v**

Turns on via host checking when forwarding replies.

**-d**

Turns on debugging, multiple **-d** increase the debug level.

**-D**

Runs opensips in the foreground (it doesn't fork into daemon mode).

**-E**

Sends all the log messages to stderr.

**-T**

Disables TCP support.

**-V**

Displays the version number.
**-f** *config-file*
: Reads the configuration from **config-file** (default */usr/etc/opensips/opensips.cfg* ).

**-l** *address*

Listens on the specified address/interface. Multiple **-l** mean listening on multiple addresses. The address format is [proto:]address[:port], where proto = udp|tcp and address = host|ip_address|interface_name. Example: -l localhost, -l udp:127.0.0.1:5080, -l eth0:5062. The default behaviour is to listen on all the ipv4 interfaces.
**-n** *processes-no*
: Specifies the number of children processes forked per interface (default 8).

**-N** *tcp processes-no*
: Specifies the number of children processes forked to handle tcp incoming connections (by default is equal to **-n** ).

**-b** *max_rcv_buf_size*
: Maximum receive buffer size which will not be exceeded by the auto-probing procedure even if the OS allows.

**-m** *shared_mem_size*
: Size of the shared memory which will be allocated (in Megabytes).

**-w** *working-dir*
: Specifies the working directory. In the very improbable event that **opensips** will crash, the core file will be generated here.

**-W** *method*

Specify poll method.
**-t** *chroot-dir*
: Forces **opensips** to chroot after reading the config file.

**-u** *uid*

Changes the user id under which **opensips** runs.

**-g** *gid*

Changes the group id under which **opensips** runs.

**-P** *pid-file*

Creates a file containing the pid of the main **opensips** process.
**-i** *fifo-path*
: Creates a fifo, usefull for monitoring **opensips** status.

**-x** *socket-path*
: Creates a unix socket, usefull for monitoring **opensips** status ( same as **-i** *fifo-path* but using instead unix sockets).

## Files

**/usr/sbin/opensips  
/usr/etc/opensips/opensips.cfg  
/usr/lib64/opensips/modules***

## Authors

see **/usr/share/doc/opensips/AUTHORS**

## See Also

****[opensips.cfg](https://linux.die.net/man/5/opensips.cfg)** (5)**

Full documentation on opensips is available at [http://www.opensips.org/](http://www.opensips.org/).

Project tracker and SVN [http://sourceforge.net/projects/opensips/](http://sourceforge.net/projects/opensips/).

Mailing lists:

```
users@lists.opensips.org - opensips user community
devel@lists.opensips.org - opensips development, new features and unstable version
```

## Referenced By

**[opensipsctl](https://linux.die.net/man/8/opensipsctl)** (8), **[opensipsunix](https://linux.die.net/man/8/opensipsunix)** (8)