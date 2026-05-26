---
title: "close(2): close file descriptor - Linux man page"
source: "https://linux.die.net/man/2/close"
---

# close(2) - Linux man page

## Name

close - close a file descriptor

## Synopsis

```
#include <unistd.h>
int close(int fd);
```

## Description

**close** () closes a file descriptor, so that it no longer refers to any file and may be reused. Any record locks (see ***[fcntl](https://linux.die.net/man/2/fcntl)** (2)* ) held on the file it was associated with, and owned by the process, are removed (regardless of the file descriptor that was used to obtain the lock).

If *fd* is the last file descriptor referring to the underlying open file description (see ***[open](https://linux.die.net/man/2/open)** (2)* ), the resources associated with the open file description are freed; if the descriptor was the last reference to a file which has been removed using ***[unlink](https://linux.die.net/man/2/unlink)** (2)* the file is deleted.

## Return Value

**close** () returns zero on success. On error, -1 is returned, and *errno* is set appropriately.

## Errors

**EBADF**
: *fd* isn't a valid open file descriptor.

**EINTR**
: The **close** () call was interrupted by a signal; see ***[signal](https://linux.die.net/man/7/signal)** (7)* .

**EIO**
: An I/O error occurred.

## Conforming to

SVr4, 4.3BSD, POSIX.1-2001.

## Notes

Not checking the return value of **close** () is a common but nevertheless serious programming error. It is quite possible that errors on a previous ***[write](https://linux.die.net/man/2/write)** (2)* operation are first reported at the final **close** (). Not checking the return value when closing the file may lead to silent loss of data. This can especially be observed with NFS and with disk quota.

A successful close does not guarantee that the data has been successfully saved to disk, as the kernel defers writes. It is not common for a file system to flush the buffers when the stream is closed. If you need to be sure that the data is physically stored use ***[fsync](https://linux.die.net/man/2/fsync)** (2)* . (It will depend on the disk hardware at this point.)

It is probably unwise to close file descriptors while they may be in use by system calls in other threads in the same process. Since a file descriptor may be reused, there are some obscure race conditions that may cause unintended side effects.

## See Also

***[fcntl](https://linux.die.net/man/2/fcntl)** (2)* , ***[fsync](https://linux.die.net/man/2/fsync)** (2)* , ***[open](https://linux.die.net/man/2/open)** (2)* , ***[shutdown](https://linux.die.net/man/2/shutdown)** (2)* , ***[unlink](https://linux.die.net/man/2/unlink)** (2)* , ***[fclose](https://linux.die.net/man/3/fclose)** (3)*

## Referenced By

**[__pmconnectlogger](https://linux.die.net/man/3/__pmconnectlogger)** (3), **[archive_read](https://linux.die.net/man/3/archive_read)** (3), **[archive_write](https://linux.die.net/man/3/archive_write)** (3), **[closedir](https://linux.die.net/man/3/closedir)** (3), **[cpuset](https://linux.die.net/man/7/cpuset)** (7), **[dbopen](https://linux.die.net/man/3/dbopen)** (3), **[dup2](https://linux.die.net/man/2/dup2)** (2), **[epoll](https://linux.die.net/man/7/epoll)** (7), **[epoll_create](https://linux.die.net/man/2/epoll_create)** (2), **[eventfd](https://linux.die.net/man/2/eventfd)** (2), **[explain](https://linux.die.net/man/1/explain)** (1), **[explain](https://linux.die.net/man/3/explain)** (3), **[explain_close](https://linux.die.net/man/3/explain_close)** (3), **[explain_close_or_die](https://linux.die.net/man/3/explain_close_or_die)** (3), **[explain_lca2010](https://linux.die.net/man/1/explain_lca2010)** (1), **[fcloseall](https://linux.die.net/man/3/fcloseall)** (3), **[filter_create_fd](https://linux.die.net/man/3/filter_create_fd)** (3), **[flock](https://linux.die.net/man/2/flock)** (2), **[fts](https://linux.die.net/man/3/fts)** (3), **[getdtablesize](https://linux.die.net/man/2/getdtablesize)** (2), **[getdtablesize](https://linux.die.net/man/3/getdtablesize)** (3), **[inotify](https://linux.die.net/man/7/inotify)** (7), **[lam_rfposix](https://linux.die.net/man/2/lam_rfposix)** (2), **[lamf_rfclose](https://linux.die.net/man/2/lamf_rfclose)** (2), **[mkfifo](https://linux.die.net/man/3/mkfifo)** (3), **[ncl_cgm](https://linux.die.net/man/3/ncl_cgm)** (3), **[netclose](https://linux.die.net/man/3/netclose)** (3), **[nfs](https://linux.die.net/man/5/nfs)** (5), **[perfmonctl](https://linux.die.net/man/2/perfmonctl)** (2), **[pidfile](https://linux.die.net/man/3/pidfile)** (3), **[pipe](https://linux.die.net/man/7/pipe)** (7), **[pipethrough](https://linux.die.net/man/3/pipethrough)** (3), **[read](https://linux.die.net/man/2/read)** (2), **[shm_open](https://linux.die.net/man/3/shm_open)** (3), **[shm_overview](https://linux.die.net/man/7/shm_overview)** (7), **[signalfd](https://linux.die.net/man/2/signalfd)** (2), **[socket](https://linux.die.net/man/2/socket)** (2), **[socket](https://linux.die.net/man/7/socket)** (7), **[spu_create](https://linux.die.net/man/2/spu_create)** (2), **[spu_run](https://linux.die.net/man/2/spu_run)** (2), **[spufs](https://linux.die.net/man/2/spufs)** (2), **[spufs](https://linux.die.net/man/7/spufs)** (7), **[star](https://linux.die.net/man/1/star)** (1), **[stdio](https://linux.die.net/man/3/stdio)** (3), **[tar_open](https://linux.die.net/man/3/tar_open)** (3), **[timerfd_create](https://linux.die.net/man/2/timerfd_create)** (2)