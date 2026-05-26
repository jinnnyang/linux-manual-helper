---
title: cp_rbtree_destroy(3) - Linux man pageTemu
source: "https://linux.die.net/man/3/cp_rbtree_destroy"
---

# cp_rbtree_destroy(3) - Linux man page

## Name

cp_rbtree_create, cp_rbtree_create_by_option, cp_rbtree_destroy, cp_rbtree_destroy_custom - red-black tree constructor / desctructor functions

## Synopsis

#include <cprops/rb.h>

**cp_rbtree *cp_rbtree_create(cp_compare_fn** *cmp* **);  
cp_rbtree ***

: **cp_rbtree_create_by_option(int** *mode* **,**

**cp_compare_fn** *compare_fn* **, cp_copy_fn** *copy_key* **, cp_destructor_fn** *free_key* **, cp_copy_fn** *copy_value* **, cp_destructor_fn** *free_value* **);**

**void cp_rbtree_destroy(cp_rbtree *** *tree* **);  
void cp_rbtree_destroy_custom(cp_rbtree *** *tree* **,**

**cp_destructor_fn** *dk* **, cp_destructor_fn** *dv* **);**

## Description

**cp_rbtree_create** allocates and initializes an red-black tree object with the given compare function. The compare function should follow this prototype:

```
int cmp(void *a, void *b);
```

and return 0 for matching keys, > 0 if a > b and < 0 if a < b (strcmp semantics). The created tree is not synchronized (COLLECTION_MODE_NOSYNC mode bit is set).

**cp_rbtree_create_by_option** allows specifying an initial operation mode. Note that unless COLLECTION_MODE_NOSYNC is set on the *mode* parameter, tree operations are synchronized. The *copy_key* and *copy_value* functions are used on insertion if COLLECTION_MODE_COPY is set. If COLLECTION_MODE_COPY is set and either of these is NULL, inserted keys and / or values are inserted directly rather than copies.  
The *free_key* and *free_value* functions are used on item removal or tree destruction if COLLECTION_MODE_DEEP is set. If COLLECTION_MODE_DEEP is set and either of these is NULL, no cleanup is performed on keys and / or values. This makes it possible to apply the copy/ deep mechanism to keys or values only.

**cp_rbtree_destroy** recursively deallocates the tree structure using the current mode settings. **cp_rbtree_destroy_custom** sets the COLLECTION_MODE_DEEP mode bit and destroys the tree using the given key and value destructor functions. Specifying a NULL destructor function or functions precludes key deallocation, value deallocation or both.

## Return Value

**cp_rbtree_create** and **cp_rbtree_create_by_option** return a newly allocated cp_rbtree object on success or NULL on failure.

## Referenced By

