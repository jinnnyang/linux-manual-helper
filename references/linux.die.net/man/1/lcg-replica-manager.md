---
title: lcg-replica-manager(1) - Linux man page
source: "https://linux.die.net/man/1/lcg-replica-manager"
---

# lcg-replica-manager(1) - Linux man page

## Name

lcg-replica-manager - a command line replacement for the edg-replica-manager program (edg-rm)

## Synopsis

**lcg-replica-manager [options] command [command-options]**

## Description

**lcg-replica-manager** is a replacement for the EDG Replica Manager. All commands supported by lcg_utils are included. The command lines options accepted are those of the edg-rm script.

## Note

The environment variable LCG_GFAL_INFOSYS must point to the BDII. To use the RLS as catalog instead of the LFC, the environment variable LCG_CATALOG_TYPE must explicitely be set to "edg". By default, it is set to "lfc".

In order to be compatible with edg-rm, if no no destination SE is specified for "cr" or "rep", we use the environment variable VO_<VO>_DEFAULT_SE, which is normally set on the Worker Node.

## Exit Status

This program returns 0 if the operation was successful or >0 if the operation failed.

## See Also

*****lcg_utils** (3)*** , *****edg-rm** (1)*** **,** *****[gfal](https://linux.die.net/man/3/gfal)** (3)***