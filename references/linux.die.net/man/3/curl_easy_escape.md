---
title: "curl_easy_escape(3): URL encodes given string - Linux man page"
source: "https://linux.die.net/man/3/curl_easy_escape"
---

# curl_easy_escape(3) - Linux man page

## Name

curl_easy_escape - URL encodes the given string

## Synopsis

**#include <curl/curl.h>**

**char *curl_easy_escape( CURL *** *curl* **, char *** *url* **, int** *length* **);**

## Description

This function converts the given input string to an URL encoded string and returns that as a new allocated string. All input characters that are not a-z, A-Z or 0-9 are converted to their "URL escaped" version (%NN where NN is a two-digit hexadecimal number).

If the **length** argument is set to 0 (zero), ***curl_easy_escape** (3)* uses strlen() on the input **url** to find out the size.

You must ***[curl_free](https://linux.die.net/man/3/curl_free)** (3)* the returned string when you're done with it.

## Availability

Added in 7.15.4 and replaces the old ***[curl_escape](https://linux.die.net/man/3/curl_escape)** (3)* function.

## Return Value

A pointer to a zero terminated string or NULL if it failed.

## See Also

**[curl_easy_unescape](https://linux.die.net/man/3/curl_easy_unescape)** (3), **[curl_free](https://linux.die.net/man/3/curl_free)** (3), **RFC** 2396

## Referenced By

**[curl_unescape](https://linux.die.net/man/3/curl_unescape)** (3)