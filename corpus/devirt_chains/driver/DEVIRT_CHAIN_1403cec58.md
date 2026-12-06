# Devirtualized pseudocode — chain driver_1403cec58

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403cec58` |
| seed | `0x794fd61fcbe77e47` |
| insns_emulated | `3684` |
| expected_insns | `1184` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x130c` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1093 |
| raw mem_writes | 6269 |
| stmts after lifting | 2570 |
| constant-only writes before fold | 1381 |
| constant-only writes after fold  | 1381 |
| byte-stores coalesced | 135 |
| stmts killed by DCE | 785 |
| CSE duplicate RHS avoided | 100 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.89 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x130e
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v2403), 0x1)
    t2 = zext<?>(v2955)
    t3 = concat(extract<63:8>(v2956), 0x1)
    t4 = (v4019 & v4017)
    t5 = (v4107 >> 0x26)
    t6 = (v4074 & v4017)
    t7 = (v3020 >> 0x27)
    t8 = zext<?>(v4152)
    t9 = (v4076 & v4017)
   t10 = (v4176 << 0x27)
   t11 = (v4184 | v4161)
   t12 = zext<?>(v4404)
   t13 = (v4444 >> 0x16)
   t14 = zext<?>(v4471)
   t15 = zext<?>(v4474)
   t16 = zext<?>(v4482)
   t17 = zext<?>(v4490)
   t18 = (v4498 >> 0x17)
   t19 = zext<?>(v4514)
   t20 = zext<?>(v4517)
   t21 = zext<?>(v4597)
   t22 = zext<?>(v4628)
   t23 = (v4620 << 0x17)
   t24 = (v4491 | v4636)
   t25 = (v4387 >> 0x2e)
   t26 = concat(0x0, (((~(v4688) & ~(v4692)) == 1) ? 0x1 : 0x0))
   t27 = zext<?>(v4727)
   t28 = (v4912 >> 0x2d)
   t29 = zext<?>(v5008)
   t30 = zext<?>(v5025)
   t31 = (v5042 & v4643)
   t32 = (v5034 << 0x2e)
   t33 = (v5044 - v5058)
   t34 = (v5060 + v5051)
   t35 = (v5104 - v5058)
   t36 = (v5097 + v5106)
   t37 = (v5130 + v5122)
   t38 = (v5142 + v5106)
   t39 = (v5195 + v5187)
   t40 = (v5610 ^ v5606)
   t41 = (v5612 * v5606)
   t42 = (v5623 >> 0x3c)
   t43 = (v5632 >> 0x20)
   t44 = (v5634 >> (zext<64>(extract<7:0>(v5625)) & 0x3f))
   t45 = (v5641 ^ v5619)
   t46 = (v5657 ^ v5655)
   t47 = (v5659 * v5655)
   t48 = (v5670 >> 0x3c)
   t49 = (v5679 >> 0x20)
   t50 = (v5681 >> (zext<64>(extract<7:0>(v5672)) & 0x3f))
   t51 = (v5648 * v5606)
   t52 = (v5688 ^ v5666)
   t53 = (v5699 * v5655)
   t54 = (v5695 ^ v5706)
   t55 = (v5719 ^ v5717)
   t56 = (v5721 * v5717)
   t57 = (v5732 >> 0x3c)
   t58 = (v5741 >> 0x20)
   t59 = (v5743 >> (zext<64>(extract<7:0>(v5734)) & 0x3f))
   t60 = (v5757 ^ v5710)
   t61 = (v5750 ^ v5728)
   t62 = (v5766 * v5717)
   t63 = (v5773 ^ v5706)
   t64 = (v5784 ^ v5777)
   t65 = (v5786 | v5759)
   t66 = concat(0x0, ((v5838 == 1) ? 0x1 : 0x0))
   t67 = (v5844 ^ v5842)
   t68 = (v5848 * v5842)
   t69 = (v5859 >> 0x3c)
   t70 = (v5868 >> 0x20)
   t71 = (v5870 >> (zext<64>(extract<7:0>(v5861)) & 0x3f))
   t72 = (v5877 ^ v5855)
   t73 = (v5891 * v5842)
   t74 = (v5898 ^ v5706)
   t75 = concat(0x0, ((v5924 == 1) ? 0x1 : 0x0))
   t76 = (v5932 ^ v5930)
   t77 = (v5934 * v5930)
   t78 = (v5945 >> 0x3c)
   t79 = (v5954 >> 0x20)
   t80 = (v5956 >> (zext<64>(extract<7:0>(v5947)) & 0x3f))
   t81 = (v5963 ^ v5941)
   t82 = (v5990 * v5930)
   t83 = (v5997 ^ v5706)
   t84 = (v6024 + v6016)
   t85 = (v6487 ^ v6483)
   t86 = (v6489 * v6483)
   t87 = (v6500 >> 0x3c)
   t88 = (v6509 >> 0x20)
   t89 = (v6511 >> (zext<64>(extract<7:0>(v6502)) & 0x3f))
   t90 = (v6518 ^ v6496)
   t91 = (v6535 * v6483)
   t92 = (v6548 ^ v6546)
   t93 = (v6550 * v6546)
   t94 = (v6561 >> 0x3c)
   t95 = (v6570 >> 0x20)
   t96 = (v6572 >> (zext<64>(extract<7:0>(v6563)) & 0x3f))
   t97 = (v6579 ^ v6557)
   t98 = (v6586 * v6546)
   t99 = (v6542 ^ v6593)
  t100 = (v6604 ^ v6597)
  t101 = (v6615 ^ v6613)
  t102 = (v6617 * v6613)
  t103 = (v6628 >> 0x3c)
  t104 = (v6637 >> 0x20)
  t105 = (v6639 >> (zext<64>(extract<7:0>(v6630)) & 0x3f))
  t106 = (v6646 ^ v6624)
  t107 = (v6653 * v6613)
  t108 = (v6660 ^ v6593)
  t109 = (v6673 ^ v6671)
  t110 = (v6675 * v6671)
  t111 = (v6686 >> 0x3c)
  t112 = (v6695 >> 0x20)
  t113 = (v6697 >> (zext<64>(extract<7:0>(v6688)) & 0x3f))
  t114 = (v6711 ^ v6664)
  t115 = (v6713 | v6606)
  t116 = (v6704 ^ v6682)
  t117 = (v6727 * v6671)
  t118 = (v6734 ^ v6593)
  t119 = (v6745 ^ v6738)
  t120 = (v6747 | v6720)
  t121 = concat(0x0, ((v6835 == 1) ? 0x1 : 0x0))
  t122 = (v6485 ^ v6865)
  t123 = (v6867 * v6865)
  t124 = (v6878 >> 0x3c)
  t125 = (v6887 >> 0x20)
  t126 = (v6889 >> (zext<64>(extract<7:0>(v6880)) & 0x3f))
  t127 = (v6896 ^ v6874)
  t128 = (v6903 * v6865)
  t129 = (v6910 ^ v6593)
  t130 = (v6953 + v6945)
  t131 = (v7050 - v7048)
  t132 = (v7074 - v7064)
  t133 = (v7034 ^ v7048)
  t134 = (v7097 - v7136)
  t135 = (v7129 - v7136)
  t136 = zext<?>(v7253)
  t137 = zext<?>(v7256)
  t138 = zext<?>(v7264)
  t139 = zext<?>(v7273)
  t140 = zext<?>(v7278)
  t141 = zext<?>(v7286)
  t142 = zext<?>(v7295)
  t143 = zext<?>(v7298)
  t144 = zext<?>(v7307)
  t145 = (v7072 >> 0x18)
  t146 = (v7322 >> 0x17)
  t147 = zext<?>(v7331)
  t148 = concat(0x0, ((v7348 == 1) ? 0x1 : 0x0))
  t149 = concat(0x0, (((~(v7365) & ~(v7369)) == 1) ? 0x1 : 0x0))
  t150 = zext<?>(v7373)
  t151 = zext<?>(v7384)
  t152 = zext<?>(v7389)
  t153 = zext<?>(v7398)
  t154 = (v7399 << 0x18)
  t155 = (v7308 | v7409)
  t156 = zext<?>(v7423)
  t157 = zext<?>(v7431)
  t158 = (v7439 >> 0x30)
  t159 = (v7251 >> 0x2f)
  t160 = zext<?>(v7455)
  t161 = concat(0x0, ((v7472 == 1) ? 0x1 : 0x0))
  t162 = concat(0x0, ((v7492 == 1) ? 0x1 : 0x0))
  t163 = zext<?>(v7496)
  t164 = zext<?>(v7504)
  t165 = zext<?>(v7512)
  t166 = zext<?>(v7521)
  t167 = concat(0x0, ((v7542 == 1) ? 0x1 : 0x0))
  t168 = zext<?>(v7546)
  t169 = concat(0x0, (((~(v7563) & ~(v7567)) == 1) ? 0x1 : 0x0))
  t170 = zext<?>(v7605)
  t171 = zext<?>(v7613)
  t172 = zext<?>(v7621)
  t173 = zext<?>(v7630)
  t174 = zext<?>(v7639)
  t175 = (v7640 << 0x30)
  t176 = (v7416 & v7655)
  t177 = (v7657 | v7648)
  t178 = (v7751 - v7664)
  t179 = (v7761 + v7664)
  t180 = (v8004 - v7997)
  t181 = (v8014 + v7997)
  t182 = (v8052 - v8054)
  t183 = -(v8064)
  t184 = (v8165 - v8158)
  t185 = (v8175 + v8167)
  t186 = (v8187 + v8195)
  t187 = (v8207 - v8209)
  t188 = concat(extract<63:8>(v8302), 0x1)
  t189 = (v8362 + v8209)
  t190 = (v8394 - v8387)
  t191 = (v8404 + v8396)
  t192 = (v8416 + v8424)
  t193 = (v8447 - v8449)
  t194 = (v8459 + v8449)
  t195 = (v8482 - v7664)
  t196 = (v8492 + v7664)
  t197 = (v8533 - v8531)
  t198 = (v8531 + v8561)
  t199 = (v8517 - v8565)
  t200 = (v8581 + v8573)
  t201 = (v8611 - v8603)
  t202 = (v8621 - v8595)
  t203 = extract<63:56>(v2048)
  t204 = extract<55:48>(v2048)
  t205 = extract<47:40>(v2048)
  t206 = extract<39:32>(v2048)
  t207 = extract<31:24>(v2048)
  t208 = extract<23:16>(v2048)
  t209 = extract<15:8>(v2048)
  t210 = extract<63:56>(v2050)
  t211 = extract<55:48>(v2050)
  t212 = extract<47:40>(v2050)
  t213 = extract<39:32>(v2050)
  t214 = extract<31:24>(v2050)
  t215 = extract<23:16>(v2050)
  t216 = extract<15:8>(v2050)
  t217 = extract<63:56>(v2054)
  t218 = extract<55:48>(v2054)
  t219 = extract<47:40>(v2054)
  t220 = extract<39:32>(v2054)
  t221 = extract<31:24>(v2054)
  t222 = extract<23:16>(v2054)
  t223 = extract<15:8>(v2054)
  t224 = extract<63:56>(v2058)
  t225 = extract<55:48>(v2058)
  t226 = extract<47:40>(v2058)
  t227 = extract<39:32>(v2058)
  t228 = extract<31:24>(v2058)
  t229 = extract<23:16>(v2058)
  t230 = extract<15:8>(v2058)
  t231 = extract<63:56>(v2056)
  t232 = extract<55:48>(v2056)
  t233 = extract<47:40>(v2056)
  t234 = extract<39:32>(v2056)
  t235 = extract<31:24>(v2056)
  t236 = extract<23:16>(v2056)
  t237 = extract<15:8>(v2056)
  t238 = extract<63:56>(v2051)
  t239 = extract<55:48>(v2051)
  t240 = extract<47:40>(v2051)
  t241 = extract<39:32>(v2051)
  t242 = extract<31:24>(v2051)
  t243 = extract<23:16>(v2051)
  t244 = extract<15:8>(v2051)
  t245 = extract<63:56>(v2053)
  t246 = extract<55:48>(v2053)
  t247 = extract<47:40>(v2053)
  t248 = extract<39:32>(v2053)
  t249 = extract<31:24>(v2053)
  t250 = extract<23:16>(v2053)
  t251 = extract<15:8>(v2053)
  t252 = extract<63:56>(v2055)
  t253 = extract<55:48>(v2055)
  t254 = extract<47:40>(v2055)
  t255 = extract<39:32>(v2055)
  t256 = extract<31:24>(v2055)
  t257 = extract<23:16>(v2055)
  t258 = extract<15:8>(v2055)
  t259 = extract<63:56>(v2057)
  t260 = extract<55:48>(v2057)
  t261 = extract<47:40>(v2057)
  t262 = extract<39:32>(v2057)
  t263 = extract<31:24>(v2057)
  t264 = extract<23:16>(v2057)
  t265 = extract<15:8>(v2057)
  t266 = extract<63:56>(v2403)
  t267 = extract<55:48>(v2403)
  t268 = extract<47:40>(v2403)
  t269 = extract<39:32>(v2403)
  t270 = extract<31:24>(v2403)
  t271 = extract<23:16>(v2403)
  t272 = extract<15:8>(v2403)
  t273 = extract<63:56>(v2059)
  t274 = extract<55:48>(v2059)
  t275 = extract<47:40>(v2059)
  t276 = extract<39:32>(v2059)
  t277 = extract<31:24>(v2059)
  t278 = extract<23:16>(v2059)
  t279 = extract<15:8>(v2059)
  t280 = extract<63:56>(v2049)
  t281 = extract<55:48>(v2049)
  t282 = extract<47:40>(v2049)
  t283 = extract<39:32>(v2049)
  t284 = extract<31:24>(v2049)
  t285 = extract<23:16>(v2049)
  t286 = extract<15:8>(v2049)
  t287 = extract<63:56>(v2805)
  t288 = extract<55:48>(v2805)
  t289 = extract<47:40>(v2805)
  t290 = extract<39:32>(v2805)
  t291 = extract<31:24>(v2805)
  t292 = extract<23:16>(v2805)
  t293 = extract<15:8>(v2805)
  t294 = extract<63:56>(v2818)
  t295 = extract<55:48>(v2818)
  t296 = extract<47:40>(v2818)
  t297 = extract<39:32>(v2818)
  t298 = extract<31:24>(v2818)
  t299 = extract<23:16>(v2818)
  t300 = extract<15:8>(v2818)
  t301 = extract<31:0>(v2917)
  t302 = extract<63:56>(v3022)
  t303 = extract<55:48>(v3022)
  t304 = extract<47:40>(v3022)
  t305 = extract<39:32>(v3022)
  t306 = extract<31:24>(v3022)
  t307 = extract<23:16>(v3022)
  t308 = extract<15:8>(v3022)
  t309 = extract<63:56>(v3048)
  t310 = extract<55:48>(v3048)
  t311 = extract<47:40>(v3048)
  t312 = extract<39:32>(v3048)
  t313 = extract<31:24>(v3048)
  t314 = extract<23:16>(v3048)
  t315 = extract<15:8>(v3048)
  t316 = extract<63:56>(v3074)
  t317 = extract<55:48>(v3074)
  t318 = extract<47:40>(v3074)
  t319 = extract<39:32>(v3074)
  t320 = extract<31:24>(v3074)
  t321 = extract<23:16>(v3074)
  t322 = extract<15:8>(v3074)
  t323 = extract<63:56>(v3087)
  t324 = extract<55:48>(v3087)
  t325 = extract<47:40>(v3087)
  t326 = extract<39:32>(v3087)
  t327 = extract<31:24>(v3087)
  t328 = extract<23:16>(v3087)
  t329 = extract<15:8>(v3087)
  t330 = extract<63:56>(v3100)
  t331 = extract<55:48>(v3100)
  t332 = extract<47:40>(v3100)
  t333 = extract<39:32>(v3100)
  t334 = extract<31:24>(v3100)
  t335 = extract<23:16>(v3100)
  t336 = extract<15:8>(v3100)
  t337 = extract<63:56>(v3113)
  t338 = extract<55:48>(v3113)
  t339 = extract<47:40>(v3113)
  t340 = extract<39:32>(v3113)
  t341 = extract<31:24>(v3113)
  t342 = extract<23:16>(v3113)
  t343 = extract<15:8>(v3113)
  t344 = extract<63:56>(v3126)
  t345 = extract<55:48>(v3126)
  t346 = extract<47:40>(v3126)
  t347 = extract<39:32>(v3126)
  t348 = extract<31:24>(v3126)
  t349 = extract<23:16>(v3126)
  t350 = extract<15:8>(v3126)
  t351 = extract<63:56>(v3139)
  t352 = extract<55:48>(v3139)
  t353 = extract<47:40>(v3139)
  t354 = extract<39:32>(v3139)
  t355 = extract<31:24>(v3139)
  t356 = extract<23:16>(v3139)
  t357 = extract<15:8>(v3139)
  t358 = extract<63:56>(v3020)
  t359 = extract<55:48>(v3020)
  t360 = extract<47:40>(v3020)
  t361 = extract<39:32>(v3020)
  t362 = extract<31:24>(v3020)
  t363 = extract<23:16>(v3020)
  t364 = extract<15:8>(v3020)
  t365 = extract<63:56>(v3372)
  t366 = extract<55:48>(v3372)
  t367 = extract<47:40>(v3372)
  t368 = extract<39:32>(v3372)
  t369 = extract<31:24>(v3372)
  t370 = extract<23:16>(v3372)
  t371 = extract<15:8>(v3372)
  t372 = (v4130 - v4021)
  t373 = (extract<31:0>(v4137) + zext<?>(v4146))
  t374 = extract<63:56>(v4191)
  t375 = extract<55:48>(v4191)
  t376 = extract<47:40>(v4191)
  t377 = extract<39:32>(v4191)
  t378 = extract<31:24>(v4191)
  t379 = extract<23:16>(v4191)
  t380 = extract<15:8>(v4191)
  t381 = extract<31:0>(v4387)
  t382 = (v4471 & 0x7fffff)
  t383 = (v4404 & 0x7fffff)
  t384 = extract<31:0>(v4500)
  t385 = (extract<31:0>(v4500) & 0x7fffff)
  t386 = extract<63:56>(v4568)
  t387 = extract<55:48>(v4568)
  t388 = extract<47:40>(v4568)
  t389 = extract<39:32>(v4568)
  t390 = extract<31:24>(v4568)
  t391 = extract<23:16>(v4568)
  t392 = extract<15:8>(v4568)
  t393 = (v4514 & 0x7fffff)
  t394 = extract<31:24>(v4597)
  t395 = extract<23:16>(v4597)
  t396 = extract<15:8>(v4597)
  t397 = (0x7fffff & v4514)
  t398 = extract<63:56>(v4643)
  t399 = extract<55:48>(v4643)
  t400 = extract<47:40>(v4643)
  t401 = extract<39:32>(v4643)
  t402 = extract<31:24>(v4643)
  t403 = extract<23:16>(v4643)
  t404 = extract<15:8>(v4643)
  t405 = extract<63:56>(v4661)
  t406 = extract<55:48>(v4661)
  t407 = extract<47:40>(v4661)
  t408 = extract<39:32>(v4661)
  t409 = extract<31:24>(v4661)
  t410 = extract<23:16>(v4661)
  t411 = extract<15:8>(v4661)
  t412 = (v4517 - v4597)
  t413 = extract<31:0>(v4694)
  t414 = extract<31:0>(v4661)
  t415 = (v5008 + v4727)
  t416 = extract<63:56>(v5068)
  t417 = extract<55:48>(v5068)
  t418 = extract<47:40>(v5068)
  t419 = extract<39:32>(v5068)
  t420 = extract<31:24>(v5068)
  t421 = extract<23:16>(v5068)
  t422 = extract<15:8>(v5068)
  t423 = extract<63:56>(v5209)
  t424 = extract<55:48>(v5209)
  t425 = extract<47:40>(v5209)
  t426 = extract<39:32>(v5209)
  t427 = extract<31:24>(v5209)
  t428 = extract<23:16>(v5209)
  t429 = extract<15:8>(v5209)
  t430 = (v5902 - v5909)
  t431 = extract<63:56>(v7090)
  t432 = extract<55:48>(v7090)
  t433 = extract<47:40>(v7090)
  t434 = extract<39:32>(v7090)
  t435 = extract<31:24>(v7090)
  t436 = extract<23:16>(v7090)
  t437 = extract<15:8>(v7090)
  t438 = extract<63:56>(v7232)
  t439 = extract<55:48>(v7232)
  t440 = extract<47:40>(v7232)
  t441 = extract<39:32>(v7232)
  t442 = extract<31:24>(v7232)
  t443 = extract<23:16>(v7232)
  t444 = extract<15:8>(v7232)
  t445 = extract<31:0>(v7251)
  t446 = (v7253 & 0x5daf0a)
  t447 = (v7256 + v7256)
  t448 = extract<31:0>((0xffffffffffddaf0a + v7072))
  t449 = (v7273 & 0xffffff)
  t450 = -(v7264)
  t451 = extract<31:0>((v7072 + v7287))
  t452 = (v7295 + 0xffddaf0a)
  t453 = (v7298 & 0xffffff)
  t454 = (extract<31:0>(v7324) & 0xffd7295f)
  t455 = (v7278 - 0xddaf0a)
  t456 = (v7307 - v7278)
  t457 = (extract<31:0>(v7315) + extract<31:0>(v7354))
  t458 = extract<31:0>((v7374 + v7382))
  t459 = (v7384 - v7331)
  t460 = (v7389 - extract<31:0>(v7371))
  t461 = (v7384 & 0xffffff)
  t462 = (v7398 & 0xffffff)
  t463 = (extract<31:0>(v7448) & 0x1c6b0)
  t464 = (v7423 - 0x6b94af)
  t465 = (v7373 & 0xffffff)
  t466 = (extract<31:0>(v7494) & extract<31:0>(v7354))
  t467 = (v7496 | extract<31:0>(v7478))
  t468 = (v7331 + extract<31:0>(v7371))
  t469 = -(v7512)
  t470 = (v7521 & 0xffffff)
  t471 = (extract<31:0>(v7544) & extract<31:0>(v7371))
  t472 = (v7431 - v7423)
  t473 = extract<63:56>(v7592)
  t474 = extract<55:48>(v7592)
  t475 = extract<47:40>(v7592)
  t476 = extract<39:32>(v7592)
  t477 = extract<31:24>(v7592)
  t478 = extract<23:16>(v7592)
  t479 = extract<15:8>(v7592)
  t480 = (extract<31:0>(v7586) | v7546)
  t481 = (v7605 | v7455)
  t482 = (v7504 + extract<31:0>(v7441))
  t483 = (v7621 - v7613)
  t484 = (v7630 + 0x6358)
  t485 = extract<63:56>(v7765)
  t486 = extract<55:48>(v7765)
  t487 = extract<47:40>(v7765)
  t488 = extract<39:32>(v7765)
  t489 = extract<31:24>(v7765)
  t490 = extract<23:16>(v7765)
  t491 = extract<15:8>(v7765)
  t492 = extract<63:56>(v8018)
  t493 = extract<55:48>(v8018)
  t494 = extract<47:40>(v8018)
  t495 = extract<39:32>(v8018)
  t496 = extract<31:24>(v8018)
  t497 = extract<23:16>(v8018)
  t498 = extract<15:8>(v8018)
  t499 = extract<63:56>(v8265)
  t500 = extract<55:48>(v8265)
  t501 = extract<47:40>(v8265)
  t502 = extract<39:32>(v8265)
  t503 = extract<31:24>(v8265)
  t504 = extract<23:16>(v8265)
  t505 = extract<15:8>(v8265)
  t506 = extract<63:56>(v8278)
  t507 = extract<55:48>(v8278)
  t508 = extract<47:40>(v8278)
  t509 = extract<39:32>(v8278)
  t510 = extract<31:24>(v8278)
  t511 = extract<23:16>(v8278)
  t512 = extract<15:8>(v8278)
  t513 = extract<63:56>(v8302)
  t514 = extract<55:48>(v8302)
  t515 = extract<47:40>(v8302)
  t516 = extract<39:32>(v8302)
  t517 = extract<31:24>(v8302)
  t518 = extract<23:16>(v8302)
  t519 = extract<15:8>(v8302)
  t520 = extract<63:56>(v8148)
  t521 = extract<55:48>(v8148)
  t522 = extract<47:40>(v8148)
  t523 = extract<39:32>(v8148)
  t524 = extract<31:24>(v8148)
  t525 = extract<23:16>(v8148)
  t526 = extract<15:8>(v8148)
  t527 = extract<63:56>(v8199)
  t528 = extract<55:48>(v8199)
  t529 = extract<47:40>(v8199)
  t530 = extract<39:32>(v8199)
  t531 = extract<31:24>(v8199)
  t532 = extract<23:16>(v8199)
  t533 = extract<15:8>(v8199)
  t534 = extract<63:56>(v8366)
  t535 = extract<55:48>(v8366)
  t536 = extract<47:40>(v8366)
  t537 = extract<39:32>(v8366)
  t538 = extract<31:24>(v8366)
  t539 = extract<23:16>(v8366)
  t540 = extract<15:8>(v8366)
  t541 = extract<63:56>(v8428)
  t542 = extract<55:48>(v8428)
  t543 = extract<47:40>(v8428)
  t544 = extract<39:32>(v8428)
  t545 = extract<31:24>(v8428)
  t546 = extract<23:16>(v8428)
  t547 = extract<15:8>(v8428)
  t548 = extract<63:56>(v8463)
  t549 = extract<55:48>(v8463)
  t550 = extract<47:40>(v8463)
  t551 = extract<39:32>(v8463)
  t552 = extract<31:24>(v8463)
  t553 = extract<23:16>(v8463)
  t554 = extract<15:8>(v8463)
  t555 = extract<63:56>(v8496)
  t556 = extract<55:48>(v8496)
  t557 = extract<47:40>(v8496)
  t558 = extract<39:32>(v8496)
  t559 = extract<31:24>(v8496)
  t560 = extract<23:16>(v8496)
  t561 = extract<15:8>(v8496)
  t562 = extract<63:56>(v8659)
  t563 = extract<55:48>(v8659)
  t564 = extract<47:40>(v8659)
  t565 = extract<39:32>(v8659)
  t566 = extract<31:24>(v8659)
  t567 = extract<23:16>(v8659)
  t568 = extract<15:8>(v8659)
  t569 = extract<7:0>(v9017)
  t570 = (0x2 * extract<7:0>(v9017))
  t571 = (0x3 * extract<7:0>(v9017))
  t572 = (0x4 * extract<7:0>(v9017))
  t573 = (0x5 * extract<7:0>(v9017))
  t574 = (0x6 * extract<7:0>(v9017))
  t575 = (0x7 * extract<7:0>(v9017))
  t576 = (0x8 * extract<7:0>(v9017))
  t577 = (0x9 * extract<7:0>(v9017))
  t578 = (0xa * extract<7:0>(v9017))
  t579 = (0xb * extract<7:0>(v9017))
  t580 = (0xc * extract<7:0>(v9017))
  t581 = (0xd * extract<7:0>(v9017))
  t582 = (0xe * extract<7:0>(v9017))
  t583 = (0xf * extract<7:0>(v9017))
  t584 = (0x10 * extract<7:0>(v9017))
  t585 = (0x11 * extract<7:0>(v9017))
  t586 = (0x12 * extract<7:0>(v9017))
  t587 = (0x13 * extract<7:0>(v9017))
  t588 = (0x14 * extract<7:0>(v9017))
  t589 = (0x15 * extract<7:0>(v9017))
  t590 = (0x16 * extract<7:0>(v9017))
  t591 = (0x17 * extract<7:0>(v9017))
  t592 = (0x18 * extract<7:0>(v9017))
  t593 = (0x19 * extract<7:0>(v9017))
  t594 = (0x1a * extract<7:0>(v9017))
  t595 = (0x1b * extract<7:0>(v9017))
  t596 = (0x1c * extract<7:0>(v9017))
  t597 = (0x1d * extract<7:0>(v9017))
  t598 = (0x1e * extract<7:0>(v9017))
  t599 = (0x1f * extract<7:0>(v9017))
  t600 = (0x20 * extract<7:0>(v9017))
  t601 = (0x21 * extract<7:0>(v9017))
  t602 = (0x22 * extract<7:0>(v9017))
  t603 = (0x23 * extract<7:0>(v9017))
  t604 = (0x24 * extract<7:0>(v9017))
  t605 = (0x25 * extract<7:0>(v9017))
  t606 = (0x26 * extract<7:0>(v9017))
  t607 = (0x27 * extract<7:0>(v9017))
  t608 = (0x28 * extract<7:0>(v9017))
  t609 = (0x29 * extract<7:0>(v9017))
  t610 = (0x2a * extract<7:0>(v9017))
  t611 = (0x2b * extract<7:0>(v9017))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1400d2f85: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141766da6: mov rbp, rsp
    rbp = v2770;

    // 0x141766db0: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x141766dbb: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x141766dc7: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x141766dd0: mov r8, qword ptr [r12 + 0x198]
    r8 = v2731;

    // 0x141766e1f: mov r10, qword ptr [r12 + 0xa8]
    r10 = v2315;

    // 0x141766e34: setb bl
    rbx = t1;

    // 0x141766e41: mov rdx, rsi
    rdx = v2931;

    // 0x141766e44: mov r15, rsi
    r15 = v2931;

    // 0x141766e57: mov edx, ebx
    rdx = t2;

    // 0x141766e59: or dl, al
    rdx = t3;

    // 0x141766e5e: imul rsi, rdx
    rsi = v2947;

    // 0x141766e84: mov r13, qword ptr [r12 + 0x50]
    r13 = v2054;

    // 0x141766e89: mov rdx, qword ptr [r12 + 0x88]
    rdx = v2058;

    // 0x141766e95: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x141766ea4: mov rdi, qword ptr [r12 + 0xe8]
    rdi = v2051;

    // 0x141766eb3: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2406;

    // 0x141766ebf: mov rdx, qword ptr [r12 + 0xf8]
    rdx = v2053;

    // 0x141766ece: mov r9, qword ptr [r12 + 0x100]
    r9 = v2055;

    // 0x141766edd: mov r14, qword ptr [r12 + 0x120]
    r14 = v2057;

    // 0x141766eec: mov rdi, qword ptr [r12 + 0x150]
    rdi = v2403;

    // 0x141766efb: mov rbx, qword ptr [r12 + 0x158]
    rbx = v2059;

    // 0x141766f0a: mov rdi, qword ptr [r12 + 0x170]
    rdi = v2049;

    // 0x141766f33: mov r12, r10
    r12 = v2905;

    // 0x141766f36: mov rcx, r10
    rcx = v2905;

    // 0x141766fe4: mov rdx, qword ptr [rbp - 0x10]
    rdx = v3022;

    // 0x141767053: mov r10, rcx
    r10 = v3488;

    // 0x141767073: mov rsi, rdx
    rsi = v3517;

    // 0x1417670a8: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v3035;

    // 0x1417670c2: mov r9, rdi
    r9 = v3597;

    // 0x141767126: mov rdi, rax
    rdi = v2873;

    // 0x141767164: mov rsi, rax
    rsi = v3797;

    // 0x14176718c: add rax, rcx
    rax = v3759;

    // 0x1417671c8: sub rcx, rdx
    rcx = v3902;

    // 0x1417671db: add rax, rdx
    rax = v3928;

    // 0x1417671e2: add rax, rsi
    rax = v3936;

    // 0x1417671ec: mov r11, qword ptr [rbp - 0x58]
    r11 = v3061;

    // 0x1417671f0: mov rcx, r11
    rcx = v3967;

    // 0x141767201: mov rax, rcx
    rax = v3971;

    // 0x141767207: mov rsi, rax
    rsi = v3982;

    // 0x141767236: mov r9, r13
    r9 = v3020;

    // 0x141767239: and r9, rcx
    r9 = t4;

    // 0x14176723c: add rax, rsi
    rax = v3987;

    // 0x141767241: mov r8, rax
    r8 = v4028;

    // 0x141767247: add r8, r8
    r8 = v4046;

    // 0x14176724a: lea rsi, [rax + r13]
    rsi = v3020;

    // 0x141767255: mov rdi, rsi
    rdi = v4061;

    // 0x141767258: sub rsi, r8
    rsi = v4061;

    // 0x14176725b: mov r8, rax
    r8 = v4028;

    // 0x141767268: mov r8, r13
    r8 = v3020;

    // 0x14176726b: shr r8, 0x26
    r8 = t5;

    // 0x141767276: and rdi, rcx
    rdi = t6;

    // 0x141767279: shr r13, 0x27
    r13 = t7;

    // 0x141767280: adc edx, r13d
    rdx = t8;

    // 0x141767283: and rsi, rcx
    rsi = t9;

    // 0x141767289: sbb edx, eax
    rdx = t8;

    // 0x14176728b: shl rdx, 0x27
    rdx = t10;

    // 0x14176728f: or rdx, rsi
    rdx = t11;

    // 0x14176729e: mov r12, r11
    r12 = v3967;

    // 0x1417672a1: mov rsi, r11
    rsi = v3967;

    // 0x1417672a7: mov rdx, qword ptr [rbp - 0x60]
    rdx = v2982;

    // 0x1417672ab: mov rcx, rdx
    rcx = v4222;

    // 0x1417672c6: mov rdi, rdx
    rdi = v4265;

    // 0x1417672d0: mov rbx, rsi
    rbx = v4215;

    // 0x1417672d7: mov rax, rsi
    rax = v4215;

    // 0x1417672e5: mov rdx, rax
    rdx = v4311;

    // 0x1417672ef: mov rax, r12
    rax = v4240;

    // 0x141767305: mov rcx, rbx
    rcx = v4352;

    // 0x141767308: mov r12, rbx
    r12 = v4352;

    // 0x14176730f: add rcx, rdx
    rcx = v4315;

    // 0x141767312: mov rdi, rcx
    rdi = v4367;

    // 0x141767315: add rcx, rax
    rcx = v4345;

    // 0x14176731a: mov r11, qword ptr [rbp - 0xc8]
    r11 = v3074;

    // 0x141767326: lea r8d, [rcx + r11]
    r8 = t12;

    // 0x14176732a: mov r15d, r8d
    r15 = t12;

    // 0x14176732d: sub r8d, eax
    r8 = t12;

    // 0x141767347: mov rdx, r11
    rdx = v4387;

    // 0x14176734a: shr rdx, 0x16
    rdx = t13;

    // 0x14176734e: mov rdi, rcx
    rdi = v4377;

    // 0x14176735d: mov r14d, r11d
    r14 = t14;

    // 0x141767360: and r14d, r13d
    r14 = t15;

    // 0x141767363: and r15d, r13d
    r15 = t16;

    // 0x141767366: and r8d, r13d
    r8 = t17;

    // 0x141767369: mov rsi, r11
    rsi = v4387;

    // 0x14176736c: shr rsi, 0x17
    rsi = t18;

    // 0x141767374: lea eax, [rdi + rsi]
    rax = t19;

    // 0x141767377: and esi, r13d
    rsi = t20;

    // 0x141767393: mov r15, qword ptr [rbp - 0xd0]
    r15 = v3113;

    // 0x14176739e: mov r14, qword ptr [rbp - 0x18]
    r14 = v3661;

    // 0x1417673a6: mov r15, r9
    r15 = v4570;

    // 0x1417673a9: add eax, edx
    rax = t19;

    // 0x1417673ab: mov r14d, eax
    r14 = t19;

    // 0x1417673ae: and r14d, r13d
    r14 = t21;

    // 0x1417673b5: sub eax, ecx
    rax = t19;

    // 0x1417673b7: sub eax, ebx
    rax = t19;

    // 0x1417673b9: and r13d, eax
    r13 = t22;

    // 0x1417673bc: shl rax, 0x17
    rax = t23;

    // 0x1417673c0: or r8, rax
    r8 = t24;

    // 0x1417673c7: shr r11, 0x2e
    r11 = t25;

    // 0x1417673d7: seta al
    rax = t26;

    // 0x1417673e9: or ebx, eax
    rbx = t27;

    // 0x1417673eb: mov r8, qword ptr [rbp - 0xa0]
    r8 = v4240;

    // 0x1417673fa: mov rax, qword ptr [rbp - 0x58]
    rax = v3061;

    // 0x141767409: mov rdi, qword ptr [rbp - 0x60]
    rdi = v2982;

    // 0x141767415: mov r9, r10
    r9 = v4437;

    // 0x141767424: mov r11, qword ptr [rbp - 0x120]
    r11 = v4330;

    // 0x141767431: mov rsi, qword ptr [rbp - 0x90]
    rsi = v4419;

    // 0x141767442: mov r12, r15
    r12 = v4585;

    // 0x141767445: mov r15, qword ptr [rbp - 0x10]
    r15 = v3549;

    // 0x141767449: mov r14, qword ptr [rbp - 0x50]
    r14 = v3684;

    // 0x141767456: mov r8, qword ptr [rbp - 0x28]
    r8 = v4776;

    // 0x141767472: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v3074;

    // 0x141767479: shr rdx, 0x2d
    rdx = t28;

    // 0x1417674a6: add r9d, dword ptr [rbp - 0x88]
    r9 = t29;

    // 0x1417674ad: add r9d, eax
    r9 = t29;

    // 0x1417674b0: add r9d, ebx
    r9 = t30;

    // 0x1417674b3: sub r9d, edi
    r9 = t30;

    // 0x1417674c0: and rax, qword ptr [rbp - 0x18]
    rax = t31;

    // 0x1417674c4: shl r9, 0x2e
    r9 = t32;

    // 0x1417674c8: mov rdi, qword ptr [rbp - 0xf8]
    rdi = v4191;

    // 0x1417674cf: sub rax, rdi
    rax = t33;

    // 0x1417674d2: add rax, r9
    rax = t34;

    // 0x1417674d9: mov r14, qword ptr [rbp - 0x38]
    r14 = v3797;

    // 0x1417674eb: mov r12, qword ptr [rbp - 0xe8]
    r12 = v2831;

    // 0x1417674f5: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v3035;

    // 0x1417674fc: sub rdx, rdi
    rdx = t35;

    // 0x1417674ff: add rcx, rdx
    rcx = t36;

    // 0x141767502: sub rcx, rax
    rcx = v5114;

    // 0x14176750f: add rsi, rcx
    rsi = t37;

    // 0x14176751f: add rcx, rdx
    rcx = t38;

    // 0x141767522: sub rcx, rax
    rcx = v5149;

    // 0x141767525: add rax, rdi
    rax = v5058;

    // 0x141767528: mov r11, qword ptr [rbp - 0x20]
    r11 = v2892;

    // 0x141767530: add rax, rsi
    rax = v5165;

    // 0x141767533: sub rcx, rsi
    rcx = v5157;

    // 0x141767540: add rdx, rcx
    rdx = t39;

    // 0x141767548: add rdx, rax
    rdx = v5179;

    // 0x14176755c: mov r8, qword ptr [rbp - 0x60]
    r8 = v2982;

    // 0x141767560: mov rdx, r8
    rdx = v5230;

    // 0x14176756a: mov rcx, rdx
    rcx = v5241;

    // 0x141767571: mov rsi, rdx
    rsi = v5241;

    // 0x14176757e: mov r9, rsi
    r9 = v5270;

    // 0x14176758b: mov rdi, r8
    rdi = v5230;

    // 0x141767595: mov rcx, rdi
    rcx = v5290;

    // 0x14176759c: mov rdx, rdi
    rdx = v5290;

    // 0x1417675bb: mov rsi, r8
    rsi = v5230;

    // 0x1417675be: mov r10, r8
    r10 = v5230;

    // 0x1417675c8: mov rcx, rsi
    rcx = v5347;

    // 0x1417675cf: mov r8, rsi
    r8 = v5347;

    // 0x1417675fa: mov rsi, r10
    rsi = v5338;

    // 0x141767604: mov rcx, rsi
    rcx = v5414;

    // 0x14176760b: mov r8, rsi
    r8 = v5414;

    // 0x141767656: mov r8, r10
    r8 = v5338;

    // 0x141767660: mov rcx, r8
    rcx = v5525;

    // 0x141767667: mov r9, r8
    r9 = v5525;

    // 0x141767692: mov rbx, rcx
    rbx = v5586;

    // 0x1417676a6: mov r10, qword ptr [rbp - 0xf0]
    r10 = v3126;

    // 0x1417676ad: mov rdx, r10
    rdx = v5608;

    // 0x1417676b0: xor rdx, rdi
    rdx = t40;

    // 0x1417676b3: imul rdx, rdi
    rdx = t41;

    // 0x1417676b7: mov rcx, rdx
    rcx = v5619;

    // 0x1417676ba: shr rcx, 0x3c
    rcx = t42;

    // 0x1417676be: mov rsi, rdx
    rsi = v5619;

    // 0x1417676c1: shr rsi, 0x20
    rsi = t43;

    // 0x1417676c5: shr rsi, cl
    rsi = t44;

    // 0x1417676c8: xor rsi, rdx
    rsi = t45;

    // 0x1417676d5: mov r9, r10
    r9 = v5608;

    // 0x1417676d8: xor r9, r8
    r9 = t46;

    // 0x1417676db: imul r9, r8
    r9 = t47;

    // 0x1417676df: mov rcx, r9
    rcx = v5666;

    // 0x1417676e2: shr rcx, 0x3c
    rcx = t48;

    // 0x1417676e6: mov rdx, r9
    rdx = v5666;

    // 0x1417676e9: shr rdx, 0x20
    rdx = t49;

    // 0x1417676ed: shr rdx, cl
    rdx = t50;

    // 0x1417676f0: imul rsi, rdi
    rsi = t51;

    // 0x1417676f4: xor rdx, r9
    rdx = t52;

    // 0x1417676f7: imul rdx, r8
    rdx = t53;

    // 0x1417676fb: xor rsi, rdx
    rsi = t54;

    // 0x141767708: mov r8, r10
    r8 = v5608;

    // 0x14176770b: xor r8, rdi
    r8 = t55;

    // 0x14176770e: imul r8, rdi
    r8 = t56;

    // 0x141767712: mov rcx, r8
    rcx = v5728;

    // 0x141767715: shr rcx, 0x3c
    rcx = t57;

    // 0x141767719: mov r9, r8
    r9 = v5728;

    // 0x14176771c: shr r9, 0x20
    r9 = t58;

    // 0x141767720: shr r9, cl
    r9 = t59;

    // 0x14176772d: xor rcx, rsi
    rcx = t60;

    // 0x141767730: xor r9, r8
    r9 = t61;

    // 0x141767733: imul r9, rdi
    r9 = t62;

    // 0x141767737: xor r9, rdx
    r9 = t63;

    // 0x141767744: xor rdi, r9
    rdi = t64;

    // 0x14176775b: sub rsi, rax
    rsi = v5806;

    // 0x14176776a: or rdi, rcx
    rdi = t65;

    // 0x14176776d: sete bl
    rbx = t66;

    // 0x14176777a: mov r8, r10
    r8 = v5608;

    // 0x14176777d: mov r13, r10
    r13 = v5608;

    // 0x141767780: xor r8, rdi
    r8 = t67;

    // 0x141767783: imul r8, rdi
    r8 = t68;

    // 0x141767787: mov rcx, r8
    rcx = v5855;

    // 0x14176778a: shr rcx, 0x3c
    rcx = t69;

    // 0x14176778e: mov r9, r8
    r9 = v5855;

    // 0x141767791: shr r9, 0x20
    r9 = t70;

    // 0x141767795: shr r9, cl
    r9 = t71;

    // 0x14176779b: xor r9, r8
    r9 = t72;

    // 0x14176779e: imul r9, rdi
    r9 = t73;

    // 0x1417677a2: xor r9, rdx
    r9 = t74;

    // 0x1417677b4: sete dil
    rdi = t75;

    // 0x1417677b8: mov r10, rdi
    r10 = v5926;

    // 0x1417677c5: mov r8, r13
    r8 = v5846;

    // 0x1417677c8: xor r8, rdi
    r8 = t76;

    // 0x1417677cb: imul r8, rdi
    r8 = t77;

    // 0x1417677cf: mov rcx, r8
    rcx = v5941;

    // 0x1417677d2: shr rcx, 0x3c
    rcx = t78;

    // 0x1417677d6: mov r9, r8
    r9 = v5941;

    // 0x1417677d9: shr r9, 0x20
    r9 = t79;

    // 0x1417677dd: shr r9, cl
    r9 = t80;

    // 0x1417677ea: xor r9, r8
    r9 = t81;

    // 0x1417677ed: imul r9, rdi
    r9 = t82;

    // 0x1417677f1: xor r9, rdx
    r9 = t83;

    // 0x1417677f4: add rsi, rax
    rsi = v5793;

    // 0x1417677f7: sub r9, rsi
    r9 = v6001;

    // 0x141767804: add r15, r9
    r15 = t84;

    // 0x14176780b: add r15, rsi
    r15 = v6008;

    // 0x141767818: mov r10, qword ptr [rbp - 0x58]
    r10 = v3061;

    // 0x14176781c: mov rsi, r10
    rsi = v6048;

    // 0x14176781f: xor rsi, rdi
    rsi = v6046;

    // 0x141767826: mov rcx, rsi
    rcx = v6059;

    // 0x14176782d: mov rdx, rsi
    rdx = v6059;

    // 0x141767834: shr rdx, cl
    rdx = v6074;

    // 0x141767844: mov r9, r10
    r9 = v6048;

    // 0x141767847: mov r14, r10
    r14 = v6048;

    // 0x14176784a: xor r9, r8
    r9 = v6095;

    // 0x141767851: mov rcx, r9
    rcx = v6108;

    // 0x141767858: mov rsi, r9
    rsi = v6108;

    // 0x14176787a: mov r8, r10
    r8 = v6048;

    // 0x14176787d: xor r8, rdi
    r8 = v6159;

    // 0x141767884: mov rcx, r8
    rcx = v6170;

    // 0x14176788b: mov r9, r8
    r9 = v6170;

    // 0x1417678bc: mov rdi, r11
    rdi = v5173;

    // 0x1417678cc: sub rdx, r15
    rdx = v6246;

    // 0x1417678f5: mov r8, r14
    r8 = v6099;

    // 0x1417678f8: xor r8, rdi
    r8 = v6300;

    // 0x1417678ff: mov rcx, r8
    rcx = v6311;

    // 0x141767906: mov r9, r8
    r9 = v6311;

    // 0x14176793f: mov r8, r14
    r8 = v6099;

    // 0x141767942: xor r8, rdi
    r8 = v6387;

    // 0x141767949: mov rcx, r8
    rcx = v6398;

    // 0x141767950: mov r10, r8
    r10 = v6398;

    // 0x141767971: mov rdi, r10
    rdi = v6447;

    // 0x141767974: sub rdi, r15
    rdi = v6465;

    // 0x141767977: sub rdi, rdx
    rdi = v6467;

    // 0x141767984: mov rax, qword ptr [rbp - 0x68]
    rax = v2818;

    // 0x141767988: mov r10, rax
    r10 = v6485;

    // 0x14176798b: xor r10, r8
    r10 = t85;

    // 0x14176798e: imul r10, r8
    r10 = t86;

    // 0x141767992: mov rcx, r10
    rcx = v6496;

    // 0x141767995: shr rcx, 0x3c
    rcx = t87;

    // 0x141767999: mov r9, r10
    r9 = v6496;

    // 0x14176799c: shr r9, 0x20
    r9 = t88;

    // 0x1417679a0: shr r9, cl
    r9 = t89;

    // 0x1417679b0: xor r9, r10
    r9 = t90;

    // 0x1417679b3: imul r9, r8
    r9 = t91;

    // 0x1417679c1: mov r10, rax
    r10 = v6485;

    // 0x1417679c4: xor r10, r8
    r10 = t92;

    // 0x1417679c7: imul r10, r8
    r10 = t93;

    // 0x1417679cb: mov rcx, r10
    rcx = v6557;

    // 0x1417679ce: shr rcx, 0x3c
    rcx = t94;

    // 0x1417679d2: mov rdi, r10
    rdi = v6557;

    // 0x1417679d5: shr rdi, 0x20
    rdi = t95;

    // 0x1417679d9: shr rdi, cl
    rdi = t96;

    // 0x1417679dc: xor rdi, r10
    rdi = t97;

    // 0x1417679df: imul rdi, r8
    rdi = t98;

    // 0x1417679e3: xor r9, rdi
    r9 = t99;

    // 0x1417679f0: xor r8, r9
    r8 = t100;

    // 0x1417679fd: mov r11, rax
    r11 = v6485;

    // 0x141767a00: xor r11, r10
    r11 = t101;

    // 0x141767a03: imul r11, r10
    r11 = t102;

    // 0x141767a07: mov rcx, r11
    rcx = v6624;

    // 0x141767a0a: shr rcx, 0x3c
    rcx = t103;

    // 0x141767a0e: mov r9, r11
    r9 = v6624;

    // 0x141767a11: shr r9, 0x20
    r9 = t104;

    // 0x141767a15: shr r9, cl
    r9 = t105;

    // 0x141767a18: xor r9, r11
    r9 = t106;

    // 0x141767a1b: imul r9, r10
    r9 = t107;

    // 0x141767a1f: xor r9, rdi
    r9 = t108;

    // 0x141767a2c: mov r11, rax
    r11 = v6485;

    // 0x141767a2f: xor r11, r10
    r11 = t109;

    // 0x141767a32: imul r11, r10
    r11 = t110;

    // 0x141767a36: mov rcx, r11
    rcx = v6682;

    // 0x141767a39: shr rcx, 0x3c
    rcx = t111;

    // 0x141767a3d: mov rbx, r11
    rbx = v6682;

    // 0x141767a40: shr rbx, 0x20
    rbx = t112;

    // 0x141767a44: shr rbx, cl
    rbx = t113;

    // 0x141767a51: xor rcx, r9
    rcx = t114;

    // 0x141767a54: or rcx, r8
    rcx = t115;

    // 0x141767a57: xor rbx, r11
    rbx = t116;

    // 0x141767a5a: imul rbx, r10
    rbx = t117;

    // 0x141767a5e: xor rbx, rdi
    rbx = t118;

    // 0x141767a6b: xor r8, rbx
    r8 = t119;

    // 0x141767a82: mov r10, qword ptr [rbp - 0x30]
    r10 = v2873;

    // 0x141767a8d: add r9, r15
    r9 = v6038;

    // 0x141767a9a: sub r11, r9
    r11 = v6803;

    // 0x141767aa8: or r8, rcx
    r8 = t120;

    // 0x141767aab: mov rcx, qword ptr [rbp - 0x108]
    rcx = v3517;

    // 0x141767ab6: mov r8, qword ptr [rbp - 0x40]
    r8 = v3699;

    // 0x141767ac4: sete r14b
    r14 = t121;

    // 0x141767ad5: xor rax, r8
    rax = t122;

    // 0x141767ad8: imul rax, r8
    rax = t123;

    // 0x141767adc: mov rcx, rax
    rcx = v6874;

    // 0x141767adf: shr rcx, 0x3c
    rcx = t124;

    // 0x141767ae3: mov rbx, rax
    rbx = v6874;

    // 0x141767ae6: shr rbx, 0x20
    rbx = t125;

    // 0x141767aea: shr rbx, cl
    rbx = t126;

    // 0x141767aed: xor rbx, rax
    rbx = t127;

    // 0x141767af0: imul rbx, r8
    rbx = t128;

    // 0x141767af4: xor rbx, rdi
    rbx = t129;

    // 0x141767af7: sub rbx, r15
    rbx = v6914;

    // 0x141767afa: sub rbx, rdx
    rbx = v6921;

    // 0x141767afd: sub rbx, rsi
    rbx = v6929;

    // 0x141767b00: sub rbx, r11
    rbx = v6937;

    // 0x141767b0d: add rax, rbx
    rax = t130;

    // 0x141767b10: add r9, qword ptr [rbp - 0x118]
    r9 = v2792;

    // 0x141767b17: add r9, r11
    r9 = v6963;

    // 0x141767b2f: add rcx, rax
    rcx = v6981;

    // 0x141767b50: mov rax, qword ptr [rbp - 0x48]
    rax = v3714;

    // 0x141767b58: mov r9, qword ptr [rax + rcx]
    r9 = v6837;

    // 0x141767b5c: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v3113;

    // 0x141767b63: mov r8, qword ptr [rbp - 0xb0]
    r8 = v3020;

    // 0x141767b6a: sub r8, rcx
    r8 = t131;

    // 0x141767b72: add r8, rcx
    r8 = v7048;

    // 0x141767b75: mov rdi, qword ptr [rbp - 0x100]
    rdi = v2805;

    // 0x141767b7c: mov r10, rdi
    r10 = v7072;

    // 0x141767b7f: sub r10, r8
    r10 = t132;

    // 0x141767b82: mov rax, qword ptr [rbp - 0x38]
    rax = v5972;

    // 0x141767b8a: xor rdx, rcx
    rdx = t133;

    // 0x141767b8d: mov rsi, rdx
    rsi = v7090;

    // 0x141767ba0: mov rdx, r9
    rdx = v7046;

    // 0x141767ba6: lea rcx, [r8 + rax]
    rcx = v7064;

    // 0x141767baa: sub rsi, rcx
    rsi = t134;

    // 0x141767bad: sub rdx, rcx
    rdx = t135;

    // 0x141767bb0: or r13, qword ptr [rbp - 0x50]
    r13 = v6256;

    // 0x141767bbc: add rax, rsi
    rax = v7172;

    // 0x141767bbf: sub rdx, rsi
    rdx = v7146;

    // 0x141767bc2: add r8, rax
    r8 = v7064;

    // 0x141767bc5: sub r10, rax
    r10 = v7076;

    // 0x141767bcd: add r8, rdx
    r8 = v7192;

    // 0x141767bd0: sub r10, rdx
    r10 = v7200;

    // 0x141767bd7: add r10, r8
    r10 = v7212;

    // 0x141767bde: mov rsi, rdi
    rsi = v7072;

    // 0x141767be1: mov eax, esi
    rax = t136;

    // 0x141767be3: and eax, 0x5daf0a
    rax = t137;

    // 0x141767be8: add eax, eax
    rax = t138;

    // 0x141767bea: lea edx, [rdi - 0x2250f6]
    rdx = t139;

    // 0x141767bf6: and edx, r14d
    rdx = t140;

    // 0x141767bf9: neg eax
    rax = t141;

    // 0x141767bfb: lea r11d, [rdi + rax]
    r11 = t142;

    // 0x141767bff: add r11d, 0xffddaf0a
    r11 = t143;

    // 0x141767c06: and r11d, r14d
    r11 = t144;

    // 0x141767c09: shr rdi, 0x18
    rdi = t145;

    // 0x141767c0d: mov rcx, rsi
    rcx = v7251;

    // 0x141767c10: shr rcx, 0x17
    rcx = t146;

    // 0x141767c14: and ecx, 0xffd7295f
    rcx = t147;

    // 0x141767c23: setb r15b
    r15 = t148;

    // 0x141767c2c: seta bl
    rbx = t149;

    // 0x141767c2f: add edi, r15d
    rdi = t150;

    // 0x141767c37: lea edx, [rdi + rax]
    rdx = t151;

    // 0x141767c3a: mov r12d, edx
    r12 = t151;

    // 0x141767c3d: sub edx, ecx
    rdx = t152;

    // 0x141767c3f: sub edx, ebx
    rdx = t153;

    // 0x141767c41: mov r8d, edx
    r8 = t153;

    // 0x141767c44: shl rdx, 0x18
    rdx = t154;

    // 0x141767c48: or r11, rdx
    r11 = t155;

    // 0x141767c4b: and r12d, r14d
    r12 = t156;

    // 0x141767c4e: and r8d, r14d
    r8 = t157;

    // 0x141767c51: mov r13, rsi
    r13 = v7251;

    // 0x141767c54: shr r13, 0x30
    r13 = t158;

    // 0x141767c58: shr rsi, 0x2f
    rsi = t159;

    // 0x141767c5c: and esi, 0x1c6b0
    rsi = t160;

    // 0x141767c67: setb dl
    rdx = t161;

    // 0x141767c72: sete al
    rax = t162;

    // 0x141767c75: and eax, r15d
    rax = t163;

    // 0x141767c78: or eax, edx
    rax = t164;

    // 0x141767c7a: add ecx, ebx
    rcx = t165;

    // 0x141767c7c: neg ecx
    rcx = t166;

    // 0x141767c86: sete dl
    rdx = t167;

    // 0x141767c89: and edx, ebx
    rdx = t168;

    // 0x141767c90: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v3729;

    // 0x141767c9b: mov rdi, qword ptr [rdi + r8]
    rdi = v6837;

    // 0x141767ca6: seta cl
    rcx = t169;

    // 0x141767cb3: mov rbx, qword ptr [rbp - 0x128]
    rbx = v3948;

    // 0x141767cba: mov r15, qword ptr [rbp - 0xa0]
    r15 = v5209;

    // 0x141767cc5: or ecx, edx
    rcx = t170;

    // 0x141767cc7: or ecx, esi
    rcx = t171;

    // 0x141767cc9: add eax, r13d
    rax = t172;

    // 0x141767ccc: sub eax, ecx
    rax = t173;

    // 0x141767cce: add eax, 0x6358
    rax = t174;

    // 0x141767cd3: shl rax, 0x30
    rax = t175;

    // 0x141767ce1: and r11, r15
    r11 = t176;

    // 0x141767ce4: or r11, rax
    r11 = t177;

    // 0x141767cf1: mov r10, qword ptr [rbp - 0xe8]
    r10 = v2831;

    // 0x141767cfb: mov rcx, qword ptr [rbp - 0x60]
    rcx = v2982;

    // 0x141767d28: mov rax, qword ptr [rbp - 0x40]
    rax = v6858;

    // 0x141767d2c: or rdi, rax
    rdi = v7723;

    // 0x141767d2f: imul rdx, rdi
    rdx = v7694;

    // 0x141767d36: mov rdx, qword ptr [rbp - 0x68]
    rdx = v2818;

    // 0x141767d3a: sub rdx, r11
    rdx = t178;

    // 0x141767d3d: imul rdx, rdi
    rdx = v7753;

    // 0x141767d41: add rdx, r11
    rdx = t179;

    // 0x141767d4e: mov rsi, r9
    rsi = v7046;

    // 0x141767dc4: or r9, r8
    r9 = v7983;

    // 0x141767dc7: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v3048;

    // 0x141767dce: sub rdx, r9
    rdx = t180;

    // 0x141767dd1: imul rdx, rdi
    rdx = v8006;

    // 0x141767dd5: add rdx, r9
    rdx = t181;

    // 0x141767ddf: mov r8, qword ptr [rbp - 0x28]
    r8 = v5068;

    // 0x141767de8: mov rdx, qword ptr [rbp - 0x48]
    rdx = v7154;

    // 0x141767dec: or rdx, qword ptr [rbp - 0x38]
    rdx = v5972;

    // 0x141767df0: mov r9, qword ptr [rbp - 0x108]
    r9 = v3517;

    // 0x141767df7: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v4191;

    // 0x141767dfe: sub r9, rsi
    r9 = t182;

    // 0x141767e01: add rsi, r8
    rsi = v8054;

    // 0x141767e04: mov rbx, r8
    rbx = v8039;

    // 0x141767e07: mov r8, qword ptr [rbp - 0x58]
    r8 = v3061;

    // 0x141767e0b: sub r8, rsi
    r8 = t183;

    // 0x141767e12: sub r9, rdx
    r9 = v8056;

    // 0x141767e15: sub r9, rbx
    r9 = v8088;

    // 0x141767e18: sub r8, rdx
    r8 = v8076;

    // 0x141767e1b: add rdx, rsi
    rdx = v8064;

    // 0x141767e1e: mov rbx, qword ptr [rbp - 0x20]
    rbx = v6813;

    // 0x141767e26: sub r8, r9
    r8 = v8104;

    // 0x141767e29: add rdx, r9
    rdx = v8112;

    // 0x141767e2c: mov r14, rax
    r14 = v7730;

    // 0x141767e33: add rdx, r8
    rdx = v8134;

    // 0x141767e43: mov r9, qword ptr [rbp - 0xc8]
    r9 = v3074;

    // 0x141767e4a: sub r9, rsi
    r9 = t184;

    // 0x141767e57: add r8, r9
    r8 = t185;

    // 0x141767e67: imul r8, rdi
    r8 = v8177;

    // 0x141767e6b: add r9, r8
    r9 = t186;

    // 0x141767e6e: mov rsi, qword ptr [rbp - 0x110]
    rsi = v3087;

    // 0x141767e75: mov rax, qword ptr [rbp - 0xb0]
    rax = v7090;

    // 0x141767e7c: sub rsi, rax
    rsi = t187;

    // 0x141767e7f: mov r8, r14
    r8 = v8142;

    // 0x141767e82: or r8, rbx
    r8 = v8120;

    // 0x141767e93: mov r15, qword ptr [rbp - 0x88]
    r15 = v6367;

    // 0x141767ea1: mov r15, qword ptr [rbp - 0x130]
    r15 = v2673;

    // 0x141767ea8: mov r14, qword ptr [rbp - 0x30]
    r14 = v7004;

    // 0x141767eaf: mov r14, qword ptr [rbp - 0x78]
    r14 = v7232;

    // 0x141767eb7: mov r14, qword ptr [rbp - 0x68]
    r14 = v7765;

    // 0x141767ec3: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v8018;

    // 0x141767edf: setne cl
    rcx = t188;

    // 0x141767ee2: or cl, r12b
    rcx = t188;

    // 0x141767ee5: and cl, bl
    rcx = t188;

    // 0x141767eea: or rcx, r8
    rcx = v8353;

    // 0x141767eed: imul rcx, rsi
    rcx = v8211;

    // 0x141767ef1: add rcx, rax
    rcx = t189;

    // 0x141767f08: mov rsi, qword ptr [rbp - 0x138]
    rsi = v3100;

    // 0x141767f0f: sub rsi, rcx
    rsi = t190;

    // 0x141767f1c: add rdx, rsi
    rdx = t191;

    // 0x141767f2c: imul rdx, rdi
    rdx = v8406;

    // 0x141767f30: add rsi, rdx
    rsi = t192;

    // 0x141767f3a: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v3113;

    // 0x141767f41: mov rax, qword ptr [rbp - 0x100]
    rax = v2805;

    // 0x141767f48: sub rcx, rax
    rcx = t193;

    // 0x141767f4b: imul rcx, rdi
    rcx = v8451;

    // 0x141767f4f: add rcx, rax
    rcx = t194;

    // 0x141767f59: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v3126;

    // 0x141767f60: sub rcx, r11
    rcx = t195;

    // 0x141767f63: imul rcx, rdi
    rcx = v8484;

    // 0x141767f67: add rcx, r11
    rcx = t196;

    // 0x141767f82: mov rsi, qword ptr [rbp - 0x110]
    rsi = v3087;

    // 0x141767f89: mov r8, qword ptr [rbp - 0x140]
    r8 = v3139;

    // 0x141767f90: sub r8, rsi
    r8 = t197;

    // 0x141767f9a: mov r9, qword ptr [rbp - 0x38]
    r9 = v5972;

    // 0x141767f9e: or rcx, r9
    rcx = v8545;

    // 0x141767fa1: imul rcx, r8
    rcx = v8535;

    // 0x141767fa5: add rsi, rcx
    rsi = t198;

    // 0x141767fa8: sub rax, rsi
    rax = t199;

    // 0x141767fb5: add rdx, rax
    rdx = t200;

    // 0x141767fbd: add rsi, rdx
    rsi = v8565;

    // 0x141767fc0: add rdx, rcx
    rdx = v8561;

    // 0x141767fc3: mov rax, r8
    rax = v8535;

    // 0x141767fc6: sub rax, rdx
    rax = t201;

    // 0x141767fc9: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v7573;

    // 0x141767fd0: sub rcx, rsi
    rcx = t202;

    // 0x141767fd3: mov rbx, qword ptr [rbp - 0x20]
    rbx = v6813;

    // 0x141767fdb: sub rax, rcx
    rax = v8613;

    // 0x141767fde: add rcx, rsi
    rcx = v8595;

    // 0x141767fe1: mov r11, qword ptr [rbp - 0x40]
    r11 = v6858;

    // 0x141767fe9: add rcx, rax
    rcx = v8645;

    // 0x141767ff3: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v5470;

    // 0x141767ffa: mov rdx, qword ptr [rbp - 0x98]
    rdx = v6447;

    // 0x141768018: mov rdx, rcx
    rdx = v8700;

    // 0x141768028: mov r10, qword ptr [rbp - 0x80]
    r10 = v6429;

    // 0x141768030: add rcx, rax
    rcx = v8712;

    // 0x141768044: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v5586;

    // 0x141768067: add rcx, rdx
    rcx = v8759;

    // 0x14176806f: sub rdx, rcx
    rdx = v8755;

    // 0x14176807c: add rsi, rdx
    rsi = v8781;

    // 0x141768083: sub rdx, rsi
    rdx = v8773;

    // 0x141768090: add rdi, rdx
    rdi = v8803;

    // 0x141768098: sub rdx, rdi
    rdx = v8795;

    // 0x1417680a5: add r8, rdx
    r8 = v8825;

    // 0x1417680ac: sub rdx, r8
    rdx = v8817;

    // 0x1417680b9: add r9, rdx
    r9 = v8847;

    // 0x1417680c0: sub rdx, r9
    rdx = v8839;

    // 0x1417680cd: add r10, rdx
    r10 = v8869;

    // 0x1417680d4: add rax, qword ptr [rbp - 0xe0]
    rax = v3035;

    // 0x1417680db: add rax, rcx
    rax = v8883;

    // 0x1417680de: add rax, rsi
    rax = v8891;

    // 0x1417680e1: add rax, rdi
    rax = v8899;

    // 0x1417680e4: add rax, r8
    rax = v8907;

    // 0x1417680e7: add rax, r9
    rax = v8915;

    // 0x1417680ea: add rax, r10
    rax = v8923;

    // 0x1417680fe: mov r12, r15
    r12 = v8250;

    // 0x141768108: pop rbp
    rbp = v2057;

    // 0x14048cdc4: mov rsp, r12
    rsp = v8957;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8265;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8278;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v7743;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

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
    r9 = v8302;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8148;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v8199;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v8366;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v8428;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v8463;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v8496;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8659;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14048cdd4: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t203;
    *(uint8_t*)0x7fff001fee4e = t204;
    *(uint8_t*)0x7fff001fee4d = t205;
    *(uint8_t*)0x7fff001fee4c = t206;
    *(uint8_t*)0x7fff001fee4b = t207;
    *(uint8_t*)0x7fff001fee4a = t208;
    *(uint8_t*)0x7fff001fee49 = t209;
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
    *(uint8_t*)0x7fff001fee77 = t210;
    *(uint8_t*)0x7fff001fee76 = t211;
    *(uint8_t*)0x7fff001fee75 = t212;
    *(uint8_t*)0x7fff001fee74 = t213;
    *(uint8_t*)0x7fff001fee73 = t214;
    *(uint8_t*)0x7fff001fee72 = t215;
    *(uint8_t*)0x7fff001fee71 = t216;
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
    *(uint8_t*)0x7fff001fee97 = t217;
    *(uint8_t*)0x7fff001fee96 = t218;
    *(uint8_t*)0x7fff001fee95 = t219;
    *(uint8_t*)0x7fff001fee94 = t220;
    *(uint8_t*)0x7fff001fee93 = t221;
    *(uint8_t*)0x7fff001fee92 = t222;
    *(uint8_t*)0x7fff001fee91 = t223;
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
    *(uint8_t*)0x7fff001feecf = t224;
    *(uint8_t*)0x7fff001feece = t225;
    *(uint8_t*)0x7fff001feecd = t226;
    *(uint8_t*)0x7fff001feecc = t227;
    *(uint8_t*)0x7fff001feecb = t228;
    *(uint8_t*)0x7fff001feeca = t229;
    *(uint8_t*)0x7fff001feec9 = t230;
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
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t231;
    *(uint8_t*)0x7fff001fee26 = t232;
    *(uint8_t*)0x7fff001fee25 = t233;
    *(uint8_t*)0x7fff001fee24 = t234;
    *(uint8_t*)0x7fff001fee23 = t235;
    *(uint8_t*)0x7fff001fee22 = t236;
    *(uint8_t*)0x7fff001fee21 = t237;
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
    *(uint8_t*)0x7fff001fef2f = t238;
    *(uint8_t*)0x7fff001fef2e = t239;
    *(uint8_t*)0x7fff001fef2d = t240;
    *(uint8_t*)0x7fff001fef2c = t241;
    *(uint8_t*)0x7fff001fef2b = t242;
    *(uint8_t*)0x7fff001fef2a = t243;
    *(uint8_t*)0x7fff001fef29 = t244;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t245;
    *(uint8_t*)0x7fff001fef3e = t246;
    *(uint8_t*)0x7fff001fef3d = t247;
    *(uint8_t*)0x7fff001fef3c = t248;
    *(uint8_t*)0x7fff001fef3b = t249;
    *(uint8_t*)0x7fff001fef3a = t250;
    *(uint8_t*)0x7fff001fef39 = t251;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t252;
    *(uint8_t*)0x7fff001fef46 = t253;
    *(uint8_t*)0x7fff001fef45 = t254;
    *(uint8_t*)0x7fff001fef44 = t255;
    *(uint8_t*)0x7fff001fef43 = t256;
    *(uint8_t*)0x7fff001fef42 = t257;
    *(uint8_t*)0x7fff001fef41 = t258;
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
    *(uint8_t*)0x7fff001fef67 = t259;
    *(uint8_t*)0x7fff001fef66 = t260;
    *(uint8_t*)0x7fff001fef65 = t261;
    *(uint8_t*)0x7fff001fef64 = t262;
    *(uint8_t*)0x7fff001fef63 = t263;
    *(uint8_t*)0x7fff001fef62 = t264;
    *(uint8_t*)0x7fff001fef61 = t265;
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
    *(uint8_t*)0x7fff001fef97 = t266;
    *(uint8_t*)0x7fff001fef96 = t267;
    *(uint8_t*)0x7fff001fef95 = t268;
    *(uint8_t*)0x7fff001fef94 = t269;
    *(uint8_t*)0x7fff001fef93 = t270;
    *(uint8_t*)0x7fff001fef92 = t271;
    *(uint8_t*)0x7fff001fef91 = t272;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t273;
    *(uint8_t*)0x7fff001fef9e = t274;
    *(uint8_t*)0x7fff001fef9d = t275;
    *(uint8_t*)0x7fff001fef9c = t276;
    *(uint8_t*)0x7fff001fef9b = t277;
    *(uint8_t*)0x7fff001fef9a = t278;
    *(uint8_t*)0x7fff001fef99 = t279;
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
    *(uint8_t*)0x7fff001fefb7 = t280;
    *(uint8_t*)0x7fff001fefb6 = t281;
    *(uint8_t*)0x7fff001fefb5 = t282;
    *(uint8_t*)0x7fff001fefb4 = t283;
    *(uint8_t*)0x7fff001fefb3 = t284;
    *(uint8_t*)0x7fff001fefb2 = t285;
    *(uint8_t*)0x7fff001fefb1 = t286;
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

    // 0x1403cec6f: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1400d2f96: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1400d2fa7: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141766da5: push rbp
    *(uint8_t*)0x7fff001fee37 = t259;
    *(uint8_t*)0x7fff001fee36 = t260;
    *(uint8_t*)0x7fff001fee35 = t261;
    *(uint8_t*)0x7fff001fee34 = t262;
    *(uint8_t*)0x7fff001fee33 = t263;
    *(uint8_t*)0x7fff001fee32 = t264;
    *(uint8_t*)0x7fff001fee31 = t265;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141766db4: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0xc8;
    *(uint8_t*)0x7fff001fed1e = 0x6c;
    *(uint8_t*)0x7fff001fed1d = 0x1;
    *(uint8_t*)0x7fff001fed1c = 0x33;
    *(uint8_t*)0x7fff001fed1b = 0x45;
    *(uint8_t*)0x7fff001fed1a = 0xc2;
    *(uint8_t*)0x7fff001fed19 = 0x6f;
    *(uint64_t*)0x7fff001fed18 = v2792;

    // 0x141766dc0: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t287;
    *(uint8_t*)0x7fff001fed36 = t288;
    *(uint8_t*)0x7fff001fed35 = t289;
    *(uint8_t*)0x7fff001fed34 = t290;
    *(uint8_t*)0x7fff001fed33 = t291;
    *(uint8_t*)0x7fff001fed32 = t292;
    *(uint8_t*)0x7fff001fed31 = t293;
    *(uint64_t*)0x7fff001fed30 = v2805;

    // 0x141766dcc: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t294;
    *(uint8_t*)0x7fff001fedce = t295;
    *(uint8_t*)0x7fff001fedcd = t296;
    *(uint8_t*)0x7fff001fedcc = t297;
    *(uint8_t*)0x7fff001fedcb = t298;
    *(uint8_t*)0x7fff001fedca = t299;
    *(uint8_t*)0x7fff001fedc9 = t300;
    *(uint64_t*)0x7fff001fedc8 = v2818;

    // 0x141766def: cmp r8, rax
    *(bytes<0>*)<sym> = 0x85990272fedadc0f;

    // 0x141766df2: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x141766e02: cmp r8, rdx
    *(bytes<0>*)<sym> = 0x85990272fedadc10;

    // 0x141766e14: cmp r8, rdx
    *(bytes<0>*)<sym> = 0xce76ea51f67e3228;

    // 0x141766e1b: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v2892;

    // 0x141766e31: cmp r8, rdx
    *(bytes<0>*)<sym> = 0xce76ea51f67e3227;

    // 0x141766e37: mov byte ptr [rbp - 3], bl
    *(uint8_t*)0x7fff001fee2d = 0x1;

    // 0x141766e57: mov edx, ebx
    *(bytes<0>*)<sym> = t301;

    // 0x141766e62: mov qword ptr [rbp - 0x130], r12
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x7f;
    *(uint8_t*)0x7fff001fed04 = 0xff;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x1f;
    *(uint8_t*)0x7fff001fed01 = 0xee;
    *(uint64_t*)0x7fff001fed00 = v2673;

    // 0x141766e6e: mov qword ptr [rbp - 0x60], r11
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x60;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x4;
    *(uint64_t*)0x7fff001fedd0 = v2982;

    // 0x141766e91: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t302;
    *(uint8_t*)0x7fff001fee26 = t303;
    *(uint8_t*)0x7fff001fee25 = t304;
    *(uint8_t*)0x7fff001fee24 = t305;
    *(uint8_t*)0x7fff001fee23 = t306;
    *(uint8_t*)0x7fff001fee22 = t307;
    *(uint8_t*)0x7fff001fee21 = t308;
    *(uint64_t*)0x7fff001fee20 = v3022;

    // 0x141766e9d: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x1;
    *(uint8_t*)0x7fff001fed53 = 0x40;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x3d;
    *(uint64_t*)0x7fff001fed50 = v3035;

    // 0x141766eac: mov qword ptr [rbp - 0xd8], rdi
    *(uint8_t*)0x7fff001fed5f = t309;
    *(uint8_t*)0x7fff001fed5e = t310;
    *(uint8_t*)0x7fff001fed5d = t311;
    *(uint8_t*)0x7fff001fed5c = t312;
    *(uint8_t*)0x7fff001fed5b = t313;
    *(uint8_t*)0x7fff001fed5a = t314;
    *(uint8_t*)0x7fff001fed59 = t315;
    *(uint64_t*)0x7fff001fed58 = v3048;

    // 0x141766ebb: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v3061;

    // 0x141766ec7: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = t316;
    *(uint8_t*)0x7fff001fed6e = t317;
    *(uint8_t*)0x7fff001fed6d = t318;
    *(uint8_t*)0x7fff001fed6c = t319;
    *(uint8_t*)0x7fff001fed6b = t320;
    *(uint8_t*)0x7fff001fed6a = t321;
    *(uint8_t*)0x7fff001fed69 = t322;
    *(uint64_t*)0x7fff001fed68 = v3074;

    // 0x141766ed6: mov qword ptr [rbp - 0x110], r9
    *(uint8_t*)0x7fff001fed27 = t323;
    *(uint8_t*)0x7fff001fed26 = t324;
    *(uint8_t*)0x7fff001fed25 = t325;
    *(uint8_t*)0x7fff001fed24 = t326;
    *(uint8_t*)0x7fff001fed23 = t327;
    *(uint8_t*)0x7fff001fed22 = t328;
    *(uint8_t*)0x7fff001fed21 = t329;
    *(uint64_t*)0x7fff001fed20 = v3087;

    // 0x141766ee5: mov qword ptr [rbp - 0x138], r14
    *(uint8_t*)0x7fff001fecff = t330;
    *(uint8_t*)0x7fff001fecfe = t331;
    *(uint8_t*)0x7fff001fecfd = t332;
    *(uint8_t*)0x7fff001fecfc = t333;
    *(uint8_t*)0x7fff001fecfb = t334;
    *(uint8_t*)0x7fff001fecfa = t335;
    *(uint8_t*)0x7fff001fecf9 = t336;
    *(uint64_t*)0x7fff001fecf8 = v3100;

    // 0x141766ef4: mov qword ptr [rbp - 0xd0], rdi
    *(uint8_t*)0x7fff001fed67 = t337;
    *(uint8_t*)0x7fff001fed66 = t338;
    *(uint8_t*)0x7fff001fed65 = t339;
    *(uint8_t*)0x7fff001fed64 = t340;
    *(uint8_t*)0x7fff001fed63 = t341;
    *(uint8_t*)0x7fff001fed62 = t342;
    *(uint8_t*)0x7fff001fed61 = t343;
    *(uint64_t*)0x7fff001fed60 = v3113;

    // 0x141766f03: mov qword ptr [rbp - 0xf0], rbx
    *(uint8_t*)0x7fff001fed47 = t344;
    *(uint8_t*)0x7fff001fed46 = t345;
    *(uint8_t*)0x7fff001fed45 = t346;
    *(uint8_t*)0x7fff001fed44 = t347;
    *(uint8_t*)0x7fff001fed43 = t348;
    *(uint8_t*)0x7fff001fed42 = t349;
    *(uint8_t*)0x7fff001fed41 = t350;
    *(uint64_t*)0x7fff001fed40 = v3126;

    // 0x141766f12: mov qword ptr [rbp - 0x140], rdi
    *(uint8_t*)0x7fff001fecf7 = t351;
    *(uint8_t*)0x7fff001fecf6 = t352;
    *(uint8_t*)0x7fff001fecf5 = t353;
    *(uint8_t*)0x7fff001fecf4 = t354;
    *(uint8_t*)0x7fff001fecf3 = t355;
    *(uint8_t*)0x7fff001fecf2 = t356;
    *(uint8_t*)0x7fff001fecf1 = t357;
    *(uint64_t*)0x7fff001fecf0 = v3139;

    // 0x141766f23: mov dword ptr [rdi + rsi], ecx
    *(uint32_t*)0x7fff001fedc0 = 0x8e3cd6c4;

    // 0x141766f50: mov qword ptr [rdi + r15], r9
    *(uint8_t*)0x7fff001fedc7 = t323;
    *(uint8_t*)0x7fff001fedc6 = t324;
    *(uint8_t*)0x7fff001fedc5 = t325;
    *(uint8_t*)0x7fff001fedc4 = t326;
    *(uint8_t*)0x7fff001fedc3 = t327;
    *(uint8_t*)0x7fff001fedc2 = t328;
    *(uint8_t*)0x7fff001fedc1 = t329;
    *(uint64_t*)0x7fff001fedc0 = v3087;

    // 0x141766f75: mov qword ptr [rdi + r15], r13
    *(uint8_t*)0x7fff001fedc7 = t358;
    *(uint8_t*)0x7fff001fedc6 = t359;
    *(uint8_t*)0x7fff001fedc5 = t360;
    *(uint8_t*)0x7fff001fedc4 = t361;
    *(uint8_t*)0x7fff001fedc3 = t362;
    *(uint8_t*)0x7fff001fedc2 = t363;
    *(uint8_t*)0x7fff001fedc1 = t364;
    *(uint64_t*)0x7fff001fedc0 = v3020;

    // 0x141766f9a: mov qword ptr [rdi + r15], rdx
    *(uint8_t*)0x7fff001fedc7 = t316;
    *(uint8_t*)0x7fff001fedc6 = t317;
    *(uint8_t*)0x7fff001fedc5 = t318;
    *(uint8_t*)0x7fff001fedc4 = t319;
    *(uint8_t*)0x7fff001fedc3 = t320;
    *(uint8_t*)0x7fff001fedc2 = t321;
    *(uint8_t*)0x7fff001fedc1 = t322;
    *(uint64_t*)0x7fff001fedc0 = v3074;

    // 0x141766fbf: mov qword ptr [rdi + r15], r11
    *(uint64_t*)0x7fff001fedc0 = v2982;

    // 0x141766fe8: mov qword ptr [rdi + r15], rdx
    *(uint8_t*)0x7fff001fedc7 = t365;
    *(uint8_t*)0x7fff001fedc6 = t366;
    *(uint8_t*)0x7fff001fedc5 = t367;
    *(uint8_t*)0x7fff001fedc4 = t368;
    *(uint8_t*)0x7fff001fedc3 = t369;
    *(uint8_t*)0x7fff001fedc2 = t370;
    *(uint8_t*)0x7fff001fedc1 = t371;
    *(uint64_t*)0x7fff001fedc0 = v3372;

    // 0x14176700d: mov qword ptr [rsi + r15], rbx
    *(uint8_t*)0x7fff001fedc7 = t344;
    *(uint8_t*)0x7fff001fedc6 = t345;
    *(uint8_t*)0x7fff001fedc5 = t346;
    *(uint8_t*)0x7fff001fedc4 = t347;
    *(uint8_t*)0x7fff001fedc3 = t348;
    *(uint8_t*)0x7fff001fedc2 = t349;
    *(uint8_t*)0x7fff001fedc1 = t350;
    *(uint64_t*)0x7fff001fedc0 = v3126;

    // 0x141767032: mov qword ptr [rsi + r15], r14
    *(uint8_t*)0x7fff001fedc7 = t330;
    *(uint8_t*)0x7fff001fedc6 = t331;
    *(uint8_t*)0x7fff001fedc5 = t332;
    *(uint8_t*)0x7fff001fedc4 = t333;
    *(uint8_t*)0x7fff001fedc3 = t334;
    *(uint8_t*)0x7fff001fedc2 = t335;
    *(uint8_t*)0x7fff001fedc1 = t336;
    *(uint64_t*)0x7fff001fedc0 = v3100;

    // 0x141767076: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = 0x8c;
    *(uint8_t*)0x7fff001fed2e = 0x17;
    *(uint8_t*)0x7fff001fed2d = 0x5d;
    *(uint8_t*)0x7fff001fed2c = 0xf8;
    *(uint8_t*)0x7fff001fed2b = 0x12;
    *(uint8_t*)0x7fff001fed2a = 0xec;
    *(uint8_t*)0x7fff001fed29 = 0x61;
    *(uint64_t*)0x7fff001fed28 = v3517;

    // 0x141767097: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v3549;

    // 0x141767103: mov qword ptr [rbp - 0x18], r10
    *(uint64_t*)0x7fff001fee18 = v3661;

    // 0x14176710e: mov qword ptr [rbp - 0x50], rsi
    *(uint64_t*)0x7fff001fede0 = v3684;

    // 0x141767116: mov qword ptr [rbp - 0x40], r9
    *(uint64_t*)0x7fff001fedf0 = v3699;

    // 0x14176711e: mov qword ptr [rbp - 0x48], rdi
    *(uint64_t*)0x7fff001fede8 = v3714;

    // 0x141767129: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v2873;

    // 0x14176712d: mov qword ptr [rbp - 0xc0], rdx
    *(uint64_t*)0x7fff001fed70 = v3729;

    // 0x14176714b: cmp r8, rdx
    *(bytes<0>*)<sym> = 0xf31ec41ac00f3ad5;

    // 0x14176714e: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x14176715e: cmp r8, rdx
    *(bytes<0>*)<sym> = 0xf31ec41ac00f3ad6;

    // 0x141767167: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v3797;

    // 0x141767199: mov qword ptr [rbp - 0xe8], r8
    *(uint8_t*)0x7fff001fed4f = 0x6d;
    *(uint8_t*)0x7fff001fed4e = 0x7a;
    *(uint8_t*)0x7fff001fed4d = 0xb8;
    *(uint8_t*)0x7fff001fed4c = 0x30;
    *(uint8_t*)0x7fff001fed4b = 0xa8;
    *(uint8_t*)0x7fff001fed4a = 0x3d;
    *(uint8_t*)0x7fff001fed49 = 0x6;
    *(uint64_t*)0x7fff001fed48 = v2831;

    // 0x1417671e5: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = 0xd5;
    *(uint8_t*)0x7fff001fed0e = 0x55;
    *(uint8_t*)0x7fff001fed0d = 0x5e;
    *(uint8_t*)0x7fff001fed0c = 0x6f;
    *(uint8_t*)0x7fff001fed0b = 0x6;
    *(uint8_t*)0x7fff001fed0a = 0x66;
    *(uint8_t*)0x7fff001fed09 = 0x94;
    *(uint64_t*)0x7fff001fed08 = v3948;

    // 0x14176724e: mov qword ptr [rbp - 0xb0], r13
    *(uint8_t*)0x7fff001fed87 = t358;
    *(uint8_t*)0x7fff001fed86 = t359;
    *(uint8_t*)0x7fff001fed85 = t360;
    *(uint8_t*)0x7fff001fed84 = t361;
    *(uint8_t*)0x7fff001fed83 = t362;
    *(uint8_t*)0x7fff001fed82 = t363;
    *(uint8_t*)0x7fff001fed81 = t364;
    *(uint64_t*)0x7fff001fed80 = v3020;

    // 0x14176727d: cmp rdi, r9
    *(bytes<0>*)<sym> = t372;

    // 0x141767280: adc edx, r13d
    *(bytes<0>*)<sym> = t373;

    // 0x141767286: cmp rdi, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141767292: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = t374;
    *(uint8_t*)0x7fff001fed3e = t375;
    *(uint8_t*)0x7fff001fed3d = t376;
    *(uint8_t*)0x7fff001fed3c = t377;
    *(uint8_t*)0x7fff001fed3b = t378;
    *(uint8_t*)0x7fff001fed3a = t379;
    *(uint8_t*)0x7fff001fed39 = t380;
    *(uint64_t*)0x7fff001fed38 = v4191;

    // 0x1417672b8: mov qword ptr [rbp - 0xa0], r12
    *(uint64_t*)0x7fff001fed90 = v4240;

    // 0x1417672c9: mov qword ptr [rbp - 0x98], rdx
    *(uint64_t*)0x7fff001fed98 = v4265;

    // 0x1417672d3: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v4215;

    // 0x1417672da: mov qword ptr [rbp - 0xa8], rcx
    *(uint64_t*)0x7fff001fed88 = v4226;

    // 0x1417672e8: mov qword ptr [rbp - 0xb8], rax
    *(uint64_t*)0x7fff001fed78 = v4311;

    // 0x1417672f6: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v4330;

    // 0x141767326: lea r8d, [rcx + r11]
    *(bytes<0>*)<sym> = t381;

    // 0x14176733d: mov qword ptr [rbp - 0x90], rdi
    *(uint64_t*)0x7fff001feda0 = v4419;

    // 0x14176735d: mov r14d, r11d
    *(bytes<0>*)<sym> = t381;

    // 0x141767360: and r14d, r13d
    *(bytes<0>*)<sym> = t382;

    // 0x141767363: and r15d, r13d
    *(bytes<0>*)<sym> = t383;

    // 0x141767366: and r8d, r13d
    *(bytes<0>*)<sym> = t383;

    // 0x141767374: lea eax, [rdi + rsi]
    *(bytes<0>*)<sym> = t384;

    // 0x141767377: and esi, r13d
    *(bytes<0>*)<sym> = t385;

    // 0x14176737c: cmp r14d, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141767385: cmp r8d, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14176738f: mov dword ptr [rbp - 0x80], r14d
    *(uint32_t*)0x7fff001fedb0 = 0x0;

    // 0x1417673a2: mov qword ptr [r14 + r9], r15
    *(uint8_t*)0x7fff001fedc7 = t386;
    *(uint8_t*)0x7fff001fedc6 = t387;
    *(uint8_t*)0x7fff001fedc5 = t388;
    *(uint8_t*)0x7fff001fedc4 = t389;
    *(uint8_t*)0x7fff001fedc3 = t390;
    *(uint8_t*)0x7fff001fedc2 = t391;
    *(uint8_t*)0x7fff001fedc1 = t392;
    *(uint64_t*)0x7fff001fedc0 = v4568;

    // 0x1417673ae: and r14d, r13d
    *(bytes<0>*)<sym> = t393;

    // 0x1417673b1: mov dword ptr [rbp - 0x78], r14d
    *(uint8_t*)0x7fff001fedbb = t394;
    *(uint8_t*)0x7fff001fedba = t395;
    *(uint8_t*)0x7fff001fedb9 = t396;
    *(uint32_t*)0x7fff001fedb8 = v4597;

    // 0x1417673b9: and r13d, eax
    *(bytes<0>*)<sym> = t397;

    // 0x1417673c3: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001fee1f = t398;
    *(uint8_t*)0x7fff001fee1e = t399;
    *(uint8_t*)0x7fff001fee1d = t400;
    *(uint8_t*)0x7fff001fee1c = t401;
    *(uint8_t*)0x7fff001fee1b = t402;
    *(uint8_t*)0x7fff001fee1a = t403;
    *(uint8_t*)0x7fff001fee19 = t404;
    *(uint64_t*)0x7fff001fee18 = v4643;

    // 0x1417673cb: mov qword ptr [rbp - 0x88], r11
    *(uint8_t*)0x7fff001fedaf = t405;
    *(uint8_t*)0x7fff001fedae = t406;
    *(uint8_t*)0x7fff001fedad = t407;
    *(uint8_t*)0x7fff001fedac = t408;
    *(uint8_t*)0x7fff001fedab = t409;
    *(uint8_t*)0x7fff001fedaa = t410;
    *(uint8_t*)0x7fff001feda9 = t411;
    *(uint64_t*)0x7fff001feda8 = v4661;

    // 0x1417673d4: cmp esi, r14d
    *(bytes<0>*)<sym> = t412;

    // 0x1417673de: test edi, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417673e9: or ebx, eax
    *(bytes<0>*)<sym> = t413;

    // 0x141767420: mov qword ptr [rbp - 0x28], r12
    *(uint64_t*)0x7fff001fee08 = v4776;

    // 0x141767438: cmp qword ptr [rbp - 0xb8], rsi
    *(bytes<0>*)<sym> = v4311;

    // 0x14176744d: mov qword ptr [r14 + r12], r15
    *(uint64_t*)0x7fff001fedc0 = v4824;

    // 0x141767460: cmp r10, rsi
    *(bytes<0>*)<sym> = v4437;

    // 0x141767485: cmp r13d, dword ptr [rbp - 0x78]
    *(bytes<0>*)<sym> = 0x0;

    // 0x141767495: test ecx, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417674a6: add r9d, dword ptr [rbp - 0x88]
    *(bytes<0>*)<sym> = t414;

    // 0x1417674b0: add r9d, ebx
    *(bytes<0>*)<sym> = t415;

    // 0x1417674d5: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t416;
    *(uint8_t*)0x7fff001fee0e = t417;
    *(uint8_t*)0x7fff001fee0d = t418;
    *(uint8_t*)0x7fff001fee0c = t419;
    *(uint8_t*)0x7fff001fee0b = t420;
    *(uint8_t*)0x7fff001fee0a = t421;
    *(uint8_t*)0x7fff001fee09 = t422;
    *(uint64_t*)0x7fff001fee08 = v5068;

    // 0x14176754b: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = t423;
    *(uint8_t*)0x7fff001fed96 = t424;
    *(uint8_t*)0x7fff001fed95 = t425;
    *(uint8_t*)0x7fff001fed94 = t426;
    *(uint8_t*)0x7fff001fed93 = t427;
    *(uint8_t*)0x7fff001fed92 = t428;
    *(uint8_t*)0x7fff001fed91 = t429;
    *(uint64_t*)0x7fff001fed90 = v5209;

    // 0x14176762f: mov qword ptr [rbp - 0xb8], r9
    *(uint8_t*)0x7fff001fed7f = 0xf9;
    *(uint8_t*)0x7fff001fed7e = 0x40;
    *(uint8_t*)0x7fff001fed7d = 0x5e;
    *(uint8_t*)0x7fff001fed7c = 0x2c;
    *(uint8_t*)0x7fff001fed7b = 0x9e;
    *(uint8_t*)0x7fff001fed7a = 0xf4;
    *(uint8_t*)0x7fff001fed79 = 0xe3;
    *(uint64_t*)0x7fff001fed78 = v5470;

    // 0x141767685: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xb6e85815d215a907;

    // 0x141767695: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v5586;

    // 0x141767762: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5816;

    // 0x1417677b1: cmp r9, rcx
    *(bytes<0>*)<sym> = t430;

    // 0x1417677e6: mov qword ptr [rbp - 0x38], r10
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5972;

    // 0x1417678d3: mov qword ptr [rbp - 0x50], r8
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6256;

    // 0x1417678de: mov qword ptr [rbp - 0x90], r10
    *(uint8_t*)0x7fff001feda7 = 0xfb;
    *(uint8_t*)0x7fff001feda6 = 0xff;
    *(uint8_t*)0x7fff001feda5 = 0xbf;
    *(uint8_t*)0x7fff001feda4 = 0xef;
    *(uint8_t*)0x7fff001feda3 = 0xeb;
    *(uint8_t*)0x7fff001feda2 = 0xfb;
    *(uint8_t*)0x7fff001feda1 = 0xcb;
    *(uint64_t*)0x7fff001feda0 = v6273;

    // 0x14176792a: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001fedaf = 0x40;
    *(uint8_t*)0x7fff001fedae = 0xbc;
    *(uint8_t*)0x7fff001fedad = 0xbb;
    *(uint8_t*)0x7fff001fedac = 0xec;
    *(uint8_t*)0x7fff001fedab = 0xa4;
    *(uint8_t*)0x7fff001fedaa = 0xa3;
    *(uint8_t*)0x7fff001feda9 = 0xf6;
    *(uint64_t*)0x7fff001feda8 = v6367;

    // 0x14176796a: mov qword ptr [rbp - 0x98], r10
    *(uint8_t*)0x7fff001fed9f = 0x51;
    *(uint8_t*)0x7fff001fed9e = 0x2;
    *(uint8_t*)0x7fff001fed9d = 0xad;
    *(uint8_t*)0x7fff001fed9c = 0xea;
    *(uint8_t*)0x7fff001fed9b = 0x41;
    *(uint8_t*)0x7fff001fed9a = 0x17;
    *(uint8_t*)0x7fff001fed99 = 0xd4;
    *(uint64_t*)0x7fff001fed98 = v6447;

    // 0x141767a72: mov qword ptr [rbp - 0x80], r13
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v6429;

    // 0x141767aa0: mov qword ptr [rbp - 0x20], rbx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6813;

    // 0x141767aba: mov qword ptr [r8 + r14], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x8c;
    *(uint8_t*)0x7fff001fedc6 = 0x17;
    *(uint8_t*)0x7fff001fedc5 = 0x5d;
    *(uint8_t*)0x7fff001fedc4 = 0xf8;
    *(uint8_t*)0x7fff001fedc3 = 0x12;
    *(uint8_t*)0x7fff001fedc2 = 0xec;
    *(uint8_t*)0x7fff001fedc1 = 0x61;
    *(uint64_t*)0x7fff001fedc0 = v6837;

    // 0x141767b27: mov qword ptr [rbp - 0x40], r14
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6858;

    // 0x141767b32: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0xac;
    *(uint8_t*)0x7fff001fee06 = 0xd2;
    *(uint8_t*)0x7fff001fee05 = 0xa4;
    *(uint8_t*)0x7fff001fee04 = 0x2d;
    *(uint8_t*)0x7fff001fee03 = 0x35;
    *(uint8_t*)0x7fff001fee02 = 0x21;
    *(uint8_t*)0x7fff001fee01 = 0xba;
    *(uint64_t*)0x7fff001fee00 = v7004;

    // 0x141767b90: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = t431;
    *(uint8_t*)0x7fff001fed86 = t432;
    *(uint8_t*)0x7fff001fed85 = t433;
    *(uint8_t*)0x7fff001fed84 = t434;
    *(uint8_t*)0x7fff001fed83 = t435;
    *(uint8_t*)0x7fff001fed82 = t436;
    *(uint8_t*)0x7fff001fed81 = t437;
    *(uint64_t*)0x7fff001fed80 = v7090;

    // 0x141767bb4: mov qword ptr [rbp - 0x48], r13
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v7154;

    // 0x141767bda: mov qword ptr [rbp - 0x78], r10
    *(uint8_t*)0x7fff001fedbf = t438;
    *(uint8_t*)0x7fff001fedbe = t439;
    *(uint8_t*)0x7fff001fedbd = t440;
    *(uint8_t*)0x7fff001fedbc = t441;
    *(uint8_t*)0x7fff001fedbb = t442;
    *(uint8_t*)0x7fff001fedba = t443;
    *(uint8_t*)0x7fff001fedb9 = t444;
    *(uint64_t*)0x7fff001fedb8 = v7232;

    // 0x141767be1: mov eax, esi
    *(bytes<0>*)<sym> = t445;

    // 0x141767be3: and eax, 0x5daf0a
    *(bytes<0>*)<sym> = t446;

    // 0x141767be8: add eax, eax
    *(bytes<0>*)<sym> = t447;

    // 0x141767bea: lea edx, [rdi - 0x2250f6]
    *(bytes<0>*)<sym> = t448;

    // 0x141767bf6: and edx, r14d
    *(bytes<0>*)<sym> = t449;

    // 0x141767bf9: neg eax
    *(bytes<0>*)<sym> = t450;

    // 0x141767bfb: lea r11d, [rdi + rax]
    *(bytes<0>*)<sym> = t451;

    // 0x141767bff: add r11d, 0xffddaf0a
    *(bytes<0>*)<sym> = t452;

    // 0x141767c06: and r11d, r14d
    *(bytes<0>*)<sym> = t453;

    // 0x141767c14: and ecx, 0xffd7295f
    *(bytes<0>*)<sym> = t454;

    // 0x141767c1d: cmp edx, 0xddaf0a
    *(bytes<0>*)<sym> = t455;

    // 0x141767c29: cmp r11d, edx
    *(bytes<0>*)<sym> = t456;

    // 0x141767c2f: add edi, r15d
    *(bytes<0>*)<sym> = t457;

    // 0x141767c37: lea edx, [rdi + rax]
    *(bytes<0>*)<sym> = t458;

    // 0x141767c3d: sub edx, ecx
    *(bytes<0>*)<sym> = t459;

    // 0x141767c3f: sub edx, ebx
    *(bytes<0>*)<sym> = t460;

    // 0x141767c4b: and r12d, r14d
    *(bytes<0>*)<sym> = t461;

    // 0x141767c4e: and r8d, r14d
    *(bytes<0>*)<sym> = t462;

    // 0x141767c5c: and esi, 0x1c6b0
    *(bytes<0>*)<sym> = t463;

    // 0x141767c64: cmp r12d, eax
    *(bytes<0>*)<sym> = t464;

    // 0x141767c6c: test edi, 0xffffff
    *(bytes<0>*)<sym> = t465;

    // 0x141767c75: and eax, r15d
    *(bytes<0>*)<sym> = t466;

    // 0x141767c78: or eax, edx
    *(bytes<0>*)<sym> = t467;

    // 0x141767c7a: add ecx, ebx
    *(bytes<0>*)<sym> = t468;

    // 0x141767c7c: neg ecx
    *(bytes<0>*)<sym> = t469;

    // 0x141767c80: test ecx, 0xffffff
    *(bytes<0>*)<sym> = t470;

    // 0x141767c89: and edx, ebx
    *(bytes<0>*)<sym> = t471;

    // 0x141767c8d: cmp r8d, r12d
    *(bytes<0>*)<sym> = t472;

    // 0x141767c9f: mov qword ptr [rbp - 0xc0], rdi
    *(uint8_t*)0x7fff001fed77 = 0x8c;
    *(uint8_t*)0x7fff001fed76 = 0x17;
    *(uint8_t*)0x7fff001fed75 = 0x5d;
    *(uint8_t*)0x7fff001fed74 = 0xf8;
    *(uint8_t*)0x7fff001fed73 = 0x12;
    *(uint8_t*)0x7fff001fed72 = 0xec;
    *(uint8_t*)0x7fff001fed71 = 0x61;
    *(uint64_t*)0x7fff001fed70 = v7573;

    // 0x141767cc1: mov qword ptr [r8 + rbx], r15
    *(uint8_t*)0x7fff001ff00f = t473;
    *(uint8_t*)0x7fff001ff00e = t474;
    *(uint8_t*)0x7fff001ff00d = t475;
    *(uint8_t*)0x7fff001ff00c = t476;
    *(uint8_t*)0x7fff001ff00b = t477;
    *(uint8_t*)0x7fff001ff00a = t478;
    *(uint8_t*)0x7fff001ff009 = t479;
    *(uint64_t*)0x7fff001ff008 = v7592;

    // 0x141767cc5: or ecx, edx
    *(bytes<0>*)<sym> = t480;

    // 0x141767cc7: or ecx, esi
    *(bytes<0>*)<sym> = t481;

    // 0x141767cc9: add eax, r13d
    *(bytes<0>*)<sym> = t482;

    // 0x141767ccc: sub eax, ecx
    *(bytes<0>*)<sym> = t483;

    // 0x141767cce: add eax, 0x6358
    *(bytes<0>*)<sym> = t484;

    // 0x141767d44: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = t485;
    *(uint8_t*)0x7fff001fedce = t486;
    *(uint8_t*)0x7fff001fedcd = t487;
    *(uint8_t*)0x7fff001fedcc = t488;
    *(uint8_t*)0x7fff001fedcb = t489;
    *(uint8_t*)0x7fff001fedca = t490;
    *(uint8_t*)0x7fff001fedc9 = t491;
    *(uint64_t*)0x7fff001fedc8 = v7765;

    // 0x141767d5e: cmp r12d, r14d
    *(bytes<0>*)<sym> = 0xffec61ce;

    // 0x141767d66: cmp r8d, r12d
    *(bytes<0>*)<sym> = 0x1;

    // 0x141767d8d: test r8d, 0xffffff
    *(bytes<0>*)<sym> = 0x5df813;

    // 0x141767da5: cmp esi, r14d
    *(bytes<0>*)<sym> = 0xff5df813;

    // 0x141767daf: cmp r12d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141767dd8: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = t492;
    *(uint8_t*)0x7fff001fed5e = t493;
    *(uint8_t*)0x7fff001fed5d = t494;
    *(uint8_t*)0x7fff001fed5c = t495;
    *(uint8_t*)0x7fff001fed5b = t496;
    *(uint8_t*)0x7fff001fed5a = t497;
    *(uint8_t*)0x7fff001fed59 = t498;
    *(uint64_t*)0x7fff001fed58 = v8018;

    // 0x141767eac: mov qword ptr [r15], r14
    *(uint8_t*)0x7fff001fee47 = 0xac;
    *(uint8_t*)0x7fff001fee46 = 0xd2;
    *(uint8_t*)0x7fff001fee45 = 0xa4;
    *(uint8_t*)0x7fff001fee44 = 0x2d;
    *(uint8_t*)0x7fff001fee43 = 0x35;
    *(uint8_t*)0x7fff001fee42 = 0x21;
    *(uint8_t*)0x7fff001fee41 = 0xba;
    *(uint64_t*)0x7fff001fee40 = v8252;

    // 0x141767eb3: mov qword ptr [r15 + 8], r14
    *(uint8_t*)0x7fff001fee4f = t499;
    *(uint8_t*)0x7fff001fee4e = t500;
    *(uint8_t*)0x7fff001fee4d = t501;
    *(uint8_t*)0x7fff001fee4c = t502;
    *(uint8_t*)0x7fff001fee4b = t503;
    *(uint8_t*)0x7fff001fee4a = t504;
    *(uint8_t*)0x7fff001fee49 = t505;
    *(uint64_t*)0x7fff001fee48 = v8265;

    // 0x141767ebb: mov qword ptr [r15 + 0x30], r14
    *(uint8_t*)0x7fff001fee77 = t506;
    *(uint8_t*)0x7fff001fee76 = t507;
    *(uint8_t*)0x7fff001fee75 = t508;
    *(uint8_t*)0x7fff001fee74 = t509;
    *(uint8_t*)0x7fff001fee73 = t510;
    *(uint8_t*)0x7fff001fee72 = t511;
    *(uint8_t*)0x7fff001fee71 = t512;
    *(uint64_t*)0x7fff001fee70 = v8278;

    // 0x141767ebf: mov qword ptr [r15 + 0x48], rcx
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v7743;

    // 0x141767eca: mov qword ptr [r15 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t513;
    *(uint8_t*)0x7fff001fef2e = t514;
    *(uint8_t*)0x7fff001fef2d = t515;
    *(uint8_t*)0x7fff001fef2c = t516;
    *(uint8_t*)0x7fff001fef2b = t517;
    *(uint8_t*)0x7fff001fef2a = t518;
    *(uint8_t*)0x7fff001fef29 = t519;
    *(uint64_t*)0x7fff001fef28 = v8302;

    // 0x141767ed1: mov qword ptr [r15 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = t520;
    *(uint8_t*)0x7fff001fef36 = t521;
    *(uint8_t*)0x7fff001fef35 = t522;
    *(uint8_t*)0x7fff001fef34 = t523;
    *(uint8_t*)0x7fff001fef33 = t524;
    *(uint8_t*)0x7fff001fef32 = t525;
    *(uint8_t*)0x7fff001fef31 = t526;
    *(uint64_t*)0x7fff001fef30 = v8148;

    // 0x141767ed8: mov qword ptr [r15 + 0xf8], r9
    *(uint8_t*)0x7fff001fef3f = t527;
    *(uint8_t*)0x7fff001fef3e = t528;
    *(uint8_t*)0x7fff001fef3d = t529;
    *(uint8_t*)0x7fff001fef3c = t530;
    *(uint8_t*)0x7fff001fef3b = t531;
    *(uint8_t*)0x7fff001fef3a = t532;
    *(uint8_t*)0x7fff001fef39 = t533;
    *(uint64_t*)0x7fff001fef38 = v8199;

    // 0x141767ef4: mov qword ptr [r15 + 0x100], rcx
    *(uint8_t*)0x7fff001fef47 = t534;
    *(uint8_t*)0x7fff001fef46 = t535;
    *(uint8_t*)0x7fff001fef45 = t536;
    *(uint8_t*)0x7fff001fef44 = t537;
    *(uint8_t*)0x7fff001fef43 = t538;
    *(uint8_t*)0x7fff001fef42 = t539;
    *(uint8_t*)0x7fff001fef41 = t540;
    *(uint64_t*)0x7fff001fef40 = v8366;

    // 0x141767f33: mov qword ptr [r15 + 0x120], rsi
    *(uint8_t*)0x7fff001fef67 = t541;
    *(uint8_t*)0x7fff001fef66 = t542;
    *(uint8_t*)0x7fff001fef65 = t543;
    *(uint8_t*)0x7fff001fef64 = t544;
    *(uint8_t*)0x7fff001fef63 = t545;
    *(uint8_t*)0x7fff001fef62 = t546;
    *(uint8_t*)0x7fff001fef61 = t547;
    *(uint64_t*)0x7fff001fef60 = v8428;

    // 0x141767f52: mov qword ptr [r15 + 0x150], rcx
    *(uint8_t*)0x7fff001fef97 = t548;
    *(uint8_t*)0x7fff001fef96 = t549;
    *(uint8_t*)0x7fff001fef95 = t550;
    *(uint8_t*)0x7fff001fef94 = t551;
    *(uint8_t*)0x7fff001fef93 = t552;
    *(uint8_t*)0x7fff001fef92 = t553;
    *(uint8_t*)0x7fff001fef91 = t554;
    *(uint64_t*)0x7fff001fef90 = v8463;

    // 0x141767f6a: mov qword ptr [r15 + 0x158], rcx
    *(uint8_t*)0x7fff001fef9f = t555;
    *(uint8_t*)0x7fff001fef9e = t556;
    *(uint8_t*)0x7fff001fef9d = t557;
    *(uint8_t*)0x7fff001fef9c = t558;
    *(uint8_t*)0x7fff001fef9b = t559;
    *(uint8_t*)0x7fff001fef9a = t560;
    *(uint8_t*)0x7fff001fef99 = t561;
    *(uint64_t*)0x7fff001fef98 = v8496;

    // 0x141767fec: mov qword ptr [r15 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t562;
    *(uint8_t*)0x7fff001fefb6 = t563;
    *(uint8_t*)0x7fff001fefb5 = t564;
    *(uint8_t*)0x7fff001fefb4 = t565;
    *(uint8_t*)0x7fff001fefb3 = t566;
    *(uint8_t*)0x7fff001fefb2 = t567;
    *(uint8_t*)0x7fff001fefb1 = t568;
    *(uint64_t*)0x7fff001fefb0 = v8659;

    // 0x141768033: mov qword ptr [r15 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = 0x7d;
    *(uint8_t*)0x7fff001fefde = 0x44;
    *(uint8_t*)0x7fff001fefdd = 0xdb;
    *(uint8_t*)0x7fff001fefdc = 0xed;
    *(uint8_t*)0x7fff001fefdb = 0xc1;
    *(uint8_t*)0x7fff001fefda = 0xbe;
    *(uint8_t*)0x7fff001fefd9 = 0xcf;
    *(uint64_t*)0x7fff001fefd8 = v8726;

    // 0x14048cdc7: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x48;
    *(uint8_t*)0x7fff001fee39 = 0xcd;
    *(uint64_t*)0x7fff001fee38 = 0x14048cdcc;

    // 0x14048cdd4: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x48;
    *(uint8_t*)0x7fff001feff9 = 0xcd;
    *(uint64_t*)0x7fff001feff8 = 0x14048cdd8;

    // 0x0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t569;
    *(uint8_t*)0x0 = t569;

    // 0x2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t570;
    *(uint8_t*)0x0 = t570;

    // 0x4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t571;
    *(uint8_t*)0x0 = t571;

    // 0x6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t572;
    *(uint8_t*)0x0 = t572;

    // 0x8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t573;
    *(uint8_t*)0x0 = t573;

    // 0xa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t574;
    *(uint8_t*)0x0 = t574;

    // 0xc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t575;
    *(uint8_t*)0x0 = t575;

    // 0xe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t576;
    *(uint8_t*)0x0 = t576;

    // 0x10: add byte ptr [rax], al
    *(uint8_t*)0x0 = t577;
    *(uint8_t*)0x0 = t577;

    // 0x12: add byte ptr [rax], al
    *(uint8_t*)0x0 = t578;
    *(uint8_t*)0x0 = t578;

    // 0x14: add byte ptr [rax], al
    *(uint8_t*)0x0 = t579;
    *(uint8_t*)0x0 = t579;

    // 0x16: add byte ptr [rax], al
    *(uint8_t*)0x0 = t580;
    *(uint8_t*)0x0 = t580;

    // 0x18: add byte ptr [rax], al
    *(uint8_t*)0x0 = t581;
    *(uint8_t*)0x0 = t581;

    // 0x1a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t582;
    *(uint8_t*)0x0 = t582;

    // 0x1c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t583;
    *(uint8_t*)0x0 = t583;

    // 0x1e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t584;
    *(uint8_t*)0x0 = t584;

    // 0x20: add byte ptr [rax], al
    *(uint8_t*)0x0 = t585;
    *(uint8_t*)0x0 = t585;

    // 0x22: add byte ptr [rax], al
    *(uint8_t*)0x0 = t586;
    *(uint8_t*)0x0 = t586;

    // 0x24: add byte ptr [rax], al
    *(uint8_t*)0x0 = t587;
    *(uint8_t*)0x0 = t587;

    // 0x26: add byte ptr [rax], al
    *(uint8_t*)0x0 = t588;
    *(uint8_t*)0x0 = t588;

    // 0x28: add byte ptr [rax], al
    *(uint8_t*)0x0 = t589;
    *(uint8_t*)0x0 = t589;

    // 0x2a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t590;
    *(uint8_t*)0x0 = t590;

    // 0x2c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t591;
    *(uint8_t*)0x0 = t591;

    // 0x2e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t592;
    *(uint8_t*)0x0 = t592;

    // 0x30: add byte ptr [rax], al
    *(uint8_t*)0x0 = t593;
    *(uint8_t*)0x0 = t593;

    // 0x32: add byte ptr [rax], al
    *(uint8_t*)0x0 = t594;
    *(uint8_t*)0x0 = t594;

    // 0x34: add byte ptr [rax], al
    *(uint8_t*)0x0 = t595;
    *(uint8_t*)0x0 = t595;

    // 0x36: add byte ptr [rax], al
    *(uint8_t*)0x0 = t596;
    *(uint8_t*)0x0 = t596;

    // 0x38: add byte ptr [rax], al
    *(uint8_t*)0x0 = t597;
    *(uint8_t*)0x0 = t597;

    // 0x3a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t598;
    *(uint8_t*)0x0 = t598;

    // 0x3c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t599;
    *(uint8_t*)0x0 = t599;

    // 0x3e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t600;
    *(uint8_t*)0x0 = t600;

    // 0x40: add byte ptr [rax], al
    *(uint8_t*)0x0 = t601;
    *(uint8_t*)0x0 = t601;

    // 0x42: add byte ptr [rax], al
    *(uint8_t*)0x0 = t602;
    *(uint8_t*)0x0 = t602;

    // 0x44: add byte ptr [rax], al
    *(uint8_t*)0x0 = t603;
    *(uint8_t*)0x0 = t603;

    // 0x46: add byte ptr [rax], al
    *(uint8_t*)0x0 = t604;
    *(uint8_t*)0x0 = t604;

    // 0x48: add byte ptr [rax], al
    *(uint8_t*)0x0 = t605;
    *(uint8_t*)0x0 = t605;

    // 0x4a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t606;
    *(uint8_t*)0x0 = t606;

    // 0x4c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t607;
    *(uint8_t*)0x0 = t607;

    // 0x4e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t608;
    *(uint8_t*)0x0 = t608;

    // 0x50: add byte ptr [rax], al
    *(uint8_t*)0x0 = t609;
    *(uint8_t*)0x0 = t609;

    // 0x52: add byte ptr [rax], al
    *(uint8_t*)0x0 = t610;
    *(uint8_t*)0x0 = t610;

    // 0x54: add byte ptr [rax], al
    *(uint8_t*)0x0 = t611;
    *(uint8_t*)0x0 = t611;
```
