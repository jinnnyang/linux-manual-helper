---
title: "read(2): read from file descriptor - Linux man page"
source: "https://linux.die.net/man/2/read"
---

# read(2) - Linux man page

## Name

read - read from a file descriptor

## Synopsis

```
#include <unistd.h>
ssize_t read(int fd, void *buf, size_t count);
```

## Description

**read** () attempts to read up to *count* bytes from file descriptor *fd* into the buffer starting at *buf* .

On files that support seeking, the read operation commences at the current file offset, and the file offset is incremented by the number of bytes read. If the current file offset is at or past the end of file, no bytes are read, and **read** () returns zero.

If *count* is zero, **read** () *may* detect the errors described below. In the absence of any errors, or if **read** () does not check for errors, a **read** () with a *count* of 0 returns zero and has no other effects.

If *count* is greater than **SSIZE_MAX** , the result is unspecified.

## Return Value

On success, the number of bytes read is returned (zero indicates end of file), and the file position is advanced by this number. It is not an error if this number is smaller than the number of bytes requested; this may happen for example because fewer bytes are actually available right now (maybe because we were close to end-of-file, or because we are reading from a pipe, or from a terminal), or because **read** () was interrupted by a signal. On error, -1 is returned, and *errno* is set appropriately. In this case it is left unspecified whether the file position (if any) changes.

## Errors

**EAGAIN**
: The file descriptor *fd* refers to a file other than a socket and has been marked nonblocking ( **O_NONBLOCK** ), and the read would block.

**EAGAIN** or **EWOULDBLOCK**
: The file descriptor *fd* refers to a socket and has been marked nonblocking ( **O_NONBLOCK** ), and the read would block. POSIX.1-2001 allows either error to be returned for this case, and does not require these constants to have the same value, so a portable application should check for both possibilities.

**EBADF**
: *fd* is not a valid file descriptor or is not open for reading.

**EFAULT**
: *buf* is outside your accessible address space.

