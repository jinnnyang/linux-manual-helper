---
title: "des_ofb64_encrypt(3): DES encryption - Linux man page"
source: "https://linux.die.net/man/3/des_ofb64_encrypt"
---

# des_ofb64_encrypt(3) - Linux man page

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

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&![](https://pagead2.googlesyndication.com/pagead/gen_204?id=xbid&dbm_b=AKAmf-DKDKJdBi4UIVq_wSeT17Xs3s2QPSfLG7N0nViXe6HMO9zgq9SNzEFx193ADeQdrwEhzj-dH1rlvUSLfKfFZQ9lgVJxEVFWfM7YVXSF-32z4hWakWU)[![](https://s0.2mdn.net/simgad/8283093395994134835)](https://adclick.g.doubleclick.net/pcs/click?xai=AKAOjst-Z7H8KmNV56U1RJ-XkmDMJVXtGb5r195H2xROXQfbkmitemKKhl13M7XzWlcbLQC8iSzCRPU7cZVO2WkotMCT5U6HIyy8hHj2r3mnPNWweY0TAr4rv2xr37HGpqGOqHRhZznF4CHnWz7b01jW37OZ560EYo9p1UWm8jOQsWo7ERdi6zldGgDLps-xNbP0Vcg_QKvydCvAvIh40oBqPv_GRqaaXKvX-KBuspTY609PYhk_psUBSVqVSOnF1G0AGBZtCeJDpbPO1BfjrnNPf_XoLFRgnh1k1oi95zaHtm0uQ9J9S4PmnOV7bFsXYWYK7zdrFfKX39qGl5xS-KNda_3r5dNtfFkzPWJ-vbFJQjAIDUwAVlrvKzOi3vn-qUup_hBhZdYPMxSLCXJTTSTKSC9SXz6xOfQ2PmyAu5RTCOvW-nuY5GDL00sJp6fWmNG9McMhplcQqhL8rrmlHNXTIf4W2lq__TrrmKjFVcanDp4hscDf-RcS-zbLe89jRfycL-kwpDzHYb7NnPxauXFHo4NqMdh_FI5o8RtjO9rykXG_9ZLM99dY9DhBIlIXQM4JXSQHLrfbs_9RU2cUT5FpGI8B1lv1jtQPZsO2tBmN9aAZH2dtDbRtjfKGSufql0qtj4fd4HUyrF4lC_LTNyL-tEF7GbWvO9d6U8N6Kxap3ukQaaVLKKwZtbdL-Au6zQhvvqtxg1QyrmbkYFhE3Os46ORUzKZF2E05DRah-1CHdozykS5r1omfKcrxj5Pv-4Pbrs2tbemCUJWc284KYNpy8z_p_q40-qdjDixnQXx4MJBeGijGu032MJ6mzgE9dWvkJaSN_KNwXDq8aLLN4Lgc6Pn6edBnOO_zXvXDtQPv-N6ul2hvRrWfvHiwtKQjLrhC28Nr9Hjw2WwtrZ66ue_iHsAp4FefF4UjCRprFDrtjWjRslHQpC1e1dYefDdxwUPDk5chR61Xkiypqd3i5yOb5FfRTLM194Yuil7OcaX7ZHT8Bfj8XeHU3RTZgZFrYgUIm4oHrCSidH4jp6xoX42J_8It8oE4v9GoJNTX4mmUE8YLg95tzGkyxLt76OP3ep0B2qvfD3jynBKIk-c6ImA_kKR5DwAvndd7t2cjN0R9fE-7Aeu7G6N776qaAykSLHhKdknM9fyV62GGQ9GnNL21e1KzI2zpoyWZO2xuTkWS8IDUhC3phjnRKW7dBEkW_6khIfXFrrZpDzvy31i368HRv2XCkEegmw_2Prwwu1BND4NnhhP1jyWy5QF2O13Ec7mdg6DRH2eDQSFSUuMlygz2tR72U3xTQ7xh18GQYcF3YX9mbn9lKXYjgaMuNS7t5FCh2rXqbsPh918irh-T45jOPMt1fC-WtIDP7Kw8DgNWJrzwz4dXUliG8qLJkd4ZNcothPE3shk2VJ70XSUP2S1S4d_MTbRuvPhPpM_L_sY6bzAWELCQscpwk37mTfB9BYFjtYTHUx890uSHow70ZvzOrJgTQqUOhh1-fcPQUUfKR47a9bwBiU_rgvunMtNb5NnWJUZwVCgAcQ6oRY_Z38XaWumd33mKiw4AAwoqdP61_reUbm3RnJ4wy-qKvBtdiOlrPKiCiq0QqbjiEA-AVw1EZbwoPnKZmLXbDXPQ2Y2hweALYXXY5EGNH_LY38p_5FZar6dFxyPpHns_fItCAx0lBBdCNV7cXTAtcT_HrXieZUzM0-GUG1Gn4qEbVK_iYpnMWhVsm_-yCLZ_lts21LWD_iLD8HxN_7v_Zq2HA-qqBa6rdjCFwC8_7sLewQEp5uKdgjYJ6hY_EBIzZScue2WXwmHWLaTvFsh6XUDk0RzQkRj3oSM3d3_nt3CycgdwOF0tMJuOiUOPvKbJo0I-R89f7C4e6Lxo1b1D-KFurFu5RdnT5_C-WlsldxbmEOn2j3PvJPjFmOdVuk51H7UH_kt-2DJShaZQMUdbrpg2Sf-S0MXN04hiDQ&sai=AMfl-YSnxFo1eE8VKT5AYSQhfC43bds2eh3M7WwcUaYrc5gjDAu-fmM1tFL1AvsN8xQ1e-bGpkt66bFapDR2cceLo0bhz7xVK_eRVGYj2FMLQMAT8J7k4NWMdi6DjXvdwNuJ1oc220AQJxkNNwDF7DyvjAnfMuQTt8GkRrvmMS_PJEkMDxPpsCkABm6WgvYa5FxrlgOcXtFa3DKoHk6DRQlQx4Ms5BL_SfKlp-yEKzErX_3SDYm-0BjXv5AQL3NzHFLwOBBp1Wdct-9sikcHVf2RdcF2-MakUgU-8ObOl5_0SVplNz3BiMav-DTsF_fpACHX-rbb8gy537NU6CaRi4UWuD8VSQpGtAN5L42cWzpjZSFQiUhhlnZNuKRWRVeZ8Jv5ZEsWeIzs4dWR_zd94AEGS99jq8lm9kx_Ako5t1B9CGxc_qLPCgSBMwyENcyaiNNA1utgiiL0GLIK8RSMpAUl-1iX4qJbsFr4deSY9Nl1uh6VLR0zJ5IZc36NeZcV2hPD3mqIGNYpCFBhQ9sMYtxyaxXYDRa7zdoCk9BoOQZEVEQh6d-veMAjld1J7X6H8-6Lz9tbXyFzcJUEZBLHEmcDPqrBN1bjSqt9lkf1obq3BI_VN9C7s1yyNqRtm4XJSstmd1ZwveRCYbfttlPDCZjMu4nVbJzI2_r0EtzhwSEiCSlI92ygjdJqWpSHfVM35GRv2SCRcnwqsh-OEC0BTzW6lTNvglmBtpZJpPwXQuArAjWIQ_UCe9WQ4xjzgOFSSwWjTqap8cwyEYqsSNaQYmvz0k1MCpR7O3QJuCDXe8Q_P0uKAgHC&sig=Cg0ArKJSzHDsNwyVqVseEAE&fbs_aeid=%5Bgw_fbsaeid%5D&urlfix=1&rm_eid=%5Brm_exit_id%5D&adurl=https://www.frasershospitality.com/en/malaysia/johor/capri-by-fraser-johor-bahru/offers/?utm_source=DV360&utm_medium=cpm&utm_campaign=cfjboffer)![]()[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskWiw8XmY897YxLzVGvPaH04xqgCXfprkEaVlpsnPhsZkqmGZAB0j0QPK_R7qk7m63DSnB4Vh2pSM-Ke5ABBMt8rWr77l4SvYx_2gdekcDcmvpI1SRZEdA4SJ4jiFfRNTlpw57yGBJ752QUdSuINnWxiadJxvBaKGW6NvYW8kMrYsM8Q3lctV8sW_7aZ-m9om-nNFt3iG9vzomCs6pb0iIDGL3mFHDSP0Ax2SJVdisDKN0KsyzEXCykRXbxPr4GLoyMYSRhIPRpv1YufbqkrmeIWchoX5huhNMzNa4NGUd1AFTWhYc-gOOZbpl09tR3Xhbl1qPC2tigPaSsC9GkxxSzBlY2xT3dlWId7KXIuMX7KHo7GkAriq__CpyR3y2RJ_CGWc0HbSh_I7FByNT4zj_g-RJM4mfZgJaR1Z_pFM2DbpICPb0CiG5RPxZs6AKMiJQ286tAVY6QmW_BZnSaCKBPPU1ErkieKBh2C5_spbcfH05gAA7zQTfhGo5iMXg2tGp8N3JEgfkp_Gws8OzIP9zGzmULw-_V8gdHgXIEBTGr6qISsC64GI8rVTA4yBJD--XE6nEZlwrlQh35lKR1-4ss4TB20wBL8TjOWpxncM1Ew_ybNhNhDbwGrl_AenYQo1eQSoPTylZ6EZqCiXWXspwfA5MG0cSdoQfCDNMkV3cGR0rLJe_D7Qk_MC0mVbtLdiaHheMWLk-IkZlcBvECMxPMW-Dg1XmN9q3odZZ6tyU0v0z3Rofy8NMEyxp3b08o0cDKGD5W0-SlPJiNHUaikdxG6x8A_mUeg5CLhJgyx5RI6VuH3mowhH8V_8osA15Qc2vOej3STm-vn1VwLBbF3wsA_G7ocVpR6J1TCsGW-Uv3gean17iZSR-Qch6XqTIsmJ7YTGT1FSAPzmqg2aaQtO8Zc3g2maAVbF6ZElAMLYV9bK_2-pDQ1cLVYLAc8Dwp1Rfl5RvhizY5SjWYMvs8xirKPTSznL2eX1JTqAwe5m0NNUOAKp5FlKbAey60pg9_8c3n3CH_C5-NKOWpS-JKlEmzab2WWv25QFQVp_YX7_V_wsm6yvcfx5qZ5mdxR_XOax1966IS0lipWj5kU6dBsUBuwDftAS-PMvV7hqyeTPcSyCp7ZjqI5w0Jd8RKSnqjt4q0eHIiEKzoNXYRtc4FGLI09qEf6Lg_kFyntKrjxHHFBiV_6YbvCwFDyuet6_3zUkhHmyBYl9LBMGcPk0voi7tzojjrUOqllYKxVEiXrIlMxao6zIwMq5TKi4RobL4BoI2vSvyHZnxJLJH2uJwDanr_idfyme0hYb-gryed4cnMoCCxgKvypBovOoe_pyAHOcaNsdpWrH07LQi3tQphVh-ANAf7ZxLIPIUL5bY8jldrEEI1H_FQWdQ08Yy-5G-Bv_46MYRZRycNGuGJ7hEKo6CK9F8kPy388VpJJMcknFtOqGjp4L8NYbKAGJqcV85cdFaAx3yA3AJrIesGEATOJoqEpbX_47CNv-Fs3BAehZicsqe20KEnnqU3wkRxynnHbvaar1gUXfrmPBZ5c78cH51VhBiThrK0yZ87RhyjVGqaWARJlLZQjajyScaI64AcZDp0UoxdTmIAE7n0uTuyxgzxT4gmJNXasKkScKDOQMjAhHrBUKBGhj6AjP3lQxqGdcb8V_9QZCrALL9IrMMXfEx3RRgnOjOXGcb_CRlo4L7tqwyUbz_tRihYv7ZSuy8I4744_gJK-DI2d5mN2hjv8CjjN_Y1eXAxxFheB_tvyh2CcIjdXjd1VTfM1mX7edDK_i0b69DKDV5mIYfTtbH_Pxmx0JTf7gZSxxIl8k-EHfsqmCFM3xkJ-yydAkYlN5YtI13_KLEXmZk57VFWJ3Jgq7ixDSuTb-MVcx_pb0RPeJvYiL-ZkFbj1ge1RCdJpx9a67XPZXpgpdFSknzZZ0CbQFxxsfHjLyFcc4wRYeeENPA6CtffPwOHYZ852ZoSJ-dBDHqeE_g6DCvhsdmKZGbwCpixzzfIqTNeW0pcBdgjGIWwclzlkBdcmsF18v3Ft8KHtyJUqV186p3u46ofsS9rXUY5sO6Lkgy4tTl87HC0_HAX2yTiPFBfWPqIlDAIBjscba_Ro4gCK7XIevnqyg2hJSHBR7sOXBY6ZZOt2pf3P30EB3O7Nwwzftw0hwcOdGfPireS24o7L5W78XGG1p1TZJmu9wrDfAiOrtG3cRqz7vhJCTUXZpSDBYplCXKQBRe8tJp7fUqx_2gaxp2Pgup4U-sk0xld96TghhkXCt8VKCNCZFCLgW5fPBjZSyBSjxzNKfS68czG2oiSe1b5wD8zXEqe7sD6H6833gMkN8wgFY8vsqkEUgyCzO4146Kr_Zw7DZIBRlGlCXMIsTPTOKTt9Zvbk9SCkXQspB1-QKqths1Q12HCZlTgHd-JFh6P0v28qO396I7dfHFSuLWPqz-OpVX--zxJqHEnhILm-fyrHnSOxiDwzz_y82-8HanMRI2tL&opi=122715837)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaQOrWwTdQF22Xr_vpZebhBOgvKcsiPp6bfpSxoKo5D-MHl02jmbL7RlKk7sHdQ1-MRu6BLfVnTiPSEcfsyaLcBvA9jv2g)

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