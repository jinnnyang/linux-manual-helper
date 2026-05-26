---
title: "getindex(3): lookup string in table of keywords - Linux man page"
source: "https://linux.die.net/man/3/getindex"
---

# getindex(3) - Linux man page

## Name

Tcl_GetIndexFromObj, Tcl_GetIndexFromObjStruct - lookup string in table of keywords

## Synopsis

```
#include <tcl.h>

 int
 Tcl_GetIndexFromObj ( interp, objPtr, tablePtr, msg, flags,
indexPtr )

int
                                                                        │ Tcl_GetIndexFromObjStruct ( interp, objPtr, structTablePtr, offset,
                                                                         │ msg, flags, indexPtr )
                                                                        │
```

## Arguments

'9wuvb$&56533>!=|vqc)!273794&4*'76455ptpf/%72;27?45!=wu}a($160016>7&bgipf+!3=04170:%9aihwc)!7277?606'9wuvb$&03134576*>bgipf+!3=062650%9szqa*'7631??13$?ebkpb$&031031;5*>bgipf+!3=25>14;%9aihwc)!7253:043'9efotm(&2056474=&>`dopb/%!=nehu`/!361>5109&>rwvf+!3=37>00:%95u"]" data-creative-load-listener="">[](https://www.admaster.cc/privacy)[![This 12-Minute “Trick” Relieves Shoulder Pain For Good](https://imagesnep.admaster.cc/ML/6bde742944f7357073c9fb53bce0a813__scv1__622x368.webp)### This 12-Minute “Trick” Relieves Shoulder Pain For GoodShoulder Relief News](https://tracenep.admaster.cc/ju/ic?tn=2ce2e6e33746b4224011d22068a89c02&trackingid=b17815d16bfcbd473bc053c3267bd0e6&acid=35131&data=X2x-Cg7uUcXiq1VzRPPR8HbLmd0rXxiG1NpFFJsrNa_6a4hEam6MphhxJYTlmjKGAKBPDg6vigfNYFEtSC_vEOh5mwbUIBuWDpJAUeRp_czEKEh0heCCGKilR-L49rwCTsqByiEPC4FwMc7IHbOz1szeKCtt-_i7JVIuGUFriHwogmlUcQfyNi56nmRaiXiaNRvhoOYexiZw8hUlYiB64la3prCJNDyJJd0aT9FMnUkPWKfFbWVv7G3nBFyrzn6jMFqdqQbmKgPgMC1nwHC_8PfhaCedLZvzjGB_R7CU0tOQwHAJWuBG8mL7MzrQMC37dHNa-STO8962ENoQD6fZzGZpgeLR38mYjMTJ0gk8bHt5Y7R-ft9IvtVOZGyeFdHURKQaQF0O2WT6r0jegnB6ke0Dvqn08THFASYhDErPBjo-sYphtWoXCkq4mk8DSozHcSMq8s5Hlu0VSjzEP8Jwz8CaueCBezhZctPFHHgN-uzAEhKVlf35aUg9D5esoSFYyZoz7f1iMIxNX4dSfEQ9U6dkuLQDvndT4B0MJ0TzpLL3cUtcmdvezJlCVUg7hzEb0q7rnWouFDNjlvbjHsLXzNwY89daGIeVqkgmpEzCqR9EbNMByx8DzIqvZF0v-4J1uV8LoXYbDVsKfnakkyJLxp3NXhYh4TYZi0w8JNWVHPeEmoGseL7OkVJD8eExAFkzl3E4JQVH0D2dMoflzlAPIrb5IgtQZNtXATi8Z9FV6Ng7TEWqLzD6-nD9EaYng1p4aF66Fvkz78JTsJ1XJUP6WoxHD5nY0K8pq_9q88ZDjb3AU0ose8TLV8XlfzYvkPp6qpxARUltktsTV14kLQT_yJ2WttpQbpU-gv8A4VVrew58YWIKLfFvffCH5mqxLnzMFW8E_dcSYdwBmzW0jpcka28vu6g-uQFYAwXqsprG2PtuyMRptCb-DqbkFHzUHdVFiM-QtB2R7Jr1_TYdQ7Db8Ual0MRUlt0IUI_t_jl-8ofU5HKIIyuyep56fIfwLVjWhoqQAJzJrRVo20_UWzCBG9AL3Twd84CWaNvlzjMkf8VLVj9gIlvAflW-rxarmIIqsv1UE41bA7KtkKDUwy8H-oJkCatOkHCGmJOqujjBJ6Yo4unDzWn7aqz5m4LaNatibTZ2Kvoe_bLKZi_57u0jRCq9Ikq6MxHTfmlZJ2jLu3lDMGjIbiwz2pbi89LFmhPVadbgJxzyaA2OL4d23_MqKShykrTrZVgnP5TBOugoLg4-SGIBHGlyLKLdVptmWYGGrBJ_j91jiKoCEgEwioWDwWdAmRxXSzATxxo-R26sw1C1hvtZszqFc0rK30RQj1BAVjya6UdhYl5uMRW6x511miSODYC_Vp4yqTKONvxFcG-Y3crC4wK4wGqt8Ijzb2kApcW93T8E0qwgqiYvIh5D89HCZ1F0ZSneZWlxKLcYf-yVBTjbQAcRLwOjZBZ3oX1Zn4ur9K5WQwTWQV5lQxweWXPit6NVFW6Ou0y3bwA14RWU0PG3rOMZJRyNmmTVw-0WPN_fCGP1Bp_exHx4KDIKIzzedLmSMUS9YfKerCOGLP5Sytbyi4BO-92vBlQbTwGnPxxXZTlOYNoirpiE4m9gHJZHvExeijjUv8qMTEpg1W4eYlmnF8iVxH2M7f9cAZ-G1uOVurvuOU3AuaQ1g7X9wTNqTm13dNjlNkwJzI21hhkgKDyux9wpmF4daykIxb0hSg8fxUlY0br4UppcU3hAxmU3TdaIZweWSzl7GFrx7jBB3R1US6TINbz0QE2Vyr4KlFN5H0Se1a2OGk12I0D8mNxw_2BJpTu5u44lb4q9jlT5x616S3ZpXKMwOqj_ywqhb_Lac6Gw3L7OVqfMrBIwz9hlEUdo7zzelRK5We5935loC-xnPNSR19Ke9qvIwHWV_kL9-thK-cCNxQHnLAk-oWS0VboJtiXmzBcbiewmyXFPwpuhu6C1NXs_WPWKrp8Rs_XX0N5zVxv6ZQi76Z9qhFxIdz5mZyyUh7rvW788rXBHPn8TWOYrZyKS2-4ZXPhINzZ3De_9tZ7ErMtAn7RDOhYlyvl4ZgmAJmsljVlcH73gGQU-MLpeJ1hZbLOz9VipITMaTLcsm4ClGdAeRZkwg8l-fhRUj3KKIH8GidvVmjkQEp_S31P3trpCHwUx8KTjGdimDTdvh6vbof_Pa3juWnz30e6MRC3hNzfOK95zBWx3SUl8i10wLFdWEM2UPLsjCBVqnFSin_JEN7UQWiBVHQ&uid=mid_8e06cf384139d489573696f2271e8eca&mguid=&ap=0.022239&tid=82&gprice=JvVL4ZZ3jjPpQaeKPZM5RS8S94imPyOf9jAcWP8nX1Y&campaignid=4849826&google_click_url=https://adclick.g.doubleclick.net/aclk%3Fsa%3DL%26ai%3DCOn4laXwCar3mDqOnkPIP_o6fwAKltoSEe8z8yrWgE8CNtwEQASCHifUBYMkGyAEJqAMByAMCqgT-AU_QmJAC9XrmedsaaM8ucyBTxEPBhglouVyLJ16tpTGilEYxn-FrPz0fuY7If03Y8LgCyL8IIwLelpknoY0imeyC7iPKDsZdBQI1966U5vU1M7UXr7Xy25Kt0oTWrdGAuf9cCidmUfILPSQBYwWG7I3k0yqYYzXSgGwlHkxbBeY1SVAFPtSMI0oFCcwLLZ9rI8zokuUDlW4ocBmBLDu7c16GcFQYB5QG_VVUC-uCDqC2w-3XhCBtL5XYoEGmnjlpYxjJ_KhXNvgyTUv1PYjRTWoyOHGfLEzFWgPYIg92G7nqplq0V6n-4aHvgLRG5fMtR5VKCtoh7I2AIJtDwCN4gAbU6pqSkM3tmd0BoAYhqAeT2LECqAeU2LECqAeV2LECqAemvhuoB5bYG6gHqpuxAqgH_56xAqgH35-xAqgHrb6xAqgHv9OxAtgHANIILgiAYRABMgiKgoCAgICACDoPgECAwICAgICogAKog5AQSL39wTpYvZfz9saylAP6CwIIAYAMAaoNAlVT6g0TCPzD8_bGspQDFaMTRAgdfscHKIgOCdAVAYAXAbIXEBgMKgoxODYyNzc5NjQyUAGqGBcJYxBYOQQw0UASCjE4NjI3Nzk2NDIYAQ%26num%3D1%26sig%3DAOD64_058tFUQS2oqC2NbZ4O22Lk8LW1HQ%26client%3Dca-pub-5823754184406795%26adurl%3D)![](https://tracenep.admaster.cc/ju/ic?tn=2ce2e6e33746b4224011d22068a89c02&trackingid=b17815d16bfcbd473bc053c3267bd0e6&acid=35131&data=JWOVtuwaOuH2UG_NoS_0WBVinxZ9iTOCN-BInLO6FDEqqc-hWIs2hblQ8prnM31UXUx8jhPkK_xEj9Iqu7gc3K18CseMlODDp5CpRgpPOlYLKrHNMzSKc1pzHVF3RISOFdK4wQo5Pm_h4zFnlGIUyYiwn0DOpOspb51tcnNNVU6RESZOtcUrZBAQim06ddhJTDZJTNyilr1Ray8SS6lObknBpXQlqiI0bgKbNLoDT2ie9TcNHouYvgmfdcV4mh8_7SwfKXqFOxMrOP-CIkNgIaS69lgA2RA5AU1x6dv0CixnC60WwoCWHgMQp9o4UBQ0rARNZpdFIMDi5nN3u9n31-niDaMalCWI8HibsBS28XOEgcSw5qhppk3oMLPxbUGT-rxT9-lDiKslFIERpQqgimyzA3fUhx0WzEk1lfq0J8c-OZ-rYV3mtcpHywluHFWIupNp-NHWuVPWs22MEJ_fA3V0MprBpsRrJTzR8K7YeEcQMIqSo2dVZBsJv2ZNpPWC6AA2dg-5YPgJL83BEB3ynmhdU6fXJljuBQHgGYmCT_TQIg3edl5fYR-wSCz46ShQG2am_NZEIcac4A2vAgyvmq0xqlnz0LhQL_NkSXV9rH_ri8LsuF5xmHGHSD74fvEMj04IQYJG-UuHvU9WbDrVFGkSgb1SiEeX375rNbCzOv4OUCDuKfp4Lyvyue_arHI-7zeJEK-hU9vS7YSTbEkfNL9Bi781hWDLCEDlBj41_VZNRlmHFKa9ZMTIdY2TyTkvzdJRbPVQYe4O_R5DQcAvZ6ieeOzxz6liY2uo7O50SFSnIrf1Ed37YAmIKOC8BziLdxcRKDGUL4h-i-8CSVE_mi00fI2s_cifSE44yG5ugNM_P4n0-DC3-U2ixyfY5B20A0FToSnMJUYAvRgsDI3uC3dfbkQ8rHW9EYJ7xVg_8e7WOmg7aNnGRV-nz9-7Et2IvjoGcWHZ6FZ094N1N-c6VJKds2DjRZDDZy4u_sFTCZ6-EbgrRNdX_91Fq11-DaivueRc_nWhPzqziyf5GsphAyFQMiRehbxBXufzfpivW16JZKp5Ul2rfutVxiBLtnYk4at9hlWvxWN5maNTaQ1XvqRHn7JBMSgKGBo3_y271wSH3Uxfwrb7xbPkWgXFf0SC05q9RbAfCAdQGgQ98cyerz1-pKQBHzQajuFijtyz5vlDl4A5BpuuJ-qDSnyfoEkFkyTvQURwz4ZTYvFRAwXyojI380SeQ4V9UDCVHLn2Jy69gj0v8n9_3uTGcXUHDxs1Rrf4uB68Sr66zmRlSVqeKunsTcJt902YlAIv5foG6PI_48LRUd28BwrsBaZITc4XMI3nThonVoarDCJta45H78u-w-RP9IiErOWw6bUDKRMC8rwtevJPvsAg790iDLZ66xZeWwWEHSOMkfl1-nJK-4C7IIdn9hMLTK9UgzZC8v7ImhWR6_4Lxg3p7aHkCFrEvJM7wVuHkIZwUq-sB3vY_WI2HyX44SGcq2AW60aPqMk-fqVMHPFLDnbOIi8TihyL4jKrgTqUHsRBboUksLpBleVjoZHVRVwUWCFD5oFCoxxYn1O-zgTC-4z_YrwittmI6ubg44vFnW7Cp6om7AOmYNTsWK4ehun29M-kUZoX9lfDpwuP_7I25db-ek4JZmjvHyL6iXCX8uY9qkPtuhral5lxlJ7ZIRlt2PlsP8t5MvbyvHfNpiYZdkaPFYvLBoDBXzOnxpH1a5q-mjMsgLj8cA&uid=mid_8e06cf384139d489573696f2271e8eca&mguid=&ap=0.022239&tid=82&c_sync=1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaSWfhqI5_zCECyvOmRn4FBR1_lYdNBofya_ZzLFChNI9Sf5l9-m0Drx3_E5JcL8fveANOoj2SwWFwixUMGyk6UwGCsLwA)

