---
title: cp_sorted_hash_rdlock(3) - Linux man page
source: "https://linux.die.net/man/3/cp_sorted_hash_rdlock"
---

# cp_sorted_hash_rdlock(3) - Linux man page

## Name

cp_sorted_hash_lock, cp_sorted_hash_rdlock, cp_sorted_hash_wrlock, cp_sorted_hash_unlock - acquire / release a lock on an ordered hash table

## Synopsis

[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskV3jDBjMIKs_9h2DHmS7SbBeTW3QFFaLxqJKRISgPU_tUi3afBDcDPO88QUD1Ka6YZmjKtfychSuv_GPS_PG_WGvUvF_nfhBRzbImhg5c6bu8whlRbNNsQEHlnldgpHEjN3hVYPTCS_lf3d42s3UjexVaWBnPjxj5A3X5w2QLF_pRFEFD2Vl23sPzLgKaKORMWvCr-txlXvagIpWcvyJ7MyCKOt6NnK2ItEPXop3dEBQs_5l-ezr3WMniyqlSclIT92Kw47Jl9i3j7Vuln_m4FOc0lnl5YJuSDHn4bPFnAKm0myza6gDAQAwaMd8nJTY8PZW08S8gHvpw8-RHwQGzkIBO-N4Rfk7JGOZnP5bGUD73qqXxtoB_sGh3-x1I-fGrjYTnuDEhod9qxtRPAyOzPKAzPdyX97gx1Rc3JkjN_Rh-CKMCDWKYPeReYmOuEVtRuuy6Yvyj-0qfiSUj1jjdPQ-0TxxzcnBNG4b0q-0NkVVDijscfDLo3glWh-FZdshdGBl4hZeQq1Pxz4oIbm0dLJd2PJX3Avk0uTpm0LcaGjQ5jixjIFfjubSnThDSMgykfBiQgqDuQNh7AKxHAFce9N4mVcyazJebPtbUNY3Ght6rg2L0PSJGk63_VtNn0-35jKJQfiExPRWjfbdpu5Uog3YMpENhiD8c62O5rHLMGFCDBwPEdV7p9vkbahuuGuPQnjE1jjHTlh1vnh-_rxu2LhSs4bKvkMyeaAzwNZrh2C5L_rN02jAjYashTTR9aOwwGBiKCPpfajyx-VIoUGlQ6CvROWcTUQddBONkx3id3KJFbj0FHGLR-e7kaVKdbPfeQ3_SVHK6e5HRN0T-6YGjiehat40lj8aKWD5CtYQ6dJwxf-ZYsZvWR2BNqkB00ELcr-nVSbNh5K5O2Ruw1z00DkcBfuufFZV9bcKWNDhHTex0WaJQ84wGGw5hFeDTEfE2vtiws5zEn-15m5rRwu-rOER-4eM-I3H0mt5nR8VwIwZlvcsbkuSZKyQllXe1gNE87MKzLen2G2MBvj1SUD4vcoHGwaUNAAaTI5AZ75_36ue-RmCMm47TuQESP3joVmNSfKFgX1UWTObvgHjfPXUJ0GqY6yRX_41xI23FthU_yU0IwF8YcP3I75OReumVA9DnP0Qec4vLetoj26p127yPbn-qyamJJw8AHVGhSvrvm1kvgUhrF835yyUrRL6gqS11ZTwSZHNkmqy36JmXu6bQT2NwBry_0lKFgZ0xKE57k4GpEjqoNfaQPdURPcDQbnqwHSVIEViJ7IjPD2Y9sS9-zqu2MJbkWT04tz8R-rW12sGZ_KOblGRvcctVgJrvdagrhXD3P40RA1T5DOFxktoypBjXXtwaamp4sHJ2hLjIy-lnzOJFJAsq6GANg6B39OHzWQ9nHrHXuEV9L1HDSrli54xnjUMs9IbxfMlWx6bH2VDm_l7k4qI_UjiFK0s-FA8aFPmb6fHkWZKlDOdugOxtQjte8NV45bnOEiXtmrKm4GiQN-kREn7htCtbt8KPHIlbwS5oafPWgAkSNYcogFbzAWaPYeP1fx_Bn996PCJwMFzf_HIYv9zjeZyS4DOvhnAjCHB4r-Kfto7l5Db9eb_o8iK5RsiYMv4KPDn9FHuPgqrTgWsDTQDFMK_Yy6KS9-NhSfGBKiX_T9HH44IowrCi4ieDhZvQQ7M1MbpeTuiPsxBrD9x54_JdfrQ57OXZkuoGUq5lYiBzXzf1R7LphOrQ9gQu4Tg-ndPQFOI-ux0VjCtNcc5JZB5Qr9UytYcNC9HW9AD-IrKPz1Z7O1x2RBnCHGgyoWU2miL1WuqRIOo_dJgNAHqeOmTGDH7ZH75Fo5cKAwEFuJzjWtvSEZb3NZ2g2AFCYu3dt6cypWERW6kbECA5FLX9rUTpLPlEj2h4VqoeXyzhl7zNkBQFFV5007T2mlp6hzhUJ9qNuSwFQW_U3DP9AQ4yUucEELUY9HDUXutpT4l_yK_4fVYIqwPf7VQecxS68Flw6k1Gjkt-5fvb0zaLGJXwFfi3lS4AJAlbe1dId3tNGsJRZyllpkjF74vQ4irmypT46pPEzgoy_IdAMm2NedSBa-fHAeUNqgndfraLncfL7VVJhUCuqZaOkhnUIu1RR8OsE7QFa4YggQJMZGNAa0jwO8q6WxUkd0Q_OLXZEPEgZJaULh6Pkot5snNdSS3o0WVctYPVFu1uNqT_J_FlUORPHdanllX87CUgvfmq5G2RJevPk5yhDQnA-zyfGF1ysBXDxqav_3uzoOgXpfafzOe5ULMfZoIt1pMXchM9XPZ6pwo3f-RluNShuGYUpAO8nFmwmnre82n7ngpQ3xxWp4a2whOehG3IkHDh5uJXV1h_jsNMilzMsiAcqza5R2IEw85wDcRLKSL2Z-aPXhXSJkeXfENeehtqJC0gJ71vwZygzN24DBM-MHCB-nck4reT3YTN2zlterq7eQvw48-fTf0QjfEQ&opi=122715837)Learn moreReplayLearn more #include <cprops/sorted_hash.h>

