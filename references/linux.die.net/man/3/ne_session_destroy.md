---
title: "ne_session_destroy(3): set up HTTP sessions - Linux man pageTemu"
source: "https://linux.die.net/man/3/ne_session_destroy"
---

# ne_session_destroy(3) - Linux man page

## Name

ne_session_create, ne_close_connection, ne_session_proxy, ne_session_destroy - set up HTTP sessions

## Synopsis

```
#include <ne_session.h>
```

**ne_session *ne_session_create(const char *** *scheme* **, const char *** *hostname* **, unsigned int** *port* **);**
**void ne_session_proxy(ne_session *** *session* **, const char *** *hostname* **, unsigned int** *port* **);**
**void ne_close_connection(ne_session *** *session* **);**
**void ne_session_destroy(ne_session *** *session* **);**

## Description

An **ne_session** object represents an HTTP session - a logical grouping of a sequence of HTTP requests made to a certain server. Any requests made using the session can use a persistent connection, share cached authentication credentials and any other common attributes.

A new HTTP session is created using **ne_session_create** , giving the *hostname* and *port* of the server to use, along with the *scheme* used to contact the server (usually "http"). Before the first use of **ne_session_create** in a process, ne_sock_init must have been called to perform any global initialization needed by any libraries used by neon.

To enable SSL/TLS for the session, pass the string "https" as the *scheme* parameter, and either register a certificate verification function (see ne_ssl_set_verify) or trust the appropriate certificate (see ne_ssl_trust_cert, ne_ssl_trust_default_ca).

If an HTTP proxy server should be used for the session, **ne_session_proxy** must be called giving the hostname and port on which to contact the proxy.

Further per-session options may be changed using the ne_set_request_flag interface.

If it is known that the session will not be used for a significant period of time, **ne_close_connection** can be called to close the connection, if one remains open. Use of this function is entirely optional, but it must not be called if there is a request active using the session.

Once a session has been completed, **ne_session_destroy** must be called to destroy the resources associated with the session. Any subsequent use of the session pointer produces undefined behaviour.

## Notes

The hostname passed to **ne_session_create** is resolved when the first request using the session is dispatched; a DNS resolution failure can only be detected at that time (using the NE_LOOKUP error code); see ne_request_dispatch for details.

## Return Values

**ne_session_create** will return a pointer to a new session object (and never NULL).

## Examples

Create and destroy a session:

: 
  ```
  ne_session *sess;
  sess = ne_session_create("http", "host.example.com", 80);
  /* ... use sess ... */
  ne_session_destroy(sess);
  ```

## See Also

ne_ssl_set_verify, ne_ssl_trust_cert, ne_sock_init, ne_set_session_flag

## Author

**Joe Orton** <[neon@lists.manyfish.co.uk](mailto:neon@lists.manyfish.co.uk)>

: Author.

## Copyright

