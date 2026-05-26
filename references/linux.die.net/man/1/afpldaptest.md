---
title: afpldaptest(1) - Linux man page
source: "https://linux.die.net/man/1/afpldaptest"
---

# afpldaptest(1) - Linux man page

## Name

afpldaptest - Syntactically check an afp_ldap.conf

## Synopsis

**afpldaptest** {-u *USER* | -g *GROUP* | -i *UUID* }

**afpldaptest** {-h | -? | -:}

## Description

**afpldaptest** is a simple command to syntactically check /etc/netatalk//afp_ldap.conf.

## Options

**-u** *USER*

: Show uuid for *USER* .

**-g** *GROUP*
: Show uuid for *GROUP* .

**-i** *UUID*
: Show user, group or local-uuid for *UUID* .

**-h, -?, -:**
: Show the help and exit.

## See Also

**[afp_ldap.conf](https://linux.die.net/man/5/afp_ldap.conf)** (5)