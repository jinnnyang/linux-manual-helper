---
title: cpu_alloc_size(3) - Linux man page
source: "https://linux.die.net/man/3/cpu_alloc_size"
---

# cpu_alloc_size(3) - Linux man page

## Name

CPU_SET, CPU_CLR, CPU_ISSET, CPU_ZERO, CPU_COUNT, CPU_AND, CPU_OR, CPU_XOR, CPU_EQUAL, CPU_ALLOC, CPU_ALLOC_SIZE, CPU_FREE, CPU_SET_S, CPU_CLR_S, CPU_ISSET_S, CPU_ZERO_S, CPU_COUNT_S, CPU_AND_S, CPU_OR_S, CPU_XOR_S, CPU_EQUAL_S - macros for manipulating CPU sets

## Synopsis

```
#define _GNU_SOURCE             /* See  feature_test_macros (7) */#include
<sched.h>
void CPU_ZERO(cpu_set_t *set);
void CPU_SET(int cpu, cpu_set_t *set);void CPU_CLR(int cpu, cpu_set_t *set);int
 CPU_ISSET(int cpu, cpu_set_t *set);
int  CPU_COUNT(cpu_set_t *set);
void CPU_AND(cpu_set_t *destset,             cpu_set_t *srcset1, cpu_set_t
*srcset2);void CPU_OR(cpu_set_t *destset,             cpu_set_t *srcset1,
cpu_set_t *srcset2);void CPU_XOR(cpu_set_t *destset,             cpu_set_t
*srcset1, cpu_set_t *srcset2);
int  CPU_EQUAL(cpu_set_t *set1, cpu_set_t *set2);
cpu_set_t *CPU_ALLOC(int num_cpus);void CPU_FREE(cpu_set_t *set);size_t
CPU_ALLOC_SIZE(int num_cpus);
void CPU_ZERO_S(size_t setsize, cpu_set_t *set);
void CPU_SET_S(int cpu, size_t setsize, cpu_set_t *set);void CPU_CLR_S(int
cpu, size_t setsize, cpu_set_t *set);int  CPU_ISSET_S(int cpu, size_t setsize,
cpu_set_t *set);
int  CPU_COUNT_S(size_t setsize, cpu_set_t *set);
void CPU_AND_S(size_t setsize, cpu_set_t *destset,             cpu_set_t
*srcset1, cpu_set_t *srcset2);void CPU_OR_S(size_t setsize, cpu_set_t *destset,
            cpu_set_t *srcset1, cpu_set_t *srcset2);void CPU_XOR_S(size_t
setsize, cpu_set_t *destset,             cpu_set_t *srcset1, cpu_set_t
*srcset2);
int  CPU_EQUAL_S(size_t setsize, cpu_set_t *set1", cpu_set_t *" set2 );
```