**EINTR**
: The call was interrupted by a signal before any data was read; see ***[signal](https://linux.die.net/man/7/signal)** (7)* .

**EINVAL**
: *fd* is attached to an object which is unsuitable for reading; or the file was opened with the **O_DIRECT** flag, and either the address specified in *buf* , the value specified in *count* , or the current file offset is not suitably aligned.

**EINVAL**
: *fd* was created via a call to ***[timerfd_create](https://linux.die.net/man/2/timerfd_create)** (2)* and the wrong size buffer was given to **read** (); see ***[timerfd_create](https://linux.die.net/man/2/timerfd_create)** (2)* for further information.

**EIO**
: I/O error. This will happen for example when the process is in a background process group, tries to read from its controlling terminal, and either it is ignoring or blocking **SIGTTIN** or its process group is orphaned. It may also occur when there is a low-level I/O error while reading from a disk or tape.

**EISDIR**
: *fd* refers to a directory.

Other errors may occur, depending on the object connected to *fd* . POSIX allows a **read** () that is interrupted after reading some data to return -1 (with *errno* set to **EINTR** ) or to return the number of bytes already read.

## Conforming to

SVr4, 4.3BSD, POSIX.1-2001.

## Notes

On NFS file systems, reading small amounts of data will only update the timestamp the first time, subsequent calls may not do so. This is caused by client side attribute caching, because most if not all NFS clients leave st_atime (last file access time) updates to the server and client side reads satisfied from the client's cache will not cause st_atime updates on the server as there are no server side reads. UNIX semantics can be obtained by disabling client side attribute caching, but in most situations this will substantially increase server load and decrease performance.

## See Also

***[close](https://linux.die.net/man/2/close)** (2)* , ***[fcntl](https://linux.die.net/man/2/fcntl)** (2)* , ***[ioctl](https://linux.die.net/man/2/ioctl)** (2)* , ***[lseek](https://linux.die.net/man/2/lseek)** (2)* , ***[open](https://linux.die.net/man/2/open)** (2)* , ***[pread](https://linux.die.net/man/2/pread)** (2)* , ***[readdir](https://linux.die.net/man/2/readdir)** (2)* , ***[readlink](https://linux.die.net/man/2/readlink)** (2)* , ***[readv](https://linux.die.net/man/2/readv)** (2)* , ***[select](https://linux.die.net/man/2/select)** (2)* , ***[write](https://linux.die.net/man/2/write)** (2)* , ***[fread](https://linux.die.net/man/3/fread)** (3)*

## Referenced By

**[aio](https://linux.die.net/man/7/aio)** (7), **[aio_error](https://linux.die.net/man/3/aio_error)** (3), **[aio_read](https://linux.die.net/man/3/aio_read)** (3), **[aio_return](https://linux.die.net/man/3/aio_return)** (3), **[archive_read](https://linux.die.net/man/3/archive_read)** (3), **[cpuset](https://linux.die.net/man/7/cpuset)** (7), **[csh](https://linux.die.net/man/1/csh)** (1), **[dbopen](https://linux.die.net/man/3/dbopen)** (3), **[dsp56k](https://linux.die.net/man/4/dsp56k)** (4), **[epoll](https://linux.die.net/man/4/epoll)** (4), **[epoll](https://linux.die.net/man/7/epoll)** (7), **[epoll_ctl](https://linux.die.net/man/2/epoll_ctl)** (2), **[eventfd](https://linux.die.net/man/2/eventfd)** (2), **[explain](https://linux.die.net/man/1/explain)** (1), **[explain](https://linux.die.net/man/3/explain)** (3), **[explain_lca2010](https://linux.die.net/man/1/explain_lca2010)** (1), **[explain_open_or_die](https://linux.die.net/man/3/explain_open_or_die)** (3), **[explain_read](https://linux.die.net/man/3/explain_read)** (3), **[explain_read_or_die](https://linux.die.net/man/3/explain_read_or_die)** (3), **[fgetln](https://linux.die.net/man/3/fgetln)** (3), **[fgets](https://linux.die.net/man/3/fgets)** (3), **[fio](https://linux.die.net/man/1/fio)** (1), **[fopen](https://linux.die.net/man/3/fopen)** (3), **[getline](https://linux.die.net/man/3/getline)** (3), **[grep](https://linux.die.net/man/1/grep)** (1), **[hosts_options](https://linux.die.net/man/5/hosts_options)** (5), **[htop](https://linux.die.net/man/1/htop)** (1), **[hylafax-log](https://linux.die.net/man/5/hylafax-log)** (5), **[inotify](https://linux.die.net/man/7/inotify)** (7), **[inotify_add_watch](https://linux.die.net/man/2/inotify_add_watch)** (2), **[io_canread](https://linux.die.net/man/3/io_canread)** (3), **[iostat](https://linux.die.net/man/1/iostat)** (1), **[iv_fd_pump_pump](https://linux.die.net/man/3/iv_fd_pump_pump)** (3), **[lam_rfposix](https://linux.die.net/man/2/lam_rfposix)** (2), **[lamf_rfwrite](https://linux.die.net/man/2/lamf_rfwrite)** (2), **[libarchive](https://linux.die.net/man/3/libarchive)** (3), **[libexpect](https://linux.die.net/man/3/libexpect)** (3), **[libssh2_sftp_read](https://linux.die.net/man/3/libssh2_sftp_read)** (3), **[mkfifo](https://linux.die.net/man/3/mkfifo)** (3), **[mpool](https://linux.die.net/man/3/mpool)** (3), **[ncl_cgm](https://linux.die.net/man/3/ncl_cgm)** (3), **[nfslogsum](https://linux.die.net/man/8/nfslogsum)** (8), **[perf_event_open](https://linux.die.net/man/2/perf_event_open)** (2), **[perfmonctl](https://linux.die.net/man/2/perfmonctl)** (2), **[perlfunc](https://linux.die.net/man/1/perlfunc)** (1), **[perlpacktut](https://linux.die.net/man/1/perlpacktut)** (1), **[pidfile](https://linux.die.net/man/3/pidfile)** (3), **[pipe](https://linux.die.net/man/2/pipe)** (2), **[pipe](https://linux.die.net/man/7/pipe)** (7), **[pipethrough](https://linux.die.net/man/3/pipethrough)** (3), **[prctl](https://linux.die.net/man/2/prctl)** (2), **[proc](https://linux.die.net/man/5/proc)** (5), **[pth](https://linux.die.net/man/3/pth)** (3), **[ptrace](https://linux.die.net/man/2/ptrace)** (2), **[readahead](https://linux.die.net/man/2/readahead)** (2), **[readdir](https://linux.die.net/man/3/readdir)** (3), **[recv](https://linux.die.net/man/2/recv)** (2), **[rmt](https://linux.die.net/man/8/rmt)** (8), **[rtc](https://linux.die.net/man/4/rtc)** (4), **[rtime](https://linux.die.net/man/3/rtime)** (3), **[scrub](https://linux.die.net/man/1/scrub)** (1), **[select_tut](https://linux.die.net/man/2/select_tut)** (2), **[sendfile](https://linux.die.net/man/2/sendfile)** (2), **[setpgrp](https://linux.die.net/man/2/setpgrp)** (2), **[sg_dd](https://linux.die.net/man/8/sg_dd)** (8), **[signalfd](https://linux.die.net/man/2/signalfd)** (2), **[socket](https://linux.die.net/man/2/socket)** (2), **[socket](https://linux.die.net/man/7/socket)** (7), **[socketpair](https://linux.die.net/man/2/socketpair)** (2), **[spew](https://linux.die.net/man/1/spew)** (1), **[spufs](https://linux.die.net/man/2/spufs)** (2), **[spufs](https://linux.die.net/man/7/spufs)** (7), **[st](https://linux.die.net/man/4/st)** (4), **[stat](https://linux.die.net/man/2/stat)** (2), **[stdin](https://linux.die.net/man/3/stdin)** (3), **[stdio](https://linux.die.net/man/3/stdio)** (3), **[strace](https://linux.die.net/man/1/strace)** (1), **[tar_append_file](https://linux.die.net/man/3/tar_append_file)** (3), **[tar_block_write](https://linux.die.net/man/3/tar_block_write)** (3), **[tcflush](https://linux.die.net/man/3/tcflush)** (3), **[tty_ioctl](https://linux.die.net/man/4/tty_ioctl)** (4), **[vpsetcallback](https://linux.die.net/man/3/vpsetcallback)** (3), **[vrb](https://linux.die.net/man/3/vrb)** (3), **[vrb_read](https://linux.die.net/man/3/vrb_read)** (3), **[vrb_read_min](https://linux.die.net/man/3/vrb_read_min)** (3), **[wgetch](https://linux.die.net/man/3/wgetch)** (3), **[writev](https://linux.die.net/man/2/writev)** (2), **[x25](https://linux.die.net/man/7/x25)** (7), **[xdr](https://linux.die.net/man/3/xdr)** (3), **[xfs_io](https://linux.die.net/man/8/xfs_io)** (8), **[xfsctl](https://linux.die.net/man/3/xfsctl)** (3), **[zero](https://linux.die.net/man/4/zero)** (4), **[zvbi-chains](https://linux.die.net/man/1/zvbi-chains)** (1), **[zzip_freopen](https://linux.die.net/man/3/zzip_freopen)** (3)