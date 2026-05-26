---
title: "dpm-updatespace(1): update space - Linux man page"
source: "https://linux.die.net/man/1/dpm-updatespace"
---

# dpm-updatespace(1) - Linux man page

## Name

dpm-updatespace - update space

## Synopsis

**dpm-updatespace --space_token** *s_token* [ **--gid** *group_ids* ] [ **--group** *group_names* ] [ **--gspace** *size_guaranteed_space* ] [ **--help** ] [ **--lifetime** *space_lifetime* ] [ **--si** ]

**dpm-updatespace --token_desc** *u_token* [ **--gid** *group_ids* ] [ **--group** *group_names* ] [ **--gspace** *size_guaranteed_space* ] [ **--help** ] [ **--lifetime** *space_lifetime* ] [ **--si** ]

## Description

**dpm-updatespace** updates space.

## Options

*s_token*
: specifies the token returned by a previous reservespace request.

*u_token*
: specifies the user provided description associated with the reservespace request.

*group_ids*
: The existing list can be reset using a comma separated list of group gids, extended by prefixing the gid by + or reduced by prefixing the gid by -. See examples.

*group_names*
: The existing list can be reset using a comma separated list of group names, extended by prefixing the name by + or reduced by prefixing the name by -.

*size_guaranteed_space*
: new size of guaranteed space desired in bytes. The number may also have a suffix k, M, G, T or P to indicate kB, MB, GB, TB or PB respectively.

*space_lifetime*
: specifies the new space lifetime relative to the current time. It can be "Inf" (for infinite) or expressed in years (suffix 'y'), months (suffix 'm'), days (suffix 'd'), hours (suffix 'h') or seconds (no suffix).

**--si**
: use powers of 1000 not 1024 for sizes.

## Example

```
dpm-updatespace --space_token fe869590-b771-4002-b11a-8e7430d72911 --lifetime 1m

dpm-updatespace --token_desc myspace --gspace 5G

dpm-updatespace --token_desc atlgrpspace --group -atlas/higgs
```

## Exit Status

This program returns 0 if the operation was successful or >0 if the operation failed.

## See Also

*****[dpm_updatespace](https://linux.die.net/man/3/dpm_updatespace)** (3)***