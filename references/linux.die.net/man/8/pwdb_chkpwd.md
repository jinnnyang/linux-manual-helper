---
title: pwdb_chkpwd(8) - Linux man page
source: "https://linux.die.net/man/8/pwdb_chkpwd"
---

# pwdb_chkpwd(8) - Linux man page

## Name

unix_chkpwd - Helper binary that verifies the password of the current user

## Synopsis

**unix_chkpwd** [...]

## Description

*unix_chkpwd* is a helper program for the *pam_unix* module that verifies the password of the current user. It also checks password and account expiration dates in *shadow* . It is not intended to be run directly from the command line and logs a security violation if done so.

It is typically installed setuid root or setgid shadow.

The interface of the helper - command line options, and input/output data format are internal to the *pam_unix* module and it should not be called directly from applications.

## See Also

**[pam_unix](https://linux.die.net/man/8/pam_unix)** (8)

## Author

Written by Andrew Morgan and other various people.