---
title: ssl_set_cipher_list(3) - Linux man pagetemu
source: "https://linux.die.net/man/3/ssl_set_cipher_list"
---

# ssl_set_cipher_list(3) - Linux man page

## Name

SSL_CTX_set_cipher_list, SSL_set_cipher_list - choose list of available SSL_CIPHERs

## Synopsis

```
#include <openssl/ssl.h>

int SSL_CTX_set_cipher_list(SSL_CTX *ctx, const char *str);
int SSL_set_cipher_list(SSL *ssl, const char *str);
```

## Description

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEIr8_qhjDXVBJ4n6EudZefc&pixel=true) ![https://img.kwcdn.com/product/open/c160090cb29c4497860f7509f76bee4f-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/c160090cb29c4497860f7509f76bee4f-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/067979f5-acb1-4f75-af8a-48715d574e01.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/067979f5-acb1-4f75-af8a-48715d574e01.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/3479c51c64e9415692967e14534f0f12-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/3479c51c64e9415692967e14534f0f12-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/efcf5c35-4b37-4c96-82a6-8ee27b493a8e.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/efcf5c35-4b37-4c96-82a6-8ee27b493a8e.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaTRzRPiFsAtef44zVHjoehRPX9h2OriegKOfwEjKg6GPRtoTllIVnNlN06IChyO1mMNmh7VRxMhBGDlr1MQC-128u6C_A)

*SSL_CTX_set_cipher_list()* sets the list of available ciphers for **ctx** using the control string **str** . The format of the string is described in **[ciphers](https://linux.die.net/man/1/ciphers)** (1). The list of ciphers is inherited by all **ssl** objects created from **ctx** .

*SSL_set_cipher_list()* sets the list of ciphers only for **ssl** .

## Notes

The control string **str** should be universally usable and not depend on details of the library configuration (ciphers compiled in). Thus no syntax checking takes place. Items that are not recognized, because the corresponding ciphers are not compiled in or because they are mistyped, are simply ignored. Failure is only flagged if no ciphers could be collected at all.

It should be noted, that inclusion of a cipher to be used into the list is a necessary condition. On the client side, the inclusion into the list is also sufficient. On the server side, additional restrictions apply. All ciphers have additional requirements. ADH ciphers don't need a certificate, but DH-parameters must have been set. All other ciphers need a corresponding certificate and key.

A RSA cipher can only be chosen, when a RSA certificate is available. RSA export ciphers with a keylength of 512 bits for the RSA key require a temporary 512 bit RSA key, as typically the supplied key has a length of 1024 bit (see **[ssl_ctx_set_tmp_rsa_callback](https://linux.die.net/man/3/ssl_ctx_set_tmp_rsa_callback)** (3)). RSA ciphers using EDH need a certificate and key and additional DH-parameters (see **[ssl_ctx_set_tmp_dh_callback](https://linux.die.net/man/3/ssl_ctx_set_tmp_dh_callback)** (3)).

A DSA cipher can only be chosen, when a DSA certificate is available. DSA ciphers always use DH key exchange and therefore need DH-parameters (see **[ssl_ctx_set_tmp_dh_callback](https://linux.die.net/man/3/ssl_ctx_set_tmp_dh_callback)** (3)).

When these conditions are not met for any cipher in the list (e.g. a client only supports export RSA ciphers with a asymmetric key length of 512 bits and the server is not configured to use temporary RSA keys), the "no shared cipher" ( SSL_R_NO_SHARED_CIPHER ) error is generated and the handshake will fail.

## Return Values

*SSL_CTX_set_cipher_list()* and *SSL_set_cipher_list()* return 1 if any cipher could be selected and 0 on complete failure.

## See Also

**[ssl](https://linux.die.net/man/3/ssl)** (3), **[ssl_get_ciphers](https://linux.die.net/man/3/ssl_get_ciphers)** (3), **[ssl_ctx_use_certificate](https://linux.die.net/man/3/ssl_ctx_use_certificate)** (3), **[ssl_ctx_set_tmp_rsa_callback](https://linux.die.net/man/3/ssl_ctx_set_tmp_rsa_callback)** (3), **[ssl_ctx_set_tmp_dh_callback](https://linux.die.net/man/3/ssl_ctx_set_tmp_dh_callback)** (3), **[ciphers](https://linux.die.net/man/1/ciphers)** (1)