## Description

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&![](https://pagead2.googlesyndication.com/pagead/gen_204?id=xbid&dbm_b=AKAmf-A71miJpLkAIkUrP1XevcBL_8d1RYe7qhEwv242pr9JRILCJPsWugn8byFBlZ77ljZ7cwynDU4w87scIn0ULmygC1Sd5POI_N0RBayVLQ3GVipIc_4)[![Advertisement](https://s0.2mdn.net/simgad/9040399094382204368)](https://ad.doubleclick.net/pcs/click?xai=AKAOjsv3SoMi_bCkyqHElPjGJR7MyWBJ2MAXPrzGHLEqSqnnprl2QiTQEpD_MXb-DBLQv-49rZ_dYHeRo6Kuv0JKLnJrGF_-7mkykmzWFJXSVMaCIWpLxZ7q4bL1gLmSveTYSxtgsjHCw2r-hvpts1ON_fdHYqOtrq13HyngMMmF-f5i3pMu_8tN2Z3QeqdpDYeUsCPHkld3a75VYT4ReoQdE3HzdOEOA516JZbIEiZkDzwI9yEtsPrsMjDvhcvq92J31rYMVahXZsFkKb5p6w9kd4O2UkTApN9oPuxxjncSRVdjyQguGkNXKbNFTotGtOCMuEe6oJzEeB9MpkK76Cd6UmsevGzxnodinAeyqflxsXZFH6o9Pksocp3y8d1eLsmd4hF5khKUTFFFAyzVRvENS94GgPAKlNMRiSKqoc64byQ8ytldBf8AyOi9hU4UrxoEgg9wdSzLZuBTlHMvtqJoGB4LBkFoGviKg-UDda1QOnkSfScupXuGgGvSyeC6mEK6gQUnNRP8LQLM4TZCOjrLBCLj13v7VvO6FGIkwB5lXLsDw7hEpQyIdK95bz1191ybBWwrkIa6o9FekVk7PpAjUAJwinfmIfaFcFeRpgegyk9R8CSXYEWEf10k0bPgjBOlrbIjVpeQiQzaQOK2i_k443M89utvgjEKqA-qKX5nFvdAQIWM7tywRlxUibR9YTvX7wqpHOhO3kK-MsTWqwthenw5vtvn9VVVBSs980C7zMgdB8j3eWa6KXHqAjGxtB62V0CnqgdYE6STK9rRZA9T6qcQG9Lk1nIkwJvonTZWw8Z0ii1akUACA5SmT5yybR6G3iRtTJnkstUB3fKiC-eLdYiVzp6Saekq83BVV5F1yteJ8CGHYY-2xRH9kCIR__TPF1Y3_FAjqKKAL7xdMcv0WhpoUR-7_2QGE2OfL2nGcYXi5dIzQxj1S1wHZC3susYwr1hOh3dZiSQ5b4EmN15TlHY4AFg6vWZPCiBRs5VKZ_imXbcxfgndL3iKgPrzyN7SIAzlitC4_uIZDjqZrxV8KaipDiqnnSilPqnWbZ6G9u6RkaLrg32YOvubf3Dx10JwRFn1tahO8VkzyX0oJPm3zLqZ2iqEt7KX5IC4VbxYqrlQivS0k5jdrP4EdH3LJG5Rr4CO6ro_1gNjxLRkTyuBxziWVnaiXi-oekMWp301qPgalTSPGjEJgOElShmsYb_DvM1HMYdu9rEg9045-2Nj9S090r8c6JrOXqCFU1gtZ2RJdgOoBZ7x7zCKHsK0-m8SijveH9aRVeeM3khOGpis0EemzyKkvr7hT6S33uCqP2cnR3KaEXXDIC24upeCAjRiEIon1j-GnAvjjihy8XbWri0Ay7fBXkcQzM3-u6tpsJ0Nq6QGUJrwlQsOLuTEHSPhMXj3yx_e1eyLRqj5VWI08Z1CI_vH-RVN2zBcKJD5o5eNzdecJTslAtHgz2jyTTerqmJ4MYieLUIMuCg4jHcN08qjct_KPRk3C8dRlwY9txKqHtGyeJry9tq_p4s4YPfwiSGkOzZJbBTj9JevdT7PsFjR6DTVRpuOFNc7YLuRzeVgPhgB5ATzxKSNlt4DVYV1Wbz3qy347U_FL9hp8LMMt7cPe8p4Lfur5u1wCzynnhChHFkKilao9I5akHqNXCyQdyY2xI_zXQwoP8z7feqnPNPX-wYolpq1J3DBAIiJmqitybBLEQ4KK2ShbYe8RaNtvso9wrXehak_NQ8dlu5GW2u8Fdem3Rv_PxJBU7dB95wWQoOMjOFOepjb0dH5XMGJPhvPvx38QNfv5B8oPYFyyFWqYf9j_YmrGryrG3nd-yKY3Q&sai=AMfl-YTEIF_WkIu4ytX5OxZULYVOyd6mbgLu12QGs4LTDZ-YtHhG41t-I975jf-2bGVeeEDrdMu_w7o1avQYLUlDyfG8MP1Rf-mQ4jzRjn8Fuf7QAMqronHFeXNjnQduK4d_r78WUcV4DIKva_risEAL0fF0_DTONvxwrLYHL-DpX4GS7bocKgE0vdudxgG_zqUlbLBDzMBbn3FkxL-sJH6hLs4RM5WKGwgldTqTuGNjxZEbebld9fgwFetF85cK7zcB5jwBYKfYyVd4qTGYwTUYM0Cyu04-f2AuEhe3haHwpyt64ZsbZQUkg1L3Nsv6T8w_tnC8tco3Fl4QRhLc_-PreT5PYh0F5afnNwY0F6-UXMJwE6Hmle44veFBIhfJ1hrxFhzyVyfQYIw3opYb_nQ5iniz5RBXx4okt4Cs9QDW2D2rbqAJu1l9D5kOxXNoAfgBEIq0HJ1g-L8TF2kAOMbVfNcyi3F9j5Fc_FuntyUgcgfp7rh33kt9zSlJCyxZAlKXWYmoZHKvgTCmMqMt7OK2CnVX7Zrpce1pfQme0k74tPckm4-a43mw9XgKtHAueaWOVjXvpfeceRVTWB9RKQ7xsscUvdGhF4Qg2hNjIy9czs7So_-3gKB7x8MJ-s6ShK-WlPXTiIyJStXxGXrroJmnfmwznUdP24LnESS7xUpN2ttuxr2T0mmSO3tAWX2qXNTELgaiqZMAlD6qmKrnL5NE-U74escaZSN4ZgJFle-7c6E3FRUujwgbhhBCptTrKrKGFzE&sig=Cg0ArKJSzJh9NPTAvNc2&fbs_aeid=%5Bgw_fbsaeid%5D&crd=aHR0cHM6Ly9rb250YWt0LmF6&urlfix=1&adurl=https://kontakt.az/ru/quruducu-masin-hisense-dh5i804ub2d-ru%3Futm_source%3Dgoogle%26utm_medium%3Ddv360%26utm_campaign%3Ddaily%2Boffer%26utm_term%3D336x280%26utm_content%3Dpd%252C%2BQuruducu%2Bma%25C5%259F%25C4%25B1n%2BHisense%2BDH5I804UB2D%252C%2Bphoto%252C%2Bpm-18%26dclid%3D%25edclid!%26gad_source%3D7%26gad_campaignid%3D23835607810)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskVjzw8kX88_spUhJGpedQtzVjZdWVMvnzs1BdPaNYzPNJAYq66dQSaSTLTnqmIejjBdZKm48zFQGVqudsfZQIJUWu6PQ646K5X3E3TmoKarAZw54-3u_bwhqV-Hz5MRB0S7bJVEaCV18hdEXuAYhLWyXS3YBsf46APBzhmUNYn_1dUeLdk5PFDmb5K7JUCCa8yRX-q1PpOpWnE3hKlsm5WV3hr0urxLBCvjStxXw3cyVSEeNXTLlSXLOmcC7zbsYmy0V-9N9v2iiZlxL6bvo6n5YF6X6gzWBKz3myEI0H2_HZrkHx7qpryZLh6wW9Vb7RS61DOdCmEBWRSWw9fogMS62p68dt5un2e7Hj81CyXBjPfkt38udTnDbJleaAUNBiVjT9VwN954Tk6ypIVp8eKkheJzVa1KzX6-vJErZpfuurjBSUoVx9Mg8AK3J8c6vuI-ovobiHVeekjcQBtI-CDGS4PlMpoCvb4WCMumWv40qL3trI7BYxyfPtiBIbVRAVwcrabRz5OZQ63fMJ4fmbpGJ82gBGv3OPhlLbU1MtkiidspLeOMRr3jCuJ_6xmcE3s5LnqnYIIANtFhdORq24N1d9hkrOslzq1bEsuJw7kaACF8iGNAkm8OEgEeTpj74HG4zXnfpsQZ8mWo-Z2oyLZ7y88acnPDjWpK4ifKevyX8bJaMgoOWclzu6BaOHkwbDd0-a0A_WXmkMhVZvrDzyrIRWowT7UJipeCF70V2c46JdGdRV5uPbhRLAkAoPv16M27qaCqJMXVP7qJAxlY7dsRtVKR3TlefKrJL4DGvOLFq-FG3vMNk_DWDzvp9UcUOouvKUM0dY-UqAeFpK4a6XZzfud42tcCysVDNONAHOUdKrxAGxN91P2Hu-NcUVjRDmck9Gd6PD-3fhMhk20wEsh1HRZOwFocdihUd0acULxDzYwPrvN-FjpAUI4DBvIyZbocmx-48fqvUhS0UBH-4DaE1XQj95pOUYv5Cv7vd1N_c3-pg5dICQVujzsNin-H-5C0saWYEmWUfTfFv6H-5aIRHZOF2EEoTd-OGu1tVOqvGy40dhEUQNo_qQwO6e8qYvug0pTdBcvL_KZFyW1mgnhuANTh-s4_wI5qxTzvD3H6uIMdHoge6ayCoARjkc6CPw7TmemNIckorY6ldEHvczY8eFTkSP9wCrcya1BpAvvJ7-DBYeKquhlBdlyd9NLYKHcXuy9wajJ38BCBxnFB7F7-g9gbF70TxAjebso2ciho7DUZHbX04SXsCoY7ySO1o0435Pc2It_s2M6oeWrQ6kxMqfCs8doZhTuhNfGQWeMU9r0qD2YVAcPTElBAmhdCSQcpo_wfWACyPFxfN3zcjXCoGI3eIwNGDDM90Asgi3nCN0bxWrzTGqQsWpewvDoXIZmYNm2RAm2ZVnQ4---xcCYfZsO3_qGYWplQRkkVMZsg3QMspKHcFHxSspWtzGXqy02tC1XRga2FAnjmYvNIvByZhf8-TpQSoaF5LZv0lLt0m53UQhefE4IKghjNj8fdNHvc9ONcTsFEhX7d0LaI2DLkhHTftDILePXbFC6YHNKmuhll51GF_lk7_lMvxZuzSI0NvB3C35wBxW1TjVX01faqeBZfI4PhDJXXKHxzSg9VJnbdPQr1uQmV-u3v33xdN5vqWoG4nEo7XrWppZGjGtZY1Oy-PtmcVGsEP_JWNQZEw94Qffauh2bZoaDMpSE3GfmBxQ5DiNssafYWjdxnTgqoD7CfW_Am_dtDQKEx6J3IuMbPBn7bzh9EimPgMeQKhpdpNIhSY6jt0R3S3IaidQNYhEcFi6GpStWFE75Fqoz2CaqKgVMFaen5gr7ISxuyKtncUgPt3ENLXOKGbGyz4O3w2YWgZx85xEvUrwXStl6hNQytnyOqMYWm2VPqstQy1_e_5qX5HgQ0DzTo1e_BgP3yi9T8yQCF9Z-heV2x8kpVksJMAJZtHBvLQR9n5c_vbxhiWg5fF6KRMMd5-av3_wkyvjDqqW3Gsycymv0tAMyJnTdClySyW6K7W6yTiig0wnfzLpnLxHVH6YuLbwNetHwwB7KculVmA4ZfhH-BHTZn_JVo1Jern6fbxCthvd3b8MBwnpRd8gandZWvgn0RZzTggog4NCuQ6qIYKOi84hbZdi-191OClsKytF6bFQt7wPDdyWRDJTeO8xtaQxa6OqTJTgwPLc9Sn94-Qty8Sg3AJHx1CbNT9w)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaTOFSpzL7vLGHWIVtFECm_T_xE9FQkV73v_T4IRm6Hz1NjxYJAWjAZ6aGAxnVI8lwbNdeliCXQPzNNU2feNJwjvTVlaBA) The *cpu_set_t* data structure represents a set of CPUs. CPU sets are used by ***[sched_setaffinity](https://linux.die.net/man/2/sched_setaffinity)** (2)* and similar interfaces.

The *cpu_set_t* data type is implemented as a bitset. However, the data structure treated as considered opaque: all manipulation of CPU sets should be done via the macros described in this page.

The following macros are provided to operate on the CPU set *set* :

**CPU_ZERO** ()
: Clears *set* , so that it contains no CPUs.

**CPU_SET** ()
: Add CPU *cpu* to *set* .

**CPU_CLR** ()
: Remove CPU *cpu* from *set* .

**CPU_ISSET** ()
: Test to see if CPU *cpu* is a member of *set* .

**CPU_COUNT** ()
: Return the number of CPUs in *set* .

Where a *cpu* argument is specified, it should not produce side effects, since the above macros may evaluate the argument more than once.

The first available CPU on the system corresponds to a *cpu* value of 0, the next CPU corresponds to a *cpu* value of 1, and so on. The constant **CPU_SETSIZE** (currently 1024) specifies a value one greater than the maximum CPU number that can be stored in *cpu_set_t* .

The following macros perform logical operations on CPU sets:

**CPU_AND** ()
: Store the intersection of the sets *srcset1* and *srcset2* in *destset* (which may be one of the source sets).

**CPU_OR** ()
: Store the union of the sets *srcset1* and *srcset2* in *destset* (which may be one of the source sets).

**CPU_XOR** ()
: Store the XOR of the sets *srcset1* and *srcset2* in *destset* (which may be one of the source sets). The XOR means the set of CPUs that are in either *srcset1* or *srcset2* , but not both.

**CPU_EQUAL** ()
: Test whether two CPU set contain exactly the same CPUs.

### Dynamically sized CPU sets

Because some applications may require the ability to dynamically size CPU sets (e.g., to allocate sets larger than that defined by the standard *cpu_set_t* data type), glibc nowadays provides a set of macros to support this.

The following macros are used to allocate and deallocate CPU sets:

**CPU_ALLOC** ()
: Allocate a CPU set large enough to hold CPUs in the range 0 to *num_cpus-1* .

**CPU_ALLOC_SIZE** ()
: Return the size in bytes of the CPU set that would be needed to hold CPUs in the range 0 to *num_cpus-1* . This macro provides the value that can be used for the *setsize* argument in the **CPU_*_S** () macros described below.

**CPU_FREE** ()
: Free a CPU set previously allocated by **CPU_ALLOC** ().

The macros whose names end with "_S" are the analogs of the similarly named macros without the suffix. These macros perform the same tasks as their analogs, but operate on the dynamically allocated CPU **set** (s) whose size is *setsize* bytes.

## Return Value

**CPU_ISSET** () and **CPU_ISSET_S** () return nonzero if *cpu* is in *set* ; otherwise, it returns 0.

**CPU_COUNT** () and **CPU_COUNT_S** () return the number of CPUs in *set* .

**CPU_EQUAL** () and **CPU_EQUAL_S** () return nonzero if the two CPU sets are equal; otherwise it returns 0.

**CPU_ALLOC** () returns a pointer on success, or NULL on failure. (Errors are as for ***[malloc](https://linux.die.net/man/3/malloc)** (3)* .)

**CPU_ALLOC_SIZE** () returns the number of bytes required to store a CPU set of the specified cardinality.

The other functions do not return a value.

## Versions

The **CPU_ZERO** (), **CPU_SET** (), **CPU_CLR** (), and **CPU_ISSET** () macros were added in glibc 2.3.3.

**CPU_COUNT** () first appeared in glibc 2.6.

**CPU_AND** (), **CPU_OR** (), **CPU_XOR** (), **CPU_EQUAL** (), **CPU_ALLOC** (), **CPU_ALLOC_SIZE** (), **CPU_FREE** (), **CPU_ZERO_S** (), **CPU_SET_S** (), **CPU_CLR_S** (), **CPU_ISSET_S** (), **CPU_AND_S** (), **CPU_OR_S** (), **CPU_XOR_S** (), and **CPU_EQUAL_S** () first appeared in glibc 2.7.

## Conforming to

These interfaces are Linux-specific.

## Notes

To duplicate a CPU set, use ***[memcpy](https://linux.die.net/man/3/memcpy)** (3)* .

Since CPU sets are bitsets allocated in units of long words, the actual number of CPUs in a dynamically allocated CPU set will be rounded up to the next multiple of *sizeof(unsigned long)* . An application should consider the contents of these extra bits to be undefined.

Notwithstanding the similarity in the names, note that the constant **CPU_SETSIZE** indicates the number of CPUs in the *cpu_set_t* data type (thus, it is effectively a count of bits in the bitset), while the *setsize* argument of the **CPU_*_S** () macros is a size in bytes.

The data types for arguments and return values shown in the SYNOPSIS are hints what about is expected in each case. However, since these interfaces are implemented as macros, the compiler won't necessarily catch all type errors if you violate the suggestions.

## Bugs

On 32-bit platforms with glibc 2.8 and earlier, **CPU_ALLOC** () allocates twice as much space as is required, and **CPU_ALLOC_SIZE** () returns a value twice as large as it should. This bug should not affect the semantics of a program, but does result in wasted memory and less efficient operation of the macros that operate on dynamically allocated CPU sets. These bugs are fixed in glibc 2.9.

## Example

The following program demonstrates the use of some of the macros used for dynamically allocated CPU sets.

```
#define _GNU_SOURCE
#include <sched.h>
#include <stdlib.h>
#include <unistd.h>
#include <stdio.h>
#include <assert.h>
int
main(int argc, char *argv[])
{
    cpu_set_t *cpusetp;
    size_t size;
    int num_cpus, cpu;
    if (argc < 2) {
        fprintf(stderr, "Usage: %s <num-cpus>\n", argv[0]);
        exit(EXIT_FAILURE);
    }
    num_cpus = atoi(argv[1]);
    cpusetp = CPU_ALLOC(num_cpus);
    if (cpusetp == NULL) {
        perror("CPU_ALLOC");
        exit(EXIT_FAILURE);
    }
    size = CPU_ALLOC_SIZE(num_cpus);
    CPU_ZERO_S(size, cpusetp);
    for (cpu = 0; cpu < num_cpus; cpu += 2)
        CPU_SET_S(cpu, size, cpusetp);
    printf("CPU_COUNT() of set:    %d\n", CPU_COUNT_S(size, cpusetp));
    CPU_FREE(cpusetp);
    exit(EXIT_SUCCESS);
}
```

## See Also

***[sched_setaffinity](https://linux.die.net/man/2/sched_setaffinity)** (2)* , ***[pthread_attr_setaffinity_np](https://linux.die.net/man/3/pthread_attr_setaffinity_np)** (3)* , ***[pthread_setaffinity_np](https://linux.die.net/man/3/pthread_setaffinity_np)** (3)* , ***[cpuset](https://linux.die.net/man/7/cpuset)** (7)* [](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskW-b-9hQth5X-rzN-FiMkA54WmjNmzMoKiklOkoN69q-gNcxbfV7W2EbAOgK192H3xXJkT2bTorIbVaJ4sTYQwUVcpkSMuXPIDyFvE5MUpFJijejwDUITI-UanE2BMS5X5uTOMF0uc2SAO45jTy6vrmjLYIJ254McGPVt_tqr__T29mq-HCtAczjRWwe5_lTvVIlG2d1-MKiUEq_sVHxVpj6MR9NdwazLX75DxMY3tmedZqKPIEXx4qF8CMKVzMDxf4CFErk79PUpcRyDWt3L8BTUkQ48nEA3zMmnhsGHtbaXCWufCGigaw1ZXPlGfsi0b7UfmuXtfmdyMOPq_kp4wNnlZpFpLE4fgfTZnDFcNfev59a-mmVmj2-c0HULEtrnotIPmtDKj21Fcu2JTO823g-ERGBbwT3W2HFF7VQ1fH-nRokDVNwpj2LgSumEp9BxjOHBw2bg6UaXlT2mREQeiyGIBdNBK61wzxK6MdqFaiT4ThGMxshcptoY51gUZyeLfFylWE1CG5o952fJ-fdeMvgTSQi4LzvqNA2MpWVPTWak8hkRuF8pejcvON-v7ZYk7IH21jp30LoraakWCNSmkkZrvllvnbhJpOTc-i6w_7niPeSAUKtlh8YzPXa-66vgCEuCr4fnYvZgVSCPcQm2slOGgE4_cK0dE9oGBQZEnmG138fpRvBiCpxs0AX8hG3e78prUSNPqs3RVozQzSnDDPQ-hXtdVop1HQDt3S58riXA0xZG-UXiyUE1ARzO5zjbbzaSYGjblEuZ5NwrlXjTc0J8y2302-mlSYO9s2_cGq_YIKJJBkv6VjPuG9HsC7JwOKsXBTlL2pfDwxTfO7V6bzeKniE1sQodXi4NYD-1Gu9LNslqDNf-FIC4F4jGg7tNhobBNOjtstPcVDDzAKCl38Bf7jR_eDYLMDplRfa_CwoTkAKx0Ru1r0TxC7kkdUmslHG1XPgX-40pJ_XnBWYIrVfQsiAuooZc3xoudUACSvZXVqt2o05lo-Klkc0k1XMTm9ablTeUQjGGmT8c32Ct05TwJpnQoE73OM48o6eEskOhEgkAVSTJix40GGMliNcITh9-NIAheO7Lt0M_2gbd_zpTDVzR9KCAB7Mx5q16zEJJ6NmrPkLU9cxblv8m8SxTTsLhn7bfCFRyd4dNaIRGALDhYpAX5bL_Cvhzuu5_TVozr1frrxTv23gnfhO6n63rVlpu8L6yC1wl3DdUTj8efAInR5MZmfnYvXdNw1LxiG0srZbARKLWizHCS4yQqoDI1QLN-8oD479A7NJpUE4rG-LP-qXtlPaNd1j1a8E9iIxtDGy4KlhdoWKNXr2ObswoDt4JnS6opxRVDWeKwE2u5lKdmteO7NFcfPMqgkH6rwxDzlPMcV-Fw1bQgvReedOYglPptCuDkCeVhwP_PbTsGPlJGbQOfM0-adGm18sBeHBhHsSZZ367O9W9IMQydkdU0lf3ZAd3pRByQ7PjwxJTd8w4KZMycUD_IQFOsPKlPaLqBB7kfMRy2wllT7n20A2BcTZsZ7KY6TbO5gwWZTWGQRqlIlM88CVUCIfOggtkkCIcAg4A2dX3kruApCHKe4ZSvKFDjYwOot6GSH0cP_rRAG-Ig6_PgrVuQquNRas9J7o6hQBoLyaD5J7MnJqK3Zv5zb5BCiNEWoapzf9vCyAsLoNS2371czdiFxG6iyQOKLvluaKy0P1kisi1Raf8HyMuSOOUC-pT-uKRbZ-Ctk4nsvXSDzitxNhY0NQ1bfxcCWCyfma_81KsgxoRrPM-fzmEXb2D11a9jPqk6dA-JyqUMVT6b5c5A035dHjAPzXWJgw-N3pks-hiZSlKwM09eKvyC7oOQLA84xpf86lo2ZHH08XZq3r-gIJcaA22UhI-8lO_FN0WudHzqKU7schq3K1KXw1HXTx6unVdZ7ITq4Itrhp9rweeP7VNsjd1d6hbjooXENT__cnZZFes0EjN0kzQ2ZKOt3UKQR53PctzBsrkLDyozZEabe-gh8jIHUU0PDSwIDzGXOSYov3aW9WfviM-xWaT093Pt2Nl8dqN-hBsojQNfYVvLWmyra39e654hFDcVraRyvIHxeTVG-bHQC8gWxqz80X55M2lue8qNuqw11PbBfW0Io083lyt4WT1DVp62WgGMjR_LKDrpbcPRbretqTmkdxysY7GGA-sMxRy2JBJgVEZOzJptOunJpSe0QtFCyyHULWF8Q0aZGZ4QtqXX6Njrw1h-wVOx6E_cVpCFRI24n_D7veJ5Q073DJXsWRD5qCn5rlhgShqkpEZ1xzEXBFINNxyTHDUXSGB6Zq5VUyvNWh0IRuG-Pg0QuQNO5gmO4L-jktIWLUkT-V-u5DjA8rw4rcuikcnU1omRDLX7yXq5Sd0_pZhk4q6fQ_5NoBbVFF4GQyw&opi=122715837)Learn moreReplayLearn more![](//www.google.com/ads/measurement/l?ebcid=ALh7CaSpJr3P0Vf3lJ1gVUTUuBbS1trLZKPnWI2kZRo0Q19PgwvphphYTmEwB8r8xZMFmuKDrc6FGiVGnLx07rhjOkEdyusQyw)