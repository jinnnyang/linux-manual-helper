---
title: gpt-postinstall(8) - Linux man page
source: "https://linux.die.net/man/8/gpt-postinstall"
---

# gpt-postinstall(8) - Linux man page

## Name

**gpt-postinstall** - Searches for post install scripts and executes them

## Synopsis

```
gpt-postinstall [-help -force -version -man -location ]
```

## Description

**gpt-postinstall** Searches an installation for post-install scripts that have not been run yet and executes them. These scripts are installed by Setup packages and are designed to localize an installation. The *-force* flag can be used to re-run all of the setup scripts.

## Options

**-force**

forces all action to be taken, regardless of state.

**-help**

Print a brief help message and exits.

**-man**

Prints the manual page and exits.
**-version**
: Prints the version of GPT and exits.

**-location**
: Location indicates the path to the Globus installation that will be used.

## See Also

**gpt-install** (1) **gpt-uninstall** (1) **gpt-verify** (1)

## Author

Michael Bletzinger <mbletzin.ncsa.uiuc.edu> and Eric Blau <eblau.ncsa.uiuc.edu>

## Referenced By

**[gpt-deps](https://linux.die.net/man/8/gpt-deps)** (8), **[gpt-query](https://linux.die.net/man/8/gpt-query)** (8), **[gpt-uninstall](https://linux.die.net/man/8/gpt-uninstall)** (8), **[gpt-verify](https://linux.die.net/man/8/gpt-verify)** (8)