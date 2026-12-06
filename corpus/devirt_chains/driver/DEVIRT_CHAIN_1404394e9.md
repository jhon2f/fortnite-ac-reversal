# Devirtualized pseudocode — chain driver_1404394e9

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1404394e9` |
| seed | `0x68d6a95b318770c6` |
| insns_emulated | `4000` |
| expected_insns | `2041` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd2549a` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1924 |
| raw mem_writes | 5635 |
| stmts after lifting | 3919 |
| constant-only writes before fold | 1972 |
| constant-only writes after fold  | 1972 |
| byte-stores coalesced | 193 |
| stmts killed by DCE | 1352 |
| CSE duplicate RHS avoided | 73 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 2.69 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd2549c
```

## CSE common sub-expressions

```
    t1 = zext<?>(v2872)
    t2 = zext<?>(v2883)
    t3 = zext<?>(v2891)
    t4 = zext<?>(v2907)
    t5 = concat(0x0, (((~(v2960) & ~(v2964)) == 1) ? 0x1 : 0x0))
    t6 = zext<?>(v3001)
    t7 = zext<?>(v3010)
    t8 = zext<?>(v3018)
    t9 = zext<?>(v3026)
   t10 = zext<?>(v3034)
   t11 = zext<?>(v3037)
   t12 = zext<?>(v3054)
   t13 = concat(extract<63:8>(v3055), ((v3068 == 1) ? 0x1 : 0x0))
   t14 = concat(0x0, ((((~(v2960) & ~(v2964)) == 1) ? 0x1 : 0x0) & ((v3068 == 1) ? 0x1 : 0x0)))
   t15 = concat(extract<63:8>(v3011), (((~(v3081) & ~(v3085)) == 1) ? 0x1 : 0x0))
   t16 = concat(extract<63:8>(v3011), ((((~(v3081) & ~(v3085)) == 1) ? 0x1 : 0x0) | ((((~(v2960) & ~(v2964)) == 1) ? 0x1 : 0x0) & ((v3068 == 1) ? 0x1 : 0x0))))
   t17 = concat(extract<63:8>(v3055), 0x1)
   t18 = concat(extract<63:8>(v3011), (((((~(v3081) & ~(v3085)) == 1) ? 0x1 : 0x0) | ((((~(v2960) & ~(v2964)) == 1) ? 0x1 : 0x0) & ((v3068 == 1) ? 0x1 : 0x0))) + extract<7:0>(v3037)))
   t19 = zext<?>(v3146)
   t20 = zext<?>(v3149)
   t21 = zext<?>(v3157)
   t22 = zext<?>(v3165)
   t23 = (v3175 ^ v3173)
   t24 = (v3177 * v3173)
   t25 = (v3188 >> 0x3c)
   t26 = (v3197 >> 0x20)
   t27 = (v3199 >> (zext<64>(extract<7:0>(v3190)) & 0x3f))
   t28 = (v3206 ^ v3184)
   t29 = (v3213 * v3173)
   t30 = (v3226 ^ v3224)
   t31 = (v3228 * v3224)
   t32 = (v3239 >> 0x3c)
   t33 = (v3248 >> 0x20)
   t34 = (v3250 >> (zext<64>(extract<7:0>(v3241)) & 0x3f))
   t35 = (v3257 ^ v3235)
   t36 = (v3264 * v3224)
   t37 = (v3271 ^ v3220)
   t38 = (v3282 ^ v3275)
   t39 = (v3293 ^ v3291)
   t40 = (v3295 * v3291)
   t41 = (v3306 >> 0x3c)
   t42 = (v3315 >> 0x20)
   t43 = (v3317 >> (zext<64>(extract<7:0>(v3308)) & 0x3f))
   t44 = (v3324 ^ v3302)
   t45 = (v3331 * v3291)
   t46 = (v3338 ^ v3220)
   t47 = (v3360 ^ v3342)
   t48 = (v3362 | v3284)
   t49 = concat(0x0, ((v3381 == 1) ? 0x1 : 0x0))
   t50 = (v3387 ^ v3385)
   t51 = (v3389 * v3385)
   t52 = (v3400 >> 0x3c)
   t53 = (v3409 >> 0x20)
   t54 = (v3411 >> (zext<64>(extract<7:0>(v3402)) & 0x3f))
   t55 = (v3418 ^ v3396)
   t56 = (v3425 * v3385)
   t57 = (v3432 ^ v3220)
   t58 = concat(0x0, ((v3451 == 1) ? 0x1 : 0x0))
   t59 = zext<?>(v3461)
   t60 = (v3455 * v3462)
   t61 = (v3598 - v3480)
   t62 = (v3616 + v3480)
   t63 = (v3624 + v3639)
   t64 = (v4107 * v4109)
   t65 = (v4115 - v4111)
   t66 = (v4131 + v4111)
   t67 = (v4139 + v4147)
   t68 = (v4204 * v4109)
   t69 = (v4212 - v4220)
   t70 = (v4247 + v4220)
   t71 = (v4255 + v4232)
   t72 = (v4456 >> 0x28)
   t73 = (v4509 & v4507)
   t74 = (v4518 & v4021)
   t75 = (v4647 >> 0x24)
   t76 = (v4592 & v4507)
   t77 = (v4019 >> 0x25)
   t78 = zext<?>(v4692)
   t79 = (v4594 & v4507)
   t80 = (v4716 << 0x25)
   t81 = (v4724 | v4701)
   t82 = (v4740 & v4738)
   t83 = (v4760 >> 0x26)
   t84 = zext<?>(v4839)
   t85 = (v4852 >> 0x17)
   t86 = zext<?>(v4879)
   t87 = zext<?>(v4882)
   t88 = zext<?>(v4890)
   t89 = zext<?>(v4898)
   t90 = (v4906 >> 0x18)
   t91 = zext<?>(v4926)
   t92 = zext<?>(v4929)
   t93 = zext<?>(v4981)
   t94 = zext<?>(v5005)
   t95 = (v4997 << 0x18)
   t96 = (v4899 | v5013)
   t97 = (v5029 >> 0x30)
   t98 = concat(0x0, (((~(v5070) & ~(v5074)) == 1) ? 0x1 : 0x0))
   t99 = zext<?>(v5109)
  t100 = zext<?>(v5188)
  t101 = zext<?>(v5197)
  t102 = (v5214 & v5020)
  t103 = (v5206 << 0x30)
  t104 = (v5216 | v5223)
  t105 = (v5230 - v4731)
  t106 = (v3166 ^ v5709)
  t107 = (v5711 * v5709)
  t108 = (v5722 >> 0x3c)
  t109 = (v5731 >> 0x20)
  t110 = (v5733 >> (zext<64>(extract<7:0>(v5724)) & 0x3f))
  t111 = (v5740 ^ v5718)
  t112 = (v5755 * v5709)
  t113 = (v5762 ^ v3220)
  t114 = (v5794 + v5786)
  t115 = (v5808 ^ v5804)
  t116 = (v5810 * v5804)
  t117 = (v5821 >> 0x3c)
  t118 = (v5830 >> 0x20)
  t119 = (v5832 >> (zext<64>(extract<7:0>(v5823)) & 0x3f))
  t120 = (v5839 ^ v5817)
  t121 = (v5866 * v5804)
  t122 = (v5879 ^ v5877)
  t123 = (v5881 * v5877)
  t124 = (v5892 >> 0x3c)
  t125 = (v5901 >> 0x20)
  t126 = (v5903 >> (zext<64>(extract<7:0>(v5894)) & 0x3f))
  t127 = (v5910 ^ v5888)
  t128 = (v5917 * v5877)
  t129 = (v5924 ^ v5873)
  t130 = (v5935 ^ v5928)
  t131 = (v5946 ^ v5944)
  t132 = (v5948 * v5944)
  t133 = (v5959 >> 0x3c)
  t134 = (v5968 >> 0x20)
  t135 = (v5970 >> (zext<64>(extract<7:0>(v5961)) & 0x3f))
  t136 = (v5977 ^ v5955)
  t137 = (v5984 * v5944)
  t138 = (v5991 ^ v5873)
  t139 = (v6002 ^ v5995)
  t140 = (v6004 | v5937)
  t141 = concat(extract<63:8>(v5937), ((v6081 == 1) ? 0x1 : 0x0))
  t142 = (v6087 ^ v6085)
  t143 = (v6089 * v6085)
  t144 = (v6100 >> 0x3c)
  t145 = (v6109 >> 0x20)
  t146 = (v6111 >> (zext<64>(extract<7:0>(v6102)) & 0x3f))
  t147 = concat(extract<63:8>(v5937), 0x0)
  t148 = (v6118 ^ v6096)
  t149 = (v6132 * v6085)
  t150 = (v6139 ^ v5873)
  t151 = concat(0x0, ((v6165 == 1) ? 0x1 : 0x0))
  t152 = (v6173 ^ v6171)
  t153 = (v6175 * v6171)
  t154 = (v6186 >> 0x3c)
  t155 = (v6195 >> 0x20)
  t156 = (v6197 >> (zext<64>(extract<7:0>(v6188)) & 0x3f))
  t157 = (v6204 ^ v6182)
  t158 = (v6231 * v6171)
  t159 = (v6238 ^ v5873)
  t160 = (v6275 + v6267)
  t161 = (v6821 - v6823)
  t162 = (v6870 - v6823)
  t163 = (v6823 + v6864)
  t164 = (v6872 - v6864)
  t165 = (v6825 - v6864)
  t166 = (v6960 - v6953)
  t167 = (v6970 + v6962)
  t168 = (v7019 + v7086)
  t169 = (v7450 + v7437)
  t170 = (v7431 + v7467)
  t171 = (v7437 + v7479)
  t172 = (v7481 - v7467)
  t173 = (v7452 - v7467)
  t174 = (v7747 + v2796)
  t175 = (v7759 + v7741)
  t176 = (v7479 - v7786)
  t177 = (v7801 + v7793)
  t178 = (v7820 + v7828)
  t179 = (v7862 - v7860)
  t180 = (v7864 - v7853)
  t181 = (v7882 + v7880)
  t182 = (v7906 + v7892)
  t183 = (v7985 + v7977)
  t184 = (v8017 + v8009)
  t185 = (v8625 * v8782)
  t186 = (v8784 + v8491)
  t187 = (v9547 ^ v9543)
  t188 = (v9549 * v9543)
  t189 = (v9560 >> 0x3c)
  t190 = (v9569 >> 0x20)
  t191 = (v9571 >> (zext<64>(extract<7:0>(v9562)) & 0x3f))
  t192 = (v9578 ^ v9556)
  t193 = (v9604 * v9543)
  t194 = (v9617 ^ v9615)
  t195 = (v9621 * v9615)
  t196 = (v9632 >> 0x3c)
  t197 = (v9641 >> 0x20)
  t198 = (v9643 >> (zext<64>(extract<7:0>(v9634)) & 0x3f))
  t199 = (v9650 ^ v9628)
  t200 = (v9668 ^ v9666)
  t201 = (v9670 * v9666)
  t202 = (v9681 >> 0x3c)
  t203 = (v9690 >> 0x20)
  t204 = (v9692 >> (zext<64>(extract<7:0>(v9683)) & 0x3f))
  t205 = (v9664 * v9615)
  t206 = (v9699 ^ v9677)
  t207 = (v9710 * v9666)
  t208 = (v9717 ^ v9611)
  t209 = (v9730 ^ v9728)
  t210 = (v9732 * v9728)
  t211 = (v9743 >> 0x3c)
  t212 = (v9752 >> 0x20)
  t213 = (v9754 >> (zext<64>(extract<7:0>(v9745)) & 0x3f))
  t214 = (v9768 ^ v9721)
  t215 = (v9761 ^ v9739)
  t216 = (v9777 * v9728)
  t217 = (v9784 ^ v9611)
  t218 = (v9795 ^ v9788)
  t219 = (v9706 ^ v9611)
  t220 = (v9846 + v9828)
  t221 = (v9797 | v9770)
  t222 = concat(0x0, ((v9868 == 1) ? 0x1 : 0x0))
  t223 = (v9874 ^ v9872)
  t224 = (v9876 * v9872)
  t225 = (v9887 >> 0x3c)
  t226 = (v9896 >> 0x20)
  t227 = (v9898 >> (zext<64>(extract<7:0>(v9889)) & 0x3f))
  t228 = (v9905 ^ v9883)
  t229 = (v9912 * v9872)
  t230 = (v9919 ^ v9611)
  t231 = concat(0x0, ((v9945 == 1) ? 0x1 : 0x0))
  t232 = (v9955 ^ v9951)
  t233 = (v9957 * v9951)
  t234 = (v9968 >> 0x3c)
  t235 = (v9977 >> 0x20)
  t236 = (v9979 >> (zext<64>(extract<7:0>(v9970)) & 0x3f))
  t237 = zext<?>(v9993)
  t238 = (v9986 ^ v9964)
  t239 = (v10014 * v9951)
  t240 = (v10027 ^ v10025)
  t241 = (v10029 * v10025)
  t242 = (v10040 >> 0x3c)
  t243 = (v10049 >> 0x20)
  t244 = (v10051 >> (zext<64>(extract<7:0>(v10042)) & 0x3f))
  t245 = (v10058 ^ v10036)
  t246 = (v10065 * v10025)
  t247 = (v10021 ^ v10072)
  t248 = (v10085 ^ v10083)
  t249 = (v10087 * v10083)
  t250 = (v10098 >> 0x3c)
  t251 = (v10107 >> 0x20)
  t252 = (v10109 >> (zext<64>(extract<7:0>(v10100)) & 0x3f))
  t253 = (v10123 ^ v10076)
  t254 = (v10116 ^ v10094)
  t255 = (v10145 * v10083)
  t256 = (v10152 ^ v10072)
  t257 = (v10165 ^ v10163)
  t258 = (v10167 * v10163)
  t259 = (v10178 >> 0x3c)
  t260 = (v10187 >> 0x20)
  t261 = (v10189 >> (zext<64>(extract<7:0>(v10180)) & 0x3f))
  t262 = (v10203 ^ v10156)
  t263 = (v10196 ^ v10174)
  t264 = (v10225 * v10163)
  t265 = (v10232 ^ v10072)
  t266 = (v10243 ^ v10236)
  t267 = (v9848 * v10001)
  t268 = (v10306 - v10265)
  t269 = (v10320 | v10132)
  t270 = (v10322 | v10252)
  t271 = concat(0x0, ((v10341 == 1) ? 0x1 : 0x0))
  t272 = (v9953 ^ v10345)
  t273 = (v10347 * v10345)
  t274 = (v10358 >> 0x3c)
  t275 = (v10367 >> 0x20)
  t276 = (v10369 >> (zext<64>(extract<7:0>(v10360)) & 0x3f))
  t277 = (v10376 ^ v10354)
  t278 = (v10401 * v10345)
  t279 = (v10408 ^ v10072)
  t280 = (v10438 - v10430)
  t281 = (v10448 + v10440)
  t282 = (v10474 ^ v10470)
  t283 = (v10476 * v10470)
  t284 = (v10487 >> 0x3c)
  t285 = (v10496 >> 0x20)
  t286 = (v10498 >> (zext<64>(extract<7:0>(v10489)) & 0x3f))
  t287 = (v10514 ^ v10512)
  t288 = (v10516 * v10512)
  t289 = (v10527 >> 0x3c)
  t290 = (v10536 >> 0x20)
  t291 = (v10538 >> (zext<64>(extract<7:0>(v10529)) & 0x3f))
  t292 = (v10505 ^ v10483)
  t293 = (v10552 * v10470)
  t294 = (v10545 ^ v10523)
  t295 = (v10563 * v10512)
  t296 = (v10559 ^ v10570)
  t297 = (v10581 ^ v10574)
  t298 = (v10592 ^ v10590)
  t299 = (v10594 * v10590)
  t300 = (v10605 >> 0x3c)
  t301 = (v10614 >> 0x20)
  t302 = (v10616 >> (zext<64>(extract<7:0>(v10607)) & 0x3f))
  t303 = (v10623 ^ v10601)
  t304 = (v10630 * v10590)
  t305 = (v10637 ^ v10570)
  t306 = (v10648 ^ v10641)
  t307 = concat(extract<63:8>(v10601), 0x0)
  t308 = -(v10668)
  t309 = (v10678 - v10462)
  t310 = (v10650 | v10583)
  t311 = concat(0x0, ((v10710 == 1) ? 0x1 : 0x0))
  t312 = (v10765 ^ v10763)
  t313 = (v10767 * v10763)
  t314 = (v10778 >> 0x3c)
  t315 = (v10787 >> 0x20)
  t316 = (v10789 >> (zext<64>(extract<7:0>(v10780)) & 0x3f))
  t317 = (v10796 ^ v10774)
  t318 = (v10818 * v10763)
  t319 = (v10825 ^ v10570)
  t320 = concat(0x0, ((v10851 == 1) ? 0x1 : 0x0))
  t321 = (v10881 ^ v10879)
  t322 = (v10883 * v10879)
  t323 = (v10894 >> 0x3c)
  t324 = (v10903 >> 0x20)
  t325 = (v10905 >> (zext<64>(extract<7:0>(v10896)) & 0x3f))
  t326 = (v10912 ^ v10890)
  t327 = (v10919 * v10879)
  t328 = (v10926 ^ v10570)
  t329 = (v10937 + v10930)
  t330 = (v10939 + v10949)
  t331 = (v11027 + v10977)
  t332 = (v10949 + v11365)
  t333 = (v11407 + v11399)
  t334 = (v10462 + v8378)
  t335 = (v11496 & 0xffffffffffffff00)
  t336 = (v11505 | v11498)
  t337 = (v11514 * v11507)
  t338 = (v11548 * v11494)
  t339 = (v11575 * v11577)
  t340 = (v11516 - v11583)
  t341 = (v11567 - v11625)
  t342 = (v11552 - v11583)
  t343 = (v11816 * v11805)
  t344 = -(v11824)
  t345 = zext<?>(v11872)
  t346 = zext<?>(v11880)
  t347 = (v11895 - v11893)
  t348 = (v11897 * v11914)
  t349 = (v11932 + v11893)
  t350 = zext<?>(v11968)
  t351 = (v11870 >> 0x19)
  t352 = zext<?>(v12006)
  t353 = zext<?>(v12009)
  t354 = concat(0x0, (((~(v12026) & ~(v12030)) == 1) ? 0x1 : 0x0))
  t355 = concat(0x0, (((~(v12043) & ~(v12047)) == 1) ? 0x1 : 0x0))
  t356 = zext<?>(v12064)
  t357 = zext<?>(v12075)
  t358 = zext<?>(v12083)
  t359 = zext<?>(v12092)
  t360 = zext<?>(v12101)
  t361 = (v12093 << 0x19)
  t362 = (v12143 >> 0x32)
  t363 = zext<?>(v12154)
  t364 = concat(0x0, (((~(v12171) & ~(v12175)) == 1) ? 0x1 : 0x0))
  t365 = zext<?>(v12179)
  t366 = concat(0x0, ((v12200 == 1) ? 0x1 : 0x0))
  t367 = zext<?>(v12204)
  t368 = zext<?>(v12212)
  t369 = concat(0x0, (((~(v12229) & ~(v12233)) == 1) ? 0x1 : 0x0))
  t370 = zext<?>(v12237)
  t371 = zext<?>(v12246)
  t372 = concat(0x0, ((v12267 == 1) ? 0x1 : 0x0))
  t373 = zext<?>(v12271)
  t374 = zext<?>(v12279)
  t375 = zext<?>(v12287)
  t376 = zext<?>(v12298)
  t377 = zext<?>(v12307)
  t378 = zext<?>(v12316)
  t379 = (v12327 & v12116)
  t380 = (v12325 << 0x32)
  t381 = (v12329 | v12336)
  t382 = (v12350 - v12343)
  t383 = (v12352 * v11805)
  t384 = (v12364 - v12343)
  t385 = (v12366 - v12360)
  t386 = (v12360 + v12343)
  t387 = (v12404 | v10205)
  t388 = concat(extract<63:8>(v12116), 0x1)
  t389 = (v12406 | v10125)
  t390 = (0xbd2d2 + (v12450 + v12452))
  t391 = concat(0x6000000004, ((v12448 == 0) ? 0x1 : 0x0))
  t392 = concat(0x6000000004, (((v12448 == 0) ? 0x1 : 0x0) | 0x1))
  t393 = concat(0x6000000004, ((((v12448 == 0) ? 0x1 : 0x0) | 0x1) & 0x31))
  t394 = zext<?>(v12547)
  t395 = (v12550 * v12417)
  t396 = (v12561 * v12557)
  t397 = (v12563 + v12419)
  t398 = (v12557 * v12581)
  t399 = (v12583 + v12577)
  t400 = (v12620 - v12343)
  t401 = (v12622 * v12630)
  t402 = (v12632 + v12343)
  t403 = zext<?>(v12707)
  t404 = (v12755 * v12757)
  t405 = (v12771 * v12765)
  t406 = (v12773 + v12759)
  t407 = (v12757 * v12769)
  t408 = (v12765 * v12753)
  t409 = (v12797 + v12789)
  t410 = (v12834 * v12836)
  t411 = (v12848 * v12842)
  t412 = (v12855 + v12838)
  t413 = (v12842 * v12832)
  t414 = (v12867 + v8788)
  t415 = (v12904 - v12902)
  t416 = (v12937 - v12939)
  t417 = (v12976 * v12630)
  t418 = (v13037 + v10412)
  t419 = (v13169 + v13025)
  t420 = (v13162 - v13171)
  t421 = (v13189 + v13179)
  t422 = (v13199 + v13187)
  t423 = (v13285 * v13287)
  t424 = (v13293 * v13287)
  t425 = (v12450 + v13295)
  t426 = (v13319 + v13311)
  t427 = (v13341 + v13333)
  t428 = (v13363 + v13355)
  t429 = (v13289 + v13246)
  t430 = (v13417 + v13409)
  t431 = (v13419 + v12454)
  t432 = (v13601 * v13599)
  t433 = (v13607 >> 0x20)
  t434 = (v13616 >> 0x3c)
  t435 = (v13609 >> (zext<64>(extract<7:0>(v13618)) & 0x3f))
  t436 = (v13625 ^ v13603)
  t437 = (v13634 * v13599)
  t438 = (v13641 ^ v13595)
  t439 = (v13597 << 0x30)
  t440 = (v13652 | v13491)
  t441 = (v13666 * v13645)
  t442 = -(v13668)
  t443 = (v13684 * v13645)
  t444 = (v13690 ^ v13595)
  t445 = (v13692 ^ v13686)
  t446 = (v13706 * v13645)
  t447 = (v13712 - v13708)
  t448 = extract<63:56>(v2048)
  t449 = extract<55:48>(v2048)
  t450 = extract<47:40>(v2048)
  t451 = extract<39:32>(v2048)
  t452 = extract<31:24>(v2048)
  t453 = extract<23:16>(v2048)
  t454 = extract<15:8>(v2048)
  t455 = extract<63:56>(v2050)
  t456 = extract<55:48>(v2050)
  t457 = extract<47:40>(v2050)
  t458 = extract<39:32>(v2050)
  t459 = extract<31:24>(v2050)
  t460 = extract<23:16>(v2050)
  t461 = extract<15:8>(v2050)
  t462 = extract<63:56>(v2054)
  t463 = extract<55:48>(v2054)
  t464 = extract<47:40>(v2054)
  t465 = extract<39:32>(v2054)
  t466 = extract<31:24>(v2054)
  t467 = extract<23:16>(v2054)
  t468 = extract<15:8>(v2054)
  t469 = extract<63:56>(v2058)
  t470 = extract<55:48>(v2058)
  t471 = extract<47:40>(v2058)
  t472 = extract<39:32>(v2058)
  t473 = extract<31:24>(v2058)
  t474 = extract<23:16>(v2058)
  t475 = extract<15:8>(v2058)
  t476 = extract<63:56>(v2056)
  t477 = extract<55:48>(v2056)
  t478 = extract<47:40>(v2056)
  t479 = extract<39:32>(v2056)
  t480 = extract<31:24>(v2056)
  t481 = extract<23:16>(v2056)
  t482 = extract<15:8>(v2056)
  t483 = extract<63:56>(v2051)
  t484 = extract<55:48>(v2051)
  t485 = extract<47:40>(v2051)
  t486 = extract<39:32>(v2051)
  t487 = extract<31:24>(v2051)
  t488 = extract<23:16>(v2051)
  t489 = extract<15:8>(v2051)
  t490 = extract<63:56>(v2053)
  t491 = extract<55:48>(v2053)
  t492 = extract<47:40>(v2053)
  t493 = extract<39:32>(v2053)
  t494 = extract<31:24>(v2053)
  t495 = extract<23:16>(v2053)
  t496 = extract<15:8>(v2053)
  t497 = extract<63:56>(v2055)
  t498 = extract<55:48>(v2055)
  t499 = extract<47:40>(v2055)
  t500 = extract<39:32>(v2055)
  t501 = extract<31:24>(v2055)
  t502 = extract<23:16>(v2055)
  t503 = extract<15:8>(v2055)
  t504 = extract<63:56>(v2057)
  t505 = extract<55:48>(v2057)
  t506 = extract<47:40>(v2057)
  t507 = extract<39:32>(v2057)
  t508 = extract<31:24>(v2057)
  t509 = extract<23:16>(v2057)
  t510 = extract<15:8>(v2057)
  t511 = extract<63:56>(v2403)
  t512 = extract<55:48>(v2403)
  t513 = extract<47:40>(v2403)
  t514 = extract<39:32>(v2403)
  t515 = extract<31:24>(v2403)
  t516 = extract<23:16>(v2403)
  t517 = extract<15:8>(v2403)
  t518 = extract<63:56>(v2059)
  t519 = extract<55:48>(v2059)
  t520 = extract<47:40>(v2059)
  t521 = extract<39:32>(v2059)
  t522 = extract<31:24>(v2059)
  t523 = extract<23:16>(v2059)
  t524 = extract<15:8>(v2059)
  t525 = extract<63:56>(v2049)
  t526 = extract<55:48>(v2049)
  t527 = extract<47:40>(v2049)
  t528 = extract<39:32>(v2049)
  t529 = extract<31:24>(v2049)
  t530 = extract<23:16>(v2049)
  t531 = extract<15:8>(v2049)
  t532 = extract<31:0>(v2796)
  t533 = (v2872 & 0x7fff)
  t534 = extract<63:56>(v2796)
  t535 = extract<55:48>(v2796)
  t536 = extract<47:40>(v2796)
  t537 = extract<39:32>(v2796)
  t538 = extract<31:24>(v2796)
  t539 = extract<23:16>(v2796)
  t540 = extract<15:8>(v2796)
  t541 = (v2891 >> 0xf)
  t542 = -(extract<15:0>(v2883))
  t543 = (v2907 + extract<31:0>(v2966))
  t544 = (0x7fff & v3001)
  t545 = (v3001 << 0xf)
  t546 = (v3018 | v2883)
  t547 = extract<31:0>(v2894)
  t548 = (v3034 >> 0x1e)
  t549 = (v3054 & 0x7fff)
  t550 = -(extract<15:0>(v3010))
  t551 = (((((~(v3081) & ~(v3085)) == 1) ? 0x1 : 0x0) | ((((~(v2960) & ~(v2964)) == 1) ? 0x1 : 0x0) & ((v3068 == 1) ? 0x1 : 0x0))) + extract<7:0>(v3037))
  t552 = zext<?>(v3145)
  t553 = (v3146 << 0x1e)
  t554 = (v3026 & 0x3fffffff)
  t555 = (v3157 | v3149)
  t556 = extract<63:56>(v3220)
  t557 = extract<55:48>(v3220)
  t558 = extract<47:40>(v3220)
  t559 = extract<39:32>(v3220)
  t560 = extract<31:24>(v3220)
  t561 = extract<23:16>(v3220)
  t562 = extract<15:8>(v3220)
  t563 = (v3436 - v3443)
  t564 = (extract<31:0>(v3459) & extract<31:0>(v3383))
  t565 = extract<63:56>(v3462)
  t566 = extract<55:48>(v3462)
  t567 = extract<47:40>(v3462)
  t568 = extract<39:32>(v3462)
  t569 = extract<31:24>(v3461)
  t570 = extract<23:16>(v3461)
  t571 = extract<15:8>(v3461)
  t572 = extract<63:56>(v3993)
  t573 = extract<55:48>(v3993)
  t574 = extract<47:40>(v3993)
  t575 = extract<39:32>(v3993)
  t576 = extract<31:24>(v3993)
  t577 = extract<23:16>(v3993)
  t578 = extract<15:8>(v3993)
  t579 = extract<63:56>(v4023)
  t580 = extract<55:48>(v4023)
  t581 = extract<47:40>(v4023)
  t582 = extract<39:32>(v4023)
  t583 = extract<31:24>(v4023)
  t584 = extract<23:16>(v4023)
  t585 = extract<15:8>(v4023)
  t586 = extract<63:56>(v4036)
  t587 = extract<55:48>(v4036)
  t588 = extract<47:40>(v4036)
  t589 = extract<39:32>(v4036)
  t590 = extract<31:24>(v4036)
  t591 = extract<23:16>(v4036)
  t592 = extract<15:8>(v4036)
  t593 = extract<63:56>(v4049)
  t594 = extract<55:48>(v4049)
  t595 = extract<47:40>(v4049)
  t596 = extract<39:32>(v4049)
  t597 = extract<31:24>(v4049)
  t598 = extract<23:16>(v4049)
  t599 = extract<15:8>(v4049)
  t600 = extract<63:56>(v4062)
  t601 = extract<55:48>(v4062)
  t602 = extract<47:40>(v4062)
  t603 = extract<39:32>(v4062)
  t604 = extract<31:24>(v4062)
  t605 = extract<23:16>(v4062)
  t606 = extract<15:8>(v4062)
  t607 = extract<63:56>(v4019)
  t608 = extract<55:48>(v4019)
  t609 = extract<47:40>(v4019)
  t610 = extract<39:32>(v4019)
  t611 = extract<31:24>(v4019)
  t612 = extract<23:16>(v4019)
  t613 = extract<15:8>(v4019)
  t614 = (v4670 - v4511)
  t615 = (extract<31:0>(v4677) + zext<?>(v4686))
  t616 = extract<63:56>(v4021)
  t617 = extract<55:48>(v4021)
  t618 = extract<47:40>(v4021)
  t619 = extract<39:32>(v4021)
  t620 = extract<31:24>(v4021)
  t621 = extract<23:16>(v4021)
  t622 = extract<15:8>(v4021)
  t623 = extract<31:0>(v4822)
  t624 = (v4879 & 0xffffff)
  t625 = (v4839 & 0xffffff)
  t626 = extract<31:0>(v4910)
  t627 = (extract<31:0>(v4910) & 0xffffff)
  t628 = (v4926 & 0xffffff)
  t629 = (0xffffff & v4926)
  t630 = (v4929 - v4981)
  t631 = extract<31:0>(v5076)
  t632 = extract<31:0>(v5031)
  t633 = (v5188 + v5109)
  t634 = extract<63:56>(v5230)
  t635 = extract<55:48>(v5230)
  t636 = extract<47:40>(v5230)
  t637 = extract<39:32>(v5230)
  t638 = extract<31:24>(v5230)
  t639 = extract<23:16>(v5230)
  t640 = extract<15:8>(v5230)
  t641 = extract<63:56>(v5260)
  t642 = extract<55:48>(v5260)
  t643 = extract<47:40>(v5260)
  t644 = extract<39:32>(v5260)
  t645 = extract<31:24>(v5260)
  t646 = extract<23:16>(v5260)
  t647 = extract<15:8>(v5260)
  t648 = extract<63:56>(v5766)
  t649 = extract<55:48>(v5766)
  t650 = extract<47:40>(v5766)
  t651 = extract<39:32>(v5766)
  t652 = extract<31:24>(v5766)
  t653 = extract<23:16>(v5766)
  t654 = extract<15:8>(v5766)
  t655 = (v6143 - v6150)
  t656 = extract<63:56>(v6932)
  t657 = extract<55:48>(v6932)
  t658 = extract<47:40>(v6932)
  t659 = extract<39:32>(v6932)
  t660 = extract<31:24>(v6932)
  t661 = extract<23:16>(v6932)
  t662 = extract<15:8>(v6932)
  t663 = extract<63:56>(v7090)
  t664 = extract<55:48>(v7090)
  t665 = extract<47:40>(v7090)
  t666 = extract<39:32>(v7090)
  t667 = extract<31:24>(v7090)
  t668 = extract<23:16>(v7090)
  t669 = extract<15:8>(v7090)
  t670 = extract<63:56>(v7651)
  t671 = extract<55:48>(v7651)
  t672 = extract<47:40>(v7651)
  t673 = extract<39:32>(v7651)
  t674 = extract<31:24>(v7651)
  t675 = extract<23:16>(v7651)
  t676 = extract<15:8>(v7651)
  t677 = extract<63:56>(v7664)
  t678 = extract<55:48>(v7664)
  t679 = extract<47:40>(v7664)
  t680 = extract<39:32>(v7664)
  t681 = extract<31:24>(v7664)
  t682 = extract<23:16>(v7664)
  t683 = extract<15:8>(v7664)
  t684 = extract<63:56>(v7536)
  t685 = extract<55:48>(v7536)
  t686 = extract<47:40>(v7536)
  t687 = extract<39:32>(v7536)
  t688 = extract<31:24>(v7536)
  t689 = extract<23:16>(v7536)
  t690 = extract<15:8>(v7536)
  t691 = extract<63:56>(v7763)
  t692 = extract<55:48>(v7763)
  t693 = extract<47:40>(v7763)
  t694 = extract<39:32>(v7763)
  t695 = extract<31:24>(v7763)
  t696 = extract<23:16>(v7763)
  t697 = extract<15:8>(v7763)
  t698 = extract<63:56>(v7832)
  t699 = extract<55:48>(v7832)
  t700 = extract<47:40>(v7832)
  t701 = extract<39:32>(v7832)
  t702 = extract<31:24>(v7832)
  t703 = extract<23:16>(v7832)
  t704 = extract<15:8>(v7832)
  t705 = extract<63:56>(v7914)
  t706 = extract<55:48>(v7914)
  t707 = extract<47:40>(v7914)
  t708 = extract<39:32>(v7914)
  t709 = extract<31:24>(v7914)
  t710 = extract<23:16>(v7914)
  t711 = extract<15:8>(v7914)
  t712 = extract<63:56>(v8349)
  t713 = extract<55:48>(v8349)
  t714 = extract<47:40>(v8349)
  t715 = extract<39:32>(v8349)
  t716 = extract<31:24>(v8349)
  t717 = extract<23:16>(v8349)
  t718 = extract<15:8>(v8349)
  t719 = extract<63:56>(v8391)
  t720 = extract<55:48>(v8391)
  t721 = extract<47:40>(v8391)
  t722 = extract<39:32>(v8391)
  t723 = extract<31:24>(v8391)
  t724 = extract<23:16>(v8391)
  t725 = extract<15:8>(v8391)
  t726 = extract<63:56>(v8404)
  t727 = extract<55:48>(v8404)
  t728 = extract<47:40>(v8404)
  t729 = extract<39:32>(v8404)
  t730 = extract<31:24>(v8404)
  t731 = extract<23:16>(v8404)
  t732 = extract<15:8>(v8404)
  t733 = extract<63:56>(v8547)
  t734 = extract<55:48>(v8547)
  t735 = extract<47:40>(v8547)
  t736 = extract<39:32>(v8547)
  t737 = extract<31:24>(v8547)
  t738 = extract<23:16>(v8547)
  t739 = extract<15:8>(v8547)
  t740 = extract<63:56>(v8560)
  t741 = extract<55:48>(v8560)
  t742 = extract<47:40>(v8560)
  t743 = extract<39:32>(v8560)
  t744 = extract<31:24>(v8560)
  t745 = extract<23:16>(v8560)
  t746 = extract<15:8>(v8560)
  t747 = extract<63:56>(v8586)
  t748 = extract<55:48>(v8586)
  t749 = extract<47:40>(v8586)
  t750 = extract<39:32>(v8586)
  t751 = extract<31:24>(v8586)
  t752 = extract<23:16>(v8586)
  t753 = extract<15:8>(v8586)
  t754 = extract<63:56>(v8612)
  t755 = extract<55:48>(v8612)
  t756 = extract<47:40>(v8612)
  t757 = extract<39:32>(v8612)
  t758 = extract<31:24>(v8612)
  t759 = extract<23:16>(v8612)
  t760 = extract<15:8>(v8612)
  t761 = extract<63:56>(v8625)
  t762 = extract<55:48>(v8625)
  t763 = extract<47:40>(v8625)
  t764 = extract<39:32>(v8625)
  t765 = extract<31:24>(v8625)
  t766 = extract<23:16>(v8625)
  t767 = extract<15:8>(v8625)
  t768 = extract<63:56>(v8638)
  t769 = extract<55:48>(v8638)
  t770 = extract<47:40>(v8638)
  t771 = extract<39:32>(v8638)
  t772 = extract<31:24>(v8638)
  t773 = extract<23:16>(v8638)
  t774 = extract<15:8>(v8638)
  t775 = extract<63:56>(v8651)
  t776 = extract<55:48>(v8651)
  t777 = extract<47:40>(v8651)
  t778 = extract<39:32>(v8651)
  t779 = extract<31:24>(v8651)
  t780 = extract<23:16>(v8651)
  t781 = extract<15:8>(v8651)
  t782 = extract<63:56>(v8664)
  t783 = extract<55:48>(v8664)
  t784 = extract<47:40>(v8664)
  t785 = extract<39:32>(v8664)
  t786 = extract<31:24>(v8664)
  t787 = extract<23:16>(v8664)
  t788 = extract<15:8>(v8664)
  t789 = extract<63:56>(v8788)
  t790 = extract<55:48>(v8788)
  t791 = extract<47:40>(v8788)
  t792 = extract<39:32>(v8788)
  t793 = extract<31:24>(v8788)
  t794 = extract<23:16>(v8788)
  t795 = extract<15:8>(v8788)
  t796 = extract<63:56>(v9828)
  t797 = extract<55:48>(v9828)
  t798 = extract<47:40>(v9828)
  t799 = extract<39:32>(v9828)
  t800 = extract<31:24>(v9828)
  t801 = extract<23:16>(v9828)
  t802 = extract<15:8>(v9828)
  t803 = (v9923 - v9930)
  t804 = (extract<31:0>(v9949) & extract<31:0>(v9870))
  t805 = extract<63:56>(v9994)
  t806 = extract<55:48>(v9994)
  t807 = extract<47:40>(v9994)
  t808 = extract<39:32>(v9994)
  t809 = extract<31:24>(v9993)
  t810 = extract<23:16>(v9993)
  t811 = extract<15:8>(v9993)
  t812 = extract<63:56>(v10125)
  t813 = extract<55:48>(v10125)
  t814 = extract<47:40>(v10125)
  t815 = extract<39:32>(v10125)
  t816 = extract<31:24>(v10125)
  t817 = extract<23:16>(v10125)
  t818 = extract<15:8>(v10125)
  t819 = extract<63:56>(v10205)
  t820 = extract<55:48>(v10205)
  t821 = extract<47:40>(v10205)
  t822 = extract<39:32>(v10205)
  t823 = extract<31:24>(v10205)
  t824 = extract<23:16>(v10205)
  t825 = extract<15:8>(v10205)
  t826 = extract<63:56>(v10245)
  t827 = extract<55:48>(v10245)
  t828 = extract<47:40>(v10245)
  t829 = extract<39:32>(v10245)
  t830 = extract<31:24>(v10245)
  t831 = extract<23:16>(v10245)
  t832 = extract<15:8>(v10245)
  t833 = extract<63:56>(v10412)
  t834 = extract<55:48>(v10412)
  t835 = extract<47:40>(v10412)
  t836 = extract<39:32>(v10412)
  t837 = extract<31:24>(v10412)
  t838 = extract<23:16>(v10412)
  t839 = extract<15:8>(v10412)
  t840 = (v10836 - v10843)
  t841 = extract<63:56>(v11447)
  t842 = extract<55:48>(v11447)
  t843 = extract<47:40>(v11447)
  t844 = extract<39:32>(v11447)
  t845 = extract<31:24>(v11447)
  t846 = extract<23:16>(v11447)
  t847 = extract<15:8>(v11447)
  t848 = extract<63:56>(v11552)
  t849 = extract<55:48>(v11552)
  t850 = extract<47:40>(v11552)
  t851 = extract<39:32>(v11552)
  t852 = extract<31:24>(v11552)
  t853 = extract<23:16>(v11552)
  t854 = extract<15:8>(v11552)
  t855 = extract<31:0>(v11870)
  t856 = extract<63:56>(v11914)
  t857 = extract<55:48>(v11914)
  t858 = extract<47:40>(v11914)
  t859 = extract<39:32>(v11914)
  t860 = extract<63:56>(v11936)
  t861 = extract<55:48>(v11936)
  t862 = extract<47:40>(v11936)
  t863 = extract<39:32>(v11936)
  t864 = extract<31:24>(v11936)
  t865 = extract<23:16>(v11936)
  t866 = extract<15:8>(v11936)
  t867 = (v11880 & 0x1ffffff)
  t868 = extract<31:0>(v11999)
  t869 = -(v11968)
  t870 = (v12006 + extract<31:0>(v12032))
  t871 = (v12064 & 0x1ffffff)
  t872 = (v12064 - v12009)
  t873 = (v12083 - extract<31:0>(v12049))
  t874 = (0x1ffffff & v12092)
  t875 = extract<31:0>(v12145)
  t876 = -(v12075)
  t877 = (extract<31:0>(v11999) + extract<31:0>(v12032))
  t878 = (v12179 & 0x1ffffff)
  t879 = (extract<31:0>(v12202) & extract<31:0>(v12032))
  t880 = (v12204 | extract<31:0>(v12177))
  t881 = (v12101 - v12075)
  t882 = (v12009 + extract<31:0>(v12049))
  t883 = -(v12237)
  t884 = (v12246 & 0x1ffffff)
  t885 = (extract<31:0>(v12269) & extract<31:0>(v12049))
  t886 = (v12271 | extract<31:0>(v12235))
  t887 = (v12279 + v12154)
  t888 = (v12298 + v12212)
  t889 = (v12307 - v12287)
  t890 = extract<63:56>(v12454)
  t891 = extract<55:48>(v12454)
  t892 = extract<47:40>(v12454)
  t893 = extract<39:32>(v12454)
  t894 = extract<31:24>(v12454)
  t895 = extract<23:16>(v12454)
  t896 = extract<15:8>(v12454)
  t897 = extract<63:56>(v11739)
  t898 = extract<55:48>(v11739)
  t899 = extract<47:40>(v11739)
  t900 = extract<39:32>(v11739)
  t901 = extract<31:24>(v11739)
  t902 = extract<23:16>(v11739)
  t903 = extract<15:8>(v11739)
  t904 = extract<63:56>(v12480)
  t905 = extract<55:48>(v12480)
  t906 = extract<47:40>(v12480)
  t907 = extract<39:32>(v12480)
  t908 = extract<31:24>(v12480)
  t909 = extract<23:16>(v12480)
  t910 = extract<15:8>(v12480)
  t911 = extract<63:56>(v11860)
  t912 = extract<55:48>(v11860)
  t913 = extract<47:40>(v11860)
  t914 = extract<39:32>(v11860)
  t915 = extract<31:24>(v11860)
  t916 = extract<23:16>(v11860)
  t917 = extract<15:8>(v11860)
  t918 = extract<63:56>(v12396)
  t919 = extract<55:48>(v12396)
  t920 = extract<47:40>(v12396)
  t921 = extract<39:32>(v12396)
  t922 = extract<31:24>(v12396)
  t923 = extract<23:16>(v12396)
  t924 = extract<15:8>(v12396)
  t925 = ((((v12448 == 0) ? 0x1 : 0x0) | 0x1) & 0x31)
  t926 = zext<?>(v12546)
  t927 = extract<63:56>(v12601)
  t928 = extract<55:48>(v12601)
  t929 = extract<47:40>(v12601)
  t930 = extract<39:32>(v12601)
  t931 = extract<31:24>(v12601)
  t932 = extract<23:16>(v12601)
  t933 = extract<15:8>(v12601)
  t934 = extract<63:56>(v12636)
  t935 = extract<55:48>(v12636)
  t936 = extract<47:40>(v12636)
  t937 = extract<39:32>(v12636)
  t938 = extract<31:24>(v12636)
  t939 = extract<23:16>(v12636)
  t940 = extract<15:8>(v12636)
  t941 = extract<31:0>(v11552)
  t942 = extract<63:56>(v12813)
  t943 = extract<55:48>(v12813)
  t944 = extract<47:40>(v12813)
  t945 = extract<39:32>(v12813)
  t946 = extract<31:24>(v12813)
  t947 = extract<23:16>(v12813)
  t948 = extract<15:8>(v12813)
  t949 = extract<63:56>(v12883)
  t950 = extract<55:48>(v12883)
  t951 = extract<47:40>(v12883)
  t952 = extract<39:32>(v12883)
  t953 = extract<31:24>(v12883)
  t954 = extract<23:16>(v12883)
  t955 = extract<15:8>(v12883)
  t956 = extract<63:56>(v12918)
  t957 = extract<55:48>(v12918)
  t958 = extract<47:40>(v12918)
  t959 = extract<39:32>(v12918)
  t960 = extract<31:24>(v12918)
  t961 = extract<23:16>(v12918)
  t962 = extract<15:8>(v12918)
  t963 = extract<63:56>(v12953)
  t964 = extract<55:48>(v12953)
  t965 = extract<47:40>(v12953)
  t966 = extract<39:32>(v12953)
  t967 = extract<31:24>(v12953)
  t968 = extract<23:16>(v12953)
  t969 = extract<15:8>(v12953)
  t970 = extract<63:56>(v12988)
  t971 = extract<55:48>(v12988)
  t972 = extract<47:40>(v12988)
  t973 = extract<39:32>(v12988)
  t974 = extract<31:24>(v12988)
  t975 = extract<23:16>(v12988)
  t976 = extract<15:8>(v12988)
  t977 = extract<63:56>(v13213)
  t978 = extract<55:48>(v13213)
  t979 = extract<47:40>(v13213)
  t980 = extract<39:32>(v13213)
  t981 = extract<31:24>(v13213)
  t982 = extract<23:16>(v13213)
  t983 = extract<15:8>(v13213)
  t984 = extract<63:56>(v13473)
  t985 = extract<55:48>(v13473)
  t986 = extract<47:40>(v13473)
  t987 = extract<39:32>(v13473)
  t988 = extract<31:24>(v13473)
  t989 = extract<23:16>(v13473)
  t990 = extract<15:8>(v13473)
  t991 = extract<63:56>(v13481)
  t992 = extract<55:48>(v13481)
  t993 = extract<47:40>(v13481)
  t994 = extract<39:32>(v13481)
  t995 = extract<31:24>(v13481)
  t996 = extract<23:16>(v13481)
  t997 = extract<15:8>(v13481)
  t998 = extract<63:56>(v13513)
  t999 = extract<55:48>(v13513)
  t1000 = extract<47:40>(v13513)
  t1001 = extract<39:32>(v13513)
  t1002 = extract<31:24>(v13513)
  t1003 = extract<23:16>(v13513)
  t1004 = extract<15:8>(v13513)
  t1005 = extract<63:56>(v13511)
  t1006 = extract<55:48>(v13511)
  t1007 = extract<47:40>(v13511)
  t1008 = extract<39:32>(v13511)
  t1009 = extract<31:24>(v13511)
  t1010 = extract<23:16>(v13511)
  t1011 = extract<15:8>(v13511)
  t1012 = extract<7:0>(v13659)
  t1013 = (0x2 * extract<7:0>(v13659))
  t1014 = (0x3 * extract<7:0>(v13659))
  t1015 = (0x4 * extract<7:0>(v13659))
  t1016 = (0x5 * extract<7:0>(v13659))
  t1017 = (0x6 * extract<7:0>(v13659))
  t1018 = (0x7 * extract<7:0>(v13659))
  t1019 = (0x8 * extract<7:0>(v13659))
  t1020 = (0x9 * extract<7:0>(v13659))
  t1021 = (0xa * extract<7:0>(v13659))
  t1022 = (0xb * extract<7:0>(v13659))
  t1023 = (0xc * extract<7:0>(v13659))
  t1024 = (0xd * extract<7:0>(v13659))
  t1025 = (0xe * extract<7:0>(v13659))
  t1026 = (0xf * extract<7:0>(v13659))
  t1027 = (0x10 * extract<7:0>(v13659))
  t1028 = (0x11 * extract<7:0>(v13659))
  t1029 = (0x12 * extract<7:0>(v13659))
  t1030 = (0x13 * extract<7:0>(v13659))
  t1031 = (0x14 * extract<7:0>(v13659))
  t1032 = (0x15 * extract<7:0>(v13659))
  t1033 = (0x16 * extract<7:0>(v13659))
  t1034 = (0x17 * extract<7:0>(v13659))
  t1035 = (0x18 * extract<7:0>(v13659))
  t1036 = (0x19 * extract<7:0>(v13659))
  t1037 = (0x1a * extract<7:0>(v13659))
  t1038 = (0x1b * extract<7:0>(v13659))
  t1039 = (0x1c * extract<7:0>(v13659))
  t1040 = (0x1d * extract<7:0>(v13659))
  t1041 = (0x1e * extract<7:0>(v13659))
  t1042 = (0x1f * extract<7:0>(v13659))
  t1043 = (0x20 * extract<7:0>(v13659))
  t1044 = (0x21 * extract<7:0>(v13659))
  t1045 = (0x22 * extract<7:0>(v13659))
  t1046 = (0x23 * extract<7:0>(v13659))
  t1047 = (0x24 * extract<7:0>(v13659))
  t1048 = (0x25 * extract<7:0>(v13659))
  t1049 = (0x26 * extract<7:0>(v13659))
  t1050 = (0x27 * extract<7:0>(v13659))
  t1051 = (0x28 * extract<7:0>(v13659))
  t1052 = (0x29 * extract<7:0>(v13659))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1411175b6: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141c1fc9c: mov rbp, rsp
    rbp = v2770;

    // 0x141c1fca6: mov r14, qword ptr [r12 + 0xa8]
    r14 = v2315;

    // 0x141c1fcae: mov rdi, qword ptr [r12 + 0xf0]
    rdi = v2406;

    // 0x141c1fcb6: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2057;

    // 0x141c1fcbe: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x141c1fcf2: mov rdx, rdi
    rdx = v2794;

    // 0x141c1fd03: mov r10d, ecx
    r10 = t1;

    // 0x141c1fd06: sub r10d, edx
    r10 = t1;

    // 0x141c1fd09: and r10d, edi
    r10 = t2;

    // 0x141c1fd0c: mov r8d, ecx
    r8 = t3;

    // 0x141c1fd0f: mov rax, rcx
    rax = v2796;

    // 0x141c1fd19: shr r8d, 0xf
    r8 = t4;

    // 0x141c1fd35: seta r9b
    r9 = t5;

    // 0x141c1fd3b: mov r13d, r8d
    r13 = t4;

    // 0x141c1fd3e: sub r13d, ebx
    r13 = t4;

    // 0x141c1fd45: add r13d, r9d
    r13 = t6;

    // 0x141c1fd48: and edi, r13d
    rdi = t7;

    // 0x141c1fd4b: shl r13d, 0xf
    r13 = t8;

    // 0x141c1fd4f: or r13d, r10d
    r13 = t9;

    // 0x141c1fd52: mov r10d, eax
    r10 = t10;

    // 0x141c1fd55: shr r10d, 0x1e
    r10 = t11;

    // 0x141c1fd60: add r8d, r9d
    r8 = t12;

    // 0x141c1fd6a: sete r8b
    r8 = t13;

    // 0x141c1fd6e: and r9b, r8b
    r9 = t14;

    // 0x141c1fd74: seta dil
    rdi = t15;

    // 0x141c1fd78: or dil, r9b
    rdi = t16;

    // 0x141c1fd80: sete r8b
    r8 = t17;

    // 0x141c1fd8c: add dil, r10b
    rdi = t18;

    // 0x141c1fd8f: sub dil, cl
    rdi = t18;

    // 0x141c1fd92: movzx ecx, dil
    rcx = t19;

    // 0x141c1fd96: shl ecx, 0x1e
    rcx = t20;

    // 0x141c1fd99: and r13d, 0x3fffffff
    r13 = t21;

    // 0x141c1fda0: or r13d, ecx
    r13 = t22;

    // 0x141c1fdad: mov r8, r13
    r8 = v3166;

    // 0x141c1fdb0: xor r8, rdi
    r8 = t23;

    // 0x141c1fdb3: imul r8, rdi
    r8 = t24;

    // 0x141c1fdb7: mov rcx, r8
    rcx = v3184;

    // 0x141c1fdba: shr rcx, 0x3c
    rcx = t25;

    // 0x141c1fdbe: mov rax, r8
    rax = v3184;

    // 0x141c1fdc1: shr rax, 0x20
    rax = t26;

    // 0x141c1fdc5: shr rax, cl
    rax = t27;

    // 0x141c1fdc8: xor rax, r8
    rax = t28;

    // 0x141c1fdcb: imul rax, rdi
    rax = t29;

    // 0x141c1fdd9: mov r8, r13
    r8 = v3166;

    // 0x141c1fddc: xor r8, rdi
    r8 = t30;

    // 0x141c1fddf: imul r8, rdi
    r8 = t31;

    // 0x141c1fde3: mov rcx, r8
    rcx = v3235;

    // 0x141c1fde6: shr rcx, 0x3c
    rcx = t32;

    // 0x141c1fdea: mov r9, r8
    r9 = v3235;

    // 0x141c1fded: shr r9, 0x20
    r9 = t33;

    // 0x141c1fdf1: shr r9, cl
    r9 = t34;

    // 0x141c1fdf4: xor r9, r8
    r9 = t35;

    // 0x141c1fdf7: imul r9, rdi
    r9 = t36;

    // 0x141c1fdfb: xor r9, rax
    r9 = t37;

    // 0x141c1fe08: xor r8, r9
    r8 = t38;

    // 0x141c1fe15: mov r9, r13
    r9 = v3166;

    // 0x141c1fe18: xor r9, rdi
    r9 = t39;

    // 0x141c1fe1b: imul r9, rdi
    r9 = t40;

    // 0x141c1fe1f: mov rcx, r9
    rcx = v3302;

    // 0x141c1fe22: shr rcx, 0x3c
    rcx = t41;

    // 0x141c1fe26: mov r10, r9
    r10 = v3302;

    // 0x141c1fe29: shr r10, 0x20
    r10 = t42;

    // 0x141c1fe2d: shr r10, cl
    r10 = t43;

    // 0x141c1fe30: xor r10, r9
    r10 = t44;

    // 0x141c1fe33: imul r10, rdi
    r10 = t45;

    // 0x141c1fe37: xor r10, rax
    r10 = t46;

    // 0x141c1fe48: xor rcx, r10
    rcx = t47;

    // 0x141c1fe4d: or rcx, r8
    rcx = t48;

    // 0x141c1fe50: sete dil
    rdi = t49;

    // 0x141c1fe5e: mov r9, r13
    r9 = v3166;

    // 0x141c1fe61: xor r9, r8
    r9 = t50;

    // 0x141c1fe64: imul r9, r8
    r9 = t51;

    // 0x141c1fe68: mov rcx, r9
    rcx = v3396;

    // 0x141c1fe6b: shr rcx, 0x3c
    rcx = t52;

    // 0x141c1fe6f: mov r10, r9
    r10 = v3396;

    // 0x141c1fe72: shr r10, 0x20
    r10 = t53;

    // 0x141c1fe76: shr r10, cl
    r10 = t54;

    // 0x141c1fe79: xor r10, r9
    r10 = t55;

    // 0x141c1fe7c: imul r10, r8
    r10 = t56;

    // 0x141c1fe80: xor r10, rax
    r10 = t57;

    // 0x141c1fe90: mov rax, qword ptr [rbp - 8]
    rax = v2822;

    // 0x141c1fe9d: sete al
    rax = t58;

    // 0x141c1fea0: and eax, edi
    rax = t59;

    // 0x141c1fea6: imul rcx, rax
    rcx = t60;

    // 0x141c1fecd: mov r8, rax
    r8 = v3515;

    // 0x141c1fefb: mov r11, rax
    r11 = v3573;

    // 0x141c1ff12: sub rsi, rcx
    rsi = t61;

    // 0x141c1ff15: mov rbx, qword ptr [rbp - 0x30]
    rbx = v2802;

    // 0x141c1ff1c: add rbx, rcx
    rbx = t62;

    // 0x141c1ff1f: or r11, r8
    r11 = v3575;

    // 0x141c1ff22: imul rsi, r11
    rsi = v3606;

    // 0x141c1ff30: mov rdx, qword ptr [rbp - 0x68]
    rdx = v2851;

    // 0x141c1ff34: mov r9, rdx
    r9 = v3645;

    // 0x141c1ff37: xor r9, r8
    r9 = v3643;

    // 0x141c1ff3e: mov rcx, r9
    rcx = v3656;

    // 0x141c1ff45: mov rax, r9
    rax = v3656;

    // 0x141c1ff4f: add rbx, rsi
    rbx = t63;

    // 0x141c1ff63: mov r8, rdx
    r8 = v3645;

    // 0x141c1ff66: xor r8, rsi
    r8 = v3704;

    // 0x141c1ff6d: mov rcx, r8
    rcx = v3715;

    // 0x141c1ff74: mov r9, r8
    r9 = v3715;

    // 0x141c1ff9f: mov r9, rdx
    r9 = v3645;

    // 0x141c1ffa2: xor r9, rsi
    r9 = v3771;

    // 0x141c1ffa9: mov rcx, r9
    rcx = v3782;

    // 0x141c1ffb0: mov r10, r9
    r10 = v3782;

    // 0x141c1ffe8: mov r9, rdx
    r9 = v3645;

    // 0x141c1ffeb: xor r9, r8
    r9 = v3865;

    // 0x141c1fff2: mov rcx, r9
    rcx = v3876;

    // 0x141c1fff9: mov r10, r9
    r10 = v3876;

    // 0x141c20039: add rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x141c20048: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x141c20053: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x141c20068: mov r9, qword ptr [r12 + 0x50]
    r9 = v2054;

    // 0x141c2006d: mov r10, qword ptr [r12 + 0xf8]
    r10 = v2053;

    // 0x141c20075: mov rax, qword ptr [r12 + 0x100]
    rax = v2055;

    // 0x141c20081: mov rax, qword ptr [r12 + 0x150]
    rax = v2403;

    // 0x141c2008d: mov rax, qword ptr [r12 + 0x158]
    rax = v2059;

    // 0x141c20099: mov rax, qword ptr [r12 + 0x170]
    rax = v2049;

    // 0x141c200b5: mov r8, rdx
    r8 = v3645;

    // 0x141c200d2: mov rax, qword ptr [rbp - 8]
    rax = v2822;

    // 0x141c200da: mov rbx, qword ptr [rbp - 0x18]
    rbx = v3462;

    // 0x141c200de: imul rsi, rbx
    rsi = t64;

    // 0x141c200e5: sub rdx, rsi
    rdx = t65;

    // 0x141c200eb: add rcx, rsi
    rcx = t66;

    // 0x141c200ee: imul rdx, r11
    rdx = v4123;

    // 0x141c200f2: add rcx, rdx
    rcx = t67;

    // 0x141c2012b: imul rax, rbx
    rax = t68;

    // 0x141c2012f: sub rdx, rax
    rdx = t69;

    // 0x141c20132: imul rdx, r11
    rdx = v4224;

    // 0x141c20140: add rcx, rax
    rcx = t70;

    // 0x141c20143: add rcx, rdx
    rcx = t71;

    // 0x141c2017b: mov rcx, r14
    rcx = v2792;

    // 0x141c2019d: add rsi, rdx
    rsi = v4336;

    // 0x141c201b7: mov rdi, rsi
    rdi = v4404;

    // 0x141c201ce: sub rax, rdx
    rax = v4428;

    // 0x141c201de: mov rdx, rcx
    rdx = v4446;

    // 0x141c201e1: mov rax, r10
    rax = v4021;

    // 0x141c201e4: shr rax, 0x28
    rax = t72;

    // 0x141c201ec: mov rsi, r8
    rsi = v4084;

    // 0x141c201ef: mov rbx, r8
    rbx = v4084;

    // 0x141c201fa: add rsi, rax
    rsi = v4465;

    // 0x141c2020f: mov rdi, r9
    rdi = v4019;

    // 0x141c20212: and rdi, r11
    rdi = t73;

    // 0x141c2021f: mov rcx, r8
    rcx = v4084;

    // 0x141c20225: and rax, r10
    rax = t74;

    // 0x141c2022b: mov rcx, rsi
    rcx = v4484;

    // 0x141c20236: add rsi, rax
    rsi = v4536;

    // 0x141c2023b: mov r8, rsi
    r8 = v4557;

    // 0x141c20241: add r8, r8
    r8 = v4575;

    // 0x141c20244: lea rax, [rsi + r9]
    rax = v4019;

    // 0x141c20248: mov rdx, rax
    rdx = v4590;

    // 0x141c2024b: sub rax, r8
    rax = v4590;

    // 0x141c20258: mov r12, rsi
    r12 = v4557;

    // 0x141c20269: mov rcx, r9
    rcx = v4019;

    // 0x141c2026c: shr rcx, 0x24
    rcx = t75;

    // 0x141c20276: and rdx, r11
    rdx = t76;

    // 0x141c20279: shr r9, 0x25
    r9 = t77;

    // 0x141c20280: adc r12d, r9d
    r12 = t78;

    // 0x141c20283: and rax, r11
    rax = t79;

    // 0x141c20289: sbb r12d, esi
    r12 = t78;

    // 0x141c2028c: shl r12, 0x25
    r12 = t80;

    // 0x141c20290: or r12, rax
    r12 = t81;

    // 0x141c2029d: mov rax, r10
    rax = v4021;

    // 0x141c202a0: and rax, rcx
    rax = t82;

    // 0x141c202aa: mov rdx, r10
    rdx = v4021;

    // 0x141c202b4: shr rdx, 0x26
    rdx = t83;

    // 0x141c202bb: mov rax, rbx
    rax = v4471;

    // 0x141c202cc: add rax, rcx
    rax = v4756;

    // 0x141c202d1: mov r9, qword ptr [rbp - 0x78]
    r9 = v4036;

    // 0x141c202da: lea r8d, [rax + r9]
    r8 = t84;

    // 0x141c202de: mov edx, r8d
    rdx = t84;

    // 0x141c202e1: sub r8d, ecx
    r8 = t84;

    // 0x141c202e4: mov rcx, r9
    rcx = v4822;

    // 0x141c202e7: shr rcx, 0x17
    rcx = t85;

    // 0x141c202eb: mov rsi, rax
    rsi = v4812;

    // 0x141c202f9: mov ebx, r9d
    rbx = t86;

    // 0x141c202fc: and ebx, edi
    rbx = t87;

    // 0x141c202fe: and edx, edi
    rdx = t88;

    // 0x141c20300: and r8d, edi
    r8 = t89;

    // 0x141c20303: mov rcx, r9
    rcx = v4822;

    // 0x141c20306: mov r11, r9
    r11 = v4822;

    // 0x141c20309: shr rcx, 0x18
    rcx = t90;

    // 0x141c2030d: mov r15, rax
    r15 = v4812;

    // 0x141c20314: lea r9d, [r15 + rcx]
    r9 = t91;

    // 0x141c20318: and ecx, edi
    rcx = t92;

    // 0x141c2032d: add r9d, r14d
    r9 = t91;

    // 0x141c20330: mov ebx, r9d
    rbx = t91;

    // 0x141c20333: and ebx, edi
    rbx = t93;

    // 0x141c20335: sub r9d, esi
    r9 = t91;

    // 0x141c20338: sub r9d, r10d
    r9 = t91;

    // 0x141c2033b: and edi, r9d
    rdi = t94;

    // 0x141c2033e: shl r9, 0x18
    r9 = t95;

    // 0x141c20342: or r8, r9
    r8 = t96;

    // 0x141c20345: mov rdx, r11
    rdx = v4908;

    // 0x141c20348: mov r9, r11
    r9 = v4908;

    // 0x141c2034b: shr r9, 0x30
    r9 = t97;

    // 0x141c2034f: mov r11, rax
    r11 = v4812;

    // 0x141c20361: seta dl
    rdx = t98;

    // 0x141c20376: or ecx, edx
    rcx = t99;

    // 0x141c20397: add r11d, r9d
    r11 = t100;

    // 0x141c2039a: add r11d, ecx
    r11 = t101;

    // 0x141c2039d: sub r11d, edi
    r11 = t101;

    // 0x141c203aa: and rax, r8
    rax = t102;

    // 0x141c203ad: shl r11, 0x30
    r11 = t103;

    // 0x141c203b1: or rax, r11
    rax = t104;

    // 0x141c203bb: sub rax, r12
    rax = t105;

    // 0x141c203c3: add rax, r12
    rax = v4731;

    // 0x141c203c6: mov rcx, qword ptr [rbp - 8]
    rcx = v4368;

    // 0x141c203ca: mov rdx, qword ptr [rbp - 0x50]
    rdx = v4492;

    // 0x141c203dc: mov rdi, qword ptr [rbp - 0x68]
    rdi = v2851;

    // 0x141c203e0: mov rdx, rdi
    rdx = v5285;

    // 0x141c203e3: xor rdx, rax
    rdx = v5283;

    // 0x141c203ea: mov rcx, rdx
    rcx = v5296;

    // 0x141c203f1: mov rsi, rdx
    rsi = v5296;

    // 0x141c20406: mov r9, rsi
    r9 = v5336;

    // 0x141c20417: mov rsi, rdi
    rsi = v5285;

    // 0x141c2041a: mov r10, rdi
    r10 = v5285;

    // 0x141c2041d: xor rsi, rdx
    rsi = v5356;

    // 0x141c20424: mov rcx, rsi
    rcx = v5369;

    // 0x141c2042b: mov rax, rsi
    rax = v5369;

    // 0x141c20442: mov r8, r10
    r8 = v5360;

    // 0x141c20445: xor r8, rdi
    r8 = v5405;

    // 0x141c2044c: mov rcx, r8
    rcx = v5416;

    // 0x141c20453: mov rsi, r8
    rsi = v5416;

    // 0x141c20475: mov rdi, r10
    rdi = v5360;

    // 0x141c20478: xor rdi, rdx
    rdi = v5467;

    // 0x141c2047f: mov rcx, rdi
    rcx = v5478;

    // 0x141c20486: mov r8, rdi
    r8 = v5478;

    // 0x141c204b7: mov r8, rdx
    r8 = v5543;

    // 0x141c204cb: mov rsi, r10
    rsi = v5360;

    // 0x141c204ce: xor rsi, rdx
    rsi = v5563;

    // 0x141c204d5: mov rcx, rsi
    rcx = v5574;

    // 0x141c204dc: mov rdi, rsi
    rdi = v5574;

    // 0x141c20539: sub r11, rax
    r11 = v5695;

    // 0x141c2054a: xor r13, rdx
    r13 = t106;

    // 0x141c2054d: imul r13, rdx
    r13 = t107;

    // 0x141c20551: mov rcx, r13
    rcx = v5718;

    // 0x141c20554: shr rcx, 0x3c
    rcx = t108;

    // 0x141c20558: mov rsi, r13
    rsi = v5718;

    // 0x141c2055b: shr rsi, 0x20
    rsi = t109;

    // 0x141c2055f: shr rsi, cl
    rsi = t110;

    // 0x141c20562: add r11, rax
    r11 = v5631;

    // 0x141c20565: xor rsi, r13
    rsi = t111;

    // 0x141c20568: imul rsi, rdx
    rsi = t112;

    // 0x141c2056c: xor rsi, qword ptr [rbp - 0x28]
    rsi = t113;

    // 0x141c20577: mov rax, rsi
    rax = v5766;

    // 0x141c2057a: sub rax, r11
    rax = v5784;

    // 0x141c20587: add r10, rax
    r10 = t114;

    // 0x141c20594: mov r14, qword ptr [rbp - 0x48]
    r14 = v4049;

    // 0x141c20598: mov rdi, r14
    rdi = v5806;

    // 0x141c2059b: xor rdi, rax
    rdi = t115;

    // 0x141c2059e: imul rdi, rax
    rdi = t116;

    // 0x141c205a2: mov rcx, rdi
    rcx = v5817;

    // 0x141c205a5: shr rcx, 0x3c
    rcx = t117;

    // 0x141c205a9: mov rdx, rdi
    rdx = v5817;

    // 0x141c205ac: shr rdx, 0x20
    rdx = t118;

    // 0x141c205b0: shr rdx, cl
    rdx = t119;

    // 0x141c205b3: mov rsi, qword ptr [rbp - 0x18]
    rsi = v3462;

    // 0x141c205bd: xor rdx, rdi
    rdx = t120;

    // 0x141c205c0: imul rdx, rax
    rdx = t121;

    // 0x141c205ce: mov rdi, r14
    rdi = v5806;

    // 0x141c205d1: xor rdi, rax
    rdi = t122;

    // 0x141c205d4: imul rdi, rax
    rdi = t123;

    // 0x141c205d8: mov rcx, rdi
    rcx = v5888;

    // 0x141c205db: shr rcx, 0x3c
    rcx = t124;

    // 0x141c205df: mov r8, rdi
    r8 = v5888;

    // 0x141c205e2: shr r8, 0x20
    r8 = t125;

    // 0x141c205e6: shr r8, cl
    r8 = t126;

    // 0x141c205e9: xor r8, rdi
    r8 = t127;

    // 0x141c205ec: imul r8, rax
    r8 = t128;

    // 0x141c205f0: xor r8, rdx
    r8 = t129;

    // 0x141c205fd: xor rdi, r8
    rdi = t130;

    // 0x141c2060a: mov r8, r14
    r8 = v5806;

    // 0x141c2060d: xor r8, rax
    r8 = t131;

    // 0x141c20610: imul r8, rax
    r8 = t132;

    // 0x141c20614: mov rcx, r8
    rcx = v5955;

    // 0x141c20617: shr rcx, 0x3c
    rcx = t133;

    // 0x141c2061b: mov r9, r8
    r9 = v5955;

    // 0x141c2061e: shr r9, 0x20
    r9 = t134;

    // 0x141c20622: shr r9, cl
    r9 = t135;

    // 0x141c20625: xor r9, r8
    r9 = t136;

    // 0x141c20628: imul r9, rax
    r9 = t137;

    // 0x141c2062c: xor r9, rdx
    r9 = t138;

    // 0x141c20639: xor rcx, r9
    rcx = t139;

    // 0x141c20640: mov rsi, qword ptr [rbp - 0x10]
    rsi = v3515;

    // 0x141c2064d: mov r13, r10
    r13 = v6011;

    // 0x141c20661: sub r15, rax
    r15 = v6041;

    // 0x141c20673: or rcx, rdi
    rcx = t140;

    // 0x141c20676: sete dil
    rdi = t141;

    // 0x141c20684: mov r10, r14
    r10 = v5806;

    // 0x141c20687: xor r10, r8
    r10 = t142;

    // 0x141c2068a: imul r10, r8
    r10 = t143;

    // 0x141c2068e: mov rcx, r10
    rcx = v6096;

    // 0x141c20691: shr rcx, 0x3c
    rcx = t144;

    // 0x141c20695: mov rbx, r10
    rbx = v6096;

    // 0x141c20698: shr rbx, 0x20
    rbx = t145;

    // 0x141c2069c: shr rbx, cl
    rbx = t146;

    // 0x141c2069f: and dil, sil
    rdi = t147;

    // 0x141c206a2: xor rbx, r10
    rbx = t148;

    // 0x141c206a5: imul rbx, r8
    rbx = t149;

    // 0x141c206a9: xor rbx, rdx
    rbx = t150;

    // 0x141c206bb: sete sil
    rsi = t151;

    // 0x141c206bf: mov r9, rsi
    r9 = v6167;

    // 0x141c206cc: mov rsi, r14
    rsi = v5806;

    // 0x141c206cf: xor rsi, r8
    rsi = t152;

    // 0x141c206d2: imul rsi, r8
    rsi = t153;

    // 0x141c206d6: mov rcx, rsi
    rcx = v6182;

    // 0x141c206d9: shr rcx, 0x3c
    rcx = t154;

    // 0x141c206dd: mov rbx, rsi
    rbx = v6182;

    // 0x141c206e0: shr rbx, 0x20
    rbx = t155;

    // 0x141c206e4: shr rbx, cl
    rbx = t156;

    // 0x141c206f2: xor rbx, rsi
    rbx = t157;

    // 0x141c206f5: imul rbx, r8
    rbx = t158;

    // 0x141c206f9: xor rbx, rdx
    rbx = t159;

    // 0x141c206fc: mov rcx, rbx
    rcx = v6242;

    // 0x141c206ff: sub rcx, r11
    rcx = v6249;

    // 0x141c20702: sub rcx, r13
    rcx = v6251;

    // 0x141c20705: sub rcx, r15
    rcx = v6259;

    // 0x141c20712: add r8, rcx
    r8 = t160;

    // 0x141c20724: sub rax, rcx
    rax = v6051;

    // 0x141c20731: add rdi, rax
    rdi = v6310;

    // 0x141c2073e: mov r10, qword ptr [rbp - 0xd0]
    r10 = v4006;

    // 0x141c20745: mov r14, r10
    r14 = v6322;

    // 0x141c2074f: mov rcx, r14
    rcx = v6333;

    // 0x141c20756: mov rsi, r14
    rsi = v6333;

    // 0x141c2076d: mov rax, r10
    rax = v6322;

    // 0x141c20777: mov rcx, rax
    rcx = v6380;

    // 0x141c2077e: mov r14, rax
    r14 = v6380;

    // 0x141c207a0: mov rdx, r10
    rdx = v6322;

    // 0x141c207aa: mov rcx, rdx
    rcx = v6442;

    // 0x141c207b1: mov r9, rdx
    r9 = v6442;

    // 0x141c207ec: mov r9, r10
    r9 = v6322;

    // 0x141c207f6: mov rcx, r9
    rcx = v6525;

    // 0x141c207fd: mov r14, r9
    r14 = v6525;

    // 0x141c2081e: mov r9, qword ptr [rbp - 0x20]
    r9 = v4404;

    // 0x141c20825: mov r14, qword ptr [rbp - 0x70]
    r14 = v2798;

    // 0x141c20851: mov r9, r10
    r9 = v6322;

    // 0x141c2085b: mov rcx, r9
    rcx = v6640;

    // 0x141c20862: mov rdx, r9
    rdx = v6640;

    // 0x141c20876: mov rax, rdx
    rax = v6680;

    // 0x141c20879: sub rax, r11
    rax = v6687;

    // 0x141c2087c: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v6011;

    // 0x141c20883: sub rax, rsi
    rax = v6689;

    // 0x141c20886: sub rax, r15
    rax = v6699;

    // 0x141c20889: sub rax, r8
    rax = v6707;

    // 0x141c2088c: sub rax, rdi
    rax = v6715;

    // 0x141c2089c: add r11, qword ptr [rbp - 0x90]
    r11 = v3980;

    // 0x141c208a3: add r11, rsi
    r11 = v6741;

    // 0x141c208a6: add r11, qword ptr [rbp - 0xa8]
    r11 = v6749;

    // 0x141c208ad: add r11, rdi
    r11 = v6757;

    // 0x141c208bd: mov r10, r13
    r10 = v6622;

    // 0x141c208c4: add rax, rcx
    rax = v6775;

    // 0x141c208cb: mov rdi, r14
    rdi = v6585;

    // 0x141c208d5: mov r8, qword ptr [rbp - 0x30]
    r8 = v3993;

    // 0x141c208d9: mov rsi, qword ptr [rbp - 0x58]
    rsi = v4023;

    // 0x141c208dd: sub r8, rsi
    r8 = t161;

    // 0x141c208ea: mov r11, qword ptr [rbp - 0x10]
    r11 = v6213;

    // 0x141c208ee: mov rax, r11
    rax = v6853;

    // 0x141c208f1: or rax, rcx
    rax = v6835;

    // 0x141c208f4: imul rax, r8
    rax = v6825;

    // 0x141c208f8: mov r9, qword ptr [rbp - 0xc8]
    r9 = v4019;

    // 0x141c208ff: mov rcx, r9
    rcx = v6868;

    // 0x141c20902: sub rcx, rsi
    rcx = t162;

    // 0x141c20905: add rsi, rax
    rsi = t163;

    // 0x141c20908: sub rcx, rax
    rcx = t164;

    // 0x141c2090b: sub r8, rax
    r8 = t165;

    // 0x141c2090e: mov r15, qword ptr [rbp - 0x38]
    r15 = v6594;

    // 0x141c20916: add rsi, rcx
    rsi = v6880;

    // 0x141c20919: mov rax, r8
    rax = v6896;

    // 0x141c2091c: sub rax, rcx
    rax = v6918;

    // 0x141c20923: add rax, rsi
    rax = v6910;

    // 0x141c20937: mov rax, r9
    rax = v6868;

    // 0x141c2093a: sub rax, rsi
    rax = t166;

    // 0x141c20947: add rdi, rax
    rdi = t167;

    // 0x141c20957: mov rcx, qword ptr [rbp - 8]
    rcx = v5651;

    // 0x141c20972: or r13, r15
    r13 = v6904;

    // 0x141c20975: mov rsi, qword ptr [rbp - 0x88]
    rsi = v3573;

    // 0x141c2097c: mov r9, qword ptr [rbp - 0x28]
    r9 = v6059;

    // 0x141c20980: or rsi, r9
    rsi = v7045;

    // 0x141c20983: or rsi, rcx
    rsi = v7049;

    // 0x141c20986: or rsi, r13
    rsi = v7056;

    // 0x141c20989: or rsi, r11
    rsi = v7063;

    // 0x141c2098c: mov rcx, qword ptr [rbp - 0x18]
    rcx = v5848;

    // 0x141c20990: or rsi, rcx
    rsi = v7070;

    // 0x141c20993: imul rdi, rsi
    rdi = v6972;

    // 0x141c20997: add rax, rdi
    rax = t168;

    // 0x141c2099e: mov r14, qword ptr [rbp - 0x80]
    r14 = v4161;

    // 0x141c209a2: mov rax, r14
    rax = v7109;

    // 0x141c209ab: mov rdi, qword ptr [rbp - 0xe0]
    rdi = v4296;

    // 0x141c209b2: or rdi, rax
    rdi = v7120;

    // 0x141c209c3: mov r8, qword ptr [rbp - 0x68]
    r8 = v2851;

    // 0x141c209c7: sub rax, r8
    rax = v7131;

    // 0x141c209dd: add r8, rax
    r8 = v7145;

    // 0x141c209e0: sub rdi, rax
    rdi = v7151;

    // 0x141c209e7: add r8, rdi
    r8 = v7171;

    // 0x141c209ea: add rdi, rax
    rdi = v7145;

    // 0x141c209ed: sub r12, r8
    r12 = v4731;

    // 0x141c209f4: add rdi, r12
    rdi = v7199;

    // 0x141c209f7: add r12, r8
    r12 = v7175;

    // 0x141c209fd: mov rax, rdi
    rax = v7219;

    // 0x141c20a04: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v5230;

    // 0x141c20a0b: sub rcx, r12
    rcx = v7233;

    // 0x141c20a0e: sub rcx, rax
    rcx = v7235;

    // 0x141c20a11: sub rdi, rax
    rdi = v7219;

    // 0x141c20a14: add r12, rax
    r12 = v7229;

    // 0x141c20a1b: sub rdi, rcx
    rdi = v7251;

    // 0x141c20a1e: add r12, rcx
    r12 = v7267;

    // 0x141c20a25: add r12, rdi
    r12 = v7287;

    // 0x141c20a32: mov r8, r14
    r8 = v7109;

    // 0x141c20a38: add rax, rax
    rax = v7303;

    // 0x141c20a45: lea r11, [r14 + rdi]
    r11 = v7318;

    // 0x141c20a49: mov r15, r11
    r15 = v7320;

    // 0x141c20a4c: sub r11, rax
    r11 = v7320;

    // 0x141c20a5c: mov rcx, r14
    rcx = v7109;

    // 0x141c20aa8: mov rdi, qword ptr [rbp - 8]
    rdi = v6999;

    // 0x141c20aac: or rdi, qword ptr [rbp - 0x88]
    rdi = v3573;

    // 0x141c20ab3: mov r11, qword ptr [rbp - 0xd8]
    r11 = v4021;

    // 0x141c20aba: add r11, rax
    r11 = t169;

    // 0x141c20abd: or rdi, qword ptr [rbp - 0x18]
    rdi = v7443;

    // 0x141c20ac1: imul rdi, r11
    rdi = v7452;

    // 0x141c20ac5: add r9, rdi
    r9 = t170;

    // 0x141c20ac8: mov r14, qword ptr [rbp - 0x78]
    r14 = v4036;

    // 0x141c20acc: add rax, r14
    rax = t171;

    // 0x141c20acf: sub rax, rdi
    rax = t172;

    // 0x141c20ad2: sub r11, rdi
    r11 = t173;

    // 0x141c20ada: add r9, rax
    r9 = v7471;

    // 0x141c20add: sub r11, rax
    r11 = v7497;

    // 0x141c20ae0: or r13, qword ptr [rbp - 0x10]
    r13 = v6213;

    // 0x141c20ae8: add r11, r9
    r11 = v7509;

    // 0x141c20af5: mov r15, qword ptr [rbp - 0x80]
    r15 = v4161;

    // 0x141c20af9: mov rdi, r15
    rdi = v7546;

    // 0x141c20aff: add rdi, rdi
    rdi = v7550;

    // 0x141c20b02: add r15, rax
    r15 = v7544;

    // 0x141c20b05: mov r9, r15
    r9 = v7565;

    // 0x141c20b08: sub r15, rdi
    r15 = v7565;

    // 0x141c20b27: mov rax, qword ptr [rbp - 0xe8]
    rax = v2673;

    // 0x141c20b2e: mov r8, qword ptr [rbp - 0x20]
    r8 = v6789;

    // 0x141c20b35: mov r8, qword ptr [rbp - 0x30]
    r8 = v6932;

    // 0x141c20b3d: mov r8, qword ptr [rbp - 0x58]
    r8 = v7090;

    // 0x141c20b53: mov r12, rax
    r12 = v7636;

    // 0x141c20b84: add rdi, qword ptr [rbp - 0x108]
    rdi = t174;

    // 0x141c20b8b: imul rdi, rsi
    rdi = v7751;

    // 0x141c20b8f: add rdi, rax
    rdi = t175;

    // 0x141c20ba4: mov rdi, qword ptr [rbp - 0x70]
    rdi = v2798;

    // 0x141c20bab: sub r14, rax
    r14 = t176;

    // 0x141c20bb8: add rcx, r14
    rcx = t177;

    // 0x141c20bbb: or r13, qword ptr [rbp - 0x60]
    r13 = v6835;

    // 0x141c20bcc: imul rcx, r13
    rcx = v7803;

    // 0x141c20bd0: add rsi, rcx
    rsi = t178;

    // 0x141c20be8: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v2792;

    // 0x141c20bef: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v4062;

    // 0x141c20bf6: sub rcx, rsi
    rcx = t179;

    // 0x141c20bf9: sub rcx, rax
    rcx = t180;

    // 0x141c20bfc: mov rdi, rcx
    rdi = v7872;

    // 0x141c20c09: add rcx, rdi
    rcx = t181;

    // 0x141c20c0c: imul rcx, r13
    rcx = v7884;

    // 0x141c20c20: add rsi, rcx
    rsi = t182;

    // 0x141c20c35: mov r9, qword ptr [rbp - 0x90]
    r9 = v3980;

    // 0x141c20c3f: mov r8, qword ptr [rbp - 0x98]
    r8 = v3937;

    // 0x141c20c54: sub rax, rcx
    rax = v7951;

    // 0x141c20c57: mov r10, qword ptr [rbp - 0x40]
    r10 = v5677;

    // 0x141c20c5f: add rax, rcx
    rax = v7947;

    // 0x141c20c62: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v5766;

    // 0x141c20c69: sub rsi, rax
    rsi = v7975;

    // 0x141c20c76: add rcx, rsi
    rcx = t183;

    // 0x141c20c79: mov r14, qword ptr [rbp - 0x18]
    r14 = v5848;

    // 0x141c20c81: sub rbx, rax
    rbx = v6242;

    // 0x141c20c84: sub rbx, rcx
    rbx = v8001;

    // 0x141c20c91: add rsi, rbx
    rsi = t184;

    // 0x141c20c94: mov rbx, qword ptr [rbp - 0x10]
    rbx = v6213;

    // 0x141c20c9c: sub rdx, rax
    rdx = v6680;

    // 0x141c20c9f: sub rdx, rcx
    rdx = v8033;

    // 0x141c20ca2: sub rdx, rsi
    rdx = v8041;

    // 0x141c20cb2: add rax, r9
    rax = v7935;

    // 0x141c20cb5: add rax, rcx
    rax = v8067;

    // 0x141c20cb8: add rax, rsi
    rax = v8075;

    // 0x141c20cc8: mov r11, qword ptr [rbp - 0x48]
    r11 = v6622;

    // 0x141c20cd0: add rcx, rdi
    rcx = v8093;

    // 0x141c20d0c: add rax, rcx
    rax = v8161;

    // 0x141c20d13: sub rcx, rax
    rcx = v8157;

    // 0x141c20d20: add rdx, rcx
    rdx = v8183;

    // 0x141c20d27: sub rcx, rdx
    rcx = v8175;

    // 0x141c20d34: add rsi, rcx
    rsi = v8205;

    // 0x141c20d3c: sub rcx, rsi
    rcx = v8197;

    // 0x141c20d49: add rdi, rcx
    rdi = v8227;

    // 0x141c20d50: sub rcx, rdi
    rcx = v8219;

    // 0x141c20d5d: add r8, rcx
    r8 = v8249;

    // 0x141c20d65: sub rcx, r8
    rcx = v8241;

    // 0x141c20d6c: add rax, qword ptr [rbp - 0x100]
    rax = v3961;

    // 0x141c20d73: add rax, rdx
    rax = v8275;

    // 0x141c20d76: add rax, rsi
    rax = v8283;

    // 0x141c20d79: add rax, rdi
    rax = v8291;

    // 0x141c20d7c: add rax, r8
    rax = v8299;

    // 0x141c20d7f: add rax, rcx
    rax = v8307;

    // 0x141c20d9a: pop rbp
    rbp = v2057;

    // 0x140eaf3d4: mov rbp, rsp
    rbp = v8354;

    // 0x140eaf3de: mov rcx, r12
    rcx = v7699;

    // 0x140eaf3e1: mov rax, qword ptr [r12]
    rax = v7638;

    // 0x140eaf3ec: mov rax, qword ptr [r12 + 8]
    rax = v7651;

    // 0x140eaf3f5: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x140eaf3fe: mov rbx, qword ptr [r12 + 0xa8]
    rbx = v2315;

    // 0x140eaf406: mov r14, qword ptr [r12 + 0x198]
    r14 = v8107;

    // 0x140eaf473: mov rsi, rax
    rsi = v8444;

    // 0x140eaf480: mov rdx, rcx
    rdx = v8376;

    // 0x140eaf495: mov rax, qword ptr [rcx + 0x50]
    rax = v7664;

    // 0x140eaf4a0: mov rax, qword ptr [rcx + 0x88]
    rax = v2058;

    // 0x140eaf4ab: mov rax, qword ptr [rcx + 0xc0]
    rax = v2390;

    // 0x140eaf4b9: mov rax, qword ptr [rcx + 0xe8]
    rax = v2051;

    // 0x140eaf4c7: mov rax, qword ptr [rcx + 0xf0]
    rax = v7291;

    // 0x140eaf4d5: mov r9, qword ptr [rcx + 0xf8]
    r9 = v7536;

    // 0x140eaf4e3: mov rax, qword ptr [rcx + 0x120]
    rax = v7763;

    // 0x140eaf4f1: mov r9, qword ptr [rcx + 0x150]
    r9 = v7832;

    // 0x140eaf4ff: mov rcx, qword ptr [rcx + 0x158]
    rcx = v2059;

    // 0x140eaf50a: mov r9, qword ptr [rdx + 0x170]
    r9 = v7914;

    // 0x140eaf571: mov rdi, qword ptr [r8 + r12]
    rdi = v8491;

    // 0x140eaf58d: imul rax, rdi
    rax = t185;

    // 0x140eaf591: add rax, qword ptr [r10 + r12]
    rax = t186;

    // 0x140eaf5d9: mov rdi, r15
    rdi = v8438;

    // 0x140eaf61a: mov rsi, r12
    rsi = v8459;

    // 0x140eaf61d: mov rdx, rbx
    rdx = v8417;

    // 0x140eaf623: mov rbx, rsi
    rbx = v8929;

    // 0x140eaf658: sub rbx, r15
    rbx = v8993;

    // 0x140eaf66b: add rcx, r15
    rcx = v9019;

    // 0x140eaf672: add rcx, rax
    rcx = v9027;

    // 0x140eaf679: mov rax, qword ptr [r9 + r12]
    rax = v8491;

    // 0x140eaf684: mov rax, qword ptr [r10 + r12]
    rax = v8491;

    // 0x140eaf68f: mov rax, qword ptr [r11 + r12]
    rax = v8491;

    // 0x140eaf6a4: mov r13, qword ptr [rbp - 0xa0]
    r13 = v8573;

    // 0x140eaf6ae: mov r9, r12
    r9 = v9108;

    // 0x140eaf6c5: mov rcx, qword ptr [rbp - 0x10]
    rcx = v8444;

    // 0x140eaf6df: sub r9, r10
    r9 = v9167;

    // 0x140eaf6f2: add rax, r10
    rax = v9193;

    // 0x140eaf6f9: add rax, r11
    rax = v9201;

    // 0x140eaf738: sub rdx, r9
    rdx = v9291;

    // 0x140eaf74b: add r10, r9
    r10 = v9317;

    // 0x140eaf752: mov rbx, rdi
    rbx = v8869;

    // 0x140eaf759: add r10, rcx
    r10 = v9325;

    // 0x140eaf769: mov rcx, rsi
    rcx = v8929;

    // 0x140eaf780: mov rdi, qword ptr [rbp - 0x98]
    rdi = v8927;

    // 0x140eaf78a: add r9, rdx
    r9 = v9393;

    // 0x140eaf7bb: mov r11, rcx
    r11 = v9449;

    // 0x140eaf7e1: mov rcx, rdx
    rcx = v9489;

    // 0x140eaf7fb: or rcx, rbx
    rcx = v9491;

    // 0x140eaf7fe: imul rdx, rcx
    rdx = v9514;

    // 0x140eaf805: mov r15, r11
    r15 = v9533;

    // 0x140eaf812: mov rdi, qword ptr [rbp - 0x88]
    rdi = v8547;

    // 0x140eaf819: mov rbx, rdi
    rbx = v9545;

    // 0x140eaf81c: xor rbx, r11
    rbx = t187;

    // 0x140eaf81f: imul rbx, r11
    rbx = t188;

    // 0x140eaf823: mov rcx, rbx
    rcx = v9556;

    // 0x140eaf826: shr rcx, 0x3c
    rcx = t189;

    // 0x140eaf82a: mov rsi, rbx
    rsi = v9556;

    // 0x140eaf82d: shr rsi, 0x20
    rsi = t190;

    // 0x140eaf831: shr rsi, cl
    rsi = t191;

    // 0x140eaf83e: xor rsi, rbx
    rsi = t192;

    // 0x140eaf841: imul rsi, r11
    rsi = t193;

    // 0x140eaf84f: mov r11, rdi
    r11 = v9545;

    // 0x140eaf852: mov r8, rdi
    r8 = v9545;

    // 0x140eaf855: xor r11, rdx
    r11 = t194;

    // 0x140eaf858: imul r11, rdx
    r11 = t195;

    // 0x140eaf85c: mov rcx, r11
    rcx = v9628;

    // 0x140eaf85f: shr rcx, 0x3c
    rcx = t196;

    // 0x140eaf863: mov rbx, r11
    rbx = v9628;

    // 0x140eaf866: shr rbx, 0x20
    rbx = t197;

    // 0x140eaf86a: shr rbx, cl
    rbx = t198;

    // 0x140eaf86d: xor rbx, r11
    rbx = t199;

    // 0x140eaf870: mov rdi, rbx
    rdi = v9657;

    // 0x140eaf87d: mov r15, r8
    r15 = v9619;

    // 0x140eaf880: xor r15, rbx
    r15 = t200;

    // 0x140eaf883: imul r15, rbx
    r15 = t201;

    // 0x140eaf887: mov rcx, r15
    rcx = v9677;

    // 0x140eaf88a: shr rcx, 0x3c
    rcx = t202;

    // 0x140eaf88e: mov r11, r15
    r11 = v9677;

    // 0x140eaf891: shr r11, 0x20
    r11 = t203;

    // 0x140eaf895: shr r11, cl
    r11 = t204;

    // 0x140eaf898: imul rdi, rdx
    rdi = t205;

    // 0x140eaf89c: xor r11, r15
    r11 = t206;

    // 0x140eaf89f: imul r11, rbx
    r11 = t207;

    // 0x140eaf8a3: xor r11, rsi
    r11 = t208;

    // 0x140eaf8b0: mov rbx, r8
    rbx = v9619;

    // 0x140eaf8b3: xor rbx, rdx
    rbx = t209;

    // 0x140eaf8b6: imul rbx, rdx
    rbx = t210;

    // 0x140eaf8ba: mov rcx, rbx
    rcx = v9739;

    // 0x140eaf8bd: shr rcx, 0x3c
    rcx = t211;

    // 0x140eaf8c1: mov r15, rbx
    r15 = v9739;

    // 0x140eaf8c4: shr r15, 0x20
    r15 = t212;

    // 0x140eaf8c8: shr r15, cl
    r15 = t213;

    // 0x140eaf8d5: xor rcx, r11
    rcx = t214;

    // 0x140eaf8d8: xor r15, rbx
    r15 = t215;

    // 0x140eaf8db: imul r15, rdx
    r15 = t216;

    // 0x140eaf8df: xor r15, rsi
    r15 = t217;

    // 0x140eaf8ec: xor r11, r15
    r11 = t218;

    // 0x140eaf901: xor rdi, rsi
    rdi = t219;

    // 0x140eaf915: add rdx, rdi
    rdx = t220;

    // 0x140eaf91a: or r11, rcx
    r11 = t221;

    // 0x140eaf91d: sete bl
    rbx = t222;

    // 0x140eaf92a: mov r15, r8
    r15 = v9619;

    // 0x140eaf92d: xor r15, r11
    r15 = t223;

    // 0x140eaf930: imul r15, r11
    r15 = t224;

    // 0x140eaf934: mov rcx, r15
    rcx = v9883;

    // 0x140eaf937: shr rcx, 0x3c
    rcx = t225;

    // 0x140eaf93b: mov r12, r15
    r12 = v9883;

    // 0x140eaf93e: shr r12, 0x20
    r12 = t226;

    // 0x140eaf942: shr r12, cl
    r12 = t227;

    // 0x140eaf945: xor r12, r15
    r12 = t228;

    // 0x140eaf948: imul r12, r11
    r12 = t229;

    // 0x140eaf94c: xor r12, rsi
    r12 = t230;

    // 0x140eaf95e: sete sil
    rsi = t231;

    // 0x140eaf962: mov r8, rsi
    r8 = v9947;

    // 0x140eaf96f: mov rax, qword ptr [rbp - 0x30]
    rax = v8560;

    // 0x140eaf973: mov r15, rax
    r15 = v9953;

    // 0x140eaf976: xor r15, rsi
    r15 = t232;

    // 0x140eaf979: imul r15, rsi
    r15 = t233;

    // 0x140eaf97d: mov rcx, r15
    rcx = v9964;

    // 0x140eaf980: shr rcx, 0x3c
    rcx = t234;

    // 0x140eaf984: mov r11, r15
    r11 = v9964;

    // 0x140eaf987: shr r11, 0x20
    r11 = t235;

    // 0x140eaf98b: shr r11, cl
    r11 = t236;

    // 0x140eaf98e: and r8d, ebx
    r8 = t237;

    // 0x140eaf991: mov r13, r8
    r13 = v9994;

    // 0x140eaf998: xor r11, r15
    r11 = t238;

    // 0x140eaf99b: imul r11, rsi
    r11 = t239;

    // 0x140eaf9a9: mov r15, rax
    r15 = v9953;

    // 0x140eaf9ac: xor r15, rbx
    r15 = t240;

    // 0x140eaf9af: imul r15, rbx
    r15 = t241;

    // 0x140eaf9b3: mov rcx, r15
    rcx = v10036;

    // 0x140eaf9b6: shr rcx, 0x3c
    rcx = t242;

    // 0x140eaf9ba: mov rsi, r15
    rsi = v10036;

    // 0x140eaf9bd: shr rsi, 0x20
    rsi = t243;

    // 0x140eaf9c1: shr rsi, cl
    rsi = t244;

    // 0x140eaf9c4: xor rsi, r15
    rsi = t245;

    // 0x140eaf9c7: imul rsi, rbx
    rsi = t246;

    // 0x140eaf9cb: xor r11, rsi
    r11 = t247;

    // 0x140eaf9d8: mov r12, rax
    r12 = v9953;

    // 0x140eaf9db: xor r12, r15
    r12 = t248;

    // 0x140eaf9de: imul r12, r15
    r12 = t249;

    // 0x140eaf9e2: mov rcx, r12
    rcx = v10094;

    // 0x140eaf9e5: shr rcx, 0x3c
    rcx = t250;

    // 0x140eaf9e9: mov rbx, r12
    rbx = v10094;

    // 0x140eaf9ec: shr rbx, 0x20
    rbx = t251;

    // 0x140eaf9f0: shr rbx, cl
    rbx = t252;

    // 0x140eaf9fd: xor rcx, r11
    rcx = t253;

    // 0x140eafa00: mov rdi, rcx
    rdi = v10125;

    // 0x140eafa0a: xor rbx, r12
    rbx = t254;

    // 0x140eafa0d: imul rbx, r15
    rbx = t255;

    // 0x140eafa11: xor rbx, rsi
    rbx = t256;

    // 0x140eafa1e: mov r15, rax
    r15 = v9953;

    // 0x140eafa21: xor r15, r11
    r15 = t257;

    // 0x140eafa24: imul r15, r11
    r15 = t258;

    // 0x140eafa28: mov rcx, r15
    rcx = v10174;

    // 0x140eafa2b: shr rcx, 0x3c
    rcx = t259;

    // 0x140eafa2f: mov r12, r15
    r12 = v10174;

    // 0x140eafa32: shr r12, 0x20
    r12 = t260;

    // 0x140eafa36: shr r12, cl
    r12 = t261;

    // 0x140eafa43: xor rcx, rbx
    rcx = t262;

    // 0x140eafa46: mov r8, rcx
    r8 = v10205;

    // 0x140eafa50: xor r12, r15
    r12 = t263;

    // 0x140eafa53: imul r12, r11
    r12 = t264;

    // 0x140eafa57: xor r12, rsi
    r12 = t265;

    // 0x140eafa64: xor rcx, r12
    rcx = t266;

    // 0x140eafa67: mov rbx, rcx
    rbx = v10245;

    // 0x140eafa71: imul rdx, r13
    rdx = t267;

    // 0x140eafa75: mov r13, r14
    r13 = v8419;

    // 0x140eafa84: mov r12, qword ptr [rbp - 0x28]
    r12 = v8923;

    // 0x140eafa9c: sub r11, rdx
    r11 = t268;

    // 0x140eafaa3: mov rcx, r8
    rcx = v10212;

    // 0x140eafaa6: or rcx, rdi
    rcx = t269;

    // 0x140eafaab: or rcx, rbx
    rcx = t270;

    // 0x140eafaae: sete dil
    rdi = t271;

    // 0x140eafabc: xor rax, rbx
    rax = t272;

    // 0x140eafabf: imul rax, rbx
    rax = t273;

    // 0x140eafac3: mov rcx, rax
    rcx = v10354;

    // 0x140eafac6: shr rcx, 0x3c
    rcx = t274;

    // 0x140eafaca: mov r14, rax
    r14 = v10354;

    // 0x140eafacd: shr r14, 0x20
    r14 = t275;

    // 0x140eafad1: shr r14, cl
    r14 = t276;

    // 0x140eafadb: xor r14, rax
    r14 = t277;

    // 0x140eafade: imul r14, rbx
    r14 = t278;

    // 0x140eafae2: xor r14, rsi
    r14 = t279;

    // 0x140eafaec: add r11, rdx
    r11 = v10265;

    // 0x140eafaef: mov rcx, r14
    rcx = v10412;

    // 0x140eafaf2: sub rcx, r11
    rcx = t280;

    // 0x140eafaff: add r12, rcx
    r12 = t281;

    // 0x140eafb06: add r12, r11
    r12 = v10430;

    // 0x140eafb13: mov r14, qword ptr [rbp - 0x50]
    r14 = v8651;

    // 0x140eafb17: mov r11, r14
    r11 = v10472;

    // 0x140eafb1a: xor r11, rsi
    r11 = t282;

    // 0x140eafb1d: imul r11, rsi
    r11 = t283;

    // 0x140eafb21: mov rcx, r11
    rcx = v10483;

    // 0x140eafb24: shr rcx, 0x3c
    rcx = t284;

    // 0x140eafb28: mov r8, r11
    r8 = v10483;

    // 0x140eafb2b: shr r8, 0x20
    r8 = t285;

    // 0x140eafb2f: shr r8, cl
    r8 = t286;

    // 0x140eafb3c: mov r15, r14
    r15 = v10472;

    // 0x140eafb3f: xor r15, rbx
    r15 = t287;

    // 0x140eafb42: imul r15, rbx
    r15 = t288;

    // 0x140eafb46: mov rcx, r15
    rcx = v10523;

    // 0x140eafb49: shr rcx, 0x3c
    rcx = t289;

    // 0x140eafb4d: mov rdx, r15
    rdx = v10523;

    // 0x140eafb50: shr rdx, 0x20
    rdx = t290;

    // 0x140eafb54: shr rdx, cl
    rdx = t291;

    // 0x140eafb57: xor r8, r11
    r8 = t292;

    // 0x140eafb5a: imul r8, rsi
    r8 = t293;

    // 0x140eafb5e: xor rdx, r15
    rdx = t294;

    // 0x140eafb61: imul rdx, rbx
    rdx = t295;

    // 0x140eafb65: xor r8, rdx
    r8 = t296;

    // 0x140eafb72: xor rsi, r8
    rsi = t297;

    // 0x140eafb7f: mov r11, r14
    r11 = v10472;

    // 0x140eafb82: xor r11, r8
    r11 = t298;

    // 0x140eafb85: imul r11, r8
    r11 = t299;

    // 0x140eafb89: mov rcx, r11
    rcx = v10601;

    // 0x140eafb8c: shr rcx, 0x3c
    rcx = t300;

    // 0x140eafb90: mov rbx, r11
    rbx = v10601;

    // 0x140eafb93: shr rbx, 0x20
    rbx = t301;

    // 0x140eafb97: shr rbx, cl
    rbx = t302;

    // 0x140eafb9a: xor rbx, r11
    rbx = t303;

    // 0x140eafb9d: imul rbx, r8
    rbx = t304;

    // 0x140eafba1: xor rbx, rdx
    rbx = t305;

    // 0x140eafbae: xor rcx, rbx
    rcx = t306;

    // 0x140eafbb4: mov r11b, byte ptr [rbp - 0x38]
    r11 = t307;

    // 0x140eafbbb: mov rbx, r12
    rbx = v10462;

    // 0x140eafbbe: neg rbx
    rbx = t308;

    // 0x140eafbcb: sub r15, r12
    r15 = t309;

    // 0x140eafbda: or rcx, rsi
    rcx = t310;

    // 0x140eafbe7: mov rax, qword ptr [rbp - 0x18]
    rax = v9039;

    // 0x140eafbfd: mov rax, qword ptr [rbp - 0x10]
    rax = v9213;

    // 0x140eafc1e: sete al
    rax = t311;

    // 0x140eafc2b: mov rdi, r14
    rdi = v10472;

    // 0x140eafc2e: xor rdi, rsi
    rdi = t312;

    // 0x140eafc31: imul rdi, rsi
    rdi = t313;

    // 0x140eafc35: mov rcx, rdi
    rcx = v10774;

    // 0x140eafc38: shr rcx, 0x3c
    rcx = t314;

    // 0x140eafc3c: mov r8, rdi
    r8 = v10774;

    // 0x140eafc3f: shr r8, 0x20
    r8 = t315;

    // 0x140eafc43: shr r8, cl
    r8 = t316;

    // 0x140eafc50: mov r10, qword ptr [rbp - 0x20]
    r10 = v9428;

    // 0x140eafc58: xor r8, rdi
    r8 = t317;

    // 0x140eafc5b: imul r8, rsi
    r8 = t318;

    // 0x140eafc62: xor r8, rdx
    r8 = t319;

    // 0x140eafc77: sete cl
    rcx = t320;

    // 0x140eafc7f: mov r8, rcx
    r8 = v10859;

    // 0x140eafc90: mov rsi, r14
    rsi = v10472;

    // 0x140eafc93: xor rsi, rax
    rsi = t321;

    // 0x140eafc96: imul rsi, rax
    rsi = t322;

    // 0x140eafc9a: mov rcx, rsi
    rcx = v10890;

    // 0x140eafc9d: shr rcx, 0x3c
    rcx = t323;

    // 0x140eafca1: mov rdi, rsi
    rdi = v10890;

    // 0x140eafca4: shr rdi, 0x20
    rdi = t324;

    // 0x140eafca8: shr rdi, cl
    rdi = t325;

    // 0x140eafcab: xor rdi, rsi
    rdi = t326;

    // 0x140eafcae: imul rdi, rax
    rdi = t327;

    // 0x140eafcb2: xor rdi, rdx
    rdi = t328;

    // 0x140eafcbf: add rdx, rdi
    rdx = t329;

    // 0x140eafcc2: mov rax, rbx
    rax = v10670;

    // 0x140eafcc5: sub rax, r15
    rax = v10947;

    // 0x140eafcc8: add rdx, rax
    rdx = t330;

    // 0x140eafccf: add r15, rdx
    r15 = v10965;

    // 0x140eafcd2: sub rbx, r15
    rbx = v10670;

    // 0x140eafcdf: mov r14, qword ptr [rbp - 0x58]
    r14 = v9084;

    // 0x140eafce3: mov rdi, r14
    rdi = v10987;

    // 0x140eafced: mov rcx, rdi
    rcx = v10998;

    // 0x140eafcf4: mov r10, rdi
    r10 = v10998;

    // 0x140eafd08: add r9, rbx
    r9 = t331;

    // 0x140eafd1c: mov rdi, r14
    rdi = v10987;

    // 0x140eafd26: mov rcx, rdi
    rcx = v11059;

    // 0x140eafd2d: mov r8, rdi
    r8 = v11059;

    // 0x140eafd58: mov r8, r14
    r8 = v10987;

    // 0x140eafd62: mov rcx, r8
    rcx = v11126;

    // 0x140eafd69: mov r11, r8
    r11 = v11126;

    // 0x140eafd8d: mov rdi, qword ptr [rbp - 0x40]
    rdi = v8869;

    // 0x140eafdb3: mov rdi, r14
    rdi = v10987;

    // 0x140eafdbd: mov rcx, rdi
    rcx = v11237;

    // 0x140eafdc4: mov r8, rdi
    r8 = v11237;

    // 0x140eafdeb: mov r8, rsi
    r8 = v11301;

    // 0x140eafdf8: mov rdi, r14
    rdi = v10987;

    // 0x140eafe02: mov rcx, rdi
    rcx = v11316;

    // 0x140eafe09: mov r11, rdi
    r11 = v11316;

    // 0x140eafe27: add rax, r11
    rax = t332;

    // 0x140eafe2a: sub rax, rdx
    rax = v11383;

    // 0x140eafe2d: sub rax, r9
    rax = v11391;

    // 0x140eafe3a: add rcx, rax
    rcx = t333;

    // 0x140eafe3d: add r12, qword ptr [rbp - 0xa8]
    r12 = t334;

    // 0x140eafe44: add r12, r15
    r12 = v11417;

    // 0x140eafe47: add r12, r9
    r12 = v11425;

    // 0x140eafe4e: mov r9, r8
    r9 = v11347;

    // 0x140eafe51: add r12, rcx
    r12 = v11433;

    // 0x140eafe69: mov rsi, qword ptr [rbp - 0x48]
    rsi = v8391;

    // 0x140eafe6d: mov rcx, rsi
    rcx = v11494;

    // 0x140eafe70: and rcx, 0xffffffffffffff00
    rcx = t335;

    // 0x140eafe7a: or rdx, rcx
    rdx = t336;

    // 0x140eafe87: imul rax, rdx
    rax = t337;

    // 0x140eafe94: mov rdi, qword ptr [rbp - 0x18]
    rdi = v10733;

    // 0x140eafe98: mov rdx, rdi
    rdx = v11537;

    // 0x140eafea8: mov rcx, rsi
    rcx = v11494;

    // 0x140eafeab: imul r13, rsi
    r13 = t338;

    // 0x140eafeb6: sub rcx, rdx
    rcx = v11550;

    // 0x140eafeb9: mov rsi, rcx
    rsi = v11567;

    // 0x140eafebc: mov r15, qword ptr [rbp - 0x80]
    r15 = v9994;

    // 0x140eafec0: imul rsi, r15
    rsi = t339;

    // 0x140eafec4: add rdx, rsi
    rdx = v11579;

    // 0x140eafec7: mov r8, qword ptr [rbp - 0x28]
    r8 = v10383;

    // 0x140eafecb: or r8, qword ptr [rbp - 0x90]
    r8 = v10288;

    // 0x140eafed2: sub rax, rdx
    rax = t340;

    // 0x140eafed9: mov r10, r8
    r10 = v11593;

    // 0x140eafee0: add rsi, rax
    rsi = v11579;

    // 0x140eafee3: sub rcx, rsi
    rcx = t341;

    // 0x140eafee6: sub r13, rdx
    r13 = t342;

    // 0x140eafee9: add rdx, rax
    rdx = v11583;

    // 0x140eafeec: sub r13, rax
    r13 = v11641;

    // 0x140eafeef: mov r8, qword ptr [rbp - 0x20]
    r8 = v10859;

    // 0x140eafef3: mov rax, r8
    rax = v11665;

    // 0x140eafef6: mov rsi, qword ptr [rbp - 0x78]
    rsi = v10688;

    // 0x140eafefa: or rax, rsi
    rax = v11669;

    // 0x140eaff08: add rdx, rcx
    rdx = v11649;

    // 0x140eaff0b: sub r13, rcx
    r13 = v11657;

    // 0x140eaff0e: mov rax, r9
    rax = v11445;

    // 0x140eaff11: mov r11, r9
    r11 = v11445;

    // 0x140eaff18: mov rbx, qword ptr [rbp - 0x10]
    rbx = v11193;

    // 0x140eaff1c: or rax, rbx
    rax = v11724;

    // 0x140eaff23: mov r9, rax
    r9 = v11726;

    // 0x140eaff26: add r13, rdx
    r13 = v11693;

    // 0x140eaff29: mov rcx, qword ptr [rbp - 0x118]
    rcx = v8534;

    // 0x140eaff3e: add r14, rcx
    r14 = v11747;

    // 0x140eaff45: or r15, rsi
    r15 = v11577;

    // 0x140eaff48: or r15, r8
    r15 = v11791;

    // 0x140eaff4b: or r15, r10
    r15 = v11798;

    // 0x140eaff4e: mov rax, qword ptr [rbp - 0x88]
    rax = v8547;

    // 0x140eaff55: mov rcx, qword ptr [rbp - 0x70]
    rcx = v10716;

    // 0x140eaff59: sub rax, rcx
    rax = v11812;

    // 0x140eaff5c: imul rax, r15
    rax = t343;

    // 0x140eaff60: mov rdx, rdi
    rdx = v11537;

    // 0x140eaff63: mov r12, rdi
    r12 = v11537;

    // 0x140eaff66: sub r12, rcx
    r12 = v11830;

    // 0x140eaff69: sub r12, rax
    r12 = t344;

    // 0x140eaff6c: add rax, rcx
    rax = v11824;

    // 0x140eaff73: add r12, rax
    r12 = v11848;

    // 0x140eaff78: mov r14, qword ptr [rbp - 0x30]
    r14 = v8560;

    // 0x140eaff7c: or eax, r14d
    rax = t345;

    // 0x140eaff7f: lea r9d, [rdi + r14]
    r9 = t346;

    // 0x140eaff83: mov esi, r9d
    rsi = t346;

    // 0x140eaff89: mov rax, qword ptr [rbp - 0x50]
    rax = v8651;

    // 0x140eaff8d: mov rcx, qword ptr [rbp - 0x60]
    rcx = v8404;

    // 0x140eaff91: sub rcx, rax
    rcx = t347;

    // 0x140eaff94: mov rdx, rbx
    rdx = v11724;

    // 0x140eaff97: or rdx, r15
    rdx = v11805;

    // 0x140eaff9a: or rdx, r11
    rdx = v11907;

    // 0x140eaffa1: imul rcx, rdx
    rcx = t348;

    // 0x140eaffa5: add rcx, rax
    rcx = t349;

    // 0x140eaffb1: mov rax, rdi
    rax = v11537;

    // 0x140eaffb8: and esi, edx
    rsi = t350;

    // 0x140eaffc7: shr r14, 0x19
    r14 = t351;

    // 0x140eaffcb: lea edi, [rax + r14]
    rdi = t352;

    // 0x140eaffcf: or eax, r14d
    rax = t353;

    // 0x140eaffd7: seta r8b
    r8 = t354;

    // 0x140eaffe0: seta bl
    rbx = t355;

    // 0x140eaffed: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v9585;

    // 0x140eafffc: add edi, r8d
    rdi = t356;

    // 0x140eaffff: mov esi, edi
    rsi = t356;

    // 0x140eb0001: and esi, edx
    rsi = t357;

    // 0x140eb0003: sub edi, eax
    rdi = t358;

    // 0x140eb0005: sub edi, ebx
    rdi = t359;

    // 0x140eb0007: and edx, edi
    rdx = t360;

    // 0x140eb0009: shl rdi, 0x19
    rdi = t361;

    // 0x140eb000d: or r9, rdi
    r9 = v12109;

    // 0x140eb0010: mov rcx, qword ptr [rbp - 0x18]
    rcx = v10733;

    // 0x140eb001c: mov rdi, qword ptr [rbp - 0x30]
    rdi = v8560;

    // 0x140eb0020: shr rdi, 0x32
    rdi = t362;

    // 0x140eb0027: or r10d, edi
    r10 = t363;

    // 0x140eb002f: seta cl
    rcx = t364;

    // 0x140eb0032: add r14d, r8d
    r14 = t365;

    // 0x140eb003f: sete r11b
    r11 = t366;

    // 0x140eb0043: and r11d, r8d
    r11 = t367;

    // 0x140eb0046: or r11d, ecx
    r11 = t368;

    // 0x140eb004d: seta cl
    rcx = t369;

    // 0x140eb0050: add eax, ebx
    rax = t370;

    // 0x140eb0052: neg eax
    rax = t371;

    // 0x140eb005b: sete dl
    rdx = t372;

    // 0x140eb005e: and edx, ebx
    rdx = t373;

    // 0x140eb0060: or edx, ecx
    rdx = t374;

    // 0x140eb0062: add edx, r10d
    rdx = t375;

    // 0x140eb0065: mov rax, qword ptr [rbp - 0x18]
    rax = v12125;

    // 0x140eb0069: add eax, edi
    rax = t376;

    // 0x140eb006b: add eax, r11d
    rax = t377;

    // 0x140eb006e: sub eax, edx
    rax = t378;

    // 0x140eb0070: mov rcx, rax
    rcx = v12317;

    // 0x140eb007d: and rax, r9
    rax = t379;

    // 0x140eb0080: shl rcx, 0x32
    rcx = t380;

    // 0x140eb0084: or rax, rcx
    rax = t381;

    // 0x140eb0087: mov rcx, qword ptr [rbp - 0x30]
    rcx = v8560;

    // 0x140eb008b: sub rcx, rax
    rcx = t382;

    // 0x140eb008e: imul rcx, r15
    rcx = t383;

    // 0x140eb0092: mov r11, qword ptr [rbp - 0x128]
    r11 = v9071;

    // 0x140eb0099: sub r11, rax
    r11 = t384;

    // 0x140eb009c: sub r11, rcx
    r11 = t385;

    // 0x140eb009f: add rcx, rax
    rcx = t386;

    // 0x140eb00a2: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v11726;

    // 0x140eb00ad: add r11, rcx
    r11 = v12382;

    // 0x140eb00b0: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v10245;

    // 0x140eb00b7: or rcx, qword ptr [rbp - 0xe0]
    rcx = t387;

    // 0x140eb00cc: mov r15, qword ptr [rbp - 0x98]
    r15 = v8927;

    // 0x140eb00e2: mov r9b, byte ptr [rbp - 2]
    r9 = t388;

    // 0x140eb00e9: or rcx, qword ptr [rbp - 0xe8]
    rcx = t389;

    // 0x140eb00fa: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v11447;

    // 0x140eb0101: lea rcx, [r14 + rcx + 0xbd2d2]
    rcx = t390;

    // 0x140eb0109: mov r10, qword ptr [rbp - 0x108]
    r10 = v8376;

    // 0x140eb0117: mov rbx, qword ptr [rbp - 0x60]
    rbx = v11936;

    // 0x140eb011f: mov rbx, qword ptr [rbp - 0x58]
    rbx = v11772;

    // 0x140eb0132: mov r12, r10
    r12 = v12456;

    // 0x140eb0135: setne bl
    rbx = t391;

    // 0x140eb0138: or bl, r9b
    rbx = t392;

    // 0x140eb013b: and bl, r8b
    rbx = t393;

    // 0x140eb013e: movzx r8d, bl
    r8 = t394;

    // 0x140eb0142: or r8, qword ptr [rbp - 0xb8]
    r8 = v12548;

    // 0x140eb0149: imul r8, r15
    r8 = t395;

    // 0x140eb0157: imul r9, r8
    r9 = t396;

    // 0x140eb015b: add r9, rdi
    r9 = t397;

    // 0x140eb0176: imul r8, r10
    r8 = t398;

    // 0x140eb017a: add r8, rdi
    r8 = t399;

    // 0x140eb017d: mov r15, rdx
    r15 = v12390;

    // 0x140eb0184: add r8, r9
    r8 = v12567;

    // 0x140eb018f: mov rdx, qword ptr [rbp - 0x138]
    rdx = v8586;

    // 0x140eb0196: sub rdx, rax
    rdx = t400;

    // 0x140eb0199: mov rbx, qword ptr [rbp - 0x10]
    rbx = v11914;

    // 0x140eb019d: imul rdx, rbx
    rdx = t401;

    // 0x140eb01a1: add rdx, rax
    rdx = t402;

    // 0x140eb01ac: or rsi, qword ptr [rbp - 0x110]
    rsi = v9489;

    // 0x140eb01c1: mov r10, qword ptr [rbp - 0x140]
    r10 = v8599;

    // 0x140eb01cc: mov r11, qword ptr [rbp - 0x20]
    r11 = v10859;

    // 0x140eb01d0: or rsi, r11
    rsi = v12655;

    // 0x140eb01d3: mov rdi, rsi
    rdi = v12674;

    // 0x140eb01ec: add r9, rdx
    r9 = v12668;

    // 0x140eb01f3: mov edx, dword ptr [rbp - 0xc0]
    rdx = t403;

    // 0x140eb01f9: add rdx, r10
    rdx = v12708;

    // 0x140eb0200: add rdi, rdx
    rdi = v12710;

    // 0x140eb0207: add rdi, r9
    rdi = v12695;

    // 0x140eb0220: mov r10, qword ptr [rbp - 0x158]
    r10 = v8612;

    // 0x140eb0227: imul rdx, r10
    rdx = t404;

    // 0x140eb022b: mov rdi, rsi
    rdi = v12674;

    // 0x140eb022e: imul rdi, r10
    rdi = v12757;

    // 0x140eb0240: imul r9, rdi
    r9 = t405;

    // 0x140eb0244: add r9, rdx
    r9 = t406;

    // 0x140eb0247: imul r10, r8
    r10 = t407;

    // 0x140eb024b: add r10, qword ptr [rbp - 0x70]
    r10 = v12785;

    // 0x140eb024f: imul rdi, rax
    rdi = t408;

    // 0x140eb0253: add rdi, r10
    rdi = t409;

    // 0x140eb025a: add rdi, r9
    rdi = v12777;

    // 0x140eb0273: mov rdi, qword ptr [rbp - 0x148]
    rdi = v8625;

    // 0x140eb027a: imul rdx, rdi
    rdx = t410;

    // 0x140eb027e: imul rsi, rdi
    rsi = v12836;

    // 0x140eb028f: imul rdi, rsi
    rdi = t411;

    // 0x140eb0293: add rdi, rdx
    rdi = t412;

    // 0x140eb0296: imul rsi, rax
    rsi = t413;

    // 0x140eb029a: add rsi, qword ptr [rbp - 0x150]
    rsi = t414;

    // 0x140eb02a5: add rsi, rdi
    rsi = v12859;

    // 0x140eb02b0: mov rax, qword ptr [rbp - 0x168]
    rax = v8638;

    // 0x140eb02b7: mov rdx, qword ptr [rbp - 0x160]
    rdx = v8757;

    // 0x140eb02be: sub rdx, rax
    rdx = t415;

    // 0x140eb02c5: add rdx, rax
    rdx = v12902;

    // 0x140eb02d0: mov rax, qword ptr [rbp - 0x130]
    rax = v9058;

    // 0x140eb02d7: mov rdx, qword ptr [rbp - 0x50]
    rdx = v8651;

    // 0x140eb02db: sub rax, rdx
    rax = t416;

    // 0x140eb02e2: add rax, rdx
    rax = v12939;

    // 0x140eb02ed: mov rax, qword ptr [rbp - 0x170]
    rax = v8664;

    // 0x140eb02f4: mov r9, qword ptr [rbp - 0xf0]
    r9 = v10748;

    // 0x140eb02fb: sub rax, r9
    rax = v12972;

    // 0x140eb02fe: imul rax, rbx
    rax = t417;

    // 0x140eb0302: add rax, r9
    rax = v12984;

    // 0x140eb0317: mov rax, qword ptr [rbp - 0xa8]
    rax = v8378;

    // 0x140eb0329: mov rsi, rax
    rsi = v13009;

    // 0x140eb032c: mov r8, rax
    r8 = v13009;

    // 0x140eb032f: sub rsi, rdx
    rsi = v13023;

    // 0x140eb033f: add rax, qword ptr [rbp - 0x100]
    rax = t418;

    // 0x140eb034b: sub rsi, rax
    rsi = v13027;

    // 0x140eb035b: add rax, rdx
    rax = v13019;

    // 0x140eb035e: mov rbx, qword ptr [rbp - 0x78]
    rbx = v10688;

    // 0x140eb0366: mov rdx, r9
    rdx = v12974;

    // 0x140eb0369: sub rdx, rax
    rdx = v13089;

    // 0x140eb036c: sub rdx, rdi
    rdx = v13091;

    // 0x140eb036f: mov rsi, rdx
    rsi = v13099;

    // 0x140eb037c: add rdx, rsi
    rdx = v13109;

    // 0x140eb037f: add rax, rdi
    rax = v13085;

    // 0x140eb038c: add rsi, rax
    rsi = v13127;

    // 0x140eb0393: add rsi, rdx
    rsi = v13129;

    // 0x140eb03af: mov rdx, qword ptr [rbp - 0x120]
    rdx = v9828;

    // 0x140eb03b6: add rdx, r8
    rdx = t419;

    // 0x140eb03b9: sub rax, rdx
    rax = t420;

    // 0x140eb03bc: mov rsi, rdx
    rsi = v13171;

    // 0x140eb03c9: add rdx, rax
    rdx = t421;

    // 0x140eb03d6: add rax, rsi
    rax = t422;

    // 0x140eb03dd: add rax, rdx
    rax = v13201;

    // 0x140eb03fb: mov r9, qword ptr [rbp - 0xa0]
    r9 = v8573;

    // 0x140eb0412: add rdx, rax
    rdx = v13258;

    // 0x140eb0427: mov rsi, qword ptr [rbp - 0x80]
    rsi = v9994;

    // 0x140eb042b: imul rax, rsi
    rax = t423;

    // 0x140eb0439: imul rdx, rsi
    rdx = t424;

    // 0x140eb043d: add r14, rdx
    r14 = t425;

    // 0x140eb0445: sub rdx, r14
    rdx = v13295;

    // 0x140eb0452: add rsi, rdx
    rsi = t426;

    // 0x140eb0459: sub rdx, rsi
    rdx = v13311;

    // 0x140eb0466: add rdi, rdx
    rdi = t427;

    // 0x140eb046d: sub rdx, rdi
    rdx = v13333;

    // 0x140eb047a: add r8, rdx
    r8 = t428;

    // 0x140eb0481: add rax, r9
    rax = t429;

    // 0x140eb0484: add rax, r14
    rax = v13377;

    // 0x140eb0487: add rax, rsi
    rax = v13385;

    // 0x140eb048a: add rax, rdi
    rax = v13393;

    // 0x140eb048d: add rax, r8
    rax = v13401;

    // 0x140eb049a: add rdx, rax
    rdx = t430;

    // 0x140eb049d: add rdx, rcx
    rdx = t431;

    // 0x140eb04a7: pop rbp
    rbp = v8349;

    // 0x140496401: mov rsp, r12
    rsp = v12528;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v11739;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v12480;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v12493;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v11860;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v12396;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v12636;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v12734;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v12813;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v12883;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v12918;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v12953;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v12988;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v13467;

    // 0x14014ff7b: mov rax, rcx
    rax = v13461;

    // 0x14014ff88: mov r10, rsi
    r10 = v13595;

    // 0x14014ff8b: imul r10, r8
    r10 = t432;

    // 0x14014ff8f: mov rbx, r10
    rbx = v13603;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t433;

    // 0x14014ff96: mov rcx, r10
    rcx = v13603;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t434;

    // 0x14014ff9d: shr rbx, cl
    rbx = t435;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v13517;

    // 0x14014ffa3: xor rbx, r10
    rbx = t436;

    // 0x14014ffa6: imul rbx, r8
    rbx = t437;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t438;

    // 0x14014ffad: shl rax, 0x30
    rax = t439;

    // 0x14014ffb1: or rax, r9
    rax = t440;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t441;

    // 0x14014ffc9: neg rcx
    rcx = t442;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t443;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t444;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t445;

    // 0x14014fff8: imul rdx, rbx
    rdx = t446;

    // 0x140150003: sub r9, rdx
    r9 = t447;

    // 0x140150006: mov rdx, rax
    rdx = v13659;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t448;
    *(uint8_t*)0x7fff001fee4e = t449;
    *(uint8_t*)0x7fff001fee4d = t450;
    *(uint8_t*)0x7fff001fee4c = t451;
    *(uint8_t*)0x7fff001fee4b = t452;
    *(uint8_t*)0x7fff001fee4a = t453;
    *(uint8_t*)0x7fff001fee49 = t454;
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
    *(uint8_t*)0x7fff001fee77 = t455;
    *(uint8_t*)0x7fff001fee76 = t456;
    *(uint8_t*)0x7fff001fee75 = t457;
    *(uint8_t*)0x7fff001fee74 = t458;
    *(uint8_t*)0x7fff001fee73 = t459;
    *(uint8_t*)0x7fff001fee72 = t460;
    *(uint8_t*)0x7fff001fee71 = t461;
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
    *(uint8_t*)0x7fff001fee97 = t462;
    *(uint8_t*)0x7fff001fee96 = t463;
    *(uint8_t*)0x7fff001fee95 = t464;
    *(uint8_t*)0x7fff001fee94 = t465;
    *(uint8_t*)0x7fff001fee93 = t466;
    *(uint8_t*)0x7fff001fee92 = t467;
    *(uint8_t*)0x7fff001fee91 = t468;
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
    *(uint8_t*)0x7fff001feecf = t469;
    *(uint8_t*)0x7fff001feece = t470;
    *(uint8_t*)0x7fff001feecd = t471;
    *(uint8_t*)0x7fff001feecc = t472;
    *(uint8_t*)0x7fff001feecb = t473;
    *(uint8_t*)0x7fff001feeca = t474;
    *(uint8_t*)0x7fff001feec9 = t475;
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
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t476;
    *(uint8_t*)0x7fff001fee26 = t477;
    *(uint8_t*)0x7fff001fee25 = t478;
    *(uint8_t*)0x7fff001fee24 = t479;
    *(uint8_t*)0x7fff001fee23 = t480;
    *(uint8_t*)0x7fff001fee22 = t481;
    *(uint8_t*)0x7fff001fee21 = t482;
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
    *(uint8_t*)0x7fff001fef2f = t483;
    *(uint8_t*)0x7fff001fef2e = t484;
    *(uint8_t*)0x7fff001fef2d = t485;
    *(uint8_t*)0x7fff001fef2c = t486;
    *(uint8_t*)0x7fff001fef2b = t487;
    *(uint8_t*)0x7fff001fef2a = t488;
    *(uint8_t*)0x7fff001fef29 = t489;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t490;
    *(uint8_t*)0x7fff001fef3e = t491;
    *(uint8_t*)0x7fff001fef3d = t492;
    *(uint8_t*)0x7fff001fef3c = t493;
    *(uint8_t*)0x7fff001fef3b = t494;
    *(uint8_t*)0x7fff001fef3a = t495;
    *(uint8_t*)0x7fff001fef39 = t496;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t497;
    *(uint8_t*)0x7fff001fef46 = t498;
    *(uint8_t*)0x7fff001fef45 = t499;
    *(uint8_t*)0x7fff001fef44 = t500;
    *(uint8_t*)0x7fff001fef43 = t501;
    *(uint8_t*)0x7fff001fef42 = t502;
    *(uint8_t*)0x7fff001fef41 = t503;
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
    *(uint8_t*)0x7fff001fef67 = t504;
    *(uint8_t*)0x7fff001fef66 = t505;
    *(uint8_t*)0x7fff001fef65 = t506;
    *(uint8_t*)0x7fff001fef64 = t507;
    *(uint8_t*)0x7fff001fef63 = t508;
    *(uint8_t*)0x7fff001fef62 = t509;
    *(uint8_t*)0x7fff001fef61 = t510;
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
    *(uint8_t*)0x7fff001fef97 = t511;
    *(uint8_t*)0x7fff001fef96 = t512;
    *(uint8_t*)0x7fff001fef95 = t513;
    *(uint8_t*)0x7fff001fef94 = t514;
    *(uint8_t*)0x7fff001fef93 = t515;
    *(uint8_t*)0x7fff001fef92 = t516;
    *(uint8_t*)0x7fff001fef91 = t517;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t518;
    *(uint8_t*)0x7fff001fef9e = t519;
    *(uint8_t*)0x7fff001fef9d = t520;
    *(uint8_t*)0x7fff001fef9c = t521;
    *(uint8_t*)0x7fff001fef9b = t522;
    *(uint8_t*)0x7fff001fef9a = t523;
    *(uint8_t*)0x7fff001fef99 = t524;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t525;
    *(uint8_t*)0x7fff001fefb6 = t526;
    *(uint8_t*)0x7fff001fefb5 = t527;
    *(uint8_t*)0x7fff001fefb4 = t528;
    *(uint8_t*)0x7fff001fefb3 = t529;
    *(uint8_t*)0x7fff001fefb2 = t530;
    *(uint8_t*)0x7fff001fefb1 = t531;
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

    // 0x140439500: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1411175c7: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1411175d8: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141c1fc9b: push rbp
    *(uint8_t*)0x7fff001fee37 = t504;
    *(uint8_t*)0x7fff001fee36 = t505;
    *(uint8_t*)0x7fff001fee35 = t506;
    *(uint8_t*)0x7fff001fee34 = t507;
    *(uint8_t*)0x7fff001fee33 = t508;
    *(uint8_t*)0x7fff001fee32 = t509;
    *(uint8_t*)0x7fff001fee31 = t510;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141c1fcd3: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v2802;

    // 0x141c1fce1: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v2822;

    // 0x141c1fd03: mov r10d, ecx
    *(bytes<0>*)<sym> = t532;

    // 0x141c1fd09: and r10d, edi
    *(bytes<0>*)<sym> = t533;

    // 0x141c1fd0c: mov r8d, ecx
    *(bytes<0>*)<sym> = t532;

    // 0x141c1fd12: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t534;
    *(uint8_t*)0x7fff001fed2e = t535;
    *(uint8_t*)0x7fff001fed2d = t536;
    *(uint8_t*)0x7fff001fed2c = t537;
    *(uint8_t*)0x7fff001fed2b = t538;
    *(uint8_t*)0x7fff001fed2a = t539;
    *(uint8_t*)0x7fff001fed29 = t540;
    *(uint64_t*)0x7fff001fed28 = v2796;

    // 0x141c1fd19: shr r8d, 0xf
    *(bytes<0>*)<sym> = t541;

    // 0x141c1fd1f: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v2851;

    // 0x141c1fd28: test r11d, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c1fd31: cmp r11w, r10w
    *(bytes<0>*)<sym> = t542;

    // 0x141c1fd45: add r13d, r9d
    *(bytes<0>*)<sym> = t543;

    // 0x141c1fd48: and edi, r13d
    *(bytes<0>*)<sym> = t544;

    // 0x141c1fd4b: shl r13d, 0xf
    *(bytes<0>*)<sym> = t545;

    // 0x141c1fd4f: or r13d, r10d
    *(bytes<0>*)<sym> = t546;

    // 0x141c1fd52: mov r10d, eax
    *(bytes<0>*)<sym> = t547;

    // 0x141c1fd55: shr r10d, 0x1e
    *(bytes<0>*)<sym> = t548;

    // 0x141c1fd60: add r8d, r9d
    *(bytes<0>*)<sym> = t543;

    // 0x141c1fd63: test r8d, 0x7fff
    *(bytes<0>*)<sym> = t549;

    // 0x141c1fd71: cmp bx, di
    *(bytes<0>*)<sym> = t550;

    // 0x141c1fd7b: test ebx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c1fd92: movzx ecx, dil
    *(bytes<0>*)<sym> = t551;
    *(bytes<0>*)<sym> = t552;

    // 0x141c1fd96: shl ecx, 0x1e
    *(bytes<0>*)<sym> = t553;

    // 0x141c1fd99: and r13d, 0x3fffffff
    *(bytes<0>*)<sym> = t554;

    // 0x141c1fda0: or r13d, ecx
    *(bytes<0>*)<sym> = t555;

    // 0x141c1fe3a: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t556;
    *(uint8_t*)0x7fff001fee0e = t557;
    *(uint8_t*)0x7fff001fee0d = t558;
    *(uint8_t*)0x7fff001fee0c = t559;
    *(uint8_t*)0x7fff001fee0b = t560;
    *(uint8_t*)0x7fff001fee0a = t561;
    *(uint8_t*)0x7fff001fee09 = t562;
    *(uint64_t*)0x7fff001fee08 = v3220;

    // 0x141c1fe8d: cmp r10, rcx
    *(bytes<0>*)<sym> = t563;

    // 0x141c1fea0: and eax, edi
    *(bytes<0>*)<sym> = t564;

    // 0x141c1fea2: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t565;
    *(uint8_t*)0x7fff001fee1e = t566;
    *(uint8_t*)0x7fff001fee1d = t567;
    *(uint8_t*)0x7fff001fee1c = t568;
    *(uint8_t*)0x7fff001fee1b = t569;
    *(uint8_t*)0x7fff001fee1a = t570;
    *(uint8_t*)0x7fff001fee19 = t571;
    *(uint64_t*)0x7fff001fee18 = v3462;

    // 0x141c1feb4: cmp r15, rdi
    *(bytes<0>*)<sym> = 0xe2f35c90ab1f904b;

    // 0x141c1fec7: cmp r15, rdi
    *(bytes<0>*)<sym> = 0xe2f35c90ab1f904c;

    // 0x141c1fed0: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v3515;

    // 0x141c1fee0: cmp r15, rdi
    *(bytes<0>*)<sym> = 0xf7f1c3c585ca34d4;

    // 0x141c1fee6: mov dword ptr [rbp - 0x38], eax
    *(uint32_t*)0x7fff001fedf8 = 0x0;

    // 0x141c1fef5: cmp r15, rdi
    *(bytes<0>*)<sym> = 0xf7f1c3c585ca34d3;

    // 0x141c1fefe: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v3573;

    // 0x141c1ffc4: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v3700;

    // 0x141c20017: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xeff4ad9f7886765c;

    // 0x141c20024: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v3937;

    // 0x141c20041: mov qword ptr [rbp - 0x100], rax
    *(uint64_t*)0x7fff001fed30 = v3961;

    // 0x141c2004c: mov qword ptr [rbp - 0x90], rax
    *(uint64_t*)0x7fff001feda0 = v3980;

    // 0x141c20058: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t572;
    *(uint8_t*)0x7fff001fee06 = t573;
    *(uint8_t*)0x7fff001fee05 = t574;
    *(uint8_t*)0x7fff001fee04 = t575;
    *(uint8_t*)0x7fff001fee03 = t576;
    *(uint8_t*)0x7fff001fee02 = t577;
    *(uint8_t*)0x7fff001fee01 = t578;
    *(uint64_t*)0x7fff001fee00 = v3993;

    // 0x141c20061: mov qword ptr [rbp - 0xd0], rax
    *(uint64_t*)0x7fff001fed60 = v4006;

    // 0x141c2007d: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t579;
    *(uint8_t*)0x7fff001fedde = t580;
    *(uint8_t*)0x7fff001feddd = t581;
    *(uint8_t*)0x7fff001feddc = t582;
    *(uint8_t*)0x7fff001feddb = t583;
    *(uint8_t*)0x7fff001fedda = t584;
    *(uint8_t*)0x7fff001fedd9 = t585;
    *(uint64_t*)0x7fff001fedd8 = v4023;

    // 0x141c20089: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t586;
    *(uint8_t*)0x7fff001fedbe = t587;
    *(uint8_t*)0x7fff001fedbd = t588;
    *(uint8_t*)0x7fff001fedbc = t589;
    *(uint8_t*)0x7fff001fedbb = t590;
    *(uint8_t*)0x7fff001fedba = t591;
    *(uint8_t*)0x7fff001fedb9 = t592;
    *(uint64_t*)0x7fff001fedb8 = v4036;

    // 0x141c20095: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t593;
    *(uint8_t*)0x7fff001fedee = t594;
    *(uint8_t*)0x7fff001feded = t595;
    *(uint8_t*)0x7fff001fedec = t596;
    *(uint8_t*)0x7fff001fedeb = t597;
    *(uint8_t*)0x7fff001fedea = t598;
    *(uint8_t*)0x7fff001fede9 = t599;
    *(uint64_t*)0x7fff001fede8 = v4049;

    // 0x141c200a1: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t600;
    *(uint8_t*)0x7fff001fed3e = t601;
    *(uint8_t*)0x7fff001fed3d = t602;
    *(uint8_t*)0x7fff001fed3c = t603;
    *(uint8_t*)0x7fff001fed3b = t604;
    *(uint8_t*)0x7fff001fed3a = t605;
    *(uint8_t*)0x7fff001fed39 = t606;
    *(uint64_t*)0x7fff001fed38 = v4062;

    // 0x141c20103: mov qword ptr [rbp - 0x80], rsi
    *(uint64_t*)0x7fff001fedb0 = v4161;

    // 0x141c20111: mov qword ptr [rbp - 0x70], r15
    *(uint64_t*)0x7fff001fedc0 = v2798;

    // 0x141c20136: mov qword ptr [rbp - 0xf0], r14
    *(uint64_t*)0x7fff001fed40 = v2792;

    // 0x141c20158: mov qword ptr [rbp - 0xe0], rax
    *(uint64_t*)0x7fff001fed50 = v4296;

    // 0x141c2016b: mov dword ptr [rax + rcx], edx
    *(uint32_t*)0x7fff001fed20 = 0xa7;

    // 0x141c201a0: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fee28 = v4368;

    // 0x141c201b0: cmp r15, rax
    *(bytes<0>*)<sym> = 0x949a3fd08f4e4faa;

    // 0x141c201ba: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v4404;

    // 0x141c20201: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v4492;

    // 0x141c20251: mov qword ptr [rbp - 0xe8], r12
    *(uint64_t*)0x7fff001fed48 = v2673;

    // 0x141c20262: mov qword ptr [rbp - 0xc8], r9
    *(uint8_t*)0x7fff001fed6f = t607;
    *(uint8_t*)0x7fff001fed6e = t608;
    *(uint8_t*)0x7fff001fed6d = t609;
    *(uint8_t*)0x7fff001fed6c = t610;
    *(uint8_t*)0x7fff001fed6b = t611;
    *(uint8_t*)0x7fff001fed6a = t612;
    *(uint8_t*)0x7fff001fed69 = t613;
    *(uint64_t*)0x7fff001fed68 = v4019;

    // 0x141c2027d: cmp rdx, rdi
    *(bytes<0>*)<sym> = t614;

    // 0x141c20280: adc r12d, r9d
    *(bytes<0>*)<sym> = t615;

    // 0x141c20286: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c202ad: mov qword ptr [rbp - 0xd8], r10
    *(uint8_t*)0x7fff001fed5f = t616;
    *(uint8_t*)0x7fff001fed5e = t617;
    *(uint8_t*)0x7fff001fed5d = t618;
    *(uint8_t*)0x7fff001fed5c = t619;
    *(uint8_t*)0x7fff001fed5b = t620;
    *(uint8_t*)0x7fff001fed5a = t621;
    *(uint8_t*)0x7fff001fed59 = t622;
    *(uint64_t*)0x7fff001fed58 = v4021;

    // 0x141c202da: lea r8d, [rax + r9]
    *(bytes<0>*)<sym> = t623;

    // 0x141c202f9: mov ebx, r9d
    *(bytes<0>*)<sym> = t623;

    // 0x141c202fc: and ebx, edi
    *(bytes<0>*)<sym> = t624;

    // 0x141c202fe: and edx, edi
    *(bytes<0>*)<sym> = t625;

    // 0x141c20300: and r8d, edi
    *(bytes<0>*)<sym> = t625;

    // 0x141c20314: lea r9d, [r15 + rcx]
    *(bytes<0>*)<sym> = t626;

    // 0x141c20318: and ecx, edi
    *(bytes<0>*)<sym> = t627;

    // 0x141c2031d: cmp ebx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c20326: cmp r8d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c20333: and ebx, edi
    *(bytes<0>*)<sym> = t628;

    // 0x141c2033b: and edi, r9d
    *(bytes<0>*)<sym> = t629;

    // 0x141c2035f: cmp ecx, ebx
    *(bytes<0>*)<sym> = t630;

    // 0x141c20369: test r15d, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c20376: or ecx, edx
    *(bytes<0>*)<sym> = t631;

    // 0x141c2037a: cmp edi, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c20386: test esi, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c20397: add r11d, r9d
    *(bytes<0>*)<sym> = t632;

    // 0x141c2039a: add r11d, ecx
    *(bytes<0>*)<sym> = t633;

    // 0x141c203b4: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t634;
    *(uint8_t*)0x7fff001fed7e = t635;
    *(uint8_t*)0x7fff001fed7d = t636;
    *(uint8_t*)0x7fff001fed7c = t637;
    *(uint8_t*)0x7fff001fed7b = t638;
    *(uint8_t*)0x7fff001fed7a = t639;
    *(uint8_t*)0x7fff001fed79 = t640;
    *(uint64_t*)0x7fff001fed78 = v5230;

    // 0x141c203ce: mov qword ptr [rdx + rcx], rax
    *(uint8_t*)0x7fff001fed27 = t641;
    *(uint8_t*)0x7fff001fed26 = t642;
    *(uint8_t*)0x7fff001fed25 = t643;
    *(uint8_t*)0x7fff001fed24 = t644;
    *(uint8_t*)0x7fff001fed23 = t645;
    *(uint8_t*)0x7fff001fed22 = t646;
    *(uint8_t*)0x7fff001fed21 = t647;
    *(uint64_t*)0x7fff001fed20 = v5260;

    // 0x141c20409: mov qword ptr [rbp - 0x50], rsi
    *(uint64_t*)0x7fff001fede0 = v5336;

    // 0x141c204ba: mov qword ptr [rbp - 0xb0], rdx
    *(uint64_t*)0x7fff001fed80 = v5543;

    // 0x141c20517: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v5651;

    // 0x141c2052b: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v5677;

    // 0x141c20570: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = t648;
    *(uint8_t*)0x7fff001fed76 = t649;
    *(uint8_t*)0x7fff001fed75 = t650;
    *(uint8_t*)0x7fff001fed74 = t651;
    *(uint8_t*)0x7fff001fed73 = t652;
    *(uint8_t*)0x7fff001fed72 = t653;
    *(uint8_t*)0x7fff001fed71 = t654;
    *(uint64_t*)0x7fff001fed70 = v5766;

    // 0x141c205b9: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v5848;

    // 0x141c20650: mov qword ptr [rbp - 0xa0], r10
    *(uint64_t*)0x7fff001fed90 = v6011;

    // 0x141c2066b: mov qword ptr [rbp - 0x28], r8
    *(uint64_t*)0x7fff001fee08 = v6059;

    // 0x141c206b8: cmp rbx, rcx
    *(bytes<0>*)<sym> = t655;

    // 0x141c206ee: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fee20 = v6213;

    // 0x141c2071d: mov qword ptr [rbp - 0xa8], rcx
    *(uint64_t*)0x7fff001fed88 = v6289;

    // 0x141c2082f: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v6594;

    // 0x141c208c7: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v6789;

    // 0x141c208e6: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v6835;

    // 0x141c20926: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t656;
    *(uint8_t*)0x7fff001fee06 = t657;
    *(uint8_t*)0x7fff001fee05 = t658;
    *(uint8_t*)0x7fff001fee04 = t659;
    *(uint8_t*)0x7fff001fee03 = t660;
    *(uint8_t*)0x7fff001fee02 = t661;
    *(uint8_t*)0x7fff001fee01 = t662;
    *(uint64_t*)0x7fff001fee00 = v6932;

    // 0x141c2094c: cmp qword ptr [rbp - 0xb0], 0
    *(bytes<0>*)<sym> = v5543;

    // 0x141c2095d: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v6999;

    // 0x141c2096e: mov qword ptr [rbp - 0x48], r13
    *(uint64_t*)0x7fff001fede8 = v6622;

    // 0x141c2099a: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t663;
    *(uint8_t*)0x7fff001fedde = t664;
    *(uint8_t*)0x7fff001feddd = t665;
    *(uint8_t*)0x7fff001feddc = t666;
    *(uint8_t*)0x7fff001feddb = t667;
    *(uint8_t*)0x7fff001fedda = t668;
    *(uint8_t*)0x7fff001fedd9 = t669;
    *(uint64_t*)0x7fff001fedd8 = v7090;

    // 0x141c20a6f: cmp r15, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c20a7a: cmp r15, r11
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c20b1a: cmp r15, r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c20b24: cmp r9, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c20b32: mov qword ptr [rax], r8
    *(uint64_t*)0x7fff001fee40 = v7638;

    // 0x141c20b39: mov qword ptr [rax + 8], r8
    *(uint8_t*)0x7fff001fee4f = t670;
    *(uint8_t*)0x7fff001fee4e = t671;
    *(uint8_t*)0x7fff001fee4d = t672;
    *(uint8_t*)0x7fff001fee4c = t673;
    *(uint8_t*)0x7fff001fee4b = t674;
    *(uint8_t*)0x7fff001fee4a = t675;
    *(uint8_t*)0x7fff001fee49 = t676;
    *(uint64_t*)0x7fff001fee48 = v7651;

    // 0x141c20b41: mov qword ptr [rax + 0x50], r8
    *(uint8_t*)0x7fff001fee97 = t677;
    *(uint8_t*)0x7fff001fee96 = t678;
    *(uint8_t*)0x7fff001fee95 = t679;
    *(uint8_t*)0x7fff001fee94 = t680;
    *(uint8_t*)0x7fff001fee93 = t681;
    *(uint8_t*)0x7fff001fee92 = t682;
    *(uint8_t*)0x7fff001fee91 = t683;
    *(uint64_t*)0x7fff001fee90 = v7664;

    // 0x141c20b45: mov qword ptr [rax + 0xf0], r12
    *(uint64_t*)0x7fff001fef30 = v7291;

    // 0x141c20b4c: mov qword ptr [rax + 0xf8], r11
    *(uint8_t*)0x7fff001fef3f = t684;
    *(uint8_t*)0x7fff001fef3e = t685;
    *(uint8_t*)0x7fff001fef3d = t686;
    *(uint8_t*)0x7fff001fef3c = t687;
    *(uint8_t*)0x7fff001fef3b = t688;
    *(uint8_t*)0x7fff001fef3a = t689;
    *(uint8_t*)0x7fff001fef39 = t690;
    *(uint64_t*)0x7fff001fef38 = v7536;

    // 0x141c20b92: mov qword ptr [r12 + 0x120], rdi
    *(uint8_t*)0x7fff001fef67 = t691;
    *(uint8_t*)0x7fff001fef66 = t692;
    *(uint8_t*)0x7fff001fef65 = t693;
    *(uint8_t*)0x7fff001fef64 = t694;
    *(uint8_t*)0x7fff001fef63 = t695;
    *(uint8_t*)0x7fff001fef62 = t696;
    *(uint8_t*)0x7fff001fef61 = t697;
    *(uint64_t*)0x7fff001fef60 = v7763;

    // 0x141c20bd3: mov qword ptr [r12 + 0x150], rsi
    *(uint8_t*)0x7fff001fef97 = t698;
    *(uint8_t*)0x7fff001fef96 = t699;
    *(uint8_t*)0x7fff001fef95 = t700;
    *(uint8_t*)0x7fff001fef94 = t701;
    *(uint8_t*)0x7fff001fef93 = t702;
    *(uint8_t*)0x7fff001fef92 = t703;
    *(uint8_t*)0x7fff001fef91 = t704;
    *(uint64_t*)0x7fff001fef90 = v7832;

    // 0x141c20c23: mov qword ptr [r12 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = t705;
    *(uint8_t*)0x7fff001fefb6 = t706;
    *(uint8_t*)0x7fff001fefb5 = t707;
    *(uint8_t*)0x7fff001fefb4 = t708;
    *(uint8_t*)0x7fff001fefb3 = t709;
    *(uint8_t*)0x7fff001fefb2 = t710;
    *(uint8_t*)0x7fff001fefb1 = t711;
    *(uint64_t*)0x7fff001fefb0 = v7914;

    // 0x141c20cd3: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v8107;

    // 0x141c20cec: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v8136;

    // 0x140eaf3d3: push rbp
    *(uint8_t*)0x7fff001fee37 = t712;
    *(uint8_t*)0x7fff001fee36 = t713;
    *(uint8_t*)0x7fff001fee35 = t714;
    *(uint8_t*)0x7fff001fee34 = t715;
    *(uint8_t*)0x7fff001fee33 = t716;
    *(uint8_t*)0x7fff001fee32 = t717;
    *(uint8_t*)0x7fff001fee31 = t718;
    *(uint64_t*)0x7fff001fee30 = v8349;

    // 0x140eaf3e5: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x6;
    *(uint8_t*)0x7fff001fed8e = 0xc2;
    *(uint8_t*)0x7fff001fed8d = 0x9e;
    *(uint8_t*)0x7fff001fed8c = 0x17;
    *(uint8_t*)0x7fff001fed8b = 0xa4;
    *(uint8_t*)0x7fff001fed8a = 0xa5;
    *(uint8_t*)0x7fff001fed89 = 0xc;
    *(uint64_t*)0x7fff001fed88 = v8378;

    // 0x140eaf3f1: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t719;
    *(uint8_t*)0x7fff001fedee = t720;
    *(uint8_t*)0x7fff001feded = t721;
    *(uint8_t*)0x7fff001fedec = t722;
    *(uint8_t*)0x7fff001fedeb = t723;
    *(uint8_t*)0x7fff001fedea = t724;
    *(uint8_t*)0x7fff001fede9 = t725;
    *(uint64_t*)0x7fff001fede8 = v8391;

    // 0x140eaf3fa: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t726;
    *(uint8_t*)0x7fff001fedd6 = t727;
    *(uint8_t*)0x7fff001fedd5 = t728;
    *(uint8_t*)0x7fff001fedd4 = t729;
    *(uint8_t*)0x7fff001fedd3 = t730;
    *(uint8_t*)0x7fff001fedd2 = t731;
    *(uint8_t*)0x7fff001fedd1 = t732;
    *(uint64_t*)0x7fff001fedd0 = v8404;

    // 0x140eaf41b: cmp r14, rax
    *(bytes<0>*)<sym> = 0x6a271bbdc087a93e;

    // 0x140eaf434: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v8444;

    // 0x140eaf483: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x7f;
    *(uint8_t*)0x7fff001fed2c = 0xff;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x1f;
    *(uint8_t*)0x7fff001fed29 = 0xee;
    *(uint64_t*)0x7fff001fed28 = v8376;

    // 0x140eaf48e: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x60;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x4;
    *(uint64_t*)0x7fff001fed18 = v8534;

    // 0x140eaf499: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t733;
    *(uint8_t*)0x7fff001fedae = t734;
    *(uint8_t*)0x7fff001fedad = t735;
    *(uint8_t*)0x7fff001fedac = t736;
    *(uint8_t*)0x7fff001fedab = t737;
    *(uint8_t*)0x7fff001fedaa = t738;
    *(uint8_t*)0x7fff001feda9 = t739;
    *(uint64_t*)0x7fff001feda8 = v8547;

    // 0x140eaf4a7: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t740;
    *(uint8_t*)0x7fff001fee06 = t741;
    *(uint8_t*)0x7fff001fee05 = t742;
    *(uint8_t*)0x7fff001fee04 = t743;
    *(uint8_t*)0x7fff001fee03 = t744;
    *(uint8_t*)0x7fff001fee02 = t745;
    *(uint8_t*)0x7fff001fee01 = t746;
    *(uint64_t*)0x7fff001fee00 = v8560;

    // 0x140eaf4b2: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x1;
    *(uint8_t*)0x7fff001fed93 = 0x40;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x3d;
    *(uint64_t*)0x7fff001fed90 = v8573;

    // 0x140eaf4c0: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = t747;
    *(uint8_t*)0x7fff001fecfe = t748;
    *(uint8_t*)0x7fff001fecfd = t749;
    *(uint8_t*)0x7fff001fecfc = t750;
    *(uint8_t*)0x7fff001fecfb = t751;
    *(uint8_t*)0x7fff001fecfa = t752;
    *(uint8_t*)0x7fff001fecf9 = t753;
    *(uint64_t*)0x7fff001fecf8 = v8586;

    // 0x140eaf4ce: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v8599;

    // 0x140eaf4dc: mov qword ptr [rbp - 0x158], r9
    *(uint8_t*)0x7fff001fecdf = t754;
    *(uint8_t*)0x7fff001fecde = t755;
    *(uint8_t*)0x7fff001fecdd = t756;
    *(uint8_t*)0x7fff001fecdc = t757;
    *(uint8_t*)0x7fff001fecdb = t758;
    *(uint8_t*)0x7fff001fecda = t759;
    *(uint8_t*)0x7fff001fecd9 = t760;
    *(uint64_t*)0x7fff001fecd8 = v8612;

    // 0x140eaf4ea: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = t761;
    *(uint8_t*)0x7fff001fecee = t762;
    *(uint8_t*)0x7fff001feced = t763;
    *(uint8_t*)0x7fff001fecec = t764;
    *(uint8_t*)0x7fff001feceb = t765;
    *(uint8_t*)0x7fff001fecea = t766;
    *(uint8_t*)0x7fff001fece9 = t767;
    *(uint64_t*)0x7fff001fece8 = v8625;

    // 0x140eaf4f8: mov qword ptr [rbp - 0x168], r9
    *(uint8_t*)0x7fff001feccf = t768;
    *(uint8_t*)0x7fff001fecce = t769;
    *(uint8_t*)0x7fff001feccd = t770;
    *(uint8_t*)0x7fff001feccc = t771;
    *(uint8_t*)0x7fff001feccb = t772;
    *(uint8_t*)0x7fff001fecca = t773;
    *(uint8_t*)0x7fff001fecc9 = t774;
    *(uint64_t*)0x7fff001fecc8 = v8638;

    // 0x140eaf506: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t775;
    *(uint8_t*)0x7fff001fede6 = t776;
    *(uint8_t*)0x7fff001fede5 = t777;
    *(uint8_t*)0x7fff001fede4 = t778;
    *(uint8_t*)0x7fff001fede3 = t779;
    *(uint8_t*)0x7fff001fede2 = t780;
    *(uint8_t*)0x7fff001fede1 = t781;
    *(uint64_t*)0x7fff001fede0 = v8651;

    // 0x140eaf511: mov qword ptr [rbp - 0x170], r9
    *(uint8_t*)0x7fff001fecc7 = t782;
    *(uint8_t*)0x7fff001fecc6 = t783;
    *(uint8_t*)0x7fff001fecc5 = t784;
    *(uint8_t*)0x7fff001fecc4 = t785;
    *(uint8_t*)0x7fff001fecc3 = t786;
    *(uint8_t*)0x7fff001fecc2 = t787;
    *(uint8_t*)0x7fff001fecc1 = t788;
    *(uint64_t*)0x7fff001fecc0 = v8664;

    // 0x140eaf518: mov qword ptr [rdi + r12], r8
    *(uint8_t*)0x7fff001fecbf = 0x31;
    *(uint8_t*)0x7fff001fecbe = 0xbc;
    *(uint8_t*)0x7fff001fecbd = 0x4e;
    *(uint8_t*)0x7fff001fecbc = 0x3f;
    *(uint64_t*)0x7fff001fecb8 = v8491;

    // 0x140eaf575: mov qword ptr [rbp - 0x160], rdi
    *(uint8_t*)0x7fff001fecd7 = 0x31;
    *(uint8_t*)0x7fff001fecd6 = 0xbc;
    *(uint8_t*)0x7fff001fecd5 = 0x4e;
    *(uint8_t*)0x7fff001fecd4 = 0x3f;
    *(uint8_t*)0x7fff001fecd3 = 0xc2;
    *(uint8_t*)0x7fff001fecd2 = 0xb0;
    *(uint8_t*)0x7fff001fecd1 = 0x2;
    *(uint64_t*)0x7fff001fecd0 = v8757;

    // 0x140eaf595: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = t789;
    *(uint8_t*)0x7fff001fece6 = t790;
    *(uint8_t*)0x7fff001fece5 = t791;
    *(uint8_t*)0x7fff001fece4 = t792;
    *(uint8_t*)0x7fff001fece3 = t793;
    *(uint8_t*)0x7fff001fece2 = t794;
    *(uint8_t*)0x7fff001fece1 = t795;
    *(uint64_t*)0x7fff001fece0 = v8788;

    // 0x140eaf5ff: cmp r14, rsi
    *(bytes<0>*)<sym> = 0xe21ad0cee4e9e1a7;

    // 0x140eaf602: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x140eaf613: cmp r14, rsi
    *(bytes<0>*)<sym> = 0xe21ad0cee4e9e1a8;

    // 0x140eaf63a: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x7f;
    *(uint8_t*)0x7fff001fed9c = 0xff;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x1f;
    *(uint8_t*)0x7fff001fed99 = 0xf0;
    *(uint64_t*)0x7fff001fed98 = v8927;

    // 0x140eaf675: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v9039;

    // 0x140eaf67d: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = 0x31;
    *(uint8_t*)0x7fff001fed06 = 0xbc;
    *(uint8_t*)0x7fff001fed05 = 0x4e;
    *(uint8_t*)0x7fff001fed04 = 0x3f;
    *(uint8_t*)0x7fff001fed03 = 0xc2;
    *(uint8_t*)0x7fff001fed02 = 0xb0;
    *(uint8_t*)0x7fff001fed01 = 0x2;
    *(uint64_t*)0x7fff001fed00 = v9058;

    // 0x140eaf688: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = 0x31;
    *(uint8_t*)0x7fff001fed0e = 0xbc;
    *(uint8_t*)0x7fff001fed0d = 0x4e;
    *(uint8_t*)0x7fff001fed0c = 0x3f;
    *(uint8_t*)0x7fff001fed0b = 0xc2;
    *(uint8_t*)0x7fff001fed0a = 0xb0;
    *(uint8_t*)0x7fff001fed09 = 0x2;
    *(uint64_t*)0x7fff001fed08 = v9071;

    // 0x140eaf693: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v9084;

    // 0x140eaf6fc: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v9213;

    // 0x140eaf72d: mov qword ptr [rbp - 0x28], r8
    *(uint64_t*)0x7fff001fee08 = v8923;

    // 0x140eaf755: mov qword ptr [rbp - 0x40], rdi
    *(uint64_t*)0x7fff001fedf0 = v8869;

    // 0x140eaf7aa: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v9428;

    // 0x140eaf7c8: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x892389564f79a2cc;

    // 0x140eaf7db: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x892389564f79a2cb;

    // 0x140eaf7e4: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v9489;

    // 0x140eaf837: mov qword ptr [rbp - 0xf8], r15
    *(uint8_t*)0x7fff001fed3f = 0x48;
    *(uint8_t*)0x7fff001fed3e = 0xd8;
    *(uint8_t*)0x7fff001fed3d = 0xca;
    *(uint8_t*)0x7fff001fed3c = 0x7a;
    *(uint8_t*)0x7fff001fed3b = 0x82;
    *(uint8_t*)0x7fff001fed3a = 0x88;
    *(uint8_t*)0x7fff001fed39 = 0x62;
    *(uint64_t*)0x7fff001fed38 = v9585;

    // 0x140eaf8fe: mov dword ptr [rbp - 0x64], edx
    *(uint8_t*)0x7fff001fedcf = 0x4b;
    *(uint8_t*)0x7fff001fedce = 0x8;
    *(uint8_t*)0x7fff001fedcd = 0x64;
    *(uint8_t*)0x7fff001fedcc = 0x2e;
    *(uint32_t*)0x7fff001fedcc = 0x4b08642e;

    // 0x140eaf904: mov qword ptr [rbp - 0x120], rdi
    *(uint8_t*)0x7fff001fed17 = t796;
    *(uint8_t*)0x7fff001fed16 = t797;
    *(uint8_t*)0x7fff001fed15 = t798;
    *(uint8_t*)0x7fff001fed14 = t799;
    *(uint8_t*)0x7fff001fed13 = t800;
    *(uint8_t*)0x7fff001fed12 = t801;
    *(uint8_t*)0x7fff001fed11 = t802;
    *(uint64_t*)0x7fff001fed10 = v9828;

    // 0x140eaf95b: cmp r12, rcx
    *(bytes<0>*)<sym> = t803;

    // 0x140eaf98e: and r8d, ebx
    *(bytes<0>*)<sym> = t804;

    // 0x140eaf994: mov qword ptr [rbp - 0x80], r8
    *(uint8_t*)0x7fff001fedb7 = t805;
    *(uint8_t*)0x7fff001fedb6 = t806;
    *(uint8_t*)0x7fff001fedb5 = t807;
    *(uint8_t*)0x7fff001fedb4 = t808;
    *(uint8_t*)0x7fff001fedb3 = t809;
    *(uint8_t*)0x7fff001fedb2 = t810;
    *(uint8_t*)0x7fff001fedb1 = t811;
    *(uint64_t*)0x7fff001fedb0 = v9994;

    // 0x140eafa03: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t812;
    *(uint8_t*)0x7fff001fed4e = t813;
    *(uint8_t*)0x7fff001fed4d = t814;
    *(uint8_t*)0x7fff001fed4c = t815;
    *(uint8_t*)0x7fff001fed4b = t816;
    *(uint8_t*)0x7fff001fed4a = t817;
    *(uint8_t*)0x7fff001fed49 = t818;
    *(uint64_t*)0x7fff001fed48 = v10125;

    // 0x140eafa49: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t819;
    *(uint8_t*)0x7fff001fed56 = t820;
    *(uint8_t*)0x7fff001fed55 = t821;
    *(uint8_t*)0x7fff001fed54 = t822;
    *(uint8_t*)0x7fff001fed53 = t823;
    *(uint8_t*)0x7fff001fed52 = t824;
    *(uint8_t*)0x7fff001fed51 = t825;
    *(uint64_t*)0x7fff001fed50 = v10205;

    // 0x140eafa6a: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t826;
    *(uint8_t*)0x7fff001fed5e = t827;
    *(uint8_t*)0x7fff001fed5d = t828;
    *(uint8_t*)0x7fff001fed5c = t829;
    *(uint8_t*)0x7fff001fed5b = t830;
    *(uint8_t*)0x7fff001fed5a = t831;
    *(uint8_t*)0x7fff001fed59 = t832;
    *(uint64_t*)0x7fff001fed58 = v10245;

    // 0x140eafa7e: mov byte ptr [rbp - 1], cl
    *(uint8_t*)0x7fff001fee2f = 0x30;

    // 0x140eafa8b: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v10288;

    // 0x140eafad7: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v10383;

    // 0x140eafae5: mov qword ptr [rbp - 0x100], r14
    *(uint8_t*)0x7fff001fed37 = t833;
    *(uint8_t*)0x7fff001fed36 = t834;
    *(uint8_t*)0x7fff001fed35 = t835;
    *(uint8_t*)0x7fff001fed34 = t836;
    *(uint8_t*)0x7fff001fed33 = t837;
    *(uint8_t*)0x7fff001fed32 = t838;
    *(uint8_t*)0x7fff001fed31 = t839;
    *(uint64_t*)0x7fff001fed30 = v10412;

    // 0x140eafbd2: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v10688;

    // 0x140eafbef: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v10716;

    // 0x140eafc05: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v10733;

    // 0x140eafc17: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v10748;

    // 0x140eafc54: mov qword ptr [rcx + r9], r10
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v10805;

    // 0x140eafc6f: cmp r8, rcx
    *(bytes<0>*)<sym> = t840;

    // 0x140eafc82: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v10859;

    // 0x140eafd98: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v11193;

    // 0x140eafde4: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xf22ef5eee601c554;

    // 0x140eafe23: mov qword ptr [rbp - 0x40], r11
    *(uint8_t*)0x7fff001fedf7 = 0xb;
    *(uint8_t*)0x7fff001fedf6 = 0xdc;
    *(uint8_t*)0x7fff001fedf5 = 0xd6;
    *(uint8_t*)0x7fff001fedf4 = 0xa4;
    *(uint8_t*)0x7fff001fedf3 = 0x96;
    *(uint8_t*)0x7fff001fedf2 = 0x92;
    *(uint8_t*)0x7fff001fedf1 = 0x34;
    *(uint64_t*)0x7fff001fedf0 = v11365;

    // 0x140eafe54: mov qword ptr [rbp - 0xc8], r12
    *(uint8_t*)0x7fff001fed6f = t841;
    *(uint8_t*)0x7fff001fed6e = t842;
    *(uint8_t*)0x7fff001fed6d = t843;
    *(uint8_t*)0x7fff001fed6c = t844;
    *(uint8_t*)0x7fff001fed6b = t845;
    *(uint8_t*)0x7fff001fed6a = t846;
    *(uint8_t*)0x7fff001fed69 = t847;
    *(uint64_t*)0x7fff001fed68 = v11447;

    // 0x140eafe5b: mov qword ptr [rbp - 0xd0], r13
    *(uint8_t*)0x7fff001fed67 = 0x3d;
    *(uint8_t*)0x7fff001fed66 = 0x8c;
    *(uint8_t*)0x7fff001fed65 = 0x4a;
    *(uint8_t*)0x7fff001fed64 = 0xd9;
    *(uint8_t*)0x7fff001fed63 = 0x69;
    *(uint8_t*)0x7fff001fed62 = 0xb0;
    *(uint8_t*)0x7fff001fed61 = 0x18;
    *(uint64_t*)0x7fff001fed60 = v10269;

    // 0x140eafeaf: mov qword ptr [rbp - 0xc0], r13
    *(uint8_t*)0x7fff001fed77 = t848;
    *(uint8_t*)0x7fff001fed76 = t849;
    *(uint8_t*)0x7fff001fed75 = t850;
    *(uint8_t*)0x7fff001fed74 = t851;
    *(uint8_t*)0x7fff001fed73 = t852;
    *(uint8_t*)0x7fff001fed72 = t853;
    *(uint8_t*)0x7fff001fed71 = t854;
    *(uint64_t*)0x7fff001fed70 = v11552;

    // 0x140eafedc: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v11593;

    // 0x140eafefd: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v11671;

    // 0x140eaff14: mov qword ptr [rbp - 0x38], r9
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v11445;

    // 0x140eaff37: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v11726;

    // 0x140eaff41: mov qword ptr [rbp - 0x58], r14
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x60;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x4;
    *(uint64_t*)0x7fff001fedd8 = v11772;

    // 0x140eaff7c: or eax, r14d
    *(bytes<0>*)<sym> = t855;

    // 0x140eaff7f: lea r9d, [rdi + r14]
    *(bytes<0>*)<sym> = t855;

    // 0x140eaff9d: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t856;
    *(uint8_t*)0x7fff001fee26 = t857;
    *(uint8_t*)0x7fff001fee25 = t858;
    *(uint8_t*)0x7fff001fee24 = t859;
    *(uint8_t*)0x7fff001fee23 = t809;
    *(uint8_t*)0x7fff001fee22 = t810;
    *(uint8_t*)0x7fff001fee21 = t811;
    *(uint64_t*)0x7fff001fee20 = v11914;

    // 0x140eaffa8: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t860;
    *(uint8_t*)0x7fff001fedd6 = t861;
    *(uint8_t*)0x7fff001fedd5 = t862;
    *(uint8_t*)0x7fff001fedd4 = t863;
    *(uint8_t*)0x7fff001fedd3 = t864;
    *(uint8_t*)0x7fff001fedd2 = t865;
    *(uint8_t*)0x7fff001fedd1 = t866;
    *(uint64_t*)0x7fff001fedd0 = v11936;

    // 0x140eaffb8: and esi, edx
    *(bytes<0>*)<sym> = t867;

    // 0x140eaffcb: lea edi, [rax + r14]
    *(bytes<0>*)<sym> = t868;

    // 0x140eaffcf: or eax, r14d
    *(bytes<0>*)<sym> = t868;

    // 0x140eaffd5: cmp ebx, esi
    *(bytes<0>*)<sym> = t869;

    // 0x140eaffdd: cmp r9d, esi
    *(bytes<0>*)<sym> = t869;

    // 0x140eafff8: mov dword ptr [rsi + rcx], r10d
    *(uint8_t*)0x7fff001fecbb = 0x4b;
    *(uint8_t*)0x7fff001fecba = 0x8;
    *(uint8_t*)0x7fff001fecb9 = 0x64;
    *(uint32_t*)0x7fff001fecb8 = 0x4b08642e;

    // 0x140eafffc: add edi, r8d
    *(bytes<0>*)<sym> = t870;

    // 0x140eb0001: and esi, edx
    *(bytes<0>*)<sym> = t871;

    // 0x140eb0003: sub edi, eax
    *(bytes<0>*)<sym> = t872;

    // 0x140eb0005: sub edi, ebx
    *(bytes<0>*)<sym> = t873;

    // 0x140eb0007: and edx, edi
    *(bytes<0>*)<sym> = t874;

    // 0x140eb0018: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v12125;

    // 0x140eb0027: or r10d, edi
    *(bytes<0>*)<sym> = t875;

    // 0x140eb002c: cmp r11d, esi
    *(bytes<0>*)<sym> = t876;

    // 0x140eb0032: add r14d, r8d
    *(bytes<0>*)<sym> = t877;

    // 0x140eb0038: test r14d, 0x1ffffff
    *(bytes<0>*)<sym> = t878;

    // 0x140eb0043: and r11d, r8d
    *(bytes<0>*)<sym> = t879;

    // 0x140eb0046: or r11d, ecx
    *(bytes<0>*)<sym> = t880;

    // 0x140eb004b: cmp edx, esi
    *(bytes<0>*)<sym> = t881;

    // 0x140eb0050: add eax, ebx
    *(bytes<0>*)<sym> = t882;

    // 0x140eb0052: neg eax
    *(bytes<0>*)<sym> = t883;

    // 0x140eb0056: test eax, 0x1ffffff
    *(bytes<0>*)<sym> = t884;

    // 0x140eb005e: and edx, ebx
    *(bytes<0>*)<sym> = t885;

    // 0x140eb0060: or edx, ecx
    *(bytes<0>*)<sym> = t886;

    // 0x140eb0062: add edx, r10d
    *(bytes<0>*)<sym> = t887;

    // 0x140eb0069: add eax, edi
    *(bytes<0>*)<sym> = t875;

    // 0x140eb006b: add eax, r11d
    *(bytes<0>*)<sym> = t888;

    // 0x140eb006e: sub eax, edx
    *(bytes<0>*)<sym> = t889;

    // 0x140eb0110: mov qword ptr [r10], rcx
    *(uint8_t*)0x7fff001fee47 = t890;
    *(uint8_t*)0x7fff001fee46 = t891;
    *(uint8_t*)0x7fff001fee45 = t892;
    *(uint8_t*)0x7fff001fee44 = t893;
    *(uint8_t*)0x7fff001fee43 = t894;
    *(uint8_t*)0x7fff001fee42 = t895;
    *(uint8_t*)0x7fff001fee41 = t896;
    *(uint64_t*)0x7fff001fee40 = v12454;

    // 0x140eb0113: mov qword ptr [r10 + 8], r13
    *(uint8_t*)0x7fff001fee4f = t897;
    *(uint8_t*)0x7fff001fee4e = t898;
    *(uint8_t*)0x7fff001fee4d = t899;
    *(uint8_t*)0x7fff001fee4c = t900;
    *(uint8_t*)0x7fff001fee4b = t901;
    *(uint8_t*)0x7fff001fee4a = t902;
    *(uint8_t*)0x7fff001fee49 = t903;
    *(uint64_t*)0x7fff001fee48 = v11739;

    // 0x140eb011b: mov qword ptr [r10 + 0x30], rbx
    *(uint8_t*)0x7fff001fee77 = t904;
    *(uint8_t*)0x7fff001fee76 = t905;
    *(uint8_t*)0x7fff001fee75 = t906;
    *(uint8_t*)0x7fff001fee74 = t907;
    *(uint8_t*)0x7fff001fee73 = t908;
    *(uint8_t*)0x7fff001fee72 = t909;
    *(uint8_t*)0x7fff001fee71 = t910;
    *(uint64_t*)0x7fff001fee70 = v12480;

    // 0x140eb0123: mov qword ptr [r10 + 0x48], rbx
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v12493;

    // 0x140eb0127: mov qword ptr [r10 + 0x50], r12
    *(uint8_t*)0x7fff001fee97 = t911;
    *(uint8_t*)0x7fff001fee96 = t912;
    *(uint8_t*)0x7fff001fee95 = t913;
    *(uint8_t*)0x7fff001fee94 = t914;
    *(uint8_t*)0x7fff001fee93 = t915;
    *(uint8_t*)0x7fff001fee92 = t916;
    *(uint8_t*)0x7fff001fee91 = t917;
    *(uint64_t*)0x7fff001fee90 = v11860;

    // 0x140eb012b: mov qword ptr [r10 + 0x88], r11
    *(uint8_t*)0x7fff001feecf = t918;
    *(uint8_t*)0x7fff001feece = t919;
    *(uint8_t*)0x7fff001feecd = t920;
    *(uint8_t*)0x7fff001feecc = t921;
    *(uint8_t*)0x7fff001feecb = t922;
    *(uint8_t*)0x7fff001feeca = t923;
    *(uint8_t*)0x7fff001feec9 = t924;
    *(uint64_t*)0x7fff001feec8 = v12396;

    // 0x140eb013e: movzx r8d, bl
    *(bytes<0>*)<sym> = t925;
    *(bytes<0>*)<sym> = t926;

    // 0x140eb0187: mov qword ptr [r12 + 0xa8], r8
    *(uint8_t*)0x7fff001feeef = t927;
    *(uint8_t*)0x7fff001feeee = t928;
    *(uint8_t*)0x7fff001feeed = t929;
    *(uint8_t*)0x7fff001feeec = t930;
    *(uint8_t*)0x7fff001feeeb = t931;
    *(uint8_t*)0x7fff001feeea = t932;
    *(uint8_t*)0x7fff001feee9 = t933;
    *(uint64_t*)0x7fff001feee8 = v12601;

    // 0x140eb01a4: mov qword ptr [r12 + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t934;
    *(uint8_t*)0x7fff001fef2e = t935;
    *(uint8_t*)0x7fff001fef2d = t936;
    *(uint8_t*)0x7fff001fef2c = t937;
    *(uint8_t*)0x7fff001fef2b = t938;
    *(uint8_t*)0x7fff001fef2a = t939;
    *(uint8_t*)0x7fff001fef29 = t940;
    *(uint64_t*)0x7fff001fef28 = v12636;

    // 0x140eb01f3: mov edx, dword ptr [rbp - 0xc0]
    *(bytes<0>*)<sym> = t941;

    // 0x140eb020a: mov qword ptr [r12 + 0xf0], rdi
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v12734;

    // 0x140eb025d: mov qword ptr [r12 + 0xf8], rdi
    *(uint8_t*)0x7fff001fef3f = t942;
    *(uint8_t*)0x7fff001fef3e = t943;
    *(uint8_t*)0x7fff001fef3d = t944;
    *(uint8_t*)0x7fff001fef3c = t945;
    *(uint8_t*)0x7fff001fef3b = t946;
    *(uint8_t*)0x7fff001fef3a = t947;
    *(uint8_t*)0x7fff001fef39 = t948;
    *(uint64_t*)0x7fff001fef38 = v12813;

    // 0x140eb02a8: mov qword ptr [r12 + 0x120], rsi
    *(uint8_t*)0x7fff001fef67 = t949;
    *(uint8_t*)0x7fff001fef66 = t950;
    *(uint8_t*)0x7fff001fef65 = t951;
    *(uint8_t*)0x7fff001fef64 = t952;
    *(uint8_t*)0x7fff001fef63 = t953;
    *(uint8_t*)0x7fff001fef62 = t954;
    *(uint8_t*)0x7fff001fef61 = t955;
    *(uint64_t*)0x7fff001fef60 = v12883;

    // 0x140eb02c8: mov qword ptr [r12 + 0x150], rdx
    *(uint8_t*)0x7fff001fef97 = t956;
    *(uint8_t*)0x7fff001fef96 = t957;
    *(uint8_t*)0x7fff001fef95 = t958;
    *(uint8_t*)0x7fff001fef94 = t959;
    *(uint8_t*)0x7fff001fef93 = t960;
    *(uint8_t*)0x7fff001fef92 = t961;
    *(uint8_t*)0x7fff001fef91 = t962;
    *(uint64_t*)0x7fff001fef90 = v12918;

    // 0x140eb02e5: mov qword ptr [r12 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t963;
    *(uint8_t*)0x7fff001fef9e = t964;
    *(uint8_t*)0x7fff001fef9d = t965;
    *(uint8_t*)0x7fff001fef9c = t966;
    *(uint8_t*)0x7fff001fef9b = t967;
    *(uint8_t*)0x7fff001fef9a = t968;
    *(uint8_t*)0x7fff001fef99 = t969;
    *(uint64_t*)0x7fff001fef98 = v12953;

    // 0x140eb0305: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t970;
    *(uint8_t*)0x7fff001fefb6 = t971;
    *(uint8_t*)0x7fff001fefb5 = t972;
    *(uint8_t*)0x7fff001fefb4 = t973;
    *(uint8_t*)0x7fff001fefb3 = t974;
    *(uint8_t*)0x7fff001fefb2 = t975;
    *(uint8_t*)0x7fff001fefb1 = t976;
    *(uint64_t*)0x7fff001fefb0 = v12988;

    // 0x140eb0396: mov qword ptr [r12 + 0x198], rsi
    *(uint64_t*)0x7fff001fefd8 = v13141;

    // 0x140eb03e0: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t977;
    *(uint8_t*)0x7fff001fefe6 = t978;
    *(uint8_t*)0x7fff001fefe5 = t979;
    *(uint8_t*)0x7fff001fefe4 = t980;
    *(uint8_t*)0x7fff001fefe3 = t981;
    *(uint8_t*)0x7fff001fefe2 = t982;
    *(uint8_t*)0x7fff001fefe1 = t983;
    *(uint64_t*)0x7fff001fefe0 = v13213;

    // 0x140eb0415: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v13266;

    // 0x140496404: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x49;
    *(uint8_t*)0x7fff001fee39 = 0x64;
    *(uint64_t*)0x7fff001fee38 = 0x140496409;

    // 0x140496411: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x49;
    *(uint8_t*)0x7fff001feff9 = 0x64;
    *(uint64_t*)0x7fff001feff8 = 0x140496415;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t984;
    *(uint8_t*)0x7fff001feff6 = t985;
    *(uint8_t*)0x7fff001feff5 = t986;
    *(uint8_t*)0x7fff001feff4 = t987;
    *(uint8_t*)0x7fff001feff3 = t988;
    *(uint8_t*)0x7fff001feff2 = t989;
    *(uint8_t*)0x7fff001feff1 = t990;
    *(uint64_t*)0x7fff001feff0 = v13473;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t991;
    *(uint8_t*)0x7fff001fefee = t992;
    *(uint8_t*)0x7fff001fefed = t993;
    *(uint8_t*)0x7fff001fefec = t994;
    *(uint8_t*)0x7fff001fefeb = t995;
    *(uint8_t*)0x7fff001fefea = t996;
    *(uint8_t*)0x7fff001fefe9 = t997;
    *(uint64_t*)0x7fff001fefe8 = v13481;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t998;
    *(uint8_t*)0x7fff001fefe6 = t999;
    *(uint8_t*)0x7fff001fefe5 = t1000;
    *(uint8_t*)0x7fff001fefe4 = t1001;
    *(uint8_t*)0x7fff001fefe3 = t1002;
    *(uint8_t*)0x7fff001fefe2 = t1003;
    *(uint8_t*)0x7fff001fefe1 = t1004;
    *(uint64_t*)0x7fff001fefe0 = v13513;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t1005;
    *(uint8_t*)0x7fff001fefde = t1006;
    *(uint8_t*)0x7fff001fefdd = t1007;
    *(uint8_t*)0x7fff001fefdc = t1008;
    *(uint8_t*)0x7fff001fefdb = t1009;
    *(uint8_t*)0x7fff001fefda = t1010;
    *(uint8_t*)0x7fff001fefd9 = t1011;
    *(uint64_t*)0x7fff001fefd8 = v13511;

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
    *(uint8_t*)0x0 = t1012;
    *(uint8_t*)0x0 = t1012;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1013;
    *(uint8_t*)0x0 = t1013;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1014;
    *(uint8_t*)0x0 = t1014;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1015;
    *(uint8_t*)0x0 = t1015;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1016;
    *(uint8_t*)0x0 = t1016;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1017;
    *(uint8_t*)0x0 = t1017;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1018;
    *(uint8_t*)0x0 = t1018;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1019;
    *(uint8_t*)0x0 = t1019;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1020;
    *(uint8_t*)0x0 = t1020;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1021;
    *(uint8_t*)0x0 = t1021;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1022;
    *(uint8_t*)0x0 = t1022;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1023;
    *(uint8_t*)0x0 = t1023;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1024;
    *(uint8_t*)0x0 = t1024;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1025;
    *(uint8_t*)0x0 = t1025;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1026;
    *(uint8_t*)0x0 = t1026;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1027;
    *(uint8_t*)0x0 = t1027;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1028;
    *(uint8_t*)0x0 = t1028;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1029;
    *(uint8_t*)0x0 = t1029;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1030;
    *(uint8_t*)0x0 = t1030;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1031;
    *(uint8_t*)0x0 = t1031;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1032;
    *(uint8_t*)0x0 = t1032;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1033;
    *(uint8_t*)0x0 = t1033;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1034;
    *(uint8_t*)0x0 = t1034;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1035;
    *(uint8_t*)0x0 = t1035;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1036;
    *(uint8_t*)0x0 = t1036;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1037;
    *(uint8_t*)0x0 = t1037;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1038;
    *(uint8_t*)0x0 = t1038;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1039;
    *(uint8_t*)0x0 = t1039;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1040;
    *(uint8_t*)0x0 = t1040;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1041;
    *(uint8_t*)0x0 = t1041;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1042;
    *(uint8_t*)0x0 = t1042;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1043;
    *(uint8_t*)0x0 = t1043;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1044;
    *(uint8_t*)0x0 = t1044;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1045;
    *(uint8_t*)0x0 = t1045;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1046;
    *(uint8_t*)0x0 = t1046;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1047;
    *(uint8_t*)0x0 = t1047;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1048;
    *(uint8_t*)0x0 = t1048;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1049;
    *(uint8_t*)0x0 = t1049;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1050;
    *(uint8_t*)0x0 = t1050;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1051;
    *(uint8_t*)0x0 = t1051;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1052;
    *(uint8_t*)0x0 = t1052;
```
