---
title: "getspent_r(3): shadow password file entry - Linux man page"
source: "https://linux.die.net/man/3/getspent_r"
---

# getspent_r(3) - Linux man page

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

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&[](https://www.admaster.cc/privacy "ad")[This 12-Minute “Trick” Relieves Shoulder Pain For Good](https://tracenep.admaster.cc/ju/ic?tn=2ce2e6e33746b4224011d22068a89c02&trackingid=a53c7629cc7d64532cc794ead92918da&acid=35131&data=jPic9ipPCOafKtuk1cVvys-jutkrawn03M406ZMaPAY5VVEtcieFP4T_Eenv--nWOoryxjiRO_0Jt2a3dH7497UyNq6fv0WX4TqEERxzZtX4hF-aJ0KG9MDeZ9C0zKTPWsao-Qil-3zRKzGMaNuGL4NCt_iGxdVPFbyvp6ZX2xHvcfmX8_XZrSWIWtKUy5uUJOWJdFrKc-pBZcMmQZ6PNskSXtPwpl24kQGsHfVH6RaqNarepaigT4p6NHjauiMZ_SFhm0UzIrgCdcaCnv9yHTfP6bKdTQICcT5ES7skJLBDSmnwgYHZyDuMvw45_UIA627E2d25iY7NQIIwM0SIo0dMd77KIuvDGkbRe9nz2PFV-thAkgFpZ3I4B77qWoxebh0LIL6_zwFvtmS1PsTOL_6UmlSc2Fv0RQCvpXigOEu39S9qf22ckkmPn4GqfvYLiA6swFpKwH5AilqZlCLS3RwT2gXXl0RtM1qaNi3DFqqFdh2tMRAljYNEi17wjn5FbQKfJRKTnpT4nsw_hL_kuWm0YP7hCpF_AFOSE_Amy2ZWvrBqI1ggjod-DQhug9OBvAvy_U_ye5-Sek0hSWfoRsVuj3ImJVbxUdkkjoRmzO9bcu1uQFUyCKAqOSJINUPR8iLSzkEaJQWrGn9GsCNdtoKqUhoh7Hz5ItbHSTH6MVXKys3JCRQg8gm86IcsTeI2WWI6PLqmvNlazVm4UNbV9AtdgE7Aq3fXSETAzBX5uDtwJh965_QhYAl3yi1lHjOo_fSQ9wm-lD90AJ_khC77BqvsJbzNWSYNebiSXcUjvlupIwn-7R4KQBQfaBJxIiXI6YbBMdi0XvDRphtyHddsCviDI5QlpaNC7IBkuV_j8IL8QoSc3w7Ifip4YLtrAUC_XixZKxJgMmG0Ed7A_KYR-Ts3gcD788jAu-PXgLQVkif4NvIyOCxhG-1JIsgwVvAO5MkOrIZykU9XDDcawz1ATpL0EWwu9LhlCSA1dBQJ9DTNdzSc3qzgdsUZB04ByuUecZc5M0O-Mv1k3ZUZ-zrqnqEuBzrlsOUhexkaOmmoHrVGN1zOqMLB05EhzAmNha0gGvs3k7scALhQGbaVKRkEOsKL3a34Ne9LR6vfFNcqpI7CANYyE_3SA10VNWt8ywr6qEHq7mkPkE3rp07KNkNOq5vQarC9Xbl49oNsxbgsm68msiVJlIKuge57jbQ_k76UYjuGYhk17Z0d13ssnUxj_TtmwQE9kz9Z40xAaJzYlOurpRG-p6XdJZsfXomk3ODAcCvfXyR-8WAeOKMYxilYeqRUgW2MVN2XJh5ZqbaSke-sxXTkjJ05au6WtyB5GKtQAHVqoMpabLlG7oTYgdwNQx8Syk0sHAumKRhnUm2ElNSBfvrGulfRGVieTsF1jTBvIP-0bjVtv7xD3Gc3Wt4f4ozobcYDBfL7hKuCoD45i2_UPra1lcuEPGO7x7zUoA5cEq6WoRp13Das557mTZKwpVcZMWXNuhu_3M1QbYZA3JV0CGIWwu2AlrwlEFL_DWcOeikfJy5McVxfB0gpBQb_YCzW9BQKVhnx6x26IhDV9sZSmF9PG-hWIWSgGGe0wfrHoRYCaBrxPPsfA3G_XrCRa-PezQZudcWktWuXM6bg2n4YdQXihYcABqogJ2l1tBmLs3LhbNZM__t4Xrr361ktPrI9pnJWmrociVx65y5VnYOLsyH854Hgq2CM5R8Dj2JKEcExr5YWeuip7rpZyeL1xCecaK4tnuNIwGLXk5k4KkJ5w36KcAYu-LPzVZexHcakBmaBGEBx_ZWTxNKsakks9eTzbyKcgKLew0epph86ASYCYiiWjLG47vhUE3-nw3uSscVQMvgp3AbHRr-HgU9kk08oT73rndnOBEKt5voeGwdvB7hpUowYE0siRI42exFL_ZvyK4St_Hg6aWX3c9LwGSbDojeislNJ8zPVgCD1KJF5ONlntRxK2eq_fsj8DQrLA-c4qyFVf4GzHnKWVs-ClmLnuvI_myDxsCHUOpk4J7ZfY25ynMGuG_tmccNBY7Za6I7gJWvZ1wnONTDk7v9lpsb5XPVjieyVEH9SVMhBAB_4CIOKqEXkmF0fWfmxTwp_YDXwKYmwu0m1MMmnuwxechsxZqSeLn07F4Apbo7Z8vnw86aLHpa-MHHwSj5Q9VBHxQSHIIEbh9JezBEa7AslwWUWrSSM8gOVUAUkdT7izFrY1EhEGKumU7dG1Lr6lCfnum8VUQWOZvK8Nmam4rgmXw&uid=mid_8e06cf384139d489573696f2271e8eca&mguid=&ap=0.019644&tid=102&gprice=eJC1kMTK7Eyc-sT4gLKi2rIpTCesdEOM4YoeM6JV4Ns&campaignid=4849826&google_click_url=https://adclick.g.doubleclick.net/aclk%3Fsa%3DL%26ai%3DCz3YXXn4CarW-I7zWodAPo8SIwAmltoSEe8z8yrWgE8CNtwEQASCHifUBYMkGyAEJqAMByAMCqgSGAk_QDRK4Y_XrPQOqQY7WfzoepIcxPuPSkEz22NNaVAv1jExfdoQKMZLs4pTDQibf-TXwQhcOQYbcBye9BHkOyMBZk8SNo2VUzJpIlQUkv9UK4n-0QSr03bRtUCPgGMX_Ynd5AF_KxEKTm2eBGzntRb9iyGxMBaz5GznoUBHJK0pEq0UXsab-ZOKNJ8B6RiZnH_yUNyF8qHF7slt021JBq06IaMYoBfiFxzhd41EG4rX_6_-U6BHgyR7ehvaSDJ-cJ_cHseUNLkQLbh4zS3sSx54-Sk0oVbGDOHl62_KkfzaV_tLLi7zDFAPIW2alXgDD9T7AWPJi4xcKDy8rUsrfUgL3M9uKzK-ABtTqmpKQze2Z3QGgBiGoB5PYsQKoB5TYsQKoB5XYsQKoB6a-G6gHltgbqAeqm7ECqAf_nrECqAffn7ECqAetvrECqAe_07EC2AcA0gguCIBhEAEyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDkBBIvf3BOliNx_rlyLKUA_oLAggBgAwBqg0CVVPqDRMIqO365ciylAMVPGsIBB0jIgKYiA4J0BUBgBcBshcQGAwqCjkyNDY0NDU2NDRQAaoYFwnvp8ZLB7DNQBIKOTI0NjQ0NTY0NBgB%26num%3D1%26sig%3DAOD64_2waQGYcLll1a2uKaHo-wqDhxqaMA%26client%3Dca-pub-5823754184406795%26adurl%3D "This 12-Minute “Trick” Relieves Shoulder Pain For Good")![](https://tracenep.admaster.cc/ju/ic?tn=2ce2e6e33746b4224011d22068a89c02&trackingid=a53c7629cc7d64532cc794ead92918da&acid=35131&data=AqISyGq8OizIcIFtzXxuy96XNSzcgE3vH8i4y4a9_5dAdr_tce7cHDwd0IQevbtm2tnoranZriuK-Xb9wAXVBzF1cNt0xeWJM9b1gONUv-j69psioz2uE-G1CzNT5XwApNWcokE7etczwx8m7P5Xsr03iRK8KVV2bPLNxwZlAtExAHf6P8Ja6E7a_n1aZzhtFW7xTyBljZneUVJEB7LRliXY9_UnZsgnf3gBBJSnH1MiSD_dgJzLmWpSPSiHJ8dff9T1YqURapop7gy_Skq8hWaCTlBdVi7xkODt2Pp7N2iBRCw23Jxpg6K8yUny2nVXZH2FSKFCX9Cm20GQsHFTvp3A3bWPSywKshXzOvPpEtn4loqPgbFPj8jUXsy_TST8vMcrvWcuSd3QKAJwrrDorrWkGokt-M1VgL55vgmP3SYP6QaUpnMBji_r55DGqmriz5oxYDVyag7mAglg8UxV12AI-mEkyf60Hw0KRsOOYlBVwa1ZiSDqvIgQICRNbqthgjnx5HZxx5R02ASOjVxLwu7qX5o5Lub_IijCsx8u3j14NMXUH-GAngL8CdZHwFig7gLGJUHqfmXsXE5q4ZGy9HFnF2UkYku0PblHoAaF7q2xa54H6MKyPbrWMFmiujtOixlVNiVKBy8vn2sm3MGV4jH1FQf-K6aBw-G3vpZ7_68zNR9-yoJsJLyI3ogmRo1z243x_tSp2_h1siWSfpLbEo3gE35cf3f42iVXX0K3aJL3RQtb58iwCht3YyyDifWP9ZCEyvo3uL9E0BEww6MNX5bdWHhWepyF75zcdY-QL2GKlpj0BW48SixTKLCgCA8qcVLpyqiclxrHgXTpGL3jjxPbHdzb49kVOFkZFUmXXVZqojDTeum936XuT710oh7Tkd-YBXk9BwUjYUCzCnA8zZbOrjd9BWDfEKJtAlFvK54hiR9JDWrB-FuOcNlIsl_YEUcuoJcVl1lem8tnvIkNIk8WSOvBrIZRzQLJBZhr4FO2bfNnTr-ORPPi_ycPRgT7cy5gj4TA9wTeW40GZh51P6W2Wsz2vXes-uUrXsyRbNNt7EXBJOOfD-L5FCX6PwvtEp7-XNYQH3Oa5ZtHnw1WYh3_7bbhezBVOzjsXhq-STh2g6L5N1xJ9YAhd0DTwuiQjyswarlUjxtnrJpDv8yR6l0urSyT_sh2Wyorp5M0F2A4IW8SQ03kZno6ODuOgfn0cBEv3QDh28pEk5phg_HFndr5cn-JidZ865okBj2j5o04HuNpUJHzROsfixpt3uQ5sh_I1YD7gKlLrbyNmg1T7OqWETWvY5mGBEj_AAEuZLDLwmXfep9PtV0rJme-On3HN7guYpHxAFvAf0C41kFA6pStLMQCWkjle97qLS6DGEeFO-tE64tz6akKyjH545q0b-lSwTlfdRjazrffSqRanwxhhtBV-rPX80ZI7eAGLni0ImnLA-WPd-6p9JSmMh9aMK3MsaPMPVjRPTUNEfFm5VaL4obSjxZjncdlgXTdFO2V9FemMy-poW7b46_jHmvyviH0Ph2XTU1vHd6VMdU8FFyTFwG3yj8mxTaBL09SKali3m3MSJrOa4Npp6i-jg2SnPS1EKUVEPlJdt56xid4OVSKEYCYF7Gl6El-P853FZbgONryxsxB21q_mpdv2ugj1udoYEC_aJAcT00TrOAQPzop9pYZ57ZMttlSG7cJUCj3kEfyHslIP5DOTdyWbxs7ji8nVqGzwuWMbkhFahPjCw&uid=mid_8e06cf384139d489573696f2271e8eca&mguid=&ap=0.019644&tid=102&c_sync=1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaQxtJWfSBTJluRrnIaTNenoWgg0sVsIZspfhq6FRWKb6zO194uKZGeSJrZubDW9cP383wZrWM93rTBbtZsttcSEGmPzXg)