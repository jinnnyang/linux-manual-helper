---
title: "cgset(1): set parameters of given cgroup - Linux man page"
source: "https://linux.die.net/man/1/cgset"
---

# cgset(1) - Linux man page

## Name

cgset - set the parameters of given **cgroup** (s)

## Synopsis

**cgset** [ **-r** < *name=value* >] < **cgroup_path** > ...  
**cgset --copy-from** < *source_cgrup_path* > < **cgroup_path** > ...

## Description

The command set the parameters of input **cgroup** (s).

**<path>**
: is the name of the cgroup which should be changed. This parameter can be used multiple times.

**-r <name=value>**
: defines name of the file to set and the value which should be written to that file. This parameter can be used multiple times.

**-copy-from <source_cgrup_path>**
: defines name of cgroup whose parameters will be copied to input cgroup.

## Environment Variables

**CGROUP_LOGLEVEL**
: controls verbosity of the tool. Allowed values are **DEBUG** , **INFO** , **WARNING** or **ERROR** .

## See Also

*cgrules.conf (1)* , *cgcreate (1)* , *cgget (1)*