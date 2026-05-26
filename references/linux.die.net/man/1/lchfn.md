---
title: "lchfn(1): Change finger info - Linux man page"
source: "https://linux.die.net/man/1/lchfn"
---

# lchfn(1) - Linux man page

## Name

lchfn - Change finger information

## Synopsis

lchfn [ *OPTION* ]... [ *user* ]

## Description

Displays and allows changing information about *user* that is available using the ***[finger](https://linux.die.net/man/1/finger)** (1)* command (usually stored in the "gecos" field of */etc/passwd* ).

If the *user* argument is not provided, username of the invoking user is used; the *user* argument is ignored if **lchfn** is run set-uid to a different user.

Entering an empty string (by pressing Enter) at a prompt is interpreted as accepting a default value; to erase an attribute (or to use an empty string as the attribute value), enter a single dot character.

## Options

**-i** , **--interactive**
: Ask all questions when connecting to the user database, even if default answers are set up in **libuser** configuration.

## Exit Status

The exit status is 0 on success, 1 on error.