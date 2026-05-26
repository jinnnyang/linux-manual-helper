---
title: "curl_easy_cleanup(3): End libcurl easy session - Linux man pagetemu"
source: "https://linux.die.net/man/3/curl_easy_cleanup"
---

# curl_easy_cleanup(3) - Linux man page

## Name

curl_easy_cleanup - End a libcurl easy session

## Synopsis

**#include <curl/curl.h>**

**void curl_easy_cleanup(CURL *** *handle* **);**

## Description

This function must be the last function to call for an easy session. It is the opposite of the ***[curl_easy_init](https://linux.die.net/man/3/curl_easy_init)** (3)* function and must be called with the same *handle* as input that the curl_easy_init call returned.

This will effectively close all connections this handle has used and possibly has kept open until now. Don't call this function if you intend to transfer more files.

Any uses of the **handle** after this function has been called are illegal. This kills the handle and all memory associated with it!

With libcurl versions prior to 7.17.: when you've called this, you can safely remove all the strings you've previously told libcurl to use, as it won't use them anymore now.

## Return Value

None

## See Also

***[curl_easy_init](https://linux.die.net/man/3/curl_easy_init)** (3)* ,

## Referenced By

**[curl_easy_duphandle](https://linux.die.net/man/3/curl_easy_duphandle)** (3), **[curl_easy_pause](https://linux.die.net/man/3/curl_easy_pause)** (3), **[curl_easy_reset](https://linux.die.net/man/3/curl_easy_reset)** (3), **[curl_easy_setopt](https://linux.die.net/man/3/curl_easy_setopt)** (3), **[curl_formadd](https://linux.die.net/man/3/curl_formadd)** (3), **[curl_multi_add_handle](https://linux.die.net/man/3/curl_multi_add_handle)** (3), **[curl_multi_cleanup](https://linux.die.net/man/3/curl_multi_cleanup)** (3), **[curl_multi_info_read](https://linux.die.net/man/3/curl_multi_info_read)** (3), **[libcurl](https://linux.die.net/man/3/libcurl)** (3), **[libcurl-easy](https://linux.die.net/man/3/libcurl-easy)** (3), **[libcurl-multi](https://linux.die.net/man/3/libcurl-multi)** (3), **[libcurl-tutorial](https://linux.die.net/man/3/libcurl-tutorial)** (3) '9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESECSkq_SUal9Rbij7rPHEiy4&pixel=true) ![https://img.kwcdn.com/product/fancy/90aca99a-2ed6-4ca9-abfa-c9c3f714eb76.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/90aca99a-2ed6-4ca9-abfa-c9c3f714eb76.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/637900a2/344274e5-4d39-49f6-b504-eaa2ecb6522d/d7d70d31da89d31caf9e99a2c81bd7ed.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/637900a2/344274e5-4d39-49f6-b504-eaa2ecb6522d/d7d70d31da89d31caf9e99a2c81bd7ed.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/2024-09-03/1725348962877-3088dcfb607b475d8545c52166d6e058-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/2024-09-03/1725348962877-3088dcfb607b475d8545c52166d6e058-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/c160090cb29c4497860f7509f76bee4f-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/c160090cb29c4497860f7509f76bee4f-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaROSJAzNHX_I7_rJ5zIosHoWb3Gd3Ws5HKqpsFPLpCTbTiC9RLt_vHZzJ54r4Hrvf8pJYliw2SWkZyyIxMPFbKs0mQICA)