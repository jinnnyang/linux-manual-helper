---
title: "openvas-mkcert(8): Creates scanner certificate - Linux man page"
source: "https://linux.die.net/man/8/openvas-mkcert"
---

# openvas-mkcert(8) - Linux man page

## Name

openvas-mkcert - Creates a scanner certificate

## Synopsis

**openvas-mkcert** [ -q ]

## Description

The **OpenVAS Security Scanner** protects the communication between the client and the scanner by using SSL. SSL requires the scanner to present a certificate to the client, and the client can optionally present a certificate to the scanner.

This script **openvas-mkcert** creates a certificate authority (if none exists already) and generates the scanner certificate.

## Options

*-q* quickly generates a new certificate, without asking any question

## See Also

**[openvassd](https://linux.die.net/man/8/openvassd)** (8), **[openvas-mkcert-client](https://linux.die.net/man/1/openvas-mkcert-client)** (1), ****[openssl](https://linux.die.net/man/1/openssl)** (1)**

## MORE INFORMATION ABOUT THE OpenVAS PROJECT

The canonical places where you will find more information about the OpenVAS project are:

: [http://www.openvas.org/](http://www.openvas.org/) (Official site)  
  [http://cvs.openvas.org/](http://cvs.openvas.org/) (Developers site)

## Author

**openvas-mkcert** was written by Michel Arboi <[arboi@alussinan.org](mailto:arboi@alussinan.org)> and Renaud Deraison <[deraison@cvs.nessus.org](mailto:deraison@cvs.nessus.org)>

## Referenced By

**[openvas-mkrand](https://linux.die.net/man/1/openvas-mkrand)** (1), **[openvasclient-mkcert](https://linux.die.net/man/1/openvasclient-mkcert)** (1)