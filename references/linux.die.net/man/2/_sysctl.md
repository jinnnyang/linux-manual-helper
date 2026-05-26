---
title: "_sysctl(2): read/write system parameters - Linux man page"
source: "https://linux.die.net/man/2/_sysctl"
---

# _sysctl(2) - Linux man page

## Name

sysctl - read/write system parameters

## Synopsis

```
#include <unistd.h>
#include <linux/sysctl.h>

int _sysctl(struct __sysctl_args *  args  );
```

*Note* : There is no glibc wrapper for this system call; see NOTES.

## Description

**Do not use this system call!** See NOTES.

The **_sysctl** () call reads and/or writes kernel parameters. For example, the hostname, or the maximum number of open files. The argument has the form

: 
  ```
  struct __sysctl_args {
      int    *name;    /* integer vector describing variable */
      int     nlen;    /* length of this vector */
      void   *oldval;  /* 0 or address where to store old value */
      size_t *oldlenp; /* available room for old value,
                          overwritten by actual size of old value */
      void   *newval;  /* 0 or address of new value */
      size_t  newlen;  /* size of new value */
  };
  ```

This call does a search in a tree structure, possibly resembling a directory tree under */proc/sys* , and if the requested item is found calls some appropriate routine to read or modify the value.

## Return Value

