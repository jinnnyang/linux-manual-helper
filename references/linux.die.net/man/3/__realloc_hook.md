---
title: "__realloc_hook(3): malloc debugging variables - Linux man pageTemu"
source: "https://linux.die.net/man/3/__realloc_hook"
---

# __realloc_hook(3) - Linux man page

## Name

__malloc_hook, __malloc_initialize_hook, __memalign_hook, __free_hook, __realloc_hook, __after_morecore_hook - malloc debugging variables

## Synopsis

```
#include <malloc.h>
void *(*__malloc_hook)(size_t size, const void *caller);
void *(*__realloc_hook)(void *ptr, size_t size", const void *" caller );

void *(*__memalign_hook)(size_t alignment, size_t size,
         const void *caller);
void (*__free_hook)(void *ptr, const void *caller);
void (*__malloc_initialize_hook)(void);
void (*__after_morecore_hook)(void);
```

## Description

The GNU C library lets you modify the behavior of ***[malloc](https://linux.die.net/man/3/malloc)** (3)* , ***[realloc](https://linux.die.net/man/3/realloc)** (3)* , and ***[free](https://linux.die.net/man/3/free)** (3)* by specifying appropriate hook functions. You can use these hooks to help you debug programs that use dynamic memory allocation, for example.

The variable **__malloc_initialize_hook** points at a function that is called once when the malloc implementation is initialized. This is a weak variable, so it can be overridden in the application with a definition like the following:

```
void (*__malloc_initialize_hook)(void) = my_init_hook;
```

Now the function *my_init_hook* () can do the initialization of all hooks.

The four functions pointed to by **__malloc_hook** , **__realloc_hook** , **__memalign_hook** , **__free_hook** have a prototype like the functions ***[malloc](https://linux.die.net/man/3/malloc)** (3)* , ***[realloc](https://linux.die.net/man/3/realloc)** (3)* , ***[memalign](https://linux.die.net/man/3/memalign)** (3)* , ***[free](https://linux.die.net/man/3/free)** (3)* , respectively, except that they have a final argument *caller* that gives the address of the caller of ***[malloc](https://linux.die.net/man/3/malloc)** (3)* , etc.

The variable **__after_morecore_hook** points at a function that is called each time after ***[sbrk](https://linux.die.net/man/2/sbrk)** (2)* was asked for more memory.

## Conforming to

These functions are GNU extensions.

## Notes

The use of these hook functions is not safe in multithreaded programs, and they are now deprecated. Programmers should instead preempt calls to the relevant functions by defining and exporting functions such as "malloc" and "free".

## Example

Here is a short example of how to use these variables.

```
#include <stdio.h>
#include <malloc.h>
/* Prototypes for our hooks.  */
static void my_init_hook(void);
static void *my_malloc_hook(size_t, const void *);
/* Variables to save original hooks. */
static void *(*old_malloc_hook)(size_t, const void *);
/* Override initializing hook from the C library. */
void (*__malloc_initialize_hook) (void) = my_init_hook;
static void
my_init_hook(void)
{
    old_malloc_hook = __malloc_hook;
    __malloc_hook = my_malloc_hook;
}
static void *
my_malloc_hook(size_t size, const void *caller)
{
    void *result;
    /* Restore all old hooks */
    __malloc_hook = old_malloc_hook;
    /* Call recursively */
    result = malloc(size);
    /* Save underlying hooks */
    old_malloc_hook = __malloc_hook;
    /* printf() might call malloc(), so protect it too. */
    printf("malloc(%u) called from %p returns %p\n",
            (unsigned int) size, caller, result);
    /* Restore our own hooks */
    __malloc_hook = my_malloc_hook;
    return result;
}
```

## See Also

***[mallinfo](https://linux.die.net/man/3/mallinfo)** (3)* , ***[malloc](https://linux.die.net/man/3/malloc)** (3)* , ***[mcheck](https://linux.die.net/man/3/mcheck)** (3)* , ***[mtrace](https://linux.die.net/man/3/mtrace)** (3)* '9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&Temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEAR-V0C-qbavbu8qxnQCC4E&pixel=true) [](https://www.temu.com/ul/kuiper/un1.html?subj=feed-un&_bg_fs=1&_p_mat1_type=1&_p_jump_id=725&_x_vst_scene=adg&goods_id=601101665671864&adg_ctx=a-8e6c862b~t-ikj1&_x_ns_adx_req_id=db146549-9a34-422b-8638-79962e8590e8&conn_type=CONNECTION_UNKNOWN&_x_ads_creative_id=4117687052000038&_x_ads_sub_channel=other&_x_ns_goods_id=601101665671864&_p_rfs=1&rank_req_id=db146549-9a34-422b-8638-79962e8590e8&viewability=0.15&_x_ads_csite=banner_image&_x_ns_rpg_type=1&_x_ads_account=1534098184&_x_ads_set=2117687052000005&_x_ns_adx_auction_id=QZrWAINHi3cUiRg3gHM0iA&ads_w=870&_x_ads_id=3117687052000005&plcmt_c1=Computers_Electronics_and_Technology_Programming_and_Developer_Software&_x_ns_gid=601101665671864&locale_override=100~en~JPY&_x_ads_channel=adx_google&_x_ns_adx_p_type=1&placement=die.net&_x_cid=mat_-1&_x_ns_plat=web&ads_h=280) [![https://img.kwcdn.com/product/open/0feffb95a4384c599a1484f753eaf00f-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/0feffb95a4384c599a1484f753eaf00f-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1)](https://www.temu.com/ul/kuiper/un1.html?subj=feed-un&_bg_fs=1&_p_mat1_type=1&_p_jump_id=725&_x_vst_scene=adg&goods_id=601101665671864&adg_ctx=a-8e6c862b~t-ikj1&_x_ns_adx_req_id=db146549-9a34-422b-8638-79962e8590e8&conn_type=CONNECTION_UNKNOWN&_x_ads_creative_id=4117687052000038&_x_ads_sub_channel=other&_x_ns_goods_id=601101665671864&_p_rfs=1&rank_req_id=db146549-9a34-422b-8638-79962e8590e8&viewability=0.15&_x_ads_csite=banner_image&_x_ns_rpg_type=1&_x_ads_account=1534098184&_x_ads_set=2117687052000005&_x_ns_adx_auction_id=QZrWAINHi3cUiRg3gHM0iA&ads_w=870&_x_ads_id=3117687052000005&plcmt_c1=Computers_Electronics_and_Technology_Programming_and_Developer_Software&_x_ns_gid=601101665671864&locale_override=100~en~JPY&_x_ads_channel=adx_google&_x_ns_adx_p_type=1&placement=die.net&_x_cid=mat_-1&_x_ns_plat=web&ads_h=280) [![https://img.kwcdn.com/product/open/c84834c6f1d14225a523f0c445680b03-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/c84834c6f1d14225a523f0c445680b03-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1)](https://www.temu.com/ul/kuiper/un1.html?subj=feed-un&_bg_fs=1&_p_mat1_type=1&_p_jump_id=725&_x_vst_scene=adg&goods_id=601103460257775&adg_ctx=a-f171caec~t-ikj1&_x_ns_adx_req_id=db146549-9a34-422b-8638-79962e8590e8&conn_type=CONNECTION_UNKNOWN&_x_ads_creative_id=4117687052000038&_x_ads_sub_channel=other&_x_ns_goods_id=601103460257775&_p_rfs=1&rank_req_id=db146549-9a34-422b-8638-79962e8590e8&viewability=0.15&_x_ads_csite=banner_image&_x_ns_rpg_type=1&_x_ads_account=1534098184&_x_ads_set=2117687052000005&_x_ns_adx_auction_id=QZrWAINHi3cUiRg3gHM0iA&ads_w=870&_x_ads_id=3117687052000005&plcmt_c1=Computers_Electronics_and_Technology_Programming_and_Developer_Software&_x_ns_gid=601103460257775&locale_override=100~en~JPY&_x_ads_channel=adx_google&_x_ns_adx_p_type=1&placement=die.net&_x_cid=mat_-1&_x_ns_plat=web&ads_h=280) [![https://img.kwcdn.com/product/open/c160090cb29c4497860f7509f76bee4f-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/c160090cb29c4497860f7509f76bee4f-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1)](https://www.temu.com/ul/kuiper/un1.html?subj=feed-un&_bg_fs=1&_p_mat1_type=1&_p_jump_id=725&_x_vst_scene=adg&goods_id=601104043484654&adg_ctx=a-7e50d891~t-ikj1&_x_ns_adx_req_id=db146549-9a34-422b-8638-79962e8590e8&conn_type=CONNECTION_UNKNOWN&_x_ads_creative_id=4117687052000038&_x_ads_sub_channel=other&_x_ns_goods_id=601104043484654&_p_rfs=1&rank_req_id=db146549-9a34-422b-8638-79962e8590e8&viewability=0.15&_x_ads_csite=banner_image&_x_ns_rpg_type=1&_x_ads_account=1534098184&_x_ads_set=2117687052000005&_x_ns_adx_auction_id=QZrWAINHi3cUiRg3gHM0iA&ads_w=870&_x_ads_id=3117687052000005&plcmt_c1=Computers_Electronics_and_Technology_Programming_and_Developer_Software&_x_ns_gid=601104043484654&locale_override=100~en~JPY&_x_ads_channel=adx_google&_x_ns_adx_p_type=1&placement=die.net&_x_cid=mat_-1&_x_ns_plat=web&ads_h=280) [![https://img.kwcdn.com/product/fancy/efcf5c35-4b37-4c96-82a6-8ee27b493a8e.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/efcf5c35-4b37-4c96-82a6-8ee27b493a8e.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)](https://www.temu.com/ul/kuiper/un1.html?subj=feed-un&_bg_fs=1&_p_mat1_type=1&_p_jump_id=725&_x_vst_scene=adg&goods_id=601103704808217&adg_ctx=a-ac5fd50e~t-ikj1&_x_ns_adx_req_id=db146549-9a34-422b-8638-79962e8590e8&conn_type=CONNECTION_UNKNOWN&_x_ads_creative_id=4117687052000038&_x_ads_sub_channel=other&_x_ns_goods_id=601103704808217&_p_rfs=1&rank_req_id=db146549-9a34-422b-8638-79962e8590e8&viewability=0.15&_x_ads_csite=banner_image&_x_ns_rpg_type=1&_x_ads_account=1534098184&_x_ads_set=2117687052000005&_x_ns_adx_auction_id=QZrWAINHi3cUiRg3gHM0iA&ads_w=870&_x_ads_id=3117687052000005&plcmt_c1=Computers_Electronics_and_Technology_Programming_and_Developer_Software&_x_ns_gid=601103704808217&locale_override=100~en~JPY&_x_ads_channel=adx_google&_x_ns_adx_p_type=1&placement=die.net&_x_cid=mat_-1&_x_ns_plat=web&ads_h=280)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaQxarrvVx51Wou91dBpnj2smPXuDxVk0DSb2dKd8H2N0ILrnjNhwSSzqF9fWNSTNHSGpQ6j1-_6scAgXOEns0j2hwnuqA)