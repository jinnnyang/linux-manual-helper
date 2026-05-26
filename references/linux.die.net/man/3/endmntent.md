---
title: "endmntent(3): file system descriptor file entry - Linux man page"
source: "https://linux.die.net/man/3/endmntent"
---

# endmntent(3) - Linux man page

## Name

getmntent, setmntent, addmntent, endmntent, hasmntopt, getmntent_r - get file system descriptor file entry

## Synopsis

```
#include <stdio.h>
#include <mntent.h>

FILE *setmntent(const char *  filename  , const char *  type  );

struct mntent *getmntent(FILE *  fp  );

int addmntent(FILE *  fp  , const struct mntent *  mnt  );

int endmntent(FILE *  fp  );

char *hasmntopt(const struct mntent *  mnt  , const char *  opt  );

 /* GNU extension */
 #include <mntent.h>

struct mntent *getmntent_r(FILE *  fp  , struct mntent *  mntbuf  ,
                           char *  buf  , int   buflen  );
```

Feature Test Macro Requirements for glibc (see **[feature_test_macros](https://linux.die.net/man/7/feature_test_macros)** (7)):

**getmntent_r** (): _BSD_SOURCE || _SVID_SOURCE

## Description

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&[![](https://tpc.googlesyndication.com/daca_images/simgad/3204214269030233115)](https://googleads.g.doubleclick.net/aclk?sa=l&ai=C3GM5AFUCatG-Jbnks8IPooXv6A3SqLOEhwGk8fWXyRUKEAEgh4n1AWCJi8SE9BOgAeyz8sAByAECqAMByAPJBKoE2AFP0NDfOs7M9QOBW8bzkx_k0b6oNkMio9n503qkcAOFuTsrfyEi7slz99rQ_LHupSWleTMTm1CGLRojbSiU_2Ztsc4uUxuXQRIqSfz3WvqVqn8q940veeZBTFUqOm51hRT6Qu2ekXf1i1vEOsPM18RjFfa4lPm0pq1tYcs-zuMLjP-T7dBPmRtTNRNXOfjgtNWN3iLGQLus4_Znpg0Ql0L3i0c1BavuB3yDsklT3dtLPOoDcy8jtqiH97J2G1ch3NWZq1yvV6STvmQhrkE4t7Mvsd2QD3jeizPABPzk5pbZBYgFhI7P1legBgKAB_zLjb8CqAenzLECqAfi2LECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrEC2AcB0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOlj3pqGsobKUA7EJVynMlZ205oiACgGYCwHICwGiDD5iGQoXY29tLmFtb21lZGlhLm11c2NsZW1hdGVqGQoXY29tLmFtb21lZGlhLm1hZG11c2NsZXN4AYgBAZABAaoNAkpQyA0B6g0TCOLCoqyhspQDFTnyTAIdosIb3fANAogOCdgTC9AVAZgWAcoWAgoA-BYBgBcBshcQGAEqCjE4NjI3Nzk2NDJQBroXAjgBqhgXCQAAAABwQPBAEgoxODYyNzc5NjQyGAGyGAkSAotPGAIiAQDQGAHoGAHCGQIIAQ&ae=1&gclid=EAIaIQobChMI0b6irKGylAMVOfJMAh2iwhvdEAEYASAAEgLb2fD_BwE&num=1&cid=CAQS9QEABaugfXkyKIylLANqRCHPBJDCj_7wJIdZe4WEattc1gd1-xtA_yQXd17HED1g119ULHJ2Zt4IyPfRuE2ATWJRYVFdH4kk49iaeJGALmVmfSZ0TLAttvjlrD83YJyfRJvI6TDRC2C72dMyz6DouVTbkiazv80XstBRv6soumXOCocERKO-kr_AnL_wqIu1lErtIyX8XacUzDGjy_MbnoCIcYWJwG8RzbytgBn1ux63KQV7HHiYIoc5Uben-hkufoR4MJ6IG3rXTCftCH7L_xN1keymU6iizo0wq44Ad5hr5Vk-SspH7B9hppy2gGG1Jalai8QaQxgB&sig=AOD64_3dqrdpG8uctL03Of77kQt4ononuw&client=ca-pub-5823754184406795&rf=2&nb=2&adurl=https://madmuscles.com/funnel/default-261/step-one%3Futm_source%3Dgoogle_display%26utm_medium%3D195737268860%26utm_campaign%3D23535535876%26utm_content%3D803330621970%26utm_term%3D%26camp_name%3D%26asn%3D%26utm_target%3Dv(simple_workouts)_tm1(beginners)_tm2(workout)%26utm_adname%3DGAbestabv4AVGcb1v2AVGci1v1_v1_cYM_dST_pic_MM_tm1(beginners)_tm2(workout)_len_p(google)_aMs_gM_300x250_22-07-25%26gad_source%3D5%26gad_campaignid%3D23535535876%26gclid%3DEAIaIQobChMI0b6irKGylAMVOfJMAh2iwhvdEAEYASAAEgLb2fD_BwE)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskUgw2ISYdR1n2HCIRhhpmigEi_0_Arg-JRBIJKCigYiNwoxciFpLZr_yzus8VHtz7MnyMJm37rOw28U7qL1DtJoiRMcpvYaXQNUH1Jz3SusXHCcOCxUD_COpHRVEpXca89cwqeaXyF9KGlWI9HtYgoyxTgaBoXu98Lr1JwPPmVcqARLUwz1xg9YlNFjw5LRvPU4xDh0kdvtk6cX4yCbZ1gHo7wt6eZc_3WtB6MVk8jzw8SoSEvRsZpEZxG2QQof2E1NkeYgbF4ZeFOgqVu4ac6bSSo6Pofp8J1M14op0iTDPoX7Vs9pDt_dZfXctBAWUlhrp5JM74Bq2UjLLEUGI2icU2jlCitqm_R52zC9jixt5Wj0gfj4Fq8AdKbTj3psHT-e_oj3aorOLwd-ZJz_jhfT-FoeLcrbgsD_FpqQtLPd6UFX33rLNpRsogi5-QKUthhkJAZSvysfuCzj7XmTq7ziGFWUE4Ib33xdBajq1_AFncU5Pn186a65csNB4v98n9mUN_fr1z7PUjgVCar6l0fLgBqYKn6HUHBoioKdTdI_D3CCyQLwmbMnKs3t53gXNcoal0xLz44QGG4u0AvNhHRbK7WTYX-gfhek2CvWAUrd_19NHUY3d0LH6DprY7Qh9qKMUkpONStIwoZ2KBqWn3v_Sq0SNrbq8S4x6zElvHCgmZxWTYgfOz7Ea28Wn-v31tHch85xEC3D35vpQLpAmKvspkONAoW_NAx7wQb9N8e4up24AUdOXsq2Oi6RpsOQ5cRpPnXweaWoJ7rDfMfaBoylYJ7d7BYkSWG6yod5XAHGJjPw08yoQH2c08WJpzHfP3w7iAMBkRtTveCBXZVTB9gX3QGttGnWR2IUuA9lupLDwFF1Enqpnn0rsrYlZ-IrNUFgKduA5aFGPmwer2MUh-9OA8LF3KVD6VlsZRkk-GmH72VCydePh-ooiSmAOuDgayzartbZtVb3qzLqX4ZCR6iHTsERARHC7lvFKxW04aSx4GSZcOzkDu4Qh4pCXNN0uR9i9B2vdfbGjIMc2NRhuT_iBfZSOdy0WlP10LepEbqfmBpPo3Sm11KDFYOgXlaPRc0oGbkUG-91Uwreb-5MnxQSkpmLbKgFfd1RuFzNkKHc-suAXUoWn9tdVOPW0WOyz7_kaS2iRxYsVl23Bg5z4ozFF_YSQynHJtr3S-wn8h06Nsf9Ww8j8Pfcn64noVTPYdQCzx-YKF9Zq-J7ET3oTKq85Tn9BZRHp38799oK4KOCoVYW07GCGVEtUnw-ABIb2XfUjzfnzWukOZDcOOWUP2vCLUvBAxhXqQ0bSd68ueSZVvFQEZgfdI-dxmEkJXw25BTJKaPsdBmO3czZfDUMP-bzIk4KifU-Xn9UI_1M2SKoAnZivF64grGx24jInbT3hFAjgne0yrAwYldlpDBvfsAOyWbaC2yWLB-kLL9GM2o4bmGaNV3TMmIB2YHz8fZuty4giS9ebsrluryytqQefShmthpnAJ5AnXflqqSt-nfB3c9-7T9qyETk5viGKcrjdgJp8b9LojGl6Tmjcom9E4QOryjHRYrtZsF2JN9_bd04hFUxBiS7MFxCmQDEYJomrcBW92f7SN0iGcDvxladnaxlNuqiA4buqRqWruJU76erbldoPX8XGvTdMOYkCHPrUWkyzxcfs2AgBSd6KbPdJuWAlDkpQDnUAZXlyLuYadQBEL5l7wxc-Xyv_os_7DdP7rs4NEsqk29m40RF4cnqiXdjbwPyaAsk-kpSJsP9Gwe2zJoZ3c7yXFYg-XixB6PXtvHVkf_46wkHKDVi165FaSAzyPGd_jHs6SKyOU8gmOmPvubYHTVWeLPvsmXA5Zv5aY2-llxiJeSYi2OyhxEmrknpTkmuPQF_BedT5I2bITByN1W8QFwBx9kZGIPBMtZXB0WNbiX7vA1Mim8oblA_9FDuphWdMbWFy9LBLgfNQ1aXzT9V9KzjOI__Z1WSLVj_JK0-SgvKpLzaK3lgIJ2Tmp5RmkfbeinOZZbSz1bsxfywt3OK7LPXrnJtfU72AmukSyU3yO4wygD4QvEqWblCHGzG0_3KagWn3oIuHOery-TKiD52lCop4w2gQUwuGxkds0DK3VU6nwpcjWjLLCSLlx1PCZwCEY7Y9jhZuJuN6lVcomCQ7_w2gokBEO09HdlIem2IhsfDtOzDWL0OKOsGt_dxcCfmNsIzdIP9lHivUiWbafVYrd06L45HFfx2S7ttuSXPrr-TQFAZ_BRcNnjVupOh39r2odApcswURSQIQljxYu0i6GPFvQVmGAi3KG-g45Uid5g6MhX646LA-5-GyHxqERZFfmlcf1Pn-J420tA-bmlX7s-BMG93Xf5_I9TjmDM8PDRWdrcaO1mPY3Bu0sx-LTlwA3JoqiAWfw8QlNQe5tizUMNkOB4lkfv4uBrqiTbp1-Uypq4AEfzn7PlZJ9VTvraCNLuspGbklqspF2oYAhb4nKQhLSTxYkxNDCkCUnIMOpp57Sp_f3n5P6r1WiUI2nPuxWyE08pEx5QbcdE&opi=122715837)

These routines are used to access the file system description file */etc/fstab* and the mounted file system description file */etc/mtab* .

The **setmntent** () function opens the file system description file *filename* and returns a file pointer which can be used by **getmntent** (). The argument *type* is the type of access required and can take the same values as the *mode* argument of **[fopen](https://linux.die.net/man/3/fopen)** (3).

The **getmntent** () function reads the next line from the file system description file *fp* and returns a pointer to a structure containing the broken out fields from a line in the file. The pointer points to a static area of memory which is overwritten by subsequent calls to **getmntent** ().

The **addmntent** () function adds the *mntent* structure *mnt* to the end of the open file *fp* .

The **endmntent** () function closes the file system description file *fp* .

The **hasmntopt** () function scans the *mnt_opts* field (see below) of the *mntent* structure *mnt* for a substring that matches *opt* . See *<[mntent.h](https://linux.die.net/include/mntent.h)>* and **[mount](https://linux.die.net/man/8/mount)** (8) for valid mount options.

The reentrant **getmntent_r** () function is similar to **getmntent** (), but stores the *struct mount* in the provided **mntbuf* and stores the strings pointed to by the entries in that struct in the provided array *buf* of size *buflen* .

The *mntent* structure is defined in *<[mntent.h](https://linux.die.net/include/mntent.h)>* as follows:

: 
  ```
  struct mntent {
      char *mnt_fsname;   /* name of mounted file system */
      char *mnt_dir;      /* file system path prefix */
      char *mnt_type;     /* mount type (see mntent.h) */
      char *mnt_opts;     /* mount options (see mntent.h) */
      int   mnt_freq;     /* dump frequency in days */
      int   mnt_passno;   /* pass number on parallel fsck */
  };
  ```

Since fields in the mtab and fstab files are separated by whitespace, octal escapes are used to represent the four characters space (\040), tab (\011), newline (\012) and backslash (\134) in those files when they occur in one of the four strings in a *mntent* structure. The routines **addmntent** () and **getmntent** () will convert from string representation to escaped representation and back.

## Return Value

The **getmntent** () and **getmntent_r** () functions return a pointer to the *mntent* structure or NULL on failure.

The **addmntent** () function returns 0 on success and 1 on failure.

The **endmntent** () function always returns 1.

The **hasmntopt** () function returns the address of the substring if a match is found and NULL otherwise.

## Files

```
/etc/fstab          file system description file
/etc/mtab           mounted file system description file
```

## Conforming To

The nonreentrant functions are from SunOS 4.1.3. A routine **getmntent_r** () was introduced in HP-UX 10, but it returns an int. The prototype shown above is glibc-only.

## Notes

System V also has a **getmntent** () function but the calling sequence differs, and the returned structure is different. Under System V */etc/mnttab* is used. 4.4BSD and Digital UNIX have a routine **getmntinfo** (), a wrapper around the system call **getfsstat** ().

## See Also

**[fopen](https://linux.die.net/man/3/fopen)** (3), **[fstab](https://linux.die.net/man/5/fstab)** (5), **[mount](https://linux.die.net/man/8/mount)** (8)

## Referenced By

**[quota](https://linux.die.net/man/3/quota)** (3)