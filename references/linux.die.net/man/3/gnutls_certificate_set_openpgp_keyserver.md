---
title: gnutls_certificate_set_openpgp_keyserver(3) - Linux man page
source: "https://linux.die.net/man/3/gnutls_certificate_set_openpgp_keyserver"
---

# gnutls_certificate_set_openpgp_keyserver(3) - Linux man page

## Name

gnutls_certificate_set_openpgp_keyserver - Used to set an OpenPGP key server

## Synopsis

**#include <gnutls/extra.h>**

**int gnutls_certificate_set_openpgp_keyserver(gnutls_certificate_credentials_t** *res* **, const char *** *keyserver* **, int** *port* **);**

## Arguments

gnutls_certificate_credentials_t res
: the destination context to save the data.

const char * keyserver
: is the key server address

int port
: is the key server port to connect to

## Description

This funtion will set a key server for use with openpgp keys. This key server will only be used if the peer sends a key fingerprint instead of a key in the handshake. Using a key server may delay the handshake process.

## Reporting Bugs

Report bugs to <[bug-gnutls@gnu.org](mailto:bug-gnutls@gnu.org)>.

## Copyright

Copyright © 2004 Free Software Foundation.  
Permission is granted to make and distribute verbatim copies of this manual provided the copyright notice and this permission notice are preserved on all copies.

## See Also

The full documentation for **gnutls** is maintained as a Texinfo manual. If the **info** and **gnutls** programs are properly installed at your site, the command

**info gnutls**

should give you access to the complete manual.