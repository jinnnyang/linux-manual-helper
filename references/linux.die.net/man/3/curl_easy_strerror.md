---
title: curl_easy_strerror(3) - Linux man page
source: "https://linux.die.net/man/3/curl_easy_strerror"
---

# curl_easy_strerror(3) - Linux man page

## Name

curl_easy_strerror - return string describing error code

## Synopsis

```
#include <curl/curl.h>
const char *curl_easy_strerror(CURLcode   errornum  );
```

## Description

The curl_easy_strerror() function returns a string describing the CURLcode error code passed in the argument *errornum* .

## Availability

This function was added in libcurl 7.12.0

## Return Value

A pointer to a zero terminated string.

## See Also

**[libcurl-errors](https://linux.die.net/man/3/libcurl-errors)** (3), **[curl_multi_strerror](https://linux.die.net/man/3/curl_multi_strerror)** (3), **[curl_share_strerror](https://linux.die.net/man/3/curl_share_strerror)** (3)