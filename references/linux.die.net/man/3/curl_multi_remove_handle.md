---
title: curl_multi_remove_handle(3) - Linux man page
source: "https://linux.die.net/man/3/curl_multi_remove_handle"
---

# curl_multi_remove_handle(3) - Linux man page

## Name

curl_multi_remove_handle - remove an easy handle from a multi session

## Synopsis

#include <curl/curl.h>

CURLMcode curl_multi_remove_handle(CURLM *multi_handle, CURL *easy_handle);

## Description

Removes a given easy_handle from the multi_handle. This will make the specified easy handle be removed from this multi handle's control.

When the easy handle has been removed from a multi stack, it is again perfectly legal to invoke *curl_easy_perform()* on this easy handle.

Removing an easy handle while being used, will effectively halt the transfer in progress involving that easy handle. All other easy handles and transfers will remain unaffected.

## Return Value

CURLMcode type, general libcurl multi interface error code.

## See Also

**[curl_multi_cleanup](https://linux.die.net/man/3/curl_multi_cleanup)** (3), **[curl_multi_init](https://linux.die.net/man/3/curl_multi_init)** (3)

## Referenced By

**[curl_multi_add_handle](https://linux.die.net/man/3/curl_multi_add_handle)** (3), **[curl_multi_info_read](https://linux.die.net/man/3/curl_multi_info_read)** (3), **[libcurl-multi](https://linux.die.net/man/3/libcurl-multi)** (3), **[libcurl-tutorial](https://linux.die.net/man/3/libcurl-tutorial)** (3)