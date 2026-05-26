---
title: "alter_role(7): change database role - Linux man page"
source: "https://linux.die.net/man/7/alter_role"
---

# alter_role(7) - Linux man page

## Name

ALTER ROLE - change a database role

## Synopsis

```
ALTER ROLE  name  [ [ WITH ]  option  [ ... ] ]

where  option  can be:

     SUPERUSER | NOSUPERUSER
    | CREATEDB | NOCREATEDB
    | CREATEROLE | NOCREATEROLE
    | CREATEUSER | NOCREATEUSER
    | INHERIT | NOINHERIT
    | LOGIN | NOLOGIN
    | CONNECTION LIMIT  connlimit
     | [ ENCRYPTED | UNENCRYPTED ] PASSWORD ' password '
    | VALID UNTIL ' timestamp '

ALTER ROLE  name  RENAME TO  newname

 ALTER ROLE  name  SET  configuration_parameter  { TO | = } {  value  | DEFAULT }
ALTER ROLE  name  SET  configuration_parameter  FROM CURRENT
ALTER ROLE  name  RESET  configuration_parameter
 ALTER ROLE  name  RESET ALL
```

## Description

'9wuvb$&56533>!=|vqc)!273794&4*'76455ptpf/%72;27?45!=wu}a($160016>7&bgipf+!3=04170:%9aihwc)!7277?606'9wuvb$&03134576*>bgipf+!3=062650%9szqa*'7631??13$?ebkpb$&031031;5*>bgipf+!3=25>14;%9aihwc)!7253:043'9efotm(&2056474=&>`dopb/%!=nehu`/!361>5109&>rwvf+!3=37>00:%95u"]" data-creative-load-listener="">![](https://pagead2.googlesyndication.com/pagead/gen_204?id=xbid&dbm_b=AKAmf-AYN-nIjIHFP3deYvRS9Lj0xMxudsdsBIq_8tlL1boG9KPBFKqeJDv--DlirRsLpX5dMFP06OBhCuvdR0kOuzVWRCJAwu-o5GuC2KaTfsAbGVK37GA)[![Advertisement](https://s0.2mdn.net/simgad/11588681080330171169)](https://ad.doubleclick.net/pcs/click?xai=AKAOjsvWKUanLHOX6fDZAgnSlUUUR95QM5Ke25dODhS5FZDOP9Oe2ARruQTwl3lqHCO2huXqZRZPNfGjKpNWVAr1QPkY3SoKZw9zG93E7lHCaAuci68ccgthc0xa--3UYIEhKMlP51AdghQ7HyCy-hMxHovarWz7ZanzOp66IgSsDbNvmxwFHsdNxXSfFLkdy-EMFZGoxojmjD1YYA0ZQk283zhNYUtqTVCKWuzG2zpDWoxj0iz5tn2Ur3b4vb2zV5Azh7oVmV-ZU7FG4r3JVJx0Avm7Iv6PXvQcotI5mvQg12DzeVO0mUminofSxexS2WddAQa2-YUqCueWzM7J9rhW2QhroKrfJjtvjaVQx9-HGFuDEQAdNd_peVw9AhDBRGhfahrodMN8b2N9MgdYo-2IXoaZvdfq9tyvtXvjYePhp7OBmztbxA_YlF8fp0uOl_-_9jhv2l1dZSDbuiMVLrR6zjuhhibUJ94neih035E42Zq1w0ZfhSkRAP_l-QUcWdy0L7eMrJwFaSVrv23Sj3XUDAbv-DYj7Y01DO_wMhPZT3fLdhqcngjDeynJG7jfvp5RZMqeULV9mE3Hbt8PA7q2kgOAkFzLnVrWPtg-EkkkefYeXJnpMLU6cOxXoKKEuCphUf1Wj8VfuCi8gCpdv1YQbGUp__y6aA60Yek40xqLFO-u5jPw7qojIPTSLwsMY0ofxa8tOoGyF1Y_D4SGv8IrmaVNmCKzhy7WD42eKrWl0zEqWilM1FjAbsVEv8MdQbEBtMYMQt2JGtQd9YVubWv9zy0xI2f6g6k4T3TmSMbqHQYbpD_NUzr0lNhImK04s5JxNNM9A8bCoXj9aOohMr_sDul6w8t7ohocIyqDx5Ko9MPYExm9lNb8l3nz1YAu3up8QDPRn-x6ipgcd5r3sqL_X8usx1mOeKySkkMQ3QhrSi9QYml0kH2raHraPluZe3UqL1fjVUoEa5SXbM9KKzltnKwHHNPbXH6BunJgWLMTSaFmDGdCUPhbHy-Vm7XruNUK7ODfxyhWLha50tdV7BN9pGaQSYmfIyry378F2IU-IypxK5agXEKeKCljXwcwHUjQXdHqzmOv6ZM-TXblbfWKS8R0Q6nvSH1P9Nw-FH3juTozYk9PwpwZ64tMqsNWYASzRsVb3OYjmvtxIVk1R4ljwdqhc_IyMw_R1vaiWnDG2yHmdCE8bM5oOuax8zrUZ3qtRXYB0FYogpYiIgtcMc1b2jJa2gNn6X5Ln9tZd6XrviTXkAmCxt8DGhJ4Ofo4H_vnGwbhoru4I0Xw6c2WUA5ETPJTWkZxY22NjL4TIroEe3xk1p4OcMGmZAZX_nwnLk-KcBbXMGAn7l2RnzDLsoYIlTbSCMM2t-ifATP-ixDgnSObffxx2Oj8E_mYerqB4SFYYvRxCFzQTdOu_5YAl4UCRzIU39sH_pclcA7VGtR1AVGIFgUF8N7fTRZLpoYvrRytLYXE3UU6KOX8cjGiEDHr2_K9LHxQzPTofuyDwPcBTX9zY1A0g2UOZGq9AXyniP11nZ9sdlW-wOWTdjaHgqeBSNP6-6rw_-9EJZ0psBZOUvrhqA5Ktera6V5wIoLX0hjHlV5eC3eN60_wdbHUs1sGdUbu8tPVVpqkrXrMzGAMkRiDDipCo3QsGsuxeLdI_qvVjIn_xBS2aZvJ-jl-w9Cm3HglISC37d8fyYgLPmq7W4LVkWRNo6MVCk6tfz9M1VQ&sai=AMfl-YRPEz9g-JNlDrHvzUxVtaFfdwIDJWFoMHXX6lBaSIhJLD4l3EmnlSPTpwOHI5_-YKLOKyaDuzH5MF0U3VFF1xwdG-JgmEynP17dp1AFlIRVoX_Bn9OvzN2LPK7JyVwG1T1kKblpqXOhCNJBSrJmJqbRv1g3I8LI3zAdAMRr7d3tYl-SIReBdjofP-KVV06pChHQRhZWiEK900k-7fdUbVXFvH0RnoTsY4j6bxY1CE-LZaZaJyAti7QUSCAFjkAple_l5-JTYGAvfP9FNl_XT_MaZpPz1Wc4grREoY1lw0fI4_BP7Vrk-bZ6MLuTwGGJHsWQgjmxyWf7yDpNDQhHt_VP2Th2tAQ-2DCv7DwLlTFtAidlr4IqJBfgXX_Xp4Q_RTFu34I1aB_OS-O5Q9diMZYEyQk82_oNXmxQ5_66n5wo3WLp_AqEBLWZ5ZApqJgEqGE0t2HSsCb6nKKYOBwdRzAxmWI54ti5e9GYpxr0J4qr3h3XKfHbXI6b-mHHxs5jk3fyigPcchC0ADk313wF5v5ef-VyGqvh6joBygC5KrfijeJXoPh3TqgrPJYXCw8H7c8B-IkzRSrRaPLDk_nGzpPJSf8-8E36SrhPNSzL_DPSyIkfPPtr01PGFDhqxqYNnBV8AFhhnyMWmZ2rjHVUz-KoiXG4xSqJ-xHo7oOJFORPRszCaKKKkLW4lPgs_9ehLzXfJupX6awks1jX-Js2FdlKlUKR2msToAhDUZUdef9_hTEkWop7uE5EWMMJyJ5o9FE&sig=Cg0ArKJSzF5zDJzDFGG6&fbs_aeid=%5Bgw_fbsaeid%5D&crd=aHR0cHM6Ly9oZW5yLm5s&urlfix=1&adurl=https://henr.nl/van-ai-idee-naar-implementatie/%3Fdclid%3D%25edclid!%26gad_source%3D7%26gad_campaignid%3D23817214457)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskUJ8hgY3sF-lmMgMGbYrrqE8mpC3SPZJVr6s5XTBCG6IH25-mXQxWkb9BkFkOWDeTUDmw8j8b5lMNd0sQ_R_Wr0sAcTF1TQD-5AIRpTA7uAgX5uUO69sqI-y-Db3DLzw9NTyRNmJuIeGbdbKofx0bUrfV1eIycW_Hn3AOttntM-dIAX_x4dCxuOHk41zwPH-rx5lgcuQnvCM6EoWqdh1riLdznQ8cd5hKgwP-CeE0LhFE54pNQ12oa4yHbM1OwBBkFvhbnX25EY-1nlr1Td_Afz3UYxLvfwS8UxUmeJeXerEx643dBoLx0tLQdfnkXmRbcQdksQLQe_fv4BIZ9k0EYoZ6jMUMXN2VFNlRNXyCQKFClp9gsfqO-p8_dzPwC_3WKvippePviGQ-PLs6HYBZl8dYBRLp2RdDbUVe2HZXXUI1CdXFY35AGTXGeokjVqYhCp8x--FwIo24lcspnvKwxf_YM0pgBebsq1L-idvAqvWhoe7hcnkJDdFs0zVf04NawMQLdUCQT2CoEbKuwd9JaA3LOhLQxw2kH7Orgrb_AiK7upzuwGRZbQp7Dj4w1yYWhupcI-xgtULfAMnYjTiKsp3ClNNULQheluHd9wltQe1EIIFqKl2lx_bwDH7Y1TPI2Vak84J7iWNmKqt7M4vIlAURSRZnlyzkuzJ-Hu784NKNyd5FfF5Hq6NKpanRqEKdSddvYVUCeDbBcTF6s5FRhg2Al8IbZ5lNCgB571YYxGgt8QRhLDnjVLS6omDuf3E1vIYY0kZ01GEKRl9xB8GmZPpL6wZJag4ELgOmQxa5Ku9b51yVPwQv5P24G0BTSTJn6ZVuwGGuywmJWrMwQ-21gPNl3sqFSo9rvkEmB6Jwv099vurbzf8cbjy5lwMrRSIRqPaaYaQ1LOAnEKrOQQ9ogCRV7Jkatk0HDU9O8NhAvrRZi-yQMDrFeMM0oA_H8BazZgvMgL3DbrDtTFO8S1JxlQabOQkNdl0t6g2KOD_H7kbri-drXcQ0KHEjM5ctikyK9aNWb6Ta1waDQhBu5aOore30jq4aFXXZIKPdyP67OZkXfp5aUea8AXh_PVnMULt67NOgxk055JtgHhGp4oK5JP-HFdCa6J90uWavhFrbBgnRFatcfgNFkqyj23DDcO6lLezIwgVBy3yDCk2FzzBOs8A0kVGd61Ga8d1bNZTOOLvxrXFIsSOyWeefk6xv-gr8DhGpWYoXr7EbX5L0ODgeOpuZJUHXY2ETugsnwcno2U8tW12rAEZH1-ejPv0xQWyzyUNoedcddD6KdfG3XfzDSJJLWK_EsFfNFoKPQIPGP9J0BOKynG2Jq84Kb3DoehxJAcXGCZvzgyxr8xv0zgilHxv_obFtXF-fuDboVP2yKlvwXBfS8fDFj5zEdTR2LH5-LC7Ml8KNOwnvrGaruc6V1zadXtIHQwSh55z1DXeHim1k1b4jqFfXAEPMz84dug6LkIC0TtGN5bGFaA3K08sHJSI-LJ5HhFLIZOCaaU9RHkdZ7E5YpznlYsOFqC3yFss4AFaKzFrZhQF5Jr1EqUz1epmhW2ZIXB-cD5_4a69abXeLmGiMzYJ_xt6GEFVhRmJo97zEuq3ngx-e2bKiaEpkqOIRfYEiOCbq5dSRRJg_b20UaWdsMwZY3CN0eQwtxMKIkHTFVfMsL3qLGqXWaUwABeGBTpy3KLjPfpFrvahZruxmblDYd7nUyg2xu4IPEKR9AQz_rVIVQqEKf8txBFlgTEm5AUcNCUmC14ii4Zrk83mhnT1am4eLu8tWeJz_PmQGT3a66JKlmwQjx8xeuZzY3PmAZClOuUpXnA8AWF7W-uoFSf0N36k17JEukb36domnusIXotShCarLYaAJVFn1hwfvN3ChiXSxHRmJyJnWvBJv7CdUENzR8FYMrJf8WVch4sFbrUt7YY20bXX1Kszi6rcEtp0upxzKoicAA_WeZTFIz5ynjNamzvnN6iF56AAdGnPKeZhzZFdjt8bSZ-ql-kfLym4GWNf6IBjiz9rqaMi30pYrtfsZNvVcUu2UpMYEHS-_VWjygAIq1mP9Bqdu1yMTWeYzAKNDMom_Q8sV319xJmFPSFTCo0zFrEO60zkIUY6j9IUBwQXe7wT5sVivn1gqbqOqxiWGh-EmsN9DOX0KL7aYVHR2DL8YjwZua5xzxYGoKaZbZerqhkbcQrpJPE9nPcJnt4wsqFScONt9gCrAKKsF6X56nskjhcA-NnQEICxL0ykNdkAhTmJhBfHHWshK4JtXm6nNU3NX-G4lC62NnX65sS3DvvBBLPdMVDKl-eIQtkY1Kxy4NH8y0ds4Ybh_cLneALZ3yE39J_LPlnF2g-02R9ZTlFz2Ubu8WAXGe_UX9na0SpmbeA1JfYqpiebAU)

