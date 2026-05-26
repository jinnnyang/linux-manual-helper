---
title: "signal(7): overview of signals - Linux man page"
source: "https://linux.die.net/man/7/signal"
---

# signal(7) - Linux man page

## Name

signal - overview of signals

## Description

Linux supports both POSIX reliable signals (hereinafter "standard signals") and POSIX real-time signals.

**Signal dispositions**

Each signal has a current *disposition* , which determines how the process behaves when it is delivered the signal.

The entries in the "Action" column of the tables below specify the default disposition for each signal, as follows:
Term

Default action is to terminate the process.

Ign

Default action is to ignore the signal.

Core

Default action is to terminate the process and dump core (see **[core](https://linux.die.net/man/5/core)** (5)).

Stop

Default action is to stop the process.

Cont

Default action is to continue the process if it is currently stopped.
A process can change the disposition of a signal using **[sigaction](https://linux.die.net/man/2/sigaction)** (2) or **[signal](https://linux.die.net/man/2/signal)** (2). (The latter is less portable when establishing a signal handler; see **[signal](https://linux.die.net/man/2/signal)** (2) for details.) Using these system calls, a process can elect one of the following behaviors to occur on delivery of the signal: perform the default action; ignore the signal; or catch the signal with a *signal handler* , a programmer-defined function that is automatically invoked when the signal is delivered. (By default, the signal handler is invoked on the normal process stack. It is possible to arrange that the signal handler uses an alternate stack; see **[sigaltstack](https://linux.die.net/man/2/sigaltstack)** (2) for a discussion of how to do this and when it might be useful.)

The signal disposition is a per-process attribute: in a multithreaded application, the disposition of a particular signal is the same for all threads.

A child created via **[fork](https://linux.die.net/man/2/fork)** (2) inherits a copy of its parent's signal dispositions. During an **[execve](https://linux.die.net/man/2/execve)** (2), the dispositions of handled signals are reset to the default; the dispositions of ignored signals are left unchanged.

**Sending a signal**

The following system calls and library functions allow the caller to send a signal:
**[raise](https://linux.die.net/man/3/raise)** (3)

Sends a signal to the calling thread.

**[kill](https://linux.die.net/man/2/kill)** (2)

Sends a signal to a specified process, to all members of a specified process group, or to all processes on the system.

**[killpg](https://linux.die.net/man/2/killpg)** (2)

Sends a signal to all of the members of a specified process group.

**[pthread_kill](https://linux.die.net/man/3/pthread_kill)** (3)

Sends a signal to a specified POSIX thread in the same process as the caller.

**[tgkill](https://linux.die.net/man/2/tgkill)** (2)

Sends a signal to a specified thread within a specific process. (This is the system call used to implement **[pthread_kill](https://linux.die.net/man/3/pthread_kill)** (3).)

**[sigqueue](https://linux.die.net/man/3/sigqueue)** (3)

Sends a real-time signal with accompanying data to a specified process.

**Waiting for a signal to be caught**

The following system calls suspend execution of the calling process or thread until a signal is caught (or an unhandled signal terminates the process):
**[pause](https://linux.die.net/man/2/pause)** (2)

Suspends execution until any signal is caught.

**[sigsuspend](https://linux.die.net/man/2/sigsuspend)** (2)

Temporarily changes the signal mask (see below) and suspends execution until one of the unmasked signals is caught.

**Synchronously accepting a signal**

Rather than asynchronously catching a signal via a signal handler, it is possible to synchronously accept the signal, that is, to block execution until the signal is delivered, at which point the kernel returns information about the signal to the caller. There are two general ways to do this:
*

**[sigwaitinfo](https://linux.die.net/man/2/sigwaitinfo)** (2), **[sigtimedwait](https://linux.die.net/man/2/sigtimedwait)** (2), and **[sigwait](https://linux.die.net/man/3/sigwait)** (3) suspend execution until one of the signals in a specified set is delivered. Each of these calls returns information about the delivered signal.

*

**[signalfd](https://linux.die.net/man/2/signalfd)** (2) returns a file descriptor that can be used to read information about signals that are delivered to the caller. Each **[read](https://linux.die.net/man/2/read)** (2) from this file descriptor blocks until one of the signals in the set specified in the **[signalfd](https://linux.die.net/man/2/signalfd)** (2) call is delivered to the caller. The buffer returned by **[read](https://linux.die.net/man/2/read)** (2) contains a structure describing the signal.

**Signal mask and pending signals**

A signal may be *blocked* , which means that it will not be delivered until it is later unblocked. Between the time when it is generated and when it is delivered a signal is said to be *pending* .

Each thread in a process has an independent *signal mask* , which indicates the set of signals that the thread is currently blocking. A thread can manipulate its signal mask using **[pthread_sigmask](https://linux.die.net/man/3/pthread_sigmask)** (3). In a traditional single-threaded application, **[sigprocmask](https://linux.die.net/man/2/sigprocmask)** (2) can be used to manipulate the signal mask.

A child created via **[fork](https://linux.die.net/man/2/fork)** (2) inherits a copy of its parent's signal mask; the signal mask is preserved across **[execve](https://linux.die.net/man/2/execve)** (2).

A signal may be generated (and thus pending) for a process as a whole (e.g., when sent using **[kill](https://linux.die.net/man/2/kill)** (2)) or for a specific thread (e.g., certain signals, such as **SIGSEGV** and **SIGFPE** , generated as a consequence of executing a specific machine-language instruction are thread directed, as are signals targeted at a specific thread using **[pthread_kill](https://linux.die.net/man/3/pthread_kill)** (3)). A process-directed signal may be delivered to any one of the threads that does not currently have the signal blocked. If more than one of the threads has the signal unblocked, then the kernel chooses an arbitrary thread to which to deliver the signal.

A thread can obtain the set of signals that it currently has pending using **[sigpending](https://linux.die.net/man/2/sigpending)** (2). This set will consist of the union of the set of pending process-directed signals and the set of signals pending for the calling thread.

A child created via **[fork](https://linux.die.net/man/2/fork)** (2) initially has an empty pending signal set; the pending signal set is preserved across an **[execve](https://linux.die.net/man/2/execve)** (2).

**Standard signals**

Linux supports the standard signals listed below. Several signal numbers are architecture-dependent, as indicated in the "Value" column. (Where three values are given, the first one is usually valid for alpha and sparc, the middle one for x86, arm, and most other architectures, and the last one for mips. (Values for parisc are *not* shown; see the Linux kernel source for signal numbering on that architecture.) A - denotes that a signal is absent on the corresponding architecture.)

First the signals described in the original POSIX.1-1990 standard.
The signals **SIGKILL** and **SIGSTOP** cannot be caught, blocked, or ignored.

Next the signals not in the POSIX.1-1990 standard but described in SUSv2 and POSIX.1-2001.
Up to and including Linux 2.2, the default behavior for **SIGSYS** , **SIGXCPU** , **SIGXFSZ** , and (on architectures other than SPARC and MIPS) **SIGBUS** was to terminate the process (without a core dump). (On some other UNIX systems the default action for **SIGXCPU** and **SIGXFSZ** is to terminate the process without a core dump.) Linux 2.4 conforms to the POSIX.1-2001 requirements for these signals, terminating the process with a core dump.

Next various other signals.
: 
  (Signal 29 is **SIGINFO** / **SIGPWR** on an alpha but **SIGLOST** on a sparc.)
  
  **SIGEMT** is not specified in POSIX.1-2001, but nevertheless appears on most other UNIX systems, where its default action is typically to terminate the process with a core dump.
  
  **SIGPWR** (which is not specified in POSIX.1-2001) is typically ignored by default on those other UNIX systems where it appears.
  
  **SIGIO** (which is not specified in POSIX.1-2001) is ignored by default on several other UNIX systems.
  
  Where defined, **SIGUNUSED** is synonymous with **SIGSYS** on most architectures.
  
  **Real-time signals**

Linux supports real-time signals as originally defined in the POSIX.1b real-time extensions (and now included in POSIX.1-2001). The range of supported real-time signals is defined by the macros **SIGRTMIN** and **SIGRTMAX** . POSIX.1-2001 requires that an implementation support at least **_POSIX_RTSIG_MAX** (8) real-time signals.

The Linux kernel supports a range of 32 different real-time signals, numbered 33 to 64. However, the glibc POSIX threads implementation internally uses two (for NPTL) or three (for LinuxThreads) real-time signals (see **[pthreads](https://linux.die.net/man/7/pthreads)** (7)), and adjusts the value of **SIGRTMIN** suitably (to 34 or 35). Because the range of available real-time signals varies according to the glibc threading implementation (and this variation can occur at run time according to the available kernel and glibc), and indeed the range of real-time signals varies across UNIX systems, programs should *never refer to real-time signals using hard-coded numbers* , but instead should always refer to real-time signals using the notation **SIGRTMIN** +n, and include suitable (run-time) checks that **SIGRTMIN** +n does not exceed **SIGRTMAX** .

Unlike standard signals, real-time signals have no predefined meanings: the entire set of real-time signals can be used for application-defined purposes.

The default action for an unhandled real-time signal is to terminate the receiving process.

Real-time signals are distinguished by the following:
1.

Multiple instances of real-time signals can be queued. By contrast, if multiple instances of a standard signal are delivered while that signal is currently blocked, then only one instance is queued.

2.

If the signal is sent using **[sigqueue](https://linux.die.net/man/3/sigqueue)** (3), an accompanying value (either an integer or a pointer) can be sent with the signal. If the receiving process establishes a handler for this signal using the **SA_SIGINFO** flag to **[sigaction](https://linux.die.net/man/2/sigaction)** (2) then it can obtain this data via the *si_value* field of the *siginfo_t* structure passed as the second argument to the handler. Furthermore, the *si_pid* and *si_uid* fields of this structure can be used to obtain the PID and real user ID of the process sending the signal.

3.

Real-time signals are delivered in a guaranteed order. Multiple real-time signals of the same type are delivered in the order they were sent. If different real-time signals are sent to a process, they are delivered starting with the lowest-numbered signal. (I.e., low-numbered signals have highest priority.) By contrast, if multiple standard signals are pending for a process, the order in which they are delivered is unspecified.
If both standard and real-time signals are pending for a process, POSIX leaves it unspecified which is delivered first. Linux, like many other implementations, gives priority to standard signals in this case.

According to POSIX, an implementation should permit at least **_POSIX_SIGQUEUE_MAX** (32) real-time signals to be queued to a process. However, Linux does things differently. In kernels up to and including 2.6.7, Linux imposes a system-wide limit on the number of queued real-time signals for all processes. This limit can be viewed and (with privilege) changed via the */proc/sys/kernel/rtsig-max* file. A related file, */proc/sys/kernel/rtsig-nr* , can be used to find out how many real-time signals are currently queued. In Linux 2.6.8, these */proc* interfaces were replaced by the **RLIMIT_SIGPENDING** resource limit, which specifies a per-user limit for queued signals; see **[setrlimit](https://linux.die.net/man/2/setrlimit)** (2) for further details.

**Async-signal-safe functions**

A signal handler function must be very careful, since processing elsewhere may be interrupted at some arbitrary point in the execution of the program. POSIX has the concept of "safe function". If a signal interrupts the execution of an unsafe function, and *handler* calls an unsafe function, then the behavior of the program is undefined.

POSIX.1-2004 (also known as POSIX.1-2001 Technical Corrigendum 2) requires an implementation to guarantee that the following functions can be safely called inside a signal handler:
: 
  ```
  _Exit()
  _exit()
  abort()
  accept()
  access()
  aio_error()
  aio_return()
  aio_suspend()
  alarm()
  bind()
  cfgetispeed()
  cfgetospeed()
  cfsetispeed()
  cfsetospeed()
  chdir()
  chmod()
  chown()
  clock_gettime()
  close()
  connect()
  creat()
  dup()
  dup2()
  execle()
  execve()
  fchmod()
  fchown()
  fcntl()
  fdatasync()
  fork()
  fpathconf()
  fstat()
  fsync()
  ftruncate()
  getegid()
  geteuid()
  getgid()
  getgroups()
  getpeername()
  getpgrp()
  getpid()
  getppid()
  getsockname()
  getsockopt()
  getuid()
  kill()
  link()
  listen()
  lseek()
  lstat()
  mkdir()
  mkfifo()
  open()
  pathconf()
  pause()
  pipe()
  poll()
  posix_trace_event()
  pselect()
  raise()
  read()
  readlink()
  recv()
  recvfrom()
  recvmsg()
  rename()
  rmdir()
  select()
  sem_post()
  send()
  sendmsg()
  sendto()
  setgid()
  setpgid()
  setsid()
  setsockopt()
  setuid()
  shutdown()
  sigaction()
  sigaddset()
  sigdelset()
  sigemptyset()
  sigfillset()
  sigismember()
  signal()
  sigpause()
  sigpending()
  sigprocmask()
  sigqueue()
  sigset()
  sigsuspend()
  sleep()
  sockatmark()
  socket()
  socketpair()
  stat()
  symlink()
  sysconf()
  tcdrain()
  tcflow()
  tcflush()
  tcgetattr()
  tcgetpgrp()
  tcsendbreak()
  tcsetattr()
  tcsetpgrp()
  time()
  timer_getoverrun()
  timer_gettime()
  timer_settime()
  times()
  umask()
  uname()
  unlink()
  utime()
  wait()
  waitpid()
  write()
  ```

POSIX.1-2008 removes fpathconf(), pathconf(), and sysconf() from the above list, and adds the following functions:
: 
  ```
  execl()
  execv()
  faccessat()
  fchmodat()
  fchownat()
  fexecve()
  fstatat()
  futimens()
  linkat()
  mkdirat()
  mkfifoat()
  mknod()
  mknodat()
  openat()
  readlinkat()
  renameat()
  symlinkat()
  unlinkat()
  utimensat()
  utimes()
  ```

**Interruption of system calls and library functions by signal handlers**

If a signal handler is invoked while a system call or library function call is blocked, then either:
*

the call is automatically restarted after the signal handler returns; or

*

the call fails with the error **EINTR** .
Which of these two behaviors occurs depends on the interface and whether or not the signal handler was established using the **SA_RESTART** flag (see **[sigaction](https://linux.die.net/man/2/sigaction)** (2)). The details vary across UNIX systems; below, the details for Linux.

If a blocked call to one of the following interfaces is interrupted by a signal handler, then the call will be automatically restarted after the signal handler returns if the **SA_RESTART** flag was used; otherwise the call will fail with the error **EINTR** :
: 
  *
  
  **[read](https://linux.die.net/man/2/read)** (2), **[readv](https://linux.die.net/man/2/readv)** (2), **[write](https://linux.die.net/man/2/write)** (2), **[writev](https://linux.die.net/man/2/writev)** (2), and **[ioctl](https://linux.die.net/man/2/ioctl)** (2) calls on "slow" devices. A "slow" device is one where the I/O call may block for an indefinite time, for example, a terminal, pipe, or socket. (A disk is not a slow device according to this definition.) If an I/O call on a slow device has already transferred some data by the time it is interrupted by a signal handler, then the call will return a success status (normally, the number of bytes transferred).
  
  *
  
  **[open](https://linux.die.net/man/2/open)** (2), if it can block (e.g., when opening a FIFO; see **[fifo](https://linux.die.net/man/7/fifo)** (7)).
  
  *
  
  **[wait](https://linux.die.net/man/2/wait)** (2), **[wait3](https://linux.die.net/man/2/wait3)** (2), **[wait4](https://linux.die.net/man/2/wait4)** (2), **[waitid](https://linux.die.net/man/2/waitid)** (2), and **[waitpid](https://linux.die.net/man/2/waitpid)** (2).
  
  *
  
  Socket interfaces: **[accept](https://linux.die.net/man/2/accept)** (2), **[connect](https://linux.die.net/man/2/connect)** (2), **[recv](https://linux.die.net/man/2/recv)** (2), **[recvfrom](https://linux.die.net/man/2/recvfrom)** (2), **[recvmsg](https://linux.die.net/man/2/recvmsg)** (2), **[send](https://linux.die.net/man/2/send)** (2), **[sendto](https://linux.die.net/man/2/sendto)** (2), and **[sendmsg](https://linux.die.net/man/2/sendmsg)** (2), unless a timeout has been set on the socket (see below).
  
  *
  
  File locking interfaces: **[flock](https://linux.die.net/man/2/flock)** (2) and **[fcntl](https://linux.die.net/man/2/fcntl)** (2) **F_SETLKW** .
: 
  *
  
  POSIX message queue interfaces: **[mq_receive](https://linux.die.net/man/3/mq_receive)** (3), **[mq_timedreceive](https://linux.die.net/man/3/mq_timedreceive)** (3), **[mq_send](https://linux.die.net/man/3/mq_send)** (3), and **[mq_timedsend](https://linux.die.net/man/3/mq_timedsend)** (3).
  
  *
  
  **[futex](https://linux.die.net/man/2/futex)** (2) **FUTEX_WAIT** (since Linux 2.6.22; beforehand, always failed with **EINTR** ).
  
  *
  
  POSIX semaphore interfaces: **[sem_wait](https://linux.die.net/man/3/sem_wait)** (3) and **[sem_timedwait](https://linux.die.net/man/3/sem_timedwait)** (3) (since Linux 2.6.22; beforehand, always failed with **EINTR** ).

The following interfaces are never restarted after being interrupted by a signal handler, regardless of the use of **SA_RESTART** ; they always fail with the error **EINTR** when interrupted by a signal handler:
: 
  *
  
  Socket interfaces, when a timeout has been set on the socket using **[setsockopt](https://linux.die.net/man/2/setsockopt)** (2): **[accept](https://linux.die.net/man/2/accept)** (2), **[recv](https://linux.die.net/man/2/recv)** (2), **[recvfrom](https://linux.die.net/man/2/recvfrom)** (2), and **[recvmsg](https://linux.die.net/man/2/recvmsg)** (2), if a receive timeout ( **SO_RCVTIMEO** ) has been set; **[connect](https://linux.die.net/man/2/connect)** (2), **[send](https://linux.die.net/man/2/send)** (2), **[sendto](https://linux.die.net/man/2/sendto)** (2), and **[sendmsg](https://linux.die.net/man/2/sendmsg)** (2), if a send timeout ( **SO_SNDTIMEO** ) has been set.
  
  *
  
  Interfaces used to wait for signals: **[pause](https://linux.die.net/man/2/pause)** (2), **[sigsuspend](https://linux.die.net/man/2/sigsuspend)** (2), **[sigtimedwait](https://linux.die.net/man/2/sigtimedwait)** (2), and **[sigwaitinfo](https://linux.die.net/man/2/sigwaitinfo)** (2).
  
  *
  
  File descriptor multiplexing interfaces: **[epoll_wait](https://linux.die.net/man/2/epoll_wait)** (2), **[epoll_pwait](https://linux.die.net/man/2/epoll_pwait)** (2), **[poll](https://linux.die.net/man/2/poll)** (2), **[ppoll](https://linux.die.net/man/2/ppoll)** (2), **[select](https://linux.die.net/man/2/select)** (2), and **[pselect](https://linux.die.net/man/2/pselect)** (2).
  
  *
  
  System V IPC interfaces: **[msgrcv](https://linux.die.net/man/2/msgrcv)** (2), **[msgsnd](https://linux.die.net/man/2/msgsnd)** (2), **[semop](https://linux.die.net/man/2/semop)** (2), and **[semtimedop](https://linux.die.net/man/2/semtimedop)** (2).
  
  *
  
  Sleep interfaces: **[clock_nanosleep](https://linux.die.net/man/2/clock_nanosleep)** (2), **[nanosleep](https://linux.die.net/man/2/nanosleep)** (2), and **[usleep](https://linux.die.net/man/3/usleep)** (3).
  
  *
  
  **[read](https://linux.die.net/man/2/read)** (2) from an **[inotify](https://linux.die.net/man/7/inotify)** (7) file descriptor.
  
  *
  
  **[io_getevents](https://linux.die.net/man/2/io_getevents)** (2).

The **[sleep](https://linux.die.net/man/3/sleep)** (3) function is also never restarted if interrupted by a handler, but gives a success return: the number of seconds remaining to sleep.

**Interruption of system calls and library functions by stop signals**

On Linux, even in the absence of signal handlers, certain blocking interfaces can fail with the error **EINTR** after the process is stopped by one of the stop signals and then resumed via **SIGCONT** . This behavior is not sanctioned by POSIX.1, and doesn't occur on other systems.

The Linux interfaces that display this behavior are:
: 
  *
  
  Socket interfaces, when a timeout has been set on the socket using **[setsockopt](https://linux.die.net/man/2/setsockopt)** (2): **[accept](https://linux.die.net/man/2/accept)** (2), **[recv](https://linux.die.net/man/2/recv)** (2), **[recvfrom](https://linux.die.net/man/2/recvfrom)** (2), and **[recvmsg](https://linux.die.net/man/2/recvmsg)** (2), if a receive timeout ( **SO_RCVTIMEO** ) has been set; **[connect](https://linux.die.net/man/2/connect)** (2), **[send](https://linux.die.net/man/2/send)** (2), **[sendto](https://linux.die.net/man/2/sendto)** (2), and **[sendmsg](https://linux.die.net/man/2/sendmsg)** (2), if a send timeout ( **SO_SNDTIMEO** ) has been set.
  
  *
  
  **[epoll_wait](https://linux.die.net/man/2/epoll_wait)** (2), **[epoll_pwait](https://linux.die.net/man/2/epoll_pwait)** (2).
  
  *
  
  **[semop](https://linux.die.net/man/2/semop)** (2), **[semtimedop](https://linux.die.net/man/2/semtimedop)** (2).
  
  *
  
  **[sigtimedwait](https://linux.die.net/man/2/sigtimedwait)** (2), **[sigwaitinfo](https://linux.die.net/man/2/sigwaitinfo)** (2).
  
  *
  
  **[read](https://linux.die.net/man/2/read)** (2) from an **[inotify](https://linux.die.net/man/7/inotify)** (7) file descriptor.
: 
  *
  
  Linux 2.6.21 and earlier: **[futex](https://linux.die.net/man/2/futex)** (2) **FUTEX_WAIT** , **[sem_timedwait](https://linux.die.net/man/3/sem_timedwait)** (3), **[sem_wait](https://linux.die.net/man/3/sem_wait)** (3).
  
  *
  
  Linux 2.6.8 and earlier: **[msgrcv](https://linux.die.net/man/2/msgrcv)** (2), **[msgsnd](https://linux.die.net/man/2/msgsnd)** (2).
  
  *
  
  Linux 2.4 and earlier: **[nanosleep](https://linux.die.net/man/2/nanosleep)** (2).

## Conforming To

POSIX.1, except as noted.

## See Also

**[kill](https://linux.die.net/man/1/kill)** (1), **[getrlimit](https://linux.die.net/man/2/getrlimit)** (2), **[kill](https://linux.die.net/man/2/kill)** (2), **[killpg](https://linux.die.net/man/2/killpg)** (2), **[rt_sigqueueinfo](https://linux.die.net/man/2/rt_sigqueueinfo)** (2), **[setitimer](https://linux.die.net/man/2/setitimer)** (2), **[setrlimit](https://linux.die.net/man/2/setrlimit)** (2), **[sgetmask](https://linux.die.net/man/2/sgetmask)** (2), **[sigaction](https://linux.die.net/man/2/sigaction)** (2), **[sigaltstack](https://linux.die.net/man/2/sigaltstack)** (2), **[signal](https://linux.die.net/man/2/signal)** (2), **[signalfd](https://linux.die.net/man/2/signalfd)** (2), **[sigpending](https://linux.die.net/man/2/sigpending)** (2), **[sigprocmask](https://linux.die.net/man/2/sigprocmask)** (2), **[sigsuspend](https://linux.die.net/man/2/sigsuspend)** (2), **[sigwaitinfo](https://linux.die.net/man/2/sigwaitinfo)** (2), **[abort](https://linux.die.net/man/3/abort)** (3), **[bsd_signal](https://linux.die.net/man/3/bsd_signal)** (3), **[longjmp](https://linux.die.net/man/3/longjmp)** (3), **[raise](https://linux.die.net/man/3/raise)** (3), **[pthread_sigqueue](https://linux.die.net/man/3/pthread_sigqueue)** (3), **[sigqueue](https://linux.die.net/man/3/sigqueue)** (3), **[sigset](https://linux.die.net/man/3/sigset)** (3), **[sigsetops](https://linux.die.net/man/3/sigsetops)** (3), **[sigvec](https://linux.die.net/man/3/sigvec)** (3), **[sigwait](https://linux.die.net/man/3/sigwait)** (3), **[strsignal](https://linux.die.net/man/3/strsignal)** (3), **[sysv_signal](https://linux.die.net/man/3/sysv_signal)** (3), **[core](https://linux.die.net/man/5/core)** (5), **[proc](https://linux.die.net/man/5/proc)** (5), **[pthreads](https://linux.die.net/man/7/pthreads)** (7), **[sigevent](https://linux.die.net/man/7/sigevent)** (7)

## Referenced By

**[accept4](https://linux.die.net/man/2/accept4)** (2), **[aio_suspend](https://linux.die.net/man/3/aio_suspend)** (3), **[close](https://linux.die.net/man/2/close)** (2), **[dup2](https://linux.die.net/man/2/dup2)** (2), **[errno](https://linux.die.net/man/3/errno)** (3), **[intro](https://linux.die.net/man/2/intro)** (2), **[intro](https://linux.die.net/man/3/intro)** (3), **[killpg](https://linux.die.net/man/3/killpg)** (3), **[lsyncd](https://linux.die.net/man/1/lsyncd)** (1), **[lxc-kill](https://linux.die.net/man/1/lxc-kill)** (1), **[pgrep](https://linux.die.net/man/1/pgrep)** (1), **[pmloop](https://linux.die.net/man/3/pmloop)** (3), **[psignal](https://linux.die.net/man/3/psignal)** (3), **[ptrace](https://linux.die.net/man/2/ptrace)** (2), **[s390_runtime_instr](https://linux.die.net/man/2/s390_runtime_instr)** (2), **[scanf](https://linux.die.net/man/3/scanf)** (3), **[sensord](https://linux.die.net/man/8/sensord)** (8), **[sigblock](https://linux.die.net/man/2/sigblock)** (2), **[sigqueue](https://linux.die.net/man/2/sigqueue)** (2), **[sigreturn](https://linux.die.net/man/2/sigreturn)** (2), **[skill](https://linux.die.net/man/1/skill)** (1), **[spu_run](https://linux.die.net/man/2/spu_run)** (2), **[syscalls](https://linux.die.net/man/2/syscalls)** (2), **[timer_create](https://linux.die.net/man/2/timer_create)** (2), **[timer_getoverrun](https://linux.die.net/man/2/timer_getoverrun)** (2), **[truncate](https://linux.die.net/man/2/truncate)** (2), **[vnstatd](https://linux.die.net/man/1/vnstatd)** (1)