---
title: "pam_deny(8): locking-out PAM module - Linux man page"
source: "https://linux.die.net/man/8/pam_deny"
---

# pam_deny(8) - Linux man page

## Name

pam_deny - The locking-out PAM module

## Synopsis

**pam_deny.so**

## Description

This module can be used to deny access. It always indicates a failure to the application through the PAM framework. It might be suitable for using for default (the *OTHER* ) entries.

## Options

This module does not recognise any options.

## Module Types Provided

All module types ( **account** , **auth** , **password** and **session** ) are provided.

## Return Values

PAM_AUTH_ERR

: This is returned by the account and auth services.

PAM_CRED_ERR
: This is returned by the setcred function.

PAM_AUTHTOK_ERR
: This is returned by the password service.

PAM_SESSION_ERR
: This is returned by the session service.

## Examples

```
#%PAM-1.0
#
# If we don't have config entries for a service, the
# OTHER entries are used. To be secure, warn and deny
# access to everything.
other auth     required       pam_warn.so
other auth     required       pam_deny.so
other account  required       pam_warn.so
other account  required       pam_deny.so
other password required       pam_warn.so
other password required       pam_deny.so
other session  required       pam_warn.so
other session  required       pam_deny.so
```

## See Also

**[pam.conf](https://linux.die.net/man/5/pam.conf)** (5), **[pam.d](https://linux.die.net/man/5/pam.d)** (5), **[pam](https://linux.die.net/man/8/pam)** (8)

## Author

pam_deny was written by Andrew G. Morgan <[morgan@kernel.org](mailto:morgan@kernel.org)>