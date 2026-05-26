---
title: curl_multi_fdset(3) - Linux man page
source: "https://linux.die.net/man/3/curl_multi_fdset"
---

# curl_multi_fdset(3) - Linux man page

## Name

curl_multi_fdset - extracts file descriptor information from a multi handle

## Synopsis

```
#include <curl/curl.h>

CURLMcode curl_multi_fdset(CURLM *multi_handle,
                           fd_set *read_fd_set,
                           fd_set *write_fd_set,
                           fd_set *exc_fd_set,
                           int *max_fd);
```

## Description

This function extracts file descriptor information from a given multi_handle. libcurl returns its fd_set sets. The application can use these to select() on, but be sure to FD_ZERO them before calling this function as ***curl_multi_fdset** (3)* only adds its own descriptors, it doesn't zero or otherwise remove any others. The ***[curl_multi_perform](https://linux.die.net/man/3/curl_multi_perform)** (3)* function should be called as soon as one of them is ready to be read from or written to.

If no file descriptors are set by libcurl, *max_fd* will contain -1 when this function returns. Otherwise it will contain the higher descriptor number libcurl set.

You should also be aware that when doing select(), you should consider using a rather small (single-digit number of seconds) timeout and call *curl_multi_perform* regularly - even if no activity has been seen on the fd_sets - as otherwise libcurl-internal retries and timeouts may not work as you'd think and want.

Starting with libcurl 7.16.0, you should use **curl_multi_timeout** to figure out how long to wait for action.

## Return Value

CURLMcode type, general libcurl multi interface error code. See ***[libcurl-errors](https://linux.die.net/man/3/libcurl-errors)** (3)*

## See Also

**[curl_multi_cleanup](https://linux.die.net/man/3/curl_multi_cleanup)** (3), **[curl_multi_init](https://linux.die.net/man/3/curl_multi_init)** (3), **[curl_multi_timeout](https://linux.die.net/man/3/curl_multi_timeout)** (3)

## Referenced By

**[curl_multi_socket](https://linux.die.net/man/3/curl_multi_socket)** (3), **[curl_multi_socket_action](https://linux.die.net/man/3/curl_multi_socket_action)** (3), **[libcurl-multi](https://linux.die.net/man/3/libcurl-multi)** (3), **[libcurl-tutorial](https://linux.die.net/man/3/libcurl-tutorial)** (3)