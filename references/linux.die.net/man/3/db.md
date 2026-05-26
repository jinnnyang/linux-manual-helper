---
title: "db(3): database access methods - Linux man page"
source: "https://linux.die.net/man/3/db"
---

# db(3) - Linux man page

## Name

dbopen - database access methods

## Synopsis

```
#include <sys/types.h>
#include <limits.h>
#include <db.h>
#include <fcntl.h>

DB *dbopen(const char *  file  , int   flags  , int   mode  , DBTYPE   type  ,
           const void *  openinfo  );
```

## Description

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&![](https://pagead2.googlesyndication.com/pagead/gen_204?id=xbid&dbm_b=AKAmf-C2_BlfOIyaO2VF7y8Zfo7rdC6FBtzP6G__DCfq0bQouR0_5tdIGb8-bW0YqanWmYTZj8XoK8ScOTYwtBoohqNKjwQVu2GH9XvaOpKUEXwS8gXP9ps)[![Advertisement](https://s0.2mdn.net/simgad/3186243243671837807)](https://ad.doubleclick.net/pcs/click?xai=AKAOjstupSo0Nwx-t33Ta6GU-Qsgxm6Ivwv1TiRjQY2GyRYXMxdXKilPdrzl4qeS4xiuaT_gEhofi4_PXDh3kvch-ezDJUTbT2StDu3aLV_-6ZhOS-MC30mEwXB9yPPXktiOgVYt08j0P3uDh-SUu44CobgrNBemwyiqJs0NzvFjLVNrryZboIyKHS0xPIN8_nyV1T2ATcjr9qZJKdaZc9eJHlieK15rZJ5LFp_6OC8rz5Qp3IieLsFMqcPX1WLjGXeXT6-7ZvgWKRxw2WR4ndow4fAApVX_SwAxcydbNRyNgJwv3IFdaNlL7gOjOJGTwt5UKqpapaGxDhTTTl8jIWq39N1pR2NcH2j5rpAHW0iskijjWtG3sU_2NAFKA8Mi1sa_QF66aA6wZekTFBu-l4GzlNRq1AxSz_6AUwndJXK5xt2svim7S4Hhyn2ENILYc0WPkz1OGg4u7OcZrxeRZdbDhwcvRSmtqfoLxLyjtVYBAnUHaDL_-mxCIhKB7NOSV4eZkF6VPNXJNjNzooV_BB2lMsRdpkzW9n5DzLwVu5PKCVrKnlqbYpJEKZxQlKv8907jd5vQ6vyZpFnABdM5-NoTrOn0_loBtAQxSbQtRXqmq5pI4iOHLD9WYi7ctGovQcTznvA5S4aYjRpOkDWXR9GRjVaoIsC8baQKpPWIjpM-qC7mXwsik80AwuGFcQxboz3G8WalMFVpK5oMNp8-4keG-opVp0OS_fsHeyjmxH1T9IgCL5Xa0Gf8oNXNmZJAvWRVPDZgn-mu5sCVVtCymSIeNkZxbEmFiSkj52CiGJg3Rt4flkeNJArZIZnzy63SN-Akx-br6ge6tEahcfeuEDwugcsJw3GbzIDJymWGRFdtx5wTd5ZbCVTkf9sPjneZR1f1xOwwzTexN1qBPPjU1zaFfRakYvG0VnTymmS83KFKiq3lwx19eReGQe2WNBXTcI3W-TKZGvkSrB6fKpFg2EIla3d2vGou-LHZz5tSqn1N1wyYEnf8rWlaFnS5DphKUsl8QU7sO04cKpcxrvmlACUQerQvwFNz-t_pqPDI1cM61sX75etPaOHBLEjhWzjbK_-ZbydQw_gXm-OPeJVcxIRSm5IzBtNNdT4NcEzFOQCbaTQLhE_CDSCuGfh7bCjcZ18fN5oC1KXFw53sDy-78UzdSRQAgY-Be9jUSRSC6oNdq-wBZ6GsIJ1Wy_Iy71rmcp1ri9_7AL8ITLR_bc53NXn800cHPjWQd11g-jyebDXufzWgbzVHnVzbWE5EsniH8UJA3XGXkk9JmBoB8kNSgQt9DKSQvPJa28wfy6yHBCgenLdS_lRIC8bu0X78_LUhgkP6_Xt_efbGxDy5EvqLrX9sz0KPWa_camfY-H6fdZwu-cVXDRyBgmOgk7Yiv7jQslXFW4p_2kyoVJRDSbzlssJ1JUz9OE8guybqDPNArLB8qBWJnRraqUFarg4BKYBgZsjXESB0gZJbVznHf6ZH9WNS7rMl6ZZIfOAIXdPZR8NvsYSpo1LU14FrHKSd_ice6hp1tap3x5xSGPhYVx4C3x1c8UdBVNln9w_eLIDpPnb8palUFYjTGdaUYyaq1UmfrTUaLOdeiiH3viq4IiHMzO60y3dAU6Neme8&sai=AMfl-YRyJuMOTJlTeXy9MxA_6gp_VFF7UrrvNlMm86M9SDQvWYeYoxEW8_5W4KPkNyxSUfpW0LvA4RRw6JGi6yI2_SYF-4DOa2KQ7V5yZ3S_sUUp-XEQ8eWlhlFmA_rvMgD43r8N3_JRL5vSITuHAH98BXzWZ6hsdla7Li7BL80r6XzcQ3tNFmPjhkiIKV235ZugscRknhKutErNut99GpK1egUoQeBn2DqpP3Pxr9PfzZ6udhDB5C7MttTdFIkfgQpLnwNeAH5kuPvV1janupHqN87pUem_LKjMVJV192YzErU4yrjm5h9HLjoYXO_1CdpHRuZpRlpdh2pwWgTaAWtffrW4XaVPHPpYBnIEb3e8kI4c4R-trgyEnCyhUY9Jsf9WgkvxLijPpCTzDq4lkQXr3wj_gz5lTXbHdv4B7JCY4aN9MSjhfIWGpWjL6-xhLvjuYTCcvJHFBgwmaOph5Qrj-dvGvTBtQcD1EEhPGOA4a0Q3KYGQv83mLhtBerVx_4GTdAY4gezI4fDJA_W4X49XEtw5LyPfPagR9zGjQPSUQztkgRQuDPlu9MuMAGlbi5w8odUTl7V_kKbRCimZQBXHYWQGrWbqY4ujl0It6rb-8_X6s5n2OLH9c9XurfkhP69KSkaWWD9GvBYAlRlIeQtBrHmqhELFTELSMnBIgnCl6leOd8krlmyElHeWeoT7NRXRNZhKDZ8M6XuDysh_4PWCs53AWBXyJ0dD3b1XVvnPpQXAfCpIEteFFJ9OvgWfCfk&sig=Cg0ArKJSzK9o6zqdw5GJ&fbs_aeid=%5Bgw_fbsaeid%5D&crd=aHR0cHM6Ly9oZW5yLm5s&urlfix=1&adurl=https://henr.nl/van-ai-idee-naar-implementatie/%3Fdclid%3D%25edclid!%26gad_source%3D7%26gad_campaignid%3D23817214457)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskWXtNHR0wWaw9f1u1uo51HlX_uDHItwh6d-SoXZVJegLL2kRijjyWLawY6fr9Ck1jGc3-eRr5IPlUpZj-IV6-yRkTI4YYVwVGyp9xHg06an2jtnB5o-2EN3T3nWNkyM0VVIEI69URSfHBiApbiunMPJ2CGuhngLWB2XMGaER6nLfY9IflEC2nRDrC80R8wrfFl-jNvrPdukm7X_-x1YT4Jd7AoePIQ3HnYS4SUVQcWr8dE48fpBuWz52raqkqvWDIH4P8WtzgLwza09lTO6tKdRXBJ1x91mVnKVspWeLx9P9uogg02bpo1kLIB7cYZ_cu-r2LD9eU_-utOl5JkYTbmhD9ftZshIS0TznuvyHgniQ6x7_PIJAmdO5mWmOijd8L-92jFA7Zzp_nBJ7_Btg3Yoa4nx8gArCrgrSw__8Rky90u6oVKdpEGXMxHxdi8E29uI1vtDVBazRPagVowx96QnuavQG_A4k_pM2AUD6bswzhZ0GA0k_cPkv2IDc4KIBmxlzEJ-LVq6TW1WngDmVjOz0VjQZtrnbqbPqNRmVbox-lpGhVXuKV14pikXiF-mzQsEyk47gWNnkIcFivlVhCl7g6gkTFpBoNcXgQsKcjKEyWoFqAoMtBXX-RMuNbo1AoNCgI-eIUZoCg-RzFD4_2sE8kCdpo0LQanBEwGBhC2QV_QzYbcCm6i0OkmY0d18PCOqaQvgav6skAot13zkJFOU7hCcPUr04Bd2fseO_Pt-HfDW5Aw5MOrKCYwIjVNMX370Mp2bEH9_wVFcsCKCENk-r-06zDfUkwfFVBygXxJSMSby7H2pf3bpu3V1PV9QejOh8B1xDjezidrF2WIK3nT24IzdY5AaJmrAod1uuqRHusTYyFJpixT3tmLiZJz_9f8aKLCjATq41Xtr6c43Z1CuhDrygWE3wK2bNzxXI-wEqU7WC4969GO_75YqaOn1MXe_askgKjKZZMaOmttHr7wemjzdrq55vOpzxoMAykINTY3XqEy4ulR66GJSpSDjANw49SyvnNLrVeZlkDedPaappOCbJIX_tQ37jiaRhz5E_nWAOkuaRtZNkI-gksTstrKxYOxNptB7Ypp02a4A5NNHYQnIbCv_2vrCJdEhY75YadvF3cXb2s0e59MHUquD_ZYXt8hbQfweFOZ6jr9szaOxt1kGjgU1ZJ_DphB99NkUvK7HtiF9Hh-ubp2oVypWLYZKpWq7NNNzwy3mZbBlyy6pqrn2gW0KXWCGsFGQ56w69bIaJy3Ldkc6xfyXRhUmgkCwlmrboC6lPKn-7lbv1-kzH4Mh2cUiGBt9b-hR5N1wfPE1iSXBBF1INecKYYhzMhXocopZJsp7AGY7VqM1u5VObLF_8qvC9Xkki_3DO8OztsA8URkMhBituJlxNdYpa7Z3GiUZ0LUl5-8VKkwW0W5NV610vEbZaKAxD49hzR719fgsf7PpJszCF65I8BxRG16RDQZvAEAFNzpf-oIF48GbnN9mkG0SBxerQ44Lcjar7Y5iOU_lxX2P7MpyOe0lAYbedIskB4JzRt3PFwizamozpG2hKALKl3gXg2ay8HDz1OXpm-lQqO7Aiyfte-jPofg9iOnPXqVAXzznjvKGnAZiguNSHJgsCbOht6p3yYtUQ8H96oJFah-3DjH8EYKRM1i50a786qjfDiVG_5l6zk4fc2LLYhO9yT4YmGnxKC6jwpWUwgG7Bg782fFmhlwoqGNGkLBMfyDU6lOv9jAKd1sO1aX7bd71EI5vJAG-wT8At11hDHDJopoEPahIfcZVv8OSimMIJd0IVb6V6dByw_xHDNFfTY_ZPtkFxeNlEyGvFTWjXFmR2DVGh-enQ9UwiEDgW6_9wT68k-eUFh--EEk4_XGvNKe1X-hi9k6FHraON1mYeLgjUJ-Pfz4jnmufEAWJEGIZUHUA9Y8fEr-l3G0fWn8hk7j8A0BMjM9xSaQW-5z-OFUu_nta2sdCWZES9F6glgldQkdOKDm_Wn8_jkJnn6pZTam5X6soD5IX2KONxUSgjHFMF3wsn-4dyBDV-7GgZx-NAAuNFJxXAYdmIH3W46Rhn_M9da8vP7FQx-D7lA7guEgUVWOMtPuY6JupONAh2_xwiNxpUF-SNbWZ16w8s0UqDN-qFARDNrvzhzkAhTPywvyyvAn_abmOp2-4woGCmVbQcW6paVWb_ycMQu_EAgbwaY_Xvyxm4XqioKJdFkLWjQsPyKSlTpgFYo-WyPo_rQDvmuafTnxKapm4MX1YZXE-w9VpF4FL0OPHoMk9xSudPTaci89C)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaTeYd9kjx4iGDCxDbrZmu938kIV8ycg4cxjTd-tlTqB_awSzzzHOkY-nuHy_40Z9rUnUQOISg7xZ1hQIy_Cr2hWkFelyg)

*Note well* : This page documents interfaces provided in glibc up until version 2.1. Since version 2.2, glibc no longer provides these interfaces. Probably, you are looking for the APIs provided by the *libdb* library instead.

**dbopen** () is the library interface to database files. The supported file formats are btree, hashed and UNIX file oriented. The btree format is a representation of a sorted, balanced tree structure. The hashed format is an extensible, dynamic hashing scheme. The flat-file format is a byte stream file with fixed or variable length records. The formats and file format specific information are described in detail in their respective manual pages **[btree](https://linux.die.net/man/3/btree)** (3), **[hash](https://linux.die.net/man/3/hash)** (3) and **[recno](https://linux.die.net/man/3/recno)** (3).

**dbopen** () opens *file* for reading and/or writing. Files never intended to be preserved on disk may be created by setting the *file* argument to NULL.

The *flags* and *mode* arguments are as specified to the **[open](https://linux.die.net/man/2/open)** (2) routine, however, only the **O_CREAT** , **O_EXCL** , **O_EXLOCK** , **O_NONBLOCK** , **O_RDONLY** , **O_RDWR** , **O_SHLOCK** , and **O_TRUNC** flags are meaningful. (Note, opening a database file **O_WRONLY** is not possible.)

The *type* argument is of type *DBTYPE* (as defined in the *<db.h>* include file) and may be set to **DB_BTREE** , **DB_HASH** , or **DB_RECNO** .

The *openinfo* argument is a pointer to an access method specific structure described in the access method's manual page. If *openinfo* is NULL, each access method will use defaults appropriate for the system and the access method.

**dbopen** () returns a pointer to a *DB* structure on success and NULL on error. The *DB* structure is defined in the *<db.h>* include file, and contains at least the following fields:

: 
  ```
  typedef struct {
      DBTYPE type;
      int (*close)(const DB *db);
      int (*del)(const DB *db, const DBT *key, unsigned int flags);
      int (*fd)(const DB *db);
      int (*get)(const DB *db, DBT *key, DBT *data,
                 unsigned int flags);
      int (*put)(const DB *db, DBT *key, const DBT *data,
                 unsigned int flags);
      int (*sync)(const DB *db, unsigned int flags);
      int (*seq)(const DB *db, DBT *key, DBT *data,
                 unsigned int flags);
  } DB;
  ```

These elements describe a database type and a set of functions performing various actions. These functions take a pointer to a structure as returned by **dbopen** (), and sometimes one or more pointers to key/data structures and a flag value.
*type*

The type of the underlying access method (and file format).

*close*

A pointer to a routine to flush any cached information to disk, free any allocated resources, and close the underlying **file** (s). Since key/data pairs may be cached in memory, failing to sync the file with a *close* or *sync* function may result in inconsistent or lost information. *close* routines return -1 on error (setting *errno* ) and 0 on success.

*del*

A pointer to a routine to remove key/data pairs from the database.
: The argument *flag* may be set to the following value:
: **R_CURSOR**

Delete the record referenced by the cursor. The cursor must have previously been initialized.

: *delete* routines return -1 on error (setting *errno* ), 0 on success, and 1 if the specified *key* was not in the file.

*fd*

A pointer to a routine which returns a file descriptor representative of the underlying database. A file descriptor referencing the same file will be returned to all processes which call **dbopen** () with the same *file* name. This file descriptor may be safely used as an argument to the **[fcntl](https://linux.die.net/man/2/fcntl)** (2) and **[flock](https://linux.die.net/man/2/flock)** (2) locking functions. The file descriptor is not necessarily associated with any of the underlying files used by the access method. No file descriptor is available for in memory databases. *fd* routines return -1 on error (setting *errno* ), and the file descriptor on success.

*get*

A pointer to a routine which is the interface for keyed retrieval from the database. The address and length of the data associated with the specified *key* are returned in the structure referenced by *data* . *get* routines return -1 on error (setting *errno* ), 0 on success, and 1 if the *key* was not in the file.

*put*

A pointer to a routine to store key/data pairs in the database.
: The argument *flag* may be set to one of the following values:
: **R_CURSOR**

Replace the key/data pair referenced by the cursor. The cursor must have previously been initialized.

: **R_IAFTER**

Append the data immediately after the data referenced by *key* , creating a new key/data pair. The record number of the appended key/data pair is returned in the *key* structure. (Applicable only to the **DB_RECNO** access method.)

: **R_IBEFORE**

Insert the data immediately before the data referenced by *key* , creating a new key/data pair. The record number of the inserted key/data pair is returned in the *key* structure. (Applicable only to the **DB_RECNO** access method.)

: **R_NOOVERWRITE**

Enter the new key/data pair only if the key does not previously exist.

: **R_SETCURSOR**

Store the key/data pair, setting or initializing the position of the cursor to reference it. (Applicable only to the **DB_BTREE** and **DB_RECNO** access methods.)

: 
  **R_SETCURSOR** is available only for the **DB_BTREE** and **DB_RECNO** access methods because it implies that the keys have an inherent order which does not change.
  
  **R_IAFTER** and **R_IBEFORE** are available only for the **DB_RECNO** access method because they each imply that the access method is able to create new keys. This is only true if the keys are ordered and independent, record numbers for example.
  
  The default behavior of the *put* routines is to enter the new key/data pair, replacing any previously existing key.
  
  *put* routines return -1 on error (setting *errno* ), 0 on success, and 1 if the **R_NOOVERWRITE** *flag* was set and the key already exists in the file.

*seq*

A pointer to a routine which is the interface for sequential retrieval from the database. The address and length of the key are returned in the structure referenced by *key* , and the address and length of the data are returned in the structure referenced by *data* .
: 
  Sequential key/data pair retrieval may begin at any time, and the position of the "cursor" is not affected by calls to the *del* , *get* , *put* , or *sync* routines. Modifications to the database during a sequential scan will be reflected in the scan, that is, records inserted behind the cursor will not be returned while records inserted in front of the cursor will be returned.
  
  The flag value **must** be set to one of the following values:
: **R_CURSOR**

The data associated with the specified key is returned. This differs from the *get* routines in that it sets or initializes the cursor to the location of the key as well. (Note, for the **DB_BTREE** access method, the returned key is not necessarily an exact match for the specified key. The returned key is the smallest key greater than or equal to the specified key, permitting partial key matches and range searches.)

: **R_FIRST**

The first key/data pair of the database is returned, and the cursor is set or initialized to reference it.

: 
  **R_LAST**
  
  The last key/data pair of the database is returned, and the cursor is set or initialized to reference it. (Applicable only to the **DB_BTREE** and **DB_RECNO** access methods.)
  
  **R_NEXT**
  
  Retrieve the key/data pair immediately after the cursor. If the cursor is not yet set, this is the same as the **R_FIRST** flag.
  
  **R_PREV**
  
  Retrieve the key/data pair immediately before the cursor. If the cursor is not yet set, this is the same as the **R_LAST** flag. (Applicable only to the **DB_BTREE** and **DB_RECNO** access methods.)
: 
  **R_LAST** and **R_PREV** are available only for the **DB_BTREE** and **DB_RECNO** access methods because they each imply that the keys have an inherent order which does not change.
  
  *seq* routines return -1 on error (setting *errno* ), 0 on success and 1 if there are no key/data pairs less than or greater than the specified or current key. If the **DB_RECNO** access method is being used, and if the database file is a character special file and no complete key/data pairs are currently available, the *seq* routines return 2.

*sync*

A pointer to a routine to flush any cached information to disk. If the database is in memory only, the *sync* routine has no effect and will always succeed.
: The flag value may be set to the following value:
: **R_RECNOSYNC**

If the **DB_RECNO** access method is being used, this flag causes the sync routine to apply to the btree file which underlies the recno file, not the recno file itself. (See the *bfname* field of the **[recno](https://linux.die.net/man/3/recno)** (3) manual page for more information.)

: *sync* routines return -1 on error (setting *errno* ) and 0 on success.

**Key/data pairs**

Access to all file types is based on key/data pairs. Both keys and data are represented by the following data structure:
: 
  ```
  typedef struct {
      void  *data;
      size_t size;
  } DBT;
  ```

The elements of the *DBT* structure are defined as follows:
*data*

A pointer to a byte string.

*size*

The length of the byte string.
Key and data byte strings may reference strings of essentially unlimited length although any two of them must fit into available memory at the same time. It should be noted that the access methods provide no guarantees about byte string alignment.

## Errors

The **dbopen** () routine may fail and set *errno* for any of the errors specified for the library routines **[open](https://linux.die.net/man/2/open)** (2) and **[malloc](https://linux.die.net/man/3/malloc)** (3) or the following:

**EFTYPE**

A file is incorrectly formatted.

**EINVAL**

A parameter has been specified (hash function, pad byte, etc.) that is incompatible with the current file specification or which is not meaningful for the function (for example, use of the cursor without prior initialization) or there is a mismatch between the version number of file and the software.
The *close* routines may fail and set *errno* for any of the errors specified for the library routines **[close](https://linux.die.net/man/2/close)** (2), **[read](https://linux.die.net/man/2/read)** (2), **[write](https://linux.die.net/man/2/write)** (2), **[free](https://linux.die.net/man/3/free)** (3), or **[fsync](https://linux.die.net/man/2/fsync)** (2).

The *del* , *get* , *put* and *seq* routines may fail and set *errno* for any of the errors specified for the library routines **[read](https://linux.die.net/man/2/read)** (2), **[write](https://linux.die.net/man/2/write)** (2), **[free](https://linux.die.net/man/3/free)** (3) or **[malloc](https://linux.die.net/man/3/malloc)** (3).

The *fd* routines will fail and set *errno* to **ENOENT** for in memory databases.

The *sync* routines may fail and set *errno* for any of the errors specified for the library routine **[fsync](https://linux.die.net/man/2/fsync)** (2).

## Bugs

The typedef *DBT* is a mnemonic for "data base thang", and was used because no-one could think of a reasonable name that wasn't already used.

The file descriptor interface is a kludge and will be deleted in a future version of the interface.

None of the access methods provide any form of concurrent access, locking, or transactions.

## See Also

**[btree](https://linux.die.net/man/3/btree)** (3), **[hash](https://linux.die.net/man/3/hash)** (3), **[mpool](https://linux.die.net/man/3/mpool)** (3), **[recno](https://linux.die.net/man/3/recno)** (3)

*LIBTP: Portable, Modular Transactions for UNIX* , Margo Seltzer, Michael Olson, USENIX proceedings, Winter 1992.