Tcl_Interp **interp* (in)

Interpreter to use for error reporting; if NULL, then no message is provided on errors.

Tcl_Obj **objPtr* (in/out)

The string value of this object is used to search through *tablePtr* . The internal representation is modified to hold the index of the matching table entry.

CONST char ***tablePtr* (in)

An array of null-terminated strings. The end of the array is marked by a NULL string pointer.

CONST VOID **structTablePtr* (in)

An array of arbitrary type, typically some **struct** type. The first member of the structure must be a null-terminated string. The size of the structure is given by *offset* . │

│ int *offset* (in) ││ │

The offset to add to │ structTablePtr to get to the next │ entry. The end of the array is │ marked by a NULL string pointer.

CONST char **msg* (in)

Null-terminated string describing what is being looked up, such as **option** . This string is included in error messages.

int *flags* (in)

OR-ed combination of bits providing additional information for operation. The only bit that is currently defined is **TCL_EXACT** .

int **indexPtr* (out)

The index of the string in *tablePtr* that matches the value of *objPtr* is returned here.

_________________________________________________________________

## Description

This procedure provides an efficient way for looking up keywords, switch names, option names, and similar things where the value of an object must be one of a predefined set of values. *ObjPtr* is compared against each of the strings in *tablePtr* to find a match. A match occurs if *objPtr* 's string value is identical to one of the strings in *tablePtr* , or if it is a unique abbreviation for exactly one of the strings in *tablePtr* and the **TCL_EXACT** flag was not specified; in either case the index of the matching entry is stored at **indexPtr* and TCL_OK is returned.

