---
title: ccs_tool(8) - Linux man page
source: "https://linux.die.net/man/8/ccs_tool"
---

# ccs_tool(8) - Linux man page

## Name

ccs_tool - The tool used to make online queries to the cluster configuration.

## Synopsis

**ccs_tool** [ *OPTION* ].. < **command** >

## Description

**ccs_tool** is part of the Cluster Configuration System (CCS). It used to peform different kind of queries to the cluster configuration.

## Warning

All **ccs_tool** editing capabilities are now obsoleted and unsupported. Please see also **ccs** package and documentation for a more complete implementation of cluster.conf CLI editor.

## Options

**-h**
: Help. Print out the usage.

**-V**
: 
  Print the version information.
  
  sub-commands have their own options, see below for more detail

## Commands

**query** *<xpath query>*
: Perform an xpath query on running cluster configuration.

## See Also

***[cluster.conf](https://linux.die.net/man/5/cluster.conf)** (5)* , ***[ccs](https://linux.die.net/man/8/ccs)** (8)*

## Referenced By

**[ccs](https://linux.die.net/man/7/ccs)** (7), **[ccsd](https://linux.die.net/man/8/ccsd)** (8)