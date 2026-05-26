---
title: curl_easy_reset(3) - Linux man page
source: "https://linux.die.net/man/3/curl_easy_reset"
---

# curl_easy_reset(3) - Linux man page

## Name

curl_easy_reset - reset all options of a libcurl session handle

## Synopsis

**#include <curl/curl.h>**

**void curl_easy_reset(CURL *** *handle* **);**

## Description

Re-initializes all options previously set on a specified CURL handle to the default values. This puts back the handle to the same state as it was in when it was just created with ***[curl_easy_init](https://linux.die.net/man/3/curl_easy_init)** (3)* .

It does not change the following information kept in the handle: live connections, the Session ID cache, the DNS cache, the cookies and shares.

## Availability

This function was added in libcurl 7.12.1

## Return Value

Nothing

## See Also

***[curl_easy_init](https://linux.die.net/man/3/curl_easy_init)** (3)* , ***[curl_easy_cleanup](https://linux.die.net/man/3/curl_easy_cleanup)** (3)* , ***[curl_easy_setopt](https://linux.die.net/man/3/curl_easy_setopt)** (3)*

## Referenced By

**[curl_easy_pause](https://linux.die.net/man/3/curl_easy_pause)** (3)