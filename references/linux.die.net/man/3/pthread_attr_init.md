---
title: pthread_attr_init(3) - Linux man page
source: "https://linux.die.net/man/3/pthread_attr_init"
---

# pthread_attr_init(3) - Linux man page

## Name

pthread_attr_init, pthread_attr_destroy - initialize and destroy thread attributes object

## Synopsis

```
#include <pthread.h>

int pthread_attr_init(pthread_attr_t *  attr  );
int pthread_attr_destroy(pthread_attr_t *  attr  );

 Compile and link with  -pthread .
```

## Description

'9wuvb$&56533>!=|vqc)!273794&4*'76455ptpf/%72;27?45!=wu}a($160016>7&bgipf+!3=04170:%9aihwc)!7277?606'9wuvb$&03134576*>bgipf+!3=062650%9szqa*'7631??13$?ebkpb$&031031;5*>bgipf+!3=25>14;%9aihwc)!7253:043'9efotm(&2056474=&>`dopb/%!=nehu`/!361>5109&>rwvf+!3=37>00:%95u"]" data-creative-load-listener="">![](https://pagead2.googlesyndication.com/pagead/gen_204?id=xbid&dbm_b=AKAmf-DWX-JqaCYM-dTsnUUG8-qM9jryZbhNgTVkJJFzi8i_u0FaO0UDTDbCmrRw17LOGoZZg-f61VRkCmV8zb83QpNS-2cdWsCbezkFxVF3zOV0Hj7cdP8)[![Advertisement](https://s0.2mdn.net/simgad/10920005481534999740)](https://ad.doubleclick.net/pcs/click?xai=AKAOjsveeip1yhtshn0a_oQvKGhlCPh12mQi-u1rFxIU2k5MjXVw3NE_tv3Vq2Vzws38KJ7pI91MkD--rn0ZFO8AbPZk044pb5Oc4J7jKng_sWkr9mnQ31Eh3Nwqc0IlmUTTrks4MjgvkDwtL8Lrr9sEiw8bCpuhFUMlw7RiDw6HfgMcfmCHHfK_suRoqWao9UuaJzxgaCqmDTsdbZ6WaYMjmL_R1OaQKoaCKIW_R_GEM-4JQHXeQmYmNqQkTsvu_vNIBU_cIKcizDloRiOe-GBP7jGmwlBqbaHoCZ3aE0Fsc6WWPt4uDrFUv6DHeBz2g0vXe0tdGgZ_daqBDd2Eo6KLxnWU6p_cJGT-Y1sScydUPIiPUh_5hSfQ4VtlGKX5Nx7_D65pD33H83kPvoS7g_hDfj6QU7Xd6HLuMBLry189UsPn2NqXSlc4-GEIS-1jyIEhsaAT1bsy4hcduDPBmODZopiGvbqifCrbggNAyMdOspvAaZwusKj7SFdGfKjGLxuzccQlqGa8df5lMPs4Whioe6aqXlJZWHn8IsGwCVpRqNSV2Mu-6zKv8-lilxKKWGD4dx6zKtQHhakuEoIplQrVn0ouSnVg2NxeReiJLCxC6D4L2AsJKu4dULmgdY4Ui6B8G7FqqUo_juky8I-hubVdf32j2WufTMhnVE6jZbBxNRSISXfJ6HaBx5mjTT-oxV_ntFgAzo3VMp0FwP2j-SvUI_0Xy054YQGfle4jYZF14V9uoCaT_ZvxiWI2XcLR_juZTjPJbmb_6qtiVqBk_yACHV6vAgJav5t0hIbPs6OrOJ_LPibZbn8w_oH-NIBzF8hex81UVCkfAH46fCzClL6rq9X8oDQ5SWRTk8haCWTR7tzHkH75P0EKQTjdX6N8KOxO0-VRyF1yner23MJItaWoFQOAQUVf9fbNQvdw5RNhKW3e85FpLwdNNsuiVcmJyziWyedMEwe8sJW2Y5v07c3dS255wvpKFepfJWY-h2cCVcrs_gXBdzp2G2wbEDvdm4gjM5tfchaNgHlVob0Rek_NFBhf_b3VO03kE7s0rZTZ7eZDtQgviLQ67UQngxp2fzixEBVxZy2yePf2aeqm94vFU_7YvjpWCYI3Le5qZQJWvhdfwQ1GE3HTS1qm1S64Y3yKlUOvJD3MNtxFCOsVGTfTlGcQhPvbDFBLlUJZfU5Kg1_MqxhPt1pVQQOJ1gwzLiZWupRRVlAeOgHG1ougIMOmQUnkoO4eRC32siDTth3-oNEvY-lsgkJL6fJreYI5b2wzAAP0kl0XXhwC3alDyfPxctWYBhnjiAZ_slIfnZkobLT-Hs2e-F0vaD4wB5tnMKqD3tjfwVRkimUt2FCgRwC5XKJf_R0k_Qnrgfzot7UyC0XVqsBohTrGMdQxJVucKgsAXwQe5_sGsfq0fgPg0SOladFvUSTx1X6Z_udJccAK1Bix_QxQeXFHIg1Jbz0V2A-3EUDLW5emEyT9Tiu-jCiXthtPrmqJ2hv_VZKQooFdtix5OC91ELBQipA3_LMtK1ueGjB0IaxqR2tL8WRdJ_DvC6e73YMY5htGZ60teGtc3qn1wzLi132il9JofLNVnl8n8ILWy8OKKs5SoxqakTnJpt_r24aascfyRnkjW4I_6ik1IchivxzqjhFqHbzUcm8swJvPS7oMF8enQq7vt0BY8YvfxsMg3HRkBdkggfWzxfFtkNLbg9b_nZXG9Y63CU5qOFxiAjBpMGZJrRNVmQ33bDuP9MNBTxM-f6pnmI432fak_x1i4AhENK_MONVzD_h7jDyFAYgPfEtWhulUY0RsYIJTAAFBjG8MrXpoXR3EhyWb8oQTy28arkey4_gswW9XWmRTsydEruqdghU8hU3agQEtPeEO4FYQKwIQ3C25MHAuj_rI9BJi4wGOgirKCJUWH7hgm8hb7jYWWaK15fwSiwd25dzwRbVw_bI4zQkOWeEQbgb2PPkiDUJawqUCUhbkmuLWvyu00w3T3WGmQcez_WvvlQr-a-rTFQq7ICy0HnW_LKyrXlo48JmomOEmciotwUjgHWgO1_yIWjLePEHd35_FtrEeUT8bu_xOKRv6Bmklx-4GB0xDUMPC7DUaaiFWOVlpB-25vcXbCN94ZyJZSJ0t7SIiwTK5hfHaSqv03uwFUTscnhMiraD8c5g07AnYa88DV73H&sai=AMfl-YQqIPny6D-Nl_w5aozUSgOkCfPw8bAoBxb6054uYHKz_bLsrgycgOyy_05vzWipvxXzAoxCPtZjA-xdQBIBayMm3Sml8cUMEJIj8OtsWO-42FKSr0gzyioJYino5s5C8-22TtpU4uYPfFlcoSFHIEW5cjiCesCd377rpD35K2inH1E1suU1m2fOwSBIGkPd5Wv7omVDrgHGp6OMtYjrOXE4QUif3zusYecYjxiNFkgFdejB_gpoa4Qv3665bun-7MHu1eoTWej7TJlRm3KTWQZLwujS0l-9Z-j_MkNDIWGPQCtgoj0rukGTbJC1qW5ngfh7CI7qy0PIL6T6BLcn4LlDBL2psXe5r8qWNTskjP8prn_QAOadFNfCCS9zxGuNxoVI9SW1TWMeUyiPDZwNQySEvZq8YzNBxPerjza0IGR68XuCdVPdo0mbZtsaOhMl4vfZ-NoBacMOvGDzFya_kikSE5pAWauC5ajsH3u_rP68lu7rNyYMxHlJH2GF5aNEQWQkNQBUVOvG_lU34Aii5cjHKC-z93y_XRrNWIzI9wVLFdt2e64BUXdWaFZId3fGgguXzfiftydrWw0UqfP-EcWdfTkJUejQqjUrZ0nHJRkGCsC5lncA_PxTLH9dDvIy6ahTafaIGQEDwaHNOvXb5MOx2LyWhYYVc8sOMX8bdZv7ESXoiECv6laO6oXXVl_pklSOtC8b5VPPooIZm_1tIAZv9LZk52v33y-mpegIJxtDWbYspwbnkte2vNyXNkFuZTw&sig=Cg0ArKJSzE9S8Qt3LqvL&fbs_aeid=%5Bgw_fbsaeid%5D&crd=aHR0cHM6Ly9zaWdtYWFsZHJpY2guY24&urlfix=1&adurl=https://www.sigmaaldrich.cn/CN/zh/applications/cell-culture-and-cell-culture-analysis/cell-culture-troubleshooting%3Futm_source%3Ddbm%26utm_medium%3Dcpm%2B%26utm_campaign%3Dmrk_lsb_2026_cn_cell%2Bculture%2Bessentials%2Bfull%2Bfunnel_paidmedia_awareness_TID000006218%26utm_content%3Dv1~~proj%3DSLS_paidmedia_DV_Q2%2B2026%2BFull%2BFunnel_Cell%2BCulture~~cmcamp%3Dmrk_lsb_2026_cn_cell%2Bculture%2Bessentials%2Bfull%2Bfunnel_paidmedia_awareness_TID000006218~~src%3Ddbm~~med%3Dcpm%26dclid%3D%25edclid!%26gad_source%3D7%26gad_campaignid%3D22949572251)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskUUg3oG9rW641oQqVZsWCvlgCBWcz-l7MAgazVrob__2eJFJA3q4zFoqIs0Litbjy2b2-dS4NgOiL5btAy6MRjLwn7H7c5FhnZbuN2gQPSK8Z87lK9u8Hk8FQDIkOK8rj3Kf8fLRgVbjWLXzypLoinKV2n362LhNNzbLtg4T2cTJmnWSZiUs0EcpsVPY-EAkFm1272jX_XCC2cP5mDXknQnM_onMzEDtJIrMUUYm8Pa5yfXEtauzICIUiyPQc9AKZCWsAkkuk2QWImj3GvPVnvVwCQq62-SiIL3huNH95nAXWmCjPgHTk3U4JbgsNr1Yn480LZxMgPMKKy4FPUeB48XPwDGiHhm1HObFJZdaUKTlVQf02VHkfHWOs-FUB_xk7JCyQdeVsEHC5J5ht0DlwNeQVxABVg7z2eqC4LYHqt1bSH3Ii4I3jDSnz2dDowSv-VihaXjjSLveACx3t-yQpR50JJfDQ04_lrAtm1yyQgCcewV47a9er3l7K_Qrs_99H8QcNx-84Wy7dINKenMn0z1ieBC6puVbZsbX1dLyuVQAeoj6xZ0whX9L662ZVmFXUs4P3TCkOVHECAMHAst8LA0fxwczISwzPaD151z65hQdFm3tnJ8V3nNms3u24dhvYrSxBug9wXSwnxLy22HlIrTSZbEJvhdkK25PbdU9rdBc_D39E_CzypkmLKBxbGINcUNSazTUzpvuDGmX2ASV5Fr5dwSR93PMbovB9CMU0S1InyPccdpWU_Ukse5mPcWEzJYoc-WF3nYNpyj3IT6Tw0z2u47hjlH9dvAYDBlVQEpy8_lCjF8PJqG8DK_1B6i06yHNOvK_55bXJTB7swtR7SRuEDfNOrn1HFtNK88D00OmAmubdmXYBKN8M-KMBMhXaqa7NgFulth1ip1XfVeYticmvHGVHNvoLca_-QNstBo0bNHpNXNGYIO_Mz1euo84fiPCn3pZ-XchtJ3LnO9ZJ2Ra_ZwKEd-loOqus_4S0eejnC2l8orqaje6rKvX2topzISECDUujLHXpISfRFLPd3XPt4GsqZ45PNQYNejiQep_LGbV65iSNyG_wQtrNub_SV1WCGYtoZSNiCEWB5QdeTibB6bz1_MB8U8WsxmIi1lFYDZU1sWAKBy51ve2Kpkpfsie5AGDbFpRHyxd7P-XDDFjilVZm8NulrjRB6-1LwlwCoV7WAnp0qI6o6Q7LrWigICFwEmJ14m1bO_-42dfaNzsiKbBM6rTItPqp7HJu0jx-9gpzxF0cilfT202DlRtGlYOynU90Th_VD5BVF6kIq7og9KMJ0o8iKO41OmpaGNKFI4a5XAWP7Wo6BWexSANCTyzZwHRj-rZ1vxdfoSkCYUqCqL9-B6xOTaFw-YZ5QF50SqmUhivXFNIVcU-Kx04IdRhcufSQ3rfmGZKPQOvPB2DlKomvucgNPYl9Dj1_YVNeGDUvjOG5PONLKq6jQd0nKWgQvkkSHOkXkuw6y8hN3zHdBkfL10akbmu6vJ2dn9RucbwUpiCdnoCp-YvqnjFuV0QA2Ar7yU8JBLqeVPlIQHhuuEACX0AOeDPwzFTgdovgccHvceFlvmWdQVD33YbYGe45SvgsYzhwz4WYEE90VSMaDgFpaWm7r-1BetKb_-ar3y2X8ZYJmYkSCmXhj0Ai1C_dvLQvIbBYnbhRckexo0Ux77g_rLpiHPSHcLDr4Dlky_SUFiH8WR-hhGP5pJSL3lLTCh26EkMVynvHOOeuiXGZMRaLWnGzRbA6zYrtDxf5ZTujigaAvaY4rySGbqwMsNhwApcjO076tsswiN_iXSJE3RTBw9ORVU87sEDHrIsuTgEl4-ipF7JQeG-sAPm4OitX3I7l3pAcr3cKP8-zgFPpMS3qPnFYPGRXzehNAc1bLZzj7Kc8zm1kvdvaWQX9-S42fi084aCJ5ZnLcpFZdbqchgUQZSNe6yFJ9-mibUKhLs6-GbUq8KfJ8OVU3nbMAAkItqg-RIguIGAJlLuXDNVqP-BL9kDT0H5oHpBSTxXurY9_DtS-2JDrFoalxPRMKw_269RzEcHf6j36XPSpd-N0t2z5ufwnyFTFwWGf32Zwk0B0jet_bNyN8q1uXwFL_1b8sD_Eg3lL5Gbz2e0Kyb4t2L-Fq8lAdc00LJBxlRDz56k9i9_nC3iMd6saUv_EE6WUh05dSm4IEYoydZbvVCbEFNzz9BpqNOei0iKRQj1JnwKb5tK4jqioDKQJ6cPdftoL7OAHT_w_uZjbB1OzkmjR6WnlPW4LUXzn1JNLFDngk19YgVM5pvUquex5DeAIkccQ)

