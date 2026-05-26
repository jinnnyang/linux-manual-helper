---
title: "madvise(2): give advice about use of memory - Linux man page"
source: "https://linux.die.net/man/2/madvise"
---

# madvise(2) - Linux man page

## Name

madvise - give advice about use of memory

## Synopsis

**#include <[sys/mman.h](https://linux.die.net/include/sys/mman.h)>**

**int madvise(void *** *addr* **, size_t** *length* **, int** *advice* **);**

Feature Test Macro Requirements for glibc (see **[feature_test_macros](https://linux.die.net/man/7/feature_test_macros)** (7)):

**madvise** (): _BSD_SOURCE

## Description

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&[](https://googleads.g.doubleclick.net/aclk?sa=l&ai=CE0o9DsgBateEOOel_tMPpsDgyQai1oauhgHbquTe_BDAjbcBEAEgh4n1AWCJi8SE9BOgAdHA8rACyAEBqQJgK_S_ir-DPqgDAcgDywSqBNgBT9ChdvR7iBXK3wvm1HdqzRn0H3advmnrgZX91j7-Tr-IK-9ESIHSslyhnzls9Ilgk7FrHbl8z4cXj9_gioBbAcHheMIKLskubizZ0w6QmURHvW8GzAKHY9gd4--gMQOfUdtIRD_bDSzHgWU2vf1ydtdjatr-ZGDInc8OGyPm2_GYZkqfoPCZNUnvlqCGQXCN1xDaOQVcP-vx-OB06ZxnUmenOZ2kGXmrHYNWdG10s35pRwLIouiTxnpqFs49lgFuOYgeqoez7bXYN70EHIU9RS5TOS-OxCzIwATO-IWl9wKIBY_5neomoAYCgAeXv43PAagHp8yxAqgH4tixAqgHpr4bqAfMzrECqAfz0RuoB5bYG6gHqpuxAqgHjs4bqAeT2BuoB_DgG6gH7paxAqgH_p6xAqgHr76xAqgH1ckbqAfZtrECqAeaBqgH_56xAqgH35-xAqgH-MKxAqgH-8KxAqgHwsixAtgHAdIIMQiAYRABGJ8DMgiKgoCAgICACDoPgECAwICAgICogAKog4AQSL39wTpYysSS95qxlAOxCZ25ziazGLHIgAoBigpYaHR0cHM6Ly93d3cuYWFwYW5lbC5jb20vaW5kZXhfdHVpZ3Vhbmcydmlldy5odG1sP2dhZF9zb3VyY2U9NSZnYWRfY2FtcGFpZ25pZD0xMDQyMzMzNjA3OZgLAcgLAeALAaIMA5ABAaoNAkpQyA0B6g0TCPTPlveasZQDFeeSfwQdJiA4afANAogOCdgTCogUDtAVAZgWAcoWAgoA-BYBgBcBshcQGAEqCjE4NjI3Nzk2NDJQBroXAjgBqhgXCQAAAABAU_lAEgoxODYyNzc5NjQyGAGyGAkSAvBZGAIiAQDQGAHCGQIIAQ&ae=1&gclid=EAIaIQobChMI18OW95qxlAMV55J_BB0mIDhpEAEYASAAEgLmF_D_BwE&num=1&cid=CAQS0QEABaugfWpDdam_I27KiGu-3PdK2GE_F3oE-BLdhHabYE1iwDWq-jRax93hh1YIWX7n8XB0OgYpBR7f7xgnRzYx16oqWYg9mffVJMEhxZ5EvCVfGD0VbFiiS2bEHy6NKd2EYvw0n8-VI9b6rXdRTxczenTXeNAbJuo9rKIH_X2pMzluoOpdGPnKBFGxd0ah1plqfx-TFhwrYejxGuaq3jqpZgUOUddyoGqbXrl5Ju4a9J1gDK8TbPM4EzO2NKLHdX8mdcsm9GD3gfIx5dIlN9oykRgB&sig=AOD64_1kkR_TiKGb1tDZDfUXtI7thEZXCg&client=ca-pub-5823754184406795&rf=1&nb=2&adurl=https://www.aapanel.com/index-sub-view.html%3Fhttps://www.aapanel.com/index_tuiguang2view.html%26gad_source%3D5%26gad_campaignid%3D10423336079%26gclid%3DEAIaIQobChMI18OW95qxlAMV55J_BB0mIDhpEAEYASAAEgLmF_D_BwE)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskVm0yOj4ZNTiwbEiZKkg64a-ErLW7wcu9TArBcvVM3XHdghbKS-diYGmwyxhmDLL3RBeL1TCzyopl1MUF3CrSyoYZXq9tvCFmtEpUU3jMxmugDAyhPJjtHJLhHJl9We1vz6WPyxDSq3-mzbAzyedY-mp3xnbV_17rZvuBk2Cg-gmG3UyUGlU04nUXsaxQNVJ33jAacmhmS-wFzBrnIsn9W1kbAHPdsxd2so-4n43rkmKd79g2WGqriNCRtx92fNVVv74nGIpqjtald7bp9WVdtj2uRCvUhvwnviBQixfwQ4_4qqdzYA6B1qqx7bswCNwD1a7yCHFs9YrW9qSH_v_rBq72_WIxyfD8rEDUfY0pLpe3AQ9Fq6mq46_omIN_G5uYFBwKuFVXdA0nfW5pXby5DjxWuXx2-QjE2qiPPQ3u4svmII_hzhPKExco-lUr8NcFuKfUZ7SmBhLLAr8-38iTRo3eI-Vg6xXg-iC79gA9pKcuZ3IixO-4Tv389WlFVZftp6b1JEe6d1L9rR30X4UJhmMilzP83sB3J0931G9uoXFvgj31buTFZo5Nkn8iRxIw9Gb3hHPeztBDivOk3qtjzk7I3WeCRV7LOCEYVUZeTcOhHtwuANACgt6Y4F37s-ZyOG-7a_-Z56N7nG_cvEI2pgn1VU2pwcGPOjBXHVWqTtUJ_X8wiCg72KG5H-9oNqZ5xtygviNa7P4w4Pw9jt97KU6bO4HC9wPPdyFiz7wQFw6Dg9EAapTVndCb45Dy1LdIuJy8VB22yKKGL7iA1G0BWHdTG4WLY_EF4kht_jneFQjX-3aqPgIanAjoL8l8U1sw2qL_0g6iKx48nPXZwTZQLoM6_BL6VH51qt5UJ3C09zCdDiS5bPI_LG6-20096KmxSAz9kSR_wI5_UVO-s_o5DPVjDtIdZSlQn_b0ddKx6kSlQrizCUCxWhxOx2ADvDzImrC2BdvyFGULuSCd4s55MOTruCZJL4aSY0_WhTnGR8B1ymYMAnG1ao71ufwZZZKuy_BW_oEo0rLljapLFExlWITYDTW1f6QIrRI-10_yW4eUPycDw72-yjlxb7xF-yj5ou-x-dwFHzWcoXUCaoB6T_yizvA_E5kXCCkqlgtdS6v0g5nzzDcxP-o7kCnnK0djFao_PbQcruLMMS8YwEucBjf7FeQvyddNF8QYEAdgIgmaz3Vd2Jl3rJAD9KjHOqhtTfO5kjBVuLWkpKLaxCfPMyHvtOY1Iknnz7Fyn3hpKVHYrZ_oZ0gbpHtvJXzhOA0ExxvqrSu2w9u3UgqaafMtHSOToSX4N_GtPzhkqVMMGvuOhCnhfLlNSp0X_14nAZ9pg8dW5IzIuSVJcK2Q5opQz0SAwMT9nj3P_G8uEE2qN1KPyJheOy8ygqL0lehiqOMIxnEkvzFlfexxm6f83Ip0gIvuoHQS9AaDh_-qyC7PQ-ESxHMBL6WdtTv6wQfcYT8wNVeGpFHNjfJ8b_Gpir4MIGF_KNO_Chuq3b8gZrlknkpiOUx0EBmSZE0X-u7M9qBwChA-22SW9brBFtmdx5JwoZN0yuTLXCITXduKtJUHeyng_eY_P0fDWCBBtsJhYcESvslm9Yv5hTUh9S3cD2L64OFYrYv-g0hXu6M7q_S2MZGk0thCLy9CoiqehQ7CjRkh3UY6RcgsVlFioyhtZfuQxvt7sBmrhwtRBttehZwbDK2x5kUWnG3TTNSHXpsyI1zdbBO_bwqoDoQ99hPeqiyfJMDPEKXbU-yDqwUbEc1lIYUQjDAx5LSk9L3jZCsmzWmyNy_F3t2tRUj0wnQFS4JwC42nMELL1AJea8y1XbKoULTHaoMP8q92uEKfgWWXPpd5fy_ZD63zdO6bTvP2SEEeX2yveB5slaDxleNT_a0BlDG0Su-xAM9ytWda-ADU5XQxMwOeo9pTAr0hYYy6Fxj_gefSHQ5isrHUVCzBUBbCHBXm7uu8m1Lq5U1MfUKynuDOLMNpt4vYX8yIuWoWZD13bQu6QaLberKRGblrGxm5QgMp6RUsJXnPrC8_rRBCqOx9VqDUtC2Yyt6aqRdhB6_zS-ArBk4_nwW9G1Bwg4jy0D7TtqidtLk2pcmO21046l1npcq8kyjIcIPV-UPucIrechEyrV7sMaa_zu3BGFHXANyNpgWsBi4s3D_Sl9s-Q9gf_9Fji-D8MA4X2uXNVpe2ZhMCkHXbj9O6GCwXvqDhCKt_UpeeH-ls4euef7_3LVv1_on8znYv1jWF2qXCJwG_NAyEPXUS65ZihyMOlvhe4Eac-NxblZ67gBJ-J7wxjKNucxFR2PdEvzmZxq3ZCoJs9xRT8skWbkT0lHIHICyenKdX0c4hoeLYQvD8JzArkbO81IxQslVMh62KRLqHi7Gs-2-snIjlup6RMb2sA7l819o7SYotNdYExjDHE6kzFiGNbm6ZGhLIEiU8AUViRyavyxRwCLcmClulfdAVo4D4-gcmP0gFmjGMJPIkkmDTBbem2SVw4Y7GFfm4rt6ZeEsCxMPfCfZweizpKk6XBHXn_njR0Cx8tIZfRQ2MwHmZcnLJh4v6XUJHOUU9AtjfpcmAZY_y_se1ufFLS4I-ouU6pEPqtgClSTBsqtmoNbWQ&opi=122715837)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaSj1n8mIJFgUutWb96-_AeYk9Nhg0qlGHvth1eCYH_UZhbPnWl8QEFigdGTVwTLhEElEAjaWcJux5qOuv1qZx_xBKdO_Q)

The **madvise** () system call advises the kernel about how to handle paging input/output in the address range beginning at address *addr* and with size *length* bytes. It allows an application to tell the kernel how it expects to use some mapped or shared memory areas, so that the kernel can choose appropriate read-ahead and caching techniques. This call does not influence the semantics of the application (except in the case of **MADV_DONTNEED** ), but may influence its performance. The kernel is free to ignore the advice.

The advice is indicated in the *advice* argument which can be

**MADV_NORMAL**
: No special treatment. This is the default.

**MADV_RANDOM**
: Expect page references in random order. (Hence, read ahead may be less useful than normally.)

**MADV_SEQUENTIAL**
: Expect page references in sequential order. (Hence, pages in the given range can be aggressively read ahead, and may be freed soon after they are accessed.)

**MADV_WILLNEED**
: Expect access in the near future. (Hence, it might be a good idea to read some pages ahead.)

**MADV_DONTNEED**
: Do not expect access in the near future. (For the time being, the application is finished with the given range, so the kernel can free resources associated with it.) Subsequent accesses of pages in this range will succeed, but will result either in reloading of the memory contents from the underlying mapped file (see **[mmap](https://linux.die.net/man/2/mmap)** (2)) or zero-fill-on-demand pages for mappings without an underlying file.

**MADV_REMOVE** (Since Linux 2.6.16)
: Free up a given range of pages and its associated backing store. Currently, only shmfs/tmpfs supports this; other file systems return with the error **ENOSYS** .

**MADV_DONTFORK** (Since Linux 2.6.16)
: Do not make the pages in this range available to the child after a **[fork](https://linux.die.net/man/2/fork)** (2). This is useful to prevent copy-on-write semantics from changing the physical location of a **page** (s) if the parent writes to it after a **[fork](https://linux.die.net/man/2/fork)** (2). (Such page relocations cause problems for hardware that DMAs into the **page** (s).)

**MADV_DOFORK** (Since Linux 2.6.16)
: Undo the effect of **MADV_DONTFORK** , restoring the default behavior, whereby a mapping is inherited across **[fork](https://linux.die.net/man/2/fork)** (2).

**MADV_HWPOISON** (Since Linux 2.6.32)
: Poison a page and handle it like a hardware memory corruption. This operation is only available for privileged ( **CAP_SYS_ADMIN** ) processes. This operation may result in the calling process receiving a **SIGBUS** and the page being unmapped. This feature is intended for testing of memory error-handling code; it is only available if the kernel was configured with **CONFIG_MEMORY_FAILURE** .

**MADV_SOFT_OFFLINE** (Since Linux 2.6.33)
: Soft offline the pages in the range specified by *addr* and *length* . The memory of each page in the specified range is preserved (i.e., when next accessed, the same content will be visible, but in a new physical page frame), and the original page is offlined (i.e., no longer used, and taken out of normal memory management). The effect of the **MADV_SOFT_OFFLINE** operation is invisible to (i.e., does not change the semantics of) the calling process. This feature is intended for testing of memory error-handling code; it is only available if the kernel was configured with **CONFIG_MEMORY_FAILURE** .

**MADV_MERGEABLE** (since Linux 2.6.32)
: Enable Kernel Samepage Merging (KSM) for the pages in the range specified by *addr* and *length* . The kernel regularly scans those areas of user memory that have been marked as mergeable, looking for pages with identical content. These are replaced by a single write-protected page (which is automatically copied if a process later wants to update the content of the page). KSM only merges private anonymous pages (see **[mmap](https://linux.die.net/man/2/mmap)** (2)). The KSM feature is intended for applications that generate many instances of the same data (e.g., virtualization systems such as KVM). It can consume a lot of processing power; use with care. See the Linux kernel source file *Documentation/vm/ksm.txt* for more details. The **MADV_MERGEABLE** and **MADV_UNMERGEABLE** operations are only available if the kernel was configured with **CONFIG_KSM** .

**MADV_UNMERGEABLE** (since Linux 2.6.32)
: Undo the effect of an earlier **MADV_MERGEABLE** operation on the specified address range; KSM unmerges whatever pages it had merged in the address range specified by *addr* and *length* .

**MADV_HUGEPAGE** (since Linux 2.6.38)
: Enables Transparent Huge Pages (THP) for pages in the range specified by *addr* and *length* . Currently, Transparent Huge Pages only work with private anonymous pages (see **[mmap](https://linux.die.net/man/2/mmap)** (2)). The kernel will regularly scan the areas marked as huge page candidates to replace them with huge pages. The kernel will also allocate huge pages directly when the region is naturally aligned to the huge page size (see **posix_memalign** (2)). This feature is primarily aimed at applications that use large mappings of data and access large regions of that memory at a time (e.g., virtualization systems such as QEMU). It can very easily waste memory (e.g., a 2MB mapping that only ever accesses 1 byte will result in 2MB of wired memory instead of one 4KB page). See the Linux kernel source file *Documentation/vm/transhuge.txt* for more details. The **MADV_HUGEPAGE** and **MADV_NOHUGEPAGE** operations are only available if the kernel was configured with **CONFIG_TRANSPARENT_HUGEPAGE** .

**MADV_NOHUGEPAGE** (since Linux 2.6.38)
: Ensures that memory in the address range specified by *addr* and *length* will not be collapsed into huge pages.

**MADV_DONTDUMP** (since Linux 3.4)
: Exclude from a core dump those pages in the range specified by *addr* and *length* . This is useful in applications that have large areas of memory that are known not to be useful in a core dump. The effect of **MADV_DONTDUMP** takes precedence over the bit mask that is set via the */proc/PID/coredump_filter* file (see **[core](https://linux.die.net/man/5/core)** (5)).

**MADV_DODUMP** (since Linux 3.4)
: Undo the effect of an earlier **MADV_DONTDUMP** .

## Return Value

On success **madvise** () returns zero. On error, it returns -1 and *errno* is set appropriately.

## Errors

**EAGAIN**

A kernel resource was temporarily unavailable.

**EBADF**

The map exists, but the area maps something that isn't a file.

**EINVAL**

This error can occur for the following reasons:
*

The value *len* is negative.

*

*addr* is not page-aligned.

*

*advice* is not a valid value

*

The application is attempting to release locked or shared pages (with **MADV_DONTNEED** ).

*

**MADV_MERGEABLE** or **MADV_UNMERGEABLE** was specified in *advice* , but the kernel was not configured with **CONFIG_KSM** .

**EIO**

(for **MADV_WILLNEED** ) Paging in this area would exceed the
process's maximum resident set size.
**ENOMEM**

(for **MADV_WILLNEED** ) Not enough memory: paging in failed.

**ENOMEM**

Addresses in the specified range are not currently mapped, or are outside the address space of the process.

## Conforming To

POSIX.1b. POSIX.1-2001 describes **[posix_madvise](https://linux.die.net/man/3/posix_madvise)** (3) with constants **POSIX_MADV_NORMAL** , etc., with a behavior close to that described here. There is a similar **[posix_fadvise](https://linux.die.net/man/2/posix_fadvise)** (2) for file access.

**MADV_REMOVE** , **MADV_DONTFORK** , **MADV_DOFORK** , **MADV_HWPOISON** , **MADV_MERGEABLE** , and **MADV_UNMERGEABLE** are Linux-specific.

## Notes

**Linux notes**

The current Linux implementation (2.4.0) views this system call more as a command than as advice and hence may return an error when it cannot do what it usually would do in response to this advice. (See the ERRORS description above.) This is nonstandard behavior.

The Linux implementation requires that the address *addr* be page-aligned, and allows *length* to be zero. If there are some parts of the specified address range that are not mapped, the Linux version of **madvise** () ignores them and applies the call to the rest (but returns **ENOMEM** from the system call, as it should).

## See Also

**[getrlimit](https://linux.die.net/man/2/getrlimit)** (2), **[mincore](https://linux.die.net/man/2/mincore)** (2), **[mmap](https://linux.die.net/man/2/mmap)** (2), **[mprotect](https://linux.die.net/man/2/mprotect)** (2), **[msync](https://linux.die.net/man/2/msync)** (2), **[munmap](https://linux.die.net/man/2/munmap)** (2), **[core](https://linux.die.net/man/5/core)** (5)

## Referenced By

**[capabilities](https://linux.die.net/man/7/capabilities)** (7), **[fadvise](https://linux.die.net/man/2/fadvise)** (2), **[jemalloc](https://linux.die.net/man/3/jemalloc)** (3), **[open](https://linux.die.net/man/2/open)** (2), **[readahead](https://linux.die.net/man/2/readahead)** (2), **[vmtouch](https://linux.die.net/man/8/vmtouch)** (8)