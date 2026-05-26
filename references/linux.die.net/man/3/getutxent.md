---
title: "getutxent(3): access utmp file entries - Linux man page"
source: "https://linux.die.net/man/3/getutxent"
---

# getutxent(3) - Linux man page

## Name

getutent, getutid, getutline, pututline, setutent, endutent, utmpname - access utmp file entries

## Synopsis

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&![](https://lg3.media.net/bping.php?vgd_bqs=6&prid=8PRVCXX19&vgde_bdata=ejfLuMGvu.Fi~myJLEYv9.u~OQOeLvXif.FA~N7-mzj5ejfLMQOvfhF~ejfLAMQOvuhf99~jMG8OOJLM8OvHF9~jMQ7MQNvA.uF~Q7OvFfHAhhAWX~OQeLvXif.FA~j1Q7v%24%7Bj1Q7Mkj1y%7D~8EvqI5tF~ejfLfMQOvuhf99~jM+Q7QvF~e8QMGvhAu.f~w8Q7ejfLMQOvuXWf9~ejfLXMGvu.Fi~O1LeLvXif.FA~N7-ejfvou999~ejfLAMGvu.h~ejfLfMGvu.WX~JLEYv9.9i~J-MQvf~ejfLuMQOvuhf99~QQOeLvHhh~EQ8MNvA%2CA%2C9%2C9%2C9%2C9%2C9%2C9%2C9~EQ8MOv9~ejfLXMQOvuhf99~x8OvuwYKdj4a78aWAwdAutH%3D9~NejfLMGvu.Hu~G7OvhFhHuXAFX9fiWF9A9XWfhWfihXFuXAfWiFWF9hFiXAXh9h9AFhhHh99A9uFXWi9uAHu9fHhiifHfFHA9W99fHAiXhAX9FfAuWhHfHWFuuWhfFFuiiHHHWAAWAfXh9fFhiXHifi9uHAHAhXXhWWXhhhHWiiAfWFXXWXuWXuhhF~myMYQwv9.u~myOfEMGv9.iX~-YjMG8Ov9.9i~LEQMGvh9.uh~%3DVvAFXu~1GYvu~ejfLHMQOvuhf99~G1Q8QfvuiF~+GNvu~GO7vuhhWXHWHfA~G1Q8QuvuiF~8QDJkv%24%7BLJkLJQwMNmxz7JL%7D~jMuMLzMQ7vF~N7-mzj5ejfLMGvou999~w8Q7ejfLMGvf.Au~G8Ov9.9i~LGYM8Ovu~ejfLHMGvu.FH~ejfLMGvu.WX~%24%7B%3Dj8Jz73Tmy%7D~8GNvu~zQlvA~7yQvfX9-fX9%7CA99-fX9%7CAAF-fW9~7Y-vfiA~Y-GU7v9~Y-wYQvHW~Y-wYJv9~kExLJ+vu&vgd_bid=379014&vgd_l2type=weaver&vgd_setup=c21&cc=US&vgd_hb_audit_2=116211091&vgd_cage=4&vgd_oresf=one&cid=8CU7Q771E&crid=475646338&ugd=4&sc=UT&vgd_hb_audit_1=8CUU9JF8H&vgd_cdv=O3181&lf=6&wsip=170763683&requrl=https%3A%2F%2Flinux.die.net%2Fman%2F3%2Fgetutxent&ssld=%7B%22QQNN%22%3A%22Pb%22%2C%22QQN75%22%3A%22OL1EJL%22%2C%22QQ8E%22%3A%22AW.uHh.u9X.9%22%2C%22QQQN%22%3A%22P_%22%2C%22QQl8E%22%3A%22%22%7D&vgd_ydspr=1&vgde_ydsp=%7B%225ON%22%3A%22Nfu%22%2C%22GxNUJ7I1YJ4z7875%22%3A%22pJ1eJL%22%2C%22GxNUJ7VO4z7875%22%3A%22iiii%22%2C%22QEx%22%3A%22XuWX~%22%2C%22yE8O%22%3A%22%22%7D&vgd_asn=26042&gdpr=0&vgd_rpth=%2Fv3%2Fadcode&r=1778548423334&ybn_cc_exp=0&vgd_oreqf=one&vgd_wlstp=0&hvsid=00001778548423333006471948809011&lper=100&mspa=1&vgd_tsce=L1227&vi=1778548423903883514&wshp=0&vgd_len=1814&vgd_end=1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaQHqXOgqZFDkJJkg_aveq9Zvz3voM-y7E90Mizx3sUlG2dDxHNV8SMsXOQjnEPBzUavyxOD0p4gHPnmc6JohpUuYnsEJg) **#include <[utmp.h](https://linux.die.net/include/utmp.h)>**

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

***[getutmp](https://linux.die.net/man/3/getutmp)** (3)* , ***[utmp](https://linux.die.net/man/5/utmp)** (5)*

## Referenced By

**[updwtmp](https://linux.die.net/man/3/updwtmp)** (3) '9wuvb$&56533>!=|vqc)!273794&4*'76455ptpf/%72;27?45!=wu}a($160016>7&bgipf+!3=04170:%9aihwc)!7277?606'9wuvb$&03134576*>bgipf+!3=062650%9szqa*'7631??13$?ebkpb$&031031;5*>bgipf+!3=25>14;%9aihwc)!7253:043'9efotm(&2056474=&>`dopb/%!=nehu`/!361>5109&>rwvf+!3=37>00:%95u"]" data-creative-load-listener="">[](https://www.admaster.cc/privacy "ad")[This 12-Minute “Trick” Relieves Shoulder Pain For Good](https://tracenep.admaster.cc/ju/ic?tn=2ce2e6e33746b4224011d22068a89c02&trackingid=bf2f3262bb093369ffeb3e04e58dcede&acid=35131&data=AExTJc9OI6k2zZUJzuY8B1sBCiCMJnHG1IhpQtyA9posjsAsTq47bAzdWL2SBHN0MSMBStk2LdKeUGOnJEQ5VMcTVSoIK53lFOgw1xxhCwlmALeCvNZhdoSLlsFY4WC_YY6JNQjAxzOXjkcbUDnGZfHg916e1MvS-61DDKAP_0E9YIcs_QbixHwaKbFCHEwKo3iKbXkMRVUufNBxvvtB8JcM2fQ4Ig5X7zPev0KI5oA7uDIOE91OEeZgcouMb19dvDuqexzPddWQUN2lO_q20jEq-ADl0J0s1zwwC_HzjT_rR0Q3Z7Pxy9y9x-drc-5molgU21UXhOEg2ezWt0i-l_964CHmu0Nn9yt6gAEtmlOJn2DGh_wQI1NjC5kQ4YnJkEuEbuh7q-b_W_ZzyXGGwyLH1YUfyM-o6Vn9DkdxSzYE2dwW2I0-3nLDsGxGDWrcMeNEUAprd43qj6nDpf8Ef4XjANuXL-zp4iYCnH4R6Z2hrZgXWTcTOqBNrFI49S_dvS4yox7QFgUO60WMIcEXCZIAVCxlcuj1noBJoky-6CuofJR3b98nkYEOFrAb8fXwWiuSMr04OTwVyZ6Pd9MKG4xR5QlAcEBI42Z8jbgEbl-sQRx9GVNe6Did4RPU8OdJIx1BOZDDDoKvMqR-v-H08Rx_A7RIraYeHIUdzF2_aIX5PYdXvoi5KZ86u5fYikV8MmD_kLP0EWcCs3cmoB-Ojvl5LerkCAW2DRed19kM3yOWuspNySyOBr4o7pGHPXkL5mOmevnOxR06ETKzmGsxp2osXn--MHAg_IuCmNOSXqFk5WD5dksx4CLHZnNUnMQYW8-py9mNGPv4ssznymdNTkN4S5VaI6E09VHF-CI95K5tP5SI1bkIIi9X27AP2ZURieHKIcDl_RQ16G8TwMQXQzjvqJq-6EQKa8AOoHVGcccCiXqSqppXSZrp20VlGxosrTZwCxxJbjbQ3ZHtXyUMf4H9G169E2NcpxeBYIAk8C6LihoPdrb3WFKTqwDXSPYsaM4cLnRt7BEG1WD9sIr6v-M1But7MNcUE7u3kmNM3AXZxhzxYN8NzmIzFcEtWgZyDJe1marmxl-KOWise7GIQ6GON5QRu7BLETRcRp8i1gC400jrTChsjm-3D8yKGgzmjE-6jM_pV-i7BEqDxupwcnCq0yagGgfAMps__MNvVKtNSs-nMjM7asntBCTWW117CqKNhY5gntjNhfGeK4htwAkG9YAPLgEpWyvvfV38tUyGlltnZxlDKAcHgBb82M64EAGdTmGVQOO6MMcEaqZwMZDo6hwX-9XyOaLIet4OWvZJs9cnuZnk1k6ra9l7oYjpgsHyEvnKvGVCQkWmXejidqgyyJHvbeD_gN_YOyltd75sazchM001bs5tHz5m6WejLhcAjprUGPiirrAEEHYRC9xVtXQS9ufxs1QdjJI6vyNfND0H-_IvxGjuObpHST5dCPjfSOLzDsS4H5It0kguhTi58A2kjiGcDh9XQ3kB0wKU6Zb8JHoaeRV8gzNSYK9x67VyuaL6Cr6UkUD6m7-HWbJF3GN2v4GXRuhLUsAY4r7El7pfezrAUkf6M6IgWkKNzp4kanG9WJs3jeiynKoQNBWnJt-Wwph7FkPv8BjovL2evW8WLKckjpezkkKQW2zLhTuEo4T0c-zbOJUZeNNRyvvi2bi_jkA50WLJ5dFYKs8fYtHpLBqaVGxaz61v5rwejhVUFsEYiD1KThvUueMOe48JWr-h8E4eKxQAjaN2spSqWAgGn9nmebHJVFVfNmtON2FW-qPrmWrMX5gReO3Hnemobs6_I6w_4UiYqUJMYRPvobMGcByyyumIFdd0-gN41zTRCsOw3_3PJJRFMkxpTQghsbNuCSEgmjy-kyKgz1oaYqcPvkiBBhMET_ooqdoy2HMNcoHwQJI9x8sQ_UKV4U0QGGq3W33a_UdhlXfN3HMGdmqXOdD8keXIzsn3D86a1O09cZ3YOmVbAqoAqXgMbetefNEENRzqwiHtIeY_6LDRONmu_VKBWAkKf4v5IBFvPO0Pr7mi5nG5BtUaRKdN9-_iVQCQHkyu4dX5XibjbiqN4QvR4TKbhAVuFlByr2u8tI9Ob92c067s4zfgbFRTbK2GdJdK3TjGRpN3EJrJkBs1w9fWujVwN7QDQuhjgz0s7zXR4xsOVmIR3ekkU1f53Pw55uX8ll3a1y69WacwKueOALFzP_cgCXErMIZsSDQcCe0fOxupNYrIYh8Q3qaFHg&uid=mid_8e06cf384139d489573696f2271e8eca&mguid=&ap=0.016694&tid=102&gprice=_93mecNutYpwWsZIakdXIdHYJmlef-mSCNNQJ07GBNo&campaignid=4849826&google_click_url=https://adclick.g.doubleclick.net/aclk%3Fsa%3DL%26ai%3DC4URax34Capq9CNbe6tkPjNbR6AWltoSEe8z8yrWgE8CNtwEQASCHifUBYMkGyAEJqAMByAMCqgTRAU_Q3xPUjZ4ai_UjVW5wXFSwytByV5c_I1WQc7i6EaSz9SiAfOuZdPQbeL7OeKpMKxS-uF-xoF2V6Z8yl039B3Jhk6r3-tzQ4qnpVrH2zlazNjSlrbNzxZuWmdDtRaQ0kqR40bWZkgL5vBF7W16Enldb93AuIU8-qJMt5f9vuM_4wqwpoH3zfkoVmi11gW7MGZpCVnlG4Kkziyu6Mp0V6QWn3zC061aAkLJYLOCisK5dZYpT6d4-qdi0_xznSqcq2FE7P7ebYoAXk5vfu0bGkocbgAbU6pqSkM3tmd0BoAYhqAeT2LECqAeU2LECqAeV2LECqAemvhuoB5bYG6gHqpuxAqgH_56xAqgH35-xAqgHrb6xAqgHv9OxAtgHANIILgiAYRABMgiKgoCAgICACDoPgECAwICAgICogAKog5AQSL39wTpYpKPol8mylAP6CwIIAYAMAaoNAlVT6g0TCJnD6JfJspQDFVavOgUdDGsUXYgOCdAVAYAXAbIXEBgMKgo5MjQ2NDQ1NjQ0UAGqGBcJHC_dJAYAyUASCjkyNDY0NDU2NDQYAQ%26num%3D1%26sig%3DAOD64_0PU3u4F9BbZTonlCCvXyx9HuBvbg%26client%3Dca-pub-5823754184406795%26adurl%3D "This 12-Minute “Trick” Relieves Shoulder Pain For Good")![](https://tracenep.admaster.cc/ju/ic?tn=2ce2e6e33746b4224011d22068a89c02&trackingid=bf2f3262bb093369ffeb3e04e58dcede&acid=35131&data=J1cqsiQa6sViim7li0hUCQxAmwgNSKtnoDbBPt4CCqjNTBqso28tfDkaDT35mehIpxzwac4Wx278iMzAiCc6htmx7sa2taqijQX8W0bRA8-PK2rZ-M6p9--OHEX519dC063nyT-rYJIO95dZDDTCjvVodHWxVcoFoLOcGxIyoBuzEZmeUmzcpuF25JOik7Xy7LFzha86q6S8ifesI9G5K--A-LAS4SKtyR6n1PoKI5wMQzayYdMlcCU_JeOJhPn_Xp4d4CoarqqPq0iD3P7zC8aAeRA-KT38gqIiLY40hs_iTM_uPK4ozs9iYrI28FKWwvdNyidHHKz-EBwgA3_IPV9GZ9AkElGSKHsGYHHaPecUNbYBC80Uopb574HpZPz7qTGvEUNQvvbuO_MECcArLFjf0WrT9ym2O72466GHZcFtZuICrXdy3DuJ8cMpncFYLodovAaddvwGMrtvvt5ovSMKKF5UwcedPMo3Cf-hpLPsX_hFmHXJG-S_Am9-5RWOFxW8oRHbd4m4VDVJH4sjNRbUNJmf9mWLd5dqCE1cl0yexBJVm-ccE5AqthsCj6be7MbNXH8eqb_Dosm9f-u486xCIbhUOIwhpRqjybUCaxiKB-k9ykMlEuk3b-BqhgKv2gTzme6AYTpOzQhFjQbMhu5QM5sC2IbrwLihYQEqllzkPCnBHDnCGc-ZoqWGkagallis9L2dk2LS1s1kvLjPrUcHOYvL5OwLBLPa3V-fIL9Sv8RqfxqJriQPfOg8gb6xgaxbhbjXgesgt8GrGIMTULAcJXUPLEprcdRFlUVa9M6Wx0fueAKFtrMsjknRFq4mpE-UdOIRv8Qr9fe7u2KOtPL4JtRyvTyJ4Bu9Ij-3ggePR5it7JHxlYp7yftNV8R7itvYom8xNdefYv7doytd0CQ3iAHG-R4ODM-IKqzqpNw0iq9s5macMx9M-Cba6okJ1mazAjtJtcSi_GmFqFGn-ZwbjgfY4IGHERxas9rSXyb-WR21fKwY8Hp9tg7JABu-et8B-waYAaNq4H6Yp-HpwirT9fsMBhy6n6b1lifxZNaMYUgWkSWVO1UJFFxMHQgsxka7DMAk_ttCJbCxt6ZSnyjEWfnSFrhVIWEcEQ7gmJBtrbqP4guesMIo0hvafzJhZW2JP_y2ujIH_YwSfBC45khWabHRnTkTfDZgOAWQZqQpDIbuoEknSthS7uj0ykAwoDHbRLvYoOzalZiQAgBROK9NcOgTQZsagi2I4eCzw-OAR9pKnDxzOoq60HUpXvi-qn4qBmQfW5AE5hijqnnqEcctqsHuQ2EMAUmPQyRETFPzBHivUsWtl7eFhPVNg2Tav97HU84Xpf4DRGW2ALKyOZF5FyZnuG_UCcbNaM_K-98HQqeGdW6aOXlw59G7bbeeNtn1ZkFMmWfEwEvgb2ctOiEXqkFroTG0Zv1hWZMCZ-7t6ddbQUVT076XNrOijYLl4BQMrQH6mFdC1sAE5H_svLTFKX1DaONjWHUzxf0ggESvWbWHSwCyIzVD38x846H4Xj6zALufWlbvrOVJUQSMoriF4lbUwhK2EFFQSVeTxRw33d9sEKEV8-BXXIIiGqkPCzxolFT-BmbkhCK3fitwS1Ez1-3bTtiOCv1UedbFypWKCcERjuAlxh3DCdacnI_ZOII2xHcfGqUu1ZC1uEbNEvU--3_ws8c6by5qQ_qnODXk667irMCMY6I6sJ4K1Nj0LV9Av2c8riNjhEfRJw4NQg&uid=mid_8e06cf384139d489573696f2271e8eca&mguid=&ap=0.016694&tid=102&c_sync=1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaRaa1ASB9w1VuOQlak4edugx2iAL0B-S0ENLJyMU_Uq72iesTVgQURKBlbkco0vwIUbaC3Xqw-3j20odQNeTAKk32brlw)