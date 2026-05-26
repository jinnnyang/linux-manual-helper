---
title: lpdetach(2) - Linux man page
source: "https://linux.die.net/man/2/lpdetach"
---

# lpdetach(2) - Linux man page

## Name

lpattach, lpdetach - Attach, detach a LAM process from remote process management.

## Synopsis

int lpattach (char *name);  
int lpdetach (int pid, int status);

## Description

Remote process management allows a process to be selected by other processes throughout the multicomputer for control or monitoring in such functions as ***[rpdoom](https://linux.die.net/man/2/rpdoom)** (2)* , ***[rpstate](https://linux.die.net/man/2/rpstate)** (2)* and ***[rpspawn](https://linux.die.net/man/2/rpspawn)** (2)* .

The *name* argument helps identify the process. It is useful to choose the program name, as found in argv[0], for this argument. The name will be seen in the output of the ***[state](https://linux.die.net/man/1/state)** (1)* command. *lpattach()* is called by ***[kenter](https://linux.die.net/man/2/kenter)** (2)* and is not typically called directly.

The function *lpdetach()* makes a LAM process inaccessible to remote process management and should be called just prior to process termination. The *status* argument is an exit code. If a parent process is waiting for the calling process to terminate, *lpdetach()* will pass the termination status back to the parent. *lpdetach()* is called by ***[kexit](https://linux.die.net/man/2/kexit)** (2)* and is not typically called directly.

The *pid* argument makes it possible for one process to remove another from remote process management. This is intended as an emergency clean-up measure. The normal value for this argument is 0, which indicates the action is to be taken on the calling process.

## Errors

ENOPDESCRIPTORS
: The remote process descriptor table is full.

ENOTPROCESS
: The process whose process identifier was passed to *lpdetach()* is not currently being managed.

## See Also

***[rpdoom](https://linux.die.net/man/2/rpdoom)** (2)* , ***[rpstate](https://linux.die.net/man/2/rpstate)** (2)*

## Referenced By

**[rpwait](https://linux.die.net/man/2/rpwait)** (2)