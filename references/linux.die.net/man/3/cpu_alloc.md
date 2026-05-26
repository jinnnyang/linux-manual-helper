---
title: "cpu_alloc(3): macros for manipulating CPU sets - Linux man page"
source: "https://linux.die.net/man/3/cpu_alloc"
---

# cpu_alloc(3) - Linux man page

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

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&![](https://pagead2.googlesyndication.com/pagead/gen_204?id=xbid&dbm_b=AKAmf-A8tVuoz2wOmIicmiruPN0UXc3nkmzENINVowzJ4eZyMOabSFj8-GgmmaQTuY-23CueBuoNKIYMvi1s2ANATLup7e8VfuamUXgPOKQkufiDVydtTug)[![Advertisement](https://s0.2mdn.net/simgad/9040399094382204368)](https://ad.doubleclick.net/pcs/click?xai=AKAOjsvPHtPD-bYrZVTJAsbKpQWY41OReFbRseXYB4C8ddoUPjnvsdHnPHH5QBDbB0ikXzLs2Uqe3bdsCKFP-RTULIeVvvyKI6veJlJoSDRlkQbiZXCUIpJj_werjXzOp6si7Ub7dzCh-cHckQOgd8pXO3Cpo5tTmBvSMo8BmLo1eI6hMRT2v5cAU5DnPczgoS5-IjyEKSbIDSs0DBsLz6pP_jauX0DFXsJo_f7mRXbR3YjW8t7RgLOBQzIkgxlFWEiZH8a5P4yjVjkTHAQiNUvYrxTll6SL4AHrAe6lynqtIzukOH2YaoGY6nWRKw6vckR41ITL_fTBIH2Z3DPYmSat21V6vm5AjWW6YPVyoDmdsbscxYRi0UaN0oOzzdjSUEhG_G3S6TY3YwtBy4m11uujP3Ra-3qDvAAtJFJAZY042t4p6CB8Wd26pDtDfqOFry-bygcDHc1f3vZDHL0rhRyjm_Ojng0CMsyKLrEAuMcp3Zv5JQUsH_maYmbiSGM8V_Kl_hxE8Px7eNtuXWv0aa6QUC0-roMWP7vNew3aDtgzvfnR77jDqgl3OBHT5kG8bs-qn5Yz4FYtkXA5JZFr1a_Whac3Y8nOZEnyl7OOdlwn6AmM_uYlIsylGEuALBexwYKxkokxFQ4nzNdN1n8Hf5nuVZJub10-6hXiCy9TNXU10PPq3FR2boid91rFUsPQ3gllG1WLDLZlzjJMx1p5rH9wDOdkKEn43QumH-Gd8haDrK6KSmHY1c8fNJtxuB-RqaYjsDDsEU3-QbyrAcwEg3jZZtjmFcRpBsHaW9217JkDkhfmYifSEZg62WIRRoH4FAlYlmiiwJN_Cf0CYaL0X5m2E85kgedNx_Uw4auuFLNkDyRiUyyz9sKu6eAgY0TQYJ4YdZW8U2yAhwYzf1XaYCLiadti6kOFlNeSc-CV1pfET3mmQY3UNfkpWKITG3-keAQRoAptnbEp4JrbIqVVS3L_a9KoTx-dqW1RG-oCgJypKVFlO5SVp7VQVPQ4VM7RMUUHgadA3XFvJODs_bJqWF-KLsXTjeQcTJX3pSGyX9Dd59f1sA_cqAf-4m0BqewP1wMkS0pXut2n8VSW55MQ0RrMNiuZxfbA3J458COCYIQFUrKxOFojFOlk34XeX26WH_OtqUUZHPjwemF4sB6XrzYilGaypMPvTmW1voJJqrip3LMXBYKPdnQpjadLoNuD-nrQFYK4L5MmeR2CFDxFWnlunRT9k9pgPaip-OchJNwUj1O-k_j8TgUWQiURrcw88yNpB0E7Vsl5X_GfTpu2AlB_FcNeBw3fYUdBkZg9qoV6Uh8QydHd-NPK8yFdI35_RfR-yBCO9ta9nJfH4k5OZcijlEWyeV1AP1En2PgtgdeDrwjdu0rCje3C-xRuvw-0XR5FnDwnqF99ZOPywojS8o4YYDma-Hd4eCF6SkCvivnCHLamNcOnWcmdT3ErGwbGZpZUesYKPuUt9Wrz6P7boWYjxnOGQ8YHZpu5FOn1yvZEMjnGD62sIX2LFV06Coz8IiNyRpPAg9K2o0u00GmvnpnPO3lyjn92_O2qk89WGI7qEZvALrV-0nbsPVTW54vUacuNUbs87y4boaFcXxnSKJcGYkhBHEMZ3OJTRqj-3S44q0FqpzW1XAuD_hOn14NoIfO7SJGsTsMyIhlcM23vC2G8Lv-uLkOyDagd6KGBxlM6mdQc9q4puQkG4pDUg8K-k1WpDS0LQZNETD0Eg7aPFIk2gvRdz_Ug4ZWABUieKgVm86gNH2ewxQ6M25snwlQFmf2Mf5ENuX15KDNlGabTd18lBIt_9e5rXXBAelDR6FVYdLm0tg&sai=AMfl-YQvdSZHPs91MmL7vmIGIvRp6Fzks6E2J-nPhslSP9UOlkr_KNPPIrIFrjJ9cJ7LHd2hSuBUewINoZPiXtCUz50o1lTcNi05K9YO4YCWQq97vxQV9AKL82gwTzFq_y0ajPFZj_URflgAX5BIjIU7ngvIH6tdPpaqcjpwm6IUagMqESmwb8CxKdyOe39NvzWOm74Gd2eu-06pb-mW1W70007Jb2ChhFrip78NPcxd8dODF3Vw6HSUFg1C6GbRjAQrvaqpniWbXMiTXAK-XUEYyA7-Zbk65fp__go3FP6DN1_dqgRWtKMWnRQKFz4Ytq3d3ABuRcefrFJhsEymSRgksW49aN21uyozwh1igorwxpSSiWu1ZRsYEVDA_9E4oIitvOjkWQk8MMIcmb8XabjC0M94Ld1ZYSKuNXMfVg0ybqSd3grzBMcmWRt5SDNVGMQYqpsYHITPmUNqL3MX4ifPYF9plUKrr7AsZblr8r1V7QVxaDD6nFeY61sbNdvdT40_DfoZiDg-TD_Qs18G5rt0RpIpFfaAnli8GzUrlB346UdcFlwlSjuJWIsZL2ZcPjw4gh_Iui3TLBfzptrQ_8GUKR8O4v-h3LdPW9fmWZXRW-ZdAOrxZGb8hIBMF1tyANwF8BpjEfhuzqEmThOJGu2OyDGeCqrYhJCzVbqA90Mi355UTkLazinDCLDtLMlWfJXzeGcBSsnjTdGCfIyaS-BWvy_yWuVTPRrKb4x3gMOzK4gcltiKaSz0IIFtB0jU2VEc1LI&sig=Cg0ArKJSzG8DV9tM1r1U&fbs_aeid=%5Bgw_fbsaeid%5D&crd=aHR0cHM6Ly9rb250YWt0LmF6&urlfix=1&adurl=https://kontakt.az/ru/quruducu-masin-hisense-dh5i804ub2d-ru%3Futm_source%3Dgoogle%26utm_medium%3Ddv360%26utm_campaign%3Ddaily%2Boffer%26utm_term%3D336x280%26utm_content%3Dpd%252C%2BQuruducu%2Bma%25C5%259F%25C4%25B1n%2BHisense%2BDH5I804UB2D%252C%2Bphoto%252C%2Bpm-18%26dclid%3D%25edclid!%26gad_source%3D7%26gad_campaignid%3D23835607810)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskXrVPgE81HYHqONOGXhd69k_9ipVozL6rAKiNdwTmpwOn9xbH41tGX6Ph_PXn6uExiEfp8ugxclZVrEFXqWj70yVgLqSb_g-BP13qbd0Y4cWP6yuErMTaafIk-356Cu5PLqJr1n261B8_VLLllATiopIsspictvXmE0mCKv4OBhHUH-57Rxot08kvl1HE70d3sQWjjRgeeuD89FGQXiByX6AGS85jlgK1sCc3BsSszUAM8IZxoCBj21Q_OfxGerlSJTNFrVGcECz9AfAzZtawOF5hC4YNAHlP9xxHk60DV0Sv6CS6YSKypQQ0UbXJ_pdvhw7sB0m8EL3UgbOEavZ6ZjPrIH-uxer7LcyenjHZVIyejrqzEnrKHoqZhhNhZI-oV2t7IF3PnouD9GwKkN3XBg_NZpVBFdI9q_tCxkFz1cXulUEkqYIoVcN_DdG51qKeFSKUeqO-5RzDuG8fawa9xytnsy-pQI_MJtjKQg55WfL9eZMZR26TOOHCdBABV5yDmU_lSdaY0blfPUQvqZxTjDfumv9rthuds3h3NMoLWYiv6VepWPb_25mLBcCnpmJH-odOClz4t4eNleh7QrgyTafKBTOfzAPCtLQg8inY57_kLpYvaHunskOZ8himnCJhmru6t9SXR8gagmysE9PDteKUDJKI2-iKIRAkMCRswEY1tdsCylHFmuBainBVZy7P_kwg-8SXYD7Ms4i2m82aJdcrWMthrXSm9I6KxVZ9_hhvFudvMdkV9PA9pvHqjBF8UJgCjOlfELoIauH-H7ofLUKHcmr_pI1RvfdOjs0gTj9SQw_9crgfe6y22NmZ42gTJ4ESWeRP0NI9C3SjzLejQMc22FQzgYTVddRvBIu1Cutz4OI1Q1_PS2JUc5Xt0QgRgcW6K7sA9T5gyN70A0IN4LXjf0hJzXy3Vn9Rm82BLbOsU0qLSxPLUFOf_C7hy4dVY7LwtiXYlyls8umMFHaaG14coZHxbYaCxplCISI75NVezSM0tBtgZ2UNeNlN71PeN6kBAxspdczym_c9-WiIHKCVN1K_Qt5dmVSgLkjDeNphtuvq79GTqRj6JCuKb6mseSSFCKbGeCq2OuEFudkm_r18w4yiYCkHTzadPxQNQDJrEbvCzzuLpYNoBeC1Nsi5U-Tz4Dw7pVdko1gFXjVGTM0aamOixMQyTT1j1Ca3eIe5kSep9InVJG_kdarEdnl6l1wZaHJ9npcVb2PECqaoYNcZbMVMIOnGq-8pl3kmGtrrkPE2NQZ3xbXn2qMcP2MgNH9XtHGpltnGTCgVR-kedj3QUlLw-_aVUQOPNFbdCALpnDvtuWVaeium1MeSjqHg2Wk9fUuDoEomS80-FgZ4V8pVsKTr-f92zXhfYsbmx25Eph0tmjFk9q3fJSoor7n8gOut6Lyy8yJPo0in2_5wd54K6yfkiZ-s-aU4F6tU6SheOGmLGJuRanf1PmazbufE381fQhF244Iq2EukSJ0qdBSR3FFcVEpHW6gQa7zcD2in_ZlvyZ2vCJu4vCl0wQrHfHjQLtUBPFFr66Hn0f2SEenpUOMWldSq35U5vF0u430P5DDZCQLJrx4qIe8xaC6Ohb8anxtsj3cnY7BYqoKkBhbZDzW3l4m7b61nKW4d8aLM3STZkkrwkAAvgzS4sXhe-E2ZDYvoqpFbHatJ5WUEtvq0XD1raiv2kiF4mqYvS_13BHL7MLeli4b9kgmUXDrNyR-iPFSt6SozZqT7vVpzOU6xzkrDPjKF7tIYkH-7sZGKVQAD3GQumLyhghIsvcAI7MbQg-FBUSIEC4-Yl0FMb2ptH4wOTbm_GSPW9RZZ8qqmS6rcbbN1NNxKmhaCB2t3roJCSifRqTJKsvqGu2qM26ZpayISqoxa9MmwHH5VFoSzX-3p2Jr84bie0TD-H2iR52sfsEXdY6HylYAtRnTzyoX0ETww1RdmXCJdOEWNeg0N-Mj0X8Mst2dLsa3jvJA0EUjYfglHcPKB-ayJlRof07ghGQC1Uc6jgIr3V_d0DWjidGwvuMvw8kn5kL2RbwomfydPn5df5c7K8za1G4csqbZLwR-S3THp8M2M5aWmPmMqcryF2aLpFBGcZbmbleBDO2axQdLHMTCXRZk_IvUvt62MxFqv6vStFhGRb5ldu8fh0_BfNa1JjLGu3d1VUXOX2KrzgUb85vh1c6AzuNhmW7-56lXHBN_37NucGdE15rXmOtBflwkA)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaTx4XCf3eCynUfn8MQghISnSrtQdFSP9432rIMrjft_uLlVgfOubvpWMU5ryL-0WO-NjPDQAVIw2_bn-nxzTsvrLPOLLg) The *cpu_set_t* data structure represents a set of CPUs. CPU sets are used by ***[sched_setaffinity](https://linux.die.net/man/2/sched_setaffinity)** (2)* and similar interfaces.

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

***[sched_setaffinity](https://linux.die.net/man/2/sched_setaffinity)** (2)* , ***[pthread_attr_setaffinity_np](https://linux.die.net/man/3/pthread_attr_setaffinity_np)** (3)* , ***[pthread_setaffinity_np](https://linux.die.net/man/3/pthread_setaffinity_np)** (3)* , ***[cpuset](https://linux.die.net/man/7/cpuset)** (7)* [](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskVLvpu0qs2_2F8kB4_HsVHZW-lrIbJ8Bh0Wy5CvHwbTh1AESPHJp-uZnn8OTr8d_EHNqwIMylEBPxNRcMfWmoUxQa_0E3jPSxM_dycgAXL7OWCytNVNbsrA9EuNAA6SAHSBUivTtExU1oHYJzx4RaAHST6wAyenAGUkItl5j-UeSivZOV5bzInag18XQmvfM744pRCQDyQSBjT0vTkCDQ0NiBpGJnrIVxZsMlUsnAjtSGVozz8MOZEp5UUjaW--XFosRJqcKt2S2VX56WqO4fDGjzBzA_mB5-n9Nf4rU1PTDyd38KjHQAuD_7tY8PiYUc7GbDo7ni-RrRDil6QJRoYoGKXHcJ9G4QBeY8HMM5U10yzJbf3xW1KzbFCHQQ5q8YaMXd3J7noE5gykF4SJfZTjbT8JifGyG4eStBfC03vZppYlM_MfYJVPMXSypa0vDItYMGI6TQ4ud_6tSIcNnLMtH3NOtFXemWQa2yyqSvszDEtAFsJJlgdPj4SgRFby9pfgs0TKUHQ7Z_FaXagamnCbmpc0S2Vsg7fmOgh1ZXw0iriPl_JIrJGcHYCINP2_VDgz5tByBd6xkUVssEQymynLZfiryy889OMlA8yH34FQ41Eo1Br-rHXIsf864X0z5xiWQBoOLXftmm-p0wYVhJ7Khbobp4raLUJhGNtOJYksqpbWJBqPQS5iXxPdOi5CN7eAwXQ9kmqp7u--Jr9GCau0ytbiId3yHcFg9tI5Ym7qPLKGR5RTQYobh2tK_4ICIb9OiDRoALVs4oe1AUyKThnpmHNJgKiSeEYV6CMpd30RFExf78Z2B1ar6gdddgLJ5OVVisoYrqwcpMg15M2yog6F_n_FH334kQmBYbxbrhDXiMDVPJOLxQzbEPZ0IdxBJ5Rpi5vxCh-L7A_5vCSS7FGZHvIleOKqt9QE8rnEl8qMwpOKGeACfMiyI_jC3wa3B229VppsWTy3seT58hgH8I3FqDvr050xuz_3HWfL_dewxHQVt1KPBBP6JUfBgJNvHK3-5ndpxzzSkIP5FJ6Rp1ZvqSqyBPL3S2OavgxA_6FM_j19jsVdfnkhMJr8poKZabTQbpNqeQKOjIDHFvHPjlpvS9VW49ED9UuhM4UU53NHwdpTL16CuC6KfOpTky-AMu72SWhU48vtEpGUCUkL8AJ_nfdM7TunU5_9i-a_98DdSYOpZgL_vPYrSZXiMKp9p9e3OQVGJAUFAdSGVObN1_DEkxZcEwkVy-y3mVkicYQ0wJnHRVRYuwsAkYZGOG7TKIqDae_YxE0f_qAtkpl6wrjrF6iy_lrVYD1-rXpApd6pTNmkcBAIS2Yek53DKn3KHbLVcBKVkDN5leu9DYN-GsB5VbxNTteLCwYP_g0GN2waicVVtxaiCNOEiK_fx3pujyV3v21Sitz3qMlkbIgx4EQnSqA836MQyJH5MN5fW3ZHcG9xwXITINYcQVJTqFZkQLfU3AwKjyfdwRFU8xk-XdClXh9Pj8-1UGQkGaTpDhsTOyRL-i_hUGjs31iYDbR-Az-cz6Hrg5PVJeKwe97oxQft4QX4UVlsXus6-0Vu5K2Z5H1lFclmyrEDT9cYVonemJ9xeiyRtBBK9UyU06RicGq83ZOw0Cw3S1JVBos3nLjI2wFdLHgFB9bKx0_W-Df7WsFPmk9JP8uZfHCcDt9SxZeti73gVsQ4CPqUJqBPZre4pxOL3-zNUTyC8sTxIFqfocHxdqcHijaDdoCJ8UREUXsLXkWA_BU1zM7XFQed9zdCfwqYgi_rikYEVSsFgVrR_VEPHNvpiry132-feYkkMuZ6tCH3iQ96PrLBWXtUH5NiDmMdxEJq4j3SRal1eMBxJ6h-0tY5l7nYBG8teR0jyaC1plPFBvjxJ5SLFaHj19_3f1hqfzawk0FibtzYTOPwqDtSoiqqKNOJgreSBrOsAaL93t41CwCPs-OcZbUWZxKo9JBworf9gRdlC9NZEiFgBAyvZalSP5bUpvF2qlK9DhalN1feC1HR5Px6x4acSaQf8g9AWCEoEg7YpDWfnYlB84YmeaRjI0hDg_ljWL7FXPVA9Lc0vFRswBpcDGQFXMVrAoFKJNhA4rfnGTFSzAzeSkUrBJttla710YImbw9CroOgGe8gUBNWp-eEprOnFM6XrcMTRvW32ziNVia7T1gucJYdQvSS5Jfwz7VYNZ-Im9WZ8m4dR6hxXn0uIu-FOU8QC_pE4kqbRpF-DSlUFc2rGqpew5mMzYLgebQCzyrMxaY0IuCBPUgCdp4Lc3XkRh3P-av744_EyGn2GOP_uRfRwsYEqunNa8rsxBOCACDV8koGVmcQ-6m4z20EjXHyZjJEoiV3YRM4GiyY3CLXSkKqiTwgtFr2_-cmGNjb5COIgRVwG0U3CkBqOtBgVkwe1u-usDbXVCdwWA&opi=122715837)Learn moreReplayLearn more![](//www.google.com/ads/measurement/l?ebcid=ALh7CaQAXjugQ4SDbZT0Q_Qilt01mmJySYUBxayZqqKzbqJd2u_5DCvEea6LimBxjfCYeGq6FAq3ApvvZL5ePIpyGwoGJpm1oQ)