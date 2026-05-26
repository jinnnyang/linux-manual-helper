---
title: "cpu_and(3): macros for manipulating CPU sets - Linux man page"
source: "https://linux.die.net/man/3/cpu_and"
---

# cpu_and(3) - Linux man page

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

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&![](https://pagead2.googlesyndication.com/pagead/gen_204?id=xbid&dbm_b=AKAmf-DyaTaNjqBQ8ZBheDrWPl4Gu-cQi-Io2zZ-Hzjv4cDiAu7GSmadHg1Al4sv7PyvroS6exuLu-lPWmT0lWTLLBGd-vu5oF5oFiyT_UjmJ0oxeWS31jQ)[![Advertisement](https://s0.2mdn.net/simgad/9040399094382204368)](https://ad.doubleclick.net/pcs/click?xai=AKAOjsszIzqGFBs_Q-jHCqFHf9L_Dx5vGiYOiWST-g_zZxWfNrwaiSL6UOMsQvtgPALqEnYY6c-aa70J79loRUxCF9ul8ie44RN5enNTMG2Ncux_EmD-gN5uCi1tvHP5f3_KAavDy6cyMRhZOCShQcKHC6Jo9oWeSK9zJODZDpUfnGwrLdSWxvEnAfCVmMWzmalTEULTym5dC0PYFKKOKfUZ_7VKZRVZdaWAlRtbbSTvnxBit9LzfLPt_GwDntGnIHwaoxW4nywJ2cDBoQOW5q2-Qlhwu18a42dL6wRLVZLvOcJUHRusViFPaTVJiXeKZHiELKjg0IBrLys7AmRUn7b5nX4cQ3sSYGLFZfvBo0qKaJVaftOZsDEPnJiJGpZwDQ2uxHlt_Yc1VDCfeVlIRn4S0V7IHY_CVfpi3SqRX9iyJ1txNVXhWmGf4PWLZB0VacdX-UZ650u3FseGH9fT4-I2LDBZjU9mTbiqQkHJjv147me1gtIk08D9RdU_2ZKG1iDzHUp1lRgRjBTREixlVnbNWX9uijvi2eYgKtKzrX5fli9DoA7j4hfBjtQHpIVb5jSQU8HEB433f-D0GBsnXdQjw2-7271jzZk4SoGHMzztGB_jKgthcBP8gvm7fDA1o3VwkHHQ8zKBAnfWfsyk3SMnavqSkZYzmNBiQVijaz9m4286ffSOQ3PQBwv8HaewC7eZJ2nAJ9VcGjJXINz6uy2gElimJZQKWGWRMtnA2gzP4QtUxHvVoJmCI5sqMUdyipyRPbW8u5Eo4EluwGXgUimHxP1J4oAI1khLPgKLa6TpGSW4ZvV8ApqAvL_oUuubdL6Mcc2jPQFOVWcl53pAuhcnQV-rlhiGMO_SXYowsECAgd-X-Ag5LlvspLBEu5lPPtrb7dTj-klMgDNm-GDpZgJopPxpqFej4m8KDkiEwUyt26EmE3ukh4EQ2dDS5Ww8ErN5BcJJK9tDLEaD_n1GDUYIIqwI3xYIojS1bYoaS7YBryvVmlQ8kJUDWK6KnGeAqB3SDF4-hR-ENKeEusNGqNBYC2-HzMOeghU087Y6d1bjfj1m0DYT4lgz3o6ppKA-zEBlJ5O-pxlPm1f5SreR_eq8mZBQaVchI6dOeYSotk7cKx1hofPyUPETpt1wqw51ig8BQvW6V_Tn6elqWbpk1lSCW3wGW2mecYf9B8tPYSj9jWO_DlAzC5eUuXW1Rxz8-p9wEYc6uou-Ro4JGMIeuqQor3tk1RX34qhCzzLXLYbvMl4FF1l-osOkWh8uUJ3AqNcJvXYhlpn_nK1xVwUmNB7t7DGVhSYJSWHBe7ebNTsWppVLXMmVy0Xe66sJ0ii08FuAvb-BeT8JIiKT0OfhVLvTJElAfpk4Uf-u5GEK6LDjlCv_H8PALifh41gx_iJywuRhk7o2QhtOGVNGTxU_dvcc0eKySfdFG9X3zSxJZ4WIPz6T88ehQbLqappsbY9_-5uIJQa-TqSFw6wByMh4JRoR9nVbd7JXupNBVtQrsIXhtgq8UcGEpc3H2BxW2w2nH-vscfAxVB8E7sidU2_2mRzb4zbMzeGpUGrSJUrQCPz2Q-8SLsCi-AM_vJ_NB3Bxxb--WTqZQ-bHTgY9o_Ye3C2lU4C0r11bCXFY5bkFfDJgL2IGo6rynmiJNHTuyyUJ7bhuVKTQqgBuUa6DtFGEP0T81C5mEjwrNp9ZgE3JKTnynw8Pdp_bIOgCqlGPMQUPoP7AAp6nuGFPHNtofDbdJJvZJPXUwmUQ-FTiyQTW5LgKhfGIYl6WO0aK_UBmaJ9DhUCZRBd2JvAzzYWEbOk0fBEn4cmv4fyFf06mOHv8F4XwKz8KIPMYedAE0qCqI0uDByZ9EaZ5EH6cWWsypJC_Npn9w8UzVg2kpMxRTqMlzbyAu2AhkpdQE3ogDhgKcwt591ZkIB6vX7OOFw&sai=AMfl-YTlde6Ko5WZCAvUHDiITDr1R-9KbJAshbBz2MLIyls87ntvS5gZJMVx0rpzLNPgmmh0GK8aEvMoogQT3iZX27f47udaRqiSRMo5O8NTskbYUDdCXhdjF6nAHpTf3VYov49ZGOOWmT3Y_r8aHMbuMfPvKxy5z0aybeq2wKiz5S2iTD4orn9Mgob0js_toICRizqmQVFzhUnhfqVv60fDvgqR9CpngkDAv6eRbMWDvKjybCZZ53XQKDlERHRQL-JWKH558-Kb-M0i9xzRle-TekeZAtJj86qKD62_WcBSA7i89DUkWNk8yZw5t-fbBK4oJV2BosomSzMuXGXzGl-2QfPL-wHiYQ8kJipsrw6t7MiF0Iflv8p9o-aXZDkWwMDqCXgBIextEiN-5ExR8rre-IrjVhueT400PhLVAL2_ChZHR83TeGAj7hmQbkuOk5pOSieFrA_SJkKbPGVSWdIKh_1WTT9_sG2f7daJvvvgFTbDT50qhtkx3WSSJ8w1NnCIJHNDXGOh64ueCeZQ2UI56V7B6ZE2Y31MCD1iukfbovZ6zl_dkyoXj_pAJGpMmRlYZCRdJXHFgqV5iJUkMc5DaiDWegfX7E_6kcTrA21OEmTzocIv4PZoGTquzq6jEayag-vwYRhzOVkBWmvuLRPRvyYpoxOj1FQ0X2PtDqwvNKb4kysjttnw5HK7dee8_Mt1-sLZRAfnH7lq_ViMHgKllKaitc3pS4pfdOP0V1WBLo9nbV03MfNtaQp6c9v_H1m-fw4&sig=Cg0ArKJSzCO5Jnl0lKa3&fbs_aeid=%5Bgw_fbsaeid%5D&crd=aHR0cHM6Ly9rb250YWt0LmF6&urlfix=1&adurl=https://kontakt.az/ru/quruducu-masin-hisense-dh5i804ub2d-ru%3Futm_source%3Dgoogle%26utm_medium%3Ddv360%26utm_campaign%3Ddaily%2Boffer%26utm_term%3D336x280%26utm_content%3Dpd%252C%2BQuruducu%2Bma%25C5%259F%25C4%25B1n%2BHisense%2BDH5I804UB2D%252C%2Bphoto%252C%2Bpm-18%26dclid%3D%25edclid!%26gad_source%3D7%26gad_campaignid%3D23835607810)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskVEghh3atoPo4giQiudaZh4JmfHwcLOZnJ4FwwaodLhrL7bgiU5ZYVj_L5eA4A-bgjlyd07xaJ6uDbkCSHaRzqzmXfImwQ-vyY9xtpHpJLFJgkU4gtp80EwumEsmy_PC5lXj0ymUK5_NfAKGnIuVf_XbjMIuL0qZ3ynpMnroH8hF6YczcPlm6RPf777euOhZr7tlX8Cyka8bYWbX0dypESkmU7FOauug7KH5WJLHKXYqvoOAjbYdad0OEqv7htdtXLPphHfGP1WIC8zVyoWMrda511--2m8Za8Q9WIUUUkpyswCujc_nRarVPwQt-38NpphFc_UO71kexGtxYmbFawm67kAYZzeEtw7jzMETP4hvfMNdsPANLTt0URr9z4N3MsX_wJmHE-qzZM6RxL73aOgREt05yj0gpAjk_1Dq2S3Sr3m0T2Lokol3jtzxZKZ82eDw-HJ2ByFeDnnv-usmP-QmspWgbQ_NhkKNqNCzTvTgG3-9K_Hmvu2eAxNtNZG5km2jdT7Ta4YGa1m3L_7cAwpgN-G8FJfH0hpsDL09l9JT_FGEx_vLb7bp0BUnO63jk8Vyf26SM_QwrybSVbR5rw-SoVChwlXMPSub7H0Jf_XTuziIrQIOxgMyhfbf9BdrmFTKLyaFQ0H69-fy1aeB2CcejTq8iT9mqMmnFKpOXC1GsR-2rIAPIXqjzUMmG6CciSdyU8sHsNDYlSBwdfg3EvLwkdxGvuYsjep_DESYNKE9uRVmrkW8NpRb9zrtgGZvlhJ-5uJ1MRCf8W4sckUdCM6yEh3DyQfuLnKpabIfb1D8WnaiJQ2l5qiQ8IKH-C57nnWjYohVSNkOLoxJ_IrWQt2QX1aGnuea4mxC0RnWE5AzhpUOIXisxx6n4CYJ_7cC7p5u19D22ByvRElYbgpXdTJj-AJ5RnpcyAHMCq_wYCQGy5LEGwg2txi-v9M3JDWNsDav569MBhvO_kWuq-6fgljYJlofGKwoZPg_TiZvHiYTTo1hQ6TDeybwZV-iP8tH3n7MIwMgo7KjbH3MN0V6K513XjgdwVupmS_e4o-Rf9UpDiXcEf8d4BJ2YRkug2DsT-RbKBnjxCsY5SOJb_j56KpjKfs3bgsaRGWKu4GXKcq9yBPzRDB815Wvoz4fzkr9Lij8D4X44rTCVZSU7oX9IiKLyohbBjbYRuWhmGkq26XkRteqPXf80kVs26BA-0MXLDl8xYOjYocfJXjQ9b0aB9-bZ0LwcpOen7OKKQxqHiTwCrSz__f_YGPJ--QhJYkICqdFl0VTHXFsf_gyDJxUxOo4wCAFaTSGqo7xdNuq2Us8dC9zFXKutdxDpQC7J1-2g1NP97fS838kUBeVSivUY0jhr507dSo2JvBSqE4x3pzHOkJTW2DTrRR6ccpSFp3m9gaAr6uhzFv275100YlFt1vX4kWju_QQcz_oMeRSZeCEvq5T5jjghrSNQLpKf3RW5aZoOWXcSVt90qYcKdV-kY_okgqexJ_AvZca8_ZWwmGv-bgEnIFuSEgTcArrMx3Pa1fS4R9IYFMMurUX9L9R38YV2YmbTamERA3IZlenTqV2Zh8M-2SJ-FVeZ2E1eASWDmW1XcK1EWo3Dui_wNdCscVeAx-FzEv8P7RFqRhcFNWPh_GyUnvsI4pllpBL07PdYPzpog7WvJot11GRdYU4hKQlFXlFX1uXkB4qLzKLXUiQeUAwwB8apOALHbttHPWJhfwTYqH5P1b-iqrXoGi5s81Hm_DXRJat4ntJ1xs8w-Z1ignTV5fi82vDqm18fOVIZ1HxSdbzFIW-Ru94aNzs6F3GQvc7mfT1l1z0r93kn05_YtRO3Z9ncEOjFixiEgijnk30_jLRJIZZwD7ZCoab47CpZs7MIbW9RedtP57AvyQgum0S8NoLRom7u-lJsQwG5uVJTgCiJDM7HtOQRqEgF7GUYhwGko7eQb_pjcmY3fcruxVIdgF0vbdPPdsyyqmjfIQiVdECnFw_cH34uxbuvlkVQcOB8CmhUDdRR9G3Hq0y8mEHWmIkP-ipiXqfnG406ugJvtTZv9qSuNoLDb-yEPTcp5CkNtDWMZyuv897-ZHmhP2ntB8meohNlQLB0ZnbpSk3YH017H3OpGqGlKMphgB9_2Wkh0fD6RHoCupp91k2OVHlrtL-52UL-FrAVn8qpfHTn8DB6R2hizERkHYGpN9e6B8X5jM_SORFypt3_S28yILhWDU2xik95ZV6J0QRcuIGg1xVopSxqMQ34xCp8JoWdAJ38eKbQ7UGdTVmas6lij24kB0qVSQRkD9Sr0g0kNkpbfurV-swr_S-w)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaTfC4XIdlePY_6bryra6HrtdkclHZ_0dssPcupguQC0VlTTjg2-iTy2sF-Yc7aM4Ob3b7iBF0S2ZPnxl9tqU6xASvrGAA) The *cpu_set_t* data structure represents a set of CPUs. CPU sets are used by ***[sched_setaffinity](https://linux.die.net/man/2/sched_setaffinity)** (2)* and similar interfaces.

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

***[sched_setaffinity](https://linux.die.net/man/2/sched_setaffinity)** (2)* , ***[pthread_attr_setaffinity_np](https://linux.die.net/man/3/pthread_attr_setaffinity_np)** (3)* , ***[pthread_setaffinity_np](https://linux.die.net/man/3/pthread_setaffinity_np)** (3)* , ***[cpuset](https://linux.die.net/man/7/cpuset)** (7)* [](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskVQ_PTIO0JKkItrvYWrnWaU6DeaGQrJTceHXVwkezeNMWZ_TByobB_rQbKHhTTtyStxyugrgkvm6OplT8aixnyrh9jsdV4LfhcaTyUWWtr0zTWIztDk8QmW-1w75EUFbvnPbJE5FyIOd6JlOti4W4zPAy53tECzf8J0qlWuOCiAlYxBHJruM1-O71dW1dZ64N5w7prTFRzy4SsinFDEmnR7OdhQAhd3PFK-annlMEFsmlly2W0xWa9FGhJJtfhUw-Pu12qOSdGncuavU-VMgGstRbr6BOygmiKFyskspMiLflds3D_6LP7IxuIZPMMsn5tq5DNxe6fwyRFxQxdxcCZVK46ozCf3tI3GvVfOdzC2E6OmNPrxk0ICn8PNFoaq9fZ5JGs7Vx5GyM_odOu46eM8fCZv8oJjruCDxKC-pLEBeDR4Mv7j5qFYnwol-jRwrH3djAaAg8lSjjVnh09gmGaBMTY52ChZMuAtEG7S4plvWaxpjvREiSnCO6P41bCj9_g8QT9MZNto_fl7RUa_F5se6RNAGEiASd-9hMBMeqOFcxP9NSRFKRqjRbxOhFXpy2YrK6g2nG0vvxlME9WyCuQ-DL93_Y-YZ8KLGj2x_00ti8jWyutxmn7s430-ptcifSv3GPzDnaaptNF-PyFtxgR_Eed8b_4GSIZ9MNsLI07KZ0XpvSKT8RYaMTsQS-1LIZDpMOGW2QEEv6FY2UENDeQCEld1ie1y6AN51VlF8BuWK3c--eM_R4PGtRT1PZ5DTWBBVWFntxs8YZz-EarPvFWfQ787qUHxexHGyaSvx-8IwrJVAmzR5XxC3HBa7AH_aJN0sIAJ91saDgGYgWyFs91c1mcajDxRbTVcgEf5uiD8uwokRb4TZdS_Ie_N3ftUWi_zgEVhW34degrSBmBzmEY_Jqah-DZejBp1J8fpGp4npHIrljh_KViUkwIUhif_EFqnD4-9OneZ-0rZDu5Eo7Fbchn1787vm_He_VYrKTbsFZKR1ORJJ9vf533nnV-HVDnKqijn8CnPpBROhPsuE8t4Sa5esSWpZYRct0hzOV-R6ctofFkCDlI218XsmcWd57s-u_wgRweTnQFLYf8NYDgbyGYvVL_gIvvD6vH7EAulNYIEv2jbAUDEW3hnTyFFLhlCM8CfmkQ_5lbH7i67W_VaxyhwX1sAGad_lZ43e_yYsa1aHr0etxxnXYoUrINj9NbSDJAKAZJ0PVrvCan_G2aLjy917SWLE2IhM9sVuvkvLoa7JHfFmTqdCCcmCd6ykYp7qPQpvUHyozl7lcXUmvVv1N3riS6PREkjyGlMQGtBjxzFDXyrZ-cjy_N4zRZrApN9usTNAJm2Pso_G0ei2bZMxTfr54d01GFywXnY3WdS3DyakU7s9AsMYBWNwgI9X5fpyQF6ZXVSaL6rxpDKs4zVcgjzEIGHTicpkNp0VFO-4NKZEaI5P-Zj77_WKVzLfM2NfAqxSDlFR0SD3o6kQsTIaY9AP9ez2TvJvQh-pnXkv9Ki2rhqdchqVfTLwwqZLi9b2irAXD7uBLS7GEHg25dwGiruwv-iOJ-QSAXRCpWeOGOWjeeTj5aH2tsmZeHZkz13WJTo7w97t_JZc-CJa2cfwV0F35UNsPDS70xj8r5NHwuTE78kTxxJPMNVOqjJhhkpqcLC76MGCWhRRYqjrp-kBqhLmI1D8iPyzBBC9V1FID0rtKGhlDJeCzY1VWKlBYwIfFj60ehXhhk25RbcKLGQqaoRe_Eaig0hoRXIZbFJbFP6G-n95ezpAT4zQgTPPPA8U5f8HdsaAaMblOZfE-5sxpaLV6R_OpDV5b0ZQT1iyVw6EEdg4g9LxXUAoObaRIuJ7PA0PzGsGobBBOJY9k8zqgddym5Ev2LuarkM-GeZypQfUUeJzEFfjwgzpxWVApaToOE1-GUDFHBvEbeUozfm7DN1-hJAN05_uT1cue2_GMnjTVCQMeUcnuuhzuvllpIo-ctyexzptRnCbkX3wiG0xONuhCNMGre9ASmRRx9hVHUyBZ16bB3_SF4oNbacsfZqN62iE8c1EwReg40eVpwR3vemRpq19YPkbeMnawQSSUw7WRPZw4MrUlLrBac7BhqlwH3R0pMzjozxHK6w9NjBRv7Q5GBs5f0RsqEJhHY2uatRhh2pbYee6Y4RQgE3E0gEihP5bdNrGyX4AJze7ivm9Q3xw636tOme99Or7Rb7tenlKzXghqRX4jDLyzHrdCdrhtrd4ewoc5jYXcmue5-xSyLZIsF1D8KQfh3ksC2T5e4gsLHcb7cueS_DSzQFM2k_lhOhWTYHDRdwF9v6_CSUAuQEGHSiJGD2Gik57ZY1mT_yIRaUTzPoqYqwyD_pTR2jrZiKFZod_jjuApoIrpDtd81341fqt45hSfEP-wglDYdKOpCw8uEowmBoTOjup8wAGU3TZAQrPn_ThOisZEEcdiZ_kAwhZ1Hy6faWomQuqJg0Lr35ZO-2uJoOXQMZmkl2vQvBd18g-Ke9kqMLNS7-O4FAHKdCFzvLASyH4QhND3Bzal_7w5WVO0uJJkbJrh0qWvshQ46FAGO8&opi=122715837)Learn moreReplayLearn more![](//www.google.com/ads/measurement/l?ebcid=ALh7CaTE3Pko5ub3rZH4PNcawo3G3LA1L7-sZ0LciqUdmN1L1OxKwfKjskb8Xa9FvF1uM9jXAvgnMGiYgOnTpQPon2Mu_pjt-A)