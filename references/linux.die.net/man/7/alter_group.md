---
title: "alter_group(7): change role name/membership - Linux man page"
source: "https://linux.die.net/man/7/alter_group"
---

# alter_group(7) - Linux man page

## Name

ALTER GROUP - change role name or membership

## Synopsis

```
ALTER GROUP  groupname  ADD USER  username  [, ... ]
ALTER GROUP  groupname  DROP USER  username  [, ... ]

ALTER GROUP  groupname  RENAME TO  newname
```

## Description

**ALTER GROUP** changes the attributes of a user group. This is an obsolete command, though still accepted for backwards compatibility, because groups (and users too) have been superseded by the more general concept of roles.

The first two variants add users to a group or remove them from a group. (Any role can play the part of either a ''user'' or a ''group'' for this purpose.) These variants are effectively equivalent to granting or revoking membership in the role named as the ''group''; so the preferred way to do this is to use GRANT [ **[grant](https://linux.die.net/man/7/grant)** (7)] or REVOKE [ **[revoke](https://linux.die.net/man/7/revoke)** (7)].

The third variant changes the name of the group. This is exactly equivalent to renaming the role with ALTER ROLE [ **[alter_role](https://linux.die.net/man/7/alter_role)** (7)].

## Parameters

*groupname*

: The name of the group (role) to modify.

*username*
: Users (roles) that are to be added to or removed from the group. The users must already exist; **ALTER GROUP** does not create or drop users.

*newname*
: The new name of the group.

## Examples

Add users to a group:

```
ALTER GROUP staff ADD USER karl, john;
```

Remove a user from a group:

```
ALTER GROUP workers DROP USER beth;
```

## Compatibility

There is no **ALTER GROUP** statement in the SQL standard.

## See Also

GRANT [ **[grant](https://linux.die.net/man/7/grant)** (7)], REVOKE [ **[revoke](https://linux.die.net/man/7/revoke)** (7)], ALTER ROLE [ **[alter_role](https://linux.die.net/man/7/alter_role)** (7)]