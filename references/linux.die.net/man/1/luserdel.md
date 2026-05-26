---
title: "luserdel(1): Delete user - Linux man page"
source: "https://linux.die.net/man/1/luserdel"
---

# luserdel(1) - Linux man page

## Name

luserdel - Delete an user

## Synopsis

luserdel [ *OPTION* ]...

*user*

## Description

Deletes the user with name *user* .

## Options

**-G** , **--dontremovegroup**
: By default the user's primary group is removed if it has group name *user* (user's private group). This option disables this behavior.

**-i** , **--interactive**
: Ask all questions when connecting to the user database, even if default answers are set up in **libuser** configuration.

**-r** , **--removehome**
: Remove user's home directory and mail spool after deleting the user.

## Exit Status

The exit status is 0 on success, nonzero on error.