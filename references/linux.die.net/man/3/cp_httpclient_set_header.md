---
title: cp_httpclient_set_header(3) - Linux man pagetemutemu
source: "https://linux.die.net/man/3/cp_httpclient_set_header"
---

# cp_httpclient_set_header(3) - Linux man page

## Name

cp_httpclient_set_header, cp_httpclient_set_auto_drop_headers, cp_httpclient_drop_headers, cp_httpclient_set_parameter, cp_httpclient_set_auto_drop_parameters, cp_httpclient_drop_parameters, cp_httpclient_set_http_version, cp_httpclient_set_request_type, cp_httpclient_set_user_agent, cp_httpclient_set_timeout, cp_httpclient_set_retry, cp_httpclient_allow_redirects, cp_httpclient_set_max_redirects, cp_httpclient_set_cookie_jar - control http client behavior

## Synopsis

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEFjd0X4Scql2XBzIY5AFHx4&pixel=true) ![https://img.kwcdn.com/product/open/0dba79443be04f109bd6fb2128ce4a7c-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/0dba79443be04f109bd6fb2128ce4a7c-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/111188459d2e40a2bfd7a4551b595d11-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/111188459d2e40a2bfd7a4551b595d11-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/182de8ad-9a84-4667-b31b-326063c902d3.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/182de8ad-9a84-4667-b31b-326063c902d3.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/3fb93b6d-4bfe-4314-b9ae-1fe545f69151.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/3fb93b6d-4bfe-4314-b9ae-1fe545f69151.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaSNvi3VvlxDZwcMWqec46lzd2FT0BbuQQhDoiCEuSyn_JdgDiD4QM4cnjqyOz74W2qdb_y5TbcUpmK09ljWk53FLUOPhQ)

#include <cprops/httpclient.h>

**void cp_httpclient_set_header(cp_httpclient *** *client* **,**

**char *** *header* **, char *** *value* **);**

**void cp_httpclient_set_auto_drop_headers(cp_httpclient *** *client* **,**

**short** *mode* **);**

**void cp_httpclient_drop_headers(cp_httpclient *** *client* **);  
void *cp_httpclient_set_parameter(cp_httpclient *** *client* **,**

**char *** *name* **, char *** *value* **);**

**void cp_httpclient_set_auto_drop_parameters(cp_httpclient *** *client* **,**

**short** *mode* **);**

**void cp_httpclient_drop_parameters(cp_httpclient *** *client* **);  
void cp_httpclient_set_http_version(cp_httpclient *** *client* **,**

**cp_http_version** *version* **);**

**void cp_httpclient_set_request_type(cp_httpclient *** *client* **,**

**cp_http_request_type** *type* **);**

**void cp_httpclient_set_user_agent(cp_httpclient *** *client* **, char *** *agent* **);  
void cp_httpclient_set_timeout(cp_httpclient *** *client* **,**

**int** *sec* **, int** *usec* **);**

**void cp_httpclient_set_retry(cp_httpclient *** *client* **, int** *retry_count* **);  
void cp_httpclient_allow_redirects(cp_httpclient *** *client* **, int** *mode* **);  
void cp_httpclient_set_max_redirects(cp_httpclient *** *client* **, int** *max* **);  
void cp_httpclient_set_cookie_jar(cp_httpclient *** *client* **, cp_trie *** *jar* **);**

## Description

**cp_httpclient_set_header** sets the header *name* to the value *value* . All subsequent requests on this client will have the header set unless *auto_drop_headers* is set, **cp_httpclient_drop_headers** is called or **cp_httpclient_set_header** is called again with a NULL *value* . The **auto_drop_headers** mode may be set by calling **cp_httpclient_set_auto_drop_headers** with a non-zero value to enable auto-dropping or zero to disable. By default headers are kept between requests.

**cp_httpclient_set_parameter** sets a GET or POST parameter with the name *name* to the value *value* . Subsequent calls to set the parameter *name* to a different *value* override any existing value. As a special case, a value of NULL removes the parameter altogether.  
By default parameters are not kept between requests. To enable this call **cp_httpclient_set_auto_drop_parameters** with a zero *mode* value. If auto_drop_parameters is disabled, **cp_httpclient_drop_parameters** may be called to clear the exiting parameter set.

**cp_httpclient_set_http_version** sets the HTTP version to be used for requests. Applicable *version* values are HTTP_1_1 (default) and HTTP_1_0.

**cp_httpclient_set_request_type** sets the request type. The default is GET.

**cp_httpclient_set_user_agent** sets the value of the User-Agent header. The default is libcprops-(version) where (version) is the cprops version number.

**cp_httpclient_set_timeout** allows setting the timeout for the underlying tcp connection in seconds and microseconds.

**cp_httpclient_set_retry** sets the number of connection retries to attempt on connection errors. The default is 3.

**cp_httpclient_set_max_redirects** sets the maximal number of server redirect directives (HTTP 302, 301 etc) to follow during the processing of a single request. The default value is 10.  
Call **cp_httpclient_allow_redirects** with a zero or non-zero *mode* value to disable or enable redirects respectively. Redirects are enabled by default. If disabled and presented with a HTTP 302 response the **cp_http_result** (3) for the request will contain the redirect page issued by the server.

**cp_httpclient_set_cookie_jar** allows setting a client to use a user defined cookie jar. By default all clients share one cookie jar. The cookie jar is a cp_trie (3) object.

## See Also

**[cp_trie](https://linux.die.net/man/3/cp_trie)** (3)

## Referenced By

**[cp_httpclient](https://linux.die.net/man/3/cp_httpclient)** (3) '9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEFjd0X4Scql2XBzIY5AFHx4&pixel=true) ![https://img.kwcdn.com/product/74f9a13e/ad5fcac9-28da-4673-8e52-8cb9ac499de9/3a9e167a67a3bd61ddeec03ff4fdf63a.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/74f9a13e/ad5fcac9-28da-4673-8e52-8cb9ac499de9/3a9e167a67a3bd61ddeec03ff4fdf63a.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/637900a2/344274e5-4d39-49f6-b504-eaa2ecb6522d/d7d70d31da89d31caf9e99a2c81bd7ed.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/637900a2/344274e5-4d39-49f6-b504-eaa2ecb6522d/d7d70d31da89d31caf9e99a2c81bd7ed.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/efcf5c35-4b37-4c96-82a6-8ee27b493a8e.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/efcf5c35-4b37-4c96-82a6-8ee27b493a8e.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/182de8ad-9a84-4667-b31b-326063c902d3.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/182de8ad-9a84-4667-b31b-326063c902d3.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaSJOQtmw0iQyzxJbTkCZLolqJ0woGCDnjKmhMOlxCGo1K9KWgGtOJcePRzmP-WaHPQSz2H1I6oYg7rDLF3h9b-eNjROMw)