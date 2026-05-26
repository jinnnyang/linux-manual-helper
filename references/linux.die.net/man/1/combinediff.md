---
title: combinediff(1) - Linux man page
source: "https://linux.die.net/man/1/combinediff"
---

# combinediff(1) - Linux man page

## Name

combinediff - create a cumulative unified patch from two incremental patches

## Synopsis

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&天翼云天翼云[天翼云](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CGq8otYoBaoH-AsKe_tMPzIHAsQqe4crOhgGZyqmZxRXv4Y6PDBABIIeJ9QFgnaHfgdgFoAGc_JjWQsgBAakCl7qwGki_gz6oAwHIA8sEqgTZAU_QCRN0EiExl7PmonMLqrEPnZlzjWZONFPIDpHxwGb4eKQDmtzA7laUbWOs8A9VWpztiKfqL_PAXrSbIEiLg1JQCl766Xu_lK6jtU2fo0lx5MgX6BovvU68QkxZsvmyRewE8RhjpFhHBjyZe1vRftJwa4AAxWMcG3SOU9mCHEqc4gfrAl_IU3qQuFmCGChu_hD6tJdRs-f_iU33n2x8Slj8UQXqTjiD_yiiCMIqdnrth2fMk7SlljnDoG8upQoKqy_QsHJO6aCqQB22-KP30bshOCI8tlUjUcPABPPji-_eBYgF7ev7jViAB5y06bUdqAenzLECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrEC2AcB0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOliLoYC24LCUA7EJlcfTLMjJ80eACgGYCwHICwGqDQJDTsgNAeoNEwi3tYS24LCUAxVCj38EHcwAMKbwDQKIDgnYEwOIFALQFQHKFgIKAPgWAYAXAbIXEBgBKgoxODYyNzc5NjQyUAa6FwI4AaoYFwkAAAAAAOzzQBIKMTg2Mjc3OTY0MhgBshgJEgLwWRgBIgEA0BgBwhkCCAE&ae=1&gclid=EAIaIQobChMIwayEtuCwlAMVQo9_BB3MADCmEAEYASAAEgITjvD_BwE&num=1&cid=CAQS0QEABaugfVjHPiH2n_Qom9WiN7JaInZZbESHJoR7A4exmyDaUZstg2Lf5oTFq4uGLmuYxuU1KNZM0uVvT1rxNEMtHgPjNy8O5dtgDn0A2VetObuGyoJiu9lgvWDmyl_702vFk4FvpBTp5WGaFte6z8U5RUQIZrigk-WWmv1GWuoDoZIt3cuga5aZQs_duq5nz1MOuI24kXSl-DZ5pAfQ-NW6Zi6bvfC3oRubo2b6QKMaFN23U-tFpceP3O6uYIwHzCKjyAv9SxtSYDABnKyRkmquexgB&sig=AOD64_1W1yrcq-J2XChYEF3sb3XroEEapQ&client=ca-pub-5823754184406795&rf=1&nb=1&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIwayEtuCwlAMVQo9_BB3MADCmEAEYASAAEgITjvD_BwE)[OpenClaw一键  
部署，开箱即用](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CGq8otYoBaoH-AsKe_tMPzIHAsQqe4crOhgGZyqmZxRXv4Y6PDBABIIeJ9QFgnaHfgdgFoAGc_JjWQsgBAakCl7qwGki_gz6oAwHIA8sEqgTZAU_QCRN0EiExl7PmonMLqrEPnZlzjWZONFPIDpHxwGb4eKQDmtzA7laUbWOs8A9VWpztiKfqL_PAXrSbIEiLg1JQCl766Xu_lK6jtU2fo0lx5MgX6BovvU68QkxZsvmyRewE8RhjpFhHBjyZe1vRftJwa4AAxWMcG3SOU9mCHEqc4gfrAl_IU3qQuFmCGChu_hD6tJdRs-f_iU33n2x8Slj8UQXqTjiD_yiiCMIqdnrth2fMk7SlljnDoG8upQoKqy_QsHJO6aCqQB22-KP30bshOCI8tlUjUcPABPPji-_eBYgF7ev7jViAB5y06bUdqAenzLECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrEC2AcB0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOliLoYC24LCUA7EJlcfTLMjJ80eACgGYCwHICwGqDQJDTsgNAeoNEwi3tYS24LCUAxVCj38EHcwAMKbwDQKIDgnYEwOIFALQFQHKFgIKAPgWAYAXAbIXEBgBKgoxODYyNzc5NjQyUAa6FwI4AaoYFwkAAAAAAOzzQBIKMTg2Mjc3OTY0MhgBshgJEgLwWRgBIgEA0BgBwhkCCAE&ae=1&gclid=EAIaIQobChMIwayEtuCwlAMVQo9_BB3MADCmEAEYASAAEgITjvD_BwE&num=1&cid=CAQS0QEABaugfVjHPiH2n_Qom9WiN7JaInZZbESHJoR7A4exmyDaUZstg2Lf5oTFq4uGLmuYxuU1KNZM0uVvT1rxNEMtHgPjNy8O5dtgDn0A2VetObuGyoJiu9lgvWDmyl_702vFk4FvpBTp5WGaFte6z8U5RUQIZrigk-WWmv1GWuoDoZIt3cuga5aZQs_duq5nz1MOuI24kXSl-DZ5pAfQ-NW6Zi6bvfC3oRubo2b6QKMaFN23U-tFpceP3O6uYIwHzCKjyAv9SxtSYDABnKyRkmquexgB&sig=AOD64_1W1yrcq-J2XChYEF3sb3XroEEapQ&client=ca-pub-5823754184406795&rf=1&nb=0&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIwayEtuCwlAMVQo9_BB3MADCmEAEYASAAEgITjvD_BwE)[天翼云-安全隔离版OpenClaw部署服务,低  
至8.8元/月](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CGq8otYoBaoH-AsKe_tMPzIHAsQqe4crOhgGZyqmZxRXv4Y6PDBABIIeJ9QFgnaHfgdgFoAGc_JjWQsgBAakCl7qwGki_gz6oAwHIA8sEqgTZAU_QCRN0EiExl7PmonMLqrEPnZlzjWZONFPIDpHxwGb4eKQDmtzA7laUbWOs8A9VWpztiKfqL_PAXrSbIEiLg1JQCl766Xu_lK6jtU2fo0lx5MgX6BovvU68QkxZsvmyRewE8RhjpFhHBjyZe1vRftJwa4AAxWMcG3SOU9mCHEqc4gfrAl_IU3qQuFmCGChu_hD6tJdRs-f_iU33n2x8Slj8UQXqTjiD_yiiCMIqdnrth2fMk7SlljnDoG8upQoKqy_QsHJO6aCqQB22-KP30bshOCI8tlUjUcPABPPji-_eBYgF7ev7jViAB5y06bUdqAenzLECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrEC2AcB0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOliLoYC24LCUA7EJlcfTLMjJ80eACgGYCwHICwGqDQJDTsgNAeoNEwi3tYS24LCUAxVCj38EHcwAMKbwDQKIDgnYEwOIFALQFQHKFgIKAPgWAYAXAbIXEBgBKgoxODYyNzc5NjQyUAa6FwI4AaoYFwkAAAAAAOzzQBIKMTg2Mjc3OTY0MhgBshgJEgLwWRgBIgEA0BgBwhkCCAE&ae=1&gclid=EAIaIQobChMIwayEtuCwlAMVQo9_BB3MADCmEAEYASAAEgITjvD_BwE&num=1&cid=CAQS0QEABaugfVjHPiH2n_Qom9WiN7JaInZZbESHJoR7A4exmyDaUZstg2Lf5oTFq4uGLmuYxuU1KNZM0uVvT1rxNEMtHgPjNy8O5dtgDn0A2VetObuGyoJiu9lgvWDmyl_702vFk4FvpBTp5WGaFte6z8U5RUQIZrigk-WWmv1GWuoDoZIt3cuga5aZQs_duq5nz1MOuI24kXSl-DZ5pAfQ-NW6Zi6bvfC3oRubo2b6QKMaFN23U-tFpceP3O6uYIwHzCKjyAv9SxtSYDABnKyRkmquexgB&sig=AOD64_1W1yrcq-J2XChYEF3sb3XroEEapQ&client=ca-pub-5823754184406795&rf=1&nb=7&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIwayEtuCwlAMVQo9_BB3MADCmEAEYASAAEgITjvD_BwE)[查看详情](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CGq8otYoBaoH-AsKe_tMPzIHAsQqe4crOhgGZyqmZxRXv4Y6PDBABIIeJ9QFgnaHfgdgFoAGc_JjWQsgBAakCl7qwGki_gz6oAwHIA8sEqgTZAU_QCRN0EiExl7PmonMLqrEPnZlzjWZONFPIDpHxwGb4eKQDmtzA7laUbWOs8A9VWpztiKfqL_PAXrSbIEiLg1JQCl766Xu_lK6jtU2fo0lx5MgX6BovvU68QkxZsvmyRewE8RhjpFhHBjyZe1vRftJwa4AAxWMcG3SOU9mCHEqc4gfrAl_IU3qQuFmCGChu_hD6tJdRs-f_iU33n2x8Slj8UQXqTjiD_yiiCMIqdnrth2fMk7SlljnDoG8upQoKqy_QsHJO6aCqQB22-KP30bshOCI8tlUjUcPABPPji-_eBYgF7ev7jViAB5y06bUdqAenzLECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrEC2AcB0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOliLoYC24LCUA7EJlcfTLMjJ80eACgGYCwHICwGqDQJDTsgNAeoNEwi3tYS24LCUAxVCj38EHcwAMKbwDQKIDgnYEwOIFALQFQHKFgIKAPgWAYAXAbIXEBgBKgoxODYyNzc5NjQyUAa6FwI4AaoYFwkAAAAAAOzzQBIKMTg2Mjc3OTY0MhgBshgJEgLwWRgBIgEA0BgBwhkCCAE&ae=1&gclid=EAIaIQobChMIwayEtuCwlAMVQo9_BB3MADCmEAEYASAAEgITjvD_BwE&num=1&cid=CAQS0QEABaugfVjHPiH2n_Qom9WiN7JaInZZbESHJoR7A4exmyDaUZstg2Lf5oTFq4uGLmuYxuU1KNZM0uVvT1rxNEMtHgPjNy8O5dtgDn0A2VetObuGyoJiu9lgvWDmyl_702vFk4FvpBTp5WGaFte6z8U5RUQIZrigk-WWmv1GWuoDoZIt3cuga5aZQs_duq5nz1MOuI24kXSl-DZ5pAfQ-NW6Zi6bvfC3oRubo2b6QKMaFN23U-tFpceP3O6uYIwHzCKjyAv9SxtSYDABnKyRkmquexgB&sig=AOD64_1W1yrcq-J2XChYEF3sb3XroEEapQ&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIwayEtuCwlAMVQo9_BB3MADCmEAEYASAAEgITjvD_BwE)[](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CGq8otYoBaoH-AsKe_tMPzIHAsQqe4crOhgGZyqmZxRXv4Y6PDBABIIeJ9QFgnaHfgdgFoAGc_JjWQsgBAakCl7qwGki_gz6oAwHIA8sEqgTZAU_QCRN0EiExl7PmonMLqrEPnZlzjWZONFPIDpHxwGb4eKQDmtzA7laUbWOs8A9VWpztiKfqL_PAXrSbIEiLg1JQCl766Xu_lK6jtU2fo0lx5MgX6BovvU68QkxZsvmyRewE8RhjpFhHBjyZe1vRftJwa4AAxWMcG3SOU9mCHEqc4gfrAl_IU3qQuFmCGChu_hD6tJdRs-f_iU33n2x8Slj8UQXqTjiD_yiiCMIqdnrth2fMk7SlljnDoG8upQoKqy_QsHJO6aCqQB22-KP30bshOCI8tlUjUcPABPPji-_eBYgF7ev7jViAB5y06bUdqAenzLECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrEC2AcB0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOliLoYC24LCUA7EJlcfTLMjJ80eACgGYCwHICwGqDQJDTsgNAeoNEwi3tYS24LCUAxVCj38EHcwAMKbwDQKIDgnYEwOIFALQFQHKFgIKAPgWAYAXAbIXEBgBKgoxODYyNzc5NjQyUAa6FwI4AaoYFwkAAAAAAOzzQBIKMTg2Mjc3OTY0MhgBshgJEgLwWRgBIgEA0BgBwhkCCAE&ae=1&gclid=EAIaIQobChMIwayEtuCwlAMVQo9_BB3MADCmEAEYASAAEgITjvD_BwE&num=1&cid=CAQS0QEABaugfVjHPiH2n_Qom9WiN7JaInZZbESHJoR7A4exmyDaUZstg2Lf5oTFq4uGLmuYxuU1KNZM0uVvT1rxNEMtHgPjNy8O5dtgDn0A2VetObuGyoJiu9lgvWDmyl_702vFk4FvpBTp5WGaFte6z8U5RUQIZrigk-WWmv1GWuoDoZIt3cuga5aZQs_duq5nz1MOuI24kXSl-DZ5pAfQ-NW6Zi6bvfC3oRubo2b6QKMaFN23U-tFpceP3O6uYIwHzCKjyAv9SxtSYDABnKyRkmquexgB&sig=AOD64_1W1yrcq-J2XChYEF3sb3XroEEapQ&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIwayEtuCwlAMVQo9_BB3MADCmEAEYASAAEgITjvD_BwE)[](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CGq8otYoBaoH-AsKe_tMPzIHAsQqe4crOhgGZyqmZxRXv4Y6PDBABIIeJ9QFgnaHfgdgFoAGc_JjWQsgBAakCl7qwGki_gz6oAwHIA8sEqgTZAU_QCRN0EiExl7PmonMLqrEPnZlzjWZONFPIDpHxwGb4eKQDmtzA7laUbWOs8A9VWpztiKfqL_PAXrSbIEiLg1JQCl766Xu_lK6jtU2fo0lx5MgX6BovvU68QkxZsvmyRewE8RhjpFhHBjyZe1vRftJwa4AAxWMcG3SOU9mCHEqc4gfrAl_IU3qQuFmCGChu_hD6tJdRs-f_iU33n2x8Slj8UQXqTjiD_yiiCMIqdnrth2fMk7SlljnDoG8upQoKqy_QsHJO6aCqQB22-KP30bshOCI8tlUjUcPABPPji-_eBYgF7ev7jViAB5y06bUdqAenzLECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrEC2AcB0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOliLoYC24LCUA7EJlcfTLMjJ80eACgGYCwHICwGqDQJDTsgNAeoNEwi3tYS24LCUAxVCj38EHcwAMKbwDQKIDgnYEwOIFALQFQHKFgIKAPgWAYAXAbIXEBgBKgoxODYyNzc5NjQyUAa6FwI4AaoYFwkAAAAAAOzzQBIKMTg2Mjc3OTY0MhgBshgJEgLwWRgBIgEA0BgBwhkCCAE&ae=1&gclid=EAIaIQobChMIwayEtuCwlAMVQo9_BB3MADCmEAEYASAAEgITjvD_BwE&num=1&cid=CAQS0QEABaugfVjHPiH2n_Qom9WiN7JaInZZbESHJoR7A4exmyDaUZstg2Lf5oTFq4uGLmuYxuU1KNZM0uVvT1rxNEMtHgPjNy8O5dtgDn0A2VetObuGyoJiu9lgvWDmyl_702vFk4FvpBTp5WGaFte6z8U5RUQIZrigk-WWmv1GWuoDoZIt3cuga5aZQs_duq5nz1MOuI24kXSl-DZ5pAfQ-NW6Zi6bvfC3oRubo2b6QKMaFN23U-tFpceP3O6uYIwHzCKjyAv9SxtSYDABnKyRkmquexgB&sig=AOD64_1W1yrcq-J2XChYEF3sb3XroEEapQ&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIwayEtuCwlAMVQo9_BB3MADCmEAEYASAAEgITjvD_BwE)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskWMX5jirlEN39qHyWR3sOz_wX-Zibw_nFtsPs-qMQmeKE_HBDBhR4yFDt-dhJAFJRTK9Xzar7aBIARFWc84lSdAR23Ejy5Twg-NsqVXv3kmlaHmirxKsDBUN_PSHqdajp6aO9d2eBniJ2XVPzwLmi-kw05Qltxkm4Vb8K6vcjlbokuatDrGu3RbWoYYvcq8_Oc_h2IdEw8fRMvQK5Q6NAsCwIGrIHo_odtTblglacqVrKwLY0e0UanJ4nY1-ukdHEyAnnOG99APZp-IBSbdxrQlSRe5JEwy4bPAOpAJ5S5yb6UHH1sjmTnggcWCn64NEKnCctUHb09-_yiUJiVlO9FgTYZzAxUwYKvbdOPHoimlq8x5kcGi5l8uQA4WCiMF1o1RXKPZMaNWRMcDEEfaMiYZIDHs2sgU70q6mi-hf3zFMt2YFsTsfsQgLFJIUK_T4WcC70Hx0So9ptp59WQbcyVClVFD9uKYWeA69x6xBcDsVuVwgBqjQUCHAm8p4-HNJp8GIz49-NApR0EN_vd1f0FZOdmXQsOo4Iws-zaus8CE6ynqzK4KKgl_bizL-4Ra7OgvHBnkM4IxUuu6sDP-m1Dcxcy3JnpOw_2sxbjh1I-BqU-yR7GsV2tZ88XoxSnyM-_VjOFWQ_ROkIL_y5oQwM1jzf-HPa-Qkq4v2C9ukPmjUk98NmdVES5Y7CEVG9DD5TnofHDB9xYgJgGgoZD0UjIG6Zzw5mpuTEI1R1IGBAFUURq47griXM8a8_Sms7red4zu1_hpqCLadnSTwVM7TCBWOWIju10XCnmuAqkmYW76rBIRmQiP0FZ18jwFNoCfeHHeTuxbxZjnjQXCKq4wHswic2J_7rp7-B6CQvfz-n_889dk79-RvoYYKmHVlMKbG3Z2QBi5_iLroLZT3WWYrif4sDyHTDRIGJTasQiKMH_7oQ2WLcYFtRNxPs3AZaaL_uX4IJ7NMT5jKEyVUuLaGJ45SleSvrsDimVHgGaG0rniC8Oj_D7aVWgmiroVVLgZeJcoYrEJrQMglns1x61_RydSRVGmVdD_TKEbsMWM56qb0vATo7qBhyq2FNj1CNB12lwCuwCsXpk-A_b0KTADhSfJ-2E4jvcd8OWLvR41pui4TIhOtwinmLU4ucUNulb_MKFP1AVpmB_5YilV_aGlAlueomMlZOtCJieT_V6BWxyZfe1bHtvPUCJgVEOcTFzh5vrUUcWR5Ki4jWIVsGfJbZpKVAcyzRX1TKnMhcykna3G_CNgGGTT0DXw4kiLMxhaRl3yu-DS0vEhmBu9HnoPHzbSfNa3Ko3TLM8evs4KotMn0UuZKpGWucOWnBvFm8Do2M_iOypNX9WxfDYZe3O24DkcPCnn8in2LKus1R2Plg4ZiNg33FGiH-Zwe9nsJ58HqJNwbnqjBHqH8jU16BuNxC5kBsY-IUbzc4OIU3E-PBj2iLI4xDlVjU7PT0YYG04zrU51S-2fNJO_V-I1spcu-jiZJzZvh5dgKPPJZgyGKLSVRgy7YvtNCH1JJP_2cok8YI_pugW_-sfGHc8BrSpoTrYE5UwQMkIn59v4820uL3BVi_OmVM59pkTim0QvXde8Y56XJkA5sDwUigIs7HkOSBmIH8HlqBuc1lVrgliQQzFKlUY83gljJRnZf6W0f6IxOBp8INbnE4CU41HxLh1N0ZtA3xmf6k-my1-xPeEHIa--0rgiKmWyDJws1hS0q1Omd1uiSfVm9orZjOFUXOTGO2ZVFTTbfkewlJ2UPFmlkXu3TJJoxQvfrLAH7jazF11BcZyHecG9zOm5tpvoiqFUj8DxlQsOVJxe_a6KQ-12tXckFaznirWoARm91C0F1hWHFwbiiFGuNWLaipmffiDOvaIiHRdRf5cfzhYJGLFWu92zlHTWnX3orKMJTGZtIy_R9zhAZJtyaev_zMPBUTxTfmPUhAsM72tb93VkyF2Be2yHXC8KguGeHTkiiMNgEu3CdvJ01rRx_CVDWbmHccrvlBxbJhLWD09op-x-C530wbKKIv4ZQBTreHN-Lb7mGH-ZSFSva65__INnzBui_Z8ZQrv5Hk_zZR-rSSau-Jv0F9dloAmfHAeIcEQbIE-y70RHOGWxEYD2Jd9sjPlhcFt51W0GpD7U4H4TaZR_0OpLj3Qyhqer69gBgf3Pyuec-5za2YDWnhyx8VTsVU3UQXZzEGX4mV7o5oGwsL22cmLJuctlqo4QctwcXAsyNktCwz4j7nRMmD3INyv2Q_Q0CUHwshSqnrT4pcQBoEUv5sKFYMcE_Nvtg2grIp4315qopdRKAwOgHE2djxoFVhVxDBCuCfxqP2Ra5h9eJ_4CNJLOh9nixJ8ZYMR03vR0oxpHFODz2MAT3Q8A_zQNDXJVZrtLRUPI4WOn2gpeBPBCXys&opi=122715837)

