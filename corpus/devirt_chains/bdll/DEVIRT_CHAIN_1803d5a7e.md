# Devirtualized pseudocode — chain bdll_1803d5a7e

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803d5a7e` |
| seed | `0xa50c62fc4b837682` |
| insns_emulated | `3115` |
| expected_insns | `2119` |
| halt_reason | `top_level_ret` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1803a15d1` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2777 |
| raw mem_writes | 2648 |
| stmts after lifting | 5425 |
| constant-only writes before fold | 3457 |
| constant-only writes after fold  | 3457 |
| byte-stores coalesced | 268 |
| stmts killed by DCE | 2631 |
| CSE duplicate RHS avoided | 27 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.13 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001ff090
   rip = 0x0
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v2055), 0x0)
    t2 = (v2967 ^ v2058)
    t3 = (v4086 ^ v4082)
    t4 = (v4088 * v4082)
    t5 = (v4099 >> 0x3c)
    t6 = (v4108 >> 0x20)
    t7 = (v4110 >> (zext<64>(extract<7:0>(v4101)) & 0x3f))
    t8 = (v4126 ^ v4124)
    t9 = (v4130 * v4124)
   t10 = (v4141 >> 0x3c)
   t11 = (v4150 >> 0x20)
   t12 = (v4152 >> (zext<64>(extract<7:0>(v4143)) & 0x3f))
   t13 = (v4117 ^ v4095)
   t14 = (v4166 * v4082)
   t15 = (v4159 ^ v4137)
   t16 = (v4177 * v4124)
   t17 = (v4173 ^ v4184)
   t18 = (v4195 ^ v4188)
   t19 = (v4208 ^ v4204)
   t20 = (v4210 * v4204)
   t21 = (v4221 >> 0x3c)
   t22 = (v4230 >> 0x20)
   t23 = (v4232 >> (zext<64>(extract<7:0>(v4223)) & 0x3f))
   t24 = (v4239 ^ v4217)
   t25 = (v4246 * v4204)
   t26 = (v4253 ^ v4184)
   t27 = (v4264 ^ v4257)
   t28 = (v4266 | v4197)
   t29 = concat(extract<63:8>(v4309), ((v4314 == 1) ? 0x1 : 0x0))
   t30 = (v4320 ^ v4318)
   t31 = (v4322 * v4318)
   t32 = (v4333 >> 0x3c)
   t33 = (v4342 >> 0x20)
   t34 = (v4344 >> (zext<64>(extract<7:0>(v4335)) & 0x3f))
   t35 = (v4351 ^ v4329)
   t36 = (v4358 * v4318)
   t37 = concat(extract<63:8>(v4309), 0x0)
   t38 = (v4365 ^ v4184)
   t39 = concat(0x0, ((v4391 == 1) ? 0x1 : 0x0))
   t40 = (v4421 ^ v4419)
   t41 = (v4423 * v4419)
   t42 = (v4434 >> 0x3c)
   t43 = (v4443 >> 0x20)
   t44 = (v4445 >> (zext<64>(extract<7:0>(v4436)) & 0x3f))
   t45 = (v4452 ^ v4430)
   t46 = (v4459 * v4419)
   t47 = (v4466 ^ v4184)
   t48 = (v4495 + v4487)
   t49 = (v5001 - v3543)
   t50 = (v5098 + v4470)
   t51 = (v5156 + v5148)
   t52 = (v5220 + v3543)
   t53 = (v5258 - v5260)
   t54 = (v5293 - v5295)
   t55 = (v5330 - v5337)
   t56 = (v5347 + v5339)
   t57 = (v5451 - v5477)
   t58 = (v5479 + v5470)
   t59 = (v5495 + v5487)
   t60 = zext<?>(v6732)
   t61 = zext<?>(v6735)
   t62 = zext<?>(v6743)
   t63 = zext<?>(v6746)
   t64 = (v6754 >> 0x18)
   t65 = zext<?>(v6763)
   t66 = zext<?>(v6766)
   t67 = zext<?>(v6782)
   t68 = zext<?>(v6785)
   t69 = (v6786 << 0x18)
   t70 = (v6747 | v6809)
   t71 = zext<?>(v6823)
   t72 = (v6831 >> 0x30)
   t73 = zext<?>(v6859)
   t74 = concat(extract<63:16>(v6860), (extract<15:0>(v6844) + zext<?>(v6853)))
   t75 = zext<?>(v6871)
   t76 = (v6872 << 0x30)
   t77 = (v6816 & v6881)
   t78 = (v6883 | v6874)
   t79 = (v6912 - v6890)
   t80 = (v6928 + v6920)
   t81 = zext<?>(v7136)
   t82 = zext<?>(v7141)
   t83 = zext<?>(v7157)
   t84 = (v7158 << 0x18)
   t85 = (v7142 | v7168)
   t86 = zext<?>(v7182)
   t87 = concat(extract<63:16>(v6844), (extract<15:0>(v6844) + zext<?>(v7192)))
   t88 = zext<?>(v7209)
   t89 = (v7210 << 0x30)
   t90 = (v7175 & v7106)
   t91 = (v7219 - v7226)
   t92 = (v7228 + v7212)
   t93 = (v11105 - v11107)
   t94 = (v11175 + v11107)
   t95 = zext<?>(v11198)
   t96 = (v11199 - v11201)
   t97 = (v11433 - v11440)
   t98 = -(v11462)
   t99 = (v11440 + v11458)
  t100 = -(v11440)
  t101 = (v11718 - v11458)
  t102 = (v11770 + v11754)
  t103 = (v11784 - v11791)
  t104 = (v11801 + v11793)
  t105 = zext<?>(v11819)
  t106 = zext<?>(v11822)
  t107 = zext<?>(v11830)
  t108 = zext<?>(v11839)
  t109 = zext<?>(v11842)
  t110 = zext<?>(v11850)
  t111 = zext<?>(v11859)
  t112 = zext<?>(v11862)
  t113 = zext<?>(v11871)
  t114 = (v11879 >> 0x18)
  t115 = (v11888 >> 0x17)
  t116 = zext<?>(v11897)
  t117 = concat(0x0, ((v11914 == 1) ? 0x1 : 0x0))
  t118 = concat(0x0, (((~(v11931) & ~(v11935)) == 1) ? 0x1 : 0x0))
  t119 = zext<?>(v11939)
  t120 = zext<?>(v11950)
  t121 = zext<?>(v11955)
  t122 = zext<?>(v11964)
  t123 = (v11965 << 0x18)
  t124 = (v11872 | v11975)
  t125 = zext<?>(v11991)
  t126 = zext<?>(v11999)
  t127 = (v12007 >> 0x30)
  t128 = (v11817 >> 0x2f)
  t129 = zext<?>(v12023)
  t130 = concat(0x0, ((v12040 == 1) ? 0x1 : 0x0))
  t131 = concat(0x0, ((v12060 == 1) ? 0x1 : 0x0))
  t132 = zext<?>(v12064)
  t133 = zext<?>(v12072)
  t134 = concat(0x0, (((~(v12089) & ~(v12093)) == 1) ? 0x1 : 0x0))
  t135 = zext<?>(v12138)
  t136 = zext<?>(v12146)
  t137 = concat(0x0, ((v12167 == 1) ? 0x1 : 0x0))
  t138 = zext<?>(v12171)
  t139 = zext<?>(v12179)
  t140 = zext<?>(v12187)
  t141 = zext<?>(v12195)
  t142 = zext<?>(v12204)
  t143 = zext<?>(v12213)
  t144 = (v12214 << 0x30)
  t145 = (v11982 & v12229)
  t146 = (v12231 | v12222)
  t147 = (v12245 - v11791)
  t148 = (v12255 - v12267)
  t149 = (v12271 + v11791)
  t150 = -(v12271)
  t151 = (v12353 + v12335)
  t152 = (v12581 - v12573)
  t153 = (v12657 + v12641)
  t154 = (v12775 >> 0x30)
  t155 = zext<?>(v12786)
  t156 = zext<?>(v12794)
  t157 = zext<?>(v12797)
  t158 = zext<?>(v12805)
  t159 = (v12773 & v12229)
  t160 = (v12806 << 0x30)
  t161 = (v12814 | v12821)
  t162 = (v12846 - v12848)
  t163 = (v12879 - v12886)
  t164 = -(v12886)
  t165 = (v12925 - v12904)
  t166 = (v12943 - v12904)
  t167 = (v12904 + v12886)
  t168 = -(v12908)
  t169 = (v13019 + v13027)
  t170 = (v12238 - v12577)
  t171 = (v13058 - v12577)
  t172 = (v13068 + v13074)
  t173 = (v13060 - v13074)
  t174 = (v13050 - v13074)
  t175 = (v13152 + v13136)
  t176 = (v14055 ^ v13156)
  t177 = (v15174 ^ v15170)
  t178 = (v15176 * v15170)
  t179 = (v15187 >> 0x3c)
  t180 = (v15196 >> 0x20)
  t181 = (v15198 >> (zext<64>(extract<7:0>(v15189)) & 0x3f))
  t182 = (v15214 ^ v15212)
  t183 = (v15218 * v15212)
  t184 = (v15229 >> 0x3c)
  t185 = (v15238 >> 0x20)
  t186 = (v15240 >> (zext<64>(extract<7:0>(v15231)) & 0x3f))
  t187 = (v15205 ^ v15183)
  t188 = (v15254 * v15170)
  t189 = (v15247 ^ v15225)
  t190 = (v15265 * v15212)
  t191 = (v15261 ^ v15272)
  t192 = (v15283 ^ v15276)
  t193 = (v15296 ^ v15292)
  t194 = (v15298 * v15292)
  t195 = (v15309 >> 0x3c)
  t196 = (v15318 >> 0x20)
  t197 = (v15320 >> (zext<64>(extract<7:0>(v15311)) & 0x3f))
  t198 = (v15327 ^ v15305)
  t199 = (v15334 * v15292)
  t200 = (v15341 ^ v15272)
  t201 = (v15352 ^ v15345)
  t202 = (v15354 | v15285)
  t203 = concat(extract<63:8>(v15397), ((v15402 == 1) ? 0x1 : 0x0))
  t204 = (v15408 ^ v15406)
  t205 = (v15410 * v15406)
  t206 = (v15421 >> 0x3c)
  t207 = (v15430 >> 0x20)
  t208 = (v15432 >> (zext<64>(extract<7:0>(v15423)) & 0x3f))
  t209 = (v15439 ^ v15417)
  t210 = (v15446 * v15406)
  t211 = concat(extract<63:8>(v15397), 0x0)
  t212 = (v15453 ^ v15272)
  t213 = concat(0x0, ((v15479 == 1) ? 0x1 : 0x0))
  t214 = (v15509 ^ v15507)
  t215 = (v15511 * v15507)
  t216 = (v15522 >> 0x3c)
  t217 = (v15531 >> 0x20)
  t218 = (v15533 >> (zext<64>(extract<7:0>(v15524)) & 0x3f))
  t219 = (v15540 ^ v15518)
  t220 = (v15547 * v15507)
  t221 = (v15554 ^ v15272)
  t222 = (v15565 - v15162)
  t223 = (v15583 + v15575)
  t224 = (v16186 + v15558)
  t225 = (v16214 - v16180)
  t226 = (v16244 + v16236)
  t227 = (v16346 - v16348)
  t228 = (v16381 - v16383)
  t229 = (v16418 - v16425)
  t230 = (v16435 + v16427)
  t231 = (v16539 - v16565)
  t232 = (v16567 + v16558)
  t233 = (v16583 + v16575)
  t234 = zext<?>(v17124)
  t235 = zext<?>(v17245)
  t236 = zext<?>(v17276)
  t237 = zext<?>(v17367)
  t238 = zext<?>(v17458)
  t239 = zext<?>(v17489)
  t240 = zext<?>(v17520)
  t241 = zext<?>(v17581)
  t242 = zext<?>(v17612)
  t243 = zext<?>(v17733)
  t244 = (v17956 ^ v17954)
  t245 = (v17958 * v17954)
  t246 = (v17969 >> 0x3c)
  t247 = (v17978 >> 0x20)
  t248 = (v17980 >> (zext<64>(extract<7:0>(v17971)) & 0x3f))
  t249 = (v17987 ^ v17965)
  t250 = (v17996 * v17954)
  t251 = (v18009 ^ v18007)
  t252 = (v18011 * v18007)
  t253 = (v18022 >> 0x3c)
  t254 = (v18031 >> 0x20)
  t255 = (v18033 >> (zext<64>(extract<7:0>(v18024)) & 0x3f))
  t256 = (v18040 ^ v18018)
  t257 = (v18047 * v18007)
  t258 = (v18054 ^ v18003)
  t259 = (v18065 + v18058)
  t260 = (v18077 ^ v18075)
  t261 = (v18079 * v18075)
  t262 = (v18090 >> 0x3c)
  t263 = (v18099 >> 0x20)
  t264 = (v18101 >> (zext<64>(extract<7:0>(v18092)) & 0x3f))
  t265 = (v18108 ^ v18086)
  t266 = (v18115 * v18075)
  t267 = (v18122 ^ v18003)
  t268 = (v18137 ^ v18135)
  t269 = (v18139 * v18135)
  t270 = (v18150 >> 0x3c)
  t271 = (v18159 >> 0x20)
  t272 = (v18161 >> (zext<64>(extract<7:0>(v18152)) & 0x3f))
  t273 = (v18133 ^ v18126)
  t274 = (v18168 ^ v18146)
  t275 = (v18182 * v18135)
  t276 = (v18189 ^ v18003)
  t277 = (v18200 ^ v18193)
  t278 = (v18202 | v18175)
  t279 = concat(0x0, ((v18221 == 1) ? 0x1 : 0x0))
  t280 = (v17950 ^ v18225)
  t281 = (v18227 * v18225)
  t282 = (v18238 >> 0x3c)
  t283 = (v18247 >> 0x20)
  t284 = (v18249 >> (zext<64>(extract<7:0>(v18240)) & 0x3f))
  t285 = (v18256 ^ v18234)
  t286 = (v18263 * v18225)
  t287 = (v18270 ^ v18003)
  t288 = concat(0x0, ((v18296 == 1) ? 0x1 : 0x0))
  t289 = zext<?>(v18300)
  t290 = (v18301 * v18067)
  t291 = (v18338 - v18308)
  t292 = (v18694 - v18308)
  t293 = (v18727 + v18719)
  t294 = (v18308 + v18586)
  t295 = (v18757 + v18749)
  t296 = (v18767 + 0x17fffb669)
  t297 = (v18873 + v18863)
  t298 = extract<63:56>(v2059)
  t299 = extract<55:48>(v2059)
  t300 = extract<47:40>(v2059)
  t301 = extract<39:32>(v2059)
  t302 = extract<31:24>(v2059)
  t303 = extract<23:16>(v2059)
  t304 = extract<15:8>(v2059)
  t305 = extract<63:56>(v2050)
  t306 = extract<55:48>(v2050)
  t307 = extract<47:40>(v2050)
  t308 = extract<39:32>(v2050)
  t309 = extract<31:24>(v2050)
  t310 = extract<23:16>(v2050)
  t311 = extract<15:8>(v2050)
  t312 = extract<63:56>(v2056)
  t313 = extract<55:48>(v2056)
  t314 = extract<47:40>(v2056)
  t315 = extract<39:32>(v2056)
  t316 = extract<31:24>(v2056)
  t317 = extract<23:16>(v2056)
  t318 = extract<15:8>(v2056)
  t319 = extract<63:56>(v2048)
  t320 = extract<55:48>(v2048)
  t321 = extract<47:40>(v2048)
  t322 = extract<39:32>(v2048)
  t323 = extract<31:24>(v2048)
  t324 = extract<23:16>(v2048)
  t325 = extract<15:8>(v2048)
  t326 = extract<63:56>(v2049)
  t327 = extract<55:48>(v2049)
  t328 = extract<47:40>(v2049)
  t329 = extract<39:32>(v2049)
  t330 = extract<31:24>(v2049)
  t331 = extract<23:16>(v2049)
  t332 = extract<15:8>(v2049)
  t333 = extract<63:56>(v2055)
  t334 = extract<55:48>(v2055)
  t335 = extract<47:40>(v2055)
  t336 = extract<39:32>(v2055)
  t337 = extract<31:24>(v2055)
  t338 = extract<23:16>(v2055)
  t339 = extract<15:8>(v2055)
  t340 = extract<63:56>(v2054)
  t341 = extract<55:48>(v2054)
  t342 = extract<47:40>(v2054)
  t343 = extract<39:32>(v2054)
  t344 = extract<31:24>(v2054)
  t345 = extract<23:16>(v2054)
  t346 = extract<15:8>(v2054)
  t347 = extract<63:56>(v2051)
  t348 = extract<55:48>(v2051)
  t349 = extract<47:40>(v2051)
  t350 = extract<39:32>(v2051)
  t351 = extract<31:24>(v2051)
  t352 = extract<23:16>(v2051)
  t353 = extract<15:8>(v2051)
  t354 = extract<63:56>(v2247)
  t355 = extract<55:48>(v2247)
  t356 = extract<47:40>(v2247)
  t357 = extract<39:32>(v2247)
  t358 = extract<31:24>(v2247)
  t359 = extract<23:16>(v2247)
  t360 = extract<15:8>(v2247)
  t361 = extract<63:56>(v2058)
  t362 = extract<55:48>(v2058)
  t363 = extract<47:40>(v2058)
  t364 = extract<39:32>(v2058)
  t365 = extract<31:24>(v2058)
  t366 = extract<23:16>(v2058)
  t367 = extract<15:8>(v2058)
  t368 = extract<63:56>(v2053)
  t369 = extract<55:48>(v2053)
  t370 = extract<47:40>(v2053)
  t371 = extract<39:32>(v2053)
  t372 = extract<31:24>(v2053)
  t373 = extract<23:16>(v2053)
  t374 = extract<15:8>(v2053)
  t375 = extract<63:56>(v2057)
  t376 = extract<55:48>(v2057)
  t377 = extract<47:40>(v2057)
  t378 = extract<39:32>(v2057)
  t379 = extract<31:24>(v2057)
  t380 = extract<23:16>(v2057)
  t381 = extract<15:8>(v2057)
  t382 = extract<63:56>(v2805)
  t383 = extract<55:48>(v2805)
  t384 = extract<47:40>(v2805)
  t385 = extract<39:32>(v2805)
  t386 = extract<31:24>(v2805)
  t387 = extract<23:16>(v2805)
  t388 = extract<15:8>(v2805)
  t389 = extract<63:56>(v2975)
  t390 = extract<55:48>(v2975)
  t391 = extract<47:40>(v2975)
  t392 = extract<39:32>(v2975)
  t393 = extract<31:24>(v2975)
  t394 = extract<23:16>(v2975)
  t395 = extract<15:8>(v2975)
  t396 = extract<63:56>(v2988)
  t397 = extract<55:48>(v2988)
  t398 = extract<47:40>(v2988)
  t399 = extract<39:32>(v2988)
  t400 = extract<31:24>(v2988)
  t401 = extract<23:16>(v2988)
  t402 = extract<15:8>(v2988)
  t403 = extract<63:56>(v3019)
  t404 = extract<55:48>(v3019)
  t405 = extract<47:40>(v3019)
  t406 = extract<39:32>(v3019)
  t407 = extract<31:24>(v3019)
  t408 = extract<23:16>(v3019)
  t409 = extract<15:8>(v3019)
  t410 = extract<63:56>(v3032)
  t411 = extract<55:48>(v3032)
  t412 = extract<47:40>(v3032)
  t413 = extract<39:32>(v3032)
  t414 = extract<31:24>(v3032)
  t415 = extract<23:16>(v3032)
  t416 = extract<15:8>(v3032)
  t417 = extract<63:56>(v3045)
  t418 = extract<55:48>(v3045)
  t419 = extract<47:40>(v3045)
  t420 = extract<39:32>(v3045)
  t421 = extract<31:24>(v3045)
  t422 = extract<23:16>(v3045)
  t423 = extract<15:8>(v3045)
  t424 = (v4376 - v4383)
  t425 = extract<63:56>(v5003)
  t426 = extract<55:48>(v5003)
  t427 = extract<47:40>(v5003)
  t428 = extract<39:32>(v5003)
  t429 = extract<31:24>(v5003)
  t430 = extract<23:16>(v5003)
  t431 = extract<15:8>(v5003)
  t432 = extract<63:56>(v5224)
  t433 = extract<55:48>(v5224)
  t434 = extract<47:40>(v5224)
  t435 = extract<39:32>(v5224)
  t436 = extract<31:24>(v5224)
  t437 = extract<23:16>(v5224)
  t438 = extract<15:8>(v5224)
  t439 = extract<63:56>(v5274)
  t440 = extract<55:48>(v5274)
  t441 = extract<47:40>(v5274)
  t442 = extract<39:32>(v5274)
  t443 = extract<31:24>(v5274)
  t444 = extract<23:16>(v5274)
  t445 = extract<15:8>(v5274)
  t446 = extract<63:56>(v5309)
  t447 = extract<55:48>(v5309)
  t448 = extract<47:40>(v5309)
  t449 = extract<39:32>(v5309)
  t450 = extract<31:24>(v5309)
  t451 = extract<23:16>(v5309)
  t452 = extract<15:8>(v5309)
  t453 = extract<63:56>(v5361)
  t454 = extract<55:48>(v5361)
  t455 = extract<47:40>(v5361)
  t456 = extract<39:32>(v5361)
  t457 = extract<31:24>(v5361)
  t458 = extract<23:16>(v5361)
  t459 = extract<15:8>(v5361)
  t460 = extract<63:56>(v5509)
  t461 = extract<55:48>(v5509)
  t462 = extract<47:40>(v5509)
  t463 = extract<39:32>(v5509)
  t464 = extract<31:24>(v5509)
  t465 = extract<23:16>(v5509)
  t466 = extract<15:8>(v5509)
  t467 = extract<63:56>(v5946)
  t468 = extract<55:48>(v5946)
  t469 = extract<47:40>(v5946)
  t470 = extract<39:32>(v5946)
  t471 = extract<31:24>(v5946)
  t472 = extract<23:16>(v5946)
  t473 = extract<15:8>(v5946)
  t474 = extract<63:56>(v5997)
  t475 = extract<55:48>(v5997)
  t476 = extract<47:40>(v5997)
  t477 = extract<39:32>(v5997)
  t478 = extract<31:24>(v5997)
  t479 = extract<23:16>(v5997)
  t480 = extract<15:8>(v5997)
  t481 = extract<63:56>(v6010)
  t482 = extract<55:48>(v6010)
  t483 = extract<47:40>(v6010)
  t484 = extract<39:32>(v6010)
  t485 = extract<31:24>(v6010)
  t486 = extract<23:16>(v6010)
  t487 = extract<15:8>(v6010)
  t488 = extract<63:56>(v6102)
  t489 = extract<55:48>(v6102)
  t490 = extract<47:40>(v6102)
  t491 = extract<39:32>(v6102)
  t492 = extract<31:24>(v6102)
  t493 = extract<23:16>(v6102)
  t494 = extract<15:8>(v6102)
  t495 = extract<63:56>(v6135)
  t496 = extract<55:48>(v6135)
  t497 = extract<47:40>(v6135)
  t498 = extract<39:32>(v6135)
  t499 = extract<31:24>(v6135)
  t500 = extract<23:16>(v6135)
  t501 = extract<15:8>(v6135)
  t502 = extract<63:56>(v6148)
  t503 = extract<55:48>(v6148)
  t504 = extract<47:40>(v6148)
  t505 = extract<39:32>(v6148)
  t506 = extract<31:24>(v6148)
  t507 = extract<23:16>(v6148)
  t508 = extract<15:8>(v6148)
  t509 = extract<63:56>(v6161)
  t510 = extract<55:48>(v6161)
  t511 = extract<47:40>(v6161)
  t512 = extract<39:32>(v6161)
  t513 = extract<31:24>(v6161)
  t514 = extract<23:16>(v6161)
  t515 = extract<15:8>(v6161)
  t516 = extract<31:0>(v6352)
  t517 = (v6732 & 0xffffff)
  t518 = extract<31:0>((0x1440 + v6352))
  t519 = (v6743 & 0xffffff)
  t520 = extract<31:0>(v6756)
  t521 = (v6763 & 0xffffff)
  t522 = (v6746 - v6735)
  t523 = (v6782 + zext<?>(v6776))
  t524 = (v6785 & 0xffffff)
  t525 = extract<63:56>(v6352)
  t526 = extract<55:48>(v6352)
  t527 = extract<47:40>(v6352)
  t528 = extract<39:32>(v6352)
  t529 = extract<31:24>(v6352)
  t530 = extract<23:16>(v6352)
  t531 = extract<15:8>(v6352)
  t532 = (v6823 - v6766)
  t533 = extract<31:0>(v6844)
  t534 = (extract<15:0>(v6844) + zext<?>(v6853))
  t535 = zext<?>(v6870)
  t536 = extract<31:0>((0x10 + v6352))
  t537 = (v7136 & 0xffffff)
  t538 = (v7141 - v6735)
  t539 = (extract<31:0>(v6756) + zext<?>(v7151))
  t540 = (v7157 & 0xffffff)
  t541 = (v7182 - v6766)
  t542 = (extract<15:0>(v6844) + zext<?>(v7192))
  t543 = zext<?>(v7208)
  t544 = extract<63:56>(v11179)
  t545 = extract<55:48>(v11179)
  t546 = extract<47:40>(v11179)
  t547 = extract<39:32>(v11179)
  t548 = extract<31:24>(v11179)
  t549 = extract<23:16>(v11179)
  t550 = extract<15:8>(v11179)
  t551 = extract<31:0>(v6148)
  t552 = extract<31:0>(v11817)
  t553 = (v11819 & 0x34abf6)
  t554 = (v11822 + v11822)
  t555 = extract<31:0>((v11817 + v11815))
  t556 = (v11839 & 0xffffff)
  t557 = -(v11830)
  t558 = extract<31:0>((v11817 + v11851))
  t559 = (v11859 + 0x34abf6)
  t560 = (v11862 & 0xffffff)
  t561 = (extract<31:0>(v11890) & 0xffdda9f8)
  t562 = (v11842 - 0x34abf6)
  t563 = (v11871 - v11842)
  t564 = (extract<31:0>(v11881) + extract<31:0>(v11920))
  t565 = extract<31:0>((v11940 + v11948))
  t566 = (v11950 - v11897)
  t567 = (v11955 - extract<31:0>(v11937))
  t568 = (v11950 & 0xffffff)
  t569 = (v11964 & 0xffffff)
  t570 = (extract<31:0>(v12016) & 0x4106)
  t571 = (v11991 - 0x6ed4fc)
  t572 = (v11939 & 0xffffff)
  t573 = (extract<31:0>(v12062) & extract<31:0>(v11920))
  t574 = (v12064 | extract<31:0>(v12046))
  t575 = (v11999 - v11991)
  t576 = extract<63:56>(v12110)
  t577 = extract<55:48>(v12110)
  t578 = extract<47:40>(v12110)
  t579 = extract<39:32>(v12110)
  t580 = extract<31:24>(v12110)
  t581 = extract<23:16>(v12110)
  t582 = extract<15:8>(v12110)
  t583 = extract<63:56>(v11774)
  t584 = extract<55:48>(v11774)
  t585 = extract<47:40>(v11774)
  t586 = extract<39:32>(v11774)
  t587 = extract<31:24>(v11774)
  t588 = extract<23:16>(v11774)
  t589 = extract<15:8>(v11774)
  t590 = (v11897 | extract<31:0>(v11937))
  t591 = -(v12138)
  t592 = (v12146 & 0xffffff)
  t593 = (extract<31:0>(v12169) & extract<31:0>(v11937))
  t594 = (v12171 | extract<31:0>(v12136))
  t595 = (v12179 | v12023)
  t596 = (v12072 + extract<31:0>(v12009))
  t597 = (v12195 - v12187)
  t598 = (v12204 + 0xffffa083)
  t599 = extract<63:56>(v12357)
  t600 = extract<55:48>(v12357)
  t601 = extract<47:40>(v12357)
  t602 = extract<39:32>(v12357)
  t603 = extract<31:24>(v12357)
  t604 = extract<23:16>(v12357)
  t605 = extract<15:8>(v12357)
  t606 = extract<63:56>(v12661)
  t607 = extract<55:48>(v12661)
  t608 = extract<47:40>(v12661)
  t609 = extract<39:32>(v12661)
  t610 = extract<31:24>(v12661)
  t611 = extract<23:16>(v12661)
  t612 = extract<15:8>(v12661)
  t613 = (extract<31:0>(v12784) << 0xc)
  t614 = extract<31:0>((v12787 + v12777))
  t615 = (v12786 & extract<31:0>(v12777))
  t616 = (v12794 - v12797)
  t617 = extract<63:56>(v13031)
  t618 = extract<55:48>(v13031)
  t619 = extract<47:40>(v13031)
  t620 = extract<39:32>(v13031)
  t621 = extract<31:24>(v13031)
  t622 = extract<23:16>(v13031)
  t623 = extract<15:8>(v13031)
  t624 = extract<63:56>(v13156)
  t625 = extract<55:48>(v13156)
  t626 = extract<47:40>(v13156)
  t627 = extract<39:32>(v13156)
  t628 = extract<31:24>(v13156)
  t629 = extract<23:16>(v13156)
  t630 = extract<15:8>(v13156)
  t631 = extract<63:56>(v13853)
  t632 = extract<55:48>(v13853)
  t633 = extract<47:40>(v13853)
  t634 = extract<39:32>(v13853)
  t635 = extract<31:24>(v13853)
  t636 = extract<23:16>(v13853)
  t637 = extract<15:8>(v13853)
  t638 = extract<63:56>(v13893)
  t639 = extract<55:48>(v13893)
  t640 = extract<47:40>(v13893)
  t641 = extract<39:32>(v13893)
  t642 = extract<31:24>(v13893)
  t643 = extract<23:16>(v13893)
  t644 = extract<15:8>(v13893)
  t645 = extract<63:56>(v14063)
  t646 = extract<55:48>(v14063)
  t647 = extract<47:40>(v14063)
  t648 = extract<39:32>(v14063)
  t649 = extract<31:24>(v14063)
  t650 = extract<23:16>(v14063)
  t651 = extract<15:8>(v14063)
  t652 = extract<63:56>(v14076)
  t653 = extract<55:48>(v14076)
  t654 = extract<47:40>(v14076)
  t655 = extract<39:32>(v14076)
  t656 = extract<31:24>(v14076)
  t657 = extract<23:16>(v14076)
  t658 = extract<15:8>(v14076)
  t659 = extract<63:56>(v14107)
  t660 = extract<55:48>(v14107)
  t661 = extract<47:40>(v14107)
  t662 = extract<39:32>(v14107)
  t663 = extract<31:24>(v14107)
  t664 = extract<23:16>(v14107)
  t665 = extract<15:8>(v14107)
  t666 = extract<63:56>(v14120)
  t667 = extract<55:48>(v14120)
  t668 = extract<47:40>(v14120)
  t669 = extract<39:32>(v14120)
  t670 = extract<31:24>(v14120)
  t671 = extract<23:16>(v14120)
  t672 = extract<15:8>(v14120)
  t673 = extract<63:56>(v14133)
  t674 = extract<55:48>(v14133)
  t675 = extract<47:40>(v14133)
  t676 = extract<39:32>(v14133)
  t677 = extract<31:24>(v14133)
  t678 = extract<23:16>(v14133)
  t679 = extract<15:8>(v14133)
  t680 = (v15464 - v15471)
  t681 = extract<63:56>(v16091)
  t682 = extract<55:48>(v16091)
  t683 = extract<47:40>(v16091)
  t684 = extract<39:32>(v16091)
  t685 = extract<31:24>(v16091)
  t686 = extract<23:16>(v16091)
  t687 = extract<15:8>(v16091)
  t688 = extract<63:56>(v16362)
  t689 = extract<55:48>(v16362)
  t690 = extract<47:40>(v16362)
  t691 = extract<39:32>(v16362)
  t692 = extract<31:24>(v16362)
  t693 = extract<23:16>(v16362)
  t694 = extract<15:8>(v16362)
  t695 = extract<63:56>(v16397)
  t696 = extract<55:48>(v16397)
  t697 = extract<47:40>(v16397)
  t698 = extract<39:32>(v16397)
  t699 = extract<31:24>(v16397)
  t700 = extract<23:16>(v16397)
  t701 = extract<15:8>(v16397)
  t702 = extract<63:56>(v16449)
  t703 = extract<55:48>(v16449)
  t704 = extract<47:40>(v16449)
  t705 = extract<39:32>(v16449)
  t706 = extract<31:24>(v16449)
  t707 = extract<23:16>(v16449)
  t708 = extract<15:8>(v16449)
  t709 = extract<63:56>(v16597)
  t710 = extract<55:48>(v16597)
  t711 = extract<47:40>(v16597)
  t712 = extract<39:32>(v16597)
  t713 = extract<31:24>(v16597)
  t714 = extract<23:16>(v16597)
  t715 = extract<15:8>(v16597)
  t716 = concat(v2633, v2634, v2635, v2636, v2637, v2638, v2639, v2640, v13481, v13482, v13483, v13484, v13485, v13486, v13487, v13488)
  t717 = concat(v2554, v2555, v2556, v2557, v2558, v2559, v2560, v2561, v2535, v2536, v2537, v2538, v2539, v2540, v2541, v2542)
  t718 = concat(v2543, v2544, v2545, v2546, v2547, v2548, v2549, v2550, v13165, v13166, v13167, v13168, v13169, v13170, v13171, v13172)
  t719 = concat(v2475, v2476, v2477, v2478, v2479, v2480, v2481, v2482, v2464, v2465, v2466, v2467, v2468, v2469, v2470, v2471)
  t720 = concat(v16606, v16607, v16608, v16609, v16610, v16611, v16612, v16613, v16546, v16547, v16548, v16549, v16550, v16551, v16552, v16553)
  t721 = concat(v2376, v2377, v2378, v2379, v2380, v2381, v2382, v2383, v2357, v2358, v2359, v2360, v2361, v2362, v2363, v2364)
  t722 = concat(v2365, v2366, v2367, v2368, v2369, v2370, v2371, v2372, v2346, v2347, v2348, v2349, v2350, v2351, v2352, v2353)
  t723 = concat(v2316, v2317, v2318, v2319, v2320, v2321, v2322, v2323, v16458, v16459, v16460, v16461, v16462, v16463, v16464, v16465)
  t724 = concat(v16406, v16407, v16408, v16409, v16410, v16411, v16412, v16413, v2275, v2276, v2277, v2278, v2279, v2280, v2281, v2282)
  t725 = concat(v16371, v16372, v16373, v16374, v16375, v16376, v16377, v16378, v2146, v2147, v2148, v2149, v2150, v2151, v2152, v2153)
  t726 = extract<63:56>(v17034)
  t727 = extract<55:48>(v17034)
  t728 = extract<47:40>(v17034)
  t729 = extract<39:32>(v17034)
  t730 = extract<31:24>(v17034)
  t731 = extract<23:16>(v17034)
  t732 = extract<15:8>(v17034)
  t733 = (v18274 - v18281)
  t734 = (extract<31:0>(v18298) & extract<31:0>(v18223))
  t735 = extract<63:56>(v18767)
  t736 = extract<55:48>(v18767)
  t737 = extract<47:40>(v18767)
  t738 = extract<39:32>(v18767)
  t739 = extract<31:24>(v18767)
  t740 = extract<23:16>(v18767)
  t741 = extract<15:8>(v18767)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180e1a8e3: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180ddc15c: mov rbp, rsp
    rbp = v2770;

    // 0x180ddc166: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x180ddc16e: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x180ddc177: mov r11, qword ptr [r12 + 0x198]
    r11 = v2731;

    // 0x180ddc199: seta r15b
    r15 = t1;

    // 0x180ddc1af: mov r9, qword ptr [r12 + 0xc0]
    r9 = v2398;

    // 0x180ddc1da: mov rdi, rdx
    rdi = v2889;

    // 0x180ddc1ed: imul r8, rcx
    r8 = v2909;

    // 0x180ddc22b: mov rdi, qword ptr [r12 + 0x38]
    rdi = v2050;

    // 0x180ddc237: xor r10, qword ptr [r12 + 0x120]
    r10 = t2;

    // 0x180ddc246: mov rdi, qword ptr [r12 + 0x50]
    rdi = v2234;

    // 0x180ddc24f: mov rdi, qword ptr [r12 + 0x78]
    rdi = v2048;

    // 0x180ddc25b: mov rdi, qword ptr [r12 + 0x80]
    rdi = v2049;

    // 0x180ddc267: mov rdi, qword ptr [r12 + 0xc8]
    rdi = v2051;

    // 0x180ddc27d: mov r12, qword ptr [r12 + 0x170]
    r12 = v2411;

    // 0x180ddc2a0: mov rdi, rdx
    rdi = v2889;

    // 0x180ddc2b3: imul r8, rcx
    r8 = v3105;

    // 0x180ddc2e1: imul r8, rcx
    r8 = v3163;

    // 0x180ddc2f5: mov r9, r12
    r9 = v3069;

    // 0x180ddc2f8: xor r9, rdx
    r9 = v3191;

    // 0x180ddc2ff: mov rcx, r9
    rcx = v3202;

    // 0x180ddc306: mov r8, r9
    r8 = v3202;

    // 0x180ddc31d: mov r10, r12
    r10 = v3069;

    // 0x180ddc320: xor r10, r9
    r10 = v3238;

    // 0x180ddc327: mov rcx, r10
    rcx = v3249;

    // 0x180ddc32e: mov rbx, r10
    rbx = v3249;

    // 0x180ddc343: mov r14, rbx
    r14 = v3289;

    // 0x180ddc350: mov r9, r12
    r9 = v3069;

    // 0x180ddc353: xor r9, rdx
    r9 = v3295;

    // 0x180ddc35a: mov rcx, r9
    rcx = v3306;

    // 0x180ddc361: mov rbx, r9
    rbx = v3306;

    // 0x180ddc38c: mov r9, r12
    r9 = v3069;

    // 0x180ddc38f: xor r9, rdx
    r9 = v3362;

    // 0x180ddc396: mov rcx, r9
    rcx = v3373;

    // 0x180ddc39d: mov rbx, r9
    rbx = v3373;

    // 0x180ddc3e4: mov r10, r12
    r10 = v3069;

    // 0x180ddc3e7: xor r10, r9
    r10 = v3473;

    // 0x180ddc3ee: mov rcx, r10
    rcx = v3484;

    // 0x180ddc3f5: mov r14, r10
    r14 = v3484;

    // 0x180ddc420: mov rcx, qword ptr [rcx + rsi]
    rcx = v2948;

    // 0x180ddc432: mov rsi, qword ptr [rcx + rdi]
    rsi = v2948;

    // 0x180ddc440: mov r14, rcx
    r14 = v3564;

    // 0x180ddc454: mov rbx, rsi
    rbx = v3558;

    // 0x180ddc457: mov r8, rsi
    r8 = v3558;

    // 0x180ddc461: mov rcx, r8
    rcx = v3597;

    // 0x180ddc468: mov rsi, r8
    rsi = v3597;

    // 0x180ddc47f: mov r10, rbx
    r10 = v3586;

    // 0x180ddc489: mov rcx, r10
    rcx = v3644;

    // 0x180ddc490: mov r8, r10
    r8 = v3644;

    // 0x180ddc4b2: mov r9, rbx
    r9 = v3586;

    // 0x180ddc4b5: mov r13, rbx
    r13 = v3586;

    // 0x180ddc4bf: mov rcx, r9
    rcx = v3708;

    // 0x180ddc4c6: mov r10, r9
    r10 = v3708;

    // 0x180ddc4dd: mov r8, rcx
    r8 = v3739;

    // 0x180ddc519: sub rdi, rdx
    rdi = v3821;

    // 0x180ddc520: mov rcx, r8
    rcx = v3746;

    // 0x180ddc533: mov r9, r13
    r9 = v3699;

    // 0x180ddc544: mov rcx, r9
    rcx = v3868;

    // 0x180ddc54b: mov r10, r9
    r10 = v3868;

    // 0x180ddc577: mov r10, rcx
    r10 = v3949;

    // 0x180ddc584: mov r9, r13
    r9 = v3699;

    // 0x180ddc58e: mov rcx, r9
    rcx = v3964;

    // 0x180ddc595: mov rbx, r9
    rbx = v3964;

    // 0x180ddc5ba: add rdi, rdx
    rdi = v3797;

    // 0x180ddc5bd: mov rax, rbx
    rax = v4024;

    // 0x180ddc5c0: sub rax, rdi
    rax = v4050;

    // 0x180ddc5d4: add r9, rdi
    r9 = v4042;

    // 0x180ddc5e1: mov rdi, qword ptr [rbp - 0x30]
    rdi = v3032;

    // 0x180ddc5e5: mov r8, rdi
    r8 = v4084;

    // 0x180ddc5e8: xor r8, rsi
    r8 = t3;

    // 0x180ddc5eb: imul r8, rsi
    r8 = t4;

    // 0x180ddc5ef: mov rcx, r8
    rcx = v4095;

    // 0x180ddc5f2: shr rcx, 0x3c
    rcx = t5;

    // 0x180ddc5f6: mov rax, r8
    rax = v4095;

    // 0x180ddc5f9: shr rax, 0x20
    rax = t6;

    // 0x180ddc5fd: shr rax, cl
    rax = t7;

    // 0x180ddc60a: mov r10, rdi
    r10 = v4084;

    // 0x180ddc60d: mov rbx, rdi
    rbx = v4084;

    // 0x180ddc610: xor r10, rdx
    r10 = t8;

    // 0x180ddc613: imul r10, rdx
    r10 = t9;

    // 0x180ddc617: mov rcx, r10
    rcx = v4137;

    // 0x180ddc61a: shr rcx, 0x3c
    rcx = t10;

    // 0x180ddc61e: mov rdi, r10
    rdi = v4137;

    // 0x180ddc621: shr rdi, 0x20
    rdi = t11;

    // 0x180ddc625: shr rdi, cl
    rdi = t12;

    // 0x180ddc628: xor rax, r8
    rax = t13;

    // 0x180ddc62b: imul rax, rsi
    rax = t14;

    // 0x180ddc62f: xor rdi, r10
    rdi = t15;

    // 0x180ddc632: imul rdi, rdx
    rdi = t16;

    // 0x180ddc636: xor rax, rdi
    rax = t17;

    // 0x180ddc643: xor rsi, rax
    rsi = t18;

    // 0x180ddc650: mov r10, rbx
    r10 = v4128;

    // 0x180ddc653: mov rdx, rbx
    rdx = v4128;

    // 0x180ddc656: xor rdx, rax
    rdx = t19;

    // 0x180ddc659: imul rdx, rax
    rdx = t20;

    // 0x180ddc65d: mov rcx, rdx
    rcx = v4217;

    // 0x180ddc660: shr rcx, 0x3c
    rcx = t21;

    // 0x180ddc664: mov r8, rdx
    r8 = v4217;

    // 0x180ddc667: shr r8, 0x20
    r8 = t22;

    // 0x180ddc66b: shr r8, cl
    r8 = t23;

    // 0x180ddc66e: xor r8, rdx
    r8 = t24;

    // 0x180ddc671: imul r8, rax
    r8 = t25;

    // 0x180ddc675: xor r8, rdi
    r8 = t26;

    // 0x180ddc682: xor rax, r8
    rax = t27;

    // 0x180ddc695: sub r8, r9
    r8 = v4282;

    // 0x180ddc6a6: or rax, rsi
    rax = t28;

    // 0x180ddc6a9: sete al
    rax = t29;

    // 0x180ddc6b6: mov rsi, rbx
    rsi = v4128;

    // 0x180ddc6b9: xor rsi, rdx
    rsi = t30;

    // 0x180ddc6bc: imul rsi, rdx
    rsi = t31;

    // 0x180ddc6c0: mov rcx, rsi
    rcx = v4329;

    // 0x180ddc6c3: shr rcx, 0x3c
    rcx = t32;

    // 0x180ddc6c7: mov rbx, rsi
    rbx = v4329;

    // 0x180ddc6ca: shr rbx, 0x20
    rbx = t33;

    // 0x180ddc6ce: shr rbx, cl
    rbx = t34;

    // 0x180ddc6d1: xor rbx, rsi
    rbx = t35;

    // 0x180ddc6d4: imul rbx, rdx
    rbx = t36;

    // 0x180ddc6d8: and al, r15b
    rax = t37;

    // 0x180ddc6db: xor rbx, rdi
    rbx = t38;

    // 0x180ddc6f0: sete cl
    rcx = t39;

    // 0x180ddc6f8: mov rbx, rcx
    rbx = v4399;

    // 0x180ddc709: mov rdx, r10
    rdx = v4206;

    // 0x180ddc70c: xor rdx, rax
    rdx = t40;

    // 0x180ddc70f: imul rdx, rax
    rdx = t41;

    // 0x180ddc713: mov rcx, rdx
    rcx = v4430;

    // 0x180ddc716: shr rcx, 0x3c
    rcx = t42;

    // 0x180ddc71a: mov rsi, rdx
    rsi = v4430;

    // 0x180ddc71d: shr rsi, 0x20
    rsi = t43;

    // 0x180ddc721: shr rsi, cl
    rsi = t44;

    // 0x180ddc724: xor rsi, rdx
    rsi = t45;

    // 0x180ddc727: imul rsi, rax
    rsi = t46;

    // 0x180ddc72b: xor rsi, rdi
    rsi = t47;

    // 0x180ddc72e: mov rax, rsi
    rax = v4470;

    // 0x180ddc731: sub rax, r9
    rax = v4477;

    // 0x180ddc734: sub rax, r8
    rax = v4479;

    // 0x180ddc741: add r14, rax
    r14 = t48;

    // 0x180ddc785: mov rbx, r12
    rbx = v3069;

    // 0x180ddc788: xor rbx, rdi
    rbx = v4571;

    // 0x180ddc78f: mov rcx, rbx
    rcx = v4582;

    // 0x180ddc796: mov rax, rbx
    rax = v4582;

    // 0x180ddc7aa: mov r15, r12
    r15 = v3069;

    // 0x180ddc7ad: xor r15, rdx
    r15 = v4611;

    // 0x180ddc7b4: mov rcx, r15
    rcx = v4622;

    // 0x180ddc7bb: mov r11, r15
    r11 = v4622;

    // 0x180ddc7ed: mov r11, r12
    r11 = v3069;

    // 0x180ddc7f0: xor r11, rdx
    r11 = v4689;

    // 0x180ddc7f7: mov rcx, r11
    rcx = v4700;

    // 0x180ddc7fe: mov rbx, r11
    rbx = v4700;

    // 0x180ddc82c: xor r12, rdi
    r12 = v4763;

    // 0x180ddc833: mov rcx, r12
    rcx = v4772;

    // 0x180ddc83a: mov r11, r12
    r11 = v4772;

    // 0x180ddc841: shr r11, cl
    r11 = v4787;

    // 0x180ddc85b: mov r11, qword ptr [rbp - 0x68]
    r11 = v2818;

    // 0x180ddc86a: add rdi, r14
    rdi = v4505;

    // 0x180ddc878: mov r15, rdi
    r15 = v4849;

    // 0x180ddc88d: mov r10, rax
    r10 = v4887;

    // 0x180ddc894: sub rdi, r15
    rdi = v4849;

    // 0x180ddc8a1: add rax, rdi
    rax = v4915;

    // 0x180ddc8a4: mov rcx, qword ptr [rbp - 0x50]
    rcx = v2792;

    // 0x180ddc8a8: add r9, rcx
    r9 = v4925;

    // 0x180ddc8ab: add r9, r8
    r9 = v4927;

    // 0x180ddc8ae: add r9, r14
    r9 = v4935;

    // 0x180ddc8b1: add r9, r15
    r9 = v4943;

    // 0x180ddc8c5: add rdx, rax
    rdx = v4961;

    // 0x180ddc8cc: mov rax, qword ptr [rbp - 0x78]
    rax = v3931;

    // 0x180ddc8d4: mov rdx, qword ptr [rbp - 0x60]
    rdx = v2805;

    // 0x180ddc8d8: sub rdx, qword ptr [rbp - 0x40]
    rdx = t49;

    // 0x180ddc902: mov rcx, qword ptr [rbp - 0x48]
    rcx = v3429;

    // 0x180ddc916: mov r15, qword ptr [rbp - 0x38]
    r15 = v3995;

    // 0x180ddc91a: mov r13, r15
    r13 = v5079;

    // 0x180ddc91d: mov rbx, qword ptr [rbp - 0x90]
    rbx = v3803;

    // 0x180ddc924: or r13, rbx
    r13 = v5083;

    // 0x180ddc92b: mov r9, qword ptr [rbp - 0x58]
    r9 = v3006;

    // 0x180ddc932: mov rdx, r9
    rdx = v5098;

    // 0x180ddc935: sub rdx, rax
    rdx = v5106;

    // 0x180ddc945: add r9, rsi
    r9 = t50;

    // 0x180ddc948: mov rsi, qword ptr [rbp - 0x88]
    rsi = v4292;

    // 0x180ddc953: sub r9, rax
    r9 = v5126;

    // 0x180ddc956: sub r9, rdi
    r9 = v5140;

    // 0x180ddc963: add rdx, r9
    rdx = t51;

    // 0x180ddc966: mov rcx, qword ptr [rbp - 0x70]
    rcx = v4399;

    // 0x180ddc96e: or rcx, rsi
    rcx = v5134;

    // 0x180ddc977: mov rsi, qword ptr [rbp - 0x20]
    rsi = v4857;

    // 0x180ddc97b: mov r14, qword ptr [rbp - 0x18]
    r14 = v4887;

    // 0x180ddc97f: or rsi, r14
    rsi = v5195;

    // 0x180ddc982: or rsi, rcx
    rsi = v5172;

    // 0x180ddc989: or rsi, r8
    rsi = v5211;

    // 0x180ddc98c: imul rsi, qword ptr [rbp - 0x10]
    rsi = v5003;

    // 0x180ddc991: add rsi, qword ptr [rbp - 0x40]
    rsi = t52;

    // 0x180ddc995: mov r10, qword ptr [rbp - 0xb0]
    r10 = v2673;

    // 0x180ddc99c: mov r8, qword ptr [rbp - 0x28]
    r8 = v4973;

    // 0x180ddc9a7: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v2988;

    // 0x180ddc9ae: mov r8, qword ptr [rbp - 0xd0]
    r8 = v2975;

    // 0x180ddc9b5: sub rsi, r8
    rsi = t53;

    // 0x180ddc9bc: add rsi, r8
    rsi = v5260;

    // 0x180ddc9c3: mov rsi, qword ptr [rbp - 0x60]
    rsi = v2805;

    // 0x180ddc9c7: mov r8, qword ptr [rbp - 0xc8]
    r8 = v3019;

    // 0x180ddc9ce: sub rsi, r8
    rsi = t54;

    // 0x180ddc9d5: add rsi, r8
    rsi = v5295;

    // 0x180ddc9e9: mov r9, qword ptr [rbp - 0x30]
    r9 = v3032;

    // 0x180ddc9ed: sub rsi, r9
    rsi = t55;

    // 0x180ddc9fa: add r8, rsi
    r8 = t56;

    // 0x180ddca01: add r8, r9
    r8 = v5337;

    // 0x180ddca11: mov rbx, qword ptr [rbp - 0xa8]
    rbx = v3564;

    // 0x180ddca45: add r8, rsi
    r8 = v5441;

    // 0x180ddca48: mov r9, qword ptr [rbp - 0xb8]
    r9 = v2860;

    // 0x180ddca67: mov r8, qword ptr [rbp - 0xd8]
    r8 = v3045;

    // 0x180ddca6e: sub r9, r8
    r9 = t57;

    // 0x180ddca71: add r9, rsi
    r9 = t58;

    // 0x180ddca7e: add rsi, r9
    rsi = t59;

    // 0x180ddca85: add rsi, r8
    rsi = v5477;

    // 0x180ddca99: mov r12, qword ptr [rbp - 0x50]
    r12 = v2792;

    // 0x180ddcaa4: mov r14, rbx
    r14 = v5389;

    // 0x180ddcaa7: lea r8, [r12 + rsi]
    r8 = v5530;

    // 0x180ddcaab: mov rbx, qword ptr [rbp - 0x98]
    rbx = v3699;

    // 0x180ddcad6: sub rbx, r9
    rbx = v5581;

    // 0x180ddcae6: add rsi, r9
    rsi = v5577;

    // 0x180ddcae9: add r9, r8
    r9 = v5546;

    // 0x180ddcaf0: add rsi, r15
    rsi = v5623;

    // 0x180ddcaf3: add r9, r15
    r9 = v5615;

    // 0x180ddcb06: mov r11, qword ptr [rbp - 0x20]
    r11 = v4857;

    // 0x180ddcb0e: add r8, rsi
    r8 = v5645;

    // 0x180ddcb18: mov rsi, qword ptr [rbp - 0x48]
    rsi = v3429;

    // 0x180ddcb1f: add rsi, rax
    rsi = v5688;

    // 0x180ddcb22: add rsi, rdi
    rsi = v5696;

    // 0x180ddcb32: add rax, rdx
    rax = v5714;

    // 0x180ddcb52: mov r9, qword ptr [rbp - 0x58]
    r9 = v3006;

    // 0x180ddcb66: add rdx, rax
    rdx = v5767;

    // 0x180ddcb96: add rsi, rdx
    rsi = v5806;

    // 0x180ddcb9d: sub rdx, rsi
    rdx = v5802;

    // 0x180ddcbaa: add rdi, rdx
    rdi = v5828;

    // 0x180ddcbb1: sub rdx, rdi
    rdx = v5820;

    // 0x180ddcbb4: mov rcx, r11
    rcx = v5661;

    // 0x180ddcbbb: sub rdx, rcx
    rdx = v5842;

    // 0x180ddcbc8: add r8, rdx
    r8 = v5864;

    // 0x180ddcbd0: add rax, r9
    rax = v5755;

    // 0x180ddcbd3: add rax, rsi
    rax = v5878;

    // 0x180ddcbd6: add rax, rdi
    rax = v5886;

    // 0x180ddcbd9: add rax, rcx
    rax = v5894;

    // 0x180ddcbdc: add rax, r8
    rax = v5902;

    // 0x180ddcbf0: mov r12, r10
    r12 = v5232;

    // 0x180ddcbfa: pop rbp
    rbp = v2057;

    // 0x1810faf96: mov rbp, rsp
    rbp = v5951;

    // 0x1810fafa7: mov rax, qword ptr [r12]
    rax = v5234;

    // 0x1810fafb2: mov rdi, qword ptr [r12 + 8]
    rdi = v5224;

    // 0x1810fafbe: mov rax, qword ptr [r12 + 0x38]
    rax = v5274;

    // 0x1810fafca: mov r8, qword ptr [r12 + 0x50]
    r8 = v2234;

    // 0x1810fafd6: mov r10, qword ptr [r12 + 0x198]
    r10 = v5667;

    // 0x1810fafff: mov r14, qword ptr [r12 + 0xc0]
    r14 = v5453;

    // 0x1810fb00e: mov rax, rdx
    rax = v6068;

    // 0x1810fb011: mov r11, rdx
    r11 = v6068;

    // 0x1810fb017: mov rdx, rax
    rdx = v6074;

    // 0x1810fb02a: mov rdx, qword ptr [r12 + 0x78]
    rdx = v5309;

    // 0x1810fb036: imul rsi, r13
    rsi = v6094;

    // 0x1810fb040: mov rdx, qword ptr [r12 + 0x80]
    rdx = v5361;

    // 0x1810fb04f: mov rdx, qword ptr [r12 + 0xc8]
    rdx = v5509;

    // 0x1810fb05e: mov rsi, qword ptr [r12 + 0x120]
    rsi = v2058;

    // 0x1810fb06d: mov rdx, qword ptr [r12 + 0x170]
    rdx = v2411;

    // 0x1810fb0c4: mov rdx, rax
    rdx = v6074;

    // 0x1810fb0d7: imul rsi, r13
    rsi = v6260;

    // 0x1810fb0fc: mov rdx, rax
    rdx = v6074;

    // 0x1810fb10f: imul rsi, r13
    rsi = v6322;

    // 0x1810fb123: mov r12, qword ptr [rdx + rcx]
    r12 = v5997;

    // 0x1810fb134: mov rcx, rax
    rcx = v6074;

    // 0x1810fb171: imul rsi, r13
    rsi = v6375;

    // 0x1810fb189: mov rdi, r11
    rdi = v6072;

    // 0x1810fb19c: imul rdx, r13
    rdx = v6464;

    // 0x1810fb1b0: mov rdi, rax
    rdi = v6074;

    // 0x1810fb1c3: imul r8, r13
    r8 = v6505;

    // 0x1810fb24b: imul rcx, r13
    rcx = v6659;

    // 0x1810fb269: mov r11, r10
    r11 = v6036;

    // 0x1810fb283: mov esi, r12d
    rsi = t60;

    // 0x1810fb286: and esi, r15d
    rsi = t61;

    // 0x1810fb289: lea eax, [r12 + 0x1440]
    rax = t62;

    // 0x1810fb291: and eax, r15d
    rax = t63;

    // 0x1810fb294: mov rcx, r12
    rcx = v6352;

    // 0x1810fb297: shr rcx, 0x18
    rcx = t64;

    // 0x1810fb29b: mov edx, ecx
    rdx = t65;

    // 0x1810fb29d: and edx, r15d
    rdx = t66;

    // 0x1810fb2a2: mov r9d, ecx
    r9 = t67;

    // 0x1810fb2a5: adc r9d, 0
    r9 = t68;

    // 0x1810fb2b7: mov edi, r9d
    rdi = t68;

    // 0x1810fb2ba: shl r9, 0x18
    r9 = t69;

    // 0x1810fb2be: or rax, r9
    rax = t70;

    // 0x1810fb2c1: and edi, r15d
    rdi = t71;

    // 0x1810fb2c4: mov r10, r12
    r10 = v6352;

    // 0x1810fb2ce: shr r10, 0x30
    r10 = t72;

    // 0x1810fb2d4: mov edi, r10d
    rdi = t73;

    // 0x1810fb2d7: adc di, 0
    rdi = t74;

    // 0x1810fb2db: movzx edi, di
    rdi = t75;

    // 0x1810fb2de: shl rdi, 0x30
    rdi = t76;

    // 0x1810fb2ec: and rax, r8
    rax = t77;

    // 0x1810fb2ef: or rax, rdi
    rax = t78;

    // 0x1810fb310: sub r8, rax
    r8 = t79;

    // 0x1810fb31d: add r9, r8
    r9 = t80;

    // 0x1810fb320: imul r9, r13
    r9 = v6930;

    // 0x1810fb345: mov r8, r14
    r8 = v6953;

    // 0x1810fb36e: or r11, rax
    r11 = v6975;

    // 0x1810fb374: mov rax, r14
    rax = v6953;

    // 0x1810fb39a: or r11, rax
    r11 = v7108;

    // 0x1810fb3a7: imul rax, r13
    rax = v7124;

    // 0x1810fb3ab: lea r8d, [r12 + 0x10]
    r8 = t81;

    // 0x1810fb3b5: and r8d, ebx
    r8 = t82;

    // 0x1810fb3bb: adc ecx, 0
    rcx = t83;

    // 0x1810fb3be: mov esi, ecx
    rsi = t83;

    // 0x1810fb3c0: shl rcx, 0x18
    rcx = t84;

    // 0x1810fb3c4: or r8, rcx
    r8 = t85;

    // 0x1810fb3c7: and esi, ebx
    rsi = t86;

    // 0x1810fb3cb: adc r10w, 0
    r10 = t87;

    // 0x1810fb3d5: movzx eax, r10w
    rax = t88;

    // 0x1810fb3d9: shl rax, 0x30
    rax = t89;

    // 0x1810fb3dd: and r8, r15
    r8 = t90;

    // 0x1810fb3e4: sub r8, rdx
    r8 = t91;

    // 0x1810fb3e7: add r8, rax
    r8 = t92;

    // 0x1810fb3f4: mov rsi, rcx
    rsi = v7206;

    // 0x1810fb3f7: mov r10, rcx
    r10 = v7206;

    // 0x1810fb401: mov rcx, rsi
    rcx = v7257;

    // 0x1810fb408: mov rax, rsi
    rax = v7257;

    // 0x1810fb41f: mov r9, r10
    r9 = v7248;

    // 0x1810fb422: mov r11, r10
    r11 = v7248;

    // 0x1810fb42c: mov rcx, r9
    rcx = v7306;

    // 0x1810fb433: mov r10, r9
    r10 = v7306;

    // 0x1810fb46e: mov rsi, r11
    rsi = v7297;

    // 0x1810fb47c: mov rcx, rsi
    rcx = v7408;

    // 0x1810fb483: mov r9, rsi
    r9 = v7408;

    // 0x1810fb4c6: mov rsi, r11
    rsi = v7297;

    // 0x1810fb4d0: mov rcx, rsi
    rcx = v7522;

    // 0x1810fb4d7: mov r9, rsi
    r9 = v7522;

    // 0x1810fb50e: mov r11, rcx
    r11 = v7603;

    // 0x1810fb545: mov r12, r14
    r12 = v6953;

    // 0x1810fb548: mov r10, r14
    r10 = v6953;

    // 0x1810fb54b: xor r10, r9
    r10 = v7651;

    // 0x1810fb552: mov rcx, r10
    rcx = v7664;

    // 0x1810fb559: mov r14, r10
    r14 = v7664;

    // 0x1810fb577: mov r13, r14
    r13 = v7710;

    // 0x1810fb584: mov r9, r12
    r9 = v7653;

    // 0x1810fb587: xor r9, rax
    r9 = v7716;

    // 0x1810fb58e: mov rcx, r9
    rcx = v7727;

    // 0x1810fb595: mov r10, r9
    r10 = v7727;

    // 0x1810fb5aa: mov r14, r11
    r14 = v7610;

    // 0x1810fb5d6: mov r9, r12
    r9 = v7653;

    // 0x1810fb5d9: xor r9, rax
    r9 = v7817;

    // 0x1810fb5e0: mov rcx, r9
    rcx = v7828;

    // 0x1810fb5e7: mov r10, r9
    r10 = v7828;

    // 0x1810fb624: mov r9, r12
    r9 = v7653;

    // 0x1810fb627: xor r9, rax
    r9 = v7914;

    // 0x1810fb62e: mov rcx, r9
    rcx = v7925;

    // 0x1810fb635: mov r10, r9
    r10 = v7925;

    // 0x1810fb679: imul rsi, rax
    rsi = v7695;

    // 0x1810fb680: sub rdi, r8
    rdi = v8049;

    // 0x1810fb690: lea rcx, [r8 + rdx]
    rcx = v8007;

    // 0x1810fb699: mov rdi, qword ptr [rax + rcx]
    rdi = v3931;

    // 0x1810fb69d: mov rax, rdi
    rax = v8081;

    // 0x1810fb6a3: mov r15, rdx
    r15 = v8007;

    // 0x1810fb6aa: mov r8, rax
    r8 = v8095;

    // 0x1810fb6cd: mov r14, qword ptr [rbp - 0xc8]
    r14 = v6984;

    // 0x1810fb6f0: mov rcx, qword ptr [rbp - 0x18]
    rcx = v7063;

    // 0x1810fb70c: mov rax, r15
    rax = v8093;

    // 0x1810fb71c: sub r13, r8
    r13 = v8267;

    // 0x1810fb726: mov rax, rdi
    rax = v8081;

    // 0x1810fb735: mov r9, rdi
    r9 = v8081;

    // 0x1810fb7f1: mov r8, qword ptr [rbp - 0x60]
    r8 = v7653;

    // 0x1810fb821: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v8081;

    // 0x1810fb890: mov rax, qword ptr [rbp - 0x28]
    rax = v8451;

    // 0x1810fb8c4: mov rsi, r10
    rsi = v8936;

    // 0x1810fb8ce: mov rcx, rsi
    rcx = v8972;

    // 0x1810fb8d5: mov r8, rsi
    r8 = v8972;

    // 0x1810fb8f3: mov rsi, r10
    rsi = v8936;

    // 0x1810fb8fd: mov rcx, rsi
    rcx = v9030;

    // 0x1810fb904: mov rdi, rsi
    rdi = v9030;

    // 0x1810fb92f: mov rdi, r10
    rdi = v8936;

    // 0x1810fb939: mov rcx, rdi
    rcx = v9097;

    // 0x1810fb940: mov r11, rdi
    r11 = v9097;

    // 0x1810fb972: mov rcx, r10
    rcx = v9162;

    // 0x1810fb979: mov rdi, r10
    rdi = v9162;

    // 0x1810fb9b2: or rdx, qword ptr [rbp - 0x30]
    rdx = v8027;

    // 0x1810fb9b6: imul rdx, qword ptr [rbp - 0x88]
    rdx = v8248;

    // 0x1810fb9c8: mov r8, qword ptr [rbp - 8]
    r8 = v7297;

    // 0x1810fb9cc: mov rdi, r8
    rdi = v9283;

    // 0x1810fb9d6: mov rcx, rdi
    rcx = v9294;

    // 0x1810fb9dd: mov rax, rdi
    rax = v9294;

    // 0x1810fb9fb: mov rdi, r8
    rdi = v9283;

    // 0x1810fba05: mov rcx, rdi
    rcx = v9353;

    // 0x1810fba0c: mov r8, rdi
    r8 = v9353;

    // 0x1810fba3a: mov r12, qword ptr [rbp - 0x68]
    r12 = v6064;

    // 0x1810fba42: mov r15, qword ptr [rbp - 0xa0]
    r15 = v6066;

    // 0x1810fba64: mov rdi, r15
    rdi = v9425;

    // 0x1810fba75: mov rsi, r13
    rsi = v9411;

    // 0x1810fbaa0: mov r11, r15
    r11 = v9425;

    // 0x1810fbaa7: mov r14, r13
    r14 = v9411;

    // 0x1810fbb04: mov r13, qword ptr [rbp - 0x58]
    r13 = v7610;

    // 0x1810fbb1a: sub r15, rcx
    r15 = v9726;

    // 0x1810fbb1d: imul r15, r12
    r15 = v9734;

    // 0x1810fbb42: mov rcx, qword ptr [rbp - 0x10]
    rcx = v8095;

    // 0x1810fbb46: lea rcx, [rcx + rbx]
    rcx = v9679;

    // 0x1810fbb4a: mov rdx, qword ptr [rdx + rcx]
    rdx = v3931;

    // 0x1810fbb6d: mov rdi, rdx
    rdi = v9817;

    // 0x1810fbb77: mov rcx, rdi
    rcx = v9872;

    // 0x1810fbb7e: mov rsi, rdi
    rsi = v9872;

    // 0x1810fbb92: mov r10, rdx
    r10 = v9817;

    // 0x1810fbb95: mov r9, rdx
    r9 = v9817;

    // 0x1810fbb9f: mov rcx, r10
    rcx = v9914;

    // 0x1810fbba6: mov rdx, r10
    rdx = v9914;

    // 0x1810fbbd8: mov rdi, r9
    rdi = v9905;

    // 0x1810fbbe2: mov rcx, rdi
    rcx = v9993;

    // 0x1810fbbe9: mov r8, rdi
    r8 = v9993;

    // 0x1810fbc14: mov r8, r9
    r8 = v9905;

    // 0x1810fbc22: mov rcx, r8
    rcx = v10071;

    // 0x1810fbc29: mov r10, r8
    r10 = v10071;

    // 0x1810fbc5d: mov r8, r9
    r8 = v9905;

    // 0x1810fbc67: mov rcx, r8
    rcx = v10154;

    // 0x1810fbc6e: mov r10, r8
    r10 = v10154;

    // 0x1810fbc99: mov rdx, rcx
    rdx = v10215;

    // 0x1810fbca6: mov r8, qword ptr [rbp - 8]
    r8 = v7297;

    // 0x1810fbcb1: mov rcx, r8
    rcx = v10235;

    // 0x1810fbcb8: mov rdi, r8
    rdi = v10235;

    // 0x1810fbcd1: sub rdi, rdx
    rdi = v10279;

    // 0x1810fbcd4: mov r12, rdx
    r12 = v10264;

    // 0x1810fbcf2: mov r11, qword ptr [rbp - 0xd8]
    r11 = v6174;

    // 0x1810fbcf9: mov rsi, r11
    rsi = v10319;

    // 0x1810fbcfc: xor rsi, rax
    rsi = v10317;

    // 0x1810fbd03: mov rcx, rsi
    rcx = v10330;

    // 0x1810fbd0a: mov rdi, rsi
    rdi = v10330;

    // 0x1810fbd11: shr rdi, cl
    rdi = v10345;

    // 0x1810fbd21: mov r10, r11
    r10 = v10319;

    // 0x1810fbd24: xor r10, r8
    r10 = v10366;

    // 0x1810fbd2b: mov rcx, r10
    rcx = v10377;

    // 0x1810fbd32: mov rsi, r10
    rsi = v10377;

    // 0x1810fbd55: mov rax, qword ptr [rbp - 0x70]
    rax = v6036;

    // 0x1810fbd5b: mov r14, qword ptr [rbp - 0x68]
    r14 = v6064;

    // 0x1810fbd66: sub r12, r15
    r12 = v10421;

    // 0x1810fbd73: add rax, r12
    rax = v10476;

    // 0x1810fbd76: mov rbx, rax
    rbx = v10478;

    // 0x1810fbd79: imul rbx, rcx
    rbx = v10486;

    // 0x1810fbd7d: add r15, rbx
    r15 = v10488;

    // 0x1810fbda2: mov r10, r11
    r10 = v10319;

    // 0x1810fbda5: mov r8, r11
    r8 = v10319;

    // 0x1810fbda8: xor r10, rdi
    r10 = v10533;

    // 0x1810fbdaf: mov rcx, r10
    rcx = v10546;

    // 0x1810fbdb6: mov r11, r10
    r11 = v10546;

    // 0x1810fbdbd: shr r11, cl
    r11 = v10561;

    // 0x1810fbded: mov r10, r8
    r10 = v10537;

    // 0x1810fbdf0: xor r10, r9
    r10 = v10619;

    // 0x1810fbdf7: mov rcx, r10
    rcx = v10630;

    // 0x1810fbdfe: mov r11, r10
    r11 = v10630;

    // 0x1810fbe08: mov rcx, qword ptr [rbp - 0x80]
    rcx = v9709;

    // 0x1810fbe10: add rcx, rdx
    rcx = v10661;

    // 0x1810fbe13: mov rdx, qword ptr [rbp - 0x28]
    rdx = v9742;

    // 0x1810fbe17: mov r13, qword ptr [rbp - 0x10]
    r13 = v9843;

    // 0x1810fbe32: mov r10, r14
    r10 = v10448;

    // 0x1810fbe5d: xor r8, rdi
    r8 = v10752;

    // 0x1810fbe64: mov rcx, r8
    rcx = v10761;

    // 0x1810fbe6b: mov r11, r8
    r11 = v10761;

    // 0x1810fbe83: add r12, r11
    r12 = v10801;

    // 0x1810fbea3: mov r8, qword ptr [rbp - 0x60]
    r8 = v7653;

    // 0x1810fbea7: xor r8, rdi
    r8 = v10853;

    // 0x1810fbeae: mov rcx, r8
    rcx = v10864;

    // 0x1810fbeb5: mov rdx, r8
    rdx = v10864;

    // 0x1810fbeca: mov rdi, qword ptr [rbp - 8]
    rdi = v10264;

    // 0x1810fbece: sub rdx, rdi
    rdx = v10904;

    // 0x1810fbed8: mov rcx, qword ptr [rbp - 0x108]
    rcx = v5984;

    // 0x1810fbedf: add rdi, rcx
    rdi = v10932;

    // 0x1810fbee6: mov rcx, rdx
    rcx = v10913;

    // 0x1810fbefb: add rdx, rsi
    rdx = v10963;

    // 0x1810fbefe: sub rax, rsi
    rax = v10845;

    // 0x1810fbf01: sub rcx, rsi
    rcx = v10955;

    // 0x1810fbf04: mov rsi, qword ptr [rbp - 0x50]
    rsi = v9257;

    // 0x1810fbf0a: mov rsi, r10
    rsi = v10715;

    // 0x1810fbf17: mov r9, rdi
    r9 = v11015;

    // 0x1810fbf1e: add rdx, rax
    rdx = v10978;

    // 0x1810fbf21: sub rcx, rax
    rcx = v10994;

    // 0x1810fbf31: mov rax, qword ptr [rbp - 0x30]
    rax = v8027;

    // 0x1810fbf37: imul rdi, rax
    rdi = v11052;

    // 0x1810fbf3b: mov rsi, rax
    rsi = v11062;

    // 0x1810fbf49: mov rax, qword ptr [rbp - 0xa8]
    rax = v5997;

    // 0x1810fbf50: mov rcx, qword ptr [rbp - 0x138]
    rcx = v6352;

    // 0x1810fbf57: sub rax, rcx
    rax = t93;

    // 0x1810fbf5a: mov rdx, r11
    rdx = v10967;

    // 0x1810fbf61: mov r14, qword ptr [rbp - 0x18]
    r14 = v10450;

    // 0x1810fbf65: or rdx, r14
    rdx = v11130;

    // 0x1810fbf72: or rdx, r9
    rdx = v11150;

    // 0x1810fbf7c: imul rax, rdx
    rax = v11109;

    // 0x1810fbf80: add rax, rcx
    rax = t94;

    // 0x1810fbf8a: mov r12d, dword ptr [rbp - 0x100]
    r12 = t95;

    // 0x1810fbf91: mov r9, qword ptr [rbp - 0xe8]
    r9 = v6010;

    // 0x1810fbf98: sub r12, r9
    r12 = t96;

    // 0x1810fbfa0: mov r15, qword ptr [rbp - 0x20]
    r15 = v9905;

    // 0x1810fbfe0: mov rdi, rsi
    rdi = v11309;

    // 0x1810fbfe7: or rdx, rdi
    rdx = v11266;

    // 0x1810fc022: lea rdi, [r12 + r9]
    rdi = v11201;

    // 0x1810fc026: sub rdx, rdi
    rdx = t97;

    // 0x1810fc029: add rdx, rsi
    rdx = v11442;

    // 0x1810fc02c: imul rdx, r14
    rdx = v11450;

    // 0x1810fc030: add r12, rdx
    r12 = v11458;

    // 0x1810fc033: neg r12
    r12 = t98;

    // 0x1810fc036: mov rcx, r12
    rcx = v11470;

    // 0x1810fc03d: lea rbx, [rdi + rdx]
    rbx = t99;

    // 0x1810fc041: add rbx, rcx
    rbx = v11484;

    // 0x1810fc044: mov rsi, qword ptr [rbp - 0x60]
    rsi = v7653;

    // 0x1810fc07f: mov r11, r8
    r11 = v11589;

    // 0x1810fc086: or rax, r11
    rax = v11599;

    // 0x1810fc0c3: or rax, r8
    rax = v11697;

    // 0x1810fc0c6: sub rax, rdi
    rax = t100;

    // 0x1810fc0c9: sub rax, rdx
    rax = t101;

    // 0x1810fc0cc: sub rax, rcx
    rax = v11726;

    // 0x1810fc0cf: sub r12, rcx
    r12 = v11470;

    // 0x1810fc0d7: add rbx, rax
    rbx = v11486;

    // 0x1810fc0da: sub r12, rax
    r12 = v11742;

    // 0x1810fc0dd: imul r12, qword ptr [rbp - 0x30]
    r12 = v11762;

    // 0x1810fc0e2: add r12, rbx
    r12 = t102;

    // 0x1810fc0f3: mov r13, qword ptr [rbp - 0xf8]
    r13 = v6102;

    // 0x1810fc0fa: sub rax, r13
    rax = t103;

    // 0x1810fc107: add rbx, rax
    rbx = t104;

    // 0x1810fc114: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v6161;

    // 0x1810fc11b: mov ecx, esi
    rcx = t105;

    // 0x1810fc11d: and ecx, eax
    rcx = t106;

    // 0x1810fc11f: add ecx, ecx
    rcx = t107;

    // 0x1810fc121: lea edx, [rsi + rax]
    rdx = t108;

    // 0x1810fc124: and edx, r9d
    rdx = t109;

    // 0x1810fc127: neg ecx
    rcx = t110;

    // 0x1810fc129: lea r15d, [rsi + rcx]
    r15 = t111;

    // 0x1810fc12d: add r15d, 0x34abf6
    r15 = t112;

    // 0x1810fc134: and r15d, r9d
    r15 = t113;

    // 0x1810fc137: mov rdi, rsi
    rdi = v11817;

    // 0x1810fc13a: shr rdi, 0x18
    rdi = t114;

    // 0x1810fc13e: mov rcx, rsi
    rcx = v11817;

    // 0x1810fc141: shr rcx, 0x17
    rcx = t115;

    // 0x1810fc145: and ecx, 0xffdda9f8
    rcx = t116;

    // 0x1810fc150: setb r10b
    r10 = t117;

    // 0x1810fc15a: seta r11b
    r11 = t118;

    // 0x1810fc15e: add edi, r10d
    rdi = t119;

    // 0x1810fc166: lea edx, [rdi + rax]
    rdx = t120;

    // 0x1810fc169: mov r8d, edx
    r8 = t120;

    // 0x1810fc16c: sub edx, ecx
    rdx = t121;

    // 0x1810fc16e: sub edx, r11d
    rdx = t122;

    // 0x1810fc171: mov r9d, edx
    r9 = t122;

    // 0x1810fc174: shl rdx, 0x18
    rdx = t123;

    // 0x1810fc178: or r15, rdx
    r15 = t124;

    // 0x1810fc180: and r8d, edx
    r8 = t125;

    // 0x1810fc183: and r9d, edx
    r9 = t126;

    // 0x1810fc186: mov r14, rsi
    r14 = v11817;

    // 0x1810fc189: shr r14, 0x30
    r14 = t127;

    // 0x1810fc18d: shr rsi, 0x2f
    rsi = t128;

    // 0x1810fc191: and esi, 0x4106
    rsi = t129;

    // 0x1810fc19c: setb dl
    rdx = t130;

    // 0x1810fc1a7: sete al
    rax = t131;

    // 0x1810fc1aa: and eax, r10d
    rax = t132;

    // 0x1810fc1ad: or eax, edx
    rax = t133;

    // 0x1810fc1b4: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v5936;

    // 0x1810fc1bb: mov r8, qword ptr [rbp - 0x48]
    r8 = v11086;

    // 0x1810fc1c2: mov r8, qword ptr [rbp - 0xa8]
    r8 = v11179;

    // 0x1810fc1d1: mov r8, rdi
    r8 = v12095;

    // 0x1810fc1d4: seta dl
    rdx = t134;

    // 0x1810fc1d7: or ecx, r11d
    rcx = t135;

    // 0x1810fc1da: neg ecx
    rcx = t136;

    // 0x1810fc1e4: sete dil
    rdi = t137;

    // 0x1810fc1e8: and edi, r11d
    rdi = t138;

    // 0x1810fc1eb: or edi, edx
    rdi = t139;

    // 0x1810fc1ed: or edi, esi
    rdi = t140;

    // 0x1810fc1ef: add eax, r14d
    rax = t141;

    // 0x1810fc1f2: sub eax, edi
    rax = t142;

    // 0x1810fc1f4: add eax, 0xffffa083
    rax = t143;

    // 0x1810fc1f9: shl rax, 0x30
    rax = t144;

    // 0x1810fc207: and r15, r10
    r15 = t145;

    // 0x1810fc20a: or r15, rax
    r15 = t146;

    // 0x1810fc20d: mov rax, r15
    rax = v12238;

    // 0x1810fc210: sub rax, r13
    rax = t147;

    // 0x1810fc213: sub rax, rbx
    rax = v12247;

    // 0x1810fc216: mov rcx, rax
    rcx = v12255;

    // 0x1810fc219: mov r12, qword ptr [rbp - 0x18]
    r12 = v10450;

    // 0x1810fc21d: imul rcx, r12
    rcx = v12263;

    // 0x1810fc221: add rbx, rcx
    rbx = v12267;

    // 0x1810fc224: sub rax, rcx
    rax = t148;

    // 0x1810fc227: lea rcx, [rbx + r13]
    rcx = t149;

    // 0x1810fc22b: neg rbx
    rbx = t150;

    // 0x1810fc22e: mov rdx, rbx
    rdx = v12289;

    // 0x1810fc231: mov r13, qword ptr [rbp - 0x10]
    r13 = v10967;

    // 0x1810fc239: add rcx, rdx
    rcx = v12287;

    // 0x1810fc23c: sub rax, rdx
    rax = v12279;

    // 0x1810fc23f: sub rbx, rdx
    rbx = v12289;

    // 0x1810fc242: mov rdi, qword ptr [rbp - 8]
    rdi = v11015;

    // 0x1810fc24a: add rcx, rax
    rcx = v12305;

    // 0x1810fc24d: sub rbx, rax
    rbx = v12321;

    // 0x1810fc250: mov r14, qword ptr [rbp - 0x30]
    r14 = v11062;

    // 0x1810fc254: imul rbx, r14
    rbx = v12343;

    // 0x1810fc258: add rbx, rcx
    rbx = t151;

    // 0x1810fc25f: mov r9, qword ptr [rbp - 0x128]
    r9 = v8723;

    // 0x1810fc272: mov r11, qword ptr [rbp - 0x60]
    r11 = v7653;

    // 0x1810fc276: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v8081;

    // 0x1810fc27d: sub rsi, r11
    rsi = v12397;

    // 0x1810fc280: mov rbx, qword ptr [rbp - 0x58]
    rbx = v7610;

    // 0x1810fc288: add rsi, r11
    rsi = v12395;

    // 0x1810fc294: mov r8, qword ptr [rbp - 0x98]
    r8 = v8789;

    // 0x1810fc29f: mov rdx, rcx
    rdx = v12440;

    // 0x1810fc2b6: mov rcx, qword ptr [rbp - 0x90]
    rcx = v8885;

    // 0x1810fc2c6: sub r9, rsi
    r9 = v12498;

    // 0x1810fc2cc: mov rax, r8
    rax = v12438;

    // 0x1810fc2d3: mov r8, qword ptr [rbp - 0x130]
    r8 = v8746;

    // 0x1810fc2dd: mov rax, rcx
    rax = v12481;

    // 0x1810fc2e7: sub r8, rsi
    r8 = v12548;

    // 0x1810fc2ed: mov rdx, r9
    rdx = v12513;

    // 0x1810fc2f0: imul rdx, r12
    rdx = v12571;

    // 0x1810fc2f4: mov r9, qword ptr [rbp - 0x148]
    r9 = v6135;

    // 0x1810fc2fb: mov rax, r9
    rax = v12577;

    // 0x1810fc2fe: sub rax, rsi
    rax = v12579;

    // 0x1810fc301: lea rcx, [rsi + rdx]
    rcx = v12573;

    // 0x1810fc305: sub rax, rdx
    rax = t152;

    // 0x1810fc30b: mov rdx, rax
    rdx = v12591;

    // 0x1810fc312: add rcx, rdx
    rcx = v12589;

    // 0x1810fc315: sub r8, rdx
    r8 = v12599;

    // 0x1810fc318: sub rax, rdx
    rax = v12591;

    // 0x1810fc31f: add rcx, r8
    rcx = v12613;

    // 0x1810fc322: sub rax, r8
    rax = v12629;

    // 0x1810fc325: imul rax, r14
    rax = v12649;

    // 0x1810fc329: add rax, rcx
    rax = t153;

    // 0x1810fc32c: mov r12, qword ptr [rbp - 0xd0]
    r12 = v5936;

    // 0x1810fc345: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v6066;

    // 0x1810fc37d: sub rdx, rcx
    rdx = v12698;

    // 0x1810fc383: imul rdx, qword ptr [rbp - 0x110]
    rdx = v12724;

    // 0x1810fc38b: add rcx, rax
    rcx = v12686;

    // 0x1810fc3a6: mov r8, qword ptr [rbp - 0xe8]
    r8 = v6010;

    // 0x1810fc3ad: mov rax, r8
    rax = v12773;

    // 0x1810fc3b0: shr rax, 0x30
    rax = t154;

    // 0x1810fc3b4: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v6102;

    // 0x1810fc3bb: shl edx, 0xc
    rdx = t155;

    // 0x1810fc3be: lea ecx, [rdx + rax]
    rcx = t156;

    // 0x1810fc3c1: and edx, eax
    rdx = t157;

    // 0x1810fc3c3: sub ecx, edx
    rcx = t158;

    // 0x1810fc3c5: and r8, r10
    r8 = t159;

    // 0x1810fc3c8: shl rcx, 0x30
    rcx = t160;

    // 0x1810fc3cc: or r8, rcx
    r8 = t161;

    // 0x1810fc3d9: mov rcx, qword ptr [rbp - 0x70]
    rcx = v6036;

    // 0x1810fc3e0: mov rdx, r8
    rdx = v12828;

    // 0x1810fc3e3: mov r10, qword ptr [rbp - 0x100]
    r10 = v6148;

    // 0x1810fc3ea: sub rdx, r10
    rdx = t162;

    // 0x1810fc3f7: mov rsi, qword ptr [rbp - 0x20]
    rsi = v9905;

    // 0x1810fc3fe: add r10, rdx
    r10 = v12848;

    // 0x1810fc401: sub rsi, r10
    rsi = t163;

    // 0x1810fc404: mov r13, qword ptr [rbp - 0x18]
    r13 = v10450;

    // 0x1810fc408: imul rsi, r13
    rsi = v12894;

    // 0x1810fc40c: add rdx, rsi
    rdx = v12904;

    // 0x1810fc40f: mov rdi, r11
    rdi = v12395;

    // 0x1810fc415: sub rdi, r10
    rdi = t164;

    // 0x1810fc418: sub rdi, rsi
    rdi = t165;

    // 0x1810fc41b: mov rcx, r11
    rcx = v12395;

    // 0x1810fc41e: sub rcx, r10
    rcx = t164;

    // 0x1810fc421: sub rcx, rsi
    rcx = t166;

    // 0x1810fc424: add rsi, r10
    rsi = t167;

    // 0x1810fc427: neg rdx
    rdx = t168;

    // 0x1810fc42a: mov r10, qword ptr [rbp - 0x10]
    r10 = v10967;

    // 0x1810fc432: sub rdi, rdx
    rdi = v12933;

    // 0x1810fc435: sub rcx, rdx
    rcx = v12951;

    // 0x1810fc438: add rsi, rdx
    rsi = v12959;

    // 0x1810fc43b: mov r11, qword ptr [rbp - 8]
    r11 = v11015;

    // 0x1810fc443: sub rcx, rdi
    rcx = v12989;

    // 0x1810fc446: add rsi, rdi
    rsi = v12997;

    // 0x1810fc449: imul rcx, r14
    rcx = v13011;

    // 0x1810fc44d: add rsi, rcx
    rsi = t169;

    // 0x1810fc458: sub r15, r9
    r15 = t170;

    // 0x1810fc45b: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v6161;

    // 0x1810fc462: sub rsi, r9
    rsi = t171;

    // 0x1810fc465: mov rdx, r9
    rdx = v12577;

    // 0x1810fc468: mov rcx, r15
    rcx = v13050;

    // 0x1810fc46b: mov r9, r13
    r9 = v12902;

    // 0x1810fc46e: imul rcx, r13
    rcx = v13070;

    // 0x1810fc472: add rdx, rcx
    rdx = t172;

    // 0x1810fc475: sub rsi, rcx
    rsi = t173;

    // 0x1810fc478: sub r15, rcx
    r15 = t174;

    // 0x1810fc47b: mov rcx, rsi
    rcx = v13086;

    // 0x1810fc482: add rdx, rcx
    rdx = v13078;

    // 0x1810fc485: sub r15, rcx
    r15 = v13094;

    // 0x1810fc488: sub rsi, rcx
    rsi = v13086;

    // 0x1810fc48f: add rdx, r15
    rdx = v13108;

    // 0x1810fc492: sub rsi, r15
    rsi = v13124;

    // 0x1810fc495: imul rsi, r14
    rsi = v13144;

    // 0x1810fc499: add rsi, rdx
    rsi = t175;

    // 0x1810fc4a4: mov rdx, r8
    rdx = v12828;

    // 0x1810fc4a7: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v6174;

    // 0x1810fc4ae: sub rdx, rsi
    rdx = v13175;

    // 0x1810fc4b5: mov r8, rbx
    r8 = v12407;

    // 0x1810fc4b8: sub rax, rsi
    rax = v12839;

    // 0x1810fc4bb: sub rax, rdx
    rax = v13193;

    // 0x1810fc4cb: mov rax, rcx
    rax = v13211;

    // 0x1810fc4ce: imul rax, r13
    rax = v13219;

    // 0x1810fc4d2: add rdx, rax
    rdx = v13221;

    // 0x1810fc4d8: add rsi, rdx
    rsi = v13225;

    // 0x1810fc4de: mov rax, rdx
    rax = v13249;

    // 0x1810fc4e5: add rsi, rax
    rsi = v13241;

    // 0x1810fc4e8: sub rcx, rax
    rcx = v13233;

    // 0x1810fc4eb: sub rdx, rax
    rdx = v13249;

    // 0x1810fc4f2: add rsi, rcx
    rsi = v13263;

    // 0x1810fc4f5: sub rdx, rcx
    rdx = v13279;

    // 0x1810fc4f8: imul rdx, r14
    rdx = v13299;

    // 0x1810fc4ff: mov rsi, rdx
    rsi = v13311;

    // 0x1810fc502: mov rdx, qword ptr [rbp - 0x178]
    rdx = v6200;

    // 0x1810fc51a: mov rdi, qword ptr [rbp - 0x180]
    rdi = v6187;

    // 0x1810fc543: mov r15, qword ptr [rbp - 0x68]
    r15 = v6064;

    // 0x1810fc56a: mov rdx, qword ptr [rbp - 0x50]
    rdx = v9257;

    // 0x1810fc573: imul rdi, rdx
    rdi = v13353;

    // 0x1810fc577: mov rax, rdx
    rax = v13438;

    // 0x1810fc57a: mul rcx
    rax = v13345;

    // 0x1810fc57d: add rdx, rdi
    rdx = v13445;

    // 0x1810fc5a6: mov rax, qword ptr [rbp - 0x140]
    rax = v7586;

    // 0x1810fc5b4: mov rcx, qword ptr [rbp - 0x150]
    rcx = v7482;

    // 0x1810fc5c2: or rcx, rax
    rcx = v13524;

    // 0x1810fc5c5: mov rax, qword ptr [rbp - 0x188]
    rax = v6213;

    // 0x1810fc5cc: mov rdx, qword ptr [rbp - 0x20]
    rdx = v9905;

    // 0x1810fc5d3: or rcx, r14
    rcx = v13531;

    // 0x1810fc5d6: or rcx, r11
    rcx = v13550;

    // 0x1810fc5d9: imul rcx, rax
    rcx = v13542;

    // 0x1810fc5e8: mov rsi, qword ptr [rbp - 0x108]
    rsi = v5984;

    // 0x1810fc5ef: mov rcx, qword ptr [rbp - 0x88]
    rcx = v10421;

    // 0x1810fc60a: mov rdx, qword ptr [rbp - 0x120]
    rdx = v10913;

    // 0x1810fc611: sub rdx, rax
    rdx = v13613;

    // 0x1810fc621: add rax, qword ptr [rbp - 0x80]
    rax = v10934;

    // 0x1810fc632: imul rcx, r14
    rcx = v13625;

    // 0x1810fc680: lea rsi, [rdx + rcx]
    rsi = v13715;

    // 0x1810fc684: imul rsi, r13
    rsi = v13717;

    // 0x1810fc69c: sub rdx, rdi
    rdx = v13723;

    // 0x1810fc6a6: sub rdx, rcx
    rdx = v13745;

    // 0x1810fc6b6: imul r8, r14
    r8 = v13775;

    // 0x1810fc6ba: add rax, qword ptr [rbp - 0x190]
    rax = v6023;

    // 0x1810fc6c4: add rax, rdi
    rax = v13795;

    // 0x1810fc6c7: add rax, rcx
    rax = v13803;

    // 0x1810fc6e5: pop rbp
    rbp = v5946;

    // 0x180ddc15c: mov rbp, rsp
    rbp = v13858;

    // 0x180ddc166: mov rax, qword ptr [r12]
    rax = v12097;

    // 0x180ddc16e: mov rax, qword ptr [r12 + 8]
    rax = v12110;

    // 0x180ddc177: mov r11, qword ptr [r12 + 0x198]
    r11 = v13655;

    // 0x180ddc1af: mov r9, qword ptr [r12 + 0xc0]
    r9 = v12754;

    // 0x180ddc1da: mov rdi, rdx
    rdi = v13977;

    // 0x180ddc1f4: add rsi, r8
    rsi = v14009;

    // 0x180ddc22b: mov rdi, qword ptr [r12 + 0x38]
    rdi = v11774;

    // 0x180ddc237: xor r10, qword ptr [r12 + 0x120]
    r10 = t176;

    // 0x180ddc246: mov rdi, qword ptr [r12 + 0x50]
    rdi = v2234;

    // 0x180ddc24f: mov rdi, qword ptr [r12 + 0x78]
    rdi = v12357;

    // 0x180ddc25b: mov rdi, qword ptr [r12 + 0x80]
    rdi = v12661;

    // 0x180ddc267: mov rdi, qword ptr [r12 + 0xc8]
    rdi = v13031;

    // 0x180ddc27d: mov r12, qword ptr [r12 + 0x170]
    r12 = v13319;

    // 0x180ddc2a0: mov rdi, rdx
    rdi = v13977;

    // 0x180ddc2c1: add rsi, r8
    rsi = v14216;

    // 0x180ddc2e8: add rdi, r8
    rdi = v14263;

    // 0x180ddc2f5: mov r9, r12
    r9 = v14157;

    // 0x180ddc2f8: xor r9, rdx
    r9 = v14279;

    // 0x180ddc2ff: mov rcx, r9
    rcx = v14290;

    // 0x180ddc306: mov r8, r9
    r8 = v14290;

    // 0x180ddc31d: mov r10, r12
    r10 = v14157;

    // 0x180ddc320: xor r10, r9
    r10 = v14326;

    // 0x180ddc327: mov rcx, r10
    rcx = v14337;

    // 0x180ddc32e: mov rbx, r10
    rbx = v14337;

    // 0x180ddc343: mov r14, rbx
    r14 = v14377;

    // 0x180ddc350: mov r9, r12
    r9 = v14157;

    // 0x180ddc353: xor r9, rdx
    r9 = v14383;

    // 0x180ddc35a: mov rcx, r9
    rcx = v14394;

    // 0x180ddc361: mov rbx, r9
    rbx = v14394;

    // 0x180ddc38c: mov r9, r12
    r9 = v14157;

    // 0x180ddc38f: xor r9, rdx
    r9 = v14450;

    // 0x180ddc396: mov rcx, r9
    rcx = v14461;

    // 0x180ddc39d: mov rbx, r9
    rbx = v14461;

    // 0x180ddc3e4: mov r10, r12
    r10 = v14157;

    // 0x180ddc3e7: xor r10, r9
    r10 = v14561;

    // 0x180ddc3ee: mov rcx, r10
    rcx = v14572;

    // 0x180ddc3f5: mov r14, r10
    r14 = v14572;

    // 0x180ddc440: mov r14, rcx
    r14 = v14652;

    // 0x180ddc454: mov rbx, rsi
    rbx = v14646;

    // 0x180ddc457: mov r8, rsi
    r8 = v14646;

    // 0x180ddc45a: xor r8, rdi
    r8 = v14672;

    // 0x180ddc461: mov rcx, r8
    rcx = v14685;

    // 0x180ddc468: mov rsi, r8
    rsi = v14685;

    // 0x180ddc47f: mov r10, rbx
    r10 = v14674;

    // 0x180ddc482: xor r10, r9
    r10 = v14721;

    // 0x180ddc489: mov rcx, r10
    rcx = v14732;

    // 0x180ddc490: mov r8, r10
    r8 = v14732;

    // 0x180ddc4b2: mov r9, rbx
    r9 = v14674;

    // 0x180ddc4b5: mov r13, rbx
    r13 = v14674;

    // 0x180ddc4b8: xor r9, rdi
    r9 = v14783;

    // 0x180ddc4bf: mov rcx, r9
    rcx = v14796;

    // 0x180ddc4c6: mov r10, r9
    r10 = v14796;

    // 0x180ddc4dd: mov r8, rcx
    r8 = v14827;

    // 0x180ddc519: sub rdi, rdx
    rdi = v14909;

    // 0x180ddc51c: imul rdi, rcx
    rdi = v14911;

    // 0x180ddc520: mov rcx, r8
    rcx = v14834;

    // 0x180ddc533: mov r9, r13
    r9 = v14787;

    // 0x180ddc53d: xor r9, r8
    r9 = v14934;

    // 0x180ddc544: mov rcx, r9
    rcx = v14956;

    // 0x180ddc54b: mov r10, r9
    r10 = v14956;

    // 0x180ddc577: mov r10, rcx
    r10 = v15037;

    // 0x180ddc584: mov r9, r13
    r9 = v14787;

    // 0x180ddc587: xor r9, r8
    r9 = v15041;

    // 0x180ddc58e: mov rcx, r9
    rcx = v15052;

    // 0x180ddc595: mov rbx, r9
    rbx = v15052;

    // 0x180ddc5ba: add rdi, rdx
    rdi = v14919;

    // 0x180ddc5bd: mov rax, rbx
    rax = v15112;

    // 0x180ddc5d4: add r9, rdi
    r9 = v15130;

    // 0x180ddc5e1: mov rdi, qword ptr [rbp - 0x30]
    rdi = v14120;

    // 0x180ddc5e5: mov r8, rdi
    r8 = v15172;

    // 0x180ddc5e8: xor r8, rsi
    r8 = t177;

    // 0x180ddc5eb: imul r8, rsi
    r8 = t178;

    // 0x180ddc5ef: mov rcx, r8
    rcx = v15183;

    // 0x180ddc5f2: shr rcx, 0x3c
    rcx = t179;

    // 0x180ddc5f6: mov rax, r8
    rax = v15183;

    // 0x180ddc5f9: shr rax, 0x20
    rax = t180;

    // 0x180ddc5fd: shr rax, cl
    rax = t181;

    // 0x180ddc60a: mov r10, rdi
    r10 = v15172;

    // 0x180ddc60d: mov rbx, rdi
    rbx = v15172;

    // 0x180ddc610: xor r10, rdx
    r10 = t182;

    // 0x180ddc613: imul r10, rdx
    r10 = t183;

    // 0x180ddc617: mov rcx, r10
    rcx = v15225;

    // 0x180ddc61a: shr rcx, 0x3c
    rcx = t184;

    // 0x180ddc61e: mov rdi, r10
    rdi = v15225;

    // 0x180ddc621: shr rdi, 0x20
    rdi = t185;

    // 0x180ddc625: shr rdi, cl
    rdi = t186;

    // 0x180ddc628: xor rax, r8
    rax = t187;

    // 0x180ddc62b: imul rax, rsi
    rax = t188;

    // 0x180ddc62f: xor rdi, r10
    rdi = t189;

    // 0x180ddc632: imul rdi, rdx
    rdi = t190;

    // 0x180ddc636: xor rax, rdi
    rax = t191;

    // 0x180ddc643: xor rsi, rax
    rsi = t192;

    // 0x180ddc650: mov r10, rbx
    r10 = v15216;

    // 0x180ddc653: mov rdx, rbx
    rdx = v15216;

    // 0x180ddc656: xor rdx, rax
    rdx = t193;

    // 0x180ddc659: imul rdx, rax
    rdx = t194;

    // 0x180ddc65d: mov rcx, rdx
    rcx = v15305;

    // 0x180ddc660: shr rcx, 0x3c
    rcx = t195;

    // 0x180ddc664: mov r8, rdx
    r8 = v15305;

    // 0x180ddc667: shr r8, 0x20
    r8 = t196;

    // 0x180ddc66b: shr r8, cl
    r8 = t197;

    // 0x180ddc66e: xor r8, rdx
    r8 = t198;

    // 0x180ddc671: imul r8, rax
    r8 = t199;

    // 0x180ddc675: xor r8, rdi
    r8 = t200;

    // 0x180ddc682: xor rax, r8
    rax = t201;

    // 0x180ddc6a6: or rax, rsi
    rax = t202;

    // 0x180ddc6a9: sete al
    rax = t203;

    // 0x180ddc6b6: mov rsi, rbx
    rsi = v15216;

    // 0x180ddc6b9: xor rsi, rdx
    rsi = t204;

    // 0x180ddc6bc: imul rsi, rdx
    rsi = t205;

    // 0x180ddc6c0: mov rcx, rsi
    rcx = v15417;

    // 0x180ddc6c3: shr rcx, 0x3c
    rcx = t206;

    // 0x180ddc6c7: mov rbx, rsi
    rbx = v15417;

    // 0x180ddc6ca: shr rbx, 0x20
    rbx = t207;

    // 0x180ddc6ce: shr rbx, cl
    rbx = t208;

    // 0x180ddc6d1: xor rbx, rsi
    rbx = t209;

    // 0x180ddc6d4: imul rbx, rdx
    rbx = t210;

    // 0x180ddc6d8: and al, r15b
    rax = t211;

    // 0x180ddc6db: xor rbx, rdi
    rbx = t212;

    // 0x180ddc6f0: sete cl
    rcx = t213;

    // 0x180ddc6f8: mov rbx, rcx
    rbx = v15487;

    // 0x180ddc709: mov rdx, r10
    rdx = v15294;

    // 0x180ddc70c: xor rdx, rax
    rdx = t214;

    // 0x180ddc70f: imul rdx, rax
    rdx = t215;

    // 0x180ddc713: mov rcx, rdx
    rcx = v15518;

    // 0x180ddc716: shr rcx, 0x3c
    rcx = t216;

    // 0x180ddc71a: mov rsi, rdx
    rsi = v15518;

    // 0x180ddc71d: shr rsi, 0x20
    rsi = t217;

    // 0x180ddc721: shr rsi, cl
    rsi = t218;

    // 0x180ddc724: xor rsi, rdx
    rsi = t219;

    // 0x180ddc727: imul rsi, rax
    rsi = t220;

    // 0x180ddc72b: xor rsi, rdi
    rsi = t221;

    // 0x180ddc72e: mov rax, rsi
    rax = v15558;

    // 0x180ddc731: sub rax, r9
    rax = t222;

    // 0x180ddc734: sub rax, r8
    rax = v15567;

    // 0x180ddc741: add r14, rax
    r14 = t223;

    // 0x180ddc785: mov rbx, r12
    rbx = v14157;

    // 0x180ddc788: xor rbx, rdi
    rbx = v15659;

    // 0x180ddc78f: mov rcx, rbx
    rcx = v15670;

    // 0x180ddc796: mov rax, rbx
    rax = v15670;

    // 0x180ddc7aa: mov r15, r12
    r15 = v14157;

    // 0x180ddc7ad: xor r15, rdx
    r15 = v15699;

    // 0x180ddc7b4: mov rcx, r15
    rcx = v15710;

    // 0x180ddc7bb: mov r11, r15
    r11 = v15710;

    // 0x180ddc7ed: mov r11, r12
    r11 = v14157;

    // 0x180ddc7f0: xor r11, rdx
    r11 = v15777;

    // 0x180ddc7f7: mov rcx, r11
    rcx = v15788;

    // 0x180ddc7fe: mov rbx, r11
    rbx = v15788;

    // 0x180ddc82c: xor r12, rdi
    r12 = v15851;

    // 0x180ddc833: mov rcx, r12
    rcx = v15860;

    // 0x180ddc83a: mov r11, r12
    r11 = v15860;

    // 0x180ddc841: shr r11, cl
    r11 = v15875;

    // 0x180ddc85b: mov r11, qword ptr [rbp - 0x68]
    r11 = v13906;

    // 0x180ddc866: lea rdi, [r9 + r8]
    rdi = v15162;

    // 0x180ddc86a: add rdi, r14
    rdi = v15927;

    // 0x180ddc878: mov r15, rdi
    r15 = v15937;

    // 0x180ddc88d: mov r10, rax
    r10 = v15975;

    // 0x180ddc894: sub rdi, r15
    rdi = v15937;

    // 0x180ddc8a4: mov rcx, qword ptr [rbp - 0x50]
    rcx = v13880;

    // 0x180ddc8ab: add r9, r8
    r9 = v16015;

    // 0x180ddc8ae: add r9, r14
    r9 = v16023;

    // 0x180ddc8b1: add r9, r15
    r9 = v16031;

    // 0x180ddc8c5: add rdx, rax
    rdx = v16049;

    // 0x180ddc8cc: mov rax, qword ptr [rbp - 0x78]
    rax = v15019;

    // 0x180ddc8d4: mov rdx, qword ptr [rbp - 0x60]
    rdx = v13893;

    // 0x180ddc8d8: sub rdx, qword ptr [rbp - 0x40]
    rdx = v16089;

    // 0x180ddc902: mov rcx, qword ptr [rbp - 0x48]
    rcx = v14517;

    // 0x180ddc916: mov r15, qword ptr [rbp - 0x38]
    r15 = v15083;

    // 0x180ddc91a: mov r13, r15
    r13 = v16167;

    // 0x180ddc91d: mov rbx, qword ptr [rbp - 0x90]
    rbx = v14891;

    // 0x180ddc924: or r13, rbx
    r13 = v16171;

    // 0x180ddc927: imul rax, r13
    rax = v16159;

    // 0x180ddc92b: mov r9, qword ptr [rbp - 0x58]
    r9 = v14094;

    // 0x180ddc932: mov rdx, r9
    rdx = v16186;

    // 0x180ddc945: add r9, rsi
    r9 = t224;

    // 0x180ddc948: mov rsi, qword ptr [rbp - 0x88]
    rsi = v15380;

    // 0x180ddc953: sub r9, rax
    r9 = t225;

    // 0x180ddc956: sub r9, rdi
    r9 = v16228;

    // 0x180ddc963: add rdx, r9
    rdx = t226;

    // 0x180ddc966: mov rcx, qword ptr [rbp - 0x70]
    rcx = v15487;

    // 0x180ddc96e: or rcx, rsi
    rcx = v16222;

    // 0x180ddc977: mov rsi, qword ptr [rbp - 0x20]
    rsi = v15945;

    // 0x180ddc97b: mov r14, qword ptr [rbp - 0x18]
    r14 = v15975;

    // 0x180ddc97f: or rsi, r14
    rsi = v16283;

    // 0x180ddc982: or rsi, rcx
    rsi = v16260;

    // 0x180ddc989: or rsi, r8
    rsi = v16299;

    // 0x180ddc991: add rsi, qword ptr [rbp - 0x40]
    rsi = v14631;

    // 0x180ddc995: mov r10, qword ptr [rbp - 0xb0]
    r10 = v12669;

    // 0x180ddc99c: mov r8, qword ptr [rbp - 0x28]
    r8 = v16061;

    // 0x180ddc9a7: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v14076;

    // 0x180ddc9ae: mov r8, qword ptr [rbp - 0xd0]
    r8 = v14063;

    // 0x180ddc9b5: sub rsi, r8
    rsi = t227;

    // 0x180ddc9bc: add rsi, r8
    rsi = v16348;

    // 0x180ddc9c3: mov rsi, qword ptr [rbp - 0x60]
    rsi = v13893;

    // 0x180ddc9c7: mov r8, qword ptr [rbp - 0xc8]
    r8 = v14107;

    // 0x180ddc9ce: sub rsi, r8
    rsi = t228;

    // 0x180ddc9d5: add rsi, r8
    rsi = v16383;

    // 0x180ddc9e9: mov r9, qword ptr [rbp - 0x30]
    r9 = v14120;

    // 0x180ddc9ed: sub rsi, r9
    rsi = t229;

    // 0x180ddc9fa: add r8, rsi
    r8 = t230;

    // 0x180ddca01: add r8, r9
    r8 = v16425;

    // 0x180ddca11: mov rbx, qword ptr [rbp - 0xa8]
    rbx = v14652;

    // 0x180ddca37: imul rsi, r8
    rsi = v16523;

    // 0x180ddca48: mov r9, qword ptr [rbp - 0xb8]
    r9 = v13948;

    // 0x180ddca4f: imul r8, r9
    r8 = v16539;

    // 0x180ddca67: mov r8, qword ptr [rbp - 0xd8]
    r8 = v14133;

    // 0x180ddca6e: sub r9, r8
    r9 = t231;

    // 0x180ddca71: add r9, rsi
    r9 = t232;

    // 0x180ddca7e: add rsi, r9
    rsi = t233;

    // 0x180ddca85: add rsi, r8
    rsi = v16565;

    // 0x180ddca99: mov r12, qword ptr [rbp - 0x50]
    r12 = v13880;

    // 0x180ddcaa4: mov r14, rbx
    r14 = v16477;

    // 0x180ddcaa7: lea r8, [r12 + rsi]
    r8 = v16618;

    // 0x180ddcaab: mov rbx, qword ptr [rbp - 0x98]
    rbx = v14787;

    // 0x180ddcacf: imul r9, r13
    r9 = v16648;

    // 0x180ddcae6: add rsi, r9
    rsi = v16665;

    // 0x180ddcaf0: add rsi, r15
    rsi = v16695;

    // 0x180ddcaf3: add r9, r15
    r9 = v16703;

    // 0x180ddcb06: mov r11, qword ptr [rbp - 0x20]
    r11 = v15945;

    // 0x180ddcb0e: add r8, rsi
    r8 = v16751;

    // 0x180ddcb18: mov rsi, qword ptr [rbp - 0x48]
    rsi = v14517;

    // 0x180ddcb22: add rsi, rdi
    rsi = v16784;

    // 0x180ddcb32: add rax, rdx
    rax = v16802;

    // 0x180ddcb52: mov r9, qword ptr [rbp - 0x58]
    r9 = v14094;

    // 0x180ddcb66: add rdx, rax
    rdx = v16855;

    // 0x180ddcb96: add rsi, rdx
    rsi = v16894;

    // 0x180ddcb99: imul rsi, r13
    rsi = v16896;

    // 0x180ddcbb1: sub rdx, rdi
    rdx = v16908;

    // 0x180ddcbb4: mov rcx, r11
    rcx = v16749;

    // 0x180ddcbbb: sub rdx, rcx
    rdx = v16930;

    // 0x180ddcbd0: add rax, r9
    rax = v16843;

    // 0x180ddcbd6: add rax, rdi
    rax = v16974;

    // 0x180ddcbd9: add rax, rcx
    rax = v16982;

    // 0x180ddcbdc: add rax, r8
    rax = v16990;

    // 0x180ddcbf0: mov r12, r10
    r12 = v16320;

    // 0x180ddcbfa: pop rbp
    rbp = v13853;

    // 0x180390c37: mov rax, qword ptr [r12 + 0x1a0]
    rax = v16810;

    // 0x180390c3f: mov rbx, qword ptr [r12 + 0x1a8]
    rbx = v16863;

    // 0x180390c4e: mov rsp, r12
    rsp = v17024;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    zmm0 = t234;
    zmm0 = t235;
    zmm0 = t236;
    zmm0 = t237;
    zmm0 = t238;
    zmm0 = t239;
    zmm0 = t240;
    zmm0 = t241;
    zmm0 = t242;
    zmm0 = t243;

    // 0x180390c85: mov r12, rsp
    r12 = v17846;

    // 0x180d81612: mov rsi, qword ptr [r12 + 0xb8]
    rsi = v2054;

    // 0x180d8162c: mov r9, rsi
    r9 = v17950;

    // 0x180d8162f: xor r9, r8
    r9 = t244;

    // 0x180d81632: imul r9, r8
    r9 = t245;

    // 0x180d81636: mov rcx, r9
    rcx = v17965;

    // 0x180d81639: shr rcx, 0x3c
    rcx = t246;

    // 0x180d8163d: mov rdi, r9
    rdi = v17965;

    // 0x180d81640: shr rdi, 0x20
    rdi = t247;

    // 0x180d81644: shr rdi, cl
    rdi = t248;

    // 0x180d81647: mov rax, qword ptr [r12 + 0x1a0]
    rax = v17899;

    // 0x180d8164f: xor rdi, r9
    rdi = t249;

    // 0x180d81652: imul rdi, r8
    rdi = t250;

    // 0x180d81660: mov r9, rsi
    r9 = v17950;

    // 0x180d81663: xor r9, r8
    r9 = t251;

    // 0x180d81666: imul r9, r8
    r9 = t252;

    // 0x180d8166a: mov rcx, r9
    rcx = v18018;

    // 0x180d8166d: shr rcx, 0x3c
    rcx = t253;

    // 0x180d81671: mov r10, r9
    r10 = v18018;

    // 0x180d81674: shr r10, 0x20
    r10 = t254;

    // 0x180d81678: shr r10, cl
    r10 = t255;

    // 0x180d8167b: xor r10, r9
    r10 = t256;

    // 0x180d8167e: imul r10, r8
    r10 = t257;

    // 0x180d81682: xor r10, rdi
    r10 = t258;

    // 0x180d8168f: add r8, r10
    r8 = t259;

    // 0x180d8169c: mov r10, rsi
    r10 = v17950;

    // 0x180d8169f: xor r10, r9
    r10 = t260;

    // 0x180d816a2: imul r10, r9
    r10 = t261;

    // 0x180d816a6: mov rcx, r10
    rcx = v18086;

    // 0x180d816a9: shr rcx, 0x3c
    rcx = t262;

    // 0x180d816ad: mov r11, r10
    r11 = v18086;

    // 0x180d816b0: shr r11, 0x20
    r11 = t263;

    // 0x180d816b4: shr r11, cl
    r11 = t264;

    // 0x180d816b7: xor r11, r10
    r11 = t265;

    // 0x180d816ba: imul r11, r9
    r11 = t266;

    // 0x180d816be: xor r11, rdi
    r11 = t267;

    // 0x180d816d5: mov rbx, rsi
    rbx = v17950;

    // 0x180d816d8: xor rbx, r10
    rbx = t268;

    // 0x180d816db: imul rbx, r10
    rbx = t269;

    // 0x180d816df: mov rcx, rbx
    rcx = v18146;

    // 0x180d816e2: shr rcx, 0x3c
    rcx = t270;

    // 0x180d816e6: mov r14, rbx
    r14 = v18146;

    // 0x180d816e9: shr r14, 0x20
    r14 = t271;

    // 0x180d816ed: shr r14, cl
    r14 = t272;

    // 0x180d816f0: xor r9, r11
    r9 = t273;

    // 0x180d816f3: xor r14, rbx
    r14 = t274;

    // 0x180d816f6: imul r14, r10
    r14 = t275;

    // 0x180d816fa: xor r14, rdi
    r14 = t276;

    // 0x180d81707: xor rcx, r14
    rcx = t277;

    // 0x180d8170c: or rcx, r9
    rcx = t278;

    // 0x180d8170f: sete bl
    rbx = t279;

    // 0x180d8171c: xor rsi, r9
    rsi = t280;

    // 0x180d8171f: imul rsi, r9
    rsi = t281;

    // 0x180d81723: mov rcx, rsi
    rcx = v18234;

    // 0x180d81726: shr rcx, 0x3c
    rcx = t282;

    // 0x180d8172a: mov r10, rsi
    r10 = v18234;

    // 0x180d8172d: shr r10, 0x20
    r10 = t283;

    // 0x180d81731: shr r10, cl
    r10 = t284;

    // 0x180d81734: xor r10, rsi
    r10 = t285;

    // 0x180d81737: imul r10, r9
    r10 = t286;

    // 0x180d8173b: xor r10, rdi
    r10 = t287;

    // 0x180d8174d: sete sil
    rsi = t288;

    // 0x180d81751: and esi, ebx
    rsi = t289;

    // 0x180d81753: imul rsi, r8
    rsi = t290;

    // 0x180d8177f: mov r10, rdx
    r10 = v17952;

    // 0x180d81782: xor r10, r8
    r10 = v18340;

    // 0x180d81789: mov rcx, r10
    rcx = v18351;

    // 0x180d81790: mov r9, r10
    r9 = v18351;

    // 0x180d8179a: sub rdi, rsi
    rdi = t291;

    // 0x180d817b2: mov r11, rdx
    r11 = v17952;

    // 0x180d817b5: xor r11, r10
    r11 = v18403;

    // 0x180d817bc: mov rcx, r11
    rcx = v18414;

    // 0x180d817c3: mov r8, r11
    r8 = v18414;

    // 0x180d817eb: mov r14, rdx
    r14 = v17952;

    // 0x180d817ee: xor r14, r11
    r14 = v18463;

    // 0x180d817f5: mov rcx, r14
    rcx = v18474;

    // 0x180d817fc: mov r15, r14
    r15 = v18474;

    // 0x180d81831: mov r13, rdx
    r13 = v17952;

    // 0x180d81834: xor r13, r15
    r13 = v18546;

    // 0x180d8183b: mov rcx, r13
    rcx = v18557;

    // 0x180d81842: mov rbp, r13
    rbp = v18557;

    // 0x180d8184c: mov r9, qword ptr [r12]
    r9 = v17878;

    // 0x180d81850: mov r10, qword ptr [r12 + 0x120]
    r10 = v13156;

    // 0x180d8188f: xor rdx, r13
    rdx = v18638;

    // 0x180d81896: mov rcx, rdx
    rcx = v18647;

    // 0x180d8189d: mov rbx, rdx
    rbx = v18647;

    // 0x180d818c1: sub rbx, rsi
    rbx = t292;

    // 0x180d818c4: sub rbx, rdi
    rbx = v18711;

    // 0x180d818d1: add rdx, rbx
    rdx = t293;

    // 0x180d818d8: add rsi, r9
    rsi = t294;

    // 0x180d818db: add rsi, rdi
    rsi = v18741;

    // 0x180d818e8: add rdi, rsi
    rdi = t295;

    // 0x180d818eb: add rdi, rdx
    rdi = v18759;

    // 0x180d818f2: sub r10, r11
    r10 = v18588;

    // 0x180d818f5: or rax, r14
    rax = v18676;

    // 0x180d818fc: add r10, r11
    r10 = v18590;

    // 0x180d81918: add rdx, rcx
    rdx = v18830;

    // 0x180d81931: add rdi, qword ptr [r12 + 0x50]
    rdi = t296;

    // 0x180d81940: add rax, rcx
    rax = v18871;

    // 0x180d81943: add rax, rdi
    rax = t297;

    // 0x180d81946: pop rbp
    rbp = v17034;

    // 0x1803a15c1: mov rsp, r12
    rsp = v17855;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = 0x0;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v16362;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v16397;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v16449;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v16597;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = 0x600000000400;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v18805;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v2053;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = 0x0;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x1803a15d1: ret
    rsp = 0x7fff001ff090;

    // 0x1803d5a86: call 0x180390136
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0x5a;
    *(uint64_t*)0x7fff001fee38 = 0x1803d5a8b;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t298;
    *(uint8_t*)0x7fff001fee4e = t299;
    *(uint8_t*)0x7fff001fee4d = t300;
    *(uint8_t*)0x7fff001fee4c = t301;
    *(uint8_t*)0x7fff001fee4b = t302;
    *(uint8_t*)0x7fff001fee4a = t303;
    *(uint8_t*)0x7fff001fee49 = t304;
    *(uint64_t*)0x7fff001fee48 = v2059;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v2109;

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
    *(uint8_t*)0x7fff001fee7f = t305;
    *(uint8_t*)0x7fff001fee7e = t306;
    *(uint8_t*)0x7fff001fee7d = t307;
    *(uint8_t*)0x7fff001fee7c = t308;
    *(uint8_t*)0x7fff001fee7b = t309;
    *(uint8_t*)0x7fff001fee7a = t310;
    *(uint8_t*)0x7fff001fee79 = t311;
    *(uint64_t*)0x7fff001fee78 = v2050;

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
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t312;
    *(uint8_t*)0x7fff001fee26 = t313;
    *(uint8_t*)0x7fff001fee25 = t314;
    *(uint8_t*)0x7fff001fee24 = t315;
    *(uint8_t*)0x7fff001fee23 = t316;
    *(uint8_t*)0x7fff001fee22 = t317;
    *(uint8_t*)0x7fff001fee21 = t318;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x1;
    *(uint8_t*)0x7fff001fee93 = 0x7f;
    *(uint8_t*)0x7fff001fee92 = 0xff;
    *(uint8_t*)0x7fff001fee91 = 0xb6;
    *(uint64_t*)0x7fff001fee90 = v2234;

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
    *(uint8_t*)0x7fff001feeaf = 0x0;
    *(uint8_t*)0x7fff001feeae = 0x0;
    *(uint8_t*)0x7fff001feead = 0x0;
    *(uint8_t*)0x7fff001feeac = 0x0;
    *(uint8_t*)0x7fff001feeab = 0x0;
    *(uint8_t*)0x7fff001feeaa = 0x0;
    *(uint8_t*)0x7fff001feea9 = 0x0;
    *(uint128_t*)0x7fff001feea8 = 0x0;

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t319;
    *(uint8_t*)0x7fff001feebe = t320;
    *(uint8_t*)0x7fff001feebd = t321;
    *(uint8_t*)0x7fff001feebc = t322;
    *(uint8_t*)0x7fff001feebb = t323;
    *(uint8_t*)0x7fff001feeba = t324;
    *(uint8_t*)0x7fff001feeb9 = t325;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t326;
    *(uint8_t*)0x7fff001feec6 = t327;
    *(uint8_t*)0x7fff001feec5 = t328;
    *(uint8_t*)0x7fff001feec4 = t329;
    *(uint8_t*)0x7fff001feec3 = t330;
    *(uint8_t*)0x7fff001feec2 = t331;
    *(uint8_t*)0x7fff001feec1 = t332;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x180390181: movups xmmword ptr [rsp + 0x98], xmm10
    *(uint128_t*)0x7fff001feed0 = 0x0;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t333;
    *(uint8_t*)0x7fff001feee6 = t334;
    *(uint8_t*)0x7fff001feee5 = t335;
    *(uint8_t*)0x7fff001feee4 = t336;
    *(uint8_t*)0x7fff001feee3 = t337;
    *(uint8_t*)0x7fff001feee2 = t338;
    *(uint8_t*)0x7fff001feee1 = t339;
    *(uint64_t*)0x7fff001feee0 = v2055;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t340;
    *(uint8_t*)0x7fff001feefe = t341;
    *(uint8_t*)0x7fff001feefd = t342;
    *(uint8_t*)0x7fff001feefc = t343;
    *(uint8_t*)0x7fff001feefb = t344;
    *(uint8_t*)0x7fff001feefa = t345;
    *(uint8_t*)0x7fff001feef9 = t346;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t347;
    *(uint8_t*)0x7fff001fef0e = t348;
    *(uint8_t*)0x7fff001fef0d = t349;
    *(uint8_t*)0x7fff001fef0c = t350;
    *(uint8_t*)0x7fff001fef0b = t351;
    *(uint8_t*)0x7fff001fef0a = t352;
    *(uint8_t*)0x7fff001fef09 = t353;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901bd: movups xmmword ptr [rsp + 0xd8], xmm14
    *(uint128_t*)0x7fff001fef10 = 0x0;

    // 0x1803901c6: movups xmmword ptr [rsp + 0xe8], xmm4
    *(uint128_t*)0x7fff001fef20 = 0x0;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t354;
    *(uint8_t*)0x7fff001fef36 = t355;
    *(uint8_t*)0x7fff001fef35 = t356;
    *(uint8_t*)0x7fff001fef34 = t357;
    *(uint8_t*)0x7fff001fef33 = t358;
    *(uint8_t*)0x7fff001fef32 = t359;
    *(uint8_t*)0x7fff001fef31 = t360;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint64_t*)0x7fff001fef38 = 0x600000000400;

    // 0x1803901de: movups xmmword ptr [rsp + 0x108], xmm15
    *(uint128_t*)0x7fff001fef40 = 0x0;

    // 0x1803901e7: movups xmmword ptr [rsp + 0x118], xmm5
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t361;
    *(uint8_t*)0x7fff001fef66 = t362;
    *(uint8_t*)0x7fff001fef65 = t363;
    *(uint8_t*)0x7fff001fef64 = t364;
    *(uint8_t*)0x7fff001fef63 = t365;
    *(uint8_t*)0x7fff001fef62 = t366;
    *(uint8_t*)0x7fff001fef61 = t367;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t368;
    *(uint8_t*)0x7fff001fef7e = t369;
    *(uint8_t*)0x7fff001fef7d = t370;
    *(uint8_t*)0x7fff001fef7c = t371;
    *(uint8_t*)0x7fff001fef7b = t372;
    *(uint8_t*)0x7fff001fef7a = t373;
    *(uint8_t*)0x7fff001fef79 = t374;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x180390210: movups xmmword ptr [rsp + 0x158], xmm6
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x180390218: movups xmmword ptr [rsp + 0x168], xmm12
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t375;
    *(uint8_t*)0x7fff001fefbe = t376;
    *(uint8_t*)0x7fff001fefbd = t377;
    *(uint8_t*)0x7fff001fefbc = t378;
    *(uint8_t*)0x7fff001fefbb = t379;
    *(uint8_t*)0x7fff001fefba = t380;
    *(uint8_t*)0x7fff001fefb9 = t381;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803d5a95: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180e1a8f4: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180e1a905: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180ddc15b: push rbp
    *(uint8_t*)0x7fff001fee37 = t375;
    *(uint8_t*)0x7fff001fee36 = t376;
    *(uint8_t*)0x7fff001fee35 = t377;
    *(uint8_t*)0x7fff001fee34 = t378;
    *(uint8_t*)0x7fff001fee33 = t379;
    *(uint8_t*)0x7fff001fee32 = t380;
    *(uint8_t*)0x7fff001fee31 = t381;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180ddc16a: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v2792;

    // 0x180ddc173: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t382;
    *(uint8_t*)0x7fff001fedd6 = t383;
    *(uint8_t*)0x7fff001fedd5 = t384;
    *(uint8_t*)0x7fff001fedd4 = t385;
    *(uint8_t*)0x7fff001fedd3 = t386;
    *(uint8_t*)0x7fff001fedd2 = t387;
    *(uint8_t*)0x7fff001fedd1 = t388;
    *(uint64_t*)0x7fff001fedd0 = v2805;

    // 0x180ddc196: cmp r11, rax
    *(bytes<0>*)<sym> = 0xea0d26085a396a3a;

    // 0x180ddc1a9: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xfc200f3f44a708ce;

    // 0x180ddc1c1: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xfc200f3f44a708cd;

    // 0x180ddc230: mov qword ptr [rbp - 0xd0], rdi
    *(uint8_t*)0x7fff001fed67 = t389;
    *(uint8_t*)0x7fff001fed66 = t390;
    *(uint8_t*)0x7fff001fed65 = t391;
    *(uint8_t*)0x7fff001fed64 = t392;
    *(uint8_t*)0x7fff001fed63 = t393;
    *(uint8_t*)0x7fff001fed62 = t394;
    *(uint8_t*)0x7fff001fed61 = t395;
    *(uint64_t*)0x7fff001fed60 = v2975;

    // 0x180ddc23f: mov qword ptr [rbp - 0xc0], r10
    *(uint8_t*)0x7fff001fed77 = t396;
    *(uint8_t*)0x7fff001fed76 = t397;
    *(uint8_t*)0x7fff001fed75 = t398;
    *(uint8_t*)0x7fff001fed74 = t399;
    *(uint8_t*)0x7fff001fed73 = t400;
    *(uint8_t*)0x7fff001fed72 = t401;
    *(uint8_t*)0x7fff001fed71 = t402;
    *(uint64_t*)0x7fff001fed70 = v2988;

    // 0x180ddc24b: mov qword ptr [rbp - 0x58], rdi
    *(uint64_t*)0x7fff001fedd8 = v3006;

    // 0x180ddc254: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = t403;
    *(uint8_t*)0x7fff001fed6e = t404;
    *(uint8_t*)0x7fff001fed6d = t405;
    *(uint8_t*)0x7fff001fed6c = t406;
    *(uint8_t*)0x7fff001fed6b = t407;
    *(uint8_t*)0x7fff001fed6a = t408;
    *(uint8_t*)0x7fff001fed69 = t409;
    *(uint64_t*)0x7fff001fed68 = v3019;

    // 0x180ddc263: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = t410;
    *(uint8_t*)0x7fff001fee06 = t411;
    *(uint8_t*)0x7fff001fee05 = t412;
    *(uint8_t*)0x7fff001fee04 = t413;
    *(uint8_t*)0x7fff001fee03 = t414;
    *(uint8_t*)0x7fff001fee02 = t415;
    *(uint8_t*)0x7fff001fee01 = t416;
    *(uint64_t*)0x7fff001fee00 = v3032;

    // 0x180ddc26f: mov qword ptr [rbp - 0xd8], rdi
    *(uint8_t*)0x7fff001fed5f = t417;
    *(uint8_t*)0x7fff001fed5e = t418;
    *(uint8_t*)0x7fff001fed5d = t419;
    *(uint8_t*)0x7fff001fed5c = t420;
    *(uint8_t*)0x7fff001fed5b = t421;
    *(uint8_t*)0x7fff001fed5a = t422;
    *(uint8_t*)0x7fff001fed59 = t423;
    *(uint64_t*)0x7fff001fed58 = v3045;

    // 0x180ddc276: mov qword ptr [rbp - 0xb0], r12
    *(uint64_t*)0x7fff001fed80 = v2673;

    // 0x180ddc28f: mov qword ptr [rdi + rsi], r8
    *(uint64_t*)0x7fff001fed50 = v2948;

    // 0x180ddc2b7: mov qword ptr [rbp - 0xb8], r9
    *(uint64_t*)0x7fff001fed78 = v2860;

    // 0x180ddc3c1: mov qword ptr [rbp - 0x48], r14
    *(uint64_t*)0x7fff001fede8 = v3429;

    // 0x180ddc413: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x180405bcb24abdef;

    // 0x180ddc424: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v3543;

    // 0x180ddc443: mov qword ptr [rbp - 0xa8], rcx
    *(uint64_t*)0x7fff001fed88 = v3564;

    // 0x180ddc4e0: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v3739;

    // 0x180ddc4fb: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fee20 = v3779;

    // 0x180ddc508: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001feda0 = v3803;

    // 0x180ddc536: mov qword ptr [rbp - 0x98], r13
    *(uint64_t*)0x7fff001fed98 = v3699;

    // 0x180ddc570: mov qword ptr [rbp - 0x78], r8
    *(uint64_t*)0x7fff001fedb8 = v3931;

    // 0x180ddc5a5: mov qword ptr [rbp - 0x38], r10
    *(uint64_t*)0x7fff001fedf8 = v3995;

    // 0x180ddc5b3: mov qword ptr [rbp - 0xa0], rbx
    *(uint64_t*)0x7fff001fed90 = v4024;

    // 0x180ddc69b: mov qword ptr [rbp - 0x88], rcx
    *(uint64_t*)0x7fff001feda8 = v4292;

    // 0x180ddc6e8: cmp rbx, rcx
    *(bytes<0>*)<sym> = t424;

    // 0x180ddc6fb: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v4399;

    // 0x180ddc752: mov qword ptr [rbp - 0x68], r11
    *(uint64_t*)0x7fff001fedc8 = v2818;

    // 0x180ddc756: cmp r11, rax
    *(bytes<0>*)<sym> = 0x5e12f2faa2b89aef;

    // 0x180ddc769: cmp r11, rax
    *(bytes<0>*)<sym> = 0x5e12f2faa2b89af0;

    // 0x180ddc874: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v4857;

    // 0x180ddc890: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v4887;

    // 0x180ddc8c8: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v4973;

    // 0x180ddc8dc: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t425;
    *(uint8_t*)0x7fff001fee26 = t426;
    *(uint8_t*)0x7fff001fee25 = t427;
    *(uint8_t*)0x7fff001fee24 = t428;
    *(uint8_t*)0x7fff001fee23 = t429;
    *(uint8_t*)0x7fff001fee22 = t430;
    *(uint8_t*)0x7fff001fee21 = t431;
    *(uint64_t*)0x7fff001fee20 = v5003;

    // 0x180ddc9a0: mov qword ptr [r10], r8
    *(uint64_t*)0x7fff001fee40 = v5234;

    // 0x180ddc9a3: mov qword ptr [r10 + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t432;
    *(uint8_t*)0x7fff001fee4e = t433;
    *(uint8_t*)0x7fff001fee4d = t434;
    *(uint8_t*)0x7fff001fee4c = t435;
    *(uint8_t*)0x7fff001fee4b = t436;
    *(uint8_t*)0x7fff001fee4a = t437;
    *(uint8_t*)0x7fff001fee49 = t438;
    *(uint64_t*)0x7fff001fee48 = v5224;

    // 0x180ddc9bf: mov qword ptr [r10 + 0x38], rsi
    *(uint8_t*)0x7fff001fee7f = t439;
    *(uint8_t*)0x7fff001fee7e = t440;
    *(uint8_t*)0x7fff001fee7d = t441;
    *(uint8_t*)0x7fff001fee7c = t442;
    *(uint8_t*)0x7fff001fee7b = t443;
    *(uint8_t*)0x7fff001fee7a = t444;
    *(uint8_t*)0x7fff001fee79 = t445;
    *(uint64_t*)0x7fff001fee78 = v5274;

    // 0x180ddc9d8: mov qword ptr [r10 + 0x78], rsi
    *(uint8_t*)0x7fff001feebf = t446;
    *(uint8_t*)0x7fff001feebe = t447;
    *(uint8_t*)0x7fff001feebd = t448;
    *(uint8_t*)0x7fff001feebc = t449;
    *(uint8_t*)0x7fff001feebb = t450;
    *(uint8_t*)0x7fff001feeba = t451;
    *(uint8_t*)0x7fff001feeb9 = t452;
    *(uint64_t*)0x7fff001feeb8 = v5309;

    // 0x180ddca04: mov qword ptr [r10 + 0x80], r8
    *(uint8_t*)0x7fff001feec7 = t453;
    *(uint8_t*)0x7fff001feec6 = t454;
    *(uint8_t*)0x7fff001feec5 = t455;
    *(uint8_t*)0x7fff001feec4 = t456;
    *(uint8_t*)0x7fff001feec3 = t457;
    *(uint8_t*)0x7fff001feec2 = t458;
    *(uint8_t*)0x7fff001feec1 = t459;
    *(uint64_t*)0x7fff001feec0 = v5361;

    // 0x180ddca53: mov qword ptr [r10 + 0xc0], r8
    *(uint64_t*)0x7fff001fef00 = v5453;

    // 0x180ddca88: mov qword ptr [r10 + 0xc8], rsi
    *(uint8_t*)0x7fff001fef0f = t460;
    *(uint8_t*)0x7fff001fef0e = t461;
    *(uint8_t*)0x7fff001fef0d = t462;
    *(uint8_t*)0x7fff001fef0c = t463;
    *(uint8_t*)0x7fff001fef0b = t464;
    *(uint8_t*)0x7fff001fef0a = t465;
    *(uint8_t*)0x7fff001fef09 = t466;
    *(uint64_t*)0x7fff001fef08 = v5509;

    // 0x180ddcb11: mov qword ptr [r10 + 0x198], r8
    *(uint64_t*)0x7fff001fefd8 = v5667;

    // 0x180ddcb35: mov qword ptr [r10 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v5722;

    // 0x180ddcb69: mov qword ptr [r10 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v5775;

    // 0x1810faf95: push rbp
    *(uint8_t*)0x7fff001fee37 = t467;
    *(uint8_t*)0x7fff001fee36 = t468;
    *(uint8_t*)0x7fff001fee35 = t469;
    *(uint8_t*)0x7fff001fee34 = t470;
    *(uint8_t*)0x7fff001fee33 = t471;
    *(uint8_t*)0x7fff001fee32 = t472;
    *(uint8_t*)0x7fff001fee31 = t473;
    *(uint64_t*)0x7fff001fee30 = v5946;

    // 0x1810fafa0: mov qword ptr [rbp - 0xd0], r12
    *(uint64_t*)0x7fff001fed60 = v5936;

    // 0x1810fafab: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0x45;
    *(uint8_t*)0x7fff001fed2e = 0x81;
    *(uint8_t*)0x7fff001fed2d = 0x99;
    *(uint8_t*)0x7fff001fed2c = 0x96;
    *(uint8_t*)0x7fff001fed2b = 0x4c;
    *(uint8_t*)0x7fff001fed2a = 0xdb;
    *(uint8_t*)0x7fff001fed29 = 0x5c;
    *(uint64_t*)0x7fff001fed28 = v5984;

    // 0x1810fafb7: mov qword ptr [rbp - 0xa8], rdi
    *(uint8_t*)0x7fff001fed8f = t474;
    *(uint8_t*)0x7fff001fed8e = t475;
    *(uint8_t*)0x7fff001fed8d = t476;
    *(uint8_t*)0x7fff001fed8c = t477;
    *(uint8_t*)0x7fff001fed8b = t478;
    *(uint8_t*)0x7fff001fed8a = t479;
    *(uint8_t*)0x7fff001fed89 = t480;
    *(uint64_t*)0x7fff001fed88 = v5997;

    // 0x1810fafc3: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t481;
    *(uint8_t*)0x7fff001fed4e = t482;
    *(uint8_t*)0x7fff001fed4d = t483;
    *(uint8_t*)0x7fff001fed4c = t484;
    *(uint8_t*)0x7fff001fed4b = t485;
    *(uint8_t*)0x7fff001fed4a = t486;
    *(uint8_t*)0x7fff001fed49 = t487;
    *(uint64_t*)0x7fff001fed48 = v6010;

    // 0x1810fafcf: mov qword ptr [rbp - 0x190], r8
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x1;
    *(uint8_t*)0x7fff001feca3 = 0x7f;
    *(uint8_t*)0x7fff001feca2 = 0xff;
    *(uint8_t*)0x7fff001feca1 = 0xb6;
    *(uint64_t*)0x7fff001feca0 = v6023;

    // 0x1810faff8: cmp r10, rax
    *(bytes<0>*)<sym> = 0x4437462d1be265c8;

    // 0x1810fb02f: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = t488;
    *(uint8_t*)0x7fff001fed3e = t489;
    *(uint8_t*)0x7fff001fed3d = t490;
    *(uint8_t*)0x7fff001fed3c = t491;
    *(uint8_t*)0x7fff001fed3b = t492;
    *(uint8_t*)0x7fff001fed3a = t493;
    *(uint8_t*)0x7fff001fed39 = t494;
    *(uint64_t*)0x7fff001fed38 = v6102;

    // 0x1810fb048: mov qword ptr [rbp - 0x148], rdx
    *(uint8_t*)0x7fff001fecef = t495;
    *(uint8_t*)0x7fff001fecee = t496;
    *(uint8_t*)0x7fff001feced = t497;
    *(uint8_t*)0x7fff001fecec = t498;
    *(uint8_t*)0x7fff001feceb = t499;
    *(uint8_t*)0x7fff001fecea = t500;
    *(uint8_t*)0x7fff001fece9 = t501;
    *(uint64_t*)0x7fff001fece8 = v6135;

    // 0x1810fb057: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = t502;
    *(uint8_t*)0x7fff001fed36 = t503;
    *(uint8_t*)0x7fff001fed35 = t504;
    *(uint8_t*)0x7fff001fed34 = t505;
    *(uint8_t*)0x7fff001fed33 = t506;
    *(uint8_t*)0x7fff001fed32 = t507;
    *(uint8_t*)0x7fff001fed31 = t508;
    *(uint64_t*)0x7fff001fed30 = v6148;

    // 0x1810fb066: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = t509;
    *(uint8_t*)0x7fff001fed46 = t510;
    *(uint8_t*)0x7fff001fed45 = t511;
    *(uint8_t*)0x7fff001fed44 = t512;
    *(uint8_t*)0x7fff001fed43 = t513;
    *(uint8_t*)0x7fff001fed42 = t514;
    *(uint8_t*)0x7fff001fed41 = t515;
    *(uint64_t*)0x7fff001fed40 = v6161;

    // 0x1810fb075: mov qword ptr [rbp - 0xd8], rdx
    *(uint64_t*)0x7fff001fed58 = v6174;

    // 0x1810fb084: mov qword ptr [rbp - 0x180], rdx
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v6187;

    // 0x1810fb093: mov qword ptr [rbp - 0x178], rdx
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v6200;

    // 0x1810fb0a2: mov qword ptr [rbp - 0x188], rdx
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v6213;

    // 0x1810fb0b3: mov qword ptr [rdx + rcx], rsi
    *(uint8_t*)0x7fff001fec97 = t509;
    *(uint8_t*)0x7fff001fec96 = t510;
    *(uint8_t*)0x7fff001fec95 = t511;
    *(uint8_t*)0x7fff001fec94 = t512;
    *(uint8_t*)0x7fff001fec93 = t513;
    *(uint8_t*)0x7fff001fec92 = t514;
    *(uint8_t*)0x7fff001fec91 = t515;
    *(uint64_t*)0x7fff001fec90 = v6161;

    // 0x1810fb0eb: mov qword ptr [rdx + rcx], rdi
    *(uint8_t*)0x7fff001fec97 = t474;
    *(uint8_t*)0x7fff001fec96 = t475;
    *(uint8_t*)0x7fff001fec95 = t476;
    *(uint8_t*)0x7fff001fec94 = t477;
    *(uint8_t*)0x7fff001fec93 = t478;
    *(uint8_t*)0x7fff001fec92 = t479;
    *(uint8_t*)0x7fff001fec91 = t480;
    *(uint64_t*)0x7fff001fec90 = v5997;

    // 0x1810fb175: mov qword ptr [rsi + rcx], rdi
    *(uint64_t*)0x7fff001fec90 = v6412;

    // 0x1810fb1da: mov qword ptr [rbp - 0x160], rdi
    *(uint8_t*)0x7fff001fecd7 = 0xe9;
    *(uint8_t*)0x7fff001fecd6 = 0xf9;
    *(uint8_t*)0x7fff001fecd5 = 0x7c;
    *(uint8_t*)0x7fff001fecd4 = 0x3f;
    *(uint8_t*)0x7fff001fecd3 = 0x51;
    *(uint8_t*)0x7fff001fecd2 = 0x13;
    *(uint8_t*)0x7fff001fecd1 = 0xa8;
    *(uint64_t*)0x7fff001fecd0 = v6535;

    // 0x1810fb1f1: mov qword ptr [rbp - 0x168], r9
    *(uint8_t*)0x7fff001feccf = 0x7b;
    *(uint8_t*)0x7fff001fecce = 0x3;
    *(uint8_t*)0x7fff001feccd = 0x8b;
    *(uint8_t*)0x7fff001feccc = 0x7;
    *(uint8_t*)0x7fff001feccb = 0x39;
    *(uint8_t*)0x7fff001fecca = 0x90;
    *(uint8_t*)0x7fff001fecc9 = 0x5;
    *(uint64_t*)0x7fff001fecc8 = v6562;

    // 0x1810fb1fc: mov qword ptr [rbp - 0x170], r8
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v6581;

    // 0x1810fb20d: mov qword ptr [rdi + rdx], rcx
    *(uint64_t*)0x7fff001fec90 = v6393;

    // 0x1810fb229: movdqu xmmword ptr [rcx + rsi], xmm0
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint8_t*)0x7fff001fec98 = 0x0;
    *(uint128_t*)0x7fff001fec90 = 0x7b038b0739900598;

    // 0x1810fb252: mov qword ptr [rbp - 0xa0], r14
    *(uint64_t*)0x7fff001fed90 = v6066;

    // 0x1810fb26c: mov qword ptr [rbp - 0x70], r10
    *(uint64_t*)0x7fff001fedc0 = v6036;

    // 0x1810fb283: mov esi, r12d
    *(bytes<0>*)<sym> = t516;

    // 0x1810fb286: and esi, r15d
    *(bytes<0>*)<sym> = t517;

    // 0x1810fb289: lea eax, [r12 + 0x1440]
    *(bytes<0>*)<sym> = t518;

    // 0x1810fb291: and eax, r15d
    *(bytes<0>*)<sym> = t519;

    // 0x1810fb29b: mov edx, ecx
    *(bytes<0>*)<sym> = t520;

    // 0x1810fb29d: and edx, r15d
    *(bytes<0>*)<sym> = t521;

    // 0x1810fb2a0: cmp eax, esi
    *(bytes<0>*)<sym> = t522;

    // 0x1810fb2a2: mov r9d, ecx
    *(bytes<0>*)<sym> = t520;

    // 0x1810fb2a5: adc r9d, 0
    *(bytes<0>*)<sym> = t523;

    // 0x1810fb2b3: mov qword ptr [r10 + rdi], r8
    *(uint64_t*)0x7fff001fec90 = v6722;

    // 0x1810fb2c1: and edi, r15d
    *(bytes<0>*)<sym> = t524;

    // 0x1810fb2c7: mov qword ptr [rbp - 0x138], r12
    *(uint8_t*)0x7fff001fecff = t525;
    *(uint8_t*)0x7fff001fecfe = t526;
    *(uint8_t*)0x7fff001fecfd = t527;
    *(uint8_t*)0x7fff001fecfc = t528;
    *(uint8_t*)0x7fff001fecfb = t529;
    *(uint8_t*)0x7fff001fecfa = t530;
    *(uint8_t*)0x7fff001fecf9 = t531;
    *(uint64_t*)0x7fff001fecf8 = v6352;

    // 0x1810fb2d2: cmp edi, edx
    *(bytes<0>*)<sym> = t532;

    // 0x1810fb2d4: mov edi, r10d
    *(bytes<0>*)<sym> = t533;

    // 0x1810fb2db: movzx edi, di
    *(bytes<0>*)<sym> = t534;
    *(bytes<0>*)<sym> = t535;

    // 0x1810fb324: mov qword ptr [rbp - 0x68], r13
    *(uint64_t*)0x7fff001fedc8 = v6064;

    // 0x1810fb338: mov dword ptr [rbp - 0x34], ebx
    *(uint32_t*)0x7fff001fedfc = 0x0;

    // 0x1810fb34c: mov qword ptr [rbp - 0xc8], r8
    *(uint64_t*)0x7fff001fed68 = v6984;

    // 0x1810fb35c: mov dword ptr [rbp - 0x20], eax
    *(uint32_t*)0x7fff001fee10 = 0x0;

    // 0x1810fb35f: cmp r11d, ebx
    *(bytes<0>*)<sym> = 0x18c1;

    // 0x1810fb37b: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v7063;

    // 0x1810fb37f: cmp ebx, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810fb3ab: lea r8d, [r12 + 0x10]
    *(bytes<0>*)<sym> = t536;

    // 0x1810fb3b5: and r8d, ebx
    *(bytes<0>*)<sym> = t537;

    // 0x1810fb3b8: cmp r8d, esi
    *(bytes<0>*)<sym> = t538;

    // 0x1810fb3bb: adc ecx, 0
    *(bytes<0>*)<sym> = t539;

    // 0x1810fb3c7: and esi, ebx
    *(bytes<0>*)<sym> = t540;

    // 0x1810fb3c9: cmp esi, edx
    *(bytes<0>*)<sym> = t541;

    // 0x1810fb3d5: movzx eax, r10w
    *(bytes<0>*)<sym> = t542;
    *(bytes<0>*)<sym> = t543;

    // 0x1810fb45d: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v7373;

    // 0x1810fb471: mov qword ptr [rbp - 8], r11
    *(uint64_t*)0x7fff001fee28 = v7297;

    // 0x1810fb497: mov qword ptr [rbp - 0x40], r10
    *(uint64_t*)0x7fff001fedf0 = v7346;

    // 0x1810fb4ad: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v7482;

    // 0x1810fb4f7: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x6e26ccd41168497;

    // 0x1810fb4fd: mov qword ptr [rbp - 0x140], rdx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v7586;

    // 0x1810fb5ad: mov qword ptr [rbp - 0x58], r11
    *(uint64_t*)0x7fff001fedd8 = v7610;

    // 0x1810fb5c0: cmp r10, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810fb5c6: mov dword ptr [rbp - 0xb8], edx
    *(uint32_t*)0x7fff001fed78 = 0x1;

    // 0x1810fb5fb: mov qword ptr [rbp - 0x48], r13
    *(uint64_t*)0x7fff001fede8 = v7714;

    // 0x1810fb60b: cmp r10, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810fb614: mov dword ptr [rbp - 0xbc], ecx
    *(uint32_t*)0x7fff001fed74 = 0x1;

    // 0x1810fb65a: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810fb660: mov dword ptr [rbp - 0xb4], ebx
    *(uint32_t*)0x7fff001fed7c = 0x1;

    // 0x1810fb675: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v8027;

    // 0x1810fb6ad: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v8095;

    // 0x1810fb6b1: mov qword ptr [rbp - 0x60], r12
    *(uint64_t*)0x7fff001fedd0 = v7653;

    // 0x1810fb6c7: cmp esi, r13d
    *(bytes<0>*)<sym> = 0xff000008;

    // 0x1810fb6e5: cmp dword ptr [rbp - 0x20], edx
    *(bytes<0>*)<sym> = 0xff000001;

    // 0x1810fb712: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v8248;

    // 0x1810fb71f: mov qword ptr [rbp - 0xe0], rdi
    *(uint8_t*)0x7fff001fed57 = 0x55;
    *(uint8_t*)0x7fff001fed56 = 0xa;
    *(uint8_t*)0x7fff001fed55 = 0x7d;
    *(uint8_t*)0x7fff001fed54 = 0x8f;
    *(uint8_t*)0x7fff001fed53 = 0x97;
    *(uint8_t*)0x7fff001fed52 = 0xa1;
    *(uint8_t*)0x7fff001fed51 = 0xe1;
    *(uint64_t*)0x7fff001fed50 = v8081;

    // 0x1810fb72d: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v8296;

    // 0x1810fb746: mov dword ptr [rbp - 0x90], eax
    *(uint32_t*)0x7fff001feda0 = 0x7d8f97;

    // 0x1810fb750: mov dword ptr [rbp - 0x98], eax
    *(uint32_t*)0x7fff001fed98 = 0xa1e180;

    // 0x1810fb76e: cmp esi, r10d
    *(bytes<0>*)<sym> = 0xffa1e180;

    // 0x1810fb778: test ecx, 0xffffff
    *(bytes<0>*)<sym> = 0x5e1e80;

    // 0x1810fb791: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v8451;

    // 0x1810fb7a3: cmp eax, r10d
    *(bytes<0>*)<sym> = 0x1000;

    // 0x1810fb7b0: cmp dword ptr [rbp - 0x20], r15d
    *(bytes<0>*)<sym> = 0xff7d8f98;

    // 0x1810fb7b9: test ecx, 0xffffff
    *(bytes<0>*)<sym> = 0x827068;

    // 0x1810fb7cb: test edi, 0xffffff
    *(bytes<0>*)<sym> = 0x827068;

    // 0x1810fb7e0: cmp esi, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810fb7fc: test eax, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810fb811: test edi, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810fb82b: mov qword ptr [rbp - 0x128], rsi
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x97;
    *(uint8_t*)0x7fff001fed0a = 0xa1;
    *(uint8_t*)0x7fff001fed09 = 0xe1;
    *(uint64_t*)0x7fff001fed08 = v8723;

    // 0x1810fb83b: mov qword ptr [rbp - 0x130], rdi
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0xa1;
    *(uint8_t*)0x7fff001fed01 = 0xe1;
    *(uint64_t*)0x7fff001fed00 = v8746;

    // 0x1810fb844: cmp dword ptr [rbp - 0x98], edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810fb854: mov qword ptr [rbp - 0x98], r9
    *(uint64_t*)0x7fff001fed98 = v8789;

    // 0x1810fb862: cmp dword ptr [rbp - 0x90], edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810fb86f: test edi, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810fb889: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001feda0 = v8885;

    // 0x1810fb9ae: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v9257;

    // 0x1810fba7e: cmp r8d, r9d
    *(bytes<0>*)<sym> = 0xff9256f9;

    // 0x1810fba8d: cmp ecx, r9d
    *(bytes<0>*)<sym> = 0x20;

    // 0x1810fbabd: cmp eax, r8d
    *(bytes<0>*)<sym> = 0xff88b544;

    // 0x1810fbac6: test esi, 0xffffff
    *(bytes<0>*)<sym> = 0x774abc;

    // 0x1810fbad4: cmp r10d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810fbb0c: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v9709;

    // 0x1810fbb21: mov qword ptr [rbp - 0x28], r15
    *(uint64_t*)0x7fff001fee08 = v9742;

    // 0x1810fbb2e: cmp r10d, r9d
    *(bytes<0>*)<sym> = 0x30;

    // 0x1810fbb3f: cmp ecx, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810fbb5f: mov qword ptr [rbp - 0x10], r10
    *(uint64_t*)0x7fff001fee20 = v9843;

    // 0x1810fbc17: mov qword ptr [rbp - 0x20], r9
    *(uint64_t*)0x7fff001fee10 = v9905;

    // 0x1810fbc8c: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xfa76442c2c5b34b6;

    // 0x1810fbcd7: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v10264;

    // 0x1810fbd4a: mov qword ptr [rbp - 0x88], r12
    *(uint64_t*)0x7fff001feda8 = v10421;

    // 0x1810fbd62: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v10450;

    // 0x1810fbd8f: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfdf001d3a0ce24a9;

    // 0x1810fbd95: mov dword ptr [rbp - 0x40], edx
    *(uint32_t*)0x7fff001fedf0 = 0x0;

    // 0x1810fbdd6: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x4ecfb6eda8ed73f8;

    // 0x1810fbddd: mov dword ptr [rbp - 0xb0], edi
    *(uint32_t*)0x7fff001fed80 = 0x0;

    // 0x1810fbe1b: mov qword ptr [rdx + rcx], r13
    *(uint8_t*)0x7fff001fec97 = 0x28;
    *(uint8_t*)0x7fff001fec96 = 0x7b;
    *(uint8_t*)0x7fff001fec95 = 0x8a;
    *(uint8_t*)0x7fff001fec94 = 0x5a;
    *(uint8_t*)0x7fff001fec93 = 0xca;
    *(uint8_t*)0x7fff001fec92 = 0x93;
    *(uint8_t*)0x7fff001fec91 = 0x39;
    *(uint64_t*)0x7fff001fec90 = v10673;

    // 0x1810fbe44: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x9083f46a51b58e41;

    // 0x1810fbe4d: mov dword ptr [rbp - 0xac], edx
    *(uint32_t*)0x7fff001fed84 = 0x0;

    // 0x1810fbe7f: mov qword ptr [rbp - 0x28], r11
    *(uint64_t*)0x7fff001fee08 = v10801;

    // 0x1810fbed1: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = 0x4a;
    *(uint8_t*)0x7fff001fed16 = 0x1e;
    *(uint8_t*)0x7fff001fed15 = 0xb;
    *(uint8_t*)0x7fff001fed14 = 0x65;
    *(uint8_t*)0x7fff001fed13 = 0xec;
    *(uint8_t*)0x7fff001fed12 = 0xec;
    *(uint8_t*)0x7fff001fed11 = 0xf4;
    *(uint64_t*)0x7fff001fed10 = v10913;

    // 0x1810fbee2: mov qword ptr [rbp - 0x80], rdi
    *(uint64_t*)0x7fff001fedb0 = v10934;

    // 0x1810fbf1a: mov qword ptr [rbp - 8], rdi
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v11015;

    // 0x1810fbf3e: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v11062;

    // 0x1810fbf45: mov qword ptr [rbp - 0x48], rdi
    *(uint64_t*)0x7fff001fede8 = v11086;

    // 0x1810fbf5d: mov qword ptr [rbp - 0x10], r11
    *(uint64_t*)0x7fff001fee20 = v10967;

    // 0x1810fbf68: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v11132;

    // 0x1810fbf75: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v11157;

    // 0x1810fbf83: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t544;
    *(uint8_t*)0x7fff001fed8e = t545;
    *(uint8_t*)0x7fff001fed8d = t546;
    *(uint8_t*)0x7fff001fed8c = t547;
    *(uint8_t*)0x7fff001fed8b = t548;
    *(uint8_t*)0x7fff001fed8a = t549;
    *(uint8_t*)0x7fff001fed89 = t550;
    *(uint64_t*)0x7fff001fed88 = v11179;

    // 0x1810fbf8a: mov r12d, dword ptr [rbp - 0x100]
    *(bytes<0>*)<sym> = t551;

    // 0x1810fbfd0: cmp ecx, esi
    *(bytes<0>*)<sym> = 0xfffffe01;

    // 0x1810fbfd7: cmp edx, esi
    *(bytes<0>*)<sym> = 0xff5e1e01;

    // 0x1810fbff4: cmp esi, eax
    *(bytes<0>*)<sym> = 0xffffff69;

    // 0x1810fc009: cmp eax, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810fc067: cmp dword ptr [rbp - 0x34], r8d
    *(bytes<0>*)<sym> = 0xfffffe01;

    // 0x1810fc072: cmp eax, r8d
    *(bytes<0>*)<sym> = 0xfffffe01;

    // 0x1810fc097: cmp r8d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810fc0b1: cmp esi, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810fc11b: mov ecx, esi
    *(bytes<0>*)<sym> = t552;

    // 0x1810fc11d: and ecx, eax
    *(bytes<0>*)<sym> = t553;

    // 0x1810fc11f: add ecx, ecx
    *(bytes<0>*)<sym> = t554;

    // 0x1810fc121: lea edx, [rsi + rax]
    *(bytes<0>*)<sym> = t555;

    // 0x1810fc124: and edx, r9d
    *(bytes<0>*)<sym> = t556;

    // 0x1810fc127: neg ecx
    *(bytes<0>*)<sym> = t557;

    // 0x1810fc129: lea r15d, [rsi + rcx]
    *(bytes<0>*)<sym> = t558;

    // 0x1810fc12d: add r15d, 0x34abf6
    *(bytes<0>*)<sym> = t559;

    // 0x1810fc134: and r15d, r9d
    *(bytes<0>*)<sym> = t560;

    // 0x1810fc145: and ecx, 0xffdda9f8
    *(bytes<0>*)<sym> = t561;

    // 0x1810fc14e: cmp edx, eax
    *(bytes<0>*)<sym> = t562;

    // 0x1810fc157: cmp r15d, edx
    *(bytes<0>*)<sym> = t563;

    // 0x1810fc15e: add edi, r10d
    *(bytes<0>*)<sym> = t564;

    // 0x1810fc166: lea edx, [rdi + rax]
    *(bytes<0>*)<sym> = t565;

    // 0x1810fc16c: sub edx, ecx
    *(bytes<0>*)<sym> = t566;

    // 0x1810fc16e: sub edx, r11d
    *(bytes<0>*)<sym> = t567;

    // 0x1810fc180: and r8d, edx
    *(bytes<0>*)<sym> = t568;

    // 0x1810fc183: and r9d, edx
    *(bytes<0>*)<sym> = t569;

    // 0x1810fc191: and esi, 0x4106
    *(bytes<0>*)<sym> = t570;

    // 0x1810fc199: cmp r8d, eax
    *(bytes<0>*)<sym> = t571;

    // 0x1810fc1a1: test edi, 0xffffff
    *(bytes<0>*)<sym> = t572;

    // 0x1810fc1aa: and eax, r10d
    *(bytes<0>*)<sym> = t573;

    // 0x1810fc1ad: or eax, edx
    *(bytes<0>*)<sym> = t574;

    // 0x1810fc1b1: cmp r9d, r8d
    *(bytes<0>*)<sym> = t575;

    // 0x1810fc1bf: mov qword ptr [rdi], r8
    *(uint64_t*)0x7fff001fee40 = v12097;

    // 0x1810fc1c9: mov qword ptr [rdi + 8], r8
    *(uint8_t*)0x7fff001fee4f = t576;
    *(uint8_t*)0x7fff001fee4e = t577;
    *(uint8_t*)0x7fff001fee4d = t578;
    *(uint8_t*)0x7fff001fee4c = t579;
    *(uint8_t*)0x7fff001fee4b = t580;
    *(uint8_t*)0x7fff001fee4a = t581;
    *(uint8_t*)0x7fff001fee49 = t582;
    *(uint64_t*)0x7fff001fee48 = v12110;

    // 0x1810fc1cd: mov qword ptr [rdi + 0x38], r12
    *(uint8_t*)0x7fff001fee7f = t583;
    *(uint8_t*)0x7fff001fee7e = t584;
    *(uint8_t*)0x7fff001fee7d = t585;
    *(uint8_t*)0x7fff001fee7c = t586;
    *(uint8_t*)0x7fff001fee7b = t587;
    *(uint8_t*)0x7fff001fee7a = t588;
    *(uint8_t*)0x7fff001fee79 = t589;
    *(uint64_t*)0x7fff001fee78 = v11774;

    // 0x1810fc1d7: or ecx, r11d
    *(bytes<0>*)<sym> = t590;

    // 0x1810fc1da: neg ecx
    *(bytes<0>*)<sym> = t591;

    // 0x1810fc1de: test ecx, 0xffffff
    *(bytes<0>*)<sym> = t592;

    // 0x1810fc1e8: and edi, r11d
    *(bytes<0>*)<sym> = t593;

    // 0x1810fc1eb: or edi, edx
    *(bytes<0>*)<sym> = t594;

    // 0x1810fc1ed: or edi, esi
    *(bytes<0>*)<sym> = t595;

    // 0x1810fc1ef: add eax, r14d
    *(bytes<0>*)<sym> = t596;

    // 0x1810fc1f2: sub eax, edi
    *(bytes<0>*)<sym> = t597;

    // 0x1810fc1f4: add eax, 0xffffa083
    *(bytes<0>*)<sym> = t598;

    // 0x1810fc25b: mov qword ptr [r8 + 0x78], rbx
    *(uint8_t*)0x7fff001feebf = t599;
    *(uint8_t*)0x7fff001feebe = t600;
    *(uint8_t*)0x7fff001feebd = t601;
    *(uint8_t*)0x7fff001feebc = t602;
    *(uint8_t*)0x7fff001feebb = t603;
    *(uint8_t*)0x7fff001feeba = t604;
    *(uint8_t*)0x7fff001feeb9 = t605;
    *(uint64_t*)0x7fff001feeb8 = v12357;

    // 0x1810fc28d: cmp r9d, 0x27
    *(bytes<0>*)<sym> = 0xa1e180;

    // 0x1810fc2ab: test ecx, 0xffffff
    *(bytes<0>*)<sym> = 0x7d8f97;

    // 0x1810fc333: mov qword ptr [r12 + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = t606;
    *(uint8_t*)0x7fff001feec6 = t607;
    *(uint8_t*)0x7fff001feec5 = t608;
    *(uint8_t*)0x7fff001feec4 = t609;
    *(uint8_t*)0x7fff001feec3 = t610;
    *(uint8_t*)0x7fff001feec2 = t611;
    *(uint8_t*)0x7fff001feec1 = t612;
    *(uint64_t*)0x7fff001feec0 = v12661;

    // 0x1810fc39e: mov qword ptr [r12 + 0xc0], rax
    *(uint64_t*)0x7fff001fef00 = v12754;

    // 0x1810fc3bb: shl edx, 0xc
    *(bytes<0>*)<sym> = t613;

    // 0x1810fc3be: lea ecx, [rdx + rax]
    *(bytes<0>*)<sym> = t614;

    // 0x1810fc3c1: and edx, eax
    *(bytes<0>*)<sym> = t615;

    // 0x1810fc3c3: sub ecx, edx
    *(bytes<0>*)<sym> = t616;

    // 0x1810fc450: mov qword ptr [r12 + 0xc8], rsi
    *(uint8_t*)0x7fff001fef0f = t617;
    *(uint8_t*)0x7fff001fef0e = t618;
    *(uint8_t*)0x7fff001fef0d = t619;
    *(uint8_t*)0x7fff001fef0c = t620;
    *(uint8_t*)0x7fff001fef0b = t621;
    *(uint8_t*)0x7fff001fef0a = t622;
    *(uint8_t*)0x7fff001fef09 = t623;
    *(uint64_t*)0x7fff001fef08 = v13031;

    // 0x1810fc49c: mov qword ptr [r12 + 0x120], rsi
    *(uint8_t*)0x7fff001fef67 = t624;
    *(uint8_t*)0x7fff001fef66 = t625;
    *(uint8_t*)0x7fff001fef65 = t626;
    *(uint8_t*)0x7fff001fef64 = t627;
    *(uint8_t*)0x7fff001fef63 = t628;
    *(uint8_t*)0x7fff001fef62 = t629;
    *(uint8_t*)0x7fff001fef61 = t630;
    *(uint64_t*)0x7fff001fef60 = v13156;

    // 0x1810fc58e: mov qword ptr [r12 + 0x170], rsi
    *(uint64_t*)0x7fff001fefb0 = v13319;

    // 0x1810fc596: mov qword ptr [r12 + 0x188], rdx
    *(uint64_t*)0x7fff001fefc8 = v13472;

    // 0x1810fc59e: mov qword ptr [r12 + 0x180], rax
    *(uint64_t*)0x7fff001fefc0 = v13464;

    // 0x1810fc5e0: mov qword ptr [r12 + 0x190], rcx
    *(uint64_t*)0x7fff001fefd0 = v13568;

    // 0x1810fc639: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v13655;

    // 0x1810fc652: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v13684;

    // 0x180ddc15b: push rbp
    *(uint8_t*)0x7fff001fee37 = t631;
    *(uint8_t*)0x7fff001fee36 = t632;
    *(uint8_t*)0x7fff001fee35 = t633;
    *(uint8_t*)0x7fff001fee34 = t634;
    *(uint8_t*)0x7fff001fee33 = t635;
    *(uint8_t*)0x7fff001fee32 = t636;
    *(uint8_t*)0x7fff001fee31 = t637;
    *(uint64_t*)0x7fff001fee30 = v13853;

    // 0x180ddc16a: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x8d;
    *(uint8_t*)0x7fff001fede6 = 0x11;
    *(uint8_t*)0x7fff001fede5 = 0x47;
    *(uint8_t*)0x7fff001fede4 = 0x7c;
    *(uint8_t*)0x7fff001fede3 = 0x72;
    *(uint8_t*)0x7fff001fede2 = 0x8c;
    *(uint8_t*)0x7fff001fede1 = 0xac;
    *(uint64_t*)0x7fff001fede0 = v13880;

    // 0x180ddc173: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t638;
    *(uint8_t*)0x7fff001fedd6 = t639;
    *(uint8_t*)0x7fff001fedd5 = t640;
    *(uint8_t*)0x7fff001fedd4 = t641;
    *(uint8_t*)0x7fff001fedd3 = t642;
    *(uint8_t*)0x7fff001fedd2 = t643;
    *(uint8_t*)0x7fff001fedd1 = t644;
    *(uint64_t*)0x7fff001fedd0 = v13893;

    // 0x180ddc196: cmp r11, rax
    *(bytes<0>*)<sym> = 0xf81b941a050ea454;

    // 0x180ddc1a9: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xa2e7d50ef7c42e8;

    // 0x180ddc1c1: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xa2e7d50ef7c42e7;

    // 0x180ddc1c7: mov byte ptr [rbp - 2], cl
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x180ddc230: mov qword ptr [rbp - 0xd0], rdi
    *(uint8_t*)0x7fff001fed67 = t645;
    *(uint8_t*)0x7fff001fed66 = t646;
    *(uint8_t*)0x7fff001fed65 = t647;
    *(uint8_t*)0x7fff001fed64 = t648;
    *(uint8_t*)0x7fff001fed63 = t649;
    *(uint8_t*)0x7fff001fed62 = t650;
    *(uint8_t*)0x7fff001fed61 = t651;
    *(uint64_t*)0x7fff001fed60 = v14063;

    // 0x180ddc23f: mov qword ptr [rbp - 0xc0], r10
    *(uint8_t*)0x7fff001fed77 = t652;
    *(uint8_t*)0x7fff001fed76 = t653;
    *(uint8_t*)0x7fff001fed75 = t654;
    *(uint8_t*)0x7fff001fed74 = t655;
    *(uint8_t*)0x7fff001fed73 = t656;
    *(uint8_t*)0x7fff001fed72 = t657;
    *(uint8_t*)0x7fff001fed71 = t658;
    *(uint64_t*)0x7fff001fed70 = v14076;

    // 0x180ddc24b: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x1;
    *(uint8_t*)0x7fff001feddb = 0x7f;
    *(uint8_t*)0x7fff001fedda = 0xff;
    *(uint8_t*)0x7fff001fedd9 = 0xb6;
    *(uint64_t*)0x7fff001fedd8 = v14094;

    // 0x180ddc254: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = t659;
    *(uint8_t*)0x7fff001fed6e = t660;
    *(uint8_t*)0x7fff001fed6d = t661;
    *(uint8_t*)0x7fff001fed6c = t662;
    *(uint8_t*)0x7fff001fed6b = t663;
    *(uint8_t*)0x7fff001fed6a = t664;
    *(uint8_t*)0x7fff001fed69 = t665;
    *(uint64_t*)0x7fff001fed68 = v14107;

    // 0x180ddc263: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = t666;
    *(uint8_t*)0x7fff001fee06 = t667;
    *(uint8_t*)0x7fff001fee05 = t668;
    *(uint8_t*)0x7fff001fee04 = t669;
    *(uint8_t*)0x7fff001fee03 = t670;
    *(uint8_t*)0x7fff001fee02 = t671;
    *(uint8_t*)0x7fff001fee01 = t672;
    *(uint64_t*)0x7fff001fee00 = v14120;

    // 0x180ddc26f: mov qword ptr [rbp - 0xd8], rdi
    *(uint8_t*)0x7fff001fed5f = t673;
    *(uint8_t*)0x7fff001fed5e = t674;
    *(uint8_t*)0x7fff001fed5d = t675;
    *(uint8_t*)0x7fff001fed5c = t676;
    *(uint8_t*)0x7fff001fed5b = t677;
    *(uint8_t*)0x7fff001fed5a = t678;
    *(uint8_t*)0x7fff001fed59 = t679;
    *(uint64_t*)0x7fff001fed58 = v14133;

    // 0x180ddc276: mov qword ptr [rbp - 0xb0], r12
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x7f;
    *(uint8_t*)0x7fff001fed84 = 0xff;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x1f;
    *(uint8_t*)0x7fff001fed81 = 0xee;
    *(uint64_t*)0x7fff001fed80 = v12669;

    // 0x180ddc28f: mov qword ptr [rdi + rsi], r8
    *(uint8_t*)0x7fff001ff077 = 0x0;
    *(uint8_t*)0x7fff001ff076 = 0x0;
    *(uint8_t*)0x7fff001ff075 = 0x0;
    *(uint8_t*)0x7fff001ff074 = 0x0;
    *(uint8_t*)0x7fff001ff073 = 0x0;
    *(uint8_t*)0x7fff001ff072 = 0x0;
    *(uint8_t*)0x7fff001ff071 = 0x0;
    *(uint64_t*)0x7fff001ff070 = v14036;

    // 0x180ddc2b7: mov qword ptr [rbp - 0xb8], r9
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x7f;
    *(uint8_t*)0x7fff001fed7c = 0xff;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x1f;
    *(uint8_t*)0x7fff001fed79 = 0xf0;
    *(uint64_t*)0x7fff001fed78 = v13948;

    // 0x180ddc3c1: mov qword ptr [rbp - 0x48], r14
    *(uint8_t*)0x7fff001fedef = 0xba;
    *(uint8_t*)0x7fff001fedee = 0x1a;
    *(uint8_t*)0x7fff001feded = 0x2;
    *(uint8_t*)0x7fff001fedec = 0x11;
    *(uint8_t*)0x7fff001fedeb = 0xc3;
    *(uint8_t*)0x7fff001fedea = 0xc3;
    *(uint8_t*)0x7fff001fede9 = 0x98;
    *(uint64_t*)0x7fff001fede8 = v14517;

    // 0x180ddc413: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x180405bcb24abdef;

    // 0x180ddc424: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v14631;

    // 0x180ddc443: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v14652;

    // 0x180ddc4e0: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x64;
    *(uint8_t*)0x7fff001fedb6 = 0x66;
    *(uint8_t*)0x7fff001fedb5 = 0x21;
    *(uint8_t*)0x7fff001fedb4 = 0x42;
    *(uint8_t*)0x7fff001fedb3 = 0x7d;
    *(uint8_t*)0x7fff001fedb2 = 0x51;
    *(uint8_t*)0x7fff001fedb1 = 0xea;
    *(uint64_t*)0x7fff001fedb0 = v14827;

    // 0x180ddc4fb: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fee20 = v14867;

    // 0x180ddc508: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v14891;

    // 0x180ddc536: mov qword ptr [rbp - 0x98], r13
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v14787;

    // 0x180ddc570: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = 0x46;
    *(uint8_t*)0x7fff001fedbe = 0xb7;
    *(uint8_t*)0x7fff001fedbd = 0x5e;
    *(uint8_t*)0x7fff001fedbc = 0xf2;
    *(uint8_t*)0x7fff001fedbb = 0x10;
    *(uint8_t*)0x7fff001fedba = 0x80;
    *(uint8_t*)0x7fff001fedb9 = 0x71;
    *(uint64_t*)0x7fff001fedb8 = v15019;

    // 0x180ddc5a5: mov qword ptr [rbp - 0x38], r10
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v15083;

    // 0x180ddc5b3: mov qword ptr [rbp - 0xa0], rbx
    *(uint8_t*)0x7fff001fed97 = 0x22;
    *(uint8_t*)0x7fff001fed96 = 0xbc;
    *(uint8_t*)0x7fff001fed95 = 0x75;
    *(uint8_t*)0x7fff001fed94 = 0x5e;
    *(uint8_t*)0x7fff001fed93 = 0xb9;
    *(uint8_t*)0x7fff001fed92 = 0x2c;
    *(uint8_t*)0x7fff001fed91 = 0x94;
    *(uint64_t*)0x7fff001fed90 = v15112;

    // 0x180ddc69b: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v15380;

    // 0x180ddc6e8: cmp rbx, rcx
    *(bytes<0>*)<sym> = t680;

    // 0x180ddc6fb: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v15487;

    // 0x180ddc752: mov qword ptr [rbp - 0x68], r11
    *(uint8_t*)0x7fff001fedcf = 0x2c;
    *(uint8_t*)0x7fff001fedce = 0x20;
    *(uint8_t*)0x7fff001fedcd = 0x83;
    *(uint8_t*)0x7fff001fedcc = 0xed;
    *(uint8_t*)0x7fff001fedcb = 0x2a;
    *(uint8_t*)0x7fff001fedca = 0xbc;
    *(uint8_t*)0x7fff001fedc9 = 0xb0;
    *(uint64_t*)0x7fff001fedc8 = v13906;

    // 0x180ddc756: cmp r11, rax
    *(bytes<0>*)<sym> = 0x6c21610c4d8dd509;

    // 0x180ddc759: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x180ddc769: cmp r11, rax
    *(bytes<0>*)<sym> = 0x6c21610c4d8dd50a;

    // 0x180ddc874: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v15945;

    // 0x180ddc890: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v15975;

    // 0x180ddc8c8: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = 0x35;
    *(uint8_t*)0x7fff001fee0e = 0x2;
    *(uint8_t*)0x7fff001fee0d = 0x1;
    *(uint8_t*)0x7fff001fee0c = 0x77;
    *(uint8_t*)0x7fff001fee0b = 0x29;
    *(uint8_t*)0x7fff001fee0a = 0x6c;
    *(uint8_t*)0x7fff001fee09 = 0x1e;
    *(uint64_t*)0x7fff001fee08 = v16061;

    // 0x180ddc8dc: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t681;
    *(uint8_t*)0x7fff001fee26 = t682;
    *(uint8_t*)0x7fff001fee25 = t683;
    *(uint8_t*)0x7fff001fee24 = t684;
    *(uint8_t*)0x7fff001fee23 = t685;
    *(uint8_t*)0x7fff001fee22 = t686;
    *(uint8_t*)0x7fff001fee21 = t687;
    *(uint64_t*)0x7fff001fee20 = v16091;

    // 0x180ddc9a0: mov qword ptr [r10], r8
    *(uint8_t*)0x7fff001fee47 = 0x35;
    *(uint8_t*)0x7fff001fee46 = 0x2;
    *(uint8_t*)0x7fff001fee45 = 0x1;
    *(uint8_t*)0x7fff001fee44 = 0x77;
    *(uint8_t*)0x7fff001fee43 = 0x29;
    *(uint8_t*)0x7fff001fee42 = 0x6c;
    *(uint8_t*)0x7fff001fee41 = 0x1e;
    *(uint64_t*)0x7fff001fee40 = v16322;

    // 0x180ddc9a3: mov qword ptr [r10 + 8], rsi
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v16312;

    // 0x180ddc9bf: mov qword ptr [r10 + 0x38], rsi
    *(uint8_t*)0x7fff001fee7f = t688;
    *(uint8_t*)0x7fff001fee7e = t689;
    *(uint8_t*)0x7fff001fee7d = t690;
    *(uint8_t*)0x7fff001fee7c = t691;
    *(uint8_t*)0x7fff001fee7b = t692;
    *(uint8_t*)0x7fff001fee7a = t693;
    *(uint8_t*)0x7fff001fee79 = t694;
    *(uint64_t*)0x7fff001fee78 = v16362;

    // 0x180ddc9d8: mov qword ptr [r10 + 0x78], rsi
    *(uint8_t*)0x7fff001feebf = t695;
    *(uint8_t*)0x7fff001feebe = t696;
    *(uint8_t*)0x7fff001feebd = t697;
    *(uint8_t*)0x7fff001feebc = t698;
    *(uint8_t*)0x7fff001feebb = t699;
    *(uint8_t*)0x7fff001feeba = t700;
    *(uint8_t*)0x7fff001feeb9 = t701;
    *(uint64_t*)0x7fff001feeb8 = v16397;

    // 0x180ddca04: mov qword ptr [r10 + 0x80], r8
    *(uint8_t*)0x7fff001feec7 = t702;
    *(uint8_t*)0x7fff001feec6 = t703;
    *(uint8_t*)0x7fff001feec5 = t704;
    *(uint8_t*)0x7fff001feec4 = t705;
    *(uint8_t*)0x7fff001feec3 = t706;
    *(uint8_t*)0x7fff001feec2 = t707;
    *(uint8_t*)0x7fff001feec1 = t708;
    *(uint64_t*)0x7fff001feec0 = v16449;

    // 0x180ddca53: mov qword ptr [r10 + 0xc0], r8
    *(uint64_t*)0x7fff001fef00 = v16541;

    // 0x180ddca88: mov qword ptr [r10 + 0xc8], rsi
    *(uint8_t*)0x7fff001fef0f = t709;
    *(uint8_t*)0x7fff001fef0e = t710;
    *(uint8_t*)0x7fff001fef0d = t711;
    *(uint8_t*)0x7fff001fef0c = t712;
    *(uint8_t*)0x7fff001fef0b = t713;
    *(uint8_t*)0x7fff001fef0a = t714;
    *(uint8_t*)0x7fff001fef09 = t715;
    *(uint64_t*)0x7fff001fef08 = v16597;

    // 0x180ddcb11: mov qword ptr [r10 + 0x198], r8
    *(uint64_t*)0x7fff001fefd8 = v16755;

    // 0x180ddcb35: mov qword ptr [r10 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v16810;

    // 0x180ddcb69: mov qword ptr [r10 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v16863;

    // 0x180390c55: test rax, rax
    *(bytes<0>*)<sym> = v17038;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff05f = 0x0;
    *(uint8_t*)0x7fff001ff05e = 0x0;
    *(uint8_t*)0x7fff001ff05d = 0x0;
    *(uint8_t*)0x7fff001ff05c = 0x0;
    *(uint8_t*)0x7fff001ff05b = 0x0;
    *(uint8_t*)0x7fff001ff05a = 0x0;
    *(uint8_t*)0x7fff001ff059 = 0x0;
    *(uint128_t*)0x7fff001ff058 = 0x0;
    *(uint8_t*)0x7fff001ff057 = 0x0;
    *(uint8_t*)0x7fff001ff056 = 0x0;
    *(uint8_t*)0x7fff001ff055 = 0x0;
    *(uint8_t*)0x7fff001ff054 = 0x0;
    *(uint8_t*)0x7fff001ff053 = 0x0;
    *(uint8_t*)0x7fff001ff052 = 0x0;
    *(uint8_t*)0x7fff001ff051 = 0x0;
    *(uint8_t*)0x7fff001ff050 = 0x0;
    *(uint8_t*)0x7fff001ff04f = 0x0;
    *(uint8_t*)0x7fff001ff04e = 0x0;
    *(uint8_t*)0x7fff001ff04d = 0x0;
    *(uint8_t*)0x7fff001ff04c = 0x0;
    *(uint8_t*)0x7fff001ff04b = 0x0;
    *(uint8_t*)0x7fff001ff04a = 0x0;
    *(uint8_t*)0x7fff001ff049 = 0x0;
    *(uint128_t*)0x7fff001ff048 = 0x0;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t716;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff047 = v2633;
    *(uint8_t*)0x7fff001ff046 = v2634;
    *(uint8_t*)0x7fff001ff045 = v2635;
    *(uint8_t*)0x7fff001ff044 = v2636;
    *(uint8_t*)0x7fff001ff043 = v2637;
    *(uint8_t*)0x7fff001ff042 = v2638;
    *(uint8_t*)0x7fff001ff041 = v2639;
    *(uint8_t*)0x7fff001ff040 = v2640;
    *(uint8_t*)0x7fff001ff03f = v13481;
    *(uint8_t*)0x7fff001ff03e = v13482;
    *(uint8_t*)0x7fff001ff03d = v13483;
    *(uint8_t*)0x7fff001ff03c = v13484;
    *(uint8_t*)0x7fff001ff03b = v13485;
    *(uint8_t*)0x7fff001ff03a = v13486;
    *(uint8_t*)0x7fff001ff039 = v13487;
    *(uint128_t*)0x7fff001ff038 = v17124;
    *(uint8_t*)0x7fff001ff037 = 0x0;
    *(uint8_t*)0x7fff001ff036 = 0x0;
    *(uint8_t*)0x7fff001ff035 = 0x0;
    *(uint8_t*)0x7fff001ff034 = 0x0;
    *(uint8_t*)0x7fff001ff033 = 0x0;
    *(uint8_t*)0x7fff001ff032 = 0x0;
    *(uint8_t*)0x7fff001ff031 = 0x0;
    *(uint8_t*)0x7fff001ff030 = 0x0;
    *(uint8_t*)0x7fff001ff02f = 0x0;
    *(uint8_t*)0x7fff001ff02e = 0x0;
    *(uint8_t*)0x7fff001ff02d = 0x0;
    *(uint8_t*)0x7fff001ff02c = 0x0;
    *(uint8_t*)0x7fff001ff02b = 0x0;
    *(uint8_t*)0x7fff001ff02a = 0x0;
    *(uint8_t*)0x7fff001ff029 = 0x0;
    *(uint128_t*)0x7fff001ff028 = 0x0;
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x0;
    *(uint8_t*)0x7fff001ff024 = 0x0;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x0;
    *(uint8_t*)0x7fff001ff020 = 0x0;
    *(uint8_t*)0x7fff001ff01f = 0x0;
    *(uint8_t*)0x7fff001ff01e = 0x0;
    *(uint8_t*)0x7fff001ff01d = 0x0;
    *(uint8_t*)0x7fff001ff01c = 0x0;
    *(uint8_t*)0x7fff001ff01b = 0x0;
    *(uint8_t*)0x7fff001ff01a = 0x0;
    *(uint8_t*)0x7fff001ff019 = 0x0;
    *(uint128_t*)0x7fff001ff018 = 0x0;
    *(uint8_t*)0x7fff001ff017 = 0x0;
    *(uint8_t*)0x7fff001ff016 = 0x0;
    *(uint8_t*)0x7fff001ff015 = 0x0;
    *(uint8_t*)0x7fff001ff014 = 0x0;
    *(uint8_t*)0x7fff001ff013 = 0x0;
    *(uint8_t*)0x7fff001ff012 = 0x0;
    *(uint8_t*)0x7fff001ff011 = 0x0;
    *(uint8_t*)0x7fff001ff010 = 0x0;
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x0;
    *(uint8_t*)0x7fff001ff00b = 0x0;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0x0;
    *(uint128_t*)0x7fff001ff008 = 0x0;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t717;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff007 = v2554;
    *(uint8_t*)0x7fff001ff006 = v2555;
    *(uint8_t*)0x7fff001ff005 = v2556;
    *(uint8_t*)0x7fff001ff004 = v2557;
    *(uint8_t*)0x7fff001ff003 = v2558;
    *(uint8_t*)0x7fff001ff002 = v2559;
    *(uint8_t*)0x7fff001ff001 = v2560;
    *(uint8_t*)0x7fff001ff000 = v2561;
    *(uint8_t*)0x7fff001fefff = v2535;
    *(uint8_t*)0x7fff001feffe = v2536;
    *(uint8_t*)0x7fff001feffd = v2537;
    *(uint8_t*)0x7fff001feffc = v2538;
    *(uint8_t*)0x7fff001feffb = v2539;
    *(uint8_t*)0x7fff001feffa = v2540;
    *(uint8_t*)0x7fff001feff9 = v2541;
    *(uint128_t*)0x7fff001feff8 = v17245;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t718;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feff7 = v2543;
    *(uint8_t*)0x7fff001feff6 = v2544;
    *(uint8_t*)0x7fff001feff5 = v2545;
    *(uint8_t*)0x7fff001feff4 = v2546;
    *(uint8_t*)0x7fff001feff3 = v2547;
    *(uint8_t*)0x7fff001feff2 = v2548;
    *(uint8_t*)0x7fff001feff1 = v2549;
    *(uint8_t*)0x7fff001feff0 = v2550;
    *(uint8_t*)0x7fff001fefef = v13165;
    *(uint8_t*)0x7fff001fefee = v13166;
    *(uint8_t*)0x7fff001fefed = v13167;
    *(uint8_t*)0x7fff001fefec = v13168;
    *(uint8_t*)0x7fff001fefeb = v13169;
    *(uint8_t*)0x7fff001fefea = v13170;
    *(uint8_t*)0x7fff001fefe9 = v13171;
    *(uint128_t*)0x7fff001fefe8 = v17276;
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x0;
    *(uint8_t*)0x7fff001fefe4 = 0x0;
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x0;
    *(uint8_t*)0x7fff001fefe1 = 0x0;
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x0;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x0;
    *(uint128_t*)0x7fff001fefd8 = 0x0;
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t719;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefc7 = v2475;
    *(uint8_t*)0x7fff001fefc6 = v2476;
    *(uint8_t*)0x7fff001fefc5 = v2477;
    *(uint8_t*)0x7fff001fefc4 = v2478;
    *(uint8_t*)0x7fff001fefc3 = v2479;
    *(uint8_t*)0x7fff001fefc2 = v2480;
    *(uint8_t*)0x7fff001fefc1 = v2481;
    *(uint8_t*)0x7fff001fefbf = v2464;
    *(uint8_t*)0x7fff001fefbe = v2465;
    *(uint8_t*)0x7fff001fefbd = v2466;
    *(uint8_t*)0x7fff001fefbc = v2467;
    *(uint8_t*)0x7fff001fefbb = v2468;
    *(uint8_t*)0x7fff001fefba = v2469;
    *(uint8_t*)0x7fff001fefb9 = v2470;
    *(uint128_t*)0x7fff001fefb8 = v17367;
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint128_t*)0x7fff001fefa8 = 0x0;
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

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t720;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef97 = v16606;
    *(uint8_t*)0x7fff001fef96 = v16607;
    *(uint8_t*)0x7fff001fef95 = v16608;
    *(uint8_t*)0x7fff001fef94 = v16609;
    *(uint8_t*)0x7fff001fef93 = v16610;
    *(uint8_t*)0x7fff001fef92 = v16611;
    *(uint8_t*)0x7fff001fef91 = v16612;
    *(uint8_t*)0x7fff001fef8f = v16546;
    *(uint8_t*)0x7fff001fef8e = v16547;
    *(uint8_t*)0x7fff001fef8d = v16548;
    *(uint8_t*)0x7fff001fef8c = v16549;
    *(uint8_t*)0x7fff001fef8b = v16550;
    *(uint8_t*)0x7fff001fef8a = v16551;
    *(uint8_t*)0x7fff001fef89 = v16552;
    *(uint128_t*)0x7fff001fef88 = v17458;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t721;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef87 = v2376;
    *(uint8_t*)0x7fff001fef86 = v2377;
    *(uint8_t*)0x7fff001fef85 = v2378;
    *(uint8_t*)0x7fff001fef84 = v2379;
    *(uint8_t*)0x7fff001fef83 = v2380;
    *(uint8_t*)0x7fff001fef82 = v2381;
    *(uint8_t*)0x7fff001fef81 = v2382;
    *(uint8_t*)0x7fff001fef7f = v2357;
    *(uint8_t*)0x7fff001fef7e = v2358;
    *(uint8_t*)0x7fff001fef7d = v2359;
    *(uint8_t*)0x7fff001fef7c = v2360;
    *(uint8_t*)0x7fff001fef7b = v2361;
    *(uint8_t*)0x7fff001fef7a = v2362;
    *(uint8_t*)0x7fff001fef79 = v2363;
    *(uint128_t*)0x7fff001fef78 = v17489;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t722;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef77 = v2365;
    *(uint8_t*)0x7fff001fef76 = v2366;
    *(uint8_t*)0x7fff001fef75 = v2367;
    *(uint8_t*)0x7fff001fef74 = v2368;
    *(uint8_t*)0x7fff001fef73 = v2369;
    *(uint8_t*)0x7fff001fef72 = v2370;
    *(uint8_t*)0x7fff001fef71 = v2371;
    *(uint8_t*)0x7fff001fef70 = v2372;
    *(uint8_t*)0x7fff001fef6f = v2346;
    *(uint8_t*)0x7fff001fef6e = v2347;
    *(uint8_t*)0x7fff001fef6d = v2348;
    *(uint8_t*)0x7fff001fef6c = v2349;
    *(uint8_t*)0x7fff001fef6b = v2350;
    *(uint8_t*)0x7fff001fef6a = v2351;
    *(uint8_t*)0x7fff001fef69 = v2352;
    *(uint128_t*)0x7fff001fef68 = v17520;
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint8_t*)0x7fff001fef5f = 0x0;
    *(uint8_t*)0x7fff001fef5e = 0x0;
    *(uint8_t*)0x7fff001fef5d = 0x0;
    *(uint8_t*)0x7fff001fef5c = 0x0;
    *(uint8_t*)0x7fff001fef5b = 0x0;
    *(uint8_t*)0x7fff001fef5a = 0x0;
    *(uint8_t*)0x7fff001fef59 = 0x0;
    *(uint128_t*)0x7fff001fef58 = 0x0;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t723;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef57 = v2316;
    *(uint8_t*)0x7fff001fef56 = v2317;
    *(uint8_t*)0x7fff001fef55 = v2318;
    *(uint8_t*)0x7fff001fef54 = v2319;
    *(uint8_t*)0x7fff001fef53 = v2320;
    *(uint8_t*)0x7fff001fef52 = v2321;
    *(uint8_t*)0x7fff001fef51 = v2322;
    *(uint8_t*)0x7fff001fef4f = v16458;
    *(uint8_t*)0x7fff001fef4e = v16459;
    *(uint8_t*)0x7fff001fef4d = v16460;
    *(uint8_t*)0x7fff001fef4c = v16461;
    *(uint8_t*)0x7fff001fef4b = v16462;
    *(uint8_t*)0x7fff001fef4a = v16463;
    *(uint8_t*)0x7fff001fef49 = v16464;
    *(uint128_t*)0x7fff001fef48 = v17581;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t724;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef47 = v16406;
    *(uint8_t*)0x7fff001fef46 = v16407;
    *(uint8_t*)0x7fff001fef45 = v16408;
    *(uint8_t*)0x7fff001fef44 = v16409;
    *(uint8_t*)0x7fff001fef43 = v16410;
    *(uint8_t*)0x7fff001fef42 = v16411;
    *(uint8_t*)0x7fff001fef41 = v16412;
    *(uint8_t*)0x7fff001fef3f = v2275;
    *(uint8_t*)0x7fff001fef3e = v2276;
    *(uint8_t*)0x7fff001fef3d = v2277;
    *(uint8_t*)0x7fff001fef3c = v2278;
    *(uint8_t*)0x7fff001fef3b = v2279;
    *(uint8_t*)0x7fff001fef3a = v2280;
    *(uint8_t*)0x7fff001fef39 = v2281;
    *(uint128_t*)0x7fff001fef38 = v17612;
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint128_t*)0x7fff001fef28 = 0x0;
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x1;
    *(uint8_t*)0x7fff001fef1b = 0x7f;
    *(uint8_t*)0x7fff001fef1a = 0xff;
    *(uint8_t*)0x7fff001fef19 = 0xb6;
    *(uint128_t*)0x7fff001fef18 = 0x17fffb669;
    *(uint8_t*)0x7fff001fef17 = 0x0;
    *(uint8_t*)0x7fff001fef16 = 0x0;
    *(uint8_t*)0x7fff001fef15 = 0x0;
    *(uint8_t*)0x7fff001fef14 = 0x0;
    *(uint8_t*)0x7fff001fef13 = 0x0;
    *(uint8_t*)0x7fff001fef12 = 0x0;
    *(uint8_t*)0x7fff001fef11 = 0x0;
    *(uint8_t*)0x7fff001fef0f = 0x0;
    *(uint8_t*)0x7fff001fef0e = 0x0;
    *(uint8_t*)0x7fff001fef0d = 0x0;
    *(uint8_t*)0x7fff001fef0c = 0x0;
    *(uint8_t*)0x7fff001fef0b = 0x0;
    *(uint8_t*)0x7fff001fef0a = 0x0;
    *(uint8_t*)0x7fff001fef09 = 0x0;
    *(uint128_t*)0x7fff001fef08 = 0x0;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t725;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef07 = v16371;
    *(uint8_t*)0x7fff001fef06 = v16372;
    *(uint8_t*)0x7fff001fef05 = v16373;
    *(uint8_t*)0x7fff001fef04 = v16374;
    *(uint8_t*)0x7fff001fef03 = v16375;
    *(uint8_t*)0x7fff001fef02 = v16376;
    *(uint8_t*)0x7fff001fef01 = v16377;
    *(uint8_t*)0x7fff001feeff = v2146;
    *(uint8_t*)0x7fff001feefe = v2147;
    *(uint8_t*)0x7fff001feefd = v2148;
    *(uint8_t*)0x7fff001feefc = v2149;
    *(uint8_t*)0x7fff001feefb = v2150;
    *(uint8_t*)0x7fff001feefa = v2151;
    *(uint8_t*)0x7fff001feef9 = v2152;
    *(uint128_t*)0x7fff001feef8 = v17733;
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
    *(uint8_t*)0x7fff001feee7 = 0x0;
    *(uint8_t*)0x7fff001feee6 = 0x0;
    *(uint8_t*)0x7fff001feee5 = 0x0;
    *(uint8_t*)0x7fff001feee4 = 0x0;
    *(uint8_t*)0x7fff001feee3 = 0x0;
    *(uint8_t*)0x7fff001feee2 = 0x0;
    *(uint8_t*)0x7fff001feee1 = 0x0;
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x0;
    *(uint8_t*)0x7fff001feedb = 0x0;
    *(uint8_t*)0x7fff001feeda = 0x0;
    *(uint8_t*)0x7fff001feed9 = 0x0;
    *(uint128_t*)0x7fff001feed8 = 0x2;
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint128_t*)0x7fff001feec8 = 0x35020177296c1e46;

    // 0x181218d7e: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001feec8 = v17878;

    // 0x181218d8f: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001ff06f = 0x7;
    *(uint8_t*)0x7fff001ff06e = 0x4e;
    *(uint8_t*)0x7fff001ff06d = 0xc4;
    *(uint8_t*)0x7fff001ff06c = 0xff;
    *(uint8_t*)0x7fff001ff06b = 0xac;
    *(uint8_t*)0x7fff001ff06a = 0x81;
    *(uint8_t*)0x7fff001ff069 = 0x73;
    *(uint64_t*)0x7fff001ff068 = v17899;

    // 0x180d81611: push rbp
    *(uint8_t*)0x7fff001feeb7 = t726;
    *(uint8_t*)0x7fff001feeb6 = t727;
    *(uint8_t*)0x7fff001feeb5 = t728;
    *(uint8_t*)0x7fff001feeb4 = t729;
    *(uint8_t*)0x7fff001feeb3 = t730;
    *(uint8_t*)0x7fff001feeb2 = t731;
    *(uint8_t*)0x7fff001feeb1 = t732;
    *(uint64_t*)0x7fff001feeb0 = v17034;

    // 0x180d8174a: cmp r10, rcx
    *(bytes<0>*)<sym> = t733;

    // 0x180d81751: and esi, ebx
    *(bytes<0>*)<sym> = t734;

    // 0x180d81763: cmp rax, rcx
    *(bytes<0>*)<sym> = 0xdf73cc59c90d7076;

    // 0x180d8187a: cmp rbp, rcx
    *(bytes<0>*)<sym> = 0x6f12256752730bf;

    // 0x180d818ee: mov qword ptr [r12], rdi
    *(uint8_t*)0x7fff001feecf = t735;
    *(uint8_t*)0x7fff001feece = t736;
    *(uint8_t*)0x7fff001feecd = t737;
    *(uint8_t*)0x7fff001feecc = t738;
    *(uint8_t*)0x7fff001feecb = t739;
    *(uint8_t*)0x7fff001feeca = t740;
    *(uint8_t*)0x7fff001feec9 = t741;
    *(uint64_t*)0x7fff001feec8 = v18767;

    // 0x180d818ff: mov qword ptr [r12 + 0x120], r10
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x0;
    *(uint8_t*)0x7fff001fefeb = 0x0;
    *(uint8_t*)0x7fff001fefea = 0x0;
    *(uint8_t*)0x7fff001fefe9 = 0x0;
    *(uint64_t*)0x7fff001fefe8 = v18805;

    // 0x180d8191b: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001ff067 = 0x2c;
    *(uint8_t*)0x7fff001ff066 = 0x20;
    *(uint8_t*)0x7fff001ff065 = 0x83;
    *(uint8_t*)0x7fff001ff064 = 0xed;
    *(uint8_t*)0x7fff001ff063 = 0x2a;
    *(uint8_t*)0x7fff001ff062 = 0xbc;
    *(uint8_t*)0x7fff001ff061 = 0xb0;
    *(uint64_t*)0x7fff001ff060 = v18838;

    // 0x1803a15c4: call 0x180390039
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x1;
    *(uint8_t*)0x7fff001feec3 = 0x80;
    *(uint8_t*)0x7fff001feec2 = 0x3a;
    *(uint8_t*)0x7fff001feec1 = 0x15;
    *(uint64_t*)0x7fff001feec0 = 0x1803a15c9;
```
