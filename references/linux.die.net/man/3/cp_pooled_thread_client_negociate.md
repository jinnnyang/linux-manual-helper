---
title: cp_pooled_thread_client_negociate(3) - Linux man pagetemu
source: "https://linux.die.net/man/3/cp_pooled_thread_client_negociate"
---

# cp_pooled_thread_client_negociate(3) - Linux man page

## Name

cp_pooled_thread_client_interface - an interface for thread pool clients

## Synopsis

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEDE6WK_9C1a5TrTVjnDlA2s&pixel=true) ![https://img.kwcdn.com/product/fancy/90aca99a-2ed6-4ca9-abfa-c9c3f714eb76.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/90aca99a-2ed6-4ca9-abfa-c9c3f714eb76.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/111188459d2e40a2bfd7a4551b595d11-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/111188459d2e40a2bfd7a4551b595d11-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/0dba79443be04f109bd6fb2128ce4a7c-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/0dba79443be04f109bd6fb2128ce4a7c-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/182de8ad-9a84-4667-b31b-326063c902d3.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/182de8ad-9a84-4667-b31b-326063c902d3.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaS2hyyttFWqMhgvreP8fglyJpxV4Lr6L7bdRsaSuOvBE_xYRl_GXSZoWyPYmQvH-khoTjrfnusBmfpDNeyLrOVRQ5onqg)

#include <cprops/thread.h>

**cp_pooled_thread_client_interface ***

: **cp_pooled_thread_client_interface_create(**
: 
  **cp_pooled_thread_scheduler *** *owner,* **void *** *client* **, int** *min_threads* **, int** *max_threads* **, cp_pooled_thread_report_load** *report_load* **, cp_pooled_thread_shrink** *shrink* **, cp_thread_action** *action* **, void *** *action_prm* **, cp_thread_stop_fn** *stop_fn* **, void *** *stop_prm* **);**
  
  **void cp_pooled_thread_client_interface_destroy( cp_pooled_thread_client_interface *** *client* **);**
  
  **void cp_pooled_thread_client_get_nb( cp_pooled_thread_client_interface *** *client* **);**
  
  **void cp_pooled_thread_client_get( cp_pooled_thread_client_interface *** *client* **);**
  
  **void cp_pooled_thread_client_get_stoppable_nb( cp_pooled_thread_client_interface *** *client* **);**
  
  **void cp_pooled_thread_client_get_stoppable( cp_pooled_thread_client_interface *** *client* **);**
  
  **void cp_pooled_thread_client_negociate( cp_pooled_thread_client_interface *** *client* **);**

## Description

cp_pooled_thread_client_interface associates an action (thread function) with a **cp_pooled_thread_scheduler** for clients that require a variable number of threads. This interface holds 3 functions pointers that must be supplied by client code:

o report_load - should return a measure of the load for this client's action,

such as the number of open requests the client has to handle o shrink - will be called by the framework to stop one client thread o action - the thread function for this client

application code should call the cp_pooled_thread_client_get* functions to instantiate threads, thereby activating the load balancing framework.

**cp_pooled_thread_client_negociate** should be called by client code on high loads to request additional threads from the framework.

## See Also

**[cp_thread](https://linux.die.net/man/3/cp_thread)** (3), **[cp_thread_pool](https://linux.die.net/man/3/cp_thread_pool)** (3), **[cp_pooled_thread_scheduler](https://linux.die.net/man/3/cp_pooled_thread_scheduler)** (3)