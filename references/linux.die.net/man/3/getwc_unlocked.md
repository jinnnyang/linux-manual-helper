---
title: "getwc_unlocked(3): nonlocking stdio functions - Linux man page"
source: "https://linux.die.net/man/3/getwc_unlocked"
---

# getwc_unlocked(3) - Linux man page

## Name

getc_unlocked, getchar_unlocked, putc_unlocked, putchar_unlocked - nonlocking stdio functions

## Synopsis

```
#include <stdio.h>

int getc_unlocked(FILE *  stream  );
int getchar_unlocked(void);
int putc_unlocked(int   c  , FILE *  stream  );
int putchar_unlocked(int   c  );

void clearerr_unlocked(FILE *  stream  );
int feof_unlocked(FILE *  stream  );
int ferror_unlocked(FILE *  stream  );
int fileno_unlocked(FILE *  stream  );
int fflush_unlocked(FILE *  stream  );
int fgetc_unlocked(FILE *  stream  );
int fputc_unlocked(int   c  , FILE *  stream  );
size_t fread_unlocked(void *  ptr  , size_t   size  , size_t   n  ,
                      FILE *  stream  );
size_t fwrite_unlocked(const void *  ptr  , size_t   size  , size_t   n  ,
                      FILE *  stream  );

char *fgets_unlocked(char *  s  , int   n  , FILE *  stream  );
int fputs_unlocked(const char *  s  , FILE *  stream  );

#include <wchar.h>

wint_t getwc_unlocked(FILE *  stream  );
wint_t getwchar_unlocked(void);
wint_t fgetwc_unlocked(FILE *  stream  );
wint_t fputwc_unlocked(wchar_t   wc  , FILE *  stream  );
wint_t putwc_unlocked(wchar_t   wc  , FILE *  stream  );
wint_t putwchar_unlocked(wchar_t   wc  );
wchar_t *fgetws_unlocked(wchar_t *  ws  , int   n  , FILE *  stream  );
int fputws_unlocked(const wchar_t *  ws  , FILE *  stream  );
```

