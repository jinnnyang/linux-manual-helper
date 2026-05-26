---
title: "getutline_r(3): access utmp file entries - Linux man page"
source: "https://linux.die.net/man/3/getutline_r"
---

# getutline_r(3) - Linux man page

## Name

getutent, getutid, getutline, pututline, setutent, endutent, utmpname - access utmp file entries

## Synopsis

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&[](https://www.admaster.cc/privacy)[![Play for free in your browser !](https://imagesnep.admaster.cc/ML/213d8c387b79a8b0ea2637fc207cb6b8__scv1__622x368.webp)### Play for free in your browser !Guns of Glory: Lost Island](https://tracenep.admaster.cc/ju/ic?tn=2ce2e6e33746b4224011d22068a89c02&trackingid=b97a0da7f8c35efc5b537d96ae74cf62&acid=30919&data=mBJTXi2Ok6Z3fIIsWgo8yHm-BdgEX4HcqwF8OhwM8sALIpNGUkbm2TWh8d1bzTNZLO7crHTG1Kkqk62Pzizl24I4Jqg_PEu1Scd0NzZK0rOHaqX58SSUofy5DGLJJJPMrEguTdxDnk02jbgGUa6b8RwsdO2i5CPwbkVYKeskIYPZC-fq6prD2wpHsy2onEROCgyIyhgDCUh8-e9a1VcK2IF9ADwWJMb2MWJzMH89iXuZAsWMPcK6UX5P7WW0NhAhiiNY59TSZ50PUafmd7yz0chFi5B-oB1wZv5sRFcuF3SerlCVDrhqcHI4zUaaR8l3waIY12rWOdJ3I3mcZ9_L1B3AcBwPyvrtVREMi058QaA1Jk3YBdyZ92rd8Hra8ajTrVuokFL0dESKc_NsMY2g3AIFwjyQjNSOEYqWoKMz8KBLUEI8sMl8qmsAqnF3sbNfxREkI5SsMwuKTcchOou-Rb_0ocI3ffVWRyX9h-d9gghkYUPsfFpDJtUga5JzPzo-yot5WsAwCgfoI8Oe1HqIg12-iNMQyQ68dJgq16zke3NO1eWupmNFqnJq2q70xI4Aa2jh96nLuK5yIVF9Zmzm1KOXicWAdaNJlnkKarL8Jgo-uU6BHFmCw5SZZWWPtrPr0q3fjdqpxjrRHSNMupciT7Qu9Di78rfNKpF3khGtU-L7VNbbMKvxPwNTzPPcMr_fpd00emJzOcCEFc06zv-m2PfHHlPdH94nmi7eFTAMS5kvMaMBmE9P0BK-9MvsioA7T956cNG8LFAdI4_EB3wFlwPgonWtHxVLZb2viALciK7xop4dXFHbi_SOfQYS-Em9p-m_-KP3z9RNeib1-fbCAguGvevv7ML8vku4c5qKgXDmMuzYY4FLCUc7ONasWoj4lBSJjHVU_tmJiLtOaffZG4TMEi0QBJ60FO_BDk-x6koeOyfpx7D65g2zp0VUdhkt49L5pISwi8nfvEE47iB0gWeukls1VaZ-puXRa_AZZanH8CQGavfEfoo9FATBC6xp444L1Z6kPUh1zkpz2NE5YNA0Hl8Kj8xI-XJdR62kj8mcDNBFu3UlVkIwk9AFQEpi27OwZsVqo5jCKkwFVzsjk-IYMjimZCryNX_q2ekri02zYzRxZD0WVXrDReOARgZsVBoRh64nYZp08hA5SFtZu6JViLYUf_EmsjsdEA7HpIdHWRMD-5V9EYjpOW1UFhHSm89H00tjv-asv5K6lSD5WPMTCtXrO4A7wev8zjmi7VhVgeaw3M6y4BiIT0wJ44HpGDBg6K--Vbd1gRHJBVuKCeMrBS330YzeZO8RfvnxctXzgl4rkYvjpvXGRFX0n-XPxfFHB-5SJH7i1oMu-U4EVdg9J-0IZM3n28gTJbKRi3F49rmw7FyEgQJpqvNmgcUcNFKITFZ2SQZPcsdsBQAk2cplZPWB1O79V_eTg4YbNG6eZ-ieG-TBLqDr9DevA0O-88Jofyq-8I_iTJrQEUyz1BSOlXDkNbhEYx6R5gtHAEFC6thiIzH7fvQeRVDOBPvNuoFG49Amw0zoKiM7c8VML3EoZeD1n8BBT3GSuxnhRqReW57WkQbihXD35b-YTdu7QXt0xrBI1_1BAUCdNaPUeJLPAAZXMvnv1cEqvddIEAbfx07BqwEJge1hMZS89r3aAqrS_QkE27_5MOdhQOa-mAeGxz-OnCFNEiRJ_Qsd8fZ-7Cutl3P09I1GL1hNSfMwOqu_xGl4z748spfoAeEeaEG7UKX0eBBkfXy5dCxsm8phCEq1pfyNqqtR2jxlXINFlg0NpXTu0FQ5v33AApVeS4hmtotJXIVbWo68QSlMft1tQFT3UzSX3xtVyTOxn2WjTv2WhEpQvN7URlGPiCDHV39EFeQ_Y87PPVj9ZUGnvQ7gVPmJF9zmbLfOyaqxMmH1WoWfA6Fp-IAp0aHKwem2ouyKx5fofchPa-ZdQeQfCZ59rBX3vI6fopLfMJPfhuaMt-jzG9WuOpfi3DI0ffRpIZ70qemQqJs1VK-dxUMswKNVMkqLxCyBwq7qanU1tTt4SK2UhG1DghI-wLea1suJqPC0sIHehHR_LJ3eJ6ftuC0kh4aPz8i0Cz3B4xXtgHFIaw8Fth4IFA4HDpr3wqHXop9FscHKGQoH7byRHbHEFfYoSsMuGTrBVe0d0FF1TUQmDigMa3ZipDsZEuTLk_9QSfG5vfAN3coV1IQzgeNNYJkOxLRm52BClww38EdHL3pG&uid=mid_8e06cf384139d489573696f2271e8eca&mguid=&ap=0.123634&tid=82&gprice=Pza_OiCjwfBrZglN5g1jAU7Lrvd59zU1uHwcHa7r5vA&campaignid=4946448&google_click_url=https://adclick.g.doubleclick.net/aclk%3Fsa%3DL%26ai%3DCBTkOv34CatPmDN_16tkPo6eugQyltoSEe8z8yrWgE8CNtwEQASCHifUBYMkGyAEJqAMByAMCqgSBAk_QIWet-lRcMNKa_kqzjWAwNI4YLZvX12yeLtJ0zVMcWDaqOHFtk1fZnuvMKC9LPn8_UvMRIYdfuE3mUj-NOpdEgpv9vuFP1C4hgv8kSZpFPh-2V5TheG_mtgQUPqyBH9gDyr4e-IpONl1goejq2kivQlygYbk5DkdNximIUy6NDaZTOStI-OplmUaAZzGYvADdBMEOIxqdVkZLEeeLtgNbrKRO9d9PaDt-xbri1c60ueymzxGUFTgCA62pxOWioZZkYyT2QwqUtEozk1ud9Fju0aXFY2yLh53MVzjVWixNzNoRO78Q0gPdNpC6CMvv_pUdOQZx1TTCiIVHwmK2mRQxgAac6Z_i3MeigzSgBiGoB5PYsQKoB5TYsQKoB5XYsQKoB6a-G6gHltgbqAeqm7ECqAf_nrECqAffn7ECqAetvrECqAe_07EC2AcA0gguCIBhEAEyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDkBBIvf3BOljQpYSUybKUA_oLAggBgAwBqg0CVVPqDRMI08mElMmylAMV37o6BR2jkyvAiA4J0BUBgBcBshcQGAwqCjE4NjI3Nzk2NDJQAaoYFwlEi2znBQb4QBIKMTg2Mjc3OTY0MhgB%26num%3D1%26sig%3DAOD64_0i_yYV6fUf4t4qG7_7BKr6icxryg%26client%3Dca-pub-5823754184406795%26adurl%3D)![](https://tracenep.admaster.cc/ju/ic?tn=2ce2e6e33746b4224011d22068a89c02&trackingid=b97a0da7f8c35efc5b537d96ae74cf62&acid=30919&data=D3SsAQkyahKIsZCHzfXxBBJWm-mA5gWLTy0FcNb2ryDFbYuhzpulAMXw-x8EWCW1abNnh77Zemlfmxki6DT47C89K3iKYJ32rEW6TEfyg-npFK-5SsxrFwq3wNyNKiTDdYoTGA0NFIvhq7hk8iHZGeBfX0PJbPy0SdzDusUfC9MO0PVZR7Fn3mEdomeE4bmH2cH_zzSPbNaCExcfQV_HJRXmKf7yrhgpz21-UMA5AFdmjvg7dCyW1aUXcAJEYcMC2VIZ05K1_grl0mT466WtMekmwRaKRt21p3lqTo-uFdQfg0OHQEtzhPrhjKcoWnwtHVyKsx_mRJutNlMc-wlumoRxG3na_gNarUDFcF9L0tZ4qBDIJFWbtUbSquRz4146tAmmXZblCcVzAgsHQn_HR4DWAOoXRzw9ulJ8rK1odcJm0ThwOncKaQCkYz3T-KUnK9ODKpzHgEu5FRjUl4_BJ2e0iQ39ZobvU8Bq5xE74gU6TtzKLbW1AowYfgIJ7KecUwKwswl5bubkWLtgHsHuBW7iysgHSk8cn1eicSQO32EEKMyRYngA7v3LOrq-X8cQMRGFeShy5za6X1XQmG0t8fagB0IwiQ46XDhTNRJlO69ykHT9iHFnBss3VhG3OH1oAU5XkX0umXy7QwrtngmmuMpNGdFAwv3bx9N_qc8qRlxVhlM7pOpyjUHXHzsU4PWYQ2V_IigPtIklrPSK-jKBbnPHbwPJdjjOlR0SbMvTnxG_X_-QkVCiRgyADg_GhVAk-wA-y-UYYv_LX9E81ExlzGZI8r3RD5TlynOsH5aaowUp-iKEB0daMi0p8jZ81-kbnkoZr_Fm2wUC5l0EYAbJj9A6UOjqWjC7xh3wyGNHkglfu06B8RA2a4obRskvnK5iuNSdN3EDYHj-HFAu0PK5vA8SQCmT9CIY1NF58GbxqSKJJNvUtiQjRYFbLA7pLSkG11NaF2qzl3qtUHx01mSbF2kwMz8fiqWGUNTEmtwIEoo9cHCjpZE1EyYIpfqL0-RmoNSO196crwMxXn4stsgx-OFg1xkUYp59CZ35EmzamCmQBhp_fv0MQhSPLkQJp52FLc94LcXYVt2UU9I1GQ2O3J0e4mF1ehjrEF5RfgSXldew5K_uYosunbK4-xNvbg3Wn2d4JNHnF-oOM_iRoZpwPrmTFR67GLHGdz-sPRdaIt9nc_IYoi0GDkOoGAv7VVbPeqyAajsf2RdXWRxGt7ha9EvjFYL8b408Lr8OYQaXPFIkxcOHOaDkizFAkHj9EkCSbzFC1PH1zrlABRYE-fsHXSwig2NF8IS26ZgzMOl8q69-dPfcto3H4qGCnN45Xl3lwB1Z6VNQv3O92xhFETUVr59Vgv5LIkBPs47eekgkCp8RSkowQlZNEZp_h_heI_WyBdlCxX6GYrxWLSKbuViXG8JKwE0Nn24di2ykRrjvI3ERgmP-LWes_jo1m703--bVXZTKaPhDDAS4tBp5eAb_3OkV0y6z1tW0ecYKl1hUMIbbCHdfYgQibptqn1vu40FdYHtGGKXhuBT1x-922R6ur6yUks_QK4-qS25xLH1EuhVBW-XrljRRyFgCa70rChM2wuNlOp_pcGoyTq8ljIJXNQfxxEKyDt82zUHGppq6Q58cVhiOw0ZoO0VSrkJqUumZbscuRRz3A82Dwb9sNW29WZNMHHOUdCTNhVuLmjXBaKfZrlkWtdGvM6zgWp24nfBT&uid=mid_8e06cf384139d489573696f2271e8eca&mguid=&ap=0.123634&tid=82&c_sync=1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaTeKpf3ZA1udNHRzWKhK0ULRSkqbHV4k3sK7xEQSwUXae_E4E2WTq11KFsypK_x85CuFpAKi51lPk-VMFNXJJ57Y6HYig) **#include <[utmp.h](https://linux.die.net/include/utmp.h)>**

**struct utmp *getutent(void);**  
**struct utmp *getutid(struct utmp *** *ut* **);**  
**struct utmp *getutline(struct utmp *** *ut* **);**

**struct utmp *pututline(struct utmp *** *ut* **);**

**void setutent(void);**  
**void endutent(void);**

**int utmpname(const char *** *file* **);**

## Description

New applications should use the POSIX.1-specified "utmpx" versions of these functions; see CONFORMING TO.

**utmpname** () sets the name of the utmp-format file for the other utmp functions to access. If **utmpname** () is not used to set the filename before the other functions are used, they assume **_PATH_UTMP** , as defined in *<[paths.h](https://linux.die.net/include/paths.h)>* .

**setutent** () rewinds the file pointer to the beginning of the utmp file. It is generally a good idea to call it before any of the other functions.

**endutent** () closes the utmp file. It should be called when the user code is done accessing the file with the other functions.

**getutent** () reads a line from the current file position in the utmp file. It returns a pointer to a structure containing the fields of the line. The definition of this structure is shown in ***[utmp](https://linux.die.net/man/5/utmp)** (5)* .

**getutid** () searches forward from the current file position in the utmp file based upon *ut* . If *ut->ut_type* is one of **RUN_LVL** , **BOOT_TIME** , **NEW_TIME** , or **OLD_TIME** , **getutid** () will find the first entry whose *ut_type* field matches *ut->ut_type* . If *ut->ut_type* is one of **INIT_PROCESS** , **LOGIN_PROCESS** , **USER_PROCESS** , or **DEAD_PROCESS** , **getutid** () will find the first entry whose *ut_id* field matches *ut->ut_id* .

**getutline** () searches forward from the current file position in the utmp file. It scans entries whose *ut_type* is **USER_PROCESS** or **LOGIN_PROCESS** and returns the first one whose *ut_line* field matches *ut->ut_line* .

**pututline** () writes the *utmp* structure *ut* into the utmp file. It uses **getutid** () to search for the proper place in the file to insert the new entry. If it cannot find an appropriate slot for *ut* , **pututline** () will append the new entry to the end of the file.

## Return Value

**getutent** (), **getutid** (), and **getutline** () return a pointer to a *struct utmp* on success, and NULL on failure (which includes the "record not found" case). This *struct utmp* is allocated in static storage, and may be overwritten by subsequent calls.

On success **pututline** () returns *ut* ; on failure, it returns NULL.

**utmpname** () returns 0 if the new name was successfully stored, or -1 on failure.

## Errors

**ENOMEM**
: Out of memory.

**ESRCH**
: Record not found.

**setutent** (), **pututline** (), and the **getut* ()** functions can also fail for the reasons described in ***[open](https://linux.die.net/man/2/open)** (2)* .

## Files

/var/run/utmp database of currently logged-in users  
/var/log/wtmp database of past user logins

## Conforming to

XPG2, SVr4.

In XPG2 and SVID 2 the function **pututline** () is documented to return void, and that is what it does on many systems (AIX, HP-UX, Linux libc5). HP-UX introduces a new function **_pututline** () with the prototype given above for **pututline** () (also found in Linux libc5).

All these functions are obsolete now on non-Linux systems. POSIX.1-2001, following SUSv1, does not have any of these functions, but instead uses

**#include <[utmpx.h](https://linux.die.net/include/utmpx.h)>**

**struct utmpx *getutxent(void);**  
**struct utmpx *getutxid(const struct utmpx *);**  
**struct utmpx *getutxline(const struct utmpx *);**  
**struct utmpx *pututxline(const struct utmpx *);**  
**void setutxent(void);**  
**void endutxent(void);**

These functions are provided by glibc, and perform the same task as their equivalents without the "x", but use *struct utmpx* , defined on Linux to be the same as *struct utmp* . For completeness, glibc also provides **utmpxname** (), although this function is not specified by POSIX.1.

On some other systems, the *utmpx* structure is a superset of the *utmp* structure, with additional fields, and larger versions of the existing fields, and parallel files are maintained, often */var/*/utmpx* and */var/*/wtmpx* .

Linux glibc on the other hand does not use a parallel *utmpx* file since its *utmp* structure is already large enough. The "x" functions listed above are just aliases for their counterparts without the "x" (e.g., **getutxent** () is an alias for **getutent** ()).

## Notes

### Glibc notes

The above functions are not thread-safe. Glibc adds reentrant versions

```
#define _GNU_SOURCE    /* or _SVID_SOURCE or _BSD_SOURCE;
            see  feature_test_macros (7) */#include <utmp.h>
int getutent_r(struct utmp *ubuf, struct utmp **ubufp);
int getutid_r(struct utmp *ut,              struct utmp *ubuf, struct utmp
**ubufp);
int getutline_r(struct utmp *ut,                struct utmp *ubuf, struct
utmp **ubufp);
```

These functions are GNU extensions, analogs of the functions of the same name without the _r suffix. The *ubuf* argument gives these functions a place to store their result. On success they return 0, and a pointer to the result is written in **ubufp* . On error these functions return -1. There are no utmpx equivalents of the above functions. (POSIX.1 does not specify such functions.)

## Example

The following example adds and removes a utmp record, assuming it is run from within a pseudo terminal. For usage in a real application, you should check the return values of ***[getpwuid](https://linux.die.net/man/3/getpwuid)** (3)* and ***[ttyname](https://linux.die.net/man/3/ttyname)** (3)* .

```
#include <string.h>
#include <stdlib.h>
#include <pwd.h>
#include <unistd.h>
#include <utmp.h>
int
main(int argc, char *argv[])
{
    struct utmp entry;
    system("echo before adding entry:;who");
    entry.ut_type = USER_PROCESS;
    entry.ut_pid = getpid();
    strcpy(entry.ut_line, ttyname(STDIN_FILENO) + strlen("/dev/"));
    /* only correct for ptys named /dev/tty[pqr][0-9a-z] */
    strcpy(entry.ut_id, ttyname(STDIN_FILENO) + strlen("/dev/tty"));
    time(&entry.ut_time);
    strcpy(entry.ut_user, getpwuid(getuid())->pw_name);
    memset(entry.ut_host, 0, UT_HOSTSIZE);
    entry.ut_addr = 0;
    setutent();
    pututline(&entry);
    system("echo after adding entry:;who");
    entry.ut_type = DEAD_PROCESS;
    memset(entry.ut_line, 0, UT_LINESIZE);
    entry.ut_time = 0;
    memset(entry.ut_user, 0, UT_NAMESIZE);
    setutent();
    pututline(&entry);
    system("echo after removing entry:;who");
    endutent();
    exit(EXIT_SUCCESS);
}
```

## See Also

***[getutmp](https://linux.die.net/man/3/getutmp)** (3)* , ***[utmp](https://linux.die.net/man/5/utmp)** (5)* '9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&[](https://www.admaster.cc/privacy "ad")[This 12-Minute “Trick” Relieves Shoulder Pain For Good](https://tracenep.admaster.cc/ju/ic?tn=2ce2e6e33746b4224011d22068a89c02&trackingid=baeee06f7780ee02442f271fe5e4ba6c&acid=35131&data=BxvsOY2JaoI6fTN32zMGN3qZ71XM2S-DSdUXZB-9AVYWlRfjosj5PQoJOWEeM8unSbeXzza6k7NW9Wqn8vbiBXprfSKvIgpX3YqMvM6gdK5x7M65CUUg1F6R72VUW1acXsDYoZBbNLBpV6f1Uf_ThPHIbOEWhPlKjtnGL-7Wa7kNa10nxNExqrYEimIBH30AFPC316004hZ3qpQBRklEahx2q52itl3uAcHQfjwVdBDIWZYLY1nwELYEwOJ7k2PFLz5O6Fsu-RZ_ljvQVPJBuczEYG7FHUgYcmJA2AI4LCjeuGkYVIBiV6leMCkmlQPyOGLuQuEDPAljRXSNVnRAKsXGb8CGYXSMgQkPUYoXiT30iul4UFZT9_Y3QW7JdxOoNoCgW6PvnmeUgkgZL8xQsPkKVIWKGRHaaNOPRHsq4RoD1NOhN5xTPMKQYM-SJeMEdYyIIXYL8xmkF5bBT_fk3QiK171AZUFlAxhObPmnErjVqYk8zHHeJwsp_0QjTDvNFKKDQHRZJ42ELjGP-rkzMVM5GZ1UhE6qhEohiJrOgv9dvLxaqLZ3BYFDT43B2ZEIsEETv7UtrXzw8pLX_edZoOmfR_jsYU-_BnFw2_oTVu8MkIQrM--RmrbocQezMi_RXumvc96kI4WYCiUzsevsbr43burIqiI2eI8GdnrGieLptuvSxUeqoRThBmOoQNazI3mMdXpvF1Ap1ZA433Vcut38ufxKftDiq5BN75ML213tDwvAOC92SjgteH2Tui41oE40V9hIW_s18-QU1kahMdVHe9Ur4wdJZWJyKe6d-1XRQijQE7epL2cwSxCOP0m2Dp7MQUj2xl9mFvHrzdVfAllvRw2RdTLBP0KH6Ko5XuYhyEqvFhvpE6PL4CmD4ORaiAO7oGLyd9nPE3RNKg9LO0n2FLpnIRqliSXw2txOt0wdmeYGtXwxHkugkzUL9lPPEwu9MMjwMoF5gKSNWTrOGiiAkDBq-eNL8dv1ZJK6xzsgCZPOoJ0GndmMGxSHU0sDj9Wk5g2EBBBh1yiSIwwNtkakdX4OTQtSq6AD51CtXDU9dhZJM2CSntmYZ_Q57o6uClhucM0E0FobCNfiIhJ7dq0g34sFJLyKjM1QpPuWo50uCYj_TdlOUXs3EC4R8Z7WkrYkfSgUqfYePCLYOkz1zBlZLf_lOzUPIBUWRmcCaJOETDK-kp9Xfaun4sa4oyyRkSxclz4ktZSP-siCFypQs0suw_QoSiDmt2QnAK2OWilueHcfs1iOZDT-oO0CrPWDXxr3hrajb_nTI4I0-_pdr2riseLIsTIL0FdyZ0YhI8gSy-2DPUFe4CPPtEeX_aO-B7NBT8RfsUgxcVjECH05xEVPgdIcbFeo59EKlidU7SyYQXmeADSAXP-YNgbMfUhRx7RljTkIHM0DR8cq2wranxYsCY3_of9Q0GLdkNXhXj9KBXUxlOGNcIFxrmP51IxeZ4-7_RDSu28MOWBR-__yYLJvLNVYyk8lCkkYcSaWoQB9TtjlRABi_e9amIWP0XXOg6hFx8gNWEtPRsXnfUDZr6frAGVwQ2vCZiyaBwQPsC6qV0-eR8WLuoy6KWAzqHavzOfBN6S2KKOks53ZW5PJFv9EPMQvlZfMGKVvhUOeP0U03YD7q6O69iqHDGBWC0o4KIXeaCkfTHoCSD60zav3Dg8i1WckWV1PsrpbfgdbOyyx2GhU6Kd8ekdvZC8N_T3I-6MyknNleBITA3XHUDMn3EUFvTgylN3B69QM7veZS5P1k9LCljGBwJ6jcL7quWSKSt2ru1rRHOnmmk7agwO60AIVL0R3DQT9aiQEb_F8rN0Ra8fpjmzVmrJbovZMGwydtt9ifEheVoZI_GmET1ll6HcIAqv5m24TOu4QTW6QqMqSKzgh3mc_z49VM6UW_94tvJZWiu0lwbQl0_NL050N8ZAhQQZr-ZiiPNzHT-YjMebw6bfdZirnNxWZ-Y7Zk_NfTc4AhJEjL3evgh63yfaL2eMPPNRbmpmksumbJpLODycl3qfJlVmPmzw0b5Q4Ebul7YXkRDUrMkw_5Qoko0aRBRcBEOkQLcc9zJNR2lUtAvM0wWXur3twur4i_Bqf9eK0xki30YPQpwp1hmu4InkVLxR4zVKd8asFcDScCWpcK7V4Rh6Scr4Ct9TgeRH8CoEQ6bZuDQq6xYrbL4cJGG8u74V6UjMgFVaLp9H5obNUOqKbCZT68bYEUDY1-g5y-N6RE-jCMB1Iu8ZZgpAEnVm7QQ&uid=mid_8e06cf384139d489573696f2271e8eca&mguid=&ap=0.012968&tid=102&gprice=NmHud9nfbrc19eJQaspVlkq8RCBW0tDqtGseLYRPS8c&campaignid=4849826&google_click_url=https://adclick.g.doubleclick.net/aclk%3Fsa%3DL%26ai%3DCJK7Yv34CaoSmDbrg6tkPi7qYuQyltoSEe8z8yrWgE8CNtwEQASCHifUBYMkGyAEJqAMByAMCqgSHAk_QdRi-KUWGX84Ild6QtNBsYSb38UFv5sVhs5CwQ-uGrY9Nhcgg1kiOJdQEZXvXovokLNgQrq8dL3TaT1NZonCr2rINCppOXWuGPq-SG4cWWs4y_MDnD4XdjUj99fhF3yA5MLSgDgAwM5rdRsOCgffLJMTvV05HX9lQaVz34K9Uu3oUlLxmEdt7eSzGLd0IAyDCFtONGkAYeEcOrprESckKqErwTyRjp-aZkEDra6iZZBPIZoh02SSTWxTS9KRFdGyHEoevvICWPZddFYMkzGSmeoM47pZXzeEAeJn1ZIjALofanO4X1ooEKgbLzOHZ8_SD4UuyI19iSv0lEQhcxjmUU3qn93J3gAbU6pqSkM3tmd0BoAYhqAeT2LECqAeU2LECqAeV2LECqAemvhuoB5bYG6gHqpuxAqgH_56xAqgH35-xAqgHrb6xAqgHv9OxAtgHANIILgiAYRABMgiKgoCAgICACDoPgECAwICAgICogAKog5AQSL39wTpYpcSElMmylAP6CwIIAYAMAaoNAlVT6g0TCJmJhZTJspQDFTqwOgUdCx0mx4gOCdAVAYAXAbIXEBgMKgo5MjQ2NDQ1NjQ0UAGqGBcJVeOlmwTAwkASCjkyNDY0NDU2NDQYAQ%26num%3D1%26sig%3DAOD64_0N58L9vyWgunHuzGDasXmwcDrHTQ%26client%3Dca-pub-5823754184406795%26adurl%3D "This 12-Minute “Trick” Relieves Shoulder Pain For Good")![](https://tracenep.admaster.cc/ju/ic?tn=2ce2e6e33746b4224011d22068a89c02&trackingid=baeee06f7780ee02442f271fe5e4ba6c&acid=35131&data=Mwk3_z6itK2TCf8sIDuVtzp_3QBrOaaJgOFySDdr1EA20V_H6LHuu-V9PzGDK99nlYUKfh4Fxl_zIEKyZ9GRHn574F51qdl55OxJD9kL7SvzYPlxHYyO2unvBqlVjJbETuRZT3CElDIg1gkXUte-dxWvO698j6N3iS_Qch5j9UYoSskTE-eflz79xRF-AVyXfylJ7Nzzvt5uhK4jyuI_2LuTspQ_brg9Dsi_qsGX6c3U_ZsltefCebdUXJIV18t9HjP-dL42JEM_ahqIyoS7qXsJVNRy-LzHPvYPMyizO5Xl6WVzf7X3zPepmMrj-kRLPQsaG79lO0QD96GwbQu4Oz1G8naWEpSN1kB0s4rG1wk7c-adg7NXcvf33giY1GDg4YpDHiPy00Spodm1DL5zWTRfx1JSQK-jhKs4gaLTCFK5YR-E5kOBoWcCRtLqpGl9N02wfZ-KOe6TGlHvErwGbelQftAenUhZF-rRluQyp2WPw15Aagl0xnK2-IsCvd0wXj7jSY6CCivjy5XAINL5_JVyRVQ0teboDCC8n4ey0pRuUqE4v5MgLAt-fjRBKEMNNRWJX30H-z_yQZOQRUIFw3rJ-04qECqPrFpXUOV4mMARjlbjDq419stmtPEV1mgTNVujxDdb6V8iMFppwNt4dNcEqfzXb_IeKeBS2GsUfC3g6JjWhHETWmDKL2bOIpyEoj9gfMI6Vig7sGtaxFMb-0RzjeBKSA6P-hEPa9k2DKUNdAPjoXtvbXfUOLJnpJ0BSsrqrbFs3HdpBk0eMfElq6Dv8lJ36Q-feP9L8aKw0EBWfu6WsBg20cIeV4mjohpksYsqVSKkXncX7VX0hSpdnh8wEsOPJHDMnYJki0J7rIP3OtvRIIYnKsWQPMFT7u7bno_muvEJXbSbJbqsDCJCwffQGJmCFAfstPC7DMRHIQijGM_84G0xYAbJnP_n7erKL-L6Wk7zwDdWaZs-h1MdYRdBqlQXUWQQ4XpZXducnd9zxQ9jS6YXD3zMLReggaCKbYe68WIwYQk4CCKo9x-3uzD3ttEF5UJP2vWS-cFy9G80dC7l3WCa8t-SBQbA4iKuUz1s2iWfQL4qwOEd4ksGIe3-WQqISStrchY4jEe6JCQK7XwG1WQLNv_JQOA2xM2jfjlYhR9j7hE8od7Cw2tmNkquCoH_xPiVNF3qOwVlI8bVXQnmqrtzUOdfDxasor5Sdi3aVy4Lm6uFO4RBJxp_924EWypAfMi6RlDQ1Gwt3ZAItaKr8LfCmxaZsUYPmTfzjb1YYvGc10z1bZeeP6Jhm0YfGv0gxIkCP4FmIa4w_C3csX55oy84i8jyFnIuO457RfA9EqViyGcJz-Yq8IDhDIgOV0E56WOmMPe69vRL1VJL_lVHOnghKhQCEUxAfxmTEDynEpxMv97T86hIetdMEFQobIEpKT55doS-K5AfLnLLRpq-mHMuPm9nEPkoKa4jWVGzPoW4aaiKLrEL0k8M0WdkU1zvwcHzMbS06VC7lGJqlNQtXi4Flw9221BifDlgLmQWSOl97fzrdLbeduB5UFF85egyBKQ2ZghQ4E-kn3ReKEP34YkKl8DNUn-JxLDc8jvOFMea2fhtNYMHfJOIch_FDgYTpyhEwY4DgR6T4QG8EDbSZLwxOMSazjWDym4xC8hPBUzdgyYBjxlTiDRVhCKrxfskdefrpmQb5FF1jB-PUh3j6HBP0Au6rCLO36FqHvWjNA6qO6BDfEda2b9qkg&uid=mid_8e06cf384139d489573696f2271e8eca&mguid=&ap=0.012968&tid=102&c_sync=1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaRT1j1WpO5_YvmRz3dy5qgS7-xMFYtTtp-892-qzgPYhV1LzDD4V8cNzkMCeZHWvnFiAF0amMSGOsQZvJv0FRZRfVF26w)