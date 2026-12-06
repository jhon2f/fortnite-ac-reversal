# Devirtualized pseudocode — chain driver_1403cedc9

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403cedc9` |
| seed | `0x8eb26ae00bbdf1d0` |
| insns_emulated | `3680` |
| expected_insns | `1155` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xd47b177696fddb07` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1130 |
| raw mem_writes | 6164 |
| stmts after lifting | 2526 |
| constant-only writes before fold | 1459 |
| constant-only writes after fold  | 1459 |
| byte-stores coalesced | 128 |
| stmts killed by DCE | 838 |
| CSE duplicate RHS avoided | 58 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.86 |

## Final register state (meta.final_regs)

```
   rax = 0x594e735df9da36b6
   rcx = 0x7ecb14ac5f43b544
   rdx = 0xdcb12633
   r12 = 0xe366f33a8af4e16e
   r13 = 0x0
   rsp = 0x7fff001fea78
   rip = 0xd47b177696fddb09
```

## CSE common sub-expressions

```
    t1 = (v3722 + v3954)
    t2 = (v4426 ^ v4422)
    t3 = (v4428 * v4422)
    t4 = (v4439 >> 0x3c)
    t5 = (v4448 >> 0x20)
    t6 = (v4450 >> (zext<64>(extract<7:0>(v4441)) & 0x3f))
    t7 = (v4457 ^ v4435)
    t8 = (v3668 ^ v4471)
    t9 = (v4473 * v4471)
   t10 = (v4484 >> 0x3c)
   t11 = (v4493 >> 0x20)
   t12 = (v4495 >> (zext<64>(extract<7:0>(v4486)) & 0x3f))
   t13 = (v4464 * v4422)
   t14 = (v4502 ^ v4480)
   t15 = (v4513 * v4471)
   t16 = (v4520 ^ v4509)
   t17 = (v4533 ^ v4531)
   t18 = (v4535 * v4531)
   t19 = (v4546 >> 0x3c)
   t20 = (v4566 >> 0x20)
   t21 = (v4568 >> (zext<64>(extract<7:0>(v4548)) & 0x3f))
   t22 = (v4582 + v4524)
   t23 = (v4575 ^ v4542)
   t24 = (v4592 * v4531)
   t25 = (v4599 ^ v4509)
   t26 = (v4610 ^ v4603)
   t27 = (v4621 ^ v4619)
   t28 = (v4634 * v4619)
   t29 = (v4645 >> 0x3c)
   t30 = (v4654 >> 0x20)
   t31 = (v4656 >> (zext<64>(extract<7:0>(v4647)) & 0x3f))
   t32 = (v4663 ^ v4641)
   t33 = (v4670 * v4619)
   t34 = (v4677 ^ v4509)
   t35 = (v4688 ^ v4681)
   t36 = (v4690 | v4612)
   t37 = concat(0x0, ((v4771 == 1) ? 0x1 : 0x0))
   t38 = (v4777 ^ v4775)
   t39 = (v4779 * v4775)
   t40 = (v4790 >> 0x3c)
   t41 = (v4799 >> 0x20)
   t42 = (v4801 >> (zext<64>(extract<7:0>(v4792)) & 0x3f))
   t43 = (v4808 ^ v4786)
   t44 = (v4815 * v4775)
   t45 = (v4822 ^ v4509)
   t46 = concat(0x0, ((v4841 == 1) ? 0x1 : 0x0))
   t47 = zext<?>(v4847)
   t48 = (v4584 * v4848)
   t49 = (v5081 - v5053)
   t50 = (v5297 - v5289)
   t51 = (v5307 + v5299)
   t52 = (v5531 - v5363)
   t53 = (v5737 - v5363)
   t54 = (v5755 + v5747)
   t55 = (v6011 - v6003)
   t56 = (v6204 - v5363)
   t57 = (v6238 + v6230)
   t58 = (v6003 + v3629)
   t59 = (v6256 + v6279)
   t60 = (v6308 & v6310)
   t61 = (v6312 + v6312)
   t62 = (v6327 + v6310)
   t63 = (v6329 - v6319)
   t64 = (v6347 & v6349)
   t65 = (v6337 & v6349)
   t66 = (v6365 >> 0x25)
   t67 = (v6310 >> 0x24)
   t68 = zext<?>(v6381)
   t69 = zext<?>(v6397)
   t70 = (v6339 & v6349)
   t71 = zext<?>(v6421)
   t72 = zext<?>(v6430)
   t73 = (v6431 << 0x25)
   t74 = (v6439 | v6406)
   t75 = (v6472 & v6476)
   t76 = (v6485 | v6478)
   t77 = (v6474 - v6446)
   t78 = (v6487 - v6446)
   t79 = zext<?>(v6670)
   t80 = zext<?>(v6673)
   t81 = (v6674 + v3954)
   t82 = (v6476 & v7055)
   t83 = (v7081 * v7064)
   t84 = (v7087 * v7064)
   t85 = (v7160 * v7055)
   t86 = (v7273 >> 0x1b)
   t87 = (v7282 - v7275)
   t88 = (v7484 - v7275)
   t89 = (v7310 + v7275)
   t90 = (v7506 - v7275)
   t91 = (v7508 - v7494)
   t92 = (v7528 + v7275)
   t93 = (v7557 - v7555)
   t94 = (v7592 - v7594)
   t95 = (v7644 - v7636)
   t96 = (v7646 + v7654)
   t97 = zext<?>(v7692)
   t98 = zext<?>(v7695)
   t99 = zext<?>(v7703)
  t100 = zext<?>(v7714)
  t101 = zext<?>(v7719)
  t102 = zext<?>(v7727)
  t103 = zext<?>(v7736)
  t104 = zext<?>(v7739)
  t105 = zext<?>(v7748)
  t106 = (v7756 >> 0x1e)
  t107 = (v7765 >> 0x1d)
  t108 = zext<?>(v7774)
  t109 = concat(0x0, ((v7791 == 1) ? 0x1 : 0x0))
  t110 = concat(0x0, (((~(v7808) & ~(v7812)) == 1) ? 0x1 : 0x0))
  t111 = zext<?>(v7816)
  t112 = zext<?>(v7827)
  t113 = zext<?>(v7832)
  t114 = zext<?>(v7840)
  t115 = zext<?>(v7849)
  t116 = zext<?>(v7858)
  t117 = (v7850 << 0x1e)
  t118 = (v7749 | v7866)
  t119 = (v7880 >> 0x3c)
  t120 = (v7594 >> 0x3b)
  t121 = concat(extract<63:8>(v7889), (extract<7:0>(v7889) & 0x3))
  t122 = concat(0x34ce6f, ((v7905 == 1) ? 0x1 : 0x0))
  t123 = concat(extract<63:8>(v7817), ((v7918 == 1) ? 0x1 : 0x0))
  t124 = concat(0x0, (((v7791 == 1) ? 0x1 : 0x0) & ((v7918 == 1) ? 0x1 : 0x0)))
  t125 = concat(0x0, ((((v7791 == 1) ? 0x1 : 0x0) & ((v7918 == 1) ? 0x1 : 0x0)) | ((v7905 == 1) ? 0x1 : 0x0)))
  t126 = zext<?>(v7936)
  t127 = zext<?>(v7945)
  t128 = concat(extract<63:8>(v7946), ((v7959 == 1) ? 0x1 : 0x0))
  t129 = concat(0x0, ((((~(v7808) & ~(v7812)) == 1) ? 0x1 : 0x0) & ((v7959 == 1) ? 0x1 : 0x0)))
  t130 = concat(0x7fff001fee, (((~(v7972) & ~(v7976)) == 1) ? 0x1 : 0x0))
  t131 = concat(0x7fff001fee, ((((~(v7972) & ~(v7976)) == 1) ? 0x1 : 0x0) | ((((~(v7808) & ~(v7812)) == 1) ? 0x1 : 0x0) & ((v7959 == 1) ? 0x1 : 0x0))))
  t132 = concat(0x7fff001fee, (((((~(v7972) & ~(v7976)) == 1) ? 0x1 : 0x0) | ((((~(v7808) & ~(v7812)) == 1) ? 0x1 : 0x0) & ((v7959 == 1) ? 0x1 : 0x0))) + (extract<7:0>(v7889) & 0x3)))
  t133 = concat(0x0, (((((v7791 == 1) ? 0x1 : 0x0) & ((v7918 == 1) ? 0x1 : 0x0)) | ((v7905 == 1) ? 0x1 : 0x0)) + extract<7:0>(v7882)))
  t134 = (v8124 & v7873)
  t135 = concat(0x0, ((((((v7791 == 1) ? 0x1 : 0x0) & ((v7918 == 1) ? 0x1 : 0x0)) | ((v7905 == 1) ? 0x1 : 0x0)) + extract<7:0>(v7882)) - (((((~(v7972) & ~(v7976)) == 1) ? 0x1 : 0x0) | ((((~(v7808) & ~(v7812)) == 1) ? 0x1 : 0x0) & ((v7959 == 1) ? 0x1 : 0x0))) + (extract<7:0>(v7889) & 0x3))))
  t136 = concat(0x0, (((((((v7791 == 1) ? 0x1 : 0x0) & ((v7918 == 1) ? 0x1 : 0x0)) | ((v7905 == 1) ? 0x1 : 0x0)) + extract<7:0>(v7882)) - (((((~(v7972) & ~(v7976)) == 1) ? 0x1 : 0x0) | ((((~(v7808) & ~(v7812)) == 1) ? 0x1 : 0x0) & ((v7959 == 1) ? 0x1 : 0x0))) + (extract<7:0>(v7889) & 0x3))) + 0x1))
  t137 = zext<?>(v8149)
  t138 = (v8150 << 0x3c)
  t139 = (v8126 - v7636)
  t140 = (v8159 + v8152)
  t141 = (v8177 + v8185)
  t142 = (v8516 * v8524)
  t143 = (v8530 + v8526)
  t144 = (v8552 + v8544)
  t145 = (v8554 + 0x2eb02)
  t146 = (v8524 * v8574)
  t147 = (v8574 + v8580)
  t148 = (v8608 + v8600)
  t149 = (v8630 + v8622)
  t150 = (v8576 + v8475)
  t151 = (v8692 + v8684)
  t152 = (v8694 + v7986)
  t153 = (v8922 * v8920)
  t154 = (v8928 >> 0x20)
  t155 = (v8937 >> 0x3c)
  t156 = (v8930 >> (zext<64>(extract<7:0>(v8939)) & 0x3f))
  t157 = (v8946 ^ v8924)
  t158 = (v8966 * v8920)
  t159 = (v8973 ^ v8918)
  t160 = (v8984 * v8977)
  t161 = (v8990 ^ v8918)
  t162 = (v8992 ^ v8986)
  t163 = zext<?>(v9006)
  t164 = concat(extract<63:8>(v9007), (extract<7:0>(v9006) ^ 0x49))
  t165 = (v9018 * v8977)
  t166 = (v9024 - v9020)
  t167 = extract<63:56>(v2048)
  t168 = extract<55:48>(v2048)
  t169 = extract<47:40>(v2048)
  t170 = extract<39:32>(v2048)
  t171 = extract<31:24>(v2048)
  t172 = extract<23:16>(v2048)
  t173 = extract<15:8>(v2048)
  t174 = extract<63:56>(v2050)
  t175 = extract<55:48>(v2050)
  t176 = extract<47:40>(v2050)
  t177 = extract<39:32>(v2050)
  t178 = extract<31:24>(v2050)
  t179 = extract<23:16>(v2050)
  t180 = extract<15:8>(v2050)
  t181 = extract<63:56>(v2054)
  t182 = extract<55:48>(v2054)
  t183 = extract<47:40>(v2054)
  t184 = extract<39:32>(v2054)
  t185 = extract<31:24>(v2054)
  t186 = extract<23:16>(v2054)
  t187 = extract<15:8>(v2054)
  t188 = extract<63:56>(v2058)
  t189 = extract<55:48>(v2058)
  t190 = extract<47:40>(v2058)
  t191 = extract<39:32>(v2058)
  t192 = extract<31:24>(v2058)
  t193 = extract<23:16>(v2058)
  t194 = extract<15:8>(v2058)
  t195 = extract<63:56>(v2056)
  t196 = extract<55:48>(v2056)
  t197 = extract<47:40>(v2056)
  t198 = extract<39:32>(v2056)
  t199 = extract<31:24>(v2056)
  t200 = extract<23:16>(v2056)
  t201 = extract<15:8>(v2056)
  t202 = extract<63:56>(v2051)
  t203 = extract<55:48>(v2051)
  t204 = extract<47:40>(v2051)
  t205 = extract<39:32>(v2051)
  t206 = extract<31:24>(v2051)
  t207 = extract<23:16>(v2051)
  t208 = extract<15:8>(v2051)
  t209 = extract<63:56>(v2053)
  t210 = extract<55:48>(v2053)
  t211 = extract<47:40>(v2053)
  t212 = extract<39:32>(v2053)
  t213 = extract<31:24>(v2053)
  t214 = extract<23:16>(v2053)
  t215 = extract<15:8>(v2053)
  t216 = extract<63:56>(v2055)
  t217 = extract<55:48>(v2055)
  t218 = extract<47:40>(v2055)
  t219 = extract<39:32>(v2055)
  t220 = extract<31:24>(v2055)
  t221 = extract<23:16>(v2055)
  t222 = extract<15:8>(v2055)
  t223 = extract<63:56>(v2057)
  t224 = extract<55:48>(v2057)
  t225 = extract<47:40>(v2057)
  t226 = extract<39:32>(v2057)
  t227 = extract<31:24>(v2057)
  t228 = extract<23:16>(v2057)
  t229 = extract<15:8>(v2057)
  t230 = extract<63:56>(v2403)
  t231 = extract<55:48>(v2403)
  t232 = extract<47:40>(v2403)
  t233 = extract<39:32>(v2403)
  t234 = extract<31:24>(v2403)
  t235 = extract<23:16>(v2403)
  t236 = extract<15:8>(v2403)
  t237 = extract<63:56>(v2059)
  t238 = extract<55:48>(v2059)
  t239 = extract<47:40>(v2059)
  t240 = extract<39:32>(v2059)
  t241 = extract<31:24>(v2059)
  t242 = extract<23:16>(v2059)
  t243 = extract<15:8>(v2059)
  t244 = extract<63:56>(v2049)
  t245 = extract<55:48>(v2049)
  t246 = extract<47:40>(v2049)
  t247 = extract<39:32>(v2049)
  t248 = extract<31:24>(v2049)
  t249 = extract<23:16>(v2049)
  t250 = extract<15:8>(v2049)
  t251 = extract<63:56>(v3642)
  t252 = extract<55:48>(v3642)
  t253 = extract<47:40>(v3642)
  t254 = extract<39:32>(v3642)
  t255 = extract<31:24>(v3642)
  t256 = extract<23:16>(v3642)
  t257 = extract<15:8>(v3642)
  t258 = extract<63:56>(v3655)
  t259 = extract<55:48>(v3655)
  t260 = extract<47:40>(v3655)
  t261 = extract<39:32>(v3655)
  t262 = extract<31:24>(v3655)
  t263 = extract<23:16>(v3655)
  t264 = extract<15:8>(v3655)
  t265 = extract<63:56>(v3670)
  t266 = extract<55:48>(v3670)
  t267 = extract<47:40>(v3670)
  t268 = extract<39:32>(v3670)
  t269 = extract<31:24>(v3670)
  t270 = extract<23:16>(v3670)
  t271 = extract<15:8>(v3670)
  t272 = extract<63:56>(v3683)
  t273 = extract<55:48>(v3683)
  t274 = extract<47:40>(v3683)
  t275 = extract<39:32>(v3683)
  t276 = extract<31:24>(v3683)
  t277 = extract<23:16>(v3683)
  t278 = extract<15:8>(v3683)
  t279 = extract<63:56>(v3696)
  t280 = extract<55:48>(v3696)
  t281 = extract<47:40>(v3696)
  t282 = extract<39:32>(v3696)
  t283 = extract<31:24>(v3696)
  t284 = extract<23:16>(v3696)
  t285 = extract<15:8>(v3696)
  t286 = extract<63:56>(v3709)
  t287 = extract<55:48>(v3709)
  t288 = extract<47:40>(v3709)
  t289 = extract<39:32>(v3709)
  t290 = extract<31:24>(v3709)
  t291 = extract<23:16>(v3709)
  t292 = extract<15:8>(v3709)
  t293 = extract<63:56>(v3973)
  t294 = extract<55:48>(v3973)
  t295 = extract<47:40>(v3973)
  t296 = extract<39:32>(v3973)
  t297 = extract<31:24>(v3973)
  t298 = extract<23:16>(v3973)
  t299 = extract<15:8>(v3973)
  t300 = extract<63:56>(v4424)
  t301 = extract<55:48>(v4424)
  t302 = extract<47:40>(v4424)
  t303 = extract<39:32>(v4424)
  t304 = extract<31:24>(v4424)
  t305 = extract<23:16>(v4424)
  t306 = extract<15:8>(v4424)
  t307 = (v4826 - v4833)
  t308 = (extract<31:0>(v4845) & extract<31:0>(v4773))
  t309 = extract<63:56>(v4848)
  t310 = extract<55:48>(v4848)
  t311 = extract<47:40>(v4848)
  t312 = extract<39:32>(v4848)
  t313 = extract<31:24>(v4847)
  t314 = extract<23:16>(v4847)
  t315 = extract<15:8>(v4847)
  t316 = extract<63:56>(v6289)
  t317 = extract<55:48>(v6289)
  t318 = extract<47:40>(v6289)
  t319 = extract<39:32>(v6289)
  t320 = extract<31:24>(v6289)
  t321 = extract<23:16>(v6289)
  t322 = extract<15:8>(v6289)
  t323 = (extract<31:0>(v6374) & 0x2acc06f)
  t324 = (v6358 - v6351)
  t325 = (extract<31:0>(v6367) + zext<?>(v6391))
  t326 = (v6358 - v6406)
  t327 = (v6397 - (v6381 + zext<?>(v6415)))
  t328 = (v6421 + 0x5566037)
  t329 = extract<63:56>(v6632)
  t330 = extract<55:48>(v6632)
  t331 = extract<47:40>(v6632)
  t332 = extract<39:32>(v6632)
  t333 = extract<31:24>(v6632)
  t334 = extract<23:16>(v6632)
  t335 = extract<15:8>(v6632)
  t336 = extract<31:0>(v6668)
  t337 = (v6670 & 0x7f0f3a27)
  t338 = extract<63:56>(v7536)
  t339 = extract<55:48>(v7536)
  t340 = extract<47:40>(v7536)
  t341 = extract<39:32>(v7536)
  t342 = extract<31:24>(v7536)
  t343 = extract<23:16>(v7536)
  t344 = extract<15:8>(v7536)
  t345 = extract<63:56>(v7573)
  t346 = extract<55:48>(v7573)
  t347 = extract<47:40>(v7573)
  t348 = extract<39:32>(v7573)
  t349 = extract<31:24>(v7573)
  t350 = extract<23:16>(v7573)
  t351 = extract<15:8>(v7573)
  t352 = extract<63:56>(v7608)
  t353 = extract<55:48>(v7608)
  t354 = extract<47:40>(v7608)
  t355 = extract<39:32>(v7608)
  t356 = extract<31:24>(v7608)
  t357 = extract<23:16>(v7608)
  t358 = extract<15:8>(v7608)
  t359 = extract<63:56>(v7656)
  t360 = extract<55:48>(v7656)
  t361 = extract<47:40>(v7656)
  t362 = extract<39:32>(v7656)
  t363 = extract<31:24>(v7656)
  t364 = extract<23:16>(v7656)
  t365 = extract<15:8>(v7656)
  t366 = extract<31:0>(v7594)
  t367 = (v7692 & 0xca1714e)
  t368 = (v7695 + v7695)
  t369 = extract<31:0>((v7594 + v7712))
  t370 = (v7714 & 0x3fffffff)
  t371 = -(v7703)
  t372 = extract<31:0>((v7594 + v7728))
  t373 = (v7736 + 0x2ca1714e)
  t374 = (v7739 & 0x3fffffff)
  t375 = (extract<31:0>(v7767) & 0x299cdfc7)
  t376 = (v7719 - 0x2ca1714e)
  t377 = (v7748 - v7719)
  t378 = (extract<31:0>(v7758) + extract<31:0>(v7797))
  t379 = extract<31:0>((v7817 + v7825))
  t380 = (v7827 & 0x3fffffff)
  t381 = (v7827 - v7774)
  t382 = (v7840 - extract<31:0>(v7814))
  t383 = (0x3fffffff & v7849)
  t384 = (v7832 - 0x34ce6fe3)
  t385 = (v7816 & 0x3fffffff)
  t386 = (v7774 + extract<31:0>(v7814))
  t387 = -(v7936)
  t388 = (v7945 & 0x3fffffff)
  t389 = (v7858 - v7832)
  t390 = extract<63:56>(v7986)
  t391 = extract<55:48>(v7986)
  t392 = extract<47:40>(v7986)
  t393 = extract<39:32>(v7986)
  t394 = extract<31:24>(v7986)
  t395 = extract<23:16>(v7986)
  t396 = extract<15:8>(v7986)
  t397 = extract<63:56>(v7999)
  t398 = extract<55:48>(v7999)
  t399 = extract<47:40>(v7999)
  t400 = extract<39:32>(v7999)
  t401 = extract<31:24>(v7999)
  t402 = extract<23:16>(v7999)
  t403 = extract<15:8>(v7999)
  t404 = extract<63:56>(v8036)
  t405 = extract<55:48>(v8036)
  t406 = extract<47:40>(v8036)
  t407 = extract<39:32>(v8036)
  t408 = extract<31:24>(v8036)
  t409 = extract<23:16>(v8036)
  t410 = extract<15:8>(v8036)
  t411 = extract<63:56>(v7498)
  t412 = extract<55:48>(v7498)
  t413 = extract<47:40>(v7498)
  t414 = extract<39:32>(v7498)
  t415 = extract<31:24>(v7498)
  t416 = extract<23:16>(v7498)
  t417 = extract<15:8>(v7498)
  t418 = extract<63:56>(v8071)
  t419 = extract<55:48>(v8071)
  t420 = extract<47:40>(v8071)
  t421 = extract<39:32>(v8071)
  t422 = extract<31:24>(v8071)
  t423 = extract<23:16>(v8071)
  t424 = extract<15:8>(v8071)
  t425 = extract<63:56>(v8084)
  t426 = extract<55:48>(v8084)
  t427 = extract<47:40>(v8084)
  t428 = extract<39:32>(v8084)
  t429 = extract<31:24>(v8084)
  t430 = extract<23:16>(v8084)
  t431 = extract<15:8>(v8084)
  t432 = (((((((v7791 == 1) ? 0x1 : 0x0) & ((v7918 == 1) ? 0x1 : 0x0)) | ((v7905 == 1) ? 0x1 : 0x0)) + extract<7:0>(v7882)) - (((((~(v7972) & ~(v7976)) == 1) ? 0x1 : 0x0) | ((((~(v7808) & ~(v7812)) == 1) ? 0x1 : 0x0) & ((v7959 == 1) ? 0x1 : 0x0))) + (extract<7:0>(v7889) & 0x3))) + 0x1)
  t433 = zext<?>(v8148)
  t434 = extract<63:56>(v8772)
  t435 = extract<55:48>(v8772)
  t436 = extract<47:40>(v8772)
  t437 = extract<39:32>(v8772)
  t438 = extract<31:24>(v8772)
  t439 = extract<23:16>(v8772)
  t440 = extract<15:8>(v8772)
  t441 = extract<63:56>(v8770)
  t442 = extract<55:48>(v8770)
  t443 = extract<47:40>(v8770)
  t444 = extract<39:32>(v8770)
  t445 = extract<31:24>(v8770)
  t446 = extract<23:16>(v8770)
  t447 = extract<15:8>(v8770)
  t448 = extract<63:56>(v8756)
  t449 = extract<55:48>(v8756)
  t450 = extract<47:40>(v8756)
  t451 = extract<39:32>(v8756)
  t452 = extract<31:24>(v8756)
  t453 = extract<23:16>(v8756)
  t454 = extract<15:8>(v8756)
  t455 = extract<63:56>(v8788)
  t456 = extract<55:48>(v8788)
  t457 = extract<47:40>(v8788)
  t458 = extract<39:32>(v8788)
  t459 = extract<31:24>(v8788)
  t460 = extract<23:16>(v8788)
  t461 = extract<15:8>(v8788)
  t462 = extract<63:56>(v8778)
  t463 = extract<55:48>(v8778)
  t464 = extract<47:40>(v8778)
  t465 = extract<39:32>(v8778)
  t466 = extract<31:24>(v8778)
  t467 = extract<23:16>(v8778)
  t468 = extract<15:8>(v8778)
  t469 = extract<63:56>(v8786)
  t470 = extract<55:48>(v8786)
  t471 = extract<47:40>(v8786)
  t472 = extract<39:32>(v8786)
  t473 = extract<31:24>(v8786)
  t474 = extract<23:16>(v8786)
  t475 = extract<15:8>(v8786)
  t476 = (extract<31:0>(v8977) * 0xffffffab)
  t477 = extract<7:0>(v9020)
  t478 = (0x2 * extract<7:0>(v9020))
  t479 = (0x3 * extract<7:0>(v9020))
  t480 = (0x4 * extract<7:0>(v9020))
  t481 = (0x5 * extract<7:0>(v9020))
  t482 = (0x6 * extract<7:0>(v9020))
  t483 = (0x7 * extract<7:0>(v9020))
  t484 = (0x8 * extract<7:0>(v9020))
  t485 = (0x9 * extract<7:0>(v9020))
  t486 = (0xa * extract<7:0>(v9020))
  t487 = (0xb * extract<7:0>(v9020))
  t488 = (0xc * extract<7:0>(v9020))
  t489 = (0xd * extract<7:0>(v9020))
  t490 = (0xe * extract<7:0>(v9020))
  t491 = (0xf * extract<7:0>(v9020))
  t492 = (0x10 * extract<7:0>(v9020))
  t493 = (0x11 * extract<7:0>(v9020))
  t494 = (0x12 * extract<7:0>(v9020))
  t495 = (0x13 * extract<7:0>(v9020))
  t496 = (0x14 * extract<7:0>(v9020))
  t497 = (0x15 * extract<7:0>(v9020))
  t498 = (0x16 * extract<7:0>(v9020))
  t499 = (0x17 * extract<7:0>(v9020))
  t500 = (0x18 * extract<7:0>(v9020))
  t501 = (0x19 * extract<7:0>(v9020))
  t502 = (0x1a * extract<7:0>(v9020))
  t503 = (0x1b * extract<7:0>(v9020))
  t504 = (0x1c * extract<7:0>(v9020))
  t505 = (0x1d * extract<7:0>(v9020))
  t506 = (0x1e * extract<7:0>(v9020))
  t507 = (0x1f * extract<7:0>(v9020))
  t508 = (0x20 * extract<7:0>(v9020))
  t509 = (0x21 * extract<7:0>(v9020))
  t510 = (0x22 * extract<7:0>(v9020))
  t511 = (0x23 * extract<7:0>(v9020))
  t512 = (0x24 * extract<7:0>(v9020))
  t513 = (0x25 * extract<7:0>(v9020))
  t514 = (0x26 * extract<7:0>(v9020))
  t515 = (0x27 * extract<7:0>(v9020))
  t516 = (0x28 * extract<7:0>(v9020))
  t517 = (0x29 * extract<7:0>(v9020))
  t518 = (0x2a * extract<7:0>(v9020))
  t519 = (0x2b * extract<7:0>(v9020))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1401dd7e7: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141c7b300: mov rbp, rsp
    rbp = v2770;

    // 0x141c7b30a: mov rdi, qword ptr [r12 + 0xa8]
    rdi = v2315;

    // 0x141c7b312: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x141c7b339: mov rsi, rdx
    rsi = v2822;

    // 0x141c7b340: mov r11, qword ptr [r12 + 0xf0]
    r11 = v2406;

    // 0x141c7b37c: or r10, rsi
    r10 = v2881;

    // 0x141c7b386: mov rax, r8
    rax = v2903;

    // 0x141c7b399: imul rcx, r10
    rcx = v2923;

    // 0x141c7b3aa: mov rcx, r11
    rcx = v2837;

    // 0x141c7b3bb: mov rax, rcx
    rax = v2964;

    // 0x141c7b3c1: mov rsi, rax
    rsi = v2975;

    // 0x141c7b3cb: add rcx, rdx
    rcx = v2976;

    // 0x141c7b3e8: add rax, rsi
    rax = v2980;

    // 0x141c7b3fb: add rsi, rsi
    rsi = v3028;

    // 0x141c7b408: add rcx, rax
    rcx = v3043;

    // 0x141c7b40b: mov r14, rcx
    r14 = v3045;

    // 0x141c7b40e: sub rcx, rsi
    rcx = v3045;

    // 0x141c7b41b: mov rsi, rax
    rsi = v3010;

    // 0x141c7b432: mov r11, rcx
    r11 = v3055;

    // 0x141c7b48d: mov rax, r14
    rax = v3188;

    // 0x141c7b4b1: mov r14, qword ptr [r12 + 0xc0]
    r14 = v2390;

    // 0x141c7b4ed: mov rbx, rsi
    rbx = v3348;

    // 0x141c7b4f7: mov rcx, rbx
    rcx = v3366;

    // 0x141c7b4fe: mov r11, rbx
    r11 = v3366;

    // 0x141c7b519: mov r14, rsi
    r14 = v3348;

    // 0x141c7b523: mov rcx, r14
    rcx = v3417;

    // 0x141c7b52a: mov rdx, r14
    rdx = v3417;

    // 0x141c7b548: mov r14, rsi
    r14 = v3348;

    // 0x141c7b552: mov rcx, r14
    rcx = v3475;

    // 0x141c7b559: mov r15, r14
    r15 = v3475;

    // 0x141c7b5a0: mov rcx, rsi
    rcx = v3565;

    // 0x141c7b5a7: mov r14, rsi
    r14 = v3565;

    // 0x141c7b5cb: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x141c7b5d6: mov rcx, qword ptr [r12 + 8]
    rcx = v2048;

    // 0x141c7b5df: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2054;

    // 0x141c7b5eb: mov r15, qword ptr [r12 + 0x88]
    r15 = v2058;

    // 0x141c7b5f3: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x141c7b602: mov rcx, qword ptr [r12 + 0x150]
    rcx = v2403;

    // 0x141c7b611: mov rsi, qword ptr [r12 + 0x158]
    rsi = v2059;

    // 0x141c7b620: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x141c7b62c: mov rbx, qword ptr [r12 + 0x30]
    rbx = v2050;

    // 0x141c7b650: mov rsi, r8
    rsi = v2903;

    // 0x141c7b663: imul r9, r10
    r9 = v3760;

    // 0x141c7b684: mov r14, qword ptr [rbp - 0x60]
    r14 = v3276;

    // 0x141c7b6a9: mov rsi, r8
    rsi = v2903;

    // 0x141c7b6bc: imul r9, r10
    r9 = v3851;

    // 0x141c7b703: mov rax, qword ptr [rbp - 0xa0]
    rax = v3228;

    // 0x141c7b70a: sub rax, r11
    rax = v3952;

    // 0x141c7b714: add rbx, rax
    rbx = t1;

    // 0x141c7b755: add r10, rax
    r10 = v3994;

    // 0x141c7b775: mov rsi, qword ptr [rbp - 0x10]
    rsi = v2856;

    // 0x141c7b78d: sub rax, rcx
    rax = v4103;

    // 0x141c7b7a0: add r10, rcx
    r10 = v4129;

    // 0x141c7b7a3: mov r11, qword ptr [rbp - 8]
    r11 = v2822;

    // 0x141c7b7ab: add r10, rdx
    r10 = v4137;

    // 0x141c7b7ef: sub rax, rdx
    rax = v4216;

    // 0x141c7b802: add rcx, rdx
    rcx = v4242;

    // 0x141c7b816: add rax, r8
    rax = v4260;

    // 0x141c7b89c: mov rax, rdi
    rax = v4412;

    // 0x141c7b8a9: mov r13, r15
    r13 = v3668;

    // 0x141c7b8ac: mov r9, r15
    r9 = v3668;

    // 0x141c7b8af: xor r9, rdi
    r9 = t2;

    // 0x141c7b8b2: imul r9, rdi
    r9 = t3;

    // 0x141c7b8b6: mov rcx, r9
    rcx = v4435;

    // 0x141c7b8b9: shr rcx, 0x3c
    rcx = t4;

    // 0x141c7b8bd: mov r8, r9
    r8 = v4435;

    // 0x141c7b8c0: shr r8, 0x20
    r8 = t5;

    // 0x141c7b8c4: shr r8, cl
    r8 = t6;

    // 0x141c7b8c7: xor r8, r9
    r8 = t7;

    // 0x141c7b8d4: xor r15, rbx
    r15 = t8;

    // 0x141c7b8d7: imul r15, rbx
    r15 = t9;

    // 0x141c7b8db: mov rcx, r15
    rcx = v4480;

    // 0x141c7b8de: shr rcx, 0x3c
    rcx = t10;

    // 0x141c7b8e2: mov r9, r15
    r9 = v4480;

    // 0x141c7b8e5: shr r9, 0x20
    r9 = t11;

    // 0x141c7b8e9: shr r9, cl
    r9 = t12;

    // 0x141c7b8ec: imul r8, rdi
    r8 = t13;

    // 0x141c7b8f0: xor r9, r15
    r9 = t14;

    // 0x141c7b8f3: imul r9, rbx
    r9 = t15;

    // 0x141c7b8f7: xor r9, r8
    r9 = t16;

    // 0x141c7b904: mov r15, r13
    r15 = v4424;

    // 0x141c7b907: xor r15, rbx
    r15 = t17;

    // 0x141c7b90a: imul r15, rbx
    r15 = t18;

    // 0x141c7b90e: mov rcx, r15
    rcx = v4542;

    // 0x141c7b911: shr rcx, 0x3c
    rcx = t19;

    // 0x141c7b91c: mov r12, r15
    r12 = v4542;

    // 0x141c7b91f: shr r12, 0x20
    r12 = t20;

    // 0x141c7b923: shr r12, cl
    r12 = t21;

    // 0x141c7b930: add r11, r9
    r11 = t22;

    // 0x141c7b933: xor r12, r15
    r12 = t23;

    // 0x141c7b936: imul r12, rbx
    r12 = t24;

    // 0x141c7b93a: xor r12, r8
    r12 = t25;

    // 0x141c7b947: xor r9, r12
    r9 = t26;

    // 0x141c7b954: mov r15, r13
    r15 = v4424;

    // 0x141c7b95b: xor r15, rbx
    r15 = t27;

    // 0x141c7b95e: imul r15, rbx
    r15 = t28;

    // 0x141c7b962: mov rcx, r15
    rcx = v4641;

    // 0x141c7b965: shr rcx, 0x3c
    rcx = t29;

    // 0x141c7b969: mov r12, r15
    r12 = v4641;

    // 0x141c7b96c: shr r12, 0x20
    r12 = t30;

    // 0x141c7b970: shr r12, cl
    r12 = t31;

    // 0x141c7b973: xor r12, r15
    r12 = t32;

    // 0x141c7b976: imul r12, rbx
    r12 = t33;

    // 0x141c7b97a: xor r12, r8
    r12 = t34;

    // 0x141c7b987: xor rcx, r12
    rcx = t35;

    // 0x141c7b98a: mov rdi, qword ptr [rbp - 8]
    rdi = v2822;

    // 0x141c7b9b3: or rcx, r9
    rcx = t36;

    // 0x141c7b9b6: sete bl
    rbx = t37;

    // 0x141c7b9c3: mov r15, r13
    r15 = v4424;

    // 0x141c7b9c6: xor r15, r9
    r15 = t38;

    // 0x141c7b9c9: imul r15, r9
    r15 = t39;

    // 0x141c7b9cd: mov rcx, r15
    rcx = v4786;

    // 0x141c7b9d0: shr rcx, 0x3c
    rcx = t40;

    // 0x141c7b9d4: mov r12, r15
    r12 = v4786;

    // 0x141c7b9d7: shr r12, 0x20
    r12 = t41;

    // 0x141c7b9db: shr r12, cl
    r12 = t42;

    // 0x141c7b9de: xor r12, r15
    r12 = t43;

    // 0x141c7b9e1: imul r12, r9
    r12 = t44;

    // 0x141c7b9e5: xor r12, r8
    r12 = t45;

    // 0x141c7b9fa: sete al
    rax = t46;

    // 0x141c7b9fd: and eax, ebx
    rax = t47;

    // 0x141c7ba10: mov rdi, qword ptr [rbp - 0x88]
    rdi = v2837;

    // 0x141c7ba17: mov r8, rdi
    r8 = v4868;

    // 0x141c7ba1a: xor r8, rbx
    r8 = v4866;

    // 0x141c7ba21: mov rcx, r8
    rcx = v4879;

    // 0x141c7ba28: mov r9, r8
    r9 = v4879;

    // 0x141c7ba3f: mov r12, rdi
    r12 = v4868;

    // 0x141c7ba42: xor r12, r15
    r12 = v4915;

    // 0x141c7ba49: mov rcx, r12
    rcx = v4926;

    // 0x141c7ba50: mov r8, r12
    r8 = v4926;

    // 0x141c7ba72: mov r15, rdi
    r15 = v4868;

    // 0x141c7ba75: xor r15, rbx
    r15 = v4977;

    // 0x141c7ba7c: mov rcx, r15
    rcx = v4988;

    // 0x141c7ba83: mov r12, r15
    r12 = v4988;

    // 0x141c7bab1: imul r11, rax
    r11 = t48;

    // 0x141c7bab5: mov r14, qword ptr [rbp - 0x40]
    r14 = v2794;

    // 0x141c7babc: mov rdx, qword ptr [rbp - 0x20]
    rdx = v4018;

    // 0x141c7bad0: sub r9, r11
    r9 = t49;

    // 0x141c7bae7: mov r12, rdi
    r12 = v4868;

    // 0x141c7baea: xor r12, r15
    r12 = v5104;

    // 0x141c7baf1: mov rcx, r12
    rcx = v5115;

    // 0x141c7baf8: mov r13, r12
    r13 = v5115;

    // 0x141c7bb0c: mov rax, qword ptr [rbp - 0x18]
    rax = v4272;

    // 0x141c7bb3a: mov rdx, rcx
    rdx = v5200;

    // 0x141c7bb4b: mov rsi, rdi
    rsi = v4868;

    // 0x141c7bb4e: xor rsi, rax
    rsi = v5220;

    // 0x141c7bb55: mov rcx, rsi
    rcx = v5231;

    // 0x141c7bb5c: mov r10, rsi
    r10 = v5231;

    // 0x141c7bb77: add r9, r11
    r9 = v5053;

    // 0x141c7bb7a: mov rcx, r10
    rcx = v5271;

    // 0x141c7bb7d: sub rcx, r9
    rcx = t50;

    // 0x141c7bb8a: add r15, rcx
    r15 = t51;

    // 0x141c7bb9b: mov rdx, rdi
    rdx = v4868;

    // 0x141c7bb9e: mov r8, rdi
    r8 = v4868;

    // 0x141c7bba1: xor r8, rsi
    r8 = v5321;

    // 0x141c7bba8: mov rcx, r8
    rcx = v5334;

    // 0x141c7bbaf: mov rdi, r8
    rdi = v5334;

    // 0x141c7bbb9: add r15, r9
    r15 = v5289;

    // 0x141c7bbcd: mov r8, rdx
    r8 = v5323;

    // 0x141c7bbd0: xor r8, rsi
    r8 = v5382;

    // 0x141c7bbd7: mov rcx, r8
    rcx = v5393;

    // 0x141c7bbde: mov r9, r8
    r9 = v5393;

    // 0x141c7bbe5: shr r9, cl
    r9 = v5408;

    // 0x141c7bc09: mov r9, rdx
    r9 = v5323;

    // 0x141c7bc0c: mov rax, rdx
    rax = v5323;

    // 0x141c7bc0f: xor r9, rsi
    r9 = v5449;

    // 0x141c7bc16: mov rcx, r9
    rcx = v5462;

    // 0x141c7bc1d: mov r10, r9
    r10 = v5462;

    // 0x141c7bc3e: mov r12, r14
    r12 = v5057;

    // 0x141c7bc44: mov r9, qword ptr [rbp - 0x10]
    r9 = v2856;

    // 0x141c7bc55: sub rsi, r15
    rsi = t52;

    // 0x141c7bc76: mov r9, rax
    r9 = v5453;

    // 0x141c7bc79: xor r9, r8
    r9 = v5574;

    // 0x141c7bc80: mov rcx, r9
    rcx = v5585;

    // 0x141c7bc87: mov r10, r9
    r10 = v5585;

    // 0x141c7bcb5: mov r14, rdx
    r14 = v5648;

    // 0x141c7bcc6: mov r9, rax
    r9 = v5453;

    // 0x141c7bcc9: xor r9, r8
    r9 = v5668;

    // 0x141c7bcd0: mov rcx, r9
    rcx = v5679;

    // 0x141c7bcd7: mov rdx, r9
    rdx = v5679;

    // 0x141c7bcf2: mov rcx, rdx
    rcx = v5719;

    // 0x141c7bcf5: sub rcx, r15
    rcx = t53;

    // 0x141c7bcf8: sub rcx, rsi
    rcx = v5739;

    // 0x141c7bd05: add rdi, rcx
    rdi = t54;

    // 0x141c7bd0c: mov rax, qword ptr [rbp - 0x30]
    rax = v4699;

    // 0x141c7bd10: mov rdx, qword ptr [rax + rcx]
    rdx = v3898;

    // 0x141c7bd18: mov rax, qword ptr [rbp - 0x28]
    rax = v4714;

    // 0x141c7bd1c: mov rdx, qword ptr [rax + rcx]
    rdx = v3898;

    // 0x141c7bd24: mov rax, qword ptr [rbp - 0x48]
    rax = v4729;

    // 0x141c7bd28: mov rax, qword ptr [rax + rcx]
    rax = v3898;

    // 0x141c7bd36: mov r9, rax
    r9 = v5799;

    // 0x141c7bd40: mov rcx, r9
    rcx = v5812;

    // 0x141c7bd47: mov rdx, r9
    rdx = v5812;

    // 0x141c7bd5e: mov r11, rax
    r11 = v5799;

    // 0x141c7bd68: mov rcx, r11
    rcx = v5859;

    // 0x141c7bd6f: mov r9, r11
    r9 = v5859;

    // 0x141c7bd91: mov r10, rax
    r10 = v5799;

    // 0x141c7bd9b: mov rcx, r10
    rcx = v5921;

    // 0x141c7bda2: mov r11, r10
    r11 = v5921;

    // 0x141c7bdd7: mov r10, qword ptr [rbp - 8]
    r10 = v2822;

    // 0x141c7bde2: add r14, r15
    r14 = v5363;

    // 0x141c7bdef: sub r8, r14
    r8 = t55;

    // 0x141c7be0d: mov r10, rax
    r10 = v5799;

    // 0x141c7be1b: mov rcx, r10
    rcx = v6065;

    // 0x141c7be22: mov r11, r10
    r11 = v6065;

    // 0x141c7be53: mov r11, r9
    r11 = v6128;

    // 0x141c7be67: mov rcx, rax
    rcx = v6146;

    // 0x141c7be6e: mov rbx, rax
    rbx = v6146;

    // 0x141c7be86: mov rcx, rbx
    rcx = v6186;

    // 0x141c7be89: sub rcx, r15
    rcx = t56;

    // 0x141c7be8c: sub rcx, rsi
    rcx = v6206;

    // 0x141c7be8f: sub rcx, rdi
    rcx = v6214;

    // 0x141c7be92: sub rcx, r8
    rcx = v6222;

    // 0x141c7be9f: add rax, rcx
    rax = t57;

    // 0x141c7bea2: add r14, qword ptr [rbp - 0xa8]
    r14 = t58;

    // 0x141c7bea9: add r14, r8
    r14 = v6248;

    // 0x141c7bec1: add r14, rcx
    r14 = t59;

    // 0x141c7bec4: add r14, rax
    r14 = v6281;

    // 0x141c7bed8: mov rdi, qword ptr [rbp - 0x80]
    rdi = v4424;

    // 0x141c7bedc: and rcx, rdi
    rcx = t60;

    // 0x141c7bedf: add rcx, rcx
    rcx = t61;

    // 0x141c7beec: add rax, rdi
    rax = t62;

    // 0x141c7beef: mov rdx, rax
    rdx = v6329;

    // 0x141c7bef2: sub rax, rcx
    rax = t63;

    // 0x141c7bef5: mov rsi, rdi
    rsi = v6310;

    // 0x141c7bf02: and rsi, r9
    rsi = t64;

    // 0x141c7bf05: and rdx, r9
    rdx = t65;

    // 0x141c7bf08: mov rcx, rdi
    rcx = v6310;

    // 0x141c7bf0b: shr rcx, 0x25
    rcx = t66;

    // 0x141c7bf0f: shr rdi, 0x24
    rdi = t67;

    // 0x141c7bf13: and edi, 0x2acc06f
    rdi = t68;

    // 0x141c7bf1c: adc ecx, 0
    rcx = t69;

    // 0x141c7bf1f: and rax, r9
    rax = t70;

    // 0x141c7bf25: sbb ecx, edi
    rcx = t71;

    // 0x141c7bf27: add ecx, 0x5566037
    rcx = t72;

    // 0x141c7bf2d: shl rcx, 0x25
    rcx = t73;

    // 0x141c7bf31: or rcx, rax
    rcx = t74;

    // 0x141c7bf34: mov r9, r12
    r9 = v5518;

    // 0x141c7bf40: mov rsi, qword ptr [rbp - 0x38]
    rsi = v3642;

    // 0x141c7bf44: mov r8, rsi
    r8 = v6472;

    // 0x141c7bf4e: and rsi, rax
    rsi = t75;

    // 0x141c7bf54: or rdx, rsi
    rdx = t76;

    // 0x141c7bf57: mov rdi, qword ptr [rbp - 0x20]
    rdi = v5200;

    // 0x141c7bf5b: mov r10, qword ptr [rbp - 0x78]
    r10 = v5063;

    // 0x141c7bf5f: or rdi, r10
    rdi = v6496;

    // 0x141c7bf62: sub r8, rcx
    r8 = t77;

    // 0x141c7bf65: mov rsi, rdi
    rsi = v6498;

    // 0x141c7bf70: sub rdx, rcx
    rdx = t78;

    // 0x141c7bf73: add rcx, rsi
    rcx = v6446;

    // 0x141c7bf76: sub rdx, rsi
    rdx = v6530;

    // 0x141c7bf79: sub r8, rsi
    r8 = v6505;

    // 0x141c7bf7c: mov r12, qword ptr [rbp - 0x18]
    r12 = v5541;

    // 0x141c7bf84: add rcx, rdx
    rcx = v6538;

    // 0x141c7bf87: mov rsi, r8
    rsi = v6554;

    // 0x141c7bf8a: sub rsi, rdx
    rsi = v6576;

    // 0x141c7bf8d: or r13, r11
    r13 = v6135;

    // 0x141c7bf94: mov rdx, r13
    rdx = v6586;

    // 0x141c7bf97: mov r13, qword ptr [rbp - 0x70]
    r13 = v5648;

    // 0x141c7bf9b: or rdx, r13
    rdx = v6606;

    // 0x141c7bfa2: mov r8, rdx
    r8 = v6608;

    // 0x141c7bfac: add rsi, rcx
    rsi = v6568;

    // 0x141c7bfc5: mov r14, qword ptr [rbp - 0x90]
    r14 = v3683;

    // 0x141c7bfcc: mov edx, r14d
    rdx = t79;

    // 0x141c7bfcf: and edx, ecx
    rdx = t80;

    // 0x141c7bfd1: add rdx, qword ptr [rbp - 0xd8]
    rdx = t81;

    // 0x141c7bfd8: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v3973;

    // 0x141c7bfdf: mov rcx, rsi
    rcx = v6689;

    // 0x141c7bfe6: sub rdx, rcx
    rdx = v6681;

    // 0x141c7bfe9: sub rsi, rcx
    rsi = v6689;

    // 0x141c7bfec: mov rdi, rsi
    rdi = v6705;

    // 0x141c7bfef: mov rsi, qword ptr [rbp - 0x50]
    rsi = v3937;

    // 0x141c7bff3: add rsi, qword ptr [rbp - 0x98]
    rsi = v3188;

    // 0x141c7bffa: add rsi, rcx
    rsi = v6717;

    // 0x141c7c001: mov rcx, rdi
    rcx = v6713;

    // 0x141c7c004: sub rcx, rdx
    rcx = v6737;

    // 0x141c7c007: add rsi, rdx
    rsi = v6725;

    // 0x141c7c00e: add rsi, rcx
    rsi = v6747;

    // 0x141c7c01f: mov r15, qword ptr [rbp - 0x88]
    r15 = v2837;

    // 0x141c7c026: mov rdi, r15
    rdi = v6780;

    // 0x141c7c029: xor rdi, rsi
    rdi = v6778;

    // 0x141c7c030: mov rcx, rdi
    rcx = v6791;

    // 0x141c7c037: mov rdx, rdi
    rdx = v6791;

    // 0x141c7c04e: mov r9, r15
    r9 = v6780;

    // 0x141c7c051: xor r9, r8
    r9 = v6827;

    // 0x141c7c058: mov rcx, r9
    rcx = v6838;

    // 0x141c7c05f: mov rdi, r9
    rdi = v6838;

    // 0x141c7c081: mov r8, r15
    r8 = v6780;

    // 0x141c7c084: xor r8, rsi
    r8 = v6889;

    // 0x141c7c08b: mov rcx, r8
    rcx = v6900;

    // 0x141c7c092: mov r9, r8
    r9 = v6900;

    // 0x141c7c0c0: or rsi, rcx
    rsi = v6931;

    // 0x141c7c0cd: mov r8, r15
    r8 = v6780;

    // 0x141c7c0d0: xor r8, rdi
    r8 = v6972;

    // 0x141c7c0d7: mov rcx, r8
    rcx = v6983;

    // 0x141c7c0de: mov r9, r8
    r9 = v6983;

    // 0x141c7c101: or rcx, rsi
    rcx = v6965;

    // 0x141c7c107: mov rdi, qword ptr [rbp - 0xf8]
    rdi = v3655;

    // 0x141c7c10e: and rax, rdi
    rax = t82;

    // 0x141c7c111: or rdx, rax
    rdx = v7057;

    // 0x141c7c12f: imul r11, rdx
    r11 = t83;

    // 0x141c7c13d: imul rax, rdx
    rax = t84;

    // 0x141c7c141: add r11, rcx
    r11 = v7083;

    // 0x141c7c148: add rax, rcx
    rax = v7089;

    // 0x141c7c14b: sub rax, r11
    rax = v7105;

    // 0x141c7c14e: mov rbx, qword ptr [rbp - 0x20]
    rbx = v5200;

    // 0x141c7c156: mov r8, r13
    r8 = v6606;

    // 0x141c7c159: mov rdx, r13
    rdx = v6606;

    // 0x141c7c15c: or rdx, r12
    rdx = v6562;

    // 0x141c7c15f: lea rsi, [rcx + rdi]
    rsi = v7055;

    // 0x141c7c163: sub rsi, r11
    rsi = v7138;

    // 0x141c7c166: sub rsi, rax
    rsi = v7140;

    // 0x141c7c177: imul rdx, rdi
    rdx = t85;

    // 0x141c7c17b: add rdx, rcx
    rdx = v7162;

    // 0x141c7c17e: sub rdx, r11
    rdx = v7166;

    // 0x141c7c181: add r11, qword ptr [rbp - 0x128]
    r11 = v3249;

    // 0x141c7c188: sub rdx, rax
    rdx = v7174;

    // 0x141c7c18b: add r11, rax
    r11 = v7123;

    // 0x141c7c18e: sub rdx, rsi
    rdx = v7190;

    // 0x141c7c191: add r11, rsi
    r11 = v7156;

    // 0x141c7c194: mov rdi, qword ptr [rbp - 0x38]
    rdi = v6586;

    // 0x141c7c19c: add r11, rdx
    r11 = v7224;

    // 0x141c7c19f: mov rcx, qword ptr [rbp - 0x40]
    rcx = v2794;

    // 0x141c7c1af: or r13, qword ptr [rbp - 0x138]
    r13 = v2881;

    // 0x141c7c1bc: mov rdx, r14
    rdx = v6668;

    // 0x141c7c1bf: shr rdx, cl
    rdx = t86;

    // 0x141c7c1c2: mov rax, qword ptr [rbp - 0x118]
    rax = v3670;

    // 0x141c7c1c9: sub rax, rdx
    rax = t87;

    // 0x141c7c1cc: or r13, r8
    r13 = v7251;

    // 0x141c7c1cf: mov r14, r8
    r14 = v7127;

    // 0x141c7c1d2: mov r12, rdi
    r12 = v7222;

    // 0x141c7c1d5: or r12, r13
    r12 = v7292;

    // 0x141c7c1d8: imul r12, rax
    r12 = v7284;

    // 0x141c7c1f8: mov rcx, r15
    rcx = v6780;

    // 0x141c7c1fb: mov r8, qword ptr [rbp - 0x98]
    r8 = v3188;

    // 0x141c7c205: mov rsi, rcx
    rsi = v7330;

    // 0x141c7c20c: mov r10, qword ptr [rbp - 0xa0]
    r10 = v3228;

    // 0x141c7c213: sub r10, rsi
    r10 = v7344;

    // 0x141c7c216: add rax, r10
    rax = v7346;

    // 0x141c7c21d: add rsi, rax
    rsi = v7362;

    // 0x141c7c220: add r8, rsi
    r8 = v7328;

    // 0x141c7c223: sub rcx, rsi
    rcx = v7330;

    // 0x141c7c226: mov rsi, qword ptr [rbp - 0x110]
    rsi = v3898;

    // 0x141c7c230: add r9, r10
    r9 = v7346;

    // 0x141c7c233: sub rsi, rax
    rsi = v7392;

    // 0x141c7c236: sub r9, rax
    r9 = v7400;

    // 0x141c7c23e: add r8, rsi
    r8 = v7374;

    // 0x141c7c241: sub rcx, rsi
    rcx = v7382;

    // 0x141c7c244: sub r9, rsi
    r9 = v7416;

    // 0x141c7c24b: add r8, rcx
    r8 = v7428;

    // 0x141c7c24e: sub r9, rcx
    r9 = v7444;

    // 0x141c7c255: add r9, r8
    r9 = v7456;

    // 0x141c7c258: mov rcx, qword ptr [rbp - 0x90]
    rcx = v3683;

    // 0x141c7c25f: sub rcx, rdx
    rcx = t88;

    // 0x141c7c262: imul rcx, r13
    rcx = v7486;

    // 0x141c7c266: add r12, rdx
    r12 = t89;

    // 0x141c7c269: mov rsi, qword ptr [rbp - 0x30]
    rsi = v5769;

    // 0x141c7c26d: sub rsi, rdx
    rsi = t90;

    // 0x141c7c270: sub rsi, rcx
    rsi = t91;

    // 0x141c7c277: add rsi, rcx
    rsi = v7494;

    // 0x141c7c27a: add rsi, rdx
    rsi = t92;

    // 0x141c7c281: mov rax, qword ptr [rbp - 0x130]
    rax = v3696;

    // 0x141c7c288: mov rcx, qword ptr [rbp - 0x10]
    rcx = v5784;

    // 0x141c7c28c: sub rcx, rax
    rcx = t93;

    // 0x141c7c28f: mov rdx, rdi
    rdx = v7222;

    // 0x141c7c296: add rcx, rax
    rcx = v7555;

    // 0x141c7c29d: mov rax, qword ptr [rbp - 0x28]
    rax = v5799;

    // 0x141c7c2a1: mov rdi, qword ptr [rbp - 0x80]
    rdi = v4424;

    // 0x141c7c2a5: sub rax, rdi
    rax = t94;

    // 0x141c7c2ac: add rax, rdi
    rax = v7594;

    // 0x141c7c2c5: mov rax, qword ptr [rbp - 0x58]
    rax = v3709;

    // 0x141c7c2c9: sub rax, r13
    rax = t95;

    // 0x141c7c2d6: add rax, rcx
    rax = t96;

    // 0x141c7c2dd: mov rcx, qword ptr [rbp - 8]
    rcx = v6498;

    // 0x141c7c2e9: mov eax, edi
    rax = t97;

    // 0x141c7c2eb: and eax, 0xca1714e
    rax = t98;

    // 0x141c7c2f0: add eax, eax
    rax = t99;

    // 0x141c7c2f7: lea ebx, [rdi + rsi]
    rbx = t100;

    // 0x141c7c300: and ebx, r8d
    rbx = t101;

    // 0x141c7c303: neg eax
    rax = t102;

    // 0x141c7c305: lea r14d, [rdi + rax]
    r14 = t103;

    // 0x141c7c309: add r14d, 0x2ca1714e
    r14 = t104;

    // 0x141c7c310: and r14d, r8d
    r14 = t105;

    // 0x141c7c313: mov rcx, rdi
    rcx = v7594;

    // 0x141c7c316: shr rcx, 0x1e
    rcx = t106;

    // 0x141c7c31a: mov rax, rdi
    rax = v7594;

    // 0x141c7c31d: shr rax, 0x1d
    rax = t107;

    // 0x141c7c321: and eax, 0x299cdfc7
    rax = t108;

    // 0x141c7c32a: setb dl
    rdx = t109;

    // 0x141c7c332: seta sil
    rsi = t110;

    // 0x141c7c336: add ecx, edx
    rcx = t111;

    // 0x141c7c33e: lea r10d, [rcx + r15]
    r10 = t112;

    // 0x141c7c342: mov ebx, r10d
    rbx = t112;

    // 0x141c7c345: and ebx, r8d
    rbx = t113;

    // 0x141c7c348: sub r10d, eax
    r10 = t114;

    // 0x141c7c34b: sub r10d, esi
    r10 = t115;

    // 0x141c7c34e: and r8d, r10d
    r8 = t116;

    // 0x141c7c351: shl r10, 0x1e
    r10 = t117;

    // 0x141c7c355: or r14, r10
    r14 = t118;

    // 0x141c7c358: mov r10, rdi
    r10 = v7594;

    // 0x141c7c35b: shr r10, 0x3c
    r10 = t119;

    // 0x141c7c35f: shr rdi, 0x3b
    rdi = t120;

    // 0x141c7c363: and dil, 3
    rdi = t121;

    // 0x141c7c36a: setb r15b
    r15 = t122;

    // 0x141c7c374: sete cl
    rcx = t123;

    // 0x141c7c377: and dl, cl
    rdx = t124;

    // 0x141c7c379: or dl, r15b
    rdx = t125;

    // 0x141c7c37c: add eax, esi
    rax = t126;

    // 0x141c7c37e: neg eax
    rax = t127;

    // 0x141c7c385: sete al
    rax = t128;

    // 0x141c7c388: and sil, al
    rsi = t129;

    // 0x141c7c38e: mov rax, qword ptr [rbp - 0xf0]
    rax = v4744;

    // 0x141c7c399: mov rax, qword ptr [rax + rcx]
    rax = v3898;

    // 0x141c7c39d: mov rcx, qword ptr [rbp - 0x108]
    rcx = v2673;

    // 0x141c7c3a4: mov rbx, qword ptr [rbp - 0xc0]
    rbx = v6289;

    // 0x141c7c3ae: mov r8, qword ptr [rbp - 0xb0]
    r8 = v6632;

    // 0x141c7c3b9: mov r8, qword ptr [rbp - 0x50]
    r8 = v6759;

    // 0x141c7c3c5: mov r8, qword ptr [rbp - 0x28]
    r8 = v7608;

    // 0x141c7c3de: mov r8, qword ptr [rbp - 0x30]
    r8 = v7536;

    // 0x141c7c3e9: mov r8, qword ptr [rbp - 0x10]
    r8 = v7573;

    // 0x141c7c3f4: mov r12, rcx
    r12 = v7984;

    // 0x141c7c3f7: seta cl
    rcx = t130;

    // 0x141c7c3fa: or cl, sil
    rcx = t131;

    // 0x141c7c3fd: add cl, dil
    rcx = t132;

    // 0x141c7c400: add dl, r10b
    rdx = t133;

    // 0x141c7c40d: and rsi, r14
    rsi = t134;

    // 0x141c7c410: sub dl, cl
    rdx = t135;

    // 0x141c7c412: inc dl
    rdx = t136;

    // 0x141c7c414: movzx ecx, dl
    rcx = t137;

    // 0x141c7c417: shl rcx, 0x3c
    rcx = t138;

    // 0x141c7c41b: sub rsi, r13
    rsi = t139;

    // 0x141c7c41e: add rsi, rcx
    rsi = t140;

    // 0x141c7c421: mov rdi, qword ptr [rbp - 8]
    rdi = v7677;

    // 0x141c7c425: sub rsi, rdi
    rsi = v8167;

    // 0x141c7c432: add rsi, rcx
    rsi = t141;

    // 0x141c7c435: mov r11, qword ptr [rbp - 0x18]
    r11 = v5541;

    // 0x141c7c43d: mov rcx, qword ptr [rbp - 0x58]
    rcx = v7656;

    // 0x141c7c441: sub rcx, rdi
    rcx = v8201;

    // 0x141c7c444: sub rcx, rsi
    rcx = v8203;

    // 0x141c7c44f: mov rdx, rcx
    rdx = v8219;

    // 0x141c7c452: add rdi, r13
    rdi = v7636;

    // 0x141c7c455: add rdi, rsi
    rdi = v8225;

    // 0x141c7c465: add rcx, rdx
    rcx = v8243;

    // 0x141c7c47a: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v3629;

    // 0x141c7c48b: mov r8, qword ptr [rbp - 0x20]
    r8 = v5200;

    // 0x141c7c493: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v5719;

    // 0x141c7c49d: sub rdx, rcx
    rdx = v8298;

    // 0x141c7c4a0: mov rsi, rdx
    rsi = v8306;

    // 0x141c7c4b0: mov r14, qword ptr [rbp - 0x70]
    r14 = v5648;

    // 0x141c7c4b8: sub rax, rcx
    rax = v7982;

    // 0x141c7c4bb: sub rax, rdx
    rax = v8332;

    // 0x141c7c4cb: add rdx, rcx
    rdx = v8292;

    // 0x141c7c4d8: add rax, rdx
    rax = v8366;

    // 0x141c7c4db: mov r15, qword ptr [rbp - 0x38]
    r15 = v6586;

    // 0x141c7c4e3: add rax, rsi
    rax = v8368;

    // 0x141c7c51d: add rax, rcx
    rax = v8434;

    // 0x141c7c53e: mov r9, qword ptr [rbp - 0x60]
    r9 = v3276;

    // 0x141c7c552: add rcx, rax
    rcx = v8487;

    // 0x141c7c56e: mov rcx, qword ptr [rbp - 0x100]
    rcx = v4848;

    // 0x141c7c575: imul r10, rcx
    r10 = t142;

    // 0x141c7c583: add rax, r10
    rax = t143;

    // 0x141c7c58b: sub r10, rax
    r10 = v8526;

    // 0x141c7c598: add rdx, r10
    rdx = t144;

    // 0x141c7c59b: add rdx, 0x2eb02
    rdx = t145;

    // 0x141c7c5b0: imul rcx, rsi
    rcx = t146;

    // 0x141c7c5b4: sub r10, rdx
    r10 = v8544;

    // 0x141c7c5b7: add rsi, r10
    rsi = t147;

    // 0x141c7c5be: sub r10, rsi
    r10 = v8580;

    // 0x141c7c5cb: add rdi, r10
    rdi = t148;

    // 0x141c7c5d2: sub r10, rdi
    r10 = v8600;

    // 0x141c7c5df: add r8, r10
    r8 = t149;

    // 0x141c7c5e6: add rcx, r9
    rcx = t150;

    // 0x141c7c5e9: add rcx, rax
    rcx = v8644;

    // 0x141c7c5ec: add rcx, rdx
    rcx = v8652;

    // 0x141c7c5ef: add rcx, rsi
    rcx = v8660;

    // 0x141c7c5f2: add rcx, rdi
    rcx = v8668;

    // 0x141c7c5f5: add rcx, r8
    rcx = v8676;

    // 0x141c7c602: add rax, rcx
    rax = t151;

    // 0x141c7c605: add rax, rbx
    rax = t152;

    // 0x141c7c60f: pop rbp
    rbp = v2057;

    // 0x14040a9bf: mov rsp, r12
    rsp = v8097;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7999;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8012;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7228;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v8036;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v7498;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7476;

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
    rbx = v8071;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v8084;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8251;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1401e1653: mov r15, rcx
    r15 = v8736;

    // 0x1401e1660: mov r9, rcx
    r9 = v8736;

    // 0x1401e1663: imul r9, rax
    r9 = t153;

    // 0x1401e1667: mov r12, r9
    r12 = v8924;

    // 0x1401e166a: shr r12, 0x20
    r12 = t154;

    // 0x1401e166e: mov rcx, r9
    rcx = v8924;

    // 0x1401e1671: shr rcx, 0x3c
    rcx = t155;

    // 0x1401e1675: shr r12, cl
    r12 = t156;

    // 0x1401e1678: mov rbx, r8
    rbx = v8742;

    // 0x1401e1683: xor r12, r9
    r12 = t157;

    // 0x1401e1686: imul r12, rax
    r12 = t158;

    // 0x1401e168a: xor r12, r15
    r12 = t159;

    // 0x1401e1697: imul rax, r12
    rax = t160;

    // 0x1401e16a5: xor rcx, r15
    rcx = t161;

    // 0x1401e16a8: xor rcx, rax
    rcx = t162;

    // 0x1401e16ab: imul edx, r12d, -0x55
    rdx = t163;

    // 0x1401e16af: xor dl, 0x49
    rdx = t164;

    // 0x1401e16bc: imul rax, r12
    rax = t165;

    // 0x1401e16c7: sub r9, rax
    r9 = t166;

    // 0x1401e16ca: xor r14d, r14d
    r14 = 0x0;

    // 0x1401e16cd: xor r8d, r8d
    r8 = 0x0;

    // 0x1401e16d0: call r9
    rsp = 0x7fff001fea78;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t167;
    *(uint8_t*)0x7fff001fee4e = t168;
    *(uint8_t*)0x7fff001fee4d = t169;
    *(uint8_t*)0x7fff001fee4c = t170;
    *(uint8_t*)0x7fff001fee4b = t171;
    *(uint8_t*)0x7fff001fee4a = t172;
    *(uint8_t*)0x7fff001fee49 = t173;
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
    *(uint8_t*)0x7fff001fee77 = t174;
    *(uint8_t*)0x7fff001fee76 = t175;
    *(uint8_t*)0x7fff001fee75 = t176;
    *(uint8_t*)0x7fff001fee74 = t177;
    *(uint8_t*)0x7fff001fee73 = t178;
    *(uint8_t*)0x7fff001fee72 = t179;
    *(uint8_t*)0x7fff001fee71 = t180;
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
    *(uint8_t*)0x7fff001fee97 = t181;
    *(uint8_t*)0x7fff001fee96 = t182;
    *(uint8_t*)0x7fff001fee95 = t183;
    *(uint8_t*)0x7fff001fee94 = t184;
    *(uint8_t*)0x7fff001fee93 = t185;
    *(uint8_t*)0x7fff001fee92 = t186;
    *(uint8_t*)0x7fff001fee91 = t187;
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
    *(uint8_t*)0x7fff001feecf = t188;
    *(uint8_t*)0x7fff001feece = t189;
    *(uint8_t*)0x7fff001feecd = t190;
    *(uint8_t*)0x7fff001feecc = t191;
    *(uint8_t*)0x7fff001feecb = t192;
    *(uint8_t*)0x7fff001feeca = t193;
    *(uint8_t*)0x7fff001feec9 = t194;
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
    *(uint8_t*)0x7fff001fee27 = t195;
    *(uint8_t*)0x7fff001fee26 = t196;
    *(uint8_t*)0x7fff001fee25 = t197;
    *(uint8_t*)0x7fff001fee24 = t198;
    *(uint8_t*)0x7fff001fee23 = t199;
    *(uint8_t*)0x7fff001fee22 = t200;
    *(uint8_t*)0x7fff001fee21 = t201;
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
    *(uint8_t*)0x7fff001fef2f = t202;
    *(uint8_t*)0x7fff001fef2e = t203;
    *(uint8_t*)0x7fff001fef2d = t204;
    *(uint8_t*)0x7fff001fef2c = t205;
    *(uint8_t*)0x7fff001fef2b = t206;
    *(uint8_t*)0x7fff001fef2a = t207;
    *(uint8_t*)0x7fff001fef29 = t208;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t209;
    *(uint8_t*)0x7fff001fef3e = t210;
    *(uint8_t*)0x7fff001fef3d = t211;
    *(uint8_t*)0x7fff001fef3c = t212;
    *(uint8_t*)0x7fff001fef3b = t213;
    *(uint8_t*)0x7fff001fef3a = t214;
    *(uint8_t*)0x7fff001fef39 = t215;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t216;
    *(uint8_t*)0x7fff001fef46 = t217;
    *(uint8_t*)0x7fff001fef45 = t218;
    *(uint8_t*)0x7fff001fef44 = t219;
    *(uint8_t*)0x7fff001fef43 = t220;
    *(uint8_t*)0x7fff001fef42 = t221;
    *(uint8_t*)0x7fff001fef41 = t222;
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
    *(uint8_t*)0x7fff001fef67 = t223;
    *(uint8_t*)0x7fff001fef66 = t224;
    *(uint8_t*)0x7fff001fef65 = t225;
    *(uint8_t*)0x7fff001fef64 = t226;
    *(uint8_t*)0x7fff001fef63 = t227;
    *(uint8_t*)0x7fff001fef62 = t228;
    *(uint8_t*)0x7fff001fef61 = t229;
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
    *(uint8_t*)0x7fff001fef97 = t230;
    *(uint8_t*)0x7fff001fef96 = t231;
    *(uint8_t*)0x7fff001fef95 = t232;
    *(uint8_t*)0x7fff001fef94 = t233;
    *(uint8_t*)0x7fff001fef93 = t234;
    *(uint8_t*)0x7fff001fef92 = t235;
    *(uint8_t*)0x7fff001fef91 = t236;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t237;
    *(uint8_t*)0x7fff001fef9e = t238;
    *(uint8_t*)0x7fff001fef9d = t239;
    *(uint8_t*)0x7fff001fef9c = t240;
    *(uint8_t*)0x7fff001fef9b = t241;
    *(uint8_t*)0x7fff001fef9a = t242;
    *(uint8_t*)0x7fff001fef99 = t243;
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
    *(uint8_t*)0x7fff001fefb7 = t244;
    *(uint8_t*)0x7fff001fefb6 = t245;
    *(uint8_t*)0x7fff001fefb5 = t246;
    *(uint8_t*)0x7fff001fefb4 = t247;
    *(uint8_t*)0x7fff001fefb3 = t248;
    *(uint8_t*)0x7fff001fefb2 = t249;
    *(uint8_t*)0x7fff001fefb1 = t250;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x1403cede0: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1401dd7f8: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1401dd809: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141c7b2ff: push rbp
    *(uint8_t*)0x7fff001fee37 = t223;
    *(uint8_t*)0x7fff001fee36 = t224;
    *(uint8_t*)0x7fff001fee35 = t225;
    *(uint8_t*)0x7fff001fee34 = t226;
    *(uint8_t*)0x7fff001fee33 = t227;
    *(uint8_t*)0x7fff001fee32 = t228;
    *(uint8_t*)0x7fff001fee31 = t229;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141c7b333: cmp r13, rax
    *(bytes<0>*)<sym> = 0x43d1d39f02b84ee6;

    // 0x141c7b33c: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v2822;

    // 0x141c7b354: cmp r13, rax
    *(bytes<0>*)<sym> = 0xa7ebd9956a26d2a0;

    // 0x141c7b35a: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v2856;

    // 0x141c7b368: cmp r13, rax
    *(bytes<0>*)<sym> = 0xa7ebd9956a26d29f;

    // 0x141c7b375: mov qword ptr [rbp - 0x138], r10
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v2881;

    // 0x141c7b3a3: mov qword ptr [rbp - 0x88], r11
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v2837;

    // 0x141c7b43a: cmp r11, r14
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c7b442: cmp r14, rsi
    *(bytes<0>*)<sym> = v3074;

    // 0x141c7b472: mov qword ptr [rbp - 0x98], r14
    *(uint8_t*)0x7fff001fed9f = 0x2;
    *(uint8_t*)0x7fff001fed9e = 0x7a;
    *(uint8_t*)0x7fff001fed9d = 0x82;
    *(uint8_t*)0x7fff001fed9c = 0xd6;
    *(uint8_t*)0x7fff001fed9b = 0xce;
    *(uint8_t*)0x7fff001fed9a = 0xb3;
    *(uint8_t*)0x7fff001fed99 = 0xec;
    *(uint64_t*)0x7fff001fed98 = v3188;

    // 0x141c7b486: mov qword ptr [rbp - 0x120], r15
    *(uint8_t*)0x7fff001fed17 = 0x32;
    *(uint8_t*)0x7fff001fed16 = 0xd7;
    *(uint8_t*)0x7fff001fed15 = 0x7a;
    *(uint8_t*)0x7fff001fed14 = 0x37;
    *(uint8_t*)0x7fff001fed13 = 0x8a;
    *(uint8_t*)0x7fff001fed12 = 0xb9;
    *(uint8_t*)0x7fff001fed11 = 0x6b;
    *(uint64_t*)0x7fff001fed10 = v3208;

    // 0x141c7b493: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0xfd;
    *(uint8_t*)0x7fff001fed96 = 0x85;
    *(uint8_t*)0x7fff001fed95 = 0x7d;
    *(uint8_t*)0x7fff001fed94 = 0x29;
    *(uint8_t*)0x7fff001fed93 = 0x31;
    *(uint8_t*)0x7fff001fed92 = 0x4c;
    *(uint8_t*)0x7fff001fed91 = 0x13;
    *(uint64_t*)0x7fff001fed90 = v3228;

    // 0x141c7b4a7: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v3249;

    // 0x141c7b4b9: mov qword ptr [rbp - 0x60], r14
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x1;
    *(uint8_t*)0x7fff001fedd3 = 0x40;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x3d;
    *(uint64_t*)0x7fff001fedd0 = v3276;

    // 0x141c7b4d5: cmp rcx, r11
    *(bytes<0>*)<sym> = 0xfffffffebfffc23d;

    // 0x141c7b5c8: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x1922455d90bbcefc;

    // 0x141c7b5cf: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0xdf;
    *(uint8_t*)0x7fff001fed8e = 0x3b;
    *(uint8_t*)0x7fff001fed8d = 0x11;
    *(uint8_t*)0x7fff001fed8c = 0xaa;
    *(uint8_t*)0x7fff001fed8b = 0x37;
    *(uint8_t*)0x7fff001fed8a = 0x7;
    *(uint8_t*)0x7fff001fed89 = 0x15;
    *(uint64_t*)0x7fff001fed88 = v3629;

    // 0x141c7b5db: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t251;
    *(uint8_t*)0x7fff001fedfe = t252;
    *(uint8_t*)0x7fff001fedfd = t253;
    *(uint8_t*)0x7fff001fedfc = t254;
    *(uint8_t*)0x7fff001fedfb = t255;
    *(uint8_t*)0x7fff001fedfa = t256;
    *(uint8_t*)0x7fff001fedf9 = t257;
    *(uint64_t*)0x7fff001fedf8 = v3642;

    // 0x141c7b5e4: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t258;
    *(uint8_t*)0x7fff001fed3e = t259;
    *(uint8_t*)0x7fff001fed3d = t260;
    *(uint8_t*)0x7fff001fed3c = t261;
    *(uint8_t*)0x7fff001fed3b = t262;
    *(uint8_t*)0x7fff001fed3a = t263;
    *(uint8_t*)0x7fff001fed39 = t264;
    *(uint64_t*)0x7fff001fed38 = v3655;

    // 0x141c7b5fb: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = t265;
    *(uint8_t*)0x7fff001fed1e = t266;
    *(uint8_t*)0x7fff001fed1d = t267;
    *(uint8_t*)0x7fff001fed1c = t268;
    *(uint8_t*)0x7fff001fed1b = t269;
    *(uint8_t*)0x7fff001fed1a = t270;
    *(uint8_t*)0x7fff001fed19 = t271;
    *(uint64_t*)0x7fff001fed18 = v3670;

    // 0x141c7b60a: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t272;
    *(uint8_t*)0x7fff001feda6 = t273;
    *(uint8_t*)0x7fff001feda5 = t274;
    *(uint8_t*)0x7fff001feda4 = t275;
    *(uint8_t*)0x7fff001feda3 = t276;
    *(uint8_t*)0x7fff001feda2 = t277;
    *(uint8_t*)0x7fff001feda1 = t278;
    *(uint64_t*)0x7fff001feda0 = v3683;

    // 0x141c7b619: mov qword ptr [rbp - 0x130], rsi
    *(uint8_t*)0x7fff001fed07 = t279;
    *(uint8_t*)0x7fff001fed06 = t280;
    *(uint8_t*)0x7fff001fed05 = t281;
    *(uint8_t*)0x7fff001fed04 = t282;
    *(uint8_t*)0x7fff001fed03 = t283;
    *(uint8_t*)0x7fff001fed02 = t284;
    *(uint8_t*)0x7fff001fed01 = t285;
    *(uint64_t*)0x7fff001fed00 = v3696;

    // 0x141c7b628: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t286;
    *(uint8_t*)0x7fff001fedde = t287;
    *(uint8_t*)0x7fff001feddd = t288;
    *(uint8_t*)0x7fff001feddc = t289;
    *(uint8_t*)0x7fff001feddb = t290;
    *(uint8_t*)0x7fff001fedda = t291;
    *(uint8_t*)0x7fff001fedd9 = t292;
    *(uint64_t*)0x7fff001fedd8 = v3709;

    // 0x141c7b63b: mov qword ptr [rcx + r9], rsi
    *(uint8_t*)0x7fff001fedcf = t279;
    *(uint8_t*)0x7fff001fedce = t280;
    *(uint8_t*)0x7fff001fedcd = t281;
    *(uint8_t*)0x7fff001fedcc = t282;
    *(uint8_t*)0x7fff001fedcb = t283;
    *(uint8_t*)0x7fff001fedca = t284;
    *(uint8_t*)0x7fff001fedc9 = t285;
    *(uint64_t*)0x7fff001fedc8 = v3696;

    // 0x141c7b698: mov qword ptr [rsi + rcx], r9
    *(uint64_t*)0x7fff001fedc8 = v3809;

    // 0x141c7b6e3: mov qword ptr [rbp - 0x110], r9
    *(uint8_t*)0x7fff001fed27 = 0xac;
    *(uint8_t*)0x7fff001fed26 = 0x49;
    *(uint8_t*)0x7fff001fed25 = 0x8;
    *(uint8_t*)0x7fff001fed24 = 0x42;
    *(uint8_t*)0x7fff001fed23 = 0xbf;
    *(uint8_t*)0x7fff001fed22 = 0x1b;
    *(uint8_t*)0x7fff001fed21 = 0x7a;
    *(uint64_t*)0x7fff001fed20 = v3898;

    // 0x141c7b6f4: mov qword ptr [rsi + rcx], r9
    *(uint8_t*)0x7fff001fedcf = 0xac;
    *(uint8_t*)0x7fff001fedce = 0x49;
    *(uint8_t*)0x7fff001fedcd = 0x8;
    *(uint8_t*)0x7fff001fedcc = 0x42;
    *(uint8_t*)0x7fff001fedcb = 0xbf;
    *(uint8_t*)0x7fff001fedca = 0x1b;
    *(uint8_t*)0x7fff001fedc9 = 0x7a;
    *(uint64_t*)0x7fff001fedc8 = v3898;

    // 0x141c7b6ff: mov qword ptr [rbp - 0x50], r11
    *(uint64_t*)0x7fff001fede0 = v3937;

    // 0x141c7b70d: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0xfd;
    *(uint8_t*)0x7fff001fed5e = 0x85;
    *(uint8_t*)0x7fff001fed5d = 0x7d;
    *(uint8_t*)0x7fff001fed5c = 0x29;
    *(uint8_t*)0x7fff001fed5b = 0x31;
    *(uint8_t*)0x7fff001fed5a = 0x4c;
    *(uint8_t*)0x7fff001fed59 = 0x13;
    *(uint64_t*)0x7fff001fed58 = v3954;

    // 0x141c7b717: mov qword ptr [rbp - 0xe0], rbx
    *(uint8_t*)0x7fff001fed57 = t293;
    *(uint8_t*)0x7fff001fed56 = t294;
    *(uint8_t*)0x7fff001fed55 = t295;
    *(uint8_t*)0x7fff001fed54 = t296;
    *(uint8_t*)0x7fff001fed53 = t297;
    *(uint8_t*)0x7fff001fed52 = t298;
    *(uint8_t*)0x7fff001fed51 = t299;
    *(uint64_t*)0x7fff001fed50 = v3973;

    // 0x141c7b737: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xf77bd6f155893516;

    // 0x141c7b73d: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v4018;

    // 0x141c7b819: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v4272;

    // 0x141c7b827: mov qword ptr [rbp - 0x40], r13
    *(uint8_t*)0x7fff001fedf7 = 0x20;
    *(uint8_t*)0x7fff001fedf6 = 0x2b;
    *(uint8_t*)0x7fff001fedf5 = 0x55;
    *(uint8_t*)0x7fff001fedf4 = 0x89;
    *(uint8_t*)0x7fff001fedf3 = 0x5e;
    *(uint8_t*)0x7fff001fedf2 = 0xfd;
    *(uint8_t*)0x7fff001fedf1 = 0xdd;
    *(uint64_t*)0x7fff001fedf0 = v2794;

    // 0x141c7b915: mov qword ptr [rbp - 0x108], r12
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x7f;
    *(uint8_t*)0x7fff001fed2c = 0xff;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x1f;
    *(uint8_t*)0x7fff001fed29 = 0xee;
    *(uint64_t*)0x7fff001fed28 = v2673;

    // 0x141c7b957: mov qword ptr [rbp - 0x80], r13
    *(uint8_t*)0x7fff001fedb7 = t300;
    *(uint8_t*)0x7fff001fedb6 = t301;
    *(uint8_t*)0x7fff001fedb5 = t302;
    *(uint8_t*)0x7fff001fedb4 = t303;
    *(uint8_t*)0x7fff001fedb3 = t304;
    *(uint8_t*)0x7fff001fedb2 = t305;
    *(uint8_t*)0x7fff001fedb1 = t306;
    *(uint64_t*)0x7fff001fedb0 = v4424;

    // 0x141c7b992: mov qword ptr [rbp - 0x30], r14
    *(uint64_t*)0x7fff001fee00 = v4699;

    // 0x141c7b99a: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v4714;

    // 0x141c7b9a2: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v4729;

    // 0x141c7b9aa: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v4744;

    // 0x141c7b9f2: cmp r12, rcx
    *(bytes<0>*)<sym> = t307;

    // 0x141c7b9fd: and eax, ebx
    *(bytes<0>*)<sym> = t308;

    // 0x141c7b9ff: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t309;
    *(uint8_t*)0x7fff001fed36 = t310;
    *(uint8_t*)0x7fff001fed35 = t311;
    *(uint8_t*)0x7fff001fed34 = t312;
    *(uint8_t*)0x7fff001fed33 = t313;
    *(uint8_t*)0x7fff001fed32 = t314;
    *(uint8_t*)0x7fff001fed31 = t315;
    *(uint64_t*)0x7fff001fed30 = v4848;

    // 0x141c7bac2: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v5063;

    // 0x141c7bb10: mov qword ptr [rcx + r10], rax
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1e;
    *(uint8_t*)0x7fff001ff009 = 0x16;
    *(uint64_t*)0x7fff001ff008 = v5146;

    // 0x141c7bb2a: cmp r13, rax
    *(bytes<0>*)<sym> = 0xef0197e4a8557ebc;

    // 0x141c7bb3d: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5200;

    // 0x141c7bb70: mov qword ptr [rbp - 0xe8], r10
    *(uint8_t*)0x7fff001fed4f = 0x33;
    *(uint8_t*)0x7fff001fed4e = 0x3d;
    *(uint8_t*)0x7fff001fed4d = 0x8b;
    *(uint8_t*)0x7fff001fed4c = 0x79;
    *(uint8_t*)0x7fff001fed4b = 0xe9;
    *(uint8_t*)0x7fff001fed4a = 0xff;
    *(uint8_t*)0x7fff001fed49 = 0x16;
    *(uint64_t*)0x7fff001fed48 = v5271;

    // 0x141c7bc5b: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5541;

    // 0x141c7bca5: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xcf7f24e12083643c;

    // 0x141c7bcb8: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v5648;

    // 0x141c7bceb: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = 0xef;
    *(uint8_t*)0x7fff001fed66 = 0x1e;
    *(uint8_t*)0x7fff001fed65 = 0x97;
    *(uint8_t*)0x7fff001fed64 = 0x28;
    *(uint8_t*)0x7fff001fed63 = 0x90;
    *(uint8_t*)0x7fff001fed62 = 0xe;
    *(uint8_t*)0x7fff001fed61 = 0x42;
    *(uint64_t*)0x7fff001fed60 = v5719;

    // 0x141c7bd14: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v5769;

    // 0x141c7bd20: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v5784;

    // 0x141c7be10: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v5799;

    // 0x141c7be40: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x8b48ee3944045676;

    // 0x141c7be82: mov qword ptr [rbp - 0x48], rbx
    *(uint8_t*)0x7fff001fedef = 0x12;
    *(uint8_t*)0x7fff001fedee = 0x3b;
    *(uint8_t*)0x7fff001feded = 0xbf;
    *(uint8_t*)0x7fff001fedec = 0xed;
    *(uint8_t*)0x7fff001fedeb = 0xe3;
    *(uint8_t*)0x7fff001fedea = 0xd4;
    *(uint8_t*)0x7fff001fede9 = 0x14;
    *(uint64_t*)0x7fff001fede8 = v6186;

    // 0x141c7beb0: mov qword ptr [rbp - 0xc8], r11
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v6135;

    // 0x141c7bec7: mov qword ptr [rbp - 0xc0], r14
    *(uint8_t*)0x7fff001fed77 = t316;
    *(uint8_t*)0x7fff001fed76 = t317;
    *(uint8_t*)0x7fff001fed75 = t318;
    *(uint8_t*)0x7fff001fed74 = t319;
    *(uint8_t*)0x7fff001fed73 = t320;
    *(uint8_t*)0x7fff001fed72 = t321;
    *(uint8_t*)0x7fff001fed71 = t322;
    *(uint64_t*)0x7fff001fed70 = v6289;

    // 0x141c7bf13: and edi, 0x2acc06f
    *(bytes<0>*)<sym> = t323;

    // 0x141c7bf19: cmp rdx, rsi
    *(bytes<0>*)<sym> = t324;

    // 0x141c7bf1c: adc ecx, 0
    *(bytes<0>*)<sym> = t325;

    // 0x141c7bf22: cmp rdx, rax
    *(bytes<0>*)<sym> = t326;

    // 0x141c7bf25: sbb ecx, edi
    *(bytes<0>*)<sym> = t327;

    // 0x141c7bf27: add ecx, 0x5566037
    *(bytes<0>*)<sym> = t328;

    // 0x141c7bf68: mov qword ptr [rbp - 8], rdi
    *(uint64_t*)0x7fff001fee28 = v6498;

    // 0x141c7bf90: mov qword ptr [rbp - 0x38], r13
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6586;

    // 0x141c7bfa5: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v6608;

    // 0x141c7bfaf: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = t329;
    *(uint8_t*)0x7fff001fed86 = t330;
    *(uint8_t*)0x7fff001fed85 = t331;
    *(uint8_t*)0x7fff001fed84 = t332;
    *(uint8_t*)0x7fff001fed83 = t333;
    *(uint8_t*)0x7fff001fed82 = t334;
    *(uint8_t*)0x7fff001fed81 = t335;
    *(uint64_t*)0x7fff001fed80 = v6632;

    // 0x141c7bfcc: mov edx, r14d
    *(bytes<0>*)<sym> = t336;

    // 0x141c7bfcf: and edx, ecx
    *(bytes<0>*)<sym> = t337;

    // 0x141c7c011: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = 0x2;
    *(uint8_t*)0x7fff001fede6 = 0x7a;
    *(uint8_t*)0x7fff001fede5 = 0x82;
    *(uint8_t*)0x7fff001fede4 = 0xd6;
    *(uint8_t*)0x7fff001fede3 = 0xce;
    *(uint8_t*)0x7fff001fede2 = 0xb3;
    *(uint8_t*)0x7fff001fede1 = 0xec;
    *(uint64_t*)0x7fff001fede0 = v6759;

    // 0x141c7c27d: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = t338;
    *(uint8_t*)0x7fff001fee06 = t339;
    *(uint8_t*)0x7fff001fee05 = t340;
    *(uint8_t*)0x7fff001fee04 = t341;
    *(uint8_t*)0x7fff001fee03 = t342;
    *(uint8_t*)0x7fff001fee02 = t343;
    *(uint8_t*)0x7fff001fee01 = t344;
    *(uint64_t*)0x7fff001fee00 = v7536;

    // 0x141c7c299: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t345;
    *(uint8_t*)0x7fff001fee26 = t346;
    *(uint8_t*)0x7fff001fee25 = t347;
    *(uint8_t*)0x7fff001fee24 = t348;
    *(uint8_t*)0x7fff001fee23 = t349;
    *(uint8_t*)0x7fff001fee22 = t350;
    *(uint8_t*)0x7fff001fee21 = t351;
    *(uint64_t*)0x7fff001fee20 = v7573;

    // 0x141c7c2af: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t352;
    *(uint8_t*)0x7fff001fee0e = t353;
    *(uint8_t*)0x7fff001fee0d = t354;
    *(uint8_t*)0x7fff001fee0c = t355;
    *(uint8_t*)0x7fff001fee0b = t356;
    *(uint8_t*)0x7fff001fee0a = t357;
    *(uint8_t*)0x7fff001fee09 = t358;
    *(uint64_t*)0x7fff001fee08 = v7608;

    // 0x141c7c2d9: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t359;
    *(uint8_t*)0x7fff001fedde = t360;
    *(uint8_t*)0x7fff001feddd = t361;
    *(uint8_t*)0x7fff001feddc = t362;
    *(uint8_t*)0x7fff001feddb = t363;
    *(uint8_t*)0x7fff001fedda = t364;
    *(uint8_t*)0x7fff001fedd9 = t365;
    *(uint64_t*)0x7fff001fedd8 = v7656;

    // 0x141c7c2e5: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v7677;

    // 0x141c7c2e9: mov eax, edi
    *(bytes<0>*)<sym> = t366;

    // 0x141c7c2eb: and eax, 0xca1714e
    *(bytes<0>*)<sym> = t367;

    // 0x141c7c2f0: add eax, eax
    *(bytes<0>*)<sym> = t368;

    // 0x141c7c2f7: lea ebx, [rdi + rsi]
    *(bytes<0>*)<sym> = t369;

    // 0x141c7c300: and ebx, r8d
    *(bytes<0>*)<sym> = t370;

    // 0x141c7c303: neg eax
    *(bytes<0>*)<sym> = t371;

    // 0x141c7c305: lea r14d, [rdi + rax]
    *(bytes<0>*)<sym> = t372;

    // 0x141c7c309: add r14d, 0x2ca1714e
    *(bytes<0>*)<sym> = t373;

    // 0x141c7c310: and r14d, r8d
    *(bytes<0>*)<sym> = t374;

    // 0x141c7c321: and eax, 0x299cdfc7
    *(bytes<0>*)<sym> = t375;

    // 0x141c7c328: cmp ebx, esi
    *(bytes<0>*)<sym> = t376;

    // 0x141c7c32f: cmp r14d, ebx
    *(bytes<0>*)<sym> = t377;

    // 0x141c7c336: add ecx, edx
    *(bytes<0>*)<sym> = t378;

    // 0x141c7c33e: lea r10d, [rcx + r15]
    *(bytes<0>*)<sym> = t379;

    // 0x141c7c345: and ebx, r8d
    *(bytes<0>*)<sym> = t380;

    // 0x141c7c348: sub r10d, eax
    *(bytes<0>*)<sym> = t381;

    // 0x141c7c34b: sub r10d, esi
    *(bytes<0>*)<sym> = t382;

    // 0x141c7c34e: and r8d, r10d
    *(bytes<0>*)<sym> = t383;

    // 0x141c7c367: cmp ebx, r15d
    *(bytes<0>*)<sym> = t384;

    // 0x141c7c36e: test ecx, 0x3fffffff
    *(bytes<0>*)<sym> = t385;

    // 0x141c7c37c: add eax, esi
    *(bytes<0>*)<sym> = t386;

    // 0x141c7c37e: neg eax
    *(bytes<0>*)<sym> = t387;

    // 0x141c7c380: test eax, 0x3fffffff
    *(bytes<0>*)<sym> = t388;

    // 0x141c7c38b: cmp r8d, ebx
    *(bytes<0>*)<sym> = t389;

    // 0x141c7c3ab: mov qword ptr [rcx], rbx
    *(uint8_t*)0x7fff001fee47 = t390;
    *(uint8_t*)0x7fff001fee46 = t391;
    *(uint8_t*)0x7fff001fee45 = t392;
    *(uint8_t*)0x7fff001fee44 = t393;
    *(uint8_t*)0x7fff001fee43 = t394;
    *(uint8_t*)0x7fff001fee42 = t395;
    *(uint8_t*)0x7fff001fee41 = t396;
    *(uint64_t*)0x7fff001fee40 = v7986;

    // 0x141c7c3b5: mov qword ptr [rcx + 8], r8
    *(uint8_t*)0x7fff001fee4f = t397;
    *(uint8_t*)0x7fff001fee4e = t398;
    *(uint8_t*)0x7fff001fee4d = t399;
    *(uint8_t*)0x7fff001fee4c = t400;
    *(uint8_t*)0x7fff001fee4b = t401;
    *(uint8_t*)0x7fff001fee4a = t402;
    *(uint8_t*)0x7fff001fee49 = t403;
    *(uint64_t*)0x7fff001fee48 = v7999;

    // 0x141c7c3bd: mov qword ptr [rcx + 0x30], r8
    *(uint8_t*)0x7fff001fee77 = 0x2;
    *(uint8_t*)0x7fff001fee76 = 0x7a;
    *(uint8_t*)0x7fff001fee75 = 0x82;
    *(uint8_t*)0x7fff001fee74 = 0xd6;
    *(uint8_t*)0x7fff001fee73 = 0xce;
    *(uint8_t*)0x7fff001fee72 = 0xb3;
    *(uint8_t*)0x7fff001fee71 = 0xec;
    *(uint64_t*)0x7fff001fee70 = v8012;

    // 0x141c7c3c1: mov qword ptr [rcx + 0x50], r11
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x0;
    *(uint8_t*)0x7fff001fee93 = 0x0;
    *(uint8_t*)0x7fff001fee92 = 0x0;
    *(uint8_t*)0x7fff001fee91 = 0x0;
    *(uint64_t*)0x7fff001fee90 = v7228;

    // 0x141c7c3c9: mov qword ptr [rcx + 0x88], r8
    *(uint8_t*)0x7fff001feecf = t404;
    *(uint8_t*)0x7fff001feece = t405;
    *(uint8_t*)0x7fff001feecd = t406;
    *(uint8_t*)0x7fff001feecc = t407;
    *(uint8_t*)0x7fff001feecb = t408;
    *(uint8_t*)0x7fff001feeca = t409;
    *(uint8_t*)0x7fff001feec9 = t410;
    *(uint64_t*)0x7fff001feec8 = v8036;

    // 0x141c7c3d0: mov qword ptr [rcx + 0xe8], r12
    *(uint8_t*)0x7fff001fef2f = t411;
    *(uint8_t*)0x7fff001fef2e = t412;
    *(uint8_t*)0x7fff001fef2d = t413;
    *(uint8_t*)0x7fff001fef2c = t414;
    *(uint8_t*)0x7fff001fef2b = t415;
    *(uint8_t*)0x7fff001fef2a = t416;
    *(uint8_t*)0x7fff001fef29 = t417;
    *(uint64_t*)0x7fff001fef28 = v7498;

    // 0x141c7c3d7: mov qword ptr [rcx + 0xf0], r9
    *(uint8_t*)0x7fff001fef37 = 0x2;
    *(uint8_t*)0x7fff001fef36 = 0x7a;
    *(uint8_t*)0x7fff001fef35 = 0x82;
    *(uint8_t*)0x7fff001fef34 = 0xd6;
    *(uint8_t*)0x7fff001fef33 = 0xce;
    *(uint8_t*)0x7fff001fef32 = 0xb3;
    *(uint8_t*)0x7fff001fef31 = 0xec;
    *(uint64_t*)0x7fff001fef30 = v7476;

    // 0x141c7c3e2: mov qword ptr [rcx + 0x150], r8
    *(uint8_t*)0x7fff001fef97 = t418;
    *(uint8_t*)0x7fff001fef96 = t419;
    *(uint8_t*)0x7fff001fef95 = t420;
    *(uint8_t*)0x7fff001fef94 = t421;
    *(uint8_t*)0x7fff001fef93 = t422;
    *(uint8_t*)0x7fff001fef92 = t423;
    *(uint8_t*)0x7fff001fef91 = t424;
    *(uint64_t*)0x7fff001fef90 = v8071;

    // 0x141c7c3ed: mov qword ptr [rcx + 0x158], r8
    *(uint8_t*)0x7fff001fef9f = t425;
    *(uint8_t*)0x7fff001fef9e = t426;
    *(uint8_t*)0x7fff001fef9d = t427;
    *(uint8_t*)0x7fff001fef9c = t428;
    *(uint8_t*)0x7fff001fef9b = t429;
    *(uint8_t*)0x7fff001fef9a = t430;
    *(uint8_t*)0x7fff001fef99 = t431;
    *(uint64_t*)0x7fff001fef98 = v8084;

    // 0x141c7c414: movzx ecx, dl
    *(bytes<0>*)<sym> = t432;
    *(bytes<0>*)<sym> = t433;

    // 0x141c7c468: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x1;
    *(uint8_t*)0x7fff001fefb3 = 0x40;
    *(uint8_t*)0x7fff001fefb2 = 0x2;
    *(uint8_t*)0x7fff001fefb1 = 0x23;
    *(uint64_t*)0x7fff001fefb0 = v8251;

    // 0x141c7c4e6: mov qword ptr [r12 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v8382;

    // 0x141c7c520: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v8442;

    // 0x141c7c555: mov qword ptr [r12 + 0x1a8], rcx
    *(uint64_t*)0x7fff001fefe8 = v8495;

    // 0x14040a9c2: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x40;
    *(uint8_t*)0x7fff001fee39 = 0xa9;
    *(uint64_t*)0x7fff001fee38 = 0x14040a9c7;

    // 0x14040a9cf: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x40;
    *(uint8_t*)0x7fff001feff9 = 0xa9;
    *(uint64_t*)0x7fff001feff8 = 0x14040a9d3;

    // 0x1401e1640: push r15
    *(uint8_t*)0x7fff001feff7 = t434;
    *(uint8_t*)0x7fff001feff6 = t435;
    *(uint8_t*)0x7fff001feff5 = t436;
    *(uint8_t*)0x7fff001feff4 = t437;
    *(uint8_t*)0x7fff001feff3 = t438;
    *(uint8_t*)0x7fff001feff2 = t439;
    *(uint8_t*)0x7fff001feff1 = t440;
    *(uint64_t*)0x7fff001feff0 = v8772;

    // 0x1401e1642: push r14
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x0;
    *(uint8_t*)0x7fff001fefeb = 0x0;
    *(uint8_t*)0x7fff001fefea = 0x0;
    *(uint8_t*)0x7fff001fefe9 = 0x0;
    *(uint64_t*)0x7fff001fefe8 = v8748;

    // 0x1401e1644: push r13
    *(uint8_t*)0x7fff001fefe7 = t441;
    *(uint8_t*)0x7fff001fefe6 = t442;
    *(uint8_t*)0x7fff001fefe5 = t443;
    *(uint8_t*)0x7fff001fefe4 = t444;
    *(uint8_t*)0x7fff001fefe3 = t445;
    *(uint8_t*)0x7fff001fefe2 = t446;
    *(uint8_t*)0x7fff001fefe1 = t447;
    *(uint64_t*)0x7fff001fefe0 = v8770;

    // 0x1401e1646: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v8746;

    // 0x1401e1648: push rsi
    *(uint8_t*)0x7fff001fefd7 = t448;
    *(uint8_t*)0x7fff001fefd6 = t449;
    *(uint8_t*)0x7fff001fefd5 = t450;
    *(uint8_t*)0x7fff001fefd4 = t451;
    *(uint8_t*)0x7fff001fefd3 = t452;
    *(uint8_t*)0x7fff001fefd2 = t453;
    *(uint8_t*)0x7fff001fefd1 = t454;
    *(uint64_t*)0x7fff001fefd0 = v8756;

    // 0x1401e1649: push rdi
    *(uint8_t*)0x7fff001fefcf = t455;
    *(uint8_t*)0x7fff001fefce = t456;
    *(uint8_t*)0x7fff001fefcd = t457;
    *(uint8_t*)0x7fff001fefcc = t458;
    *(uint8_t*)0x7fff001fefcb = t459;
    *(uint8_t*)0x7fff001fefca = t460;
    *(uint8_t*)0x7fff001fefc9 = t461;
    *(uint64_t*)0x7fff001fefc8 = v8788;

    // 0x1401e164a: push rbp
    *(uint8_t*)0x7fff001fefc7 = t462;
    *(uint8_t*)0x7fff001fefc6 = t463;
    *(uint8_t*)0x7fff001fefc5 = t464;
    *(uint8_t*)0x7fff001fefc4 = t465;
    *(uint8_t*)0x7fff001fefc3 = t466;
    *(uint8_t*)0x7fff001fefc2 = t467;
    *(uint8_t*)0x7fff001fefc1 = t468;
    *(uint64_t*)0x7fff001fefc0 = v8778;

    // 0x1401e164b: push rbx
    *(uint8_t*)0x7fff001fefbf = t469;
    *(uint8_t*)0x7fff001fefbe = t470;
    *(uint8_t*)0x7fff001fefbd = t471;
    *(uint8_t*)0x7fff001fefbc = t472;
    *(uint8_t*)0x7fff001fefbb = t473;
    *(uint8_t*)0x7fff001fefba = t474;
    *(uint8_t*)0x7fff001fefb9 = t475;
    *(uint64_t*)0x7fff001fefb8 = v8786;

    // 0x1401e167b: mov qword ptr [rsp + 0xa8], rdx
    *(uint8_t*)0x7fff001feb2f = 0x0;
    *(uint8_t*)0x7fff001feb2e = 0x0;
    *(uint8_t*)0x7fff001feb2d = 0x0;
    *(uint8_t*)0x7fff001feb2c = 0x1;
    *(uint8_t*)0x7fff001feb2b = 0x40;
    *(uint8_t*)0x7fff001feb2a = 0x2;
    *(uint8_t*)0x7fff001feb29 = 0x23;
    *(uint64_t*)0x7fff001feb28 = v8792;

    // 0x1401e16ab: imul edx, r12d, -0x55
    *(bytes<0>*)<sym> = t476;

    // 0x1401e16d0: call r9
    *(uint8_t*)0x7fff001fea7f = 0x0;
    *(uint8_t*)0x7fff001fea7e = 0x0;
    *(uint8_t*)0x7fff001fea7d = 0x0;
    *(uint8_t*)0x7fff001fea7c = 0x1;
    *(uint8_t*)0x7fff001fea7b = 0x40;
    *(uint8_t*)0x7fff001fea7a = 0x1e;
    *(uint8_t*)0x7fff001fea79 = 0x16;
    *(uint64_t*)0x7fff001fea78 = 0x1401e16d3;

    // 0xd47b177696fdc813: add byte ptr [rax], al
    *(uint8_t*)0x594e735df9da36b6 = t477;
    *(uint8_t*)0x594e735df9da36b6 = t477;

    // 0xd47b177696fdc815: add byte ptr [rax], al
    *(uint8_t*)0x594e735df9da36b6 = t478;
    *(uint8_t*)0x594e735df9da36b6 = t478;

    // 0xd47b177696fdc817: add byte ptr [rax], al
    *(uint8_t*)0x594e735df9da36b6 = t479;
    *(uint8_t*)0x594e735df9da36b6 = t479;

    // 0xd47b177696fdc819: add byte ptr [rax], al
    *(uint8_t*)0x594e735df9da36b6 = t480;
    *(uint8_t*)0x594e735df9da36b6 = t480;

    // 0xd47b177696fdc81b: add byte ptr [rax], al
    *(uint8_t*)0x594e735df9da36b6 = t481;
    *(uint8_t*)0x594e735df9da36b6 = t481;

    // 0xd47b177696fdc81d: add byte ptr [rax], al
    *(uint8_t*)0x594e735df9da36b6 = t482;
    *(uint8_t*)0x594e735df9da36b6 = t482;

    // 0xd47b177696fdc81f: add byte ptr [rax], al
    *(uint8_t*)0x594e735df9da36b6 = t483;
    *(uint8_t*)0x594e735df9da36b6 = t483;

    // 0xd47b177696fdc821: add byte ptr [rax], al
    *(uint8_t*)0x594e735df9da36b6 = t484;
    *(uint8_t*)0x594e735df9da36b6 = t484;

    // 0xd47b177696fdc823: add byte ptr [rax], al
    *(uint8_t*)0x594e735df9da36b6 = t485;
    *(uint8_t*)0x594e735df9da36b6 = t485;

    // 0xd47b177696fdc825: add byte ptr [rax], al
    *(uint8_t*)0x594e735df9da36b6 = t486;
    *(uint8_t*)0x594e735df9da36b6 = t486;

    // 0xd47b177696fdc827: add byte ptr [rax], al
    *(uint8_t*)0x594e735df9da36b6 = t487;
    *(uint8_t*)0x594e735df9da36b6 = t487;

    // 0xd47b177696fdc829: add byte ptr [rax], al
    *(uint8_t*)0x594e735df9da36b6 = t488;
    *(uint8_t*)0x594e735df9da36b6 = t488;

    // 0xd47b177696fdc82b: add byte ptr [rax], al
    *(uint8_t*)0x594e735df9da36b6 = t489;
    *(uint8_t*)0x594e735df9da36b6 = t489;

    // 0xd47b177696fdc82d: add byte ptr [rax], al
    *(uint8_t*)0x594e735df9da36b6 = t490;
    *(uint8_t*)0x594e735df9da36b6 = t490;

    // 0xd47b177696fdc82f: add byte ptr [rax], al
    *(uint8_t*)0x594e735df9da36b6 = t491;
    *(uint8_t*)0x594e735df9da36b6 = t491;

    // 0xd47b177696fdc831: add byte ptr [rax], al
    *(uint8_t*)0x594e735df9da36b6 = t492;
    *(uint8_t*)0x594e735df9da36b6 = t492;

    // 0xd47b177696fdc833: add byte ptr [rax], al
    *(uint8_t*)0x594e735df9da36b6 = t493;
    *(uint8_t*)0x594e735df9da36b6 = t493;

    // 0xd47b177696fdc835: add byte ptr [rax], al
    *(uint8_t*)0x594e735df9da36b6 = t494;
    *(uint8_t*)0x594e735df9da36b6 = t494;

    // 0xd47b177696fdc837: add byte ptr [rax], al
    *(uint8_t*)0x594e735df9da36b6 = t495;
    *(uint8_t*)0x594e735df9da36b6 = t495;

    // 0xd47b177696fdc839: add byte ptr [rax], al
    *(uint8_t*)0x594e735df9da36b6 = t496;
    *(uint8_t*)0x594e735df9da36b6 = t496;

    // 0xd47b177696fdc83b: add byte ptr [rax], al
    *(uint8_t*)0x594e735df9da36b6 = t497;
    *(uint8_t*)0x594e735df9da36b6 = t497;

    // 0xd47b177696fdc83d: add byte ptr [rax], al
    *(uint8_t*)0x594e735df9da36b6 = t498;
    *(uint8_t*)0x594e735df9da36b6 = t498;

    // 0xd47b177696fdc83f: add byte ptr [rax], al
    *(uint8_t*)0x594e735df9da36b6 = t499;
    *(uint8_t*)0x594e735df9da36b6 = t499;

    // 0xd47b177696fdc841: add byte ptr [rax], al
    *(uint8_t*)0x594e735df9da36b6 = t500;
    *(uint8_t*)0x594e735df9da36b6 = t500;

    // 0xd47b177696fdc843: add byte ptr [rax], al
    *(uint8_t*)0x594e735df9da36b6 = t501;
    *(uint8_t*)0x594e735df9da36b6 = t501;

    // 0xd47b177696fdc845: add byte ptr [rax], al
    *(uint8_t*)0x594e735df9da36b6 = t502;
    *(uint8_t*)0x594e735df9da36b6 = t502;

    // 0xd47b177696fdc847: add byte ptr [rax], al
    *(uint8_t*)0x594e735df9da36b6 = t503;
    *(uint8_t*)0x594e735df9da36b6 = t503;

    // 0xd47b177696fdc849: add byte ptr [rax], al
    *(uint8_t*)0x594e735df9da36b6 = t504;
    *(uint8_t*)0x594e735df9da36b6 = t504;

    // 0xd47b177696fdc84b: add byte ptr [rax], al
    *(uint8_t*)0x594e735df9da36b6 = t505;
    *(uint8_t*)0x594e735df9da36b6 = t505;

    // 0xd47b177696fdc84d: add byte ptr [rax], al
    *(uint8_t*)0x594e735df9da36b6 = t506;
    *(uint8_t*)0x594e735df9da36b6 = t506;

    // 0xd47b177696fdc84f: add byte ptr [rax], al
    *(uint8_t*)0x594e735df9da36b6 = t507;
    *(uint8_t*)0x594e735df9da36b6 = t507;

    // 0xd47b177696fdc851: add byte ptr [rax], al
    *(uint8_t*)0x594e735df9da36b6 = t508;
    *(uint8_t*)0x594e735df9da36b6 = t508;

    // 0xd47b177696fdc853: add byte ptr [rax], al
    *(uint8_t*)0x594e735df9da36b6 = t509;
    *(uint8_t*)0x594e735df9da36b6 = t509;

    // 0xd47b177696fdc855: add byte ptr [rax], al
    *(uint8_t*)0x594e735df9da36b6 = t510;
    *(uint8_t*)0x594e735df9da36b6 = t510;

    // 0xd47b177696fdc857: add byte ptr [rax], al
    *(uint8_t*)0x594e735df9da36b6 = t511;
    *(uint8_t*)0x594e735df9da36b6 = t511;

    // 0xd47b177696fdc859: add byte ptr [rax], al
    *(uint8_t*)0x594e735df9da36b6 = t512;
    *(uint8_t*)0x594e735df9da36b6 = t512;

    // 0xd47b177696fdc85b: add byte ptr [rax], al
    *(uint8_t*)0x594e735df9da36b6 = t513;
    *(uint8_t*)0x594e735df9da36b6 = t513;

    // 0xd47b177696fdc85d: add byte ptr [rax], al
    *(uint8_t*)0x594e735df9da36b6 = t514;
    *(uint8_t*)0x594e735df9da36b6 = t514;

    // 0xd47b177696fdc85f: add byte ptr [rax], al
    *(uint8_t*)0x594e735df9da36b6 = t515;
    *(uint8_t*)0x594e735df9da36b6 = t515;

    // 0xd47b177696fdc861: add byte ptr [rax], al
    *(uint8_t*)0x594e735df9da36b6 = t516;
    *(uint8_t*)0x594e735df9da36b6 = t516;

    // 0xd47b177696fdc863: add byte ptr [rax], al
    *(uint8_t*)0x594e735df9da36b6 = t517;
    *(uint8_t*)0x594e735df9da36b6 = t517;

    // 0xd47b177696fdc865: add byte ptr [rax], al
    *(uint8_t*)0x594e735df9da36b6 = t518;
    *(uint8_t*)0x594e735df9da36b6 = t518;

    // 0xd47b177696fdc867: add byte ptr [rax], al
    *(uint8_t*)0x594e735df9da36b6 = t519;
    *(uint8_t*)0x594e735df9da36b6 = t519;
```
