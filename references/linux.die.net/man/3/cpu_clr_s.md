---
title: "cpu_clr_s(3): macros for manipulating CPU sets - Linux man page"
source: "https://linux.die.net/man/3/cpu_clr_s"
---

# cpu_clr_s(3) - Linux man page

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

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&![](https://pagead2.googlesyndication.com/pagead/gen_204?id=xbid&dbm_b=AKAmf-B0Xrn-bMsvrJofVOoPb4SEMXFVBPfqqcgBgL0zYaeTy0khe1QKuiL3E34HHKGhKAl0YoClwWmFNvPW_2gAD6hU6cYX8tWADdGEpjgmo6Nv5rlyXNQ)[![Advertisement](https://s0.2mdn.net/simgad/9040399094382204368)](https://ad.doubleclick.net/pcs/click?xai=AKAOjsuBvjlyDEeZ6kAxx_cnSW-Xf9G_w_mRSfGgW7FI1LvJRF6_ieul5LKAXyzCVYrwe8ZsHXAFS3yyoU_3tpWBBkJO7ReCdEtVK4nb5lhhP7nZ8kT9PNYwnpGkFCFrpWrGhI5QaDHDNEqOO6ghfN9wlAZgIg711pGOn-aHVSEHuwN-5HJS0ZRfda2puRZPOROwEa7bHjARY5D5Y_MggECZw2HYI1E1YVjqdyHKRbuDrkYTxJi9l9nuZUBuuW57vlZ6UXMunMplm7Axil_tkbgWAkcJdQSVH4dodkHEgqFqwmFUDdk2QkcmJBg9PtJS6G8G1Zs-G8TT7cv7L4O8p2DR90xhLCKQl_oUNtDF6i_gO4CB-PoSazhB4-o_tu_x1XmlP3yTqhTgJkf2N_F2mKstHatlMhYvKa1aqKFBg7l6q1-K53q_0NYpuBv8f3woLNEfVipUZCK2ODgk-b3WUMc1WU0yDxHlc5SeM2iRHFzaa1e5WDdtbv3nF-HF1Bs8iqAenzvDCjN8lLg7RaZ40kwW4-wlaSSFYQvVe9Kz0KM2UygXKaxCQfv4WbdmYnGfbEVivKKatD3jYIjndSv-4bvus3ONHKYQiRZT-Nq5hG0Uh0UvAoyQFzBkXB-eIVdmTLDUdpwY2rpuT7bK3dxoB9GVBfwvFEldn7NcGpo-ctEhIC68OqD2NE3ngc3gEXjf9UelaYerB-Uj_le6mfBxIhYUK4aJNC_-UvJ8cpIR_9o35LsEjb_xep2fp4puIIyreSet5yFJopqTOFCri-bxBSv32esGjUhbOskk_zbVQJdGElc7ezKAkT6cWgPLIMKIZnUGdOYpSz5zCvGDYS7TJnjfp-0ZthvfwnxymosYZoB7ujtXgdvCbr2xK5TaE2hF6YeSiZNE4fgIO06Di084-y2CJZYdBmbuf2MrLu6WWyAQ70Ed_3IdAqNIgYnwvcdPpWRQ9jrwCvTowK4BNjkfJ4YUuNkjNI9il8Z2Qy4ztVJ0_JSCRefdPgAb4weaEPQHEeB83OkexuBg4ObAinuP4sD10buuAeu0G6jLksmUH_UbqMWJawUoKafRmk8QucXYyJVU6tzN_89wxI8-CQYv-SBYRn5VnToM9QWMzb3g4s7lwznFPfjGbr6u_ITjyvwzPVp1JCJkTqM8c_-_GsX4g8tRby_1nBocQRvIFfdNyv16WJIZYsAAQ6I0N0SB9LMvxVrGco9gwvTgPJFY_aAUb3uhlzthv-mC9GHX9eFDu07S2P346h3k1n5C2wKc9nS4FztN6xuO6hVtCZKJm6OZ2S6cDjVI1JVq9-FaLsuyn9MEN9_nzVG8lfm9zp021g3IWQePmavNcu1s7BUUVmJoj0EuCVah3wq1oypVhgpBlo9dutrijXTpWlxV3CIXiuVxKWp9AZ_obyfzJ1XuLS7xyrLxha8VKpPWLIyYRCNVoQ_GPNXCFIq18HmVOy8av2-Z_8db3lqnIk4DyZbqBhwzNtC_-0FqP81ZcJNdpV-x7De0AzY67Z1JVJPbPAymrr7wpu50yuJ73wCTvBluMIvopNgtzeZ204QAlXfSz-EOiL6B0d1tJSaDZ8N509gnfkZ4TzySunHngTfPhKnKGOm2PGWWjKqzTZTvwmPEwlpVlqaLQbHUslrJ29WM5G2xSXi3PZhkFYPotuvLeB9COX62UXm7sV7JUJsFMZwig-QG2SKvE_roPANjsO95xbPV9oMGwq6pEQxfdHMuHs04emLgAfj_eq8QEEjdZHabNypDEMZAztOamNyeAaw2fKztyrJyracmgEp-F3MLlpnUKFunRKrfifKaDL9Gbwok3oIASHciHoq2YwBGHnqJoEPiOOS4pybyQRch2WzZVzuC42BB6YXGfPRp3w8JsR4C3Gv_UZZl-AqrZ4NIkDbZa6pNEr_B_TLWbytkj6gQ0Q&sai=AMfl-YTq7Rp415UuUW2bhpm0FoPRHR-jDQJfCjPYjacBAoLI71LD7vaxiMwsB1KRqLC9c0qJY1yrHS0chtJOX2UFZn318usgOCl90_VfUv2kdDyhm1UJddi2qfYp5JtpcO9vayftzQXygTVIyQrxOlwbaD_4aNtR071iZbDeFusf0VJWmdp6owtJsA-2d7qHUDSCEi7b8jZ2YtI28hSqNLndM4rVM4ay9WT8vybMqMQ7KxzseOtwqPF7WVaDwP1EPwX0mcbM0m0B7LliPgFUdoNLT8urREXexNbCqqPpImzhPBANdQTJP4G7E0gYNP-VJiQksX2ZrWBvVVJuN3rUBwwZHOMe1-04PaR02G4LScrXZqiZyuKY199kr6XWg_mWBX4c0ajHWth41wE87XPTFhv8hIoS-EIIECis9G-AhOC1FJz2pJ2R9-m1PjdiF3eEkTtbchEV63-ygtBK_uwoSlMJZwJuhGPuQLky0TSo8s_tNKGEJznPLo7LEdJJ9anWfWjJKgCGq1k-elR3zrWKHfQxHYcrYIuKALnSFI6zeKT1H9mUItBoFuwJnO08CtBycqSgvLYLi8YaI0by9Zp-Qu_k51M4_rDtECynzTrMEdrYoSmj2HJlkwIw44v-c6ZMSE2QvccIfNRPlA-cW3QI0E84bPT7XypuM65vlndAOAp1lwJW2AH3FDduoBZaNBXLOStiZYh2YitE51L01ftJcrRIQ4ElhH7m9Ec8qE5YYkrONuDG4WqMr65uyV0aN_KcDerd2cs&sig=Cg0ArKJSzEyxsiFqHPWc&fbs_aeid=%5Bgw_fbsaeid%5D&crd=aHR0cHM6Ly9rb250YWt0LmF6&urlfix=1&adurl=https://kontakt.az/ru/quruducu-masin-hisense-dh5i804ub2d-ru%3Futm_source%3Dgoogle%26utm_medium%3Ddv360%26utm_campaign%3Ddaily%2Boffer%26utm_term%3D336x280%26utm_content%3Dpd%252C%2BQuruducu%2Bma%25C5%259F%25C4%25B1n%2BHisense%2BDH5I804UB2D%252C%2Bphoto%252C%2Bpm-18%26dclid%3D%25edclid!%26gad_source%3D7%26gad_campaignid%3D23835607810)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskVTrNYhQLsVjLEG3e4hh7lfqlE2jKc0rRenbdoD3NnMP1tYzcJ7TXp7oWOEaVF-4dXMNWzLZOgCuIfNyG1Z8gHwWx87Hi0IcNC3u3D0yc5iR_NHJ-t9Ejx8GzDmvzSq6h-NveaJsBVEKN0riOd1IHQHGO2dv2OE_nF8o8BdDsSVwtDMXHeCfJwh588CRaGKXplXNqvZaBxcQTqUGcn7E5zmVUpgF16H8D3YFz5QpVaT0LfU3dsQRaFcmXiIKjQwJDUC0oIDfmiMY8dgATmm7oiZxzeudhUuYnZTBNt4WumhTpWHltcJeqTbTALH_L3RciTGPXjyYybZeii6AH0mBsZVmlkVC_8OX4Y350KU586wrpx18vXFD8j9yBECM9WQ8hp6HYR19hBJ6g7z93XLDPGG31nL9Wn3cY7Y1_fIpVwzfkD7kfzoLN42-0oCgyllroiuhf6XwjCFzaB8SY5J0lq63qOpCU0DeGeBOh5vmgoRyh8jMRRlZPJ-Atel338gPIP208RvoxGrv1bIkh5gtv8_QQ6qprC5xo59_jV_Zm42NKdnCoIEBA5Ch0iHXl4F06lqS1R2i3Np_EG8WYEtZmuIyYC7gxTieooa1JtVAbTPICuBns_FIuxcn7bjNx1zPTjq2b5WAEEUv7uqpg3Ym3ktl5zCXknzfWVVZt5AaQQngM3bTAoREjxPLc62qXz-NzlSzDeJU1N_THK2AehLtWlEnh4J0eHGuDaHF2lCjJzs9oqzstoDyvxtIdqd1hGM3fFIOSd1YuCkIIzSP-KAIzK6191ENo5miF-SmznQKLjyxZzBtGpZ0Ort9_MUx_1vYfI7FIijBGfiJpDQOJghyQ2B6z9k0amE0r5PrhZcDmpi7rGOHWspy3se89goJxBopRR-Vph0PB7cCf5jfnk1MUwD2j0j4HpfCMW9zrmUzgEUpHNvnzz5eFkYE7J1FXNlFpLre1vdR_J88InJ6fB04i_8kQwtbOJq3G_W3mfln7dNZoovftTJveWywGq9Xa9JV06j5bF08vCUZD-AyDDYvDT5-WDjV0wh3501uDSS_D2kJxqwxXDqzB-6YzLu4aAfA29YbJr9ZhgTfxHqWFyPE7Q40-SQeU9D7fbKU4rIEcr303ojmsHD4DV1wf7TViUFVaJAkkb3RFj46lTuoC9lSnqF40ZNilSRZG7T4gyq8g5ZGaCkPw9ed6K8gWnkHerBDPOnvx1c2kiCdyeuiP0tzMjfevTqNg08Gb6oYqo5Vh6fruEgkymPCgHmi7sAwIOtHaDcc9poDnCQS1VD8FSVR4pqbwpALkp5lfh5TNgEV0eXWmt6EaXZKsWqeFpoPBOKM75Cnq7AthGcbPqAEZKMaqNqAf5TIdOkZGxEJu2Zlos3tztRcsHMcCbz0v3C0mnoF2lrFS2kmH2g1pQl3Bkl5SBz77-DB25SVolgvmFBqBPzlR1YSGIiD8sExnwJaC05ZLRkc3ujXEOBNBKTMOWoSUYDdVN7_ZbmmOECTzFICtclhyl5yWEJGzx7dQR_SInVhG3C_Cfb7EcocKNyCosbSzgmB5L1L36jC_VbnfAl3awCYJWHYPHLzR1DpTneHEin_vZc-sBlfh-rTMf3E8tAjqcmYiMbNXmhrsy4oapna3QxRqVrySc0g8GJH2GbqxQy4UscMaPV7hPe8QzIycCw7UZdhat25JqqRWdH6XYdK55mSzgX0uA9mtQSv42ZCZs-aYDjmE6QlekQltvr_LzBz0eZ2GF6cmEjQ0zaEQzxLa4V4bRJpheZMiFfOEd5NsitYnxJad66VX4zwkpc6jPc-8FWLicUNdVMMPCAvzc1pYEK060aKA7i8BeiI8ETZv__NkE9OkBm_PPqT3iDrC5Z29-wvuomSDrHdGbCI4Cf1Vi6FWlhUzkjOn6eOpvN7X19RXrVn7J__3r-XpN4sqaqjJfsQYhgsxnWl_olnSUdUCy0ZSQOdGc_7XlfpbNpTnvXqhxiCNBBBSJhBx77QOmkwM_VWNKps3yD_sly4uChEfc9CwTDT4A7bed6iv4xFoPWqjQpEOwaTerzDV3XeWfGEXoB4e7lzGjb0ZsoLl1BDQPYYq5xj6XvvHYIoBOq-TKlDSAxP-GtItqbMuVS6E1XDGAShqEP8JkJEahv7EzD2QerfxZ5cnuhQhne_pl8TrrNb9oV7vkGpu53l43207wvKAS79XTdjqD_GqRXzItRTjzDZi52p3Oijz1QPWntm98xcGSDp9Xs7sED13YvXG-2DP3XNLy-trTHmxFkTyxA-qMo58Z1FYtAqMnDIkWYuiPMg8lFSTaSvsW1uYh3Ug)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaR2K1cFQ8Z5hlgSL5YAy_j-G9XTGBPD_y8YOzYllGhi-r-omILfl4MF_U2pRStrVVGd1Ki0rFImDmy-eGb4oeYCmYrdRA) The *cpu_set_t* data structure represents a set of CPUs. CPU sets are used by ***[sched_setaffinity](https://linux.die.net/man/2/sched_setaffinity)** (2)* and similar interfaces.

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

***[sched_setaffinity](https://linux.die.net/man/2/sched_setaffinity)** (2)* , ***[pthread_attr_setaffinity_np](https://linux.die.net/man/3/pthread_attr_setaffinity_np)** (3)* , ***[pthread_setaffinity_np](https://linux.die.net/man/3/pthread_setaffinity_np)** (3)* , ***[cpuset](https://linux.die.net/man/7/cpuset)** (7)* [](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskWNRTmnsxzKcWm6pdeScXLHD-JyQK1mLeqvDOA2g51CmdxD_6Lxc5htTxbMLkY_iUurSqW-Ar_6fa1IksIbN-TVozSupZAtBeKAAd1ZscPOYttHSaoAgsxEE41Gih8bH47SVZeUSs0xmyr6Mb7vuMKmf4PbBc5jTU8TmQjRMrkqgfPJJPyjNxUAk7rGHqJq8Bq_9-SAYFc7LHC236QvmNGgNA0zVTQO_IpfplA_sI9iKsFgUfrEwlddz5egm4kndhKHCs6Fd1cB37n0tuJBPnNgOsWJNixNcMNqoUFJC45PeFdBzmYTPpZupe3BL6fUO_-DSv3dbayRPMM9r_bkZEt5JyXkoWTPb6_RBfIwaF3F25KOze3pnSJnYnBnLJnkFbHVWJLl0WXnPpArKRBIX_gUCmqGO9f0k_3mLJj8haZGq6kw13lMxWz_1Hm6yhZGTHacy52rMp92DZ3UGYQ86_GL2Gh_tfoGuCZbIDnRuxfXmG-b8DCJuFEPj2clzQGYI4UAaySJBX3tbgPM7rM4wQT_Oc2eRSfh85tGkApoapdDcouERgJY_q79QpHt4yvJYn6d4-f4fLkPDGU5PHE9wFW4VWO4HufOmxcrfChUyUFXV7S_1GzI_QUqw9FBSrKFa3Q0ApzeyCJtNd2PqoNpDRWElSumcrodPZnIUlwzRyltYybc28OGH19lY3o8vKpsgpbkgq8tlDP1rafDZ6sg19CZvd7odSpQZAzLexhoSMw3gb8Djrw4qVZXt0Kc3xGlbG66ekg_3N0jzupFdRdmN5E4k5aSDMPVxEm_FH0CUdnO1nECeVMsY4_dnoUk1ymTxDZJOO8_V7Zyu9_-VvCNjX09NESqk7ocZ1j2MCu7Z3Qo4vxWYQCKbkCa5amddGHZCdbEqYns86onu8Gt-qZIBdZiGABQ92ZzdLpF1X5-9nGEHL3gzWB-UOQ22os4vLe9wLfDtQhPlz2GG0aWgvqs7dA7f4ww77Oc1bMIYt21zNx21j0Qkl6qe6nop5I2UT5UGmnf5qWylXE7goAbRSLY13npK18fI2FmRponcLML-KJFEeNZ4rP2wzvqsE7lwdtSyjVz4R8mJqd-LmeBLJlEfSoDCvTMH47jYG6-ID2eXxoUf1cGnYkmgYB4P4Zzor9IHt5GrSobr7nH_PFG8OwORQdDLRhOHQKOIjoJlOV9cs2IwNLqcFq-JzgtgyUZE2OgkLmIYxf2SqvPeyynT9ftMAGY41W5yiEtk0nYxI_32T5v97zo7yu34POm_pz1i3nndaKw3-OAdD3TzD8WSrdDnW8NrKsNEOSD2cKzd0jVVPBWFqTwNDOMMPo1GrsB-GxoQPnpEYdYWZ6UM3Pr4ESfILwokD0maoRi-T1xKYL5xMIu4pzo6_IAogXhdm4gG-PefwYK5o0ANLpDi-kNUZMRronqM9yD-8PaAMjoOkuR5DvtAow0H50z9Wv_SfnDDnCli2SF-79liTa5y8Hc7A7VvCUO2qcVDoR8XO8Qh6J67y2fPxKpCPAReeULf-FRh35DgzvQl26r03EgrFmgBRlOOzhSntP8iFzr927Vz63I2esdw5kr809Q2N4uXyg1E4ZSSqwGeWtzKXZstPVu9Wgq2wytvL2sHL78GALsOPKRhwTGN7_JNfttUE1Z1QFMbUak9JT1aj1-SPAuWS7BUwAXiEH2B_eFRxuqBJKX3Nu5TbnyArrVxIRfLxBJR7dk07SSCvVELQ62d05h8SOBlT1El_ZKf0R4YtNFXhZs3XnyFZWpH8HfZY4cATMHyn39-DKsFGM5d6kT_YAYgCdj5IRD8z7cXUxDHeWMbOo0QztmEKQd7WN7WZMQp3xWKko6_cUzpHIgU134AuL79HpCRjgVQqoHR_kR4TsCt-DJQdJgLhesPfVWb7Hc1B2L-cn_PWGC9OqGReRxInI2Kp0IrBxg91Wym9NHbF8hCzQ4bEwApVBO2DCqzAq7G35qRs6XDRiIPX8bOAiLuHKdStvB5jWKbPIJA87hObolFN2bozZ5N0Hxd0qnHe-E-vHgat9HlDWwjoDU91dUGAsp6KMsqokSYITUmGD-vzy9S4sw7jG6Pc7kp-KDE5OU97wKF8DvgTXZwwDDFCG5tLoTYbH962y1T-P4Hi5loHE1nFTCKol2-RtmyCtsPXGg0jcMAmZgwNl3fA7HcKb69sm1-Q1jSHnWNgS1OgCEtvIuxSlq4dfGCqy6QQwbDCbHgHXSWAAg4nFkQimF98ZvhFLNU6lmBlst0_SjdKKMWw3r51Bc4Qk5VUBU-C0UpjbVYTslh1v0Au-IkCx9dq2h3Xh6RcwfhTNaI3U__wQ7ta2it7yS8uNHsmz8iOQj_CpfoF7165TloRZ8I3t4Ezx70fADizum6tqtGJgnvoUAILTO2lAqgBoqHkZoIHJr8iYN5U_8-rLy0bPM9vuau2MYHvvLzOiEuMlK8cH3QjoNMZRjqCg7NViWwaAFfQwShby-0VuVr2qxT-T7Nvzuuhw8Y1BE1X3o6A&opi=122715837)Learn moreReplayLearn more![](//www.google.com/ads/measurement/l?ebcid=ALh7CaQwKwpCMedV4xlDJFFZM6vqznROwfiLTVsbeJ-MUwY7QoTN0jWXQN8Mq7L4-iyOX1lyFOx5WDyTJ2jCxRRwOrLh_0Zt7Q)