---
title: "kill(2): send signal to process - Linux man page"
source: "https://linux.die.net/man/2/kill"
---

# kill(2) - Linux man page

## Name

kill - send signal to a process

## Synopsis

```
#include <sys/types.h>
#include <signal.h>

int kill(pid_t   pid  , int   sig  );
```

Feature Test Macro Requirements for glibc (see **[feature_test_macros](https://linux.die.net/man/7/feature_test_macros)** (7)):

**kill** (): _POSIX_C_SOURCE >= 1 || _XOPEN_SOURCE || _POSIX_SOURCE

## Description

The **kill** () system call can be used to send any signal to any process group or process.

If *pid* is positive, then signal *sig* is sent to the process with the ID specified by *pid* .

If *pid* equals 0, then *sig* is sent to every process in the process group of the calling process.

If *pid* equals -1, then *sig* is sent to every process for which the calling process has permission to send signals, except for process 1 ( *init* ), but see below.

If *pid* is less than -1, then *sig* is sent to every process in the process group whose ID is *-pid* .

If *sig* is 0, then no signal is sent, but error checking is still performed; this can be used to check for the existence of a process ID or process group ID.

For a process to have permission to send a signal it must either be privileged (under Linux: have the **CAP_KILL** capability), or the real or effective user ID of the sending process must equal the real or saved set-user-ID of the target process. In the case of **SIGCONT** it suffices when the sending and receiving processes belong to the same session.

## Return Value

On success (at least one signal was sent), zero is returned. On error, -1 is returned, and *errno* is set appropriately.

## Errors

**EINVAL**

An invalid signal was specified.

**EPERM**

The process does not have permission to send the signal to any of the target processes.

**ESRCH**

The pid or process group does not exist. Note that an existing process might be a zombie, a process which already committed termination, but has not yet been **[wait](https://linux.die.net/man/2/wait)** (2)ed for.

## Conforming To

SVr4, 4.3BSD, POSIX.1-2001.

## Notes

The only signals that can be sent to process ID 1, the *init* process, are those for which *init* has explicitly installed signal handlers. This is done to assure the system is not brought down accidentally.

POSIX.1-2001 requires that *kill(-1,sig)* send *sig* to all processes that the calling process may send signals to, except possibly for some implementation-defined system processes. Linux allows a process to signal itself, but on Linux the call *kill(-1,sig)* does not signal the calling process.

POSIX.1-2001 requires that if a process sends a signal to itself, and the sending thread does not have the signal blocked, and no other thread has it unblocked or is waiting for it in **[sigwait](https://linux.die.net/man/3/sigwait)** (3), at least one unblocked signal must be delivered to the sending thread before the **kill** () returns.

**Linux notes**

Across different kernel versions, Linux has enforced different rules for the permissions required for an unprivileged process to send a signal to another process. In kernels 1.0 to 1.2.2, a signal could be sent if the effective user ID of the sender matched that of the receiver, or the real user ID of the sender matched that of the receiver. From kernel 1.2.3 until 1.3.77, a signal could be sent if the effective user ID of the sender matched either the real or effective user ID of the receiver. The current rules, which conform to POSIX.1-2001, were adopted in kernel 1.3.78.

## Bugs

In 2.6 kernels up to and including 2.6.7, there was a bug that meant that when sending signals to a process group, **kill** () failed with the error **EPERM** if the caller did not have permission to send the signal to *any* (rather than *all* ) of the members of the process group. Notwithstanding this error return, the signal was still delivered to all of the processes for which the caller had permission to signal.

## See Also

**[_exit](https://linux.die.net/man/2/_exit)** (2), **[killpg](https://linux.die.net/man/2/killpg)** (2), **[signal](https://linux.die.net/man/2/signal)** (2), **[tkill](https://linux.die.net/man/2/tkill)** (2), **[exit](https://linux.die.net/man/3/exit)** (3), **[sigqueue](https://linux.die.net/man/3/sigqueue)** (3), **[capabilities](https://linux.die.net/man/7/capabilities)** (7), **[credentials](https://linux.die.net/man/7/credentials)** (7), **[signal](https://linux.die.net/man/7/signal)** (7)

## Referenced By

**[clone](https://linux.die.net/man/2/clone)** (2), **[cpuset](https://linux.die.net/man/7/cpuset)** (7), **[exit](https://linux.die.net/man/2/exit)** (2), **[explain](https://linux.die.net/man/1/explain)** (1), **[explain](https://linux.die.net/man/3/explain)** (3), **[explain_kill](https://linux.die.net/man/3/explain_kill)** (3), **[explain_kill_or_die](https://linux.die.net/man/3/explain_kill_or_die)** (3), **[fcntl](https://linux.die.net/man/2/fcntl)** (2), **[fuser](https://linux.die.net/man/1/fuser)** (1), **[getpid](https://linux.die.net/man/2/getpid)** (2), **[getrlimit](https://linux.die.net/man/2/getrlimit)** (2), **[kill](https://linux.die.net/man/1/kill)** (1), **[killall](https://linux.die.net/man/1/killall)** (1), **[killpg](https://linux.die.net/man/3/killpg)** (3), **[objcmdwrite](https://linux.die.net/man/3/objcmdwrite)** (3), **[pause](https://linux.die.net/man/2/pause)** (2), **[perlfunc](https://linux.die.net/man/1/perlfunc)** (1), **[pgrep](https://linux.die.net/man/1/pgrep)** (1), **[psignal](https://linux.die.net/man/3/psignal)** (3), **[pth](https://linux.die.net/man/3/pth)** (3), **[pthread_kill](https://linux.die.net/man/3/pthread_kill)** (3), **[pthreads](https://linux.die.net/man/7/pthreads)** (7), **[ptrace](https://linux.die.net/man/2/ptrace)** (2), **[raise](https://linux.die.net/man/3/raise)** (3), **[rt_sigqueueinfo](https://linux.die.net/man/2/rt_sigqueueinfo)** (2), **[setfsgid](https://linux.die.net/man/2/setfsgid)** (2), **[setfsuid](https://linux.die.net/man/2/setfsuid)** (2), **[shellout](https://linux.die.net/man/3/shellout)** (3), **[sigaction](https://linux.die.net/man/2/sigaction)** (2), **[sigblock](https://linux.die.net/man/2/sigblock)** (2), **[sigpause](https://linux.die.net/man/2/sigpause)** (2), **[sigpause](https://linux.die.net/man/3/sigpause)** (3), **[sigpending](https://linux.die.net/man/2/sigpending)** (2), **[sigprocmask](https://linux.die.net/man/2/sigprocmask)** (2), **[sigqueue](https://linux.die.net/man/2/sigqueue)** (2), **[sigreturn](https://linux.die.net/man/2/sigreturn)** (2), **[sigset](https://linux.die.net/man/3/sigset)** (3), **[sigsuspend](https://linux.die.net/man/2/sigsuspend)** (2), **[sigtimedwait](https://linux.die.net/man/2/sigtimedwait)** (2), **[sigvec](https://linux.die.net/man/3/sigvec)** (3), **[skill](https://linux.die.net/man/1/skill)** (1), **[ssignal](https://linux.die.net/man/3/ssignal)** (3), **[strace](https://linux.die.net/man/1/strace)** (1), **[tgkill](https://linux.die.net/man/2/tgkill)** (2)