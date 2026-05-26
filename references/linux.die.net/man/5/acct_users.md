---
title: acct_users(5) - Linux man page
source: "https://linux.die.net/man/5/acct_users"
---

# acct_users(5) - Linux man page

## Name

acct_users - user accounting file for the FreeRADIUS server

## Description

The **acct_users** file resides in the radius database directory, by default **/etc/raddb** . It contains a series of configuration directives which are used by the *files* module to decide how to log accounting messages.

The format of this file is identical to that of the **users** file, except that it controls the response to accounting requests, not authentication requests.

## Files

/etc/raddb/acct_users

## See Also

***[radclient](https://linux.die.net/man/1/radclient)** (1)* , ***[radiusd](https://linux.die.net/man/8/radiusd)** (8)* , ***[dictionary](https://linux.die.net/man/5/dictionary)** (5)* , ***[users](https://linux.die.net/man/5/users)** (5)*

## Author

Alan DeKok <[aland@ox.org](mailto:aland@ox.org)>