**ALTER ROLE** changes the attributes of a PostgreSQL role.

The first variant of this command listed in the synopsis can change many of the role attributes that can be specified in CREATE ROLE [ **[create_role](https://linux.die.net/man/7/create_role)** (7)]. (All the possible attributes are covered, except that there are no options for adding or removing memberships; use GRANT [ **[grant](https://linux.die.net/man/7/grant)** (7)] and REVOKE [ **[revoke](https://linux.die.net/man/7/revoke)** (7)] for that.) Attributes not mentioned in the command retain their previous settings. Database superusers can change any of these settings for any role. Roles having CREATEROLE privilege can change any of these settings, but only for non-superuser roles. Ordinary roles can only change their own password.

The second variant changes the name of the role. Database superusers can rename any role. Roles having CREATEROLE privilege can rename non-superuser roles. The current session user cannot be renamed. (Connect as a different user if you need to do that.) Because MD5-encrypted passwords use the role name as cryptographic salt, renaming a role clears its password if the password is MD5-encrypted.

The remaining variants change a role's session default for a specified configuration variable. Whenever the role subsequently starts a new session, the specified value becomes the session default, overriding whatever setting is present in *postgresql.conf* or has been received from the postgres command line. This only happens at login time, so configuration settings associated with a role to which you've SET ROLE [ **[set_role](https://linux.die.net/man/7/set_role)** (7)] will be ignored. Superusers can change anyone's session defaults. Roles having CREATEROLE privilege can change defaults for non-superuser roles. Certain variables cannot be set this way, or can only be set if a superuser issues the command.

## Parameters

*name*

The name of the role whose attributes are to be altered.
**SUPERUSER**
**NOSUPERUSER**
**CREATEDB**
**NOCREATEDB**
**CREATEROLE**
**NOCREATEROLE**
**CREATEUSER**
**NOCREATEUSER**
**INHERIT**
**NOINHERIT**
**LOGIN**
**NOLOGIN**
**CONNECTION LIMIT** *connlimit*
**PASSWORD** *password*
**ENCRYPTED**
**UNENCRYPTED**
**VALID UNTIL '** *timestamp* **'**
: These clauses alter attributes originally set by CREATE ROLE [ **[create_role](https://linux.die.net/man/7/create_role)** (7)]. For more information, see the **CREATE ROLE** reference page.

*newname*
: The new name of the role.

*configuration_parameter*
*value*

Set this role's session default for the specified configuration parameter to the given value. If *value* is DEFAULT or, equivalently, RESET is used, the role-specific variable setting is removed, so the role will inherit the system-wide default setting in new sessions. Use RESET ALL to clear all role-specific settings. SET FROM CURRENT saves the session's current value of the parameter as the role-specific value.
Role-specific variable setting take effect only at login; SET ROLE [ **[set_role](https://linux.die.net/man/7/set_role)** (7)] does not process role-specific variable settings.

See SET [ **[set](https://linux.die.net/man/7/set)** (7)] and in the documentation for more information about allowed parameter names and values.

## Notes

Use CREATE ROLE [ **[create_role](https://linux.die.net/man/7/create_role)** (7)] to add new roles, and DROP ROLE [ **[drop_role](https://linux.die.net/man/7/drop_role)** (7)] to remove a role.

**ALTER ROLE** cannot change a role's memberships. Use GRANT [ **[grant](https://linux.die.net/man/7/grant)** (7)] and REVOKE [ **[revoke](https://linux.die.net/man/7/revoke)** (7)] to do that.

Caution must be exercised when specifying an unencrypted password with this command. The password will be transmitted to the server in cleartext, and it might also be logged in the client's command history or the server log. psql [ **[psql](https://linux.die.net/man/1/psql)** (1)] contains a command **\password** that can be used to safely change a role's password.

It is also possible to tie a session default to a specific database rather than to a role; see ALTER DATABASE [ **[alter_database](https://linux.die.net/man/7/alter_database)** (7)]. Role-specific settings override database-specific ones if there is a conflict.

## Examples

Change a role's password:

```
ALTER ROLE davide WITH PASSWORD 'hu8jmn3';
```

Remove a role's password:

```
ALTER ROLE davide WITH PASSWORD NULL;
```

Change a password expiration date, specifying that the password should expire at midday on 4th May 2015 using the time zone which is one hour ahead of UTC:

```
ALTER ROLE chris VALID UNTIL 'May 4 12:00:00 2015 +1';
```

Make a password valid forever:

```
ALTER ROLE fred VALID UNTIL 'infinity';
```

Give a role the ability to create other roles and new databases:

```
ALTER ROLE miriam CREATEROLE CREATEDB;
```

Give a role a non-default setting of the maintenance_work_mem parameter:

```
ALTER ROLE worker_bee SET maintenance_work_mem = 100000;
```

## Compatibility

The **ALTER ROLE** statement is a PostgreSQL extension.

## See Also

CREATE ROLE [ **[create_role](https://linux.die.net/man/7/create_role)** (7)], DROP ROLE [ **[drop_role](https://linux.die.net/man/7/drop_role)** (7)], SET [ **[set](https://linux.die.net/man/7/set)** (7)]

## Referenced By

**[alter_group](https://linux.die.net/man/7/alter_group)** (7), **[alter_user](https://linux.die.net/man/7/alter_user)** (7) [](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskXoZeUJ1tNqA_av_SYimlbPP439egr598h3ot43OAvFocLqb1L6LnY2L3dT50bMbb130PIL0tT6ZxXYV2jJcwbW2DUqRz0OLifej604Uueq-M9LxB9s3w3o3GzqvPy-hrpoMnTuudgNJKAZORC9pAuWShueH-Ps6P0P7IGl5oYIkArAufgCmdqUoaFF8oy3js4v0kowMrETsjfWP49gMr_2dlPoufN6z51rfeL6AX-dy2waSy2azTUVzyPNMj6TqecwGH_ieyPdKjxUPtSH0QIkJgAJNoEsWXntxG4pMLoWW5P_K6T7RmYjB-JYrVZfBvgDGJtca3ZYKy6DK1RTJlBSQdbKCfsdKww7tlHxQXx4EvvrNUilldfor9X9fKrdI9od6TTVIXb1akXk9opizCkM4Y2PftxOl1bnqVlTIqRP-3S4TtF9YK1SUIMPFOo9bF-EJ9HJBosJUvyStjRjesQwyrvZ-z8mVhQ6Ao33h83cNk77-TkC9we0LW497oAj10NxQ_qjkQR2VOlW7Nc2cdRSG_7gWsX9JJwtUZemTe1mEV0ms5M3qiC4JxsE54IBlbaFE_VigdcsfZV0u6sRACsQ9TlFH62-ManmUUw5IIYo0TZUMPRCVumGymdCW8YLDqgjFHzFkoQYFY1lmb2QvOb55QrlVXGTaforqFF6u54K9jq_1ZiCAW2ppHVpY_MsQ1sLXwayTWDckGowCl928RiPFyRWHlCrSuXcrk4oJn7gjYGdQbBe2vh0TbDdNKDjn2BwC-D-XUZT_wt0mNE5yGHvnr1CV-MEcPMh0zdrp2A3M-Sm1m4xzHwFGjZNi0tSoajAD1OQyv65Wni0D1v0bbCPvtpFh6HOnwZnKmFT_ACtglxGxKG79uyTafAgIkdxsV2CeCf7tRr6c-dffDn6mZ-g9TKgLwXv5TwpO882sCDKXIHGu0zMIExnU_jOR-_zxYJHR0iO2oBLTAM2WmmhlraxZdoxeVtB6E6-uxz89gnHERNfCw6cg_Ayq9uusW9c5uCCodugL6d-LH8j6jE-JGoDIwyOsXu4fL2HGWjIAtr03nuUbz2ibPVtnSdj5JXGW6k6Fzzv1Ew6AtnmdUXFeSiMFY1_mtNYO1xak8U4ma8o3aU5EN-3X2F19XRWzAWXRD4YVrzom63g02c_dRwxzhMcZ7prIl_pggNhezIP1C7YzRhf7Ymmln9V9Y4K0VdS04q_a8d7sIC-BqJnAjHRLEPKc7FjWWTkamBZud3awT54AcZs2ZuDbGZc1N8vHP1aV538otIsBEZxNYxrN6CMhF0KcsNpu7A2qSLCKlioux0OaaEiPH9jeNfpHblZCuxxZepd5aVa-2EgyLDcUhbGZ-KETxxuax2Q87PUhNfSbl6_tmjJ7QCwqUp28lqrdcNbBXuFOp4APkU84AS6PYxg1E8GijELLEg_u9Gg5crBYmKY_DWHe0qyaYD3zGX-5-u0AxevAaw_HS_hxeujZ4XMn2An4TgdjmyAAqU4Bm97W_ezn240YsrtIZ2b6KznFotY_blb6biQMwvPt5OPzzOBVN1MBaYcChnkB9emsXx7vKj-Pq6rQxqcW9xN81_TadFaBpNCereYdxJDUoRs3ph_ISHVJC-iOlBGZMU2ldFiQ_KqOCkzDXibie230J6VvQQgoWoVuN4QqRnQaMa13q-LdmsBiV7jz5Hk2mh_cWTTvK0PwDRYloRSW-MKAKwh4PLzJ_G2GGVRe4nB2KjZujaO2xrpYQV9cCwJSb27t-N5og2OaFYPFvgRE66xavN9Hg3637V9VVPwZVCEVjCaiPav70iXoST_RwZ78kKHJVxYN_ueynpl1xQuzU_TLHSaYLf46PllWqIUpkS8RjXxde3nYZwp_LN-QBfdeqqVk9HNXaUmAm6sv1zbQB4dLUQPkrwIbHBJdfQ_r6ZwPnAA41b6HKsiz7E1aht9d6i1mcPpEvSojvDR_gFC1N9TE_8nat7Uy8JU06D5cVfQDbS32d0Sk0I4KYxN8-tDWoo9_ReN_SNvdquj6dM171FiulKH8uuuTWB_E1jtSyjTS9Kik_Rv0AGYot4tHML6niPYaDpJHpgUyVmxI6E2cEo3tNN1EUwB2SsQ0tzZLrXfyK60ceg39R-zw_9yFCWa18fQhGwPCS7qbdlInqebLdejn3TzcZeH3GuiT00-gVSKvZ7T4rwoYsJjbqRrbMx9Fp3CtR3wJAdVMGfp9jnFfv9adRucXVGE4iYOrMjfkXIDw9wmtZJylPMB-WLzLZQRdNVqnOu7fEvskxthczg9cQoWQa3gUSKTGsDOwFmFiRmVMh8R5t1pnxRNyZPHaHNS5auFpC5K2WAxQRcZYICagZc3H0mfFAdEs_VpaxWKgIY9VxhNx35m6D4rOuXgn8RITcJDDqsL86Vf0orVSyl6ofHvqbwjNNCINyMbztnziFB1-mbUxVOC5A67EvGQUuygNikeHgdB54RWeBSFnXLED_iVich6vwYjX_gfXrzCqSjdpOj20dm1g3xOxyi0XFB7uw&opi=122715837)Learn moreReplayLearn more