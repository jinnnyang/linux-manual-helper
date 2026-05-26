---
title: "iked(8): Internet Key Exchange Daemon - Linux man page"
source: "https://linux.die.net/man/8/iked"
---

# iked(8) - Linux man page

## Name

**iked** - Internet Key Exchange Daemon

## Synopsis

**iked** [ **-f** *cfgfile* ] [ **-l** *logfile* ] [ **-d** *level* ] [ **-F** ]

## Description

The **iked** program communicates using the IKE protocol ( RFC 2409 ) to provide automatic keying for an IPsec capable host. The daemon communicates with the host os via PF_KEY ( RFC 2367 ) to obtain the local policy configuration and to receive key aquisition requests. The daemon is also capable of acting as a client or client gateway and can create appropriate IPsec policy entries on bahalf of the host or peer to faclilitate remote access IPsec VPN connectivity. For more informaiton, please see the **[ikea](https://linux.die.net/man/1/ikea)** (1) and **[ikec](https://linux.die.net/man/1/ikec)** (1) man pages.

The options are as follows:

```
-f   cfgfile
```

: 
  Specify an alternate configuration file.
  
  **-l** *logfile*  
  Specify a log output file.
  
  **-d** *level* ' Specify debug output level between 0-6.
  
  **-p** *pidfile*  
  Spefify a process id file.
  
  **-F** ' Run the program as a foreground application.
  
  ## Return Values

The command exits with 0 on success, and non-zero on errors.

## Files

The default configuration file is */usr/local/etc/iked.conf*

## See Also

**[ikea](https://linux.die.net/man/1/ikea)** (1), **[ikec](https://linux.die.net/man/1/ikec)** (1), **ipsec** (4), **[iked.conf](https://linux.die.net/man/5/iked.conf)** (5), **[setkey](https://linux.die.net/man/8/setkey)** (8)

## History

The **iked** program was written by Matthew Grooms ( [mgrooms@shrew.net](mailto:mgrooms@shrew.net) ) as part of the Shrew Soft ( [http://www.shrew.net](http://www.shrew.net/) ) family of IPsec products.

BSD Febuary 2, 2007 BSD

## Referenced By

**[racoon2-pskgen](https://linux.die.net/man/8/racoon2-pskgen)** (8), **[racoon2-spmd](https://linux.die.net/man/8/racoon2-spmd)** (8)