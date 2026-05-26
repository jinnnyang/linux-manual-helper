---
title: "pppoe-server(8): user-space PPPoE server - Linux man pagetemutemu"
source: "https://linux.die.net/man/8/pppoe-server"
---

# pppoe-server(8) - Linux man page

## Name

pppoe-server - user-space PPPoE server

## Synopsis

**pppoe-server** [ *options* ]

## Description

**pppoe-server** is a user-space server for PPPoE (Point-to-Point Protocol over Ethernet) for Linux and other UNIX systems. **pppoe-server** works in concert with the **pppoe** client to respond to PPPoE discovery packets and set up PPPoE sessions.

## Options

'9wuvb$&56533>!=|vqc)!273794&4*'76455ptpf/%72;27?45!=wu}a($160016>7&bgipf+!3=04170:%9aihwc)!7277?606'9wuvb$&03134576*>bgipf+!3=062650%9szqa*'7631??13$?ebkpb$&031031;5*>bgipf+!3=25>14;%9aihwc)!7253:043'9efotm(&2056474=&>`dopb/%!=nehu`/!361>5109&>rwvf+!3=37>00:%95u"]" data-creative-load-listener=""> temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESENUiDVPapvi2sneokYFMuRU&pixel=true) ![https://img.kwcdn.com/product/open/61c5d3d98b674b10855179abf6ae0b97-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/61c5d3d98b674b10855179abf6ae0b97-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/efcf5c35-4b37-4c96-82a6-8ee27b493a8e.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/efcf5c35-4b37-4c96-82a6-8ee27b493a8e.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/d8b097fd-c24e-49ab-aad4-63a6ed71bee8.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/d8b097fd-c24e-49ab-aad4-63a6ed71bee8.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/6525a4526a1340038b8962f6a657e369-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/6525a4526a1340038b8962f6a657e369-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaSmTJKYzHGCEn-QjaNh4GfyOORUFLbfcL8RqeP95F4cXUG95vSmEhr75mI8LcfZKRzvFO5WLgzmy5eoW4NNzbZg-BrfrA)

**-F**

The **-F** option causes **pppoe-server** not to fork and become a daemon. The default is to fork and become a daemon.
**-I** *interface*
: The **-I** option specifies the Ethernet interface to use. Under Linux, it is typically *eth0* or *eth1* . The interface should be "up" before you start **pppoe-server** , but should *not* be configured to have an IP address. You can supply multiple **-I** options if you want the server to respond on more than one interface.

