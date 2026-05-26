---
title: "dshbak(1): format output from pdsh command - Linux man page"
source: "https://linux.die.net/man/1/dshbak"
---

# dshbak(1) - Linux man page

## Name

dshbak - format output from pdsh command

## Synopsis

**dshbak** [ *OPTION* ]..

## Description

The **dshbak** program formats **pdsh** pdsh output for humans. Output from each node is consolidated, the leading " *node:* " is stripped, and a header block with the node name is added. If the *-c* option is specified, nodes with identical output are not displayed twice; instead, the header will contain a list of nodes. The list of nodes is further compressed into node ranges if the node names have a numeric suffix.

## Options

**-h**
: Display a summary of command line options.

**-c**
: Do not display identical output from nodes twice. Instead, print the list of nodes with matching output in the header block.

**-d** *DIR*
: Write consolidated node output to separate files in output directory *DIR* . Any existing files will be overwritten.

**-f**
: With *-d* , force creation of specified *DIR* .

## Origin

A rewrite of IBM ***dshbak** (1)* by Jim Garlick  
<[garlick@llnl.gov](mailto:garlick@llnl.gov)> on LLNL's ASCI Blue-Pacific IBM SP system.

## See Also

***[pdsh](https://linux.die.net/man/1/pdsh)** (1)*

***[http://pdsh.googlecode.com](http://pdsh.googlecode.com/)***