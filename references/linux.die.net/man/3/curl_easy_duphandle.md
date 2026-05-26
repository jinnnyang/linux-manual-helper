---
title: curl_easy_duphandle(3) - Linux man pagetemu
source: "https://linux.die.net/man/3/curl_easy_duphandle"
---

# curl_easy_duphandle(3) - Linux man page

## Name

curl_easy_duphandle - Clone a libcurl session handle

## Synopsis

**#include <curl/curl.h>**

**CURL *curl_easy_duphandle(CURL *** *handle* **);**

## Description

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESECSkq_SUal9Rbij7rPHEiy4&pixel=true) ![https://img.kwcdn.com/product/open/0dba79443be04f109bd6fb2128ce4a7c-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/0dba79443be04f109bd6fb2128ce4a7c-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/111188459d2e40a2bfd7a4551b595d11-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/111188459d2e40a2bfd7a4551b595d11-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/182de8ad-9a84-4667-b31b-326063c902d3.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/182de8ad-9a84-4667-b31b-326063c902d3.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/79ec15e2-4a41-43d1-9702-e4fd8ad52710.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/79ec15e2-4a41-43d1-9702-e4fd8ad52710.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaRHJYhq2sSLS57NijSrABtbi745cJ-s9AC9LyTb-B8g398_Bchmj0uBDlKnWRT-V1xG5MqtC6Uuyx-9ZDJdPFPSq1JrJQ) This function will return a new curl handle, a duplicate, using all the options previously set in the input curl *handle* . Both handles can subsequently be used independently and they must both be freed with ***[curl_easy_cleanup](https://linux.die.net/man/3/curl_easy_cleanup)** (3)* .

All strings that the input handle has been told to point to (as opposed to copy) with previous calls to ***[curl_easy_setopt](https://linux.die.net/man/3/curl_easy_setopt)** (3)* using char * inputs, will be pointed to by the new handle as well. You must therefore make sure to keep the data around until both handles have been cleaned up.

The new handle will **not** inherit any state information, no connections, no SSL sessions and no cookies.

**Note** that even in multi-threaded programs, this function must be called in a synchronous way, the input handle may not be in use when cloned.

## Return Value

If this function returns NULL, something went wrong and no valid handle was returned.

## See Also

***[curl_easy_init](https://linux.die.net/man/3/curl_easy_init)** (3)* , ***[curl_easy_cleanup](https://linux.die.net/man/3/curl_easy_cleanup)** (3)* , ***[curl_global_init](https://linux.die.net/man/3/curl_global_init)** (3)*