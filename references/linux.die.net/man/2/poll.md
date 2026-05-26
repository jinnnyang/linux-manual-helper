---
title: "poll(2): wait for some event on file descriptor - Linux man page"
source: "https://linux.die.net/man/2/poll"
---

# poll(2) - Linux man page

## Name

poll, ppoll - wait for some event on a file descriptor

## Synopsis

```
#include <poll.h>

int poll(struct pollfd *  fds  , nfds_t   nfds  , int   timeout  );

#define _GNU_SOURCE          /* See  feature_test_macros (7) */
 #include <poll.h>

int ppoll(struct pollfd *  fds  , nfds_t   nfds  ,
        const struct timespec *  timeout_ts  , const sigset_t *  sigmask  );
```

## Description

**poll** () performs a similar task to **[select](https://linux.die.net/man/2/select)** (2): it waits for one of a set of file descriptors to become ready to perform I/O.

The set of file descriptors to be monitored is specified in the *fds* argument, which is an array of structures of the following form:

: 
  ```
  struct pollfd {
      int   fd;         /* file descriptor */
      short events;     /* requested events */
      short revents;    /* returned events */
  };
  ```

The caller should specify the number of items in the *fds* array in *nfds* .

The field *fd* contains a file descriptor for an open file. If this field is negative, then the corresponding *events* field is ignored and the *revents* field returns zero. (This provides an easy way of ignoring a file descriptor for a single **poll** () call: simply negate the *fd* field.)

The field *events* is an input parameter, a bit mask specifying the events the application is interested in for the file descriptor *fd* . If this field is specified as zero, then all events are ignored for *fd* and *revents* returns zero.

The field *revents* is an output parameter, filled by the kernel with the events that actually occurred. The bits returned in *revents* can include any of those specified in *events* , or one of the values **POLLERR** , **POLLHUP** , or **POLLNVAL** . (These three bits are meaningless in the *events* field, and will be set in the *revents* field whenever the corresponding condition is true.)

If none of the events requested (and no error) has occurred for any of the file descriptors, then **poll** () blocks until one of the events occurs.

The *timeout* argument specifies the minimum number of milliseconds that **poll** () will block. (This interval will be rounded up to the system clock granularity, and kernel scheduling delays mean that the blocking interval may overrun by a small amount.) Specifying a negative value in *timeout* means an infinite timeout. Specifying a *timeout* of zero causes **poll** () to return immediately, even if no file descriptors are ready.

The bits that may be set/returned in *events* and *revents* are defined in *<[poll.h](https://linux.die.net/include/poll.h)>* :
: 
  **POLLIN**
  
  There is data to read.
: **POLLPRI**

There is urgent data to read (e.g., out-of-band data on TCP socket; pseudoterminal master in packet mode has seen state change in slave).

: **POLLOUT**

Writing now will not block.

: **POLLRDHUP** (since Linux 2.6.17)

Stream socket peer closed connection, or shut down writing half of connection. The **_GNU_SOURCE** feature test macro must be defined (before including *any* header files) in order to obtain this definition.

: **POLLERR**

Error condition (output only).

: **POLLHUP**

Hang up (output only).

: **POLLNVAL**

Invalid request: *fd* not open (output only).

When compiling with **_XOPEN_SOURCE** defined, one also has the following, which convey no further information beyond the bits listed above:
: **POLLRDNORM**

Equivalent to **POLLIN** .

: **POLLRDBAND**

Priority band data can be read (generally unused on Linux).

: **POLLWRNORM**

Equivalent to **POLLOUT** .

: **POLLWRBAND**

Priority data may be written.

Linux also knows about, but does not use **POLLMSG** .

**ppoll()**

The relationship between **poll** () and **ppoll** () is analogous to the relationship between **[select](https://linux.die.net/man/2/select)** (2) and **[pselect](https://linux.die.net/man/2/pselect)** (2): like **[pselect](https://linux.die.net/man/2/pselect)** (2), **ppoll** () allows an application to safely wait until either a file descriptor becomes ready or until a signal is caught.

Other than the difference in the precision of the *timeout* argument, the following **ppoll** () call:

```
ready = ppoll(&fds, nfds, timeout_ts, &sigmask);
```

is equivalent to *atomically* executing the following calls:

```
sigset_t origmask;
 int timeout;

timeout = (timeout_ts == NULL) ? -1 :
           (timeout_ts.tv_sec * 1000 + timeout_ts.tv_nsec / 1000000);
 sigprocmask(SIG_SETMASK, &sigmask, &origmask);
 ready = poll(&fds, nfds, timeout);
 sigprocmask(SIG_SETMASK, &origmask, NULL);
```

See the description of **[pselect](https://linux.die.net/man/2/pselect)** (2) for an explanation of why **ppoll** () is necessary.

If the *sigmask* argument is specified as NULL, then no signal mask manipulation is performed (and thus **ppoll** () differs from **poll** () only in the precision of the *timeout* argument).

The *timeout_ts* argument specifies an upper limit on the amount of time that **ppoll** () will block. This argument is a pointer to a structure of the following form:
: 
  ```
  struct timespec {
      long    tv_sec;         /* seconds */
      long    tv_nsec;        /* nanoseconds */
  };
  ```

If *timeout_ts* is specified as NULL, then **ppoll** () can block indefinitely.

## Return Value

On success, a positive number is returned; this is the number of structures which have nonzero *revents* fields (in other words, those descriptors with events or errors reported). A value of 0 indicates that the call timed out and no file descriptors were ready. On error, -1 is returned, and *errno* is set appropriately.

## Errors

**EFAULT**

The array given as argument was not contained in the calling program's address space.

**EINTR**

A signal occurred before any requested event; see **[signal](https://linux.die.net/man/7/signal)** (7).

**EINVAL**

The *nfds* value exceeds the **RLIMIT_NOFILE** value.

**ENOMEM**

There was no space to allocate file descriptor tables.

## Versions

The **poll** () system call was introduced in Linux 2.1.23. On older kernels that lack this system call, the glibc (and the old Linux libc) **poll** () wrapper function provides emulation using **[select](https://linux.die.net/man/2/select)** (2).

The **ppoll** () system call was added to Linux in kernel 2.6.16. The **ppoll** () library call was added in glibc 2.4.

## Conforming To

**poll** () conforms to POSIX.1-2001. **ppoll** () is Linux-specific.

## Notes

Some implementations define the nonstandard constant **INFTIM** with the value -1 for use as a *timeout* for **poll** (). This constant is not provided in glibc.

For a discussion of what may happen if a file descriptor being monitored by **poll** () is closed in another thread, see **[select](https://linux.die.net/man/2/select)** (2).

**Linux notes**

The Linux **ppoll** () system call modifies its *timeout_ts* argument. However, the glibc wrapper function hides this behavior by using a local variable for the timeout argument that is passed to the system call. Thus, the glibc **ppoll** () function does not modify its *timeout_ts* argument.

## Bugs

See the discussion of spurious readiness notifications under the BUGS section of **[select](https://linux.die.net/man/2/select)** (2).

## See Also

**[select](https://linux.die.net/man/2/select)** (2), **[select_tut](https://linux.die.net/man/2/select_tut)** (2), **[time](https://linux.die.net/man/7/time)** (7)

## Referenced By

**[accept4](https://linux.die.net/man/2/accept4)** (2), **[connect](https://linux.die.net/man/2/connect)** (2), **[coroipc_overview](https://linux.die.net/man/8/coroipc_overview)** (8), **[cp_httpclient_ctl](https://linux.die.net/man/3/cp_httpclient_ctl)** (3), **[cp_httpclient_fetch](https://linux.die.net/man/3/cp_httpclient_fetch)** (3), **[epoll](https://linux.die.net/man/4/epoll)** (4), **[epoll](https://linux.die.net/man/7/epoll)** (7), **[epoll_ctl](https://linux.die.net/man/2/epoll_ctl)** (2), **[ev](https://linux.die.net/man/3/ev)** (3), **[event](https://linux.die.net/man/3/event)** (3), **[eventfd](https://linux.die.net/man/2/eventfd)** (2), **[explain](https://linux.die.net/man/1/explain)** (1), **[explain](https://linux.die.net/man/3/explain)** (3), **[explain_poll](https://linux.die.net/man/3/explain_poll)** (3), **[explain_poll_or_die](https://linux.die.net/man/3/explain_poll_or_die)** (3), **[fcntl](https://linux.die.net/man/2/fcntl)** (2), **[ieee1284_get_irq_fd](https://linux.die.net/man/3/ieee1284_get_irq_fd)** (3), **[inotify](https://linux.die.net/man/7/inotify)** (7), **[ivykis](https://linux.die.net/man/3/ivykis)** (3), **[ldap.conf](https://linux.die.net/man/5/ldap.conf)** (5), **[ldap_set_option](https://linux.die.net/man/3/ldap_set_option)** (3), **[libdlm](https://linux.die.net/man/3/libdlm)** (3), **[libssh2_poll](https://linux.die.net/man/3/libssh2_poll)** (3), **[mq_overview](https://linux.die.net/man/7/mq_overview)** (7), **[nfsd](https://linux.die.net/man/7/nfsd)** (7), **[omping](https://linux.die.net/man/8/omping)** (8), **[pcap_get_selectable_fd](https://linux.die.net/man/3/pcap_get_selectable_fd)** (3), **[perf_event_open](https://linux.die.net/man/2/perf_event_open)** (2), **[perfmonctl](https://linux.die.net/man/2/perfmonctl)** (2), **[pipe](https://linux.die.net/man/7/pipe)** (7), **[pmloop](https://linux.die.net/man/3/pmloop)** (3), **[prctl](https://linux.die.net/man/2/prctl)** (2), **[proc](https://linux.die.net/man/5/proc)** (5), **[pth](https://linux.die.net/man/3/pth)** (3), **[ptrace](https://linux.die.net/man/2/ptrace)** (2), **[random](https://linux.die.net/man/4/random)** (4), **[rds](https://linux.die.net/man/7/rds)** (7), **[recv](https://linux.die.net/man/2/recv)** (2), **[rpc_svc_calls](https://linux.die.net/man/3/rpc_svc_calls)** (3), **[rtime](https://linux.die.net/man/3/rtime)** (3), **[sctp_connectx](https://linux.die.net/man/3/sctp_connectx)** (3), **[sigaction](https://linux.die.net/man/2/sigaction)** (2), **[signalfd](https://linux.die.net/man/2/signalfd)** (2), **[slapd-ldap](https://linux.die.net/man/5/slapd-ldap)** (5), **[slapd-meta](https://linux.die.net/man/5/slapd-meta)** (5), **[socket](https://linux.die.net/man/7/socket)** (7), **[spufs](https://linux.die.net/man/2/spufs)** (2), **[spufs](https://linux.die.net/man/7/spufs)** (7), **[ssh-ldap.conf](https://linux.die.net/man/5/ssh-ldap.conf)** (5), **[sssd-ldap](https://linux.die.net/man/5/sssd-ldap)** (5), **[timerfd_create](https://linux.die.net/man/2/timerfd_create)** (2), **[udp](https://linux.die.net/man/7/udp)** (7), **[zshmodules](https://linux.die.net/man/1/zshmodules)** (1)