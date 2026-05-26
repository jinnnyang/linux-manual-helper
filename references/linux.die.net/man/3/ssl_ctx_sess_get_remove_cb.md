---
title: ssl_ctx_sess_get_remove_cb(3) - Linux man pagetemu
source: "https://linux.die.net/man/3/ssl_ctx_sess_get_remove_cb"
---

# ssl_ctx_sess_get_remove_cb(3) - Linux man page

## Name

SSL_CTX_sess_set_new_cb, SSL_CTX_sess_set_remove_cb, SSL_CTX_sess_set_get_cb, SSL_CTX_sess_get_new_cb, SSL_CTX_sess_get_remove_cb, SSL_CTX_sess_get_get_cb - provide callback functions for server side external session caching

## Synopsis

```
#include <openssl/ssl.h>

void SSL_CTX_sess_set_new_cb(SSL_CTX *ctx,
                             int (*new_session_cb)(SSL *, SSL_SESSION *));
void SSL_CTX_sess_set_remove_cb(SSL_CTX *ctx,
          void (*remove_session_cb)(SSL_CTX *ctx, SSL_SESSION *));
void SSL_CTX_sess_set_get_cb(SSL_CTX *ctx,
          SSL_SESSION (*get_session_cb)(SSL *, unsigned char *, int, int *));

int (*SSL_CTX_sess_get_new_cb(SSL_CTX *ctx))(struct ssl_st *ssl, SSL_SESSION *sess);
void (*SSL_CTX_sess_get_remove_cb(SSL_CTX *ctx))(struct ssl_ctx_st *ctx, SSL_SESSION *sess);
SSL_SESSION *(*SSL_CTX_sess_get_get_cb(SSL_CTX *ctx))(struct ssl_st *ssl, unsigned char *data, int len, int *copy);

int (*new_session_cb)(struct ssl_st *ssl, SSL_SESSION *sess);
void (*remove_session_cb)(struct ssl_ctx_st *ctx, SSL_SESSION *sess);
SSL_SESSION *(*get_session_cb)(struct ssl_st *ssl, unsigned char *data,
              int len, int *copy);
```

## Description

'9wuvb$&56533>!=|vqc)!273794&4*'76455ptpf/%72;27?45!=wu}a($160016>7&bgipf+!3=04170:%9aihwc)!7277?606'9wuvb$&03134576*>bgipf+!3=062650%9szqa*'7631??13$?ebkpb$&031031;5*>bgipf+!3=25>14;%9aihwc)!7253:043'9efotm(&2056474=&>`dopb/%!=nehu`/!361>5109&>rwvf+!3=37>00:%95u"]" data-creative-load-listener=""> temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEFxF1Smp87oxiGbKI-MbUq0&pixel=true) ![https://img.kwcdn.com/product/open/35e1f56df51e4f84ae13d795f99fc90b-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/35e1f56df51e4f84ae13d795f99fc90b-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/4c1268c84b23425e959dbdff97d95f85-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/4c1268c84b23425e959dbdff97d95f85-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/79ec15e2-4a41-43d1-9702-e4fd8ad52710.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/79ec15e2-4a41-43d1-9702-e4fd8ad52710.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/6525a4526a1340038b8962f6a657e369-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/6525a4526a1340038b8962f6a657e369-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaQawQ189OmhQhi_deMe7ArERMQfp1WltHyBbOgrKaR3HwZZQTQ4hZDj3F_Oxb5E_Y7fn-qc2VFZzF3FMIoHVL6a9z7FOg)

*SSL_CTX_sess_set_new_cb()* sets the callback function, which is automatically called whenever a new session was negotiated.

*SSL_CTX_sess_set_remove_cb()* sets the callback function, which is automatically called whenever a session is removed by the SSL engine, because it is considered faulty or the session has become obsolete because of exceeding the timeout value.

*SSL_CTX_sess_set_get_cb()* sets the callback function which is called, whenever a SSL/TLS client proposed to resume a session but the session could not be found in the internal session cache (see **[ssl_ctx_set_session_cache_mode](https://linux.die.net/man/3/ssl_ctx_set_session_cache_mode)** (3)). ( SSL/TLS server only.)

*SSL_CTX_sess_get_new_cb()* , *SSL_CTX_sess_get_remove_cb()* , and *SSL_CTX_sess_get_get_cb()* allow to retrieve the function pointers of the provided callback functions. If a callback function has not been set, the NULL pointer is returned.

## Notes

In order to allow external session caching, synchronization with the internal session cache is realized via callback functions. Inside these callback functions, session can be saved to disk or put into a database using the **[d2i_ssl_session](https://linux.die.net/man/3/d2i_ssl_session)** (3) interface.

The *new_session_cb()* is called, whenever a new session has been negotiated and session caching is enabled (see **[ssl_ctx_set_session_cache_mode](https://linux.die.net/man/3/ssl_ctx_set_session_cache_mode)** (3)). The *new_session_cb()* is passed the **ssl** connection and the ssl session **sess** . If the callback returns **0** , the session will be immediately removed again.

The *remove_session_cb()* is called, whenever the SSL engine removes a session from the internal cache. This happens when the session is removed because it is expired or when a connection was not shutdown cleanly. It also happens for all sessions in the internal session cache when **[ssl_ctx_free](https://linux.die.net/man/3/ssl_ctx_free)** (3) is called. The *remove_session_cb()* is passed the **ctx** and the ssl session **sess** . It does not provide any feedback.

The *get_session_cb()* is only called on SSL/TLS servers with the session id proposed by the client. The *get_session_cb()* is always called, also when session caching was disabled. The *get_session_cb()* is passed the **ssl** connection, the session id of length **length** at the memory location **data** . With the parameter **copy** the callback can require the SSL engine to increment the reference count of the SSL_SESSION object, Normally the reference count is not incremented and therefore the session must not be explicitly freed with **[ssl_session_free](https://linux.die.net/man/3/ssl_session_free)** (3).

## See Also

**[ssl](https://linux.die.net/man/3/ssl)** (3), **[d2i_ssl_session](https://linux.die.net/man/3/d2i_ssl_session)** (3), **[ssl_ctx_set_session_cache_mode](https://linux.die.net/man/3/ssl_ctx_set_session_cache_mode)** (3), **[ssl_ctx_flush_sessions](https://linux.die.net/man/3/ssl_ctx_flush_sessions)** (3), **[ssl_session_free](https://linux.die.net/man/3/ssl_session_free)** (3), **[ssl_ctx_free](https://linux.die.net/man/3/ssl_ctx_free)** (3)