---
title: "pkcs11_setup(1): SmartCard PKCS#11 setup - Linux man page"
source: "https://linux.die.net/man/1/pkcs11_setup"
---

# pkcs11_setup(1) - Linux man page

## Name

pkcs11_setup - SmartCard PKCS#11 setup

## Syntax

pkcs11_setup [ **list_modules** ] [ **debug** ] [ **use_module** [ *=<module_name>* ]] [ **ins_action** [ *=<executable,executable,...>* ]] [ **rm_action** [ *=<executable,executable,...>* ]]

## Description

pkcs11_setup display all the certificates.

## Options

**debug**
: Enable debugging output.

**list_modules**
: List the modules available and configured in */etc/pam_pkcs11/pam_pkcs11.conf* .

**use_module**
: Display the module used by pam_pkcs11.

## Authors

Juan Antonio Martinez <[jonsito@teleline.es](mailto:jonsito@teleline.es)>

## See Also

***[pam_pkcs11](https://linux.die.net/man/8/pam_pkcs11)** (8)*  
PAM-PKCS11 User Manual