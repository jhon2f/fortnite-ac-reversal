# Devirtualized pseudocode — chain bdll_1803a99bb

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803a99bb` |
| seed | `0xe9d4f97ff8aea10` |
| insns_emulated | `10000` |
| expected_insns | `825` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xc81c892fb47e0086` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1884 |
| raw mem_writes | 18045 |
| stmts after lifting | 19929 |
| constant-only writes before fold | 17994 |
| constant-only writes after fold  | 17994 |
| byte-stores coalesced | 217 |
| stmts killed by DCE | 17393 |
| CSE duplicate RHS avoided | 20 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.58 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fef98
   rip = 0xc81c892fb47e0088
```

## CSE common sub-expressions

```
    t1 = (v2800 - v2794)
    t2 = (v2872 ^ v2870)
    t3 = (v2874 * v2870)
    t4 = (v2885 >> 0x3c)
    t5 = (v2894 >> 0x20)
    t6 = (v2896 >> (zext<64>(extract<7:0>(v2887)) & 0x3f))
    t7 = (v2903 ^ v2881)
    t8 = (v2914 * v2870)
    t9 = (v2927 ^ v2925)
   t10 = (v2929 * v2925)
   t11 = (v2940 >> 0x3c)
   t12 = (v2949 >> 0x20)
   t13 = (v2951 >> (zext<64>(extract<7:0>(v2942)) & 0x3f))
   t14 = (v2958 ^ v2936)
   t15 = (v2965 * v2925)
   t16 = (v2972 ^ v2921)
   t17 = (v2983 ^ v2976)
   t18 = (v2994 ^ v2992)
   t19 = (v2996 * v2992)
   t20 = (v3007 >> 0x3c)
   t21 = (v3016 >> 0x20)
   t22 = (v3018 >> (zext<64>(extract<7:0>(v3009)) & 0x3f))
   t23 = (v3025 ^ v3003)
   t24 = (v3032 * v2992)
   t25 = (v3039 ^ v2921)
   t26 = (v3050 ^ v3043)
   t27 = (v3052 | v2985)
   t28 = concat(0x0, ((v3071 == 1) ? 0x1 : 0x0))
   t29 = (v3077 ^ v3075)
   t30 = (v3079 * v3075)
   t31 = (v3090 >> 0x3c)
   t32 = (v3099 >> 0x20)
   t33 = (v3101 >> (zext<64>(extract<7:0>(v3092)) & 0x3f))
   t34 = (v3108 ^ v3086)
   t35 = (v3115 * v3075)
   t36 = (v3122 ^ v2921)
   t37 = concat(0x0, ((v3141 == 1) ? 0x1 : 0x0))
   t38 = zext<?>(v3149)
   t39 = (v3229 * v3157)
   t40 = (v3231 + v2234)
   t41 = (v3388 - v3347)
   t42 = (v3585 - v2792)
   t43 = (v3600 + v3592)
   t44 = (v3319 - v3390)
   t45 = (v3619 + v3612)
   t46 = (v3635 + v3627)
   t47 = (v3664 - v3672)
   t48 = (v3684 + v3676)
   t49 = (v3694 + v3672)
   t50 = (v3706 + v2792)
   t51 = (v2792 ^ v3761)
   t52 = (v3763 * v3761)
   t53 = (v3774 >> 0x3c)
   t54 = (v3783 >> 0x20)
   t55 = (v3785 >> (zext<64>(extract<7:0>(v3776)) & 0x3f))
   t56 = (v3792 ^ v3770)
   t57 = (v3799 * v3761)
   t58 = (v3806 ^ v2921)
   t59 = (v3834 ^ v3830)
   t60 = (v3836 * v3830)
   t61 = (v3847 >> 0x3c)
   t62 = (v3856 >> 0x20)
   t63 = (v3858 >> (zext<64>(extract<7:0>(v3849)) & 0x3f))
   t64 = (v3865 ^ v3843)
   t65 = (v3881 ^ v3879)
   t66 = (v3883 * v3879)
   t67 = (v3894 >> 0x3c)
   t68 = (v3903 >> 0x20)
   t69 = (v3905 >> (zext<64>(extract<7:0>(v3896)) & 0x3f))
   t70 = (v3872 * v3830)
   t71 = (v3912 ^ v3890)
   t72 = (v3923 * v3879)
   t73 = (v3919 ^ v3930)
   t74 = (v3943 ^ v3941)
   t75 = (v3945 * v3941)
   t76 = (v3956 >> 0x3c)
   t77 = (v3965 >> 0x20)
   t78 = (v3967 >> (zext<64>(extract<7:0>(v3958)) & 0x3f))
   t79 = (v3981 ^ v3934)
   t80 = (v3974 ^ v3952)
   t81 = (v3990 * v3941)
   t82 = (v3997 ^ v3930)
   t83 = (v4008 ^ v4001)
   t84 = (v4010 | v3983)
   t85 = (v4026 ^ v4024)
   t86 = (v4030 * v4024)
   t87 = (v4041 >> 0x3c)
   t88 = (v4050 >> 0x20)
   t89 = (v4052 >> (zext<64>(extract<7:0>(v4043)) & 0x3f))
   t90 = (v4059 ^ v4037)
   t91 = (v4066 * v4024)
   t92 = (v4073 ^ v3930)
   t93 = (v4084 ^ v4077)
   t94 = (v3698 + v2782)
   t95 = (v4093 + 0xffffffffffffff10)
   t96 = -(v3698)
   t97 = (v4115 + v3817)
   t98 = (v4117 * v3150)
   t99 = (v4138 - v4125)
  t100 = (v4086 | v4017)
  t101 = concat(0x0, ((v4170 == 1) ? 0x1 : 0x0))
  t102 = zext<?>(v4193)
  t103 = (v4216 ^ v4214)
  t104 = (v4218 * v4214)
  t105 = (v4229 >> 0x3c)
  t106 = (v4238 >> 0x20)
  t107 = (v4240 >> (zext<64>(extract<7:0>(v4231)) & 0x3f))
  t108 = (v4247 ^ v4225)
  t109 = (v4254 * v4214)
  t110 = (v4261 ^ v3930)
  t111 = (v4161 + v4125)
  t112 = (v4265 - v4272)
  t113 = (v4288 + v4280)
  t114 = (v4290 * v4201)
  t115 = (v4298 + v4272)
  t116 = (v4506 - v4302)
  t117 = (v4705 - v4302)
  t118 = (v4712 - v4529)
  t119 = (v4770 + v4720)
  t120 = (v4966 + v4302)
  t121 = (v4976 - v4968)
  t122 = (v5154 - v4302)
  t123 = (v5161 - v4529)
  t124 = (v5193 + v5185)
  t125 = (v4968 + v3254)
  t126 = (v5219 + v5211)
  t127 = (v5272 * v5274)
  t128 = (v5276 + v5294)
  t129 = (v5302 * v3150)
  t130 = (v5265 + v5310)
  t131 = (v5322 - v5314)
  t132 = (v5332 + v5324)
  t133 = (v5274 - v5282)
  t134 = (v5346 - v5310)
  t135 = (v5354 - v5342)
  t136 = (v5362 + v5290)
  t137 = (v5380 - v5310)
  t138 = (v5310 + v5282)
  t139 = (v5388 - v5342)
  t140 = (v5396 + v5342)
  t141 = (v5420 * v4194)
  t142 = (v5404 - v5422)
  t143 = (v5370 - v5422)
  t144 = (v5412 + v5422)
  t145 = (v5434 - v5470)
  t146 = (v5442 + v5470)
  t147 = (v5490 + v5482)
  t148 = zext<?>(v5534)
  t149 = zext<?>(v5537)
  t150 = zext<?>(v5545)
  t151 = zext<?>(v5554)
  t152 = zext<?>(v5559)
  t153 = zext<?>(v5567)
  t154 = zext<?>(v5576)
  t155 = zext<?>(v5579)
  t156 = zext<?>(v5588)
  t157 = (v5596 >> 0x19)
  t158 = (v5605 >> 0x18)
  t159 = zext<?>(v5614)
  t160 = concat(0x0, ((v5631 == 1) ? 0x1 : 0x0))
  t161 = concat(0x0, (((~(v5648) & ~(v5652)) == 1) ? 0x1 : 0x0))
  t162 = zext<?>(v5656)
  t163 = zext<?>(v5667)
  t164 = zext<?>(v5672)
  t165 = zext<?>(v5680)
  t166 = zext<?>(v5689)
  t167 = zext<?>(v5700)
  t168 = (v5690 << 0x19)
  t169 = (v5708 | v5589)
  t170 = (v5722 >> 0x32)
  t171 = (v5532 >> 0x31)
  t172 = zext<?>(v5738)
  t173 = concat(0x0, ((v5755 == 1) ? 0x1 : 0x0))
  t174 = concat(0x0, ((v5775 == 1) ? 0x1 : 0x0))
  t175 = zext<?>(v5779)
  t176 = zext<?>(v5787)
  t177 = concat(0x0, (((~(v5804) & ~(v5808)) == 1) ? 0x1 : 0x0))
  t178 = zext<?>(v5845)
  t179 = concat(0x0, ((v5851 == 1) ? 0x1 : 0x0))
  t180 = zext<?>(v5855)
  t181 = zext<?>(v5863)
  t182 = zext<?>(v5871)
  t183 = zext<?>(v5880)
  t184 = zext<?>(v5889)
  t185 = (v5898 & v5715)
  t186 = zext<?>(v5907)
  t187 = (v5908 << 0x32)
  t188 = (v5900 | v5916)
  t189 = (v5930 - v5923)
  t190 = (v5940 * v5942)
  t191 = (v5923 + v5944)
  t192 = -(v5948)
  t193 = (v5944 + v5968)
  t194 = (v5932 - v5972)
  t195 = (v6003 - v5948)
  t196 = (v6005 + v5994)
  t197 = (v5948 + v5980)
  t198 = (v6013 - v5980)
  t199 = (v6037 * v6039)
  t200 = (v6029 - v6041)
  t201 = (v6053 + v6045)
  t202 = (v6021 + v6041)
  t203 = (v6071 - v6041)
  t204 = (v6063 + v6083)
  t205 = (v6073 - v6083)
  t206 = (v6147 - v6001)
  t207 = (v6151 - v6159)
  t208 = (v6191 * v6183)
  t209 = (v6149 - v6197)
  t210 = (v6139 + v6205)
  t211 = (v6193 + v6221)
  t212 = (v6183 - v6225)
  t213 = -(v6197)
  t214 = (v6197 + v6221)
  t215 = (v6243 - v6221)
  t216 = (v6261 * v6039)
  t217 = (v6251 + v6263)
  t218 = (v6253 - v6263)
  t219 = (v6233 - v6263)
  t220 = (v6267 + v6291)
  t221 = (v6283 - v6291)
  t222 = (v6334 * v5942)
  t223 = (v6336 * v6346)
  t224 = (v6360 - v6354)
  t225 = (v6346 - v6354)
  t226 = (v6368 + v6394)
  t227 = (v6384 - v6394)
  t228 = (v6376 - v6394)
  t229 = (v6424 * v6039)
  t230 = (v6416 - v6426)
  t231 = (v6400 + v6426)
  t232 = (v6408 - v6426)
  t233 = (v6442 + v6438)
  t234 = (v6450 - v6438)
  t235 = concat(extract<63:8>(v6438), ((v4170 == 0) ? 0x1 : 0x0))
  t236 = concat(extract<63:8>(v6438), (((v4170 == 0) ? 0x1 : 0x0) & 0xdc))
  t237 = zext<?>(v6526)
  t238 = (v6545 | v6039)
  t239 = zext<?>(v6576)
  t240 = (v6568 | v6577)
  t241 = (v6595 * v6588)
  t242 = (v6601 + v6597)
  t243 = (v6603 * v3334)
  t244 = (v6626 + v6161)
  t245 = (v6636 * v6628)
  t246 = (v6649 + v6643)
  t247 = (v6676 - v6678)
  t248 = (v6678 + v3254)
  t249 = (v6698 + v6696)
  t250 = (v6733 + v6338)
  t251 = (v6338 - v6743)
  t252 = (v6755 + v6747)
  t253 = (v6757 * v6559)
  t254 = (v6747 - v6765)
  t255 = (v6777 + v6769)
  t256 = (v6769 - v6787)
  t257 = (v6799 + v6791)
  t258 = (v6821 + v6813)
  t259 = (v6843 + v6835)
  t260 = (v6743 + v3235)
  t261 = (v6857 + v6765)
  t262 = (v6865 + v6787)
  t263 = (v6905 + v6897)
  t264 = (v6907 + v5244)
  t265 = (v7109 * v7107)
  t266 = (v7115 >> 0x20)
  t267 = (v7124 >> 0x3c)
  t268 = (v7117 >> (zext<64>(extract<7:0>(v7126)) & 0x3f))
  t269 = (v7133 ^ v7111)
  t270 = (v7140 * v7107)
  t271 = (v7147 ^ v6957)
  t272 = (v7158 * v7151)
  t273 = (v7164 ^ v7160)
  t274 = (v7151 * v7103)
  t275 = (v7193 ^ v7105)
  t276 = zext<?>(v10056)
  t277 = zext<?>(v10061)
  t278 = (v10069 >> 0x1c)
  t279 = concat(0x0, ((v10087 == 1) ? 0x1 : 0x0))
  t280 = zext<?>(v10095)
  t281 = (v10098 << 0x1c)
  t282 = (v10062 | v10100)
  t283 = (v10114 >> 0x38)
  t284 = concat(extract<63:8>(v10096), ((v10128 == 1) ? 0x1 : 0x0))
  t285 = concat(0x0, (((v10087 == 1) ? 0x1 : 0x0) & ((v10128 == 1) ? 0x1 : 0x0)))
  t286 = concat(0x0, ((((v10087 == 1) ? 0x1 : 0x0) & ((v10128 == 1) ? 0x1 : 0x0)) + extract<7:0>(v10116)))
  t287 = zext<?>(v10148)
  t288 = (v10149 << 0x38)
  t289 = (v10107 & v10158)
  t290 = (v10160 | v10151)
  t291 = concat(extract<63:8>(v10151), 0x1)
  t292 = (v10185 - v10167)
  t293 = zext<?>(v10201)
  t294 = zext<?>(v10204)
  t295 = concat(0x0, ((v10221 == 1) ? 0x1 : 0x0))
  t296 = zext<?>(v10229)
  t297 = (v10232 << 0x1c)
  t298 = (v10205 | v10234)
  t299 = concat(extract<63:8>(v10230), ((v10253 == 1) ? 0x1 : 0x0))
  t300 = concat(0x0, (((v10221 == 1) ? 0x1 : 0x0) & ((v10253 == 1) ? 0x1 : 0x0)))
  t301 = concat(0x0, ((((v10221 == 1) ? 0x1 : 0x0) & ((v10253 == 1) ? 0x1 : 0x0)) + extract<7:0>(v10116)))
  t302 = zext<?>(v10273)
  t303 = (v10274 << 0x38)
  t304 = (v10241 & v10158)
  t305 = (v10283 | v10276)
  t306 = zext<?>(v10297)
  t307 = (v10300 - v10290)
  t308 = zext<?>(v10314)
  t309 = concat(0x0, ((v10331 == 1) ? 0x1 : 0x0))
  t310 = zext<?>(v10339)
  t311 = (v10348 << 0x1c)
  t312 = (v10315 | v10350)
  t313 = concat(extract<63:8>(v10340), ((v10369 == 1) ? 0x1 : 0x0))
  t314 = concat(0x0, (((v10331 == 1) ? 0x1 : 0x0) & ((v10369 == 1) ? 0x1 : 0x0)))
  t315 = concat(0x0, ((((v10331 == 1) ? 0x1 : 0x0) & ((v10369 == 1) ? 0x1 : 0x0)) + extract<7:0>(v10116)))
  t316 = zext<?>(v10389)
  t317 = (v10390 << 0x38)
  t318 = (v10357 & v10158)
  t319 = (v10399 | v10392)
  t320 = (v10183 - v10406)
  t321 = (v10807 ^ v10803)
  t322 = (v10809 * v10803)
  t323 = (v10820 >> 0x3c)
  t324 = (v10829 >> 0x20)
  t325 = (v10831 >> (zext<64>(extract<7:0>(v10822)) & 0x3f))
  t326 = (v10838 ^ v10816)
  t327 = (v10882 * v10803)
  t328 = (v10895 ^ v10893)
  t329 = (v10897 * v10893)
  t330 = (v10908 >> 0x3c)
  t331 = (v10917 >> 0x20)
  t332 = (v10919 >> (zext<64>(extract<7:0>(v10910)) & 0x3f))
  t333 = (v10926 ^ v10904)
  t334 = (v10933 * v10893)
  t335 = (v10889 ^ v10940)
  t336 = (v10953 ^ v10951)
  t337 = (v10955 * v10951)
  t338 = (v10966 >> 0x3c)
  t339 = (v10975 >> 0x20)
  t340 = (v10977 >> (zext<64>(extract<7:0>(v10968)) & 0x3f))
  t341 = (v10991 ^ v10944)
  t342 = (v10984 ^ v10962)
  t343 = (v11000 * v10951)
  t344 = (v11007 ^ v10940)
  t345 = (v11018 ^ v11011)
  t346 = (v11020 | v10993)
  t347 = concat(extract<63:8>(v11071), ((v11076 == 1) ? 0x1 : 0x0))
  t348 = (v10805 ^ v11080)
  t349 = (v11084 * v11080)
  t350 = (v11095 >> 0x3c)
  t351 = (v11104 >> 0x20)
  t352 = (v11106 >> (zext<64>(extract<7:0>(v11097)) & 0x3f))
  t353 = (v11113 ^ v11091)
  t354 = (v11120 * v11080)
  t355 = concat(extract<63:8>(v11071), 0x0)
  t356 = (v11127 ^ v10940)
  t357 = concat(0x0, ((v11160 == 1) ? 0x1 : 0x0))
  t358 = (v11166 ^ v11164)
  t359 = (v11168 * v11164)
  t360 = (v11179 >> 0x3c)
  t361 = (v11188 >> 0x20)
  t362 = (v11190 >> (zext<64>(extract<7:0>(v11181)) & 0x3f))
  t363 = (v11197 ^ v11175)
  t364 = (v11226 * v11164)
  t365 = (v11233 ^ v10940)
  t366 = (v11277 ^ v11273)
  t367 = (v11279 * v11273)
  t368 = (v11290 >> 0x3c)
  t369 = (v11299 >> 0x20)
  t370 = (v11301 >> (zext<64>(extract<7:0>(v11292)) & 0x3f))
  t371 = (v11315 + v11265)
  t372 = (v11308 ^ v11286)
  t373 = (v11325 * v11273)
  t374 = (v11338 ^ v11336)
  t375 = (v11340 * v11336)
  t376 = (v11351 >> 0x3c)
  t377 = (v11360 >> 0x20)
  t378 = (v11362 >> (zext<64>(extract<7:0>(v11353)) & 0x3f))
  t379 = (v11369 ^ v11347)
  t380 = (v11376 * v11336)
  t381 = (v11332 ^ v11383)
  t382 = (v11396 ^ v11394)
  t383 = (v11398 * v11394)
  t384 = (v11409 >> 0x3c)
  t385 = (v11418 >> 0x20)
  t386 = (v11420 >> (zext<64>(extract<7:0>(v11411)) & 0x3f))
  t387 = (v11434 ^ v11387)
  t388 = (v11427 ^ v11405)
  t389 = (v11443 * v11394)
  t390 = (v11450 ^ v11383)
  t391 = (v11461 ^ v11454)
  t392 = (v11463 | v11436)
  t393 = (v11479 ^ v11477)
  t394 = (v11481 * v11477)
  t395 = (v11492 >> 0x3c)
  t396 = (v11501 >> 0x20)
  t397 = (v11503 >> (zext<64>(extract<7:0>(v11494)) & 0x3f))
  t398 = (v11510 ^ v11488)
  t399 = (v11517 * v11477)
  t400 = (v11524 ^ v11383)
  t401 = (v11535 ^ v11528)
  t402 = (v11537 | v11470)
  t403 = concat(0x0, ((v11560 == 1) ? 0x1 : 0x0))
  t404 = (v11566 ^ v11564)
  t405 = (v11568 * v11564)
  t406 = (v11579 >> 0x3c)
  t407 = (v11588 >> 0x20)
  t408 = (v11590 >> (zext<64>(extract<7:0>(v11581)) & 0x3f))
  t409 = (v11597 ^ v11575)
  t410 = (v11622 * v11564)
  t411 = (v11629 ^ v11383)
  t412 = (v11658 + v11650)
  t413 = -(v11947)
  t414 = (v12167 & v12169)
  t415 = (v12171 + v12171)
  t416 = (v12186 + v12169)
  t417 = (v12188 - v12178)
  t418 = (v12221 & v12223)
  t419 = (v12196 & v12223)
  t420 = (v12239 >> 0x24)
  t421 = (v12169 >> 0x23)
  t422 = zext<?>(v12255)
  t423 = zext<?>(v12271)
  t424 = (v12198 & v12223)
  t425 = zext<?>(v12295)
  t426 = zext<?>(v12304)
  t427 = (v12305 << 0x24)
  t428 = (v12320 + v12313)
  t429 = (v12437 - v12430)
  t430 = (v12439 + v12447)
  t431 = (v12532 + v12439)
  t432 = -(v12771)
  t433 = (v12813 - v12806)
  t434 = (v12823 + v12815)
  t435 = concat(extract<63:8>(v12815), 0x1)
  t436 = (v12886 + v12880)
  t437 = zext<?>(v12904)
  t438 = zext<?>(v12909)
  t439 = zext<?>(v12917)
  t440 = zext<?>(v12920)
  t441 = (v12928 >> 0x1c)
  t442 = zext<?>(v12939)
  t443 = zext<?>(v12942)
  t444 = zext<?>(v12958)
  t445 = zext<?>(v12967)
  t446 = (v12959 << 0x1c)
  t447 = (v12921 | v12975)
  t448 = (v12930 >> 0x38)
  t449 = concat(extract<63:8>(v12989), (extract<7:0>(v12989) + zext<?>(v12998)))
  t450 = (v12982 & v13095)
  t451 = zext<?>(v13105)
  t452 = (v13106 << 0x38)
  t453 = (v13097 | v13108)
  t454 = (v13124 - v13115)
  t455 = (v13134 + v13126)
  t456 = (v13144 + v13136)
  t457 = (v13176 + v11633)
  t458 = (v13178 + v13168)
  t459 = (v13216 + v13208)
  t460 = extract<63:56>(v2059)
  t461 = extract<55:48>(v2059)
  t462 = extract<47:40>(v2059)
  t463 = extract<39:32>(v2059)
  t464 = extract<31:24>(v2059)
  t465 = extract<23:16>(v2059)
  t466 = extract<15:8>(v2059)
  t467 = extract<63:56>(v2050)
  t468 = extract<55:48>(v2050)
  t469 = extract<47:40>(v2050)
  t470 = extract<39:32>(v2050)
  t471 = extract<31:24>(v2050)
  t472 = extract<23:16>(v2050)
  t473 = extract<15:8>(v2050)
  t474 = extract<63:56>(v2056)
  t475 = extract<55:48>(v2056)
  t476 = extract<47:40>(v2056)
  t477 = extract<39:32>(v2056)
  t478 = extract<31:24>(v2056)
  t479 = extract<23:16>(v2056)
  t480 = extract<15:8>(v2056)
  t481 = extract<63:56>(v2048)
  t482 = extract<55:48>(v2048)
  t483 = extract<47:40>(v2048)
  t484 = extract<39:32>(v2048)
  t485 = extract<31:24>(v2048)
  t486 = extract<23:16>(v2048)
  t487 = extract<15:8>(v2048)
  t488 = extract<63:56>(v2049)
  t489 = extract<55:48>(v2049)
  t490 = extract<47:40>(v2049)
  t491 = extract<39:32>(v2049)
  t492 = extract<31:24>(v2049)
  t493 = extract<23:16>(v2049)
  t494 = extract<15:8>(v2049)
  t495 = extract<63:56>(v2055)
  t496 = extract<55:48>(v2055)
  t497 = extract<47:40>(v2055)
  t498 = extract<39:32>(v2055)
  t499 = extract<31:24>(v2055)
  t500 = extract<23:16>(v2055)
  t501 = extract<15:8>(v2055)
  t502 = extract<63:56>(v2054)
  t503 = extract<55:48>(v2054)
  t504 = extract<47:40>(v2054)
  t505 = extract<39:32>(v2054)
  t506 = extract<31:24>(v2054)
  t507 = extract<23:16>(v2054)
  t508 = extract<15:8>(v2054)
  t509 = extract<63:56>(v2051)
  t510 = extract<55:48>(v2051)
  t511 = extract<47:40>(v2051)
  t512 = extract<39:32>(v2051)
  t513 = extract<31:24>(v2051)
  t514 = extract<23:16>(v2051)
  t515 = extract<15:8>(v2051)
  t516 = extract<63:56>(v2247)
  t517 = extract<55:48>(v2247)
  t518 = extract<47:40>(v2247)
  t519 = extract<39:32>(v2247)
  t520 = extract<31:24>(v2247)
  t521 = extract<23:16>(v2247)
  t522 = extract<15:8>(v2247)
  t523 = extract<63:56>(v2058)
  t524 = extract<55:48>(v2058)
  t525 = extract<47:40>(v2058)
  t526 = extract<39:32>(v2058)
  t527 = extract<31:24>(v2058)
  t528 = extract<23:16>(v2058)
  t529 = extract<15:8>(v2058)
  t530 = extract<63:56>(v2053)
  t531 = extract<55:48>(v2053)
  t532 = extract<47:40>(v2053)
  t533 = extract<39:32>(v2053)
  t534 = extract<31:24>(v2053)
  t535 = extract<23:16>(v2053)
  t536 = extract<15:8>(v2053)
  t537 = extract<63:56>(v2057)
  t538 = extract<55:48>(v2057)
  t539 = extract<47:40>(v2057)
  t540 = extract<39:32>(v2057)
  t541 = extract<31:24>(v2057)
  t542 = extract<23:16>(v2057)
  t543 = extract<15:8>(v2057)
  t544 = extract<63:56>(v2794)
  t545 = extract<55:48>(v2794)
  t546 = extract<47:40>(v2794)
  t547 = extract<39:32>(v2794)
  t548 = extract<31:24>(v2794)
  t549 = extract<23:16>(v2794)
  t550 = extract<15:8>(v2794)
  t551 = (v3126 - v3133)
  t552 = (extract<31:0>(v3147) & extract<31:0>(v3073))
  t553 = extract<63:56>(v3150)
  t554 = extract<55:48>(v3150)
  t555 = extract<47:40>(v3150)
  t556 = extract<39:32>(v3150)
  t557 = extract<31:24>(v3149)
  t558 = extract<23:16>(v3149)
  t559 = extract<15:8>(v3149)
  t560 = extract<63:56>(v3235)
  t561 = extract<55:48>(v3235)
  t562 = extract<47:40>(v3235)
  t563 = extract<39:32>(v3235)
  t564 = extract<31:24>(v3235)
  t565 = extract<23:16>(v3235)
  t566 = extract<15:8>(v3235)
  t567 = extract<63:56>(v3267)
  t568 = extract<55:48>(v3267)
  t569 = extract<47:40>(v3267)
  t570 = extract<39:32>(v3267)
  t571 = extract<31:24>(v3267)
  t572 = extract<23:16>(v3267)
  t573 = extract<15:8>(v3267)
  t574 = extract<63:56>(v3280)
  t575 = extract<55:48>(v3280)
  t576 = extract<47:40>(v3280)
  t577 = extract<39:32>(v3280)
  t578 = extract<31:24>(v3280)
  t579 = extract<23:16>(v3280)
  t580 = extract<15:8>(v3280)
  t581 = extract<63:56>(v3293)
  t582 = extract<55:48>(v3293)
  t583 = extract<47:40>(v3293)
  t584 = extract<39:32>(v3293)
  t585 = extract<31:24>(v3293)
  t586 = extract<23:16>(v3293)
  t587 = extract<15:8>(v3293)
  t588 = extract<63:56>(v3306)
  t589 = extract<55:48>(v3306)
  t590 = extract<47:40>(v3306)
  t591 = extract<39:32>(v3306)
  t592 = extract<31:24>(v3306)
  t593 = extract<23:16>(v3306)
  t594 = extract<15:8>(v3306)
  t595 = extract<63:56>(v3321)
  t596 = extract<55:48>(v3321)
  t597 = extract<47:40>(v3321)
  t598 = extract<39:32>(v3321)
  t599 = extract<31:24>(v3321)
  t600 = extract<23:16>(v3321)
  t601 = extract<15:8>(v3321)
  t602 = extract<63:56>(v3319)
  t603 = extract<55:48>(v3319)
  t604 = extract<47:40>(v3319)
  t605 = extract<39:32>(v3319)
  t606 = extract<31:24>(v3319)
  t607 = extract<23:16>(v3319)
  t608 = extract<15:8>(v3319)
  t609 = extract<63:56>(v3347)
  t610 = extract<55:48>(v3347)
  t611 = extract<47:40>(v3347)
  t612 = extract<39:32>(v3347)
  t613 = extract<31:24>(v3347)
  t614 = extract<23:16>(v3347)
  t615 = extract<15:8>(v3347)
  t616 = extract<63:56>(v3710)
  t617 = extract<55:48>(v3710)
  t618 = extract<47:40>(v3710)
  t619 = extract<39:32>(v3710)
  t620 = extract<31:24>(v3710)
  t621 = extract<23:16>(v3710)
  t622 = extract<15:8>(v3710)
  t623 = extract<63:56>(v3810)
  t624 = extract<55:48>(v3810)
  t625 = extract<47:40>(v3810)
  t626 = extract<39:32>(v3810)
  t627 = extract<31:24>(v3810)
  t628 = extract<23:16>(v3810)
  t629 = extract<15:8>(v3810)
  t630 = ((v4170 == 0) ? 0x1 : 0x0)
  t631 = (extract<31:0>(v4187) & 0x1)
  t632 = extract<63:56>(v4194)
  t633 = extract<55:48>(v4194)
  t634 = extract<47:40>(v4194)
  t635 = extract<39:32>(v4194)
  t636 = extract<31:24>(v4193)
  t637 = extract<23:16>(v4193)
  t638 = extract<15:8>(v4193)
  t639 = extract<63:56>(v5244)
  t640 = extract<55:48>(v5244)
  t641 = extract<47:40>(v5244)
  t642 = extract<39:32>(v5244)
  t643 = extract<31:24>(v5244)
  t644 = extract<23:16>(v5244)
  t645 = extract<15:8>(v5244)
  t646 = extract<31:0>(v5532)
  t647 = (v5534 & 0x2fc5d5)
  t648 = (v5537 + v5537)
  t649 = extract<31:0>((v5532 + v5530))
  t650 = (v5554 & 0x1ffffff)
  t651 = -(v5545)
  t652 = extract<31:0>((v5532 + v5568))
  t653 = (v5576 + 0x2fc5d5)
  t654 = (v5579 & 0x1ffffff)
  t655 = (extract<31:0>(v5607) & 0x4ddf56)
  t656 = (v5559 - 0x2fc5d5)
  t657 = (v5588 - v5559)
  t658 = (extract<31:0>(v5598) + extract<31:0>(v5637))
  t659 = extract<31:0>((v5657 + v5665))
  t660 = (v5667 & 0x1ffffff)
  t661 = (v5667 - v5614)
  t662 = (v5680 - extract<31:0>(v5654))
  t663 = (v5689 & 0x1ffffff)
  t664 = (extract<31:0>(v5731) & 0x15fd)
  t665 = (v5672 - 0x126efab)
  t666 = (v5656 & 0x1ffffff)
  t667 = (extract<31:0>(v5777) & extract<31:0>(v5637))
  t668 = (v5779 | extract<31:0>(v5761))
  t669 = (v5700 - v5672)
  t670 = extract<63:56>(v5812)
  t671 = extract<55:48>(v5812)
  t672 = extract<47:40>(v5812)
  t673 = extract<39:32>(v5812)
  t674 = extract<31:24>(v5812)
  t675 = extract<23:16>(v5812)
  t676 = extract<15:8>(v5812)
  t677 = extract<63:56>(v5522)
  t678 = extract<55:48>(v5522)
  t679 = extract<47:40>(v5522)
  t680 = extract<39:32>(v5522)
  t681 = extract<31:24>(v5522)
  t682 = extract<23:16>(v5522)
  t683 = extract<15:8>(v5522)
  t684 = (v5614 | extract<31:0>(v5654))
  t685 = (extract<31:0>(v5853) & extract<31:0>(v5654))
  t686 = (v5855 | extract<31:0>(v5836))
  t687 = (v5863 + v5738)
  t688 = (v5787 + extract<31:0>(v5724))
  t689 = (v5880 - v5871)
  t690 = (v5889 + 0xafe)
  t691 = extract<63:56>(v6109)
  t692 = extract<55:48>(v6109)
  t693 = extract<47:40>(v6109)
  t694 = extract<39:32>(v6109)
  t695 = extract<31:24>(v6109)
  t696 = extract<23:16>(v6109)
  t697 = extract<15:8>(v6109)
  t698 = extract<63:56>(v6315)
  t699 = extract<55:48>(v6315)
  t700 = extract<47:40>(v6315)
  t701 = extract<39:32>(v6315)
  t702 = extract<31:24>(v6315)
  t703 = extract<23:16>(v6315)
  t704 = extract<15:8>(v6315)
  t705 = extract<63:56>(v6478)
  t706 = extract<55:48>(v6478)
  t707 = extract<47:40>(v6478)
  t708 = extract<39:32>(v6478)
  t709 = extract<31:24>(v6478)
  t710 = extract<23:16>(v6478)
  t711 = extract<15:8>(v6478)
  t712 = extract<31:0>(v6519)
  t713 = (((v4170 == 0) ? 0x1 : 0x0) & 0xdc)
  t714 = zext<?>(v6575)
  t715 = extract<63:56>(v6611)
  t716 = extract<55:48>(v6611)
  t717 = extract<47:40>(v6611)
  t718 = extract<39:32>(v6611)
  t719 = extract<31:24>(v6611)
  t720 = extract<23:16>(v6611)
  t721 = extract<15:8>(v6611)
  t722 = extract<63:56>(v6657)
  t723 = extract<55:48>(v6657)
  t724 = extract<47:40>(v6657)
  t725 = extract<39:32>(v6657)
  t726 = extract<31:24>(v6657)
  t727 = extract<23:16>(v6657)
  t728 = extract<15:8>(v6657)
  t729 = extract<63:56>(v6714)
  t730 = extract<55:48>(v6714)
  t731 = extract<47:40>(v6714)
  t732 = extract<39:32>(v6714)
  t733 = extract<31:24>(v6714)
  t734 = extract<23:16>(v6714)
  t735 = extract<15:8>(v6714)
  t736 = extract<63:56>(v6973)
  t737 = extract<55:48>(v6973)
  t738 = extract<47:40>(v6973)
  t739 = extract<39:32>(v6973)
  t740 = extract<31:24>(v6973)
  t741 = extract<23:16>(v6973)
  t742 = extract<15:8>(v6973)
  t743 = extract<63:56>(v6977)
  t744 = extract<55:48>(v6977)
  t745 = extract<47:40>(v6977)
  t746 = extract<39:32>(v6977)
  t747 = extract<31:24>(v6977)
  t748 = extract<23:16>(v6977)
  t749 = extract<15:8>(v6977)
  t750 = extract<63:56>(v6993)
  t751 = extract<55:48>(v6993)
  t752 = extract<47:40>(v6993)
  t753 = extract<39:32>(v6993)
  t754 = extract<31:24>(v6993)
  t755 = extract<23:16>(v6993)
  t756 = extract<15:8>(v6993)
  t757 = extract<63:56>(v6951)
  t758 = extract<55:48>(v6951)
  t759 = extract<47:40>(v6951)
  t760 = extract<39:32>(v6951)
  t761 = extract<31:24>(v6951)
  t762 = extract<23:16>(v6951)
  t763 = extract<15:8>(v6951)
  t764 = extract<63:56>(v6985)
  t765 = extract<55:48>(v6985)
  t766 = extract<47:40>(v6985)
  t767 = extract<39:32>(v6985)
  t768 = extract<31:24>(v6985)
  t769 = extract<23:16>(v6985)
  t770 = extract<15:8>(v6985)
  t771 = (v7099 - v7166)
  t772 = extract<63:56>(v7099)
  t773 = extract<55:48>(v7099)
  t774 = extract<47:40>(v7099)
  t775 = extract<39:32>(v7099)
  t776 = extract<31:24>(v7099)
  t777 = extract<23:16>(v7099)
  t778 = extract<15:8>(v7099)
  t779 = extract<63:56>(v7197)
  t780 = extract<55:48>(v7197)
  t781 = extract<47:40>(v7197)
  t782 = extract<39:32>(v7197)
  t783 = extract<31:24>(v7197)
  t784 = extract<23:16>(v7197)
  t785 = extract<15:8>(v7197)
  t786 = (v7219 - 0xf)
  t787 = extract<63:56>(v7276)
  t788 = extract<55:48>(v7276)
  t789 = extract<47:40>(v7276)
  t790 = extract<39:32>(v7276)
  t791 = extract<31:24>(v7276)
  t792 = extract<23:16>(v7276)
  t793 = extract<15:8>(v7276)
  t794 = extract<63:56>(v7233)
  t795 = extract<55:48>(v7233)
  t796 = extract<47:40>(v7233)
  t797 = extract<39:32>(v7233)
  t798 = extract<31:24>(v7233)
  t799 = extract<23:16>(v7233)
  t800 = extract<15:8>(v7233)
  t801 = extract<63:56>(v7219)
  t802 = extract<55:48>(v7219)
  t803 = extract<47:40>(v7219)
  t804 = extract<39:32>(v7219)
  t805 = extract<31:24>(v7219)
  t806 = extract<23:16>(v7219)
  t807 = extract<15:8>(v7219)
  t808 = extract<63:56>(v7353)
  t809 = extract<55:48>(v7353)
  t810 = extract<47:40>(v7353)
  t811 = extract<39:32>(v7353)
  t812 = extract<31:24>(v7353)
  t813 = extract<23:16>(v7353)
  t814 = extract<15:8>(v7353)
  t815 = extract<63:56>(v7273)
  t816 = extract<55:48>(v7273)
  t817 = extract<47:40>(v7273)
  t818 = extract<39:32>(v7273)
  t819 = extract<31:24>(v7273)
  t820 = extract<23:16>(v7273)
  t821 = extract<15:8>(v7273)
  t822 = extract<63:56>(v7215)
  t823 = extract<55:48>(v7215)
  t824 = extract<47:40>(v7215)
  t825 = extract<39:32>(v7215)
  t826 = extract<31:24>(v7215)
  t827 = extract<23:16>(v7215)
  t828 = extract<15:8>(v7215)
  t829 = extract<63:56>(v7217)
  t830 = extract<55:48>(v7217)
  t831 = extract<47:40>(v7217)
  t832 = extract<39:32>(v7217)
  t833 = extract<31:24>(v7217)
  t834 = extract<23:16>(v7217)
  t835 = extract<15:8>(v7217)
  t836 = extract<63:56>(v7111)
  t837 = extract<55:48>(v7111)
  t838 = extract<47:40>(v7111)
  t839 = extract<39:32>(v7111)
  t840 = extract<31:24>(v7111)
  t841 = extract<23:16>(v7111)
  t842 = extract<15:8>(v7111)
  t843 = extract<63:56>(v7285)
  t844 = extract<55:48>(v7285)
  t845 = extract<47:40>(v7285)
  t846 = extract<39:32>(v7285)
  t847 = extract<31:24>(v7285)
  t848 = extract<23:16>(v7285)
  t849 = extract<15:8>(v7285)
  t850 = extract<63:56>(v7282)
  t851 = extract<55:48>(v7282)
  t852 = extract<47:40>(v7282)
  t853 = extract<39:32>(v7282)
  t854 = extract<31:24>(v7282)
  t855 = extract<23:16>(v7282)
  t856 = extract<15:8>(v7282)
  t857 = extract<63:56>(v7480)
  t858 = extract<55:48>(v7480)
  t859 = extract<47:40>(v7480)
  t860 = extract<39:32>(v7480)
  t861 = extract<31:24>(v7480)
  t862 = extract<23:16>(v7480)
  t863 = extract<15:8>(v7480)
  t864 = extract<63:56>(v7477)
  t865 = extract<55:48>(v7477)
  t866 = extract<47:40>(v7477)
  t867 = extract<39:32>(v7477)
  t868 = extract<31:24>(v7477)
  t869 = extract<23:16>(v7477)
  t870 = extract<15:8>(v7477)
  t871 = extract<63:56>(v6987)
  t872 = extract<55:48>(v6987)
  t873 = extract<47:40>(v6987)
  t874 = extract<39:32>(v6987)
  t875 = extract<31:24>(v6987)
  t876 = extract<23:16>(v6987)
  t877 = extract<15:8>(v6987)
  t878 = extract<63:56>(v7279)
  t879 = extract<55:48>(v7279)
  t880 = extract<47:40>(v7279)
  t881 = extract<39:32>(v7279)
  t882 = extract<31:24>(v7279)
  t883 = extract<23:16>(v7279)
  t884 = extract<15:8>(v7279)
  t885 = extract<63:56>(v6997)
  t886 = extract<55:48>(v6997)
  t887 = extract<47:40>(v6997)
  t888 = extract<39:32>(v6997)
  t889 = extract<31:24>(v6997)
  t890 = extract<23:16>(v6997)
  t891 = extract<15:8>(v6997)
  t892 = extract<63:56>(v7641)
  t893 = extract<55:48>(v7641)
  t894 = extract<47:40>(v7641)
  t895 = extract<39:32>(v7641)
  t896 = extract<31:24>(v7641)
  t897 = extract<23:16>(v7641)
  t898 = extract<15:8>(v7641)
  t899 = extract<63:56>(v7007)
  t900 = extract<55:48>(v7007)
  t901 = extract<47:40>(v7007)
  t902 = extract<39:32>(v7007)
  t903 = extract<31:24>(v7007)
  t904 = extract<23:16>(v7007)
  t905 = extract<15:8>(v7007)
  t906 = extract<63:56>(v8218)
  t907 = extract<55:48>(v8218)
  t908 = extract<47:40>(v8218)
  t909 = extract<39:32>(v8218)
  t910 = extract<31:24>(v8218)
  t911 = extract<23:16>(v8218)
  t912 = extract<15:8>(v8218)
  t913 = extract<63:56>(v8231)
  t914 = extract<55:48>(v8231)
  t915 = extract<47:40>(v8231)
  t916 = extract<39:32>(v8231)
  t917 = extract<31:24>(v8231)
  t918 = extract<23:16>(v8231)
  t919 = extract<15:8>(v8231)
  t920 = extract<63:56>(v8257)
  t921 = extract<55:48>(v8257)
  t922 = extract<47:40>(v8257)
  t923 = extract<39:32>(v8257)
  t924 = extract<31:24>(v8257)
  t925 = extract<23:16>(v8257)
  t926 = extract<15:8>(v8257)
  t927 = extract<63:56>(v8270)
  t928 = extract<55:48>(v8270)
  t929 = extract<47:40>(v8270)
  t930 = extract<39:32>(v8270)
  t931 = extract<31:24>(v8270)
  t932 = extract<23:16>(v8270)
  t933 = extract<15:8>(v8270)
  t934 = extract<63:56>(v8296)
  t935 = extract<55:48>(v8296)
  t936 = extract<47:40>(v8296)
  t937 = extract<39:32>(v8296)
  t938 = extract<31:24>(v8296)
  t939 = extract<23:16>(v8296)
  t940 = extract<15:8>(v8296)
  t941 = extract<63:56>(v8309)
  t942 = extract<55:48>(v8309)
  t943 = extract<47:40>(v8309)
  t944 = extract<39:32>(v8309)
  t945 = extract<31:24>(v8309)
  t946 = extract<23:16>(v8309)
  t947 = extract<15:8>(v8309)
  t948 = extract<63:56>(v8322)
  t949 = extract<55:48>(v8322)
  t950 = extract<47:40>(v8322)
  t951 = extract<39:32>(v8322)
  t952 = extract<31:24>(v8322)
  t953 = extract<23:16>(v8322)
  t954 = extract<15:8>(v8322)
  t955 = extract<63:56>(v8335)
  t956 = extract<55:48>(v8335)
  t957 = extract<47:40>(v8335)
  t958 = extract<39:32>(v8335)
  t959 = extract<31:24>(v8335)
  t960 = extract<23:16>(v8335)
  t961 = extract<15:8>(v8335)
  t962 = extract<63:56>(v8348)
  t963 = extract<55:48>(v8348)
  t964 = extract<47:40>(v8348)
  t965 = extract<39:32>(v8348)
  t966 = extract<31:24>(v8348)
  t967 = extract<23:16>(v8348)
  t968 = extract<15:8>(v8348)
  t969 = extract<31:0>((0x30 + v10054))
  t970 = (v10056 & 0xfffffff)
  t971 = (v10061 - 0x30)
  t972 = extract<31:0>((v10093 + v10071))
  t973 = (v10095 & 0xfffffff)
  t974 = ((((v10087 == 1) ? 0x1 : 0x0) & ((v10128 == 1) ? 0x1 : 0x0)) + extract<7:0>(v10116))
  t975 = zext<?>(v10147)
  t976 = extract<31:0>((0x38 + v10054))
  t977 = (v10201 & 0xfffffff)
  t978 = (v10204 - 0x38)
  t979 = extract<31:0>((v10227 + v10071))
  t980 = (v10229 & 0xfffffff)
  t981 = ((((v10221 == 1) ? 0x1 : 0x0) & ((v10253 == 1) ? 0x1 : 0x0)) + extract<7:0>(v10116))
  t982 = zext<?>(v10272)
  t983 = extract<31:0>((0x40 + v10054))
  t984 = (v10297 & 0xfffffff)
  t985 = (v10314 - 0x40)
  t986 = (extract<31:0>(v10071) + extract<31:0>(v10337))
  t987 = (v10339 & 0xfffffff)
  t988 = ((((v10331 == 1) ? 0x1 : 0x0) & ((v10369 == 1) ? 0x1 : 0x0)) + extract<7:0>(v10116))
  t989 = zext<?>(v10388)
  t990 = extract<63:56>(v10696)
  t991 = extract<55:48>(v10696)
  t992 = extract<47:40>(v10696)
  t993 = extract<39:32>(v10696)
  t994 = extract<31:24>(v10696)
  t995 = extract<23:16>(v10696)
  t996 = extract<15:8>(v10696)
  t997 = extract<63:56>(v10751)
  t998 = extract<55:48>(v10751)
  t999 = extract<47:40>(v10751)
  t1000 = extract<39:32>(v10751)
  t1001 = extract<31:24>(v10751)
  t1002 = extract<23:16>(v10751)
  t1003 = extract<15:8>(v10751)
  t1004 = (v11138 - v11145)
  t1005 = extract<63:56>(v11237)
  t1006 = extract<55:48>(v11237)
  t1007 = extract<47:40>(v11237)
  t1008 = extract<39:32>(v11237)
  t1009 = extract<31:24>(v11237)
  t1010 = extract<23:16>(v11237)
  t1011 = extract<15:8>(v11237)
  t1012 = (extract<31:0>(v12248) & 0x8a58f1d)
  t1013 = (v12232 - v12225)
  t1014 = (extract<31:0>(v12241) + zext<?>(v12265))
  t1015 = (v12232 - v12280)
  t1016 = (v12271 - (v12255 + zext<?>(v12289)))
  t1017 = (v12295 + 0x452c78e)
  t1018 = extract<31:0>(v12902)
  t1019 = (v12904 & 0xfffffff)
  t1020 = extract<31:0>((0x8 + v12902))
  t1021 = (v12917 & 0xfffffff)
  t1022 = extract<31:0>(v12932)
  t1023 = (v12939 & 0xfffffff)
  t1024 = (v12920 - v12909)
  t1025 = (extract<31:0>(v12932) + zext<?>(v12952))
  t1026 = (0xfffffff & v12958)
  t1027 = (v12967 - v12942)
  t1028 = extract<63:56>(v12111)
  t1029 = extract<55:48>(v12111)
  t1030 = extract<47:40>(v12111)
  t1031 = extract<39:32>(v12111)
  t1032 = extract<31:24>(v12111)
  t1033 = extract<23:16>(v12111)
  t1034 = extract<15:8>(v12111)
  t1035 = extract<63:56>(v12796)
  t1036 = extract<55:48>(v12796)
  t1037 = extract<47:40>(v12796)
  t1038 = extract<39:32>(v12796)
  t1039 = extract<31:24>(v12796)
  t1040 = extract<23:16>(v12796)
  t1041 = extract<15:8>(v12796)
  t1042 = extract<63:56>(v12894)
  t1043 = extract<55:48>(v12894)
  t1044 = extract<47:40>(v12894)
  t1045 = extract<39:32>(v12894)
  t1046 = extract<31:24>(v12894)
  t1047 = extract<23:16>(v12894)
  t1048 = extract<15:8>(v12894)
  t1049 = (extract<7:0>(v12989) + zext<?>(v12998))
  t1050 = zext<?>(v13104)
  t1051 = extract<63:56>(v13232)
  t1052 = extract<55:48>(v13232)
  t1053 = extract<47:40>(v13232)
  t1054 = extract<39:32>(v13232)
  t1055 = extract<31:24>(v13232)
  t1056 = extract<23:16>(v13232)
  t1057 = extract<15:8>(v13232)
  t1058 = extract<63:56>(v13496)
  t1059 = extract<55:48>(v13496)
  t1060 = extract<47:40>(v13496)
  t1061 = extract<39:32>(v13496)
  t1062 = extract<31:24>(v13496)
  t1063 = extract<23:16>(v13496)
  t1064 = extract<15:8>(v13496)
  t1065 = extract<63:56>(v13500)
  t1066 = extract<55:48>(v13500)
  t1067 = extract<47:40>(v13500)
  t1068 = extract<39:32>(v13500)
  t1069 = extract<31:24>(v13500)
  t1070 = extract<23:16>(v13500)
  t1071 = extract<15:8>(v13500)
  t1072 = extract<63:56>(v13510)
  t1073 = extract<55:48>(v13510)
  t1074 = extract<47:40>(v13510)
  t1075 = extract<39:32>(v13510)
  t1076 = extract<31:24>(v13510)
  t1077 = extract<23:16>(v13510)
  t1078 = extract<15:8>(v13510)
  t1079 = extract<63:56>(v13516)
  t1080 = extract<55:48>(v13516)
  t1081 = extract<47:40>(v13516)
  t1082 = extract<39:32>(v13516)
  t1083 = extract<31:24>(v13516)
  t1084 = extract<23:16>(v13516)
  t1085 = extract<15:8>(v13516)
  t1086 = extract<63:56>(v13474)
  t1087 = extract<55:48>(v13474)
  t1088 = extract<47:40>(v13474)
  t1089 = extract<39:32>(v13474)
  t1090 = extract<31:24>(v13474)
  t1091 = extract<23:16>(v13474)
  t1092 = extract<15:8>(v13474)
  t1093 = extract<63:56>(v13508)
  t1094 = extract<55:48>(v13508)
  t1095 = extract<47:40>(v13508)
  t1096 = extract<39:32>(v13508)
  t1097 = extract<31:24>(v13508)
  t1098 = extract<23:16>(v13508)
  t1099 = extract<15:8>(v13508)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x18178af4a: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1812b3309: mov rbp, rsp
    rbp = v2770;

    // 0x1812b3313: mov r14, qword ptr [r12 + 0xb8]
    r14 = v2054;

    // 0x1812b331b: mov r11, qword ptr [r12 + 0x138]
    r11 = v2053;

    // 0x1812b3323: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x1812b3332: mov r8, r10
    r8 = v2798;

    // 0x1812b3335: sub r8, r11
    r8 = t1;

    // 0x1812b3373: mov rdx, r14
    rdx = v2792;

    // 0x1812b3376: xor rdx, rax
    rdx = t2;

    // 0x1812b3379: imul rdx, rax
    rdx = t3;

    // 0x1812b337d: mov rcx, rdx
    rcx = v2881;

    // 0x1812b3380: shr rcx, 0x3c
    rcx = t4;

    // 0x1812b3384: mov rsi, rdx
    rsi = v2881;

    // 0x1812b3387: shr rsi, 0x20
    rsi = t5;

    // 0x1812b338b: shr rsi, cl
    rsi = t6;

    // 0x1812b338e: imul r8, r15
    r8 = v2802;

    // 0x1812b3392: xor rsi, rdx
    rsi = t7;

    // 0x1812b3395: imul rsi, rax
    rsi = t8;

    // 0x1812b33a3: mov rdx, r14
    rdx = v2792;

    // 0x1812b33a6: xor rdx, rax
    rdx = t9;

    // 0x1812b33a9: imul rdx, rax
    rdx = t10;

    // 0x1812b33ad: mov rcx, rdx
    rcx = v2936;

    // 0x1812b33b0: shr rcx, 0x3c
    rcx = t11;

    // 0x1812b33b4: mov rdi, rdx
    rdi = v2936;

    // 0x1812b33b7: shr rdi, 0x20
    rdi = t12;

    // 0x1812b33bb: shr rdi, cl
    rdi = t13;

    // 0x1812b33be: xor rdi, rdx
    rdi = t14;

    // 0x1812b33c1: imul rdi, rax
    rdi = t15;

    // 0x1812b33c5: xor rdi, rsi
    rdi = t16;

    // 0x1812b33d2: xor rdx, rdi
    rdx = t17;

    // 0x1812b33df: mov rdi, r14
    rdi = v2792;

    // 0x1812b33e2: xor rdi, rax
    rdi = t18;

    // 0x1812b33e5: imul rdi, rax
    rdi = t19;

    // 0x1812b33e9: mov rcx, rdi
    rcx = v3003;

    // 0x1812b33ec: shr rcx, 0x3c
    rcx = t20;

    // 0x1812b33f0: mov r9, rdi
    r9 = v3003;

    // 0x1812b33f3: shr r9, 0x20
    r9 = t21;

    // 0x1812b33f7: shr r9, cl
    r9 = t22;

    // 0x1812b33fa: xor r9, rdi
    r9 = t23;

    // 0x1812b33fd: imul r9, rax
    r9 = t24;

    // 0x1812b3401: xor r9, rsi
    r9 = t25;

    // 0x1812b340e: xor rcx, r9
    rcx = t26;

    // 0x1812b3413: or rcx, rdx
    rcx = t27;

    // 0x1812b3416: sete al
    rax = t28;

    // 0x1812b3423: mov rdi, r14
    rdi = v2792;

    // 0x1812b3426: xor rdi, rdx
    rdi = t29;

    // 0x1812b3429: imul rdi, rdx
    rdi = t30;

    // 0x1812b342d: mov rcx, rdi
    rcx = v3086;

    // 0x1812b3430: shr rcx, 0x3c
    rcx = t31;

    // 0x1812b3434: mov r9, rdi
    r9 = v3086;

    // 0x1812b3437: shr r9, 0x20
    r9 = t32;

    // 0x1812b343b: shr r9, cl
    r9 = t33;

    // 0x1812b343e: xor r9, rdi
    r9 = t34;

    // 0x1812b3441: imul r9, rdx
    r9 = t35;

    // 0x1812b3445: xor r9, rsi
    r9 = t36;

    // 0x1812b3455: mov rbx, qword ptr [r12 + 0xc0]
    rbx = v2398;

    // 0x1812b3462: sete cl
    rcx = t37;

    // 0x1812b3465: and ecx, eax
    rcx = t38;

    // 0x1812b3467: mov r9, rcx
    r9 = v3150;

    // 0x1812b347b: mov rax, r10
    rax = v2798;

    // 0x1812b3481: mov rdx, rax
    rdx = v3181;

    // 0x1812b3494: imul rdi, r15
    rdi = v3201;

    // 0x1812b34a8: imul rdx, r9
    rdx = t39;

    // 0x1812b34ac: add rdx, qword ptr [r12 + 0x50]
    rdx = t40;

    // 0x1812b34b8: mov rdx, qword ptr [r12]
    rdx = v2710;

    // 0x1812b34c0: mov rdx, qword ptr [r12 + 8]
    rdx = v2059;

    // 0x1812b34c9: mov rdx, qword ptr [r12 + 0x38]
    rdx = v2050;

    // 0x1812b34d2: mov rdx, qword ptr [r12 + 0x78]
    rdx = v2048;

    // 0x1812b34de: mov rdx, qword ptr [r12 + 0x80]
    rdx = v2049;

    // 0x1812b34ed: mov rdx, qword ptr [r12 + 0xa0]
    rdx = v2055;

    // 0x1812b34f5: mov r9, qword ptr [r12 + 0xc8]
    r9 = v2051;

    // 0x1812b3513: mov r9, qword ptr [r12 + 0x120]
    r9 = v2058;

    // 0x1812b351b: mov rdi, qword ptr [r12 + 0x170]
    rdi = v2411;

    // 0x1812b3540: mov rcx, r10
    rcx = v2798;

    // 0x1812b3543: mov rdi, r10
    rdi = v2798;

    // 0x1812b3546: sub rcx, r9
    rcx = t41;

    // 0x1812b3564: mov r8, qword ptr [rbp - 0x70]
    r8 = v2838;

    // 0x1812b3568: or r8, r10
    r8 = v3428;

    // 0x1812b356b: imul r8, rcx
    r8 = v3392;

    // 0x1812b35b0: imul r9, r15
    r9 = v3506;

    // 0x1812b35d1: imul r8, r10
    r8 = v3536;

    // 0x1812b35e5: sub rax, r14
    rax = t42;

    // 0x1812b35f2: add r8, rax
    r8 = t43;

    // 0x1812b3602: sub rdx, rdi
    rdx = t44;

    // 0x1812b3605: add rdx, rax
    rdx = t45;

    // 0x1812b3612: add r9, rdx
    r9 = t46;

    // 0x1812b3615: mov rdx, rbx
    rdx = v3143;

    // 0x1812b362b: imul r9, r15
    r9 = v3637;

    // 0x1812b362f: sub rdx, r9
    rdx = t47;

    // 0x1812b363c: add rax, rdx
    rax = t48;

    // 0x1812b363f: imul rax, r10
    rax = v3686;

    // 0x1812b3643: add rax, r9
    rax = t49;

    // 0x1812b3646: imul r8, r15
    r8 = v3602;

    // 0x1812b364a: add r8, r14
    r8 = t50;

    // 0x1812b367c: xor r14, rdx
    r14 = t51;

    // 0x1812b367f: imul r14, rdx
    r14 = t52;

    // 0x1812b3683: mov rcx, r14
    rcx = v3770;

    // 0x1812b3686: shr rcx, 0x3c
    rcx = t53;

    // 0x1812b368a: mov r8, r14
    r8 = v3770;

    // 0x1812b368d: shr r8, 0x20
    r8 = t54;

    // 0x1812b3691: shr r8, cl
    r8 = t55;

    // 0x1812b3694: xor r8, r14
    r8 = t56;

    // 0x1812b3697: imul r8, rdx
    r8 = t57;

    // 0x1812b369b: xor r8, rsi
    r8 = t58;

    // 0x1812b369e: mov r11, r8
    r11 = v3810;

    // 0x1812b36b2: mov rbx, qword ptr [rbp - 0x28]
    rbx = v3267;

    // 0x1812b36b6: mov r8, rbx
    r8 = v3832;

    // 0x1812b36b9: xor r8, rsi
    r8 = t59;

    // 0x1812b36bc: imul r8, rsi
    r8 = t60;

    // 0x1812b36c0: mov rcx, r8
    rcx = v3843;

    // 0x1812b36c3: shr rcx, 0x3c
    rcx = t61;

    // 0x1812b36c7: mov rdx, r8
    rdx = v3843;

    // 0x1812b36ca: shr rdx, 0x20
    rdx = t62;

    // 0x1812b36ce: shr rdx, cl
    rdx = t63;

    // 0x1812b36d1: xor rdx, r8
    rdx = t64;

    // 0x1812b36de: mov r9, rbx
    r9 = v3832;

    // 0x1812b36e1: xor r9, r8
    r9 = t65;

    // 0x1812b36e4: imul r9, r8
    r9 = t66;

    // 0x1812b36e8: mov rcx, r9
    rcx = v3890;

    // 0x1812b36eb: shr rcx, 0x3c
    rcx = t67;

    // 0x1812b36ef: mov r14, r9
    r14 = v3890;

    // 0x1812b36f2: shr r14, 0x20
    r14 = t68;

    // 0x1812b36f6: shr r14, cl
    r14 = t69;

    // 0x1812b36f9: imul rdx, rsi
    rdx = t70;

    // 0x1812b36fd: xor r14, r9
    r14 = t71;

    // 0x1812b3700: imul r14, r8
    r14 = t72;

    // 0x1812b3704: xor rdx, r14
    rdx = t73;

    // 0x1812b3711: mov r8, rbx
    r8 = v3832;

    // 0x1812b3714: xor r8, rsi
    r8 = t74;

    // 0x1812b3717: imul r8, rsi
    r8 = t75;

    // 0x1812b371b: mov rcx, r8
    rcx = v3952;

    // 0x1812b371e: shr rcx, 0x3c
    rcx = t76;

    // 0x1812b3722: mov r9, r8
    r9 = v3952;

    // 0x1812b3725: shr r9, 0x20
    r9 = t77;

    // 0x1812b3729: shr r9, cl
    r9 = t78;

    // 0x1812b3736: xor rcx, rdx
    rcx = t79;

    // 0x1812b3739: xor r9, r8
    r9 = t80;

    // 0x1812b373c: imul r9, rsi
    r9 = t81;

    // 0x1812b3740: xor r9, r14
    r9 = t82;

    // 0x1812b374d: xor rsi, r9
    rsi = t83;

    // 0x1812b3750: or rsi, rcx
    rsi = t84;

    // 0x1812b375d: mov r8, rbx
    r8 = v3832;

    // 0x1812b3760: mov rdi, rbx
    rdi = v3832;

    // 0x1812b3763: xor r8, rdx
    r8 = t85;

    // 0x1812b3766: imul r8, rdx
    r8 = t86;

    // 0x1812b376a: mov rcx, r8
    rcx = v4037;

    // 0x1812b376d: shr rcx, 0x3c
    rcx = t87;

    // 0x1812b3771: mov r9, r8
    r9 = v4037;

    // 0x1812b3774: shr r9, 0x20
    r9 = t88;

    // 0x1812b3778: shr r9, cl
    r9 = t89;

    // 0x1812b377b: xor r9, r8
    r9 = t90;

    // 0x1812b377e: imul r9, rdx
    r9 = t91;

    // 0x1812b3782: xor r9, r14
    r9 = t92;

    // 0x1812b378f: xor rcx, r9
    rcx = t93;

    // 0x1812b3792: lea r8, [rax + rbp]
    r8 = t94;

    // 0x1812b3796: add r8, -0xf0
    r8 = t95;

    // 0x1812b379d: neg rax
    rax = t96;

    // 0x1812b37af: add r9, r11
    r9 = t97;

    // 0x1812b37b2: imul r9, qword ptr [rbp - 0x20]
    r9 = t98;

    // 0x1812b37c7: sub rdx, r9
    rdx = t99;

    // 0x1812b37d2: imul rdx, r11
    rdx = v4140;

    // 0x1812b37d6: or rcx, rsi
    rcx = t100;

    // 0x1812b37e9: sete al
    rax = t101;

    // 0x1812b37f0: and eax, r15d
    rax = t102;

    // 0x1812b37f3: mov r8, rax
    r8 = v4194;

    // 0x1812b3804: mov rsi, rdi
    rsi = v4028;

    // 0x1812b3807: xor rsi, rax
    rsi = t103;

    // 0x1812b380a: imul rsi, rax
    rsi = t104;

    // 0x1812b380e: mov rcx, rsi
    rcx = v4225;

    // 0x1812b3811: shr rcx, 0x3c
    rcx = t105;

    // 0x1812b3815: mov r11, rsi
    r11 = v4225;

    // 0x1812b3818: shr r11, 0x20
    r11 = t106;

    // 0x1812b381c: shr r11, cl
    r11 = t107;

    // 0x1812b381f: xor r11, rsi
    r11 = t108;

    // 0x1812b3822: imul r11, rax
    r11 = t109;

    // 0x1812b3826: xor r11, r14
    r11 = t110;

    // 0x1812b3829: add rdx, r9
    rdx = t111;

    // 0x1812b382c: sub r11, rdx
    r11 = t112;

    // 0x1812b3839: add rsi, r11
    rsi = t113;

    // 0x1812b383c: imul rsi, r8
    rsi = t114;

    // 0x1812b3840: add rsi, rdx
    rsi = t115;

    // 0x1812b384d: mov rdi, rbx
    rdi = v4183;

    // 0x1812b3850: mov rdx, rbx
    rdx = v4183;

    // 0x1812b3853: xor rdx, rax
    rdx = v4310;

    // 0x1812b385a: mov rcx, rdx
    rcx = v4323;

    // 0x1812b3861: mov r14, rdx
    r14 = v4323;

    // 0x1812b3875: mov r11, rbx
    r11 = v4183;

    // 0x1812b3878: xor r11, r9
    r11 = v4352;

    // 0x1812b387f: mov rcx, r11
    rcx = v4363;

    // 0x1812b3886: mov rbx, r11
    rbx = v4363;

    // 0x1812b388d: shr rbx, cl
    rbx = v4378;

    // 0x1812b38b8: mov r9, rdi
    r9 = v4312;

    // 0x1812b38bb: xor r9, rdx
    r9 = v4430;

    // 0x1812b38c2: mov rcx, r9
    rcx = v4441;

    // 0x1812b38c9: mov r11, r9
    r11 = v4441;

    // 0x1812b38fa: sub r15, rsi
    r15 = t116;

    // 0x1812b3904: imul r15, rdx
    r15 = v4508;

    // 0x1812b3918: mov r9, rdi
    r9 = v4312;

    // 0x1812b3922: xor r9, rdx
    r9 = v4542;

    // 0x1812b3929: mov rcx, r9
    rcx = v4564;

    // 0x1812b3930: mov r11, r9
    r11 = v4564;

    // 0x1812b3961: mov rbx, rcx
    rbx = v4634;

    // 0x1812b3972: mov r9, rdi
    r9 = v4312;

    // 0x1812b3975: xor r9, rdx
    r9 = v4654;

    // 0x1812b397c: mov rcx, r9
    rcx = v4665;

    // 0x1812b3983: mov rax, r9
    rax = v4665;

    // 0x1812b3997: sub rax, rsi
    rax = t117;

    // 0x1812b399a: sub rax, r15
    rax = t118;

    // 0x1812b39a7: mov rdi, qword ptr [rbp - 0x30]
    rdi = v3349;

    // 0x1812b39ab: mov r10, rdi
    r10 = v4730;

    // 0x1812b39ae: xor r10, r9
    r10 = v4728;

    // 0x1812b39b5: mov rcx, r10
    rcx = v4741;

    // 0x1812b39bc: mov rdx, r10
    rdx = v4741;

    // 0x1812b39d0: add r14, rax
    r14 = t119;

    // 0x1812b39e4: mov r10, rdi
    r10 = v4730;

    // 0x1812b39e7: xor r10, r9
    r10 = v4791;

    // 0x1812b39ee: mov rcx, r10
    rcx = v4802;

    // 0x1812b39f5: mov rax, r10
    rax = v4802;

    // 0x1812b3a13: mov r10, rdi
    r10 = v4730;

    // 0x1812b3a16: xor r10, r9
    r10 = v4849;

    // 0x1812b3a1d: mov rcx, r10
    rcx = v4860;

    // 0x1812b3a24: mov r11, r10
    r11 = v4860;

    // 0x1812b3a56: mov r12, r13
    r12 = v2796;

    // 0x1812b3a6c: mov r11, qword ptr [rbp - 0x10]
    r11 = v3735;

    // 0x1812b3a73: lea rdx, [r15 + r14]
    rdx = v4529;

    // 0x1812b3a77: add rdx, rsi
    rdx = t120;

    // 0x1812b3a84: sub r10, rdx
    r10 = t121;

    // 0x1812b3aa6: mov r13, rdi
    r13 = v4730;

    // 0x1812b3aa9: xor r13, r9
    r13 = v5019;

    // 0x1812b3ab0: mov rcx, r13
    rcx = v5030;

    // 0x1812b3ab7: mov r11, r13
    r11 = v5030;

    // 0x1812b3ae9: xor rdi, r9
    rdi = v5096;

    // 0x1812b3af0: mov rcx, rdi
    rcx = v5105;

    // 0x1812b3af7: mov r13, rdi
    r13 = v5105;

    // 0x1812b3b11: sub r13, rsi
    r13 = t122;

    // 0x1812b3b14: sub r13, r15
    r13 = t123;

    // 0x1812b3b17: sub r13, r14
    r13 = v5169;

    // 0x1812b3b1a: sub r13, r10
    r13 = v5177;

    // 0x1812b3b27: add rax, r13
    rax = t124;

    // 0x1812b3b2a: add rdx, qword ptr [rbp - 0x78]
    rdx = t125;

    // 0x1812b3b2e: add rdx, r10
    rdx = v5203;

    // 0x1812b3b3b: add rcx, rdx
    rcx = t126;

    // 0x1812b3b49: add rcx, rax
    rcx = v5221;

    // 0x1812b3b67: mov rdi, qword ptr [rbp - 0x18]
    rdi = v3280;

    // 0x1812b3b6b: imul rcx, rdi
    rcx = t127;

    // 0x1812b3b6f: mov rax, qword ptr [rbp - 0x60]
    rax = v3143;

    // 0x1812b3b80: mov rdx, r9
    rdx = v5290;

    // 0x1812b3b86: add rcx, rdx
    rcx = t128;

    // 0x1812b3b89: imul rcx, qword ptr [rbp - 0x20]
    rcx = t129;

    // 0x1812b3b8e: add rsi, rcx
    rsi = t130;

    // 0x1812b3b91: mov r10, qword ptr [rbp - 0x68]
    r10 = v3478;

    // 0x1812b3b95: sub r10, rsi
    r10 = t131;

    // 0x1812b3ba2: add rsi, r10
    rsi = t132;

    // 0x1812b3ba5: imul rsi, qword ptr [rbp - 0x40]
    rsi = v5334;

    // 0x1812b3baa: sub rdi, rax
    rdi = t133;

    // 0x1812b3bad: sub rdi, rcx
    rdi = t134;

    // 0x1812b3bb0: sub rdi, rsi
    rdi = t135;

    // 0x1812b3bb3: add rdi, r9
    rdi = t136;

    // 0x1812b3bb6: mov r12, qword ptr [rbp - 0x90]
    r12 = v4312;

    // 0x1812b3bbd: add rdx, r12
    rdx = v5294;

    // 0x1812b3bc0: sub rdx, rcx
    rdx = t137;

    // 0x1812b3bc3: add rcx, rax
    rcx = t138;

    // 0x1812b3bc6: sub rdx, rsi
    rdx = t139;

    // 0x1812b3bc9: add rcx, rsi
    rcx = t140;

    // 0x1812b3bcc: mov rax, rdi
    rax = v5370;

    // 0x1812b3bcf: imul rax, qword ptr [rbp - 0x38]
    rax = t141;

    // 0x1812b3bd4: sub rdx, rax
    rdx = t142;

    // 0x1812b3bd7: sub rdi, rax
    rdi = t143;

    // 0x1812b3bda: add rcx, rax
    rcx = t144;

    // 0x1812b3bdd: mov rax, qword ptr [rbp - 0x48]
    rax = v4634;

    // 0x1812b3be1: or rax, qword ptr [rbp - 0x58]
    rax = v4516;

    // 0x1812b3be9: imul rdx, rax
    rdx = v5426;

    // 0x1812b3bed: sub rdi, rdx
    rdi = t145;

    // 0x1812b3bf0: add rcx, rdx
    rcx = t146;

    // 0x1812b3bfd: add r11, rcx
    r11 = t147;

    // 0x1812b3c00: or r8, qword ptr [rbp - 0x50]
    r8 = v4986;

    // 0x1812b3c0c: add r11, rdi
    r11 = v5492;

    // 0x1812b3c14: mov r8, qword ptr [rbp - 0x28]
    r8 = v3267;

    // 0x1812b3c18: mov ecx, r8d
    rcx = t148;

    // 0x1812b3c1b: and ecx, eax
    rcx = t149;

    // 0x1812b3c1d: add ecx, ecx
    rcx = t150;

    // 0x1812b3c1f: lea esi, [r8 + rax]
    rsi = t151;

    // 0x1812b3c28: and esi, ebx
    rsi = t152;

    // 0x1812b3c2a: neg ecx
    rcx = t153;

    // 0x1812b3c2c: lea r9d, [r8 + rcx]
    r9 = t154;

    // 0x1812b3c30: add r9d, 0x2fc5d5
    r9 = t155;

    // 0x1812b3c37: and r9d, ebx
    r9 = t156;

    // 0x1812b3c3a: mov r14, r8
    r14 = v5532;

    // 0x1812b3c3d: shr r14, 0x19
    r14 = t157;

    // 0x1812b3c41: mov rdi, r8
    rdi = v5532;

    // 0x1812b3c44: shr rdi, 0x18
    rdi = t158;

    // 0x1812b3c48: and edi, 0x4ddf56
    rdi = t159;

    // 0x1812b3c53: setb r15b
    r15 = t160;

    // 0x1812b3c5d: seta r10b
    r10 = t161;

    // 0x1812b3c61: add r14d, r15d
    r14 = t162;

    // 0x1812b3c6a: lea esi, [r14 + r13]
    rsi = t163;

    // 0x1812b3c6e: mov ecx, esi
    rcx = t163;

    // 0x1812b3c70: and ecx, ebx
    rcx = t164;

    // 0x1812b3c72: sub esi, edi
    rsi = t165;

    // 0x1812b3c74: sub esi, r10d
    rsi = t166;

    // 0x1812b3c77: mov edx, esi
    rdx = t166;

    // 0x1812b3c79: and edx, ebx
    rdx = t167;

    // 0x1812b3c7b: shl rsi, 0x19
    rsi = t168;

    // 0x1812b3c7f: or rsi, r9
    rsi = t169;

    // 0x1812b3c82: mov r9, r8
    r9 = v5532;

    // 0x1812b3c85: shr r9, 0x32
    r9 = t170;

    // 0x1812b3c89: shr r8, 0x31
    r8 = t171;

    // 0x1812b3c8d: and r8d, 0x15fd
    r8 = t172;

    // 0x1812b3c99: setb al
    rax = t173;

    // 0x1812b3ca5: sete bl
    rbx = t174;

    // 0x1812b3ca8: and ebx, r15d
    rbx = t175;

    // 0x1812b3cab: or ebx, eax
    rbx = t176;

    // 0x1812b3cb1: mov r14, qword ptr [rbp - 0xa0]
    r14 = v2673;

    // 0x1812b3cb8: mov rcx, qword ptr [rbp - 0x10]
    rcx = v5244;

    // 0x1812b3cc3: seta al
    rax = t177;

    // 0x1812b3cc8: or edi, r10d
    rdi = t178;

    // 0x1812b3ccb: sete cl
    rcx = t179;

    // 0x1812b3cce: and ecx, r10d
    rcx = t180;

    // 0x1812b3cd1: or ecx, eax
    rcx = t181;

    // 0x1812b3cd3: add ecx, r8d
    rcx = t182;

    // 0x1812b3cd6: add ebx, r9d
    rbx = t183;

    // 0x1812b3cd9: sub ebx, ecx
    rbx = t184;

    // 0x1812b3ce5: and rax, rsi
    rax = t185;

    // 0x1812b3ce8: add ebx, 0xafe
    rbx = t186;

    // 0x1812b3cee: shl rbx, 0x32
    rbx = t187;

    // 0x1812b3cf2: or rax, rbx
    rax = t188;

    // 0x1812b3cf5: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v3293;

    // 0x1812b3cfc: sub rdi, rax
    rdi = t189;

    // 0x1812b3cff: mov rcx, rdi
    rcx = v5932;

    // 0x1812b3d02: mov r8, qword ptr [rbp - 0x20]
    r8 = v3150;

    // 0x1812b3d06: imul rcx, r8
    rcx = t190;

    // 0x1812b3d0a: add rax, rcx
    rax = t191;

    // 0x1812b3d0d: mov rdx, r12
    rdx = v5378;

    // 0x1812b3d10: sub rdx, rax
    rdx = t192;

    // 0x1812b3d13: mov rbx, qword ptr [rbp - 0x40]
    rbx = v4148;

    // 0x1812b3d17: imul rdx, rbx
    rdx = v5958;

    // 0x1812b3d1b: add rcx, rdx
    rcx = t193;

    // 0x1812b3d1e: mov rsi, rdx
    rsi = v5968;

    // 0x1812b3d21: sub rdi, rcx
    rdi = t194;

    // 0x1812b3d2e: mov r10, qword ptr [rbp - 0x88]
    r10 = v2796;

    // 0x1812b3d38: mov r9, qword ptr [rbp - 0x60]
    r9 = v3143;

    // 0x1812b3d3c: mov rdx, r9
    rdx = v6001;

    // 0x1812b3d3f: sub rdx, rax
    rdx = t195;

    // 0x1812b3d42: add rdx, rcx
    rdx = t196;

    // 0x1812b3d45: add rax, rsi
    rax = t197;

    // 0x1812b3d48: sub rdx, rsi
    rdx = t198;

    // 0x1812b3d4b: mov rcx, rdi
    rcx = v5982;

    // 0x1812b3d4e: mov r11, qword ptr [rbp - 0x38]
    r11 = v4194;

    // 0x1812b3d52: imul rcx, r11
    rcx = t199;

    // 0x1812b3d56: sub rdx, rcx
    rdx = t200;

    // 0x1812b3d63: add rsi, rdx
    rsi = t201;

    // 0x1812b3d66: add rax, rcx
    rax = t202;

    // 0x1812b3d69: mov rdx, rdi
    rdx = v5982;

    // 0x1812b3d6c: sub rdx, rcx
    rdx = t203;

    // 0x1812b3d6f: mov r12, qword ptr [rbp - 0x18]
    r12 = v5452;

    // 0x1812b3d73: imul rsi, r12
    rsi = v6055;

    // 0x1812b3d77: add rax, rsi
    rax = t204;

    // 0x1812b3d7a: sub rdx, rsi
    rdx = t205;

    // 0x1812b3d7d: mov r13, qword ptr [rbp - 0x80]
    r13 = v5500;

    // 0x1812b3d85: add rdx, rax
    rdx = v6087;

    // 0x1812b3da6: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v2794;

    // 0x1812b3dad: mov rax, r9
    rax = v6001;

    // 0x1812b3db0: sub rdi, r9
    rdi = t206;

    // 0x1812b3db3: mov r9, qword ptr [rbp - 0x68]
    r9 = v3478;

    // 0x1812b3db7: sub rdi, r9
    rdi = t207;

    // 0x1812b3dbd: mov r15, qword ptr [rbp - 0x30]
    r15 = v3349;

    // 0x1812b3dc4: mov r10, qword ptr [rbp - 0xc0]
    r10 = v3306;

    // 0x1812b3dcb: sub r10, rcx
    r10 = v6181;

    // 0x1812b3dce: mov rsi, r8
    rsi = v5942;

    // 0x1812b3dd1: imul rsi, r10
    rsi = t208;

    // 0x1812b3dd5: add rcx, rsi
    rcx = v6193;

    // 0x1812b3dd8: sub rax, rcx
    rax = t209;

    // 0x1812b3ddb: add rdx, rax
    rdx = t210;

    // 0x1812b3dde: imul rdx, rbx
    rdx = v6213;

    // 0x1812b3de2: add rsi, rdx
    rsi = t211;

    // 0x1812b3de5: sub r10, rsi
    r10 = t212;

    // 0x1812b3de8: mov rsi, r15
    rsi = v6177;

    // 0x1812b3deb: sub rsi, rcx
    rsi = t213;

    // 0x1812b3dee: lea rax, [rcx + rdx]
    rax = t214;

    // 0x1812b3df2: sub rsi, rdx
    rsi = t215;

    // 0x1812b3df5: mov rcx, r10
    rcx = v6233;

    // 0x1812b3df8: imul rcx, r11
    rcx = t216;

    // 0x1812b3dfc: add rax, rcx
    rax = t217;

    // 0x1812b3dff: sub rsi, rcx
    rsi = t218;

    // 0x1812b3e02: sub r10, rcx
    r10 = t219;

    // 0x1812b3e05: imul rsi, r12
    rsi = v6275;

    // 0x1812b3e09: add rax, rsi
    rax = t220;

    // 0x1812b3e0c: sub r10, rsi
    r10 = t221;

    // 0x1812b3e13: add r10, rax
    r10 = v6295;

    // 0x1812b3e27: mov rax, r8
    rax = v5942;

    // 0x1812b3e2a: imul rdx, r8
    rdx = t222;

    // 0x1812b3e2e: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v3321;

    // 0x1812b3e35: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v3362;

    // 0x1812b3e3c: sub rsi, rcx
    rsi = v6342;

    // 0x1812b3e3f: imul rax, rsi
    rax = t223;

    // 0x1812b3e43: mov r8, qword ptr [rbp - 0xc8]
    r8 = v3347;

    // 0x1812b3e4a: sub r8, rcx
    r8 = v6358;

    // 0x1812b3e4d: add rcx, rax
    rcx = v6354;

    // 0x1812b3e50: sub r8, rax
    r8 = t224;

    // 0x1812b3e53: sub rsi, rax
    rsi = t225;

    // 0x1812b3e56: mov rax, r8
    rax = v6376;

    // 0x1812b3e59: imul rax, rbx
    rax = v6392;

    // 0x1812b3e5d: mov r10, rbx
    r10 = v5966;

    // 0x1812b3e60: add rcx, rax
    rcx = t226;

    // 0x1812b3e63: sub rsi, rax
    rsi = t227;

    // 0x1812b3e66: sub r8, rax
    r8 = t228;

    // 0x1812b3e69: mov rax, rsi
    rax = v6408;

    // 0x1812b3e6c: imul rax, r11
    rax = t229;

    // 0x1812b3e70: sub r8, rax
    r8 = t230;

    // 0x1812b3e73: imul r8, r12
    r8 = v6430;

    // 0x1812b3e77: add rcx, rax
    rcx = t231;

    // 0x1812b3e7a: sub rsi, rax
    rsi = t232;

    // 0x1812b3e7d: add rcx, r8
    rcx = t233;

    // 0x1812b3e80: sub rsi, r8
    rsi = t234;

    // 0x1812b3e87: add rsi, rcx
    rsi = v6458;

    // 0x1812b3e97: mov rsi, qword ptr [rbp - 0x70]
    rsi = v2838;

    // 0x1812b3e9e: mov r8b, byte ptr [rbp - 2]
    r8 = t235;

    // 0x1812b3ea2: or r8b, sil
    r8 = t235;

    // 0x1812b3ea5: and r8b, al
    r8 = t236;

    // 0x1812b3ea8: mov eax, r8d
    rax = t237;

    // 0x1812b3eae: or rcx, rsi
    rcx = v6501;

    // 0x1812b3eb1: mov rbx, qword ptr [rbp - 0x58]
    rbx = v4516;

    // 0x1812b3eb5: or rcx, rbx
    rcx = v6543;

    // 0x1812b3eb8: or rcx, r11
    rcx = t238;

    // 0x1812b3ebb: mov r8, r11
    r8 = v6039;

    // 0x1812b3ebe: or rcx, r13
    rcx = v6552;

    // 0x1812b3ec1: or r13, rbx
    r13 = v6543;

    // 0x1812b3ec4: movzx eax, al
    rax = t239;

    // 0x1812b3ec7: or r13, rax
    r13 = t240;

    // 0x1812b3eca: mov r11, qword ptr [rbp - 0x48]
    r11 = v4634;

    // 0x1812b3ece: or r13, r11
    r13 = v6579;

    // 0x1812b3edb: imul rax, r13
    rax = t241;

    // 0x1812b3ee9: add rsi, rax
    rsi = t242;

    // 0x1812b3eec: imul rsi, qword ptr [rbp - 0xe0]
    rsi = t243;

    // 0x1812b3f05: add rax, rdi
    rax = t244;

    // 0x1812b3f08: or rcx, r11
    rcx = v6561;

    // 0x1812b3f0b: imul rcx, rax
    rcx = t245;

    // 0x1812b3f1c: add rax, rcx
    rax = t246;

    // 0x1812b3f30: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v3810;

    // 0x1812b3f37: sub rax, rcx
    rax = t247;

    // 0x1812b3f3a: add rcx, qword ptr [rbp - 0x78]
    rcx = t248;

    // 0x1812b3f3e: mov rsi, rcx
    rsi = v6688;

    // 0x1812b3f4b: add rcx, rsi
    rcx = t249;

    // 0x1812b3f4e: mov r9, qword ptr [rbp - 0x50]
    r9 = v4986;

    // 0x1812b3f56: add rcx, rax
    rcx = v6700;

    // 0x1812b3f6a: add rax, rdx
    rax = t250;

    // 0x1812b3f6d: imul rax, r10
    rax = v6735;

    // 0x1812b3f71: sub rdx, rax
    rdx = t251;

    // 0x1812b3f7e: add rcx, rdx
    rcx = t252;

    // 0x1812b3f81: imul rcx, r8
    rcx = t253;

    // 0x1812b3f85: sub rdx, rcx
    rdx = t254;

    // 0x1812b3f92: add rsi, rdx
    rsi = t255;

    // 0x1812b3f95: imul rsi, rbx
    rsi = v6779;

    // 0x1812b3f99: sub rdx, rsi
    rdx = t256;

    // 0x1812b3fa6: add rdi, rdx
    rdi = t257;

    // 0x1812b3fad: sub rdx, rdi
    rdx = v6791;

    // 0x1812b3fba: add r8, rdx
    r8 = t258;

    // 0x1812b3fc1: sub rdx, r8
    rdx = v6813;

    // 0x1812b3fce: add r9, rdx
    r9 = t259;

    // 0x1812b3fd9: add rax, qword ptr [rbp - 0xe8]
    rax = t260;

    // 0x1812b3fe0: add rax, rcx
    rax = t261;

    // 0x1812b3fe3: add rax, rsi
    rax = t262;

    // 0x1812b3fe6: add rax, rdi
    rax = v6873;

    // 0x1812b3fe9: add rax, r8
    rax = v6881;

    // 0x1812b3fec: add rax, r9
    rax = v6889;

    // 0x1812b3ff9: add rcx, rax
    rcx = t263;

    // 0x1812b3ffc: add rcx, qword ptr [rbp - 0x10]
    rcx = t264;

    // 0x1812b4000: mov r12, r14
    r12 = v5810;

    // 0x1812b400a: pop rbp
    rbp = v2057;

    // 0x1803bd063: mov rsp, r12
    rsp = v6923;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v5522;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6109;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6315;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v6478;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v6611;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v2058;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v6657;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v2411;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x18000299f: mov rdi, r9
    rdi = v6979;

    // 0x1800029a2: mov rsi, rdx
    rsi = v6967;

    // 0x1800029a5: mov rbx, rcx
    rbx = v6965;

    // 0x1800029c6: mov r11, r8
    r11 = v6957;

    // 0x1800029c9: imul r11, r10
    r11 = t265;

    // 0x1800029cd: mov rax, r11
    rax = v7111;

    // 0x1800029d0: shr rax, 0x20
    rax = t266;

    // 0x1800029d4: mov rcx, r11
    rcx = v7111;

    // 0x1800029d7: shr rcx, 0x3c
    rcx = t267;

    // 0x1800029db: shr rax, cl
    rax = t268;

    // 0x1800029de: xor rax, r11
    rax = t269;

    // 0x1800029e1: imul rax, r10
    rax = t270;

    // 0x1800029e5: xor rax, r8
    rax = t271;

    // 0x1800029f2: imul rcx, rax
    rcx = t272;

    // 0x180002a00: xor r10, rcx
    r10 = t273;

    // 0x180002a0c: imul rax, rdx
    rax = t274;

    // 0x180002a10: xor rax, r9
    rax = t275;

    // 0x180002a17: mov rcx, rbx
    rcx = v7101;

    // 0x180002a1a: mov rdx, rdi
    rdx = v7097;

    // 0x180002a1d: mov r8, rsi
    r8 = v7099;

    // 0x180291f30: mov rax, rcx
    rax = v7215;

    // 0x180002afa: pop rbx
    rbx = v6985;

    // 0x180002afb: pop rdi
    rdi = v6951;

    // 0x180002afc: pop rsi
    rsi = v6993;

    // 0x180002afd: pop r14
    r14 = v6977;

    // 0x180002aff: pop r15
    r15 = v6973;

    // 0x180390143: pop rax
    rax = v7233;

    // 0x18039025e: pop rbx
    rbx = v7273;

    // 0x18039025f: pop rax
    rax = v7353;

    // 0x1803901b4: pop rax
    rax = v7480;

    // 0x180ed04ec: mov rax, qword ptr [r12]
    rax = v7907;

    // 0x180f97566: mov rbp, rsp
    rbp = v8000;

    // 0x180f97570: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v7628;

    // 0x180f97578: mov r13, qword ptr [r12 + 0x198]
    r13 = v7961;

    // 0x180f975a3: mov r10, rcx
    r10 = v8057;

    // 0x180f975ad: mov rsi, rdx
    rsi = v8022;

    // 0x180f97620: mov r8, qword ptr [r12]
    r8 = v7940;

    // 0x180f97638: mov rdx, r10
    rdx = v8059;

    // 0x180f9763b: mov r8, qword ptr [r12 + 8]
    r8 = v7276;

    // 0x180f97647: mov r8, qword ptr [r12 + 0x38]
    r8 = v7219;

    // 0x180f97653: mov r8, qword ptr [r12 + 0x50]
    r8 = v7464;

    // 0x180f9765f: mov r8, qword ptr [r12 + 0x78]
    r8 = v7215;

    // 0x180f9766b: mov r8, qword ptr [r12 + 0x80]
    r8 = v7217;

    // 0x180f9767a: mov r8, qword ptr [r12 + 0xc8]
    r8 = v7249;

    // 0x180f97689: mov r8, qword ptr [r12 + 0xf8]
    r8 = v6987;

    // 0x180f97698: mov r8, qword ptr [r12 + 0x120]
    r8 = v7279;

    // 0x180f976a7: mov r8, qword ptr [r12 + 0x138]
    r8 = v6997;

    // 0x180f976b3: mov r8, qword ptr [r12 + 0x170]
    r8 = v7641;

    // 0x180f976c2: mov r8, qword ptr [r12 + 0x178]
    r8 = v7007;

    // 0x180f976dc: mov r10, rax
    r10 = v8361;

    // 0x180f976df: xor r10, r8
    r10 = v8363;

    // 0x180f976e6: mov rcx, r10
    rcx = v8374;

    // 0x180f976ed: mov rbx, r10
    rbx = v8374;

    // 0x180f97701: mov r14, rax
    r14 = v8361;

    // 0x180f97704: xor r14, r11
    r14 = v8403;

    // 0x180f9770b: mov rcx, r14
    rcx = v8414;

    // 0x180f97712: mov r15, r14
    r15 = v8414;

    // 0x180f97744: mov r11, rax
    r11 = v8361;

    // 0x180f97747: xor r11, r10
    r11 = v8481;

    // 0x180f9774e: mov rcx, r11
    rcx = v8492;

    // 0x180f97755: mov r14, r11
    r14 = v8492;

    // 0x180f97780: mov r14, rax
    r14 = v8361;

    // 0x180f97783: xor r14, r11
    r14 = v8548;

    // 0x180f9778a: mov rcx, r14
    rcx = v8559;

    // 0x180f97791: mov r15, r14
    r15 = v8559;

    // 0x180f977b9: mov r15, qword ptr [rbp - 0x10]
    r15 = v8130;

    // 0x180f977c7: mov rcx, rax
    rcx = v8361;

    // 0x180f977ce: mov r14, rcx
    r14 = v8650;

    // 0x180f977e6: mov rcx, rax
    rcx = v8361;

    // 0x180f977f0: mov rcx, rax
    rcx = v8361;

    // 0x180f977ff: sub r8, rax
    r8 = v8720;

    // 0x180f97802: mov r12, rax
    r12 = v8361;

    // 0x180f97821: mov r8, rax
    r8 = v8361;

    // 0x180f97856: imul rdi, rsi
    rdi = v8189;

    // 0x180f9789d: mov rsi, rdx
    rsi = v8908;

    // 0x180f978db: mov rax, r14
    rax = v8995;

    // 0x180f978eb: add rcx, r14
    rcx = v9044;

    // 0x180f97907: mov rsi, r12
    rsi = v8730;

    // 0x180f97916: mov rax, rbx
    rax = v9124;

    // 0x180f9791d: mov r10, rax
    r10 = v9133;

    // 0x180f97920: sub r10, rbx
    r10 = v9140;

    // 0x180f97923: sub r10, rbx
    r10 = v9142;

    // 0x180f97926: mov r12, qword ptr [rbp - 0x28]
    r12 = v8685;

    // 0x180f9793b: mov rcx, rdx
    rcx = v9169;

    // 0x180f9793e: sub rcx, r12
    rcx = v9176;

    // 0x180f97941: sub rcx, r12
    rcx = v9178;

    // 0x180f97948: sub rax, rbx
    rax = v9133;

    // 0x180f9794b: mov rsi, rax
    rsi = v9211;

    // 0x180f97952: mov r8, rcx
    r8 = v9186;

    // 0x180f97959: add r8, r10
    r8 = v9150;

    // 0x180f9797e: sub rdx, r12
    rdx = v9169;

    // 0x180f97981: mov r9, qword ptr [rbp - 0x70]
    r9 = v8650;

    // 0x180f97990: mov rsi, rdx
    rsi = v9280;

    // 0x180f97997: add rdx, rax
    rdx = v9211;

    // 0x180f979ae: add rdx, r11
    rdx = v9328;

    // 0x180f979b1: add rdx, rcx
    rdx = v9297;

    // 0x180f979b4: add rax, rsi
    rax = v9306;

    // 0x180f979b7: add rax, rdx
    rax = v9357;

    // 0x180f979ba: mov rcx, qword ptr [rbp - 0x78]
    rcx = v8730;

    // 0x180f979c8: sub rax, rcx
    rax = v9373;

    // 0x180f979cb: mov rsi, rcx
    rsi = v9390;

    // 0x180f979d2: sub rax, rcx
    rax = v9397;

    // 0x180f979e3: mov rcx, qword ptr [rbp - 0x28]
    rcx = v8685;

    // 0x180f97a55: or rax, r13
    rax = v9266;

    // 0x180f97a70: mov r8, rax
    r8 = v9641;

    // 0x180f97a73: xor r8, rsi
    r8 = v9673;

    // 0x180f97a7a: mov rcx, r8
    rcx = v9684;

    // 0x180f97a81: mov rdi, r8
    rdi = v9684;

    // 0x180f97a9f: mov r8, rax
    r8 = v9641;

    // 0x180f97aa2: xor r8, rsi
    r8 = v9731;

    // 0x180f97aa9: mov rcx, r8
    rcx = v9742;

    // 0x180f97ab0: mov rdx, r8
    rdx = v9742;

    // 0x180f97adb: mov r8, rax
    r8 = v9641;

    // 0x180f97ade: xor r8, rdi
    r8 = v9798;

    // 0x180f97ae5: mov rcx, r8
    rcx = v9809;

    // 0x180f97aec: mov r9, r8
    r9 = v9809;

    // 0x180f97b17: xor rax, r8
    rax = v9865;

    // 0x180f97b1e: mov rcx, rax
    rcx = v9874;

    // 0x180f97b25: mov r9, rax
    r9 = v9874;

    // 0x180f97b69: mov rcx, qword ptr [rbp - 0x60]
    rcx = v9020;

    // 0x180f97b6d: sub r15, rcx
    r15 = v9010;

    // 0x180f97b77: add rcx, qword ptr [rbp - 0x30]
    rcx = v8961;

    // 0x180f97b7b: mov rdi, qword ptr [rbp - 0x48]
    rdi = v8216;

    // 0x180f97b83: add rcx, r15
    rcx = v10017;

    // 0x180f97b98: mov r12, qword ptr [rbp - 0x38]
    r12 = v8348;

    // 0x180f97b9c: lea r15d, [r12 + 0x30]
    r15 = t276;

    // 0x180f97ba6: and r15d, ebx
    r15 = t277;

    // 0x180f97ba9: mov rax, r12
    rax = v10054;

    // 0x180f97bac: shr rax, 0x1c
    rax = t278;

    // 0x180f97bb6: setb dl
    rdx = t279;

    // 0x180f97bb9: lea esi, [rdx + rax]
    rsi = t280;

    // 0x180f97bbc: mov rcx, rsi
    rcx = v10096;

    // 0x180f97bbf: shl rcx, 0x1c
    rcx = t281;

    // 0x180f97bc3: or r15, rcx
    r15 = t282;

    // 0x180f97bc6: mov rcx, r12
    rcx = v10054;

    // 0x180f97bc9: shr rcx, 0x38
    rcx = t283;

    // 0x180f97bd3: sete sil
    rsi = t284;

    // 0x180f97bd7: and dl, sil
    rdx = t285;

    // 0x180f97bda: add dl, cl
    rdx = t286;

    // 0x180f97bdc: movzx edx, dl
    rdx = t287;

    // 0x180f97bdf: shl rdx, 0x38
    rdx = t288;

    // 0x180f97bed: and r15, r14
    r15 = t289;

    // 0x180f97bf0: or r15, rdx
    r15 = t290;

    // 0x180f97bf3: mov dl, byte ptr [rbp - 0x68]
    rdx = t291;

    // 0x180f97bf6: or dl, dil
    rdx = t291;

    // 0x180f97c00: mov r9, r8
    r9 = v10183;

    // 0x180f97c03: sub r9, r15
    r9 = t292;

    // 0x180f97c0a: imul r9, r13
    r9 = v10187;

    // 0x180f97c0e: lea edi, [r12 + 0x38]
    rdi = t293;

    // 0x180f97c13: and edi, ebx
    rdi = t294;

    // 0x180f97c1a: setb dl
    rdx = t295;

    // 0x180f97c1d: lea esi, [rdx + rax]
    rsi = t296;

    // 0x180f97c20: mov r10, rsi
    r10 = v10230;

    // 0x180f97c23: shl r10, 0x1c
    r10 = t297;

    // 0x180f97c27: or rdi, r10
    rdi = t298;

    // 0x180f97c30: sete sil
    rsi = t299;

    // 0x180f97c34: and dl, sil
    rdx = t300;

    // 0x180f97c37: add dl, cl
    rdx = t301;

    // 0x180f97c39: movzx edx, dl
    rdx = t302;

    // 0x180f97c3c: shl rdx, 0x38
    rdx = t303;

    // 0x180f97c40: and rdi, r14
    rdi = t304;

    // 0x180f97c43: or rdi, rdx
    rdi = t305;

    // 0x180f97c46: lea esi, [r12 + 0x40]
    rsi = t306;

    // 0x180f97c4b: mov r10, r8
    r10 = v10183;

    // 0x180f97c4e: sub r10, rdi
    r10 = t307;

    // 0x180f97c51: imul r10, r13
    r10 = v10302;

    // 0x180f97c55: and esi, ebx
    rsi = t308;

    // 0x180f97c5c: setb dl
    rdx = t309;

    // 0x180f97c5f: add eax, edx
    rax = t310;

    // 0x180f97c61: mov r11, rax
    r11 = v10340;

    // 0x180f97c64: shl r11, 0x1c
    r11 = t311;

    // 0x180f97c68: or rsi, r11
    rsi = t312;

    // 0x180f97c70: sete al
    rax = t313;

    // 0x180f97c73: and dl, al
    rdx = t314;

    // 0x180f97c75: add dl, cl
    rdx = t315;

    // 0x180f97c77: movzx eax, dl
    rax = t316;

    // 0x180f97c7a: shl rax, 0x38
    rax = t317;

    // 0x180f97c7e: and rsi, r14
    rsi = t318;

    // 0x180f97c81: or rsi, rax
    rsi = t319;

    // 0x180f97c84: sub r8, rsi
    r8 = t320;

    // 0x180f97c87: imul r8, r13
    r8 = v10413;

    // 0x180f97c95: mov r11, qword ptr [rbp - 0x30]
    r11 = v10041;

    // 0x180f97c99: mov rdx, r11
    rdx = v10427;

    // 0x180f97c9c: xor rdx, rax
    rdx = v10425;

    // 0x180f97ca3: mov rcx, rdx
    rcx = v10438;

    // 0x180f97caa: mov r13, rdx
    r13 = v10438;

    // 0x180f97cc1: mov r14, r11
    r14 = v10427;

    // 0x180f97cc4: mov rbx, r11
    rbx = v10427;

    // 0x180f97cc7: xor r14, rdx
    r14 = v10474;

    // 0x180f97cce: mov rcx, r14
    rcx = v10487;

    // 0x180f97cd5: mov r11, r14
    r11 = v10487;

    // 0x180f97cf7: mov r14, rbx
    r14 = v10478;

    // 0x180f97cfa: xor r14, rax
    r14 = v10538;

    // 0x180f97d01: mov rcx, r14
    rcx = v10549;

    // 0x180f97d08: mov r12, r14
    r12 = v10549;

    // 0x180f97d40: mov r14, rbx
    r14 = v10478;

    // 0x180f97d43: xor r14, rax
    r14 = v10615;

    // 0x180f97d4a: mov rcx, r14
    rcx = v10626;

    // 0x180f97d51: mov r12, r14
    r12 = v10626;

    // 0x180f97d77: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v8257;

    // 0x180f97d8f: mov r11, rbx
    r11 = v10478;

    // 0x180f97d92: xor r11, r9
    r11 = v10711;

    // 0x180f97d99: mov rcx, r11
    rcx = v10722;

    // 0x180f97da0: mov r14, r11
    r14 = v10722;

    // 0x180f97daa: mov rcx, qword ptr [rbp - 0x40]
    rcx = v8322;

    // 0x180f97dcf: mov r14, rdi
    r14 = v10799;

    // 0x180f97ddc: mov r11, qword ptr [rbp - 0x90]
    r11 = v8296;

    // 0x180f97de3: mov r10, r11
    r10 = v10805;

    // 0x180f97de6: xor r10, r9
    r10 = t321;

    // 0x180f97de9: imul r10, r9
    r10 = t322;

    // 0x180f97ded: mov rcx, r10
    rcx = v10816;

    // 0x180f97df0: shr rcx, 0x3c
    rcx = t323;

    // 0x180f97df4: mov rdi, r10
    rdi = v10816;

    // 0x180f97df7: shr rdi, 0x20
    rdi = t324;

    // 0x180f97dfb: shr rdi, cl
    rdi = t325;

    // 0x180f97e0a: xor rdi, r10
    rdi = t326;

    // 0x180f97e0d: imul rdi, r9
    rdi = t327;

    // 0x180f97e1b: mov r9, r11
    r9 = v10805;

    // 0x180f97e1e: xor r9, rax
    r9 = t328;

    // 0x180f97e21: imul r9, rax
    r9 = t329;

    // 0x180f97e25: mov rcx, r9
    rcx = v10904;

    // 0x180f97e28: shr rcx, 0x3c
    rcx = t330;

    // 0x180f97e2c: mov rsi, r9
    rsi = v10904;

    // 0x180f97e2f: shr rsi, 0x20
    rsi = t331;

    // 0x180f97e33: shr rsi, cl
    rsi = t332;

    // 0x180f97e36: xor rsi, r9
    rsi = t333;

    // 0x180f97e39: imul rsi, rax
    rsi = t334;

    // 0x180f97e3d: xor rdi, rsi
    rdi = t335;

    // 0x180f97e4a: mov r9, r11
    r9 = v10805;

    // 0x180f97e4d: xor r9, rax
    r9 = t336;

    // 0x180f97e50: imul r9, rax
    r9 = t337;

    // 0x180f97e54: mov rcx, r9
    rcx = v10962;

    // 0x180f97e57: shr rcx, 0x3c
    rcx = t338;

    // 0x180f97e5b: mov r10, r9
    r10 = v10962;

    // 0x180f97e5e: shr r10, 0x20
    r10 = t339;

    // 0x180f97e62: shr r10, cl
    r10 = t340;

    // 0x180f97e6f: xor rcx, rdi
    rcx = t341;

    // 0x180f97e72: xor r10, r9
    r10 = t342;

    // 0x180f97e75: imul r10, rax
    r10 = t343;

    // 0x180f97e79: xor r10, rsi
    r10 = t344;

    // 0x180f97e86: xor rax, r10
    rax = t345;

    // 0x180f97e8d: mov r10, qword ptr [rbp - 0x20]
    r10 = v8946;

    // 0x180f97e94: mov r8, qword ptr [rbp - 0x88]
    r8 = v8024;

    // 0x180f97ea8: sub r9, rdx
    r9 = v11044;

    // 0x180f97eb7: or rax, rcx
    rax = t346;

    // 0x180f97eba: sete al
    rax = t347;

    // 0x180f97ec7: mov r12, r11
    r12 = v10805;

    // 0x180f97eca: xor r11, rdi
    r11 = t348;

    // 0x180f97ecd: imul r11, rdi
    r11 = t349;

    // 0x180f97ed1: mov rcx, r11
    rcx = v11091;

    // 0x180f97ed4: shr rcx, 0x3c
    rcx = t350;

    // 0x180f97ed8: mov r14, r11
    r14 = v11091;

    // 0x180f97edb: shr r14, 0x20
    r14 = t351;

    // 0x180f97edf: shr r14, cl
    r14 = t352;

    // 0x180f97ee2: xor r14, r11
    r14 = t353;

    // 0x180f97ee5: imul r14, rdi
    r14 = t354;

    // 0x180f97ee9: and al, r10b
    rax = t355;

    // 0x180f97eec: xor r14, rsi
    r14 = t356;

    // 0x180f97efe: sete dil
    rdi = t357;

    // 0x180f97f0c: mov r14, r12
    r14 = v11082;

    // 0x180f97f0f: xor r14, r11
    r14 = t358;

    // 0x180f97f12: imul r14, r11
    r14 = t359;

    // 0x180f97f16: mov rcx, r14
    rcx = v11175;

    // 0x180f97f19: shr rcx, 0x3c
    rcx = t360;

    // 0x180f97f1d: mov r10, r14
    r10 = v11175;

    // 0x180f97f20: shr r10, 0x20
    r10 = t361;

    // 0x180f97f24: shr r10, cl
    r10 = t362;

    // 0x180f97f2c: mov r12, rdi
    r12 = v11206;

    // 0x180f97f33: xor r10, r14
    r10 = t363;

    // 0x180f97f36: imul r10, r11
    r10 = t364;

    // 0x180f97f3a: xor r10, rsi
    r10 = t365;

    // 0x180f97f41: add r9, rdx
    r9 = v11027;

    // 0x180f97f44: mov rsi, r10
    rsi = v11237;

    // 0x180f97f47: sub rsi, r9
    rsi = v11263;

    // 0x180f97f54: mov rdi, qword ptr [rbp - 0x98]
    rdi = v8218;

    // 0x180f97f5b: mov r14, rdi
    r14 = v11275;

    // 0x180f97f5e: xor r14, r11
    r14 = t366;

    // 0x180f97f61: imul r14, r11
    r14 = t367;

    // 0x180f97f65: mov rcx, r14
    rcx = v11286;

    // 0x180f97f68: shr rcx, 0x3c
    rcx = t368;

    // 0x180f97f6c: mov rdx, r14
    rdx = v11286;

    // 0x180f97f6f: shr rdx, 0x20
    rdx = t369;

    // 0x180f97f73: shr rdx, cl
    rdx = t370;

    // 0x180f97f80: add rax, rsi
    rax = t371;

    // 0x180f97f83: xor rdx, r14
    rdx = t372;

    // 0x180f97f86: imul rdx, r11
    rdx = t373;

    // 0x180f97f94: mov r11, rdi
    r11 = v11275;

    // 0x180f97f97: xor r11, rsi
    r11 = t374;

    // 0x180f97f9a: imul r11, rsi
    r11 = t375;

    // 0x180f97f9e: mov rcx, r11
    rcx = v11347;

    // 0x180f97fa1: shr rcx, 0x3c
    rcx = t376;

    // 0x180f97fa5: mov r13, r11
    r13 = v11347;

    // 0x180f97fa8: shr r13, 0x20
    r13 = t377;

    // 0x180f97fac: shr r13, cl
    r13 = t378;

    // 0x180f97faf: xor r13, r11
    r13 = t379;

    // 0x180f97fb2: imul r13, rsi
    r13 = t380;

    // 0x180f97fb6: xor rdx, r13
    rdx = t381;

    // 0x180f97fc3: mov r11, rdi
    r11 = v11275;

    // 0x180f97fc6: xor r11, rsi
    r11 = t382;

    // 0x180f97fc9: imul r11, rsi
    r11 = t383;

    // 0x180f97fcd: mov rcx, r11
    rcx = v11405;

    // 0x180f97fd0: shr rcx, 0x3c
    rcx = t384;

    // 0x180f97fd4: mov r14, r11
    r14 = v11405;

    // 0x180f97fd7: shr r14, 0x20
    r14 = t385;

    // 0x180f97fdb: shr r14, cl
    r14 = t386;

    // 0x180f97fe8: xor rcx, rdx
    rcx = t387;

    // 0x180f97feb: xor r14, r11
    r14 = t388;

    // 0x180f97fee: imul r14, rsi
    r14 = t389;

    // 0x180f97ff2: xor r14, r13
    r14 = t390;

    // 0x180f97fff: xor rdx, r14
    rdx = t391;

    // 0x180f98002: or rdx, rcx
    rdx = t392;

    // 0x180f9800f: mov r11, rdi
    r11 = v11275;

    // 0x180f98012: xor r11, rsi
    r11 = t393;

    // 0x180f98015: imul r11, rsi
    r11 = t394;

    // 0x180f98019: mov rcx, r11
    rcx = v11488;

    // 0x180f9801c: shr rcx, 0x3c
    rcx = t395;

    // 0x180f98020: mov r14, r11
    r14 = v11488;

    // 0x180f98023: shr r14, 0x20
    r14 = t396;

    // 0x180f98027: shr r14, cl
    r14 = t397;

    // 0x180f9802a: xor r14, r11
    r14 = t398;

    // 0x180f9802d: imul r14, rsi
    r14 = t399;

    // 0x180f98031: xor r14, r13
    r14 = t400;

    // 0x180f9803e: xor rcx, r14
    rcx = t401;

    // 0x180f98047: or rcx, rdx
    rcx = t402;

    // 0x180f9804a: sete sil
    rsi = t403;

    // 0x180f98058: mov r11, rdi
    r11 = v11275;

    // 0x180f9805b: xor r11, rdx
    r11 = t404;

    // 0x180f9805e: imul r11, rdx
    r11 = t405;

    // 0x180f98062: mov rcx, r11
    rcx = v11575;

    // 0x180f98065: shr rcx, 0x3c
    rcx = t406;

    // 0x180f98069: mov r12, r11
    r12 = v11575;

    // 0x180f9806c: shr r12, 0x20
    r12 = t407;

    // 0x180f98070: shr r12, cl
    r12 = t408;

    // 0x180f9807a: xor r12, r11
    r12 = t409;

    // 0x180f9807d: imul r12, rdx
    r12 = t410;

    // 0x180f98081: xor r12, r13
    r12 = t411;

    // 0x180f98084: add rax, r9
    rax = v11255;

    // 0x180f98087: mov rdx, r12
    rdx = v11633;

    // 0x180f9808a: sub rdx, rax
    rdx = v11648;

    // 0x180f98097: add rcx, rdx
    rcx = t412;

    // 0x180f9809e: add rcx, rax
    rcx = v11640;

    // 0x180f980a4: mov rdx, qword ptr [rbp - 0x48]
    rdx = v8216;

    // 0x180f980aa: mov rsi, qword ptr [rbp - 0x10]
    rsi = v8866;

    // 0x180f980bb: sub r9, rcx
    r9 = v11700;

    // 0x180f980c8: mov rax, rdi
    rax = v11719;

    // 0x180f980cf: or rax, r8
    rax = v11717;

    // 0x180f980d6: mov r14, r8
    r14 = v11717;

    // 0x180f980eb: sub rdx, rcx
    rdx = v11769;

    // 0x180f980ee: sub rdx, r9
    rdx = v11771;

    // 0x180f980f1: add rcx, qword ptr [rbp - 0xa8]
    rcx = v8197;

    // 0x180f980f8: add rcx, r9
    rcx = v11787;

    // 0x180f98110: mov r13, rcx
    r13 = v11813;

    // 0x180f9811a: add rax, rdx
    rax = v11805;

    // 0x180f98121: mov r10, rbx
    r10 = v10478;

    // 0x180f9812c: mov rax, rdx
    rax = v11853;

    // 0x180f9812f: or rax, rcx
    rax = v11855;

    // 0x180f98135: add rax, rdx
    rax = v11866;

    // 0x180f9813e: add rdx, rcx
    rdx = v11855;

    // 0x180f98163: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v8231;

    // 0x180f9816a: sub rax, rsi
    rax = t413;

    // 0x180f9816d: add rax, r11
    rax = v11949;

    // 0x180f98177: mov r11, rdx
    r11 = v11969;

    // 0x180f9817a: or r11, rcx
    r11 = v11855;

    // 0x180f9817d: add rcx, rdx
    rcx = v11855;

    // 0x180f9818d: lea r9, [rdx + r11]
    r9 = v11988;

    // 0x180f981a6: mov rcx, rsi
    rcx = v11947;

    // 0x180f981a9: sub r9, rsi
    r9 = t413;

    // 0x180f981ac: add r9, r14
    r9 = v12055;

    // 0x180f981af: sub r9, rax
    r9 = v12063;

    // 0x180f981b6: add r9, rax
    r9 = v11965;

    // 0x180f981b9: add rcx, r9
    rcx = v12053;

    // 0x180f981c3: add r9, rcx
    r9 = v12091;

    // 0x180f981c6: mov r8, qword ptr [rbp - 0xa0]
    r8 = v8257;

    // 0x180f981cd: sub r8, rbx
    r8 = v12119;

    // 0x180f981d0: mov rax, qword ptr [rbp - 0x40]
    rax = v10864;

    // 0x180f981dc: sub r15, r13
    r15 = v10167;

    // 0x180f981df: mov rbx, qword ptr [rbp - 0x38]
    rbx = v11054;

    // 0x180f981e7: add rax, r15
    rax = v12147;

    // 0x180f981ea: sub r8, rax
    r8 = v12121;

    // 0x180f981f7: mov rsi, qword ptr [rbp - 0x98]
    rsi = v8218;

    // 0x180f981fe: and rcx, rsi
    rcx = t414;

    // 0x180f98201: add rcx, rcx
    rcx = t415;

    // 0x180f9820e: add rax, rsi
    rax = t416;

    // 0x180f98211: mov r14, rax
    r14 = v12188;

    // 0x180f98214: sub rax, rcx
    rax = t417;

    // 0x180f98217: mov rdx, qword ptr [rbp - 0x18]
    rdx = v11206;

    // 0x180f9821b: or rdx, qword ptr [rbp - 0x20]
    rdx = v11604;

    // 0x180f9821f: mov r11, r8
    r11 = v12159;

    // 0x180f98226: mov rdi, rsi
    rdi = v12169;

    // 0x180f98233: and rdi, r10
    rdi = t418;

    // 0x180f98236: and r14, r10
    r14 = t419;

    // 0x180f98239: mov rcx, rsi
    rcx = v12169;

    // 0x180f9823c: shr rcx, 0x24
    rcx = t420;

    // 0x180f98240: shr rsi, 0x23
    rsi = t421;

    // 0x180f98244: and esi, 0x8a58f1d
    rsi = t422;

    // 0x180f9824d: adc ecx, 0
    rcx = t423;

    // 0x180f98250: and rax, r10
    rax = t424;

    // 0x180f98256: sbb ecx, esi
    rcx = t425;

    // 0x180f98258: add ecx, 0x452c78e
    rcx = t426;

    // 0x180f9825e: shl rcx, 0x24
    rcx = t427;

    // 0x180f98262: sub rax, r13
    rax = v12280;

    // 0x180f98265: add rax, rcx
    rax = t428;

    // 0x180f98268: sub rax, r15
    rax = v12328;

    // 0x180f9826b: add r15, r13
    r15 = v12135;

    // 0x180f9826e: sub rax, r11
    rax = v12336;

    // 0x180f98271: sub r8, r11
    r8 = v12159;

    // 0x180f98274: add r15, r11
    r15 = v12217;

    // 0x180f98277: mov rsi, qword ptr [rbp - 0x10]
    rsi = v11734;

    // 0x180f9827f: sub r8, rax
    r8 = v12360;

    // 0x180f98282: add r15, rax
    r15 = v12378;

    // 0x180f98285: mov r14, qword ptr [rbp - 0xb0]
    r14 = v11813;

    // 0x180f98290: add r15, r8
    r15 = v12400;

    // 0x180f98293: or rdx, rbx
    rdx = v12145;

    // 0x180f98296: or rdx, qword ptr [rbp - 0x40]
    rdx = v10864;

    // 0x180f982a4: mov rdi, qword ptr [rbp - 0x88]
    rdi = v8024;

    // 0x180f982ae: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v8270;

    // 0x180f982b5: sub rsi, rax
    rsi = t429;

    // 0x180f982c2: lea rcx, [rsi + r13]
    rcx = t430;

    // 0x180f982ca: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v9513;

    // 0x180f982d1: mov r8, qword ptr [rbp - 0xc0]
    r8 = v9494;

    // 0x180f982d8: add rcx, r8
    rcx = v12457;

    // 0x180f982e9: mov r8, qword ptr [rbp - 0x78]
    r8 = v9462;

    // 0x180f982f5: add r8, rcx
    r8 = v12475;

    // 0x180f982f8: mov r11, qword ptr [rbp - 0xb8]
    r11 = v9615;

    // 0x180f98303: add r11, qword ptr [rbp - 0x70]
    r11 = v9587;

    // 0x180f98307: sub r13, rdx
    r13 = v12447;

    // 0x180f9830a: mov rcx, r13
    rcx = v12532;

    // 0x180f98316: mov rcx, r11
    rcx = v12558;

    // 0x180f98319: add r13, rsi
    r13 = t431;

    // 0x180f9831c: add rdx, rax
    rdx = v12430;

    // 0x180f9831f: mov rax, r8
    rax = v12550;

    // 0x180f98322: mov r10, qword ptr [rbp - 0x60]
    r10 = v11717;

    // 0x180f9832a: sub rcx, rax
    rcx = v12566;

    // 0x180f9832d: sub r13, rax
    r13 = v12568;

    // 0x180f98330: add rdx, rax
    rdx = v12576;

    // 0x180f98333: mov r8, qword ptr [rbp - 0x58]
    r8 = v11719;

    // 0x180f9833b: sub r13, rcx
    r13 = v12600;

    // 0x180f9833e: add rdx, rcx
    rdx = v12608;

    // 0x180f98352: add r11, r13
    r11 = v12640;

    // 0x180f98355: mov rsi, rdi
    rsi = v12428;

    // 0x180f98360: mov rdi, qword ptr [rbp - 0x30]
    rdi = v10041;

    // 0x180f98367: mov rdx, qword ptr [rbp - 0x50]
    rdx = v8995;

    // 0x180f9836e: mov rax, qword ptr [rbp - 0xf8]
    rax = v8283;

    // 0x180f98375: mov rcx, rdi
    rcx = v12681;

    // 0x180f98382: sub rdx, rcx
    rdx = v12713;

    // 0x180f98389: add rdx, rcx
    rdx = v12709;

    // 0x180f9838c: add rax, rdx
    rax = v12697;

    // 0x180f98396: add rdx, rax
    rdx = v12741;

    // 0x180f98399: mov r10, rdx
    r10 = v12761;

    // 0x180f9839c: mov rax, qword ptr [rbp - 0x100]
    rax = v8309;

    // 0x180f983a3: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v8982;

    // 0x180f983aa: sub rcx, rax
    rcx = t432;

    // 0x180f983ad: mov rbx, qword ptr [rbp - 0x10]
    rbx = v11734;

    // 0x180f983b1: or rbx, r14
    rbx = v12398;

    // 0x180f983b8: add rbx, rax
    rbx = v12771;

    // 0x180f983c8: mov rdx, qword ptr [rbp - 0x108]
    rdx = v8335;

    // 0x180f983cf: sub rdx, rcx
    rdx = t433;

    // 0x180f983dc: add rax, rdx
    rax = t434;

    // 0x180f983e2: mov dl, byte ptr [rbp - 1]
    rdx = t435;

    // 0x180f983fb: or rdx, r14
    rdx = v12864;

    // 0x180f983fe: mov r8, r14
    r8 = v12398;

    // 0x180f98401: imul rdx, rax
    rdx = v12825;

    // 0x180f98412: add rax, rdx
    rax = t436;

    // 0x180f98415: mov r14, qword ptr [rbp - 0x90]
    r14 = v8296;

    // 0x180f9841c: mov edx, r14d
    rdx = t437;

    // 0x180f98424: and edx, edi
    rdx = t438;

    // 0x180f98426: lea ecx, [r14 + 8]
    rcx = t439;

    // 0x180f9842a: and ecx, edi
    rcx = t440;

    // 0x180f9842c: mov rsi, r14
    rsi = v12902;

    // 0x180f9842f: mov r13, r14
    r13 = v12902;

    // 0x180f98432: shr rsi, 0x1c
    rsi = t441;

    // 0x180f98436: mov r14d, esi
    r14 = t442;

    // 0x180f98439: and r14d, edi
    r14 = t443;

    // 0x180f9843e: adc esi, 0
    rsi = t444;

    // 0x180f98441: and edi, esi
    rdi = t445;

    // 0x180f98443: shl rsi, 0x1c
    rsi = t446;

    // 0x180f98447: or rcx, rsi
    rcx = t447;

    // 0x180f9844a: shr r13, 0x38
    r13 = t448;

    // 0x180f98451: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v7903;

    // 0x180f98458: mov r14, qword ptr [rbp - 0x48]
    r14 = v11832;

    // 0x180f9847c: adc r13b, 0
    r13 = t449;

    // 0x180f98487: mov r11, rdx
    r11 = v13004;

    // 0x180f98494: and rcx, rax
    rcx = t450;

    // 0x180f98497: movzx eax, r13b
    rax = t451;

    // 0x180f9849b: shl rax, 0x38
    rax = t452;

    // 0x180f9849f: or rcx, rax
    rcx = t453;

    // 0x180f984a2: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v8197;

    // 0x180f984a9: mov rax, rsi
    rax = v13122;

    // 0x180f984ac: sub rax, rcx
    rax = t454;

    // 0x180f984af: mov rdi, qword ptr [rbp - 0x68]
    rdi = v11237;

    // 0x180f984b3: add rdi, rax
    rdi = t455;

    // 0x180f984c0: add rdx, rdi
    rdx = t456;

    // 0x180f984c3: mov r9, qword ptr [rbp - 0x18]
    r9 = v11206;

    // 0x180f984cb: add rcx, rdx
    rcx = v13115;

    // 0x180f984ce: sub rax, rdx
    rax = v13126;

    // 0x180f984db: add rdx, r12
    rdx = t457;

    // 0x180f984de: add rdx, rax
    rdx = t458;

    // 0x180f984e1: mov r10, qword ptr [rbp - 0x20]
    r10 = v11604;

    // 0x180f984e9: add rcx, rdx
    rcx = v13160;

    // 0x180f984ec: sub rax, rdx
    rax = v13168;

    // 0x180f984f9: add rdx, rax
    rdx = t459;

    // 0x180f984fc: mov rbx, r8
    rbx = v12878;

    // 0x180f98503: add rdx, rcx
    rdx = v13200;

    // 0x180f9850d: mov r8, qword ptr [rbp - 0x110]
    r8 = v8244;

    // 0x180f98514: mov rcx, rsi
    rcx = v13122;

    // 0x180f98538: mov rcx, qword ptr [rbp - 0x38]
    rcx = v11054;

    // 0x180f9855f: add rcx, rdi
    rcx = v13306;

    // 0x180f98566: sub rdi, rcx
    rdi = v13302;

    // 0x180f98573: add rdx, rdi
    rdx = v13328;

    // 0x180f9857a: sub rdi, rdx
    rdi = v13320;

    // 0x180f98587: add rsi, rdi
    rsi = v13350;

    // 0x180f9858f: sub rdi, rsi
    rdi = v13342;

    // 0x180f98592: mov r9, rdi
    r9 = v13364;

    // 0x180f9859f: add rdi, r9
    rdi = v13374;

    // 0x180f985a6: add rax, r8
    rax = v13251;

    // 0x180f985a9: add rax, rcx
    rax = v13388;

    // 0x180f985ac: add rax, rdx
    rax = v13396;

    // 0x180f985af: add rax, rsi
    rax = v13404;

    // 0x180f985b2: add rax, rdi
    rax = v13412;

    // 0x180f985c5: mov r12, r11
    r12 = v13093;

    // 0x180f985cf: pop rbp
    rbp = v7007;

    // 0x1803f04b2: mov rsp, r12
    rsp = v13446;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v7276;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v12111;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v12404;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v12652;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = v7111;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v7285;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v7282;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v12769;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v7477;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v6987;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v12796;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v6997;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v12894;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v7007;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v7235;

    // 0x180185a9d: mov rsi, rdx
    rsi = v13490;

    // 0x180185aa0: mov rbx, rcx
    rbx = v13488;

    // 0x180185aad: mov rdx, rcx
    rdx = v13488;

    // 0x180185ab4: mov r15, rdx
    r15 = v13640;

    // 0x180185abb: mov rcx, rdx
    rcx = v13640;

    // 0x180185ac5: xor r15, rdx
    r15 = v13662;

    // 0x180185acc: xor r15, rbx
    r15 = v13676;

    // 0x180185ae7: mov rdi, qword ptr [rcx + rax]
    rdi = 0x0;

    // 0x180185b03: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x180185b1f: mov r14, qword ptr [rdx + rax]
    r14 = 0x0;

    // 0x180185b3b: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x180185b57: xor r8, rbx
    r8 = v13765;

    // 0x180185b5a: xor r8, rax
    r8 = v13767;

    // 0x180185b67: imul rax, r15
    rax = 0x0;

    // 0x180185b72: sub r9, rax
    r9 = v13787;

    // 0x180185b75: call r9
    rsp = 0x7fff001fef98;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t460;
    *(uint8_t*)0x7fff001fee4e = t461;
    *(uint8_t*)0x7fff001fee4d = t462;
    *(uint8_t*)0x7fff001fee4c = t463;
    *(uint8_t*)0x7fff001fee4b = t464;
    *(uint8_t*)0x7fff001fee4a = t465;
    *(uint8_t*)0x7fff001fee49 = t466;
    *(uint64_t*)0x7fff001fee48 = v2059;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint64_t*)0x7fff001fee50 = v2109;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t467;
    *(uint8_t*)0x7fff001fee7e = t468;
    *(uint8_t*)0x7fff001fee7d = t469;
    *(uint8_t*)0x7fff001fee7c = t470;
    *(uint8_t*)0x7fff001fee7b = t471;
    *(uint8_t*)0x7fff001fee7a = t472;
    *(uint8_t*)0x7fff001fee79 = t473;
    *(uint64_t*)0x7fff001fee78 = v2050;

    // 0x180390247: push rax
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t474;
    *(uint8_t*)0x7fff001fee26 = t475;
    *(uint8_t*)0x7fff001fee25 = t476;
    *(uint8_t*)0x7fff001fee24 = t477;
    *(uint8_t*)0x7fff001fee23 = t478;
    *(uint8_t*)0x7fff001fee22 = t479;
    *(uint8_t*)0x7fff001fee21 = t480;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint64_t*)0x7fff001fee90 = v2234;

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t481;
    *(uint8_t*)0x7fff001feebe = t482;
    *(uint8_t*)0x7fff001feebd = t483;
    *(uint8_t*)0x7fff001feebc = t484;
    *(uint8_t*)0x7fff001feebb = t485;
    *(uint8_t*)0x7fff001feeba = t486;
    *(uint8_t*)0x7fff001feeb9 = t487;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t488;
    *(uint8_t*)0x7fff001feec6 = t489;
    *(uint8_t*)0x7fff001feec5 = t490;
    *(uint8_t*)0x7fff001feec4 = t491;
    *(uint8_t*)0x7fff001feec3 = t492;
    *(uint8_t*)0x7fff001feec2 = t493;
    *(uint8_t*)0x7fff001feec1 = t494;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t495;
    *(uint8_t*)0x7fff001feee6 = t496;
    *(uint8_t*)0x7fff001feee5 = t497;
    *(uint8_t*)0x7fff001feee4 = t498;
    *(uint8_t*)0x7fff001feee3 = t499;
    *(uint8_t*)0x7fff001feee2 = t500;
    *(uint8_t*)0x7fff001feee1 = t501;
    *(uint64_t*)0x7fff001feee0 = v2055;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t502;
    *(uint8_t*)0x7fff001feefe = t503;
    *(uint8_t*)0x7fff001feefd = t504;
    *(uint8_t*)0x7fff001feefc = t505;
    *(uint8_t*)0x7fff001feefb = t506;
    *(uint8_t*)0x7fff001feefa = t507;
    *(uint8_t*)0x7fff001feef9 = t508;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t509;
    *(uint8_t*)0x7fff001fef0e = t510;
    *(uint8_t*)0x7fff001fef0d = t511;
    *(uint8_t*)0x7fff001fef0c = t512;
    *(uint8_t*)0x7fff001fef0b = t513;
    *(uint8_t*)0x7fff001fef0a = t514;
    *(uint8_t*)0x7fff001fef09 = t515;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t516;
    *(uint8_t*)0x7fff001fef36 = t517;
    *(uint8_t*)0x7fff001fef35 = t518;
    *(uint8_t*)0x7fff001fef34 = t519;
    *(uint8_t*)0x7fff001fef33 = t520;
    *(uint8_t*)0x7fff001fef32 = t521;
    *(uint8_t*)0x7fff001fef31 = t522;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t523;
    *(uint8_t*)0x7fff001fef66 = t524;
    *(uint8_t*)0x7fff001fef65 = t525;
    *(uint8_t*)0x7fff001fef64 = t526;
    *(uint8_t*)0x7fff001fef63 = t527;
    *(uint8_t*)0x7fff001fef62 = t528;
    *(uint8_t*)0x7fff001fef61 = t529;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t530;
    *(uint8_t*)0x7fff001fef7e = t531;
    *(uint8_t*)0x7fff001fef7d = t532;
    *(uint8_t*)0x7fff001fef7c = t533;
    *(uint8_t*)0x7fff001fef7b = t534;
    *(uint8_t*)0x7fff001fef7a = t535;
    *(uint8_t*)0x7fff001fef79 = t536;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t537;
    *(uint8_t*)0x7fff001fefbe = t538;
    *(uint8_t*)0x7fff001fefbd = t539;
    *(uint8_t*)0x7fff001fefbc = t540;
    *(uint8_t*)0x7fff001fefbb = t541;
    *(uint8_t*)0x7fff001fefba = t542;
    *(uint8_t*)0x7fff001fefb9 = t543;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x1803a99d2: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x18178af5b: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x18178af6c: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1812b3308: push rbp
    *(uint8_t*)0x7fff001fee37 = t537;
    *(uint8_t*)0x7fff001fee36 = t538;
    *(uint8_t*)0x7fff001fee35 = t539;
    *(uint8_t*)0x7fff001fee34 = t540;
    *(uint8_t*)0x7fff001fee33 = t541;
    *(uint8_t*)0x7fff001fee32 = t542;
    *(uint8_t*)0x7fff001fee31 = t543;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1812b3338: mov qword ptr [rbp - 0xb8], r11
    *(uint8_t*)0x7fff001fed7f = t544;
    *(uint8_t*)0x7fff001fed7e = t545;
    *(uint8_t*)0x7fff001fed7d = t546;
    *(uint8_t*)0x7fff001fed7c = t547;
    *(uint8_t*)0x7fff001fed7b = t548;
    *(uint8_t*)0x7fff001fed7a = t549;
    *(uint8_t*)0x7fff001fed79 = t550;
    *(uint64_t*)0x7fff001fed78 = v2794;

    // 0x1812b334b: cmp r13, rax
    *(bytes<0>*)<sym> = 0x5ca1c270b523b9eb;

    // 0x1812b3351: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v2838;

    // 0x1812b3362: cmp r13, rax
    *(bytes<0>*)<sym> = 0x5ca1c270b523b9ec;

    // 0x1812b3452: cmp r9, rcx
    *(bytes<0>*)<sym> = t551;

    // 0x1812b3465: and ecx, eax
    *(bytes<0>*)<sym> = t552;

    // 0x1812b346a: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t553;
    *(uint8_t*)0x7fff001fee16 = t554;
    *(uint8_t*)0x7fff001fee15 = t555;
    *(uint8_t*)0x7fff001fee14 = t556;
    *(uint8_t*)0x7fff001fee13 = t557;
    *(uint8_t*)0x7fff001fee12 = t558;
    *(uint8_t*)0x7fff001fee11 = t559;
    *(uint64_t*)0x7fff001fee10 = v3150;

    // 0x1812b34b1: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = t560;
    *(uint8_t*)0x7fff001fed4e = t561;
    *(uint8_t*)0x7fff001fed4d = t562;
    *(uint8_t*)0x7fff001fed4c = t563;
    *(uint8_t*)0x7fff001fed4b = t564;
    *(uint8_t*)0x7fff001fed4a = t565;
    *(uint8_t*)0x7fff001fed49 = t566;
    *(uint64_t*)0x7fff001fed48 = v3235;

    // 0x1812b34bc: mov qword ptr [rbp - 0x78], rdx
    *(uint64_t*)0x7fff001fedb8 = v3254;

    // 0x1812b34c5: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = t567;
    *(uint8_t*)0x7fff001fee0e = t568;
    *(uint8_t*)0x7fff001fee0d = t569;
    *(uint8_t*)0x7fff001fee0c = t570;
    *(uint8_t*)0x7fff001fee0b = t571;
    *(uint8_t*)0x7fff001fee0a = t572;
    *(uint8_t*)0x7fff001fee09 = t573;
    *(uint64_t*)0x7fff001fee08 = v3267;

    // 0x1812b34ce: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = t574;
    *(uint8_t*)0x7fff001fee1e = t575;
    *(uint8_t*)0x7fff001fee1d = t576;
    *(uint8_t*)0x7fff001fee1c = t577;
    *(uint8_t*)0x7fff001fee1b = t578;
    *(uint8_t*)0x7fff001fee1a = t579;
    *(uint8_t*)0x7fff001fee19 = t580;
    *(uint64_t*)0x7fff001fee18 = v3280;

    // 0x1812b34d7: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = t581;
    *(uint8_t*)0x7fff001fed8e = t582;
    *(uint8_t*)0x7fff001fed8d = t583;
    *(uint8_t*)0x7fff001fed8c = t584;
    *(uint8_t*)0x7fff001fed8b = t585;
    *(uint8_t*)0x7fff001fed8a = t586;
    *(uint8_t*)0x7fff001fed89 = t587;
    *(uint64_t*)0x7fff001fed88 = v3293;

    // 0x1812b34e6: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = t588;
    *(uint8_t*)0x7fff001fed76 = t589;
    *(uint8_t*)0x7fff001fed75 = t590;
    *(uint8_t*)0x7fff001fed74 = t591;
    *(uint8_t*)0x7fff001fed73 = t592;
    *(uint8_t*)0x7fff001fed72 = t593;
    *(uint8_t*)0x7fff001fed71 = t594;
    *(uint64_t*)0x7fff001fed70 = v3306;

    // 0x1812b34fd: mov qword ptr [rbp - 0xd8], r9
    *(uint8_t*)0x7fff001fed5f = t595;
    *(uint8_t*)0x7fff001fed5e = t596;
    *(uint8_t*)0x7fff001fed5d = t597;
    *(uint8_t*)0x7fff001fed5c = t598;
    *(uint8_t*)0x7fff001fed5b = t599;
    *(uint8_t*)0x7fff001fed5a = t600;
    *(uint8_t*)0x7fff001fed59 = t601;
    *(uint64_t*)0x7fff001fed58 = v3321;

    // 0x1812b350c: mov qword ptr [rbp - 0xe0], r9
    *(uint64_t*)0x7fff001fed50 = v3334;

    // 0x1812b3523: mov qword ptr [rbp - 0x30], rdi
    *(uint64_t*)0x7fff001fee00 = v3349;

    // 0x1812b352b: mov qword ptr [rbp - 0xd0], r8
    *(uint64_t*)0x7fff001fed60 = v3362;

    // 0x1812b353c: mov qword ptr [r8 + rcx], rdx
    *(uint8_t*)0x7fff001fed47 = t602;
    *(uint8_t*)0x7fff001fed46 = t603;
    *(uint8_t*)0x7fff001fed45 = t604;
    *(uint8_t*)0x7fff001fed44 = t605;
    *(uint8_t*)0x7fff001fed43 = t606;
    *(uint8_t*)0x7fff001fed42 = t607;
    *(uint8_t*)0x7fff001fed41 = t608;
    *(uint64_t*)0x7fff001fed40 = v3319;

    // 0x1812b3549: mov qword ptr [rbp - 0xc8], r9
    *(uint8_t*)0x7fff001fed6f = t609;
    *(uint8_t*)0x7fff001fed6e = t610;
    *(uint8_t*)0x7fff001fed6d = t611;
    *(uint8_t*)0x7fff001fed6c = t612;
    *(uint8_t*)0x7fff001fed6b = t613;
    *(uint8_t*)0x7fff001fed6a = t614;
    *(uint8_t*)0x7fff001fed69 = t615;
    *(uint64_t*)0x7fff001fed68 = v3347;

    // 0x1812b355d: cmp r13, r8
    *(bytes<0>*)<sym> = 0x135f26961d743220;

    // 0x1812b357e: mov dword ptr [r8 + r9], ecx
    *(uint32_t*)0x7fff001fed40 = 0x851114a0;

    // 0x1812b359c: mov qword ptr [rbp - 0x68], r8
    *(uint64_t*)0x7fff001fedc8 = v3478;

    // 0x1812b35c7: mov qword ptr [rbp - 0x60], rbx
    *(uint64_t*)0x7fff001fedd0 = v3143;

    // 0x1812b3659: cmp r13, rdx
    *(bytes<0>*)<sym> = 0xeec160bf063b1466;

    // 0x1812b3660: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v3735;

    // 0x1812b366e: mov qword ptr [rdx + rcx], r8
    *(uint8_t*)0x7fff001fed47 = t616;
    *(uint8_t*)0x7fff001fed46 = t617;
    *(uint8_t*)0x7fff001fed45 = t618;
    *(uint8_t*)0x7fff001fed44 = t619;
    *(uint8_t*)0x7fff001fed43 = t620;
    *(uint8_t*)0x7fff001fed42 = t621;
    *(uint8_t*)0x7fff001fed41 = t622;
    *(uint64_t*)0x7fff001fed40 = v3710;

    // 0x1812b36a1: mov qword ptr [rbp - 0xb0], r8
    *(uint8_t*)0x7fff001fed87 = t623;
    *(uint8_t*)0x7fff001fed86 = t624;
    *(uint8_t*)0x7fff001fed85 = t625;
    *(uint8_t*)0x7fff001fed84 = t626;
    *(uint8_t*)0x7fff001fed83 = t627;
    *(uint8_t*)0x7fff001fed82 = t628;
    *(uint8_t*)0x7fff001fed81 = t629;
    *(uint64_t*)0x7fff001fed80 = v3810;

    // 0x1812b37ce: mov qword ptr [rbp - 0x40], r11
    *(uint64_t*)0x7fff001fedf0 = v4148;

    // 0x1812b37d9: mov qword ptr [rbp - 0xa0], r12
    *(uint64_t*)0x7fff001fed90 = v2673;

    // 0x1812b37ec: setne byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = t630;
    *(uint8_t*)0x7fff001fee2e = t630;

    // 0x1812b37f0: and eax, r15d
    *(bytes<0>*)<sym> = t631;

    // 0x1812b37f6: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t632;
    *(uint8_t*)0x7fff001fedfe = t633;
    *(uint8_t*)0x7fff001fedfd = t634;
    *(uint8_t*)0x7fff001fedfc = t635;
    *(uint8_t*)0x7fff001fedfb = t636;
    *(uint8_t*)0x7fff001fedfa = t637;
    *(uint8_t*)0x7fff001fedf9 = t638;
    *(uint64_t*)0x7fff001fedf8 = v4194;

    // 0x1812b3900: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v4516;

    // 0x1812b391b: mov qword ptr [rbp - 0x90], rdi
    *(uint64_t*)0x7fff001feda0 = v4312;

    // 0x1812b3951: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x749489f0c82a1817;

    // 0x1812b3964: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v4634;

    // 0x1812b3a65: mov qword ptr [rbp - 0x88], r13
    *(uint64_t*)0x7fff001feda8 = v2796;

    // 0x1812b3a8b: mov qword ptr [rbp - 0x50], r8
    *(uint64_t*)0x7fff001fede0 = v4986;

    // 0x1812b3ad8: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x343cf2bffb07ed49;

    // 0x1812b3b42: mov qword ptr [rbp - 0x98], r8
    *(uint64_t*)0x7fff001fed98 = v5136;

    // 0x1812b3b4c: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t639;
    *(uint8_t*)0x7fff001fee26 = t640;
    *(uint8_t*)0x7fff001fee25 = t641;
    *(uint8_t*)0x7fff001fee24 = t642;
    *(uint8_t*)0x7fff001fee23 = t643;
    *(uint8_t*)0x7fff001fee22 = t644;
    *(uint8_t*)0x7fff001fee21 = t645;
    *(uint64_t*)0x7fff001fee20 = v5244;

    // 0x1812b3be5: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v5452;

    // 0x1812b3c04: mov qword ptr [rbp - 0x80], r8
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v5500;

    // 0x1812b3c18: mov ecx, r8d
    *(bytes<0>*)<sym> = t646;

    // 0x1812b3c1b: and ecx, eax
    *(bytes<0>*)<sym> = t647;

    // 0x1812b3c1d: add ecx, ecx
    *(bytes<0>*)<sym> = t648;

    // 0x1812b3c1f: lea esi, [r8 + rax]
    *(bytes<0>*)<sym> = t649;

    // 0x1812b3c28: and esi, ebx
    *(bytes<0>*)<sym> = t650;

    // 0x1812b3c2a: neg ecx
    *(bytes<0>*)<sym> = t651;

    // 0x1812b3c2c: lea r9d, [r8 + rcx]
    *(bytes<0>*)<sym> = t652;

    // 0x1812b3c30: add r9d, 0x2fc5d5
    *(bytes<0>*)<sym> = t653;

    // 0x1812b3c37: and r9d, ebx
    *(bytes<0>*)<sym> = t654;

    // 0x1812b3c48: and edi, 0x4ddf56
    *(bytes<0>*)<sym> = t655;

    // 0x1812b3c51: cmp esi, eax
    *(bytes<0>*)<sym> = t656;

    // 0x1812b3c5a: cmp r9d, esi
    *(bytes<0>*)<sym> = t657;

    // 0x1812b3c61: add r14d, r15d
    *(bytes<0>*)<sym> = t658;

    // 0x1812b3c6a: lea esi, [r14 + r13]
    *(bytes<0>*)<sym> = t659;

    // 0x1812b3c70: and ecx, ebx
    *(bytes<0>*)<sym> = t660;

    // 0x1812b3c72: sub esi, edi
    *(bytes<0>*)<sym> = t661;

    // 0x1812b3c74: sub esi, r10d
    *(bytes<0>*)<sym> = t662;

    // 0x1812b3c79: and edx, ebx
    *(bytes<0>*)<sym> = t663;

    // 0x1812b3c8d: and r8d, 0x15fd
    *(bytes<0>*)<sym> = t664;

    // 0x1812b3c96: cmp ecx, r13d
    *(bytes<0>*)<sym> = t665;

    // 0x1812b3c9e: test r14d, 0x1ffffff
    *(bytes<0>*)<sym> = t666;

    // 0x1812b3ca8: and ebx, r15d
    *(bytes<0>*)<sym> = t667;

    // 0x1812b3cab: or ebx, eax
    *(bytes<0>*)<sym> = t668;

    // 0x1812b3caf: cmp edx, ecx
    *(bytes<0>*)<sym> = t669;

    // 0x1812b3cbc: mov qword ptr [r14], rcx
    *(uint8_t*)0x7fff001fee47 = t670;
    *(uint8_t*)0x7fff001fee46 = t671;
    *(uint8_t*)0x7fff001fee45 = t672;
    *(uint8_t*)0x7fff001fee44 = t673;
    *(uint8_t*)0x7fff001fee43 = t674;
    *(uint8_t*)0x7fff001fee42 = t675;
    *(uint8_t*)0x7fff001fee41 = t676;
    *(uint64_t*)0x7fff001fee40 = v5812;

    // 0x1812b3cbf: mov qword ptr [r14 + 0x38], r11
    *(uint8_t*)0x7fff001fee7f = t677;
    *(uint8_t*)0x7fff001fee7e = t678;
    *(uint8_t*)0x7fff001fee7d = t679;
    *(uint8_t*)0x7fff001fee7c = t680;
    *(uint8_t*)0x7fff001fee7b = t681;
    *(uint8_t*)0x7fff001fee7a = t682;
    *(uint8_t*)0x7fff001fee79 = t683;
    *(uint64_t*)0x7fff001fee78 = v5522;

    // 0x1812b3cc8: or edi, r10d
    *(bytes<0>*)<sym> = t684;

    // 0x1812b3cce: and ecx, r10d
    *(bytes<0>*)<sym> = t685;

    // 0x1812b3cd1: or ecx, eax
    *(bytes<0>*)<sym> = t686;

    // 0x1812b3cd3: add ecx, r8d
    *(bytes<0>*)<sym> = t687;

    // 0x1812b3cd6: add ebx, r9d
    *(bytes<0>*)<sym> = t688;

    // 0x1812b3cd9: sub ebx, ecx
    *(bytes<0>*)<sym> = t689;

    // 0x1812b3ce8: add ebx, 0xafe
    *(bytes<0>*)<sym> = t690;

    // 0x1812b3d88: mov qword ptr [r14 + 0x78], rdx
    *(uint8_t*)0x7fff001feebf = t691;
    *(uint8_t*)0x7fff001feebe = t692;
    *(uint8_t*)0x7fff001feebd = t693;
    *(uint8_t*)0x7fff001feebc = t694;
    *(uint8_t*)0x7fff001feebb = t695;
    *(uint8_t*)0x7fff001feeba = t696;
    *(uint8_t*)0x7fff001feeb9 = t697;
    *(uint64_t*)0x7fff001feeb8 = v6109;

    // 0x1812b3e16: mov qword ptr [r14 + 0x80], r10
    *(uint8_t*)0x7fff001feec7 = t698;
    *(uint8_t*)0x7fff001feec6 = t699;
    *(uint8_t*)0x7fff001feec5 = t700;
    *(uint8_t*)0x7fff001feec4 = t701;
    *(uint8_t*)0x7fff001feec3 = t702;
    *(uint8_t*)0x7fff001feec2 = t703;
    *(uint8_t*)0x7fff001feec1 = t704;
    *(uint64_t*)0x7fff001feec0 = v6315;

    // 0x1812b3e8a: mov qword ptr [r14 + 0xc8], rsi
    *(uint8_t*)0x7fff001fef0f = t705;
    *(uint8_t*)0x7fff001fef0e = t706;
    *(uint8_t*)0x7fff001fef0d = t707;
    *(uint8_t*)0x7fff001fef0c = t708;
    *(uint8_t*)0x7fff001fef0b = t709;
    *(uint8_t*)0x7fff001fef0a = t710;
    *(uint8_t*)0x7fff001fef09 = t711;
    *(uint64_t*)0x7fff001fef08 = v6478;

    // 0x1812b3ea8: mov eax, r8d
    *(bytes<0>*)<sym> = t712;

    // 0x1812b3ec4: movzx eax, al
    *(bytes<0>*)<sym> = t713;
    *(bytes<0>*)<sym> = t714;

    // 0x1812b3ef4: mov qword ptr [r14 + 0xf8], rsi
    *(uint8_t*)0x7fff001fef3f = t715;
    *(uint8_t*)0x7fff001fef3e = t716;
    *(uint8_t*)0x7fff001fef3d = t717;
    *(uint8_t*)0x7fff001fef3c = t718;
    *(uint8_t*)0x7fff001fef3b = t719;
    *(uint8_t*)0x7fff001fef3a = t720;
    *(uint8_t*)0x7fff001fef39 = t721;
    *(uint64_t*)0x7fff001fef38 = v6611;

    // 0x1812b3f1f: mov qword ptr [r14 + 0x138], rax
    *(uint8_t*)0x7fff001fef7f = t722;
    *(uint8_t*)0x7fff001fef7e = t723;
    *(uint8_t*)0x7fff001fef7d = t724;
    *(uint8_t*)0x7fff001fef7c = t725;
    *(uint8_t*)0x7fff001fef7b = t726;
    *(uint8_t*)0x7fff001fef7a = t727;
    *(uint8_t*)0x7fff001fef79 = t728;
    *(uint64_t*)0x7fff001fef78 = v6657;

    // 0x1812b3f59: mov qword ptr [r14 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t729;
    *(uint8_t*)0x7fff001fefde = t730;
    *(uint8_t*)0x7fff001fefdd = t731;
    *(uint8_t*)0x7fff001fefdc = t732;
    *(uint8_t*)0x7fff001fefdb = t733;
    *(uint8_t*)0x7fff001fefda = t734;
    *(uint8_t*)0x7fff001fefd9 = t735;
    *(uint64_t*)0x7fff001fefd8 = v6714;

    // 0x180002994: push r15
    *(uint8_t*)0x7fff001feff7 = t736;
    *(uint8_t*)0x7fff001feff6 = t737;
    *(uint8_t*)0x7fff001feff5 = t738;
    *(uint8_t*)0x7fff001feff4 = t739;
    *(uint8_t*)0x7fff001feff3 = t740;
    *(uint8_t*)0x7fff001feff2 = t741;
    *(uint8_t*)0x7fff001feff1 = t742;
    *(uint64_t*)0x7fff001feff0 = v6973;

    // 0x180002996: push r14
    *(uint8_t*)0x7fff001fefef = t743;
    *(uint8_t*)0x7fff001fefee = t744;
    *(uint8_t*)0x7fff001fefed = t745;
    *(uint8_t*)0x7fff001fefec = t746;
    *(uint8_t*)0x7fff001fefeb = t747;
    *(uint8_t*)0x7fff001fefea = t748;
    *(uint8_t*)0x7fff001fefe9 = t749;
    *(uint64_t*)0x7fff001fefe8 = v6977;

    // 0x180002998: push rsi
    *(uint8_t*)0x7fff001fefe7 = t750;
    *(uint8_t*)0x7fff001fefe6 = t751;
    *(uint8_t*)0x7fff001fefe5 = t752;
    *(uint8_t*)0x7fff001fefe4 = t753;
    *(uint8_t*)0x7fff001fefe3 = t754;
    *(uint8_t*)0x7fff001fefe2 = t755;
    *(uint8_t*)0x7fff001fefe1 = t756;
    *(uint64_t*)0x7fff001fefe0 = v6993;

    // 0x180002999: push rdi
    *(uint8_t*)0x7fff001fefdf = t757;
    *(uint8_t*)0x7fff001fefde = t758;
    *(uint8_t*)0x7fff001fefdd = t759;
    *(uint8_t*)0x7fff001fefdc = t760;
    *(uint8_t*)0x7fff001fefdb = t761;
    *(uint8_t*)0x7fff001fefda = t762;
    *(uint8_t*)0x7fff001fefd9 = t763;
    *(uint64_t*)0x7fff001fefd8 = v6951;

    // 0x18000299a: push rbx
    *(uint8_t*)0x7fff001fefd7 = t764;
    *(uint8_t*)0x7fff001fefd6 = t765;
    *(uint8_t*)0x7fff001fefd5 = t766;
    *(uint8_t*)0x7fff001fefd4 = t767;
    *(uint8_t*)0x7fff001fefd3 = t768;
    *(uint8_t*)0x7fff001fefd2 = t769;
    *(uint8_t*)0x7fff001fefd1 = t770;
    *(uint64_t*)0x7fff001fefd0 = v6985;

    // 0x180002a03: cmp rsi, r10
    *(bytes<0>*)<sym> = t771;

    // 0x180002a08: mov qword ptr [rbx + 0x10], rsi
    *(uint8_t*)0x7fff001ff077 = t772;
    *(uint8_t*)0x7fff001ff076 = t773;
    *(uint8_t*)0x7fff001ff075 = t774;
    *(uint8_t*)0x7fff001ff074 = t775;
    *(uint8_t*)0x7fff001ff073 = t776;
    *(uint8_t*)0x7fff001ff072 = t777;
    *(uint8_t*)0x7fff001ff071 = t778;
    *(uint64_t*)0x7fff001ff070 = v7099;

    // 0x180002a13: mov qword ptr [rbx + 0x18], rax
    *(uint8_t*)0x7fff001ff07f = t779;
    *(uint8_t*)0x7fff001ff07e = t780;
    *(uint8_t*)0x7fff001ff07d = t781;
    *(uint8_t*)0x7fff001ff07c = t782;
    *(uint8_t*)0x7fff001ff07b = t783;
    *(uint8_t*)0x7fff001ff07a = t784;
    *(uint8_t*)0x7fff001ff079 = t785;
    *(uint64_t*)0x7fff001ff078 = v7197;

    // 0x180002a20: call 0x180291f30
    *(uint64_t*)0x7fff001fefa8 = 0x180002a25;

    // 0x180291f3a: cmp r8, 0xf
    *(bytes<0>*)<sym> = t786;

    // 0x180002a25: mov byte ptr [rbx + rsi], 0
    *(uint8_t*)0x7fff001ff060 = 0x0;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t787;
    *(uint8_t*)0x7fff001fee4e = t788;
    *(uint8_t*)0x7fff001fee4d = t789;
    *(uint8_t*)0x7fff001fee4c = t790;
    *(uint8_t*)0x7fff001fee4b = t791;
    *(uint8_t*)0x7fff001fee4a = t792;
    *(uint8_t*)0x7fff001fee49 = t793;
    *(uint64_t*)0x7fff001fee48 = v7276;

    // 0x18039013b: push rax
    *(uint8_t*)0x7fff001fee37 = t794;
    *(uint8_t*)0x7fff001fee36 = t795;
    *(uint8_t*)0x7fff001fee35 = t796;
    *(uint8_t*)0x7fff001fee34 = t797;
    *(uint8_t*)0x7fff001fee33 = t798;
    *(uint8_t*)0x7fff001fee32 = t799;
    *(uint8_t*)0x7fff001fee31 = t800;
    *(uint64_t*)0x7fff001fee30 = v7233;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v7339;

    // 0x180390144: movups xmmword ptr [rsp + 0x20], xmm2
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x0;
    *(uint8_t*)0x7fff001fee64 = 0x0;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x0;
    *(uint8_t*)0x7fff001fee61 = 0x0;
    *(uint8_t*)0x7fff001fee60 = 0x0;
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint128_t*)0x7fff001fee58 = 0x0;

    // 0x180390149: movups xmmword ptr [rsp + 0x30], xmm3
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint8_t*)0x7fff001fee70 = 0x0;
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x0;
    *(uint8_t*)0x7fff001fee6c = 0x0;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x0;
    *(uint8_t*)0x7fff001fee69 = 0x0;
    *(uint128_t*)0x7fff001fee68 = 0x0;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t801;
    *(uint8_t*)0x7fff001fee7e = t802;
    *(uint8_t*)0x7fff001fee7d = t803;
    *(uint8_t*)0x7fff001fee7c = t804;
    *(uint8_t*)0x7fff001fee7b = t805;
    *(uint8_t*)0x7fff001fee7a = t806;
    *(uint8_t*)0x7fff001fee79 = t807;
    *(uint64_t*)0x7fff001fee78 = v7219;

    // 0x180390153: movups xmmword ptr [rsp + 0x48], xmm11
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x0;
    *(uint8_t*)0x7fff001fee88 = 0x0;
    *(uint8_t*)0x7fff001fee87 = 0x0;
    *(uint8_t*)0x7fff001fee86 = 0x0;
    *(uint8_t*)0x7fff001fee85 = 0x0;
    *(uint8_t*)0x7fff001fee84 = 0x0;
    *(uint8_t*)0x7fff001fee83 = 0x0;
    *(uint8_t*)0x7fff001fee82 = 0x0;
    *(uint8_t*)0x7fff001fee81 = 0x0;
    *(uint128_t*)0x7fff001fee80 = 0x0;

    // 0x180390247: push rax
    *(uint8_t*)0x7fff001fee2f = t808;
    *(uint8_t*)0x7fff001fee2e = t809;
    *(uint8_t*)0x7fff001fee2d = t810;
    *(uint8_t*)0x7fff001fee2c = t811;
    *(uint8_t*)0x7fff001fee2b = t812;
    *(uint8_t*)0x7fff001fee2a = t813;
    *(uint8_t*)0x7fff001fee29 = t814;
    *(uint64_t*)0x7fff001fee28 = v7353;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t815;
    *(uint8_t*)0x7fff001fee26 = t816;
    *(uint8_t*)0x7fff001fee25 = t817;
    *(uint8_t*)0x7fff001fee24 = t818;
    *(uint8_t*)0x7fff001fee23 = t819;
    *(uint8_t*)0x7fff001fee22 = t820;
    *(uint8_t*)0x7fff001fee21 = t821;
    *(uint64_t*)0x7fff001fee20 = v7273;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x1;
    *(uint8_t*)0x7fff001fee93 = 0x7f;
    *(uint8_t*)0x7fff001fee92 = 0xff;
    *(uint8_t*)0x7fff001fee91 = 0xb6;
    *(uint64_t*)0x7fff001fee90 = v7464;

    // 0x18039015e: movups xmmword ptr [rsp + 0x60], xmm8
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

    // 0x180390164: movups xmmword ptr [rsp + 0x70], xmm7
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

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t822;
    *(uint8_t*)0x7fff001feebe = t823;
    *(uint8_t*)0x7fff001feebd = t824;
    *(uint8_t*)0x7fff001feebc = t825;
    *(uint8_t*)0x7fff001feebb = t826;
    *(uint8_t*)0x7fff001feeba = t827;
    *(uint8_t*)0x7fff001feeb9 = t828;
    *(uint64_t*)0x7fff001feeb8 = v7215;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t829;
    *(uint8_t*)0x7fff001feec6 = t830;
    *(uint8_t*)0x7fff001feec5 = t831;
    *(uint8_t*)0x7fff001feec4 = t832;
    *(uint8_t*)0x7fff001feec3 = t833;
    *(uint8_t*)0x7fff001feec2 = t834;
    *(uint8_t*)0x7fff001feec1 = t835;
    *(uint64_t*)0x7fff001feec0 = v7217;

    // 0x180390179: mov qword ptr [rsp + 0x90], r11
    *(uint8_t*)0x7fff001feecf = t836;
    *(uint8_t*)0x7fff001feece = t837;
    *(uint8_t*)0x7fff001feecd = t838;
    *(uint8_t*)0x7fff001feecc = t839;
    *(uint8_t*)0x7fff001feecb = t840;
    *(uint8_t*)0x7fff001feeca = t841;
    *(uint8_t*)0x7fff001feec9 = t842;
    *(uint64_t*)0x7fff001feec8 = v7111;

    // 0x180390181: movups xmmword ptr [rsp + 0x98], xmm10
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x0;
    *(uint8_t*)0x7fff001feedb = 0x0;
    *(uint8_t*)0x7fff001feeda = 0x0;
    *(uint8_t*)0x7fff001feed9 = 0x0;
    *(uint8_t*)0x7fff001feed8 = 0x0;
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint128_t*)0x7fff001feed0 = 0x0;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t843;
    *(uint8_t*)0x7fff001feee6 = t844;
    *(uint8_t*)0x7fff001feee5 = t845;
    *(uint8_t*)0x7fff001feee4 = t846;
    *(uint8_t*)0x7fff001feee3 = t847;
    *(uint8_t*)0x7fff001feee2 = t848;
    *(uint8_t*)0x7fff001feee1 = t849;
    *(uint64_t*)0x7fff001feee0 = v7285;

    // 0x180390192: movups xmmword ptr [rsp + 0xb0], xmm13
    *(uint8_t*)0x7fff001feef7 = 0x0;
    *(uint8_t*)0x7fff001feef6 = 0x0;
    *(uint8_t*)0x7fff001feef5 = 0x0;
    *(uint8_t*)0x7fff001feef4 = 0x0;
    *(uint8_t*)0x7fff001feef3 = 0x0;
    *(uint8_t*)0x7fff001feef2 = 0x0;
    *(uint8_t*)0x7fff001feef1 = 0x0;
    *(uint8_t*)0x7fff001feef0 = 0x0;
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x0;
    *(uint8_t*)0x7fff001feeec = 0x0;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x0;
    *(uint8_t*)0x7fff001feee9 = 0x0;
    *(uint128_t*)0x7fff001feee8 = 0x0;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t850;
    *(uint8_t*)0x7fff001feefe = t851;
    *(uint8_t*)0x7fff001feefd = t852;
    *(uint8_t*)0x7fff001feefc = t853;
    *(uint8_t*)0x7fff001feefb = t854;
    *(uint8_t*)0x7fff001feefa = t855;
    *(uint8_t*)0x7fff001feef9 = t856;
    *(uint64_t*)0x7fff001feef8 = v7282;

    // 0x1803901a3: push rax
    *(uint8_t*)0x7fff001fee37 = t857;
    *(uint8_t*)0x7fff001fee36 = t858;
    *(uint8_t*)0x7fff001fee35 = t859;
    *(uint8_t*)0x7fff001fee34 = t860;
    *(uint8_t*)0x7fff001fee33 = t861;
    *(uint8_t*)0x7fff001fee32 = t862;
    *(uint8_t*)0x7fff001fee31 = t863;
    *(uint64_t*)0x7fff001fee30 = v7480;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
    *(uint64_t*)0x7fff001fef00 = v7628;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint64_t*)0x7fff001fef08 = v7249;

    // 0x1803901bd: movups xmmword ptr [rsp + 0xd8], xmm14
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint8_t*)0x7fff001fef18 = 0x0;
    *(uint8_t*)0x7fff001fef17 = 0x0;
    *(uint8_t*)0x7fff001fef16 = 0x0;
    *(uint8_t*)0x7fff001fef15 = 0x0;
    *(uint8_t*)0x7fff001fef14 = 0x0;
    *(uint8_t*)0x7fff001fef13 = 0x0;
    *(uint8_t*)0x7fff001fef12 = 0x0;
    *(uint8_t*)0x7fff001fef11 = 0x0;
    *(uint128_t*)0x7fff001fef10 = 0x0;

    // 0x1803901c6: movups xmmword ptr [rsp + 0xe8], xmm4
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint8_t*)0x7fff001fef28 = 0x0;
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint128_t*)0x7fff001fef20 = 0x0;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t864;
    *(uint8_t*)0x7fff001fef36 = t865;
    *(uint8_t*)0x7fff001fef35 = t866;
    *(uint8_t*)0x7fff001fef34 = t867;
    *(uint8_t*)0x7fff001fef33 = t868;
    *(uint8_t*)0x7fff001fef32 = t869;
    *(uint8_t*)0x7fff001fef31 = t870;
    *(uint64_t*)0x7fff001fef30 = v7477;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint8_t*)0x7fff001fef3f = t871;
    *(uint8_t*)0x7fff001fef3e = t872;
    *(uint8_t*)0x7fff001fef3d = t873;
    *(uint8_t*)0x7fff001fef3c = t874;
    *(uint8_t*)0x7fff001fef3b = t875;
    *(uint8_t*)0x7fff001fef3a = t876;
    *(uint8_t*)0x7fff001fef39 = t877;
    *(uint64_t*)0x7fff001fef38 = v6987;

    // 0x1803901de: movups xmmword ptr [rsp + 0x108], xmm15
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint8_t*)0x7fff001fef48 = 0x0;
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x0;
    *(uint8_t*)0x7fff001fef44 = 0x0;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x0;
    *(uint8_t*)0x7fff001fef41 = 0x0;
    *(uint128_t*)0x7fff001fef40 = 0x0;

    // 0x1803901e7: movups xmmword ptr [rsp + 0x118], xmm5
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

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t878;
    *(uint8_t*)0x7fff001fef66 = t879;
    *(uint8_t*)0x7fff001fef65 = t880;
    *(uint8_t*)0x7fff001fef64 = t881;
    *(uint8_t*)0x7fff001fef63 = t882;
    *(uint8_t*)0x7fff001fef62 = t883;
    *(uint8_t*)0x7fff001fef61 = t884;
    *(uint64_t*)0x7fff001fef60 = v7279;

    // 0x1803901f7: movups xmmword ptr [rsp + 0x130], xmm9
    *(uint8_t*)0x7fff001fef77 = 0x0;
    *(uint8_t*)0x7fff001fef76 = 0x0;
    *(uint8_t*)0x7fff001fef75 = 0x0;
    *(uint8_t*)0x7fff001fef74 = 0x0;
    *(uint8_t*)0x7fff001fef73 = 0x0;
    *(uint8_t*)0x7fff001fef72 = 0x0;
    *(uint8_t*)0x7fff001fef71 = 0x0;
    *(uint8_t*)0x7fff001fef70 = 0x0;
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint128_t*)0x7fff001fef68 = 0x0;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t885;
    *(uint8_t*)0x7fff001fef7e = t886;
    *(uint8_t*)0x7fff001fef7d = t887;
    *(uint8_t*)0x7fff001fef7c = t888;
    *(uint8_t*)0x7fff001fef7b = t889;
    *(uint8_t*)0x7fff001fef7a = t890;
    *(uint8_t*)0x7fff001fef79 = t891;
    *(uint64_t*)0x7fff001fef78 = v6997;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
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

    // 0x180390210: movups xmmword ptr [rsp + 0x158], xmm6
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x180390218: movups xmmword ptr [rsp + 0x168], xmm12
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint8_t*)0x7fff001fefb7 = t892;
    *(uint8_t*)0x7fff001fefb6 = t893;
    *(uint8_t*)0x7fff001fefb5 = t894;
    *(uint8_t*)0x7fff001fefb4 = t895;
    *(uint8_t*)0x7fff001fefb3 = t896;
    *(uint8_t*)0x7fff001fefb2 = t897;
    *(uint8_t*)0x7fff001fefb1 = t898;
    *(uint64_t*)0x7fff001fefb0 = v7641;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t899;
    *(uint8_t*)0x7fff001fefbe = t900;
    *(uint8_t*)0x7fff001fefbd = t901;
    *(uint8_t*)0x7fff001fefbc = t902;
    *(uint8_t*)0x7fff001fefbb = t903;
    *(uint8_t*)0x7fff001fefba = t904;
    *(uint8_t*)0x7fff001fefb9 = t905;
    *(uint64_t*)0x7fff001fefb8 = v7007;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x180390239: mov qword ptr [rsp + 0x198], r10
    *(uint64_t*)0x7fff001fefd0 = v7235;

    // 0x1803bd08f: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v7907;

    // 0x180ed04fd: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v7940;

    // 0x180ed050e: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v7961;

    // 0x180f97565: push rbp
    *(uint8_t*)0x7fff001fee37 = t899;
    *(uint8_t*)0x7fff001fee36 = t900;
    *(uint8_t*)0x7fff001fee35 = t901;
    *(uint8_t*)0x7fff001fee34 = t902;
    *(uint8_t*)0x7fff001fee33 = t903;
    *(uint8_t*)0x7fff001fee32 = t904;
    *(uint8_t*)0x7fff001fee31 = t905;
    *(uint64_t*)0x7fff001fee30 = v7007;

    // 0x180f9758a: cmp r13, rax
    *(bytes<0>*)<sym> = 0xba27603c5220ff53;

    // 0x180f9758d: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x180f9759d: cmp r13, rax
    *(bytes<0>*)<sym> = 0xba27603c5220ff54;

    // 0x180f975b0: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v8022;

    // 0x180f975f1: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v8130;

    // 0x180f97609: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v8158;

    // 0x180f97624: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = 0x2f;
    *(uint8_t*)0x7fff001fed8e = 0x3;
    *(uint8_t*)0x7fff001fed8d = 0xa1;
    *(uint8_t*)0x7fff001fed8c = 0xf4;
    *(uint8_t*)0x7fff001fed8b = 0xe;
    *(uint8_t*)0x7fff001fed8a = 0x24;
    *(uint8_t*)0x7fff001fed89 = 0x58;
    *(uint64_t*)0x7fff001fed88 = v8197;

    // 0x180f97640: mov qword ptr [rbp - 0x98], r8
    *(uint8_t*)0x7fff001fed9f = t906;
    *(uint8_t*)0x7fff001fed9e = t907;
    *(uint8_t*)0x7fff001fed9d = t908;
    *(uint8_t*)0x7fff001fed9c = t909;
    *(uint8_t*)0x7fff001fed9b = t910;
    *(uint8_t*)0x7fff001fed9a = t911;
    *(uint8_t*)0x7fff001fed99 = t912;
    *(uint64_t*)0x7fff001fed98 = v8218;

    // 0x180f9764c: mov qword ptr [rbp - 0xd8], r8
    *(uint8_t*)0x7fff001fed5f = t913;
    *(uint8_t*)0x7fff001fed5e = t914;
    *(uint8_t*)0x7fff001fed5d = t915;
    *(uint8_t*)0x7fff001fed5c = t916;
    *(uint8_t*)0x7fff001fed5b = t917;
    *(uint8_t*)0x7fff001fed5a = t918;
    *(uint8_t*)0x7fff001fed59 = t919;
    *(uint64_t*)0x7fff001fed58 = v8231;

    // 0x180f97658: mov qword ptr [rbp - 0x110], r8
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x1;
    *(uint8_t*)0x7fff001fed23 = 0x7f;
    *(uint8_t*)0x7fff001fed22 = 0xff;
    *(uint8_t*)0x7fff001fed21 = 0xb6;
    *(uint64_t*)0x7fff001fed20 = v8244;

    // 0x180f97664: mov qword ptr [rbp - 0xa0], r8
    *(uint8_t*)0x7fff001fed97 = t920;
    *(uint8_t*)0x7fff001fed96 = t921;
    *(uint8_t*)0x7fff001fed95 = t922;
    *(uint8_t*)0x7fff001fed94 = t923;
    *(uint8_t*)0x7fff001fed93 = t924;
    *(uint8_t*)0x7fff001fed92 = t925;
    *(uint8_t*)0x7fff001fed91 = t926;
    *(uint64_t*)0x7fff001fed90 = v8257;

    // 0x180f97673: mov qword ptr [rbp - 0xe8], r8
    *(uint8_t*)0x7fff001fed4f = t927;
    *(uint8_t*)0x7fff001fed4e = t928;
    *(uint8_t*)0x7fff001fed4d = t929;
    *(uint8_t*)0x7fff001fed4c = t930;
    *(uint8_t*)0x7fff001fed4b = t931;
    *(uint8_t*)0x7fff001fed4a = t932;
    *(uint8_t*)0x7fff001fed49 = t933;
    *(uint64_t*)0x7fff001fed48 = v8270;

    // 0x180f97682: mov qword ptr [rbp - 0xf8], r8
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x1;
    *(uint8_t*)0x7fff001fed3b = 0x80;
    *(uint8_t*)0x7fff001fed3a = 0x29;
    *(uint8_t*)0x7fff001fed39 = 0x1f;
    *(uint64_t*)0x7fff001fed38 = v8283;

    // 0x180f97691: mov qword ptr [rbp - 0x90], r8
    *(uint8_t*)0x7fff001feda7 = t934;
    *(uint8_t*)0x7fff001feda6 = t935;
    *(uint8_t*)0x7fff001feda5 = t936;
    *(uint8_t*)0x7fff001feda4 = t937;
    *(uint8_t*)0x7fff001feda3 = t938;
    *(uint8_t*)0x7fff001feda2 = t939;
    *(uint8_t*)0x7fff001feda1 = t940;
    *(uint64_t*)0x7fff001feda0 = v8296;

    // 0x180f976a0: mov qword ptr [rbp - 0x100], r8
    *(uint8_t*)0x7fff001fed37 = t941;
    *(uint8_t*)0x7fff001fed36 = t942;
    *(uint8_t*)0x7fff001fed35 = t943;
    *(uint8_t*)0x7fff001fed34 = t944;
    *(uint8_t*)0x7fff001fed33 = t945;
    *(uint8_t*)0x7fff001fed32 = t946;
    *(uint8_t*)0x7fff001fed31 = t947;
    *(uint64_t*)0x7fff001fed30 = v8309;

    // 0x180f976af: mov qword ptr [rbp - 0x40], r8
    *(uint8_t*)0x7fff001fedf7 = t948;
    *(uint8_t*)0x7fff001fedf6 = t949;
    *(uint8_t*)0x7fff001fedf5 = t950;
    *(uint8_t*)0x7fff001fedf4 = t951;
    *(uint8_t*)0x7fff001fedf3 = t952;
    *(uint8_t*)0x7fff001fedf2 = t953;
    *(uint8_t*)0x7fff001fedf1 = t954;
    *(uint64_t*)0x7fff001fedf0 = v8322;

    // 0x180f976bb: mov qword ptr [rbp - 0x108], r8
    *(uint8_t*)0x7fff001fed2f = t955;
    *(uint8_t*)0x7fff001fed2e = t956;
    *(uint8_t*)0x7fff001fed2d = t957;
    *(uint8_t*)0x7fff001fed2c = t958;
    *(uint8_t*)0x7fff001fed2b = t959;
    *(uint8_t*)0x7fff001fed2a = t960;
    *(uint8_t*)0x7fff001fed29 = t961;
    *(uint64_t*)0x7fff001fed28 = v8335;

    // 0x180f976ca: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = t962;
    *(uint8_t*)0x7fff001fedfe = t963;
    *(uint8_t*)0x7fff001fedfd = t964;
    *(uint8_t*)0x7fff001fedfc = t965;
    *(uint8_t*)0x7fff001fedfb = t966;
    *(uint8_t*)0x7fff001fedfa = t967;
    *(uint8_t*)0x7fff001fedf9 = t968;
    *(uint64_t*)0x7fff001fedf8 = v8348;

    // 0x180f977b5: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v8216;

    // 0x180f977d1: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v8650;

    // 0x180f977df: mov qword ptr [rbp - 0xf0], r12
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x7f;
    *(uint8_t*)0x7fff001fed44 = 0xff;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x1f;
    *(uint8_t*)0x7fff001fed41 = 0xee;
    *(uint64_t*)0x7fff001fed40 = v7903;

    // 0x180f977ec: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint64_t*)0x7fff001fee08 = v8685;

    // 0x180f97808: cmp rcx, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x180f97812: cmp r8, 8
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f97852: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v8866;

    // 0x180f9786b: mov qword ptr [rbp - 0x88], r13
    *(uint8_t*)0x7fff001fedaf = 0x4b;
    *(uint8_t*)0x7fff001fedae = 0x17;
    *(uint8_t*)0x7fff001fedad = 0xdf;
    *(uint8_t*)0x7fff001fedac = 0x72;
    *(uint8_t*)0x7fff001fedab = 0xb0;
    *(uint8_t*)0x7fff001fedaa = 0x8d;
    *(uint8_t*)0x7fff001feda9 = 0xc7;
    *(uint64_t*)0x7fff001feda8 = v8024;

    // 0x180f9787f: cmp r13, rsi
    *(bytes<0>*)<sym> = 0xc5ba4a8e0e83cecf;

    // 0x180f97892: cmp r13, rsi
    *(bytes<0>*)<sym> = 0xc5ba4a8e0e83ced0;

    // 0x180f97899: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v8946;

    // 0x180f978a4: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v8961;

    // 0x180f978b3: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v8982;

    // 0x180f978be: mov qword ptr [rbp - 0x50], r14
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v8995;

    // 0x180f978d7: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v9020;

    // 0x180f978f5: cmp rcx, rax
    *(bytes<0>*)<sym> = v9054;

    // 0x180f97903: mov qword ptr [rbp - 0x58], r14
    *(uint64_t*)0x7fff001fedd8 = v9091;

    // 0x180f9790a: mov qword ptr [rbp - 0x78], r12
    *(uint64_t*)0x7fff001fedb8 = v8730;

    // 0x180f979a7: cmp r10, r8
    *(bytes<0>*)<sym> = v9150;

    // 0x180f979d5: cmp r13, r8
    *(bytes<0>*)<sym> = v9266;

    // 0x180f979db: cmp r14, r13
    *(bytes<0>*)<sym> = v9273;

    // 0x180f979f1: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v9462;

    // 0x180f979fd: mov qword ptr [rbp - 0xc0], rbx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v9494;

    // 0x180f97a08: mov qword ptr [rbp - 0xc8], r12
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v9513;

    // 0x180f97a20: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v9535;

    // 0x180f97a29: cmp rbx, rcx
    *(bytes<0>*)<sym> = v9494;

    // 0x180f97a30: mov dword ptr [rbp - 0x7c], edi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint32_t*)0x7fff001fedb4 = 0x0;

    // 0x180f97a3e: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v9587;

    // 0x180f97a42: cmp rcx, 2
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f97a4a: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v9615;

    // 0x180f97b59: mov dword ptr [rbp - 0x28], ebx
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint32_t*)0x7fff001fee08 = 0x1;

    // 0x180f97b94: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v10041;

    // 0x180f97b9c: lea r15d, [r12 + 0x30]
    *(bytes<0>*)<sym> = t969;

    // 0x180f97ba6: and r15d, ebx
    *(bytes<0>*)<sym> = t970;

    // 0x180f97bb2: cmp r15d, 0x30
    *(bytes<0>*)<sym> = t971;

    // 0x180f97bb9: lea esi, [rdx + rax]
    *(bytes<0>*)<sym> = t972;

    // 0x180f97bcd: test esi, 0xfffffff
    *(bytes<0>*)<sym> = t973;

    // 0x180f97bdc: movzx edx, dl
    *(bytes<0>*)<sym> = t974;
    *(bytes<0>*)<sym> = t975;

    // 0x180f97c0e: lea edi, [r12 + 0x38]
    *(bytes<0>*)<sym> = t976;

    // 0x180f97c13: and edi, ebx
    *(bytes<0>*)<sym> = t977;

    // 0x180f97c17: cmp edi, 0x38
    *(bytes<0>*)<sym> = t978;

    // 0x180f97c1d: lea esi, [rdx + rax]
    *(bytes<0>*)<sym> = t979;

    // 0x180f97c2a: test esi, 0xfffffff
    *(bytes<0>*)<sym> = t980;

    // 0x180f97c39: movzx edx, dl
    *(bytes<0>*)<sym> = t981;
    *(bytes<0>*)<sym> = t982;

    // 0x180f97c46: lea esi, [r12 + 0x40]
    *(bytes<0>*)<sym> = t983;

    // 0x180f97c55: and esi, ebx
    *(bytes<0>*)<sym> = t984;

    // 0x180f97c59: cmp esi, 0x40
    *(bytes<0>*)<sym> = t985;

    // 0x180f97c5f: add eax, edx
    *(bytes<0>*)<sym> = t986;

    // 0x180f97c6b: test eax, 0xfffffff
    *(bytes<0>*)<sym> = t987;

    // 0x180f97c77: movzx eax, dl
    *(bytes<0>*)<sym> = t988;
    *(bytes<0>*)<sym> = t989;

    // 0x180f97d7e: mov qword ptr [r9 + r15], rcx
    *(uint8_t*)0x7fff001fed17 = t990;
    *(uint8_t*)0x7fff001fed16 = t991;
    *(uint8_t*)0x7fff001fed15 = t992;
    *(uint8_t*)0x7fff001fed14 = t993;
    *(uint8_t*)0x7fff001fed13 = t994;
    *(uint8_t*)0x7fff001fed12 = t995;
    *(uint8_t*)0x7fff001fed11 = t996;
    *(uint64_t*)0x7fff001fed10 = v10696;

    // 0x180f97dae: mov qword ptr [r10 + rdi], rcx
    *(uint8_t*)0x7fff001fed17 = t997;
    *(uint8_t*)0x7fff001fed16 = t998;
    *(uint8_t*)0x7fff001fed15 = t999;
    *(uint8_t*)0x7fff001fed14 = t1000;
    *(uint8_t*)0x7fff001fed13 = t1001;
    *(uint8_t*)0x7fff001fed12 = t1002;
    *(uint8_t*)0x7fff001fed11 = t1003;
    *(uint64_t*)0x7fff001fed10 = v10751;

    // 0x180f97dc8: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x7ae0afec2f2faeed;

    // 0x180f97dfe: movups xmmword ptr [r8 + rsi], xmm0
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint8_t*)0x7fff001fed18 = 0x0;
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint128_t*)0x7fff001fed10 = 0x0;

    // 0x180f97e06: mov qword ptr [rbp - 0x40], r14
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v10864;

    // 0x180f97eaf: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v11054;

    // 0x180f97efb: cmp r14, rcx
    *(bytes<0>*)<sym> = t1004;

    // 0x180f97f2f: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v11206;

    // 0x180f97f3d: mov qword ptr [rbp - 0x68], r10
    *(uint8_t*)0x7fff001fedcf = t1005;
    *(uint8_t*)0x7fff001fedce = t1006;
    *(uint8_t*)0x7fff001fedcd = t1007;
    *(uint8_t*)0x7fff001fedcc = t1008;
    *(uint8_t*)0x7fff001fedcb = t1009;
    *(uint8_t*)0x7fff001fedca = t1010;
    *(uint8_t*)0x7fff001fedc9 = t1011;
    *(uint64_t*)0x7fff001fedc8 = v11237;

    // 0x180f98076: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v11604;

    // 0x180f980cb: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v11719;

    // 0x180f980d2: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v11734;

    // 0x180f980d9: mov qword ptr [rbp - 0x60], r8
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v11717;

    // 0x180f98113: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v11813;

    // 0x180f9811d: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0xf4;
    *(uint8_t*)0x7fff001fedee = 0x24;
    *(uint8_t*)0x7fff001feded = 0x7a;
    *(uint8_t*)0x7fff001fedec = 0x35;
    *(uint8_t*)0x7fff001fedeb = 0xad;
    *(uint8_t*)0x7fff001fedea = 0xa;
    *(uint8_t*)0x7fff001fede9 = 0xb5;
    *(uint64_t*)0x7fff001fede8 = v11832;

    // 0x180f98144: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f9814b: cmp rdx, rax
    *(bytes<0>*)<sym> = v11890;

    // 0x180f98186: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe01;

    // 0x180f98198: cmp rcx, r9
    *(bytes<0>*)<sym> = v11980;

    // 0x180f98244: and esi, 0x8a58f1d
    *(bytes<0>*)<sym> = t1012;

    // 0x180f9824a: cmp r14, rdi
    *(bytes<0>*)<sym> = t1013;

    // 0x180f9824d: adc ecx, 0
    *(bytes<0>*)<sym> = t1014;

    // 0x180f98253: cmp r14, rax
    *(bytes<0>*)<sym> = t1015;

    // 0x180f98256: sbb ecx, esi
    *(bytes<0>*)<sym> = t1016;

    // 0x180f98258: add ecx, 0x452c78e
    *(bytes<0>*)<sym> = t1017;

    // 0x180f982e2: cmp rcx, qword ptr [rbp - 0xd0]
    *(bytes<0>*)<sym> = v12475;

    // 0x180f9841c: mov edx, r14d
    *(bytes<0>*)<sym> = t1018;

    // 0x180f98424: and edx, edi
    *(bytes<0>*)<sym> = t1019;

    // 0x180f98426: lea ecx, [r14 + 8]
    *(bytes<0>*)<sym> = t1020;

    // 0x180f9842a: and ecx, edi
    *(bytes<0>*)<sym> = t1021;

    // 0x180f98436: mov r14d, esi
    *(bytes<0>*)<sym> = t1022;

    // 0x180f98439: and r14d, edi
    *(bytes<0>*)<sym> = t1023;

    // 0x180f9843c: cmp ecx, edx
    *(bytes<0>*)<sym> = t1024;

    // 0x180f9843e: adc esi, 0
    *(bytes<0>*)<sym> = t1025;

    // 0x180f98441: and edi, esi
    *(bytes<0>*)<sym> = t1026;

    // 0x180f9844e: cmp edi, r14d
    *(bytes<0>*)<sym> = t1027;

    // 0x180f9845c: mov qword ptr [rdx], r14
    *(uint8_t*)0x7fff001fee47 = 0xf4;
    *(uint8_t*)0x7fff001fee46 = 0x24;
    *(uint8_t*)0x7fff001fee45 = 0x7a;
    *(uint8_t*)0x7fff001fee44 = 0x35;
    *(uint8_t*)0x7fff001fee43 = 0xad;
    *(uint8_t*)0x7fff001fee42 = 0xa;
    *(uint8_t*)0x7fff001fee41 = 0xb5;
    *(uint64_t*)0x7fff001fee40 = v13006;

    // 0x180f9845f: mov qword ptr [rdx + 0x38], r9
    *(uint8_t*)0x7fff001fee7f = t1028;
    *(uint8_t*)0x7fff001fee7e = t1029;
    *(uint8_t*)0x7fff001fee7d = t1030;
    *(uint8_t*)0x7fff001fee7c = t1031;
    *(uint8_t*)0x7fff001fee7b = t1032;
    *(uint8_t*)0x7fff001fee7a = t1033;
    *(uint8_t*)0x7fff001fee79 = t1034;
    *(uint64_t*)0x7fff001fee78 = v12111;

    // 0x180f98463: mov qword ptr [rdx + 0x78], r15
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint64_t*)0x7fff001feeb8 = v12404;

    // 0x180f98467: mov qword ptr [rdx + 0x80], r11
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint64_t*)0x7fff001feec0 = v12652;

    // 0x180f9846e: mov qword ptr [rdx + 0xc8], r10
    *(uint8_t*)0x7fff001fef0f = 0x0;
    *(uint8_t*)0x7fff001fef0e = 0x0;
    *(uint8_t*)0x7fff001fef0d = 0x0;
    *(uint8_t*)0x7fff001fef0c = 0x1;
    *(uint8_t*)0x7fff001fef0b = 0x80;
    *(uint8_t*)0x7fff001fef0a = 0x29;
    *(uint8_t*)0x7fff001fef09 = 0x1f;
    *(uint64_t*)0x7fff001fef08 = v12769;

    // 0x180f98475: mov qword ptr [rdx + 0x120], rbx
    *(uint8_t*)0x7fff001fef67 = t1035;
    *(uint8_t*)0x7fff001fef66 = t1036;
    *(uint8_t*)0x7fff001fef65 = t1037;
    *(uint8_t*)0x7fff001fef64 = t1038;
    *(uint8_t*)0x7fff001fef63 = t1039;
    *(uint8_t*)0x7fff001fef62 = t1040;
    *(uint8_t*)0x7fff001fef61 = t1041;
    *(uint64_t*)0x7fff001fef60 = v12796;

    // 0x180f98480: mov qword ptr [rdx + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t1042;
    *(uint8_t*)0x7fff001fefb6 = t1043;
    *(uint8_t*)0x7fff001fefb5 = t1044;
    *(uint8_t*)0x7fff001fefb4 = t1045;
    *(uint8_t*)0x7fff001fefb3 = t1046;
    *(uint8_t*)0x7fff001fefb2 = t1047;
    *(uint8_t*)0x7fff001fefb1 = t1048;
    *(uint64_t*)0x7fff001fefb0 = v12894;

    // 0x180f98497: movzx eax, r13b
    *(bytes<0>*)<sym> = t1049;
    *(bytes<0>*)<sym> = t1050;

    // 0x180f98506: mov qword ptr [r11 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t1051;
    *(uint8_t*)0x7fff001fefde = t1052;
    *(uint8_t*)0x7fff001fefdd = t1053;
    *(uint8_t*)0x7fff001fefdc = t1054;
    *(uint8_t*)0x7fff001fefdb = t1055;
    *(uint8_t*)0x7fff001fefda = t1056;
    *(uint8_t*)0x7fff001fefd9 = t1057;
    *(uint64_t*)0x7fff001fefd8 = v13232;

    // 0x180f98527: mov qword ptr [r11 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v13265;

    // 0x1803f04b5: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0x4;
    *(uint64_t*)0x7fff001fee38 = 0x1803f04ba;

    // 0x1803f04c2: call 0x180185a90
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3f;
    *(uint8_t*)0x7fff001feff9 = 0x4;
    *(uint64_t*)0x7fff001feff8 = 0x1803f04c7;

    // 0x180185a90: push r15
    *(uint8_t*)0x7fff001feff7 = t1058;
    *(uint8_t*)0x7fff001feff6 = t1059;
    *(uint8_t*)0x7fff001feff5 = t1060;
    *(uint8_t*)0x7fff001feff4 = t1061;
    *(uint8_t*)0x7fff001feff3 = t1062;
    *(uint8_t*)0x7fff001feff2 = t1063;
    *(uint8_t*)0x7fff001feff1 = t1064;
    *(uint64_t*)0x7fff001feff0 = v13496;

    // 0x180185a92: push r14
    *(uint8_t*)0x7fff001fefef = t1065;
    *(uint8_t*)0x7fff001fefee = t1066;
    *(uint8_t*)0x7fff001fefed = t1067;
    *(uint8_t*)0x7fff001fefec = t1068;
    *(uint8_t*)0x7fff001fefeb = t1069;
    *(uint8_t*)0x7fff001fefea = t1070;
    *(uint8_t*)0x7fff001fefe9 = t1071;
    *(uint64_t*)0x7fff001fefe8 = v13500;

    // 0x180185a94: push r12
    *(uint8_t*)0x7fff001fefe7 = t1072;
    *(uint8_t*)0x7fff001fefe6 = t1073;
    *(uint8_t*)0x7fff001fefe5 = t1074;
    *(uint8_t*)0x7fff001fefe4 = t1075;
    *(uint8_t*)0x7fff001fefe3 = t1076;
    *(uint8_t*)0x7fff001fefe2 = t1077;
    *(uint8_t*)0x7fff001fefe1 = t1078;
    *(uint64_t*)0x7fff001fefe0 = v13510;

    // 0x180185a96: push rsi
    *(uint8_t*)0x7fff001fefdf = t1079;
    *(uint8_t*)0x7fff001fefde = t1080;
    *(uint8_t*)0x7fff001fefdd = t1081;
    *(uint8_t*)0x7fff001fefdc = t1082;
    *(uint8_t*)0x7fff001fefdb = t1083;
    *(uint8_t*)0x7fff001fefda = t1084;
    *(uint8_t*)0x7fff001fefd9 = t1085;
    *(uint64_t*)0x7fff001fefd8 = v13516;

    // 0x180185a97: push rdi
    *(uint8_t*)0x7fff001fefd7 = t1086;
    *(uint8_t*)0x7fff001fefd6 = t1087;
    *(uint8_t*)0x7fff001fefd5 = t1088;
    *(uint8_t*)0x7fff001fefd4 = t1089;
    *(uint8_t*)0x7fff001fefd3 = t1090;
    *(uint8_t*)0x7fff001fefd2 = t1091;
    *(uint8_t*)0x7fff001fefd1 = t1092;
    *(uint64_t*)0x7fff001fefd0 = v13474;

    // 0x180185a98: push rbx
    *(uint8_t*)0x7fff001fefcf = t1093;
    *(uint8_t*)0x7fff001fefce = t1094;
    *(uint8_t*)0x7fff001fefcd = t1095;
    *(uint8_t*)0x7fff001fefcc = t1096;
    *(uint8_t*)0x7fff001fefcb = t1097;
    *(uint8_t*)0x7fff001fefca = t1098;
    *(uint8_t*)0x7fff001fefc9 = t1099;
    *(uint64_t*)0x7fff001fefc8 = v13508;

    // 0x180185b75: call r9
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x1;
    *(uint8_t*)0x7fff001fef9b = 0x80;
    *(uint8_t*)0x7fff001fef9a = 0x18;
    *(uint8_t*)0x7fff001fef99 = 0x5b;
    *(uint64_t*)0x7fff001fef98 = 0x180185b78;

    // 0xc81c892fb47e0086: add byte ptr [rax], al
    *(uint8_t*)0x0 = 0x0;
```
