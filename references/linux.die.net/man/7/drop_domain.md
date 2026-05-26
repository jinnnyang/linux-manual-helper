---
title: "drop_domain(7): remove domain - Linux man page"
source: "https://linux.die.net/man/7/drop_domain"
---

# drop_domain(7) - Linux man page

## Name

DROP DOMAIN - remove a domain

## Synopsis

```
DROP DOMAIN [ IF EXISTS ]  name  [, ...] [ CASCADE | RESTRICT ]
```

## Description

**DROP DOMAIN** removes a domain. Only the owner of a domain can remove it.

## Parameters

**IF EXISTS**

: Do not throw an error if the domain does not exist. A notice is issued in this case.

*name*

The name (optionally schema-qualified) of an existing domain.
**CASCADE**
: Automatically drop objects that depend on the domain (such as table columns).

**RESTRICT**
: Refuse to drop the domain if any objects depend on it. This is the default.

## Examples

To remove the domain **box** :

```
DROP DOMAIN box;
```

## Compatibility

This command conforms to the SQL standard, except for the IF EXISTS option, which is a PostgreSQL extension.

## See Also

CREATE DOMAIN [ **[create_domain](https://linux.die.net/man/7/create_domain)** (7)], ALTER DOMAIN [ **[alter_domain](https://linux.die.net/man/7/alter_domain)** (7)]