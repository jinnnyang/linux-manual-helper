---
title: "motd(5): message of day - Linux man page"
source: "https://linux.die.net/man/5/motd"
---

# motd(5) - Linux man page

## Name

motd - message of the day

## Description

The contents of */etc/motd* are displayed by ***[login](https://linux.die.net/man/1/login)** (1)* after a successful login but just before it executes the login shell.

The abbreviation "motd" stands for "message of the day", and this file has been traditionally used for exactly that (it requires much less disk space than mail to all users).

## Files

/etc/motd

## See Also

***[login](https://linux.die.net/man/1/login)** (1)* , ***[issue](https://linux.die.net/man/5/issue)** (5)*

## Referenced By

**[gsisshd](https://linux.die.net/man/8/gsisshd)** (8), **[pam_motd](https://linux.die.net/man/8/pam_motd)** (8), **[sshd](https://linux.die.net/man/8/sshd)** (8)