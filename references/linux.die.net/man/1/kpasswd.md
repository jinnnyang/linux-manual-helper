---
title: "kpasswd(1): change user's Kerberos password - Linux man page"
source: "https://linux.die.net/man/1/kpasswd"
---

# kpasswd(1) - Linux man page

## Name

kpasswd - change a user's Kerberos password

## Synopsis

**kpasswd** [ *principal* ]

## Description

The *kpasswd* command is used to change a Kerberos principal's password. *Kpasswd* prompts for the current Kerberos password, which is used to obtain a **changepw** ticket from the KDC for the user's Kerberos realm. If **kpasswd** successfully obtains the **changepw** ticket, the user is prompted twice for the new password, and the password is changed.

If the principal is governed by a policy that specifies the length and/or number of character classes required in the new password, the new password must conform to the policy. (The five character classes are lower case, upper case, numbers, punctuation, and all other characters.)

## Options

*principal*
: change the password for the Kerberos principal *principal* . Otherwise, *kpasswd* uses the principal name from an existing ccache if there is one; if not, the principal is derived from the identity of the user invoking the *kpasswd* command.

## Ports

**kpasswd** looks first for kpasswd_server = host:port in the [realms] section of the krb5.conf file under the current realm. If that is missing, **kpasswd** looks for the admin_server entry, but substitutes 464 for the port.

## See Also

***[kadmin](https://linux.die.net/man/8/kadmin)** (8)* , ***[kadmind](https://linux.die.net/man/8/kadmind)** (8)*

## Bugs

**kpasswd** may not work with multi-homed hosts running on the Solaris platform.

## Referenced By

**[kadmin](https://linux.die.net/man/1/kadmin)** (1), **[kerberos](https://linux.die.net/man/1/kerberos)** (1)