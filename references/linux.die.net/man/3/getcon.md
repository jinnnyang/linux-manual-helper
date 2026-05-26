---
title: "getcon(3): SELinux security context of process - Linux man page"
source: "https://linux.die.net/man/3/getcon"
---

# getcon(3) - Linux man page

## Name

getcon, getprevcon, getpidcon - get SELinux security context of a process.

getpeercon - get security context of a peer socket.

setcon - set current security context of a process.

## Synopsis

**#include <selinux/selinux.h>**

**int getcon(security_context_t *** *context* **);**

**int getprevcon(security_context_t *** *context* **);**

**int getpidcon(pid_t** *pid* **, security_context_t *** *context* **);**

**int getpeercon(int** *fd* **, security_context_t *** *context);*

**int setcon(security_context_t** *context);*

## Description

**getcon** retrieves the context of the current process, which must be free'd with freecon.

**getprevcon** same as getcon but gets the context before the last exec.

**getpidcon** returns the process context for the specified PID.

**getpeercon** retrieves context of peer socket, and set *context to refer to it, which must be free'd with freecon.

**setcon** sets the current security context of the process to a new value. Note that use of this function requires that the entire application be trusted to maintain any desired separation between the old and new security contexts, unlike exec-based transitions performed via ***[setexeccon](https://linux.die.net/man/3/setexeccon)** (3)* . When possible, decompose your applicaiton and use setexeccon() and execve() instead.

Since access to file descriptors is revalidated upon use by SELinux, the new context must be explicitly authorized in the policy to use the descriptors opened by the old context if that is desired. Otherwise, attempts by the process to use any existing descriptors (including stdin, stdout, and stderr) after performing the setcon() will fail.

A multi-threaded application can perform a setcon() prior to creating any child threads, in which case all of the child threads will inherit the new context. However, setcon() will fail if there are any other threads running in the same process.

If the process was being ptraced at the time of the setcon() operation, ptrace permission will be revalidated against the new context and the setcon() will fail if it is not allowed by policy.

## Return Value

On error -1 is returned. On success 0 is returned.

## See Also

***[selinux](https://linux.die.net/man/8/selinux)** (8)* , ***[freecon](https://linux.die.net/man/3/freecon)** (3)* , ***[setexeccon](https://linux.die.net/man/3/setexeccon)** (3)*

## Referenced By

**[avc_context_to_sid](https://linux.die.net/man/3/avc_context_to_sid)** (3), **[getexeccon](https://linux.die.net/man/3/getexeccon)** (3), **[security_compute_av](https://linux.die.net/man/3/security_compute_av)** (3), **[setfscreatecon](https://linux.die.net/man/3/setfscreatecon)** (3), **[setkeycreatecon](https://linux.die.net/man/3/setkeycreatecon)** (3), **[setsockcreatecon](https://linux.die.net/man/3/setsockcreatecon)** (3), **[string_to_security_class](https://linux.die.net/man/3/string_to_security_class)** (3) '9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&[](https://www.admaster.cc/privacy "ad")[This 12-Minute “Trick” Relieves Shoulder Pain For Good](https://tracenep.admaster.cc/ju/ic?tn=2ce2e6e33746b4224011d22068a89c02&trackingid=01e10bd6479fe57757a1ccfa12caec81&acid=35131&data=r4e4PiSzztuNCCwoIOx4HpPp24yK_FLzLeNFD1kBh5-YhyMRJ_gonZ9nGd_6re5Qn7q_L4BBz2sUzviEjHiDbhNLvINt0CiXSsccvI9TLuB-S3rxkFjz07xPFZs0pzO_7nVwzGMgfdVkBU41HAOzinEoCXTf1mdIDuxj7nqEVH_Uj-sjfGsY2gDEH8rUjp7e5US89DXeHZJDBFdfQzwZiEnsJj5uTpR4ZHQdpDPQpHBNAgK5vupX7HWuGlw_oWAHPqlCUUx1J5BtxgV8r_GWcXQcvfVadUFy35sbFhEwmNAyR3-BtntkIj2zwwXVGh6EREEJ1O6BO3Eg-1FfFWm-8ozGs39IQVAD2aJb62c-u8HmTn4amcp8xBHNWa914SGieMQb0Y0Ih8dc_fyKN5kP9PmjlD4shJfEXDhZH9oQHEwyDofaMSlvmNbzl8b_qDz_CqsxybZPqN40lwr0AooGtufXl3ZVS86s-HeWMH5eFjWOpm5-MaHUfBl0-CjQb10_grjRDTcsfoWrz80WGJ7cZhkvRX2HGdxoAKJAZkibeV7VSicVQEbaMPCukGALBu2zmsT3OEL3kPrdP7eum0TxgGs0GtTGkhbXG5BCOagZceURaen37Z6-r8rPbzW36N_OJGNrPOsHWGziJoPTfpg_GkyxxWV_LSmkqr0PRQ3q2OMIGi1rny4DzjbUODA3sw23wvItOqbWAhc8IvXV14bcAEFlne9Zw1_Y0G8A5I5SKNzc58zUwJIA5KIZupvJzQs92vOzgG2K08w8LTz8OMFEAn5KedysUiFswJh58f97-5XMlKDA8fzA8-4ZDihuEfoL8sB_ZvIssmzrIDDZ0hVVbCIF0igRQVS3pGWjQRp1OmnEbf4VA8a59QKjXW_LR_k8MZGzsLx996M4HYGej_cTPtfwagwe7UHAtACQb4hF-iEeI4r0uZyEntqmDID5rLCRPBk6OnxeWkLQidYBYhTg-PudimH_iuasmCy9sXuxLiA6nscXWYKEOeCHxOS8M59BKHeQJwtsey3OJu6PYyVQVclqYi3yZx9yLIStNyjwEoTlZoyWfv7HVqb7rrxl2IlttDYpB5o8FBphu3hJOMUGXU8hYsrY8AvKPhtCBX-kMYe9KSwHehG8BAWaM5kf9_iIQdgUt6KjIsbExFYksXpEV1N5KNs-tka-I2WA2ali3OMlAwilKRXYqU84bhhoxXWWwYF2mmE7d2iKycOIqRxOo-F-Ts8UDjmB3gUGMyf30IofPDqHP87VzKoU-Q_W4-vNbSQUTzcnkP5jjzFxi8VCSodN3SKOfl3mNPhWu8CSXLtItM_NbtkjyPuR4ChWvy3zJglH3NNo272Vgx9mSsOp1J6fQCNe-oxRSYhMI9eyda8xK-acuc6IQc-zUjJr-laFNfB1D7TBGKB_sMOhhcvzrDUZyfRj0Db6aLP_HVaFh_ickt2MY1d_H3NCK44PalrM9s_M12a9k-UiFInnc1Y7eknxoJPwmo-MFsMbTBWIHVc3U28lWnfEEeRW141RqxaKZ7_c79U-7M2FwMO_dZHzYu8wR4z2ufu7mE4pRG1lSFDkQAOvfftt7l08llfoIZYjS2vtw2BBhtxcV5m6AbWMt4_NVpQgHcaEVOIbDltrvNSeNvSmRTo38UF9M5OYMi2P6_xTlCd5keiQeFR2IxSKHAY5GZGx9-TTN5KKB4X5HMyHbWdFH9d7y1gvKhU8BDYOJg9GEQdJtxmbxo4Gq4qmhCO-OOOxD7EDVH-yVRUljZkZodwESSVKwIpie7RAUjbnpH4rNv5_XBcB_bp_7VWh1GRxlGQIIyuAoXPfvOL-L3VV_KW3HM_pnPltV7SPv9aDAJ7cB5f4FlocavcNrwJhDIHnpWub-x96Bks5A3-OMuueoVjW7PJ1gf6WvdpGs0dJg876TavkafGjHQV1_5gEK5kkT6QKx8YKmvFwXvZvb-v_vykV1k7aC9G_p2_KrshsAAZeMjWyWHIE0t_Tw60xO91fVMajHvJFWg0IEhyK2TxZkJolRB-gmoL9TTehheQGG343KcgtTf1sNIvtbJf0yV_aZRddzyJbFWVRFjPfU44C6wBYOhe_xZfrZhqTBLXcAPwU87wVFwaU1apDSxjLQv4xZ0-wRbdOMK9ydUpm7uX1xdxpGYd7876cmMzsiBw1sap2nUhucoE-0_4kC1wDZ-fm70cEhwiNrQVFM9DrJyM96PG4TAjFllf_r5TwH853TZIFofg3VGmN9DAa-JZhpLqQzhTllXPkgCFX75VTSs1bsx0VIWzVT3vMQStihxcCEHl_mo0qmZpyBDn1NMhFag&uid=mid_ec00a4ecb4765eafdc0ae7b411bcfa5f&mguid=&ap=0.170685&tid=102&gprice=PHsADyMm3kh5lgYs4Q1PCPIhglBfXPpf2hSZgTNwqMY&campaignid=4849826&google_click_url=https://adclick.g.doubleclick.net/aclk%3Fsa%3DL%26ai%3DC02x8XnsCaqTyNrOFodAPhrKviQiltoSEe8z8yrWgE8CNtwEQASCHifUBYMkGyAEJqAMByAMCqgTPAU_Q-hNyzfXXYqv8sqMNv-_5KjGRTVt2mnG1MEoe-N4Q3FwcuVwYNcNZ4eVQPQi19G4kp7CJeLnNOd1g3xtUOYW6toUxqZydpqrQM5LjtXdS2PTR-O2zxmSL-0NK33Pz8CuXcV5JeINWyzxnur4_U6nTQIpGdywIGfuHf_dJLvSYAyM1ACG6fod9ZPDyigrOGvsA57aGdFsXFMW23wWrULEDwXBWbR7GxBNHBJPcsFhS_1hRjsOSgtO2zJlFv8GqF239sHOLhtFCmc8-9av0P4AG1OqakpDN7ZndAaAGIagHk9ixAqgHlNixAqgHldixAqgHpr4bqAeW2BuoB6qbsQKoB_-esQKoB9-fsQKoB62-sQKoB7_TsQLYBwDSCC4IgGEQATIIioKAgICAgAg6D4BAgMCAgICAqIACqIOQEEi9_cE6WID78vfFspQD-gsCCAGADAGqDQJVU-oNEwj7n_P3xbKUAxWzQggEHQbZK4GIDgnQFQGAFwGyFxAYDCoKOTI0NjQ0NTY0NFABqhgXCUjhehQEmgBBEgo5MjQ2NDQ1NjQ0GAE%26num%3D1%26sig%3DAOD64_3Qeouzo_25YHn-B4XV9r1vOeYzxQ%26client%3Dca-pub-5823754184406795%26adurl%3D "This 12-Minute “Trick” Relieves Shoulder Pain For Good")![](https://tracenep.admaster.cc/ju/ic?tn=2ce2e6e33746b4224011d22068a89c02&trackingid=01e10bd6479fe57757a1ccfa12caec81&acid=35131&data=eTX2IQgk5MHzThSCU7QnOazddYO9J4ynRxJbOR87VRwx2okFUA2mwtwQoKNdbk-z7GilHgPIykPaM8fAPNXVtnr-vus0DAam0KhimQ8zpwMU_BLmAusKuYvXp-jZUdPD4cW8hzcZ9toJtJXjSjJn9WbruEQhWEzhVuT4YiAJizErdY0lJPg3vMz3VhXhImeTGN-OuhLia4sVRsoEYVwW8FKKxfhBoiccAZSG-yXFvN1Mk2VlaxPtplfNKHcLgCoE0kD0AQnEVEVfNEJdY6wYlUY8QJ0PyoA4RcBpGW2W805WUpc00YfKmtWpqKsxbPXDpbKJfH9OYXYZfQPozEoVyWNvdtCMfkGoEwDCLGmx8x45ChBCqq7Jbup4fJTHJYIOUaYo0qXs2BHk0intn_KQmCl8UOnk_ttJrkRLD2x_MrgyPgTYxqZAPEGZKio0r941uzSiBnhKmFFjQ4v9IegfT1nKySgmDcECMMlACCx7II97KBR01ZS3i1iG7UtoIRR6RseErXiBi9ZaiHI3dIdHbGjKfbeuWmWa5V9yar7ZT2gVjx6CFnBNHO-Ghv9xQcz8cKfxMnIT9MBDax4WgLqWCNfLtr6KHKbGjU0Ls8mD9SxTgMNqmPkh3WO66vxPiETz8--VyrHY7jq9wDfBWEF43Pm8RTS4e2viX0KsRVfzNVROz09z2u4SajQ5JlnALmmhwr0gcnsseqQxETqfMdS75LsQsTLSyzAfHt5Sn3g6Mc5OK2h6-YTHugMVyid2nFkZjL_b3Rnz386xGNhbdEUpWoUCMWZjI7pMHk1b-0rqkSzOEG977MAKmfjMIN-gSjjk2bHF9aWcXEOtQjOYjxfQaPrxOf7LEij0GQxYUm_vXGYvzEiMoqYhFxgfP8JlirAFBBc5YplJuv7DuIJUPw515LXM3knhvMjj6gyJTWP98gQSPIDFv51mXDJ2hkUwlNjd2BkU4uGhZRECEwdEplx48v9wdBPfwhqnOgOjpkMDNIj1RkhaI5y5LKdJ4vT9Eya5V79czXTsLAI8ga3laozGfeIXm7Fq_zYiTiwDrlnmf4O-g-fzpleh7PaN2Cx9X8aWsevAv08qCh6tdFwPDWXsPeEp7P7DprZJ5ksqqQA-KWL7T2FPhWHpcjybi4VvBBUAiny8vCPbSqVIwxDrEVXxOhsel5TaEjPlJBZF2GfYFCxlS35tAuSv4LNL2hM1lZefRLPWo4qNbYF9kTUHLDafmuoALpUehlViskDsp4srrJ9ZHr-umLHntCo_gjazvlfGlzIXQ3jSsEzN8hjkeTxWYonXMp822u7b56LVUzZ79vOpGrTZNDiSYxO5jm7uAvKGpQRBB6QpCRKMW55YdSUYNNwixohxAv49Dgjl51hVzrlAew1PvgD1HBtwUGj30xBF7OfDQvWo_KCuSFzLoo0heqKFZ8eDWW0NX_gBzmGPTslk8NrglgVoum6KgkNMcUhKijmhvDqCMHzaoEUGdt73auEP_BaosrxxXjJZxrL5wky-a7zN4zDtz0KyWIP5PI1vFR7WgGSYlNSagYTKdQL-6eZT7NeEylnVpwyKfkxIEJAs7bDIrjggJhUS9sfKi6Rkq8dziA6c0QW2LM8eKLU25qLcB6J7Yhiylp-RCXqteisFVF84GS0278YJnewoKakYd5hiHo1mJozQc5etI60ybA9dVoxfIpLjTxk0Xs19pCiDzLd61RAr34rtWBDD5meqNG91Q_X50O6Jym5tCTGqW0XDL9ywJ-eLtPR8Mqr-7htPsokobfAZ81cZN9wjDhYDk3jf-nmN2pPlRjI6y1PXkw&uid=mid_ec00a4ecb4765eafdc0ae7b411bcfa5f&mguid=&ap=0.170685&tid=102&c_sync=1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaQP1zuvgq7EYRlLOf4SRZ9XpPN7L6Gc_7azFFhdl6SHtlzlc7lfZPmfpYLF1Yhefq0BdhsQlhjEr49lJIXh3wnGCBMz_A)