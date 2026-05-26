---
title: lam_rfposix(2) - Linux man page
source: "https://linux.die.net/man/2/lam_rfposix"
---

# lam_rfposix(2) - Linux man page

## Name

lam_rfposix - LAM POSIX-like remote file service

## Description

The remote file daemon, filed, provides POSIX file access for any client process in the LAM multicomputer. Some services are LAM specific (see **[lam_rfrmfd](https://linux.die.net/man/2/lam_rfrmfd)** (2))). Most of services mirror local POSIX services and these are listed below.

**[open](https://linux.die.net/man/2/open)** (2) open file

: 
  **[close](https://linux.die.net/man/2/close)** (2)
  
  close file descriptor
  
  **[read](https://linux.die.net/man/2/read)** (2)
  
  read input
  
  **[write](https://linux.die.net/man/2/write)** (2)
  
  write output
  
  **[lseek](https://linux.die.net/man/2/lseek)** (2)
  
  set or increment position in file
  
  **[access](https://linux.die.net/man/2/access)** (2)
  
  check permissions and/or existance of a file
  
  **[mkdir](https://linux.die.net/man/2/mkdir)** (2)
  
  create a directory
  
  **[chdir](https://linux.die.net/man/2/chdir)** (2)
  
  change current working directory
  
  **[fstat](https://linux.die.net/man/2/fstat)** (2)
  
  get status on a file descriptor
  
  **[stat](https://linux.die.net/man/2/stat)** (2)
  
  get status on a file name
  
  **[dup](https://linux.die.net/man/2/dup)** (2)
  
  duplicate a file descriptor
  
  **[dup2](https://linux.die.net/man/2/dup2)** (2)
  
  duplicate a file descriptor to a specific handle
  
  **[system](https://linux.die.net/man/3/system)** (3)
  
  issue a command to **[sh](https://linux.die.net/man/1/sh)** (1)
  
  **[rmdir](https://linux.die.net/man/2/rmdir)** (2)
  
  remove a directory
  
  **[unlink](https://linux.die.net/man/2/unlink)** (2)
  
  remove a file
  
  **[getwd](https://linux.die.net/man/3/getwd)** (3)
  
  get name of current working directory
  
  **[ftruncate](https://linux.die.net/man/2/ftruncate)** (2)
  
  set open file to specified length
  
  **[truncate](https://linux.die.net/man/2/truncate)** (2)
  
  set named file to specified length

The names of the LAM versions of these functions are prepended with 'lam_rf', for example *lam_rfopen()* , *lam_rfclose()* , etc. The parameters are the same as in the POSIX calls. Special flag bits passed to **lam_rfopen** (2) will invoke special LAM functionality. These flags, defined in <freq.h>, are listed below.

LAM_O_LOCK lock a file permanently active

: 
  LAM_O_REUSE
  
  reuse existing open descriptor with same file name
  
  LAM_O_1WAY
  
  do not reply to write requests
  
  LAM_O_DINT4
  
  data are four-byte integers
  
  LAM_O_DFLT4
  
  data are four-byte reals (single precision)
  
  LAM_O_DFLT8
  
  data are eight-byte reals (double precision)

By default, files are accessed on the origin node. The node ID of a file can be specified by prepending the file name with the node ID and a ':'. The example below opens the file "foo" on node 15.
: lam_rfopen("15:foo", O_RDWR, 0);

An active LAM file descriptor has an associated open POSIX file descriptor. Since the daemon can maintain only a limited number of open POSIX files, it periodically has to close them and reopen them for a different LAM file descriptor. The global number of LAM file descriptors is unlimited, as are the clients of the remote file service. Thus, performance problems (like thrashing) may be avoided by locking certain files in an active state. Locked LAM file descriptors will maintain their open POSIX descriptors until closed by the client. Do not overuse this facility.

Most of the POSIX-like services behave exactly as in POSIX (in fact, the genuine article is eventually called). The exception is lam_rfwrite() when the data size is greater than the LAM network message size (as defined in <net.h>). Such requests have to be packetized. The daemon treats each packet as an individual write request in order to remain simple and stateless. Therefore, long writes on asynchronous descriptors are not atomic.

## Bugs

The daemon does not allow read access to any filename starting with "/dev/". This is done to prevent the possibility of the daemon blocking on a slow device, such as a tty. This limitation will be removed in the future.

## See Also

**[lam_rfstate](https://linux.die.net/man/2/lam_rfstate)** (2), **[lam_rfrmfd](https://linux.die.net/man/2/lam_rfrmfd)** (2)

## Referenced By

**[lamf_rfclose](https://linux.die.net/man/2/lamf_rfclose)** (2), **[lamf_rfwrite](https://linux.die.net/man/2/lamf_rfwrite)** (2)