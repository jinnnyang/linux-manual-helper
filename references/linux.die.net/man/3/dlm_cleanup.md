---
title: dlm_cleanup(3) - Linux man pagetemu
source: "https://linux.die.net/man/3/dlm_cleanup"
---

# dlm_cleanup(3) - Linux man page

## Name

libdlm - dlm_get_fd, dlm_dispatch, dlm_pthread_init, dlm_ls_pthread_init, dlm_cleanup

## Synopsis

```
#include <libdlm.h>

int dlm_pthread_init();
int dlm_ls_pthread_init(dlm_lshandle_t lockspace);
int dlm_pthread_cleanup();
int dlm_get_fd(void);
int dlm_dispatch(int fd);
link with -ldlm
```

## Description

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEOXJEZfXqsN1iaDAAesOrwg&pixel=true) ![https://img.kwcdn.com/product/fancy/90aca99a-2ed6-4ca9-abfa-c9c3f714eb76.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/90aca99a-2ed6-4ca9-abfa-c9c3f714eb76.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/0dba79443be04f109bd6fb2128ce4a7c-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/0dba79443be04f109bd6fb2128ce4a7c-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://mktimg.kwcdn.com/material-image/dpa/autotask/90135842-44da-11f1-9b9c-0a580aa916c2_q100.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://mktimg.kwcdn.com/material-image/dpa/autotask/90135842-44da-11f1-9b9c-0a580aa916c2_q100.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/637900a2/344274e5-4d39-49f6-b504-eaa2ecb6522d/d7d70d31da89d31caf9e99a2c81bd7ed.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/637900a2/344274e5-4d39-49f6-b504-eaa2ecb6522d/d7d70d31da89d31caf9e99a2c81bd7ed.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaRZh0qfd17lK1ORpPK4Cyh64Zi-JSqeYYHk3sADuFqNVvtvYXrnYC3LPR6rWXevhmyh9mgx74N0bWZXzHh8a60cZvVmlg) libdlm provides the programmatic userspace interface to the Distributed Lock manager. It provides all the calls you need to manipulate locks & lockspaces  
libdlm can be used in pthread or non-pthread applications. For pthread applications simply call the following function before doing any lock operations. If you're using pthreads, remember to define _REENTRANT at the top of the program or using -D_REENTRANT on the compile line.  
pthreads is the normal way of using the DLM. This way you simply initialize the DLM's thread and all the AST routines will be delivered in that thread. You just call the dlm_lock() etc routines in the main line of your program.  
If you don't want to use pthreads or you want to handle the dlm callback ASTs yourself then you can get an FD handle to the DLM device and call **dlm_dispatch()** on it whenever it becomes active. That was ASTs will be delivered in the context of the thread/process that called **dlm_dispatch().**

### int dlm_pthread_init()

Creates a thread to receive all lock ASTs. The AST callback function for lock operations will be called in the context of this thread. If there is a potential for local resource access conflicts you must provide your own pthread-based locking in the AST routine.

### int dlm_ls_pthread_init(dlm_lshandle_t lockspace)

As dlm_pthread_init but initializes a thread for the specified lockspace.

### int dlm_pthread_cleanup()

Cleans up the default lockspace threads after use. Normally you don't need to call this, but if the locking code is in a dynamically loadable shared library this will probably be necessary.  
For non-pthread based applications the DLM provides a file descriptor that the program can feed into poll/select. If activity is detected on that FD then a dispatch function should be called:

### int dlm_get_fd()

Returns a file-descriptor for the DLM suitable for passing in to poll() or select().

### int dlm_dispatch(int fd)

Reads from the DLM and calls any AST routines that may be needed. This routine runs in the context of the caller so no extra locking is needed to protect local resources.

## libdlm_lt

There also exists a "light" version of the libdlm library called libdlm_lt. This is provided for those applications that do not want to use pthread functions. If you use this library it is important that your application is NOT compiled with -D_REENTRANT or linked with libpthread.

## Examples

Create a lockspace and start a thread to deliver its callbacks:

```
dlm_lshandle_t ls;
ls = dlm_create_lockspace("myLS", 0660);
dlm_ls_pthread_init(ls);
 ...
status = dlm_ls_lock(ls,
                     ... );
```

Using ***[poll](https://linux.die.net/man/2/poll)** (2)* to wait for and dispatch ASTs

```
static int poll_for_ast(dlm_lshandle_t ls)
{
    struct pollfd pfd;
    pfd.fd = dlm_ls_get_fd(ls);
    pfd.events = POLLIN;
    while (!ast_called)
    {
        if (poll(&pfd, 1, 0) < 0)
        {
            perror("poll");
            return -1;
        }
        dlm_dispatch(dlm_ls_get_fd(ls));
    }
    ast_called = 0;
    return 0;
}
```

## See Also

***libdlm** (3)* , ***[dlm_lock](https://linux.die.net/man/3/dlm_lock)** (3)* , ***[dlm_unlock](https://linux.die.net/man/3/dlm_unlock)** (3)* , ***[dlm_open_lockspace](https://linux.die.net/man/3/dlm_open_lockspace)** (3)* , ***[dlm_create_lockspace](https://linux.die.net/man/3/dlm_create_lockspace)** (3)* , ***[dlm_close_lockspace](https://linux.die.net/man/3/dlm_close_lockspace)** (3)* , ***[dlm_release_lockspace](https://linux.die.net/man/3/dlm_release_lockspace)** (3)*