---
title: "dpm-releasespace(1): release space - Linux man page"
source: "https://linux.die.net/man/1/dpm-releasespace"
---

# dpm-releasespace(1) - Linux man page

## Name

dpm-releasespace - release space

## Synopsis

**dpm-releasespace --space_token** *s_token* [ **--force** ] [ **--help** ]

**dpm-releasespace --token_desc** *u_token* [ **--force** ] [ **--help** ]

## Description

**dpm-releasespace** releases space.

## Options

*s_token*
: specifies the token returned by a previous reservespace request.

*u_token*
: specifies the user provided description associated with the reservespace request.

**force**
: force file release. If **force** is not specified, the space will not be released if it has files that are still pinned in the space.

## Exit Status

This program returns 0 if the operation was successful or >0 if the operation failed.

## See Also

*****[dpm_releasespace](https://linux.die.net/man/3/dpm_releasespace)** (3)***