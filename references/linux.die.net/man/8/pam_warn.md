---
title: pam_warn(8) - Linux man page
source: "https://linux.die.net/man/8/pam_warn"
---

# pam_warn(8) - Linux man page

## Name

pam_warn - PAM module which logs all PAM items if called

## Synopsis

**pam_warn.so**

## Description

pam_warn is a PAM module that logs the service, terminal, user, remote user and remote host to **[syslog](https://linux.die.net/man/3/syslog)** (3). The items are not probed for, but instead obtained from the standard PAM items. The module always returns **PAM_IGNORE** , indicating that it does not want to affect the authentication process.

## Options

This module does not recognise any options.

## Module Types Provided

The **auth** , **account** , **password** and **session** module types are provided.

## Return Values

PAM_IGNORE

: This module always returns PAM_IGNORE.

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

pam_warn was written by Andrew G. Morgan <[morgan@kernel.org](mailto:morgan@kernel.org)>.