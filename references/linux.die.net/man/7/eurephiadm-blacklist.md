---
title: eurephiadm-blacklist(7) - Linux man page
source: "https://linux.die.net/man/7/eurephiadm-blacklist"
---

# eurephiadm-blacklist(7) - Linux man page

## Name

**eurephiadm-blacklist - Manage the eurephia blacklist**

## Description

After a configured amount of failed attempts, IP addresses, certificates and/or user names will get blacklisted. The **eurephiadm blacklist** command can be used to delete blacklist entries, or even explicitly add new blacklist entries manually.

Available modes for the blacklist command are:

**-l** | **--list**
: List all entries on the blacklist

**-A** | **--add**
: Add an entry to the blacklist

**-D** | **--delete**
: Delete an entry from the blacklist

**-h** | **--help** [<mode>]
: Show help

## List Mode

The blacklist list mode will show registered entries in the blacklist.

**-v** | **--verbose**
: Show more details

### Filters:

**-u** | **--username** <username>
: User name

**-d** | **--digest** <SHA1 digest>
: Certificate SHA1 digest

**-i** | **--ipaddr** <ip address>
: IP address

## Add Mode

The blacklist add mode will register a new entry to be blacklisted.

### One of the following parameters must be given (only one):

**-u** | **--username** <username>
: User name

**-d** | **--digest** <SHA1 digest>
: Certificate SHA1 digest

**-i** | **--ipaddr** <ip address>
: IP address

## Delete Mode

The blacklist delete mode will remove a blacklisted entry.

### One of the following parameters must be given (only one):

**-u** | **--username** <username>
: User name

**-d** | **--digest** <SHA1 digest>
: Certificate SHA1 digest

**-i** | **--ipaddr** <ip address>
: IP address

**-b** | **--blid** <ID>
: Blacklist record ID

## See Also

***[eurephiadm-attempts](https://linux.die.net/man/7/eurephiadm-attempts)** (7)* , ***eurephia-config** (7)*

## Author

Copyright © 2008-2012 David Sommerseth <[dazo@users.sourceforge.net](mailto:dazo@users.sourceforge.net)>

## Referenced By

**[eurephiadm](https://linux.die.net/man/7/eurephiadm)** (7)