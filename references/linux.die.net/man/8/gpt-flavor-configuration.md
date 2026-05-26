---
title: gpt-flavor-configuration(8) - Linux man page
source: "https://linux.die.net/man/8/gpt-flavor-configuration"
---

# gpt-flavor-configuration(8) - Linux man page

## Name

**gpt-flavor-configuration** - Permutes the build flavor choices found in the flavor configuration file.

## Synopsis

**gpt-flavor-configuration** [-installdir=< DIR > -standard -all -conf=<flavor configuration file>]

## Description

**gpt-flavor-configuration** produce a list of build flavors. The default is a list of installed flavors. If the **-standard** or **-all** flags are used then the script permutes the flavor choices listed in the flavor configuration file. The file $GPT_LOCATION/share/globus/globus_flavor_labels.conf is the default. The possible fields for a flavor are described in the file $GPT_LOCATION/share/globus/dtd/globus_flavors.dtd

## Options

**-conf="flavor configuration file"**

: Permute the choices found in this file rather than the default.

**-all**

Permute all possible flavor choices..
**-standard**
: Permute the standard flavor choices.

**-help**

Print a brief help message and exits.

**-man**

Prints the manual page and exits.
**-version**
: Prints the version of GPT and exits.

## Author

Michael Bletzinger <mbletzin.ncsa.uiuc.edu> and Eric Blau <eblau.ncsa.uiuc.edu>