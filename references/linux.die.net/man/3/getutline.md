---
title: "getutline(3): access utmp file entries - Linux man page"
source: "https://linux.die.net/man/3/getutline"
---

# getutline(3) - Linux man page

## Name

getutent, getutid, getutline, pututline, setutent, endutent, utmpname - access utmp file entries

## Synopsis

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&[](https://www.admaster.cc/privacy)[![This 12-Minute “Trick” Relieves Shoulder Pain For Good](https://imagesnep.admaster.cc/ML/6bde742944f7357073c9fb53bce0a813__scv1__622x368.webp)### This 12-Minute “Trick” Relieves Shoulder Pain For GoodShoulder Relief News](https://tracenep.admaster.cc/ju/ic?tn=2ce2e6e33746b4224011d22068a89c02&trackingid=0468d185d54d5ffa5e7f7c7bd54c0fc6&acid=35131&data=tlw-MPkfLKB5FYxCLKnFBnLqv2M9E-4ujEUxfGbpvR6FM4pbUPkz0U5pnXkKTEDHipIwHzc79rp29AaruY6PLQxDCwuoBxZub-3pK9QT16pmjOKuWpvhb06t0b3HCKfJlhl7Pq5yewJt1EEm8f3HZ51Pq8SPzRVYbQAAJvmw9gBJFFBUwT_BepnSODj-_p_AGmmQhYmgDqFqZkcPeuwkyGYnAXuptueXeIJ3M1G_nRPgj_49FYpgkKFfFMscKwdCusSMBkGNG3PE_xipI8W_3cfg1vRYCrPcD5aqmKCN7wnSEDZYODNy_aLLvM_Mtq88mOIVDepp0S7AS1a6385lg8r4pXd9Ak0OH4jTSURoRUtaqfya-FLOAQFB6QNDoZz-faMhtdDf6lxawWCFj4kDaNILZn0p-dT28jltM9Z54Ph07S228mrasNWlycwG_tdqF2oS3OX9sr9hJgz9FMn-r9_K76ULBEh8Put7Yt6KUYk9mNDr7AArDMW2Lg_vk1sW5j38FD8oceXGM21QKc5Fn4yX5wpAguYc956_BPnKAwOgSOJ_PenDfMilt9vYgF4oRnOmr3DZ1Mw3ijCdmnORyFBIPX4IDzI0Jh-lsZoZdX9fVIzyT5z79-uu-Tdfs1utVE-fOsJ4h7wB7r7qPkYVgPCgsrzAgsRQlz0qH8EVqS40g5x_gxVQOZcTYQ1sK6iBh10KMRAhXOnOYRlIvJ55cEzXEdLd9Hl7M27CMMWzzSrf25VpsH9fhAifxOTYzfLyU0_S16KQu0MzFKgJr46jBje4CwZZNDr0DU-t1pKn7foCHBqzyxEXeLTXWqJhbOfftauIkIRRt7ER-LWcnDzTXc038FvjpeUde2cxFRWsgsuD5fgNYv2Hs5tbJAyMnhIn4uNeGsrxn29G7Kj4eWelsU8BhjrXYXsvqRoqrhhcGHL4FRCzr_Mj7C_0yhtVwN1Wrz_YSU4hywlF49d7kHsT5EpDvzJx6DwIb7h3Dw6yqMG5mcHfw6IX4JwBWR6LoXfw4cOPdFdQrGiotvMXP3C3EsomK0ioDRVEp76xzQ97Xzm6M5K2GIC-hxb4X8fLppywBZbsDLXyc4EFtRO991dSjLmxozJTmIx-qr2B4l1CZ5GRAKSeBYX9caY19U-ZnWW86b4DzLaD2iggQ7Lug-CJ8jwId_r7rdpmEAZ4_6XDgYX_kq9Pp4ceOa3eoL3h0oNFHwkmN4uBuWkIVr4NAJU-3eAHU41Z7XJFw6iutzHIzNrEYtFResp5plPCZxvo1lQ2Q9IbBRO0BTfieDuAl0whjuEwtIPVI66Vn_c5t2CFySKrII18mSkip8de6_09bCVThdGboQCFcFBh5QXpb1coWaleqFYjSqrxrURwcdZqsQwOt7pJ-rF18qrWIY2DUnsAjToFzZ2U_qUchgGWJUI24I0NWjmSU0xJzYIIBYPrs3u2fH4Ty-nn-4RjU9hqSUAHrBHK3GSBPIlY-5DiVgM7pO5PMvfA0hcKq6sxoN7WMQKwsAjKJLQQyMKbvbptWv8PaSIYqsdZySt4CnuxpJ9ab_h_oNKV9n1jHeJBLkE4oIYUrA_Od8_BsdAmo5bgd3lspAfgpAqNjjlsN7kYEiSfsaJvvmyQsSxr2D-6iGgdCVNQmQETA_JZGzXSagQ8GXQ-_Vo1UVGgV93lghRcQAcIawjhHVRN3jJF4aeK-tU_wDQ33s6nBcmSKdsGx2w3xl0j7FZWMpL_jKRgiUcrkbc2d_u7lEp2WTFfd5KPaWGX3YIOeqPJ9Bu9sCdRvZbDy8twsyDbSC7k4uT-CKIJl7GSUcpqfLPOLBkIn_tmJZhQ1GhLsy-Q8f2vx36y1KFK1TJN4-mc7PmZSUfk_0Z50cccWGZqrFD4ALv89xlETfZExZvbT7fLzbm0OfszCwzyX-k-3qcqI9B9hvf3kY2vE-Aum1YOWXW1AMQSuztZTDsCp71lOt8DCy25dxwP2fNHyYNJbS1mQtF_xe3hYfUm7aGiTw1FxNISEsPlLT4CZbSwkbFo2BANFK7zUa6s983vBUaXdR6334YaZhwFXjnhHc-oUi7SqZv6zfIDadLyFLwezy4bpsNLXbcIdC8U4tePYzTNKzGrRAsM5Nr6JgL42Ff8PA2q84z9lX9eA2tSCcsg24ZPVSeAs2QO1mirhLty0iWAEAQIgxPHg9fZ9rV5JHwDmUF5fzBdRYf-lPxfxUak2zMS6hEIcf5JBuoogAgv8tiqIKHpQ77RkRZAbmJtiLYj9Q&uid=mid_8e06cf384139d489573696f2271e8eca&mguid=&ap=0.021913&tid=82&gprice=oR49VZ8Bw7DE3dIKPHRXji0fmrEiDCUHhEDd7kky00M&campaignid=4849826&google_click_url=https://adclick.g.doubleclick.net/aclk%3Fsa%3DL%26ai%3DCJ_RLvH4Car3WHNmjkPIPr_i2qAaltoSEe8z8yrWgE8CNtwEQASCHifUBYMkGyAEJqAMByAMCqgT_AU_QphHLCbo6yDXUEl7QifYbOdZ-_8ew0zFO0UXttYM8ndvuPLdq2fVcLoEbmbsVIczgOCGYPzad3_bwgJBeL69ZxxYMuw-f2I6UTMcKb0RIJdMi05hl6oTRJITxGRhT4uG5_OpWm5nADKtWAH8Mvzu2JzgvkTVNloHlWfSUiVahdKaLhJ5nETKdUarz8iH402PIuA_EgPeM5p45ur_A8dEG5OThtLrMySzeVpFurC1JIY-YHiLdZO8AB1cTVb6l5G47eXmQQpNzQxXl20Hz9hPhZilG9hyzvP2-VTIjOPNWmFMi--Qs6DAwNE1FWj1mPU8CDgKgna6RDLUXUF9R2IAG1OqakpDN7ZndAaAGIagHk9ixAqgHlNixAqgHldixAqgHpr4bqAeW2BuoB6qbsQKoB_-esQKoB9-fsQKoB62-sQKoB7_TsQLYBwDSCC4IgGEQATIIioKAgICAgAg6D4BAgMCAgICAqIACqIOQEEi9_cE6WMiG3ZLJspQD-gsCCAGADAGqDQJVU-oNEwikqt2SybKUAxXZEUQIHS-8DWWIDgnQFQGAFwGyFxAYDCoKMTg2Mjc3OTY0MlABqhgXCeomMQgEaNBAEgoxODYyNzc5NjQyGAE%26num%3D1%26sig%3DAOD64_2QEgi8RUmM__JVL5fjKFQ6IYxdyw%26client%3Dca-pub-5823754184406795%26adurl%3D)![](https://tracenep.admaster.cc/ju/ic?tn=2ce2e6e33746b4224011d22068a89c02&trackingid=0468d185d54d5ffa5e7f7c7bd54c0fc6&acid=35131&data=Dh5p19nKQCO1KhDx2XQvU6OhAideU4gJ0HffAjXZPEQYWwtSsKyhFTxP0xNxLbSPgWMkwiLTJ4_79WSycCK7XFFdMugKQVS8NH2GbD7NL837Gxv4FsqA23KYsXfxUYaGfBknWxVm8onP6Z8YBMx02snkkIg8Qlfu29SO-iQoa2TH_J9TI_dS23MbV_WQ9OEwjzj34SGNbEwzqjgOCJ2EQ3McIVqqJmd-phjW84vh97hOS67B_rdtUx7oqTHjn-oCq1bNg2iPY0yOK1w9P2ng3bqZEsAj7VvsHHnEfE11ySWKjDX9vywgocz0AyMQogmG8WjBJ9TcZwZ7pI0cokqXnmMXAOE9uZFxr40EoUq6kM2FAMYc3q9urIBjYVaLulg1f7O1mlZGw8Cq754aK1I0tTj6kCIpFo3egWoJvecwaf4TEC-WVWh1vLXVHWDLBBWeAaIUQPIL13-ny0ZXO8HmPvLaNGuPDbFasRUGXT45KN12eNoWn36YwEIrHc2Zm_BuGGChI3oj9sSWIM7KAbJa1MxZkJuK1vy__9fwjGEtthD4bY0d_c-XY_wGyY1jDYp2cHy1SREJvr1CTc4_c0ja_-IXhJ9k4Xu67Oyp5lXgOaUnCcodlEUmDCL47CoL4mxPE21Tk1b4n--QIrbJeqZWzdNVrHkvcarFBXxhYdmrx5v_SklYLckkbg5RvtzLs1ZsmmZMHxqEkVFI0jJ0HBnnDzBI73FeSbJFmWVhE8UKVBRjwu6MVdto78fCrMgCpZCwsR-fiGkUtAgJkkP99dcAjAkzYgqHGqzyK-W1fkmDfQmotpJEjT_3X1HgVMl2DYcUMRxmuQpBcQv10NEycooVSUks7TBwY3IG5GUSHmt7r5V7X_JXPFXr97SjwqbGXr0t9Lyf07skuYlomNPBRbrpbUUVxyemSneHneKAO0ieBoYHVMUp3gR5LGhfCxjEyshBsURZslPP8W23sjrQZIBBVtkmyAgEmiO6XS4bwvxVskPZkDbhEIhG5dY-XQV1kchVUFc8Ivs9pnCYduFDlrkM43yfNT9z_Zvk-4PhMTWqtCGVSj9CYorkXuXG7kcRfA4vu0GqmIXZQFFpdvLGkJQGimVpFU1dgzmctPpVPaanlJ-jYfmvBE1JYfQr2Oyb8fjYitCZcsdoTWsozQnONwOTeTRPsq-rgTL6LEt9t0Db9zE7XwD0k8Cv5vA4HHAU0XdmCW6k5Cbl1BF9bQvYlOn83CECZBbnIv_Psec-H88En6VPFbRqGoB0vm0h0J7OW0fsQ9UVmd8FTnz_s7OhMfCbmWORf2dzQnqCBZ9FNYvePvJKLi7vvD7d4vUAW_J2Ke_2vfjY3L-0JAHficrfbbCSW0Xz2AHRelrh79HmXJTmUV7g_avulVi1ku3pCpyHs99z2e7a_ZPDmQkbuvwqx8knjsiTBiSk8tGIbnqjC_WfMBMXKdxnI026mUgTJBv5p5SfQqqFFIfBB393MyL8Fk1Nvz6eKg6o-GkKYij34ILJYOLfiXSNUMLq_fXT-7r0SCFWfTdjg4xLwgvqPuWONZ3SAjWFFt1BOOz1yQ1edb6kH5J9sJTPR81TEhjdza565lwBkk7YLTD12vNSCfr-_27XHv2k_1VdxW_s7YDje6GflWByiJF2kqJyhrtct7AEU5yWaCXXzljTx0MyB_XdBnxI3nuMs4QfIKq-leyvwdhx_Dx6iAqiMAGKLoxUkx61ZcbGb6t1XmxAVLBr4sztEAyIPA&uid=mid_8e06cf384139d489573696f2271e8eca&mguid=&ap=0.021913&tid=82&c_sync=1) **#include <[utmp.h](https://linux.die.net/include/utmp.h)>**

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

***[getutmp](https://linux.die.net/man/3/getutmp)** (3)* , ***[utmp](https://linux.die.net/man/5/utmp)** (5)* '9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&[](https://www.admaster.cc/privacy "ad")[This 12-Minute “Trick” Relieves Shoulder Pain For Good](https://tracenep.admaster.cc/ju/ic?tn=2ce2e6e33746b4224011d22068a89c02&trackingid=c5adbcc9d2b17a188acde468bbb40f9d&acid=35131&data=sIH8vTqhR2Hn27WaXrK8JuXvJozhV5niX8KQwspUA2dmJhm0-BshYfalivPV8PqjU2qTMXuh4NotSMBTR9EFRGQQX4Vuy9F2KnqjZrOGzc9FRC0-kfU3VMIG0xnfphi2HTOeAoTMuAdq_PCneZ0z2W6PBa4oRcgRWHnhG9pfbOo1u4az14jl5UIvEHXdjt1MqHFbgzcrm_ZH3hFqCPxrWSefqWsDiHVApUaOcjvW0ulJWy83GDSvYZCMVJ1I_zXSxRCrYRjpJAuQN0ZW5aDlD8eD-Mg7gXan5cFtMzCSNSN6QqlAavnCMG7hYTLxF8i2pg86aqVHyVT5Z7a49OiZaCthIPMk2H9TJBDBl3EdGyO0B-4Op4AUubOC1WLEu5e_3-6378UClOdyVa8IjeX0YiweaH6w5yRIRl5Uip1i6dS3HzVNLpZWgGt0r6SlCnE_f_Nhi7-4JWfDAkcBkkLethKkQVgWUPu-G76y_75UWZse5o1gOtlpxsvyUf1LbasQhljLXI7_GYgtIUhhoTZY2ojqxiaina_lLUYpSvMyfm845XKraASZca8kIgg9GWlgYUBysxWICtM6n2SZbE5ATMMDEC4ZeP8azw9Iv5kTef9n6kV6D09dkwwx7UK3mcpKd2BOYF7fOHl85xJdkRku2QljdaKk8KVN5KGfKBA2ZXjDRsOz8GTZpndC-lXaqRwScyO2inhq1VEVVevPJdnitRpF_XPaDvJqnQj0BrWamUiOjWLGaajG3TZd89YC5X-u0jlDroKqXrGVJjmwceZAAaehZvmLaCcVgPIXRCcaoZZEk-Q1bdpqCHKfG0FmvBXWEphLc3KakZVlAegdb4zXMq4A4vvgInm8PccM1eaN_jytqKLmFmva_0QEwlJ7Mwme3cArP_7NPFJTmMwlM2O_Bs-TPNZbvk-2jukNqpEnRHeXgzix9OWgzad6PjQmAMGOZXcakx_s_lkIPcmZAoJEstEVAS0O8sZg-m96M0zxmpbT1r4-YxXpFAZkyUlur84jJBF5qxXqt7e75bVKlSBrns_CRR3XpxSn6kpM4hd-BzIz8FfbCdt06bBF9qNai7PD4LiowH4W-gMK4O4inqpICt0mKGkVdBwogiwUcen5Y_TxU-SvFHAFmETfhoQsfKjUypLEQX2c3y5dsKXZjn6guiC1cP_Styf_3yvuyk9r4pNKfGjkUWAcl_KvLA0ZuQl08su9UWoUneCzn0ulzLJ6EUblZ4dAOOP_M2ag84oKGFMI1kZEBCMXq0rOF2PDBeBUQkscRiSaDGToT0Dvju7Oo4N8PdM2mknKKR-cPzxilO6GcHVda0MXqk1ivNUMPCkkaVni60PUfGNnWAG_ILVmTYSjbOtQLX7tLzolIGZBiCjXNh2XokURBF1fZBCr_8FoQiT0Q68jq0046_ebRESNr4lFASIr3L4OelMIjQSOezejCNiOBbUhmjk-PHedHl4iahWnC5fzN-c11immf8Mr6x_dUUVJX61lP0dJiH0pqfe8WvOccbRjaP_fHChQtZO4RpVzwaQUqes2nl4SP-aM2mvviYh6p0YPU6jifMvOUx4sy2Ed-x-w8CniUCMBLI38usHxtvZDNC49lmc13TMnO8EnH1-Ot66nWswt3Vll4QDb831U-dw0IlrI7KmaJW3gtpgo5vL2t8wW0Tm_Zc52SlXOCUF871aZPlnuoA8WFJYX1NQcxy8qE0yeb0SFnakxQP8xxepy9JJM5jB_5-eSPSq0p5ej5xVWa6jUbAZuW2mP5pIe5S2u6EcuV4J-q_lWludCcoX9EDSPK9OJDqKUk7FQO2RwBEO8mfCdX2_8oGG-3x0GviPJ5up8qf03pY-Pu2viGe9WkeiTWVZh9v61LPw77siOel20bkprqdtaC2DHO0nSjDcy3vXo0k96li00KK2a_mGfdEjKE7rpT3QmFY7JtH3HBsjfiXzPb1NhZA_RvyuNHBtHTebd_602xYILXkIVyXnNrOHoaiDPAyA4kmR-_FF3_sf3-_4PUkVmW59KX14PfPtZHCicKCt0Wih5Qp183u97LRliFijFb6EDpciRUEBCp0-nH6cjVduV9gnhHenOlfZPZohdbV3Aa-b1TwnOyFpM3lGV6GZrg29PQXC-IWB9tQI6j3IQFCLLz0dhGMs8euASnlqnR1iEeYExdatDr8zqbyeJIEp2bQ8OCZ4tLVOQwInr9yEXoPw6Mu9kOBhZ-FYRaSOw1E7d7mGp_WgvtkpfBVT_RQAmY9xPkA&uid=mid_8e06cf384139d489573696f2271e8eca&mguid=&ap=0.010986&tid=102&gprice=QPUmmwpWiKnbw7l2CHLHCwaQYfkY5ZmlcmSf8PprQbs&campaignid=4849826&google_click_url=https://adclick.g.doubleclick.net/aclk%3Fsa%3DL%26ai%3DC9IPcvH4CavnbHqiFkPIPq7rfoQultoSEe8z8yrWgE8CNtwEQASCHifUBYMkGyAEJqAMByAMCqgSFAk_QMOJSj0TQ6AEA3DAjzSBDtF94xddQq8-TkgMBdKAZCOt9_slZCgggSz9L6VBtp6uc881kG8CpBbcDHAAONGEGUk6zVWoyZVLG5vS5Sw7byKQdGmkI4mpZfRzPL_fwy1RNKOZ64k0jKNdT8rN2cnC9RSKjAkfrSpT7bbFlHeglblehTTIXKm6UjJ-EuN4cQlqvfhRS-JADzD0YKBdRuj30r-v8hQSplkFNU1skkX5rmxPd1XR3lsUS549KCgGw1j66GOsTgKz02DGy5nL8IBD6F2MDPt7UTY9Jsc_Z-NaUoZZYyzlGojQ9WhOJP89kei3t024xneEseNRwN9htcdJz592yvYAG1OqakpDN7ZndAaAGIagHk9ixAqgHlNixAqgHldixAqgHpr4bqAeW2BuoB6qbsQKoB_-esQKoB9-fsQKoB62-sQKoB7_TsQLYBwDSCC4IgGEQATIIioKAgICAgAg6D4BAgMCAgICAqIACqIOQEEi9_cE6WOSQ35LJspQD-gsCCAGADAGqDQJVU-oNEwjFsd-SybKUAxWoAkQIHSvdN7SIDgnQFQGAFwGyFxAYDCoKOTI0NjQ0NTY0NFABqhgXCeN6FK4HQL9AEgo5MjQ2NDQ1NjQ0GAE%26num%3D1%26sig%3DAOD64_1L1st_ZFOxlFYA4jaBil022CZiyQ%26client%3Dca-pub-5823754184406795%26adurl%3D "This 12-Minute “Trick” Relieves Shoulder Pain For Good")![](https://tracenep.admaster.cc/ju/ic?tn=2ce2e6e33746b4224011d22068a89c02&trackingid=c5adbcc9d2b17a188acde468bbb40f9d&acid=35131&data=Ai8YX-aVP-qmI_6u5KOcLazI3ylECgCAOHx5DHIwjqLZB-lnrNV9HnN7tzVpQUrxaVV_17Qg5dgV5oSedGCPvR1CcAtQ3DmAdTj5olmFdfGV93gLtX9ObzE0-P52ZRtchw74FXjcabSmthZPkfPN0UGig2MHWk1j6JN3IsvlojQApZGMjs6FDkon6wCEWDAJYM4OloLWFnfjCTlVn8bmZ2kRAaXTKTLBsYi4eff1tmsPM4AinJQaGTFRC1Y2azzmXkw4M0YMprNVeLC9jfQDwvpmFboa4lAggrK_ohsL4weiQBkZ4Zv-Ums9fB-0tjlX5kwEei59Sqn9sqylMBHWUKWd4vRcCPn4m7k63_BYHGAcx_uF78iCa_XG49TsFmL0B2Uj2WV1Dh5THuW9xYIQapbNQ_t52xH0hyvi3WhUhvPjgEL0na6xAwPTiF6f9QGxuqgnegZgW4kU65oeWLY3Z81c7mqfyaCLN913hScctlIEtx5Al4fURA6htnukChadVaMsyOkdNyQZseF_OqU_5D0-443KpTtK49AdbiOOl04wZY8bCMZSbEuibUQp_Y8KzarfZeJs3rYqoQ9_ItIjvROR1nqs29uQUVLyBq9Ug0hkK5c-tgiq7NQ2Rx8HC45_jt8R1zOth3YdgdSHXTGoci2tDxfxBgEtCdHHFJ0CfCekeCoVU7ox6qTkGR4TtRMhBk1hB6u5nz_cX_qZxBNt8x3c_OL6j4oeV3GdlMkp9bBbOyoSng0exBQ-w6KaJR9lPPrfwAwkICGP4vMinAdQJej6dbz0SGtXjUdMKXEqWHf7qJ3eSNJDIw50n9bO53iBf-iPWumnnpxFRDdxbJFTGoixa4JoMoGrPeaY1LoZcVDzptBLmRBvTlKvFLAQD6viSHRLOD5knLwR6VqVs7r5tM_FlyJ1o9Wr7lcXq8mWa7pOgZl5pNHeMgM_COq70IYMadkqgJky9cDrfW3IvehSHyvODhKSiqoYDcXeidQK-D8zIpMvBnpxEblXoREHrfMrGE6YIWpLl4DqC_Z7Zzkn40bp0qJC3XcqoS40D6ShgDrrvhD1F529XPn_v1hqKvmVaa4_RJVx4wf6OFgnaT9uz_PxKcz9F1G_yVdaMOUA_84IlduVxFJeuNvofaoQd3cvQEQC1BWMAxl2chO591LuV2FRbt-N5OqwUv3f0TorUNvvjBUSwlT7d159-G2p59ksB0VBSbPTHBpXA534YbsYr4zdP4dxsTtFbubM7mzitDma_li3dxm2n8NBulAjyUXDZb7VvHnWCmEkFeGpQo6FKCKk0irdKnKduuTPekHryGX5wYT00fJh6WhLWK9W6lMMCpfKs7BuFL27vLCHqpm79c59MXo6TGauAvaTOHmzRgSMwZdXOb1s37A3hUzNwpL047M7weIH7gsdxa5b01kITnLUS_mxSPSfYc0eun7XLkcr-NOlVlQjGsK8sj8VeA1U_qU16ED79crFwW-Z0Jh8nod0A1qW-c_Fv1MePOkd8NMan5wAUjDrZPFBCKhVFHpJA4Jwc6Dj3nSVyJEJ4OqH6NS70urZOqMPMAydDxcueWi9GL-jGb5e1Yq47PVjAB_sm1PWDGj6yEOjcLFGAzF1TDBhAf62-Iw5EXs49UXf9BUpS-19FW9ljHTbopVJe5_f_V7bNRAdizEoAzdHmimutTBhsPKnCutOUbKNbFYwY_lXR0ZgXSHVk2BmSs0aQrAAEnR19iJoWhiaQ4TnMhthQQ&uid=mid_8e06cf384139d489573696f2271e8eca&mguid=&ap=0.010986&tid=102&c_sync=1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaRUyNz7Za4CsyZk77DvtIE8qnjtH0iEZOsQuPGTrxOjQC91lyry0A8Cl81XQUTa3Ht4iDSOSB6oJWAa6trjFnjqh9-khw)