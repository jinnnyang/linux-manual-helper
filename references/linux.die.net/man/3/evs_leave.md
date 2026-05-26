---
title: evs_leave(3) - Linux man page
source: "https://linux.die.net/man/3/evs_leave"
---

# evs_leave(3) - Linux man page

## Name

evs_leave - Leave one or more groups in the EVS library

## Synopsis

**#include <corosync/evs.h>**

**int evs_leave(evs_handle_t** *handle* **, evs_group_t *** *groups* **, int group_entries);**

## Description

The **evs_leave** function is used to leave one or more groups. The joined groups are used with ****[evs_mcast_joined](https://linux.die.net/man/3/evs_mcast_joined)** (3)** function to multicast to the groups joined in the argument *handle.* Messages that are sent to any of the joined groups to the parameter *handle* will be delivered by ****[evs_dispatch](https://linux.die.net/man/3/evs_dispatch)** (3).**

This call may be used more then once on a handle.

The argument *groups* is used to specify the groups to leave. A group is a 32 byte key. The key is not a string, hence, the entire key is used when leaveing the channel. For that reason the entire group should be initialized.

The argument *group_entries* specifies how many entries are located in the groups argument.

The *groups* argument is of the type evs_group_t which is defined by the structure:

: 
  ```
  typedef struct {
          char key[32];
  } evs_groups_t;
  ```

## Return Value

This call returns the EVS_OK value if successful, otherwise an error is returned.

## Errors

The errors are undocumented.

## See Also

**[evs_overview](https://linux.die.net/man/8/evs_overview)** (8), **[evs_initialize](https://linux.die.net/man/3/evs_initialize)** (3), **[evs_finalize](https://linux.die.net/man/3/evs_finalize)** (3), **[evs_fd_get](https://linux.die.net/man/3/evs_fd_get)** (3), **[evs_dispatch](https://linux.die.net/man/3/evs_dispatch)** (3), **[evs_join](https://linux.die.net/man/3/evs_join)** (3), **[evs_mcast_joined](https://linux.die.net/man/3/evs_mcast_joined)** (3), **[evs_mcast_groups](https://linux.die.net/man/3/evs_mcast_groups)** (3), **[evs_membership_get](https://linux.die.net/man/3/evs_membership_get)** (3) **[evs_context_get](https://linux.die.net/man/3/evs_context_get)** (3) **[evs_context_set](https://linux.die.net/man/3/evs_context_set)** (3)

[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskVxhj68ZQ19w-4LpTvz8qjsnDktolysvnC_DZB6EFd6PMScolIS_4Pm2VL0Yk6OCyKmuNKgzf4Pfw5h9XhzCl6qUkhUa5U9fBI_uSDFVZtw1RJQSQVBPi6GkdOpO8sf11UMPceReyQoQvWb40Wz4KHmyEd_6r2EUBtlg72trkONzQCRDPi-cjlE5vNGakBwFBr7i8ypwqXSKUsFdBIensdpjuqyuJ9zx698g4UX_1LnnxbPZ7qX8IYK_emmppibIr2ERLa-B4r6rbYujvTCj5GWIK_116ZETXOkvAeVjmZNXvHDCM71lWA0euZuABAP5uM8H05QhQ9Uzi4scMKp9RBK9PIZtYChvwdTaDSvZbHXlpTB8g3YPmG1hdnRWt2LSI-SH1N29nQtMKrb4lH-HvNYF5ddbU2Q7ROrYJCBriuS9s9LpVt7z3zniVeQLH1B9skcxSGamk_983wxJTmqMTChQFTj_zifDhJ9AR_7Gj45EEwTeNLDfTs_lsyQPKAmae683t0Fm9PE-Y-hbudzh6gRCa9QJO_GsIBN-ccchEkjzdbQKYQ0IVDM_p2qJMBf3n4tUSNpSNx9uW9lk5gdEFUZnrh8sxd2NhSrYtTTJXD2WguuemkuCK3hPfu4pf5FqY91xa4AXOxGK5vzfoVSHPm6YblgWZCycuUz6vSfnS8u7onHKqiDxoa_LruDqUgbm_XS-o0h6PtkXUvdd80ugzQxm4QMyChzLncuyRzL5azxUpNqA49kTWkEDPYgHdCfoiANeF9KegYK2kkm2vr5JBL4jBNsSTaKoj_ceSVIfiZbWLcqGa5x1t7NdyoRIUpSxClDm-SEMEVnPu7Pj8v1KOAGHIXNdFdT9Rk7hrE7sGUnEykxGCynbCVOI6sH9qj7A85YpypXZnd3GmnpC1WdFZjL5vbUSg2ivywBC7KLEZQRlDvWL2S_ZYjU_VwYQXIjeYWz2S8HqH5fUJO8AEmC7sqcF0Gowmrq0NLP_Fdpc3SzJqT40XUvhlsQj9HFm7mlS6RGrVFu7t5Y9uH3fiqRGaARjLLI7zd9zTDkv5LNAK3GXfY82rM4wzLDMyC24ec8KNhV9SGzWlHzMiMs6nazycwAQFLoZ2WblYWM5Y7P6uc8e2fDUxRPpH0QuqJ-BtfYIG3mL2hwteoZ7AQREiVWGNQVh0wB-TYhjpP4VN_EeoLG8gl_M7lPBNDdEWVmEjgli295NbU1DVc9GTErjY23mXLiBBWcp0dZv3vTWAzuDl4-y-wMzST9X6N2-jDuQWxqF6rkvScpJYJScaBinzkO8qwl8GtvvoL8yPSaQqqob9Sjc8f40qPeUOpoot9Hr2qS70eapRoUcq1wJYlWlgLNxGuhYxLuBnxCeD8RckLx2cPVpNN-xlefjHK2ZFBPl507gjFA5KbW_mOzt0PaJQmytl6qmDzHRyFTXsnmY2qi55TvJuYSUdU8hrGfyfLEKoz771lX7gOsVq-jr-hT_VEfLHUs4EqlqLwh3b_DwHfGmvEN8S-sdNaAAQxzF9NGAj6ICbFAhUaI-rBX9cpVTUp-hzg-S1j2xnvEFcb66HKMACDLuvoh7lGfJKhtc8t3KjNyYtLyCsmn9U0CzxI9Dfi_TkGnTYaRYY3w2_HzhcVt62TVCleXhuDBV6LcQfU9yn1Kw5OpViUABV6JnOubghQuE0ra_e65vea72Agz5KuDvLFlB9-JUFwBOD5KJiUjsd7NjGQi_LVUkr5zmn8a3NHgpvpTaM10r02uUa2V-U0uHom8nhrkDDy1kFug_9EwXWQDTNMksds5g_FdM0aq2gaENrl5nf3-tld55XKFSkZo_R_oK04kzUL0gRsMewjq6cYJdNzSYi8BV5sel9Kv_ryMAaZ2fJwcOEcvIrdCIYQvsX4Tlpcr6R_5PNEARqajrGYZdyrMyPiz4MsAeMO3yjzxEcEo5G_qir1uO4Xik01IfIwd8UHZ5vymjMS6vo2j38ViHidz9d4YuX7Z3fUUSTBkKzlk8FXr4f9MnhEvq7ZTF_LMz5WwMBQ0Ud8dPfTRGU9n4I7hEnGxn1IsIXxTdJ1OSg0ewUyanN8GVt-Lxu5ASwZ3ZCG-M-QhWtehrSpBat75WubMDkhbqsOkDN9pIC5-7_VkbBB04NbGzdcjOl0tANmQCVi2NPG_QLeAk0CUnjMDQ0398S-1vHiWBiafdL0SCLGI8Eds1woIEMxmlzh14XYtveU9OnhHUQm2N1B0GansH_2jKweAfkxkJRwczf_AsVluccPSF4Hyf6s48PXepDQvsLF0o0osaF4Dk0MeDIdKVrhjo77mxXlrU0GAr7vrEtQKNe5flrQUNAJ-hsqzWrxYCUHvAvvcXUetRPcrQEMsI38QrlExt5gxyaVZCyQbwgnv2Ybo4mZpboM0LKgMuN9naMjQmTPEVGFmluWcuELgrYodaLJS5e5h119tKEWv3BTgjNLYEq1dvxtD4XR1SpSWwM9JScG5UA6N96J_NlC3eQf2849K49YhxCHYgWE1OadGdXblFF4mUQ&opi=122715837)Learn moreReplayLearn more