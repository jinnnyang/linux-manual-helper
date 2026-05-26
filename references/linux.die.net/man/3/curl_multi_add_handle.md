---
title: curl_multi_add_handle(3) - Linux man page
source: "https://linux.die.net/man/3/curl_multi_add_handle"
---

# curl_multi_add_handle(3) - Linux man page

## Name

curl_multi_add_handle - add an easy handle to a multi session

## Synopsis

#include <curl/curl.h>

CURLMcode curl_multi_add_handle(CURLM *multi_handle, CURL *easy_handle);

## Description

Adds a standard easy handle to the multi stack. This function call will make this *multi_handle* control the specified *easy_handle* . Furthermore, libcurl now initiates the connection associated with the specified *easy_handle* .

When an easy handle has been added to a multi stack, you can not and you must not use ***[curl_easy_perform](https://linux.die.net/man/3/curl_easy_perform)** (3)* on that handle!

If the easy handle is not set to use a shared (CURLOPT_SHARE) or global DNS cache (CURLOPT_DNS_USE_GLOBAL_CACHE), it will be made to use the DNS cache that is shared between all easy handles within the multi handle when ***curl_multi_add_handle** (3)* is called.

The easy handle will remain added until you remove it again with ***[curl_multi_remove_handle](https://linux.die.net/man/3/curl_multi_remove_handle)** (3)* . You should remove the easy handle from the multi stack before you terminate first the easy handle and then the multi handle:

1 - ***[curl_multi_remove_handle](https://linux.die.net/man/3/curl_multi_remove_handle)** (3)*

2 - ***[curl_easy_cleanup](https://linux.die.net/man/3/curl_easy_cleanup)** (3)*

3 - ***[curl_multi_cleanup](https://linux.die.net/man/3/curl_multi_cleanup)** (3)*

## Return Value

CURLMcode type, general libcurl multi interface error code.

## See Also

**[curl_multi_cleanup](https://linux.die.net/man/3/curl_multi_cleanup)** (3), **[curl_multi_init](https://linux.die.net/man/3/curl_multi_init)** (3)

## Referenced By

**[libcurl-multi](https://linux.die.net/man/3/libcurl-multi)** (3), **[libcurl-tutorial](https://linux.die.net/man/3/libcurl-tutorial)** (3)