---
title: cp_httpclient_create_proxy_ssl(3) - Linux man pagetemu
source: "https://linux.die.net/man/3/cp_httpclient_create_proxy_ssl"
---

# cp_httpclient_create_proxy_ssl(3) - Linux man page

## Name

cp_httpclient_create, cp_httpclient_create_proxy, cp_httpclient_create_ssl, cp_httpclient_create_proxy_ssl, cp_httpclient_destroy, cp_httpclient_reopen - http client wrapper constructor / destructor functions

## Synopsis

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEE_YGFEd8dpgucpQIWcRTUo&pixel=true) ![https://img.kwcdn.com/product/fancy/90aca99a-2ed6-4ca9-abfa-c9c3f714eb76.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/90aca99a-2ed6-4ca9-abfa-c9c3f714eb76.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/111188459d2e40a2bfd7a4551b595d11-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/111188459d2e40a2bfd7a4551b595d11-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/0dba79443be04f109bd6fb2128ce4a7c-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/0dba79443be04f109bd6fb2128ce4a7c-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/182de8ad-9a84-4667-b31b-326063c902d3.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/182de8ad-9a84-4667-b31b-326063c902d3.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaQlTdnpQ95Qlz0F2O5rWRPJ3ojeIN1BlukzJnMQx3bODEwij28P9GRS5AklDS14XaA19CofdMKTMeYSUFE5Ssv4i9un_A)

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