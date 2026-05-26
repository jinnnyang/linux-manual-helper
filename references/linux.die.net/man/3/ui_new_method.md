---
title: "ui_new_method(3): New User Interface - Linux man page"
source: "https://linux.die.net/man/3/ui_new_method"
---

# ui_new_method(3) - Linux man page

## Name

UI_new, UI_new_method, UI_free, UI_add_input_string, UI_dup_input_string, UI_add_verify_string, UI_dup_verify_string, UI_add_input_boolean, UI_dup_input_boolean, UI_add_info_string, UI_dup_info_string, UI_add_error_string, UI_dup_error_string, UI_construct_prompt, UI_add_user_data, UI_get0_user_data, UI_get0_result, UI_process, UI_ctrl, UI_set_default_method, UI_get_default_method, UI_get_method, UI_set_method, UI_OpenSSL, ERR_load_UI_strings - New User Interface

## Synopsis

```
#include <openssl/ui.h>

typedef struct ui_st UI;
typedef struct ui_method_st UI_METHOD;

UI *UI_new(void);
UI *UI_new_method(const UI_METHOD *method);
void UI_free(UI *ui);

int UI_add_input_string(UI *ui, const char *prompt, int flags,
       char *result_buf, int minsize, int maxsize);
int UI_dup_input_string(UI *ui, const char *prompt, int flags,
       char *result_buf, int minsize, int maxsize);
int UI_add_verify_string(UI *ui, const char *prompt, int flags,
       char *result_buf, int minsize, int maxsize, const char *test_buf);
int UI_dup_verify_string(UI *ui, const char *prompt, int flags,
       char *result_buf, int minsize, int maxsize, const char *test_buf);
int UI_add_input_boolean(UI *ui, const char *prompt, const char *action_desc,
       const char *ok_chars, const char *cancel_chars,
       int flags, char *result_buf);
int UI_dup_input_boolean(UI *ui, const char *prompt, const char *action_desc,
       const char *ok_chars, const char *cancel_chars,
       int flags, char *result_buf);
int UI_add_info_string(UI *ui, const char *text);
int UI_dup_info_string(UI *ui, const char *text);
int UI_add_error_string(UI *ui, const char *text);
int UI_dup_error_string(UI *ui, const char *text);

/* These are the possible flags.  They can be or'ed together. */
#define UI_INPUT_FLAG_ECHO             0x01
#define UI_INPUT_FLAG_DEFAULT_PWD      0x02

char *UI_construct_prompt(UI *ui_method,
       const char *object_desc, const char *object_name);

void *UI_add_user_data(UI *ui, void *user_data);
void *UI_get0_user_data(UI *ui);

const char *UI_get0_result(UI *ui, int i);

int UI_process(UI *ui);

int UI_ctrl(UI *ui, int cmd, long i, void *p, void (*f)());
#define UI_CTRL_PRINT_ERRORS           1
#define UI_CTRL_IS_REDOABLE            2

void UI_set_default_method(const UI_METHOD *meth);
const UI_METHOD *UI_get_default_method(void);
const UI_METHOD *UI_get_method(UI *ui);
const UI_METHOD *UI_set_method(UI *ui, const UI_METHOD *meth);

UI_METHOD *UI_OpenSSL(void);
```

## Description

