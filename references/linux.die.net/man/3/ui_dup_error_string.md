---
title: "ui_dup_error_string(3): New User Interface - Linux man page"
source: "https://linux.die.net/man/3/ui_dup_error_string"
---

# ui_dup_error_string(3) - Linux man page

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

[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskV2oyqNqmkQeXjt4nNqjyanWlh9A9EuyNRRRKC_Ik1A_pXX8iQ7gY1kX2BEyZqzWVzI1niC-3GusCyooYvXsK9lwMw2l06MheD3nSHY3j928qgtatF5kl09fJBxOOzYrWg64CDncrxXeDOUBdDfBE7k4UaNo0t_AlJUmfc6hsqXBoaXgmtlaIyjqL3hLSsGR2vVHd9_ALb96Qr8kCBb20kHcCdr_W7QcLxA7u7TbP5KcBiSznNMXWfWi0Cf_ar0QbeHJoGzDxQlXINdU8P26Ss9nYPgfCGSZb-LncpU_I_QHEIW7jvQ8jWHf0-ZKzBPavzw2ak00grG55_RnB-nhWttn-XkmghicnpbAb-1sFBRq7RCSs-ZJ5z-ovCUu5YEfV9AdX230q01Xii0ldP649ouvcU_4lEBfZolYuUIvccByERfeKtQo84yrmmWkZB9jQLagkbL5x4HaLkGvyqHHrFSqLJzWfOM8hUBgsp6T73K_yoFMS1_W6Lk2pj3ZydCrN0HuaudOd1M1A_lvuPz1dvrc1Tw-UoIQyEcpTpA5ApISAaDHT1RcUqY3NHXgG0hN-OF-FtgBMbKNE8h70n-WHW8L4NiP4NL0jrZ2KT7lG1dvCvjNVdJhl0Rny0nJFnqISx5pfr_IgK-OAlmL9TxC6hU_bFdI2IV7eqzSwdpVofp3PotknROvV_BuOgd_Egt-GhL93b3L3hVitABfb_zs7PpIVLOKM0qHt4MdZoOfnXSAcDLJh2QltyOcIXRDEGkvObpK7BWzsYruKbPoUGMr7R_2S8feAhyILuFyn_ACAYoiVczrfEf1m9bGIMN1UP0EIbzrbvJfCstyalt29Q_IrOCpZxkHiqEwhcFCqDXOz9rmt39eKfFJrPj054z2rxKy2rMmq_5gxxCL313w9bHvzccU4Gn72gyGjNTXn3XSZ6746Sd-nyvbOg5LgGcPt2U9IAKuMo6xJqP8FYDuuudYotlPVnIA4O_7U8I6wKepUmHcD6-z-EKZ0dpedLUz6v0ouXtRC123Q9rIsSCUGnB75Oe-Wr3VvYKm9RstU9PqEs1k-BoLIrwjzRCCt12KiHNgwqzoA5KuTEv3SgpZ4h46mj4D3xaFErJ3Uqo3bdgz6om12m3dHhCOO_sNXvaqgbo0UW3ITrdI2oY4a1tiEh7z24Y1-7YEh4AAxRUcblmhfYiYQG5LMCa5vUorijFK6kHqtf2MmauqFbl7y-IK7T-zT_WJuXmPWH3HdSnNtm27BRn0eD652T99kgCQfl0Yu8uf45v5GvZyvE5IaqbHLKTSeO-G3zN-D8sBIapke-4txqhZtPEw7inwcqlazcdIDubGGg9Q-zK0jQAQsWl75606eOCQNdFenHXKUrzv0jbKz7Smj3CGEGhxZgLLSAQnt5crMqvRjArsVMYOI5PP-2js9MhDcvod0QVqZInj8MiG7GvxBg7edqmGKJf8lvKtIH9ql2JxsbaS6wvFcsB3nL4mkKUo9nhPqVNLn0SM1ZS0Ru8wMmk8Pl5AKLqcHb1tHtY8Mx5dhfptU05nXUN3OXiB6pXr8ZmopxpPA42K-3Hcs5NxCxxEp1YnXIS_4KfUno04glZ89USWFoTtvWd8MYRI_KO6sVK86zMdg3kTAFlVsz7VNkASCngOIS2v3qTQUCvr8jIszgjsO4z8ZipKws4gPNaU8HfFdZY0uDijjNMYd8C-5uJY74Gr29hjlzl-gUrea_hUBRO-GJLmfSY4yCPXlTmX-K8oZedlkI8FH5oKpZcHO3_Ucg_THThNrXnc8kMtGoXv5uU4AuqIdFc6mXd0S4-cd8ktwBK1DDT-qslBXJ8L1NsENc-4Nyc-fFwkyIAiTzk8mti4qEXrE3_igle7QxgPGZiOKcNR02HtBSayY88IjgpS047KmG8ocn80OPdh6raty6qEhh0KXNNzdO04MdEEXagdgDl9qf_6iovMOKaHBhTvGG0z-abwyJ9kAABnYTALLOTux7I3-eoYuYyxFQja5Gb0fmTqs9s_R72wjnqplogo8C2dW_umfbC-uL6z5qYIeW674K4VZjP4DXxdJzeXGV2M3Inf95bgYY3ef6aMv5KhGlAX6EAgfvqk8J63SYtyKpUTqomOqjYy2pNlEEUmBy9DhE4eJJt63K2STJgx1wSXEDe4UVdSAGCRR7C638Kzf544o2mszCHPEGrdyRFXm-Ex7b8dzDFmmev3b2YR2A2v6_u5SSE441q0T0nKY9QB8PbJLxO9ok3G6qlM2tL4MIOi3C8y1K6MzE3Fb-zEybG-3XtKZvKQSvp-Q50eSgzsJFKQNTisrTnI52nF01G_1XyeTUF69PUc_pA8599NTf3qcetXgZFuSZ9hvGvLaYTqwx23tePX5TmRzyi6PWT8KfWG2dWALAUdNsmJD2LMPSte78mph1b3CR-mKzSbQIVrvyw4KGymIFzEwKWcF6VsnpgVA2ZJKUsqHYKU3Cbr0C8kG_SdoZ1hpbT3bD0Kg6AJ5ev54f6GTgueMYUkpwS&opi=122715837)Learn moreReplayLearn more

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

