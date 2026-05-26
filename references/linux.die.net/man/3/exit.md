---
title: "exit(3): cause normal process termination - Linux man page"
source: "https://linux.die.net/man/3/exit"
---

# exit(3) - Linux man page

## Name

exit - cause normal process termination

## Synopsis

```
#include <stdlib.h>
void exit(int status);
```

## Description

The **exit** () function causes normal process termination and the value of *status & 0377* is returned to the parent (see ***[wait](https://linux.die.net/man/2/wait)** (2)* ).

All functions registered with ***[atexit](https://linux.die.net/man/3/atexit)** (3)* and ***[on_exit](https://linux.die.net/man/3/on_exit)** (3)* are called, in the reverse order of their registration. (It is possible for one of these functions to use ***[atexit](https://linux.die.net/man/3/atexit)** (3)* or ***[on_exit](https://linux.die.net/man/3/on_exit)** (3)* to register an additional function to be executed during exit processing; the new registration is added to the front of the list of functions that remain to be called.) If one of these functions does not return (e.g., it calls **[_exit](https://linux.die.net/man/2/_exit)** (2), or kills itself with a signal), then none of the remaining functions is called, and further exit processing (in particular, flushing of ***[stdio](https://linux.die.net/man/3/stdio)** (3)* streams) is abandoned. If a function has been registered multiple times using ***[atexit](https://linux.die.net/man/3/atexit)** (3)* or ***[on_exit](https://linux.die.net/man/3/on_exit)** (3)* , then it is called as many times as it was registered.

All open ***[stdio](https://linux.die.net/man/3/stdio)** (3)* streams are flushed and closed. Files created by ***[tmpfile](https://linux.die.net/man/3/tmpfile)** (3)* are removed.

The C standard specifies two constants, **EXIT_SUCCESS** and **EXIT_FAILURE** , that may be passed to **exit** () to indicate successful or unsuccessful termination, respectively.

## Return Value

The **exit** () function does not return.

## Conforming to

SVr4, 4.3BSD, POSIX.1-2001, C89, C99.

## Notes

It is undefined what happens if one of the functions registered using ***[atexit](https://linux.die.net/man/3/atexit)** (3)* and ***[on_exit](https://linux.die.net/man/3/on_exit)** (3)* calls either **exit** () or ***[longjmp](https://linux.die.net/man/3/longjmp)** (3)* . Note that a call to ***[execve](https://linux.die.net/man/2/execve)** (2)* removes registrations created using ***[atexit](https://linux.die.net/man/3/atexit)** (3)* and ***[on_exit](https://linux.die.net/man/3/on_exit)** (3)* .

The use of **EXIT_SUCCESS** and **EXIT_FAILURE** is slightly more portable (to non-UNIX environments) than the use of 0 and some nonzero value like 1 or -1. In particular, VMS uses a different convention.

BSD has attempted to standardize exit codes; see the file *<[sysexits.h](https://linux.die.net/include/sysexits.h)>* .

After **exit** (), the exit status must be transmitted to the parent process. There are three cases. If the parent has set **SA_NOCLDWAIT** , or has set the **SIGCHLD** handler to **SIG_IGN** , the status is discarded. If the parent was waiting on the child it is notified of the exit status. In both cases the exiting process dies immediately. If the parent has not indicated that it is not interested in the exit status, but is not waiting, the exiting process turns into a "zombie" process (which is nothing but a container for the single byte representing the exit status) so that the parent can learn the exit status when it later calls one of the ***[wait](https://linux.die.net/man/2/wait)** (2)* functions.

If the implementation supports the **SIGCHLD** signal, this signal is sent to the parent. If the parent has set **SA_NOCLDWAIT** , it is undefined whether a **SIGCHLD** signal is sent.

If the process is a session leader and its controlling terminal is the controlling terminal of the session, then each process in the foreground process group of this controlling terminal is sent a **SIGHUP** signal, and the terminal is disassociated from this session, allowing it to be acquired by a new controlling process.

If the exit of the process causes a process group to become orphaned, and if any member of the newly orphaned process group is stopped, then a **SIGHUP** signal followed by a **SIGCONT** signal will be sent to each process in this process group. See ***[setpgid](https://linux.die.net/man/2/setpgid)** (2)* for an explanation of orphaned process groups.

## See Also

**[_exit](https://linux.die.net/man/2/_exit)** (2), ***[setpgid](https://linux.die.net/man/2/setpgid)** (2)* , ***[wait](https://linux.die.net/man/2/wait)** (2)* , ***[atexit](https://linux.die.net/man/3/atexit)** (3)* , ***[on_exit](https://linux.die.net/man/3/on_exit)** (3)* , ***[tmpfile](https://linux.die.net/man/3/tmpfile)** (3)*

## Referenced By

**[abort](https://linux.die.net/man/3/abort)** (3), **[assert](https://linux.die.net/man/3/assert)** (3), **[assert_perror](https://linux.die.net/man/3/assert_perror)** (3), **[bsqldb](https://linux.die.net/man/1/bsqldb)** (1), **[err](https://linux.die.net/man/3/err)** (3), **[error](https://linux.die.net/man/3/error)** (3), **[exit](https://linux.die.net/man/2/exit)** (2), **[expect](https://linux.die.net/man/1/expect)** (1), **[explain_exit](https://linux.die.net/man/3/explain_exit)** (3), **[fisql](https://linux.die.net/man/1/fisql)** (1), **[git-bisect](https://linux.die.net/man/1/git-bisect)** (1), **[glutleavemainloop](https://linux.die.net/man/3/glutleavemainloop)** (3), **[guestfs](https://linux.die.net/man/3/guestfs)** (3), **[iv_fd](https://linux.die.net/man/3/iv_fd)** (3), **[iv_thread](https://linux.die.net/man/3/iv_thread)** (3), **[kexit](https://linux.die.net/man/2/kexit)** (2), **[kill](https://linux.die.net/man/2/kill)** (2), **[pth](https://linux.die.net/man/3/pth)** (3), **[pthread_create](https://linux.die.net/man/3/pthread_create)** (3), **[pthread_detach](https://linux.die.net/man/3/pthread_detach)** (3), **[pthread_exit](https://linux.die.net/man/3/pthread_exit)** (3), **[stdin](https://linux.die.net/man/3/stdin)** (3), **[vfork](https://linux.die.net/man/2/vfork)** (2)