[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskWvAcmU6D_QWWOP1KMV9ZhiZOo2W90OQY5a-TPovKRiWgQ18dp210wmJ3i_57Im1ttpgSNGyspav7ZIIw6pB5cFYbZuj76yaV84i_A6lXCVUhK3NglZjPQZq_Zo-eCDn3E5b3dzoQCBunDD-m4hyTKRfh9QkaFUT0mHQKDjDRw2KspMmHUK4ZjZdfLSp5X0Q6PSzmwc2DRaHvSfxR4rUoBzMAHxk9VLajmOth5WoRYreQ8dVN1hZ2nJGuh0mzDrjYhncV6HpzgOr1_mwj_N5Q_Nl6ZmufuV8G-ywUBb0HfdGyK5gnKtJDMo4fYxQy-iKpfurqo20f2CwOwgzqizoFnllIL0MIPRN_U-eAaJI6uVW1u2tWkG-g_qM6HeNXLLhxiIyU3KKZ3OdrqpmjdYY6JZhPx_qjvd4mKwc87URikk_-L2Bc7BoO9noy3aWzAvisO74YfSkGWUTFqNUdlq-JSPovQg0IbZF0H2BlhAE33FJZC00KceVowE879oo4we5_RIqBaMhbHik9xA_TS0Yo-k4sY8IxjZRp0k_NKwjFNWpoBJzvV2Kj57aM5igdPDv7_UJkS_EGtizq-Bzcps-SBpRi3CAR3xs_HXAiTXkEwspRJrZw5HE5XNbeNvd4mx5eyexAoTZ_HyYn469avxpYjF8194GBWDL_GMxvJ80X8ztR3GbTQ5RNyCTpryOG0kEtluiYmPBPu7HpXVmZbM35U_Azh8Cggn3_YlrdVdz5gw2hpf-TR5NTW_kYUZXoKTjUFqf_KzHnvTD1Ae5bdJ7taiUN8Q52homeIz2jFz2FmEIr_sNCZf-dZad5TS2UIZUqEiiabe_JWmDoXCd7pA4EAcuA0iaOIn1wUeFUL0no9x2m282r1v2xYqybQ3VuvMW0fGt1Su0zZcrZ9vQ1B4V9pPiF9iDQD8jn_KcXOyvruY3U-ib8OYLAwagS6jtcX6XjCXIfuUK0sWhhC7oSZIVwch3gByIlN8qwT36_ETQHi4HGLUiaS-qwYwaJy8csGFL2y3Yu5HY51ctS3rz4kb8CCRo8wm2fEDtvgkxX6_tA2s3ssor-5hpphERyOVuI2R8Y8a3waKBPHlAJrpjYBthbYkSFRkj-v0Op53Aq2yR5rQVbKAwGF6yO20W1TkS7yxioLFo_RVVwhajXCWxTbdtAq5p2RRP_ET83wzPx-E5Sv3-fb1scIWi3kuZGP87310OJCaBj4nc21TTbGkmmeLaq_DagiUJVlx5DAAgTmXdJmG2oi7Cudvj3sjjyx_hQpllUBXJXL347coSmXicguKmo_-A30S048V-E-hQutsjvaQRjszkfQGHiUVH8EYnw-nlPH_f_CA6Jok0X3uFhTaVh6JrKuHIxqw0ENMW4vbmyKzL12vsWxoypRlAT56eYexbb2AndN50UVVbDV3QRPnrRpVgQOzvnOmnl2MxasTFhjBLWhdmU2oiawiVzc7jfLoGmf4gdBt1OPZ9sOW2SF8GA4h1PBb8RohUrT0qFEQVPfUIKM2pXj1MbfBk-1k2nXf0yLZreE1hxYR4ZOjhGfSRn_q4MhpfxyPpGUXpk8tzjfySH_hwbFFo4HxjLZo476DTQjbgRuHm39h1tbyuy6PO3ahrnDznJb1D7M8x_ZoLenB0yv7PvPsa0ABNz0OnHhTCjGxEwX_pljHYs_SBZI9FrNTxRT5jlsFAY0oi3UKHDekVC0xzq_mVPZGlSi5xpv_rYnCB7CH8IYkGwzYE1YcJHgkl1IAF1W4auffJ6nHQmcRdQ1JkjMkTAlpSjlP4rwGCFMzFLTQ6q3gWSsiJ9Qud2m-qpB5_Iac6fvxneHOcGbpqBG0v3f6GjZzXZHHXm08ZHvCb9eiMbg13QhehGRPhr5QyaA7c7GLj9PNaBzHdHugCRDpc9_nztWd8U11a6-2donPZlRHntX79ezUMpjTFglMMaa1CD7RPI7JruhBfMf5riuqNXD1rfKQNyvP9v77RxZkDUTLxhRnFIzeJP0NwUKwUP_wuHkJgeztHySyQWxUCRJm8mgFFg8TrBlIgADWqPJMtcPHNkAj0h5MSvRPkJcrCXC7BN3jwAJ3vZpAlTZog9HszjISQVETRT2AEVu4xvSLgQ-V2zpB05ZeGMLg4C53WfVIGSmfrKnv21v4zjvkrt89tBSvoW6Ak74U8HIVOd5AXu4ab4gnvyr4baOwxQL9qTo_1KlpVwij6KwsWAFyHSr6sMG1-11M-B8oa5QTBU6LR3QQnLk_AjC-pfkhjthQr-6sk-aMwDcIFxcwOXLYu37AyBLSa3DevRwrsi31h1fNh-xpF3Ls42-UyUhjdLa2pG4vuMXPTOoLG3ztxleZ1slIdQ447OioDxuV8NQHTbVIY7VeAcNGHEbvkWhUtq1i55QFsZQuwDckvyw0N2d0YbpiC5g2FpNRMKlIXFjDlKlDDlAIrhC1eR1ncjKiSDI3Hh6ZK-KBkll79rJ7cc676DawsQz1G9or8gJn9TZhgpmPkBF3xjppwZuPoyU&opi=122715837)Learn moreReplayLearn more

