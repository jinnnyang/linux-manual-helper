---
title: curl_multi_setopt(3) - Linux man pagetemu
source: "https://linux.die.net/man/3/curl_multi_setopt"
---

# curl_multi_setopt(3) - Linux man page

## Name

curl_multi_setopt - set options for a curl multi handle

## Synopsis

#include <curl/curl.h>

CURLMcode curl_multi_setopt(CURLM * multi_handle, CURLMoption option, param);

## Description

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESENGwg4o3XHfhaK3mp85FuJQ&pixel=true) ![https://img.kwcdn.com/product/fancy/90aca99a-2ed6-4ca9-abfa-c9c3f714eb76.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/90aca99a-2ed6-4ca9-abfa-c9c3f714eb76.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/111188459d2e40a2bfd7a4551b595d11-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/111188459d2e40a2bfd7a4551b595d11-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/0dba79443be04f109bd6fb2128ce4a7c-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/0dba79443be04f109bd6fb2128ce4a7c-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/182de8ad-9a84-4667-b31b-326063c902d3.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/182de8ad-9a84-4667-b31b-326063c902d3.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaReFGh3PTL4khUfnP6vUdO2Oy40dn3Grk4hvmoZneh09MVLHlJNhiSpLeHbVjDzJeY762btiznAobo-qeGdn5ZnAJpiDg) curl_multi_setopt() is used to tell a libcurl multi handle how to behave. By using the appropriate options to ***curl_multi_setopt** (3)* , you can change libcurl's behaviour when using that multi handle. All options are set with the *option* followed by the parameter *param* . That parameter can be a **long** , a **function pointer** , an **object pointer** or a **curl_off_t** type, depending on what the specific option expects. Read this manual carefully as bad input values may cause libcurl to behave badly! You can only set one option in each function call.

## Options

CURLMOPT_SOCKETFUNCTION
: Pass a pointer to a function matching the **curl_socket_callback** prototype. The ***[curl_multi_socket_action](https://linux.die.net/man/3/curl_multi_socket_action)** (3)* function informs the application about updates in the socket (file descriptor) status by doing none, one, or multiple calls to the curl_socket_callback given in the **param** argument. They update the status with changes since the previous time a ***[curl_multi_socket](https://linux.die.net/man/3/curl_multi_socket)** (3)* function was called. If the given callback pointer is NULL, no callback will be called. Set the callback's **userp** argument with *CURLMOPT_SOCKETDATA* . See ***[curl_multi_socket](https://linux.die.net/man/3/curl_multi_socket)** (3)* for more callback details.

CURLMOPT_SOCKETDATA
: Pass a pointer to whatever you want passed to the **curl_socket_callback** 's forth argument, the userp pointer. This is not used by libcurl but only passed-thru as-is. Set the callback pointer with *CURLMOPT_SOCKETFUNCTION* .

CURLMOPT_PIPELINING
: Pass a long set to 1 to enable or 0 to disable. Enabling pipelining on a multi handle will make it attempt to perform HTTP Pipelining as far as possible for transfers using this handle. This means that if you add a second request that can use an already existing connection, the second request will be "piped" on the same connection rather than being executed in parallel. (Added in 7.16.0)

CURLMOPT_TIMERFUNCTION
: Pass a pointer to a function matching the **curl_multi_timer_callback** prototype. This function will then be called when the timeout value changes. The timeout value is at what latest time the application should call one of the "performing" functions of the multi interface ( ***[curl_multi_socket_action](https://linux.die.net/man/3/curl_multi_socket_action)** (3)* and ***[curl_multi_perform](https://linux.die.net/man/3/curl_multi_perform)** (3)* ) - to allow libcurl to keep timeouts and retries etc to work. A timeout value of -1 means that there is no timeout at all, and 0 means that the timeout is already reached. Libcurl attempts to limit calling this only when the fixed future timeout time actually changes. See also *CURLMOPT_TIMERDATA* . This callback can be used instead of, or in addition to, ***[curl_multi_timeout](https://linux.die.net/man/3/curl_multi_timeout)** (3)* . (Added in 7.16.0)

CURLMOPT_TIMERDATA
: Pass a pointer to whatever you want passed to the **curl_multi_timer_callback** 's third argument, the userp pointer. This is not used by libcurl but only passed-thru as-is. Set the callback pointer with *CURLMOPT_TIMERFUNCTION* . (Added in 7.16.0)

CURLMOPT_MAXCONNECTS
: 
  Pass a long. The set number will be used as the maximum amount of simultaneously open connections that libcurl may cache. Default is 10, and libcurl will enlarge the size for each added easy handle to make it fit 4 times the number of added easy handles.
  
  By setting this option, you can prevent the cache size from growing beyond the limit set by you.
  
  When the cache is full, curl closes the oldest one in the cache to prevent the number of open connections from increasing.
  
  This option is for the multi handle's use only, when using the easy interface you should instead use the *CURLOPT_MAXCONNECTS* option.
  
  (Added in 7.16.3)

## Returns

The standard CURLMcode for multi interface error codes. Note that it returns a CURLM_UNKNOWN_OPTION if you try setting an option that this version of libcurl doesn't know of.

## Availability

This function was added in libcurl 7.15.4.

## See Also

***[curl_multi_cleanup](https://linux.die.net/man/3/curl_multi_cleanup)** (3)* , ***[curl_multi_init](https://linux.die.net/man/3/curl_multi_init)** (3)* , ***[curl_multi_socket](https://linux.die.net/man/3/curl_multi_socket)** (3)* , ***[curl_multi_info_read](https://linux.die.net/man/3/curl_multi_info_read)** (3)*

## Referenced By

**[curl_easy_setopt](https://linux.die.net/man/3/curl_easy_setopt)** (3), **[curl_multi_assign](https://linux.die.net/man/3/curl_multi_assign)** (3)