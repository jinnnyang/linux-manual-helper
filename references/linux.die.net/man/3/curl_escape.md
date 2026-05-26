---
title: "curl_escape(3): URL encodes given string - Linux man page"
source: "https://linux.die.net/man/3/curl_escape"
---

# curl_escape(3) - Linux man page

## Name

curl_escape - URL encodes the given string

## Synopsis

**#include <curl/curl.h>**

**char *curl_escape( char *** *url* **, int** *length* **);**

## Description

Obsolete function. Use ***[curl_easy_escape](https://linux.die.net/man/3/curl_easy_escape)** (3)* instead!

This function will convert the given input string to an URL encoded string and return that as a new allocated string. All input characters that are not a-z, A-Z or 0-9 will be converted to their "URL escaped" version (%NN where NN is a two-digit hexadecimal number).

If the 'length' argument is set to 0, curl_escape() will use strlen() on the input 'url' string to find out the size.

You must curl_free() the returned string when you're done with it.

## Availability

Since 7.15.4, ***[curl_easy_escape](https://linux.die.net/man/3/curl_easy_escape)** (3)* should be used. This function will be removed in a future release.

## Return Value

A pointer to a zero terminated string or NULL if it failed.

## See Also

**[curl_unescape](https://linux.die.net/man/3/curl_unescape)** (3), **[curl_free](https://linux.die.net/man/3/curl_free)** (3), **RFC** 2396