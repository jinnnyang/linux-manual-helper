---
title: "curl_multi_init(3): create multi handle - Linux man page"
source: "https://linux.die.net/man/3/curl_multi_init"
---

# curl_multi_init(3) - Linux man page

## Name

curl_multi_init - create a multi handle

## Synopsis

**#include <curl/curl.h>**

**CURLM *curl_multi_init( );**

## Description

This function returns a CURLM handle to be used as input to all the other multi-functions, sometimes referred to as a multi handle in some places in the documentation. This init call MUST have a corresponding call to ***[curl_multi_cleanup](https://linux.die.net/man/3/curl_multi_cleanup)** (3)* when the operation is complete.

## Return Value

If this function returns NULL, something went wrong and you cannot use the other curl functions.

## See Also

**[curl_multi_cleanup](https://linux.die.net/man/3/curl_multi_cleanup)** (3), **[curl_global_init](https://linux.die.net/man/3/curl_global_init)** (3), **[curl_easy_init](https://linux.die.net/man/3/curl_easy_init)** (3)

## Referenced By

**[curl_multi_add_handle](https://linux.die.net/man/3/curl_multi_add_handle)** (3), **[curl_multi_fdset](https://linux.die.net/man/3/curl_multi_fdset)** (3), **[curl_multi_info_read](https://linux.die.net/man/3/curl_multi_info_read)** (3), **[curl_multi_perform](https://linux.die.net/man/3/curl_multi_perform)** (3), **[curl_multi_remove_handle](https://linux.die.net/man/3/curl_multi_remove_handle)** (3), **[curl_multi_setopt](https://linux.die.net/man/3/curl_multi_setopt)** (3), **[curl_multi_socket](https://linux.die.net/man/3/curl_multi_socket)** (3), **[curl_multi_socket_action](https://linux.die.net/man/3/curl_multi_socket_action)** (3), **[curl_multi_timeout](https://linux.die.net/man/3/curl_multi_timeout)** (3), **[libcurl-multi](https://linux.die.net/man/3/libcurl-multi)** (3), **[libcurl-tutorial](https://linux.die.net/man/3/libcurl-tutorial)** (3)