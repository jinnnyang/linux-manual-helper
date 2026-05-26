---
title: "s2s(8): server-to-server connector - Linux man page"
source: "https://linux.die.net/man/8/s2s"
---

# s2s(8) - Linux man page

## Name

s2s - server-to-server connector

## Synopsis

**s2s** *[-h]* [-c config] [-D]

## Description

**s2s** manages connections between local components and other Jabber servers.

## Options

**-h**
: Show summary of options.

**-c**
: Alternate configuration file to use. The compiled-in default is /etc/jabberd/s2s.xml.

**-D**
: Print debugging output. You should configure jabberd with the --enable-debug switch to enable this.

## See Also

***[jabberd](https://linux.die.net/man/8/jabberd)** (8) **[c2s](https://linux.die.net/man/8/c2s)** (8) **[router](https://linux.die.net/man/8/router)** (8) **[sm](https://linux.die.net/man/8/sm)** (8)*

## Author

Robert Norris <[rob@cataclysm.cx](mailto:rob@cataclysm.cx)>