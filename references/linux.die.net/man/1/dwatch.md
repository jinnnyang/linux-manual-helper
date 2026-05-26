---
title: dwatch(1) - Linux man page
source: "https://linux.die.net/man/1/dwatch"
---

# dwatch(1) - Linux man page

## Name

dwatch

## Synopsis

**dwatch** [-dv] [-f conf]

## Example

dwatch -f /etc/dwatch.conf

## Description

*Dwatch* is a program that watches over other programs and performs actions based on conditions specified in a configuration file.

It is meant to be run from cron at regular intervals.

## Options

-d
: Print debug output.

-v
: Verbose, i.e. print actions on stdout. Useful when running from cron.

-f *conf*
: Read configuration from the specified file.

## See Also

***[dwatch.conf](https://linux.die.net/man/5/dwatch.conf)** (5)*

## Author

Copyright © 2001 Ulric Eriksson, <[ulric@siag.nu](mailto:ulric@siag.nu)>.

## Referenced By

**[pen](https://linux.die.net/man/1/pen)** (1)