'9wuvb$&56533>!=|vqc)!273794&4*'76455ptpf/%72;27?45!=wu}a($160016>7&bgipf+!3=04170:%9aihwc)!7277?606'9wuvb$&03134576*>bgipf+!3=062650%9szqa*'7631??13$?ebkpb$&031031;5*>bgipf+!3=25>14;%9aihwc)!7253:043'9efotm(&2056474=&>`dopb/%!=nehu`/!361>5109&>rwvf+!3=37>00:%95u"]" data-creative-load-listener="">  Temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESENwxqby1dIcpuk4gnlJjRyA&pixel=true) [](https://www.temu.com/ul/kuiper/un1.html?subj=feed-un&_bg_fs=1&_p_mat1_type=1&_p_jump_id=725&_x_vst_scene=adg&goods_id=601101665671864&adg_ctx=a-8e6c862b~t-ikiz&_x_ns_adx_req_id=8491e88b-5332-46dc-8c78-72dc48ff93bd&conn_type=CONNECTION_UNKNOWN&_x_ads_creative_id=4117774496005190&_x_ads_sub_channel=other&_x_ns_goods_id=601101665671864&_p_rfs=1&rank_req_id=8491e88b-5332-46dc-8c78-72dc48ff93bd&viewability=0.34&_x_ads_csite=banner_image&_x_ns_rpg_type=1&_x_ads_account=1534098184&_x_ads_set=2117687052000005&_x_ns_adx_auction_id=mYSc7MSIcRBveOSc2LhBIg&ads_w=870&_x_ads_id=3117687052000005&plcmt_c1=Computers_Electronics_and_Technology_Programming_and_Developer_Software&_x_ns_gid=601101665671864&locale_override=100~en~JPY&_x_ads_channel=adx_google&_x_ns_adx_p_type=1&placement=die.net&_x_cid=mat_-1&_x_ns_plat=web&ads_h=280) [![https://img.kwcdn.com/product/open/0feffb95a4384c599a1484f753eaf00f-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/0feffb95a4384c599a1484f753eaf00f-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1)](https://www.temu.com/ul/kuiper/un1.html?subj=feed-un&_bg_fs=1&_p_mat1_type=1&_p_jump_id=725&_x_vst_scene=adg&goods_id=601101665671864&adg_ctx=a-8e6c862b~t-ikiz&_x_ns_adx_req_id=8491e88b-5332-46dc-8c78-72dc48ff93bd&conn_type=CONNECTION_UNKNOWN&_x_ads_creative_id=4117774496005190&_x_ads_sub_channel=other&_x_ns_goods_id=601101665671864&_p_rfs=1&rank_req_id=8491e88b-5332-46dc-8c78-72dc48ff93bd&viewability=0.34&_x_ads_csite=banner_image&_x_ns_rpg_type=1&_x_ads_account=1534098184&_x_ads_set=2117687052000005&_x_ns_adx_auction_id=mYSc7MSIcRBveOSc2LhBIg&ads_w=870&_x_ads_id=3117687052000005&plcmt_c1=Computers_Electronics_and_Technology_Programming_and_Developer_Software&_x_ns_gid=601101665671864&locale_override=100~en~JPY&_x_ads_channel=adx_google&_x_ns_adx_p_type=1&placement=die.net&_x_cid=mat_-1&_x_ns_plat=web&ads_h=280) [![https://img.kwcdn.com/product/open/eee281798acc4c1fb6d70ffaadee2ecc-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/eee281798acc4c1fb6d70ffaadee2ecc-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1)](https://www.temu.com/ul/kuiper/un1.html?subj=feed-un&_bg_fs=1&_p_mat1_type=1&_p_jump_id=725&_x_vst_scene=adg&goods_id=601105626486867&adg_ctx=a-738f8313~t-ikiz&_x_ns_adx_req_id=8491e88b-5332-46dc-8c78-72dc48ff93bd&conn_type=CONNECTION_UNKNOWN&_x_ads_creative_id=4117774496005190&_x_ads_sub_channel=other&_x_ns_goods_id=601105626486867&_p_rfs=1&rank_req_id=8491e88b-5332-46dc-8c78-72dc48ff93bd&viewability=0.34&_x_ads_csite=banner_image&_x_ns_rpg_type=1&_x_ads_account=1534098184&_x_ads_set=2117687052000005&_x_ns_adx_auction_id=mYSc7MSIcRBveOSc2LhBIg&ads_w=870&_x_ads_id=3117687052000005&plcmt_c1=Computers_Electronics_and_Technology_Programming_and_Developer_Software&_x_ns_gid=601105626486867&locale_override=100~en~JPY&_x_ads_channel=adx_google&_x_ns_adx_p_type=1&placement=die.net&_x_cid=mat_-1&_x_ns_plat=web&ads_h=280) [![https://img.kwcdn.com/local-image/s118/21a4885b68/46b114e3-814f-4558-ba66-ab1310a55135_1024x1024.png?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/local-image/s118/21a4885b68/46b114e3-814f-4558-ba66-ab1310a55135_1024x1024.png?imageMogr2/strip/size-limit/200k!/ignore-error/1)](https://www.temu.com/ul/kuiper/un1.html?subj=feed-un&_bg_fs=1&_p_mat1_type=1&_p_jump_id=725&_x_vst_scene=adg&goods_id=605124617419259&adg_ctx=a-16ee6273~t-ikiz&_x_ns_adx_req_id=8491e88b-5332-46dc-8c78-72dc48ff93bd&conn_type=CONNECTION_UNKNOWN&_x_ads_creative_id=4117774496005190&_x_ads_sub_channel=other&_x_ns_goods_id=605124617419259&_p_rfs=1&rank_req_id=8491e88b-5332-46dc-8c78-72dc48ff93bd&viewability=0.34&_x_ads_csite=banner_image&_x_ns_rpg_type=1&_x_ads_account=1534098184&_x_ads_set=2117687052000005&_x_ns_adx_auction_id=mYSc7MSIcRBveOSc2LhBIg&ads_w=870&_x_ads_id=3117687052000005&plcmt_c1=Computers_Electronics_and_Technology_Programming_and_Developer_Software&_x_ns_gid=605124617419259&locale_override=100~en~JPY&_x_ads_channel=adx_google&_x_ns_adx_p_type=1&placement=die.net&_x_cid=mat_-1&_x_ns_plat=web&ads_h=280) [![https://img.kwcdn.com/product/open/682243a23226439882cae59598c5d049-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/682243a23226439882cae59598c5d049-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1)](https://www.temu.com/ul/kuiper/un1.html?subj=feed-un&_bg_fs=1&_p_mat1_type=1&_p_jump_id=725&_x_vst_scene=adg&goods_id=601104131322290&adg_ctx=a-b20686cf~t-ikiz&_x_ns_adx_req_id=8491e88b-5332-46dc-8c78-72dc48ff93bd&conn_type=CONNECTION_UNKNOWN&_x_ads_creative_id=4117774496005190&_x_ads_sub_channel=other&_x_ns_goods_id=601104131322290&_p_rfs=1&rank_req_id=8491e88b-5332-46dc-8c78-72dc48ff93bd&viewability=0.34&_x_ads_csite=banner_image&_x_ns_rpg_type=1&_x_ads_account=1534098184&_x_ads_set=2117687052000005&_x_ns_adx_auction_id=mYSc7MSIcRBveOSc2LhBIg&ads_w=870&_x_ads_id=3117687052000005&plcmt_c1=Computers_Electronics_and_Technology_Programming_and_Developer_Software&_x_ns_gid=601104131322290&locale_override=100~en~JPY&_x_ads_channel=adx_google&_x_ns_adx_p_type=1&placement=die.net&_x_cid=mat_-1&_x_ns_plat=web&ads_h=280)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaS4FEXICwutc0GjV_imffNYcUkJPQH85eE76it06HC0uERDv01yadW63ycZuXPiUfMCU-v84_XunYuX-RQoKH_-1b3wWA)