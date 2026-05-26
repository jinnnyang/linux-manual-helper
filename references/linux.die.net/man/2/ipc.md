---
title: "ipc(2): System V IPC system calls - Linux man page"
source: "https://linux.die.net/man/2/ipc"
---

# ipc(2) - Linux man page

## Name

ipc - System V IPC system calls

## Synopsis

```
int ipc(unsigned int call, int first, int secondint " third ,
        void *ptr, long fifth);
```

## Description

**ipc** () is a common kernel entry point for the System V IPC calls for messages, semaphores, and shared memory. *call* determines which IPC function to invoke; the other arguments are passed through to the appropriate call.

User programs should call the appropriate functions by their usual names. Only standard library implementors and kernel hackers need to know about **ipc** ().

## Conforming to

**ipc** () is Linux-specific, and should not be used in programs intended to be portable.

## Notes

On some architectures--for example x86-64 and ARM--there is no **ipc** () system call; instead ***[msgctl](https://linux.die.net/man/2/msgctl)** (2)* , ***[semctl](https://linux.die.net/man/2/semctl)** (2)* , ***[shmctl](https://linux.die.net/man/2/shmctl)** (2)* , and so on really are implemented as separate system calls.

## See Also

***[msgctl](https://linux.die.net/man/2/msgctl)** (2)* , ***[msgget](https://linux.die.net/man/2/msgget)** (2)* , ***[msgrcv](https://linux.die.net/man/2/msgrcv)** (2)* , ***[msgsnd](https://linux.die.net/man/2/msgsnd)** (2)* , ***[semctl](https://linux.die.net/man/2/semctl)** (2)* , ***[semget](https://linux.die.net/man/2/semget)** (2)* , ***[semop](https://linux.die.net/man/2/semop)** (2)* , ***[semtimedop](https://linux.die.net/man/2/semtimedop)** (2)* , ***[shmat](https://linux.die.net/man/2/shmat)** (2)* , ***[shmctl](https://linux.die.net/man/2/shmctl)** (2)* , ***[shmdt](https://linux.die.net/man/2/shmdt)** (2)* , ***[shmget](https://linux.die.net/man/2/shmget)** (2)*

## Referenced By

**[svipc](https://linux.die.net/man/7/svipc)** (7), **[syscalls](https://linux.die.net/man/2/syscalls)** (2), **[unimplemented](https://linux.die.net/man/2/unimplemented)** (2)