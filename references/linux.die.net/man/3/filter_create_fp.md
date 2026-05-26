---
title: filter_create_fp(3) - Linux man page
source: "https://linux.die.net/man/3/filter_create_fp"
---

# filter_create_fp(3) - Linux man page

## Name

filter_create_fp - similar to filter_create_fd except with buffered FILE*

## Synopsis

```
#include <util/filter.h>

NEOERR *filter_create_fp(const char *cmd, FILE **in, FILE **out, FILE **err,

                         pid_t *pid);
```

## Arguments

cmd -> the sub command to execute. Will be executed with  
/bin/sh -c  
in -> pointer to return the stdin pipe, or NULL if you don't  
want the stdin pipe  
out -> pointer to return the stdout pipe, or NULL if you don't  
want the stdout pipe  
err -> pointer to return the stderr pipe, or NULL if you don't

want the stderr pipe

## Description

filter_create_fp is identical to filter_create_fd, except each of the pipes is wrapped in a buffered stdio FILE

## Return Value

in -> the stdin FILE of the sub process  
out -> the stdout FILE of the sub process  
err -> the stderr FILE of the sub process  
pid -> the pid of the sub process

## See Also

***[filter_wait](https://linux.die.net/man/3/filter_wait)** (3)* , ***filter_create_fp** (3)* , **filter_create_fd**

## Referenced By

**[filter_create_fd](https://linux.die.net/man/3/filter_create_fd)** (3)