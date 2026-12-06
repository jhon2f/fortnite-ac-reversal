# Devirtualized pseudocode — chain driver_14045f669

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14045f669` |
| seed | `0x2a5ca29a45a8d8ae` |
| insns_emulated | `3861` |
| expected_insns | `1155` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x8205645a104ae0fa` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1133 |
| raw mem_writes | 6558 |
| stmts after lifting | 2581 |
| constant-only writes before fold | 1444 |
| constant-only writes after fold  | 1444 |
| byte-stores coalesced | 133 |
| stmts killed by DCE | 821 |
| CSE duplicate RHS avoided | 59 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.42 |

## Final register state (meta.final_regs)

```
   rax = 0x6ddc9555d0cfedff
   rcx = 0xf757c6aeba8a7144
   rdx = 0xd399b50d
   r12 = 0x0
   r13 = 0x1d339bf8eca1714e
   rsp = 0x7fff001fe998
   rip = 0x8205645a104ae0fc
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
   t50 = (v5091 + v5053)
   t51 = (v5297 - v5289)
   t52 = (v5307 + v5299)
   t53 = (v5531 - v5363)
   t54 = (v5737 - v5363)
   t55 = (v5739 - v5554)
   t56 = (v5755 + v5747)
   t57 = (v6001 + v5363)
   t58 = (v6011 - v6003)
   t59 = (v6204 - v5363)
   t60 = (v6206 - v5554)
   t61 = (v6238 + v6230)
   t62 = (v6003 + v3629)
   t63 = (v6256 + v6279)
   t64 = (v6308 & v6310)
   t65 = (v6312 + v6312)
   t66 = (v6327 + v6310)
   t67 = (v6329 - v6319)
   t68 = (v6347 & v6349)
   t69 = (v6337 & v6349)
   t70 = (v6365 >> 0x25)
   t71 = (v6310 >> 0x24)
   t72 = zext<?>(v6381)
   t73 = zext<?>(v6397)
   t74 = (v6339 & v6349)
   t75 = zext<?>(v6421)
   t76 = zext<?>(v6430)
   t77 = (v6431 << 0x25)
   t78 = (v6439 | v6406)
   t79 = (v6472 & v6476)
   t80 = (v6485 | v6478)
   t81 = (v6474 - v6446)
   t82 = (v6487 - v6446)
   t83 = (v6446 + v6526)
   t84 = (v6530 - v6526)
   t85 = (v6505 - v6526)
   t86 = (v6538 + v6564)
   t87 = (v6576 - v6564)
   t88 = zext<?>(v6670)
   t89 = zext<?>(v6673)
   t90 = (v6674 + v3954)
   t91 = (v6681 - v6693)
   t92 = (v6689 - v6693)
   t93 = (v6717 + v6693)
   t94 = (v6737 - v6733)
   t95 = (v6725 + v6733)
   t96 = (v6476 & v7055)
   t97 = (v7081 * v7064)
   t98 = (v7087 * v7064)
   t99 = (v7083 + v7073)
  t100 = (v7089 + v7073)
  t101 = (v7105 - v7101)
  t102 = (v7073 + v7055)
  t103 = (v7138 - v7101)
  t104 = (v7160 * v7055)
  t105 = (v7162 + v7073)
  t106 = (v7166 - v7101)
  t107 = (v7101 + v3249)
  t108 = (v7190 - v7156)
  t109 = (v7198 + v7156)
  t110 = (v7273 >> 0x13)
  t111 = (v7282 - v7275)
  t112 = (v7484 - v7275)
  t113 = -(v7275)
  t114 = -(v7555)
  t115 = -(v7594)
  t116 = (v7644 - v7636)
  t117 = (v7646 + v7654)
  t118 = zext<?>(v7692)
  t119 = zext<?>(v7695)
  t120 = zext<?>(v7703)
  t121 = zext<?>(v7714)
  t122 = zext<?>(v7719)
  t123 = zext<?>(v7727)
  t124 = zext<?>(v7736)
  t125 = zext<?>(v7739)
  t126 = zext<?>(v7748)
  t127 = (v7756 >> 0x1e)
  t128 = (v7765 >> 0x1d)
  t129 = zext<?>(v7774)
  t130 = concat(0x0, ((v7791 == 1) ? 0x1 : 0x0))
  t131 = concat(0x0, (((~(v7808) & ~(v7812)) == 1) ? 0x1 : 0x0))
  t132 = zext<?>(v7816)
  t133 = zext<?>(v7827)
  t134 = zext<?>(v7832)
  t135 = zext<?>(v7840)
  t136 = zext<?>(v7849)
  t137 = zext<?>(v7858)
  t138 = (v7850 << 0x1e)
  t139 = (v7749 | v7866)
  t140 = (v7880 >> 0x3c)
  t141 = (v7594 >> 0x3b)
  t142 = concat(extract<63:8>(v7889), (extract<7:0>(v7889) & 0x3))
  t143 = concat(0x34ce6f, ((v7905 == 1) ? 0x1 : 0x0))
  t144 = concat(extract<63:8>(v7817), ((v7918 == 1) ? 0x1 : 0x0))
  t145 = concat(0x0, (((v7791 == 1) ? 0x1 : 0x0) & ((v7918 == 1) ? 0x1 : 0x0)))
  t146 = concat(0x0, ((((v7791 == 1) ? 0x1 : 0x0) & ((v7918 == 1) ? 0x1 : 0x0)) | ((v7905 == 1) ? 0x1 : 0x0)))
  t147 = zext<?>(v7936)
  t148 = zext<?>(v7945)
  t149 = concat(extract<63:8>(v7946), ((v7959 == 1) ? 0x1 : 0x0))
  t150 = concat(0x0, ((((~(v7808) & ~(v7812)) == 1) ? 0x1 : 0x0) & ((v7959 == 1) ? 0x1 : 0x0)))
  t151 = concat(0x7fff001fee, (((~(v7972) & ~(v7976)) == 1) ? 0x1 : 0x0))
  t152 = concat(0x7fff001fee, ((((~(v7972) & ~(v7976)) == 1) ? 0x1 : 0x0) | ((((~(v7808) & ~(v7812)) == 1) ? 0x1 : 0x0) & ((v7959 == 1) ? 0x1 : 0x0))))
  t153 = concat(0x7fff001fee, (((((~(v7972) & ~(v7976)) == 1) ? 0x1 : 0x0) | ((((~(v7808) & ~(v7812)) == 1) ? 0x1 : 0x0) & ((v7959 == 1) ? 0x1 : 0x0))) + (extract<7:0>(v7889) & 0x3)))
  t154 = concat(0x0, (((((v7791 == 1) ? 0x1 : 0x0) & ((v7918 == 1) ? 0x1 : 0x0)) | ((v7905 == 1) ? 0x1 : 0x0)) + extract<7:0>(v7882)))
  t155 = (v8124 & v7873)
  t156 = concat(0x0, ((((((v7791 == 1) ? 0x1 : 0x0) & ((v7918 == 1) ? 0x1 : 0x0)) | ((v7905 == 1) ? 0x1 : 0x0)) + extract<7:0>(v7882)) - (((((~(v7972) & ~(v7976)) == 1) ? 0x1 : 0x0) | ((((~(v7808) & ~(v7812)) == 1) ? 0x1 : 0x0) & ((v7959 == 1) ? 0x1 : 0x0))) + (extract<7:0>(v7889) & 0x3))))
  t157 = concat(0x0, (((((((v7791 == 1) ? 0x1 : 0x0) & ((v7918 == 1) ? 0x1 : 0x0)) | ((v7905 == 1) ? 0x1 : 0x0)) + extract<7:0>(v7882)) - (((((~(v7972) & ~(v7976)) == 1) ? 0x1 : 0x0) | ((((~(v7808) & ~(v7812)) == 1) ? 0x1 : 0x0) & ((v7959 == 1) ? 0x1 : 0x0))) + (extract<7:0>(v7889) & 0x3))) + 0x1))
  t158 = zext<?>(v8149)
  t159 = (v8150 << 0x3c)
  t160 = (v8126 - v7636)
  t161 = (v8159 + v8152)
  t162 = (v8167 - v8175)
  t163 = (v8177 + v8185)
  t164 = (v8201 - v8175)
  t165 = (v8203 - v8197)
  t166 = (v8175 + v7636)
  t167 = (v8225 + v8197)
  t168 = (v8241 + v8233)
  t169 = (v8516 * v8524)
  t170 = (v8530 + v8526)
  t171 = (v8526 - v8540)
  t172 = (v8552 + v8544)
  t173 = (v8554 + 0x2eb02)
  t174 = (v8524 * v8574)
  t175 = (v8574 + v8580)
  t176 = (v8580 - v8596)
  t177 = (v8608 + v8600)
  t178 = (v8630 + v8622)
  t179 = (v8576 + v8475)
  t180 = (v8644 + v8540)
  t181 = (v8660 + v8596)
  t182 = (v8692 + v8684)
  t183 = (v8694 + v7986)
  t184 = (v8792 * v8930)
  t185 = (v8936 >> 0x20)
  t186 = (v8945 >> 0x3c)
  t187 = (v8938 >> (zext<64>(extract<7:0>(v8947)) & 0x3f))
  t188 = (v8954 ^ v8932)
  t189 = (v8961 * v8930)
  t190 = (v8968 ^ v8922)
  t191 = (v9051 * v8972)
  t192 = (v9057 ^ v8922)
  t193 = (v9059 ^ v9053)
  t194 = zext<?>(v9073)
  t195 = concat(extract<63:8>(v9074), (extract<7:0>(v9073) ^ 0x89))
  t196 = (v9085 * v8972)
  t197 = (v9091 - v9087)
  t198 = extract<63:56>(v2048)
  t199 = extract<55:48>(v2048)
  t200 = extract<47:40>(v2048)
  t201 = extract<39:32>(v2048)
  t202 = extract<31:24>(v2048)
  t203 = extract<23:16>(v2048)
  t204 = extract<15:8>(v2048)
  t205 = extract<63:56>(v2050)
  t206 = extract<55:48>(v2050)
  t207 = extract<47:40>(v2050)
  t208 = extract<39:32>(v2050)
  t209 = extract<31:24>(v2050)
  t210 = extract<23:16>(v2050)
  t211 = extract<15:8>(v2050)
  t212 = extract<63:56>(v2054)
  t213 = extract<55:48>(v2054)
  t214 = extract<47:40>(v2054)
  t215 = extract<39:32>(v2054)
  t216 = extract<31:24>(v2054)
  t217 = extract<23:16>(v2054)
  t218 = extract<15:8>(v2054)
  t219 = extract<63:56>(v2058)
  t220 = extract<55:48>(v2058)
  t221 = extract<47:40>(v2058)
  t222 = extract<39:32>(v2058)
  t223 = extract<31:24>(v2058)
  t224 = extract<23:16>(v2058)
  t225 = extract<15:8>(v2058)
  t226 = extract<63:56>(v2056)
  t227 = extract<55:48>(v2056)
  t228 = extract<47:40>(v2056)
  t229 = extract<39:32>(v2056)
  t230 = extract<31:24>(v2056)
  t231 = extract<23:16>(v2056)
  t232 = extract<15:8>(v2056)
  t233 = extract<63:56>(v2051)
  t234 = extract<55:48>(v2051)
  t235 = extract<47:40>(v2051)
  t236 = extract<39:32>(v2051)
  t237 = extract<31:24>(v2051)
  t238 = extract<23:16>(v2051)
  t239 = extract<15:8>(v2051)
  t240 = extract<63:56>(v2053)
  t241 = extract<55:48>(v2053)
  t242 = extract<47:40>(v2053)
  t243 = extract<39:32>(v2053)
  t244 = extract<31:24>(v2053)
  t245 = extract<23:16>(v2053)
  t246 = extract<15:8>(v2053)
  t247 = extract<63:56>(v2055)
  t248 = extract<55:48>(v2055)
  t249 = extract<47:40>(v2055)
  t250 = extract<39:32>(v2055)
  t251 = extract<31:24>(v2055)
  t252 = extract<23:16>(v2055)
  t253 = extract<15:8>(v2055)
  t254 = extract<63:56>(v2057)
  t255 = extract<55:48>(v2057)
  t256 = extract<47:40>(v2057)
  t257 = extract<39:32>(v2057)
  t258 = extract<31:24>(v2057)
  t259 = extract<23:16>(v2057)
  t260 = extract<15:8>(v2057)
  t261 = extract<63:56>(v2403)
  t262 = extract<55:48>(v2403)
  t263 = extract<47:40>(v2403)
  t264 = extract<39:32>(v2403)
  t265 = extract<31:24>(v2403)
  t266 = extract<23:16>(v2403)
  t267 = extract<15:8>(v2403)
  t268 = extract<63:56>(v2059)
  t269 = extract<55:48>(v2059)
  t270 = extract<47:40>(v2059)
  t271 = extract<39:32>(v2059)
  t272 = extract<31:24>(v2059)
  t273 = extract<23:16>(v2059)
  t274 = extract<15:8>(v2059)
  t275 = extract<63:56>(v2049)
  t276 = extract<55:48>(v2049)
  t277 = extract<47:40>(v2049)
  t278 = extract<39:32>(v2049)
  t279 = extract<31:24>(v2049)
  t280 = extract<23:16>(v2049)
  t281 = extract<15:8>(v2049)
  t282 = extract<63:56>(v3642)
  t283 = extract<55:48>(v3642)
  t284 = extract<47:40>(v3642)
  t285 = extract<39:32>(v3642)
  t286 = extract<31:24>(v3642)
  t287 = extract<23:16>(v3642)
  t288 = extract<15:8>(v3642)
  t289 = extract<63:56>(v3655)
  t290 = extract<55:48>(v3655)
  t291 = extract<47:40>(v3655)
  t292 = extract<39:32>(v3655)
  t293 = extract<31:24>(v3655)
  t294 = extract<23:16>(v3655)
  t295 = extract<15:8>(v3655)
  t296 = extract<63:56>(v3670)
  t297 = extract<55:48>(v3670)
  t298 = extract<47:40>(v3670)
  t299 = extract<39:32>(v3670)
  t300 = extract<31:24>(v3670)
  t301 = extract<23:16>(v3670)
  t302 = extract<15:8>(v3670)
  t303 = extract<63:56>(v3683)
  t304 = extract<55:48>(v3683)
  t305 = extract<47:40>(v3683)
  t306 = extract<39:32>(v3683)
  t307 = extract<31:24>(v3683)
  t308 = extract<23:16>(v3683)
  t309 = extract<15:8>(v3683)
  t310 = extract<63:56>(v3696)
  t311 = extract<55:48>(v3696)
  t312 = extract<47:40>(v3696)
  t313 = extract<39:32>(v3696)
  t314 = extract<31:24>(v3696)
  t315 = extract<23:16>(v3696)
  t316 = extract<15:8>(v3696)
  t317 = extract<63:56>(v3709)
  t318 = extract<55:48>(v3709)
  t319 = extract<47:40>(v3709)
  t320 = extract<39:32>(v3709)
  t321 = extract<31:24>(v3709)
  t322 = extract<23:16>(v3709)
  t323 = extract<15:8>(v3709)
  t324 = extract<63:56>(v3973)
  t325 = extract<55:48>(v3973)
  t326 = extract<47:40>(v3973)
  t327 = extract<39:32>(v3973)
  t328 = extract<31:24>(v3973)
  t329 = extract<23:16>(v3973)
  t330 = extract<15:8>(v3973)
  t331 = extract<63:56>(v4424)
  t332 = extract<55:48>(v4424)
  t333 = extract<47:40>(v4424)
  t334 = extract<39:32>(v4424)
  t335 = extract<31:24>(v4424)
  t336 = extract<23:16>(v4424)
  t337 = extract<15:8>(v4424)
  t338 = (v4826 - v4833)
  t339 = (extract<31:0>(v4845) & extract<31:0>(v4773))
  t340 = extract<63:56>(v4848)
  t341 = extract<55:48>(v4848)
  t342 = extract<47:40>(v4848)
  t343 = extract<39:32>(v4848)
  t344 = extract<31:24>(v4847)
  t345 = extract<23:16>(v4847)
  t346 = extract<15:8>(v4847)
  t347 = extract<63:56>(v6289)
  t348 = extract<55:48>(v6289)
  t349 = extract<47:40>(v6289)
  t350 = extract<39:32>(v6289)
  t351 = extract<31:24>(v6289)
  t352 = extract<23:16>(v6289)
  t353 = extract<15:8>(v6289)
  t354 = (extract<31:0>(v6374) & 0x2acc06f)
  t355 = (v6358 - v6351)
  t356 = (extract<31:0>(v6367) + zext<?>(v6391))
  t357 = (v6358 - v6406)
  t358 = (v6397 - (v6381 + zext<?>(v6415)))
  t359 = (v6421 + 0x5566037)
  t360 = extract<63:56>(v6632)
  t361 = extract<55:48>(v6632)
  t362 = extract<47:40>(v6632)
  t363 = extract<39:32>(v6632)
  t364 = extract<31:24>(v6632)
  t365 = extract<23:16>(v6632)
  t366 = extract<15:8>(v6632)
  t367 = extract<31:0>(v6668)
  t368 = (v6670 & 0x7ffff)
  t369 = extract<63:56>(v6759)
  t370 = extract<55:48>(v6759)
  t371 = extract<47:40>(v6759)
  t372 = extract<39:32>(v6759)
  t373 = extract<31:24>(v6759)
  t374 = extract<23:16>(v6759)
  t375 = extract<15:8>(v6759)
  t376 = extract<63:56>(v7536)
  t377 = extract<55:48>(v7536)
  t378 = extract<47:40>(v7536)
  t379 = extract<39:32>(v7536)
  t380 = extract<31:24>(v7536)
  t381 = extract<23:16>(v7536)
  t382 = extract<15:8>(v7536)
  t383 = extract<63:56>(v7573)
  t384 = extract<55:48>(v7573)
  t385 = extract<47:40>(v7573)
  t386 = extract<39:32>(v7573)
  t387 = extract<31:24>(v7573)
  t388 = extract<23:16>(v7573)
  t389 = extract<15:8>(v7573)
  t390 = extract<63:56>(v7608)
  t391 = extract<55:48>(v7608)
  t392 = extract<47:40>(v7608)
  t393 = extract<39:32>(v7608)
  t394 = extract<31:24>(v7608)
  t395 = extract<23:16>(v7608)
  t396 = extract<15:8>(v7608)
  t397 = extract<63:56>(v7656)
  t398 = extract<55:48>(v7656)
  t399 = extract<47:40>(v7656)
  t400 = extract<39:32>(v7656)
  t401 = extract<31:24>(v7656)
  t402 = extract<23:16>(v7656)
  t403 = extract<15:8>(v7656)
  t404 = extract<63:56>(v7677)
  t405 = extract<55:48>(v7677)
  t406 = extract<47:40>(v7677)
  t407 = extract<39:32>(v7677)
  t408 = extract<31:24>(v7677)
  t409 = extract<23:16>(v7677)
  t410 = extract<15:8>(v7677)
  t411 = extract<31:0>(v7594)
  t412 = (v7692 & 0xca1714e)
  t413 = (v7695 + v7695)
  t414 = extract<31:0>((v7594 + v7712))
  t415 = (v7714 & 0x3fffffff)
  t416 = -(v7703)
  t417 = extract<31:0>((v7594 + v7728))
  t418 = (v7736 + 0x2ca1714e)
  t419 = (v7739 & 0x3fffffff)
  t420 = (extract<31:0>(v7767) & 0x299cdfc7)
  t421 = (v7719 - 0x2ca1714e)
  t422 = (v7748 - v7719)
  t423 = (extract<31:0>(v7758) + extract<31:0>(v7797))
  t424 = extract<31:0>((v7817 + v7825))
  t425 = (v7827 & 0x3fffffff)
  t426 = (v7827 - v7774)
  t427 = (v7840 - extract<31:0>(v7814))
  t428 = (0x3fffffff & v7849)
  t429 = (v7832 - 0x34ce6fe3)
  t430 = (v7816 & 0x3fffffff)
  t431 = (v7774 + extract<31:0>(v7814))
  t432 = -(v7936)
  t433 = (v7945 & 0x3fffffff)
  t434 = (v7858 - v7832)
  t435 = extract<63:56>(v7986)
  t436 = extract<55:48>(v7986)
  t437 = extract<47:40>(v7986)
  t438 = extract<39:32>(v7986)
  t439 = extract<31:24>(v7986)
  t440 = extract<23:16>(v7986)
  t441 = extract<15:8>(v7986)
  t442 = extract<63:56>(v7999)
  t443 = extract<55:48>(v7999)
  t444 = extract<47:40>(v7999)
  t445 = extract<39:32>(v7999)
  t446 = extract<31:24>(v7999)
  t447 = extract<23:16>(v7999)
  t448 = extract<15:8>(v7999)
  t449 = extract<63:56>(v8012)
  t450 = extract<55:48>(v8012)
  t451 = extract<47:40>(v8012)
  t452 = extract<39:32>(v8012)
  t453 = extract<31:24>(v8012)
  t454 = extract<23:16>(v8012)
  t455 = extract<15:8>(v8012)
  t456 = extract<63:56>(v7228)
  t457 = extract<55:48>(v7228)
  t458 = extract<47:40>(v7228)
  t459 = extract<39:32>(v7228)
  t460 = extract<31:24>(v7228)
  t461 = extract<23:16>(v7228)
  t462 = extract<15:8>(v7228)
  t463 = extract<63:56>(v8036)
  t464 = extract<55:48>(v8036)
  t465 = extract<47:40>(v8036)
  t466 = extract<39:32>(v8036)
  t467 = extract<31:24>(v8036)
  t468 = extract<23:16>(v8036)
  t469 = extract<15:8>(v8036)
  t470 = extract<63:56>(v7498)
  t471 = extract<55:48>(v7498)
  t472 = extract<47:40>(v7498)
  t473 = extract<39:32>(v7498)
  t474 = extract<31:24>(v7498)
  t475 = extract<23:16>(v7498)
  t476 = extract<15:8>(v7498)
  t477 = extract<63:56>(v8071)
  t478 = extract<55:48>(v8071)
  t479 = extract<47:40>(v8071)
  t480 = extract<39:32>(v8071)
  t481 = extract<31:24>(v8071)
  t482 = extract<23:16>(v8071)
  t483 = extract<15:8>(v8071)
  t484 = extract<63:56>(v8084)
  t485 = extract<55:48>(v8084)
  t486 = extract<47:40>(v8084)
  t487 = extract<39:32>(v8084)
  t488 = extract<31:24>(v8084)
  t489 = extract<23:16>(v8084)
  t490 = extract<15:8>(v8084)
  t491 = (((((((v7791 == 1) ? 0x1 : 0x0) & ((v7918 == 1) ? 0x1 : 0x0)) | ((v7905 == 1) ? 0x1 : 0x0)) + extract<7:0>(v7882)) - (((((~(v7972) & ~(v7976)) == 1) ? 0x1 : 0x0) | ((((~(v7808) & ~(v7812)) == 1) ? 0x1 : 0x0) & ((v7959 == 1) ? 0x1 : 0x0))) + (extract<7:0>(v7889) & 0x3))) + 0x1)
  t492 = zext<?>(v8148)
  t493 = extract<63:56>(v8251)
  t494 = extract<55:48>(v8251)
  t495 = extract<47:40>(v8251)
  t496 = extract<39:32>(v8251)
  t497 = extract<31:24>(v8251)
  t498 = extract<23:16>(v8251)
  t499 = extract<15:8>(v8251)
  t500 = extract<63:56>(v8772)
  t501 = extract<55:48>(v8772)
  t502 = extract<47:40>(v8772)
  t503 = extract<39:32>(v8772)
  t504 = extract<31:24>(v8772)
  t505 = extract<23:16>(v8772)
  t506 = extract<15:8>(v8772)
  t507 = extract<63:56>(v8748)
  t508 = extract<55:48>(v8748)
  t509 = extract<47:40>(v8748)
  t510 = extract<39:32>(v8748)
  t511 = extract<31:24>(v8748)
  t512 = extract<23:16>(v8748)
  t513 = extract<15:8>(v8748)
  t514 = extract<63:56>(v8770)
  t515 = extract<55:48>(v8770)
  t516 = extract<47:40>(v8770)
  t517 = extract<39:32>(v8770)
  t518 = extract<31:24>(v8770)
  t519 = extract<23:16>(v8770)
  t520 = extract<15:8>(v8770)
  t521 = extract<63:56>(v8756)
  t522 = extract<55:48>(v8756)
  t523 = extract<47:40>(v8756)
  t524 = extract<39:32>(v8756)
  t525 = extract<31:24>(v8756)
  t526 = extract<23:16>(v8756)
  t527 = extract<15:8>(v8756)
  t528 = extract<63:56>(v8788)
  t529 = extract<55:48>(v8788)
  t530 = extract<47:40>(v8788)
  t531 = extract<39:32>(v8788)
  t532 = extract<31:24>(v8788)
  t533 = extract<23:16>(v8788)
  t534 = extract<15:8>(v8788)
  t535 = extract<63:56>(v8778)
  t536 = extract<55:48>(v8778)
  t537 = extract<47:40>(v8778)
  t538 = extract<39:32>(v8778)
  t539 = extract<31:24>(v8778)
  t540 = extract<23:16>(v8778)
  t541 = extract<15:8>(v8778)
  t542 = extract<63:56>(v8786)
  t543 = extract<55:48>(v8786)
  t544 = extract<47:40>(v8786)
  t545 = extract<39:32>(v8786)
  t546 = extract<31:24>(v8786)
  t547 = extract<23:16>(v8786)
  t548 = extract<15:8>(v8786)
  t549 = extract<7:0>(v8736)
  t550 = (extract<31:0>(v8972) * 0xffffffbc)
  t551 = extract<31:24>(v9073)
  t552 = extract<23:16>(v9073)
  t553 = extract<15:8>(v9073)
  t554 = (extract<7:0>(v9073) ^ 0x89)
  t555 = extract<31:0>(v9078)
  t556 = extract<7:0>(v9087)
  t557 = (0x2 * extract<7:0>(v9087))
  t558 = (0x3 * extract<7:0>(v9087))
  t559 = (0x4 * extract<7:0>(v9087))
  t560 = (0x5 * extract<7:0>(v9087))
  t561 = (0x6 * extract<7:0>(v9087))
  t562 = (0x7 * extract<7:0>(v9087))
  t563 = (0x8 * extract<7:0>(v9087))
  t564 = (0x9 * extract<7:0>(v9087))
  t565 = (0xa * extract<7:0>(v9087))
  t566 = (0xb * extract<7:0>(v9087))
  t567 = (0xc * extract<7:0>(v9087))
  t568 = (0xd * extract<7:0>(v9087))
  t569 = (0xe * extract<7:0>(v9087))
  t570 = (0xf * extract<7:0>(v9087))
  t571 = (0x10 * extract<7:0>(v9087))
  t572 = (0x11 * extract<7:0>(v9087))
  t573 = (0x12 * extract<7:0>(v9087))
  t574 = (0x13 * extract<7:0>(v9087))
  t575 = (0x14 * extract<7:0>(v9087))
  t576 = (0x15 * extract<7:0>(v9087))
  t577 = (0x16 * extract<7:0>(v9087))
  t578 = (0x17 * extract<7:0>(v9087))
  t579 = (0x18 * extract<7:0>(v9087))
  t580 = (0x19 * extract<7:0>(v9087))
  t581 = (0x1a * extract<7:0>(v9087))
  t582 = (0x1b * extract<7:0>(v9087))
  t583 = (0x1c * extract<7:0>(v9087))
  t584 = (0x1d * extract<7:0>(v9087))
  t585 = (0x1e * extract<7:0>(v9087))
  t586 = (0x1f * extract<7:0>(v9087))
  t587 = (0x20 * extract<7:0>(v9087))
  t588 = (0x21 * extract<7:0>(v9087))
  t589 = (0x22 * extract<7:0>(v9087))
  t590 = (0x23 * extract<7:0>(v9087))
  t591 = (0x24 * extract<7:0>(v9087))
  t592 = (0x25 * extract<7:0>(v9087))
  t593 = (0x26 * extract<7:0>(v9087))
  t594 = (0x27 * extract<7:0>(v9087))
  t595 = (0x28 * extract<7:0>(v9087))
  t596 = (0x29 * extract<7:0>(v9087))
  t597 = (0x2a * extract<7:0>(v9087))
  t598 = (0x2b * extract<7:0>(v9087))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1400606c5: mov rax, qword ptr [r12]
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
    r10 = v2824;

    // 0x141c7b386: mov rax, r8
    rax = v2903;

    // 0x141c7b3a0: add r9, rcx
    r9 = v2935;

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

    // 0x141c7b66a: add rcx, r9
    rcx = v3772;

    // 0x141c7b684: mov r14, qword ptr [rbp - 0x60]
    r14 = v3276;

    // 0x141c7b6a9: mov rsi, r8
    rsi = v2903;

    // 0x141c7b6c3: add rcx, r9
    rcx = v3863;

    // 0x141c7b703: mov rax, qword ptr [rbp - 0xa0]
    rax = v3228;

    // 0x141c7b70a: sub rax, r11
    rax = v3952;

    // 0x141c7b714: add rbx, rax
    rbx = t1;

    // 0x141c7b751: imul r10, rdx
    r10 = v4041;

    // 0x141c7b775: mov rsi, qword ptr [rbp - 0x10]
    rsi = v2856;

    // 0x141c7b779: imul rcx, rsi
    rcx = v4080;

    // 0x141c7b7a3: mov r11, qword ptr [rbp - 8]
    r11 = v2822;

    // 0x141c7b7ab: add r10, rdx
    r10 = v4137;

    // 0x141c7b7d8: imul rdx, rsi
    rdx = v4187;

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

    // 0x141c7bad3: imul r9, rax
    r9 = v5083;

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
    r9 = t50;

    // 0x141c7bb7a: mov rcx, r10
    rcx = v5271;

    // 0x141c7bb7d: sub rcx, r9
    rcx = t51;

    // 0x141c7bb8a: add r15, rcx
    r15 = t52;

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
    rsi = t53;

    // 0x141c7bc5f: imul rsi, rdx
    rsi = v5533;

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
    rcx = t54;

    // 0x141c7bcf8: sub rcx, rsi
    rcx = t55;

    // 0x141c7bd05: add rdi, rcx
    rdi = t56;

    // 0x141c7bd0c: mov rax, qword ptr [rbp - 0x30]
    rax = v4699;

    // 0x141c7bd18: mov rax, qword ptr [rbp - 0x28]
    rax = v4714;

    // 0x141c7bd24: mov rax, qword ptr [rbp - 0x48]
    rax = v4729;

    // 0x141c7bd36: mov r9, rax
    r9 = v5799;

    // 0x141c7bd39: xor r9, r8
    r9 = v5801;

    // 0x141c7bd40: mov rcx, r9
    rcx = v5812;

    // 0x141c7bd47: mov rdx, r9
    rdx = v5812;

    // 0x141c7bd5e: mov r11, rax
    r11 = v5799;

    // 0x141c7bd61: xor r11, r10
    r11 = v5848;

    // 0x141c7bd68: mov rcx, r11
    rcx = v5859;

    // 0x141c7bd6f: mov r9, r11
    r9 = v5859;

    // 0x141c7bd91: mov r10, rax
    r10 = v5799;

    // 0x141c7bd94: xor r10, r8
    r10 = v5910;

    // 0x141c7bd9b: mov rcx, r10
    rcx = v5921;

    // 0x141c7bda2: mov r11, r10
    r11 = v5921;

    // 0x141c7bdd7: mov r10, qword ptr [rbp - 8]
    r10 = v2822;

    // 0x141c7bdde: lea r14, [rsi + rdi]
    r14 = v5554;

    // 0x141c7bde2: add r14, r15
    r14 = t57;

    // 0x141c7bdef: sub r8, r14
    r8 = t58;

    // 0x141c7be0d: mov r10, rax
    r10 = v5799;

    // 0x141c7be14: xor r10, r9
    r10 = v6043;

    // 0x141c7be1b: mov rcx, r10
    rcx = v6065;

    // 0x141c7be22: mov r11, r10
    r11 = v6065;

    // 0x141c7be53: mov r11, r9
    r11 = v6128;

    // 0x141c7be60: xor rax, r9
    rax = v6137;

    // 0x141c7be67: mov rcx, rax
    rcx = v6146;

    // 0x141c7be6e: mov rbx, rax
    rbx = v6146;

    // 0x141c7be86: mov rcx, rbx
    rcx = v6186;

    // 0x141c7be89: sub rcx, r15
    rcx = t59;

    // 0x141c7be8c: sub rcx, rsi
    rcx = t60;

    // 0x141c7be8f: sub rcx, rdi
    rcx = v6214;

    // 0x141c7be92: sub rcx, r8
    rcx = v6222;

    // 0x141c7be9f: add rax, rcx
    rax = t61;

    // 0x141c7bea2: add r14, qword ptr [rbp - 0xa8]
    r14 = t62;

    // 0x141c7bea9: add r14, r8
    r14 = v6248;

    // 0x141c7bec1: add r14, rcx
    r14 = t63;

    // 0x141c7bec4: add r14, rax
    r14 = v6281;

    // 0x141c7bed8: mov rdi, qword ptr [rbp - 0x80]
    rdi = v4424;

    // 0x141c7bedc: and rcx, rdi
    rcx = t64;

    // 0x141c7bedf: add rcx, rcx
    rcx = t65;

    // 0x141c7beec: add rax, rdi
    rax = t66;

    // 0x141c7beef: mov rdx, rax
    rdx = v6329;

    // 0x141c7bef2: sub rax, rcx
    rax = t67;

    // 0x141c7bef5: mov rsi, rdi
    rsi = v6310;

    // 0x141c7bf02: and rsi, r9
    rsi = t68;

    // 0x141c7bf05: and rdx, r9
    rdx = t69;

    // 0x141c7bf08: mov rcx, rdi
    rcx = v6310;

    // 0x141c7bf0b: shr rcx, 0x25
    rcx = t70;

    // 0x141c7bf0f: shr rdi, 0x24
    rdi = t71;

    // 0x141c7bf13: and edi, 0x2acc06f
    rdi = t72;

    // 0x141c7bf1c: adc ecx, 0
    rcx = t73;

    // 0x141c7bf1f: and rax, r9
    rax = t74;

    // 0x141c7bf25: sbb ecx, edi
    rcx = t75;

    // 0x141c7bf27: add ecx, 0x5566037
    rcx = t76;

    // 0x141c7bf2d: shl rcx, 0x25
    rcx = t77;

    // 0x141c7bf31: or rcx, rax
    rcx = t78;

    // 0x141c7bf34: mov r9, r12
    r9 = v5518;

    // 0x141c7bf40: mov rsi, qword ptr [rbp - 0x38]
    rsi = v3642;

    // 0x141c7bf44: mov r8, rsi
    r8 = v6472;

    // 0x141c7bf4e: and rsi, rax
    rsi = t79;

    // 0x141c7bf54: or rdx, rsi
    rdx = t80;

    // 0x141c7bf57: mov rdi, qword ptr [rbp - 0x20]
    rdi = v5200;

    // 0x141c7bf5b: mov r10, qword ptr [rbp - 0x78]
    r10 = v5063;

    // 0x141c7bf5f: or rdi, r10
    rdi = v6496;

    // 0x141c7bf62: sub r8, rcx
    r8 = t81;

    // 0x141c7bf65: mov rsi, rdi
    rsi = v6498;

    // 0x141c7bf6c: imul rsi, r8
    rsi = v6505;

    // 0x141c7bf70: sub rdx, rcx
    rdx = t82;

    // 0x141c7bf73: add rcx, rsi
    rcx = t83;

    // 0x141c7bf76: sub rdx, rsi
    rdx = t84;

    // 0x141c7bf79: sub r8, rsi
    r8 = t85;

    // 0x141c7bf7c: mov r12, qword ptr [rbp - 0x18]
    r12 = v5541;

    // 0x141c7bf80: imul rdx, r12
    rdx = v6546;

    // 0x141c7bf84: add rcx, rdx
    rcx = t86;

    // 0x141c7bf87: mov rsi, r8
    rsi = v6554;

    // 0x141c7bf8a: sub rsi, rdx
    rsi = t87;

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
    rdx = t88;

    // 0x141c7bfcf: and edx, ecx
    rdx = t89;

    // 0x141c7bfd1: add rdx, qword ptr [rbp - 0xd8]
    rdx = t90;

    // 0x141c7bfd8: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v3973;

    // 0x141c7bfdf: mov rcx, rsi
    rcx = v6689;

    // 0x141c7bfe2: imul rcx, rdi
    rcx = v6691;

    // 0x141c7bfe6: sub rdx, rcx
    rdx = t91;

    // 0x141c7bfe9: sub rsi, rcx
    rsi = t92;

    // 0x141c7bfec: mov rdi, rsi
    rdi = v6705;

    // 0x141c7bfef: mov rsi, qword ptr [rbp - 0x50]
    rsi = v3937;

    // 0x141c7bff3: add rsi, qword ptr [rbp - 0x98]
    rsi = v3188;

    // 0x141c7bffa: add rsi, rcx
    rsi = t93;

    // 0x141c7bffd: imul rdx, r12
    rdx = v6697;

    // 0x141c7c001: mov rcx, rdi
    rcx = v6713;

    // 0x141c7c004: sub rcx, rdx
    rcx = t94;

    // 0x141c7c007: add rsi, rdx
    rsi = t95;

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
    rax = t96;

    // 0x141c7c111: or rdx, rax
    rdx = v7057;

    // 0x141c7c12f: imul r11, rdx
    r11 = t97;

    // 0x141c7c13d: imul rax, rdx
    rax = t98;

    // 0x141c7c141: add r11, rcx
    r11 = t99;

    // 0x141c7c144: imul r11, r10
    r11 = v7093;

    // 0x141c7c148: add rax, rcx
    rax = t100;

    // 0x141c7c14b: sub rax, r11
    rax = t101;

    // 0x141c7c14e: mov rbx, qword ptr [rbp - 0x20]
    rbx = v5200;

    // 0x141c7c156: mov r8, r13
    r8 = v6606;

    // 0x141c7c159: mov rdx, r13
    rdx = v6606;

    // 0x141c7c15c: or rdx, r12
    rdx = v6562;

    // 0x141c7c15f: lea rsi, [rcx + rdi]
    rsi = t102;

    // 0x141c7c163: sub rsi, r11
    rsi = t103;

    // 0x141c7c166: sub rsi, rax
    rsi = v7140;

    // 0x141c7c169: imul rsi, rdx
    rsi = v7148;

    // 0x141c7c177: imul rdx, rdi
    rdx = t104;

    // 0x141c7c17b: add rdx, rcx
    rdx = t105;

    // 0x141c7c17e: sub rdx, r11
    rdx = t106;

    // 0x141c7c181: add r11, qword ptr [rbp - 0x128]
    r11 = t107;

    // 0x141c7c188: sub rdx, rax
    rdx = v7174;

    // 0x141c7c18b: add r11, rax
    r11 = v7182;

    // 0x141c7c18e: sub rdx, rsi
    rdx = t108;

    // 0x141c7c191: add r11, rsi
    r11 = t109;

    // 0x141c7c194: mov rdi, qword ptr [rbp - 0x38]
    rdi = v6586;

    // 0x141c7c19c: add r11, rdx
    r11 = v7214;

    // 0x141c7c19f: mov rcx, qword ptr [rbp - 0x40]
    rcx = v2794;

    // 0x141c7c1af: or r13, qword ptr [rbp - 0x138]
    r13 = v2881;

    // 0x141c7c1bc: mov rdx, r14
    rdx = v6668;

    // 0x141c7c1bf: shr rdx, cl
    rdx = t110;

    // 0x141c7c1c2: mov rax, qword ptr [rbp - 0x118]
    rax = v3670;

    // 0x141c7c1c9: sub rax, rdx
    rax = t111;

    // 0x141c7c1cc: or r13, r8
    r13 = v7127;

    // 0x141c7c1cf: mov r14, r8
    r14 = v7127;

    // 0x141c7c1d2: mov r12, rdi
    r12 = v7222;

    // 0x141c7c1d5: or r12, r13
    r12 = v7292;

    // 0x141c7c1f8: mov rcx, r15
    rcx = v6780;

    // 0x141c7c1fb: mov r8, qword ptr [rbp - 0x98]
    r8 = v3188;

    // 0x141c7c205: mov rsi, rcx
    rsi = v7330;

    // 0x141c7c208: imul rsi, r10
    rsi = v7338;

    // 0x141c7c20c: mov r10, qword ptr [rbp - 0xa0]
    r10 = v3228;

    // 0x141c7c216: add rax, r10
    rax = v7346;

    // 0x141c7c21d: add rsi, rax
    rsi = v7340;

    // 0x141c7c226: mov rsi, qword ptr [rbp - 0x110]
    rsi = v3898;

    // 0x141c7c22d: add rsi, r10
    rsi = v7390;

    // 0x141c7c230: add r9, r10
    r9 = v7346;

    // 0x141c7c233: sub rsi, rax
    rsi = v7392;

    // 0x141c7c236: sub r9, rax
    r9 = v7400;

    // 0x141c7c239: imul rsi, qword ptr [rbp - 0x18]
    rsi = v7408;

    // 0x141c7c23e: add r8, rsi
    r8 = v7424;

    // 0x141c7c24b: add r8, rcx
    r8 = v7428;

    // 0x141c7c24e: sub r9, rcx
    r9 = v7444;

    // 0x141c7c255: add r9, r8
    r9 = v7456;

    // 0x141c7c258: mov rcx, qword ptr [rbp - 0x90]
    rcx = v3683;

    // 0x141c7c25f: sub rcx, rdx
    rcx = t112;

    // 0x141c7c266: add r12, rdx
    r12 = v7275;

    // 0x141c7c269: mov rsi, qword ptr [rbp - 0x30]
    rsi = v5769;

    // 0x141c7c26d: sub rsi, rdx
    rsi = t113;

    // 0x141c7c270: sub rsi, rcx
    rsi = v7508;

    // 0x141c7c277: add rsi, rcx
    rsi = v7494;

    // 0x141c7c27a: add rsi, rdx
    rsi = v7275;

    // 0x141c7c281: mov rax, qword ptr [rbp - 0x130]
    rax = v3696;

    // 0x141c7c288: mov rcx, qword ptr [rbp - 0x10]
    rcx = v5784;

    // 0x141c7c28c: sub rcx, rax
    rcx = t114;

    // 0x141c7c28f: mov rdx, rdi
    rdx = v7222;

    // 0x141c7c296: add rcx, rax
    rcx = v7555;

    // 0x141c7c29d: mov rax, qword ptr [rbp - 0x28]
    rax = v5799;

    // 0x141c7c2a1: mov rdi, qword ptr [rbp - 0x80]
    rdi = v4424;

    // 0x141c7c2a5: sub rax, rdi
    rax = t115;

    // 0x141c7c2ac: add rax, rdi
    rax = v7594;

    // 0x141c7c2c5: mov rax, qword ptr [rbp - 0x58]
    rax = v3709;

    // 0x141c7c2c9: sub rax, r13
    rax = t116;

    // 0x141c7c2d6: add rax, rcx
    rax = t117;

    // 0x141c7c2dd: mov rcx, qword ptr [rbp - 8]
    rcx = v6498;

    // 0x141c7c2e1: imul rcx, rax
    rcx = v7656;

    // 0x141c7c2e9: mov eax, edi
    rax = t118;

    // 0x141c7c2eb: and eax, 0xca1714e
    rax = t119;

    // 0x141c7c2f0: add eax, eax
    rax = t120;

    // 0x141c7c2f7: lea ebx, [rdi + rsi]
    rbx = t121;

    // 0x141c7c300: and ebx, r8d
    rbx = t122;

    // 0x141c7c303: neg eax
    rax = t123;

    // 0x141c7c305: lea r14d, [rdi + rax]
    r14 = t124;

    // 0x141c7c309: add r14d, 0x2ca1714e
    r14 = t125;

    // 0x141c7c310: and r14d, r8d
    r14 = t126;

    // 0x141c7c313: mov rcx, rdi
    rcx = v7594;

    // 0x141c7c316: shr rcx, 0x1e
    rcx = t127;

    // 0x141c7c31a: mov rax, rdi
    rax = v7594;

    // 0x141c7c31d: shr rax, 0x1d
    rax = t128;

    // 0x141c7c321: and eax, 0x299cdfc7
    rax = t129;

    // 0x141c7c32a: setb dl
    rdx = t130;

    // 0x141c7c332: seta sil
    rsi = t131;

    // 0x141c7c336: add ecx, edx
    rcx = t132;

    // 0x141c7c33e: lea r10d, [rcx + r15]
    r10 = t133;

    // 0x141c7c342: mov ebx, r10d
    rbx = t133;

    // 0x141c7c345: and ebx, r8d
    rbx = t134;

    // 0x141c7c348: sub r10d, eax
    r10 = t135;

    // 0x141c7c34b: sub r10d, esi
    r10 = t136;

    // 0x141c7c34e: and r8d, r10d
    r8 = t137;

    // 0x141c7c351: shl r10, 0x1e
    r10 = t138;

    // 0x141c7c355: or r14, r10
    r14 = t139;

    // 0x141c7c358: mov r10, rdi
    r10 = v7594;

    // 0x141c7c35b: shr r10, 0x3c
    r10 = t140;

    // 0x141c7c35f: shr rdi, 0x3b
    rdi = t141;

    // 0x141c7c363: and dil, 3
    rdi = t142;

    // 0x141c7c36a: setb r15b
    r15 = t143;

    // 0x141c7c374: sete cl
    rcx = t144;

    // 0x141c7c377: and dl, cl
    rdx = t145;

    // 0x141c7c379: or dl, r15b
    rdx = t146;

    // 0x141c7c37c: add eax, esi
    rax = t147;

    // 0x141c7c37e: neg eax
    rax = t148;

    // 0x141c7c385: sete al
    rax = t149;

    // 0x141c7c388: and sil, al
    rsi = t150;

    // 0x141c7c38e: mov rax, qword ptr [rbp - 0xf0]
    rax = v4744;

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
    rcx = t151;

    // 0x141c7c3fa: or cl, sil
    rcx = t152;

    // 0x141c7c3fd: add cl, dil
    rcx = t153;

    // 0x141c7c400: add dl, r10b
    rdx = t154;

    // 0x141c7c40d: and rsi, r14
    rsi = t155;

    // 0x141c7c410: sub dl, cl
    rdx = t156;

    // 0x141c7c412: inc dl
    rdx = t157;

    // 0x141c7c414: movzx ecx, dl
    rcx = t158;

    // 0x141c7c417: shl rcx, 0x3c
    rcx = t159;

    // 0x141c7c41b: sub rsi, r13
    rsi = t160;

    // 0x141c7c41e: add rsi, rcx
    rsi = t161;

    // 0x141c7c421: mov rdi, qword ptr [rbp - 8]
    rdi = v7677;

    // 0x141c7c425: sub rsi, rdi
    rsi = t162;

    // 0x141c7c432: add rsi, rcx
    rsi = t163;

    // 0x141c7c435: mov r11, qword ptr [rbp - 0x18]
    r11 = v5541;

    // 0x141c7c439: imul rsi, r11
    rsi = v8187;

    // 0x141c7c43d: mov rcx, qword ptr [rbp - 0x58]
    rcx = v7656;

    // 0x141c7c441: sub rcx, rdi
    rcx = t164;

    // 0x141c7c444: sub rcx, rsi
    rcx = t165;

    // 0x141c7c44f: mov rdx, rcx
    rdx = v8219;

    // 0x141c7c452: add rdi, r13
    rdi = t166;

    // 0x141c7c455: add rdi, rsi
    rdi = t167;

    // 0x141c7c462: add rcx, rdi
    rcx = t168;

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

    // 0x141c7c4c8: add rsi, rax
    rsi = v8348;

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
    r10 = t169;

    // 0x141c7c583: add rax, r10
    rax = t170;

    // 0x141c7c586: imul rax, qword ptr [rbp - 0x78]
    rax = v8532;

    // 0x141c7c58b: sub r10, rax
    r10 = t171;

    // 0x141c7c598: add rdx, r10
    rdx = t172;

    // 0x141c7c59b: add rdx, 0x2eb02
    rdx = t173;

    // 0x141c7c5b0: imul rcx, rsi
    rcx = t174;

    // 0x141c7c5b4: sub r10, rdx
    r10 = v8544;

    // 0x141c7c5b7: add rsi, r10
    rsi = t175;

    // 0x141c7c5ba: imul rsi, r11
    rsi = v8588;

    // 0x141c7c5be: sub r10, rsi
    r10 = t176;

    // 0x141c7c5cb: add rdi, r10
    rdi = t177;

    // 0x141c7c5d2: sub r10, rdi
    r10 = v8600;

    // 0x141c7c5df: add r8, r10
    r8 = t178;

    // 0x141c7c5e6: add rcx, r9
    rcx = t179;

    // 0x141c7c5e9: add rcx, rax
    rcx = t180;

    // 0x141c7c5ec: add rcx, rdx
    rcx = v8652;

    // 0x141c7c5ef: add rcx, rsi
    rcx = t181;

    // 0x141c7c5f2: add rcx, rdi
    rcx = v8668;

    // 0x141c7c5f5: add rcx, r8
    rcx = v8676;

    // 0x141c7c602: add rax, rcx
    rax = t182;

    // 0x141c7c605: add rax, rbx
    rax = t183;

    // 0x141c7c60f: pop rbp
    rbp = v2057;

    // 0x1403b9b0a: mov rsp, r12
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

    // 0x14004b841: mov r12, r9
    r12 = v8766;

    // 0x14004b844: mov r14, r8
    r14 = v8742;

    // 0x14004b847: mov r13, rdx
    r13 = v8792;

    // 0x14004b84e: movabs rbx, 0xaadba254931fb033
    rbx = 0xaadba254931fb033;

    // 0x14004b862: imul rdx, rax
    rdx = t184;

    // 0x14004b866: mov rbp, rdx
    rbp = v8932;

    // 0x14004b869: shr rbp, 0x20
    rbp = t185;

    // 0x14004b86d: mov rcx, rdx
    rcx = v8932;

    // 0x14004b870: shr rcx, 0x3c
    rcx = t186;

    // 0x14004b874: shr rbp, cl
    rbp = t187;

    // 0x14004b877: xor rbp, rdx
    rbp = t188;

    // 0x14004b87a: imul rbp, rax
    rbp = t189;

    // 0x14004b87e: xor rbp, r13
    rbp = t190;

    // 0x14004b881: lea r15, [rsp + 0x60]
    r15 = 0x7fff001fea00;

    // 0x14004b88d: lea rdi, [rsp + 0x50]
    rdi = 0x7fff001fe9f0;

    // 0x14004b8b2: imul rax, rbp
    rax = t191;

    // 0x14004b8c0: xor rcx, r13
    rcx = t192;

    // 0x14004b8c3: xor rcx, rax
    rcx = t193;

    // 0x14004b8c6: imul edx, ebp, -0x44
    rdx = t194;

    // 0x14004b8c9: xor dl, 0x89
    rdx = t195;

    // 0x14004b8d6: imul rax, rbp
    rax = t196;

    // 0x14004b8e1: sub r9, rax
    r9 = t197;

    // 0x14004b8eb: xor r8d, r8d
    r8 = 0x0;

    // 0x14004b8ee: call r9
    rsp = 0x7fff001fe998;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t198;
    *(uint8_t*)0x7fff001fee4e = t199;
    *(uint8_t*)0x7fff001fee4d = t200;
    *(uint8_t*)0x7fff001fee4c = t201;
    *(uint8_t*)0x7fff001fee4b = t202;
    *(uint8_t*)0x7fff001fee4a = t203;
    *(uint8_t*)0x7fff001fee49 = t204;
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
    *(uint8_t*)0x7fff001fee77 = t205;
    *(uint8_t*)0x7fff001fee76 = t206;
    *(uint8_t*)0x7fff001fee75 = t207;
    *(uint8_t*)0x7fff001fee74 = t208;
    *(uint8_t*)0x7fff001fee73 = t209;
    *(uint8_t*)0x7fff001fee72 = t210;
    *(uint8_t*)0x7fff001fee71 = t211;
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
    *(uint8_t*)0x7fff001fee97 = t212;
    *(uint8_t*)0x7fff001fee96 = t213;
    *(uint8_t*)0x7fff001fee95 = t214;
    *(uint8_t*)0x7fff001fee94 = t215;
    *(uint8_t*)0x7fff001fee93 = t216;
    *(uint8_t*)0x7fff001fee92 = t217;
    *(uint8_t*)0x7fff001fee91 = t218;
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
    *(uint8_t*)0x7fff001feecf = t219;
    *(uint8_t*)0x7fff001feece = t220;
    *(uint8_t*)0x7fff001feecd = t221;
    *(uint8_t*)0x7fff001feecc = t222;
    *(uint8_t*)0x7fff001feecb = t223;
    *(uint8_t*)0x7fff001feeca = t224;
    *(uint8_t*)0x7fff001feec9 = t225;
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
    *(uint8_t*)0x7fff001fee27 = t226;
    *(uint8_t*)0x7fff001fee26 = t227;
    *(uint8_t*)0x7fff001fee25 = t228;
    *(uint8_t*)0x7fff001fee24 = t229;
    *(uint8_t*)0x7fff001fee23 = t230;
    *(uint8_t*)0x7fff001fee22 = t231;
    *(uint8_t*)0x7fff001fee21 = t232;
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
    *(uint8_t*)0x7fff001fef2f = t233;
    *(uint8_t*)0x7fff001fef2e = t234;
    *(uint8_t*)0x7fff001fef2d = t235;
    *(uint8_t*)0x7fff001fef2c = t236;
    *(uint8_t*)0x7fff001fef2b = t237;
    *(uint8_t*)0x7fff001fef2a = t238;
    *(uint8_t*)0x7fff001fef29 = t239;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t240;
    *(uint8_t*)0x7fff001fef3e = t241;
    *(uint8_t*)0x7fff001fef3d = t242;
    *(uint8_t*)0x7fff001fef3c = t243;
    *(uint8_t*)0x7fff001fef3b = t244;
    *(uint8_t*)0x7fff001fef3a = t245;
    *(uint8_t*)0x7fff001fef39 = t246;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t247;
    *(uint8_t*)0x7fff001fef46 = t248;
    *(uint8_t*)0x7fff001fef45 = t249;
    *(uint8_t*)0x7fff001fef44 = t250;
    *(uint8_t*)0x7fff001fef43 = t251;
    *(uint8_t*)0x7fff001fef42 = t252;
    *(uint8_t*)0x7fff001fef41 = t253;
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
    *(uint8_t*)0x7fff001fef67 = t254;
    *(uint8_t*)0x7fff001fef66 = t255;
    *(uint8_t*)0x7fff001fef65 = t256;
    *(uint8_t*)0x7fff001fef64 = t257;
    *(uint8_t*)0x7fff001fef63 = t258;
    *(uint8_t*)0x7fff001fef62 = t259;
    *(uint8_t*)0x7fff001fef61 = t260;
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
    *(uint8_t*)0x7fff001fef97 = t261;
    *(uint8_t*)0x7fff001fef96 = t262;
    *(uint8_t*)0x7fff001fef95 = t263;
    *(uint8_t*)0x7fff001fef94 = t264;
    *(uint8_t*)0x7fff001fef93 = t265;
    *(uint8_t*)0x7fff001fef92 = t266;
    *(uint8_t*)0x7fff001fef91 = t267;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t268;
    *(uint8_t*)0x7fff001fef9e = t269;
    *(uint8_t*)0x7fff001fef9d = t270;
    *(uint8_t*)0x7fff001fef9c = t271;
    *(uint8_t*)0x7fff001fef9b = t272;
    *(uint8_t*)0x7fff001fef9a = t273;
    *(uint8_t*)0x7fff001fef99 = t274;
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
    *(uint8_t*)0x7fff001fefb7 = t275;
    *(uint8_t*)0x7fff001fefb6 = t276;
    *(uint8_t*)0x7fff001fefb5 = t277;
    *(uint8_t*)0x7fff001fefb4 = t278;
    *(uint8_t*)0x7fff001fefb3 = t279;
    *(uint8_t*)0x7fff001fefb2 = t280;
    *(uint8_t*)0x7fff001fefb1 = t281;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x14045f680: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1400606d6: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1400606e7: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141c7b2ff: push rbp
    *(uint8_t*)0x7fff001fee37 = t254;
    *(uint8_t*)0x7fff001fee36 = t255;
    *(uint8_t*)0x7fff001fee35 = t256;
    *(uint8_t*)0x7fff001fee34 = t257;
    *(uint8_t*)0x7fff001fee33 = t258;
    *(uint8_t*)0x7fff001fee32 = t259;
    *(uint8_t*)0x7fff001fee31 = t260;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141c7b333: cmp r13, rax
    *(bytes<0>*)<sym> = 0xb896ec64837e790e;

    // 0x141c7b33c: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v2822;

    // 0x141c7b354: cmp r13, rax
    *(bytes<0>*)<sym> = 0x1cb0f25aeaecfcc8;

    // 0x141c7b35a: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v2856;

    // 0x141c7b368: cmp r13, rax
    *(bytes<0>*)<sym> = 0x1cb0f25aeaecfcc7;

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
    *(uint8_t*)0x7fff001fed17 = 0x86;
    *(uint8_t*)0x7fff001fed16 = 0xc;
    *(uint8_t*)0x7fff001fed15 = 0x41;
    *(uint8_t*)0x7fff001fed14 = 0xf0;
    *(uint8_t*)0x7fff001fed13 = 0xb;
    *(uint8_t*)0x7fff001fed12 = 0x80;
    *(uint8_t*)0x7fff001fed11 = 0xb1;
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
    *(uint8_t*)0x7fff001fed0f = 0x53;
    *(uint8_t*)0x7fff001fed0e = 0x34;
    *(uint8_t*)0x7fff001fed0d = 0xc7;
    *(uint8_t*)0x7fff001fed0c = 0xb8;
    *(uint8_t*)0x7fff001fed0b = 0x80;
    *(uint8_t*)0x7fff001fed0a = 0xc7;
    *(uint8_t*)0x7fff001fed09 = 0x46;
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
    *(bytes<0>*)<sym> = 0xffffffe9fd38f865;

    // 0x141c7b5c8: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x129896b1d17a1eaa;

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
    *(uint8_t*)0x7fff001fedff = t282;
    *(uint8_t*)0x7fff001fedfe = t283;
    *(uint8_t*)0x7fff001fedfd = t284;
    *(uint8_t*)0x7fff001fedfc = t285;
    *(uint8_t*)0x7fff001fedfb = t286;
    *(uint8_t*)0x7fff001fedfa = t287;
    *(uint8_t*)0x7fff001fedf9 = t288;
    *(uint64_t*)0x7fff001fedf8 = v3642;

    // 0x141c7b5e4: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t289;
    *(uint8_t*)0x7fff001fed3e = t290;
    *(uint8_t*)0x7fff001fed3d = t291;
    *(uint8_t*)0x7fff001fed3c = t292;
    *(uint8_t*)0x7fff001fed3b = t293;
    *(uint8_t*)0x7fff001fed3a = t294;
    *(uint8_t*)0x7fff001fed39 = t295;
    *(uint64_t*)0x7fff001fed38 = v3655;

    // 0x141c7b5fb: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = t296;
    *(uint8_t*)0x7fff001fed1e = t297;
    *(uint8_t*)0x7fff001fed1d = t298;
    *(uint8_t*)0x7fff001fed1c = t299;
    *(uint8_t*)0x7fff001fed1b = t300;
    *(uint8_t*)0x7fff001fed1a = t301;
    *(uint8_t*)0x7fff001fed19 = t302;
    *(uint64_t*)0x7fff001fed18 = v3670;

    // 0x141c7b60a: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t303;
    *(uint8_t*)0x7fff001feda6 = t304;
    *(uint8_t*)0x7fff001feda5 = t305;
    *(uint8_t*)0x7fff001feda4 = t306;
    *(uint8_t*)0x7fff001feda3 = t307;
    *(uint8_t*)0x7fff001feda2 = t308;
    *(uint8_t*)0x7fff001feda1 = t309;
    *(uint64_t*)0x7fff001feda0 = v3683;

    // 0x141c7b619: mov qword ptr [rbp - 0x130], rsi
    *(uint8_t*)0x7fff001fed07 = t310;
    *(uint8_t*)0x7fff001fed06 = t311;
    *(uint8_t*)0x7fff001fed05 = t312;
    *(uint8_t*)0x7fff001fed04 = t313;
    *(uint8_t*)0x7fff001fed03 = t314;
    *(uint8_t*)0x7fff001fed02 = t315;
    *(uint8_t*)0x7fff001fed01 = t316;
    *(uint64_t*)0x7fff001fed00 = v3696;

    // 0x141c7b628: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t317;
    *(uint8_t*)0x7fff001fedde = t318;
    *(uint8_t*)0x7fff001feddd = t319;
    *(uint8_t*)0x7fff001feddc = t320;
    *(uint8_t*)0x7fff001feddb = t321;
    *(uint8_t*)0x7fff001fedda = t322;
    *(uint8_t*)0x7fff001fedd9 = t323;
    *(uint64_t*)0x7fff001fedd8 = v3709;

    // 0x141c7b63b: mov qword ptr [rcx + r9], rsi
    *(uint8_t*)0x7fff001ff037 = t310;
    *(uint8_t*)0x7fff001ff036 = t311;
    *(uint8_t*)0x7fff001ff035 = t312;
    *(uint8_t*)0x7fff001ff034 = t313;
    *(uint8_t*)0x7fff001ff033 = t314;
    *(uint8_t*)0x7fff001ff032 = t315;
    *(uint8_t*)0x7fff001ff031 = t316;
    *(uint64_t*)0x7fff001ff030 = v3696;

    // 0x141c7b698: mov qword ptr [rsi + rcx], r9
    *(uint8_t*)0x7fff001ff02f = 0x0;
    *(uint8_t*)0x7fff001ff02e = 0x0;
    *(uint8_t*)0x7fff001ff02d = 0x0;
    *(uint8_t*)0x7fff001ff02c = 0x1;
    *(uint8_t*)0x7fff001ff02b = 0x40;
    *(uint8_t*)0x7fff001ff02a = 0x32;
    *(uint8_t*)0x7fff001ff029 = 0x94;
    *(uint64_t*)0x7fff001ff028 = v3809;

    // 0x141c7b6e3: mov qword ptr [rbp - 0x110], r9
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x1;
    *(uint8_t*)0x7fff001fed23 = 0x40;
    *(uint8_t*)0x7fff001fed22 = 0x2;
    *(uint8_t*)0x7fff001fed21 = 0x23;
    *(uint64_t*)0x7fff001fed20 = v3898;

    // 0x141c7b6f4: mov qword ptr [rsi + rcx], r9
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x0;
    *(uint8_t*)0x7fff001ff024 = 0x1;
    *(uint8_t*)0x7fff001ff023 = 0x40;
    *(uint8_t*)0x7fff001ff022 = 0x2;
    *(uint8_t*)0x7fff001ff021 = 0x23;
    *(uint64_t*)0x7fff001ff020 = v3898;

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
    *(uint8_t*)0x7fff001fed57 = t324;
    *(uint8_t*)0x7fff001fed56 = t325;
    *(uint8_t*)0x7fff001fed55 = t326;
    *(uint8_t*)0x7fff001fed54 = t327;
    *(uint8_t*)0x7fff001fed53 = t328;
    *(uint8_t*)0x7fff001fed52 = t329;
    *(uint8_t*)0x7fff001fed51 = t330;
    *(uint64_t*)0x7fff001fed50 = v3973;

    // 0x141c7b737: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x6c40efb6d64f5f3e;

    // 0x141c7b73d: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v4018;

    // 0x141c7b819: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v4272;

    // 0x141c7b827: mov qword ptr [rbp - 0x40], r13
    *(uint8_t*)0x7fff001fedf7 = 0x94;
    *(uint8_t*)0x7fff001fedf6 = 0xf0;
    *(uint8_t*)0x7fff001fedf5 = 0x6e;
    *(uint8_t*)0x7fff001fedf4 = 0x4e;
    *(uint8_t*)0x7fff001fedf3 = 0xdf;
    *(uint8_t*)0x7fff001fedf2 = 0xc4;
    *(uint8_t*)0x7fff001fedf1 = 0x7;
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
    *(uint8_t*)0x7fff001fedb7 = t331;
    *(uint8_t*)0x7fff001fedb6 = t332;
    *(uint8_t*)0x7fff001fedb5 = t333;
    *(uint8_t*)0x7fff001fedb4 = t334;
    *(uint8_t*)0x7fff001fedb3 = t335;
    *(uint8_t*)0x7fff001fedb2 = t336;
    *(uint8_t*)0x7fff001fedb1 = t337;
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
    *(bytes<0>*)<sym> = t338;

    // 0x141c7b9fd: and eax, ebx
    *(bytes<0>*)<sym> = t339;

    // 0x141c7b9ff: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t340;
    *(uint8_t*)0x7fff001fed36 = t341;
    *(uint8_t*)0x7fff001fed35 = t342;
    *(uint8_t*)0x7fff001fed34 = t343;
    *(uint8_t*)0x7fff001fed33 = t344;
    *(uint8_t*)0x7fff001fed32 = t345;
    *(uint8_t*)0x7fff001fed31 = t346;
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
    *(uint8_t*)0x7fff001ff00a = 0x4;
    *(uint8_t*)0x7fff001ff009 = 0xb8;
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
    *(bytes<0>*)<sym> = 0xa62d04f808b92dda;

    // 0x141c7be82: mov qword ptr [rbp - 0x48], rbx
    *(uint8_t*)0x7fff001fedef = 0xd7;
    *(uint8_t*)0x7fff001fedee = 0xce;
    *(uint8_t*)0x7fff001feded = 0x3b;
    *(uint8_t*)0x7fff001fedec = 0xf8;
    *(uint8_t*)0x7fff001fedeb = 0x5b;
    *(uint8_t*)0x7fff001fedea = 0x54;
    *(uint8_t*)0x7fff001fede9 = 0x6;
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
    *(uint8_t*)0x7fff001fed77 = t347;
    *(uint8_t*)0x7fff001fed76 = t348;
    *(uint8_t*)0x7fff001fed75 = t349;
    *(uint8_t*)0x7fff001fed74 = t350;
    *(uint8_t*)0x7fff001fed73 = t351;
    *(uint8_t*)0x7fff001fed72 = t352;
    *(uint8_t*)0x7fff001fed71 = t353;
    *(uint64_t*)0x7fff001fed70 = v6289;

    // 0x141c7bf13: and edi, 0x2acc06f
    *(bytes<0>*)<sym> = t354;

    // 0x141c7bf19: cmp rdx, rsi
    *(bytes<0>*)<sym> = t355;

    // 0x141c7bf1c: adc ecx, 0
    *(bytes<0>*)<sym> = t356;

    // 0x141c7bf22: cmp rdx, rax
    *(bytes<0>*)<sym> = t357;

    // 0x141c7bf25: sbb ecx, edi
    *(bytes<0>*)<sym> = t358;

    // 0x141c7bf27: add ecx, 0x5566037
    *(bytes<0>*)<sym> = t359;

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
    *(uint8_t*)0x7fff001fed87 = t360;
    *(uint8_t*)0x7fff001fed86 = t361;
    *(uint8_t*)0x7fff001fed85 = t362;
    *(uint8_t*)0x7fff001fed84 = t363;
    *(uint8_t*)0x7fff001fed83 = t364;
    *(uint8_t*)0x7fff001fed82 = t365;
    *(uint8_t*)0x7fff001fed81 = t366;
    *(uint64_t*)0x7fff001fed80 = v6632;

    // 0x141c7bfcc: mov edx, r14d
    *(bytes<0>*)<sym> = t367;

    // 0x141c7bfcf: and edx, ecx
    *(bytes<0>*)<sym> = t368;

    // 0x141c7c011: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = t369;
    *(uint8_t*)0x7fff001fede6 = t370;
    *(uint8_t*)0x7fff001fede5 = t371;
    *(uint8_t*)0x7fff001fede4 = t372;
    *(uint8_t*)0x7fff001fede3 = t373;
    *(uint8_t*)0x7fff001fede2 = t374;
    *(uint8_t*)0x7fff001fede1 = t375;
    *(uint64_t*)0x7fff001fede0 = v6759;

    // 0x141c7c27d: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = t376;
    *(uint8_t*)0x7fff001fee06 = t377;
    *(uint8_t*)0x7fff001fee05 = t378;
    *(uint8_t*)0x7fff001fee04 = t379;
    *(uint8_t*)0x7fff001fee03 = t380;
    *(uint8_t*)0x7fff001fee02 = t381;
    *(uint8_t*)0x7fff001fee01 = t382;
    *(uint64_t*)0x7fff001fee00 = v7536;

    // 0x141c7c299: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t383;
    *(uint8_t*)0x7fff001fee26 = t384;
    *(uint8_t*)0x7fff001fee25 = t385;
    *(uint8_t*)0x7fff001fee24 = t386;
    *(uint8_t*)0x7fff001fee23 = t387;
    *(uint8_t*)0x7fff001fee22 = t388;
    *(uint8_t*)0x7fff001fee21 = t389;
    *(uint64_t*)0x7fff001fee20 = v7573;

    // 0x141c7c2af: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t390;
    *(uint8_t*)0x7fff001fee0e = t391;
    *(uint8_t*)0x7fff001fee0d = t392;
    *(uint8_t*)0x7fff001fee0c = t393;
    *(uint8_t*)0x7fff001fee0b = t394;
    *(uint8_t*)0x7fff001fee0a = t395;
    *(uint8_t*)0x7fff001fee09 = t396;
    *(uint64_t*)0x7fff001fee08 = v7608;

    // 0x141c7c2d9: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t397;
    *(uint8_t*)0x7fff001fedde = t398;
    *(uint8_t*)0x7fff001feddd = t399;
    *(uint8_t*)0x7fff001feddc = t400;
    *(uint8_t*)0x7fff001feddb = t401;
    *(uint8_t*)0x7fff001fedda = t402;
    *(uint8_t*)0x7fff001fedd9 = t403;
    *(uint64_t*)0x7fff001fedd8 = v7656;

    // 0x141c7c2e5: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = t404;
    *(uint8_t*)0x7fff001fee2e = t405;
    *(uint8_t*)0x7fff001fee2d = t406;
    *(uint8_t*)0x7fff001fee2c = t407;
    *(uint8_t*)0x7fff001fee2b = t408;
    *(uint8_t*)0x7fff001fee2a = t409;
    *(uint8_t*)0x7fff001fee29 = t410;
    *(uint64_t*)0x7fff001fee28 = v7677;

    // 0x141c7c2e9: mov eax, edi
    *(bytes<0>*)<sym> = t411;

    // 0x141c7c2eb: and eax, 0xca1714e
    *(bytes<0>*)<sym> = t412;

    // 0x141c7c2f0: add eax, eax
    *(bytes<0>*)<sym> = t413;

    // 0x141c7c2f7: lea ebx, [rdi + rsi]
    *(bytes<0>*)<sym> = t414;

    // 0x141c7c300: and ebx, r8d
    *(bytes<0>*)<sym> = t415;

    // 0x141c7c303: neg eax
    *(bytes<0>*)<sym> = t416;

    // 0x141c7c305: lea r14d, [rdi + rax]
    *(bytes<0>*)<sym> = t417;

    // 0x141c7c309: add r14d, 0x2ca1714e
    *(bytes<0>*)<sym> = t418;

    // 0x141c7c310: and r14d, r8d
    *(bytes<0>*)<sym> = t419;

    // 0x141c7c321: and eax, 0x299cdfc7
    *(bytes<0>*)<sym> = t420;

    // 0x141c7c328: cmp ebx, esi
    *(bytes<0>*)<sym> = t421;

    // 0x141c7c32f: cmp r14d, ebx
    *(bytes<0>*)<sym> = t422;

    // 0x141c7c336: add ecx, edx
    *(bytes<0>*)<sym> = t423;

    // 0x141c7c33e: lea r10d, [rcx + r15]
    *(bytes<0>*)<sym> = t424;

    // 0x141c7c345: and ebx, r8d
    *(bytes<0>*)<sym> = t425;

    // 0x141c7c348: sub r10d, eax
    *(bytes<0>*)<sym> = t426;

    // 0x141c7c34b: sub r10d, esi
    *(bytes<0>*)<sym> = t427;

    // 0x141c7c34e: and r8d, r10d
    *(bytes<0>*)<sym> = t428;

    // 0x141c7c367: cmp ebx, r15d
    *(bytes<0>*)<sym> = t429;

    // 0x141c7c36e: test ecx, 0x3fffffff
    *(bytes<0>*)<sym> = t430;

    // 0x141c7c37c: add eax, esi
    *(bytes<0>*)<sym> = t431;

    // 0x141c7c37e: neg eax
    *(bytes<0>*)<sym> = t432;

    // 0x141c7c380: test eax, 0x3fffffff
    *(bytes<0>*)<sym> = t433;

    // 0x141c7c38b: cmp r8d, ebx
    *(bytes<0>*)<sym> = t434;

    // 0x141c7c3ab: mov qword ptr [rcx], rbx
    *(uint8_t*)0x7fff001fee47 = t435;
    *(uint8_t*)0x7fff001fee46 = t436;
    *(uint8_t*)0x7fff001fee45 = t437;
    *(uint8_t*)0x7fff001fee44 = t438;
    *(uint8_t*)0x7fff001fee43 = t439;
    *(uint8_t*)0x7fff001fee42 = t440;
    *(uint8_t*)0x7fff001fee41 = t441;
    *(uint64_t*)0x7fff001fee40 = v7986;

    // 0x141c7c3b5: mov qword ptr [rcx + 8], r8
    *(uint8_t*)0x7fff001fee4f = t442;
    *(uint8_t*)0x7fff001fee4e = t443;
    *(uint8_t*)0x7fff001fee4d = t444;
    *(uint8_t*)0x7fff001fee4c = t445;
    *(uint8_t*)0x7fff001fee4b = t446;
    *(uint8_t*)0x7fff001fee4a = t447;
    *(uint8_t*)0x7fff001fee49 = t448;
    *(uint64_t*)0x7fff001fee48 = v7999;

    // 0x141c7c3bd: mov qword ptr [rcx + 0x30], r8
    *(uint8_t*)0x7fff001fee77 = t449;
    *(uint8_t*)0x7fff001fee76 = t450;
    *(uint8_t*)0x7fff001fee75 = t451;
    *(uint8_t*)0x7fff001fee74 = t452;
    *(uint8_t*)0x7fff001fee73 = t453;
    *(uint8_t*)0x7fff001fee72 = t454;
    *(uint8_t*)0x7fff001fee71 = t455;
    *(uint64_t*)0x7fff001fee70 = v8012;

    // 0x141c7c3c1: mov qword ptr [rcx + 0x50], r11
    *(uint8_t*)0x7fff001fee97 = t456;
    *(uint8_t*)0x7fff001fee96 = t457;
    *(uint8_t*)0x7fff001fee95 = t458;
    *(uint8_t*)0x7fff001fee94 = t459;
    *(uint8_t*)0x7fff001fee93 = t460;
    *(uint8_t*)0x7fff001fee92 = t461;
    *(uint8_t*)0x7fff001fee91 = t462;
    *(uint64_t*)0x7fff001fee90 = v7228;

    // 0x141c7c3c9: mov qword ptr [rcx + 0x88], r8
    *(uint8_t*)0x7fff001feecf = t463;
    *(uint8_t*)0x7fff001feece = t464;
    *(uint8_t*)0x7fff001feecd = t465;
    *(uint8_t*)0x7fff001feecc = t466;
    *(uint8_t*)0x7fff001feecb = t467;
    *(uint8_t*)0x7fff001feeca = t468;
    *(uint8_t*)0x7fff001feec9 = t469;
    *(uint64_t*)0x7fff001feec8 = v8036;

    // 0x141c7c3d0: mov qword ptr [rcx + 0xe8], r12
    *(uint8_t*)0x7fff001fef2f = t470;
    *(uint8_t*)0x7fff001fef2e = t471;
    *(uint8_t*)0x7fff001fef2d = t472;
    *(uint8_t*)0x7fff001fef2c = t473;
    *(uint8_t*)0x7fff001fef2b = t474;
    *(uint8_t*)0x7fff001fef2a = t475;
    *(uint8_t*)0x7fff001fef29 = t476;
    *(uint64_t*)0x7fff001fef28 = v7498;

    // 0x141c7c3d7: mov qword ptr [rcx + 0xf0], r9
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x1;
    *(uint8_t*)0x7fff001fef33 = 0x40;
    *(uint8_t*)0x7fff001fef32 = 0x2;
    *(uint8_t*)0x7fff001fef31 = 0x23;
    *(uint64_t*)0x7fff001fef30 = v7476;

    // 0x141c7c3e2: mov qword ptr [rcx + 0x150], r8
    *(uint8_t*)0x7fff001fef97 = t477;
    *(uint8_t*)0x7fff001fef96 = t478;
    *(uint8_t*)0x7fff001fef95 = t479;
    *(uint8_t*)0x7fff001fef94 = t480;
    *(uint8_t*)0x7fff001fef93 = t481;
    *(uint8_t*)0x7fff001fef92 = t482;
    *(uint8_t*)0x7fff001fef91 = t483;
    *(uint64_t*)0x7fff001fef90 = v8071;

    // 0x141c7c3ed: mov qword ptr [rcx + 0x158], r8
    *(uint8_t*)0x7fff001fef9f = t484;
    *(uint8_t*)0x7fff001fef9e = t485;
    *(uint8_t*)0x7fff001fef9d = t486;
    *(uint8_t*)0x7fff001fef9c = t487;
    *(uint8_t*)0x7fff001fef9b = t488;
    *(uint8_t*)0x7fff001fef9a = t489;
    *(uint8_t*)0x7fff001fef99 = t490;
    *(uint64_t*)0x7fff001fef98 = v8084;

    // 0x141c7c414: movzx ecx, dl
    *(bytes<0>*)<sym> = t491;
    *(bytes<0>*)<sym> = t492;

    // 0x141c7c468: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t493;
    *(uint8_t*)0x7fff001fefb6 = t494;
    *(uint8_t*)0x7fff001fefb5 = t495;
    *(uint8_t*)0x7fff001fefb4 = t496;
    *(uint8_t*)0x7fff001fefb3 = t497;
    *(uint8_t*)0x7fff001fefb2 = t498;
    *(uint8_t*)0x7fff001fefb1 = t499;
    *(uint64_t*)0x7fff001fefb0 = v8251;

    // 0x141c7c4e6: mov qword ptr [r12 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v8382;

    // 0x141c7c520: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v8442;

    // 0x141c7c555: mov qword ptr [r12 + 0x1a8], rcx
    *(uint64_t*)0x7fff001fefe8 = v8495;

    // 0x1403b9b0d: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0x9b;
    *(uint64_t*)0x7fff001fee38 = 0x1403b9b12;

    // 0x1403b9b1a: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3b;
    *(uint8_t*)0x7fff001feff9 = 0x9b;
    *(uint64_t*)0x7fff001feff8 = 0x1403b9b1e;

    // 0x14004b82e: push r15
    *(uint8_t*)0x7fff001feff7 = t500;
    *(uint8_t*)0x7fff001feff6 = t501;
    *(uint8_t*)0x7fff001feff5 = t502;
    *(uint8_t*)0x7fff001feff4 = t503;
    *(uint8_t*)0x7fff001feff3 = t504;
    *(uint8_t*)0x7fff001feff2 = t505;
    *(uint8_t*)0x7fff001feff1 = t506;
    *(uint64_t*)0x7fff001feff0 = v8772;

    // 0x14004b830: push r14
    *(uint8_t*)0x7fff001fefef = t507;
    *(uint8_t*)0x7fff001fefee = t508;
    *(uint8_t*)0x7fff001fefed = t509;
    *(uint8_t*)0x7fff001fefec = t510;
    *(uint8_t*)0x7fff001fefeb = t511;
    *(uint8_t*)0x7fff001fefea = t512;
    *(uint8_t*)0x7fff001fefe9 = t513;
    *(uint64_t*)0x7fff001fefe8 = v8748;

    // 0x14004b832: push r13
    *(uint8_t*)0x7fff001fefe7 = t514;
    *(uint8_t*)0x7fff001fefe6 = t515;
    *(uint8_t*)0x7fff001fefe5 = t516;
    *(uint8_t*)0x7fff001fefe4 = t517;
    *(uint8_t*)0x7fff001fefe3 = t518;
    *(uint8_t*)0x7fff001fefe2 = t519;
    *(uint8_t*)0x7fff001fefe1 = t520;
    *(uint64_t*)0x7fff001fefe0 = v8770;

    // 0x14004b834: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v8746;

    // 0x14004b836: push rsi
    *(uint8_t*)0x7fff001fefd7 = t521;
    *(uint8_t*)0x7fff001fefd6 = t522;
    *(uint8_t*)0x7fff001fefd5 = t523;
    *(uint8_t*)0x7fff001fefd4 = t524;
    *(uint8_t*)0x7fff001fefd3 = t525;
    *(uint8_t*)0x7fff001fefd2 = t526;
    *(uint8_t*)0x7fff001fefd1 = t527;
    *(uint64_t*)0x7fff001fefd0 = v8756;

    // 0x14004b837: push rdi
    *(uint8_t*)0x7fff001fefcf = t528;
    *(uint8_t*)0x7fff001fefce = t529;
    *(uint8_t*)0x7fff001fefcd = t530;
    *(uint8_t*)0x7fff001fefcc = t531;
    *(uint8_t*)0x7fff001fefcb = t532;
    *(uint8_t*)0x7fff001fefca = t533;
    *(uint8_t*)0x7fff001fefc9 = t534;
    *(uint64_t*)0x7fff001fefc8 = v8788;

    // 0x14004b838: push rbp
    *(uint8_t*)0x7fff001fefc7 = t535;
    *(uint8_t*)0x7fff001fefc6 = t536;
    *(uint8_t*)0x7fff001fefc5 = t537;
    *(uint8_t*)0x7fff001fefc4 = t538;
    *(uint8_t*)0x7fff001fefc3 = t539;
    *(uint8_t*)0x7fff001fefc2 = t540;
    *(uint8_t*)0x7fff001fefc1 = t541;
    *(uint64_t*)0x7fff001fefc0 = v8778;

    // 0x14004b839: push rbx
    *(uint8_t*)0x7fff001fefbf = t542;
    *(uint8_t*)0x7fff001fefbe = t543;
    *(uint8_t*)0x7fff001fefbd = t544;
    *(uint8_t*)0x7fff001fefbc = t545;
    *(uint8_t*)0x7fff001fefbb = t546;
    *(uint8_t*)0x7fff001fefba = t547;
    *(uint8_t*)0x7fff001fefb9 = t548;
    *(uint64_t*)0x7fff001fefb8 = v8786;

    // 0x14004b84a: mov byte ptr [rsp + 0x2f], cl
    *(uint8_t*)0x7fff001fe9cf = t549;
    *(uint8_t*)0x7fff001fe9cf = t549;

    // 0x14004b886: mov qword ptr [r15 + 8], r15
    *(uint8_t*)0x7fff001fea0f = 0x0;
    *(uint8_t*)0x7fff001fea0e = 0x0;
    *(uint8_t*)0x7fff001fea0d = 0x7f;
    *(uint8_t*)0x7fff001fea0c = 0xff;
    *(uint8_t*)0x7fff001fea0b = 0x0;
    *(uint8_t*)0x7fff001fea0a = 0x1f;
    *(uint8_t*)0x7fff001fea09 = 0xea;
    *(uint64_t*)0x7fff001fea08 = v8979;

    // 0x14004b88a: mov qword ptr [r15], r15
    *(uint8_t*)0x7fff001fea07 = 0x0;
    *(uint8_t*)0x7fff001fea06 = 0x0;
    *(uint8_t*)0x7fff001fea05 = 0x7f;
    *(uint8_t*)0x7fff001fea04 = 0xff;
    *(uint8_t*)0x7fff001fea03 = 0x0;
    *(uint8_t*)0x7fff001fea02 = 0x1f;
    *(uint8_t*)0x7fff001fea01 = 0xea;
    *(uint64_t*)0x7fff001fea00 = v8979;

    // 0x14004b892: mov qword ptr [rdi + 8], rdi
    *(uint8_t*)0x7fff001fe9ff = 0x0;
    *(uint8_t*)0x7fff001fe9fe = 0x0;
    *(uint8_t*)0x7fff001fe9fd = 0x7f;
    *(uint8_t*)0x7fff001fe9fc = 0xff;
    *(uint8_t*)0x7fff001fe9fb = 0x0;
    *(uint8_t*)0x7fff001fe9fa = 0x1f;
    *(uint8_t*)0x7fff001fe9f9 = 0xe9;
    *(uint64_t*)0x7fff001fe9f8 = v9003;

    // 0x14004b896: mov qword ptr [rdi], rdi
    *(uint8_t*)0x7fff001fe9f7 = 0x0;
    *(uint8_t*)0x7fff001fe9f6 = 0x0;
    *(uint8_t*)0x7fff001fe9f5 = 0x7f;
    *(uint8_t*)0x7fff001fe9f4 = 0xff;
    *(uint8_t*)0x7fff001fe9f3 = 0x0;
    *(uint8_t*)0x7fff001fe9f2 = 0x1f;
    *(uint8_t*)0x7fff001fe9f1 = 0xe9;
    *(uint64_t*)0x7fff001fe9f0 = v9003;

    // 0x14004b8a1: mov qword ptr [rax + 8], rax
    *(uint8_t*)0x7fff001fea4f = 0x0;
    *(uint8_t*)0x7fff001fea4e = 0x0;
    *(uint8_t*)0x7fff001fea4d = 0x7f;
    *(uint8_t*)0x7fff001fea4c = 0xff;
    *(uint8_t*)0x7fff001fea4b = 0x0;
    *(uint8_t*)0x7fff001fea4a = 0x1f;
    *(uint8_t*)0x7fff001fea49 = 0xea;
    *(uint64_t*)0x7fff001fea48 = v9027;

    // 0x14004b8a5: mov qword ptr [rax], rax
    *(uint8_t*)0x7fff001fea47 = 0x0;
    *(uint8_t*)0x7fff001fea46 = 0x0;
    *(uint8_t*)0x7fff001fea45 = 0x7f;
    *(uint8_t*)0x7fff001fea44 = 0xff;
    *(uint8_t*)0x7fff001fea43 = 0x0;
    *(uint8_t*)0x7fff001fea42 = 0x1f;
    *(uint8_t*)0x7fff001fea41 = 0xea;
    *(uint64_t*)0x7fff001fea40 = v9027;

    // 0x14004b8c6: imul edx, ebp, -0x44
    *(bytes<0>*)<sym> = t550;

    // 0x14004b8e4: mov dword ptr [rsp + 0x80], edx
    *(uint8_t*)0x7fff001fea23 = t551;
    *(uint8_t*)0x7fff001fea22 = t552;
    *(uint8_t*)0x7fff001fea21 = t553;
    *(uint8_t*)0x7fff001fea20 = t554;
    *(uint32_t*)0x7fff001fea20 = t555;

    // 0x14004b8ee: call r9
    *(uint8_t*)0x7fff001fe99f = 0x0;
    *(uint8_t*)0x7fff001fe99e = 0x0;
    *(uint8_t*)0x7fff001fe99d = 0x0;
    *(uint8_t*)0x7fff001fe99c = 0x1;
    *(uint8_t*)0x7fff001fe99b = 0x40;
    *(uint8_t*)0x7fff001fe99a = 0x4;
    *(uint8_t*)0x7fff001fe999 = 0xb8;
    *(uint64_t*)0x7fff001fe998 = 0x14004b8f1;

    // 0x8205645a104accb0: add byte ptr [rax], al
    *(uint8_t*)0x6ddc9555d0cfedff = t556;
    *(uint8_t*)0x6ddc9555d0cfedff = t556;

    // 0x8205645a104accb2: add byte ptr [rax], al
    *(uint8_t*)0x6ddc9555d0cfedff = t557;
    *(uint8_t*)0x6ddc9555d0cfedff = t557;

    // 0x8205645a104accb4: add byte ptr [rax], al
    *(uint8_t*)0x6ddc9555d0cfedff = t558;
    *(uint8_t*)0x6ddc9555d0cfedff = t558;

    // 0x8205645a104accb6: add byte ptr [rax], al
    *(uint8_t*)0x6ddc9555d0cfedff = t559;
    *(uint8_t*)0x6ddc9555d0cfedff = t559;

    // 0x8205645a104accb8: add byte ptr [rax], al
    *(uint8_t*)0x6ddc9555d0cfedff = t560;
    *(uint8_t*)0x6ddc9555d0cfedff = t560;

    // 0x8205645a104accba: add byte ptr [rax], al
    *(uint8_t*)0x6ddc9555d0cfedff = t561;
    *(uint8_t*)0x6ddc9555d0cfedff = t561;

    // 0x8205645a104accbc: add byte ptr [rax], al
    *(uint8_t*)0x6ddc9555d0cfedff = t562;
    *(uint8_t*)0x6ddc9555d0cfedff = t562;

    // 0x8205645a104accbe: add byte ptr [rax], al
    *(uint8_t*)0x6ddc9555d0cfedff = t563;
    *(uint8_t*)0x6ddc9555d0cfedff = t563;

    // 0x8205645a104accc0: add byte ptr [rax], al
    *(uint8_t*)0x6ddc9555d0cfedff = t564;
    *(uint8_t*)0x6ddc9555d0cfedff = t564;

    // 0x8205645a104accc2: add byte ptr [rax], al
    *(uint8_t*)0x6ddc9555d0cfedff = t565;
    *(uint8_t*)0x6ddc9555d0cfedff = t565;

    // 0x8205645a104accc4: add byte ptr [rax], al
    *(uint8_t*)0x6ddc9555d0cfedff = t566;
    *(uint8_t*)0x6ddc9555d0cfedff = t566;

    // 0x8205645a104accc6: add byte ptr [rax], al
    *(uint8_t*)0x6ddc9555d0cfedff = t567;
    *(uint8_t*)0x6ddc9555d0cfedff = t567;

    // 0x8205645a104accc8: add byte ptr [rax], al
    *(uint8_t*)0x6ddc9555d0cfedff = t568;
    *(uint8_t*)0x6ddc9555d0cfedff = t568;

    // 0x8205645a104accca: add byte ptr [rax], al
    *(uint8_t*)0x6ddc9555d0cfedff = t569;
    *(uint8_t*)0x6ddc9555d0cfedff = t569;

    // 0x8205645a104acccc: add byte ptr [rax], al
    *(uint8_t*)0x6ddc9555d0cfedff = t570;
    *(uint8_t*)0x6ddc9555d0cfedff = t570;

    // 0x8205645a104accce: add byte ptr [rax], al
    *(uint8_t*)0x6ddc9555d0cfedff = t571;
    *(uint8_t*)0x6ddc9555d0cfedff = t571;

    // 0x8205645a104accd0: add byte ptr [rax], al
    *(uint8_t*)0x6ddc9555d0cfedff = t572;
    *(uint8_t*)0x6ddc9555d0cfedff = t572;

    // 0x8205645a104accd2: add byte ptr [rax], al
    *(uint8_t*)0x6ddc9555d0cfedff = t573;
    *(uint8_t*)0x6ddc9555d0cfedff = t573;

    // 0x8205645a104accd4: add byte ptr [rax], al
    *(uint8_t*)0x6ddc9555d0cfedff = t574;
    *(uint8_t*)0x6ddc9555d0cfedff = t574;

    // 0x8205645a104accd6: add byte ptr [rax], al
    *(uint8_t*)0x6ddc9555d0cfedff = t575;
    *(uint8_t*)0x6ddc9555d0cfedff = t575;

    // 0x8205645a104accd8: add byte ptr [rax], al
    *(uint8_t*)0x6ddc9555d0cfedff = t576;
    *(uint8_t*)0x6ddc9555d0cfedff = t576;

    // 0x8205645a104accda: add byte ptr [rax], al
    *(uint8_t*)0x6ddc9555d0cfedff = t577;
    *(uint8_t*)0x6ddc9555d0cfedff = t577;

    // 0x8205645a104accdc: add byte ptr [rax], al
    *(uint8_t*)0x6ddc9555d0cfedff = t578;
    *(uint8_t*)0x6ddc9555d0cfedff = t578;

    // 0x8205645a104accde: add byte ptr [rax], al
    *(uint8_t*)0x6ddc9555d0cfedff = t579;
    *(uint8_t*)0x6ddc9555d0cfedff = t579;

    // 0x8205645a104acce0: add byte ptr [rax], al
    *(uint8_t*)0x6ddc9555d0cfedff = t580;
    *(uint8_t*)0x6ddc9555d0cfedff = t580;

    // 0x8205645a104acce2: add byte ptr [rax], al
    *(uint8_t*)0x6ddc9555d0cfedff = t581;
    *(uint8_t*)0x6ddc9555d0cfedff = t581;

    // 0x8205645a104acce4: add byte ptr [rax], al
    *(uint8_t*)0x6ddc9555d0cfedff = t582;
    *(uint8_t*)0x6ddc9555d0cfedff = t582;

    // 0x8205645a104acce6: add byte ptr [rax], al
    *(uint8_t*)0x6ddc9555d0cfedff = t583;
    *(uint8_t*)0x6ddc9555d0cfedff = t583;

    // 0x8205645a104acce8: add byte ptr [rax], al
    *(uint8_t*)0x6ddc9555d0cfedff = t584;
    *(uint8_t*)0x6ddc9555d0cfedff = t584;

    // 0x8205645a104accea: add byte ptr [rax], al
    *(uint8_t*)0x6ddc9555d0cfedff = t585;
    *(uint8_t*)0x6ddc9555d0cfedff = t585;

    // 0x8205645a104accec: add byte ptr [rax], al
    *(uint8_t*)0x6ddc9555d0cfedff = t586;
    *(uint8_t*)0x6ddc9555d0cfedff = t586;

    // 0x8205645a104accee: add byte ptr [rax], al
    *(uint8_t*)0x6ddc9555d0cfedff = t587;
    *(uint8_t*)0x6ddc9555d0cfedff = t587;

    // 0x8205645a104accf0: add byte ptr [rax], al
    *(uint8_t*)0x6ddc9555d0cfedff = t588;
    *(uint8_t*)0x6ddc9555d0cfedff = t588;

    // 0x8205645a104accf2: add byte ptr [rax], al
    *(uint8_t*)0x6ddc9555d0cfedff = t589;
    *(uint8_t*)0x6ddc9555d0cfedff = t589;

    // 0x8205645a104accf4: add byte ptr [rax], al
    *(uint8_t*)0x6ddc9555d0cfedff = t590;
    *(uint8_t*)0x6ddc9555d0cfedff = t590;

    // 0x8205645a104accf6: add byte ptr [rax], al
    *(uint8_t*)0x6ddc9555d0cfedff = t591;
    *(uint8_t*)0x6ddc9555d0cfedff = t591;

    // 0x8205645a104accf8: add byte ptr [rax], al
    *(uint8_t*)0x6ddc9555d0cfedff = t592;
    *(uint8_t*)0x6ddc9555d0cfedff = t592;

    // 0x8205645a104accfa: add byte ptr [rax], al
    *(uint8_t*)0x6ddc9555d0cfedff = t593;
    *(uint8_t*)0x6ddc9555d0cfedff = t593;

    // 0x8205645a104accfc: add byte ptr [rax], al
    *(uint8_t*)0x6ddc9555d0cfedff = t594;
    *(uint8_t*)0x6ddc9555d0cfedff = t594;

    // 0x8205645a104accfe: add byte ptr [rax], al
    *(uint8_t*)0x6ddc9555d0cfedff = t595;
    *(uint8_t*)0x6ddc9555d0cfedff = t595;

    // 0x8205645a104acd00: add byte ptr [rax], al
    *(uint8_t*)0x6ddc9555d0cfedff = t596;
    *(uint8_t*)0x6ddc9555d0cfedff = t596;

    // 0x8205645a104acd02: add byte ptr [rax], al
    *(uint8_t*)0x6ddc9555d0cfedff = t597;
    *(uint8_t*)0x6ddc9555d0cfedff = t597;

    // 0x8205645a104acd04: add byte ptr [rax], al
    *(uint8_t*)0x6ddc9555d0cfedff = t598;
    *(uint8_t*)0x6ddc9555d0cfedff = t598;
```
