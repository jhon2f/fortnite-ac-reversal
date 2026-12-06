# Devirtualized pseudocode — chain driver_14041831e

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14041831e` |
| seed | `0x8331539f0b469323` |
| insns_emulated | `3981` |
| expected_insns | `1330` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x6fe6d8f5ea7477a4` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1217 |
| raw mem_writes | 6573 |
| stmts after lifting | 2696 |
| constant-only writes before fold | 1612 |
| constant-only writes after fold  | 1612 |
| byte-stores coalesced | 138 |
| stmts killed by DCE | 954 |
| CSE duplicate RHS avoided | 53 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.53 |

## Final register state (meta.final_regs)

```
   rax = 0x6fe6d8f5ea74636a
   rcx = 0x1b0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x6fe6d8f5ea7477a6
```

## CSE common sub-expressions

```
    t1 = (v2859 - v2949)
    t2 = (v3234 + v3073)
    t3 = (v3260 - v3241)
    t4 = (v3151 + v3262)
    t5 = (v4358 ^ v4354)
    t6 = (v4360 * v4354)
    t7 = (v4371 >> 0x3c)
    t8 = (v4380 >> 0x20)
    t9 = (v4382 >> (zext<64>(extract<7:0>(v4373)) & 0x3f))
   t10 = (v4389 ^ v4367)
   t11 = (v4405 ^ v4403)
   t12 = (v4407 * v4403)
   t13 = (v4418 >> 0x3c)
   t14 = (v4427 >> 0x20)
   t15 = (v4429 >> (zext<64>(extract<7:0>(v4420)) & 0x3f))
   t16 = (v4396 * v4354)
   t17 = (v4436 ^ v4414)
   t18 = (v4447 * v4403)
   t19 = (v4443 ^ v4454)
   t20 = (v4467 ^ v4465)
   t21 = (v4469 * v4465)
   t22 = (v4480 >> 0x3c)
   t23 = (v4489 >> 0x20)
   t24 = (v4491 >> (zext<64>(extract<7:0>(v4482)) & 0x3f))
   t25 = (v4505 ^ v4458)
   t26 = (v4498 ^ v4476)
   t27 = (v4514 * v4465)
   t28 = (v4521 ^ v4454)
   t29 = (v4543 ^ v4525)
   t30 = (v4545 | v4507)
   t31 = concat(0x0, ((v4576 == 1) ? 0x1 : 0x0))
   t32 = (v4582 ^ v4580)
   t33 = (v4584 * v4580)
   t34 = (v4595 >> 0x3c)
   t35 = (v4604 >> 0x20)
   t36 = (v4606 >> (zext<64>(extract<7:0>(v4597)) & 0x3f))
   t37 = (v4613 ^ v4591)
   t38 = (v4633 * v4580)
   t39 = (v4640 ^ v4454)
   t40 = concat(0x0, ((v4666 == 1) ? 0x1 : 0x0))
   t41 = zext<?>(v4670)
   t42 = (v4346 * v4671)
   t43 = (v4705 + v4556)
   t44 = (v4697 * v4671)
   t45 = (v4717 + v4556)
   t46 = (v4916 * v4671)
   t47 = (v4871 + v4924)
   t48 = (v5379 ^ v5375)
   t49 = (v5381 * v5375)
   t50 = (v5392 >> 0x3c)
   t51 = (v5401 >> 0x20)
   t52 = (v5403 >> (zext<64>(extract<7:0>(v5394)) & 0x3f))
   t53 = (v5410 ^ v5388)
   t54 = (v5427 * v5375)
   t55 = (v5440 ^ v5438)
   t56 = (v5442 * v5438)
   t57 = (v5453 >> 0x3c)
   t58 = (v5462 >> 0x20)
   t59 = (v5464 >> (zext<64>(extract<7:0>(v5455)) & 0x3f))
   t60 = (v5471 ^ v5449)
   t61 = (v5478 * v5438)
   t62 = (v5485 ^ v5434)
   t63 = (v5498 ^ v5496)
   t64 = (v5500 * v5496)
   t65 = (v5511 >> 0x3c)
   t66 = (v5520 >> 0x20)
   t67 = (v5522 >> (zext<64>(extract<7:0>(v5513)) & 0x3f))
   t68 = (v5536 + v5489)
   t69 = (v5529 ^ v5507)
   t70 = (v5546 * v5496)
   t71 = (v5553 ^ v5434)
   t72 = (v5566 ^ v5564)
   t73 = (v5568 * v5564)
   t74 = (v5579 >> 0x3c)
   t75 = (v5588 >> 0x20)
   t76 = (v5590 >> (zext<64>(extract<7:0>(v5581)) & 0x3f))
   t77 = (v5604 ^ v5557)
   t78 = (v5597 ^ v5575)
   t79 = (v5613 * v5564)
   t80 = (v5620 ^ v5434)
   t81 = (v5631 ^ v5624)
   t82 = (v5633 | v5606)
   t83 = concat(0x0, ((v5677 == 1) ? 0x1 : 0x0))
   t84 = (v5683 ^ v5681)
   t85 = (v5685 * v5681)
   t86 = (v5696 >> 0x3c)
   t87 = (v5705 >> 0x20)
   t88 = (v5707 >> (zext<64>(extract<7:0>(v5698)) & 0x3f))
   t89 = (v5714 ^ v5692)
   t90 = (v5721 * v5681)
   t91 = (v5728 ^ v5434)
   t92 = concat(0x0, ((v5747 == 1) ? 0x1 : 0x0))
   t93 = zext<?>(v5753)
   t94 = (v5538 * v5761)
   t95 = (v6011 - v5985)
   t96 = (v6229 - v6221)
   t97 = (v6281 + v6231)
   t98 = (v6636 - v6628)
   t99 = (v6701 + v6638)
  t100 = (v6790 - v6788)
  t101 = (v7110 - v7112)
  t102 = (v7140 ^ v7138)
  t103 = (v7142 * v7138)
  t104 = (v7153 >> 0x3c)
  t105 = (v7162 >> 0x20)
  t106 = (v7164 >> (zext<64>(extract<7:0>(v7155)) & 0x3f))
  t107 = (v7178 + v7130)
  t108 = (v7171 ^ v7149)
  t109 = (v7197 * v7138)
  t110 = (v7204 ^ v4454)
  t111 = (v7208 - v7112)
  t112 = (v7251 + v7243)
  t113 = (v6788 + v2831)
  t114 = (v7285 + v7277)
  t115 = (v7389 * v7382)
  t116 = (v7331 - v7391)
  t117 = (v7391 + v3241)
  t118 = (v7411 + v7403)
  t119 = (v7444 - v7446)
  t120 = (v7557 ^ v7553)
  t121 = (v7559 * v7553)
  t122 = (v7570 >> 0x3c)
  t123 = (v7579 >> 0x20)
  t124 = (v7581 >> (zext<64>(extract<7:0>(v7572)) & 0x3f))
  t125 = (v7588 ^ v7566)
  t126 = (v7602 * v7555)
  t127 = (v7610 * v7604)
  t128 = (v7604 ^ v7616)
  t129 = (v7618 * v7616)
  t130 = (v7629 >> 0x3c)
  t131 = (v7625 >> 0x20)
  t132 = (v7640 >> (zext<64>(extract<7:0>(v7633)) & 0x3f))
  t133 = (v7595 * v7553)
  t134 = (v7647 ^ v7631)
  t135 = (v7658 * v7616)
  t136 = (v7665 ^ v7654)
  t137 = (v7676 + v7612)
  t138 = (v7686 ^ v7669)
  t139 = (v7688 + v7612)
  t140 = (v7695 - v7732)
  t141 = (v7744 + v7736)
  t142 = (v7732 + v7606)
  t143 = (v7762 + v7754)
  t144 = zext<?>(v7797)
  t145 = zext<?>(v7802)
  t146 = zext<?>(v7810)
  t147 = zext<?>(v7813)
  t148 = (v7821 >> 0x1f)
  t149 = zext<?>(v7830)
  t150 = zext<?>(v7833)
  t151 = zext<?>(v7851)
  t152 = zext<?>(v7854)
  t153 = (v7855 << 0x1f)
  t154 = (v7814 | v7865)
  t155 = zext<?>(v7879)
  t156 = (v7887 >> 0x3e)
  t157 = zext<?>(v7904)
  t158 = concat(extract<63:8>(v7905), (extract<7:0>(v7889) + zext<?>(v7898)))
  t159 = zext<?>(v7916)
  t160 = (v7917 << 0x3e)
  t161 = (v7872 & v7926)
  t162 = (v7928 | v7919)
  t163 = (v7942 * v7935)
  t164 = (v7948 * v7935)
  t165 = (v7954 + v7950)
  t166 = (v7968 ^ v7669)
  t167 = (v7977 + v7970)
  t168 = zext<?>(v7987)
  t169 = (v7944 + v7964)
  t170 = zext<?>(v7998)
  t171 = (v8006 >> 0x1f)
  t172 = concat(0x0, (((~(v8024) & ~(v8028)) == 1) ? 0x1 : 0x0))
  t173 = zext<?>(v8032)
  t174 = zext<?>(v8041)
  t175 = (v8042 << 0x1f)
  t176 = (v7999 | v8052)
  t177 = (v7979 >> 0x3e)
  t178 = concat(extract<63:8>(v8066), (extract<7:0>(v8066) + extract<7:0>(v7889)))
  t179 = zext<?>(v8081)
  t180 = concat(extract<63:8>(v7889), (((~(v8091) & ~(v8095)) == 1) ? 0x1 : 0x0))
  t181 = concat(extract<63:8>(v8082), ((v8104 == 1) ? 0x1 : 0x0))
  t182 = concat(0x0, ((((~(v8024) & ~(v8028)) == 1) ? 0x1 : 0x0) & ((v8104 == 1) ? 0x1 : 0x0)))
  t183 = concat(0x0, (((((~(v8024) & ~(v8028)) == 1) ? 0x1 : 0x0) & ((v8104 == 1) ? 0x1 : 0x0)) | (((~(v8091) & ~(v8095)) == 1) ? 0x1 : 0x0)))
  t184 = concat(0x0, ((((((~(v8024) & ~(v8028)) == 1) ? 0x1 : 0x0) & ((v8104 == 1) ? 0x1 : 0x0)) | (((~(v8091) & ~(v8095)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v8066) + extract<7:0>(v7889))))
  t185 = (v8059 & v8130)
  t186 = (v8132 + v7950)
  t187 = zext<?>(v8148)
  t188 = (v8149 << 0x3e)
  t189 = (v8139 + v8151)
  t190 = (v8158 - v7964)
  t191 = -(v8450)
  t192 = (v8497 * v7382)
  t193 = (v8505 + v8495)
  t194 = (v8520 - v8505)
  t195 = (v8538 + v8530)
  t196 = -(v8571)
  t197 = (v8788 - v8786)
  t198 = (v8790 - v8779)
  t199 = (v8806 + v8798)
  t200 = (v8779 + v8786)
  t201 = (v8824 + v8816)
  t202 = (v9439 * v9441)
  t203 = (v9447 * v9441)
  t204 = (v9453 + v9449)
  t205 = (v9475 + v9467)
  t206 = (v9497 + v9489)
  t207 = (v9519 + v9511)
  t208 = (v9541 + v9533)
  t209 = (v9563 + v9555)
  t210 = (v9443 + v9372)
  t211 = (v9625 + v9119)
  t212 = (v9641 + v9633)
  t213 = extract<63:56>(v2048)
  t214 = extract<55:48>(v2048)
  t215 = extract<47:40>(v2048)
  t216 = extract<39:32>(v2048)
  t217 = extract<31:24>(v2048)
  t218 = extract<23:16>(v2048)
  t219 = extract<15:8>(v2048)
  t220 = extract<63:56>(v2050)
  t221 = extract<55:48>(v2050)
  t222 = extract<47:40>(v2050)
  t223 = extract<39:32>(v2050)
  t224 = extract<31:24>(v2050)
  t225 = extract<23:16>(v2050)
  t226 = extract<15:8>(v2050)
  t227 = extract<63:56>(v2054)
  t228 = extract<55:48>(v2054)
  t229 = extract<47:40>(v2054)
  t230 = extract<39:32>(v2054)
  t231 = extract<31:24>(v2054)
  t232 = extract<23:16>(v2054)
  t233 = extract<15:8>(v2054)
  t234 = extract<63:56>(v2058)
  t235 = extract<55:48>(v2058)
  t236 = extract<47:40>(v2058)
  t237 = extract<39:32>(v2058)
  t238 = extract<31:24>(v2058)
  t239 = extract<23:16>(v2058)
  t240 = extract<15:8>(v2058)
  t241 = extract<63:56>(v2056)
  t242 = extract<55:48>(v2056)
  t243 = extract<47:40>(v2056)
  t244 = extract<39:32>(v2056)
  t245 = extract<31:24>(v2056)
  t246 = extract<23:16>(v2056)
  t247 = extract<15:8>(v2056)
  t248 = extract<63:56>(v2051)
  t249 = extract<55:48>(v2051)
  t250 = extract<47:40>(v2051)
  t251 = extract<39:32>(v2051)
  t252 = extract<31:24>(v2051)
  t253 = extract<23:16>(v2051)
  t254 = extract<15:8>(v2051)
  t255 = extract<63:56>(v2053)
  t256 = extract<55:48>(v2053)
  t257 = extract<47:40>(v2053)
  t258 = extract<39:32>(v2053)
  t259 = extract<31:24>(v2053)
  t260 = extract<23:16>(v2053)
  t261 = extract<15:8>(v2053)
  t262 = extract<63:56>(v2055)
  t263 = extract<55:48>(v2055)
  t264 = extract<47:40>(v2055)
  t265 = extract<39:32>(v2055)
  t266 = extract<31:24>(v2055)
  t267 = extract<23:16>(v2055)
  t268 = extract<15:8>(v2055)
  t269 = extract<63:56>(v2057)
  t270 = extract<55:48>(v2057)
  t271 = extract<47:40>(v2057)
  t272 = extract<39:32>(v2057)
  t273 = extract<31:24>(v2057)
  t274 = extract<23:16>(v2057)
  t275 = extract<15:8>(v2057)
  t276 = extract<63:56>(v2403)
  t277 = extract<55:48>(v2403)
  t278 = extract<47:40>(v2403)
  t279 = extract<39:32>(v2403)
  t280 = extract<31:24>(v2403)
  t281 = extract<23:16>(v2403)
  t282 = extract<15:8>(v2403)
  t283 = extract<63:56>(v2059)
  t284 = extract<55:48>(v2059)
  t285 = extract<47:40>(v2059)
  t286 = extract<39:32>(v2059)
  t287 = extract<31:24>(v2059)
  t288 = extract<23:16>(v2059)
  t289 = extract<15:8>(v2059)
  t290 = extract<63:56>(v2049)
  t291 = extract<55:48>(v2049)
  t292 = extract<47:40>(v2049)
  t293 = extract<39:32>(v2049)
  t294 = extract<31:24>(v2049)
  t295 = extract<23:16>(v2049)
  t296 = extract<15:8>(v2049)
  t297 = extract<63:56>(v2844)
  t298 = extract<55:48>(v2844)
  t299 = extract<47:40>(v2844)
  t300 = extract<39:32>(v2844)
  t301 = extract<31:24>(v2844)
  t302 = extract<23:16>(v2844)
  t303 = extract<15:8>(v2844)
  t304 = extract<63:56>(v2859)
  t305 = extract<55:48>(v2859)
  t306 = extract<47:40>(v2859)
  t307 = extract<39:32>(v2859)
  t308 = extract<31:24>(v2859)
  t309 = extract<23:16>(v2859)
  t310 = extract<15:8>(v2859)
  t311 = extract<63:56>(v3008)
  t312 = extract<55:48>(v3008)
  t313 = extract<47:40>(v3008)
  t314 = extract<39:32>(v3008)
  t315 = extract<31:24>(v3008)
  t316 = extract<23:16>(v3008)
  t317 = extract<15:8>(v3008)
  t318 = extract<63:56>(v3047)
  t319 = extract<55:48>(v3047)
  t320 = extract<47:40>(v3047)
  t321 = extract<39:32>(v3047)
  t322 = extract<31:24>(v3047)
  t323 = extract<23:16>(v3047)
  t324 = extract<15:8>(v3047)
  t325 = extract<63:56>(v3060)
  t326 = extract<55:48>(v3060)
  t327 = extract<47:40>(v3060)
  t328 = extract<39:32>(v3060)
  t329 = extract<31:24>(v3060)
  t330 = extract<23:16>(v3060)
  t331 = extract<15:8>(v3060)
  t332 = extract<63:56>(v3073)
  t333 = extract<55:48>(v3073)
  t334 = extract<47:40>(v3073)
  t335 = extract<39:32>(v3073)
  t336 = extract<31:24>(v3073)
  t337 = extract<23:16>(v3073)
  t338 = extract<15:8>(v3073)
  t339 = extract<63:56>(v3086)
  t340 = extract<55:48>(v3086)
  t341 = extract<47:40>(v3086)
  t342 = extract<39:32>(v3086)
  t343 = extract<31:24>(v3086)
  t344 = extract<23:16>(v3086)
  t345 = extract<15:8>(v3086)
  t346 = extract<63:56>(v3099)
  t347 = extract<55:48>(v3099)
  t348 = extract<47:40>(v3099)
  t349 = extract<39:32>(v3099)
  t350 = extract<31:24>(v3099)
  t351 = extract<23:16>(v3099)
  t352 = extract<15:8>(v3099)
  t353 = extract<63:56>(v3241)
  t354 = extract<55:48>(v3241)
  t355 = extract<47:40>(v3241)
  t356 = extract<39:32>(v3241)
  t357 = extract<31:24>(v3241)
  t358 = extract<23:16>(v3241)
  t359 = extract<15:8>(v3241)
  t360 = extract<63:56>(v3262)
  t361 = extract<55:48>(v3262)
  t362 = extract<47:40>(v3262)
  t363 = extract<39:32>(v3262)
  t364 = extract<31:24>(v3262)
  t365 = extract<23:16>(v3262)
  t366 = extract<15:8>(v3262)
  t367 = extract<63:56>(v3281)
  t368 = extract<55:48>(v3281)
  t369 = extract<47:40>(v3281)
  t370 = extract<39:32>(v3281)
  t371 = extract<31:24>(v3281)
  t372 = extract<23:16>(v3281)
  t373 = extract<15:8>(v3281)
  t374 = extract<63:56>(v4454)
  t375 = extract<55:48>(v4454)
  t376 = extract<47:40>(v4454)
  t377 = extract<39:32>(v4454)
  t378 = extract<31:24>(v4454)
  t379 = extract<23:16>(v4454)
  t380 = extract<15:8>(v4454)
  t381 = (v4644 - v4651)
  t382 = (extract<31:0>(v4668) & extract<31:0>(v4578))
  t383 = extract<63:56>(v4671)
  t384 = extract<55:48>(v4671)
  t385 = extract<47:40>(v4671)
  t386 = extract<39:32>(v4671)
  t387 = extract<31:24>(v4670)
  t388 = extract<23:16>(v4670)
  t389 = extract<15:8>(v4670)
  t390 = (v5732 - v5739)
  t391 = (extract<31:0>(v5751) & extract<31:0>(v5679))
  t392 = extract<63:56>(v5754)
  t393 = extract<55:48>(v5754)
  t394 = extract<47:40>(v5754)
  t395 = extract<39:32>(v5754)
  t396 = extract<31:24>(v5753)
  t397 = extract<23:16>(v5753)
  t398 = extract<15:8>(v5753)
  t399 = extract<63:56>(v6628)
  t400 = extract<55:48>(v6628)
  t401 = extract<47:40>(v6628)
  t402 = extract<39:32>(v6628)
  t403 = extract<31:24>(v6628)
  t404 = extract<23:16>(v6628)
  t405 = extract<15:8>(v6628)
  t406 = extract<63:56>(v7312)
  t407 = extract<55:48>(v7312)
  t408 = extract<47:40>(v7312)
  t409 = extract<39:32>(v7312)
  t410 = extract<31:24>(v7312)
  t411 = extract<23:16>(v7312)
  t412 = extract<15:8>(v7312)
  t413 = extract<63:56>(v7425)
  t414 = extract<55:48>(v7425)
  t415 = extract<47:40>(v7425)
  t416 = extract<39:32>(v7425)
  t417 = extract<31:24>(v7425)
  t418 = extract<23:16>(v7425)
  t419 = extract<15:8>(v7425)
  t420 = extract<63:56>(v7471)
  t421 = extract<55:48>(v7471)
  t422 = extract<47:40>(v7471)
  t423 = extract<39:32>(v7471)
  t424 = extract<31:24>(v7471)
  t425 = extract<23:16>(v7471)
  t426 = extract<15:8>(v7471)
  t427 = extract<63:56>(v7776)
  t428 = extract<55:48>(v7776)
  t429 = extract<47:40>(v7776)
  t430 = extract<39:32>(v7776)
  t431 = extract<31:24>(v7776)
  t432 = extract<23:16>(v7776)
  t433 = extract<15:8>(v7776)
  t434 = extract<31:0>(v7795)
  t435 = (v7797 & 0x7fffffff)
  t436 = extract<31:0>((0x8 + v7795))
  t437 = (v7810 & 0x7fffffff)
  t438 = extract<31:0>(v7823)
  t439 = (v7830 & 0x7fffffff)
  t440 = (v7813 - v7802)
  t441 = (v7851 + zext<?>(v7845))
  t442 = (v7854 & 0x7fffffff)
  t443 = (v7879 - v7833)
  t444 = extract<31:0>(v7889)
  t445 = (extract<7:0>(v7889) + zext<?>(v7898))
  t446 = zext<?>(v7915)
  t447 = extract<31:0>((v7795 + v7979))
  t448 = (v7987 & 0x7fffffff)
  t449 = (v7802 - v7998)
  t450 = (extract<31:0>(v8008) + extract<31:0>(v8030))
  t451 = (extract<31:0>(v7823) + v8032)
  t452 = (v8041 & 0x7fffffff)
  t453 = (v7833 - v8081)
  t454 = (v8032 & 0x7fffffff)
  t455 = ((((((~(v8024) & ~(v8028)) == 1) ? 0x1 : 0x0) & ((v8104 == 1) ? 0x1 : 0x0)) | (((~(v8091) & ~(v8095)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v8066) + extract<7:0>(v7889)))
  t456 = zext<?>(v8147)
  t457 = extract<63:56>(v8472)
  t458 = extract<55:48>(v8472)
  t459 = extract<47:40>(v8472)
  t460 = extract<39:32>(v8472)
  t461 = extract<31:24>(v8472)
  t462 = extract<23:16>(v8472)
  t463 = extract<15:8>(v8472)
  t464 = extract<63:56>(v8552)
  t465 = extract<55:48>(v8552)
  t466 = extract<47:40>(v8552)
  t467 = extract<39:32>(v8552)
  t468 = extract<31:24>(v8552)
  t469 = extract<23:16>(v8552)
  t470 = extract<15:8>(v8552)
  t471 = extract<63:56>(v8587)
  t472 = extract<55:48>(v8587)
  t473 = extract<47:40>(v8587)
  t474 = extract<39:32>(v8587)
  t475 = extract<31:24>(v8587)
  t476 = extract<23:16>(v8587)
  t477 = extract<15:8>(v8587)
  t478 = extract<63:56>(v9119)
  t479 = extract<55:48>(v9119)
  t480 = extract<47:40>(v9119)
  t481 = extract<39:32>(v9119)
  t482 = extract<31:24>(v9119)
  t483 = extract<23:16>(v9119)
  t484 = extract<15:8>(v9119)
  t485 = extract<63:56>(v9132)
  t486 = extract<55:48>(v9132)
  t487 = extract<47:40>(v9132)
  t488 = extract<39:32>(v9132)
  t489 = extract<31:24>(v9132)
  t490 = extract<23:16>(v9132)
  t491 = extract<15:8>(v9132)
  t492 = extract<63:56>(v9145)
  t493 = extract<55:48>(v9145)
  t494 = extract<47:40>(v9145)
  t495 = extract<39:32>(v9145)
  t496 = extract<31:24>(v9145)
  t497 = extract<23:16>(v9145)
  t498 = extract<15:8>(v9145)
  t499 = extract<63:56>(v9171)
  t500 = extract<55:48>(v9171)
  t501 = extract<47:40>(v9171)
  t502 = extract<39:32>(v9171)
  t503 = extract<31:24>(v9171)
  t504 = extract<23:16>(v9171)
  t505 = extract<15:8>(v9171)
  t506 = extract<63:56>(v8180)
  t507 = extract<55:48>(v8180)
  t508 = extract<47:40>(v8180)
  t509 = extract<39:32>(v8180)
  t510 = extract<31:24>(v8180)
  t511 = extract<23:16>(v8180)
  t512 = extract<15:8>(v8180)
  t513 = extract<63:56>(v9195)
  t514 = extract<55:48>(v9195)
  t515 = extract<47:40>(v9195)
  t516 = extract<39:32>(v9195)
  t517 = extract<31:24>(v9195)
  t518 = extract<23:16>(v9195)
  t519 = extract<15:8>(v9195)
  t520 = extract<63:56>(v9208)
  t521 = extract<55:48>(v9208)
  t522 = extract<47:40>(v9208)
  t523 = extract<39:32>(v9208)
  t524 = extract<31:24>(v9208)
  t525 = extract<23:16>(v9208)
  t526 = extract<15:8>(v9208)
  t527 = extract<63:56>(v9221)
  t528 = extract<55:48>(v9221)
  t529 = extract<47:40>(v9221)
  t530 = extract<39:32>(v9221)
  t531 = extract<31:24>(v9221)
  t532 = extract<23:16>(v9221)
  t533 = extract<15:8>(v9221)
  t534 = extract<63:56>(v8838)
  t535 = extract<55:48>(v8838)
  t536 = extract<47:40>(v8838)
  t537 = extract<39:32>(v8838)
  t538 = extract<31:24>(v8838)
  t539 = extract<23:16>(v8838)
  t540 = extract<15:8>(v8838)
  t541 = extract<7:0>(v9711)
  t542 = (0x2 * extract<7:0>(v9711))
  t543 = (0x3 * extract<7:0>(v9711))
  t544 = (0x4 * extract<7:0>(v9711))
  t545 = (0x5 * extract<7:0>(v9711))
  t546 = (0x6 * extract<7:0>(v9711))
  t547 = (0x7 * extract<7:0>(v9711))
  t548 = (0x8 * extract<7:0>(v9711))
  t549 = (0x9 * extract<7:0>(v9711))
  t550 = (0xa * extract<7:0>(v9711))
  t551 = (0xb * extract<7:0>(v9711))
  t552 = (0xc * extract<7:0>(v9711))
  t553 = (0xd * extract<7:0>(v9711))
  t554 = (0xe * extract<7:0>(v9711))
  t555 = (0xf * extract<7:0>(v9711))
  t556 = (0x10 * extract<7:0>(v9711))
  t557 = (0x11 * extract<7:0>(v9711))
  t558 = (0x12 * extract<7:0>(v9711))
  t559 = (0x13 * extract<7:0>(v9711))
  t560 = (0x14 * extract<7:0>(v9711))
  t561 = (0x15 * extract<7:0>(v9711))
  t562 = (0x16 * extract<7:0>(v9711))
  t563 = (0x17 * extract<7:0>(v9711))
  t564 = (0x18 * extract<7:0>(v9711))
  t565 = (0x19 * extract<7:0>(v9711))
  t566 = (0x1a * extract<7:0>(v9711))
  t567 = (0x1b * extract<7:0>(v9711))
  t568 = (0x1c * extract<7:0>(v9711))
  t569 = (0x1d * extract<7:0>(v9711))
  t570 = (0x1e * extract<7:0>(v9711))
  t571 = (0x1f * extract<7:0>(v9711))
  t572 = (0x20 * extract<7:0>(v9711))
  t573 = (0x21 * extract<7:0>(v9711))
  t574 = (0x22 * extract<7:0>(v9711))
  t575 = (0x23 * extract<7:0>(v9711))
  t576 = (0x24 * extract<7:0>(v9711))
  t577 = (0x25 * extract<7:0>(v9711))
  t578 = (0x26 * extract<7:0>(v9711))
  t579 = (0x27 * extract<7:0>(v9711))
  t580 = (0x28 * extract<7:0>(v9711))
  t581 = (0x29 * extract<7:0>(v9711))
  t582 = (0x2a * extract<7:0>(v9711))
  t583 = (0x2b * extract<7:0>(v9711))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141d1f202: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141bc1559: mov rbp, rsp
    rbp = v2809;

    // 0x141bc1563: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x141bc156e: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x141bc157f: mov rdx, qword ptr [r12 + 0x88]
    rdx = v2058;

    // 0x141bc158e: mov r8, qword ptr [r12 + 0xf0]
    r8 = v2406;

    // 0x141bc1596: mov r13, qword ptr [r12 + 0x1b0]
    r13 = v2770;

    // 0x141bc15d2: mov rax, rsi
    rax = v2934;

    // 0x141bc15ed: mov r10, rdi
    r10 = v2857;

    // 0x141bc15f6: sub rdx, rsi
    rdx = t1;

    // 0x141bc1601: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2054;

    // 0x141bc160a: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x141bc1616: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x141bc1625: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x141bc1634: mov rcx, qword ptr [r12 + 0x100]
    rcx = v2055;

    // 0x141bc1643: mov r8, qword ptr [r12 + 0x120]
    r8 = v2057;

    // 0x141bc1652: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x141bc165e: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x141bc166d: mov rcx, qword ptr [r12 + 0x198]
    rcx = v2729;

    // 0x141bc167c: mov rcx, qword ptr [r12 + 0x1a0]
    rcx = v2742;

    // 0x141bc168b: mov rcx, qword ptr [r12 + 0x1a8]
    rcx = v2755;

    // 0x141bc1697: mov r14, qword ptr [r12 + 8]
    r14 = v2048;

    // 0x141bc16c6: mov rcx, rdx
    rcx = v3168;

    // 0x141bc16cf: mov rax, rcx
    rax = v3222;

    // 0x141bc16df: add rcx, r8
    rcx = t2;

    // 0x141bc16f3: sub rsi, rcx
    rsi = t3;

    // 0x141bc16fd: add r14, rsi
    r14 = t4;

    // 0x141bc170c: mov r13, r10
    r13 = v2973;

    // 0x141bc1738: mov r8, qword ptr [rbp - 0x70]
    r8 = v2872;

    // 0x141bc174d: mov rcx, r11
    rcx = v3153;

    // 0x141bc17d5: mov r10, qword ptr [rbp - 8]
    r10 = v3492;

    // 0x141bc17e5: mov rbx, qword ptr [rbp - 0x18]
    rbx = v3370;

    // 0x141bc181b: or rbx, r9
    rbx = v3748;

    // 0x141bc1840: mov rax, qword ptr [rbp - 0x70]
    rax = v2872;

    // 0x141bc184d: mov r15, qword ptr [rbp - 0x68]
    r15 = v2973;

    // 0x141bc18a5: mov r9, qword ptr [rbp - 8]
    r9 = v3492;

    // 0x141bc193b: mov r8, qword ptr [rbp - 8]
    r8 = v3957;

    // 0x141bc1984: mov r12, qword ptr [rbp - 0x18]
    r12 = v3755;

    // 0x141bc198b: or r12, rax
    r12 = v4288;

    // 0x141bc1995: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v3034;

    // 0x141bc19a9: mov r13, qword ptr [rbp - 0xc8]
    r13 = v2874;

    // 0x141bc19cd: mov r11, qword ptr [rbp - 0x38]
    r11 = v3008;

    // 0x141bc19d1: mov r9, r11
    r9 = v4356;

    // 0x141bc19d4: xor r9, rdi
    r9 = t5;

    // 0x141bc19d7: imul r9, rdi
    r9 = t6;

    // 0x141bc19db: mov rcx, r9
    rcx = v4367;

    // 0x141bc19de: shr rcx, 0x3c
    rcx = t7;

    // 0x141bc19e2: mov rsi, r9
    rsi = v4367;

    // 0x141bc19e5: shr rsi, 0x20
    rsi = t8;

    // 0x141bc19e9: shr rsi, cl
    rsi = t9;

    // 0x141bc19ec: xor rsi, r9
    rsi = t10;

    // 0x141bc19f9: mov r10, r11
    r10 = v4356;

    // 0x141bc19fc: xor r10, r9
    r10 = t11;

    // 0x141bc19ff: imul r10, r9
    r10 = t12;

    // 0x141bc1a03: mov rcx, r10
    rcx = v4414;

    // 0x141bc1a06: shr rcx, 0x3c
    rcx = t13;

    // 0x141bc1a0a: mov rbx, r10
    rbx = v4414;

    // 0x141bc1a0d: shr rbx, 0x20
    rbx = t14;

    // 0x141bc1a11: shr rbx, cl
    rbx = t15;

    // 0x141bc1a14: imul rsi, rdi
    rsi = t16;

    // 0x141bc1a18: xor rbx, r10
    rbx = t17;

    // 0x141bc1a1b: imul rbx, r9
    rbx = t18;

    // 0x141bc1a1f: xor rsi, rbx
    rsi = t19;

    // 0x141bc1a2c: mov r9, r11
    r9 = v4356;

    // 0x141bc1a2f: xor r9, rdi
    r9 = t20;

    // 0x141bc1a32: imul r9, rdi
    r9 = t21;

    // 0x141bc1a36: mov rcx, r9
    rcx = v4476;

    // 0x141bc1a39: shr rcx, 0x3c
    rcx = t22;

    // 0x141bc1a3d: mov r10, r9
    r10 = v4476;

    // 0x141bc1a40: shr r10, 0x20
    r10 = t23;

    // 0x141bc1a44: shr r10, cl
    r10 = t24;

    // 0x141bc1a51: xor rcx, rsi
    rcx = t25;

    // 0x141bc1a54: xor r10, r9
    r10 = t26;

    // 0x141bc1a57: imul r10, rdi
    r10 = t27;

    // 0x141bc1a5b: xor r10, rbx
    r10 = t28;

    // 0x141bc1a6c: xor r9, r10
    r9 = t29;

    // 0x141bc1a6f: mov rsi, r8
    rsi = v4313;

    // 0x141bc1a7e: or r9, rcx
    r9 = t30;

    // 0x141bc1a81: sete dil
    rdi = t31;

    // 0x141bc1a8f: mov r10, r11
    r10 = v4356;

    // 0x141bc1a92: xor r10, r9
    r10 = t32;

    // 0x141bc1a95: imul r10, r9
    r10 = t33;

    // 0x141bc1a99: mov rcx, r10
    rcx = v4591;

    // 0x141bc1a9c: shr rcx, 0x3c
    rcx = t34;

    // 0x141bc1aa0: mov r11, r10
    r11 = v4591;

    // 0x141bc1aa3: shr r11, 0x20
    r11 = t35;

    // 0x141bc1aa7: shr r11, cl
    r11 = t36;

    // 0x141bc1aaa: mov rcx, qword ptr [rbp - 0x50]
    rcx = v2993;

    // 0x141bc1ab2: xor r11, r10
    r11 = t37;

    // 0x141bc1ab5: imul r11, r9
    r11 = t38;

    // 0x141bc1ab9: xor r11, rbx
    r11 = t39;

    // 0x141bc1acc: sete r10b
    r10 = t40;

    // 0x141bc1ad0: and r10d, edi
    r10 = t41;

    // 0x141bc1af0: imul rax, r10
    rax = t42;

    // 0x141bc1af4: add rax, rsi
    rax = t43;

    // 0x141bc1af7: imul rdi, r10
    rdi = t44;

    // 0x141bc1aff: add rdi, rsi
    rdi = t45;

    // 0x141bc1b02: mov r11, qword ptr [rbp - 0x40]
    r11 = v2934;

    // 0x141bc1b3b: mov rcx, r14
    rcx = v4554;

    // 0x141bc1b3e: mov rax, qword ptr [rax + r14]
    rax = v4306;

    // 0x141bc1b46: mov rax, qword ptr [rdi + r14]
    rax = v4306;

    // 0x141bc1b52: mov rbx, rsi
    rbx = v4818;

    // 0x141bc1b63: mov rsi, qword ptr [rbp - 0x58]
    rsi = v3021;

    // 0x141bc1b70: mov rdi, rcx
    rdi = v4853;

    // 0x141bc1b79: mov rcx, rsi
    rcx = v4835;

    // 0x141bc1b9f: imul rsi, r10
    rsi = t46;

    // 0x141bc1ba3: add rax, rsi
    rax = t47;

    // 0x141bc1baa: sub rax, rdi
    rax = v4928;

    // 0x141bc1bad: add rdx, rdi
    rdx = v4881;

    // 0x141bc1bb4: add rdx, rax
    rdx = v4948;

    // 0x141bc1bc3: mov rdx, qword ptr [rbp - 0x70]
    rdx = v2872;

    // 0x141bc1bc7: mov r12, rdx
    r12 = v4981;

    // 0x141bc1bcd: mov r14, rdx
    r14 = v4981;

    // 0x141bc1bde: mov rcx, rsi
    rcx = v5008;

    // 0x141bc1bec: mov rax, r11
    rax = v5021;

    // 0x141bc1bfa: add rax, r9
    rax = v5034;

    // 0x141bc1bfd: mov r10, rax
    r10 = v5038;

    // 0x141bc1c00: add rax, rcx
    rax = v5014;

    // 0x141bc1c1d: mov rbx, rax
    rbx = v5048;

    // 0x141bc1c23: add rbx, rbx
    rbx = v5076;

    // 0x141bc1c26: add rax, rdi
    rax = v5072;

    // 0x141bc1c29: mov r8, rax
    r8 = v5091;

    // 0x141bc1c2c: sub rax, rbx
    rax = v5091;

    // 0x141bc1c76: mov rdx, rcx
    rdx = v5065;

    // 0x141bc1cdd: mov rbx, qword ptr [rbp - 0x60]
    rbx = v3086;

    // 0x141bc1ce1: mov r8, rbx
    r8 = v5377;

    // 0x141bc1ce4: xor r8, rdi
    r8 = t48;

    // 0x141bc1ce7: imul r8, rdi
    r8 = t49;

    // 0x141bc1ceb: mov rcx, r8
    rcx = v5388;

    // 0x141bc1cee: shr rcx, 0x3c
    rcx = t50;

    // 0x141bc1cf2: mov rax, r8
    rax = v5388;

    // 0x141bc1cf5: shr rax, 0x20
    rax = t51;

    // 0x141bc1cf9: shr rax, cl
    rax = t52;

    // 0x141bc1d09: xor rax, r8
    rax = t53;

    // 0x141bc1d0c: imul rax, rdi
    rax = t54;

    // 0x141bc1d1a: mov rdi, rbx
    rdi = v5377;

    // 0x141bc1d1d: xor rdi, rsi
    rdi = t55;

    // 0x141bc1d20: imul rdi, rsi
    rdi = t56;

    // 0x141bc1d24: mov rcx, rdi
    rcx = v5449;

    // 0x141bc1d27: shr rcx, 0x3c
    rcx = t57;

    // 0x141bc1d2b: mov r8, rdi
    r8 = v5449;

    // 0x141bc1d2e: shr r8, 0x20
    r8 = t58;

    // 0x141bc1d32: shr r8, cl
    r8 = t59;

    // 0x141bc1d35: xor r8, rdi
    r8 = t60;

    // 0x141bc1d38: imul r8, rsi
    r8 = t61;

    // 0x141bc1d3c: xor r8, rax
    r8 = t62;

    // 0x141bc1d49: mov r10, rbx
    r10 = v5377;

    // 0x141bc1d4c: xor r10, r9
    r10 = t63;

    // 0x141bc1d4f: imul r10, r9
    r10 = t64;

    // 0x141bc1d53: mov rcx, r10
    rcx = v5507;

    // 0x141bc1d56: shr rcx, 0x3c
    rcx = t65;

    // 0x141bc1d5a: mov rdi, r10
    rdi = v5507;

    // 0x141bc1d5d: shr rdi, 0x20
    rdi = t66;

    // 0x141bc1d61: shr rdi, cl
    rdi = t67;

    // 0x141bc1d6e: add rsi, r8
    rsi = t68;

    // 0x141bc1d71: xor rdi, r10
    rdi = t69;

    // 0x141bc1d74: imul rdi, r9
    rdi = t70;

    // 0x141bc1d78: xor rdi, rax
    rdi = t71;

    // 0x141bc1d85: mov r9, rbx
    r9 = v5377;

    // 0x141bc1d88: xor r9, r8
    r9 = t72;

    // 0x141bc1d8b: imul r9, r8
    r9 = t73;

    // 0x141bc1d8f: mov rcx, r9
    rcx = v5575;

    // 0x141bc1d92: shr rcx, 0x3c
    rcx = t74;

    // 0x141bc1d96: mov r10, r9
    r10 = v5575;

    // 0x141bc1d99: shr r10, 0x20
    r10 = t75;

    // 0x141bc1d9d: shr r10, cl
    r10 = t76;

    // 0x141bc1daa: xor rcx, rdi
    rcx = t77;

    // 0x141bc1dad: xor r10, r9
    r10 = t78;

    // 0x141bc1db0: imul r10, r8
    r10 = t79;

    // 0x141bc1db4: xor r10, rax
    r10 = t80;

    // 0x141bc1dc1: xor r8, r10
    r8 = t81;

    // 0x141bc1dc4: mov r12, qword ptr [rbp - 0x40]
    r12 = v2934;

    // 0x141bc1dcc: add r11, rdx
    r11 = v5332;

    // 0x141bc1dd8: or r8, rcx
    r8 = t82;

    // 0x141bc1ddb: sete dil
    rdi = t83;

    // 0x141bc1de9: mov rdx, rbx
    rdx = v5377;

    // 0x141bc1dec: xor rdx, r8
    rdx = t84;

    // 0x141bc1def: imul rdx, r8
    rdx = t85;

    // 0x141bc1df3: mov rcx, rdx
    rcx = v5692;

    // 0x141bc1df6: shr rcx, 0x3c
    rcx = t86;

    // 0x141bc1dfa: mov r9, rdx
    r9 = v5692;

    // 0x141bc1dfd: shr r9, 0x20
    r9 = t87;

    // 0x141bc1e01: shr r9, cl
    r9 = t88;

    // 0x141bc1e04: xor r9, rdx
    r9 = t89;

    // 0x141bc1e07: imul r9, r8
    r9 = t90;

    // 0x141bc1e0b: xor r9, rax
    r9 = t91;

    // 0x141bc1e20: sete al
    rax = t92;

    // 0x141bc1e23: and eax, edi
    rax = t93;

    // 0x141bc1e25: mov rdx, rax
    rdx = v5754;

    // 0x141bc1e36: mov rbx, qword ptr [rbp - 0x30]
    rbx = v3138;

    // 0x141bc1e3a: mov r8, rbx
    r8 = v5776;

    // 0x141bc1e44: mov rcx, r8
    rcx = v5787;

    // 0x141bc1e4b: mov rax, r8
    rax = v5787;

    // 0x141bc1e62: mov r10, rbx
    r10 = v5776;

    // 0x141bc1e6c: mov rcx, r10
    rcx = v5834;

    // 0x141bc1e73: mov r8, r10
    r8 = v5834;

    // 0x141bc1e95: mov r9, rbx
    r9 = v5776;

    // 0x141bc1e9f: mov rcx, r9
    rcx = v5896;

    // 0x141bc1ea6: mov r10, r9
    r10 = v5896;

    // 0x141bc1ebd: mov r8, rcx
    r8 = v5927;

    // 0x141bc1ee2: imul rsi, rdx
    rsi = t94;

    // 0x141bc1ee9: mov r15, qword ptr [rbp - 0x10]
    r15 = v4818;

    // 0x141bc1efe: sub rdi, rsi
    rdi = t95;

    // 0x141bc1f05: mov rcx, r8
    rcx = v5934;

    // 0x141bc1f19: mov r10, rbx
    r10 = v5776;

    // 0x141bc1f23: mov rcx, r10
    rcx = v6047;

    // 0x141bc1f2a: mov r11, r10
    r11 = v6047;

    // 0x141bc1f5a: mov rdx, rcx
    rdx = v6128;

    // 0x141bc1f67: mov r10, rbx
    r10 = v5776;

    // 0x141bc1f71: mov rcx, r10
    rcx = v6143;

    // 0x141bc1f78: mov r11, r10
    r11 = v6143;

    // 0x141bc1f9d: add rdi, rsi
    rdi = v5985;

    // 0x141bc1fa0: mov rax, r11
    rax = v6203;

    // 0x141bc1fa3: sub rax, rdi
    rax = t96;

    // 0x141bc1fb0: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v3125;

    // 0x141bc1fb7: mov r10, rsi
    r10 = v6241;

    // 0x141bc1fc1: mov rcx, r10
    rcx = v6252;

    // 0x141bc1fc8: mov r8, r10
    r8 = v6252;

    // 0x141bc1fdc: add r14, rax
    r14 = t97;

    // 0x141bc1ff0: mov r10, rsi
    r10 = v6241;

    // 0x141bc1ffa: mov rcx, r10
    rcx = v6313;

    // 0x141bc2001: mov rax, r10
    rax = v6313;

    // 0x141bc2008: shr rax, cl
    rax = v6328;

    // 0x141bc202c: mov r10, rsi
    r10 = v6241;

    // 0x141bc2036: mov rcx, r10
    rcx = v6380;

    // 0x141bc203d: mov r11, r10
    r11 = v6380;

    // 0x141bc2073: mov r10, rsi
    r10 = v6241;

    // 0x141bc2076: mov rbx, rsi
    rbx = v6241;

    // 0x141bc2080: mov rcx, r10
    rcx = v6462;

    // 0x141bc2087: mov r11, r10
    r11 = v6462;

    // 0x141bc20b0: mov rsi, rdx
    rsi = v6533;

    // 0x141bc20bd: mov r9, rbx
    r9 = v6453;

    // 0x141bc20c7: mov rcx, r9
    rcx = v6548;

    // 0x141bc20ce: mov r10, r9
    r10 = v6548;

    // 0x141bc20de: mov r11, rsi
    r11 = v6579;

    // 0x141bc20f6: add r14, rdi
    r14 = v6221;

    // 0x141bc20f9: mov rax, r10
    rax = v6610;

    // 0x141bc20fc: sub rax, r14
    rax = t98;

    // 0x141bc20ff: mov rdx, r14
    rdx = v6628;

    // 0x141bc2113: mov rsi, qword ptr [rbp - 0x18]
    rsi = v4792;

    // 0x141bc2117: mov r9, rsi
    r9 = v6661;

    // 0x141bc211a: xor r9, r8
    r9 = v6659;

    // 0x141bc2121: mov rcx, r9
    rcx = v6672;

    // 0x141bc2128: mov rdi, r9
    rdi = v6672;

    // 0x141bc213c: add r14, rax
    r14 = t99;

    // 0x141bc2150: mov r8, rsi
    r8 = v6661;

    // 0x141bc2153: mov r10, rsi
    r10 = v6661;

    // 0x141bc2156: xor r8, rax
    r8 = v6722;

    // 0x141bc215d: mov rcx, r8
    rcx = v6735;

    // 0x141bc2164: mov r15, r8
    r15 = v6735;

    // 0x141bc217f: lea rsi, [rdx + r14]
    rsi = v6646;

    // 0x141bc218d: sub r13, rsi
    r13 = t100;

    // 0x141bc21bc: mov rax, r10
    rax = v6726;

    // 0x141bc21bf: xor r10, rdi
    r10 = v6842;

    // 0x141bc21c6: mov rcx, r10
    rcx = v6853;

    // 0x141bc21cd: mov r11, r10
    r11 = v6853;

    // 0x141bc220a: mov r9, rax
    r9 = v6844;

    // 0x141bc220d: mov r10, rax
    r10 = v6844;

    // 0x141bc2210: xor r9, rdi
    r9 = v6938;

    // 0x141bc2217: mov rcx, r9
    rcx = v6951;

    // 0x141bc221e: mov r11, r9
    r11 = v6951;

    // 0x141bc2232: mov r9, r12
    r9 = v5640;

    // 0x141bc225e: mov rbx, rax
    rbx = v7043;

    // 0x141bc226b: mov r11, r10
    r11 = v6942;

    // 0x141bc226e: xor r11, rdi
    r11 = v7052;

    // 0x141bc2275: mov rcx, r11
    rcx = v7063;

    // 0x141bc227c: mov r12, r11
    r12 = v7063;

    // 0x141bc2290: mov rdi, r12
    rdi = v7103;

    // 0x141bc2293: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v6628;

    // 0x141bc229a: sub rdi, rdx
    rdi = t101;

    // 0x141bc229d: sub rdi, r14
    rdi = v7114;

    // 0x141bc22a0: sub rdi, r13
    rdi = v7122;

    // 0x141bc22ad: mov rax, qword ptr [rbp - 0x38]
    rax = v3008;

    // 0x141bc22b1: xor rax, r11
    rax = t102;

    // 0x141bc22b4: imul rax, r11
    rax = t103;

    // 0x141bc22b8: mov rcx, rax
    rcx = v7149;

    // 0x141bc22bb: shr rcx, 0x3c
    rcx = t104;

    // 0x141bc22bf: mov r15, rax
    r15 = v7149;

    // 0x141bc22c2: shr r15, 0x20
    r15 = t105;

    // 0x141bc22c6: shr r15, cl
    r15 = t106;

    // 0x141bc22d3: add rcx, rdi
    rcx = t107;

    // 0x141bc22d6: mov rdi, qword ptr [rbp - 8]
    rdi = v4671;

    // 0x141bc22dd: xor r15, rax
    r15 = t108;

    // 0x141bc22e0: imul r15, r11
    r15 = t109;

    // 0x141bc22e4: xor r15, qword ptr [rbp - 0x78]
    r15 = t110;

    // 0x141bc22e8: sub r15, rdx
    r15 = t111;

    // 0x141bc22eb: sub r15, r14
    r15 = v7215;

    // 0x141bc22f2: sub r15, r13
    r15 = v7223;

    // 0x141bc22f5: sub r15, rcx
    r15 = v7235;

    // 0x141bc2302: add rdx, r15
    rdx = t112;

    // 0x141bc2305: add rsi, qword ptr [rbp - 0xe0]
    rsi = t113;

    // 0x141bc230c: add rsi, r13
    rsi = v7261;

    // 0x141bc230f: add rsi, rcx
    rsi = v7269;

    // 0x141bc231c: add rax, rsi
    rax = t114;

    // 0x141bc231f: mov r9, rax
    r9 = v7287;

    // 0x141bc2326: mov r14, qword ptr [rbp - 0xc8]
    r14 = v2874;

    // 0x141bc2334: add r9, rdx
    r9 = v7295;

    // 0x141bc233b: add r10, qword ptr [rbp - 0x118]
    r10 = v3262;

    // 0x141bc2342: mov r11, qword ptr [rbp - 0x60]
    r11 = v5993;

    // 0x141bc2346: or r11, qword ptr [rbp - 0x10]
    r11 = v6800;

    // 0x141bc234a: or r11, qword ptr [rbp - 0x58]
    r11 = v5754;

    // 0x141bc234e: or r11, qword ptr [rbp - 0x30]
    r11 = v7348;

    // 0x141bc2352: or r11, qword ptr [rbp - 0x50]
    r11 = v7355;

    // 0x141bc2356: mov r15, rbx
    r15 = v7050;

    // 0x141bc235d: or r11, rbx
    r11 = v7362;

    // 0x141bc2360: mov rcx, qword ptr [rbp - 0x120]
    rcx = v3281;

    // 0x141bc2367: imul rcx, r11
    rcx = t115;

    // 0x141bc236b: sub r10, rcx
    r10 = t116;

    // 0x141bc236e: add rcx, qword ptr [rbp - 0xb0]
    rcx = t117;

    // 0x141bc237f: add rdx, rcx
    rdx = t118;

    // 0x141bc2386: add rdx, r10
    rdx = v7413;

    // 0x141bc2390: mov rax, qword ptr [rbp - 0xd8]
    rax = v3060;

    // 0x141bc2397: mov rdx, qword ptr [rbp - 0x128]
    rdx = v2844;

    // 0x141bc239e: sub rax, rdx
    rax = t119;

    // 0x141bc23a9: add rax, rdx
    rax = v7446;

    // 0x141bc23b3: or r8, qword ptr [rbp - 0x100]
    r8 = v6840;

    // 0x141bc23ba: mov r10, qword ptr [rbp - 0x130]
    r10 = v2893;

    // 0x141bc23c1: mov rax, r10
    rax = v7497;

    // 0x141bc23c4: or rax, rdi
    rax = v7499;

    // 0x141bc23db: imul rcx, rax
    rcx = v7522;

    // 0x141bc23ec: imul rax, qword ptr [rbp - 0x68]
    rax = v2973;

    // 0x141bc23ff: mov r8, qword ptr [rbp - 0x38]
    r8 = v3008;

    // 0x141bc2403: mov rax, r8
    rax = v7555;

    // 0x141bc2406: xor rax, rsi
    rax = t120;

    // 0x141bc2409: imul rax, rsi
    rax = t121;

    // 0x141bc240d: mov rcx, rax
    rcx = v7566;

    // 0x141bc2410: shr rcx, 0x3c
    rcx = t122;

    // 0x141bc2414: mov rdi, rax
    rdi = v7566;

    // 0x141bc2417: shr rdi, 0x20
    rdi = t123;

    // 0x141bc241b: shr rdi, cl
    rdi = t124;

    // 0x141bc241e: xor rdi, rax
    rdi = t125;

    // 0x141bc242b: mov rax, r8
    rax = v7555;

    // 0x141bc242e: imul rdx, r8
    rdx = t126;

    // 0x141bc243c: imul r8, rax
    r8 = t127;

    // 0x141bc244a: xor rax, r9
    rax = t128;

    // 0x141bc244d: imul rax, r9
    rax = t129;

    // 0x141bc2451: mov rcx, rax
    rcx = v7625;

    // 0x141bc2454: mov rbx, rax
    rbx = v7625;

    // 0x141bc2457: shr rcx, 0x3c
    rcx = t130;

    // 0x141bc245b: shr rax, 0x20
    rax = t131;

    // 0x141bc245f: shr rax, cl
    rax = t132;

    // 0x141bc2462: imul rdi, rsi
    rdi = t133;

    // 0x141bc2466: xor rax, rbx
    rax = t134;

    // 0x141bc2469: imul rax, r9
    rax = t135;

    // 0x141bc246d: xor rax, rdi
    rax = t136;

    // 0x141bc247a: add rcx, r8
    rcx = t137;

    // 0x141bc2487: xor rsi, rax
    rsi = t138;

    // 0x141bc248a: add rsi, r8
    rsi = t139;

    // 0x141bc2493: mov r8, r10
    r8 = v7497;

    // 0x141bc24a1: or r13, r15
    r13 = v7718;

    // 0x141bc24a4: imul rcx, r13
    rcx = v7678;

    // 0x141bc24a8: sub rsi, rcx
    rsi = t140;

    // 0x141bc24b5: add rdi, rsi
    rdi = t141;

    // 0x141bc24b8: add rcx, rdx
    rcx = t142;

    // 0x141bc24c5: add rdx, rcx
    rdx = t143;

    // 0x141bc24cd: add rdx, rdi
    rdx = v7764;

    // 0x141bc24d4: mov r14, qword ptr [rbp - 0x138]
    r14 = v2859;

    // 0x141bc24db: mov esi, r14d
    rsi = t144;

    // 0x141bc24e3: and esi, ecx
    rsi = t145;

    // 0x141bc24e5: lea edi, [r14 + 8]
    rdi = t146;

    // 0x141bc24e9: and edi, ecx
    rdi = t147;

    // 0x141bc24eb: mov r10, r14
    r10 = v7795;

    // 0x141bc24ee: shr r10, 0x1f
    r10 = t148;

    // 0x141bc24f2: mov r8d, r10d
    r8 = t149;

    // 0x141bc24f5: and r8d, ecx
    r8 = t150;

    // 0x141bc24ff: mov ecx, r10d
    rcx = t151;

    // 0x141bc2502: adc ecx, 0
    rcx = t152;

    // 0x141bc2505: mov edx, ecx
    rdx = t152;

    // 0x141bc2507: shl rcx, 0x1f
    rcx = t153;

    // 0x141bc250b: or rdi, rcx
    rdi = t154;

    // 0x141bc250e: and edx, ebx
    rdx = t155;

    // 0x141bc2510: mov rcx, r14
    rcx = v7795;

    // 0x141bc2513: shr rcx, 0x3e
    rcx = t156;

    // 0x141bc251a: mov edx, ecx
    rdx = t157;

    // 0x141bc251c: adc dl, 0
    rdx = t158;

    // 0x141bc251f: movzx edx, dl
    rdx = t159;

    // 0x141bc2522: shl rdx, 0x3e
    rdx = t160;

    // 0x141bc2530: and rdi, r9
    rdi = t161;

    // 0x141bc2533: or rdi, rdx
    rdi = t162;

    // 0x141bc2540: imul r9, rdi
    r9 = t163;

    // 0x141bc254e: imul rdx, rdi
    rdx = t164;

    // 0x141bc2552: mov r15, r14
    r15 = v7795;

    // 0x141bc2555: add r15, rdx
    r15 = t165;

    // 0x141bc2558: imul r15, r13
    r15 = v7956;

    // 0x141bc2566: xor rdi, rax
    rdi = t166;

    // 0x141bc2573: add r13, rdi
    r13 = t167;

    // 0x141bc2576: lea edi, [r14 + r13]
    rdi = t168;

    // 0x141bc257a: add r9, r15
    r9 = t169;

    // 0x141bc257d: and edi, ebx
    rdi = t170;

    // 0x141bc257f: mov r14, r13
    r14 = v7979;

    // 0x141bc2582: shr r14, 0x1f
    r14 = t171;

    // 0x141bc258a: seta al
    rax = t172;

    // 0x141bc258d: add r14d, eax
    r14 = t173;

    // 0x141bc2590: add r10d, r14d
    r10 = t174;

    // 0x141bc2593: mov esi, r10d
    rsi = t174;

    // 0x141bc2596: shl r10, 0x1f
    r10 = t175;

    // 0x141bc259a: or rdi, r10
    rdi = t176;

    // 0x141bc259d: shr r13, 0x3e
    r13 = t177;

    // 0x141bc25a1: add r13b, cl
    r13 = t178;

    // 0x141bc25a4: and esi, ebx
    rsi = t179;

    // 0x141bc25a9: seta cl
    rcx = t180;

    // 0x141bc25b3: sete sil
    rsi = t181;

    // 0x141bc25b7: and al, sil
    rax = t182;

    // 0x141bc25ba: or al, cl
    rax = t183;

    // 0x141bc25bc: add al, r13b
    rax = t184;

    // 0x141bc25c9: and rdi, r14
    rdi = t185;

    // 0x141bc25cc: add rdi, rdx
    rdi = t186;

    // 0x141bc25cf: movzx eax, al
    rax = t187;

    // 0x141bc25d2: shl rax, 0x3e
    rax = t188;

    // 0x141bc25d6: add rdi, rax
    rdi = t189;

    // 0x141bc25d9: sub rdi, r15
    rdi = t190;

    // 0x141bc25dc: mov r13, qword ptr [rbp - 8]
    r13 = v7190;

    // 0x141bc25e4: add rdi, r9
    rdi = v7990;

    // 0x141bc25e7: mov r15, qword ptr [rbp - 0x18]
    r15 = v4792;

    // 0x141bc25f1: mov rax, r15
    rax = v8188;

    // 0x141bc263b: or r15, r10
    r15 = v8304;

    // 0x141bc2671: mov r8, qword ptr [rbp - 0xa8]
    r8 = v4960;

    // 0x141bc2678: mov r9, qword ptr [rbp - 0x98]
    r9 = v5646;

    // 0x141bc2685: mov rdx, r15
    rdx = v8318;

    // 0x141bc2694: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v3047;

    // 0x141bc269b: sub rdx, rcx
    rdx = t191;

    // 0x141bc269e: add rdx, rax
    rdx = v8452;

    // 0x141bc26a5: add rdx, rcx
    rdx = v8450;

    // 0x141bc26ac: mov r10, qword ptr [rbp - 0x70]
    r10 = v2872;

    // 0x141bc26b0: mov rax, r10
    rax = v8491;

    // 0x141bc26b3: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v5332;

    // 0x141bc26bd: imul rax, r11
    rax = t192;

    // 0x141bc26cb: mov r9, qword ptr [rbp - 0xc8]
    r9 = v2874;

    // 0x141bc26d8: lea rsi, [rax + rdx]
    rsi = t193;

    // 0x141bc26dc: sub rcx, rax
    rcx = t194;

    // 0x141bc26e9: add rax, rcx
    rax = t195;

    // 0x141bc26f0: add rax, rsi
    rax = v8528;

    // 0x141bc26fa: mov rax, qword ptr [rbp - 0xc0]
    rax = v3099;

    // 0x141bc2701: mov rcx, qword ptr [rbp - 0x20]
    rcx = v4805;

    // 0x141bc2705: sub rcx, rax
    rcx = t196;

    // 0x141bc270c: add rcx, rax
    rcx = v8571;

    // 0x141bc2713: mov r8, qword ptr [rbp - 0x140]
    r8 = v3112;

    // 0x141bc271a: mov rax, r8
    rax = v8606;

    // 0x141bc271d: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v2831;

    // 0x141bc2727: mov rbx, qword ptr [rbp - 0x108]
    rbx = v6203;

    // 0x141bc273e: mov rax, qword ptr [rbp - 0x110]
    rax = v6110;

    // 0x141bc2759: mov r11, qword ptr [rbp - 0x30]
    r11 = v6579;

    // 0x141bc275d: or rsi, r11
    rsi = v8665;

    // 0x141bc2760: imul rsi, rcx
    rsi = v8632;

    // 0x141bc277c: sub r12, rax
    r12 = v8702;

    // 0x141bc278f: add rsi, rax
    rsi = v8728;

    // 0x141bc27a4: add rax, rcx
    rax = v8746;

    // 0x141bc27bb: mov rax, qword ptr [rbp - 0x148]
    rax = v3073;

    // 0x141bc27c2: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v3125;

    // 0x141bc27c9: sub rdx, rax
    rdx = t197;

    // 0x141bc27cc: sub rdx, rcx
    rdx = t198;

    // 0x141bc27d9: add rsi, rdx
    rsi = t199;

    // 0x141bc27dc: add rcx, rax
    rcx = t200;

    // 0x141bc27e9: add r9, rcx
    r9 = t201;

    // 0x141bc27f0: add r9, rsi
    r9 = v8826;

    // 0x141bc27f3: mov rdx, r8
    rdx = v8606;

    // 0x141bc27f8: mov r12, r10
    r12 = v8491;

    // 0x141bc2823: mov rcx, rdx
    rcx = v8846;

    // 0x141bc288c: mov rbx, qword ptr [rbp - 0x150]
    rbx = v2673;

    // 0x141bc2893: mov r15, qword ptr [rbp - 0x40]
    r15 = v7312;

    // 0x141bc289a: mov r11, qword ptr [rbp - 0xb0]
    r11 = v7425;

    // 0x141bc28a5: mov r11, qword ptr [rbp - 0xd8]
    r11 = v7471;

    // 0x141bc28b0: mov r11, qword ptr [rbp - 0x68]
    r11 = v7538;

    // 0x141bc28b8: mov r11, qword ptr [rbp - 0x38]
    r11 = v7776;

    // 0x141bc28c7: mov rdi, qword ptr [rbp - 0x18]
    rdi = v8472;

    // 0x141bc28d2: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v8552;

    // 0x141bc28e0: mov rdi, qword ptr [rbp - 0x20]
    rdi = v8587;

    // 0x141bc28eb: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v8758;

    // 0x141bc293f: mov r11, qword ptr [rbp - 0xd0]
    r11 = v3034;

    // 0x141bc2946: mov rcx, qword ptr [rbp - 0x90]
    rcx = v6610;

    // 0x141bc295d: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v2831;

    // 0x141bc2974: mov r8, qword ptr [rbp - 0x30]
    r8 = v6579;

    // 0x141bc297c: add rcx, rax
    rcx = v9406;

    // 0x141bc2990: mov rcx, qword ptr [rbp - 0x58]
    rcx = v5754;

    // 0x141bc2994: imul rax, rcx
    rax = t202;

    // 0x141bc29a2: imul rdx, rcx
    rdx = t203;

    // 0x141bc29b0: add rcx, rdx
    rcx = t204;

    // 0x141bc29b8: sub rdx, rcx
    rdx = v9449;

    // 0x141bc29c5: add rsi, rdx
    rsi = t205;

    // 0x141bc29cd: sub rdx, rsi
    rdx = v9467;

    // 0x141bc29da: add rdi, rdx
    rdi = t206;

    // 0x141bc29e1: sub rdx, rdi
    rdx = v9489;

    // 0x141bc29ee: add r8, rdx
    r8 = t207;

    // 0x141bc29f6: sub rdx, r8
    rdx = v9511;

    // 0x141bc2a03: add r9, rdx
    r9 = t208;

    // 0x141bc2a0b: sub rdx, r9
    rdx = v9533;

    // 0x141bc2a18: add r10, rdx
    r10 = t209;

    // 0x141bc2a20: add rax, r11
    rax = t210;

    // 0x141bc2a23: add rax, rcx
    rax = v9577;

    // 0x141bc2a26: add rax, rsi
    rax = v9585;

    // 0x141bc2a29: add rax, rdi
    rax = v9593;

    // 0x141bc2a2c: add rax, r8
    rax = v9601;

    // 0x141bc2a2f: add rax, r9
    rax = v9609;

    // 0x141bc2a32: add rax, r10
    rax = v9617;

    // 0x141bc2a35: add rax, r15
    rax = t211;

    // 0x141bc2a42: add rcx, rax
    rcx = t212;

    // 0x141bc2a45: mov r12, rbx
    r12 = v9117;

    // 0x141bc2a4f: pop rbp
    rbp = v2057;

    // 0x1403d52d7: mov rsp, r12
    rsp = v9651;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v9132;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v9145;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v9158;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v9171;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v8180;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v9195;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v9208;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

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
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v9221;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403d52e7: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t213;
    *(uint8_t*)0x7fff001fee4e = t214;
    *(uint8_t*)0x7fff001fee4d = t215;
    *(uint8_t*)0x7fff001fee4c = t216;
    *(uint8_t*)0x7fff001fee4b = t217;
    *(uint8_t*)0x7fff001fee4a = t218;
    *(uint8_t*)0x7fff001fee49 = t219;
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
    *(uint8_t*)0x7fff001fee77 = t220;
    *(uint8_t*)0x7fff001fee76 = t221;
    *(uint8_t*)0x7fff001fee75 = t222;
    *(uint8_t*)0x7fff001fee74 = t223;
    *(uint8_t*)0x7fff001fee73 = t224;
    *(uint8_t*)0x7fff001fee72 = t225;
    *(uint8_t*)0x7fff001fee71 = t226;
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
    *(uint8_t*)0x7fff001fee97 = t227;
    *(uint8_t*)0x7fff001fee96 = t228;
    *(uint8_t*)0x7fff001fee95 = t229;
    *(uint8_t*)0x7fff001fee94 = t230;
    *(uint8_t*)0x7fff001fee93 = t231;
    *(uint8_t*)0x7fff001fee92 = t232;
    *(uint8_t*)0x7fff001fee91 = t233;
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
    *(uint8_t*)0x7fff001feecf = t234;
    *(uint8_t*)0x7fff001feece = t235;
    *(uint8_t*)0x7fff001feecd = t236;
    *(uint8_t*)0x7fff001feecc = t237;
    *(uint8_t*)0x7fff001feecb = t238;
    *(uint8_t*)0x7fff001feeca = t239;
    *(uint8_t*)0x7fff001feec9 = t240;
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
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t241;
    *(uint8_t*)0x7fff001fee26 = t242;
    *(uint8_t*)0x7fff001fee25 = t243;
    *(uint8_t*)0x7fff001fee24 = t244;
    *(uint8_t*)0x7fff001fee23 = t245;
    *(uint8_t*)0x7fff001fee22 = t246;
    *(uint8_t*)0x7fff001fee21 = t247;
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
    *(uint8_t*)0x7fff001fef2f = t248;
    *(uint8_t*)0x7fff001fef2e = t249;
    *(uint8_t*)0x7fff001fef2d = t250;
    *(uint8_t*)0x7fff001fef2c = t251;
    *(uint8_t*)0x7fff001fef2b = t252;
    *(uint8_t*)0x7fff001fef2a = t253;
    *(uint8_t*)0x7fff001fef29 = t254;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t255;
    *(uint8_t*)0x7fff001fef3e = t256;
    *(uint8_t*)0x7fff001fef3d = t257;
    *(uint8_t*)0x7fff001fef3c = t258;
    *(uint8_t*)0x7fff001fef3b = t259;
    *(uint8_t*)0x7fff001fef3a = t260;
    *(uint8_t*)0x7fff001fef39 = t261;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t262;
    *(uint8_t*)0x7fff001fef46 = t263;
    *(uint8_t*)0x7fff001fef45 = t264;
    *(uint8_t*)0x7fff001fef44 = t265;
    *(uint8_t*)0x7fff001fef43 = t266;
    *(uint8_t*)0x7fff001fef42 = t267;
    *(uint8_t*)0x7fff001fef41 = t268;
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
    *(uint8_t*)0x7fff001fef67 = t269;
    *(uint8_t*)0x7fff001fef66 = t270;
    *(uint8_t*)0x7fff001fef65 = t271;
    *(uint8_t*)0x7fff001fef64 = t272;
    *(uint8_t*)0x7fff001fef63 = t273;
    *(uint8_t*)0x7fff001fef62 = t274;
    *(uint8_t*)0x7fff001fef61 = t275;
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
    *(uint8_t*)0x7fff001fef97 = t276;
    *(uint8_t*)0x7fff001fef96 = t277;
    *(uint8_t*)0x7fff001fef95 = t278;
    *(uint8_t*)0x7fff001fef94 = t279;
    *(uint8_t*)0x7fff001fef93 = t280;
    *(uint8_t*)0x7fff001fef92 = t281;
    *(uint8_t*)0x7fff001fef91 = t282;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t283;
    *(uint8_t*)0x7fff001fef9e = t284;
    *(uint8_t*)0x7fff001fef9d = t285;
    *(uint8_t*)0x7fff001fef9c = t286;
    *(uint8_t*)0x7fff001fef9b = t287;
    *(uint8_t*)0x7fff001fef9a = t288;
    *(uint8_t*)0x7fff001fef99 = t289;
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
    *(uint8_t*)0x7fff001fefb7 = t290;
    *(uint8_t*)0x7fff001fefb6 = t291;
    *(uint8_t*)0x7fff001fefb5 = t292;
    *(uint8_t*)0x7fff001fefb4 = t293;
    *(uint8_t*)0x7fff001fefb3 = t294;
    *(uint8_t*)0x7fff001fefb2 = t295;
    *(uint8_t*)0x7fff001fefb1 = t296;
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

    // 0x140418335: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141d1f213: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141d1f221: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x141d1f233: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2742;

    // 0x141d1f245: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v2755;

    // 0x141d1f25a: mov qword ptr [r12 + 0x1b0], rdx
    *(uint64_t*)0x7fff001feff0 = v2770;

    // 0x141bc1558: push rbp
    *(uint8_t*)0x7fff001fee37 = t269;
    *(uint8_t*)0x7fff001fee36 = t270;
    *(uint8_t*)0x7fff001fee35 = t271;
    *(uint8_t*)0x7fff001fee34 = t272;
    *(uint8_t*)0x7fff001fee33 = t273;
    *(uint8_t*)0x7fff001fee32 = t274;
    *(uint8_t*)0x7fff001fee31 = t275;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141bc1567: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x3;
    *(uint8_t*)0x7fff001fed56 = 0x1f;
    *(uint8_t*)0x7fff001fed55 = 0xe2;
    *(uint8_t*)0x7fff001fed54 = 0x4e;
    *(uint8_t*)0x7fff001fed53 = 0x4c;
    *(uint8_t*)0x7fff001fed52 = 0x8c;
    *(uint8_t*)0x7fff001fed51 = 0x12;
    *(uint64_t*)0x7fff001fed50 = v2831;

    // 0x141bc1573: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = t297;
    *(uint8_t*)0x7fff001fed0e = t298;
    *(uint8_t*)0x7fff001fed0d = t299;
    *(uint8_t*)0x7fff001fed0c = t300;
    *(uint8_t*)0x7fff001fed0b = t301;
    *(uint8_t*)0x7fff001fed0a = t302;
    *(uint8_t*)0x7fff001fed09 = t303;
    *(uint64_t*)0x7fff001fed08 = v2844;

    // 0x141bc1587: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = t304;
    *(uint8_t*)0x7fff001fecfe = t305;
    *(uint8_t*)0x7fff001fecfd = t306;
    *(uint8_t*)0x7fff001fecfc = t307;
    *(uint8_t*)0x7fff001fecfb = t308;
    *(uint8_t*)0x7fff001fecfa = t309;
    *(uint8_t*)0x7fff001fecf9 = t310;
    *(uint64_t*)0x7fff001fecf8 = v2859;

    // 0x141bc15aa: cmp r13, rax
    *(bytes<0>*)<sym> = 0x96aaa9af62014d83;

    // 0x141bc15b1: mov qword ptr [rbp - 0x130], rsi
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v2893;

    // 0x141bc15c4: cmp r13, rax
    *(bytes<0>*)<sym> = 0x96aaa9af62014d84;

    // 0x141bc15c7: mov qword ptr [rbp - 0xc8], r13
    *(uint8_t*)0x7fff001fed6f = 0x5a;
    *(uint8_t*)0x7fff001fed6e = 0xbf;
    *(uint8_t*)0x7fff001fed6d = 0xd2;
    *(uint8_t*)0x7fff001fed6c = 0xa6;
    *(uint8_t*)0x7fff001fed6b = 0xf3;
    *(uint8_t*)0x7fff001fed6a = 0x2;
    *(uint8_t*)0x7fff001fed69 = 0x28;
    *(uint64_t*)0x7fff001fed68 = v2874;

    // 0x141bc15d5: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v2934;

    // 0x141bc15e0: mov qword ptr [rbp - 0x70], r8
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v2872;

    // 0x141bc15fd: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v2993;

    // 0x141bc1606: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t311;
    *(uint8_t*)0x7fff001fedfe = t312;
    *(uint8_t*)0x7fff001fedfd = t313;
    *(uint8_t*)0x7fff001fedfc = t314;
    *(uint8_t*)0x7fff001fedfb = t315;
    *(uint8_t*)0x7fff001fedfa = t316;
    *(uint8_t*)0x7fff001fedf9 = t317;
    *(uint64_t*)0x7fff001fedf8 = v3008;

    // 0x141bc1612: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v3021;

    // 0x141bc161e: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x1;
    *(uint8_t*)0x7fff001fed63 = 0x40;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x3d;
    *(uint64_t*)0x7fff001fed60 = v3034;

    // 0x141bc162d: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t318;
    *(uint8_t*)0x7fff001fed7e = t319;
    *(uint8_t*)0x7fff001fed7d = t320;
    *(uint8_t*)0x7fff001fed7c = t321;
    *(uint8_t*)0x7fff001fed7b = t322;
    *(uint8_t*)0x7fff001fed7a = t323;
    *(uint8_t*)0x7fff001fed79 = t324;
    *(uint64_t*)0x7fff001fed78 = v3047;

    // 0x141bc163c: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t325;
    *(uint8_t*)0x7fff001fed5e = t326;
    *(uint8_t*)0x7fff001fed5d = t327;
    *(uint8_t*)0x7fff001fed5c = t328;
    *(uint8_t*)0x7fff001fed5b = t329;
    *(uint8_t*)0x7fff001fed5a = t330;
    *(uint8_t*)0x7fff001fed59 = t331;
    *(uint64_t*)0x7fff001fed58 = v3060;

    // 0x141bc164b: mov qword ptr [rbp - 0x148], r8
    *(uint8_t*)0x7fff001fecef = t332;
    *(uint8_t*)0x7fff001fecee = t333;
    *(uint8_t*)0x7fff001feced = t334;
    *(uint8_t*)0x7fff001fecec = t335;
    *(uint8_t*)0x7fff001feceb = t336;
    *(uint8_t*)0x7fff001fecea = t337;
    *(uint8_t*)0x7fff001fece9 = t338;
    *(uint64_t*)0x7fff001fece8 = v3073;

    // 0x141bc165a: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t339;
    *(uint8_t*)0x7fff001fedd6 = t340;
    *(uint8_t*)0x7fff001fedd5 = t341;
    *(uint8_t*)0x7fff001fedd4 = t342;
    *(uint8_t*)0x7fff001fedd3 = t343;
    *(uint8_t*)0x7fff001fedd2 = t344;
    *(uint8_t*)0x7fff001fedd1 = t345;
    *(uint64_t*)0x7fff001fedd0 = v3086;

    // 0x141bc1666: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t346;
    *(uint8_t*)0x7fff001fed76 = t347;
    *(uint8_t*)0x7fff001fed75 = t348;
    *(uint8_t*)0x7fff001fed74 = t349;
    *(uint8_t*)0x7fff001fed73 = t350;
    *(uint8_t*)0x7fff001fed72 = t351;
    *(uint8_t*)0x7fff001fed71 = t352;
    *(uint64_t*)0x7fff001fed70 = v3099;

    // 0x141bc1675: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = 0x93;
    *(uint8_t*)0x7fff001fecf6 = 0xdc;
    *(uint8_t*)0x7fff001fecf5 = 0xa1;
    *(uint8_t*)0x7fff001fecf4 = 0xc5;
    *(uint8_t*)0x7fff001fecf3 = 0x36;
    *(uint8_t*)0x7fff001fecf2 = 0x15;
    *(uint8_t*)0x7fff001fecf1 = 0xe0;
    *(uint64_t*)0x7fff001fecf0 = v3112;

    // 0x141bc1684: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x1a;
    *(uint8_t*)0x7fff001fed4e = 0xc2;
    *(uint8_t*)0x7fff001fed4d = 0xaa;
    *(uint8_t*)0x7fff001fed4c = 0x21;
    *(uint8_t*)0x7fff001fed4b = 0x5f;
    *(uint8_t*)0x7fff001fed4a = 0xd1;
    *(uint8_t*)0x7fff001fed49 = 0x5f;
    *(uint64_t*)0x7fff001fed48 = v3125;

    // 0x141bc1693: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v3138;

    // 0x141bc16b9: mov qword ptr [rbp - 0x10], r11
    *(uint64_t*)0x7fff001fee20 = v3153;

    // 0x141bc16e2: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t353;
    *(uint8_t*)0x7fff001fed86 = t354;
    *(uint8_t*)0x7fff001fed85 = t355;
    *(uint8_t*)0x7fff001fed84 = t356;
    *(uint8_t*)0x7fff001fed83 = t357;
    *(uint8_t*)0x7fff001fed82 = t358;
    *(uint8_t*)0x7fff001fed81 = t359;
    *(uint64_t*)0x7fff001fed80 = v3241;

    // 0x141bc16f6: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = t360;
    *(uint8_t*)0x7fff001fed1e = t361;
    *(uint8_t*)0x7fff001fed1d = t362;
    *(uint8_t*)0x7fff001fed1c = t363;
    *(uint8_t*)0x7fff001fed1b = t364;
    *(uint8_t*)0x7fff001fed1a = t365;
    *(uint8_t*)0x7fff001fed19 = t366;
    *(uint64_t*)0x7fff001fed18 = v3262;

    // 0x141bc1700: mov qword ptr [rbp - 0x120], r14
    *(uint8_t*)0x7fff001fed17 = t367;
    *(uint8_t*)0x7fff001fed16 = t368;
    *(uint8_t*)0x7fff001fed15 = t369;
    *(uint8_t*)0x7fff001fed14 = t370;
    *(uint8_t*)0x7fff001fed13 = t371;
    *(uint8_t*)0x7fff001fed12 = t372;
    *(uint8_t*)0x7fff001fed11 = t373;
    *(uint64_t*)0x7fff001fed10 = v3281;

    // 0x141bc170f: mov qword ptr [rbp - 0x68], r10
    *(uint64_t*)0x7fff001fedc8 = v2973;

    // 0x141bc1719: mov qword ptr [rbp - 0x150], r12
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x7f;
    *(uint8_t*)0x7fff001fece4 = 0xff;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x1f;
    *(uint8_t*)0x7fff001fece1 = 0xee;
    *(uint64_t*)0x7fff001fece0 = v2673;

    // 0x141bc172e: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v3370;

    // 0x141bc174a: mov dword ptr [rbp - 0x48], eax
    *(uint32_t*)0x7fff001fede8 = 0xc000;

    // 0x141bc1767: cmp r10d, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141bc177b: cmp edi, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141bc1782: mov qword ptr [rbp - 8], r10
    *(uint64_t*)0x7fff001fee28 = v3492;

    // 0x141bc1789: cmp r12d, r15d
    *(bytes<0>*)<sym> = 0xfffffc00;

    // 0x141bc1790: mov dword ptr [rbp - 0x90], r10d
    *(uint32_t*)0x7fff001feda0 = 0x0;

    // 0x141bc179a: cmp ebx, edi
    *(bytes<0>*)<sym> = 0xfffff3c1;

    // 0x141bc17a2: cmp r12d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141bc17a9: mov dword ptr [rbp - 0xa8], edi
    *(uint32_t*)0x7fff001fed88 = 0x0;

    // 0x141bc17b7: mov dword ptr [rbp - 0x88], ebx
    *(uint32_t*)0x7fff001feda8 = 0xc000;

    // 0x141bc17c8: mov dword ptr [rbp - 0xa0], ebx
    *(uint32_t*)0x7fff001fed90 = 0x0;

    // 0x141bc17e9: cmp ebx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141bc181e: mov qword ptr [rbp - 0x18], rbx
    *(uint64_t*)0x7fff001fee18 = v3755;

    // 0x141bc182a: mov dword ptr [rbp - 0x78], r10d
    *(uint32_t*)0x7fff001fedb8 = 0x0;

    // 0x141bc1831: mov dword ptr [rbp - 0x80], r11d
    *(uint32_t*)0x7fff001fedb0 = 0x0;

    // 0x141bc1837: mov dword ptr [rbp - 0x24], eax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint32_t*)0x7fff001fee0c = 0x0;

    // 0x141bc1867: cmp dword ptr [rbp - 0x48], r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141bc1875: test r8d, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141bc1886: mov dword ptr [rbp - 0x20], r9d
    *(uint32_t*)0x7fff001fee10 = 0x0;

    // 0x141bc1896: cmp r8d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141bc189c: test ecx, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141bc18af: mov qword ptr [rbp - 8], r9
    *(uint64_t*)0x7fff001fee28 = v3957;

    // 0x141bc18ba: cmp r9d, r10d
    *(bytes<0>*)<sym> = 0xffff4000;

    // 0x141bc18cd: test r13d, 0x7fffffff
    *(bytes<0>*)<sym> = 0x7fff4000;

    // 0x141bc18e2: test esi, 0x7fffffff
    *(bytes<0>*)<sym> = 0x20000000;

    // 0x141bc18ee: cmp dword ptr [rbp - 0x78], r8d
    *(bytes<0>*)<sym> = 0xa0000000;

    // 0x141bc18fc: cmp r9d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141bc1913: cmp edi, 0x20000000
    *(bytes<0>*)<sym> = 0x0;

    // 0x141bc194e: test edx, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141bc195a: cmp dword ptr [rbp - 0x24], r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141bc1a5e: mov qword ptr [rbp - 0x78], rbx
    *(uint8_t*)0x7fff001fedbf = t374;
    *(uint8_t*)0x7fff001fedbe = t375;
    *(uint8_t*)0x7fff001fedbd = t376;
    *(uint8_t*)0x7fff001fedbc = t377;
    *(uint8_t*)0x7fff001fedbb = t378;
    *(uint8_t*)0x7fff001fedba = t379;
    *(uint8_t*)0x7fff001fedb9 = t380;
    *(uint64_t*)0x7fff001fedb8 = v4454;

    // 0x141bc1aae: mov qword ptr [rcx + r14], r12
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v4306;

    // 0x141bc1ac9: cmp r11, rcx
    *(bytes<0>*)<sym> = t381;

    // 0x141bc1ad0: and r10d, edi
    *(bytes<0>*)<sym> = t382;

    // 0x141bc1afb: mov qword ptr [rbp - 8], r10
    *(uint8_t*)0x7fff001fee2f = t383;
    *(uint8_t*)0x7fff001fee2e = t384;
    *(uint8_t*)0x7fff001fee2d = t385;
    *(uint8_t*)0x7fff001fee2c = t386;
    *(uint8_t*)0x7fff001fee2b = t387;
    *(uint8_t*)0x7fff001fee2a = t388;
    *(uint8_t*)0x7fff001fee29 = t389;
    *(uint64_t*)0x7fff001fee28 = v4671;

    // 0x141bc1b25: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xaeaee4aa0da6eb33;

    // 0x141bc1b28: setb byte ptr [rbp - 0x24]
    *(uint8_t*)0x7fff001fee0c = 0x1;

    // 0x141bc1b38: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xaeaee4aa0da6eb34;

    // 0x141bc1b42: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v4792;

    // 0x141bc1b4a: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v4805;

    // 0x141bc1b55: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v4818;

    // 0x141bc1bb7: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = 0x85;
    *(uint8_t*)0x7fff001fed8e = 0xd1;
    *(uint8_t*)0x7fff001fed8d = 0xd7;
    *(uint8_t*)0x7fff001fed8c = 0xc6;
    *(uint8_t*)0x7fff001fed8b = 0x68;
    *(uint8_t*)0x7fff001fed8a = 0xae;
    *(uint8_t*)0x7fff001fed89 = 0xfd;
    *(uint64_t*)0x7fff001fed88 = v4960;

    // 0x141bc1c42: cmp rax, r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x141bc1c7f: cmp r9, r10
    *(bytes<0>*)<sym> = v5034;

    // 0x141bc1c85: cmp rcx, r10
    *(bytes<0>*)<sym> = v5065;

    // 0x141bc1ca1: cmp r8, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141bc1ccc: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = 0x6f;
    *(uint8_t*)0x7fff001fed96 = 0xe6;
    *(uint8_t*)0x7fff001fed95 = 0xd8;
    *(uint8_t*)0x7fff001fed94 = 0xf5;
    *(uint8_t*)0x7fff001fed93 = 0xea;
    *(uint8_t*)0x7fff001fed92 = 0x74;
    *(uint8_t*)0x7fff001fed91 = 0x63;
    *(uint64_t*)0x7fff001fed90 = v5332;

    // 0x141bc1dcf: mov qword ptr [rbp - 0x98], r11
    *(uint8_t*)0x7fff001fed9f = 0x6f;
    *(uint8_t*)0x7fff001fed9e = 0xe6;
    *(uint8_t*)0x7fff001fed9d = 0xd8;
    *(uint8_t*)0x7fff001fed9c = 0xf5;
    *(uint8_t*)0x7fff001fed9b = 0xea;
    *(uint8_t*)0x7fff001fed9a = 0x74;
    *(uint8_t*)0x7fff001fed99 = 0x63;
    *(uint64_t*)0x7fff001fed98 = v5646;

    // 0x141bc1e18: cmp r9, rax
    *(bytes<0>*)<sym> = t390;

    // 0x141bc1e23: and eax, edi
    *(bytes<0>*)<sym> = t391;

    // 0x141bc1e28: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t392;
    *(uint8_t*)0x7fff001fedde = t393;
    *(uint8_t*)0x7fff001feddd = t394;
    *(uint8_t*)0x7fff001feddc = t395;
    *(uint8_t*)0x7fff001feddb = t396;
    *(uint8_t*)0x7fff001fedda = t397;
    *(uint8_t*)0x7fff001fedd9 = t398;
    *(uint64_t*)0x7fff001fedd8 = v5754;

    // 0x141bc1ec0: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x9b;
    *(uint8_t*)0x7fff001fedb6 = 0xa9;
    *(uint8_t*)0x7fff001fedb5 = 0xa2;
    *(uint8_t*)0x7fff001fedb4 = 0x19;
    *(uint8_t*)0x7fff001fedb3 = 0x15;
    *(uint8_t*)0x7fff001fedb2 = 0x60;
    *(uint8_t*)0x7fff001fedb1 = 0x2f;
    *(uint64_t*)0x7fff001fedb0 = v5927;

    // 0x141bc1edb: mov qword ptr [rbp - 0x88], r9
    *(uint8_t*)0x7fff001fedaf = 0x97;
    *(uint8_t*)0x7fff001fedae = 0x1a;
    *(uint8_t*)0x7fff001fedad = 0xa9;
    *(uint8_t*)0x7fff001fedac = 0x97;
    *(uint8_t*)0x7fff001fedab = 0x8b;
    *(uint8_t*)0x7fff001fedaa = 0x96;
    *(uint8_t*)0x7fff001feda9 = 0xfd;
    *(uint64_t*)0x7fff001feda8 = v5967;

    // 0x141bc1ef0: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v5993;

    // 0x141bc1f50: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = 0x37;
    *(uint8_t*)0x7fff001fed26 = 0xe2;
    *(uint8_t*)0x7fff001fed25 = 0x39;
    *(uint8_t*)0x7fff001fed24 = 0xa5;
    *(uint8_t*)0x7fff001fed23 = 0x46;
    *(uint8_t*)0x7fff001fed22 = 0x2a;
    *(uint8_t*)0x7fff001fed21 = 0xc5;
    *(uint64_t*)0x7fff001fed20 = v6110;

    // 0x141bc1f88: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6174;

    // 0x141bc1f96: mov qword ptr [rbp - 0x108], r11
    *(uint8_t*)0x7fff001fed2f = 0x1d;
    *(uint8_t*)0x7fff001fed2e = 0x20;
    *(uint8_t*)0x7fff001fed2d = 0xf4;
    *(uint8_t*)0x7fff001fed2c = 0x34;
    *(uint8_t*)0x7fff001fed2b = 0x1c;
    *(uint8_t*)0x7fff001fed2a = 0x92;
    *(uint8_t*)0x7fff001fed29 = 0xd7;
    *(uint64_t*)0x7fff001fed28 = v6203;

    // 0x141bc20aa: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xfb7d8644780921d6;

    // 0x141bc20e1: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6579;

    // 0x141bc20ef: mov qword ptr [rbp - 0x90], r10
    *(uint8_t*)0x7fff001feda7 = 0xa5;
    *(uint8_t*)0x7fff001feda6 = 0x22;
    *(uint8_t*)0x7fff001feda5 = 0xb3;
    *(uint8_t*)0x7fff001feda4 = 0xa3;
    *(uint8_t*)0x7fff001feda3 = 0x25;
    *(uint8_t*)0x7fff001feda2 = 0xc8;
    *(uint8_t*)0x7fff001feda1 = 0xa6;
    *(uint64_t*)0x7fff001feda0 = v6610;

    // 0x141bc2102: mov qword ptr [rbp - 0xf0], r14
    *(uint8_t*)0x7fff001fed47 = t399;
    *(uint8_t*)0x7fff001fed46 = t400;
    *(uint8_t*)0x7fff001fed45 = t401;
    *(uint8_t*)0x7fff001fed44 = t402;
    *(uint8_t*)0x7fff001fed43 = t403;
    *(uint8_t*)0x7fff001fed42 = t404;
    *(uint8_t*)0x7fff001fed41 = t405;
    *(uint64_t*)0x7fff001fed40 = v6628;

    // 0x141bc2193: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6800;

    // 0x141bc21f3: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v6916;

    // 0x141bc2244: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xa41bb5c32ef27f0f;

    // 0x141bc224a: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v7024;

    // 0x141bc2337: mov qword ptr [rbp - 0x40], r9
    *(uint8_t*)0x7fff001fedf7 = t406;
    *(uint8_t*)0x7fff001fedf6 = t407;
    *(uint8_t*)0x7fff001fedf5 = t408;
    *(uint8_t*)0x7fff001fedf4 = t409;
    *(uint8_t*)0x7fff001fedf3 = t410;
    *(uint8_t*)0x7fff001fedf2 = t411;
    *(uint8_t*)0x7fff001fedf1 = t412;
    *(uint64_t*)0x7fff001fedf0 = v7312;

    // 0x141bc2359: mov qword ptr [rbp - 0x48], rbx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v7050;

    // 0x141bc2389: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = t413;
    *(uint8_t*)0x7fff001fed86 = t414;
    *(uint8_t*)0x7fff001fed85 = t415;
    *(uint8_t*)0x7fff001fed84 = t416;
    *(uint8_t*)0x7fff001fed83 = t417;
    *(uint8_t*)0x7fff001fed82 = t418;
    *(uint8_t*)0x7fff001fed81 = t419;
    *(uint64_t*)0x7fff001fed80 = v7425;

    // 0x141bc23a5: mov qword ptr [rbp - 8], rdi
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v7190;

    // 0x141bc23ac: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t420;
    *(uint8_t*)0x7fff001fed5e = t421;
    *(uint8_t*)0x7fff001fed5d = t422;
    *(uint8_t*)0x7fff001fed5c = t423;
    *(uint8_t*)0x7fff001fed5b = t424;
    *(uint8_t*)0x7fff001fed5a = t425;
    *(uint8_t*)0x7fff001fed59 = t426;
    *(uint64_t*)0x7fff001fed58 = v7471;

    // 0x141bc23f1: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x60;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x4;
    *(uint64_t*)0x7fff001fedc8 = v7538;

    // 0x141bc24d0: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = t427;
    *(uint8_t*)0x7fff001fedfe = t428;
    *(uint8_t*)0x7fff001fedfd = t429;
    *(uint8_t*)0x7fff001fedfc = t430;
    *(uint8_t*)0x7fff001fedfb = t431;
    *(uint8_t*)0x7fff001fedfa = t432;
    *(uint8_t*)0x7fff001fedf9 = t433;
    *(uint64_t*)0x7fff001fedf8 = v7776;

    // 0x141bc24db: mov esi, r14d
    *(bytes<0>*)<sym> = t434;

    // 0x141bc24e3: and esi, ecx
    *(bytes<0>*)<sym> = t435;

    // 0x141bc24e5: lea edi, [r14 + 8]
    *(bytes<0>*)<sym> = t436;

    // 0x141bc24e9: and edi, ecx
    *(bytes<0>*)<sym> = t437;

    // 0x141bc24f2: mov r8d, r10d
    *(bytes<0>*)<sym> = t438;

    // 0x141bc24f5: and r8d, ecx
    *(bytes<0>*)<sym> = t439;

    // 0x141bc24fd: cmp edi, esi
    *(bytes<0>*)<sym> = t440;

    // 0x141bc24ff: mov ecx, r10d
    *(bytes<0>*)<sym> = t438;

    // 0x141bc2502: adc ecx, 0
    *(bytes<0>*)<sym> = t441;

    // 0x141bc250e: and edx, ebx
    *(bytes<0>*)<sym> = t442;

    // 0x141bc2517: cmp edx, r8d
    *(bytes<0>*)<sym> = t443;

    // 0x141bc251a: mov edx, ecx
    *(bytes<0>*)<sym> = t444;

    // 0x141bc251f: movzx edx, dl
    *(bytes<0>*)<sym> = t445;
    *(bytes<0>*)<sym> = t446;

    // 0x141bc2576: lea edi, [r14 + r13]
    *(bytes<0>*)<sym> = t447;

    // 0x141bc257d: and edi, ebx
    *(bytes<0>*)<sym> = t448;

    // 0x141bc2588: cmp esi, edi
    *(bytes<0>*)<sym> = t449;

    // 0x141bc258d: add r14d, eax
    *(bytes<0>*)<sym> = t450;

    // 0x141bc2590: add r10d, r14d
    *(bytes<0>*)<sym> = t451;

    // 0x141bc25a4: and esi, ebx
    *(bytes<0>*)<sym> = t452;

    // 0x141bc25a6: cmp r8d, esi
    *(bytes<0>*)<sym> = t453;

    // 0x141bc25ac: test r14d, 0x7fffffff
    *(bytes<0>*)<sym> = t454;

    // 0x141bc25cf: movzx eax, al
    *(bytes<0>*)<sym> = t455;
    *(bytes<0>*)<sym> = t456;

    // 0x141bc260b: cmp r10d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141bc2614: cmp r9d, r10d
    *(bytes<0>*)<sym> = 0x80000001;

    // 0x141bc263e: test eax, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141bc2649: cmp r9d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141bc2656: test ecx, 0x7ffe0001
    *(bytes<0>*)<sym> = 0x7ffe0001;

    // 0x141bc2661: cmp ebx, r9d
    *(bytes<0>*)<sym> = 0xfffe0001;

    // 0x141bc267f: mov qword ptr [rsi + r8], r9
    *(uint8_t*)0x7fff001ff00f = 0x6f;
    *(uint8_t*)0x7fff001ff00e = 0xe6;
    *(uint8_t*)0x7fff001ff00d = 0xd8;
    *(uint8_t*)0x7fff001ff00c = 0xf5;
    *(uint8_t*)0x7fff001ff00b = 0xea;
    *(uint8_t*)0x7fff001ff00a = 0x74;
    *(uint8_t*)0x7fff001ff009 = 0x63;
    *(uint64_t*)0x7fff001ff008 = v8404;

    // 0x141bc26a8: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = t457;
    *(uint8_t*)0x7fff001fee1e = t458;
    *(uint8_t*)0x7fff001fee1d = t459;
    *(uint8_t*)0x7fff001fee1c = t460;
    *(uint8_t*)0x7fff001fee1b = t461;
    *(uint8_t*)0x7fff001fee1a = t462;
    *(uint8_t*)0x7fff001fee19 = t463;
    *(uint64_t*)0x7fff001fee18 = v8472;

    // 0x141bc26f3: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t464;
    *(uint8_t*)0x7fff001fed7e = t465;
    *(uint8_t*)0x7fff001fed7d = t466;
    *(uint8_t*)0x7fff001fed7c = t467;
    *(uint8_t*)0x7fff001fed7b = t468;
    *(uint8_t*)0x7fff001fed7a = t469;
    *(uint8_t*)0x7fff001fed79 = t470;
    *(uint64_t*)0x7fff001fed78 = v8552;

    // 0x141bc270f: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t471;
    *(uint8_t*)0x7fff001fee16 = t472;
    *(uint8_t*)0x7fff001fee15 = t473;
    *(uint8_t*)0x7fff001fee14 = t474;
    *(uint8_t*)0x7fff001fee13 = t475;
    *(uint8_t*)0x7fff001fee12 = t476;
    *(uint8_t*)0x7fff001fee11 = t477;
    *(uint64_t*)0x7fff001fee10 = v8587;

    // 0x141bc27a7: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x93;
    *(uint8_t*)0x7fff001fed76 = 0xdc;
    *(uint8_t*)0x7fff001fed75 = 0xa1;
    *(uint8_t*)0x7fff001fed74 = 0xc5;
    *(uint8_t*)0x7fff001fed73 = 0x36;
    *(uint8_t*)0x7fff001fed72 = 0x15;
    *(uint8_t*)0x7fff001fed71 = 0xe0;
    *(uint64_t*)0x7fff001fed70 = v8758;

    // 0x141bc2834: cmp ebx, esi
    *(bytes<0>*)<sym> = 0xffea1f8a;

    // 0x141bc283d: cmp r8d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141bc286b: cmp r13d, ebx
    *(bytes<0>*)<sym> = 0xfff8eb28;

    // 0x141bc2877: test ecx, 0x3fffff
    *(bytes<0>*)<sym> = 0x714d8;

    // 0x141bc2889: cmp r15d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141bc2897: mov qword ptr [rbx], r15
    *(uint8_t*)0x7fff001fee47 = t478;
    *(uint8_t*)0x7fff001fee46 = t479;
    *(uint8_t*)0x7fff001fee45 = t480;
    *(uint8_t*)0x7fff001fee44 = t481;
    *(uint8_t*)0x7fff001fee43 = t482;
    *(uint8_t*)0x7fff001fee42 = t483;
    *(uint8_t*)0x7fff001fee41 = t484;
    *(uint64_t*)0x7fff001fee40 = v9119;

    // 0x141bc28a1: mov qword ptr [rbx + 8], r11
    *(uint8_t*)0x7fff001fee4f = t485;
    *(uint8_t*)0x7fff001fee4e = t486;
    *(uint8_t*)0x7fff001fee4d = t487;
    *(uint8_t*)0x7fff001fee4c = t488;
    *(uint8_t*)0x7fff001fee4b = t489;
    *(uint8_t*)0x7fff001fee4a = t490;
    *(uint8_t*)0x7fff001fee49 = t491;
    *(uint64_t*)0x7fff001fee48 = v9132;

    // 0x141bc28ac: mov qword ptr [rbx + 0x30], r11
    *(uint8_t*)0x7fff001fee77 = t492;
    *(uint8_t*)0x7fff001fee76 = t493;
    *(uint8_t*)0x7fff001fee75 = t494;
    *(uint8_t*)0x7fff001fee74 = t495;
    *(uint8_t*)0x7fff001fee73 = t496;
    *(uint8_t*)0x7fff001fee72 = t497;
    *(uint8_t*)0x7fff001fee71 = t498;
    *(uint64_t*)0x7fff001fee70 = v9145;

    // 0x141bc28b4: mov qword ptr [rbx + 0x48], r11
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v9158;

    // 0x141bc28bc: mov qword ptr [rbx + 0x50], r11
    *(uint8_t*)0x7fff001fee97 = t499;
    *(uint8_t*)0x7fff001fee96 = t500;
    *(uint8_t*)0x7fff001fee95 = t501;
    *(uint8_t*)0x7fff001fee94 = t502;
    *(uint8_t*)0x7fff001fee93 = t503;
    *(uint8_t*)0x7fff001fee92 = t504;
    *(uint8_t*)0x7fff001fee91 = t505;
    *(uint64_t*)0x7fff001fee90 = v9171;

    // 0x141bc28c0: mov qword ptr [rbx + 0x88], rdi
    *(uint8_t*)0x7fff001feecf = t506;
    *(uint8_t*)0x7fff001feece = t507;
    *(uint8_t*)0x7fff001feecd = t508;
    *(uint8_t*)0x7fff001feecc = t509;
    *(uint8_t*)0x7fff001feecb = t510;
    *(uint8_t*)0x7fff001feeca = t511;
    *(uint8_t*)0x7fff001feec9 = t512;
    *(uint64_t*)0x7fff001feec8 = v8180;

    // 0x141bc28cb: mov qword ptr [rbx + 0xe8], rdi
    *(uint8_t*)0x7fff001fef2f = t513;
    *(uint8_t*)0x7fff001fef2e = t514;
    *(uint8_t*)0x7fff001fef2d = t515;
    *(uint8_t*)0x7fff001fef2c = t516;
    *(uint8_t*)0x7fff001fef2b = t517;
    *(uint8_t*)0x7fff001fef2a = t518;
    *(uint8_t*)0x7fff001fef29 = t519;
    *(uint64_t*)0x7fff001fef28 = v9195;

    // 0x141bc28d9: mov qword ptr [rbx + 0xf0], rdi
    *(uint8_t*)0x7fff001fef37 = t520;
    *(uint8_t*)0x7fff001fef36 = t521;
    *(uint8_t*)0x7fff001fef35 = t522;
    *(uint8_t*)0x7fff001fef34 = t523;
    *(uint8_t*)0x7fff001fef33 = t524;
    *(uint8_t*)0x7fff001fef32 = t525;
    *(uint8_t*)0x7fff001fef31 = t526;
    *(uint64_t*)0x7fff001fef30 = v9208;

    // 0x141bc28e4: mov qword ptr [rbx + 0x170], rdi
    *(uint8_t*)0x7fff001fefb7 = t527;
    *(uint8_t*)0x7fff001fefb6 = t528;
    *(uint8_t*)0x7fff001fefb5 = t529;
    *(uint8_t*)0x7fff001fefb4 = t530;
    *(uint8_t*)0x7fff001fefb3 = t531;
    *(uint8_t*)0x7fff001fefb2 = t532;
    *(uint8_t*)0x7fff001fefb1 = t533;
    *(uint64_t*)0x7fff001fefb0 = v9221;

    // 0x141bc28f2: mov qword ptr [rbx + 0x198], rdi
    *(uint8_t*)0x7fff001fefdf = 0x93;
    *(uint8_t*)0x7fff001fefde = 0xdc;
    *(uint8_t*)0x7fff001fefdd = 0xa1;
    *(uint8_t*)0x7fff001fefdc = 0xc5;
    *(uint8_t*)0x7fff001fefdb = 0x36;
    *(uint8_t*)0x7fff001fefda = 0x15;
    *(uint8_t*)0x7fff001fefd9 = 0xe0;
    *(uint64_t*)0x7fff001fefd8 = v9234;

    // 0x141bc28fc: mov qword ptr [rbx + 0x1a0], r9
    *(uint8_t*)0x7fff001fefe7 = t534;
    *(uint8_t*)0x7fff001fefe6 = t535;
    *(uint8_t*)0x7fff001fefe5 = t536;
    *(uint8_t*)0x7fff001fefe4 = t537;
    *(uint8_t*)0x7fff001fefe3 = t538;
    *(uint8_t*)0x7fff001fefe2 = t539;
    *(uint8_t*)0x7fff001fefe1 = t540;
    *(uint64_t*)0x7fff001fefe0 = v8838;

    // 0x141bc290b: test r10d, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141bc2938: mov qword ptr [rbx + 0x1a8], rax
    *(uint8_t*)0x7fff001fefef = 0x93;
    *(uint8_t*)0x7fff001fefee = 0xdc;
    *(uint8_t*)0x7fff001fefed = 0xa1;
    *(uint8_t*)0x7fff001fefec = 0xc5;
    *(uint8_t*)0x7fff001fefeb = 0x36;
    *(uint8_t*)0x7fff001fefea = 0x15;
    *(uint8_t*)0x7fff001fefe9 = 0xe0;
    *(uint64_t*)0x7fff001fefe8 = v9354;

    // 0x141bc297f: mov qword ptr [rbx + 0x1b0], rcx
    *(uint8_t*)0x7fff001feff7 = 0x0;
    *(uint8_t*)0x7fff001feff6 = 0x0;
    *(uint8_t*)0x7fff001feff5 = 0x0;
    *(uint8_t*)0x7fff001feff4 = 0x1;
    *(uint8_t*)0x7fff001feff3 = 0x40;
    *(uint8_t*)0x7fff001feff2 = 0x3a;
    *(uint8_t*)0x7fff001feff1 = 0x34;
    *(uint64_t*)0x7fff001feff0 = v9420;

    // 0x1403d52da: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0x52;
    *(uint64_t*)0x7fff001fee38 = 0x1403d52df;

    // 0x1403d52e7: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3d;
    *(uint8_t*)0x7fff001feff9 = 0x52;
    *(uint64_t*)0x7fff001feff8 = 0x1403d52eb;

    // 0x6fe6d8f5ea74636a: add byte ptr [rax], al
    *(uint8_t*)0x6fe6d8f5ea74636a = t541;
    *(uint8_t*)0x6fe6d8f5ea74636a = t541;

    // 0x6fe6d8f5ea74636c: add byte ptr [rax], al
    *(uint8_t*)0x6fe6d8f5ea74636a = t542;
    *(uint8_t*)0x6fe6d8f5ea74636a = t542;

    // 0x6fe6d8f5ea74636e: add byte ptr [rax], al
    *(uint8_t*)0x6fe6d8f5ea74636a = t543;
    *(uint8_t*)0x6fe6d8f5ea74636a = t543;

    // 0x6fe6d8f5ea746370: add byte ptr [rax], al
    *(uint8_t*)0x6fe6d8f5ea74636a = t544;
    *(uint8_t*)0x6fe6d8f5ea74636a = t544;

    // 0x6fe6d8f5ea746372: add byte ptr [rax], al
    *(uint8_t*)0x6fe6d8f5ea74636a = t545;
    *(uint8_t*)0x6fe6d8f5ea74636a = t545;

    // 0x6fe6d8f5ea746374: add byte ptr [rax], al
    *(uint8_t*)0x6fe6d8f5ea74636a = t546;
    *(uint8_t*)0x6fe6d8f5ea74636a = t546;

    // 0x6fe6d8f5ea746376: add byte ptr [rax], al
    *(uint8_t*)0x6fe6d8f5ea74636a = t547;
    *(uint8_t*)0x6fe6d8f5ea74636a = t547;

    // 0x6fe6d8f5ea746378: add byte ptr [rax], al
    *(uint8_t*)0x6fe6d8f5ea74636a = t548;
    *(uint8_t*)0x6fe6d8f5ea74636a = t548;

    // 0x6fe6d8f5ea74637a: add byte ptr [rax], al
    *(uint8_t*)0x6fe6d8f5ea74636a = t549;
    *(uint8_t*)0x6fe6d8f5ea74636a = t549;

    // 0x6fe6d8f5ea74637c: add byte ptr [rax], al
    *(uint8_t*)0x6fe6d8f5ea74636a = t550;
    *(uint8_t*)0x6fe6d8f5ea74636a = t550;

    // 0x6fe6d8f5ea74637e: add byte ptr [rax], al
    *(uint8_t*)0x6fe6d8f5ea74636a = t551;
    *(uint8_t*)0x6fe6d8f5ea74636a = t551;

    // 0x6fe6d8f5ea746380: add byte ptr [rax], al
    *(uint8_t*)0x6fe6d8f5ea74636a = t552;
    *(uint8_t*)0x6fe6d8f5ea74636a = t552;

    // 0x6fe6d8f5ea746382: add byte ptr [rax], al
    *(uint8_t*)0x6fe6d8f5ea74636a = t553;
    *(uint8_t*)0x6fe6d8f5ea74636a = t553;

    // 0x6fe6d8f5ea746384: add byte ptr [rax], al
    *(uint8_t*)0x6fe6d8f5ea74636a = t554;
    *(uint8_t*)0x6fe6d8f5ea74636a = t554;

    // 0x6fe6d8f5ea746386: add byte ptr [rax], al
    *(uint8_t*)0x6fe6d8f5ea74636a = t555;
    *(uint8_t*)0x6fe6d8f5ea74636a = t555;

    // 0x6fe6d8f5ea746388: add byte ptr [rax], al
    *(uint8_t*)0x6fe6d8f5ea74636a = t556;
    *(uint8_t*)0x6fe6d8f5ea74636a = t556;

    // 0x6fe6d8f5ea74638a: add byte ptr [rax], al
    *(uint8_t*)0x6fe6d8f5ea74636a = t557;
    *(uint8_t*)0x6fe6d8f5ea74636a = t557;

    // 0x6fe6d8f5ea74638c: add byte ptr [rax], al
    *(uint8_t*)0x6fe6d8f5ea74636a = t558;
    *(uint8_t*)0x6fe6d8f5ea74636a = t558;

    // 0x6fe6d8f5ea74638e: add byte ptr [rax], al
    *(uint8_t*)0x6fe6d8f5ea74636a = t559;
    *(uint8_t*)0x6fe6d8f5ea74636a = t559;

    // 0x6fe6d8f5ea746390: add byte ptr [rax], al
    *(uint8_t*)0x6fe6d8f5ea74636a = t560;
    *(uint8_t*)0x6fe6d8f5ea74636a = t560;

    // 0x6fe6d8f5ea746392: add byte ptr [rax], al
    *(uint8_t*)0x6fe6d8f5ea74636a = t561;
    *(uint8_t*)0x6fe6d8f5ea74636a = t561;

    // 0x6fe6d8f5ea746394: add byte ptr [rax], al
    *(uint8_t*)0x6fe6d8f5ea74636a = t562;
    *(uint8_t*)0x6fe6d8f5ea74636a = t562;

    // 0x6fe6d8f5ea746396: add byte ptr [rax], al
    *(uint8_t*)0x6fe6d8f5ea74636a = t563;
    *(uint8_t*)0x6fe6d8f5ea74636a = t563;

    // 0x6fe6d8f5ea746398: add byte ptr [rax], al
    *(uint8_t*)0x6fe6d8f5ea74636a = t564;
    *(uint8_t*)0x6fe6d8f5ea74636a = t564;

    // 0x6fe6d8f5ea74639a: add byte ptr [rax], al
    *(uint8_t*)0x6fe6d8f5ea74636a = t565;
    *(uint8_t*)0x6fe6d8f5ea74636a = t565;

    // 0x6fe6d8f5ea74639c: add byte ptr [rax], al
    *(uint8_t*)0x6fe6d8f5ea74636a = t566;
    *(uint8_t*)0x6fe6d8f5ea74636a = t566;

    // 0x6fe6d8f5ea74639e: add byte ptr [rax], al
    *(uint8_t*)0x6fe6d8f5ea74636a = t567;
    *(uint8_t*)0x6fe6d8f5ea74636a = t567;

    // 0x6fe6d8f5ea7463a0: add byte ptr [rax], al
    *(uint8_t*)0x6fe6d8f5ea74636a = t568;
    *(uint8_t*)0x6fe6d8f5ea74636a = t568;

    // 0x6fe6d8f5ea7463a2: add byte ptr [rax], al
    *(uint8_t*)0x6fe6d8f5ea74636a = t569;
    *(uint8_t*)0x6fe6d8f5ea74636a = t569;

    // 0x6fe6d8f5ea7463a4: add byte ptr [rax], al
    *(uint8_t*)0x6fe6d8f5ea74636a = t570;
    *(uint8_t*)0x6fe6d8f5ea74636a = t570;

    // 0x6fe6d8f5ea7463a6: add byte ptr [rax], al
    *(uint8_t*)0x6fe6d8f5ea74636a = t571;
    *(uint8_t*)0x6fe6d8f5ea74636a = t571;

    // 0x6fe6d8f5ea7463a8: add byte ptr [rax], al
    *(uint8_t*)0x6fe6d8f5ea74636a = t572;
    *(uint8_t*)0x6fe6d8f5ea74636a = t572;

    // 0x6fe6d8f5ea7463aa: add byte ptr [rax], al
    *(uint8_t*)0x6fe6d8f5ea74636a = t573;
    *(uint8_t*)0x6fe6d8f5ea74636a = t573;

    // 0x6fe6d8f5ea7463ac: add byte ptr [rax], al
    *(uint8_t*)0x6fe6d8f5ea74636a = t574;
    *(uint8_t*)0x6fe6d8f5ea74636a = t574;

    // 0x6fe6d8f5ea7463ae: add byte ptr [rax], al
    *(uint8_t*)0x6fe6d8f5ea74636a = t575;
    *(uint8_t*)0x6fe6d8f5ea74636a = t575;

    // 0x6fe6d8f5ea7463b0: add byte ptr [rax], al
    *(uint8_t*)0x6fe6d8f5ea74636a = t576;
    *(uint8_t*)0x6fe6d8f5ea74636a = t576;

    // 0x6fe6d8f5ea7463b2: add byte ptr [rax], al
    *(uint8_t*)0x6fe6d8f5ea74636a = t577;
    *(uint8_t*)0x6fe6d8f5ea74636a = t577;

    // 0x6fe6d8f5ea7463b4: add byte ptr [rax], al
    *(uint8_t*)0x6fe6d8f5ea74636a = t578;
    *(uint8_t*)0x6fe6d8f5ea74636a = t578;

    // 0x6fe6d8f5ea7463b6: add byte ptr [rax], al
    *(uint8_t*)0x6fe6d8f5ea74636a = t579;
    *(uint8_t*)0x6fe6d8f5ea74636a = t579;

    // 0x6fe6d8f5ea7463b8: add byte ptr [rax], al
    *(uint8_t*)0x6fe6d8f5ea74636a = t580;
    *(uint8_t*)0x6fe6d8f5ea74636a = t580;

    // 0x6fe6d8f5ea7463ba: add byte ptr [rax], al
    *(uint8_t*)0x6fe6d8f5ea74636a = t581;
    *(uint8_t*)0x6fe6d8f5ea74636a = t581;

    // 0x6fe6d8f5ea7463bc: add byte ptr [rax], al
    *(uint8_t*)0x6fe6d8f5ea74636a = t582;
    *(uint8_t*)0x6fe6d8f5ea74636a = t582;

    // 0x6fe6d8f5ea7463be: add byte ptr [rax], al
    *(uint8_t*)0x6fe6d8f5ea74636a = t583;
    *(uint8_t*)0x6fe6d8f5ea74636a = t583;
```
