---
title: "curl_unescape(3): URL decodes given string - Linux man page"
source: "https://linux.die.net/man/3/curl_unescape"
---

# curl_unescape(3) - Linux man page

## Name

curl_unescape - URL decodes the given string

## Synopsis

**#include <curl/curl.h>**

**char *curl_unescape( char *** *url* **, int** *length* **);**

## Description

Obsolete function. Use ***[curl_easy_unescape](https://linux.die.net/man/3/curl_easy_unescape)** (3)* instead!

This function will convert the given URL encoded input string to a "plain string" and return that as a new allocated string. All input characters that are URL encoded (%XX where XX is a two-digit hexadecimal number) will be converted to their plain text versions.

If the 'length' argument is set to 0, curl_unescape() will use strlen() on the input 'url' string to find out the size.

You must curl_free() the returned string when you're done with it.

## Availability

Since 7.15.4, ***[curl_easy_unescape](https://linux.die.net/man/3/curl_easy_unescape)** (3)* should be used. This function will be removed in a future release.

## Return Value

A pointer to a zero terminated string or NULL if it failed.

## See Also

***[curl_easy_escape](https://linux.die.net/man/3/curl_easy_escape)** (3), **[curl_easy_unescape](https://linux.die.net/man/3/curl_easy_unescape)** (3), **[curl_free](https://linux.die.net/man/3/curl_free)** (3), RFC 2396*

## Referenced By

**[curl_escape](https://linux.die.net/man/3/curl_escape)** (3)