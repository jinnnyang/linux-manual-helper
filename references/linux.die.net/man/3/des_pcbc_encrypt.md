---
title: "des_pcbc_encrypt(3): DES encryption - Linux man page"
source: "https://linux.die.net/man/3/des_pcbc_encrypt"
---

# des_pcbc_encrypt(3) - Linux man page

## Name

DES_random_key, DES_set_key, DES_key_sched, DES_set_key_checked, DES_set_key_unchecked, DES_set_odd_parity, DES_is_weak_key, DES_ecb_encrypt, DES_ecb2_encrypt, DES_ecb3_encrypt, DES_ncbc_encrypt, DES_cfb_encrypt, DES_ofb_encrypt, DES_pcbc_encrypt, DES_cfb64_encrypt, DES_ofb64_encrypt, DES_xcbc_encrypt, DES_ede2_cbc_encrypt, DES_ede2_cfb64_encrypt, DES_ede2_ofb64_encrypt, DES_ede3_cbc_encrypt, DES_ede3_cbcm_encrypt, DES_ede3_cfb64_encrypt, DES_ede3_ofb64_encrypt, DES_cbc_cksum, DES_quad_cksum, DES_string_to_key, DES_string_to_2keys, DES_fcrypt, DES_crypt, DES_enc_read, DES_enc_write - DES encryption

## Synopsis

```
#include <openssl/des.h>

void DES_random_key(DES_cblock *ret);

int DES_set_key(const_DES_cblock *key, DES_key_schedule *schedule);
int DES_key_sched(const_DES_cblock *key, DES_key_schedule *schedule);
int DES_set_key_checked(const_DES_cblock *key,
       DES_key_schedule *schedule);
void DES_set_key_unchecked(const_DES_cblock *key,
       DES_key_schedule *schedule);

void DES_set_odd_parity(DES_cblock *key);
int DES_is_weak_key(const_DES_cblock *key);

void DES_ecb_encrypt(const_DES_cblock *input, DES_cblock *output,
       DES_key_schedule *ks, int enc);
void DES_ecb2_encrypt(const_DES_cblock *input, DES_cblock *output,
       DES_key_schedule *ks1, DES_key_schedule *ks2, int enc);
void DES_ecb3_encrypt(const_DES_cblock *input, DES_cblock *output,
       DES_key_schedule *ks1, DES_key_schedule *ks2,
       DES_key_schedule *ks3, int enc);

void DES_ncbc_encrypt(const unsigned char *input, unsigned char *output,
       long length, DES_key_schedule *schedule, DES_cblock *ivec,
       int enc);
void DES_cfb_encrypt(const unsigned char *in, unsigned char *out,
       int numbits, long length, DES_key_schedule *schedule,
       DES_cblock *ivec, int enc);
void DES_ofb_encrypt(const unsigned char *in, unsigned char *out,
       int numbits, long length, DES_key_schedule *schedule,
       DES_cblock *ivec);
void DES_pcbc_encrypt(const unsigned char *input, unsigned char *output,
       long length, DES_key_schedule *schedule, DES_cblock *ivec,
       int enc);
void DES_cfb64_encrypt(const unsigned char *in, unsigned char *out,
       long length, DES_key_schedule *schedule, DES_cblock *ivec,
       int *num, int enc);
void DES_ofb64_encrypt(const unsigned char *in, unsigned char *out,
       long length, DES_key_schedule *schedule, DES_cblock *ivec,
       int *num);

void DES_xcbc_encrypt(const unsigned char *input, unsigned char *output,
       long length, DES_key_schedule *schedule, DES_cblock *ivec,
       const_DES_cblock *inw, const_DES_cblock *outw, int enc);

void DES_ede2_cbc_encrypt(const unsigned char *input,
       unsigned char *output, long length, DES_key_schedule *ks1,
       DES_key_schedule *ks2, DES_cblock *ivec, int enc);
void DES_ede2_cfb64_encrypt(const unsigned char *in,
       unsigned char *out, long length, DES_key_schedule *ks1,
       DES_key_schedule *ks2, DES_cblock *ivec, int *num, int enc);
void DES_ede2_ofb64_encrypt(const unsigned char *in,
       unsigned char *out, long length, DES_key_schedule *ks1,
       DES_key_schedule *ks2, DES_cblock *ivec, int *num);

void DES_ede3_cbc_encrypt(const unsigned char *input,
       unsigned char *output, long length, DES_key_schedule *ks1,
       DES_key_schedule *ks2, DES_key_schedule *ks3, DES_cblock *ivec,
       int enc);
void DES_ede3_cbcm_encrypt(const unsigned char *in, unsigned char *out,
       long length, DES_key_schedule *ks1, DES_key_schedule *ks2,
       DES_key_schedule *ks3, DES_cblock *ivec1, DES_cblock *ivec2,
       int enc);
void DES_ede3_cfb64_encrypt(const unsigned char *in, unsigned char *out,
       long length, DES_key_schedule *ks1, DES_key_schedule *ks2,
       DES_key_schedule *ks3, DES_cblock *ivec, int *num, int enc);
void DES_ede3_ofb64_encrypt(const unsigned char *in, unsigned char *out,
       long length, DES_key_schedule *ks1,
       DES_key_schedule *ks2, DES_key_schedule *ks3,
       DES_cblock *ivec, int *num);

DES_LONG DES_cbc_cksum(const unsigned char *input, DES_cblock *output,
       long length, DES_key_schedule *schedule,
       const_DES_cblock *ivec);
DES_LONG DES_quad_cksum(const unsigned char *input, DES_cblock output[],
       long length, int out_count, DES_cblock *seed);
void DES_string_to_key(const char *str, DES_cblock *key);
void DES_string_to_2keys(const char *str, DES_cblock *key1,
       DES_cblock *key2);

char *DES_fcrypt(const char *buf, const char *salt, char *ret);
char *DES_crypt(const char *buf, const char *salt);

int DES_enc_read(int fd, void *buf, int len, DES_key_schedule *sched,
       DES_cblock *iv);
int DES_enc_write(int fd, const void *buf, int len,
       DES_key_schedule *sched, DES_cblock *iv);
```

