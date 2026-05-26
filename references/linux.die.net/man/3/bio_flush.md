---
title: "bio_flush(3): BIO control operations - Linux man page"
source: "https://linux.die.net/man/3/bio_flush"
---

# bio_flush(3) - Linux man page

## Name

BIO_ctrl, BIO_callback_ctrl, BIO_ptr_ctrl, BIO_int_ctrl, BIO_reset, BIO_seek, BIO_tell, BIO_flush, BIO_eof, BIO_set_close, BIO_get_close, BIO_pending, BIO_wpending, BIO_ctrl_pending, BIO_ctrl_wpending, BIO_get_info_callback, BIO_set_info_callback - BIO control operations

## Synopsis

```
#include <openssl/bio.h>

long BIO_ctrl(BIO *bp,int cmd,long larg,void *parg);
long BIO_callback_ctrl(BIO *b, int cmd, void (*fp)(struct bio_st *, int, const char *, int, long, long));
char * BIO_ptr_ctrl(BIO *bp,int cmd,long larg);
long BIO_int_ctrl(BIO *bp,int cmd,long larg,int iarg);

int BIO_reset(BIO *b);
int BIO_seek(BIO *b, int ofs);
int BIO_tell(BIO *b);
int BIO_flush(BIO *b);
int BIO_eof(BIO *b);
int BIO_set_close(BIO *b,long flag);
int BIO_get_close(BIO *b);
int BIO_pending(BIO *b);
int BIO_wpending(BIO *b);
size_t BIO_ctrl_pending(BIO *b);
size_t BIO_ctrl_wpending(BIO *b);

int BIO_get_info_callback(BIO *b,bio_info_cb **cbp);
int BIO_set_info_callback(BIO *b,bio_info_cb *cb);

typedef void bio_info_cb(BIO *b, int oper, const char *ptr, int arg1, long arg2, long arg3);
```

