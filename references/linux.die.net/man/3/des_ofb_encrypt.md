---
title: "des_ofb_encrypt(3): DES encryption - Linux man page"
source: "https://linux.die.net/man/3/des_ofb_encrypt"
---

# des_ofb_encrypt(3) - Linux man page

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

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&![](https://pagead2.googlesyndication.com/pagead/gen_204?id=xbid&dbm_b=AKAmf-Bw-4Boa0RncF2ix3Ppz7-3qLl8qid8qWG3Fo0NrV1wHwBgDJYJttXN--6JSnnT5dQlFLOhnVQrg0_sTe_J_2MgGC4fnI6EhNrN0ouSBkpMIFOdPVw)[![](https://s0.2mdn.net/simgad/8283093395994134835)](https://adclick.g.doubleclick.net/pcs/click?xai=AKAOjsvNpbajErk3VvBv49B6VCfCEoQtPpf8fyor_Ed4uGiB88GujNpfm1P2rWIXZhN0Y5neAx_r6ieHc2AIJW5oYCTJoKyj3YiBt3MWutPbYoq5zCLnxRWHECm3QZob07k80v0tpsanMdyfmmRpowixB7G9ylsI1kj9op4RrSFIkzlp-ofxZFe9Hy-hhFmchd5D82YLIpOKXZhkdKPJWWHNA4Y8-toJR727-ZqVxmKzlBItTMsbR6AR2v-V4V2Ufd7e6TMs9cLqe_UoCVSUWvqNI2GDuRqbsnDV4__F0AQa2htJlFsLcpj71lax-Lk1jTz7diFGaqqorlBmxHyVKe_yvY2Ifs_m5bIRjBEvExn51ha29SRwjRZxQGDyAl4TD3edBXJ27d2NicbB6yhCMpY2hP5GnwnpolZHnrAu-oE2U97Umy8dURZuzM9TT4u57VLJNE607rHF-izCBXdbSs6xMJdSQgdZjUJXFqFOSabACEnomMuLdq0cgqTkpjntreuWu2MtBWnOzYRhKF88hMfbUd98wrtE5LB1gxk0FsXrEQ1mzqfZDcG_tzh47na7bQWXiF-dl87A98t-0FJaLWsxmd_p9XA4WhCX4B8TC2rpvF2MZitKPY1DJwyVCJPtmxS4nmQ4V0eDO9wSEweHWcp0wi3HLCJbnMXu8bm9QeVqiV0GN3Gg3GJ7hvUDcpVXvYOI3RljqVpeUg_qIhlU7K8Iyr94mmr2Jf_msraC6gWNrAJpClsLfSfG8v2Bwo9w8MsLEJXVlV9dzy8mkw3Yu0LK_Wv1_cnapSCBFDKAb03BJNRab47COv3smh_jUD3X0q3BgXn-e97xV_qOoQIzecEsGQPanph_10Fne3sXKdJ9CRIVzdZ3Miq9LGxRwFuqBfppJ9HqpqLKU0qRvZ6scSJlZvqt90J2sgCfYnODJOCgBjvmBmrK7TOqSjNsoxK5j43ZQBN595DCSzBnCxL6dD_aHFI74IpusrqNzO8SIqc0pKVfXcL5zez_MLl2UQGHK3IuPquCXtKzk_ewpJXH6lMIoGvTruY_N31q66bH-wln_cf51kXxbV-n9WPrkmfVM_odAJPbn-cuEy0wqqOpEPS5dGlUrmUVgluA0aPqoV4kQ08gaWrdPRCU8tjqHwktcdHibdqGg5NqG-cuF3gpFAxh4Z1B7xEatR_kvgTtW0FEPyyYn201BjRrJ3Ei5ctXsDRusjjJAs1fSAdy-Xs05-z3yW5G7i3KL8HSmZYIyY160hchOvmfp9b8RW9BoqylWZpb5FoRv71DdNZ5k4cUk8QxrOEuLxDbzFY4C2lswGriI8V753FZO2lFkXh4d5GxMUTn3FTUzNUV2AT4DSbK_CCg4tgwT4biTkfAqUTiMhrYG7NPI40hsbrNBz_6XrQEI48zswSytAzgHyt8aQZxN5t3tZZgI29auo9xr-m-1pMj_DLciwGVTs6NgJbNzQyhPg_vJ3ypW0qRH1vFWw1LUJiQ2wV4UyA6PpqLXeYh_ZfRCKVTfg1EAwS6bbLlTCNDVMXGCk2DhRUhOwGFhzTfbTQC4SENrJUD3GO7sgkIeLhvY9IcuhLqVEuVfCz-aIvnxujZXmp8tzOykxeLtHjtsj6b8Woo5JNZnBPErhnAIOyxWwyD9qUnYoTeHbiG3UYfN5dR9xv7bx8ZYpXIzRV6UJd4UarQA7nDEuICpMKkB1pDhYhBktMAykL-dHzncj4ctNO_s6CgRzG4fNmNVmXDJowPJ1HQtx-1cvgCGRqU5_YTxOl2Rg7OJkXAciQMFWm7X9V2iGL96BIkWJ9Cn1yyY6AfxdMZl3Fx5oKK4OHegQ7c8aFLkqpPug8hz9QMV8XhgVXtk-8OmNFoFNS9WOVSQeyAT-0UGc8A4N37O6RE2JexxIWUqceMzHSxMbEjfgXTjvpwOh6vlx-_QuUCYGoQWFfqdGguQdG7Pg-H7l3CTS4S1l9fKBr3nA&sai=AMfl-YTbBg3y9i3JpMHKMDM_l7RE33szGGq7OawAJElSwWkrBhs_k1mvZhoOufuxMDA4mtGimndi3yrp8le4krjMxC_XM-XvdfHzrKdTenk15h0QXnqsLi962zxTezxvL4goi4sLsgBL03md3uea7yK9IRXCIj9Ulmyj3QlYCNQXr9ls4XNIiomhl2lMk70t9SrE4MFTat7KtnvR2uUfIW-HQ1qgKYIa8ghwN46kGgEgzSuo9KolEd_XfEWqytLlHi3ErlHCSpF-QpbmPe_23JwO6Np8hRvUjQWl7JDBPoljj8UTuoMVucI2E_JegpSaYjroDaJny2zD7T1_bq4RvHtrxoC-L_onZLOU4jZqcnLnHXZN4u-4LMQE-fn9fA7cqZmbgB7Yh80a3SvZy-mbclaU_o78cfhkrbEoERSlzVa6MgZ1734TijHO0yEDUo7Y4RoxXMYgivW-CSuiNPPgTt5bJllF_oLHWFG4MhqdXzKfXrL4W674Ra6II0ETidLRDmaIyVzPg_g1VgmQLpzPg7iFIXJAdcdLIEINmr9p7b24jVQuZ3tzByD5hlnXyloqKLl9__iwDBgv199MyC1fXeUhVdwx1K76laof1XpV8Yz2vbauwBkF7ctj0kga-5Ps4ALlURRMCl3fRfGHIPtqci-3X8TbDFYur2k1WbvHp7SFNaJ98FiwXaLDu6GLpbEGTo2KZtJPQoEx0QEVmr8ZpPCI8UE6XRYelkkKSpmc8gU7ahfndVrhQA&sig=Cg0ArKJSzJgEGHe89UTsEAE&fbs_aeid=%5Bgw_fbsaeid%5D&urlfix=1&rm_eid=%5Brm_exit_id%5D&adurl=https://www.frasershospitality.com/en/malaysia/johor/capri-by-fraser-johor-bahru/offers/?utm_source=DV360&utm_medium=cpm&utm_campaign=cfjboffer)![]()[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskWwFXvamPbJ9yxahpRcKixuI0DEZkjZosBD_xzNqXywwLkYciYN8lxqWMGnSIfkGKIeuwOZzh30p5RTb9L8GeJh2aBCKkobH5LGEZLGyFLaAvrnWQQnM5SjTtEuJtdV4-eCwQXC77GjVQd3on5WOR-dYqqI-RtYQKZbB7fh9OU_vErgiowsX5XQhu7HZcQgOO1_N6sKUD7LBslJJI_w3n_g9vrdtXLKvXLuTD1WalGgyhMYrRnNxp2EUKlx_r3UrnebgNJyyTrO8zU1mV9VakmXYCR88jfJt-9xOjHmt8wbg4zoIG_xneb26lLqHY4OIgCLnt1Gogckwqm_f33d5_RCpyjHt4VJsYD82UW6CXo6AL3UhEByPA_HCr-_8kJaKUG1Y6x4KVvLuqwRdHAdt7tyzaHI4lHDW1raqPf8ic-6axoZ16xzfOXzihj_yf0xw--2pdmOKs2Nd3_4FU6cY8SFKwBM2BOm3Q1w9s0FZ0hPOTjVf6Cai2Jk_RNGxqmaXYawPbWW5nvdLAOtGeTl_6yYx07rtprDLfXseAcHAOTIebTn1sLNhArrSQKzQOW5gZ48B8sVTECJ1lN3veGGSX5rB6c9v8G2FfCsYc7ikzy5HIldledDzHKkE1aPaWENkPMKbs2WVjpZ5QN5JFxvNscjgH3_d8VoxYeyfq1zFYufamVkFED0akm94V77nBA2qgNld1RihV9KuzBv2_wOciTMAcNGsCy1AbUWz4E4I1NRF22oEBHnwsyJaewuuJlpyoQxeRjaowLPKe8jv73kuQmLdey9MTCZ3UNmn5aT2__zReViQyKR8qwDJ4kVUAS9ntOMWwIJS_BVYYaGrL_78vVChKLxX4rjBkp4dFWP4Ft6dJXsoqpcK_mjeIoQqSqld5QxGA-_BFK7ALUs7AxRuih0o59d112nWmxy6LkJ7cOzgdHqKQoNbK4nGX5-U4Hlv-_P_MSJSrDq_TW8sJz_d1Yeb1iY24ZRaL3i2MFDFJZr1D6L6TY9qLA-22AbpY7XyVXp0Wm_LZ3FLGSejzjTINAVf3MOSDGN7hjPurXZO0DNODEF_5PjCP2Dvy58BRlUfzDvikIycRRbs5NmgI5BYeQHfJHxLJiY4sywFWSJqslQDivN_mXcQ-z4nH-IdUPBOgNSsbnmg7rlo5sS_8WQQAdA19NUVrpYSiIkTtK0y-Ylh-Ecu0OefjQiiDXxOhbueJn0NzktTW7JC17rLrmKhUTVuLJhcXuKU7XUclt723wyS9Mwm0AOfQPE5p4Zof3RN0YFNGxnoanZ-Vuay30qFw6ShRmZ2gt6tP2_MAjgJ8V7rJ09_p5DYFQv3MOkTLclfoTTOhJNaD0EibsXjKK7Ep7wL2woHONwxR-GLIVrxy8gG7ezhcNYBlEmYT9bmKYHJT5r7UOv2f6sQ9pxlAmC-eSG8BwNxkJQ1nKqj4W3Z6SRXnD1q2wvhfTJZlys4GdF_8lyVhbqN0vul90I6Zc4NYA6VhVjwAKy5ZCVakb7c-AmRi5MuKJsZImOuooc7x8Qy-hD9t-i9aU4571ISXzRaf2y8ejOX83Vl7I4SvtEbWZX4tHTEZbL9OhyahKDpdlyB8VWd-QTcMVAa4dC57N_etyPfyyBeBeErrCKfkpdQdVfkIBzF8H4aqNQsrXx-aMeAP0t_VfCpfR0dAtUMLBGD0o6cxoA1acPlG4e_UbbcCsIOmJVD168D5LzyIskShjJqYeTWsSOR6y_6bJgLgjC0V9jyLyGO-ilqbPvQBYoI7EwNPUJjxG1dWCNgRGM2F4iIUi909ztgfRuD8jkEnwegT2A3NTdt0obCW7fLEHu1oVmIgeeN_kn9U3YaaGLbg2-3_DLawUQhOaQXz56yTnzJgp9Fsn9YUm0C4X4SOgAgwX-uG_o12EDAexL1oj3Og3eT8pNEeg70Clwa6YCnttZB11og_2Pm45IPWw4PbKxeBzC76k08iytyH7HW-eEOWslG3tOS87FKMMkPyGlwHJZQcPbM4yZd0i5IgNxSpn5AAyNLoqJbNr_FUxrrghG3eH0-4Kyjdi8AcbnsKxJQeEN5QQSnH5uNQ-0liOlJe9cC5c49UqKnljJMk9jehB1n9APqCKQB6Tpwco8JZdX9JMnb69Lecf_Uos9CxtH9qiBtLppHuzwOEXa0Rw9TL0E9W8OdqvXFCdlCVtR2Rzap9WXgBKO2oLT_JheJkpks0enj3CzByWeSJC34CBQSZSwQ0xU-4LE0571nm0j41vNhQ9o3rhJsQ436he96E9_vmrjo7TO7B4StSUS5BKRmwuVnxZR238pCiRnS5UyEN7vcDcIZ9_AGoFougYC0JA275SQYazneqiYkQvTr_eodJ-Dwhk1SRbuXSSpaKVE7oABCpS2gSHRUORsAkFy1TwV3t_VXSJ37eCLf3FEcKU-uAIGm_nMow&opi=122715837)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaRPq-Gt1xkCzbvhjnFsCITB_JWInjoIA1SQwpaIqTUb_ugsJWZ12CDXDbg7LlRVc781olfHESUyTAFFfV0fYGo26zZ2Ow)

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