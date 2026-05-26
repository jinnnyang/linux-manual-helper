---
title: "pgmtopbm(1): convert PGM image to PBM - Linux man page"
source: "https://linux.die.net/man/1/pgmtopbm"
---

# pgmtopbm(1) - Linux man page

## Name

pgmtopbm - convert a PGM image to PBM

## Synopsis

**pgmtopbm**

[ **-floyd** | **-fs** | **-threshold** | **-hilbert** | **-dither8** | **-d8** | **-cluster3** | **-c3** | **-cluster4** | **-c4** | **-cluster8** | **-c8** ]

[ **-value** *val* ]

[ **-clump** *size* ]

[ *pgmfile* ]

## Description

This program is part of ***Netpbm** (1)* .

This program is obsolete since Netpbm 10.23 (July 2004). Use ***[pamditherbw](https://linux.die.net/man/1/pamditherbw)** (1)to* do **what** this **program** used to do.

**pgmtopbm** never was the simple converter it appeared to be. It was a dithering program. Unfortunately, it didn't do the dithering properly because it treated the PGM input samples as if they were directly proportional to light intensity, but they are actually gamma-adjusted.

**pamditherbw** is backward compatible with **pgmtopbm** except that it

- does the correct gamma adjustments.
- produces PAM output instead of PBM. (Modern Netpbm programs that accept PBM input also accept PAM input, but if you need actual PBM, you can use **pamtopbm** with **pamditherbw** ).

  So use the manual for **pamditherbw** for **pgmtopbm** , except ignore anything that says it was added after Netpbm Release 10.23 and ignore any options that are not shown in the synopsis above.

[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskV-QjDgymeNrcAjzej20eBAvJ9Bw9zo_vIB7jpAp6JsoU0cZg0K8x1jBhm5Ze2wlfWsIdSYWuCyq1niaPZGbYnuHGp5rqJsGmOPkRdfLlpvAiZdDIvtqeDD38xpX1VUU1WgXdYeVsekVLBJ9U16txJu4gq2PkhDiIB6XQ9MswwGXRx0lWME1FgD4atE8k5qq85_JjWGYiPWkA66H-8Ov0-hs7jNMMGcMVz3GVEECU3amdfDseajqCPTWuYf3zG1Lhc7QsnhrUlHQW9VZWH4zWgyoQTtE8rEJZujXYoPLDnyrfcmbYBh6y5Z2fkoA4geXASh59FRk-jrBNqlL-CME0cN9wLxskz2X3uYnXvZkzu87h7N3uWJyS7EBsSjijjOFCZfyX2FkTkmM8Ulv5jKRRX4lZsBP0bMNUsI6MEWHxgjutDNzJ3c0iKkSbXJyzv_89mkv100XfnR4YqCrrw8ovhb8GPRelMhY5HMyFU0yw1c8bEnw2feXBjqzseoBgVD9NoeWQf8IY6WeK5Bdn9G0_WP1h9lcnWTqc9GjzX8kXtfcXZa3kdufOmA7C8IyruDGbufTbHTriPSkkIuif54IZnxNn5roOk_p5zsbizv4HgXB8BSYnbZHU4b343NbZvoczKjHdXGjhgRKQpZqAckrFtOlHJ2vyAnJffjUdjpcwc3HjcT31ZYunhnUfwmS8DBXOOu_AgvGMKwJA3Lwxe_yvwW4PHwg0cH9aNgPE6Opdo5LXQn3qkqV2L-9NGUfdesqPes9N7hOcr3uxJKhcEDLoZTo7Y6l-zTu9Ff7FwpUjyyAthYozM759_043ciV-9HPPEwGAVN9yovCxSq5LMEM_fh41pIgxsSkLskv_tTB7JdbzeXx53e-tFTHM9EdwPrt3QnLDxGQJW5iAjECEf3NwFxssKBxR4LW2iBWEYObPvn9vVlPJ_JOOsW_meJp-q6-Ano6QL7_KqUR7-dyougQUxvXeDfMYbitoL-fY1LuG2SzEtOmEuSFBFGrrlecV8QI0xI1PxgxaQEkhVZYVqXau-5nc9YW8bOidPS7yP7y5ep855ixkuTn0sLgziJA3UWyKucPiGsFMgloJc32ozjVKH_uAntNY8YSbvreH1Tes1aWARB13t-Gxxsy2Ae8uwTNrhL3_KuaUZhMtAeiGXP9lTa889R3axIst-UNdBGfEAsR1MJXSkg9fP96CX_0MyurjmoUwbq-2q9JR0EBAurd29BuFYxLbG9cDM0Z5fiGlMFuWK_KulhvbWDuiigemnuNAupPE5Y9PTkQS01E_yHrEw8BmNsk8YoOKLNMket00KfWpUnLcqhsIJeYiJV8CTLzmVaILHRu0YrT-7zCktZIxaH82u8H9NKlEZ04yzDvnWZli1HeVlAwsBffrDjZLwsBxuhAbD_3JOCVThtbX8Pa42ewDyBOzRRm0OmSg_THJ4gYxijv_UnbCTZixeiEUGUZQY5V0pNE0wQBACiMA0SOyAQyu6d3vj5Zsc15nOh62cXJy3o2d1RhttZ03lQYLYr94ipNlyJvR89G0DivagqBhpEdlG3vAez2U15b7EDYreie8N8lnH2pqbq5FPWfqYtBzyEuh2JSHf1M56avWBRyX-o_U378mLU-JcF5fel5TT-51oeUFKGnGzlKR7IVZ_dgIUP4L3AZJAunTN6qy_PKcQtm54rsWNq_nBGSMktc4EQo6JpRY5vBO44OlRGEcVLjA39cYftJb4qkSdFiDWkxMqaXpkC_3pcWZc62LmBsg48-3JWGhof2E1BM9se1kUxWPFSFPaMoygBh0qgKEKE5K3h-seXVW5EKKCFjtghDhnB5UmuXyP1lSZ30bEeC2SQuCBzTGppnHWvekfux1WD1OOZg8krDECupmDdQZ5-eoj7wm3gHc5k8kJPt8EqP2VR03TvxiR1C-3RijKcnjVaA0cb6uyW9LIBH43DrhLzIBDPZ71gmPbb7vn-NSWSkvM0TMMPYTUUpGndE9kfIi9V_tp5VDwHoMXTI2Fph8t1PZZO3XKpNtuN7zgcSIx69cm1nV65hgvoYDfoQQkYecDPAjD2ir7-VW897HD8jCcdFkOGuy75XMslLERhRmEh9fj-QuUgGk_GyS7jQqlyK2d_yhJpKejMqMOSIvX1JW-eK4vZtoBEJTbthlPsfk_vuH3CFswCgKSWSQ0FBeBVmsQ5YEYMulMvCNxqvEfVAWcd5gfIL_WuuKDcSbh1CLeqkvFA2ssqKzqq4vciMNzHjrQUKmmD72W8dmuER5mcbwJHyBR4J1HuYe15siSGOA7H9NJD6vnrVxEGTjpLquUbiEYoBYk7AzLpeeKA_ZAep0I0Jol2a13x_8KQl99FV_4cASEpP-LrjOkMr5cP_tVNM-0qO0bgWuwscgC8eNC6rLgDf67Zg3W2res7cZQyI0am8g9ZGs7xEIRZi--SMEQ3DL1d3R5Xmna6IyQ4Adh_nZ5m2ZUEjkaH9Y3HDz_JaTy3Bp6zs2zQ8pajHmNnnjYvD1wGG-9v97QKobEuGgv53gkD5Mg&opi=122715837)Learn moreReplayLearn more