**int cp_sorted_hash_lock(cp_sorted_hash *** *table* **, int** *type* **);**  
**int cp_sorted_hash_rdlock(cp_sorted_hash *** *table* **);**  
**int cp_sorted_hash_wrlock(cp_sorted_hash *** *table* **);**  
**int cp_sorted_hash_unlock(cp_sorted_hash *** *table* **);**

## Description

**cp_sorted_hash_lock** locks the table for reading if *type* is **COLLECTION_LOCK_READ** or for writing if *type* is **COLLECTION_LOCK_WRITE** . The table mode may not have **COLLECTION_MODE_NOSYNC** set prior to locking. Explicit locking isn't required for single table operations (insertion, retrieval, deletion) which perform locking on their own but rather for transaction-like operations. To prevent other threads from accessing the table while performing a series of mapping insertion, removal and lookup operations, the table must be explicitly locked first. Tree operation functions will not attempt locking if the current thread owns the table lock. This prevents deadlocks but leaves the responsibility for using the correct kind of locking with the application: if there's any possibility the application could change the table structure in the transaction, the table must be write locked. Actions which change the table structure are insertion and deletion, and, in the case of splay tables, lookups as well. The cp_sorted_hash_callback functions however scan the table structure without changing mapping ordering and could be read-locked.

Calls to **cp_sorted_hash_lock** must be coupled with calls to **cp_sorted_hash_unlock** after the operation is completed.

**cp_sorted_hash_rdlock(table)** is a synonym for cp_sorted_hash_lock(table, COLLECTION_LOCK_READ).  
**cp_sorted_hash_wrlock(table)** is a synonym for cp_sorted_hash_lock(table, COLLECTION_LOCK_WRITE).

## Return Value

**cp_sorted_hash_lock** , **cp_sorted_hash_rdlock** and **cp_sorted_hash_wrlock** return 0 on success, EINVAL if COLLECTION_MODE_NOSYNC is set or -1 if locking fails.  
**cp_sorted_hash_unlock** returns 0 on success or -1 if unlocking fails.

## See Also

***[cp_hashtable](https://linux.die.net/man/3/cp_hashtable)** (3)* , ***[cp_sorted_hash_create](https://linux.die.net/man/3/cp_sorted_hash_create)** (3)* , ***[cp_sorted_hash_insert](https://linux.die.net/man/3/cp_sorted_hash_insert)** (3)* , ***[cp_sorted_hash_set_mode](https://linux.die.net/man/3/cp_sorted_hash_set_mode)** (3)*