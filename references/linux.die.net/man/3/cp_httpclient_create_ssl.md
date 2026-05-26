---
title: cp_httpclient_create_ssl(3) - Linux man pagetemutemu
source: "https://linux.die.net/man/3/cp_httpclient_create_ssl"
---

# cp_httpclient_create_ssl(3) - Linux man page

## Name

cp_httpclient_create, cp_httpclient_create_proxy, cp_httpclient_create_ssl, cp_httpclient_create_proxy_ssl, cp_httpclient_destroy, cp_httpclient_reopen - http client wrapper constructor / destructor functions

## Synopsis

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEE_YGFEd8dpgucpQIWcRTUo&pixel=true) ![https://img.kwcdn.com/product/open/35e1f56df51e4f84ae13d795f99fc90b-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/35e1f56df51e4f84ae13d795f99fc90b-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/4c1268c84b23425e959dbdff97d95f85-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/4c1268c84b23425e959dbdff97d95f85-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/3fb93b6d-4bfe-4314-b9ae-1fe545f69151.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/3fb93b6d-4bfe-4314-b9ae-1fe545f69151.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/6525a4526a1340038b8962f6a657e369-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/6525a4526a1340038b8962f6a657e369-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaTkhBMVywV5uA6G-ipXswCZsDLPsrxqdiIpCz4pZvpOo_pHpA584Mc-2vpdnO7wel5xEZmGSCBYGKj0aaVtQlS7F0BK0g)

#include <cprops/httpclient.h>

**cp_httpclient *cp_httpclient_create(char *** *host* **, int** *port* **);  
cp_httpclient ***

: **cp_httpclient_create_proxy(char *** *host* **, int** *port* **,**

**char *** *proxy_host* **, int** *proxy_port* **);**

: **cp_httpclient *cp_httpclient_create_ssl(char *** *host* **, int** *port* **,**

**char *** *CA_file* **, char *** *CA_path* **, int** *verification_mode* **);  
cp_httpclient ***

: **cp_httpclient_create_proxy_ssl(char *** *host* **, int** *port* **,**

**char *** *proxy_host* **, int** *proxy_port* **),**

**char *** *CA_file* **, char *** *CA_path* **, int** *verification_mode* **);  
void cp_httpclient_destroy(cp_httpclient *** *client* **);**

**int cp_httpclient_reopen(cp_httpclient *** *client* **, char *** *host* **, int** *port* **);**

## Description

cp_httpclient represents a tcp connection to a specific host on a specific port and other information required to relay HTTP requests and retrieve server responses.

**cp_httpclient_create** creates a client wrapper for the requested host and port. Creation will fail if the requested host can not be found. **  
cp_httpclient_create_proxy** creates a client wrapper for the requested host and port, but connects instead to the requested *proxy_host* and therefore creation will fail if the *proxy_host* cannot be found, and may succeed even if the requested *host* does not exist.

**cp_httpclient_create_ssl** creates a client using the certificates given in the *CA_file* or under the *CA_path* parameter. A value of SSL_VERIFY_PEER or SSL_VERIFY_NONE must be provided for the *verification_mode* parameter. **  
cp_httpclient_create_proxy_ssl** will create an ssl connection to the proxy.

**cp_httpclient_create_ssl** and **cp_httpclient_create_proxy_ssl** are available if libcprops was configured to use ssl (default).

**cp_httpclient_destroy** closes the underlying connection if it is open and deallocates the client object.

**cp_httpclient_reopen** reassigns a client object for a different host:port pair.

## Return Value

**cp_httpclient_create** , **cp_httpclient_create_proxy** , **cp_httpclient_create_ssl** and **cp_httpclient_create_proxy_ssl** return a newly created client object or NULL on memory allocation failure or if the requested host or proxy host could not be found.

**cp_httpclient_reopen** returns zero on success or -1 on memory allocation failures or if the new host could not be found.

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEE_YGFEd8dpgucpQIWcRTUo&pixel=true) ![https://img.kwcdn.com/product/open/2024-09-03/1725348962877-3088dcfb607b475d8545c52166d6e058-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/2024-09-03/1725348962877-3088dcfb607b475d8545c52166d6e058-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/637900a2/344274e5-4d39-49f6-b504-eaa2ecb6522d/d7d70d31da89d31caf9e99a2c81bd7ed.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/637900a2/344274e5-4d39-49f6-b504-eaa2ecb6522d/d7d70d31da89d31caf9e99a2c81bd7ed.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/f4d2a316b38b4f509944f859cf160ce7-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/f4d2a316b38b4f509944f859cf160ce7-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/Fancyalgo/VirtualModelMatting/fb913d9b26fa571c527fce416c2e72fc.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/Fancyalgo/VirtualModelMatting/fb913d9b26fa571c527fce416c2e72fc.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaSFReZEjwFdoEgxVvzYoEKEelbYrw4TEGhSv6wMpOg8BNq0GpDOjMkDDqom1uTlwJ2SXibdMgg5-a6mVkYR9L4HqBe6MQ)