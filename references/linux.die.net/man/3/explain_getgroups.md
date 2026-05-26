---
title: "explain_getgroups(3): explain getgroups errors - Linux man pagetemu"
source: "https://linux.die.net/man/3/explain_getgroups"
---

# explain_getgroups(3) - Linux man page

## Name

explain_getgroups - explain **[getgroups](https://linux.die.net/man/2/getgroups)** (2) errors

## Synopsis

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEAT__jhHXqg3GmI_f3swaQM&pixel=true) ![https://img.kwcdn.com/product/fancy/90aca99a-2ed6-4ca9-abfa-c9c3f714eb76.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/90aca99a-2ed6-4ca9-abfa-c9c3f714eb76.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/111188459d2e40a2bfd7a4551b595d11-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/111188459d2e40a2bfd7a4551b595d11-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/182de8ad-9a84-4667-b31b-326063c902d3.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/182de8ad-9a84-4667-b31b-326063c902d3.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/637900a2/344274e5-4d39-49f6-b504-eaa2ecb6522d/d7d70d31da89d31caf9e99a2c81bd7ed.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/637900a2/344274e5-4d39-49f6-b504-eaa2ecb6522d/d7d70d31da89d31caf9e99a2c81bd7ed.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaQlkYo3sxflZoM8VmJmkhhGm0hCS4OFsVczmsGgV6LfFOR42dFAy1B8foFn282JBjLrfbLL6acWYLg4yNeBQKF6ihTKSw)

#include <libexplain/getgroups.h>  
const char *explain_getgroups(int data_size, gid_t *data);  
const char *explain_errno_getgroups(int errnum, int data_size, gid_t *data);  
void explain_message_getgroups(char *message, int message_size, int data_size, gid_t *data);  
void explain_message_errno_getgroups(char *message, int message_size, int errnum, int data_size, gid_t *data);

## Description

These functions may be used to obtain explanations for errors returned by the **[getgroups](https://linux.die.net/man/2/getgroups)** (2) system call.

**explain_getgroups**

const char *explain_getgroups(int data_size, gid_t *data);

The **explain_getgroups** function is used to obtain an explanation of an error returned by the **[getgroups](https://linux.die.net/man/2/getgroups)** (2) system call. The least the message will contain is the value of strerror(errno), but usually it will do much better, and indicate the underlying cause in more detail.

The *errno* global variable will be used to obtain the error value to be decoded.
*data_size*
: The original data_size, exactly as passed to the **[getgroups](https://linux.die.net/man/2/getgroups)** (2) system call.

*data*

The original data, exactly as passed to the **[getgroups](https://linux.die.net/man/2/getgroups)** (2) system call.
Returns:
: The message explaining the error. This message buffer is shared by all libexplain functions which do not supply a buffer in their argument list. This will be overwritten by the next call to any libexplain function which shares this buffer, including other threads.

**Note:** This function is **not** thread safe, because it shares a return buffer across all threads, and many other functions in this library.

**Example:** This function is intended to be used in a fashion similar to the following example:
: 
  if (getgroups(data_size, data) < 0)
  
  ```
  {
  ```
: fprintf(stderr, "%s\n", explain_getgroups(data_size, data));
: 
  ```
  exit(EXIT_FAILURE);
  }
  ```

The above code example is available pre-packaged as the **[explain_getgroups_or_die](https://linux.die.net/man/3/explain_getgroups_or_die)** (3) function.

**explain_errno_getgroups**

const char *explain_errno_getgroups(int errnum, int data_size, gid_t *data);

The **explain_errno_getgroups** function is used to obtain an explanation of an error returned by the **[getgroups](https://linux.die.net/man/2/getgroups)** (2) system call. The least the message will contain is the value of strerror(errno), but usually it will do much better, and indicate the underlying cause in more detail.
*errnum*

The error value to be decoded, usually obtained from the *errno* global variable just before this function is called. This is necessary if you need to call **any** code between the system call to be explained and this function, because many libc functions will alter the value of *errno* .
*data_size*
: The original data_size, exactly as passed to the **[getgroups](https://linux.die.net/man/2/getgroups)** (2) system call.

*data*

The original data, exactly as passed to the **[getgroups](https://linux.die.net/man/2/getgroups)** (2) system call.
Returns:
: The message explaining the error. This message buffer is shared by all libexplain functions which do not supply a buffer in their argument list. This will be overwritten by the next call to any libexplain function which shares this buffer, including other threads.

**Note:** This function is **not** thread safe, because it shares a return buffer across all threads, and many other functions in this library.

**Example:** This function is intended to be used in a fashion similar to the following example:
: 
  if (getgroups(data_size, data) < 0)
  
  ```
  {
      int err = errno;
  ```
: fprintf(stderr, "%s\n", explain_errno_getgroups(err, data_size, data));
: 
  ```
  exit(EXIT_FAILURE);
  }
  ```

The above code example is available pre-packaged as the **[explain_getgroups_or_die](https://linux.die.net/man/3/explain_getgroups_or_die)** (3) function.

**explain_message_getgroups**

void explain_message_getgroups(char *message, int message_size, int data_size, gid_t *data);

The **explain_message_getgroups** function is used to obtain an explanation of an error returned by the **[getgroups](https://linux.die.net/man/2/getgroups)** (2) system call. The least the message will contain is the value of strerror(errno), but usually it will do much better, and indicate the underlying cause in more detail.

The *errno* global variable will be used to obtain the error value to be decoded.
*message*

The location in which to store the returned message. If a suitable message return buffer is supplied, this function is thread safe.
*message_size*
: The size in bytes of the location in which to store the returned message.

*data_size*
: The original data_size, exactly as passed to the **[getgroups](https://linux.die.net/man/2/getgroups)** (2) system call.

*data*

The original data, exactly as passed to the **[getgroups](https://linux.die.net/man/2/getgroups)** (2) system call.
**Example:** This function is intended to be used in a fashion similar to the following example:
: 
  if (getgroups(data_size, data) < 0)
  
  ```
  {
      char message[3000];
  ```
  
  explain_message_getgroups(message, sizeof(message), data_size, data);
  
  ```
  fprintf(stderr, "%s\n", message);
      exit(EXIT_FAILURE);
  }
  ```

The above code example is available pre-packaged as the **[explain_getgroups_or_die](https://linux.die.net/man/3/explain_getgroups_or_die)** (3) function.

**explain_message_errno_getgroups**

void explain_message_errno_getgroups(char *message, int message_size, int errnum, int data_size, gid_t *data);

The **explain_message_errno_getgroups** function is used to obtain an explanation of an error returned by the **[getgroups](https://linux.die.net/man/2/getgroups)** (2) system call. The least the message will contain is the value of strerror(errno), but usually it will do much better, and indicate the underlying cause in more detail.
*message*

The location in which to store the returned message. If a suitable message return buffer is supplied, this function is thread safe.
*message_size*
: The size in bytes of the location in which to store the returned message.

*errnum*

The error value to be decoded, usually obtained from the *errno* global variable just before this function is called. This is necessary if you need to call **any** code between the system call to be explained and this function, because many libc functions will alter the value of *errno* .
*data_size*
: The original data_size, exactly as passed to the **[getgroups](https://linux.die.net/man/2/getgroups)** (2) system call.

*data*

The original data, exactly as passed to the **[getgroups](https://linux.die.net/man/2/getgroups)** (2) system call.
**Example:** This function is intended to be used in a fashion similar to the following example:
: 
  if (getgroups(data_size, data) < 0)
  
  ```
  {
      int err = errno;
      char message[3000];
  ```
  
  explain_message_errno_getgroups(message, sizeof(message), err, data_size, data);
  
  ```
  fprintf(stderr, "%s\n", message);
      exit(EXIT_FAILURE);
  }
  ```

The above code example is available pre-packaged as the **[explain_getgroups_or_die](https://linux.die.net/man/3/explain_getgroups_or_die)** (3) function.

## See Also

**[getgroups](https://linux.die.net/man/2/getgroups)** (2)

: get/set list of supplementary group IDs

**[explain_getgroups_or_die](https://linux.die.net/man/3/explain_getgroups_or_die)** (3)
: get/set list of supplementary group IDs and report errors

## Copyright

libexplain version 0.52  
Copyright © 2009 Peter Miller

## Referenced By

**[explain](https://linux.die.net/man/3/explain)** (3) [](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskV7wYxRY9XfQILFh4gkaQrQY4LGE9yBreERzuxTCxhv3BkG_nPUbCUo1zwss-0TZxb7C9gbdVPyZeIAi42DteWIb897RxrfW9uQJ5JycGGHyLoBljmlYMagwIxjbqgCc9YLcPqaPNqZVNIc30iXynHLFCcLmA4PaH0npbO9rKSSYtWls4GRuwM7cjKEVQpBo2xQfU2pVKtGkRORWlyzTLQCMfUgzu5XFbS1atEibQxJjs2SgXmkxH1Wr13f7NjenCnh-5UI9p8MhMf3eE6uXC_MxbSuwoUyB67r-PdiD_vK4xU573mK3vRdwxiPCCWwzj2XAFSOCIfzX6PogLRzvyd16nh17bPqd9z0MrMLcmfGbFc8KiQBriVzoo4tJzLZITjNGua9lVhmr8_-0uHnJa1MB38UYBrPZvs71UZjphN8o_Q2_Zw3eu4o0TwUxg83TEpYcByPSJTc0eDFbqGIZGHfqScAY8oFok_JHbOWbJkW1hlPNcJ5d8F-YsfMks1XJeV7AXjlGdm6Rx_fCvUx-ZRuX7I1gOmWCh8-s02xGVbEquiQu571PleXDRRAhzWDh6lSBeayQs7NwHEBtityUXqzzBe3e0jGXXSCHp5WyfxNmEvbREjCzeL0XmyLNPZarZcbuSuLdpEdJ1no4mNdaoIhEXosl7Sjyl3lgjAkNjQz1_wmocAetCGSCcRwhUPQg7JaoRQjgHBa4fg1EP8vQYcpzPctyzmhXeG27TKXZKV1-Tefm-H8Z_dm9p2MbRP67TIa70b-C7vX3XYVjX2NTbfXCXZ4Qp77BfrXsGXoH5r0AQbUIzY586412pkQ4NfsGns0s0iUu_tqddVODLofZnOJMdb_FmrF3cPWp4niO_AxyBwvJpyyJZD0szC6QiH67DohsEyQvmUUXh0NA9LECTqlPykor5oRPubNwFXSzf9HnIScbXR-7KkaX2h6TtgMxDI9hwDUFI9VTZGl4E14QYUSQWyV7zSsb7eUIBUGar4orrN6boJxkREsQVJqKCP-NdtQPrmSE8Z4YbT5ShaePhyDJZP7PFLGb80e4OFufKzC8JL-mvkOwP224rSwgySGPKjbcUu-Hoq0VBoYxM93peDlrUWOyqTn-Rn02UUJ_Kx7xNnTcVeLvsvcoUvmwwWAzzS1P2Xg1rt2IreKcO_8m2ZIqtTWBMPiqnc01x9bgB3gyuyaeeuqjntG8KzOdwwIy7fyO86BPiOO6oZa1GncC78tLR2dWYvQElrmZniIqRFlyETKEVYbQ1rGaq78uq1np4l42TdgAGs4INmG0vpPfniZfcZYMF_7YvsH6NsdTLZ5bpB4kiuWwXqtGQq284_o3Jh0oLTBYnM4mQyueaq9_upXdGfy3NV211X6e9kaC1do0z7eeV8F898QW0fIUYXGgvIxr5pkqKVldm47BoFjKYABfdxkLWueozbyDvyLlRXa1GUNAa2TG9srAnm_vvQ2opscu3TH1FY8VdyvaFtP4LJjAJuko-023z06H7fPRQqNVPHxQsbAFbbtNFCOMlEziRnemRFLsyEHa3PFDeRZCtnoJPUccPELIr4ZVr_XoGXTB3-6LmbmpqNwaT1oO2jy5etl0otTsz04xPsEm8xGhZRX1APXA0lAr43VLUIBqPKWeibP1D79XyLfciOBjm7cKqnL2F2ZxY7KqKDwgixmMh83wHWqbEVCCsqTuruIOmXaeuJKAUi9tDNR7pO_7AIm9h_U0f3mzOnsuBUsVvXKf1WgiaWZzXU1dWSJs8ExXn-ZhC58kLLHs9XxCcJS6NoDmLUey-j2ukDlv8f8IYiap_QC2PlKG5A5lMsjTjWxZ4_uC-zgrAiy1AF4fMoHgvWe5hZN0exPEx8qCg1-7E--xQgDFTUtf2KOza6i4cs_wBIjueJLYkfgE6Y90tkRHQvHSrqpYX-dcSi3SSAyCWHG3YuPuSjYLiHu9UiLIV1JdKLEoOHPvSA7T5-x717xIkf7_UyTZBeW630DDnbu2p_V7JQMhLef0jpH_zfpCWNEnKOt2TXQG337HElkEe1MKZDNnefAzJLVqaPsVlwJCKJ7Ers1BKUMiNzH3IbJEZahrj3P5RTM8Ed2tLXhgy7nCYsvrXNuS7y57224bkepZ0Tm567XDMGkd90xxEcfO47HYOTyEHCGAghVsFz6B7LD2AHZI1teyGqVG6kielYMYXMmdOpd9krUTw48nVUHs2F634B71WHLjq4POCdjelf2uq19mKRNwsVnyaITKccPNAS8SUp5mLfvcKp2PatISca4vpnrO-IjFwy9FR6WnF-CXJgtOtipzfUOpzttPtWnqiZ0KcleDtpb2TKdbJu3hCgx4oAU82o64dtnL-GjPbfGNIXRJ4rJuk0LqWAyDywmG3yRL2cT3za3UBjob24ds5bzpkaLHfbmWjRbCJraff2qz5w78URCopB8tVEmfh8E-JsngeAYYnaJaZA6VrWZ4XQXkH6BzNDEXO8s_LxgjQwY5uqxCOFL0xMibwh5LN1DZa5sCdF9Uo6esqEi5xvNVgRCYHZDl69bC0PoG4AWLZK4Vzl8ShIRmR0Ieg&opi=122715837)Learn moreReplayLearn more![](//www.google.com/ads/measurement/l?ebcid=ALh7CaSxRkaVaSzgFkgMEtIs24Zlmj66hyIG06RIpyH4gBHZGp4plBsr_t6ZaU_b7-DX32fJsnCIqz9UOtSRhMq8-xS9YXfOAw)