The **pthread_attr_init** () function initializes the thread attributes object pointed to by *attr* with default attribute values. After this call, individual attributes of the object can be set using various related functions (listed under SEE ALSO), and then the object can be used in one or more **[pthread_create](https://linux.die.net/man/3/pthread_create)** (3) calls that create threads.

Calling **pthread_attr_init** () on a thread attributes object that has already been initialized results in undefined behavior.

When a thread attributes object is no longer required, it should be destroyed using the **pthread_attr_destroy** () function. Destroying a thread attributes object has no effect on threads that were created using that object.

Once a thread attributes object has been destroyed, it can be reinitialized using **pthread_attr_init** (). Any other use of a destroyed thread attributes object has undefined results.

## Return Value

On success, these functions return 0; on error, they return a nonzero error number.

## Errors

POSIX.1-2001 documents an **ENOMEM** error for **pthread_attr_init** (); on Linux these functions always succeed (but portable and future-proof applications should nevertheless handle a possible error return).

## Conforming To

POSIX.1-2001.

## Notes

The *pthread_attr_t* type should be treated as opaque: any access to the object other than via pthreads functions is nonportable and produces undefined results.

## Example

The program below optionally makes use of **pthread_attr_init** () and various related functions to initialize a thread attributes object that is used to create a single thread. Once created, the thread uses the **[pthread_getattr_np](https://linux.die.net/man/3/pthread_getattr_np)** (3) function (a nonstandard GNU extension) to retrieve the thread's attributes, and then displays those attributes.

If the program is run with no command-line argument, then it passes NULL as the *attr* argument of **[pthread_create](https://linux.die.net/man/3/pthread_create)** (3), so that the thread is created with default attributes. Running the program on Linux/x86-32 with the NPTL threading implementation, we see the following:

: 
  ```
  $  ulimit -s        # No stack imit ==> default stack size is 2MB
  unlimited
  $  ./a.out
   Thread attributes:
          Detach state        = PTHREAD_CREATE_JOINABLE
          Scope               = PTHREAD_SCOPE_SYSTEM
          Inherit scheduler   = PTHREAD_INHERIT_SCHED
          Scheduling policy   = SCHED_OTHER
          Scheduling priority = 0
          Guard size          = 4096 bytes
          Stack address       = 0x40196000
          Stack size          = 0x201000 bytes
  ```

When we supply a stack size as a command-line argument, the program initializes a thread attributes object, sets various attributes in that object, and passes a pointer to the object in the call to **[pthread_create](https://linux.die.net/man/3/pthread_create)** (3). Running the program on Linux/x86-32 with the NPTL threading implementation, we see the following:
: 
  ```
  $  ./a.out 0x3000000
   posix_memalign() allocated at 0x40197000
  Thread attributes:
          Detach state        = PTHREAD_CREATE_DETACHED
          Scope               = PTHREAD_SCOPE_SYSTEM
          Inherit scheduler   = PTHREAD_EXPLICIT_SCHED
          Scheduling policy   = SCHED_OTHER
          Scheduling priority = 0
          Guard size          = 0 bytes
          Stack address       = 0x40197000
          Stack size          = 0x3000000 bytes
  ```

**Program source**

```
#define _GNU_SOURCE     /* To get pthread_getattr_np() declaration */
#include <pthread.h>
#include <stdio.h>
#include <stdlib.h>
#include <unistd.h>
#include <errno.h>

#define handle_error_en(en, msg) \
        do { errno = en; perror(msg); exit(EXIT_FAILURE); } while (0)

static void
display_pthread_attr(pthread_attr_t *attr, char *prefix)
{
    int s, i;
    size_t v;
    void *stkaddr;
    struct sched_param sp;

   s = pthread_attr_getdetachstate(attr, &i);
    if (s != 0)
        handle_error_en(s, "pthread_attr_getdetachstate");
    printf("%sDetach state        = %s\n", prefix,
            (i == PTHREAD_CREATE_DETACHED) ? "PTHREAD_CREATE_DETACHED" :
            (i == PTHREAD_CREATE_JOINABLE) ? "PTHREAD_CREATE_JOINABLE" :
            "???");

   s = pthread_attr_getscope(attr, &i);
    if (s != 0)
        handle_error_en(s, "pthread_attr_getscope");
    printf("%sScope               = %s\n", prefix,
            (i == PTHREAD_SCOPE_SYSTEM)  ? "PTHREAD_SCOPE_SYSTEM" :
            (i == PTHREAD_SCOPE_PROCESS) ? "PTHREAD_SCOPE_PROCESS" :
            "???");

   s = pthread_attr_getinheritsched(attr, &i);
    if (s != 0)
        handle_error_en(s, "pthread_attr_getinheritsched");
    printf("%sInherit scheduler   = %s\n", prefix,
            (i == PTHREAD_INHERIT_SCHED)  ? "PTHREAD_INHERIT_SCHED" :
            (i == PTHREAD_EXPLICIT_SCHED) ? "PTHREAD_EXPLICIT_SCHED" :
            "???");

   s = pthread_attr_getschedpolicy(attr, &i);
    if (s != 0)
        handle_error_en(s, "pthread_attr_getschedpolicy");
    printf("%sScheduling policy   = %s\n", prefix,
            (i == SCHED_OTHER) ? "SCHED_OTHER" :
            (i == SCHED_FIFO)  ? "SCHED_FIFO" :
            (i == SCHED_RR)    ? "SCHED_RR" :
            "???");

   s = pthread_attr_getschedparam(attr, &sp);
    if (s != 0)
        handle_error_en(s, "pthread_attr_getschedparam");
    printf("%sScheduling priority = %d\n", prefix, sp.sched_priority);

   s = pthread_attr_getguardsize(attr, &v);
    if (s != 0)
        handle_error_en(s, "pthread_attr_getguardsize");
    printf("%sGuard size          = %d bytes\n", prefix, v);

   s = pthread_attr_getstack(attr, &stkaddr, &v);
    if (s != 0)
        handle_error_en(s, "pthread_attr_getstack");
    printf("%sStack address       = %p\n", prefix, stkaddr);
    printf("%sStack size          = 0x%x bytes\n", prefix, v);
}

static void *
thread_start(void *arg)
{
    int s;
    pthread_attr_t gattr;

   /* pthread_getattr_np() is a non-standard GNU extension that
       retrieves the attributes of the thread specified in its
       first argument */

   s = pthread_getattr_np(pthread_self(), &gattr);
    if (s != 0)
        handle_error_en(s, "pthread_getattr_np");

   printf("Thread attributes:\n");
    display_pthread_attr(&gattr, "\t");

   exit(EXIT_SUCCESS);         /* Terminate all threads */
}

int
main(int argc, char *argv[])
{
    pthread_t thr;
    pthread_attr_t attr;
    pthread_attr_t *attrp;      /* NULL or &attr */
    int s;

   attrp = NULL;

   /* If a command-line argument was supplied, use it to set the
       stack-size attribute and set a few other thread attributes,
       and set attrp pointing to thread attributes object */

   if (argc > 1) {
        int stack_size;
        void *sp;

       attrp = &attr;

       s = pthread_attr_init(&attr);
        if (s != 0)
            handle_error_en(s, "pthread_attr_init");

       s = pthread_attr_setdetachstate(&attr, PTHREAD_CREATE_DETACHED);
        if (s != 0)
            handle_error_en(s, "pthread_attr_setdetachstate");

       s = pthread_attr_setinheritsched(&attr, PTHREAD_EXPLICIT_SCHED);
        if (s != 0)
            handle_error_en(s, "pthread_attr_setinheritsched");

       stack_size = strtoul(argv[1], NULL, 0);

       s = posix_memalign(&sp, sysconf(_SC_PAGESIZE), stack_size);
        if (s != 0)
            handle_error_en(s, "posix_memalign");

       printf("posix_memalign() allocated at %p\n", sp);

       s = pthread_attr_setstack(&attr, sp, stack_size);
        if (s != 0)
            handle_error_en(s, "pthread_attr_setstack");
    }

   s = pthread_create(&thr, attrp, &thread_start, NULL);
    if (s != 0)
        handle_error_en(s, "pthread_create");

   if (attrp != NULL) {
        s = pthread_attr_destroy(attrp);
        if (s != 0)
            handle_error_en(s, "pthread_attr_destroy");
    }

   pause();    /* Terminates when other thread calls exit() */
}
```

## See Also

**[pthread_attr_setaffinity_np](https://linux.die.net/man/3/pthread_attr_setaffinity_np)** (3), **[pthread_attr_setdetachstate](https://linux.die.net/man/3/pthread_attr_setdetachstate)** (3), **[pthread_attr_setguardsize](https://linux.die.net/man/3/pthread_attr_setguardsize)** (3), **[pthread_attr_setinheritsched](https://linux.die.net/man/3/pthread_attr_setinheritsched)** (3), **[pthread_attr_setschedparam](https://linux.die.net/man/3/pthread_attr_setschedparam)** (3), **[pthread_attr_setschedpolicy](https://linux.die.net/man/3/pthread_attr_setschedpolicy)** (3), **[pthread_attr_setscope](https://linux.die.net/man/3/pthread_attr_setscope)** (3), **[pthread_attr_setstack](https://linux.die.net/man/3/pthread_attr_setstack)** (3), **[pthread_attr_setstackaddr](https://linux.die.net/man/3/pthread_attr_setstackaddr)** (3), **[pthread_attr_setstacksize](https://linux.die.net/man/3/pthread_attr_setstacksize)** (3), **[pthread_create](https://linux.die.net/man/3/pthread_create)** (3), **[pthread_getattr_np](https://linux.die.net/man/3/pthread_getattr_np)** (3), **[pthreads](https://linux.die.net/man/7/pthreads)** (7)

## Referenced By

**[pthread_attr_getdetachstate](https://linux.die.net/man/3/pthread_attr_getdetachstate)** (3), **[pthread_attr_getscope](https://linux.die.net/man/3/pthread_attr_getscope)** (3), **[pthread_attr_getstackaddr](https://linux.die.net/man/3/pthread_attr_getstackaddr)** (3), **[pthread_setschedparam](https://linux.die.net/man/3/pthread_setschedparam)** (3), **[pthread_setschedprio](https://linux.die.net/man/3/pthread_setschedprio)** (3), **[sigevent](https://linux.die.net/man/7/sigevent)** (7)