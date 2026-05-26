---
title: "newgrp(1): log in to new group - Linux man page"
source: "https://linux.die.net/man/1/newgrp"
---

# newgrp(1) - Linux man page

## Name

newgrp - log in to a new group

## Synopsis

**newgrp** [-] [ *group* ]

## Description

The **newgrp** command is used to change the current group ID during a login session. If the optional **-** flag is given, the user's environment will be reinitialized as though the user had logged in, otherwise the current environment, including current working directory, remains unchanged.

**newgrp** changes the current real group ID to the named group, or to the default group listed in /etc/passwd if no group name is given. **newgrp** also tries to add the group to the user groupset. If not root, the user will be prompted for a password if she does not have a password (in /etc/shadow if this user has an entry in the shadowed password file, or in /etc/passwd otherwise) and the group does, or if the user is not listed as a member and the group has a password. The user will be denied access if the group password is empty and the user is not listed as a member.

If there is an entry for this group in /etc/gshadow, then the list of members and the password of this group will be taken from this file, otherwise, the entry in /etc/group is considered.

## Configuration

The following configuration variables in /etc/login.defs change the behavior of this tool:

**SYSLOG_SG_ENAB** (boolean)

: Enable "syslog" logging of **sg** activity.

## Files

/etc/passwd

: User account information.

/etc/shadow
: Secure user account information.

/etc/group
: Group account information.

/etc/gshadow
: Secure group account information.

## See Also

**[id](https://linux.die.net/man/1/id)** (1), **[login](https://linux.die.net/man/1/login)** (1), **[su](https://linux.die.net/man/1/su)** (1), **[sg](https://linux.die.net/man/1/sg)** (1), **[gpasswd](https://linux.die.net/man/1/gpasswd)** (1), **[group](https://linux.die.net/man/5/group)** (5), **[gshadow](https://linux.die.net/man/5/gshadow)** (5).

## Referenced By

**[csh](https://linux.die.net/man/1/csh)** (1), **[fedora-review](https://linux.die.net/man/1/fedora-review)** (1), **[flock](https://linux.die.net/man/1/flock)** (1), **[ksh93](https://linux.die.net/man/1/ksh93)** (1), **[lgroupmod](https://linux.die.net/man/1/lgroupmod)** (1)