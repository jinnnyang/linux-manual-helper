---
title: sendfile(2) - Linux man page
source: "https://linux.die.net/man/2/sendfile"
---

# sendfile(2) - Linux man page

## Name

sendfile - transfer data between file descriptors

## Synopsis

**#include <[sys/sendfile.h](https://linux.die.net/include/sys/sendfile.h)>**

**ssize_t sendfile(int** *out_fd* **, int** *in_fd* **, off_t * offset ", size_t" " count" );  
**

## **Description**

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&![](https://pagead2.googlesyndication.com/pagead/gen_204?id=xbid&dbm_b=AKAmf-BIlq9D1ro-1qD3apq2Z7pE83usQiRT0iTAaCNZnUQFA3Itpiia4L_0lkGImigSWxEVsnLDJD9JN6Mh-mIY8rNA8wK_Vc2o_QSowObKOMe9HztYmGI)[![Advertisement](https://s0.2mdn.net/simgad/11588681080330171169)](https://ad.doubleclick.net/pcs/click?xai=AKAOjsu-XiQaRZzAZbn9XSs2VgGwBjn-FjYN0TZsNqvspuxntV_d7-f8aN07f1ndtRnZ1EgT9q69zQacDiv9NDXEpx0VSSama01fcYCcS-yMkKHPoLJOkPj_HXamEg1FO28GYBN9neZXOCaWPvUvpo7dj-ssrN0HE1W0bbt48tK2MKWa3tINQNf-6FQ8WvhOg5OwGkNtF5wnhh-WuPrJvo-RV5EkY71_HWGeh8t9gD79W3lBca1g--XeEVzuv6YpUhea5t5WemJve3361iiviT-H0nEolEPJDqxvJYMKFTHUVNPqCeOqiiEgLGPvUGBLYJjjV5qWJd-SvzPpP82fiGalm-btQWuIizGldjGjlPnTlC-50q0B0r3W-wcRTWqoBWSOeK_IS_M323mLZF2ibrWfRrHF2pWgNuDwcFpthAUyoPVMZhXozUd8RAaBLrM6y5VOEzuopadyN7NV269yNYMy_aQ9BSVjAZiDQwRHlhBTM0ds5Tj3CiyRR_35C8rwmBu9pAoeeIG0YqtnH3zH_ZlwNNdFGEAXR7jpnWmm7VFBmYYXWSG97XvldLfUSwBbW1mpwfBskGw5GORvXZ1_gSzKiUTfCSCYi2KVm5SJ5G3GeT-zL2lz24Nrz_3fEKUhbPInyXpVqT8c1J4j-iHJyfkdNiNXvncyN-D5-rzNkv_X1usKWfcJ5u_bw0Z7aOH7C7FCd226bFNHoZKMnsLDyZW1srWertSfNvud1rgMHH8tbDtt9kR8NPoe-xCwdlJhwOb669CbLTn0EEvq33ahAdzdw_Ro0iA6xyQs1Wq-G76ngZLU-J_z71aVYXd1kfud6N97JKX0HP5PCRHl4kPjpiEKmxQgt9FcV5z9NnF-xLTz-IsLAfJIOepwR39RcW0vKtTc9E0EmzqCkrPBoK2DD27PRk8cuY-fkE08zWmRj70olJXW2KI1EhUdsgPJgkt2QTc-qY1iOssw91QvE-bo-0dvwrWZlNeaFqptvdanmlRDWL_Q761Z3tU3IpGZZwlZUd0a_24kBbv9deHhlNF1LcWzA4H5hwUE5CueAGNHTFrPNPl3megl4ruvBbdHaYp4PviuEV4qsdTseb56Ma-EryDkJ7nN-JHRnQ3ykr3gaofF5JSqVTqaQp5rJqK1jeGXdObIfh94GSNETrDjyJjEznyAtvbUgV6Q2R3YFhSsHH9s-L5M7gwwfq95Zz8hR9Zf3St7BIhK7EOgvFawixyLdO2RY9xaGYzFvSbXQvQPRlGr3XZsFEtznBqxPUZ8fu9fsmssBdueM5pGZqHi5TDdf4qmXIx3qQ9JmrW02ZnjYfAY63cGt5990MH4cQCqKnZyz7CJ5q9omAv8hS8nFXXfFCoNqgTIwncQZjFpJge0WCrTocnUsa0rF4YlAqeJp0NM-KnBy2KZVbCxHBudJUCGLvb0Kcv4vZz7FgykWyJQ0RwCTcwskVcIvn35iB4uLhfWdLoKAcunRMvc9t9pZgK9Gsj9_VcoFnWBGewvpOzThrsyJspN7zABPH-own9fv2cQ8aYAvhvRGqcbO-hHaQpHN7oB3zRtw_NtqR672znS5OsVIKcfPHpamrNh-BNvG5mqWhTav1RM4Oqa0VyDOSdXTzItJ_CPAWJixUyZSaaSf8kkXonmjXFvtG4&sai=AMfl-YSz89Yn9l_80Q62bM8SP5j2Hd_JY2wuWENr959luBljehTbvB-NjA3nRkF4Vnb6EQTpvn-hqBov8DrS3ucpisWfsUz-7jqlEMxUI6Vc2EA9XVPL88h9fNfg2Wh3wgBYM6RhTHRqfD3tZxemG-llnOEB3EWcZLd-WJwduBkNy35nmoCmsz-UUg7hQYsWldRKxxWzEq--hXdT0GA0qROszvXXR5YVUiRwHxfDmfaKF-gkgJlonoMl0Ve9Nm9RbP20KDjsMOUIJlU0g1Q9suLnfidNffrPpVmxeRXLg-ysUP1AlQbLE1zBnTUxUwiDMzAR7p0ruMuJoGOIWPa5_0t58M2cIrUMMR67GshMA4JIFzJQc6J9DyorWqL-mAjhTCo0aU6Q2Cl1rm6eZX6AiTy-pjmFc45ShN2KJ6-XTSTEQeIBrGxF2q0sdwafSE3yggX3RWDik6-GCpPZoIRy3znl1aWZGnMQzSJ_4dMOIJfeQvtEG8pzzcp_lD33niPWYVL4wyTnHBevDyTT5f5D6MKK-Nf7GAkDwJ9RM9Awzgj3SQQOT6HfSPhcy0C52R8grl87q7yQeOQ7U424auuGw-4Q3ZWtQ1dpByfy--H_0JJkqbpq4jfFgqqzb1CJBCZizQvWsiH8_tOhru4hu8QHcSyepnRuDyRiO8xgZUl2grsA6_xLsT_aQmkuVvtmXfxUvKkrhqYY1NDVP7rloy3yXBG0ZxGzEu16LW4v4W_pP2Afrr-BdnQIxBGWK3Hkkx9s41v4TNs&sig=Cg0ArKJSzAbOq_98n9kt&fbs_aeid=%5Bgw_fbsaeid%5D&crd=aHR0cHM6Ly9oZW5yLm5s&urlfix=1&adurl=https://henr.nl/van-ai-idee-naar-implementatie/%3Fdclid%3D%25edclid!%26gad_source%3D7%26gad_campaignid%3D23817214457)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskUZWqzDGny2HyILY4qMBQPJcUmJ7BcCWZ_QCJyN5wa6de6svMsdNp0ZH00vhYTgR144_SXLffUNuotI8a7GNoM9B4mqE1yvLcVMDLDaLgaWeR0SkaU1t72zyDgR3WnDV_lstfb-LxQ1VDW4-sTKzAaBGiXRf_QYmwmIWdPFDKX7093mRuIoMP35r6-LEqd8Z8deiQMm7ov63FpzBvQxPCWRaO7xAgsr2d3hXLFYrPa68Jri3oJUouFOAn21Rx6ypsNqraEO5iAMDoXC8IQDz0vUFrSGOvnxxAOhzr-Basnl_GhAiEaf9_2ITeK_nMxwlJveht4TLQZo6JINUMVrhi9UfxIhJzHlb-MHsJ0btyBZFl6c3XT2WtSQiZfBRwug4EVtJ_GwN_kxkmomxOREM7IQ8w69aOQwWRorvLVkV9bTh3RnxzpoS6XImRaq5VS18fqr998dTpS7bbPVIZw9fpISies3AbIpngk_I_vHmap8TMifAjTFTAh1uJJCr17zdOh-Nlh377VWT3k07bnkdKCsNrR5QRztEh87rKN2eL700UWwaZrzX_-57YDZI5E-qOwh1bOXbL-McgA5rguluTd-nohAWN05H3I3a2GXcnIeqZ2V3jRN1j9LUSPwTU72nHTf6nbjwQxiFBYtZZKonrGAMtncT-tCLTuATL-onwdybtT0TnZaaTFz7O8WUCpf4BAl6HuftB1fKCd-Tc8LtDwqCpvb53AFpvgXFjgyhpPa52fI2xJe0czLKwpCVqqm7mgvFjUGcn93twTAdQAztkJBuVX3s9t7vsbXSd5NmEFYhFQjEgTp88Xi-e9Nxk_3r5Z_85dyV8slrBkm5Y9W3KkSlB0_NqcJG1lkz_SIxUtbfXiWGZqSeMIUIgVO_DLulTjPcakfljQJU0ZIfbicSudievuPDadLcRXwA_Mb0coEnm8_aiGVyfAPQ5_U-kTwV1TSGF9-3DyLmYDcnr2JcqPX2iJ8zuMyVJ4PMJjlx8SxIuh-FI7h3FPJZBdcLHfuA0aqSJBHUZMI0MOZKCkn69VgxiwFnLGNiwfrhGMi_ZjK3z-2i1gqFL7Wg6uO3JQ46w-iBoDfIJjVkY6QsBCz5Hy3ty-i-oOUF1OZDJuFoQmmaPQv1Ceo9d5Fq5l5EmEFQD7ZswppeTkFnDkR3hF3kZmsv-enDyvEku04KAaKdn-earwS918w1jzGIc5hNHZIyykvGfVZA_ZNa5AOfw9yUc1yXNP88NJ-0-WngnkPOG6gCCBJC2TOwqW1MY2aT64nWtdtqQmbgjhIAnJK_tSw8O7gVxW7CylkVx22VwVIhKpHgC9hlaq_04oT11vgQH-5ve2gBSuGf3Ke5rKJXmwzqHXescDJz17QNZLBNuTLwGnARTquprOPID-Bby84xKYLahZBwUUD251ElNBdE144xrodVRQdVYuhZzZujWhtfCXQmHjWdfzGIhhUAnV37DRpskIVtxRwsI6sI4nAK-ef8nGmC5JoMUh_b0C5_wroRfYHv9NVIhX01JphU0f3uazDE4R4ZzVXYSDaL7jxC-dDOyyToPp-5jHT1E-R0FnKeOxMcZp6quPNfl1z7Z8tIb28fAuXfkLrlJG3cVl7iyvOW6oNhpEFN15-PuTl1ajyi-v1C9Ze2PkFdZHr7zq66Zsn9SyLeqhL_EvN8orfuRcl3K-2x1m56bv6UavpCG5yZmxYsqHyjMifJtrk0tIML6bMNhWL5dCXC8-lnamgsoHhwpRcTLGb93hnMsSGorQCbm2-XLiDzCMSnxetXNzshJ_aaUPHO7X76uOylRCbMMrLz2q1_uIwbvzGXIO_IsrLBnKIyGdaWHUqmBe1q33inHOLDESYuT0vZhIn_-mLOvhbK57vQCojGlHkrbtC28hsFrVcvSysI5m5tWHMr7sC_2hmA84UxJ630uq7HboK4L8YBc44CEmj1EhT5ynIjsuUaQcLY3nu3wH7SxoItxUxsqUMDNtQIQf38xHuel3xIYjch0BcYaPws953E1R-VeKjpCfLjBPTpP7H2sUy3GUZmYDn0Pre5O3LEN7_GvdNDFZVcF9GQyN_VHK_JW-Q4M7VK3HTApOmUMOrEEQzfN8qHfv6oXc9_O3m9r1AR_0IJouMRVNaj7LRAwblt3XAwQ-uSKCn3AcTeE0_BsdBUv3iaFh6ot0EgcCQaK4EQGwHwPqFy_8uAoze4qCFY33ALd-dVFFGgd8LVj7zOsg1a4-ETgSZxKgd4SmSiVEi9Mco2WFxIc-rpM42oBVKfIf6tewQsX8I-S2aHaIKe6NT_z8DstiakAOdZR6DGmCLabk)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaQCRDqxFPU-U70kBemRRCo6gOMA3xN7qxP0qSDlkBmPPuisUkU3Yw0NyMFSpbz0JIY5Alw44FpvDw7mGBxe1IJX7xY6yA) **sendfile() copies data between one file descriptor and another. Because this copying is done within the kernel, sendfile() is more efficient than the combination of ***[read](https://linux.die.net/man/2/read)** (2)* and ***[write](https://linux.die.net/man/2/write)** (2)* , which would require transferring data to and from user space.**

*in_fd* should be a file descriptor opened for reading and *out_fd* should be a descriptor opened for writing.

If *offset* is not NULL, then it points to a variable holding the file offset from which **sendfile** () will start reading data from *in_fd* . When **sendfile** () returns, this variable will be set to the offset of the byte following the last byte that was read. If *offset* is not NULL, then **sendfile** () does not modify the current file offset of *in_fd* ; otherwise the current file offset is adjusted to reflect the number of bytes read from *in_fd* .

If *offset* is NULL, then data will be read from *in_fd* starting at the current file offset, and the file offset will be updated by the call.

*count* is the number of bytes to copy between the file descriptors.

The *in_fd* argument must correspond to a file which supports ***[mmap](https://linux.die.net/man/2/mmap)** (2)* -like operations (i.e., it cannot be a socket).

In Linux kernels before 2.6.33, *out_fd* must refer to a socket. Since Linux 2.6.33 it can be any file. If it is a regular file, then **sendfile** () changes the file offset appropriately.

## Return Value

If the transfer was successful, the number of bytes written to *out_fd* is returned. On error, -1 is returned, and *errno* is set appropriately.

## Errors

**EAGAIN**
: Nonblocking I/O has been selected using **O_NONBLOCK** and the write would block.

**EBADF**
: The input file was not opened for reading or the output file was not opened for writing.

**EFAULT**
: Bad address.

**EINVAL**
: Descriptor is not valid or locked, or an ***[mmap](https://linux.die.net/man/2/mmap)** (2)* -like operation is not available for *in_fd* .

**EIO**
: Unspecified error while reading from *in_fd* .

**ENOMEM**
: Insufficient memory to read from *in_fd* .

## Versions

**sendfile** () is a new feature in Linux 2.2. The include file *<[sys/sendfile.h](https://linux.die.net/include/sys/sendfile.h)>* is present since glibc 2.1.

## Conforming to

Not specified in POSIX.1-2001, or other standards.

Other UNIX systems implement **sendfile** () with different semantics and prototypes. It should not be used in portable programs.

## Notes

If you plan to use **sendfile** () for sending files to a TCP socket, but need to send some header data in front of the file contents, you will find it useful to employ the **TCP_CORK** option, described in ***[tcp](https://linux.die.net/man/7/tcp)** (7)* , to minimize the number of packets and to tune performance.

In Linux 2.4 and earlier, *out_fd* could also refer to a regular file, and **sendfile** () changed the current offset of that file.

The original Linux **sendfile** () system call was not designed to handle large file offsets. Consequently, Linux 2.4 added **sendfile64** (), with a wider type for the *offset* argument. The glibc **sendfile** () wrapper function transparently deals with the kernel differences.

Applications may wish to fall back to ***[read](https://linux.die.net/man/2/read)** (2)* / ***[write](https://linux.die.net/man/2/write)** (2)* in the case where **sendfile** () fails with **EINVAL** or **ENOSYS** .

The Linux-specific ***[splice](https://linux.die.net/man/2/splice)** (2)* call supports transferring data between arbitrary files (e.g., a pair of sockets).

## See Also

***[mmap](https://linux.die.net/man/2/mmap)** (2)* , ***[open](https://linux.die.net/man/2/open)** (2)* , ***[socket](https://linux.die.net/man/2/socket)** (2)* , ***[splice](https://linux.die.net/man/2/splice)** (2)*

## Referenced By

**[send](https://linux.die.net/man/2/send)** (2), **[socket](https://linux.die.net/man/7/socket)** (7)