# Devirtualized pseudocode — chain driver_140477c4e

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140477c4e` |
| seed | `0x95a83703318ce193` |
| insns_emulated | `4000` |
| expected_insns | `7633` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1407d7bec` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3470 |
| raw mem_writes | 3220 |
| stmts after lifting | 6690 |
| constant-only writes before fold | 5192 |
| constant-only writes after fold  | 5192 |
| byte-stores coalesced | 397 |
| stmts killed by DCE | 3511 |
| CSE duplicate RHS avoided | 10 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.14 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x676583f77a89579f
   rdx = 0x0
   r12 = 0x7fff001fee40
   r13 = 0x1
   rsp = 0x7fff001fe920
   rip = 0x1407d7bf6
```

## CSE common sub-expressions

```
    t1 = (v3277 + v2403)
    t2 = zext<?>(v3306)
    t3 = zext<?>(v3309)
    t4 = zext<?>(v3319)
    t5 = zext<?>(v3322)
    t6 = zext<?>(v3330)
    t7 = zext<?>(v3339)
    t8 = zext<?>(v3348)
    t9 = zext<?>(v3356)
   t10 = zext<?>(v3365)
   t11 = zext<?>(v3368)
   t12 = zext<?>(v3377)
   t13 = (v3385 >> 0x1e)
   t14 = zext<?>(v3394)
   t15 = zext<?>(v3397)
   t16 = (v3407 >> 0x1d)
   t17 = zext<?>(v3427)
   t18 = concat(0x0, (((~(v3444) & ~(v3448)) == 1) ? 0x1 : 0x0))
   t19 = zext<?>(v3460)
   t20 = zext<?>(v3471)
   t21 = zext<?>(v3480)
   t22 = (v3481 << 0x1e)
   t23 = (v3378 | v3491)
   t24 = zext<?>(v3505)
   t25 = (v3513 >> 0x3c)
   t26 = (v3302 >> 0x3b)
   t27 = concat(extract<63:8>(v3522), (extract<7:0>(v3522) & 0x7))
   t28 = zext<?>(v3536)
   t29 = concat(extract<63:8>(v3506), (((~(v3546) & ~(v3550)) == 1) ? 0x1 : 0x0))
   t30 = zext<?>(v3554)
   t31 = concat(extract<63:8>(v3555), ((v3560 == 1) ? 0x1 : 0x0))
   t32 = concat(0x0, ((((~(v3444) & ~(v3448)) == 1) ? 0x1 : 0x0) & ((v3560 == 1) ? 0x1 : 0x0)))
   t33 = concat(0x0, (((((~(v3444) & ~(v3448)) == 1) ? 0x1 : 0x0) & ((v3560 == 1) ? 0x1 : 0x0)) | (((~(v3546) & ~(v3550)) == 1) ? 0x1 : 0x0)))
   t34 = concat(0x0, ((((((~(v3444) & ~(v3448)) == 1) ? 0x1 : 0x0) & ((v3560 == 1) ? 0x1 : 0x0)) | (((~(v3546) & ~(v3550)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v3522) & 0x7)))
   t35 = concat(extract<63:8>(v3515), (extract<7:0>(v3515) + zext<?>(v3588)))
   t36 = concat(extract<63:8>(v3515), ((extract<7:0>(v3515) + zext<?>(v3588)) - ((((((~(v3444) & ~(v3448)) == 1) ? 0x1 : 0x0) & ((v3560 == 1) ? 0x1 : 0x0)) | (((~(v3546) & ~(v3550)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v3522) & 0x7))))
   t37 = concat(extract<63:8>(v3515), (((extract<7:0>(v3515) + zext<?>(v3588)) - ((((((~(v3444) & ~(v3448)) == 1) ? 0x1 : 0x0) & ((v3560 == 1) ? 0x1 : 0x0)) | (((~(v3546) & ~(v3550)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v3522) & 0x7))) + 0xb))
   t38 = zext<?>(v3619)
   t39 = (v3620 << 0x3c)
   t40 = (v3498 & v3629)
   t41 = (v3631 | v3622)
   t42 = (v3656 * v3638)
   t43 = (v3658 + v2059)
   t44 = (v21963 ^ v21959)
   t45 = (v21965 * v21959)
   t46 = (v21976 >> 0x3c)
   t47 = (v21985 >> 0x20)
   t48 = (v21987 >> (zext<64>(extract<7:0>(v21978)) & 0x3f))
   t49 = (v21994 ^ v21972)
   t50 = (v22026 * v21959)
   t51 = (v22039 ^ v22037)
   t52 = (v22041 * v22037)
   t53 = (v22052 >> 0x3c)
   t54 = (v22061 >> 0x20)
   t55 = (v22063 >> (zext<64>(extract<7:0>(v22054)) & 0x3f))
   t56 = (v22070 ^ v22048)
   t57 = (v22077 * v22037)
   t58 = (v22084 ^ v22033)
   t59 = (v22097 ^ v22095)
   t60 = (v22099 * v22095)
   t61 = (v22110 >> 0x3c)
   t62 = (v22119 >> 0x20)
   t63 = (v22121 >> (zext<64>(extract<7:0>(v22112)) & 0x3f))
   t64 = (v22135 ^ v22088)
   t65 = (v22128 ^ v22106)
   t66 = (v22144 * v22095)
   t67 = (v22151 ^ v22033)
   t68 = (v22162 ^ v22155)
   t69 = (v22164 | v22137)
   t70 = concat(0x0, ((v22244 == 1) ? 0x1 : 0x0))
   t71 = (v22250 ^ v22248)
   t72 = (v22252 * v22248)
   t73 = (v22263 >> 0x3c)
   t74 = (v22272 >> 0x20)
   t75 = (v22274 >> (zext<64>(extract<7:0>(v22265)) & 0x3f))
   t76 = (v22281 ^ v22259)
   t77 = (v22288 * v22248)
   t78 = (v22295 ^ v22033)
   t79 = concat(0x0, ((v22321 == 1) ? 0x1 : 0x0))
   t80 = (v21961 ^ v22327)
   t81 = (v22329 * v22327)
   t82 = (v22340 >> 0x3c)
   t83 = (v22349 >> 0x20)
   t84 = (v22351 >> (zext<64>(extract<7:0>(v22342)) & 0x3f))
   t85 = zext<?>(v22365)
   t86 = (v22358 ^ v22336)
   t87 = (v22386 * v22327)
   t88 = (v22393 ^ v22033)
   t89 = (v22446 + v22397)
   t90 = (v22491 ^ v22487)
   t91 = (v22493 * v22487)
   t92 = (v22504 >> 0x3c)
   t93 = (v22513 >> 0x20)
   t94 = (v22515 >> (zext<64>(extract<7:0>(v22506)) & 0x3f))
   t95 = (v22531 ^ v22529)
   t96 = (v22533 * v22529)
   t97 = (v22544 >> 0x3c)
   t98 = (v22553 >> 0x20)
   t99 = (v22555 >> (zext<64>(extract<7:0>(v22546)) & 0x3f))
  t100 = (v22522 ^ v22500)
  t101 = (v22569 * v22487)
  t102 = (v22562 ^ v22540)
  t103 = (v22580 * v22529)
  t104 = (v22576 ^ v22587)
  t105 = (v22598 ^ v22591)
  t106 = (v22609 ^ v22607)
  t107 = (v22611 * v22607)
  t108 = (v22622 >> 0x3c)
  t109 = (v22631 >> 0x20)
  t110 = (v22633 >> (zext<64>(extract<7:0>(v22624)) & 0x3f))
  t111 = (v22640 ^ v22618)
  t112 = (v22647 * v22607)
  t113 = (v22654 ^ v22587)
  t114 = (v22665 ^ v22658)
  t115 = (v22676 ^ v22674)
  t116 = (v22678 * v22674)
  t117 = (v22689 >> 0x3c)
  t118 = (v22698 >> 0x20)
  t119 = (v22700 >> (zext<64>(extract<7:0>(v22691)) & 0x3f))
  t120 = (v22667 | v22600)
  t121 = (v22707 ^ v22685)
  t122 = (v22721 * v22674)
  t123 = (v22728 ^ v22587)
  t124 = (v22739 ^ v22732)
  t125 = (v22448 + v22750)
  t126 = (v22758 * v22373)
  t127 = (v22750 - v22766)
  t128 = (v22780 + v22770)
  t129 = (v22770 - v22798)
  t130 = (v22813 + v22821)
  t131 = (v22741 | v22714)
  t132 = concat(0x0, ((v22853 == 1) ? 0x1 : 0x0))
  t133 = zext<?>(v22859)
  t134 = (v22489 ^ v22869)
  t135 = (v22871 * v22869)
  t136 = (v22882 >> 0x3c)
  t137 = (v22891 >> 0x20)
  t138 = (v22893 >> (zext<64>(extract<7:0>(v22884)) & 0x3f))
  t139 = (v22900 ^ v22878)
  t140 = (v22907 * v22869)
  t141 = (v22914 ^ v22587)
  t142 = (v22936 + v22918)
  t143 = (v22938 - v22228)
  t144 = (v22946 - v22766)
  t145 = (v22954 - v22798)
  t146 = (v22962 - v22831)
  t147 = (v22980 + v22978)
  t148 = (v23016 + v22766)
  t149 = (v23024 + v22798)
  t150 = (v23032 + v22831)
  t151 = (v23048 + v23040)
  t152 = (v22982 * v22867)
  t153 = (v23050 + v23058)
  t154 = -(v23212)
  t155 = (v23212 + v23240)
  t156 = (v23197 - v23244)
  t157 = (v23272 * v23171)
  t158 = (v23274 + v23222)
  t159 = (v23278 - v23240)
  t160 = (v23286 - v23240)
  t161 = (v23252 + v23312)
  t162 = (v23260 - v23312)
  t163 = (v23302 - v23312)
  t164 = (v23324 * v23340)
  t165 = (v23316 + v23342)
  t166 = (v23332 - v23342)
  t167 = (v23362 | v22835)
  t168 = (v23364 | v3167)
  t169 = (v23354 * v23371)
  t170 = (v23378 + v23346)
  t171 = (v23442 * v23428)
  t172 = -(v23458)
  t173 = (v23450 - v23458)
  t174 = (v23476 - v23470)
  t175 = (v23470 + v23458)
  t176 = (v23444 - v23492)
  t177 = (v23514 - v23534)
  t178 = (v23484 - v23534)
  t179 = (v23522 + v23534)
  t180 = (v23538 * v23340)
  t181 = (v23546 - v23562)
  t182 = (v23554 + v23562)
  t183 = (v23566 * v23382)
  t184 = (v23574 + v23595)
  t185 = (v23582 | v23340)
  t186 = (v23645 | v23532)
  t187 = -(v23785)
  t188 = (v23652 | v23474)
  t189 = -(v23971)
  t190 = (v23985 * v23962)
  t191 = -(v23999)
  t192 = (v23916 - v23999)
  t193 = (v24015 - v24011)
  t194 = (v24023 * v23962)
  t195 = (v23628 * v24035)
  t196 = (v23716 + v24042)
  t197 = extract<63:56>(v2048)
  t198 = extract<55:48>(v2048)
  t199 = extract<47:40>(v2048)
  t200 = extract<39:32>(v2048)
  t201 = extract<31:24>(v2048)
  t202 = extract<23:16>(v2048)
  t203 = extract<15:8>(v2048)
  t204 = extract<63:56>(v2050)
  t205 = extract<55:48>(v2050)
  t206 = extract<47:40>(v2050)
  t207 = extract<39:32>(v2050)
  t208 = extract<31:24>(v2050)
  t209 = extract<23:16>(v2050)
  t210 = extract<15:8>(v2050)
  t211 = extract<63:56>(v2054)
  t212 = extract<55:48>(v2054)
  t213 = extract<47:40>(v2054)
  t214 = extract<39:32>(v2054)
  t215 = extract<31:24>(v2054)
  t216 = extract<23:16>(v2054)
  t217 = extract<15:8>(v2054)
  t218 = extract<63:56>(v2058)
  t219 = extract<55:48>(v2058)
  t220 = extract<47:40>(v2058)
  t221 = extract<39:32>(v2058)
  t222 = extract<31:24>(v2058)
  t223 = extract<23:16>(v2058)
  t224 = extract<15:8>(v2058)
  t225 = extract<63:56>(v2056)
  t226 = extract<55:48>(v2056)
  t227 = extract<47:40>(v2056)
  t228 = extract<39:32>(v2056)
  t229 = extract<31:24>(v2056)
  t230 = extract<23:16>(v2056)
  t231 = extract<15:8>(v2056)
  t232 = extract<63:56>(v2051)
  t233 = extract<55:48>(v2051)
  t234 = extract<47:40>(v2051)
  t235 = extract<39:32>(v2051)
  t236 = extract<31:24>(v2051)
  t237 = extract<23:16>(v2051)
  t238 = extract<15:8>(v2051)
  t239 = extract<63:56>(v2053)
  t240 = extract<55:48>(v2053)
  t241 = extract<47:40>(v2053)
  t242 = extract<39:32>(v2053)
  t243 = extract<31:24>(v2053)
  t244 = extract<23:16>(v2053)
  t245 = extract<15:8>(v2053)
  t246 = extract<63:56>(v2055)
  t247 = extract<55:48>(v2055)
  t248 = extract<47:40>(v2055)
  t249 = extract<39:32>(v2055)
  t250 = extract<31:24>(v2055)
  t251 = extract<23:16>(v2055)
  t252 = extract<15:8>(v2055)
  t253 = extract<63:56>(v2057)
  t254 = extract<55:48>(v2057)
  t255 = extract<47:40>(v2057)
  t256 = extract<39:32>(v2057)
  t257 = extract<31:24>(v2057)
  t258 = extract<23:16>(v2057)
  t259 = extract<15:8>(v2057)
  t260 = extract<63:56>(v2403)
  t261 = extract<55:48>(v2403)
  t262 = extract<47:40>(v2403)
  t263 = extract<39:32>(v2403)
  t264 = extract<31:24>(v2403)
  t265 = extract<23:16>(v2403)
  t266 = extract<15:8>(v2403)
  t267 = extract<63:56>(v2059)
  t268 = extract<55:48>(v2059)
  t269 = extract<47:40>(v2059)
  t270 = extract<39:32>(v2059)
  t271 = extract<31:24>(v2059)
  t272 = extract<23:16>(v2059)
  t273 = extract<15:8>(v2059)
  t274 = extract<63:56>(v2049)
  t275 = extract<55:48>(v2049)
  t276 = extract<47:40>(v2049)
  t277 = extract<39:32>(v2049)
  t278 = extract<31:24>(v2049)
  t279 = extract<23:16>(v2049)
  t280 = extract<15:8>(v2049)
  t281 = extract<63:56>(v3283)
  t282 = extract<55:48>(v3283)
  t283 = extract<47:40>(v3283)
  t284 = extract<39:32>(v3283)
  t285 = extract<31:24>(v3283)
  t286 = extract<23:16>(v3283)
  t287 = extract<15:8>(v3283)
  t288 = extract<31:0>(v3302)
  t289 = (v3306 & 0x3fffffff)
  t290 = (v3319 & 0x18fbdc21)
  t291 = (v3322 + v3322)
  t292 = (0x18fbdc21 + extract<31:0>(v3302))
  t293 = (v3339 & 0x3fffffff)
  t294 = -(v3330)
  t295 = extract<31:0>((v3302 + v3357))
  t296 = (v3365 + 0x18fbdc21)
  t297 = (v3368 & 0x3fffffff)
  t298 = extract<31:0>(v3387)
  t299 = (v3394 & 0x3fffffff)
  t300 = extract<63:56>(v3302)
  t301 = extract<55:48>(v3302)
  t302 = extract<47:40>(v3302)
  t303 = extract<39:32>(v3302)
  t304 = extract<31:24>(v3302)
  t305 = extract<23:16>(v3302)
  t306 = extract<15:8>(v3302)
  t307 = (extract<31:0>(v3420) & 0xf535242)
  t308 = (v3377 - v3348)
  t309 = (v3348 - v3309)
  t310 = ((extract<31:0>(v3387) + 0x27a9a921) + zext<?>(v3454))
  t311 = (v3460 - v3427)
  t312 = (v3471 - extract<31:0>(v3450))
  t313 = (v3480 & 0x3fffffff)
  t314 = (v3460 & 0x3fffffff)
  t315 = (v3505 - v3536)
  t316 = (v3427 | extract<31:0>(v3450))
  t317 = (v3536 - v3397)
  t318 = (((extract<7:0>(v3515) + zext<?>(v3588)) - ((((((~(v3444) & ~(v3448)) == 1) ? 0x1 : 0x0) & ((v3560 == 1) ? 0x1 : 0x0)) | (((~(v3546) & ~(v3550)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v3522) & 0x7))) + 0xb)
  t319 = zext<?>(v3618)
  t320 = extract<63:56>(v3638)
  t321 = extract<55:48>(v3638)
  t322 = extract<47:40>(v3638)
  t323 = extract<39:32>(v3638)
  t324 = extract<31:24>(v3638)
  t325 = extract<23:16>(v3638)
  t326 = extract<15:8>(v3638)
  t327 = extract<63:56>(v3662)
  t328 = extract<55:48>(v3662)
  t329 = extract<47:40>(v3662)
  t330 = extract<39:32>(v3662)
  t331 = extract<31:24>(v3662)
  t332 = extract<23:16>(v3662)
  t333 = extract<15:8>(v3662)
  t334 = extract<63:56>(v3694)
  t335 = extract<55:48>(v3694)
  t336 = extract<47:40>(v3694)
  t337 = extract<39:32>(v3694)
  t338 = extract<31:24>(v3694)
  t339 = extract<23:16>(v3694)
  t340 = extract<15:8>(v3694)
  t341 = extract<63:56>(v3707)
  t342 = extract<55:48>(v3707)
  t343 = extract<47:40>(v3707)
  t344 = extract<39:32>(v3707)
  t345 = extract<31:24>(v3707)
  t346 = extract<23:16>(v3707)
  t347 = extract<15:8>(v3707)
  t348 = extract<63:56>(v3733)
  t349 = extract<55:48>(v3733)
  t350 = extract<47:40>(v3733)
  t351 = extract<39:32>(v3733)
  t352 = extract<31:24>(v3733)
  t353 = extract<23:16>(v3733)
  t354 = extract<15:8>(v3733)
  t355 = extract<63:56>(v3759)
  t356 = extract<55:48>(v3759)
  t357 = extract<47:40>(v3759)
  t358 = extract<39:32>(v3759)
  t359 = extract<31:24>(v3759)
  t360 = extract<23:16>(v3759)
  t361 = extract<15:8>(v3759)
  t362 = extract<63:56>(v3772)
  t363 = extract<55:48>(v3772)
  t364 = extract<47:40>(v3772)
  t365 = extract<39:32>(v3772)
  t366 = extract<31:24>(v3772)
  t367 = extract<23:16>(v3772)
  t368 = extract<15:8>(v3772)
  t369 = (v22299 - v22306)
  t370 = (extract<31:0>(v22325) & extract<31:0>(v22246))
  t371 = extract<63:56>(v22366)
  t372 = extract<55:48>(v22366)
  t373 = extract<47:40>(v22366)
  t374 = extract<39:32>(v22366)
  t375 = extract<31:24>(v22365)
  t376 = extract<23:16>(v22365)
  t377 = extract<15:8>(v22365)
  t378 = (extract<31:0>(v22857) & 0x1)
  t379 = extract<63:56>(v22918)
  t380 = extract<55:48>(v22918)
  t381 = extract<47:40>(v22918)
  t382 = extract<39:32>(v22918)
  t383 = extract<31:24>(v22918)
  t384 = extract<23:16>(v22918)
  t385 = extract<15:8>(v22918)
  t386 = extract<63:56>(v22867)
  t387 = extract<55:48>(v22867)
  t388 = extract<47:40>(v22867)
  t389 = extract<39:32>(v22867)
  t390 = extract<31:24>(v22859)
  t391 = extract<23:16>(v22859)
  t392 = extract<15:8>(v22859)
  t393 = extract<63:56>(v23075)
  t394 = extract<55:48>(v23075)
  t395 = extract<47:40>(v23075)
  t396 = extract<39:32>(v23075)
  t397 = extract<31:24>(v23075)
  t398 = extract<23:16>(v23075)
  t399 = extract<15:8>(v23075)
  t400 = extract<63:56>(v23382)
  t401 = extract<55:48>(v23382)
  t402 = extract<47:40>(v23382)
  t403 = extract<39:32>(v23382)
  t404 = extract<31:24>(v23382)
  t405 = extract<23:16>(v23382)
  t406 = extract<15:8>(v23382)
  t407 = extract<63:56>(v23675)
  t408 = extract<55:48>(v23675)
  t409 = extract<47:40>(v23675)
  t410 = extract<39:32>(v23675)
  t411 = extract<31:24>(v23675)
  t412 = extract<23:16>(v23675)
  t413 = extract<15:8>(v23675)
  t414 = extract<63:56>(v23392)
  t415 = extract<55:48>(v23392)
  t416 = extract<47:40>(v23392)
  t417 = extract<39:32>(v23392)
  t418 = extract<31:24>(v23392)
  t419 = extract<23:16>(v23392)
  t420 = extract<15:8>(v23392)
  t421 = extract<63:56>(v23599)
  t422 = extract<55:48>(v23599)
  t423 = extract<47:40>(v23599)
  t424 = extract<39:32>(v23599)
  t425 = extract<31:24>(v23599)
  t426 = extract<23:16>(v23599)
  t427 = extract<15:8>(v23599)
  t428 = extract<63:56>(v23762)
  t429 = extract<55:48>(v23762)
  t430 = extract<47:40>(v23762)
  t431 = extract<39:32>(v23762)
  t432 = extract<31:24>(v23762)
  t433 = extract<23:16>(v23762)
  t434 = extract<15:8>(v23762)
  t435 = extract<63:56>(v24046)
  t436 = extract<55:48>(v24046)
  t437 = extract<47:40>(v24046)
  t438 = extract<39:32>(v24046)
  t439 = extract<31:24>(v24046)
  t440 = extract<23:16>(v24046)
  t441 = extract<15:8>(v24046)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1412c7907: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1407d3ceb: mov rbp, rsp
    rbp = v2770;

    // 0x1407d3cee: sub rsp, 0x510
    rsp = 0x7fff001fe920;

    // 0x1407d3cfc: mov r11, qword ptr [r12 + 0xa8]
    r11 = v2315;

    // 0x1407d3d04: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x1407d3d13: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x1407d3d4d: mov r8, rcx
    r8 = v2852;

    // 0x1407d3d50: mov rbx, rcx
    rbx = v2852;

    // 0x1407d3d53: xor r8, rdi
    r8 = v2854;

    // 0x1407d3d5a: mov rcx, r8
    rcx = v2867;

    // 0x1407d3d61: mov r9, r8
    r9 = v2867;

    // 0x1407d3d75: mov r10, r9
    r10 = v2911;

    // 0x1407d3d82: mov r8, rbx
    r8 = v2858;

    // 0x1407d3d85: mov r14, rbx
    r14 = v2858;

    // 0x1407d3d88: xor r8, rdi
    r8 = v2917;

    // 0x1407d3d8f: mov rcx, r8
    rcx = v2930;

    // 0x1407d3d96: mov r9, r8
    r9 = v2930;

    // 0x1407d3daa: mov rbx, r10
    rbx = v2915;

    // 0x1407d3dc4: mov r9, r14
    r9 = v2921;

    // 0x1407d3dce: xor r9, rdi
    r9 = v2988;

    // 0x1407d3dd5: mov rcx, r9
    rcx = v3010;

    // 0x1407d3ddc: mov r10, r9
    r10 = v3010;

    // 0x1407d3e06: or rcx, r8
    rcx = v2981;

    // 0x1407d3e17: mov r9, r14
    r9 = v2921;

    // 0x1407d3e1a: xor r9, r8
    r9 = v3093;

    // 0x1407d3e21: mov rcx, r9
    rcx = v3104;

    // 0x1407d3e28: mov r10, r9
    r10 = v3104;

    // 0x1407d3e5e: imul r8, rax
    r8 = v3161;

    // 0x1407d3e71: mov r14, r15
    r14 = v2818;

    // 0x1407d3e8f: imul rsi, rdi
    rsi = v3239;

    // 0x1407d3eaa: mov r15, r11
    r15 = v2803;

    // 0x1407d3ead: add rsi, qword ptr [r12 + 0x150]
    rsi = t1;

    // 0x1407d3ebc: mov r11, qword ptr [r12 + 0x88]
    r11 = v2058;

    // 0x1407d3ec9: mov r9d, r11d
    r9 = t2;

    // 0x1407d3ecc: and r9d, ebx
    r9 = t3;

    // 0x1407d3ed5: mov esi, r11d
    rsi = t4;

    // 0x1407d3ed8: and esi, r10d
    rsi = t5;

    // 0x1407d3edb: add esi, esi
    rsi = t6;

    // 0x1407d3edd: add r10d, r11d
    r10 = t7;

    // 0x1407d3ee0: and r10d, ebx
    r10 = t8;

    // 0x1407d3ee3: neg esi
    rsi = t9;

    // 0x1407d3ee5: lea r13d, [r11 + rsi]
    r13 = t10;

    // 0x1407d3ee9: add r13d, 0x18fbdc21
    r13 = t11;

    // 0x1407d3ef0: and r13d, ebx
    r13 = t12;

    // 0x1407d3ef3: mov rsi, r11
    rsi = v3302;

    // 0x1407d3ef6: shr rsi, 0x1e
    rsi = t13;

    // 0x1407d3efa: mov edi, esi
    rdi = t14;

    // 0x1407d3efc: and edi, ebx
    rdi = t15;

    // 0x1407d3f03: mov r8, r11
    r8 = v3302;

    // 0x1407d3f0d: shr r8, 0x1d
    r8 = t16;

    // 0x1407d3f11: and r8d, 0xf535242
    r8 = t17;

    // 0x1407d3f1d: seta bl
    rbx = t18;

    // 0x1407d3f23: adc esi, 0x27a9a921
    rsi = t19;

    // 0x1407d3f29: mov r9d, esi
    r9 = t19;

    // 0x1407d3f2c: sub r9d, r8d
    r9 = t20;

    // 0x1407d3f2f: sub r9d, ebx
    r9 = t21;

    // 0x1407d3f32: mov r10d, r9d
    r10 = t21;

    // 0x1407d3f35: shl r9, 0x1e
    r9 = t22;

    // 0x1407d3f39: or r13, r9
    r13 = t23;

    // 0x1407d3f3c: and r10d, eax
    r10 = t24;

    // 0x1407d3f3f: mov r9, r11
    r9 = v3302;

    // 0x1407d3f42: shr r9, 0x3c
    r9 = t25;

    // 0x1407d3f46: shr r11, 0x3b
    r11 = t26;

    // 0x1407d3f4a: and r11b, 7
    r11 = t27;

    // 0x1407d3f4e: and esi, eax
    rsi = t28;

    // 0x1407d3f53: seta r10b
    r10 = t29;

    // 0x1407d3f57: or r8d, ebx
    r8 = t30;

    // 0x1407d3f5a: sete r8b
    r8 = t31;

    // 0x1407d3f5e: and bl, r8b
    rbx = t32;

    // 0x1407d3f61: or bl, r10b
    rbx = t33;

    // 0x1407d3f64: add bl, r11b
    rbx = t34;

    // 0x1407d3f69: adc r9b, 0
    r9 = t35;

    // 0x1407d3f6d: sub r9b, bl
    r9 = t36;

    // 0x1407d3f70: add r9b, 0xb
    r9 = t37;

    // 0x1407d3f74: movzx esi, r9b
    rsi = t38;

    // 0x1407d3f78: shl rsi, 0x3c
    rsi = t39;

    // 0x1407d3f86: and r13, rdi
    r13 = t40;

    // 0x1407d3f89: or r13, rsi
    r13 = t41;

    // 0x1407d3f9d: imul rsi, r13
    rsi = t42;

    // 0x1407d3fa1: add rsi, qword ptr [r12 + 0x158]
    rsi = t43;

    // 0x1407d3fb0: mov rsi, qword ptr [r12]
    rsi = v2710;

    // 0x1407d3fbb: mov rsi, qword ptr [r12 + 8]
    rsi = v2048;

    // 0x1407d3fc7: mov rsi, qword ptr [r12 + 0x30]
    rsi = v2050;

    // 0x1407d3fdf: mov rsi, qword ptr [r12 + 0x50]
    rsi = v2054;

    // 0x1407d3feb: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2390;

    // 0x1407d3ffa: mov rsi, qword ptr [r12 + 0x100]
    rsi = v2055;

    // 0x1407d4009: mov rsi, qword ptr [r12 + 0x170]
    rsi = v2049;

    // 0x1407d4030: mov r8, r14
    r8 = v3206;

    // 0x1407d4043: mov r10, qword ptr [rbp - 0x20]
    r10 = v2831;

    // 0x1407d404b: mov r14, qword ptr [rbp - 0x2e0]
    r14 = v3167;

    // 0x1407d4052: imul rdi, r14
    rdi = v3812;

    // 0x1407d4062: mov r12, qword ptr [rbp - 0x398]
    r12 = v3208;

    // 0x1407d4069: imul rsi, r12
    rsi = v3828;

    // 0x1407d40aa: imul rdi, r14
    rdi = v3911;

    // 0x1407d40c1: imul rsi, r12
    rsi = v3925;

    // 0x1407d40f4: mov rax, r10
    rax = v3810;

    // 0x1407d40fd: imul rax, r14
    rax = v4008;

    // 0x1407d410a: imul rsi, r12
    rsi = v4028;

    // 0x1407d4137: mov r10, rcx
    r10 = v4066;

    // 0x1407d4144: mov r8, r9
    r8 = v3787;

    // 0x1407d4150: mov r14, rsi
    r14 = v4106;

    // 0x1407d4163: mov r9, rcx
    r9 = v4168;

    // 0x1407d4166: mov rdx, r8
    rdx = v4115;

    // 0x1407d4178: mov rcx, r10
    rcx = v4102;

    // 0x1407d41cd: mov rcx, r10
    rcx = v4102;

    // 0x1407d41e6: mov r10, r9
    r10 = v4175;

    // 0x1407d4252: or r10, rdx
    r10 = v4557;

    // 0x1407d425f: mov rdx, qword ptr [rbp - 0x38]
    rdx = v3787;

    // 0x1407d427f: mov r10, r11
    r10 = v4290;

    // 0x1407d4282: mov rsi, qword ptr [rbp - 0x20]
    rsi = v4179;

    // 0x1407d42a4: mov r11, qword ptr [rbp - 0x60]
    r11 = v4215;

    // 0x1407d42be: mov r12, rax
    r12 = v4320;

    // 0x1407d42f0: mov rcx, rax
    rcx = v4808;

    // 0x1407d42fe: mov r14, qword ptr [rbp - 0x40]
    r14 = v4487;

    // 0x1407d4348: mov r10, r12
    r10 = v4732;

    // 0x1407d439b: mov rsi, qword ptr [rbp - 0x1d0]
    rsi = v4627;

    // 0x1407d43ab: mov rcx, qword ptr [rbp - 0x1a0]
    rcx = v4750;

    // 0x1407d43c0: mov r8, qword ptr [rbp - 0x1f0]
    r8 = v4564;

    // 0x1407d43d4: or r8, rsi
    r8 = v5094;

    // 0x1407d43e6: mov rax, qword ptr [rbp - 0x70]
    rax = v4128;

    // 0x1407d43ed: mov rsi, qword ptr [rbp - 0x88]
    rsi = v4102;

    // 0x1407d43f6: mov r9, rax
    r9 = v5146;

    // 0x1407d4418: mov r13, qword ptr [rbp - 0x20]
    r13 = v4179;

    // 0x1407d4425: mov rax, qword ptr [rbp - 0x80]
    rax = v4290;

    // 0x1407d442e: mov r8, rsi
    r8 = v5232;

    // 0x1407d4456: mov r14, rsi
    r14 = v5286;

    // 0x1407d4463: mov r12, qword ptr [rbp - 0x40]
    r12 = v4487;

    // 0x1407d4485: or r15, r8
    r15 = v5354;

    // 0x1407d448b: mov r8, qword ptr [rbp - 0x2c8]
    r8 = v4609;

    // 0x1407d449d: mov rsi, qword ptr [rbp - 0x28]
    rsi = v4879;

    // 0x1407d44da: mov rsi, r13
    rsi = v5205;

    // 0x1407d453b: or r15, rdx
    r15 = v5600;

    // 0x1407d455b: sub r15, qword ptr [rbp - 0x1f0]
    r15 = v5616;

    // 0x1407d456d: mov r13, qword ptr [rbp - 0x68]
    r13 = v3974;

    // 0x1407d457c: mov rax, qword ptr [rbp - 0x38]
    rax = v3787;

    // 0x1407d45ad: mov rdx, r13
    rdx = v5681;

    // 0x1407d45c2: mov r9, rdi
    r9 = v5792;

    // 0x1407d45cc: mov r15, rdx
    r15 = v5767;

    // 0x1407d461e: mov rcx, rax
    rcx = v5939;

    // 0x1407d4628: mov rax, qword ptr [rbp - 0x78]
    rax = v4502;

    // 0x1407d463f: mov rdx, rax
    rdx = v5988;

    // 0x1407d4646: or r8, rdx
    r8 = v6009;

    // 0x1407d464d: mov rax, r13
    rax = v5681;

    // 0x1407d465b: mov r11, qword ptr [rbp - 0x18]
    r11 = v4591;

    // 0x1407d4662: mov r13, r11
    r13 = v6054;

    // 0x1407d466c: mov rax, r14
    rax = v5845;

    // 0x1407d46d9: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v5939;

    // 0x1407d4723: mov rcx, qword ptr [rbp - 0x2d0]
    rcx = v5041;

    // 0x1407d472d: mov rdi, qword ptr [rbp - 0x150]
    rdi = v6151;

    // 0x1407d475d: or r8, rdx
    r8 = v6375;

    // 0x1407d4763: mov r13, r8
    r13 = v6391;

    // 0x1407d476d: sub r13, qword ptr [rbp - 0x1f0]
    r13 = v6405;

    // 0x1407d4777: mov rdx, qword ptr [rbp - 0x68]
    rdx = v3974;

    // 0x1407d477b: mov r11, qword ptr [rbp - 0x30]
    r11 = v5146;

    // 0x1407d479a: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v5813;

    // 0x1407d47d2: or r11, r12
    r11 = v6558;

    // 0x1407d47d8: mov rsi, qword ptr [rbp - 0x130]
    rsi = v6034;

    // 0x1407d47fa: mov r9, rbx
    r9 = v6530;

    // 0x1407d4836: or r11, rdx
    r11 = v6702;

    // 0x1407d4854: mov rcx, r11
    rcx = v6716;

    // 0x1407d4857: sub rcx, r8
    rcx = v6761;

    // 0x1407d4865: add r13, rcx
    r13 = v6771;

    // 0x1407d4868: sub r13, qword ptr [rbp - 0x310]
    r13 = v6786;

    // 0x1407d4876: mov r15, qword ptr [rbp - 0xe0]
    r15 = v3868;

    // 0x1407d4894: mov rax, qword ptr [rbp - 0x38]
    rax = v3787;

    // 0x1407d489a: mov r8, rcx
    r8 = v6837;

    // 0x1407d48b9: mov rsi, r15
    rsi = v6813;

    // 0x1407d4903: mov rcx, qword ptr [rbp - 0x78]
    rcx = v4502;

    // 0x1407d491c: mov rax, rcx
    rax = v7057;

    // 0x1407d4923: or r9, rax
    r9 = v7078;

    // 0x1407d4933: mov rax, rsi
    rax = v6896;

    // 0x1407d493d: mov rdx, r11
    rdx = v6931;

    // 0x1407d49b2: mov rcx, qword ptr [rbp - 0x3b0]
    rcx = v4832;

    // 0x1407d49e2: mov rax, qword ptr [rbp - 0x2d0]
    rax = v5041;

    // 0x1407d49f9: mov r8, r15
    r8 = v7103;

    // 0x1407d4a2d: or r9, rcx
    r9 = v7458;

    // 0x1407d4a3b: sub r9, qword ptr [rbp - 0x3a8]
    r9 = v7474;

    // 0x1407d4a4d: mov rax, qword ptr [rbp - 0xe0]
    rax = v3868;

    // 0x1407d4a54: mov r9, qword ptr [rbp - 0x30]
    r9 = v5146;

    // 0x1407d4a78: mov rdx, qword ptr [rbp - 0x178]
    rdx = v5478;

    // 0x1407d4a82: mov rax, qword ptr [rbp - 0x80]
    rax = v4290;

    // 0x1407d4a8b: mov r11, qword ptr [rbp - 0x260]
    r11 = v6997;

    // 0x1407d4a9b: or r9, rdx
    r9 = v7611;

    // 0x1407d4ac4: mov rcx, qword ptr [rbp - 0x108]
    rcx = v5286;

    // 0x1407d4ad4: mov rdx, qword ptr [rbp - 0x18]
    rdx = v4591;

    // 0x1407d4afe: or r9, rcx
    r9 = v7745;

    // 0x1407d4b0d: mov rdi, qword ptr [rbp - 0x28]
    rdi = v4879;

    // 0x1407d4b23: mov rcx, qword ptr [rbp - 0x130]
    rcx = v6034;

    // 0x1407d4b4d: mov rbx, qword ptr [rbp - 0x20]
    rbx = v4179;

    // 0x1407d4b54: mov rdi, rsi
    rdi = v7683;

    // 0x1407d4b5e: mov r10, qword ptr [rbp - 0x1e8]
    r10 = v6896;

    // 0x1407d4b65: mov r15, qword ptr [rbp - 0x278]
    r15 = v7013;

    // 0x1407d4b75: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v5813;

    // 0x1407d4b88: mov rax, qword ptr [rbp - 0x158]
    rax = v5845;

    // 0x1407d4b93: mov rcx, qword ptr [rbp - 0x288]
    rcx = v6931;

    // 0x1407d4b9d: mov r12, r11
    r12 = v7599;

    // 0x1407d4ba3: mov r11, rcx
    r11 = v7978;

    // 0x1407d4ba6: mov r9, qword ptr [rbp - 0x40]
    r9 = v4487;

    // 0x1407d4bae: mov r8, qword ptr [rbp - 0x280]
    r8 = v6965;

    // 0x1407d4bd6: mov r9, qword ptr [rbp - 0xa8]
    r9 = v5939;

    // 0x1407d4bdd: mov rsi, qword ptr [rbp - 0x298]
    rsi = v6530;

    // 0x1407d4c09: mov rdi, qword ptr [rbp - 0x70]
    rdi = v4128;

    // 0x1407d4c10: mov rax, qword ptr [rbp - 0xe0]
    rax = v3868;

    // 0x1407d4c1b: mov rdx, qword ptr [rbp - 0x38]
    rdx = v3787;

    // 0x1407d4c36: mov r9, qword ptr [rbp - 0x68]
    r9 = v3974;

    // 0x1407d4c4a: mov rbx, qword ptr [rbp - 0x118]
    rbx = v5722;

    // 0x1407d4c5d: mov rax, qword ptr [rbp - 0xc0]
    rax = v6837;

    // 0x1407d4c6c: mov r9, rax
    r9 = v8241;

    // 0x1407d4c76: mov rax, qword ptr [rbp - 0x130]
    rax = v6034;

    // 0x1407d4c7f: mov rdi, qword ptr [rbp - 0x1e0]
    rdi = v7103;

    // 0x1407d4c89: mov r8, qword ptr [rbp - 0x150]
    r8 = v6151;

    // 0x1407d4cab: mov rax, qword ptr [rbp - 0x28]
    rax = v7799;

    // 0x1407d4d17: mov rax, qword ptr [rbp - 0x30]
    rax = v7761;

    // 0x1407d4d1b: sub rax, qword ptr [rbp - 0x390]
    rax = v8499;

    // 0x1407d4d2d: mov rdi, qword ptr [rbp - 0x148]
    rdi = v7499;

    // 0x1407d4d34: add rdi, rax
    rdi = v8509;

    // 0x1407d4d37: sub rdi, qword ptr [rbp - 0x3a0]
    rdi = v8526;

    // 0x1407d4d4a: mov rdi, qword ptr [rbp - 0x2a8]
    rdi = v6734;

    // 0x1407d4d66: mov rax, qword ptr [rbp - 0x110]
    rax = v5905;

    // 0x1407d4d70: mov r14, qword ptr [rbp - 0x90]
    r14 = v5862;

    // 0x1407d4d8b: mov rsi, rdi
    rsi = v8563;

    // 0x1407d4d8e: mov rdi, r9
    rdi = v8249;

    // 0x1407d4dee: mov r11, qword ptr [rbp - 0xa8]
    r11 = v5939;

    // 0x1407d4df5: mov r15, qword ptr [rbp - 0x40]
    r15 = v4487;

    // 0x1407d4dfc: mov r15, qword ptr [rbp - 0x2b8]
    r15 = v6496;

    // 0x1407d4e4b: mov rax, rsi
    rax = v8642;

    // 0x1407d4e65: or rdi, r8
    rdi = v8948;

    // 0x1407d4e7d: or rdi, rcx
    rdi = v8964;

    // 0x1407d4e8a: mov rbx, rdi
    rbx = v8980;

    // 0x1407d4e8d: xor rbx, r11
    rbx = v8987;

    // 0x1407d4e94: mov rcx, rbx
    rcx = v8998;

    // 0x1407d4e9b: mov r8, rbx
    r8 = v8998;

    // 0x1407d4eaf: mov r15, rdi
    r15 = v8980;

    // 0x1407d4eb2: xor r15, r14
    r15 = v9027;

    // 0x1407d4eb9: mov rcx, r15
    rcx = v9038;

    // 0x1407d4ec0: mov r12, r15
    r12 = v9038;

    // 0x1407d4ef2: mov r14, rdi
    r14 = v8980;

    // 0x1407d4ef5: xor r14, r11
    r14 = v9105;

    // 0x1407d4efc: mov rcx, r14
    rcx = v9116;

    // 0x1407d4f03: mov r15, r14
    r15 = v9116;

    // 0x1407d4f24: or r11, rbx
    r11 = v9098;

    // 0x1407d4f31: xor rdi, rbx
    rdi = v9179;

    // 0x1407d4f38: mov rcx, rdi
    rcx = v9188;

    // 0x1407d4f3f: mov r14, rdi
    r14 = v9188;

    // 0x1407d4f6f: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v8217;

    // 0x1407d4f94: or rcx, r11
    rcx = v9172;

    // 0x1407d4fbc: mov r11, rdi
    r11 = v9387;

    // 0x1407d4fc6: mov rcx, qword ptr [rbp - 0x2c8]
    rcx = v4609;

    // 0x1407d4fdd: mov r8, qword ptr [rbp - 0x1a0]
    r8 = v4750;

    // 0x1407d4ffd: mov rax, qword ptr [rbp - 0x28]
    rax = v7799;

    // 0x1407d5006: mov rcx, rax
    rcx = v9472;

    // 0x1407d5009: mov r14, qword ptr [rbp - 0x1c0]
    r14 = v5019;

    // 0x1407d501b: mov rcx, r8
    rcx = v9427;

    // 0x1407d501e: mov r8, qword ptr [rbp - 0x1a8]
    r8 = v4808;

    // 0x1407d5036: mov rcx, qword ptr [rbp - 0x60]
    rcx = v4215;

    // 0x1407d5053: mov r12, qword ptr [rbp - 0x40]
    r12 = v4487;

    // 0x1407d5062: mov rcx, qword ptr [rbp - 0x1f8]
    rcx = v5305;

    // 0x1407d506e: mov r8, qword ptr [rbp - 0x1d8]
    r8 = v4732;

    // 0x1407d5075: mov rsi, qword ptr [rbp - 0x1b8]
    rsi = v4449;

    // 0x1407d507f: mov r15, qword ptr [rbp - 0x218]
    r15 = v4390;

    // 0x1407d5097: mov r13, qword ptr [rbp - 0x88]
    r13 = v4102;

    // 0x1407d50b4: mov rcx, qword ptr [rbp - 0x70]
    rcx = v4128;

    // 0x1407d50bc: mov rbx, qword ptr [rbp - 0xd8]
    rbx = v4137;

    // 0x1407d50c8: mov rcx, qword ptr [rbp - 0x1b0]
    rcx = v5634;

    // 0x1407d5110: mov r14, r15
    r14 = v9613;

    // 0x1407d5116: mov rax, r12
    rax = v9807;

    // 0x1407d514c: mov r15, qword ptr [rbp - 0x78]
    r15 = v9367;

    // 0x1407d515a: mov rax, qword ptr [rbp - 0x60]
    rax = v4215;

    // 0x1407d516a: mov rdx, qword ptr [rbp - 0x1d8]
    rdx = v4732;

    // 0x1407d51c4: mov r13, qword ptr [rbp - 0x118]
    r13 = v5722;

    // 0x1407d525c: mov rcx, qword ptr [rbp - 0x1b0]
    rcx = v5634;

    // 0x1407d5288: or rax, r8
    rax = v10327;

    // 0x1407d529f: or rax, rcx
    rax = v10343;

    // 0x1407d52ac: mov r9, rax
    r9 = v10359;

    // 0x1407d52af: xor r9, r8
    r9 = v10366;

    // 0x1407d52b6: mov rcx, r9
    rcx = v10377;

    // 0x1407d52bd: mov rdi, r9
    rdi = v10377;

    // 0x1407d52db: mov r9, rax
    r9 = v10359;

    // 0x1407d52de: xor r9, r8
    r9 = v10424;

    // 0x1407d52e5: mov rcx, r9
    rcx = v10435;

    // 0x1407d52ec: mov r10, r9
    r10 = v10435;

    // 0x1407d52f3: shr r10, cl
    r10 = v10450;

    // 0x1407d5317: mov r10, rax
    r10 = v10359;

    // 0x1407d531a: xor r10, r9
    r10 = v10491;

    // 0x1407d5321: mov rcx, r10
    rcx = v10502;

    // 0x1407d5328: mov r11, r10
    r11 = v10502;

    // 0x1407d5353: xor rax, r10
    rax = v10558;

    // 0x1407d535a: mov rcx, rax
    rcx = v10567;

    // 0x1407d5361: mov r11, rax
    r11 = v10567;

    // 0x1407d536b: or r9, r8
    r9 = v10484;

    // 0x1407d539e: or rax, r9
    rax = v10596;

    // 0x1407d53cb: mov rax, qword ptr [rbp - 0x310]
    rax = v5666;

    // 0x1407d53d2: mov rcx, qword ptr [rbp - 0x1f0]
    rcx = v5112;

    // 0x1407d53d9: add rax, rcx
    rax = v10745;

    // 0x1407d53dc: add rax, rdi
    rax = v10728;

    // 0x1407d53e9: mov r8, rax
    r8 = v10755;

    // 0x1407d53ec: mov r9, rax
    r9 = v10755;

    // 0x1407d53ef: xor r8, rdi
    r8 = v10763;

    // 0x1407d53f6: mov rcx, r8
    rcx = v10776;

    // 0x1407d53fd: mov rax, r8
    rax = v10776;

    // 0x1407d5418: mov r8, r9
    r8 = v10767;

    // 0x1407d541b: mov r11, r9
    r11 = v10767;

    // 0x1407d541e: xor r8, rdi
    r8 = v10816;

    // 0x1407d5425: mov rcx, r8
    rcx = v10829;

    // 0x1407d542c: mov r9, r8
    r9 = v10829;

    // 0x1407d5457: mov r10, r11
    r10 = v10820;

    // 0x1407d5461: xor r10, r9
    r10 = v10885;

    // 0x1407d5468: mov rcx, r10
    rcx = v10907;

    // 0x1407d546f: mov r8, r10
    r8 = v10907;

    // 0x1407d548d: mov r10, r11
    r10 = v10820;

    // 0x1407d5490: xor r10, r9
    r10 = v10954;

    // 0x1407d5497: mov rcx, r10
    rcx = v10965;

    // 0x1407d549e: mov r11, r10
    r11 = v10965;

    // 0x1407d5504: mov r8, qword ptr [rbp - 0x40]
    r8 = v9807;

    // 0x1407d5512: mov r9, r8
    r9 = v11114;

    // 0x1407d558a: mov r14, qword ptr [rbp - 0x30]
    r14 = v7761;

    // 0x1407d558e: mov r8, r14
    r8 = v11305;

    // 0x1407d5591: xor r8, rsi
    r8 = v11303;

    // 0x1407d5598: mov rcx, r8
    rcx = v11316;

    // 0x1407d559f: mov rax, r8
    rax = v11316;

    // 0x1407d55b3: mov r10, r14
    r10 = v11305;

    // 0x1407d55b6: xor r10, r9
    r10 = v11345;

    // 0x1407d55bd: mov rcx, r10
    rcx = v11356;

    // 0x1407d55c4: mov r11, r10
    r11 = v11356;

    // 0x1407d55ec: mov r10, rcx
    r10 = v11416;

    // 0x1407d5600: mov r8, r14
    r8 = v11305;

    // 0x1407d5603: xor r8, rsi
    r8 = v11436;

    // 0x1407d560a: mov rcx, r8
    rcx = v11447;

    // 0x1407d5611: mov r9, r8
    r9 = v11447;

    // 0x1407d5650: mov rdi, rdx
    rdi = v11542;

    // 0x1407d5653: mov r9, rdx
    r9 = v11542;

    // 0x1407d565d: imul rdi, rcx
    rdi = v11544;

    // 0x1407d566a: mov rcx, rsi
    rcx = v11496;

    // 0x1407d566d: or rcx, r10
    rcx = v11423;

    // 0x1407d567d: mov rdi, r14
    rdi = v11305;

    // 0x1407d5680: xor rdi, rsi
    rdi = v11594;

    // 0x1407d5687: mov rcx, rdi
    rcx = v11605;

    // 0x1407d568e: mov r8, rdi
    r8 = v11605;

    // 0x1407d56bb: mov r10, rcx
    r10 = v11679;

    // 0x1407d56c8: mov rdi, r14
    rdi = v11305;

    // 0x1407d56cb: xor rdi, rsi
    rdi = v11683;

    // 0x1407d56d2: mov rcx, rdi
    rcx = v11694;

    // 0x1407d56d9: mov r8, rdi
    r8 = v11694;

    // 0x1407d570d: imul rax, r9
    rax = v11774;

    // 0x1407d5728: imul rcx, r10
    rcx = v11807;

    // 0x1407d5751: mov rdx, r14
    rdx = v11305;

    // 0x1407d5754: xor rdx, rax
    rdx = v11859;

    // 0x1407d575b: mov rcx, rdx
    rcx = v11870;

    // 0x1407d5762: mov rsi, rdx
    rsi = v11870;

    // 0x1407d577d: mov rdx, r14
    rdx = v11305;

    // 0x1407d5780: xor rdx, rax
    rdx = v11910;

    // 0x1407d5787: mov rcx, rdx
    rcx = v11921;

    // 0x1407d578e: mov rdi, rdx
    rdi = v11921;

    // 0x1407d57cd: mov rsi, qword ptr [rbp - 0x88]
    rsi = v4102;

    // 0x1407d57d6: mov r11, qword ptr [rbp - 0xe8]
    r11 = v4081;

    // 0x1407d57e0: mov r9, rcx
    r9 = v12013;

    // 0x1407d57ed: mov rcx, qword ptr [rbp - 0x38]
    rcx = v3787;

    // 0x1407d5803: mov r8, rdi
    r8 = v11990;

    // 0x1407d5853: mov rcx, rsi
    rcx = v12011;

    // 0x1407d585a: mov rax, rdi
    rax = v11990;

    // 0x1407d5873: mov r10, rsi
    r10 = v12236;

    // 0x1407d58ce: mov rdx, rax
    rdx = v12399;

    // 0x1407d58e9: mov rax, qword ptr [rbp - 0x100]
    rax = v4235;

    // 0x1407d58f0: mov r15, qword ptr [rbp - 0x128]
    r15 = v12122;

    // 0x1407d590f: or r11, rax
    r11 = v12509;

    // 0x1407d5923: mov rsi, qword ptr [rbp - 0x110]
    rsi = v11990;

    // 0x1407d5948: mov rax, qword ptr [rbp - 0x20]
    rax = v4179;

    // 0x1407d594c: mov r12, qword ptr [rbp - 0xd8]
    r12 = v12084;

    // 0x1407d5957: mov r11, rbx
    r11 = v12193;

    // 0x1407d5990: mov rsi, qword ptr [rbp - 0x60]
    rsi = v4215;

    // 0x1407d5998: mov rax, qword ptr [rbp - 0x1d8]
    rax = v12236;

    // 0x1407d5a44: mov r12, rdx
    r12 = v12605;

    // 0x1407d5a4b: mov r14, qword ptr [rbp - 0x98]
    r14 = v12399;

    // 0x1407d5a6d: mov r9, qword ptr [rbp - 0x118]
    r9 = v12142;

    // 0x1407d5a93: mov rax, qword ptr [rbp - 0x288]
    rax = v12293;

    // 0x1407d5ac3: mov r11, qword ptr [rbp - 0x78]
    r11 = v12583;

    // 0x1407d5ad0: mov rax, qword ptr [rbp - 0x1d0]
    rax = v4627;

    // 0x1407d5aea: mov rcx, qword ptr [rbp - 0x1c0]
    rcx = v12727;

    // 0x1407d5aff: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v12516;

    // 0x1407d5b13: or rcx, rsi
    rcx = v13158;

    // 0x1407d5b3d: mov rdx, qword ptr [rbp - 0x1d8]
    rdx = v12236;

    // 0x1407d5b56: mov rsi, qword ptr [rbp - 0x88]
    rsi = v4102;

    // 0x1407d5b5d: mov r8, qword ptr [rbp - 0x38]
    r8 = v3787;

    // 0x1407d5b64: mov rdx, qword ptr [rbp - 0x10]
    rdx = v12047;

    // 0x1407d5b87: mov rsi, qword ptr [rbp - 0x110]
    rsi = v11990;

    // 0x1407d5bbc: or r9, rdi
    r9 = v13419;

    // 0x1407d5bc6: mov rdx, qword ptr [rbp - 0x1c0]
    rdx = v12727;

    // 0x1407d5bda: mov rdi, qword ptr [rbp - 0x300]
    rdi = v5377;

    // 0x1407d5bee: mov rdx, rdi
    rdx = v13484;

    // 0x1407d5bf1: mov rdi, qword ptr [rbp - 0x2b0]
    rdi = v12753;

    // 0x1407d5c17: mov r13, qword ptr [rbp - 0xd8]
    r13 = v12084;

    // 0x1407d5c7f: or r9, r8
    r9 = v13676;

    // 0x1407d5c99: sub r9, qword ptr [rbp - 0xe8]
    r9 = v13692;

    // 0x1407d5cab: mov r11, rsi
    r11 = v13332;

    // 0x1407d5cb1: mov rsi, qword ptr [rbp - 0x68]
    rsi = v3974;

    // 0x1407d5cbf: mov r8, rcx
    r8 = v13763;

    // 0x1407d5cd2: mov r15, rax
    r15 = v13799;

    // 0x1407d5cd8: mov r9, r13
    r9 = v13543;

    // 0x1407d5cdb: mov r10, qword ptr [rbp - 0xa0]
    r10 = v5813;

    // 0x1407d5ce5: mov r13, rax
    r13 = v13814;

    // 0x1407d5cfd: mov rax, r8
    rax = v13780;

    // 0x1407d5d3a: mov rcx, qword ptr [rbp - 0x2f8]
    rcx = v5792;

    // 0x1407d5d5b: mov rax, rcx
    rax = v14015;

    // 0x1407d5d62: or r15, rax
    r15 = v14036;

    // 0x1407d5d78: mov rcx, qword ptr [rbp - 0x40]
    rcx = v12552;

    // 0x1407d5d87: mov rax, r9
    rax = v13810;

    // 0x1407d5dbe: mov r14, r13
    r14 = v13821;

    // 0x1407d5e4d: mov rcx, qword ptr [rbp - 0x150]
    rcx = v12944;

    // 0x1407d5e75: mov r10, qword ptr [rbp - 0x220]
    r10 = v6054;

    // 0x1407d5ea0: mov r11, qword ptr [rbp - 0x60]
    r11 = v13019;

    // 0x1407d5ebc: mov r15, qword ptr [rbp - 0x138]
    r15 = v14043;

    // 0x1407d5ec6: or r15, rax
    r15 = v14483;

    // 0x1407d5ec9: mov rsi, qword ptr [rbp - 0x68]
    rsi = v3974;

    // 0x1407d5ee3: mov rax, qword ptr [rbp - 0x98]
    rax = v12399;

    // 0x1407d5efb: mov rdx, r15
    rdx = v14501;

    // 0x1407d5f05: sub rdx, qword ptr [rbp - 0xe8]
    rdx = v14581;

    // 0x1407d5f10: mov rax, qword ptr [rbp - 0x10]
    rax = v12047;

    // 0x1407d5f33: mov r9, rax
    r9 = v14636;

    // 0x1407d5f3c: mov r14, rsi
    r14 = v14660;

    // 0x1407d5f5a: or r9, rax
    r9 = v14703;

    // 0x1407d5f60: mov rax, qword ptr [rbp - 0x180]
    rax = v14165;

    // 0x1407d5f8e: mov rax, qword ptr [rbp - 0x2a0]
    rax = v6581;

    // 0x1407d5f95: mov rcx, qword ptr [rbp - 0x78]
    rcx = v12583;

    // 0x1407d5fc8: or r9, rax
    r9 = v14845;

    // 0x1407d6005: mov rax, r9
    rax = v14861;

    // 0x1407d6008: sub rax, r15
    rax = v14925;

    // 0x1407d6016: add rdx, rax
    rdx = v14935;

    // 0x1407d6019: sub rdx, qword ptr [rbp - 0x278]
    rdx = v14950;

    // 0x1407d6027: mov rsi, qword ptr [rbp - 0x110]
    rsi = v11990;

    // 0x1407d6031: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v3868;

    // 0x1407d6047: mov r9, rdx
    r9 = v14981;

    // 0x1407d604c: mov r12, rsi
    r12 = v14977;

    // 0x1407d6054: mov r15, rdi
    r15 = v14890;

    // 0x1407d6080: mov rsi, rdx
    rsi = v15065;

    // 0x1407d608a: mov rdx, qword ptr [rbp - 0x188]
    rdx = v12366;

    // 0x1407d60fe: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v12084;

    // 0x1407d6107: mov rdx, qword ptr [rbp - 0x1e8]
    rdx = v6896;

    // 0x1407d61c2: mov rax, qword ptr [rbp - 0xa0]
    rax = v15153;

    // 0x1407d6211: mov rax, qword ptr [rbp - 0x30]
    rax = v15102;

    // 0x1407d626f: mov r10, qword ptr [rbp - 0x38]
    r10 = v15233;

    // 0x1407d62e6: mov rax, r12
    rax = v15946;

    // 0x1407d62ed: or r10, rax
    r10 = v15967;

    // 0x1407d6304: mov rdx, qword ptr [rbp - 0x40]
    rdx = v12552;

    // 0x1407d630a: mov rax, qword ptr [rbp - 0x1e0]
    rax = v7103;

    // 0x1407d6327: mov rdx, qword ptr [rbp - 0x1e8]
    rdx = v6896;

    // 0x1407d632e: mov rax, qword ptr [rbp - 0xd8]
    rax = v12084;

    // 0x1407d636a: mov rdx, qword ptr [rbp - 0x368]
    rdx = v15257;

    // 0x1407d6375: mov rbx, qword ptr [rbp - 0x230]
    rbx = v15374;

    // 0x1407d63a9: mov rdx, qword ptr [rbp - 0x370]
    rdx = v15440;

    // 0x1407d63cb: mov rax, qword ptr [rbp - 0xb0]
    rax = v15401;

    // 0x1407d63d2: mov rdx, qword ptr [rbp - 0x220]
    rdx = v15493;

    // 0x1407d63e1: mov r14, qword ptr [rbp - 0x1f8]
    r14 = v15582;

    // 0x1407d63e8: mov rax, qword ptr [rbp - 0xa0]
    rax = v15529;

    // 0x1407d63f4: mov rdx, qword ptr [rbp - 0x90]
    rdx = v15616;

    // 0x1407d63fb: mov rsi, qword ptr [rbp - 0x30]
    rsi = v15644;

    // 0x1407d6418: mov r12, qword ptr [rbp - 0x228]
    r12 = v15818;

    // 0x1407d641f: mov rdx, qword ptr [rbp - 0x238]
    rdx = v15866;

    // 0x1407d6483: mov rax, qword ptr [rbp - 0x258]
    rax = v14890;

    // 0x1407d64b9: mov rax, qword ptr [rbp - 0x220]
    rax = v15493;

    // 0x1407d650c: mov r15, qword ptr [rbp - 0x210]
    r15 = v15729;

    // 0x1407d652e: mov rbx, qword ptr [rbp - 0x18]
    rbx = v4591;

    // 0x1407d6555: mov r8, qword ptr [rbp - 0xb0]
    r8 = v15401;

    // 0x1407d655c: mov r12, qword ptr [rbp - 0xa0]
    r12 = v15529;

    // 0x1407d6566: mov rax, qword ptr [rbp - 0x30]
    rax = v15644;

    // 0x1407d657b: mov rax, qword ptr [rbp - 0x208]
    rax = v15907;

    // 0x1407d65a1: mov r9, r15
    r9 = v16670;

    // 0x1407d65ad: mov rbx, rax
    rbx = v16816;

    // 0x1407d65e5: mov rdx, qword ptr [rbp - 0x38]
    rdx = v15974;

    // 0x1407d65ec: or rdx, rax
    rdx = v16960;

    // 0x1407d65ef: mov r11, rdx
    r11 = v16978;

    // 0x1407d65f6: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v14935;

    // 0x1407d65fd: add rdx, qword ptr [rbp - 0x138]
    rdx = v14501;

    // 0x1407d660b: mov r15, qword ptr [rbp - 0xc0]
    r15 = v15329;

    // 0x1407d661f: mov rax, qword ptr [rbp - 0x90]
    rax = v15616;

    // 0x1407d6631: mov rax, qword ptr [rbp - 0x1f8]
    rax = v15582;

    // 0x1407d6638: mov rsi, qword ptr [rbp - 0x30]
    rsi = v15644;

    // 0x1407d6644: sub r11, rdx
    r11 = v16985;

    // 0x1407d667c: mov rax, qword ptr [rbp - 0x238]
    rax = v15866;

    // 0x1407d6693: or r15, rcx
    r15 = v17210;

    // 0x1407d66c2: mov rdx, qword ptr [rbp - 0x2a0]
    rdx = v6581;

    // 0x1407d66d2: mov rax, qword ptr [rbp - 0x78]
    rax = v12583;

    // 0x1407d66d8: mov r10, qword ptr [rbp - 0x360]
    r10 = v16016;

    // 0x1407d6702: mov r14, qword ptr [rbp - 0x60]
    r14 = v13019;

    // 0x1407d6706: mov r13, qword ptr [rbp - 0x358]
    r13 = v16214;

    // 0x1407d6714: mov rdi, r14
    rdi = v17402;

    // 0x1407d671b: mov r14, qword ptr [rbp - 0xc8]
    r14 = v7843;

    // 0x1407d6785: mov r12, r15
    r12 = v17217;

    // 0x1407d6795: or r12, rax
    r12 = v17570;

    // 0x1407d67a2: mov rax, qword ptr [rbp - 0x400]
    rax = v8021;

    // 0x1407d67a9: mov rcx, qword ptr [rbp - 0x118]
    rcx = v12142;

    // 0x1407d67b3: mov rcx, qword ptr [rbp - 0x1b8]
    rcx = v12193;

    // 0x1407d67ca: mov rcx, qword ptr [rbp - 0x190]
    rcx = v13849;

    // 0x1407d67d1: mov rdx, qword ptr [rbp - 0x198]
    rdx = v13821;

    // 0x1407d67da: mov r14, qword ptr [rbp - 0x1a0]
    r14 = v13947;

    // 0x1407d67ec: mov r15, qword ptr [rbp - 0x388]
    r15 = v13904;

    // 0x1407d67fc: mov r13, qword ptr [rbp - 0x98]
    r13 = v12399;

    // 0x1407d680b: mov rax, qword ptr [rbp - 0x3f8]
    rax = v8178;

    // 0x1407d6812: mov rcx, qword ptr [rbp - 0x10]
    rcx = v12047;

    // 0x1407d6819: mov rax, qword ptr [rbp - 0x120]
    rax = v13780;

    // 0x1407d6824: mov rdx, qword ptr [rbp - 0x378]
    rdx = v14898;

    // 0x1407d6843: mov rsi, r12
    rsi = v17588;

    // 0x1407d6846: sub rsi, qword ptr [rbp - 0x38]
    rsi = v17759;

    // 0x1407d684a: mov r12, qword ptr [rbp - 0x250]
    r12 = v17265;

    // 0x1407d68bf: mov r11, r15
    r11 = v17685;

    // 0x1407d68e5: mov rax, qword ptr [rbp - 0x40]
    rax = v12552;

    // 0x1407d6911: mov r15, r12
    r15 = v17769;

    // 0x1407d6927: mov rdx, qword ptr [rbp - 0x420]
    rdx = v7943;

    // 0x1407d6931: mov rax, qword ptr [rbp - 0x368]
    rax = v15257;

    // 0x1407d6940: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v12084;

    // 0x1407d6955: mov r10, qword ptr [rbp - 0x3c0]
    r10 = v15319;

    // 0x1407d6968: mov r12, qword ptr [rbp - 0x230]
    r12 = v15374;

    // 0x1407d6979: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v15401;

    // 0x1407d6982: mov r11, qword ptr [rbp - 0x370]
    r11 = v15440;

    // 0x1407d698f: mov r14, qword ptr [rbp - 0x220]
    r14 = v15493;

    // 0x1407d699f: mov r8, qword ptr [rbp - 0x1f8]
    r8 = v15582;

    // 0x1407d69af: mov rdx, rdi
    rdx = v18138;

    // 0x1407d69bc: mov rsi, qword ptr [rbp - 0x30]
    rsi = v15644;

    // 0x1407d69c7: mov rdx, r8
    rdx = v18264;

    // 0x1407d69dc: mov rax, qword ptr [rbp - 0x210]
    rax = v15729;

    // 0x1407d69f1: mov rsi, qword ptr [rbp - 0x228]
    rsi = v15818;

    // 0x1407d69fa: mov rdi, qword ptr [rbp - 0x238]
    rdi = v15866;

    // 0x1407d6a05: mov rdi, qword ptr [rbp - 0x208]
    rdi = v15907;

    // 0x1407d6a12: mov rdx, qword ptr [rbp - 0x1e8]
    rdx = v6896;

    // 0x1407d6a33: mov rdx, qword ptr [rbp - 0x68]
    rdx = v14510;

    // 0x1407d6a37: mov rdi, qword ptr [rbp - 0xe0]
    rdi = v3868;

    // 0x1407d6a4d: mov r10, qword ptr [rbp - 0x110]
    r10 = v11990;

    // 0x1407d6a63: mov r11, qword ptr [rbp - 0x3e0]
    r11 = v15119;

    // 0x1407d6a73: mov rax, rdx
    rax = v18566;

    // 0x1407d6a76: mov rdx, qword ptr [rbp - 0x3d8]
    rdx = v15186;

    // 0x1407d6a86: mov r8, rdx
    r8 = v18594;

    // 0x1407d6a90: mov r14, rax
    r14 = v18574;

    // 0x1407d6ab5: mov r13, r15
    r13 = v18078;

    // 0x1407d6b1f: or r14, rdi
    r14 = v18821;

    // 0x1407d6b37: or r14, rax
    r14 = v18837;

    // 0x1407d6b44: mov r15, r14
    r15 = v18853;

    // 0x1407d6b47: xor r15, rax
    r15 = v18860;

    // 0x1407d6b4e: mov rcx, r15
    rcx = v18871;

    // 0x1407d6b55: mov r9, r15
    r9 = v18871;

    // 0x1407d6b69: mov rsi, r14
    rsi = v18853;

    // 0x1407d6b6c: xor rsi, rax
    rsi = v18900;

    // 0x1407d6b73: mov rcx, rsi
    rcx = v18911;

    // 0x1407d6b7a: mov r10, rsi
    r10 = v18911;

    // 0x1407d6b8e: mov r8, r14
    r8 = v18853;

    // 0x1407d6b91: xor r8, rax
    r8 = v18940;

    // 0x1407d6b98: mov rcx, r8
    rcx = v18951;

    // 0x1407d6b9f: mov rax, r8
    rax = v18951;

    // 0x1407d6bb2: mov r11, qword ptr [rbp - 0x378]
    r11 = v14898;

    // 0x1407d6bd2: mov rcx, r13
    rcx = v18661;

    // 0x1407d6c0a: xor r14, r11
    r14 = v19105;

    // 0x1407d6c11: mov rcx, r14
    rcx = v19114;

    // 0x1407d6c18: mov r13, r14
    r13 = v19114;

    // 0x1407d6c75: or rsi, rcx
    rsi = v19178;

    // 0x1407d6c8f: or rax, rsi
    rax = v19214;

    // 0x1407d6cd2: mov r11, qword ptr [rbp - 0x78]
    r11 = v17365;

    // 0x1407d6ce1: mov rsi, qword ptr [rbp - 0x280]
    rsi = v12914;

    // 0x1407d6cef: mov rax, qword ptr [rbp - 0x418]
    rax = v9550;

    // 0x1407d6cf6: mov rdx, qword ptr [rbp - 0x118]
    rdx = v12142;

    // 0x1407d6d16: mov r10, qword ptr [rbp - 0x288]
    r10 = v12293;

    // 0x1407d6d26: mov rdx, qword ptr [rbp - 0x98]
    rdx = v12399;

    // 0x1407d6d30: mov rdi, qword ptr [rbp - 0x1d8]
    rdi = v12236;

    // 0x1407d6d3f: mov r14, qword ptr [rbp - 0x290]
    r14 = v12347;

    // 0x1407d6d4d: mov rax, qword ptr [rbp - 0x408]
    rax = v9645;

    // 0x1407d6d54: mov rdx, qword ptr [rbp - 0x10]
    rdx = v12047;

    // 0x1407d6d5c: mov rax, qword ptr [rbp - 0xb8]
    rax = v12013;

    // 0x1407d6d68: mov r13, qword ptr [rbp - 0x268]
    r13 = v13710;

    // 0x1407d6de0: mov rdx, r14
    rdx = v19451;

    // 0x1407d6de9: mov rcx, r10
    rcx = v19417;

    // 0x1407d6df9: mov rax, qword ptr [rbp - 0x88]
    rax = v13292;

    // 0x1407d6e28: mov r15, qword ptr [rbp - 0x20]
    r15 = v19305;

    // 0x1407d6e37: mov rax, qword ptr [rbp - 0x198]
    rax = v13821;

    // 0x1407d6e58: mov rsi, qword ptr [rbp - 0x1a0]
    rsi = v13947;

    // 0x1407d6e8c: mov rax, qword ptr [rbp - 0x120]
    rax = v13780;

    // 0x1407d6eb3: mov r13, rax
    r13 = v19939;

    // 0x1407d6f1b: mov rcx, qword ptr [rbp - 0x268]
    rcx = v13710;

    // 0x1407d6f38: or rax, r8
    rax = v20176;

    // 0x1407d6f4f: or rax, rcx
    rax = v20192;

    // 0x1407d6f5c: mov r9, rax
    r9 = v20208;

    // 0x1407d6f5f: xor r9, r8
    r9 = v20215;

    // 0x1407d6f66: mov rcx, r9
    rcx = v20226;

    // 0x1407d6f6d: mov r10, r9
    r10 = v20226;

    // 0x1407d6f90: mov r11, rax
    r11 = v20208;

    // 0x1407d6f93: xor r11, r9
    r11 = v20275;

    // 0x1407d6f9a: mov rcx, r11
    rcx = v20286;

    // 0x1407d6fa1: mov r8, r11
    r8 = v20286;

    // 0x1407d6fcc: mov r11, rax
    r11 = v20208;

    // 0x1407d6fcf: xor r11, r10
    r11 = v20342;

    // 0x1407d6fd6: mov rcx, r11
    rcx = v20353;

    // 0x1407d6fdd: mov rbx, r11
    rbx = v20353;

    // 0x1407d7008: xor rax, r11
    rax = v20409;

    // 0x1407d700f: mov rcx, rax
    rcx = v20418;

    // 0x1407d7016: mov rbx, rax
    rbx = v20418;

    // 0x1407d7020: or r10, r9
    r10 = v20335;

    // 0x1407d7050: or rax, r10
    rax = v20447;

    // 0x1407d7053: mov rax, qword ptr [rbp - 0xe8]
    rax = v13176;

    // 0x1407d705a: mov rcx, qword ptr [rbp - 0x278]
    rcx = v13742;

    // 0x1407d7087: add rcx, rax
    rcx = v20540;

    // 0x1407d7094: mov r11, rcx
    r11 = v20589;

    // 0x1407d7097: mov rdi, rcx
    rdi = v20589;

    // 0x1407d709a: xor r11, r10
    r11 = v20597;

    // 0x1407d70a1: mov rcx, r11
    rcx = v20610;

    // 0x1407d70a8: mov rax, r11
    rax = v20610;

    // 0x1407d70c3: mov rbx, rdi
    rbx = v20601;

    // 0x1407d70c6: xor rbx, r11
    rbx = v20650;

    // 0x1407d70cd: mov rcx, rbx
    rcx = v20661;

    // 0x1407d70d4: mov r10, rbx
    r10 = v20661;

    // 0x1407d70f2: mov rbx, rdi
    rbx = v20601;

    // 0x1407d70fc: xor rbx, r11
    rbx = v20708;

    // 0x1407d7103: mov rcx, rbx
    rcx = v20730;

    // 0x1407d710a: mov r14, rbx
    r14 = v20730;

    // 0x1407d7145: mov rbx, rdi
    rbx = v20601;

    // 0x1407d7148: xor rbx, r11
    rbx = v20802;

    // 0x1407d714f: mov rcx, rbx
    rcx = v20813;

    // 0x1407d7156: mov r14, rbx
    r14 = v20813;

    // 0x1407d7192: mov rdi, qword ptr [rbp - 0x88]
    rdi = v19713;

    // 0x1407d71a3: mov r11, rdi
    r11 = v20910;

    // 0x1407d71f2: mov r8, qword ptr [rbp - 0x300]
    r8 = v13637;

    // 0x1407d7233: mov r8, qword ptr [rbp - 0x298]
    r8 = v14861;

    // 0x1407d723a: mov r9, r8
    r9 = v21135;

    // 0x1407d723d: xor r9, rdi
    r9 = v21133;

    // 0x1407d7244: mov rcx, r9
    rcx = v21146;

    // 0x1407d724b: mov rax, r9
    rax = v21146;

    // 0x1407d725f: mov r11, r8
    r11 = v21135;

    // 0x1407d7262: mov r15, r8
    r15 = v21135;

    // 0x1407d7265: xor r11, r10
    r11 = v21175;

    // 0x1407d726c: mov rcx, r11
    rcx = v21188;

    // 0x1407d7273: mov r14, r11
    r14 = v21188;

    // 0x1407d729b: mov r8, qword ptr [rbp - 0x70]
    r8 = v11723;

    // 0x1407d72a6: mov r12, qword ptr [rbp - 0x80]
    r12 = v11840;

    // 0x1407d72aa: imul r12, rcx
    r12 = v21289;

    // 0x1407d72d2: mov r10, qword ptr [rbp - 0x170]
    r10 = v13692;

    // 0x1407d72d9: mov r9, r10
    r9 = v21334;

    // 0x1407d72dc: xor r9, rdi
    r9 = v21332;

    // 0x1407d72e3: mov rcx, r9
    rcx = v21345;

    // 0x1407d72ea: mov rdx, r9
    rdx = v21345;

    // 0x1407d7305: mov r9, r10
    r9 = v21334;

    // 0x1407d7308: mov r11, r10
    r11 = v21334;

    // 0x1407d730b: xor r9, rdi
    r9 = v21385;

    // 0x1407d7312: mov rcx, r9
    rcx = v21398;

    // 0x1407d7319: mov r10, r9
    r10 = v21398;

    // 0x1407d734e: mov r8, r11
    r8 = v21389;

    // 0x1407d7351: mov r10, r11
    r10 = v21389;

    // 0x1407d7354: xor r10, rdi
    r10 = v21471;

    // 0x1407d735b: mov rcx, r10
    rcx = v21484;

    // 0x1407d7362: mov r11, r10
    r11 = v21484;

    // 0x1407d7392: mov r10, r8
    r10 = v21473;

    // 0x1407d7395: mov r11, r8
    r11 = v21473;

    // 0x1407d7398: xor r10, rdi
    r10 = v21550;

    // 0x1407d739f: mov rcx, r10
    rcx = v21563;

    // 0x1407d73a6: mov r14, r10
    r14 = v21563;

    // 0x1407d73d8: mov r10, r15
    r10 = v21179;

    // 0x1407d73db: xor r10, rdi
    r10 = v21629;

    // 0x1407d73e2: mov rcx, r10
    rcx = v21640;

    // 0x1407d73e9: mov r14, r10
    r14 = v21640;

    // 0x1407d73f0: shr r14, cl
    r14 = v21655;

    // 0x1407d741a: mov r14, r15
    r14 = v21179;

    // 0x1407d741d: mov r13, r15
    r13 = v21179;

    // 0x1407d7420: xor r14, r10
    r14 = v21706;

    // 0x1407d7427: mov rcx, r14
    rcx = v21719;

    // 0x1407d742e: mov r15, r14
    r15 = v21719;

    // 0x1407d7463: mov r15, r13
    r15 = v21710;

    // 0x1407d7466: xor r15, rdi
    r15 = v21792;

    // 0x1407d746d: mov rcx, r15
    rcx = v21803;

    // 0x1407d7474: mov r14, r15
    r14 = v21803;

    // 0x1407d7495: mov r9, r11
    r9 = v21554;

    // 0x1407d7498: xor r9, rsi
    r9 = v21857;

    // 0x1407d749f: mov rcx, r9
    rcx = v21868;

    // 0x1407d74a6: mov rdi, r9
    rdi = v21868;

    // 0x1407d74bd: mov rax, qword ptr [rbp - 0x308]
    rax = v3791;

    // 0x1407d74d8: mov r14, rdi
    r14 = v21953;

    // 0x1407d74e5: mov rdi, qword ptr [rbp - 0x490]
    rdi = v3302;

    // 0x1407d74ec: mov rsi, rdi
    rsi = v21961;

    // 0x1407d74ef: xor rsi, rdx
    rsi = t44;

    // 0x1407d74f2: imul rsi, rdx
    rsi = t45;

    // 0x1407d74f6: mov rcx, rsi
    rcx = v21972;

    // 0x1407d74f9: shr rcx, 0x3c
    rcx = t46;

    // 0x1407d74fd: mov rax, rsi
    rax = v21972;

    // 0x1407d7500: shr rax, 0x20
    rax = t47;

    // 0x1407d7504: shr rax, cl
    rax = t48;

    // 0x1407d7511: xor rax, rsi
    rax = t49;

    // 0x1407d7514: imul rax, rdx
    rax = t50;

    // 0x1407d7522: mov r9, rdi
    r9 = v21961;

    // 0x1407d7525: xor r9, rsi
    r9 = t51;

    // 0x1407d7528: imul r9, rsi
    r9 = t52;

    // 0x1407d752c: mov rcx, r9
    rcx = v22048;

    // 0x1407d752f: shr rcx, 0x3c
    rcx = t53;

    // 0x1407d7533: mov rdx, r9
    rdx = v22048;

    // 0x1407d7536: shr rdx, 0x20
    rdx = t54;

    // 0x1407d753a: shr rdx, cl
    rdx = t55;

    // 0x1407d753d: xor rdx, r9
    rdx = t56;

    // 0x1407d7540: imul rdx, rsi
    rdx = t57;

    // 0x1407d7544: xor rdx, rax
    rdx = t58;

    // 0x1407d7551: mov r9, rdi
    r9 = v21961;

    // 0x1407d7554: xor r9, rsi
    r9 = t59;

    // 0x1407d7557: imul r9, rsi
    r9 = t60;

    // 0x1407d755b: mov rcx, r9
    rcx = v22106;

    // 0x1407d755e: shr rcx, 0x3c
    rcx = t61;

    // 0x1407d7562: mov r10, r9
    r10 = v22106;

    // 0x1407d7565: shr r10, 0x20
    r10 = t62;

    // 0x1407d7569: shr r10, cl
    r10 = t63;

    // 0x1407d7576: xor rcx, rdx
    rcx = t64;

    // 0x1407d7579: xor r10, r9
    r10 = t65;

    // 0x1407d757c: imul r10, rsi
    r10 = t66;

    // 0x1407d7580: xor r10, rax
    r10 = t67;

    // 0x1407d758d: xor rsi, r10
    rsi = t68;

    // 0x1407d759b: mov rdx, qword ptr [rbp - 0x430]
    rdx = v11782;

    // 0x1407d75bc: mov r11, rdx
    r11 = v22200;

    // 0x1407d75bf: imul r15, r8
    r15 = v22218;

    // 0x1407d75c5: or rsi, rcx
    rsi = t69;

    // 0x1407d75c8: sete dl
    rdx = t70;

    // 0x1407d75d5: mov r9, rdi
    r9 = v21961;

    // 0x1407d75d8: xor r9, rsi
    r9 = t71;

    // 0x1407d75db: imul r9, rsi
    r9 = t72;

    // 0x1407d75df: mov rcx, r9
    rcx = v22259;

    // 0x1407d75e2: shr rcx, 0x3c
    rcx = t73;

    // 0x1407d75e6: mov r10, r9
    r10 = v22259;

    // 0x1407d75e9: shr r10, 0x20
    r10 = t74;

    // 0x1407d75ed: shr r10, cl
    r10 = t75;

    // 0x1407d75f0: xor r10, r9
    r10 = t76;

    // 0x1407d75f3: imul r10, rsi
    r10 = t77;

    // 0x1407d75f7: xor r10, rax
    r10 = t78;

    // 0x1407d7609: sete sil
    rsi = t79;

    // 0x1407d760d: mov r8, rsi
    r8 = v22323;

    // 0x1407d761a: xor rdi, r9
    rdi = t80;

    // 0x1407d761d: imul rdi, r9
    rdi = t81;

    // 0x1407d7621: mov rcx, rdi
    rcx = v22336;

    // 0x1407d7624: shr rcx, 0x3c
    rcx = t82;

    // 0x1407d7628: mov rsi, rdi
    rsi = v22336;

    // 0x1407d762b: shr rsi, 0x20
    rsi = t83;

    // 0x1407d762f: shr rsi, cl
    rsi = t84;

    // 0x1407d7632: and r8d, edx
    r8 = t85;

    // 0x1407d7635: mov r10, r8
    r10 = v22366;

    // 0x1407d763c: xor rsi, rdi
    rsi = t86;

    // 0x1407d763f: imul rsi, r9
    rsi = t87;

    // 0x1407d7643: xor rsi, rax
    rsi = t88;

    // 0x1407d7650: mov rax, qword ptr [rbp - 0x498]
    rax = v2921;

    // 0x1407d7657: xor rax, rdx
    rax = v22404;

    // 0x1407d765e: mov rcx, rax
    rcx = v22415;

    // 0x1407d7665: mov r8, rax
    r8 = v22415;

    // 0x1407d7668: mov rdi, rax
    rdi = v22415;

    // 0x1407d767c: add rax, rsi
    rax = t89;

    // 0x1407d768d: mov rdi, r8
    rdi = v22467;

    // 0x1407d769e: mov r8, qword ptr [rbp - 0x2d8]
    r8 = v3733;

    // 0x1407d76a5: mov rbx, r8
    rbx = v22489;

    // 0x1407d76a8: xor rbx, rsi
    rbx = t90;

    // 0x1407d76ab: imul rbx, rsi
    rbx = t91;

    // 0x1407d76af: mov rcx, rbx
    rcx = v22500;

    // 0x1407d76b2: shr rcx, 0x3c
    rcx = t92;

    // 0x1407d76b6: mov r9, rbx
    r9 = v22500;

    // 0x1407d76b9: shr r9, 0x20
    r9 = t93;

    // 0x1407d76bd: shr r9, cl
    r9 = t94;

    // 0x1407d76ca: mov r13, r8
    r13 = v22489;

    // 0x1407d76cd: xor r13, r12
    r13 = t95;

    // 0x1407d76d0: imul r13, r12
    r13 = t96;

    // 0x1407d76d4: mov rcx, r13
    rcx = v22540;

    // 0x1407d76d7: shr rcx, 0x3c
    rcx = t97;

    // 0x1407d76db: mov rdx, r13
    rdx = v22540;

    // 0x1407d76de: shr rdx, 0x20
    rdx = t98;

    // 0x1407d76e2: shr rdx, cl
    rdx = t99;

    // 0x1407d76e5: xor r9, rbx
    r9 = t100;

    // 0x1407d76e8: imul r9, rsi
    r9 = t101;

    // 0x1407d76ec: xor rdx, r13
    rdx = t102;

    // 0x1407d76ef: imul rdx, r12
    rdx = t103;

    // 0x1407d76f3: xor r9, rdx
    r9 = t104;

    // 0x1407d7700: xor rsi, r9
    rsi = t105;

    // 0x1407d770d: mov rbx, r8
    rbx = v22489;

    // 0x1407d7710: xor rbx, r9
    rbx = t106;

    // 0x1407d7713: imul rbx, r9
    rbx = t107;

    // 0x1407d7717: mov rcx, rbx
    rcx = v22618;

    // 0x1407d771a: shr rcx, 0x3c
    rcx = t108;

    // 0x1407d771e: mov r12, rbx
    r12 = v22618;

    // 0x1407d7721: shr r12, 0x20
    r12 = t109;

    // 0x1407d7725: shr r12, cl
    r12 = t110;

    // 0x1407d7728: xor r12, rbx
    r12 = t111;

    // 0x1407d772b: imul r12, r9
    r12 = t112;

    // 0x1407d772f: xor r12, rdx
    r12 = t113;

    // 0x1407d773c: xor rbx, r12
    rbx = t114;

    // 0x1407d7749: mov r12, r8
    r12 = v22489;

    // 0x1407d774c: xor r12, r9
    r12 = t115;

    // 0x1407d774f: imul r12, r9
    r12 = t116;

    // 0x1407d7753: mov rcx, r12
    rcx = v22685;

    // 0x1407d7756: shr rcx, 0x3c
    rcx = t117;

    // 0x1407d775a: mov r13, r12
    r13 = v22685;

    // 0x1407d775d: shr r13, 0x20
    r13 = t118;

    // 0x1407d7761: shr r13, cl
    r13 = t119;

    // 0x1407d7764: or rbx, rsi
    rbx = t120;

    // 0x1407d7767: xor r13, r12
    r13 = t121;

    // 0x1407d776a: imul r13, r9
    r13 = t122;

    // 0x1407d776e: xor r13, rdx
    r13 = t123;

    // 0x1407d777b: xor rcx, r13
    rcx = t124;

    // 0x1407d777e: mov rsi, r11
    rsi = v22226;

    // 0x1407d7784: add rax, rsi
    rax = t125;

    // 0x1407d7787: imul rax, r10
    rax = t126;

    // 0x1407d778b: sub rsi, rax
    rsi = t127;

    // 0x1407d779b: add r9, rsi
    r9 = t128;

    // 0x1407d779e: mov rdi, qword ptr [rbp - 0x2e0]
    rdi = v3167;

    // 0x1407d77a5: imul r9, rdi
    r9 = v22788;

    // 0x1407d77a9: mov r12, qword ptr [rbp - 0x308]
    r12 = v3791;

    // 0x1407d77b0: mov r10, qword ptr [rbp - 0x398]
    r10 = v3208;

    // 0x1407d77ba: sub rsi, r9
    rsi = t129;

    // 0x1407d77c7: add rsi, r14
    rsi = t130;

    // 0x1407d77ca: imul rsi, r12
    rsi = v22823;

    // 0x1407d77ce: mov r14, r12
    r14 = v22806;

    // 0x1407d77d5: or rcx, rbx
    rcx = t131;

    // 0x1407d77dd: sete cl
    rcx = t132;

    // 0x1407d77e0: and ecx, r10d
    rcx = t133;

    // 0x1407d77e3: mov r10, rcx
    r10 = v22860;

    // 0x1407d77f0: xor r8, r12
    r8 = t134;

    // 0x1407d77f3: imul r8, r12
    r8 = t135;

    // 0x1407d77f7: mov rcx, r8
    rcx = v22878;

    // 0x1407d77fa: shr rcx, 0x3c
    rcx = t136;

    // 0x1407d77fe: mov rbx, r8
    rbx = v22878;

    // 0x1407d7801: shr rbx, 0x20
    rbx = t137;

    // 0x1407d7805: shr rbx, cl
    rbx = t138;

    // 0x1407d7808: xor rbx, r8
    rbx = t139;

    // 0x1407d780b: imul rbx, r12
    rbx = t140;

    // 0x1407d780f: xor rbx, rdx
    rbx = t141;

    // 0x1407d7819: mov rcx, r11
    rcx = v22226;

    // 0x1407d781c: add rcx, rbx
    rcx = t142;

    // 0x1407d781f: sub rcx, r15
    rcx = t143;

    // 0x1407d7822: sub rcx, rax
    rcx = t144;

    // 0x1407d7825: sub rcx, r9
    rcx = t145;

    // 0x1407d7828: sub rcx, rsi
    rcx = t146;

    // 0x1407d782b: mov rdx, rcx
    rdx = v22970;

    // 0x1407d7838: add rcx, rdx
    rcx = t147;

    // 0x1407d783b: mov rdx, qword ptr [rbp - 0x438]
    rdx = v11561;

    // 0x1407d7857: add rdx, rax
    rdx = t148;

    // 0x1407d785a: add rdx, r9
    rdx = t149;

    // 0x1407d785d: add rdx, rsi
    rdx = t150;

    // 0x1407d786a: add rax, rdx
    rax = t151;

    // 0x1407d786d: imul rcx, r10
    rcx = t152;

    // 0x1407d7871: mov r13, r10
    r13 = v22867;

    // 0x1407d787b: add rax, rcx
    rax = t153;

    // 0x1407d7885: mov rax, qword ptr [rbp - 0x180]
    rax = v14165;

    // 0x1407d7890: mov rbx, qword ptr [rbp - 0x428]
    rbx = v13914;

    // 0x1407d7897: or rbx, rax
    rbx = v23096;

    // 0x1407d789a: mov rax, qword ptr [rbp - 0x130]
    rax = v6034;

    // 0x1407d78c4: or rbx, rax
    rbx = v23140;

    // 0x1407d78d1: mov rax, qword ptr [rbp - 0x480]
    rax = v6716;

    // 0x1407d78ea: mov rcx, qword ptr [rbp - 0x158]
    rcx = v11542;

    // 0x1407d78f7: or rdi, qword ptr [rbp - 0x70]
    rdi = v11723;

    // 0x1407d78fb: mov r10, qword ptr [rbp - 0x4b0]
    r10 = v3694;

    // 0x1407d7902: lea rcx, [rdx + r10]
    rcx = v23195;

    // 0x1407d7906: mov r9, rdi
    r9 = v23188;

    // 0x1407d7910: imul r9, rcx
    r9 = v23197;

    // 0x1407d7914: mov r15, qword ptr [rbp - 0x298]
    r15 = v14861;

    // 0x1407d791f: sub rdx, r9
    rdx = t154;

    // 0x1407d7922: add r15, rdx
    r15 = v23222;

    // 0x1407d7925: mov r12, qword ptr [rbp - 0x18]
    r12 = v21271;

    // 0x1407d7929: imul r15, r12
    r15 = v23230;

    // 0x1407d792d: add r9, r15
    r9 = t155;

    // 0x1407d7930: add rax, r9
    rax = v23244;

    // 0x1407d7933: sub rcx, r9
    rcx = t156;

    // 0x1407d793a: mov r9, r10
    r9 = v23195;

    // 0x1407d793d: imul r9, rsi
    r9 = t157;

    // 0x1407d7941: add rbx, rdx
    rbx = v23222;

    // 0x1407d7944: add r9, rdx
    r9 = t158;

    // 0x1407d7947: sub rbx, r15
    rbx = t159;

    // 0x1407d794a: sub r9, r15
    r9 = t160;

    // 0x1407d794d: mov r15, qword ptr [rbp - 0x20]
    r15 = v22008;

    // 0x1407d7951: imul rbx, r15
    rbx = v23294;

    // 0x1407d7955: add rax, rbx
    rax = t161;

    // 0x1407d7958: sub rcx, rbx
    rcx = t162;

    // 0x1407d795b: sub r9, rbx
    r9 = t163;

    // 0x1407d795e: mov r11, qword ptr [rbp - 0x68]
    r11 = v22366;

    // 0x1407d7962: imul rcx, r11
    rcx = t164;

    // 0x1407d7966: add rax, rcx
    rax = t165;

    // 0x1407d7969: sub r9, rcx
    r9 = t166;

    // 0x1407d796c: mov rcx, r13
    rcx = v23062;

    // 0x1407d796f: or rcx, r14
    rcx = t167;

    // 0x1407d7972: or rcx, qword ptr [rbp - 0x2e0]
    rcx = t168;

    // 0x1407d7979: imul r9, rcx
    r9 = t169;

    // 0x1407d797d: mov r8, rcx
    r8 = v23371;

    // 0x1407d7980: add r9, rax
    r9 = t170;

    // 0x1407d7983: mov r14, r9
    r14 = v23384;

    // 0x1407d7990: mov r9, qword ptr [rbp - 0x390]
    r9 = v7474;

    // 0x1407d7997: mov rax, r9
    rax = v23396;

    // 0x1407d799e: mov r10, qword ptr [rbp - 0x470]
    r10 = v8509;

    // 0x1407d79a9: add rdx, rax
    rdx = v23400;

    // 0x1407d79ac: mov rbx, qword ptr [rbp - 0x138]
    rbx = v17771;

    // 0x1407d79b3: add rbx, qword ptr [rbp - 0x38]
    rbx = v16978;

    // 0x1407d79c5: add rbx, rdx
    rbx = v23410;

    // 0x1407d79c8: mov rsi, qword ptr [rbp - 0x4b8]
    rsi = v3707;

    // 0x1407d79cf: lea rax, [rdx + rsi]
    rax = v23442;

    // 0x1407d79d3: imul rsi, rcx
    rsi = t171;

    // 0x1407d79d7: add rsi, rdx
    rsi = v23446;

    // 0x1407d79da: imul rdi, rax
    rdi = v23444;

    // 0x1407d79de: sub rbx, rdi
    rbx = t172;

    // 0x1407d79e1: imul rbx, r12
    rbx = v23462;

    // 0x1407d79e5: mov r13, r12
    r13 = v23238;

    // 0x1407d79e8: sub rsi, rdi
    rsi = t173;

    // 0x1407d79eb: sub rsi, rbx
    rsi = t174;

    // 0x1407d79ee: add rbx, rdi
    rbx = t175;

    // 0x1407d79f1: mov rdx, r10
    rdx = v23404;

    // 0x1407d79f4: add rdx, r9
    rdx = v23396;

    // 0x1407d79fb: sub rax, rbx
    rax = t176;

    // 0x1407d79fe: add rdx, rbx
    rdx = v23492;

    // 0x1407d7a01: mov rcx, rsi
    rcx = v23484;

    // 0x1407d7a04: mov rdi, r15
    rdi = v23310;

    // 0x1407d7a07: imul rcx, r15
    rcx = v23530;

    // 0x1407d7a0b: sub rax, rcx
    rax = t177;

    // 0x1407d7a0e: sub rsi, rcx
    rsi = t178;

    // 0x1407d7a11: add rdx, rcx
    rdx = t179;

    // 0x1407d7a14: imul rax, r11
    rax = t180;

    // 0x1407d7a18: sub rsi, rax
    rsi = t181;

    // 0x1407d7a1b: add rdx, rax
    rdx = t182;

    // 0x1407d7a1e: mov r15, r8
    r15 = v23382;

    // 0x1407d7a25: imul rsi, r8
    rsi = t183;

    // 0x1407d7a29: add rdx, rsi
    rdx = t184;

    // 0x1407d7a3d: mov rcx, qword ptr [rbp - 0x4c0]
    rcx = v3720;

    // 0x1407d7a54: mov rcx, qword ptr [rbp - 0x440]
    rcx = v11661;

    // 0x1407d7a5b: or rcx, qword ptr [rbp - 0x448]
    rcx = v11416;

    // 0x1407d7a62: or r15, r11
    r15 = t185;

    // 0x1407d7a65: or r15, rdi
    r15 = t186;

    // 0x1407d7a6a: or rcx, qword ptr [rbp - 0x450]
    rcx = v11496;

    // 0x1407d7a71: mov r12, qword ptr [rbp - 0x488]
    r12 = v2673;

    // 0x1407d7a78: mov rcx, qword ptr [rbp - 0x88]
    rcx = v23075;

    // 0x1407d7a91: mov r14, rsi
    r14 = v23710;

    // 0x1407d7aab: mov rcx, qword ptr [rbp - 0x1f0]
    rcx = v5112;

    // 0x1407d7ab6: mov rdi, qword ptr [rbp - 0x310]
    rdi = v5666;

    // 0x1407d7ac1: add rdi, rcx
    rdi = v23728;

    // 0x1407d7ac4: mov r8, qword ptr [rbp - 0x460]
    r8 = v10728;

    // 0x1407d7acf: add r8, rdi
    r8 = v23738;

    // 0x1407d7ad2: mov rax, qword ptr [rbp - 0x2d8]
    rax = v3733;

    // 0x1407d7ad9: add rax, r8
    rax = v23760;

    // 0x1407d7ae3: mov rcx, qword ptr [rbp - 0x158]
    rcx = v11542;

    // 0x1407d7aea: mov rsi, rcx
    rsi = v23781;

    // 0x1407d7aed: imul rsi, rax
    rsi = v23762;

    // 0x1407d7afb: mov rax, qword ptr [rbp - 0xe8]
    rax = v20601;

    // 0x1407d7b06: sub r8, rsi
    r8 = t187;

    // 0x1407d7b09: add r8, rax
    r8 = v23797;

    // 0x1407d7b0c: mov rax, qword ptr [rbp - 0x3b0]
    rax = v4832;

    // 0x1407d7b17: mov r11, qword ptr [rbp - 0x2e8]
    r11 = v4459;

    // 0x1407d7b1e: or r11, rax
    r11 = v23815;

    // 0x1407d7b39: or r11, rax
    r11 = v23833;

    // 0x1407d7b43: mov rax, qword ptr [rbp - 0x150]
    rax = v12944;

    // 0x1407d7b4e: mov r9, qword ptr [rbp - 0x188]
    r9 = v12366;

    // 0x1407d7b55: or r9, rax
    r9 = v23869;

    // 0x1407d7b58: mov rax, qword ptr [rbp - 0x140]
    rax = v16749;

    // 0x1407d7b66: or r9, rax
    r9 = v23887;

    // 0x1407d7b77: mov r10, qword ptr [rbp - 0x4c8]
    r10 = v3759;

    // 0x1407d7b7e: add r10, rax
    r10 = v23914;

    // 0x1407d7b8f: add r9, rax
    r9 = v23910;

    // 0x1407d7b92: mov r11, r9
    r11 = v23930;

    // 0x1407d7b95: mov rdi, rcx
    rdi = v23781;

    // 0x1407d7b98: mov r9, r14
    r9 = v23712;

    // 0x1407d7b9b: and r9d, edi
    r9 = 0x0;

    // 0x1407d7ba2: or r15, r13
    r15 = t188;

    // 0x1407d7ba5: mov rcx, qword ptr [rbp - 0x70]
    rcx = v11723;

    // 0x1407d7ba9: imul r8, rcx
    r8 = v23805;

    // 0x1407d7bad: mov rax, qword ptr [rbp - 0x2d8]
    rax = v23762;

    // 0x1407d7bb7: sub rax, r8
    rax = t189;

    // 0x1407d7bba: imul rax, r15
    rax = t190;

    // 0x1407d7bbe: mov r14, rdi
    r14 = v23940;

    // 0x1407d7bc1: imul r14, r10
    r14 = v23916;

    // 0x1407d7bc5: sub r11, r14
    r11 = t191;

    // 0x1407d7bc8: imul r11, rcx
    r11 = v24003;

    // 0x1407d7bcc: sub r10, r14
    r10 = t192;

    // 0x1407d7bcf: sub r10, r11
    r10 = t193;

    // 0x1407d7bd2: imul r10, r15
    r10 = t194;

    // 0x1407d7bd6: or r15, r9
    r15 = v23962;

    // 0x1407d7bd9: imul rbx, r15
    rbx = t195;

    // 0x1407d7bdd: add rdx, rbx
    rdx = t196;

    // 0x1407d7be5: mov rdx, qword ptr [rbp - 0x468]
    rdx = v10820;

    // 0x1407d7bec: movabs rcx, 0x676583f77a89579f
    rcx = 0x676583f77a89579f;

    // 0x140477c56: call 0x14038d063
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x47;
    *(uint8_t*)0x7fff001fee39 = 0x7c;
    *(uint64_t*)0x7fff001fee38 = 0x140477c5b;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t197;
    *(uint8_t*)0x7fff001fee4e = t198;
    *(uint8_t*)0x7fff001fee4d = t199;
    *(uint8_t*)0x7fff001fee4c = t200;
    *(uint8_t*)0x7fff001fee4b = t201;
    *(uint8_t*)0x7fff001fee4a = t202;
    *(uint8_t*)0x7fff001fee49 = t203;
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
    *(uint8_t*)0x7fff001fee77 = t204;
    *(uint8_t*)0x7fff001fee76 = t205;
    *(uint8_t*)0x7fff001fee75 = t206;
    *(uint8_t*)0x7fff001fee74 = t207;
    *(uint8_t*)0x7fff001fee73 = t208;
    *(uint8_t*)0x7fff001fee72 = t209;
    *(uint8_t*)0x7fff001fee71 = t210;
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
    *(uint8_t*)0x7fff001fee97 = t211;
    *(uint8_t*)0x7fff001fee96 = t212;
    *(uint8_t*)0x7fff001fee95 = t213;
    *(uint8_t*)0x7fff001fee94 = t214;
    *(uint8_t*)0x7fff001fee93 = t215;
    *(uint8_t*)0x7fff001fee92 = t216;
    *(uint8_t*)0x7fff001fee91 = t217;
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
    *(uint8_t*)0x7fff001feecf = t218;
    *(uint8_t*)0x7fff001feece = t219;
    *(uint8_t*)0x7fff001feecd = t220;
    *(uint8_t*)0x7fff001feecc = t221;
    *(uint8_t*)0x7fff001feecb = t222;
    *(uint8_t*)0x7fff001feeca = t223;
    *(uint8_t*)0x7fff001feec9 = t224;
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
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t225;
    *(uint8_t*)0x7fff001fee26 = t226;
    *(uint8_t*)0x7fff001fee25 = t227;
    *(uint8_t*)0x7fff001fee24 = t228;
    *(uint8_t*)0x7fff001fee23 = t229;
    *(uint8_t*)0x7fff001fee22 = t230;
    *(uint8_t*)0x7fff001fee21 = t231;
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
    *(uint8_t*)0x7fff001fef2f = t232;
    *(uint8_t*)0x7fff001fef2e = t233;
    *(uint8_t*)0x7fff001fef2d = t234;
    *(uint8_t*)0x7fff001fef2c = t235;
    *(uint8_t*)0x7fff001fef2b = t236;
    *(uint8_t*)0x7fff001fef2a = t237;
    *(uint8_t*)0x7fff001fef29 = t238;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t239;
    *(uint8_t*)0x7fff001fef3e = t240;
    *(uint8_t*)0x7fff001fef3d = t241;
    *(uint8_t*)0x7fff001fef3c = t242;
    *(uint8_t*)0x7fff001fef3b = t243;
    *(uint8_t*)0x7fff001fef3a = t244;
    *(uint8_t*)0x7fff001fef39 = t245;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t246;
    *(uint8_t*)0x7fff001fef46 = t247;
    *(uint8_t*)0x7fff001fef45 = t248;
    *(uint8_t*)0x7fff001fef44 = t249;
    *(uint8_t*)0x7fff001fef43 = t250;
    *(uint8_t*)0x7fff001fef42 = t251;
    *(uint8_t*)0x7fff001fef41 = t252;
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
    *(uint8_t*)0x7fff001fef67 = t253;
    *(uint8_t*)0x7fff001fef66 = t254;
    *(uint8_t*)0x7fff001fef65 = t255;
    *(uint8_t*)0x7fff001fef64 = t256;
    *(uint8_t*)0x7fff001fef63 = t257;
    *(uint8_t*)0x7fff001fef62 = t258;
    *(uint8_t*)0x7fff001fef61 = t259;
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
    *(uint8_t*)0x7fff001fef97 = t260;
    *(uint8_t*)0x7fff001fef96 = t261;
    *(uint8_t*)0x7fff001fef95 = t262;
    *(uint8_t*)0x7fff001fef94 = t263;
    *(uint8_t*)0x7fff001fef93 = t264;
    *(uint8_t*)0x7fff001fef92 = t265;
    *(uint8_t*)0x7fff001fef91 = t266;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t267;
    *(uint8_t*)0x7fff001fef9e = t268;
    *(uint8_t*)0x7fff001fef9d = t269;
    *(uint8_t*)0x7fff001fef9c = t270;
    *(uint8_t*)0x7fff001fef9b = t271;
    *(uint8_t*)0x7fff001fef9a = t272;
    *(uint8_t*)0x7fff001fef99 = t273;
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
    *(uint8_t*)0x7fff001fefb7 = t274;
    *(uint8_t*)0x7fff001fefb6 = t275;
    *(uint8_t*)0x7fff001fefb5 = t276;
    *(uint8_t*)0x7fff001fefb4 = t277;
    *(uint8_t*)0x7fff001fefb3 = t278;
    *(uint8_t*)0x7fff001fefb2 = t279;
    *(uint8_t*)0x7fff001fefb1 = t280;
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

    // 0x140477c65: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1412c7918: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1412c7929: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0xfd;
    *(uint8_t*)0x7fff001fefde = 0xe0;
    *(uint8_t*)0x7fff001fefdd = 0x4;
    *(uint8_t*)0x7fff001fefdc = 0xdf;
    *(uint8_t*)0x7fff001fefdb = 0x4a;
    *(uint8_t*)0x7fff001fefda = 0x3e;
    *(uint8_t*)0x7fff001fefd9 = 0x71;
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1407d3cea: push rbp
    *(uint8_t*)0x7fff001fee37 = t253;
    *(uint8_t*)0x7fff001fee36 = t254;
    *(uint8_t*)0x7fff001fee35 = t255;
    *(uint8_t*)0x7fff001fee34 = t256;
    *(uint8_t*)0x7fff001fee33 = t257;
    *(uint8_t*)0x7fff001fee32 = t258;
    *(uint8_t*)0x7fff001fee31 = t259;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1407d3cf5: mov qword ptr [rbp - 0x488], r12
    *(uint8_t*)0x7fff001fe9af = 0x0;
    *(uint8_t*)0x7fff001fe9ae = 0x0;
    *(uint8_t*)0x7fff001fe9ad = 0x7f;
    *(uint8_t*)0x7fff001fe9ac = 0xff;
    *(uint8_t*)0x7fff001fe9ab = 0x0;
    *(uint8_t*)0x7fff001fe9aa = 0x1f;
    *(uint8_t*)0x7fff001fe9a9 = 0xee;
    *(uint64_t*)0x7fff001fe9a8 = v2673;

    // 0x1407d3d0c: mov qword ptr [rbp - 0x4f8], rcx
    *(uint8_t*)0x7fff001fe93f = 0x0;
    *(uint8_t*)0x7fff001fe93e = 0x0;
    *(uint8_t*)0x7fff001fe93d = 0x0;
    *(uint8_t*)0x7fff001fe93c = 0x0;
    *(uint8_t*)0x7fff001fe93b = 0x0;
    *(uint8_t*)0x7fff001fe93a = 0x0;
    *(uint8_t*)0x7fff001fe939 = 0x0;
    *(uint64_t*)0x7fff001fe938 = v2805;

    // 0x1407d3d32: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v2831;

    // 0x1407d3dc7: mov qword ptr [rbp - 0x498], r14
    *(uint8_t*)0x7fff001fe99f = 0x0;
    *(uint8_t*)0x7fff001fe99e = 0x0;
    *(uint8_t*)0x7fff001fe99d = 0x0;
    *(uint8_t*)0x7fff001fe99c = 0x0;
    *(uint8_t*)0x7fff001fe99b = 0x0;
    *(uint8_t*)0x7fff001fe99a = 0x0;
    *(uint8_t*)0x7fff001fe999 = 0x0;
    *(uint64_t*)0x7fff001fe998 = v2921;

    // 0x1407d3df0: mov qword ptr [rbp - 0x4a0], rbx
    *(uint8_t*)0x7fff001fe997 = 0xe8;
    *(uint8_t*)0x7fff001fe996 = 0xa8;
    *(uint8_t*)0x7fff001fe995 = 0x35;
    *(uint8_t*)0x7fff001fe994 = 0xc4;
    *(uint8_t*)0x7fff001fe993 = 0x38;
    *(uint8_t*)0x7fff001fe992 = 0x32;
    *(uint8_t*)0x7fff001fe991 = 0x38;
    *(uint64_t*)0x7fff001fe990 = v2977;

    // 0x1407d3e46: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407d3e57: mov qword ptr [rbp - 0x2e0], rax
    *(uint8_t*)0x7fff001feb57 = 0x0;
    *(uint8_t*)0x7fff001feb56 = 0x0;
    *(uint8_t*)0x7fff001feb55 = 0x0;
    *(uint8_t*)0x7fff001feb54 = 0x0;
    *(uint8_t*)0x7fff001feb53 = 0x0;
    *(uint8_t*)0x7fff001feb52 = 0x0;
    *(uint8_t*)0x7fff001feb51 = 0x0;
    *(uint64_t*)0x7fff001feb50 = v3167;

    // 0x1407d3e6e: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x1c4a61729c01740;

    // 0x1407d3e78: mov qword ptr [rbp - 0x398], rdi
    *(uint8_t*)0x7fff001fea9f = 0x0;
    *(uint8_t*)0x7fff001fea9e = 0x0;
    *(uint8_t*)0x7fff001fea9d = 0x0;
    *(uint8_t*)0x7fff001fea9c = 0x0;
    *(uint8_t*)0x7fff001fea9b = 0x0;
    *(uint8_t*)0x7fff001fea9a = 0x0;
    *(uint8_t*)0x7fff001fea99 = 0x0;
    *(uint64_t*)0x7fff001fea98 = v3208;

    // 0x1407d3eb5: mov qword ptr [rbp - 0x4f0], rsi
    *(uint8_t*)0x7fff001fe947 = t281;
    *(uint8_t*)0x7fff001fe946 = t282;
    *(uint8_t*)0x7fff001fe945 = t283;
    *(uint8_t*)0x7fff001fe944 = t284;
    *(uint8_t*)0x7fff001fe943 = t285;
    *(uint8_t*)0x7fff001fe942 = t286;
    *(uint8_t*)0x7fff001fe941 = t287;
    *(uint64_t*)0x7fff001fe940 = v3283;

    // 0x1407d3ec9: mov r9d, r11d
    *(bytes<0>*)<sym> = t288;

    // 0x1407d3ecc: and r9d, ebx
    *(bytes<0>*)<sym> = t289;

    // 0x1407d3ed5: mov esi, r11d
    *(bytes<0>*)<sym> = t288;

    // 0x1407d3ed8: and esi, r10d
    *(bytes<0>*)<sym> = t290;

    // 0x1407d3edb: add esi, esi
    *(bytes<0>*)<sym> = t291;

    // 0x1407d3edd: add r10d, r11d
    *(bytes<0>*)<sym> = t292;

    // 0x1407d3ee0: and r10d, ebx
    *(bytes<0>*)<sym> = t293;

    // 0x1407d3ee3: neg esi
    *(bytes<0>*)<sym> = t294;

    // 0x1407d3ee5: lea r13d, [r11 + rsi]
    *(bytes<0>*)<sym> = t295;

    // 0x1407d3ee9: add r13d, 0x18fbdc21
    *(bytes<0>*)<sym> = t296;

    // 0x1407d3ef0: and r13d, ebx
    *(bytes<0>*)<sym> = t297;

    // 0x1407d3efa: mov edi, esi
    *(bytes<0>*)<sym> = t298;

    // 0x1407d3efc: and edi, ebx
    *(bytes<0>*)<sym> = t299;

    // 0x1407d3f06: mov qword ptr [rbp - 0x490], r11
    *(uint8_t*)0x7fff001fe9a7 = t300;
    *(uint8_t*)0x7fff001fe9a6 = t301;
    *(uint8_t*)0x7fff001fe9a5 = t302;
    *(uint8_t*)0x7fff001fe9a4 = t303;
    *(uint8_t*)0x7fff001fe9a3 = t304;
    *(uint8_t*)0x7fff001fe9a2 = t305;
    *(uint8_t*)0x7fff001fe9a1 = t306;
    *(uint64_t*)0x7fff001fe9a0 = v3302;

    // 0x1407d3f11: and r8d, 0xf535242
    *(bytes<0>*)<sym> = t307;

    // 0x1407d3f1a: cmp r13d, r10d
    *(bytes<0>*)<sym> = t308;

    // 0x1407d3f20: cmp r10d, r9d
    *(bytes<0>*)<sym> = t309;

    // 0x1407d3f23: adc esi, 0x27a9a921
    *(bytes<0>*)<sym> = t310;

    // 0x1407d3f2c: sub r9d, r8d
    *(bytes<0>*)<sym> = t311;

    // 0x1407d3f2f: sub r9d, ebx
    *(bytes<0>*)<sym> = t312;

    // 0x1407d3f3c: and r10d, eax
    *(bytes<0>*)<sym> = t313;

    // 0x1407d3f4e: and esi, eax
    *(bytes<0>*)<sym> = t314;

    // 0x1407d3f50: cmp r10d, esi
    *(bytes<0>*)<sym> = t315;

    // 0x1407d3f57: or r8d, ebx
    *(bytes<0>*)<sym> = t316;

    // 0x1407d3f67: cmp esi, edi
    *(bytes<0>*)<sym> = t317;

    // 0x1407d3f74: movzx esi, r9b
    *(bytes<0>*)<sym> = t318;
    *(bytes<0>*)<sym> = t319;

    // 0x1407d3f8c: mov qword ptr [rbp - 0x4e0], r13
    *(uint8_t*)0x7fff001fe957 = t320;
    *(uint8_t*)0x7fff001fe956 = t321;
    *(uint8_t*)0x7fff001fe955 = t322;
    *(uint8_t*)0x7fff001fe954 = t323;
    *(uint8_t*)0x7fff001fe953 = t324;
    *(uint8_t*)0x7fff001fe952 = t325;
    *(uint8_t*)0x7fff001fe951 = t326;
    *(uint64_t*)0x7fff001fe950 = v3638;

    // 0x1407d3fa9: mov qword ptr [rbp - 0x4d8], rsi
    *(uint8_t*)0x7fff001fe95f = t327;
    *(uint8_t*)0x7fff001fe95e = t328;
    *(uint8_t*)0x7fff001fe95d = t329;
    *(uint8_t*)0x7fff001fe95c = t330;
    *(uint8_t*)0x7fff001fe95b = t331;
    *(uint8_t*)0x7fff001fe95a = t332;
    *(uint8_t*)0x7fff001fe959 = t333;
    *(uint64_t*)0x7fff001fe958 = v3662;

    // 0x1407d3fb4: mov qword ptr [rbp - 0x3b8], rsi
    *(uint8_t*)0x7fff001fea7f = 0x5b;
    *(uint8_t*)0x7fff001fea7e = 0xbb;
    *(uint8_t*)0x7fff001fea7d = 0xff;
    *(uint8_t*)0x7fff001fea7c = 0x1c;
    *(uint8_t*)0x7fff001fea7b = 0x30;
    *(uint8_t*)0x7fff001fea7a = 0x33;
    *(uint8_t*)0x7fff001fea79 = 0x2;
    *(uint64_t*)0x7fff001fea78 = v3681;

    // 0x1407d3fc0: mov qword ptr [rbp - 0x4b0], rsi
    *(uint8_t*)0x7fff001fe987 = t334;
    *(uint8_t*)0x7fff001fe986 = t335;
    *(uint8_t*)0x7fff001fe985 = t336;
    *(uint8_t*)0x7fff001fe984 = t337;
    *(uint8_t*)0x7fff001fe983 = t338;
    *(uint8_t*)0x7fff001fe982 = t339;
    *(uint8_t*)0x7fff001fe981 = t340;
    *(uint64_t*)0x7fff001fe980 = v3694;

    // 0x1407d3fcc: mov qword ptr [rbp - 0x4b8], rsi
    *(uint8_t*)0x7fff001fe97f = t341;
    *(uint8_t*)0x7fff001fe97e = t342;
    *(uint8_t*)0x7fff001fe97d = t343;
    *(uint8_t*)0x7fff001fe97c = t344;
    *(uint8_t*)0x7fff001fe97b = t345;
    *(uint8_t*)0x7fff001fe97a = t346;
    *(uint8_t*)0x7fff001fe979 = t347;
    *(uint64_t*)0x7fff001fe978 = v3707;

    // 0x1407d3fd8: mov qword ptr [rbp - 0x4c0], rsi
    *(uint8_t*)0x7fff001fe977 = 0x0;
    *(uint8_t*)0x7fff001fe976 = 0x0;
    *(uint8_t*)0x7fff001fe975 = 0x60;
    *(uint8_t*)0x7fff001fe974 = 0x0;
    *(uint8_t*)0x7fff001fe973 = 0x0;
    *(uint8_t*)0x7fff001fe972 = 0x0;
    *(uint8_t*)0x7fff001fe971 = 0x4;
    *(uint64_t*)0x7fff001fe970 = v3720;

    // 0x1407d3fe4: mov qword ptr [rbp - 0x2d8], rsi
    *(uint8_t*)0x7fff001feb5f = t348;
    *(uint8_t*)0x7fff001feb5e = t349;
    *(uint8_t*)0x7fff001feb5d = t350;
    *(uint8_t*)0x7fff001feb5c = t351;
    *(uint8_t*)0x7fff001feb5b = t352;
    *(uint8_t*)0x7fff001feb5a = t353;
    *(uint8_t*)0x7fff001feb59 = t354;
    *(uint64_t*)0x7fff001feb58 = v3733;

    // 0x1407d3ff3: mov qword ptr [rbp - 0x500], rsi
    *(uint8_t*)0x7fff001fe937 = 0x0;
    *(uint8_t*)0x7fff001fe936 = 0x0;
    *(uint8_t*)0x7fff001fe935 = 0x0;
    *(uint8_t*)0x7fff001fe934 = 0x1;
    *(uint8_t*)0x7fff001fe933 = 0x40;
    *(uint8_t*)0x7fff001fe932 = 0x0;
    *(uint8_t*)0x7fff001fe931 = 0x3d;
    *(uint64_t*)0x7fff001fe930 = v3746;

    // 0x1407d4002: mov qword ptr [rbp - 0x4c8], rsi
    *(uint8_t*)0x7fff001fe96f = t355;
    *(uint8_t*)0x7fff001fe96e = t356;
    *(uint8_t*)0x7fff001fe96d = t357;
    *(uint8_t*)0x7fff001fe96c = t358;
    *(uint8_t*)0x7fff001fe96b = t359;
    *(uint8_t*)0x7fff001fe96a = t360;
    *(uint8_t*)0x7fff001fe969 = t361;
    *(uint64_t*)0x7fff001fe968 = v3759;

    // 0x1407d4011: mov qword ptr [rbp - 0x4e8], rsi
    *(uint8_t*)0x7fff001fe94f = t362;
    *(uint8_t*)0x7fff001fe94e = t363;
    *(uint8_t*)0x7fff001fe94d = t364;
    *(uint8_t*)0x7fff001fe94c = t365;
    *(uint8_t*)0x7fff001fe94b = t366;
    *(uint8_t*)0x7fff001fe94a = t367;
    *(uint8_t*)0x7fff001fe949 = t368;
    *(uint64_t*)0x7fff001fe948 = v3772;

    // 0x1407d407e: mov qword ptr [rbp - 0xe0], rax
    *(uint64_t*)0x7fff001fed50 = v3868;

    // 0x1407d4092: mov qword ptr [rbp - 0x308], r8
    *(uint8_t*)0x7fff001feb2f = 0xfd;
    *(uint8_t*)0x7fff001feb2e = 0xe0;
    *(uint8_t*)0x7fff001feb2d = 0x4;
    *(uint8_t*)0x7fff001feb2c = 0xdf;
    *(uint8_t*)0x7fff001feb2b = 0x4a;
    *(uint8_t*)0x7fff001feb2a = 0x3e;
    *(uint8_t*)0x7fff001feb29 = 0x71;
    *(uint64_t*)0x7fff001feb28 = v3791;

    // 0x1407d40b7: mov qword ptr [rbp - 0x4d0], r15
    *(uint8_t*)0x7fff001fe967 = 0x0;
    *(uint8_t*)0x7fff001fe966 = 0x0;
    *(uint8_t*)0x7fff001fe965 = 0x7f;
    *(uint8_t*)0x7fff001fe964 = 0xff;
    *(uint8_t*)0x7fff001fe963 = 0x0;
    *(uint8_t*)0x7fff001fe962 = 0x1f;
    *(uint8_t*)0x7fff001fe961 = 0xf0;
    *(uint64_t*)0x7fff001fe960 = v3281;

    // 0x1407d40d6: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v3974;

    // 0x1407d412e: mov qword ptr [rbp - 0xe8], rdx
    *(uint64_t*)0x7fff001fed48 = v4081;

    // 0x1407d4147: mov qword ptr [rbp - 0x38], r9
    *(uint64_t*)0x7fff001fedf8 = v3787;

    // 0x1407d4156: mov qword ptr [rbp - 0x70], r13
    *(uint64_t*)0x7fff001fedc0 = v4128;

    // 0x1407d416d: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v4179;

    // 0x1407d4175: mov dword ptr [rbp - 0x10], ecx
    *(uint32_t*)0x7fff001fee20 = 0x0;

    // 0x1407d417f: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v4215;

    // 0x1407d4189: mov qword ptr [rbp - 0x100], r12
    *(uint64_t*)0x7fff001fed30 = v4235;

    // 0x1407d41a5: cmp eax, edx
    *(bytes<0>*)<sym> = 0xc0001000;

    // 0x1407d41bb: cmp edi, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407d41c0: mov qword ptr [rbp - 0xd8], r14
    *(uint64_t*)0x7fff001fed58 = v4137;

    // 0x1407d41d0: mov qword ptr [rbp - 0x88], r10
    *(uint64_t*)0x7fff001feda8 = v4102;

    // 0x1407d41e9: cmp ebx, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407d41f3: test ebx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407d41fc: mov dword ptr [rbp - 0x120], r9d
    *(uint32_t*)0x7fff001fed10 = 0x0;

    // 0x1407d4212: cmp esi, edi
    *(bytes<0>*)<sym> = 0xc0001000;

    // 0x1407d421e: mov qword ptr [rbp - 0x2e8], r8
    *(uint64_t*)0x7fff001feb48 = v4459;

    // 0x1407d4225: cmp r8d, edx
    *(bytes<0>*)<sym> = 0xc0001000;

    // 0x1407d4230: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v4487;

    // 0x1407d4239: mov qword ptr [rbp - 0x78], rsi
    *(uint64_t*)0x7fff001fedb8 = v4502;

    // 0x1407d4255: mov qword ptr [rbp - 0x1f0], r10
    *(uint64_t*)0x7fff001fec40 = v4564;

    // 0x1407d4267: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v4591;

    // 0x1407d426f: mov qword ptr [rbp - 0x2c8], rcx
    *(uint8_t*)0x7fff001feb6f = 0x0;
    *(uint8_t*)0x7fff001feb6e = 0x0;
    *(uint8_t*)0x7fff001feb6d = 0x0;
    *(uint8_t*)0x7fff001feb6c = 0x0;
    *(uint8_t*)0x7fff001feb6b = 0x0;
    *(uint8_t*)0x7fff001feb6a = 0x0;
    *(uint8_t*)0x7fff001feb69 = 0x0;
    *(uint64_t*)0x7fff001feb68 = v4609;

    // 0x1407d4278: mov qword ptr [rbp - 0x1d0], rdx
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x0;
    *(uint8_t*)0x7fff001fec64 = 0x0;
    *(uint8_t*)0x7fff001fec63 = 0x0;
    *(uint8_t*)0x7fff001fec62 = 0x0;
    *(uint8_t*)0x7fff001fec61 = 0x0;
    *(uint64_t*)0x7fff001fec60 = v4627;

    // 0x1407d428f: cmp dword ptr [rbp - 0x10], edi
    *(bytes<0>*)<sym> = 0xc0000001;

    // 0x1407d4298: mov qword ptr [rbp - 0x80], r11
    *(uint64_t*)0x7fff001fedb0 = v4290;

    // 0x1407d42b5: cmp ecx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407d42c1: test edx, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407d42d0: mov qword ptr [rbp - 0x1a0], rax
    *(uint64_t*)0x7fff001fec90 = v4750;

    // 0x1407d42df: cmp ebx, ecx
    *(bytes<0>*)<sym> = 0xc0000001;

    // 0x1407d42e7: mov qword ptr [rbp - 0x1b8], r9
    *(uint64_t*)0x7fff001fec78 = v4449;

    // 0x1407d42f3: mov qword ptr [rbp - 0x1a8], rax
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint64_t*)0x7fff001fec88 = v4808;

    // 0x1407d4308: mov qword ptr [rbp - 0x3b0], r8
    *(uint8_t*)0x7fff001fea87 = 0x0;
    *(uint8_t*)0x7fff001fea86 = 0x0;
    *(uint8_t*)0x7fff001fea85 = 0x0;
    *(uint8_t*)0x7fff001fea84 = 0x0;
    *(uint8_t*)0x7fff001fea83 = 0x0;
    *(uint8_t*)0x7fff001fea82 = 0x0;
    *(uint8_t*)0x7fff001fea81 = 0x0;
    *(uint64_t*)0x7fff001fea80 = v4832;

    // 0x1407d4316: mov dword ptr [rbp - 0x1e8], eax
    *(uint32_t*)0x7fff001fec48 = 0x0;

    // 0x1407d431c: cmp eax, edi
    *(bytes<0>*)<sym> = 0xc0000001;

    // 0x1407d4324: mov qword ptr [rbp - 0x28], r14
    *(uint64_t*)0x7fff001fee08 = v4879;

    // 0x1407d4328: mov qword ptr [rbp - 0x218], r15
    *(uint8_t*)0x7fff001fec1f = 0x0;
    *(uint8_t*)0x7fff001fec1e = 0x0;
    *(uint8_t*)0x7fff001fec1d = 0x0;
    *(uint8_t*)0x7fff001fec1c = 0x0;
    *(uint64_t*)0x7fff001fec18 = v4390;

    // 0x1407d4333: test edi, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407d434b: mov qword ptr [rbp - 0x1d8], r12
    *(uint64_t*)0x7fff001fec58 = v4732;

    // 0x1407d4361: cmp ebx, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407d4370: test ebx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407d4381: mov qword ptr [rbp - 0x1c0], rax
    *(uint64_t*)0x7fff001fec70 = v5019;

    // 0x1407d4394: mov qword ptr [rbp - 0x2d0], r8
    *(uint64_t*)0x7fff001feb60 = v5041;

    // 0x1407d43d7: mov qword ptr [rbp - 0x1f0], r8
    *(uint8_t*)0x7fff001fec47 = 0x0;
    *(uint8_t*)0x7fff001fec46 = 0x0;
    *(uint8_t*)0x7fff001fec45 = 0x0;
    *(uint8_t*)0x7fff001fec44 = 0x0;
    *(uint8_t*)0x7fff001fec43 = 0x0;
    *(uint8_t*)0x7fff001fec42 = 0x0;
    *(uint8_t*)0x7fff001fec41 = 0x0;
    *(uint64_t*)0x7fff001fec40 = v5112;

    // 0x1407d43f9: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v5146;

    // 0x1407d4431: mov qword ptr [rbp - 0x208], rsi
    *(uint64_t*)0x7fff001fec28 = v5232;

    // 0x1407d445c: cmp r9d, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407d446a: mov qword ptr [rbp - 0x108], rsi
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint64_t*)0x7fff001fed28 = v5286;

    // 0x1407d4496: mov qword ptr [rbp - 0x300], r8
    *(uint64_t*)0x7fff001feb30 = v5377;

    // 0x1407d44be: mov qword ptr [rbp - 0x1f8], r10
    *(uint64_t*)0x7fff001fec38 = v5305;

    // 0x1407d44c8: test edx, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407d44df: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v5478;

    // 0x1407d44f7: mov dword ptr [rbp - 0x180], eax
    *(uint32_t*)0x7fff001fecb0 = 0x0;

    // 0x1407d44fd: cmp eax, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407d450c: test eax, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407d453e: mov qword ptr [rbp - 0x4a8], r15
    *(uint8_t*)0x7fff001fe98f = 0x0;
    *(uint8_t*)0x7fff001fe98e = 0x0;
    *(uint8_t*)0x7fff001fe98d = 0x0;
    *(uint8_t*)0x7fff001fe98c = 0x0;
    *(uint8_t*)0x7fff001fe98b = 0x0;
    *(uint8_t*)0x7fff001fe98a = 0x0;
    *(uint8_t*)0x7fff001fe989 = 0x0;
    *(uint64_t*)0x7fff001fe988 = v5616;

    // 0x1407d4549: mov qword ptr [rbp - 0x1b0], rcx
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v5634;

    // 0x1407d4566: mov qword ptr [rbp - 0x310], r15
    *(uint8_t*)0x7fff001feb27 = 0x0;
    *(uint8_t*)0x7fff001feb26 = 0x0;
    *(uint8_t*)0x7fff001feb25 = 0x0;
    *(uint8_t*)0x7fff001feb24 = 0x0;
    *(uint8_t*)0x7fff001feb23 = 0x0;
    *(uint8_t*)0x7fff001feb22 = 0x0;
    *(uint8_t*)0x7fff001feb21 = 0x0;
    *(uint64_t*)0x7fff001feb20 = v5666;

    // 0x1407d4576: mov dword ptr [rbp - 0x228], edx
    *(uint32_t*)0x7fff001fec08 = 0x0;

    // 0x1407d459c: mov dword ptr [rbp - 0x210], eax
    *(uint32_t*)0x7fff001fec20 = 0x0;

    // 0x1407d45b8: mov dword ptr [rbp - 0x238], edi
    *(uint32_t*)0x7fff001febf8 = 0x0;

    // 0x1407d45c5: mov qword ptr [rbp - 0x2f8], rdi
    *(uint64_t*)0x7fff001feb38 = v5792;

    // 0x1407d45e0: cmp edx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407d45ee: cmp dword ptr [rbp - 0x2e8], r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407d45f9: mov qword ptr [rbp - 0x118], rcx
    *(uint64_t*)0x7fff001fed18 = v5722;

    // 0x1407d4608: cmp r10d, edx
    *(bytes<0>*)<sym> = 0xc0001000;

    // 0x1407d4618: cmp edx, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407d4621: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint64_t*)0x7fff001fed88 = v5939;

    // 0x1407d4638: mov qword ptr [rbp - 0x200], rax
    *(uint8_t*)0x7fff001fec37 = 0x0;
    *(uint8_t*)0x7fff001fec36 = 0x0;
    *(uint8_t*)0x7fff001fec35 = 0x0;
    *(uint8_t*)0x7fff001fec34 = 0x0;
    *(uint64_t*)0x7fff001fec30 = v5988;

    // 0x1407d4654: mov qword ptr [rbp - 0x130], rax
    *(uint64_t*)0x7fff001fed00 = v6034;

    // 0x1407d4665: mov qword ptr [rbp - 0x220], r11
    *(uint64_t*)0x7fff001fec10 = v6054;

    // 0x1407d466f: mov qword ptr [rbp - 0x158], r14
    *(uint64_t*)0x7fff001fecd8 = v5845;

    // 0x1407d4676: mov qword ptr [rbp - 0xa0], r15
    *(uint64_t*)0x7fff001fed90 = v5813;

    // 0x1407d468d: cmp r11d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407d4697: test r14d, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407d46a8: mov qword ptr [rbp - 0x150], rax
    *(uint64_t*)0x7fff001fece0 = v6151;

    // 0x1407d46b8: cmp r9d, r11d
    *(bytes<0>*)<sym> = 0xc0000001;

    // 0x1407d46c7: cmp dword ptr [rbp - 0x1e8], edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407d46d2: mov qword ptr [rbp - 0x110], rsi
    *(uint64_t*)0x7fff001fed20 = v5905;

    // 0x1407d46e5: mov qword ptr [rbp - 0x90], rdi
    *(uint64_t*)0x7fff001feda0 = v5862;

    // 0x1407d46f0: test r11d, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407d470b: test edx, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407d4766: mov qword ptr [rbp - 0x3a8], r8
    *(uint8_t*)0x7fff001fea8f = 0x0;
    *(uint8_t*)0x7fff001fea8e = 0x0;
    *(uint8_t*)0x7fff001fea8d = 0x0;
    *(uint8_t*)0x7fff001fea8c = 0x0;
    *(uint8_t*)0x7fff001fea8b = 0x0;
    *(uint8_t*)0x7fff001fea8a = 0x0;
    *(uint8_t*)0x7fff001fea89 = 0x0;
    *(uint64_t*)0x7fff001fea88 = v6391;

    // 0x1407d4788: mov dword ptr [rbp - 0x2b0], edx
    *(uint32_t*)0x7fff001feb80 = 0x0;

    // 0x1407d47a4: mov dword ptr [rbp - 0x230], edx
    *(uint32_t*)0x7fff001fec00 = 0x0;

    // 0x1407d47b3: mov qword ptr [rbp - 0x2b8], rdx
    *(uint8_t*)0x7fff001feb7f = 0x0;
    *(uint8_t*)0x7fff001feb7e = 0x0;
    *(uint8_t*)0x7fff001feb7d = 0x0;
    *(uint8_t*)0x7fff001feb7c = 0x0;
    *(uint8_t*)0x7fff001feb7b = 0x0;
    *(uint8_t*)0x7fff001feb7a = 0x0;
    *(uint8_t*)0x7fff001feb79 = 0x0;
    *(uint64_t*)0x7fff001feb78 = v6496;

    // 0x1407d47bc: cmp r10d, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407d47e3: mov qword ptr [rbp - 0x2a0], rsi
    *(uint8_t*)0x7fff001feb97 = 0x0;
    *(uint8_t*)0x7fff001feb96 = 0x0;
    *(uint8_t*)0x7fff001feb95 = 0x0;
    *(uint8_t*)0x7fff001feb94 = 0x0;
    *(uint8_t*)0x7fff001feb93 = 0x0;
    *(uint8_t*)0x7fff001feb92 = 0x0;
    *(uint8_t*)0x7fff001feb91 = 0x0;
    *(uint64_t*)0x7fff001feb90 = v6581;

    // 0x1407d47ea: cmp r9d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407d47fd: mov qword ptr [rbp - 0x298], rbx
    *(uint64_t*)0x7fff001feb98 = v6530;

    // 0x1407d4804: test r10d, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407d4839: mov qword ptr [rbp - 0x480], r11
    *(uint8_t*)0x7fff001fe9b7 = 0x0;
    *(uint8_t*)0x7fff001fe9b6 = 0x0;
    *(uint8_t*)0x7fff001fe9b5 = 0x0;
    *(uint8_t*)0x7fff001fe9b4 = 0x0;
    *(uint8_t*)0x7fff001fe9b3 = 0x0;
    *(uint8_t*)0x7fff001fe9b2 = 0x0;
    *(uint8_t*)0x7fff001fe9b1 = 0x0;
    *(uint64_t*)0x7fff001fe9b0 = v6716;

    // 0x1407d4843: mov qword ptr [rbp - 0x2a8], rax
    *(uint64_t*)0x7fff001feb88 = v6734;

    // 0x1407d485e: mov qword ptr [rbp - 0x3a0], rcx
    *(uint8_t*)0x7fff001fea97 = 0x0;
    *(uint8_t*)0x7fff001fea96 = 0x0;
    *(uint8_t*)0x7fff001fea95 = 0x0;
    *(uint8_t*)0x7fff001fea94 = 0x0;
    *(uint8_t*)0x7fff001fea93 = 0x0;
    *(uint8_t*)0x7fff001fea92 = 0x0;
    *(uint8_t*)0x7fff001fea91 = 0x0;
    *(uint64_t*)0x7fff001fea90 = v6771;

    // 0x1407d486f: mov qword ptr [rbp - 0x1c8], r13
    *(uint64_t*)0x7fff001fec68 = v6794;

    // 0x1407d488b: mov dword ptr [rbp - 0xb0], eax
    *(uint32_t*)0x7fff001fed80 = 0x3ffff000;

    // 0x1407d489d: mov qword ptr [rbp - 0xc0], rcx
    *(uint64_t*)0x7fff001fed70 = v6837;

    // 0x1407d48a7: mov dword ptr [rbp - 0x170], eax
    *(uint32_t*)0x7fff001fecc0 = 0x0;

    // 0x1407d48d1: cmp edx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407d48e5: cmp eax, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407d48f4: cmp ecx, edx
    *(bytes<0>*)<sym> = 0xc0001000;

    // 0x1407d48fd: test eax, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407d4918: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v7057;

    // 0x1407d4936: mov qword ptr [rbp - 0x1e8], rsi
    *(uint8_t*)0x7fff001fec4f = 0x0;
    *(uint8_t*)0x7fff001fec4e = 0x0;
    *(uint8_t*)0x7fff001fec4d = 0x0;
    *(uint8_t*)0x7fff001fec4c = 0x0;
    *(uint8_t*)0x7fff001fec4b = 0x0;
    *(uint8_t*)0x7fff001fec4a = 0x0;
    *(uint8_t*)0x7fff001fec49 = 0x0;
    *(uint64_t*)0x7fff001fec48 = v6896;

    // 0x1407d4940: mov qword ptr [rbp - 0x288], r11
    *(uint64_t*)0x7fff001feba8 = v6931;

    // 0x1407d494e: cmp esi, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407d495c: test r11d, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407d497a: cmp eax, esi
    *(bytes<0>*)<sym> = 0xc0000001;

    // 0x1407d497f: mov qword ptr [rbp - 0x260], r10
    *(uint8_t*)0x7fff001febd7 = 0x0;
    *(uint8_t*)0x7fff001febd6 = 0x0;
    *(uint8_t*)0x7fff001febd5 = 0x0;
    *(uint8_t*)0x7fff001febd4 = 0x0;
    *(uint8_t*)0x7fff001febd3 = 0x0;
    *(uint8_t*)0x7fff001febd2 = 0x0;
    *(uint8_t*)0x7fff001febd1 = 0x0;
    *(uint64_t*)0x7fff001febd0 = v6997;

    // 0x1407d4991: mov qword ptr [rbp - 0x278], r8
    *(uint64_t*)0x7fff001febb8 = v7013;

    // 0x1407d49b9: mov qword ptr [rbp - 0x280], r12
    *(uint64_t*)0x7fff001febb0 = v6965;

    // 0x1407d49c3: test ecx, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407d49d2: cmp eax, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407d49ec: mov qword ptr [rbp - 0x2d0], rax
    *(uint8_t*)0x7fff001feb67 = 0x0;
    *(uint8_t*)0x7fff001feb66 = 0x0;
    *(uint8_t*)0x7fff001feb65 = 0x0;
    *(uint8_t*)0x7fff001feb64 = 0x0;
    *(uint8_t*)0x7fff001feb63 = 0x0;
    *(uint8_t*)0x7fff001feb62 = 0x0;
    *(uint8_t*)0x7fff001feb61 = 0x0;
    *(uint64_t*)0x7fff001feb60 = v7376;

    // 0x1407d49fc: mov qword ptr [rbp - 0x1e0], r15
    *(uint8_t*)0x7fff001fec57 = 0x0;
    *(uint8_t*)0x7fff001fec56 = 0x0;
    *(uint8_t*)0x7fff001fec55 = 0x0;
    *(uint8_t*)0x7fff001fec54 = 0x0;
    *(uint64_t*)0x7fff001fec50 = v7103;

    // 0x1407d4a30: mov qword ptr [rbp - 0x390], r9
    *(uint8_t*)0x7fff001feaa7 = 0x0;
    *(uint8_t*)0x7fff001feaa6 = 0x0;
    *(uint8_t*)0x7fff001feaa5 = 0x0;
    *(uint8_t*)0x7fff001feaa4 = 0x0;
    *(uint8_t*)0x7fff001feaa3 = 0x0;
    *(uint8_t*)0x7fff001feaa2 = 0x0;
    *(uint8_t*)0x7fff001feaa1 = 0x0;
    *(uint64_t*)0x7fff001feaa0 = v7474;

    // 0x1407d4a42: mov qword ptr [rbp - 0x148], r9
    *(uint64_t*)0x7fff001fece8 = v7499;

    // 0x1407d4a6d: cmp dword ptr [rbp - 0x188], r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407d4aa3: test edi, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407d4ab1: cmp dword ptr [rbp - 0x180], ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407d4b01: mov qword ptr [rbp - 0x30], r9
    *(uint64_t*)0x7fff001fee00 = v7761;

    // 0x1407d4b17: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v7799;

    // 0x1407d4b1d: mov dword ptr [rbp - 0x108], edx
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint32_t*)0x7fff001fed28 = 0x0;

    // 0x1407d4b2e: mov qword ptr [rbp - 0xc8], rcx
    *(uint64_t*)0x7fff001fed68 = v7843;

    // 0x1407d4b57: mov qword ptr [rbp - 0x180], rsi
    *(uint64_t*)0x7fff001fecb0 = v7683;

    // 0x1407d4b81: mov qword ptr [rbp - 0x420], rcx
    *(uint8_t*)0x7fff001fea17 = 0x0;
    *(uint8_t*)0x7fff001fea16 = 0x0;
    *(uint8_t*)0x7fff001fea15 = 0x0;
    *(uint8_t*)0x7fff001fea14 = 0x0;
    *(uint8_t*)0x7fff001fea13 = 0x0;
    *(uint8_t*)0x7fff001fea12 = 0x0;
    *(uint8_t*)0x7fff001fea11 = 0x0;
    *(uint64_t*)0x7fff001fea10 = v7943;

    // 0x1407d4bbe: mov dword ptr [rbp - 0x188], ebx
    *(uint32_t*)0x7fff001feca8 = 0x0;

    // 0x1407d4bc9: mov qword ptr [rbp - 0x400], rdx
    *(uint8_t*)0x7fff001fea37 = 0x0;
    *(uint8_t*)0x7fff001fea36 = 0x0;
    *(uint8_t*)0x7fff001fea35 = 0x0;
    *(uint8_t*)0x7fff001fea34 = 0x0;
    *(uint8_t*)0x7fff001fea33 = 0x0;
    *(uint8_t*)0x7fff001fea32 = 0x0;
    *(uint8_t*)0x7fff001fea31 = 0x0;
    *(uint64_t*)0x7fff001fea30 = v8021;

    // 0x1407d4c22: mov dword ptr [rbp - 0x178], esi
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint32_t*)0x7fff001fecb8 = 0x0;

    // 0x1407d4c40: mov qword ptr [rbp - 0x3f8], rdx
    *(uint8_t*)0x7fff001fea3f = 0x0;
    *(uint8_t*)0x7fff001fea3e = 0x0;
    *(uint8_t*)0x7fff001fea3d = 0x0;
    *(uint8_t*)0x7fff001fea3c = 0x0;
    *(uint8_t*)0x7fff001fea3b = 0x0;
    *(uint8_t*)0x7fff001fea3a = 0x0;
    *(uint8_t*)0x7fff001fea39 = 0x0;
    *(uint64_t*)0x7fff001fea38 = v8178;

    // 0x1407d4cb7: mov dword ptr [rbp - 0x340], edi
    *(uint8_t*)0x7fff001feaf3 = 0x0;
    *(uint8_t*)0x7fff001feaf2 = 0x0;
    *(uint8_t*)0x7fff001feaf1 = 0x0;
    *(uint8_t*)0x7fff001feaf0 = 0x0;
    *(uint32_t*)0x7fff001feaf0 = 0x0;

    // 0x1407d4d07: mov qword ptr [rbp - 0xb0], r14
    *(uint64_t*)0x7fff001fed80 = v8217;

    // 0x1407d4d26: mov qword ptr [rbp - 0x470], rax
    *(uint8_t*)0x7fff001fe9c7 = 0x0;
    *(uint8_t*)0x7fff001fe9c6 = 0x0;
    *(uint8_t*)0x7fff001fe9c5 = 0x0;
    *(uint8_t*)0x7fff001fe9c4 = 0x0;
    *(uint8_t*)0x7fff001fe9c3 = 0x0;
    *(uint8_t*)0x7fff001fe9c2 = 0x0;
    *(uint8_t*)0x7fff001fe9c1 = 0x0;
    *(uint64_t*)0x7fff001fe9c0 = v8509;

    // 0x1407d4d3e: mov qword ptr [rbp - 0x148], rdi
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v8534;

    // 0x1407d4d83: mov dword ptr [rbp - 0x80], ebx
    *(uint32_t*)0x7fff001fedb0 = 0x0;

    // 0x1407d4d93: mov qword ptr [rbp - 0xc0], rdi
    *(uint64_t*)0x7fff001fed70 = v8646;

    // 0x1407d4d9d: mov dword ptr [rbp - 0xb8], ebx
    *(uint32_t*)0x7fff001fed78 = 0x0;

    // 0x1407d4db6: cmp r11d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407d4dc9: test r8d, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407d4de8: cmp ecx, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407d4e16: test r11d, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407d4e2a: test r15d, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407d4e5a: mov dword ptr [rbp - 0x98], r12d
    *(uint32_t*)0x7fff001fed98 = 0x0;

    // 0x1407d4fad: mov qword ptr [rbp - 0x78], rdi
    *(uint64_t*)0x7fff001fedb8 = v9367;

    // 0x1407d4fbf: mov qword ptr [rbp - 0x478], rdi
    *(uint8_t*)0x7fff001fe9bf = 0x0;
    *(uint8_t*)0x7fff001fe9be = 0x0;
    *(uint8_t*)0x7fff001fe9bd = 0x0;
    *(uint8_t*)0x7fff001fe9bc = 0x0;
    *(uint8_t*)0x7fff001fe9bb = 0x0;
    *(uint8_t*)0x7fff001fe9ba = 0x0;
    *(uint8_t*)0x7fff001fe9b9 = 0x0;
    *(uint64_t*)0x7fff001fe9b8 = v9387;

    // 0x1407d4fd6: mov qword ptr [rbp - 0x410], rdi
    *(uint8_t*)0x7fff001fea27 = 0x0;
    *(uint8_t*)0x7fff001fea26 = 0x0;
    *(uint8_t*)0x7fff001fea25 = 0x0;
    *(uint8_t*)0x7fff001fea24 = 0x0;
    *(uint8_t*)0x7fff001fea23 = 0x0;
    *(uint8_t*)0x7fff001fea22 = 0x0;
    *(uint8_t*)0x7fff001fea21 = 0x0;
    *(uint64_t*)0x7fff001fea20 = v9408;

    // 0x1407d4ff7: mov dword ptr [rbp - 0x34c], ebx
    *(uint8_t*)0x7fff001feae7 = 0x0;
    *(uint8_t*)0x7fff001feae6 = 0x0;
    *(uint8_t*)0x7fff001feae5 = 0x0;
    *(uint8_t*)0x7fff001feae4 = 0x0;
    *(uint32_t*)0x7fff001feae4 = 0x0;

    // 0x1407d5045: mov qword ptr [rbp - 0x418], r8
    *(uint8_t*)0x7fff001fea1f = 0x0;
    *(uint8_t*)0x7fff001fea1e = 0x0;
    *(uint8_t*)0x7fff001fea1d = 0x0;
    *(uint8_t*)0x7fff001fea1c = 0x0;
    *(uint8_t*)0x7fff001fea1b = 0x0;
    *(uint8_t*)0x7fff001fea1a = 0x0;
    *(uint8_t*)0x7fff001fea19 = 0x0;
    *(uint64_t*)0x7fff001fea18 = v9550;

    // 0x1407d50ad: mov qword ptr [rbp - 0x408], r9
    *(uint8_t*)0x7fff001fea2f = 0x0;
    *(uint8_t*)0x7fff001fea2e = 0x0;
    *(uint8_t*)0x7fff001fea2d = 0x0;
    *(uint8_t*)0x7fff001fea2c = 0x0;
    *(uint8_t*)0x7fff001fea2b = 0x0;
    *(uint8_t*)0x7fff001fea2a = 0x0;
    *(uint8_t*)0x7fff001fea29 = 0x0;
    *(uint64_t*)0x7fff001fea28 = v9645;

    // 0x1407d50f9: add qword ptr [rbp - 0x1c8], r11
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint64_t*)0x7fff001fec68 = v9391;

    // 0x1407d5119: mov qword ptr [rbp - 0x40], r12
    *(uint64_t*)0x7fff001fedf0 = v9807;

    // 0x1407d5126: mov dword ptr [rbp - 0x128], ecx
    *(uint32_t*)0x7fff001fed08 = 0x0;

    // 0x1407d512f: test ecx, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407d513e: test ebx, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407d5164: mov dword ptr [rbp - 0x348], eax
    *(uint8_t*)0x7fff001feaeb = 0x0;
    *(uint8_t*)0x7fff001feaea = 0x0;
    *(uint8_t*)0x7fff001feae9 = 0x0;
    *(uint8_t*)0x7fff001feae8 = 0x0;
    *(uint32_t*)0x7fff001feae8 = 0x0;

    // 0x1407d51be: mov dword ptr [rbp - 0x344], eax
    *(uint8_t*)0x7fff001feaef = 0x0;
    *(uint8_t*)0x7fff001feaee = 0x0;
    *(uint8_t*)0x7fff001feaed = 0x0;
    *(uint8_t*)0x7fff001feaec = 0x0;
    *(uint32_t*)0x7fff001feaec = 0x0;

    // 0x1407d5203: cmp r8d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407d5227: cmp ecx, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407d5231: test ebx, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407d53c4: mov qword ptr [rbp - 0x460], rdi
    *(uint8_t*)0x7fff001fe9d7 = 0x0;
    *(uint8_t*)0x7fff001fe9d6 = 0x0;
    *(uint8_t*)0x7fff001fe9d5 = 0x0;
    *(uint8_t*)0x7fff001fe9d4 = 0x0;
    *(uint8_t*)0x7fff001fe9d3 = 0x0;
    *(uint8_t*)0x7fff001fe9d2 = 0x0;
    *(uint8_t*)0x7fff001fe9d1 = 0x0;
    *(uint64_t*)0x7fff001fe9d0 = v10728;

    // 0x1407d545a: mov qword ptr [rbp - 0x468], r11
    *(uint8_t*)0x7fff001fe9cf = 0x0;
    *(uint8_t*)0x7fff001fe9ce = 0x0;
    *(uint8_t*)0x7fff001fe9cd = 0x0;
    *(uint8_t*)0x7fff001fe9cc = 0x0;
    *(uint8_t*)0x7fff001fe9cb = 0x0;
    *(uint8_t*)0x7fff001fe9ca = 0x0;
    *(uint8_t*)0x7fff001fe9c9 = 0x0;
    *(uint64_t*)0x7fff001fe9c8 = v10820;

    // 0x1407d54f5: test r8d, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407d550b: test r8d, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407d5535: cmp r10d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407d553e: test r9d, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407d55ef: mov qword ptr [rbp - 0x448], rcx
    *(uint8_t*)0x7fff001fe9ef = 0x0;
    *(uint8_t*)0x7fff001fe9ee = 0x0;
    *(uint8_t*)0x7fff001fe9ed = 0x0;
    *(uint8_t*)0x7fff001fe9ec = 0x0;
    *(uint8_t*)0x7fff001fe9eb = 0x0;
    *(uint8_t*)0x7fff001fe9ea = 0x0;
    *(uint8_t*)0x7fff001fe9e9 = 0x0;
    *(uint64_t*)0x7fff001fe9e8 = v11416;

    // 0x1407d5632: mov qword ptr [rbp - 0x450], rsi
    *(uint8_t*)0x7fff001fe9e7 = 0x0;
    *(uint8_t*)0x7fff001fe9e6 = 0x0;
    *(uint8_t*)0x7fff001fe9e5 = 0x0;
    *(uint8_t*)0x7fff001fe9e4 = 0x0;
    *(uint8_t*)0x7fff001fe9e3 = 0x0;
    *(uint8_t*)0x7fff001fe9e2 = 0x0;
    *(uint8_t*)0x7fff001fe9e1 = 0x0;
    *(uint64_t*)0x7fff001fe9e0 = v11496;

    // 0x1407d5656: mov qword ptr [rbp - 0x158], rdx
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v11542;

    // 0x1407d5661: mov qword ptr [rbp - 0x438], rdi
    *(uint8_t*)0x7fff001fe9ff = 0xea;
    *(uint8_t*)0x7fff001fe9fe = 0x9f;
    *(uint8_t*)0x7fff001fe9fd = 0x69;
    *(uint8_t*)0x7fff001fe9fc = 0x61;
    *(uint8_t*)0x7fff001fe9fb = 0x25;
    *(uint8_t*)0x7fff001fe9fa = 0x89;
    *(uint8_t*)0x7fff001fe9f9 = 0xb7;
    *(uint64_t*)0x7fff001fe9f8 = v11561;

    // 0x1407d56b1: mov qword ptr [rbp - 0x440], rsi
    *(uint8_t*)0x7fff001fe9f7 = 0x0;
    *(uint8_t*)0x7fff001fe9f6 = 0x0;
    *(uint8_t*)0x7fff001fe9f5 = 0x0;
    *(uint8_t*)0x7fff001fe9f4 = 0x0;
    *(uint8_t*)0x7fff001fe9f3 = 0x0;
    *(uint8_t*)0x7fff001fe9f2 = 0x0;
    *(uint8_t*)0x7fff001fe9f1 = 0x0;
    *(uint64_t*)0x7fff001fe9f0 = v11661;

    // 0x1407d56e6: mov qword ptr [rbp - 0x70], r10
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v11723;

    // 0x1407d56f4: mov qword ptr [rbp - 0x2c0], r8
    *(uint8_t*)0x7fff001feb77 = 0xc3;
    *(uint8_t*)0x7fff001feb76 = 0x71;
    *(uint8_t*)0x7fff001feb75 = 0xa6;
    *(uint8_t*)0x7fff001feb74 = 0xe9;
    *(uint8_t*)0x7fff001feb73 = 0x1f;
    *(uint8_t*)0x7fff001feb72 = 0x3b;
    *(uint8_t*)0x7fff001feb71 = 0x61;
    *(uint64_t*)0x7fff001feb70 = v11752;

    // 0x1407d5711: mov qword ptr [rbp - 0x430], rax
    *(uint8_t*)0x7fff001fea07 = 0x15;
    *(uint8_t*)0x7fff001fea06 = 0x60;
    *(uint8_t*)0x7fff001fea05 = 0x96;
    *(uint8_t*)0x7fff001fea04 = 0x9e;
    *(uint8_t*)0x7fff001fea03 = 0xda;
    *(uint8_t*)0x7fff001fea02 = 0x76;
    *(uint8_t*)0x7fff001fea01 = 0x48;
    *(uint64_t*)0x7fff001fea00 = v11782;

    // 0x1407d572c: mov qword ptr [rbp - 0x2a8], rcx
    *(uint8_t*)0x7fff001feb8f = 0x15;
    *(uint8_t*)0x7fff001feb8e = 0x60;
    *(uint8_t*)0x7fff001feb8d = 0x96;
    *(uint8_t*)0x7fff001feb8c = 0x9e;
    *(uint8_t*)0x7fff001feb8b = 0xda;
    *(uint8_t*)0x7fff001feb8a = 0x76;
    *(uint8_t*)0x7fff001feb89 = 0x48;
    *(uint64_t*)0x7fff001feb88 = v11815;

    // 0x1407d5743: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v11840;

    // 0x1407d57a2: mov qword ptr [rbp - 0xd0], rdi
    *(uint64_t*)0x7fff001fed60 = v11961;

    // 0x1407d57e3: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0xff;
    *(uint8_t*)0x7fff001fed7a = 0xff;
    *(uint8_t*)0x7fff001fed79 = 0xf0;
    *(uint64_t*)0x7fff001fed78 = v12013;

    // 0x1407d57f7: mov qword ptr [rbp - 0x10], r15
    *(uint64_t*)0x7fff001fee20 = v12047;

    // 0x1407d580a: mov qword ptr [rbp - 0xd8], r8
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x3;
    *(uint8_t*)0x7fff001fed5b = 0xff;
    *(uint8_t*)0x7fff001fed5a = 0xff;
    *(uint8_t*)0x7fff001fed59 = 0xff;
    *(uint64_t*)0x7fff001fed58 = v12084;

    // 0x1407d5816: mov dword ptr [rbp - 0x44], eax
    *(uint8_t*)0x7fff001fedef = 0x3f;
    *(uint8_t*)0x7fff001fedee = 0xff;
    *(uint8_t*)0x7fff001feded = 0xff;
    *(uint32_t*)0x7fff001fedec = 0x3fffffff;

    // 0x1407d5825: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0xff;
    *(uint8_t*)0x7fff001fed0a = 0xff;
    *(uint8_t*)0x7fff001fed09 = 0xff;
    *(uint64_t*)0x7fff001fed08 = v12122;

    // 0x1407d5833: mov qword ptr [rbp - 0x118], r12
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0xff;
    *(uint8_t*)0x7fff001fed1a = 0xff;
    *(uint8_t*)0x7fff001fed19 = 0xff;
    *(uint64_t*)0x7fff001fed18 = v12142;

    // 0x1407d5846: mov dword ptr [rbp - 0x90], r10d
    *(uint32_t*)0x7fff001feda0 = 0x3ffff000;

    // 0x1407d584d: cmp r10d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407d585d: mov qword ptr [rbp - 0x110], rdi
    *(uint8_t*)0x7fff001fed27 = 0xff;
    *(uint8_t*)0x7fff001fed26 = 0xff;
    *(uint8_t*)0x7fff001fed25 = 0xff;
    *(uint8_t*)0x7fff001fed24 = 0xff;
    *(uint8_t*)0x7fff001fed23 = 0xff;
    *(uint8_t*)0x7fff001fed22 = 0xff;
    *(uint8_t*)0x7fff001fed21 = 0xf0;
    *(uint64_t*)0x7fff001fed20 = v11990;

    // 0x1407d586c: cmp r10d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407d5876: mov qword ptr [rbp - 0x1d8], rsi
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x0;
    *(uint8_t*)0x7fff001fec5c = 0x0;
    *(uint8_t*)0x7fff001fec5b = 0x0;
    *(uint8_t*)0x7fff001fec5a = 0x0;
    *(uint8_t*)0x7fff001fec59 = 0x0;
    *(uint64_t*)0x7fff001fec58 = v12236;

    // 0x1407d588d: cmp esi, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407d5893: mov qword ptr [rbp - 0x288], rcx
    *(uint8_t*)0x7fff001febaf = 0x0;
    *(uint8_t*)0x7fff001febae = 0x0;
    *(uint8_t*)0x7fff001febad = 0x0;
    *(uint8_t*)0x7fff001febac = 0x0;
    *(uint8_t*)0x7fff001febab = 0x0;
    *(uint8_t*)0x7fff001febaa = 0x0;
    *(uint8_t*)0x7fff001feba9 = 0x0;
    *(uint64_t*)0x7fff001feba8 = v12293;

    // 0x1407d58a0: mov qword ptr [rbp - 0x458], r8
    *(uint8_t*)0x7fff001fe9df = 0x0;
    *(uint8_t*)0x7fff001fe9de = 0x0;
    *(uint8_t*)0x7fff001fe9dd = 0x0;
    *(uint8_t*)0x7fff001fe9dc = 0x0;
    *(uint8_t*)0x7fff001fe9db = 0x0;
    *(uint8_t*)0x7fff001fe9da = 0x0;
    *(uint8_t*)0x7fff001fe9d9 = 0x0;
    *(uint64_t*)0x7fff001fe9d8 = v12314;

    // 0x1407d58aa: cmp r8d, edi
    *(bytes<0>*)<sym> = 0xc0001000;

    // 0x1407d58c0: mov qword ptr [rbp - 0x188], rdi
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v12366;

    // 0x1407d58c9: cmp edi, edx
    *(bytes<0>*)<sym> = 0xc0001000;

    // 0x1407d58d1: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v12399;

    // 0x1407d58db: test esi, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407d58e6: mov dword ptr [rbp - 0x30], esi
    *(uint32_t*)0x7fff001fee00 = 0x1;

    // 0x1407d5912: mov qword ptr [rbp - 0xe8], r11
    *(uint64_t*)0x7fff001fed48 = v12516;

    // 0x1407d5920: mov dword ptr [rbp - 0x28], edx
    *(uint32_t*)0x7fff001fee08 = 0x0;

    // 0x1407d592e: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v12552;

    // 0x1407d5944: mov qword ptr [rbp - 0x78], rsi
    *(uint64_t*)0x7fff001fedb8 = v12583;

    // 0x1407d595a: mov qword ptr [rbp - 0x1b8], rbx
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint64_t*)0x7fff001fec78 = v12193;

    // 0x1407d5970: cmp r9d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407d597a: test r8d, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407d59a8: cmp r9d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407d59b3: test r9d, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407d59c6: mov qword ptr [rbp - 0x1c0], rcx
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint64_t*)0x7fff001fec70 = v12727;

    // 0x1407d59d3: mov qword ptr [rbp - 0x2b0], r11
    *(uint8_t*)0x7fff001feb87 = 0x0;
    *(uint8_t*)0x7fff001feb86 = 0x0;
    *(uint8_t*)0x7fff001feb85 = 0x0;
    *(uint8_t*)0x7fff001feb84 = 0x0;
    *(uint8_t*)0x7fff001feb83 = 0x0;
    *(uint8_t*)0x7fff001feb82 = 0x0;
    *(uint8_t*)0x7fff001feb81 = 0x0;
    *(uint64_t*)0x7fff001feb80 = v12753;

    // 0x1407d59e0: cmp r8d, ebx
    *(bytes<0>*)<sym> = 0xc0000001;

    // 0x1407d59eb: mov qword ptr [rbp - 0x290], r13
    *(uint8_t*)0x7fff001feba7 = 0x0;
    *(uint8_t*)0x7fff001feba6 = 0x0;
    *(uint8_t*)0x7fff001feba5 = 0x0;
    *(uint8_t*)0x7fff001feba4 = 0x0;
    *(uint8_t*)0x7fff001feba3 = 0x0;
    *(uint8_t*)0x7fff001feba2 = 0x0;
    *(uint8_t*)0x7fff001feba1 = 0x0;
    *(uint64_t*)0x7fff001feba0 = v12347;

    // 0x1407d59f4: test ebx, 0x3fffffff
    *(bytes<0>*)<sym> = 0x1;

    // 0x1407d5a11: mov byte ptr [rbp - 1], r15b
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x1407d5a1b: mov dword ptr [rbp - 0x33c], r14d
    *(uint8_t*)0x7fff001feaf7 = 0x0;
    *(uint8_t*)0x7fff001feaf6 = 0x0;
    *(uint8_t*)0x7fff001feaf5 = 0x0;
    *(uint8_t*)0x7fff001feaf4 = 0x0;
    *(uint32_t*)0x7fff001feaf4 = 0x0;

    // 0x1407d5a3d: mov qword ptr [rbp - 0x280], r15
    *(uint8_t*)0x7fff001febb7 = 0x0;
    *(uint8_t*)0x7fff001febb6 = 0x0;
    *(uint8_t*)0x7fff001febb5 = 0x0;
    *(uint8_t*)0x7fff001febb4 = 0x0;
    *(uint8_t*)0x7fff001febb3 = 0x0;
    *(uint8_t*)0x7fff001febb2 = 0x0;
    *(uint8_t*)0x7fff001febb1 = 0x0;
    *(uint64_t*)0x7fff001febb0 = v12914;

    // 0x1407d5a58: mov qword ptr [rbp - 0x150], r12
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v12944;

    // 0x1407d5a67: cmp eax, edi
    *(bytes<0>*)<sym> = 0xc0000001;

    // 0x1407d5a7b: test r8d, 0x3fffffff
    *(bytes<0>*)<sym> = 0x1;

    // 0x1407d5a8f: mov qword ptr [rbp - 0x60], rdx
    *(uint64_t*)0x7fff001fedd0 = v13019;

    // 0x1407d5a9e: test edi, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407d5aae: cmp ebx, dword ptr [rbp - 0x28]
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407d5ab9: mov byte ptr [rbp - 2], al
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x1407d5b16: mov qword ptr [rbp - 0xe8], rcx
    *(uint64_t*)0x7fff001fed48 = v13176;

    // 0x1407d5b70: mov qword ptr [rbp - 0x88], rsi
    *(uint64_t*)0x7fff001feda8 = v13292;

    // 0x1407d5b92: mov dword ptr [rbp - 0xc0], edi
    *(uint32_t*)0x7fff001fed70 = 0x0;

    // 0x1407d5b9a: cmp edi, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407d5ba2: test edi, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407d5bf8: mov qword ptr [rbp - 0x3f0], rcx
    *(uint8_t*)0x7fff001fea47 = 0x0;
    *(uint8_t*)0x7fff001fea46 = 0x0;
    *(uint8_t*)0x7fff001fea45 = 0x0;
    *(uint8_t*)0x7fff001fea44 = 0x0;
    *(uint8_t*)0x7fff001fea43 = 0x0;
    *(uint8_t*)0x7fff001fea42 = 0x0;
    *(uint8_t*)0x7fff001fea41 = 0x0;
    *(uint64_t*)0x7fff001fea40 = v13371;

    // 0x1407d5c01: test edi, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407d5c24: mov dword ptr [rbp - 0x1c8], r15d
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint32_t*)0x7fff001fec68 = 0x0;

    // 0x1407d5c35: cmp edi, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407d5c3d: mov byte ptr [rbp - 0x48], cl
    *(uint8_t*)0x7fff001fede8 = 0x0;

    // 0x1407d5c40: test edi, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407d5c5c: mov qword ptr [rbp - 0x300], rdx
    *(uint8_t*)0x7fff001feb37 = 0x0;
    *(uint8_t*)0x7fff001feb36 = 0x0;
    *(uint8_t*)0x7fff001feb35 = 0x0;
    *(uint8_t*)0x7fff001feb34 = 0x0;
    *(uint8_t*)0x7fff001feb33 = 0x0;
    *(uint8_t*)0x7fff001feb32 = 0x0;
    *(uint8_t*)0x7fff001feb31 = 0x0;
    *(uint64_t*)0x7fff001feb30 = v13637;

    // 0x1407d5c82: mov qword ptr [rbp - 0x170], r9
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v13692;

    // 0x1407d5c8c: mov qword ptr [rbp - 0x268], rax
    *(uint8_t*)0x7fff001febcf = 0x0;
    *(uint8_t*)0x7fff001febce = 0x0;
    *(uint8_t*)0x7fff001febcd = 0x0;
    *(uint8_t*)0x7fff001febcc = 0x0;
    *(uint8_t*)0x7fff001febcb = 0x0;
    *(uint8_t*)0x7fff001febca = 0x0;
    *(uint8_t*)0x7fff001febc9 = 0x0;
    *(uint64_t*)0x7fff001febc8 = v13710;

    // 0x1407d5c96: mov byte ptr [rbp - 0x49], bl
    *(uint8_t*)0x7fff001fede7 = 0x0;

    // 0x1407d5ca4: mov qword ptr [rbp - 0x278], r9
    *(uint8_t*)0x7fff001febbf = 0x0;
    *(uint8_t*)0x7fff001febbe = 0x0;
    *(uint8_t*)0x7fff001febbd = 0x0;
    *(uint8_t*)0x7fff001febbc = 0x0;
    *(uint8_t*)0x7fff001febbb = 0x0;
    *(uint8_t*)0x7fff001febba = 0x0;
    *(uint8_t*)0x7fff001febb9 = 0x0;
    *(uint64_t*)0x7fff001febb8 = v13742;

    // 0x1407d5cc5: mov dword ptr [rbp - 0x164], eax
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint32_t*)0x7fff001feccc = 0x0;

    // 0x1407d5cf3: cmp dword ptr [rbp - 0x228], ebx
    *(bytes<0>*)<sym> = 0xc0001000;

    // 0x1407d5d00: mov qword ptr [rbp - 0x120], r8
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0xff;
    *(uint8_t*)0x7fff001fed12 = 0xff;
    *(uint8_t*)0x7fff001fed11 = 0xf0;
    *(uint64_t*)0x7fff001fed10 = v13780;

    // 0x1407d5d17: cmp r8d, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407d5d21: mov qword ptr [rbp - 0x428], rcx
    *(uint8_t*)0x7fff001fea0f = 0x0;
    *(uint8_t*)0x7fff001fea0e = 0x0;
    *(uint8_t*)0x7fff001fea0d = 0x0;
    *(uint8_t*)0x7fff001fea0c = 0x0;
    *(uint8_t*)0x7fff001fea0b = 0x0;
    *(uint8_t*)0x7fff001fea0a = 0x0;
    *(uint8_t*)0x7fff001fea09 = 0x0;
    *(uint64_t*)0x7fff001fea08 = v13914;

    // 0x1407d5d2a: cmp ecx, ebx
    *(bytes<0>*)<sym> = 0xc0001000;

    // 0x1407d5d33: test r8d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407d5d54: mov qword ptr [rbp - 0x2f8], rcx
    *(uint8_t*)0x7fff001feb3f = 0x0;
    *(uint8_t*)0x7fff001feb3e = 0x0;
    *(uint8_t*)0x7fff001feb3d = 0x0;
    *(uint8_t*)0x7fff001feb3c = 0x0;
    *(uint8_t*)0x7fff001feb3b = 0x0;
    *(uint8_t*)0x7fff001feb3a = 0x0;
    *(uint8_t*)0x7fff001feb39 = 0x0;
    *(uint64_t*)0x7fff001feb38 = v14015;

    // 0x1407d5d65: mov qword ptr [rbp - 0x138], r15
    *(uint64_t*)0x7fff001fecf8 = v14043;

    // 0x1407d5d96: cmp dword ptr [rbp - 0x238], ebx
    *(bytes<0>*)<sym> = 0xc0000001;

    // 0x1407d5da3: test r9d, 0x3fffffff
    *(bytes<0>*)<sym> = 0x3fffffff;

    // 0x1407d5dc6: mov qword ptr [rbp - 0x180], rcx
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v14165;

    // 0x1407d5dd8: cmp r8d, ebx
    *(bytes<0>*)<sym> = 0xc0000001;

    // 0x1407d5de3: mov qword ptr [rbp - 0x1a0], rsi
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v13947;

    // 0x1407d5dec: test ebx, 0x3fffffff
    *(bytes<0>*)<sym> = 0x1;

    // 0x1407d5df9: mov qword ptr [rbp - 0x198], r13
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0xff;
    *(uint8_t*)0x7fff001fec9a = 0xff;
    *(uint8_t*)0x7fff001fec99 = 0xff;
    *(uint64_t*)0x7fff001fec98 = v13821;

    // 0x1407d5e03: mov qword ptr [rbp - 0x190], r12
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v13849;

    // 0x1407d5e1c: mov dword ptr [rbp - 0x244], r11d
    *(uint8_t*)0x7fff001febef = 0x0;
    *(uint8_t*)0x7fff001febee = 0x0;
    *(uint8_t*)0x7fff001febed = 0x0;
    *(uint8_t*)0x7fff001febec = 0x0;
    *(uint32_t*)0x7fff001febec = 0x0;

    // 0x1407d5e46: mov qword ptr [rbp - 0x388], rdx
    *(uint8_t*)0x7fff001feaaf = 0x0;
    *(uint8_t*)0x7fff001feaae = 0x0;
    *(uint8_t*)0x7fff001feaad = 0x0;
    *(uint8_t*)0x7fff001feaac = 0x0;
    *(uint8_t*)0x7fff001feaab = 0x0;
    *(uint8_t*)0x7fff001feaaa = 0x0;
    *(uint8_t*)0x7fff001feaa9 = 0x0;
    *(uint64_t*)0x7fff001feaa8 = v13904;

    // 0x1407d5e58: test r8d, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407d5e69: cmp ebx, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407d5e72: mov byte ptr [rbp - 4], al
    *(uint8_t*)0x7fff001fee2c = 0x0;

    // 0x1407d5ed0: mov qword ptr [rbp - 0x68], rsi
    *(uint64_t*)0x7fff001fedc8 = v14510;

    // 0x1407d5efe: mov qword ptr [rbp - 0x138], r15
    *(uint64_t*)0x7fff001fecf8 = v14501;

    // 0x1407d5f1c: mov dword ptr [rbp - 0x330], eax
    *(uint8_t*)0x7fff001feb03 = 0x0;
    *(uint8_t*)0x7fff001feb02 = 0x0;
    *(uint8_t*)0x7fff001feb01 = 0x0;
    *(uint8_t*)0x7fff001feb00 = 0x0;
    *(uint32_t*)0x7fff001feb00 = 0x0;

    // 0x1407d5f2d: cmp dword ptr [rbp - 0xc0], eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407d5f3f: mov qword ptr [rbp - 0x3d0], rsi
    *(uint8_t*)0x7fff001fea67 = 0x0;
    *(uint8_t*)0x7fff001fea66 = 0x0;
    *(uint8_t*)0x7fff001fea65 = 0x0;
    *(uint8_t*)0x7fff001fea64 = 0x0;
    *(uint8_t*)0x7fff001fea63 = 0x0;
    *(uint8_t*)0x7fff001fea62 = 0x0;
    *(uint8_t*)0x7fff001fea61 = 0x0;
    *(uint64_t*)0x7fff001fea60 = v14660;

    // 0x1407d5f6a: test eax, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407d5f77: cmp edi, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407d5f80: mov byte ptr [rbp - 0x47], al
    *(uint8_t*)0x7fff001fede9 = 0x0;

    // 0x1407d5fcb: mov qword ptr [rbp - 0x298], r9
    *(uint8_t*)0x7fff001feb9f = 0x0;
    *(uint8_t*)0x7fff001feb9e = 0x0;
    *(uint8_t*)0x7fff001feb9d = 0x0;
    *(uint8_t*)0x7fff001feb9c = 0x0;
    *(uint8_t*)0x7fff001feb9b = 0x0;
    *(uint8_t*)0x7fff001feb9a = 0x0;
    *(uint8_t*)0x7fff001feb99 = 0x0;
    *(uint64_t*)0x7fff001feb98 = v14861;

    // 0x1407d5ff4: mov qword ptr [rbp - 0x378], rcx
    *(uint8_t*)0x7fff001feabf = 0x0;
    *(uint8_t*)0x7fff001feabe = 0x0;
    *(uint8_t*)0x7fff001feabd = 0x0;
    *(uint8_t*)0x7fff001feabc = 0x0;
    *(uint8_t*)0x7fff001feabb = 0x0;
    *(uint8_t*)0x7fff001feaba = 0x0;
    *(uint8_t*)0x7fff001feab9 = 0x0;
    *(uint64_t*)0x7fff001feab8 = v14898;

    // 0x1407d600f: mov qword ptr [rbp - 0xd0], rax
    *(uint64_t*)0x7fff001fed60 = v14935;

    // 0x1407d6020: mov qword ptr [rbp - 0x270], rdx
    *(uint64_t*)0x7fff001febc0 = v14958;

    // 0x1407d603e: mov dword ptr [rbp - 0x334], r10d
    *(uint8_t*)0x7fff001feaff = 0xff;
    *(uint8_t*)0x7fff001feafe = 0xff;
    *(uint8_t*)0x7fff001feafd = 0xf0;
    *(uint8_t*)0x7fff001feafc = 0x0;
    *(uint32_t*)0x7fff001feafc = 0xfffff000;

    // 0x1407d6065: mov qword ptr [rbp - 0x258], rdi
    *(uint8_t*)0x7fff001febdf = 0xff;
    *(uint8_t*)0x7fff001febde = 0xff;
    *(uint8_t*)0x7fff001febdd = 0xff;
    *(uint8_t*)0x7fff001febdc = 0xff;
    *(uint64_t*)0x7fff001febd8 = v14890;

    // 0x1407d6083: mov qword ptr [rbp - 0x380], rdx
    *(uint8_t*)0x7fff001feab7 = 0x0;
    *(uint8_t*)0x7fff001feab6 = 0x0;
    *(uint8_t*)0x7fff001feab5 = 0x0;
    *(uint8_t*)0x7fff001feab4 = 0x0;
    *(uint8_t*)0x7fff001feab3 = 0x0;
    *(uint8_t*)0x7fff001feab2 = 0x0;
    *(uint8_t*)0x7fff001feab1 = 0x0;
    *(uint64_t*)0x7fff001feab0 = v15065;

    // 0x1407d6096: mov dword ptr [rbp - 0x250], ecx
    *(uint32_t*)0x7fff001febe0 = 0x0;

    // 0x1407d60a2: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v15102;

    // 0x1407d60ab: mov qword ptr [rbp - 0x3e0], rcx
    *(uint8_t*)0x7fff001fea57 = 0x0;
    *(uint8_t*)0x7fff001fea56 = 0x0;
    *(uint8_t*)0x7fff001fea55 = 0x0;
    *(uint8_t*)0x7fff001fea54 = 0x0;
    *(uint8_t*)0x7fff001fea53 = 0x0;
    *(uint8_t*)0x7fff001fea52 = 0x0;
    *(uint8_t*)0x7fff001fea51 = 0x0;
    *(uint64_t*)0x7fff001fea50 = v15119;

    // 0x1407d60c4: mov qword ptr [rbp - 0xa0], rdx
    *(uint64_t*)0x7fff001fed90 = v15153;

    // 0x1407d60ce: mov qword ptr [rbp - 0x3e8], rdx
    *(uint8_t*)0x7fff001fea4f = 0x0;
    *(uint8_t*)0x7fff001fea4e = 0x0;
    *(uint8_t*)0x7fff001fea4d = 0x0;
    *(uint8_t*)0x7fff001fea4c = 0x0;
    *(uint8_t*)0x7fff001fea4b = 0x0;
    *(uint8_t*)0x7fff001fea4a = 0x0;
    *(uint8_t*)0x7fff001fea49 = 0x0;
    *(uint64_t*)0x7fff001fea48 = v15168;

    // 0x1407d60e0: mov qword ptr [rbp - 0x3d8], rsi
    *(uint8_t*)0x7fff001fea5f = 0x0;
    *(uint8_t*)0x7fff001fea5e = 0x0;
    *(uint8_t*)0x7fff001fea5d = 0x0;
    *(uint8_t*)0x7fff001fea5c = 0x0;
    *(uint8_t*)0x7fff001fea5b = 0x0;
    *(uint8_t*)0x7fff001fea5a = 0x0;
    *(uint8_t*)0x7fff001fea59 = 0x0;
    *(uint64_t*)0x7fff001fea58 = v15186;

    // 0x1407d60eb: mov dword ptr [rbp - 0x338], ecx
    *(uint8_t*)0x7fff001feafb = 0x0;
    *(uint8_t*)0x7fff001feafa = 0x0;
    *(uint8_t*)0x7fff001feaf9 = 0x0;
    *(uint8_t*)0x7fff001feaf8 = 0x0;
    *(uint32_t*)0x7fff001feaf8 = 0x0;

    // 0x1407d60fa: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v15233;

    // 0x1407d6110: mov qword ptr [rbp - 0x368], rcx
    *(uint8_t*)0x7fff001feacf = 0x0;
    *(uint8_t*)0x7fff001feace = 0x0;
    *(uint8_t*)0x7fff001feacd = 0x0;
    *(uint8_t*)0x7fff001feacc = 0x0;
    *(uint8_t*)0x7fff001feacb = 0xff;
    *(uint8_t*)0x7fff001feaca = 0xff;
    *(uint8_t*)0x7fff001feac9 = 0xff;
    *(uint64_t*)0x7fff001feac8 = v15257;

    // 0x1407d612c: cmp dword ptr [rbp - 0x90], edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407d613c: mov qword ptr [rbp - 0xc0], rdi
    *(uint64_t*)0x7fff001fed70 = v15329;

    // 0x1407d6148: mov dword ptr [rbp - 0x32c], ecx
    *(uint8_t*)0x7fff001feb07 = 0x0;
    *(uint8_t*)0x7fff001feb06 = 0x0;
    *(uint8_t*)0x7fff001feb05 = 0x0;
    *(uint8_t*)0x7fff001feb04 = 0x0;
    *(uint32_t*)0x7fff001feb04 = 0x0;

    // 0x1407d614e: cmp ecx, edx
    *(bytes<0>*)<sym> = 0xc0001000;

    // 0x1407d6158: mov qword ptr [rbp - 0x230], rcx
    *(uint8_t*)0x7fff001fec07 = 0x0;
    *(uint8_t*)0x7fff001fec06 = 0x0;
    *(uint8_t*)0x7fff001fec05 = 0x0;
    *(uint8_t*)0x7fff001fec04 = 0x0;
    *(uint8_t*)0x7fff001fec03 = 0x0;
    *(uint8_t*)0x7fff001fec02 = 0x0;
    *(uint8_t*)0x7fff001fec01 = 0x0;
    *(uint64_t*)0x7fff001fec00 = v15374;

    // 0x1407d6173: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v15401;

    // 0x1407d6182: test eax, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407d618a: mov qword ptr [rbp - 0x370], rcx
    *(uint8_t*)0x7fff001feac7 = 0x0;
    *(uint8_t*)0x7fff001feac6 = 0x0;
    *(uint8_t*)0x7fff001feac5 = 0x0;
    *(uint8_t*)0x7fff001feac4 = 0x0;
    *(uint8_t*)0x7fff001feac3 = 0x0;
    *(uint8_t*)0x7fff001feac2 = 0x0;
    *(uint8_t*)0x7fff001feac1 = 0x0;
    *(uint64_t*)0x7fff001feac0 = v15440;

    // 0x1407d61a3: mov dword ptr [rbp - 0x140], r13d
    *(uint32_t*)0x7fff001fecf0 = 0x0;

    // 0x1407d61b1: mov qword ptr [rbp - 0x220], rax
    *(uint8_t*)0x7fff001fec17 = 0x0;
    *(uint8_t*)0x7fff001fec16 = 0x0;
    *(uint8_t*)0x7fff001fec15 = 0x0;
    *(uint8_t*)0x7fff001fec14 = 0x0;
    *(uint8_t*)0x7fff001fec13 = 0x0;
    *(uint8_t*)0x7fff001fec12 = 0x0;
    *(uint8_t*)0x7fff001fec11 = 0x0;
    *(uint64_t*)0x7fff001fec10 = v15493;

    // 0x1407d61b8: mov qword ptr [rbp - 0x2f0], r15
    *(uint8_t*)0x7fff001feb47 = 0x0;
    *(uint8_t*)0x7fff001feb46 = 0x0;
    *(uint8_t*)0x7fff001feb45 = 0x0;
    *(uint8_t*)0x7fff001feb44 = 0x0;
    *(uint64_t*)0x7fff001feb40 = v15477;

    // 0x1407d61cc: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v15529;

    // 0x1407d61d9: mov dword ptr [rbp - 0x320], ebx
    *(uint8_t*)0x7fff001feb13 = 0x0;
    *(uint8_t*)0x7fff001feb12 = 0x0;
    *(uint8_t*)0x7fff001feb11 = 0x7f;
    *(uint8_t*)0x7fff001feb10 = 0xff;
    *(uint32_t*)0x7fff001feb10 = 0x7fff;

    // 0x1407d61e3: mov dword ptr [rbp - 0x324], r13d
    *(uint8_t*)0x7fff001feb0f = 0x0;
    *(uint8_t*)0x7fff001feb0e = 0x0;
    *(uint8_t*)0x7fff001feb0d = 0x0;
    *(uint8_t*)0x7fff001feb0c = 0x0;
    *(uint32_t*)0x7fff001feb0c = 0x0;

    // 0x1407d61f0: mov qword ptr [rbp - 0x1f8], rax
    *(uint8_t*)0x7fff001fec3f = 0x0;
    *(uint8_t*)0x7fff001fec3e = 0x0;
    *(uint8_t*)0x7fff001fec3d = 0x0;
    *(uint8_t*)0x7fff001fec3c = 0x0;
    *(uint8_t*)0x7fff001fec3b = 0x0;
    *(uint8_t*)0x7fff001fec3a = 0x0;
    *(uint8_t*)0x7fff001fec39 = 0x0;
    *(uint64_t*)0x7fff001fec38 = v15582;

    // 0x1407d6207: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v15616;

    // 0x1407d6218: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v15644;

    // 0x1407d6226: cmp dword ptr [rbp - 0x380], eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407d622f: mov dword ptr [rbp - 0x200], ecx
    *(uint8_t*)0x7fff001fec33 = 0x0;
    *(uint8_t*)0x7fff001fec32 = 0x0;
    *(uint8_t*)0x7fff001fec31 = 0x0;
    *(uint32_t*)0x7fff001fec30 = 0x0;

    // 0x1407d6248: mov dword ptr [rbp - 0x318], r15d
    *(uint8_t*)0x7fff001feb1b = 0x0;
    *(uint8_t*)0x7fff001feb1a = 0x0;
    *(uint8_t*)0x7fff001feb19 = 0x0;
    *(uint8_t*)0x7fff001feb18 = 0x0;
    *(uint32_t*)0x7fff001feb18 = 0x0;

    // 0x1407d6253: mov qword ptr [rbp - 0x210], rdx
    *(uint8_t*)0x7fff001fec27 = 0x0;
    *(uint8_t*)0x7fff001fec26 = 0x0;
    *(uint8_t*)0x7fff001fec25 = 0x0;
    *(uint8_t*)0x7fff001fec24 = 0x0;
    *(uint8_t*)0x7fff001fec23 = 0x0;
    *(uint8_t*)0x7fff001fec22 = 0x0;
    *(uint8_t*)0x7fff001fec21 = 0x0;
    *(uint64_t*)0x7fff001fec20 = v15729;

    // 0x1407d6273: cmp ecx, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407d627a: mov dword ptr [rbp - 0x23c], esi
    *(uint8_t*)0x7fff001febf7 = 0x0;
    *(uint8_t*)0x7fff001febf6 = 0x0;
    *(uint8_t*)0x7fff001febf5 = 0x0;
    *(uint8_t*)0x7fff001febf4 = 0x0;
    *(uint32_t*)0x7fff001febf4 = 0x0;

    // 0x1407d628d: mov qword ptr [rbp - 0x228], rsi
    *(uint8_t*)0x7fff001fec0f = 0x0;
    *(uint8_t*)0x7fff001fec0e = 0x0;
    *(uint8_t*)0x7fff001fec0d = 0x0;
    *(uint8_t*)0x7fff001fec0c = 0x0;
    *(uint8_t*)0x7fff001fec0b = 0x0;
    *(uint8_t*)0x7fff001fec0a = 0x0;
    *(uint8_t*)0x7fff001fec09 = 0x0;
    *(uint64_t*)0x7fff001fec08 = v15818;

    // 0x1407d62a0: mov dword ptr [rbp - 0x100], esi
    *(uint32_t*)0x7fff001fed30 = 0x0;

    // 0x1407d62b0: mov qword ptr [rbp - 0x238], rsi
    *(uint8_t*)0x7fff001febff = 0x0;
    *(uint8_t*)0x7fff001febfe = 0x0;
    *(uint8_t*)0x7fff001febfd = 0x0;
    *(uint8_t*)0x7fff001febfc = 0x0;
    *(uint8_t*)0x7fff001febfb = 0x0;
    *(uint8_t*)0x7fff001febfa = 0x0;
    *(uint8_t*)0x7fff001febf9 = 0x0;
    *(uint64_t*)0x7fff001febf8 = v15866;

    // 0x1407d62bc: cmp eax, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407d62c2: mov qword ptr [rbp - 0x208], rsi
    *(uint8_t*)0x7fff001fec2f = 0x0;
    *(uint8_t*)0x7fff001fec2e = 0x0;
    *(uint8_t*)0x7fff001fec2d = 0x0;
    *(uint8_t*)0x7fff001fec2c = 0x0;
    *(uint8_t*)0x7fff001fec2b = 0x0;
    *(uint8_t*)0x7fff001fec2a = 0x0;
    *(uint8_t*)0x7fff001fec29 = 0x0;
    *(uint64_t*)0x7fff001fec28 = v15907;

    // 0x1407d62cc: test ecx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407d62d6: mov dword ptr [rbp - 0x240], eax
    *(uint8_t*)0x7fff001febf3 = 0x0;
    *(uint8_t*)0x7fff001febf2 = 0x0;
    *(uint8_t*)0x7fff001febf1 = 0x0;
    *(uint8_t*)0x7fff001febf0 = 0x0;
    *(uint32_t*)0x7fff001febf0 = 0x0;

    // 0x1407d62df: mov qword ptr [rbp - 0x3c8], r12
    *(uint8_t*)0x7fff001fea6f = 0x0;
    *(uint8_t*)0x7fff001fea6e = 0x0;
    *(uint8_t*)0x7fff001fea6d = 0x0;
    *(uint8_t*)0x7fff001fea6c = 0x0;
    *(uint8_t*)0x7fff001fea6b = 0x0;
    *(uint8_t*)0x7fff001fea6a = 0x0;
    *(uint8_t*)0x7fff001fea69 = 0x0;
    *(uint64_t*)0x7fff001fea68 = v15946;

    // 0x1407d62f0: mov qword ptr [rbp - 0x38], r10
    *(uint64_t*)0x7fff001fedf8 = v15974;

    // 0x1407d62fe: mov dword ptr [rbp - 0x314], eax
    *(uint8_t*)0x7fff001feb1f = 0x0;
    *(uint8_t*)0x7fff001feb1e = 0x0;
    *(uint8_t*)0x7fff001feb1d = 0x0;
    *(uint8_t*)0x7fff001feb1c = 0x0;
    *(uint32_t*)0x7fff001feb1c = 0x0;

    // 0x1407d6313: mov qword ptr [rbp - 0x360], rcx
    *(uint8_t*)0x7fff001fead7 = 0x0;
    *(uint8_t*)0x7fff001fead6 = 0x0;
    *(uint8_t*)0x7fff001fead5 = 0x0;
    *(uint8_t*)0x7fff001fead4 = 0x0;
    *(uint8_t*)0x7fff001fead3 = 0x0;
    *(uint8_t*)0x7fff001fead2 = 0x0;
    *(uint8_t*)0x7fff001fead1 = 0x0;
    *(uint64_t*)0x7fff001fead0 = v16016;

    // 0x1407d6338: mov qword ptr [rbp - 0x3c0], r9
    *(uint8_t*)0x7fff001fea77 = 0x0;
    *(uint8_t*)0x7fff001fea76 = 0x0;
    *(uint8_t*)0x7fff001fea75 = 0x0;
    *(uint8_t*)0x7fff001fea74 = 0x0;
    *(uint8_t*)0x7fff001fea73 = 0x0;
    *(uint8_t*)0x7fff001fea72 = 0x0;
    *(uint8_t*)0x7fff001fea71 = 0x0;
    *(uint64_t*)0x7fff001fea70 = v15319;

    // 0x1407d6346: cmp dword ptr [rbp - 0x44], eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407d6351: test esi, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407d6363: mov byte ptr [rbp - 3], sil
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x1407d6381: mov dword ptr [rbp - 0x328], esi
    *(uint8_t*)0x7fff001feb0b = 0x0;
    *(uint8_t*)0x7fff001feb0a = 0x0;
    *(uint8_t*)0x7fff001feb09 = 0x0;
    *(uint8_t*)0x7fff001feb08 = 0x0;
    *(uint32_t*)0x7fff001feb08 = 0x0;

    // 0x1407d6387: cmp esi, eax
    *(bytes<0>*)<sym> = 0xc0000001;

    // 0x1407d6392: test eax, 0x3fffffff
    *(bytes<0>*)<sym> = 0x1;

    // 0x1407d639f: mov qword ptr [rbp - 0x358], rbx
    *(uint8_t*)0x7fff001feadf = 0x0;
    *(uint8_t*)0x7fff001feade = 0x0;
    *(uint8_t*)0x7fff001feadd = 0x0;
    *(uint8_t*)0x7fff001feadc = 0x0;
    *(uint8_t*)0x7fff001feadb = 0x0;
    *(uint8_t*)0x7fff001feada = 0x0;
    *(uint8_t*)0x7fff001fead9 = 0x0;
    *(uint64_t*)0x7fff001fead8 = v16214;

    // 0x1407d63b3: test r8d, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407d63c8: mov byte ptr [rbp - 0x46], dl
    *(uint8_t*)0x7fff001fedea = 0x0;

    // 0x1407d63db: mov dword ptr [rbp - 0x31c], edx
    *(uint8_t*)0x7fff001feb17 = 0x0;
    *(uint8_t*)0x7fff001feb16 = 0x0;
    *(uint8_t*)0x7fff001feb15 = 0x0;
    *(uint8_t*)0x7fff001feb14 = 0x0;
    *(uint32_t*)0x7fff001feb14 = 0x0;

    // 0x1407d644a: mov byte ptr [rbp - 0x45], sil
    *(uint8_t*)0x7fff001fedeb = 0x0;

    // 0x1407d645a: test r8d, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407d6468: cmp eax, dword ptr [rbp - 0x314]
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407d64d0: cmp esi, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407d6506: cmp esi, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407d6519: cmp ebx, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407d6528: cmp ebx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407d6541: mov qword ptr [rbp - 0x140], rbx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v16749;

    // 0x1407d6594: cmp esi, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407d65bd: cmp edx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407d65f2: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v16978;

    // 0x1407d6604: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v17000;

    // 0x1407d6629: mov dword ptr [rbp - 0xf0], eax
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint8_t*)0x7fff001fed40 = 0x0;
    *(uint32_t*)0x7fff001fed40 = 0x0;

    // 0x1407d6647: mov qword ptr [rbp - 0x100], r11
    *(uint64_t*)0x7fff001fed30 = v17089;

    // 0x1407d6668: cmp dword ptr [rbp - 0x32c], r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407d6676: mov dword ptr [rbp - 0x258], eax
    *(uint8_t*)0x7fff001febdb = 0x0;
    *(uint8_t*)0x7fff001febda = 0x0;
    *(uint8_t*)0x7fff001febd9 = 0x0;
    *(uint32_t*)0x7fff001febd8 = 0x0;

    // 0x1407d669b: test r10d, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407d66a7: cmp dword ptr [rbp - 0x328], eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407d66b4: mov qword ptr [rbp - 0x250], rcx
    *(uint8_t*)0x7fff001febe7 = 0x0;
    *(uint8_t*)0x7fff001febe6 = 0x0;
    *(uint8_t*)0x7fff001febe5 = 0x0;
    *(uint8_t*)0x7fff001febe4 = 0x0;
    *(uint8_t*)0x7fff001febe3 = 0x0;
    *(uint8_t*)0x7fff001febe2 = 0x0;
    *(uint8_t*)0x7fff001febe1 = 0x0;
    *(uint64_t*)0x7fff001febe0 = v17265;

    // 0x1407d66f9: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v17365;

    // 0x1407d6717: mov qword ptr [rbp - 0x60], r14
    *(uint64_t*)0x7fff001fedd0 = v17402;

    // 0x1407d6759: mov qword ptr [rbp - 0xc8], r14
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint64_t*)0x7fff001fed68 = v17504;

    // 0x1407d6772: mov dword ptr [rbp - 0x2f0], r8d
    *(uint8_t*)0x7fff001feb43 = 0x0;
    *(uint8_t*)0x7fff001feb42 = 0x0;
    *(uint8_t*)0x7fff001feb41 = 0x0;
    *(uint32_t*)0x7fff001feb40 = 0x0;

    // 0x1407d6798: mov qword ptr [rbp - 0xc0], r12
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v17588;

    // 0x1407d67bc: mov dword ptr [rbp - 0xf4], ecx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint32_t*)0x7fff001fed3c = 0x0;

    // 0x1407d683d: mov dword ptr [rbp - 0x218], esi
    *(uint8_t*)0x7fff001fec1b = 0x0;
    *(uint8_t*)0x7fff001fec1a = 0x0;
    *(uint8_t*)0x7fff001fec19 = 0x0;
    *(uint32_t*)0x7fff001fec18 = 0x0;

    // 0x1407d6855: mov qword ptr [rbp - 0x138], rsi
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v17771;

    // 0x1407d685c: add qword ptr [rbp - 0x100], rsi
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v17771;

    // 0x1407d688e: mov dword ptr [rbp - 0x1e0], r10d
    *(uint8_t*)0x7fff001fec53 = 0x0;
    *(uint8_t*)0x7fff001fec52 = 0x0;
    *(uint8_t*)0x7fff001fec51 = 0x0;
    *(uint32_t*)0x7fff001fec50 = 0x0;

    // 0x1407d6898: mov dword ptr [rbp - 0xc8], ecx
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint32_t*)0x7fff001fed68 = 0x0;

    // 0x1407d68a8: test eax, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407d68cd: mov dword ptr [rbp - 0xec], edx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint32_t*)0x7fff001fed44 = 0x0;

    // 0x1407d68d3: mov dword ptr [rbp - 0xa8], eax
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint32_t*)0x7fff001fed88 = 0x0;

    // 0x1407d68d9: test eax, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407d6924: mov byte ptr [rbp - 0x44], al
    *(uint8_t*)0x7fff001fedec = 0x0;

    // 0x1407d6aa1: mov qword ptr [rbp - 0x68], r14
    *(uint64_t*)0x7fff001fedc8 = v18622;

    // 0x1407d6acb: cmp edx, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407d6aed: cmp esi, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407d6afb: test eax, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407d6bc2: mov dword ptr [rbp - 0x1a8], edx
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint32_t*)0x7fff001fec88 = 0x0;

    // 0x1407d6cb5: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v19305;

    // 0x1407d6cc8: mov qword ptr [rbp - 0x30], r15
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v19327;

    // 0x1407d6dc1: add qword ptr [rbp - 0x270], r15
    *(uint8_t*)0x7fff001febc7 = 0x0;
    *(uint8_t*)0x7fff001febc6 = 0x0;
    *(uint8_t*)0x7fff001febc5 = 0x0;
    *(uint8_t*)0x7fff001febc4 = 0x0;
    *(uint8_t*)0x7fff001febc3 = 0x0;
    *(uint8_t*)0x7fff001febc2 = 0x0;
    *(uint8_t*)0x7fff001febc1 = 0x0;
    *(uint64_t*)0x7fff001febc0 = v19327;

    // 0x1407d6df2: mov dword ptr [rbp - 0x160], r13d
    *(uint32_t*)0x7fff001fecd0 = 0x0;

    // 0x1407d6e03: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v19713;

    // 0x1407d6e0d: test eax, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407d6e19: test r10d, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407d6ec5: cmp edx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407d6eea: cmp ecx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407d6ef2: test r10d, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407d70f5: mov qword ptr [rbp - 0xe8], rdi
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v20601;

    // 0x1407d719d: test edi, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407d71b5: test r15d, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407d71dd: cmp r11d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407d71e7: test r15d, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407d72a2: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v21271;

    // 0x1407d72ae: mov qword ptr [rbp - 0x80], r12
    *(uint8_t*)0x7fff001fedb7 = 0xea;
    *(uint8_t*)0x7fff001fedb6 = 0x9f;
    *(uint8_t*)0x7fff001fedb5 = 0x69;
    *(uint8_t*)0x7fff001fedb4 = 0x61;
    *(uint8_t*)0x7fff001fedb3 = 0x25;
    *(uint8_t*)0x7fff001fedb2 = 0x89;
    *(uint8_t*)0x7fff001fedb1 = 0xb7;
    *(uint64_t*)0x7fff001fedb0 = v21291;

    // 0x1407d72c1: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407d733d: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407d7382: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407d73c7: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407d7409: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407d744f: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407d750d: mov qword ptr [rbp - 0x20], r8
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v22008;

    // 0x1407d7597: mov qword ptr [rbp - 0x10], r14
    *(uint8_t*)0x7fff001fee27 = 0xcf;
    *(uint8_t*)0x7fff001fee26 = 0xab;
    *(uint8_t*)0x7fff001fee25 = 0x88;
    *(uint8_t*)0x7fff001fee24 = 0x78;
    *(uint8_t*)0x7fff001fee23 = 0x66;
    *(uint8_t*)0x7fff001fee22 = 0x12;
    *(uint8_t*)0x7fff001fee21 = 0xba;
    *(uint64_t*)0x7fff001fee20 = v22171;

    // 0x1407d7606: cmp r10, rcx
    *(bytes<0>*)<sym> = t369;

    // 0x1407d7632: and r8d, edx
    *(bytes<0>*)<sym> = t370;

    // 0x1407d7638: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001fedcf = t371;
    *(uint8_t*)0x7fff001fedce = t372;
    *(uint8_t*)0x7fff001fedcd = t373;
    *(uint8_t*)0x7fff001fedcc = t374;
    *(uint8_t*)0x7fff001fedcb = t375;
    *(uint8_t*)0x7fff001fedca = t376;
    *(uint8_t*)0x7fff001fedc9 = t377;
    *(uint64_t*)0x7fff001fedc8 = v22366;

    // 0x1407d7690: mov qword ptr [rbp - 0x60], r8
    *(uint8_t*)0x7fff001fedd7 = 0xef;
    *(uint8_t*)0x7fff001fedd6 = 0x6d;
    *(uint8_t*)0x7fff001fedd5 = 0x8d;
    *(uint8_t*)0x7fff001fedd4 = 0x58;
    *(uint8_t*)0x7fff001fedd3 = 0x7b;
    *(uint8_t*)0x7fff001fedd2 = 0x57;
    *(uint8_t*)0x7fff001fedd1 = 0x47;
    *(uint64_t*)0x7fff001fedd0 = v22467;

    // 0x1407d77d1: mov qword ptr [rbp - 0x28], r12
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v22806;

    // 0x1407d77e0: and ecx, r10d
    *(bytes<0>*)<sym> = t378;

    // 0x1407d7812: mov qword ptr [rbp - 0x160], rbx
    *(uint8_t*)0x7fff001fecd7 = t379;
    *(uint8_t*)0x7fff001fecd6 = t380;
    *(uint8_t*)0x7fff001fecd5 = t381;
    *(uint8_t*)0x7fff001fecd4 = t382;
    *(uint8_t*)0x7fff001fecd3 = t383;
    *(uint8_t*)0x7fff001fecd2 = t384;
    *(uint8_t*)0x7fff001fecd1 = t385;
    *(uint64_t*)0x7fff001fecd0 = v22918;

    // 0x1407d7874: mov qword ptr [rbp - 0xe0], r10
    *(uint8_t*)0x7fff001fed57 = t386;
    *(uint8_t*)0x7fff001fed56 = t387;
    *(uint8_t*)0x7fff001fed55 = t388;
    *(uint8_t*)0x7fff001fed54 = t389;
    *(uint8_t*)0x7fff001fed53 = t390;
    *(uint8_t*)0x7fff001fed52 = t391;
    *(uint8_t*)0x7fff001fed51 = t392;
    *(uint64_t*)0x7fff001fed50 = v22867;

    // 0x1407d787e: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t393;
    *(uint8_t*)0x7fff001fedae = t394;
    *(uint8_t*)0x7fff001fedad = t395;
    *(uint8_t*)0x7fff001fedac = t396;
    *(uint8_t*)0x7fff001fedab = t397;
    *(uint8_t*)0x7fff001fedaa = t398;
    *(uint8_t*)0x7fff001feda9 = t399;
    *(uint64_t*)0x7fff001feda8 = v23075;

    // 0x1407d7909: mov qword ptr [rbp - 0x130], rdi
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v23188;

    // 0x1407d7a21: mov qword ptr [rbp - 0x58], r8
    *(uint8_t*)0x7fff001feddf = t400;
    *(uint8_t*)0x7fff001fedde = t401;
    *(uint8_t*)0x7fff001feddd = t402;
    *(uint8_t*)0x7fff001feddc = t403;
    *(uint8_t*)0x7fff001feddb = t404;
    *(uint8_t*)0x7fff001fedda = t405;
    *(uint8_t*)0x7fff001fedd9 = t406;
    *(uint64_t*)0x7fff001fedd8 = v23382;

    // 0x1407d7a7f: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = t407;
    *(uint8_t*)0x7fff001fee46 = t408;
    *(uint8_t*)0x7fff001fee45 = t409;
    *(uint8_t*)0x7fff001fee44 = t410;
    *(uint8_t*)0x7fff001fee43 = t411;
    *(uint8_t*)0x7fff001fee42 = t412;
    *(uint8_t*)0x7fff001fee41 = t413;
    *(uint64_t*)0x7fff001fee40 = v23675;

    // 0x1407d7a83: mov qword ptr [r12 + 8], r14
    *(uint8_t*)0x7fff001fee4f = t414;
    *(uint8_t*)0x7fff001fee4e = t415;
    *(uint8_t*)0x7fff001fee4d = t416;
    *(uint8_t*)0x7fff001fee4c = t417;
    *(uint8_t*)0x7fff001fee4b = t418;
    *(uint8_t*)0x7fff001fee4a = t419;
    *(uint8_t*)0x7fff001fee49 = t420;
    *(uint64_t*)0x7fff001fee48 = v23392;

    // 0x1407d7a88: mov qword ptr [r12 + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t421;
    *(uint8_t*)0x7fff001fee76 = t422;
    *(uint8_t*)0x7fff001fee75 = t423;
    *(uint8_t*)0x7fff001fee74 = t424;
    *(uint8_t*)0x7fff001fee73 = t425;
    *(uint8_t*)0x7fff001fee72 = t426;
    *(uint8_t*)0x7fff001fee71 = t427;
    *(uint64_t*)0x7fff001fee70 = v23599;

    // 0x1407d7adc: mov qword ptr [rbp - 0x2d8], rax
    *(uint8_t*)0x7fff001feb5f = t428;
    *(uint8_t*)0x7fff001feb5e = t429;
    *(uint8_t*)0x7fff001feb5d = t430;
    *(uint8_t*)0x7fff001feb5c = t431;
    *(uint8_t*)0x7fff001feb5b = t432;
    *(uint8_t*)0x7fff001feb5a = t433;
    *(uint8_t*)0x7fff001feb59 = t434;
    *(uint64_t*)0x7fff001feb58 = v23762;

    // 0x1407d7b3c: mov qword ptr [rbp - 0x2e8], r11
    *(uint8_t*)0x7fff001feb4f = 0x0;
    *(uint8_t*)0x7fff001feb4e = 0x0;
    *(uint8_t*)0x7fff001feb4d = 0x0;
    *(uint8_t*)0x7fff001feb4c = 0x0;
    *(uint8_t*)0x7fff001feb4b = 0x0;
    *(uint8_t*)0x7fff001feb4a = 0x0;
    *(uint8_t*)0x7fff001feb49 = 0x0;
    *(uint64_t*)0x7fff001feb48 = v23849;

    // 0x1407d7b9e: mov qword ptr [rbp - 0x38], r9
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v23944;

    // 0x1407d7be0: mov qword ptr [r12 + 0x48], rdx
    *(uint8_t*)0x7fff001fee8f = t435;
    *(uint8_t*)0x7fff001fee8e = t436;
    *(uint8_t*)0x7fff001fee8d = t437;
    *(uint8_t*)0x7fff001fee8c = t438;
    *(uint8_t*)0x7fff001fee8b = t439;
    *(uint8_t*)0x7fff001fee8a = t440;
    *(uint8_t*)0x7fff001fee89 = t441;
    *(uint64_t*)0x7fff001fee88 = v24046;
```