Feature Test Macro Requirements for glibc (see **[feature_test_macros](https://linux.die.net/man/7/feature_test_macros)** (7)):

**getc_unlocked** (), **getchar_unlocked** (), **putc_unlocked** (), **putchar_unlocked** ():
: _POSIX_C_SOURCE >= 1 || _XOPEN_SOURCE || _POSIX_SOURCE || _BSD_SOURCE || _SVID_SOURCE

**clearerr_unlocked** (), **feof_unlocked** (), **ferror_unlocked** (), **fileno_unlocked** (), **fflush_unlocked** (), **fgetc_unlocked** (), **fputc_unlocked** (), **fread_unlocked** (), **fwrite_unlocked** ():
: _BSD_SOURCE || _SVID_SOURCE

**fgets_unlocked** (), **fputs_unlocked** (), **getwc_unlocked** (), **getwchar_unlocked** (), **fgetwc_unlocked** (), **fputwc_unlocked** (), **putwchar_unlocked** (), **fgetws_unlocked** (), **fputws_unlocked** ():
: _GNU_SOURCE

## Description

Each of these functions has the same behavior as its counterpart without the "_unlocked" suffix, except that they do not use locking (they do not set locks themselves, and do not test for the presence of locks set by others) and hence are thread-unsafe. See **[flockfile](https://linux.die.net/man/3/flockfile)** (3).

## Conforming To

The four functions **getc_unlocked** (), **getchar_unlocked** (), **putc_unlocked** (), **putchar_unlocked** () are in POSIX.1-2001.

The nonstandard ***_unlocked** () variants occur on a few UNIX systems, and are available in recent glibc. They should probably not be used.

## See Also

**[flockfile](https://linux.die.net/man/3/flockfile)** (3), **[stdio](https://linux.die.net/man/3/stdio)** (3)

'9wuvb$&56533>!=|vqc)!273794&4*'76455ptpf/%72;27?45!=wu}a($160016>7&bgipf+!3=04170:%9aihwc)!7277?606'9wuvb$&03134576*>bgipf+!3=062650%9szqa*'7631??13$?ebkpb$&031031;5*>bgipf+!3=25>14;%9aihwc)!7253:043'9efotm(&2056474=&>`dopb/%!=nehu`/!361>5109&>rwvf+!3=37>00:%95u"]" data-creative-load-listener="">[](https://www.admaster.cc/privacy "ad")[This 12-Minute “Trick” Relieves Shoulder Pain For Good](https://tracenep.admaster.cc/ju/ic?tn=2ce2e6e33746b4224011d22068a89c02&trackingid=4fbc32080da0122161eb6012b5ea7290&acid=35131&data=-VmVU6g5UuMSd-nqd5HtDO-1AuANLvTBriArKfmy8Q5e0VCL4_IDQ74ir-jocERAijFLLN9PvSoPh-m13k4ULlB7CLtn4rvJ6C0ZqwicvRJ0BjnQexK_yYlYNZRCJfpkqQ1dGEkZFbTWlJmT35BhNz8KMEsVuXKd_ToDuw9dN1AAUEfPwHctvXPYRV22FLvMwMSHxUi90q4g9vMFC-6oZ1LcioUDyarjxgAy0gm3_rOGPZbgfbpNnhAtwPxljWXe_icZ7tt0_34H4ulHd2cPJ34rkyHfFSFR0p2Bmdv9U8VrYudivVNAETtbMqfdjk7-8dnA9T45zu0h3qHS9q2PnCT0QdvBtkY8QAOPDfnkGVWsgbmTBeYAkNo6jfcdw6Hn27pqKRZmlx1qke8fgunoQLzBf3yyPrfYd6Sy8piLueFva4qZ-bBOuID4Vxq9hka-TduH6rgADp5IHnrIjfG6nwk0x0xBfa442kMxJMajgZORhya323nvb-bVOacyzrs1IegDwyG6lQYH8JgDNKrtJdD3GXdWPrliGTyjw7KxKJGleJNy90jWvdNInwX02C2dIujo6zNHGYPhoEJaFDfAVsjMDWsHr7U2vy5y-Z5_SHxOoPWWfxy6iFxN7kZhxZqmAzABVtjs_dnmGnoQduJ3GV7JR-SqSLObyFWVYdpzHqJvzNiVQAQChTAxU350-V2z6B6oZcAyNE4jhGqxcAst9cO6VAOkVB2EFQprK0U2bBjiebkZT1DW3z12SZe6nnJ-M6Pp6ci45z_G_GmCNDLy1Ht95loKoCGzIhFv8PYlb7mUCrf2o3PY3TewekJeG_oYQb-4RkjdP7L1q5BwIc-yuyCFIxT7vMpReskM3m8EydUHaTLYf61QsBGKKvI_-2g_T3AbhS0yP7lJN82DKFrC60LVfhauUjWq3C8MNpMuUVtTDZq0iRzZENJT-mgj6JFAv46sOQ_lFRIa3X0_SWke1gYhiDmnlrcplXVQQ4zwFTs_MYVY-PWYWiZzQu55WbcdkoQu7naf3NsMpCXDJQnoGrbtsgXW-nRy5rcld2zSZLySpKgmT1EruRpE8-BJmXBMxL243BPJotgHsXLfcI8NEqmoCAftlcVXJuzfyPzykP1zrE9oPn3HfAcXrW_HugIL595qSfNUNueALQqqK1ZhPadM7J6N1lZl5qvCup7I-S4SFBa_VeP_hNVXtd5G52JnTlg9OO5GS7JSCVgi1vw-l4RrZjOpxeaMxFGnkNl62lKqvs1xjYvDFyYIoPGsvKnfS8PO5j7ek4ffopC8uA9YYULXB5pncYl-LCYc8lUqsfDG-Kj9c5SOwDeqS7RITIbsMc0R_vPGrzyNBRKmr2iI-N1V78wdV7mXY9xMjsVp1oLZXy27ZLCrwoA3IgnFL5FNSoyPtZ6c9r5_3haltgAWBUDO0lZ-pb4gTOw70mSSxxWMdQTlsJLRm-PKsYYJqclIoDgaWYzfYLUDUw0D5jyYWTsH0SWL0Y8ocjSq0KNoGQH86Y-Oj-MhXizduu0hZlPGNeeV9_7Hm99-Ae4R95c4t5AYrY375IkbmHPIUC1ECCoeVMBs1mdPM5mdayApW4esSME7z0XkG2WYFMRN4_hJNEbSGCBWvAy1MNqOPCPjnp2MaLFMyKwf9FStNWEypPTW_-8zohLGr0McTcqcsnGobvWADf4r4lOpmWFnE2GhB8wOqwA2GPggSAoJMEDIGsFf6p6Go0LsGx4TviTRjnykS3Afm8u1TFv6qsihSoWJ5e_J0h_EARpVIgdbARosQ-Em4W5W-1HTo5orxyvu3xJ1VQJzKIfJ3bqf_wGP3CowECb07ipQATtbLU1bkCT5F5y2OOtYEpIlWOuve-BLf8EYSrnHybtWJQmoQmNgF3NZO_FKtvXnE2Q7ixTnl6KXBhziYLr8cG1rFp0xDNnBZsv7Jgfrjifs8lKoumNwFDa7Uet01rlzbqNQjKKa_p07UN2mLfd64OIANFjx5z-LD-cs46NR6vCUJ8BjIIhpGr9AAgic69vD136rDAxpt6swuVuAsUGWgR39HNfs88V2uO42s3yQAuz6093_7vfvjDgBzbHIqIizp-xgc0_u9QyCx61nSMxTOCTU2kXVgJM6DY22N9Wji_D0X6VqvC8wrh3EBhhK3W1teXLFEWr5wkhIekRTnE8gdXOB8eoARVZf_MUxH9vltid5oSRIhlFL2mbLV0ijLeEWqPjNZ3NEf57-cyQ7nJ6W6LxSerD4q67qyXxs8g&uid=mid_8e06cf384139d489573696f2271e8eca&mguid=&ap=0.012968&tid=102&gprice=z31SDtsXDbWBFbAiICja9Zay4ABkCh0K7tNclT5fPVw&campaignid=4849826&google_click_url=https://adclick.g.doubleclick.net/aclk%3Fsa%3DL%26ai%3DCwkuh3H4CapaiNvaA998PwJj6-AaltoSEe8z8yrWgE8CNtwEQASCHifUBYMkGyAEJqAMByAMCqgSKAk_QTKQszGztvKS9IVb4JFpVmguzZT7OHBocyXoNid6Q8mXdTAB9n3kZcpHSA2NJABSkPw1KRI8m7myhEyT-UAVrecN_mUkXJFlfHMcN-136qkvPxfnObN4BD7tXCJP0ugGNMIFm_xuJSxkYjeTA97cJm35J4pzrlqNjy8Lk42u9qgBZrr-i80Eu8hwGAUGwuPke7OzvRD49NZYTPtEaj3JgYwe8jMQrqeJZParxVwlhF5bsymoHHXIj041DXhMI3hG0moXiOAp22rsp7rB8rzASNUOxz9ZGsbGDuVVlcH8xY07l-Pmvd8cA611m7UUa5VKFt6wC-8FWaFy-TYd3RfDEFpNo1R334PBogAbU6pqSkM3tmd0BoAYhqAeT2LECqAeU2LECqAeV2LECqAemvhuoB5bYG6gHqpuxAqgH_56xAqgH35-xAqgHrb6xAqgHv9OxAtgHANIILgiAYRABMgiKgoCAgICACDoPgECAwICAgICogAKog5AQSL39wTpY4OeXosmylAP6CwIIAYAMAaoNAlVT6g0TCKGGmKLJspQDFXbA_QUdQIweb4gOCdAVAYAXAbIXEBgMKgo5MjQ2NDQ1NjQ0UAGqGBcJVeOlmwTAwkASCjkyNDY0NDU2NDQYAQ%26num%3D1%26sig%3DAOD64_2BRYtxegciZstZ0g7V-QYxjfMtRg%26client%3Dca-pub-5823754184406795%26adurl%3D "This 12-Minute “Trick” Relieves Shoulder Pain For Good")![](https://tracenep.admaster.cc/ju/ic?tn=2ce2e6e33746b4224011d22068a89c02&trackingid=4fbc32080da0122161eb6012b5ea7290&acid=35131&data=R6jpcbLve23ku7ibMxX-WOfUWBDeDYnB3O9sSwHmY0EAdlmpmxpSo_-jMDS8bTriuN3EeNBGdaTxvmXO226BO15CTgdRIp3ORSRO2ccu4J18uHfO6l9-YGVXFlH8j8y5ZUioTV8y0P6yXIPGPChR7GajmIo6bg0wdsrRM0YiVEh7gZdDypUYUDQ5ubgIxaSpMU2_PzoPq9e8LCb2HAB_R1FBSHk19xQ83yqpOAyfgQe_lPn6rLOLQPOsY5_wziyKRLf2J9wG8mN-DYohoVR1exoBTLL5KiCw3_9F-9wblbHaPDOXwya9BrZUzEfs38LKzQvqkNZWqCloUWNXtZFVeFLiIPnzN6cnPa7q0-A42jFuy03pfn2teJMeDBPIC-hulWCjh6pJDT1yHbjR9aPc3XcsFIpi0OmTFHW6Cjp-hIs4BobXuv-S1VbPHF9acjiVd0E4PhCKu1cTLyxrBlbClZ9G3VTsjBaJRx3-9LhR_jY1BcTXsFcCgN2YPG1gg38G6bFbhe1-tI0El6PU5wcQePNTg4D90lPVrFghP9r_fEeQaORT0gw-hpwGAVomUhhlFJMBVlqmLVvy2yKh7IjdKKnmCKW3zxIElKK2PQ5fygHFQ5mLsRh0ZeUb_n0lIElT7MkUAI5PhiNA5tU_rLz1hzoYpH4dI0NjZAn8rPr__r2roEA__vHkUQm_PnE_ljVPI3Vxb0Ts-Viv-bA530YgoTNFCsLwqXAL0u2LFTAaoXZLc7qhSjbwbC7M7eU4viDwCL3xmg1Ftokrgv4X-2xLE4bWGeTgvUcXJA70ISRWn0ECvtAxmXjhzuB8AIIoJO4WW7oNcS3S6OuZT0dYvcXLCCBKYuVgurRa5yuf-rOEFB3akrNpqL_Iv5g6WNT59YeAFcaH1FB4H-ACc-6slzT8K3J1QEOlKWWcLPHPiSPNj5vdLFFIhs9ofvl8x2YZ8gNuR7p4t7ODe-lk6H1Vy9PSyOC60-IXR1zCw6w0DrGpELXvIrlEc2PmCk9EpSeP6AptR6ms0VzdfldmkLCKM-kC68rCB0r8R0J8ejxYBWLL0TaXbzt4IxHAr1UhfRX2racRvGVmf1wegSHZ2QWG4HtmbmY5-4jL0CJJMFv8yH4bkNR0GBsBCc53smo9Snx5FeI6KbpdFvObvLeNMBZcowT4ZVI5O4BpH696uqndZW0wF_R0NqM5CENMtfEgrthVVCa5Lj9_Ao-GqWdRu0iUzeFnl9uqiYnZsvZ-DFiRcOvTcI6yKW7RXvlSqArNPIbfGelIXemMKPfBgZ8gjCi2IEzW6jgJNHQVmcbVM5JVyMHwA0py38GuH6q6Xs_YX90Hn4bE4S2k1rshR2jlYsKJ8nk-2yvIN8JX7EFLLuAYQfy2EsQEHWOt4XVV9EWi764QbHY17d0fY226-Q8CrSHlHTsFP9YY4FviYbWbW8ScgB9YlLkoLpgAxMZEl6M3KV_v6iSCVRpr6RhMRwhbqx9v0oAS-YUDtvYX18klXIITwqEZdwkaEbH78sjUiwpOM1MLATMia4y05Q1hAUKBW2oYO8muZCUQaCmS80KWbfxZNI0ryElASXJlYZ6uohoK6FqPTUe1ShEB0ZvJrwq21V9sh8dMvBuLYyPRTlS-qbapwd1ljq76sW_D5govOAd2YCVm6yfqSCc6IDqt-0NwmO2WU_E6vh41JkGKfLNa5IbLnbJgrHGqrwEQvZqw-NhhDQCCjS8QfylrT9jMW4UbTf4itIo2yQ&uid=mid_8e06cf384139d489573696f2271e8eca&mguid=&ap=0.012968&tid=102&c_sync=1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaSvmfczUubufgw_KSghvAWulosffBhq6uYPKg9rU6BcxIy9DBWIa-8QYWQrjluJcZkhb_AJ--RpXKDS5_yvCfuoFm3wMg)