**combinediff** [[-p *n* ] | [--strip-match= *n* ]] [[-U *n* ] | [--unified= *n* ]] [[-d *PAT* ] | [--drop-context= *PAT* ]] [[-q] | [--quiet]] [[-z] | [--decompress]] [[-b] | [--ignore-space-change]] [[-B] | [--ignore-blank-lines]] [[-i] | [--ignore-case]] [[-w] | [--ignore-all-space]] [[--interpolate] | [--combine]] *diff1 diff2*

**combinediff** {[--help] | [--version]}

## Description

combinediff creates a unified diff that expresses the sum of two diffs. The diff files must be listed in the order that they are to be applied. For best results, the diffs must have at least three lines of context.

Since **combinediff** doesn't have the advantage of being able to look at the files that are to be modified, it has stricter requirements on the input format than **[patch](https://linux.die.net/man/1/patch)** (1) does. The output of GNU diff will be okay, even with extensions, but if you intend to use a hand-edited patch it might be wise to clean up the offsets and counts using **[recountdiff](https://linux.die.net/man/1/recountdiff)** (1) first.

Note, however, that the two patches must be in strict incremental order. In other words, the second patch must be relative to the state of the original set of files after the first patch was applied.

The diffs may be in context format. The output, however, will be in unified format.

## Options