**-T** *timeout*
: This option is passed directly to **pppoe** ; see **[pppoe](https://linux.die.net/man/8/pppoe)** (8) for details. If you are using kernel-mode PPPoE, this option has *no effect* .

**-C** *ac_name*
: Specifies which name to report as the access concentrator name. If not supplied, the host name is used.

**-S** *name*
: Offer a service named *name* . Multiple **-S** options may be specified; each one causes the named service to be advertised in a Service-Name tag in the PADO frame. The first **-S** option specifies the default service, and is used if the PPPoE client requests a Service-Name of length zero.

**-m** *MSS*

This option is passed directly to **pppoe** ; see **[pppoe](https://linux.die.net/man/8/pppoe)** (8) for details. If you are using kernel-mode PPPoE, this option has *no effect* .

**-x** *n*

Limit the number of sessions per peer MAC address to *n* . If a given MAC address attempts to create more than *n* sessions, then its PADI and PADR packets are ignored. If you set *n* to 0 (the default), then no limit is imposed on the number of sessions per peer MAC address.

**-s**

This option is passed directly to **pppoe** ; see **[pppoe](https://linux.die.net/man/8/pppoe)** (8) for details. In addition, it causes **pppd** to be invoked with the *sync* option.

**-L** *ip*

Sets the local IP address. This is passed to spawned **pppd** processes. If not specified, the default is 10.0.0.1.

**-R** *ip*

Sets the starting remote IP address. As sessions are established, IP addresses are assigned starting from *ip* . **pppoe-server** automatically keeps track of the pool of addresses and passes a valid remote IP address to **pppd** . If not specified, a starting address of 10.67.15.1 is used.

**-N** *num*

Allows at most *num* concurrent PPPoE sessions. If not specified, the default is 64.
**-O** *fname*
: This option causes **pppoe-server** to tell **pppd** to use the option file *fname* instead of the default */etc/ppp/pppoe-server-options* .

**-p** *fname*
: 
  Reads the specified file *fname* which is a text file consisting of one IP address per line. These IP addresses will be assigned to clients. The number of sessions allowed will equal the number of addresses found in the file. The **-p** option overrides both **-R** and **-N** .
  
  In addition to containing IP addresses, the pool file can contain lines of the form:
: a.b.c.d-e
: which includes all IP addresses from a.b.c.d to a.b.c.e. For example, the line:
: 1.2.3.4-7
: is equivalent to:
: 
  1.2.3.4
  
  1.2.3.5
  
  1.2.3.6
  
  1.2.3.7

**-r**

Tells the PPPoE server to randomly permute session numbers. Instead of handing out sessions in order, the session numbers are assigned in an unpredictable order.

**-u**

Tells the server to invoke **pppd** with the *unit* option. Note that this option only works for **pppd** version 2.4.0 or newer.
**-o** *offset*
: Instead of numbering PPPoE sessions starting at 1, they will be numbered starting at *offset* +1. This allows you to run multiple servers on a given machine; just make sure that their session numbers do not overlap.

**-f disc:sess**
: The **-f** option sets the Ethernet frame types for PPPoE discovery and session frames. The types are specified as hexadecimal numbers separated by a colon. Standard PPPoE uses frame types 8863:8864. *You should not use this option* unless you are absolutely sure the peer you are dealing with uses non-standard frame types.

**-k**

The **-k** option tells the server to use kernel-mode PPPoE on Linux. This option is available only on Linux kernels 2.4.0 and later, and only if the server was built with kernel-mode support.

**-h**

The **-h** option prints a brief usage message and exits.

## Operation

**pppoe-server** listens for incoming PPPoE discovery packets. When a session is established, it spawns a **pppd** process. The following options are passed to **pppd** :

```
nodetach noaccomp nobsdcom nodeflate nopcomp novj novjccomp
default-asyncmap
```

In addition, the local and remote IP address are set based on the **-L** and **-R** options. The **pty** option is supplied along with a **pppoe** command to initiate the PPPoE session. Finally, additional **pppd** options can be placed in the file **/etc/ppp/pppoe-server-options** (which must exist, even if it is just empty!)

Note that **pppoe-server** is meant mainly for testing PPPoE clients. It is *not* a high-performance server meant for production use.

## Authors

**pppoe-server** was written by David F. Skoll <[dfs@roaringpenguin.com](mailto:dfs@roaringpenguin.com)>.

The **pppoe** home page is [http://www.roaringpenguin.com/pppoe/](http://www.roaringpenguin.com/pppoe/).

## See Also

**[pppoe-start](https://linux.die.net/man/8/pppoe-start)** (8), **[pppoe-stop](https://linux.die.net/man/8/pppoe-stop)** (8), **[pppoe-connect](https://linux.die.net/man/8/pppoe-connect)** (8), **[pppd](https://linux.die.net/man/8/pppd)** (8), **[pppoe.conf](https://linux.die.net/man/5/pppoe.conf)** (5), **[pppoe](https://linux.die.net/man/8/pppoe)** (8), **[pppoe-setup](https://linux.die.net/man/8/pppoe-setup)** (8), **[pppoe-status](https://linux.die.net/man/8/pppoe-status)** (8), **[pppoe-sniff](https://linux.die.net/man/8/pppoe-sniff)** (8), **[pppoe-relay](https://linux.die.net/man/8/pppoe-relay)** (8)

## Referenced By

**[adsl-connect](https://linux.die.net/man/8/adsl-connect)** (8), **[adsl-setup](https://linux.die.net/man/8/adsl-setup)** (8), **[adsl-start](https://linux.die.net/man/8/adsl-start)** (8), **[adsl-status](https://linux.die.net/man/8/adsl-status)** (8), **[adsl-stop](https://linux.die.net/man/8/adsl-stop)** (8) '9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESENUiDVPapvi2sneokYFMuRU&pixel=true) ![https://img.kwcdn.com/product/open/0feffb95a4384c599a1484f753eaf00f-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/0feffb95a4384c599a1484f753eaf00f-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/74f9a13e/ad5fcac9-28da-4673-8e52-8cb9ac499de9/3a9e167a67a3bd61ddeec03ff4fdf63a.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/74f9a13e/ad5fcac9-28da-4673-8e52-8cb9ac499de9/3a9e167a67a3bd61ddeec03ff4fdf63a.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/c160090cb29c4497860f7509f76bee4f-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/c160090cb29c4497860f7509f76bee4f-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/efcf5c35-4b37-4c96-82a6-8ee27b493a8e.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/efcf5c35-4b37-4c96-82a6-8ee27b493a8e.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaTlV5jEL0w9v3RfadAG5tS-54mCkskEOBnxrfXP5bcbaGpEy7PDCHtw9xsT3DOLc9ssYfP4_t0APV647G29HbCvrG-LZg)