UI stands for User Interface, and is general purpose set of routines to prompt the user for text-based information. Through user-written methods (see **ui_create** (3)), prompting can be done in any way imaginable, be it plain text prompting, through dialog boxes or from a cell phone.

All the functions work through a context of the type UI . This context contains all the information needed to prompt correctly as well as a reference to a UI_METHOD , which is an ordered vector of functions that carry out the actual prompting.

The first thing to do is to create a UI with *UI_new()* or *UI_new_method()* , then add information to it with the UI_add or UI_dup functions. Also, user-defined random data can be passed down to the underlying method through calls to UI_add_user_data. The default UI method doesn't care about these data, but other methods might. Finally, use *UI_process()* to actually perform the prompting and *UI_get0_result()* to find the result to the prompt.

A UI can contain more than one prompt, which are performed in the given sequence. Each prompt gets an index number which is returned by the UI_add and UI_dup functions, and has to be used to get the corresponding result with *UI_get0_result()* .

The functions are as follows:

*UI_new()* creates a new UI using the default UI method. When done with this UI , it should be freed using *UI_free()* .

*UI_new_method()* creates a new UI using the given UI method. When done with this UI , it should be freed using *UI_free()* .

*UI_OpenSSL()* returns the built-in UI method (note: not the default one, since the default can be changed. See further on). This method is the most machine/OS dependent part of OpenSSL and normally generates the most problems when porting.

*UI_free()* removes a UI from memory, along with all other pieces of memory that's connected to it, like duplicated input strings, results and others.

*UI_add_input_string()* and *UI_add_verify_string()* add a prompt to the UI , as well as flags and a result buffer and the desired minimum and maximum sizes of the result. The given information is used to prompt for information, for example a password, and to verify a password (i.e. having the user enter it twice and check that the same string was entered twice). *UI_add_verify_string()* takes and extra argument that should be a pointer to the result buffer of the input string that it's supposed to verify, or verification will fail.

*UI_add_input_boolean()* adds a prompt to the UI that's supposed to be answered in a boolean way, with a single character for yes and a different character for no. A set of characters that can be used to cancel the prompt is given as well. The prompt itself is really divided in two, one part being the descriptive text (given through the *prompt* argument) and one describing the possible answers (given through the *action_desc* argument).

*UI_add_info_string()* and *UI_add_error_string()* add strings that are shown at the same time as the prompt for extra information or to show an error string. The difference between the two is only conceptual. With the builtin method, there's no technical difference between them. Other methods may make a difference between them, however.