[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskW9S__fTYwsvL0Gwq2vWZ1OyQez6g2J2WXqninRDKrYtiY2tXvp2T42_I0xMAchv8yT-dXHDH1Kw6fxWQuwfc7zTn2V9CkW_ZB62j78elbgZYZ_9dFg6xTXkvwD1UgVrzqlWlR_Vz7rDccQOkF7ouIdjnAbLEMFG7zq4txAHUqY2mz3s-Ehtoa2YtK3zmQ6ijspzBRAGu9vIGV2MaEi99SE1O5698Jkhc2J-2LLdeFRnqDvUj_KNb8C1l-hfVwKY4yn0zIE3USm5FLDoz4H6AZv6cSL7aKecPCpQdLU89O1z4u_ADxcRnCUcWqtFfTEEDOAfmQCJa_1pmzpGD6TQtZiTM_vWD7W3dk0PGSzUdvo44t7GIDh38guUQlvbxwCg4Ed2C5y954BYuieKXyDsdCnObn_R4uNr9SJw2d__rR7gL-Tz96b8M-QHknk3YpImkBw7hTGolQN0yXP3z-dWRVJhVV0qVf23aFrGFTGdliirVXhaNtzuc9FB0PfQxrxFZaVX1YG5etiDVgOOmsWc6q_gbSO3zpHYvMZYrChsrodn1iMNJsJZqvg7Bn76Zhq_rpFNEXpHGXEemrP4yYoFDtsa6g6z68FQFk4BSOqfUeWVGTqiEDRKAdbe4AxS2xABQnIma0-Q8ar3l5ZfVFGj8BC4cTKKrjr8-DFiop6V08FaSbTpfhrZN3ZuS_7RxfzDkVxE4VpfWH3u-Yx8S8S6ri0IGxIwDXxfD-6cXbDZA-WAaJShdMcn8I_kHqVdnP43rM8vN0qhPtLJnUupRgN4pDzzkvaMCavQ8XaN6qxDn5EI7QqeGW_a128TaW5arDVRNVErJ1Aas0chflmF-hYFF6YIYNdyfv67i5qwnGaKVPs9eJMsTdVg6AiV8OU6ASwrA1auYg9QCxvSN1E0Ie2QOBsGB-u5iYUrPL5YPY3tBBRw5wCYX_Xfzfxib-ri0vqy7YCPcf0GM-gnayqSI2eUFlQdPQmKOmQ0iGUBxr1OxtQA7bZNsEFu15ah3KAqsFpdDJmVCNRuQU9jyKhWd6XMLJ1hnpC7UeQWRK5-JDCa1sqz3VPMGq82TB2TQY825-joe7YC_om5D2tO06yAajUDZ5hVlf3X_bdk2VDE8T4idy89MBXiWZBcrN0FKZI2SF_uxQGkfhS7BIh803iu93FOOh84vQSxBsCcLKkppdgmgehovPkAHPTvrxyHjmeg7KimL5QTLdovO5BxQkHtUosjvA0mxSpJfG5N2bfOEEA8la0kcuton8bUtyF5a6oHYFg2L0DoENBxD5cqK6DRjSvR2mWPbgg7dnlM-eEdymTICOQyDCcLzgli75ZbxXfBETflozVz7SqeGCtT1CZRZuPtHdqZySGwWvGJvYnqYp1kz5-NPm-Mdtu2rcROIPfiYi4zACUTnRP9aFBT55Y9h9d7v26NNqGmjtH4eTaCe5NxQvFsbvyK_S3zf9ST-GMwcepAp6b9i9kUREea4j3SaLNacRQPdWH1HP9UfOVkUT_xcQ-iG_oQRNlXqA3cbFfY805LToxBHmIwQmIllPzLJom6yH1MZ9i3EcOwTlVDSsDimB4lJU91p2iamqTGfID00Zy7drClATHf4GOUzeImggMGg9Mli4zV233nSbA3woSXK0at8AAgylio73vPFb9PPtM_kE2KPfNxxTTk-CwK0p-6LUfKXsTbueAlKbiNsXVSXrAU9fZHef8AOMmGfTDBol6E6Ws3bOZ37ZpEn5lv4ohM_JyhCb0K4VRjSHpDfUMgyYnXFsgwaKHBzdAPNNz_gQaCuaQTpQxDUqS7LrAPnEkRZS-182YMHa2JfKFC0pcFzvM92RsFC8QqOfel-yHo5b2meV9sT2Qdwl7WrppFqRMk221I_FIi2iJm-rpcZyUz_1gE8DvbK7BaMBxPLrsjNL0lK965WV1GXNbxwUVjlmRwmSArC2LLv6dRkEqzJtqXWN9SOHzKYfQScsRWEOLtR8aQmn3YvFahmv6Aya87jOxnZ0yYlz6gK-_hOswPb8Q8JU5vd7SEy1EDPbHHOY_Y4Mu19R-mrd9uXfv6sJbc4_IW11181N0fP6zqpRT6n8-ojiRYD-t2bqRJOxIYT5jL9wzKZ2w6_GrY9YtsHVTviAsYnjN-d24f0FuXrszB1ajTq6cFcOZaFNg2jXs3oqkQlL35Okk0X5QPV0iCATWpI1qi7hCbZw049GECOmn8l-KNBZyYK4Tzk_Wmv1eLwQLvYdaYtWtpa7mGJ8dxjBe1n7C1guPoVpCloQ6a996S-7nnVvRlEKFy1HFK1xglon_yfqulEHlIoIXGfn16Z7zvh4DhHY9VuTIGPrvo2H5m3nDeZg-td6NuJXUcQE0taavEUsd8LRBpHqzukI&opi=122715837)Learn moreReplayLearn more![](//www.google.com/ads/measurement/l?ebcid=ALh7CaTQYA0J-Y69oH2LFewnPuE26diGYWgMkI635LyKiC_yH6_cPI5DzTiS19cz6xAtRhcYDkYJZnz5ytvbEIHSJGavfff2kw)

Upon successful completion, **_sysctl** () returns 0. Otherwise, a value of -1 is returned and *errno* is set to indicate the error.

## Errors

**EFAULT**

The invocation asked for the previous value by setting *oldval* non-NULL, but allowed zero room in *oldlenp* .
**ENOTDIR**
: *name* was not found.

**EACCES** , **EPERM**
: No search permission for one of the encountered "directories", or no read permission where *oldval* was nonzero, or no write permission where *newval* was nonzero.

## Conforming To

This call is Linux-specific, and should not be used in programs intended to be portable. A **sysctl** () call has been present in Linux since version 1.3.57. It originated in 4.4BSD. Only Linux has the */proc/sys* mirror, and the object naming schemes differ between Linux and 4.4BSD, but the declaration of the **sysctl** () function is the same in both.

## Notes

Glibc does not provide a wrapper for this system call; call it using **[syscall](https://linux.die.net/man/2/syscall)** (2). Or rather... *don't* call it: use of this system call has long been discouraged, and it is so unloved that **it is likely to disappear in a future kernel version** . Since Linux 2.6.24, uses of this system call result in warnings in the kernel log. Remove it from your programs now; use the */proc/sys* interface instead.

This system call is available only if the kernel was configured with the **CONFIG_SYSCTL_SYSCALL** option.

## Bugs

The object names vary between kernel versions, making this system call worthless for applications.

Not all available objects are properly documented.

It is not yet possible to change operating system by writing to */proc/sys/kernel/ostype* .

## Example

```
#define _GNU_SOURCE
#include <unistd.h>
#include <sys/syscall.h>
#include <string.h>
#include <stdio.h>
#include <stdlib.h>
#include <linux/sysctl.h>

int _sysctl(struct __sysctl_args *args );

#define OSNAMESZ 100

int
main(void)
{
    struct __sysctl_args args;
    char osname[OSNAMESZ];
    size_t osnamelth;
    int name[] = { CTL_KERN, KERN_OSTYPE };

   memset(&args, 0, sizeof(struct __sysctl_args));
    args.name = name;
    args.nlen = sizeof(name)/sizeof(name[0]);
    args.oldval = osname;
    args.oldlenp = &osnamelth;

   osnamelth = sizeof(osname);

   if (syscall(SYS__sysctl, &args) == -1) {
        perror("_sysctl");
        exit(EXIT_FAILURE);
    }
    printf("This machine is running %*s\n", osnamelth, osname);
    exit(EXIT_SUCCESS);
}
```

## See Also

**[proc](https://linux.die.net/man/5/proc)** (5)

[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskXjr26FnHVEamAR-CgTwLOwDta84dWbohFIRHNKcHRyqf1FZ_klaXJCkl4bCB5rUJ7oXZhUs0BSDhBqQmSCEuWUH3DJiZUeK1oItId5ovqhfPdjDJi0BttAQByBhK_K_qAk7rgtCJVYbeS28IdV8rFrjXeQ7aYbcMPZpkf0bo_Cr4voNcjVDp52jyy5hXryF-_85JAnbZErK0LAbdCIZaVrudNReFchT-PfcW4rARTiMLbpZs7lD0wFKOnFV9sK56i4CEiqz8WS_yAtHF_AhuCqM5qns1mS4d11Tt5Xkm1YQiMhyEaFir6f3f4JXt9nYZNZ2bWJqNBG1DJiiAxbrrbfIABYdncuzLB3dxhRDaWv9YiJnDDs2N_PktyB2WnqpSbRFod1SC0at9MvuGoX_qn8Y_GWit30znvItJnvLAZFq3Ktrn3AR2_d1G_vmXcQZInuP6NVqiXbLda2WPEZ4ZOKICzOrNEkrYt8PkBFxU2wCRKho5-oWKySsuJz1NrSuBCgl_6u4Z8ZCz97JJEtqRJ-VELvAYJo0SakFeFiP1iA4FbAmSKNXz8aTSuWRRy5hiCid8Jgv8-g2k-4j7EKvU1fGRL1Q9EBchKQK-9WU-LdQqJfm8U-KC-5ZEChGoyNqRxqleuBz_4ltjdMWonn2Oe3gVhlhMNO0y_Y8xxPuuEbAWbt_ivG1WTpr0VI-AoNujJzSqUPgjigEe60njlZZnNZ4y55q2pj0zdIBe1OKFZS5U7K-E1WD-lo0XV2D6NE7i0fwQaWvIeXlpreilHhBMqaMWCBJOgQK15T2vqqmKCIsM-q5m-lYP1ClKi6nOsTeOwMfJ9iHl5GJNFWGjypW-LbYnRJgHSRs2z9b_dVuK_uqNvgop6NpUfZBIKuTuLDpvo7qQypoGSjOZzwiEQCTONKnR6Q4Qpd5rd6gOk-A3Xzo9Fm3t_ATqTTIQ18oFrzdR9oIlTrxPfVC0XuVyLJ-pxSPJtmFd821va_ntKsMzIH6d4lFl-XzjReDE6iMxm56b3mGH8rC3zSt9873TOjBkZ7RRwW24kKsq_FiErMqVMWQI6eaJPARBSy7OeJB5sVPQPngezzsaK0VH-zzWa4Uo7aEDqzwBN7ryDwvRZRXOXHl4rbWene36HKoARq6oQthUoSajw6qIG9VgG8AVFTGos2xil4pl7R7vjAE5YXm5E4ZV26g3ObRQbF3G8hQSt8_JQTk7BXzu5t9TedPEIfP5q7L2mBOrrC_4npZAaQRk_eZuILDEXFI-143f_Uvkb-j7ZbC-ySnyCl3-oSaDYDY_-K4EU-P1g5H7Vkq2FFr8YOe_N3MhBrw8qBnBond-VwBG-1nWgXFTgCvV2DxwQ9aFgboGCUMANYbngl7mrr8iucqPLXtWmm4wPf6AG5cVlgl3qiKnmuufpl3v72lU938V3Yb4iA6_IpY5WgTC5cCEKHBNzoz4gtfP4LvVXeXDo6hCyNR0UWqbQVLOE9D6pWa4KEEItXELZ-nwVaoDJ-CRTYajkjP2Axy6tYEU8L3qBUI2epY7tqTgs9SOdwUhci9r7HJI58iM8iFVBtCn12EQNpjNh7aWubWyiOYAuNADRUuIyBe-NoBUV8ZLYtmAi6Z4PvnN6VqaHCeSqzviTLr3SGRA_yQQveypiKXrIrlD_FZRw0IWOOecUp0iqu1RejFE7VI2hYNB-Q9KgkKXww-Q_702_H8xhS2LO6uwyYYr8uSUe24RNgDr4Vb9Q94ZI60zIjUl0uEJ-_USLouvXcf_Q219Il0XKcX07UqSr845xrxlWlT1rDIeNv4_Na1RvdQZigQf9cqypqeCZx0pGPsrB2MkVFuSlvrstj6hXNoUoHLHRAeXdLic6eazdzwIxz2N9PTBM1_vxB6Nd31ED0bQJs4lolz3NGLqkrUN1vNpp0LOX5Eg-UqHc4-Se65-s___lxfGzP6jHhFPtOEN7SE_y-z4ZQf1nNbJWjB6p61gOYu1MCQfnP_mzyqsqk7E9TI2qsybLXZEfD9BCoJGefajIE-4c3kpiTz1i1ejBRaNdr6MWq9slFjMSzBl1k5XrFym-bAjyXcOVbN_IvvueF630PHfk63o6hd_wOzrkNI_vpnHZn6NhNzAIb8MeG3m5Ohh2wgWuxeUxX-FY8o7enCeEWGjx5dXeIVWcCSFv2GDQhgr3Al2hHX_8k1WGEJ_Jlu2N-bYZoBtZKBu1qbs1T9UUD7Rgh27KVCQpKhxreBezJ_Gb5D1yOqwJNxwcAp0olrCyn0sNmyIjVGAmo1kTrvo8TJO0n-mkR4iG-oA3yZN_AM-MQQZT4kgiq6lv1uwUNoBa_ngJBdyaTODoWe8l5YNQpEV1I2ZSPsU3GRdGB4nFt51vRxIWVO4RjQYKdn3gpr4ZBk1vj-aYqN1hZlebGqt-be8vcxl--lA4zUUzcsr1Ig-W4lRwVk4eu-UqKqQ&opi=122715837)Learn moreReplayLearn more![](//www.google.com/ads/measurement/l?ebcid=ALh7CaTxvwk6HCFFyqy62P4qQpDAfXVE3O0sGQQuhZBlFYNlcmziAAMf0XuEI3mfs5NJyhRQHSTVefrbVfgWcf1oktYzhcpeIQ)