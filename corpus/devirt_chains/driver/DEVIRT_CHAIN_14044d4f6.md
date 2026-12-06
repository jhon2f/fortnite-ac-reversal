# Devirtualized pseudocode — chain driver_14044d4f6

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14044d4f6` |
| seed | `0xbae2d4a718f3cbb` |
| insns_emulated | `3707` |
| expected_insns | `1056` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x143a` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 982 |
| raw mem_writes | 6505 |
| stmts after lifting | 2393 |
| constant-only writes before fold | 1145 |
| constant-only writes after fold  | 1145 |
| byte-stores coalesced | 132 |
| stmts killed by DCE | 608 |
| CSE duplicate RHS avoided | 63 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.50 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x143c
```

## CSE common sub-expressions

```
    t1 = (v3076 ^ v3074)
    t2 = (v3078 * v3074)
    t3 = (v3089 >> 0x3c)
    t4 = (v3098 >> 0x20)
    t5 = (v3100 >> (zext<64>(extract<7:0>(v3091)) & 0x3f))
    t6 = (v3107 ^ v3085)
    t7 = (v3123 ^ v3121)
    t8 = (v3125 * v3121)
    t9 = (v3136 >> 0x3c)
   t10 = (v3145 >> 0x20)
   t11 = (v3147 >> (zext<64>(extract<7:0>(v3138)) & 0x3f))
   t12 = (v3114 * v3074)
   t13 = (v3154 ^ v3132)
   t14 = (v3165 * v3121)
   t15 = (v3172 ^ v3161)
   t16 = (v3196 ^ v3183)
   t17 = (v3198 * v3183)
   t18 = (v3209 >> 0x3c)
   t19 = (v3218 >> 0x20)
   t20 = (v3220 >> (zext<64>(extract<7:0>(v3211)) & 0x3f))
   t21 = (v3234 ^ v3176)
   t22 = (v3227 ^ v3205)
   t23 = (v3243 * v3183)
   t24 = (v3250 ^ v3161)
   t25 = (v3272 ^ v3265)
   t26 = (v3274 | v3236)
   t27 = concat(0x0, ((v3378 == 1) ? 0x1 : 0x0))
   t28 = (v3384 ^ v3382)
   t29 = (v3386 * v3382)
   t30 = (v3397 >> 0x3c)
   t31 = (v3406 >> 0x20)
   t32 = (v3408 >> (zext<64>(extract<7:0>(v3399)) & 0x3f))
   t33 = (v3415 ^ v3393)
   t34 = (v3597 * v3382)
   t35 = (v3604 ^ v3161)
   t36 = concat(0x0, ((v3623 == 1) ? 0x1 : 0x0))
   t37 = zext<?>(v3629)
   t38 = (v3663 & v3650)
   t39 = (0x18 + v3476)
   t40 = (v3672 & v3650)
   t41 = (v3681 >> 0x23)
   t42 = zext<?>(v3698)
   t43 = (v3699 << 0x23)
   t44 = (v3707 | v3674)
   t45 = (v3804 * v3714)
   t46 = (v3821 * v3806)
   t47 = (v3823 - v3714)
   t48 = (v3846 + v3827)
   t49 = (v4351 >> 0x23)
   t50 = (v4392 & v3650)
   t51 = zext<?>(v4466)
   t52 = (v4481 >> 0x16)
   t53 = zext<?>(v4526)
   t54 = zext<?>(v4534)
   t55 = (v4542 >> 0x17)
   t56 = zext<?>(v4571)
   t57 = concat(0x0, (((~(v4589) & ~(v4593)) == 1) ? 0x1 : 0x0))
   t58 = zext<?>(v4614)
   t59 = zext<?>(v4625)
   t60 = zext<?>(v4649)
   t61 = (v4641 << 0x17)
   t62 = (v4535 | v4657)
   t63 = (v4694 >> 0x2d)
   t64 = (v4717 >> 0x2e)
   t65 = concat(0x0, (((~(v4735) & ~(v4739)) == 1) ? 0x1 : 0x0))
   t66 = zext<?>(v4743)
   t67 = concat(0x0, ((v4764 == 1) ? 0x1 : 0x0))
   t68 = zext<?>(v4768)
   t69 = zext<?>(v4776)
   t70 = zext<?>(v4919)
   t71 = zext<?>(v4928)
   t72 = (v4945 & v4664)
   t73 = (v4937 << 0x2e)
   t74 = (v4947 | v4954)
   t75 = (v4961 - v4981)
   t76 = (v4999 + v4989)
   t77 = (v5011 + v5021)
   t78 = zext<?>(v5050)
   t79 = zext<?>(v5053)
   t80 = (v5061 >> 0x18)
   t81 = concat(0x0, ((v5081 == 1) ? 0x1 : 0x0))
   t82 = zext<?>(v5089)
   t83 = (v5098 << 0x18)
   t84 = (v5054 | v5100)
   t85 = (v5114 >> 0x30)
   t86 = concat(0x0, ((v5135 == 1) ? 0x1 : 0x0))
   t87 = zext<?>(v5139)
   t88 = zext<?>(v5147)
   t89 = (v5156 & v5107)
   t90 = (v5148 << 0x30)
   t91 = (v5158 | v5165)
   t92 = concat(extract<63:8>(v5107), 0x1)
   t93 = (v4799 - v5172)
   t94 = (v5217 ^ v5213)
   t95 = (v5219 * v5213)
   t96 = (v5230 >> 0x3c)
   t97 = (v5239 >> 0x20)
   t98 = (v5241 >> (zext<64>(extract<7:0>(v5232)) & 0x3f))
   t99 = (v5248 ^ v5226)
  t100 = (v5255 * v5213)
  t101 = (v5262 ^ v3161)
  t102 = (v5288 ^ v5286)
  t103 = (v5290 * v5286)
  t104 = (v5301 >> 0x3c)
  t105 = (v5310 >> 0x20)
  t106 = (v5312 >> (zext<64>(extract<7:0>(v5303)) & 0x3f))
  t107 = (v5319 ^ v5297)
  t108 = (v5335 ^ v5333)
  t109 = (v5337 * v5333)
  t110 = (v5348 >> 0x3c)
  t111 = (v5357 >> 0x20)
  t112 = (v5359 >> (zext<64>(extract<7:0>(v5350)) & 0x3f))
  t113 = (v5326 * v5286)
  t114 = (v5366 ^ v5344)
  t115 = (v5377 * v5333)
  t116 = (v5373 ^ v5384)
  t117 = (v5397 ^ v5395)
  t118 = (v5399 * v5395)
  t119 = (v5410 >> 0x3c)
  t120 = (v5419 >> 0x20)
  t121 = (v5421 >> (zext<64>(extract<7:0>(v5412)) & 0x3f))
  t122 = (v5435 ^ v5388)
  t123 = (v5428 ^ v5406)
  t124 = (v5457 * v5395)
  t125 = (v5464 ^ v5384)
  t126 = (v5475 ^ v5468)
  t127 = (v5499 ^ v5497)
  t128 = (v5503 * v5497)
  t129 = (v5514 >> 0x3c)
  t130 = (v5523 >> 0x20)
  t131 = (v5525 >> (zext<64>(extract<7:0>(v5516)) & 0x3f))
  t132 = (v5532 ^ v5510)
  t133 = (v5539 * v5497)
  t134 = (v5546 ^ v5384)
  t135 = (v5557 ^ v5550)
  t136 = (v5598 + v5273)
  t137 = (v5600 * v3630)
  t138 = (v5634 - v5608)
  t139 = (v5648 | v5444)
  t140 = (v5650 | v5566)
  t141 = concat(0x0, ((v5669 == 1) ? 0x1 : 0x0))
  t142 = (v5677 ^ v5675)
  t143 = (v5679 * v5675)
  t144 = (v5690 >> 0x3c)
  t145 = (v5699 >> 0x20)
  t146 = (v5701 >> (zext<64>(extract<7:0>(v5692)) & 0x3f))
  t147 = zext<?>(v5715)
  t148 = (v5708 ^ v5686)
  t149 = (v5734 * v5675)
  t150 = (v5741 ^ v5384)
  t151 = (v5644 + v5608)
  t152 = (v5771 - v5763)
  t153 = (v5781 + v5773)
  t154 = (v5783 * v5716)
  t155 = (v5791 + v5763)
  t156 = (v6075 - v5795)
  t157 = (v6077 + 0x60d81)
  t158 = (v6219 - v5795)
  t159 = (v6241 ^ v6237)
  t160 = (v6243 * v6237)
  t161 = (v6254 >> 0x3c)
  t162 = (v6263 >> 0x20)
  t163 = (v6265 >> (zext<64>(extract<7:0>(v6256)) & 0x3f))
  t164 = (v6279 + v6229)
  t165 = (v6272 ^ v6250)
  t166 = (v6289 * v6237)
  t167 = (v6302 ^ v6300)
  t168 = (v6304 * v6300)
  t169 = (v6315 >> 0x3c)
  t170 = (v6324 >> 0x20)
  t171 = (v6326 >> (zext<64>(extract<7:0>(v6317)) & 0x3f))
  t172 = (v6333 ^ v6311)
  t173 = (v6340 * v6300)
  t174 = (v6347 ^ v6296)
  t175 = (v6360 ^ v6358)
  t176 = (v6362 * v6358)
  t177 = (v6373 >> 0x3c)
  t178 = (v6382 >> 0x20)
  t179 = (v6384 >> (zext<64>(extract<7:0>(v6375)) & 0x3f))
  t180 = (v6398 ^ v6351)
  t181 = (v6391 ^ v6369)
  t182 = (v6407 * v6358)
  t183 = (v6414 ^ v6296)
  t184 = (v6425 ^ v6418)
  t185 = (v6427 | v6400)
  t186 = (v6443 ^ v6441)
  t187 = (v6445 * v6441)
  t188 = (v6456 >> 0x3c)
  t189 = (v6465 >> 0x20)
  t190 = (v6467 >> (zext<64>(extract<7:0>(v6458)) & 0x3f))
  t191 = (v6474 ^ v6452)
  t192 = (v6481 * v6441)
  t193 = (v6488 ^ v6296)
  t194 = (v6499 ^ v6492)
  t195 = (v6535 - v6527)
  t196 = (v6501 | v6434)
  t197 = concat(0x0, ((v6563 == 1) ? 0x1 : 0x0))
  t198 = (v6239 ^ v6567)
  t199 = (v6569 * v6567)
  t200 = (v6580 >> 0x3c)
  t201 = (v6589 >> 0x20)
  t202 = (v6591 >> (zext<64>(extract<7:0>(v6582)) & 0x3f))
  t203 = (v6598 ^ v6576)
  t204 = (v6612 * v6567)
  t205 = (v6619 ^ v6296)
  t206 = (v6623 - v5795)
  t207 = (v6673 + v6665)
  t208 = (v6527 + v3424)
  t209 = (v6699 + v6691)
  t210 = (v6764 * v6766)
  t211 = (v6766 - v6738)
  t212 = (v6800 | v6782)
  t213 = (v6802 | v6793)
  t214 = (v6772 * v6809)
  t215 = (v6768 - v6738)
  t216 = (v6738 + v6829)
  t217 = (v6833 - v6829)
  t218 = (v6923 - v6921)
  t219 = (v6933 | v6816)
  t220 = (v6925 * v6940)
  t221 = (v6947 + v6921)
  t222 = (v6734 - v7131)
  t223 = (v7166 * v7164)
  t224 = (v7168 + v3714)
  t225 = (v7180 * v7187)
  t226 = (v7187 + v7193)
  t227 = (v7189 + v7193)
  t228 = (v7213 | v5616)
  t229 = (v7195 * v7215)
  t230 = (v7172 + v7222)
  t231 = (v7203 - v7222)
  t232 = (v7242 - v7222)
  t233 = (v7295 * v3630)
  t234 = (v7301 * v7297)
  t235 = (v7297 * v7307)
  t236 = (v7309 + v7061)
  t237 = (v7303 - v7061)
  t238 = (v7329 * v7336)
  t239 = (v7336 + v7321)
  t240 = (v7338 + v7321)
  t241 = (v7215 * v7342)
  t242 = (v7313 + v7358)
  t243 = (v7350 - v7358)
  t244 = (v7342 - v7358)
  t245 = (v7418 | v5437)
  t246 = concat(extract<63:8>(v7321), 0x0)
  t247 = (v7420 | v5477)
  t248 = concat(0x7fff001fee, ((v7447 == 0) ? 0x1 : 0x0))
  t249 = concat(0x7fff001fee, (((v7447 == 0) ? 0x1 : 0x0) & 0x5e))
  t250 = zext<?>(v7555)
  t251 = -(v7573)
  t252 = (v7575 * v7558)
  t253 = (v7587 - v7583)
  t254 = (v7607 + v7573)
  t255 = (v7634 - v7636)
  t256 = (v7669 - v7671)
  t257 = (v7704 - v7706)
  t258 = (v7741 - v7739)
  t259 = (v7774 - v7776)
  t260 = (v7778 * v6940)
  t261 = (v7786 + v7776)
  t262 = (v7811 - v7809)
  t263 = (v7821 + v7813)
  t264 = (v7823 * v7211)
  t265 = (v7831 + v7809)
  t266 = (v7843 - v7835)
  t267 = (v7857 - v7835)
  t268 = (v7877 + v7875)
  t269 = (v7776 - v7835)
  t270 = (v7909 - v7907)
  t271 = (v7925 + v7917)
  t272 = (v7835 + v7907)
  t273 = (v7959 + v7951)
  t274 = (v8022 + v6623)
  t275 = (v8075 * v8079)
  t276 = (v8085 + v8081)
  t277 = (v8077 * v8108)
  t278 = (v8081 - v8095)
  t279 = (v8108 + v8114)
  t280 = (v8122 * v8101)
  t281 = (v8114 - v8130)
  t282 = (v8144 + v8142)
  t283 = (v8110 + v8036)
  t284 = (v8158 + v8095)
  t285 = (v8166 + v8130)
  t286 = (v8190 + v8182)
  t287 = (v8192 + v7451)
  t288 = extract<63:56>(v2048)
  t289 = extract<55:48>(v2048)
  t290 = extract<47:40>(v2048)
  t291 = extract<39:32>(v2048)
  t292 = extract<31:24>(v2048)
  t293 = extract<23:16>(v2048)
  t294 = extract<15:8>(v2048)
  t295 = extract<63:56>(v2050)
  t296 = extract<55:48>(v2050)
  t297 = extract<47:40>(v2050)
  t298 = extract<39:32>(v2050)
  t299 = extract<31:24>(v2050)
  t300 = extract<23:16>(v2050)
  t301 = extract<15:8>(v2050)
  t302 = extract<63:56>(v2054)
  t303 = extract<55:48>(v2054)
  t304 = extract<47:40>(v2054)
  t305 = extract<39:32>(v2054)
  t306 = extract<31:24>(v2054)
  t307 = extract<23:16>(v2054)
  t308 = extract<15:8>(v2054)
  t309 = extract<63:56>(v2058)
  t310 = extract<55:48>(v2058)
  t311 = extract<47:40>(v2058)
  t312 = extract<39:32>(v2058)
  t313 = extract<31:24>(v2058)
  t314 = extract<23:16>(v2058)
  t315 = extract<15:8>(v2058)
  t316 = extract<63:56>(v2056)
  t317 = extract<55:48>(v2056)
  t318 = extract<47:40>(v2056)
  t319 = extract<39:32>(v2056)
  t320 = extract<31:24>(v2056)
  t321 = extract<23:16>(v2056)
  t322 = extract<15:8>(v2056)
  t323 = extract<63:56>(v2051)
  t324 = extract<55:48>(v2051)
  t325 = extract<47:40>(v2051)
  t326 = extract<39:32>(v2051)
  t327 = extract<31:24>(v2051)
  t328 = extract<23:16>(v2051)
  t329 = extract<15:8>(v2051)
  t330 = extract<63:56>(v2053)
  t331 = extract<55:48>(v2053)
  t332 = extract<47:40>(v2053)
  t333 = extract<39:32>(v2053)
  t334 = extract<31:24>(v2053)
  t335 = extract<23:16>(v2053)
  t336 = extract<15:8>(v2053)
  t337 = extract<63:56>(v2055)
  t338 = extract<55:48>(v2055)
  t339 = extract<47:40>(v2055)
  t340 = extract<39:32>(v2055)
  t341 = extract<31:24>(v2055)
  t342 = extract<23:16>(v2055)
  t343 = extract<15:8>(v2055)
  t344 = extract<63:56>(v2057)
  t345 = extract<55:48>(v2057)
  t346 = extract<47:40>(v2057)
  t347 = extract<39:32>(v2057)
  t348 = extract<31:24>(v2057)
  t349 = extract<23:16>(v2057)
  t350 = extract<15:8>(v2057)
  t351 = extract<63:56>(v2403)
  t352 = extract<55:48>(v2403)
  t353 = extract<47:40>(v2403)
  t354 = extract<39:32>(v2403)
  t355 = extract<31:24>(v2403)
  t356 = extract<23:16>(v2403)
  t357 = extract<15:8>(v2403)
  t358 = extract<63:56>(v2059)
  t359 = extract<55:48>(v2059)
  t360 = extract<47:40>(v2059)
  t361 = extract<39:32>(v2059)
  t362 = extract<31:24>(v2059)
  t363 = extract<23:16>(v2059)
  t364 = extract<15:8>(v2059)
  t365 = extract<63:56>(v2049)
  t366 = extract<55:48>(v2049)
  t367 = extract<47:40>(v2049)
  t368 = extract<39:32>(v2049)
  t369 = extract<31:24>(v2049)
  t370 = extract<23:16>(v2049)
  t371 = extract<15:8>(v2049)
  t372 = extract<63:56>(v3072)
  t373 = extract<55:48>(v3072)
  t374 = extract<47:40>(v3072)
  t375 = extract<39:32>(v3072)
  t376 = extract<31:24>(v3072)
  t377 = extract<23:16>(v3072)
  t378 = extract<15:8>(v3072)
  t379 = extract<63:56>(v3161)
  t380 = extract<55:48>(v3161)
  t381 = extract<47:40>(v3161)
  t382 = extract<39:32>(v3161)
  t383 = extract<31:24>(v3161)
  t384 = extract<23:16>(v3161)
  t385 = extract<15:8>(v3161)
  t386 = extract<63:56>(v3437)
  t387 = extract<55:48>(v3437)
  t388 = extract<47:40>(v3437)
  t389 = extract<39:32>(v3437)
  t390 = extract<31:24>(v3437)
  t391 = extract<23:16>(v3437)
  t392 = extract<15:8>(v3437)
  t393 = extract<63:56>(v3450)
  t394 = extract<55:48>(v3450)
  t395 = extract<47:40>(v3450)
  t396 = extract<39:32>(v3450)
  t397 = extract<31:24>(v3450)
  t398 = extract<23:16>(v3450)
  t399 = extract<15:8>(v3450)
  t400 = extract<63:56>(v3491)
  t401 = extract<55:48>(v3491)
  t402 = extract<47:40>(v3491)
  t403 = extract<39:32>(v3491)
  t404 = extract<31:24>(v3491)
  t405 = extract<23:16>(v3491)
  t406 = extract<15:8>(v3491)
  t407 = extract<63:56>(v3517)
  t408 = extract<55:48>(v3517)
  t409 = extract<47:40>(v3517)
  t410 = extract<39:32>(v3517)
  t411 = extract<31:24>(v3517)
  t412 = extract<23:16>(v3517)
  t413 = extract<15:8>(v3517)
  t414 = extract<63:56>(v3530)
  t415 = extract<55:48>(v3530)
  t416 = extract<47:40>(v3530)
  t417 = extract<39:32>(v3530)
  t418 = extract<31:24>(v3530)
  t419 = extract<23:16>(v3530)
  t420 = extract<15:8>(v3530)
  t421 = extract<63:56>(v3543)
  t422 = extract<55:48>(v3543)
  t423 = extract<47:40>(v3543)
  t424 = extract<39:32>(v3543)
  t425 = extract<31:24>(v3543)
  t426 = extract<23:16>(v3543)
  t427 = extract<15:8>(v3543)
  t428 = extract<63:56>(v3556)
  t429 = extract<55:48>(v3556)
  t430 = extract<47:40>(v3556)
  t431 = extract<39:32>(v3556)
  t432 = extract<31:24>(v3556)
  t433 = extract<23:16>(v3556)
  t434 = extract<15:8>(v3556)
  t435 = extract<63:56>(v3569)
  t436 = extract<55:48>(v3569)
  t437 = extract<47:40>(v3569)
  t438 = extract<39:32>(v3569)
  t439 = extract<31:24>(v3569)
  t440 = extract<23:16>(v3569)
  t441 = extract<15:8>(v3569)
  t442 = (v3608 - v3615)
  t443 = (extract<31:0>(v3627) & extract<31:0>(v3380))
  t444 = extract<63:56>(v3630)
  t445 = extract<55:48>(v3630)
  t446 = extract<47:40>(v3630)
  t447 = extract<39:32>(v3630)
  t448 = extract<31:24>(v3629)
  t449 = extract<23:16>(v3629)
  t450 = extract<15:8>(v3629)
  t451 = extract<63:56>(v3476)
  t452 = extract<55:48>(v3476)
  t453 = extract<47:40>(v3476)
  t454 = extract<39:32>(v3476)
  t455 = extract<31:24>(v3476)
  t456 = extract<23:16>(v3476)
  t457 = extract<15:8>(v3476)
  t458 = (v3674 - v3665)
  t459 = (extract<31:0>(v3683) + zext<?>(v3692))
  t460 = extract<63:56>(v3714)
  t461 = extract<55:48>(v3714)
  t462 = extract<47:40>(v3714)
  t463 = extract<39:32>(v3714)
  t464 = extract<31:24>(v3714)
  t465 = extract<23:16>(v3714)
  t466 = extract<15:8>(v3714)
  t467 = extract<63:56>(v3806)
  t468 = extract<55:48>(v3806)
  t469 = extract<47:40>(v3806)
  t470 = extract<39:32>(v3806)
  t471 = extract<31:24>(v3806)
  t472 = extract<23:16>(v3806)
  t473 = extract<15:8>(v3806)
  t474 = extract<63:56>(v3827)
  t475 = extract<55:48>(v3827)
  t476 = extract<47:40>(v3827)
  t477 = extract<39:32>(v3827)
  t478 = extract<31:24>(v3827)
  t479 = extract<23:16>(v3827)
  t480 = extract<15:8>(v3827)
  t481 = extract<63:56>(v3848)
  t482 = extract<55:48>(v3848)
  t483 = extract<47:40>(v3848)
  t484 = extract<39:32>(v3848)
  t485 = extract<31:24>(v3848)
  t486 = extract<23:16>(v3848)
  t487 = extract<15:8>(v3848)
  t488 = extract<31:0>(v4449)
  t489 = (v4466 & 0x7fffff)
  t490 = extract<31:0>(v4546)
  t491 = -(v4526)
  t492 = (v4571 + extract<31:0>(v4595))
  t493 = (v4614 & 0x7fffff)
  t494 = (0x7fffff & v4614)
  t495 = -(v4625)
  t496 = (extract<31:0>(v4546) + extract<31:0>(v4595))
  t497 = (v4743 & 0x7fffff)
  t498 = (extract<31:0>(v4766) & extract<31:0>(v4595))
  t499 = (v4768 | extract<31:0>(v4741))
  t500 = extract<31:0>(v4719)
  t501 = (v4919 + v4776)
  t502 = extract<63:56>(v4961)
  t503 = extract<55:48>(v4961)
  t504 = extract<47:40>(v4961)
  t505 = extract<39:32>(v4961)
  t506 = extract<31:24>(v4961)
  t507 = extract<23:16>(v4961)
  t508 = extract<15:8>(v4961)
  t509 = extract<63:56>(v5025)
  t510 = extract<55:48>(v5025)
  t511 = extract<47:40>(v5025)
  t512 = extract<39:32>(v5025)
  t513 = extract<31:24>(v5025)
  t514 = extract<23:16>(v5025)
  t515 = extract<15:8>(v5025)
  t516 = extract<31:0>((v5048 + v5046))
  t517 = (v5050 & 0xffffff)
  t518 = (v5053 - 0x1d8)
  t519 = (extract<31:0>(v5065) + extract<31:0>(v5087))
  t520 = (v5089 & 0xffffff)
  t521 = (extract<31:0>(v5137) & extract<31:0>(v5087))
  t522 = (v5139 + extract<31:0>(v5116))
  t523 = extract<63:56>(v5198)
  t524 = extract<55:48>(v5198)
  t525 = extract<47:40>(v5198)
  t526 = extract<39:32>(v5198)
  t527 = extract<31:24>(v5198)
  t528 = extract<23:16>(v5198)
  t529 = extract<15:8>(v5198)
  t530 = extract<63:56>(v5266)
  t531 = extract<55:48>(v5266)
  t532 = extract<47:40>(v5266)
  t533 = extract<39:32>(v5266)
  t534 = extract<31:24>(v5266)
  t535 = extract<23:16>(v5266)
  t536 = extract<15:8>(v5266)
  t537 = extract<63:56>(v5437)
  t538 = extract<55:48>(v5437)
  t539 = extract<47:40>(v5437)
  t540 = extract<39:32>(v5437)
  t541 = extract<31:24>(v5437)
  t542 = extract<23:16>(v5437)
  t543 = extract<15:8>(v5437)
  t544 = extract<63:56>(v5477)
  t545 = extract<55:48>(v5477)
  t546 = extract<47:40>(v5477)
  t547 = extract<39:32>(v5477)
  t548 = extract<31:24>(v5477)
  t549 = extract<23:16>(v5477)
  t550 = extract<15:8>(v5477)
  t551 = extract<63:56>(v5559)
  t552 = extract<55:48>(v5559)
  t553 = extract<47:40>(v5559)
  t554 = extract<39:32>(v5559)
  t555 = extract<31:24>(v5559)
  t556 = extract<23:16>(v5559)
  t557 = extract<15:8>(v5559)
  t558 = (extract<31:0>(v5673) & 0x1)
  t559 = extract<63:56>(v5716)
  t560 = extract<55:48>(v5716)
  t561 = extract<47:40>(v5716)
  t562 = extract<39:32>(v5716)
  t563 = extract<31:24>(v5715)
  t564 = extract<23:16>(v5715)
  t565 = extract<15:8>(v5715)
  t566 = extract<63:56>(v5745)
  t567 = extract<55:48>(v5745)
  t568 = extract<47:40>(v5745)
  t569 = extract<39:32>(v5745)
  t570 = extract<31:24>(v5745)
  t571 = extract<23:16>(v5745)
  t572 = extract<15:8>(v5745)
  t573 = extract<63:56>(v6623)
  t574 = extract<55:48>(v6623)
  t575 = extract<47:40>(v6623)
  t576 = extract<39:32>(v6623)
  t577 = extract<31:24>(v6623)
  t578 = extract<23:16>(v6623)
  t579 = extract<15:8>(v6623)
  t580 = extract<63:56>(v6745)
  t581 = extract<55:48>(v6745)
  t582 = extract<47:40>(v6745)
  t583 = extract<39:32>(v6745)
  t584 = extract<31:24>(v6745)
  t585 = extract<23:16>(v6745)
  t586 = extract<15:8>(v6745)
  t587 = extract<63:56>(v6793)
  t588 = extract<55:48>(v6793)
  t589 = extract<47:40>(v6793)
  t590 = extract<39:32>(v6793)
  t591 = extract<63:56>(v6951)
  t592 = extract<55:48>(v6951)
  t593 = extract<47:40>(v6951)
  t594 = extract<39:32>(v6951)
  t595 = extract<31:24>(v6951)
  t596 = extract<23:16>(v6951)
  t597 = extract<15:8>(v6951)
  t598 = extract<63:56>(v7145)
  t599 = extract<55:48>(v7145)
  t600 = extract<47:40>(v7145)
  t601 = extract<39:32>(v7145)
  t602 = extract<31:24>(v7145)
  t603 = extract<23:16>(v7145)
  t604 = extract<15:8>(v7145)
  t605 = extract<63:56>(v7451)
  t606 = extract<55:48>(v7451)
  t607 = extract<47:40>(v7451)
  t608 = extract<39:32>(v7451)
  t609 = extract<31:24>(v7451)
  t610 = extract<23:16>(v7451)
  t611 = extract<15:8>(v7451)
  t612 = extract<63:56>(v6883)
  t613 = extract<55:48>(v6883)
  t614 = extract<47:40>(v6883)
  t615 = extract<39:32>(v6883)
  t616 = extract<31:24>(v6883)
  t617 = extract<23:16>(v6883)
  t618 = extract<15:8>(v6883)
  t619 = extract<63:56>(v7475)
  t620 = extract<55:48>(v7475)
  t621 = extract<47:40>(v7475)
  t622 = extract<39:32>(v7475)
  t623 = extract<31:24>(v7475)
  t624 = extract<23:16>(v7475)
  t625 = extract<15:8>(v7475)
  t626 = extract<63:56>(v7501)
  t627 = extract<55:48>(v7501)
  t628 = extract<47:40>(v7501)
  t629 = extract<39:32>(v7501)
  t630 = extract<31:24>(v7501)
  t631 = extract<23:16>(v7501)
  t632 = extract<15:8>(v7501)
  t633 = extract<63:56>(v7287)
  t634 = extract<55:48>(v7287)
  t635 = extract<47:40>(v7287)
  t636 = extract<39:32>(v7287)
  t637 = extract<31:24>(v7287)
  t638 = extract<23:16>(v7287)
  t639 = extract<15:8>(v7287)
  t640 = extract<63:56>(v7410)
  t641 = extract<55:48>(v7410)
  t642 = extract<47:40>(v7410)
  t643 = extract<39:32>(v7410)
  t644 = extract<31:24>(v7410)
  t645 = extract<23:16>(v7410)
  t646 = extract<15:8>(v7410)
  t647 = (((v7447 == 0) ? 0x1 : 0x0) & 0x5e)
  t648 = zext<?>(v7554)
  t649 = extract<63:56>(v7615)
  t650 = extract<55:48>(v7615)
  t651 = extract<47:40>(v7615)
  t652 = extract<39:32>(v7615)
  t653 = extract<31:24>(v7615)
  t654 = extract<23:16>(v7615)
  t655 = extract<15:8>(v7615)
  t656 = extract<63:56>(v7650)
  t657 = extract<55:48>(v7650)
  t658 = extract<47:40>(v7650)
  t659 = extract<39:32>(v7650)
  t660 = extract<31:24>(v7650)
  t661 = extract<23:16>(v7650)
  t662 = extract<15:8>(v7650)
  t663 = extract<63:56>(v7685)
  t664 = extract<55:48>(v7685)
  t665 = extract<47:40>(v7685)
  t666 = extract<39:32>(v7685)
  t667 = extract<31:24>(v7685)
  t668 = extract<23:16>(v7685)
  t669 = extract<15:8>(v7685)
  t670 = extract<63:56>(v7720)
  t671 = extract<55:48>(v7720)
  t672 = extract<47:40>(v7720)
  t673 = extract<39:32>(v7720)
  t674 = extract<31:24>(v7720)
  t675 = extract<23:16>(v7720)
  t676 = extract<15:8>(v7720)
  t677 = extract<63:56>(v7755)
  t678 = extract<55:48>(v7755)
  t679 = extract<47:40>(v7755)
  t680 = extract<39:32>(v7755)
  t681 = extract<31:24>(v7755)
  t682 = extract<23:16>(v7755)
  t683 = extract<15:8>(v7755)
  t684 = extract<63:56>(v7790)
  t685 = extract<55:48>(v7790)
  t686 = extract<47:40>(v7790)
  t687 = extract<39:32>(v7790)
  t688 = extract<31:24>(v7790)
  t689 = extract<23:16>(v7790)
  t690 = extract<15:8>(v7790)
  t691 = extract<63:56>(v7973)
  t692 = extract<55:48>(v7973)
  t693 = extract<47:40>(v7973)
  t694 = extract<39:32>(v7973)
  t695 = extract<31:24>(v7973)
  t696 = extract<23:16>(v7973)
  t697 = extract<15:8>(v7973)
  t698 = extract<7:0>(v8268)
  t699 = (0x2 * extract<7:0>(v8268))
  t700 = (0x3 * extract<7:0>(v8268))
  t701 = (0x4 * extract<7:0>(v8268))
  t702 = (0x5 * extract<7:0>(v8268))
  t703 = (0x6 * extract<7:0>(v8268))
  t704 = (0x7 * extract<7:0>(v8268))
  t705 = (0x8 * extract<7:0>(v8268))
  t706 = (0x9 * extract<7:0>(v8268))
  t707 = (0xa * extract<7:0>(v8268))
  t708 = (0xb * extract<7:0>(v8268))
  t709 = (0xc * extract<7:0>(v8268))
  t710 = (0xd * extract<7:0>(v8268))
  t711 = (0xe * extract<7:0>(v8268))
  t712 = (0xf * extract<7:0>(v8268))
  t713 = (0x10 * extract<7:0>(v8268))
  t714 = (0x11 * extract<7:0>(v8268))
  t715 = (0x12 * extract<7:0>(v8268))
  t716 = (0x13 * extract<7:0>(v8268))
  t717 = (0x14 * extract<7:0>(v8268))
  t718 = (0x15 * extract<7:0>(v8268))
  t719 = (0x16 * extract<7:0>(v8268))
  t720 = (0x17 * extract<7:0>(v8268))
  t721 = (0x18 * extract<7:0>(v8268))
  t722 = (0x19 * extract<7:0>(v8268))
  t723 = (0x1a * extract<7:0>(v8268))
  t724 = (0x1b * extract<7:0>(v8268))
  t725 = (0x1c * extract<7:0>(v8268))
  t726 = (0x1d * extract<7:0>(v8268))
  t727 = (0x1e * extract<7:0>(v8268))
  t728 = (0x1f * extract<7:0>(v8268))
  t729 = (0x20 * extract<7:0>(v8268))
  t730 = (0x21 * extract<7:0>(v8268))
  t731 = (0x22 * extract<7:0>(v8268))
  t732 = (0x23 * extract<7:0>(v8268))
  t733 = (0x24 * extract<7:0>(v8268))
  t734 = (0x25 * extract<7:0>(v8268))
  t735 = (0x26 * extract<7:0>(v8268))
  t736 = (0x27 * extract<7:0>(v8268))
  t737 = (0x28 * extract<7:0>(v8268))
  t738 = (0x29 * extract<7:0>(v8268))
  t739 = (0x2a * extract<7:0>(v8268))
  t740 = (0x2b * extract<7:0>(v8268))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x142ae6b61: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1410d88dc: mov rbp, rsp
    rbp = v2770;

    // 0x1410d88e6: mov rax, qword ptr [r12 + 0x198]
    rax = v2731;

    // 0x1410d8902: mov r8, qword ptr [r12 + 0xa8]
    r8 = v2315;

    // 0x1410d89f7: mov r12, qword ptr [r12 + 0x88]
    r12 = v2058;

    // 0x1410d8a09: mov r11, r12
    r11 = v3072;

    // 0x1410d8a0c: xor r11, r9
    r11 = t1;

    // 0x1410d8a0f: imul r11, r9
    r11 = t2;

    // 0x1410d8a13: mov rcx, r11
    rcx = v3085;

    // 0x1410d8a16: shr rcx, 0x3c
    rcx = t3;

    // 0x1410d8a1a: mov rsi, r11
    rsi = v3085;

    // 0x1410d8a1d: shr rsi, 0x20
    rsi = t4;

    // 0x1410d8a21: shr rsi, cl
    rsi = t5;

    // 0x1410d8a24: xor rsi, r11
    rsi = t6;

    // 0x1410d8a31: mov r15, r12
    r15 = v3072;

    // 0x1410d8a34: xor r15, rdx
    r15 = t7;

    // 0x1410d8a37: imul r15, rdx
    r15 = t8;

    // 0x1410d8a3b: mov rcx, r15
    rcx = v3132;

    // 0x1410d8a3e: shr rcx, 0x3c
    rcx = t9;

    // 0x1410d8a42: mov r11, r15
    r11 = v3132;

    // 0x1410d8a45: shr r11, 0x20
    r11 = t10;

    // 0x1410d8a49: shr r11, cl
    r11 = t11;

    // 0x1410d8a4c: imul rsi, r9
    rsi = t12;

    // 0x1410d8a50: xor r11, r15
    r11 = t13;

    // 0x1410d8a53: imul r11, rdx
    r11 = t14;

    // 0x1410d8a57: xor r11, rsi
    r11 = t15;

    // 0x1410d8a6b: mov rbx, r12
    rbx = v3072;

    // 0x1410d8a6e: xor rbx, r9
    rbx = t16;

    // 0x1410d8a71: imul rbx, r9
    rbx = t17;

    // 0x1410d8a75: mov rcx, rbx
    rcx = v3205;

    // 0x1410d8a78: shr rcx, 0x3c
    rcx = t18;

    // 0x1410d8a7c: mov r15, rbx
    r15 = v3205;

    // 0x1410d8a7f: shr r15, 0x20
    r15 = t19;

    // 0x1410d8a83: shr r15, cl
    r15 = t20;

    // 0x1410d8a90: xor rcx, r11
    rcx = t21;

    // 0x1410d8a93: xor r15, rbx
    r15 = t22;

    // 0x1410d8a96: imul r15, r9
    r15 = t23;

    // 0x1410d8a9e: xor r15, rsi
    r15 = t24;

    // 0x1410d8aab: xor r9, r15
    r9 = t25;

    // 0x1410d8ab6: mov rdx, qword ptr [rbp - 0x18]
    rdx = v2923;

    // 0x1410d8ac2: mov rdx, qword ptr [rbp - 0x20]
    rdx = v2961;

    // 0x1410d8ace: mov rdx, qword ptr [rbp - 0x10]
    rdx = v2999;

    // 0x1410d8ae8: or r9, rcx
    r9 = t26;

    // 0x1410d8aeb: sete bl
    rbx = t27;

    // 0x1410d8af8: mov r11, r12
    r11 = v3072;

    // 0x1410d8afb: xor r11, r9
    r11 = t28;

    // 0x1410d8afe: imul r11, r9
    r11 = t29;

    // 0x1410d8b02: mov rcx, r11
    rcx = v3393;

    // 0x1410d8b05: shr rcx, 0x3c
    rcx = t30;

    // 0x1410d8b09: mov r15, r11
    r15 = v3393;

    // 0x1410d8b0c: shr r15, 0x20
    r15 = t31;

    // 0x1410d8b10: shr r15, cl
    r15 = t32;

    // 0x1410d8b13: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v2673;

    // 0x1410d8b1a: mov rcx, qword ptr [rdx]
    rcx = v2710;

    // 0x1410d8b24: mov rcx, qword ptr [rdx + 8]
    rcx = v2048;

    // 0x1410d8b2c: mov rcx, qword ptr [rdx + 0x30]
    rcx = v2050;

    // 0x1410d8b42: mov r13, qword ptr [rdx + 0x50]
    r13 = v2054;

    // 0x1410d8b46: mov rcx, qword ptr [rdx + 0xc0]
    rcx = v2390;

    // 0x1410d8b54: mov rcx, qword ptr [rdx + 0xe8]
    rcx = v2051;

    // 0x1410d8b62: mov rcx, qword ptr [rdx + 0xf0]
    rcx = v2406;

    // 0x1410d8b70: mov rcx, qword ptr [rdx + 0xf8]
    rcx = v2053;

    // 0x1410d8b7e: mov rcx, qword ptr [rdx + 0x120]
    rcx = v2057;

    // 0x1410d8b8c: mov rcx, qword ptr [rdx + 0x150]
    rcx = v2403;

    // 0x1410d8b9a: mov rcx, qword ptr [rdx + 0x158]
    rcx = v2059;

    // 0x1410d8ba8: mov rcx, qword ptr [rdx + 0x170]
    rcx = v2049;

    // 0x1410d8bbd: mov rcx, qword ptr [rbp - 0x28]
    rcx = v2885;

    // 0x1410d8bc5: xor r15, r11
    r15 = t33;

    // 0x1410d8bc8: imul r15, r9
    r15 = t34;

    // 0x1410d8bcc: xor r15, rsi
    r15 = t35;

    // 0x1410d8be1: sete cl
    rcx = t36;

    // 0x1410d8be4: and ecx, ebx
    rcx = t37;

    // 0x1410d8be6: mov rdx, rcx
    rdx = v3630;

    // 0x1410d8bfe: mov rcx, r13
    rcx = v3476;

    // 0x1410d8c01: and rcx, r15
    rcx = t38;

    // 0x1410d8c04: lea rdi, [r13 + 0x18]
    rdi = t39;

    // 0x1410d8c08: and rdi, r15
    rdi = t40;

    // 0x1410d8c0b: mov rbx, r13
    rbx = v3476;

    // 0x1410d8c0e: shr rbx, 0x23
    rbx = t41;

    // 0x1410d8c15: adc ebx, 0
    rbx = t42;

    // 0x1410d8c18: shl rbx, 0x23
    rbx = t43;

    // 0x1410d8c1c: or rbx, rdi
    rbx = t44;

    // 0x1410d8c43: mov rcx, qword ptr [rbp - 0x18]
    rcx = v3298;

    // 0x1410d8c47: mov rcx, qword ptr [rcx + r12]
    rcx = v3584;

    // 0x1410d8c52: mov rcx, qword ptr [rbp - 0x20]
    rcx = v3315;

    // 0x1410d8c56: mov rcx, qword ptr [rcx + r12]
    rcx = v3584;

    // 0x1410d8c61: mov rcx, qword ptr [rbp - 0x10]
    rcx = v3332;

    // 0x1410d8c65: mov rcx, qword ptr [rcx + r12]
    rcx = v3584;

    // 0x1410d8c70: mov rcx, rdx
    rcx = v3637;

    // 0x1410d8c73: imul rcx, rbx
    rcx = t45;

    // 0x1410d8c88: imul rdx, rcx
    rdx = t46;

    // 0x1410d8c8c: sub rdx, rbx
    rdx = t47;

    // 0x1410d8c96: mov rcx, qword ptr [r14 + r12]
    rcx = v3584;

    // 0x1410d8c9a: add rcx, rdx
    rcx = t48;

    // 0x1410d8ca4: mov r14, qword ptr [rbp - 0x30]
    r14 = v2811;

    // 0x1410d8ce0: mov rdi, rdx
    rdi = v3924;

    // 0x1410d8ce3: mov rcx, r12
    rcx = v3582;

    // 0x1410d8ce6: mov r9, qword ptr [rbp - 0x98]
    r9 = v3478;

    // 0x1410d8cf0: mov rdx, rcx
    rdx = v3932;

    // 0x1410d8d03: imul rsi, rdi
    rsi = v3952;

    // 0x1410d8d07: mov r11, rdi
    r11 = v3926;

    // 0x1410d8d17: mov rbx, qword ptr [rbp - 0x78]
    rbx = v2813;

    // 0x1410d8d1b: mov rdx, rbx
    rdx = v3975;

    // 0x1410d8d41: add r10, r8
    r10 = v4029;

    // 0x1410d8d79: imul rsi, r11
    rsi = v4079;

    // 0x1410d8d9a: add r10, rdx
    r10 = v4153;

    // 0x1410d8dc7: imul rcx, r11
    rcx = v4201;

    // 0x1410d8deb: mov rdi, rax
    rdi = v2792;

    // 0x1410d8df6: mov rax, rsi
    rax = v4257;

    // 0x1410d8e1d: add r14, rsi
    r14 = v4314;

    // 0x1410d8e20: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v3504;

    // 0x1410d8e27: mov rax, rdx
    rax = v4334;

    // 0x1410d8e2e: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v3530;

    // 0x1410d8e39: mov r13, rcx
    r13 = v4345;

    // 0x1410d8e3c: shr r13, 0x23
    r13 = t49;

    // 0x1410d8e44: add r13, rax
    r13 = v4347;

    // 0x1410d8e58: mov rax, rcx
    rax = v4345;

    // 0x1410d8e5b: and rax, r15
    rax = t50;

    // 0x1410d8e5e: mov rcx, rdx
    rcx = v4334;

    // 0x1410d8e67: mov r12, r13
    r12 = v4364;

    // 0x1410d8e72: add r12, rax
    r12 = v4410;

    // 0x1410d8e7b: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v3543;

    // 0x1410d8e86: lea r8d, [r12 + rcx]
    r8 = t51;

    // 0x1410d8e8a: mov rdx, rcx
    rdx = v4449;

    // 0x1410d8e8d: mov ecx, r8d
    rcx = t51;

    // 0x1410d8e90: sub r8d, eax
    r8 = t51;

    // 0x1410d8e93: mov rax, rdx
    rax = v4469;

    // 0x1410d8e96: mov rsi, rdx
    rsi = v4469;

    // 0x1410d8e99: shr rax, 0x16
    rax = t52;

    // 0x1410d8e9d: mov rdx, r12
    rdx = v4431;

    // 0x1410d8eb6: and ecx, r11d
    rcx = t53;

    // 0x1410d8eb9: and r8d, r11d
    r8 = t54;

    // 0x1410d8ebc: mov r9, rsi
    r9 = v4483;

    // 0x1410d8ebf: mov rax, rsi
    rax = v4483;

    // 0x1410d8ec2: shr r9, 0x17
    r9 = t55;

    // 0x1410d8ec6: mov rdi, r12
    rdi = v4431;

    // 0x1410d8ed2: add edi, r9d
    rdi = t56;

    // 0x1410d8eda: seta sil
    rsi = t57;

    // 0x1410d8ee8: add edi, esi
    rdi = t58;

    // 0x1410d8eea: mov ecx, edi
    rcx = t58;

    // 0x1410d8eec: and ecx, r11d
    rcx = t59;

    // 0x1410d8eef: sub edi, edx
    rdi = t58;

    // 0x1410d8ef1: sub edi, r15d
    rdi = t58;

    // 0x1410d8ef4: and r11d, edi
    r11 = t60;

    // 0x1410d8ef7: shl rdi, 0x17
    rdi = t61;

    // 0x1410d8efb: or r8, rdi
    r8 = t62;

    // 0x1410d8efe: mov rdi, r12
    rdi = v4431;

    // 0x1410d8f0c: mov rdi, rax
    rdi = v4544;

    // 0x1410d8f0f: shr rdi, 0x2d
    rdi = t63;

    // 0x1410d8f1a: mov rdi, rax
    rdi = v4544;

    // 0x1410d8f1d: shr rdi, 0x2e
    rdi = t64;

    // 0x1410d8f25: seta al
    rax = t65;

    // 0x1410d8f28: add r9d, esi
    r9 = t66;

    // 0x1410d8f34: sete bl
    rbx = t67;

    // 0x1410d8f37: and ebx, esi
    rbx = t68;

    // 0x1410d8f39: or ebx, eax
    rbx = t69;

    // 0x1410d8f47: mov rcx, qword ptr [rbp - 0x40]
    rcx = v3351;

    // 0x1410d8f4b: mov rcx, qword ptr [rcx + r9]
    rcx = v3584;

    // 0x1410d8f53: mov rcx, qword ptr [rbp - 0x10]
    rcx = v3869;

    // 0x1410d8f57: mov rcx, qword ptr [rcx + r9]
    rcx = v3584;

    // 0x1410d8f6c: mov rsi, qword ptr [rbp - 0x70]
    rsi = v4041;

    // 0x1410d8f70: mov rcx, qword ptr [rcx + rsi]
    rcx = v3584;

    // 0x1410d8f82: mov rcx, qword ptr [rcx + r10]
    rcx = v3584;

    // 0x1410d8fa5: add r13d, edi
    r13 = t70;

    // 0x1410d8fa8: add r13d, ebx
    r13 = t71;

    // 0x1410d8fab: sub r13d, ecx
    r13 = t71;

    // 0x1410d8fb8: and rax, r8
    rax = t72;

    // 0x1410d8fbb: shl r13, 0x2e
    r13 = t73;

    // 0x1410d8fbf: or rax, r13
    rax = t74;

    // 0x1410d8fc6: mov rcx, qword ptr [rbp - 0x68]
    rcx = v4374;

    // 0x1410d8fd1: sub rax, rcx
    rax = t75;

    // 0x1410d8fd4: mov rdx, rcx
    rdx = v4981;

    // 0x1410d8fe1: add rcx, rax
    rcx = t76;

    // 0x1410d8ff1: mov r12, qword ptr [rbp - 0x60]
    r12 = v3964;

    // 0x1410d8ff5: imul rcx, r12
    rcx = v5001;

    // 0x1410d8ff9: add rax, rcx
    rax = t77;

    // 0x1410d900f: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v3476;

    // 0x1410d9016: lea ecx, [rsi + rax]
    rcx = t78;

    // 0x1410d9019: and ecx, 0xffffff
    rcx = t79;

    // 0x1410d901f: mov rdx, rsi
    rdx = v5048;

    // 0x1410d9022: mov rdi, rsi
    rdi = v5048;

    // 0x1410d9025: shr rdx, 0x18
    rdx = t80;

    // 0x1410d902d: setb sil
    rsi = t81;

    // 0x1410d9031: add edx, esi
    rdx = t82;

    // 0x1410d9033: mov rax, rdx
    rax = v5090;

    // 0x1410d9036: shl rax, 0x18
    rax = t83;

    // 0x1410d903a: or rcx, rax
    rcx = t84;

    // 0x1410d903d: mov rax, rdi
    rax = v5063;

    // 0x1410d9040: shr rax, 0x30
    rax = t85;

    // 0x1410d904c: sete dil
    rdi = t86;

    // 0x1410d9050: and edi, esi
    rdi = t87;

    // 0x1410d9052: add edi, eax
    rdi = t88;

    // 0x1410d905e: and rax, rcx
    rax = t89;

    // 0x1410d9061: shl rdi, 0x30
    rdi = t90;

    // 0x1410d9065: or rax, rdi
    rax = t91;

    // 0x1410d9068: mov cl, byte ptr [rbp - 0x18]
    rcx = t92;

    // 0x1410d906b: or cl, byte ptr [rbp - 0x30]
    rcx = t92;

    // 0x1410d906e: sub r9, rax
    r9 = t93;

    // 0x1410d9074: imul r9, rcx
    r9 = v5188;

    // 0x1410d9086: mov r14, qword ptr [rbp - 0x88]
    r14 = v3072;

    // 0x1410d908d: mov rsi, r14
    rsi = v5215;

    // 0x1410d9090: xor rsi, rdx
    rsi = t94;

    // 0x1410d9093: imul rsi, rdx
    rsi = t95;

    // 0x1410d9097: mov rcx, rsi
    rcx = v5226;

    // 0x1410d909a: shr rcx, 0x3c
    rcx = t96;

    // 0x1410d909e: mov rdi, rsi
    rdi = v5226;

    // 0x1410d90a1: shr rdi, 0x20
    rdi = t97;

    // 0x1410d90a5: shr rdi, cl
    rdi = t98;

    // 0x1410d90a8: xor rdi, rsi
    rdi = t99;

    // 0x1410d90ab: imul rdi, rdx
    rdi = t100;

    // 0x1410d90af: xor rdi, qword ptr [rbp - 0x48]
    rdi = t101;

    // 0x1410d90b3: mov r10, rdi
    r10 = v5266;

    // 0x1410d90c4: mov rdx, r14
    rdx = v5215;

    // 0x1410d90c7: xor rdx, rdi
    rdx = t102;

    // 0x1410d90ca: imul rdx, rdi
    rdx = t103;

    // 0x1410d90ce: mov rcx, rdx
    rcx = v5297;

    // 0x1410d90d1: shr rcx, 0x3c
    rcx = t104;

    // 0x1410d90d5: mov rsi, rdx
    rsi = v5297;

    // 0x1410d90d8: shr rsi, 0x20
    rsi = t105;

    // 0x1410d90dc: shr rsi, cl
    rsi = t106;

    // 0x1410d90df: xor rsi, rdx
    rsi = t107;

    // 0x1410d90ec: mov r9, r14
    r9 = v5215;

    // 0x1410d90ef: xor r9, r8
    r9 = t108;

    // 0x1410d90f2: imul r9, r8
    r9 = t109;

    // 0x1410d90f6: mov rcx, r9
    rcx = v5344;

    // 0x1410d90f9: shr rcx, 0x3c
    rcx = t110;

    // 0x1410d90fd: mov rdx, r9
    rdx = v5344;

    // 0x1410d9100: shr rdx, 0x20
    rdx = t111;

    // 0x1410d9104: shr rdx, cl
    rdx = t112;

    // 0x1410d9107: imul rsi, rdi
    rsi = t113;

    // 0x1410d910b: xor rdx, r9
    rdx = t114;

    // 0x1410d910e: imul rdx, r8
    rdx = t115;

    // 0x1410d9112: xor rsi, rdx
    rsi = t116;

    // 0x1410d911f: mov r8, r14
    r8 = v5215;

    // 0x1410d9122: xor r8, rdi
    r8 = t117;

    // 0x1410d9125: imul r8, rdi
    r8 = t118;

    // 0x1410d9129: mov rcx, r8
    rcx = v5406;

    // 0x1410d912c: shr rcx, 0x3c
    rcx = t119;

    // 0x1410d9130: mov r9, r8
    r9 = v5406;

    // 0x1410d9133: shr r9, 0x20
    r9 = t120;

    // 0x1410d9137: shr r9, cl
    r9 = t121;

    // 0x1410d9144: xor rcx, rsi
    rcx = t122;

    // 0x1410d9147: mov r11, rcx
    r11 = v5437;

    // 0x1410d9151: xor r9, r8
    r9 = t123;

    // 0x1410d9154: imul r9, rdi
    r9 = t124;

    // 0x1410d9158: xor r9, rdx
    r9 = t125;

    // 0x1410d9165: xor rcx, r9
    rcx = t126;

    // 0x1410d9168: mov rbx, rcx
    rbx = v5477;

    // 0x1410d917c: mov rdi, r14
    rdi = v5215;

    // 0x1410d917f: mov r13, r14
    r13 = v5215;

    // 0x1410d9182: xor rdi, rsi
    rdi = t127;

    // 0x1410d9185: imul rdi, rsi
    rdi = t128;

    // 0x1410d9189: mov rcx, rdi
    rcx = v5510;

    // 0x1410d918c: shr rcx, 0x3c
    rcx = t129;

    // 0x1410d9190: mov r8, rdi
    r8 = v5510;

    // 0x1410d9193: shr r8, 0x20
    r8 = t130;

    // 0x1410d9197: shr r8, cl
    r8 = t131;

    // 0x1410d919a: xor r8, rdi
    r8 = t132;

    // 0x1410d919d: imul r8, rsi
    r8 = t133;

    // 0x1410d91a1: xor r8, rdx
    r8 = t134;

    // 0x1410d91ae: xor rcx, r8
    rcx = t135;

    // 0x1410d91b1: mov r15, rcx
    r15 = v5559;

    // 0x1410d91bb: mov rcx, qword ptr [rbp - 0x50]
    rcx = v2792;

    // 0x1410d91d3: add r8, r10
    r8 = t136;

    // 0x1410d91d6: imul r8, qword ptr [rbp - 0x28]
    r8 = t137;

    // 0x1410d91dd: mov r14, r12
    r14 = v5019;

    // 0x1410d91f1: sub r9, r8
    r9 = t138;

    // 0x1410d91f4: imul r9, rdi
    r9 = v5636;

    // 0x1410d91f8: mov rcx, rbx
    rcx = v5484;

    // 0x1410d91fb: or rcx, r11
    rcx = t139;

    // 0x1410d9200: or rcx, r15
    rcx = t140;

    // 0x1410d9203: sete dil
    rdi = t141;

    // 0x1410d9207: mov r11, rdi
    r11 = v5671;

    // 0x1410d9214: mov r10, r13
    r10 = v5501;

    // 0x1410d9217: xor r10, rdi
    r10 = t142;

    // 0x1410d921a: imul r10, rdi
    r10 = t143;

    // 0x1410d921e: mov rcx, r10
    rcx = v5686;

    // 0x1410d9221: shr rcx, 0x3c
    rcx = t144;

    // 0x1410d9225: mov rbx, r10
    rbx = v5686;

    // 0x1410d9228: shr rbx, 0x20
    rbx = t145;

    // 0x1410d922c: shr rbx, cl
    rbx = t146;

    // 0x1410d922f: and r11d, r14d
    r11 = t147;

    // 0x1410d9236: xor rbx, r10
    rbx = t148;

    // 0x1410d9239: imul rbx, rdi
    rbx = t149;

    // 0x1410d923d: xor rbx, rdx
    rbx = t150;

    // 0x1410d9244: add r9, r8
    r9 = t151;

    // 0x1410d9247: mov rcx, rbx
    rcx = v5745;

    // 0x1410d924a: sub rcx, r9
    rcx = t152;

    // 0x1410d9257: add r13, rcx
    r13 = t153;

    // 0x1410d925a: imul r13, r11
    r13 = t154;

    // 0x1410d925e: add r13, r9
    r13 = t155;

    // 0x1410d926b: mov r15, qword ptr [rbp - 0xa8]
    r15 = v3463;

    // 0x1410d9272: mov r9, r15
    r9 = v5805;

    // 0x1410d927c: mov rcx, r9
    rcx = v5816;

    // 0x1410d9283: mov rdx, r9
    rdx = v5816;

    // 0x1410d929a: mov r10, r15
    r10 = v5805;

    // 0x1410d92a4: mov rcx, r10
    rcx = v5863;

    // 0x1410d92ab: mov r12, r10
    r12 = v5863;

    // 0x1410d92cd: mov r9, r15
    r9 = v5805;

    // 0x1410d92d7: mov rcx, r9
    rcx = v5925;

    // 0x1410d92de: mov r10, r9
    r10 = v5925;

    // 0x1410d9319: mov r9, r15
    r9 = v5805;

    // 0x1410d9323: mov rcx, r9
    rcx = v6008;

    // 0x1410d932a: mov r10, r9
    r10 = v6008;

    // 0x1410d934b: mov r10, qword ptr [rbp - 0x38]
    r10 = v4257;

    // 0x1410d9360: sub rbx, r13
    rbx = t156;

    // 0x1410d9363: add rbx, 0x60d81
    rbx = t157;

    // 0x1410d938a: mov r9, r15
    r9 = v5805;

    // 0x1410d9394: mov rcx, r9
    rcx = v6137;

    // 0x1410d939b: mov r8, r9
    r8 = v6137;

    // 0x1410d93a5: mov rcx, qword ptr [rbp - 0x58]
    rcx = v5198;

    // 0x1410d93c2: mov rsi, r8
    rsi = v6201;

    // 0x1410d93c5: sub rsi, r13
    rsi = t158;

    // 0x1410d93c8: sub rsi, rbx
    rsi = v6221;

    // 0x1410d93d5: mov rax, qword ptr [rbp - 0x88]
    rax = v3072;

    // 0x1410d93dc: mov r9, rax
    r9 = v6239;

    // 0x1410d93df: xor r9, rdx
    r9 = t159;

    // 0x1410d93e2: imul r9, rdx
    r9 = t160;

    // 0x1410d93e6: mov rcx, r9
    rcx = v6250;

    // 0x1410d93e9: shr rcx, 0x3c
    rcx = t161;

    // 0x1410d93ed: mov r12, r9
    r12 = v6250;

    // 0x1410d93f0: shr r12, 0x20
    r12 = t162;

    // 0x1410d93f4: shr r12, cl
    r12 = t163;

    // 0x1410d9401: add r11, rsi
    r11 = t164;

    // 0x1410d9404: xor r12, r9
    r12 = t165;

    // 0x1410d9407: imul r12, rdx
    r12 = t166;

    // 0x1410d9415: mov r9, rax
    r9 = v6239;

    // 0x1410d9418: xor r9, rsi
    r9 = t167;

    // 0x1410d941b: imul r9, rsi
    r9 = t168;

    // 0x1410d941f: mov rcx, r9
    rcx = v6311;

    // 0x1410d9422: shr rcx, 0x3c
    rcx = t169;

    // 0x1410d9426: mov rdx, r9
    rdx = v6311;

    // 0x1410d9429: shr rdx, 0x20
    rdx = t170;

    // 0x1410d942d: shr rdx, cl
    rdx = t171;

    // 0x1410d9430: xor rdx, r9
    rdx = t172;

    // 0x1410d9433: imul rdx, rsi
    rdx = t173;

    // 0x1410d9437: xor rdx, r12
    rdx = t174;

    // 0x1410d9444: mov r9, rax
    r9 = v6239;

    // 0x1410d9447: xor r9, rsi
    r9 = t175;

    // 0x1410d944a: imul r9, rsi
    r9 = t176;

    // 0x1410d944e: mov rcx, r9
    rcx = v6369;

    // 0x1410d9451: shr rcx, 0x3c
    rcx = t177;

    // 0x1410d9455: mov r10, r9
    r10 = v6369;

    // 0x1410d9458: shr r10, 0x20
    r10 = t178;

    // 0x1410d945c: shr r10, cl
    r10 = t179;

    // 0x1410d9469: xor rcx, rdx
    rcx = t180;

    // 0x1410d946c: xor r10, r9
    r10 = t181;

    // 0x1410d946f: imul r10, rsi
    r10 = t182;

    // 0x1410d9473: xor r10, r12
    r10 = t183;

    // 0x1410d9480: xor rsi, r10
    rsi = t184;

    // 0x1410d9483: or rsi, rcx
    rsi = t185;

    // 0x1410d9490: mov r9, rax
    r9 = v6239;

    // 0x1410d9493: xor r9, rdx
    r9 = t186;

    // 0x1410d9496: imul r9, rdx
    r9 = t187;

    // 0x1410d949a: mov rcx, r9
    rcx = v6452;

    // 0x1410d949d: shr rcx, 0x3c
    rcx = t188;

    // 0x1410d94a1: mov r10, r9
    r10 = v6452;

    // 0x1410d94a4: shr r10, 0x20
    r10 = t189;

    // 0x1410d94a8: shr r10, cl
    r10 = t190;

    // 0x1410d94ab: xor r10, r9
    r10 = t191;

    // 0x1410d94ae: imul r10, rdx
    r10 = t192;

    // 0x1410d94b2: xor r10, r12
    r10 = t193;

    // 0x1410d94bf: xor rcx, r10
    rcx = t194;

    // 0x1410d94c6: mov r10, qword ptr [rbp - 0x50]
    r10 = v2792;

    // 0x1410d94cd: mov r8, qword ptr [rbp - 0x30]
    r8 = v2811;

    // 0x1410d94d8: add r9, r13
    r9 = v5795;

    // 0x1410d94e5: sub r14, r9
    r14 = t195;

    // 0x1410d94f2: or rcx, rsi
    rcx = t196;

    // 0x1410d94f5: sete dil
    rdi = t197;

    // 0x1410d9503: xor rax, rdx
    rax = t198;

    // 0x1410d9506: imul rax, rdx
    rax = t199;

    // 0x1410d950a: mov rcx, rax
    rcx = v6576;

    // 0x1410d950d: shr rcx, 0x3c
    rcx = t200;

    // 0x1410d9511: mov rsi, rax
    rsi = v6576;

    // 0x1410d9514: shr rsi, 0x20
    rsi = t201;

    // 0x1410d9518: shr rsi, cl
    rsi = t202;

    // 0x1410d951e: xor rsi, rax
    rsi = t203;

    // 0x1410d9521: imul rsi, rdx
    rsi = t204;

    // 0x1410d9525: xor rsi, r12
    rsi = t205;

    // 0x1410d952c: sub rsi, r13
    rsi = t206;

    // 0x1410d952f: sub rsi, rbx
    rsi = v6641;

    // 0x1410d9532: sub rsi, r11
    rsi = v6649;

    // 0x1410d9535: sub rsi, r14
    rsi = v6657;

    // 0x1410d9542: add rdx, rsi
    rdx = t207;

    // 0x1410d9545: add r9, qword ptr [rbp - 0xd8]
    r9 = t208;

    // 0x1410d954c: add r9, r14
    r9 = v6683;

    // 0x1410d9559: add rax, r9
    rax = t209;

    // 0x1410d955c: mov rsi, rax
    rsi = v6701;

    // 0x1410d955f: mov r9, rdi
    r9 = v6605;

    // 0x1410d956f: mov r8, qword ptr [rbp - 0x10]
    r8 = v4835;

    // 0x1410d9573: mov rax, r8
    rax = v6734;

    // 0x1410d9579: add rsi, rdx
    rsi = v6709;

    // 0x1410d958d: mov rcx, qword ptr [rbp - 0x80]
    rcx = v3437;

    // 0x1410d9591: imul rsi, rcx
    rsi = t210;

    // 0x1410d9595: sub rcx, rax
    rcx = t211;

    // 0x1410d9598: mov rdi, qword ptr [rbp - 0x18]
    rdi = v5616;

    // 0x1410d959c: or rdi, qword ptr [rbp - 0x40]
    rdi = v6780;

    // 0x1410d95a0: mov r11, qword ptr [rbp - 0x38]
    r11 = v6172;

    // 0x1410d95a4: mov r10, r11
    r10 = v6789;

    // 0x1410d95a7: or r10, qword ptr [rbp - 0x48]
    r10 = v5716;

    // 0x1410d95ab: mov r14, qword ptr [rbp - 0x28]
    r14 = v3630;

    // 0x1410d95af: or r14, rdi
    r14 = t212;

    // 0x1410d95b2: or r14, r10
    r14 = t213;

    // 0x1410d95b5: mov r12, r10
    r12 = v6793;

    // 0x1410d95bc: imul rcx, r14
    rcx = t214;

    // 0x1410d95c0: sub rsi, rax
    rsi = t215;

    // 0x1410d95c3: add rax, rcx
    rax = t216;

    // 0x1410d95c6: sub rsi, rcx
    rsi = t217;

    // 0x1410d95c9: mov r10, r9
    r10 = v6711;

    // 0x1410d95cc: mov r13, r9
    r13 = v6711;

    // 0x1410d95d6: or r10, r15
    r10 = v6545;

    // 0x1410d95dd: add rsi, rax
    rsi = v6841;

    // 0x1410d95e0: or rdi, r15
    rdi = v6782;

    // 0x1410d95e3: mov rcx, r8
    rcx = v6734;

    // 0x1410d95e6: mov rbx, qword ptr [rbp - 0xa8]
    rbx = v3463;

    // 0x1410d95f4: mov r9, rax
    r9 = v6909;

    // 0x1410d95fa: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v3517;

    // 0x1410d9601: mov rdx, qword ptr [rbp - 0x90]
    rdx = v3450;

    // 0x1410d9608: sub rdx, rcx
    rdx = t218;

    // 0x1410d960b: or rdi, r13
    rdi = v6891;

    // 0x1410d960e: or rdi, r12
    rdi = t219;

    // 0x1410d9611: imul rdx, rdi
    rdx = t220;

    // 0x1410d9615: add rdx, rcx
    rdx = t221;

    // 0x1410d961f: mov rdx, rbx
    rdx = v6900;

    // 0x1410d9632: mov r15, rbx
    r15 = v6900;

    // 0x1410d9639: mov r13, r8
    r13 = v6734;

    // 0x1410d965c: mov rax, rbx
    rax = v6900;

    // 0x1410d9666: mov rcx, qword ptr [rbp - 0x20]
    rcx = v4803;

    // 0x1410d966d: sub rcx, rax
    rcx = v7084;

    // 0x1410d9670: add rax, r13
    rax = v7061;

    // 0x1410d9677: add rcx, rax
    rcx = v7100;

    // 0x1410d967e: mov rax, qword ptr [rbp - 0xa0]
    rax = v3476;

    // 0x1410d9685: sub r8, rax
    r8 = t222;

    // 0x1410d968c: add r8, rax
    r8 = v7131;

    // 0x1410d969d: mov rcx, qword ptr [rbp - 0x118]
    rcx = v3806;

    // 0x1410d96a4: imul rcx, r15
    rcx = t223;

    // 0x1410d96a8: add rcx, qword ptr [rbp - 0x120]
    rcx = t224;

    // 0x1410d96b2: mov rax, qword ptr [rbp - 0x88]
    rax = v3072;

    // 0x1410d96b9: imul r15, rax
    r15 = t225;

    // 0x1410d96bd: mov rdx, qword ptr [rbp - 0x128]
    rdx = v3827;

    // 0x1410d96c4: add rax, rdx
    rax = t226;

    // 0x1410d96c7: add r15, rdx
    r15 = t227;

    // 0x1410d96ca: mov r12, qword ptr [rbp - 0x48]
    r12 = v5716;

    // 0x1410d96ce: mov r9, r12
    r9 = v7211;

    // 0x1410d96d1: or r9, qword ptr [rbp - 0x18]
    r9 = t228;

    // 0x1410d96d5: imul rax, r9
    rax = t229;

    // 0x1410d96d9: add rcx, rax
    rcx = t230;

    // 0x1410d96dc: sub r15, rax
    r15 = t231;

    // 0x1410d96df: mov rbx, qword ptr [rbp - 0x130]
    rbx = v3848;

    // 0x1410d96e6: sub rbx, rax
    rbx = t232;

    // 0x1410d96e9: mov r14, r11
    r14 = v6789;

    // 0x1410d96ec: mov r8, qword ptr [rbp - 0x40]
    r8 = v6093;

    // 0x1410d96f0: or r14, r8
    r14 = v7254;

    // 0x1410d96f7: add rcx, r15
    rcx = v7226;

    // 0x1410d96fa: sub rbx, r15
    rbx = v7244;

    // 0x1410d9701: add rbx, rcx
    rbx = v7267;

    // 0x1410d9704: mov rcx, r13
    rcx = v7061;

    // 0x1410d9707: imul rcx, qword ptr [rbp - 0x28]
    rcx = t233;

    // 0x1410d9716: imul rdx, rcx
    rdx = t234;

    // 0x1410d9724: imul rcx, rax
    rcx = t235;

    // 0x1410d9728: add rcx, r13
    rcx = t236;

    // 0x1410d972b: sub rdx, r13
    rdx = t237;

    // 0x1410d9731: mov r15, qword ptr [rbp - 0x138]
    r15 = v3491;

    // 0x1410d9738: imul rax, r15
    rax = t238;

    // 0x1410d973c: add r15, rdx
    r15 = t239;

    // 0x1410d973f: add rax, rdx
    rax = t240;

    // 0x1410d9742: imul r9, r15
    r9 = t241;

    // 0x1410d9746: add rcx, r9
    rcx = t242;

    // 0x1410d9749: sub rax, r9
    rax = t243;

    // 0x1410d974c: sub r15, r9
    r15 = t244;

    // 0x1410d9753: add rcx, rax
    rcx = v7362;

    // 0x1410d9756: sub r15, rax
    r15 = v7378;

    // 0x1410d975d: add r15, rcx
    r15 = v7390;

    // 0x1410d9760: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v5559;

    // 0x1410d9767: or rcx, qword ptr [rbp - 0x100]
    rcx = t245;

    // 0x1410d976e: mov r11, qword ptr [rbp - 0x50]
    r11 = v2792;

    // 0x1410d9777: mov dl, byte ptr [rbp - 1]
    rdx = t246;

    // 0x1410d977c: or rcx, qword ptr [rbp - 0x108]
    rcx = t247;

    // 0x1410d9783: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v2673;

    // 0x1410d978a: mov r13, qword ptr [rbp - 0xe8]
    r13 = v6745;

    // 0x1410d9798: mov rsi, qword ptr [rbp - 0x90]
    rsi = v6951;

    // 0x1410d97a3: mov rsi, qword ptr [rbp - 0x20]
    rsi = v7112;

    // 0x1410d97ab: mov rsi, qword ptr [rbp - 0x10]
    rsi = v7145;

    // 0x1410d97c1: mov r15, rcx
    r15 = v7449;

    // 0x1410d97c4: setne cl
    rcx = t248;

    // 0x1410d97c7: or cl, dl
    rcx = t248;

    // 0x1410d97c9: and cl, al
    rcx = t249;

    // 0x1410d97cb: movzx eax, cl
    rax = t250;

    // 0x1410d97ce: or rax, r14
    rax = v7556;

    // 0x1410d97db: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v3504;

    // 0x1410d97e6: mov rsi, qword ptr [rbp - 0x70]
    rsi = v4961;

    // 0x1410d97ea: sub rdx, rsi
    rdx = t251;

    // 0x1410d97ed: imul rdx, rax
    rdx = t252;

    // 0x1410d97f1: sub rcx, rsi
    rcx = t251;

    // 0x1410d97f4: sub rcx, rdx
    rcx = t253;

    // 0x1410d97fb: add rcx, rdx
    rcx = v7583;

    // 0x1410d97fe: add rcx, rsi
    rcx = t254;

    // 0x1410d9808: mov rax, qword ptr [rbp - 0x110]
    rax = v4818;

    // 0x1410d980f: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v3517;

    // 0x1410d9816: sub rax, rcx
    rax = t255;

    // 0x1410d981d: add rax, rcx
    rax = v7636;

    // 0x1410d9827: mov rax, qword ptr [rbp - 0x140]
    rax = v3776;

    // 0x1410d982e: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v3530;

    // 0x1410d9835: sub rax, rcx
    rax = t256;

    // 0x1410d983c: add rax, rcx
    rax = v7671;

    // 0x1410d9846: mov rax, qword ptr [rbp - 0x148]
    rax = v3761;

    // 0x1410d984d: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v3543;

    // 0x1410d9854: sub rax, rcx
    rax = t257;

    // 0x1410d985b: add rax, rcx
    rax = v7706;

    // 0x1410d9865: mov rax, qword ptr [rbp - 0x158]
    rax = v3556;

    // 0x1410d986c: mov rcx, qword ptr [rbp - 0x150]
    rcx = v3791;

    // 0x1410d9873: sub rcx, rax
    rcx = t258;

    // 0x1410d987a: add rcx, rax
    rcx = v7739;

    // 0x1410d9884: mov rax, qword ptr [rbp - 0x160]
    rax = v3569;

    // 0x1410d988b: mov r9, qword ptr [rbp - 0x78]
    r9 = v4850;

    // 0x1410d988f: sub rax, r9
    rax = t259;

    // 0x1410d9892: imul rax, rdi
    rax = t260;

    // 0x1410d9896: add rax, r9
    rax = t261;

    // 0x1410d98a0: mov rcx, qword ptr [rbp - 0x68]
    rcx = v5266;

    // 0x1410d98a4: mov rdx, qword ptr [rbp - 0x60]
    rdx = v5745;

    // 0x1410d98a8: sub rdx, rcx
    rdx = t262;

    // 0x1410d98b5: add rax, rdx
    rax = t263;

    // 0x1410d98b8: imul rax, r12
    rax = t264;

    // 0x1410d98bc: add rax, rcx
    rax = t265;

    // 0x1410d98c9: sub rcx, rax
    rcx = t266;

    // 0x1410d98d0: mov rdx, qword ptr [rbp - 0x58]
    rdx = v6201;

    // 0x1410d98d4: sub rdx, rax
    rdx = t267;

    // 0x1410d98d7: sub rdx, rcx
    rdx = v7859;

    // 0x1410d98da: mov rsi, rdx
    rsi = v7867;

    // 0x1410d98e7: add rdx, rsi
    rdx = t268;

    // 0x1410d98ef: sub r9, rax
    r9 = t269;

    // 0x1410d98f2: sub r9, rcx
    r9 = v7891;

    // 0x1410d98f5: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v3424;

    // 0x1410d98fc: sub r9, rdx
    r9 = v7899;

    // 0x1410d98ff: sub r9, rdi
    r9 = t270;

    // 0x1410d990c: add rsi, r9
    rsi = t271;

    // 0x1410d990f: add rax, rdi
    rax = t272;

    // 0x1410d9912: add rax, rcx
    rax = v7935;

    // 0x1410d9915: add rax, rdx
    rax = v7943;

    // 0x1410d9922: add rcx, rax
    rcx = t273;

    // 0x1410d9929: add rcx, rsi
    rcx = v7961;

    // 0x1410d995e: add rax, qword ptr [rbp - 0x30]
    rax = t274;

    // 0x1410d996a: mov r9, qword ptr [rbp - 0x98]
    r9 = v3478;

    // 0x1410d9981: add rcx, rax
    rcx = v8048;

    // 0x1410d998b: mov rsi, qword ptr [rbp - 0x28]
    rsi = v3630;

    // 0x1410d998f: mov rax, rsi
    rax = v8075;

    // 0x1410d999c: imul rsi, rcx
    rsi = t275;

    // 0x1410d99aa: add rcx, rsi
    rcx = t276;

    // 0x1410d99ad: imul rcx, qword ptr [rbp - 0x18]
    rcx = v8087;

    // 0x1410d99b2: mov rdi, qword ptr [rbp - 0x80]
    rdi = v6793;

    // 0x1410d99b6: or rdi, r8
    rdi = v8099;

    // 0x1410d99c3: imul rax, rdx
    rax = t277;

    // 0x1410d99c7: sub rsi, rcx
    rsi = t278;

    // 0x1410d99ca: add rdx, rsi
    rdx = t279;

    // 0x1410d99cd: imul rdx, rdi
    rdx = t280;

    // 0x1410d99d1: sub rsi, rdx
    rsi = t281;

    // 0x1410d99d4: mov rdi, rsi
    rdi = v8134;

    // 0x1410d99e1: add rsi, rdi
    rsi = t282;

    // 0x1410d99e8: add rax, r9
    rax = t283;

    // 0x1410d99eb: add rax, rcx
    rax = t284;

    // 0x1410d99ee: add rax, rdx
    rax = t285;

    // 0x1410d99f1: add rax, rsi
    rax = v8174;

    // 0x1410d99fe: add rcx, rax
    rcx = t286;

    // 0x1410d9a01: add rcx, r13
    rcx = t287;

    // 0x1410d9a04: mov r12, r15
    r12 = v7536;

    // 0x1410d9a0e: pop rbp
    rbp = v2057;

    // 0x140470b54: mov rsp, r12
    rsp = v8208;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6883;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7475;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v7488;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7501;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v7287;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v7410;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7615;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v7650;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v7685;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v7720;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v7755;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7790;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140470b64: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t288;
    *(uint8_t*)0x7fff001fee4e = t289;
    *(uint8_t*)0x7fff001fee4d = t290;
    *(uint8_t*)0x7fff001fee4c = t291;
    *(uint8_t*)0x7fff001fee4b = t292;
    *(uint8_t*)0x7fff001fee4a = t293;
    *(uint8_t*)0x7fff001fee49 = t294;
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
    *(uint8_t*)0x7fff001fee77 = t295;
    *(uint8_t*)0x7fff001fee76 = t296;
    *(uint8_t*)0x7fff001fee75 = t297;
    *(uint8_t*)0x7fff001fee74 = t298;
    *(uint8_t*)0x7fff001fee73 = t299;
    *(uint8_t*)0x7fff001fee72 = t300;
    *(uint8_t*)0x7fff001fee71 = t301;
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
    *(uint8_t*)0x7fff001fee97 = t302;
    *(uint8_t*)0x7fff001fee96 = t303;
    *(uint8_t*)0x7fff001fee95 = t304;
    *(uint8_t*)0x7fff001fee94 = t305;
    *(uint8_t*)0x7fff001fee93 = t306;
    *(uint8_t*)0x7fff001fee92 = t307;
    *(uint8_t*)0x7fff001fee91 = t308;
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
    *(uint8_t*)0x7fff001feecf = t309;
    *(uint8_t*)0x7fff001feece = t310;
    *(uint8_t*)0x7fff001feecd = t311;
    *(uint8_t*)0x7fff001feecc = t312;
    *(uint8_t*)0x7fff001feecb = t313;
    *(uint8_t*)0x7fff001feeca = t314;
    *(uint8_t*)0x7fff001feec9 = t315;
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
    *(uint8_t*)0x7fff001fee27 = t316;
    *(uint8_t*)0x7fff001fee26 = t317;
    *(uint8_t*)0x7fff001fee25 = t318;
    *(uint8_t*)0x7fff001fee24 = t319;
    *(uint8_t*)0x7fff001fee23 = t320;
    *(uint8_t*)0x7fff001fee22 = t321;
    *(uint8_t*)0x7fff001fee21 = t322;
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
    *(uint8_t*)0x7fff001fef2f = t323;
    *(uint8_t*)0x7fff001fef2e = t324;
    *(uint8_t*)0x7fff001fef2d = t325;
    *(uint8_t*)0x7fff001fef2c = t326;
    *(uint8_t*)0x7fff001fef2b = t327;
    *(uint8_t*)0x7fff001fef2a = t328;
    *(uint8_t*)0x7fff001fef29 = t329;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t330;
    *(uint8_t*)0x7fff001fef3e = t331;
    *(uint8_t*)0x7fff001fef3d = t332;
    *(uint8_t*)0x7fff001fef3c = t333;
    *(uint8_t*)0x7fff001fef3b = t334;
    *(uint8_t*)0x7fff001fef3a = t335;
    *(uint8_t*)0x7fff001fef39 = t336;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t337;
    *(uint8_t*)0x7fff001fef46 = t338;
    *(uint8_t*)0x7fff001fef45 = t339;
    *(uint8_t*)0x7fff001fef44 = t340;
    *(uint8_t*)0x7fff001fef43 = t341;
    *(uint8_t*)0x7fff001fef42 = t342;
    *(uint8_t*)0x7fff001fef41 = t343;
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
    *(uint8_t*)0x7fff001fef67 = t344;
    *(uint8_t*)0x7fff001fef66 = t345;
    *(uint8_t*)0x7fff001fef65 = t346;
    *(uint8_t*)0x7fff001fef64 = t347;
    *(uint8_t*)0x7fff001fef63 = t348;
    *(uint8_t*)0x7fff001fef62 = t349;
    *(uint8_t*)0x7fff001fef61 = t350;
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
    *(uint8_t*)0x7fff001fef97 = t351;
    *(uint8_t*)0x7fff001fef96 = t352;
    *(uint8_t*)0x7fff001fef95 = t353;
    *(uint8_t*)0x7fff001fef94 = t354;
    *(uint8_t*)0x7fff001fef93 = t355;
    *(uint8_t*)0x7fff001fef92 = t356;
    *(uint8_t*)0x7fff001fef91 = t357;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t358;
    *(uint8_t*)0x7fff001fef9e = t359;
    *(uint8_t*)0x7fff001fef9d = t360;
    *(uint8_t*)0x7fff001fef9c = t361;
    *(uint8_t*)0x7fff001fef9b = t362;
    *(uint8_t*)0x7fff001fef9a = t363;
    *(uint8_t*)0x7fff001fef99 = t364;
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
    *(uint8_t*)0x7fff001fefb7 = t365;
    *(uint8_t*)0x7fff001fefb6 = t366;
    *(uint8_t*)0x7fff001fefb5 = t367;
    *(uint8_t*)0x7fff001fefb4 = t368;
    *(uint8_t*)0x7fff001fefb3 = t369;
    *(uint8_t*)0x7fff001fefb2 = t370;
    *(uint8_t*)0x7fff001fefb1 = t371;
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

    // 0x14044d50d: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x142ae6b72: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x142ae6b83: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1410d88db: push rbp
    *(uint8_t*)0x7fff001fee37 = t344;
    *(uint8_t*)0x7fff001fee36 = t345;
    *(uint8_t*)0x7fff001fee35 = t346;
    *(uint8_t*)0x7fff001fee34 = t347;
    *(uint8_t*)0x7fff001fee33 = t348;
    *(uint8_t*)0x7fff001fee32 = t349;
    *(uint8_t*)0x7fff001fee31 = t350;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1410d88fb: cmp rax, rcx
    *(bytes<0>*)<sym> = 0xaddb666dae036ba6;

    // 0x1410d890a: mov qword ptr [rbp - 0xb8], r12
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x7f;
    *(uint8_t*)0x7fff001fed7c = 0xff;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x1f;
    *(uint8_t*)0x7fff001fed79 = 0xee;
    *(uint64_t*)0x7fff001fed78 = v2673;

    // 0x1410d8911: mov qword ptr [rbp - 0x78], r8
    *(uint64_t*)0x7fff001fedb8 = v2813;

    // 0x1410d8956: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v2885;

    // 0x1410d8977: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v2923;

    // 0x1410d8998: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v2961;

    // 0x1410d89b9: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v2999;

    // 0x1410d8a64: mov qword ptr [rbp - 0x88], r12
    *(uint8_t*)0x7fff001fedaf = t372;
    *(uint8_t*)0x7fff001fedae = t373;
    *(uint8_t*)0x7fff001fedad = t374;
    *(uint8_t*)0x7fff001fedac = t375;
    *(uint8_t*)0x7fff001fedab = t376;
    *(uint8_t*)0x7fff001fedaa = t377;
    *(uint8_t*)0x7fff001feda9 = t378;
    *(uint64_t*)0x7fff001feda8 = v3072;

    // 0x1410d8a9a: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = t379;
    *(uint8_t*)0x7fff001fedee = t380;
    *(uint8_t*)0x7fff001feded = t381;
    *(uint8_t*)0x7fff001fedec = t382;
    *(uint8_t*)0x7fff001fedeb = t383;
    *(uint8_t*)0x7fff001fedea = t384;
    *(uint8_t*)0x7fff001fede9 = t385;
    *(uint64_t*)0x7fff001fede8 = v3161;

    // 0x1410d8aae: mov qword ptr [rbp - 0x30], r13
    *(uint64_t*)0x7fff001fee00 = v2811;

    // 0x1410d8abe: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v3298;

    // 0x1410d8aca: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v3315;

    // 0x1410d8ad6: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v3332;

    // 0x1410d8ae2: mov qword ptr [rbp - 0x40], rdi
    *(uint64_t*)0x7fff001fedf0 = v3351;

    // 0x1410d8b1d: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0xc6;
    *(uint8_t*)0x7fff001fed5e = 0x14;
    *(uint8_t*)0x7fff001fed5d = 0x7b;
    *(uint8_t*)0x7fff001fed5c = 0x8d;
    *(uint8_t*)0x7fff001fed5b = 0xc0;
    *(uint8_t*)0x7fff001fed5a = 0x70;
    *(uint8_t*)0x7fff001fed59 = 0x6;
    *(uint64_t*)0x7fff001fed58 = v3424;

    // 0x1410d8b28: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t386;
    *(uint8_t*)0x7fff001fedb6 = t387;
    *(uint8_t*)0x7fff001fedb5 = t388;
    *(uint8_t*)0x7fff001fedb4 = t389;
    *(uint8_t*)0x7fff001fedb3 = t390;
    *(uint8_t*)0x7fff001fedb2 = t391;
    *(uint8_t*)0x7fff001fedb1 = t392;
    *(uint64_t*)0x7fff001fedb0 = v3437;

    // 0x1410d8b30: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t393;
    *(uint8_t*)0x7fff001feda6 = t394;
    *(uint8_t*)0x7fff001feda5 = t395;
    *(uint8_t*)0x7fff001feda4 = t396;
    *(uint8_t*)0x7fff001feda3 = t397;
    *(uint8_t*)0x7fff001feda2 = t398;
    *(uint8_t*)0x7fff001feda1 = t399;
    *(uint64_t*)0x7fff001feda0 = v3450;

    // 0x1410d8b3b: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x60;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x4;
    *(uint64_t*)0x7fff001fed88 = v3463;

    // 0x1410d8b4d: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x1;
    *(uint8_t*)0x7fff001fed9b = 0x40;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x3d;
    *(uint64_t*)0x7fff001fed98 = v3478;

    // 0x1410d8b5b: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = t400;
    *(uint8_t*)0x7fff001fecfe = t401;
    *(uint8_t*)0x7fff001fecfd = t402;
    *(uint8_t*)0x7fff001fecfc = t403;
    *(uint8_t*)0x7fff001fecfb = t404;
    *(uint8_t*)0x7fff001fecfa = t405;
    *(uint8_t*)0x7fff001fecf9 = t406;
    *(uint64_t*)0x7fff001fecf8 = v3491;

    // 0x1410d8b69: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v3504;

    // 0x1410d8b77: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t407;
    *(uint8_t*)0x7fff001fed66 = t408;
    *(uint8_t*)0x7fff001fed65 = t409;
    *(uint8_t*)0x7fff001fed64 = t410;
    *(uint8_t*)0x7fff001fed63 = t411;
    *(uint8_t*)0x7fff001fed62 = t412;
    *(uint8_t*)0x7fff001fed61 = t413;
    *(uint64_t*)0x7fff001fed60 = v3517;

    // 0x1410d8b85: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t414;
    *(uint8_t*)0x7fff001fed6e = t415;
    *(uint8_t*)0x7fff001fed6d = t416;
    *(uint8_t*)0x7fff001fed6c = t417;
    *(uint8_t*)0x7fff001fed6b = t418;
    *(uint8_t*)0x7fff001fed6a = t419;
    *(uint8_t*)0x7fff001fed69 = t420;
    *(uint64_t*)0x7fff001fed68 = v3530;

    // 0x1410d8b93: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t421;
    *(uint8_t*)0x7fff001fed86 = t422;
    *(uint8_t*)0x7fff001fed85 = t423;
    *(uint8_t*)0x7fff001fed84 = t424;
    *(uint8_t*)0x7fff001fed83 = t425;
    *(uint8_t*)0x7fff001fed82 = t426;
    *(uint8_t*)0x7fff001fed81 = t427;
    *(uint64_t*)0x7fff001fed80 = v3543;

    // 0x1410d8ba1: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = t428;
    *(uint8_t*)0x7fff001fecde = t429;
    *(uint8_t*)0x7fff001fecdd = t430;
    *(uint8_t*)0x7fff001fecdc = t431;
    *(uint8_t*)0x7fff001fecdb = t432;
    *(uint8_t*)0x7fff001fecda = t433;
    *(uint8_t*)0x7fff001fecd9 = t434;
    *(uint64_t*)0x7fff001fecd8 = v3556;

    // 0x1410d8baf: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = t435;
    *(uint8_t*)0x7fff001fecd6 = t436;
    *(uint8_t*)0x7fff001fecd5 = t437;
    *(uint8_t*)0x7fff001fecd4 = t438;
    *(uint8_t*)0x7fff001fecd3 = t439;
    *(uint8_t*)0x7fff001fecd2 = t440;
    *(uint8_t*)0x7fff001fecd1 = t441;
    *(uint64_t*)0x7fff001fecd0 = v3569;

    // 0x1410d8bc1: mov qword ptr [r10 + r12], rcx
    *(uint8_t*)0x7fff001fed57 = 0xa4;
    *(uint8_t*)0x7fff001fed56 = 0xa9;
    *(uint8_t*)0x7fff001fed55 = 0x7b;
    *(uint8_t*)0x7fff001fed54 = 0xdd;
    *(uint8_t*)0x7fff001fed53 = 0x3;
    *(uint8_t*)0x7fff001fed52 = 0x15;
    *(uint8_t*)0x7fff001fed51 = 0x25;
    *(uint64_t*)0x7fff001fed50 = v3584;

    // 0x1410d8bd9: cmp r15, rcx
    *(bytes<0>*)<sym> = t442;

    // 0x1410d8be4: and ecx, ebx
    *(bytes<0>*)<sym> = t443;

    // 0x1410d8be9: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t444;
    *(uint8_t*)0x7fff001fee0e = t445;
    *(uint8_t*)0x7fff001fee0d = t446;
    *(uint8_t*)0x7fff001fee0c = t447;
    *(uint8_t*)0x7fff001fee0b = t448;
    *(uint8_t*)0x7fff001fee0a = t449;
    *(uint8_t*)0x7fff001fee09 = t450;
    *(uint64_t*)0x7fff001fee08 = v3630;

    // 0x1410d8bf7: mov qword ptr [rbp - 0xa0], r13
    *(uint8_t*)0x7fff001fed97 = t451;
    *(uint8_t*)0x7fff001fed96 = t452;
    *(uint8_t*)0x7fff001fed95 = t453;
    *(uint8_t*)0x7fff001fed94 = t454;
    *(uint8_t*)0x7fff001fed93 = t455;
    *(uint8_t*)0x7fff001fed92 = t456;
    *(uint8_t*)0x7fff001fed91 = t457;
    *(uint64_t*)0x7fff001fed90 = v3476;

    // 0x1410d8c12: cmp rdi, rcx
    *(bytes<0>*)<sym> = t458;

    // 0x1410d8c15: adc ebx, 0
    *(bytes<0>*)<sym> = t459;

    // 0x1410d8c1f: mov qword ptr [rbp - 0x120], rbx
    *(uint8_t*)0x7fff001fed17 = t460;
    *(uint8_t*)0x7fff001fed16 = t461;
    *(uint8_t*)0x7fff001fed15 = t462;
    *(uint8_t*)0x7fff001fed14 = t463;
    *(uint8_t*)0x7fff001fed13 = t464;
    *(uint8_t*)0x7fff001fed12 = t465;
    *(uint8_t*)0x7fff001fed11 = t466;
    *(uint64_t*)0x7fff001fed10 = v3714;

    // 0x1410d8c4b: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = 0xa4;
    *(uint8_t*)0x7fff001fecee = 0xa9;
    *(uint8_t*)0x7fff001feced = 0x7b;
    *(uint8_t*)0x7fff001fecec = 0xdd;
    *(uint8_t*)0x7fff001feceb = 0x3;
    *(uint8_t*)0x7fff001fecea = 0x15;
    *(uint8_t*)0x7fff001fece9 = 0x25;
    *(uint64_t*)0x7fff001fece8 = v3761;

    // 0x1410d8c5a: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = 0xa4;
    *(uint8_t*)0x7fff001fecf6 = 0xa9;
    *(uint8_t*)0x7fff001fecf5 = 0x7b;
    *(uint8_t*)0x7fff001fecf4 = 0xdd;
    *(uint8_t*)0x7fff001fecf3 = 0x3;
    *(uint8_t*)0x7fff001fecf2 = 0x15;
    *(uint8_t*)0x7fff001fecf1 = 0x25;
    *(uint64_t*)0x7fff001fecf0 = v3776;

    // 0x1410d8c69: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = 0xa4;
    *(uint8_t*)0x7fff001fece6 = 0xa9;
    *(uint8_t*)0x7fff001fece5 = 0x7b;
    *(uint8_t*)0x7fff001fece4 = 0xdd;
    *(uint8_t*)0x7fff001fece3 = 0x3;
    *(uint8_t*)0x7fff001fece2 = 0x15;
    *(uint8_t*)0x7fff001fece1 = 0x25;
    *(uint64_t*)0x7fff001fece0 = v3791;

    // 0x1410d8c77: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = t467;
    *(uint8_t*)0x7fff001fed1e = t468;
    *(uint8_t*)0x7fff001fed1d = t469;
    *(uint8_t*)0x7fff001fed1c = t470;
    *(uint8_t*)0x7fff001fed1b = t471;
    *(uint8_t*)0x7fff001fed1a = t472;
    *(uint8_t*)0x7fff001fed19 = t473;
    *(uint64_t*)0x7fff001fed18 = v3806;

    // 0x1410d8c8f: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = t474;
    *(uint8_t*)0x7fff001fed0e = t475;
    *(uint8_t*)0x7fff001fed0d = t476;
    *(uint8_t*)0x7fff001fed0c = t477;
    *(uint8_t*)0x7fff001fed0b = t478;
    *(uint8_t*)0x7fff001fed0a = t479;
    *(uint8_t*)0x7fff001fed09 = t480;
    *(uint64_t*)0x7fff001fed08 = v3827;

    // 0x1410d8c9d: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = t481;
    *(uint8_t*)0x7fff001fed06 = t482;
    *(uint8_t*)0x7fff001fed05 = t483;
    *(uint8_t*)0x7fff001fed04 = t484;
    *(uint8_t*)0x7fff001fed03 = t485;
    *(uint8_t*)0x7fff001fed02 = t486;
    *(uint8_t*)0x7fff001fed01 = t487;
    *(uint64_t*)0x7fff001fed00 = v3848;

    // 0x1410d8cac: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v3869;

    // 0x1410d8cc7: cmp rax, rcx
    *(bytes<0>*)<sym> = 0xe599ae336f3fb8b;

    // 0x1410d8cca: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x1410d8cda: cmp rax, rcx
    *(bytes<0>*)<sym> = 0xe599ae336f3fb8c;

    // 0x1410d8d44: mov qword ptr [rbp - 0x70], r10
    *(uint64_t*)0x7fff001fedc0 = v4041;

    // 0x1410d8d75: mov qword ptr [rbp - 0x60], r11
    *(uint64_t*)0x7fff001fedd0 = v3964;

    // 0x1410d8dd5: cmp rax, rdx
    *(bytes<0>*)<sym> = 0xe173882223e63aaf;

    // 0x1410d8de8: cmp rax, rdx
    *(bytes<0>*)<sym> = 0xe173882223e63ab0;

    // 0x1410d8dee: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0xa5;
    *(uint8_t*)0x7fff001fede6 = 0xc1;
    *(uint8_t*)0x7fff001fede5 = 0xed;
    *(uint8_t*)0x7fff001fede4 = 0x9f;
    *(uint8_t*)0x7fff001fede3 = 0x6d;
    *(uint8_t*)0x7fff001fede2 = 0x3d;
    *(uint8_t*)0x7fff001fede1 = 0xbf;
    *(uint64_t*)0x7fff001fede0 = v2792;

    // 0x1410d8df9: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v4257;

    // 0x1410d8e54: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v4374;

    // 0x1410d8e86: lea r8d, [r12 + rcx]
    *(bytes<0>*)<sym> = t488;

    // 0x1410d8eb6: and ecx, r11d
    *(bytes<0>*)<sym> = t489;

    // 0x1410d8eb9: and r8d, r11d
    *(bytes<0>*)<sym> = t489;

    // 0x1410d8ed2: add edi, r9d
    *(bytes<0>*)<sym> = t490;

    // 0x1410d8ed7: cmp r15d, ecx
    *(bytes<0>*)<sym> = t491;

    // 0x1410d8ee1: cmp r8d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410d8ee8: add edi, esi
    *(bytes<0>*)<sym> = t492;

    // 0x1410d8eec: and ecx, r11d
    *(bytes<0>*)<sym> = t493;

    // 0x1410d8ef4: and r11d, edi
    *(bytes<0>*)<sym> = t494;

    // 0x1410d8f23: cmp ebx, ecx
    *(bytes<0>*)<sym> = t495;

    // 0x1410d8f28: add r9d, esi
    *(bytes<0>*)<sym> = t496;

    // 0x1410d8f2d: test r9d, 0x7fffff
    *(bytes<0>*)<sym> = t497;

    // 0x1410d8f37: and ebx, esi
    *(bytes<0>*)<sym> = t498;

    // 0x1410d8f39: or ebx, eax
    *(bytes<0>*)<sym> = t499;

    // 0x1410d8f3d: cmp r11d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410d8f4f: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v4803;

    // 0x1410d8f5b: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0xa4;
    *(uint8_t*)0x7fff001fed26 = 0xa9;
    *(uint8_t*)0x7fff001fed25 = 0x7b;
    *(uint8_t*)0x7fff001fed24 = 0xdd;
    *(uint8_t*)0x7fff001fed23 = 0x3;
    *(uint8_t*)0x7fff001fed22 = 0x15;
    *(uint8_t*)0x7fff001fed21 = 0x25;
    *(uint64_t*)0x7fff001fed20 = v4818;

    // 0x1410d8f74: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v4835;

    // 0x1410d8f86: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0xa4;
    *(uint8_t*)0x7fff001fedbe = 0xa9;
    *(uint8_t*)0x7fff001fedbd = 0x7b;
    *(uint8_t*)0x7fff001fedbc = 0xdd;
    *(uint8_t*)0x7fff001fedbb = 0x3;
    *(uint8_t*)0x7fff001fedba = 0x15;
    *(uint8_t*)0x7fff001fedb9 = 0x25;
    *(uint64_t*)0x7fff001fedb8 = v4850;

    // 0x1410d8f94: test edx, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410d8fa5: add r13d, edi
    *(bytes<0>*)<sym> = t500;

    // 0x1410d8fa8: add r13d, ebx
    *(bytes<0>*)<sym> = t501;

    // 0x1410d8fc2: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t502;
    *(uint8_t*)0x7fff001fedc6 = t503;
    *(uint8_t*)0x7fff001fedc5 = t504;
    *(uint8_t*)0x7fff001fedc4 = t505;
    *(uint8_t*)0x7fff001fedc3 = t506;
    *(uint8_t*)0x7fff001fedc2 = t507;
    *(uint8_t*)0x7fff001fedc1 = t508;
    *(uint64_t*)0x7fff001fedc0 = v4961;

    // 0x1410d9006: mov qword ptr [rcx + r14], rax
    *(uint8_t*)0x7fff001ff00f = t509;
    *(uint8_t*)0x7fff001ff00e = t510;
    *(uint8_t*)0x7fff001ff00d = t511;
    *(uint8_t*)0x7fff001ff00c = t512;
    *(uint8_t*)0x7fff001ff00b = t513;
    *(uint8_t*)0x7fff001ff00a = t514;
    *(uint8_t*)0x7fff001ff009 = t515;
    *(uint64_t*)0x7fff001ff008 = v5025;

    // 0x1410d9016: lea ecx, [rsi + rax]
    *(bytes<0>*)<sym> = t516;

    // 0x1410d9019: and ecx, 0xffffff
    *(bytes<0>*)<sym> = t517;

    // 0x1410d902b: cmp ecx, eax
    *(bytes<0>*)<sym> = t518;

    // 0x1410d9031: add edx, esi
    *(bytes<0>*)<sym> = t519;

    // 0x1410d9046: test edx, 0xffffff
    *(bytes<0>*)<sym> = t520;

    // 0x1410d9050: and edi, esi
    *(bytes<0>*)<sym> = t521;

    // 0x1410d9052: add edi, eax
    *(bytes<0>*)<sym> = t522;

    // 0x1410d9078: mov qword ptr [rbp - 0x58], r9
    *(uint8_t*)0x7fff001feddf = t523;
    *(uint8_t*)0x7fff001fedde = t524;
    *(uint8_t*)0x7fff001feddd = t525;
    *(uint8_t*)0x7fff001feddc = t526;
    *(uint8_t*)0x7fff001feddb = t527;
    *(uint8_t*)0x7fff001fedda = t528;
    *(uint8_t*)0x7fff001fedd9 = t529;
    *(uint64_t*)0x7fff001fedd8 = v5198;

    // 0x1410d90b6: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = t530;
    *(uint8_t*)0x7fff001fedce = t531;
    *(uint8_t*)0x7fff001fedcd = t532;
    *(uint8_t*)0x7fff001fedcc = t533;
    *(uint8_t*)0x7fff001fedcb = t534;
    *(uint8_t*)0x7fff001fedca = t535;
    *(uint8_t*)0x7fff001fedc9 = t536;
    *(uint64_t*)0x7fff001fedc8 = v5266;

    // 0x1410d914a: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t537;
    *(uint8_t*)0x7fff001fed36 = t538;
    *(uint8_t*)0x7fff001fed35 = t539;
    *(uint8_t*)0x7fff001fed34 = t540;
    *(uint8_t*)0x7fff001fed33 = t541;
    *(uint8_t*)0x7fff001fed32 = t542;
    *(uint8_t*)0x7fff001fed31 = t543;
    *(uint64_t*)0x7fff001fed30 = v5437;

    // 0x1410d916b: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t544;
    *(uint8_t*)0x7fff001fed2e = t545;
    *(uint8_t*)0x7fff001fed2d = t546;
    *(uint8_t*)0x7fff001fed2c = t547;
    *(uint8_t*)0x7fff001fed2b = t548;
    *(uint8_t*)0x7fff001fed2a = t549;
    *(uint8_t*)0x7fff001fed29 = t550;
    *(uint64_t*)0x7fff001fed28 = v5477;

    // 0x1410d91b4: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t551;
    *(uint8_t*)0x7fff001fed3e = t552;
    *(uint8_t*)0x7fff001fed3d = t553;
    *(uint8_t*)0x7fff001fed3c = t554;
    *(uint8_t*)0x7fff001fed3b = t555;
    *(uint8_t*)0x7fff001fed3a = t556;
    *(uint8_t*)0x7fff001fed39 = t557;
    *(uint64_t*)0x7fff001fed38 = v5559;

    // 0x1410d91e3: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5616;

    // 0x1410d922f: and r11d, r14d
    *(bytes<0>*)<sym> = t558;

    // 0x1410d9232: mov qword ptr [rbp - 0x48], r11
    *(uint8_t*)0x7fff001fedef = t559;
    *(uint8_t*)0x7fff001fedee = t560;
    *(uint8_t*)0x7fff001feded = t561;
    *(uint8_t*)0x7fff001fedec = t562;
    *(uint8_t*)0x7fff001fedeb = t563;
    *(uint8_t*)0x7fff001fedea = t564;
    *(uint8_t*)0x7fff001fede9 = t565;
    *(uint64_t*)0x7fff001fede8 = v5716;

    // 0x1410d9240: mov qword ptr [rbp - 0x60], rbx
    *(uint8_t*)0x7fff001fedd7 = t566;
    *(uint8_t*)0x7fff001fedd6 = t567;
    *(uint8_t*)0x7fff001fedd5 = t568;
    *(uint8_t*)0x7fff001fedd4 = t569;
    *(uint8_t*)0x7fff001fedd3 = t570;
    *(uint8_t*)0x7fff001fedd2 = t571;
    *(uint8_t*)0x7fff001fedd1 = t572;
    *(uint64_t*)0x7fff001fedd0 = v5745;

    // 0x1410d936e: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6093;

    // 0x1410d93b0: mov qword ptr [rbp - 0x38], r14
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6172;

    // 0x1410d93be: mov qword ptr [rbp - 0x58], r8
    *(uint8_t*)0x7fff001feddf = 0xaa;
    *(uint8_t*)0x7fff001fedde = 0x7e;
    *(uint8_t*)0x7fff001feddd = 0x8;
    *(uint8_t*)0x7fff001feddc = 0x1a;
    *(uint8_t*)0x7fff001feddb = 0x5a;
    *(uint8_t*)0x7fff001fedda = 0x96;
    *(uint8_t*)0x7fff001fedd9 = 0x68;
    *(uint64_t*)0x7fff001fedd8 = v6201;

    // 0x1410d9528: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = t573;
    *(uint8_t*)0x7fff001fee06 = t574;
    *(uint8_t*)0x7fff001fee05 = t575;
    *(uint8_t*)0x7fff001fee04 = t576;
    *(uint8_t*)0x7fff001fee03 = t577;
    *(uint8_t*)0x7fff001fee02 = t578;
    *(uint8_t*)0x7fff001fee01 = t579;
    *(uint64_t*)0x7fff001fee00 = v6623;

    // 0x1410d957c: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = t580;
    *(uint8_t*)0x7fff001fed4e = t581;
    *(uint8_t*)0x7fff001fed4d = t582;
    *(uint8_t*)0x7fff001fed4c = t583;
    *(uint8_t*)0x7fff001fed4b = t584;
    *(uint8_t*)0x7fff001fed4a = t585;
    *(uint8_t*)0x7fff001fed49 = t586;
    *(uint64_t*)0x7fff001fed48 = v6745;

    // 0x1410d95b8: mov qword ptr [rbp - 0x80], r10
    *(uint8_t*)0x7fff001fedb7 = t587;
    *(uint8_t*)0x7fff001fedb6 = t588;
    *(uint8_t*)0x7fff001fedb5 = t589;
    *(uint8_t*)0x7fff001fedb4 = t590;
    *(uint8_t*)0x7fff001fedb3 = t563;
    *(uint8_t*)0x7fff001fedb2 = t564;
    *(uint8_t*)0x7fff001fedb1 = t565;
    *(uint64_t*)0x7fff001fedb0 = v6793;

    // 0x1410d95cf: mov qword ptr [rbp - 0xf0], r9
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v6711;

    // 0x1410d9618: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = t591;
    *(uint8_t*)0x7fff001feda6 = t592;
    *(uint8_t*)0x7fff001feda5 = t593;
    *(uint8_t*)0x7fff001feda4 = t594;
    *(uint8_t*)0x7fff001feda3 = t595;
    *(uint8_t*)0x7fff001feda2 = t596;
    *(uint8_t*)0x7fff001feda1 = t597;
    *(uint64_t*)0x7fff001feda0 = v6951;

    // 0x1410d9646: cmp r9, rdx
    *(bytes<0>*)<sym> = 0x50315258e;

    // 0x1410d964f: cmp r9, rax
    *(bytes<0>*)<sym> = 0x50315258e;

    // 0x1410d967a: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x60;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x4;
    *(uint64_t*)0x7fff001fee10 = v7112;

    // 0x1410d968f: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = t598;
    *(uint8_t*)0x7fff001fee26 = t599;
    *(uint8_t*)0x7fff001fee25 = t600;
    *(uint8_t*)0x7fff001fee24 = t601;
    *(uint8_t*)0x7fff001fee23 = t602;
    *(uint8_t*)0x7fff001fee22 = t603;
    *(uint8_t*)0x7fff001fee21 = t604;
    *(uint64_t*)0x7fff001fee20 = v7145;

    // 0x1410d9791: mov qword ptr [rcx], r13
    *(uint8_t*)0x7fff001fee47 = t605;
    *(uint8_t*)0x7fff001fee46 = t606;
    *(uint8_t*)0x7fff001fee45 = t607;
    *(uint8_t*)0x7fff001fee44 = t608;
    *(uint8_t*)0x7fff001fee43 = t609;
    *(uint8_t*)0x7fff001fee42 = t610;
    *(uint8_t*)0x7fff001fee41 = t611;
    *(uint64_t*)0x7fff001fee40 = v7451;

    // 0x1410d9794: mov qword ptr [rcx + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t612;
    *(uint8_t*)0x7fff001fee4e = t613;
    *(uint8_t*)0x7fff001fee4d = t614;
    *(uint8_t*)0x7fff001fee4c = t615;
    *(uint8_t*)0x7fff001fee4b = t616;
    *(uint8_t*)0x7fff001fee4a = t617;
    *(uint8_t*)0x7fff001fee49 = t618;
    *(uint64_t*)0x7fff001fee48 = v6883;

    // 0x1410d979f: mov qword ptr [rcx + 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = t619;
    *(uint8_t*)0x7fff001fee76 = t620;
    *(uint8_t*)0x7fff001fee75 = t621;
    *(uint8_t*)0x7fff001fee74 = t622;
    *(uint8_t*)0x7fff001fee73 = t623;
    *(uint8_t*)0x7fff001fee72 = t624;
    *(uint8_t*)0x7fff001fee71 = t625;
    *(uint64_t*)0x7fff001fee70 = v7475;

    // 0x1410d97a7: mov qword ptr [rcx + 0x48], rsi
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v7488;

    // 0x1410d97af: mov qword ptr [rcx + 0x50], rsi
    *(uint8_t*)0x7fff001fee97 = t626;
    *(uint8_t*)0x7fff001fee96 = t627;
    *(uint8_t*)0x7fff001fee95 = t628;
    *(uint8_t*)0x7fff001fee94 = t629;
    *(uint8_t*)0x7fff001fee93 = t630;
    *(uint8_t*)0x7fff001fee92 = t631;
    *(uint8_t*)0x7fff001fee91 = t632;
    *(uint64_t*)0x7fff001fee90 = v7501;

    // 0x1410d97b3: mov qword ptr [rcx + 0x88], rbx
    *(uint8_t*)0x7fff001feecf = t633;
    *(uint8_t*)0x7fff001feece = t634;
    *(uint8_t*)0x7fff001feecd = t635;
    *(uint8_t*)0x7fff001feecc = t636;
    *(uint8_t*)0x7fff001feecb = t637;
    *(uint8_t*)0x7fff001feeca = t638;
    *(uint8_t*)0x7fff001feec9 = t639;
    *(uint64_t*)0x7fff001feec8 = v7287;

    // 0x1410d97ba: mov qword ptr [rcx + 0xe8], r15
    *(uint8_t*)0x7fff001fef2f = t640;
    *(uint8_t*)0x7fff001fef2e = t641;
    *(uint8_t*)0x7fff001fef2d = t642;
    *(uint8_t*)0x7fff001fef2c = t643;
    *(uint8_t*)0x7fff001fef2b = t644;
    *(uint8_t*)0x7fff001fef2a = t645;
    *(uint8_t*)0x7fff001fef29 = t646;
    *(uint64_t*)0x7fff001fef28 = v7410;

    // 0x1410d97cb: movzx eax, cl
    *(bytes<0>*)<sym> = t647;
    *(bytes<0>*)<sym> = t648;

    // 0x1410d9801: mov qword ptr [r15 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t649;
    *(uint8_t*)0x7fff001fef36 = t650;
    *(uint8_t*)0x7fff001fef35 = t651;
    *(uint8_t*)0x7fff001fef34 = t652;
    *(uint8_t*)0x7fff001fef33 = t653;
    *(uint8_t*)0x7fff001fef32 = t654;
    *(uint8_t*)0x7fff001fef31 = t655;
    *(uint64_t*)0x7fff001fef30 = v7615;

    // 0x1410d9820: mov qword ptr [r15 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = t656;
    *(uint8_t*)0x7fff001fef3e = t657;
    *(uint8_t*)0x7fff001fef3d = t658;
    *(uint8_t*)0x7fff001fef3c = t659;
    *(uint8_t*)0x7fff001fef3b = t660;
    *(uint8_t*)0x7fff001fef3a = t661;
    *(uint8_t*)0x7fff001fef39 = t662;
    *(uint64_t*)0x7fff001fef38 = v7650;

    // 0x1410d983f: mov qword ptr [r15 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t663;
    *(uint8_t*)0x7fff001fef66 = t664;
    *(uint8_t*)0x7fff001fef65 = t665;
    *(uint8_t*)0x7fff001fef64 = t666;
    *(uint8_t*)0x7fff001fef63 = t667;
    *(uint8_t*)0x7fff001fef62 = t668;
    *(uint8_t*)0x7fff001fef61 = t669;
    *(uint64_t*)0x7fff001fef60 = v7685;

    // 0x1410d985e: mov qword ptr [r15 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t670;
    *(uint8_t*)0x7fff001fef96 = t671;
    *(uint8_t*)0x7fff001fef95 = t672;
    *(uint8_t*)0x7fff001fef94 = t673;
    *(uint8_t*)0x7fff001fef93 = t674;
    *(uint8_t*)0x7fff001fef92 = t675;
    *(uint8_t*)0x7fff001fef91 = t676;
    *(uint64_t*)0x7fff001fef90 = v7720;

    // 0x1410d987d: mov qword ptr [r15 + 0x158], rcx
    *(uint8_t*)0x7fff001fef9f = t677;
    *(uint8_t*)0x7fff001fef9e = t678;
    *(uint8_t*)0x7fff001fef9d = t679;
    *(uint8_t*)0x7fff001fef9c = t680;
    *(uint8_t*)0x7fff001fef9b = t681;
    *(uint8_t*)0x7fff001fef9a = t682;
    *(uint8_t*)0x7fff001fef99 = t683;
    *(uint64_t*)0x7fff001fef98 = v7755;

    // 0x1410d9899: mov qword ptr [r15 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t684;
    *(uint8_t*)0x7fff001fefb6 = t685;
    *(uint8_t*)0x7fff001fefb5 = t686;
    *(uint8_t*)0x7fff001fefb4 = t687;
    *(uint8_t*)0x7fff001fefb3 = t688;
    *(uint8_t*)0x7fff001fefb2 = t689;
    *(uint8_t*)0x7fff001fefb1 = t690;
    *(uint64_t*)0x7fff001fefb0 = v7790;

    // 0x1410d992c: mov qword ptr [r15 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t691;
    *(uint8_t*)0x7fff001fefde = t692;
    *(uint8_t*)0x7fff001fefdd = t693;
    *(uint8_t*)0x7fff001fefdc = t694;
    *(uint8_t*)0x7fff001fefdb = t695;
    *(uint8_t*)0x7fff001fefda = t696;
    *(uint8_t*)0x7fff001fefd9 = t697;
    *(uint64_t*)0x7fff001fefd8 = v7973;

    // 0x1410d994d: mov qword ptr [r15 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = 0x2c;
    *(uint8_t*)0x7fff001fefe6 = 0x64;
    *(uint8_t*)0x7fff001fefe5 = 0x83;
    *(uint8_t*)0x7fff001fefe4 = 0xda;
    *(uint8_t*)0x7fff001fefe3 = 0xe3;
    *(uint8_t*)0x7fff001fefe2 = 0xda;
    *(uint8_t*)0x7fff001fefe1 = 0x9f;
    *(uint64_t*)0x7fff001fefe0 = v8003;

    // 0x1410d9984: mov qword ptr [r15 + 0x1a8], rcx
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x1;
    *(uint8_t*)0x7fff001fefeb = 0x40;
    *(uint8_t*)0x7fff001fefea = 0x3e;
    *(uint8_t*)0x7fff001fefe9 = 0x6;
    *(uint64_t*)0x7fff001fefe8 = v8056;

    // 0x140470b57: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x47;
    *(uint8_t*)0x7fff001fee39 = 0xb;
    *(uint64_t*)0x7fff001fee38 = 0x140470b5c;

    // 0x140470b64: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x47;
    *(uint8_t*)0x7fff001feff9 = 0xb;
    *(uint64_t*)0x7fff001feff8 = 0x140470b68;

    // 0x0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t698;
    *(uint8_t*)0x0 = t698;

    // 0x2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t699;
    *(uint8_t*)0x0 = t699;

    // 0x4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t700;
    *(uint8_t*)0x0 = t700;

    // 0x6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t701;
    *(uint8_t*)0x0 = t701;

    // 0x8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t702;
    *(uint8_t*)0x0 = t702;

    // 0xa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t703;
    *(uint8_t*)0x0 = t703;

    // 0xc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t704;
    *(uint8_t*)0x0 = t704;

    // 0xe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t705;
    *(uint8_t*)0x0 = t705;

    // 0x10: add byte ptr [rax], al
    *(uint8_t*)0x0 = t706;
    *(uint8_t*)0x0 = t706;

    // 0x12: add byte ptr [rax], al
    *(uint8_t*)0x0 = t707;
    *(uint8_t*)0x0 = t707;

    // 0x14: add byte ptr [rax], al
    *(uint8_t*)0x0 = t708;
    *(uint8_t*)0x0 = t708;

    // 0x16: add byte ptr [rax], al
    *(uint8_t*)0x0 = t709;
    *(uint8_t*)0x0 = t709;

    // 0x18: add byte ptr [rax], al
    *(uint8_t*)0x0 = t710;
    *(uint8_t*)0x0 = t710;

    // 0x1a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t711;
    *(uint8_t*)0x0 = t711;

    // 0x1c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t712;
    *(uint8_t*)0x0 = t712;

    // 0x1e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t713;
    *(uint8_t*)0x0 = t713;

    // 0x20: add byte ptr [rax], al
    *(uint8_t*)0x0 = t714;
    *(uint8_t*)0x0 = t714;

    // 0x22: add byte ptr [rax], al
    *(uint8_t*)0x0 = t715;
    *(uint8_t*)0x0 = t715;

    // 0x24: add byte ptr [rax], al
    *(uint8_t*)0x0 = t716;
    *(uint8_t*)0x0 = t716;

    // 0x26: add byte ptr [rax], al
    *(uint8_t*)0x0 = t717;
    *(uint8_t*)0x0 = t717;

    // 0x28: add byte ptr [rax], al
    *(uint8_t*)0x0 = t718;
    *(uint8_t*)0x0 = t718;

    // 0x2a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t719;
    *(uint8_t*)0x0 = t719;

    // 0x2c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t720;
    *(uint8_t*)0x0 = t720;

    // 0x2e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t721;
    *(uint8_t*)0x0 = t721;

    // 0x30: add byte ptr [rax], al
    *(uint8_t*)0x0 = t722;
    *(uint8_t*)0x0 = t722;

    // 0x32: add byte ptr [rax], al
    *(uint8_t*)0x0 = t723;
    *(uint8_t*)0x0 = t723;

    // 0x34: add byte ptr [rax], al
    *(uint8_t*)0x0 = t724;
    *(uint8_t*)0x0 = t724;

    // 0x36: add byte ptr [rax], al
    *(uint8_t*)0x0 = t725;
    *(uint8_t*)0x0 = t725;

    // 0x38: add byte ptr [rax], al
    *(uint8_t*)0x0 = t726;
    *(uint8_t*)0x0 = t726;

    // 0x3a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t727;
    *(uint8_t*)0x0 = t727;

    // 0x3c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t728;
    *(uint8_t*)0x0 = t728;

    // 0x3e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t729;
    *(uint8_t*)0x0 = t729;

    // 0x40: add byte ptr [rax], al
    *(uint8_t*)0x0 = t730;
    *(uint8_t*)0x0 = t730;

    // 0x42: add byte ptr [rax], al
    *(uint8_t*)0x0 = t731;
    *(uint8_t*)0x0 = t731;

    // 0x44: add byte ptr [rax], al
    *(uint8_t*)0x0 = t732;
    *(uint8_t*)0x0 = t732;

    // 0x46: add byte ptr [rax], al
    *(uint8_t*)0x0 = t733;
    *(uint8_t*)0x0 = t733;

    // 0x48: add byte ptr [rax], al
    *(uint8_t*)0x0 = t734;
    *(uint8_t*)0x0 = t734;

    // 0x4a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t735;
    *(uint8_t*)0x0 = t735;

    // 0x4c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t736;
    *(uint8_t*)0x0 = t736;

    // 0x4e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t737;
    *(uint8_t*)0x0 = t737;

    // 0x50: add byte ptr [rax], al
    *(uint8_t*)0x0 = t738;
    *(uint8_t*)0x0 = t738;

    // 0x52: add byte ptr [rax], al
    *(uint8_t*)0x0 = t739;
    *(uint8_t*)0x0 = t739;

    // 0x54: add byte ptr [rax], al
    *(uint8_t*)0x0 = t740;
    *(uint8_t*)0x0 = t740;
```
