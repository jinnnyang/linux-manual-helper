---
title: "explain(1): explain system call error messages - Linux man page"
source: "https://linux.die.net/man/1/explain"
---

# explain(1) - Linux man page

## Name

explain - explain system call error messages

## Synopsis

**explain** [ *option* ... ] *function* [ *argument* ... ]

**explain --version**

## Description

The explain command is used to decode an error return read from an **[strace](https://linux.die.net/man/1/strace)** (1) listing, or silimar. Because thisd is being deciphered in a different process than the orginal, the results will be less accurate than if the program itself were to use **libexplain** (3).

**Functions**

The functions understood include:
accept *fildes addr addrlen*
: The **[accept](https://linux.die.net/man/2/accept)** (2) system call.

accept4 *fildes* [[ *sock_addr sock_addr_size* ] *flags* ]
: The **[accept4](https://linux.die.net/man/2/accept4)** (2) system call.

access *pathname*
: The **[access](https://linux.die.net/man/2/access)** (2) system call.

acct *pathname*
: The **[acct](https://linux.die.net/man/2/acct)** (2) system call.

adjtime *delta olddelta*
: The **adjtime** (2) system call.

adjtimex *data*
: The **[adjtimex](https://linux.die.net/man/2/adjtimex)** (2) system call.

bind *fildes addr sockaddr_size*
: The **[bind](https://linux.die.net/man/2/bind)** (2) system call.

calloc *nmemb size*
: The **[calloc](https://linux.die.net/man/3/calloc)** (3) system call.

chdir *pathname*
: The **[chdir](https://linux.die.net/man/2/chdir)** (2) system call.

chmod *pathname permission-mode*
: The **[chmod](https://linux.die.net/man/2/chmod)** (2) system call.

chown *pathname owner group*
: The **[chown](https://linux.die.net/man/2/chown)** (2) system call.

chroot *pathname*
: The **[chroot](https://linux.die.net/man/2/chroot)** (2) system call.

close *fildes*
: The **[close](https://linux.die.net/man/2/close)** (2) system call.

closedir *dir*
: The **[closedir](https://linux.die.net/man/3/closedir)** (3) system call.

connect *fildes serv_addr serv_addr_size*
: The **[connect](https://linux.die.net/man/2/connect)** (2) system call.

creat *pathname* [ *permission-mode*
: The **[creat](https://linux.die.net/man/2/creat)** (2) system call.

dirfd *dir*
: The **[dirfd](https://linux.die.net/man/3/dirfd)** (3) system call.

dup *fildes*
: The **[dup](https://linux.die.net/man/2/dup)** (2) system call.

dup2 *oldfd newfd*
: The **[dup2](https://linux.die.net/man/2/dup2)** (2) system call.

eventfd *initval flags*
: The **[eventfd](https://linux.die.net/man/2/eventfd)** (2) system call.

execlp *pathname arg* ...
: The **[execlp](https://linux.die.net/man/3/execlp)** (3) system call.

execve *pathname arg* ...
: The **[execve](https://linux.die.net/man/2/execve)** (2) system call.

execvp *pathname arg* ...
: The **[execvp](https://linux.die.net/man/3/execvp)** (3) system call.

fchdir *pathname*
: The **[fchdir](https://linux.die.net/man/2/fchdir)** (2) system call.

fchown *fildes owner group*
: The **[fchown](https://linux.die.net/man/2/fchown)** (2) system call.

fclose *fp*
: The **[fclose](https://linux.die.net/man/3/fclose)** (3) system call.

fcntl *fildes command* [ *arg* ]
: The **[fcntl](https://linux.die.net/man/2/fcntl)** (2) system call.

fdopen *fd mode*
: The **[fdopen](https://linux.die.net/man/3/fdopen)** (3) system call.

fdopendir *fildes*
: The **[fdopendir](https://linux.die.net/man/3/fdopendir)** (3) system call.

feof *fp*

The **[feof](https://linux.die.net/man/3/feof)** (3) system call.
ferror *fp*
: The **[ferror](https://linux.die.net/man/3/ferror)** (3) system call.

fflush *fp*
: The **[fflush](https://linux.die.net/man/3/fflush)** (3) system call.

fgetc *fp*
: The **[fgetc](https://linux.die.net/man/3/fgetc)** (3) system call.

fgetpos *fp pos*
: The **[fgetpos](https://linux.die.net/man/3/fgetpos)** (3) system call.

fgets *data data_size fp*
: The **[fgets](https://linux.die.net/man/3/fgets)** (3) system call.

fileno *fp*
: The **[fileno](https://linux.die.net/man/3/fileno)** (3) system call.

flock *fildes command*
: The **[flock](https://linux.die.net/man/2/flock)** (2) system call.

fork

The **[fork](https://linux.die.net/man/2/fork)** (2) system call.
fpathconf *fildes name*
: The **[fpathconf](https://linux.die.net/man/3/fpathconf)** (3) system call.

fpurge *fp*
: The **[fpurge](https://linux.die.net/man/3/fpurge)** (3) system call.

fread *ptr size nmemb fp*
: The **[fread](https://linux.die.net/man/3/fread)** (3) system call.

fopen *pathname mode*
: The **fopen** (2) system call. The *pathname* argument may need to be quoted to insulate white space and punctuation from the shell. The *mode* argument (a textual equivalent of the *open* system call's *flags* argument). See **[fopen](https://linux.die.net/man/3/fopen)** (3) for more information.

fputc *c* [ *fp* ]
: The **[fputc](https://linux.die.net/man/3/fputc)** (3) system call.

fputs *s fp*
: The **[fputs](https://linux.die.net/man/3/fputs)** (3) system call.

freopen *pathname flags fp*
: The **[freopen](https://linux.die.net/man/3/freopen)** (3) system call.

fseek *fp offset whence*
: The **[fseek](https://linux.die.net/man/3/fseek)** (3) system call.

fsetpos *fp pos*
: The **[fsetpos](https://linux.die.net/man/3/fsetpos)** (3) system call.

fstat *pathname*
: The **[fstat](https://linux.die.net/man/2/fstat)** (2) system call.

fstatfs *fildes data*
: The **[fstatfs](https://linux.die.net/man/2/fstatfs)** (2) system call.

fstatvfs *fildes data*
: The **[fstatvfs](https://linux.die.net/man/2/fstatvfs)** (2) system call.

fsync *fildes*
: The **[fsync](https://linux.die.net/man/2/fsync)** (2) system call.

ftell *fp*
: The **[ftell](https://linux.die.net/man/3/ftell)** (3) system call.

ftime *tp*
: The **[ftime](https://linux.die.net/man/3/ftime)** (3) system call.

ftruncate *fildes length*
: The **[ftruncate](https://linux.die.net/man/2/ftruncate)** (2) system call.

futimes *fildes tv[0] tv[1]*
: The **[futimes](https://linux.die.net/man/3/futimes)** (3) system call.

getc *fp*

The **[getc](https://linux.die.net/man/3/getc)** (3) system call.

getchar

The **[getchar](https://linux.die.net/man/3/getchar)** (3) system call.
getcwd *buf size*
: The **[getcwd](https://linux.die.net/man/2/getcwd)** (2) system call.

getdomainname *data data_size*
: The **[getdomainname](https://linux.die.net/man/2/getdomainname)** (2) system call.

getgroups *data_size data*
: The **[getgroups](https://linux.die.net/man/2/getgroups)** (2) system call.

gethostname [ *data data_size* ]
: The **[gethostname](https://linux.die.net/man/2/gethostname)** (2) system call.

getpeername *fildes sock_addr sock_addr_size*
: The **[getpeername](https://linux.die.net/man/2/getpeername)** (2) system call.

getpgid *pid*
: The **[getpgid](https://linux.die.net/man/2/getpgid)** (2) system call.

getpgrp *pid*
: The **[getpgrp](https://linux.die.net/man/2/getpgrp)** (2) system call.

getrlimit *resource rlim*
: The **[getrlimit](https://linux.die.net/man/2/getrlimit)** (2) system call.

getsockname *fildes* [ *sock_addr* [ *sock_addr_size* ]]
: The **[getsockname](https://linux.die.net/man/2/getsockname)** (2) system call.

getsockopt *fildes level name data data_size*
: The **[getsockopt](https://linux.die.net/man/2/getsockopt)** (2) system call.

gettimeofday [ *tv* [ *tz* ] ]
: The **[gettimeofday](https://linux.die.net/man/2/gettimeofday)** (2) system call.

getw *fp*

The **[getw](https://linux.die.net/man/3/getw)** (3) system call.
ioctl *fildes request data*
: The **[ioctl](https://linux.die.net/man/2/ioctl)** (2) system call.

kill *pid sig*
: The **[kill](https://linux.die.net/man/2/kill)** (2) system call.

lchown *pathname owner group*
: The **[lchown](https://linux.die.net/man/2/lchown)** (2) system call.

link *oldpath newpath*
: The **[link](https://linux.die.net/man/2/link)** (2) system call.

listen *fildes backlog*
: The **[listen](https://linux.die.net/man/2/listen)** (2) system call.

lseek *fildes offset whence*
: The **[lseek](https://linux.die.net/man/2/lseek)** (2) system call.

lstat *pathname*
: The **[lstat](https://linux.die.net/man/2/lstat)** (2) system call.

malloc *size*
: The **[malloc](https://linux.die.net/man/3/malloc)** (3) system call.

mkdir *pathname* [ *mode* ]
: The **[mkdir](https://linux.die.net/man/2/mkdir)** (2) system call.

mkdtemp *pathname*
: The **[mkdtemp](https://linux.die.net/man/3/mkdtemp)** (3) system call.

mknod *pathname mode dev*
: The **[mknod](https://linux.die.net/man/2/mknod)** (2) system call.

mkostemp *templat flags*
: The **[mkostemp](https://linux.die.net/man/3/mkostemp)** (3) system call.

mkstemp *templat*
: The **[mkstemp](https://linux.die.net/man/3/mkstemp)** (3) system call.

mktemp *pathname*
: The **[mktemp](https://linux.die.net/man/3/mktemp)** (3) system call.

mmap *data data_size prot flags fildes offset*
: The **[mmap](https://linux.die.net/man/2/mmap)** (2) system call.

munmap *data data_size*
: The **[munmap](https://linux.die.net/man/2/munmap)** (2) system call.

nice *inc*
: The **[nice](https://linux.die.net/man/2/nice)** (2) system call.

open *pathname flags* [ *mode* ]
: The **[open](https://linux.die.net/man/2/open)** (2) system call. The *pathname* argument may need to be quoted to insulate white space and punctuation from the shell. The *flags* argument may be numeric or symbolic. The *mode* argument may be numeric or symbolic.

opendir *pathname*
: The **[opendir](https://linux.die.net/man/3/opendir)** (3) system call.

pathconf *pathname name*
: The **[pathconf](https://linux.die.net/man/3/pathconf)** (3) system call.

pclose *fp*
: The **[pclose](https://linux.die.net/man/3/pclose)** (3) system call.

pipe *pipefd*
: The **[pipe](https://linux.die.net/man/2/pipe)** (2) system call.

poll *fds nfds timeout*
: The **[poll](https://linux.die.net/man/2/poll)** (2) system call.

popen *command flags*
: The **[popen](https://linux.die.net/man/3/popen)** (3) system call.

pread *fildes data data_size offset*
: The **[pread](https://linux.die.net/man/2/pread)** (2) system call.

ptrace *request pid addr data*
: The **[ptrace](https://linux.die.net/man/2/ptrace)** (2) system call.

putc *c fp*
: The **[putc](https://linux.die.net/man/3/putc)** (3) system call.

putchar *c*
: The **[putchar](https://linux.die.net/man/3/putchar)** (3) system call.

putenv *string*
: The **[putenv](https://linux.die.net/man/3/putenv)** (3) system call.

puts *s*

The **[puts](https://linux.die.net/man/3/puts)** (3) system call.
putw *value fp*
: The **[putw](https://linux.die.net/man/3/putw)** (3) system call.

pwrite *fildes data data_size offset*
: The **[pwrite](https://linux.die.net/man/2/pwrite)** (2) system call.

raise *sig*
: The **[raise](https://linux.die.net/man/3/raise)** (3) system call.

read *fildes data data-size*
: The **[read](https://linux.die.net/man/2/read)** (2) system call.

realloc *ptr size*
: The **[realloc](https://linux.die.net/man/3/realloc)** (3) system call.

realpath *pathname resolved_pathname*
: The **[realpath](https://linux.die.net/man/3/realpath)** (3) system call.

rename *oldpath newpath*
: The **[rename](https://linux.die.net/man/2/rename)** (2) system call.

readv *fildes iov* ...
: The **[readv](https://linux.die.net/man/2/readv)** (2) system call.

select *nfds readfds writefds exceptfds timeout*
: The **[select](https://linux.die.net/man/2/select)** (2) system call.

setbuf *fp data*
: The **[setbuf](https://linux.die.net/man/3/setbuf)** (3) system call.

setbuffer *fp data size*
: The **[setbuffer](https://linux.die.net/man/3/setbuffer)** (3) system call.

setdomainname *data data_size*
: The **[setdomainname](https://linux.die.net/man/2/setdomainname)** (2) system call.

setenv *name value overwrite*
: The **[setenv](https://linux.die.net/man/3/setenv)** (3) system call.

setgroups *data_size data*
: The **[setgroups](https://linux.die.net/man/2/setgroups)** (2) system call.

sethostname *name* [ *name_size* ]
: The **[sethostname](https://linux.die.net/man/2/sethostname)** (2) system call.

setlinebuf *fp*
: The **[setlinebuf](https://linux.die.net/man/3/setlinebuf)** (3) system call.

setpgid [ *pid* [ *pgid* ]]
: The **[setpgid](https://linux.die.net/man/2/setpgid)** (2) system call.

setpgrp *pid pgid*
: The **[setpgrp](https://linux.die.net/man/2/setpgrp)** (2) system call.

setsid

The **[setsid](https://linux.die.net/man/2/setsid)** (2) system call.
setsockopt *fildes level name data data_size*
: The **[setsockopt](https://linux.die.net/man/2/setsockopt)** (2) system call.

setvbuf *fp data mode size*
: The **[setvbuf](https://linux.die.net/man/3/setvbuf)** (3) system call.

shmat *shmid shmaddr shmflg*
: The **[shmat](https://linux.die.net/man/2/shmat)** (2) system call.

shmctl *shmid command data*
: The **[shmctl](https://linux.die.net/man/2/shmctl)** (2) system call.

signalfd *fildes mask flags*
: The **[signalfd](https://linux.die.net/man/2/signalfd)** (2) system call.

socket *domain type protocol*
: The **[socket](https://linux.die.net/man/2/socket)** (2) system call.

socketpair *domain type protocol sv*
: The **[socketpair](https://linux.die.net/man/2/socketpair)** (2) system call.

stat *pathname*
: The **[stat](https://linux.die.net/man/2/stat)** (2) system call.

statfs *pathname data*
: The **[statfs](https://linux.die.net/man/2/statfs)** (2) system call.

statvfs *pathname data*
: The **[statvfs](https://linux.die.net/man/2/statvfs)** (2) system call.

stime *t*

The **[stime](https://linux.die.net/man/2/stime)** (2) system call.
strdup *data*
: The **[strdup](https://linux.die.net/man/3/strdup)** (3) system call.

strerror
: The error given will be printed out with all known detail.

strndup *data data_size*
: The **[strndup](https://linux.die.net/man/3/strndup)** (3) system call.

strtod *nptr endptr*
: The **[strtod](https://linux.die.net/man/3/strtod)** (3) system call.

strtof *nptr endptr*
: The **[strtof](https://linux.die.net/man/3/strtof)** (3) system call.

strtol *nptr endptr base*
: The **[strtol](https://linux.die.net/man/3/strtol)** (3) system call.

strtold *nptr endptr*
: The **[strtold](https://linux.die.net/man/3/strtold)** (3) system call.

strtoll *nptr endptr base*
: The **[strtoll](https://linux.die.net/man/3/strtoll)** (3) system call.

strtoul *nptr endptr base*
: The **[strtoul](https://linux.die.net/man/3/strtoul)** (3) system call.

strtoull *nptr endptr base*
: The **[strtoull](https://linux.die.net/man/3/strtoull)** (3) system call.

symlink *oldpath newpath*
: The **[symlink](https://linux.die.net/man/2/symlink)** (2) system call.

system *command*
: The **[system](https://linux.die.net/man/3/system)** (3) system call.

tcdrain *fildes*
: The **[tcdrain](https://linux.die.net/man/3/tcdrain)** (3) system call.

tcflow *fildes action*
: The **[tcflow](https://linux.die.net/man/3/tcflow)** (3) system call.

tcflush *fildes selector*
: The **[tcflush](https://linux.die.net/man/3/tcflush)** (3) system call.

tcgetattr *fildes data*
: The **[tcgetattr](https://linux.die.net/man/3/tcgetattr)** (3) system call.

tcsendbreak *fildes duration*
: The **[tcsendbreak](https://linux.die.net/man/3/tcsendbreak)** (3) system call.

tcsetattr *fildes options data*
: The **[tcsetattr](https://linux.die.net/man/3/tcsetattr)** (3) system call.

telldir *dir*
: The **[telldir](https://linux.die.net/man/3/telldir)** (3) system call.

tempnam *dir prefix*
: The **[tempnam](https://linux.die.net/man/3/tempnam)** (3) system call.

time *t*

The **[time](https://linux.die.net/man/2/time)** (2) system call.
timerfd_create *clockid flags*
: The **[timerfd_create](https://linux.die.net/man/2/timerfd_create)** (2) system call.

tmpfile

The **[tmpfile](https://linux.die.net/man/3/tmpfile)** (3) system call.
tmpnam *pathname*
: The **[tmpnam](https://linux.die.net/man/3/tmpnam)** (3) system call.

truncate *pathname size*
: The **[truncate](https://linux.die.net/man/2/truncate)** (2) system call.

ungetc *c fp*
: The **[ungetc](https://linux.die.net/man/3/ungetc)** (3) system call.

unlink *pathname*
: The **[unlink](https://linux.die.net/man/2/unlink)** (2) system call.

unsetenv *name*
: The **[unsetenv](https://linux.die.net/man/3/unsetenv)** (3) system call.

ustat *dev ubuf*
: The **[ustat](https://linux.die.net/man/2/ustat)** (2) system call.

utime *pathname* [ *times* ]
: The **[utime](https://linux.die.net/man/2/utime)** (2) system call.

utimes *pathname data*
: The **[utimes](https://linux.die.net/man/2/utimes)** (2) system call.

vfork

The **[vfork](https://linux.die.net/man/2/vfork)** (2) system call.
wait *status*
: The **[wait](https://linux.die.net/man/2/wait)** (2) system call.

wait3 *status options rusage*
: The **[wait3](https://linux.die.net/man/2/wait3)** (2) system call.

wait4 *pid status options rusage*
: The **[wait4](https://linux.die.net/man/2/wait4)** (2) system call.

waitpid *pid status options*
: The **[waitpid](https://linux.die.net/man/2/waitpid)** (2) system call.

write *fildes data data-size*
: The **[write](https://linux.die.net/man/2/write)** (2) system call.

writev *fildes data data-size*
: The **[writev](https://linux.die.net/man/2/writev)** (2) system call.

Do not include the perentheses used to make the call.

## Options

The explain command understands the following options:

**-E**

The exit staus, success or fail, will be printed immediately before the *access* command terminates.
**-e** *number*
: The value of *errno* as a number ( *e.g.* 2), or as a symbol ( *e.g.* ENOENT), or as the text of its meaning ( *e.g.* No such file or directory *). You will need quotes to insulate spaces and punctuation from the shell.*

**-V**

Print the version of the *explain* executing.

## Exit Status

The explain command exits with status 1 on any error. The explain command only exits with status 0 if there are no errors.

## Copyright

explain version 0.52  
Copyright © 2008, 2009, 2010, 2011, 2012 Peter Miller

## Author

Written by Peter Miller <[pmiller@opensource.org.au](mailto:pmiller@opensource.org.au)>

## Referenced By

**[explain_lca2010](https://linux.die.net/man/1/explain_lca2010)** (1)