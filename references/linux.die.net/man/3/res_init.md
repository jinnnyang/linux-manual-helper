---
title: "res_init(3): resolver routines - Linux man page"
source: "https://linux.die.net/man/3/res_init"
---

# res_init(3) - Linux man page

## Name

res_init, res_query, res_search, res_querydomain, res_mkquery, res_send, dn_comp, dn_expand - resolver routines

## Synopsis

```
#include <netinet/in.h>#include <arpa/nameser.h>#include <resolv.h>extern struct
state _res;
int res_init(void);
int res_query(const char *dname, int class, int type,unsigned char *answer,
int anslen);
int res_search(const char *dname, int class, int type,unsigned char *answer,
int anslen);
int res_querydomain(const char *name, const char *domain,int class, int
type, unsigned char *answer,int anslen);
int res_mkquery(int op, const char *dname, int class,int type, char *data,
int datalen, struct rrec *newrr,char *buf, int buflen);
int res_send(const char *msg, int msglen, char *answer,int anslen);
int dn_comp(unsigned char *exp_dn, unsigned char *comp_dn,int length, unsigned
char **dnptrs, unsigned char **lastdnptr);
int dn_expand(unsigned char *msg, unsigned char *eomorig,unsigned char
*comp_dn, char *exp_dn,int length);
```

Link with *-lresolv* .

## Description