**-p** *n* , **--strip-match=** *n*

: When comparing filenames, ignore the first *n* pathname components from both patches. (This is similar to the **-p** option to GNU **[patch](https://linux.die.net/man/1/patch)** (1).)

**-q** , **--quiet**
: Quieter output. Don't emit rationale lines at the beginning of each patch.

**-U** *n* , **--unified=** *n*
: Attempt to display *n* lines of context (requires at least *n* lines of context in both input files). (This is similar to the **-U** option to GNU **[diff](https://linux.die.net/man/1/diff)** (1).)

**-d** *pattern* , **--drop-context=** *PATTERN*
: 
  Don't display any context on files that match the shell wildcard *pattern* . This option can be given multiple times.
  
  Note that the interpretation of the shell wildcard pattern does not count slash characters or periods as special (in other words, no flags are given to **fnmatch** ). This is so that "*/basename"-type patterns can be given without limiting the number of pathname components.

**-i** , **--ignore-case**
: Consider upper- and lower-case to be the same.

**-w** , **--ignore-all-space**
: Ignore whitespace changes in patches.

**-b** , **--ignore-space-change**
: Ignore changes in the amount of whitespace.

**-B** , **--ignore-blank-lines**
: Ignore changes whose lines are all blank.

**-z** , **--decompress**
: Decompress files with extensions .gz and .bz2.

**--interpolate**
: Run as "interdiff". See **[interdiff](https://linux.die.net/man/1/interdiff)** (1) for more information about how the behaviour is altered in this mode.

**--combine**
: Run as "combinediff". This is the default.

**--help**
: Display a short usage message.

**--version**
: Display the version number of combinediff.

## Bugs

The **-U** option is a bit erratic: it can control the amount of context displayed for files that are modified in both patches, but not for files that only appear in one patch (which appear with the same amount of context in the output as in the input).

## See Also

**[interdiff](https://linux.die.net/man/1/interdiff)** (1)

## Author

**Tim Waugh** <[twaugh@redhat.com](mailto:twaugh@redhat.com)>

: Package maintainer

## Referenced By

**[splitdiff](https://linux.die.net/man/1/splitdiff)** (1)