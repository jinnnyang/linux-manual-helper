---
title: gensslcert(1) - Linux man page
source: "https://linux.die.net/man/1/gensslcert"
---

# gensslcert(1) - Linux man page

## Name

genSslCert - Generate SSL certificates for Small-Footprint CIM Broker (sfcb)

## Synopsis

**genSslCert**

## Description

Script to generate the server.pem and client.pem SSL certificate files to enable the Small-Footprint CIM Broker to handle *https* requests from CIM clients.

## Files

*/usr/share/sfcb/genSslCert.sh*
: The genSslCert script.

*/etc/sfcb/server.pem*
: The server certificate file.

*/etc/sfcb/client.pem*
: The client certificate file.

## Prerequisites

Requires OpenSSL package to be installed.

## Author

Adrian Schuur <[schuur@de.ibm.com](mailto:schuur@de.ibm.com)>

## Bugs

The SBLIM project maintains a mailing list to which you should direct all questions regarding sfcb, sfcc, wbemcli, or any of the SBLIM providers. To subscribe to this mailing list visit

[http://lists.sourceforge.net/lists/listinfo/sblim-issues](http://lists.sourceforge.net/lists/listinfo/sblim-issues)

The SBLIM Project Bug tracking page can be found at

[http://sourceforge.net/tracker/?group_id=128809&atid=712784](http://sourceforge.net/tracker/?group_id=128809&atid=712784)

## Copyright

(C) Copyright IBM Corp. 2004, 2005

## Availability

The Small-Footprint CIM Broker (sfcb) is a part of the SBLIM project. The most recent version is available on the web at

[http://sblim.sourceforge.net/](http://sblim.sourceforge.net/)

## See Also

***[sfcbd](https://linux.die.net/man/1/sfcbd)** (1)*