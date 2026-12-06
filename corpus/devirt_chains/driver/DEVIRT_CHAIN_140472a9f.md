# Devirtualized pseudocode — chain driver_140472a9f

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140472a9f` |
| seed | `0x2c513b677ddb8c71` |
| insns_emulated | `4000` |
| expected_insns | `2084` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd25444` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1956 |
| raw mem_writes | 5648 |
| stmts after lifting | 4050 |
| constant-only writes before fold | 2139 |
| constant-only writes after fold  | 2139 |
| byte-stores coalesced | 208 |
| stmts killed by DCE | 1431 |
| CSE duplicate RHS avoided | 71 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 2.43 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd25446
```

## CSE common sub-expressions

```
    t1 = (v2905 ^ v2903)
    t2 = (v2907 * v2903)
    t3 = (v2918 >> 0x3c)
    t4 = (v2927 >> 0x20)
    t5 = (v2929 >> (zext<64>(extract<7:0>(v2920)) & 0x3f))
    t6 = (v2936 ^ v2914)
    t7 = (v2952 ^ v2950)
    t8 = (v2954 * v2950)
    t9 = (v2965 >> 0x3c)
   t10 = (v2974 >> 0x20)
   t11 = (v2976 >> (zext<64>(extract<7:0>(v2967)) & 0x3f))
   t12 = (v2943 * v2903)
   t13 = (v2983 ^ v2961)
   t14 = (v2994 * v2950)
   t15 = (v2990 ^ v3001)
   t16 = (v3014 ^ v3012)
   t17 = (v3016 * v3012)
   t18 = (v3027 >> 0x3c)
   t19 = (v3036 >> 0x20)
   t20 = (v3038 >> (zext<64>(extract<7:0>(v3029)) & 0x3f))
   t21 = (v3052 ^ v3005)
   t22 = (v3045 ^ v3023)
   t23 = (v3061 * v3012)
   t24 = (v3068 ^ v3001)
   t25 = (v3079 ^ v3072)
   t26 = (v3081 | v3054)
   t27 = (v3097 ^ v3095)
   t28 = (v3099 * v3095)
   t29 = (v3110 >> 0x3c)
   t30 = (v3119 >> 0x20)
   t31 = (v3121 >> (zext<64>(extract<7:0>(v3112)) & 0x3f))
   t32 = (v3128 ^ v3106)
   t33 = (v3135 * v3095)
   t34 = (v3142 ^ v3001)
   t35 = (v3185 + v2055)
   t36 = (v3212 ^ v3166)
   t37 = (v3214 | v3088)
   t38 = (v3430 >> 0x2c)
   t39 = (v3439 >> 0x16)
   t40 = zext<?>(v3450)
   t41 = concat(0x0, ((v3471 == 0) ? 0x1 : 0x0))
   t42 = zext<?>(v3475)
   t43 = zext<?>(v3486)
   t44 = concat(0x0, ((v3514 == 0) ? 0x1 : 0x0))
   t45 = concat(0x0, ((v3514 == 1) ? 0x1 : 0x0))
   t46 = zext<?>(v3520)
   t47 = zext<?>(v3528)
   t48 = zext<?>(v3538)
   t49 = zext<?>(v3560)
   t50 = concat(0x0, ((v3577 == 1) ? 0x1 : 0x0))
   t51 = zext<?>(v3585)
   t52 = zext<?>(v3588)
   t53 = concat(0x0, ((v3609 == 1) ? 0x1 : 0x0))
   t54 = zext<?>(v3613)
   t55 = zext<?>(v3621)
   t56 = zext<?>(v3630)
   t57 = zext<?>(v3639)
   t58 = zext<?>(v3647)
   t59 = (v3655 >> 0x3f)
   t60 = zext<?>(v3664)
   t61 = concat(extract<63:8>(v3665), (extract<7:0>(v3657) & extract<7:0>(v3647)))
   t62 = concat(extract<63:8>(v3665), ((extract<7:0>(v3657) & extract<7:0>(v3647)) ^ extract<7:0>(v3647)))
   t63 = concat(extract<63:8>(v3665), (((extract<7:0>(v3657) & extract<7:0>(v3647)) ^ extract<7:0>(v3647)) ^ 0x1))
   t64 = concat(extract<63:8>(v3665), ((((extract<7:0>(v3657) & extract<7:0>(v3647)) ^ extract<7:0>(v3647)) ^ 0x1) & ((v3255 == 0) ? 0x1 : 0x0)))
   t65 = concat(extract<63:8>(v3657), (extract<7:0>(v3657) & ((((extract<7:0>(v3657) & extract<7:0>(v3647)) ^ extract<7:0>(v3647)) ^ 0x1) & ((v3255 == 0) ? 0x1 : 0x0))))
   t66 = concat(extract<63:8>(v3657), ((extract<7:0>(v3657) & ((((extract<7:0>(v3657) & extract<7:0>(v3647)) ^ extract<7:0>(v3647)) ^ 0x1) & ((v3255 == 0) ? 0x1 : 0x0))) ^ ((((extract<7:0>(v3657) & extract<7:0>(v3647)) ^ extract<7:0>(v3647)) ^ 0x1) & ((v3255 == 0) ? 0x1 : 0x0))))
   t67 = zext<?>(v3710)
   t68 = (v3713 * v3711)
   t69 = (v3721 - v3715)
   t70 = (v3737 + v3715)
   t71 = (v3745 + v3755)
   t72 = (v3853 * v3719)
   t73 = (v3861 - v3857)
   t74 = (v3857 + v3821)
   t75 = (v3921 * v3855)
   t76 = (v3929 - v3923)
   t77 = (v3945 + v3923)
   t78 = (v3953 + v3961)
   t79 = (v4021 * v3927)
   t80 = (v4061 - v4023)
   t81 = (v4077 + v4023)
   t82 = (v4085 + v4093)
   t83 = (v4522 * v4514)
   t84 = (v4514 - v4524)
   t85 = (v4670 - v4524)
   t86 = (v4672 - v4497)
   t87 = (v4680 - v4666)
   t88 = (v4688 + v4696)
   t89 = (v4708 + v4524)
   t90 = (v4716 + v4666)
   t91 = (v4724 + v4734)
   t92 = (v4815 * v4805)
   t93 = (v4805 - v4817)
   t94 = (v2855 - v4817)
   t95 = (v4845 - v4788)
   t96 = (v4853 - v4841)
   t97 = (v4861 + v4803)
   t98 = (v4877 + v4817)
   t99 = (v4885 + v4841)
  t100 = (v4893 + v4901)
  t101 = (v5374 * v4813)
  t102 = (v5461 - v5386)
  t103 = (v5445 - v5386)
  t104 = (v5488 - v5484)
  t105 = (v5506 + v5496)
  t106 = (v5898 - v5386)
  t107 = (v5900 - v5504)
  t108 = (v5992 + v5929)
  t109 = (v6236 + v5386)
  t110 = (v6254 - v6246)
  t111 = (v6410 - v5386)
  t112 = (v6417 - v5504)
  t113 = (v6441 - v6277)
  t114 = (v6457 + v6449)
  t115 = (v6246 + v3268)
  t116 = (v6467 + v6277)
  t117 = (v6483 + v6475)
  t118 = (v6557 - v6550)
  t119 = (v6569 | v6571)
  t120 = (v6573 * v6559)
  t121 = (v6595 - v6550)
  t122 = (v6550 + v6591)
  t123 = (v6597 - v6591)
  t124 = (v6559 - v6591)
  t125 = (v6680 + v6635)
  t126 = (v6716 - v6718)
  t127 = (v6728 | v6567)
  t128 = (v6720 * v6749)
  t129 = (v6756 + v6718)
  t130 = (v6781 - v6783)
  t131 = (v6785 * v6749)
  t132 = (v6793 + v6783)
  t133 = (v6832 - v6826)
  t134 = (v6848 + v6826)
  t135 = zext<?>(v6883)
  t136 = zext<?>(v6891)
  t137 = zext<?>(v6896)
  t138 = zext<?>(v6916)
  t139 = zext<?>(v6924)
  t140 = (v6934 >> 0x16)
  t141 = zext<?>(v6961)
  t142 = zext<?>(v6964)
  t143 = concat(0x0, (((~(v6981) & ~(v6985)) == 1) ? 0x1 : 0x0))
  t144 = concat(0x0, (((~(v6998) & ~(v7002)) == 1) ? 0x1 : 0x0))
  t145 = zext<?>(v7006)
  t146 = zext<?>(v7017)
  t147 = zext<?>(v7025)
  t148 = zext<?>(v7034)
  t149 = zext<?>(v7043)
  t150 = (v7035 << 0x16)
  t151 = (v6925 | v7051)
  t152 = (v6881 >> 0x2c)
  t153 = zext<?>(v7081)
  t154 = concat(0x0, (((~(v7098) & ~(v7102)) == 1) ? 0x1 : 0x0))
  t155 = zext<?>(v7106)
  t156 = concat(0x0, ((v7127 == 1) ? 0x1 : 0x0))
  t157 = zext<?>(v7131)
  t158 = zext<?>(v7139)
  t159 = concat(0x0, (((~(v7156) & ~(v7160)) == 1) ? 0x1 : 0x0))
  t160 = zext<?>(v7187)
  t161 = zext<?>(v7196)
  t162 = concat(0x0, ((v7217 == 1) ? 0x1 : 0x0))
  t163 = zext<?>(v7221)
  t164 = zext<?>(v7229)
  t165 = zext<?>(v7237)
  t166 = zext<?>(v7246)
  t167 = zext<?>(v7255)
  t168 = zext<?>(v7264)
  t169 = (v7273 & v7058)
  t170 = (v7265 << 0x2c)
  t171 = (v7275 | v7282)
  t172 = (v7296 - v7289)
  t173 = (v7298 * v6749)
  t174 = (v7306 + v7289)
  t175 = (v6749 * v3193)
  t176 = (v7320 + v3813)
  t177 = (v7341 - v7166)
  t178 = concat(extract<63:8>(v7318), 0x1)
  t179 = zext<?>(v7469)
  t180 = (v7470 | v6673)
  t181 = (v7477 * v7343)
  t182 = (v7484 + v7166)
  t183 = (v7630 * v3927)
  t184 = -(v7638)
  t185 = (v7650 + v7642)
  t186 = (v7642 - v7660)
  t187 = (v7672 + v7664)
  t188 = (v7694 + v7686)
  t189 = (v7716 + v7708)
  t190 = (v7708 - v7726)
  t191 = (v7738 + v7730)
  t192 = (v7752 + v7638)
  t193 = (v7760 + v7660)
  t194 = (v7784 + v7726)
  t195 = (v7800 + v7360)
  t196 = (v7816 + v7808)
  t197 = concat(extract<63:8>(v7360), 0x0)
  t198 = (v8297 * v7874)
  t199 = (v8350 * v8228)
  t200 = (v9897 ^ v9893)
  t201 = (v9899 * v9893)
  t202 = (v9910 >> 0x3c)
  t203 = (v9919 >> 0x20)
  t204 = (v9921 >> (zext<64>(extract<7:0>(v9912)) & 0x3f))
  t205 = (v9928 ^ v9906)
  t206 = (v9953 * v9893)
  t207 = (v9966 ^ v9964)
  t208 = (v9968 * v9964)
  t209 = (v9979 >> 0x3c)
  t210 = (v9988 >> 0x20)
  t211 = (v9990 >> (zext<64>(extract<7:0>(v9981)) & 0x3f))
  t212 = (v9997 ^ v9975)
  t213 = (v10004 * v9964)
  t214 = (v10011 ^ v9960)
  t215 = (v10022 ^ v10015)
  t216 = (v10033 ^ v10031)
  t217 = (v10035 * v10031)
  t218 = (v10046 >> 0x3c)
  t219 = (v10055 >> 0x20)
  t220 = (v10057 >> (zext<64>(extract<7:0>(v10048)) & 0x3f))
  t221 = (v10064 ^ v10042)
  t222 = (v10071 * v10031)
  t223 = (v10078 ^ v9960)
  t224 = (v10091 ^ v10089)
  t225 = (v10095 * v10089)
  t226 = (v10106 >> 0x3c)
  t227 = (v10115 >> 0x20)
  t228 = (v10117 >> (zext<64>(extract<7:0>(v10108)) & 0x3f))
  t229 = (v10131 ^ v10082)
  t230 = (v10133 | v10024)
  t231 = (v10124 ^ v10102)
  t232 = (v10147 * v10089)
  t233 = (v10154 ^ v9960)
  t234 = (v10165 ^ v10158)
  t235 = (v10167 | v10140)
  t236 = concat(0x0, ((v10235 == 1) ? 0x1 : 0x0))
  t237 = (v10241 ^ v10239)
  t238 = (v10243 * v10239)
  t239 = (v10254 >> 0x3c)
  t240 = (v10263 >> 0x20)
  t241 = (v10265 >> (zext<64>(extract<7:0>(v10256)) & 0x3f))
  t242 = zext<?>(v10279)
  t243 = (v10272 ^ v10250)
  t244 = (v10298 * v10239)
  t245 = (v10305 ^ v9960)
  t246 = (v10309 - v10316)
  t247 = (v10332 + v10324)
  t248 = (v10334 * v10280)
  t249 = (v10342 + v10316)
  t250 = (v10647 - v10354)
  t251 = (v10767 - v10354)
  t252 = (v10774 - v10672)
  t253 = (v10812 + v10793)
  t254 = (v10967 + v10649)
  t255 = (v10977 - v10969)
  t256 = concat(extract<63:8>(v10672), 0x0)
  t257 = (v11282 - v10354)
  t258 = (v11284 - v10672)
  t259 = (v11316 + v11308)
  t260 = (v10969 + v7861)
  t261 = (v11342 + v11334)
  t262 = (v11438 | v10191)
  t263 = (v11449 * v11440)
  t264 = -(v11463)
  t265 = (v11551 - v11463)
  t266 = (v11541 - v11584)
  t267 = (v11559 - v11584)
  t268 = (v11567 + v11584)
  t269 = (v11659 - v11657)
  t270 = (v11677 - v11675)
  t271 = (v11679 * v11461)
  t272 = (v11661 - v11702)
  t273 = (v11718 - v11675)
  t274 = (v11720 - v11698)
  t275 = (v11698 + v11675)
  t276 = (v11710 - v11777)
  t277 = (v11736 + v11777)
  t278 = concat(extract<63:8>(v11777), 0x0)
  t279 = concat(extract<63:8>(v11777), 0x56)
  t280 = zext<?>(v11856)
  t281 = (v11931 * v11921)
  t282 = -(v11938)
  t283 = (v11921 - v11938)
  t284 = (v11968 + v11976)
  t285 = (v11960 - v11976)
  t286 = zext<?>(v12023)
  t287 = zext<?>(v12031)
  t288 = zext<?>(v12057)
  t289 = (v12072 >> 0x1e)
  t290 = zext<?>(v12101)
  t291 = zext<?>(v12104)
  t292 = concat(0x0, (((~(v12121) & ~(v12125)) == 1) ? 0x1 : 0x0))
  t293 = concat(0x0, (((~(v12138) & ~(v12142)) == 1) ? 0x1 : 0x0))
  t294 = zext<?>(v12146)
  t295 = zext<?>(v12157)
  t296 = zext<?>(v12166)
  t297 = (v12167 << 0x1e)
  t298 = zext<?>(v12191)
  t299 = zext<?>(v12199)
  t300 = (v12207 >> 0x3c)
  t301 = concat(0x0, extract<7:0>(v12209))
  t302 = concat(0x0, (((~(v12236) & ~(v12240)) == 1) ? 0x1 : 0x0))
  t303 = zext<?>(v12244)
  t304 = concat(extract<63:8>(v12245), ((v12258 == 1) ? 0x1 : 0x0))
  t305 = concat(0x0, ((((~(v12121) & ~(v12125)) == 1) ? 0x1 : 0x0) & ((v12258 == 1) ? 0x1 : 0x0)))
  t306 = concat(0x0, (((((~(v12121) & ~(v12125)) == 1) ? 0x1 : 0x0) & ((v12258 == 1) ? 0x1 : 0x0)) | (((~(v12236) & ~(v12240)) == 1) ? 0x1 : 0x0)))
  t307 = concat(extract<63:8>(v12245), (((~(v12278) & ~(v12282)) == 1) ? 0x1 : 0x0))
  t308 = zext<?>(v12286)
  t309 = zext<?>(v12295)
  t310 = concat(extract<63:8>(v12192), ((v12309 == 1) ? 0x1 : 0x0))
  t311 = concat(0x0, (extract<7:0>(v12209) + (((((~(v12121) & ~(v12125)) == 1) ? 0x1 : 0x0) & ((v12258 == 1) ? 0x1 : 0x0)) | (((~(v12236) & ~(v12240)) == 1) ? 0x1 : 0x0))))
  t312 = concat(0x0, ((((~(v12138) & ~(v12142)) == 1) ? 0x1 : 0x0) & ((v12309 == 1) ? 0x1 : 0x0)))
  t313 = concat(0x0, (((((~(v12138) & ~(v12142)) == 1) ? 0x1 : 0x0) & ((v12309 == 1) ? 0x1 : 0x0)) | (((~(v12278) & ~(v12282)) == 1) ? 0x1 : 0x0)))
  t314 = concat(0x0, ((((((~(v12138) & ~(v12142)) == 1) ? 0x1 : 0x0) & ((v12309 == 1) ? 0x1 : 0x0)) | (((~(v12278) & ~(v12282)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v12209)))
  t315 = concat(0x0, ((extract<7:0>(v12209) + (((((~(v12121) & ~(v12125)) == 1) ? 0x1 : 0x0) & ((v12258 == 1) ? 0x1 : 0x0)) | (((~(v12236) & ~(v12240)) == 1) ? 0x1 : 0x0))) - ((((((~(v12138) & ~(v12142)) == 1) ? 0x1 : 0x0) & ((v12309 == 1) ? 0x1 : 0x0)) | (((~(v12278) & ~(v12282)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v12209))))
  t316 = (v12359 & v12184)
  t317 = zext<?>(v12369)
  t318 = (v12370 << 0x3c)
  t319 = (v12361 | v12372)
  t320 = (v12397 - v12388)
  t321 = (v12407 - v12379)
  t322 = (v12440 - v12432)
  t323 = (v12442 * v11461)
  t324 = (v12456 & v12454)
  t325 = (v12465 & v12454)
  t326 = (v12483 >> 0x22)
  t327 = zext<?>(v12494)
  t328 = zext<?>(v12510)
  t329 = (v12454 & v12399)
  t330 = zext<?>(v12534)
  t331 = (v12535 << 0x22)
  t332 = (v12543 | v12519)
  t333 = (v12557 - v12432)
  t334 = (v12559 - v12450)
  t335 = (v12432 + v12450)
  t336 = (v12579 + v12575)
  t337 = (v12395 & v12589)
  t338 = (v12607 >> 0x27)
  t339 = zext<?>(v12625)
  t340 = zext<?>(v12641)
  t341 = (v12399 & v12589)
  t342 = zext<?>(v12665)
  t343 = (v12650 - v12432)
  t344 = (v12666 << 0x27)
  t345 = (v12674 + v12682)
  t346 = (v12689 - v12450)
  t347 = (v12713 - v12705)
  t348 = (v12697 - v12575)
  t349 = (v12715 - v12575)
  t350 = (v11657 - v12550)
  t351 = (v13112 | v13114)
  t352 = (v13134 * v13143)
  t353 = (v13157 - v13151)
  t354 = (v13143 - v13151)
  t355 = (v13232 - v7933)
  t356 = (v13234 - v8459)
  t357 = (v13250 + v13242)
  t358 = concat(extract<63:8>(v13242), 0x56)
  t359 = concat(extract<63:8>(v13242), 0x57)
  t360 = (v13287 + v8487)
  t361 = (v13456 * v13110)
  t362 = -(v13470)
  t363 = (v13492 - v13466)
  t364 = (v13500 - v13486)
  t365 = (v13508 + v13486)
  t366 = (v13555 + v7861)
  t367 = (v13587 + v13585)
  t368 = (v13656 * v10280)
  t369 = (v13646 - v13664)
  t370 = (v13676 + v13668)
  t371 = (v13668 - v13686)
  t372 = (v13698 + v13690)
  t373 = (v13720 + v13712)
  t374 = (v13742 + v13734)
  t375 = (v13764 + v13664)
  t376 = (v13772 + v13686)
  t377 = (v13812 + v13804)
  t378 = (v13814 + v12974)
  t379 = (v13996 * v13994)
  t380 = (v14002 >> 0x20)
  t381 = (v14011 >> 0x3c)
  t382 = (v14004 >> (zext<64>(extract<7:0>(v14013)) & 0x3f))
  t383 = (v14020 ^ v13998)
  t384 = (v14029 * v13994)
  t385 = (v14036 ^ v13990)
  t386 = (v13992 << 0x30)
  t387 = (v14047 | v13886)
  t388 = (v14061 * v14040)
  t389 = -(v14063)
  t390 = (v14079 * v14040)
  t391 = (v14085 ^ v13990)
  t392 = (v14087 ^ v14081)
  t393 = (v14101 * v14040)
  t394 = (v14107 - v14103)
  t395 = extract<63:56>(v2048)
  t396 = extract<55:48>(v2048)
  t397 = extract<47:40>(v2048)
  t398 = extract<39:32>(v2048)
  t399 = extract<31:24>(v2048)
  t400 = extract<23:16>(v2048)
  t401 = extract<15:8>(v2048)
  t402 = extract<63:56>(v2050)
  t403 = extract<55:48>(v2050)
  t404 = extract<47:40>(v2050)
  t405 = extract<39:32>(v2050)
  t406 = extract<31:24>(v2050)
  t407 = extract<23:16>(v2050)
  t408 = extract<15:8>(v2050)
  t409 = extract<63:56>(v2054)
  t410 = extract<55:48>(v2054)
  t411 = extract<47:40>(v2054)
  t412 = extract<39:32>(v2054)
  t413 = extract<31:24>(v2054)
  t414 = extract<23:16>(v2054)
  t415 = extract<15:8>(v2054)
  t416 = extract<63:56>(v2058)
  t417 = extract<55:48>(v2058)
  t418 = extract<47:40>(v2058)
  t419 = extract<39:32>(v2058)
  t420 = extract<31:24>(v2058)
  t421 = extract<23:16>(v2058)
  t422 = extract<15:8>(v2058)
  t423 = extract<63:56>(v2056)
  t424 = extract<55:48>(v2056)
  t425 = extract<47:40>(v2056)
  t426 = extract<39:32>(v2056)
  t427 = extract<31:24>(v2056)
  t428 = extract<23:16>(v2056)
  t429 = extract<15:8>(v2056)
  t430 = extract<63:56>(v2051)
  t431 = extract<55:48>(v2051)
  t432 = extract<47:40>(v2051)
  t433 = extract<39:32>(v2051)
  t434 = extract<31:24>(v2051)
  t435 = extract<23:16>(v2051)
  t436 = extract<15:8>(v2051)
  t437 = extract<63:56>(v2053)
  t438 = extract<55:48>(v2053)
  t439 = extract<47:40>(v2053)
  t440 = extract<39:32>(v2053)
  t441 = extract<31:24>(v2053)
  t442 = extract<23:16>(v2053)
  t443 = extract<15:8>(v2053)
  t444 = extract<63:56>(v2055)
  t445 = extract<55:48>(v2055)
  t446 = extract<47:40>(v2055)
  t447 = extract<39:32>(v2055)
  t448 = extract<31:24>(v2055)
  t449 = extract<23:16>(v2055)
  t450 = extract<15:8>(v2055)
  t451 = extract<63:56>(v2057)
  t452 = extract<55:48>(v2057)
  t453 = extract<47:40>(v2057)
  t454 = extract<39:32>(v2057)
  t455 = extract<31:24>(v2057)
  t456 = extract<23:16>(v2057)
  t457 = extract<15:8>(v2057)
  t458 = extract<63:56>(v2403)
  t459 = extract<55:48>(v2403)
  t460 = extract<47:40>(v2403)
  t461 = extract<39:32>(v2403)
  t462 = extract<31:24>(v2403)
  t463 = extract<23:16>(v2403)
  t464 = extract<15:8>(v2403)
  t465 = extract<63:56>(v2059)
  t466 = extract<55:48>(v2059)
  t467 = extract<47:40>(v2059)
  t468 = extract<39:32>(v2059)
  t469 = extract<31:24>(v2059)
  t470 = extract<23:16>(v2059)
  t471 = extract<15:8>(v2059)
  t472 = extract<63:56>(v2049)
  t473 = extract<55:48>(v2049)
  t474 = extract<47:40>(v2049)
  t475 = extract<39:32>(v2049)
  t476 = extract<31:24>(v2049)
  t477 = extract<23:16>(v2049)
  t478 = extract<15:8>(v2049)
  t479 = extract<63:56>(v3193)
  t480 = extract<55:48>(v3193)
  t481 = extract<47:40>(v3193)
  t482 = extract<39:32>(v3193)
  t483 = extract<31:24>(v3193)
  t484 = extract<23:16>(v3193)
  t485 = extract<15:8>(v3193)
  t486 = extract<63:56>(v3281)
  t487 = extract<55:48>(v3281)
  t488 = extract<47:40>(v3281)
  t489 = extract<39:32>(v3281)
  t490 = extract<31:24>(v3281)
  t491 = extract<23:16>(v3281)
  t492 = extract<15:8>(v3281)
  t493 = extract<63:56>(v3294)
  t494 = extract<55:48>(v3294)
  t495 = extract<47:40>(v3294)
  t496 = extract<39:32>(v3294)
  t497 = extract<31:24>(v3294)
  t498 = extract<23:16>(v3294)
  t499 = extract<15:8>(v3294)
  t500 = extract<63:56>(v3320)
  t501 = extract<55:48>(v3320)
  t502 = extract<47:40>(v3320)
  t503 = extract<39:32>(v3320)
  t504 = extract<31:24>(v3320)
  t505 = extract<23:16>(v3320)
  t506 = extract<15:8>(v3320)
  t507 = extract<63:56>(v3346)
  t508 = extract<55:48>(v3346)
  t509 = extract<47:40>(v3346)
  t510 = extract<39:32>(v3346)
  t511 = extract<31:24>(v3346)
  t512 = extract<23:16>(v3346)
  t513 = extract<15:8>(v3346)
  t514 = extract<63:56>(v3359)
  t515 = extract<55:48>(v3359)
  t516 = extract<47:40>(v3359)
  t517 = extract<39:32>(v3359)
  t518 = extract<31:24>(v3359)
  t519 = extract<23:16>(v3359)
  t520 = extract<15:8>(v3359)
  t521 = extract<63:56>(v3372)
  t522 = extract<55:48>(v3372)
  t523 = extract<47:40>(v3372)
  t524 = extract<39:32>(v3372)
  t525 = extract<31:24>(v3372)
  t526 = extract<23:16>(v3372)
  t527 = extract<15:8>(v3372)
  t528 = extract<63:56>(v3385)
  t529 = extract<55:48>(v3385)
  t530 = extract<47:40>(v3385)
  t531 = extract<39:32>(v3385)
  t532 = extract<31:24>(v3385)
  t533 = extract<23:16>(v3385)
  t534 = extract<15:8>(v3385)
  t535 = extract<63:56>(v3398)
  t536 = extract<55:48>(v3398)
  t537 = extract<47:40>(v3398)
  t538 = extract<39:32>(v3398)
  t539 = extract<31:24>(v3398)
  t540 = extract<23:16>(v3398)
  t541 = extract<15:8>(v3398)
  t542 = -(extract<31:0>(v2792))
  t543 = (v3450 & 0x3fffff)
  t544 = (extract<31:0>(v3441) + extract<31:0>(v3473))
  t545 = -(v3475)
  t546 = (v3486 & 0x3fffff)
  t547 = (extract<31:0>(v3518) & extract<31:0>(v3473))
  t548 = (v3520 | extract<31:0>(v3516))
  t549 = (0x3 - extract<31:0>(v3448))
  t550 = extract<63:56>(v3448)
  t551 = extract<55:48>(v3448)
  t552 = extract<47:40>(v3448)
  t553 = extract<39:32>(v3448)
  t554 = extract<31:24>(v3448)
  t555 = extract<23:16>(v3448)
  t556 = extract<15:8>(v3448)
  t557 = (v3538 & 0x3fffff)
  t558 = (v3560 - 0x3)
  t559 = extract<31:0>(v3583)
  t560 = (v3585 - v3475)
  t561 = (v3588 & 0x3fffff)
  t562 = (extract<31:0>(v3611) & extract<31:0>(v3583))
  t563 = (v3528 + extract<31:0>(v3432))
  t564 = (v3613 - v3621)
  t565 = (v3630 >> 0x13)
  t566 = (v3639 & 0x1)
  t567 = extract<31:0>(v3657)
  t568 = ((extract<7:0>(v3657) & ((((extract<7:0>(v3657) & extract<7:0>(v3647)) ^ extract<7:0>(v3647)) ^ 0x1) & ((v3255 == 0) ? 0x1 : 0x0))) ^ ((((extract<7:0>(v3657) & extract<7:0>(v3647)) ^ extract<7:0>(v3647)) ^ 0x1) & ((v3255 == 0) ? 0x1 : 0x0)))
  t569 = zext<?>(v3709)
  t570 = extract<63:56>(v3927)
  t571 = extract<55:48>(v3927)
  t572 = extract<47:40>(v3927)
  t573 = extract<39:32>(v3927)
  t574 = extract<31:24>(v3710)
  t575 = extract<23:16>(v3710)
  t576 = extract<15:8>(v3710)
  t577 = extract<63:56>(v4738)
  t578 = extract<55:48>(v4738)
  t579 = extract<47:40>(v4738)
  t580 = extract<39:32>(v4738)
  t581 = extract<31:24>(v4738)
  t582 = extract<23:16>(v4738)
  t583 = extract<15:8>(v4738)
  t584 = extract<63:56>(v4905)
  t585 = extract<55:48>(v4905)
  t586 = extract<47:40>(v4905)
  t587 = extract<39:32>(v4905)
  t588 = extract<31:24>(v4905)
  t589 = extract<23:16>(v4905)
  t590 = extract<15:8>(v4905)
  t591 = extract<63:56>(v5504)
  t592 = extract<55:48>(v5504)
  t593 = extract<47:40>(v5504)
  t594 = extract<39:32>(v5504)
  t595 = extract<31:24>(v5504)
  t596 = extract<23:16>(v5504)
  t597 = extract<15:8>(v5504)
  t598 = extract<63:56>(v6510)
  t599 = extract<55:48>(v6510)
  t600 = extract<47:40>(v6510)
  t601 = extract<39:32>(v6510)
  t602 = extract<31:24>(v6510)
  t603 = extract<23:16>(v6510)
  t604 = extract<15:8>(v6510)
  t605 = extract<63:56>(v6573)
  t606 = extract<55:48>(v6573)
  t607 = extract<47:40>(v6573)
  t608 = extract<39:32>(v6573)
  t609 = extract<31:24>(v6573)
  t610 = extract<23:16>(v6573)
  t611 = extract<15:8>(v6573)
  t612 = extract<63:56>(v6697)
  t613 = extract<55:48>(v6697)
  t614 = extract<47:40>(v6697)
  t615 = extract<39:32>(v6697)
  t616 = extract<31:24>(v6697)
  t617 = extract<23:16>(v6697)
  t618 = extract<15:8>(v6697)
  t619 = extract<63:56>(v6760)
  t620 = extract<55:48>(v6760)
  t621 = extract<47:40>(v6760)
  t622 = extract<39:32>(v6760)
  t623 = extract<31:24>(v6760)
  t624 = extract<23:16>(v6760)
  t625 = extract<15:8>(v6760)
  t626 = extract<63:56>(v6860)
  t627 = extract<55:48>(v6860)
  t628 = extract<47:40>(v6860)
  t629 = extract<39:32>(v6860)
  t630 = extract<31:24>(v6860)
  t631 = extract<23:16>(v6860)
  t632 = extract<15:8>(v6860)
  t633 = (0x3c13fe62 | extract<31:0>(v6881))
  t634 = extract<31:0>((v6544 + v6881))
  t635 = (v6891 - v6883)
  t636 = (v6891 & 0x3fffff)
  t637 = (v6896 & 0x3fffff)
  t638 = extract<31:0>((v6945 + v6936))
  t639 = (0xf5ac70f0 | extract<31:0>(v6936))
  t640 = (0x13fe62 - v6916)
  t641 = (v6924 - v6916)
  t642 = (v6961 + extract<31:0>(v6987))
  t643 = (v7006 & 0x3fffff)
  t644 = (v7006 - v6964)
  t645 = (v7025 - extract<31:0>(v7004))
  t646 = (0x3fffff & v7034)
  t647 = (0xb63d6 | extract<31:0>(v7065))
  t648 = (0x2c70f0 - v7017)
  t649 = (extract<31:0>(v6936) + extract<31:0>(v6987))
  t650 = (v7106 & 0x3fffff)
  t651 = (extract<31:0>(v7129) & extract<31:0>(v6987))
  t652 = (v7131 | extract<31:0>(v7104))
  t653 = (v7043 - v7017)
  t654 = (v6964 + extract<31:0>(v7004))
  t655 = -(v7187)
  t656 = (v7196 & 0x3fffff)
  t657 = (extract<31:0>(v7219) & extract<31:0>(v7004))
  t658 = (v7221 | extract<31:0>(v7168))
  t659 = (v7229 + v7081)
  t660 = (0xb63d6 + extract<31:0>(v7065))
  t661 = (v7246 + v7139)
  t662 = (v7255 - v7237)
  t663 = extract<63:56>(v7360)
  t664 = extract<55:48>(v7360)
  t665 = extract<47:40>(v7360)
  t666 = extract<39:32>(v7360)
  t667 = extract<31:24>(v7360)
  t668 = extract<23:16>(v7360)
  t669 = extract<15:8>(v7360)
  t670 = extract<63:56>(v7373)
  t671 = extract<55:48>(v7373)
  t672 = extract<47:40>(v7373)
  t673 = extract<39:32>(v7373)
  t674 = extract<31:24>(v7373)
  t675 = extract<23:16>(v7373)
  t676 = extract<15:8>(v7373)
  t677 = extract<63:56>(v7386)
  t678 = extract<55:48>(v7386)
  t679 = extract<47:40>(v7386)
  t680 = extract<39:32>(v7386)
  t681 = extract<31:24>(v7386)
  t682 = extract<23:16>(v7386)
  t683 = extract<15:8>(v7386)
  t684 = extract<63:56>(v6797)
  t685 = extract<55:48>(v6797)
  t686 = extract<47:40>(v6797)
  t687 = extract<39:32>(v6797)
  t688 = extract<31:24>(v6797)
  t689 = extract<23:16>(v6797)
  t690 = extract<15:8>(v6797)
  t691 = extract<63:56>(v7423)
  t692 = extract<55:48>(v7423)
  t693 = extract<47:40>(v7423)
  t694 = extract<39:32>(v7423)
  t695 = extract<31:24>(v7423)
  t696 = extract<23:16>(v7423)
  t697 = extract<15:8>(v7423)
  t698 = extract<63:56>(v7318)
  t699 = extract<55:48>(v7318)
  t700 = extract<47:40>(v7318)
  t701 = extract<39:32>(v7318)
  t702 = extract<31:24>(v7318)
  t703 = extract<23:16>(v7318)
  t704 = extract<15:8>(v7318)
  t705 = extract<63:56>(v7324)
  t706 = extract<55:48>(v7324)
  t707 = extract<47:40>(v7324)
  t708 = extract<39:32>(v7324)
  t709 = extract<31:24>(v7324)
  t710 = extract<23:16>(v7324)
  t711 = extract<15:8>(v7324)
  t712 = (0x1 & extract<31:0>(v6573))
  t713 = extract<63:56>(v7488)
  t714 = extract<55:48>(v7488)
  t715 = extract<47:40>(v7488)
  t716 = extract<39:32>(v7488)
  t717 = extract<31:24>(v7488)
  t718 = extract<23:16>(v7488)
  t719 = extract<15:8>(v7488)
  t720 = extract<63:56>(v7834)
  t721 = extract<55:48>(v7834)
  t722 = extract<47:40>(v7834)
  t723 = extract<39:32>(v7834)
  t724 = extract<31:24>(v7834)
  t725 = extract<23:16>(v7834)
  t726 = extract<15:8>(v7834)
  t727 = extract<63:56>(v7861)
  t728 = extract<55:48>(v7861)
  t729 = extract<47:40>(v7861)
  t730 = extract<39:32>(v7861)
  t731 = extract<31:24>(v7861)
  t732 = extract<23:16>(v7861)
  t733 = extract<15:8>(v7861)
  t734 = extract<63:56>(v7874)
  t735 = extract<55:48>(v7874)
  t736 = extract<47:40>(v7874)
  t737 = extract<39:32>(v7874)
  t738 = extract<31:24>(v7874)
  t739 = extract<23:16>(v7874)
  t740 = extract<15:8>(v7874)
  t741 = extract<63:56>(v8043)
  t742 = extract<55:48>(v8043)
  t743 = extract<47:40>(v8043)
  t744 = extract<39:32>(v8043)
  t745 = extract<31:24>(v8043)
  t746 = extract<23:16>(v8043)
  t747 = extract<15:8>(v8043)
  t748 = extract<63:56>(v8085)
  t749 = extract<55:48>(v8085)
  t750 = extract<47:40>(v8085)
  t751 = extract<39:32>(v8085)
  t752 = extract<31:24>(v8085)
  t753 = extract<23:16>(v8085)
  t754 = extract<15:8>(v8085)
  t755 = extract<63:56>(v8111)
  t756 = extract<55:48>(v8111)
  t757 = extract<47:40>(v8111)
  t758 = extract<39:32>(v8111)
  t759 = extract<31:24>(v8111)
  t760 = extract<23:16>(v8111)
  t761 = extract<15:8>(v8111)
  t762 = extract<63:56>(v8137)
  t763 = extract<55:48>(v8137)
  t764 = extract<47:40>(v8137)
  t765 = extract<39:32>(v8137)
  t766 = extract<31:24>(v8137)
  t767 = extract<23:16>(v8137)
  t768 = extract<15:8>(v8137)
  t769 = extract<63:56>(v8150)
  t770 = extract<55:48>(v8150)
  t771 = extract<47:40>(v8150)
  t772 = extract<39:32>(v8150)
  t773 = extract<31:24>(v8150)
  t774 = extract<23:16>(v8150)
  t775 = extract<15:8>(v8150)
  t776 = extract<63:56>(v8163)
  t777 = extract<55:48>(v8163)
  t778 = extract<47:40>(v8163)
  t779 = extract<39:32>(v8163)
  t780 = extract<31:24>(v8163)
  t781 = extract<23:16>(v8163)
  t782 = extract<15:8>(v8163)
  t783 = extract<63:56>(v8176)
  t784 = extract<55:48>(v8176)
  t785 = extract<47:40>(v8176)
  t786 = extract<39:32>(v8176)
  t787 = extract<31:24>(v8176)
  t788 = extract<23:16>(v8176)
  t789 = extract<15:8>(v8176)
  t790 = extract<63:56>(v8189)
  t791 = extract<55:48>(v8189)
  t792 = extract<47:40>(v8189)
  t793 = extract<39:32>(v8189)
  t794 = extract<31:24>(v8189)
  t795 = extract<23:16>(v8189)
  t796 = extract<15:8>(v8189)
  t797 = extract<63:56>(v8228)
  t798 = extract<55:48>(v8228)
  t799 = extract<47:40>(v8228)
  t800 = extract<39:32>(v8228)
  t801 = extract<31:24>(v8228)
  t802 = extract<23:16>(v8228)
  t803 = extract<15:8>(v8228)
  t804 = extract<63:56>(v8299)
  t805 = extract<55:48>(v8299)
  t806 = extract<47:40>(v8299)
  t807 = extract<39:32>(v8299)
  t808 = extract<31:24>(v8299)
  t809 = extract<23:16>(v8299)
  t810 = extract<15:8>(v8299)
  t811 = extract<15:0>(v8299)
  t812 = extract<63:56>(v8352)
  t813 = extract<55:48>(v8352)
  t814 = extract<47:40>(v8352)
  t815 = extract<39:32>(v8352)
  t816 = extract<31:24>(v8352)
  t817 = extract<23:16>(v8352)
  t818 = extract<15:8>(v8352)
  t819 = extract<15:0>(v8352)
  t820 = (extract<31:0>(v10237) & 0x1)
  t821 = extract<63:56>(v10280)
  t822 = extract<55:48>(v10280)
  t823 = extract<47:40>(v10280)
  t824 = extract<39:32>(v10280)
  t825 = extract<31:24>(v10279)
  t826 = extract<23:16>(v10279)
  t827 = extract<15:8>(v10279)
  t828 = extract<63:56>(v10354)
  t829 = extract<55:48>(v10354)
  t830 = extract<47:40>(v10354)
  t831 = extract<39:32>(v10354)
  t832 = extract<31:24>(v10354)
  t833 = extract<23:16>(v10354)
  t834 = extract<15:8>(v10354)
  t835 = extract<63:56>(v10672)
  t836 = extract<55:48>(v10672)
  t837 = extract<47:40>(v10672)
  t838 = extract<39:32>(v10672)
  t839 = extract<31:24>(v10672)
  t840 = extract<23:16>(v10672)
  t841 = extract<15:8>(v10672)
  t842 = extract<63:56>(v11367)
  t843 = extract<55:48>(v11367)
  t844 = extract<47:40>(v11367)
  t845 = extract<39:32>(v11367)
  t846 = extract<31:24>(v11367)
  t847 = extract<23:16>(v11367)
  t848 = extract<15:8>(v11367)
  t849 = extract<63:56>(v11638)
  t850 = extract<55:48>(v11638)
  t851 = extract<47:40>(v11638)
  t852 = extract<39:32>(v11638)
  t853 = extract<31:24>(v11638)
  t854 = extract<23:16>(v11638)
  t855 = extract<15:8>(v11638)
  t856 = extract<63:56>(v11461)
  t857 = extract<55:48>(v11461)
  t858 = extract<47:40>(v11461)
  t859 = extract<39:32>(v11461)
  t860 = extract<31:24>(v11461)
  t861 = extract<23:16>(v11461)
  t862 = extract<15:8>(v11461)
  t863 = extract<63:56>(v11812)
  t864 = extract<55:48>(v11812)
  t865 = extract<47:40>(v11812)
  t866 = extract<39:32>(v11812)
  t867 = extract<31:24>(v11812)
  t868 = extract<23:16>(v11812)
  t869 = extract<15:8>(v11812)
  t870 = extract<31:0>(v11849)
  t871 = extract<63:56>(v12000)
  t872 = extract<55:48>(v12000)
  t873 = extract<47:40>(v12000)
  t874 = extract<39:32>(v12000)
  t875 = extract<31:24>(v12000)
  t876 = extract<23:16>(v12000)
  t877 = extract<15:8>(v12000)
  t878 = extract<31:0>(v12021)
  t879 = (v12031 & 0x3fffffff)
  t880 = extract<31:0>(v12076)
  t881 = -(v12057)
  t882 = (v12101 + extract<31:0>(v12127))
  t883 = (v12146 - v12104)
  t884 = (v12157 - extract<31:0>(v12144))
  t885 = (v12146 & 0x3fffffff)
  t886 = (v12166 & 0x3fffffff)
  t887 = -(v12191)
  t888 = (extract<31:0>(v12076) + extract<31:0>(v12127))
  t889 = (v12244 & 0x3fffffff)
  t890 = (v12199 - v12191)
  t891 = (v12104 + extract<31:0>(v12144))
  t892 = -(v12286)
  t893 = (v12295 & 0x3fffffff)
  t894 = ((extract<7:0>(v12209) + (((((~(v12121) & ~(v12125)) == 1) ? 0x1 : 0x0) & ((v12258 == 1) ? 0x1 : 0x0)) | (((~(v12236) & ~(v12240)) == 1) ? 0x1 : 0x0))) - ((((((~(v12138) & ~(v12142)) == 1) ? 0x1 : 0x0) & ((v12309 == 1) ? 0x1 : 0x0)) | (((~(v12278) & ~(v12282)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v12209)))
  t895 = zext<?>(v12368)
  t896 = extract<63:56>(v12409)
  t897 = extract<55:48>(v12409)
  t898 = extract<47:40>(v12409)
  t899 = extract<39:32>(v12409)
  t900 = extract<31:24>(v12409)
  t901 = extract<23:16>(v12409)
  t902 = extract<15:8>(v12409)
  t903 = extract<31:0>(v12485)
  t904 = (v12467 - v12458)
  t905 = (extract<31:0>(v12485) + zext<?>(v12504))
  t906 = (v12467 - v12519)
  t907 = (v12510 - (v12494 + zext<?>(v12528)))
  t908 = extract<31:0>(v12609)
  t909 = (extract<31:0>(v12609) + zext<?>(v12635))
  t910 = (v12600 - v12650)
  t911 = (v12641 - (v12625 + zext<?>(v12659)))
  t912 = extract<63:56>(v12974)
  t913 = extract<55:48>(v12974)
  t914 = extract<47:40>(v12974)
  t915 = extract<39:32>(v12974)
  t916 = extract<31:24>(v12974)
  t917 = extract<23:16>(v12974)
  t918 = extract<15:8>(v12974)
  t919 = extract<63:56>(v12987)
  t920 = extract<55:48>(v12987)
  t921 = extract<47:40>(v12987)
  t922 = extract<39:32>(v12987)
  t923 = extract<31:24>(v12987)
  t924 = extract<23:16>(v12987)
  t925 = extract<15:8>(v12987)
  t926 = extract<63:56>(v13000)
  t927 = extract<55:48>(v13000)
  t928 = extract<47:40>(v13000)
  t929 = extract<39:32>(v13000)
  t930 = extract<31:24>(v13000)
  t931 = extract<23:16>(v13000)
  t932 = extract<15:8>(v13000)
  t933 = extract<63:56>(v13026)
  t934 = extract<55:48>(v13026)
  t935 = extract<47:40>(v13026)
  t936 = extract<39:32>(v13026)
  t937 = extract<31:24>(v13026)
  t938 = extract<23:16>(v13026)
  t939 = extract<15:8>(v13026)
  t940 = extract<63:56>(v12767)
  t941 = extract<55:48>(v12767)
  t942 = extract<47:40>(v12767)
  t943 = extract<39:32>(v12767)
  t944 = extract<31:24>(v12767)
  t945 = extract<23:16>(v12767)
  t946 = extract<15:8>(v12767)
  t947 = extract<63:56>(v12845)
  t948 = extract<55:48>(v12845)
  t949 = extract<47:40>(v12845)
  t950 = extract<39:32>(v12845)
  t951 = extract<31:24>(v12845)
  t952 = extract<23:16>(v12845)
  t953 = extract<15:8>(v12845)
  t954 = extract<63:56>(v13213)
  t955 = extract<55:48>(v13213)
  t956 = extract<47:40>(v13213)
  t957 = extract<39:32>(v13213)
  t958 = extract<31:24>(v13213)
  t959 = extract<23:16>(v13213)
  t960 = extract<15:8>(v13213)
  t961 = extract<63:56>(v13291)
  t962 = extract<55:48>(v13291)
  t963 = extract<47:40>(v13291)
  t964 = extract<39:32>(v13291)
  t965 = extract<31:24>(v13291)
  t966 = extract<23:16>(v13291)
  t967 = extract<15:8>(v13291)
  t968 = extract<63:56>(v13536)
  t969 = extract<55:48>(v13536)
  t970 = extract<47:40>(v13536)
  t971 = extract<39:32>(v13536)
  t972 = extract<31:24>(v13536)
  t973 = extract<23:16>(v13536)
  t974 = extract<15:8>(v13536)
  t975 = extract<63:56>(v13601)
  t976 = extract<55:48>(v13601)
  t977 = extract<47:40>(v13601)
  t978 = extract<39:32>(v13601)
  t979 = extract<31:24>(v13601)
  t980 = extract<23:16>(v13601)
  t981 = extract<15:8>(v13601)
  t982 = extract<63:56>(v13868)
  t983 = extract<55:48>(v13868)
  t984 = extract<47:40>(v13868)
  t985 = extract<39:32>(v13868)
  t986 = extract<31:24>(v13868)
  t987 = extract<23:16>(v13868)
  t988 = extract<15:8>(v13868)
  t989 = extract<63:56>(v13876)
  t990 = extract<55:48>(v13876)
  t991 = extract<47:40>(v13876)
  t992 = extract<39:32>(v13876)
  t993 = extract<31:24>(v13876)
  t994 = extract<23:16>(v13876)
  t995 = extract<15:8>(v13876)
  t996 = extract<63:56>(v13908)
  t997 = extract<55:48>(v13908)
  t998 = extract<47:40>(v13908)
  t999 = extract<39:32>(v13908)
  t1000 = extract<31:24>(v13908)
  t1001 = extract<23:16>(v13908)
  t1002 = extract<15:8>(v13908)
  t1003 = extract<63:56>(v13906)
  t1004 = extract<55:48>(v13906)
  t1005 = extract<47:40>(v13906)
  t1006 = extract<39:32>(v13906)
  t1007 = extract<31:24>(v13906)
  t1008 = extract<23:16>(v13906)
  t1009 = extract<15:8>(v13906)
  t1010 = extract<7:0>(v14054)
  t1011 = (0x2 * extract<7:0>(v14054))
  t1012 = (0x3 * extract<7:0>(v14054))
  t1013 = (0x4 * extract<7:0>(v14054))
  t1014 = (0x5 * extract<7:0>(v14054))
  t1015 = (0x6 * extract<7:0>(v14054))
  t1016 = (0x7 * extract<7:0>(v14054))
  t1017 = (0x8 * extract<7:0>(v14054))
  t1018 = (0x9 * extract<7:0>(v14054))
  t1019 = (0xa * extract<7:0>(v14054))
  t1020 = (0xb * extract<7:0>(v14054))
  t1021 = (0xc * extract<7:0>(v14054))
  t1022 = (0xd * extract<7:0>(v14054))
  t1023 = (0xe * extract<7:0>(v14054))
  t1024 = (0xf * extract<7:0>(v14054))
  t1025 = (0x10 * extract<7:0>(v14054))
  t1026 = (0x11 * extract<7:0>(v14054))
  t1027 = (0x12 * extract<7:0>(v14054))
  t1028 = (0x13 * extract<7:0>(v14054))
  t1029 = (0x14 * extract<7:0>(v14054))
  t1030 = (0x15 * extract<7:0>(v14054))
  t1031 = (0x16 * extract<7:0>(v14054))
  t1032 = (0x17 * extract<7:0>(v14054))
  t1033 = (0x18 * extract<7:0>(v14054))
  t1034 = (0x19 * extract<7:0>(v14054))
  t1035 = (0x1a * extract<7:0>(v14054))
  t1036 = (0x1b * extract<7:0>(v14054))
  t1037 = (0x1c * extract<7:0>(v14054))
  t1038 = (0x1d * extract<7:0>(v14054))
  t1039 = (0x1e * extract<7:0>(v14054))
  t1040 = (0x1f * extract<7:0>(v14054))
  t1041 = (0x20 * extract<7:0>(v14054))
  t1042 = (0x21 * extract<7:0>(v14054))
  t1043 = (0x22 * extract<7:0>(v14054))
  t1044 = (0x23 * extract<7:0>(v14054))
  t1045 = (0x24 * extract<7:0>(v14054))
  t1046 = (0x25 * extract<7:0>(v14054))
  t1047 = (0x26 * extract<7:0>(v14054))
  t1048 = (0x27 * extract<7:0>(v14054))
  t1049 = (0x28 * extract<7:0>(v14054))
  t1050 = (0x29 * extract<7:0>(v14054))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140171859: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14152c1cd: mov rbp, rsp
    rbp = v2770;

    // 0x14152c1d7: mov r13, qword ptr [r12 + 0x88]
    r13 = v2058;

    // 0x14152c1df: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x14152c21c: mov r8, qword ptr [r12 + 0xa8]
    r8 = v2315;

    // 0x14152c224: mov r9, r12
    r9 = v2673;

    // 0x14152c231: mov rcx, r12
    rcx = v2855;

    // 0x14152c244: imul rdx, rsi
    rdx = v2875;

    // 0x14152c258: mov rsi, r13
    rsi = v2792;

    // 0x14152c25b: xor rsi, r10
    rsi = t1;

    // 0x14152c25e: imul rsi, r10
    rsi = t2;

    // 0x14152c262: mov rcx, rsi
    rcx = v2914;

    // 0x14152c265: shr rcx, 0x3c
    rcx = t3;

    // 0x14152c269: mov rdx, rsi
    rdx = v2914;

    // 0x14152c26c: shr rdx, 0x20
    rdx = t4;

    // 0x14152c270: shr rdx, cl
    rdx = t5;

    // 0x14152c273: xor rdx, rsi
    rdx = t6;

    // 0x14152c280: mov rbx, r13
    rbx = v2792;

    // 0x14152c283: xor rbx, r11
    rbx = t7;

    // 0x14152c286: imul rbx, r11
    rbx = t8;

    // 0x14152c28a: mov rcx, rbx
    rcx = v2961;

    // 0x14152c28d: shr rcx, 0x3c
    rcx = t9;

    // 0x14152c291: mov rsi, rbx
    rsi = v2961;

    // 0x14152c294: shr rsi, 0x20
    rsi = t10;

    // 0x14152c298: shr rsi, cl
    rsi = t11;

    // 0x14152c29b: imul rdx, r10
    rdx = t12;

    // 0x14152c29f: xor rsi, rbx
    rsi = t13;

    // 0x14152c2a2: imul rsi, r11
    rsi = t14;

    // 0x14152c2a6: xor rdx, rsi
    rdx = t15;

    // 0x14152c2b3: mov r11, r13
    r11 = v2792;

    // 0x14152c2b6: xor r11, r10
    r11 = t16;

    // 0x14152c2b9: imul r11, r10
    r11 = t17;

    // 0x14152c2bd: mov rcx, r11
    rcx = v3023;

    // 0x14152c2c0: shr rcx, 0x3c
    rcx = t18;

    // 0x14152c2c4: mov rbx, r11
    rbx = v3023;

    // 0x14152c2c7: shr rbx, 0x20
    rbx = t19;

    // 0x14152c2cb: shr rbx, cl
    rbx = t20;

    // 0x14152c2d8: xor rcx, rdx
    rcx = t21;

    // 0x14152c2db: xor rbx, r11
    rbx = t22;

    // 0x14152c2de: imul rbx, r10
    rbx = t23;

    // 0x14152c2e2: xor rbx, rsi
    rbx = t24;

    // 0x14152c2ef: xor rdx, rbx
    rdx = t25;

    // 0x14152c2f2: or rdx, rcx
    rdx = t26;

    // 0x14152c2ff: mov r11, r13
    r11 = v2792;

    // 0x14152c302: xor r11, r10
    r11 = t27;

    // 0x14152c305: imul r11, r10
    r11 = t28;

    // 0x14152c309: mov rcx, r11
    rcx = v3106;

    // 0x14152c30c: shr rcx, 0x3c
    rcx = t29;

    // 0x14152c310: mov r14, r11
    r14 = v3106;

    // 0x14152c313: shr r14, 0x20
    r14 = t30;

    // 0x14152c317: shr r14, cl
    r14 = t31;

    // 0x14152c31a: xor r14, r11
    r14 = t32;

    // 0x14152c31d: imul r14, r10
    r14 = t33;

    // 0x14152c332: xor r14, rsi
    r14 = t34;

    // 0x14152c342: mov rcx, r11
    rcx = v3175;

    // 0x14152c348: add rcx, qword ptr [r9 + 0x100]
    rcx = t35;

    // 0x14152c360: xor r10, r14
    r10 = t36;

    // 0x14152c387: or r10, rdx
    r10 = t37;

    // 0x14152c391: mov rcx, qword ptr [r9]
    rcx = v2710;

    // 0x14152c39b: mov rcx, qword ptr [r9 + 8]
    rcx = v2048;

    // 0x14152c3a3: mov rcx, qword ptr [r9 + 0x30]
    rcx = v2050;

    // 0x14152c3b3: mov rcx, qword ptr [r9 + 0x50]
    rcx = v2054;

    // 0x14152c3be: mov rcx, qword ptr [r9 + 0xc0]
    rcx = v2390;

    // 0x14152c3c9: mov rcx, qword ptr [r9 + 0xe8]
    rcx = v2051;

    // 0x14152c3d7: mov rcx, qword ptr [r9 + 0xf8]
    rcx = v2053;

    // 0x14152c3e5: mov rcx, qword ptr [r9 + 0x120]
    rcx = v2057;

    // 0x14152c3f3: mov rcx, qword ptr [r9 + 0x158]
    rcx = v2059;

    // 0x14152c3fe: mov rcx, qword ptr [r9 + 0x170]
    rcx = v2049;

    // 0x14152c425: mov rsi, r13
    rsi = v2792;

    // 0x14152c428: shr rsi, 0x2c
    rsi = t38;

    // 0x14152c42c: mov r10, r13
    r10 = v2792;

    // 0x14152c42f: shr r10, 0x16
    r10 = t39;

    // 0x14152c433: mov r9, r13
    r9 = v2792;

    // 0x14152c436: neg r13d
    r13 = t40;

    // 0x14152c442: setne cl
    rcx = t41;

    // 0x14152c445: add r10d, ecx
    r10 = t42;

    // 0x14152c448: mov eax, r10d
    rax = t42;

    // 0x14152c44b: neg eax
    rax = t43;

    // 0x14152c457: setne dl
    rdx = t44;

    // 0x14152c45a: sete r13b
    r13 = t45;

    // 0x14152c45e: and r13d, ecx
    r13 = t46;

    // 0x14152c461: or r13d, edx
    r13 = t47;

    // 0x14152c469: sub eax, r9d
    rax = t48;

    // 0x14152c475: and eax, ecx
    rax = t49;

    // 0x14152c47c: setb cl
    rcx = t50;

    // 0x14152c47f: mov eax, ecx
    rax = t51;

    // 0x14152c481: sub eax, r10d
    rax = t52;

    // 0x14152c48b: sete dl
    rdx = t53;

    // 0x14152c48e: and edx, ecx
    rdx = t54;

    // 0x14152c490: add r13d, esi
    r13 = t55;

    // 0x14152c493: sub edx, r13d
    rdx = t56;

    // 0x14152c496: shr edx, 0x13
    rdx = t57;

    // 0x14152c499: and edx, 1
    rdx = t58;

    // 0x14152c49c: mov rax, r9
    rax = v3448;

    // 0x14152c49f: shr rax, 0x3f
    rax = t59;

    // 0x14152c4a3: mov ecx, eax
    rcx = t60;

    // 0x14152c4a5: and cl, dl
    rcx = t61;

    // 0x14152c4a7: xor cl, dl
    rcx = t62;

    // 0x14152c4a9: xor cl, 1
    rcx = t63;

    // 0x14152c4ac: and cl, byte ptr [rbp - 0x10]
    rcx = t64;

    // 0x14152c4af: and al, cl
    rax = t65;

    // 0x14152c4b1: xor al, cl
    rax = t66;

    // 0x14152c4b3: movzx ecx, al
    rcx = t67;

    // 0x14152c4ba: imul rax, rcx
    rax = t68;

    // 0x14152c4be: mov rdx, rcx
    rdx = v3711;

    // 0x14152c4c4: sub r15, rax
    r15 = t69;

    // 0x14152c4ca: add r14, rax
    r14 = t70;

    // 0x14152c4cd: mov r10, qword ptr [rbp - 0x18]
    r10 = v2836;

    // 0x14152c4d1: imul r15, r10
    r15 = v3729;

    // 0x14152c4d5: add r14, r15
    r14 = t71;

    // 0x14152c4e2: mov r15, qword ptr [rbp - 0x20]
    r15 = v2794;

    // 0x14152c511: mov r13, r8
    r13 = v2849;

    // 0x14152c517: mov r9, rax
    r9 = v3813;

    // 0x14152c53f: mov rsi, rdx
    rsi = v3719;

    // 0x14152c542: imul rax, rdx
    rax = t72;

    // 0x14152c549: sub r11, rax
    r11 = t73;

    // 0x14152c54c: imul r11, r10
    r11 = v3869;

    // 0x14152c550: add rax, r9
    rax = t74;

    // 0x14152c564: mov rbx, r15
    rbx = v3769;

    // 0x14152c578: imul rdx, rsi
    rdx = t75;

    // 0x14152c57c: mov r9, rsi
    r9 = v3855;

    // 0x14152c582: sub rcx, rdx
    rcx = t76;

    // 0x14152c588: add rax, rdx
    rax = t77;

    // 0x14152c58b: imul rcx, r10
    rcx = v3937;

    // 0x14152c58f: add rax, rcx
    rax = t78;

    // 0x14152c59c: mov rax, qword ptr [rcx + rax]
    rax = v3845;

    // 0x14152c5bb: mov r11, r14
    r11 = v3997;

    // 0x14152c5be: mov rsi, qword ptr [rbp - 0x68]
    rsi = v3333;

    // 0x14152c5d6: imul rdx, r9
    rdx = t79;

    // 0x14152c5da: mov r15, r9
    r15 = v3927;

    // 0x14152c5f2: sub rcx, rdx
    rcx = t80;

    // 0x14152c5f8: add rax, rdx
    rax = t81;

    // 0x14152c5fb: imul rcx, r10
    rcx = v4069;

    // 0x14152c5ff: add rax, rcx
    rax = t82;

    // 0x14152c60c: mov rax, qword ptr [rcx + rax]
    rax = v3845;

    // 0x14152c624: mov rcx, r12
    rcx = v2855;

    // 0x14152c655: mov r8, rbx
    r8 = v3909;

    // 0x14152c66e: imul rcx, rdx
    rcx = v4141;

    // 0x14152c672: mov rdx, r13
    rdx = v3811;

    // 0x14152c6af: mov rsi, r9
    rsi = v4236;

    // 0x14152c6b9: mov rcx, rsi
    rcx = v4285;

    // 0x14152c6c0: mov rbx, rsi
    rbx = v4285;

    // 0x14152c6e8: mov rdx, r9
    rdx = v4236;

    // 0x14152c6f2: mov rcx, rdx
    rcx = v4346;

    // 0x14152c6f9: mov rsi, rdx
    rsi = v4346;

    // 0x14152c71a: mov r10, rax
    r10 = v4395;

    // 0x14152c72e: mov rdx, r9
    rdx = v4236;

    // 0x14152c738: mov rcx, rdx
    rcx = v4426;

    // 0x14152c73f: mov rsi, rdx
    rsi = v4426;

    // 0x14152c760: mov rcx, rax
    rcx = v4475;

    // 0x14152c787: mov rax, r15
    rax = v4027;

    // 0x14152c78a: imul rax, r11
    rax = t83;

    // 0x14152c7a2: mov r15, r9
    r15 = v4236;

    // 0x14152c7ac: mov rcx, r15
    rcx = v4555;

    // 0x14152c7b3: mov r10, r15
    r10 = v4555;

    // 0x14152c7f0: sub r11, rax
    r11 = t84;

    // 0x14152c7f3: add r11, r14
    r11 = v4648;

    // 0x14152c7f6: mov r14, qword ptr [rbp - 0x18]
    r14 = v2836;

    // 0x14152c7fa: imul r11, r14
    r11 = v4656;

    // 0x14152c7fe: mov rcx, qword ptr [rbp - 0x50]
    rcx = v4042;

    // 0x14152c802: sub rcx, rax
    rcx = t85;

    // 0x14152c805: sub rcx, rdx
    rcx = t86;

    // 0x14152c808: sub rcx, r11
    rcx = t87;

    // 0x14152c815: add rcx, rsi
    rcx = t88;

    // 0x14152c818: mov rsi, qword ptr [rbp - 0x68]
    rsi = v3333;

    // 0x14152c81f: add rdx, rax
    rdx = t89;

    // 0x14152c822: add rdx, r11
    rdx = t90;

    // 0x14152c825: mov r13, qword ptr [rbp - 0x28]
    r13 = v4177;

    // 0x14152c829: imul rcx, r13
    rcx = v4698;

    // 0x14152c82d: add rdx, rcx
    rdx = t91;

    // 0x14152c83e: mov r11, qword ptr [rbp - 0x20]
    r11 = v2794;

    // 0x14152c873: mov r15, qword ptr [rbp - 0x60]
    r15 = v3927;

    // 0x14152c877: mov rdx, r15
    rdx = v4813;

    // 0x14152c87a: imul rdx, rdi
    rdx = t92;

    // 0x14152c882: sub rdi, rdx
    rdi = t93;

    // 0x14152c885: add rdi, rcx
    rdi = v4825;

    // 0x14152c888: imul rdi, r14
    rdi = v4833;

    // 0x14152c88c: sub r12, rdx
    r12 = t94;

    // 0x14152c88f: sub r12, r10
    r12 = t95;

    // 0x14152c892: sub r12, rdi
    r12 = t96;

    // 0x14152c895: add r12, rax
    r12 = t97;

    // 0x14152c89c: add r10, rdx
    r10 = t98;

    // 0x14152c89f: add r10, rdi
    r10 = t99;

    // 0x14152c8a2: imul r12, r13
    r12 = v4869;

    // 0x14152c8a6: add r10, r12
    r10 = t100;

    // 0x14152c8b7: mov r12, r11
    r12 = v4759;

    // 0x14152c8ea: imul rdx, r14
    rdx = v4954;

    // 0x14152c8ee: mov r13, r14
    r13 = v4664;

    // 0x14152c905: mov r10, qword ptr [rbp - 0x88]
    r10 = v3413;

    // 0x14152c90c: mov rsi, r10
    rsi = v5007;

    // 0x14152c90f: xor rsi, rax
    rsi = v5005;

    // 0x14152c916: mov rcx, rsi
    rcx = v5018;

    // 0x14152c91d: mov rdx, rsi
    rdx = v5018;

    // 0x14152c931: mov r8, r10
    r8 = v5007;

    // 0x14152c934: mov r14, r10
    r14 = v5007;

    // 0x14152c937: xor r8, rdi
    r8 = v5047;

    // 0x14152c93e: mov rcx, r8
    rcx = v5060;

    // 0x14152c945: mov r10, r8
    r10 = v5060;

    // 0x14152c977: mov rdi, r14
    rdi = v5051;

    // 0x14152c97a: xor rdi, rax
    rdi = v5128;

    // 0x14152c981: mov rcx, rdi
    rcx = v5139;

    // 0x14152c988: mov r8, rdi
    r8 = v5139;

    // 0x14152c9b3: mov r8, r14
    r8 = v5051;

    // 0x14152c9b6: xor r8, rax
    r8 = v5195;

    // 0x14152c9bd: mov rcx, r8
    rcx = v5206;

    // 0x14152c9c4: mov r10, r8
    r10 = v5206;

    // 0x14152c9f7: mov r8, r14
    r8 = v5051;

    // 0x14152c9fa: xor r8, rdi
    r8 = v5278;

    // 0x14152ca01: mov rcx, r8
    rcx = v5289;

    // 0x14152ca08: mov r10, r8
    r10 = v5289;

    // 0x14152ca48: sub r11, rsi
    r11 = v5372;

    // 0x14152ca4b: imul r11, r15
    r11 = t101;

    // 0x14152ca4f: add r11, rsi
    r11 = v5382;

    // 0x14152ca5c: mov rdx, r9
    rdx = v4236;

    // 0x14152ca66: mov rcx, rdx
    rcx = v5405;

    // 0x14152ca6d: mov rsi, rdx
    rsi = v5405;

    // 0x14152ca91: sub rcx, r11
    rcx = t102;

    // 0x14152ca9b: imul rcx, rax
    rcx = v5463;

    // 0x14152ca9f: sub rsi, r11
    rsi = t103;

    // 0x14152caa2: sub rsi, rcx
    rsi = t104;

    // 0x14152caa5: mov r8, rcx
    r8 = v5484;

    // 0x14152cab2: add rax, rsi
    rax = t105;

    // 0x14152cab5: mov r14, rax
    r14 = v5508;

    // 0x14152cac2: mov rdi, r9
    rdi = v4236;

    // 0x14152cacc: mov rcx, rdi
    rcx = v5529;

    // 0x14152cad3: mov rax, rdi
    rax = v5529;

    // 0x14152cae7: mov rbx, r9
    rbx = v4236;

    // 0x14152caf1: mov rcx, rbx
    rcx = v5569;

    // 0x14152caf8: mov rdx, rbx
    rdx = v5569;

    // 0x14152cb2a: mov rdi, r9
    rdi = v4236;

    // 0x14152cb34: mov rcx, rdi
    rcx = v5647;

    // 0x14152cb3b: mov r10, rdi
    r10 = v5647;

    // 0x14152cb5c: mov r15, qword ptr [rbp - 0x10]
    r15 = v4626;

    // 0x14152cb6b: mov r15, r14
    r15 = v5723;

    // 0x14152cb7e: mov rdi, r9
    rdi = v4236;

    // 0x14152cb88: mov rcx, rdi
    rcx = v5749;

    // 0x14152cb8f: mov r10, rdi
    r10 = v5749;

    // 0x14152cbcb: mov rcx, r9
    rcx = v5831;

    // 0x14152cbd2: mov rdi, r9
    rdi = v5831;

    // 0x14152cbf3: mov rax, rdi
    rax = v5880;

    // 0x14152cbf6: sub rax, r11
    rax = t106;

    // 0x14152cbf9: mov rdi, r8
    rdi = v5504;

    // 0x14152cc03: sub rax, r8
    rax = t107;

    // 0x14152cc06: sub rax, r15
    rax = v5921;

    // 0x14152cc09: mov r13, r15
    r13 = v5727;

    // 0x14152cc1d: mov r15, qword ptr [rbp - 0x40]
    r15 = v3307;

    // 0x14152cc21: mov r9, r15
    r9 = v5952;

    // 0x14152cc2b: mov rcx, r9
    rcx = v5963;

    // 0x14152cc32: mov rdx, r9
    rdx = v5963;

    // 0x14152cc46: add r8, rax
    r8 = t108;

    // 0x14152cc5a: mov r9, r15
    r9 = v5952;

    // 0x14152cc64: mov rcx, r9
    rcx = v6024;

    // 0x14152cc6b: mov rax, r9
    rax = v6024;

    // 0x14152cc89: mov r9, r15
    r9 = v5952;

    // 0x14152cc93: mov rcx, r9
    rcx = v6082;

    // 0x14152cc9a: mov rbx, r9
    rbx = v6082;

    // 0x14152ccd5: mov rsi, r15
    rsi = v5952;

    // 0x14152ccdf: mov rcx, rsi
    rcx = v6165;

    // 0x14152cce6: mov r9, rsi
    r9 = v6165;

    // 0x14152cd0b: mov r9, qword ptr [rbp - 0x28]
    r9 = v4177;

    // 0x14152cd15: lea rsi, [rdi + r13]
    rsi = v5908;

    // 0x14152cd19: add rsi, r11
    rsi = t109;

    // 0x14152cd1c: add rsi, r8
    rsi = v6238;

    // 0x14152cd29: sub rdi, rsi
    rdi = t110;

    // 0x14152cd33: imul rdi, rbx
    rdi = v6256;

    // 0x14152cd45: mov r9, rcx
    r9 = v6292;

    // 0x14152cd59: or rcx, r9
    rcx = v6299;

    // 0x14152cd74: add rax, r10
    rax = v6334;

    // 0x14152cd81: mov r12, r15
    r12 = v5952;

    // 0x14152cd8b: mov rcx, r12
    rcx = v6355;

    // 0x14152cd92: mov r13, r12
    r13 = v6355;

    // 0x14152cdae: sub r13, r11
    r13 = t111;

    // 0x14152cdb1: sub r13, qword ptr [rbp - 0x98]
    r13 = t112;

    // 0x14152cdb8: sub r13, qword ptr [rbp - 0xa0]
    r13 = v6425;

    // 0x14152cdbf: sub r13, r8
    r13 = v6433;

    // 0x14152cdc2: sub r13, rdi
    r13 = t113;

    // 0x14152cdcf: add rcx, r13
    rcx = t114;

    // 0x14152cdd2: add rsi, qword ptr [rbp - 0x90]
    rsi = t115;

    // 0x14152cdd9: add rsi, rdi
    rsi = t116;

    // 0x14152cde6: add rax, rsi
    rax = t117;

    // 0x14152cde9: mov r11, r9
    r11 = v6299;

    // 0x14152cdf4: add rax, rcx
    rax = v6485;

    // 0x14152ce01: mov r9, qword ptr [rbp - 0xc8]
    r9 = v4107;

    // 0x14152ce08: mov rax, r9
    rax = v6544;

    // 0x14152ce10: mov rdx, qword ptr [rbp - 0x78]
    rdx = v3281;

    // 0x14152ce14: sub rdx, rax
    rdx = t118;

    // 0x14152ce17: mov rdi, qword ptr [rbp - 0x60]
    rdi = v3927;

    // 0x14152ce1b: mov rcx, rdi
    rcx = v6567;

    // 0x14152ce1e: mov r8, qword ptr [rbp - 0x30]
    r8 = v5471;

    // 0x14152ce22: or rcx, r8
    rcx = t119;

    // 0x14152ce29: imul rcx, rdx
    rcx = t120;

    // 0x14152ce2d: mov rsi, qword ptr [rbp - 0x58]
    rsi = v3385;

    // 0x14152ce31: sub rsi, rax
    rsi = t121;

    // 0x14152ce34: add rax, rcx
    rax = t122;

    // 0x14152ce37: sub rsi, rcx
    rsi = t123;

    // 0x14152ce3a: sub rdx, rcx
    rdx = t124;

    // 0x14152ce3d: mov r10, qword ptr [rbp - 0x10]
    r10 = v5705;

    // 0x14152ce45: add rax, rsi
    rax = v6605;

    // 0x14152ce48: sub rdx, rsi
    rdx = v6621;

    // 0x14152ce4b: mov rsi, r11
    rsi = v6493;

    // 0x14152ce4e: or rsi, qword ptr [rbp - 0x18]
    rsi = v6264;

    // 0x14152ce52: mov rcx, rsi
    rcx = v6653;

    // 0x14152ce5c: or rcx, r14
    rcx = v6660;

    // 0x14152ce5f: imul rdx, rcx
    rdx = v6643;

    // 0x14152ce63: mov r11, rcx
    r11 = v6673;

    // 0x14152ce6a: add rdx, rax
    rdx = t125;

    // 0x14152ce71: mov rax, qword ptr [rbp - 0x80]
    rax = v3294;

    // 0x14152ce75: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v3359;

    // 0x14152ce7c: sub rax, rcx
    rax = t126;

    // 0x14152ce7f: or rsi, r8
    rsi = v6653;

    // 0x14152ce82: or rsi, rdi
    rsi = t127;

    // 0x14152ce85: or rsi, r10
    rsi = v6735;

    // 0x14152ce88: or rsi, r14
    rsi = v6742;

    // 0x14152ce8b: imul rax, rsi
    rax = t128;

    // 0x14152ce8f: add rax, rcx
    rax = t129;

    // 0x14152ce96: mov rax, qword ptr [rbp - 0xf8]
    rax = v3320;

    // 0x14152ce9d: mov r15, rax
    r15 = v6779;

    // 0x14152cea0: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v3975;

    // 0x14152cea7: sub r15, rcx
    r15 = t130;

    // 0x14152ceaa: imul r15, rsi
    r15 = t131;

    // 0x14152ceae: add r15, rcx
    r15 = t132;

    // 0x14152ceb1: mov rdi, qword ptr [rbp - 0x88]
    rdi = v3413;

    // 0x14152ceb8: sub rax, rdi
    rax = v6779;

    // 0x14152cebb: mov rcx, rax
    rcx = v6807;

    // 0x14152cebe: mov rax, r10
    rax = v6629;

    // 0x14152cec1: or rax, r8
    rax = v6571;

    // 0x14152cec4: imul rax, rcx
    rax = v6815;

    // 0x14152cec8: mov rdx, qword ptr [rbp - 0x70]
    rdx = v3448;

    // 0x14152cecc: sub rdx, rdi
    rdx = v6830;

    // 0x14152cecf: sub rdx, rax
    rdx = t133;

    // 0x14152ced2: imul rdx, r11
    rdx = v6840;

    // 0x14152ced6: add rdx, rax
    rdx = t134;

    // 0x14152ced9: add rdx, rdi
    rdx = v6852;

    // 0x14152cee3: mov r10, qword ptr [rbp - 0x108]
    r10 = v3372;

    // 0x14152ceea: or eax, r10d
    rax = t135;

    // 0x14152ceed: lea ecx, [r9 + r10]
    rcx = t136;

    // 0x14152cef1: mov edx, ecx
    rdx = t136;

    // 0x14152cef3: sub ecx, eax
    rcx = t137;

    // 0x14152cf00: and edx, eax
    rdx = t138;

    // 0x14152cf02: and ecx, eax
    rcx = t139;

    // 0x14152cf09: mov r11, r10
    r11 = v6881;

    // 0x14152cf0c: shr r11, 0x16
    r11 = t140;

    // 0x14152cf10: mov rbx, r9
    rbx = v6544;

    // 0x14152cf1d: lea eax, [rbx + r11]
    rax = t141;

    // 0x14152cf21: or ebx, r11d
    rbx = t142;

    // 0x14152cf2a: seta r12b
    r12 = t143;

    // 0x14152cf33: seta r14b
    r14 = t144;

    // 0x14152cf37: add eax, r12d
    rax = t145;

    // 0x14152cf3a: mov edx, eax
    rdx = t145;

    // 0x14152cf3c: and edx, edi
    rdx = t146;

    // 0x14152cf3e: sub eax, ebx
    rax = t147;

    // 0x14152cf40: sub eax, r14d
    rax = t148;

    // 0x14152cf43: and edi, eax
    rdi = t149;

    // 0x14152cf45: shl rax, 0x16
    rax = t150;

    // 0x14152cf49: or rcx, rax
    rcx = t151;

    // 0x14152cf4c: shr r10, 0x2c
    r10 = t152;

    // 0x14152cf57: or r8d, r10d
    r8 = t153;

    // 0x14152cf5f: seta al
    rax = t154;

    // 0x14152cf62: add r11d, r12d
    r11 = t155;

    // 0x14152cf6f: sete r13b
    r13 = t156;

    // 0x14152cf73: and r13d, r12d
    r13 = t157;

    // 0x14152cf76: or r13d, eax
    r13 = t158;

    // 0x14152cf87: mov rdi, qword ptr [rbp - 0x50]
    rdi = v4738;

    // 0x14152cf8b: mov r11, qword ptr [rdx + rdi]
    r11 = v3845;

    // 0x14152cf8f: seta al
    rax = t159;

    // 0x14152cf9c: mov rdi, qword ptr [rbp - 0x38]
    rdi = v4905;

    // 0x14152cfa0: mov r12, qword ptr [rbp - 0xc0]
    r12 = v4986;

    // 0x14152cfab: add ebx, r14d
    rbx = t160;

    // 0x14152cfae: neg ebx
    rbx = t161;

    // 0x14152cfb8: sete dl
    rdx = t162;

    // 0x14152cfbb: and edx, r14d
    rdx = t163;

    // 0x14152cfbe: or edx, eax
    rdx = t164;

    // 0x14152cfc0: add edx, r8d
    rdx = t165;

    // 0x14152cfc3: add r9d, r10d
    r9 = t166;

    // 0x14152cfc6: add r9d, r13d
    r9 = t167;

    // 0x14152cfc9: sub r9d, edx
    r9 = t168;

    // 0x14152cfd6: and rax, rcx
    rax = t169;

    // 0x14152cfd9: shl r9, 0x2c
    r9 = t170;

    // 0x14152cfdd: or rax, r9
    rax = t171;

    // 0x14152cfe0: mov rcx, qword ptr [rbp - 0x110]
    rcx = v3346;

    // 0x14152cfe7: sub rcx, rax
    rcx = t172;

    // 0x14152cfea: imul rcx, rsi
    rcx = t173;

    // 0x14152cfee: add rcx, rax
    rcx = t174;

    // 0x14152cff1: mov rax, rcx
    rax = v7310;

    // 0x14152cff4: imul rsi, qword ptr [rbp - 0x128]
    rsi = t175;

    // 0x14152cffc: add rsi, qword ptr [rbp - 0x100]
    rsi = t176;

    // 0x14152d003: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v4604;

    // 0x14152d011: mov rcx, qword ptr [rbp - 0x118]
    rcx = v3398;

    // 0x14152d018: sub rcx, r11
    rcx = t177;

    // 0x14152d022: mov r12, qword ptr [rbp - 0x120]
    r12 = v2851;

    // 0x14152d029: mov rbx, qword ptr [rbp - 0x40]
    rbx = v6510;

    // 0x14152d031: mov rdx, qword ptr [rbp - 0x78]
    rdx = v6697;

    // 0x14152d03a: mov rdx, qword ptr [rbp - 0x80]
    rdx = v6760;

    // 0x14152d043: mov rdx, qword ptr [rbp - 0x20]
    rdx = v6384;

    // 0x14152d051: mov rdx, qword ptr [rbp - 0x70]
    rdx = v6860;

    // 0x14152d06d: setne al
    rax = t178;

    // 0x14152d070: or al, byte ptr [rbp - 1]
    rax = t178;

    // 0x14152d076: and eax, dword ptr [rbp - 0x48]
    rax = t179;

    // 0x14152d079: or rax, qword ptr [rbp - 0x58]
    rax = t180;

    // 0x14152d07d: imul rax, rcx
    rax = t181;

    // 0x14152d081: add rax, r11
    rax = t182;

    // 0x14152d096: mov rdi, qword ptr [rbp - 0x30]
    rdi = v5471;

    // 0x14152d09a: imul rax, rdi
    rax = v7507;

    // 0x14152d0b2: mov r9, qword ptr [rbp - 0xa8]
    r9 = v5862;

    // 0x14152d0bd: sub rax, rcx
    rax = v7511;

    // 0x14152d0d7: imul rax, rdi
    rax = v7557;

    // 0x14152d0e2: add rax, rcx
    rax = v7563;

    // 0x14152d0f2: mov r10, qword ptr [rbp - 0x18]
    r10 = v6264;

    // 0x14152d0f6: imul rdx, r10
    rdx = v7549;

    // 0x14152d10f: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v5350;

    // 0x14152d132: add rcx, rdx
    rcx = v7628;

    // 0x14152d135: imul rcx, qword ptr [rbp - 0x60]
    rcx = t183;

    // 0x14152d13a: sub rdx, rcx
    rdx = t184;

    // 0x14152d147: add rsi, rdx
    rsi = t185;

    // 0x14152d14a: imul rsi, rdi
    rsi = v7652;

    // 0x14152d14e: sub rdx, rsi
    rdx = t186;

    // 0x14152d15b: add rdi, rdx
    rdi = t187;

    // 0x14152d163: sub rdx, rdi
    rdx = v7664;

    // 0x14152d170: add r8, rdx
    r8 = t188;

    // 0x14152d177: sub rdx, r8
    rdx = v7686;

    // 0x14152d184: add r9, rdx
    r9 = t189;

    // 0x14152d187: imul r9, r10
    r9 = v7718;

    // 0x14152d18b: sub rdx, r9
    rdx = t190;

    // 0x14152d198: add r10, rdx
    r10 = t191;

    // 0x14152d1a0: add rax, qword ptr [rbp - 0x68]
    rax = v3333;

    // 0x14152d1a4: add rax, rcx
    rax = t192;

    // 0x14152d1a7: add rax, rsi
    rax = t193;

    // 0x14152d1aa: add rax, rdi
    rax = v7768;

    // 0x14152d1ad: add rax, r8
    rax = v7776;

    // 0x14152d1b0: add rax, r9
    rax = t194;

    // 0x14152d1b3: add rax, r10
    rax = v7792;

    // 0x14152d1b6: add rax, rbx
    rax = t195;

    // 0x14152d1c3: add rcx, rax
    rcx = t196;

    // 0x14152d1cd: pop rbp
    rbp = v2057;

    // 0x142afb12d: mov rbp, rsp
    rbp = v7839;

    // 0x142afb137: mov rax, qword ptr [r12]
    rax = v7360;

    // 0x142afb142: mov r13, qword ptr [r12 + 8]
    r13 = v7373;

    // 0x142afb14b: mov rdx, qword ptr [r12 + 0x198]
    rdx = v7595;

    // 0x142afb17a: mov r14, qword ptr [r12 + 0xa8]
    r14 = v2315;

    // 0x142afb1a3: setb bl
    rbx = t197;

    // 0x142afb1bb: mov r10, rcx
    r10 = v7987;

    // 0x142afb1d2: mov rsi, rcx
    rsi = v8000;

    // 0x142afb1e8: or bl, r10b
    rbx = t197;

    // 0x142afb1f2: mov rdi, qword ptr [r12 + 0x30]
    rdi = v7386;

    // 0x142afb1fe: add rax, rsi
    rax = v8056;

    // 0x142afb201: mov rsi, qword ptr [r12 + 0x48]
    rsi = v7399;

    // 0x142afb20a: mov rsi, qword ptr [r12 + 0x50]
    rsi = v6797;

    // 0x142afb213: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2390;

    // 0x142afb222: mov rsi, qword ptr [r12 + 0xe8]
    rsi = v7318;

    // 0x142afb22e: mov rdi, qword ptr [r12 + 0xf0]
    rdi = v2406;

    // 0x142afb23d: mov rsi, qword ptr [r12 + 0xf8]
    rsi = v2053;

    // 0x142afb24c: mov rsi, qword ptr [r12 + 0x100]
    rsi = v7324;

    // 0x142afb25b: mov rsi, qword ptr [r12 + 0x120]
    rsi = v2057;

    // 0x142afb26a: mov r9, qword ptr [r12 + 0x150]
    r9 = v2403;

    // 0x142afb276: mov rsi, qword ptr [r12 + 0x158]
    rsi = v2059;

    // 0x142afb2a3: mov r11, qword ptr [r12 + 0x170]
    r11 = v7488;

    // 0x142afb2d4: mov rsi, r14
    rsi = v7933;

    // 0x142afb2f8: imul rax, r13
    rax = t198;

    // 0x142afb330: imul rax, r11
    rax = t199;

    // 0x142afb3ca: mov r13, rbx
    r13 = v8449;

    // 0x142afb3ff: mov rax, r8
    rax = v8572;

    // 0x142afb4b6: mov rbx, r10
    rbx = v7989;

    // 0x142afb50e: mov r10, qword ptr [rbp - 0xd8]
    r10 = v8098;

    // 0x142afb518: mov r8, rcx
    r8 = v8904;

    // 0x142afb52b: imul rax, r15
    rax = v8924;

    // 0x142afb54f: mov r11, qword ptr [rbp - 0x10]
    r11 = v7920;

    // 0x142afb553: imul r8, r11
    r8 = v8963;

    // 0x142afb581: add rax, r9
    rax = v9020;

    // 0x142afb5b6: imul rax, r15
    rax = v9074;

    // 0x142afb5da: imul rsi, r11
    rsi = v9113;

    // 0x142afb608: add rax, r8
    rax = v9168;

    // 0x142afb643: imul rdi, r15
    rdi = v9220;

    // 0x142afb667: imul rcx, r11
    rcx = v9259;

    // 0x142afb69c: add rdi, rsi
    rdi = v9314;

    // 0x142afb6d0: imul rax, r15
    rax = v9384;

    // 0x142afb6f4: imul rsi, r11
    rsi = v9423;

    // 0x142afb705: mov r13, rdx
    r13 = v7887;

    // 0x142afb732: add rcx, r8
    rcx = v9490;

    // 0x142afb746: mov rax, r9
    rax = v9190;

    // 0x142afb749: mov r8, r9
    r8 = v9190;

    // 0x142afb74c: xor r8, rsi
    r8 = v9521;

    // 0x142afb753: mov rcx, r8
    rcx = v9534;

    // 0x142afb75a: mov rbx, r8
    rbx = v9534;

    // 0x142afb76e: mov r10, rax
    r10 = v9523;

    // 0x142afb771: mov rdi, rax
    rdi = v9523;

    // 0x142afb774: xor r10, r9
    r10 = v9563;

    // 0x142afb77b: mov rcx, r10
    rcx = v9576;

    // 0x142afb782: mov rax, r10
    rax = v9576;

    // 0x142afb7a4: mov r9, rdi
    r9 = v9567;

    // 0x142afb7a7: xor r9, r8
    r9 = v9627;

    // 0x142afb7ae: mov rcx, r9
    rcx = v9638;

    // 0x142afb7b5: mov rsi, r9
    rsi = v9638;

    // 0x142afb7d3: mov r9, rdi
    r9 = v9567;

    // 0x142afb7dd: xor r9, r8
    r9 = v9685;

    // 0x142afb7e4: mov rcx, r9
    rcx = v9707;

    // 0x142afb7eb: mov r10, r9
    r10 = v9707;

    // 0x142afb842: mov r9, rdi
    r9 = v9567;

    // 0x142afb845: xor r9, r8
    r9 = v9816;

    // 0x142afb84c: mov rcx, r9
    rcx = v9827;

    // 0x142afb853: mov r10, r9
    r10 = v9827;

    // 0x142afb885: mov rdi, qword ptr [rbp - 0x20]
    rdi = v8085;

    // 0x142afb889: mov r8, rdi
    r8 = v9895;

    // 0x142afb88c: xor r8, rax
    r8 = t200;

    // 0x142afb88f: imul r8, rax
    r8 = t201;

    // 0x142afb893: mov rcx, r8
    rcx = v9906;

    // 0x142afb896: shr rcx, 0x3c
    rcx = t202;

    // 0x142afb89a: mov r9, r8
    r9 = v9906;

    // 0x142afb89d: shr r9, 0x20
    r9 = t203;

    // 0x142afb8a1: shr r9, cl
    r9 = t204;

    // 0x142afb8ab: xor r9, r8
    r9 = t205;

    // 0x142afb8ae: imul r9, rax
    r9 = t206;

    // 0x142afb8bc: mov r8, rdi
    r8 = v9895;

    // 0x142afb8bf: xor r8, rax
    r8 = t207;

    // 0x142afb8c2: imul r8, rax
    r8 = t208;

    // 0x142afb8c6: mov rcx, r8
    rcx = v9975;

    // 0x142afb8c9: shr rcx, 0x3c
    rcx = t209;

    // 0x142afb8cd: mov r10, r8
    r10 = v9975;

    // 0x142afb8d0: shr r10, 0x20
    r10 = t210;

    // 0x142afb8d4: shr r10, cl
    r10 = t211;

    // 0x142afb8d7: xor r10, r8
    r10 = t212;

    // 0x142afb8da: imul r10, rax
    r10 = t213;

    // 0x142afb8de: xor r10, r9
    r10 = t214;

    // 0x142afb8eb: xor rax, r10
    rax = t215;

    // 0x142afb8f8: mov rbx, rdi
    rbx = v9895;

    // 0x142afb8fb: xor rbx, r10
    rbx = t216;

    // 0x142afb8fe: imul rbx, r10
    rbx = t217;

    // 0x142afb902: mov rcx, rbx
    rcx = v10042;

    // 0x142afb905: shr rcx, 0x3c
    rcx = t218;

    // 0x142afb909: mov r8, rbx
    r8 = v10042;

    // 0x142afb90c: shr r8, 0x20
    r8 = t219;

    // 0x142afb910: shr r8, cl
    r8 = t220;

    // 0x142afb913: xor r8, rbx
    r8 = t221;

    // 0x142afb916: imul r8, r10
    r8 = t222;

    // 0x142afb91a: xor r8, r9
    r8 = t223;

    // 0x142afb927: mov rbx, rdi
    rbx = v9895;

    // 0x142afb92a: mov rdx, rdi
    rdx = v9895;

    // 0x142afb92d: xor rbx, r10
    rbx = t224;

    // 0x142afb930: imul rbx, r10
    rbx = t225;

    // 0x142afb934: mov rcx, rbx
    rcx = v10102;

    // 0x142afb937: shr rcx, 0x3c
    rcx = t226;

    // 0x142afb93b: mov r14, rbx
    r14 = v10102;

    // 0x142afb93e: shr r14, 0x20
    r14 = t227;

    // 0x142afb942: shr r14, cl
    r14 = t228;

    // 0x142afb94f: xor rcx, r8
    rcx = t229;

    // 0x142afb952: or rcx, rax
    rcx = t230;

    // 0x142afb955: xor r14, rbx
    r14 = t231;

    // 0x142afb958: imul r14, r10
    r14 = t232;

    // 0x142afb95c: xor r14, r9
    r14 = t233;

    // 0x142afb969: xor r8, r14
    r8 = t234;

    // 0x142afb98b: sub rax, rsi
    rax = v10209;

    // 0x142afb98e: imul rax, rdi
    rax = v10211;

    // 0x142afb994: or r8, rcx
    r8 = t235;

    // 0x142afb997: sete dil
    rdi = t236;

    // 0x142afb9a5: mov r10, rdx
    r10 = v10093;

    // 0x142afb9a8: xor r10, r8
    r10 = t237;

    // 0x142afb9ab: imul r10, r8
    r10 = t238;

    // 0x142afb9af: mov rcx, r10
    rcx = v10250;

    // 0x142afb9b2: shr rcx, 0x3c
    rcx = t239;

    // 0x142afb9b6: mov rbx, r10
    rbx = v10250;

    // 0x142afb9b9: shr rbx, 0x20
    rbx = t240;

    // 0x142afb9bd: shr rbx, cl
    rbx = t241;

    // 0x142afb9c0: and edi, r15d
    rdi = t242;

    // 0x142afb9ca: xor rbx, r10
    rbx = t243;

    // 0x142afb9cd: imul rbx, r8
    rbx = t244;

    // 0x142afb9d1: xor rbx, r9
    rbx = t245;

    // 0x142afb9d4: add rax, rsi
    rax = v10219;

    // 0x142afb9d7: sub rbx, rax
    rbx = t246;

    // 0x142afb9e4: add rcx, rbx
    rcx = t247;

    // 0x142afb9e7: imul rcx, rdi
    rcx = t248;

    // 0x142afb9eb: add rcx, rax
    rcx = t249;

    // 0x142afb9ee: mov r10, rcx
    r10 = v10346;

    // 0x142afba0a: mov rsi, rcx
    rsi = v10358;

    // 0x142afba0d: mov rdi, rcx
    rdi = v10358;

    // 0x142afba17: mov rcx, rsi
    rcx = v10375;

    // 0x142afba1e: mov rdx, rsi
    rdx = v10375;

    // 0x142afba32: mov rbx, rdi
    rbx = v10366;

    // 0x142afba3c: mov rcx, rbx
    rcx = v10415;

    // 0x142afba43: mov r14, rbx
    r14 = v10415;

    // 0x142afba75: mov r8, rdi
    r8 = v10366;

    // 0x142afba7f: mov rcx, r8
    rcx = v10493;

    // 0x142afba86: mov rbx, r8
    rbx = v10493;

    // 0x142afbab1: mov rbx, rdi
    rbx = v10366;

    // 0x142afbab4: mov r9, rdi
    r9 = v10366;

    // 0x142afbac5: mov rcx, rbx
    rcx = v10573;

    // 0x142afbacc: mov r14, rbx
    r14 = v10573;

    // 0x142afbaf0: mov r8, qword ptr [rbp - 0x10]
    r8 = v7920;

    // 0x142afbb04: mov r13, r10
    r13 = v10354;

    // 0x142afbb07: sub rbx, r10
    rbx = t250;

    // 0x142afbb14: imul rbx, rcx
    rbx = v10651;

    // 0x142afbb20: mov rdi, rcx
    rdi = v10690;

    // 0x142afbb31: mov rsi, r9
    rsi = v10553;

    // 0x142afbb3b: mov rcx, rsi
    rcx = v10709;

    // 0x142afbb42: mov r14, rsi
    r14 = v10709;

    // 0x142afbb60: sub r14, r10
    r14 = t251;

    // 0x142afbb67: sub r14, rbx
    r14 = t252;

    // 0x142afbb78: add r10, r14
    r10 = t253;

    // 0x142afbb85: mov r11, qword ptr [rbp - 0x48]
    r11 = v8412;

    // 0x142afbb89: mov rsi, r11
    rsi = v10824;

    // 0x142afbb8c: xor rsi, rdx
    rsi = v10822;

    // 0x142afbb93: mov rcx, rsi
    rcx = v10835;

    // 0x142afbb9a: mov r14, rsi
    r14 = v10835;

    // 0x142afbbb5: mov r12, r11
    r12 = v10824;

    // 0x142afbbb8: xor r12, r15
    r12 = v10864;

    // 0x142afbbbf: mov rcx, r12
    rcx = v10886;

    // 0x142afbbc6: mov rax, r12
    rax = v10886;

    // 0x142afbbe2: mov r9, qword ptr [rbp - 0x28]
    r9 = v9444;

    // 0x142afbbf2: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v8799;

    // 0x142afbbfc: lea rdx, [rbx + r10]
    rdx = v10672;

    // 0x142afbc00: add rdx, r13
    rdx = t254;

    // 0x142afbc0d: sub rsi, rdx
    rsi = t255;

    // 0x142afbc46: mov r15, r11
    r15 = v10824;

    // 0x142afbc49: xor r15, r14
    r15 = v11041;

    // 0x142afbc50: mov rcx, r15
    rcx = v11052;

    // 0x142afbc57: mov r12, r15
    r12 = v11052;

    // 0x142afbc78: sete bl
    rbx = t256;

    // 0x142afbc88: mov r15, r11
    r15 = v10824;

    // 0x142afbc8b: xor r15, r14
    r15 = v11115;

    // 0x142afbc92: mov rcx, r15
    rcx = v11126;

    // 0x142afbc99: mov r12, r15
    r12 = v11126;

    // 0x142afbcd9: xor r11, r14
    r11 = v11215;

    // 0x142afbce0: mov rcx, r11
    rcx = v11224;

    // 0x142afbce7: mov r8, r11
    r8 = v11224;

    // 0x142afbcff: mov rax, r8
    rax = v11264;

    // 0x142afbd02: sub rax, qword ptr [rbp - 0x30]
    rax = t257;

    // 0x142afbd06: sub rax, qword ptr [rbp - 0x40]
    rax = t258;

    // 0x142afbd0a: sub rax, r10
    rax = v11292;

    // 0x142afbd0d: sub rax, rsi
    rax = v11300;

    // 0x142afbd1a: add rcx, rax
    rcx = t259;

    // 0x142afbd1d: add rdx, qword ptr [rbp - 0xe8]
    rdx = t260;

    // 0x142afbd24: add rdx, rsi
    rdx = v11326;

    // 0x142afbd31: add rax, rdx
    rax = t261;

    // 0x142afbd3e: mov r11, rdx
    r11 = v11354;

    // 0x142afbd41: add rax, rcx
    rax = v11344;

    // 0x142afbd51: mov rdx, qword ptr [rbp - 0x108]
    rdx = v9042;

    // 0x142afbd58: mov rax, rdx
    rax = v11403;

    // 0x142afbd5e: mov rsi, qword ptr [rbp - 0x18]
    rsi = v7874;

    // 0x142afbd62: sub rsi, rax
    rsi = v11414;

    // 0x142afbd65: mov rdi, qword ptr [rbp - 0x68]
    rdi = v9935;

    // 0x142afbd6d: add rsi, rax
    rsi = v11407;

    // 0x142afbd70: mov rax, qword ptr [rbp - 0xb0]
    rax = v10280;

    // 0x142afbd77: or rax, qword ptr [rbp - 0xb8]
    rax = t262;

    // 0x142afbd7e: mov r12, qword ptr [rbp - 0x70]
    r12 = v8176;

    // 0x142afbd82: sub r12, rsi
    r12 = v11447;

    // 0x142afbd85: imul r12, rax
    r12 = t263;

    // 0x142afbd89: mov r8, rax
    r8 = v11440;

    // 0x142afbd8c: mov r10, r12
    r10 = v11457;

    // 0x142afbd98: mov r12, rdx
    r12 = v11403;

    // 0x142afbd9b: mov rax, rdx
    rax = v11403;

    // 0x142afbda1: sub rax, rsi
    rax = v11486;

    // 0x142afbda4: sub rax, r10
    rax = t264;

    // 0x142afbdb5: sub rdx, rsi
    rdx = v11526;

    // 0x142afbdb8: sub rdx, r10
    rdx = t264;

    // 0x142afbdbb: mov rcx, qword ptr [rbp - 0x50]
    rcx = v8299;

    // 0x142afbdbf: sub rcx, rsi
    rcx = v11549;

    // 0x142afbdc2: sub rcx, r10
    rcx = t265;

    // 0x142afbdc5: add r10, rsi
    r10 = v11463;

    // 0x142afbdc8: mov rsi, qword ptr [rbp - 0x98]
    rsi = v10738;

    // 0x142afbdcf: or rsi, qword ptr [rbp - 0xa8]
    rsi = v10659;

    // 0x142afbdd6: imul rax, rsi
    rax = v11501;

    // 0x142afbdda: sub rdx, rax
    rdx = t266;

    // 0x142afbddd: sub rcx, rax
    rcx = t267;

    // 0x142afbde0: add r10, rax
    r10 = t268;

    // 0x142afbde3: mov rbx, qword ptr [rbp - 0x90]
    rbx = v10987;

    // 0x142afbdee: sub rcx, rdx
    rcx = v11596;

    // 0x142afbdf1: add r10, rdx
    r10 = v11604;

    // 0x142afbdf8: add r10, rcx
    r10 = v11626;

    // 0x142afbdff: mov r14, qword ptr [rbp - 0x110]
    r14 = v8137;

    // 0x142afbe06: mov rdx, qword ptr [rbp - 0x58]
    rdx = v8043;

    // 0x142afbe0a: sub rdx, r14
    rdx = t269;

    // 0x142afbe0d: mov rax, rdi
    rax = v11424;

    // 0x142afbe14: lea rcx, [r14 + rax]
    rcx = v11657;

    // 0x142afbe18: mov r9, qword ptr [rbp - 0xe0]
    r9 = v8150;

    // 0x142afbe1f: sub r9, rcx
    r9 = t270;

    // 0x142afbe26: imul r9, r8
    r9 = t271;

    // 0x142afbe2a: add rax, r9
    rax = v11698;

    // 0x142afbe2d: sub rdx, rax
    rdx = t272;

    // 0x142afbe30: mov rax, qword ptr [rbp - 0xc8]
    rax = v8163;

    // 0x142afbe37: sub rax, rcx
    rax = t273;

    // 0x142afbe3a: sub rax, r9
    rax = t274;

    // 0x142afbe3d: add r9, rcx
    r9 = t275;

    // 0x142afbe40: mov r10, rsi
    r10 = v11577;

    // 0x142afbe47: mov rcx, rsi
    rcx = v11577;

    // 0x142afbe4a: or rcx, rbx
    rcx = v11757;

    // 0x142afbe51: imul rax, rcx
    rax = v11728;

    // 0x142afbe55: sub rdx, rax
    rdx = t276;

    // 0x142afbe58: add r9, rax
    r9 = t277;

    // 0x142afbe63: add r9, rdx
    r9 = v11789;

    // 0x142afbe6a: mov al, byte ptr [rbp - 0x60]
    rax = t278;

    // 0x142afbe72: or al, byte ptr [rbp - 0x10]
    rax = t279;

    // 0x142afbe75: and al, cl
    rax = t278;

    // 0x142afbe77: mov ecx, eax
    rcx = t280;

    // 0x142afbe79: mov rax, r11
    rax = v11365;

    // 0x142afbe7c: or rax, rbx
    rax = v11612;

    // 0x142afbe82: or rdx, rax
    rdx = v11861;

    // 0x142afbe9c: add rcx, qword ptr [rbp - 0xf0]
    rcx = v10366;

    // 0x142afbea7: mov rdx, qword ptr [rbp - 0x20]
    rdx = v8085;

    // 0x142afbeab: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v8124;

    // 0x142afbeb2: sub rdx, rsi
    rdx = v11917;

    // 0x142afbeb5: mov rcx, r8
    rcx = v11461;

    // 0x142afbeb8: or rcx, rdi
    rcx = v11929;

    // 0x142afbebb: imul rcx, rdx
    rcx = t281;

    // 0x142afbebf: mov rdi, qword ptr [rbp - 0x128]
    rdi = v8243;

    // 0x142afbec6: sub rdi, rsi
    rdi = v11942;

    // 0x142afbec9: sub rdi, rcx
    rdi = t282;

    // 0x142afbecc: sub rdx, rcx
    rdx = t283;

    // 0x142afbecf: add rcx, rsi
    rcx = v11938;

    // 0x142afbed2: imul rdi, r10
    rdi = v11952;

    // 0x142afbed6: add rcx, rdi
    rcx = t284;

    // 0x142afbed9: sub rdx, rdi
    rdx = t285;

    // 0x142afbee0: add rdx, rcx
    rdx = v11980;

    // 0x142afbeea: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v8189;

    // 0x142afbef1: or eax, ecx
    rax = t286;

    // 0x142afbef3: lea esi, [r12 + rcx]
    rsi = t287;

    // 0x142afbef7: mov rdi, rcx
    rdi = v12021;

    // 0x142afbefa: mov ecx, esi
    rcx = t287;

    // 0x142afbf0a: and ecx, r11d
    rcx = t288;

    // 0x142afbf10: mov rax, rdi
    rax = v12034;

    // 0x142afbf13: mov r15, rdi
    r15 = v12034;

    // 0x142afbf16: shr rax, 0x1e
    rax = t289;

    // 0x142afbf1a: mov r13, r12
    r13 = v11482;

    // 0x142afbf27: lea ebx, [rax + r13]
    rbx = t290;

    // 0x142afbf2b: or r13d, eax
    r13 = t291;

    // 0x142afbf32: seta dil
    rdi = t292;

    // 0x142afbf3b: seta r8b
    r8 = t293;

    // 0x142afbf3f: add ebx, edi
    rbx = t294;

    // 0x142afbf41: mov edx, ebx
    rdx = t294;

    // 0x142afbf43: sub ebx, r13d
    rbx = t295;

    // 0x142afbf46: sub ebx, r8d
    rbx = t296;

    // 0x142afbf49: mov r9d, ebx
    r9 = t296;

    // 0x142afbf4c: shl rbx, 0x1e
    rbx = t297;

    // 0x142afbf50: or rsi, rbx
    rsi = v12177;

    // 0x142afbf53: and edx, r11d
    rdx = t298;

    // 0x142afbf56: and r9d, r11d
    r9 = t299;

    // 0x142afbf59: mov rcx, r15
    rcx = v12074;

    // 0x142afbf5c: shr rcx, 0x3c
    rcx = t300;

    // 0x142afbf60: mov r15, r12
    r15 = v11482;

    // 0x142afbf6a: or bl, cl
    rbx = t301;

    // 0x142afbf6f: seta r10b
    r10 = t302;

    // 0x142afbf73: add eax, edi
    rax = t303;

    // 0x142afbf7a: sete al
    rax = t304;

    // 0x142afbf7d: and dil, al
    rdi = t305;

    // 0x142afbf80: or dil, r10b
    rdi = t306;

    // 0x142afbf86: seta al
    rax = t307;

    // 0x142afbf89: add r13d, r8d
    r13 = t308;

    // 0x142afbf8c: neg r13d
    r13 = t309;

    // 0x142afbf96: sete dl
    rdx = t310;

    // 0x142afbf99: add r15b, cl
    r15 = t301;

    // 0x142afbf9c: add r15b, dil
    r15 = t311;

    // 0x142afbf9f: and r8b, dl
    r8 = t312;

    // 0x142afbfa2: or r8b, al
    r8 = t313;

    // 0x142afbfa5: add r8b, bl
    r8 = t314;

    // 0x142afbfa8: sub r15b, r8b
    r15 = t315;

    // 0x142afbfb5: and rdi, rsi
    rdi = t316;

    // 0x142afbfb8: movzx eax, r15b
    rax = t317;

    // 0x142afbfbc: shl rax, 0x3c
    rax = t318;

    // 0x142afbfc0: or rdi, rax
    rdi = t319;

    // 0x142afbfc3: mov rcx, r12
    rcx = v11482;

    // 0x142afbfc6: or rcx, r14
    rcx = v11657;

    // 0x142afbfc9: lea rax, [r12 + r14]
    rax = v11657;

    // 0x142afbfcd: mov r8, rax
    r8 = v12395;

    // 0x142afbfd0: sub r8, rcx
    r8 = t320;

    // 0x142afbfd3: mov r13, qword ptr [rbp - 0x80]
    r13 = v8111;

    // 0x142afbfd7: sub r13, rdi
    r13 = t321;

    // 0x142afbfe3: add rdi, r13
    rdi = v12379;

    // 0x142afbfe6: mov r11, qword ptr [rbp - 0xc8]
    r11 = v8163;

    // 0x142afbfed: sub r11, rdi
    r11 = t322;

    // 0x142afbff0: imul r11, qword ptr [rbp - 0x18]
    r11 = t323;

    // 0x142afbfff: mov rdx, r14
    rdx = v11657;

    // 0x142afc002: and rdx, rcx
    rdx = t324;

    // 0x142afc005: mov rsi, rax
    rsi = v12395;

    // 0x142afc008: and rsi, rcx
    rsi = t325;

    // 0x142afc00b: mov r15, r12
    r15 = v11482;

    // 0x142afc012: mov r9, r14
    r9 = v11657;

    // 0x142afc015: shr r9, 0x22
    r9 = t326;

    // 0x142afc01c: or ebx, r9d
    rbx = t327;

    // 0x142afc022: adc r15d, r9d
    r15 = t328;

    // 0x142afc025: and rcx, r8
    rcx = t329;

    // 0x142afc02b: sbb r15d, ebx
    r15 = t330;

    // 0x142afc02e: shl r15, 0x22
    r15 = t331;

    // 0x142afc032: or r15, rcx
    r15 = t332;

    // 0x142afc035: mov rsi, r15
    rsi = v12550;

    // 0x142afc038: sub rsi, rdi
    rsi = t333;

    // 0x142afc03b: sub rsi, r11
    rsi = t334;

    // 0x142afc03e: imul rsi, qword ptr [rbp - 0x28]
    rsi = v12567;

    // 0x142afc043: lea rdx, [rdi + r11]
    rdx = t335;

    // 0x142afc047: add rdx, rsi
    rdx = t336;

    // 0x142afc054: mov r9, r12
    r9 = v11482;

    // 0x142afc05a: and rax, rcx
    rax = t337;

    // 0x142afc05d: mov r10, r14
    r10 = v11657;

    // 0x142afc060: shr r10, 0x27
    r10 = t338;

    // 0x142afc06b: or ebx, r10d
    rbx = t339;

    // 0x142afc071: adc r12d, r10d
    r12 = t340;

    // 0x142afc074: and r8, rcx
    r8 = t341;

    // 0x142afc07a: sbb r12d, ebx
    r12 = t342;

    // 0x142afc07d: sub r8, rdi
    r8 = t343;

    // 0x142afc080: shl r12, 0x27
    r12 = t344;

    // 0x142afc084: add r8, r12
    r8 = t345;

    // 0x142afc087: sub r8, r11
    r8 = t346;

    // 0x142afc08a: add r11, r13
    r11 = v12450;

    // 0x142afc08d: mov rdi, qword ptr [rbp - 0x80]
    rdi = v12409;

    // 0x142afc091: sub rdi, r11
    rdi = t347;

    // 0x142afc094: sub r8, rsi
    r8 = t348;

    // 0x142afc097: sub rdi, rsi
    rdi = t349;

    // 0x142afc09a: mov rbx, qword ptr [rbp - 0x90]
    rbx = v10987;

    // 0x142afc0a5: add rdx, r8
    rdx = v12581;

    // 0x142afc0a8: sub rdi, r8
    rdi = v12731;

    // 0x142afc0ab: mov r13, qword ptr [rbp - 0x30]
    r13 = v11365;

    // 0x142afc0b3: add rdi, rdx
    rdi = v12745;

    // 0x142afc0b6: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v8124;

    // 0x142afc0bd: mov rax, qword ptr [rbp - 0x148]
    rax = v8449;

    // 0x142afc0c4: sub rax, rsi
    rax = v12777;

    // 0x142afc0d9: sub r9, rax
    r9 = v12793;

    // 0x142afc0dc: add rax, rsi
    rax = v12775;

    // 0x142afc0e3: add r9, rax
    r9 = v12805;

    // 0x142afc0e6: sub r14, r15
    r14 = t350;

    // 0x142afc0ee: add r14, r15
    r14 = v12550;

    // 0x142afc0f1: mov r8, r14
    r8 = v12837;

    // 0x142afc0f4: mov rcx, rsi
    rcx = v12775;

    // 0x142afc135: mov r10, qword ptr [rbp - 0x130]
    r10 = v9337;

    // 0x142afc13c: mov r11, qword ptr [rbp - 0x118]
    r11 = v9502;

    // 0x142afc14a: mov r12, qword ptr [rbp - 0xf8]
    r12 = v7358;

    // 0x142afc151: mov r11, qword ptr [rbp - 0x40]
    r11 = v11367;

    // 0x142afc159: mov rcx, qword ptr [rbp - 0x70]
    rcx = v11638;

    // 0x142afc162: mov rcx, qword ptr [rbp - 0x50]
    rcx = v11812;

    // 0x142afc16b: mov rcx, qword ptr [rbp - 0x60]
    rcx = v11898;

    // 0x142afc174: mov rcx, qword ptr [rbp - 0x20]
    rcx = v12000;

    // 0x142afc1aa: or rax, rcx
    rax = v13082;

    // 0x142afc1ad: mov r14, qword ptr [rbp - 0x18]
    r14 = v11461;

    // 0x142afc1b1: mov rcx, r14
    rcx = v13110;

    // 0x142afc1b4: mov r9, qword ptr [rbp - 0xa8]
    r9 = v10659;

    // 0x142afc1bb: or rcx, r9
    rcx = t351;

    // 0x142afc1be: mov r10, qword ptr [rbp - 0x98]
    r10 = v10738;

    // 0x142afc1c5: or rcx, r10
    rcx = v13116;

    // 0x142afc1c8: mov r15, qword ptr [rbp - 0x68]
    r15 = v9935;

    // 0x142afc1cc: or rcx, r15
    rcx = v13125;

    // 0x142afc1cf: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v8150;

    // 0x142afc1d6: sub rdx, rax
    rdx = v13141;

    // 0x142afc1d9: imul rcx, rdx
    rcx = t352;

    // 0x142afc1dd: mov rsi, qword ptr [rbp - 0x158]
    rsi = v8572;

    // 0x142afc1e4: sub rsi, rax
    rsi = v13155;

    // 0x142afc1e7: add rax, rcx
    rax = v13151;

    // 0x142afc1ea: sub rsi, rcx
    rsi = t353;

    // 0x142afc1ed: sub rdx, rcx
    rdx = t354;

    // 0x142afc1f4: add rax, rsi
    rax = v13165;

    // 0x142afc1f7: sub rdx, rsi
    rdx = v13181;

    // 0x142afc1fe: add rdx, rax
    rdx = v13193;

    // 0x142afc209: mov rax, qword ptr [rbp - 0xd0]
    rax = v8189;

    // 0x142afc210: sub rax, qword ptr [rbp - 0x140]
    rax = t355;

    // 0x142afc217: sub rax, qword ptr [rbp - 0x170]
    rax = t356;

    // 0x142afc228: add rcx, rax
    rcx = t357;

    // 0x142afc22b: mov al, byte ptr [rbp - 0x10]
    rax = t358;

    // 0x142afc22e: or al, byte ptr [rbp - 2]
    rax = t359;

    // 0x142afc237: mov rdx, rax
    rdx = v13271;

    // 0x142afc23a: or rdx, r13
    rdx = v13278;

    // 0x142afc23d: imul rdx, rcx
    rdx = v13252;

    // 0x142afc241: add rdx, qword ptr [rbp - 0x178]
    rdx = t360;

    // 0x142afc248: mov r8, qword ptr [rbp - 0x180]
    r8 = v8215;

    // 0x142afc260: mov rdi, qword ptr [rbp - 0x190]
    rdi = v8202;

    // 0x142afc294: mov rdx, qword ptr [rbp - 0x100]
    rdx = v11028;

    // 0x142afc29d: or rdx, rax
    rdx = v13271;

    // 0x142afc2a4: imul rdx, rsi
    rdx = v13323;

    // 0x142afc2c6: mov rcx, qword ptr [rbp - 0x188]
    rcx = v8228;

    // 0x142afc2cd: mov rdx, qword ptr [rbp - 0x120]
    rdx = v9567;

    // 0x142afc2d4: sub rcx, rdx
    rcx = v13430;

    // 0x142afc2db: add rdx, rcx
    rdx = v13442;

    // 0x142afc2de: mov rax, qword ptr [rbp - 0x78]
    rax = v8072;

    // 0x142afc2e2: sub rax, rdx
    rax = v13454;

    // 0x142afc2e5: mov rsi, rdx
    rsi = v13446;

    // 0x142afc2e8: imul rax, r14
    rax = t361;

    // 0x142afc2ec: add rcx, rax
    rcx = v13466;

    // 0x142afc2ef: neg rcx
    rcx = t362;

    // 0x142afc2f2: imul rcx, qword ptr [rbp - 0x58]
    rcx = v13478;

    // 0x142afc2f7: mov rdx, qword ptr [rbp - 0x198]
    rdx = v8352;

    // 0x142afc2fe: sub rdx, rsi
    rdx = v13490;

    // 0x142afc301: sub rdx, rax
    rdx = t363;

    // 0x142afc304: add rax, rsi
    rax = v13466;

    // 0x142afc307: sub rdx, rcx
    rdx = t364;

    // 0x142afc30a: add rax, rcx
    rax = t365;

    // 0x142afc311: add rax, rdx
    rax = v13524;

    // 0x142afc31c: mov rcx, qword ptr [rbp - 0x138]
    rcx = v9772;

    // 0x142afc323: mov rdx, qword ptr [rbp - 0x48]
    rdx = v11264;

    // 0x142afc337: add rcx, qword ptr [rbp - 0xe8]
    rcx = t366;

    // 0x142afc33e: mov rdx, rcx
    rdx = v13577;

    // 0x142afc34b: add rcx, rdx
    rcx = t367;

    // 0x142afc352: add rcx, rax
    rcx = v13589;

    // 0x142afc383: add rcx, rdx
    rcx = v13632;

    // 0x142afc386: imul rcx, qword ptr [rbp - 0xb8]
    rcx = v13634;

    // 0x142afc39e: imul rsi, qword ptr [rbp - 0xb0]
    rsi = t368;

    // 0x142afc3a6: sub rdx, rsi
    rdx = t369;

    // 0x142afc3b3: add rdi, rdx
    rdi = t370;

    // 0x142afc3b6: imul rdi, r9
    rdi = v13678;

    // 0x142afc3ba: sub rdx, rdi
    rdx = t371;

    // 0x142afc3c7: add r8, rdx
    r8 = t372;

    // 0x142afc3ce: sub rdx, r8
    rdx = v13690;

    // 0x142afc3db: add r9, rdx
    r9 = t373;

    // 0x142afc3e2: sub rdx, r9
    rdx = v13712;

    // 0x142afc3ef: add r10, rdx
    r10 = t374;

    // 0x142afc3f6: add rax, qword ptr [rbp - 0xd8]
    rax = v8098;

    // 0x142afc400: add rax, rsi
    rax = t375;

    // 0x142afc403: add rax, rdi
    rax = t376;

    // 0x142afc406: add rax, r8
    rax = v13780;

    // 0x142afc409: add rax, r9
    rax = v13788;

    // 0x142afc40c: add rax, r10
    rax = v13796;

    // 0x142afc419: add rcx, rax
    rcx = t377;

    // 0x142afc41c: add rcx, r11
    rcx = t378;

    // 0x142afc426: pop rbp
    rbp = v7834;

    // 0x1403e3eb8: mov rsp, r12
    rsp = v12972;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v12987;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v13000;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v13013;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v13026;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v7423;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v12767;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v12817;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v12845;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v13213;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v13291;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v13536;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v13862;

    // 0x14014ff7b: mov rax, rcx
    rax = v13856;

    // 0x14014ff88: mov r10, rsi
    r10 = v13990;

    // 0x14014ff8b: imul r10, r8
    r10 = t379;

    // 0x14014ff8f: mov rbx, r10
    rbx = v13998;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t380;

    // 0x14014ff96: mov rcx, r10
    rcx = v13998;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t381;

    // 0x14014ff9d: shr rbx, cl
    rbx = t382;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v13912;

    // 0x14014ffa3: xor rbx, r10
    rbx = t383;

    // 0x14014ffa6: imul rbx, r8
    rbx = t384;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t385;

    // 0x14014ffad: shl rax, 0x30
    rax = t386;

    // 0x14014ffb1: or rax, r9
    rax = t387;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t388;

    // 0x14014ffc9: neg rcx
    rcx = t389;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t390;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t391;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t392;

    // 0x14014fff8: imul rdx, rbx
    rdx = t393;

    // 0x140150003: sub r9, rdx
    r9 = t394;

    // 0x140150006: mov rdx, rax
    rdx = v14054;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t395;
    *(uint8_t*)0x7fff001fee4e = t396;
    *(uint8_t*)0x7fff001fee4d = t397;
    *(uint8_t*)0x7fff001fee4c = t398;
    *(uint8_t*)0x7fff001fee4b = t399;
    *(uint8_t*)0x7fff001fee4a = t400;
    *(uint8_t*)0x7fff001fee49 = t401;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d068: movups xmmword ptr [rsp + 0x18], xmm2
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint8_t*)0x7fff001fee58 = 0x0;
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint128_t*)0x7fff001fee50 = 0x0;

    // 0x14038d06d: movups xmmword ptr [rsp + 0x28], xmm12
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x0;
    *(uint8_t*)0x7fff001fee6c = 0x0;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x0;
    *(uint8_t*)0x7fff001fee69 = 0x0;
    *(uint8_t*)0x7fff001fee68 = 0x0;
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x0;
    *(uint8_t*)0x7fff001fee64 = 0x0;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x0;
    *(uint8_t*)0x7fff001fee61 = 0x0;
    *(uint128_t*)0x7fff001fee60 = 0x0;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t402;
    *(uint8_t*)0x7fff001fee76 = t403;
    *(uint8_t*)0x7fff001fee75 = t404;
    *(uint8_t*)0x7fff001fee74 = t405;
    *(uint8_t*)0x7fff001fee73 = t406;
    *(uint8_t*)0x7fff001fee72 = t407;
    *(uint8_t*)0x7fff001fee71 = t408;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
    *(uint8_t*)0x7fff001fee87 = 0x0;
    *(uint8_t*)0x7fff001fee86 = 0x0;
    *(uint8_t*)0x7fff001fee85 = 0x0;
    *(uint8_t*)0x7fff001fee84 = 0x0;
    *(uint8_t*)0x7fff001fee83 = 0x0;
    *(uint8_t*)0x7fff001fee82 = 0x0;
    *(uint8_t*)0x7fff001fee81 = 0x0;
    *(uint8_t*)0x7fff001fee80 = 0x0;
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x0;
    *(uint8_t*)0x7fff001fee7b = 0x0;
    *(uint8_t*)0x7fff001fee7a = 0x0;
    *(uint8_t*)0x7fff001fee79 = 0x0;
    *(uint128_t*)0x7fff001fee78 = 0x0;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t409;
    *(uint8_t*)0x7fff001fee96 = t410;
    *(uint8_t*)0x7fff001fee95 = t411;
    *(uint8_t*)0x7fff001fee94 = t412;
    *(uint8_t*)0x7fff001fee93 = t413;
    *(uint8_t*)0x7fff001fee92 = t414;
    *(uint8_t*)0x7fff001fee91 = t415;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d088: movups xmmword ptr [rsp + 0x60], xmm3
    *(uint8_t*)0x7fff001feea7 = 0x0;
    *(uint8_t*)0x7fff001feea6 = 0x0;
    *(uint8_t*)0x7fff001feea5 = 0x0;
    *(uint8_t*)0x7fff001feea4 = 0x0;
    *(uint8_t*)0x7fff001feea3 = 0x0;
    *(uint8_t*)0x7fff001feea2 = 0x0;
    *(uint8_t*)0x7fff001feea1 = 0x0;
    *(uint8_t*)0x7fff001feea0 = 0x0;
    *(uint8_t*)0x7fff001fee9f = 0x0;
    *(uint8_t*)0x7fff001fee9e = 0x0;
    *(uint8_t*)0x7fff001fee9d = 0x0;
    *(uint8_t*)0x7fff001fee9c = 0x0;
    *(uint8_t*)0x7fff001fee9b = 0x0;
    *(uint8_t*)0x7fff001fee9a = 0x0;
    *(uint8_t*)0x7fff001fee99 = 0x0;
    *(uint128_t*)0x7fff001fee98 = 0x0;

    // 0x14038d08d: movups xmmword ptr [rsp + 0x70], xmm8
    *(uint8_t*)0x7fff001feeb7 = 0x0;
    *(uint8_t*)0x7fff001feeb6 = 0x0;
    *(uint8_t*)0x7fff001feeb5 = 0x0;
    *(uint8_t*)0x7fff001feeb4 = 0x0;
    *(uint8_t*)0x7fff001feeb3 = 0x0;
    *(uint8_t*)0x7fff001feeb2 = 0x0;
    *(uint8_t*)0x7fff001feeb1 = 0x0;
    *(uint8_t*)0x7fff001feeb0 = 0x0;
    *(uint8_t*)0x7fff001feeaf = 0x0;
    *(uint8_t*)0x7fff001feeae = 0x0;
    *(uint8_t*)0x7fff001feead = 0x0;
    *(uint8_t*)0x7fff001feeac = 0x0;
    *(uint8_t*)0x7fff001feeab = 0x0;
    *(uint8_t*)0x7fff001feeaa = 0x0;
    *(uint8_t*)0x7fff001feea9 = 0x0;
    *(uint128_t*)0x7fff001feea8 = 0x0;

    // 0x14038d093: movups xmmword ptr [rsp + 0x80], xmm5
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint8_t*)0x7fff001feec0 = 0x0;
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint128_t*)0x7fff001feeb8 = 0x0;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t416;
    *(uint8_t*)0x7fff001feece = t417;
    *(uint8_t*)0x7fff001feecd = t418;
    *(uint8_t*)0x7fff001feecc = t419;
    *(uint8_t*)0x7fff001feecb = t420;
    *(uint8_t*)0x7fff001feeca = t421;
    *(uint8_t*)0x7fff001feec9 = t422;
    *(uint64_t*)0x7fff001feec8 = v2058;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint64_t*)0x7fff001feed0 = v2267;

    // 0x14038d0af: movups xmmword ptr [rsp + 0xa0], xmm15
    *(uint8_t*)0x7fff001feee7 = 0x0;
    *(uint8_t*)0x7fff001feee6 = 0x0;
    *(uint8_t*)0x7fff001feee5 = 0x0;
    *(uint8_t*)0x7fff001feee4 = 0x0;
    *(uint8_t*)0x7fff001feee3 = 0x0;
    *(uint8_t*)0x7fff001feee2 = 0x0;
    *(uint8_t*)0x7fff001feee1 = 0x0;
    *(uint8_t*)0x7fff001feee0 = 0x0;
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x0;
    *(uint8_t*)0x7fff001feedb = 0x0;
    *(uint8_t*)0x7fff001feeda = 0x0;
    *(uint8_t*)0x7fff001feed9 = 0x0;
    *(uint128_t*)0x7fff001feed8 = 0x0;

    // 0x14038d0b8: push rax
    *(uint64_t*)0x7fff001fee30 = v2281;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v2315;

    // 0x14038d0ca: movups xmmword ptr [rsp + 0xb8], xmm7
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x0;
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x0;
    *(uint8_t*)0x7fff001feef9 = 0x0;
    *(uint8_t*)0x7fff001feef8 = 0x0;
    *(uint8_t*)0x7fff001feef7 = 0x0;
    *(uint8_t*)0x7fff001feef6 = 0x0;
    *(uint8_t*)0x7fff001feef5 = 0x0;
    *(uint8_t*)0x7fff001feef4 = 0x0;
    *(uint8_t*)0x7fff001feef3 = 0x0;
    *(uint8_t*)0x7fff001feef2 = 0x0;
    *(uint8_t*)0x7fff001feef1 = 0x0;
    *(uint128_t*)0x7fff001feef0 = 0x0;

    // 0x14038d171: push rax
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t423;
    *(uint8_t*)0x7fff001fee26 = t424;
    *(uint8_t*)0x7fff001fee25 = t425;
    *(uint8_t*)0x7fff001fee24 = t426;
    *(uint8_t*)0x7fff001fee23 = t427;
    *(uint8_t*)0x7fff001fee22 = t428;
    *(uint8_t*)0x7fff001fee21 = t429;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x0;
    *(uint8_t*)0x7fff001fef04 = 0x1;
    *(uint8_t*)0x7fff001fef03 = 0x40;
    *(uint8_t*)0x7fff001fef02 = 0x0;
    *(uint8_t*)0x7fff001fef01 = 0x3d;
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0d7: movups xmmword ptr [rsp + 0xd0], xmm14
    *(uint8_t*)0x7fff001fef17 = 0x0;
    *(uint8_t*)0x7fff001fef16 = 0x0;
    *(uint8_t*)0x7fff001fef15 = 0x0;
    *(uint8_t*)0x7fff001fef14 = 0x0;
    *(uint8_t*)0x7fff001fef13 = 0x0;
    *(uint8_t*)0x7fff001fef12 = 0x0;
    *(uint8_t*)0x7fff001fef11 = 0x0;
    *(uint8_t*)0x7fff001fef10 = 0x0;
    *(uint8_t*)0x7fff001fef0f = 0x0;
    *(uint8_t*)0x7fff001fef0e = 0x0;
    *(uint8_t*)0x7fff001fef0d = 0x0;
    *(uint8_t*)0x7fff001fef0c = 0x0;
    *(uint8_t*)0x7fff001fef0b = 0x0;
    *(uint8_t*)0x7fff001fef0a = 0x0;
    *(uint8_t*)0x7fff001fef09 = 0x0;
    *(uint128_t*)0x7fff001fef08 = 0x0;

    // 0x14038d0e0: movups xmmword ptr [rsp + 0xe0], xmm6
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint8_t*)0x7fff001fef20 = 0x0;
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t430;
    *(uint8_t*)0x7fff001fef2e = t431;
    *(uint8_t*)0x7fff001fef2d = t432;
    *(uint8_t*)0x7fff001fef2c = t433;
    *(uint8_t*)0x7fff001fef2b = t434;
    *(uint8_t*)0x7fff001fef2a = t435;
    *(uint8_t*)0x7fff001fef29 = t436;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t437;
    *(uint8_t*)0x7fff001fef3e = t438;
    *(uint8_t*)0x7fff001fef3d = t439;
    *(uint8_t*)0x7fff001fef3c = t440;
    *(uint8_t*)0x7fff001fef3b = t441;
    *(uint8_t*)0x7fff001fef3a = t442;
    *(uint8_t*)0x7fff001fef39 = t443;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t444;
    *(uint8_t*)0x7fff001fef46 = t445;
    *(uint8_t*)0x7fff001fef45 = t446;
    *(uint8_t*)0x7fff001fef44 = t447;
    *(uint8_t*)0x7fff001fef43 = t448;
    *(uint8_t*)0x7fff001fef42 = t449;
    *(uint8_t*)0x7fff001fef41 = t450;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d108: mov qword ptr [rsp + 0x110], r11
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = 0x0;

    // 0x14038d110: movups xmmword ptr [rsp + 0x118], xmm11
    *(uint8_t*)0x7fff001fef5f = 0x0;
    *(uint8_t*)0x7fff001fef5e = 0x0;
    *(uint8_t*)0x7fff001fef5d = 0x0;
    *(uint8_t*)0x7fff001fef5c = 0x0;
    *(uint8_t*)0x7fff001fef5b = 0x0;
    *(uint8_t*)0x7fff001fef5a = 0x0;
    *(uint8_t*)0x7fff001fef59 = 0x0;
    *(uint8_t*)0x7fff001fef58 = 0x0;
    *(uint8_t*)0x7fff001fef57 = 0x0;
    *(uint8_t*)0x7fff001fef56 = 0x0;
    *(uint8_t*)0x7fff001fef55 = 0x0;
    *(uint8_t*)0x7fff001fef54 = 0x0;
    *(uint8_t*)0x7fff001fef53 = 0x0;
    *(uint8_t*)0x7fff001fef52 = 0x0;
    *(uint8_t*)0x7fff001fef51 = 0x0;
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t451;
    *(uint8_t*)0x7fff001fef66 = t452;
    *(uint8_t*)0x7fff001fef65 = t453;
    *(uint8_t*)0x7fff001fef64 = t454;
    *(uint8_t*)0x7fff001fef63 = t455;
    *(uint8_t*)0x7fff001fef62 = t456;
    *(uint8_t*)0x7fff001fef61 = t457;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d121: mov qword ptr [rsp + 0x130], r10
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = 0x0;

    // 0x14038d129: movups xmmword ptr [rsp + 0x138], xmm4
    *(uint8_t*)0x7fff001fef7f = 0x0;
    *(uint8_t*)0x7fff001fef7e = 0x0;
    *(uint8_t*)0x7fff001fef7d = 0x0;
    *(uint8_t*)0x7fff001fef7c = 0x0;
    *(uint8_t*)0x7fff001fef7b = 0x0;
    *(uint8_t*)0x7fff001fef7a = 0x0;
    *(uint8_t*)0x7fff001fef79 = 0x0;
    *(uint8_t*)0x7fff001fef78 = 0x0;
    *(uint8_t*)0x7fff001fef77 = 0x0;
    *(uint8_t*)0x7fff001fef76 = 0x0;
    *(uint8_t*)0x7fff001fef75 = 0x0;
    *(uint8_t*)0x7fff001fef74 = 0x0;
    *(uint8_t*)0x7fff001fef73 = 0x0;
    *(uint8_t*)0x7fff001fef72 = 0x0;
    *(uint8_t*)0x7fff001fef71 = 0x0;
    *(uint128_t*)0x7fff001fef70 = 0x0;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x0;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x0;
    *(uint8_t*)0x7fff001fef89 = 0x0;
    *(uint8_t*)0x7fff001fef88 = 0x0;
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t458;
    *(uint8_t*)0x7fff001fef96 = t459;
    *(uint8_t*)0x7fff001fef95 = t460;
    *(uint8_t*)0x7fff001fef94 = t461;
    *(uint8_t*)0x7fff001fef93 = t462;
    *(uint8_t*)0x7fff001fef92 = t463;
    *(uint8_t*)0x7fff001fef91 = t464;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t465;
    *(uint8_t*)0x7fff001fef9e = t466;
    *(uint8_t*)0x7fff001fef9d = t467;
    *(uint8_t*)0x7fff001fef9c = t468;
    *(uint8_t*)0x7fff001fef9b = t469;
    *(uint8_t*)0x7fff001fef9a = t470;
    *(uint8_t*)0x7fff001fef99 = t471;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t472;
    *(uint8_t*)0x7fff001fefb6 = t473;
    *(uint8_t*)0x7fff001fefb5 = t474;
    *(uint8_t*)0x7fff001fefb4 = t475;
    *(uint8_t*)0x7fff001fefb3 = t476;
    *(uint8_t*)0x7fff001fefb2 = t477;
    *(uint8_t*)0x7fff001fefb1 = t478;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint8_t*)0x7fff001fefc0 = 0x0;
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint8_t*)0x7fff001fefd0 = 0x0;
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x140472ab6: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14017186a: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14017187b: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14152c1cc: push rbp
    *(uint8_t*)0x7fff001fee37 = t451;
    *(uint8_t*)0x7fff001fee36 = t452;
    *(uint8_t*)0x7fff001fee35 = t453;
    *(uint8_t*)0x7fff001fee34 = t454;
    *(uint8_t*)0x7fff001fee33 = t455;
    *(uint8_t*)0x7fff001fee32 = t456;
    *(uint8_t*)0x7fff001fee31 = t457;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14152c1fe: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xa218885d0369f8e1;

    // 0x14152c211: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xa218885d0369f8e2;

    // 0x14152c218: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v2836;

    // 0x14152c32b: mov qword ptr [rbp - 0x20], r15
    *(uint64_t*)0x7fff001fee10 = v2794;

    // 0x14152c34f: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = t479;
    *(uint8_t*)0x7fff001fed0e = t480;
    *(uint8_t*)0x7fff001fed0d = t481;
    *(uint8_t*)0x7fff001fed0c = t482;
    *(uint8_t*)0x7fff001fed0b = t483;
    *(uint8_t*)0x7fff001fed0a = t484;
    *(uint8_t*)0x7fff001fed09 = t485;
    *(uint64_t*)0x7fff001fed08 = v3193;

    // 0x14152c38a: mov qword ptr [rbp - 0x120], r9
    *(uint64_t*)0x7fff001fed10 = v2851;

    // 0x14152c394: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001feda0 = v3268;

    // 0x14152c39f: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t486;
    *(uint8_t*)0x7fff001fedbe = t487;
    *(uint8_t*)0x7fff001fedbd = t488;
    *(uint8_t*)0x7fff001fedbc = t489;
    *(uint8_t*)0x7fff001fedbb = t490;
    *(uint8_t*)0x7fff001fedba = t491;
    *(uint8_t*)0x7fff001fedb9 = t492;
    *(uint64_t*)0x7fff001fedb8 = v3281;

    // 0x14152c3a7: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t493;
    *(uint8_t*)0x7fff001fedb6 = t494;
    *(uint8_t*)0x7fff001fedb5 = t495;
    *(uint8_t*)0x7fff001fedb4 = t496;
    *(uint8_t*)0x7fff001fedb3 = t497;
    *(uint8_t*)0x7fff001fedb2 = t498;
    *(uint8_t*)0x7fff001fedb1 = t499;
    *(uint64_t*)0x7fff001fedb0 = v3294;

    // 0x14152c3af: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v3307;

    // 0x14152c3b7: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t500;
    *(uint8_t*)0x7fff001fed3e = t501;
    *(uint8_t*)0x7fff001fed3d = t502;
    *(uint8_t*)0x7fff001fed3c = t503;
    *(uint8_t*)0x7fff001fed3b = t504;
    *(uint8_t*)0x7fff001fed3a = t505;
    *(uint8_t*)0x7fff001fed39 = t506;
    *(uint64_t*)0x7fff001fed38 = v3320;

    // 0x14152c3c5: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v3333;

    // 0x14152c3d0: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t507;
    *(uint8_t*)0x7fff001fed26 = t508;
    *(uint8_t*)0x7fff001fed25 = t509;
    *(uint8_t*)0x7fff001fed24 = t510;
    *(uint8_t*)0x7fff001fed23 = t511;
    *(uint8_t*)0x7fff001fed22 = t512;
    *(uint8_t*)0x7fff001fed21 = t513;
    *(uint64_t*)0x7fff001fed20 = v3346;

    // 0x14152c3de: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t514;
    *(uint8_t*)0x7fff001fed46 = t515;
    *(uint8_t*)0x7fff001fed45 = t516;
    *(uint8_t*)0x7fff001fed44 = t517;
    *(uint8_t*)0x7fff001fed43 = t518;
    *(uint8_t*)0x7fff001fed42 = t519;
    *(uint8_t*)0x7fff001fed41 = t520;
    *(uint64_t*)0x7fff001fed40 = v3359;

    // 0x14152c3ec: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t521;
    *(uint8_t*)0x7fff001fed2e = t522;
    *(uint8_t*)0x7fff001fed2d = t523;
    *(uint8_t*)0x7fff001fed2c = t524;
    *(uint8_t*)0x7fff001fed2b = t525;
    *(uint8_t*)0x7fff001fed2a = t526;
    *(uint8_t*)0x7fff001fed29 = t527;
    *(uint64_t*)0x7fff001fed28 = v3372;

    // 0x14152c3fa: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t528;
    *(uint8_t*)0x7fff001fedde = t529;
    *(uint8_t*)0x7fff001feddd = t530;
    *(uint8_t*)0x7fff001feddc = t531;
    *(uint8_t*)0x7fff001feddb = t532;
    *(uint8_t*)0x7fff001fedda = t533;
    *(uint8_t*)0x7fff001fedd9 = t534;
    *(uint64_t*)0x7fff001fedd8 = v3385;

    // 0x14152c405: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = t535;
    *(uint8_t*)0x7fff001fed1e = t536;
    *(uint8_t*)0x7fff001fed1d = t537;
    *(uint8_t*)0x7fff001fed1c = t538;
    *(uint8_t*)0x7fff001fed1b = t539;
    *(uint8_t*)0x7fff001fed1a = t540;
    *(uint8_t*)0x7fff001fed19 = t541;
    *(uint64_t*)0x7fff001fed18 = v3398;

    // 0x14152c41a: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v3413;

    // 0x14152c436: neg r13d
    *(bytes<0>*)<sym> = t542;

    // 0x14152c43b: test r13d, 0x3fffff
    *(bytes<0>*)<sym> = t543;

    // 0x14152c445: add r10d, ecx
    *(bytes<0>*)<sym> = t544;

    // 0x14152c44b: neg eax
    *(bytes<0>*)<sym> = t545;

    // 0x14152c452: test eax, 0x3fffff
    *(bytes<0>*)<sym> = t546;

    // 0x14152c45e: and r13d, ecx
    *(bytes<0>*)<sym> = t547;

    // 0x14152c461: or r13d, edx
    *(bytes<0>*)<sym> = t548;

    // 0x14152c469: sub eax, r9d
    *(bytes<0>*)<sym> = t549;

    // 0x14152c46c: mov qword ptr [rbp - 0x70], r9
    *(uint8_t*)0x7fff001fedc7 = t550;
    *(uint8_t*)0x7fff001fedc6 = t551;
    *(uint8_t*)0x7fff001fedc5 = t552;
    *(uint8_t*)0x7fff001fedc4 = t553;
    *(uint8_t*)0x7fff001fedc3 = t554;
    *(uint8_t*)0x7fff001fedc2 = t555;
    *(uint8_t*)0x7fff001fedc1 = t556;
    *(uint64_t*)0x7fff001fedc0 = v3448;

    // 0x14152c475: and eax, ecx
    *(bytes<0>*)<sym> = t557;

    // 0x14152c479: cmp eax, 3
    *(bytes<0>*)<sym> = t558;

    // 0x14152c47f: mov eax, ecx
    *(bytes<0>*)<sym> = t559;

    // 0x14152c481: sub eax, r10d
    *(bytes<0>*)<sym> = t560;

    // 0x14152c486: test eax, 0x3fffff
    *(bytes<0>*)<sym> = t561;

    // 0x14152c48e: and edx, ecx
    *(bytes<0>*)<sym> = t562;

    // 0x14152c490: add r13d, esi
    *(bytes<0>*)<sym> = t563;

    // 0x14152c493: sub edx, r13d
    *(bytes<0>*)<sym> = t564;

    // 0x14152c496: shr edx, 0x13
    *(bytes<0>*)<sym> = t565;

    // 0x14152c499: and edx, 1
    *(bytes<0>*)<sym> = t566;

    // 0x14152c4a3: mov ecx, eax
    *(bytes<0>*)<sym> = t567;

    // 0x14152c4b3: movzx ecx, al
    *(bytes<0>*)<sym> = t568;
    *(bytes<0>*)<sym> = t569;

    // 0x14152c500: mov qword ptr [rax + r14], rcx
    *(uint64_t*)0x7fff001fecf8 = v3780;

    // 0x14152c51a: mov qword ptr [rbp - 0x100], rax
    *(uint64_t*)0x7fff001fed30 = v3813;

    // 0x14152c553: mov qword ptr [r11 + rax], rcx
    *(uint64_t*)0x7fff001fecf8 = v3845;

    // 0x14152c5a0: mov qword ptr [rbp - 0xd8], rax
    *(uint64_t*)0x7fff001fed58 = v3975;

    // 0x14152c5dd: mov qword ptr [rbp - 0x60], r9
    *(uint8_t*)0x7fff001fedd7 = t570;
    *(uint8_t*)0x7fff001fedd6 = t571;
    *(uint8_t*)0x7fff001fedd5 = t572;
    *(uint8_t*)0x7fff001fedd4 = t573;
    *(uint8_t*)0x7fff001fedd3 = t574;
    *(uint8_t*)0x7fff001fedd2 = t575;
    *(uint8_t*)0x7fff001fedd1 = t576;
    *(uint64_t*)0x7fff001fedd0 = v3927;

    // 0x14152c5eb: mov qword ptr [rbp - 0x50], r8
    *(uint64_t*)0x7fff001fede0 = v4042;

    // 0x14152c610: mov qword ptr [rbp - 0xc8], rax
    *(uint64_t*)0x7fff001fed68 = v4107;

    // 0x14152c641: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x26528ea7f0cdd655;

    // 0x14152c652: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x26528ea7f0cdd656;

    // 0x14152c661: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v4177;

    // 0x14152c675: mov qword ptr [rbp - 0x30], r13
    *(uint64_t*)0x7fff001fee00 = v3811;

    // 0x14152c691: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v4238;

    // 0x14152c71d: mov qword ptr [rbp - 0xe8], rax
    *(uint64_t*)0x7fff001fed48 = v4395;

    // 0x14152c763: mov qword ptr [rbp - 0xe0], rax
    *(uint64_t*)0x7fff001fed50 = v4475;

    // 0x14152c7d4: mov qword ptr [rbp - 0xd0], rcx
    *(uint64_t*)0x7fff001fed60 = v4604;

    // 0x14152c7ec: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v4626;

    // 0x14152c830: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = t577;
    *(uint8_t*)0x7fff001fede6 = t578;
    *(uint8_t*)0x7fff001fede5 = t579;
    *(uint8_t*)0x7fff001fede4 = t580;
    *(uint8_t*)0x7fff001fede3 = t581;
    *(uint8_t*)0x7fff001fede2 = t582;
    *(uint8_t*)0x7fff001fede1 = t583;
    *(uint64_t*)0x7fff001fede0 = v4738;

    // 0x14152c8a9: mov qword ptr [rbp - 0x38], r10
    *(uint8_t*)0x7fff001fedff = t584;
    *(uint8_t*)0x7fff001fedfe = t585;
    *(uint8_t*)0x7fff001fedfd = t586;
    *(uint8_t*)0x7fff001fedfc = t587;
    *(uint8_t*)0x7fff001fedfb = t588;
    *(uint8_t*)0x7fff001fedfa = t589;
    *(uint8_t*)0x7fff001fedf9 = t590;
    *(uint64_t*)0x7fff001fedf8 = v4905;

    // 0x14152c8f4: mov qword ptr [rbp - 0xc0], rcx
    *(uint64_t*)0x7fff001fed70 = v4986;

    // 0x14152ca26: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x4f476101f2c58aa0;

    // 0x14152ca33: mov qword ptr [rbp - 0xb8], rcx
    *(uint64_t*)0x7fff001fed78 = v5350;

    // 0x14152ca97: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v5471;

    // 0x14152cb63: mov qword ptr [rbp - 0x10], r15
    *(uint64_t*)0x7fff001fee20 = v5705;

    // 0x14152cbb3: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xe591e669924b8976;

    // 0x14152cbec: mov qword ptr [rbp - 0xb0], rdi
    *(uint64_t*)0x7fff001fed80 = v5880;

    // 0x14152cbfc: mov qword ptr [rbp - 0x98], r8
    *(uint8_t*)0x7fff001fed9f = t591;
    *(uint8_t*)0x7fff001fed9e = t592;
    *(uint8_t*)0x7fff001fed9d = t593;
    *(uint8_t*)0x7fff001fed9c = t594;
    *(uint8_t*)0x7fff001fed9b = t595;
    *(uint8_t*)0x7fff001fed9a = t596;
    *(uint8_t*)0x7fff001fed99 = t597;
    *(uint64_t*)0x7fff001fed98 = v5504;

    // 0x14152cc0c: mov qword ptr [rbp - 0xa0], r15
    *(uint64_t*)0x7fff001fed90 = v5727;

    // 0x14152cd2f: mov qword ptr [rbp - 0x18], rbx
    *(uint64_t*)0x7fff001fee18 = v6264;

    // 0x14152cda0: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v6384;

    // 0x14152cdec: mov qword ptr [rbp - 0x28], r9
    *(uint64_t*)0x7fff001fee08 = v6299;

    // 0x14152cdf7: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t598;
    *(uint8_t*)0x7fff001fedf6 = t599;
    *(uint8_t*)0x7fff001fedf5 = t600;
    *(uint8_t*)0x7fff001fedf4 = t601;
    *(uint8_t*)0x7fff001fedf3 = t602;
    *(uint8_t*)0x7fff001fedf2 = t603;
    *(uint8_t*)0x7fff001fedf1 = t604;
    *(uint64_t*)0x7fff001fedf0 = v6510;

    // 0x14152ce25: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t605;
    *(uint8_t*)0x7fff001fedee = t606;
    *(uint8_t*)0x7fff001feded = t607;
    *(uint8_t*)0x7fff001fedec = t608;
    *(uint8_t*)0x7fff001fedeb = t609;
    *(uint8_t*)0x7fff001fedea = t610;
    *(uint8_t*)0x7fff001fede9 = t611;
    *(uint64_t*)0x7fff001fede8 = v6573;

    // 0x14152ce55: mov qword ptr [rbp - 0xa8], r14
    *(uint64_t*)0x7fff001fed88 = v5862;

    // 0x14152ce66: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v6673;

    // 0x14152ce6d: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = t612;
    *(uint8_t*)0x7fff001fedbe = t613;
    *(uint8_t*)0x7fff001fedbd = t614;
    *(uint8_t*)0x7fff001fedbc = t615;
    *(uint8_t*)0x7fff001fedbb = t616;
    *(uint8_t*)0x7fff001fedba = t617;
    *(uint8_t*)0x7fff001fedb9 = t618;
    *(uint64_t*)0x7fff001fedb8 = v6697;

    // 0x14152ce92: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t619;
    *(uint8_t*)0x7fff001fedb6 = t620;
    *(uint8_t*)0x7fff001fedb5 = t621;
    *(uint8_t*)0x7fff001fedb4 = t622;
    *(uint8_t*)0x7fff001fedb3 = t623;
    *(uint8_t*)0x7fff001fedb2 = t624;
    *(uint8_t*)0x7fff001fedb1 = t625;
    *(uint64_t*)0x7fff001fedb0 = v6760;

    // 0x14152cedc: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = t626;
    *(uint8_t*)0x7fff001fedc6 = t627;
    *(uint8_t*)0x7fff001fedc5 = t628;
    *(uint8_t*)0x7fff001fedc4 = t629;
    *(uint8_t*)0x7fff001fedc3 = t630;
    *(uint8_t*)0x7fff001fedc2 = t631;
    *(uint8_t*)0x7fff001fedc1 = t632;
    *(uint64_t*)0x7fff001fedc0 = v6860;

    // 0x14152ceea: or eax, r10d
    *(bytes<0>*)<sym> = t633;

    // 0x14152ceed: lea ecx, [r9 + r10]
    *(bytes<0>*)<sym> = t634;

    // 0x14152cef3: sub ecx, eax
    *(bytes<0>*)<sym> = t635;

    // 0x14152cf00: and edx, eax
    *(bytes<0>*)<sym> = t636;

    // 0x14152cf02: and ecx, eax
    *(bytes<0>*)<sym> = t637;

    // 0x14152cf1d: lea eax, [rbx + r11]
    *(bytes<0>*)<sym> = t638;

    // 0x14152cf21: or ebx, r11d
    *(bytes<0>*)<sym> = t639;

    // 0x14152cf27: cmp r14d, edx
    *(bytes<0>*)<sym> = t640;

    // 0x14152cf31: cmp ecx, edx
    *(bytes<0>*)<sym> = t641;

    // 0x14152cf37: add eax, r12d
    *(bytes<0>*)<sym> = t642;

    // 0x14152cf3c: and edx, edi
    *(bytes<0>*)<sym> = t643;

    // 0x14152cf3e: sub eax, ebx
    *(bytes<0>*)<sym> = t644;

    // 0x14152cf40: sub eax, r14d
    *(bytes<0>*)<sym> = t645;

    // 0x14152cf43: and edi, eax
    *(bytes<0>*)<sym> = t646;

    // 0x14152cf57: or r8d, r10d
    *(bytes<0>*)<sym> = t647;

    // 0x14152cf5c: cmp r13d, edx
    *(bytes<0>*)<sym> = t648;

    // 0x14152cf62: add r11d, r12d
    *(bytes<0>*)<sym> = t649;

    // 0x14152cf68: test r11d, 0x3fffff
    *(bytes<0>*)<sym> = t650;

    // 0x14152cf73: and r13d, r12d
    *(bytes<0>*)<sym> = t651;

    // 0x14152cf76: or r13d, eax
    *(bytes<0>*)<sym> = t652;

    // 0x14152cf7b: cmp edi, edx
    *(bytes<0>*)<sym> = t653;

    // 0x14152cfa7: mov qword ptr [rdx + rdi], r12
    *(uint64_t*)0x7fff001fecf8 = v7174;

    // 0x14152cfab: add ebx, r14d
    *(bytes<0>*)<sym> = t654;

    // 0x14152cfae: neg ebx
    *(bytes<0>*)<sym> = t655;

    // 0x14152cfb2: test ebx, 0x3fffff
    *(bytes<0>*)<sym> = t656;

    // 0x14152cfbb: and edx, r14d
    *(bytes<0>*)<sym> = t657;

    // 0x14152cfbe: or edx, eax
    *(bytes<0>*)<sym> = t658;

    // 0x14152cfc0: add edx, r8d
    *(bytes<0>*)<sym> = t659;

    // 0x14152cfc3: add r9d, r10d
    *(bytes<0>*)<sym> = t660;

    // 0x14152cfc6: add r9d, r13d
    *(bytes<0>*)<sym> = t661;

    // 0x14152cfc9: sub r9d, edx
    *(bytes<0>*)<sym> = t662;

    // 0x14152d02d: mov qword ptr [r12], rbx
    *(uint8_t*)0x7fff001fee47 = t663;
    *(uint8_t*)0x7fff001fee46 = t664;
    *(uint8_t*)0x7fff001fee45 = t665;
    *(uint8_t*)0x7fff001fee44 = t666;
    *(uint8_t*)0x7fff001fee43 = t667;
    *(uint8_t*)0x7fff001fee42 = t668;
    *(uint8_t*)0x7fff001fee41 = t669;
    *(uint64_t*)0x7fff001fee40 = v7360;

    // 0x14152d035: mov qword ptr [r12 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t670;
    *(uint8_t*)0x7fff001fee4e = t671;
    *(uint8_t*)0x7fff001fee4d = t672;
    *(uint8_t*)0x7fff001fee4c = t673;
    *(uint8_t*)0x7fff001fee4b = t674;
    *(uint8_t*)0x7fff001fee4a = t675;
    *(uint8_t*)0x7fff001fee49 = t676;
    *(uint64_t*)0x7fff001fee48 = v7373;

    // 0x14152d03e: mov qword ptr [r12 + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t677;
    *(uint8_t*)0x7fff001fee76 = t678;
    *(uint8_t*)0x7fff001fee75 = t679;
    *(uint8_t*)0x7fff001fee74 = t680;
    *(uint8_t*)0x7fff001fee73 = t681;
    *(uint8_t*)0x7fff001fee72 = t682;
    *(uint8_t*)0x7fff001fee71 = t683;
    *(uint64_t*)0x7fff001fee70 = v7386;

    // 0x14152d047: mov qword ptr [r12 + 0x48], rdx
    *(uint64_t*)0x7fff001fee88 = v7399;

    // 0x14152d04c: mov qword ptr [r12 + 0x50], r15
    *(uint8_t*)0x7fff001fee97 = t684;
    *(uint8_t*)0x7fff001fee96 = t685;
    *(uint8_t*)0x7fff001fee95 = t686;
    *(uint8_t*)0x7fff001fee94 = t687;
    *(uint8_t*)0x7fff001fee93 = t688;
    *(uint8_t*)0x7fff001fee92 = t689;
    *(uint8_t*)0x7fff001fee91 = t690;
    *(uint64_t*)0x7fff001fee90 = v6797;

    // 0x14152d055: mov qword ptr [r12 + 0x88], rdx
    *(uint8_t*)0x7fff001feecf = t691;
    *(uint8_t*)0x7fff001feece = t692;
    *(uint8_t*)0x7fff001feecd = t693;
    *(uint8_t*)0x7fff001feecc = t694;
    *(uint8_t*)0x7fff001feecb = t695;
    *(uint8_t*)0x7fff001feeca = t696;
    *(uint8_t*)0x7fff001feec9 = t697;
    *(uint64_t*)0x7fff001feec8 = v7423;

    // 0x14152d05d: mov qword ptr [r12 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t698;
    *(uint8_t*)0x7fff001fef2e = t699;
    *(uint8_t*)0x7fff001fef2d = t700;
    *(uint8_t*)0x7fff001fef2c = t701;
    *(uint8_t*)0x7fff001fef2b = t702;
    *(uint8_t*)0x7fff001fef2a = t703;
    *(uint8_t*)0x7fff001fef29 = t704;
    *(uint64_t*)0x7fff001fef28 = v7318;

    // 0x14152d065: mov qword ptr [r12 + 0x100], rsi
    *(uint8_t*)0x7fff001fef47 = t705;
    *(uint8_t*)0x7fff001fef46 = t706;
    *(uint8_t*)0x7fff001fef45 = t707;
    *(uint8_t*)0x7fff001fef44 = t708;
    *(uint8_t*)0x7fff001fef43 = t709;
    *(uint8_t*)0x7fff001fef42 = t710;
    *(uint8_t*)0x7fff001fef41 = t711;
    *(uint64_t*)0x7fff001fef40 = v7324;

    // 0x14152d076: and eax, dword ptr [rbp - 0x48]
    *(bytes<0>*)<sym> = t712;

    // 0x14152d084: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t713;
    *(uint8_t*)0x7fff001fefb6 = t714;
    *(uint8_t*)0x7fff001fefb5 = t715;
    *(uint8_t*)0x7fff001fefb4 = t716;
    *(uint8_t*)0x7fff001fefb3 = t717;
    *(uint8_t*)0x7fff001fefb2 = t718;
    *(uint8_t*)0x7fff001fefb1 = t719;
    *(uint64_t*)0x7fff001fefb0 = v7488;

    // 0x14152d0fd: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v7595;

    // 0x142afb12c: push rbp
    *(uint8_t*)0x7fff001fee37 = t720;
    *(uint8_t*)0x7fff001fee36 = t721;
    *(uint8_t*)0x7fff001fee35 = t722;
    *(uint8_t*)0x7fff001fee34 = t723;
    *(uint8_t*)0x7fff001fee33 = t724;
    *(uint8_t*)0x7fff001fee32 = t725;
    *(uint8_t*)0x7fff001fee31 = t726;
    *(uint64_t*)0x7fff001fee30 = v7834;

    // 0x142afb13b: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t727;
    *(uint8_t*)0x7fff001fed4e = t728;
    *(uint8_t*)0x7fff001fed4d = t729;
    *(uint8_t*)0x7fff001fed4c = t730;
    *(uint8_t*)0x7fff001fed4b = t731;
    *(uint8_t*)0x7fff001fed4a = t732;
    *(uint8_t*)0x7fff001fed49 = t733;
    *(uint64_t*)0x7fff001fed48 = v7861;

    // 0x142afb147: mov qword ptr [rbp - 0x18], r13
    *(uint8_t*)0x7fff001fee1f = t734;
    *(uint8_t*)0x7fff001fee1e = t735;
    *(uint8_t*)0x7fff001fee1d = t736;
    *(uint8_t*)0x7fff001fee1c = t737;
    *(uint8_t*)0x7fff001fee1b = t738;
    *(uint8_t*)0x7fff001fee1a = t739;
    *(uint8_t*)0x7fff001fee19 = t740;
    *(uint64_t*)0x7fff001fee18 = v7874;

    // 0x142afb15d: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xb8746c32326d2b11;

    // 0x142afb160: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x142afb170: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xa2e83dc7e694e14;

    // 0x142afb176: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v7920;

    // 0x142afb18f: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x579266cec6427b9c;

    // 0x142afb1a0: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xa2e83dc7e694e13;

    // 0x142afb1b5: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xb8746c32326d2b12;

    // 0x142afb1f7: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = t741;
    *(uint8_t*)0x7fff001fedde = t742;
    *(uint8_t*)0x7fff001feddd = t743;
    *(uint8_t*)0x7fff001feddc = t744;
    *(uint8_t*)0x7fff001feddb = t745;
    *(uint8_t*)0x7fff001fedda = t746;
    *(uint8_t*)0x7fff001fedd9 = t747;
    *(uint64_t*)0x7fff001fedd8 = v8043;

    // 0x142afb206: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = 0xe0;
    *(uint8_t*)0x7fff001fedbe = 0x5e;
    *(uint8_t*)0x7fff001fedbd = 0xed;
    *(uint8_t*)0x7fff001fedbc = 0x39;
    *(uint8_t*)0x7fff001fedbb = 0x47;
    *(uint8_t*)0x7fff001fedba = 0x9c;
    *(uint8_t*)0x7fff001fedb9 = 0x94;
    *(uint64_t*)0x7fff001fedb8 = v8072;

    // 0x142afb20f: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = t748;
    *(uint8_t*)0x7fff001fee16 = t749;
    *(uint8_t*)0x7fff001fee15 = t750;
    *(uint8_t*)0x7fff001fee14 = t751;
    *(uint8_t*)0x7fff001fee13 = t752;
    *(uint8_t*)0x7fff001fee12 = t753;
    *(uint8_t*)0x7fff001fee11 = t754;
    *(uint64_t*)0x7fff001fee10 = v8085;

    // 0x142afb21b: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x1;
    *(uint8_t*)0x7fff001fed5b = 0x40;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x3d;
    *(uint64_t*)0x7fff001fed58 = v8098;

    // 0x142afb22a: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = t755;
    *(uint8_t*)0x7fff001fedb6 = t756;
    *(uint8_t*)0x7fff001fedb5 = t757;
    *(uint8_t*)0x7fff001fedb4 = t758;
    *(uint8_t*)0x7fff001fedb3 = t759;
    *(uint8_t*)0x7fff001fedb2 = t760;
    *(uint8_t*)0x7fff001fedb1 = t761;
    *(uint64_t*)0x7fff001fedb0 = v8111;

    // 0x142afb236: mov qword ptr [rbp - 0xc0], rdi
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v8124;

    // 0x142afb245: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = t762;
    *(uint8_t*)0x7fff001fed26 = t763;
    *(uint8_t*)0x7fff001fed25 = t764;
    *(uint8_t*)0x7fff001fed24 = t765;
    *(uint8_t*)0x7fff001fed23 = t766;
    *(uint8_t*)0x7fff001fed22 = t767;
    *(uint8_t*)0x7fff001fed21 = t768;
    *(uint64_t*)0x7fff001fed20 = v8137;

    // 0x142afb254: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = t769;
    *(uint8_t*)0x7fff001fed56 = t770;
    *(uint8_t*)0x7fff001fed55 = t771;
    *(uint8_t*)0x7fff001fed54 = t772;
    *(uint8_t*)0x7fff001fed53 = t773;
    *(uint8_t*)0x7fff001fed52 = t774;
    *(uint8_t*)0x7fff001fed51 = t775;
    *(uint64_t*)0x7fff001fed50 = v8150;

    // 0x142afb263: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = t776;
    *(uint8_t*)0x7fff001fed6e = t777;
    *(uint8_t*)0x7fff001fed6d = t778;
    *(uint8_t*)0x7fff001fed6c = t779;
    *(uint8_t*)0x7fff001fed6b = t780;
    *(uint8_t*)0x7fff001fed6a = t781;
    *(uint8_t*)0x7fff001fed69 = t782;
    *(uint64_t*)0x7fff001fed68 = v8163;

    // 0x142afb272: mov qword ptr [rbp - 0x70], r9
    *(uint8_t*)0x7fff001fedc7 = t783;
    *(uint8_t*)0x7fff001fedc6 = t784;
    *(uint8_t*)0x7fff001fedc5 = t785;
    *(uint8_t*)0x7fff001fedc4 = t786;
    *(uint8_t*)0x7fff001fedc3 = t787;
    *(uint8_t*)0x7fff001fedc2 = t788;
    *(uint8_t*)0x7fff001fedc1 = t789;
    *(uint64_t*)0x7fff001fedc0 = v8176;

    // 0x142afb27e: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = t790;
    *(uint8_t*)0x7fff001fed66 = t791;
    *(uint8_t*)0x7fff001fed65 = t792;
    *(uint8_t*)0x7fff001fed64 = t793;
    *(uint8_t*)0x7fff001fed63 = t794;
    *(uint8_t*)0x7fff001fed62 = t795;
    *(uint8_t*)0x7fff001fed61 = t796;
    *(uint64_t*)0x7fff001fed60 = v8189;

    // 0x142afb28d: mov qword ptr [rbp - 0x190], rsi
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v8202;

    // 0x142afb29c: mov qword ptr [rbp - 0x180], rsi
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v8215;

    // 0x142afb2ab: mov qword ptr [rbp - 0x188], r11
    *(uint8_t*)0x7fff001fecaf = t797;
    *(uint8_t*)0x7fff001fecae = t798;
    *(uint8_t*)0x7fff001fecad = t799;
    *(uint8_t*)0x7fff001fecac = t800;
    *(uint8_t*)0x7fff001fecab = t801;
    *(uint8_t*)0x7fff001fecaa = t802;
    *(uint8_t*)0x7fff001feca9 = t803;
    *(uint64_t*)0x7fff001feca8 = v8228;

    // 0x142afb2c0: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v8243;

    // 0x142afb2fc: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t804;
    *(uint8_t*)0x7fff001fede6 = t805;
    *(uint8_t*)0x7fff001fede5 = t806;
    *(uint8_t*)0x7fff001fede4 = t807;
    *(uint8_t*)0x7fff001fede3 = t808;
    *(uint8_t*)0x7fff001fede2 = t809;
    *(uint8_t*)0x7fff001fede1 = t810;
    *(uint64_t*)0x7fff001fede0 = v8299;

    // 0x142afb300: mov word ptr [r8 + rcx], ax
    *(uint8_t*)0x7fff001fec81 = t810;
    *(uint16_t*)0x7fff001fec80 = t811;

    // 0x142afb334: mov qword ptr [rbp - 0x198], rax
    *(uint8_t*)0x7fff001fec9f = t812;
    *(uint8_t*)0x7fff001fec9e = t813;
    *(uint8_t*)0x7fff001fec9d = t814;
    *(uint8_t*)0x7fff001fec9c = t815;
    *(uint8_t*)0x7fff001fec9b = t816;
    *(uint8_t*)0x7fff001fec9a = t817;
    *(uint8_t*)0x7fff001fec99 = t818;
    *(uint64_t*)0x7fff001fec98 = v8352;

    // 0x142afb33b: mov word ptr [r8 + rcx], ax
    *(uint8_t*)0x7fff001fec81 = t818;
    *(uint16_t*)0x7fff001fec80 = t819;

    // 0x142afb372: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v8412;

    // 0x142afb376: mov qword ptr [r8 + rcx], rax
    *(uint64_t*)0x7fff001fec80 = v8412;

    // 0x142afb3a1: mov qword ptr [rbp - 0x170], r8
    *(uint8_t*)0x7fff001fecc7 = 0xc4;
    *(uint8_t*)0x7fff001fecc6 = 0x3b;
    *(uint8_t*)0x7fff001fecc5 = 0x55;
    *(uint8_t*)0x7fff001fecc4 = 0x1c;
    *(uint8_t*)0x7fff001fecc3 = 0x2d;
    *(uint8_t*)0x7fff001fecc2 = 0xe3;
    *(uint8_t*)0x7fff001fecc1 = 0x55;
    *(uint64_t*)0x7fff001fecc0 = v8459;

    // 0x142afb3b8: mov qword ptr [rbp - 0x178], rax
    *(uint8_t*)0x7fff001fecbf = 0x16;
    *(uint8_t*)0x7fff001fecbe = 0xe0;
    *(uint8_t*)0x7fff001fecbd = 0x47;
    *(uint8_t*)0x7fff001fecbc = 0x37;
    *(uint8_t*)0x7fff001fecbb = 0x58;
    *(uint8_t*)0x7fff001fecba = 0xec;
    *(uint8_t*)0x7fff001fecb9 = 0x1;
    *(uint64_t*)0x7fff001fecb8 = v8487;

    // 0x142afb3c6: mov qword ptr [rax + rcx], rbx
    *(uint64_t*)0x7fff001fec80 = v8449;

    // 0x142afb3cd: mov qword ptr [rbp - 0x148], rbx
    *(uint8_t*)0x7fff001fecef = 0xa6;
    *(uint8_t*)0x7fff001fecee = 0xe0;
    *(uint8_t*)0x7fff001feced = 0xc7;
    *(uint8_t*)0x7fff001fecec = 0xb8;
    *(uint8_t*)0x7fff001feceb = 0x68;
    *(uint8_t*)0x7fff001fecea = 0x13;
    *(uint8_t*)0x7fff001fece9 = 0xf0;
    *(uint64_t*)0x7fff001fece8 = v8449;

    // 0x142afb3ee: mov qword ptr [rbp - 0x140], r14
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x7f;
    *(uint8_t*)0x7fff001fecf4 = 0xff;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x1f;
    *(uint8_t*)0x7fff001fecf1 = 0xf0;
    *(uint64_t*)0x7fff001fecf0 = v7933;

    // 0x142afb3f8: mov qword ptr [rbp - 0x158], r8
    *(uint8_t*)0x7fff001fecdf = 0x19;
    *(uint8_t*)0x7fff001fecde = 0x5f;
    *(uint8_t*)0x7fff001fecdd = 0xb8;
    *(uint8_t*)0x7fff001fecdc = 0x1a;
    *(uint8_t*)0x7fff001fecdb = 0x8;
    *(uint8_t*)0x7fff001fecda = 0x33;
    *(uint8_t*)0x7fff001fecd9 = 0xe2;
    *(uint64_t*)0x7fff001fecd8 = v8572;

    // 0x142afb43b: mov qword ptr [r8 + rcx], r13
    *(uint64_t*)0x7fff001fec80 = v8529;

    // 0x142afb46c: mov dword ptr [r8 + rcx], eax
    *(uint32_t*)0x7fff001fec80 = 0xb753f352;

    // 0x142afb491: mov qword ptr [r8 + rcx], r9
    *(uint8_t*)0x7fff001fec87 = t783;
    *(uint8_t*)0x7fff001fec86 = t784;
    *(uint8_t*)0x7fff001fec85 = t785;
    *(uint8_t*)0x7fff001fec84 = t786;
    *(uint8_t*)0x7fff001fec83 = t787;
    *(uint8_t*)0x7fff001fec82 = t788;
    *(uint8_t*)0x7fff001fec81 = t789;
    *(uint64_t*)0x7fff001fec80 = v8176;

    // 0x142afb4c6: mov qword ptr [rbp - 0x150], r10
    *(uint8_t*)0x7fff001fece7 = 0x25;
    *(uint8_t*)0x7fff001fece6 = 0xbe;
    *(uint8_t*)0x7fff001fece5 = 0x50;
    *(uint8_t*)0x7fff001fece4 = 0x45;
    *(uint8_t*)0x7fff001fece3 = 0xe7;
    *(uint8_t*)0x7fff001fece2 = 0x76;
    *(uint8_t*)0x7fff001fece1 = 0x42;
    *(uint64_t*)0x7fff001fece0 = v8803;

    // 0x142afb4dc: mov qword ptr [rbp - 0x160], r8
    *(uint8_t*)0x7fff001fecd7 = 0xd8;
    *(uint8_t*)0x7fff001fecd6 = 0xdf;
    *(uint8_t*)0x7fff001fecd5 = 0xc7;
    *(uint8_t*)0x7fff001fecd4 = 0x8b;
    *(uint8_t*)0x7fff001fecd3 = 0xc7;
    *(uint8_t*)0x7fff001fecd2 = 0xf3;
    *(uint8_t*)0x7fff001fecd1 = 0xee;
    *(uint64_t*)0x7fff001fecd0 = v8830;

    // 0x142afb4e7: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = 0xff;
    *(uint8_t*)0x7fff001fecce = 0xff;
    *(uint8_t*)0x7fff001feccd = 0xff;
    *(uint8_t*)0x7fff001feccc = 0xff;
    *(uint8_t*)0x7fff001feccb = 0xff;
    *(uint8_t*)0x7fff001fecca = 0xff;
    *(uint8_t*)0x7fff001fecc9 = 0xff;
    *(uint64_t*)0x7fff001fecc8 = v8849;

    // 0x142afb4fc: movdqu xmmword ptr [rsi + rcx], xmm0
    *(uint8_t*)0x7fff001fec8f = 0xff;
    *(uint8_t*)0x7fff001fec8e = 0xff;
    *(uint8_t*)0x7fff001fec8d = 0xff;
    *(uint8_t*)0x7fff001fec8c = 0xff;
    *(uint8_t*)0x7fff001fec8b = 0xff;
    *(uint8_t*)0x7fff001fec8a = 0xff;
    *(uint8_t*)0x7fff001fec89 = 0xff;
    *(uint8_t*)0x7fff001fec88 = 0xff;
    *(uint8_t*)0x7fff001fec87 = 0xd8;
    *(uint8_t*)0x7fff001fec86 = 0xdf;
    *(uint8_t*)0x7fff001fec85 = 0xc7;
    *(uint8_t*)0x7fff001fec84 = 0x8b;
    *(uint8_t*)0x7fff001fec83 = 0xc7;
    *(uint8_t*)0x7fff001fec82 = 0xf3;
    *(uint8_t*)0x7fff001fec81 = 0xee;
    *(uint128_t*)0x7fff001fec80 = 0xffffffffffffffffd8dfc78bc7f3eef2;

    // 0x142afb592: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v9042;

    // 0x142afb695: mov qword ptr [rbp - 0xa0], rbx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v8799;

    // 0x142afb69f: mov qword ptr [rbp - 0x130], rdi
    *(uint8_t*)0x7fff001fed07 = 0xf1;
    *(uint8_t*)0x7fff001fed06 = 0x64;
    *(uint8_t*)0x7fff001fed05 = 0xa3;
    *(uint8_t*)0x7fff001fed04 = 0x2f;
    *(uint8_t*)0x7fff001fed03 = 0xe3;
    *(uint8_t*)0x7fff001fed02 = 0xb8;
    *(uint8_t*)0x7fff001fed01 = 0xd7;
    *(uint64_t*)0x7fff001fed00 = v9337;

    // 0x142afb735: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x1;
    *(uint8_t*)0x7fff001fed1b = 0x40;
    *(uint8_t*)0x7fff001fed1a = 0x14;
    *(uint8_t*)0x7fff001fed19 = 0xff;
    *(uint64_t*)0x7fff001fed18 = v9502;

    // 0x142afb7d6: mov qword ptr [rbp - 0x120], rdi
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v9567;

    // 0x142afb81c: mov qword ptr [rbp - 0x138], rbx
    *(uint8_t*)0x7fff001fecff = 0x7d;
    *(uint8_t*)0x7fff001fecfe = 0x1b;
    *(uint8_t*)0x7fff001fecfd = 0x59;
    *(uint8_t*)0x7fff001fecfc = 0x98;
    *(uint8_t*)0x7fff001fecfb = 0x39;
    *(uint8_t*)0x7fff001fecfa = 0x5c;
    *(uint8_t*)0x7fff001fecf9 = 0x5;
    *(uint64_t*)0x7fff001fecf8 = v9772;

    // 0x142afb874: cmp r10, rax
    *(bytes<0>*)<sym> = 0x78c65c5a68a252f1;

    // 0x142afb8a7: mov qword ptr [rbp - 0x68], r11
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v9935;

    // 0x142afb970: mov qword ptr [rbp - 0x28], r13
    *(uint64_t*)0x7fff001fee08 = v9444;

    // 0x142afb97a: mov qword ptr [rbp - 0xb8], rdi
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v10191;

    // 0x142afb9c0: and edi, r15d
    *(bytes<0>*)<sym> = t820;

    // 0x142afb9c3: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = t821;
    *(uint8_t*)0x7fff001fed86 = t822;
    *(uint8_t*)0x7fff001fed85 = t823;
    *(uint8_t*)0x7fff001fed84 = t824;
    *(uint8_t*)0x7fff001fed83 = t825;
    *(uint8_t*)0x7fff001fed82 = t826;
    *(uint8_t*)0x7fff001fed81 = t827;
    *(uint64_t*)0x7fff001fed80 = v10280;

    // 0x142afbab7: mov qword ptr [rbp - 0xf0], rdi
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x60;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x4;
    *(uint64_t*)0x7fff001fed40 = v10366;

    // 0x142afbb0d: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v10659;

    // 0x142afbb4f: mov qword ptr [rbp - 0x98], rdi
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v10738;

    // 0x142afbb63: mov qword ptr [rbp - 0x30], r10
    *(uint8_t*)0x7fff001fee07 = t828;
    *(uint8_t*)0x7fff001fee06 = t829;
    *(uint8_t*)0x7fff001fee05 = t830;
    *(uint8_t*)0x7fff001fee04 = t831;
    *(uint8_t*)0x7fff001fee03 = t832;
    *(uint8_t*)0x7fff001fee02 = t833;
    *(uint8_t*)0x7fff001fee01 = t834;
    *(uint64_t*)0x7fff001fee00 = v10354;

    // 0x142afbb6a: mov qword ptr [rbp - 0x40], rbx
    *(uint8_t*)0x7fff001fedf7 = t835;
    *(uint8_t*)0x7fff001fedf6 = t836;
    *(uint8_t*)0x7fff001fedf5 = t837;
    *(uint8_t*)0x7fff001fedf4 = t838;
    *(uint8_t*)0x7fff001fedf3 = t839;
    *(uint8_t*)0x7fff001fedf2 = t840;
    *(uint8_t*)0x7fff001fedf1 = t841;
    *(uint64_t*)0x7fff001fedf0 = v10672;

    // 0x142afbbae: mov qword ptr [rbp - 0xf8], r12
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x7f;
    *(uint8_t*)0x7fff001fed3c = 0xff;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x1f;
    *(uint8_t*)0x7fff001fed39 = 0xee;
    *(uint64_t*)0x7fff001fed38 = v7358;

    // 0x142afbc13: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v10987;

    // 0x142afbc2e: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xf190710c6fb955c6;

    // 0x142afbc35: mov qword ptr [rbp - 0x100], r8
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v11028;

    // 0x142afbc75: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xa4e6dd2f78c3b9a3;

    // 0x142afbc7b: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x142afbcc2: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x4db6d44effb201c2;

    // 0x142afbcc9: mov dword ptr [rbp - 0x84], edi
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint32_t*)0x7fff001fedac = 0x0;

    // 0x142afbcfb: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fedef = 0x11;
    *(uint8_t*)0x7fff001fedee = 0x42;
    *(uint8_t*)0x7fff001feded = 0x6a;
    *(uint8_t*)0x7fff001fedec = 0xf;
    *(uint8_t*)0x7fff001fedeb = 0x32;
    *(uint8_t*)0x7fff001fedea = 0x39;
    *(uint8_t*)0x7fff001fede9 = 0xff;
    *(uint64_t*)0x7fff001fede8 = v11264;

    // 0x142afbd44: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t842;
    *(uint8_t*)0x7fff001fedf6 = t843;
    *(uint8_t*)0x7fff001fedf5 = t844;
    *(uint8_t*)0x7fff001fedf4 = t845;
    *(uint8_t*)0x7fff001fedf3 = t846;
    *(uint8_t*)0x7fff001fedf2 = t847;
    *(uint8_t*)0x7fff001fedf1 = t848;
    *(uint64_t*)0x7fff001fedf0 = v11367;

    // 0x142afbdfb: mov qword ptr [rbp - 0x70], r10
    *(uint8_t*)0x7fff001fedc7 = t849;
    *(uint8_t*)0x7fff001fedc6 = t850;
    *(uint8_t*)0x7fff001fedc5 = t851;
    *(uint8_t*)0x7fff001fedc4 = t852;
    *(uint8_t*)0x7fff001fedc3 = t853;
    *(uint8_t*)0x7fff001fedc2 = t854;
    *(uint8_t*)0x7fff001fedc1 = t855;
    *(uint64_t*)0x7fff001fedc0 = v11638;

    // 0x142afbe22: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001fee1f = t856;
    *(uint8_t*)0x7fff001fee1e = t857;
    *(uint8_t*)0x7fff001fee1d = t858;
    *(uint8_t*)0x7fff001fee1c = t859;
    *(uint8_t*)0x7fff001fee1b = t860;
    *(uint8_t*)0x7fff001fee1a = t861;
    *(uint8_t*)0x7fff001fee19 = t862;
    *(uint64_t*)0x7fff001fee18 = v11461;

    // 0x142afbe43: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v11577;

    // 0x142afbe4d: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v11759;

    // 0x142afbe5b: mov qword ptr [rbp - 0x30], r11
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v11365;

    // 0x142afbe66: mov qword ptr [rbp - 0x50], r9
    *(uint8_t*)0x7fff001fede7 = t863;
    *(uint8_t*)0x7fff001fede6 = t864;
    *(uint8_t*)0x7fff001fede5 = t865;
    *(uint8_t*)0x7fff001fede4 = t866;
    *(uint8_t*)0x7fff001fede3 = t867;
    *(uint8_t*)0x7fff001fede2 = t868;
    *(uint8_t*)0x7fff001fede1 = t869;
    *(uint64_t*)0x7fff001fede0 = v11812;

    // 0x142afbe77: mov ecx, eax
    *(bytes<0>*)<sym> = t870;

    // 0x142afbe85: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v11870;

    // 0x142afbea3: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x60;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x4;
    *(uint64_t*)0x7fff001fedd0 = v11898;

    // 0x142afbee3: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = t871;
    *(uint8_t*)0x7fff001fee16 = t872;
    *(uint8_t*)0x7fff001fee15 = t873;
    *(uint8_t*)0x7fff001fee14 = t874;
    *(uint8_t*)0x7fff001fee13 = t875;
    *(uint8_t*)0x7fff001fee12 = t876;
    *(uint8_t*)0x7fff001fee11 = t877;
    *(uint64_t*)0x7fff001fee10 = v12000;

    // 0x142afbef1: or eax, ecx
    *(bytes<0>*)<sym> = t878;

    // 0x142afbef3: lea esi, [r12 + rcx]
    *(bytes<0>*)<sym> = t878;

    // 0x142afbf0a: and ecx, r11d
    *(bytes<0>*)<sym> = t879;

    // 0x142afbf27: lea ebx, [rax + r13]
    *(bytes<0>*)<sym> = t880;

    // 0x142afbf2b: or r13d, eax
    *(bytes<0>*)<sym> = t880;

    // 0x142afbf30: cmp edx, ecx
    *(bytes<0>*)<sym> = t881;

    // 0x142afbf39: cmp esi, ecx
    *(bytes<0>*)<sym> = t881;

    // 0x142afbf3f: add ebx, edi
    *(bytes<0>*)<sym> = t882;

    // 0x142afbf43: sub ebx, r13d
    *(bytes<0>*)<sym> = t883;

    // 0x142afbf46: sub ebx, r8d
    *(bytes<0>*)<sym> = t884;

    // 0x142afbf53: and edx, r11d
    *(bytes<0>*)<sym> = t885;

    // 0x142afbf56: and r9d, r11d
    *(bytes<0>*)<sym> = t886;

    // 0x142afbf6c: cmp r10d, edx
    *(bytes<0>*)<sym> = t887;

    // 0x142afbf73: add eax, edi
    *(bytes<0>*)<sym> = t888;

    // 0x142afbf75: test eax, 0x3fffffff
    *(bytes<0>*)<sym> = t889;

    // 0x142afbf83: cmp r9d, edx
    *(bytes<0>*)<sym> = t890;

    // 0x142afbf89: add r13d, r8d
    *(bytes<0>*)<sym> = t891;

    // 0x142afbf8c: neg r13d
    *(bytes<0>*)<sym> = t892;

    // 0x142afbf8f: test r13d, 0x3fffffff
    *(bytes<0>*)<sym> = t893;

    // 0x142afbfb8: movzx eax, r15b
    *(bytes<0>*)<sym> = t894;
    *(bytes<0>*)<sym> = t895;

    // 0x142afbfda: mov qword ptr [rbp - 0x80], r13
    *(uint8_t*)0x7fff001fedb7 = t896;
    *(uint8_t*)0x7fff001fedb6 = t897;
    *(uint8_t*)0x7fff001fedb5 = t898;
    *(uint8_t*)0x7fff001fedb4 = t899;
    *(uint8_t*)0x7fff001fedb3 = t900;
    *(uint8_t*)0x7fff001fedb2 = t901;
    *(uint8_t*)0x7fff001fedb1 = t902;
    *(uint64_t*)0x7fff001fedb0 = v12409;

    // 0x142afc01c: or ebx, r9d
    *(bytes<0>*)<sym> = t903;

    // 0x142afc01f: cmp rsi, rdx
    *(bytes<0>*)<sym> = t904;

    // 0x142afc022: adc r15d, r9d
    *(bytes<0>*)<sym> = t905;

    // 0x142afc028: cmp rsi, rcx
    *(bytes<0>*)<sym> = t906;

    // 0x142afc02b: sbb r15d, ebx
    *(bytes<0>*)<sym> = t907;

    // 0x142afc06b: or ebx, r10d
    *(bytes<0>*)<sym> = t908;

    // 0x142afc06e: cmp rax, r9
    *(bytes<0>*)<sym> = v12600;

    // 0x142afc071: adc r12d, r10d
    *(bytes<0>*)<sym> = t909;

    // 0x142afc077: cmp rax, r8
    *(bytes<0>*)<sym> = t910;

    // 0x142afc07a: sbb r12d, ebx
    *(bytes<0>*)<sym> = t911;

    // 0x142afc125: cmp edx, ecx
    *(bytes<0>*)<sym> = 0x3ffffffc;

    // 0x142afc143: mov qword ptr [rcx + r10], r11
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v12951;

    // 0x142afc147: cmp edx, r14d
    *(bytes<0>*)<sym> = 0x3ffffffc;

    // 0x142afc155: mov qword ptr [r12], r11
    *(uint8_t*)0x7fff001fee47 = t912;
    *(uint8_t*)0x7fff001fee46 = t913;
    *(uint8_t*)0x7fff001fee45 = t914;
    *(uint8_t*)0x7fff001fee44 = t915;
    *(uint8_t*)0x7fff001fee43 = t916;
    *(uint8_t*)0x7fff001fee42 = t917;
    *(uint8_t*)0x7fff001fee41 = t918;
    *(uint64_t*)0x7fff001fee40 = v12974;

    // 0x142afc15d: mov qword ptr [r12 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t919;
    *(uint8_t*)0x7fff001fee4e = t920;
    *(uint8_t*)0x7fff001fee4d = t921;
    *(uint8_t*)0x7fff001fee4c = t922;
    *(uint8_t*)0x7fff001fee4b = t923;
    *(uint8_t*)0x7fff001fee4a = t924;
    *(uint8_t*)0x7fff001fee49 = t925;
    *(uint64_t*)0x7fff001fee48 = v12987;

    // 0x142afc166: mov qword ptr [r12 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t926;
    *(uint8_t*)0x7fff001fee76 = t927;
    *(uint8_t*)0x7fff001fee75 = t928;
    *(uint8_t*)0x7fff001fee74 = t929;
    *(uint8_t*)0x7fff001fee73 = t930;
    *(uint8_t*)0x7fff001fee72 = t931;
    *(uint8_t*)0x7fff001fee71 = t932;
    *(uint64_t*)0x7fff001fee70 = v13000;

    // 0x142afc16f: mov qword ptr [r12 + 0x48], rcx
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v13013;

    // 0x142afc178: mov qword ptr [r12 + 0x50], rcx
    *(uint8_t*)0x7fff001fee97 = t933;
    *(uint8_t*)0x7fff001fee96 = t934;
    *(uint8_t*)0x7fff001fee95 = t935;
    *(uint8_t*)0x7fff001fee94 = t936;
    *(uint8_t*)0x7fff001fee93 = t937;
    *(uint8_t*)0x7fff001fee92 = t938;
    *(uint8_t*)0x7fff001fee91 = t939;
    *(uint64_t*)0x7fff001fee90 = v13026;

    // 0x142afc17d: mov qword ptr [r12 + 0xe8], rdi
    *(uint8_t*)0x7fff001fef2f = t940;
    *(uint8_t*)0x7fff001fef2e = t941;
    *(uint8_t*)0x7fff001fef2d = t942;
    *(uint8_t*)0x7fff001fef2c = t943;
    *(uint8_t*)0x7fff001fef2b = t944;
    *(uint8_t*)0x7fff001fef2a = t945;
    *(uint8_t*)0x7fff001fef29 = t946;
    *(uint64_t*)0x7fff001fef28 = v12767;

    // 0x142afc185: mov qword ptr [r12 + 0xf0], r9
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v12817;

    // 0x142afc18d: mov qword ptr [r12 + 0xf8], r8
    *(uint8_t*)0x7fff001fef3f = t947;
    *(uint8_t*)0x7fff001fef3e = t948;
    *(uint8_t*)0x7fff001fef3d = t949;
    *(uint8_t*)0x7fff001fef3c = t950;
    *(uint8_t*)0x7fff001fef3b = t951;
    *(uint8_t*)0x7fff001fef3a = t952;
    *(uint8_t*)0x7fff001fef39 = t953;
    *(uint64_t*)0x7fff001fef38 = v12845;

    // 0x142afc201: mov qword ptr [r12 + 0x100], rdx
    *(uint8_t*)0x7fff001fef47 = t954;
    *(uint8_t*)0x7fff001fef46 = t955;
    *(uint8_t*)0x7fff001fef45 = t956;
    *(uint8_t*)0x7fff001fef44 = t957;
    *(uint8_t*)0x7fff001fef43 = t958;
    *(uint8_t*)0x7fff001fef42 = t959;
    *(uint8_t*)0x7fff001fef41 = t960;
    *(uint64_t*)0x7fff001fef40 = v13213;

    // 0x142afc27a: mov qword ptr [r12 + 0x158], rdx
    *(uint8_t*)0x7fff001fef9f = t961;
    *(uint8_t*)0x7fff001fef9e = t962;
    *(uint8_t*)0x7fff001fef9d = t963;
    *(uint8_t*)0x7fff001fef9c = t964;
    *(uint8_t*)0x7fff001fef9b = t965;
    *(uint8_t*)0x7fff001fef9a = t966;
    *(uint8_t*)0x7fff001fef99 = t967;
    *(uint64_t*)0x7fff001fef98 = v13291;

    // 0x142afc2b6: mov qword ptr [r12 + 0x168], rdi
    *(uint64_t*)0x7fff001fefa8 = v13400;

    // 0x142afc2be: mov qword ptr [r12 + 0x160], rdx
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v13392;

    // 0x142afc314: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t968;
    *(uint8_t*)0x7fff001fefb6 = t969;
    *(uint8_t*)0x7fff001fefb5 = t970;
    *(uint8_t*)0x7fff001fefb4 = t971;
    *(uint8_t*)0x7fff001fefb3 = t972;
    *(uint8_t*)0x7fff001fefb2 = t973;
    *(uint8_t*)0x7fff001fefb1 = t974;
    *(uint64_t*)0x7fff001fefb0 = v13536;

    // 0x142afc355: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t975;
    *(uint8_t*)0x7fff001fefde = t976;
    *(uint8_t*)0x7fff001fefdd = t977;
    *(uint8_t*)0x7fff001fefdc = t978;
    *(uint8_t*)0x7fff001fefdb = t979;
    *(uint8_t*)0x7fff001fefda = t980;
    *(uint8_t*)0x7fff001fefd9 = t981;
    *(uint64_t*)0x7fff001fefd8 = v13601;

    // 0x1403e3ebb: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0x3e;
    *(uint64_t*)0x7fff001fee38 = 0x1403e3ec0;

    // 0x1403e3ec8: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3e;
    *(uint8_t*)0x7fff001feff9 = 0x3e;
    *(uint64_t*)0x7fff001feff8 = 0x1403e3ecc;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t982;
    *(uint8_t*)0x7fff001feff6 = t983;
    *(uint8_t*)0x7fff001feff5 = t984;
    *(uint8_t*)0x7fff001feff4 = t985;
    *(uint8_t*)0x7fff001feff3 = t986;
    *(uint8_t*)0x7fff001feff2 = t987;
    *(uint8_t*)0x7fff001feff1 = t988;
    *(uint64_t*)0x7fff001feff0 = v13868;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t989;
    *(uint8_t*)0x7fff001fefee = t990;
    *(uint8_t*)0x7fff001fefed = t991;
    *(uint8_t*)0x7fff001fefec = t992;
    *(uint8_t*)0x7fff001fefeb = t993;
    *(uint8_t*)0x7fff001fefea = t994;
    *(uint8_t*)0x7fff001fefe9 = t995;
    *(uint64_t*)0x7fff001fefe8 = v13876;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t996;
    *(uint8_t*)0x7fff001fefe6 = t997;
    *(uint8_t*)0x7fff001fefe5 = t998;
    *(uint8_t*)0x7fff001fefe4 = t999;
    *(uint8_t*)0x7fff001fefe3 = t1000;
    *(uint8_t*)0x7fff001fefe2 = t1001;
    *(uint8_t*)0x7fff001fefe1 = t1002;
    *(uint64_t*)0x7fff001fefe0 = v13908;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t1003;
    *(uint8_t*)0x7fff001fefde = t1004;
    *(uint8_t*)0x7fff001fefdd = t1005;
    *(uint8_t*)0x7fff001fefdc = t1006;
    *(uint8_t*)0x7fff001fefdb = t1007;
    *(uint8_t*)0x7fff001fefda = t1008;
    *(uint8_t*)0x7fff001fefd9 = t1009;
    *(uint64_t*)0x7fff001fefd8 = v13906;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x15;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x14015000c;

    // 0x17d7a31d5cd24612: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1010;
    *(uint8_t*)0x0 = t1010;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1011;
    *(uint8_t*)0x0 = t1011;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1012;
    *(uint8_t*)0x0 = t1012;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1013;
    *(uint8_t*)0x0 = t1013;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1014;
    *(uint8_t*)0x0 = t1014;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1015;
    *(uint8_t*)0x0 = t1015;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1016;
    *(uint8_t*)0x0 = t1016;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1017;
    *(uint8_t*)0x0 = t1017;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1018;
    *(uint8_t*)0x0 = t1018;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1019;
    *(uint8_t*)0x0 = t1019;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1020;
    *(uint8_t*)0x0 = t1020;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1021;
    *(uint8_t*)0x0 = t1021;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1022;
    *(uint8_t*)0x0 = t1022;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1023;
    *(uint8_t*)0x0 = t1023;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1024;
    *(uint8_t*)0x0 = t1024;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1025;
    *(uint8_t*)0x0 = t1025;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1026;
    *(uint8_t*)0x0 = t1026;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1027;
    *(uint8_t*)0x0 = t1027;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1028;
    *(uint8_t*)0x0 = t1028;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1029;
    *(uint8_t*)0x0 = t1029;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1030;
    *(uint8_t*)0x0 = t1030;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1031;
    *(uint8_t*)0x0 = t1031;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1032;
    *(uint8_t*)0x0 = t1032;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1033;
    *(uint8_t*)0x0 = t1033;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1034;
    *(uint8_t*)0x0 = t1034;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1035;
    *(uint8_t*)0x0 = t1035;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1036;
    *(uint8_t*)0x0 = t1036;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1037;
    *(uint8_t*)0x0 = t1037;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1038;
    *(uint8_t*)0x0 = t1038;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1039;
    *(uint8_t*)0x0 = t1039;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1040;
    *(uint8_t*)0x0 = t1040;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1041;
    *(uint8_t*)0x0 = t1041;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1042;
    *(uint8_t*)0x0 = t1042;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1043;
    *(uint8_t*)0x0 = t1043;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1044;
    *(uint8_t*)0x0 = t1044;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1045;
    *(uint8_t*)0x0 = t1045;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1046;
    *(uint8_t*)0x0 = t1046;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1047;
    *(uint8_t*)0x0 = t1047;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1048;
    *(uint8_t*)0x0 = t1048;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1049;
    *(uint8_t*)0x0 = t1049;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1050;
    *(uint8_t*)0x0 = t1050;
```