## Description

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&[![](https://tpc.googlesyndication.com/daca_images/simgad/3204214269030233115)](https://googleads.g.doubleclick.net/aclk?sa=l&ai=Cy7JzgwECao3uC6eUjeYPrY7coQSoyt2ChwGk8fWXyRUKEAEgh4n1AWCJi8SE9BOgAeyz8sAByAECqAMByAPJBKoE2AFP0ADI2xAZcVx8-KC3XqLXRx8ubxwKXit1HwNrd4HG57m1lLskLxYYSBOVO9mbq9056un9qgqpyLYyxRi_FEXShIm97WbY8rZH4gshGJp-1MM7qkhMt1HYjiZQnBQmQQSgwU_MVfTj78aNlMeSiMOSquiLt8Z0EQ0_Y_UHP1SA1s1476yyUGOy3OAIMUfe17rr68ddgKAQmB7eP8Jp49TbLnm1rqh6sLbCkN6K9a8QCQVbQp4hhMRETi4cvkHiW50mxL6gCw4A5J1MRJV25DtWoDc-7ywwBjnABPzk5pbZBYgFhI7P1legBgKAB_zLjb8CqAenzLECqAfi2LECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrEC2AcB0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOlijptDc0bGUA7EJVynMlZ205oiACgGYCwHICwGiDAsqBgoEluKxApABAaoNAkpQyA0B6g0TCIPA0NzRsZQDFSdKwwYdLQc3RPANAogOCdgTC9AVAZgWAcoWAgoA-BYBgBcBshcQGAEqCjE4NjI3Nzk2NDJQBroXAjgBqhgXCQAAAAAw_fJAEgoxODYyNzc5NjQyGAGyGAkSAotPGAIiAQDQGAHoGAHCGQIIAQ&ae=1&gclid=EAIaIQobChMIzbvQ3NGxlAMVJ0rDBh0tBzdEEAEYASAAEgIrffD_BwE&num=1&cid=CAQS5QEABaugfdIG--rLy6CKru-95IOBAGB3FwqaNDiLqVfO3qLWdXiMQANl8gj0JtqbKzGv6D_HN3ZWemnhoV88wqyRQ6vADVUROB47QlO2j2-iOWLTVMwEJwWF5m1Q0Ssoe25Ek13fAy8rpFgeZYmIqXgaVulZ_dj9oQjqi6HrZ6HCkC1GopipOpCFYpYJZ9xoRxu9t7_wbu_ExcHhH-fuFdM5_RBQG7ePPWp0uoQr-cVwLW9ydk-ak0Egs-PVsTVnQU0SrC4fnm5SDr21--RjkBZLeRlEUygHeETbP-GoH9YrBv35nde3GAE&sig=AOD64_2G3_K4C2YMgF9SnoKlaqalhMO9rg&client=ca-pub-5823754184406795&rf=2&nb=2&adurl=https://madmuscles.com/funnel/default-261/step-one%3Futm_source%3Dgoogle_display%26utm_medium%3D195737268860%26utm_campaign%3D23535535876%26utm_content%3D803330621970%26utm_term%3D%26camp_name%3D%26asn%3D%26utm_target%3Dv(simple_workouts)_tm1(beginners)_tm2(workout)%26utm_adname%3DGAbestabv4AVGcb1v2AVGci1v1_v1_cYM_dST_pic_MM_tm1(beginners)_tm2(workout)_len_p(google)_aMs_gM_300x250_22-07-25%26gad_source%3D5%26gad_campaignid%3D23535535876%26gclid%3DEAIaIQobChMIzbvQ3NGxlAMVJ0rDBh0tBzdEEAEYASAAEgIrffD_BwE)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskWBtX7E6Bbo3q9UHcQmwo9kjPh061AhFbkBYSk6nvsJrdtrp0zRZ5AHUR_WUFUeNYAm5mbjuJEMoFG--J5WFXWr0X_D5xfUjL39vnI3oIABbG-gjhzpqVtI6aAdvbAMga3xDol0RDoV0BTr6lzlb87RYOY23BF-7mkvvNIo7ZCCFQ79mMCGFoub72Y8pHq7RQ8QuSVGTgYF6H9rnaX8aUagKP4zn1i9XnUfyTpgOU2jDqDErBocLebnirwMqektYsd_yibtDvsE8ylHgSQPHuc5XPF3UB6_IlHIriOsqlTFHAM3ZYtnmXimpLTSVKItD9sRUtGMd9N4L80S0vZUiMi5mlhmGnjU-xVuQzCYmUfjs-Kw0G5bETrQo3vgqZyzmhK18gaqwVlhWlitEG4fgXDQsp9QAQTg1khsDZL4L8BNtYGJF0ooMAxdl32-EbFmK6WvTxlRFNWvBOfHJWkp8i1jNnQw0pw5XOuQYW9RC2nl4LWt5B8A2AEk8jtP1snNLRr6V33gxtAB3Ea47dw-OLVcVantmcuwH9YkP0ZrS2bYupWWnALOAEoPBSNIpYDYZNyyzKlp3ufZsZ8mlM27iQd32Q3xWRPcBA_kfQGUW6eRZd_8OdpyQEguCfdSzQLe5GegODHFS_odbOZsoEGK5rvwnmxXuqcAiVjLGi41ZLDygBNzGcL3DvSAJzAANJaqoGnpwvJv6VlOlQMF7BamwlgLKQDn96cQWds06FuLuR4Bpllko4fVlQM25RGtCl7ZIin4klWoSUbLiozR1eVOH3_MynTNR4oVWHO7iA47ARc5leMadoky8IwnPpsuY6OtDoHkHwdgy13KlKSDJeXlvHXLVZrWxvN2o733REW5vTce_MHyCuddx5yVdcU7k6meFTMqYon3kMf0dZi1PV68WKL1D5fP7lILDZJoe8QYmImWkMagekb8bmmERJwHY5dtGEDB3g_TTBZb46VCoeQt7puMM41__j0FhmGgbYgbG9trCM-VgJD2Ste2yS6jiqPeragqggF4xmT8DLl35Nz73ACOZvRgJobNWuREwcCwXgR05XA9MyC9Y8ItOnDaCucSobpqgMn0ZKd4TSwj9KNiFoI0c7Pn_lrl1yLL9n1pbwPwpZ3bU8rPXxG6WD0buxuHwr3p-9E3fMvdqDXxczIzxwGU-i0wmsjHqb3bwU6FKW3sC5fsc7ZmQEip5xpENdtHVW5hUvgzChSmEOFPXBOdNQ9dIAmLnSFgb-rwfRyJREyd4gIXOW2SIaNvTZjCT7IR2EO_6I6Liqj8plOtDMXL6XZ1KGmrxdoAnxVao7YvvpcUtZMRnc8wPJkBXEs5rOe15ZJAsatGt3K3MxEi_SiG4taBLPkwBw3Qm9fkPzM_UC5-9PniOCv7ufy4XWQBw246A703gZG8LIZ79nhT6BGZ6K56-Hve9rflq8-823pOZAMz0WxbLfRAu67vIZdXl2THOr9UAttND_eMtpIYhMMIFac5E5QYAoTW_6PCyeBtPV95yr1QfbqZZTNBOsBs6frSRmwcWMEB9MZ4t5taZO9ygq9zfL8lDDcD85QK89ROCm01v7vYnL94lvTOIz817Nw5BU3fZBegbcsnpG6XHfT03yt-WM4DXP3a2Gtyd1Pe3OsD6PyGsOfjBNJbUgC14Pi9iBBJzdMUFQ7jqeAJb9CP3SkyIwC4AFf1b1fhYFcuHln1_Ga07kxc0kntXkGLF3q_qVmduob_LzO6v7Kpv5LkJdXf8PctW_dBFklDa2DzmJEF37d96UWTDohhnwGFFLWRLTIKGWyEsMLgLDJ1o0vFYXwNqIKiQcPuJ7wx0583qGhXgW0eNxQUFBTX-pTUDJuBGzNJ5I5hGOccK_LJ8UZlRTrfRDeQUpC6qqzSsJzMr8ybnn1L0_FVJd9Npdh-jYbdm1TC-Its5363QDECOqjO2NRUvP1GZ4anhtP3OouyUrZIM-7OI-FjHvO5Pf9SILOItY4_IXbV8m-ih2lnj7xmftzoMXOVwf-5q03tLTjeVtOjtdX9EL6wVxMD6uoXPoYNm91qJEVeU4HzvALPz-93mznEJNqLbxKrnkv0EYv3-xN-iPN9HgzcEVFtTYVlEinAEcklcweCdrASgC_wB4egR5zibXcB2fP8yoUJIxpOMICCHdAtK4jkZ4-Qu_bPfBOuelCVKvGVam-MWGlgv2szJDDVqiVQBCJ7hjAoVgVvKmM_Sgbm_zOLizCjqBheGhVcbEBH9t7-7HtjMLdBDJ07ZqWBEkdOIKdy9r-VvQA4Wf9YIjzq5ms6tOzMHDpUZSuQLQ86YykhmJ0yxJB23QyohjebzwWqd5gXtOupahbuhsFL2T_Uf1AR7BARMVFQKtFVmbtK4rrJH6d3w1K-1AANR2KMqwH-cTakV74a0o4u7xxwxeef801dIsFBqGdr_83HgMvrc74NzmLQi-KrRgXUnr-m2lfKXTJhz2S-RmrrMChQu1cVAFzA-FYECqb8VnA55ne3VXyv19DFyLgj2IWaRv-kDHVtzh7P0B8K6bUMICD1_G-wDRPrf9WSlxhmP8-c9uAjbC37gSPWFwyMTTWtqyUJDRBCFKgfJkjLiJe-eawg7KidNDOuiRVBbeTUpwyjvTocAsDpfaQhBWTUT-H5tAe7ZZbgpbjWSB2BxbJwGYxQWeyxoNwFkNzDbi5czkZ6HgmsIP87rQMoIwClg57OfKP3UIoVy7znU-79oMCApSusvsmujlhd&opi=122715837)

*BIO_ctrl()* , *BIO_callback_ctrl()* , *BIO_ptr_ctrl()* and *BIO_int_ctrl()* are BIO "control" operations taking arguments of various types. These functions are not normally called directly, various macros are used instead. The standard macros are described below, macros specific to a particular type of BIO are described in the specific BIOs manual page as well as any special features of the standard calls.

*BIO_reset()* typically resets a BIO to some initial state, in the case of file related BIOs for example it rewinds the file pointer to the start of the file.

*BIO_seek()* resets a file related BIO 's (that is file descriptor and FILE BIOs) file position pointer to **ofs** bytes from start of file.

*BIO_tell()* returns the current file position of a file related BIO .

*BIO_flush()* normally writes out any internally buffered data, in some cases it is used to signal EOF and that no more data will be written.

*BIO_eof()* returns 1 if the BIO has read EOF , the precise meaning of " EOF " varies according to the BIO type.

*BIO_set_close()* sets the BIO **b** close flag to **flag** . **flag** can take the value BIO_CLOSE or BIO_NOCLOSE . Typically BIO_CLOSE is used in a source/sink BIO to indicate that the underlying I/O stream should be closed when the BIO is freed.

*BIO_get_close()* returns the BIOs close flag.

*BIO_pending()* , *BIO_ctrl_pending()* , *BIO_wpending()* and *BIO_ctrl_wpending()* return the number of pending characters in the BIOs read and write buffers. Not all BIOs support these calls. *BIO_ctrl_pending()* and *BIO_ctrl_wpending()* return a size_t type and are functions, *BIO_pending()* and *BIO_wpending()* are macros which call *BIO_ctrl()* .

## Return Values

*BIO_reset()* normally returns 1 for success and 0 or -1 for failure. File BIOs are an exception, they return 0 for success and -1 for failure.

*BIO_seek()* and *BIO_tell()* both return the current file position on success and -1 for failure, except file BIOs which for *BIO_seek()* always return 0 for success and -1 for failure.

*BIO_flush()* returns 1 for success and 0 or -1 for failure.

*BIO_eof()* returns 1 if EOF has been reached 0 otherwise.

*BIO_set_close()* always returns 1.

*BIO_get_close()* returns the close flag value: BIO_CLOSE or BIO_NOCLOSE .

*BIO_pending()* , *BIO_ctrl_pending()* , *BIO_wpending()* and *BIO_ctrl_wpending()* return the amount of pending data.

## Notes

*BIO_flush()* , because it can write data may return 0 or -1 indicating that the call should be retried later in a similar manner to *BIO_write()* . The *BIO_should_retry()* call should be used and appropriate action taken is the call fails.

The return values of *BIO_pending()* and *BIO_wpending()* may not reliably determine the amount of pending data in all cases. For example in the case of a file BIO some data may be available in the FILE structures internal buffers but it is not possible to determine this in a portably way. For other types of BIO they may not be supported.

Filter BIOs if they do not internally handle a particular *BIO_ctrl()* operation usually pass the operation to the next BIO in the chain. This often means there is no need to locate the required BIO for a particular operation, it can be called on a chain and it will be automatically passed to the relevant BIO . However this can cause unexpected results: for example no current filter BIOs implement *BIO_seek()* , but this may still succeed if the chain ends in a FILE or file descriptor BIO .

Source/sink BIOs return an 0 if they do not recognize the *BIO_ctrl()* operation.

## Bugs

Some of the return values are ambiguous and care should be taken. In particular a return value of 0 can be returned if an operation is not supported, if an error occurred, if EOF has not been reached and in the case of *BIO_seek()* on a file BIO for a successful operation.

## See Also

TBA

## Referenced By

**[bio_s_file](https://linux.die.net/man/3/bio_s_file)** (3)