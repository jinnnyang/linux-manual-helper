---
title: "nodeupdown_errnum(3): nodeupdown error routines - Linux man page"
source: "https://linux.die.net/man/3/nodeupdown_errnum"
---

# nodeupdown_errnum(3) - Linux man page

## Name

nodeupdown_errnum, nodeupdown_strerror, nodeupdown_errormsg, nodeupdown_perror - nodeupdown error routines

## Synopsis

**#include <nodeupdown.h>**

**int nodeupdown_errnum(nodeupdown_t handle);**

**char *nodeupdown_strerror(int errnum);**

**char *nodeupdown_errormsg(nodeupdown_t handle);**

**void nodeupdown_perror(nodeupdown_t handle, const char *msg);**

## Description

**nodeupdown_errnum()** returns the error code stored in *handle* .

**nodeupdown_strerror()** returns a pointer to a string describing the error code *errnum* .

Generally, an error code is retrieved by **nodeupdown_errnum()** and then passed to **nodeupdown_strerror()** .

**nodeupdown_errormsg()** returns a pointer to a string describing the error stored in *handle* . It is logically equivalent to:

char *nodeupdown_strerror(nodeupdown_errnum(nodeupdown_t handle));

**nodeupdown_perror()** is similar to **[perror](https://linux.die.net/man/3/perror)** (3). It produces a message on standard error output, describing the error stored in *handle* . If *msg* is not NULL, the string pointed to by *msg* , a colon, and a blank are printed before the error message.

## Files

/usr/include/nodeupdown.h

## Referenced By

**[libnodeupdown](https://linux.die.net/man/3/libnodeupdown)** (3), **[nodeupdown_get_up_nodes_list](https://linux.die.net/man/3/nodeupdown_get_up_nodes_list)** (3), **[nodeupdown_get_up_nodes_string](https://linux.die.net/man/3/nodeupdown_get_up_nodes_string)** (3), **[nodeupdown_handle_destroy](https://linux.die.net/man/3/nodeupdown_handle_destroy)** (3), **[nodeupdown_is_node_up](https://linux.die.net/man/3/nodeupdown_is_node_up)** (3), **[nodeupdown_last_up_time](https://linux.die.net/man/3/nodeupdown_last_up_time)** (3), **[nodeupdown_load_data](https://linux.die.net/man/3/nodeupdown_load_data)** (3), **[nodeupdown_nodelist_create](https://linux.die.net/man/3/nodeupdown_nodelist_create)** (3), **[nodeupdown_up_count](https://linux.die.net/man/3/nodeupdown_up_count)** (3)