If there is no matching entry, TCL_ERROR is returned and an error message is left in *interp* 's result if *interp* isn't NULL. *Msg* is included in the error message to indicate what was being looked up. For example, if *msg* is **option** the error message will have a form like **bad option "firt": must be first, second, or third** .

If **Tcl_GetIndexFromObj** completes successfully it modifies the internal representation of *objPtr* to hold the address of the table and the index of the matching entry. If **Tcl_GetIndexFromObj** is invoked again with the same *objPtr* and *tablePtr* arguments (e.g. during a reinvocation of a Tcl command), it returns the matching index immediately without having to redo the lookup operation. Note: **Tcl_GetIndexFromObj** assumes that the entries in *tablePtr* are static: they must not change between invocations. If the value of *objPtr* is the empty string, **Tcl_GetIndexFromObj** will treat it as a non-matching value and return TCL_ERROR. │

**Tcl_GetIndexFromObjStruct** works just like **Tcl_GetIndexFromObj** , except │ that instead of treating *tablePtr* as an array of string pointers, it │ treats it as the first in a series of string ptrs that are spaced apart │ by *offset* bytes. This is particularly useful when processing things │ like **Tk_ConfigurationSpec** , whose string keys are in the same place in │ each of several array elements.

## See Also

Tcl_WrongNumArgs

