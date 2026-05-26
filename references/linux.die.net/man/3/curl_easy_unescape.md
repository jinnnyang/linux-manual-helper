---
title: "curl_easy_unescape(3): URL decodes given string - Linux man page"
source: "https://linux.die.net/man/3/curl_easy_unescape"
---

# curl_easy_unescape(3) - Linux man page

## Name

curl_easy_unescape - URL decodes the given string

## Synopsis

**#include <curl/curl.h>**

**char *curl_easy_unescape( CURL *** *curl* **, char *** *url* **, int** *inlength* **, int *** *outlength* **);**

## Description

This function converts the given URL encoded input string to a "plain string" and returns that in an allocated memory area. All input characters that are URL encoded (%XX where XX is a two-digit hexadecimal number) are converted to their binary versions.

If the **length** argument is set to 0 (zero), ***curl_easy_unescape** (3)* will use strlen() on the input *url* string to find out the size.

If **outlength** is non-NULL, the function will write the length of the returned string in the integer it points to. This allows an escaped string containing %00 to still get used properly after unescaping.

You must ***[curl_free](https://linux.die.net/man/3/curl_free)** (3)* the returned string when you're done with it.

## Availability

Added in 7.15.4 and replaces the old ***[curl_unescape](https://linux.die.net/man/3/curl_unescape)** (3)* function.

## Return Value

A pointer to a zero terminated string or NULL if it failed.

## See Also

***[curl_easy_escape](https://linux.die.net/man/3/curl_easy_escape)** (3), **[curl_free](https://linux.die.net/man/3/curl_free)** (3), RFC 2396*