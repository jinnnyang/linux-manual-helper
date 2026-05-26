---
title: on_ac_power(1) - Linux man page
source: "https://linux.die.net/man/1/on_ac_power"
---

# on_ac_power(1) - Linux man page

## Name

on_ac_power - test whether the computer is running on line power

## Synopsis

**on_ac_power**

## Description

This manual page documents briefly the **on_ac_power** command.

**on_ac_power** is a command line program to test whether the computer is running on line power

## Exit Codes

The command succeeds (status 0) if the system is using line power and fails (status other than 0) otherwise. It is designed to be easy to use in shell scripts.

**0 (true)**

: System is on line power.

**1 (false)**
: System is not on line power.

## See Also

**[pm-suspend](https://linux.die.net/man/8/pm-suspend)** (8)

## Author

This manual page was written by Richard Hughes <[richard@hughsie.com](mailto:richard@hughsie.com)>.

## Author

**Richard Hughes**

: Author.

## Copyright

Copyright © 2006 Richard Hughes