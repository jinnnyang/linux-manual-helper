---
title: "write(2): to file descriptor - Linux man page"
source: "https://linux.die.net/man/2/write"
---

# write(2) - Linux man page

## Name

write - write to a file descriptor

## Synopsis

**#include <[unistd.h](https://linux.die.net/include/unistd.h)>**

**ssize_t write(int** *fd* **, const void *** *buf* **, size_t** *count* **);**

## Description

**write** () writes up to *count* bytes from the buffer pointed *buf* to the file referred to by the file descriptor *fd* .

The number of bytes written may be less than *count* if, for example, there is insufficient space on the underlying physical medium, or the **RLIMIT_FSIZE** resource limit is encountered (see ***[setrlimit](https://linux.die.net/man/2/setrlimit)** (2)* ), or the call was interrupted by a signal handler after having written less than *count* bytes. (See also ***[pipe](https://linux.die.net/man/7/pipe)** (7)* .)

For a seekable file (i.e., one to which ***[lseek](https://linux.die.net/man/2/lseek)** (2)* may be applied, for example, a regular file) writing takes place at the current file offset, and the file offset is incremented by the number of bytes actually written. If the file was ***[open](https://linux.die.net/man/2/open)** (2)* ed with **O_APPEND** , the file offset is first set to the end of the file before writing. The adjustment of the file offset and the write operation are performed as an atomic step.

POSIX requires that a ***[read](https://linux.die.net/man/2/read)** (2)* which can be proved to occur after a **write** () has returned returns the new data. Note that not all file systems are POSIX conforming.

## Return Value

On success, the number of bytes written is returned (zero indicates nothing was written). On error, -1 is returned, and *errno* is set appropriately.

If *count* is zero and *fd* refers to a regular file, then **write** () may return a failure status if one of the errors below is detected. If no errors are detected, 0 will be returned without causing any other effect. If *count* is zero and *fd* refers to a file other than a regular file, the results are not specified.

## Errors

**EAGAIN**
: The file descriptor *fd* refers to a file other than a socket and has been marked nonblocking ( **O_NONBLOCK** ), and the write would block.

**EAGAIN** or **EWOULDBLOCK**
: The file descriptor *fd* refers to a socket and has been marked nonblocking ( **O_NONBLOCK** ), and the write would block. POSIX.1-2001 allows either error to be returned for this case, and does not require these constants to have the same value, so a portable application should check for both possibilities.

**EBADF**
: *fd* is not a valid file descriptor or is not open for writing.

**EDESTADDRREQ**
: *fd* refers to a datagram socket for which a peer address has not been set using ***[connect](https://linux.die.net/man/2/connect)** (2)* .

**EDQUOT**
: The user's quota of disk blocks on the file system containing the file referred to by *fd* has been exhausted.

**EFAULT**
: *buf* is outside your accessible address space.

**EFBIG**
: An attempt was made to write a file that exceeds the implementation-defined maximum file size or the process's file size limit, or to write at a position past the maximum allowed offset.

**EINTR**
: The call was interrupted by a signal before any data was written; see ***[signal](https://linux.die.net/man/7/signal)** (7)* .

**EINVAL**
: *fd* is attached to an object which is unsuitable for writing; or the file was opened with the **O_DIRECT** flag, and either the address specified in *buf* , the value specified in *count* , or the current file offset is not suitably aligned.

**EIO**
: A low-level I/O error occurred while modifying the inode.

**ENOSPC**
: The device containing the file referred to by *fd* has no room for the data.

**EPIPE**
: *fd* is connected to a pipe or socket whose reading end is closed. When this happens the writing process will also receive a **SIGPIPE** signal. (Thus, the write return value is seen only if the program catches, blocks or ignores this signal.)

Other errors may occur, depending on the object connected to *fd* .

## Conforming to

SVr4, 4.3BSD, POSIX.1-2001.

Under SVr4 a write may be interrupted and return **EINTR** at any point, not just before any data is written.

## Notes

A successful return from **write** () does not make any guarantee that data has been committed to disk. In fact, on some buggy implementations, it does not even guarantee that space has successfully been reserved for the data. The only way to be sure is to call ***[fsync](https://linux.die.net/man/2/fsync)** (2)* after you are done writing all your data.

If a **write** () is interrupted by a signal handler before any bytes are written, then the call fails with the error **EINTR** ; if it is interrupted after at least one byte has been written, the call succeeds, and returns the number of bytes written.

## See Also

***[close](https://linux.die.net/man/2/close)** (2)* , ***[fcntl](https://linux.die.net/man/2/fcntl)** (2)* , ***[fsync](https://linux.die.net/man/2/fsync)** (2)* , ***[ioctl](https://linux.die.net/man/2/ioctl)** (2)* , ***[lseek](https://linux.die.net/man/2/lseek)** (2)* , ***[open](https://linux.die.net/man/2/open)** (2)* , ***[pwrite](https://linux.die.net/man/2/pwrite)** (2)* , ***[read](https://linux.die.net/man/2/read)** (2)* , ***[select](https://linux.die.net/man/2/select)** (2)* , ***[writev](https://linux.die.net/man/2/writev)** (2)* , ***[fwrite](https://linux.die.net/man/3/fwrite)** (3)*

## Referenced By

**[aio](https://linux.die.net/man/7/aio)** (7), **[aio_error](https://linux.die.net/man/3/aio_error)** (3), **[aio_return](https://linux.die.net/man/3/aio_return)** (3), **[aio_write](https://linux.die.net/man/3/aio_write)** (3), **[archive_write](https://linux.die.net/man/3/archive_write)** (3), **[cpuset](https://linux.die.net/man/7/cpuset)** (7), **[dbopen](https://linux.die.net/man/3/dbopen)** (3), **[dsp56k](https://linux.die.net/man/4/dsp56k)** (4), **[epoll](https://linux.die.net/man/4/epoll)** (4), **[epoll](https://linux.die.net/man/7/epoll)** (7), **[epoll_ctl](https://linux.die.net/man/2/epoll_ctl)** (2), **[eventfd](https://linux.die.net/man/2/eventfd)** (2), **[explain](https://linux.die.net/man/1/explain)** (1), **[explain](https://linux.die.net/man/3/explain)** (3), **[explain_open_or_die](https://linux.die.net/man/3/explain_open_or_die)** (3), **[explain_write](https://linux.die.net/man/3/explain_write)** (3), **[explain_write_or_die](https://linux.die.net/man/3/explain_write_or_die)** (3), **[fclose](https://linux.die.net/man/3/fclose)** (3), **[fflush](https://linux.die.net/man/3/fflush)** (3), **[fgets](https://linux.die.net/man/3/fgets)** (3), **[fio](https://linux.die.net/man/1/fio)** (1), **[fopen](https://linux.die.net/man/3/fopen)** (3), **[fread](https://linux.die.net/man/3/fread)** (3), **[getpeername](https://linux.die.net/man/2/getpeername)** (2), **[getrlimit](https://linux.die.net/man/2/getrlimit)** (2), **[hosts_options](https://linux.die.net/man/5/hosts_options)** (5), **[htop](https://linux.die.net/man/1/htop)** (1), **[im_start_one](https://linux.die.net/man/3/im_start_one)** (3), **[innxbatch](https://linux.die.net/man/8/innxbatch)** (8), **[innxmit](https://linux.die.net/man/8/innxmit)** (8), **[io_canwrite](https://linux.die.net/man/3/io_canwrite)** (3), **[iostat](https://linux.die.net/man/1/iostat)** (1), **[iv_fd_pump_pump](https://linux.die.net/man/3/iv_fd_pump_pump)** (3), **[lam_rfposix](https://linux.die.net/man/2/lam_rfposix)** (2), **[lamf_rfwrite](https://linux.die.net/man/2/lamf_rfwrite)** (2), **[libexpect](https://linux.die.net/man/3/libexpect)** (3), **[libraptor](https://linux.die.net/man/3/libraptor)** (3), **[mcprint](https://linux.die.net/man/3/mcprint)** (3), **[mkfifo](https://linux.die.net/man/3/mkfifo)** (3), **[mmap](https://linux.die.net/man/2/mmap)** (2), **[mpool](https://linux.die.net/man/3/mpool)** (3), **[ncl_cgm](https://linux.die.net/man/3/ncl_cgm)** (3), **[nfslogsum](https://linux.die.net/man/8/nfslogsum)** (8), **[nttcp](https://linux.die.net/man/1/nttcp)** (1), **[perlfaq5](https://linux.die.net/man/1/perlfaq5)** (1), **[perlfunc](https://linux.die.net/man/1/perlfunc)** (1), **[pidfile](https://linux.die.net/man/3/pidfile)** (3), **[pipe](https://linux.die.net/man/2/pipe)** (2), **[pipethrough](https://linux.die.net/man/3/pipethrough)** (3), **[pmcontextconnectto](https://linux.die.net/man/3/pmcontextconnectto)** (3), **[prctl](https://linux.die.net/man/2/prctl)** (2), **[pread](https://linux.die.net/man/2/pread)** (2), **[pth](https://linux.die.net/man/3/pth)** (3), **[putc](https://linux.die.net/man/3/putc)** (3), **[rmt](https://linux.die.net/man/8/rmt)** (8), **[scrub](https://linux.die.net/man/1/scrub)** (1), **[select_tut](https://linux.die.net/man/2/select_tut)** (2), **[send](https://linux.die.net/man/2/send)** (2), **[sendfile](https://linux.die.net/man/2/sendfile)** (2), **[sg_dd](https://linux.die.net/man/8/sg_dd)** (8), **[socket](https://linux.die.net/man/2/socket)** (2), **[socket](https://linux.die.net/man/7/socket)** (7), **[socketpair](https://linux.die.net/man/2/socketpair)** (2), **[spax](https://linux.die.net/man/1/spax)** (1), **[spew](https://linux.die.net/man/1/spew)** (1), **[spufs](https://linux.die.net/man/2/spufs)** (2), **[spufs](https://linux.die.net/man/7/spufs)** (7), **[st](https://linux.die.net/man/4/st)** (4), **[stat](https://linux.die.net/man/2/stat)** (2), **[stdio](https://linux.die.net/man/3/stdio)** (3), **[strace](https://linux.die.net/man/1/strace)** (1), **[tar_block_write](https://linux.die.net/man/3/tar_block_write)** (3), **[tar_extract_regfile](https://linux.die.net/man/3/tar_extract_regfile)** (3), **[tevent_queue_tutorial](https://linux.die.net/man/3/tevent_queue_tutorial)** (3), **[udp](https://linux.die.net/man/7/udp)** (7), **[vpsetcallback](https://linux.die.net/man/3/vpsetcallback)** (3), **[vrb](https://linux.die.net/man/3/vrb)** (3), **[vrb_write](https://linux.die.net/man/3/vrb_write)** (3), **[vrb_write_min](https://linux.die.net/man/3/vrb_write_min)** (3), **[x25](https://linux.die.net/man/7/x25)** (7), **[xdr](https://linux.die.net/man/3/xdr)** (3), **[xfs_io](https://linux.die.net/man/8/xfs_io)** (8), **[xfsctl](https://linux.die.net/man/3/xfsctl)** (3), **[zfs](https://linux.die.net/man/8/zfs)** (8)