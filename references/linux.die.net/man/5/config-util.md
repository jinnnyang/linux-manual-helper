---
title: config-util(5) - Linux man page
source: "https://linux.die.net/man/5/config-util"
---

# config-util(5) - Linux man page

## Name

config-util - Common PAM configuration file for configuration utilities

## Synopsis

**/etc/pam.d/config-util**

## Description

The purpose of this configuration file is to provide common configuration file for all configuration utilities which must be run from the supervisor account and use the userhelper wrapper application.

The **config-util** configuration file is included from all individual configuration files of such utilities with the help of the **include** directive. There are not usually any other modules in the individual configuration files of these utilities.

It is possible for example to modify duration of the validity of the authentication timestamp there. See *****[pam_timestamp](https://linux.die.net/man/8/pam_timestamp)** (8)*** for details.

## Bugs

None known.

## See Also

***[pam](https://linux.die.net/man/8/pam)** (8)* , ***config-util** (5)* , ***[pam_timestamp](https://linux.die.net/man/8/pam_timestamp)** (8)*

## Referenced By

**[system-auth](https://linux.die.net/man/5/system-auth)** (5)