**[cp_rbtree](https://linux.die.net/man/3/cp_rbtree)** (3) '9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&Temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEBKVHeQoRgAttr35WgedZhI&pixel=true) [](https://www.temu.com/ul/kuiper/un1.html?subj=feed-un&_bg_fs=1&_p_mat1_type=1&_p_jump_id=725&_x_vst_scene=adg&goods_id=601100676705681&adg_ctx=a-35498198~t-ikj8&_x_ns_adx_req_id=c053f18c-f092-4498-ae4c-08731b42b017&conn_type=CONNECTION_UNKNOWN&_x_ads_creative_id=4117774496005186&_x_ads_sub_channel=other&_x_ns_goods_id=601100676705681&_p_rfs=1&rank_req_id=c053f18c-f092-4498-ae4c-08731b42b017&viewability=0.28&_x_ads_csite=banner_image&_x_ns_rpg_type=1&_x_ads_account=1534098184&_x_ads_set=2117687052000005&_x_ns_adx_auction_id=e_ORjaEppWzaibPC9AVA0A&ads_w=631&_x_ads_id=3117687052000005&plcmt_c1=Computers_Electronics_and_Technology_Programming_and_Developer_Software&_x_ns_gid=601100676705681&locale_override=100~en~JPY&_x_ads_channel=adx_google&_x_ns_adx_p_type=1&placement=die.net&_x_cid=mat_-1&_x_ns_plat=web&ads_h=280) [![https://img.kwcdn.com/product/fancy/90aca99a-2ed6-4ca9-abfa-c9c3f714eb76.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/90aca99a-2ed6-4ca9-abfa-c9c3f714eb76.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)](https://www.temu.com/ul/kuiper/un1.html?subj=feed-un&_bg_fs=1&_p_mat1_type=1&_p_jump_id=725&_x_vst_scene=adg&goods_id=601100676705681&adg_ctx=a-35498198~t-ikj8&_x_ns_adx_req_id=c053f18c-f092-4498-ae4c-08731b42b017&conn_type=CONNECTION_UNKNOWN&_x_ads_creative_id=4117774496005186&_x_ads_sub_channel=other&_x_ns_goods_id=601100676705681&_p_rfs=1&rank_req_id=c053f18c-f092-4498-ae4c-08731b42b017&viewability=0.28&_x_ads_csite=banner_image&_x_ns_rpg_type=1&_x_ads_account=1534098184&_x_ads_set=2117687052000005&_x_ns_adx_auction_id=e_ORjaEppWzaibPC9AVA0A&ads_w=631&_x_ads_id=3117687052000005&plcmt_c1=Computers_Electronics_and_Technology_Programming_and_Developer_Software&_x_ns_gid=601100676705681&locale_override=100~en~JPY&_x_ads_channel=adx_google&_x_ns_adx_p_type=1&placement=die.net&_x_cid=mat_-1&_x_ns_plat=web&ads_h=280) [![https://img.kwcdn.com/product/637900a2/344274e5-4d39-49f6-b504-eaa2ecb6522d/d7d70d31da89d31caf9e99a2c81bd7ed.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/637900a2/344274e5-4d39-49f6-b504-eaa2ecb6522d/d7d70d31da89d31caf9e99a2c81bd7ed.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1)](https://www.temu.com/ul/kuiper/un1.html?subj=feed-un&_bg_fs=1&_p_mat1_type=1&_p_jump_id=725&_x_vst_scene=adg&goods_id=601101341813815&adg_ctx=a-441be2b4~t-ikj8&_x_ns_adx_req_id=c053f18c-f092-4498-ae4c-08731b42b017&conn_type=CONNECTION_UNKNOWN&_x_ads_creative_id=4117774496005186&_x_ads_sub_channel=other&_x_ns_goods_id=601101341813815&_p_rfs=1&rank_req_id=c053f18c-f092-4498-ae4c-08731b42b017&viewability=0.28&_x_ads_csite=banner_image&_x_ns_rpg_type=1&_x_ads_account=1534098184&_x_ads_set=2117687052000005&_x_ns_adx_auction_id=e_ORjaEppWzaibPC9AVA0A&ads_w=631&_x_ads_id=3117687052000005&plcmt_c1=Computers_Electronics_and_Technology_Programming_and_Developer_Software&_x_ns_gid=601101341813815&locale_override=100~en~JPY&_x_ads_channel=adx_google&_x_ns_adx_p_type=1&placement=die.net&_x_cid=mat_-1&_x_ns_plat=web&ads_h=280) [![https://img.kwcdn.com/product/open/2024-09-03/1725348962877-3088dcfb607b475d8545c52166d6e058-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/2024-09-03/1725348962877-3088dcfb607b475d8545c52166d6e058-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1)](https://www.temu.com/ul/kuiper/un1.html?subj=feed-un&_bg_fs=1&_p_mat1_type=1&_p_jump_id=725&_x_vst_scene=adg&goods_id=601099657924495&adg_ctx=a-de470724~t-ikj8&_x_ns_adx_req_id=c053f18c-f092-4498-ae4c-08731b42b017&conn_type=CONNECTION_UNKNOWN&_x_ads_creative_id=4117774496005186&_x_ads_sub_channel=other&_x_ns_goods_id=601099657924495&_p_rfs=1&rank_req_id=c053f18c-f092-4498-ae4c-08731b42b017&viewability=0.28&_x_ads_csite=banner_image&_x_ns_rpg_type=1&_x_ads_account=1534098184&_x_ads_set=2117687052000005&_x_ns_adx_auction_id=e_ORjaEppWzaibPC9AVA0A&ads_w=631&_x_ads_id=3117687052000005&plcmt_c1=Computers_Electronics_and_Technology_Programming_and_Developer_Software&_x_ns_gid=601099657924495&locale_override=100~en~JPY&_x_ads_channel=adx_google&_x_ns_adx_p_type=1&placement=die.net&_x_cid=mat_-1&_x_ns_plat=web&ads_h=280)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaSPkcQiY84D-XBKI97py8kp0xJHgqKdz7irUICtW5AJEScsDJA0FEb_sJGcQzmmmA5aSKh32BAwaUj9OhQvZnqAcRh1Pw)