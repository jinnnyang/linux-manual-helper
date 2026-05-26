---
title: "getspnam(3): shadow password file entry - Linux man page"
source: "https://linux.die.net/man/3/getspnam"
---

# getspnam(3) - Linux man page

## Name

getspnam, getspnam_r, getspent, getspent_r, setspent, endspent, fgetspent, fgetspent_r, sgetspent, sgetspent_r, putspent, lckpwdf, ulckpwdf - get shadow password file entry

## Synopsis

```
/* General shadow password file API */
 #include <shadow.h>

struct spwd *getspnam(const char *  name  );

struct spwd *getspent(void);

void setspent(void);

void endspent(void);

struct spwd *fgetspent(FILE *  fp  );

struct spwd *sgetspent(const char *  s  );

int putspent(struct spwd *  p  , FILE *  fp  );

int lckpwdf(void);

int ulckpwdf(void);

 /* GNU extension */
 #include <shadow.h>

int getspent_r(struct spwd *  spbuf  ,
        char *  buf  , size_t   buflen  , struct spwd **  spbufp  );

int getspnam_r(const char *  name  , struct spwd *  spbuf  ,
        char *  buf  , size_t   buflen  , struct spwd **  spbufp  );

int fgetspent_r(FILE *  fp  , struct spwd *  spbuf  ,
        char *  buf  , size_t   buflen  , struct spwd **  spbufp  );

int sgetspent_r(const char *  s  , struct spwd *  spbuf  ,
        char *  buf  , size_t   buflen  , struct spwd **  spbufp  );
```

