---
title: "explain_ungetc(3): explain ungetc errors - Linux man pageTemu"
source: "https://linux.die.net/man/3/explain_ungetc"
---

# explain_ungetc(3) - Linux man page

## Name

explain_ungetc - explain **[ungetc](https://linux.die.net/man/3/ungetc)** (3) errors

## Synopsis

#include <libexplain/ungetc.h>  
const char *explain_ungetc(int c, FILE *fp);  
const char *explain_errno_ungetc(int errnum, int c, FILE *fp);  
void explain_message_ungetc(char *message, int message_size, int c, FILE *fp);  
void explain_message_errno_ungetc(char *message, int message_size, int errnum, int c, FILE *fp);

## Description

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&Temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEJXL4QTmff3oM53LZ_kPg8I&pixel=true) [](https://www.temu.com/ul/kuiper/un1.html?subj=feed-un&_bg_fs=1&_p_mat1_type=1&_p_jump_id=725&_x_vst_scene=adg&goods_id=605864073227211&adg_ctx=a-334595a0~t-ikj4&_x_ns_adx_req_id=3e2e735c-d8c5-4787-a557-c899d5d58d03&conn_type=CONNECTION_UNKNOWN&_x_ads_creative_id=4117687052000036&_x_ads_sub_channel=other&_x_ns_goods_id=605864073227211&_p_rfs=1&rank_req_id=3e2e735c-d8c5-4787-a557-c899d5d58d03&viewability=0.89&_x_ads_csite=banner_image&_x_ns_rpg_type=1&_x_ads_account=1534098184&_x_ads_set=2117687052000005&_x_ns_adx_auction_id=LRLNTr9-2Gg7m3lYJaLAnQ&ads_w=336&_x_ads_id=3117687052000005&plcmt_c1=Computers_Electronics_and_Technology_Programming_and_Developer_Software&_x_ns_gid=605864073227211&locale_override=100~en~JPY&_x_ads_channel=adx_google&_x_ns_adx_p_type=1&placement=die.net&_x_cid=mat_-1&_x_ns_plat=web&ads_h=280) [![https://img.kwcdn.com/product/open/0dba79443be04f109bd6fb2128ce4a7c-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/0dba79443be04f109bd6fb2128ce4a7c-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1)](https://www.temu.com/ul/kuiper/un1.html?subj=feed-un&_bg_fs=1&_p_mat1_type=1&_p_jump_id=725&_x_vst_scene=adg&goods_id=605864073227211&adg_ctx=a-334595a0~t-ikj4&_x_ns_adx_req_id=3e2e735c-d8c5-4787-a557-c899d5d58d03&conn_type=CONNECTION_UNKNOWN&_x_ads_creative_id=4117687052000036&_x_ads_sub_channel=other&_x_ns_goods_id=605864073227211&_p_rfs=1&rank_req_id=3e2e735c-d8c5-4787-a557-c899d5d58d03&viewability=0.89&_x_ads_csite=banner_image&_x_ns_rpg_type=1&_x_ads_account=1534098184&_x_ads_set=2117687052000005&_x_ns_adx_auction_id=LRLNTr9-2Gg7m3lYJaLAnQ&ads_w=336&_x_ads_id=3117687052000005&plcmt_c1=Computers_Electronics_and_Technology_Programming_and_Developer_Software&_x_ns_gid=605864073227211&locale_override=100~en~JPY&_x_ads_channel=adx_google&_x_ns_adx_p_type=1&placement=die.net&_x_cid=mat_-1&_x_ns_plat=web&ads_h=280) [![https://img.kwcdn.com/product/open/111188459d2e40a2bfd7a4551b595d11-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/111188459d2e40a2bfd7a4551b595d11-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1)](https://www.temu.com/ul/kuiper/un1.html?subj=feed-un&_bg_fs=1&_p_mat1_type=1&_p_jump_id=725&_x_vst_scene=adg&goods_id=601105460310867&adg_ctx=a-c6c0aa8c~t-ikj4&_x_ns_adx_req_id=3e2e735c-d8c5-4787-a557-c899d5d58d03&conn_type=CONNECTION_UNKNOWN&_x_ads_creative_id=4117687052000036&_x_ads_sub_channel=other&_x_ns_goods_id=601105460310867&_p_rfs=1&rank_req_id=3e2e735c-d8c5-4787-a557-c899d5d58d03&viewability=0.89&_x_ads_csite=banner_image&_x_ns_rpg_type=1&_x_ads_account=1534098184&_x_ads_set=2117687052000005&_x_ns_adx_auction_id=LRLNTr9-2Gg7m3lYJaLAnQ&ads_w=336&_x_ads_id=3117687052000005&plcmt_c1=Computers_Electronics_and_Technology_Programming_and_Developer_Software&_x_ns_gid=601105460310867&locale_override=100~en~JPY&_x_ads_channel=adx_google&_x_ns_adx_p_type=1&placement=die.net&_x_cid=mat_-1&_x_ns_plat=web&ads_h=280) [![https://img.kwcdn.com/product/fancy/182de8ad-9a84-4667-b31b-326063c902d3.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/182de8ad-9a84-4667-b31b-326063c902d3.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)](https://www.temu.com/ul/kuiper/un1.html?subj=feed-un&_bg_fs=1&_p_mat1_type=1&_p_jump_id=725&_x_vst_scene=adg&goods_id=601102591845303&adg_ctx=a-8647e86d~t-ikj4&_x_ns_adx_req_id=3e2e735c-d8c5-4787-a557-c899d5d58d03&conn_type=CONNECTION_UNKNOWN&_x_ads_creative_id=4117687052000036&_x_ads_sub_channel=other&_x_ns_goods_id=601102591845303&_p_rfs=1&rank_req_id=3e2e735c-d8c5-4787-a557-c899d5d58d03&viewability=0.89&_x_ads_csite=banner_image&_x_ns_rpg_type=1&_x_ads_account=1534098184&_x_ads_set=2117687052000005&_x_ns_adx_auction_id=LRLNTr9-2Gg7m3lYJaLAnQ&ads_w=336&_x_ads_id=3117687052000005&plcmt_c1=Computers_Electronics_and_Technology_Programming_and_Developer_Software&_x_ns_gid=601102591845303&locale_override=100~en~JPY&_x_ads_channel=adx_google&_x_ns_adx_p_type=1&placement=die.net&_x_cid=mat_-1&_x_ns_plat=web&ads_h=280) [![https://img.kwcdn.com/product/fancy/6861dde8-c473-4a54-a17a-592e4f9f9318.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/6861dde8-c473-4a54-a17a-592e4f9f9318.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)](https://www.temu.com/ul/kuiper/un1.html?subj=feed-un&_bg_fs=1&_p_mat1_type=1&_p_jump_id=725&_x_vst_scene=adg&goods_id=606058823142727&adg_ctx=a-2993a6ab~t-ikj4&_x_ns_adx_req_id=3e2e735c-d8c5-4787-a557-c899d5d58d03&conn_type=CONNECTION_UNKNOWN&_x_ads_creative_id=4117687052000036&_x_ads_sub_channel=other&_x_ns_goods_id=606058823142727&_p_rfs=1&rank_req_id=3e2e735c-d8c5-4787-a557-c899d5d58d03&viewability=0.89&_x_ads_csite=banner_image&_x_ns_rpg_type=1&_x_ads_account=1534098184&_x_ads_set=2117687052000005&_x_ns_adx_auction_id=LRLNTr9-2Gg7m3lYJaLAnQ&ads_w=336&_x_ads_id=3117687052000005&plcmt_c1=Computers_Electronics_and_Technology_Programming_and_Developer_Software&_x_ns_gid=606058823142727&locale_override=100~en~JPY&_x_ads_channel=adx_google&_x_ns_adx_p_type=1&placement=die.net&_x_cid=mat_-1&_x_ns_plat=web&ads_h=280)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaR_qDTViuJRqCvhk9uuEktTnnsY0NjjrE6vUA3y85uHiq5Vfi5JIiOI_1o7SMgc-JtxKqM4uuOLqw5iQw5v-1iuaYdwuQ)

These functions may be used to obtain explanations for errors returned by the **[ungetc](https://linux.die.net/man/3/ungetc)** (3) system call.

**explain_ungetc**

const char *explain_ungetc(int c, FILE *fp);

The **explain_ungetc** function is used to obtain an explanation of an error returned by the **[ungetc](https://linux.die.net/man/3/ungetc)** (3) system call. The least the message will contain is the value of strerror(errno), but usually it will do much better, and indicate the underlying cause in more detail.

The *errno* global variable will be used to obtain the error value to be decoded.
*c*

The original c, exactly as passed to the **[ungetc](https://linux.die.net/man/3/ungetc)** (3) system call.

*fp*

The original fp, exactly as passed to the **[ungetc](https://linux.die.net/man/3/ungetc)** (3) system call.
Returns:
: The message explaining the error. This message buffer is shared by all libexplain functions which do not supply a buffer in their argument list. This will be overwritten by the next call to any libexplain function which shares this buffer, including other threads.

**Note:** This function is **not** thread safe, because it shares a return buffer across all threads, and many other functions in this library.

**Example:** This function is intended to be used in a fashion similar to the following example:
: 
  if (ungetc(c, fp) < 0)
  
  ```
  {
  ```
: fprintf(stderr, "%s\n", explain_ungetc(c, fp));
: 
  ```
  exit(EXIT_FAILURE);
  }
  ```

The above code example is available pre-packaged as the **[explain_ungetc_or_die](https://linux.die.net/man/3/explain_ungetc_or_die)** (3) function.

**explain_errno_ungetc**

const char *explain_errno_ungetc(int errnum, int c, FILE *fp);

The **explain_errno_ungetc** function is used to obtain an explanation of an error returned by the **[ungetc](https://linux.die.net/man/3/ungetc)** (3) system call. The least the message will contain is the value of strerror(errno), but usually it will do much better, and indicate the underlying cause in more detail.
*errnum*

The error value to be decoded, usually obtained from the *errno* global variable just before this function is called. This is necessary if you need to call **any** code between the system call to be explained and this function, because many libc functions will alter the value of *errno* .

*c*

The original c, exactly as passed to the **[ungetc](https://linux.die.net/man/3/ungetc)** (3) system call.

*fp*

The original fp, exactly as passed to the **[ungetc](https://linux.die.net/man/3/ungetc)** (3) system call.
Returns:
: The message explaining the error. This message buffer is shared by all libexplain functions which do not supply a buffer in their argument list. This will be overwritten by the next call to any libexplain function which shares this buffer, including other threads.

**Note:** This function is **not** thread safe, because it shares a return buffer across all threads, and many other functions in this library.

**Example:** This function is intended to be used in a fashion similar to the following example:
: 
  if (ungetc(c, fp) < 0)
  
  ```
  {
      int err = errno;
  ```
: fprintf(stderr, "%s\n", explain_errno_ungetc(err, c, fp));
: 
  ```
  exit(EXIT_FAILURE);
  }
  ```

The above code example is available pre-packaged as the **[explain_ungetc_or_die](https://linux.die.net/man/3/explain_ungetc_or_die)** (3) function.

**explain_message_ungetc**

void explain_message_ungetc(char *message, int message_size, int c, FILE *fp);

The **explain_message_ungetc** function is used to obtain an explanation of an error returned by the **[ungetc](https://linux.die.net/man/3/ungetc)** (3) system call. The least the message will contain is the value of strerror(errno), but usually it will do much better, and indicate the underlying cause in more detail.

The *errno* global variable will be used to obtain the error value to be decoded.
*message*

The location in which to store the returned message. If a suitable message return buffer is supplied, this function is thread safe.
*message_size*
: The size in bytes of the location in which to store the returned message.

*c*

The original c, exactly as passed to the **[ungetc](https://linux.die.net/man/3/ungetc)** (3) system call.

*fp*

The original fp, exactly as passed to the **[ungetc](https://linux.die.net/man/3/ungetc)** (3) system call.
**Example:** This function is intended to be used in a fashion similar to the following example:
: 
  if (ungetc(c, fp) < 0)
  
  ```
  {
      char message[3000];
  ```
  
  explain_message_ungetc(message, sizeof(message), c, fp);
  
  ```
  fprintf(stderr, "%s\n", message);
      exit(EXIT_FAILURE);
  }
  ```

The above code example is available pre-packaged as the **[explain_ungetc_or_die](https://linux.die.net/man/3/explain_ungetc_or_die)** (3) function.

**explain_message_errno_ungetc**

void explain_message_errno_ungetc(char *message, int message_size, int errnum, int c, FILE *fp);

The **explain_message_errno_ungetc** function is used to obtain an explanation of an error returned by the **[ungetc](https://linux.die.net/man/3/ungetc)** (3) system call. The least the message will contain is the value of strerror(errno), but usually it will do much better, and indicate the underlying cause in more detail.
*message*

The location in which to store the returned message. If a suitable message return buffer is supplied, this function is thread safe.
*message_size*
: The size in bytes of the location in which to store the returned message.

*errnum*

The error value to be decoded, usually obtained from the *errno* global variable just before this function is called. This is necessary if you need to call **any** code between the system call to be explained and this function, because many libc functions will alter the value of *errno* .

*c*

The original c, exactly as passed to the **[ungetc](https://linux.die.net/man/3/ungetc)** (3) system call.

*fp*

The original fp, exactly as passed to the **[ungetc](https://linux.die.net/man/3/ungetc)** (3) system call.
**Example:** This function is intended to be used in a fashion similar to the following example:
: 
  if (ungetc(c, fp) < 0)
  
  ```
  {
      int err = errno;
      char message[3000];
  ```
  
  explain_message_errno_ungetc(message, sizeof(message), err, c, fp);
  
  ```
  fprintf(stderr, "%s\n", message);
      exit(EXIT_FAILURE);
  }
  ```

The above code example is available pre-packaged as the **[explain_ungetc_or_die](https://linux.die.net/man/3/explain_ungetc_or_die)** (3) function.

## See Also

**[ungetc](https://linux.die.net/man/3/ungetc)** (3)

: push a character back to a stream

**[explain_ungetc_or_die](https://linux.die.net/man/3/explain_ungetc_or_die)** (3)
: push a character back to a stream and report errors

## Copyright

libexplain version 0.52  
Copyright © 2010 Peter Miller

## Referenced By

**[explain](https://linux.die.net/man/3/explain)** (3)