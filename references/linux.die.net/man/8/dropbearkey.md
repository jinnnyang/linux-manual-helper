---
title: dropbearkey(8) - Linux man page
source: "https://linux.die.net/man/8/dropbearkey"
---

# dropbearkey(8) - Linux man page

## Name

dropbearkey - create private keys for the use with ***[dropbear](https://linux.die.net/man/8/dropbear)** (8)*

## Synopsis

**dropbearkey** -t *type* -f *file* [-s *bits* ]

## Description

**dropbearkey** generates a *RSA* or *DSS* format SSH private key, and saves it to a file for the use with the ***[dropbear](https://linux.die.net/man/8/dropbear)** (8)* SSH 2 server. Note that some SSH implementations use the term "DSA" rather than "DSS", they mean the same thing.

## Options

**-t *type***
: Type of key to generate. Must be one of *rsa* or *dss* .

**-f *file***
: Write the secret key to the file *file* .

**-s *bits***
: Set the key size to *bits* bits, should be multiple of 8 (optional).

## Example

# dropbearkey -t rsa -f /etc/dropbear/dropbear_rsa_host_key

## Author

Matt Johnston ([matt@ucc.asn.au](mailto:matt@ucc.asn.au)).  
Gerrit Pape ([pape@smarden.org](mailto:pape@smarden.org)) wrote this manual page.

## See Also

***[dropbear](https://linux.die.net/man/8/dropbear)** (8)* , ***[dbclient](https://linux.die.net/man/1/dbclient)** (1)*

[http://matt.ucc.asn.au/dropbear/dropbear.html](http://matt.ucc.asn.au/dropbear/dropbear.html)