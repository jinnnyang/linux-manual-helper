---
title: sync_file_range2(2) - Linux man page
source: "https://linux.die.net/man/2/sync_file_range2"
---

# sync_file_range2(2) - Linux man page

## Name

sync_file_range - sync a file segment with disk

## Synopsis

```
#define _GNU_SOURCE          /* See  feature_test_macros (7) */
 #include <fcntl.h>

int sync_file_range(int   fd  , off64_t   offset  , off64_t   nbytes  ,
                    unsigned int   flags  );
```

## Description

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&![](https://pagead2.googlesyndication.com/pagead/gen_204?id=xbid&dbm_b=AKAmf-BQ4dFkXRWxKels6K-2bCMIsaEFLKzgHvmhhEclb6wyNAQQ7Q7DiGi5i2VKU9Gd3lqs_Vk4ES35gU7z7sIcwfZCbwkvVmzpPJ9uYFT45v3ezCslYUY)[![Advertisement](https://s0.2mdn.net/simgad/1610342236209154600)](https://ad.doubleclick.net/pcs/click?xai=AKAOjssasaif0K58QGWhcrru_e4sPRnDHhO3W8pok4l1hejSjrsZ-16t3ztHmmV03CzdQxd3g3C5D_RnJuXmjkKuPidrdStYUaDSInKsRIGccbo1YKFwDemzEy5bjt0bwpH3C5JD4icrc4sINeUJuGlsBQZphXNqGAfruAkdgACh4vkhBEWi0zfZZfWER3F88bmWeGIvmb31PjT8hfbqsgaOVI-kLyGPo3AmWhTkYpWdiKK2JBRaQn7HmH8VvUynJwyF4YXMQIAPfMDNQ7ejfz7eiJlc7MtlHNoHAZR45IvEPS1kkmPPUlKkCjzYHU5uWOqs_1tSNjg6bRqPNQ8pglC1PNfcb6q0QdT7o9TBpWuKdlhl5N82-obRzfy27Rox41pEqMA9fcovhnT9kOLdcU0OvzKVLVqBIKmbsaWYrBG96ifObMe_jBP_8AZANK1RH7Ki7qbIjvW8Ih3oHxVTQIejTA2kKVAHH8uFO71CGoP3iPYWy7rzJrJXgiMZCes6jwqE9iTTIyK9NzguQ_SRdE8cCJXAwMbU0Q4XH92nZ7EGAQjcr6UAR7cV93iqPnzs9fEA43M16ng0vGV6s3KgWvPWUSEYDMJB3lwSvmzTP4R8nAeFz7vNO-Uv0mvBsVdp5K8CAqPO7SEBucB4y89Puyrkd-PSvTPm6E3P3NeA2Mse3AMlVqVyLXiFuOn5GS5O35JZgGMopwyqVmsCSFdAS1FNSp6lmITd6Hm_nOgPVrAbC7iQgJio92zrpqGdvv2-It5BDUEKF4Yqm6FcB4Y1IBKKyJ90Mxx_6KLg89uPpdlp8PYj4MAs9G7B7OMvG2J9qOeUpW7nBWaof-W4g0RbI7N6HYnIhwGyfkTHnUeg789L5h83OIltuMeZRL0v_W5haJq_8Kbgzaww2fVlSZf3WPJxa40lkyXrNM7FnwFzl6r_7X_XOgXXgfW0uP6lOFHIedU05SJ9ERxlnwZVm-OgK9chBGXAOMcAq90chas39Dd3dXMo_9IYnJU8kybfZfs_FJMJRDarAn00sAc3m64vRZ7gz6ln9Vn37tdIFCjwMHvFc053QxehkOg9phUeCWTOsLZ--JFDeslbEMyYkh9IPbM5Dz-xa-FYZMmoHTwFrR6XU7ZUYCMCSqepI9gLV-QKKuVsrfDQlzvY7yYzuk-pYpfNhzqJEC5bqTGz940R28iEylyeLeaJtUxLu_EHgKRt3oYoN2CHMZVJUI2Yk22A6sjHuWgUhzMxV6Su2rJL38xrzKN56L4IlAA83nLLAgmj9hsf1E8IHr5daa69dcR3GSR6EiCY4mokFBe5ZnSufUIVCIz-PVEIwyKjIq8rHb7wUxwAIt64IZRIfDlls_XGUSHz9N5qhY63siUuATffBC3fLIteOtcCB7FPOa_VfldAgvEeBn7CfD7RSqtP4m_VeS9sUoDXFgFrhGF16wTDDrjuY0mckcpYD7YD65OF8fBm9TAycsxd4Ufr-umAcORShC8OwYksMqovBJ7hGFIUDkbijQdfLF6VrMggRrbCofu9sr0SV77Aj60Id5NPeANQ8oViMyhgOE4ppS6W80gXXKWspzxZiWyDRQX5evZGG6vGhihzZPd_Ru94nKE01uXKKlNYhHexUz6tnGPON_kXe2XUBEGRJ6ySr1lT94GDHuf6LQnFbT_r9xAwbHHMQp92iGVxM7fEEmWX4qzGENrGat4&sai=AMfl-YRswUBWDxRxIUGaH9Xk9f5k9NHrzWYIZmljcQDgDmQamqjXS38B5wP2-Xj6vhitHO34MNKc1kQ1JseCLndD0IxrBHfA_CgyPsujGMKuhSsZlRA7KoxnG-r7WGjpR1mpnkp9Lo0E7mAUXyBTkYXqLt-aUED3BD4aX-72bATzWzMakvNGdmOEKk5O6jPWpkoMYtbNAcIIVlwL3QiLkiwsZhHuM6L5YMkqzos_Uym8BbMGP3xHB-l0G250raq4QYAUq27PQ7uGXDly_XgQY2seVb3ciMJA9RkXlhYrW6oCZjseYqWd0774z9_gUqfMOfkTyXjkEADaMEf52OSv3FQowlRgm55bLdiuLSk7jMYYlIapvOWWvLoITlICdYdJoFl_VaKtixbuyKOPO7q6KfcaMikanyfK13z3jahGb9UYynh98qQOQ-lgbSPYLx-Zo3krGyyRTiqzce4X8UT3_DN0rcegsomt3FmAEeY90F8N5Lt8li6P5FsTFqozSxbJxCoQ6xXSFPcgNGlyg9kOThEwOQTcGmmuqRMKfGH15rRuYo5JGLlUjS6GTPGsC7WOk-gOdNo8xTHZuZ8FoVsx48MgR5uSatrd8R4a1e45kdhwha2a7xGAT0SEY2hDgQB-XAx1GbZpTSpmjdlSF17XrMBtBFI9YykQpAL22iBOSncu9XTy8yCaZMyUsEgs3hdnCTVA&sig=Cg0ArKJSzDy31zcrBcXR&fbs_aeid=%5Bgw_fbsaeid%5D&crd=aHR0cHM6Ly9zaXRuc2xlZXAuY29t&urlfix=1&adurl=https://www.sitnsleep.com/search%3Fq%3Dbeautyrest%2520black%26rows%3D1200%26start%3D0%26dclid%3D%25edclid!%26gad_source%3D7%26gad_campaignid%3D23822624595)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskU5gwF0wsWkh4RVbe4g1XYtvCtSn7GfqDI4tJQiTUUh62ZyU09jztEfcIgLdLGD163mKkFH90PQNTWIuH-mWTr41b98uR54VqiWekZZctGtAWi--x50ofRTDOvE2TbMyuJrE7N_13NObP_EoFCiu0SnEQLwhRuOwD5hhIitDLFRxdN0BWscA_xfv89DL-unfg7gqnFWtYuQBzchQ-L5YK4G5uUBbbV_kDNZiKU0CYYNh56GaRxUBjeyh03t7nKmB8YEYhvntkLBpU0kDOUrtqnSaViJVH4iu1T4tUu7pRO6-Af5obZod3KLQKUR3memJK0eInNWm-G9cFfbHYinoDBgl0exmJP4hQzJW1VdyY7OPyWjenCtkEJvV_43F7RMQ4gTQlRmW5Gay8G4efe6mIkqGA3PNoyP7eXFwu7otFRzom2sPkmipwjI_reA2oMLxSKMINgeu2ZCMjwfE9YtjMtdNHAZ3urFGWS-F1oyB4I7leWEnxjak9jnjaTYKOGlc5pwg_oj2CwBmCRfxWVXxsizbAhVbrXto0gQgLRTuZIDQw4gZnH3nVY3zOpJ_2OErVgnLdsqoP7QNCIDziWJWhmmM2sCjOObDkO9q5ViKjDgh5zclboADMLrpfAXKMUVZyFDlXI9fmm09UWi1zsH_VMwFbcgPnWYWcNltCV8o0urWcFHVyzEQuhYpnaGxvXPvdOexcfhcfnJKxLpE0jIPd3YOsmK-6mWrQBrc0vC8Hgh0b0ZR7Yz2RZlwA8yHuZd9HF5FLRMep_nqmAi_Ma2axIs4QAzxpFoVUO1cExXbpBAj-VSLeyCsSY1cpbx0lEvt6yVdyTDk1UtpWotaY1B2j9JI9A0_mGiwU1neWdjpN633ZLafQ7MTfb6iFbPcZMxr19KTbSG0i64U9mXAm31NxWxynzVMUWe39OQF_9SNzFMcWDI_Ip7H0LzYloqDk2bgTDfMctMvq_xw3M4ZADSghBI-WzFbGgYwwRySNPp8YQj9u9b3l0A7M02HQpHbVt6ddIJxJi2z45VNNtVXdlSevIU52xMImgNn3HP4gZlhboLmi_ft7v1LVytIC_goZth5ZpXeHLU_MDMOAeJMGFublnkaEydGAdZ3SVU1mevfy65G_y-oKScCEPYEsMh37pec1F2pvpGq_IxKyG1ZtU2Bri_YgNgmrJeC1MDRY8s6TtJeFLAIFktiANxvw-7_0fAZLRjZOR19HmNo3EfvLjH3lx_i8TbinJ9TPPdt34mfCG6WFl6FUnhe-cguvANWi_rA3avAtY0VKD6Dovwx1mdLE77Y3D_RM4KB46OgHRcKx1X55DLvy-_-wnCS94ddMfVK8N7oo3iwr0HKCH5tgja0zIljVozW9EIcnxpOiDLijNKnzxBeUgjPSDi9PmWlt713WYFmQpJwfL2zMxGDJkdV7bPAruALRKgAuv64_MjArUqmnDvBNPI6F6_w-7PKF1xVPltz-vm1NOJRGlwX22hMY73HalbQV9-VJrylvBNyRa-jL2QOSa8ays1rIOh41hMzcx7JGbVcpQdszIp9sW1gCgxL6UWOKnKUwcRscVHeOiV6oa5rVrJ2IIIt3RTwxSQZR5zhGERb4RUamFYqDQn5Xa7VU_2CxrWahZHhBoHM9HfrigFMBft-8oXzKqXQj6oDOMwvLrFp_RbndjdetpmdQOzwfRRHSCDTUaVk-CBTHT7ERy3IanJT9_dyu06coDPcSmJucs71l9EXNcEw4HfWbKY2qTI0VAJZKRzvxH-A9nFct_QoDyYGpe-UwcrCvS7aTGXITGV9z1NUKo-a9j8RWwoGDvXqFh-TnbB56faW021XMYH31trBru-BFJSMP0xbX5dhPKqH2Z_TVzPHTWVMa8c-U60rYrMGcSYnai6x_5VAITbOxey1WUM3A_1hj-UJhJUtnlSNVIMRIMvZRHUYrDK3Qp3-0RPFVcI3lP53X2kEZWqFcaCZ_5tmJs217r5YWAWOPeb8J6_eE67GBKyn8FNvcw3On2zTF4t3Jd0xx8KcmNDITS0h8vpL9tJ2hcp3O25kyGgus6FTQPMPrK331ViDXtQTC78x5i_UEvcZZKsm_BHMO0rAYyNN4wZ7cpipMWuZCPmgTizzZ_CyB99nfYngIis_K-ItTroCs79iBfZhKqNETBz8C11Z2lTkdZcBAAtcHUalzTSchJ55GP9-XXiUwAg2dSXjZ6J_fUdIsR2u-U6BdOle82RlojnrBWQNkWKxohoSJneYb5eqIxZDhQKT887ynqOlZ_fOZGUJ8OJF7AaCoM_m5QWKOmuVg3J09BnsPMmOgJT)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaTylheLyJk4qsxmaEdAZkh2CRnZGD_x5zI23cBo6OrXGRp7MqQfFRO68zEDfFBnAjRmPn4qyLkB8lKEmtWUNwsTdrA3Xg)

**sync_file_range** () permits fine control when synchronizing the open file referred to by the file descriptor *fd* with disk.

*offset* is the starting byte of the file range to be synchronized. *nbytes* specifies the length of the range to be synchronized, in bytes; if *nbytes* is zero, then all bytes from *offset* through to the end of file are synchronized. Synchronization is in units of the system page size: *offset* is rounded down to a page boundary; *(offset+nbytes-1)* is rounded up to a page boundary.

The *flags* bit-mask argument can include any of the following values:

**SYNC_FILE_RANGE_WAIT_BEFORE**
: Wait upon write-out of all pages in the specified range that have already been submitted to the device driver for write-out before performing any write.

**SYNC_FILE_RANGE_WRITE**
: Initiate write-out of all dirty pages in the specified range which are not presently submitted write-out. Note that even this may block if you attempt to write more than request queue size.

**SYNC_FILE_RANGE_WAIT_AFTER**
: Wait upon write-out of all pages in the range after performing any write.

Specifying *flags* as 0 is permitted, as a no-op.

**Warning**

This system call is extremely dangerous and should not be used in portable programs. None of these operations writes out the file's metadata. Therefore, unless the application is strictly performing overwrites of already-instantiated disk blocks, there are no guarantees that the data will be available after a crash. There is no user interface to know if a write is purely an overwrite. On file systems using copy-on-write semantics (e.g., *btrfs* ) an overwrite of existing allocated blocks is impossible. When writing into preallocated space, many file systems also require calls into the block allocator, which this system call does not sync out to disk. This system call does not flush disk write caches and thus does not provide any data integrity on systems with volatile disk write caches.

**Some details**

**SYNC_FILE_RANGE_WAIT_BEFORE** and **SYNC_FILE_RANGE_WAIT_AFTER** will detect any I/O errors or **ENOSPC** conditions and will return these to the caller.

Useful combinations of the *flags* bits are:
**SYNC_FILE_RANGE_WAIT_BEFORE | SYNC_FILE_RANGE_WRITE**
: Ensures that all pages in the specified range which were dirty when **sync_file_range** () was called are placed under write-out. This is a start-write-for-data-integrity operation.

**SYNC_FILE_RANGE_WRITE**
: Start write-out of all dirty pages in the specified range which are not presently under write-out. This is an asynchronous flush-to-disk operation. This is not suitable for data integrity operations.

**SYNC_FILE_RANGE_WAIT_BEFORE** (or **SYNC_FILE_RANGE_WAIT_AFTER** )
: Wait for completion of write-out of all pages in the specified range. This can be used after an earlier **SYNC_FILE_RANGE_WAIT_BEFORE | SYNC_FILE_RANGE_WRITE** operation to wait for completion of that operation, and obtain its result.

**SYNC_FILE_RANGE_WAIT_BEFORE | SYNC_FILE_RANGE_WRITE | SYNC_FILE_RANGE_WAIT_AFTER**
: This is a write-for-data-integrity operation that will ensure that all pages in the specified range which were dirty when **sync_file_range** () was called are committed to disk.

## Return Value

On success, **sync_file_range** () returns 0; on failure -1 is returned and *errno* is set to indicate the error.

## Errors

**EBADF**

*fd* is not a valid file descriptor.

**EINVAL**

*flags* specifies an invalid bit; or *offset* or *nbytes* is invalid.

**EIO**

I/O error.

**ENOMEM**

Out of memory.

**ENOSPC**

Out of disk space.

**ESPIPE**

*fd* refers to something other than a regular file, a block device, a directory, or a symbolic link.

## Versions

**sync_file_range** () appeared on Linux in kernel 2.6.17.

## Conforming To

This system call is Linux-specific, and should be avoided in portable programs.

## Notes

Some architectures (e.g., PowerPC, ARM) need 64-bit arguments to be aligned in a suitable pair of registers. On such architectures, the call signature of **sync_file_range** () is flawed, since it forces a register to be wasted as padding between the *fd* and *offset* arguments. Therefore, these architectures define a different system call that orders the arguments suitably:

: 
  ```
  int sync_file_range2(int   fd  , unsigned int   flags  ,
                       off64_t   offset  , off64_t   nbytes  );
  ```

The behavior of this system call is otherwise exactly the same as **sync_file_range** ().

A system call with this signature first appeared on the ARM architecture in Linux 2.6.20, with the name **arm_sync_file_range** (). It was renamed in Linux 2.6.22, when the analogous system call was added for PowerPC. On architectures where glibc support is provided, glibc transparently wraps **sync_file_range2** () under the name **sync_file_range** ().

## See Also

**[fdatasync](https://linux.die.net/man/2/fdatasync)** (2), **[fsync](https://linux.die.net/man/2/fsync)** (2), **[msync](https://linux.die.net/man/2/msync)** (2), **[sync](https://linux.die.net/man/2/sync)** (2)

[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskWzxImhxPPgdZnb_NNtzPBFC81IKyAugAavuSTe0Wa0JUbOtXeLEDVl2yBiO5BG9UBs23DkajzKHXY0c2NJDquFYelR4nJdbHo60WFIpoRhHjWE7LwbBJbOeQgv9c-cyyrkJqWExzQ3f9iSvTjQDRQ76IYFH1NTPanC7oiPtS3kzyUpuZdidt3n4r0X0FAw1u1aacz-5ZcB5zG1-YSk8Dt31MjhWBT8hQERoqec9R05xXpXPXTsF6Uwnk0UmhKae5rv2autQCbjmmh5VpMGRFsco0f2796uZqtmAv10ckSaCshaoIhEXS4Ea6oVLc0SVeTS7V82DUt5zt3-HQqji0ovxBKA3zW0pZz4ECeW59QVjGNjTPea5SGhgwWT61e-4tn5YmjJP5RHVjz3fkH_rqf2abePfQ9TbQU5-WLbnQaXREbVsDNvUmLA_0vdgkWaTrUBt3RykJ2P92z9TcErNq4u0ZiiIMpYmvqhh59HP0ASwbDDZoJzzTYSxBCY3IYGZRvtHE4VA4UP_E727xxHquOemNeUu4Hi75la8843YQUsLjsgxkLolesO9xwDJMerzFqrRQofljOSs6_93hkIVlLSqNAMK4RVs8qQh_4E_HRJE6ghr7c-aj4ERcLsOcU-PM9p7MPITHcf0QemSqTptUvmbhc_ytprzDqr4dFE-zaQDlh7iZCpYvk9IhdCAdj5yr4RjGh0p7CYsZ3a3SSQxNOKkqUeh3WeR58Grfa2R7ipgpMBMgxx4ehV8jgtnyUJRvMt2tRkKPeqYnmETSEkFD9ablNqcbEEIiHoHDk6-C1xrVH8pOKW_c8CobS1oJALMGE8JrJuLFHgTDLx_iND0Yq4W_DxtqfD98x9sHRlN3rUaRWF8g7xOV6a9S0xQBKMkWVzgGfztxcVy7Fr1lA9nhLNAwckvdTLivEr7LfBGg_YPVNFgfnRY6XvkrXEHuhr4xZG5jCSw0iI2d-7XudHaIrzZhCeAu0aNHYvXeShiQpMocQDQXwiCXmi-LjEQyHsSh2M3isc710eqhS9JKUsPDEMpojGkUAPnYkZk8hgqFXoZOhh-3HFgDPQAvK_PjbrUDghirunpyTteAMAocp6fvqnTIbuB8HxMGbKRtX9SEFHzNIsFnpJQ2ibHoTszBKje03mbHSuakUUmWH3S4IrTVcst248wHN43TLhZBUW3KxiB0QGsJtf3w5klTmitr1JXs47eZecKN8RwtqLNJvw9v5lLoMgxhuTl0ZQm96SvJMQFFoxNbTZZOJ79JboOzIP-5EqrrpIJ-gRkXui87SwaU6IFzZZp7gg1-7J2j3altitgJFAmDdiOj62xrX5OG6P2WbpJb2hqblTJIR6BGyhEt9ZX1A1DD6CC7dGp2RBUR41ijjlSuOiwco5ROxUvHwOy3zXKHmi4eCtGUvb7vv58NRGBSZs_wiRectz4bl2oWTEeERDSO5D5h0665VMQk7TxBCG34Hdp_84IsoIlDVM8Qnsg7Gve24TVATbnCb0RNVq1iQG9hkbELJ7PnfYQTRyj9mhTWnW26c3CQJGAa_GGXUJ3ovAeCSVsrWhysyHFexAgal8Eyd-tTVUDS6AsK1ujQncXRQnxJaHJMQ5Mv4I16tLZ96sFiVV6flr6pxCuAWM0RYgLTZczO3QcFeoGV2CMplSV2_FPKkradhMWJRKqNRmCAVI26eN9a_H-3Oj1dtGwX3X8N_lHZZCYF6a89XgP1PNd_QtcA0O1gqC8n8U629jhVCcYF48nfCdkMqFImWaOHtskN4L5aBUAqdZrlXEV_WrY6-58bJ32nz98DgDdUZsY9yFa0c2s54R5-foo5Ipt3gElL24oKfrh-pveMFWjJahdNUoW1lqrOEy7mWBvpVZMwWkOfN-lZ_rtPQfb5nhyzEUHFKEO81_cEoJ4XngHiBgyJ4PE2zG6R2EVz4L9_UDUFx2Icv7OMBEt2nwRFApVwHM8G1i_oYCBCQCrohz3RuZI27zP7tgvB4A1VSCrM_F5yoVHeY4GP9sCHVAXxZcLfB0rUziNFc59cCW9wTu6tcZQwre6khbVltGVsqGcrtcEFzcqOnEqhDeWLbf_lKf6IVJvFkDW29y8etgaoP10RFC3DiDckiC4gAJYPyLYj4dOkWnDbh2CuDzrkb0swK4qGuOoyTvKMY67HEmAjbEHv8wPSqTz3QfIzF0KLzvG5GFb1DYyAPrbjvkG5K62jxxNToBWXx4rElRQaQxcaWE-VA_s8htonjeR5HACAs5pf2wZplSNUaNVQDZqugqpitp17StQAggTXHGur8PocKO3lkH2dlNdBX201iz9XVwyhlhm1t2YiyWYc77hGqD6IYoQssqnyrOBc_qVeiU8l65b9bh1MK5nzG4H8CczGK_lrYbRI6EvwHixxwfksZ9JP-OlTcMckH2FwOidcivW30BBA10TOCiAiie1FHPepooCRZo2K3FX8wMN2s&opi=122715837)Learn moreReplayLearn more![](//www.google.com/ads/measurement/l?ebcid=ALh7CaRpozsd4s270GHnkwE6kXPWmUN64-hx08lu2NArkp-NuNy_Nf4TBAB3zXTD_SLBVw7-HHBXjl4WvTKv7UZuGClkLSA9OA)