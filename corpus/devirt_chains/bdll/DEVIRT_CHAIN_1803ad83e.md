# Devirtualized pseudocode — chain bdll_1803ad83e

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803ad83e` |
| seed | `0x5233c7040bc9d302` |
| insns_emulated | `3642` |
| expected_insns | `1215` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x8d91a5165c3d60d9` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1152 |
| raw mem_writes | 6282 |
| stmts after lifting | 2888 |
| constant-only writes before fold | 1712 |
| constant-only writes after fold  | 1712 |
| byte-stores coalesced | 169 |
| stmts killed by DCE | 881 |
| CSE duplicate RHS avoided | 69 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.90 |

## Final register state (meta.final_regs)

```
   rax = 0xbf89c1708d1e7543
   rcx = 0x771f288a4633d40a
   rdx = 0x80
   r12 = 0xef2a6e9908bc8b47
   r13 = 0x0
   rsp = 0x7fff001fef98
   rip = 0x8d91a5165c3d60db
```

## CSE common sub-expressions

```
    t1 = (v5003 - v4780)
    t2 = (v5015 + v5005)
    t3 = (v5030 + v5022)
    t4 = (v5104 + v5005)
    t5 = (v5161 + v5005)
    t6 = (v5176 + v5168)
    t7 = (v5231 + v5005)
    t8 = (v5288 + v5005)
    t9 = (v5303 + v5295)
   t10 = zext<?>(v5419)
   t11 = zext<?>(v5422)
   t12 = zext<?>(v5446)
   t13 = zext<?>(v5556)
   t14 = zext<?>(v5559)
   t15 = zext<?>(v5567)
   t16 = zext<?>(v5576)
   t17 = zext<?>(v5579)
   t18 = zext<?>(v5588)
   t19 = (v5596 >> 0x18)
   t20 = (v5605 >> 0x17)
   t21 = zext<?>(v5614)
   t22 = concat(0x0, ((v5631 == 1) ? 0x1 : 0x0))
   t23 = concat(0x0, (((~(v5648) & ~(v5652)) == 1) ? 0x1 : 0x0))
   t24 = zext<?>(v5656)
   t25 = zext<?>(v5667)
   t26 = zext<?>(v5672)
   t27 = zext<?>(v5681)
   t28 = (v5682 << 0x18)
   t29 = (v5692 | v5589)
   t30 = zext<?>(v5708)
   t31 = zext<?>(v5716)
   t32 = (v5735 >> 0x30)
   t33 = (v5554 >> 0x2f)
   t34 = zext<?>(v5751)
   t35 = concat(0x0, ((v5771 == 1) ? 0x1 : 0x0))
   t36 = zext<?>(v5775)
   t37 = concat(0x0, ((v5792 == 1) ? 0x1 : 0x0))
   t38 = zext<?>(v5800)
   t39 = zext<?>(v5808)
   t40 = zext<?>(v5817)
   t41 = concat(0x0, ((v5838 == 1) ? 0x1 : 0x0))
   t42 = zext<?>(v5842)
   t43 = concat(0x0, (((~(v5859) & ~(v5863)) == 1) ? 0x1 : 0x0))
   t44 = zext<?>(v5876)
   t45 = zext<?>(v5884)
   t46 = zext<?>(v5892)
   t47 = zext<?>(v5901)
   t48 = zext<?>(v5910)
   t49 = (v5911 << 0x30)
   t50 = (v5699 & v5926)
   t51 = (v5939 ^ v5935)
   t52 = (v5941 * v5935)
   t53 = (v5952 >> 0x3c)
   t54 = (v5961 >> 0x20)
   t55 = (v5963 >> (zext<64>(extract<7:0>(v5954)) & 0x3f))
   t56 = (v5928 | v5919)
   t57 = (v5970 ^ v5948)
   t58 = (v6005 * v5935)
   t59 = (v6018 ^ v6016)
   t60 = (v6022 * v6016)
   t61 = (v6033 >> 0x3c)
   t62 = (v6042 >> 0x20)
   t63 = (v6044 >> (zext<64>(extract<7:0>(v6035)) & 0x3f))
   t64 = (v6051 ^ v6029)
   t65 = (v6058 * v6016)
   t66 = (v6065 ^ v6012)
   t67 = (v6078 ^ v6076)
   t68 = (v6082 * v6076)
   t69 = (v6093 >> 0x3c)
   t70 = (v6102 >> 0x20)
   t71 = (v6104 >> (zext<64>(extract<7:0>(v6095)) & 0x3f))
   t72 = (v6118 + v6069)
   t73 = (v6111 ^ v6089)
   t74 = (v6128 * v6076)
   t75 = (v6135 ^ v6012)
   t76 = (v6148 ^ v6146)
   t77 = (v6150 * v6146)
   t78 = (v6161 >> 0x3c)
   t79 = (v6170 >> 0x20)
   t80 = (v6172 >> (zext<64>(extract<7:0>(v6163)) & 0x3f))
   t81 = (v6186 ^ v6139)
   t82 = (v6179 ^ v6157)
   t83 = (v6195 * v6146)
   t84 = (v6202 ^ v6012)
   t85 = (v6213 ^ v6206)
   t86 = (v6215 | v6188)
   t87 = concat(0x0, ((v6251 == 1) ? 0x1 : 0x0))
   t88 = (v6257 ^ v6255)
   t89 = (v6259 * v6255)
   t90 = (v6270 >> 0x3c)
   t91 = (v6279 >> 0x20)
   t92 = (v6281 >> (zext<64>(extract<7:0>(v6272)) & 0x3f))
   t93 = (v6288 ^ v6266)
   t94 = (v6295 * v6255)
   t95 = (v6302 ^ v6012)
   t96 = concat(0x0, ((v6328 == 1) ? 0x1 : 0x0))
   t97 = zext<?>(v6332)
   t98 = (v6333 * v6120)
   t99 = (v6450 - v6340)
  t100 = (v6460 + v6340)
  t101 = (v6472 - v6464)
  t102 = (v6482 + v6474)
  t103 = concat(extract<63:8>(v6080), 0x0)
  t104 = concat(extract<63:8>(v5709), 0x1)
  t105 = (v6603 - v6512)
  t106 = (v6512 + v6626)
  t107 = (v6632 - v6630)
  t108 = (v6630 + v6642)
  t109 = (v6654 - v6646)
  t110 = (v6792 - v6512)
  t111 = (v6794 - v6626)
  t112 = (v6802 - v6642)
  t113 = (v6810 - v6775)
  t114 = (v6826 + v6818)
  t115 = (v6512 + v4566)
  t116 = (v6836 + v6626)
  t117 = (v6844 + v6642)
  t118 = (v6852 + v6775)
  t119 = (v6868 + v6860)
  t120 = (v6914 - v6912)
  t121 = (v6924 + v6912)
  t122 = (v6936 - v6928)
  t123 = (v6969 - v6971)
  t124 = zext<?>(v7018)
  t125 = zext<?>(v7026)
  t126 = (v7008 + v6971)
  t127 = zext<?>(v7051)
  t128 = (v7068 >> 0x18)
  t129 = zext<?>(v7081)
  t130 = zext<?>(v7084)
  t131 = concat(0x0, (((~(v7101) & ~(v7105)) == 1) ? 0x1 : 0x0))
  t132 = concat(0x0, (((~(v7118) & ~(v7122)) == 1) ? 0x1 : 0x0))
  t133 = zext<?>(v7141)
  t134 = zext<?>(v7152)
  t135 = zext<?>(v7160)
  t136 = zext<?>(v7169)
  t137 = zext<?>(v7180)
  t138 = (v7170 << 0x18)
  t139 = (v7202 >> 0x30)
  t140 = zext<?>(v7215)
  t141 = concat(0x0, (((~(v7232) & ~(v7236)) == 1) ? 0x1 : 0x0))
  t142 = zext<?>(v7240)
  t143 = concat(0x0, ((v7261 == 1) ? 0x1 : 0x0))
  t144 = zext<?>(v7265)
  t145 = zext<?>(v7273)
  t146 = concat(0x0, (((~(v7290) & ~(v7294)) == 1) ? 0x1 : 0x0))
  t147 = zext<?>(v7298)
  t148 = zext<?>(v7307)
  t149 = concat(0x0, ((v7328 == 1) ? 0x1 : 0x0))
  t150 = zext<?>(v7332)
  t151 = zext<?>(v7340)
  t152 = zext<?>(v7348)
  t153 = zext<?>(v7357)
  t154 = zext<?>(v7366)
  t155 = zext<?>(v7375)
  t156 = (v7195 & v7384)
  t157 = (v7376 << 0x30)
  t158 = (v7386 | v7393)
  t159 = (v7407 * v7400)
  t160 = (v7400 - v7041)
  t161 = (v7409 - v7041)
  t162 = (v7041 + v7423)
  t163 = (v7427 - v7423)
  t164 = (v7473 * v7469)
  t165 = (v7479 * v7469)
  t166 = (v7485 & v7487)
  t167 = (v7481 - v7467)
  t168 = (v7504 * v7489)
  t169 = (v7489 + v7496)
  t170 = (v7506 + v7496)
  t171 = (v7475 + v7467)
  t172 = (v7518 - v7534)
  t173 = (v7526 + v7534)
  t174 = (v7618 * v7620)
  t175 = (v7620 - v7626)
  t176 = (v7626 + v7645)
  t177 = (v7653 - v7649)
  t178 = (v7610 + v7655)
  t179 = (v7679 - v7649)
  t180 = (v7683 - v7673)
  t181 = (v7699 + v7691)
  t182 = (v7645 + v7673)
  t183 = (v7628 - v7709)
  t184 = (v7622 - v7649)
  t185 = (v7725 - v7673)
  t186 = (v7673 + v7649)
  t187 = (v7717 - v7751)
  t188 = (v7733 - v7751)
  t189 = (v7741 + v7751)
  t190 = (v7763 - v7781)
  t191 = (v7771 + v7781)
  t192 = (v7820 >> 0x2e)
  t193 = (v7843 * v7822)
  t194 = (v7845 - v7851)
  t195 = (v7847 - v7851)
  t196 = (v7851 + v7861)
  t197 = (v7865 - v7861)
  t198 = (v7922 & 0xffffffffffffff00)
  t199 = (v7924 | v7918)
  t200 = (v7938 * v7931)
  t201 = (v7931 - v7920)
  t202 = (v7940 - v7920)
  t203 = (v7956 - v7952)
  t204 = (v7972 + v7952)
  t205 = (v7920 + v7976)
  t206 = -(v7976)
  t207 = (v8011 + v7984)
  t208 = (v8034 * v8036)
  t209 = (v8164 * v8160)
  t210 = (v8166 + v8038)
  t211 = (v8178 * v8036)
  t212 = (v8160 * v8184)
  t213 = (v8186 + v8180)
  t214 = (v9016 + v8301)
  t215 = (v9228 * v9226)
  t216 = (v9234 >> 0x20)
  t217 = (v9243 >> 0x3c)
  t218 = (v9236 >> (zext<64>(extract<7:0>(v9245)) & 0x3f))
  t219 = (v9252 ^ v9230)
  t220 = (v9259 * v9226)
  t221 = (v9266 ^ v9222)
  t222 = (v9216 << 0x2e)
  t223 = (v9277 | v9074)
  t224 = (v9319 * v9270)
  t225 = (v9325 ^ v9321)
  t226 = (v9218 << (zext<64>(extract<7:0>(v9327)) & 0x3f))
  t227 = (v9357 * v9270)
  t228 = (v9363 ^ v9222)
  t229 = (v9365 ^ v9359)
  t230 = (v9379 * v9270)
  t231 = (v9385 - v9381)
  t232 = extract<63:56>(v2059)
  t233 = extract<55:48>(v2059)
  t234 = extract<47:40>(v2059)
  t235 = extract<39:32>(v2059)
  t236 = extract<31:24>(v2059)
  t237 = extract<23:16>(v2059)
  t238 = extract<15:8>(v2059)
  t239 = extract<63:56>(v2050)
  t240 = extract<55:48>(v2050)
  t241 = extract<47:40>(v2050)
  t242 = extract<39:32>(v2050)
  t243 = extract<31:24>(v2050)
  t244 = extract<23:16>(v2050)
  t245 = extract<15:8>(v2050)
  t246 = extract<63:56>(v2056)
  t247 = extract<55:48>(v2056)
  t248 = extract<47:40>(v2056)
  t249 = extract<39:32>(v2056)
  t250 = extract<31:24>(v2056)
  t251 = extract<23:16>(v2056)
  t252 = extract<15:8>(v2056)
  t253 = extract<63:56>(v2048)
  t254 = extract<55:48>(v2048)
  t255 = extract<47:40>(v2048)
  t256 = extract<39:32>(v2048)
  t257 = extract<31:24>(v2048)
  t258 = extract<23:16>(v2048)
  t259 = extract<15:8>(v2048)
  t260 = extract<63:56>(v2049)
  t261 = extract<55:48>(v2049)
  t262 = extract<47:40>(v2049)
  t263 = extract<39:32>(v2049)
  t264 = extract<31:24>(v2049)
  t265 = extract<23:16>(v2049)
  t266 = extract<15:8>(v2049)
  t267 = extract<63:56>(v2055)
  t268 = extract<55:48>(v2055)
  t269 = extract<47:40>(v2055)
  t270 = extract<39:32>(v2055)
  t271 = extract<31:24>(v2055)
  t272 = extract<23:16>(v2055)
  t273 = extract<15:8>(v2055)
  t274 = extract<63:56>(v2054)
  t275 = extract<55:48>(v2054)
  t276 = extract<47:40>(v2054)
  t277 = extract<39:32>(v2054)
  t278 = extract<31:24>(v2054)
  t279 = extract<23:16>(v2054)
  t280 = extract<15:8>(v2054)
  t281 = extract<63:56>(v2051)
  t282 = extract<55:48>(v2051)
  t283 = extract<47:40>(v2051)
  t284 = extract<39:32>(v2051)
  t285 = extract<31:24>(v2051)
  t286 = extract<23:16>(v2051)
  t287 = extract<15:8>(v2051)
  t288 = extract<63:56>(v2247)
  t289 = extract<55:48>(v2247)
  t290 = extract<47:40>(v2247)
  t291 = extract<39:32>(v2247)
  t292 = extract<31:24>(v2247)
  t293 = extract<23:16>(v2247)
  t294 = extract<15:8>(v2247)
  t295 = extract<63:56>(v2058)
  t296 = extract<55:48>(v2058)
  t297 = extract<47:40>(v2058)
  t298 = extract<39:32>(v2058)
  t299 = extract<31:24>(v2058)
  t300 = extract<23:16>(v2058)
  t301 = extract<15:8>(v2058)
  t302 = extract<63:56>(v2053)
  t303 = extract<55:48>(v2053)
  t304 = extract<47:40>(v2053)
  t305 = extract<39:32>(v2053)
  t306 = extract<31:24>(v2053)
  t307 = extract<23:16>(v2053)
  t308 = extract<15:8>(v2053)
  t309 = extract<63:56>(v2057)
  t310 = extract<55:48>(v2057)
  t311 = extract<47:40>(v2057)
  t312 = extract<39:32>(v2057)
  t313 = extract<31:24>(v2057)
  t314 = extract<23:16>(v2057)
  t315 = extract<15:8>(v2057)
  t316 = extract<63:56>(v4581)
  t317 = extract<55:48>(v4581)
  t318 = extract<47:40>(v4581)
  t319 = extract<39:32>(v4581)
  t320 = extract<31:24>(v4581)
  t321 = extract<23:16>(v4581)
  t322 = extract<15:8>(v4581)
  t323 = extract<63:56>(v4607)
  t324 = extract<55:48>(v4607)
  t325 = extract<47:40>(v4607)
  t326 = extract<39:32>(v4607)
  t327 = extract<31:24>(v4607)
  t328 = extract<23:16>(v4607)
  t329 = extract<15:8>(v4607)
  t330 = extract<63:56>(v4620)
  t331 = extract<55:48>(v4620)
  t332 = extract<47:40>(v4620)
  t333 = extract<39:32>(v4620)
  t334 = extract<31:24>(v4620)
  t335 = extract<23:16>(v4620)
  t336 = extract<15:8>(v4620)
  t337 = extract<63:56>(v4646)
  t338 = extract<55:48>(v4646)
  t339 = extract<47:40>(v4646)
  t340 = extract<39:32>(v4646)
  t341 = extract<31:24>(v4646)
  t342 = extract<23:16>(v4646)
  t343 = extract<15:8>(v4646)
  t344 = extract<63:56>(v4661)
  t345 = extract<55:48>(v4661)
  t346 = extract<47:40>(v4661)
  t347 = extract<39:32>(v4661)
  t348 = extract<31:24>(v4661)
  t349 = extract<23:16>(v4661)
  t350 = extract<15:8>(v4661)
  t351 = extract<63:56>(v4674)
  t352 = extract<55:48>(v4674)
  t353 = extract<47:40>(v4674)
  t354 = extract<39:32>(v4674)
  t355 = extract<31:24>(v4674)
  t356 = extract<23:16>(v4674)
  t357 = extract<15:8>(v4674)
  t358 = extract<63:56>(v4687)
  t359 = extract<55:48>(v4687)
  t360 = extract<47:40>(v4687)
  t361 = extract<39:32>(v4687)
  t362 = extract<31:24>(v4687)
  t363 = extract<23:16>(v4687)
  t364 = extract<15:8>(v4687)
  t365 = extract<63:56>(v4700)
  t366 = extract<55:48>(v4700)
  t367 = extract<47:40>(v4700)
  t368 = extract<39:32>(v4700)
  t369 = extract<31:24>(v4700)
  t370 = extract<23:16>(v4700)
  t371 = extract<15:8>(v4700)
  t372 = extract<31:0>(v4579)
  t373 = (v5419 & 0x1bbeb1)
  t374 = extract<31:0>((v5423 * 0x2))
  t375 = extract<31:0>((0xffffffffff9bbeb1 + v4579))
  t376 = (v5556 & 0xffffff)
  t377 = -(v5446)
  t378 = extract<31:0>((v4579 + v5568))
  t379 = (v5576 + 0xff9bbeb1)
  t380 = (v5579 & 0xffffff)
  t381 = (extract<31:0>(v5607) & 0xffb70787)
  t382 = (v5559 - 0x9bbeb1)
  t383 = (v5588 - v5559)
  t384 = (extract<31:0>(v5598) + extract<31:0>(v5637))
  t385 = extract<31:0>((v5657 + v5665))
  t386 = (v5667 - v5614)
  t387 = (v5672 - extract<31:0>(v5654))
  t388 = (v5667 & 0xffffff)
  t389 = (v5681 & 0xffffff)
  t390 = extract<63:56>(v5554)
  t391 = extract<55:48>(v5554)
  t392 = extract<47:40>(v5554)
  t393 = extract<39:32>(v5554)
  t394 = extract<31:24>(v5554)
  t395 = extract<23:16>(v5554)
  t396 = extract<15:8>(v5554)
  t397 = (extract<31:0>(v5744) & 0x214a)
  t398 = (v5656 & 0xffffff)
  t399 = (extract<31:0>(v5773) & extract<31:0>(v5637))
  t400 = (v5708 - 0x5b83c3)
  t401 = (extract<31:0>(v5798) | v5775)
  t402 = (v5614 + extract<31:0>(v5654))
  t403 = -(v5808)
  t404 = (v5817 & 0xffffff)
  t405 = (extract<31:0>(v5840) & extract<31:0>(v5654))
  t406 = (v5716 - v5708)
  t407 = (extract<31:0>(v5865) | v5842)
  t408 = (v5876 | v5751)
  t409 = (v5800 + extract<31:0>(v5737))
  t410 = (v5892 - v5884)
  t411 = (v5901 + 0x10a5)
  t412 = extract<63:56>(v5977)
  t413 = extract<55:48>(v5977)
  t414 = extract<47:40>(v5977)
  t415 = extract<39:32>(v5977)
  t416 = extract<31:24>(v5977)
  t417 = extract<23:16>(v5977)
  t418 = extract<15:8>(v5977)
  t419 = (v6306 - v6313)
  t420 = (extract<31:0>(v6330) & extract<31:0>(v6253))
  t421 = extract<63:56>(v6893)
  t422 = extract<55:48>(v6893)
  t423 = extract<47:40>(v6893)
  t424 = extract<39:32>(v6893)
  t425 = extract<31:24>(v6893)
  t426 = extract<23:16>(v6893)
  t427 = extract<15:8>(v6893)
  t428 = extract<63:56>(v6950)
  t429 = extract<55:48>(v6950)
  t430 = extract<47:40>(v6950)
  t431 = extract<39:32>(v6950)
  t432 = extract<31:24>(v6950)
  t433 = extract<23:16>(v6950)
  t434 = extract<15:8>(v6950)
  t435 = extract<31:0>(v7016)
  t436 = (v7026 & 0xffffff)
  t437 = extract<31:0>(v7072)
  t438 = -(v7051)
  t439 = extract<63:56>(v6971)
  t440 = extract<55:48>(v6971)
  t441 = extract<47:40>(v6971)
  t442 = extract<39:32>(v6971)
  t443 = extract<31:24>(v6971)
  t444 = extract<23:16>(v6971)
  t445 = extract<15:8>(v6971)
  t446 = (v7081 + extract<31:0>(v7107))
  t447 = (v7141 & 0xffffff)
  t448 = (v7141 - v7084)
  t449 = (v7160 - extract<31:0>(v7124))
  t450 = (v7169 & 0xffffff)
  t451 = extract<31:0>(v7204)
  t452 = -(v7152)
  t453 = (extract<31:0>(v7072) + extract<31:0>(v7107))
  t454 = (v7240 & 0xffffff)
  t455 = (extract<31:0>(v7263) & extract<31:0>(v7107))
  t456 = (v7265 | extract<31:0>(v7238))
  t457 = (v7180 - v7152)
  t458 = (v7084 + extract<31:0>(v7124))
  t459 = -(v7298)
  t460 = (v7307 & 0xffffff)
  t461 = (extract<31:0>(v7330) & extract<31:0>(v7124))
  t462 = (v7332 | extract<31:0>(v7296))
  t463 = (v7340 + v7215)
  t464 = (v7357 + v7273)
  t465 = (v7366 - v7348)
  t466 = extract<63:56>(v8129)
  t467 = extract<55:48>(v8129)
  t468 = extract<47:40>(v8129)
  t469 = extract<39:32>(v8129)
  t470 = extract<31:24>(v8129)
  t471 = extract<23:16>(v8129)
  t472 = extract<15:8>(v8129)
  t473 = extract<63:56>(v8301)
  t474 = extract<55:48>(v8301)
  t475 = extract<47:40>(v8301)
  t476 = extract<39:32>(v8301)
  t477 = extract<31:24>(v8301)
  t478 = extract<23:16>(v8301)
  t479 = extract<15:8>(v8301)
  t480 = extract<63:56>(v8314)
  t481 = extract<55:48>(v8314)
  t482 = extract<47:40>(v8314)
  t483 = extract<39:32>(v8314)
  t484 = extract<31:24>(v8314)
  t485 = extract<23:16>(v8314)
  t486 = extract<15:8>(v8314)
  t487 = extract<63:56>(v7457)
  t488 = extract<55:48>(v7457)
  t489 = extract<47:40>(v7457)
  t490 = extract<39:32>(v7457)
  t491 = extract<31:24>(v7457)
  t492 = extract<23:16>(v7457)
  t493 = extract<15:8>(v7457)
  t494 = extract<63:56>(v7558)
  t495 = extract<55:48>(v7558)
  t496 = extract<47:40>(v7558)
  t497 = extract<39:32>(v7558)
  t498 = extract<31:24>(v7558)
  t499 = extract<23:16>(v7558)
  t500 = extract<15:8>(v7558)
  t501 = extract<63:56>(v7835)
  t502 = extract<55:48>(v7835)
  t503 = extract<47:40>(v7835)
  t504 = extract<39:32>(v7835)
  t505 = extract<31:24>(v7835)
  t506 = extract<23:16>(v7835)
  t507 = extract<15:8>(v7835)
  t508 = extract<63:56>(v7893)
  t509 = extract<55:48>(v7893)
  t510 = extract<47:40>(v7893)
  t511 = extract<39:32>(v7893)
  t512 = extract<31:24>(v7893)
  t513 = extract<23:16>(v7893)
  t514 = extract<15:8>(v7893)
  t515 = extract<63:56>(v8015)
  t516 = extract<55:48>(v8015)
  t517 = extract<47:40>(v8015)
  t518 = extract<39:32>(v8015)
  t519 = extract<31:24>(v8015)
  t520 = extract<23:16>(v8015)
  t521 = extract<15:8>(v8015)
  t522 = extract<63:56>(v8202)
  t523 = extract<55:48>(v8202)
  t524 = extract<47:40>(v8202)
  t525 = extract<39:32>(v8202)
  t526 = extract<31:24>(v8202)
  t527 = extract<23:16>(v8202)
  t528 = extract<15:8>(v8202)
  t529 = extract<63:56>(v9080)
  t530 = extract<55:48>(v9080)
  t531 = extract<47:40>(v9080)
  t532 = extract<39:32>(v9080)
  t533 = extract<31:24>(v9080)
  t534 = extract<23:16>(v9080)
  t535 = extract<15:8>(v9080)
  t536 = extract<63:56>(v9084)
  t537 = extract<55:48>(v9084)
  t538 = extract<47:40>(v9084)
  t539 = extract<39:32>(v9084)
  t540 = extract<31:24>(v9084)
  t541 = extract<23:16>(v9084)
  t542 = extract<15:8>(v9084)
  t543 = extract<63:56>(v9100)
  t544 = extract<55:48>(v9100)
  t545 = extract<47:40>(v9100)
  t546 = extract<39:32>(v9100)
  t547 = extract<31:24>(v9100)
  t548 = extract<23:16>(v9100)
  t549 = extract<15:8>(v9100)
  t550 = extract<63:56>(v9058)
  t551 = extract<55:48>(v9058)
  t552 = extract<47:40>(v9058)
  t553 = extract<39:32>(v9058)
  t554 = extract<31:24>(v9058)
  t555 = extract<23:16>(v9058)
  t556 = extract<15:8>(v9058)
  t557 = extract<63:56>(v9092)
  t558 = extract<55:48>(v9092)
  t559 = extract<47:40>(v9092)
  t560 = extract<39:32>(v9092)
  t561 = extract<31:24>(v9092)
  t562 = extract<23:16>(v9092)
  t563 = extract<15:8>(v9092)
  t564 = -(v9218)
  t565 = extract<7:0>(v9381)
  t566 = (0x2 * extract<7:0>(v9381))
  t567 = (0x3 * extract<7:0>(v9381))
  t568 = (0x4 * extract<7:0>(v9381))
  t569 = (0x5 * extract<7:0>(v9381))
  t570 = (0x6 * extract<7:0>(v9381))
  t571 = (0x7 * extract<7:0>(v9381))
  t572 = (0x8 * extract<7:0>(v9381))
  t573 = (0x9 * extract<7:0>(v9381))
  t574 = (0xa * extract<7:0>(v9381))
  t575 = (0xb * extract<7:0>(v9381))
  t576 = (0xc * extract<7:0>(v9381))
  t577 = (0xd * extract<7:0>(v9381))
  t578 = (0xe * extract<7:0>(v9381))
  t579 = (0xf * extract<7:0>(v9381))
  t580 = (0x10 * extract<7:0>(v9381))
  t581 = (0x11 * extract<7:0>(v9381))
  t582 = (0x12 * extract<7:0>(v9381))
  t583 = (0x13 * extract<7:0>(v9381))
  t584 = (0x14 * extract<7:0>(v9381))
  t585 = (0x15 * extract<7:0>(v9381))
  t586 = (0x16 * extract<7:0>(v9381))
  t587 = (0x17 * extract<7:0>(v9381))
  t588 = (0x18 * extract<7:0>(v9381))
  t589 = (0x19 * extract<7:0>(v9381))
  t590 = (0x1a * extract<7:0>(v9381))
  t591 = (0x1b * extract<7:0>(v9381))
  t592 = (0x1c * extract<7:0>(v9381))
  t593 = (0x1d * extract<7:0>(v9381))
  t594 = (0x1e * extract<7:0>(v9381))
  t595 = (0x1f * extract<7:0>(v9381))
  t596 = (0x20 * extract<7:0>(v9381))
  t597 = (0x21 * extract<7:0>(v9381))
  t598 = (0x22 * extract<7:0>(v9381))
  t599 = (0x23 * extract<7:0>(v9381))
  t600 = (0x24 * extract<7:0>(v9381))
  t601 = (0x25 * extract<7:0>(v9381))
  t602 = (0x26 * extract<7:0>(v9381))
  t603 = (0x27 * extract<7:0>(v9381))
  t604 = (0x28 * extract<7:0>(v9381))
  t605 = (0x29 * extract<7:0>(v9381))
  t606 = (0x2a * extract<7:0>(v9381))
  t607 = (0x2b * extract<7:0>(v9381))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x181525de9: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x18124fa8e: mov rbp, rsp
    rbp = v2791;

    // 0x18124fa98: mov r15, qword ptr [r12 + 0x170]
    r15 = v2411;

    // 0x18124faa0: mov rsi, qword ptr [r12 + 0x1a8]
    rsi = v2752;

    // 0x18124fac5: mov rcx, r15
    rcx = v2813;

    // 0x18124facb: imul rcx, rdx
    rcx = v2851;

    // 0x18124fafa: mov r8, rsi
    r8 = v2815;

    // 0x18124fb17: mov rsi, r15
    rsi = v2813;

    // 0x18124fb1a: xor rsi, rdx
    rsi = v2942;

    // 0x18124fb21: mov rcx, rsi
    rcx = v2953;

    // 0x18124fb28: mov rax, rsi
    rax = v2953;

    // 0x18124fb43: mov rsi, r15
    rsi = v2813;

    // 0x18124fb46: xor rsi, rdx
    rsi = v2993;

    // 0x18124fb4d: mov rcx, rsi
    rcx = v3004;

    // 0x18124fb54: mov rdi, rsi
    rdi = v3004;

    // 0x18124fb68: mov r10, rdi
    r10 = v3040;

    // 0x18124fb82: mov rsi, r15
    rsi = v2813;

    // 0x18124fb85: xor rsi, rax
    rsi = v3062;

    // 0x18124fb8c: mov rcx, rsi
    rcx = v3073;

    // 0x18124fb93: mov rdi, rsi
    rdi = v3073;

    // 0x18124fbd2: mov rsi, r15
    rsi = v2813;

    // 0x18124fbd5: xor rsi, rdx
    rsi = v3160;

    // 0x18124fbdc: mov rcx, rsi
    rcx = v3171;

    // 0x18124fbe3: mov rdi, rsi
    rdi = v3171;

    // 0x18124fc39: mov rdi, r15
    rdi = v2813;

    // 0x18124fc3c: xor rdi, rsi
    rdi = v3295;

    // 0x18124fc43: mov rcx, rdi
    rcx = v3306;

    // 0x18124fc4a: mov rdx, rdi
    rdx = v3306;

    // 0x18124fc65: mov rdi, r15
    rdi = v2813;

    // 0x18124fc68: xor rdi, rsi
    rdi = v3346;

    // 0x18124fc6f: mov rcx, rdi
    rcx = v3357;

    // 0x18124fc76: mov r9, rdi
    r9 = v3357;

    // 0x18124fcb2: mov rdi, r15
    rdi = v2813;

    // 0x18124fcb5: xor rdi, rsi
    rdi = v3438;

    // 0x18124fcbc: mov rcx, rdi
    rcx = v3449;

    // 0x18124fcc3: mov r9, rdi
    r9 = v3449;

    // 0x18124fcf9: mov rdi, r15
    rdi = v2813;

    // 0x18124fcfc: xor rdi, rsi
    rdi = v3520;

    // 0x18124fd03: mov rcx, rdi
    rcx = v3531;

    // 0x18124fd0a: mov r9, rdi
    r9 = v3531;

    // 0x18124fd11: shr r9, cl
    r9 = v3546;

    // 0x18124fd43: mov r10, rdx
    r10 = v3602;

    // 0x18124fd46: xor r10, r9
    r10 = v3604;

    // 0x18124fd4d: mov rcx, r10
    rcx = v3615;

    // 0x18124fd54: mov rdi, r10
    rdi = v3615;

    // 0x18124fd68: mov r14, rdx
    r14 = v3602;

    // 0x18124fd6b: xor r14, r11
    r14 = v3644;

    // 0x18124fd72: mov rcx, r14
    rcx = v3655;

    // 0x18124fd79: mov rsi, r14
    rsi = v3655;

    // 0x18124fd80: shr rsi, cl
    rsi = v3670;

    // 0x18124fdce: mov r9, rdx
    r9 = v3602;

    // 0x18124fdd1: xor r9, rdi
    r9 = v3767;

    // 0x18124fdd8: mov rcx, r9
    rcx = v3778;

    // 0x18124fddf: mov r10, r9
    r10 = v3778;

    // 0x18124fe19: xor rdx, rdi
    rdx = v3851;

    // 0x18124fe20: mov rcx, rdx
    rcx = v3860;

    // 0x18124fe27: mov r9, rdx
    r9 = v3860;

    // 0x18124fe64: mov rdi, r15
    rdi = v2813;

    // 0x18124fe67: xor rdi, rsi
    rdi = v3947;

    // 0x18124fe6e: mov rcx, rdi
    rcx = v3958;

    // 0x18124fe75: mov rdx, rdi
    rdx = v3958;

    // 0x18124fe89: mov rax, r15
    rax = v2813;

    // 0x18124fe8c: xor rax, r9
    rax = v3987;

    // 0x18124fe93: mov rcx, rax
    rcx = v3998;

    // 0x18124fe9a: mov r10, rax
    r10 = v3998;

    // 0x18124fed4: mov rsi, r15
    rsi = v2813;

    // 0x18124fed7: xor rsi, rdx
    rsi = v4072;

    // 0x18124fede: mov rcx, rsi
    rcx = v4083;

    // 0x18124fee5: mov rdi, rsi
    rdi = v4083;

    // 0x18124ff22: mov rsi, r15
    rsi = v2813;

    // 0x18124ff25: xor rsi, rdx
    rsi = v4167;

    // 0x18124ff2c: mov rcx, rsi
    rcx = v4178;

    // 0x18124ff33: mov rdi, rsi
    rdi = v4178;

    // 0x18124ff59: mov rdi, rdx
    rdi = v4242;

    // 0x18124ff8e: mov r13, qword ptr [rbp - 0x48]
    r13 = v3256;

    // 0x18124ff99: mov r8, qword ptr [rbp - 0x90]
    r8 = v2815;

    // 0x18124ffa5: mov rdx, rax
    rdx = v4353;

    // 0x18124ffb2: mov r11, qword ptr [rbp - 0x58]
    r11 = v2834;

    // 0x18124ffb9: mov rsi, rax
    rsi = v4377;

    // 0x18124ffd0: mov rdi, rax
    rdi = v4415;

    // 0x18124ffed: or rax, rdx
    rax = v4360;

    // 0x18124fff3: or rax, rdi
    rax = v4471;

    // 0x18124fff6: or rax, r13
    rax = v4478;

    // 0x181250006: imul rcx, rax
    rcx = v4499;

    // 0x181250014: mul rdx
    rax = v4505;

    // 0x181250017: add rdx, rcx
    rdx = v4501;

    // 0x181250027: mov rcx, rax
    rcx = v4522;

    // 0x18125004e: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x181250059: mov r10, qword ptr [r12 + 8]
    r10 = v2059;

    // 0x18125005e: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x18125006a: mov rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x181250076: mov rax, qword ptr [r12 + 0x78]
    rax = v2048;

    // 0x181250082: mov rax, qword ptr [r12 + 0x80]
    rax = v2049;

    // 0x18125009d: mov rax, qword ptr [r12 + 0xa0]
    rax = v2055;

    // 0x1812500ac: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2398;

    // 0x1812500b4: mov rax, qword ptr [r12 + 0xc8]
    rax = v2051;

    // 0x1812500c3: mov r9, qword ptr [r12 + 0xf0]
    r9 = v2247;

    // 0x1812500d2: mov rax, qword ptr [r12 + 0x120]
    rax = v2058;

    // 0x1812500e1: mov rax, qword ptr [r12 + 0x138]
    rax = v2053;

    // 0x181250147: mov rdx, qword ptr [rbp - 0x38]
    rdx = v2859;

    // 0x181250175: mov rdx, r15
    rdx = v2813;

    // 0x18125019d: or rax, rcx
    rax = v4832;

    // 0x1812501a3: mov rcx, r15
    rcx = v2813;

    // 0x1812501ce: add rax, rcx
    rax = v4972;

    // 0x1812501d1: imul rax, r11
    rax = v4980;

    // 0x1812501d9: mov rax, r9
    rax = v4674;

    // 0x1812501dc: sub rax, r13
    rax = t1;

    // 0x1812501ec: add rcx, rax
    rcx = t2;

    // 0x1812501f9: add rdx, rcx
    rdx = t3;

    // 0x1812501fc: imul rdx, r11
    rdx = v5032;

    // 0x18125020b: mov rcx, r11
    rcx = v4375;

    // 0x18125020e: imul rcx, rax
    rcx = v5005;

    // 0x181250217: mov r9, r13
    r9 = v4780;

    // 0x181250255: lea rcx, [rsi + rax]
    rcx = t4;

    // 0x181250259: imul rcx, r11
    rcx = v5142;

    // 0x18125026e: add rcx, rax
    rcx = t5;

    // 0x18125027b: add rdx, rcx
    rdx = t6;

    // 0x181250298: imul rdx, r11
    rdx = v5178;

    // 0x1812502d8: lea rcx, [rsi + rax]
    rcx = t7;

    // 0x1812502dc: imul rcx, r11
    rcx = v5269;

    // 0x1812502f1: add rcx, rax
    rcx = t8;

    // 0x1812502fe: add r13, rcx
    r13 = t9;

    // 0x181250321: mov r9, rcx
    r9 = v5340;

    // 0x181250345: mov rdx, rcx
    rdx = v5380;

    // 0x181250365: mov rsi, rcx
    rsi = v5409;

    // 0x181250368: mov eax, r10d
    rax = t10;

    // 0x18125036b: and eax, 0x1bbeb1
    rax = t11;

    // 0x18125037d: lea eax, [rcx + rax*2]
    rax = t12;

    // 0x181250380: mov rdi, r11
    rdi = v4375;

    // 0x181250383: imul r13, r11
    r13 = v5305;

    // 0x181250398: imul r9, rdi
    r9 = v5348;

    // 0x1812503a3: imul rdx, rdi
    rdx = v5388;

    // 0x1812503b7: mov rdx, r15
    rdx = v2813;

    // 0x1812503c1: imul rsi, rdi
    rsi = v5417;

    // 0x1812503cc: mov rsi, r10
    rsi = v4579;

    // 0x1812503cf: lea ebx, [r10 - 0x64414f]
    rbx = t13;

    // 0x1812503d6: and ebx, r14d
    rbx = t14;

    // 0x1812503d9: neg eax
    rax = t15;

    // 0x1812503db: lea r8d, [r10 + rax]
    r8 = t16;

    // 0x1812503df: add r8d, 0xff9bbeb1
    r8 = t17;

    // 0x1812503e6: and r8d, r14d
    r8 = t18;

    // 0x1812503e9: mov rdx, r10
    rdx = v4579;

    // 0x1812503ec: shr rdx, 0x18
    rdx = t19;

    // 0x1812503f0: mov rcx, r10
    rcx = v4579;

    // 0x1812503f3: shr rcx, 0x17
    rcx = t20;

    // 0x1812503f7: and ecx, 0xffb70787
    rcx = t21;

    // 0x181250406: setb r9b
    r9 = t22;

    // 0x18125040f: seta dil
    rdi = t23;

    // 0x181250413: add edx, r9d
    rdx = t24;

    // 0x18125041c: lea r14d, [rdx + r15]
    r14 = t25;

    // 0x181250420: mov ebx, r14d
    rbx = t25;

    // 0x181250423: sub r14d, ecx
    r14 = t26;

    // 0x181250426: sub r14d, edi
    r14 = t27;

    // 0x181250429: mov r10d, r14d
    r10 = t27;

    // 0x18125042c: shl r14, 0x18
    r14 = t28;

    // 0x181250430: or r14, r8
    r14 = t29;

    // 0x181250438: and ebx, eax
    rbx = t30;

    // 0x18125043a: and r10d, eax
    r10 = t31;

    // 0x181250444: mov r8, rsi
    r8 = v5554;

    // 0x181250447: shr r8, 0x30
    r8 = t32;

    // 0x18125044b: shr rsi, 0x2f
    rsi = t33;

    // 0x18125044f: and esi, 0x214a
    rsi = t34;

    // 0x18125045d: sete al
    rax = t35;

    // 0x181250460: and eax, r9d
    rax = t36;

    // 0x181250468: setb dl
    rdx = t37;

    // 0x18125046b: or edx, eax
    rdx = t38;

    // 0x18125046d: add ecx, edi
    rcx = t39;

    // 0x18125046f: neg ecx
    rcx = t40;

    // 0x181250479: sete al
    rax = t41;

    // 0x18125047c: and eax, edi
    rax = t42;

    // 0x181250483: seta cl
    rcx = t43;

    // 0x181250492: or ecx, eax
    rcx = t44;

    // 0x181250494: or ecx, esi
    rcx = t45;

    // 0x181250496: add edx, r8d
    rdx = t46;

    // 0x181250499: sub edx, ecx
    rdx = t47;

    // 0x18125049b: add edx, 0x10a5
    rdx = t48;

    // 0x1812504a1: shl rdx, 0x30
    rdx = t49;

    // 0x1812504af: and r14, rax
    r14 = t50;

    // 0x1812504bc: mov r8, qword ptr [rbp - 0x10]
    r8 = v4700;

    // 0x1812504c0: mov rdi, r8
    rdi = v5937;

    // 0x1812504c3: xor rdi, rsi
    rdi = t51;

    // 0x1812504c6: imul rdi, rsi
    rdi = t52;

    // 0x1812504ca: mov rcx, rdi
    rcx = v5948;

    // 0x1812504cd: shr rcx, 0x3c
    rcx = t53;

    // 0x1812504d1: mov rax, rdi
    rax = v5948;

    // 0x1812504d4: shr rax, 0x20
    rax = t54;

    // 0x1812504d8: shr rax, cl
    rax = t55;

    // 0x1812504db: or r14, rdx
    r14 = t56;

    // 0x1812504e5: mov r10, qword ptr [rbp - 0x38]
    r10 = v5322;

    // 0x1812504ed: xor rax, rdi
    rax = t57;

    // 0x1812504f0: imul rax, rsi
    rax = t58;

    // 0x1812504fe: mov rsi, r8
    rsi = v5937;

    // 0x181250501: mov rdi, r8
    rdi = v5937;

    // 0x181250504: xor rsi, rdx
    rsi = t59;

    // 0x181250507: imul rsi, rdx
    rsi = t60;

    // 0x18125050b: mov rcx, rsi
    rcx = v6029;

    // 0x18125050e: shr rcx, 0x3c
    rcx = t61;

    // 0x181250512: mov r8, rsi
    r8 = v6029;

    // 0x181250515: shr r8, 0x20
    r8 = t62;

    // 0x181250519: shr r8, cl
    r8 = t63;

    // 0x18125051c: xor r8, rsi
    r8 = t64;

    // 0x18125051f: imul r8, rdx
    r8 = t65;

    // 0x181250523: xor r8, rax
    r8 = t66;

    // 0x181250530: mov r9, rdi
    r9 = v6020;

    // 0x181250533: mov r11, rdi
    r11 = v6020;

    // 0x181250536: xor r9, rsi
    r9 = t67;

    // 0x181250539: imul r9, rsi
    r9 = t68;

    // 0x18125053d: mov rcx, r9
    rcx = v6089;

    // 0x181250540: shr rcx, 0x3c
    rcx = t69;

    // 0x181250544: mov rdx, r9
    rdx = v6089;

    // 0x181250547: shr rdx, 0x20
    rdx = t70;

    // 0x18125054b: shr rdx, cl
    rdx = t71;

    // 0x181250558: add rdi, r8
    rdi = t72;

    // 0x18125055b: xor rdx, r9
    rdx = t73;

    // 0x18125055e: imul rdx, rsi
    rdx = t74;

    // 0x181250562: xor rdx, rax
    rdx = t75;

    // 0x18125056f: mov r8, r11
    r8 = v6080;

    // 0x181250572: xor r8, rsi
    r8 = t76;

    // 0x181250575: imul r8, rsi
    r8 = t77;

    // 0x181250579: mov rcx, r8
    rcx = v6157;

    // 0x18125057c: shr rcx, 0x3c
    rcx = t78;

    // 0x181250580: mov r9, r8
    r9 = v6157;

    // 0x181250583: shr r9, 0x20
    r9 = t79;

    // 0x181250587: shr r9, cl
    r9 = t80;

    // 0x181250594: xor rcx, rdx
    rcx = t81;

    // 0x181250597: xor r9, r8
    r9 = t82;

    // 0x18125059a: imul r9, rsi
    r9 = t83;

    // 0x18125059e: xor r9, rax
    r9 = t84;

    // 0x1812505ab: xor rsi, r9
    rsi = t85;

    // 0x1812505ae: mov r15, qword ptr [rbp - 0x58]
    r15 = v2834;

    // 0x1812505b2: imul r10, r15
    r10 = v5997;

    // 0x1812505bc: or rsi, rcx
    rsi = t86;

    // 0x1812505bf: sete dl
    rdx = t87;

    // 0x1812505cc: mov r8, r11
    r8 = v6080;

    // 0x1812505cf: xor r8, rsi
    r8 = t88;

    // 0x1812505d2: imul r8, rsi
    r8 = t89;

    // 0x1812505d6: mov rcx, r8
    rcx = v6266;

    // 0x1812505d9: shr rcx, 0x3c
    rcx = t90;

    // 0x1812505dd: mov r9, r8
    r9 = v6266;

    // 0x1812505e0: shr r9, 0x20
    r9 = t91;

    // 0x1812505e4: shr r9, cl
    r9 = t92;

    // 0x1812505e7: xor r9, r8
    r9 = t93;

    // 0x1812505ea: imul r9, rsi
    r9 = t94;

    // 0x1812505ee: xor r9, rax
    r9 = t95;

    // 0x181250600: sete al
    rax = t96;

    // 0x181250603: and eax, edx
    rax = t97;

    // 0x181250605: imul rax, rdi
    rax = t98;

    // 0x181250613: mov r10, qword ptr [rbp - 0xb0]
    r10 = v2813;

    // 0x18125061a: mov rsi, r10
    rsi = v6346;

    // 0x18125061d: xor rsi, rdx
    rsi = v6344;

    // 0x181250624: mov rcx, rsi
    rcx = v6357;

    // 0x18125062b: mov rdi, rsi
    rdi = v6357;

    // 0x18125064d: mov rsi, qword ptr [rbp - 0x90]
    rsi = v2815;

    // 0x18125066b: sub rcx, rax
    rcx = t99;

    // 0x18125066e: imul rcx, rdx
    rcx = v6452;

    // 0x181250672: add rcx, rax
    rcx = t100;

    // 0x181250675: mov rdx, rdi
    rdx = v6397;

    // 0x181250678: sub rdx, rcx
    rdx = t101;

    // 0x181250685: add rax, rdx
    rax = t102;

    // 0x18125069a: setb r11b
    r11 = t103;

    // 0x1812506a2: add rax, rcx
    rax = v6464;

    // 0x1812506a5: mov bl, byte ptr [rbp - 0x20]
    rbx = t104;

    // 0x1812506a8: or bl, byte ptr [rbp - 0x28]
    rbx = t104;

    // 0x1812506ab: or bl, byte ptr [rbp - 0x70]
    rbx = t104;

    // 0x1812506b0: mov r14, rsi
    r14 = v6417;

    // 0x1812506b8: and bl, dl
    rbx = t104;

    // 0x1812506c6: mov rsi, qword ptr [rbp - 0x40]
    rsi = v3934;

    // 0x1812506e2: sub rdi, rax
    rdi = t105;

    // 0x1812506ec: imul rdi, rcx
    rdi = v6605;

    // 0x1812506f0: lea rcx, [rax + rdi]
    rcx = t106;

    // 0x1812506fe: sub rdx, rcx
    rdx = t107;

    // 0x181250701: imul rdx, rsi
    rdx = v6634;

    // 0x181250705: add rcx, rdx
    rcx = t108;

    // 0x181250712: sub rsi, rcx
    rsi = t109;

    // 0x18125071e: mov r12, r15
    r12 = v6222;

    // 0x181250731: mov r9, r10
    r9 = v6346;

    // 0x181250734: mov r15, r10
    r15 = v6346;

    // 0x181250737: xor r9, r8
    r9 = v6684;

    // 0x18125073e: mov rcx, r9
    rcx = v6697;

    // 0x181250745: mov r10, r9
    r10 = v6697;

    // 0x18125074f: mov r13, qword ptr [rbp - 0x18]
    r13 = v4242;

    // 0x181250771: imul rsi, rcx
    rsi = v6656;

    // 0x181250775: mov r9, rcx
    r9 = v6773;

    // 0x18125077c: mov rcx, r10
    rcx = v6746;

    // 0x18125077f: sub rcx, rax
    rcx = t110;

    // 0x181250782: sub rcx, rdi
    rcx = t111;

    // 0x181250785: sub rcx, rdx
    rcx = t112;

    // 0x181250788: sub rcx, rsi
    rcx = t113;

    // 0x181250795: add r8, rcx
    r8 = t114;

    // 0x181250798: add rax, qword ptr [rbp - 0xd0]
    rax = t115;

    // 0x18125079f: add rax, rdi
    rax = t116;

    // 0x1812507a2: add rax, rdx
    rax = t117;

    // 0x1812507a5: add rax, rsi
    rax = t118;

    // 0x1812507b2: add rcx, rax
    rcx = t119;

    // 0x1812507bd: add rcx, r8
    rcx = v6870;

    // 0x1812507c4: mov rax, qword ptr [rbp - 0x100]
    rax = v4581;

    // 0x1812507cb: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v5104;

    // 0x1812507d2: sub rcx, rax
    rcx = t120;

    // 0x1812507d5: imul rcx, r9
    rcx = v6916;

    // 0x1812507d9: add rcx, rax
    rcx = t121;

    // 0x1812507e6: sub rax, rcx
    rax = t122;

    // 0x1812507ed: add rax, rcx
    rax = v6928;

    // 0x1812507f4: mov rax, qword ptr [rbp - 0x108]
    rax = v4607;

    // 0x1812507fb: mov r9, qword ptr [rbp - 0xe8]
    r9 = v5554;

    // 0x181250802: sub rax, r9
    rax = t123;

    // 0x181250814: mov r13, qword ptr [rbp - 0x40]
    r13 = v6585;

    // 0x181250818: or rdx, r13
    rdx = v6999;

    // 0x18125081b: imul rdx, rax
    rdx = v6973;

    // 0x18125081f: mov rsi, r15
    rsi = v6688;

    // 0x181250824: mov rax, qword ptr [rbp - 0xb8]
    rax = v4646;

    // 0x18125082b: or ecx, eax
    rcx = t124;

    // 0x18125082d: lea esi, [r15 + rax]
    rsi = t125;

    // 0x181250831: mov r10, rax
    r10 = v7016;

    // 0x181250834: mov r8d, esi
    r8 = t125;

    // 0x181250839: add rdx, r9
    rdx = t126;

    // 0x181250841: and r8d, eax
    r8 = t127;

    // 0x18125084c: mov rdi, r10
    rdi = v7029;

    // 0x18125084f: mov r14, r10
    r14 = v7029;

    // 0x181250852: shr rdi, 0x18
    rdi = t128;

    // 0x181250856: mov r12, qword ptr [rbp - 0x110]
    r12 = v4841;

    // 0x18125085d: lea ecx, [r12 + rdi]
    rcx = t129;

    // 0x181250861: or r12d, edi
    r12 = t130;

    // 0x18125086d: seta bl
    rbx = t131;

    // 0x181250876: seta r10b
    r10 = t132;

    // 0x181250881: mov rax, qword ptr [rbp - 0xf0]
    rax = v5472;

    // 0x18125088c: add ecx, ebx
    rcx = t133;

    // 0x18125088e: mov r9d, ecx
    r9 = t133;

    // 0x181250891: and r9d, r11d
    r9 = t134;

    // 0x181250894: sub ecx, r12d
    rcx = t135;

    // 0x181250897: sub ecx, r10d
    rcx = t136;

    // 0x18125089a: mov r8d, ecx
    r8 = t136;

    // 0x18125089d: and r8d, r11d
    r8 = t137;

    // 0x1812508a0: shl rcx, 0x18
    rcx = t138;

    // 0x1812508a4: or rcx, rsi
    rcx = v7188;

    // 0x1812508a7: mov rsi, r14
    rsi = v7070;

    // 0x1812508aa: shr rsi, 0x30
    rsi = t139;

    // 0x1812508ae: mov r15, qword ptr [rbp - 0x118]
    r15 = v4920;

    // 0x1812508b8: or r14d, esi
    r14 = t140;

    // 0x1812508c4: seta al
    rax = t141;

    // 0x1812508c7: add edi, ebx
    rdi = t142;

    // 0x1812508d2: sete r11b
    r11 = t143;

    // 0x1812508d6: and r11d, ebx
    r11 = t144;

    // 0x1812508d9: or r11d, eax
    r11 = t145;

    // 0x1812508e1: seta al
    rax = t146;

    // 0x1812508e4: add r12d, r10d
    r12 = t147;

    // 0x1812508e7: neg r12d
    r12 = t148;

    // 0x1812508f3: sete dil
    rdi = t149;

    // 0x1812508f7: and edi, r10d
    rdi = t150;

    // 0x1812508fa: or edi, eax
    rdi = t151;

    // 0x1812508fc: add edi, r14d
    rdi = t152;

    // 0x1812508ff: add esi, r15d
    rsi = t153;

    // 0x181250902: add esi, r11d
    rsi = t154;

    // 0x181250905: sub esi, edi
    rsi = t155;

    // 0x181250911: and rcx, rax
    rcx = t156;

    // 0x181250914: shl rsi, 0x30
    rsi = t157;

    // 0x181250918: or rcx, rsi
    rcx = t158;

    // 0x181250925: imul r12, rcx
    r12 = t159;

    // 0x181250929: sub rcx, rdx
    rcx = t160;

    // 0x18125092c: mov rbx, qword ptr [rbp - 0x20]
    rbx = v6773;

    // 0x181250930: imul rcx, rbx
    rcx = v7413;

    // 0x181250934: sub r12, rdx
    r12 = t161;

    // 0x181250937: add rdx, rcx
    rdx = t162;

    // 0x18125093a: sub r12, rcx
    r12 = t163;

    // 0x18125093d: mov rdi, qword ptr [rbp - 0x18]
    rdi = v6728;

    // 0x181250945: add r12, rdx
    r12 = v7435;

    // 0x181250948: mov rax, r13
    rax = v6999;

    // 0x18125094b: mov rsi, qword ptr [rbp - 0x138]
    rsi = v4620;

    // 0x181250952: imul rax, rsi
    rax = v7467;

    // 0x181250960: imul r13, rax
    r13 = t164;

    // 0x18125096e: imul rcx, rax
    rcx = t165;

    // 0x181250972: mov rax, qword ptr [rbp - 0x10]
    rax = v4700;

    // 0x181250976: mov r14, qword ptr [rbp - 0x130]
    r14 = v4674;

    // 0x18125097d: and rax, r14
    rax = t166;

    // 0x181250980: sub rcx, rsi
    rcx = t167;

    // 0x18125098d: imul rdx, rax
    rdx = t168;

    // 0x181250991: add rax, rcx
    rax = t169;

    // 0x181250994: add rdx, rcx
    rdx = t170;

    // 0x181250997: add r13, rsi
    r13 = t171;

    // 0x18125099a: imul rax, rbx
    rax = v7510;

    // 0x18125099e: sub rdx, rax
    rdx = t172;

    // 0x1812509a1: add r13, rax
    r13 = t173;

    // 0x1812509a8: add r13, rdx
    r13 = v7546;

    // 0x1812509b5: mov rcx, qword ptr [rbp - 0x80]
    rcx = v4633;

    // 0x1812509c1: add rdx, rcx
    rdx = v7568;

    // 0x1812509d2: mov rdx, qword ptr [rbp - 0x90]
    rdx = v2815;

    // 0x1812509f3: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v4646;

    // 0x1812509fa: imul rax, rcx
    rax = t174;

    // 0x1812509fe: mov r8, qword ptr [rbp - 0xc0]
    r8 = v4752;

    // 0x181250a05: sub rcx, r8
    rcx = t175;

    // 0x181250a08: mov rsi, qword ptr [rbp - 0x48]
    rsi = v4331;

    // 0x181250a0c: or rsi, qword ptr [rbp - 0x68]
    rsi = v6426;

    // 0x181250a10: imul rsi, rcx
    rsi = v7628;

    // 0x181250a14: lea r9, [r8 + rsi]
    r9 = t176;

    // 0x181250a18: mov r8, qword ptr [rbp - 0xc8]
    r8 = v4594;

    // 0x181250a1f: mov r10, r8
    r10 = v7651;

    // 0x181250a22: sub r10, r9
    r10 = t177;

    // 0x181250a25: add rdi, r10
    rdi = t178;

    // 0x181250a28: mov r15, qword ptr [rbp - 0x28]
    r15 = v6613;

    // 0x181250a2c: imul rdi, r15
    rdi = v7663;

    // 0x181250a3e: sub r10, r9
    r10 = t179;

    // 0x181250a41: sub r10, rdi
    r10 = t180;

    // 0x181250a4e: add r11, r10
    r11 = t181;

    // 0x181250a51: add rsi, rdi
    rsi = t182;

    // 0x181250a54: sub rcx, rsi
    rcx = t183;

    // 0x181250a57: sub rax, r9
    rax = t184;

    // 0x181250a5a: sub rax, rdi
    rax = t185;

    // 0x181250a5d: add rdi, r9
    rdi = t186;

    // 0x181250a60: mov r8, qword ptr [rbp - 0x40]
    r8 = v6585;

    // 0x181250a64: imul r11, r8
    r11 = v7701;

    // 0x181250a68: sub rcx, r11
    rcx = t187;

    // 0x181250a6b: sub rax, r11
    rax = t188;

    // 0x181250a6e: add rdi, r11
    rdi = t189;

    // 0x181250a71: mov r10, rbx
    r10 = v7421;

    // 0x181250a74: imul rcx, rbx
    rcx = v7755;

    // 0x181250a78: sub rax, rcx
    rax = t190;

    // 0x181250a7b: add rdi, rcx
    rdi = t191;

    // 0x181250a7e: mov r9, rdx
    r9 = v7599;

    // 0x181250a8a: mov rdx, r14
    rdx = v7487;

    // 0x181250a8d: shr rdx, cl
    rdx = t192;

    // 0x181250a90: mov rbx, qword ptr [rbp - 0x18]
    rbx = v6728;

    // 0x181250a98: add rdi, rax
    rdi = v7793;

    // 0x181250aa5: mov rax, rdx
    rax = v7822;

    // 0x181250aa8: imul rsi, rdx
    rsi = t193;

    // 0x181250aac: mov rcx, qword ptr [rbp - 0x150]
    rcx = v4661;

    // 0x181250ab3: sub rax, rcx
    rax = t194;

    // 0x181250ab6: imul rax, r10
    rax = v7853;

    // 0x181250aba: sub rsi, rcx
    rsi = t195;

    // 0x181250abd: add rcx, rax
    rcx = t196;

    // 0x181250ac0: sub rsi, rax
    rsi = t197;

    // 0x181250ac7: add rsi, rcx
    rsi = v7873;

    // 0x181250aca: mov rax, r9
    rax = v7801;

    // 0x181250ad4: mov r9, qword ptr [rbp - 0x158]
    r9 = v4687;

    // 0x181250adb: mov rcx, r9
    rcx = v7920;

    // 0x181250ade: and rcx, 0xffffffffffffff00
    rcx = t198;

    // 0x181250ae5: or rcx, rax
    rcx = t199;

    // 0x181250af2: imul rdx, rcx
    rdx = t200;

    // 0x181250af6: sub rcx, r9
    rcx = t201;

    // 0x181250af9: imul rcx, r15
    rcx = v7944;

    // 0x181250afd: sub rdx, r9
    rdx = t202;

    // 0x181250b00: sub rdx, rcx
    rdx = t203;

    // 0x181250b03: imul rdx, r8
    rdx = v7964;

    // 0x181250b07: add rdx, rcx
    rdx = t204;

    // 0x181250b0a: add r9, rdx
    r9 = t205;

    // 0x181250b0d: mov rcx, rbx
    rcx = v7829;

    // 0x181250b10: mov rax, r10
    rax = v7779;

    // 0x181250b13: or rcx, r10
    rcx = v7779;

    // 0x181250b16: neg rdx
    rdx = t206;

    // 0x181250b19: imul rdx, rcx
    rdx = v8003;

    // 0x181250b1d: add rdx, r9
    rdx = t207;

    // 0x181250b33: mov r8, qword ptr [rbp - 0x10]
    r8 = v4700;

    // 0x181250b37: imul r9, r8
    r9 = t208;

    // 0x181250b3e: mov r14, qword ptr [rbp - 0x1d8]
    r14 = v3580;

    // 0x181250b50: mov r14, qword ptr [rbp - 0x1e8]
    r14 = v3421;

    // 0x181250b5d: or r14, rcx
    r14 = v8069;

    // 0x181250b60: mov rax, qword ptr [rbp - 0x1c8]
    rax = v3827;

    // 0x181250b67: or rax, qword ptr [rbp - 0x1d0]
    rax = v3738;

    // 0x181250b77: or rax, qword ptr [rbp - 0x1c0]
    rax = v3916;

    // 0x181250b85: mov r15, qword ptr [rbp - 0x30]
    r15 = v5521;

    // 0x181250b89: mov r11, qword ptr [rbp - 0x148]
    r11 = v5487;

    // 0x181250b94: mov r11, qword ptr [rbp - 0x140]
    r11 = v5539;

    // 0x181250b9b: mov rbx, qword ptr [rbp - 0x120]
    rbx = v5977;

    // 0x181250bb0: or rcx, r14
    rcx = v8071;

    // 0x181250bb3: imul rcx, r8
    rcx = v8036;

    // 0x181250bc1: imul r10, rcx
    r10 = t209;

    // 0x181250bc5: add r10, r9
    r10 = t210;

    // 0x181250bd2: imul r9, r8
    r9 = t211;

    // 0x181250be0: imul rcx, r8
    rcx = t212;

    // 0x181250be4: add rcx, r9
    rcx = t213;

    // 0x181250bec: add rcx, r10
    rcx = v8170;

    // 0x181250c04: mov r15, qword ptr [rbp - 0x160]
    r15 = v4726;

    // 0x181250c0e: or r11, r8
    r11 = v8210;

    // 0x181250c14: mov r10, qword ptr [rbp - 0x168]
    r10 = v4713;

    // 0x181250c1b: mov r9, r10
    r9 = v8249;

    // 0x181250c21: mov r14, qword ptr [rbp - 0x38]
    r14 = v6224;

    // 0x181250c29: mov r8, qword ptr [rbp - 0x170]
    r8 = v4377;

    // 0x181250c37: or r8, qword ptr [rbp - 0x178]
    r8 = v8276;

    // 0x181250c3e: mov r14, qword ptr [rbp - 0x1f0]
    r14 = v3238;

    // 0x181250c4c: mov rax, qword ptr [rbp - 0x78]
    rax = v2673;

    // 0x181250c50: mov r14, qword ptr [rbp - 0x60]
    r14 = v6893;

    // 0x181250c57: mov rbx, qword ptr [rbp - 0x58]
    rbx = v6950;

    // 0x181250c6a: mov rbx, qword ptr [rbp - 0x80]
    rbx = v7578;

    // 0x181250c8a: mov r12, rax
    r12 = v8299;

    // 0x181250c96: mov rax, qword ptr [rbp - 0x1a0]
    rax = v4446;

    // 0x181250c9f: or rax, r8
    rax = v8283;

    // 0x181250ca9: imul r9, rax
    r9 = v8253;

    // 0x181250cad: mul r15
    rax = v8241;

    // 0x181250cb0: add rdx, r9
    rdx = v8431;

    // 0x181250cdb: mov rcx, qword ptr [rbp - 0x30]
    rcx = v5521;

    // 0x181250ce3: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v2813;

    // 0x181250cea: sub rcx, rdx
    rcx = v8499;

    // 0x181250ced: mov r9, qword ptr [rbp - 0x20]
    r9 = v6773;

    // 0x181250cf5: sub rax, rdx
    rax = v8501;

    // 0x181250cf8: add rdx, rcx
    rdx = v8517;

    // 0x181250cfb: sub rax, rcx
    rax = v8521;

    // 0x181250cfe: mov r11, qword ptr [rbp - 0x18]
    r11 = v6728;

    // 0x181250d06: add rax, rdx
    rax = v8529;

    // 0x181250d11: mov rcx, qword ptr [rbp - 0x1b8]
    rcx = v4545;

    // 0x181250d18: mov rsi, qword ptr [rbp - 0x198]
    rsi = v4767;

    // 0x181250d23: mov rax, qword ptr [rbp - 0x188]
    rax = v4522;

    // 0x181250d2d: add rdx, rcx
    rdx = v8574;

    // 0x181250d30: add rdx, qword ptr [rbp - 0x1a8]
    rdx = v4795;

    // 0x181250d51: mov rcx, qword ptr [rbp - 0x1b0]
    rcx = v4739;

    // 0x181250d60: add rax, rcx
    rax = v8625;

    // 0x181250d6d: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v4566;

    // 0x181250d74: mov rcx, rsi
    rcx = v8656;

    // 0x181250d77: sub rcx, rax
    rcx = v8658;

    // 0x181250d8b: mov rdi, qword ptr [rbp - 0x40]
    rdi = v6585;

    // 0x181250d8f: imul rdx, rdi
    rdx = v8670;

    // 0x181250d93: add rax, rdx
    rax = v8688;

    // 0x181250daa: add rdx, rax
    rdx = v8692;

    // 0x181250dc7: mov rax, qword ptr [rbp - 0x10]
    rax = v8210;

    // 0x181250de4: mov rdx, rsi
    rdx = v8656;

    // 0x181250de7: mov r10, qword ptr [rbp - 0xc8]
    r10 = v4594;

    // 0x181250dfe: mov rdx, qword ptr [rbp - 0x48]
    rdx = v4331;

    // 0x181250e06: add rcx, rax
    rcx = v8807;

    // 0x181250e1b: mov rcx, qword ptr [rbp - 0x68]
    rcx = v6426;

    // 0x181250e1f: imul rax, rcx
    rax = v8840;

    // 0x181250e34: imul r8, rcx
    r8 = v8850;

    // 0x181250e49: sub r8, rcx
    r8 = v8858;

    // 0x181250e59: imul rdx, qword ptr [rbp - 0x28]
    rdx = v8886;

    // 0x181250e6e: imul rsi, rdi
    rsi = v8908;

    // 0x181250e82: imul rdi, r9
    rdi = v8930;

    // 0x181250e89: mov r9, r8
    r9 = v8942;

    // 0x181250ea0: add rax, rcx
    rax = v8966;

    // 0x181250eac: add rax, r8
    rax = v8998;

    // 0x181250ebc: add rcx, r14
    rcx = t214;

    // 0x181250ec6: pop rbp
    rbp = v2057;

    // 0x1803fec10: mov rsp, r12
    rsp = v8395;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v8314;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v7457;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v7558;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = v8349;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v7835;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v7893;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v8015;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v8202;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v8551;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v8635;

    // 0x18006df63: mov rdi, r9
    rdi = v9086;

    // 0x18006df66: mov rsi, r8
    rsi = v9064;

    // 0x18006df69: mov rax, rcx
    rax = v9072;

    // 0x18006df6c: mov rbx, qword ptr [rsp + 0x80]
    rbx = v8129;

    // 0x18006df74: mov r15, qword ptr [rsp + 0x88]
    r15 = v8112;

    // 0x18006df86: mov r9, rbx
    r9 = v9222;

    // 0x18006df89: imul r9, r8
    r9 = t215;

    // 0x18006df8d: mov r12, r9
    r12 = v9230;

    // 0x18006df90: shr r12, 0x20
    r12 = t216;

    // 0x18006df94: mov rcx, r9
    rcx = v9230;

    // 0x18006df97: shr rcx, 0x3c
    rcx = t217;

    // 0x18006df9b: shr r12, cl
    r12 = t218;

    // 0x18006df9e: xor r12, r9
    r12 = t219;

    // 0x18006dfa1: imul r12, r8
    r12 = t220;

    // 0x18006dfa5: xor r12, rbx
    r12 = t221;

    // 0x18006dfa8: shl rdi, 0x2e
    rdi = t222;

    // 0x18006dfac: or rdi, rdx
    rdi = t223;

    // 0x18006dfb3: or r15, rax
    r15 = v9220;

    // 0x18006dfbd: mov r8, rdx
    r8 = v9307;

    // 0x18006dfc0: sub r8, rax
    r8 = v9309;

    // 0x18006dfcd: imul r9, r12
    r9 = t224;

    // 0x18006dfdb: xor rcx, r9
    rcx = t225;

    // 0x18006dfea: shl rsi, cl
    rsi = t226;

    // 0x18006dff7: imul rax, r12
    rax = t227;

    // 0x18006e005: xor rcx, rbx
    rcx = t228;

    // 0x18006e008: xor rcx, rax
    rcx = t229;

    // 0x18006e015: imul rax, r12
    rax = t230;

    // 0x18006e020: sub r8, rax
    r8 = t231;

    // 0x18006e023: mov rdx, rsi
    rdx = v9350;

    // 0x18006e026: call r8
    rsp = 0x7fff001fef98;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t232;
    *(uint8_t*)0x7fff001fee4e = t233;
    *(uint8_t*)0x7fff001fee4d = t234;
    *(uint8_t*)0x7fff001fee4c = t235;
    *(uint8_t*)0x7fff001fee4b = t236;
    *(uint8_t*)0x7fff001fee4a = t237;
    *(uint8_t*)0x7fff001fee49 = t238;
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
    *(uint8_t*)0x7fff001fee7f = t239;
    *(uint8_t*)0x7fff001fee7e = t240;
    *(uint8_t*)0x7fff001fee7d = t241;
    *(uint8_t*)0x7fff001fee7c = t242;
    *(uint8_t*)0x7fff001fee7b = t243;
    *(uint8_t*)0x7fff001fee7a = t244;
    *(uint8_t*)0x7fff001fee79 = t245;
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
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t246;
    *(uint8_t*)0x7fff001fee26 = t247;
    *(uint8_t*)0x7fff001fee25 = t248;
    *(uint8_t*)0x7fff001fee24 = t249;
    *(uint8_t*)0x7fff001fee23 = t250;
    *(uint8_t*)0x7fff001fee22 = t251;
    *(uint8_t*)0x7fff001fee21 = t252;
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
    *(uint8_t*)0x7fff001feebf = t253;
    *(uint8_t*)0x7fff001feebe = t254;
    *(uint8_t*)0x7fff001feebd = t255;
    *(uint8_t*)0x7fff001feebc = t256;
    *(uint8_t*)0x7fff001feebb = t257;
    *(uint8_t*)0x7fff001feeba = t258;
    *(uint8_t*)0x7fff001feeb9 = t259;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t260;
    *(uint8_t*)0x7fff001feec6 = t261;
    *(uint8_t*)0x7fff001feec5 = t262;
    *(uint8_t*)0x7fff001feec4 = t263;
    *(uint8_t*)0x7fff001feec3 = t264;
    *(uint8_t*)0x7fff001feec2 = t265;
    *(uint8_t*)0x7fff001feec1 = t266;
    *(uint64_t*)0x7fff001feec0 = v2049;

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
    *(uint8_t*)0x7fff001feee7 = t267;
    *(uint8_t*)0x7fff001feee6 = t268;
    *(uint8_t*)0x7fff001feee5 = t269;
    *(uint8_t*)0x7fff001feee4 = t270;
    *(uint8_t*)0x7fff001feee3 = t271;
    *(uint8_t*)0x7fff001feee2 = t272;
    *(uint8_t*)0x7fff001feee1 = t273;
    *(uint64_t*)0x7fff001feee0 = v2055;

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
    *(uint8_t*)0x7fff001feeff = t274;
    *(uint8_t*)0x7fff001feefe = t275;
    *(uint8_t*)0x7fff001feefd = t276;
    *(uint8_t*)0x7fff001feefc = t277;
    *(uint8_t*)0x7fff001feefb = t278;
    *(uint8_t*)0x7fff001feefa = t279;
    *(uint8_t*)0x7fff001feef9 = t280;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t281;
    *(uint8_t*)0x7fff001fef0e = t282;
    *(uint8_t*)0x7fff001fef0d = t283;
    *(uint8_t*)0x7fff001fef0c = t284;
    *(uint8_t*)0x7fff001fef0b = t285;
    *(uint8_t*)0x7fff001fef0a = t286;
    *(uint8_t*)0x7fff001fef09 = t287;
    *(uint64_t*)0x7fff001fef08 = v2051;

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
    *(uint8_t*)0x7fff001fef37 = t288;
    *(uint8_t*)0x7fff001fef36 = t289;
    *(uint8_t*)0x7fff001fef35 = t290;
    *(uint8_t*)0x7fff001fef34 = t291;
    *(uint8_t*)0x7fff001fef33 = t292;
    *(uint8_t*)0x7fff001fef32 = t293;
    *(uint8_t*)0x7fff001fef31 = t294;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = 0x600000000400;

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
    *(uint8_t*)0x7fff001fef67 = t295;
    *(uint8_t*)0x7fff001fef66 = t296;
    *(uint8_t*)0x7fff001fef65 = t297;
    *(uint8_t*)0x7fff001fef64 = t298;
    *(uint8_t*)0x7fff001fef63 = t299;
    *(uint8_t*)0x7fff001fef62 = t300;
    *(uint8_t*)0x7fff001fef61 = t301;
    *(uint64_t*)0x7fff001fef60 = v2058;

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
    *(uint8_t*)0x7fff001fef7f = t302;
    *(uint8_t*)0x7fff001fef7e = t303;
    *(uint8_t*)0x7fff001fef7d = t304;
    *(uint8_t*)0x7fff001fef7c = t305;
    *(uint8_t*)0x7fff001fef7b = t306;
    *(uint8_t*)0x7fff001fef7a = t307;
    *(uint8_t*)0x7fff001fef79 = t308;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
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
    *(uint8_t*)0x7fff001fefa8 = 0x0;
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t309;
    *(uint8_t*)0x7fff001fefbe = t310;
    *(uint8_t*)0x7fff001fefbd = t311;
    *(uint8_t*)0x7fff001fefbc = t312;
    *(uint8_t*)0x7fff001fefbb = t313;
    *(uint8_t*)0x7fff001fefba = t314;
    *(uint8_t*)0x7fff001fefb9 = t315;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803ad855: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x181525dfa: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x181525e05: movups xmmword ptr [r12 + 0x198], xmm0
    *(uint128_t*)0x7fff001fefd8 = 0x446e32834b686ebc88773ea783a0b123;

    // 0x181525e1b: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v2752;

    // 0x18124fa8d: push rbp
    *(uint8_t*)0x7fff001fee37 = t309;
    *(uint8_t*)0x7fff001fee36 = t310;
    *(uint8_t*)0x7fff001fee35 = t311;
    *(uint8_t*)0x7fff001fee34 = t312;
    *(uint8_t*)0x7fff001fee33 = t313;
    *(uint8_t*)0x7fff001fee32 = t314;
    *(uint8_t*)0x7fff001fee31 = t315;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x18124fab4: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x5e5205cc9f9e5af2;

    // 0x18124faba: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v2834;

    // 0x18124facf: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v2859;

    // 0x18124fae4: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xb9b73ed444e53137;

    // 0x18124fae7: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x18124faf7: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xb9b73ed444e53138;

    // 0x18124fafd: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = 0xe2;
    *(uint8_t*)0x7fff001feda6 = 0xdc;
    *(uint8_t*)0x7fff001feda5 = 0x16;
    *(uint8_t*)0x7fff001feda4 = 0xb8;
    *(uint8_t*)0x7fff001feda3 = 0x6e;
    *(uint8_t*)0x7fff001feda2 = 0xed;
    *(uint8_t*)0x7fff001feda1 = 0xa3;
    *(uint64_t*)0x7fff001feda0 = v2815;

    // 0x18124fb0a: mov dword ptr [rbp - 0x68], ecx
    *(uint32_t*)0x7fff001fedc8 = 0x1;

    // 0x18124fba7: mov qword ptr [rbp - 0x88], r10
    *(uint64_t*)0x7fff001feda8 = v3051;

    // 0x18124fbbe: mov qword ptr [rbp - 0x1f8], rax
    *(uint8_t*)0x7fff001fec3f = 0xdd;
    *(uint8_t*)0x7fff001fec3e = 0x95;
    *(uint8_t*)0x7fff001fec3d = 0xbe;
    *(uint8_t*)0x7fff001fec3c = 0xdd;
    *(uint8_t*)0x7fff001fec3b = 0xef;
    *(uint8_t*)0x7fff001fec3a = 0xf5;
    *(uint8_t*)0x7fff001fec39 = 0xb7;
    *(uint64_t*)0x7fff001fec38 = v3140;

    // 0x18124fc0c: mov qword ptr [rbp - 0x1f0], rdx
    *(uint8_t*)0x7fff001fec47 = 0x52;
    *(uint8_t*)0x7fff001fec46 = 0xfa;
    *(uint8_t*)0x7fff001fec45 = 0xc8;
    *(uint8_t*)0x7fff001fec44 = 0x6b;
    *(uint8_t*)0x7fff001fec43 = 0x18;
    *(uint8_t*)0x7fff001fec42 = 0x7d;
    *(uint8_t*)0x7fff001fec41 = 0xb6;
    *(uint64_t*)0x7fff001fec40 = v3238;

    // 0x18124fc16: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v3256;

    // 0x18124fc26: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x932a4186c8dc3506;

    // 0x18124fc2c: mov dword ptr [rbp - 0x60], eax
    *(uint32_t*)0x7fff001fedd0 = 0x1;

    // 0x18124fc96: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x518bae4e4ef1409d;

    // 0x18124fc9d: mov qword ptr [rbp - 0x1e8], rsi
    *(uint8_t*)0x7fff001fec4f = 0x0;
    *(uint8_t*)0x7fff001fec4e = 0x0;
    *(uint8_t*)0x7fff001fec4d = 0x0;
    *(uint8_t*)0x7fff001fec4c = 0x0;
    *(uint8_t*)0x7fff001fec4b = 0x0;
    *(uint8_t*)0x7fff001fec4a = 0x0;
    *(uint8_t*)0x7fff001fec49 = 0x0;
    *(uint64_t*)0x7fff001fec48 = v3421;

    // 0x18124fce4: mov qword ptr [rbp - 0x1e0], rcx
    *(uint8_t*)0x7fff001fec57 = 0xc4;
    *(uint8_t*)0x7fff001fec56 = 0x46;
    *(uint8_t*)0x7fff001fec55 = 0x8e;
    *(uint8_t*)0x7fff001fec54 = 0x12;
    *(uint8_t*)0x7fff001fec53 = 0xae;
    *(uint8_t*)0x7fff001fec52 = 0xc6;
    *(uint8_t*)0x7fff001fec51 = 0xc8;
    *(uint64_t*)0x7fff001fec50 = v3498;

    // 0x18124fd2b: mov qword ptr [rbp - 0x1d8], rcx
    *(uint8_t*)0x7fff001fec5f = 0x22;
    *(uint8_t*)0x7fff001fec5e = 0xc3;
    *(uint8_t*)0x7fff001fec5d = 0xe1;
    *(uint8_t*)0x7fff001fec5c = 0xd6;
    *(uint8_t*)0x7fff001fec5b = 0xcc;
    *(uint8_t*)0x7fff001fec5a = 0x95;
    *(uint8_t*)0x7fff001fec59 = 0xa0;
    *(uint64_t*)0x7fff001fec58 = v3580;

    // 0x18124fd98: mov dword ptr [rbp - 0x4c], r13d
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint32_t*)0x7fff001fede4 = 0x0;

    // 0x18124fdaf: mov qword ptr [rbp - 0x1d0], rcx
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x0;
    *(uint8_t*)0x7fff001fec64 = 0x0;
    *(uint8_t*)0x7fff001fec63 = 0x0;
    *(uint8_t*)0x7fff001fec62 = 0x0;
    *(uint8_t*)0x7fff001fec61 = 0x0;
    *(uint64_t*)0x7fff001fec60 = v3738;

    // 0x18124fdbd: mov dword ptr [rbp - 0x98], r9d
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint8_t*)0x7fff001fed98 = 0x1;
    *(uint32_t*)0x7fff001fed98 = 0x1;

    // 0x18124fe00: mov qword ptr [rbp - 0x1c8], rcx
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint64_t*)0x7fff001fec68 = v3827;

    // 0x18124fe0b: mov byte ptr [rbp - 3], r11b
    *(uint8_t*)0x7fff001fee2d = 0x1;

    // 0x18124fe4b: mov qword ptr [rbp - 0x1c0], rcx
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint64_t*)0x7fff001fec70 = v3916;

    // 0x18124fe56: mov qword ptr [rbp - 0x40], r8
    *(uint64_t*)0x7fff001fedf0 = v3934;

    // 0x18124febf: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x28008c9e9b6817ea;

    // 0x18124fec6: mov byte ptr [rbp - 4], r9b
    *(uint8_t*)0x7fff001fee2c = 0x0;

    // 0x18124fef9: mov qword ptr [rbp - 0x128], r10
    *(uint8_t*)0x7fff001fed0f = 0x60;
    *(uint8_t*)0x7fff001fed0e = 0x7f;
    *(uint8_t*)0x7fff001fed0d = 0xbc;
    *(uint8_t*)0x7fff001fed0c = 0x7a;
    *(uint8_t*)0x7fff001fed0b = 0x20;
    *(uint8_t*)0x7fff001fed0a = 0xbc;
    *(uint8_t*)0x7fff001fed09 = 0x37;
    *(uint64_t*)0x7fff001fed08 = v4045;

    // 0x18124ff0c: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x8800c0756f96f3a1;

    // 0x18124ff12: mov dword ptr [rbp - 0x9c], ebx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint32_t*)0x7fff001fed94 = 0x0;

    // 0x18124ff53: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x633b7c4835d47277;

    // 0x18124ff5c: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v4242;

    // 0x18124ff83: mov qword ptr [rbp - 0x190], rcx
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v4309;

    // 0x18124ff95: mov qword ptr [rbp - 0x48], r13
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v4331;

    // 0x18124ffa8: mov qword ptr [rbp - 0x180], rax
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v4353;

    // 0x18124ffbc: mov qword ptr [rbp - 0x170], rax
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v4377;

    // 0x18124ffd3: mov qword ptr [rbp - 0x178], rax
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v4415;

    // 0x18124ffe6: mov qword ptr [rbp - 0x1a0], rax
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v4446;

    // 0x18125002a: mov qword ptr [rbp - 0x188], rax
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v4522;

    // 0x18125003e: mov qword ptr [rbp - 0x1b8], rax
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint64_t*)0x7fff001fec78 = v4545;

    // 0x181250052: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0xd;
    *(uint8_t*)0x7fff001fed66 = 0x74;
    *(uint8_t*)0x7fff001fed65 = 0xd7;
    *(uint8_t*)0x7fff001fed64 = 0xb8;
    *(uint8_t*)0x7fff001fed63 = 0xd3;
    *(uint8_t*)0x7fff001fed62 = 0xa0;
    *(uint8_t*)0x7fff001fed61 = 0xa9;
    *(uint64_t*)0x7fff001fed60 = v4566;

    // 0x181250063: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t316;
    *(uint8_t*)0x7fff001fed36 = t317;
    *(uint8_t*)0x7fff001fed35 = t318;
    *(uint8_t*)0x7fff001fed34 = t319;
    *(uint8_t*)0x7fff001fed33 = t320;
    *(uint8_t*)0x7fff001fed32 = t321;
    *(uint8_t*)0x7fff001fed31 = t322;
    *(uint64_t*)0x7fff001fed30 = v4581;

    // 0x18125006f: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x1;
    *(uint8_t*)0x7fff001fed6b = 0x7f;
    *(uint8_t*)0x7fff001fed6a = 0xff;
    *(uint8_t*)0x7fff001fed69 = 0xb6;
    *(uint64_t*)0x7fff001fed68 = v4594;

    // 0x18125007b: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t323;
    *(uint8_t*)0x7fff001fed2e = t324;
    *(uint8_t*)0x7fff001fed2d = t325;
    *(uint8_t*)0x7fff001fed2c = t326;
    *(uint8_t*)0x7fff001fed2b = t327;
    *(uint8_t*)0x7fff001fed2a = t328;
    *(uint8_t*)0x7fff001fed29 = t329;
    *(uint64_t*)0x7fff001fed28 = v4607;

    // 0x18125008a: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = t330;
    *(uint8_t*)0x7fff001fecfe = t331;
    *(uint8_t*)0x7fff001fecfd = t332;
    *(uint8_t*)0x7fff001fecfc = t333;
    *(uint8_t*)0x7fff001fecfb = t334;
    *(uint8_t*)0x7fff001fecfa = t335;
    *(uint8_t*)0x7fff001fecf9 = t336;
    *(uint64_t*)0x7fff001fecf8 = v4620;

    // 0x181250099: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v4633;

    // 0x1812500a5: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t337;
    *(uint8_t*)0x7fff001fed7e = t338;
    *(uint8_t*)0x7fff001fed7d = t339;
    *(uint8_t*)0x7fff001fed7c = t340;
    *(uint8_t*)0x7fff001fed7b = t341;
    *(uint8_t*)0x7fff001fed7a = t342;
    *(uint8_t*)0x7fff001fed79 = t343;
    *(uint64_t*)0x7fff001fed78 = v4646;

    // 0x1812500bc: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = t344;
    *(uint8_t*)0x7fff001fece6 = t345;
    *(uint8_t*)0x7fff001fece5 = t346;
    *(uint8_t*)0x7fff001fece4 = t347;
    *(uint8_t*)0x7fff001fece3 = t348;
    *(uint8_t*)0x7fff001fece2 = t349;
    *(uint8_t*)0x7fff001fece1 = t350;
    *(uint64_t*)0x7fff001fece0 = v4661;

    // 0x1812500cb: mov qword ptr [rbp - 0x130], r9
    *(uint8_t*)0x7fff001fed07 = t351;
    *(uint8_t*)0x7fff001fed06 = t352;
    *(uint8_t*)0x7fff001fed05 = t353;
    *(uint8_t*)0x7fff001fed04 = t354;
    *(uint8_t*)0x7fff001fed03 = t355;
    *(uint8_t*)0x7fff001fed02 = t356;
    *(uint8_t*)0x7fff001fed01 = t357;
    *(uint64_t*)0x7fff001fed00 = v4674;

    // 0x1812500da: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = t358;
    *(uint8_t*)0x7fff001fecde = t359;
    *(uint8_t*)0x7fff001fecdd = t360;
    *(uint8_t*)0x7fff001fecdc = t361;
    *(uint8_t*)0x7fff001fecdb = t362;
    *(uint8_t*)0x7fff001fecda = t363;
    *(uint8_t*)0x7fff001fecd9 = t364;
    *(uint64_t*)0x7fff001fecd8 = v4687;

    // 0x1812500e9: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t365;
    *(uint8_t*)0x7fff001fee26 = t366;
    *(uint8_t*)0x7fff001fee25 = t367;
    *(uint8_t*)0x7fff001fee24 = t368;
    *(uint8_t*)0x7fff001fee23 = t369;
    *(uint8_t*)0x7fff001fee22 = t370;
    *(uint8_t*)0x7fff001fee21 = t371;
    *(uint64_t*)0x7fff001fee20 = v4700;

    // 0x1812500f5: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v4713;

    // 0x181250104: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v4726;

    // 0x181250113: mov qword ptr [rbp - 0x1b0], rax
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v4739;

    // 0x181250122: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x88;
    *(uint8_t*)0x7fff001fed76 = 0x77;
    *(uint8_t*)0x7fff001fed75 = 0x3e;
    *(uint8_t*)0x7fff001fed74 = 0xa7;
    *(uint8_t*)0x7fff001fed73 = 0x83;
    *(uint8_t*)0x7fff001fed72 = 0xa0;
    *(uint8_t*)0x7fff001fed71 = 0xb1;
    *(uint64_t*)0x7fff001fed70 = v4752;

    // 0x181250139: mov qword ptr [rbp - 0x198], rdx
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v4767;

    // 0x18125014b: mov qword ptr [rdx + r13], r15
    *(uint64_t*)0x0 = v2813;

    // 0x181250153: mov qword ptr [rbp - 0x1a8], rax
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v4795;

    // 0x181250168: mov dword ptr [rbp - 0xa0], eax
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint8_t*)0x7fff001fed90 = 0x0;
    *(uint32_t*)0x7fff001fed90 = 0x0;

    // 0x18125017c: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v4841;

    // 0x18125018a: mov dword ptr [rbp - 0xa4], eax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint32_t*)0x7fff001fed8c = 0x0;

    // 0x181250190: cmp ecx, esi
    *(bytes<0>*)<sym> = 0x8;

    // 0x1812501aa: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v4920;

    // 0x1812501b1: cmp edx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1812501d5: mov qword ptr [rax + r13], r15
    *(uint64_t*)0x8 = v2813;

    // 0x181250200: mov qword ptr [rdx + r13], r15
    *(uint8_t*)0xfffffffffffffff7 = 0x0;
    *(uint8_t*)0xfffffffffffffff6 = 0x0;
    *(uint8_t*)0xfffffffffffffff5 = 0x0;
    *(uint8_t*)0xfffffffffffffff4 = 0x0;
    *(uint8_t*)0xfffffffffffffff3 = 0x0;
    *(uint8_t*)0xfffffffffffffff2 = 0x0;
    *(uint8_t*)0xfffffffffffffff1 = 0x0;
    *(uint64_t*)0xfffffffffffffff0 = v2813;

    // 0x181250204: mov qword ptr [rbp - 0xb0], r15
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v2813;

    // 0x181250212: movups xmmword ptr [rcx + r13], xmm0
    *(uint8_t*)0xf = 0x0;
    *(uint8_t*)0xe = 0x0;
    *(uint8_t*)0xd = 0x0;
    *(uint8_t*)0xc = 0x0;
    *(uint8_t*)0xb = 0x0;
    *(uint8_t*)0xa = 0x0;
    *(uint8_t*)0x9 = 0x0;
    *(uint8_t*)0x7 = 0x0;
    *(uint8_t*)0x6 = 0x0;
    *(uint8_t*)0x5 = 0x0;
    *(uint8_t*)0x4 = 0x0;
    *(uint8_t*)0x3 = 0x0;
    *(uint8_t*)0x2 = 0x0;
    *(uint8_t*)0x1 = 0x0;
    *(uint128_t*)0x0 = 0x0;

    // 0x181250234: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v5104;

    // 0x18125025d: mov qword ptr [rcx + r13], rdx
    *(uint8_t*)0x17 = 0x0;
    *(uint8_t*)0x16 = 0x0;
    *(uint8_t*)0x15 = 0x0;
    *(uint8_t*)0x14 = 0x0;
    *(uint8_t*)0x13 = 0x0;
    *(uint8_t*)0x12 = 0x0;
    *(uint8_t*)0x11 = 0x0;
    *(uint64_t*)0x10 = v5134;

    // 0x18125029c: mov qword ptr [rdx + r13], rsi
    *(uint8_t*)0x1f = 0x0;
    *(uint8_t*)0x1e = 0x0;
    *(uint8_t*)0x1d = 0x0;
    *(uint8_t*)0x1c = 0x0;
    *(uint8_t*)0x1b = 0x0;
    *(uint8_t*)0x1a = 0x0;
    *(uint8_t*)0x19 = 0x0;
    *(uint64_t*)0x18 = v5197;

    // 0x1812502ba: mov qword ptr [rbp - 0x78], rsi
    *(uint64_t*)0x7fff001fedb8 = v5231;

    // 0x1812502e0: mov qword ptr [rcx + r13], rdx
    *(uint8_t*)0x27 = 0x0;
    *(uint8_t*)0x26 = 0x0;
    *(uint8_t*)0x25 = 0x0;
    *(uint8_t*)0x24 = 0x0;
    *(uint8_t*)0x23 = 0x0;
    *(uint8_t*)0x22 = 0x0;
    *(uint8_t*)0x21 = 0x0;
    *(uint64_t*)0x20 = v5261;

    // 0x181250334: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v5322;

    // 0x181250368: mov eax, r10d
    *(bytes<0>*)<sym> = t372;

    // 0x18125036b: and eax, 0x1bbeb1
    *(bytes<0>*)<sym> = t373;

    // 0x181250374: mov dword ptr [rbp - 0x94], ecx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x44;
    *(uint32_t*)0x7fff001fed9c = 0x44;

    // 0x18125037d: lea eax, [rcx + rax*2]
    *(bytes<0>*)<sym> = t374;

    // 0x18125039c: mov qword ptr [rbp - 0xf0], r9
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x3;
    *(uint64_t*)0x7fff001fed40 = v5472;

    // 0x1812503a7: mov qword ptr [rbp - 0x148], rdx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x2;
    *(uint64_t*)0x7fff001fece8 = v5487;

    // 0x1812503bd: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5521;

    // 0x1812503c5: mov qword ptr [rbp - 0x140], rsi
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x3;
    *(uint64_t*)0x7fff001fecf0 = v5539;

    // 0x1812503cf: lea ebx, [r10 - 0x64414f]
    *(bytes<0>*)<sym> = t375;

    // 0x1812503d6: and ebx, r14d
    *(bytes<0>*)<sym> = t376;

    // 0x1812503d9: neg eax
    *(bytes<0>*)<sym> = t377;

    // 0x1812503db: lea r8d, [r10 + rax]
    *(bytes<0>*)<sym> = t378;

    // 0x1812503df: add r8d, 0xff9bbeb1
    *(bytes<0>*)<sym> = t379;

    // 0x1812503e6: and r8d, r14d
    *(bytes<0>*)<sym> = t380;

    // 0x1812503f7: and ecx, 0xffb70787
    *(bytes<0>*)<sym> = t381;

    // 0x181250400: cmp ebx, 0x9bbeb1
    *(bytes<0>*)<sym> = t382;

    // 0x18125040c: cmp r8d, ebx
    *(bytes<0>*)<sym> = t383;

    // 0x181250413: add edx, r9d
    *(bytes<0>*)<sym> = t384;

    // 0x18125041c: lea r14d, [rdx + r15]
    *(bytes<0>*)<sym> = t385;

    // 0x181250423: sub r14d, ecx
    *(bytes<0>*)<sym> = t386;

    // 0x181250426: sub r14d, edi
    *(bytes<0>*)<sym> = t387;

    // 0x181250438: and ebx, eax
    *(bytes<0>*)<sym> = t388;

    // 0x18125043a: and r10d, eax
    *(bytes<0>*)<sym> = t389;

    // 0x18125043d: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = t390;
    *(uint8_t*)0x7fff001fed4e = t391;
    *(uint8_t*)0x7fff001fed4d = t392;
    *(uint8_t*)0x7fff001fed4c = t393;
    *(uint8_t*)0x7fff001fed4b = t394;
    *(uint8_t*)0x7fff001fed4a = t395;
    *(uint8_t*)0x7fff001fed49 = t396;
    *(uint64_t*)0x7fff001fed48 = v5554;

    // 0x18125044f: and esi, 0x214a
    *(bytes<0>*)<sym> = t397;

    // 0x181250457: test edx, 0xffffff
    *(bytes<0>*)<sym> = t398;

    // 0x181250460: and eax, r9d
    *(bytes<0>*)<sym> = t399;

    // 0x181250465: cmp ebx, r15d
    *(bytes<0>*)<sym> = t400;

    // 0x18125046b: or edx, eax
    *(bytes<0>*)<sym> = t401;

    // 0x18125046d: add ecx, edi
    *(bytes<0>*)<sym> = t402;

    // 0x18125046f: neg ecx
    *(bytes<0>*)<sym> = t403;

    // 0x181250473: test ecx, 0xffffff
    *(bytes<0>*)<sym> = t404;

    // 0x18125047c: and eax, edi
    *(bytes<0>*)<sym> = t405;

    // 0x181250480: cmp r10d, ebx
    *(bytes<0>*)<sym> = t406;

    // 0x18125048d: mov dword ptr [r13 + rdi], r11d
    *(uint8_t*)0xffffffffffffffeb = 0x3f;
    *(uint8_t*)0xffffffffffffffea = 0x80;
    *(uint8_t*)0xffffffffffffffe9 = 0x0;
    *(uint8_t*)0xffffffffffffffe8 = 0x0;
    *(uint32_t*)0xffffffffffffffe8 = 0x3f800000;

    // 0x181250492: or ecx, eax
    *(bytes<0>*)<sym> = t407;

    // 0x181250494: or ecx, esi
    *(bytes<0>*)<sym> = t408;

    // 0x181250496: add edx, r8d
    *(bytes<0>*)<sym> = t409;

    // 0x181250499: sub edx, ecx
    *(bytes<0>*)<sym> = t410;

    // 0x18125049b: add edx, 0x10a5
    *(bytes<0>*)<sym> = t411;

    // 0x1812504de: mov qword ptr [rbp - 0x120], r14
    *(uint8_t*)0x7fff001fed17 = t412;
    *(uint8_t*)0x7fff001fed16 = t413;
    *(uint8_t*)0x7fff001fed15 = t414;
    *(uint8_t*)0x7fff001fed14 = t415;
    *(uint8_t*)0x7fff001fed13 = t416;
    *(uint8_t*)0x7fff001fed12 = t417;
    *(uint8_t*)0x7fff001fed11 = t418;
    *(uint64_t*)0x7fff001fed10 = v5977;

    // 0x1812505b6: mov qword ptr [rbp - 0x38], r10
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x2;
    *(uint64_t*)0x7fff001fedf8 = v6224;

    // 0x1812505fd: cmp r9, rcx
    *(bytes<0>*)<sym> = t419;

    // 0x181250603: and eax, edx
    *(bytes<0>*)<sym> = t420;

    // 0x181250643: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001fedaf = 0x2f;
    *(uint8_t*)0x7fff001fedae = 0x11;
    *(uint8_t*)0x7fff001fedad = 0xf3;
    *(uint8_t*)0x7fff001fedac = 0x79;
    *(uint8_t*)0x7fff001fedab = 0x22;
    *(uint8_t*)0x7fff001fedaa = 0x4a;
    *(uint8_t*)0x7fff001feda9 = 0x2f;
    *(uint64_t*)0x7fff001feda8 = v6397;

    // 0x181250659: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v6426;

    // 0x18125065d: mov qword ptr [rbp - 0x78], r12
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x7f;
    *(uint8_t*)0x7fff001fedbc = 0xff;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x1f;
    *(uint8_t*)0x7fff001fedb9 = 0xee;
    *(uint64_t*)0x7fff001fedb8 = v2673;

    // 0x181250697: cmp rsi, rdx
    *(bytes<0>*)<sym> = 0x932a4186c8dc3505;

    // 0x18125069e: mov byte ptr [rbp - 2], r11b
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x1812506d4: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6585;

    // 0x1812506e8: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6613;

    // 0x181250764: mov qword ptr [rbp - 0x70], r10
    *(uint8_t*)0x7fff001fedc7 = 0x6c;
    *(uint8_t*)0x7fff001fedc6 = 0xda;
    *(uint8_t*)0x7fff001fedc5 = 0x1b;
    *(uint8_t*)0x7fff001fedc4 = 0x83;
    *(uint8_t*)0x7fff001fedc3 = 0xc;
    *(uint8_t*)0x7fff001fedc2 = 0x30;
    *(uint8_t*)0x7fff001fedc1 = 0xa9;
    *(uint64_t*)0x7fff001fedc0 = v6746;

    // 0x181250778: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6773;

    // 0x1812507b5: mov qword ptr [rbp - 0x18], r13
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6728;

    // 0x1812507c0: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t421;
    *(uint8_t*)0x7fff001fedd6 = t422;
    *(uint8_t*)0x7fff001fedd5 = t423;
    *(uint8_t*)0x7fff001fedd4 = t424;
    *(uint8_t*)0x7fff001fedd3 = t425;
    *(uint8_t*)0x7fff001fedd2 = t426;
    *(uint8_t*)0x7fff001fedd1 = t427;
    *(uint64_t*)0x7fff001fedd0 = v6893;

    // 0x1812507f0: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t428;
    *(uint8_t*)0x7fff001fedde = t429;
    *(uint8_t*)0x7fff001feddd = t430;
    *(uint8_t*)0x7fff001feddc = t431;
    *(uint8_t*)0x7fff001feddb = t432;
    *(uint8_t*)0x7fff001fedda = t433;
    *(uint8_t*)0x7fff001fedd9 = t434;
    *(uint64_t*)0x7fff001fedd8 = v6950;

    // 0x18125082b: or ecx, eax
    *(bytes<0>*)<sym> = t435;

    // 0x18125082d: lea esi, [r15 + rax]
    *(bytes<0>*)<sym> = t435;

    // 0x181250841: and r8d, eax
    *(bytes<0>*)<sym> = t436;

    // 0x18125085d: lea ecx, [r12 + rdi]
    *(bytes<0>*)<sym> = t437;

    // 0x181250861: or r12d, edi
    *(bytes<0>*)<sym> = t437;

    // 0x181250866: cmp dword ptr [rbp - 0xa0], r8d
    *(bytes<0>*)<sym> = t438;

    // 0x181250873: cmp esi, r8d
    *(bytes<0>*)<sym> = t438;

    // 0x181250888: mov qword ptr [rax + r8], r9
    *(uint8_t*)0x7fff001ff07f = t439;
    *(uint8_t*)0x7fff001ff07e = t440;
    *(uint8_t*)0x7fff001ff07d = t441;
    *(uint8_t*)0x7fff001ff07c = t442;
    *(uint8_t*)0x7fff001ff07b = t443;
    *(uint8_t*)0x7fff001ff07a = t444;
    *(uint8_t*)0x7fff001ff079 = t445;
    *(uint64_t*)0x7fff001ff078 = v6971;

    // 0x18125088c: add ecx, ebx
    *(bytes<0>*)<sym> = t446;

    // 0x181250891: and r9d, r11d
    *(bytes<0>*)<sym> = t447;

    // 0x181250894: sub ecx, r12d
    *(bytes<0>*)<sym> = t448;

    // 0x181250897: sub ecx, r10d
    *(bytes<0>*)<sym> = t449;

    // 0x18125089d: and r8d, r11d
    *(bytes<0>*)<sym> = t450;

    // 0x1812508b8: or r14d, esi
    *(bytes<0>*)<sym> = t451;

    // 0x1812508bd: cmp dword ptr [rbp - 0xa4], r9d
    *(bytes<0>*)<sym> = t452;

    // 0x1812508c7: add edi, ebx
    *(bytes<0>*)<sym> = t453;

    // 0x1812508cc: test edi, 0xffffff
    *(bytes<0>*)<sym> = t454;

    // 0x1812508d6: and r11d, ebx
    *(bytes<0>*)<sym> = t455;

    // 0x1812508d9: or r11d, eax
    *(bytes<0>*)<sym> = t456;

    // 0x1812508de: cmp r8d, r9d
    *(bytes<0>*)<sym> = t457;

    // 0x1812508e4: add r12d, r10d
    *(bytes<0>*)<sym> = t458;

    // 0x1812508e7: neg r12d
    *(bytes<0>*)<sym> = t459;

    // 0x1812508ec: test r12d, 0xffffff
    *(bytes<0>*)<sym> = t460;

    // 0x1812508f7: and edi, r10d
    *(bytes<0>*)<sym> = t461;

    // 0x1812508fa: or edi, eax
    *(bytes<0>*)<sym> = t462;

    // 0x1812508fc: add edi, r14d
    *(bytes<0>*)<sym> = t463;

    // 0x1812508ff: add esi, r15d
    *(bytes<0>*)<sym> = t451;

    // 0x181250902: add esi, r11d
    *(bytes<0>*)<sym> = t464;

    // 0x181250905: sub esi, edi
    *(bytes<0>*)<sym> = t465;

    // 0x1812509c4: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v7578;

    // 0x181250b90: mov qword ptr [r11 + rax], r15
    *(uint8_t*)0x7fff001ff02f = 0x0;
    *(uint8_t*)0x7fff001ff02e = 0x0;
    *(uint8_t*)0x7fff001ff02d = 0x0;
    *(uint8_t*)0x7fff001ff02c = 0x0;
    *(uint8_t*)0x7fff001ff02b = 0x0;
    *(uint8_t*)0x7fff001ff02a = 0x0;
    *(uint8_t*)0x7fff001ff029 = 0x0;
    *(uint64_t*)0x7fff001ff028 = v8112;

    // 0x181250ba2: mov qword ptr [r11 + rax], rbx
    *(uint8_t*)0x7fff001ff097 = t466;
    *(uint8_t*)0x7fff001ff096 = t467;
    *(uint8_t*)0x7fff001ff095 = t468;
    *(uint8_t*)0x7fff001ff094 = t469;
    *(uint8_t*)0x7fff001ff093 = t470;
    *(uint8_t*)0x7fff001ff092 = t471;
    *(uint8_t*)0x7fff001ff091 = t472;
    *(uint64_t*)0x7fff001ff090 = v8129;

    // 0x181250bf6: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x83;
    *(uint8_t*)0x7fff001fee22 = 0xa0;
    *(uint8_t*)0x7fff001fee21 = 0xb1;
    *(uint64_t*)0x7fff001fee20 = v8210;

    // 0x181250c25: mov qword ptr [r14 + rax], rbx
    *(uint8_t*)0x7fff001ff027 = t466;
    *(uint8_t*)0x7fff001ff026 = t467;
    *(uint8_t*)0x7fff001ff025 = t468;
    *(uint8_t*)0x7fff001ff024 = t469;
    *(uint8_t*)0x7fff001ff023 = t470;
    *(uint8_t*)0x7fff001ff022 = t471;
    *(uint8_t*)0x7fff001ff021 = t472;
    *(uint64_t*)0x7fff001ff020 = v8129;

    // 0x181250c54: mov qword ptr [rax], r14
    *(uint8_t*)0x7fff001fee47 = t473;
    *(uint8_t*)0x7fff001fee46 = t474;
    *(uint8_t*)0x7fff001fee45 = t475;
    *(uint8_t*)0x7fff001fee44 = t476;
    *(uint8_t*)0x7fff001fee43 = t477;
    *(uint8_t*)0x7fff001fee42 = t478;
    *(uint8_t*)0x7fff001fee41 = t479;
    *(uint64_t*)0x7fff001fee40 = v8301;

    // 0x181250c5b: mov qword ptr [rax + 0x38], rbx
    *(uint8_t*)0x7fff001fee7f = t480;
    *(uint8_t*)0x7fff001fee7e = t481;
    *(uint8_t*)0x7fff001fee7d = t482;
    *(uint8_t*)0x7fff001fee7c = t483;
    *(uint8_t*)0x7fff001fee7b = t484;
    *(uint8_t*)0x7fff001fee7a = t485;
    *(uint8_t*)0x7fff001fee79 = t486;
    *(uint64_t*)0x7fff001fee78 = v8314;

    // 0x181250c5f: mov qword ptr [rax + 0x78], r12
    *(uint8_t*)0x7fff001feebf = t487;
    *(uint8_t*)0x7fff001feebe = t488;
    *(uint8_t*)0x7fff001feebd = t489;
    *(uint8_t*)0x7fff001feebc = t490;
    *(uint8_t*)0x7fff001feebb = t491;
    *(uint8_t*)0x7fff001feeba = t492;
    *(uint8_t*)0x7fff001feeb9 = t493;
    *(uint64_t*)0x7fff001feeb8 = v7457;

    // 0x181250c63: mov qword ptr [rax + 0x80], r13
    *(uint8_t*)0x7fff001feec7 = t494;
    *(uint8_t*)0x7fff001feec6 = t495;
    *(uint8_t*)0x7fff001feec5 = t496;
    *(uint8_t*)0x7fff001feec4 = t497;
    *(uint8_t*)0x7fff001feec3 = t498;
    *(uint8_t*)0x7fff001feec2 = t499;
    *(uint8_t*)0x7fff001feec1 = t500;
    *(uint64_t*)0x7fff001feec0 = v7558;

    // 0x181250c6e: mov qword ptr [rax + 0x88], rbx
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v8349;

    // 0x181250c75: mov qword ptr [rax + 0xa0], rdi
    *(uint8_t*)0x7fff001feee7 = t501;
    *(uint8_t*)0x7fff001feee6 = t502;
    *(uint8_t*)0x7fff001feee5 = t503;
    *(uint8_t*)0x7fff001feee4 = t504;
    *(uint8_t*)0x7fff001feee3 = t505;
    *(uint8_t*)0x7fff001feee2 = t506;
    *(uint8_t*)0x7fff001feee1 = t507;
    *(uint64_t*)0x7fff001feee0 = v7835;

    // 0x181250c7c: mov qword ptr [rax + 0xc8], rsi
    *(uint8_t*)0x7fff001fef0f = t508;
    *(uint8_t*)0x7fff001fef0e = t509;
    *(uint8_t*)0x7fff001fef0d = t510;
    *(uint8_t*)0x7fff001fef0c = t511;
    *(uint8_t*)0x7fff001fef0b = t512;
    *(uint8_t*)0x7fff001fef0a = t513;
    *(uint8_t*)0x7fff001fef09 = t514;
    *(uint64_t*)0x7fff001fef08 = v7893;

    // 0x181250c83: mov qword ptr [rax + 0x120], rdx
    *(uint8_t*)0x7fff001fef67 = t515;
    *(uint8_t*)0x7fff001fef66 = t516;
    *(uint8_t*)0x7fff001fef65 = t517;
    *(uint8_t*)0x7fff001fef64 = t518;
    *(uint8_t*)0x7fff001fef63 = t519;
    *(uint8_t*)0x7fff001fef62 = t520;
    *(uint8_t*)0x7fff001fef61 = t521;
    *(uint64_t*)0x7fff001fef60 = v8015;

    // 0x181250cb9: mov qword ptr [r12 + 0x138], rcx
    *(uint8_t*)0x7fff001fef7f = t522;
    *(uint8_t*)0x7fff001fef7e = t523;
    *(uint8_t*)0x7fff001fef7d = t524;
    *(uint8_t*)0x7fff001fef7c = t525;
    *(uint8_t*)0x7fff001fef7b = t526;
    *(uint8_t*)0x7fff001fef7a = t527;
    *(uint8_t*)0x7fff001fef79 = t528;
    *(uint64_t*)0x7fff001fef78 = v8202;

    // 0x181250cc1: mov qword ptr [r12 + 0x140], rax
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint64_t*)0x7fff001fef80 = v8448;

    // 0x181250cc9: mov qword ptr [r12 + 0x148], rdx
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x0;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x0;
    *(uint8_t*)0x7fff001fef89 = 0x0;
    *(uint64_t*)0x7fff001fef88 = v8456;

    // 0x181250d09: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v8551;

    // 0x181250d37: mov qword ptr [r12 + 0x188], rdx
    *(uint64_t*)0x7fff001fefc8 = v8593;

    // 0x181250d3f: mov qword ptr [r12 + 0x180], rax
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v8580;

    // 0x181250d63: mov qword ptr [r12 + 0x190], rax
    *(uint64_t*)0x7fff001fefd0 = v8635;

    // 0x181250dad: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v8722;

    // 0x181250db7: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v8741;

    // 0x181250dbf: mov qword ptr [r12 + 0x1b0], rax
    *(uint64_t*)0x7fff001feff0 = v8741;

    // 0x181250dcb: mov qword ptr [r12 + 0x1a8], rax
    *(uint64_t*)0x7fff001fefe8 = v8770;

    // 0x181250e09: mov qword ptr [r12 + 0x1b8], rcx
    *(uint64_t*)0x7fff001feff8 = v8821;

    // 0x1803fec13: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0xec;
    *(uint64_t*)0x7fff001fee38 = 0x1803fec18;

    // 0x1803fec20: call 0x18006df56
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3f;
    *(uint8_t*)0x7fff001feff9 = 0xec;
    *(uint64_t*)0x7fff001feff8 = 0x1803fec25;

    // 0x18006df56: push r15
    *(uint8_t*)0x7fff001feff7 = t529;
    *(uint8_t*)0x7fff001feff6 = t530;
    *(uint8_t*)0x7fff001feff5 = t531;
    *(uint8_t*)0x7fff001feff4 = t532;
    *(uint8_t*)0x7fff001feff3 = t533;
    *(uint8_t*)0x7fff001feff2 = t534;
    *(uint8_t*)0x7fff001feff1 = t535;
    *(uint64_t*)0x7fff001feff0 = v9080;

    // 0x18006df58: push r14
    *(uint8_t*)0x7fff001fefef = t536;
    *(uint8_t*)0x7fff001fefee = t537;
    *(uint8_t*)0x7fff001fefed = t538;
    *(uint8_t*)0x7fff001fefec = t539;
    *(uint8_t*)0x7fff001fefeb = t540;
    *(uint8_t*)0x7fff001fefea = t541;
    *(uint8_t*)0x7fff001fefe9 = t542;
    *(uint64_t*)0x7fff001fefe8 = v9084;

    // 0x18006df5a: push r12
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x60;
    *(uint8_t*)0x7fff001fefe4 = 0x0;
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x0;
    *(uint8_t*)0x7fff001fefe1 = 0x4;
    *(uint64_t*)0x7fff001fefe0 = v9094;

    // 0x18006df5c: push rsi
    *(uint8_t*)0x7fff001fefdf = t543;
    *(uint8_t*)0x7fff001fefde = t544;
    *(uint8_t*)0x7fff001fefdd = t545;
    *(uint8_t*)0x7fff001fefdc = t546;
    *(uint8_t*)0x7fff001fefdb = t547;
    *(uint8_t*)0x7fff001fefda = t548;
    *(uint8_t*)0x7fff001fefd9 = t549;
    *(uint64_t*)0x7fff001fefd8 = v9100;

    // 0x18006df5d: push rdi
    *(uint8_t*)0x7fff001fefd7 = t550;
    *(uint8_t*)0x7fff001fefd6 = t551;
    *(uint8_t*)0x7fff001fefd5 = t552;
    *(uint8_t*)0x7fff001fefd4 = t553;
    *(uint8_t*)0x7fff001fefd3 = t554;
    *(uint8_t*)0x7fff001fefd2 = t555;
    *(uint8_t*)0x7fff001fefd1 = t556;
    *(uint64_t*)0x7fff001fefd0 = v9058;

    // 0x18006df5e: push rbx
    *(uint8_t*)0x7fff001fefcf = t557;
    *(uint8_t*)0x7fff001fefce = t558;
    *(uint8_t*)0x7fff001fefcd = t559;
    *(uint8_t*)0x7fff001fefcc = t560;
    *(uint8_t*)0x7fff001fefcb = t561;
    *(uint8_t*)0x7fff001fefca = t562;
    *(uint8_t*)0x7fff001fefc9 = t563;
    *(uint64_t*)0x7fff001fefc8 = v9092;

    // 0x18006dfe1: cmp r8, rsi
    *(bytes<0>*)<sym> = t564;

    // 0x18006e026: call r8
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x1;
    *(uint8_t*)0x7fff001fef9b = 0x80;
    *(uint8_t*)0x7fff001fef9a = 0x6;
    *(uint8_t*)0x7fff001fef99 = 0xe0;
    *(uint64_t*)0x7fff001fef98 = 0x18006e029;

    // 0x8d91a5165c3d4ec3: add byte ptr [rax], al
    *(uint8_t*)0xbf89c1708d1e7543 = t565;
    *(uint8_t*)0xbf89c1708d1e7543 = t565;

    // 0x8d91a5165c3d4ec5: add byte ptr [rax], al
    *(uint8_t*)0xbf89c1708d1e7543 = t566;
    *(uint8_t*)0xbf89c1708d1e7543 = t566;

    // 0x8d91a5165c3d4ec7: add byte ptr [rax], al
    *(uint8_t*)0xbf89c1708d1e7543 = t567;
    *(uint8_t*)0xbf89c1708d1e7543 = t567;

    // 0x8d91a5165c3d4ec9: add byte ptr [rax], al
    *(uint8_t*)0xbf89c1708d1e7543 = t568;
    *(uint8_t*)0xbf89c1708d1e7543 = t568;

    // 0x8d91a5165c3d4ecb: add byte ptr [rax], al
    *(uint8_t*)0xbf89c1708d1e7543 = t569;
    *(uint8_t*)0xbf89c1708d1e7543 = t569;

    // 0x8d91a5165c3d4ecd: add byte ptr [rax], al
    *(uint8_t*)0xbf89c1708d1e7543 = t570;
    *(uint8_t*)0xbf89c1708d1e7543 = t570;

    // 0x8d91a5165c3d4ecf: add byte ptr [rax], al
    *(uint8_t*)0xbf89c1708d1e7543 = t571;
    *(uint8_t*)0xbf89c1708d1e7543 = t571;

    // 0x8d91a5165c3d4ed1: add byte ptr [rax], al
    *(uint8_t*)0xbf89c1708d1e7543 = t572;
    *(uint8_t*)0xbf89c1708d1e7543 = t572;

    // 0x8d91a5165c3d4ed3: add byte ptr [rax], al
    *(uint8_t*)0xbf89c1708d1e7543 = t573;
    *(uint8_t*)0xbf89c1708d1e7543 = t573;

    // 0x8d91a5165c3d4ed5: add byte ptr [rax], al
    *(uint8_t*)0xbf89c1708d1e7543 = t574;
    *(uint8_t*)0xbf89c1708d1e7543 = t574;

    // 0x8d91a5165c3d4ed7: add byte ptr [rax], al
    *(uint8_t*)0xbf89c1708d1e7543 = t575;
    *(uint8_t*)0xbf89c1708d1e7543 = t575;

    // 0x8d91a5165c3d4ed9: add byte ptr [rax], al
    *(uint8_t*)0xbf89c1708d1e7543 = t576;
    *(uint8_t*)0xbf89c1708d1e7543 = t576;

    // 0x8d91a5165c3d4edb: add byte ptr [rax], al
    *(uint8_t*)0xbf89c1708d1e7543 = t577;
    *(uint8_t*)0xbf89c1708d1e7543 = t577;

    // 0x8d91a5165c3d4edd: add byte ptr [rax], al
    *(uint8_t*)0xbf89c1708d1e7543 = t578;
    *(uint8_t*)0xbf89c1708d1e7543 = t578;

    // 0x8d91a5165c3d4edf: add byte ptr [rax], al
    *(uint8_t*)0xbf89c1708d1e7543 = t579;
    *(uint8_t*)0xbf89c1708d1e7543 = t579;

    // 0x8d91a5165c3d4ee1: add byte ptr [rax], al
    *(uint8_t*)0xbf89c1708d1e7543 = t580;
    *(uint8_t*)0xbf89c1708d1e7543 = t580;

    // 0x8d91a5165c3d4ee3: add byte ptr [rax], al
    *(uint8_t*)0xbf89c1708d1e7543 = t581;
    *(uint8_t*)0xbf89c1708d1e7543 = t581;

    // 0x8d91a5165c3d4ee5: add byte ptr [rax], al
    *(uint8_t*)0xbf89c1708d1e7543 = t582;
    *(uint8_t*)0xbf89c1708d1e7543 = t582;

    // 0x8d91a5165c3d4ee7: add byte ptr [rax], al
    *(uint8_t*)0xbf89c1708d1e7543 = t583;
    *(uint8_t*)0xbf89c1708d1e7543 = t583;

    // 0x8d91a5165c3d4ee9: add byte ptr [rax], al
    *(uint8_t*)0xbf89c1708d1e7543 = t584;
    *(uint8_t*)0xbf89c1708d1e7543 = t584;

    // 0x8d91a5165c3d4eeb: add byte ptr [rax], al
    *(uint8_t*)0xbf89c1708d1e7543 = t585;
    *(uint8_t*)0xbf89c1708d1e7543 = t585;

    // 0x8d91a5165c3d4eed: add byte ptr [rax], al
    *(uint8_t*)0xbf89c1708d1e7543 = t586;
    *(uint8_t*)0xbf89c1708d1e7543 = t586;

    // 0x8d91a5165c3d4eef: add byte ptr [rax], al
    *(uint8_t*)0xbf89c1708d1e7543 = t587;
    *(uint8_t*)0xbf89c1708d1e7543 = t587;

    // 0x8d91a5165c3d4ef1: add byte ptr [rax], al
    *(uint8_t*)0xbf89c1708d1e7543 = t588;
    *(uint8_t*)0xbf89c1708d1e7543 = t588;

    // 0x8d91a5165c3d4ef3: add byte ptr [rax], al
    *(uint8_t*)0xbf89c1708d1e7543 = t589;
    *(uint8_t*)0xbf89c1708d1e7543 = t589;

    // 0x8d91a5165c3d4ef5: add byte ptr [rax], al
    *(uint8_t*)0xbf89c1708d1e7543 = t590;
    *(uint8_t*)0xbf89c1708d1e7543 = t590;

    // 0x8d91a5165c3d4ef7: add byte ptr [rax], al
    *(uint8_t*)0xbf89c1708d1e7543 = t591;
    *(uint8_t*)0xbf89c1708d1e7543 = t591;

    // 0x8d91a5165c3d4ef9: add byte ptr [rax], al
    *(uint8_t*)0xbf89c1708d1e7543 = t592;
    *(uint8_t*)0xbf89c1708d1e7543 = t592;

    // 0x8d91a5165c3d4efb: add byte ptr [rax], al
    *(uint8_t*)0xbf89c1708d1e7543 = t593;
    *(uint8_t*)0xbf89c1708d1e7543 = t593;

    // 0x8d91a5165c3d4efd: add byte ptr [rax], al
    *(uint8_t*)0xbf89c1708d1e7543 = t594;
    *(uint8_t*)0xbf89c1708d1e7543 = t594;

    // 0x8d91a5165c3d4eff: add byte ptr [rax], al
    *(uint8_t*)0xbf89c1708d1e7543 = t595;
    *(uint8_t*)0xbf89c1708d1e7543 = t595;

    // 0x8d91a5165c3d4f01: add byte ptr [rax], al
    *(uint8_t*)0xbf89c1708d1e7543 = t596;
    *(uint8_t*)0xbf89c1708d1e7543 = t596;

    // 0x8d91a5165c3d4f03: add byte ptr [rax], al
    *(uint8_t*)0xbf89c1708d1e7543 = t597;
    *(uint8_t*)0xbf89c1708d1e7543 = t597;

    // 0x8d91a5165c3d4f05: add byte ptr [rax], al
    *(uint8_t*)0xbf89c1708d1e7543 = t598;
    *(uint8_t*)0xbf89c1708d1e7543 = t598;

    // 0x8d91a5165c3d4f07: add byte ptr [rax], al
    *(uint8_t*)0xbf89c1708d1e7543 = t599;
    *(uint8_t*)0xbf89c1708d1e7543 = t599;

    // 0x8d91a5165c3d4f09: add byte ptr [rax], al
    *(uint8_t*)0xbf89c1708d1e7543 = t600;
    *(uint8_t*)0xbf89c1708d1e7543 = t600;

    // 0x8d91a5165c3d4f0b: add byte ptr [rax], al
    *(uint8_t*)0xbf89c1708d1e7543 = t601;
    *(uint8_t*)0xbf89c1708d1e7543 = t601;

    // 0x8d91a5165c3d4f0d: add byte ptr [rax], al
    *(uint8_t*)0xbf89c1708d1e7543 = t602;
    *(uint8_t*)0xbf89c1708d1e7543 = t602;

    // 0x8d91a5165c3d4f0f: add byte ptr [rax], al
    *(uint8_t*)0xbf89c1708d1e7543 = t603;
    *(uint8_t*)0xbf89c1708d1e7543 = t603;

    // 0x8d91a5165c3d4f11: add byte ptr [rax], al
    *(uint8_t*)0xbf89c1708d1e7543 = t604;
    *(uint8_t*)0xbf89c1708d1e7543 = t604;

    // 0x8d91a5165c3d4f13: add byte ptr [rax], al
    *(uint8_t*)0xbf89c1708d1e7543 = t605;
    *(uint8_t*)0xbf89c1708d1e7543 = t605;

    // 0x8d91a5165c3d4f15: add byte ptr [rax], al
    *(uint8_t*)0xbf89c1708d1e7543 = t606;
    *(uint8_t*)0xbf89c1708d1e7543 = t606;

    // 0x8d91a5165c3d4f17: add byte ptr [rax], al
    *(uint8_t*)0xbf89c1708d1e7543 = t607;
    *(uint8_t*)0xbf89c1708d1e7543 = t607;
```
