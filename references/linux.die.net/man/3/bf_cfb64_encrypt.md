---
title: "bf_cfb64_encrypt(3): Blowfish encryption - Linux man pagetemu"
source: "https://linux.die.net/man/3/bf_cfb64_encrypt"
---

# bf_cfb64_encrypt(3) - Linux man page

## Name

blowfish, BF_set_key, BF_encrypt, BF_decrypt, BF_ecb_encrypt, BF_cbc_encrypt, BF_cfb64_encrypt, BF_ofb64_encrypt, BF_options - Blowfish encryption

## Synopsis

```
#include <openssl/blowfish.h>

void BF_set_key(BF_KEY *key, int len, const unsigned char *data);

void BF_ecb_encrypt(const unsigned char *in, unsigned char *out,
        BF_KEY *key, int enc);
void BF_cbc_encrypt(const unsigned char *in, unsigned char *out,
        long length, BF_KEY *schedule, unsigned char *ivec, int enc);
void BF_cfb64_encrypt(const unsigned char *in, unsigned char *out,
        long length, BF_KEY *schedule, unsigned char *ivec, int *num,
        int enc);
void BF_ofb64_encrypt(const unsigned char *in, unsigned char *out,
        long length, BF_KEY *schedule, unsigned char *ivec, int *num);
const char *BF_options(void);

void BF_encrypt(BF_LONG *data,const BF_KEY *key);
void BF_decrypt(BF_LONG *data,const BF_KEY *key);
```

## Description

This library implements the Blowfish cipher, which was invented and described by Counterpane (see [http://www.counterpane.com/blowfish.html](http://www.counterpane.com/blowfish.html) ).

Blowfish is a block cipher that operates on 64 bit (8 byte) blocks of data. It uses a variable size key, but typically, 128 bit (16 byte) keys are considered good for strong encryption. Blowfish can be used in the same modes as DES (see **[des_modes](https://linux.die.net/man/7/des_modes)** (7)). Blowfish is currently one of the faster block ciphers. It is quite a bit faster than DES , and much faster than IDEA or RC2 .

Blowfish consists of a key setup phase and the actual encryption or decryption phase.

*BF_set_key()* sets up the **BF_KEY key** using the **len** bytes long key at **data** .

*BF_ecb_encrypt()* is the basic Blowfish encryption and decryption function. It encrypts or decrypts the first 64 bits of **in** using the key **key** , putting the result in **out** . **enc** decides if encryption ( **BF_ENCRYPT** ) or decryption ( **BF_DECRYPT** ) shall be performed. The vector pointed at by **in** and **out** must be 64 bits in length, no less. If they are larger, everything after the first 64 bits is ignored.

The mode functions *BF_cbc_encrypt()* , *BF_cfb64_encrypt()* and *BF_ofb64_encrypt()* all operate on variable length data. They all take an initialization vector **ivec** which needs to be passed along into the next call of the same function for the same message. **ivec** may be initialized with anything, but the recipient needs to know what it was initialized with, or it won't be able to decrypt. Some programs and protocols simplify this, like SSH , where **ivec** is simply initialized to zero. *BF_cbc_encrypt()* operates on data that is a multiple of 8 bytes long, while *BF_cfb64_encrypt()* and *BF_ofb64_encrypt()* are used to encrypt an variable number of bytes (the amount does not have to be an exact multiple of 8). The purpose of the latter two is to simulate stream ciphers, and therefore, they need the parameter **num** , which is a pointer to an integer where the current offset in **ivec** is stored between calls. This integer must be initialized to zero when **ivec** is initialized.

*BF_cbc_encrypt()* is the Cipher Block Chaining function for Blowfish. It encrypts or decrypts the 64 bits chunks of **in** using the key **schedule** , putting the result in **out** . **enc** decides if encryption ( BF_ENCRYPT ) or decryption ( BF_DECRYPT ) shall be performed. **ivec** must point at an 8 byte long initialization vector.

*BF_cfb64_encrypt()* is the CFB mode for Blowfish with 64 bit feedback. It encrypts or decrypts the bytes in **in** using the key **schedule** , putting the result in **out** . **enc** decides if encryption ( **BF_ENCRYPT** ) or decryption ( **BF_DECRYPT** ) shall be performed. **ivec** must point at an 8 byte long initialization vector. **num** must point at an integer which must be initially zero.

*BF_ofb64_encrypt()* is the OFB mode for Blowfish with 64 bit feedback. It uses the same parameters as *BF_cfb64_encrypt()* , which must be initialized the same way.

*BF_encrypt()* and *BF_decrypt()* are the lowest level functions for Blowfish encryption. They encrypt/decrypt the first 64 bits of the vector pointed by **data** , using the key **key** . These functions should not be used unless you implement 'modes' of Blowfish. The alternative is to use *BF_ecb_encrypt()* . If you still want to use these functions, you should be aware that they take each 32-bit chunk in host-byte order, which is little-endian on little-endian platforms and big-endian on big-endian ones.

## Return Values

None of the functions presented here return any value.

## Note

Applications should use the higher level functions **[evp_encryptinit](https://linux.die.net/man/3/evp_encryptinit)** (3) etc. instead of calling the blowfish functions directly.

## See Also

**[des_modes](https://linux.die.net/man/7/des_modes)** (7)

## History

The Blowfish functions are available in all versions of SSLeay and OpenSSL.

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEMEoPN_oYJTNeFFctprz0M8&pixel=true) ![https://img.kwcdn.com/product/fancy/875a47d7-7ac5-4aad-89d6-c6bc3af112d9.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/875a47d7-7ac5-4aad-89d6-c6bc3af112d9.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/0feffb95a4384c599a1484f753eaf00f-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/0feffb95a4384c599a1484f753eaf00f-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/f2215851-fa6e-469a-afe2-80f4d8f186b9.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/f2215851-fa6e-469a-afe2-80f4d8f186b9.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/a1116910a2d94d9a84f5398b77e28496-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/a1116910a2d94d9a84f5398b77e28496-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaRjYv2HuDiahaPuF8HlUe5kozePdg0STSsiN90HNane7W8r4d03Zy5IsFSrUb56FXjQABCh7LC3DDdJT4YGeuEXzxAf8g)