---
title: cp_httpclient_destroy(3) - Linux man pagetemu
source: "https://linux.die.net/man/3/cp_httpclient_destroy"
---

# cp_httpclient_destroy(3) - Linux man page

## Name

cp_httpclient_create, cp_httpclient_create_proxy, cp_httpclient_create_ssl, cp_httpclient_create_proxy_ssl, cp_httpclient_destroy, cp_httpclient_reopen - http client wrapper constructor / destructor functions

## Synopsis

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

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEJdpG92WXPd2ZYYX7dNkKUU&pixel=true) ![https://img.kwcdn.com/product/open/35e1f56df51e4f84ae13d795f99fc90b-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/35e1f56df51e4f84ae13d795f99fc90b-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/875a47d7-7ac5-4aad-89d6-c6bc3af112d9.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/875a47d7-7ac5-4aad-89d6-c6bc3af112d9.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/local-image/s118/21a4885b68/46b114e3-814f-4558-ba66-ab1310a55135_1024x1024.png?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/local-image/s118/21a4885b68/46b114e3-814f-4558-ba66-ab1310a55135_1024x1024.png?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/0feffb95a4384c599a1484f753eaf00f-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/0feffb95a4384c599a1484f753eaf00f-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaS-H0zNlzxefo7hsgXb87T9CfAimK7Vm0peidMHjzspdBNSJ8MMzWmdA4iWda9wfMVY67u_v1vX5gOXSoJZlYR69pBqCw)