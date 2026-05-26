---
title: "exec(3): execute file - Linux man page"
source: "https://linux.die.net/man/3/exec"
---

# exec(3) - Linux man page

## Name

execl, execlp, execle, execv, execvp, execvpe - execute a file

## Synopsis

**#include <[unistd.h](https://linux.die.net/include/unistd.h)>**

**extern char **environ;**

**int execl(const char *** *path* **, const char *** *arg* **, ...);  
int execlp(const char *** *file* **, const char *** *arg* **, ...);  
int execle(const char *** *path* **, const char *** *arg* **,  
..., char * const** *envp* **[]);  
int execv(const char *** *path* **, char *const** *argv* **[]);  
int execvp(const char *** *file* **, char *const** *argv* **[]);  
int execvpe(const char *** *file* **, char *const** *argv* **[],  
char *const** *envp* **[]);**

Feature Test Macro Requirements for glibc (see **[feature_test_macros](https://linux.die.net/man/7/feature_test_macros)** (7)):

**execvpe** (): _GNU_SOURCE

## Description

The **exec** () family of functions replaces the current process image with a new process image. The functions described in this manual page are front-ends for **[execve](https://linux.die.net/man/2/execve)** (2). (See the manual page for **[execve](https://linux.die.net/man/2/execve)** (2) for further details about the replacement of the current process image.)

The initial argument for these functions is the name of a file that is to be executed.

The *const char *arg* and subsequent ellipses in the **execl** (), **execlp** (), and **execle** () functions can be thought of as *arg0* , *arg1* , ..., *argn* . Together they describe a list of one or more pointers to null-terminated strings that represent the argument list available to the executed program. The first argument, by convention, should point to the filename associated with the file being executed. The list of arguments *must* be terminated by a NULL pointer, and, since these are variadic functions, this pointer must be cast *(char *) NULL* .

The **execv** (), **execvp** (), and **execvpe** () functions provide an array of pointers to null-terminated strings that represent the argument list available to the new program. The first argument, by convention, should point to the filename associated with the file being executed. The array of pointers *must* be terminated by a NULL pointer.

The **execle** () and **execvpe** () functions allow the caller to specify the environment of the executed program via the argument *envp* . The *envp* argument is an array of pointers to null-terminated strings and *must* be terminated by a NULL pointer. The other functions take the environment for the new process image from the external variable *environ* in the calling process.

**Special semantics for execlp() and execvp()**

The **execlp** (), **execvp** (), and **execvpe** () functions duplicate the actions of the shell in searching for an executable file if the specified filename does not contain a slash (/) character. The file is sought in the colon-separated list of directory pathnames specified in the **PATH** environment variable. If this variable isn't defined, the path list defaults to the current directory followed by the list of directories returned by *confstr(_CS_PATH)* . (This **[confstr](https://linux.die.net/man/3/confstr)** (3) call typically returns the value "/bin:/usr/bin".)

If the specified filename includes a slash character, then **PATH** is ignored, and the file at the specified pathname is executed.

In addition, certain errors are treated specially.

If permission is denied for a file (the attempted **[execve](https://linux.die.net/man/2/execve)** (2) failed with the error **EACCES** ), these functions will continue searching the rest of the search path. If no other file is found, however, they will return with *errno* set to **EACCES** .

If the header of a file isn't recognized (the attempted **[execve](https://linux.die.net/man/2/execve)** (2) failed with the error **ENOEXEC** ), these functions will execute the shell ( */bin/sh* ) with the path of the file as its first argument. (If this attempt fails, no further searching is done.)

## Return Value

The **exec** () functions only return if an error has occurred. The return value is -1, and *errno* is set to indicate the error.

## Errors

All of these functions may fail and set *errno* for any of the errors specified for **[execve](https://linux.die.net/man/2/execve)** (2).

## Versions

The **execvpe** () function first appeared in glibc 2.11.

## Conforming To

POSIX.1-2001, POSIX.1-2008.

The **execvpe** () function is a GNU extension.

## Notes

On some other systems, the default path (used when the environment does not contain the variable **PATH** ) has the current working directory listed after */bin* and */usr/bin* , as an anti-Trojan-horse measure. Linux uses here the traditional "current directory first" default path.

The behavior of **execlp** () and **execvp** () when errors occur while attempting to execute the file is historic practice, but has not traditionally been documented and is not specified by the POSIX standard. BSD (and possibly other systems) do an automatic sleep and retry if **ETXTBSY** is encountered. Linux treats it as a hard error and returns immediately.

Traditionally, the functions **execlp** () and **execvp** () ignored all errors except for the ones described above and **ENOMEM** and **E2BIG** , upon which they returned. They now return if any error other than the ones described above occurs.

## See Also

**[sh](https://linux.die.net/man/1/sh)** (1), **[execve](https://linux.die.net/man/2/execve)** (2), **[fork](https://linux.die.net/man/2/fork)** (2), **[ptrace](https://linux.die.net/man/2/ptrace)** (2), **[fexecve](https://linux.die.net/man/3/fexecve)** (3), **[environ](https://linux.die.net/man/7/environ)** (7)

## Referenced By

**[atexit](https://linux.die.net/man/3/atexit)** (3), **[collectd-exec](https://linux.die.net/man/5/collectd-exec)** (5), **[environ](https://linux.die.net/man/5/environ)** (5), **[getpid](https://linux.die.net/man/2/getpid)** (2), **[glob](https://linux.die.net/man/3/glob)** (3), **[ibv_fork_init](https://linux.die.net/man/3/ibv_fork_init)** (3), **[libssh2_sftp_statvfs](https://linux.die.net/man/3/libssh2_sftp_statvfs)** (3), **[on_exit](https://linux.die.net/man/3/on_exit)** (3), **[statvfs](https://linux.die.net/man/2/statvfs)** (2), **[stdin](https://linux.die.net/man/3/stdin)** (3), **[sysconf](https://linux.die.net/man/3/sysconf)** (3), **[system](https://linux.die.net/man/3/system)** (3), **[vfork](https://linux.die.net/man/2/vfork)** (2), **[x11vnc](https://linux.die.net/man/1/x11vnc)** (1)