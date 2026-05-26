---
title: "explain_waitpid(3): explain waitpid errors - Linux man page"
source: "https://linux.die.net/man/3/explain_waitpid"
---

# explain_waitpid(3) - Linux man page

## Name

explain_waitpid - explain **[waitpid](https://linux.die.net/man/2/waitpid)** (2) errors

## Synopsis

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&[![](https://tpc.googlesyndication.com/daca_images/simgad/4719595567788508527)](https://googleads.g.doubleclick.net/aclk?sa=l&ai=CD-EAnWgCasuPBvbhs8IPrd_iwQPUgfmDhwG41_LR5hWl1Y-XjQ4QASCHifUBYImLxIT0E6AB7LPywAHIAQKoAwHIA8kEqgToAU_QQ2W_8gM_XQCMnJvTtrNnFLeuBrkRdm9W5en2eZMwgsO1csl26sSUelLQggTwuJYYRJ51Yp_K4xpFTjfPjFXV0yJ2Um1DRp1rUHT-G-nW6AJxcru1XQlIw825OtgjLEgmEhwU5oFJzBhBgl9ulDF_cx4qcO9aI7BSvTQeS5IJy38VZxZS3ZUtRO7p530DALhzLI6mc2URvXIWFioozs-v7GYz8JajzpIiMjnkknKJoWNHDbhg2C-AJPd4ftBmJB2o4iHKgNzzu6l5WrZsYQ9tOT7zY9kq-NajwRPIOWQjcHeovzf4R5PABKy0hqXWBYgFluLd5legBgKAB_zLjb8CqAenzLECqAfi2LECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrEC2AcB0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOljRvZuGtLKUA7EJVqm4zBkGu5iACgGYCwHICwGiDAOQAQGqDQJKUMgNAeoNEwiV1pyGtLKUAxX28EwCHa2vODjwDQKIDgnYEw3QFQGYFgHKFgIKAPgWAYAXAbIXEBgBKgoxODYyNzc5NjQyUAa6FwI4AaoYFwkAAAAA8PL4QBIKMTg2Mjc3OTY0MhgBshgJEgKqUxgCIgEA0BgB6BgBwhkCCAE&ae=1&gclid=EAIaIQobChMIi9KchrSylAMV9vBMAh2trzg4EAEYASAAEgIuT_D_BwE&num=1&cid=CAQS5AEABaugfbRKK1G8qkrGsxswVkoMlmrfYBxgXWZ1IvRp86M_owZz4gYK0tQDQfCGzq_5nbeo6eeJF9EW72lBebCCIoqlNmT4z0sB7cw5E7Z5tZ9zatJdgBWzOWcRmROZqoRTIRTWoEFNkWS9o3QL29VH6IlXQEvlq2R0XafEtISPQefoXd9OrsOsmP4kCJn7ilaEWlDtUaUSvyZ2TcX407KQU3eYRirQ0P9BGdNLyfZsYeOG8SZgldbCyY3XCYdfYaUd1P3xMSgMDAyVpMmnGt6BvZbSHtCwy6cfw1pYsAUZ9B-4RdoYAQ&sig=AOD64_2tLWoaFcMjM4EUYfFtKh1f6cc0uQ&client=ca-pub-5823754184406795&rf=2&nb=2&adurl=https://madmuscles.com/funnel/taichi-v163-unsx/step-one%3Futm_source%3Dgoogle_display%26utm_medium%3D194961840684%26utm_campaign%3D23569330454%26utm_content%3D797539799722%26utm_term%3D%26camp_name%3D%26asn%3D%26utm_target%3Dv()_tm1(martarts)_tm2(taichi)%26utm_adname%3DTaiChiQ5CLV2_v10_cYM_dYM_pic_MM_tm1(martarts)_tm2(taichi)_len_p(google)_aS_gM_300x250_29-12-25%26gad_source%3D5%26gad_campaignid%3D23569330454%26gclid%3DEAIaIQobChMIi9KchrSylAMV9vBMAh2trzg4EAEYASAAEgIuT_D_BwE)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskWBfg_eyDSGImC6KsC37wWKEPy1gfyF04WG64b8Gbd7uRfDcF0XgWRK4PmQYy5BoDN1LUdRbclrtFhMDlNktyO0eVCTJlK_h9WHxru-PlBnioIyiJCKPLsocb2Duu3hntR3pYAaOi_EixTy1fUKN4aW04FJmyvwEy-TFkZN62Q66HJ-4mlzPDD6Je_eeHIcIR3zXmQq3o0HgWoRAyFwmBSyheARGvk0QtKT5-yPoEY9232B5_voQ6IqH6XoMCTQ_0MomC5awKUpsiuuoUhS98-k6lRtPakPFgY07QQzmemSiY_Wrgx0qlCsnddvUduadjzayEAreJACd4iY1zzFCwRBCCtB35yWscBhUUwT8ux-JWmAZRl1xL2ZqJ5q2BuqWfpyN2MwUCaMJneJL81UpwEiFWqLaYD_d9oAI_8Gb_7CMZR8sRPtqVU-uRhaLcpjmrvZcWe7KvFdT4fuO5w8IoYvaIJ7lhMG1aENSTFzF8Bb5fnyDxOEpSfDYbbtV1xn0Vn1xoDq7X0sPNZE1gIL7gUCXZHS0goA_vABIBJ5-ZiM4YG7zW0mgRyaUFYSLmaY8cck7UufqV09WSlJgHPpXTgN9sn5kqufUNyJ4bozGF8vsA-uW_8bM1sUDPrsqaVqmRO-v6cZpx7wvtnzTIjc7t9SPDbKsHfknJwDBMP-etNJ64kypUpqpIUkEqf64J1l07mrcOLXmILXwORUdftvH-j_33diag3nJvhBFQNknV1m2BMjg_sCFKmupck7-iUYOqAV5mzM1vMNjHK90epm9IrmJe2GpoxY_OkIllmA3MqOjTkOiV3Xsc6fPzcbLgcFyOEv0nTnL2-eDW0ExDOjQMvyHk5uCOqB2N7HScVKqqb3GLG3hzI0j2sSzk6ebxnimiusmie2s1GLAEWU_8uTF65MF7PVZpqBHjXG0WrjFiBYD_tJRzN7WnOu35ijUdPFa979VpGnyZ-1lPufKadmjm6zrya_5tZ-BlC8XZUnql-0S0pghCIEDhOaHi-kFKTyYJ85AfIAq-ty76Lc1TqeEr3RZA4uUBQJW_rBLe_GkQTxdJDKATEr1KzWuYOqhPTC4NMQNkmoKZrQnoYil_9P5Mh6xUv2CLFBCxYm_Xu0aG3gQgONd0BcvAzf9Sqko408TG-T2k0Igi8oJpV3_0lRxUmMQDkHjJ8N_kB6s6BW-YGGAMjQIHjFuNqnXNMw3oAXfmM6FmlFKTplp-zpv8dLJmb02fRbvIOAY9Hceh-DxRTV8-pFpJuNPJYVlaoiJUZf1pHq8P4x8ta175dRoAekgRHExBQl2Ba3zlXspEQqGr3IL-1XCpZjuhL96gGbVX-V9UVKlEnsvLASvC6ldKXtEyYmoEebvZnLnl1TVJ_HUEbUly9QuoUEnWQH4WjR2d0Fqt9wthAUQq7fH-CXDwAuJ1ftXXa30ccobAKP-4jkRic26p9iSW0wCCs2cTpWhbicq60z3nWAZXPOipI5pVAMvBmjapT-4wMYnFS1vOWKNxzOf0ppHDt8nI3denahKL5cOaIPippWwL_eNDA0THvoEy7mMKU_gUO7N1BdPiw9Wd1Yqiyl_iXsZ9tTyxVjAwAPEyaS_nA4SU_HjBQYP0-zXjGBzCCCXSjrcjbXbCl627mnKaU7jc9pO5Cyg2Q1DQsJp4sRLvPvGbTw2GRs16_clgnOuskB04Lj4vPmXCSE8wA1xq1wEldYJtCONf0_tnGwfCwGH3RPd5LTHZ75hFXFJwan4bLEn0MyaNsERgGzzzbS2iwzID0DybX7gNfXFyuvdQUyC42ApLR2h1FHenoD4j8DfWLx6fFGlGktRcwL_jP-RWuhn7xcp-7vjmm-qTMzJ5GkuWHENvX9Q3etjdNboiT1GOqzekXaI3_Q8F3eWSMX1Ipgz5n898Vigf-7Yx6wqgG3nP8zX_NiA3RY0itoTk1jqUpO9xYv69fs2LSZ9tt9gkipf10SYc7O0K8uUc-XERHgA4gdUQRv_7acrZK-2IH-t07ybY_VPMK8Sgme1bzajhwmrJDbsccperPOH0ShcAnQP3qpCHIx7CE7WCKkjTuGBBtrfElVcBt5EFS1WL0yGmGS2jx3WxCSbFtluOaN2G2pZcroj1q6GQJYBd3q030PUd4o6csGCO1XoIL3lX5kxJ8JHwZGVlHMLbop-J15DIIQLq-6t2Vjt0ySbxBTsSMeM0f136uw7Z3KQ04JuprB63-xf3Gglc3CyekC819SLtzus-5yoTrRDzlvui9Hkk4gEbZaTiYbrd62Q_YmPjq2pu1a2Nuc8n8qHOTf_on9IHTp_utWGyPPjAKC_lwktrNybo462LrRlFljXbuJS4NGPZQhFp1mEusaJB4Ce_AfimHAVraq5WgnDAwhBcVn0k0mpET2YHgq9494atuRSXbtotfcqS0FrM_delUyGrgJSQl4ES5pATtQvefRdEBgNiszX6h82nzpRW1iSKlN2_ZICkBFWme0IXAVcbA9lmY0Sb6rhUorPcaFpBAhr5CX7bcjBILSr3D12D5l26UpA_MyOnDs8wBUAWI_1afygr0aWJYFyKSDHELiVELiCVgfQhIYwQrJgbq4wZaJ8zFPZNdAgsF5uRRGtyrGz80aNoBWClH9wzNpmC0doJ1UoKV2ZqIeboPJeVreXrGk2lZJm4rtyRjYKcVBcfpQyIiX8fRxzVws_-ZlNgerFOfiAdoQ4OAQiDFXFBQJH0-WSSEMg-8Pc_dfivziRUo4zemXFh65TWf7j9sX0v0&opi=122715837)

#include <libexplain/waitpid.h>  
const char *explain_waitpid(int pid, int *status, int options);  
const char *explain_errno_waitpid(int errnum, int pid, int *status, int options);  
void explain_message_waitpid(char *message, int message_size, int pid, int *status, int options);  
void explain_message_errno_waitpid(char *message, int message_size, int errnum, int pid, int *status, int options);

## Description

These functions may be used to obtain explanations for errors returned by the **[waitpid](https://linux.die.net/man/2/waitpid)** (2) system call.

**explain_waitpid**

const char *explain_waitpid(int pid, int *status, int options);

The **explain_waitpid** function is used to obtain an explanation of an error returned by the **[waitpid](https://linux.die.net/man/2/waitpid)** (2) system call. The least the message will contain is the value of strerror(errno), but usually it will do much better, and indicate the underlying cause in more detail.

The *errno* global variable will be used to obtain the error value to be decoded.

This function is intended to be used in a fashion similar to the following example:
: 
  ```
  if (waitpid(pid, status, options) < 0)
  {
      fprintf(stderr, "%s\n", explain_waitpid(pid, status, options));
      exit(EXIT_FAILURE);
  }
  ```

*pid*

The original pid, exactly as passed to the **[waitpid](https://linux.die.net/man/2/waitpid)** (2) system call.

*status*

The original status, exactly as passed to the **[waitpid](https://linux.die.net/man/2/waitpid)** (2) system call.

*options*

The original options, exactly as passed to the **[waitpid](https://linux.die.net/man/2/waitpid)** (2) system call.
Returns:
: The message explaining the error. This message buffer is shared by all libexplain functions which do not supply a buffer in their argument list. This will be overwritten by the next call to any libexplain function which shares this buffer, including other threads.

**Note:** This function is **not** thread safe, because it shares a return buffer across all threads, and many other functions in this library.

**explain_errno_waitpid**

const char *explain_errno_waitpid(int errnum, int pid, int *status, int options);

The **explain_errno_waitpid** function is used to obtain an explanation of an error returned by the **[waitpid](https://linux.die.net/man/2/waitpid)** (2) system call. The least the message will contain is the value of strerror(errnum), but usually it will do much better, and indicate the underlying cause in more detail.

This function is intended to be used in a fashion similar to the following example:
: 
  ```
  if (waitpid(pid, status, options) < 0)
  {
      int err = errno;
      fprintf(stderr, "%s\n", explain_errno_waitpid(err,
          pid, status, options));
      exit(EXIT_FAILURE);
  }
  ```

*errnum*

The error value to be decoded, usually obtained from the *errno* global variable just before this function is called. This is necessary if you need to call **any** code between the system call to be explained and this function, because many libc functions will alter the value of *errno* .

*pid*

The original pid, exactly as passed to the **[waitpid](https://linux.die.net/man/2/waitpid)** (2) system call.

*status*

The original status, exactly as passed to the **[waitpid](https://linux.die.net/man/2/waitpid)** (2) system call.

*options*

The original options, exactly as passed to the **[waitpid](https://linux.die.net/man/2/waitpid)** (2) system call.
Returns:
: The message explaining the error. This message buffer is shared by all libexplain functions which do not supply a buffer in their argument list. This will be overwritten by the next call to any libexplain function which shares this buffer, including other threads.

**Note:** This function is **not** thread safe, because it shares a return buffer across all threads, and many other functions in this library.

**explain_message_waitpid**

void explain_message_waitpid(char *message, int message_size, int pid, int *status, int options);

The **explain_message_waitpid** function may be used to obtain an explanation of an error returned by the **[waitpid](https://linux.die.net/man/2/waitpid)** (2) system call. The least the message will contain is the value of strerror(errno), but usually it will do much better, and indicate the underlying cause in more detail.

The *errno* global variable will be used to obtain the error value to be decoded.

This function is intended to be used in a fashion similar to the following example:
: 
  ```
  if (waitpid(pid, status, options) < 0)
  {
      char message[3000];
      explain_message_waitpid(message, sizeof(message), pid, status, options);
      fprintf(stderr, "%s\n", message);
      exit(EXIT_FAILURE);
  }
  ```

*message*

The location in which to store the returned message. If a suitable message return buffer is supplied, this function is thread safe.
*message_size*
: The size in bytes of the location in which to store the returned message.

*pid*

The original pid, exactly as passed to the **[waitpid](https://linux.die.net/man/2/waitpid)** (2) system call.

*status*

The original status, exactly as passed to the **[waitpid](https://linux.die.net/man/2/waitpid)** (2) system call.

*options*

The original options, exactly as passed to the **[waitpid](https://linux.die.net/man/2/waitpid)** (2) system call.

**explain_message_errno_waitpid**

void explain_message_errno_waitpid(char *message, int message_size, int errnum, int pid, int *status, int options);

The **explain_message_errno_waitpid** function may be used to obtain an explanation of an error returned by the **[waitpid](https://linux.die.net/man/2/waitpid)** (2) system call. The least the message will contain is the value of strerror(errnum), but usually it will do much better, and indicate the underlying cause in more detail.

This function is intended to be used in a fashion similar to the following example:
: 
  ```
  if (waitpid(pid, status, options) < 0)
  {
      int err = errno;
      char message[3000];
      explain_message_errno_waitpid(message, sizeof(message), err,
          pid, status, options);
      fprintf(stderr, "%s\n", message);
      exit(EXIT_FAILURE);
  }
  ```

*message*

The location in which to store the returned message. If a suitable message return buffer is supplied, this function is thread safe.
*message_size*
: The size in bytes of the location in which to store the returned message.

*errnum*

The error value to be decoded, usually obtained from the *errno* global variable just before this function is called. This is necessary if you need to call **any** code between the system call to be explained and this function, because many libc functions will alter the value of *errno* .

*pid*

The original pid, exactly as passed to the **[waitpid](https://linux.die.net/man/2/waitpid)** (2) system call.

*status*

The original status, exactly as passed to the **[waitpid](https://linux.die.net/man/2/waitpid)** (2) system call.

*options*

The original options, exactly as passed to the **[waitpid](https://linux.die.net/man/2/waitpid)** (2) system call.

## See Also

**[waitpid](https://linux.die.net/man/2/waitpid)** (2)

: wait for process to change state

**[explain_waitpid_or_die](https://linux.die.net/man/3/explain_waitpid_or_die)** (3)
: wait for process to change state and report errors

## Copyright

libexplain version 0.52  
Copyright © 2008 Peter Miller

## Referenced By

**[explain](https://linux.die.net/man/3/explain)** (3)