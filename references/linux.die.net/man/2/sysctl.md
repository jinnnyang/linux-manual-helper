---
title: "sysctl(2): read/write system parameters - Linux man page"
source: "https://linux.die.net/man/2/sysctl"
---

# sysctl(2) - Linux man page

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

[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskWFtg7I0jxAUqmFyCRWUhwXHy8kunxtUd1MMOSP5UQ9TEiWnI2kVeCNl34w7WdDhGZHF9otr95YC5kFPeuT1d57kxZ08jSXm1QJfW0fn9VmdJOg6xUEFPqpbIEnbLEBS8B8KwmRLWlSSM1K2N5ae1da4KnfKiLog-zzbFB84U9a7d_QFq8Ont7kf6_C0dOebLL_z_TSAx1QRaA-6Jkxd4BJtFBX7BSM3a6I-G-waZmu0V39cruAImwVgiL3cJNyb0lyEOJumbXMiWsoXINiAHxLV8BzCtWlZ8KNDR8MFN54q__-vVY6mehLGnd30Xw6zKCLFZ02x2crQV2JS8kTI-Pepwy7vZkU7QynjClJUScufZ8X5Twa8-Kzh27FYTpQaT-MoRDdUG2zke4DG3JV573oJtwTGWFWrtihAzWwNUjteQTWDJhEElc89_iEGTahs0XrcgVCEFGFmtfzT_VsSNO3MZEk1Dqz_R6bkVPnrsG47wbLGHXuIyll2o4v2rNBKvct3kY_wQzQ-9iaBfV1KyjJjHl3DxpDF6ddgvAvhPD-YspuM542Ws12WeLYd9bWjrFyBzMW2U7sRwsQlt4nlhOIGroAslbN3UK2LsXEn2oMhirV-1ocH5RBNibO3qIiBp68Fj1---gbLqH6_pONKOZIGT4jT58oqglkBYjmV5NNq2ZS_3r0vFrftcA97YQ5oKUaJo0EFGg1OJ1TYp26C1KOeYUgoSpODRkPJ2vp88h4IhsIlZvyvxaa2k9uq_moYpMe2ydovSQObOJxX9BPREafnGYmWi9eS7wy3SdfvlfwJVq7Dc_tgL1qYK6_FS4gzaynVjUYD8dvl7mNGpPDOHUnoVBCXSFLXsID2FZWIdjFCqNhKaQ0k0pQqVLDwyDt7A02GXM2M_v4utwfBbkZcL0hqoRjLwTlf5w2UrCIpprXz7bjZbnrTV8nMqzKGn1M1LzXbvyXmi0a5wz0rz2oqvgj6Jo_Pg7WVXkuUW3XmwT9LjzHThJtQw_wwnSQ6pOyZ0FmyRr8j0V8N0_lYZ9EssjvxyosZNaT1t7OvrOjmpihoOWPhSyRzBkrUQhPHjp0wDY2c00E3yPW3bAHd21k9z_i2pLV_GAihi3R1-eS1LtpUdjRFaXqx7Bhu1JSEA837_Q9QF939BocfbhMIIK7XpItS0iCpv-G4bqaD4LR76fPTCUSG6kFdyXsTRCS_Rn-ygLK8GbNDM_ROM34a7lIcS2wWvHfHApevPHHdvMJOzllB_q4sAThwlFOnnKp80d5L1sHGiGH15r8sN0IdakmDfdEtHt_DQqegiy2eFBXNwGHAqQfTN5iJj5NL6U388w9gOMtl3i7dhkUKa-K9NX7SHJk6UwoHmxVjtbu-Aul0n6pdYUI6oGCLH--GGm5CXaY2rO75nD_INmN7fPMdd_zVv59hEuYsV-0BtGfOZ8nB3PjoUKtzS5T7pjmQv8uSUlyzGe6-v7NCFYiuiZH-wwUEZms_26ZdIZhdt9GikXbJsX1NggvaaritcgpRLBdUduRFsq9_YBL0aV8XajHKCR5t7h3FiLZQ_cHlzllz13R5RziFBBWCk_O4DrHBSW22IZUWtztJWVR2WJi_B6fw0GFwR7MSCNnZnYF4H8mJkng7xnwED3cxN6B5EdHvf8qfDQxtl2yWE_HgNdZxUN5nzeZWrIIYsPg6xEBVpETVSGfdsNhBsr78iXHldFfa5evlbHXtLmVMClqafABGC2nLu_0EqyyeL5BTKerFKenizIxuaOdwebVvwvxMcVTuCYXVrJ-M5WGyB7rqRXfZfsq7sC0BMkf7zSDWuyUbQolZl7z8XlrtPsbYPVhAfL4ie5TSRDMxvHqSpKI2NE6DMr3y6c7LXI7pk46NsWWX4ZZH8H7PFR09lv8KLLbMA-neBMX68-qiL_De89W6e7P5uNtbAL-SEQh5iGOsS9xnZ9CRhsnJuQRQxr9LdGjjMM-CvllFva6vzPkpfHq2PhTu2iXQ0Lq6m085P9ROtSPka7-FAOXeItMBkbXtHNbrFUpsoJYEI5a-cA_9u-UG3T7yvt9a000kdqiN1AMyrBxnav9sLWGFJ7agYjUc-Bihi6bpvXryLHVqVNzuORvfDhGXvjDH_UnrwgLSEJ8uUpvyE46SHBMkR67Gz30XsgrWvsocKm67wcvpsxsBrNXC7GZUWtEXKuiMKE6K9Zv05VvWrAs5INpxqqlv8vypaN9BR4JZnSuEIOVny8jyNLoBGxYJFCaR814Ob1INY4UKWFlsvSm_E7ch9Ri7b_a76zQNMhX9yEvEhn-uwtPExG-vUSsxkyTbeYSPoks8OD5GnEKnzyV1Eyzg6ntPyu10Ujkjil02GMZuhq56x71klAWLTJzJ6OjAIECVID5nS_Svq2NbVlTV1hrqoEP3QDbWMYX2HRh4GY5ppnVYecf1IcfBhtUwfHUz7G5CmGH3PywtVVk&opi=122715837)Learn moreReplayLearn more![](//www.google.com/ads/measurement/l?ebcid=ALh7CaQr2beTxO9skLo57IXdHkI2mop_m-ogeNuP4Sh_Yv52sggoRsPI0L8XG1MdIcnY4V0qsFCLKv3xoBPrmt3KHzk_VNm76A)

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

## Referenced By

**[rds](https://linux.die.net/man/7/rds)** (7), **[sctp](https://linux.die.net/man/7/sctp)** (7) [](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskUuKAcdjPIbYO3lWMr2GF1zynsFdYb-qtB02cCXru7V34Lq3fQBg1Z1yeE6Slip7kz3bNqQSje-yavJb80Q3YKp7pC1ztZ-GbT0KYBMxG3Lnr9fDCPSCBJCS2aMQ9DiyzgnEF4ID3ReIpBzUfY4hcWeFCqeKIRiGoXoHCaZpsMVTzhJDTdVy8FScJ9AF-CaOcgyfIgrVXPN0s4xMK8d73BnuYERsZJXLeVPQh_annUSdgf_KJjAzc-lb27kbHmBmkT9Nn3EPB-qpTjz_fjR-tkbPb3fiCZjxiLGCjfHv8ptJYwlxJBhNy3X4OgeDDJuA7FLPVYNdobjVESjHR1AIU7C0VTKydk8QxuS_Iw80VodYgIf-2KrN6QyylltFgc-S5cE6X8Q1gagiOxbYIOUPwCCeBtneqL6FCUnuDp1OSGx9K5UYMrv3fYSBfd0WElWyPuKfKK_gTohW5vVzL3txL6ffHL-S03MQ6RP2H8QiyEL1UJuNoeUgNg_NwTKIjiDZna2_0wwi67rqlyjZEWIvB-7ZCIOvIlap084Zpl_1Wo_N3R2ji3d9J0bSHq0rTOV2OxiCLmnNL_WVV3vmoH6pZtMMtf6wLDM8_U_uKlPJX08g59Z2w-PVj6a_z_NyzuzN6eHnHJIny2jvLcQe6LIGQx4s3eu5-2RFEhf9XXGdPQYQSVo9O5REnwCXQHt7RUglFYu2feHJIfDpoEp7pW2tlUoc-wsliMn99cE9ciyX3JWTvFtQntff0QKerVxwXOngbmsaVEil2mYBWEVTdkIaasqn1X68KWsCcg_CoKdB07jDjr7Jxesp6pt35qngJXGlIey8IrN7kKpoBGutFmWNypun90Qdks6ETuj7s1R8KK_ylwVHgbk_6-cZ8bvLFUzixgq9t3DE8aPK0cFf3Dr-IUA-4IZOB_XzaXMn8Ej6TU7yzKVky6AJN_mCxRwb3Hh76yd27PSLlMZpF4vf30Y9Cox3ka7ZVIQqw_Hs9kqKR_KKVmptkBDMN-pJhKOnGJ1YRuDJJZzZaMT2CM89d-7GYRrEUtVMmF3E7CcW7bZCi2uym12wHYTMTV2HZ-jj2hS_AIhA1roNvbBgpkis1IBEzBnUjkG-XomRk5o_jKNG_IJ4T6FAi5jaG5h1REUKGJ4bvHvH6lW8DtzkjL4YQh7oEz6JZmjr1C6Mx69u5ilE4XJZ4xopwX8TizSypoAQ5GzWQI2Nxd41L0OqDGYkURHs6HlrtYneO1KAeYtJBNWqKXr7v9QDUxauC3vOlj6OsskLuwJU4rBCANhRaa6lsa5rEN6-P-pcKx9MtVGgxbA1SzEprPPuaaaWouL0WTt7G6_ARXiOZ_FvW9ly2JNLntfDBXhnm_W8YpH2vPALtovN95fnTgkrVypRsef5VJeB43giJwTfsQ7HAczbvjT1xpYHOV39Y5g8PoLzbv1EHekGUfUYf7ReP16aZ0zuy7ahq4idHW6kWVcrO04h_-0Y-ew9Fuo1XvxzFUkctHqNo69HTXjLskea8y5PiCD_UB5r7N1UneMpVYJe0xvqFP4TzdG_VGw3GQdZAAAxrFuOvkMgtiJj63cyQbIwXlCZaV4zPDQyru8V4R51a9Xu_LFNLlFzYqMuxsaw5zqarsvqkYHnXbIs1TtloHENXKDx4Sv0-jOyMDoLVWLmrvWiNk3O1K4-pMZvJjwhRbtWXPbW7N1skvImVO46814LT4octPMxVSQ0YPoetj04J2E8csGl_FNeg8OhpVXl-Ol3oNg-D8N2BMTBcD3wGSeRSAPzTOSgXC7Of2kvQLt2hZbw-1nXj0BQKR6MwDHtlnfhPMMhvyYymILyjQAze7AslwUrznqyv3FxzKiIN2BtIWrzoB0BXxsJUlaWyk0BlTg4pym16aqfMIDkygFYovFVmbBPKkD1aOIU2xdOJ2buhs3MSK6Rc9RBtKsZ1fJkO27LFHvIks49D7GLb0BAlqaoqzncdvbgjGmrud6S3Vv9vV5qvquIYPufJI1b9zOun5mQBD9Xeo2p3p0c6Ba-aMSaxSjjPmBcZqXOKPWXMIIoM-ir8Jss6q9gIGwiAEbwY9tduBnVlis0L4N7Fg2AjznGO0f9dEpThyWPhy_RyruIGlR9pkd0H6YnUwOuwR-mEfqRu-jnBPvh_WLegcqx-h9-_pNNHfz2VghqsGcjiMn211diL1Hn_p6GpOn2WfKnd90WLrIiVKrQaf-vk5aF3wV2JsouNZh4BUdtM5uiFnvIzkyFzOWDbSPxIwFV1NaMmCQ4aawzIQoAVVHiCrfM9PM1Rb05ST1EiyJEcPv_j6h0BT8HWOs6PI79EbCbPEaKBOewUIdmUAStaq5VuAJ6UM94bq_ZnipNJx6XV9TK9xd-bo-38JTNF2zda6vmeoCJMyoe59IojTsy1OaBRK5uvJGBtTnqIS-Hutk0lv06tEyqHA-XL7Jz5sUdp7XVIvHKILWvTI&opi=122715837)Learn moreReplayLearn more![](//www.google.com/ads/measurement/l?ebcid=ALh7CaQlP8mrxDgLRqzjEfDjIYjj3NbiYVNMNo4eiRa3034YZdFj-HYWjmhBKFuIVq_J_KSSfOd1XxYYToahzJrmViUKGQbavw)