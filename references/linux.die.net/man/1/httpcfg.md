---
title: httpcfg(1) - Linux man page
source: "https://linux.die.net/man/1/httpcfg"
---

# httpcfg(1) - Linux man page

## Name

*httpcfg* - Mono Certificate Management for HttpListener

## Synopsis

***httpcfg*** **[options] certificate**

## Description

This tool is used to manage the certificates used by the HttpListener embeddable server class when the HttpListener is configured as an HTTPS server instead of an HTTP server.

You must select one of the possible actions: add, delete or list.

When adding a certificate (-add), you must provide the following information: a certificate (with the -cert flag) a Private Key file (with the -pvk argument, the filename is typically "key") and a port number (with the -port flag).

When deleting a certificate (-del or -delete) you need to provide the port number.

## Parameters

*-add*
: Adds a new certificate/private key combination for being used at a given port by the HttpListener API.

*-del,* "-delete"
: Deletes the certificates associated for the port specified (must be specified separatedly).

*-list*
: List all known certificates.

*-port PORT*
: Specifies the port to add certificates to, or remove certificates from.

*-pvk FILE*
: Specifies the Private Key file.

*-cert CERT*
: Specifies the certificate file to use.

## Examples

```
httpcfg -add -port 8081 -pvk myfile.pvk -cert MyCert
```

For more details on creating the certificate file and the private key, see the following web page:

[http://www.mono-project.com/UsingClientCertificatesWithXSP](http://www.mono-project.com/UsingClientCertificatesWithXSP)

## Files

The certificates are stored in the ~/.mono/ *httplistener* directory

## Author

***httpcfg*** was written by Gonzalo Paniagua.

## Copyright

Copyright © 2006 Novell.

## Mailing Lists

Visit [http://lists.ximian.com/mailman/listinfo/mono-devel-list](http://lists.ximian.com/mailman/listinfo/mono-devel-list) for details.

## Web Site

Visit [http://www.mono-project.com](http://www.mono-project.com/) for details

## See Also

*****[makecert](https://linux.die.net/man/1/makecert)** (1)*** **, ***[signcode](https://linux.die.net/man/1/signcode)** (1)* , ***[cert2spc](https://linux.die.net/man/1/cert2spc)** (1)***

The private key format:

```
http://www.drh-consultancy.demon.co.uk/pvk.html
```