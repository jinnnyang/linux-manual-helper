---
title: ccs_update_schema(8) - Linux man page
source: "https://linux.die.net/man/8/ccs_update_schema"
---

# ccs_update_schema(8) - Linux man page

## Name

ccs_update_schema - Tool to generate cluster relaxng schema for cluster config validation.

## Synopsis

**ccs_update_schema** [ *OPTION* ]..

## Description

**ccs_update_schema** is part of the Cluster Configuration System (CCS). It is used to update the cluster relaxng schema that validates cluster.conf.

## Options

**-h**
: Help. Print out the usage.

**-V**
: Print the version information.

**-v**
: Be verbose. Mostly for debugging purposes.

**-f**
: Ignore local stored cache and regenerate a fresh schema.

## See Also

***[ccs_config_validate](https://linux.die.net/man/8/ccs_config_validate)** (8)* , ***[cluster.conf](https://linux.die.net/man/5/cluster.conf)** (5)*