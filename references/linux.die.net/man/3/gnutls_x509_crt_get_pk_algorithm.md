---
title: gnutls_x509_crt_get_pk_algorithm(3) - Linux man pagetemu
source: "https://linux.die.net/man/3/gnutls_x509_crt_get_pk_algorithm"
---

# gnutls_x509_crt_get_pk_algorithm(3) - Linux man page

## Name

gnutls_x509_crt_get_pk_algorithm - return the certificate's PublicKey algorithm

## Synopsis

**#include <gnutls/x509.h>**

**int gnutls_x509_crt_get_pk_algorithm(gnutls_x509_crt_t** *cert* **, unsigned int *** *bits* **);**

## Arguments

gnutls_x509_crt_t cert
: should contain a **gnutls_x509_crt_t** structure

unsigned int * bits
: if bits is non null it will hold the size of the parameters' in bits

## Description

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEJmFhDRIWhxafGTZM1nLC6o&pixel=true) ![https://img.kwcdn.com/product/open/0dba79443be04f109bd6fb2128ce4a7c-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/0dba79443be04f109bd6fb2128ce4a7c-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fmket/24d61dfbfb7c4d6030451d0027349eb4.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fmket/24d61dfbfb7c4d6030451d0027349eb4.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/35e1f56df51e4f84ae13d795f99fc90b-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/35e1f56df51e4f84ae13d795f99fc90b-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/ce05a21b5e54419d92b5154c020d5473-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/ce05a21b5e54419d92b5154c020d5473-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaQ5cFU9M-_pGCZ4Hnpu4HwIg97brFURYpguDsa2xlRK_bWrKk-eWicDF-yIATWTHntKlPyXFkljCEKrVbXSRa5YnW8Ctg) This function will return the public key algorithm of an X.509 certificate.

If bits is non null, it should have enough size to hold the parameters size in bits. For RSA the bits returned is the modulus. For DSA the bits returned are of the public exponent.

## Returns

a member of the **gnutls_pk_algorithm_t** enumeration on success, or a negative value on error.

## Reporting Bugs

Report bugs to <[bug-gnutls@gnu.org](mailto:bug-gnutls@gnu.org)>. GnuTLS home page: [http://www.gnu.org/software/gnutls/](http://www.gnu.org/software/gnutls/) General help using GNU software: [http://www.gnu.org/gethelp/](http://www.gnu.org/gethelp/)

## Copyright

Copyright © 2008 Free Software Foundation.  
Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.

## See Also

The full documentation for **gnutls** is maintained as a Texinfo manual. If the **info** and **gnutls** programs are properly installed at your site, the command

**info gnutls**

should give you access to the complete manual.