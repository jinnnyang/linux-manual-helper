---
title: "execle(3): execute file - Linux man pagetemu"
source: "https://linux.die.net/man/3/execle"
---

# execle(3) - Linux man page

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

**[pam_getenvlist](https://linux.die.net/man/3/pam_getenvlist)** (3) '9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEKctiqpd-2NINuhna1nY3_M&pixel=true) ![https://img.kwcdn.com/product/fancy/90aca99a-2ed6-4ca9-abfa-c9c3f714eb76.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/90aca99a-2ed6-4ca9-abfa-c9c3f714eb76.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/637900a2/344274e5-4d39-49f6-b504-eaa2ecb6522d/d7d70d31da89d31caf9e99a2c81bd7ed.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/637900a2/344274e5-4d39-49f6-b504-eaa2ecb6522d/d7d70d31da89d31caf9e99a2c81bd7ed.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/f4d2a316b38b4f509944f859cf160ce7-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/f4d2a316b38b4f509944f859cf160ce7-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/Fancyalgo/VirtualModelMatting/fb913d9b26fa571c527fce416c2e72fc.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/Fancyalgo/VirtualModelMatting/fb913d9b26fa571c527fce416c2e72fc.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaQVjbUkj0TfwKPbsfq7AtzgFrb1MXFv7AfI5VNRqR-du6RXRkoTLUNeD5W-EqNiynxC2ck8ro5UNnioyaexH3rGV5BuqA)