Feature Test Macro Requirements for glibc (see **[feature_test_macros](https://linux.die.net/man/7/feature_test_macros)** (7)):

**getspent_r** (), **getspnam_r** (), **fgetspent_r** (), **sgetspent_r** ():
: _BSD_SOURCE || _SVID_SOURCE

## Description

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&[](https://www.admaster.cc/privacy)[![Play for free in your browser !](https://imagesnep.admaster.cc/ML/213d8c387b79a8b0ea2637fc207cb6b8__scv1__622x368.webp)### Play for free in your browser !Guns of Glory: Lost Island](https://tracenep.admaster.cc/ju/ic?tn=2ce2e6e33746b4224011d22068a89c02&trackingid=89f2ecc6ee37c1d4275c44b592c4b4f8&acid=30919&data=dtZVl7K7g-vFQT7iyc6w8THh_C-0zsNBR7JbtnOkNa4PMDl5qZaQ6CnkE8c7Meu4Wwbg1IowV_ujdoYdOOG9DbUveUeQUD64EbSyFP0aCp__1wM8wjUnKDF6fgZlRXHEyFEyl7i_LK0vtpUy1J-Llgr3Nt293WrJJOZjIh6T380llKc9sCrPNmqrwx8eVfDU1GhSowTEDiKfu--43bATQO9wfpeJXK1e5m8YxugOfY8NIKRh0EFZlenBnCuwBGU-7O6Dx5ymLbBRD8ChYkNMkD-ySXd2tlt1Mu4BlO9pQv3VGOrcRNTa6bcxFQ9qjbGqsiDNybu8d2v4oVRtSqQj_XDPXGh7wzInvDl2ENkZuzH-RmsqQV2srAnfcx1G8iCmhfAnAmI9_dEczuhnTHrmlrjb4un1sh0VQAJHGZJCm-svpKviY4jiZ6XdPdo8TB4ueQ-qoUr6emPzAq7-A316gbmzMz7h4mJziICJABbCX_lX8HXTRmEGNEjJbIH-3Zj_bUEs5_bUB-e0SPbcvVd1mwig_obpuio-TwJREid_xmE2sr_KjgWCcWIwNskQqf9g5Jx1wXaoC0VWS_v-zz4V2DZL7Np1Rd3kK5NN7jwer316mq3Nv0mA3eG_YYnehu8HMxPaeu5ozX_HD8ji6PedMo1NuUahukOWQBIbikZztC2lQgwFGJPiSJVR68t-cLieKj6McRKF-N4Sf9zj5KEzc0hQC9-ePIT2NOfWF68QTjVJwEzOd06XEeIh7IUvzAN7KckDz0MJKF4pIpA2iFcMehnZ-OhrIwYHw8Oxh2-yTIqJeDHBpWrRdUAM2yPy0Dv6iYZR1iAzN4nY3OLvJxfCehRXcpTyXYH7QrhY798qLWTkzUghdjZdUQZqcIPcgAoMweD3NQTRZYPdvw2Mz0kO319uW5nv_0RGCTlncFmu6Yzn7kgnpaRCDH7k4MKqujazgkfBauMDjVwZ5nPE_PveOKqL0al1EaO9tFHetKmRbq87R87jSfgPMNPmR1zl9Eriuws0VMx0P0aULXMhZ614a9fftdhFnlH3U9kfpYkmhfUURxJ_bXS-eAz_Vss4d0Z53m8upXn7tStrjJDeTF9LY-vN3QVESCacO5bwdRJhlQc9urPcak5g3OfklsCRFcl_HqR0mx6LpuF7bNNXhAnTsmJFBvQSfUq2gMSUXAqYO43P-Bl8DMHM0SnW_ULovYMZwiiwLXkkqEfaW5Yn1c-M3CM9ssZc5sfAkER2cQKLS2OJXtywuJjQfSPmrPtQjEu11s_IPdXkFXub0QxMJuOartaJAxAXFyqnyCPwgKMk2rkle-CtpgpLEkAZBvPUdg36-anjZW5lSxBMklKJGVzOL7Km3roxa3DzsWdQlGlBdh1zXIH1g0smN0DDbqjn_bUo8-5rNyTt9bdSIC3F2ovPfG33wFjFbDlK8gCcNF-2uyaHsmd5wvKFgyIxgH2AK2KSFCrCuzjYUfXtB_62YVvEy9mdXXrp1CtErnWWQNBmcR5H1jgXUAx54vMUk8jw_CneYZjldJMqTRFsT0ew3CUuheHdA2VDvwxVcXzK4W09XMjcNwauNF7qSoVTZ45Dbyv1h2Dqmn4I1JoXlcV7edZDBkNrC93L2fs-npglXDFWrz--PIFsioNWrVfFOVki9EPKN3kvPHK3OYDez4Er9-5zatIrgnOwDlF6Lh6PM_BMc1oaugp6Zkxepv6lnLDjVkz44sFuzeYk2z__CoX2E5fsjSYYi_CxOjNIQ8YzcqmYtpj1yHV0crVvMsIDkIyCPlOUKEyTDIUtmK8W8QjTPMQ8NOi9ikBtWUQk476xDLcazsUHxJmmgfucKaqwmVYWJrG53ugqSVH_kosNwPzw2-ffz86BdNBNTHIpJsTQZoM7o-ZmMAA4uJ-F_PHidiiM4Uqz_a3Hgva5ZMtSqZHDPa5HMzHBj70dt3CZkNSCyPjbF8n4qXTd6ztz10iZ83V69LnRkRKBUXqaKu8k961fzhELBcNheZF6Amv1VA8JnLOB_JxNkUQYNz4HRoAwCoxAhhYBuYrFOTeye3EbT4z5k6CUyJ4jDJaSHkY5gnxHZ02cZrs-nDk6FZW0b4sdo3usvPCpI9DTX-u6L83Kj07XvrXdpumC5GWT8Z9brVu10xyUjnTBhUQWHl49NI4AxKpGXyHXZ49GOpfLn-d5Y9Q8xCkz__m5slmLgjKdEscnzxvSjVkllnMu8Xuq01mHFo4S8EOEgepUGmmW6lgRzoPwRCSgXA&uid=mid_8e06cf384139d489573696f2271e8eca&mguid=&ap=0.016737&tid=82&gprice=1FyWeRIwgaMCQO8C5c9lDW5je4gKDU8iYGYwUAxEL3A&campaignid=4946448&google_click_url=https://adclick.g.doubleclick.net/aclk%3Fsa%3DL%26ai%3DCMs4aYX4CarO2EufnodAPl8r16A2ltoSEe8z8yrWgE8CNtwEQASCHifUBYMkGyAEJqAMByAMCqgTUAU_QdwQfc7XwfhuaZohYVfEqgEsqzYyYDZdf5SGnPTstNm8l0r2dJb0OJIQ-hJrQFmvXMItbQzNpWySFdeavq59I0yxF5XS175zWj0puDLn9_P4VbvI4JtRdigc6INivqTQZfr1nqb3ryJ8neIamhPZodN3ToFde_x4DzIrxzqk-XleM3IBdSFNuJ_PNg9fv1rBKgHUttTHIBkljQY58xUNWVnS7j1mDyRFpBHUa3NGlBgK1ddZ0gnqIEMiXej-cjuTKs0jBJAm-WhCwZEy_98dhNu_YgAac6Z_i3MeigzSgBiGoB5PYsQKoB5TYsQKoB5XYsQKoB6a-G6gHltgbqAeqm7ECqAf_nrECqAffn7ECqAetvrECqAe_07EC2AcA0gguCIBhEAEyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDkBBIvf3BOljvw6DnyLKUA_oLAggBgAwBqg0CVVPqDRMI-_Og58iylAMV53MIBB0XZR3diA4J0BUBgBcBshcQGAwqCjE4NjI3Nzk2NDJQAaoYFwkcL90kBgDJQBIKMTg2Mjc3OTY0MhgB%26num%3D1%26sig%3DAOD64_0lclJ-zP3G-CJxyJ18s4fhqEdoqg%26client%3Dca-pub-5823754184406795%26adurl%3D)![](https://tracenep.admaster.cc/ju/ic?tn=2ce2e6e33746b4224011d22068a89c02&trackingid=89f2ecc6ee37c1d4275c44b592c4b4f8&acid=30919&data=n1etejqHGWcRMiL2gB1aOojgRuvrnYXzBxnP_vbCqGmUy79Okn1kEh32BRo9KCquIGl_-VgGjCsCz87UaYPsU7_ji8KDNB-L6H4O6ZK5Vncw0mgYraW5gNVW7Ljiqfh2Tgp_DLYooZ-18rVc4UjzltNTxXedhpukKslLsbd01aRCH0MclEeb5-_yL9HjUAbuMxCuSXfJn-2YouiAm5So8guijQi44I0hUaktmjA7Wm9_I-VIMEFeAzWOJlbpxT7NdFV8dMjeBmnaTY1sZ5fDHTqRNQTEqpAVukPEAvnLRFc7laG6NvpvNMy261woWcsk4gj9yDgo-paE7qPvrptF9nadaMMMfICuBFW_XdhdtYG59k4PEypFIO0esE7P7NBgtPsPj-GSfxVllf7h9wbY3JIApvc0eOgXxUmKF_QXX_P3-JyUMT1fHiiQObJDLCEsNOB2_wVhTbP2sZF8OEkxIuk4ek4oMXlE8MAFTihLqGAazXoYGzySS8Gwn7tpaFpjr3gCBGHaSTy8I-0eXAeYU8ozmDdQEG1fa5bnxz-n_TBKXTTMLzx2_-GR13WvWkzGTMimNYHUZh94d9mIrzqI4rEMZavey-517xXLPXGXnBew0_S_yjv1Trq1Ct3fW1vzkIpg_S-otnrqaU98jcWjF3ZHIL5J8B-eor05UziFmK7RE214b2WFXKs3pI2WJpYbw2Nb90y2n6EZcEjlNtJE7VS256iT3ryJ0Z365tP4No74ygEhDVI46HAjO5EB68TK7nh-igAx-3p8mSk_Sjb09elNRytARQlTwY22aHIZxsdPzBWB-Ic6hNwASBPobI9_P8f3fCSEhIaiP9W38vWqYzwhJ4EdRSKtPY3YDtGku3j72-sxXET4xa4VR1qfwA6knSrmsleHgSCPCM8L9d90QpDR1aP01fiHckAvoMOn9P6oDxum_roGLxwiuKTZ5fbOHK1GccDm-S3unfvkDvYEVsEQBzJSS8o7wMKXQR31v3x90bIHaeJJbVFPhn6472Z3eI7zAlhD1vijrZe4VsxSFECscoXb-jkmncgiEJOo4o_o1qRi1sESXonJNuHjNAx8n_pVt9lJss688ieoBV_t4XQlpa70MU4Noy_jG8ObzT4PiDoWdTcj3p2xIF3JAR1_iogAX2PW3MpdxBd86WoT0Kb9iE-wzsp7nvy83Yrw4TrwSI7y-WJw73EgvVu43rKYQ_7l8-eZVWYJNWafg_rGiWO30VDZAV7_x_E4vpolj0EaYa5Z5C8nCxOYkJW-FKpSkzL3Nvcj9YEmrnrqqCxjkGlsKeN8sLElS-KslV3TntFaHkc8lIF2s2Z780yVOCmXlNasA7mAkoCboXVZVowEJyA4JSVO0LxAd2kZVW7iqbCGlK4hckBTLzHiNhX1TsCXTyPjAIzoPMqvfdtdxubCZrruAqZbDzPyB_E3K4WQ7UxKhyQy7TK0O6bc9KPWHmmkLMPSFP4Zz6NRFsnRSexRW-zM4-CkrwOUCKwY3F6WA3kKX6rK20b69DRKdhQ04leeykbJPozXO3e5Paq0mjm3xeYLeYb5qkavGA9mNIGYP1mmy5lIBzWXosc5GvzArPts8MTADdxExCvSoPrEMgj7lnCEF9hVzrkBm8a4xrBVhBe9006aPIl9FqJ5VEb2gny2dsPd9p4_Q2TRSZedSWklnImGgozPlKxonBmVq-6D9QI2BnF9Eg88TIusD18kIXyzqdrTtPveUuNfF7bMmOEbiA&uid=mid_8e06cf384139d489573696f2271e8eca&mguid=&ap=0.016737&tid=82&c_sync=1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaRbx0tuRIbGbFXnewtcTdrIL5pLWD6J39tZwfl9oZqsvzHrKsMxbMUX85rPu1bzEsLc_ZM5okmDr188HDjTjowl6dQEEA)

Long ago it was considered safe to have encrypted passwords openly visible in the password file. When computers got faster and people got more security-conscious, this was no longer acceptable. Julianne Frances Haugh implemented the shadow password suite that keeps the encrypted passwords in the shadow password database (e.g., the local shadow password file */etc/shadow* , NIS, and LDAP), readable only by root.

The functions described below resemble those for the traditional password database (e.g., see **[getpwnam](https://linux.die.net/man/3/getpwnam)** (3) and **[getpwent](https://linux.die.net/man/3/getpwent)** (3)).

The **getspnam** () function returns a pointer to a structure containing the broken-out fields of the record in the shadow password database that matches the username *name* .

The **getspent** () function returns a pointer to the next entry in the shadow password database. The position in the input stream is initialized by **setspent** (). When done reading, the program may call **endspent** () so that resources can be deallocated.

The **fgetspent** () function is similar to **getspent** () but uses the supplied stream instead of the one implicitly opened by **setspent** ().

The **sgetspent** () function parses the supplied string *s* into a struct *spwd* .

The **putspent** () function writes the contents of the supplied struct *spwd *p* as a text line in the shadow password file format to the stream *fp* . String entries with value NULL and numerical entries with value -1 are written as an empty string.

The **lckpwdf** () function is intended to protect against multiple simultaneous accesses of the shadow password database. It tries to acquire a lock, and returns 0 on success, or -1 on failure (lock not obtained within 15 seconds). The **ulckpwdf** () function releases the lock again. Note that there is no protection against direct access of the shadow password file. Only programs that use **lckpwdf** () will notice the lock.

These were the functions that formed the original shadow API. They are widely available.

**Reentrant versions**

Analogous to the reentrant functions for the password database, glibc also has reentrant functions for the shadow password database. The **getspnam_r** () function is like **getspnam** () but stores the retrieved shadow password structure in the space pointed to by *spbuf* . This shadow password structure contains pointers to strings, and these strings are stored in the buffer *buf* of size *buflen* . A pointer to the result (in case of success) or NULL (in case no entry was found or an error occurred) is stored in **spbufp* .

The functions **getspent_r** (), **fgetspent_r** (), and **sgetspent_r** () are similarly analogous to their nonreentrant counterparts.

Some non-glibc systems also have functions with these names, often with different prototypes.

**Structure**

The shadow password structure is defined in *<[shadow.h](https://linux.die.net/include/shadow.h)>* as follows:
: 
  ```
  struct spwd {
      char *sp_namp;     /* Login name */
      char *sp_pwdp;     /* Encrypted password */
      long  sp_lstchg;   /* Date of last change
                            (measured in days since
                            1970-01-01 00:00:00 +0000 (UTC)) */
      long  sp_min;      /* Min # of days between changes */
      long  sp_max;      /* Max # of days between changes */
      long  sp_warn;     /* # of days before password expires
                            to warn user to change it */
      long  sp_inact;    /* # of days after password expires
                            until account is disabled */
      long  sp_expire;   /* Date when account expires
                            (measured in days since
                            1970-01-01 00:00:00 +0000 (UTC)) */
      unsigned long sp_flag;  /* Reserved */
  };
  ```

## Return Value

The functions that return a pointer return NULL if no more entries are available or if an error occurs during processing. The functions which have *int* as the return value return 0 for success and -1 for failure.

For the nonreentrant functions, the return value may point to static area, and may be overwritten by subsequent calls to these functions.

The reentrant functions return zero on success. In case of error, an error number is returned.

## Errors

**EACCES**

The caller does not have permission to access the shadow password file.

**ERANGE**

Supplied buffer is too small.

## Files

*/etc/shadow*

: local shadow password database file

*/etc/.pwd.lock*
: lock file

The include file *<[paths.h](https://linux.die.net/include/paths.h)>* defines the constant **_PATH_SHADOW** to the pathname of the shadow password file.

## Conforming To

The shadow password database and its associated API are not specified in POSIX.1-2001. However, many other systems provide a similar API.

## See Also

**[getgrnam](https://linux.die.net/man/3/getgrnam)** (3), **[getpwnam](https://linux.die.net/man/3/getpwnam)** (3), **[getpwnam_r](https://linux.die.net/man/3/getpwnam_r)** (3), **[shadow](https://linux.die.net/man/5/shadow)** (5)

## Referenced By

**[ckpasswd](https://linux.die.net/man/1/ckpasswd)** (1), **[ckpasswd](https://linux.die.net/man/8/ckpasswd)** (8), **[getent](https://linux.die.net/man/1/getent)** (1), **[nscd](https://linux.die.net/man/8/nscd)** (8), **[nsswitch.conf](https://linux.die.net/man/5/nsswitch.conf)** (5), **[saslauthd](https://linux.die.net/man/8/saslauthd)** (8) '9wuvb$&56533>!=|vqc)!273794&4*'76455ptpf/%72;27?45!=wu}a($160016>7&bgipf+!3=04170:%9aihwc)!7277?606'9wuvb$&03134576*>bgipf+!3=062650%9szqa*'7631??13$?ebkpb$&031031;5*>bgipf+!3=25>14;%9aihwc)!7253:043'9efotm(&2056474=&>`dopb/%!=nehu`/!361>5109&>rwvf+!3=37>00:%95u"]" data-creative-load-listener="">[](https://www.admaster.cc/privacy "ad")[Play for free in your browser !](https://tracenep.admaster.cc/ju/ic?tn=2ce2e6e33746b4224011d22068a89c02&trackingid=aed3c5a348b54921f98000cadbc9ee38&acid=30919&data=_xX3WYjPI24Tm-rrLfIFdfn1kCdMrow84GtJaQ81SvADNsm5MzA6hSIEZd7s3dEbKWGEYEBVgHG1zGoBPLRJe_fjjQB7iTujhHK_t2Ms39vR1YS0bGHpZCx-3J6HEeF4qgdv7FZnWYnz9KK4pThoq16GMiMGbfGFDOD-sEa6Ve5CP0nvEv2mR6Oajf4djqq-JFeDvhMqcqEb0wXUJ_Xy24Xw7fYPZndR5ATCBZPGqz_mjjZY_Ez6wgTkMmakUIw_vXDT14k6j9rohxBD1kZRiGBY94fr-e2cxHzKXhS5uJTYbYiPRpHawPZVFTKIJgF7b4hzKbTeNYe23zpJ75SZXx8refra0VA83MVWmVqdK0JneBSg9g45cmC4bJ3NdMj8vOqeSnBUJesRptypJfa6AtVqOi0-1Aw0p_9BKdsghNVCFsKJH1Ax3pKm-fPiBXrGofEh72G1hN_SNhk-LppR0xK6X2-IujNzaYj8BXh_-d871mniKqBd6p2Ghl1Ff3K77ewTviYwkDLXNOeTvHDflsZ6lzD9c89TH0ndeEEOhnY7iYYv4WPipyiLP-AuCFseOvThCUKW0DciESDcin_MBCe5p36E0gyFhUJfBDESAKnKzpdc6YNWNW6roCMq2jlC3Bq2JzjxM3Bq_7WpKkSFsKTnjXavFpc7l4Abw9_nKvcuIVeCrgwfN1bXlOlgOSMZBTjCwugOugQhKH3keDrjagL21MmGI_1YYi2nIKYgZRjh5lvlbAkh5FXL6IWDoSgtHUnGn4RqeA5TwO4FFWUAQbX6s3iDr3pz6DsLAsAb7CXholsQLpPzwjJq6jT5SgXxFXTu6H1risNro2QrdH6bPnGhQScWOpRyJRXos67qf72JltJUY8Wk6wkJN-TekF-enoxOPrx636awKebkWM7ehEhppqS1RQv8ZTEYGEsi1N8ValaEQtYcIdppGiClL2d_uvbdEXkgWtS0Ltc9dUCt56dXxQzKwFu7S2AMZVaKxDDmNNgssa7imbr55skityG0uxfPUVB-FB5XritBb4fL5exWsCeZv7rl8p15tbaRhfB8qSztcoTr5AEGBs1O1SkL4SWVSN-NSYvYMMWrltLCNDe6G2ZloLJci5FTvHOLk5mbg7gK4AZkMYiL-aNNAPd3rggXFFXxYa3JTMN27wevDIQ0DtNmczEoHzoP2SD6lvPLk4RGNBTTgP7DRhoOXm43hskhcwZ2ZwtqhKdvfCnqPkKufpqMlxHLkboX5j2YJCrFbHXlX8q94Aj29ncp7oZBTQKT8JqoFvfaBFOhTp-DKZmYsl4X7t591axYE-FPxAdL9StHDutqQMNmIu6vAW6HzKgi09pOMDirXtPesWDUQz4IJQFBnNWOmxSrZxsA4oWlkTjV5bMXBFWjlYYxRoiupSmIRMTSInNiYB69pomlbShZo_aCWvCQ14zkezpudnj8GrG2PoHBGgIvgr-MzNPtJ0RRU8rUmkkd1qc_K-bhOxpT1tPgP5QfNCe8IBKvTXEL5_7qnrA9rXEIj8SDjq69zzVf7pZ02llBMWAH1OqrKhkiH89rCkhnGTaNpwiNe8UV_kQtrABJuhP7pdv6YUuiEa_oGYxU46z33RqPfXKwQzKbIqJe0Cs68v5eIcxZwVhqQuWDVLZsE1tyYXRYbLA8bRh7CK5OMrS-VG1TAwc6i1zepqOgEJM5_rksrBKuseMrZfuuECeTatXCb-OV591a-2b9u3QPgQOdMKYbd5HqWy-UrwI1j56mbXaR_2kJCpwe-227osZHOJBj0gizLQytoEmN0alwkhkf4O26dYU6Lu2_mR9DaJ6LWNdpyvD52Rm2arLLAYeWL8l4rV_GuSPtrBNBBZOUKKE6I4ykdObso8-39bPjpWh13E8YY6yETq2_2w_tQuvxeN30opY9BSW4T8YxdkhbZw45ibdjUmrH6-qm8AgHUKAnJQHEvwDGDhSRvXJaBpwZVcRE8LuyebJP1nDH1s7UF-WzN0qJ9i1FhX0HKYUAdrQxdLt-NcjFjJi2QMc1CnC1-dRb9EIwS1aK60R-EOt5XObrhycE-wIPC4d30Q9Nea_ZuZMyApCBDhNoAFL0-eebNWgU7AICbFKeF1Ljmsim_olzkRqgDmMGyzJeEpmDb9sgr90Yqrp5_vHlwxj-QvoY2oO8h8VzJfiUk6_tX9sO1S8A92aEfxEO9Ll_AePovcTrwMLUY6AhS9yBnYeqASrcYBkSXsR9A7FSiUC0g2p2NnRBKdgKnCgDsg&uid=mid_8e06cf384139d489573696f2271e8eca&mguid=&ap=0.019099&tid=102&gprice=oukqwFT2GnyBXDLk8xIeib597BkfEQUgcg3ZexyVHCg&campaignid=4946448&google_click_url=https://adclick.g.doubleclick.net/aclk%3Fsa%3DL%26ai%3DCZRUPYX4CaruOE66vodAPw4DyuAmltoSEe8z8yrWgE8CNtwEQASCHifUBYMkGyAEJqAMByAMCqgTUAU_Q6Sza7NBrpUkNaxApMhP8iiVtC0vv_E7mZnDG6UUMpgFCte14Tln3JcRbecHLJROmBlOt1g1ywV65BraIwqOGEwOZsyQF0u-j-r8WZpxiG24DQiEffg-_Y0zIQutZGhdzd89yAi2oVfTmdoTQmpO_KuXjChqkOmNPCWffgS64IwODxB5VQZX9rMZZVyOGjVco_e4qoIsEmJj7qthmjsp-qJtpkjS6TItdGq5EZqyUmJzBOkOOLf_dS8MtR2kIwrv_Cxi9hnHDYIhV0mrWOWyuXe8pgAac6Z_i3MeigzSgBiGoB5PYsQKoB5TYsQKoB5XYsQKoB6a-G6gHltgbqAeqm7ECqAf_nrECqAffn7ECqAetvrECqAe_07EC2AcA0gguCIBhEAEyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDkBBIvf3BOljsqKHnyLKUA_oLAggBgAwBqg0CVVPqDRMI28qh58iylAMVrlcIBB1DgByXiA4J0BUBgBcBshcQGAwqCjkyNDY0NDU2NDRQAaoYFwnvp8ZLB7DNQBIKOTI0NjQ0NTY0NBgB%26num%3D1%26sig%3DAOD64_14hiyq80AGmC2VHQCO3XFBakhcYg%26client%3Dca-pub-5823754184406795%26adurl%3D "Play for free in your browser !")![](https://tracenep.admaster.cc/ju/ic?tn=2ce2e6e33746b4224011d22068a89c02&trackingid=aed3c5a348b54921f98000cadbc9ee38&acid=30919&data=6Vtiivyi2uPLlCSotfrXVmpl4g6V8aT5Rtaqthey_FqasaWbqaYfFUNGmyKXh4Dtp6GHL1dy0MNaLjaJmzwV2CnnfzNnm5e-S1ITtc45jm67YEBqcv4dlCdEr0Tc6dGjFT5ubwpRfVMP-8MRDa0j0OCDdE2GSCRxYBDOGTlnTqcWMEllGJDxYUKeesGJcT0sYXsuXwlieXVRlQPyL8o2udfmk7U4at_ee3v0uLLUZDSFZT03OTIGVDsFCSFQ7SIyBJ5pYXNq3acSyTjp_0PRhCJJkjFG4vz79nHklCtaT3weBC-m1hVXx6DnnQmSSjrvGgoJMgatqihC6CYLwgbJsrgWaGaMewmkSDob4ALLrv1EY_ktHrvyeif_Byf2u4bqPV_7nGdhbkMKXqzh__N1-Yq69HDJx2ZVygIc_h9-KWXeugwkTK8CtE5-V17ukoJHtNACBOZao1LsVtOhElBNbDe20UEKqJVGKii3I05MoRo3Sk4Q5f8onkUOv0QfqzgMTOXCuC1yXLQPO0YkXPK7rfvOC3HbKXgqbWSLJvJDba3HJKAan7mnGzvPKGFuKUYiLsSKKbf0bESCD2icGhyQ98d7vXJukPna49XrnG9TgP4b44zzBk4HES6KsLCllr1G2vS7bbZkysKaXVkcEqZn3MUeqzgo21g6u6HfipEI4mFQyXl7_IZ8-G25JvFf2brEYSjlPbObkPyJigOdnMR4u108ohTy2PrbHy8l0BEKcgG3-4wwRUYV4q1xDOp0UYJviN4Aj3GD7BXbd5-1je1XDD2Tpd6J7WMk0l1jqBPIV4TCvJtM-07ZvNwQHuEaX4OJYb3oIjVJ2q6cTzuYNR-cS4MVz7UFm52Swoxcfyob3TzcnaMk9pdxOtaYK4XpEAc-HmwhMRxBZ4GlVJIsry8ogNE-AsiTEVvwZ61Kn72vxICyQBEI5ZYAc-xHrVjRDg8os-L6QO_KTZvBYNPosNqcZDQ3jMBjZWMoPNug8KilyUrzuJnnIxgeeGjyFYg0BCJeGx1-FZZoXv1sI9xuCH9wur-Dx3A7ZROTsHC9WbhAXgf73o83hW8gvS1_XyDt82tRHYl2E17qaCP9Wvo0H88fhjK4BfuFVS8u5cEea8HR4Q7fCxZGwxgxhFwIzBX0XZ7o9wy4JfuaZpecxtKE6byYzqmIn6cO0Fz1oOIXJl5Ho5-ouaCwrjXvXYkdg4WHvCaZI8kZ9x2UAMKiRP1qrmgUHPdjITfy6z9RJTxAZolpxR8CtswNxqmDpQUL5CVFDR8XFObXIizPlyW_xluQfQbSa7muHo45PLlaJ1JYJXFL7nCwMWerYhSZeUyag10Xpp8XexXBDcS86DV1jep7rs9QAae0wdUtK2oT4lFN4IOy4R5oa5iusztdFXB4n21myMC6KKW_g6exuJtOwIxcDyqzxnY1Uu2DFSdZpbNWAwsmFz77Q-3pmgqDdQRbh7RkLa2a5PuLJK4TuqJEMfVgNZy-PtBbv-4U8dfVqEnIJ5IESsU4mSastP-euLnALGiUoEdhB6PI6FC6QAdAHYmCiF2zsP7_tRdS8mKyvpV4GSago4mWlMuxxT3Fl6cq4ScCREz9TUfyazM7p8kWxv1kVFG9PrLzWz7ZrTNKgfUkPgISo8Gekdw1aRN0fCA1jbcvW-okbokuRHfP3ADlSKxnxa29NSrHnS0bq9tVAr6VCLj3psASYmJ7gHwYAs2dZT0kQeXqtttNzQ-nwsyLoYVCrjTA8g&uid=mid_8e06cf384139d489573696f2271e8eca&mguid=&ap=0.019099&tid=102&c_sync=1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaQgm5SrMaxUSIoCbyfH3VsW_nDci9c8r98-1kaKzTgNbhUG0T8WVBSq86WriSUTQAtYwVehVX7-ZVtdIALAdAPpX85oGw)