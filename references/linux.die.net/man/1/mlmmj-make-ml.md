---
title: mlmmj-make-ml.sh(1) - Linux man page
source: "https://linux.die.net/man/1/mlmmj-make-ml.sh"
---

# mlmmj-make-ml.sh(1) - Linux man page

## Name

mlmmj-make-ml - create a mailing list for mlmmj

## Synopsis

**mlmmj-make-ml** *[OPTIONS]*

***-h*** : Display help
**-L** : The name of the mailing list
**-s** : The spool directory, if different from /var/spool/mlmmj
**-a** : Create the needed entries in /etc/aliases
**-z** : Do nothing for now.

## Description

This is an interactive script which creates the mailing list directory and thus the list itself for being run by mlmmj.

## Bugs

It's not possible to create a mailinglist entirely on the command line.

## Authors

This manual page was written by the following persons:

S�ren Boll Overgaard <[boll@debian.org](mailto:boll@debian.org)> (based on html2man output)
Mads Martin J�rgensen <[mmj@mmj.dk](mailto:mmj@mmj.dk)>