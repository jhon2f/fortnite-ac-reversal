# Devirtualized pseudocode — chain driver_14039fe38

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14039fe38` |
| seed | `0x8eab9d0ff412dc4a` |
| insns_emulated | `3352` |
| expected_insns | `915` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x128e` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 864 |
| raw mem_writes | 5872 |
| stmts after lifting | 2070 |
| constant-only writes before fold | 956 |
| constant-only writes after fold  | 956 |
| byte-stores coalesced | 107 |
| stmts killed by DCE | 470 |
| CSE duplicate RHS avoided | 55 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.32 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x14032bfa8
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x1290
```

## CSE common sub-expressions

```
    t1 = (v2965 ^ v2963)
    t2 = (v2967 * v2963)
    t3 = (v2978 >> 0x3c)
    t4 = (v2987 >> 0x20)
    t5 = (v2989 >> (zext<64>(extract<7:0>(v2980)) & 0x3f))
    t6 = (v2996 ^ v2974)
    t7 = (v2794 ^ v3010)
    t8 = (v3014 * v3010)
    t9 = (v3025 >> 0x3c)
   t10 = (v3034 >> 0x20)
   t11 = (v3036 >> (zext<64>(extract<7:0>(v3027)) & 0x3f))
   t12 = (v3003 * v2963)
   t13 = (v3043 ^ v3021)
   t14 = (v3054 * v3010)
   t15 = (v3050 ^ v3061)
   t16 = (v3076 ^ v3074)
   t17 = (v3089 * v3074)
   t18 = (v3100 >> 0x3c)
   t19 = (v3109 >> 0x20)
   t20 = (v3111 >> (zext<64>(extract<7:0>(v3102)) & 0x3f))
   t21 = (v3125 ^ v3065)
   t22 = (v3118 ^ v3096)
   t23 = (v3145 * v3074)
   t24 = (v3152 ^ v3072)
   t25 = (v3176 ^ v3156)
   t26 = (v3227 | v3178)
   t27 = concat(extract<63:8>(v3072), ((v3234 == 1) ? 0x1 : 0x0))
   t28 = (v3240 ^ v3238)
   t29 = (v3242 * v3238)
   t30 = (v3253 >> 0x3c)
   t31 = (v3262 >> 0x20)
   t32 = (v3264 >> (zext<64>(extract<7:0>(v3255)) & 0x3f))
   t33 = (v3271 ^ v3249)
   t34 = (v3278 * v3238)
   t35 = concat(0x0, (0x1 & ((v3234 == 1) ? 0x1 : 0x0)))
   t36 = (v3285 ^ v3163)
   t37 = (v3305 ^ v3298)
   t38 = concat(0x0, ((v3312 == 1) ? 0x1 : 0x0))
   t39 = zext<?>(v3330)
   t40 = zext<?>(v3333)
   t41 = (v3686 ^ v3684)
   t42 = (v3688 * v3684)
   t43 = (v3699 >> 0x3c)
   t44 = (v3708 >> 0x20)
   t45 = (v3710 >> (zext<64>(extract<7:0>(v3701)) & 0x3f))
   t46 = (v3726 ^ v3724)
   t47 = (v3728 * v3724)
   t48 = (v3739 >> 0x3c)
   t49 = (v3748 >> 0x20)
   t50 = (v3750 >> (zext<64>(extract<7:0>(v3741)) & 0x3f))
   t51 = (v3717 ^ v3695)
   t52 = (v3764 * v3684)
   t53 = (v3757 ^ v3735)
   t54 = (v3775 * v3724)
   t55 = (v3782 ^ v3771)
   t56 = (v3793 ^ v3786)
   t57 = (v3815 ^ v3802)
   t58 = (v3817 * v3802)
   t59 = (v3828 >> 0x3c)
   t60 = (v3837 >> 0x20)
   t61 = (v3839 >> (zext<64>(extract<7:0>(v3830)) & 0x3f))
   t62 = (v3846 ^ v3824)
   t63 = (v3853 * v3802)
   t64 = (v3860 ^ v3771)
   t65 = (v3882 ^ v3864)
   t66 = (v3682 ^ v3891)
   t67 = (v3893 * v3891)
   t68 = (v3904 >> 0x3c)
   t69 = (v3913 >> 0x20)
   t70 = (v3915 >> (zext<64>(extract<7:0>(v3906)) & 0x3f))
   t71 = (v3884 | v3795)
   t72 = (v3922 ^ v3900)
   t73 = (v3936 * v3891)
   t74 = (v3943 ^ v3771)
   t75 = (v3954 ^ v3947)
   t76 = (v3956 | v3929)
   t77 = concat(0x0, ((v3979 == 1) ? 0x1 : 0x0))
   t78 = (v4049 | v3334)
   t79 = (v4090 * v4083)
   t80 = (v4107 + v4092)
   t81 = (v4128 * v4083)
   t82 = (v4134 + v4130)
   t83 = (v4609 * 0x600000000400)
   t84 = (v4641 * v2057)
   t85 = (v4526 & v4667)
   t86 = (v4685 >> 0x27)
   t87 = (v4683 >> 0x26)
   t88 = zext<?>(v4788)
   t89 = (v4528 & v4667)
   t90 = (v4820 << 0x27)
   t91 = (v4828 | v4805)
   t92 = (v4835 + v4874)
   t93 = (v4931 & v4905)
   t94 = (v4940 >> 0x1a)
   t95 = (v4953 & v4905)
   t96 = (v4981 >> 0x34)
   t97 = (v5092 & v5165)
   t98 = (v5183 >> 0x29)
   t99 = (v5073 >> 0x28)
  t100 = zext<?>(v5286)
  t101 = (v5094 & v5165)
  t102 = (v5318 << 0x29)
  t103 = (v5326 | v5303)
  t104 = (v4874 + v5333)
  t105 = (v5351 - v5359)
  t106 = (v5359 + v4853)
  t107 = (v5381 + v5373)
  t108 = (v5403 ^ v5399)
  t109 = (v5405 * v5399)
  t110 = (v5416 >> 0x3c)
  t111 = (v5425 >> 0x20)
  t112 = (v5427 >> (zext<64>(extract<7:0>(v5418)) & 0x3f))
  t113 = (v5443 ^ v5441)
  t114 = (v5447 * v5441)
  t115 = (v5458 >> 0x3c)
  t116 = (v5467 >> 0x20)
  t117 = (v5469 >> (zext<64>(extract<7:0>(v5460)) & 0x3f))
  t118 = (v5434 ^ v5412)
  t119 = (v5483 * v5399)
  t120 = (v5476 ^ v5454)
  t121 = (v5494 * v5441)
  t122 = (v5507 ^ v5505)
  t123 = (v5509 * v5505)
  t124 = (v5520 >> 0x3c)
  t125 = (v5529 >> 0x20)
  t126 = (v5531 >> (zext<64>(extract<7:0>(v5522)) & 0x3f))
  t127 = (v5538 ^ v5516)
  t128 = (v5545 * v5505)
  t129 = (v5552 ^ v5490)
  t130 = (v5565 ^ v5563)
  t131 = (v5567 * v5563)
  t132 = (v5578 >> 0x3c)
  t133 = (v5587 >> 0x20)
  t134 = (v5589 >> (zext<64>(extract<7:0>(v5580)) & 0x3f))
  t135 = (v5603 ^ v5556)
  t136 = (v5596 ^ v5574)
  t137 = (v5612 * v5563)
  t138 = (v5619 ^ v5490)
  t139 = (v5630 ^ v5623)
  t140 = (v5501 ^ v5490)
  t141 = (v5657 + v5639)
  t142 = (v5632 | v5605)
  t143 = concat(0x0, ((v5679 == 1) ? 0x1 : 0x0))
  t144 = (v5685 ^ v5683)
  t145 = (v5689 * v5683)
  t146 = (v5700 >> 0x3c)
  t147 = (v5709 >> 0x20)
  t148 = (v5711 >> (zext<64>(extract<7:0>(v5702)) & 0x3f))
  t149 = (v5718 ^ v5696)
  t150 = (v5725 * v5683)
  t151 = (v5732 ^ v5490)
  t152 = concat(0x0, ((v5758 == 1) ? 0x1 : 0x0))
  t153 = (v5687 ^ v5854)
  t154 = (v5856 * v5854)
  t155 = (v5867 >> 0x3c)
  t156 = (v5876 >> 0x20)
  t157 = (v5878 >> (zext<64>(extract<7:0>(v5869)) & 0x3f))
  t158 = zext<?>(v5907)
  t159 = (v5885 ^ v5863)
  t160 = (v5915 * v5854)
  t161 = (v5922 ^ v3072)
  t162 = (v5659 * v5908)
  t163 = (v5952 - v5946)
  t164 = (v5962 + v5946)
  t165 = (v5933 - v5966)
  t166 = (v5982 + v5974)
  t167 = (v5984 * v3334)
  t168 = (v5992 + v5966)
  t169 = (v6062 - v5996)
  t170 = (v6076 - v5996)
  t171 = (v6096 ^ v6094)
  t172 = (v6098 * v6094)
  t173 = (v6109 >> 0x3c)
  t174 = (v6118 >> 0x20)
  t175 = (v6120 >> (zext<64>(extract<7:0>(v6111)) & 0x3f))
  t176 = (v6134 + v6086)
  t177 = (v6127 ^ v6105)
  t178 = (v6144 * v6094)
  t179 = (v6151 ^ v3771)
  t180 = (v6178 - v5996)
  t181 = (v6204 - v6170)
  t182 = (v6226 + v6218)
  t183 = (v6170 + v5762)
  t184 = (v6252 + v6244)
  t185 = (v6336 * v6315)
  t186 = (v6361 - v6338)
  t187 = (v6377 + v6369)
  t188 = (v6387 | v3209)
  t189 = (v6379 * v6389)
  t190 = (v6338 + v6396)
  t191 = (v6315 - v6400)
  t192 = (v6427 - v6338)
  t193 = (v6435 - v6396)
  t194 = (v6472 + v6464)
  t195 = (v6530 - v6532)
  t196 = (v6542 | v6323)
  t197 = (v6534 * v6544)
  t198 = (v6551 + v6532)
  t199 = (v6574 - v6567)
  t200 = (v6584 + v6576)
  t201 = (v6594 | v3178)
  t202 = concat(extract<63:8>(v6576), 0x0)
  t203 = (v6596 | v3127)
  t204 = concat(extract<63:8>(v6660), ((v6621 == 0) ? 0x1 : 0x0))
  t205 = concat(extract<63:8>(v6660), (((v6621 == 0) ? 0x1 : 0x0) & 0x10))
  t206 = zext<?>(v6699)
  t207 = (v6702 * v6586)
  t208 = (v6715 + v6709)
  t209 = (v6767 & v6765)
  t210 = (v6755 & v6765)
  t211 = (v6744 >> 0x26)
  t212 = zext<?>(v6799)
  t213 = zext<?>(v6815)
  t214 = zext<?>(v6839)
  t215 = (v6840 << 0x26)
  t216 = (v6862 - v6855)
  t217 = (v6864 * v6544)
  t218 = (v6872 + v6855)
  t219 = -(v6904)
  t220 = (v6895 * v6906)
  t221 = (v6918 - v6904)
  t222 = (v6904 + v6914)
  t223 = (v6920 - v6914)
  t224 = (v6906 - v6914)
  t225 = (v7016 * v6544)
  t226 = (v7049 + v7047)
  t227 = (v7059 - v7051)
  t228 = (v7061 * v7071)
  t229 = (v7073 + v7069)
  t230 = (v7096 - v7077)
  t231 = (v7110 + v7077)
  t232 = (v7139 - v7141)
  t233 = (v6055 - v7155)
  t234 = (v7171 + v7163)
  t235 = (v6155 - v7155)
  t236 = (v7201 + v7193)
  t237 = (v7155 + v7047)
  t238 = (v7233 + v7225)
  t239 = (v7262 * v7264)
  t240 = (v7270 * v7264)
  t241 = (v7276 + v7272)
  t242 = (v7272 - v7286)
  t243 = (v7298 + v7290)
  t244 = (v7300 * v7071)
  t245 = (v7290 - v7308)
  t246 = (v7312 + v7320)
  t247 = (v7336 + v7328)
  t248 = (v7350 + v7320)
  t249 = (v7266 + v2792)
  t250 = (v7370 + v7286)
  t251 = (v7378 + v7308)
  t252 = (v7418 + v7410)
  t253 = (v7420 + v6268)
  t254 = extract<63:56>(v2048)
  t255 = extract<55:48>(v2048)
  t256 = extract<47:40>(v2048)
  t257 = extract<39:32>(v2048)
  t258 = extract<31:24>(v2048)
  t259 = extract<23:16>(v2048)
  t260 = extract<15:8>(v2048)
  t261 = extract<63:56>(v2050)
  t262 = extract<55:48>(v2050)
  t263 = extract<47:40>(v2050)
  t264 = extract<39:32>(v2050)
  t265 = extract<31:24>(v2050)
  t266 = extract<23:16>(v2050)
  t267 = extract<15:8>(v2050)
  t268 = extract<63:56>(v2054)
  t269 = extract<55:48>(v2054)
  t270 = extract<47:40>(v2054)
  t271 = extract<39:32>(v2054)
  t272 = extract<31:24>(v2054)
  t273 = extract<23:16>(v2054)
  t274 = extract<15:8>(v2054)
  t275 = extract<63:56>(v2058)
  t276 = extract<55:48>(v2058)
  t277 = extract<47:40>(v2058)
  t278 = extract<39:32>(v2058)
  t279 = extract<31:24>(v2058)
  t280 = extract<23:16>(v2058)
  t281 = extract<15:8>(v2058)
  t282 = extract<63:56>(v2056)
  t283 = extract<55:48>(v2056)
  t284 = extract<47:40>(v2056)
  t285 = extract<39:32>(v2056)
  t286 = extract<31:24>(v2056)
  t287 = extract<23:16>(v2056)
  t288 = extract<15:8>(v2056)
  t289 = extract<63:56>(v2051)
  t290 = extract<55:48>(v2051)
  t291 = extract<47:40>(v2051)
  t292 = extract<39:32>(v2051)
  t293 = extract<31:24>(v2051)
  t294 = extract<23:16>(v2051)
  t295 = extract<15:8>(v2051)
  t296 = extract<63:56>(v2053)
  t297 = extract<55:48>(v2053)
  t298 = extract<47:40>(v2053)
  t299 = extract<39:32>(v2053)
  t300 = extract<31:24>(v2053)
  t301 = extract<23:16>(v2053)
  t302 = extract<15:8>(v2053)
  t303 = extract<63:56>(v2055)
  t304 = extract<55:48>(v2055)
  t305 = extract<47:40>(v2055)
  t306 = extract<39:32>(v2055)
  t307 = extract<31:24>(v2055)
  t308 = extract<23:16>(v2055)
  t309 = extract<15:8>(v2055)
  t310 = extract<63:56>(v2057)
  t311 = extract<55:48>(v2057)
  t312 = extract<47:40>(v2057)
  t313 = extract<39:32>(v2057)
  t314 = extract<31:24>(v2057)
  t315 = extract<23:16>(v2057)
  t316 = extract<15:8>(v2057)
  t317 = extract<63:56>(v2403)
  t318 = extract<55:48>(v2403)
  t319 = extract<47:40>(v2403)
  t320 = extract<39:32>(v2403)
  t321 = extract<31:24>(v2403)
  t322 = extract<23:16>(v2403)
  t323 = extract<15:8>(v2403)
  t324 = extract<63:56>(v2059)
  t325 = extract<55:48>(v2059)
  t326 = extract<47:40>(v2059)
  t327 = extract<39:32>(v2059)
  t328 = extract<31:24>(v2059)
  t329 = extract<23:16>(v2059)
  t330 = extract<15:8>(v2059)
  t331 = extract<63:56>(v2049)
  t332 = extract<55:48>(v2049)
  t333 = extract<47:40>(v2049)
  t334 = extract<39:32>(v2049)
  t335 = extract<31:24>(v2049)
  t336 = extract<23:16>(v2049)
  t337 = extract<15:8>(v2049)
  t338 = extract<63:56>(v3012)
  t339 = extract<55:48>(v3012)
  t340 = extract<47:40>(v3012)
  t341 = extract<39:32>(v3012)
  t342 = extract<31:24>(v3012)
  t343 = extract<23:16>(v3012)
  t344 = extract<15:8>(v3012)
  t345 = extract<63:56>(v3127)
  t346 = extract<55:48>(v3127)
  t347 = extract<47:40>(v3127)
  t348 = extract<39:32>(v3127)
  t349 = extract<31:24>(v3127)
  t350 = extract<23:16>(v3127)
  t351 = extract<15:8>(v3127)
  t352 = extract<63:56>(v3072)
  t353 = extract<55:48>(v3072)
  t354 = extract<47:40>(v3072)
  t355 = extract<39:32>(v3072)
  t356 = extract<31:24>(v3072)
  t357 = extract<23:16>(v3072)
  t358 = extract<15:8>(v3072)
  t359 = extract<63:56>(v3178)
  t360 = extract<55:48>(v3178)
  t361 = extract<47:40>(v3178)
  t362 = extract<39:32>(v3178)
  t363 = extract<31:24>(v3178)
  t364 = extract<23:16>(v3178)
  t365 = extract<15:8>(v3178)
  t366 = extract<63:56>(v3307)
  t367 = extract<55:48>(v3307)
  t368 = extract<47:40>(v3307)
  t369 = extract<39:32>(v3307)
  t370 = extract<31:24>(v3307)
  t371 = extract<23:16>(v3307)
  t372 = extract<15:8>(v3307)
  t373 = (0x1 & ((v3234 == 1) ? 0x1 : 0x0))
  t374 = zext<?>(v3329)
  t375 = (extract<31:0>(v3327) & v3330)
  t376 = extract<63:56>(v3334)
  t377 = extract<55:48>(v3334)
  t378 = extract<47:40>(v3334)
  t379 = extract<39:32>(v3334)
  t380 = extract<31:24>(v3333)
  t381 = extract<23:16>(v3333)
  t382 = extract<15:8>(v3333)
  t383 = extract<63:56>(v3682)
  t384 = extract<55:48>(v3682)
  t385 = extract<47:40>(v3682)
  t386 = extract<39:32>(v3682)
  t387 = extract<31:24>(v3682)
  t388 = extract<23:16>(v3682)
  t389 = extract<15:8>(v3682)
  t390 = extract<63:56>(v3771)
  t391 = extract<55:48>(v3771)
  t392 = extract<47:40>(v3771)
  t393 = extract<39:32>(v3771)
  t394 = extract<31:24>(v3771)
  t395 = extract<23:16>(v3771)
  t396 = extract<15:8>(v3771)
  t397 = extract<63:56>(v4083)
  t398 = extract<55:48>(v4083)
  t399 = extract<47:40>(v4083)
  t400 = extract<39:32>(v4083)
  t401 = extract<31:24>(v4083)
  t402 = extract<23:16>(v4083)
  t403 = extract<15:8>(v4083)
  t404 = extract<63:56>(v4109)
  t405 = extract<55:48>(v4109)
  t406 = extract<47:40>(v4109)
  t407 = extract<39:32>(v4109)
  t408 = extract<31:24>(v4109)
  t409 = extract<23:16>(v4109)
  t410 = extract<15:8>(v4109)
  t411 = extract<63:56>(v4136)
  t412 = extract<55:48>(v4136)
  t413 = extract<47:40>(v4136)
  t414 = extract<39:32>(v4136)
  t415 = extract<31:24>(v4136)
  t416 = extract<23:16>(v4136)
  t417 = extract<15:8>(v4136)
  t418 = extract<63:56>(v4494)
  t419 = extract<55:48>(v4494)
  t420 = extract<47:40>(v4494)
  t421 = extract<39:32>(v4494)
  t422 = extract<31:24>(v4494)
  t423 = extract<23:16>(v4494)
  t424 = extract<15:8>(v4494)
  t425 = extract<63:56>(v4611)
  t426 = extract<55:48>(v4611)
  t427 = extract<47:40>(v4611)
  t428 = extract<39:32>(v4611)
  t429 = extract<31:24>(v4611)
  t430 = extract<23:16>(v4611)
  t431 = extract<15:8>(v4611)
  t432 = extract<63:56>(v4643)
  t433 = extract<55:48>(v4643)
  t434 = extract<47:40>(v4643)
  t435 = extract<39:32>(v4643)
  t436 = extract<31:24>(v4643)
  t437 = extract<23:16>(v4643)
  t438 = extract<15:8>(v4643)
  t439 = (extract<31:0>(v4687) + zext<?>(v4782))
  t440 = extract<63:56>(v4835)
  t441 = extract<55:48>(v4835)
  t442 = extract<47:40>(v4835)
  t443 = extract<39:32>(v4835)
  t444 = extract<31:24>(v4835)
  t445 = extract<23:16>(v4835)
  t446 = extract<15:8>(v4835)
  t447 = extract<63:56>(v4890)
  t448 = extract<55:48>(v4890)
  t449 = extract<47:40>(v4890)
  t450 = extract<39:32>(v4890)
  t451 = extract<31:24>(v4890)
  t452 = extract<23:16>(v4890)
  t453 = extract<15:8>(v4890)
  t454 = extract<63:56>(v4929)
  t455 = extract<55:48>(v4929)
  t456 = extract<47:40>(v4929)
  t457 = extract<39:32>(v4929)
  t458 = extract<31:24>(v4929)
  t459 = extract<23:16>(v4929)
  t460 = extract<15:8>(v4929)
  t461 = (extract<31:0>(v5185) + zext<?>(v5280))
  t462 = extract<63:56>(v5333)
  t463 = extract<55:48>(v5333)
  t464 = extract<47:40>(v5333)
  t465 = extract<39:32>(v5333)
  t466 = extract<31:24>(v5333)
  t467 = extract<23:16>(v5333)
  t468 = extract<15:8>(v5333)
  t469 = extract<63:56>(v5639)
  t470 = extract<55:48>(v5639)
  t471 = extract<47:40>(v5639)
  t472 = extract<39:32>(v5639)
  t473 = extract<31:24>(v5639)
  t474 = extract<23:16>(v5639)
  t475 = extract<15:8>(v5639)
  t476 = (v5736 - v5743)
  t477 = extract<63:56>(v5777)
  t478 = extract<55:48>(v5777)
  t479 = extract<47:40>(v5777)
  t480 = extract<39:32>(v5777)
  t481 = extract<31:24>(v5777)
  t482 = extract<23:16>(v5777)
  t483 = extract<15:8>(v5777)
  t484 = extract<63:56>(v5790)
  t485 = extract<55:48>(v5790)
  t486 = extract<47:40>(v5790)
  t487 = extract<39:32>(v5790)
  t488 = extract<31:24>(v5790)
  t489 = extract<23:16>(v5790)
  t490 = extract<15:8>(v5790)
  t491 = extract<63:56>(v5803)
  t492 = extract<55:48>(v5803)
  t493 = extract<47:40>(v5803)
  t494 = extract<39:32>(v5803)
  t495 = extract<31:24>(v5803)
  t496 = extract<23:16>(v5803)
  t497 = extract<15:8>(v5803)
  t498 = extract<63:56>(v5816)
  t499 = extract<55:48>(v5816)
  t500 = extract<47:40>(v5816)
  t501 = extract<39:32>(v5816)
  t502 = extract<31:24>(v5816)
  t503 = extract<23:16>(v5816)
  t504 = extract<15:8>(v5816)
  t505 = extract<63:56>(v5391)
  t506 = extract<55:48>(v5391)
  t507 = extract<47:40>(v5391)
  t508 = extract<39:32>(v5391)
  t509 = extract<31:24>(v5391)
  t510 = extract<23:16>(v5391)
  t511 = extract<15:8>(v5391)
  t512 = (extract<31:0>(v5852) & extract<31:0>(v5681))
  t513 = extract<63:56>(v5926)
  t514 = extract<55:48>(v5926)
  t515 = extract<47:40>(v5926)
  t516 = extract<39:32>(v5926)
  t517 = extract<31:24>(v5926)
  t518 = extract<23:16>(v5926)
  t519 = extract<15:8>(v5926)
  t520 = extract<63:56>(v6268)
  t521 = extract<55:48>(v6268)
  t522 = extract<47:40>(v6268)
  t523 = extract<39:32>(v6268)
  t524 = extract<31:24>(v6268)
  t525 = extract<23:16>(v6268)
  t526 = extract<15:8>(v6268)
  t527 = extract<63:56>(v5950)
  t528 = extract<55:48>(v5950)
  t529 = extract<47:40>(v5950)
  t530 = extract<39:32>(v5950)
  t531 = extract<31:24>(v5907)
  t532 = extract<23:16>(v5907)
  t533 = extract<15:8>(v5907)
  t534 = extract<63:56>(v6625)
  t535 = extract<55:48>(v6625)
  t536 = extract<47:40>(v6625)
  t537 = extract<39:32>(v6625)
  t538 = extract<31:24>(v6625)
  t539 = extract<23:16>(v6625)
  t540 = extract<15:8>(v6625)
  t541 = extract<63:56>(v6522)
  t542 = extract<55:48>(v6522)
  t543 = extract<47:40>(v6522)
  t544 = extract<39:32>(v6522)
  t545 = extract<31:24>(v6522)
  t546 = extract<23:16>(v6522)
  t547 = extract<15:8>(v6522)
  t548 = extract<63:56>(v6563)
  t549 = extract<55:48>(v6563)
  t550 = extract<47:40>(v6563)
  t551 = extract<39:32>(v6563)
  t552 = extract<31:24>(v6563)
  t553 = extract<23:16>(v6563)
  t554 = extract<15:8>(v6563)
  t555 = extract<63:56>(v6660)
  t556 = extract<55:48>(v6660)
  t557 = extract<47:40>(v6660)
  t558 = extract<39:32>(v6660)
  t559 = extract<31:24>(v6660)
  t560 = extract<23:16>(v6660)
  t561 = extract<15:8>(v6660)
  t562 = (((v6621 == 0) ? 0x1 : 0x0) & 0x10)
  t563 = zext<?>(v6698)
  t564 = extract<63:56>(v6723)
  t565 = extract<55:48>(v6723)
  t566 = extract<47:40>(v6723)
  t567 = extract<39:32>(v6723)
  t568 = extract<31:24>(v6723)
  t569 = extract<23:16>(v6723)
  t570 = extract<15:8>(v6723)
  t571 = extract<31:0>(v6783)
  t572 = (v6776 - v6769)
  t573 = (extract<31:0>(v6783) + zext<?>(v6809))
  t574 = (v6815 - (v6799 + zext<?>(v6833)))
  t575 = extract<63:56>(v6876)
  t576 = extract<55:48>(v6876)
  t577 = extract<47:40>(v6876)
  t578 = extract<39:32>(v6876)
  t579 = extract<31:24>(v6876)
  t580 = extract<23:16>(v6876)
  t581 = extract<15:8>(v6876)
  t582 = extract<63:56>(v6980)
  t583 = extract<55:48>(v6980)
  t584 = extract<47:40>(v6980)
  t585 = extract<39:32>(v6980)
  t586 = extract<31:24>(v6980)
  t587 = extract<23:16>(v6980)
  t588 = extract<15:8>(v6980)
  t589 = extract<63:56>(v6999)
  t590 = extract<55:48>(v6999)
  t591 = extract<47:40>(v6999)
  t592 = extract<39:32>(v6999)
  t593 = extract<31:24>(v6999)
  t594 = extract<23:16>(v6999)
  t595 = extract<15:8>(v6999)
  t596 = extract<63:56>(v7028)
  t597 = extract<55:48>(v7028)
  t598 = extract<47:40>(v7028)
  t599 = extract<39:32>(v7028)
  t600 = extract<31:24>(v7028)
  t601 = extract<23:16>(v7028)
  t602 = extract<15:8>(v7028)
  t603 = extract<63:56>(v7120)
  t604 = extract<55:48>(v7120)
  t605 = extract<47:40>(v7120)
  t606 = extract<39:32>(v7120)
  t607 = extract<31:24>(v7120)
  t608 = extract<23:16>(v7120)
  t609 = extract<15:8>(v7120)
  t610 = extract<63:56>(v7243)
  t611 = extract<55:48>(v7243)
  t612 = extract<47:40>(v7243)
  t613 = extract<39:32>(v7243)
  t614 = extract<31:24>(v7243)
  t615 = extract<23:16>(v7243)
  t616 = extract<15:8>(v7243)
  t617 = extract<7:0>(v7496)
  t618 = (0x2 * extract<7:0>(v7496))
  t619 = (0x3 * extract<7:0>(v7496))
  t620 = (0x4 * extract<7:0>(v7496))
  t621 = (0x5 * extract<7:0>(v7496))
  t622 = (0x6 * extract<7:0>(v7496))
  t623 = (0x7 * extract<7:0>(v7496))
  t624 = (0x8 * extract<7:0>(v7496))
  t625 = (0x9 * extract<7:0>(v7496))
  t626 = (0xa * extract<7:0>(v7496))
  t627 = (0xb * extract<7:0>(v7496))
  t628 = (0xc * extract<7:0>(v7496))
  t629 = (0xd * extract<7:0>(v7496))
  t630 = (0xe * extract<7:0>(v7496))
  t631 = (0xf * extract<7:0>(v7496))
  t632 = (0x10 * extract<7:0>(v7496))
  t633 = (0x11 * extract<7:0>(v7496))
  t634 = (0x12 * extract<7:0>(v7496))
  t635 = (0x13 * extract<7:0>(v7496))
  t636 = (0x14 * extract<7:0>(v7496))
  t637 = (0x15 * extract<7:0>(v7496))
  t638 = (0x16 * extract<7:0>(v7496))
  t639 = (0x17 * extract<7:0>(v7496))
  t640 = (0x18 * extract<7:0>(v7496))
  t641 = (0x19 * extract<7:0>(v7496))
  t642 = (0x1a * extract<7:0>(v7496))
  t643 = (0x1b * extract<7:0>(v7496))
  t644 = (0x1c * extract<7:0>(v7496))
  t645 = (0x1d * extract<7:0>(v7496))
  t646 = (0x1e * extract<7:0>(v7496))
  t647 = (0x1f * extract<7:0>(v7496))
  t648 = (0x20 * extract<7:0>(v7496))
  t649 = (0x21 * extract<7:0>(v7496))
  t650 = (0x22 * extract<7:0>(v7496))
  t651 = (0x23 * extract<7:0>(v7496))
  t652 = (0x24 * extract<7:0>(v7496))
  t653 = (0x25 * extract<7:0>(v7496))
  t654 = (0x26 * extract<7:0>(v7496))
  t655 = (0x27 * extract<7:0>(v7496))
  t656 = (0x28 * extract<7:0>(v7496))
  t657 = (0x29 * extract<7:0>(v7496))
  t658 = (0x2a * extract<7:0>(v7496))
  t659 = (0x2b * extract<7:0>(v7496))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141261987: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14288134f: mov rbp, rsp
    rbp = v2770;

    // 0x142881359: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x142881361: mov r11, qword ptr [r12 + 0x158]
    r11 = v2059;

    // 0x142881369: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x1428813af: mov rcx, rsi
    rcx = v2853;

    // 0x1428813c2: imul rdi, rax
    rdi = v2873;

    // 0x1428813c6: mov r13, rax
    r13 = v2838;

    // 0x142881406: mov r10, r11
    r10 = v2794;

    // 0x142881409: xor r10, r9
    r10 = t1;

    // 0x14288140c: imul r10, r9
    r10 = t2;

    // 0x142881410: mov rcx, r10
    rcx = v2974;

    // 0x142881413: shr rcx, 0x3c
    rcx = t3;

    // 0x142881417: mov r8, r10
    r8 = v2974;

    // 0x14288141a: shr r8, 0x20
    r8 = t4;

    // 0x14288141e: shr r8, cl
    r8 = t5;

    // 0x142881421: xor r8, r10
    r8 = t6;

    // 0x14288142e: mov rdx, r11
    rdx = v2794;

    // 0x142881431: xor r11, r10
    r11 = t7;

    // 0x142881434: imul r11, r10
    r11 = t8;

    // 0x142881438: mov rcx, r11
    rcx = v3021;

    // 0x14288143b: shr rcx, 0x3c
    rcx = t9;

    // 0x14288143f: mov rax, r11
    rax = v3021;

    // 0x142881442: shr rax, 0x20
    rax = t10;

    // 0x142881446: shr rax, cl
    rax = t11;

    // 0x142881449: imul r8, r9
    r8 = t12;

    // 0x14288144d: xor rax, r11
    rax = t13;

    // 0x142881450: imul rax, r10
    rax = t14;

    // 0x142881454: xor r8, rax
    r8 = t15;

    // 0x142881457: mov rbx, rax
    rbx = v3061;

    // 0x142881464: mov r10, rdx
    r10 = v3012;

    // 0x14288146e: xor r10, r9
    r10 = t16;

    // 0x142881471: imul r10, r9
    r10 = t17;

    // 0x142881475: mov rcx, r10
    rcx = v3096;

    // 0x142881478: shr rcx, 0x3c
    rcx = t18;

    // 0x14288147c: mov r11, r10
    r11 = v3096;

    // 0x14288147f: shr r11, 0x20
    r11 = t19;

    // 0x142881483: shr r11, cl
    r11 = t20;

    // 0x142881490: xor rax, r8
    rax = t21;

    // 0x14288149a: xor r11, r10
    r11 = t22;

    // 0x14288149d: imul r11, r9
    r11 = t23;

    // 0x1428814a1: xor r11, rbx
    r11 = t24;

    // 0x1428814a4: mov r14, rbx
    r14 = v3072;

    // 0x1428814b5: xor r8, r11
    r8 = t25;

    // 0x1428814cd: mov rcx, rax
    rcx = v3127;

    // 0x1428814d0: or rcx, r8
    rcx = t26;

    // 0x1428814d3: sete bl
    rbx = t27;

    // 0x1428814e0: mov r9, rdx
    r9 = v3012;

    // 0x1428814e3: xor r9, r8
    r9 = t28;

    // 0x1428814e6: imul r9, r8
    r9 = t29;

    // 0x1428814ea: mov rcx, r9
    rcx = v3249;

    // 0x1428814ed: shr rcx, 0x3c
    rcx = t30;

    // 0x1428814f1: mov r10, r9
    r10 = v3249;

    // 0x1428814f4: shr r10, 0x20
    r10 = t31;

    // 0x1428814f8: shr r10, cl
    r10 = t32;

    // 0x1428814fb: xor r10, r9
    r10 = t33;

    // 0x1428814fe: imul r10, r8
    r10 = t34;

    // 0x142881505: and cl, bl
    rcx = t35;

    // 0x142881507: xor r10, r14
    r10 = t36;

    // 0x142881514: xor rax, r10
    rax = t37;

    // 0x142881523: sete al
    rax = t38;

    // 0x142881526: movzx ecx, cl
    rcx = t39;

    // 0x142881529: and eax, ecx
    rax = t40;

    // 0x14288152f: mov rax, r12
    rax = v2673;

    // 0x142881536: mov r12, qword ptr [r12 + 0xf0]
    r12 = v2406;

    // 0x142881548: mov r10, r12
    r10 = v3365;

    // 0x14288154b: xor r10, r9
    r10 = v3367;

    // 0x142881552: mov rcx, r10
    rcx = v3378;

    // 0x142881559: mov r8, r10
    r8 = v3378;

    // 0x14288156d: mov rbx, r12
    rbx = v3365;

    // 0x142881570: xor rbx, r11
    rbx = v3407;

    // 0x142881577: mov rcx, rbx
    rcx = v3418;

    // 0x14288157e: mov r14, rbx
    r14 = v3418;

    // 0x1428815b0: mov r10, r12
    r10 = v3365;

    // 0x1428815b3: xor r10, r8
    r10 = v3485;

    // 0x1428815ba: mov rcx, r10
    rcx = v3496;

    // 0x1428815c1: mov r11, r10
    r11 = v3496;

    // 0x1428815ff: mov r10, r12
    r10 = v3365;

    // 0x142881602: xor r10, r9
    r10 = v3581;

    // 0x142881609: mov rcx, r10
    rcx = v3592;

    // 0x142881610: mov r11, r10
    r11 = v3592;

    // 0x142881645: mov r13, r9
    r13 = v3662;

    // 0x14288164f: mov rdx, qword ptr [rax + 0x88]
    rdx = v2058;

    // 0x142881660: mov r9, rdx
    r9 = v3682;

    // 0x142881663: xor r9, r8
    r9 = t41;

    // 0x142881666: imul r9, r8
    r9 = t42;

    // 0x14288166a: mov rcx, r9
    rcx = v3695;

    // 0x14288166d: shr rcx, 0x3c
    rcx = t43;

    // 0x142881671: mov rax, r9
    rax = v3695;

    // 0x142881674: shr rax, 0x20
    rax = t44;

    // 0x142881678: shr rax, cl
    rax = t45;

    // 0x142881685: mov r11, rdx
    r11 = v3682;

    // 0x142881688: xor r11, r10
    r11 = t46;

    // 0x14288168b: imul r11, r10
    r11 = t47;

    // 0x14288168f: mov rcx, r11
    rcx = v3735;

    // 0x142881692: shr rcx, 0x3c
    rcx = t48;

    // 0x142881696: mov r14, r11
    r14 = v3735;

    // 0x142881699: shr r14, 0x20
    r14 = t49;

    // 0x14288169d: shr r14, cl
    r14 = t50;

    // 0x1428816a0: xor rax, r9
    rax = t51;

    // 0x1428816a3: imul rax, r8
    rax = t52;

    // 0x1428816a7: xor r14, r11
    r14 = t53;

    // 0x1428816aa: imul r14, r10
    r14 = t54;

    // 0x1428816ae: xor r14, rax
    r14 = t55;

    // 0x1428816bb: xor r8, r14
    r8 = t56;

    // 0x1428816cf: mov r10, rdx
    r10 = v3682;

    // 0x1428816d2: xor r10, r9
    r10 = t57;

    // 0x1428816d5: imul r10, r9
    r10 = t58;

    // 0x1428816d9: mov rcx, r10
    rcx = v3824;

    // 0x1428816dc: shr rcx, 0x3c
    rcx = t59;

    // 0x1428816e0: mov r11, r10
    r11 = v3824;

    // 0x1428816e3: shr r11, 0x20
    r11 = t60;

    // 0x1428816e7: shr r11, cl
    r11 = t61;

    // 0x1428816ea: xor r11, r10
    r11 = t62;

    // 0x1428816ed: imul r11, r9
    r11 = t63;

    // 0x1428816f1: xor r11, rax
    r11 = t64;

    // 0x142881705: xor r9, r11
    r9 = t65;

    // 0x142881712: xor rdx, r10
    rdx = t66;

    // 0x142881715: imul rdx, r10
    rdx = t67;

    // 0x142881719: mov rcx, rdx
    rcx = v3900;

    // 0x14288171c: shr rcx, 0x3c
    rcx = t68;

    // 0x142881720: mov r14, rdx
    r14 = v3900;

    // 0x142881723: shr r14, 0x20
    r14 = t69;

    // 0x142881727: shr r14, cl
    r14 = t70;

    // 0x14288172a: or r9, r8
    r9 = t71;

    // 0x14288172d: xor r14, rdx
    r14 = t72;

    // 0x142881730: imul r14, r10
    r14 = t73;

    // 0x142881734: xor r14, rax
    r14 = t74;

    // 0x142881741: xor rcx, r14
    rcx = t75;

    // 0x142881744: mov rax, qword ptr [rbp - 0x10]
    rax = v2950;

    // 0x14288174e: or rcx, r9
    rcx = t76;

    // 0x142881756: sete cl
    rcx = t77;

    // 0x14288175b: mov r10, rax
    r10 = v3963;

    // 0x14288177b: or r9, rax
    r9 = v4018;

    // 0x142881785: or r9, qword ptr [rbp - 0x38]
    r9 = v3209;

    // 0x142881789: mov r8, r13
    r8 = v3669;

    // 0x14288178c: or r8, rcx
    r8 = v3985;

    // 0x142881796: or r9, qword ptr [rbp - 0x30]
    r9 = t78;

    // 0x14288179a: or r9, r8
    r9 = v4076;

    // 0x1428817a7: imul rcx, r9
    rcx = t79;

    // 0x1428817bc: add r8, rcx
    r8 = t80;

    // 0x1428817d0: imul rcx, r9
    rcx = t81;

    // 0x1428817de: add rax, rcx
    rax = t82;

    // 0x142881805: mov rax, qword ptr [rbp - 0x20]
    rax = v2885;

    // 0x142881809: imul rcx, rax
    rcx = v4174;

    // 0x142881849: imul rdx, rax
    rdx = v4254;

    // 0x14288185a: mov rax, rdx
    rax = v4266;

    // 0x14288185d: mov r8, qword ptr [rbp - 0x78]
    r8 = v2673;

    // 0x142881861: mov rcx, qword ptr [r8 + 0xa8]
    rcx = v2315;

    // 0x14288186b: mov rdx, rsi
    rdx = v4290;

    // 0x14288188f: sub rdx, rsi
    rdx = v4323;

    // 0x1428818a2: add rax, rsi
    rax = v4349;

    // 0x1428818a9: add rax, rdi
    rax = v4357;

    // 0x1428818b8: mov r13, r12
    r13 = v3365;

    // 0x1428818bb: mov rdx, r12
    rdx = v3365;

    // 0x1428818c1: mov r11, r12
    r11 = v3365;

    // 0x1428818dd: mov rcx, rdx
    rcx = v4432;

    // 0x1428818eb: mov rbx, r10
    rbx = v4445;

    // 0x1428818f2: add rbx, rax
    rbx = v4417;

    // 0x1428818f5: mov r15, r8
    r15 = v4286;

    // 0x1428818f8: mov r12, rbx
    r12 = v4458;

    // 0x1428818fb: add rbx, rcx
    rbx = v4438;

    // 0x14288190e: mov rax, qword ptr [r8 + 0xf8]
    rax = v2053;

    // 0x142881919: mov r14, rbx
    r14 = v4470;

    // 0x14288191c: lea rdi, [rbx + rax]
    rdi = v4494;

    // 0x142881923: add rbx, rbx
    rbx = v4511;

    // 0x142881926: mov r9, rdi
    r9 = v4509;

    // 0x142881929: sub rdi, rbx
    rdi = v4509;

    // 0x142881945: mov r11, r13
    r11 = v4390;

    // 0x142881957: mov rax, qword ptr [rbp - 0x98]
    rax = v4109;

    // 0x14288195e: imul rax, qword ptr [r8 + 0x48]
    rax = t83;

    // 0x142881971: mov rax, qword ptr [rbp - 0x88]
    rax = v4136;

    // 0x142881978: imul rax, qword ptr [r8 + 0x120]
    rax = t84;

    // 0x1428819a5: and r9, rdx
    r9 = t85;

    // 0x1428819a8: mov r11, qword ptr [rbp - 0x18]
    r11 = v4494;

    // 0x1428819ac: mov rcx, r11
    rcx = v4683;

    // 0x1428819af: shr rcx, 0x27
    rcx = t86;

    // 0x1428819b3: mov rax, rsi
    rax = v4487;

    // 0x1428819d5: shr r11, 0x26
    r11 = t87;

    // 0x1428819e3: adc eax, ecx
    rax = t88;

    // 0x1428819e5: add eax, r10d
    rax = t88;

    // 0x1428819e8: and rdi, rdx
    rdi = t89;

    // 0x1428819ee: sbb eax, esi
    rax = t88;

    // 0x1428819f0: shl rax, 0x27
    rax = t90;

    // 0x1428819f4: or rax, rdi
    rax = t91;

    // 0x142881a10: add rax, r12
    rax = t92;

    // 0x142881a13: imul rax, qword ptr [rbp - 0x20]
    rax = v4882;

    // 0x142881a21: mov rcx, r13
    rcx = v4390;

    // 0x142881a28: mov rbx, r13
    rbx = v4390;

    // 0x142881a2e: mov rsi, qword ptr [r15 + 0x50]
    rsi = v2054;

    // 0x142881a32: mov r13, rsi
    r13 = v4929;

    // 0x142881a35: and r13, rax
    r13 = t93;

    // 0x142881a38: mov r9, rsi
    r9 = v4929;

    // 0x142881a3f: shr r9, 0x1a
    r9 = t94;

    // 0x142881a43: and r9, rax
    r9 = t95;

    // 0x142881a4d: mov rax, rsi
    rax = v4929;

    // 0x142881a50: shr rax, 0x34
    rax = t96;

    // 0x142881a57: mov r10, rbx
    r10 = v4922;

    // 0x142881a62: mov rdi, r10
    rdi = v5000;

    // 0x142881a69: mov r8, rcx
    r8 = v4974;

    // 0x142881a70: mov rdx, r8
    rdx = v5015;

    // 0x142881a77: add rdx, rbx
    rdx = v4996;

    // 0x142881a7a: mov rsi, rdx
    rsi = v5028;

    // 0x142881a7d: add rdx, rdi
    rdx = v5006;

    // 0x142881a94: mov rdi, qword ptr [rbp - 0x18]
    rdi = v4494;

    // 0x142881a98: lea r11, [rdx + rdi]
    r11 = v5073;

    // 0x142881a9f: add rdx, rdx
    rdx = v5077;

    // 0x142881aa2: mov r14, r11
    r14 = v5075;

    // 0x142881aa5: sub r11, rdx
    r11 = v5075;

    // 0x142881aac: mov rdx, qword ptr [rbp - 0x80]
    rdx = v4390;

    // 0x142881ad4: mov r10, qword ptr [rbp - 0x40]
    r10 = v5038;

    // 0x142881adb: and r14, rax
    r14 = t97;

    // 0x142881ade: mov rcx, rdi
    rcx = v5073;

    // 0x142881ae1: shr rcx, 0x29
    rcx = t98;

    // 0x142881ae5: mov r9, r15
    r9 = v5055;

    // 0x142881b06: shr rdi, 0x28
    rdi = t99;

    // 0x142881b13: adc r9d, ecx
    r9 = t100;

    // 0x142881b16: add r9d, esi
    r9 = t100;

    // 0x142881b19: and r11, rax
    r11 = t101;

    // 0x142881b1f: sbb r9d, r15d
    r9 = t100;

    // 0x142881b22: shl r9, 0x29
    r9 = t102;

    // 0x142881b26: or r9, r11
    r9 = t103;

    // 0x142881b2d: add r12, r9
    r12 = t104;

    // 0x142881b30: mov rax, qword ptr [rbp - 0x48]
    rax = v4890;

    // 0x142881b34: sub r12, rax
    r12 = t105;

    // 0x142881b3c: add rax, qword ptr [rbp - 0x50]
    rax = t106;

    // 0x142881b4a: add rdx, rax
    rdx = t107;

    // 0x142881b4d: add rdx, r12
    rdx = v5383;

    // 0x142881b5a: mov r9, qword ptr [rbp - 0xb8]
    r9 = v3012;

    // 0x142881b61: mov rdi, r9
    rdi = v5401;

    // 0x142881b64: xor rdi, rsi
    rdi = t108;

    // 0x142881b67: imul rdi, rsi
    rdi = t109;

    // 0x142881b6b: mov rcx, rdi
    rcx = v5412;

    // 0x142881b6e: shr rcx, 0x3c
    rcx = t110;

    // 0x142881b72: mov rax, rdi
    rax = v5412;

    // 0x142881b75: shr rax, 0x20
    rax = t111;

    // 0x142881b79: shr rax, cl
    rax = t112;

    // 0x142881b86: mov r11, r9
    r11 = v5401;

    // 0x142881b89: mov r10, r9
    r10 = v5401;

    // 0x142881b8c: xor r11, r8
    r11 = t113;

    // 0x142881b8f: imul r11, r8
    r11 = t114;

    // 0x142881b93: mov rcx, r11
    rcx = v5454;

    // 0x142881b96: shr rcx, 0x3c
    rcx = t115;

    // 0x142881b9a: mov r9, r11
    r9 = v5454;

    // 0x142881b9d: shr r9, 0x20
    r9 = t116;

    // 0x142881ba1: shr r9, cl
    r9 = t117;

    // 0x142881ba4: xor rax, rdi
    rax = t118;

    // 0x142881ba7: imul rax, rsi
    rax = t119;

    // 0x142881bab: xor r9, r11
    r9 = t120;

    // 0x142881bae: imul r9, r8
    r9 = t121;

    // 0x142881bbc: mov r8, r10
    r8 = v5445;

    // 0x142881bbf: xor r8, rdi
    r8 = t122;

    // 0x142881bc2: imul r8, rdi
    r8 = t123;

    // 0x142881bc6: mov rcx, r8
    rcx = v5516;

    // 0x142881bc9: shr rcx, 0x3c
    rcx = t124;

    // 0x142881bcd: mov rsi, r8
    rsi = v5516;

    // 0x142881bd0: shr rsi, 0x20
    rsi = t125;

    // 0x142881bd4: shr rsi, cl
    rsi = t126;

    // 0x142881bd7: xor rsi, r8
    rsi = t127;

    // 0x142881bda: imul rsi, rdi
    rsi = t128;

    // 0x142881bde: xor rsi, rax
    rsi = t129;

    // 0x142881beb: mov r8, r10
    r8 = v5445;

    // 0x142881bee: xor r8, rdi
    r8 = t130;

    // 0x142881bf1: imul r8, rdi
    r8 = t131;

    // 0x142881bf5: mov rcx, r8
    rcx = v5574;

    // 0x142881bf8: shr rcx, 0x3c
    rcx = t132;

    // 0x142881bfc: mov r11, r8
    r11 = v5574;

    // 0x142881bff: shr r11, 0x20
    r11 = t133;

    // 0x142881c03: shr r11, cl
    r11 = t134;

    // 0x142881c10: xor rcx, rsi
    rcx = t135;

    // 0x142881c13: xor r11, r8
    r11 = t136;

    // 0x142881c16: imul r11, rdi
    r11 = t137;

    // 0x142881c1a: xor r11, rax
    r11 = t138;

    // 0x142881c27: xor r8, r11
    r8 = t139;

    // 0x142881c2a: xor r9, rax
    r9 = t140;

    // 0x142881c3b: add rdi, r9
    rdi = t141;

    // 0x142881c40: or r8, rcx
    r8 = t142;

    // 0x142881c43: sete sil
    rsi = t143;

    // 0x142881c51: mov r11, r10
    r11 = v5445;

    // 0x142881c54: mov r13, r10
    r13 = v5445;

    // 0x142881c57: xor r11, r8
    r11 = t144;

    // 0x142881c5a: imul r11, r8
    r11 = t145;

    // 0x142881c5e: mov rcx, r11
    rcx = v5696;

    // 0x142881c61: shr rcx, 0x3c
    rcx = t146;

    // 0x142881c65: mov rbx, r11
    rbx = v5696;

    // 0x142881c68: shr rbx, 0x20
    rbx = t147;

    // 0x142881c6c: shr rbx, cl
    rbx = t148;

    // 0x142881c6f: xor rbx, r11
    rbx = t149;

    // 0x142881c72: imul rbx, r8
    rbx = t150;

    // 0x142881c76: xor rbx, rax
    rbx = t151;

    // 0x142881c89: mov rax, qword ptr [rbp - 0x78]
    rax = v2673;

    // 0x142881c8d: mov r11, qword ptr [rax]
    r11 = v2710;

    // 0x142881c97: mov r8, qword ptr [rax + 8]
    r8 = v2048;

    // 0x142881c9b: mov rcx, qword ptr [rax + 0x30]
    rcx = v2050;

    // 0x142881ca6: mov rcx, qword ptr [rax + 0xe8]
    rcx = v2051;

    // 0x142881cb1: mov rcx, qword ptr [rax + 0x150]
    rcx = v2403;

    // 0x142881cbf: mov rcx, qword ptr [rax + 0x170]
    rcx = v2049;

    // 0x142881cd4: mov rax, qword ptr [rbp - 0x70]
    rax = v2895;

    // 0x142881ce6: mov rax, qword ptr [rbp - 0x58]
    rax = v4196;

    // 0x142881cf2: sete r10b
    r10 = t152;

    // 0x142881d00: xor r13, r14
    r13 = t153;

    // 0x142881d03: imul r13, r14
    r13 = t154;

    // 0x142881d07: mov rcx, r13
    rcx = v5863;

    // 0x142881d0a: shr rcx, 0x3c
    rcx = t155;

    // 0x142881d0e: mov rbx, r13
    rbx = v5863;

    // 0x142881d11: shr rbx, 0x20
    rbx = t156;

    // 0x142881d15: shr rbx, cl
    rbx = t157;

    // 0x142881d22: mov rax, qword ptr [rbp - 0xe8]
    rax = v4369;

    // 0x142881d2d: and r10d, esi
    r10 = t158;

    // 0x142881d30: xor rbx, r13
    rbx = t159;

    // 0x142881d33: imul rbx, r14
    rbx = t160;

    // 0x142881d37: xor rbx, qword ptr [rbp - 0x68]
    rbx = t161;

    // 0x142881d3b: mov rdx, rbx
    rdx = v5926;

    // 0x142881d42: imul rdi, r10
    rdi = t162;

    // 0x142881d46: mov r15, r10
    r15 = v5908;

    // 0x142881d53: sub rcx, rdi
    rcx = t163;

    // 0x142881d56: imul rcx, qword ptr [rbp - 0x38]
    rcx = v5954;

    // 0x142881d5b: add rcx, rdi
    rcx = t164;

    // 0x142881d5e: sub rdx, rcx
    rdx = t165;

    // 0x142881d6b: add r13, rdx
    r13 = t166;

    // 0x142881d6e: imul r13, qword ptr [rbp - 0x30]
    r13 = t167;

    // 0x142881d73: add r13, rcx
    r13 = t168;

    // 0x142881d80: mov rsi, qword ptr [rbp - 0x80]
    rsi = v4390;

    // 0x142881d84: xor rsi, rdx
    rsi = v6004;

    // 0x142881d8b: mov rcx, rsi
    rcx = v6015;

    // 0x142881d92: mov r10, rsi
    r10 = v6015;

    // 0x142881db4: sub rsi, r13
    rsi = t169;

    // 0x142881dbf: mov r14, r10
    r14 = v6055;

    // 0x142881dc2: sub r14, r13
    r14 = t170;

    // 0x142881dc5: sub r14, rsi
    r14 = v6078;

    // 0x142881dd2: mov rax, qword ptr [rbp - 0xf0]
    rax = v3682;

    // 0x142881dd9: xor rax, rdi
    rax = t171;

    // 0x142881ddc: imul rax, rdi
    rax = t172;

    // 0x142881de0: mov rcx, rax
    rcx = v6105;

    // 0x142881de3: shr rcx, 0x3c
    rcx = t173;

    // 0x142881de7: mov rdx, rax
    rdx = v6105;

    // 0x142881dea: shr rdx, 0x20
    rdx = t174;

    // 0x142881dee: shr rdx, cl
    rdx = t175;

    // 0x142881dfb: add rcx, r14
    rcx = t176;

    // 0x142881dfe: xor rdx, rax
    rdx = t177;

    // 0x142881e01: imul rdx, rdi
    rdx = t178;

    // 0x142881e05: xor rdx, qword ptr [rbp - 0xf8]
    rdx = t179;

    // 0x142881e0c: mov r12, qword ptr [rbp - 0xb0]
    r12 = v3662;

    // 0x142881e1b: add rdi, r13
    rdi = v5996;

    // 0x142881e1e: mov r14, rdx
    r14 = v6155;

    // 0x142881e21: sub r14, r13
    r14 = t180;

    // 0x142881e24: sub r14, rsi
    r14 = v6180;

    // 0x142881e27: sub r14, rcx
    r14 = v6188;

    // 0x142881e34: sub rcx, rdi
    rcx = t181;

    // 0x142881e3f: sub r14, rcx
    r14 = v6196;

    // 0x142881e4c: add rsi, r14
    rsi = t182;

    // 0x142881e4f: add rdi, r11
    rdi = t183;

    // 0x142881e52: add rdi, rcx
    rdi = v6236;

    // 0x142881e5f: add rax, rdi
    rax = t184;

    // 0x142881e62: mov rbx, qword ptr [rbp - 0xc0]
    rbx = v3985;

    // 0x142881e6d: add rax, rsi
    rax = v6254;

    // 0x142881e74: mov r13, qword ptr [rbp - 0xa8]
    r13 = v2796;

    // 0x142881e84: mov rsi, r9
    rsi = v5833;

    // 0x142881e8a: sub r8, rsi
    r8 = v5775;

    // 0x142881e8d: mov r11, r15
    r11 = v5950;

    // 0x142881e94: mov rcx, r15
    rcx = v5950;

    // 0x142881e97: imul rcx, r8
    rcx = t185;

    // 0x142881ea8: mov r14, qword ptr [rbp - 0x28]
    r14 = v2792;

    // 0x142881eac: sub r14, rsi
    r14 = v6351;

    // 0x142881eb2: sub rdi, rcx
    rdi = t186;

    // 0x142881ebf: add rax, rdi
    rax = t187;

    // 0x142881ec2: mov rdi, qword ptr [rbp - 0x30]
    rdi = v3334;

    // 0x142881ec6: or rdi, qword ptr [rbp - 0x38]
    rdi = t188;

    // 0x142881eca: imul rax, rdi
    rax = t189;

    // 0x142881ece: lea rdi, [rcx + rax]
    rdi = t190;

    // 0x142881ed2: add rsi, rdi
    rsi = v6400;

    // 0x142881ed5: sub r8, rdi
    r8 = t191;

    // 0x142881ee8: sub rdi, rcx
    rdi = t192;

    // 0x142881eeb: sub rdi, rax
    rdi = t193;

    // 0x142881eee: or r12, qword ptr [rbp - 0xa0]
    r12 = v4005;

    // 0x142881ef5: mov rax, r8
    rax = v6410;

    // 0x142881efc: sub rdi, rax
    rdi = v6443;

    // 0x142881f09: add r14, rdi
    r14 = t194;

    // 0x142881f0c: add rsi, rax
    rsi = v6402;

    // 0x142881f0f: sub r8, rax
    r8 = v6410;

    // 0x142881f1a: add rsi, r14
    rsi = v6482;

    // 0x142881f1d: sub r8, r14
    r8 = v6490;

    // 0x142881f24: add r8, rsi
    r8 = v6502;

    // 0x142881f27: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v5777;

    // 0x142881f2e: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v5803;

    // 0x142881f35: sub rcx, rsi
    rcx = t195;

    // 0x142881f38: mov r15, qword ptr [rbp - 0x108]
    r15 = v4083;

    // 0x142881f3f: or r15, r11
    r15 = t196;

    // 0x142881f42: imul rcx, r15
    rcx = t197;

    // 0x142881f46: add rcx, rsi
    rcx = t198;

    // 0x142881f49: mov rbx, rcx
    rbx = v6555;

    // 0x142881f59: mov rcx, qword ptr [rbp - 0x20]
    rcx = v4929;

    // 0x142881f5d: sub rcx, rsi
    rcx = t199;

    // 0x142881f6a: add r14, rcx
    r14 = t200;

    // 0x142881f6d: mov r11, qword ptr [rbp - 0x118]
    r11 = v3307;

    // 0x142881f74: or r11, qword ptr [rbp - 0x120]
    r11 = t201;

    // 0x142881f7e: mov cl, byte ptr [rbp - 1]
    rcx = t202;

    // 0x142881f84: mov rdi, r13
    rdi = v6607;

    // 0x142881f87: or r11, qword ptr [rbp - 0x128]
    r11 = t203;

    // 0x142881f8e: mov r13, qword ptr [rbp - 0x78]
    r13 = v2673;

    // 0x142881f92: mov rax, qword ptr [rbp - 0x10]
    rax = v6268;

    // 0x142881fa2: mov rax, qword ptr [rbp - 0x98]
    rax = v4611;

    // 0x142881fad: setne al
    rax = t204;

    // 0x142881fb0: or al, cl
    rax = t204;

    // 0x142881fb2: and al, dil
    rax = t205;

    // 0x142881fb5: mov rcx, qword ptr [rbp - 0x110]
    rcx = v4031;

    // 0x142881fbc: or rcx, qword ptr [rbp - 0xc8]
    rcx = v4058;

    // 0x142881fc3: movzx eax, al
    rax = t206;

    // 0x142881fc6: or rcx, rax
    rcx = v6700;

    // 0x142881fc9: imul rcx, r14
    rcx = t207;

    // 0x142881fda: add rdi, rcx
    rdi = t208;

    // 0x142881fe1: mov rsi, r9
    rsi = v5833;

    // 0x142881fe4: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v3012;

    // 0x142881feb: or rsi, rcx
    rsi = v6744;

    // 0x142881fee: lea rdi, [r9 + rcx]
    rdi = v6744;

    // 0x142881ff2: mov r8, rdi
    r8 = v6753;

    // 0x142882002: mov r11, rcx
    r11 = v6744;

    // 0x142882005: and r11, rsi
    r11 = t209;

    // 0x142882008: and r8, rsi
    r8 = t210;

    // 0x14288200b: shr rcx, 0x26
    rcx = t211;

    // 0x142882016: or r14d, ecx
    r14 = t212;

    // 0x14288201c: adc r9d, ecx
    r9 = t213;

    // 0x142882025: sbb r9d, r14d
    r9 = t214;

    // 0x142882028: shl r9, 0x26
    r9 = t215;

    // 0x14288202c: or r9, rdi
    r9 = v6848;

    // 0x14288202f: mov rcx, qword ptr [rbp - 0x48]
    rcx = v5790;

    // 0x142882033: sub rcx, r9
    rcx = t216;

    // 0x142882036: imul rcx, r15
    rcx = t217;

    // 0x14288203a: add rcx, r9
    rcx = t218;

    // 0x142882044: or rax, r12
    rax = v6700;

    // 0x142882047: mov rcx, qword ptr [rbp - 0x80]
    rcx = v4390;

    // 0x14288204b: mov rsi, qword ptr [rbp - 0x60]
    rsi = v4835;

    // 0x14288204f: sub rcx, rsi
    rcx = t219;

    // 0x142882052: imul rax, rcx
    rax = t220;

    // 0x142882056: mov rdi, qword ptr [rbp - 0x40]
    rdi = v5333;

    // 0x14288205a: sub rdi, rsi
    rdi = t221;

    // 0x14288205d: add rsi, rax
    rsi = t222;

    // 0x142882060: sub rdi, rax
    rdi = t223;

    // 0x142882063: sub rcx, rax
    rcx = t224;

    // 0x142882066: mov r11, qword ptr [rbp - 0x90]
    r11 = v4018;

    // 0x142882071: add rsi, rdi
    rsi = v6928;

    // 0x142882074: sub rcx, rdi
    rcx = v6944;

    // 0x142882077: mov r8, qword ptr [rbp - 0xc0]
    r8 = v3985;

    // 0x142882082: add rcx, rsi
    rcx = v6958;

    // 0x14288208c: mov rax, qword ptr [rbp - 0x88]
    rax = v4643;

    // 0x14288209a: mov rax, qword ptr [rbp - 0x50]
    rax = v5816;

    // 0x14288209e: mov rcx, qword ptr [rbp - 0x70]
    rcx = v5839;

    // 0x1428820a2: sub rax, rcx
    rax = v7012;

    // 0x1428820a5: imul rax, r15
    rax = t225;

    // 0x1428820a9: add rax, rcx
    rax = v7024;

    // 0x1428820b3: mov rbx, qword ptr [rbp - 0xd0]
    rbx = v5762;

    // 0x1428820ba: mov rcx, qword ptr [rbp - 0x18]
    rcx = v5639;

    // 0x1428820be: add rcx, rbx
    rcx = t226;

    // 0x1428820cb: sub rax, rcx
    rax = t227;

    // 0x1428820ce: mov rsi, rcx
    rsi = v7051;

    // 0x1428820d1: mov rcx, qword ptr [rbp - 0x30]
    rcx = v3334;

    // 0x1428820d5: imul rax, rcx
    rax = t228;

    // 0x1428820d9: add rax, rsi
    rax = t229;

    // 0x1428820dc: mov r9, qword ptr [rbp - 0xa0]
    r9 = v4005;

    // 0x1428820e3: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v4058;

    // 0x1428820ea: or rdi, r9
    rdi = v7085;

    // 0x1428820f7: sub rsi, rax
    rsi = t230;

    // 0x142882108: add rdi, rax
    rdi = t231;

    // 0x14288210b: add rdi, rsi
    rdi = v7112;

    // 0x14288211f: mov rsi, qword ptr [rbp - 0x68]
    rsi = v5926;

    // 0x142882123: sub rax, rsi
    rax = t232;

    // 0x14288212a: add rax, rsi
    rax = v7141;

    // 0x14288212d: sub r10, rax
    r10 = t233;

    // 0x14288213a: add rsi, r10
    rsi = t234;

    // 0x142882145: sub rdx, rax
    rdx = t235;

    // 0x142882148: sub rdx, rsi
    rdx = v7185;

    // 0x142882155: add rdi, rdx
    rdi = t236;

    // 0x142882158: add rax, rbx
    rax = t237;

    // 0x14288215f: mov r10, r8
    r10 = v6974;

    // 0x142882162: add rax, rsi
    rax = v7211;

    // 0x14288216f: add rdx, rax
    rdx = t238;

    // 0x142882172: add rdx, rdi
    rdx = v7235;

    // 0x142882186: mov rsi, qword ptr [rbp - 0x58]
    rsi = v5950;

    // 0x14288218a: imul rax, rsi
    rax = t239;

    // 0x142882198: imul rdx, rsi
    rdx = t240;

    // 0x1428821a6: add rsi, rdx
    rsi = t241;

    // 0x1428821a9: imul rsi, qword ptr [rbp - 0x38]
    rsi = v7278;

    // 0x1428821ae: sub rdx, rsi
    rdx = t242;

    // 0x1428821bb: add rdi, rdx
    rdi = t243;

    // 0x1428821be: imul rdi, rcx
    rdi = t244;

    // 0x1428821c2: sub rdx, rdi
    rdx = t245;

    // 0x1428821cf: lea r9, [rdx + r8]
    r9 = t246;

    // 0x1428821d7: sub rdx, r9
    rdx = v7312;

    // 0x1428821e4: add rcx, rdx
    rcx = t247;

    // 0x1428821eb: sub rdx, rcx
    rdx = v7328;

    // 0x1428821ee: add rdx, r8
    rdx = t248;

    // 0x1428821f5: add rax, qword ptr [rbp - 0x28]
    rax = t249;

    // 0x1428821f9: add rax, rsi
    rax = t250;

    // 0x1428821fc: add rax, rdi
    rax = t251;

    // 0x1428821ff: add rax, r9
    rax = v7386;

    // 0x142882202: add rax, rcx
    rax = v7394;

    // 0x142882205: add rax, rdx
    rax = v7402;

    // 0x142882212: add rcx, rax
    rcx = t252;

    // 0x142882215: add rcx, qword ptr [rbp - 0x10]
    rcx = t253;

    // 0x142882219: mov r12, r13
    r12 = v6623;

    // 0x142882223: pop rbp
    rbp = v2057;

    // 0x1403e6c4e: mov rsp, r12
    rsp = v7436;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6522;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6563;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v6660;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v6723;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v2058;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v6876;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6980;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v6999;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7028;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403e6c5e: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t254;
    *(uint8_t*)0x7fff001fee4e = t255;
    *(uint8_t*)0x7fff001fee4d = t256;
    *(uint8_t*)0x7fff001fee4c = t257;
    *(uint8_t*)0x7fff001fee4b = t258;
    *(uint8_t*)0x7fff001fee4a = t259;
    *(uint8_t*)0x7fff001fee49 = t260;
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
    *(uint8_t*)0x7fff001fee77 = t261;
    *(uint8_t*)0x7fff001fee76 = t262;
    *(uint8_t*)0x7fff001fee75 = t263;
    *(uint8_t*)0x7fff001fee74 = t264;
    *(uint8_t*)0x7fff001fee73 = t265;
    *(uint8_t*)0x7fff001fee72 = t266;
    *(uint8_t*)0x7fff001fee71 = t267;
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
    *(uint8_t*)0x7fff001fee97 = t268;
    *(uint8_t*)0x7fff001fee96 = t269;
    *(uint8_t*)0x7fff001fee95 = t270;
    *(uint8_t*)0x7fff001fee94 = t271;
    *(uint8_t*)0x7fff001fee93 = t272;
    *(uint8_t*)0x7fff001fee92 = t273;
    *(uint8_t*)0x7fff001fee91 = t274;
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
    *(uint8_t*)0x7fff001feecf = t275;
    *(uint8_t*)0x7fff001feece = t276;
    *(uint8_t*)0x7fff001feecd = t277;
    *(uint8_t*)0x7fff001feecc = t278;
    *(uint8_t*)0x7fff001feecb = t279;
    *(uint8_t*)0x7fff001feeca = t280;
    *(uint8_t*)0x7fff001feec9 = t281;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t282;
    *(uint8_t*)0x7fff001fee26 = t283;
    *(uint8_t*)0x7fff001fee25 = t284;
    *(uint8_t*)0x7fff001fee24 = t285;
    *(uint8_t*)0x7fff001fee23 = t286;
    *(uint8_t*)0x7fff001fee22 = t287;
    *(uint8_t*)0x7fff001fee21 = t288;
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
    *(uint8_t*)0x7fff001fef2f = t289;
    *(uint8_t*)0x7fff001fef2e = t290;
    *(uint8_t*)0x7fff001fef2d = t291;
    *(uint8_t*)0x7fff001fef2c = t292;
    *(uint8_t*)0x7fff001fef2b = t293;
    *(uint8_t*)0x7fff001fef2a = t294;
    *(uint8_t*)0x7fff001fef29 = t295;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t296;
    *(uint8_t*)0x7fff001fef3e = t297;
    *(uint8_t*)0x7fff001fef3d = t298;
    *(uint8_t*)0x7fff001fef3c = t299;
    *(uint8_t*)0x7fff001fef3b = t300;
    *(uint8_t*)0x7fff001fef3a = t301;
    *(uint8_t*)0x7fff001fef39 = t302;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t303;
    *(uint8_t*)0x7fff001fef46 = t304;
    *(uint8_t*)0x7fff001fef45 = t305;
    *(uint8_t*)0x7fff001fef44 = t306;
    *(uint8_t*)0x7fff001fef43 = t307;
    *(uint8_t*)0x7fff001fef42 = t308;
    *(uint8_t*)0x7fff001fef41 = t309;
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
    *(uint8_t*)0x7fff001fef67 = t310;
    *(uint8_t*)0x7fff001fef66 = t311;
    *(uint8_t*)0x7fff001fef65 = t312;
    *(uint8_t*)0x7fff001fef64 = t313;
    *(uint8_t*)0x7fff001fef63 = t314;
    *(uint8_t*)0x7fff001fef62 = t315;
    *(uint8_t*)0x7fff001fef61 = t316;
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
    *(uint8_t*)0x7fff001fef97 = t317;
    *(uint8_t*)0x7fff001fef96 = t318;
    *(uint8_t*)0x7fff001fef95 = t319;
    *(uint8_t*)0x7fff001fef94 = t320;
    *(uint8_t*)0x7fff001fef93 = t321;
    *(uint8_t*)0x7fff001fef92 = t322;
    *(uint8_t*)0x7fff001fef91 = t323;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t324;
    *(uint8_t*)0x7fff001fef9e = t325;
    *(uint8_t*)0x7fff001fef9d = t326;
    *(uint8_t*)0x7fff001fef9c = t327;
    *(uint8_t*)0x7fff001fef9b = t328;
    *(uint8_t*)0x7fff001fef9a = t329;
    *(uint8_t*)0x7fff001fef99 = t330;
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
    *(uint8_t*)0x7fff001fefb7 = t331;
    *(uint8_t*)0x7fff001fefb6 = t332;
    *(uint8_t*)0x7fff001fefb5 = t333;
    *(uint8_t*)0x7fff001fefb4 = t334;
    *(uint8_t*)0x7fff001fefb3 = t335;
    *(uint8_t*)0x7fff001fefb2 = t336;
    *(uint8_t*)0x7fff001fefb1 = t337;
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

    // 0x14039fe4f: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141261998: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1412619a9: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14288134e: push rbp
    *(uint8_t*)0x7fff001fee37 = t310;
    *(uint8_t*)0x7fff001fee36 = t311;
    *(uint8_t*)0x7fff001fee35 = t312;
    *(uint8_t*)0x7fff001fee34 = t313;
    *(uint8_t*)0x7fff001fee33 = t314;
    *(uint8_t*)0x7fff001fee32 = t315;
    *(uint8_t*)0x7fff001fee31 = t316;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x142881388: cmp r15, rax
    *(bytes<0>*)<sym> = 0xd8d8b1aa3c28e21;

    // 0x14288138b: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x14288139b: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xd8d8b1aa3c28e22;

    // 0x1428813a8: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x1;
    *(uint8_t*)0x7fff001fee0b = 0x40;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x3d;
    *(uint64_t*)0x7fff001fee08 = v2792;

    // 0x1428813cf: mov qword ptr [rbp - 0x70], r10
    *(uint64_t*)0x7fff001fedc0 = v2895;

    // 0x1428813df: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xea770f8d36d200ca;

    // 0x1428813f2: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x7046257ff45c0c86;

    // 0x1428813f8: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v2950;

    // 0x142881467: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = t338;
    *(uint8_t*)0x7fff001fed7e = t339;
    *(uint8_t*)0x7fff001fed7d = t340;
    *(uint8_t*)0x7fff001fed7c = t341;
    *(uint8_t*)0x7fff001fed7b = t342;
    *(uint8_t*)0x7fff001fed7a = t343;
    *(uint8_t*)0x7fff001fed79 = t344;
    *(uint64_t*)0x7fff001fed78 = v3012;

    // 0x142881493: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = t345;
    *(uint8_t*)0x7fff001fed0e = t346;
    *(uint8_t*)0x7fff001fed0d = t347;
    *(uint8_t*)0x7fff001fed0c = t348;
    *(uint8_t*)0x7fff001fed0b = t349;
    *(uint8_t*)0x7fff001fed0a = t350;
    *(uint8_t*)0x7fff001fed09 = t351;
    *(uint64_t*)0x7fff001fed08 = v3127;

    // 0x1428814a7: mov qword ptr [rbp - 0x68], rbx
    *(uint8_t*)0x7fff001fedcf = t352;
    *(uint8_t*)0x7fff001fedce = t353;
    *(uint8_t*)0x7fff001fedcd = t354;
    *(uint8_t*)0x7fff001fedcc = t355;
    *(uint8_t*)0x7fff001fedcb = t356;
    *(uint8_t*)0x7fff001fedca = t357;
    *(uint8_t*)0x7fff001fedc9 = t358;
    *(uint64_t*)0x7fff001fedc8 = v3072;

    // 0x1428814b8: mov qword ptr [rbp - 0x120], r8
    *(uint8_t*)0x7fff001fed17 = t359;
    *(uint8_t*)0x7fff001fed16 = t360;
    *(uint8_t*)0x7fff001fed15 = t361;
    *(uint8_t*)0x7fff001fed14 = t362;
    *(uint8_t*)0x7fff001fed13 = t363;
    *(uint8_t*)0x7fff001fed12 = t364;
    *(uint8_t*)0x7fff001fed11 = t365;
    *(uint64_t*)0x7fff001fed10 = v3178;

    // 0x1428814c2: mov qword ptr [rbp - 0x20], r13
    *(uint64_t*)0x7fff001fee10 = v2885;

    // 0x1428814c9: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v3209;

    // 0x142881517: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = t366;
    *(uint8_t*)0x7fff001fed1e = t367;
    *(uint8_t*)0x7fff001fed1d = t368;
    *(uint8_t*)0x7fff001fed1c = t369;
    *(uint8_t*)0x7fff001fed1b = t370;
    *(uint8_t*)0x7fff001fed1a = t371;
    *(uint8_t*)0x7fff001fed19 = t372;
    *(uint64_t*)0x7fff001fed18 = v3307;

    // 0x142881526: movzx ecx, cl
    *(bytes<0>*)<sym> = t373;
    *(bytes<0>*)<sym> = t374;

    // 0x142881529: and eax, ecx
    *(bytes<0>*)<sym> = t375;

    // 0x14288152b: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t376;
    *(uint8_t*)0x7fff001fee06 = t377;
    *(uint8_t*)0x7fff001fee05 = t378;
    *(uint8_t*)0x7fff001fee04 = t379;
    *(uint8_t*)0x7fff001fee03 = t380;
    *(uint8_t*)0x7fff001fee02 = t381;
    *(uint8_t*)0x7fff001fee01 = t382;
    *(uint64_t*)0x7fff001fee00 = v3334;

    // 0x142881532: mov qword ptr [rbp - 0x78], r12
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x7f;
    *(uint8_t*)0x7fff001fedbc = 0xff;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x1f;
    *(uint8_t*)0x7fff001fedb9 = 0xee;
    *(uint64_t*)0x7fff001fedb8 = v2673;

    // 0x1428815d5: mov qword ptr [rbp - 0x100], r14
    *(uint8_t*)0x7fff001fed37 = 0x15;
    *(uint8_t*)0x7fff001fed36 = 0x2e;
    *(uint8_t*)0x7fff001fed35 = 0x71;
    *(uint8_t*)0x7fff001fed34 = 0x4e;
    *(uint8_t*)0x7fff001fed33 = 0x83;
    *(uint8_t*)0x7fff001fed32 = 0x4a;
    *(uint8_t*)0x7fff001fed31 = 0xb0;
    *(uint64_t*)0x7fff001fed30 = v3465;

    // 0x142881631: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xa1bdd606d77ccfe8;

    // 0x142881648: mov qword ptr [rbp - 0xb0], r9
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v3662;

    // 0x1428816c8: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = t383;
    *(uint8_t*)0x7fff001fed46 = t384;
    *(uint8_t*)0x7fff001fed45 = t385;
    *(uint8_t*)0x7fff001fed44 = t386;
    *(uint8_t*)0x7fff001fed43 = t387;
    *(uint8_t*)0x7fff001fed42 = t388;
    *(uint8_t*)0x7fff001fed41 = t389;
    *(uint64_t*)0x7fff001fed40 = v3682;

    // 0x1428816f4: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t390;
    *(uint8_t*)0x7fff001fed3e = t391;
    *(uint8_t*)0x7fff001fed3d = t392;
    *(uint8_t*)0x7fff001fed3c = t393;
    *(uint8_t*)0x7fff001fed3b = t394;
    *(uint8_t*)0x7fff001fed3a = t395;
    *(uint8_t*)0x7fff001fed39 = t396;
    *(uint64_t*)0x7fff001fed38 = v3771;

    // 0x14288175e: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v3985;

    // 0x142881769: mov qword ptr [rbp - 0xa0], r9
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v4005;

    // 0x142881774: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v4018;

    // 0x14288177e: mov qword ptr [rbp - 0x110], r9
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v4031;

    // 0x14288178f: mov qword ptr [rbp - 0xc8], r8
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v4058;

    // 0x1428817ab: mov qword ptr [rbp - 0x108], r9
    *(uint8_t*)0x7fff001fed2f = t397;
    *(uint8_t*)0x7fff001fed2e = t398;
    *(uint8_t*)0x7fff001fed2d = t399;
    *(uint8_t*)0x7fff001fed2c = t400;
    *(uint8_t*)0x7fff001fed2b = t401;
    *(uint8_t*)0x7fff001fed2a = t402;
    *(uint8_t*)0x7fff001fed29 = t403;
    *(uint64_t*)0x7fff001fed28 = v4083;

    // 0x1428817bf: mov qword ptr [rbp - 0x98], r8
    *(uint8_t*)0x7fff001fed9f = t404;
    *(uint8_t*)0x7fff001fed9e = t405;
    *(uint8_t*)0x7fff001fed9d = t406;
    *(uint8_t*)0x7fff001fed9c = t407;
    *(uint8_t*)0x7fff001fed9b = t408;
    *(uint8_t*)0x7fff001fed9a = t409;
    *(uint8_t*)0x7fff001fed99 = t410;
    *(uint64_t*)0x7fff001fed98 = v4109;

    // 0x1428817e1: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t411;
    *(uint8_t*)0x7fff001fedae = t412;
    *(uint8_t*)0x7fff001fedad = t413;
    *(uint8_t*)0x7fff001fedac = t414;
    *(uint8_t*)0x7fff001fedab = t415;
    *(uint8_t*)0x7fff001fedaa = t416;
    *(uint8_t*)0x7fff001feda9 = t417;
    *(uint64_t*)0x7fff001feda8 = v4136;

    // 0x142881814: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v4196;

    // 0x142881832: mov qword ptr [rbp - 0xa8], r15
    *(uint8_t*)0x7fff001fed8f = 0x57;
    *(uint8_t*)0x7fff001fed8e = 0xf9;
    *(uint8_t*)0x7fff001fed8d = 0x1c;
    *(uint8_t*)0x7fff001fed8c = 0xa4;
    *(uint8_t*)0x7fff001fed8b = 0xea;
    *(uint8_t*)0x7fff001fed8a = 0x1b;
    *(uint8_t*)0x7fff001fed89 = 0xbc;
    *(uint64_t*)0x7fff001fed88 = v2796;

    // 0x1428818ac: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x70;
    *(uint8_t*)0x7fff001fed4e = 0x50;
    *(uint8_t*)0x7fff001fed4d = 0x88;
    *(uint8_t*)0x7fff001fed4c = 0x8b;
    *(uint8_t*)0x7fff001fed4b = 0x4;
    *(uint8_t*)0x7fff001fed4a = 0x3b;
    *(uint8_t*)0x7fff001fed49 = 0x80;
    *(uint64_t*)0x7fff001fed48 = v4369;

    // 0x1428818d2: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v4417;

    // 0x142881915: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t418;
    *(uint8_t*)0x7fff001fee1e = t419;
    *(uint8_t*)0x7fff001fee1d = t420;
    *(uint8_t*)0x7fff001fee1c = t421;
    *(uint8_t*)0x7fff001fee1b = t422;
    *(uint8_t*)0x7fff001fee1a = t423;
    *(uint8_t*)0x7fff001fee19 = t424;
    *(uint64_t*)0x7fff001fee18 = v4494;

    // 0x142881963: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t425;
    *(uint8_t*)0x7fff001fed9e = t426;
    *(uint8_t*)0x7fff001fed9d = t427;
    *(uint8_t*)0x7fff001fed9c = t428;
    *(uint8_t*)0x7fff001fed9b = t429;
    *(uint8_t*)0x7fff001fed9a = t430;
    *(uint8_t*)0x7fff001fed99 = t431;
    *(uint64_t*)0x7fff001fed98 = v4611;

    // 0x142881980: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t432;
    *(uint8_t*)0x7fff001fedae = t433;
    *(uint8_t*)0x7fff001fedad = t434;
    *(uint8_t*)0x7fff001fedac = t435;
    *(uint8_t*)0x7fff001fedab = t436;
    *(uint8_t*)0x7fff001fedaa = t437;
    *(uint8_t*)0x7fff001feda9 = t438;
    *(uint64_t*)0x7fff001feda8 = v4643;

    // 0x1428819bc: cmp qword ptr [rbp - 0x60], r12
    *(bytes<0>*)<sym> = v4417;

    // 0x1428819c3: cmp rsi, r12
    *(bytes<0>*)<sym> = v4487;

    // 0x1428819e0: cmp r9, r14
    *(bytes<0>*)<sym> = v4676;

    // 0x1428819e3: adc eax, ecx
    *(bytes<0>*)<sym> = t439;

    // 0x1428819eb: cmp r9, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1428819f7: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t440;
    *(uint8_t*)0x7fff001fedd6 = t441;
    *(uint8_t*)0x7fff001fedd5 = t442;
    *(uint8_t*)0x7fff001fedd4 = t443;
    *(uint8_t*)0x7fff001fedd3 = t444;
    *(uint8_t*)0x7fff001fedd2 = t445;
    *(uint8_t*)0x7fff001fedd1 = t446;
    *(uint64_t*)0x7fff001fedd0 = v4835;

    // 0x1428819ff: mov qword ptr [rbp - 0x50], r8
    *(uint64_t*)0x7fff001fede0 = v4853;

    // 0x142881a18: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t447;
    *(uint8_t*)0x7fff001fedee = t448;
    *(uint8_t*)0x7fff001feded = t449;
    *(uint8_t*)0x7fff001fedec = t450;
    *(uint8_t*)0x7fff001fedeb = t451;
    *(uint8_t*)0x7fff001fedea = t452;
    *(uint8_t*)0x7fff001fede9 = t453;
    *(uint64_t*)0x7fff001fede8 = v4890;

    // 0x142881a24: mov qword ptr [rbp - 0x80], r13
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v4390;

    // 0x142881a3b: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = t454;
    *(uint8_t*)0x7fff001fee16 = t455;
    *(uint8_t*)0x7fff001fee15 = t456;
    *(uint8_t*)0x7fff001fee14 = t457;
    *(uint8_t*)0x7fff001fee13 = t458;
    *(uint8_t*)0x7fff001fee12 = t459;
    *(uint8_t*)0x7fff001fee11 = t460;
    *(uint64_t*)0x7fff001fee10 = v4929;

    // 0x142881a90: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v5038;

    // 0x142881aee: cmp rbx, rsi
    *(bytes<0>*)<sym> = v4996;

    // 0x142881af4: cmp r15, rsi
    *(bytes<0>*)<sym> = v5055;

    // 0x142881b10: cmp r14, r10
    *(bytes<0>*)<sym> = v5176;

    // 0x142881b13: adc r9d, ecx
    *(bytes<0>*)<sym> = t461;

    // 0x142881b1c: cmp r14, r11
    *(bytes<0>*)<sym> = 0x0;

    // 0x142881b29: mov qword ptr [rbp - 0x40], r9
    *(uint8_t*)0x7fff001fedf7 = t462;
    *(uint8_t*)0x7fff001fedf6 = t463;
    *(uint8_t*)0x7fff001fedf5 = t464;
    *(uint8_t*)0x7fff001fedf4 = t465;
    *(uint8_t*)0x7fff001fedf3 = t466;
    *(uint8_t*)0x7fff001fedf2 = t467;
    *(uint8_t*)0x7fff001fedf1 = t468;
    *(uint64_t*)0x7fff001fedf0 = v5333;

    // 0x142881c2d: mov qword ptr [rbp - 0x18], r9
    *(uint8_t*)0x7fff001fee1f = t469;
    *(uint8_t*)0x7fff001fee1e = t470;
    *(uint8_t*)0x7fff001fee1d = t471;
    *(uint8_t*)0x7fff001fee1c = t472;
    *(uint8_t*)0x7fff001fee1b = t473;
    *(uint8_t*)0x7fff001fee1a = t474;
    *(uint8_t*)0x7fff001fee19 = t475;
    *(uint64_t*)0x7fff001fee18 = v5639;

    // 0x142881c86: cmp rbx, rax
    *(bytes<0>*)<sym> = t476;

    // 0x142881c90: mov qword ptr [rbp - 0xd0], r11
    *(uint8_t*)0x7fff001fed67 = 0x88;
    *(uint8_t*)0x7fff001fed66 = 0x7d;
    *(uint8_t*)0x7fff001fed65 = 0x14;
    *(uint8_t*)0x7fff001fed64 = 0xd2;
    *(uint8_t*)0x7fff001fed63 = 0x97;
    *(uint8_t*)0x7fff001fed62 = 0x9b;
    *(uint8_t*)0x7fff001fed61 = 0xf4;
    *(uint64_t*)0x7fff001fed60 = v5762;

    // 0x142881c9f: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t477;
    *(uint8_t*)0x7fff001fed56 = t478;
    *(uint8_t*)0x7fff001fed55 = t479;
    *(uint8_t*)0x7fff001fed54 = t480;
    *(uint8_t*)0x7fff001fed53 = t481;
    *(uint8_t*)0x7fff001fed52 = t482;
    *(uint8_t*)0x7fff001fed51 = t483;
    *(uint64_t*)0x7fff001fed50 = v5777;

    // 0x142881cad: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t484;
    *(uint8_t*)0x7fff001fedee = t485;
    *(uint8_t*)0x7fff001feded = t486;
    *(uint8_t*)0x7fff001fedec = t487;
    *(uint8_t*)0x7fff001fedeb = t488;
    *(uint8_t*)0x7fff001fedea = t489;
    *(uint8_t*)0x7fff001fede9 = t490;
    *(uint64_t*)0x7fff001fede8 = v5790;

    // 0x142881cb8: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t491;
    *(uint8_t*)0x7fff001fed5e = t492;
    *(uint8_t*)0x7fff001fed5d = t493;
    *(uint8_t*)0x7fff001fed5c = t494;
    *(uint8_t*)0x7fff001fed5b = t495;
    *(uint8_t*)0x7fff001fed5a = t496;
    *(uint8_t*)0x7fff001fed59 = t497;
    *(uint64_t*)0x7fff001fed58 = v5803;

    // 0x142881cc6: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t498;
    *(uint8_t*)0x7fff001fede6 = t499;
    *(uint8_t*)0x7fff001fede5 = t500;
    *(uint8_t*)0x7fff001fede4 = t501;
    *(uint8_t*)0x7fff001fede3 = t502;
    *(uint8_t*)0x7fff001fede2 = t503;
    *(uint8_t*)0x7fff001fede1 = t504;
    *(uint64_t*)0x7fff001fede0 = v5816;

    // 0x142881cee: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v5839;

    // 0x142881d29: mov qword ptr [rcx + rax], rdx
    *(uint8_t*)0x7fff001ff00f = t505;
    *(uint8_t*)0x7fff001ff00e = t506;
    *(uint8_t*)0x7fff001ff00d = t507;
    *(uint8_t*)0x7fff001ff00c = t508;
    *(uint8_t*)0x7fff001ff00b = t509;
    *(uint8_t*)0x7fff001ff00a = t510;
    *(uint8_t*)0x7fff001ff009 = t511;
    *(uint64_t*)0x7fff001ff008 = v5391;

    // 0x142881d2d: and r10d, esi
    *(bytes<0>*)<sym> = t512;

    // 0x142881d3e: mov qword ptr [rbp - 0x68], rbx
    *(uint8_t*)0x7fff001fedcf = t513;
    *(uint8_t*)0x7fff001fedce = t514;
    *(uint8_t*)0x7fff001fedcd = t515;
    *(uint8_t*)0x7fff001fedcc = t516;
    *(uint8_t*)0x7fff001fedcb = t517;
    *(uint8_t*)0x7fff001fedca = t518;
    *(uint8_t*)0x7fff001fedc9 = t519;
    *(uint64_t*)0x7fff001fedc8 = v5926;

    // 0x142881e70: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t520;
    *(uint8_t*)0x7fff001fee26 = t521;
    *(uint8_t*)0x7fff001fee25 = t522;
    *(uint8_t*)0x7fff001fee24 = t523;
    *(uint8_t*)0x7fff001fee23 = t524;
    *(uint8_t*)0x7fff001fee22 = t525;
    *(uint8_t*)0x7fff001fee21 = t526;
    *(uint64_t*)0x7fff001fee20 = v6268;

    // 0x142881e90: mov qword ptr [rbp - 0x58], r15
    *(uint8_t*)0x7fff001feddf = t527;
    *(uint8_t*)0x7fff001fedde = t528;
    *(uint8_t*)0x7fff001feddd = t529;
    *(uint8_t*)0x7fff001feddc = t530;
    *(uint8_t*)0x7fff001feddb = t531;
    *(uint8_t*)0x7fff001fedda = t532;
    *(uint8_t*)0x7fff001fedd9 = t533;
    *(uint64_t*)0x7fff001fedd8 = v5950;

    // 0x142881f96: mov qword ptr [r13], rax
    *(uint8_t*)0x7fff001fee47 = t534;
    *(uint8_t*)0x7fff001fee46 = t535;
    *(uint8_t*)0x7fff001fee45 = t536;
    *(uint8_t*)0x7fff001fee44 = t537;
    *(uint8_t*)0x7fff001fee43 = t538;
    *(uint8_t*)0x7fff001fee42 = t539;
    *(uint8_t*)0x7fff001fee41 = t540;
    *(uint64_t*)0x7fff001fee40 = v6625;

    // 0x142881f9a: mov qword ptr [r13 + 8], r8
    *(uint8_t*)0x7fff001fee4f = t541;
    *(uint8_t*)0x7fff001fee4e = t542;
    *(uint8_t*)0x7fff001fee4d = t543;
    *(uint8_t*)0x7fff001fee4c = t544;
    *(uint8_t*)0x7fff001fee4b = t545;
    *(uint8_t*)0x7fff001fee4a = t546;
    *(uint8_t*)0x7fff001fee49 = t547;
    *(uint64_t*)0x7fff001fee48 = v6522;

    // 0x142881f9e: mov qword ptr [r13 + 0x30], rbx
    *(uint8_t*)0x7fff001fee77 = t548;
    *(uint8_t*)0x7fff001fee76 = t549;
    *(uint8_t*)0x7fff001fee75 = t550;
    *(uint8_t*)0x7fff001fee74 = t551;
    *(uint8_t*)0x7fff001fee73 = t552;
    *(uint8_t*)0x7fff001fee72 = t553;
    *(uint8_t*)0x7fff001fee71 = t554;
    *(uint64_t*)0x7fff001fee70 = v6563;

    // 0x142881fa9: mov qword ptr [r13 + 0x48], rax
    *(uint8_t*)0x7fff001fee8f = t555;
    *(uint8_t*)0x7fff001fee8e = t556;
    *(uint8_t*)0x7fff001fee8d = t557;
    *(uint8_t*)0x7fff001fee8c = t558;
    *(uint8_t*)0x7fff001fee8b = t559;
    *(uint8_t*)0x7fff001fee8a = t560;
    *(uint8_t*)0x7fff001fee89 = t561;
    *(uint64_t*)0x7fff001fee88 = v6660;

    // 0x142881fc3: movzx eax, al
    *(bytes<0>*)<sym> = t562;
    *(bytes<0>*)<sym> = t563;

    // 0x142881fdd: mov qword ptr [r13 + 0x50], rdi
    *(uint8_t*)0x7fff001fee97 = t564;
    *(uint8_t*)0x7fff001fee96 = t565;
    *(uint8_t*)0x7fff001fee95 = t566;
    *(uint8_t*)0x7fff001fee94 = t567;
    *(uint8_t*)0x7fff001fee93 = t568;
    *(uint8_t*)0x7fff001fee92 = t569;
    *(uint8_t*)0x7fff001fee91 = t570;
    *(uint64_t*)0x7fff001fee90 = v6723;

    // 0x142882016: or r14d, ecx
    *(bytes<0>*)<sym> = t571;

    // 0x142882019: cmp r8, r11
    *(bytes<0>*)<sym> = t572;

    // 0x14288201c: adc r9d, ecx
    *(bytes<0>*)<sym> = t573;

    // 0x142882022: cmp r8, rdi
    *(bytes<0>*)<sym> = v6776;

    // 0x142882025: sbb r9d, r14d
    *(bytes<0>*)<sym> = t574;

    // 0x14288203d: mov qword ptr [r13 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t575;
    *(uint8_t*)0x7fff001fef2e = t576;
    *(uint8_t*)0x7fff001fef2d = t577;
    *(uint8_t*)0x7fff001fef2c = t578;
    *(uint8_t*)0x7fff001fef2b = t579;
    *(uint8_t*)0x7fff001fef2a = t580;
    *(uint8_t*)0x7fff001fef29 = t581;
    *(uint64_t*)0x7fff001fef28 = v6876;

    // 0x142882085: mov qword ptr [r13 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t582;
    *(uint8_t*)0x7fff001fef36 = t583;
    *(uint8_t*)0x7fff001fef35 = t584;
    *(uint8_t*)0x7fff001fef34 = t585;
    *(uint8_t*)0x7fff001fef33 = t586;
    *(uint8_t*)0x7fff001fef32 = t587;
    *(uint8_t*)0x7fff001fef31 = t588;
    *(uint64_t*)0x7fff001fef30 = v6980;

    // 0x142882093: mov qword ptr [r13 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t589;
    *(uint8_t*)0x7fff001fef66 = t590;
    *(uint8_t*)0x7fff001fef65 = t591;
    *(uint8_t*)0x7fff001fef64 = t592;
    *(uint8_t*)0x7fff001fef63 = t593;
    *(uint8_t*)0x7fff001fef62 = t594;
    *(uint8_t*)0x7fff001fef61 = t595;
    *(uint64_t*)0x7fff001fef60 = v6999;

    // 0x1428820ac: mov qword ptr [r13 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t596;
    *(uint8_t*)0x7fff001fefb6 = t597;
    *(uint8_t*)0x7fff001fefb5 = t598;
    *(uint8_t*)0x7fff001fefb4 = t599;
    *(uint8_t*)0x7fff001fefb3 = t600;
    *(uint8_t*)0x7fff001fefb2 = t601;
    *(uint8_t*)0x7fff001fefb1 = t602;
    *(uint64_t*)0x7fff001fefb0 = v7028;

    // 0x14288210e: mov qword ptr [r13 + 0x198], rdi
    *(uint8_t*)0x7fff001fefdf = t603;
    *(uint8_t*)0x7fff001fefde = t604;
    *(uint8_t*)0x7fff001fefdd = t605;
    *(uint8_t*)0x7fff001fefdc = t606;
    *(uint8_t*)0x7fff001fefdb = t607;
    *(uint8_t*)0x7fff001fefda = t608;
    *(uint8_t*)0x7fff001fefd9 = t609;
    *(uint64_t*)0x7fff001fefd8 = v7120;

    // 0x142882175: mov qword ptr [r13 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = t610;
    *(uint8_t*)0x7fff001fefe6 = t611;
    *(uint8_t*)0x7fff001fefe5 = t612;
    *(uint8_t*)0x7fff001fefe4 = t613;
    *(uint8_t*)0x7fff001fefe3 = t614;
    *(uint8_t*)0x7fff001fefe2 = t615;
    *(uint8_t*)0x7fff001fefe1 = t616;
    *(uint64_t*)0x7fff001fefe0 = v7243;

    // 0x1403e6c51: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0x6c;
    *(uint64_t*)0x7fff001fee38 = 0x1403e6c56;

    // 0x1403e6c5e: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3e;
    *(uint8_t*)0x7fff001feff9 = 0x6c;
    *(uint64_t*)0x7fff001feff8 = 0x1403e6c62;

    // 0x0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t617;
    *(uint8_t*)0x0 = t617;

    // 0x2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t618;
    *(uint8_t*)0x0 = t618;

    // 0x4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t619;
    *(uint8_t*)0x0 = t619;

    // 0x6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t620;
    *(uint8_t*)0x0 = t620;

    // 0x8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t621;
    *(uint8_t*)0x0 = t621;

    // 0xa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t622;
    *(uint8_t*)0x0 = t622;

    // 0xc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t623;
    *(uint8_t*)0x0 = t623;

    // 0xe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t624;
    *(uint8_t*)0x0 = t624;

    // 0x10: add byte ptr [rax], al
    *(uint8_t*)0x0 = t625;
    *(uint8_t*)0x0 = t625;

    // 0x12: add byte ptr [rax], al
    *(uint8_t*)0x0 = t626;
    *(uint8_t*)0x0 = t626;

    // 0x14: add byte ptr [rax], al
    *(uint8_t*)0x0 = t627;
    *(uint8_t*)0x0 = t627;

    // 0x16: add byte ptr [rax], al
    *(uint8_t*)0x0 = t628;
    *(uint8_t*)0x0 = t628;

    // 0x18: add byte ptr [rax], al
    *(uint8_t*)0x0 = t629;
    *(uint8_t*)0x0 = t629;

    // 0x1a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t630;
    *(uint8_t*)0x0 = t630;

    // 0x1c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t631;
    *(uint8_t*)0x0 = t631;

    // 0x1e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t632;
    *(uint8_t*)0x0 = t632;

    // 0x20: add byte ptr [rax], al
    *(uint8_t*)0x0 = t633;
    *(uint8_t*)0x0 = t633;

    // 0x22: add byte ptr [rax], al
    *(uint8_t*)0x0 = t634;
    *(uint8_t*)0x0 = t634;

    // 0x24: add byte ptr [rax], al
    *(uint8_t*)0x0 = t635;
    *(uint8_t*)0x0 = t635;

    // 0x26: add byte ptr [rax], al
    *(uint8_t*)0x0 = t636;
    *(uint8_t*)0x0 = t636;

    // 0x28: add byte ptr [rax], al
    *(uint8_t*)0x0 = t637;
    *(uint8_t*)0x0 = t637;

    // 0x2a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t638;
    *(uint8_t*)0x0 = t638;

    // 0x2c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t639;
    *(uint8_t*)0x0 = t639;

    // 0x2e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t640;
    *(uint8_t*)0x0 = t640;

    // 0x30: add byte ptr [rax], al
    *(uint8_t*)0x0 = t641;
    *(uint8_t*)0x0 = t641;

    // 0x32: add byte ptr [rax], al
    *(uint8_t*)0x0 = t642;
    *(uint8_t*)0x0 = t642;

    // 0x34: add byte ptr [rax], al
    *(uint8_t*)0x0 = t643;
    *(uint8_t*)0x0 = t643;

    // 0x36: add byte ptr [rax], al
    *(uint8_t*)0x0 = t644;
    *(uint8_t*)0x0 = t644;

    // 0x38: add byte ptr [rax], al
    *(uint8_t*)0x0 = t645;
    *(uint8_t*)0x0 = t645;

    // 0x3a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t646;
    *(uint8_t*)0x0 = t646;

    // 0x3c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t647;
    *(uint8_t*)0x0 = t647;

    // 0x3e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t648;
    *(uint8_t*)0x0 = t648;

    // 0x40: add byte ptr [rax], al
    *(uint8_t*)0x0 = t649;
    *(uint8_t*)0x0 = t649;

    // 0x42: add byte ptr [rax], al
    *(uint8_t*)0x0 = t650;
    *(uint8_t*)0x0 = t650;

    // 0x44: add byte ptr [rax], al
    *(uint8_t*)0x0 = t651;
    *(uint8_t*)0x0 = t651;

    // 0x46: add byte ptr [rax], al
    *(uint8_t*)0x0 = t652;
    *(uint8_t*)0x0 = t652;

    // 0x48: add byte ptr [rax], al
    *(uint8_t*)0x0 = t653;
    *(uint8_t*)0x0 = t653;

    // 0x4a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t654;
    *(uint8_t*)0x0 = t654;

    // 0x4c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t655;
    *(uint8_t*)0x0 = t655;

    // 0x4e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t656;
    *(uint8_t*)0x0 = t656;

    // 0x50: add byte ptr [rax], al
    *(uint8_t*)0x0 = t657;
    *(uint8_t*)0x0 = t657;

    // 0x52: add byte ptr [rax], al
    *(uint8_t*)0x0 = t658;
    *(uint8_t*)0x0 = t658;

    // 0x54: add byte ptr [rax], al
    *(uint8_t*)0x0 = t659;
    *(uint8_t*)0x0 = t659;
```
