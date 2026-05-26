---
title: "opencryptoki(7): PKCS#11 implementation - Linux man page"
source: "https://linux.die.net/man/7/opencryptoki"
---

# opencryptoki(7) - Linux man page

## Name

openCryptoki - A PKCS#11 implementation.

## Description

**openCryptoki** is an implementation of the PKCS#11 API standard. It provides an interface to the functions of underlying cryptographic tokens, which may be implemented via software or hardware. The PKCS#11 specification has been released by RSA Labs. More information on PKCS#11 can be found on the RSA labs website: [http://www.rsa.com/rsalabs](http://www.rsa.com/rsalabs).

To use openCryptoki, first run *pkcs11_startup* to initialize the contents of the pk_config_data file. Then run the *pkcsslotd* daemon. At this point, openCryptoki is ready to start receiving PKCS#11 requests from user applications. If openCryptoki is included by your distro, its likely that pkcs11_startup is run automatically by an init script.

Use the *pkcsconf* utility to further configure openCryptoki once the daemon is running.

## Security Note

All non-root users that require access to PKCS#11 tokens using openCryptoki must be assigned to the *pkcs11* group to be able to communicate with the *pkcsslotd* daemon. Only fully trusted users should be granted membership in the group. Group members can block other openCryptoki users from accessing PKCS#11 tokens, and execute arbitrary code with the privileges of other openCryptoki users.

## See Also

**[pkcsslotd](https://linux.die.net/man/8/pkcsslotd)** (8),

**[pkcsconf](https://linux.die.net/man/1/pkcsconf)** (1),
**[pk_config_data](https://linux.die.net/man/5/pk_config_data)** (5),
**[pkcs11_startup](https://linux.die.net/man/1/pkcs11_startup)** (1).