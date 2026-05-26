---
title: authconfig-gtk(8) - Linux man page
source: "https://linux.die.net/man/8/authconfig-gtk"
---

# authconfig-gtk(8) - Linux man page

## Name

authconfig-gtk, system-config-authentication - GUI utility for configuring user identity and system authentication services

## Synopsis

**authconfig-gtk** [--nox] [--updateall] [--firstboot]

## Description

**authconfig-gtk** provides a simple graphical user interface for configuring user identity and system authentication services. It provides basic configuration options to handle NIS, LDAP, Kerberos 5, and Winbind client configuration.

## Options

If the **--nox** option is specified, **authconfig** command line utility is run instead of the GUI.

The **--updateall** option forces overwriting of all configuration files not only the files affected by the changes made in the user interaction with the GUI. This option can be useful in case the configuration files are broken by manual editing.

The **--firstboot** option is to be used only when *firstboot* utility runs the GUI during the first setup of the system after installation.

## Return Codes

**authconfig-gtk** returns 0 on success, non zero on error.

## See Also

**[authconfig](https://linux.die.net/man/8/authconfig)** (8), **[system-auth-ac](https://linux.die.net/man/5/system-auth-ac)** (5)

## Authors

```
Nalin Dahyabhai <nalin@redhat.com>, Preston Brown <pbrown@redhat.com>,
Matt Wilson <msw@redhat.com>, Tomas Mraz <tmraz@redhat.com>
```

## Referenced By

**[cacertdir_rehash](https://linux.die.net/man/8/cacertdir_rehash)** (8)