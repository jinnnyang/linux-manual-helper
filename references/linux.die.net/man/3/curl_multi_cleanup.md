---
title: "curl_multi_cleanup(3): close down multi session - Linux man page"
source: "https://linux.die.net/man/3/curl_multi_cleanup"
---

# curl_multi_cleanup(3) - Linux man page

## Name

curl_multi_cleanup - close down a multi session

## Synopsis

**#include <curl/curl.h>**

**CURLMcode curl_multi_cleanup( CURLM *multi_handle );**

## Description

Cleans up and removes a whole multi stack. It does not free or touch any individual easy handles in any way - they still need to be closed individually, using the usual ***[curl_easy_cleanup](https://linux.die.net/man/3/curl_easy_cleanup)** (3)* way. The order of cleaning up should be:

1 - ***[curl_multi_remove_handle](https://linux.die.net/man/3/curl_multi_remove_handle)** (3)* before any easy handles are cleaned up

2 - ***[curl_easy_cleanup](https://linux.die.net/man/3/curl_easy_cleanup)** (3)* can now be called independently since the easy handle is no longer connected to the multi handle

3 - ***curl_multi_cleanup** (3)* should be called when all easy handles are removed

## Return Value

CURLMcode type, general libcurl multi interface error code.

## See Also

**[curl_multi_init](https://linux.die.net/man/3/curl_multi_init)** (3), **[curl_easy_cleanup](https://linux.die.net/man/3/curl_easy_cleanup)** (3), **[curl_easy_init](https://linux.die.net/man/3/curl_easy_init)** (3)

## Referenced By

**[curl_multi_add_handle](https://linux.die.net/man/3/curl_multi_add_handle)** (3), **[curl_multi_fdset](https://linux.die.net/man/3/curl_multi_fdset)** (3), **[curl_multi_info_read](https://linux.die.net/man/3/curl_multi_info_read)** (3), **[curl_multi_perform](https://linux.die.net/man/3/curl_multi_perform)** (3), **[curl_multi_setopt](https://linux.die.net/man/3/curl_multi_setopt)** (3), **[curl_multi_socket](https://linux.die.net/man/3/curl_multi_socket)** (3), **[curl_multi_socket_action](https://linux.die.net/man/3/curl_multi_socket_action)** (3), **[curl_multi_timeout](https://linux.die.net/man/3/curl_multi_timeout)** (3), **[libcurl-multi](https://linux.die.net/man/3/libcurl-multi)** (3)