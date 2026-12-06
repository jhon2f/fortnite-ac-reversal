# Devirtualized pseudocode — chain driver_1403ff382

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403ff382` |
| seed | `0x40da4e72aff3fbbb` |
| insns_emulated | `4000` |
| expected_insns | `789` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x6fa61ba071221c1e` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1629 |
| raw mem_writes | 6779 |
| stmts after lifting | 4332 |
| constant-only writes before fold | 2322 |
| constant-only writes after fold  | 2322 |
| byte-stores coalesced | 286 |
| stmts killed by DCE | 1803 |
| CSE duplicate RHS avoided | 72 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.13 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x30d181cca9dd5928
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fef18
   rip = 0x6fa61ba071221c20
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v2403), 0x0)
    t2 = (v2839 + v2833)
    t3 = (v2935 - v2925)
    t4 = (v2945 + v2937)
    t5 = zext<?>(v2955)
    t6 = concat(extract<63:8>(v2956), 0x1)
    t7 = (v2967 + v2925)
    t8 = (v2833 - v2933)
    t9 = (v3084 + v3074)
   t10 = (v3099 + v3091)
   t11 = (v3124 + v3074)
   t12 = (v3139 + v3131)
   t13 = concat(extract<63:8>(v2403), 0x1)
   t14 = (v3906 ^ v3902)
   t15 = (v3908 * v3902)
   t16 = (v3919 >> 0x3c)
   t17 = (v3928 >> 0x20)
   t18 = (v3930 >> (zext<64>(extract<7:0>(v3921)) & 0x3f))
   t19 = (v3937 ^ v3915)
   t20 = (v3953 ^ v3951)
   t21 = (v3955 * v3951)
   t22 = (v3966 >> 0x3c)
   t23 = (v3975 >> 0x20)
   t24 = (v3977 >> (zext<64>(extract<7:0>(v3968)) & 0x3f))
   t25 = (v3944 * v3902)
   t26 = (v3984 ^ v3962)
   t27 = (v3995 * v3951)
   t28 = (v3991 ^ v4002)
   t29 = (v4015 ^ v4013)
   t30 = (v4017 * v4013)
   t31 = (v4028 >> 0x3c)
   t32 = (v4037 >> 0x20)
   t33 = (v4039 >> (zext<64>(extract<7:0>(v4030)) & 0x3f))
   t34 = (v4053 + v4006)
   t35 = (v4046 ^ v4024)
   t36 = (v4063 * v4013)
   t37 = (v4070 ^ v4002)
   t38 = (v4081 ^ v4074)
   t39 = (v4092 ^ v4090)
   t40 = (v4094 * v4090)
   t41 = (v4105 >> 0x3c)
   t42 = (v4114 >> 0x20)
   t43 = (v4116 >> (zext<64>(extract<7:0>(v4107)) & 0x3f))
   t44 = (v4123 ^ v4101)
   t45 = (v4130 * v4090)
   t46 = (v4137 ^ v4002)
   t47 = (v4148 ^ v4141)
   t48 = (v4150 | v4083)
   t49 = concat(0x0, ((v4184 == 1) ? 0x1 : 0x0))
   t50 = (v4190 ^ v4188)
   t51 = (v4192 * v4188)
   t52 = (v4203 >> 0x3c)
   t53 = (v4212 >> 0x20)
   t54 = (v4214 >> (zext<64>(extract<7:0>(v4205)) & 0x3f))
   t55 = (v4221 ^ v4199)
   t56 = (v4228 * v4188)
   t57 = (v4235 ^ v4002)
   t58 = concat(0x0, ((v4261 == 1) ? 0x1 : 0x0))
   t59 = zext<?>(v4311)
   t60 = (v4055 * v4312)
   t61 = (v4714 - v4392)
   t62 = (v4724 + v4716)
   t63 = (v4734 + v4392)
   t64 = (v4859 - v4778)
   t65 = (v5168 - v4778)
   t66 = (v5175 - v4882)
   t67 = (v5231 + v5183)
   t68 = (v5294 - v4778)
   t69 = (v5296 - v4882)
   t70 = (v5320 + v5312)
   t71 = (v5334 + v4778)
   t72 = (v5347 + v5330)
   t73 = (v5399 - v5349)
   t74 = (v5750 - v4778)
   t75 = (v5757 - v4882)
   t76 = (v5773 - v5330)
   t77 = (v5781 - v5595)
   t78 = (v5797 + v5789)
   t79 = (v4778 + v2794)
   t80 = (v5807 + v5334)
   t81 = (v5815 + v5330)
   t82 = (v5823 + v5595)
   t83 = (v5839 + v5831)
   t84 = (v5902 * v4312)
   t85 = (v5908 + v5904)
   t86 = (v5904 - v5918)
   t87 = (v5930 + v5922)
   t88 = (v5922 - v5942)
   t89 = (v5954 + v5946)
   t90 = -(v5986)
   t91 = (v5876 - v5986)
   t92 = (v6016 + v6026)
   t93 = (v6008 - v6026)
   t94 = (v6093 - v6086)
   t95 = (v6103 + v6095)
   t96 = (v6135 + v6129)
   t97 = (v6328 - v6326)
   t98 = -(v6326)
   t99 = (v6326 + v6338)
  t100 = (v6344 - v6338)
  t101 = (v6330 - v6338)
  t102 = (v6352 + v6376)
  t103 = (v6368 - v6376)
  t104 = (v6496 * v4312)
  t105 = (v6510 + v6502)
  t106 = (v6502 - v6520)
  t107 = (v6532 + v6524)
  t108 = (v6524 - v6542)
  t109 = (v6554 + v6546)
  t110 = (v6498 + v3020)
  t111 = (v6568 + v5918)
  t112 = (v6576 + v5942)
  t113 = (v6592 + v6520)
  t114 = (v6600 + v6542)
  t115 = (v6624 + v6616)
  t116 = (v6626 + v5853)
  t117 = (v7572 ^ v7570)
  t118 = (v7574 * v7570)
  t119 = (v7585 >> 0x3c)
  t120 = (v7594 >> 0x20)
  t121 = (v7596 >> (zext<64>(extract<7:0>(v7587)) & 0x3f))
  t122 = (v7603 ^ v7581)
  t123 = (v7619 ^ v7617)
  t124 = (v7621 * v7617)
  t125 = (v7632 >> 0x3c)
  t126 = (v7641 >> 0x20)
  t127 = (v7643 >> (zext<64>(extract<7:0>(v7634)) & 0x3f))
  t128 = (v7610 * v7570)
  t129 = (v7650 ^ v7628)
  t130 = (v7661 * v7617)
  t131 = (v7668 ^ v7657)
  t132 = (v7681 ^ v7679)
  t133 = (v7683 * v7679)
  t134 = (v7694 >> 0x3c)
  t135 = (v7703 >> 0x20)
  t136 = (v7705 >> (zext<64>(extract<7:0>(v7696)) & 0x3f))
  t137 = (v7719 + v7672)
  t138 = (v7712 ^ v7690)
  t139 = (v7740 * v7679)
  t140 = (v7747 ^ v7657)
  t141 = (v7758 ^ v7751)
  t142 = (v7769 ^ v7767)
  t143 = (v7771 * v7767)
  t144 = (v7782 >> 0x3c)
  t145 = (v7791 >> 0x20)
  t146 = (v7793 >> (zext<64>(extract<7:0>(v7784)) & 0x3f))
  t147 = (v7800 ^ v7778)
  t148 = (v7807 * v7767)
  t149 = (v7814 ^ v7657)
  t150 = (v7825 ^ v7818)
  t151 = (v7827 | v7760)
  t152 = concat(0x0, ((v7850 == 1) ? 0x1 : 0x0))
  t153 = (v7856 ^ v7854)
  t154 = (v7858 * v7854)
  t155 = (v7869 >> 0x3c)
  t156 = (v7878 >> 0x20)
  t157 = (v7880 >> (zext<64>(extract<7:0>(v7871)) & 0x3f))
  t158 = (v7887 ^ v7865)
  t159 = (v7894 * v7854)
  t160 = (v7901 ^ v7657)
  t161 = concat(0x0, ((v7927 == 1) ? 0x1 : 0x0))
  t162 = zext<?>(v8364)
  t163 = (v8365 * v7721)
  t164 = (v8378 ^ v8376)
  t165 = (v8380 * v8376)
  t166 = (v8391 >> 0x3c)
  t167 = (v8400 >> 0x20)
  t168 = (v8402 >> (zext<64>(extract<7:0>(v8393)) & 0x3f))
  t169 = (v8418 ^ v8416)
  t170 = (v8420 * v8416)
  t171 = (v8431 >> 0x3c)
  t172 = (v8440 >> 0x20)
  t173 = (v8442 >> (zext<64>(extract<7:0>(v8433)) & 0x3f))
  t174 = (v8409 ^ v8387)
  t175 = (v8456 * v8376)
  t176 = (v8449 ^ v8427)
  t177 = (v8467 * v8416)
  t178 = (v8463 ^ v8474)
  t179 = (v8485 ^ v8478)
  t180 = (v8496 ^ v8494)
  t181 = (v8498 * v8494)
  t182 = (v8509 >> 0x3c)
  t183 = (v8518 >> 0x20)
  t184 = (v8520 >> (zext<64>(extract<7:0>(v8511)) & 0x3f))
  t185 = (v8527 ^ v8505)
  t186 = (v8534 * v8494)
  t187 = (v8541 ^ v8474)
  t188 = (v8552 ^ v8545)
  t189 = (v8561 + v8372)
  t190 = (v8602 - v8372)
  t191 = (v8604 + 0x58b5)
  t192 = (v8554 | v8487)
  t193 = concat(extract<63:8>(v8487), ((v8629 == 1) ? 0x1 : 0x0))
  t194 = (v7657 ^ v8474)
  t195 = concat(0x0, ((v8662 == 1) ? 0x1 : 0x0))
  t196 = (v8668 ^ v8666)
  t197 = (v8670 * v8666)
  t198 = (v8681 >> 0x3c)
  t199 = (v8690 >> 0x20)
  t200 = (v8692 >> (zext<64>(extract<7:0>(v8683)) & 0x3f))
  t201 = (v8699 ^ v8677)
  t202 = (v8715 * v8666)
  t203 = (v8722 ^ v8474)
  t204 = (v8726 - v8372)
  t205 = (v8751 + v8743)
  t206 = (v8769 + v8761)
  t207 = (v8841 - v8821)
  t208 = (v8867 + v8821)
  t209 = (v8881 & v8879)
  t210 = (v8883 + v8883)
  t211 = (v8879 + v7496)
  t212 = (v8898 - v8890)
  t213 = (v8918 & v8916)
  t214 = (v8906 & v8916)
  t215 = (v8934 >> 0x28)
  t216 = (v8943 >> 0x27)
  t217 = zext<?>(v8952)
  t218 = (v8908 & v8916)
  t219 = concat(0x0, (((~(v8976) & ~(v8980)) == 1) ? 0x1 : 0x0))
  t220 = zext<?>(v8984)
  t221 = zext<?>(v9026)
  t222 = zext<?>(v9035)
  t223 = zext<?>(v9044)
  t224 = (v9045 << 0x28)
  t225 = (v9053 | v8960)
  t226 = (v9067 - v9060)
  t227 = (v9077 + v9060)
  t228 = (v9100 - v8839)
  t229 = (v9110 + v8839)
  t230 = (v9238 - v9231)
  t231 = (v9248 + v9231)
  t232 = (v7496 - v9273)
  t233 = (v9314 + v9273)
  t234 = (v8733 - v9389)
  t235 = (v9399 + v9391)
  t236 = (v9409 + v9389)
  t237 = (v9419 + v9411)
  t238 = (v9500 + v8783)
  t239 = zext<?>(v9563)
  t240 = zext<?>(v9678)
  t241 = zext<?>(v9755)
  t242 = zext<?>(v9870)
  t243 = zext<?>(v10099)
  t244 = zext<?>(v10138)
  t245 = zext<?>(v10177)
  t246 = zext<?>(v10254)
  t247 = zext<?>(v10369)
  t248 = zext<?>(v10446)
  t249 = (v10582 + v10580)
  t250 = (v10603 + v10580)
  t251 = (v10584 + 0x140003dc3)
  t252 = (v10632 + v10624)
  t253 = concat(0x0, (((~(v10710) & ~(v10714)) == 1) ? 0x1 : 0x0))
  t254 = (v10728 ^ v10683)
  t255 = (v10730 + v10720)
  t256 = (v10745 + v10737)
  t257 = (v10757 ^ v10755)
  t258 = (v10759 * v10755)
  t259 = (v10770 >> 0x3c)
  t260 = (v10779 >> 0x20)
  t261 = (v10781 >> (zext<64>(extract<7:0>(v10772)) & 0x3f))
  t262 = (v10788 ^ v10766)
  t263 = (v10804 ^ v10802)
  t264 = (v10806 * v10802)
  t265 = (v10817 >> 0x3c)
  t266 = (v10826 >> 0x20)
  t267 = (v10828 >> (zext<64>(extract<7:0>(v10819)) & 0x3f))
  t268 = (v10795 * v10755)
  t269 = (v10835 ^ v10813)
  t270 = (v10846 * v10802)
  t271 = (v10853 ^ v10842)
  t272 = (v10866 ^ v10864)
  t273 = (v10868 * v10864)
  t274 = (v10879 >> 0x3c)
  t275 = (v10888 >> 0x20)
  t276 = (v10890 >> (zext<64>(extract<7:0>(v10881)) & 0x3f))
  t277 = (v10904 + v10857)
  t278 = (v10897 ^ v10875)
  t279 = (v10925 * v10864)
  t280 = (v10932 ^ v10842)
  t281 = (v10943 ^ v10936)
  t282 = (v10954 ^ v10952)
  t283 = (v10956 * v10952)
  t284 = (v10967 >> 0x3c)
  t285 = (v10976 >> 0x20)
  t286 = (v10978 >> (zext<64>(extract<7:0>(v10969)) & 0x3f))
  t287 = (v10985 ^ v10963)
  t288 = (v10992 * v10952)
  t289 = (v10999 ^ v10842)
  t290 = (v11010 ^ v11003)
  t291 = (v10747 * v10716)
  t292 = (v11012 | v10945)
  t293 = concat(0x0, ((v11035 == 1) ? 0x1 : 0x0))
  t294 = (v11041 ^ v11039)
  t295 = (v11043 * v11039)
  t296 = (v11054 >> 0x3c)
  t297 = (v11063 >> 0x20)
  t298 = (v11065 >> (zext<64>(extract<7:0>(v11056)) & 0x3f))
  t299 = (v11072 ^ v11050)
  t300 = (v11079 * v11039)
  t301 = (v11086 ^ v10842)
  t302 = concat(0x0, ((v11112 == 1) ? 0x1 : 0x0))
  t303 = (v11222 ^ v10683)
  t304 = (v11224 + v10720)
  t305 = (v11239 + v11231)
  t306 = (v11241 * v10716)
  t307 = (v11264 ^ v10683)
  t308 = (v11273 + v11266)
  t309 = (v11283 ^ v10683)
  t310 = (v11294 + v11285)
  t311 = (v11275 + v10720)
  t312 = (v11304 * v10716)
  t313 = (v11342 ^ v10683)
  t314 = (v11344 + v11334)
  t315 = (v11359 + v11351)
  t316 = (v11275 + v10666)
  t317 = (v11361 * v10716)
  t318 = (v11392 ^ v10683)
  t319 = (v11394 + v11334)
  t320 = (v11409 + v11401)
  t321 = (v11419 ^ v10683)
  t322 = (v11421 + v11334)
  t323 = (v11436 + v11428)
  t324 = (v11446 ^ v10683)
  t325 = (v11448 + v10720)
  t326 = (v11463 + v11455)
  t327 = (v11473 ^ v10683)
  t328 = (v11484 + v11475)
  t329 = (v11411 * v10716)
  t330 = (v11438 * v10716)
  t331 = (v11465 * v10716)
  t332 = zext<?>(v11549)
  t333 = (v11550 * v10906)
  t334 = (v11563 ^ v11561)
  t335 = (v11565 * v11561)
  t336 = (v11576 >> 0x3c)
  t337 = (v11585 >> 0x20)
  t338 = (v11587 >> (zext<64>(extract<7:0>(v11578)) & 0x3f))
  t339 = (v11603 ^ v11601)
  t340 = (v11605 * v11601)
  t341 = (v11616 >> 0x3c)
  t342 = (v11625 >> 0x20)
  t343 = (v11627 >> (zext<64>(extract<7:0>(v11618)) & 0x3f))
  t344 = (v11594 ^ v11572)
  t345 = (v11641 * v11561)
  t346 = (v11634 ^ v11612)
  t347 = (v11652 * v11601)
  t348 = (v11648 ^ v11659)
  t349 = (v11670 ^ v11663)
  t350 = (v11681 ^ v11679)
  t351 = (v11683 * v11679)
  t352 = (v11694 >> 0x3c)
  t353 = (v11703 >> 0x20)
  t354 = (v11705 >> (zext<64>(extract<7:0>(v11696)) & 0x3f))
  t355 = (v11712 ^ v11690)
  t356 = (v11719 * v11679)
  t357 = (v11726 ^ v11659)
  t358 = (v11737 ^ v11730)
  t359 = (v11746 + v11557)
  t360 = zext<?>(v11767)
  t361 = zext<?>(v11770)
  t362 = (v11789 - v11557)
  t363 = (v11791 + 0x58b5)
  t364 = (v11799 * v11771)
  t365 = (v11739 | v11672)
  t366 = concat(extract<63:8>(v11672), ((v11816 == 1) ? 0x1 : 0x0))
  t367 = concat(0x0, ((((~(v10710) & ~(v10714)) == 1) ? 0x1 : 0x0) & ((v11816 == 1) ? 0x1 : 0x0)))
  t368 = (v10842 ^ v11659)
  t369 = concat(0x0, ((v11849 == 1) ? 0x1 : 0x0))
  t370 = (v11855 ^ v11853)
  t371 = (v11857 * v11853)
  t372 = (v11868 >> 0x3c)
  t373 = (v11877 >> 0x20)
  t374 = (v11879 >> (zext<64>(extract<7:0>(v11870)) & 0x3f))
  t375 = zext<?>(v11894)
  t376 = zext<?>(v11897)
  t377 = (v11886 ^ v11864)
  t378 = (v11905 * v11853)
  t379 = (v11912 ^ v11659)
  t380 = (v11916 - v11557)
  t381 = (v11931 - v11807)
  t382 = (v11941 + v11933)
  t383 = (v11807 + v11748)
  t384 = (v11959 + v11951)
  t385 = (v11943 * v11898)
  t386 = (v11961 + v11969)
  t387 = zext<?>(v11992)
  t388 = concat(extract<63:8>(v11993), (extract<7:0>(v11292) ^ 0x40))
  t389 = concat(extract<63:8>(v11993), ((extract<7:0>(v11292) ^ 0x40) + 0x43))
  t390 = zext<?>(v12019)
  t391 = concat(extract<63:8>(v12020), ~(extract<7:0>(v11292)))
  t392 = concat(extract<63:8>(v12020), (~(extract<7:0>(v11292)) | ((v10689 == 1) ? 0x1 : 0x0)))
  t393 = zext<?>(v12044)
  t394 = zext<?>(v12047)
  t395 = (v12048 | v11898)
  t396 = (v12035 * v12055)
  t397 = (v12076 & v12074)
  t398 = (v12078 + v12078)
  t399 = (v12074 + v10681)
  t400 = (v12093 - v12085)
  t401 = (v12113 & v12111)
  t402 = (v12101 & v12111)
  t403 = (v12129 >> 0x28)
  t404 = (v12138 >> 0x27)
  t405 = zext<?>(v12147)
  t406 = (v12103 & v12111)
  t407 = concat(0x0, (((~(v12171) & ~(v12175)) == 1) ? 0x1 : 0x0))
  t408 = zext<?>(v12179)
  t409 = zext<?>(v12221)
  t410 = zext<?>(v12230)
  t411 = zext<?>(v12239)
  t412 = (v12240 << 0x28)
  t413 = (v12248 | v12155)
  t414 = (v12262 - v12255)
  t415 = (v12264 * v12055)
  t416 = (v12272 + v12255)
  t417 = (v12295 - v12031)
  t418 = (v12297 * v12055)
  t419 = (v12305 + v12031)
  t420 = (v12435 * v12055)
  t421 = (v12501 * v12055)
  t422 = (v12532 ^ v11292)
  t423 = (v12541 - v12534)
  t424 = (v12551 + v12534)
  t425 = (v12543 * v11898)
  t426 = (v12553 + v12561)
  t427 = (v11923 - v12584)
  t428 = (v12594 + v12586)
  t429 = (v12604 + v12584)
  t430 = (v12614 + v12606)
  t431 = (v12596 * v11898)
  t432 = (v12616 + v12624)
  t433 = (v12647 * v12649)
  t434 = (v12649 * v12655)
  t435 = (v12663 + v12661)
  t436 = (v12665 * v11898)
  t437 = (v12651 + v12584)
  t438 = (v12677 + v12673)
  t439 = (v12693 + v12685)
  t440 = (v12695 + v11973)
  t441 = (v12879 * v12877)
  t442 = (v12885 >> 0x20)
  t443 = (v12894 >> 0x3c)
  t444 = (v12887 >> (zext<64>(extract<7:0>(v12896)) & 0x3f))
  t445 = (v12903 ^ v12881)
  t446 = (v12912 * v12877)
  t447 = (v12919 ^ v12873)
  t448 = (v12875 << 0x30)
  t449 = (v12930 | v12769)
  t450 = (v12944 * v12923)
  t451 = -(v12946)
  t452 = (v12962 * v12923)
  t453 = (v12968 ^ v12873)
  t454 = (v12970 ^ v12964)
  t455 = (v12984 * v12923)
  t456 = (v12990 - v12986)
  t457 = extract<63:56>(v2048)
  t458 = extract<55:48>(v2048)
  t459 = extract<47:40>(v2048)
  t460 = extract<39:32>(v2048)
  t461 = extract<31:24>(v2048)
  t462 = extract<23:16>(v2048)
  t463 = extract<15:8>(v2048)
  t464 = extract<63:56>(v2050)
  t465 = extract<55:48>(v2050)
  t466 = extract<47:40>(v2050)
  t467 = extract<39:32>(v2050)
  t468 = extract<31:24>(v2050)
  t469 = extract<23:16>(v2050)
  t470 = extract<15:8>(v2050)
  t471 = extract<63:56>(v2054)
  t472 = extract<55:48>(v2054)
  t473 = extract<47:40>(v2054)
  t474 = extract<39:32>(v2054)
  t475 = extract<31:24>(v2054)
  t476 = extract<23:16>(v2054)
  t477 = extract<15:8>(v2054)
  t478 = extract<63:56>(v2058)
  t479 = extract<55:48>(v2058)
  t480 = extract<47:40>(v2058)
  t481 = extract<39:32>(v2058)
  t482 = extract<31:24>(v2058)
  t483 = extract<23:16>(v2058)
  t484 = extract<15:8>(v2058)
  t485 = extract<63:56>(v2056)
  t486 = extract<55:48>(v2056)
  t487 = extract<47:40>(v2056)
  t488 = extract<39:32>(v2056)
  t489 = extract<31:24>(v2056)
  t490 = extract<23:16>(v2056)
  t491 = extract<15:8>(v2056)
  t492 = extract<63:56>(v2051)
  t493 = extract<55:48>(v2051)
  t494 = extract<47:40>(v2051)
  t495 = extract<39:32>(v2051)
  t496 = extract<31:24>(v2051)
  t497 = extract<23:16>(v2051)
  t498 = extract<15:8>(v2051)
  t499 = extract<63:56>(v2053)
  t500 = extract<55:48>(v2053)
  t501 = extract<47:40>(v2053)
  t502 = extract<39:32>(v2053)
  t503 = extract<31:24>(v2053)
  t504 = extract<23:16>(v2053)
  t505 = extract<15:8>(v2053)
  t506 = extract<63:56>(v2055)
  t507 = extract<55:48>(v2055)
  t508 = extract<47:40>(v2055)
  t509 = extract<39:32>(v2055)
  t510 = extract<31:24>(v2055)
  t511 = extract<23:16>(v2055)
  t512 = extract<15:8>(v2055)
  t513 = extract<63:56>(v2057)
  t514 = extract<55:48>(v2057)
  t515 = extract<47:40>(v2057)
  t516 = extract<39:32>(v2057)
  t517 = extract<31:24>(v2057)
  t518 = extract<23:16>(v2057)
  t519 = extract<15:8>(v2057)
  t520 = extract<63:56>(v2403)
  t521 = extract<55:48>(v2403)
  t522 = extract<47:40>(v2403)
  t523 = extract<39:32>(v2403)
  t524 = extract<31:24>(v2403)
  t525 = extract<23:16>(v2403)
  t526 = extract<15:8>(v2403)
  t527 = extract<63:56>(v2059)
  t528 = extract<55:48>(v2059)
  t529 = extract<47:40>(v2059)
  t530 = extract<39:32>(v2059)
  t531 = extract<31:24>(v2059)
  t532 = extract<23:16>(v2059)
  t533 = extract<15:8>(v2059)
  t534 = extract<63:56>(v2049)
  t535 = extract<55:48>(v2049)
  t536 = extract<47:40>(v2049)
  t537 = extract<39:32>(v2049)
  t538 = extract<31:24>(v2049)
  t539 = extract<23:16>(v2049)
  t540 = extract<15:8>(v2049)
  t541 = extract<63:56>(v2807)
  t542 = extract<55:48>(v2807)
  t543 = extract<47:40>(v2807)
  t544 = extract<39:32>(v2807)
  t545 = extract<31:24>(v2807)
  t546 = extract<23:16>(v2807)
  t547 = extract<15:8>(v2807)
  t548 = extract<63:56>(v2820)
  t549 = extract<55:48>(v2820)
  t550 = extract<47:40>(v2820)
  t551 = extract<39:32>(v2820)
  t552 = extract<31:24>(v2820)
  t553 = extract<23:16>(v2820)
  t554 = extract<15:8>(v2820)
  t555 = extract<31:0>(v2919)
  t556 = extract<63:56>(v2984)
  t557 = extract<55:48>(v2984)
  t558 = extract<47:40>(v2984)
  t559 = extract<39:32>(v2984)
  t560 = extract<31:24>(v2984)
  t561 = extract<23:16>(v2984)
  t562 = extract<15:8>(v2984)
  t563 = extract<63:56>(v3005)
  t564 = extract<55:48>(v3005)
  t565 = extract<47:40>(v3005)
  t566 = extract<39:32>(v3005)
  t567 = extract<31:24>(v3005)
  t568 = extract<23:16>(v3005)
  t569 = extract<15:8>(v3005)
  t570 = extract<63:56>(v3035)
  t571 = extract<55:48>(v3035)
  t572 = extract<47:40>(v3035)
  t573 = extract<39:32>(v3035)
  t574 = extract<31:24>(v3035)
  t575 = extract<23:16>(v3035)
  t576 = extract<15:8>(v3035)
  t577 = extract<63:56>(v3048)
  t578 = extract<55:48>(v3048)
  t579 = extract<47:40>(v3048)
  t580 = extract<39:32>(v3048)
  t581 = extract<31:24>(v3048)
  t582 = extract<23:16>(v3048)
  t583 = extract<15:8>(v3048)
  t584 = (v4239 - v4246)
  t585 = (extract<31:0>(v4265) & extract<31:0>(v4186))
  t586 = extract<63:56>(v4312)
  t587 = extract<55:48>(v4312)
  t588 = extract<47:40>(v4312)
  t589 = extract<39:32>(v4312)
  t590 = extract<31:24>(v4311)
  t591 = extract<23:16>(v4311)
  t592 = extract<15:8>(v4311)
  t593 = extract<63:56>(v5334)
  t594 = extract<55:48>(v5334)
  t595 = extract<47:40>(v5334)
  t596 = extract<39:32>(v5334)
  t597 = extract<31:24>(v5334)
  t598 = extract<23:16>(v5334)
  t599 = extract<15:8>(v5334)
  t600 = extract<63:56>(v5853)
  t601 = extract<55:48>(v5853)
  t602 = extract<47:40>(v5853)
  t603 = extract<39:32>(v5853)
  t604 = extract<31:24>(v5853)
  t605 = extract<23:16>(v5853)
  t606 = extract<15:8>(v5853)
  t607 = extract<63:56>(v6060)
  t608 = extract<55:48>(v6060)
  t609 = extract<47:40>(v6060)
  t610 = extract<39:32>(v6060)
  t611 = extract<31:24>(v6060)
  t612 = extract<23:16>(v6060)
  t613 = extract<15:8>(v6060)
  t614 = extract<63:56>(v6050)
  t615 = extract<55:48>(v6050)
  t616 = extract<47:40>(v6050)
  t617 = extract<39:32>(v6050)
  t618 = extract<31:24>(v6050)
  t619 = extract<23:16>(v6050)
  t620 = extract<15:8>(v6050)
  t621 = extract<63:56>(v6143)
  t622 = extract<55:48>(v6143)
  t623 = extract<47:40>(v6143)
  t624 = extract<39:32>(v6143)
  t625 = extract<31:24>(v6143)
  t626 = extract<23:16>(v6143)
  t627 = extract<15:8>(v6143)
  t628 = extract<63:56>(v6222)
  t629 = extract<55:48>(v6222)
  t630 = extract<47:40>(v6222)
  t631 = extract<39:32>(v6222)
  t632 = extract<31:24>(v6222)
  t633 = extract<23:16>(v6222)
  t634 = extract<15:8>(v6222)
  t635 = extract<63:56>(v6311)
  t636 = extract<55:48>(v6311)
  t637 = extract<47:40>(v6311)
  t638 = extract<39:32>(v6311)
  t639 = extract<31:24>(v6311)
  t640 = extract<23:16>(v6311)
  t641 = extract<15:8>(v6311)
  t642 = extract<63:56>(v6400)
  t643 = extract<55:48>(v6400)
  t644 = extract<47:40>(v6400)
  t645 = extract<39:32>(v6400)
  t646 = extract<31:24>(v6400)
  t647 = extract<23:16>(v6400)
  t648 = extract<15:8>(v6400)
  t649 = extract<63:56>(v6670)
  t650 = extract<55:48>(v6670)
  t651 = extract<47:40>(v6670)
  t652 = extract<39:32>(v6670)
  t653 = extract<31:24>(v6670)
  t654 = extract<23:16>(v6670)
  t655 = extract<15:8>(v6670)
  t656 = extract<63:56>(v6676)
  t657 = extract<55:48>(v6676)
  t658 = extract<47:40>(v6676)
  t659 = extract<39:32>(v6676)
  t660 = extract<31:24>(v6676)
  t661 = extract<23:16>(v6676)
  t662 = extract<15:8>(v6676)
  t663 = extract<63:56>(v6682)
  t664 = extract<55:48>(v6682)
  t665 = extract<47:40>(v6682)
  t666 = extract<39:32>(v6682)
  t667 = extract<31:24>(v6682)
  t668 = extract<23:16>(v6682)
  t669 = extract<15:8>(v6682)
  t670 = extract<63:56>(v6690)
  t671 = extract<55:48>(v6690)
  t672 = extract<47:40>(v6690)
  t673 = extract<39:32>(v6690)
  t674 = extract<31:24>(v6690)
  t675 = extract<23:16>(v6690)
  t676 = extract<15:8>(v6690)
  t677 = extract<63:56>(v6720)
  t678 = extract<55:48>(v6720)
  t679 = extract<47:40>(v6720)
  t680 = extract<39:32>(v6720)
  t681 = extract<31:24>(v6720)
  t682 = extract<23:16>(v6720)
  t683 = extract<15:8>(v6720)
  t684 = extract<63:56>(v6700)
  t685 = extract<55:48>(v6700)
  t686 = extract<47:40>(v6700)
  t687 = extract<39:32>(v6700)
  t688 = extract<31:24>(v6700)
  t689 = extract<23:16>(v6700)
  t690 = extract<15:8>(v6700)
  t691 = extract<63:56>(v6704)
  t692 = extract<55:48>(v6704)
  t693 = extract<47:40>(v6704)
  t694 = extract<39:32>(v6704)
  t695 = extract<31:24>(v6704)
  t696 = extract<23:16>(v6704)
  t697 = extract<15:8>(v6704)
  t698 = extract<63:56>(v6706)
  t699 = extract<55:48>(v6706)
  t700 = extract<47:40>(v6706)
  t701 = extract<39:32>(v6706)
  t702 = extract<31:24>(v6706)
  t703 = extract<23:16>(v6706)
  t704 = extract<15:8>(v6706)
  t705 = extract<63:56>(v6712)
  t706 = extract<55:48>(v6712)
  t707 = extract<47:40>(v6712)
  t708 = extract<39:32>(v6712)
  t709 = extract<31:24>(v6712)
  t710 = extract<23:16>(v6712)
  t711 = extract<15:8>(v6712)
  t712 = extract<63:56>(v7092)
  t713 = extract<55:48>(v7092)
  t714 = extract<47:40>(v7092)
  t715 = extract<39:32>(v7092)
  t716 = extract<31:24>(v7092)
  t717 = extract<23:16>(v7092)
  t718 = extract<15:8>(v7092)
  t719 = extract<63:56>(v6722)
  t720 = extract<55:48>(v6722)
  t721 = extract<47:40>(v6722)
  t722 = extract<39:32>(v6722)
  t723 = extract<31:24>(v6722)
  t724 = extract<23:16>(v6722)
  t725 = extract<15:8>(v6722)
  t726 = extract<63:56>(v6726)
  t727 = extract<55:48>(v6726)
  t728 = extract<47:40>(v6726)
  t729 = extract<39:32>(v6726)
  t730 = extract<31:24>(v6726)
  t731 = extract<23:16>(v6726)
  t732 = extract<15:8>(v6726)
  t733 = extract<63:56>(v7721)
  t734 = extract<55:48>(v7721)
  t735 = extract<47:40>(v7721)
  t736 = extract<39:32>(v7721)
  t737 = extract<31:24>(v7721)
  t738 = extract<23:16>(v7721)
  t739 = extract<15:8>(v7721)
  t740 = (v7905 - v7912)
  t741 = extract<63:56>(v7929)
  t742 = extract<55:48>(v7929)
  t743 = extract<47:40>(v7929)
  t744 = extract<39:32>(v7929)
  t745 = extract<31:24>(v7929)
  t746 = extract<23:16>(v7929)
  t747 = extract<15:8>(v7929)
  t748 = extract<63:56>(v7942)
  t749 = extract<55:48>(v7942)
  t750 = extract<47:40>(v7942)
  t751 = extract<39:32>(v7942)
  t752 = extract<31:24>(v7942)
  t753 = extract<23:16>(v7942)
  t754 = extract<15:8>(v7942)
  t755 = extract<63:56>(v7955)
  t756 = extract<55:48>(v7955)
  t757 = extract<47:40>(v7955)
  t758 = extract<39:32>(v7955)
  t759 = extract<31:24>(v7955)
  t760 = extract<23:16>(v7955)
  t761 = extract<15:8>(v7955)
  t762 = extract<63:56>(v7970)
  t763 = extract<55:48>(v7970)
  t764 = extract<47:40>(v7970)
  t765 = extract<39:32>(v7970)
  t766 = extract<31:24>(v7970)
  t767 = extract<23:16>(v7970)
  t768 = extract<15:8>(v7970)
  t769 = extract<63:56>(v7996)
  t770 = extract<55:48>(v7996)
  t771 = extract<47:40>(v7996)
  t772 = extract<39:32>(v7996)
  t773 = extract<31:24>(v7996)
  t774 = extract<23:16>(v7996)
  t775 = extract<15:8>(v7996)
  t776 = (extract<31:0>(v8035) & extract<31:0>(v7852))
  t777 = extract<63:56>(v8563)
  t778 = extract<55:48>(v8563)
  t779 = extract<47:40>(v8563)
  t780 = extract<39:32>(v8563)
  t781 = extract<31:24>(v8563)
  t782 = extract<23:16>(v8563)
  t783 = extract<15:8>(v8563)
  t784 = (v8640 - v8647)
  t785 = (extract<31:0>(v8945) & 0x16d27c)
  t786 = (v8960 - v8927)
  t787 = (extract<31:0>(v8982) | v8952)
  t788 = (v8927 - v8920)
  t789 = extract<63:56>(v8783)
  t790 = extract<55:48>(v8783)
  t791 = extract<47:40>(v8783)
  t792 = extract<39:32>(v8783)
  t793 = extract<31:24>(v8783)
  t794 = extract<23:16>(v8783)
  t795 = extract<15:8>(v8783)
  t796 = extract<63:56>(v8871)
  t797 = extract<55:48>(v8871)
  t798 = extract<47:40>(v8871)
  t799 = extract<39:32>(v8871)
  t800 = extract<31:24>(v8871)
  t801 = extract<23:16>(v8871)
  t802 = extract<15:8>(v8871)
  t803 = (extract<31:0>(v8936) + zext<?>(v8994))
  t804 = (v9026 - v8984)
  t805 = (v9035 + 0xff8b693e)
  t806 = extract<63:56>(v9081)
  t807 = extract<55:48>(v9081)
  t808 = extract<47:40>(v9081)
  t809 = extract<39:32>(v9081)
  t810 = extract<31:24>(v9081)
  t811 = extract<23:16>(v9081)
  t812 = extract<15:8>(v9081)
  t813 = extract<63:56>(v9114)
  t814 = extract<55:48>(v9114)
  t815 = extract<47:40>(v9114)
  t816 = extract<39:32>(v9114)
  t817 = extract<31:24>(v9114)
  t818 = extract<23:16>(v9114)
  t819 = extract<15:8>(v9114)
  t820 = extract<63:56>(v9252)
  t821 = extract<55:48>(v9252)
  t822 = extract<47:40>(v9252)
  t823 = extract<39:32>(v9252)
  t824 = extract<31:24>(v9252)
  t825 = extract<23:16>(v9252)
  t826 = extract<15:8>(v9252)
  t827 = extract<63:56>(v9318)
  t828 = extract<55:48>(v9318)
  t829 = extract<47:40>(v9318)
  t830 = extract<39:32>(v9318)
  t831 = extract<31:24>(v9318)
  t832 = extract<23:16>(v9318)
  t833 = extract<15:8>(v9318)
  t834 = extract<63:56>(v9433)
  t835 = extract<55:48>(v9433)
  t836 = extract<47:40>(v9433)
  t837 = extract<39:32>(v9433)
  t838 = extract<31:24>(v9433)
  t839 = extract<23:16>(v9433)
  t840 = extract<15:8>(v9433)
  t841 = concat(v9014, v9015, v9016, v9017, v9018, v9019, v9020, v9021, v9003, v9004, v9005, v9006, v9007, v9008, v9009, v9010)
  t842 = concat(v6832, v6833, v6834, v6835, v6836, v6837, v6838, v6839, v9090, v9091, v9092, v9093, v9094, v9095, v9096, v9097)
  t843 = concat(v6873, v6874, v6875, v6876, v6877, v6878, v6879, v6880, v6854, v6855, v6856, v6857, v6858, v6859, v6860, v6861)
  t844 = concat(v9123, v9124, v9125, v9126, v9127, v9128, v9129, v9130, v6903, v6904, v6905, v6906, v6907, v6908, v6909, v6910)
  t845 = concat(v9261, v9262, v9263, v9264, v9265, v9266, v9267, v9268, v7120, v7121, v7122, v7123, v7124, v7125, v7126, v7127)
  t846 = concat(v7161, v7162, v7163, v7164, v7165, v7166, v7167, v7168, v9296, v9297, v9298, v9299, v9300, v9301, v9302, v9303)
  t847 = concat(v7183, v7184, v7185, v7186, v7187, v7188, v7189, v7190, v7172, v7173, v7174, v7175, v7176, v7177, v7178, v7179)
  t848 = concat(v7224, v7225, v7226, v7227, v7228, v7229, v7230, v7231, v7213, v7214, v7215, v7216, v7217, v7218, v7219, v7220)
  t849 = concat(v7284, v7285, v7286, v7287, v7288, v7289, v7290, v7291, v7273, v7274, v7275, v7276, v7277, v7278, v7279, v7280)
  t850 = concat(v7333, v7334, v7335, v7336, v7337, v7338, v7339, v7340, v9327, v9328, v9329, v9330, v9331, v9332, v9333, v9334)
  t851 = extract<63:56>(v10584)
  t852 = extract<55:48>(v10584)
  t853 = extract<47:40>(v10584)
  t854 = extract<39:32>(v10584)
  t855 = extract<31:24>(v10584)
  t856 = extract<23:16>(v10584)
  t857 = extract<15:8>(v10584)
  t858 = extract<63:56>(v10605)
  t859 = extract<55:48>(v10605)
  t860 = extract<47:40>(v10605)
  t861 = extract<39:32>(v10605)
  t862 = extract<31:24>(v10605)
  t863 = extract<23:16>(v10605)
  t864 = extract<15:8>(v10605)
  t865 = extract<63:56>(v9526)
  t866 = extract<55:48>(v9526)
  t867 = extract<47:40>(v9526)
  t868 = extract<39:32>(v9526)
  t869 = extract<31:24>(v9526)
  t870 = extract<23:16>(v9526)
  t871 = extract<15:8>(v9526)
  t872 = (v10683 - v10685)
  t873 = ((v10689 == 1) ? 0x1 : 0x0)
  t874 = (v10683 - v10699)
  t875 = extract<63:56>(v10906)
  t876 = extract<55:48>(v10906)
  t877 = extract<47:40>(v10906)
  t878 = extract<39:32>(v10906)
  t879 = extract<31:24>(v10906)
  t880 = extract<23:16>(v10906)
  t881 = extract<15:8>(v10906)
  t882 = (v11090 - v11097)
  t883 = extract<63:56>(v11114)
  t884 = extract<55:48>(v11114)
  t885 = extract<47:40>(v11114)
  t886 = extract<39:32>(v11114)
  t887 = extract<31:24>(v11114)
  t888 = extract<23:16>(v11114)
  t889 = extract<15:8>(v11114)
  t890 = extract<63:56>(v11127)
  t891 = extract<55:48>(v11127)
  t892 = extract<47:40>(v11127)
  t893 = extract<39:32>(v11127)
  t894 = extract<31:24>(v11127)
  t895 = extract<23:16>(v11127)
  t896 = extract<15:8>(v11127)
  t897 = extract<63:56>(v11140)
  t898 = extract<55:48>(v11140)
  t899 = extract<47:40>(v11140)
  t900 = extract<39:32>(v11140)
  t901 = extract<31:24>(v11140)
  t902 = extract<23:16>(v11140)
  t903 = extract<15:8>(v11140)
  t904 = extract<63:56>(v11155)
  t905 = extract<55:48>(v11155)
  t906 = extract<47:40>(v11155)
  t907 = extract<39:32>(v11155)
  t908 = extract<31:24>(v11155)
  t909 = extract<23:16>(v11155)
  t910 = extract<15:8>(v11155)
  t911 = extract<63:56>(v11194)
  t912 = extract<55:48>(v11194)
  t913 = extract<47:40>(v11194)
  t914 = extract<39:32>(v11194)
  t915 = extract<31:24>(v11194)
  t916 = extract<23:16>(v11194)
  t917 = extract<15:8>(v11194)
  t918 = extract<63:56>(v11181)
  t919 = extract<55:48>(v11181)
  t920 = extract<47:40>(v11181)
  t921 = extract<39:32>(v11181)
  t922 = extract<31:24>(v11181)
  t923 = extract<23:16>(v11181)
  t924 = extract<15:8>(v11181)
  t925 = extract<63:56>(v11296)
  t926 = extract<55:48>(v11296)
  t927 = extract<47:40>(v11296)
  t928 = extract<39:32>(v11296)
  t929 = extract<31:24>(v11296)
  t930 = extract<23:16>(v11296)
  t931 = extract<15:8>(v11296)
  t932 = extract<63:56>(v11369)
  t933 = extract<55:48>(v11369)
  t934 = extract<47:40>(v11369)
  t935 = extract<39:32>(v11369)
  t936 = extract<31:24>(v11369)
  t937 = extract<23:16>(v11369)
  t938 = extract<15:8>(v11369)
  t939 = extract<63:56>(v11492)
  t940 = extract<55:48>(v11492)
  t941 = extract<47:40>(v11492)
  t942 = extract<39:32>(v11492)
  t943 = extract<31:24>(v11492)
  t944 = extract<23:16>(v11492)
  t945 = extract<15:8>(v11492)
  t946 = (extract<31:0>(v11220) & extract<31:0>(v11037))
  t947 = extract<63:56>(v11748)
  t948 = extract<55:48>(v11748)
  t949 = extract<47:40>(v11748)
  t950 = extract<39:32>(v11748)
  t951 = extract<31:24>(v11748)
  t952 = extract<23:16>(v11748)
  t953 = extract<15:8>(v11748)
  t954 = extract<31:0>(v11292)
  t955 = (v11767 & extract<31:0>(v10716))
  t956 = extract<63:56>(v11771)
  t957 = extract<55:48>(v11771)
  t958 = extract<47:40>(v11771)
  t959 = extract<39:32>(v11771)
  t960 = extract<31:24>(v11770)
  t961 = extract<23:16>(v11770)
  t962 = extract<15:8>(v11770)
  t963 = (v11827 - v11834)
  t964 = ((((~(v10710) & ~(v10714)) == 1) ? 0x1 : 0x0) & ((v11816 == 1) ? 0x1 : 0x0))
  t965 = zext<?>(v11893)
  t966 = (extract<31:0>(v11851) & v11894)
  t967 = extract<63:56>(v11292)
  t968 = extract<55:48>(v11292)
  t969 = extract<47:40>(v11292)
  t970 = extract<39:32>(v11292)
  t971 = extract<31:24>(v11292)
  t972 = extract<23:16>(v11292)
  t973 = extract<15:8>(v11292)
  t974 = (~(extract<7:0>(v11292)) | ((v10689 == 1) ? 0x1 : 0x0))
  t975 = zext<?>(v12043)
  t976 = (v12044 & 0x1)
  t977 = (extract<31:0>(v12140) & 0x16d27c)
  t978 = (v12155 - v12122)
  t979 = (extract<31:0>(v12177) | v12147)
  t980 = (v12122 - v12115)
  t981 = extract<63:56>(v11973)
  t982 = extract<55:48>(v11973)
  t983 = extract<47:40>(v11973)
  t984 = extract<39:32>(v11973)
  t985 = extract<31:24>(v11973)
  t986 = extract<23:16>(v11973)
  t987 = extract<15:8>(v11973)
  t988 = extract<63:56>(v12066)
  t989 = extract<55:48>(v12066)
  t990 = extract<47:40>(v12066)
  t991 = extract<39:32>(v12066)
  t992 = extract<31:24>(v12066)
  t993 = extract<23:16>(v12066)
  t994 = extract<15:8>(v12066)
  t995 = (extract<31:0>(v12131) + zext<?>(v12189))
  t996 = (v12221 - v12179)
  t997 = (v12230 + 0xff8b693e)
  t998 = extract<63:56>(v12276)
  t999 = extract<55:48>(v12276)
  t1000 = extract<47:40>(v12276)
  t1001 = extract<39:32>(v12276)
  t1002 = extract<31:24>(v12276)
  t1003 = extract<23:16>(v12276)
  t1004 = extract<15:8>(v12276)
  t1005 = extract<63:56>(v12309)
  t1006 = extract<55:48>(v12309)
  t1007 = extract<47:40>(v12309)
  t1008 = extract<39:32>(v12309)
  t1009 = extract<31:24>(v12309)
  t1010 = extract<23:16>(v12309)
  t1011 = extract<15:8>(v12309)
  t1012 = extract<63:56>(v12447)
  t1013 = extract<55:48>(v12447)
  t1014 = extract<47:40>(v12447)
  t1015 = extract<39:32>(v12447)
  t1016 = extract<31:24>(v12447)
  t1017 = extract<23:16>(v12447)
  t1018 = extract<15:8>(v12447)
  t1019 = extract<63:56>(v12513)
  t1020 = extract<55:48>(v12513)
  t1021 = extract<47:40>(v12513)
  t1022 = extract<39:32>(v12513)
  t1023 = extract<31:24>(v12513)
  t1024 = extract<23:16>(v12513)
  t1025 = extract<15:8>(v12513)
  t1026 = extract<63:56>(v12565)
  t1027 = extract<55:48>(v12565)
  t1028 = extract<47:40>(v12565)
  t1029 = extract<39:32>(v12565)
  t1030 = extract<31:24>(v12565)
  t1031 = extract<23:16>(v12565)
  t1032 = extract<15:8>(v12565)
  t1033 = extract<63:56>(v12628)
  t1034 = extract<55:48>(v12628)
  t1035 = extract<47:40>(v12628)
  t1036 = extract<39:32>(v12628)
  t1037 = extract<31:24>(v12628)
  t1038 = extract<23:16>(v12628)
  t1039 = extract<15:8>(v12628)
  t1040 = extract<63:56>(v12751)
  t1041 = extract<55:48>(v12751)
  t1042 = extract<47:40>(v12751)
  t1043 = extract<39:32>(v12751)
  t1044 = extract<31:24>(v12751)
  t1045 = extract<23:16>(v12751)
  t1046 = extract<15:8>(v12751)
  t1047 = extract<63:56>(v12759)
  t1048 = extract<55:48>(v12759)
  t1049 = extract<47:40>(v12759)
  t1050 = extract<39:32>(v12759)
  t1051 = extract<31:24>(v12759)
  t1052 = extract<23:16>(v12759)
  t1053 = extract<15:8>(v12759)
  t1054 = extract<63:56>(v12791)
  t1055 = extract<55:48>(v12791)
  t1056 = extract<47:40>(v12791)
  t1057 = extract<39:32>(v12791)
  t1058 = extract<31:24>(v12791)
  t1059 = extract<23:16>(v12791)
  t1060 = extract<15:8>(v12791)
  t1061 = extract<63:56>(v12789)
  t1062 = extract<55:48>(v12789)
  t1063 = extract<47:40>(v12789)
  t1064 = extract<39:32>(v12789)
  t1065 = extract<31:24>(v12789)
  t1066 = extract<23:16>(v12789)
  t1067 = extract<15:8>(v12789)
  t1068 = extract<7:0>(v12937)
  t1069 = (0x2 * extract<7:0>(v12937))
  t1070 = (0x3 * extract<7:0>(v12937))
  t1071 = (0x4 * extract<7:0>(v12937))
  t1072 = (0x5 * extract<7:0>(v12937))
  t1073 = (0x6 * extract<7:0>(v12937))
  t1074 = (0x7 * extract<7:0>(v12937))
  t1075 = (0x8 * extract<7:0>(v12937))
  t1076 = (0x9 * extract<7:0>(v12937))
  t1077 = (0xa * extract<7:0>(v12937))
  t1078 = (0xb * extract<7:0>(v12937))
  t1079 = (0xc * extract<7:0>(v12937))
  t1080 = (0xd * extract<7:0>(v12937))
  t1081 = (0xe * extract<7:0>(v12937))
  t1082 = (0xf * extract<7:0>(v12937))
  t1083 = (0x10 * extract<7:0>(v12937))
  t1084 = (0x11 * extract<7:0>(v12937))
  t1085 = (0x12 * extract<7:0>(v12937))
  t1086 = (0x13 * extract<7:0>(v12937))
  t1087 = (0x14 * extract<7:0>(v12937))
  t1088 = (0x15 * extract<7:0>(v12937))
  t1089 = (0x16 * extract<7:0>(v12937))
  t1090 = (0x17 * extract<7:0>(v12937))
  t1091 = (0x18 * extract<7:0>(v12937))
  t1092 = (0x19 * extract<7:0>(v12937))
  t1093 = (0x1a * extract<7:0>(v12937))
  t1094 = (0x1b * extract<7:0>(v12937))
  t1095 = (0x1c * extract<7:0>(v12937))
  t1096 = (0x1d * extract<7:0>(v12937))
  t1097 = (0x1e * extract<7:0>(v12937))
  t1098 = (0x1f * extract<7:0>(v12937))
  t1099 = (0x20 * extract<7:0>(v12937))
  t1100 = (0x21 * extract<7:0>(v12937))
  t1101 = (0x22 * extract<7:0>(v12937))
  t1102 = (0x23 * extract<7:0>(v12937))
  t1103 = (0x24 * extract<7:0>(v12937))
  t1104 = (0x25 * extract<7:0>(v12937))
  t1105 = (0x26 * extract<7:0>(v12937))
  t1106 = (0x27 * extract<7:0>(v12937))
  t1107 = (0x28 * extract<7:0>(v12937))
  t1108 = (0x29 * extract<7:0>(v12937))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1423848ad: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1406e492d: mov rbp, rsp
    rbp = v2770;

    // 0x1406e4937: mov r8, r12
    r8 = v2673;

    // 0x1406e493a: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1406e4942: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x1406e494e: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x1406e495a: mov rax, qword ptr [r12 + 0xf8]
    rax = v2053;

    // 0x1406e4962: mov r11, qword ptr [r12 + 0x198]
    r11 = v2731;

    // 0x1406e49c0: setb bl
    rbx = t1;

    // 0x1406e49c6: add rcx, rax
    rcx = t2;

    // 0x1406e49d0: mov rdx, r13
    rdx = v2933;

    // 0x1406e49d3: sub rdx, rcx
    rdx = t3;

    // 0x1406e49e0: add rdi, rdx
    rdi = t4;

    // 0x1406e49e3: mov edx, ebx
    rdx = t5;

    // 0x1406e49e5: or dl, r12b
    rdx = t6;

    // 0x1406e49eb: imul rdi, rdx
    rdi = v2947;

    // 0x1406e49ef: mov r9, r8
    r9 = v2792;

    // 0x1406e49f9: mov rdx, qword ptr [r8 + 0x50]
    rdx = v2054;

    // 0x1406e4a04: add rdi, rcx
    rdi = t7;

    // 0x1406e4a07: mov rcx, qword ptr [r8 + 0x88]
    rcx = v2058;

    // 0x1406e4a15: mov rcx, qword ptr [r8 + 0xa8]
    rcx = v2315;

    // 0x1406e4a1c: mov rdx, qword ptr [r8 + 0xc0]
    rdx = v2390;

    // 0x1406e4a27: mov r8, qword ptr [r8 + 0xf0]
    r8 = v2406;

    // 0x1406e4a2e: mov rdx, qword ptr [r9 + 0x158]
    rdx = v2059;

    // 0x1406e4a39: mov rdx, qword ptr [r9 + 0x170]
    rdx = v2049;

    // 0x1406e4a55: sub rax, r13
    rax = t8;

    // 0x1406e4a65: add rdx, rax
    rdx = t9;

    // 0x1406e4a72: add rdi, rdx
    rdi = t10;

    // 0x1406e4a75: imul rdi, r12
    rdi = v3101;

    // 0x1406e4a7d: mov r10, r8
    r10 = v3033;

    // 0x1406e4a8d: add rdx, rax
    rdx = t11;

    // 0x1406e4a9a: add rax, rdx
    rax = t12;

    // 0x1406e4a9d: imul rax, r12
    rax = v3141;

    // 0x1406e4ab3: mov r8, rdi
    r8 = v3153;

    // 0x1406e4ab6: mov r9, rdi
    r9 = v3153;

    // 0x1406e4acf: mov rax, r8
    rax = v3205;

    // 0x1406e4ad6: or rdx, rax
    rdx = v3159;

    // 0x1406e4ad9: mov rax, r9
    rax = v3168;

    // 0x1406e4ae7: sete bl
    rbx = t13;

    // 0x1406e4b08: add rsi, rdx
    rsi = v3280;

    // 0x1406e4b0b: mov rdx, rcx
    rdx = v3018;

    // 0x1406e4b66: mov rax, r10
    rax = v3120;

    // 0x1406e4b69: mov rbx, r10
    rbx = v3120;

    // 0x1406e4b6c: xor rbx, r11
    rbx = v3395;

    // 0x1406e4b73: mov rcx, rbx
    rcx = v3408;

    // 0x1406e4b7a: mov r10, rbx
    r10 = v3408;

    // 0x1406e4b91: mov r15, rax
    r15 = v3397;

    // 0x1406e4b94: xor r15, r14
    r15 = v3444;

    // 0x1406e4b9b: mov rcx, r15
    rcx = v3455;

    // 0x1406e4ba2: mov rbx, r15
    rbx = v3455;

    // 0x1406e4bc4: mov r14, rax
    r14 = v3397;

    // 0x1406e4bcb: xor r14, r11
    r14 = v3506;

    // 0x1406e4bd2: mov rcx, r14
    rcx = v3528;

    // 0x1406e4bd9: mov r15, r14
    r15 = v3528;

    // 0x1406e4c07: imul rsi, r12
    rsi = v3288;

    // 0x1406e4c0b: imul rdi, r12
    rdi = v3336;

    // 0x1406e4c12: or r11, rcx
    r11 = v3559;

    // 0x1406e4c23: xor rax, r11
    rax = v3617;

    // 0x1406e4c2a: mov rcx, rax
    rcx = v3626;

    // 0x1406e4c31: mov r15, rax
    r15 = v3626;

    // 0x1406e4c5d: mov rax, rcx
    rax = v3687;

    // 0x1406e4c74: imul r9, rax
    r9 = v3387;

    // 0x1406e4c85: mov r9, qword ptr [rbp - 0x18]
    r9 = v2835;

    // 0x1406e4ca2: imul rcx, qword ptr [rbp - 0x10]
    rcx = v3729;

    // 0x1406e4cbe: mov rsi, rax
    rsi = v3815;

    // 0x1406e4d00: imul rdx, r12
    rdx = v3853;

    // 0x1406e4d11: mov rdi, qword ptr [rbp - 0x58]
    rdi = v3035;

    // 0x1406e4d15: mov rax, rdi
    rax = v3904;

    // 0x1406e4d18: xor rax, rdx
    rax = t14;

    // 0x1406e4d1b: imul rax, rdx
    rax = t15;

    // 0x1406e4d1f: mov rcx, rax
    rcx = v3915;

    // 0x1406e4d22: shr rcx, 0x3c
    rcx = t16;

    // 0x1406e4d26: mov r8, rax
    r8 = v3915;

    // 0x1406e4d29: shr r8, 0x20
    r8 = t17;

    // 0x1406e4d2d: shr r8, cl
    r8 = t18;

    // 0x1406e4d30: xor r8, rax
    r8 = t19;

    // 0x1406e4d3d: mov r10, rdi
    r10 = v3904;

    // 0x1406e4d40: xor r10, r9
    r10 = t20;

    // 0x1406e4d43: imul r10, r9
    r10 = t21;

    // 0x1406e4d47: mov rcx, r10
    rcx = v3962;

    // 0x1406e4d4a: shr rcx, 0x3c
    rcx = t22;

    // 0x1406e4d4e: mov rax, r10
    rax = v3962;

    // 0x1406e4d51: shr rax, 0x20
    rax = t23;

    // 0x1406e4d55: shr rax, cl
    rax = t24;

    // 0x1406e4d58: imul r8, rdx
    r8 = t25;

    // 0x1406e4d5c: xor rax, r10
    rax = t26;

    // 0x1406e4d5f: imul rax, r9
    rax = t27;

    // 0x1406e4d63: xor r8, rax
    r8 = t28;

    // 0x1406e4d70: mov r10, rdi
    r10 = v3904;

    // 0x1406e4d73: xor r10, r9
    r10 = t29;

    // 0x1406e4d76: imul r10, r9
    r10 = t30;

    // 0x1406e4d7a: mov rcx, r10
    rcx = v4024;

    // 0x1406e4d7d: shr rcx, 0x3c
    rcx = t31;

    // 0x1406e4d81: mov r14, r10
    r14 = v4024;

    // 0x1406e4d84: shr r14, 0x20
    r14 = t32;

    // 0x1406e4d88: shr r14, cl
    r14 = t33;

    // 0x1406e4d95: add rdx, r8
    rdx = t34;

    // 0x1406e4d98: xor r14, r10
    r14 = t35;

    // 0x1406e4d9b: imul r14, r9
    r14 = t36;

    // 0x1406e4d9f: xor r14, rax
    r14 = t37;

    // 0x1406e4dac: xor r9, r14
    r9 = t38;

    // 0x1406e4db9: mov r10, rdi
    r10 = v3904;

    // 0x1406e4dbc: xor r10, r8
    r10 = t39;

    // 0x1406e4dbf: imul r10, r8
    r10 = t40;

    // 0x1406e4dc3: mov rcx, r10
    rcx = v4101;

    // 0x1406e4dc6: shr rcx, 0x3c
    rcx = t41;

    // 0x1406e4dca: mov r14, r10
    r14 = v4101;

    // 0x1406e4dcd: shr r14, 0x20
    r14 = t42;

    // 0x1406e4dd1: shr r14, cl
    r14 = t43;

    // 0x1406e4dd4: xor r14, r10
    r14 = t44;

    // 0x1406e4dd7: imul r14, r8
    r14 = t45;

    // 0x1406e4ddb: xor r14, rax
    r14 = t46;

    // 0x1406e4de8: xor rcx, r14
    rcx = t47;

    // 0x1406e4deb: imul rsi, r12
    rsi = v3823;

    // 0x1406e4df6: or rcx, r9
    rcx = t48;

    // 0x1406e4df9: sete r8b
    r8 = t49;

    // 0x1406e4e07: mov r10, rdi
    r10 = v3904;

    // 0x1406e4e0a: xor r10, r9
    r10 = t50;

    // 0x1406e4e0d: imul r10, r9
    r10 = t51;

    // 0x1406e4e11: mov rcx, r10
    rcx = v4199;

    // 0x1406e4e14: shr rcx, 0x3c
    rcx = t52;

    // 0x1406e4e18: mov r14, r10
    r14 = v4199;

    // 0x1406e4e1b: shr r14, 0x20
    r14 = t53;

    // 0x1406e4e1f: shr r14, cl
    r14 = t54;

    // 0x1406e4e22: xor r14, r10
    r14 = t55;

    // 0x1406e4e25: imul r14, r9
    r14 = t56;

    // 0x1406e4e29: xor r14, rax
    r14 = t57;

    // 0x1406e4e3b: sete cl
    rcx = t58;

    // 0x1406e4e3e: mov rsi, rcx
    rsi = v4263;

    // 0x1406e4e41: mov r13, qword ptr [rbp - 0x38]
    r13 = v3397;

    // 0x1406e4e53: mov r14, rax
    r14 = v4269;

    // 0x1406e4e56: xor r14, r10
    r14 = v4271;

    // 0x1406e4e5d: mov rcx, r14
    rcx = v4282;

    // 0x1406e4e64: mov r9, r14
    r9 = v4282;

    // 0x1406e4e6e: and esi, r8d
    rsi = t59;

    // 0x1406e4e86: mov r14, rax
    r14 = v4269;

    // 0x1406e4e89: xor r14, r10
    r14 = v4341;

    // 0x1406e4e90: mov rcx, r14
    rcx = v4352;

    // 0x1406e4e97: mov r8, r14
    r8 = v4352;

    // 0x1406e4ea8: imul rdx, rsi
    rdx = t60;

    // 0x1406e4ed2: mov r14, rax
    r14 = v4269;

    // 0x1406e4ed5: xor r14, r9
    r14 = v4432;

    // 0x1406e4edc: mov rcx, r14
    rcx = v4443;

    // 0x1406e4ee3: mov r15, r14
    r15 = v4443;

    // 0x1406e4f14: or rcx, r10
    rcx = v4412;

    // 0x1406e4f25: mov r14, rax
    r14 = v4269;

    // 0x1406e4f28: xor r14, r10
    r14 = v4535;

    // 0x1406e4f2f: mov rcx, r14
    rcx = v4546;

    // 0x1406e4f36: mov r15, r14
    r15 = v4546;

    // 0x1406e4f6f: mov rsi, rcx
    rsi = v4627;

    // 0x1406e4f80: xor rax, r9
    rax = v4647;

    // 0x1406e4f87: mov rcx, rax
    rcx = v4656;

    // 0x1406e4f8e: mov rdi, rax
    rdi = v4656;

    // 0x1406e4f95: shr rdi, cl
    rdi = v4671;

    // 0x1406e4fa9: mov rcx, rdi
    rcx = v4696;

    // 0x1406e4fac: sub rcx, rdx
    rcx = t61;

    // 0x1406e4fb9: add rdi, rcx
    rdi = t62;

    // 0x1406e4fbc: imul rdi, rsi
    rdi = v4726;

    // 0x1406e4fca: mov r9, r13
    r9 = v4267;

    // 0x1406e4fcd: xor r9, r8
    r9 = v4738;

    // 0x1406e4fd4: mov rcx, r9
    rcx = v4749;

    // 0x1406e4fdb: mov r10, r9
    r10 = v4749;

    // 0x1406e4fe5: add rdi, rdx
    rdi = t63;

    // 0x1406e4ff9: mov r9, r13
    r9 = v4267;

    // 0x1406e4ffc: xor r9, r8
    r9 = v4797;

    // 0x1406e5003: mov rcx, r9
    rcx = v4808;

    // 0x1406e500a: mov rdx, r9
    rdx = v4808;

    // 0x1406e501b: mov rax, qword ptr [rbp - 0x10]
    rax = v2896;

    // 0x1406e502e: sub r14, rdi
    r14 = t64;

    // 0x1406e5038: imul r14, rcx
    r14 = v4861;

    // 0x1406e505d: mov rsi, r13
    rsi = v4267;

    // 0x1406e5060: mov r15, r13
    r15 = v4267;

    // 0x1406e5063: xor r15, r10
    r15 = v4912;

    // 0x1406e506a: mov rcx, r15
    rcx = v4925;

    // 0x1406e5071: mov r13, r15
    r13 = v4925;

    // 0x1406e50a6: mov r12, rsi
    r12 = v4914;

    // 0x1406e50a9: xor r12, r10
    r12 = v4998;

    // 0x1406e50b0: mov rcx, r12
    rcx = v5009;

    // 0x1406e50b7: mov r13, r12
    r13 = v5009;

    // 0x1406e50c1: mov rax, qword ptr [rbp - 0x30]
    rax = v3786;

    // 0x1406e50c5: mov rcx, qword ptr [rbp - 0x28]
    rcx = v4157;

    // 0x1406e50f5: mov r9, rsi
    r9 = v4914;

    // 0x1406e50f8: mov r11, rsi
    r11 = v4914;

    // 0x1406e50fb: xor r11, rax
    r11 = v5090;

    // 0x1406e5102: mov rcx, r11
    rcx = v5103;

    // 0x1406e5109: mov rsi, r11
    rsi = v5103;

    // 0x1406e5127: sub rsi, rdi
    rsi = t65;

    // 0x1406e512a: sub rsi, r14
    rsi = t66;

    // 0x1406e5137: mov r11, r9
    r11 = v5092;

    // 0x1406e513a: xor r11, rdx
    r11 = v5191;

    // 0x1406e5141: mov rcx, r11
    rcx = v5202;

    // 0x1406e5148: mov r8, r11
    r8 = v5202;

    // 0x1406e515c: add r9, rsi
    r9 = t67;

    // 0x1406e515f: mov rax, qword ptr [rbp - 0x20]
    rax = v3687;

    // 0x1406e517c: mov rcx, r8
    rcx = v5272;

    // 0x1406e517f: sub rcx, rdi
    rcx = t68;

    // 0x1406e5182: sub rcx, r14
    rcx = t69;

    // 0x1406e5185: sub rcx, r9
    rcx = v5304;

    // 0x1406e5192: add r8, rcx
    r8 = t70;

    // 0x1406e5195: imul r8, rax
    r8 = v5322;

    // 0x1406e5199: lea rax, [r14 + r9]
    rax = v4882;

    // 0x1406e51a1: lea r11, [rax + rdi]
    r11 = t71;

    // 0x1406e51a5: add r11, r8
    r11 = t72;

    // 0x1406e51b2: mov r10, qword ptr [rbp - 0x40]
    r10 = v3769;

    // 0x1406e51b6: mov r15, r10
    r15 = v5359;

    // 0x1406e51b9: xor r15, rbx
    r15 = v5357;

    // 0x1406e51c0: mov rcx, r15
    rcx = v5370;

    // 0x1406e51c7: mov r13, r15
    r13 = v5370;

    // 0x1406e51db: sub rsi, r11
    rsi = t73;

    // 0x1406e51ef: mov r15, r10
    r15 = v5359;

    // 0x1406e51f2: xor r15, rbx
    r15 = v5420;

    // 0x1406e51f9: mov rcx, r15
    rcx = v5431;

    // 0x1406e5200: mov r11, r15
    r11 = v5431;

    // 0x1406e521e: mov r15, r10
    r15 = v5359;

    // 0x1406e5221: xor r15, rbx
    r15 = v5478;

    // 0x1406e5228: mov rcx, r15
    rcx = v5489;

    // 0x1406e522f: mov r12, r15
    r12 = v5489;

    // 0x1406e525d: mov rax, qword ptr [rbp - 0x18]
    rax = v2835;

    // 0x1406e526e: mov rax, qword ptr [rbp - 0x78]
    rax = v2877;

    // 0x1406e527d: imul rsi, rdx
    rsi = v5401;

    // 0x1406e5295: mov rdx, r10
    rdx = v5359;

    // 0x1406e5298: xor rdx, r11
    rdx = v5615;

    // 0x1406e529f: mov rcx, rdx
    rcx = v5626;

    // 0x1406e52a6: mov rax, rdx
    rax = v5626;

    // 0x1406e52df: xor r10, rax
    r10 = v5701;

    // 0x1406e52e6: mov rcx, r10
    rcx = v5710;

    // 0x1406e52ed: mov r12, r10
    r12 = v5710;

    // 0x1406e5301: sub r12, rdi
    r12 = t74;

    // 0x1406e5304: sub r12, r14
    r12 = t75;

    // 0x1406e5307: sub r12, r9
    r12 = v5765;

    // 0x1406e530a: sub r12, r8
    r12 = t76;

    // 0x1406e530d: sub r12, rsi
    r12 = t77;

    // 0x1406e531a: add rax, r12
    rax = t78;

    // 0x1406e531d: add rdi, qword ptr [rbp - 0x68]
    rdi = t79;

    // 0x1406e5321: add rdi, qword ptr [rbp - 0x10]
    rdi = t80;

    // 0x1406e5325: add rdi, r8
    rdi = t81;

    // 0x1406e5328: add rdi, rsi
    rdi = t82;

    // 0x1406e5335: add rcx, rdi
    rcx = t83;

    // 0x1406e533c: add rcx, rax
    rcx = v5841;

    // 0x1406e5343: mov r12, qword ptr [rbp - 0xb8]
    r12 = v2807;

    // 0x1406e534a: mov rdx, qword ptr [rbp - 0x38]
    rdx = v3397;

    // 0x1406e534e: sub r12, rdx
    r12 = v5872;

    // 0x1406e5366: imul rsi, qword ptr [rbp - 0x50]
    rsi = t84;

    // 0x1406e5375: add r14, rsi
    r14 = t85;

    // 0x1406e5378: imul r14, qword ptr [rbp - 0x48]
    r14 = v5910;

    // 0x1406e537d: sub rsi, r14
    rsi = t86;

    // 0x1406e538a: add r11, rsi
    r11 = t87;

    // 0x1406e538d: mov rdi, qword ptr [rbp - 0x80]
    rdi = v4869;

    // 0x1406e5391: imul r11, rdi
    r11 = v5932;

    // 0x1406e5395: sub rsi, r11
    rsi = t88;

    // 0x1406e53a2: add r9, rsi
    r9 = t89;

    // 0x1406e53a5: mov r10, qword ptr [rbp - 0x28]
    r10 = v5139;

    // 0x1406e53ad: or r10, qword ptr [rbp - 0x20]
    r10 = v5243;

    // 0x1406e53b1: or rbx, r10
    rbx = v5970;

    // 0x1406e53b4: mov r8, rbx
    r8 = v5977;

    // 0x1406e53b7: imul r8, r12
    r8 = v5876;

    // 0x1406e53bb: mov r13, qword ptr [rbp - 0xb0]
    r13 = v3756;

    // 0x1406e53c2: sub r13, rdx
    r13 = v5990;

    // 0x1406e53c5: sub r13, r8
    r13 = t90;

    // 0x1406e53c8: sub r12, r8
    r12 = t91;

    // 0x1406e53cb: add r8, rdx
    r8 = v5986;

    // 0x1406e53ce: mov rax, qword ptr [rbp - 0x70]
    rax = v5582;

    // 0x1406e53d2: imul r13, rax
    r13 = v6000;

    // 0x1406e53d6: add r8, r13
    r8 = t92;

    // 0x1406e53d9: sub r12, r13
    r12 = t93;

    // 0x1406e53e0: add r12, r8
    r12 = v6030;

    // 0x1406e53e3: mov rcx, qword ptr [rbp - 0x90]
    rcx = v2792;

    // 0x1406e53ea: mov r8, qword ptr [rbp - 0x10]
    r8 = v5853;

    // 0x1406e5403: mov r13, qword ptr [rbp - 0xe0]
    r13 = v2820;

    // 0x1406e540a: sub r13, r8
    r13 = t94;

    // 0x1406e5417: add r12, r13
    r12 = t95;

    // 0x1406e541a: mov r13, rbx
    r13 = v5977;

    // 0x1406e5420: or r13, r15
    r13 = v6115;

    // 0x1406e5423: imul r13, r12
    r13 = v6105;

    // 0x1406e5434: add r12, r13
    r12 = t96;

    // 0x1406e543b: or rdi, rax
    rdi = v5940;

    // 0x1406e543e: mov r13, rax
    r13 = v6024;

    // 0x1406e5441: or rdi, qword ptr [rbp - 0x88]
    rdi = v6162;

    // 0x1406e5448: or rdi, qword ptr [rbp - 0xa8]
    rdi = v6171;

    // 0x1406e544f: or rdi, qword ptr [rbp - 0xa0]
    rdi = v6178;

    // 0x1406e5459: or rdi, r15
    rdi = v6192;

    // 0x1406e5466: imul r10, rdi
    r10 = v6206;

    // 0x1406e5477: imul r12, qword ptr [rbp - 0xc8]
    r12 = v3005;

    // 0x1406e548c: mov r12, qword ptr [rbp - 0xc0]
    r12 = v3153;

    // 0x1406e5493: sub rdx, r12
    rdx = v5874;

    // 0x1406e549e: or r10, r15
    r10 = v5694;

    // 0x1406e54a5: add r10, r12
    r10 = v6246;

    // 0x1406e54b9: imul r10, rdi
    r10 = v6295;

    // 0x1406e54ca: imul r8, qword ptr [rbp - 0x58]
    r8 = v3035;

    // 0x1406e54d6: mov r8, qword ptr [rbp - 0xd8]
    r8 = v2984;

    // 0x1406e54dd: mov r10, qword ptr [rbp - 0xd0]
    r10 = v3048;

    // 0x1406e54e4: sub r10, r8
    r10 = t97;

    // 0x1406e54e7: imul rbx, r10
    rbx = v6330;

    // 0x1406e54eb: mov rax, qword ptr [rbp - 0x40]
    rax = v3769;

    // 0x1406e54ef: sub rax, r8
    rax = t98;

    // 0x1406e54f2: add r8, rbx
    r8 = t99;

    // 0x1406e54f5: sub rax, rbx
    rax = t100;

    // 0x1406e54f8: sub r10, rbx
    r10 = t101;

    // 0x1406e54fb: imul rax, r13
    rax = v6360;

    // 0x1406e54ff: add r8, rax
    r8 = t102;

    // 0x1406e5502: sub r10, rax
    r10 = t103;

    // 0x1406e5509: add r10, r8
    r10 = v6380;

    // 0x1406e5524: imul rax, qword ptr [rbp - 0x48]
    rax = v6421;

    // 0x1406e5529: mov rdx, qword ptr [rbp - 0x30]
    rdx = v5272;

    // 0x1406e554e: mov rdx, qword ptr [rbp - 0x20]
    rdx = v5243;

    // 0x1406e5552: imul r8, rdx
    r8 = v6445;

    // 0x1406e556a: imul rax, qword ptr [rbp - 0x50]
    rax = t104;

    // 0x1406e556f: sub rsi, r9
    rsi = v5946;

    // 0x1406e557c: add r8, rsi
    r8 = t105;

    // 0x1406e557f: imul r8, rdx
    r8 = v6512;

    // 0x1406e5583: sub rsi, r8
    rsi = t106;

    // 0x1406e5590: add r10, rsi
    r10 = t107;

    // 0x1406e5593: imul r10, r13
    r10 = v6534;

    // 0x1406e5597: sub rsi, r10
    rsi = t108;

    // 0x1406e55a4: add rbx, rsi
    rbx = t109;

    // 0x1406e55ab: add rax, qword ptr [rbp - 0x60]
    rax = t110;

    // 0x1406e55af: add rax, r14
    rax = t111;

    // 0x1406e55b2: add rax, r11
    rax = t112;

    // 0x1406e55b5: add rax, r9
    rax = v6584;

    // 0x1406e55b8: add rax, r8
    rax = t113;

    // 0x1406e55bb: add rax, r10
    rax = t114;

    // 0x1406e55be: add rax, rbx
    rax = v6608;

    // 0x1406e55cb: add rdx, rax
    rdx = t115;

    // 0x1406e55ce: add rdx, qword ptr [rbp - 0x10]
    rdx = t116;

    // 0x1406e55d2: mov r12, rcx
    r12 = v6058;

    // 0x1406e55dc: pop rbp
    rbp = v2057;

    // 0x14043e208: mov rsp, r12
    rsp = v6642;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6050;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6143;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v6222;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v2051;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6276;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v6311;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v6400;

    // 0x14038d0ae: pop rax
    rax = v6702;

    // 0x14038d0c9: pop rax
    rax = v6970;

    // 0x14038d18b: pop rbx
    rbx = v6720;

    // 0x14038d18c: pop rax
    rax = v7017;

    // 0x142a9f459: mov rax, qword ptr [r12]
    rax = v7366;

    // 0x1410fe94c: mov rbp, rsp
    rbp = v7459;

    // 0x1410fe953: mov rdi, qword ptr [r12 + 0xa8]
    rdi = v7004;

    // 0x1410fe95f: mov r10, r12
    r10 = v7362;

    // 0x1410fe962: mov r12, qword ptr [r12 + 0x170]
    r12 = v6726;

    // 0x1410fe96a: mov r8, qword ptr [r10 + 0x198]
    r8 = v7420;

    // 0x1410fe9c3: mov r11, r12
    r11 = v7496;

    // 0x1410fe9c6: xor r11, rdx
    r11 = t117;

    // 0x1410fe9c9: imul r11, rdx
    r11 = t118;

    // 0x1410fe9cd: mov rcx, r11
    rcx = v7581;

    // 0x1410fe9d0: shr rcx, 0x3c
    rcx = t119;

    // 0x1410fe9d4: mov r13, r11
    r13 = v7581;

    // 0x1410fe9d7: shr r13, 0x20
    r13 = t120;

    // 0x1410fe9db: shr r13, cl
    r13 = t121;

    // 0x1410fe9de: xor r13, r11
    r13 = t122;

    // 0x1410fe9eb: mov r14, r12
    r14 = v7496;

    // 0x1410fe9ee: xor r14, r11
    r14 = t123;

    // 0x1410fe9f1: imul r14, r11
    r14 = t124;

    // 0x1410fe9f5: mov rcx, r14
    rcx = v7628;

    // 0x1410fe9f8: shr rcx, 0x3c
    rcx = t125;

    // 0x1410fe9fc: mov rbx, r14
    rbx = v7628;

    // 0x1410fe9ff: shr rbx, 0x20
    rbx = t126;

    // 0x1410fea03: shr rbx, cl
    rbx = t127;

    // 0x1410fea06: imul r13, rdx
    r13 = t128;

    // 0x1410fea0a: xor rbx, r14
    rbx = t129;

    // 0x1410fea0d: imul rbx, r11
    rbx = t130;

    // 0x1410fea11: xor rbx, r13
    rbx = t131;

    // 0x1410fea1e: mov r14, r12
    r14 = v7496;

    // 0x1410fea21: xor r14, rdx
    r14 = t132;

    // 0x1410fea24: imul r14, rdx
    r14 = t133;

    // 0x1410fea28: mov rcx, r14
    rcx = v7690;

    // 0x1410fea2b: shr rcx, 0x3c
    rcx = t134;

    // 0x1410fea2f: mov r15, r14
    r15 = v7690;

    // 0x1410fea32: shr r15, 0x20
    r15 = t135;

    // 0x1410fea36: shr r15, cl
    r15 = t136;

    // 0x1410fea43: add rcx, rbx
    rcx = t137;

    // 0x1410fea4a: xor r15, r14
    r15 = t138;

    // 0x1410fea4d: imul r15, rdx
    r15 = t139;

    // 0x1410fea51: xor r15, r13
    r15 = t140;

    // 0x1410fea5e: xor rdx, r15
    rdx = t141;

    // 0x1410fea6b: mov r14, r12
    r14 = v7496;

    // 0x1410fea6e: xor r14, rbx
    r14 = t142;

    // 0x1410fea71: imul r14, rbx
    r14 = t143;

    // 0x1410fea75: mov rcx, r14
    rcx = v7778;

    // 0x1410fea78: shr rcx, 0x3c
    rcx = t144;

    // 0x1410fea7c: mov r15, r14
    r15 = v7778;

    // 0x1410fea7f: shr r15, 0x20
    r15 = t145;

    // 0x1410fea83: shr r15, cl
    r15 = t146;

    // 0x1410fea86: xor r15, r14
    r15 = t147;

    // 0x1410fea89: imul r15, rbx
    r15 = t148;

    // 0x1410fea8d: xor r15, r13
    r15 = t149;

    // 0x1410fea9a: xor rcx, r15
    rcx = t150;

    // 0x1410feaa3: or rcx, rdx
    rcx = t151;

    // 0x1410feaa6: sete bl
    rbx = t152;

    // 0x1410feab3: mov r14, r12
    r14 = v7496;

    // 0x1410feab6: xor r14, rdx
    r14 = t153;

    // 0x1410feab9: imul r14, rdx
    r14 = t154;

    // 0x1410feabd: mov rcx, r14
    rcx = v7865;

    // 0x1410feac0: shr rcx, 0x3c
    rcx = t155;

    // 0x1410feac4: mov r15, r14
    r15 = v7865;

    // 0x1410feac7: shr r15, 0x20
    r15 = t156;

    // 0x1410feacb: shr r15, cl
    r15 = t157;

    // 0x1410feace: xor r15, r14
    r15 = t158;

    // 0x1410fead1: imul r15, rdx
    r15 = t159;

    // 0x1410fead5: xor r15, r13
    r15 = t160;

    // 0x1410feae8: mov rcx, qword ptr [r10 + 8]
    rcx = v6670;

    // 0x1410feaf0: mov rcx, qword ptr [r10 + 0x30]
    rcx = v6676;

    // 0x1410feaf8: mov rdx, qword ptr [r10 + 0x88]
    rdx = v6690;

    // 0x1410feb03: mov r11, qword ptr [r10 + 0xc0]
    r11 = v7079;

    // 0x1410feb0a: mov rcx, qword ptr [r10 + 0xe8]
    rcx = v6700;

    // 0x1410feb15: mov rcx, qword ptr [r10 + 0xf0]
    rcx = v7095;

    // 0x1410feb20: mov rcx, qword ptr [r10 + 0x158]
    rcx = v6722;

    // 0x1410feb2b: mov r10, qword ptr [r10]
    r10 = v7399;

    // 0x1410feb3a: sete r9b
    r9 = t161;

    // 0x1410feb8a: mov r15, r8
    r15 = v7498;

    // 0x1410febaa: mov rcx, r11
    rcx = v7968;

    // 0x1410fec51: mov rax, qword ptr [rax + r10]
    rax = v8184;

    // 0x1410fec5d: mov rax, qword ptr [rcx + r10]
    rax = v8184;

    // 0x1410fec6d: and r9d, ebx
    r9 = t162;

    // 0x1410fec70: imul r9, qword ptr [rbp - 0x18]
    r9 = t163;

    // 0x1410fec7f: mov r8, r12
    r8 = v7496;

    // 0x1410fec82: xor r8, rax
    r8 = t164;

    // 0x1410fec85: imul r8, rax
    r8 = t165;

    // 0x1410fec89: mov rcx, r8
    rcx = v8387;

    // 0x1410fec8c: shr rcx, 0x3c
    rcx = t166;

    // 0x1410fec90: mov rdi, r8
    rdi = v8387;

    // 0x1410fec93: shr rdi, 0x20
    rdi = t167;

    // 0x1410fec97: shr rdi, cl
    rdi = t168;

    // 0x1410feca4: mov rbx, r12
    rbx = v7496;

    // 0x1410feca7: xor rbx, rdx
    rbx = t169;

    // 0x1410fecaa: imul rbx, rdx
    rbx = t170;

    // 0x1410fecae: mov rcx, rbx
    rcx = v8427;

    // 0x1410fecb1: shr rcx, 0x3c
    rcx = t171;

    // 0x1410fecb5: mov r11, rbx
    r11 = v8427;

    // 0x1410fecb8: shr r11, 0x20
    r11 = t172;

    // 0x1410fecbc: shr r11, cl
    r11 = t173;

    // 0x1410fecbf: xor rdi, r8
    rdi = t174;

    // 0x1410fecc2: imul rdi, rax
    rdi = t175;

    // 0x1410fecc6: xor r11, rbx
    r11 = t176;

    // 0x1410fecc9: imul r11, rdx
    r11 = t177;

    // 0x1410feccd: xor rdi, r11
    rdi = t178;

    // 0x1410fecda: xor rax, rdi
    rax = t179;

    // 0x1410fece7: mov rdi, r12
    rdi = v7496;

    // 0x1410fecea: xor rdi, rdx
    rdi = t180;

    // 0x1410feced: imul rdi, rdx
    rdi = t181;

    // 0x1410fecf1: mov rcx, rdi
    rcx = v8505;

    // 0x1410fecf4: shr rcx, 0x3c
    rcx = t182;

    // 0x1410fecf8: mov r8, rdi
    r8 = v8505;

    // 0x1410fecfb: shr r8, 0x20
    r8 = t183;

    // 0x1410fecff: shr r8, cl
    r8 = t184;

    // 0x1410fed02: xor r8, rdi
    r8 = t185;

    // 0x1410fed05: imul r8, rdx
    r8 = t186;

    // 0x1410fed09: xor r8, r11
    r8 = t187;

    // 0x1410fed16: xor rcx, r8
    rcx = t188;

    // 0x1410fed19: mov r10, qword ptr [rbp - 0x20]
    r10 = v8009;

    // 0x1410fed1d: add r10, r9
    r10 = t189;

    // 0x1410fed37: sub rbx, r9
    rbx = t190;

    // 0x1410fed3a: add rbx, 0x58b5
    rbx = t191;

    // 0x1410fed45: or rcx, rax
    rcx = t192;

    // 0x1410fed48: sete al
    rax = t193;

    // 0x1410fed4e: xor r13, r11
    r13 = t194;

    // 0x1410fed61: sete r8b
    r8 = t195;

    // 0x1410fed6f: mov rdi, r12
    rdi = v7496;

    // 0x1410fed72: xor rdi, rdx
    rdi = t196;

    // 0x1410fed75: imul rdi, rdx
    rdi = t197;

    // 0x1410fed79: mov rcx, rdi
    rcx = v8677;

    // 0x1410fed7c: shr rcx, 0x3c
    rcx = t198;

    // 0x1410fed80: mov r13, rdi
    r13 = v8677;

    // 0x1410fed83: shr r13, 0x20
    r13 = t199;

    // 0x1410fed87: shr r13, cl
    r13 = t200;

    // 0x1410fed91: xor r13, rdi
    r13 = t201;

    // 0x1410fed94: imul r13, rdx
    r13 = t202;

    // 0x1410fed98: xor r13, r11
    r13 = t203;

    // 0x1410fed9b: sub r13, r9
    r13 = t204;

    // 0x1410fed9e: mov rcx, r13
    rcx = v8733;

    // 0x1410feda1: sub rcx, rbx
    rcx = v8741;

    // 0x1410fedae: add rdx, rcx
    rdx = t205;

    // 0x1410fedb1: add rbx, r10
    rbx = v8563;

    // 0x1410fedbe: add r14, rbx
    r14 = t206;

    // 0x1410fedc5: add r14, rdx
    r14 = v8771;

    // 0x1410fedd5: mov rdx, qword ptr [rbp - 0x10]
    rdx = v8319;

    // 0x1410fede4: mov r15, qword ptr [rbp - 0x30]
    r15 = v7929;

    // 0x1410fede8: mov r11, r15
    r11 = v8839;

    // 0x1410fedeb: sub r11, rdx
    r11 = t207;

    // 0x1410fedf4: or rcx, r8
    rcx = v8853;

    // 0x1410fedf7: imul r11, rcx
    r11 = v8843;

    // 0x1410fedfb: add r11, rdx
    r11 = t208;

    // 0x1410fee08: mov rdx, r12
    rdx = v7496;

    // 0x1410fee0b: and rdx, rbx
    rdx = t209;

    // 0x1410fee0e: add rdx, rdx
    rdx = t210;

    // 0x1410fee11: add rbx, r12
    rbx = t211;

    // 0x1410fee14: mov r9, rbx
    r9 = v8898;

    // 0x1410fee17: sub rbx, rdx
    rbx = t212;

    // 0x1410fee24: mov rsi, r12
    rsi = v7496;

    // 0x1410fee27: and rsi, rdi
    rsi = t213;

    // 0x1410fee2a: and r9, rdi
    r9 = t214;

    // 0x1410fee2d: mov rdx, r12
    rdx = v7496;

    // 0x1410fee30: shr rdx, 0x28
    rdx = t215;

    // 0x1410fee34: mov r10, r12
    r10 = v7496;

    // 0x1410fee37: shr r10, 0x27
    r10 = t216;

    // 0x1410fee3b: and r10d, 0x16d27c
    r10 = t217;

    // 0x1410fee42: and rbx, rdi
    rbx = t218;

    // 0x1410fee4a: seta al
    rax = t219;

    // 0x1410fee4d: or eax, r10d
    rax = t220;

    // 0x1410fee53: mov rsi, qword ptr [rbp - 0x40]
    rsi = v7494;

    // 0x1410fee5e: mov r11, rsi
    r11 = v9000;

    // 0x1410fee61: adc edx, 0
    rdx = t221;

    // 0x1410fee64: sub edx, eax
    rdx = t222;

    // 0x1410fee66: add edx, 0xff8b693e
    rdx = t223;

    // 0x1410fee6c: shl rdx, 0x28
    rdx = t224;

    // 0x1410fee70: or rdx, rbx
    rdx = t225;

    // 0x1410fee73: mov rax, qword ptr [rbp - 0x58]
    rax = v7942;

    // 0x1410fee77: sub rax, rdx
    rax = t226;

    // 0x1410fee7a: imul rax, rcx
    rax = v9069;

    // 0x1410fee7e: add rax, rdx
    rax = t227;

    // 0x1410fee85: mov rdx, qword ptr [rbp - 0x50]
    rdx = v7955;

    // 0x1410fee89: sub rdx, r15
    rdx = t228;

    // 0x1410fee8c: imul rdx, rcx
    rdx = v9102;

    // 0x1410fee90: add rdx, r15
    rdx = t229;

    // 0x1410fee9a: mov r10, qword ptr [rbp - 0x10]
    r10 = v8319;

    // 0x1410fee9e: mov rax, r10
    rax = v9133;

    // 0x1410feeb2: mov rbx, r10
    rbx = v9133;

    // 0x1410feec5: mov rax, rbx
    rax = v9157;

    // 0x1410feedb: mov rax, qword ptr [rbp - 0x60]
    rax = v7970;

    // 0x1410feedf: sub rax, r10
    rax = t230;

    // 0x1410feee2: imul rax, rcx
    rax = v9240;

    // 0x1410feee6: add rax, r10
    rax = t231;

    // 0x1410feef0: mov rax, qword ptr [rbp - 0x68]
    rax = v7983;

    // 0x1410feef4: mov rdx, qword ptr [rbp - 0x38]
    rdx = v8336;

    // 0x1410feefb: imul rax, rcx
    rax = v9275;

    // 0x1410fef09: sub r12, rdx
    r12 = t232;

    // 0x1410fef0c: imul r12, rcx
    r12 = v9306;

    // 0x1410fef10: add r12, rdx
    r12 = t233;

    // 0x1410fef46: add rdx, rcx
    rdx = v9358;

    // 0x1410fef50: mov rdx, qword ptr [rbp - 0x48]
    rdx = v7968;

    // 0x1410fef54: sub r13, rdx
    r13 = t234;

    // 0x1410fef61: add rax, r13
    rax = t235;

    // 0x1410fef64: mov rsi, qword ptr [rbp - 0x20]
    rsi = v8563;

    // 0x1410fef68: add rsi, rdx
    rsi = t236;

    // 0x1410fef75: add rcx, rsi
    rcx = t237;

    // 0x1410fef7c: add rcx, rax
    rcx = v9421;

    // 0x1410fef90: mov rcx, qword ptr [rbp - 0x18]
    rcx = v8584;

    // 0x1410fefa6: mov rsi, rcx
    rsi = v9462;

    // 0x1410fefb3: add rcx, rsi
    rcx = v9468;

    // 0x1410fefba: add rax, rdx
    rax = v9389;

    // 0x1410fefbd: add rax, rcx
    rax = v9482;

    // 0x1410fefcd: add rcx, r14
    rcx = t238;

    // 0x1410fefd0: mov r12, r11
    r12 = v9024;

    // 0x1410fefd7: pop rbp
    rbp = v6712;

    // 0x14038d51d: mov rax, qword ptr [r12 + 0x198]
    rax = v9370;

    // 0x14038d525: mov rbx, qword ptr [r12 + 0x1a0]
    rbx = v9433;

    // 0x14038d534: mov rsp, r12
    rsp = v9516;

    // 0x14038d559: movups xmm0, xmmword ptr [r12 + rdi]
    zmm0 = t239;
    zmm0 = t240;
    zmm0 = t241;
    zmm0 = t242;
    zmm0 = t243;
    zmm0 = t244;
    zmm0 = t245;
    zmm0 = t246;
    zmm0 = t247;
    zmm0 = t248;

    // 0x14038d56b: mov r12, rsp
    r12 = v9548;

    // 0x14119b013: mov rax, qword ptr [r12]
    rax = v8783;

    // 0x14119b021: add rcx, rax
    rcx = t249;

    // 0x14119b032: add rdx, rax
    rdx = t250;

    // 0x14119b03d: add rcx, qword ptr [r12 + 0xc0]
    rcx = t251;

    // 0x14119b04f: add rax, rcx
    rax = t252;

    // 0x1410fe94c: mov rbp, rsp
    rbp = v10644;

    // 0x1410fe95f: mov r10, r12
    r10 = v10561;

    // 0x1410fe962: mov r12, qword ptr [r12 + 0x170]
    r12 = v9318;

    // 0x1410fe96a: mov r8, qword ptr [r10 + 0x198]
    r8 = v10605;

    // 0x1410fe991: seta sil
    rsi = t253;

    // 0x1410fe9a6: xor rcx, r8
    rcx = t254;

    // 0x1410fe9a9: add rcx, rdi
    rcx = t255;

    // 0x1410fe9b6: add rax, rcx
    rax = t256;

    // 0x1410fe9c3: mov r11, r12
    r11 = v10681;

    // 0x1410fe9c6: xor r11, rdx
    r11 = t257;

    // 0x1410fe9c9: imul r11, rdx
    r11 = t258;

    // 0x1410fe9cd: mov rcx, r11
    rcx = v10766;

    // 0x1410fe9d0: shr rcx, 0x3c
    rcx = t259;

    // 0x1410fe9d4: mov r13, r11
    r13 = v10766;

    // 0x1410fe9d7: shr r13, 0x20
    r13 = t260;

    // 0x1410fe9db: shr r13, cl
    r13 = t261;

    // 0x1410fe9de: xor r13, r11
    r13 = t262;

    // 0x1410fe9eb: mov r14, r12
    r14 = v10681;

    // 0x1410fe9ee: xor r14, r11
    r14 = t263;

    // 0x1410fe9f1: imul r14, r11
    r14 = t264;

    // 0x1410fe9f5: mov rcx, r14
    rcx = v10813;

    // 0x1410fe9f8: shr rcx, 0x3c
    rcx = t265;

    // 0x1410fe9fc: mov rbx, r14
    rbx = v10813;

    // 0x1410fe9ff: shr rbx, 0x20
    rbx = t266;

    // 0x1410fea03: shr rbx, cl
    rbx = t267;

    // 0x1410fea06: imul r13, rdx
    r13 = t268;

    // 0x1410fea0a: xor rbx, r14
    rbx = t269;

    // 0x1410fea0d: imul rbx, r11
    rbx = t270;

    // 0x1410fea11: xor rbx, r13
    rbx = t271;

    // 0x1410fea1e: mov r14, r12
    r14 = v10681;

    // 0x1410fea21: xor r14, rdx
    r14 = t272;

    // 0x1410fea24: imul r14, rdx
    r14 = t273;

    // 0x1410fea28: mov rcx, r14
    rcx = v10875;

    // 0x1410fea2b: shr rcx, 0x3c
    rcx = t274;

    // 0x1410fea2f: mov r15, r14
    r15 = v10875;

    // 0x1410fea32: shr r15, 0x20
    r15 = t275;

    // 0x1410fea36: shr r15, cl
    r15 = t276;

    // 0x1410fea43: add rcx, rbx
    rcx = t277;

    // 0x1410fea4a: xor r15, r14
    r15 = t278;

    // 0x1410fea4d: imul r15, rdx
    r15 = t279;

    // 0x1410fea51: xor r15, r13
    r15 = t280;

    // 0x1410fea5e: xor rdx, r15
    rdx = t281;

    // 0x1410fea6b: mov r14, r12
    r14 = v10681;

    // 0x1410fea6e: xor r14, rbx
    r14 = t282;

    // 0x1410fea71: imul r14, rbx
    r14 = t283;

    // 0x1410fea75: mov rcx, r14
    rcx = v10963;

    // 0x1410fea78: shr rcx, 0x3c
    rcx = t284;

    // 0x1410fea7c: mov r15, r14
    r15 = v10963;

    // 0x1410fea7f: shr r15, 0x20
    r15 = t285;

    // 0x1410fea83: shr r15, cl
    r15 = t286;

    // 0x1410fea86: xor r15, r14
    r15 = t287;

    // 0x1410fea89: imul r15, rbx
    r15 = t288;

    // 0x1410fea8d: xor r15, r13
    r15 = t289;

    // 0x1410fea9a: xor rcx, r15
    rcx = t290;

    // 0x1410fea9d: imul rax, rsi
    rax = t291;

    // 0x1410feaa3: or rcx, rdx
    rcx = t292;

    // 0x1410feaa6: sete bl
    rbx = t293;

    // 0x1410feab3: mov r14, r12
    r14 = v10681;

    // 0x1410feab6: xor r14, rdx
    r14 = t294;

    // 0x1410feab9: imul r14, rdx
    r14 = t295;

    // 0x1410feabd: mov rcx, r14
    rcx = v11050;

    // 0x1410feac0: shr rcx, 0x3c
    rcx = t296;

    // 0x1410feac4: mov r15, r14
    r15 = v11050;

    // 0x1410feac7: shr r15, 0x20
    r15 = t297;

    // 0x1410feacb: shr r15, cl
    r15 = t298;

    // 0x1410feace: xor r15, r14
    r15 = t299;

    // 0x1410fead1: imul r15, rdx
    r15 = t300;

    // 0x1410fead5: xor r15, r13
    r15 = t301;

    // 0x1410feae8: mov rcx, qword ptr [r10 + 8]
    rcx = v8871;

    // 0x1410feaf0: mov rcx, qword ptr [r10 + 0x30]
    rcx = v9081;

    // 0x1410feaf8: mov rdx, qword ptr [r10 + 0x88]
    rdx = v9114;

    // 0x1410feb0a: mov rcx, qword ptr [r10 + 0xe8]
    rcx = v9252;

    // 0x1410feb20: mov rcx, qword ptr [r10 + 0x158]
    rcx = v6722;

    // 0x1410feb2b: mov r10, qword ptr [r10]
    r10 = v10584;

    // 0x1410feb3a: sete r9b
    r9 = t302;

    // 0x1410feb48: xor rax, r8
    rax = t303;

    // 0x1410feb4b: add rax, rdi
    rax = t304;

    // 0x1410feb58: add r14, rax
    r14 = t305;

    // 0x1410feb5b: imul r14, rsi
    r14 = t306;

    // 0x1410feb6d: xor rcx, r8
    rcx = t307;

    // 0x1410feb7a: add rdx, rcx
    rdx = t308;

    // 0x1410feb87: xor rcx, r8
    rcx = t309;

    // 0x1410feb8a: mov r15, r8
    r15 = v10683;

    // 0x1410feb97: add r14, rcx
    r14 = t310;

    // 0x1410feb9a: lea rcx, [rdx + rdi]
    rcx = t311;

    // 0x1410feb9e: imul rcx, rsi
    rcx = t312;

    // 0x1410febaa: mov rcx, r11
    rcx = v11153;

    // 0x1410febba: xor r14, r8
    r14 = t313;

    // 0x1410febbd: add r14, rcx
    r14 = t314;

    // 0x1410febca: add rax, r14
    rax = t315;

    // 0x1410febcd: add rdx, qword ptr [rbp - 0x10]
    rdx = t316;

    // 0x1410febd1: imul rax, rsi
    rax = t317;

    // 0x1410febe3: xor rdx, r8
    rdx = t318;

    // 0x1410febe6: add rdx, rcx
    rdx = t319;

    // 0x1410febf3: add rax, rdx
    rax = t320;

    // 0x1410fec00: xor rdx, r8
    rdx = t321;

    // 0x1410fec03: add rdx, rcx
    rdx = t322;

    // 0x1410fec10: add rcx, rdx
    rcx = t323;

    // 0x1410fec1d: xor rdx, r8
    rdx = t324;

    // 0x1410fec20: add rdx, rdi
    rdx = t325;

    // 0x1410fec2d: add rdi, rdx
    rdi = t326;

    // 0x1410fec3a: xor rdx, r8
    rdx = t327;

    // 0x1410fec4a: add r8, rdx
    r8 = t328;

    // 0x1410fec4d: imul rax, rsi
    rax = t329;

    // 0x1410fec59: imul rcx, rsi
    rcx = t330;

    // 0x1410fec65: imul rdi, rsi
    rdi = t331;

    // 0x1410fec6d: and r9d, ebx
    r9 = t332;

    // 0x1410fec70: imul r9, qword ptr [rbp - 0x18]
    r9 = t333;

    // 0x1410fec7f: mov r8, r12
    r8 = v10681;

    // 0x1410fec82: xor r8, rax
    r8 = t334;

    // 0x1410fec85: imul r8, rax
    r8 = t335;

    // 0x1410fec89: mov rcx, r8
    rcx = v11572;

    // 0x1410fec8c: shr rcx, 0x3c
    rcx = t336;

    // 0x1410fec90: mov rdi, r8
    rdi = v11572;

    // 0x1410fec93: shr rdi, 0x20
    rdi = t337;

    // 0x1410fec97: shr rdi, cl
    rdi = t338;

    // 0x1410feca4: mov rbx, r12
    rbx = v10681;

    // 0x1410feca7: xor rbx, rdx
    rbx = t339;

    // 0x1410fecaa: imul rbx, rdx
    rbx = t340;

    // 0x1410fecae: mov rcx, rbx
    rcx = v11612;

    // 0x1410fecb1: shr rcx, 0x3c
    rcx = t341;

    // 0x1410fecb5: mov r11, rbx
    r11 = v11612;

    // 0x1410fecb8: shr r11, 0x20
    r11 = t342;

    // 0x1410fecbc: shr r11, cl
    r11 = t343;

    // 0x1410fecbf: xor rdi, r8
    rdi = t344;

    // 0x1410fecc2: imul rdi, rax
    rdi = t345;

    // 0x1410fecc6: xor r11, rbx
    r11 = t346;

    // 0x1410fecc9: imul r11, rdx
    r11 = t347;

    // 0x1410feccd: xor rdi, r11
    rdi = t348;

    // 0x1410fecda: xor rax, rdi
    rax = t349;

    // 0x1410fece7: mov rdi, r12
    rdi = v10681;

    // 0x1410fecea: xor rdi, rdx
    rdi = t350;

    // 0x1410feced: imul rdi, rdx
    rdi = t351;

    // 0x1410fecf1: mov rcx, rdi
    rcx = v11690;

    // 0x1410fecf4: shr rcx, 0x3c
    rcx = t352;

    // 0x1410fecf8: mov r8, rdi
    r8 = v11690;

    // 0x1410fecfb: shr r8, 0x20
    r8 = t353;

    // 0x1410fecff: shr r8, cl
    r8 = t354;

    // 0x1410fed02: xor r8, rdi
    r8 = t355;

    // 0x1410fed05: imul r8, rdx
    r8 = t356;

    // 0x1410fed09: xor r8, r11
    r8 = t357;

    // 0x1410fed16: xor rcx, r8
    rcx = t358;

    // 0x1410fed19: mov r10, qword ptr [rbp - 0x20]
    r10 = v11194;

    // 0x1410fed1d: add r10, r9
    r10 = t359;

    // 0x1410fed24: mov edx, r15d
    rdx = t360;

    // 0x1410fed27: and edx, esi
    rdx = t361;

    // 0x1410fed37: sub rbx, r9
    rbx = t362;

    // 0x1410fed3a: add rbx, 0x58b5
    rbx = t363;

    // 0x1410fed41: imul rbx, rdx
    rbx = t364;

    // 0x1410fed45: or rcx, rax
    rcx = t365;

    // 0x1410fed48: sete al
    rax = t366;

    // 0x1410fed4b: and sil, al
    rsi = t367;

    // 0x1410fed4e: xor r13, r11
    r13 = t368;

    // 0x1410fed61: sete r8b
    r8 = t369;

    // 0x1410fed6f: mov rdi, r12
    rdi = v10681;

    // 0x1410fed72: xor rdi, rdx
    rdi = t370;

    // 0x1410fed75: imul rdi, rdx
    rdi = t371;

    // 0x1410fed79: mov rcx, rdi
    rcx = v11864;

    // 0x1410fed7c: shr rcx, 0x3c
    rcx = t372;

    // 0x1410fed80: mov r13, rdi
    r13 = v11864;

    // 0x1410fed83: shr r13, 0x20
    r13 = t373;

    // 0x1410fed87: shr r13, cl
    r13 = t374;

    // 0x1410fed8a: movzx ecx, sil
    rcx = t375;

    // 0x1410fed8e: and r8d, ecx
    r8 = t376;

    // 0x1410fed91: xor r13, rdi
    r13 = t377;

    // 0x1410fed94: imul r13, rdx
    r13 = t378;

    // 0x1410fed98: xor r13, r11
    r13 = t379;

    // 0x1410fed9b: sub r13, r9
    r13 = t380;

    // 0x1410fed9e: mov rcx, r13
    rcx = v11923;

    // 0x1410feda1: sub rcx, rbx
    rcx = t381;

    // 0x1410fedae: add rdx, rcx
    rdx = t382;

    // 0x1410fedb1: add rbx, r10
    rbx = t383;

    // 0x1410fedbe: add r14, rbx
    r14 = t384;

    // 0x1410fedc1: imul rdx, r8
    rdx = t385;

    // 0x1410fedc5: add r14, rdx
    r14 = t386;

    // 0x1410fedcc: mov ecx, r15d
    rcx = t387;

    // 0x1410fedcf: xor cl, 0x40
    rcx = t388;

    // 0x1410fedd2: add cl, 0x43
    rcx = t389;

    // 0x1410fedd5: mov rdx, qword ptr [rbp - 0x10]
    rdx = v11504;

    // 0x1410feddc: mov ecx, r15d
    rcx = t390;

    // 0x1410feddf: not cl
    rcx = t391;

    // 0x1410fede1: or cl, byte ptr [rbp - 1]
    rcx = t392;

    // 0x1410fede4: mov r15, qword ptr [rbp - 0x30]
    r15 = v11114;

    // 0x1410fede8: mov r11, r15
    r11 = v12031;

    // 0x1410fedeb: sub r11, rdx
    r11 = v12033;

    // 0x1410fedee: movzx ecx, cl
    rcx = t393;

    // 0x1410fedf1: and ecx, 1
    rcx = t394;

    // 0x1410fedf4: or rcx, r8
    rcx = t395;

    // 0x1410fedf7: imul r11, rcx
    r11 = t396;

    // 0x1410fedfb: add r11, rdx
    r11 = v12062;

    // 0x1410fee08: mov rdx, r12
    rdx = v10681;

    // 0x1410fee0b: and rdx, rbx
    rdx = t397;

    // 0x1410fee0e: add rdx, rdx
    rdx = t398;

    // 0x1410fee11: add rbx, r12
    rbx = t399;

    // 0x1410fee14: mov r9, rbx
    r9 = v12093;

    // 0x1410fee17: sub rbx, rdx
    rbx = t400;

    // 0x1410fee24: mov rsi, r12
    rsi = v10681;

    // 0x1410fee27: and rsi, rdi
    rsi = t401;

    // 0x1410fee2a: and r9, rdi
    r9 = t402;

    // 0x1410fee2d: mov rdx, r12
    rdx = v10681;

    // 0x1410fee30: shr rdx, 0x28
    rdx = t403;

    // 0x1410fee34: mov r10, r12
    r10 = v10681;

    // 0x1410fee37: shr r10, 0x27
    r10 = t404;

    // 0x1410fee3b: and r10d, 0x16d27c
    r10 = t405;

    // 0x1410fee42: and rbx, rdi
    rbx = t406;

    // 0x1410fee4a: seta al
    rax = t407;

    // 0x1410fee4d: or eax, r10d
    rax = t408;

    // 0x1410fee53: mov rsi, qword ptr [rbp - 0x40]
    rsi = v10679;

    // 0x1410fee5e: mov r11, rsi
    r11 = v12195;

    // 0x1410fee61: adc edx, 0
    rdx = t409;

    // 0x1410fee64: sub edx, eax
    rdx = t410;

    // 0x1410fee66: add edx, 0xff8b693e
    rdx = t411;

    // 0x1410fee6c: shl rdx, 0x28
    rdx = t412;

    // 0x1410fee70: or rdx, rbx
    rdx = t413;

    // 0x1410fee73: mov rax, qword ptr [rbp - 0x58]
    rax = v11127;

    // 0x1410fee77: sub rax, rdx
    rax = t414;

    // 0x1410fee7a: imul rax, rcx
    rax = t415;

    // 0x1410fee7e: add rax, rdx
    rax = t416;

    // 0x1410fee85: mov rdx, qword ptr [rbp - 0x50]
    rdx = v11140;

    // 0x1410fee89: sub rdx, r15
    rdx = t417;

    // 0x1410fee8c: imul rdx, rcx
    rdx = t418;

    // 0x1410fee90: add rdx, r15
    rdx = t419;

    // 0x1410fee9a: mov r10, qword ptr [rbp - 0x10]
    r10 = v11504;

    // 0x1410fee9e: mov rax, r10
    rax = v12328;

    // 0x1410feeb2: mov rbx, r10
    rbx = v12328;

    // 0x1410feeb5: and r9, rdi
    r9 = v12111;

    // 0x1410feec5: mov rax, rbx
    rax = v12352;

    // 0x1410feed8: or r10, rax
    r10 = v12388;

    // 0x1410feedb: mov rax, qword ptr [rbp - 0x60]
    rax = v11155;

    // 0x1410feedf: sub rax, r10
    rax = v12433;

    // 0x1410feee2: imul rax, rcx
    rax = t420;

    // 0x1410feee6: add rax, r10
    rax = v12443;

    // 0x1410feef0: mov rax, qword ptr [rbp - 0x68]
    rax = v11168;

    // 0x1410feef4: mov rdx, qword ptr [rbp - 0x38]
    rdx = v11521;

    // 0x1410feef8: sub rax, rdx
    rax = v12466;

    // 0x1410feeff: add rax, rdx
    rax = v12468;

    // 0x1410fef09: sub r12, rdx
    r12 = v10681;

    // 0x1410fef0c: imul r12, rcx
    r12 = t421;

    // 0x1410fef10: add r12, rdx
    r12 = v12509;

    // 0x1410fef24: xor rax, qword ptr [rbp - 0x28]
    rax = t422;

    // 0x1410fef32: sub rcx, rax
    rcx = t423;

    // 0x1410fef3f: add rdx, rax
    rdx = t424;

    // 0x1410fef42: imul rcx, r8
    rcx = t425;

    // 0x1410fef46: add rdx, rcx
    rdx = t426;

    // 0x1410fef50: mov rdx, qword ptr [rbp - 0x48]
    rdx = v11153;

    // 0x1410fef54: sub r13, rdx
    r13 = t427;

    // 0x1410fef61: add rax, r13
    rax = t428;

    // 0x1410fef64: mov rsi, qword ptr [rbp - 0x20]
    rsi = v11748;

    // 0x1410fef68: add rsi, rdx
    rsi = t429;

    // 0x1410fef75: add rcx, rsi
    rcx = t430;

    // 0x1410fef78: imul rax, r8
    rax = t431;

    // 0x1410fef7c: add rcx, rax
    rcx = t432;

    // 0x1410fef90: mov rcx, qword ptr [rbp - 0x18]
    rcx = v11771;

    // 0x1410fef94: imul rax, rcx
    rax = t433;

    // 0x1410fefa2: imul rcx, rsi
    rcx = t434;

    // 0x1410fefa6: mov rsi, rcx
    rsi = v12657;

    // 0x1410fefb3: add rcx, rsi
    rcx = t435;

    // 0x1410fefb6: imul rcx, r8
    rcx = t436;

    // 0x1410fefba: add rax, rdx
    rax = t437;

    // 0x1410fefbd: add rax, rcx
    rax = t438;

    // 0x1410fefca: add rcx, rax
    rcx = t439;

    // 0x1410fefcd: add rcx, r14
    rcx = t440;

    // 0x1410fefd0: mov r12, r11
    r12 = v12219;

    // 0x1410fefd7: pop rbp
    rbp = v9526;

    // 0x140392dd2: mov rsp, r12
    rsp = v12711;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v12066;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v12276;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v6682;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v12309;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v12447;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v12482;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v6704;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v6706;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v6712;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v7092;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v6722;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v12513;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v12745;

    // 0x14014ff7b: mov rax, rcx
    rax = v12739;

    // 0x14014ff88: mov r10, rsi
    r10 = v12873;

    // 0x14014ff8b: imul r10, r8
    r10 = t441;

    // 0x14014ff8f: mov rbx, r10
    rbx = v12881;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t442;

    // 0x14014ff96: mov rcx, r10
    rcx = v12881;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t443;

    // 0x14014ff9d: shr rbx, cl
    rbx = t444;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v12795;

    // 0x14014ffa3: xor rbx, r10
    rbx = t445;

    // 0x14014ffa6: imul rbx, r8
    rbx = t446;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t447;

    // 0x14014ffad: shl rax, 0x30
    rax = t448;

    // 0x14014ffb1: or rax, r9
    rax = t449;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t450;

    // 0x14014ffc9: neg rcx
    rcx = t451;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t452;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t453;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t454;

    // 0x14014fff8: imul rdx, rbx
    rdx = t455;

    // 0x140150003: sub r9, rdx
    r9 = t456;

    // 0x140150006: mov rdx, rax
    rdx = v12937;

    // 0x140150009: call r9
    rsp = 0x7fff001fef18;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t457;
    *(uint8_t*)0x7fff001fee4e = t458;
    *(uint8_t*)0x7fff001fee4d = t459;
    *(uint8_t*)0x7fff001fee4c = t460;
    *(uint8_t*)0x7fff001fee4b = t461;
    *(uint8_t*)0x7fff001fee4a = t462;
    *(uint8_t*)0x7fff001fee49 = t463;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t464;
    *(uint8_t*)0x7fff001fee76 = t465;
    *(uint8_t*)0x7fff001fee75 = t466;
    *(uint8_t*)0x7fff001fee74 = t467;
    *(uint8_t*)0x7fff001fee73 = t468;
    *(uint8_t*)0x7fff001fee72 = t469;
    *(uint8_t*)0x7fff001fee71 = t470;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
    *(uint128_t*)0x7fff001fee78 = 0x0;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t471;
    *(uint8_t*)0x7fff001fee96 = t472;
    *(uint8_t*)0x7fff001fee95 = t473;
    *(uint8_t*)0x7fff001fee94 = t474;
    *(uint8_t*)0x7fff001fee93 = t475;
    *(uint8_t*)0x7fff001fee92 = t476;
    *(uint8_t*)0x7fff001fee91 = t477;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d088: movups xmmword ptr [rsp + 0x60], xmm3
    *(uint128_t*)0x7fff001fee98 = 0x0;

    // 0x14038d08d: movups xmmword ptr [rsp + 0x70], xmm8
    *(uint128_t*)0x7fff001feea8 = 0x0;

    // 0x14038d093: movups xmmword ptr [rsp + 0x80], xmm5
    *(uint128_t*)0x7fff001feeb8 = 0x0;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t478;
    *(uint8_t*)0x7fff001feece = t479;
    *(uint8_t*)0x7fff001feecd = t480;
    *(uint8_t*)0x7fff001feecc = t481;
    *(uint8_t*)0x7fff001feecb = t482;
    *(uint8_t*)0x7fff001feeca = t483;
    *(uint8_t*)0x7fff001feec9 = t484;
    *(uint64_t*)0x7fff001feec8 = v2058;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint64_t*)0x7fff001feed0 = v2267;

    // 0x14038d0af: movups xmmword ptr [rsp + 0xa0], xmm15
    *(uint128_t*)0x7fff001feed8 = 0x0;

    // 0x14038d0b8: push rax
    *(uint64_t*)0x7fff001fee30 = v2281;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint64_t*)0x7fff001feee8 = v2315;

    // 0x14038d171: push rax
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t485;
    *(uint8_t*)0x7fff001fee26 = t486;
    *(uint8_t*)0x7fff001fee25 = t487;
    *(uint8_t*)0x7fff001fee24 = t488;
    *(uint8_t*)0x7fff001fee23 = t489;
    *(uint8_t*)0x7fff001fee22 = t490;
    *(uint8_t*)0x7fff001fee21 = t491;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0d7: movups xmmword ptr [rsp + 0xd0], xmm14
    *(uint128_t*)0x7fff001fef08 = 0x0;

    // 0x14038d0e0: movups xmmword ptr [rsp + 0xe0], xmm6
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t492;
    *(uint8_t*)0x7fff001fef2e = t493;
    *(uint8_t*)0x7fff001fef2d = t494;
    *(uint8_t*)0x7fff001fef2c = t495;
    *(uint8_t*)0x7fff001fef2b = t496;
    *(uint8_t*)0x7fff001fef2a = t497;
    *(uint8_t*)0x7fff001fef29 = t498;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t499;
    *(uint8_t*)0x7fff001fef3e = t500;
    *(uint8_t*)0x7fff001fef3d = t501;
    *(uint8_t*)0x7fff001fef3c = t502;
    *(uint8_t*)0x7fff001fef3b = t503;
    *(uint8_t*)0x7fff001fef3a = t504;
    *(uint8_t*)0x7fff001fef39 = t505;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t506;
    *(uint8_t*)0x7fff001fef46 = t507;
    *(uint8_t*)0x7fff001fef45 = t508;
    *(uint8_t*)0x7fff001fef44 = t509;
    *(uint8_t*)0x7fff001fef43 = t510;
    *(uint8_t*)0x7fff001fef42 = t511;
    *(uint8_t*)0x7fff001fef41 = t512;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d110: movups xmmword ptr [rsp + 0x118], xmm11
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t513;
    *(uint8_t*)0x7fff001fef66 = t514;
    *(uint8_t*)0x7fff001fef65 = t515;
    *(uint8_t*)0x7fff001fef64 = t516;
    *(uint8_t*)0x7fff001fef63 = t517;
    *(uint8_t*)0x7fff001fef62 = t518;
    *(uint8_t*)0x7fff001fef61 = t519;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d129: movups xmmword ptr [rsp + 0x138], xmm4
    *(uint128_t*)0x7fff001fef70 = 0x0;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t520;
    *(uint8_t*)0x7fff001fef96 = t521;
    *(uint8_t*)0x7fff001fef95 = t522;
    *(uint8_t*)0x7fff001fef94 = t523;
    *(uint8_t*)0x7fff001fef93 = t524;
    *(uint8_t*)0x7fff001fef92 = t525;
    *(uint8_t*)0x7fff001fef91 = t526;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t527;
    *(uint8_t*)0x7fff001fef9e = t528;
    *(uint8_t*)0x7fff001fef9d = t529;
    *(uint8_t*)0x7fff001fef9c = t530;
    *(uint8_t*)0x7fff001fef9b = t531;
    *(uint8_t*)0x7fff001fef9a = t532;
    *(uint8_t*)0x7fff001fef99 = t533;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t534;
    *(uint8_t*)0x7fff001fefb6 = t535;
    *(uint8_t*)0x7fff001fefb5 = t536;
    *(uint8_t*)0x7fff001fefb4 = t537;
    *(uint8_t*)0x7fff001fefb3 = t538;
    *(uint8_t*)0x7fff001fefb2 = t539;
    *(uint8_t*)0x7fff001fefb1 = t540;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x1403ff399: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1423848be: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1423848cf: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1406e492c: push rbp
    *(uint8_t*)0x7fff001fee37 = t513;
    *(uint8_t*)0x7fff001fee36 = t514;
    *(uint8_t*)0x7fff001fee35 = t515;
    *(uint8_t*)0x7fff001fee34 = t516;
    *(uint8_t*)0x7fff001fee33 = t517;
    *(uint8_t*)0x7fff001fee32 = t518;
    *(uint8_t*)0x7fff001fee31 = t519;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1406e493e: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v2794;

    // 0x1406e4947: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t541;
    *(uint8_t*)0x7fff001fed7e = t542;
    *(uint8_t*)0x7fff001fed7d = t543;
    *(uint8_t*)0x7fff001fed7c = t544;
    *(uint8_t*)0x7fff001fed7b = t545;
    *(uint8_t*)0x7fff001fed7a = t546;
    *(uint8_t*)0x7fff001fed79 = t547;
    *(uint64_t*)0x7fff001fed78 = v2807;

    // 0x1406e4953: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t548;
    *(uint8_t*)0x7fff001fed56 = t549;
    *(uint8_t*)0x7fff001fed55 = t550;
    *(uint8_t*)0x7fff001fed54 = t551;
    *(uint8_t*)0x7fff001fed53 = t552;
    *(uint8_t*)0x7fff001fed52 = t553;
    *(uint8_t*)0x7fff001fed51 = t554;
    *(uint64_t*)0x7fff001fed50 = v2820;

    // 0x1406e4981: cmp r11, rdx
    *(bytes<0>*)<sym> = 0x8ff51320a46f14f;

    // 0x1406e4995: cmp r11, rdx
    *(bytes<0>*)<sym> = 0x8ff51320a46f150;

    // 0x1406e49a8: cmp r11, rdx
    *(bytes<0>*)<sym> = 0x5f7964f78791e85e;

    // 0x1406e49af: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v2896;

    // 0x1406e49bd: cmp r11, rdx
    *(bytes<0>*)<sym> = 0x5f7964f78791e85d;

    // 0x1406e49e3: mov edx, ebx
    *(bytes<0>*)<sym> = t555;

    // 0x1406e49f2: mov qword ptr [rbp - 0x90], r8
    *(uint64_t*)0x7fff001feda0 = v2792;

    // 0x1406e49fd: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = t556;
    *(uint8_t*)0x7fff001fed5e = t557;
    *(uint8_t*)0x7fff001fed5d = t558;
    *(uint8_t*)0x7fff001fed5c = t559;
    *(uint8_t*)0x7fff001fed5b = t560;
    *(uint8_t*)0x7fff001fed5a = t561;
    *(uint8_t*)0x7fff001fed59 = t562;
    *(uint64_t*)0x7fff001fed58 = v2984;

    // 0x1406e4a0e: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t563;
    *(uint8_t*)0x7fff001fed6e = t564;
    *(uint8_t*)0x7fff001fed6d = t565;
    *(uint8_t*)0x7fff001fed6c = t566;
    *(uint8_t*)0x7fff001fed6b = t567;
    *(uint8_t*)0x7fff001fed6a = t568;
    *(uint8_t*)0x7fff001fed69 = t569;
    *(uint64_t*)0x7fff001fed68 = v3005;

    // 0x1406e4a23: mov qword ptr [rbp - 0x60], rdx
    *(uint64_t*)0x7fff001fedd0 = v3020;

    // 0x1406e4a35: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = t570;
    *(uint8_t*)0x7fff001fedde = t571;
    *(uint8_t*)0x7fff001feddd = t572;
    *(uint8_t*)0x7fff001feddc = t573;
    *(uint8_t*)0x7fff001feddb = t574;
    *(uint8_t*)0x7fff001fedda = t575;
    *(uint8_t*)0x7fff001fedd9 = t576;
    *(uint64_t*)0x7fff001fedd8 = v3035;

    // 0x1406e4a40: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = t577;
    *(uint8_t*)0x7fff001fed66 = t578;
    *(uint8_t*)0x7fff001fed65 = t579;
    *(uint8_t*)0x7fff001fed64 = t580;
    *(uint8_t*)0x7fff001fed63 = t581;
    *(uint8_t*)0x7fff001fed62 = t582;
    *(uint8_t*)0x7fff001fed61 = t583;
    *(uint64_t*)0x7fff001fed60 = v3048;

    // 0x1406e4a51: mov qword ptr [rdx + rdi], r8
    *(uint64_t*)0x7fff001fed40 = v3033;

    // 0x1406e4a79: mov dword ptr [rdi + r13], r8d
    *(uint8_t*)0x118b = 0x0;
    *(uint8_t*)0x118a = 0x0;
    *(uint8_t*)0x1189 = 0x0;
    *(uint8_t*)0x1188 = 0x0;
    *(uint32_t*)0x1188 = 0x0;

    // 0x1406e4ab9: mov qword ptr [rbp - 0xc0], rdi
    *(uint64_t*)0x7fff001fed70 = v3153;

    // 0x1406e4ac6: cmp edx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406e4ae0: test r8d, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406e4b1b: mov qword ptr [rbp - 0x18], r11
    *(uint64_t*)0x7fff001fee18 = v2835;

    // 0x1406e4bc7: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v3397;

    // 0x1406e4c4f: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406e4c60: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v3687;

    // 0x1406e4c93: mov qword ptr [rbp - 0xb0], rax
    *(uint64_t*)0x7fff001fed80 = v3756;

    // 0x1406e4c9e: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v3769;

    // 0x1406e4caa: mov qword ptr [rbp - 0x30], r13
    *(uint64_t*)0x7fff001fee00 = v3786;

    // 0x1406e4cfc: mov qword ptr [rbp - 0x78], r12
    *(uint64_t*)0x7fff001fedb8 = v2877;

    // 0x1406e4def: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v4157;

    // 0x1406e4e38: cmp r14, rax
    *(bytes<0>*)<sym> = t584;

    // 0x1406e4e6e: and esi, r8d
    *(bytes<0>*)<sym> = t585;

    // 0x1406e4e71: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = t586;
    *(uint8_t*)0x7fff001fede6 = t587;
    *(uint8_t*)0x7fff001fede5 = t588;
    *(uint8_t*)0x7fff001fede4 = t589;
    *(uint8_t*)0x7fff001fede3 = t590;
    *(uint8_t*)0x7fff001fede2 = t591;
    *(uint8_t*)0x7fff001fede1 = t592;
    *(uint64_t*)0x7fff001fede0 = v4312;

    // 0x1406e4ec1: mov qword ptr [rbp - 0xa8], rcx
    *(uint64_t*)0x7fff001fed88 = v4419;

    // 0x1406e4f0a: mov qword ptr [rbp - 0xa0], rsi
    *(uint64_t*)0x7fff001fed90 = v4506;

    // 0x1406e4f56: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406e4f5d: mov qword ptr [rbp - 0x88], rsi
    *(uint64_t*)0x7fff001feda8 = v4610;

    // 0x1406e4f72: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v4627;

    // 0x1406e4fa2: mov qword ptr [rbp - 0x98], rdi
    *(uint8_t*)0x7fff001fed9e = 0x32;
    *(uint8_t*)0x7fff001fed9d = 0xf7;
    *(uint8_t*)0x7fff001fed9c = 0x85;
    *(uint8_t*)0x7fff001fed9b = 0x57;
    *(uint8_t*)0x7fff001fed9a = 0x2f;
    *(uint8_t*)0x7fff001fed99 = 0x8c;
    *(uint64_t*)0x7fff001fed98 = v4696;

    // 0x1406e5034: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v4869;

    // 0x1406e504c: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x44e27e05c430649;

    // 0x1406e5095: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x5442086bf0bc620;

    // 0x1406e50c9: mov qword ptr [rcx + rax], r11
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x22;
    *(uint8_t*)0x7fff001ff009 = 0x65;
    *(uint64_t*)0x7fff001ff008 = v3894;

    // 0x1406e50e4: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xb47b7cc8cfedf52d;

    // 0x1406e5119: mov qword ptr [rbp - 0x28], r10
    *(uint64_t*)0x7fff001fee08 = v5139;

    // 0x1406e5166: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v5243;

    // 0x1406e5174: mov qword ptr [rbp - 0x30], r8
    *(uint64_t*)0x7fff001fee00 = v5272;

    // 0x1406e519d: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t593;
    *(uint8_t*)0x7fff001fee26 = t594;
    *(uint8_t*)0x7fff001fee25 = t595;
    *(uint8_t*)0x7fff001fee24 = t596;
    *(uint8_t*)0x7fff001fee23 = t597;
    *(uint8_t*)0x7fff001fee22 = t598;
    *(uint8_t*)0x7fff001fee21 = t599;
    *(uint64_t*)0x7fff001fee20 = v5334;

    // 0x1406e5279: mov qword ptr [rbp - 0x70], rdx
    *(uint64_t*)0x7fff001fedc0 = v5582;

    // 0x1406e52c7: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x444de8a70aa450e8;

    // 0x1406e533f: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t600;
    *(uint8_t*)0x7fff001fee26 = t601;
    *(uint8_t*)0x7fff001fee25 = t602;
    *(uint8_t*)0x7fff001fee24 = t603;
    *(uint8_t*)0x7fff001fee23 = t604;
    *(uint8_t*)0x7fff001fee22 = t605;
    *(uint8_t*)0x7fff001fee21 = t606;
    *(uint64_t*)0x7fff001fee20 = v5853;

    // 0x1406e53ee: mov qword ptr [rcx], r8
    *(uint8_t*)0x7fff001fee47 = t607;
    *(uint8_t*)0x7fff001fee46 = t608;
    *(uint8_t*)0x7fff001fee45 = t609;
    *(uint8_t*)0x7fff001fee44 = t610;
    *(uint8_t*)0x7fff001fee43 = t611;
    *(uint8_t*)0x7fff001fee42 = t612;
    *(uint8_t*)0x7fff001fee41 = t613;
    *(uint64_t*)0x7fff001fee40 = v6060;

    // 0x1406e53f1: mov qword ptr [rcx + 8], r12
    *(uint8_t*)0x7fff001fee4f = t614;
    *(uint8_t*)0x7fff001fee4e = t615;
    *(uint8_t*)0x7fff001fee4d = t616;
    *(uint8_t*)0x7fff001fee4c = t617;
    *(uint8_t*)0x7fff001fee4b = t618;
    *(uint8_t*)0x7fff001fee4a = t619;
    *(uint8_t*)0x7fff001fee49 = t620;
    *(uint64_t*)0x7fff001fee48 = v6050;

    // 0x1406e5437: mov qword ptr [rcx + 0x30], r12
    *(uint8_t*)0x7fff001fee77 = t621;
    *(uint8_t*)0x7fff001fee76 = t622;
    *(uint8_t*)0x7fff001fee75 = t623;
    *(uint8_t*)0x7fff001fee74 = t624;
    *(uint8_t*)0x7fff001fee73 = t625;
    *(uint8_t*)0x7fff001fee72 = t626;
    *(uint8_t*)0x7fff001fee71 = t627;
    *(uint64_t*)0x7fff001fee70 = v6143;

    // 0x1406e547f: mov qword ptr [rcx + 0x88], r12
    *(uint8_t*)0x7fff001feecf = t628;
    *(uint8_t*)0x7fff001feece = t629;
    *(uint8_t*)0x7fff001feecd = t630;
    *(uint8_t*)0x7fff001feecc = t631;
    *(uint8_t*)0x7fff001feecb = t632;
    *(uint8_t*)0x7fff001feeca = t633;
    *(uint8_t*)0x7fff001feec9 = t634;
    *(uint64_t*)0x7fff001feec8 = v6222;

    // 0x1406e54a8: mov qword ptr [rcx + 0xf0], r10
    *(uint64_t*)0x7fff001fef30 = v6276;

    // 0x1406e54cf: mov qword ptr [rcx + 0x158], r8
    *(uint8_t*)0x7fff001fef9f = t635;
    *(uint8_t*)0x7fff001fef9e = t636;
    *(uint8_t*)0x7fff001fef9d = t637;
    *(uint8_t*)0x7fff001fef9c = t638;
    *(uint8_t*)0x7fff001fef9b = t639;
    *(uint8_t*)0x7fff001fef9a = t640;
    *(uint8_t*)0x7fff001fef99 = t641;
    *(uint64_t*)0x7fff001fef98 = v6311;

    // 0x1406e550c: mov qword ptr [rcx + 0x170], r10
    *(uint8_t*)0x7fff001fefb7 = t642;
    *(uint8_t*)0x7fff001fefb6 = t643;
    *(uint8_t*)0x7fff001fefb5 = t644;
    *(uint8_t*)0x7fff001fefb4 = t645;
    *(uint8_t*)0x7fff001fefb3 = t646;
    *(uint8_t*)0x7fff001fefb2 = t647;
    *(uint8_t*)0x7fff001fefb1 = t648;
    *(uint64_t*)0x7fff001fefb0 = v6400;

    // 0x1406e5559: mov qword ptr [rcx + 0x198], r10
    *(uint64_t*)0x7fff001fefd8 = v6477;

    // 0x14043e218: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x43;
    *(uint8_t*)0x7fff001feff9 = 0xe2;
    *(uint64_t*)0x7fff001feff8 = 0x14043e21c;

    // 0x14049651e: call 0x14038d063
    *(uint64_t*)0x7fff001fee30 = 0x140496523;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee47 = t649;
    *(uint8_t*)0x7fff001fee46 = t650;
    *(uint8_t*)0x7fff001fee45 = t651;
    *(uint8_t*)0x7fff001fee44 = t652;
    *(uint8_t*)0x7fff001fee43 = t653;
    *(uint8_t*)0x7fff001fee42 = t654;
    *(uint8_t*)0x7fff001fee41 = t655;
    *(uint64_t*)0x7fff001fee40 = v6670;

    // 0x14038d068: movups xmmword ptr [rsp + 0x18], xmm2
    *(uint128_t*)0x7fff001fee48 = 0x0;

    // 0x14038d06d: movups xmmword ptr [rsp + 0x28], xmm12
    *(uint128_t*)0x7fff001fee58 = 0x0;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee6f = t656;
    *(uint8_t*)0x7fff001fee6e = t657;
    *(uint8_t*)0x7fff001fee6d = t658;
    *(uint8_t*)0x7fff001fee6c = t659;
    *(uint8_t*)0x7fff001fee6b = t660;
    *(uint8_t*)0x7fff001fee6a = t661;
    *(uint8_t*)0x7fff001fee69 = t662;
    *(uint64_t*)0x7fff001fee68 = v6676;

    // 0x14038d07e: mov qword ptr [rsp + 0x50], r12
    *(uint64_t*)0x7fff001fee80 = v6680;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee8f = t663;
    *(uint8_t*)0x7fff001fee8e = t664;
    *(uint8_t*)0x7fff001fee8d = t665;
    *(uint8_t*)0x7fff001fee8c = t666;
    *(uint8_t*)0x7fff001fee8b = t667;
    *(uint8_t*)0x7fff001fee8a = t668;
    *(uint8_t*)0x7fff001fee89 = t669;
    *(uint64_t*)0x7fff001fee88 = v6682;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feec7 = t670;
    *(uint8_t*)0x7fff001feec6 = t671;
    *(uint8_t*)0x7fff001feec5 = t672;
    *(uint8_t*)0x7fff001feec4 = t673;
    *(uint8_t*)0x7fff001feec3 = t674;
    *(uint8_t*)0x7fff001feec2 = t675;
    *(uint8_t*)0x7fff001feec1 = t676;
    *(uint64_t*)0x7fff001feec0 = v6690;

    // 0x14038d0a3: push rax
    *(uint64_t*)0x7fff001fee28 = v6702;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint64_t*)0x7fff001feec8 = v6956;

    // 0x14038d0b8: push rax
    *(uint64_t*)0x7fff001fee28 = v6970;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint64_t*)0x7fff001feee0 = v7004;

    // 0x14038d0ca: movups xmmword ptr [rsp + 0xb8], xmm7
    *(uint128_t*)0x7fff001feee8 = 0x0;

    // 0x14038d0d2: call 0x14038d171
    *(uint64_t*)0x7fff001fee28 = 0x14038d0d7;

    // 0x14038d171: push rax
    *(uint64_t*)0x7fff001fee20 = v7017;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee1f = t677;
    *(uint8_t*)0x7fff001fee1e = t678;
    *(uint8_t*)0x7fff001fee1d = t679;
    *(uint8_t*)0x7fff001fee1c = t680;
    *(uint8_t*)0x7fff001fee1b = t681;
    *(uint8_t*)0x7fff001fee1a = t682;
    *(uint8_t*)0x7fff001fee19 = t683;
    *(uint64_t*)0x7fff001fee18 = v6720;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001feef8 = v7079;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef27 = t684;
    *(uint8_t*)0x7fff001fef26 = t685;
    *(uint8_t*)0x7fff001fef25 = t686;
    *(uint8_t*)0x7fff001fef24 = t687;
    *(uint8_t*)0x7fff001fef23 = t688;
    *(uint8_t*)0x7fff001fef22 = t689;
    *(uint8_t*)0x7fff001fef21 = t690;
    *(uint64_t*)0x7fff001fef20 = v6700;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef28 = v7095;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef37 = t691;
    *(uint8_t*)0x7fff001fef36 = t692;
    *(uint8_t*)0x7fff001fef35 = t693;
    *(uint8_t*)0x7fff001fef34 = t694;
    *(uint8_t*)0x7fff001fef33 = t695;
    *(uint8_t*)0x7fff001fef32 = t696;
    *(uint8_t*)0x7fff001fef31 = t697;
    *(uint64_t*)0x7fff001fef30 = v6704;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef3f = t698;
    *(uint8_t*)0x7fff001fef3e = t699;
    *(uint8_t*)0x7fff001fef3d = t700;
    *(uint8_t*)0x7fff001fef3c = t701;
    *(uint8_t*)0x7fff001fef3b = t702;
    *(uint8_t*)0x7fff001fef3a = t703;
    *(uint8_t*)0x7fff001fef39 = t704;
    *(uint64_t*)0x7fff001fef38 = v6706;

    // 0x14038d108: mov qword ptr [rsp + 0x110], r11
    *(uint64_t*)0x7fff001fef40 = v6708;

    // 0x14038d110: movups xmmword ptr [rsp + 0x118], xmm11
    *(uint128_t*)0x7fff001fef48 = 0x0;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef5f = t705;
    *(uint8_t*)0x7fff001fef5e = t706;
    *(uint8_t*)0x7fff001fef5d = t707;
    *(uint8_t*)0x7fff001fef5c = t708;
    *(uint8_t*)0x7fff001fef5b = t709;
    *(uint8_t*)0x7fff001fef5a = t710;
    *(uint8_t*)0x7fff001fef59 = t711;
    *(uint64_t*)0x7fff001fef58 = v6712;

    // 0x14038d121: mov qword ptr [rsp + 0x130], r10
    *(uint64_t*)0x7fff001fef60 = v6714;

    // 0x14038d129: movups xmmword ptr [rsp + 0x138], xmm4
    *(uint8_t*)0x7fff001fef77 = 0x0;
    *(uint8_t*)0x7fff001fef76 = 0x0;
    *(uint8_t*)0x7fff001fef75 = 0x0;
    *(uint8_t*)0x7fff001fef74 = 0x0;
    *(uint8_t*)0x7fff001fef73 = 0x0;
    *(uint8_t*)0x7fff001fef72 = 0x0;
    *(uint8_t*)0x7fff001fef71 = 0x0;
    *(uint128_t*)0x7fff001fef68 = 0x0;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint128_t*)0x7fff001fef78 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef8f = t712;
    *(uint8_t*)0x7fff001fef8e = t713;
    *(uint8_t*)0x7fff001fef8d = t714;
    *(uint8_t*)0x7fff001fef8c = t715;
    *(uint8_t*)0x7fff001fef8b = t716;
    *(uint8_t*)0x7fff001fef8a = t717;
    *(uint8_t*)0x7fff001fef89 = t718;
    *(uint64_t*)0x7fff001fef88 = v7092;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef97 = t719;
    *(uint8_t*)0x7fff001fef96 = t720;
    *(uint8_t*)0x7fff001fef95 = t721;
    *(uint8_t*)0x7fff001fef94 = t722;
    *(uint8_t*)0x7fff001fef93 = t723;
    *(uint8_t*)0x7fff001fef92 = t724;
    *(uint8_t*)0x7fff001fef91 = t725;
    *(uint64_t*)0x7fff001fef90 = v6722;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint128_t*)0x7fff001fef98 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefaf = t726;
    *(uint8_t*)0x7fff001fefae = t727;
    *(uint8_t*)0x7fff001fefad = t728;
    *(uint8_t*)0x7fff001fefac = t729;
    *(uint8_t*)0x7fff001fefab = t730;
    *(uint8_t*)0x7fff001fefaa = t731;
    *(uint8_t*)0x7fff001fefa9 = t732;
    *(uint64_t*)0x7fff001fefa8 = v6726;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint128_t*)0x7fff001fefb0 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x14049652d: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee38 = v7366;

    // 0x142a9f46a: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee38 = v7399;

    // 0x142a9f47b: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd0 = v7420;

    // 0x1410fe94b: push rbp
    *(uint8_t*)0x7fff001fee27 = t705;
    *(uint8_t*)0x7fff001fee26 = t706;
    *(uint8_t*)0x7fff001fee25 = t707;
    *(uint8_t*)0x7fff001fee24 = t708;
    *(uint8_t*)0x7fff001fee23 = t709;
    *(uint8_t*)0x7fff001fee22 = t710;
    *(uint8_t*)0x7fff001fee21 = t711;
    *(uint64_t*)0x7fff001fee20 = v6712;

    // 0x1410fe95b: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee10 = v7481;

    // 0x1410fe97b: cmp r8, rax
    *(bytes<0>*)<sym> = 0xb94a949668db0f53;

    // 0x1410fe98e: cmp r8, rax
    *(bytes<0>*)<sym> = 0xb94a949668db0f54;

    // 0x1410fea46: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee0f = t733;
    *(uint8_t*)0x7fff001fee0e = t734;
    *(uint8_t*)0x7fff001fee0d = t735;
    *(uint8_t*)0x7fff001fee0c = t736;
    *(uint8_t*)0x7fff001fee0b = t737;
    *(uint8_t*)0x7fff001fee0a = t738;
    *(uint8_t*)0x7fff001fee09 = t739;
    *(uint64_t*)0x7fff001fee08 = v7721;

    // 0x1410feae5: cmp r15, rcx
    *(bytes<0>*)<sym> = t740;

    // 0x1410feaec: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fedf7 = t741;
    *(uint8_t*)0x7fff001fedf6 = t742;
    *(uint8_t*)0x7fff001fedf5 = t743;
    *(uint8_t*)0x7fff001fedf4 = t744;
    *(uint8_t*)0x7fff001fedf3 = t745;
    *(uint8_t*)0x7fff001fedf2 = t746;
    *(uint8_t*)0x7fff001fedf1 = t747;
    *(uint64_t*)0x7fff001fedf0 = v7929;

    // 0x1410feaf4: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001fedcf = t748;
    *(uint8_t*)0x7fff001fedce = t749;
    *(uint8_t*)0x7fff001fedcd = t750;
    *(uint8_t*)0x7fff001fedcc = t751;
    *(uint8_t*)0x7fff001fedcb = t752;
    *(uint8_t*)0x7fff001fedca = t753;
    *(uint8_t*)0x7fff001fedc9 = t754;
    *(uint64_t*)0x7fff001fedc8 = v7942;

    // 0x1410feaff: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fedd7 = t755;
    *(uint8_t*)0x7fff001fedd6 = t756;
    *(uint8_t*)0x7fff001fedd5 = t757;
    *(uint8_t*)0x7fff001fedd4 = t758;
    *(uint8_t*)0x7fff001fedd3 = t759;
    *(uint8_t*)0x7fff001fedd2 = t760;
    *(uint8_t*)0x7fff001fedd1 = t761;
    *(uint64_t*)0x7fff001fedd0 = v7955;

    // 0x1410feb11: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedc7 = t762;
    *(uint8_t*)0x7fff001fedc6 = t763;
    *(uint8_t*)0x7fff001fedc5 = t764;
    *(uint8_t*)0x7fff001fedc4 = t765;
    *(uint8_t*)0x7fff001fedc3 = t766;
    *(uint8_t*)0x7fff001fedc2 = t767;
    *(uint8_t*)0x7fff001fedc1 = t768;
    *(uint64_t*)0x7fff001fedc0 = v7970;

    // 0x1410feb1c: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedb8 = v7983;

    // 0x1410feb27: mov qword ptr [rbp - 0x40], r10
    *(uint64_t*)0x7fff001fede0 = v7494;

    // 0x1410feb2e: mov qword ptr [rbp - 0x20], r10
    *(uint64_t*)0x7fff001fee00 = v8009;

    // 0x1410feb36: mov qword ptr [rax + r10], rdx
    *(uint8_t*)0x7fff001fedb7 = t755;
    *(uint8_t*)0x7fff001fedb6 = t756;
    *(uint8_t*)0x7fff001fedb5 = t757;
    *(uint8_t*)0x7fff001fedb4 = t758;
    *(uint8_t*)0x7fff001fedb3 = t759;
    *(uint8_t*)0x7fff001fedb2 = t760;
    *(uint8_t*)0x7fff001fedb1 = t761;
    *(uint64_t*)0x7fff001fedb0 = v7955;

    // 0x1410feb5f: mov qword ptr [r14 + r10], rcx
    *(uint8_t*)0x7fff001fedb7 = t769;
    *(uint8_t*)0x7fff001fedb6 = t770;
    *(uint8_t*)0x7fff001fedb5 = t771;
    *(uint8_t*)0x7fff001fedb4 = t772;
    *(uint8_t*)0x7fff001fedb3 = t773;
    *(uint8_t*)0x7fff001fedb2 = t774;
    *(uint8_t*)0x7fff001fedb1 = t775;
    *(uint64_t*)0x7fff001fedb0 = v7996;

    // 0x1410feba2: mov qword ptr [rcx + r10], r14
    *(uint64_t*)0x7fff001fedb0 = v8111;

    // 0x1410feba6: mov qword ptr [rbp - 0x48], r11
    *(uint64_t*)0x7fff001fedd8 = v7968;

    // 0x1410febd5: mov qword ptr [rax + r10], rdx
    *(uint64_t*)0x7fff001fedb0 = v8184;

    // 0x1410fec55: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee10 = v8319;

    // 0x1410fec61: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fede8 = v8336;

    // 0x1410fec69: mov qword ptr [rdi + r10], r8
    *(uint64_t*)0x7fff001fedb0 = v8307;

    // 0x1410fec6d: and r9d, ebx
    *(bytes<0>*)<sym> = t776;

    // 0x1410fed20: mov qword ptr [rbp - 0x20], r10
    *(uint8_t*)0x7fff001fee07 = t777;
    *(uint8_t*)0x7fff001fee06 = t778;
    *(uint8_t*)0x7fff001fee05 = t779;
    *(uint8_t*)0x7fff001fee04 = t780;
    *(uint8_t*)0x7fff001fee03 = t781;
    *(uint8_t*)0x7fff001fee02 = t782;
    *(uint8_t*)0x7fff001fee01 = t783;
    *(uint64_t*)0x7fff001fee00 = v8563;

    // 0x1410fed29: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee08 = v8584;

    // 0x1410fed5e: cmp r13, rcx
    *(bytes<0>*)<sym> = t784;

    // 0x1410fedc8: mov qword ptr [rbp - 0x28], r15
    *(uint64_t*)0x7fff001fedf8 = v8107;

    // 0x1410fee3b: and r10d, 0x16d27c
    *(bytes<0>*)<sym> = t785;

    // 0x1410fee47: cmp rbx, r9
    *(bytes<0>*)<sym> = t786;

    // 0x1410fee4d: or eax, r10d
    *(bytes<0>*)<sym> = t787;

    // 0x1410fee50: cmp r9, rsi
    *(bytes<0>*)<sym> = t788;

    // 0x1410fee57: mov qword ptr [rsi], r14
    *(uint8_t*)0x7fff001fee3f = t789;
    *(uint8_t*)0x7fff001fee3e = t790;
    *(uint8_t*)0x7fff001fee3d = t791;
    *(uint8_t*)0x7fff001fee3c = t792;
    *(uint8_t*)0x7fff001fee3b = t793;
    *(uint8_t*)0x7fff001fee3a = t794;
    *(uint8_t*)0x7fff001fee39 = t795;
    *(uint64_t*)0x7fff001fee38 = v8783;

    // 0x1410fee5a: mov qword ptr [rsi + 8], r11
    *(uint8_t*)0x7fff001fee47 = t796;
    *(uint8_t*)0x7fff001fee46 = t797;
    *(uint8_t*)0x7fff001fee45 = t798;
    *(uint8_t*)0x7fff001fee44 = t799;
    *(uint8_t*)0x7fff001fee43 = t800;
    *(uint8_t*)0x7fff001fee42 = t801;
    *(uint8_t*)0x7fff001fee41 = t802;
    *(uint64_t*)0x7fff001fee40 = v8871;

    // 0x1410fee61: adc edx, 0
    *(bytes<0>*)<sym> = t803;

    // 0x1410fee64: sub edx, eax
    *(bytes<0>*)<sym> = t804;

    // 0x1410fee66: add edx, 0xff8b693e
    *(bytes<0>*)<sym> = t805;

    // 0x1410fee81: mov qword ptr [rsi + 0x30], rax
    *(uint8_t*)0x7fff001fee6f = t806;
    *(uint8_t*)0x7fff001fee6e = t807;
    *(uint8_t*)0x7fff001fee6d = t808;
    *(uint8_t*)0x7fff001fee6c = t809;
    *(uint8_t*)0x7fff001fee6b = t810;
    *(uint8_t*)0x7fff001fee6a = t811;
    *(uint8_t*)0x7fff001fee69 = t812;
    *(uint64_t*)0x7fff001fee68 = v9081;

    // 0x1410fee93: mov qword ptr [rsi + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t813;
    *(uint8_t*)0x7fff001feec6 = t814;
    *(uint8_t*)0x7fff001feec5 = t815;
    *(uint8_t*)0x7fff001feec4 = t816;
    *(uint8_t*)0x7fff001feec3 = t817;
    *(uint8_t*)0x7fff001feec2 = t818;
    *(uint8_t*)0x7fff001feec1 = t819;
    *(uint64_t*)0x7fff001feec0 = v9114;

    // 0x1410feebb: cmp r9, rdi
    *(bytes<0>*)<sym> = 0xffffff1d3e162efe;

    // 0x1410feecb: cmp r9, rax
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x1410feee9: mov qword ptr [r11 + 0xe8], rax
    *(uint8_t*)0x7fff001fef27 = t820;
    *(uint8_t*)0x7fff001fef26 = t821;
    *(uint8_t*)0x7fff001fef25 = t822;
    *(uint8_t*)0x7fff001fef24 = t823;
    *(uint8_t*)0x7fff001fef23 = t824;
    *(uint8_t*)0x7fff001fef22 = t825;
    *(uint8_t*)0x7fff001fef21 = t826;
    *(uint64_t*)0x7fff001fef20 = v9252;

    // 0x1410fef02: mov qword ptr [r11 + 0xf0], rax
    *(uint64_t*)0x7fff001fef28 = v9287;

    // 0x1410fef13: mov qword ptr [r11 + 0x170], r12
    *(uint8_t*)0x7fff001fefaf = t827;
    *(uint8_t*)0x7fff001fefae = t828;
    *(uint8_t*)0x7fff001fefad = t829;
    *(uint8_t*)0x7fff001fefac = t830;
    *(uint8_t*)0x7fff001fefab = t831;
    *(uint8_t*)0x7fff001fefaa = t832;
    *(uint8_t*)0x7fff001fefa9 = t833;
    *(uint64_t*)0x7fff001fefa8 = v9318;

    // 0x1410fef49: mov qword ptr [r11 + 0x198], rdx
    *(uint8_t*)0x7fff001fefd7 = 0xff;
    *(uint8_t*)0x7fff001fefd6 = 0xff;
    *(uint8_t*)0x7fff001fefd5 = 0xff;
    *(uint8_t*)0x7fff001fefd4 = 0xff;
    *(uint8_t*)0x7fff001fefd3 = 0xff;
    *(uint8_t*)0x7fff001fefd2 = 0xff;
    *(uint8_t*)0x7fff001fefd1 = 0xff;
    *(uint64_t*)0x7fff001fefd0 = v9370;

    // 0x1410fef7f: mov qword ptr [r11 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefdf = t834;
    *(uint8_t*)0x7fff001fefde = t835;
    *(uint8_t*)0x7fff001fefdd = t836;
    *(uint8_t*)0x7fff001fefdc = t837;
    *(uint8_t*)0x7fff001fefdb = t838;
    *(uint8_t*)0x7fff001fefda = t839;
    *(uint8_t*)0x7fff001fefd9 = t840;
    *(uint64_t*)0x7fff001fefd8 = v9433;

    // 0x14038d53b: test rax, rax
    *(bytes<0>*)<sym> = v9530;

    // 0x14038d559: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t841;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedbf = v9014;
    *(uint8_t*)0x7fff001fedbe = v9015;
    *(uint8_t*)0x7fff001fedbd = v9016;
    *(uint8_t*)0x7fff001fedbc = v9017;
    *(uint8_t*)0x7fff001fedbb = v9018;
    *(uint8_t*)0x7fff001fedba = v9019;
    *(uint8_t*)0x7fff001fedb9 = v9020;
    *(uint8_t*)0x7fff001fedb7 = v9003;
    *(uint8_t*)0x7fff001fedb6 = v9004;
    *(uint8_t*)0x7fff001fedb5 = v9005;
    *(uint8_t*)0x7fff001fedb4 = v9006;
    *(uint8_t*)0x7fff001fedb3 = v9007;
    *(uint8_t*)0x7fff001fedb2 = v9008;
    *(uint8_t*)0x7fff001fedb1 = v9009;
    *(uint128_t*)0x7fff001fedb0 = v9563;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe70;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint128_t*)0x7fff001fedc0 = 0x0;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe80;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint128_t*)0x7fff001fedd0 = 0x0;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe90;

    // 0x14038d559: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t842;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedef = v6832;
    *(uint8_t*)0x7fff001fedee = v6833;
    *(uint8_t*)0x7fff001feded = v6834;
    *(uint8_t*)0x7fff001fedec = v6835;
    *(uint8_t*)0x7fff001fedeb = v6836;
    *(uint8_t*)0x7fff001fedea = v6837;
    *(uint8_t*)0x7fff001fede9 = v6838;
    *(uint8_t*)0x7fff001fede7 = v9090;
    *(uint8_t*)0x7fff001fede6 = v9091;
    *(uint8_t*)0x7fff001fede5 = v9092;
    *(uint8_t*)0x7fff001fede4 = v9093;
    *(uint8_t*)0x7fff001fede3 = v9094;
    *(uint8_t*)0x7fff001fede2 = v9095;
    *(uint8_t*)0x7fff001fede1 = v9096;
    *(uint128_t*)0x7fff001fede0 = v9678;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffea0;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x60;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x4;
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint128_t*)0x7fff001fedf0 = 0x6000000004000000000000000000;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffeb0;

    // 0x14038d559: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t843;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee0f = v6873;
    *(uint8_t*)0x7fff001fee0e = v6874;
    *(uint8_t*)0x7fff001fee0d = v6875;
    *(uint8_t*)0x7fff001fee0c = v6876;
    *(uint8_t*)0x7fff001fee0b = v6877;
    *(uint8_t*)0x7fff001fee0a = v6878;
    *(uint8_t*)0x7fff001fee09 = v6879;
    *(uint8_t*)0x7fff001fee07 = v6854;
    *(uint8_t*)0x7fff001fee06 = v6855;
    *(uint8_t*)0x7fff001fee05 = v6856;
    *(uint8_t*)0x7fff001fee04 = v6857;
    *(uint8_t*)0x7fff001fee03 = v6858;
    *(uint8_t*)0x7fff001fee02 = v6859;
    *(uint8_t*)0x7fff001fee01 = v6860;
    *(uint128_t*)0x7fff001fee00 = v9755;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffec0;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint128_t*)0x7fff001fee10 = 0x0;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffed0;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint128_t*)0x7fff001fee20 = 0x0;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffee0;

    // 0x14038d559: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t844;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee3f = v9123;
    *(uint8_t*)0x7fff001fee3e = v9124;
    *(uint8_t*)0x7fff001fee3d = v9125;
    *(uint8_t*)0x7fff001fee3c = v9126;
    *(uint8_t*)0x7fff001fee3b = v9127;
    *(uint8_t*)0x7fff001fee3a = v9128;
    *(uint8_t*)0x7fff001fee39 = v9129;
    *(uint8_t*)0x7fff001fee37 = v6903;
    *(uint8_t*)0x7fff001fee36 = v6904;
    *(uint8_t*)0x7fff001fee35 = v6905;
    *(uint8_t*)0x7fff001fee34 = v6906;
    *(uint8_t*)0x7fff001fee33 = v6907;
    *(uint8_t*)0x7fff001fee32 = v6908;
    *(uint8_t*)0x7fff001fee31 = v6909;
    *(uint128_t*)0x7fff001fee30 = v9870;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffef0;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint8_t*)0x7fff001fee47 = 0x0;
    *(uint8_t*)0x7fff001fee46 = 0x0;
    *(uint8_t*)0x7fff001fee45 = 0x0;
    *(uint8_t*)0x7fff001fee44 = 0x0;
    *(uint8_t*)0x7fff001fee43 = 0x0;
    *(uint8_t*)0x7fff001fee42 = 0x0;
    *(uint8_t*)0x7fff001fee41 = 0x0;
    *(uint128_t*)0x7fff001fee40 = 0x6;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff00;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x7f;
    *(uint8_t*)0x7fff001fee5c = 0xff;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x1f;
    *(uint8_t*)0x7fff001fee59 = 0xef;
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint128_t*)0x7fff001fee50 = 0x7fff001feff80000000000000000;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff10;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x0;
    *(uint8_t*)0x7fff001fee6c = 0x0;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x0;
    *(uint8_t*)0x7fff001fee69 = 0x0;
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x0;
    *(uint8_t*)0x7fff001fee64 = 0x0;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x0;
    *(uint8_t*)0x7fff001fee61 = 0x0;
    *(uint128_t*)0x7fff001fee60 = 0x0;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff20;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x0;
    *(uint8_t*)0x7fff001fee7b = 0x0;
    *(uint8_t*)0x7fff001fee7a = 0x0;
    *(uint8_t*)0x7fff001fee79 = 0x0;
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x1;
    *(uint8_t*)0x7fff001fee73 = 0x40;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x3d;
    *(uint128_t*)0x7fff001fee70 = 0x140003dc3;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff30;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x0;
    *(uint8_t*)0x7fff001fee87 = 0x0;
    *(uint8_t*)0x7fff001fee86 = 0x0;
    *(uint8_t*)0x7fff001fee85 = 0x0;
    *(uint8_t*)0x7fff001fee84 = 0x0;
    *(uint8_t*)0x7fff001fee83 = 0x0;
    *(uint8_t*)0x7fff001fee82 = 0x0;
    *(uint8_t*)0x7fff001fee81 = 0x0;
    *(uint128_t*)0x7fff001fee80 = 0x0;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff40;

    // 0x14038d559: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t845;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee9f = v9261;
    *(uint8_t*)0x7fff001fee9e = v9262;
    *(uint8_t*)0x7fff001fee9d = v9263;
    *(uint8_t*)0x7fff001fee9c = v9264;
    *(uint8_t*)0x7fff001fee9b = v9265;
    *(uint8_t*)0x7fff001fee9a = v9266;
    *(uint8_t*)0x7fff001fee99 = v9267;
    *(uint8_t*)0x7fff001fee97 = v7120;
    *(uint8_t*)0x7fff001fee96 = v7121;
    *(uint8_t*)0x7fff001fee95 = v7122;
    *(uint8_t*)0x7fff001fee94 = v7123;
    *(uint8_t*)0x7fff001fee93 = v7124;
    *(uint8_t*)0x7fff001fee92 = v7125;
    *(uint8_t*)0x7fff001fee91 = v7126;
    *(uint128_t*)0x7fff001fee90 = v10099;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff50;

    // 0x14038d559: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t846;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feeaf = v7161;
    *(uint8_t*)0x7fff001feeae = v7162;
    *(uint8_t*)0x7fff001feead = v7163;
    *(uint8_t*)0x7fff001feeac = v7164;
    *(uint8_t*)0x7fff001feeab = v7165;
    *(uint8_t*)0x7fff001feeaa = v7166;
    *(uint8_t*)0x7fff001feea9 = v7167;
    *(uint8_t*)0x7fff001feea7 = v9296;
    *(uint8_t*)0x7fff001feea6 = v9297;
    *(uint8_t*)0x7fff001feea5 = v9298;
    *(uint8_t*)0x7fff001feea4 = v9299;
    *(uint8_t*)0x7fff001feea3 = v9300;
    *(uint8_t*)0x7fff001feea2 = v9301;
    *(uint8_t*)0x7fff001feea1 = v9302;
    *(uint128_t*)0x7fff001feea0 = v10138;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff60;

    // 0x14038d559: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t847;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feebf = v7183;
    *(uint8_t*)0x7fff001feebe = v7184;
    *(uint8_t*)0x7fff001feebd = v7185;
    *(uint8_t*)0x7fff001feebc = v7186;
    *(uint8_t*)0x7fff001feebb = v7187;
    *(uint8_t*)0x7fff001feeba = v7188;
    *(uint8_t*)0x7fff001feeb9 = v7189;
    *(uint8_t*)0x7fff001feeb7 = v7172;
    *(uint8_t*)0x7fff001feeb6 = v7173;
    *(uint8_t*)0x7fff001feeb5 = v7174;
    *(uint8_t*)0x7fff001feeb4 = v7175;
    *(uint8_t*)0x7fff001feeb3 = v7176;
    *(uint8_t*)0x7fff001feeb2 = v7177;
    *(uint8_t*)0x7fff001feeb1 = v7178;
    *(uint128_t*)0x7fff001feeb0 = v10177;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff70;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint128_t*)0x7fff001feec0 = 0x0;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff80;

    // 0x14038d559: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t848;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feedf = v7224;
    *(uint8_t*)0x7fff001feede = v7225;
    *(uint8_t*)0x7fff001feedd = v7226;
    *(uint8_t*)0x7fff001feedc = v7227;
    *(uint8_t*)0x7fff001feedb = v7228;
    *(uint8_t*)0x7fff001feeda = v7229;
    *(uint8_t*)0x7fff001feed9 = v7230;
    *(uint8_t*)0x7fff001feed7 = v7213;
    *(uint8_t*)0x7fff001feed6 = v7214;
    *(uint8_t*)0x7fff001feed5 = v7215;
    *(uint8_t*)0x7fff001feed4 = v7216;
    *(uint8_t*)0x7fff001feed3 = v7217;
    *(uint8_t*)0x7fff001feed2 = v7218;
    *(uint8_t*)0x7fff001feed1 = v7219;
    *(uint128_t*)0x7fff001feed0 = v10254;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff90;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x0;
    *(uint8_t*)0x7fff001feeec = 0x0;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x0;
    *(uint8_t*)0x7fff001feee9 = 0x0;
    *(uint8_t*)0x7fff001feee7 = 0x0;
    *(uint8_t*)0x7fff001feee6 = 0x0;
    *(uint8_t*)0x7fff001feee5 = 0x0;
    *(uint8_t*)0x7fff001feee4 = 0x0;
    *(uint8_t*)0x7fff001feee3 = 0x0;
    *(uint8_t*)0x7fff001feee2 = 0x0;
    *(uint8_t*)0x7fff001feee1 = 0x0;
    *(uint128_t*)0x7fff001feee0 = 0x0;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffa0;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x0;
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x0;
    *(uint8_t*)0x7fff001feef9 = 0x0;
    *(uint8_t*)0x7fff001feef7 = 0x0;
    *(uint8_t*)0x7fff001feef6 = 0x0;
    *(uint8_t*)0x7fff001feef5 = 0x0;
    *(uint8_t*)0x7fff001feef4 = 0x0;
    *(uint8_t*)0x7fff001feef3 = 0x0;
    *(uint8_t*)0x7fff001feef2 = 0x0;
    *(uint8_t*)0x7fff001feef1 = 0x0;
    *(uint128_t*)0x7fff001feef0 = 0x0;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffb0;

    // 0x14038d559: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t849;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef0f = v7284;
    *(uint8_t*)0x7fff001fef0e = v7285;
    *(uint8_t*)0x7fff001fef0d = v7286;
    *(uint8_t*)0x7fff001fef0c = v7287;
    *(uint8_t*)0x7fff001fef0b = v7288;
    *(uint8_t*)0x7fff001fef0a = v7289;
    *(uint8_t*)0x7fff001fef09 = v7290;
    *(uint8_t*)0x7fff001fef07 = v7273;
    *(uint8_t*)0x7fff001fef06 = v7274;
    *(uint8_t*)0x7fff001fef05 = v7275;
    *(uint8_t*)0x7fff001fef04 = v7276;
    *(uint8_t*)0x7fff001fef03 = v7277;
    *(uint8_t*)0x7fff001fef02 = v7278;
    *(uint8_t*)0x7fff001fef01 = v7279;
    *(uint128_t*)0x7fff001fef00 = v10369;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffc0;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef17 = 0x0;
    *(uint8_t*)0x7fff001fef16 = 0x0;
    *(uint8_t*)0x7fff001fef15 = 0x0;
    *(uint8_t*)0x7fff001fef14 = 0x0;
    *(uint8_t*)0x7fff001fef13 = 0x0;
    *(uint8_t*)0x7fff001fef12 = 0x0;
    *(uint8_t*)0x7fff001fef11 = 0x0;
    *(uint128_t*)0x7fff001fef10 = 0x0;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffd0;

    // 0x14038d559: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t850;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef2f = v7333;
    *(uint8_t*)0x7fff001fef2e = v7334;
    *(uint8_t*)0x7fff001fef2d = v7335;
    *(uint8_t*)0x7fff001fef2c = v7336;
    *(uint8_t*)0x7fff001fef2b = v7337;
    *(uint8_t*)0x7fff001fef2a = v7338;
    *(uint8_t*)0x7fff001fef29 = v7339;
    *(uint8_t*)0x7fff001fef27 = v9327;
    *(uint8_t*)0x7fff001fef26 = v9328;
    *(uint8_t*)0x7fff001fef25 = v9329;
    *(uint8_t*)0x7fff001fef24 = v9330;
    *(uint8_t*)0x7fff001fef23 = v9331;
    *(uint8_t*)0x7fff001fef22 = v9332;
    *(uint8_t*)0x7fff001fef21 = v9333;
    *(uint128_t*)0x7fff001fef20 = v10446;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffe0;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x0;
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint128_t*)0x7fff001fef30 = 0x0;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffff0;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x0;
    *(uint8_t*)0x7fff001fef44 = 0x0;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x0;
    *(uint8_t*)0x7fff001fef41 = 0x0;
    *(uint128_t*)0x7fff001fef40 = 0xffffffffffffff780000000000000000;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14119b024: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fedb7 = t851;
    *(uint8_t*)0x7fff001fedb6 = t852;
    *(uint8_t*)0x7fff001fedb5 = t853;
    *(uint8_t*)0x7fff001fedb4 = t854;
    *(uint8_t*)0x7fff001fedb3 = t855;
    *(uint8_t*)0x7fff001fedb2 = t856;
    *(uint8_t*)0x7fff001fedb1 = t857;
    *(uint64_t*)0x7fff001fedb0 = v10584;

    // 0x14119b035: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fef4f = t858;
    *(uint8_t*)0x7fff001fef4e = t859;
    *(uint8_t*)0x7fff001fef4d = t860;
    *(uint8_t*)0x7fff001fef4c = t861;
    *(uint8_t*)0x7fff001fef4b = t862;
    *(uint8_t*)0x7fff001fef4a = t863;
    *(uint8_t*)0x7fff001fef49 = t864;
    *(uint64_t*)0x7fff001fef48 = v10605;

    // 0x1410fe94b: push rbp
    *(uint8_t*)0x7fff001feda7 = t865;
    *(uint8_t*)0x7fff001feda6 = t866;
    *(uint8_t*)0x7fff001feda5 = t867;
    *(uint8_t*)0x7fff001feda4 = t868;
    *(uint8_t*)0x7fff001feda3 = t869;
    *(uint8_t*)0x7fff001feda2 = t870;
    *(uint8_t*)0x7fff001feda1 = t871;
    *(uint64_t*)0x7fff001feda0 = v9526;

    // 0x1410fe95b: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fed90 = v10666;

    // 0x1410fe97b: cmp r8, rax
    *(bytes<0>*)<sym> = t872;

    // 0x1410fe97e: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fed9f = t873;
    *(uint8_t*)0x7fff001fed9f = t873;

    // 0x1410fe98e: cmp r8, rax
    *(bytes<0>*)<sym> = t874;

    // 0x1410fea46: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fed8f = t875;
    *(uint8_t*)0x7fff001fed8e = t876;
    *(uint8_t*)0x7fff001fed8d = t877;
    *(uint8_t*)0x7fff001fed8c = t878;
    *(uint8_t*)0x7fff001fed8b = t879;
    *(uint8_t*)0x7fff001fed8a = t880;
    *(uint8_t*)0x7fff001fed89 = t881;
    *(uint64_t*)0x7fff001fed88 = v10906;

    // 0x1410feae5: cmp r15, rcx
    *(bytes<0>*)<sym> = t882;

    // 0x1410feaec: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fed77 = t883;
    *(uint8_t*)0x7fff001fed76 = t884;
    *(uint8_t*)0x7fff001fed75 = t885;
    *(uint8_t*)0x7fff001fed74 = t886;
    *(uint8_t*)0x7fff001fed73 = t887;
    *(uint8_t*)0x7fff001fed72 = t888;
    *(uint8_t*)0x7fff001fed71 = t889;
    *(uint64_t*)0x7fff001fed70 = v11114;

    // 0x1410feaf4: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001fed4f = t890;
    *(uint8_t*)0x7fff001fed4e = t891;
    *(uint8_t*)0x7fff001fed4d = t892;
    *(uint8_t*)0x7fff001fed4c = t893;
    *(uint8_t*)0x7fff001fed4b = t894;
    *(uint8_t*)0x7fff001fed4a = t895;
    *(uint8_t*)0x7fff001fed49 = t896;
    *(uint64_t*)0x7fff001fed48 = v11127;

    // 0x1410feaff: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fed57 = t897;
    *(uint8_t*)0x7fff001fed56 = t898;
    *(uint8_t*)0x7fff001fed55 = t899;
    *(uint8_t*)0x7fff001fed54 = t900;
    *(uint8_t*)0x7fff001fed53 = t901;
    *(uint8_t*)0x7fff001fed52 = t902;
    *(uint8_t*)0x7fff001fed51 = t903;
    *(uint64_t*)0x7fff001fed50 = v11140;

    // 0x1410feb11: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fed47 = t904;
    *(uint8_t*)0x7fff001fed46 = t905;
    *(uint8_t*)0x7fff001fed45 = t906;
    *(uint8_t*)0x7fff001fed44 = t907;
    *(uint8_t*)0x7fff001fed43 = t908;
    *(uint8_t*)0x7fff001fed42 = t909;
    *(uint8_t*)0x7fff001fed41 = t910;
    *(uint64_t*)0x7fff001fed40 = v11155;

    // 0x1410feb1c: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v11168;

    // 0x1410feb27: mov qword ptr [rbp - 0x40], r10
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x7f;
    *(uint8_t*)0x7fff001fed64 = 0xff;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x1f;
    *(uint8_t*)0x7fff001fed61 = 0xed;
    *(uint64_t*)0x7fff001fed60 = v10679;

    // 0x1410feb2e: mov qword ptr [rbp - 0x20], r10
    *(uint8_t*)0x7fff001fed87 = t911;
    *(uint8_t*)0x7fff001fed86 = t912;
    *(uint8_t*)0x7fff001fed85 = t913;
    *(uint8_t*)0x7fff001fed84 = t914;
    *(uint8_t*)0x7fff001fed83 = t915;
    *(uint8_t*)0x7fff001fed82 = t916;
    *(uint8_t*)0x7fff001fed81 = t917;
    *(uint64_t*)0x7fff001fed80 = v11194;

    // 0x1410feb36: mov qword ptr [rax + r10], rdx
    *(uint8_t*)0x7fff001feff7 = t897;
    *(uint8_t*)0x7fff001feff6 = t898;
    *(uint8_t*)0x7fff001feff5 = t899;
    *(uint8_t*)0x7fff001feff4 = t900;
    *(uint8_t*)0x7fff001feff3 = t901;
    *(uint8_t*)0x7fff001feff2 = t902;
    *(uint8_t*)0x7fff001feff1 = t903;
    *(uint64_t*)0x7fff001feff0 = v11140;

    // 0x1410feb5f: mov qword ptr [r14 + r10], rcx
    *(uint8_t*)0x7fff001fefef = t918;
    *(uint8_t*)0x7fff001fefee = t919;
    *(uint8_t*)0x7fff001fefed = t920;
    *(uint8_t*)0x7fff001fefec = t921;
    *(uint8_t*)0x7fff001fefeb = t922;
    *(uint8_t*)0x7fff001fefea = t923;
    *(uint8_t*)0x7fff001fefe9 = t924;
    *(uint64_t*)0x7fff001fefe8 = v11181;

    // 0x1410feba2: mov qword ptr [rcx + r10], r14
    *(uint8_t*)0x7fff001fefe7 = t925;
    *(uint8_t*)0x7fff001fefe6 = t926;
    *(uint8_t*)0x7fff001fefe5 = t927;
    *(uint8_t*)0x7fff001fefe4 = t928;
    *(uint8_t*)0x7fff001fefe3 = t929;
    *(uint8_t*)0x7fff001fefe2 = t930;
    *(uint8_t*)0x7fff001fefe1 = t931;
    *(uint64_t*)0x7fff001fefe0 = v11296;

    // 0x1410feba6: mov qword ptr [rbp - 0x48], r11
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x1;
    *(uint8_t*)0x7fff001fed5b = 0x40;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x3d;
    *(uint64_t*)0x7fff001fed58 = v11153;

    // 0x1410febd5: mov qword ptr [rax + r10], rdx
    *(uint8_t*)0x140377d1f = t932;
    *(uint8_t*)0x140377d1e = t933;
    *(uint8_t*)0x140377d1d = t934;
    *(uint8_t*)0x140377d1c = t935;
    *(uint8_t*)0x140377d1b = t936;
    *(uint8_t*)0x140377d1a = t937;
    *(uint8_t*)0x140377d19 = t938;
    *(uint64_t*)0x140377d18 = v11369;

    // 0x1410fec55: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v11504;

    // 0x1410fec61: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v11521;

    // 0x1410fec69: mov qword ptr [rdi + r10], r8
    *(uint8_t*)0x7fff001fef7f = t939;
    *(uint8_t*)0x7fff001fef7e = t940;
    *(uint8_t*)0x7fff001fef7d = t941;
    *(uint8_t*)0x7fff001fef7c = t942;
    *(uint8_t*)0x7fff001fef7b = t943;
    *(uint8_t*)0x7fff001fef7a = t944;
    *(uint8_t*)0x7fff001fef79 = t945;
    *(uint64_t*)0x7fff001fef78 = v11492;

    // 0x1410fec6d: and r9d, ebx
    *(bytes<0>*)<sym> = t946;

    // 0x1410fed20: mov qword ptr [rbp - 0x20], r10
    *(uint8_t*)0x7fff001fed87 = t947;
    *(uint8_t*)0x7fff001fed86 = t948;
    *(uint8_t*)0x7fff001fed85 = t949;
    *(uint8_t*)0x7fff001fed84 = t950;
    *(uint8_t*)0x7fff001fed83 = t951;
    *(uint8_t*)0x7fff001fed82 = t952;
    *(uint8_t*)0x7fff001fed81 = t953;
    *(uint64_t*)0x7fff001fed80 = v11748;

    // 0x1410fed24: mov edx, r15d
    *(bytes<0>*)<sym> = t954;

    // 0x1410fed27: and edx, esi
    *(bytes<0>*)<sym> = t955;

    // 0x1410fed29: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fed8f = t956;
    *(uint8_t*)0x7fff001fed8e = t957;
    *(uint8_t*)0x7fff001fed8d = t958;
    *(uint8_t*)0x7fff001fed8c = t959;
    *(uint8_t*)0x7fff001fed8b = t960;
    *(uint8_t*)0x7fff001fed8a = t961;
    *(uint8_t*)0x7fff001fed89 = t962;
    *(uint64_t*)0x7fff001fed88 = v11771;

    // 0x1410fed5e: cmp r13, rcx
    *(bytes<0>*)<sym> = t963;

    // 0x1410fed8a: movzx ecx, sil
    *(bytes<0>*)<sym> = t964;
    *(bytes<0>*)<sym> = t965;

    // 0x1410fed8e: and r8d, ecx
    *(bytes<0>*)<sym> = t966;

    // 0x1410fedc8: mov qword ptr [rbp - 0x28], r15
    *(uint8_t*)0x7fff001fed7f = t967;
    *(uint8_t*)0x7fff001fed7e = t968;
    *(uint8_t*)0x7fff001fed7d = t969;
    *(uint8_t*)0x7fff001fed7c = t970;
    *(uint8_t*)0x7fff001fed7b = t971;
    *(uint8_t*)0x7fff001fed7a = t972;
    *(uint8_t*)0x7fff001fed79 = t973;
    *(uint64_t*)0x7fff001fed78 = v11292;

    // 0x1410fedcc: mov ecx, r15d
    *(bytes<0>*)<sym> = t954;

    // 0x1410feddc: mov ecx, r15d
    *(bytes<0>*)<sym> = t954;

    // 0x1410fedee: movzx ecx, cl
    *(bytes<0>*)<sym> = t974;
    *(bytes<0>*)<sym> = t975;

    // 0x1410fedf1: and ecx, 1
    *(bytes<0>*)<sym> = t976;

    // 0x1410fee3b: and r10d, 0x16d27c
    *(bytes<0>*)<sym> = t977;

    // 0x1410fee47: cmp rbx, r9
    *(bytes<0>*)<sym> = t978;

    // 0x1410fee4d: or eax, r10d
    *(bytes<0>*)<sym> = t979;

    // 0x1410fee50: cmp r9, rsi
    *(bytes<0>*)<sym> = t980;

    // 0x1410fee57: mov qword ptr [rsi], r14
    *(uint8_t*)0x7fff001fedb7 = t981;
    *(uint8_t*)0x7fff001fedb6 = t982;
    *(uint8_t*)0x7fff001fedb5 = t983;
    *(uint8_t*)0x7fff001fedb4 = t984;
    *(uint8_t*)0x7fff001fedb3 = t985;
    *(uint8_t*)0x7fff001fedb2 = t986;
    *(uint8_t*)0x7fff001fedb1 = t987;
    *(uint64_t*)0x7fff001fedb0 = v11973;

    // 0x1410fee5a: mov qword ptr [rsi + 8], r11
    *(uint8_t*)0x7fff001fedbf = t988;
    *(uint8_t*)0x7fff001fedbe = t989;
    *(uint8_t*)0x7fff001fedbd = t990;
    *(uint8_t*)0x7fff001fedbc = t991;
    *(uint8_t*)0x7fff001fedbb = t992;
    *(uint8_t*)0x7fff001fedba = t993;
    *(uint8_t*)0x7fff001fedb9 = t994;
    *(uint64_t*)0x7fff001fedb8 = v12066;

    // 0x1410fee61: adc edx, 0
    *(bytes<0>*)<sym> = t995;

    // 0x1410fee64: sub edx, eax
    *(bytes<0>*)<sym> = t996;

    // 0x1410fee66: add edx, 0xff8b693e
    *(bytes<0>*)<sym> = t997;

    // 0x1410fee81: mov qword ptr [rsi + 0x30], rax
    *(uint8_t*)0x7fff001fede7 = t998;
    *(uint8_t*)0x7fff001fede6 = t999;
    *(uint8_t*)0x7fff001fede5 = t1000;
    *(uint8_t*)0x7fff001fede4 = t1001;
    *(uint8_t*)0x7fff001fede3 = t1002;
    *(uint8_t*)0x7fff001fede2 = t1003;
    *(uint8_t*)0x7fff001fede1 = t1004;
    *(uint64_t*)0x7fff001fede0 = v12276;

    // 0x1410fee93: mov qword ptr [rsi + 0x88], rdx
    *(uint8_t*)0x7fff001fee3f = t1005;
    *(uint8_t*)0x7fff001fee3e = t1006;
    *(uint8_t*)0x7fff001fee3d = t1007;
    *(uint8_t*)0x7fff001fee3c = t1008;
    *(uint8_t*)0x7fff001fee3b = t1009;
    *(uint8_t*)0x7fff001fee3a = t1010;
    *(uint8_t*)0x7fff001fee39 = t1011;
    *(uint64_t*)0x7fff001fee38 = v12309;

    // 0x1410feebb: cmp r9, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410feecb: cmp r9, rax
    *(bytes<0>*)<sym> = v12354;

    // 0x1410feee9: mov qword ptr [r11 + 0xe8], rax
    *(uint8_t*)0x7fff001fee9f = t1012;
    *(uint8_t*)0x7fff001fee9e = t1013;
    *(uint8_t*)0x7fff001fee9d = t1014;
    *(uint8_t*)0x7fff001fee9c = t1015;
    *(uint8_t*)0x7fff001fee9b = t1016;
    *(uint8_t*)0x7fff001fee9a = t1017;
    *(uint8_t*)0x7fff001fee99 = t1018;
    *(uint64_t*)0x7fff001fee98 = v12447;

    // 0x1410fef02: mov qword ptr [r11 + 0xf0], rax
    *(uint8_t*)0x7fff001feea7 = 0x0;
    *(uint8_t*)0x7fff001feea6 = 0x0;
    *(uint8_t*)0x7fff001feea5 = 0x0;
    *(uint8_t*)0x7fff001feea4 = 0x0;
    *(uint8_t*)0x7fff001feea3 = 0x0;
    *(uint8_t*)0x7fff001feea2 = 0x0;
    *(uint8_t*)0x7fff001feea1 = 0x0;
    *(uint64_t*)0x7fff001feea0 = v12482;

    // 0x1410fef13: mov qword ptr [r11 + 0x170], r12
    *(uint8_t*)0x7fff001fef27 = t1019;
    *(uint8_t*)0x7fff001fef26 = t1020;
    *(uint8_t*)0x7fff001fef25 = t1021;
    *(uint8_t*)0x7fff001fef24 = t1022;
    *(uint8_t*)0x7fff001fef23 = t1023;
    *(uint8_t*)0x7fff001fef22 = t1024;
    *(uint8_t*)0x7fff001fef21 = t1025;
    *(uint64_t*)0x7fff001fef20 = v12513;

    // 0x1410fef49: mov qword ptr [r11 + 0x198], rdx
    *(uint8_t*)0x7fff001fef4f = t1026;
    *(uint8_t*)0x7fff001fef4e = t1027;
    *(uint8_t*)0x7fff001fef4d = t1028;
    *(uint8_t*)0x7fff001fef4c = t1029;
    *(uint8_t*)0x7fff001fef4b = t1030;
    *(uint8_t*)0x7fff001fef4a = t1031;
    *(uint8_t*)0x7fff001fef49 = t1032;
    *(uint64_t*)0x7fff001fef48 = v12565;

    // 0x1410fef7f: mov qword ptr [r11 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fef57 = t1033;
    *(uint8_t*)0x7fff001fef56 = t1034;
    *(uint8_t*)0x7fff001fef55 = t1035;
    *(uint8_t*)0x7fff001fef54 = t1036;
    *(uint8_t*)0x7fff001fef53 = t1037;
    *(uint8_t*)0x7fff001fef52 = t1038;
    *(uint8_t*)0x7fff001fef51 = t1039;
    *(uint64_t*)0x7fff001fef50 = v12628;

    // 0x140392dd5: call 0x14038d18e
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x1;
    *(uint8_t*)0x7fff001fedab = 0x40;
    *(uint8_t*)0x7fff001fedaa = 0x39;
    *(uint8_t*)0x7fff001feda9 = 0x2d;
    *(uint64_t*)0x7fff001feda8 = 0x140392dda;

    // 0x140392de2: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x1;
    *(uint8_t*)0x7fff001fef6b = 0x40;
    *(uint8_t*)0x7fff001fef6a = 0x39;
    *(uint8_t*)0x7fff001fef69 = 0x2d;
    *(uint64_t*)0x7fff001fef68 = 0x140392de6;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001fef67 = t1040;
    *(uint8_t*)0x7fff001fef66 = t1041;
    *(uint8_t*)0x7fff001fef65 = t1042;
    *(uint8_t*)0x7fff001fef64 = t1043;
    *(uint8_t*)0x7fff001fef63 = t1044;
    *(uint8_t*)0x7fff001fef62 = t1045;
    *(uint8_t*)0x7fff001fef61 = t1046;
    *(uint64_t*)0x7fff001fef60 = v12751;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fef5f = t1047;
    *(uint8_t*)0x7fff001fef5e = t1048;
    *(uint8_t*)0x7fff001fef5d = t1049;
    *(uint8_t*)0x7fff001fef5c = t1050;
    *(uint8_t*)0x7fff001fef5b = t1051;
    *(uint8_t*)0x7fff001fef5a = t1052;
    *(uint8_t*)0x7fff001fef59 = t1053;
    *(uint64_t*)0x7fff001fef58 = v12759;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fef57 = t1054;
    *(uint8_t*)0x7fff001fef56 = t1055;
    *(uint8_t*)0x7fff001fef55 = t1056;
    *(uint8_t*)0x7fff001fef54 = t1057;
    *(uint8_t*)0x7fff001fef53 = t1058;
    *(uint8_t*)0x7fff001fef52 = t1059;
    *(uint8_t*)0x7fff001fef51 = t1060;
    *(uint64_t*)0x7fff001fef50 = v12791;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fef4f = t1061;
    *(uint8_t*)0x7fff001fef4e = t1062;
    *(uint8_t*)0x7fff001fef4d = t1063;
    *(uint8_t*)0x7fff001fef4c = t1064;
    *(uint8_t*)0x7fff001fef4b = t1065;
    *(uint8_t*)0x7fff001fef4a = t1066;
    *(uint8_t*)0x7fff001fef49 = t1067;
    *(uint64_t*)0x7fff001fef48 = v12789;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x1;
    *(uint8_t*)0x7fff001fef1b = 0x40;
    *(uint8_t*)0x7fff001fef1a = 0x15;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint64_t*)0x7fff001fef18 = 0x14015000c;

    // 0x6fa61ba071220be2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1068;
    *(uint8_t*)0x0 = t1068;

    // 0x6fa61ba071220be4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1069;
    *(uint8_t*)0x0 = t1069;

    // 0x6fa61ba071220be6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1070;
    *(uint8_t*)0x0 = t1070;

    // 0x6fa61ba071220be8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1071;
    *(uint8_t*)0x0 = t1071;

    // 0x6fa61ba071220bea: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1072;
    *(uint8_t*)0x0 = t1072;

    // 0x6fa61ba071220bec: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1073;
    *(uint8_t*)0x0 = t1073;

    // 0x6fa61ba071220bee: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1074;
    *(uint8_t*)0x0 = t1074;

    // 0x6fa61ba071220bf0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1075;
    *(uint8_t*)0x0 = t1075;

    // 0x6fa61ba071220bf2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1076;
    *(uint8_t*)0x0 = t1076;

    // 0x6fa61ba071220bf4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1077;
    *(uint8_t*)0x0 = t1077;

    // 0x6fa61ba071220bf6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1078;
    *(uint8_t*)0x0 = t1078;

    // 0x6fa61ba071220bf8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1079;
    *(uint8_t*)0x0 = t1079;

    // 0x6fa61ba071220bfa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1080;
    *(uint8_t*)0x0 = t1080;

    // 0x6fa61ba071220bfc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1081;
    *(uint8_t*)0x0 = t1081;

    // 0x6fa61ba071220bfe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1082;
    *(uint8_t*)0x0 = t1082;

    // 0x6fa61ba071220c00: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1083;
    *(uint8_t*)0x0 = t1083;

    // 0x6fa61ba071220c02: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1084;
    *(uint8_t*)0x0 = t1084;

    // 0x6fa61ba071220c04: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1085;
    *(uint8_t*)0x0 = t1085;

    // 0x6fa61ba071220c06: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1086;
    *(uint8_t*)0x0 = t1086;

    // 0x6fa61ba071220c08: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1087;
    *(uint8_t*)0x0 = t1087;

    // 0x6fa61ba071220c0a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1088;
    *(uint8_t*)0x0 = t1088;

    // 0x6fa61ba071220c0c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1089;
    *(uint8_t*)0x0 = t1089;

    // 0x6fa61ba071220c0e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1090;
    *(uint8_t*)0x0 = t1090;

    // 0x6fa61ba071220c10: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1091;
    *(uint8_t*)0x0 = t1091;

    // 0x6fa61ba071220c12: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1092;
    *(uint8_t*)0x0 = t1092;

    // 0x6fa61ba071220c14: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1093;
    *(uint8_t*)0x0 = t1093;

    // 0x6fa61ba071220c16: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1094;
    *(uint8_t*)0x0 = t1094;

    // 0x6fa61ba071220c18: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1095;
    *(uint8_t*)0x0 = t1095;

    // 0x6fa61ba071220c1a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1096;
    *(uint8_t*)0x0 = t1096;

    // 0x6fa61ba071220c1c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1097;
    *(uint8_t*)0x0 = t1097;

    // 0x6fa61ba071220c1e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1098;
    *(uint8_t*)0x0 = t1098;

    // 0x6fa61ba071220c20: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1099;
    *(uint8_t*)0x0 = t1099;

    // 0x6fa61ba071220c22: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1100;
    *(uint8_t*)0x0 = t1100;

    // 0x6fa61ba071220c24: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1101;
    *(uint8_t*)0x0 = t1101;

    // 0x6fa61ba071220c26: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1102;
    *(uint8_t*)0x0 = t1102;

    // 0x6fa61ba071220c28: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1103;
    *(uint8_t*)0x0 = t1103;

    // 0x6fa61ba071220c2a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1104;
    *(uint8_t*)0x0 = t1104;

    // 0x6fa61ba071220c2c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1105;
    *(uint8_t*)0x0 = t1105;

    // 0x6fa61ba071220c2e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1106;
    *(uint8_t*)0x0 = t1106;

    // 0x6fa61ba071220c30: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1107;
    *(uint8_t*)0x0 = t1107;

    // 0x6fa61ba071220c32: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1108;
    *(uint8_t*)0x0 = t1108;
```
