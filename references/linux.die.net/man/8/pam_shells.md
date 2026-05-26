---
title: pam_shells(8) - Linux man page
source: "https://linux.die.net/man/8/pam_shells"
---

# pam_shells(8) - Linux man page

## Name

pam_shells - PAM module to check for valid login shell

## Synopsis

**pam_shells.so**

## Description

pam_shells is a PAM module that only allows access to the system if the users shell is listed in /etc/shells.

It also checks if /etc/shells is a plain file and not world writable.

## Options

This module does not recognise any options.

## Module Types Provided

The **auth** and **account** module types are provided.

## Return Values

PAM_AUTH_ERR

: Access to the system was denied.

PAM_SUCCESS
: The users login shell was listed as valid shell in /etc/shells.

PAM_SERVICE_ERR
: The module was not able to get the name of the user.

## Examples

```
auth  required  pam_shells.so
```

## See Also

**[shells](https://linux.die.net/man/5/shells)** (5), **[pam.conf](https://linux.die.net/man/5/pam.conf)** (5), **[pam.d](https://linux.die.net/man/5/pam.d)** (5), **[pam](https://linux.die.net/man/8/pam)** (8)

## Author

pam_shells was written by Erik Troan <[ewt@redhat.com](mailto:ewt@redhat.com)>.