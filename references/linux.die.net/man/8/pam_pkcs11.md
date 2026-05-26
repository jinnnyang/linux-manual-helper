---
title: pam_pkcs11(8) - Linux man page
source: "https://linux.die.net/man/8/pam_pkcs11"
---

# pam_pkcs11(8) - Linux man page

## Name

pam_pkcs11 - PAM Authentication Module for PKCS#11 token libraries

## Synopsis

**pam_pkcs11.so** [ **debug** ] [ **configfile=** *<configfile>]*

## *Description*

This Linux-PAM login module allows a X.509 certificate based user login. The certificate and its dedicated private key are thereby accessed by means of an appropriate PKCS #11 module. For the verification of the users' certificates, locally stored CA certificates as well as either online or locally accessible CRLs are used.

## Configuration

The program that needs a PAM service should be configured in */etc/pam.conf* or */etc/pam.d/<servicename>* .

**pam_pkcs11** can be used in the <auth> PAM chain.

For details on how to configure PAM services, see the PAM documentation for your system. This manual does not cover PAM configuration details. The existing PAM service definitions for other applications on your system is also a good source for examples on how to configure a PAM service.

## Files

*/etc/pam_pkcs11/pam_pkcs11.conf*  
*/usr/lib/pam_pkcs11/*_mapper.so*

## Author

Original PAM-pkcs11 was written by Mario Strasser <[mast@gmx.net](mailto:mast@gmx.net)>. Newer versions are from Juan Antonio Martinez <[jonsito@teleline.es](mailto:jonsito@teleline.es)>.

## Reporting Bugs

Report bugs ideas, comments, bug-fixes and so to: *Juan* Antonio Martinez <[jonsito@teleline.es](mailto:jonsito@teleline.es)>

## See Also

***[pam](https://linux.die.net/man/8/pam)** (8)* , ***pam_pkcs11.conf** (5)* , PAM Systems Administrator Guide, *README.mappers* file, PAM-PKCS#11 User Manual.

## Referenced By

**[card_eventmgr](https://linux.die.net/man/1/card_eventmgr)** (1), **[pkcs11_eventmgr](https://linux.die.net/man/1/pkcs11_eventmgr)** (1), **[pkcs11_inspect](https://linux.die.net/man/1/pkcs11_inspect)** (1), **[pkcs11_listcerts](https://linux.die.net/man/1/pkcs11_listcerts)** (1), **[pkcs11_setup](https://linux.die.net/man/1/pkcs11_setup)** (1), **[pklogin_finder](https://linux.die.net/man/1/pklogin_finder)** (1)