---
title: "faxadduser(8): add fax user to permissions file - Linux man page"
source: "https://linux.die.net/man/8/faxadduser"
---

# faxadduser(8) - Linux man page

## Name

faxadduser - add a fax user to the permissions file

## Synopsis

**/usr/sbin/faxadduser** [ **-a** *admin-password* ] [ **-f** *permissions file* ] [ **-h** *host name* ] [ **-p** *password* ] [ **-u** *uid* ] *username*

## Description

*faxadduser* creates a new user for HylaFAX services, updating appropriate permission files(see **hosts.hfaxd** (5F)).

## Options

The following options are available:

**-a** *admin-password*

: Password for the user to gain admin privileges.

**-c**

Add new user records at bottom of hosts.hfaxd file instead of at the top.

**-f** *permissions-file*

: Use a permissions file other than the default.

**-h** *host name*

: Authenticate user from this host only.

**-p** *password*

: Password for the user to access fax services.

**-u** *user-id*

: User id number for user.

## See Also

**faxdeluser** (8C), **hosts.hfaxd** (5F),