[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskU6I_N_WjHIAuFsHAQ-VEVEa9bsAvUMJnEizGquyRCkH7dGCZEUsuTrIJtTfNcWcUxxThlJwKxqpQ_6UXQHF3gs59Ic2aOtsleS7IJxsJdErx-um8Xip6ztMXnjC6pf3Bx-Beb0hB6oW9_GcKTsVvvUjlwOelcj9PZr8tZPPHhZJo4TpUL6-Qcob-s-MccNXGVndJjpf1bMW2mUARPQM42sFZ6Fi7Knl-JkMkGXXRZBRd4WMkTFW3bAJJ-NnE85bnuVOmzmpPS8nSjVCm-h4TfzTAXVvnRmCZbtO_CLx6ic9PE14HqJetqXB3ch9XOj-UmcaS7TUu-XTWNBTBJBrJZBf-zGujuDXzUeTdQkPXbLQZdYitsrrimHTxWEEgoVIACd1m3_5iIiC7XIp-3r5WL3oUw02NYYZ6kOOpbw8hC255YeOy67bfGLGIsYd_VXJfcBT8s0NXq0frTnNo0Z43X2aFEZ9vDxuSQkrnYe3E_CoZ2QhO083K3y7ESsB-ID8_vXBZ-iACVGoch7poNfhBYVyAwN9PIwy2ZsHjHzbuw_tZcrj49oKRQrbPrVRCwVQbcJxd2U-hoV_TGvoG2gcTXYLdRbZhXm7czaBLrw4ePAt3tnmiHbnCiFZwTN9PJVc0DbZqpAelidL_5DOQa1QmH0Jwyh4KeZrmqYg7FwSB17FB-zCiTL-M_Oxs9zGvXOv7GTo5slL2zOeJ_zjwef140SrgWkMhI_zboxkuUX8cBju4mj0iPdtESB0Oh1diSYIuQQbrdxPk4OA5eg1GNh1W1scS9GavRDgsRoWGF4q1iFLu0OWjnCllzKEnvpXv59Uwir878U-iCGPRCj3iPAGJxKcP_ioRnwZ4bPRQcH6NIkD0MKW0oKaFY1nCD-O0_C2o7xP1ThytCR4m5qgYN4Nf7AHURDutmnnLq24hFROWRTRnN0r65-SYofVp0xgsVPXC3ysUfW9AfzY1-RnAj_HyAIogBbduHerpO49LBZ2egt-B8Kdc61f6lGx-Mz7jNgv-1vqfjHi8PB1l-1fmFwiNMC6zXRlvzITlgCgPwbWdFXMVevBkKu_9W1yXFb8lUmBYnHw6_prawZ1-OWZZiWY7UDwNDvcOcNvvxnf0JSobCNosTdr83JTYLtwLj8o_x4bMf1iAF551bG8svoJpXPixW7OsHMKWOHX-5ri5ijvmUnoq4IEbyatfmtTEA3zr-ic_xAYAeVXsGv8R3f90guwelNueZkp2RTht4-C9fC83ZurMzrEqFisImsZA9BcoQK6KLPayKYsEZFMPM5Xvez5xZdlN0HuFmzWdbyvh1FBsiF_EIQJiYbJ_GedAYy7ZhdwLnZUQfjTE7LZSgy-Ml5ho1XfYVJ0zqakIC02fiiX1h_A4ZLtEybwMtTCdb967JS9JW-Avjxkygrp3WzzfTvYynQhx5HLKxemFcPLeHmzeLNJQLYNcuT7qDUPpIZi3urbNiKgA0EDPn3p7GAM7giTdQMxKx9_ZTYtpGvCdaO8pw3aZCRohqX2i-9BVehqHanK09FGWL0gSjOp-prYprx13r7mxgM3KXyWT5X9IRRX0hIWcmG_mmJGyY0NU7AKM0swbCK0i9QfeZBqet0yGDq6WdWg8WUhNiWEEQPf-fmWT4vumiofgOW5ygul1BXz_ZWM5QXHZKuuqA9Ogt9GSEukTFv0ZONoGgnt2B8ppAFgRE61Y54iLnMMKXx-z3MZGusx4KV5KQjWx4sfHmsiaDSG2du6GmHpbZj34Rsk0cZVLcPd6lTblqtcFljmYjH8T6j31XKiQhrkLnZfyEt5RX2a6xbXVcESVRZ080kOmynqAff-jjAeJaRSMSsKmoqV7Qz1kH16gp-HDofId5OXf9Vbs_Ah5j0wmUpMaD20Ys9iQPLxwNF4DQd4wzTy1L3PZsXbNdUS4heXEYqJqaTr3KU6-veDMDDiQeZT19tIMil4q_y6lCBIGyc2mIk0F_usN5uZaEUv4y1Txo_miV-wxUZxJ3GV69n3Q-mQJcYHgNFW2bd06RmBko4hb5vSWNbDw9AIjKflcuwe1nrGB9mQowBSgSU71lesnKI4mJWljVcbP-Fd4U4QIAhWOq9zUE_9_IHo8bll0AoycUuPR-npk6tlZfeqDDra5k0GyexMkn3XdUC8KhXbMkI2o1uur5ovYM6i7SQnNKF2OGHpzItgXm3rnE65BNEu_8FmbNcXD_NIvOMKZl8WFhKbEO2rkpRYHlB3KqCe6zpoBP8CykbxOY134hdZXjQ-YyoAgCvs-jDg_0XN6vOmDpLXKIB1YO54Stsznzkjggi3Az0Q9QHlHPnhUt0bMKrcOEFneKxZhVU6P8LWFeQR0GYCA-9tuNud-ij9SZUbgHp5WC-RDPHXuaA-hwL4AFGormxzOZOBROQ_sK4cDUZw2d3cEHidkbxmhjXbWCnMTfoG8ofPEZqHFlJrP13YC4soTDawDAHdvO6TTRyQlO2n4oQzCRrong38H2nqGco1wiWwSqSAGqZLqI4P-gB&opi=122715837)Learn moreReplayLearn more![](//www.google.com/ads/measurement/l?ebcid=ALh7CaRM6oNsQH0j7i3S9N65PEUBb-1XHaRf8dhAuG6k0SpFSR505W3BYm4JMm0FAfcgRiGqcR-xfOpr5j1DoSRuLxn1rO9_YQ)