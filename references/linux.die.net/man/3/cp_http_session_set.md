---
title: "cp_http_session_set(3): http session object - Linux man pagetemutemu"
source: "https://linux.die.net/man/3/cp_http_session_set"
---

# cp_http_session_set(3) - Linux man page

## Name

cp_http_session - http session object

## Synopsis

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESECOsF9ijZN5Ft3B9U1-hE-c&pixel=true) ![https://img.kwcdn.com/product/637900a2/344274e5-4d39-49f6-b504-eaa2ecb6522d/d7d70d31da89d31caf9e99a2c81bd7ed.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/637900a2/344274e5-4d39-49f6-b504-eaa2ecb6522d/d7d70d31da89d31caf9e99a2c81bd7ed.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/79ec15e2-4a41-43d1-9702-e4fd8ad52710.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/79ec15e2-4a41-43d1-9702-e4fd8ad52710.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/4c1268c84b23425e959dbdff97d95f85-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/4c1268c84b23425e959dbdff97d95f85-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/algo_check/auto/99def3b6457b842f3e98773b733849cb_1748555345323.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/algo_check/auto/99def3b6457b842f3e98773b733849cb_1748555345323.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)

#include <cprops/http.h>

**void *cp_http_session_get(cp_http_session *** *session* **, char *** *key* **);  
void *cp_http_session_set(cp_http_session *** *session* **,**

**char *** *key* **, void *** *value* **);**

**void *cp_http_session_set_dtr(cp_http_session *** *session* **,**

**char *** *key* **, void *** *value* **, cp_destructor_fn** *dtr* **);  
void cp_http_session_set_validity(cp_http_session *** *session* **,**

**long** sec **);**

**short cp_http_session_is_fresh(cp_http_session *** *session* **);**

## Description

If configured with support for http sessions, http services may create a session by calling **cp_http_request_get_session** (3). Sessions are implemented with browser cookies if supported by the client or with url rewriting otherwise. When a new session is created the *fresh* flag on it is set so that **cp_http_session_is_fresh** returns non-zero. In normal operation, when the service function returns cp_http_response object is written to the client. However when a service function creates a new session, the response is set pending and the client receives a redirect to a fixed uri to allow the framework to determine whether it supports cookies. The pending response is written to the client in response to the redirect request. On subsequent calls to the service function cp_http_session_is_fresh returns 0.

**cp_http_session_set** sets the value *value* under the key *key* . **cp_http_session_set_dtr** allows setting a destructor function to be called on the stored value to perform cleanup. No cleanup is done on items stored with cp_http_session_set or with cp_http_session_set_dtr if the specified destructor is null. **  
cp_http_session_get** retrieves the value stored under key *key* .

**cp_http_session_set_validity** sets the session validity to *sec* seconds. Default validity is 24 hours.

## See Also

**[cp_http_request_get_session](https://linux.die.net/man/3/cp_http_request_get_session)** (3), **[cp_http_service](https://linux.die.net/man/3/cp_http_service)** (3), **[cp_httpsocket](https://linux.die.net/man/3/cp_httpsocket)** (3)

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESECOsF9ijZN5Ft3B9U1-hE-c&pixel=true) ![https://img.kwcdn.com/product/637900a2/344274e5-4d39-49f6-b504-eaa2ecb6522d/d7d70d31da89d31caf9e99a2c81bd7ed.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/637900a2/344274e5-4d39-49f6-b504-eaa2ecb6522d/d7d70d31da89d31caf9e99a2c81bd7ed.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/875a47d7-7ac5-4aad-89d6-c6bc3af112d9.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/875a47d7-7ac5-4aad-89d6-c6bc3af112d9.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/local-image/s118/21a4885b68/46b114e3-814f-4558-ba66-ab1310a55135_1024x1024.png?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/local-image/s118/21a4885b68/46b114e3-814f-4558-ba66-ab1310a55135_1024x1024.png?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/469a315ffbe74599974f3c4bef31e538-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/469a315ffbe74599974f3c4bef31e538-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaRbWOtIuqO7QWLDsYHiNHwilP7di2S9yqwq3Z9itHTKR04mw6XGqzuVfgnAxJyFnHY6eGWX4KNv3bzHHvuMdGhUu473ew)