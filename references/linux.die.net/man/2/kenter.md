---
title: "kenter(2): Enter process into LAM session - Linux man page"
source: "https://linux.die.net/man/2/kenter"
---

# kenter(2) - Linux man page

## Name

kenter - Enter process into LAM session.

## C Synopsis

int kenter (char *name, int priority);

## Fortran Synopsis

subroutine KENTR (name, priority, ierr)  
character name*(*)  
integer priority, ierr

## Description

*kenter()* is the first function a LAM process must call to subsequently use LAM services. By calling underlying functions, *kenter()* accomplishes three important tasks. It initializes all relevant LAM data structures, particularly those for communication with the LAM daemon (see ***[kinit](https://linux.die.net/man/2/kinit)** (2)* ). It registers with the local LAM daemon and sets the message synchronizing priority (see ***[kattach](https://linux.die.net/man/2/kattach)** (2)* ). It also establishes a readable name by which the process can be remotely monitored and controlled (see ***[lpattach](https://linux.die.net/man/2/lpattach)** (2)* ).

The *name* argument should be the name of the program (argv[0] is recommended) and becomes a convenient recognition string in the output of the ***[state](https://linux.die.net/man/1/state)** (1)* command. It is not used for any type of synchronization.

### Process Scheduling

LAM processes are scheduled by the host operating system. The *priority* argument determines which process will be synchronized first when many are blocked on the same message event and type (see ***[ksend](https://linux.die.net/man/2/ksend)** (2)* ). The highest priority process is always favoured.

The LAM daemon works like a server. By not replying to a message passing request, it can effectively block a process from running. The daemon will also attempt to preempt a running process when delivering a LAM signal (see ***[kdoom](https://linux.die.net/man/2/kdoom)** (2)* ).

## Errors

ENOKERNEL
: LAM is not running on the local node.

ENOKDESCRIPTORS
: The LAM daemon ran out of process descriptors.

## See Also

***[kinit](https://linux.die.net/man/2/kinit)** (2)* , ***[kattach](https://linux.die.net/man/2/kattach)** (2)* , ***[lpattach](https://linux.die.net/man/2/lpattach)** (2)*

## Referenced By

**[kcreate](https://linux.die.net/man/2/kcreate)** (2), **[kexit](https://linux.die.net/man/2/kexit)** (2), **[kstate](https://linux.die.net/man/2/kstate)** (2), **[lpdetach](https://linux.die.net/man/2/lpdetach)** (2), **[rpstate](https://linux.die.net/man/2/rpstate)** (2)