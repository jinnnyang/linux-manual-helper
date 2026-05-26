---
title: gpt-verify(8) - Linux man page
source: "https://linux.die.net/man/8/gpt-verify"
---

# gpt-verify(8) - Linux man page

## Name

**gpt-verify** - Verify dependencies needed for Globus are avaliable.

## Synopsis

gpt-verify [ -sdk -bundle -help -version -man ]

## Description

**gpt-verify** is used to verify both runtime and setup dependencies along with setup packages for the current Globus installation. **gpt-verify** will serach through the list of dependencies and make sure that each is met. If a problem is found, **gpt-verify** will exit with an error and list missing files.

## Options

**-sdk** : Verify build dependencies.

**-bundle**
: Verify installed bundles only.

**-help**
: Print a brief help message and exits.

**-man**
: Prints the manual page and exits.

**-version**
: Prints the version of GPT and exits.

## See Also

**[gpt-install](https://linux.die.net/man/8/gpt-install)** (8) **[gpt-uninstall](https://linux.die.net/man/8/gpt-uninstall)** (8) **[gpt-query](https://linux.die.net/man/8/gpt-query)** (8) **[gpt-postinstall](https://linux.die.net/man/8/gpt-postinstall)** (8)

## Author

Michael Bletzinger <mbletzin.ncsa.uiuc.edu> and Eric Blau <eblau.ncsa.uiuc.edu>

## Referenced By

**[gpt-deps](https://linux.die.net/man/8/gpt-deps)** (8)