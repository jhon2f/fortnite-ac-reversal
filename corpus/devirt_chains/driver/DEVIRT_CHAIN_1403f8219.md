# Devirtualized pseudocode — chain driver_1403f8219

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403f8219` |
| seed | `0xd0fec156d999a65a` |
| insns_emulated | `3560` |
| expected_insns | `991` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x4650545b62922f14` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 939 |
| raw mem_writes | 6163 |
| stmts after lifting | 2172 |
| constant-only writes before fold | 1069 |
| constant-only writes after fold  | 1069 |
| byte-stores coalesced | 106 |
| stmts killed by DCE | 509 |
| CSE duplicate RHS avoided | 91 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.62 |

## Final register state (meta.final_regs)

```
   rax = 0x4650545b62921b7e
   rcx = 0x1400c65bf
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x4650545b62922f16
```

## CSE common sub-expressions

```
    t1 = zext<?>(v3707)
    t2 = concat(extract<63:8>(v3708), (extract<7:0>(v3705) >> 0x5))
    t3 = zext<?>(v3717)
    t4 = concat(extract<63:8>(v3718), (extract<7:0>((0x19 + v3705)) & 0x1f))
    t5 = concat(extract<63:8>(v3708), (((extract<7:0>(v3705) >> 0x5) + 0xff) + zext<?>(v3729)))
    t6 = zext<?>(v3744)
    t7 = (v3749 ^ v3747)
    t8 = (v3751 * v3747)
    t9 = (v3762 >> 0x3c)
   t10 = (v3771 >> 0x20)
   t11 = (v3773 >> (zext<64>(extract<7:0>(v3764)) & 0x3f))
   t12 = (v3780 ^ v3758)
   t13 = (v3787 * v3747)
   t14 = (v3800 ^ v3798)
   t15 = (v3802 * v3798)
   t16 = (v3813 >> 0x3c)
   t17 = (v3822 >> 0x20)
   t18 = (v3824 >> (zext<64>(extract<7:0>(v3815)) & 0x3f))
   t19 = (v3831 ^ v3809)
   t20 = (v3838 * v3798)
   t21 = (v3845 ^ v3794)
   t22 = (v3856 ^ v3849)
   t23 = (v3867 ^ v3865)
   t24 = (v3869 * v3865)
   t25 = (v3880 >> 0x3c)
   t26 = (v3900 >> 0x20)
   t27 = (v3902 >> (zext<64>(extract<7:0>(v3882)) & 0x3f))
   t28 = (v3909 ^ v3876)
   t29 = (v3916 * v3865)
   t30 = (v3923 ^ v3794)
   t31 = (v3934 ^ v3927)
   t32 = (v3745 ^ v3943)
   t33 = (v3945 * v3943)
   t34 = (v3956 >> 0x3c)
   t35 = (v3965 >> 0x20)
   t36 = (v3967 >> (zext<64>(extract<7:0>(v3958)) & 0x3f))
   t37 = (v3936 | v3858)
   t38 = (v3974 ^ v3952)
   t39 = (v3988 * v3943)
   t40 = (v3995 ^ v3794)
   t41 = (v4006 ^ v3999)
   t42 = concat(extract<63:8>(v3708), ((((extract<7:0>(v3705) >> 0x5) + 0xff) + zext<?>(v3729)) & 0x4))
   t43 = concat(extract<63:8>(v3708), (((((extract<7:0>(v3705) >> 0x5) + 0xff) + zext<?>(v3729)) & 0x4) >> 0x2))
   t44 = zext<?>(v4029)
   t45 = zext<?>(v4032)
   t46 = concat(extract<63:8>(v4040), (extract<7:0>(v4032) ^ (((((extract<7:0>(v3705) >> 0x5) + 0xff) + zext<?>(v3729)) & 0x4) >> 0x2)))
   t47 = concat(extract<63:8>(v4040), ((extract<7:0>(v4032) ^ (((((extract<7:0>(v3705) >> 0x5) + 0xff) + zext<?>(v3729)) & 0x4) >> 0x2)) & extract<7:0>(v4032)))
   t48 = concat(extract<63:8>(v4040), (((extract<7:0>(v4032) ^ (((((extract<7:0>(v3705) >> 0x5) + 0xff) + zext<?>(v3729)) & 0x4) >> 0x2)) & extract<7:0>(v4032)) ^ (((((extract<7:0>(v3705) >> 0x5) + 0xff) + zext<?>(v3729)) & 0x4) >> 0x2)))
   t49 = (v4008 | v3981)
   t50 = concat(extract<63:8>(v4040), ~((((extract<7:0>(v4032) ^ (((((extract<7:0>(v3705) >> 0x5) + 0xff) + zext<?>(v3729)) & 0x4) >> 0x2)) & extract<7:0>(v4032)) ^ (((((extract<7:0>(v3705) >> 0x5) + 0xff) + zext<?>(v3729)) & 0x4) >> 0x2))))
   t51 = concat(extract<63:8>(v4063), ((v4068 == 0) ? 0x1 : 0x0))
   t52 = concat(extract<63:8>(v4063), (((v4068 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v4032) ^ (((((extract<7:0>(v3705) >> 0x5) + 0xff) + zext<?>(v3729)) & 0x4) >> 0x2)) & extract<7:0>(v4032)) ^ (((((extract<7:0>(v3705) >> 0x5) + 0xff) + zext<?>(v3729)) & 0x4) >> 0x2)))))
   t53 = concat(extract<63:8>(v4081), (extract<7:0>(v4032) ^ (((v4068 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v4032) ^ (((((extract<7:0>(v3705) >> 0x5) + 0xff) + zext<?>(v3729)) & 0x4) >> 0x2)) & extract<7:0>(v4032)) ^ (((((extract<7:0>(v3705) >> 0x5) + 0xff) + zext<?>(v3729)) & 0x4) >> 0x2))))))
   t54 = concat(extract<63:8>(v4081), ((extract<7:0>(v4032) ^ (((v4068 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v4032) ^ (((((extract<7:0>(v3705) >> 0x5) + 0xff) + zext<?>(v3729)) & 0x4) >> 0x2)) & extract<7:0>(v4032)) ^ (((((extract<7:0>(v3705) >> 0x5) + 0xff) + zext<?>(v3729)) & 0x4) >> 0x2))))) & extract<7:0>(v4032)))
   t55 = concat(extract<63:8>(v4081), (((extract<7:0>(v4032) ^ (((v4068 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v4032) ^ (((((extract<7:0>(v3705) >> 0x5) + 0xff) + zext<?>(v3729)) & 0x4) >> 0x2)) & extract<7:0>(v4032)) ^ (((((extract<7:0>(v3705) >> 0x5) + 0xff) + zext<?>(v3729)) & 0x4) >> 0x2))))) & extract<7:0>(v4032)) ^ (((v4068 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v4032) ^ (((((extract<7:0>(v3705) >> 0x5) + 0xff) + zext<?>(v3729)) & 0x4) >> 0x2)) & extract<7:0>(v4032)) ^ (((((extract<7:0>(v3705) >> 0x5) + 0xff) + zext<?>(v3729)) & 0x4) >> 0x2))))))
   t56 = zext<?>(v4105)
   t57 = zext<?>(v4119)
   t58 = (v4120 * v3697)
   t59 = (v4131 + v4127)
   t60 = (v4139 + 0xffffffffffffff50)
   t61 = (v5026 ^ v5022)
   t62 = (v5028 * v5022)
   t63 = (v5039 >> 0x3c)
   t64 = (v5048 >> 0x20)
   t65 = (v5050 >> (zext<64>(extract<7:0>(v5041)) & 0x3f))
   t66 = (v5066 ^ v5064)
   t67 = (v5070 * v5064)
   t68 = (v5081 >> 0x3c)
   t69 = (v5090 >> 0x20)
   t70 = (v5092 >> (zext<64>(extract<7:0>(v5083)) & 0x3f))
   t71 = (v5057 ^ v5035)
   t72 = (v5106 * v5022)
   t73 = (v5099 ^ v5077)
   t74 = (v5117 * v5064)
   t75 = (v5124 ^ v5113)
   t76 = (v5135 ^ v5128)
   t77 = (v5146 ^ v5144)
   t78 = (v5148 * v5144)
   t79 = (v5159 >> 0x3c)
   t80 = (v5168 >> 0x20)
   t81 = (v5170 >> (zext<64>(extract<7:0>(v5161)) & 0x3f))
   t82 = (v5177 ^ v5155)
   t83 = (v5184 * v5144)
   t84 = (v5191 ^ v5113)
   t85 = (v5202 ^ v5195)
   t86 = (v5204 | v5137)
   t87 = concat(0x0, ((v5269 == 1) ? 0x1 : 0x0))
   t88 = (v5275 ^ v5273)
   t89 = (v5277 * v5273)
   t90 = (v5288 >> 0x3c)
   t91 = (v5297 >> 0x20)
   t92 = (v5299 >> (zext<64>(extract<7:0>(v5290)) & 0x3f))
   t93 = (v5306 ^ v5284)
   t94 = (v5313 * v5273)
   t95 = concat(0x0, (0x1 & ((v5269 == 1) ? 0x1 : 0x0)))
   t96 = (v5320 ^ v5113)
   t97 = concat(0x0, ((v5348 == 1) ? 0x1 : 0x0))
   t98 = zext<?>(v5355)
   t99 = zext<?>(v5358)
  t100 = (v5368 ^ v5366)
  t101 = (v5370 * v5366)
  t102 = (v5381 >> 0x3c)
  t103 = (v5390 >> 0x20)
  t104 = (v5392 >> (zext<64>(extract<7:0>(v5383)) & 0x3f))
  t105 = (v5399 ^ v5377)
  t106 = (v5406 * v5366)
  t107 = (v5413 ^ v5113)
  t108 = (v5417 - v5424)
  t109 = (v5440 + v5432)
  t110 = (v5442 * v5359)
  t111 = (v5469 ^ v5465)
  t112 = (v5471 * v5465)
  t113 = (v5482 >> 0x3c)
  t114 = (v5491 >> 0x20)
  t115 = (v5493 >> (zext<64>(extract<7:0>(v5484)) & 0x3f))
  t116 = (v5450 + v5424)
  t117 = (v5500 ^ v5478)
  t118 = (v5515 * v5465)
  t119 = (v5528 ^ v5526)
  t120 = (v5530 * v5526)
  t121 = (v5541 >> 0x3c)
  t122 = (v5550 >> 0x20)
  t123 = (v5552 >> (zext<64>(extract<7:0>(v5543)) & 0x3f))
  t124 = (v5559 ^ v5537)
  t125 = (v5566 * v5526)
  t126 = (v5522 ^ v5573)
  t127 = (v5584 ^ v5577)
  t128 = (v5595 ^ v5593)
  t129 = (v5597 * v5593)
  t130 = (v5608 >> 0x3c)
  t131 = (v5617 >> 0x20)
  t132 = (v5619 >> (zext<64>(extract<7:0>(v5610)) & 0x3f))
  t133 = (v5626 ^ v5604)
  t134 = (v5633 * v5593)
  t135 = (v5640 ^ v5573)
  t136 = (v5653 ^ v5651)
  t137 = (v5655 * v5651)
  t138 = (v5666 >> 0x3c)
  t139 = (v5675 >> 0x20)
  t140 = (v5677 >> (zext<64>(extract<7:0>(v5668)) & 0x3f))
  t141 = (v5691 ^ v5644)
  t142 = (v5693 | v5586)
  t143 = (v5684 ^ v5662)
  t144 = (v5707 * v5651)
  t145 = (v5714 ^ v5573)
  t146 = (v5725 ^ v5718)
  t147 = (v5745 - v5507)
  t148 = concat(extract<63:8>(v5774), 0x0)
  t149 = -(v5783)
  t150 = (v5785 + v5793)
  t151 = (v5795 + 0x57aab)
  t152 = (v5727 | v5700)
  t153 = concat(0x0, ((v5840 == 1) ? 0x1 : 0x0))
  t154 = (v5848 ^ v5846)
  t155 = (v5850 * v5846)
  t156 = (v5861 >> 0x3c)
  t157 = (v5870 >> 0x20)
  t158 = (v5872 >> (zext<64>(extract<7:0>(v5863)) & 0x3f))
  t159 = (v5879 ^ v5857)
  t160 = (v5904 * v5846)
  t161 = (v5911 ^ v5573)
  t162 = (v5915 - v5507)
  t163 = (v5946 + v5938)
  t164 = (v5507 + v2792)
  t165 = (v5980 + v5972)
  t166 = -(v6042)
  t167 = (v6032 + v6056)
  t168 = (v6078 + v6086)
  t169 = -(v6086)
  t170 = (v5359 * v6098)
  t171 = (v6090 + v6106)
  t172 = zext<?>(v6131)
  t173 = zext<?>(v6134)
  t174 = zext<?>(v6142)
  t175 = zext<?>(v6151)
  t176 = zext<?>(v6156)
  t177 = zext<?>(v6164)
  t178 = zext<?>(v6173)
  t179 = zext<?>(v6176)
  t180 = zext<?>(v6185)
  t181 = (v6193 >> 0x18)
  t182 = (v6202 >> 0x17)
  t183 = zext<?>(v6211)
  t184 = concat(0x0, ((v6228 == 1) ? 0x1 : 0x0))
  t185 = concat(0x0, (((~(v6245) & ~(v6249)) == 1) ? 0x1 : 0x0))
  t186 = zext<?>(v6253)
  t187 = zext<?>(v6256)
  t188 = zext<?>(v6267)
  t189 = zext<?>(v6275)
  t190 = zext<?>(v6284)
  t191 = zext<?>(v6293)
  t192 = (v6285 << 0x18)
  t193 = (v6186 | v6301)
  t194 = zext<?>(v6315)
  t195 = (v6318 >> 0x30)
  t196 = (v6129 >> 0x2f)
  t197 = zext<?>(v6334)
  t198 = concat(0x0, ((v6373 == 1) ? 0x1 : 0x0))
  t199 = zext<?>(v6377)
  t200 = concat(0x0, ((v6394 == 1) ? 0x1 : 0x0))
  t201 = zext<?>(v6402)
  t202 = zext<?>(v6410)
  t203 = zext<?>(v6419)
  t204 = concat(0x0, ((v6440 == 1) ? 0x1 : 0x0))
  t205 = zext<?>(v6444)
  t206 = concat(0x0, (((~(v6461) & ~(v6465)) == 1) ? 0x1 : 0x0))
  t207 = zext<?>(v6486)
  t208 = zext<?>(v6494)
  t209 = zext<?>(v6503)
  t210 = zext<?>(v6508)
  t211 = zext<?>(v6517)
  t212 = zext<?>(v6520)
  t213 = (v6529 & v6308)
  t214 = (v6521 << 0x30)
  t215 = (v6531 | v6538)
  t216 = (v6072 * v6552)
  t217 = (v6554 + v6098)
  t218 = (v6098 - v6552)
  t219 = (v6566 + v6545)
  t220 = (v6574 - v6582)
  t221 = (v6558 - v6582)
  t222 = (v6696 * v6698)
  t223 = (v6732 * v6698)
  t224 = (v6730 * v6698)
  t225 = (v6552 + v6750)
  t226 = (v6768 + v6750)
  t227 = (v6785 | v5232)
  t228 = (v6738 * v6787)
  t229 = (v6716 + v6794)
  t230 = (v6806 - v6794)
  t231 = (v6775 - v6794)
  t232 = (v6840 + v6832)
  t233 = concat(extract<63:8>(v6913), ~(v4104))
  t234 = concat(extract<63:8>(v6913), (~(v4104) | 0x1))
  t235 = (v6928 - v6926)
  t236 = zext<?>(v6939)
  t237 = (v7007 | v6787)
  t238 = (v7014 * v7001)
  t239 = (v7027 * v7025)
  t240 = (v7029 + v7003)
  t241 = (v7021 * v6997)
  t242 = (v7051 + v7041)
  t243 = (v7047 + v7041)
  t244 = (v7160 * v7141)
  t245 = (v7168 - v7162)
  t246 = (v7176 + v7184)
  t247 = (v7162 + v7150)
  t248 = (v7152 - v7162)
  t249 = (v6545 - v7277)
  t250 = zext<?>(v7310)
  t251 = (v7311 - v7313)
  t252 = (v7360 * v7350)
  t253 = (v7375 - v7367)
  t254 = (v7350 - v7367)
  t255 = (v7482 - v7484)
  t256 = (v7141 * v7486)
  t257 = (v7116 - v7484)
  t258 = (v7498 - v7494)
  t259 = (v7514 + v7506)
  t260 = (v7494 + v7484)
  t261 = (v7486 - v7494)
  t262 = (v7706 * v5359)
  t263 = (v7696 - v7714)
  t264 = (v7726 + v7718)
  t265 = (v7740 + v7746)
  t266 = (v7776 + v7774)
  t267 = (v7798 + v7714)
  t268 = (v7838 + v7830)
  t269 = (v7840 + v5994)
  t270 = extract<63:56>(v2048)
  t271 = extract<55:48>(v2048)
  t272 = extract<47:40>(v2048)
  t273 = extract<39:32>(v2048)
  t274 = extract<31:24>(v2048)
  t275 = extract<23:16>(v2048)
  t276 = extract<15:8>(v2048)
  t277 = extract<63:56>(v2050)
  t278 = extract<55:48>(v2050)
  t279 = extract<47:40>(v2050)
  t280 = extract<39:32>(v2050)
  t281 = extract<31:24>(v2050)
  t282 = extract<23:16>(v2050)
  t283 = extract<15:8>(v2050)
  t284 = extract<63:56>(v2054)
  t285 = extract<55:48>(v2054)
  t286 = extract<47:40>(v2054)
  t287 = extract<39:32>(v2054)
  t288 = extract<31:24>(v2054)
  t289 = extract<23:16>(v2054)
  t290 = extract<15:8>(v2054)
  t291 = extract<63:56>(v2058)
  t292 = extract<55:48>(v2058)
  t293 = extract<47:40>(v2058)
  t294 = extract<39:32>(v2058)
  t295 = extract<31:24>(v2058)
  t296 = extract<23:16>(v2058)
  t297 = extract<15:8>(v2058)
  t298 = extract<63:56>(v2056)
  t299 = extract<55:48>(v2056)
  t300 = extract<47:40>(v2056)
  t301 = extract<39:32>(v2056)
  t302 = extract<31:24>(v2056)
  t303 = extract<23:16>(v2056)
  t304 = extract<15:8>(v2056)
  t305 = extract<63:56>(v2051)
  t306 = extract<55:48>(v2051)
  t307 = extract<47:40>(v2051)
  t308 = extract<39:32>(v2051)
  t309 = extract<31:24>(v2051)
  t310 = extract<23:16>(v2051)
  t311 = extract<15:8>(v2051)
  t312 = extract<63:56>(v2053)
  t313 = extract<55:48>(v2053)
  t314 = extract<47:40>(v2053)
  t315 = extract<39:32>(v2053)
  t316 = extract<31:24>(v2053)
  t317 = extract<23:16>(v2053)
  t318 = extract<15:8>(v2053)
  t319 = extract<63:56>(v2055)
  t320 = extract<55:48>(v2055)
  t321 = extract<47:40>(v2055)
  t322 = extract<39:32>(v2055)
  t323 = extract<31:24>(v2055)
  t324 = extract<23:16>(v2055)
  t325 = extract<15:8>(v2055)
  t326 = extract<63:56>(v2057)
  t327 = extract<55:48>(v2057)
  t328 = extract<47:40>(v2057)
  t329 = extract<39:32>(v2057)
  t330 = extract<31:24>(v2057)
  t331 = extract<23:16>(v2057)
  t332 = extract<15:8>(v2057)
  t333 = extract<63:56>(v2403)
  t334 = extract<55:48>(v2403)
  t335 = extract<47:40>(v2403)
  t336 = extract<39:32>(v2403)
  t337 = extract<31:24>(v2403)
  t338 = extract<23:16>(v2403)
  t339 = extract<15:8>(v2403)
  t340 = extract<63:56>(v2059)
  t341 = extract<55:48>(v2059)
  t342 = extract<47:40>(v2059)
  t343 = extract<39:32>(v2059)
  t344 = extract<31:24>(v2059)
  t345 = extract<23:16>(v2059)
  t346 = extract<15:8>(v2059)
  t347 = extract<63:56>(v2049)
  t348 = extract<55:48>(v2049)
  t349 = extract<47:40>(v2049)
  t350 = extract<39:32>(v2049)
  t351 = extract<31:24>(v2049)
  t352 = extract<23:16>(v2049)
  t353 = extract<15:8>(v2049)
  t354 = extract<63:56>(v2805)
  t355 = extract<55:48>(v2805)
  t356 = extract<47:40>(v2805)
  t357 = extract<39:32>(v2805)
  t358 = extract<31:24>(v2805)
  t359 = extract<23:16>(v2805)
  t360 = extract<15:8>(v2805)
  t361 = extract<63:56>(v2818)
  t362 = extract<55:48>(v2818)
  t363 = extract<47:40>(v2818)
  t364 = extract<39:32>(v2818)
  t365 = extract<31:24>(v2818)
  t366 = extract<23:16>(v2818)
  t367 = extract<15:8>(v2818)
  t368 = extract<63:56>(v2933)
  t369 = extract<55:48>(v2933)
  t370 = extract<47:40>(v2933)
  t371 = extract<39:32>(v2933)
  t372 = extract<31:24>(v2933)
  t373 = extract<23:16>(v2933)
  t374 = extract<15:8>(v2933)
  t375 = extract<63:56>(v2966)
  t376 = extract<55:48>(v2966)
  t377 = extract<47:40>(v2966)
  t378 = extract<39:32>(v2966)
  t379 = extract<31:24>(v2966)
  t380 = extract<23:16>(v2966)
  t381 = extract<15:8>(v2966)
  t382 = extract<63:56>(v2992)
  t383 = extract<55:48>(v2992)
  t384 = extract<47:40>(v2992)
  t385 = extract<39:32>(v2992)
  t386 = extract<31:24>(v2992)
  t387 = extract<23:16>(v2992)
  t388 = extract<15:8>(v2992)
  t389 = extract<63:56>(v3020)
  t390 = extract<55:48>(v3020)
  t391 = extract<47:40>(v3020)
  t392 = extract<39:32>(v3020)
  t393 = extract<31:24>(v3020)
  t394 = extract<23:16>(v3020)
  t395 = extract<15:8>(v3020)
  t396 = extract<63:56>(v3033)
  t397 = extract<55:48>(v3033)
  t398 = extract<47:40>(v3033)
  t399 = extract<39:32>(v3033)
  t400 = extract<31:24>(v3033)
  t401 = extract<23:16>(v3033)
  t402 = extract<15:8>(v3033)
  t403 = extract<63:56>(v3046)
  t404 = extract<55:48>(v3046)
  t405 = extract<47:40>(v3046)
  t406 = extract<39:32>(v3046)
  t407 = extract<31:24>(v3046)
  t408 = extract<23:16>(v3046)
  t409 = extract<15:8>(v3046)
  t410 = extract<63:56>(v3059)
  t411 = extract<55:48>(v3059)
  t412 = extract<47:40>(v3059)
  t413 = extract<39:32>(v3059)
  t414 = extract<31:24>(v3059)
  t415 = extract<23:16>(v3059)
  t416 = extract<15:8>(v3059)
  t417 = extract<63:56>(v3072)
  t418 = extract<55:48>(v3072)
  t419 = extract<47:40>(v3072)
  t420 = extract<39:32>(v3072)
  t421 = extract<31:24>(v3072)
  t422 = extract<23:16>(v3072)
  t423 = extract<15:8>(v3072)
  t424 = extract<63:56>(v3018)
  t425 = extract<55:48>(v3018)
  t426 = extract<47:40>(v3018)
  t427 = extract<39:32>(v3018)
  t428 = extract<31:24>(v3018)
  t429 = extract<23:16>(v3018)
  t430 = extract<15:8>(v3018)
  t431 = extract<63:56>(v3428)
  t432 = extract<55:48>(v3428)
  t433 = extract<47:40>(v3428)
  t434 = extract<39:32>(v3428)
  t435 = extract<31:24>(v3428)
  t436 = extract<23:16>(v3428)
  t437 = extract<15:8>(v3428)
  t438 = extract<31:0>(v3705)
  t439 = extract<31:0>((0x19 + v3705))
  t440 = ((extract<7:0>((0x19 + v3705)) & 0x1f) - 0x19)
  t441 = extract<7:0>(v3705)
  t442 = zext<?>(v3743)
  t443 = (v4029 >> 0x7)
  t444 = (((extract<7:0>(v4032) ^ (((v4068 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v4032) ^ (((((extract<7:0>(v3705) >> 0x5) + 0xff) + zext<?>(v3729)) & 0x4) >> 0x2)) & extract<7:0>(v4032)) ^ (((((extract<7:0>(v3705) >> 0x5) + 0xff) + zext<?>(v3729)) & 0x4) >> 0x2))))) & extract<7:0>(v4032)) ^ (((v4068 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v4032) ^ (((((extract<7:0>(v3705) >> 0x5) + 0xff) + zext<?>(v3729)) & 0x4) >> 0x2)) & extract<7:0>(v4032)) ^ (((((extract<7:0>(v3705) >> 0x5) + 0xff) + zext<?>(v3729)) & 0x4) >> 0x2)))))
  t445 = zext<?>(v4104)
  t446 = extract<63:56>(v4106)
  t447 = extract<55:48>(v4106)
  t448 = extract<47:40>(v4106)
  t449 = extract<39:32>(v4106)
  t450 = extract<31:24>(v4105)
  t451 = extract<23:16>(v4105)
  t452 = extract<15:8>(v4105)
  t453 = (v4105 & 0x1)
  t454 = (v5333 - v5340)
  t455 = (0x1 & ((v5269 == 1) ? 0x1 : 0x0))
  t456 = zext<?>(v5354)
  t457 = (extract<31:0>(v5352) & v5355)
  t458 = extract<63:56>(v5359)
  t459 = extract<55:48>(v5359)
  t460 = extract<47:40>(v5359)
  t461 = extract<39:32>(v5359)
  t462 = extract<31:24>(v5358)
  t463 = extract<23:16>(v5358)
  t464 = extract<15:8>(v5358)
  t465 = extract<63:56>(v5994)
  t466 = extract<55:48>(v5994)
  t467 = extract<47:40>(v5994)
  t468 = extract<39:32>(v5994)
  t469 = extract<31:24>(v5994)
  t470 = extract<23:16>(v5994)
  t471 = extract<15:8>(v5994)
  t472 = extract<63:56>(v6106)
  t473 = extract<55:48>(v6106)
  t474 = extract<47:40>(v6106)
  t475 = extract<39:32>(v6106)
  t476 = extract<31:24>(v6106)
  t477 = extract<23:16>(v6106)
  t478 = extract<15:8>(v6106)
  t479 = extract<31:0>(v6129)
  t480 = (v6131 & 0x7cd721)
  t481 = (v6134 + v6134)
  t482 = extract<31:0>((0xfffffffffffcd721 + v5467))
  t483 = (v6151 & 0xffffff)
  t484 = -(v6142)
  t485 = extract<31:0>((v6165 + v5467))
  t486 = (v6173 + 0xfffcd721)
  t487 = (v6176 & 0xffffff)
  t488 = (extract<31:0>(v6204) & 0xff9144d7)
  t489 = (v6156 - 0xfcd721)
  t490 = (v6185 - v6156)
  t491 = extract<31:0>((v6234 + v6195))
  t492 = (v6253 + 0xffc8a26b)
  t493 = (v6256 & 0xffffff)
  t494 = (v6256 - v6211)
  t495 = (v6275 - extract<31:0>(v6251))
  t496 = (0xffffff & v6284)
  t497 = (extract<31:0>(v6327) & 0x3cd3)
  t498 = (v6315 & 0xffffff)
  t499 = (extract<31:0>(v6375) & extract<31:0>(v6234))
  t500 = (v6267 - 0xc8a26b)
  t501 = (extract<31:0>(v6400) | v6377)
  t502 = (v6211 + extract<31:0>(v6251))
  t503 = -(v6410)
  t504 = (v6419 & 0xffffff)
  t505 = (extract<31:0>(v6442) & extract<31:0>(v6251))
  t506 = (v6293 - v6267)
  t507 = (extract<31:0>(v6467) | v6444)
  t508 = (v6486 + v6334)
  t509 = (v6494 * 0xdd48881)
  t510 = (v6402 + extract<31:0>(v6320))
  t511 = extract<31:0>((v6504 + v6509))
  t512 = (v6517 + 0xffff9e69)
  t513 = extract<63:56>(v6670)
  t514 = extract<55:48>(v6670)
  t515 = extract<47:40>(v6670)
  t516 = extract<39:32>(v6670)
  t517 = extract<31:24>(v6670)
  t518 = extract<23:16>(v6670)
  t519 = extract<15:8>(v6670)
  t520 = extract<63:56>(v6660)
  t521 = extract<55:48>(v6660)
  t522 = extract<47:40>(v6660)
  t523 = extract<39:32>(v6660)
  t524 = extract<31:24>(v6660)
  t525 = extract<23:16>(v6660)
  t526 = extract<15:8>(v6660)
  t527 = extract<63:56>(v6894)
  t528 = extract<55:48>(v6894)
  t529 = extract<47:40>(v6894)
  t530 = extract<39:32>(v6894)
  t531 = extract<31:24>(v6894)
  t532 = extract<23:16>(v6894)
  t533 = extract<15:8>(v6894)
  t534 = (~(v4104) | 0x1)
  t535 = zext<?>(v6938)
  t536 = extract<63:56>(v6960)
  t537 = extract<55:48>(v6960)
  t538 = extract<47:40>(v6960)
  t539 = extract<39:32>(v6960)
  t540 = extract<31:24>(v6960)
  t541 = extract<23:16>(v6960)
  t542 = extract<15:8>(v6960)
  t543 = extract<63:56>(v7093)
  t544 = extract<55:48>(v7093)
  t545 = extract<47:40>(v7093)
  t546 = extract<39:32>(v7093)
  t547 = extract<31:24>(v7093)
  t548 = extract<23:16>(v7093)
  t549 = extract<15:8>(v7093)
  t550 = extract<63:56>(v7258)
  t551 = extract<55:48>(v7258)
  t552 = extract<47:40>(v7258)
  t553 = extract<39:32>(v7258)
  t554 = extract<31:24>(v7258)
  t555 = extract<23:16>(v7258)
  t556 = extract<15:8>(v7258)
  t557 = extract<63:56>(v7291)
  t558 = extract<55:48>(v7291)
  t559 = extract<47:40>(v7291)
  t560 = extract<39:32>(v7291)
  t561 = extract<31:24>(v7291)
  t562 = extract<23:16>(v7291)
  t563 = extract<15:8>(v7291)
  t564 = extract<31:0>(v2818)
  t565 = extract<63:56>(v7327)
  t566 = extract<55:48>(v7327)
  t567 = extract<47:40>(v7327)
  t568 = extract<39:32>(v7327)
  t569 = extract<31:24>(v7327)
  t570 = extract<23:16>(v7327)
  t571 = extract<15:8>(v7327)
  t572 = extract<63:56>(v7463)
  t573 = extract<55:48>(v7463)
  t574 = extract<47:40>(v7463)
  t575 = extract<39:32>(v7463)
  t576 = extract<31:24>(v7463)
  t577 = extract<23:16>(v7463)
  t578 = extract<15:8>(v7463)
  t579 = extract<63:56>(v7588)
  t580 = extract<55:48>(v7588)
  t581 = extract<47:40>(v7588)
  t582 = extract<39:32>(v7588)
  t583 = extract<31:24>(v7588)
  t584 = extract<23:16>(v7588)
  t585 = extract<15:8>(v7588)
  t586 = extract<7:0>(v7914)
  t587 = (0x2 * extract<7:0>(v7914))
  t588 = (0x3 * extract<7:0>(v7914))
  t589 = (0x4 * extract<7:0>(v7914))
  t590 = (0x5 * extract<7:0>(v7914))
  t591 = (0x6 * extract<7:0>(v7914))
  t592 = (0x7 * extract<7:0>(v7914))
  t593 = (0x8 * extract<7:0>(v7914))
  t594 = (0x9 * extract<7:0>(v7914))
  t595 = (0xa * extract<7:0>(v7914))
  t596 = (0xb * extract<7:0>(v7914))
  t597 = (0xc * extract<7:0>(v7914))
  t598 = (0xd * extract<7:0>(v7914))
  t599 = (0xe * extract<7:0>(v7914))
  t600 = (0xf * extract<7:0>(v7914))
  t601 = (0x10 * extract<7:0>(v7914))
  t602 = (0x11 * extract<7:0>(v7914))
  t603 = (0x12 * extract<7:0>(v7914))
  t604 = (0x13 * extract<7:0>(v7914))
  t605 = (0x14 * extract<7:0>(v7914))
  t606 = (0x15 * extract<7:0>(v7914))
  t607 = (0x16 * extract<7:0>(v7914))
  t608 = (0x17 * extract<7:0>(v7914))
  t609 = (0x18 * extract<7:0>(v7914))
  t610 = (0x19 * extract<7:0>(v7914))
  t611 = (0x1a * extract<7:0>(v7914))
  t612 = (0x1b * extract<7:0>(v7914))
  t613 = (0x1c * extract<7:0>(v7914))
  t614 = (0x1d * extract<7:0>(v7914))
  t615 = (0x1e * extract<7:0>(v7914))
  t616 = (0x1f * extract<7:0>(v7914))
  t617 = (0x20 * extract<7:0>(v7914))
  t618 = (0x21 * extract<7:0>(v7914))
  t619 = (0x22 * extract<7:0>(v7914))
  t620 = (0x23 * extract<7:0>(v7914))
  t621 = (0x24 * extract<7:0>(v7914))
  t622 = (0x25 * extract<7:0>(v7914))
  t623 = (0x26 * extract<7:0>(v7914))
  t624 = (0x27 * extract<7:0>(v7914))
  t625 = (0x28 * extract<7:0>(v7914))
  t626 = (0x29 * extract<7:0>(v7914))
  t627 = (0x2a * extract<7:0>(v7914))
  t628 = (0x2b * extract<7:0>(v7914))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140162cae: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1421c8ae6: mov rbp, rsp
    rbp = v2770;

    // 0x1421c8af0: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1421c8af8: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x1421c8b01: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x1421c8b13: mov rbx, qword ptr [r12 + 0xa8]
    rbx = v2315;

    // 0x1421c8b1b: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x1421c8b53: mov rdi, rax
    rdi = v2888;

    // 0x1421c8b61: mov rcx, r10
    rcx = v2903;

    // 0x1421c8b77: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x1421c8b80: imul rsi, rdi
    rsi = v2925;

    // 0x1421c8b8a: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x1421c8b99: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2390;

    // 0x1421c8ba5: mov rsi, qword ptr [r12 + 0xe8]
    rsi = v2051;

    // 0x1421c8bb1: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2406;

    // 0x1421c8bbd: mov rsi, qword ptr [r12 + 0xf8]
    rsi = v2053;

    // 0x1421c8bc5: mov r14, qword ptr [r12 + 0x100]
    r14 = v2055;

    // 0x1421c8bd4: mov rdi, qword ptr [r12 + 0x120]
    rdi = v2057;

    // 0x1421c8be0: mov r13, qword ptr [r12 + 0x150]
    r13 = v2403;

    // 0x1421c8bef: mov r11, qword ptr [r12 + 0x158]
    r11 = v2059;

    // 0x1421c8bfb: mov rdi, qword ptr [r12 + 0x170]
    rdi = v2049;

    // 0x1421c8c43: mov rdx, rbx
    rdx = v2844;

    // 0x1421c8cd9: mov rax, qword ptr [rbp - 0x10]
    rax = v2831;

    // 0x1421c8d4c: mov rax, qword ptr [rbp - 0x28]
    rax = v3033;

    // 0x1421c8da4: mov r9, r8
    r9 = v3504;

    // 0x1421c8dcd: mov r13, qword ptr [rbp - 0x30]
    r13 = v2979;

    // 0x1421c8dd1: mov rsi, r13
    rsi = v3560;

    // 0x1421c8e21: imul rsi, qword ptr [rbp - 0x18]
    rsi = v3656;

    // 0x1421c8e41: mov rax, qword ptr [rbp - 0x70]
    rax = v2818;

    // 0x1421c8e45: mov r9d, eax
    r9 = t1;

    // 0x1421c8e48: shr r9b, 5
    r9 = t2;

    // 0x1421c8e4c: lea ecx, [rax + 0x19]
    rcx = t3;

    // 0x1421c8e4f: and cl, 0x1f
    rcx = t4;

    // 0x1421c8e55: adc r9b, 0xff
    r9 = t5;

    // 0x1421c8e59: movzx r10d, al
    r10 = t6;

    // 0x1421c8e67: mov r14, r10
    r14 = v3745;

    // 0x1421c8e6a: xor r14, rbx
    r14 = t7;

    // 0x1421c8e6d: imul r14, rbx
    r14 = t8;

    // 0x1421c8e71: mov rcx, r14
    rcx = v3758;

    // 0x1421c8e74: shr rcx, 0x3c
    rcx = t9;

    // 0x1421c8e78: mov r11, r14
    r11 = v3758;

    // 0x1421c8e7b: shr r11, 0x20
    r11 = t10;

    // 0x1421c8e7f: shr r11, cl
    r11 = t11;

    // 0x1421c8e82: xor r11, r14
    r11 = t12;

    // 0x1421c8e85: imul r11, rbx
    r11 = t13;

    // 0x1421c8e93: mov r14, r10
    r14 = v3745;

    // 0x1421c8e96: xor r14, rbx
    r14 = t14;

    // 0x1421c8e99: imul r14, rbx
    r14 = t15;

    // 0x1421c8e9d: mov rcx, r14
    rcx = v3809;

    // 0x1421c8ea0: shr rcx, 0x3c
    rcx = t16;

    // 0x1421c8ea4: mov r15, r14
    r15 = v3809;

    // 0x1421c8ea7: shr r15, 0x20
    r15 = t17;

    // 0x1421c8eab: shr r15, cl
    r15 = t18;

    // 0x1421c8eae: xor r15, r14
    r15 = t19;

    // 0x1421c8eb1: imul r15, rbx
    r15 = t20;

    // 0x1421c8eb5: xor r15, r11
    r15 = t21;

    // 0x1421c8ec2: xor rbx, r15
    rbx = t22;

    // 0x1421c8ecf: mov r15, r10
    r15 = v3745;

    // 0x1421c8ed2: xor r15, r14
    r15 = t23;

    // 0x1421c8ed5: imul r15, r14
    r15 = t24;

    // 0x1421c8ed9: mov rcx, r15
    rcx = v3876;

    // 0x1421c8edc: shr rcx, 0x3c
    rcx = t25;

    // 0x1421c8ee7: mov r12, r15
    r12 = v3876;

    // 0x1421c8eea: shr r12, 0x20
    r12 = t26;

    // 0x1421c8eee: shr r12, cl
    r12 = t27;

    // 0x1421c8ef1: xor r12, r15
    r12 = t28;

    // 0x1421c8ef4: imul r12, r14
    r12 = t29;

    // 0x1421c8ef8: xor r12, r11
    r12 = t30;

    // 0x1421c8f05: xor r14, r12
    r14 = t31;

    // 0x1421c8f12: xor r10, r15
    r10 = t32;

    // 0x1421c8f15: imul r10, r15
    r10 = t33;

    // 0x1421c8f19: mov rcx, r10
    rcx = v3952;

    // 0x1421c8f1c: shr rcx, 0x3c
    rcx = t34;

    // 0x1421c8f20: mov r12, r10
    r12 = v3952;

    // 0x1421c8f23: shr r12, 0x20
    r12 = t35;

    // 0x1421c8f27: shr r12, cl
    r12 = t36;

    // 0x1421c8f2a: or r14, rbx
    r14 = t37;

    // 0x1421c8f2d: xor r12, r10
    r12 = t38;

    // 0x1421c8f30: imul r12, r15
    r12 = t39;

    // 0x1421c8f34: xor r12, r11
    r12 = t40;

    // 0x1421c8f41: xor rcx, r12
    rcx = t41;

    // 0x1421c8f44: and r9b, 4
    r9 = t42;

    // 0x1421c8f48: shr r9b, 2
    r9 = t43;

    // 0x1421c8f4c: mov ebx, eax
    rbx = t44;

    // 0x1421c8f4e: shr ebx, 7
    rbx = t45;

    // 0x1421c8f51: mov r10d, ebx
    r10 = t45;

    // 0x1421c8f54: xor r10b, r9b
    r10 = t46;

    // 0x1421c8f57: and r10b, bl
    r10 = t47;

    // 0x1421c8f5a: xor r10b, r9b
    r10 = t48;

    // 0x1421c8f5d: or rcx, r14
    rcx = t49;

    // 0x1421c8f60: not r10b
    r10 = t50;

    // 0x1421c8f63: setne cl
    rcx = t51;

    // 0x1421c8f66: and cl, r10b
    rcx = t52;

    // 0x1421c8f69: mov r9d, ebx
    r9 = t45;

    // 0x1421c8f6c: xor r9b, cl
    r9 = t53;

    // 0x1421c8f6f: and r9b, bl
    r9 = t54;

    // 0x1421c8f72: xor r9b, cl
    r9 = t55;

    // 0x1421c8f75: movzx ecx, r9b
    rcx = t56;

    // 0x1421c8f7d: and ecx, 1
    rcx = t57;

    // 0x1421c8f80: imul rcx, r8
    rcx = t58;

    // 0x1421c8f87: lea r12, [rdx + rcx]
    r12 = t59;

    // 0x1421c8f8b: add r12, -0xb0
    r12 = t60;

    // 0x1421c8f97: mov rsi, qword ptr [rbp - 0x60]
    rsi = v3005;

    // 0x1421c8f9b: mov rdx, rsi
    rdx = v4151;

    // 0x1421c8fa1: mov rbx, rsi
    rbx = v4151;

    // 0x1421c8fa4: mov rax, rsi
    rax = v4151;

    // 0x1421c8fbc: mov r11, r8
    r11 = v4184;

    // 0x1421c8fc3: add r11, r9
    r11 = v4180;

    // 0x1421c8fcd: mov rcx, r15
    rcx = v4205;

    // 0x1421c8fd4: add rcx, r11
    rcx = v4197;

    // 0x1421c8ff1: mov r14, rcx
    r14 = v4218;

    // 0x1421c8ff7: add r14, r14
    r14 = v4246;

    // 0x1421c8ffa: add rcx, rsi
    rcx = v4242;

    // 0x1421c8ffd: mov r10, rcx
    r10 = v4261;

    // 0x1421c9000: sub rcx, r14
    rcx = v4261;

    // 0x1421c903f: mov rbx, rax
    rbx = v4164;

    // 0x1421c9056: mov rax, rdx
    rax = v4235;

    // 0x1421c90a2: mov r15, qword ptr [rbp - 0x20]
    r15 = v2846;

    // 0x1421c90af: mov r10, rax
    r10 = v4519;

    // 0x1421c90d0: mov r14, qword ptr [rbp - 0x10]
    r14 = v2831;

    // 0x1421c90d4: mov r8, r14
    r8 = v4578;

    // 0x1421c90de: mov rcx, r8
    rcx = v4589;

    // 0x1421c90e5: mov rdx, r8
    rdx = v4589;

    // 0x1421c90fc: mov r9, r14
    r9 = v4578;

    // 0x1421c9106: mov rcx, r9
    rcx = v4636;

    // 0x1421c910d: mov rax, r9
    rax = v4636;

    // 0x1421c912c: mov r8, r14
    r8 = v4578;

    // 0x1421c9136: mov rcx, r8
    rcx = v4691;

    // 0x1421c913d: mov r9, r8
    r9 = v4691;

    // 0x1421c9152: add r11, r10
    r11 = v4553;

    // 0x1421c9199: mov r10, r14
    r10 = v4578;

    // 0x1421c91a3: mov rcx, r10
    rcx = v4829;

    // 0x1421c91aa: mov r11, r10
    r11 = v4829;

    // 0x1421c91e9: mov rax, r14
    rax = v4578;

    // 0x1421c91f3: mov rcx, rax
    rcx = v4932;

    // 0x1421c91fa: mov r9, rax
    r9 = v4932;

    // 0x1421c9231: mov rbx, rax
    rbx = v5013;

    // 0x1421c923e: mov r11, qword ptr [rbp - 0x48]
    r11 = v3059;

    // 0x1421c9242: mov r8, r11
    r8 = v5024;

    // 0x1421c9245: xor r8, rdx
    r8 = t61;

    // 0x1421c9248: imul r8, rdx
    r8 = t62;

    // 0x1421c924c: mov rcx, r8
    rcx = v5035;

    // 0x1421c924f: shr rcx, 0x3c
    rcx = t63;

    // 0x1421c9253: mov rax, r8
    rax = v5035;

    // 0x1421c9256: shr rax, 0x20
    rax = t64;

    // 0x1421c925a: shr rax, cl
    rax = t65;

    // 0x1421c9267: mov r10, r11
    r10 = v5024;

    // 0x1421c926a: mov r14, r11
    r14 = v5024;

    // 0x1421c926d: xor r10, r9
    r10 = t66;

    // 0x1421c9270: imul r10, r9
    r10 = t67;

    // 0x1421c9274: mov rcx, r10
    rcx = v5077;

    // 0x1421c9277: shr rcx, 0x3c
    rcx = t68;

    // 0x1421c927b: mov r11, r10
    r11 = v5077;

    // 0x1421c927e: shr r11, 0x20
    r11 = t69;

    // 0x1421c9282: shr r11, cl
    r11 = t70;

    // 0x1421c9285: xor rax, r8
    rax = t71;

    // 0x1421c9288: imul rax, rdx
    rax = t72;

    // 0x1421c928c: xor r11, r10
    r11 = t73;

    // 0x1421c928f: imul r11, r9
    r11 = t74;

    // 0x1421c9293: xor r11, rax
    r11 = t75;

    // 0x1421c92a0: xor r8, r11
    r8 = t76;

    // 0x1421c92ad: mov r9, r14
    r9 = v5068;

    // 0x1421c92b0: xor r9, rdx
    r9 = t77;

    // 0x1421c92b3: imul r9, rdx
    r9 = t78;

    // 0x1421c92b7: mov rcx, r9
    rcx = v5155;

    // 0x1421c92ba: shr rcx, 0x3c
    rcx = t79;

    // 0x1421c92be: mov r10, r9
    r10 = v5155;

    // 0x1421c92c1: shr r10, 0x20
    r10 = t80;

    // 0x1421c92c5: shr r10, cl
    r10 = t81;

    // 0x1421c92c8: xor r10, r9
    r10 = t82;

    // 0x1421c92cb: imul r10, rdx
    r10 = t83;

    // 0x1421c92cf: xor r10, rax
    r10 = t84;

    // 0x1421c92dc: xor rcx, r10
    rcx = t85;

    // 0x1421c92e3: mov r12, rbx
    r12 = v5020;

    // 0x1421c92ed: mov r13, qword ptr [rbp - 0x18]
    r13 = v2888;

    // 0x1421c9302: sub rdx, rsi
    rdx = v5250;

    // 0x1421c9305: imul rdx, r9
    rdx = v5252;

    // 0x1421c9309: or rcx, r8
    rcx = t86;

    // 0x1421c930c: sete bl
    rbx = t87;

    // 0x1421c9319: mov r9, r14
    r9 = v5068;

    // 0x1421c931c: xor r9, r8
    r9 = t88;

    // 0x1421c931f: imul r9, r8
    r9 = t89;

    // 0x1421c9323: mov rcx, r9
    rcx = v5284;

    // 0x1421c9326: shr rcx, 0x3c
    rcx = t90;

    // 0x1421c932a: mov r10, r9
    r10 = v5284;

    // 0x1421c932d: shr r10, 0x20
    r10 = t91;

    // 0x1421c9331: shr r10, cl
    r10 = t92;

    // 0x1421c9334: xor r10, r9
    r10 = t93;

    // 0x1421c9337: imul r10, r8
    r10 = t94;

    // 0x1421c933b: mov r9, r13
    r9 = v5230;

    // 0x1421c933e: and r9b, bl
    r9 = t95;

    // 0x1421c9341: xor r10, rax
    r10 = t96;

    // 0x1421c9357: sete r15b
    r15 = t97;

    // 0x1421c935b: movzx ecx, r9b
    rcx = t98;

    // 0x1421c935f: and r15d, ecx
    r15 = t99;

    // 0x1421c936c: mov r9, r14
    r9 = v5068;

    // 0x1421c936f: xor r9, r8
    r9 = t100;

    // 0x1421c9372: imul r9, r8
    r9 = t101;

    // 0x1421c9376: mov rcx, r9
    rcx = v5377;

    // 0x1421c9379: shr rcx, 0x3c
    rcx = t102;

    // 0x1421c937d: mov r10, r9
    r10 = v5377;

    // 0x1421c9380: shr r10, 0x20
    r10 = t103;

    // 0x1421c9384: shr r10, cl
    r10 = t104;

    // 0x1421c9387: xor r10, r9
    r10 = t105;

    // 0x1421c938a: imul r10, r8
    r10 = t106;

    // 0x1421c938e: xor r10, rax
    r10 = t107;

    // 0x1421c9391: add rdx, rsi
    rdx = v5260;

    // 0x1421c9394: sub r10, rdx
    r10 = t108;

    // 0x1421c93a1: add rax, r10
    rax = t109;

    // 0x1421c93a4: imul rax, r15
    rax = t110;

    // 0x1421c93b6: mov r13, qword ptr [rbp - 0x50]
    r13 = v2992;

    // 0x1421c93ba: mov r9, r13
    r9 = v5467;

    // 0x1421c93bd: xor r9, rsi
    r9 = t111;

    // 0x1421c93c0: imul r9, rsi
    r9 = t112;

    // 0x1421c93c4: mov rcx, r9
    rcx = v5478;

    // 0x1421c93c7: shr rcx, 0x3c
    rcx = t113;

    // 0x1421c93cb: mov r8, r9
    r8 = v5478;

    // 0x1421c93ce: shr r8, 0x20
    r8 = t114;

    // 0x1421c93d2: shr r8, cl
    r8 = t115;

    // 0x1421c93d5: add rax, rdx
    rax = t116;

    // 0x1421c93d8: xor r8, r9
    r8 = t117;

    // 0x1421c93db: imul r8, rsi
    r8 = t118;

    // 0x1421c93e9: mov r9, r13
    r9 = v5467;

    // 0x1421c93ec: xor r9, rsi
    r9 = t119;

    // 0x1421c93ef: imul r9, rsi
    r9 = t120;

    // 0x1421c93f3: mov rcx, r9
    rcx = v5537;

    // 0x1421c93f6: shr rcx, 0x3c
    rcx = t121;

    // 0x1421c93fa: mov rdx, r9
    rdx = v5537;

    // 0x1421c93fd: shr rdx, 0x20
    rdx = t122;

    // 0x1421c9401: shr rdx, cl
    rdx = t123;

    // 0x1421c9404: xor rdx, r9
    rdx = t124;

    // 0x1421c9407: imul rdx, rsi
    rdx = t125;

    // 0x1421c940b: xor r8, rdx
    r8 = t126;

    // 0x1421c9418: xor rsi, r8
    rsi = t127;

    // 0x1421c9425: mov r10, r13
    r10 = v5467;

    // 0x1421c9428: xor r10, r9
    r10 = t128;

    // 0x1421c942b: imul r10, r9
    r10 = t129;

    // 0x1421c942f: mov rcx, r10
    rcx = v5604;

    // 0x1421c9432: shr rcx, 0x3c
    rcx = t130;

    // 0x1421c9436: mov r8, r10
    r8 = v5604;

    // 0x1421c9439: shr r8, 0x20
    r8 = t131;

    // 0x1421c943d: shr r8, cl
    r8 = t132;

    // 0x1421c9440: xor r8, r10
    r8 = t133;

    // 0x1421c9443: imul r8, r9
    r8 = t134;

    // 0x1421c9447: xor r8, rdx
    r8 = t135;

    // 0x1421c9454: mov r10, r13
    r10 = v5467;

    // 0x1421c9457: xor r10, r9
    r10 = t136;

    // 0x1421c945a: imul r10, r9
    r10 = t137;

    // 0x1421c945e: mov rcx, r10
    rcx = v5662;

    // 0x1421c9461: shr rcx, 0x3c
    rcx = t138;

    // 0x1421c9465: mov r11, r10
    r11 = v5662;

    // 0x1421c9468: shr r11, 0x20
    r11 = t139;

    // 0x1421c946c: shr r11, cl
    r11 = t140;

    // 0x1421c9479: xor rcx, r8
    rcx = t141;

    // 0x1421c947c: or rcx, rsi
    rcx = t142;

    // 0x1421c947f: xor r11, r10
    r11 = t143;

    // 0x1421c9482: imul r11, r9
    r11 = t144;

    // 0x1421c9486: xor r11, rdx
    r11 = t145;

    // 0x1421c9493: xor r9, r11
    r9 = t146;

    // 0x1421c9496: mov r14, qword ptr [rbp - 0x20]
    r14 = v2846;

    // 0x1421c94aa: sub rsi, rax
    rsi = t147;

    // 0x1421c94bc: mov r8, qword ptr [rbp - 0x28]
    r8 = v4106;

    // 0x1421c94c0: mov ebx, r8d
    rbx = t56;

    // 0x1421c94c3: and bl, dil
    rbx = t148;

    // 0x1421c94c6: lea r8, [rax + rsi]
    r8 = v5507;

    // 0x1421c94ca: neg r8
    r8 = t149;

    // 0x1421c94d7: add r8, r10
    r8 = t150;

    // 0x1421c94da: add r8, 0x57aab
    r8 = t151;

    // 0x1421c94f3: or r9, rcx
    r9 = t152;

    // 0x1421c94f6: sete r10b
    r10 = t153;

    // 0x1421c94fa: mov rbx, r10
    rbx = v5842;

    // 0x1421c9507: mov r10, r13
    r10 = v5467;

    // 0x1421c950a: xor r10, r9
    r10 = t154;

    // 0x1421c950d: imul r10, r9
    r10 = t155;

    // 0x1421c9511: mov rcx, r10
    rcx = v5857;

    // 0x1421c9514: shr rcx, 0x3c
    rcx = t156;

    // 0x1421c9518: mov r11, r10
    r11 = v5857;

    // 0x1421c951b: shr r11, 0x20
    r11 = t157;

    // 0x1421c951f: shr r11, cl
    r11 = t158;

    // 0x1421c952b: xor r11, r10
    r11 = t159;

    // 0x1421c952e: imul r11, r9
    r11 = t160;

    // 0x1421c9532: xor r11, rdx
    r11 = t161;

    // 0x1421c9535: sub r11, rax
    r11 = t162;

    // 0x1421c9538: sub r11, rsi
    r11 = v5922;

    // 0x1421c953b: sub r11, r8
    r11 = v5930;

    // 0x1421c9548: add rcx, r11
    rcx = t163;

    // 0x1421c954b: add rax, qword ptr [rbp - 0x78]
    rax = t164;

    // 0x1421c954f: add rax, rsi
    rax = v5956;

    // 0x1421c9552: add rax, r8
    rax = v5964;

    // 0x1421c955f: add rdx, rax
    rdx = t165;

    // 0x1421c9566: add rdx, rcx
    rdx = v5982;

    // 0x1421c958b: mov r9, r12
    r9 = v5215;

    // 0x1421c958e: mov rdx, qword ptr [rbp - 0x58]
    rdx = v2805;

    // 0x1421c95a4: mov rax, r12
    rax = v6050;

    // 0x1421c95a7: sub rax, rdx
    rax = t166;

    // 0x1421c95aa: add rcx, rax
    rcx = t167;

    // 0x1421c95bb: add r9, rdx
    r9 = v6042;

    // 0x1421c95be: imul rcx, qword ptr [rbp - 0x10]
    rcx = v6064;

    // 0x1421c95c3: add r9, rcx
    r9 = t168;

    // 0x1421c95c6: sub r12, rcx
    r12 = t169;

    // 0x1421c95c9: imul r15, r12
    r15 = t170;

    // 0x1421c95d1: add r9, r15
    r9 = t171;

    // 0x1421c95d4: mov rdi, r13
    rdi = v5467;

    // 0x1421c95d7: mov eax, edi
    rax = t172;

    // 0x1421c95d9: and eax, 0x7cd721
    rax = t173;

    // 0x1421c95de: add eax, eax
    rax = t174;

    // 0x1421c95e0: lea edx, [r13 - 0x328df]
    rdx = t175;

    // 0x1421c95ed: and edx, r10d
    rdx = t176;

    // 0x1421c95f0: neg eax
    rax = t177;

    // 0x1421c95f2: lea r11d, [rax + r13]
    r11 = t178;

    // 0x1421c95f6: add r11d, 0xfffcd721
    r11 = t179;

    // 0x1421c95fd: and r11d, r10d
    r11 = t180;

    // 0x1421c9600: mov rax, r13
    rax = v5467;

    // 0x1421c9603: shr rax, 0x18
    rax = t181;

    // 0x1421c9607: mov rcx, r13
    rcx = v5467;

    // 0x1421c960a: shr rcx, 0x17
    rcx = t182;

    // 0x1421c960e: and ecx, 0xff9144d7
    rcx = t183;

    // 0x1421c961c: setb sil
    rsi = t184;

    // 0x1421c9625: seta bl
    rbx = t185;

    // 0x1421c9628: lea edx, [rsi + rax]
    rdx = t186;

    // 0x1421c962b: add edx, 0xffc8a26b
    rdx = t187;

    // 0x1421c9631: mov r13d, edx
    r13 = t187;

    // 0x1421c9634: and r13d, r10d
    r13 = t188;

    // 0x1421c9637: sub edx, ecx
    rdx = t189;

    // 0x1421c9639: sub edx, ebx
    rdx = t190;

    // 0x1421c963b: and r10d, edx
    r10 = t191;

    // 0x1421c963e: shl rdx, 0x18
    rdx = t192;

    // 0x1421c9642: or r11, rdx
    r11 = t193;

    // 0x1421c9645: lea r15d, [rsi + rax]
    r15 = t194;

    // 0x1421c9649: mov r14, rdi
    r14 = v6129;

    // 0x1421c964c: shr r14, 0x30
    r14 = t195;

    // 0x1421c9650: shr rdi, 0x2f
    rdi = t196;

    // 0x1421c9654: and edi, 0x3cd3
    rdi = t197;

    // 0x1421c965a: mov rax, qword ptr [rbp - 0x20]
    rax = v2846;

    // 0x1421c9675: sete al
    rax = t198;

    // 0x1421c9678: and eax, esi
    rax = t199;

    // 0x1421c9683: setb sil
    rsi = t200;

    // 0x1421c9687: or esi, eax
    rsi = t201;

    // 0x1421c9689: add ecx, ebx
    rcx = t202;

    // 0x1421c968b: neg ecx
    rcx = t203;

    // 0x1421c9695: sete al
    rax = t204;

    // 0x1421c9698: and eax, ebx
    rax = t205;

    // 0x1421c969f: seta cl
    rcx = t206;

    // 0x1421c96a2: mov r10, qword ptr [rbp - 0xd8]
    r10 = v3668;

    // 0x1421c96a9: mov rbx, qword ptr [rbp - 0xb8]
    rbx = v4295;

    // 0x1421c96b0: mov r15, qword ptr [rbp - 0xa0]
    r15 = v4735;

    // 0x1421c96bb: or ecx, eax
    rcx = t207;

    // 0x1421c96bd: add ecx, edi
    rcx = t208;

    // 0x1421c96bf: imul ecx, edx
    rcx = t209;

    // 0x1421c96c2: add esi, r14d
    rsi = t210;

    // 0x1421c96c5: lea eax, [rcx + rsi]
    rax = t211;

    // 0x1421c96c8: add eax, 0xffff9e69
    rax = t212;

    // 0x1421c96d7: and rdx, r11
    rdx = t213;

    // 0x1421c96da: shl rax, 0x30
    rax = t214;

    // 0x1421c96de: or rdx, rax
    rdx = t215;

    // 0x1421c96e1: mov rbx, qword ptr [rbp - 0x58]
    rbx = v2805;

    // 0x1421c96e5: imul r8, rbx
    r8 = t216;

    // 0x1421c96e9: add r8, r12
    r8 = t217;

    // 0x1421c96ec: sub r12, rbx
    r12 = t218;

    // 0x1421c96ef: add r12, rdx
    r12 = t219;

    // 0x1421c96f2: mov rax, qword ptr [rbp - 0x80]
    rax = v6106;

    // 0x1421c96f6: sub r12, rax
    r12 = t220;

    // 0x1421c96f9: sub r8, rax
    r8 = t221;

    // 0x1421c96fc: mov rax, r12
    rax = v6584;

    // 0x1421c96ff: mov r13, qword ptr [rbp - 0x90]
    r13 = v5755;

    // 0x1421c970a: add r9, rax
    r9 = v6121;

    // 0x1421c970d: sub r8, rax
    r8 = v6592;

    // 0x1421c9710: sub r12, rax
    r12 = v6584;

    // 0x1421c9713: mov r11, qword ptr [rbp - 0x98]
    r11 = v5811;

    // 0x1421c971e: add r9, r8
    r9 = v6608;

    // 0x1421c9721: sub r12, r8
    r12 = v6624;

    // 0x1421c9724: mov r15, qword ptr [rbp - 0x88]
    r15 = v5886;

    // 0x1421c972f: add r12, r9
    r12 = v6638;

    // 0x1421c9732: mov rax, qword ptr [rbp - 0xd0]
    rax = v2673;

    // 0x1421c9739: mov rcx, qword ptr [rbp - 0x18]
    rcx = v5994;

    // 0x1421c9744: mov r12, rax
    r12 = v6668;

    // 0x1421c9751: mov r8, qword ptr [rbp - 0x68]
    r8 = v2933;

    // 0x1421c9755: imul rcx, r8
    rcx = t222;

    // 0x1421c9759: mov rsi, qword ptr [rbp - 0x40]
    rsi = v5020;

    // 0x1421c976f: add rax, rcx
    rax = v6700;

    // 0x1421c978e: imul rcx, r8
    rcx = t223;

    // 0x1421c9792: add rcx, rdi
    rcx = v6734;

    // 0x1421c9795: imul rsi, r8
    rsi = t224;

    // 0x1421c9799: add rsi, rdi
    rsi = v6746;

    // 0x1421c979c: add rbx, rsi
    rbx = t225;

    // 0x1421c97ad: add rdi, rsi
    rdi = t226;

    // 0x1421c97b0: mov r10, qword ptr [rbp - 0x38]
    r10 = v5359;

    // 0x1421c97b4: mov r14, r10
    r14 = v6783;

    // 0x1421c97b7: or r14, qword ptr [rbp - 0x10]
    r14 = t227;

    // 0x1421c97bb: imul rcx, r14
    rcx = t228;

    // 0x1421c97bf: add rax, rcx
    rax = t229;

    // 0x1421c97c2: mov rsi, rbx
    rsi = v6758;

    // 0x1421c97c5: sub rsi, rcx
    rsi = t230;

    // 0x1421c97c8: sub rdi, rcx
    rdi = t231;

    // 0x1421c97cb: mov rcx, rsi
    rcx = v6808;

    // 0x1421c97ce: mov r9, rsi
    r9 = v6808;

    // 0x1421c97d5: sub rdi, rcx
    rdi = v6816;

    // 0x1421c97e2: add rsi, rdi
    rsi = t232;

    // 0x1421c97e5: add rax, rcx
    rax = v6798;

    // 0x1421c97e8: mov rdi, r9
    rdi = v6826;

    // 0x1421c97eb: sub rdi, rcx
    rdi = v6858;

    // 0x1421c97f2: mov r8, r11
    r8 = v6632;

    // 0x1421c97f5: add rax, rsi
    rax = v6850;

    // 0x1421c97f8: sub rdi, rsi
    rdi = v6860;

    // 0x1421c97ff: add rdi, rax
    rdi = v6874;

    // 0x1421c9807: mov rax, qword ptr [rbp - 0x28]
    rax = v4106;

    // 0x1421c980b: not al
    rax = t233;

    // 0x1421c980d: or al, byte ptr [rbp - 1]
    rax = t234;

    // 0x1421c9810: mov rcx, rax
    rcx = v6917;

    // 0x1421c9813: mov rax, qword ptr [rbp - 0xf0]
    rax = v2966;

    // 0x1421c981a: mov rsi, qword ptr [rbp - 0x50]
    rsi = v2992;

    // 0x1421c981e: sub rsi, rax
    rsi = t235;

    // 0x1421c9821: movzx ebx, cl
    rbx = t236;

    // 0x1421c982e: add rsi, rax
    rsi = v6926;

    // 0x1421c9839: mov rax, qword ptr [rbp - 0xa8]
    rax = v4996;

    // 0x1421c9847: mov r11, qword ptr [rbp - 0xc0]
    r11 = v4805;

    // 0x1421c985f: mov r9, qword ptr [rbp - 0xe8]
    r9 = v2844;

    // 0x1421c986a: or r11, r13
    r11 = v6990;

    // 0x1421c986d: or r11, r14
    r11 = t237;

    // 0x1421c9870: imul r11, r9
    r11 = t238;

    // 0x1421c987e: mov rdi, r11
    rdi = v7021;

    // 0x1421c9881: imul rdi, rsi
    rdi = t239;

    // 0x1421c9885: add rdi, rcx
    rdi = t240;

    // 0x1421c9888: imul r11, rax
    r11 = t241;

    // 0x1421c988c: mov rcx, r9
    rcx = v7001;

    // 0x1421c989d: add rax, r11
    rax = t242;

    // 0x1421c98a0: add rcx, r11
    rcx = t243;

    // 0x1421c98a7: add rdi, rax
    rdi = v7033;

    // 0x1421c98aa: sub rcx, rax
    rcx = v7061;

    // 0x1421c98b1: add rcx, rdi
    rcx = v7073;

    // 0x1421c98c6: mov rax, qword ptr [rbp - 0x20]
    rax = v2846;

    // 0x1421c98d8: or rax, r10
    rax = v6783;

    // 0x1421c98db: mov r9, qword ptr [rbp - 0x60]
    r9 = v3005;

    // 0x1421c98df: mov r11, qword ptr [rbp - 0xc8]
    r11 = v4519;

    // 0x1421c98e9: mov rsi, r9
    rsi = v7152;

    // 0x1421c98ec: imul rsi, rax
    rsi = t244;

    // 0x1421c98f0: mov r10, qword ptr [rbp - 0xf8]
    r10 = v3605;

    // 0x1421c98fa: sub r10, rsi
    r10 = t245;

    // 0x1421c9907: add r10, rdi
    r10 = t246;

    // 0x1421c990a: lea rdi, [rsi + r11]
    rdi = t247;

    // 0x1421c990e: sub r9, rsi
    r9 = t248;

    // 0x1421c9911: mov rsi, r10
    rsi = v7186;

    // 0x1421c9918: add rdi, rsi
    rdi = v7194;

    // 0x1421c991b: sub r9, rsi
    r9 = v7196;

    // 0x1421c991e: sub r10, rsi
    r10 = v7186;

    // 0x1421c9925: add rdi, r9
    rdi = v7210;

    // 0x1421c9928: sub r10, r9
    r10 = v7226;

    // 0x1421c992f: add r10, rdi
    r10 = v7238;

    // 0x1421c993a: mov rsi, qword ptr [rbp - 0x108]
    rsi = v3020;

    // 0x1421c9941: sub rdx, rsi
    rdx = t249;

    // 0x1421c9948: add rdx, rsi
    rdx = v7277;

    // 0x1421c9953: mov edx, dword ptr [rbp - 0x70]
    rdx = t250;

    // 0x1421c9956: mov rsi, qword ptr [rbp - 0x100]
    rsi = v3046;

    // 0x1421c995d: sub rdx, rsi
    rdx = t251;

    // 0x1421c9964: add rdx, rsi
    rdx = v7313;

    // 0x1421c996f: mov r10, qword ptr [rbp - 0x48]
    r10 = v3059;

    // 0x1421c9973: mov rsi, qword ptr [rbp - 0x110]
    rsi = v3087;

    // 0x1421c997a: sub r10, rsi
    r10 = v7346;

    // 0x1421c997d: mov rbx, qword ptr [rbp - 0x40]
    rbx = v5020;

    // 0x1421c9981: or r14, rbx
    r14 = v6787;

    // 0x1421c9984: imul r14, r10
    r14 = t252;

    // 0x1421c9988: mov r9, qword ptr [rbp - 0x118]
    r9 = v3072;

    // 0x1421c998f: mov rdx, r9
    rdx = v7371;

    // 0x1421c9992: sub rdx, rsi
    rdx = v7373;

    // 0x1421c9995: add rsi, r14
    rsi = v7367;

    // 0x1421c9998: sub rdx, r14
    rdx = t253;

    // 0x1421c999b: sub r10, r14
    r10 = t254;

    // 0x1421c999e: mov rdi, rdx
    rdi = v7391;

    // 0x1421c99a5: add rsi, rdi
    rsi = v7383;

    // 0x1421c99a8: sub r10, rdi
    r10 = v7399;

    // 0x1421c99ab: sub rdx, rdi
    rdx = v7391;

    // 0x1421c99ae: mov r11, r8
    r11 = v6872;

    // 0x1421c99b5: add rsi, r10
    rsi = v7413;

    // 0x1421c99b8: sub rdx, r10
    rdx = v7429;

    // 0x1421c99bf: add rdx, rsi
    rdx = v7443;

    // 0x1421c99ca: mov rsi, r9
    rsi = v7371;

    // 0x1421c99cd: mov r8, qword ptr [rbp - 0x68]
    r8 = v2933;

    // 0x1421c99d1: sub rsi, r8
    rsi = t255;

    // 0x1421c99d4: imul rax, rsi
    rax = t256;

    // 0x1421c99d8: sub rcx, r8
    rcx = t257;

    // 0x1421c99db: sub rcx, rax
    rcx = t258;

    // 0x1421c99e8: add rdx, rcx
    rdx = t259;

    // 0x1421c99eb: lea rcx, [rax + r8]
    rcx = t260;

    // 0x1421c99ef: sub rsi, rax
    rsi = t261;

    // 0x1421c99f2: mov rax, rdx
    rax = v7516;

    // 0x1421c99f9: add rcx, rax
    rcx = v7524;

    // 0x1421c99fc: sub rsi, rax
    rsi = v7526;

    // 0x1421c99ff: sub rdx, rax
    rdx = v7516;

    // 0x1421c9a06: add rcx, rsi
    rcx = v7540;

    // 0x1421c9a09: sub rdx, rsi
    rdx = v7556;

    // 0x1421c9a10: add rdx, rcx
    rdx = v7568;

    // 0x1421c9a2c: mov r8, rbx
    r8 = v7358;

    // 0x1421c9a3d: sub rcx, rax
    rcx = v7623;

    // 0x1421c9a40: add rax, qword ptr [rbp - 0x78]
    rax = v2792;

    // 0x1421c9a55: add rdx, rcx
    rdx = v7643;

    // 0x1421c9a60: mov rax, rbx
    rax = v7358;

    // 0x1421c9a7b: add rcx, r8
    rcx = v7682;

    // 0x1421c9a7e: imul rcx, qword ptr [rbp - 0x10]
    rcx = v7684;

    // 0x1421c9a93: imul rdx, qword ptr [rbp - 0x38]
    rdx = t262;

    // 0x1421c9a98: sub r8, rdx
    r8 = t263;

    // 0x1421c9aa5: add rsi, r8
    rsi = t264;

    // 0x1421c9aba: sub r8, rsi
    r8 = v7718;

    // 0x1421c9abd: add rdi, r8
    rdi = t265;

    // 0x1421c9ac4: sub r8, rdi
    r8 = v7746;

    // 0x1421c9ac7: mov r9, r8
    r9 = v7766;

    // 0x1421c9ad4: add r8, r9
    r8 = t266;

    // 0x1421c9adb: add rax, qword ptr [rbp - 0x30]
    rax = v2979;

    // 0x1421c9ae2: add rax, rdx
    rax = t267;

    // 0x1421c9ae5: add rax, rsi
    rax = v7806;

    // 0x1421c9ae8: add rax, rdi
    rax = v7814;

    // 0x1421c9aeb: add rax, r8
    rax = v7822;

    // 0x1421c9af8: add rcx, rax
    rcx = t268;

    // 0x1421c9afb: add rcx, qword ptr [rbp - 0x18]
    rcx = t269;

    // 0x1421c9b06: pop rbp
    rbp = v2057;

    // 0x140471606: mov rsp, r12
    rsp = v6694;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6660;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v2050;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v6894;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v6960;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v2051;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7258;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7291;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v7327;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v7463;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7588;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140471616: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t270;
    *(uint8_t*)0x7fff001fee4e = t271;
    *(uint8_t*)0x7fff001fee4d = t272;
    *(uint8_t*)0x7fff001fee4c = t273;
    *(uint8_t*)0x7fff001fee4b = t274;
    *(uint8_t*)0x7fff001fee4a = t275;
    *(uint8_t*)0x7fff001fee49 = t276;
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
    *(uint8_t*)0x7fff001fee77 = t277;
    *(uint8_t*)0x7fff001fee76 = t278;
    *(uint8_t*)0x7fff001fee75 = t279;
    *(uint8_t*)0x7fff001fee74 = t280;
    *(uint8_t*)0x7fff001fee73 = t281;
    *(uint8_t*)0x7fff001fee72 = t282;
    *(uint8_t*)0x7fff001fee71 = t283;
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

    // 0x14038d07e: mov qword ptr [rsp + 0x50], r12
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = 0x600000000400;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t284;
    *(uint8_t*)0x7fff001fee96 = t285;
    *(uint8_t*)0x7fff001fee95 = t286;
    *(uint8_t*)0x7fff001fee94 = t287;
    *(uint8_t*)0x7fff001fee93 = t288;
    *(uint8_t*)0x7fff001fee92 = t289;
    *(uint8_t*)0x7fff001fee91 = t290;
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
    *(uint8_t*)0x7fff001feecf = t291;
    *(uint8_t*)0x7fff001feece = t292;
    *(uint8_t*)0x7fff001feecd = t293;
    *(uint8_t*)0x7fff001feecc = t294;
    *(uint8_t*)0x7fff001feecb = t295;
    *(uint8_t*)0x7fff001feeca = t296;
    *(uint8_t*)0x7fff001feec9 = t297;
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
    *(uint8_t*)0x7fff001fee27 = t298;
    *(uint8_t*)0x7fff001fee26 = t299;
    *(uint8_t*)0x7fff001fee25 = t300;
    *(uint8_t*)0x7fff001fee24 = t301;
    *(uint8_t*)0x7fff001fee23 = t302;
    *(uint8_t*)0x7fff001fee22 = t303;
    *(uint8_t*)0x7fff001fee21 = t304;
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
    *(uint8_t*)0x7fff001fef2f = t305;
    *(uint8_t*)0x7fff001fef2e = t306;
    *(uint8_t*)0x7fff001fef2d = t307;
    *(uint8_t*)0x7fff001fef2c = t308;
    *(uint8_t*)0x7fff001fef2b = t309;
    *(uint8_t*)0x7fff001fef2a = t310;
    *(uint8_t*)0x7fff001fef29 = t311;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t312;
    *(uint8_t*)0x7fff001fef3e = t313;
    *(uint8_t*)0x7fff001fef3d = t314;
    *(uint8_t*)0x7fff001fef3c = t315;
    *(uint8_t*)0x7fff001fef3b = t316;
    *(uint8_t*)0x7fff001fef3a = t317;
    *(uint8_t*)0x7fff001fef39 = t318;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t319;
    *(uint8_t*)0x7fff001fef46 = t320;
    *(uint8_t*)0x7fff001fef45 = t321;
    *(uint8_t*)0x7fff001fef44 = t322;
    *(uint8_t*)0x7fff001fef43 = t323;
    *(uint8_t*)0x7fff001fef42 = t324;
    *(uint8_t*)0x7fff001fef41 = t325;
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
    *(uint8_t*)0x7fff001fef67 = t326;
    *(uint8_t*)0x7fff001fef66 = t327;
    *(uint8_t*)0x7fff001fef65 = t328;
    *(uint8_t*)0x7fff001fef64 = t329;
    *(uint8_t*)0x7fff001fef63 = t330;
    *(uint8_t*)0x7fff001fef62 = t331;
    *(uint8_t*)0x7fff001fef61 = t332;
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
    *(uint8_t*)0x7fff001fef97 = t333;
    *(uint8_t*)0x7fff001fef96 = t334;
    *(uint8_t*)0x7fff001fef95 = t335;
    *(uint8_t*)0x7fff001fef94 = t336;
    *(uint8_t*)0x7fff001fef93 = t337;
    *(uint8_t*)0x7fff001fef92 = t338;
    *(uint8_t*)0x7fff001fef91 = t339;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t340;
    *(uint8_t*)0x7fff001fef9e = t341;
    *(uint8_t*)0x7fff001fef9d = t342;
    *(uint8_t*)0x7fff001fef9c = t343;
    *(uint8_t*)0x7fff001fef9b = t344;
    *(uint8_t*)0x7fff001fef9a = t345;
    *(uint8_t*)0x7fff001fef99 = t346;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint8_t*)0x7fff001fefa8 = 0x0;
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t347;
    *(uint8_t*)0x7fff001fefb6 = t348;
    *(uint8_t*)0x7fff001fefb5 = t349;
    *(uint8_t*)0x7fff001fefb4 = t350;
    *(uint8_t*)0x7fff001fefb3 = t351;
    *(uint8_t*)0x7fff001fefb2 = t352;
    *(uint8_t*)0x7fff001fefb1 = t353;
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

    // 0x1403f8230: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140162cbf: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140162cd0: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1421c8ae5: push rbp
    *(uint8_t*)0x7fff001fee37 = t326;
    *(uint8_t*)0x7fff001fee36 = t327;
    *(uint8_t*)0x7fff001fee35 = t328;
    *(uint8_t*)0x7fff001fee34 = t329;
    *(uint8_t*)0x7fff001fee33 = t330;
    *(uint8_t*)0x7fff001fee32 = t331;
    *(uint8_t*)0x7fff001fee31 = t332;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1421c8af4: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x3e;
    *(uint8_t*)0x7fff001fedbe = 0x3a;
    *(uint8_t*)0x7fff001fedbd = 0x2f;
    *(uint8_t*)0x7fff001fedbc = 0x41;
    *(uint8_t*)0x7fff001fedbb = 0xaa;
    *(uint8_t*)0x7fff001fedba = 0x8e;
    *(uint8_t*)0x7fff001fedb9 = 0xbd;
    *(uint64_t*)0x7fff001fedb8 = v2792;

    // 0x1421c8afd: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t354;
    *(uint8_t*)0x7fff001fedde = t355;
    *(uint8_t*)0x7fff001feddd = t356;
    *(uint8_t*)0x7fff001feddc = t357;
    *(uint8_t*)0x7fff001feddb = t358;
    *(uint8_t*)0x7fff001fedda = t359;
    *(uint8_t*)0x7fff001fedd9 = t360;
    *(uint64_t*)0x7fff001fedd8 = v2805;

    // 0x1421c8b06: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t361;
    *(uint8_t*)0x7fff001fedc6 = t362;
    *(uint8_t*)0x7fff001fedc5 = t363;
    *(uint8_t*)0x7fff001fedc4 = t364;
    *(uint8_t*)0x7fff001fedc3 = t365;
    *(uint8_t*)0x7fff001fedc2 = t366;
    *(uint8_t*)0x7fff001fedc1 = t367;
    *(uint64_t*)0x7fff001fedc0 = v2818;

    // 0x1421c8b0f: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v2831;

    // 0x1421c8b3a: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x2c27ec5919478b7;

    // 0x1421c8b3d: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x1421c8b4d: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x2c27ec5919478b8;

    // 0x1421c8b56: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v2888;

    // 0x1421c8b7c: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t368;
    *(uint8_t*)0x7fff001fedce = t369;
    *(uint8_t*)0x7fff001fedcd = t370;
    *(uint8_t*)0x7fff001fedcc = t371;
    *(uint8_t*)0x7fff001fedcb = t372;
    *(uint8_t*)0x7fff001fedca = t373;
    *(uint8_t*)0x7fff001fedc9 = t374;
    *(uint64_t*)0x7fff001fedc8 = v2933;

    // 0x1421c8b92: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t375;
    *(uint8_t*)0x7fff001fed46 = t376;
    *(uint8_t*)0x7fff001fed45 = t377;
    *(uint8_t*)0x7fff001fed44 = t378;
    *(uint8_t*)0x7fff001fed43 = t379;
    *(uint8_t*)0x7fff001fed42 = t380;
    *(uint8_t*)0x7fff001fed41 = t381;
    *(uint64_t*)0x7fff001fed40 = v2966;

    // 0x1421c8ba1: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x1;
    *(uint8_t*)0x7fff001fee03 = 0x40;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x3d;
    *(uint64_t*)0x7fff001fee00 = v2979;

    // 0x1421c8bad: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = t382;
    *(uint8_t*)0x7fff001fede6 = t383;
    *(uint8_t*)0x7fff001fede5 = t384;
    *(uint8_t*)0x7fff001fede4 = t385;
    *(uint8_t*)0x7fff001fede3 = t386;
    *(uint8_t*)0x7fff001fede2 = t387;
    *(uint8_t*)0x7fff001fede1 = t388;
    *(uint64_t*)0x7fff001fede0 = v2992;

    // 0x1421c8bb9: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v3005;

    // 0x1421c8bcd: mov qword ptr [rbp - 0x108], r14
    *(uint8_t*)0x7fff001fed2f = t389;
    *(uint8_t*)0x7fff001fed2e = t390;
    *(uint8_t*)0x7fff001fed2d = t391;
    *(uint8_t*)0x7fff001fed2c = t392;
    *(uint8_t*)0x7fff001fed2b = t393;
    *(uint8_t*)0x7fff001fed2a = t394;
    *(uint8_t*)0x7fff001fed29 = t395;
    *(uint64_t*)0x7fff001fed28 = v3020;

    // 0x1421c8bdc: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = t396;
    *(uint8_t*)0x7fff001fee0e = t397;
    *(uint8_t*)0x7fff001fee0d = t398;
    *(uint8_t*)0x7fff001fee0c = t399;
    *(uint8_t*)0x7fff001fee0b = t400;
    *(uint8_t*)0x7fff001fee0a = t401;
    *(uint8_t*)0x7fff001fee09 = t402;
    *(uint64_t*)0x7fff001fee08 = v3033;

    // 0x1421c8be8: mov qword ptr [rbp - 0x100], r13
    *(uint8_t*)0x7fff001fed37 = t403;
    *(uint8_t*)0x7fff001fed36 = t404;
    *(uint8_t*)0x7fff001fed35 = t405;
    *(uint8_t*)0x7fff001fed34 = t406;
    *(uint8_t*)0x7fff001fed33 = t407;
    *(uint8_t*)0x7fff001fed32 = t408;
    *(uint8_t*)0x7fff001fed31 = t409;
    *(uint64_t*)0x7fff001fed30 = v3046;

    // 0x1421c8bf7: mov qword ptr [rbp - 0x48], r11
    *(uint8_t*)0x7fff001fedef = t410;
    *(uint8_t*)0x7fff001fedee = t411;
    *(uint8_t*)0x7fff001feded = t412;
    *(uint8_t*)0x7fff001fedec = t413;
    *(uint8_t*)0x7fff001fedeb = t414;
    *(uint8_t*)0x7fff001fedea = t415;
    *(uint8_t*)0x7fff001fede9 = t416;
    *(uint64_t*)0x7fff001fede8 = v3059;

    // 0x1421c8c03: mov qword ptr [rbp - 0x118], rdi
    *(uint8_t*)0x7fff001fed1f = t417;
    *(uint8_t*)0x7fff001fed1e = t418;
    *(uint8_t*)0x7fff001fed1d = t419;
    *(uint8_t*)0x7fff001fed1c = t420;
    *(uint8_t*)0x7fff001fed1b = t421;
    *(uint8_t*)0x7fff001fed1a = t422;
    *(uint8_t*)0x7fff001fed19 = t423;
    *(uint64_t*)0x7fff001fed18 = v3072;

    // 0x1421c8c18: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v3087;

    // 0x1421c8c29: cmp r15, rdx
    *(bytes<0>*)<sym> = 0xe6f4b9a30d324db5;

    // 0x1421c8c2c: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x1421c8c3c: cmp r15, rdx
    *(bytes<0>*)<sym> = 0xe6f4b9a30d324db6;

    // 0x1421c8c6a: mov qword ptr [r9 + r10], r14
    *(uint8_t*)0x7fff001fed0f = t389;
    *(uint8_t*)0x7fff001fed0e = t390;
    *(uint8_t*)0x7fff001fed0d = t391;
    *(uint8_t*)0x7fff001fed0c = t392;
    *(uint8_t*)0x7fff001fed0b = t393;
    *(uint8_t*)0x7fff001fed0a = t394;
    *(uint8_t*)0x7fff001fed09 = t395;
    *(uint64_t*)0x7fff001fed08 = v3020;

    // 0x1421c8c8f: mov qword ptr [r9 + r10], rax
    *(uint8_t*)0x7fff001fed0f = t368;
    *(uint8_t*)0x7fff001fed0e = t369;
    *(uint8_t*)0x7fff001fed0d = t370;
    *(uint8_t*)0x7fff001fed0c = t371;
    *(uint8_t*)0x7fff001fed0b = t372;
    *(uint8_t*)0x7fff001fed0a = t373;
    *(uint8_t*)0x7fff001fed09 = t374;
    *(uint64_t*)0x7fff001fed08 = v2933;

    // 0x1421c8cb4: mov qword ptr [r9 + r10], rsi
    *(uint8_t*)0x7fff001fed0f = t424;
    *(uint8_t*)0x7fff001fed0e = t425;
    *(uint8_t*)0x7fff001fed0d = t426;
    *(uint8_t*)0x7fff001fed0c = t427;
    *(uint8_t*)0x7fff001fed0b = t428;
    *(uint8_t*)0x7fff001fed0a = t429;
    *(uint8_t*)0x7fff001fed09 = t430;
    *(uint64_t*)0x7fff001fed08 = v3018;

    // 0x1421c8cdd: mov qword ptr [r8 + r10], rax
    *(uint64_t*)0x7fff001fed08 = v3300;

    // 0x1421c8d02: mov qword ptr [r8 + r10], rcx
    *(uint8_t*)0x7fff001fed0f = t375;
    *(uint8_t*)0x7fff001fed0e = t376;
    *(uint8_t*)0x7fff001fed0d = t377;
    *(uint8_t*)0x7fff001fed0c = t378;
    *(uint8_t*)0x7fff001fed0b = t379;
    *(uint8_t*)0x7fff001fed0a = t380;
    *(uint8_t*)0x7fff001fed09 = t381;
    *(uint64_t*)0x7fff001fed08 = v2966;

    // 0x1421c8d27: mov qword ptr [r8 + r10], r11
    *(uint8_t*)0x7fff001fed0f = t410;
    *(uint8_t*)0x7fff001fed0e = t411;
    *(uint8_t*)0x7fff001fed0d = t412;
    *(uint8_t*)0x7fff001fed0c = t413;
    *(uint8_t*)0x7fff001fed0b = t414;
    *(uint8_t*)0x7fff001fed0a = t415;
    *(uint8_t*)0x7fff001fed09 = t416;
    *(uint64_t*)0x7fff001fed08 = v3059;

    // 0x1421c8d50: mov qword ptr [r8 + r10], rax
    *(uint8_t*)0x7fff001fed0f = t431;
    *(uint8_t*)0x7fff001fed0e = t432;
    *(uint8_t*)0x7fff001fed0d = t433;
    *(uint8_t*)0x7fff001fed0c = t434;
    *(uint8_t*)0x7fff001fed0b = t435;
    *(uint8_t*)0x7fff001fed0a = t436;
    *(uint8_t*)0x7fff001fed09 = t437;
    *(uint64_t*)0x7fff001fed08 = v3428;

    // 0x1421c8d75: mov qword ptr [rsi + r10], r13
    *(uint8_t*)0x7fff001fed0f = t403;
    *(uint8_t*)0x7fff001fed0e = t404;
    *(uint8_t*)0x7fff001fed0d = t405;
    *(uint8_t*)0x7fff001fed0c = t406;
    *(uint8_t*)0x7fff001fed0b = t407;
    *(uint8_t*)0x7fff001fed0a = t408;
    *(uint8_t*)0x7fff001fed09 = t409;
    *(uint64_t*)0x7fff001fed08 = v3046;

    // 0x1421c8db8: mov qword ptr [rcx + r10], rsi
    *(uint64_t*)0x7fff001fed08 = v3494;

    // 0x1421c8dc9: mov qword ptr [rbp - 0x20], r15
    *(uint8_t*)0x7fff001fee17 = 0x8e;
    *(uint8_t*)0x7fff001fee16 = 0x58;
    *(uint8_t*)0x7fff001fee15 = 0xfb;
    *(uint8_t*)0x7fff001fee14 = 0x12;
    *(uint8_t*)0x7fff001fee13 = 0xd;
    *(uint8_t*)0x7fff001fee12 = 0xd4;
    *(uint8_t*)0x7fff001fee11 = 0xdb;
    *(uint64_t*)0x7fff001fee10 = v2846;

    // 0x1421c8deb: mov qword ptr [rbp - 0xe8], rbx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x7f;
    *(uint8_t*)0x7fff001fed4c = 0xff;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x1f;
    *(uint8_t*)0x7fff001fed49 = 0xf0;
    *(uint64_t*)0x7fff001fed48 = v2844;

    // 0x1421c8df5: mov qword ptr [rbp - 0xf8], r9
    *(uint8_t*)0x7fff001fed3f = 0x94;
    *(uint8_t*)0x7fff001fed3e = 0xe1;
    *(uint8_t*)0x7fff001fed3d = 0x3f;
    *(uint8_t*)0x7fff001fed3c = 0x3c;
    *(uint8_t*)0x7fff001fed3b = 0xf5;
    *(uint8_t*)0x7fff001fed3a = 0xd8;
    *(uint8_t*)0x7fff001fed39 = 0x3c;
    *(uint64_t*)0x7fff001fed38 = v3605;

    // 0x1421c8e00: mov qword ptr [rcx + r10], rsi
    *(uint8_t*)0x7fff001fed0f = 0xe8;
    *(uint8_t*)0x7fff001fed0e = 0x71;
    *(uint8_t*)0x7fff001fed0d = 0xea;
    *(uint8_t*)0x7fff001fed0c = 0x3e;
    *(uint8_t*)0x7fff001fed0b = 0x16;
    *(uint8_t*)0x7fff001fed0a = 0x83;
    *(uint8_t*)0x7fff001fed09 = 0x85;
    *(uint64_t*)0x7fff001fed08 = v3624;

    // 0x1421c8e29: mov qword ptr [rbp - 0xd8], r10
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x7f;
    *(uint8_t*)0x7fff001fed5c = 0xff;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x1f;
    *(uint8_t*)0x7fff001fed59 = 0xf0;
    *(uint64_t*)0x7fff001fed58 = v3668;

    // 0x1421c8e45: mov r9d, eax
    *(bytes<0>*)<sym> = t438;

    // 0x1421c8e4c: lea ecx, [rax + 0x19]
    *(bytes<0>*)<sym> = t439;

    // 0x1421c8e52: cmp cl, 0x19
    *(bytes<0>*)<sym> = t440;

    // 0x1421c8e59: movzx r10d, al
    *(bytes<0>*)<sym> = t441;
    *(bytes<0>*)<sym> = t442;

    // 0x1421c8ee0: mov qword ptr [rbp - 0xd0], r12
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x7f;
    *(uint8_t*)0x7fff001fed64 = 0xff;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x1f;
    *(uint8_t*)0x7fff001fed61 = 0xee;
    *(uint64_t*)0x7fff001fed60 = v2673;

    // 0x1421c8f4c: mov ebx, eax
    *(bytes<0>*)<sym> = t438;

    // 0x1421c8f4e: shr ebx, 7
    *(bytes<0>*)<sym> = t443;

    // 0x1421c8f75: movzx ecx, r9b
    *(bytes<0>*)<sym> = t444;
    *(bytes<0>*)<sym> = t445;

    // 0x1421c8f79: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t446;
    *(uint8_t*)0x7fff001fee0e = t447;
    *(uint8_t*)0x7fff001fee0d = t448;
    *(uint8_t*)0x7fff001fee0c = t449;
    *(uint8_t*)0x7fff001fee0b = t450;
    *(uint8_t*)0x7fff001fee0a = t451;
    *(uint8_t*)0x7fff001fee09 = t452;
    *(uint64_t*)0x7fff001fee08 = v4106;

    // 0x1421c8f7d: and ecx, 1
    *(bytes<0>*)<sym> = t453;

    // 0x1421c9017: mov qword ptr [rbp - 0xb8], r12
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v4295;

    // 0x1421c9021: cmp rcx, r10
    *(bytes<0>*)<sym> = 0x0;

    // 0x1421c905f: cmp r9, r11
    *(bytes<0>*)<sym> = v4180;

    // 0x1421c9065: cmp rdx, r11
    *(bytes<0>*)<sym> = v4235;

    // 0x1421c9084: cmp r10, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1421c90b2: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x46;
    *(uint8_t*)0x7fff001fed6e = 0x50;
    *(uint8_t*)0x7fff001fed6d = 0x54;
    *(uint8_t*)0x7fff001fed6c = 0x5b;
    *(uint8_t*)0x7fff001fed6b = 0x62;
    *(uint8_t*)0x7fff001fed6a = 0x92;
    *(uint8_t*)0x7fff001fed69 = 0x1b;
    *(uint64_t*)0x7fff001fed68 = v4519;

    // 0x1421c9155: mov qword ptr [rbp - 0xa0], r11
    *(uint8_t*)0x7fff001fed97 = 0x46;
    *(uint8_t*)0x7fff001fed96 = 0x50;
    *(uint8_t*)0x7fff001fed95 = 0x54;
    *(uint8_t*)0x7fff001fed94 = 0x5b;
    *(uint8_t*)0x7fff001fed93 = 0x62;
    *(uint8_t*)0x7fff001fed92 = 0x92;
    *(uint8_t*)0x7fff001fed91 = 0x1b;
    *(uint64_t*)0x7fff001fed90 = v4735;

    // 0x1421c915f: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0xf6;
    *(uint8_t*)0x7fff001fed56 = 0x2a;
    *(uint8_t*)0x7fff001fed55 = 0x4;
    *(uint8_t*)0x7fff001fed54 = 0xb5;
    *(uint8_t*)0x7fff001fed53 = 0xef;
    *(uint8_t*)0x7fff001fed52 = 0x19;
    *(uint8_t*)0x7fff001fed51 = 0x11;
    *(uint64_t*)0x7fff001fed50 = v4754;

    // 0x1421c9188: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v4805;

    // 0x1421c91d0: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v4892;

    // 0x1421c921a: cmp r9, rax
    *(bytes<0>*)<sym> = 0x4a26aab668a871ec;

    // 0x1421c9220: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v4996;

    // 0x1421c92e6: mov qword ptr [rbp - 0x40], rbx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5020;

    // 0x1421c92f4: mov qword ptr [rbp - 0x10], r9
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5232;

    // 0x1421c934e: cmp r10, rcx
    *(bytes<0>*)<sym> = t454;

    // 0x1421c935b: movzx ecx, r9b
    *(bytes<0>*)<sym> = t455;
    *(bytes<0>*)<sym> = t456;

    // 0x1421c935f: and r15d, ecx
    *(bytes<0>*)<sym> = t457;

    // 0x1421c93a8: mov qword ptr [rbp - 0x38], r15
    *(uint8_t*)0x7fff001fedff = t458;
    *(uint8_t*)0x7fff001fedfe = t459;
    *(uint8_t*)0x7fff001fedfd = t460;
    *(uint8_t*)0x7fff001fedfc = t461;
    *(uint8_t*)0x7fff001fedfb = t462;
    *(uint8_t*)0x7fff001fedfa = t463;
    *(uint8_t*)0x7fff001fedf9 = t464;
    *(uint64_t*)0x7fff001fedf8 = v5359;

    // 0x1421c94b1: mov qword ptr [rbp - 0x90], r8
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v5755;

    // 0x1421c94e5: mov qword ptr [rbp - 0x98], r10
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v5811;

    // 0x1421c9524: mov qword ptr [rbp - 0x88], rbx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v5886;

    // 0x1421c9569: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = t465;
    *(uint8_t*)0x7fff001fee1e = t466;
    *(uint8_t*)0x7fff001fee1d = t467;
    *(uint8_t*)0x7fff001fee1c = t468;
    *(uint8_t*)0x7fff001fee1b = t469;
    *(uint8_t*)0x7fff001fee1a = t470;
    *(uint8_t*)0x7fff001fee19 = t471;
    *(uint64_t*)0x7fff001fee18 = v5994;

    // 0x1421c95cd: mov qword ptr [rbp - 0x80], r15
    *(uint8_t*)0x7fff001fedb7 = t472;
    *(uint8_t*)0x7fff001fedb6 = t473;
    *(uint8_t*)0x7fff001fedb5 = t474;
    *(uint8_t*)0x7fff001fedb4 = t475;
    *(uint8_t*)0x7fff001fedb3 = t476;
    *(uint8_t*)0x7fff001fedb2 = t477;
    *(uint8_t*)0x7fff001fedb1 = t478;
    *(uint64_t*)0x7fff001fedb0 = v6106;

    // 0x1421c95d7: mov eax, edi
    *(bytes<0>*)<sym> = t479;

    // 0x1421c95d9: and eax, 0x7cd721
    *(bytes<0>*)<sym> = t480;

    // 0x1421c95de: add eax, eax
    *(bytes<0>*)<sym> = t481;

    // 0x1421c95e0: lea edx, [r13 - 0x328df]
    *(bytes<0>*)<sym> = t482;

    // 0x1421c95ed: and edx, r10d
    *(bytes<0>*)<sym> = t483;

    // 0x1421c95f0: neg eax
    *(bytes<0>*)<sym> = t484;

    // 0x1421c95f2: lea r11d, [rax + r13]
    *(bytes<0>*)<sym> = t485;

    // 0x1421c95f6: add r11d, 0xfffcd721
    *(bytes<0>*)<sym> = t486;

    // 0x1421c95fd: and r11d, r10d
    *(bytes<0>*)<sym> = t487;

    // 0x1421c960e: and ecx, 0xff9144d7
    *(bytes<0>*)<sym> = t488;

    // 0x1421c9616: cmp edx, 0xfcd721
    *(bytes<0>*)<sym> = t489;

    // 0x1421c9622: cmp r11d, edx
    *(bytes<0>*)<sym> = t490;

    // 0x1421c9628: lea edx, [rsi + rax]
    *(bytes<0>*)<sym> = t491;

    // 0x1421c962b: add edx, 0xffc8a26b
    *(bytes<0>*)<sym> = t492;

    // 0x1421c9634: and r13d, r10d
    *(bytes<0>*)<sym> = t493;

    // 0x1421c9637: sub edx, ecx
    *(bytes<0>*)<sym> = t494;

    // 0x1421c9639: sub edx, ebx
    *(bytes<0>*)<sym> = t495;

    // 0x1421c963b: and r10d, edx
    *(bytes<0>*)<sym> = t496;

    // 0x1421c9645: lea r15d, [rsi + rax]
    *(bytes<0>*)<sym> = t491;

    // 0x1421c9654: and edi, 0x3cd3
    *(bytes<0>*)<sym> = t497;

    // 0x1421c966e: test r15d, 0xffffff
    *(bytes<0>*)<sym> = t498;

    // 0x1421c9678: and eax, esi
    *(bytes<0>*)<sym> = t499;

    // 0x1421c967c: cmp r13d, 0xc8a26b
    *(bytes<0>*)<sym> = t500;

    // 0x1421c9687: or esi, eax
    *(bytes<0>*)<sym> = t501;

    // 0x1421c9689: add ecx, ebx
    *(bytes<0>*)<sym> = t502;

    // 0x1421c968b: neg ecx
    *(bytes<0>*)<sym> = t503;

    // 0x1421c968f: test ecx, 0xffffff
    *(bytes<0>*)<sym> = t504;

    // 0x1421c9698: and eax, ebx
    *(bytes<0>*)<sym> = t505;

    // 0x1421c969c: cmp r10d, r13d
    *(bytes<0>*)<sym> = t506;

    // 0x1421c96b7: mov qword ptr [rbx + r10], r15
    *(uint8_t*)0x7fff001ff00f = 0x46;
    *(uint8_t*)0x7fff001ff00e = 0x50;
    *(uint8_t*)0x7fff001ff00d = 0x54;
    *(uint8_t*)0x7fff001ff00c = 0x5b;
    *(uint8_t*)0x7fff001ff00b = 0x62;
    *(uint8_t*)0x7fff001ff00a = 0x92;
    *(uint8_t*)0x7fff001ff009 = 0x1b;
    *(uint64_t*)0x7fff001ff008 = v6473;

    // 0x1421c96bb: or ecx, eax
    *(bytes<0>*)<sym> = t507;

    // 0x1421c96bd: add ecx, edi
    *(bytes<0>*)<sym> = t508;

    // 0x1421c96bf: imul ecx, edx
    *(bytes<0>*)<sym> = t509;

    // 0x1421c96c2: add esi, r14d
    *(bytes<0>*)<sym> = t510;

    // 0x1421c96c5: lea eax, [rcx + rsi]
    *(bytes<0>*)<sym> = t511;

    // 0x1421c96c8: add eax, 0xffff9e69
    *(bytes<0>*)<sym> = t512;

    // 0x1421c973d: mov qword ptr [rax], rcx
    *(uint8_t*)0x7fff001fee47 = t513;
    *(uint8_t*)0x7fff001fee46 = t514;
    *(uint8_t*)0x7fff001fee45 = t515;
    *(uint8_t*)0x7fff001fee44 = t516;
    *(uint8_t*)0x7fff001fee43 = t517;
    *(uint8_t*)0x7fff001fee42 = t518;
    *(uint8_t*)0x7fff001fee41 = t519;
    *(uint64_t*)0x7fff001fee40 = v6670;

    // 0x1421c9740: mov qword ptr [rax + 8], r12
    *(uint8_t*)0x7fff001fee4f = t520;
    *(uint8_t*)0x7fff001fee4e = t521;
    *(uint8_t*)0x7fff001fee4d = t522;
    *(uint8_t*)0x7fff001fee4c = t523;
    *(uint8_t*)0x7fff001fee4b = t524;
    *(uint8_t*)0x7fff001fee4a = t525;
    *(uint8_t*)0x7fff001fee49 = t526;
    *(uint64_t*)0x7fff001fee48 = v6660;

    // 0x1421c9802: mov qword ptr [r12 + 0x50], rdi
    *(uint8_t*)0x7fff001fee97 = t527;
    *(uint8_t*)0x7fff001fee96 = t528;
    *(uint8_t*)0x7fff001fee95 = t529;
    *(uint8_t*)0x7fff001fee94 = t530;
    *(uint8_t*)0x7fff001fee93 = t531;
    *(uint8_t*)0x7fff001fee92 = t532;
    *(uint8_t*)0x7fff001fee91 = t533;
    *(uint64_t*)0x7fff001fee90 = v6894;

    // 0x1421c9821: movzx ebx, cl
    *(bytes<0>*)<sym> = t534;
    *(bytes<0>*)<sym> = t535;

    // 0x1421c9831: mov qword ptr [r12 + 0x88], rsi
    *(uint8_t*)0x7fff001feecf = t536;
    *(uint8_t*)0x7fff001feece = t537;
    *(uint8_t*)0x7fff001feecd = t538;
    *(uint8_t*)0x7fff001feecc = t539;
    *(uint8_t*)0x7fff001feecb = t540;
    *(uint8_t*)0x7fff001feeca = t541;
    *(uint8_t*)0x7fff001feec9 = t542;
    *(uint64_t*)0x7fff001feec8 = v6960;

    // 0x1421c98b4: mov qword ptr [r12 + 0xa8], rcx
    *(uint8_t*)0x7fff001feeef = t543;
    *(uint8_t*)0x7fff001feeee = t544;
    *(uint8_t*)0x7fff001feeed = t545;
    *(uint8_t*)0x7fff001feeec = t546;
    *(uint8_t*)0x7fff001feeeb = t547;
    *(uint8_t*)0x7fff001feeea = t548;
    *(uint8_t*)0x7fff001feee9 = t549;
    *(uint64_t*)0x7fff001feee8 = v7093;

    // 0x1421c9932: mov qword ptr [r12 + 0xf0], r10
    *(uint8_t*)0x7fff001fef37 = t550;
    *(uint8_t*)0x7fff001fef36 = t551;
    *(uint8_t*)0x7fff001fef35 = t552;
    *(uint8_t*)0x7fff001fef34 = t553;
    *(uint8_t*)0x7fff001fef33 = t554;
    *(uint8_t*)0x7fff001fef32 = t555;
    *(uint8_t*)0x7fff001fef31 = t556;
    *(uint64_t*)0x7fff001fef30 = v7258;

    // 0x1421c994b: mov qword ptr [r12 + 0x100], rdx
    *(uint8_t*)0x7fff001fef47 = t557;
    *(uint8_t*)0x7fff001fef46 = t558;
    *(uint8_t*)0x7fff001fef45 = t559;
    *(uint8_t*)0x7fff001fef44 = t560;
    *(uint8_t*)0x7fff001fef43 = t561;
    *(uint8_t*)0x7fff001fef42 = t562;
    *(uint8_t*)0x7fff001fef41 = t563;
    *(uint64_t*)0x7fff001fef40 = v7291;

    // 0x1421c9953: mov edx, dword ptr [rbp - 0x70]
    *(bytes<0>*)<sym> = t564;

    // 0x1421c9967: mov qword ptr [r12 + 0x150], rdx
    *(uint8_t*)0x7fff001fef97 = t565;
    *(uint8_t*)0x7fff001fef96 = t566;
    *(uint8_t*)0x7fff001fef95 = t567;
    *(uint8_t*)0x7fff001fef94 = t568;
    *(uint8_t*)0x7fff001fef93 = t569;
    *(uint8_t*)0x7fff001fef92 = t570;
    *(uint8_t*)0x7fff001fef91 = t571;
    *(uint64_t*)0x7fff001fef90 = v7327;

    // 0x1421c99c2: mov qword ptr [r12 + 0x158], rdx
    *(uint8_t*)0x7fff001fef9f = t572;
    *(uint8_t*)0x7fff001fef9e = t573;
    *(uint8_t*)0x7fff001fef9d = t574;
    *(uint8_t*)0x7fff001fef9c = t575;
    *(uint8_t*)0x7fff001fef9b = t576;
    *(uint8_t*)0x7fff001fef9a = t577;
    *(uint8_t*)0x7fff001fef99 = t578;
    *(uint64_t*)0x7fff001fef98 = v7463;

    // 0x1421c9a13: mov qword ptr [r12 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t579;
    *(uint8_t*)0x7fff001fefb6 = t580;
    *(uint8_t*)0x7fff001fefb5 = t581;
    *(uint8_t*)0x7fff001fefb4 = t582;
    *(uint8_t*)0x7fff001fefb3 = t583;
    *(uint8_t*)0x7fff001fefb2 = t584;
    *(uint8_t*)0x7fff001fefb1 = t585;
    *(uint64_t*)0x7fff001fefb0 = v7588;

    // 0x1421c9a58: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0xd6;
    *(uint8_t*)0x7fff001fefde = 0x1e;
    *(uint8_t*)0x7fff001fefdd = 0x33;
    *(uint8_t*)0x7fff001fefdc = 0xf;
    *(uint8_t*)0x7fff001fefdb = 0xf;
    *(uint8_t*)0x7fff001fefda = 0x10;
    *(uint8_t*)0x7fff001fefd9 = 0x65;
    *(uint64_t*)0x7fff001fefd8 = v7655;

    // 0x140471609: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x47;
    *(uint8_t*)0x7fff001fee39 = 0x16;
    *(uint64_t*)0x7fff001fee38 = 0x14047160e;

    // 0x140471616: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x47;
    *(uint8_t*)0x7fff001feff9 = 0x16;
    *(uint64_t*)0x7fff001feff8 = 0x14047161a;

    // 0x4650545b62921b7e: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t586;
    *(uint8_t*)0x4650545b62921b7e = t586;

    // 0x4650545b62921b80: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t587;
    *(uint8_t*)0x4650545b62921b7e = t587;

    // 0x4650545b62921b82: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t588;
    *(uint8_t*)0x4650545b62921b7e = t588;

    // 0x4650545b62921b84: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t589;
    *(uint8_t*)0x4650545b62921b7e = t589;

    // 0x4650545b62921b86: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t590;
    *(uint8_t*)0x4650545b62921b7e = t590;

    // 0x4650545b62921b88: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t591;
    *(uint8_t*)0x4650545b62921b7e = t591;

    // 0x4650545b62921b8a: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t592;
    *(uint8_t*)0x4650545b62921b7e = t592;

    // 0x4650545b62921b8c: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t593;
    *(uint8_t*)0x4650545b62921b7e = t593;

    // 0x4650545b62921b8e: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t594;
    *(uint8_t*)0x4650545b62921b7e = t594;

    // 0x4650545b62921b90: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t595;
    *(uint8_t*)0x4650545b62921b7e = t595;

    // 0x4650545b62921b92: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t596;
    *(uint8_t*)0x4650545b62921b7e = t596;

    // 0x4650545b62921b94: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t597;
    *(uint8_t*)0x4650545b62921b7e = t597;

    // 0x4650545b62921b96: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t598;
    *(uint8_t*)0x4650545b62921b7e = t598;

    // 0x4650545b62921b98: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t599;
    *(uint8_t*)0x4650545b62921b7e = t599;

    // 0x4650545b62921b9a: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t600;
    *(uint8_t*)0x4650545b62921b7e = t600;

    // 0x4650545b62921b9c: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t601;
    *(uint8_t*)0x4650545b62921b7e = t601;

    // 0x4650545b62921b9e: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t602;
    *(uint8_t*)0x4650545b62921b7e = t602;

    // 0x4650545b62921ba0: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t603;
    *(uint8_t*)0x4650545b62921b7e = t603;

    // 0x4650545b62921ba2: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t604;
    *(uint8_t*)0x4650545b62921b7e = t604;

    // 0x4650545b62921ba4: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t605;
    *(uint8_t*)0x4650545b62921b7e = t605;

    // 0x4650545b62921ba6: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t606;
    *(uint8_t*)0x4650545b62921b7e = t606;

    // 0x4650545b62921ba8: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t607;
    *(uint8_t*)0x4650545b62921b7e = t607;

    // 0x4650545b62921baa: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t608;
    *(uint8_t*)0x4650545b62921b7e = t608;

    // 0x4650545b62921bac: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t609;
    *(uint8_t*)0x4650545b62921b7e = t609;

    // 0x4650545b62921bae: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t610;
    *(uint8_t*)0x4650545b62921b7e = t610;

    // 0x4650545b62921bb0: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t611;
    *(uint8_t*)0x4650545b62921b7e = t611;

    // 0x4650545b62921bb2: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t612;
    *(uint8_t*)0x4650545b62921b7e = t612;

    // 0x4650545b62921bb4: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t613;
    *(uint8_t*)0x4650545b62921b7e = t613;

    // 0x4650545b62921bb6: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t614;
    *(uint8_t*)0x4650545b62921b7e = t614;

    // 0x4650545b62921bb8: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t615;
    *(uint8_t*)0x4650545b62921b7e = t615;

    // 0x4650545b62921bba: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t616;
    *(uint8_t*)0x4650545b62921b7e = t616;

    // 0x4650545b62921bbc: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t617;
    *(uint8_t*)0x4650545b62921b7e = t617;

    // 0x4650545b62921bbe: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t618;
    *(uint8_t*)0x4650545b62921b7e = t618;

    // 0x4650545b62921bc0: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t619;
    *(uint8_t*)0x4650545b62921b7e = t619;

    // 0x4650545b62921bc2: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t620;
    *(uint8_t*)0x4650545b62921b7e = t620;

    // 0x4650545b62921bc4: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t621;
    *(uint8_t*)0x4650545b62921b7e = t621;

    // 0x4650545b62921bc6: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t622;
    *(uint8_t*)0x4650545b62921b7e = t622;

    // 0x4650545b62921bc8: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t623;
    *(uint8_t*)0x4650545b62921b7e = t623;

    // 0x4650545b62921bca: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t624;
    *(uint8_t*)0x4650545b62921b7e = t624;

    // 0x4650545b62921bcc: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t625;
    *(uint8_t*)0x4650545b62921b7e = t625;

    // 0x4650545b62921bce: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t626;
    *(uint8_t*)0x4650545b62921b7e = t626;

    // 0x4650545b62921bd0: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t627;
    *(uint8_t*)0x4650545b62921b7e = t627;

    // 0x4650545b62921bd2: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = t628;
    *(uint8_t*)0x4650545b62921b7e = t628;
```
