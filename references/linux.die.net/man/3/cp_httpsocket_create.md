---
title: "cp_httpsocket_create(3): http server socket api - Linux man pagetemu"
source: "https://linux.die.net/man/3/cp_httpsocket_create"
---

# cp_httpsocket_create(3) - Linux man page

## Name

cp_httpsocket - http server socket api

## Synopsis

#include <cprops/http.h>

**int cp_http_init();  
int cp_http_stop_all();  
void cp_http_shutdown();**

**cp_httpsocket *cp_httpsocket_create(int** *port* **,**

**cp_http_service_callback** *service* **);**

**cp_httpsocket ***

: **cp_httpsocket_create_ssl(int** *port* **,**

**cp_http_service_callback** *service* **char *** *certificate_file* **, char *** *key_file* **, int** *verification_mode* **);**

**void cp_httpsocket_delete(cp_httpsocket *** *sock* **);**

**int cp_httpsocket_listen(cp_httpsocket *** *sock* **);**

**int cp_httpsocket_register_service(cp_httpsocket *** *server* **,**

**cp_http_service *** *service* **);**

**void *cp_httpsocket_unregister_service(cp_httpsocket *** *server* **,**

**cp_http_service *** *service* **);**

**SOCKET SETTINGS**

**void cp_httpsocket_set_keepalive(cp_httpsocket *** *socket* **, int** *sec* **);  
void cp_httpsocket_set_server_name(cp_httpsocket *** *socket* **, char *** *name* **);  
void cp_httpsocket_set_backlog(cp_socket *** *sock* **, int** *backlog* **);  
void cp_httpsocket_set_delay(cp_socket *** *sock* **, struct timeval** *delay* **);  
void cp_httpsocket_set_delay_sec(cp_socket *** *sock* **, long** *sec* **);  
void cp_httpsocket_set_delay_usec(cp_socket *** *sock* **, long** *usec* **);  
void cp_httpsocket_set_poolsize_min(cp_socket *** *sock* **, int** *min* **);  
void cp_httpsocket_set_poolsize_max(cp_socket *** *sock* **, int** *max* **);**

## Description

libcprops implements http server socket functionality with the cp_httpsock struct. Before using the framework call **cp_http_init** to initialize request parsing facilities. This should be matched by a call to **cp_http_shutdown** when done. These calls override cp_socket_init and cp_socket_shutdown. **cp_httpsocket_stop_all** could be called from a shutdown hook to close all open sockets and cause cp_httpsocket_listen to return.

To listen on a port, first instantiate a server socket by calling **cp_httpsocket_create** . The cp_httpsocket struct is a wrapper for a cp_socket backed by a thread pool to serve simultaneous requests. The *service* parameter defines the default **[cp_http_service](https://linux.die.net/man/3/cp_http_service)** (3). The action to be taken in response to a request for a given uri prefix is defined by means of a service. If no default service is set, the framework returns an error 501 (NOT IMPLEMENTED) page for unhandled uris. Otherwise services may be registered per uri with **cp_httpsocket_register_service** . Services may be removed by calling **cp_httpsocket_unregister_service** .

Call **cp_httpsocket_listen** to activate the socket. Services may still be registered after this call.

If libcprops was configured with --enable-ssl (default), SSL features are available on sockets created with **cp_httpsocket_create_ssl** , which requires the path to a *certificate_file* and a *key_file* as well. The *verification_method* may be one of **SSL_VERIFY_NONE** or **SSL_VERIFY_PEER** , optionally modified with **SSL_VERIFY_FAIL_IF_NO_PEER_CERT** and / or **SSL_VERIFY_CLIENT_ONCE** - see **[ssl_ctx_set_verify](https://linux.die.net/man/3/ssl_ctx_set_verify)** (3).

## See Also

**[cp_http_service](https://linux.die.net/man/3/cp_http_service)** (3), **[cp_http_request](https://linux.die.net/man/3/cp_http_request)** (3), **[cp_http_response](https://linux.die.net/man/3/cp_http_response)** (3), **[ssl_ctx_set_verify](https://linux.die.net/man/3/ssl_ctx_set_verify)** (3)

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEAV3RJtkjwnHP7Z9nI8BgRU&pixel=true) ![https://img.kwcdn.com/product/fancy/875a47d7-7ac5-4aad-89d6-c6bc3af112d9.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/875a47d7-7ac5-4aad-89d6-c6bc3af112d9.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/74f9a13e/ad5fcac9-28da-4673-8e52-8cb9ac499de9/3a9e167a67a3bd61ddeec03ff4fdf63a.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/74f9a13e/ad5fcac9-28da-4673-8e52-8cb9ac499de9/3a9e167a67a3bd61ddeec03ff4fdf63a.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/f4d2a316b38b4f509944f859cf160ce7-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/f4d2a316b38b4f509944f859cf160ce7-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/a1116910a2d94d9a84f5398b77e28496-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/a1116910a2d94d9a84f5398b77e28496-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaTCGbhg6cQ2KhddeXBJ5PcqOx5BLc6fuiQJsz5Vy6kjBGPwu_COSEUwPI8YqH4ly7RzYFjDAjYKUZ6834vBdzB4uDU1xA)