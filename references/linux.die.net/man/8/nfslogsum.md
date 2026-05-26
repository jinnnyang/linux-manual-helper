---
title: "nfslogsum(8): summarize nfswatch log file - Linux man page"
source: "https://linux.die.net/man/8/nfslogsum"
---

# nfslogsum(8) - Linux man page

## Name

nfslogsum - summarize **nfswatch** log file

## Synopsis

**nfslogsum** [ *-n* ] [ **-v** ] [ *logfile* ]

## Description

*nfslogsum* summarizes log files produced by the *nfswatch* program. By default the log file *nfswatch.log* is summarized; an alternate log file can be specified on the command line.

Each *nfswatch* log file may contain one or more log sessions, each indicated by a header which is printed when logging is turned on. For each log session, *nfslogsum* tallies up the interval packet totals and prints out a one-page summary of the log session. Total packets and percentages are tabulated for each category and displayed.

The **-n** option tells *nfslogsum* to read only the first *n* entries in the log file. This is useful for summarizing log files in cumulative ''chunks''.

If the **-v** option is given, *nfslogsum* will produce a ''verbose'' summary of the log file. In addition to the summary information printed as described above, a summary of how many calls to each procedure were made on each file system and individual file will be printed. This summary information is divided into three sections of six columns each. The columns are headed by the names of the procedures; these are described briefly below:

**NULLPROC**
: Do nothing. This procedure is provided to allow server response testing and timing.

**GETATTR**
: Get file attributes (type, mode, number of links, owner's uid, owner's gid, size, access, modification and change times, etc.). This procedure is used by the ***[stat](https://linux.die.net/man/2/stat)** (2)* system call, as well as several others.

**SETATTR**
: Set file attributes (mode, owner's uid, owner's gid, size in bytes, access and modification times). This procedure is used by system calls such as ***[chmod](https://linux.die.net/man/2/chmod)** (2)* , ***[chown](https://linux.die.net/man/2/chown)** (2)* , ***[truncate](https://linux.die.net/man/2/truncate)** (2)* , and so on.

**GETROOT**
: Get file system root. This procedure is obsolete, and has been replaced by a MOUNT Protocol procedure.

**LOOKUP**
: Look up file name. This procedure is used to obtain an initial file handle for use in current and future requests on that file, and is used by many different system calls.

**READLINK**
: Read from symbolic link. This procedure is used by the **readlink** system call, and by the kernel.

**READ**
: Read data from file. This procedure is used by the ***[read](https://linux.die.net/man/2/read)** (2)* system call.

**WCACHE**
: Write to cache. Unused in the current protocol revision.

**WRITE**
: Write data to file. This procedure is used by the ***[write](https://linux.die.net/man/2/write)** (2)* system call.

**CREATE**
: Create file. This procedure is used by the ***[creat](https://linux.die.net/man/2/creat)** (2)* and ***[open](https://linux.die.net/man/2/open)** (2)* system calls.

**REMOVE**
: Remove file. This procedure is used by the ***[unlink](https://linux.die.net/man/2/unlink)** (2)* system call.

**RENAME**
: Rename file. This procedure is used by the **rename** system call.

**LINK**
: Create link to file. This procedure is used by the ***[link](https://linux.die.net/man/2/link)** (2)* system call.

**SYMLINK**
: Create symbolic link to file. This procedure is used by the ***[symlink](https://linux.die.net/man/2/symlink)** (2)* system call.

**MKDIR**
: Create directory. This procedure is used by the ***[mkdir](https://linux.die.net/man/2/mkdir)** (2)* system call.

**RMDIR**
: Remove directory. This procedure is used by the ***[rmdir](https://linux.die.net/man/2/rmdir)** (2)* system call.

**READDIR**
: Read entries from directory. Generally only one READDIR call is needed per directory, since a variable number of entries can be returned.

**STATFS**
: Get file system attributes (transfer size, block size, blocks in use, blocks free). This procedure is used by the ***[statfs](https://linux.die.net/man/2/statfs)** (2)* system call.

## See Also

***nfswatch** (8L)*

## Bugs

*nfslogsum* is exteremely sensitive to the format of the log file produced by *nfswatch* . The log file should not be edited or changed before feeding it to *nfslogsum* .

## Author

David A. Curry  
Purdue University  
Engineering Computer Network  
1285 Electrical Engineering Building  
West Lafayette, IN 47907-1285  
[davy@ecn.purdue.edu](mailto:davy@ecn.purdue.edu)