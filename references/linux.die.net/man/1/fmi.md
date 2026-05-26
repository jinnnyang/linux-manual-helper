---
title: fmi(1) - Linux man page
source: "https://linux.die.net/man/1/fmi"
---

# fmi(1) - Linux man page

## Name

fmi

- FSM state miminization

## Synopsis

**fmi** [ *-V* ] *input_file output_file*

## Description

Made to run on FSM descriptions, **fmi** supports the same subset of VHDL as syf (for further informations about this subset see **[syf](https://linux.die.net/man/1/syf)** (1) and **[fsm](https://linux.die.net/man/5/fsm)** (5)). **fmi** uses a Reduced Ordered Binary Decision Diagrams representation and identifies equivalent states. After this step, it drives a new FSM where all equivalent states are replaced by a single state.  
As a restriction **fmi** doesn't handle don't cares (as this much more difficult).

## Environment Variables

*MBK_WORK_LIB* gives the path of the FSM description. The default value is the current directory.

*MBK_CATA_LIB* gives some auxiliary pathes for the FSM descriptions. The default value is the current directory.

## Options

-V Sets verbose mode on. Each step of the minimization is displayed on the standard output.

## Example

fmi digi digi_min

## See Also

**syf** (1), **fsp** (1), **fsm** (5), **xfsm** (1).