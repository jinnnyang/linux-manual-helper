---
title: ldap_install_tls(3) - Linux man pagetemu
source: "https://linux.die.net/man/3/ldap_install_tls"
---

# ldap_install_tls(3) - Linux man page

## Name

ldap_start_tls, ldap_start_tls_s, ldap_tls_inplace, ldap_install_tls - LDAP TLS initialization routines

## Library

OpenLDAP LDAP (libldap, -lldap)

## Synopsis

'9wuvb$&56533>!=|vqc)!273794&4*'76455ptpf/%72;27?45!=wu}a($160016>7&bgipf+!3=04170:%9aihwc)!7277?606'9wuvb$&03134576*>bgipf+!3=062650%9szqa*'7631??13$?ebkpb$&031031;5*>bgipf+!3=25>14;%9aihwc)!7253:043'9efotm(&2056474=&>`dopb/%!=nehu`/!361>5109&>rwvf+!3=37>00:%95u"]" data-creative-load-listener=""> temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEII-MYCmeRlcXdZoVz7O5dU&pixel=true) ![https://img.kwcdn.com/product/fancy/90aca99a-2ed6-4ca9-abfa-c9c3f714eb76.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/90aca99a-2ed6-4ca9-abfa-c9c3f714eb76.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/182de8ad-9a84-4667-b31b-326063c902d3.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/182de8ad-9a84-4667-b31b-326063c902d3.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/Fancyalgo/VirtualModelMatting/fb913d9b26fa571c527fce416c2e72fc.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/Fancyalgo/VirtualModelMatting/fb913d9b26fa571c527fce416c2e72fc.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/babc11714b7540ab98936611467c5392-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/babc11714b7540ab98936611467c5392-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1)

**#include <ldap.h>**

**int ldap_start_tls(LDAP *** *ld* **);**

**int ldap_start_tls_s(LDAP *** *ld* **, LDAPControl **** *serverctrls* **, LDAPControl **** *clientctrls* **);**

**int ldap_tls_inplace(LDAP *** *ld* **);**

**int ldap_install_tls(LDAP *** *ld* **);**

## Description

These routines are used to initiate TLS processing on an LDAP session. **ldap_start_tls_s** () sends a StartTLS request to a server, waits for the reply, and then installs TLS handlers on the session if the request succeeded. The routine returns **LDAP_SUCCESS** if everything succeeded, otherwise it returns an LDAP error code. **ldap_start_tls** () sends a StartTLS request to a server and does nothing else. It returns **LDAP_SUCCESS** if the request was sent successfully. **ldap_tls_inplace** () returns 1 if TLS handlers have been installed on the specified session, 0 otherwise. **ldap_install_tls** () installs the TLS handlers on the given session. It returns **LDAP_LOCAL_ERROR** if TLS is already installed.

## See Also

**[ldap](https://linux.die.net/man/3/ldap)** (3), **[ldap_error](https://linux.die.net/man/3/ldap_error)** (3)

## Acknowledgements

**OpenLDAP Software** is developed and maintained by The OpenLDAP Project <[http://www.openldap.org/](http://www.openldap.org/)>. **OpenLDAP Software** is derived from University of Michigan LDAP 3.3 Release.