---
title: cosproperty(3) - Linux man page
source: "https://linux.die.net/man/3/cosproperty"
---

# cosproperty(3) - Linux man page

## Name

cosProperty - The main module of the cosProperty application

## Description

To get access to the record definitions for the structures use:  
*-include_lib("cosProperty/include/*.hrl").*

This module contains the functions for starting and stopping the application.

## Exports

install() -> Return

> Types:
> : 
>   Return = ok | {'EXIT', Reason}

> This operation installs the cosProperty application in the IFR.

install_db() -> Return

> Types:
> : 
>   Return = ok | {'EXIT', Reason}

> This operation installs data in mnesia necessary for running the cosProperty application.

uninstall() -> Return

> Types:
> : 
>   Return = ok | {'EXIT', Reason}

> This operation removes all data in the IFR related to the cosProperty application.

uninstall_db() -> Return

> Types:
> : 
>   Return = ok | {'EXIT', Reason}

> This operation removes all data from mnesia related to the cosProperty application.

start() -> Return

> Types:
> : 
>   Return = ok | {error, Reason}

> This operation starts the cosProperty application.

start_SetDefFactory() -> Return

> Types:
> : 
>   Return = Factory | {'EXCEPTION', E}  
>   Factory = CosPropertyService::PropertySetDefFactory reference.

> This operation starts a PropertySetDef Factory.

start_SetFactory() -> Return

> Types:
> : 
>   Return = Factory | {'EXCEPTION', E}  
>   Factory = CosPropertyService::PropertySetDefFactory reference.

> This operation starts a PropertySet Factory.

stop_SetDefFactory(Factory) -> Return

> Types:
> : 
>   Factory = CosPropertyService::PropertySetDefFactory reference.  
>   Return = ok | {'EXCEPTION', E}

> This operation stops the supplied PropertySetDef Factory.

stop_SetFactory(Factory) -> Return

> Types:
> : 
>   Factory = CosPropertyService::PropertySetFactory reference.  
>   Return = ok | {'EXCEPTION', E}

> This operation stops the supplied PropertySet Factory.

stop() -> Return

> Types:
> : 
>   Return = ok | {error, Reason}

> This operation stops the cosProperty application.

