---
title: "sigqueue(3): queue signal/data to process - Linux man page"
source: "https://linux.die.net/man/3/sigqueue"
---

# sigqueue(3) - Linux man page

## Name

sigqueue - queue a signal and data to a process

## Synopsis

**#include <[signal.h](https://linux.die.net/include/signal.h)>**

**int sigqueue(pid_t** *pid* **, int** *sig* **, const union sigval** *value* **);**

Feature Test Macro Requirements for glibc (see **[feature_test_macros](https://linux.die.net/man/7/feature_test_macros)** (7)):

**sigqueue** (): _POSIX_C_SOURCE >= 199309L

## Description

**sigqueue** () sends the signal specified in *sig* to the process whose PID is given in *pid* . The permissions required to send a signal are the same as for **[kill](https://linux.die.net/man/2/kill)** (2). As with **[kill](https://linux.die.net/man/2/kill)** (2), the null signal (0) can be used to check if a process with a given PID exists.

The *value* argument is used to specify an accompanying item of data (either an integer or a pointer value) to be sent with the signal, and has the following type:

: 
  ```
  union sigval {
      int   sival_int;
      void *sival_ptr;
  };
  ```

If the receiving process has installed a handler for this signal using the **SA_SIGINFO** flag to **[sigaction](https://linux.die.net/man/2/sigaction)** (2), then it can obtain this data via the *si_value* field of the *siginfo_t* structure passed as the second argument to the handler. Furthermore, the *si_code* field of that structure will be set to **SI_QUEUE** .

## Return Value

On success, **sigqueue** () returns 0, indicating that the signal was successfully queued to the receiving process. Otherwise -1 is returned and *errno* is set to indicate the error.

## Errors

**EAGAIN**

The limit of signals which may be queued has been reached. (See **[signal](https://linux.die.net/man/7/signal)** (7) for further information.)

**EINVAL**

*sig* was invalid.

**EPERM**

The process does not have permission to send the signal to the receiving process. For the required permissions, see **[kill](https://linux.die.net/man/2/kill)** (2).

**ESRCH**

No process has a PID matching *pid* .

## Versions

This system call first appeared in Linux 2.2.

## Conforming To

POSIX.1-2001.

## Notes

If this function results in the sending of a signal to the process that invoked it, and that signal was not blocked by the calling thread, and no other threads were willing to handle this signal (either by having it unblocked, or by waiting for it using **[sigwait](https://linux.die.net/man/3/sigwait)** (3)), then at least some signal must be delivered to this thread before this function returns.

On Linux, this function is implemented using the **[rt_sigqueueinfo](https://linux.die.net/man/2/rt_sigqueueinfo)** (2) system call. The system call differs in its third argument, which is the *siginfo_t* structure that will be supplied to the receiving process's signal handler or returned by the receiving process's **[sigtimedwait](https://linux.die.net/man/2/sigtimedwait)** (2) call. Inside the glibc **sigqueue** () wrapper, this argument, *uinfo* , is initialized as follows:

: 
  ```
  uinfo.si_signo = sig;      /* argument supplied to sigqueue() */
  uinfo.si_code = SI_QUEUE;
  uinfo.si_pid = getpid();   /* Process ID of sender */
  uinfo.si_uid = getuid();   /* Real UID of sender */
  uinfo.si_value = val;      /* argument supplied to sigqueue() */
  ```

## See Also

**[kill](https://linux.die.net/man/2/kill)** (2), **[rt_sigqueueinfo](https://linux.die.net/man/2/rt_sigqueueinfo)** (2), **[sigaction](https://linux.die.net/man/2/sigaction)** (2), **[signal](https://linux.die.net/man/2/signal)** (2), **[pthread_sigqueue](https://linux.die.net/man/3/pthread_sigqueue)** (3), **[sigwait](https://linux.die.net/man/3/sigwait)** (3), **[signal](https://linux.die.net/man/7/signal)** (7)

## Referenced By

**[credentials](https://linux.die.net/man/7/credentials)** (7), **[getrlimit](https://linux.die.net/man/2/getrlimit)** (2), **[psignal](https://linux.die.net/man/3/psignal)** (3), **[ptrace](https://linux.die.net/man/2/ptrace)** (2), **[signalfd](https://linux.die.net/man/2/signalfd)** (2), **[sigprocmask](https://linux.die.net/man/2/sigprocmask)** (2)