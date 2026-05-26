---
title: "cpu_clr(3): macros for manipulating CPU sets - Linux man page"
source: "https://linux.die.net/man/3/cpu_clr"
---

# cpu_clr(3) - Linux man page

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

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&![](https://pagead2.googlesyndication.com/pagead/gen_204?id=xbid&dbm_b=AKAmf-DBabuI39jZW-jo_Vb_3zaeRMDSqfBucow7u1_tQDwBfnzmXaaYf9HEkcTYzduOnPTyDtYdHZXK1MOh2xHrXkIRU5D8nZ247x-j-wf3o4iKAonAbss)[![Advertisement](https://s0.2mdn.net/simgad/9040399094382204368)](https://ad.doubleclick.net/pcs/click?xai=AKAOjsv_CKh4YN87oTqVmcEGm7kIJMnC2_wQuYdnboyN1KK2VI4o5Rv7n6WwlFL1gNDEMb3ZCfmO7NTb6uEZeZBqMge53RaXimiJDklH8Fqwrz0MSeFO80j9Ol3pBBC14RycvhIAK7pDsoHrsMdmKtQw2OfM08xvuRz8HunXyFC2Wg4rGW4qcji-g9fWBuakNj7M6OeftDXFscE-r1DKzi52ZBxVi7vxOaMFuGZfsWtycsTFb-GjysV6rMSAYr_UPW0BqgbgQnQ-XQ23s0FDOZmrVeYmS7BtJ40wteIxm0SBhNuGXBVc-8HQNsr4MnWWL5WrQ2LWfmXaT8TK6GmD4mykF5nJk6Iw8UPrVC1nd0S6lr99MwhPmmAmeTtrd7zP3VrijqMEpkKFkWg_0VoPOxE2XHVmS0MwNBHqZXO1J_WCTy3wskamtcQ2lcxJJkRSB_nVdEZSzgC9MqTQa0GOu60U3ZPkkWO56FVRlgh5IuOsdnqhG2lUaMAsbv7-RWCudz1t3vhEXwr4pao8f1nyJ1mCjXZepNuIYGwvi8JGaw5gI1Qxq0nKNP2PR6c0pXMqhHg0JQbZdh8-EI1txWcahEYUUBM09FUYpyz4tlHkEJ1pt3-BXjvR9b8SIqLHUH7jyN4OdiQGuHqZVLrk_5Lt4zjWwnx0Gj5v4t8kt3zHBiyaIzd4SwhKJ0Td_eLGHKmaBN4LJMmix93uFptQtpSWfDMfOSYC6bjEhWE4QnSLc5Ple6DvBgOWatV88NPG4mP6BLuaX-y5HQQTsVtmvQLhWqJoCnscXlKuuVJfQOI2c-dIwotftizAeUWHTXnRUCSPLHckDY4r2mdIhheHSf6rUVvZjqtk927jhZCAUTIlo-SSs6yamgV6gy3Okw-8B2LlnJQNhHzoImVKzOqnlo2pzsv1SMNmKAVaExuSOaGuPs3rM7aVZCKJUwGY9LqKoOsOnHb92lLZLpOlhOOSOGJ7kvT1LXzw4u1YDsmjMTTw60TY5J985jmki_hR75Q92ox_d9agiV7Zyr5fqAiLrpCve0F3b1hm7tDjtgEcDKX35x17KZYbQgUo3Wqu0O99gaJAzEjFIvwnjEGkAuGqJssPYVwpijiJd7BiigGOBDCBGRaPsqUk_78gLMIi7jtZjdsf3vwOsu7rRcRLVFHiwdDVLazpwG5E3fprEibfodRUdN6vgvKV_AKhJd693b2lf-p6BESt8uv5rTb8BKsn9hlcsJ_id9clntFtWjQA7PU0_51Ta6714StNr7DYer9fwQLgDTTu7gzPq_J7th9TKbHv95w4S5vRmBXwpuW3bgEq5WrXGGttyAzxXesvENDaNTVXWnWK6C-GR2KeZMw9ct-8a95pcEUBmIkiOrRbkf9kcDrmxZoC6NM0oeJJ0ku_MpHGvRgfCIRMXZ2_ScKFC4zNAnTWSfgulJP1HYv-FwMu0EfX6eWxmvrAvFTVBfPwF8DNYlotTpN02UV90Jx_s2OLUTbIqpsrgZDA5uz9xI5urGr7iKkuSyDqemx_FWsOufSbSOsfZRrJP2XTE-DnUcflW6_Md1FADIOpWdtF1j85iutU62G62epJlqZQ4qQnor89nOa4pwTNPuwH8sKj2eTFfyC08cIoiOq2VqM-99ULw6o-4ZrYLmdXwcHIfCKA4ymxjN1dyYIKG0BI5hc_8gI0zASNWJFKL7pH0crMhiWQVU72PJlTWvJ9T7ENLcqIZCcTIlwxPV8XU18XYlcPtnwl8xjH3WYBTtnf5jrdFzqKHBSJTgGViMXBXN_Ln4LNilRixF4m9nWoyTpXibKHWWp1KOhBepbeRdWDn48Thza4KvjVBxeix7UfAQF0ml5gyt5Zjh-VCJkJRa3U_doI2OfL27Kbw7rAQ5taJ9lUjfck0EMNnCaIq7sqiY-kE3ee7MDi975A4trG545SdQ&sai=AMfl-YSBA6I5NOTIpVmvyW4WrAuzB7Qzgn47ddzAzmG1p_T4u9bMaDwGzXM3z3OJSWDMzea1dRGg2G3im3JT4bt4UfW1ZaHKLzsgo0ty10zwH13O9VykeFmVwAKdbX2o5myiszyqPwj6350eS8D6KsIy8LmocUgHl7_tur3Z53GHo3oOEvjM17m1zQ-67Kw2ZEP5Zli_1UZ0U0OVORu_ZLDDQc41UvEv7in_OEayGDMo2uZUVT-Ylb17wm7yEGJ7AET0TSAwqFcIr_SL4v8N1e7Os8BvwCWFiGz6EHVo9ESHeNlS94p0QZURxRm5scs1i3L2fb6gDvVLCDCMHwnEtilcCj5xrT8fFGvQXFCSL3eoCDKfdZh8uZZ9vgu6K7bE3b92R0y5dk1-bnPrT09eQbLQGMELbyvdDp-fUgG_9LKKG4V8xjLsASnGbaLY5LiLPI8XZkUY-GD1cSTDb03u_kKAAfpKOaUeplz5EakOkefP19nyjAmnnyrxP44-zpOSoICoOtcYyfD5_ZYcqEVSajkwD9RFGfzv3jaVsLaCC-zEkIADztj7M3_jy6vujKmjvdF021iIgKBfH3y4vnRmUKsGSwpESv3tJr1DB4m2ZRBvwHOKQNizZ1jytF5kh6hHPKpZ4krc23PdX4JaFRsEVnwMWmcvaR8xCkuZdC5almWGXFUz2PpkHOOcx4DTCZdwYTiwMS_shJs3HsJMqZFPt7HLEHMbqg7rERB2WRwai3MAoeSb87ZS5stvpnBHpw-xtgS62zQ&sig=Cg0ArKJSzFj95F4kGfLn&fbs_aeid=%5Bgw_fbsaeid%5D&crd=aHR0cHM6Ly9rb250YWt0LmF6&urlfix=1&adurl=https://kontakt.az/ru/quruducu-masin-hisense-dh5i804ub2d-ru%3Futm_source%3Dgoogle%26utm_medium%3Ddv360%26utm_campaign%3Ddaily%2Boffer%26utm_term%3D336x280%26utm_content%3Dpd%252C%2BQuruducu%2Bma%25C5%259F%25C4%25B1n%2BHisense%2BDH5I804UB2D%252C%2Bphoto%252C%2Bpm-18%26dclid%3D%25edclid!%26gad_source%3D7%26gad_campaignid%3D23835607810)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskXY16BivdgdmiuIRh0Iv0zSusH_ShcXhnprmySf7aELumiWZhsbHntdSIBEkbXXuOB84oqO7ruqf19KrmJH7TAgp4vZyNEPVWy4eEJ3UkbSgSxE-j1ZMluY4Aq_Uioz1QvA5lEQIqhNJO92242T3QxB9jkTkIz9MWNuEuq7zgOw-gqspUSqzq2LKSc5LSIWN_HaI8ZTAhbZWQfiN5Vfp44NuDHJ4SwhgSYLBrcP_Nh5RLqW_4u6xgPRS7arvyZpYbwFDxSR8nrgzIqac2YOiuBzGpVh2q_O2pYdYux1AYr_HGQukuysvCRQIDY3PXFWmVmBB52h08v933LbTHGKHbB4FR66zl5SGh77xcQW80I5Y5w1Haj21HkTI1Uv59Mx9Tut5kVaWAdD2Rl2NWgZASFMUYhjCLLXfRNG4dv9xzFuifSEHI4ouAye_0XolHd0X1rbf28aJ1pGtm5ljp7PdMhUvhD85y8peuHejeSj5sASOiYhdmeF1-SPvTOeniyFtY_WqiO_NrrGa4JN_MRwB8NEA2UbbMvo9Er9aN0_FBwj10NfWJ2i6aboxXSs4lxb9c1FrvLWtMSEuEfYDAGMufXD0yAvsAG03kcChcW8FCTXbL17yuqbP3aReiI3Dk71AfvmaPTO46qSA_6S8IcBCH4ubIXS75nKLBmjoNXpervop5ggdKnqow5Ix0Rmc70ZGGJVw0LQxO6tJqjHqdjoIqoPZKqkDYSVTG1ENfFQF5T80eIOz6sKYfBbM-bnjjAYHTt4Bt0q4m1yiNKRc_Y5aU2X0UU49nisXPHpX2qEKLlYy0l05mKVtSFKGdiXB2wqVLrTBRV7YX1iZ5lIee0M5Ra-q9gmZOF8lUjbXdgAP8pVOH81eX819yq8Hw-8q1JRe6A-iopTmQ0UORIUpvnt0vnRggtDzdCuvkY3OKVkYeK0vPRhrzO8L_QUvAgvpH7PGVitGgY6agcllYCq3JLBT0nK2tx2-VFoOZQ3cusLgFjgCOSOw9MV9Jif6l8CzztJSJx2rfvRh9egjI3udSBB3fqKew3Z9VIIiHl0ncmqAbAuP7juU_ZmVMvIJ_npnO93ge9ZUkUKDGzrLx7-MdlcsRS_gagLraoMCkS37req9CWGPXsHU6ZaW9hgbZiXfcTOYgbk2uG_rFjjL8OqphF9U1ftN2Qz9WVUgTUB0IYWBihnfLItcDhouhrWLSwBUVORpQZNDodj8nqEb_kT6P2ZErV-ejD78n4s0RkmBa5Wzq9q8uUiRF7WFl09RgF87EgRE3ioZlOS7xxLGmMAy6WMw153Rk84Flng23Zy34lOfNqVaDMl7ldcxWR0z8mvwqC9Oxm1au2IbuAUmrHHjAdw9qoaj9KSsArK3A8qetspmnEWgg-pDRWiWh3fEBf9iKJxvAM1xOKPBpKfNDqYkrYZHop4IUVD3ek-XaMdlghEz5Qio1lhPbCpHcfxehbj2vhQg2Zgpv0Kshc4C29Fw46ZqNO0QD7foTTRHNJIaCuyPV4t1KxPpZajPErd2GAw_wwfpDPCWXahMwXmcq-_puVP6NJa9GITHi9KBwBcTlntbXpKsbJIXyxUNe4tZbrA5Gk4-NXuXOVsjgo9J19OzA6wB35RlCcqSUNurD4_X87aX4AO7mM0rFKcmdE6tIyQxCJs5-0iNQE9MKWYrg1USCn36dAUKKnofW0I41qhKCzDcVTfbYgdXD__z3pJ_2oYjYjKN07T5XKr1kaPUp-ZmCk3muqTEli4Jbn_0cRLuwlYuh4TBzE-jDqTCE8rwoQo9iABFTa7ROgnosJi9ifCn70mZu3VFZQFeNwIbkurrIDPobRQKXNtZC2dWsSH7L-9-SPLo3VGjzw3wg85V2cWDUXqXqClv6B_loW9ToQimwdGkJkRqgi5bCHqnas0a0zSY5m7MbNNify4WZ1WlpblrxdBiHex7-D1c49u4fZfIarSosnOVcuNmMiw8JLbRVNl-T-F6z_hKwAH7UxgSJCL4VAZLRqJeIyWO5yU-bOexq3Bgpw430HHWpo6HJJxei1ANa5wJ-rsYBD20JX_lLGEu3u6kuX9Lx_DoleNSHr0WWQPfSG0sa8DjghsANePgS0JuyfXMPRB-xkevXC7y-W7H0XZFNELYcyzaJh_j0LmZoPMqgQMAnVsfko9xP52iAr362qeI49BTDGh_qzpbTyVZ2Gz7cqMpaRFW7yo136TUG-dr2FnPnJmG5RFr7hKJw_o30yOG8z9hDr0iT_d0Q3OqG-yEDSkAiqRaLZrzTR50sb6j7S24WUI3ru-EXGVzq81AwaMp-wHQ1bE0Yf6YUgmSQ)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaQF7wyp7SxLQbAog_x0wP7W2twDEi5YQx3k6hkrvR1lf3ASjhxDfEPkNPxSEXiEUA8h_GqxqthnUeLXEZvhBFDQ7hv2ZQ) The *cpu_set_t* data structure represents a set of CPUs. CPU sets are used by ***[sched_setaffinity](https://linux.die.net/man/2/sched_setaffinity)** (2)* and similar interfaces.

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

***[sched_setaffinity](https://linux.die.net/man/2/sched_setaffinity)** (2)* , ***[pthread_attr_setaffinity_np](https://linux.die.net/man/3/pthread_attr_setaffinity_np)** (3)* , ***[pthread_setaffinity_np](https://linux.die.net/man/3/pthread_setaffinity_np)** (3)* , ***[cpuset](https://linux.die.net/man/7/cpuset)** (7)* [](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskWzHG8eKG4Le2fts6-Zbt1cXkGEn1mIo3IPv7k568wNLTLFjYxA8VwJ_jOdJlR76fbx5hhAjUNpx79rA-m8dHLMF3dhP2mtN2dNnlwDg61ndpYCI-bqdrOaqriCSZDCp9Tflr1NT5vGJz6oB38fj3nTz3MIE06nCRmQ9GLkaGlwNft_PD6Cb5A7DJ3Imdl02ekPhCjKaH2U8uQhXeW8Wm3uMML_mmYoKgkl_fZeJXrp0N6aU2eb42jzflbijePSCsC8lPwO1B4FNbCALBZ_BZ60m82pxeANQsA_xXCS21TCM0ZP1tkXBCtVTF_5kgzNg8Z_0DztrtgAoQDazJ-z-FR8snUbngwfylUWdbJVJJTVsObSvb0PO5n-AMJupQ1RmQpEDWNN0Bj2Lq836zoCEWgqmsJ4S9m78FvP8pkAtU1VQK5T255QF_OQdSj6Oj4CJ6dXhkZVmKJj_SfBcBnXbeEGFDUS0b60lt9N5gISVdFQKRUnNzI9FRp232Dh9KbjKBOBDWUf5zVU1pIRfaY4fbB-XR-vNgK7P7eb_zwMKRh1TaDuL6Vd6S7imKRvLkVN1eKREw4uo1QPgCn8XwfVagdb1I4eJ2NXw_R13gyCeY8gWjNc0uelzcf7SsU46nF0r5JUV2LcDEjfKl-XOupNIqdCv6nBenw5LlDdgmLo4A78ni4oHFtK2OPtK-kXBpRddEZipy312_fi4xxcKxHTXD1xtW54x3-8Ss1W4SA5lMTapNDmbSdcPPD4xHQ2q39TB6OJhqKeQUrOKDaK42OMwBJtTt3Nxl_zZCpwAjuk2hjBJa4fuRYFklAMCu89F0rAsnP7ABqR4_DfC9aoWoqc4C3S7xMWWeh5tBSwrjbWRONsdAFsshKOALioMIXLZ7Wl1SyCEws4QrPzYTynbPlbgDrpe5y1HT3f5GPmoUNyIpUaZRj_j8smHbu9xko9erUz-1hPlFmwa4RfStE0TcoLTOSqlxy8e7NnM7f2215vsieSVYHHiQE-nffW-1BLOwfJqLuG8ul2d0grTUAb1Cul5KNBuMVJWBQM3MW6dbDaEe3p3t4nbNuo6wLFzopnlySEceVhqgw4-2I65wv1g23_wqbymYci4WfUyif-r22iTW-eDwFN3znsd4_OaCvshuedbmrPEeeKoKaoRjM1SKoY6AlLTrLAejaO3NP8aucdw7T5Y4TXGPq1NBBxtf-RS0DwtvGOr4r86X3RMY_UcYm-UQ8T_VJVbqqBrHhLiTIzwlJoCh-wbjoY4rgRsIL7yBZYem8e0l2oyw0WcpqcvegLUeetjPf8n2R03M8KtSmbjcdYYlOxdupopzw0hs65ssWawvhHHSRUq1HHnFTWXpSVybEfeZ1lPhCGXbftWmC0Aq4cGJm0uyKqNKSAGeZVGufmmSnNHwbfprP7hanjJnAwu2C6wWmWfIPmGSspBCXUu3HtZVZPIzJ9FpXSX5kwBlDuBPPSrk2tIjxzABdZ5sjBTJPa2XEDEhIzWDlccsEHRwQ5YIdtNmojImPFNWS0_FXIikA6hu3Cf91eNkZoUajyVbnAy3L3dxdlYRXAVmtmmzu1udLvaHO-7OorXqVLBDSi_cIJIpr4XWt3Uw57xpoBdkFB0DDwuNhQUqDatG1nwSSKQtaciIJrLdwboOfUnaXKrr_B88-MIwxoLjdatale_J6ZNuUrB1e4L7pFEWwA-vYHXd_Nu1SsSsuouNhcO8oS1FbUGIi6Mgp1qb7V-j-SdvhtsJOgHSDrYSZIkVXC9LHK7m-sSoLIEbvsYEY3eZAgaTtWP1sGJNsFJ0OB_TLnO2_uA1zj1nz6YnJprMMSyvDoKH8vSATJdYusL7ywY8nqZsVKYlDvpyS1zQHEz_zkXUyidx0JZ8Sos3RyNMk9hYGXeZIZQfH5rx1jqbh7ghVZBps0y5wSVRJp4ycJAQ6HxAXQ_P-tQ080HH4Ffz1XeC4lObEV_I7A8UiJ0gC6hFkGsUUaFNZQFrq53WBPe9ihbrED9zKBOHYFfl42kQRnjCae_CMU26kj336wHXR4AaRPHwR26OmmPgH1G1rD0PgH7XfbI_qFXjaCbbZbKwOOFY07U3Gaz-WPewD364IGN7tm3a1PBPDU8ofZ8Y5qcPWmC0RBr6p-apRLqL8ssH1gY2m0-EcvWq7FljwjCAoxUMdJPY2Q1BqisRUXi_3d10uqx-Rz4b4Yk05swiQ1KDucgvb7_iXH6sygWxpszB8e-_c7I1Bzr3HSUuBIuHYek54tSyFtaLrQxgEXIDLSi8XGnTvUoC1gjRCTsM4L4iUnimKF4DOPoFHK6EmhsZ0DOq5Ktk3uvD7hn2lXQ9MXYcAj8zBHr_pT4IYJ1kbHzSR1hNXhcAQ3TbJ0djQzP70FyjzdhqeDcHWOFDiTI25mBDInUB83YAuLwvkMpHo2sdTat_OjfWfP5irT-tjt4jaGRxBoW4NafwLgIJI0uOrBamWmHktjKW6ZMdM_SESDTe_ViBLu2bSVu1la9ZpXLTzVLQ&opi=122715837)Learn moreReplayLearn more