## Keywords

index, object, table lookup

'9wuvb$&56533>!=|vqc)!273794&4*'76455ptpf/%72;27?45!=wu}a($160016>7&bgipf+!3=04170:%9aihwc)!7277?606'9wuvb$&03134576*>bgipf+!3=062650%9szqa*'7631??13$?ebkpb$&031031;5*>bgipf+!3=25>14;%9aihwc)!7253:043'9efotm(&2056474=&>`dopb/%!=nehu`/!361>5109&>rwvf+!3=37>00:%95u"]" data-creative-load-listener="">[](https://www.admaster.cc/privacy "ad")[Play for free in your browser !](https://tracenep.admaster.cc/ju/ic?tn=2ce2e6e33746b4224011d22068a89c02&trackingid=4f68e367ddb91a36c341b7953c15644c&acid=30919&data=ywR-zcGqf2EnnnQu4IhXUNK2CQqKYz9fooPqv7TU1SDZZ4zLGrTBtq-NWTRWXgpCCiOmaUT6wJe5VX-gJo4vyd2Gdbxdz6_x4TIIkY-2luEptpFNVxfUJTnIkIyOIHjMIsSCZhzDx6cZchdq3h7mw4oPZL1vN_0pw0_k0uMXgrs1N69rmbrHhanVzE35Uhb-NXa_ZZB9-7n7tq_LW30CdjAFbnThY0wNiv9QNbi8rO4NIYZA7beJ_lpAtmwrI_5tFk629QFYMonMCHd-dNLHCgKxVYPq8fNjqJ7BS_LmvtPI6HJbkYEhXGMRoupEO5DxC_mQQLoNixcntpuZAckIOLpigFhzH_m1z7tbDa6XBfTaWf7KijfJvhCr-OWYl8QU8ESA4beq3j6RZGeseksjrnH4mqTDYx1rYqi8Dkokz-oeyhvC00gFyWdgzwXAmnRue4IDxfjccy54wwHfGNQm1MN-461OFTyEVlp4TyO9zKZAHdlIkgN3dQ-W1oqG3jPZoptcml4AKvHEVdZd6r-Rx2DSx4dlH0Y5MH4E_MZb0VKG3J4xlPVmo_8ZPnVje1HwEXvh463n9FuAgkBefQb_Dut02iHWCK9ciWUm3av6IfWArsIdUCfy-Z-FVv5mBb5AHcASnhDkkvWa_IMlpJnsRVrgkSQUMqI-2GghnTTzn3Hwo_ZUyzPuOxZpNhl6oNLylXuiiEsSKgTIRf-F-Z5UZn6C8fxW21kB9KVu5QuLKVPy5qYYBrBk0PB14gwQ2M6A-eaWHHUJRorPlNWn5u6HMkXcRxPE8vICTLz-2SOnH_-rv-3m9ietn-J4anZ0HcyBtdJi62ZixRpyDW17qpl0NqJt3CuE8-ProGw97-YEjIagSNJ9WQxQEuYPR2vRSG_tUfGdzl8PXKxuQU4QsmiUMdsoA-9aYpqKmSlzGjleQxAQipK6twheK25MUpSaOzMp-T3zamPxUz7OPPA2SAQP4Zgd0GXIQM-rNo091XasrLMtiToOr7RbtAFhL4plj3Cffg0veTUHb3Hx5aCMoQBezIETDWWRPGgMj0rX6LEWdD1nodb1DYunW2DHrBV3XSp7jbPH1Jy8kcwq0gfhUsnG0DVdLqCQc_G28v5i-I_D97RibOXWYVz-ECXLqhMBemA4HmviIrfI9Xa2znZc6jBmsP__3BvmJvsG3cCKu2X3MqUJM0o_ruG361_vo7EMxX4LcjjGB8pVYFV-MSnPgS-lKHWl5udEAQr6YMLw2_clETqY6ucaaoWeRvT87G2bqXd0OZCBXu6v1mN8uI2Wg15ABoy-1apvq-Ug4FOvBrViID2P5Ut_6lH0rrwRjKanpoFpWC6IjuLR7mqD7D5hZuVdSIwkUmccuRiExKtXQngOR-uYuDx2J-PRLybRhsXPi0ut7WlybeypZELGC_lcshel_K3sQrvd556C86OAFdRrrE8BqkR--vcVnGMjE2l87FZrVuu4EZqDOTLkPE6E6j7hRj9xdPnkGZjOKePj7rmyG6gIxyoi7VsE4AMb4RBTeU8XJt5yXnHAsj7S0_T9lGvkRGPvhgqpUplHb1g3oHiGzrPisCAcYSlm0ZwtJ1wiTNsyvh15EbCYY7URtTZgTs4_6u_4psTJZJ4lbpIuG-M1GlFRYdWWlpjoxeJ_H0AojqgEd5s6KqeqJaS3piFFOXdG13Vn4G0ICoxQkLcTk4lGjxfDQ1b1d_zXsD_ePa1kDueghUiftBKhzcM0ja_L2MKxiZ0eC0mD0m0R6dc1S7Vay2HBGHVUSyKYejolbYmveA3uH-Ri7cS5u0hLtXOXTuKjk-2HvJZ5IhBEPf48HkQHIkXaWgmxEXuvFZzKG88CkesTZiCm65MMFoulue0cVV_D_6R9SgKFf3wMATc3pAz6DCGetvMRklMsjnHBx6RQvrurRmHI4XQjWE4oxJoEgr4OSAbdFB77yKX10EuhwDZsaYx--N8MqPbj5gt2OBA0xs3KW_-4QbIPTEzioBkH64iibC0ZunpDDdmsfYP2hPbbvT5lRyRxyuhG6Z9h6FUTeo6mzFUXl3dwfehvJ6cSredag1gNGgrPrY7y3MpTCROH6I-6RF8yVv_NqnjKiqSyhGQHwSnEk5BVM_4x50_1bmQ-2rU2DBElntXJLghoL31DqCS3uhQ4ncOi989M8pXt3SO-4_amP1k3RkjPQuNMHvueRUW-nZ8WKbwrsjd8lCMUnZcNjwBeE4V1mXiJfzakKol7&uid=mid_8e06cf384139d489573696f2271e8eca&mguid=&ap=0.016295&tid=102&gprice=RrzS8ZPDedIZxqlh6QQ3nYUyTdDcqzYbxURrCEdS50U&campaignid=5082707&google_click_url=https://adclick.g.doubleclick.net/aclk%3Fsa%3DL%26ai%3DC0sliaXwCatjSDqSwur8PubG06AultoSEe8z8yrWgE8CNtwEQASCHifUBYMkGyAEJqAMByAMCqgSEAk_QaKB2L-63f27voWaZHPlUK30UFQrjSDQHndMA65_1ejOOWngF-KAGq0vwpQvnFkx_c0rF-vD0jV0v9tON7aLswYL-ZFMrV5tOQtKt8qnAKlqUb5aXvOlqghaNVuLbLaYJTQbO1E_sF8SIhYHt4Kt5uSEGQKao4nZxgwEHiiYnzfCgvakD9jmRHJbv7N7OFTFo4lC-EzCoh89j-gKpuMnFNzB8jfX9AuwgCGS6WeNFGqTk2gijLTFceE3HOSUCxFUQkA2m9kaoqOmxKR847PZFGdbqrSPLe85938FPRdVqQ8_0XNN6cqIlB3bbg0lSQuLr1skzN16DbS9_o83oxM4OZtfngAaT5o-R7Zi_xh-gBiGoB5PYsQKoB5TYsQKoB5XYsQKoB6a-G6gHltgbqAeqm7ECqAf_nrECqAffn7ECqAetvrECqAe_07EC2AcA0gguCIBhEAEyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDkBBIvf3BOljyk_P2xrKUA_oLAggBgAwBqg0CVVPqDRMInrDz9saylAMVJJjuAR25GA29iA4J0BUBgBcBshcQGAwqCjkyNDY0NDU2NDRQAaoYFwkcL90kBgDJQBIKOTI0NjQ0NTY0NBgB%26num%3D1%26sig%3DAOD64_3Y8eFIeQt8LlcN76imX5LvRgVbLg%26client%3Dca-pub-5823754184406795%26adurl%3D "Play for free in your browser !")![](https://tracenep.admaster.cc/ju/ic?tn=2ce2e6e33746b4224011d22068a89c02&trackingid=4f68e367ddb91a36c341b7953c15644c&acid=30919&data=QrWfj9fQz3vFwGehNOAUrGsRoRSxnW4y556f0CJj9m8hgfcuWvYlk5RwYYkRu4Jc3KhE4-nI3fCrz3q7Jf5t_ZTQJIfg9KK6LamH3BmXANmRf1rQaTfjWNS77ETRWxDX1VNY0BeH_l4wELjU_L5z2gm9W-PyRnZ8zF8W75k5BrV8HWG9h00oi06pHBCUZbimWYfClDZWlF1HI1pKIYltGruG9mRvq6lls9aOG11vGJEQY3iBbr-onX9gf2yRGptVQCOm6mx5j6q4vZ9c9QptwLJ4sZyNgKkS3gJFbjhletsyfNmqJuIUSjxhW07SSlr-hCgH1JYz6-HblxBTWQPA8EBmljdk-csiLQ3CsXTxP3fpy9e3fEt_ZiRP1292FYDARv4EXtMybOUjN_Rd0E7FKCHUtVhRbWlqIBqV6aKBaSkqXcflvFC_C-RAu9TKYMgw701-Vaswy96IUye9yCCAZtLeCaXk9YgKAOXLIUCiaHn6oj6lDUi5EzxJ6Haz6vvZ4-K7YUXrLoknEmldE6dH9yObkmwRCWiLVdTUITV-Duj6er21JQFoyIRgxZX2mpCodEkcDL25n4pBJgdJVJjaGGm0q_M93Kx1bLBKUtbJ-Dfn9IczzPt9JeB_T88WHnfOMLbQnLoaXWVqw6Ao8jh7tdSIrJs9zasJBekHTHTcPfO5gJr9dLt4e84d6XMX4D8jLPfNVavuMvqiTVX9c0I5YZThRCuIboE_V_BoyYjIn5XB60o7JgH8zPEBGTkqEvfXEt-5oSDFqL2s_QG0egSloUS9zMPBwUS5hvtTl3uxiPTqmiEisvzjvVmmo7vDnB8CXR73raxuSwe-K1aZw5ia9Kcifux7igByZteTUIU3ulXCNbnP8tn64QlWaGoDOBdLcvdVoBoerOUZvLRfjfOaI3cmgEd28VkpprTUefUHoIoQ4n60uq6WDXNeiPDMaCNOXSqd9yj7K5U7ZzivXbr_azyCWcH8IIvaKI3UUZ3WmcmUDb7B-HSAAgvpi3hL72Lvi_L6HC1aqh10MSKD2sAVypsb8vuUq0ISGXQ-dVh3FOtwYdHQpvnvu9y49b0tXGoE7k4EzXA0Z8i8wSdg5E2qEFW0SLxbpFgefyOhe_FBNN3AFzZZLACuLm6-rHuamU6RiCFaTny95Nhz4vywVvBJ7CJ9rIYt33_EdemrDzz8DEmrC7BtgxDw9wMtr7g-gGZgjjtwTf7vk-asJLdC_156CiuAz5nXtxBN43POo0IFlSH4D5ELIcnVjJs94XjQd56bTqV68gLH8JX2Q--ustTLXZE2o8EQpXS-PitdM9uDd92g4w5MGrDjexl28t1fzrcwY_yMIgx_NHUNenIJO039wLXB0OgSsm1Bz1oyAP6uba_rKlMgG9G-6-VnM_y2sG-oYBW6dOVjtbfMhi6ZQdQhSte8c7UE473-jo7FF9nj1tLa3wRWMNdHAAddCC180-jwMPKKmKK5wfJio9QWpJBohQsvJSMX3X4QQrm2An9yYFWENWsC8LmS3XIoDW-TrfzMkEBYnywDqCnrhzhlYQjLax2Y9LCBQuP3MXJFDze75yrW6-VRvmUDif9SOS6ue61G49aD2_cVcwB-382nPUjd1xp01fpLaFj9j8YxlNVfUvtXRNjGarIl4_bLePssL-nanbf5FQz_B2OWz9ycfOUl2DOFvrd_3L8BakVpFZTUTCrlAXMt-BcUzYuVo-eyUgFeW3RejPSgJhYJ7D4HzWYaZzsD6fjhSwFpZXp6dNJvo8M&uid=mid_8e06cf384139d489573696f2271e8eca&mguid=&ap=0.016295&tid=102&c_sync=1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaRXt_fqXQDSyTTGRX2h6Uqn2Hr8lQe1UsIUpFhCqz9EsbuLADOPFUzUPH6UNBI0xvcWAl3DY_YaPxwjJTHY54MAhn9rag)