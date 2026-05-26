---
title: "alter_user(7): change database role - Linux man page"
source: "https://linux.die.net/man/7/alter_user"
---

# alter_user(7) - Linux man page

## Name

ALTER USER - change a database role

## Synopsis

```
ALTER USER  name  [ [ WITH ]  option  [ ... ] ]

where  option  can be:

     SUPERUSER | NOSUPERUSER
    | CREATEDB | NOCREATEDB
    | CREATEROLE | NOCREATEROLE
    | CREATEUSER | NOCREATEUSER
    | INHERIT | NOINHERIT
    | LOGIN | NOLOGIN
    | CONNECTION LIMIT  connlimit
     | [ ENCRYPTED | UNENCRYPTED ] PASSWORD ' password '
    | VALID UNTIL ' timestamp '

ALTER USER  name  RENAME TO  newname

 ALTER USER  name  SET  configuration_parameter  { TO | = } {  value  | DEFAULT }
ALTER USER  name  SET  configuration_parameter  FROM CURRENT
ALTER USER  name  RESET  configuration_parameter
 ALTER USER  name  RESET ALL
```

## Description

**ALTER USER** is now an alias for ALTER ROLE [ **[alter_role](https://linux.die.net/man/7/alter_role)** (7)].

## Compatibility

The **ALTER USER** statement is a PostgreSQL extension. The SQL standard leaves the definition of users to the implementation.

## See Also

ALTER ROLE [ **[alter_role](https://linux.die.net/man/7/alter_role)** (7)]