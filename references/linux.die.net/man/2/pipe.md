---
title: "pipe(2): create pipe - Linux man page"
source: "https://linux.die.net/man/2/pipe"
---

# pipe(2) - Linux man page

## Name

pipe, pipe2 - create pipe

## Synopsis

```
#include <unistd.h>
int pipe(int pipefd[2]);
#define _GNU_SOURCE             /* See  feature_test_macros (7) */#include
<fcntl.h>              /* Obtain O_* constant definitions */#include <unistd.h>
int pipe2(int pipefd[2], int flags);
```

## Description

**pipe** () creates a pipe, a unidirectional data channel that can be used for interprocess communication. The array *pipefd* is used to return two file descriptors referring to the ends of the pipe. *pipefd[0]* refers to the read end of the pipe. *pipefd[1]* refers to the write end of the pipe. Data written to the write end of the pipe is buffered by the kernel until it is read from the read end of the pipe. For further details, see ***[pipe](https://linux.die.net/man/7/pipe)** (7)* .

If *flags* is 0, then **pipe2** () is the same as **pipe** (). The following values can be bitwise ORed in *flags* to obtain different behavior:

**O_NONBLOCK**
: Set the **O_NONBLOCK** file status flag on the two new open file descriptions. Using this flag saves extra calls to ***[fcntl](https://linux.die.net/man/2/fcntl)** (2)* to achieve the same result.

**O_CLOEXEC**
: Set the close-on-exec ( **FD_CLOEXEC** ) flag on the two new file descriptors. See the description of the same flag in ***[open](https://linux.die.net/man/2/open)** (2)* for reasons why this may be useful.

## Return Value

On success, zero is returned. On error, -1 is returned, and *errno* is set appropriately.

## Errors

**EFAULT**
: *pipefd* is not valid.

**EINVAL**
: ( **pipe2** ()) Invalid value in *flags* .

**EMFILE**
: Too many file descriptors are in use by the process.

**ENFILE**
: The system limit on the total number of open files has been reached.

## Versions

**pipe2** () was added to Linux in version 2.6.27; glibc support is available starting with version 2.9.

## Conforming to

**pipe** (): POSIX.1-2001.

**pipe2** () is Linux-specific.

## Example

The following program creates a pipe, and then ***[fork](https://linux.die.net/man/2/fork)** (2)* s to create a child process; the child inherits a duplicate set of file descriptors that refer to the same pipe. After the ***[fork](https://linux.die.net/man/2/fork)** (2)* , each process closes the descriptors that it doesn't need for the pipe (see ***[pipe](https://linux.die.net/man/7/pipe)** (7)* ). The parent then writes the string contained in the program's command-line argument to the pipe, and the child reads this string a byte at a time from the pipe and echoes it on standard output.

```
#include <sys/wait.h>
#include <stdio.h>
#include <stdlib.h>
#include <unistd.h>
#include <string.h>
int
main(int argc, char *argv[])
{
    int pipefd[2];
    pid_t cpid;
    char buf;
    if (argc != 2) {
    fprintf(stderr, "Usage: %s <string>\n", argv[0]);
    exit(EXIT_FAILURE);
    }
    if (pipe(pipefd) == -1) {
        perror("pipe");
        exit(EXIT_FAILURE);
    }
    cpid = fork();
    if (cpid == -1) {
        perror("fork");
        exit(EXIT_FAILURE);
    }
    if (cpid == 0) {    /* Child reads from pipe */
        close(pipefd[1]);          /* Close unused write end */
        while (read(pipefd[0], &buf, 1) > 0)
            write(STDOUT_FILENO, &buf, 1);
        write(STDOUT_FILENO, "\n", 1);
        close(pipefd[0]);
        _exit(EXIT_SUCCESS);
    } else {            /* Parent writes argv[1] to pipe */
        close(pipefd[0]);          /* Close unused read end */
        write(pipefd[1], argv[1], strlen(argv[1]));
        close(pipefd[1]);          /* Reader will see EOF */
        wait(NULL);                /* Wait for child */
        exit(EXIT_SUCCESS);
    }
}
```

## See Also

***[fork](https://linux.die.net/man/2/fork)** (2)* , ***[read](https://linux.die.net/man/2/read)** (2)* , ***[socketpair](https://linux.die.net/man/2/socketpair)** (2)* , ***[write](https://linux.die.net/man/2/write)** (2)* , ***[popen](https://linux.die.net/man/3/popen)** (3)* , ***[pipe](https://linux.die.net/man/7/pipe)** (7)*

## Referenced By

**[capabilities](https://linux.die.net/man/7/capabilities)** (7), **[csh](https://linux.die.net/man/1/csh)** (1), **[event](https://linux.die.net/man/3/event)** (3), **[eventfd](https://linux.die.net/man/2/eventfd)** (2), **[eventtest](https://linux.die.net/man/6/eventtest)** (6), **[explain](https://linux.die.net/man/1/explain)** (1), **[explain](https://linux.die.net/man/3/explain)** (3), **[explain_pipe](https://linux.die.net/man/3/explain_pipe)** (3), **[explain_pipe_or_die](https://linux.die.net/man/3/explain_pipe_or_die)** (3), **[fifo](https://linux.die.net/man/4/fifo)** (4), **[fifo](https://linux.die.net/man/7/fifo)** (7), **[getrlimit](https://linux.die.net/man/2/getrlimit)** (2), **[iv_event_raw](https://linux.die.net/man/3/iv_event_raw)** (3), **[ksh](https://linux.die.net/man/1/ksh)** (1), **[ksh93](https://linux.die.net/man/1/ksh93)** (1), **[man-pages](https://linux.die.net/man/7/man-pages)** (7), **[mksh](https://linux.die.net/man/1/mksh)** (1), **[pmdaconnect](https://linux.die.net/man/3/pmdaconnect)** (3), **[sec](https://linux.die.net/man/1/sec)** (1), **[shmux](https://linux.die.net/man/1/shmux)** (1), **[stat](https://linux.die.net/man/2/stat)** (2)