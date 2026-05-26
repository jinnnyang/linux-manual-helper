---
title: "kannel(8): Parts of Kannel, WAP and SMS gateway - Linux man page"
source: "https://linux.die.net/man/8/kannel"
---

# kannel(8) - Linux man page

## Name

bearerbox, wapbox, smsbox - Parts of Kannel, the WAP and SMS gateway

## Synopsis

**bearerbox** [ *options* ... *] [* conffile *]*

**wapbox** [ *options* ... *] [* conffile *]*

**smsbox** [ *options* ... *] [* conffile *]*

## Description

*Kannel* is an WAP and SMS gateway. WAP is short for Wireless Application Protocol, and is used to implement hypertext based services on mobile phones. SMS is short for Short Message Service, and is used to send and recive short (up to 160 characters) text messages with mobile phones. SMS can also be used to implement simple text based services on mobile phones.

Kannel consists of three programs, usually run as daemons: **bearerbox** , **wapbox** , and **smsbox** . They implement the connection to the phone (SMS or UDP), the WAP protocol stack, and the SMS based services, respectively.

For more information, see ***[http://www.kannel.org](http://www.kannel.org/)*** or **file://usr/doc/kannel/** .

## See Also

***[run_kannel_box](https://linux.die.net/man/8/run_kannel_box)** (8)* , ***[seewbmp](https://linux.die.net/man/1/seewbmp)** (1)* .

## Referenced By

**[mtbatch](https://linux.die.net/man/1/mtbatch)** (1), **[wmlsc](https://linux.die.net/man/1/wmlsc)** (1), **[wmlsdasm](https://linux.die.net/man/1/wmlsdasm)** (1)