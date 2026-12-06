# Devirtualized pseudocode — chain driver_140405c87

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140405c87` |
| seed | `0x9c253d4986b836f8` |
| insns_emulated | `3889` |
| expected_insns | `1217` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd25a2c` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1143 |
| raw mem_writes | 6833 |
| stmts after lifting | 2914 |
| constant-only writes before fold | 1859 |
| constant-only writes after fold  | 1859 |
| byte-stores coalesced | 182 |
| stmts killed by DCE | 1003 |
| CSE duplicate RHS avoided | 59 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.44 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd25a2e
```

## CSE common sub-expressions

```
    t1 = (v6258 ^ v6254)
    t2 = (v6260 * v6254)
    t3 = (v6271 >> 0x3c)
    t4 = (v6280 >> 0x20)
    t5 = (v6282 >> (zext<64>(extract<7:0>(v6273)) & 0x3f))
    t6 = (v6298 ^ v6296)
    t7 = (v6300 * v6296)
    t8 = (v6311 >> 0x3c)
    t9 = (v6320 >> 0x20)
   t10 = (v6322 >> (zext<64>(extract<7:0>(v6313)) & 0x3f))
   t11 = (v6289 ^ v6267)
   t12 = (v6336 * v6254)
   t13 = (v6329 ^ v6307)
   t14 = (v6347 * v6296)
   t15 = (v6354 ^ v6343)
   t16 = (v6365 ^ v6358)
   t17 = (v6376 ^ v6374)
   t18 = (v6378 * v6374)
   t19 = (v6389 >> 0x3c)
   t20 = (v6398 >> 0x20)
   t21 = (v6400 >> (zext<64>(extract<7:0>(v6391)) & 0x3f))
   t22 = (v6407 ^ v6385)
   t23 = (v6414 * v6374)
   t24 = (v6421 ^ v6343)
   t25 = (v6432 ^ v6425)
   t26 = (v6443 ^ v6441)
   t27 = (v6445 * v6441)
   t28 = (v6456 >> 0x3c)
   t29 = (v6465 >> 0x20)
   t30 = (v6467 >> (zext<64>(extract<7:0>(v6458)) & 0x3f))
   t31 = (v6434 | v6367)
   t32 = (v6474 ^ v6452)
   t33 = (v6488 * v6441)
   t34 = (v6495 ^ v6343)
   t35 = (v6506 ^ v6499)
   t36 = (v6508 | v6481)
   t37 = concat(0x0, ((v6614 == 1) ? 0x1 : 0x0))
   t38 = (v6256 ^ v6652)
   t39 = (v6654 * v6652)
   t40 = (v6665 >> 0x3c)
   t41 = (v6674 >> 0x20)
   t42 = (v6676 >> (zext<64>(extract<7:0>(v6667)) & 0x3f))
   t43 = (v6683 ^ v6661)
   t44 = (v6724 * v6652)
   t45 = (v6731 ^ v6343)
   t46 = (v6735 - v6126)
   t47 = (v6742 - v6224)
   t48 = (v6750 - v6550)
   t49 = (v6774 + v6766)
   t50 = (v6873 * v6875)
   t51 = (v6920 * v6918)
   t52 = (v6922 + v6877)
   t53 = (v6962 * v6875)
   t54 = (v6914 * v6871)
   t55 = (v6980 * v6918)
   t56 = (v6968 + v6976)
   t57 = (v6982 + v6976)
   t58 = (v6926 + v7004)
   t59 = (v6994 - v7004)
   t60 = (v7184 * v7180)
   t61 = (v7186 + v7178)
   t62 = (v7198 - v7178)
   t63 = (v7208 * v7180)
   t64 = (v7234 + v7210)
   t65 = (v7190 + v7244)
   t66 = (v7210 - v7244)
   t67 = (v7264 + v7248)
   t68 = zext<?>(v7640)
   t69 = zext<?>(v7648)
   t70 = zext<?>(v7663)
   t71 = zext<?>(v7666)
   t72 = zext<?>(v7674)
   t73 = (v7698 >> 0x1d)
   t74 = zext<?>(v7707)
   t75 = zext<?>(v7710)
   t76 = zext<?>(v7718)
   t77 = zext<?>(v7721)
   t78 = concat(0x0, (((~(v7755) & ~(v7759)) == 1) ? 0x1 : 0x0))
   t79 = zext<?>(v7773)
   t80 = zext<?>(v7789)
   t81 = zext<?>(v7798)
   t82 = (v7790 << 0x1d)
   t83 = (v7638 >> 0x3a)
   t84 = concat(0x0, extract<7:0>(v7827))
   t85 = concat(extract<63:8>(v7711), 0x0)
   t86 = concat(0x2, (((~(v7886) & ~(v7890)) == 1) ? 0x1 : 0x0))
   t87 = zext<?>(v7915)
   t88 = zext<?>(v7924)
   t89 = concat(extract<63:8>(v7925), ((v7938 == 1) ? 0x1 : 0x0))
   t90 = concat(0x0, ((((~(v7755) & ~(v7759)) == 1) ? 0x1 : 0x0) & ((v7938 == 1) ? 0x1 : 0x0)))
   t91 = concat(0x0, (((((~(v7755) & ~(v7759)) == 1) ? 0x1 : 0x0) & ((v7938 == 1) ? 0x1 : 0x0)) | (((~(v7886) & ~(v7890)) == 1) ? 0x1 : 0x0)))
   t92 = concat(0x0, ((((((~(v7755) & ~(v7759)) == 1) ? 0x1 : 0x0) & ((v7938 == 1) ? 0x1 : 0x0)) | (((~(v7886) & ~(v7890)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v7827)))
   t93 = concat(0x0, (extract<7:0>(v7827) - ((((((~(v7755) & ~(v7759)) == 1) ? 0x1 : 0x0) & ((v7938 == 1) ? 0x1 : 0x0)) | (((~(v7886) & ~(v7890)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v7827))))
   t94 = (v7988 & v7813)
   t95 = zext<?>(v7998)
   t96 = (v7999 << 0x3a)
   t97 = (v7990 | v8001)
   t98 = (v8015 - v8008)
   t99 = (v8347 - v8345)
  t100 = (v8414 * v8410)
  t101 = (v8416 + v8408)
  t102 = (v8428 - v8408)
  t103 = (v8438 * v8410)
  t104 = (v8430 + v8440)
  t105 = (v8420 + v8454)
  t106 = (v8440 - v8454)
  t107 = (v8474 + v8458)
  t108 = (v8497 - v8499)
  t109 = (v8509 + v8499)
  t110 = (v8534 - v8532)
  t111 = (v8548 * v8532)
  t112 = (v8550 - v8544)
  t113 = (v8562 + v8544)
  t114 = (v8532 + v8566)
  t115 = -(v8566)
  t116 = (v8657 + v8582)
  t117 = (v9157 << 0x30)
  t118 = (v9212 | v9051)
  t119 = extract<63:56>(v2048)
  t120 = extract<55:48>(v2048)
  t121 = extract<47:40>(v2048)
  t122 = extract<39:32>(v2048)
  t123 = extract<31:24>(v2048)
  t124 = extract<23:16>(v2048)
  t125 = extract<15:8>(v2048)
  t126 = extract<63:56>(v2050)
  t127 = extract<55:48>(v2050)
  t128 = extract<47:40>(v2050)
  t129 = extract<39:32>(v2050)
  t130 = extract<31:24>(v2050)
  t131 = extract<23:16>(v2050)
  t132 = extract<15:8>(v2050)
  t133 = extract<63:56>(v2054)
  t134 = extract<55:48>(v2054)
  t135 = extract<47:40>(v2054)
  t136 = extract<39:32>(v2054)
  t137 = extract<31:24>(v2054)
  t138 = extract<23:16>(v2054)
  t139 = extract<15:8>(v2054)
  t140 = extract<63:56>(v2058)
  t141 = extract<55:48>(v2058)
  t142 = extract<47:40>(v2058)
  t143 = extract<39:32>(v2058)
  t144 = extract<31:24>(v2058)
  t145 = extract<23:16>(v2058)
  t146 = extract<15:8>(v2058)
  t147 = extract<63:56>(v2056)
  t148 = extract<55:48>(v2056)
  t149 = extract<47:40>(v2056)
  t150 = extract<39:32>(v2056)
  t151 = extract<31:24>(v2056)
  t152 = extract<23:16>(v2056)
  t153 = extract<15:8>(v2056)
  t154 = extract<63:56>(v2051)
  t155 = extract<55:48>(v2051)
  t156 = extract<47:40>(v2051)
  t157 = extract<39:32>(v2051)
  t158 = extract<31:24>(v2051)
  t159 = extract<23:16>(v2051)
  t160 = extract<15:8>(v2051)
  t161 = extract<63:56>(v2053)
  t162 = extract<55:48>(v2053)
  t163 = extract<47:40>(v2053)
  t164 = extract<39:32>(v2053)
  t165 = extract<31:24>(v2053)
  t166 = extract<23:16>(v2053)
  t167 = extract<15:8>(v2053)
  t168 = extract<63:56>(v2055)
  t169 = extract<55:48>(v2055)
  t170 = extract<47:40>(v2055)
  t171 = extract<39:32>(v2055)
  t172 = extract<31:24>(v2055)
  t173 = extract<23:16>(v2055)
  t174 = extract<15:8>(v2055)
  t175 = extract<63:56>(v2057)
  t176 = extract<55:48>(v2057)
  t177 = extract<47:40>(v2057)
  t178 = extract<39:32>(v2057)
  t179 = extract<31:24>(v2057)
  t180 = extract<23:16>(v2057)
  t181 = extract<15:8>(v2057)
  t182 = extract<63:56>(v2403)
  t183 = extract<55:48>(v2403)
  t184 = extract<47:40>(v2403)
  t185 = extract<39:32>(v2403)
  t186 = extract<31:24>(v2403)
  t187 = extract<23:16>(v2403)
  t188 = extract<15:8>(v2403)
  t189 = extract<63:56>(v2059)
  t190 = extract<55:48>(v2059)
  t191 = extract<47:40>(v2059)
  t192 = extract<39:32>(v2059)
  t193 = extract<31:24>(v2059)
  t194 = extract<23:16>(v2059)
  t195 = extract<15:8>(v2059)
  t196 = extract<63:56>(v2049)
  t197 = extract<55:48>(v2049)
  t198 = extract<47:40>(v2049)
  t199 = extract<39:32>(v2049)
  t200 = extract<31:24>(v2049)
  t201 = extract<23:16>(v2049)
  t202 = extract<15:8>(v2049)
  t203 = extract<63:56>(v4842)
  t204 = extract<55:48>(v4842)
  t205 = extract<47:40>(v4842)
  t206 = extract<39:32>(v4842)
  t207 = extract<31:24>(v4842)
  t208 = extract<23:16>(v4842)
  t209 = extract<15:8>(v4842)
  t210 = extract<63:56>(v4855)
  t211 = extract<55:48>(v4855)
  t212 = extract<47:40>(v4855)
  t213 = extract<39:32>(v4855)
  t214 = extract<31:24>(v4855)
  t215 = extract<23:16>(v4855)
  t216 = extract<15:8>(v4855)
  t217 = extract<63:56>(v4870)
  t218 = extract<55:48>(v4870)
  t219 = extract<47:40>(v4870)
  t220 = extract<39:32>(v4870)
  t221 = extract<31:24>(v4870)
  t222 = extract<23:16>(v4870)
  t223 = extract<15:8>(v4870)
  t224 = extract<63:56>(v4883)
  t225 = extract<55:48>(v4883)
  t226 = extract<47:40>(v4883)
  t227 = extract<39:32>(v4883)
  t228 = extract<31:24>(v4883)
  t229 = extract<23:16>(v4883)
  t230 = extract<15:8>(v4883)
  t231 = extract<63:56>(v4948)
  t232 = extract<55:48>(v4948)
  t233 = extract<47:40>(v4948)
  t234 = extract<39:32>(v4948)
  t235 = extract<31:24>(v4948)
  t236 = extract<23:16>(v4948)
  t237 = extract<15:8>(v4948)
  t238 = extract<63:56>(v4961)
  t239 = extract<55:48>(v4961)
  t240 = extract<47:40>(v4961)
  t241 = extract<39:32>(v4961)
  t242 = extract<31:24>(v4961)
  t243 = extract<23:16>(v4961)
  t244 = extract<15:8>(v4961)
  t245 = extract<63:56>(v4974)
  t246 = extract<55:48>(v4974)
  t247 = extract<47:40>(v4974)
  t248 = extract<39:32>(v4974)
  t249 = extract<31:24>(v4974)
  t250 = extract<23:16>(v4974)
  t251 = extract<15:8>(v4974)
  t252 = extract<63:56>(v4987)
  t253 = extract<55:48>(v4987)
  t254 = extract<47:40>(v4987)
  t255 = extract<39:32>(v4987)
  t256 = extract<31:24>(v4987)
  t257 = extract<23:16>(v4987)
  t258 = extract<15:8>(v4987)
  t259 = extract<63:56>(v5000)
  t260 = extract<55:48>(v5000)
  t261 = extract<47:40>(v5000)
  t262 = extract<39:32>(v5000)
  t263 = extract<31:24>(v5000)
  t264 = extract<23:16>(v5000)
  t265 = extract<15:8>(v5000)
  t266 = extract<63:56>(v5013)
  t267 = extract<55:48>(v5013)
  t268 = extract<47:40>(v5013)
  t269 = extract<39:32>(v5013)
  t270 = extract<31:24>(v5013)
  t271 = extract<23:16>(v5013)
  t272 = extract<15:8>(v5013)
  t273 = extract<63:56>(v5026)
  t274 = extract<55:48>(v5026)
  t275 = extract<47:40>(v5026)
  t276 = extract<39:32>(v5026)
  t277 = extract<31:24>(v5026)
  t278 = extract<23:16>(v5026)
  t279 = extract<15:8>(v5026)
  t280 = extract<63:56>(v7037)
  t281 = extract<55:48>(v7037)
  t282 = extract<47:40>(v7037)
  t283 = extract<39:32>(v7037)
  t284 = extract<31:24>(v7037)
  t285 = extract<23:16>(v7037)
  t286 = extract<15:8>(v7037)
  t287 = extract<63:56>(v7347)
  t288 = extract<55:48>(v7347)
  t289 = extract<47:40>(v7347)
  t290 = extract<39:32>(v7347)
  t291 = extract<31:24>(v7347)
  t292 = extract<23:16>(v7347)
  t293 = extract<15:8>(v7347)
  t294 = extract<31:0>(v7638)
  t295 = (v7663 & 0x1fffffff)
  t296 = (v7648 & 0x1fffffff)
  t297 = extract<31:0>(v7700)
  t298 = (v7707 & 0x1fffffff)
  t299 = -(v7674)
  t300 = (v7718 & 0x1fffffff)
  t301 = -(extract<31:0>(v7761))
  t302 = (0x1fffffff & v7789)
  t303 = (v7798 - v7773)
  t304 = (v7721 + extract<31:0>(v7761))
  t305 = -(v7915)
  t306 = (v7924 & 0x1fffffff)
  t307 = (extract<7:0>(v7827) - ((((((~(v7755) & ~(v7759)) == 1) ? 0x1 : 0x0) & ((v7938 == 1) ? 0x1 : 0x0)) | (((~(v7886) & ~(v7890)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v7827)))
  t308 = zext<?>(v7997)
  t309 = extract<63:56>(v8068)
  t310 = extract<55:48>(v8068)
  t311 = extract<47:40>(v8068)
  t312 = extract<39:32>(v8068)
  t313 = extract<31:24>(v8068)
  t314 = extract<23:16>(v8068)
  t315 = extract<15:8>(v8068)
  t316 = extract<63:56>(v8107)
  t317 = extract<55:48>(v8107)
  t318 = extract<47:40>(v8107)
  t319 = extract<39:32>(v8107)
  t320 = extract<31:24>(v8107)
  t321 = extract<23:16>(v8107)
  t322 = extract<15:8>(v8107)
  t323 = extract<63:56>(v7268)
  t324 = extract<55:48>(v7268)
  t325 = extract<47:40>(v7268)
  t326 = extract<39:32>(v7268)
  t327 = extract<31:24>(v7268)
  t328 = extract<23:16>(v7268)
  t329 = extract<15:8>(v7268)
  t330 = extract<63:56>(v8029)
  t331 = extract<55:48>(v8029)
  t332 = extract<47:40>(v8029)
  t333 = extract<39:32>(v8029)
  t334 = extract<31:24>(v8029)
  t335 = extract<23:16>(v8029)
  t336 = extract<15:8>(v8029)
  t337 = extract<63:56>(v8326)
  t338 = extract<55:48>(v8326)
  t339 = extract<47:40>(v8326)
  t340 = extract<39:32>(v8326)
  t341 = extract<31:24>(v8326)
  t342 = extract<23:16>(v8326)
  t343 = extract<15:8>(v8326)
  t344 = extract<63:56>(v8361)
  t345 = extract<55:48>(v8361)
  t346 = extract<47:40>(v8361)
  t347 = extract<39:32>(v8361)
  t348 = extract<31:24>(v8361)
  t349 = extract<23:16>(v8361)
  t350 = extract<15:8>(v8361)
  t351 = extract<63:56>(v8478)
  t352 = extract<55:48>(v8478)
  t353 = extract<47:40>(v8478)
  t354 = extract<39:32>(v8478)
  t355 = extract<31:24>(v8478)
  t356 = extract<23:16>(v8478)
  t357 = extract<15:8>(v8478)
  t358 = extract<63:56>(v8513)
  t359 = extract<55:48>(v8513)
  t360 = extract<47:40>(v8513)
  t361 = extract<39:32>(v8513)
  t362 = extract<31:24>(v8513)
  t363 = extract<23:16>(v8513)
  t364 = extract<15:8>(v8513)
  t365 = extract<63:56>(v8661)
  t366 = extract<55:48>(v8661)
  t367 = extract<47:40>(v8661)
  t368 = extract<39:32>(v8661)
  t369 = extract<31:24>(v8661)
  t370 = extract<23:16>(v8661)
  t371 = extract<15:8>(v8661)
  t372 = extract<63:56>(v9033)
  t373 = extract<55:48>(v9033)
  t374 = extract<47:40>(v9033)
  t375 = extract<39:32>(v9033)
  t376 = extract<31:24>(v9033)
  t377 = extract<23:16>(v9033)
  t378 = extract<15:8>(v9033)
  t379 = extract<63:56>(v9041)
  t380 = extract<55:48>(v9041)
  t381 = extract<47:40>(v9041)
  t382 = extract<39:32>(v9041)
  t383 = extract<31:24>(v9041)
  t384 = extract<23:16>(v9041)
  t385 = extract<15:8>(v9041)
  t386 = extract<63:56>(v9073)
  t387 = extract<55:48>(v9073)
  t388 = extract<47:40>(v9073)
  t389 = extract<39:32>(v9073)
  t390 = extract<31:24>(v9073)
  t391 = extract<23:16>(v9073)
  t392 = extract<15:8>(v9073)
  t393 = extract<63:56>(v9071)
  t394 = extract<55:48>(v9071)
  t395 = extract<47:40>(v9071)
  t396 = extract<39:32>(v9071)
  t397 = extract<31:24>(v9071)
  t398 = extract<23:16>(v9071)
  t399 = extract<15:8>(v9071)
  t400 = extract<7:0>(v9219)
  t401 = (0x2 * extract<7:0>(v9219))
  t402 = (0x3 * extract<7:0>(v9219))
  t403 = (0x4 * extract<7:0>(v9219))
  t404 = (0x5 * extract<7:0>(v9219))
  t405 = (0x6 * extract<7:0>(v9219))
  t406 = (0x7 * extract<7:0>(v9219))
  t407 = (0x8 * extract<7:0>(v9219))
  t408 = (0x9 * extract<7:0>(v9219))
  t409 = (0xa * extract<7:0>(v9219))
  t410 = (0xb * extract<7:0>(v9219))
  t411 = (0xc * extract<7:0>(v9219))
  t412 = (0xd * extract<7:0>(v9219))
  t413 = (0xe * extract<7:0>(v9219))
  t414 = (0xf * extract<7:0>(v9219))
  t415 = (0x10 * extract<7:0>(v9219))
  t416 = (0x11 * extract<7:0>(v9219))
  t417 = (0x12 * extract<7:0>(v9219))
  t418 = (0x13 * extract<7:0>(v9219))
  t419 = (0x14 * extract<7:0>(v9219))
  t420 = (0x15 * extract<7:0>(v9219))
  t421 = (0x16 * extract<7:0>(v9219))
  t422 = (0x17 * extract<7:0>(v9219))
  t423 = (0x18 * extract<7:0>(v9219))
  t424 = (0x19 * extract<7:0>(v9219))
  t425 = (0x1a * extract<7:0>(v9219))
  t426 = (0x1b * extract<7:0>(v9219))
  t427 = (0x1c * extract<7:0>(v9219))
  t428 = (0x1d * extract<7:0>(v9219))
  t429 = (0x1e * extract<7:0>(v9219))
  t430 = (0x1f * extract<7:0>(v9219))
  t431 = (0x20 * extract<7:0>(v9219))
  t432 = (0x21 * extract<7:0>(v9219))
  t433 = (0x22 * extract<7:0>(v9219))
  t434 = (0x23 * extract<7:0>(v9219))
  t435 = (0x24 * extract<7:0>(v9219))
  t436 = (0x25 * extract<7:0>(v9219))
  t437 = (0x26 * extract<7:0>(v9219))
  t438 = (0x27 * extract<7:0>(v9219))
  t439 = (0x28 * extract<7:0>(v9219))
  t440 = (0x29 * extract<7:0>(v9219))
  t441 = (0x2a * extract<7:0>(v9219))
  t442 = (0x2b * extract<7:0>(v9219))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1428f7ba3: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1420a61b5: mov rbp, rsp
    rbp = v2783;

    // 0x1420a61bf: mov r13, qword ptr [r12 + 0xa8]
    r13 = v2315;

    // 0x1420a61c7: mov r14, qword ptr [r12 + 0x1a0]
    r14 = v2744;

    // 0x1420a61e3: mov rax, rcx
    rax = v2818;

    // 0x1420a61e6: mov rbx, rcx
    rbx = v2818;

    // 0x1420a61ec: mov rcx, rax
    rcx = v2824;

    // 0x1420a6244: mov r15, r8
    r15 = v2929;

    // 0x1420a6267: imul rdx, rcx
    rdx = v2844;

    // 0x1420a62a3: mov rdx, rax
    rdx = v2824;

    // 0x1420a62b6: imul rsi, rcx
    rsi = v3051;

    // 0x1420a62d1: mov rdx, rax
    rdx = v2824;

    // 0x1420a62e4: imul rsi, rcx
    rsi = v3111;

    // 0x1420a62ff: mov rdx, rax
    rdx = v2824;

    // 0x1420a6312: imul rsi, rcx
    rsi = v3171;

    // 0x1420a632d: mov rdx, rax
    rdx = v2824;

    // 0x1420a6340: imul rsi, rcx
    rsi = v3231;

    // 0x1420a635b: mov rdx, rax
    rdx = v2824;

    // 0x1420a636e: imul rsi, rcx
    rsi = v3291;

    // 0x1420a6389: mov rdx, rax
    rdx = v2824;

    // 0x1420a639c: imul rsi, rcx
    rsi = v3351;

    // 0x1420a63c7: imul rdx, rcx
    rdx = v3409;

    // 0x1420a63e2: mov rcx, r13
    rcx = v2805;

    // 0x1420a63fc: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x1420a643a: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x1420a6457: mov rsi, r8
    rsi = v3581;

    // 0x1420a645a: xor rsi, rdx
    rsi = v3583;

    // 0x1420a6461: mov rcx, rsi
    rcx = v3594;

    // 0x1420a6468: mov rax, rsi
    rax = v3594;

    // 0x1420a647f: mov rdi, r8
    rdi = v3581;

    // 0x1420a6482: xor rdi, rsi
    rdi = v3630;

    // 0x1420a6489: mov rcx, rdi
    rcx = v3641;

    // 0x1420a6490: mov r9, rdi
    r9 = v3641;

    // 0x1420a64a5: imul r11, r15
    r11 = v3488;

    // 0x1420a64a9: mov rdi, r10
    rdi = v3509;

    // 0x1420a64af: mov r10, rdi
    r10 = v3691;

    // 0x1420a64b8: mov rdx, rax
    rdx = v3670;

    // 0x1420a64e9: mov r9, r8
    r9 = v3581;

    // 0x1420a64f3: xor r9, rsi
    r9 = v3764;

    // 0x1420a64fa: mov rcx, r9
    rcx = v3786;

    // 0x1420a6501: mov r15, r9
    r15 = v3786;

    // 0x1420a6508: shr r15, cl
    r15 = v3801;

    // 0x1420a6548: xor r8, rax
    r8 = v3890;

    // 0x1420a654f: mov rcx, r8
    rcx = v3899;

    // 0x1420a6556: mov r15, r8
    r15 = v3899;

    // 0x1420a6596: mov rbx, qword ptr [rbp - 0x10]
    rbx = v3549;

    // 0x1420a659a: imul rbx, rsi
    rbx = v4005;

    // 0x1420a659e: mov r15, rsi
    r15 = v3998;

    // 0x1420a65a4: mov rsi, qword ptr [rbp - 0x30]
    rsi = v2899;

    // 0x1420a65a8: imul rbx, rsi
    rbx = v4013;

    // 0x1420a65af: mov r10, rbx
    r10 = v4027;

    // 0x1420a65be: mov r11, r14
    r11 = v2807;

    // 0x1420a65c7: mov r14, rax
    r14 = v4056;

    // 0x1420a65d7: mov r9, qword ptr [rbp - 0x40]
    r9 = v3459;

    // 0x1420a6609: mov rbx, qword ptr [rbp - 0x20]
    rbx = v2929;

    // 0x1420a660d: imul rdx, rbx
    rdx = v4081;

    // 0x1420a6611: mov rax, rdi
    rax = v3691;

    // 0x1420a6617: imul r8, r15
    r8 = v4108;

    // 0x1420a661e: imul r8, rsi
    r8 = v4136;

    // 0x1420a6633: mov rdx, r11
    rdx = v4046;

    // 0x1420a6670: imul rcx, rbx
    rcx = v4188;

    // 0x1420a6677: mov r8, r15
    r8 = v4011;

    // 0x1420a6681: imul r11, r15
    r11 = v4225;

    // 0x1420a6688: imul r11, rsi
    r11 = v4262;

    // 0x1420a668f: mov r15, r11
    r15 = v4274;

    // 0x1420a66b6: imul rcx, r8
    rcx = v4314;

    // 0x1420a66ba: mov rsi, rcx
    rsi = v4322;

    // 0x1420a66c4: mov rax, qword ptr [rbp - 0x90]
    rax = v2869;

    // 0x1420a66cb: or rax, r14
    rax = v4058;

    // 0x1420a6704: mov rdi, rcx
    rdi = v4392;

    // 0x1420a6711: mov rbx, qword ptr [rbp - 0xa8]
    rbx = v3581;

    // 0x1420a6718: mov rsi, rbx
    rsi = v4404;

    // 0x1420a671b: xor rsi, rdx
    rsi = v4402;

    // 0x1420a6722: mov rcx, rsi
    rcx = v4415;

    // 0x1420a6729: mov r11, rsi
    r11 = v4415;

    // 0x1420a674e: mov rdx, rbx
    rdx = v4404;

    // 0x1420a6751: xor rdx, rax
    rdx = v4474;

    // 0x1420a6758: mov rcx, rdx
    rcx = v4485;

    // 0x1420a675f: mov rsi, rdx
    rsi = v4485;

    // 0x1420a676c: mov rdi, rsi
    rdi = v4514;

    // 0x1420a6779: mov rsi, rbx
    rsi = v4404;

    // 0x1420a677c: xor rsi, rdx
    rsi = v4523;

    // 0x1420a6783: mov rcx, rsi
    rcx = v4534;

    // 0x1420a678a: mov r8, rsi
    r8 = v4534;

    // 0x1420a67c2: mov rcx, qword ptr [rbp - 0x28]
    rcx = v4148;

    // 0x1420a67fe: mov rax, rdi
    rax = v4563;

    // 0x1420a683e: mov r8, rbx
    r8 = v4404;

    // 0x1420a6841: xor r8, rax
    r8 = v4789;

    // 0x1420a6848: mov rcx, r8
    rcx = v4800;

    // 0x1420a684f: mov rsi, r8
    rsi = v4800;

    // 0x1420a6859: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x1420a6864: mov rcx, qword ptr [r12 + 8]
    rcx = v2048;

    // 0x1420a6870: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2050;

    // 0x1420a687e: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2054;

    // 0x1420a6887: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x1420a68d2: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x1420a68e1: mov rcx, qword ptr [r12 + 0xf8]
    rcx = v2053;

    // 0x1420a68f0: mov rcx, qword ptr [r12 + 0x100]
    rcx = v2055;

    // 0x1420a68ff: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2057;

    // 0x1420a690e: mov rcx, qword ptr [r12 + 0x150]
    rcx = v2403;

    // 0x1420a691d: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x1420a692c: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x1420a693b: mov rcx, qword ptr [r12 + 0x198]
    rcx = v2729;

    // 0x1420a6954: mov r9, qword ptr [rbp - 0x48]
    r9 = v2981;

    // 0x1420a6958: mov r10, qword ptr [rbp - 0xc0]
    r10 = v3011;

    // 0x1420a6990: mov r8, rbx
    r8 = v4404;

    // 0x1420a6993: xor r8, rsi
    r8 = v5116;

    // 0x1420a699a: mov rcx, r8
    rcx = v5127;

    // 0x1420a69a1: mov r9, r8
    r9 = v5127;

    // 0x1420a69b5: mov r10, qword ptr [rbp - 0x50]
    r10 = v3071;

    // 0x1420a69ea: mov r10, rsi
    r10 = v5217;

    // 0x1420a69f7: mov r9, r14
    r9 = v4868;

    // 0x1420a69fa: mov r8, r14
    r8 = v4868;

    // 0x1420a6a04: mov rcx, r8
    rcx = v5234;

    // 0x1420a6a0b: mov r11, r8
    r11 = v5234;

    // 0x1420a6a1f: mov r14, qword ptr [rbp - 0x58]
    r14 = v3131;

    // 0x1420a6a3a: mov r8, r9
    r8 = v5223;

    // 0x1420a6a3d: mov r14, r9
    r14 = v5223;

    // 0x1420a6a47: mov rcx, r8
    rcx = v5293;

    // 0x1420a6a4e: mov r9, r8
    r9 = v5293;

    // 0x1420a6a6f: mov r13, rcx
    r13 = v5342;

    // 0x1420a6a83: mov r8, r14
    r8 = v5284;

    // 0x1420a6a94: mov rcx, r8
    rcx = v5384;

    // 0x1420a6a9b: mov r9, r8
    r9 = v5384;

    // 0x1420a6ad2: mov r9, r14
    r9 = v5284;

    // 0x1420a6adc: mov rcx, r9
    rcx = v5471;

    // 0x1420a6ae3: mov r14, r9
    r14 = v5471;

    // 0x1420a6b14: or rax, rdx
    rax = v4769;

    // 0x1420a6b21: mov rdx, qword ptr [rbp - 0x80]
    rdx = v3191;

    // 0x1420a6b25: mov rax, qword ptr [rax + rdx]
    rax = v5056;

    // 0x1420a6b3a: mov rdx, qword ptr [rbp - 0x78]
    rdx = v3251;

    // 0x1420a6b3e: mov rax, qword ptr [rax + rdx]
    rax = v5056;

    // 0x1420a6b53: mov rdx, qword ptr [rbp - 0x70]
    rdx = v3311;

    // 0x1420a6b57: mov rax, qword ptr [rax + rdx]
    rax = v5056;

    // 0x1420a6b6c: mov rdx, qword ptr [rbp - 0x18]
    rdx = v3371;

    // 0x1420a6b70: mov r15, qword ptr [rax + rdx]
    r15 = v5056;

    // 0x1420a6b8d: mov rsi, r15
    rsi = v5616;

    // 0x1420a6b97: mov rcx, rsi
    rcx = v5658;

    // 0x1420a6b9e: mov rax, rsi
    rax = v5658;

    // 0x1420a6bb2: mov r9, r15
    r9 = v5616;

    // 0x1420a6bbc: mov rcx, r9
    rcx = v5698;

    // 0x1420a6bca: mov r12, r9
    r12 = v5698;

    // 0x1420a6be2: imul rdi, r10
    rdi = v4745;

    // 0x1420a6be6: mov r10, qword ptr [rbp - 0x20]
    r10 = v2929;

    // 0x1420a6bed: mov r14, qword ptr [rbp - 0xc8]
    r14 = v4169;

    // 0x1420a6c0b: imul r11, rcx
    r11 = v5779;

    // 0x1420a6c2d: mov r8, r15
    r8 = v5616;

    // 0x1420a6c37: mov rcx, r8
    rcx = v5835;

    // 0x1420a6c3e: mov r9, r8
    r9 = v5835;

    // 0x1420a6c76: mov r8, r15
    r8 = v5616;

    // 0x1420a6c87: mov rcx, r8
    rcx = v5933;

    // 0x1420a6c8e: mov r9, r8
    r9 = v5933;

    // 0x1420a6cb5: mov r9, rsi
    r9 = v5997;

    // 0x1420a6cc6: mov r8, r15
    r8 = v5616;

    // 0x1420a6cd0: mov rcx, r8
    rcx = v6016;

    // 0x1420a6cd7: mov r10, r8
    r10 = v6016;

    // 0x1420a6cff: mov rax, r10
    rax = v6076;

    // 0x1420a6d16: add r10, r11
    r10 = v6094;

    // 0x1420a6d23: xor rbx, rax
    rbx = v6134;

    // 0x1420a6d2a: mov rcx, rbx
    rcx = v6143;

    // 0x1420a6d31: mov rdx, rbx
    rdx = v6143;

    // 0x1420a6d49: mov rdi, qword ptr [rbp - 0x30]
    rdi = v2899;

    // 0x1420a6d64: imul r15, rax
    r15 = v6203;

    // 0x1420a6d85: mov r12, qword ptr [rbp - 0xe8]
    r12 = v4948;

    // 0x1420a6d8c: mov rdx, r12
    rdx = v6256;

    // 0x1420a6d8f: xor rdx, rax
    rdx = t1;

    // 0x1420a6d92: imul rdx, rax
    rdx = t2;

    // 0x1420a6d96: mov rcx, rdx
    rcx = v6267;

    // 0x1420a6d99: shr rcx, 0x3c
    rcx = t3;

    // 0x1420a6d9d: mov r8, rdx
    r8 = v6267;

    // 0x1420a6da0: shr r8, 0x20
    r8 = t4;

    // 0x1420a6da4: shr r8, cl
    r8 = t5;

    // 0x1420a6db1: mov r11, r12
    r11 = v6256;

    // 0x1420a6db4: xor r11, r9
    r11 = t6;

    // 0x1420a6db7: imul r11, r9
    r11 = t7;

    // 0x1420a6dbb: mov rcx, r11
    rcx = v6307;

    // 0x1420a6dbe: shr rcx, 0x3c
    rcx = t8;

    // 0x1420a6dc2: mov rbx, r11
    rbx = v6307;

    // 0x1420a6dc5: shr rbx, 0x20
    rbx = t9;

    // 0x1420a6dc9: shr rbx, cl
    rbx = t10;

    // 0x1420a6dcc: xor r8, rdx
    r8 = t11;

    // 0x1420a6dcf: imul r8, rax
    r8 = t12;

    // 0x1420a6dd3: xor rbx, r11
    rbx = t13;

    // 0x1420a6dd6: imul rbx, r9
    rbx = t14;

    // 0x1420a6dda: xor rbx, r8
    rbx = t15;

    // 0x1420a6de7: xor rax, rbx
    rax = t16;

    // 0x1420a6df4: mov r9, r12
    r9 = v6256;

    // 0x1420a6df7: xor r9, rdx
    r9 = t17;

    // 0x1420a6dfa: imul r9, rdx
    r9 = t18;

    // 0x1420a6dfe: mov rcx, r9
    rcx = v6385;

    // 0x1420a6e01: shr rcx, 0x3c
    rcx = t19;

    // 0x1420a6e05: mov rbx, r9
    rbx = v6385;

    // 0x1420a6e08: shr rbx, 0x20
    rbx = t20;

    // 0x1420a6e0c: shr rbx, cl
    rbx = t21;

    // 0x1420a6e0f: xor rbx, r9
    rbx = t22;

    // 0x1420a6e12: imul rbx, rdx
    rbx = t23;

    // 0x1420a6e16: xor rbx, r8
    rbx = t24;

    // 0x1420a6e23: xor r11, rbx
    r11 = t25;

    // 0x1420a6e30: mov r9, r12
    r9 = v6256;

    // 0x1420a6e33: xor r9, rdx
    r9 = t26;

    // 0x1420a6e36: imul r9, rdx
    r9 = t27;

    // 0x1420a6e3a: mov rcx, r9
    rcx = v6452;

    // 0x1420a6e3d: shr rcx, 0x3c
    rcx = t28;

    // 0x1420a6e41: mov rbx, r9
    rbx = v6452;

    // 0x1420a6e44: shr rbx, 0x20
    rbx = t29;

    // 0x1420a6e48: shr rbx, cl
    rbx = t30;

    // 0x1420a6e4b: or r11, rax
    r11 = t31;

    // 0x1420a6e4e: xor rbx, r9
    rbx = t32;

    // 0x1420a6e51: imul rbx, rdx
    rbx = t33;

    // 0x1420a6e55: xor rbx, r8
    rbx = t34;

    // 0x1420a6e62: xor rcx, rbx
    rcx = t35;

    // 0x1420a6e65: mov rax, r14
    rax = v5768;

    // 0x1420a6e70: mov rdx, qword ptr [rbp - 0x98]
    rdx = v4011;

    // 0x1420a6e80: imul r13, rdx
    r13 = v6246;

    // 0x1420a6e87: mov r14, qword ptr [rbp - 0x130]
    r14 = v4058;

    // 0x1420a6eb4: or rcx, r11
    rcx = t36;

    // 0x1420a6ec1: mov rax, qword ptr [rbp - 0x68]
    rax = v3429;

    // 0x1420a6ec5: mov rax, qword ptr [rcx + rax]
    rax = v5056;

    // 0x1420a6ed0: mov rax, qword ptr [rbp - 0x138]
    rax = v4580;

    // 0x1420a6ed7: mov rcx, qword ptr [rbp - 0x10]
    rcx = v4618;

    // 0x1420a6ee3: sete r9b
    r9 = t37;

    // 0x1420a6ef1: xor r12, rbx
    r12 = t38;

    // 0x1420a6ef4: imul r12, rbx
    r12 = t39;

    // 0x1420a6ef8: mov rcx, r12
    rcx = v6661;

    // 0x1420a6efb: shr rcx, 0x3c
    rcx = t40;

    // 0x1420a6eff: mov rax, r12
    rax = v6661;

    // 0x1420a6f02: shr rax, 0x20
    rax = t41;

    // 0x1420a6f06: shr rax, cl
    rax = t42;

    // 0x1420a6f09: mov rcx, qword ptr [rbp - 0x60]
    rcx = v4637;

    // 0x1420a6f0d: mov r11, qword ptr [rbp - 0x28]
    r11 = v4664;

    // 0x1420a6f19: mov rcx, qword ptr [rbp - 0x148]
    rcx = v4681;

    // 0x1420a6f20: mov r11, qword ptr [rbp - 0x140]
    r11 = v4708;

    // 0x1420a6f2f: xor rax, r12
    rax = t43;

    // 0x1420a6f32: imul rax, rbx
    rax = t44;

    // 0x1420a6f36: xor rax, r8
    rax = t45;

    // 0x1420a6f39: sub rax, r10
    rax = t46;

    // 0x1420a6f3c: sub rax, r15
    rax = t47;

    // 0x1420a6f3f: sub rax, r13
    rax = t48;

    // 0x1420a6f42: sub rax, rdi
    rax = v6758;

    // 0x1420a6f4f: add rcx, rax
    rcx = t49;

    // 0x1420a6f59: add rsi, rdi
    rsi = v6784;

    // 0x1420a6f6c: mov rbx, r14
    rbx = v6556;

    // 0x1420a6f73: mov r14, r9
    r14 = v6810;

    // 0x1420a6f76: add rax, rcx
    rax = v6802;

    // 0x1420a6f9e: mov r15, qword ptr [rbp - 0xd8]
    r15 = v4842;

    // 0x1420a6fa5: imul r8, r15
    r8 = t50;

    // 0x1420a6fb7: mov rdx, r9
    rdx = v6901;

    // 0x1420a6fba: mov r10, qword ptr [rbp - 0x48]
    r10 = v6211;

    // 0x1420a6fbe: or rdx, r10
    rdx = v6905;

    // 0x1420a6fc1: imul rdx, r15
    rdx = v6875;

    // 0x1420a6fcf: mov rax, rdx
    rax = v6914;

    // 0x1420a6fd2: imul rax, rdi
    rax = t51;

    // 0x1420a6fd6: add rax, r8
    rax = t52;

    // 0x1420a6fd9: mov r12, qword ptr [rbp - 0xc8]
    r12 = v4169;

    // 0x1420a6fe9: mov r8, qword ptr [rbp - 0x10]
    r8 = v6637;

    // 0x1420a6ff4: imul rcx, r15
    rcx = t53;

    // 0x1420a6ff8: add r8, rcx
    r8 = v6964;

    // 0x1420a6ffb: imul rdx, rsi
    rdx = t54;

    // 0x1420a6fff: mov rcx, r15
    rcx = v6875;

    // 0x1420a7002: imul rcx, rdi
    rcx = t55;

    // 0x1420a7006: add r8, rdx
    r8 = t56;

    // 0x1420a7009: add rcx, rdx
    rcx = t57;

    // 0x1420a700c: mov rsi, qword ptr [rbp - 0x98]
    rsi = v6532;

    // 0x1420a7013: imul r8, rsi
    r8 = v6986;

    // 0x1420a7017: add rax, r8
    rax = t58;

    // 0x1420a701a: sub rcx, r8
    rcx = t59;

    // 0x1420a701d: mov rdx, qword ptr [rbp - 0x20]
    rdx = v6585;

    // 0x1420a7021: or rdx, r14
    rdx = v6823;

    // 0x1420a7028: add rcx, rax
    rcx = v7008;

    // 0x1420a7032: mov rax, qword ptr [rbp - 0xa0]
    rax = v3742;

    // 0x1420a7039: or rax, qword ptr [rbp - 0x90]
    rax = v2869;

    // 0x1420a7040: or rax, qword ptr [rbp - 0xb8]
    rax = v3868;

    // 0x1420a7047: or rax, qword ptr [rbp - 0xb0]
    rax = v3970;

    // 0x1420a704e: mov rdi, rax
    rdi = v7072;

    // 0x1420a7051: mov rax, qword ptr [rbp - 0xd0]
    rax = v5284;

    // 0x1420a7058: mov r8, qword ptr [rbp - 0xa8]
    r8 = v6620;

    // 0x1420a7062: mov rcx, rdx
    rcx = v7026;

    // 0x1420a7065: mov r11, rdx
    r11 = v7026;

    // 0x1420a706c: or rcx, r10
    rcx = v6905;

    // 0x1420a7072: or r9, rcx
    r9 = v7115;

    // 0x1420a7075: mov rsi, rcx
    rsi = v7115;

    // 0x1420a707f: imul rax, r9
    rax = v7085;

    // 0x1420a7094: mov rax, qword ptr [rbp - 0x80]
    rax = v5629;

    // 0x1420a7098: mov rdx, qword ptr [rbp - 0x150]
    rdx = v4883;

    // 0x1420a709f: imul rax, rdx
    rax = v7178;

    // 0x1420a70ad: imul rcx, rax
    rcx = t60;

    // 0x1420a70b1: add rcx, rdx
    rcx = t61;

    // 0x1420a70b4: mov r8, qword ptr [rbp - 0x128]
    r8 = v5616;

    // 0x1420a70bb: sub r8, rdx
    r8 = t62;

    // 0x1420a70c8: imul r13, rax
    r13 = t63;

    // 0x1420a70cc: mov rax, qword ptr [rbp - 0x70]
    rax = v6047;

    // 0x1420a70d0: or rax, qword ptr [rbp - 0x78]
    rax = v5787;

    // 0x1420a70db: mov rdx, r8
    rdx = v7200;

    // 0x1420a70de: add rdx, r13
    rdx = t64;

    // 0x1420a70e1: imul rdx, rax
    rdx = v7236;

    // 0x1420a70e5: add rcx, rdx
    rcx = t65;

    // 0x1420a70e8: sub r13, rdx
    r13 = t66;

    // 0x1420a70eb: imul r13, rsi
    r13 = v7256;

    // 0x1420a70ef: add r13, rcx
    r13 = t67;

    // 0x1420a70f7: mov rax, qword ptr [rbp - 0x38]
    rax = v4855;

    // 0x1420a70fb: mov rcx, qword ptr [rbp - 0x68]
    rcx = v6711;

    // 0x1420a70ff: sub rax, rcx
    rax = v7278;

    // 0x1420a7102: or rdi, r11
    rdi = v7095;

    // 0x1420a7110: add rax, rcx
    rax = v7280;

    // 0x1420a7117: mov rax, qword ptr [rbp - 0x40]
    rax = v4870;

    // 0x1420a711b: mov rcx, qword ptr [rbp - 0x60]
    rcx = v6694;

    // 0x1420a711f: sub rax, rcx
    rax = v7331;

    // 0x1420a7122: imul rax, r9
    rax = v7335;

    // 0x1420a7126: add rax, rcx
    rax = v7343;

    // 0x1420a7132: mov r11, qword ptr [rbp - 0x158]
    r11 = v4909;

    // 0x1420a7141: mov r15, qword ptr [rbp - 0x168]
    r15 = v4896;

    // 0x1420a714b: mov rdx, qword ptr [rbp - 0x30]
    rdx = v2899;

    // 0x1420a714f: mov rax, rbx
    rax = v6817;

    // 0x1420a7165: mov rdx, qword ptr [rbp - 0x1b0]
    rdx = v3985;

    // 0x1420a718d: or rdi, rdx
    rdi = v7442;

    // 0x1420a7190: mov rsi, r15
    rsi = v7382;

    // 0x1420a7193: imul rsi, rdi
    rsi = v7490;

    // 0x1420a7197: mov rax, rdi
    rax = v7483;

    // 0x1420a719a: mul r11
    rax = v7370;

    // 0x1420a719d: add rdx, rsi
    rdx = v7492;

    // 0x1420a71b8: mov rdx, qword ptr [rbp - 0x170]
    rdx = v4935;

    // 0x1420a71c7: mov rax, qword ptr [rbp - 0x178]
    rax = v4922;

    // 0x1420a71d1: imul rax, rdi
    rax = v7567;

    // 0x1420a71d5: mov r8, rax
    r8 = v7575;

    // 0x1420a71d8: mov rax, rdi
    rax = v7483;

    // 0x1420a71db: mul rdx
    rax = v7555;

    // 0x1420a71de: add rdx, r8
    rdx = v7579;

    // 0x1420a71f2: mov r15, qword ptr [rbp - 0x10]
    r15 = v6637;

    // 0x1420a71f9: mov r10, qword ptr [rbp - 0xf0]
    r10 = v5000;

    // 0x1420a7200: or eax, r10d
    rax = t68;

    // 0x1420a7203: lea edi, [r15 + r10]
    rdi = t69;

    // 0x1420a7207: mov edx, edi
    rdx = t69;

    // 0x1420a7211: mov esi, r10d
    rsi = t70;

    // 0x1420a7214: and esi, r11d
    rsi = t71;

    // 0x1420a7217: and edx, r11d
    rdx = t72;

    // 0x1420a721d: mov rcx, r15
    rcx = v7634;

    // 0x1420a7224: mov rax, r10
    rax = v7638;

    // 0x1420a7227: shr rax, 0x1d
    rax = t73;

    // 0x1420a722b: mov r12d, eax
    r12 = t74;

    // 0x1420a722e: and r12d, r11d
    r12 = t75;

    // 0x1420a7231: lea r9d, [rcx + rax]
    r9 = t76;

    // 0x1420a7235: or eax, ecx
    rax = t77;

    // 0x1420a7243: seta r8b
    r8 = t78;

    // 0x1420a7247: add r9d, ebx
    r9 = t76;

    // 0x1420a724a: mov edx, r9d
    rdx = t76;

    // 0x1420a724d: and edx, r11d
    rdx = t79;

    // 0x1420a7253: sub r9d, r8d
    r9 = t80;

    // 0x1420a7256: and r11d, r9d
    r11 = t81;

    // 0x1420a7259: shl r9, 0x1d
    r9 = t82;

    // 0x1420a725d: or rdi, r9
    rdi = v7806;

    // 0x1420a7264: shr r10, 0x3a
    r10 = t83;

    // 0x1420a726b: or r9b, r10b
    r9 = t84;

    // 0x1420a7271: seta r12b
    r12 = t85;

    // 0x1420a728f: mov rdx, qword ptr [rbp - 0x1f0]
    rdx = v4322;

    // 0x1420a729a: seta dl
    rdx = t86;

    // 0x1420a729d: mov r11, qword ptr [rbp - 0x1f8]
    r11 = v4366;

    // 0x1420a72a4: mov r12, qword ptr [rbp - 0x1b8]
    r12 = v4444;

    // 0x1420a72af: add eax, r8d
    rax = t87;

    // 0x1420a72b2: neg eax
    rax = t88;

    // 0x1420a72b9: sete al
    rax = t89;

    // 0x1420a72bc: add r15b, r10b
    r15 = t84;

    // 0x1420a72bf: add r15b, bl
    r15 = t84;

    // 0x1420a72c2: and r8b, al
    r8 = t90;

    // 0x1420a72c5: or r8b, dl
    r8 = t91;

    // 0x1420a72c8: add r8b, r9b
    r8 = t92;

    // 0x1420a72cb: sub r15b, r8b
    r15 = t93;

    // 0x1420a72d8: and rax, rdi
    rax = t94;

    // 0x1420a72db: movzx ecx, r15b
    rcx = t95;

    // 0x1420a72df: shl rcx, 0x3a
    rcx = t96;

    // 0x1420a72e3: or rax, rcx
    rax = t97;

    // 0x1420a72e6: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v4948;

    // 0x1420a72ed: sub rcx, rax
    rcx = t98;

    // 0x1420a72f8: add rcx, rax
    rcx = v8008;

    // 0x1420a72fd: mov rdx, qword ptr [rbp - 0x180]
    rdx = v5520;

    // 0x1420a730b: mov r12, qword ptr [rbp - 0x160]
    r12 = v2673;

    // 0x1420a7312: mov rdx, qword ptr [rbp - 0x28]
    rdx = v6825;

    // 0x1420a731a: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v7037;

    // 0x1420a7326: mov rdx, qword ptr [rbp - 0x38]
    rdx = v7312;

    // 0x1420a732f: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v7157;

    // 0x1420a733b: mov rdx, qword ptr [rbp - 0x40]
    rdx = v7347;

    // 0x1420a734c: mov rdx, qword ptr [rbp - 0x30]
    rdx = v7511;

    // 0x1420a7358: mov rdx, qword ptr [rbp - 8]
    rdx = v7530;

    // 0x1420a7364: mov rdx, qword ptr [rbp - 0x88]
    rdx = v7596;

    // 0x1420a7373: mov rdx, qword ptr [rbp - 0x18]
    rdx = v7615;

    // 0x1420a738a: mov rdx, qword ptr [rbp - 0x190]
    rdx = v5447;

    // 0x1420a7393: mov rcx, qword ptr [rbp - 0x1a0]
    rcx = v5204;

    // 0x1420a739a: or rcx, qword ptr [rbp - 0x1c0]
    rcx = v4776;

    // 0x1420a73a1: mov rax, qword ptr [rbp - 0x1a8]
    rax = v5103;

    // 0x1420a73a8: or rax, rcx
    rax = v8207;

    // 0x1420a73ab: mov rcx, rdx
    rcx = v8198;

    // 0x1420a73ae: or rcx, qword ptr [rbp - 0x78]
    rcx = v5787;

    // 0x1420a73b2: mov r14, qword ptr [rbp - 0x48]
    r14 = v6211;

    // 0x1420a73b6: or rcx, r14
    rcx = v8225;

    // 0x1420a73b9: mov r13, qword ptr [rbp - 0x20]
    r13 = v7026;

    // 0x1420a73bd: or rcx, r13
    rcx = v8234;

    // 0x1420a73c0: mov r10, qword ptr [rbp - 0x98]
    r10 = v6532;

    // 0x1420a73c7: or rax, r10
    rax = v8250;

    // 0x1420a73cd: mov r15, qword ptr [rbp - 0x70]
    r15 = v6047;

    // 0x1420a73d1: or rax, r15
    rax = v8259;

    // 0x1420a73d4: mov rcx, rax
    rcx = v8268;

    // 0x1420a73e1: imul rax, rcx
    rax = v8277;

    // 0x1420a7402: mov rax, qword ptr [rbp - 0x1d0]
    rax = v4961;

    // 0x1420a7409: mov rcx, qword ptr [rbp - 0x10]
    rcx = v6637;

    // 0x1420a740d: sub rax, rcx
    rax = v8308;

    // 0x1420a7410: mov r11, qword ptr [rbp - 0xb0]
    r11 = v7122;

    // 0x1420a7417: imul rax, r11
    rax = v8312;

    // 0x1420a741b: add rax, rcx
    rax = v8322;

    // 0x1420a7426: mov rax, qword ptr [rbp - 0x1e0]
    rax = v4974;

    // 0x1420a742d: mov rcx, qword ptr [rbp - 0x1d8]
    rcx = v5039;

    // 0x1420a7434: sub rcx, rax
    rcx = t99;

    // 0x1420a743b: add rcx, rax
    rcx = v8345;

    // 0x1420a7457: mov rsi, qword ptr [rbp - 0x80]
    rsi = v5629;

    // 0x1420a745b: imul rax, rsi
    rax = v8382;

    // 0x1420a7469: imul rcx, rsi
    rcx = v8396;

    // 0x1420a7477: imul rdx, rsi
    rdx = v8402;

    // 0x1420a747b: mov r8, qword ptr [rbp - 0x208]
    r8 = v4987;

    // 0x1420a7482: imul rsi, r8
    rsi = v8408;

    // 0x1420a7490: imul rdi, rsi
    rdi = t100;

    // 0x1420a7494: add rdi, r8
    rdi = t101;

    // 0x1420a7497: mov r9, qword ptr [rbp - 0x1c8]
    r9 = v5582;

    // 0x1420a749e: sub r9, r8
    r9 = t102;

    // 0x1420a74ab: imul r8, rsi
    r8 = t103;

    // 0x1420a74af: add r9, r8
    r9 = t104;

    // 0x1420a74b2: mov rbx, qword ptr [rbp - 0x90]
    rbx = v7216;

    // 0x1420a74b9: imul r9, rbx
    r9 = v8444;

    // 0x1420a74bd: add rdi, r9
    rdi = t105;

    // 0x1420a74c0: sub r8, r9
    r8 = t106;

    // 0x1420a74c3: imul r8, qword ptr [rbp - 0xb8]
    r8 = v8466;

    // 0x1420a74cb: add r8, rdi
    r8 = t107;

    // 0x1420a74d6: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v5000;

    // 0x1420a74dd: mov rdi, qword ptr [rbp - 0x1e8]
    rdi = v5565;

    // 0x1420a74e4: sub rsi, rdi
    rsi = t108;

    // 0x1420a74e7: imul rsi, r11
    rsi = v8501;

    // 0x1420a74eb: add rsi, rdi
    rsi = t109;

    // 0x1420a74f6: mov rsi, qword ptr [rbp - 0x210]
    rsi = v5013;

    // 0x1420a74fd: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v5599;

    // 0x1420a7504: sub rdi, rsi
    rdi = t110;

    // 0x1420a7507: imul rdi, rbx
    rdi = v8536;

    // 0x1420a7515: imul r9, rsi
    r9 = t111;

    // 0x1420a7519: sub r9, rdi
    r9 = t112;

    // 0x1420a751c: imul r9, r14
    r9 = v8554;

    // 0x1420a7520: add r9, rdi
    r9 = t113;

    // 0x1420a7523: add rsi, r9
    rsi = t114;

    // 0x1420a7526: mov r11, rsi
    r11 = v8574;

    // 0x1420a7536: imul rsi, rbx
    rsi = v8586;

    // 0x1420a754a: imul rdi, r14
    rdi = v8608;

    // 0x1420a755e: imul r8, r10
    r8 = v8630;

    // 0x1420a7562: or r10, r13
    r10 = v8250;

    // 0x1420a7565: neg r9
    r9 = t115;

    // 0x1420a7568: imul r9, r10
    r9 = v8649;

    // 0x1420a756c: add r9, r11
    r9 = t116;

    // 0x1420a7577: mov r9, qword ptr [rbp - 0x218]
    r9 = v5026;

    // 0x1420a757e: mov r10, qword ptr [rbp - 0x60]
    r10 = v6694;

    // 0x1420a7582: sub r9, r10
    r9 = v8680;

    // 0x1420a758d: add r9, r10
    r9 = v8682;

    // 0x1420a7598: mov r11, qword ptr [rbp - 0xf8]
    r11 = v4829;

    // 0x1420a75a2: mov r10, qword ptr [rbp - 0x68]
    r10 = v6711;

    // 0x1420a75b6: imul r9, rbx
    r9 = v8737;

    // 0x1420a75d7: imul rax, r14
    rax = v8759;

    // 0x1420a75db: add r10, rax
    r10 = v8777;

    // 0x1420a75f7: mov r9, r11
    r9 = v8715;

    // 0x1420a760a: imul r10, r14
    r10 = v8821;

    // 0x1420a763b: mov r10, qword ptr [rbp - 0x100]
    r10 = v3496;

    // 0x1420a7652: add r9, rax
    r9 = v8888;

    // 0x1420a767d: add rcx, rax
    rcx = v8961;

    // 0x1420a7698: pop rbp
    rbp = v2057;

    // 0x1403f01be: mov rsp, r12
    rsp = v8053;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8068;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8081;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v8094;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v8107;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v7268;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v8029;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8293;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v8326;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v8361;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v8478;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v8513;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v8661;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8696;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v9027;

    // 0x14014ff7b: mov rax, rcx
    rax = v9021;

    // 0x14014ff88: mov r10, rsi
    r10 = v9155;

    // 0x14014ff8b: imul r10, r8
    r10 = 0x0;

    // 0x14014ff8f: mov rbx, r10
    rbx = v9163;

    // 0x14014ff96: mov rcx, r10
    rcx = v9163;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v9077;

    // 0x14014ffa3: xor rbx, r10
    rbx = v9185;

    // 0x14014ffaa: xor rbx, rsi
    rbx = v9201;

    // 0x14014ffad: shl rax, 0x30
    rax = t117;

    // 0x14014ffb1: or rax, r9
    rax = t118;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffe8: xor rcx, rsi
    rcx = v9250;

    // 0x14014ffeb: xor rcx, rdx
    rcx = v9252;

    // 0x140150003: sub r9, rdx
    r9 = v9272;

    // 0x140150006: mov rdx, rax
    rdx = v9219;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t119;
    *(uint8_t*)0x7fff001fee4e = t120;
    *(uint8_t*)0x7fff001fee4d = t121;
    *(uint8_t*)0x7fff001fee4c = t122;
    *(uint8_t*)0x7fff001fee4b = t123;
    *(uint8_t*)0x7fff001fee4a = t124;
    *(uint8_t*)0x7fff001fee49 = t125;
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
    *(uint8_t*)0x7fff001fee77 = t126;
    *(uint8_t*)0x7fff001fee76 = t127;
    *(uint8_t*)0x7fff001fee75 = t128;
    *(uint8_t*)0x7fff001fee74 = t129;
    *(uint8_t*)0x7fff001fee73 = t130;
    *(uint8_t*)0x7fff001fee72 = t131;
    *(uint8_t*)0x7fff001fee71 = t132;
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
    *(uint8_t*)0x7fff001fee97 = t133;
    *(uint8_t*)0x7fff001fee96 = t134;
    *(uint8_t*)0x7fff001fee95 = t135;
    *(uint8_t*)0x7fff001fee94 = t136;
    *(uint8_t*)0x7fff001fee93 = t137;
    *(uint8_t*)0x7fff001fee92 = t138;
    *(uint8_t*)0x7fff001fee91 = t139;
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
    *(uint8_t*)0x7fff001feecf = t140;
    *(uint8_t*)0x7fff001feece = t141;
    *(uint8_t*)0x7fff001feecd = t142;
    *(uint8_t*)0x7fff001feecc = t143;
    *(uint8_t*)0x7fff001feecb = t144;
    *(uint8_t*)0x7fff001feeca = t145;
    *(uint8_t*)0x7fff001feec9 = t146;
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
    *(uint128_t*)0x7fff001feef0 = 0x0;

    // 0x14038d171: push rax
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t147;
    *(uint8_t*)0x7fff001fee26 = t148;
    *(uint8_t*)0x7fff001fee25 = t149;
    *(uint8_t*)0x7fff001fee24 = t150;
    *(uint8_t*)0x7fff001fee23 = t151;
    *(uint8_t*)0x7fff001fee22 = t152;
    *(uint8_t*)0x7fff001fee21 = t153;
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
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t154;
    *(uint8_t*)0x7fff001fef2e = t155;
    *(uint8_t*)0x7fff001fef2d = t156;
    *(uint8_t*)0x7fff001fef2c = t157;
    *(uint8_t*)0x7fff001fef2b = t158;
    *(uint8_t*)0x7fff001fef2a = t159;
    *(uint8_t*)0x7fff001fef29 = t160;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t161;
    *(uint8_t*)0x7fff001fef3e = t162;
    *(uint8_t*)0x7fff001fef3d = t163;
    *(uint8_t*)0x7fff001fef3c = t164;
    *(uint8_t*)0x7fff001fef3b = t165;
    *(uint8_t*)0x7fff001fef3a = t166;
    *(uint8_t*)0x7fff001fef39 = t167;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t168;
    *(uint8_t*)0x7fff001fef46 = t169;
    *(uint8_t*)0x7fff001fef45 = t170;
    *(uint8_t*)0x7fff001fef44 = t171;
    *(uint8_t*)0x7fff001fef43 = t172;
    *(uint8_t*)0x7fff001fef42 = t173;
    *(uint8_t*)0x7fff001fef41 = t174;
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
    *(uint8_t*)0x7fff001fef67 = t175;
    *(uint8_t*)0x7fff001fef66 = t176;
    *(uint8_t*)0x7fff001fef65 = t177;
    *(uint8_t*)0x7fff001fef64 = t178;
    *(uint8_t*)0x7fff001fef63 = t179;
    *(uint8_t*)0x7fff001fef62 = t180;
    *(uint8_t*)0x7fff001fef61 = t181;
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
    *(uint8_t*)0x7fff001fef97 = t182;
    *(uint8_t*)0x7fff001fef96 = t183;
    *(uint8_t*)0x7fff001fef95 = t184;
    *(uint8_t*)0x7fff001fef94 = t185;
    *(uint8_t*)0x7fff001fef93 = t186;
    *(uint8_t*)0x7fff001fef92 = t187;
    *(uint8_t*)0x7fff001fef91 = t188;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t189;
    *(uint8_t*)0x7fff001fef9e = t190;
    *(uint8_t*)0x7fff001fef9d = t191;
    *(uint8_t*)0x7fff001fef9c = t192;
    *(uint8_t*)0x7fff001fef9b = t193;
    *(uint8_t*)0x7fff001fef9a = t194;
    *(uint8_t*)0x7fff001fef99 = t195;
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
    *(uint8_t*)0x7fff001fefb7 = t196;
    *(uint8_t*)0x7fff001fefb6 = t197;
    *(uint8_t*)0x7fff001fefb5 = t198;
    *(uint8_t*)0x7fff001fefb4 = t199;
    *(uint8_t*)0x7fff001fefb3 = t200;
    *(uint8_t*)0x7fff001fefb2 = t201;
    *(uint8_t*)0x7fff001fefb1 = t202;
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

    // 0x140405c9e: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1428f7bb4: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1428f7bc2: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x1428f7bd7: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x1420a61b4: push rbp
    *(uint8_t*)0x7fff001fee37 = t175;
    *(uint8_t*)0x7fff001fee36 = t176;
    *(uint8_t*)0x7fff001fee35 = t177;
    *(uint8_t*)0x7fff001fee34 = t178;
    *(uint8_t*)0x7fff001fee33 = t179;
    *(uint8_t*)0x7fff001fee32 = t180;
    *(uint8_t*)0x7fff001fee31 = t181;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1420a620b: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xace7e1376bb1a7;

    // 0x1420a6212: mov qword ptr [rbp - 0x90], rdi
    *(uint64_t*)0x7fff001feda0 = v2869;

    // 0x1420a6225: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xace7e1376bb1a8;

    // 0x1420a622c: mov qword ptr [rbp - 0x30], rdi
    *(uint64_t*)0x7fff001fee00 = v2899;

    // 0x1420a623d: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xed611751c9cec3e;

    // 0x1420a6247: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v2929;

    // 0x1420a6255: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xed611751c9cec3d;

    // 0x1420a6271: mov qword ptr [rbp - 0x48], r9
    *(uint64_t*)0x7fff001fede8 = v2981;

    // 0x1420a628f: mov qword ptr [rbp - 0xc0], rdi
    *(uint64_t*)0x7fff001fed70 = v3011;

    // 0x1420a62c0: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = 0x6e;
    *(uint8_t*)0x7fff001fede6 = 0x75;
    *(uint8_t*)0x7fff001fede5 = 0x91;
    *(uint8_t*)0x7fff001fede4 = 0x7a;
    *(uint8_t*)0x7fff001fede3 = 0xf1;
    *(uint8_t*)0x7fff001fede2 = 0x7c;
    *(uint8_t*)0x7fff001fede1 = 0x5c;
    *(uint64_t*)0x7fff001fede0 = v3071;

    // 0x1420a62ee: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = 0xea;
    *(uint8_t*)0x7fff001fedde = 0x2;
    *(uint8_t*)0x7fff001feddd = 0xe2;
    *(uint8_t*)0x7fff001feddc = 0x47;
    *(uint8_t*)0x7fff001feddb = 0x1d;
    *(uint8_t*)0x7fff001fedda = 0xfb;
    *(uint8_t*)0x7fff001fedd9 = 0x5e;
    *(uint64_t*)0x7fff001fedd8 = v3131;

    // 0x1420a631c: mov qword ptr [rbp - 0x80], rdi
    *(uint64_t*)0x7fff001fedb0 = v3191;

    // 0x1420a634a: mov qword ptr [rbp - 0x78], rdi
    *(uint64_t*)0x7fff001fedb8 = v3251;

    // 0x1420a6378: mov qword ptr [rbp - 0x70], rdi
    *(uint64_t*)0x7fff001fedc0 = v3311;

    // 0x1420a63a6: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v3371;

    // 0x1420a63d1: mov qword ptr [rbp - 0x68], rsi
    *(uint64_t*)0x7fff001fedc8 = v3429;

    // 0x1420a63e8: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v3459;

    // 0x1420a6404: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x1;
    *(uint8_t*)0x7fff001fed33 = 0x40;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x3d;
    *(uint64_t*)0x7fff001fed30 = v3496;

    // 0x1420a6415: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v3511;

    // 0x1420a6436: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v3549;

    // 0x1420a6442: mov qword ptr [rbp - 0x220], rcx
    *(uint8_t*)0x7fff001fec17 = 0x0;
    *(uint8_t*)0x7fff001fec16 = 0x0;
    *(uint8_t*)0x7fff001fec15 = 0x0;
    *(uint8_t*)0x7fff001fec14 = 0x0;
    *(uint8_t*)0x7fff001fec13 = 0x0;
    *(uint8_t*)0x7fff001fec12 = 0x0;
    *(uint8_t*)0x7fff001fec11 = 0x0;
    *(uint64_t*)0x7fff001fec10 = v3568;

    // 0x1420a64c9: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1420a64cf: mov qword ptr [rbp - 0xa0], rax
    *(uint64_t*)0x7fff001fed90 = v3742;

    // 0x1420a64d9: mov dword ptr [rbp - 0xe0], ebx
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint8_t*)0x7fff001fed50 = 0x1;
    *(uint32_t*)0x7fff001fed50 = 0x1;

    // 0x1420a64ec: mov qword ptr [rbp - 0xa8], r8
    *(uint64_t*)0x7fff001fed88 = v3581;

    // 0x1420a6515: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v3716;

    // 0x1420a6527: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1420a652d: mov qword ptr [rbp - 0xb8], rax
    *(uint64_t*)0x7fff001fed78 = v3868;

    // 0x1420a6538: mov dword ptr [rbp - 0xdc], esi
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x1;
    *(uint32_t*)0x7fff001fed54 = 0x1;

    // 0x1420a6578: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1420a657e: mov qword ptr [rbp - 0xb0], rax
    *(uint64_t*)0x7fff001fed80 = v3970;

    // 0x1420a658d: mov qword ptr [rbp - 0x1b0], rax
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v3985;

    // 0x1420a65c1: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xe8e8075305cfbc7c;

    // 0x1420a6625: mov qword ptr [rbp - 0x28], r8
    *(uint64_t*)0x7fff001fee08 = v4148;

    // 0x1420a667a: mov qword ptr [rbp - 0x98], r15
    *(uint64_t*)0x7fff001fed98 = v4011;

    // 0x1420a669c: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = 0x89;
    *(uint8_t*)0x7fff001fed6e = 0x1e;
    *(uint8_t*)0x7fff001fed6d = 0x1f;
    *(uint8_t*)0x7fff001fed6c = 0x42;
    *(uint8_t*)0x7fff001fed6b = 0xd4;
    *(uint8_t*)0x7fff001fed6a = 0x5a;
    *(uint8_t*)0x7fff001fed69 = 0x94;
    *(uint64_t*)0x7fff001fed68 = v4169;

    // 0x1420a66bd: mov qword ptr [rbp - 0x1f0], rcx
    *(uint8_t*)0x7fff001fec47 = 0x0;
    *(uint8_t*)0x7fff001fec46 = 0x0;
    *(uint8_t*)0x7fff001fec45 = 0x0;
    *(uint8_t*)0x7fff001fec44 = 0x0;
    *(uint8_t*)0x7fff001fec43 = 0x0;
    *(uint8_t*)0x7fff001fec42 = 0x0;
    *(uint8_t*)0x7fff001fec41 = 0x2;
    *(uint64_t*)0x7fff001fec40 = v4322;

    // 0x1420a66df: mov qword ptr [rbp - 0x1f8], rcx
    *(uint8_t*)0x7fff001fec3f = 0x0;
    *(uint8_t*)0x7fff001fec3e = 0x0;
    *(uint8_t*)0x7fff001fec3d = 0x0;
    *(uint8_t*)0x7fff001fec3c = 0x0;
    *(uint8_t*)0x7fff001fec3b = 0x0;
    *(uint8_t*)0x7fff001fec3a = 0x0;
    *(uint8_t*)0x7fff001fec39 = 0x0;
    *(uint64_t*)0x7fff001fec38 = v4366;

    // 0x1420a6736: mov qword ptr [rbp - 0x1b8], rdi
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x1;
    *(uint8_t*)0x7fff001fec7b = 0x40;
    *(uint8_t*)0x7fff001fec7a = 0x14;
    *(uint8_t*)0x7fff001fec79 = 0xff;
    *(uint64_t*)0x7fff001fec78 = v4444;

    // 0x1420a67a9: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x1;
    *(uint8_t*)0x7fff001fecfb = 0x40;
    *(uint8_t*)0x7fff001fecfa = 0x33;
    *(uint8_t*)0x7fff001fecf9 = 0x7b;
    *(uint64_t*)0x7fff001fecf8 = v4580;

    // 0x1420a67b3: mov qword ptr [rbp - 0x130], r14
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v4058;

    // 0x1420a67be: mov qword ptr [rbp - 0x10], r10
    *(uint64_t*)0x7fff001fee20 = v4618;

    // 0x1420a67d0: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v4637;

    // 0x1420a67db: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v4664;

    // 0x1420a67e9: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x7f;
    *(uint8_t*)0x7fff001fecec = 0xff;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x1f;
    *(uint8_t*)0x7fff001fece9 = 0xf0;
    *(uint64_t*)0x7fff001fece8 = v4681;

    // 0x1420a67f7: mov qword ptr [rbp - 0x140], r15
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v4708;

    // 0x1420a6804: mov qword ptr [rbp - 0x200], rax
    *(uint8_t*)0x7fff001fec37 = 0x88;
    *(uint8_t*)0x7fff001fec36 = 0x69;
    *(uint8_t*)0x7fff001fec35 = 0x78;
    *(uint8_t*)0x7fff001fec34 = 0x3;
    *(uint8_t*)0x7fff001fec33 = 0x69;
    *(uint8_t*)0x7fff001fec32 = 0xc1;
    *(uint8_t*)0x7fff001fec31 = 0x87;
    *(uint64_t*)0x7fff001fec30 = v4725;

    // 0x1420a682d: mov qword ptr [rbp - 0x1c0], rax
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint64_t*)0x7fff001fec70 = v4776;

    // 0x1420a685d: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0xbf;
    *(uint8_t*)0x7fff001fed3e = 0xaf;
    *(uint8_t*)0x7fff001fed3d = 0x2a;
    *(uint8_t*)0x7fff001fed3c = 0xdc;
    *(uint8_t*)0x7fff001fed3b = 0xff;
    *(uint8_t*)0x7fff001fed3a = 0xf8;
    *(uint8_t*)0x7fff001fed39 = 0xa4;
    *(uint64_t*)0x7fff001fed38 = v4829;

    // 0x1420a6869: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t203;
    *(uint8_t*)0x7fff001fed5e = t204;
    *(uint8_t*)0x7fff001fed5d = t205;
    *(uint8_t*)0x7fff001fed5c = t206;
    *(uint8_t*)0x7fff001fed5b = t207;
    *(uint8_t*)0x7fff001fed5a = t208;
    *(uint8_t*)0x7fff001fed59 = t209;
    *(uint64_t*)0x7fff001fed58 = v4842;

    // 0x1420a6875: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t210;
    *(uint8_t*)0x7fff001fedfe = t211;
    *(uint8_t*)0x7fff001fedfd = t212;
    *(uint8_t*)0x7fff001fedfc = t213;
    *(uint8_t*)0x7fff001fedfb = t214;
    *(uint8_t*)0x7fff001fedfa = t215;
    *(uint8_t*)0x7fff001fedf9 = t216;
    *(uint64_t*)0x7fff001fedf8 = v4855;

    // 0x1420a6883: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t217;
    *(uint8_t*)0x7fff001fedf6 = t218;
    *(uint8_t*)0x7fff001fedf5 = t219;
    *(uint8_t*)0x7fff001fedf4 = t220;
    *(uint8_t*)0x7fff001fedf3 = t221;
    *(uint8_t*)0x7fff001fedf2 = t222;
    *(uint8_t*)0x7fff001fedf1 = t223;
    *(uint64_t*)0x7fff001fedf0 = v4870;

    // 0x1420a688f: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = t224;
    *(uint8_t*)0x7fff001fece6 = t225;
    *(uint8_t*)0x7fff001fece5 = t226;
    *(uint8_t*)0x7fff001fece4 = t227;
    *(uint8_t*)0x7fff001fece3 = t228;
    *(uint8_t*)0x7fff001fece2 = t229;
    *(uint8_t*)0x7fff001fece1 = t230;
    *(uint64_t*)0x7fff001fece0 = v4883;

    // 0x1420a689e: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v4896;

    // 0x1420a68ad: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v4909;

    // 0x1420a68bc: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v4922;

    // 0x1420a68cb: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v4935;

    // 0x1420a68da: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t231;
    *(uint8_t*)0x7fff001fed4e = t232;
    *(uint8_t*)0x7fff001fed4d = t233;
    *(uint8_t*)0x7fff001fed4c = t234;
    *(uint8_t*)0x7fff001fed4b = t235;
    *(uint8_t*)0x7fff001fed4a = t236;
    *(uint8_t*)0x7fff001fed49 = t237;
    *(uint64_t*)0x7fff001fed48 = v4948;

    // 0x1420a68e9: mov qword ptr [rbp - 0x1d0], rcx
    *(uint8_t*)0x7fff001fec67 = t238;
    *(uint8_t*)0x7fff001fec66 = t239;
    *(uint8_t*)0x7fff001fec65 = t240;
    *(uint8_t*)0x7fff001fec64 = t241;
    *(uint8_t*)0x7fff001fec63 = t242;
    *(uint8_t*)0x7fff001fec62 = t243;
    *(uint8_t*)0x7fff001fec61 = t244;
    *(uint64_t*)0x7fff001fec60 = v4961;

    // 0x1420a68f8: mov qword ptr [rbp - 0x1e0], rcx
    *(uint8_t*)0x7fff001fec57 = t245;
    *(uint8_t*)0x7fff001fec56 = t246;
    *(uint8_t*)0x7fff001fec55 = t247;
    *(uint8_t*)0x7fff001fec54 = t248;
    *(uint8_t*)0x7fff001fec53 = t249;
    *(uint8_t*)0x7fff001fec52 = t250;
    *(uint8_t*)0x7fff001fec51 = t251;
    *(uint64_t*)0x7fff001fec50 = v4974;

    // 0x1420a6907: mov qword ptr [rbp - 0x208], rcx
    *(uint8_t*)0x7fff001fec2f = t252;
    *(uint8_t*)0x7fff001fec2e = t253;
    *(uint8_t*)0x7fff001fec2d = t254;
    *(uint8_t*)0x7fff001fec2c = t255;
    *(uint8_t*)0x7fff001fec2b = t256;
    *(uint8_t*)0x7fff001fec2a = t257;
    *(uint8_t*)0x7fff001fec29 = t258;
    *(uint64_t*)0x7fff001fec28 = v4987;

    // 0x1420a6916: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t259;
    *(uint8_t*)0x7fff001fed46 = t260;
    *(uint8_t*)0x7fff001fed45 = t261;
    *(uint8_t*)0x7fff001fed44 = t262;
    *(uint8_t*)0x7fff001fed43 = t263;
    *(uint8_t*)0x7fff001fed42 = t264;
    *(uint8_t*)0x7fff001fed41 = t265;
    *(uint64_t*)0x7fff001fed40 = v5000;

    // 0x1420a6925: mov qword ptr [rbp - 0x210], rcx
    *(uint8_t*)0x7fff001fec27 = t266;
    *(uint8_t*)0x7fff001fec26 = t267;
    *(uint8_t*)0x7fff001fec25 = t268;
    *(uint8_t*)0x7fff001fec24 = t269;
    *(uint8_t*)0x7fff001fec23 = t270;
    *(uint8_t*)0x7fff001fec22 = t271;
    *(uint8_t*)0x7fff001fec21 = t272;
    *(uint64_t*)0x7fff001fec20 = v5013;

    // 0x1420a6934: mov qword ptr [rbp - 0x218], rcx
    *(uint8_t*)0x7fff001fec1f = t273;
    *(uint8_t*)0x7fff001fec1e = t274;
    *(uint8_t*)0x7fff001fec1d = t275;
    *(uint8_t*)0x7fff001fec1c = t276;
    *(uint8_t*)0x7fff001fec1b = t277;
    *(uint8_t*)0x7fff001fec1a = t278;
    *(uint8_t*)0x7fff001fec19 = t279;
    *(uint64_t*)0x7fff001fec18 = v5026;

    // 0x1420a6943: mov qword ptr [rbp - 0x1d8], rcx
    *(uint8_t*)0x7fff001fec5f = 0xf1;
    *(uint8_t*)0x7fff001fec5e = 0x1a;
    *(uint8_t*)0x7fff001fec5d = 0x41;
    *(uint8_t*)0x7fff001fec5c = 0x92;
    *(uint8_t*)0x7fff001fec5b = 0x4f;
    *(uint8_t*)0x7fff001fec5a = 0x73;
    *(uint8_t*)0x7fff001fec59 = 0x14;
    *(uint64_t*)0x7fff001fec58 = v5039;

    // 0x1420a695f: mov qword ptr [rcx + r9], r10
    *(uint8_t*)0x7fff001fed17 = 0xfc;
    *(uint8_t*)0x7fff001fed16 = 0x95;
    *(uint8_t*)0x7fff001fed15 = 0x65;
    *(uint8_t*)0x7fff001fed14 = 0xaa;
    *(uint8_t*)0x7fff001fed13 = 0xc8;
    *(uint8_t*)0x7fff001fed12 = 0x5e;
    *(uint8_t*)0x7fff001fed11 = 0x28;
    *(uint64_t*)0x7fff001fed10 = v5056;

    // 0x1420a697f: mov qword ptr [rbp - 0x1a8], rcx
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v5103;

    // 0x1420a69d8: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1420a69df: mov qword ptr [rbp - 0x1a0], r8
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v5204;

    // 0x1420a6a72: mov qword ptr [rbp - 0x188], rcx
    *(uint8_t*)0x7fff001fecaf = 0xe4;
    *(uint8_t*)0x7fff001fecae = 0xbf;
    *(uint8_t*)0x7fff001fecad = 0xae;
    *(uint8_t*)0x7fff001fecac = 0x87;
    *(uint8_t*)0x7fff001fecab = 0x8e;
    *(uint8_t*)0x7fff001fecaa = 0xf;
    *(uint8_t*)0x7fff001feca9 = 0x6d;
    *(uint64_t*)0x7fff001feca8 = v5342;

    // 0x1420a6a86: mov qword ptr [rbp - 0xd0], r14
    *(uint64_t*)0x7fff001fed60 = v5284;

    // 0x1420a6ac1: mov qword ptr [rbp - 0x190], rcx
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v5447;

    // 0x1420a6b04: mov qword ptr [rbp - 0x180], rcx
    *(uint8_t*)0x7fff001fecb7 = 0x62;
    *(uint8_t*)0x7fff001fecb6 = 0xc8;
    *(uint8_t*)0x7fff001fecb5 = 0x35;
    *(uint8_t*)0x7fff001fecb4 = 0xc0;
    *(uint8_t*)0x7fff001fecb3 = 0x92;
    *(uint8_t*)0x7fff001fecb2 = 0x44;
    *(uint8_t*)0x7fff001fecb1 = 0xf9;
    *(uint64_t*)0x7fff001fecb0 = v5520;

    // 0x1420a6b29: mov qword ptr [rbp - 0x1e8], rax
    *(uint8_t*)0x7fff001fec4f = 0xfc;
    *(uint8_t*)0x7fff001fec4e = 0x95;
    *(uint8_t*)0x7fff001fec4d = 0x65;
    *(uint8_t*)0x7fff001fec4c = 0xaa;
    *(uint8_t*)0x7fff001fec4b = 0xc8;
    *(uint8_t*)0x7fff001fec4a = 0x5e;
    *(uint8_t*)0x7fff001fec49 = 0x28;
    *(uint64_t*)0x7fff001fec48 = v5565;

    // 0x1420a6b42: mov qword ptr [rbp - 0x1c8], rax
    *(uint8_t*)0x7fff001fec6f = 0xfc;
    *(uint8_t*)0x7fff001fec6e = 0x95;
    *(uint8_t*)0x7fff001fec6d = 0x65;
    *(uint8_t*)0x7fff001fec6c = 0xaa;
    *(uint8_t*)0x7fff001fec6b = 0xc8;
    *(uint8_t*)0x7fff001fec6a = 0x5e;
    *(uint8_t*)0x7fff001fec69 = 0x28;
    *(uint64_t*)0x7fff001fec68 = v5582;

    // 0x1420a6b5b: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0xfc;
    *(uint8_t*)0x7fff001fed76 = 0x95;
    *(uint8_t*)0x7fff001fed75 = 0x65;
    *(uint8_t*)0x7fff001fed74 = 0xaa;
    *(uint8_t*)0x7fff001fed73 = 0xc8;
    *(uint8_t*)0x7fff001fed72 = 0x5e;
    *(uint8_t*)0x7fff001fed71 = 0x28;
    *(uint64_t*)0x7fff001fed70 = v5599;

    // 0x1420a6b7f: mov qword ptr [rbp - 0x80], r10
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v5629;

    // 0x1420a6bc3: mov qword ptr [rbp - 0x160], r12
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x7f;
    *(uint8_t*)0x7fff001fecd4 = 0xff;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x1f;
    *(uint8_t*)0x7fff001fecd1 = 0xee;
    *(uint64_t*)0x7fff001fecd0 = v2673;

    // 0x1420a6c07: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v5787;

    // 0x1420a6c79: mov qword ptr [rbp - 0x128], r15
    *(uint8_t*)0x7fff001fed0f = 0xfc;
    *(uint8_t*)0x7fff001fed0e = 0x95;
    *(uint8_t*)0x7fff001fed0d = 0x65;
    *(uint8_t*)0x7fff001fed0c = 0xaa;
    *(uint8_t*)0x7fff001fed0b = 0xc8;
    *(uint8_t*)0x7fff001fed0a = 0x5e;
    *(uint8_t*)0x7fff001fed09 = 0x28;
    *(uint64_t*)0x7fff001fed08 = v5616;

    // 0x1420a6cae: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xee596c85400db977;

    // 0x1420a6ce7: mov qword ptr [rbp - 0x70], r9
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v6047;

    // 0x1420a6cf5: mov qword ptr [rbp - 0x198], r10
    *(uint8_t*)0x7fff001fec9f = 0x12;
    *(uint8_t*)0x7fff001fec9e = 0x26;
    *(uint8_t*)0x7fff001fec9d = 0xfa;
    *(uint8_t*)0x7fff001fec9c = 0x69;
    *(uint8_t*)0x7fff001fec9b = 0x39;
    *(uint8_t*)0x7fff001fec9a = 0x54;
    *(uint8_t*)0x7fff001fec99 = 0x76;
    *(uint64_t*)0x7fff001fec98 = v6076;

    // 0x1420a6d60: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6211;

    // 0x1420a6e79: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v6532;

    // 0x1420a6ea9: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v6585;

    // 0x1420a6ec9: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0xfc;
    *(uint8_t*)0x7fff001fed8e = 0x95;
    *(uint8_t*)0x7fff001fed8d = 0x65;
    *(uint8_t*)0x7fff001fed8c = 0xaa;
    *(uint8_t*)0x7fff001fed8b = 0xc8;
    *(uint8_t*)0x7fff001fed8a = 0x5e;
    *(uint8_t*)0x7fff001fed89 = 0x28;
    *(uint64_t*)0x7fff001fed88 = v6620;

    // 0x1420a6edf: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6637;

    // 0x1420a6f15: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v6694;

    // 0x1420a6f2b: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v6711;

    // 0x1420a6f79: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x17;
    *(uint8_t*)0x7fff001fee0e = 0x90;
    *(uint8_t*)0x7fff001fee0d = 0xfe;
    *(uint8_t*)0x7fff001fee0c = 0x43;
    *(uint8_t*)0x7fff001fee0b = 0x34;
    *(uint8_t*)0x7fff001fee0a = 0x9e;
    *(uint8_t*)0x7fff001fee09 = 0x9c;
    *(uint64_t*)0x7fff001fee08 = v6825;

    // 0x1420a702b: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t280;
    *(uint8_t*)0x7fff001fed5e = t281;
    *(uint8_t*)0x7fff001fed5d = t282;
    *(uint8_t*)0x7fff001fed5c = t283;
    *(uint8_t*)0x7fff001fed5b = t284;
    *(uint8_t*)0x7fff001fed5a = t285;
    *(uint8_t*)0x7fff001fed59 = t286;
    *(uint64_t*)0x7fff001fed58 = v7037;

    // 0x1420a7068: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v7026;

    // 0x1420a7078: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v7115;

    // 0x1420a7083: mov qword ptr [rbp - 0xb0], r9
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v7122;

    // 0x1420a708d: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x60;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x4;
    *(uint64_t*)0x7fff001fed60 = v7157;

    // 0x1420a70d4: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v7216;

    // 0x1420a7105: mov qword ptr [rbp - 0xa0], rdi
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v7290;

    // 0x1420a7113: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v7312;

    // 0x1420a7129: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t287;
    *(uint8_t*)0x7fff001fedf6 = t288;
    *(uint8_t*)0x7fff001fedf5 = t289;
    *(uint8_t*)0x7fff001fedf4 = t290;
    *(uint8_t*)0x7fff001fedf3 = t291;
    *(uint8_t*)0x7fff001fedf2 = t292;
    *(uint8_t*)0x7fff001fedf1 = t293;
    *(uint64_t*)0x7fff001fedf0 = v7347;

    // 0x1420a71a3: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v7511;

    // 0x1420a71aa: mov qword ptr [rbp - 8], rdx
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v7530;

    // 0x1420a71e4: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v7596;

    // 0x1420a71ee: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v7615;

    // 0x1420a7200: or eax, r10d
    *(bytes<0>*)<sym> = t294;

    // 0x1420a7203: lea edi, [r15 + r10]
    *(bytes<0>*)<sym> = t294;

    // 0x1420a7211: mov esi, r10d
    *(bytes<0>*)<sym> = t294;

    // 0x1420a7214: and esi, r11d
    *(bytes<0>*)<sym> = t295;

    // 0x1420a7217: and edx, r11d
    *(bytes<0>*)<sym> = t296;

    // 0x1420a722b: mov r12d, eax
    *(bytes<0>*)<sym> = t297;

    // 0x1420a722e: and r12d, r11d
    *(bytes<0>*)<sym> = t298;

    // 0x1420a7231: lea r9d, [rcx + rax]
    *(bytes<0>*)<sym> = t297;

    // 0x1420a7235: or eax, ecx
    *(bytes<0>*)<sym> = t297;

    // 0x1420a7239: cmp esi, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1420a7241: cmp edi, edx
    *(bytes<0>*)<sym> = t299;

    // 0x1420a724d: and edx, r11d
    *(bytes<0>*)<sym> = t300;

    // 0x1420a7253: sub r9d, r8d
    *(bytes<0>*)<sym> = t301;

    // 0x1420a7256: and r11d, r9d
    *(bytes<0>*)<sym> = t302;

    // 0x1420a726e: cmp r12d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1420a7277: test ecx, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1420a7285: cmp r11d, edx
    *(bytes<0>*)<sym> = t303;

    // 0x1420a72ab: mov qword ptr [r11 + rcx], r12
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v7902;

    // 0x1420a72af: add eax, r8d
    *(bytes<0>*)<sym> = t304;

    // 0x1420a72b2: neg eax
    *(bytes<0>*)<sym> = t305;

    // 0x1420a72b4: test eax, 0x1fffffff
    *(bytes<0>*)<sym> = t306;

    // 0x1420a72db: movzx ecx, r15b
    *(bytes<0>*)<sym> = t307;
    *(bytes<0>*)<sym> = t308;

    // 0x1420a7316: mov qword ptr [r12], rdx
    *(uint8_t*)0x7fff001fee47 = 0x17;
    *(uint8_t*)0x7fff001fee46 = 0x90;
    *(uint8_t*)0x7fff001fee45 = 0xfe;
    *(uint8_t*)0x7fff001fee44 = 0x43;
    *(uint8_t*)0x7fff001fee43 = 0x34;
    *(uint8_t*)0x7fff001fee42 = 0x9e;
    *(uint8_t*)0x7fff001fee41 = 0x9c;
    *(uint64_t*)0x7fff001fee40 = v8055;

    // 0x1420a7321: mov qword ptr [r12 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t309;
    *(uint8_t*)0x7fff001fee4e = t310;
    *(uint8_t*)0x7fff001fee4d = t311;
    *(uint8_t*)0x7fff001fee4c = t312;
    *(uint8_t*)0x7fff001fee4b = t313;
    *(uint8_t*)0x7fff001fee4a = t314;
    *(uint8_t*)0x7fff001fee49 = t315;
    *(uint64_t*)0x7fff001fee48 = v8068;

    // 0x1420a732a: mov qword ptr [r12 + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint64_t*)0x7fff001fee70 = v8081;

    // 0x1420a7336: mov qword ptr [r12 + 0x48], rdx
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v8094;

    // 0x1420a733f: mov qword ptr [r12 + 0x50], rdx
    *(uint8_t*)0x7fff001fee97 = t316;
    *(uint8_t*)0x7fff001fee96 = t317;
    *(uint8_t*)0x7fff001fee95 = t318;
    *(uint8_t*)0x7fff001fee94 = t319;
    *(uint8_t*)0x7fff001fee93 = t320;
    *(uint8_t*)0x7fff001fee92 = t321;
    *(uint8_t*)0x7fff001fee91 = t322;
    *(uint64_t*)0x7fff001fee90 = v8107;

    // 0x1420a7344: mov qword ptr [r12 + 0x88], r13
    *(uint8_t*)0x7fff001feecf = t323;
    *(uint8_t*)0x7fff001feece = t324;
    *(uint8_t*)0x7fff001feecd = t325;
    *(uint8_t*)0x7fff001feecc = t326;
    *(uint8_t*)0x7fff001feecb = t327;
    *(uint8_t*)0x7fff001feeca = t328;
    *(uint8_t*)0x7fff001feec9 = t329;
    *(uint64_t*)0x7fff001feec8 = v7268;

    // 0x1420a7350: mov qword ptr [r12 + 0xb0], rdx
    *(uint8_t*)0x7fff001feef7 = 0x0;
    *(uint8_t*)0x7fff001feef6 = 0x0;
    *(uint8_t*)0x7fff001feef5 = 0x0;
    *(uint8_t*)0x7fff001feef4 = 0x0;
    *(uint8_t*)0x7fff001feef3 = 0x0;
    *(uint8_t*)0x7fff001feef2 = 0x0;
    *(uint8_t*)0x7fff001feef1 = 0x0;
    *(uint64_t*)0x7fff001feef0 = v8131;

    // 0x1420a735c: mov qword ptr [r12 + 0xb8], rdx
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x0;
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x0;
    *(uint8_t*)0x7fff001feef9 = 0x0;
    *(uint64_t*)0x7fff001feef8 = v8144;

    // 0x1420a736b: mov qword ptr [r12 + 0xd8], rdx
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint64_t*)0x7fff001fef18 = v8157;

    // 0x1420a7377: mov qword ptr [r12 + 0xe0], rdx
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint64_t*)0x7fff001fef20 = v8170;

    // 0x1420a737f: mov qword ptr [r12 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t330;
    *(uint8_t*)0x7fff001fef2e = t331;
    *(uint8_t*)0x7fff001fef2d = t332;
    *(uint8_t*)0x7fff001fef2c = t333;
    *(uint8_t*)0x7fff001fef2b = t334;
    *(uint8_t*)0x7fff001fef2a = t335;
    *(uint8_t*)0x7fff001fef29 = t336;
    *(uint64_t*)0x7fff001fef28 = v8029;

    // 0x1420a73fa: mov qword ptr [r12 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v8293;

    // 0x1420a741e: mov qword ptr [r12 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = t337;
    *(uint8_t*)0x7fff001fef3e = t338;
    *(uint8_t*)0x7fff001fef3d = t339;
    *(uint8_t*)0x7fff001fef3c = t340;
    *(uint8_t*)0x7fff001fef3b = t341;
    *(uint8_t*)0x7fff001fef3a = t342;
    *(uint8_t*)0x7fff001fef39 = t343;
    *(uint64_t*)0x7fff001fef38 = v8326;

    // 0x1420a743e: mov qword ptr [r12 + 0x100], rcx
    *(uint8_t*)0x7fff001fef47 = t344;
    *(uint8_t*)0x7fff001fef46 = t345;
    *(uint8_t*)0x7fff001fef45 = t346;
    *(uint8_t*)0x7fff001fef44 = t347;
    *(uint8_t*)0x7fff001fef43 = t348;
    *(uint8_t*)0x7fff001fef42 = t349;
    *(uint8_t*)0x7fff001fef41 = t350;
    *(uint64_t*)0x7fff001fef40 = v8361;

    // 0x1420a74ce: mov qword ptr [r12 + 0x120], r8
    *(uint8_t*)0x7fff001fef67 = t351;
    *(uint8_t*)0x7fff001fef66 = t352;
    *(uint8_t*)0x7fff001fef65 = t353;
    *(uint8_t*)0x7fff001fef64 = t354;
    *(uint8_t*)0x7fff001fef63 = t355;
    *(uint8_t*)0x7fff001fef62 = t356;
    *(uint8_t*)0x7fff001fef61 = t357;
    *(uint64_t*)0x7fff001fef60 = v8478;

    // 0x1420a74ee: mov qword ptr [r12 + 0x150], rsi
    *(uint8_t*)0x7fff001fef97 = t358;
    *(uint8_t*)0x7fff001fef96 = t359;
    *(uint8_t*)0x7fff001fef95 = t360;
    *(uint8_t*)0x7fff001fef94 = t361;
    *(uint8_t*)0x7fff001fef93 = t362;
    *(uint8_t*)0x7fff001fef92 = t363;
    *(uint8_t*)0x7fff001fef91 = t364;
    *(uint64_t*)0x7fff001fef90 = v8513;

    // 0x1420a756f: mov qword ptr [r12 + 0x158], r9
    *(uint8_t*)0x7fff001fef9f = t365;
    *(uint8_t*)0x7fff001fef9e = t366;
    *(uint8_t*)0x7fff001fef9d = t367;
    *(uint8_t*)0x7fff001fef9c = t368;
    *(uint8_t*)0x7fff001fef9b = t369;
    *(uint8_t*)0x7fff001fef9a = t370;
    *(uint8_t*)0x7fff001fef99 = t371;
    *(uint64_t*)0x7fff001fef98 = v8661;

    // 0x1420a7590: mov qword ptr [r12 + 0x170], r9
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v8696;

    // 0x1420a75de: mov qword ptr [r12 + 0x198], r10
    *(uint64_t*)0x7fff001fefd8 = v8781;

    // 0x1420a761e: mov qword ptr [r12 + 0x1a0], r9
    *(uint64_t*)0x7fff001fefe0 = v8843;

    // 0x1420a7655: mov qword ptr [r12 + 0x1a8], r9
    *(uint64_t*)0x7fff001fefe8 = v8896;

    // 0x1403f01c1: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0x1;
    *(uint64_t*)0x7fff001fee38 = 0x1403f01c6;

    // 0x1403f01ce: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3f;
    *(uint8_t*)0x7fff001feff9 = 0x1;
    *(uint64_t*)0x7fff001feff8 = 0x1403f01d2;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t372;
    *(uint8_t*)0x7fff001feff6 = t373;
    *(uint8_t*)0x7fff001feff5 = t374;
    *(uint8_t*)0x7fff001feff4 = t375;
    *(uint8_t*)0x7fff001feff3 = t376;
    *(uint8_t*)0x7fff001feff2 = t377;
    *(uint8_t*)0x7fff001feff1 = t378;
    *(uint64_t*)0x7fff001feff0 = v9033;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t379;
    *(uint8_t*)0x7fff001fefee = t380;
    *(uint8_t*)0x7fff001fefed = t381;
    *(uint8_t*)0x7fff001fefec = t382;
    *(uint8_t*)0x7fff001fefeb = t383;
    *(uint8_t*)0x7fff001fefea = t384;
    *(uint8_t*)0x7fff001fefe9 = t385;
    *(uint64_t*)0x7fff001fefe8 = v9041;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t386;
    *(uint8_t*)0x7fff001fefe6 = t387;
    *(uint8_t*)0x7fff001fefe5 = t388;
    *(uint8_t*)0x7fff001fefe4 = t389;
    *(uint8_t*)0x7fff001fefe3 = t390;
    *(uint8_t*)0x7fff001fefe2 = t391;
    *(uint8_t*)0x7fff001fefe1 = t392;
    *(uint64_t*)0x7fff001fefe0 = v9073;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t393;
    *(uint8_t*)0x7fff001fefde = t394;
    *(uint8_t*)0x7fff001fefdd = t395;
    *(uint8_t*)0x7fff001fefdc = t396;
    *(uint8_t*)0x7fff001fefdb = t397;
    *(uint8_t*)0x7fff001fefda = t398;
    *(uint8_t*)0x7fff001fefd9 = t399;
    *(uint64_t*)0x7fff001fefd8 = v9071;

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
    *(uint8_t*)0x0 = t400;
    *(uint8_t*)0x0 = t400;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t401;
    *(uint8_t*)0x0 = t401;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t402;
    *(uint8_t*)0x0 = t402;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t403;
    *(uint8_t*)0x0 = t403;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t404;
    *(uint8_t*)0x0 = t404;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t405;
    *(uint8_t*)0x0 = t405;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t406;
    *(uint8_t*)0x0 = t406;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t407;
    *(uint8_t*)0x0 = t407;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t408;
    *(uint8_t*)0x0 = t408;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t409;
    *(uint8_t*)0x0 = t409;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t410;
    *(uint8_t*)0x0 = t410;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t411;
    *(uint8_t*)0x0 = t411;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t412;
    *(uint8_t*)0x0 = t412;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t413;
    *(uint8_t*)0x0 = t413;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t414;
    *(uint8_t*)0x0 = t414;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t415;
    *(uint8_t*)0x0 = t415;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t416;
    *(uint8_t*)0x0 = t416;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t417;
    *(uint8_t*)0x0 = t417;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t418;
    *(uint8_t*)0x0 = t418;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t419;
    *(uint8_t*)0x0 = t419;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t420;
    *(uint8_t*)0x0 = t420;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t421;
    *(uint8_t*)0x0 = t421;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t422;
    *(uint8_t*)0x0 = t422;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t423;
    *(uint8_t*)0x0 = t423;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t424;
    *(uint8_t*)0x0 = t424;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t425;
    *(uint8_t*)0x0 = t425;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t426;
    *(uint8_t*)0x0 = t426;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t427;
    *(uint8_t*)0x0 = t427;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t428;
    *(uint8_t*)0x0 = t428;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t429;
    *(uint8_t*)0x0 = t429;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t430;
    *(uint8_t*)0x0 = t430;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t431;
    *(uint8_t*)0x0 = t431;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t432;
    *(uint8_t*)0x0 = t432;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t433;
    *(uint8_t*)0x0 = t433;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t434;
    *(uint8_t*)0x0 = t434;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t435;
    *(uint8_t*)0x0 = t435;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t436;
    *(uint8_t*)0x0 = t436;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t437;
    *(uint8_t*)0x0 = t437;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t438;
    *(uint8_t*)0x0 = t438;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t439;
    *(uint8_t*)0x0 = t439;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t440;
    *(uint8_t*)0x0 = t440;

    // 0x17d7a31d5cd24664: add byte ptr [rax], al
    *(uint8_t*)0x0 = t441;
    *(uint8_t*)0x0 = t441;

    // 0x17d7a31d5cd24666: add byte ptr [rax], al
    *(uint8_t*)0x0 = t442;
    *(uint8_t*)0x0 = t442;
```
