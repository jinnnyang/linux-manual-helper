---
title: "getutid_r(3): access utmp file entries - Linux man page"
source: "https://linux.die.net/man/3/getutid_r"
---

# getutid_r(3) - Linux man page

## Name

getutent, getutid, getutline, pututline, setutent, endutent, utmpname - access utmp file entries

## Synopsis

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&[](https://www.admaster.cc/privacy)[![This 12-Minute “Trick” Relieves Shoulder Pain For Good](https://imagesnep.admaster.cc/ML/6bde742944f7357073c9fb53bce0a813__scv1__622x368.webp)### This 12-Minute “Trick” Relieves Shoulder Pain For GoodShoulder Relief News](https://tracenep.admaster.cc/ju/ic?tn=2ce2e6e33746b4224011d22068a89c02&trackingid=da53426887df4487463d01ba6168625b&acid=35131&data=nFceMiDtryZb7UyqOYP0fW_hdkw9XzUY7Ak4yoRquDMNdpEh4lGNn2KM513kFpzXzZN4JesOrwCbpF419yTXdZId-trHgeGHDTLLPhEvQ8Wf-fO2Bj11Cj3R89OMqJTevjzKAGL8mg3-80I673dlyxmJUtl2FVPGSOkjExDi1515X7FtVmW067yBvMaWlDq5OAF4FvEn4lKQNosVz9W5gPDQT3MWB4V06Gd5z3al8CGyRtqz7KIrtCR8_VYt6g2I0iZ8goh-vYj0404UKBOZQdTqLC8zVeEHcbH3cs6xC1uEzt7DiaJ7hzaOlLOoBH3wqY02l6l6MBco6IqwG8RbByRZ6NStEhWgmeskXhzG4g8f8-l5iTx1lsGlZowclXwe_DGIeNuVdK7IVQT_c68r-xmNUIV1vAnBdGtKc5Fy6hSY65ASacfvnxcDh37YmAs7GOr1Ypg2NYQKL5gkXhvkUu2BX3LKAnxefjv3Qyt6NA28Mv4IKagj60R7nOi6j27Ykzu8eSdr_MWKLpLS9Xpm_fTShLHhJcFEdfWCTxwts5S6_1uC5eK3XIAwd1pjkACN-mKaKxrhH5ocq3MkizbkAXIGhY_EYhyJs8iov43U-M0Qmm82pw2xD4eIeAn8CPYle7UJVkHY5fRZwLGk99fQiwmSLS5_L8ErDP8LV75P_OUPjU69l5CS3aedFiqshoua4NwiS92XFxeeK6s_Pa0qI7h-R5sXJLP4hIhdCI0hlf7tEt8C9KASBnq2n_B8yC9DxybYC6uMN41Jw_wpaSmOAFvafl2FC3jI1_3IkKSGVkDIvLdEJDjA5Qimg3soBvIo-vFZdtt2cvP20AaGcLFKNk0NGIracFDOCjCAttsQbGpSjkmu0YKPFh4w20hGL0fNRiFZqqHPNhYRNcKynH_7QredsfAsi97XWnU1_UdNaELW6fkSvU9VpdU_b6iA1fOqrtUFr39Ia86LTbudNwageN7hhmEOVx2MsSPLNh6mrrszsOqxg37muqDVcdNcjWOF_h6mA-R-yhZFNNPp9eer1vfG4bisEJ1gcz5FGqFEtR13yanu5d-xSb7ctO_Xx3aOR-hh7_mHUfvFwxxE6hLqGTcEBZ66R_ZxZfikiMGqPJ3FhCK9mRdZ2Jw7L0O4HCgb6ITj5Md8wSIuy1Q22F9Y0Iu4XNPaP8p3QoMZhm9JxVhzlvX5a_Y3qUjBImvCVvw_mgANzSbMTXQH_44UL0obM4EiKr_crKlj2M3_G0Z_zix1AfJEmYCx3DuYIaicoZhkWd0elYezTBOiMSXa4CkQ7kAXUlhw8UwB3wevns8oyEGTxCR0LG-wo1yIW-LqaIohxFb6sjazm8TU3VKW99YNX7rrseJ7thvIaeBj0VgdcrGswveOcg9nGJKIw84r2HSKvTm0YnBRPki8zZwrBrNRrHSg7HYVm2azYRyNVhuR8U9yGyOsDtMrD1N7OWu0CtB-w4ieyyzJCghvSapKlgDyxfSr1-Ibfh7OhpsLh0tor8EySLxLT5m2-6DLs7zSIC-s3X5lHLTDvFhJlAPTelUgxZk2_pUJz2cN969voOnGFTxhkm-g-PJi7jpp-AVhB_Iz-n4akOn3MXRvfXmbPeVpbxy9ytdMV6NLaD-rYZ5_Yaoe3eZTJ-RAnvgOiefImRIDda3S8OCw9OoezVgfLyBrdr5OBPurMhCwQwy6Dp8Sgp-xdFfggHiis2CfRf2ShO8X-NucMBgZB8ptEWC5Czv0MY-v0Ax8Ody3aOE_-SKE9IKaBhPletWPqObeQm21eA7UTyc7aweNFKhMaJGDisybO_smwpbAu0q-cCxASIQjbOuafjjUZKtEGgp-wexs9zyy6DETWyc73i2L3sTCSe8eEdSi-2oi9HEMF2L0rgMTH7mG72vz45WfeePIcuGg2PUDMP2V9x55JC0qa06ic40VVv3EA7-UUbhGGzhdYlnYiWRITeYzmJ_hyhrYs-TCMZzd-HhltHVcVvRPMeNPorKScCPXzkSZda29HNrq8nNcFmBERS7qHnEifucmoBq91F195wv8FDSumAp1WV11pQa9E37bH6yKYTdWTqxN4c1ILSIAH6eCvA1O4hndMxqBKbbHBl9cWmt3Ne5Uxjw5AlN_qYRK_Vim6e9O_0mwh_q6klV43UjoDbMGbJnxQEhvVndkvKLmpiGsI2IYLqGJ4h7aQe7WbZNiwlu2hgZaf0qqtFdnlzt36z0O8KsiCjdDOF1v51hJlOswrAlvuAoK5gsicA&uid=mid_8e06cf384139d489573696f2271e8eca&mguid=&ap=0.024994&tid=82&gprice=vtWBT8pRyPZ3mJVF_vSmIxiGrCo5LqPitw5c69ZWFHs&campaignid=4849826&google_click_url=https://adclick.g.doubleclick.net/aclk%3Fsa%3DL%26ai%3DCMFOcuX4Caoa7MJ-vodAP0Ji5OaW2hIR7zPzKtaATwI23ARABIIeJ9QFgyQbIAQmoAwHIAwKqBP8BT9AzYbaBxI2XkMMpoVvjWp9Uqc9vNt9vH-PwYuqosUlIq0h3kRQHDttCvDraaNe659NEsgqPhSCj3aKDtdWMl0H9KqQHkdUaW1zDGHcQRwsneaUg9Vu0yFGJn0ra4O_0CJnoZ91YKnx1Am1pD-1IJUKhYMm_un854qgfUZnM9a9vUYWv7x3Ocblhtf57IDhuH9T_8QNIxSPG1DH6gJf7Ob_OInJByjVtgyjW5qAHTOsKDChO5XoepdpP_0q2_76j8xUgN_OlxpWiD7XksC21KiA_MABnaWDdocX2eD34noPcdpFH8gWhzbtp6nOCCoxMc8ibRG08NpKyho3pZUplgAbU6pqSkM3tmd0BoAYhqAeT2LECqAeU2LECqAeV2LECqAemvhuoB5bYG6gHqpuxAqgH_56xAqgH35-xAqgHrb6xAqgHv9OxAtgHANIILgiAYRABMgiKgoCAgICACDoPgECAwICAgICogAKog5AQSL39wTpY-ty5kcmylAP6CwIIAYAMAaoNAlVT6g0TCNuEupHJspQDFZ9XCAQdUEwuB4gOCdAVAYAXAbIXEBgMKgoxODYyNzc5NjQyUAGqGBcJVeOlmwTA0kASCjE4NjI3Nzk2NDIYAQ%26num%3D1%26sig%3DAOD64_06EKQWsvUyHIOYmiBYNmPretNjxQ%26client%3Dca-pub-5823754184406795%26adurl%3D)![](https://tracenep.admaster.cc/ju/ic?tn=2ce2e6e33746b4224011d22068a89c02&trackingid=da53426887df4487463d01ba6168625b&acid=35131&data=17wtU-tsTQxpKLkZc_mIhZ_OJyJiB1Ih2Sw5s3R_gMaKzGyOlvxclJWo-rFKab7gFaPaAES_MbPuBjF1iSVILoaQo7J2xsQXysQ0ai2E4cko2S9eMZyGWn0hbrCEo6zDM2-iVmoxvqlBfeaFlsMtj0ktpKoF1ABcgKzLWkjktJR2q6UfK0cAWrUa8-Yv7d9ineaXcHoXcsDZ-6-7YmRADndaY5kN3vvwZZT_CQCb7-XZCauWje3V5Xn5R49ut1nAq-PBhoc4BVfO_GI0mGOGTmKKO-OyZ--AyMf5OepyZZIgY_qukmQMeVbosSwc1OmV7Lr3f6rBLOoTfDaiwKr_rbbyEVmk3rhR82_6jDweDJHeJ6DGONhDbQEa7obA7IsnOMvFtcPwwgndKmsk4DohWt3dPGltLsK1AmF6iMvpnK-H0_-fn013GJhHZo_wXvepQzKfHm7nTvIis_dEYiu62fBHf-CfnB5ty76lS_DjdoDKDN1vlOa7nh5NZVbqoEAI8Np9wiNNPPOP9tAIgIeQxVI-KC1oWlFbfS02SOyiR6hhvuLLr_V7p4OzmxQ-W_-gc-kSb82SIHvI6ry63kjicdqyPEvbB9UxH_rkvlmSmTw63Zn38B9F4h4e1fTtolf7VGO9asDFTPtoZIYzAPD0h1WuxfwAP9eVQxt1ucoRJIHwcEXYy6B_8KSIL0ktOcwR0XFcbdl40fBIZsCTMnb9_HRhPAgG-jbcB4cmwlFsY82_t9iY5n-URUvjGBZ7_8UFJnmNWE6m9MywchF1dTTgwBwl1sjFeOWwhHJDn2hV5T9BknzWkookI-sE0aLH7Ox5NM-BHF-I_Y6RJKpqC2XlN6mMuddv6lEtie4APgL5LjcA5d4c6NRuvFM1NoLZOILStCFRSrhfMmI3VTL5Yo_fmfhsVHveHqU7Tst4pd-EvfhFi9iVxoyQqUq48eoSQRI_TGyeBV-0ANiMynZLOS5ldoSm1ysOQEM-wT9SSUm9SREGxaKBuz1-qdA3qlaolQ4YSsIwFyzzz5YFScRVfRKXR4sDZHWMs4o_iKaS77fqpQcwwxeyDft3H4atTqw1Uqj0Y9_oitSXMfhSke6j3XMcCa5ViVIl13vucmk_s1KSIyHHzJkfy2Ll3tCnFWG9XBC2xLRiejCXwMDyhQguqE97Lmn0xhGYFCJa4CYJyWi_bFNFrqhRsra3kcKvB37U_Y3nt1QJ0IJH4lraVwrjIeYRI8PuI-XVhaMuiWHEEVr613E-X9oN6TySgLa3-JLysqUyne-wtCNz66Dta1Cm6cRGX34iaDqJeGuMMRP5PdlnyuRTtlhZ9QEdTEovoY4xE9zsFrE9s2Af9GO0Gsj4E31Wfsc8SVl3SKZhfefMv3GorbvZoY8rhckEJ8HsVF1fC2KMpoX4wwCw4KvpdhZm8sA5U4kKacTwbrdEc1WLm8tOmkGVE8O6-Y8InnGIA1BNubbXPzNDZLmGm20fHiQqZE0rWff56mNEYXVyLolOEVhN4bWhriuaI9NSgbQQrphnuw2T8LxBTvOTEUHF99aWNbjm5KDUAkOECKKCaxjudjoAx722cIzai98PcwI81v5gbBQfLDBnVp-2vyv9pSGHYaRYMfM6dEQPVhO6TDBUcezl9Wif0_vRU8vaZKxNey8yc5qa3Sd2hImZ1rUdCx2gmQMawUoNuyed6tSOeWitwIZAetXi-HfxPFmdNfQ7MHPDODABoqDdcUDDZ_GX4vDo0vg8_g&uid=mid_8e06cf384139d489573696f2271e8eca&mguid=&ap=0.024994&tid=82&c_sync=1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaSnHY1klLVmxKcEFp8KIffS8RK6U0M0FTyOs66vdARlE-T5hf8awr8jUXr95GrpRfDERW0JyJdTiFlA1tGnOZ6ehknJeg) **#include <[utmp.h](https://linux.die.net/include/utmp.h)>**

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

***[getutmp](https://linux.die.net/man/3/getutmp)** (3)* , ***[utmp](https://linux.die.net/man/5/utmp)** (5)* '9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&[](https://www.admaster.cc/privacy "ad")[This 12-Minute “Trick” Relieves Shoulder Pain For Good](https://tracenep.admaster.cc/ju/ic?tn=2ce2e6e33746b4224011d22068a89c02&trackingid=2fcd209142f6d81d490c4f234a1639f9&acid=35131&data=MzsEh6jQ9r6gR3FK1UlpVORZ5SJaNvn0bOgLArQ23iRe9t_q1hFA1IxXQnuNDhbYOpJlvhofYKRTCTmDJycVofb6wQPgT_ce-Y1xvzBUP3ksU2R6tgnI8EZKenJWPhHfVEu7PWmoLciU9z4mf_ESRnoAL1IK1cFpTm81ZRNgkcd-mg3TpM95Sn48MHJ3LOoMHa6Vzruj9SRPzCYtizGGUFiASN4IGZEa9A5KSkpPf_HVcZfS5IEdCYq2udCQbmr8SZpYvqyNHX8Nly7gGVjljblYtnDNXRo35htVhC_oEaQjTJgm4ZaDHd8-J_c7kieH6Acx22i6MRmpMwb45o2y72WXoLWyMQZfCdS-l1YwTHnANYoEAS9gTKxr4mUNywTy1KUMqso--_yRJXsRWwiW9FkJwrRMMoqbA2ndkp_IABZciqvtFZVQkFwnHk8A7qb6bR4Pw4QaIH-LBII7Bt_-eouid9DNrZuEnewjfoKg8dJ4i9OKiXHOYgwnSVxtpdsuWc7o06bdvrVBDnri08-G1kR8yoN3k7gpzNSaBc0lY7L83DtyCP2dGnzS4Rr0wWbrSI8RGbOq82v-20VUZgssX0U3gMP8Em7zUYNDsbMg8FD2l1opkMFVXgmw5NtnOiAzLF5BEh81PhPiuxCqnsQqzn0V2GisSRNZpUZYhz9S8df_jvMma2W2b6la2cOR7ROetKv09ug98Xb8-Yqi5F9ycssyH06rAJVkWXZZ1GTzhc4-8np_sJSlGyeFv0bxfvkmZY71rZBnU0NqwYlGbMh0EaZ9U5JIBEXKn3ZxIYSbhzscFPqcq-vXzCLCyCaWYzqwwotSFIjKUX4K3yFquxeXyp4PbgXZKlFnH8BVUAple2EB-46Ax9Sg02TKA0gAiAa5WuRvlMy3WHDvkm9yle1uBrYVfhwl1cx_VZzk_XWI5mGe2397s48lfB4yC5TPj0i5ntnyTt8ypRl-UrUWiIuEVhtsw3Za9KdnpKjz60DwqmNT6kMJMApk9LvQUlWRiD3REV7f5y4KZUIcFUOjeM69C5VBBMuAnxrB4LhJoMZ8sRFNXg0-cKBqoYvmVE01LGOx0iJiwzrAr6ad1Vq4o8cEEZqsaUVeLhbm58EpmrW1IY8_G9gN-f8CG8kkZgUs6o38epGY4PpU4q4cjQdzzGVJWA6YPTr9AudgDnRMJrddiDU6NWo71C9UA1MuDfC_gVVuYwJJscC9-ujGkpZRiOqexdIn74pPw5r7Qbo3gwR6KyLEs82Mv0oQpJim25AmjOTJJ7wbbk2dgbzqaQPVJwxeNqdFXX3G68M8uGV-JYxIW9iMZbXX4y5Kv9CZMbrvCpV2PiycEBzFn0XS5ceFW5Z7BGsUtwgfnmjOtw3VgOk72R4G5j5MndOM_GtgJ7zDyzNAcK9bJJJnU2c2mgDHrfGt4fyzUYWb18FvQBt6Bqsq0CAT2UhXIC6eDCHZ1eTXTR0Zl5bYCp18iAW3yX5sGICC5-3Sa4QqAhw_9kxWnJmhQ7zV10QsBZrJH53xx-M9i0067-X0aT55kXgMmANE3ab1wp7sOo5XDCAm9lDm9r8by_qRFo1gDiWvwQT2e7i7f-c1mXYDMjgk2qF79saxim01jswIzc8n-qp39rHA1uH8wnsdiVBaCwMsfD2C_cQ3IkUUnPrQCwElYdjj_u7OOOq362284c2uj4ICEPp0iBGQkLAb7ZYz-iF73C0sNuuf0YSYiB2gnnIpB4CpvpKC4B9Eqigtb76WfbAmd_19UVo06pZ7FedGbfZFJGucVdEXsbQYalm5Lq8tYYtl2qwhzvcCG3YL4wxI_QHJtYgipl82-6dL8JNj4m1hs4i3tu-GBqi0WMqnXt3BVEQvG86EiST_vquNt9QDF5VZi4q5QGwX2pEGGQbZyvIjYzxs1uSs6sD7SksfWf_bMW7CUabcC8_yHmWn3ukKYRbOg55i1h_3TTj4eLT7EFMZ7zT3hO1yIzL9as0oSJ9WbVV455XGBsHcLMDCTD_2o2Zo-9Uc-KkpvHm1keJIv689y0POGR8JWNQacz0ZdypnXbd_dm0mvpbSoK3fJ_qC5qHURklHIuijZ_0Urq4-2d8QB1SoOGwLIA70dQR4LCOhpZYwNg6g_ZPYsvSpm-My5JG8ccCM3s6XW-gqCQV3utwPZu4SXIev4t_JmPp33RZ12ZFmNWelO7UNYJUXCxrWj2itLdcQKjHD72RacKhnVfonxfIvZy7PLAHEBJchnploO_qrVnIWiwR7HA&uid=mid_8e06cf384139d489573696f2271e8eca&mguid=&ap=0.012967&tid=102&gprice=kBNAfuli9AUqv5vcbW0Iz6Ov49Ls0n-UWPy1mk4Sn0w&campaignid=4849826&google_click_url=https://adclick.g.doubleclick.net/aclk%3Fsa%3DL%26ai%3DCED2guX4CatumMrvg6tkPhY7EgAyltoSEe8z8yrWgE8CNtwEQASCHifUBYMkGyAEJqAMByAMCqgSFAk_Q47Qc1X96a8Mx1cf1P1mt2_c2JS8GLh83d8SbUmk7Kk6kW9Anw2o_NB-T40kd6ZALK9f_JP_wc085WboX_R9Y_w0F2Lv5nXsPDaDunkLhdqvydxV0YTClirLUesHfdv9BUH8mEAYydhodlQ87Y904H6Hjx1uzgbRbLgr4x3p06E69zvajh46tZhlJVYG1aTTBj81FgghOkdeTBrTaMZDHQKJ1GcH8sKHoW2jTSnMvQfnw3jxV1Ww-2bzfdeUp9yxBS703b2UObmeGChmsvC_l4RGswqSGUTTRtJVzZbQWRYJEbpkA7KBsK7gA-1IqU31rFVO08tni5lOceebvOVM1wnd87oAG1OqakpDN7ZndAaAGIagHk9ixAqgHlNixAqgHldixAqgHpr4bqAeW2BuoB6qbsQKoB_-esQKoB9-fsQKoB62-sQKoB7_TsQLYBwDSCC4IgGEQATIIioKAgICAgAg6D4BAgMCAgICAqIACqIOQEEi9_cE6WOjMu5HJspQD-gsCCAGADAGqDQJVU-oNEwjR7buRybKUAxU7sDoFHQUHEcCIDgnQFQGAFwGyFxAYDCoKOTI0NjQ0NTY0NFABqhgXCVXjpZsEwMJAEgo5MjQ2NDQ1NjQ0GAE%26num%3D1%26sig%3DAOD64_1KAVrbW9XfbZ4LmqrmqBno8h1j5A%26client%3Dca-pub-5823754184406795%26adurl%3D "This 12-Minute “Trick” Relieves Shoulder Pain For Good")![](https://tracenep.admaster.cc/ju/ic?tn=2ce2e6e33746b4224011d22068a89c02&trackingid=2fcd209142f6d81d490c4f234a1639f9&acid=35131&data=cn6nG98hsvKdO5EyHb-8ehzr9su8tNB4HF0KvHPY7WR4jBhM1SJi6SVT47Z4BW9ohoPiBGojFiU0AniJ3yITkxJdwa8Wgv_QRrBDwNlYlXzKAbha9PM8bt0Uy5ATmzwoJFgjm6iugajEkKKVrRqhPEXNfu26iy1VWwg48akw6A20Z9sa5M-mBrbfGpVUZzZhzrGUbugJCyyuKQj7ZbHkCDkg8zKNbAthPAVf2Xgbh1F6gfdomE0DDVXvgJnzX0TBhnD3HQvzJLMyEyQhAROgTCMNLkKKgAYRpunvVtybzVUzaU3e2kY1gZUj2GVcsLgJuTSzvFTkec777ovuFVQil4pFpSPj0KuBAj5AeFJqCJ-0G6QucYTjFAky-nDKLtqO-qNS9nSz2JwNyT0U3KtQQm6E1cq1YGiGf_4I5PGBUzP_rcW3V0q89pi5x4A5fr_09Z29pgdQ-KyNv5RzlLWpfAh7NFrd_Bon85ircrlSzkH7q7othpv8z1FiTIhS7PWH511W6G47yKIz9GXKpkaV75zHksdyZK6huofb-5Udoo5SB1jMqnCpwMvF3zHU7HiIgysFvqHGOICIJiUd6eBLM4Me_kZyo2qRQKgEn1bYul0r5zF8fCOBxOpa27FEVHBWNHO9OwF1dWatIZAVk8hU8IeZ6VoS8J-tAISASIAAmAf7liIOgqMIvc_7INfTQJDqWXEIUxMR7fKpcBmS7CNbXILyUxZlWuzgYdpN3n1TUcaqa65hr3JytQQpNnHJewzfMJurpxSYF6Jv2qRaYXKfG5HzaUfzY6RDZrnrlszcGBQD2iS1hpiGOYXO6YimI272N66OlR1SZCByZAEv9wqe4wp-tpx5N1eCT8akbJfPdQScl_gSbFcVFCNgmJ6o6m5VA_cU4PoQlo8Q2VYVq2lgiZRiAgL3fbEJ7kwlZSLmIVKqZrN4YWElw84C-BVI0GdYdlVBSeWGPdkaXHemFey_Rk1mSbuso7QMqS5PXJlrSFKq1-YIKCZghwWibMlMUPlchDZ29yX0GttIDAvXJGlOKZIUooNlBSgJrl1AyH7PognX_yuSHrGPjgMnkbtkuPo03kjQEef0lcpzyzmsCgDV_kJGeCT12J1h4Zi_DiLT0PhwjO1JqkyIZUrwFomRgFL2t6DOcypXspVVH2P39F0kA9J6sAdEelZSfLaOFeaA7k4Z9dajVuIc0E80gFcYb_-Q0ZlHvcPMVAYIn9398teUEXQ8Ah7oXiG7476h64a8cUeWlbqrwK1yDOPqCzXf5EJHYXTqMCqs0KIZCirbboFQNRGaFLXDqM73yhrDqKEVxSk6K4kK__ZW_lScaUWIwA-6p6Sa1wfrZMlTqXd2Mmtyglzq-vvQdyXaq6-ihCZsHJBGgTJ6FaCpdURWz7jlReX-H33j5oUdsS2HM_EluWdLsGZLW9-f7mUj2AGxw5IKbYLai1I-zzy2oTj_YF0XZ7mP6YHM1vt5jkIdgxQXBN-0By0_NCv7u6a2GmnuSOHqvx02wpV98rlOuFvDAglpx-z34yoAXo1HOv_rocIs0CwqHoOxfyjZGJd2DaqoCG2UBqQMiJn2qKIW48ZAMPhiX1zM84FgtSr8yCnZ2MxLzaQzyb36HUlUZDvAN9KUuBQ8UvWAwsQsr-EOuLtrozn42k4eWQQHOywRdudBmlKGtuWOdRbArsAttgU94QeOC_HV0Mb6h3B8XecHlr1Vt7T3BjTQ2sj-zDZYXkeaXr8GaFzfgw&uid=mid_8e06cf384139d489573696f2271e8eca&mguid=&ap=0.012967&tid=102&c_sync=1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaSSyUMZAd4FhxoSTvB6KJ-6869IyImGvZjvzUYOw-K6Ph4cPcJ2BxkldOrQMxOEezpA0EBbOFdyuKM7bYpk2kWe7gODzw)