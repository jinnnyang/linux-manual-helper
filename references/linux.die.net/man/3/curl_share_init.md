---
title: "curl_share_init(3): Create shared object - Linux man page"
source: "https://linux.die.net/man/3/curl_share_init"
---

# curl_share_init(3) - Linux man page

## Name

curl_share_init - Create a shared object

## Synopsis

**#include <curl/curl.h>**

**CURLSH *curl_share_init( );**

## Description

This function returns a CURLSH handle to be used as input to all the other share-functions, sometimes referred to as a share handle in some places in the documentation. This init call MUST have a corresponding call to *curl_share_cleanup* when all operations using the share are complete.

This *share handle* is what you pass to curl using the *CURLOPT_SHARE* option with ***[curl_easy_setopt](https://linux.die.net/man/3/curl_easy_setopt)** (3)* , to make that specific curl handle use the data in this share.

## Return Value

If this function returns NULL, something went wrong (out of memory, etc.) and therefore the share object was not created.

## See Also

**[curl_share_cleanup](https://linux.die.net/man/3/curl_share_cleanup)** (3), **[curl_share_setopt](https://linux.die.net/man/3/curl_share_setopt)** (3)

## Referenced By

**[libcurl-share](https://linux.die.net/man/3/libcurl-share)** (3)