The flags currently supported are UI_INPUT_FLAG_ECHO , which is relevant for *UI_add_input_string()* and will have the users response be echoed (when prompting for a password, this flag should obviously not be used, and UI_INPUT_FLAG_DEFAULT_PWD , which means that a default password of some sort will be used (completely depending on the application and the UI method).

*UI_dup_input_string()* , *UI_dup_verify_string()* , *UI_dup_input_boolean()* , *UI_dup_info_string()* and *UI_dup_error_string()* are basically the same as their UI_add counterparts, except that they make their own copies of all strings.

*UI_construct_prompt()* is a helper function that can be used to create a prompt from two pieces of information: an description and a name. The default constructor (if there is none provided by the method used) creates a string "Enter *description* for *name* :". With the description "pass phrase" and the file name "foo.key", that becomes "Enter pass phrase for foo.key:". Other methods may create whatever string and may include encodings that will be processed by the other method functions.

*UI_add_user_data()* adds a piece of memory for the method to use at any time. The builtin UI method doesn't care about this info. Note that several calls to this function doesn't add data, it replaces the previous blob with the one given as argument.

*UI_get0_user_data()* retrieves the data that has last been given to the UI with *UI_add_user_data()* .

*UI_get0_result()* returns a pointer to the result buffer associated with the information indexed by *i* .

*UI_process()* goes through the information given so far, does all the printing and prompting and returns.

*UI_ctrl()* adds extra control for the application author. For now, it understands two commands: UI_CTRL_PRINT_ERRORS , which makes *UI_process()* print the OpenSSL error stack as part of processing the UI , and UI_CTRL_IS_REDOABLE , which returns a flag saying if the used UI can be used again or not.

*UI_set_default_method()* changes the default UI method to the one given.

*UI_get_default_method()* returns a pointer to the current default UI method.

*UI_get_method()* returns the UI method associated with a given UI .

*UI_set_method()* changes the UI method associated with a given UI .

## See Also

**ui_create** (3), **[ui_compat](https://linux.die.net/man/3/ui_compat)** (3)

## History

The UI section was first introduced in OpenSSL 0.9.7.

## Author

Richard Levitte ([richard@levitte.org](mailto:richard@levitte.org)) for the OpenSSL project ([http://www.openssl.org](http://www.openssl.org/)).

[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskWhseycYWykaPZGEKNdw-TV3gfEj65eDFfbxHzZWV420NqSaWpVHcZxG9ai9-XBaFaUOw6tYQZl8H2jNZwrloEF_EmVpCqMU2Jc_Z3NeV-PPee6MiOBhwtsr31QRkX6KVS78cpQP2IJnMc6n5cvJoaWOHfOweqTOVE2sK0KPGAOxUUHdy8553JwRe-AW0K45s9AYMY3IZaDez_6JfbJWW_xq5qlQSOkZTC0BlrS52GihrY-cYaNz9JtY_x2lObGdXxePcZV17iisFgjc0RisNiQA7QeFIujEN4ykyviOCcJjuR8j72zfvFb9u4ihW2vgaR_8jS8BR8hnAw4o3dnsn6-9Tyg9HfUGtlIxWAZPg5Wq7VqGyfJzqAxhhETpFXxRX3UHUClyZAZ__H-xMQAx_9L74q4CdtFfFBzx_Aam-rn3wPdUWCzH8KNCx2cQcZrTsX1lAg_4CyNjyworowDiimyLPZfbzZ5gqtydw4d8af39oo77C4nNMF6IaqF_0GBKuOKWqibvpYPLIvIe5YFo_gefsitNlBaVSD5TdYNxNRBuTafKM4XzmJUkUNrzxhaaFXKa5ZXfmEIHZ02ySTbZjocU9W6VdlxTdZQwthaUS7lO7HHo8CV5oCxGfbvc-NLcb2HZcfAgjOX5ZXXLVkdY66pS_dxO6GAmNi1EXV4PZR-Cx-y2LKmbMftQjKLrb1Gx5CPDPsPd-4s7oDpw2aoXUk2A6GhBkQt9BibOE3Hpmahn9_Qq9XnovWQMY_IIZ0Ot2dOksXX8KDyPC98V7d67TLAYwnShJ24KfjnLQN1QE9EONtZKrAFu8dqKVhf83azkn41WOf_WjtkZfWUvFVrmRRG2IlkjjOQgHv1UFLZ3WtMmHiMfQ73woCFINk7LPJBlfOyvAXmW5AbCWWEBQremJsD2WwX60Cs6G1DsoQEff1AKKvcaTNS4_nGSvwrEUVdaFQNRpfQeae1FzUwsWoW9GssbWCDVOVNzgEjaZLxnTnUIKgoZ5rRR6qm6Xe_cZL4Z7POXXO2nxptY_gD_Ya_3HXlwsyDPiuTJro79_q3PNEbinRGSbOeM_M_RwVVgTElUr1it8cpIyZCxNMFmX6p6pKFMVr3GnfJLS0-r30Rucx83C4x4VOnamdE4tss7yxrRLq-G5DdVhue3luK2gxJbRW9p2CP45P2TW9TsaCwYy7rlOoxQgQbRkSJYutF8DdzjNvxAnfrHyzuY7ElUdmG5rvP_ZO_5Pd8IIv1WidCkj-DwbuFNl59-qQPaXDcNIZltZPqfORLl6gKuR9_yl9Pme7V5Q9YKCr27MIbICnNrn40P7gKUcklzJRTDImxqHBFLfwS2fOKCcGojiy7_okXtep5u6HwjKLEbQxiXU6hFhXbhW461Rmk7OMuKRwrzG5Py7eI-Tpc75qfUteapWthQ0lEs9J7IxCterkC4xtdCvUn0tyP2eDPqLJEOcdiDLxAiJchn_RD4Go4z0z5vhZGCeFmSBG9YYFVbiIhWcX1kooOY-oIWuKDDdARKSABUhp3e3P2ovpLFyZcPaknfGaytg17MKjRtKvT_qSsCZDvJFWf3TlDDNEIQVGa7iTAQVUA3rnRN5k3-rVYVMlZ3ulGOZiAFNQCAuHqMN-ZF4Mkh1WgDaVVl0jeldNOMuHJW157-JhjZXh3Ahd-tlE-oJNTrTePsrrJvltx5-DF4BD1ZnCW6DUNwb8Vh2zDao_lM5L2MYqrYZT1EXhpuYU8nPBCAzFLsu5KHyOkYiUQxNUM5BAYzILy1vci9kRmpwDcQxG86bRmq6DDqf4ql0kAeSTg5YFtdr3E_Mn1qh1l7vhS3G6khFlgqmX0iGfujR142oXrWWAV7VyVnSkciAeZnT9Qe-6Fi_WwG2hpUJVTe_WXUu_hS3hsR0fCWUAXLRF4B2QcHFJ9zyKN-zS0d0zuzf4-tfoF1Tod6An3QM9epGxKaBxT9DANk8k4gkqTRo0Y3Xv2c7p-0TjR144b5pV4zd8k9sr3ammZKN27SFDioAzGUV2eTChH04LCOTFt61onGEsdiglLl7WpEYEo2i-4uXLOQ0CmfJv9L-7BQOcNNsFVcTL5RbCwz6rc47gNA598kfI_HJJA4lyIvITS6yzcMuntEKJyVt3jGB6Z2g4DDbqoRy1745RR9h_E0axMWHqMujsfvasQa1CY2zTAW35FhvmhLqsI-d_pH2hOHtlwyrOBMP5nU2-Yr7o87B-1rJBwOMHULX49pFdFd4bubGfI5R-zioEd3rY_hajbFQx12RvPeO5F0QA6_Ex0aAAdQ4JUzebgyEQpMx1P2NOkcEQLEviX4_V0m2FtrPYwXjZCpGBCRktcq73ri0E1Jtl1ZtSncgMEyXJzyVd0YgH5Pae5j82UsRwbmqkroICyyGQvj337sg9QU3iLHnwmt31rU-jbcBDi3TlqPse6N-1OjzKcG8_Sn4_xpoNypKNyYt90rt60Yy_fHlEWLxStTXw4TFUZjrxIioX1EXeEQeB8RUlIiGc&opi=122715837)Learn moreReplayLearn more