'9wuvb$&56533>!=|vqc)!273794&4*'76455ptpf/%72;27?45!=wu}a($160016>7&bgipf+!3=04170:%9aihwc)!7277?606'9wuvb$&03134576*>bgipf+!3=062650%9szqa*'7631??13$?ebkpb$&031031;5*>bgipf+!3=25>14;%9aihwc)!7253:043'9efotm(&2056474=&>`dopb/%!=nehu`/!361>5109&>rwvf+!3=37>00:%95u"]" data-google-av-itpl="22" data-google-av-metadata="la=0&xdi=0&" data-google-av-naid="1" data-google-av-override="-1" data-google-av-rs="2" data-google-av-slift="" data-google-av-ufs-integrator-metadata="CpgBCjltb2RlbF9wZXJzb25fY291bnRyeV9jb2RlX0NOX3BlcnNvbl9yZWdpb25fY29kZV80MzRlLmpzb24SGkNJT3V1N3lvdHBRREZVVWM3d0lkNGlJUlJnGAEiJAjsEBDVnQEYp6A9IPaHqQQoAjACOAFdzcxMPeoBBghkGB4gCiiWtP71-_____8BMJa0_vUDOAFAAUgAUAES7RAK3hBodHRwczovL3BhZ2VhZDIuZ29vZ2xlc3luZGljYXRpb24uY29tL3Bjcy9hY3RpdmV2aWV3P3hhaT1BS0FPanNzOXl2T0ZmXzFLLXByNlM1MzNKOHNqdk8yQ0VpOERQSnF1SzBsUnFITVVyU2k5UDIycmg4Z2daTVpIZlVsdklaLXNxVmFVZ2FCZXU5cEJKa29aVWtfRzZKU1k0WnZKMHI4UkpPanNMN2c4akhNTDJXelBrZ1J5Q1RmMDBGME5WUk5OY3JYTUpYUjB0WWpQVkdjbHVrZHpRb3I1N1pZaTBRZUR1b1JIa3o2UE5TTnkyT21JX2ZQNUxTN0RKUmFWWWxsWnVUR21JTUR1WDFOWi12RDY0VmhlWU1CX2ZTM2hQMlZjbF9JdzlxR1lQYkxlWEU1S0cxaWkzcGFMWlZ2R1JBTjhkb3hWU292S1Z5VFRkVU5DYjBycEExUHZZVllxalA0aDJmSHBVODg4Zml3bXFldnlDc1JMcjhsNVFDQUlnRjhaNWdRVGgwSXo4TzFmVEJBNDhYMXBTRzEyNXUtd0ZFaEl0S0lBVXBDcVpnZ29UcDZKeW05R25JX0dCVldaVDV5RDJqMlFjX0h0TDJUY05kNllOUE5kX19ERGRVWmNqLTdZaXo1V3FMTTJFWWR5aWpWYWRGamhqeFZ2MkRfc0RfbndiVjEteU5XVE5JaVFmSElCbGhTUHd1OFpSd09LOHd0ZTYxNl9NRGFDTjhfU2xKYUNqdWxWQUhtWDBQN3NsdGtYRThEb1pjUU8xMkM5NFByY3N5U25RNzU1QkszcWlsYWlQYWExcHY1UFVYYVcxTHZSTUxhc0RfbDRDU1NhN1dkeFFTblFWWk9SZlk4eHpZM3lQSGZZLV9KZ1VIV0pZTnhxSE1mbGo2cjhCS19VWHdMWDJfeFNYa3V4WkhtNlNpM0Q4My05TW5fbFBsZWlqNldCVFJKZmZHNnQtMmVxVHI4d0owTVFMX29ka3hjNVF4ZnZ2SlFmdEhhb0pyOFdQaUIzTlMtdUZ2RFg3RmtET2pqUXR1R1lLbjhLMUtBWnJ1V0Q2X0R6ZG9pUHVqclkxdlBIUE45WE5TV0YyVDJCVUVhRkoyOThwMm8xOEhtbE1wdWZQQzlhNDZuVWRub29vS01HUkFLWjlmcVpKcExwSW1xenBtNlRBa0k0eDlTa0xaaFdGT1BlTlFaZ0t0NFY4bENHUlBlU2F5QTB5eWV0cW9CMWJfeGphUWpmV0dGYW9fb0VuLTNWaFhBVmxfWFRxUlpOVmtDNVk4UzBWOHdSdzZzQllsUThtWnlRWGZ6ZGNIbUlCcUMzZTh6WWZNeG9uZUZSbXFfY28yaUUxV0R2eDBkSEFNMjBrYXdJMW5COWJvb2dLd1BkLUoxMWNKVGxKSHhoV0ZmVHdxMkJPalJRand2anFLZWc3X2d5WU5aMzc1ZE16ZlV3OGJVYkl2WWtwT1VRWXoxal9QZmNQNkF1Z1BTNkhpREx4Zi1CcnBNbUxvR0FTVXg4dE5xbEw0eFNfZi1QUXc4TWZVLW9oN0VzVzNWVXp1ZGFFNDFxOFdoQzNsX0xORkZDM2l0N296bUgwRGlCWlpiclZEM1g1VXlMVWNEeDRtUzRPaWN6VmsxYjQ3Y1hhWG5MUXdWRTZyWjZIXzRuWlFySTdTaEdYdnhlVDJCUi14dGtkc3RzTjAyU3U3NVllTTZxM1FyNGg5dkRfWmpjNUc3aXNRTUpuQklNOVpVVHAwb2t4NzJYNkdiYnctdWJOZmp4UWxEdWZyUW5HcVB3bWtZRUJXSV9PR200WFBSS2lwS0FTQ3dBT1dFVEhPaGFoazR6em5ZMzEyLXZvRFJzRk9DS1Nidl9YTXJHQ3JTUXlnZEpUNUlDNUk0Vm9IaHpvVmZHZlptSHYtTDN5dUVDa3pCVTBlb1RWR0hMYkFKdkRubEhEZyZzYWk9QU1mbC1ZVGxMNTB1dUN4VW8xcUVpdXNTcG1KVllSUlkxYjhyV01LSzFzeE4xM3BSeTZWUGJaREtIbUE1TGRkM1hDM0psSVByQU1iSFhIMTZJTFNDeUo0a1VSQkFVRkVNOXJiQ2toQ3VCdGd3MkV4UWFrTkVkekJwNW85anlGV0JCeGZwbmtDM0RYZm43S0UtWUplc01wUWlGQ1dZNVlBaGxlRHhrTVptemtnTWN0MHZLUEt2N1I5TWtCT3YxV1ZoWlppbS0zbnhLMTJXbjMzOTU3ckFJd1RKVkZjSUl0TkdlMFNhSEdmSklOdWFwUGhfLXZsUEFjajBxSkh5RXU4dGg3b1BTdUhDcGdDWG05SG5ULUVjeGxVenBRLVBPSEVqX05sbEZSaHlXRXRCZEZjdGcwUkl3dzJkSGZQVV9rdHRqR2FDbXdiRUxqbTBYcW9qQmpTVnFxQTQySXRiWi1JJnNpZz1DZzBBcktKU3pHTEpNS0plenNhaEVBRSZjaWQ9Q0FRUzBnRUFCYXVnZmFsbkY3TmJzcXRIcHNVRUNwVU1rcmRna3RsRVA0LXJ0T3MwQ1VZalNKR3JreDFuakNMMkVnSG4wYi0xMHY3dlZCcXJaVnZ3dkRCS3ZEdFBlVXVFa0hTUFFNbU1OVDJSenAzX3UxVlh4WktBcXd4dkFXOUhRODlsc3d3NUxGQXRpR0pWWm9pWVJGdHdDSDdieDBkZUZuMk1wMTNLbEl3Z1QtcDhHdDFYZVktdmdoanM0b3ZkQkdlajJoZUFsRTl1dmt4Q0JlbHNkNVlZUDNtZjB2Q3FMY1d1SlZsTHpGYXJSYlR5eHB6RWYwZE42ODJRaGdRNm96M2twdlRaY3FDOXNydkZGZGNsdkhwVzVlNlM5TElZQVESABoAIAEoADAEOAAaHgoaQ0lPdXU3eW90cFFERlVVYzd3SWQ0aUlSUmcQBQ" id="landscape" lang="zh-cn" data-creative-load-listener="">[OpenClaw  
一键部署，  
开箱即用](https://www.googleadservices.com/pagead/aclk?sa=L&ai=C4pyTWHUEaoOiI8W4vMcP4sXEsASe4crOhgGZyqmZxRXv4Y6PDBABIIeJ9QFgncHegdgFoAGc_JjWQsgBAakCwwboeazDgz6oAwHIA0iqBOABT9BNTa1QAxtWIF3Dul9N_5h5yMRH6qrrHcEJnGtwFBncH-gqCMAr6Gw9uuB_SWTEKabul6E0VNJkXFwLRh2MnKEtLGfOgYrZ0-BaEUN3rTmHDrLtk1fCnTOFD7TtW-NWMTFUWq6QSEvNH2N1CskUbwwegHFtcj7Yoh0QNY54YZseHQtcDvlU0mu1nEqGY8WvUpXzMaO8Q3IiqG2unJuPaPD37qRdEm_OEQkMNmGsnsvCYT5Kv-m8tlgvyhtshkgTKh7Tu9zltnlb4Vn4FvJ3Q4mWrAhf9djXeqxGOrQmxCHABPPji-_eBYgF7ev7jVigBi6AB5y06bUdqAenzLECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrEC2AcB0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOliFjru8qLaUA7EJlcfTLMjJ80eACgGYCwHICwGqDQJDTsgNAeoNEwiduru8qLaUAxVFHO8CHeIiEUbwDQKIDgnYEwOIFALQFQHKFgIKAPgWAYAXAbIXEBgBKgoxODYyNzc5NjQyUAa6FwI4AaoYFwkAAAAAAOzzQBIKMTg2Mjc3OTY0MhgBshgJEgLwWRguIgEA0BgBwhkCCAE&ae=1&gclid=EAIaIQobChMIg667vKi2lAMVRRzvAh3iIhFGEAEYASAAEgIYMPD_BwE&num=1&cid=CAQS0gEABaugfalnF7NbsqtHpsUECpUMkrdgktlEP4-rtOs0CUYjSJGrkx1njCL2EgHn0b-10v7vVBqrZVvwvDBKvDtPeUuEkHSPQMmMNT2Rzp3_u1VXxZKAqwxvAW9HQ89lsww5LFAtiGJVZoiYRFtwCH7bx0deFn2Mp13KlIwgT-p8Gt1XeY-vghjs4ovdBGej2heAlE9uvkxCBelsd5YYP3mf0vCqLcWuJVlLzFarRbTyxpzEf0dN682QhgQ6oz3kpvTZcqC9srvFFdclvHpW5e6S9LIYAQ&sig=AOD64_3GO6apNfkoOka8pOzkQhqIZFUGig&client=ca-pub-5823754184406795&rf=1&nb=0&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIg667vKi2lAMVRRzvAh3iIhFGEAEYASAAEgIYMPD_BwE)[天翼云](https://www.googleadservices.com/pagead/aclk?sa=L&ai=C4pyTWHUEaoOiI8W4vMcP4sXEsASe4crOhgGZyqmZxRXv4Y6PDBABIIeJ9QFgncHegdgFoAGc_JjWQsgBAakCwwboeazDgz6oAwHIA0iqBOABT9BNTa1QAxtWIF3Dul9N_5h5yMRH6qrrHcEJnGtwFBncH-gqCMAr6Gw9uuB_SWTEKabul6E0VNJkXFwLRh2MnKEtLGfOgYrZ0-BaEUN3rTmHDrLtk1fCnTOFD7TtW-NWMTFUWq6QSEvNH2N1CskUbwwegHFtcj7Yoh0QNY54YZseHQtcDvlU0mu1nEqGY8WvUpXzMaO8Q3IiqG2unJuPaPD37qRdEm_OEQkMNmGsnsvCYT5Kv-m8tlgvyhtshkgTKh7Tu9zltnlb4Vn4FvJ3Q4mWrAhf9djXeqxGOrQmxCHABPPji-_eBYgF7ev7jVigBi6AB5y06bUdqAenzLECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrEC2AcB0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOliFjru8qLaUA7EJlcfTLMjJ80eACgGYCwHICwGqDQJDTsgNAeoNEwiduru8qLaUAxVFHO8CHeIiEUbwDQKIDgnYEwOIFALQFQHKFgIKAPgWAYAXAbIXEBgBKgoxODYyNzc5NjQyUAa6FwI4AaoYFwkAAAAAAOzzQBIKMTg2Mjc3OTY0MhgBshgJEgLwWRguIgEA0BgBwhkCCAE&ae=1&gclid=EAIaIQobChMIg667vKi2lAMVRRzvAh3iIhFGEAEYASAAEgIYMPD_BwE&num=1&cid=CAQS0gEABaugfalnF7NbsqtHpsUECpUMkrdgktlEP4-rtOs0CUYjSJGrkx1njCL2EgHn0b-10v7vVBqrZVvwvDBKvDtPeUuEkHSPQMmMNT2Rzp3_u1VXxZKAqwxvAW9HQ89lsww5LFAtiGJVZoiYRFtwCH7bx0deFn2Mp13KlIwgT-p8Gt1XeY-vghjs4ovdBGej2heAlE9uvkxCBelsd5YYP3mf0vCqLcWuJVlLzFarRbTyxpzEf0dN682QhgQ6oz3kpvTZcqC9srvFFdclvHpW5e6S9LIYAQ&sig=AOD64_3GO6apNfkoOka8pOzkQhqIZFUGig&client=ca-pub-5823754184406795&rf=1&nb=1&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIg667vKi2lAMVRRzvAh3iIhFGEAEYASAAEgIYMPD_BwE)[查看详情](https://www.googleadservices.com/pagead/aclk?sa=L&ai=C4pyTWHUEaoOiI8W4vMcP4sXEsASe4crOhgGZyqmZxRXv4Y6PDBABIIeJ9QFgncHegdgFoAGc_JjWQsgBAakCwwboeazDgz6oAwHIA0iqBOABT9BNTa1QAxtWIF3Dul9N_5h5yMRH6qrrHcEJnGtwFBncH-gqCMAr6Gw9uuB_SWTEKabul6E0VNJkXFwLRh2MnKEtLGfOgYrZ0-BaEUN3rTmHDrLtk1fCnTOFD7TtW-NWMTFUWq6QSEvNH2N1CskUbwwegHFtcj7Yoh0QNY54YZseHQtcDvlU0mu1nEqGY8WvUpXzMaO8Q3IiqG2unJuPaPD37qRdEm_OEQkMNmGsnsvCYT5Kv-m8tlgvyhtshkgTKh7Tu9zltnlb4Vn4FvJ3Q4mWrAhf9djXeqxGOrQmxCHABPPji-_eBYgF7ev7jVigBi6AB5y06bUdqAenzLECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrEC2AcB0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOliFjru8qLaUA7EJlcfTLMjJ80eACgGYCwHICwGqDQJDTsgNAeoNEwiduru8qLaUAxVFHO8CHeIiEUbwDQKIDgnYEwOIFALQFQHKFgIKAPgWAYAXAbIXEBgBKgoxODYyNzc5NjQyUAa6FwI4AaoYFwkAAAAAAOzzQBIKMTg2Mjc3OTY0MhgBshgJEgLwWRguIgEA0BgBwhkCCAE&ae=1&gclid=EAIaIQobChMIg667vKi2lAMVRRzvAh3iIhFGEAEYASAAEgIYMPD_BwE&num=1&cid=CAQS0gEABaugfalnF7NbsqtHpsUECpUMkrdgktlEP4-rtOs0CUYjSJGrkx1njCL2EgHn0b-10v7vVBqrZVvwvDBKvDtPeUuEkHSPQMmMNT2Rzp3_u1VXxZKAqwxvAW9HQ89lsww5LFAtiGJVZoiYRFtwCH7bx0deFn2Mp13KlIwgT-p8Gt1XeY-vghjs4ovdBGej2heAlE9uvkxCBelsd5YYP3mf0vCqLcWuJVlLzFarRbTyxpzEf0dN682QhgQ6oz3kpvTZcqC9srvFFdclvHpW5e6S9LIYAQ&sig=AOD64_3GO6apNfkoOka8pOzkQhqIZFUGig&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIg667vKi2lAMVRRzvAh3iIhFGEAEYASAAEgIYMPD_BwE)[](https://www.googleadservices.com/pagead/aclk?sa=L&ai=C4pyTWHUEaoOiI8W4vMcP4sXEsASe4crOhgGZyqmZxRXv4Y6PDBABIIeJ9QFgncHegdgFoAGc_JjWQsgBAakCwwboeazDgz6oAwHIA0iqBOABT9BNTa1QAxtWIF3Dul9N_5h5yMRH6qrrHcEJnGtwFBncH-gqCMAr6Gw9uuB_SWTEKabul6E0VNJkXFwLRh2MnKEtLGfOgYrZ0-BaEUN3rTmHDrLtk1fCnTOFD7TtW-NWMTFUWq6QSEvNH2N1CskUbwwegHFtcj7Yoh0QNY54YZseHQtcDvlU0mu1nEqGY8WvUpXzMaO8Q3IiqG2unJuPaPD37qRdEm_OEQkMNmGsnsvCYT5Kv-m8tlgvyhtshkgTKh7Tu9zltnlb4Vn4FvJ3Q4mWrAhf9djXeqxGOrQmxCHABPPji-_eBYgF7ev7jVigBi6AB5y06bUdqAenzLECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrEC2AcB0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOliFjru8qLaUA7EJlcfTLMjJ80eACgGYCwHICwGqDQJDTsgNAeoNEwiduru8qLaUAxVFHO8CHeIiEUbwDQKIDgnYEwOIFALQFQHKFgIKAPgWAYAXAbIXEBgBKgoxODYyNzc5NjQyUAa6FwI4AaoYFwkAAAAAAOzzQBIKMTg2Mjc3OTY0MhgBshgJEgLwWRguIgEA0BgBwhkCCAE&ae=1&gclid=EAIaIQobChMIg667vKi2lAMVRRzvAh3iIhFGEAEYASAAEgIYMPD_BwE&num=1&cid=CAQS0gEABaugfalnF7NbsqtHpsUECpUMkrdgktlEP4-rtOs0CUYjSJGrkx1njCL2EgHn0b-10v7vVBqrZVvwvDBKvDtPeUuEkHSPQMmMNT2Rzp3_u1VXxZKAqwxvAW9HQ89lsww5LFAtiGJVZoiYRFtwCH7bx0deFn2Mp13KlIwgT-p8Gt1XeY-vghjs4ovdBGej2heAlE9uvkxCBelsd5YYP3mf0vCqLcWuJVlLzFarRbTyxpzEf0dN682QhgQ6oz3kpvTZcqC9srvFFdclvHpW5e6S9LIYAQ&sig=AOD64_3GO6apNfkoOka8pOzkQhqIZFUGig&client=ca-pub-5823754184406795&rf=1&nb=9&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIg667vKi2lAMVRRzvAh3iIhFGEAEYASAAEgIYMPD_BwE)[上天翼云息壤,快速部署安全  
隔离版OpenClaw,独立隔离  
运行环境,守住数据安全底线.](https://www.googleadservices.com/pagead/aclk?sa=L&ai=C4pyTWHUEaoOiI8W4vMcP4sXEsASe4crOhgGZyqmZxRXv4Y6PDBABIIeJ9QFgncHegdgFoAGc_JjWQsgBAakCwwboeazDgz6oAwHIA0iqBOABT9BNTa1QAxtWIF3Dul9N_5h5yMRH6qrrHcEJnGtwFBncH-gqCMAr6Gw9uuB_SWTEKabul6E0VNJkXFwLRh2MnKEtLGfOgYrZ0-BaEUN3rTmHDrLtk1fCnTOFD7TtW-NWMTFUWq6QSEvNH2N1CskUbwwegHFtcj7Yoh0QNY54YZseHQtcDvlU0mu1nEqGY8WvUpXzMaO8Q3IiqG2unJuPaPD37qRdEm_OEQkMNmGsnsvCYT5Kv-m8tlgvyhtshkgTKh7Tu9zltnlb4Vn4FvJ3Q4mWrAhf9djXeqxGOrQmxCHABPPji-_eBYgF7ev7jVigBi6AB5y06bUdqAenzLECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrEC2AcB0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOliFjru8qLaUA7EJlcfTLMjJ80eACgGYCwHICwGqDQJDTsgNAeoNEwiduru8qLaUAxVFHO8CHeIiEUbwDQKIDgnYEwOIFALQFQHKFgIKAPgWAYAXAbIXEBgBKgoxODYyNzc5NjQyUAa6FwI4AaoYFwkAAAAAAOzzQBIKMTg2Mjc3OTY0MhgBshgJEgLwWRguIgEA0BgBwhkCCAE&ae=1&gclid=EAIaIQobChMIg667vKi2lAMVRRzvAh3iIhFGEAEYASAAEgIYMPD_BwE&num=1&cid=CAQS0gEABaugfalnF7NbsqtHpsUECpUMkrdgktlEP4-rtOs0CUYjSJGrkx1njCL2EgHn0b-10v7vVBqrZVvwvDBKvDtPeUuEkHSPQMmMNT2Rzp3_u1VXxZKAqwxvAW9HQ89lsww5LFAtiGJVZoiYRFtwCH7bx0deFn2Mp13KlIwgT-p8Gt1XeY-vghjs4ovdBGej2heAlE9uvkxCBelsd5YYP3mf0vCqLcWuJVlLzFarRbTyxpzEf0dN682QhgQ6oz3kpvTZcqC9srvFFdclvHpW5e6S9LIYAQ&sig=AOD64_3GO6apNfkoOka8pOzkQhqIZFUGig&client=ca-pub-5823754184406795&rf=1&nb=7&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIg667vKi2lAMVRRzvAh3iIhFGEAEYASAAEgIYMPD_BwE)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskXBjNrzHwODH_br2I7LpOeSXjx2nlOcNwuKhr2K6rss0HjOluKxTBW08Q6EMBPLT8Vy32p9eGnUSTAQGTjor82I-VH7MTsCetr2DaKylX0vx0AHKhuE9PsLnRnjVs2iOwhYEEx_UB8E4pak-6FsemfLAOjpWZQb6qYMIEzC4rw8vpPmwjZZkYwapJV4hMVcm9gHQw6j17cENQ4waFbxoF8K2ouVuXITt8o8ofkGgbGZ-uhF5DHKWiIHHJotmCWvx50iyj-gMJMX2cmYmSaGE78VbIFvhGHlv2OpWdjTYxQQP94f0LY7Vmlso4HGlJUflFBw7eUKZ9n8GUpyVp-7TjiUXP3OJTiKPR4l-711bhPzHATfHdlN0NNTeQh8_pXaCdrBomO6s0om3h2LW8DXVWEjsgSLBw1d1q4wmQOo3frGlShvGmmDu69cszxe8Nnpz1hOcJJXu_77Aru9k6tZ0Ljsi-spOQ_eXscvMCRKfpdD1KTbOW93gfjiLpoYWTbUZtEPTYxeZIFUUW07HurNmd5TrLhxIGTHVRo5pHniEdR-LDpw2VFxYR3U60bRjOH_7rpTO3YSgvwRfOOiK6ZyW7XGPNKKwJODeqdCwr-QG2hBP93mNRPII4KJNigqR3GKBsSQ1WWgnkwRZgdk6b4tkZlKT24uIYfuiR6QFcz9VpT24NK3NYvHk3DD59UgEosQJS7a1d69AFiluaOyrgk_E4dpgbKQ0kURrar1MK10ieiwneXeobhcqhwK7pc_LXQnM9DrRvXea6gYHeW4ng3PV273BmX3RkE-q3iPVq8lAizJMkcLQpc23i9XClASL9de0iCo7TARTRo5Udpsa6RQiFbdOylJuQGCvNQXb8US20c4tn5rXBWJF_Eeq9MHG348pbrqfc_whoODdxEjCudv3aHxGM_SLQgC93CtpJj7dDu8oHYdyQ6Yfih5TedrxHF4SAgeCggXHzt5wmEjTMvgS_r6h0anuYGFsm6mlWOWawuUkhjSxTVjpjDAUWBaiu1j7UTLSNycA4cZS-ulwSfRuKuh6RF95ur6CxHggnVJpp6THhvylWf9krJH9M4t68gyi-bLnMmnaihjKNZXBdNVeyprpOHiBReSzSwWN67Z9Luit0NP-BkCOwjpbxZ37J92ikxXjPCIQWvA2tcb0PsXzzZDdRa8E7bNP6FmHZpRhUFWhMU9DhjgZi1fN3N547tzAfrlfktwAOwfIDiqsSo1QfbWEGvUuce8GAz2lEFp_HXsjGtHigGJX6XUt6qaFoKqGTrU7bA3JdzipuTfrAkMI6mfotcmd9TeCn0rW57IAkYj_uMofC-1WlkUEVO8T8wf-4twf736Qd1iTIf4002XIn38aL_8eH6rwjeUJ4bviuDTSRFi-KXADX7fgfY_6fwD42oyMbAuSkPXyKwsf5rw6iy91DOu1WjxBshbsDi7i7W4m6UASKi6iyhiHrfNr3ZW9nJIKQiJrjx_HUXFFOd275UQbErEE23eyND9MceF92eOg1oF01FrKMUy-4vb9V_2G3RUSYy_LYFb2y2A1Un9Ddy0TLvp0aeYZlVBQCgcSY0MnXSKZkOiNisL-RmK0yxxXlcTNYx9X2m76GdWLorB4BacOarEwmDzpGZceiN_h0a4pslYw3OxXXd9aiiaGldxw_4Mgdj6EaT7h4gKYM2C4j9Jginnmqk4-4MGIG1h9Bl6E2WI1WFy0c0sxtnOthLLsr2wGCbW_7gg5PcqDyeNPOlB6KYR04Gc3TWpbedKd9wcMl_42bmwzm53h5yqQq_6I8GG84i9hN9YR-wY-NaGBlWiDGb31bKOkD2g-I3KQ7mBBuLmp4Sp0AAHe8TVBsGJaWOHzRzrGWfaZrjaV3ieuAPl0F0nBX6YcuPSZjFrjsRilVPmXcEajwun9_xFrpntVycswhp4xYJX2FEUWTgkYg-XPuqxEtRE6wB3fmB_bI0vWfKf9Wi9Ms5oKE6koJs_vdO9uUOGLKldx9GOaSawqcM_xxMCbtJkc2mRpZ8WX_6FUHV2i1k9GF2i0xZZW_0yRWNo3Y79hCo-Sn6NI1vUlXMXsPrepoSofhLTJd9KqBU-H-Ua3MgTivvD4SQgZZAAV92Fd4Yam62OXfsmHjSbB6cFz_1gITfQZIDk1bd18UrgEExPGb0A6EXMu6BvOzBY7bMnsJBRxE_15Du1nUUcb7QvTcnXth8PgmRLVGGDOOSb2iBuH5pxssrvFZr6hVl3If7PzT-GNPSIzMw4UdqKcfVnf-XFtGBRE07AYKqJZuh2GID91TuIoUzRVUwAC2XWKJsyOwwTWSnBAf3K-eseYXQjE0QGae54zObOoyeWsVJYPECqgRJT9bWqcC8gIbxiGdjAQNnqDrFEQ1UbUbkwMnu9XkpnloCbg3eL1f7F3xpIjGsGt83QOmno&opi=122715837) These functions make queries to and interpret the responses from Internet domain name servers.

The **res_init** () function reads the configuration files (see ***[resolv.conf](https://linux.die.net/man/5/resolv.conf)** (5)* ) to get the default domain name, search order and name server address(es). If no server is given, the local host is tried. If no domain is given, that associated with the local host is used. It can be overridden with the environment variable **LOCALDOMAIN** . **res_init** () is normally executed by the first call to one of the other functions.

The **res_query** () function queries the name server for the fully qualified domain name *name* of specified *type* and *class* . The reply is left in the buffer *answer* of length *anslen* supplied by the caller.

The **res_search** () function makes a query and waits for the response like **res_query** (), but in addition implements the default and search rules controlled by **RES_DEFNAMES** and **RES_DNSRCH** (see description of *_res* options below).

The **res_querydomain** () function makes a query using **res_query** () on the concatenation of *name* and *domain* .

The following functions are lower-level routines used by **res_query** ().

The **res_mkquery** () function constructs a query message in *buf* of length *buflen* for the domain name *dname* . The query type *op* is usually **QUERY** , but can be any of the types defined in *<[arpa/nameser.h](https://linux.die.net/include/arpa/nameser.h)>* . *newrr* is currently unused.

The **res_send** () function sends a preformatted query given in *msg* of length *msglen* and returns the answer in *answer* which is of length *anslen* . It will call **res_init** (), if it has not already been called.

The **dn_comp** () function compresses the domain name *exp_dn* and stores it in the buffer *comp_dn* of length *length* . The compression uses an array of pointers *dnptrs* to previously compressed names in the current message. The first pointer points to the beginning of the message and the list ends with NULL. The limit of the array is specified by *lastdnptr* . If *dnptr* is NULL, domain names are not compressed. If *lastdnptr* is NULL, the list of labels is not updated.

The **dn_expand** () function expands the compressed domain name *comp_dn* to a full domain name, which is placed in the buffer *exp_dn* of size *length* . The compressed name is contained in a query or reply message, and *msg* points to the beginning of the message.

The resolver routines use global configuration and state information contained in the structure *_res* , which is defined in *<[resolv.h](https://linux.die.net/include/resolv.h)>* . The only field that is normally manipulated by the user is *_res.options* . This field can contain the bitwise "OR" of the following options:

**RES_INIT**
: True if **res_init** () has been called.

**RES_DEBUG**
: Print debugging messages. This option is only available if glibc was built with debugging enabled, which is not the default.

**RES_AAONLY**
: Accept authoritative answers only. **res_send** () continues until it finds an authoritative answer or returns an error. [Not currently implemented].

**RES_USEVC**
: Use TCP connections for queries rather than UDP datagrams.

**RES_PRIMARY**
: Query primary domain name server only.

**RES_IGNTC**
: Ignore truncation errors. Don't retry with TCP. [Not currently implemented].

**RES_RECURSE**
: Set the recursion desired bit in queries. Recursion is carried out by the domain name server, not by **res_send** (). [Enabled by default].

**RES_DEFNAMES**
: If set, **res_search** () will append the default domain name to single component names, i.e., those that do not contain a dot. [Enabled by default].

**RES_STAYOPEN**
: Used with **RES_USEVC** to keep the TCP connection open between queries.

**RES_DNSRCH**
: If set, **res_search** () will search for hostnames in the current domain and in parent domains. This option is used by ***[gethostbyname](https://linux.die.net/man/3/gethostbyname)** (3)* . [Enabled by default].

This list is not complete. You can find some other flags described in ***[resolv.conf](https://linux.die.net/man/5/resolv.conf)** (5)* .

## Return Value

The **res_init** () function returns 0 on success, or -1 if an error occurs.

The **res_query** (), **res_search** (), **res_querydomain** (), **res_mkquery** () and **res_send** () functions return the length of the response, or -1 if an error occurs.

The **dn_comp** () and **dn_expand** () functions return the length of the compressed name, or -1 if an error occurs.

## Files

```
/etc/resolv.conf          resolver configuration file
/etc/host.conf            resolver configuration file
```

## Conforming to

4.3BSD.

## See Also

***[gethostbyname](https://linux.die.net/man/3/gethostbyname)** (3)* , ***[resolv.conf](https://linux.die.net/man/5/resolv.conf)** (5)* , ***[resolver](https://linux.die.net/man/5/resolver)** (5)* , ***[hostname](https://linux.die.net/man/7/hostname)** (7)* , ***[named](https://linux.die.net/man/8/named)** (8)*

## Referenced By

**[curl_easy_setopt](https://linux.die.net/man/3/curl_easy_setopt)** (3)