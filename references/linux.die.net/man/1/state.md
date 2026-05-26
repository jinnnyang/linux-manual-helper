---
title: "state(1): Report status of LAM processes - Linux man pagetemu"
source: "https://linux.die.net/man/1/state"
---

# state(1) - Linux man page

## Name

state - Report status of LAM processes.

## Syntax

state [-ghklt] <nodes> [<processes>]

## Options

**-g**
: Print information on system and application processes.

**-h**
: Print the command help menu.

**-k**
: Only obtain kernel information on local kernel processes.

**-l**
: Print supplementary information.

**-t**
: Print information on system processes only.

## Description

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEOtFBKRYt7m-Gmy6s47hEr0&pixel=true) ![https://img.kwcdn.com/product/fancy/90aca99a-2ed6-4ca9-abfa-c9c3f714eb76.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/90aca99a-2ed6-4ca9-abfa-c9c3f714eb76.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/637900a2/344274e5-4d39-49f6-b504-eaa2ecb6522d/d7d70d31da89d31caf9e99a2c81bd7ed.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/637900a2/344274e5-4d39-49f6-b504-eaa2ecb6522d/d7d70d31da89d31caf9e99a2c81bd7ed.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/algo_check/auto/99def3b6457b842f3e98773b733849cb_1748555345323.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/algo_check/auto/99def3b6457b842f3e98773b733849cb_1748555345323.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/b3307394-d7de-4ccd-bbbf-fe630fe0576e.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/b3307394-d7de-4ccd-bbbf-fe630fe0576e.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaQOzSE7f0BxJ3ORaTu6pOY3-rFF6WD9cYXOLLaERyYHdDwXaVU1PSyQM4mm-evcSb_h4cmAMgQBsn_Os0D2s4Q657EA-A) Most MPI users will probably not need to use the *state* command; see ***[mpimsg](https://linux.die.net/man/1/mpimsg)** (1)* and ***[mpitask](https://linux.die.net/man/1/mpitask)** (1)* . This command is only installed if LAM/MPI was configured with the *--with-trillium* switch.

If no process selection is given on the command line, one line of status will be printed for every process on each specified node.

In default mode, information is organized under the following headings:

NODE
: the nodeid on which the process is running

INDEX
: the LAM process index

PID
: the process identifier from the underlying operating system

KPRI
: the LAM kernel priority

KSTATE
: the LAM kernel execution status:

R
: running - unencumbered by LAM

BR
: blocked receiving - The blocked message event and type are also displayed.

BS
: blocked sending - The blocked message event and type are also displayed.

F

no longer a LAM process

PROGRAM
: the program filename

With the *-l* option, *state* prints signal information instead of execution status.

SIGS
: all pending but undelivered LAM signals

Some event/type combinations are used by the system to implement client/server requests or to implement other message passing libraries. Where possible, *state* replaces these numbers with the name of the function that caused the current execution state. In general, the information provided by *state* is low-level and geared toward LAM system programmers. MPI programmers are expected to use ***[mpitask](https://linux.die.net/man/1/mpitask)** (1)* to monitor the state of MPI processes.

### Kernel Processes

A process must call ***[kenter](https://linux.die.net/man/2/kenter)** (2)* or be created by ***[loadgo](https://linux.die.net/man/1/loadgo)** (1)* in order to be directly visible to *state* . In other cases, limited monitoring is possible in one of two ways. If a process identifier is given, the kernel on each specified node will be consulted for kernel information ( ***[kstate](https://linux.die.net/man/2/kstate)** (2)* ). On the local node (use node specifier *h* ) a process can be watched without the assistance of the process management daemon by giving the process identifier and the *-k* option.

## Examples

state n0-7
: Display the status of all application processes on nodes 0 through 7.

state n7 i4
: Display the status of LAM process index 4 on node 7.

## Diagnostics

If no processes are found, only the title line is displayed.

## See Also

***[loadgo](https://linux.die.net/man/1/loadgo)** (1)* , ***[mpimsg](https://linux.die.net/man/1/mpimsg)** (1)* , ***[mpitask](https://linux.die.net/man/1/mpitask)** (1)* , ***[doom](https://linux.die.net/man/1/doom)** (1)* , ***[bfstate](https://linux.die.net/man/1/bfstate)** (1)*

## Referenced By

**[lpdetach](https://linux.die.net/man/2/lpdetach)** (2), **[stone](https://linux.die.net/man/3/stone)** (3)