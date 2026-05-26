---
title: "getgrgid(3): group file entry - Linux man page"
source: "https://linux.die.net/man/3/getgrgid"
---

# getgrgid(3) - Linux man page

## Name

getgrnam, getgrnam_r, getgrgid, getgrgid_r - get group file entry

## Synopsis

```
#include <sys/types.h>
#include <grp.h>

struct group *getgrnam(const char *  name  );

struct group *getgrgid(gid_t   gid  );

int getgrnam_r(const char *  name  , struct group *  grp  ,
          char *  buf  , size_t   buflen  , struct group **  result  );

int getgrgid_r(gid_t   gid  , struct group *  grp  ,
          char *  buf  , size_t   buflen  , struct group **  result  );
```

Feature Test Macro Requirements for glibc (see **[feature_test_macros](https://linux.die.net/man/7/feature_test_macros)** (7)):

**getgrnam_r** (), **getgrgid_r** ():
: _POSIX_C_SOURCE >= 1 || _XOPEN_SOURCE || _BSD_SOURCE || _SVID_SOURCE || _POSIX_SOURCE

## Description

The **getgrnam** () function returns a pointer to a structure containing the broken-out fields of the record in the group database (e.g., the local group file */etc/group* , NIS, and LDAP) that matches the group name *name* .

The **getgrgid** () function returns a pointer to a structure containing the broken-out fields of the record in the group database that matches the group ID *gid* .

The *group* structure is defined in *<[grp.h](https://linux.die.net/include/grp.h)>* as follows:

: 
  ```
  struct group {
      char   *gr_name;       /* group name */
      char   *gr_passwd;     /* group password */
      gid_t   gr_gid;        /* group ID */
      char  **gr_mem;        /* group members */
  };
  ```

For more information about the fields of this structure, see **[group](https://linux.die.net/man/5/group)** (5).

The **getgrnam_r** () and **getgrgid_r** () functions obtain the same information as **getgrnam** () and **getgrgid** (), but store the retrieved *group* structure in the space pointed to by *grp* . The string fields pointed to by the members of the *group* structure are stored in the buffer *buf* of size *buflen* . A pointer to the result (in case of success) or NULL (in case no entry was found or an error occurred) is stored in **result* .

The call

sysconf(_SC_GETGR_R_SIZE_MAX)

returns either -1, without changing *errno* , or an initial suggested size for *buf* . (If this size is too small, the call fails with **ERANGE** , in which case the caller can retry with a larger buffer.)

## Return Value

The **getgrnam** () and **getgrgid** () functions return a pointer to a *group* structure, or NULL if the matching entry is not found or an error occurs. If an error occurs, *errno* is set appropriately. If one wants to check *errno* after the call, it should be set to zero before the call.

The return value may point to a static area, and may be overwritten by subsequent calls to **[getgrent](https://linux.die.net/man/3/getgrent)** (3), **getgrgid** (), or **getgrnam** (). (Do not pass the returned pointer to **[free](https://linux.die.net/man/3/free)** (3).)

On success, **getgrnam_r** () and **getgrgid_r** () return zero, and set **result* to *grp* . If no matching group record was found, these functions return 0 and store NULL in **result* . In case of error, an error number is returned, and NULL is stored in **result* .

## Errors

**0** or **ENOENT** or **ESRCH** or **EBADF** or **EPERM** or ...

: The given *name* or *gid* was not found.

**EINTR**

A signal was caught.

**EIO**

I/O error.

**EMFILE**

The maximum number ( **OPEN_MAX** ) of files was open already in the calling process.

**ENFILE**

The maximum number of files was open already in the system.

**ENOMEM**

Insufficient memory to allocate *group* structure.

**ERANGE**

Insufficient buffer space supplied.

## Files

*/etc/group*

: local group database file

## Conforming To

SVr4, 4.3BSD, POSIX.1-2001.

## Notes

The formulation given above under "RETURN VALUE" is from POSIX.1-2001. It does not call "not found" an error, hence does not specify what value *errno* might have in this situation. But that makes it impossible to recognize errors. One might argue that according to POSIX *errno* should be left unchanged if an entry is not found. Experiments on various UNIX-like systems shows that lots of different values occur in this situation: 0, ENOENT, EBADF, ESRCH, EWOULDBLOCK, EPERM and probably others.

## See Also

**[endgrent](https://linux.die.net/man/3/endgrent)** (3), **[fgetgrent](https://linux.die.net/man/3/fgetgrent)** (3), **[getgrent](https://linux.die.net/man/3/getgrent)** (3), **[getpwnam](https://linux.die.net/man/3/getpwnam)** (3), **[setgrent](https://linux.die.net/man/3/setgrent)** (3), **[group](https://linux.die.net/man/5/group)** (5)

## Referenced By

**[fgetgrent_r](https://linux.die.net/man/3/fgetgrent_r)** (3), **[getent](https://linux.die.net/man/1/getent)** (1), **[nscd](https://linux.die.net/man/8/nscd)** (8) '9wuvb$&56533>!=|vqc)!273794&4*'76455ptpf/%72;27?45!=wu}a($160016>7&bgipf+!3=04170:%9aihwc)!7277?606'9wuvb$&03134576*>bgipf+!3=062650%9szqa*'7631??13$?ebkpb$&031031;5*>bgipf+!3=25>14;%9aihwc)!7253:043'9efotm(&2056474=&>`dopb/%!=nehu`/!361>5109&>rwvf+!3=37>00:%95u"]" data-creative-load-listener="">[](https://www.admaster.cc/privacy "ad")[This 12-Minute “Trick” Relieves Shoulder Pain For Good](https://tracenep.admaster.cc/ju/ic?tn=2ce2e6e33746b4224011d22068a89c02&trackingid=91ebe6df9df1d34ead800505c8e6ae17&acid=35131&data=RAOhSvoZkzNLxLAr6fAPAztCeUp_srJ3xoEHQ8GtmmjsFFQ1OvlKHuQVnVZdAm7wSjEFA_whFNZJgT7j-QOso4g8zBCRNGfcMzfxaWLc6GGKk9y5TFSSDWcdARec5aH-0dp5PadcG_k1SrYnFfq7yZ9inLKqocPEV9CASGbG_k10_9XWAqJzrzzUQrBmQzOgSoNN478DdYuIwWZn8bp9QLqYwfGWVBj8IYF-L_plLKz5ieQ65eRHPcdFheNS8ij9YPt4jXBj30ujPxLOG1FnTX-HofkcQDT-uryedj06-hIqrpwqSQ07KYh5k-HHK7t-uyT7HzK0J_PTF9i_th-z0wmIRxEM0aonD6B-ZGvIiRsjoN_1iqoevs1ceTRlTEphkOziM9R8DbGX2idDh6Efu-EN7Fpt3jPrellhJmcYgQOl9n1AKwmYX9GFeC7KEEln6G1wHXAFnR1wxicTWhcARa0BddJEw2jL7yxgEMVf9XL2T74Y4ydBcJ2F1NYf9k-iX_Y5nYORpjEqgNPvYotC40FCnBAqiKeFLdiiK-FSjnkfscTRo1RVMZEnzJFkDBWa4BltnwKO6DX1hU6KGJNG5LsRyXAkhxSGonRxIj-ScITc5OGoFDI0wRqxA36jmezQak2ywtr5RN8s1veOClM5pfvRpbJfhNnQXCw61mM2Qj27RMmOcZHCMdiHlrkeB1eeA7R47h9WrBikLFpIaZiTmus4mSeXchPOXfrq_JfB_Bduv1o_eXcDzjS99sNFo_idTgynGFslv5TAwgd88AbmPoaqE2aMTCc3qTpXZFZRXoxIhc_01S4CJc6nGdLfqFiUQk9Qf2qOPGjI-87D1WkZppKkoG5kruaqSGFF4gG3xyDqfw8AbtY-mYxQf4vMbuKBp-x93-1Buh4dwReYc0QBrqhHCXCXr1P-lbn2LJlZBdTa3yRrKYm1bZwGOdYLnWUGmWBJNy53zSl7vnlu8h4SmaAWXp568hkCpFhkFvdwaRwaTmTBe9uvR81mWSIn5TEHoZvAKGWHTPtHt8cq6GJTP2LoHCQgdnzyFq8SDyVQAuX_uuhVp-4skhjTLufz2T3leqXsKUX8yVNmCebguynQW-0vkdf4zfSI9NZo5G7JwoPxHp-3CiNAcikpt6JrWap0xezzxOfkr0pH3EBMwNilg6hr632Zmi97rCdv2dIKdDlO_Qpm4fctyOWCXZfFKiK14LnmpXCzWTO2OIyGsUWuWHCvv8NHSSR9iksAwAptrSPWLLAuCacxtyrZnaq0BVnWYtUxAUFJKKIzL8Za9xw9UERvGgsmRXBHHSuFdzOMN7-s_lJ4uC1IlNkxNnurfIoginv-44mj08RVlV9xam5aUFB5_HVexbqY4aMVoGFd-VejQbQK3xrXiJdBLhFYIb3QhBGqf9sRHfWe7UMI1jq0uWaRjDCnKvqrUikTSXf-CRFGP0mBZYiH9ePYbz7zCzGBo6GmdshV19jl58xbBnKpKEQoYOJACq7smN57BOst1ylXUUDCxTBQOZJ90zGxmVxxeUmunPCiL-VKLbAssal3pqlgbZMXfmCMqRFvJuvC7dz8RcR7b4ow8_ILle81E1p_B6Bo97JC-nflSBCtCv2_IXCHFiIwkMbXM2WATLHJk5r25kxSOZMij35EE29C5DXHgvcH0RGAjiDqYuCerZ299Q9A59HezeFMSwFZZEN380cS-7auIubsXtJzNOUB1_vNJJYiKemqtS_2W2EVN_D4Dx4ejryATLjAHK98ydS0NijbKiyeucRN2IFirc2u2HVnt6L5YsMPx_5DNeBw6axjw-s8EUZdBhvurvG2MAFheLJmbRBOCuJjOUVvp__7gANeK--wQq0_c99O2RA0h7FY-_u0gt2kWBMMnnNm8KaJth11WndqbYwPQe_x1O8GHnAp5zWmv3kEBuO_pJ-K3rnWQCCahVFCHAn9e__Un_3fqv1xUwNrSNKrclZsZUA3NqsO4MaigSDL5BeIRbmM6QMmOSjz-AIcHoZAUNEa99k896xG8xrlePKMI9pwj50uXP24qeBN-mJE_hY1qYCsxgjXgx9d2v9RHsEN9qEIEz0cOYOEw9RhsuFEDH0M4yVZX769FeyUSXDHvfKLAIua0zoCzR_srKn03divZVq0zzfTpV5hmn5UtKkwjxhzPkSubCt4F3BoklGWAt7Gyl1UdvpA-koU7f2YEThaduiQg8hD-AtWPamxeE6nE3VREYnDJVDAIP3qyqQG0QSR8Oq92fFmHw&uid=mid_8e06cf384139d489573696f2271e8eca&mguid=&ap=0.018517&tid=102&gprice=sr5oiJsbyE1dmW-KPHR3zXULTYiPO1uo2ooTvVQ-dl0&campaignid=4849826&google_click_url=https://adclick.g.doubleclick.net/aclk%3Fsa%3DL%26ai%3DC3n-mBnwCauH3ObL5kPIPy9Hr8A-ltoSEe8z8yrWgE8CNtwEQASCHifUBYMkGyAEJqAMByAMCqgTMAU_Qb9FxW-mFrzG7lTI5o_vNra4uoYHmiuj4dESzxLDrRxF4JyPUbdJgQidPWv0L02pyqXLhvBNNfrhAykOQgi_9KhkxO2hQbi7Ep0DVZ9cQf9BsETuZIsCZ36pCAFNHPheO_jTkPXspK5hbl87KLD_fezd-V7JMRrK6ObWoy8ncD_g31sEi4nit1vuGd1hVmpWXvHSz-6BpX-NrY4qdC1-wA8Q89ZCF3rhQDj9nekPm4U5dPBcOe3a5G-y9u_4M_8GFlNfcz8eugKJKUIAG1OqakpDN7ZndAaAGIagHk9ixAqgHlNixAqgHldixAqgHpr4bqAeW2BuoB6qbsQKoB_-esQKoB9-fsQKoB62-sQKoB7_TsQLYBwDSCC4IgGEQATIIioKAgICAgAg6D4BAgMCAgICAqIACqIOQEEi9_cE6WIX1g8jGspQD-gsCCAGADAGqDQJVU-oNEwi0loTIxrKUAxWyPEQIHcvoGv6IDgnQFQGAFwGyFxAYDCoKOTI0NjQ0NTY0NFABqhgXCf_UeOkGIMxAEgo5MjQ2NDQ1NjQ0GAE%26num%3D1%26sig%3DAOD64_00uDKVphGii4fEZEtiPJicQ59VvQ%26client%3Dca-pub-5823754184406795%26adurl%3D "This 12-Minute “Trick” Relieves Shoulder Pain For Good")![](https://tracenep.admaster.cc/ju/ic?tn=2ce2e6e33746b4224011d22068a89c02&trackingid=91ebe6df9df1d34ead800505c8e6ae17&acid=35131&data=bq4rqGJEjbBH-al-fou5E2zz0FFCbNfOWthgGANjej-gOpoWnxg8z01hH6rKS0Kw498uUQ9uiLhfzD7GEqLwYihMDj-YPHeVxa3MMmke02r7ZxCoB3xUjpxwusNMfFHJzrMGfbAgDVvoXUMTZtJsE2GG4eNhT2Orha5hImTGqrHHqvs4AqH0PRafxY5KBznHk3DCQ2_UvYpE4k1zjmxVNhYW13FawvWxdl95-j04HnVKjSDBN6lJZzMoUc8S8AGtbbTEgXdJRR_ZM6BYdNCCwUmdn1axgchKXzU8uTnJZP1miGlYt52tlx5a3jNMHpma2Rh7WTcP1dR3Y-zy4wI4k0kBMnjltrmeE8bl3jKLMcFkkb1hWlNvbFHN3ncIvn-G0i6tz42a1rKXb5YeotCsqArWWWS0aHAPvDHikXrnBpfiryCEmZOPGsWRz8IgADoPQVVfK8kjiSqJYrS4MJiZgJ4RIqOZ9Rtan4aOS6gE5gx6KAvIoeodEB3lYWfHFswwBETKXC4mW0gNrouWOAs7vKHUug6E0-fi0wkzcd7Ae9nJ_0eq765f4sHqYzOKoWTMdyNAjrdcz7HIX0KEUemkwhvD_hwESZJ-GQTYiwNq0D4kdeDlitZfFS6zsQHmjTkPYoN5SVx-XLWPC3qr0Anr4X0Yyo8aGoJQ_aqPiHKmgu5WnlOBgk43CDkLU3gZm7mkollwfCN0-ePc_feQyvSACLFC_t_kU-4HbpASxc0iy4dNiaRDK1TM6cFDhSn0X6y1iFqU342VkCMpGRriv0AgsXAcs4nAe_vQCg42HROm3Ry7dNqL0aT1EAnv_bVhqfcDQda_jLXQpE3gAq4l2jp2y3Zv0KQ1VJVU0ZnxUvwU6jNNtXdA-Sn3N3WpwxM2neM9YebyKEUsEn5si7unmDxuxAhUVh1pQ9Dn6te_5vbSYCb2sH_aKepaWrTLz44VZpx1BcR6TvgOwUO2fHWRZWczXb-TwePQftjMxNZeFvwNTt49iyl5lZc6WYKGJ1-OkVfSRtk92hNc-8ZdxEq5JZV2jqnHZVpjLseOXnRM7wZ4kHz8u6NjyyzJG0Ibj08QRlg9oMDUMJwz2QTAQXNaRSRR9E__tm2E9STAp1PYEeUzQ92g7RnWlSMOH_xpxV77rzUoPzT5M16k0laQ9oG-aIMVVa6QrTeqcSHjNFnSXOKYxko1E5LHnXtdsD3ji0cArgUSW5EBkJjr9EPUijR_J1TeBI1qCeLBu-8PtQgjWa0mdYrOzRFXFvtjgxGGyKoZYfPtGA6xEh70w1ebTCW9ZszOpQurnDVNoSlv70tGnX8YQ81dFxK5Dip9jweCyl0UMQ_QXqkqfErm8Bo33TFR8750PUh5nJgsNM5ZTs90dsATWX9kVsDuMp3-bwf9Izg1Kiw-lMOntSuitI8xf8QR9FMZzXyY-olT9IZoulqaOQO-O8-JZ1q2UUiqJ-ti3m8l0KJEnrANz8NKPeOMZF8KftV4cA-JhybgYbaXif40QRF6i2BjQ7lbAfgI9f0_UQilLpGH9DDbK3Vuhe3CH8bpMjisj1AQThGxjvcNkKGnNCVUuH_TGJSifnKj2WjJhp8YbUMcORaYBwQ86j5Po_Ye1vsaao367rJf2b45ABMZGPnJqGzyaFqQY1uCzuGNHBJ0uEIUHXStLBYTS3QSSB2OstzuhKHJIqGH__slep0Qyi0P4b0xpjoCihpznJ4VwO169WI3p1Q9ob4BAjve7-5iTkeNpw&uid=mid_8e06cf384139d489573696f2271e8eca&mguid=&ap=0.018517&tid=102&c_sync=1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaSYLp0d1tA7Svg0XMMCwbOevYi3V2WemrBh8oMKU2e_AMxqzQl9n4jLgdaKa6euZRAAiZ3rZQfC9IFq4cNTQamf31e10Q)