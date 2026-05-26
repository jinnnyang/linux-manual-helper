---
title: "create_group(7): define new database role - Linux man page"
source: "https://linux.die.net/man/7/create_group"
---

# create_group(7) - Linux man page

## Name

CREATE GROUP - define a new database role

## Synopsis

```
CREATE GROUP  name  [ [ WITH ]  option  [ ... ] ]

where  option  can be:

     SUPERUSER | NOSUPERUSER
    | CREATEDB | NOCREATEDB
    | CREATEROLE | NOCREATEROLE
    | CREATEUSER | NOCREATEUSER
    | INHERIT | NOINHERIT
    | LOGIN | NOLOGIN
    | [ ENCRYPTED | UNENCRYPTED ] PASSWORD ' password '
    | VALID UNTIL ' timestamp '
    | IN ROLE  rolename  [, ...]
    | IN GROUP  rolename  [, ...]
    | ROLE  rolename  [, ...]
    | ADMIN  rolename  [, ...]
    | USER  rolename  [, ...]
    | SYSID  uid
```

## Description

**CREATE GROUP** is now an alias for CREATE ROLE [ **[create_role](https://linux.die.net/man/7/create_role)** (7)].

## Compatibility

There is no **CREATE GROUP** statement in the SQL standard.

## See Also

CREATE ROLE [ **[create_role](https://linux.die.net/man/7/create_role)** (7)]