[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskU9ZeO9PGDycU7-I71ZIX0fY0ehJIqRaxMCsLzsZByWULn8OFvg2P8Mf_wOmR88imZu74uhX7MzY5KIb228Bm425wgJc8trRFZ8ByYnMHLpE2N_6jlKsR_PTCw5Pe9_yB0fuN1yN6k-Iy5As34ldRcKFKhHSStnQyYljnIPQIt88NVUbsxjrL87__XdQ_2RpVjnYjH0MWisiFW2d95jAtc5By5d4ymTmPY1XAUAGTbPHBphOaRVIiJVX3xadasg4ARd9SYrc003aWmG_AETHhNgLDV6L34O6572t-0yAjnUNLHN76EqZunPY5FKVrCyE8b5g5Ky1tP8cR8kVexxEoJFg31CQWkT62HwiHp0dRrWyIdmn98vOoDgwb0XTqlEWjb8A_wLBdfuQOXU3nG8aqNq_ka-yLfYjRJklkxHhZR6BtWwcxZqnntmLYOtH70kmC7Hn_sVyxAsX5MIRMldRj4kLqES2zcgUFiCEupimG-j8qHB7dohzdzQViP9Znr1AQMWC2z-LV-G67svqqcTPcp7f8wdOiMlMD3CTRil6LLMj5N2AZ8eMz2SSRR1bJ-AksqrT_nWUDZtY-FPs-g1ONqu5iuVYzSDceJHnH3_Qv3gwZw6BvtvvRlWmWVpWRflmi0AzlFb8D_AkAg5AgiuOxXdh3MlDWbsRpI-QiJhKKpHMnUU9LBTPDtsc4A_sr_baKuGWUmhhlXt5hz0_lxhrHwRJAl70QNPTnNqIYNB_OByGzR1PP9a40OrSVfXXlhab4-xvSJj84bKUNyJIfL77Sev03hA6cca8Ig6xma3Gi89PtOJNxxfVcH_Rh8825aD6wbo_36fmaiGOXt2wKXsAGGA5FUNpmTj-Ssjm0CAH9mh_qicw5M-TvpL_rQuvQjZbtoU0wTSFgr1MKowOoOZjP8U__KBq-gEi9u0RuCvopHXL-1v5ZWiuYHWbUN2jYWry6h7CDt-YdmzmSfGPpXRddVR80aYuXXNuzsQ5fNDIiJK953cV9YXv7hfJNyuiMWyghW52aP54M4PgjtCZ7-KSfA2dJ94A5dSNti01IfcEOqKkyJRG08SA8lrZRqVYlvao_BuDqyCbSZsfk_S0hp_fIOpVZbZdfLjacivKicYk_9umSU2GpWU1JolaJ3M6oTp5obZPxC28rgcfMH85VoSeoA_lzuoRJk36pzhXsftEgKySgSW58AOIpN_XPtXjw3RHbDtcX7iSKxV8-PJK_Qe1JbkgszGbxE5xGQ1xlLzoS5R8skX-q_ZzA3dRTM-5kwDeio2hn2369U0dRvYWfgg0hMxGLKPekkB7fak5OzZ9Nrk8WijXe_yJ8o2X7Wo_E-A4lPqAgn4IjsZRRKvM31JOzSYxSVENLishJWMeJzn35LXYSteFO7o4-TW6htVI0euX5gMpLpWFhxJ_8IQxG-Ss4764Ml-p_Zg6VfrwaZPCtwRJD_VTMNCvPjVPCGF6GR7mxKLXRJnCIAwrEOxdql1KFl2_1R73atsPRNKlyF_a4VSVAabhSH0zISbOJDNN5cBFFuiX5muS1XjpMLE63_a63RVGYO7tLtU2hfDEoY7d628z6n7wj2g1e7X3RcAuAI8QYbI4gF-NQUMqNAF25BF2JR_h1JwjySRhw1v4SBXkU6-0Ta8YLnWFXpTIqDQuJdi_-rZmkihCwpm1CwuvNWJ77LGgvOys6AehrIVisGtkYYDipSY5MmD5VPdGifAV4VrcjcedCJTyvi2nUkCP611EYdnJjUT6lauY9DWMgv_fzCP_vZ0nvCboA803BVzIgyZ7JfHtmfBDnAHIsrt0pypb_x3Vk0zMskJ62vk0sJkvNrJU8VCoCRSE-mMexP-hvWUyYIEk5MMcVoczvrgQmX6bYZ7p0FzPuhmFoc-Cf7XGiRbflVAa0D3R2JHj9CICO3haFvsYCAYuAq_G7323W5rzeU94kP_mHqeTZe6fKOc2DEyvalZHawJ4ngGCYjhK5bDtTlu8SocrlcBXCWdeigj2YF-zMaUfxWdGC4cMqP2tyCADxXhgFabG7AEDhboPBwZIAfEoPo_KRJx9H4331UBK7YI0lFCZs3DSg8jc9gwRhjBFYsIsy6SzX4D4gwGUJWrd771geUa9cmBOsFNIhPEulf0ZWxmSvobURhTT2KkyLMWVT0xp4bKIyTQAJmr5u3W696SDZlWW439njOXsGbqahhL2zNpRuU0d5piu64MPBnRxX49hDckn0s0ptb3r_1fnIVfMl6Q0B7bMM1bKIMTKY_31hm2zAvGCaFiXrERr1f6-1nPPr39fns5a597gBGhmSvgvyRydEX7unsZAdPHbk6UflfXQTfyTWV92wP8MViLWkbodryBbrfjZltFbN0jsZsiIMnKTBFGzhY4j7UkKm7GFwnDdwlHwiz1wttBp0mNOv4kqdKgvvYmVv1gJ8oeVUrJOvKQJvol5lcsR4VzqTgNBQpNk6G6ZlMc_81yG2wbqLumBNrMfHVPvCJiQ5O9bWPAe1Y5yq00nSOp&opi=122715837)Learn moreReplayLearn more![](//www.google.com/ads/measurement/l?ebcid=ALh7CaRpaxALXgjRG-AsdcqMxXmk57meuzvySeVlBavh0KFs-uUJdSavpxt5uL9B_RHgZHn3YOQs3nIryhmxx1VZHjDNwEtfIQ)