## Description

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&![](https://pagead2.googlesyndication.com/pagead/gen_204?id=xbid&dbm_b=AKAmf-DsllPagiEjS2Sg9IIMvSGBkWeHtTuaEzxt3WGGnBrJPxNziwDJmeDm-kvOvJ7I9qgYFZQ9Jl_73tHMTWmye3g2iMaUyFcnYQUbRiGPQDeWao0L55w)[![](https://s0.2mdn.net/simgad/8283093395994134835)](https://adclick.g.doubleclick.net/pcs/click?xai=AKAOjsuUn6ynGhvmNVsNUtXeuH9_h_fGE-yMRzN01CyTfqrsXy1GgNrwJp_55cc14kCznhR38IEbCtmqoj9rs8lsNDE6gQRXwobr0W4eZymwrip5BCscoUZKorVeMsXuaczK9niSzDNPXL_Sjp1_QxypUXB-IwzDyJA3941WJanScTz12E0PYtVfYAV09xYSnMcK1XwB952uWnJRzvYMTrmOJOgc7tIZRtlapnB3DlBZP4UF2CVt6hrcJUDsKCklY1DJ7BRd46Zi7qg8anqSja_TmJC2Hf8T4WXuMsuy5JEGNkFbe4BuQ3APlD6xa6xH9N08G89jWpU8_XzgQRQJ9o6Q6RmhCrYsP42kSEhLuvXtjsMKdHMwTQiDXkitfw6NHjtKHDY8oVTzbFU3f2h_TChabncm9Ri_Hk_v_-9YBXJQCsNTeKanVhM6iLxlLvkSGZZPWbkAU0l6lchfdMpqK3argQFZ7UgE8U7LyTWLvagbzZsSU1wXsqJRVrEorHaamuZr9nV3NpnjBNO8JOJElg4tyADOSpcJhUnTsbX93CM1JNEx9Lih3nNICgswW6LW72baacFXdu8gG9E6CVRPVRIS0jowyJ7KTD6-4_SDmKLVF_Una2m3kGDYiKEK8N8aIXjLA8T6cgwohnouGcRj2XXvAiu_8Agi_A5YFEVqBTeVhR9WFgIXTvsT5FMM2LjS3qh1Jhll9qohIC4XieLW42C__M-6mmANvLgzO0tpb9ZOe-nB7h5SQvQ2esCYsJP2g1Zw3QlNFCR5qmIQoF4wkCFS8Maf97kYMskdZlqUeNAMzjQ2WSyPfUCQXkajhuHo81HUlxXGg1hFm2uKplqQ4GcHqiDzbQLqoUEQZJyNWrHsm9tE67-z397N8_x3ioslTAYmmGJIZyEyKFE-QfJ04ngErq5_1uxOYw4e6RCAwXPjqJF9-t2pWVFy5cvDxmd-4vNhjgMEIMAI4gbFHMNQEC2EQnYYGMOIsiMYvJ0yeJ4J3hgOq_0mTpmtZ8nuu_EntPiUi4p1jfQ-jRfWdmq5GFccU29auc45V7dAzzsnRbqoB5IDc6Ftow2b16q2dwvCUqTWjdXdwWba8zbz7pC4V9s0vaVKxKZ39v616QlsKgOauMNrmaOlWv0_RBrS1xK7mPXNQkoO9YURJrwwOCovAeKhivNVaHkuSn2oJqNhhPgjxU7aHKde4EDpKP_JpAqgorfvfjjOdOMUJ2fOEqbKAGhWqVgOE00UACh1vB2QK7KiAEAP9lt-jwJYWT3C7HY0_IeYawITMpeoNMq0GzY0PUi0i7UGQFTN8DTxU_eRIK23YlyDNiowKDVeNxuK11RXiezPrOnWXLlvwth9mBIOhFTEk7cnG2fo3I8RMvniM8xUcoUmT6tZ2Olnqjugn7eFqsf4dQxZYxvxSXpQtWoFeh6Oqw_ABubLCxbFpH15yAf0HHH-oUYYFKpHfv3vyIfE8Frc1JGuniaGRy9M-uPck7mkRHbdD3LSD0kZDDAiRJOnA6kO-xViy7uLUaeazqIdgR-OYbcpOXhrrZ7j562ZB65lfiXNtKu4WAk0jxY7jAi_DwjYV2h0wS7fIYFGdsi3muFAE1Squ49cNXEQsI-D7VyAacPbvQd42mXad1p_97U2RMvod9DBSGhF_i9BnCmpUK1SlTHl3GFdeAzVLQSE3AtCAVVLi-i8U4p2vwLT6_-HQOCGk7J2cF-rWAuomC1rdqDwfV1OaQj550jmYTTpBMFU9jUC1xGn81P-cl6fh5hGPOuRea0-YTlDSA_PeE0wf6Z68Y0_3GcpTpFWSbYN1ruQP7n_qnDqgVPmSDQK_g9u3HbSUWY6-1RtkWakUAnnzHywpqJ3ryzIuwDWVZX7xmq3u1QTygIdEDe6o9SP3xLdCYSZHB6AsF0OUeXwnwuBRTfaIgpa1AQSEi5ma9S0cqjcgPvXo4wa9skljWn4-8NinbERbcYu&sai=AMfl-YRasfF4a91afyeC0N3zspfbzOBE9TwZLe-TlTkEuYEyT_IF8UNOF6riaQOsmEpWDZUkdlr_jKA-LusuUENvl5h54KFZiOkd-PekSANnuiGjSjJdlSBW74qagmru-hSe7Hxhp1dSJCngCbBrzd_3DF4ZsDKOkp7foTKaUryy4bVmcM4ldXzQAVGZJiZB9ofXxkCt4Aj2Vd29_IXNHc5e_gmXNFE8pJLDLYNfWQ955ubgWrTM8TEC_S3ff9VkHvtTxLpCStjSzna9UVWMXPzFNAhM6vwIsGBVYlgC3wlonpF-4qIS1fBLwQk7S5BLZj3Y9myFfbkwoeKe6pPohpmim26zjik7e-NPTd-G37jhoU50hpW8c4HkjBHpU4IadQbvMsP_D3em9NAXqgyKHuZ5vG-CtTFcxZkek9nf0JK2iJPnld9n-fa0A4zdAuF3VVZX9ijckM9M8e8YXT15dAbfHcGIScMmZxm2K4kukvVx5QL-YPRH6Dq152wshplEg5mMFR7he_P8AOXPuKI0HRhmh6ZuoKtqOdSDkw5d8y2eURbwu3mcwyLWkxIX5AsaQVtUnGZ-f_g2QL1yJXX-lfYh-iX8aBMQRJEUVY7jz6wSjHOCsHbywr1p2YgLwc0kLwLgNASrJpfdgXzCrB1Clbqnacme8E85oB8lilb9wppUWBgIfd9zf79_-9EGNxaYJMBUnTWzN7hmBGT9uYUxfteqcDtLQcvMGtCy_ZYt-sb97a1YaJjzW8bEpxKr0SBVbZmImzekJe638sJaYmGFYyDYbkNyT6BRD-_o&sig=Cg0ArKJSzFlYv1Qs0_BlEAE&fbs_aeid=%5Bgw_fbsaeid%5D&urlfix=1&rm_eid=%5Brm_exit_id%5D&adurl=https://www.frasershospitality.com/en/malaysia/johor/capri-by-fraser-johor-bahru/offers/?utm_source=DV360&utm_medium=cpm&utm_campaign=cfjboffer)![]()[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskVG0aoknC_XzTinZ4cEzhdBQBLWoQeGXvO77FuI6EQN4ZIoikv4HpvPg1kXEGtbI3wd8uHX61FMnto2XgAq8kISZu0OIKYO8XxinPtTa51wEkm9n4dFl33rAWcTEY6CQj5FzZA-xX2HbK45bG86BdEGTj9zjzT4CQKs5PPPHriJAGbDTQwI3zb3jVYv60J_2EmFT3IzFvDy6Vk0oyiVkMkVFfJVGGRrHuR4xA_nKss43fDEKc4tGyboPgCTpRwWJ2lqRF-wh9Q4BbRUs2UU5xxIfBwjhFrLBkJQyjt_KoYUv-U6A32jV0yqtyx1DnSQDN7e9yzbMQ9e3DGLbOAmtUR4MCGsQBwxJfgMOFTglXApZb1m8AC7KyuarxFsQSvW6bzncGtGXctcngLd3sW4WqCDssopTMZlg6FVxfU51bbluOMxnUoPKMmYdDv8pyq1Ve7EQr7dIKubuABZoWETxRDfAx_IWVZj-ATbGLHN2JzhB75FKGG2PG2lPEWusVbvdN7LZPVVuDciFN7Sul70k6lTmU0N4X_jk-qjkfnnrMwMHDX0HeXKuWzpZiPi4MS3AGjInWcJSS3Kuzgrsg9zoXe5mE9tgGx8ee7o9M1CD4LtDBW7FAZAMU2y23u1vj69P29_MeBwfiP1RF8TrwogZMSeCCGB0GERfHpwQQe30XSk9a8iH-GNYSJrFnhChtfX99Aj_7_bbodfz70FKsam1EjeLpyPJ9y-NBnTkODIqgNHoK-1BepBizscGBLl9iGWxzk9Y0kwKXx_-WhuHB2JLje8SyUIpVEYzb_-DabEHnKzoR5e7-AtcCWDi2vDyIgl4_oRvwkjU_HK7abxXVhGRHfJQwIvx32NhwGeAkSGxRAWzp59ygy6Yn37YZeK7xgyumWlNUKoXAxsJQt2eM7aiMm9mC181HladuoDZHozVJMNK7kgJfZS5SRAU-99I_DNb6RSFolY4_Jk65Ckdl8DANRWkmVIocz75Mt_S1DjIC7tlCYuiYrQRgaUOZJ8_VOuRtUs0lRpGMA5Z4qVW3JSVHkn7I8FlyEdzuH7JuARyyaFNbX8wwUGM8IUnooL9ricldAriUvDEOKzrUceNwWl9msQFUZWfM3CveF7KedITjV4SwUATh0cVBVcp3WAMoAh6I8HLYvTEqgPbrpth7Ey1SbUiAZGxRzKsMR2SKJn4wRluCHXfBn9X6t1QGAu7bTUA6VmjQxA3hn4wPhAIIZc7tAAXraI8YBpE79MLfS9fzmGHd6IjKoCc9l2fGkyEXwavhl0VGjOfonquD-Y92l_b-32iB6iCffoU_miW2MG6yA_sLoaK2kWGn485FxJ4FKGUStl3v-sm6ed7QHnnAgvNnwzbLcHMhdqKQtG94NtOMnttzL7RwKMlIfjKF3V_ax9FQYvDxPRlbSata2bmLHNdItqaruwa6v6yTKCvN3RcNZ2sggUhigy50wrOLSW047oJ8v3DkiYkL_eDCjxQJoh_linJrgmsRgSXAozQEIxczCDaQeTPSHoyYZUOL86dWvZeZP2-nB7uwlPx2CJln-GqjcyKbiVCy_St3X4ydXXMCehPrJghPyye3RplgeSrDdx18Bu2kubVnXHP1k1XB5lumF9DvKOp1C-i5FXUmSZu_dd7WyBQTFuODZGC4k_KyaB-L0pNbTbClcUOzZbJQkMFQvT7uOAfQC7pY1McW6MhnufhSzqoqnXYGbhSr_l8F2Sdey1suT_cMcZMgzmCwJWn7CVEqHiJOh28KrwfIMz8m_U4kybCxw0LjzE6OrqiS4T_GkxsXW4JPcsnmNFOdMsjzS9lw_6FxBR7BFw02YiXWmJvnx34Iu8KBwuhz55gfpIm2nw7zC78W4ZeLiMomZ9F1xgBCC3gQCxoZxHVWDFpS8Lm0KVkttTIjmxqc0CEtyGvKseF3ghixevRcF-kvv9GRJVsZ479RtoWxqmrQWX0L-UgnFpNgAr3Oah2EsahL1UDRDVra006a2AEwRSzQDcjxUG4DFXzXpXQp6Sfp5uEWjlKsEdRgVbEFfhpFKUyTs1Bw-XM84ytGv-ROIP0tOAId7jZAgVhzn18f0NikjXGTuLdZp0uwAuHUhWiUKNU2hJU7iSIHSJQXwVUhilcns4h_aZ3mnjQVCqB9qan6opTtmtZS4fY5qDmL7TdzKIga1b7yw78Miq-LBWebNnwVgVGTz61K69AO4GoFpwDZk2x1ZFNt-pMnQ11qsR_x_c1VA3st8ysgOU8ue_p0mB1ySYktPI_zWdGnJ39lA7dWWidvSVnGqSDTG_MJgnLVseesxGREkn6uSJPxhSwdCkmrfU9Jtt6_1KIIg8IHc6EFudDnGT0RXIQEQF-akwFc0dqXWEMTnQCf8RPNn8hXly04AZrQ6xnCajsqLgPXNJwQ8maSunX_iikk_DHnAignvDyzgz&opi=122715837)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaSc3iiXkT9oQx6WYU4dsMZOW_KqG3Yt1_uuQjcMrM2OKIeVDzeM7awIPys1j81BrTmR6p9oYW3dJNKBfoIzadkA7OxW3w)

This library contains a fast implementation of the DES encryption algorithm.

There are two phases to the use of DES encryption. The first is the generation of a *DES_key_schedule* from a key, the second is the actual encryption. A DES key is of type *DES_cblock* . This type is consists of 8 bytes with odd parity. The least significant bit in each byte is the parity bit. The key schedule is an expanded form of the key; it is used to speed the encryption process.

*DES_random_key()* generates a random key. The PRNG must be seeded prior to using this function (see **[rand](https://linux.die.net/man/3/rand)** (3)). If the PRNG could not generate a secure key, 0 is returned.

Before a DES key can be used, it must be converted into the architecture dependent *DES_key_schedule* via the *DES_set_key_checked()* or *DES_set_key_unchecked()* function.

*DES_set_key_checked()* will check that the key passed is of odd parity and is not a week or semi-weak key. If the parity is wrong, then -1 is returned. If the key is a weak key, then -2 is returned. If an error is returned, the key schedule is not generated.

*DES_set_key()* works like *DES_set_key_checked()* if the *DES_check_key* flag is non-zero, otherwise like *DES_set_key_unchecked()* . These functions are available for compatibility; it is recommended to use a function that does not depend on a global variable.

*DES_set_odd_parity()* sets the parity of the passed *key* to odd.

*DES_is_weak_key()* returns 1 is the passed key is a weak key, 0 if it is ok. The probability that a randomly generated key is weak is 1/2^52, so it is not really worth checking for them.

The following routines mostly operate on an input and output stream of *DES_cblock* s.

*DES_ecb_encrypt()* is the basic DES encryption routine that encrypts or decrypts a single 8-byte *DES_cblock* in *electronic code book* ( ECB ) mode. It always transforms the input data, pointed to by *input* , into the output data, pointed to by the *output* argument. If the *encrypt* argument is non-zero ( DES_ENCRYPT ), the *input* (cleartext) is encrypted in to the *output* (ciphertext) using the key_schedule specified by the *schedule* argument, previously set via *DES_set_key* . If *encrypt* is zero ( DES_DECRYPT ), the *input* (now ciphertext) is decrypted into the *output* (now cleartext). Input and output may overlap. *DES_ecb_encrypt()* does not return a value.

*DES_ecb3_encrypt()* encrypts/decrypts the *input* block by using three-key Triple-DES encryption in ECB mode. This involves encrypting the input with *ks1* , decrypting with the key schedule *ks2* , and then encrypting with *ks3* . This routine greatly reduces the chances of brute force breaking of DES and has the advantage of if *ks1* , *ks2* and *ks3* are the same, it is equivalent to just encryption using ECB mode and *ks1* as the key.

The macro *DES_ecb2_encrypt()* is provided to perform two-key Triple-DES encryption by using *ks1* for the final encryption.

*DES_ncbc_encrypt()* encrypts/decrypts using the *cipher-block-chaining* ( CBC ) mode of DES . If the *encrypt* argument is non-zero, the routine cipher-block-chain encrypts the cleartext data pointed to by the *input* argument into the ciphertext pointed to by the *output* argument, using the key schedule provided by the *schedule* argument, and initialization vector provided by the *ivec* argument. If the *length* argument is not an integral multiple of eight bytes, the last block is copied to a temporary area and zero filled. The output is always an integral multiple of eight bytes.

*DES_xcbc_encrypt()* is RSA 's DESX mode of DES . It uses *inw* and *outw* to 'whiten' the encryption. *inw* and *outw* are secret (unlike the iv) and are as such, part of the key. So the key is sort of 24 bytes. This is much better than CBC DES .

*DES_ede3_cbc_encrypt()* implements outer triple CBC DES encryption with three keys. This means that each DES operation inside the CBC mode is really an "C=E(ks3,D(ks2,E(ks1,M)))". This mode is used by SSL .

The *DES_ede2_cbc_encrypt()* macro implements two-key Triple-DES by reusing *ks1* for the final encryption. "C=E(ks1,D(ks2,E(ks1,M)))". This form of Triple-DES is used by the RSAREF library.

*DES_pcbc_encrypt()* encrypt/decrypts using the propagating cipher block chaining mode used by Kerberos v4. Its parameters are the same as *DES_ncbc_encrypt()* .

*DES_cfb_encrypt()* encrypt/decrypts using cipher feedback mode. This method takes an array of characters as input and outputs and array of characters. It does not require any padding to 8 character groups. Note: the *ivec* variable is changed and the new changed value needs to be passed to the next call to this function. Since this function runs a complete DES ECB encryption per *numbits* , this function is only suggested for use when sending small numbers of characters.

*DES_cfb64_encrypt()* implements CFB mode of DES with 64bit feedback. Why is this useful you ask? Because this routine will allow you to encrypt an arbitrary number of bytes, no 8 byte padding. Each call to this routine will encrypt the input bytes to output and then update ivec and num. num contains 'how far' we are though ivec. If this does not make much sense, read more about cfb mode of DES :-).

*DES_ede3_cfb64_encrypt()* and *DES_ede2_cfb64_encrypt()* is the same as *DES_cfb64_encrypt()* except that Triple-DES is used.

*DES_ofb_encrypt()* encrypts using output feedback mode. This method takes an array of characters as input and outputs and array of characters. It does not require any padding to 8 character groups. Note: the *ivec* variable is changed and the new changed value needs to be passed to the next call to this function. Since this function runs a complete DES ECB encryption per numbits, this function is only suggested for use when sending small numbers of characters.

*DES_ofb64_encrypt()* is the same as *DES_cfb64_encrypt()* using Output Feed Back mode.

*DES_ede3_ofb64_encrypt()* and *DES_ede2_ofb64_encrypt()* is the same as *DES_ofb64_encrypt()* , using Triple-DES.

The following functions are included in the DES library for compatibility with the MIT Kerberos library.

*DES_cbc_cksum()* produces an 8 byte checksum based on the input stream (via CBC encryption). The last 4 bytes of the checksum are returned and the complete 8 bytes are placed in *output* . This function is used by Kerberos v4. Other applications should use **[evp_digestinit](https://linux.die.net/man/3/evp_digestinit)** (3) etc. instead.

*DES_quad_cksum()* is a Kerberos v4 function. It returns a 4 byte checksum from the input bytes. The algorithm can be iterated over the input, depending on *out_count* , 1, 2, 3 or 4 times. If *output* is non-NULL, the 8 bytes generated by each pass are written into *output* .

The following are DES-based transformations:

*DES_fcrypt()* is a fast version of the Unix **[crypt](https://linux.die.net/man/3/crypt)** (3) function. This version takes only a small amount of space relative to other fast *crypt()* implementations. This is different to the normal crypt in that the third parameter is the buffer that the return value is written into. It needs to be at least 14 bytes long. This function is thread safe, unlike the normal crypt.

*DES_crypt()* is a faster replacement for the normal system *crypt()* . This function calls *DES_fcrypt()* with a static array passed as the third parameter. This emulates the normal non-thread safe semantics of **[crypt](https://linux.die.net/man/3/crypt)** (3).

*DES_enc_write()* writes *len* bytes to file descriptor *fd* from buffer *buf* . The data is encrypted via *pcbc_encrypt* (default) using *sched* for the key and *iv* as a starting vector. The actual data send down *fd* consists of 4 bytes (in network byte order) containing the length of the following encrypted data. The encrypted data then follows, padded with random data out to a multiple of 8 bytes.

*DES_enc_read()* is used to read *len* bytes from file descriptor *fd* into buffer *buf* . The data being read from *fd* is assumed to have come from *DES_enc_write()* and is decrypted using *sched* for the key schedule and *iv* for the initial vector.

**Warning:** The data format used by *DES_enc_write()* and *DES_enc_read()* has a cryptographic weakness: When asked to write more than MAXWRITE bytes, *DES_enc_write()* will split the data into several chunks that are all encrypted using the same IV . So don't use these functions unless you are sure you know what you do (in which case you might not want to use them anyway). They cannot handle non-blocking sockets. *DES_enc_read()* uses an internal state and thus cannot be used on multiple files.

*DES_rw_mode* is used to specify the encryption mode to use with *DES_enc_read()* and *DES_end_write()* . If set to *DES_PCBC_MODE* (the default), DES_pcbc_encrypt is used. If set to *DES_CBC_MODE* DES_cbc_encrypt is used.

## Notes

Single-key DES is insecure due to its short key size. ECB mode is not suitable for most applications; see **[des_modes](https://linux.die.net/man/7/des_modes)** (7).

The **[evp](https://linux.die.net/man/3/evp)** (3) library provides higher-level encryption functions.

## Bugs

*DES_3cbc_encrypt()* is flawed and must not be used in applications.

*DES_cbc_encrypt()* does not modify **ivec** ; use *DES_ncbc_encrypt()* instead.

*DES_cfb_encrypt()* and *DES_ofb_encrypt()* operates on input of 8 bits. What this means is that if you set numbits to 12, and length to 2, the first 12 bits will come from the 1st input byte and the low half of the second input byte. The second 12 bits will have the low 8 bits taken from the 3rd input byte and the top 4 bits taken from the 4th input byte. The same holds for output. This function has been implemented this way because most people will be using a multiple of 8 and because once you get into pulling bytes input bytes apart things get ugly!

*DES_string_to_key()* is available for backward compatibility with the MIT library. New applications should use a cryptographic hash function. The same applies for *DES_string_to_2key()* .

## Conforming To

ANSI X3.106

The **des** library was written to be source code compatible with the MIT Kerberos library.

## See Also

**[crypt](https://linux.die.net/man/3/crypt)** (3), **[des_modes](https://linux.die.net/man/7/des_modes)** (7), **[evp](https://linux.die.net/man/3/evp)** (3), **[rand](https://linux.die.net/man/3/rand)** (3)

## History

In OpenSSL 0.9.7, all des_ functions were renamed to DES_ to avoid clashes with older versions of libdes. Compatibility des_ functions are provided for a short while, as well as *crypt()* . Declarations for these are in <openssl/des_old.h>. There is no DES_ variant for *des_random_seed()* . This will happen to other functions as well if they are deemed redundant ( *des_random_seed()* just calls *RAND_seed()* and is present for backward compatibility only), buggy or already scheduled for removal.

*des_cbc_cksum()* , *des_cbc_encrypt()* , *des_ecb_encrypt()* , *des_is_weak_key()* , *des_key_sched()* , *des_pcbc_encrypt()* , *des_quad_cksum()* , *des_random_key()* and *des_string_to_key()* are available in the MIT Kerberos library; *des_check_key_parity()* , *des_fixup_key_parity()* and *des_is_weak_key()* are available in newer versions of that library.

*des_set_key_checked()* and *des_set_key_unchecked()* were added in OpenSSL 0.9.5.

*des_generate_random_block()* , *des_init_random_number_generator()* , *des_new_random_key()* , *des_set_random_generator_seed()* and *des_set_sequence_number()* and *des_rand_data()* are used in newer versions of Kerberos but are not implemented here.

*des_random_key()* generated cryptographically weak random data in SSLeay and in OpenSSL prior version 0.9.5, as well as in the original MIT library.

## Author

Eric Young ([eay@cryptsoft.com](mailto:eay@cryptsoft.com)). Modified for the OpenSSL project ([http://www.openssl.org](http://www.openssl.org/)).