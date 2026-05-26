---
title: "cpu_and_s(3): macros for manipulating CPU sets - Linux man page"
source: "https://linux.die.net/man/3/cpu_and_s"
---

# cpu_and_s(3) - Linux man page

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

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&![](https://pagead2.googlesyndication.com/pagead/gen_204?id=xbid&dbm_b=AKAmf-C7i5VYW8s_l9j0ytPdLm0Iw1iRwU--lyoSGxF6LnxZRX3vu8zCQyxvImGMCsMtisOEgCOw8Ob415-lYay2E_ooOy_dnNOy7EB3ALA7Vr4wWehqsSA)[![Advertisement](https://s0.2mdn.net/simgad/9040399094382204368)](https://ad.doubleclick.net/pcs/click?xai=AKAOjsskMOmsHVi_q9ndIZ8mcvjMTWZjz4_HaJkoZEtzdHdJ4gm3LnZNopGTkRYk6tfq3wupCDQBZQgGGMeDjNHmfKZ8HmViTnCkqkgMv0CPcEy8meXP9czK7Lym4ZlOtuIhBm1o2G_Jd2nLoYYtJOuaEWbPs9hRxoGpmTHUSy14IKFlrPcdYsBWTm5AaBbXUpAC_zeJse-YjVgqdsFZ4_rQSHer7a1e3JyGhrOgB_BFzdyJJpDLNhQGzLDBypiyedPuJ6W30R4N-RmprrQw9kYdVktaVXQyb5QvdaK5udiXXpqm4-VKlcLg9nNxhCFljX_Us92DeZrQIGTvmV2NrZzWp7R7GtmMopfgTqrbaucACzsmC6X-slFVE1ky9pzllzIKw7oqYTqyxjhjd7WYyB3gwFtGA0cqT0ZBnEv9s4DoK6NJ6oUDNw7l6ohLz_RNzKVGI9AewSdgeUtuFUDpeCobqTDLUH3DlBjxGAIi3RF7tBl10FROA5zUmZGRbruuT4B1BZuTyMuaQgo6FmG0mnvLuKxgS3R0Gh5ekT_N7a7lgaEyen4ABJp5ywyr2CCa3JtR_NDKmutxfL0R5G2KjG0pqFbXR0i_OGwUawcAuSy3bvnlhFWqYv1XHJvrDa2dCW3JLmo7LqBMFVI8ytE-ZFvvTkhMSZx1i3W32_kUyURCSukjFWGyn3LxDA2YwYYXO0jUmkGjhydEILMdomSn5yrLxBQdI0LxS2LBYDq6vCFrf-1PcVkK0zLP0fa0FnfCABEXwtxPUCInY2w0YWi2C37BxytRa94X72784TBrqY74Z6WL3gAmvjjIxbGTwhuTmivvYrz9_lby249b1Q1BIzL3dUYYj6IoMoxVcmhoOeICUuiY3SMwzgzaU_krpf0IVlO8Dq4OcHq7HFM8sN26pV7h3CD6QBI_JNiWy_z8SZ--iyVHBRyiSpglTfULyeG2rKI_fQV6pyqN04pN-_f-Ib2A1oANnDR7pH5NlD2PaA85qkXWMuGlBKbgs9lQGZa0sk3FpZoBms3UXvO08mxzI0ejP_23mpFrfJJSB9uosTyzO4qvUd1OPI4v-vpCiN2nw-Igr4klPhTC3lThYOcy2-oFEIAb_ZAuQtUWO2JRwxhTpJlNk7nK7VV_WCRmBzHWdMQ9gyEUwB9Rm2vZgXSI7o7B-y2voF9ioiOWELyWeAY3rSHhCEZeH4N7O-5PLEQVMKWFj9IOvFgt41b6pkkEZyR-XdDoMmRi7bNbnN9OI4FORKy5j-KMrIoESp5nrnZVOjzMc-WBRZbcH--fucdqO0_2YnXi8IyWMRLo5yAbH2y1tRRRMXE5Vfzti-aeMDmYtECOMxX6nlzOxoAoDMCravZJ0ok-RdUe9pqWAEfwPTdReXzk6rkeu5qDv6tNKbhjk4f5igDeqQZ8MgRIuVi4zkNvVkUs3YbkKPPeoz1yI92UyOHFZw-_HsUBK_omzVm7mu3R6-SHZpPy_zloHDf0d_aT6qmwaPN5J_rxtL1Ey8I4IFOIfBtj3e7GEWE85NgNQetBQ1FHBGZa3HnMsZ5pDT19oykJIgnSYtCIx09uWG09w9OyoeHRT8bpvRQbe_QWd09AOOnjlGp2iySUTpL62d93vhT6fvS5RBNo9KnI3fh0ZbbJnXQpiyrjERJ2zyDvx5V89bDeo0hufRel1cotZ0MqFQIVswSPfwV41BHZnixjqxTdCydLwideIOASsVOa45MoLSAjY8dsWMff1LErqPN6jmaY4yJcv1T4zAKoeVsLjNLXFVetE-JrFREGJoXjgcbljDEMejJm2VnPVuAEnhimyGfzJENQ5msobvCo8iJAlh5jD4lT2iSxKnqPHKWWobeMN94DlcIJM_Emf3QQey77yTsWHY_LC4zTjCQztI_z7Pkqze9UgzJk-1tqoHRm3mZpYlcM5b332A&sai=AMfl-YSlMUFvghEKWC8YordhdZm2-JM3MIDTGZltrKFyWDfRTEFDQRL2-ZMUfVmE5Gfr5M9g6XGE8hXa086QDnu6_I2PImjwkuB5NTpYAjBnsoDedB2Y3zhYNPoLcND2yBA6nYxEadjGOqcPfvjgY6KmQlEwAhTv6KSMStRiBWYTxTALBeaUanUFe88dKBShaYqctiarNGLHWPm6sJpDb1sIgZY3pZ9ISo6BEovU-0qFkRbuO0NpVD4oFnptL51wMZSU695ekEmLK5EBa0XSxg3HP65C0t0gjU7TjbP6gJQOnBTwyeRrGEhXi6YfuxMztbFHBhsr0UR_Feefx4gfFR0tddOxEsMINCJaU3XI9YC0IYocybYXAoTsSM09uwZV00GogoMaQtZehbnlpxIbpmxlWxuFtszEDkNvdQKpVckPtIQLLqAL1OiwDzx4tI5N_-TCGZFpUxuyEhmjT7ZE_uGuIoANgOzTSM32MknWt-YN7-eQNsUyTkdW21yAz8cqjH9LDkmbbRDZXmg4savRy2it9j8hOc8Rfx9N15LNjPXms8V7jggrPz85wfYreV4HsVhLLN5oeCjRwtsPt6l7bEs-dsCJgN9P-2hmVE4Hg4XG3b2GmKU92ZyJnMkJPw9oM40UeFjrggfT9sHG1mpZ1RzpAW92lh1nIXWYtBOdrs7OSIQvhEnwA5R4_BDpikQNxDekGUbnOz0EN59aIR9g7qCxjCaeeipZats0b6ABU08iMglJg4zyLRC6uwfeMXOeqxvLWkE&sig=Cg0ArKJSzEQ3NinCf0_E&fbs_aeid=%5Bgw_fbsaeid%5D&crd=aHR0cHM6Ly9rb250YWt0LmF6&urlfix=1&adurl=https://kontakt.az/ru/quruducu-masin-hisense-dh5i804ub2d-ru%3Futm_source%3Dgoogle%26utm_medium%3Ddv360%26utm_campaign%3Ddaily%2Boffer%26utm_term%3D336x280%26utm_content%3Dpd%252C%2BQuruducu%2Bma%25C5%259F%25C4%25B1n%2BHisense%2BDH5I804UB2D%252C%2Bphoto%252C%2Bpm-18%26dclid%3D%25edclid!%26gad_source%3D7%26gad_campaignid%3D23835607810)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskXNKcLtVHWDVsZKKPS4VpZ4q9A4-OvfoOQ_muJssE2P_TGFgis__4prm91OLOT1dRKqacDw44LwnPBp6RUHpLuo4Q4ZhgWOsv2fGZA1bMpehDrWXvVqzfKhvJ8NillYkN7w0TyPmhR99CUZJYJYSO-OAonOewueWSwYfmBH8aW0eRszOWOj6EDZ7Mpq95Br2wjo-eVJdghaD_QjScbdNZ3y1I9UX4PypFYj5EuaRJnDXTWDZKtLIO5Pa8Hhrf7wlLZV1xwZKe2OXAtNTr6GK3L7yng3LsadQPIYiIGyf17pKH9yRDwLdZ6OprIfSm8G9bD1PJPfpFiuqseKIefh1SaPKkbLu7Z9CiXS-i7IGRzSpV0xqbI0QM4JuXZfd1PLfr9lfn9vRY3eEYPjZdbnk8kxkh3aa-AWCjcLSaNpLqMxBmVSZ_VdP4gWdUVg2voMvmB83xTBoWPewwWpJWq8-CkiyGOtDfmundDbJJcj5Z-wxGO3goj_To1dGU3b4QCIj67P6jvl6w5oyGv9V5GiB_VPZlnSWQtSb0ca28Fe7Yh8K0NrR8D1WGUoH-E_c-aBmYCJJELLh11qAurbOLnByYBMm4jkX28VrSybb7UquY3bYukvDn88lMjGvmDdOPxJO5fKQLv5AtD1tN0ViJlypV3NwMTbs7wvedgOcVHi-SrS51ICjJc2WjFPDGAsNiPS5_wYe_kY8tddZCPb0klbJ8_LgKOWUaSCeofWGxetwTUf0kM1bn5QGSQYSYofMs8B3upQ14mdFtGrAjymF1VMA2xd4_43NoUUUNNtA5On2L273lqNjwOloV7xrGMusrwzlALdLERIW6O6IZ3DllMK0mwaIv9n7HHa7ftCH1OLtMQbfXH4lCmHqbVyRReAe_dadCLQeJh9giKSr0nGG3o65JkGVFfLx85NHHf8tkClmeMtEiqIjZi0I0mgh6yMA1eYRXP7A6p9p4khm26sSLNERIieX2Y5uBpSDBrzEyfHM3btcm6-sp1IozEgYj5A5si1ia9v_tp52MG5JD5P-4rUFR67pnai42834xFUDW70_ME7q2rqxiqGWBjMKQkKyXpTDvbE4b9voaoI7-HwbK8p7WLH9CAPCL_0ZDfbrhcHVO3ob-Ala-GYe260G6s4IoZYjwXrzbl0zsv7BRi6Xrzo509xrLoJqh92mwE4egTGmZX0C4MnwTCjDilbtWDJWSIi_CC31QoKcmre3bvmr2WNBAK-TsBYN6MWYwBDOc3e1cpZeRwHncc5B_4R-FIpJReXvF8iJyZ0r8F2ertKJzkn6SCsex17GfODaCNe_YHPrU3CMQYYPWjY1rv4gwY-jmLinCV6oEOkxFmrDSFMN33j20hNGQ3V_3rWH9jhFc5ALQGb_3KH-tbpxu1zm_geREYNK9U2nyaXhMNYNOlUYvPxmX9FTpYxn5nD0BoOQGz7ExocYTBmVI1xjTVZNYw6jjunDxf7eVXcUqypRr4fndobeoQAY-4E0dl9ewXzjkw5GiqkewQQKuXpV7OMKALnGLzhpbxyxsQP6XVWpjIzU7ElrCxL_I208UEhR540bCsyEnvn3nOmOMxiQKQJXzTORTEXvq9YBZjdH0cVf8sgr0BqRmSQ2j10GhrQ-IBUZhnPkGig_zM1w-n40zfS26Xnrx3w3s3gpO_-qRj9UfobK6Uf9UG4ydKKOj4DNkJYhvXVzkZ_sFD-PZPI8nzjSXl0N2Ez_d60nzqqk3uCJ9ck3iOHelvE4pLLAG2PhtOYNxVDJc_0v8313u7zSyxcp4W3rwckzedm-nbkxwlYvMOduHxWSThv8kUPSjFof01umOpfEUPXecWnFJMjfrBMYRWbQ5nw5JWaudNlEeN-w3muiwbW83QnvxDJEdK-45irz5SX6LUCeXOtrS1O6y1s_BpTZbl3GtN39hJWfk52Lsl4Yo7TkPL_nYWmDXo8aPB6xxZWoc5rgJiWcGgchWGWTejoXwNIjgNiIiPbZMzpSdNj_iA15Lnx0YXkEG_N6StsKU8Cl7Fd39KdGYpEPbWaVKbesGI_AuteD4TgLEUmZLQUgmwcEByIxyr5YT98ZtpvPzgClwACD0-4fg1G-sJE-hb2-WHWh7ADHNEZKm7StgLPMaDkeONjlFgiW8s0CmdjFGkuP_m6DqdXS9BoUF6jO5LMcT4QIpkF4P19xs1ktRwSBW6IDUPw2NiXBD9U2PGSYeo3S2NrW7_1beOdYJM6hAR8Tj9O9VhsJW080ERS7-8DPOWG3koMOCMl1yN_5JG_nRRnOqpDlP6M_uwICaVjv4vrJEFB6gbVOrQk2DxXP5VQfQ)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaRxhUn2qCkATfjXhjG_aFFQ-kDTeASeaFEoHupMDh2wJGIUsYVc52npIZOdlHVcy1ayubXS-cPheyC0L5oEyYGDTXJTCw) The *cpu_set_t* data structure represents a set of CPUs. CPU sets are used by ***[sched_setaffinity](https://linux.die.net/man/2/sched_setaffinity)** (2)* and similar interfaces.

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

***[sched_setaffinity](https://linux.die.net/man/2/sched_setaffinity)** (2)* , ***[pthread_attr_setaffinity_np](https://linux.die.net/man/3/pthread_attr_setaffinity_np)** (3)* , ***[pthread_setaffinity_np](https://linux.die.net/man/3/pthread_setaffinity_np)** (3)* , ***[cpuset](https://linux.die.net/man/7/cpuset)** (7)* [](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskVvzM2zaUUPb3xjKys92ySTAYU8e8-W50cUrzP_gEPs-hJgMO7fhfP-DSia8gxUJHnWPSqw8jI1aLrb1jgjOq56LDEL-n5Ipzgf_3I7Af_S6jVi5dtMMfWGz1jlu3vFaAlpIVe_EH3tFqH10XDIXGupZ6HzMhoTabUvv97kx0rBdcxVZfCMKEG8RsQpm9ZbRBHUDGFe0tbSvXyiqMrVXdTmt8fIRm_txWVZNqi5nRUb8iHxQNnWCWbn3meGCBkk14c9UVGNV8tP4H0VFYMbKVANDHLNzJN67iz1WWeayisuKsa1VEstUct0Jxg-7vdOqdR448gs93Cn4tcerPoj5Nhx5HVvUKOk9nG3_kFpf3rVaVcgIqSVryawcPyINeUZg_urDY8W1VhlhyHuq_kw6Sv0sOx4LxpMnc12Co3NBzSGViAscVxPyX_ByMzOHaUV9A436_QlzO2oBYmL1i_rUD2DKG5ZwJwL8Zf5BRU6x31U9qZ0F1Qgf-3VH45Giq_9fFC4j60jTvhkR7UKSYmIIPxzOrH0wNggfcPR_4yleOwCRl3z_j3hgwy81s-epYMAUkofNL9XdaSydBR9i89hZ2rVYTqGWEC9kyDPK-RjnaBzgj8TLC53Am9SbNaJtbti_1mtzxNuzrdu8PoHUrU3rcK9oIJ1_n2q5iL_L3pz6J0nl1qZJQ_LVIOMOJEzVkQoCCiPeMqHi1SVmFtt4Lml4NChRhiCVgx8enJ8gUn7bVGrir24NnIG3bAw0jfIaU3cxUHYj_tGxDIYHHG1WhCzl5ABvRWq9Gasl-P0GEHJfQcTMsJhyRgamTZWgR8BOWESuDqYdmS1f7OzVW_yc1Dz0Q2zy1R-Gzcikt3KNKI6ymAbWDkvJ6Udg6jkZ79PvlYut1q6R_StzKYSmaQyVSGnHjsXHQttYThjo8QhlZDSUy6kQPNLC1vncCLrKncuYwSLB5m6UB20InNfZ8zfd2_G1O_2fuwN8qWOGoyNMJRUopo88xMpIXVFydA-LRu6RgEyb7tUMO0sx9DXN7YiZ9cVPeWAJ2Cr2tlCX_Xmeio70CYPEWtUDiKGbCSEonG3d3wPNOe3ZYtBaxWlo_j52xLlr08z_58mlHytG7vfo9FFTB30dFaUEHxYonYlsS4-DlpNXIl7dgUCq_7yGsHZ7VEVHiAAj5sxCfQgxgHHht7HIe7EDlGTq2xnUiH2fys68pup5lsKLj7VP550WOTOVMeogp2Yc7gphzxzYiL7F5VjqMTi0t5RZDMRXCe6_iKd6CgdCdbiTBtDXD-EE65mpBNLgAZ4LJlVja0I6cvUCCT3xMT6DMZZ4HixmIC0TRCB2jqA6TDvlrq5W3FDcQMIUzrGWJH57Nsd7OznKxjo7e24A9TMXEIsdr5h6tWIhtYikoBw-QKW5o5cKe8DgaM7j9mbgL4cns1JZ6rvryq3Rn9TFjMk7NPwF8YDXmdxdEyiaebDGlhFyP7lSaPSFTPXeI4BSsvmLXExtnXcZFyCuGUns8gQwGaEXKnB9gu0_TofIqIQmBDN0NNDS5vSZb10gH2OvuHaPrBvb4ooC8bnfIUtS0x2KVexItoAvBycV8DqxdiUg04vH_GD2bjmqOpfBo52N-oiGJQNKm3GVUWkOxAFX4UsGmVKkUQktS-agY8MuPxqSs-1qGdXhvYXbPnUIuMl_9nmU3zsu4zkOOFe5IfFUCpftKARjOVKfNItQ3e1kgb4RDDW_Gpg1pE3nlAvvZxVqqS39Wq5i9eHcYa0s1Ub-Gy-sbH6qZBecT8Ycrn8QTkkxqmSewnkz6D2XpBxjgv9-V742SXfaH_m4Qm6BNiuGW10TcSDGbprhwLHuB1u2w3ORj5WF9RITSLMucihsi_GkEALsP8MqmDPNGGjR22w0bk5nEbrLU5IXmFgTQKQooMWj7IbiJezb472ckQl1TalM6volzq-9t62tD7BXUKSyrfqE1XiNuvHf2Jm1Lvwg62MKyOFZtyE649UyArfDo3Vx-tEMiRyOrfVIx-LoT9jCVpMeI6wo2ZdepbZkSPocPmRQh-ktwCcPcU_fZL7KJo2XPuWecqNdjhwYRskklI_y0aDfL1Htcq6IF6pZ4xV9e4KPRlT4ZGtoiVdVIlbPPk_8XEu_OOih44N_OTcSwXm9_p4quK_K4h7kwYL33PqWU9JpsKA7RXzPOLUliJC-twhmITleuU0iJJ4Z24MmULUh6T4x_prowr9ru-HqHqbELlsYyYoPe6gWVi60kEBEXrT3aRzGQNMX-fwUiL8aOT53ObdnCE-jKOWAnfwxBOFYIaKMCJcUUc8OYcdQOSs14F950OOJZJmfpkGLSw1gl-H92FUIStXaUmTVcYs6uXvUS2riNI7aGVErgdFPgPQWfVeqvjyYxG7pq7bcxaT6A_qEg2c45epkVqHYIkX0Ik56JxSaYZmwqUMrOzpKY9HI7yxmP-YKJ1ZvCTAQ2tlfhZbaRQx4rcfoNNtve-R7Mbsgez04Bh_qZEQqNMhGwA3-Q&opi=122715837)Learn moreReplayLearn more![](//www.google.com/ads/measurement/l?ebcid=ALh7CaT04AMXsblKPyKle9YJDyID1Rfgy45L6nHf_gfBRgQm2IT8PMFuQGdP6LhwI_qB4uLKx6qkuV8txIuESgQ-VvUD_DDjfA)