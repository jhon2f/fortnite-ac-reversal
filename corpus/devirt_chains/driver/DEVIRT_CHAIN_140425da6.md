# Devirtualized pseudocode — chain driver_140425da6

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140425da6` |
| seed | `0x92adb48c9e05478b` |
| insns_emulated | `3833` |
| expected_insns | `1136` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xacb141101a6bcdec` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1105 |
| raw mem_writes | 6590 |
| stmts after lifting | 2635 |
| constant-only writes before fold | 1474 |
| constant-only writes after fold  | 1474 |
| byte-stores coalesced | 149 |
| stmts killed by DCE | 791 |
| CSE duplicate RHS avoided | 67 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.48 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0xb8bf5c6d055c350d
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001fef88
   rip = 0xacb141101a6bcdee
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v2403), 0x1)
    t2 = (v3228 * v2805)
    t3 = (v3281 * v3159)
    t4 = (v4828 ^ v4824)
    t5 = (v4830 * v4824)
    t6 = (v4841 >> 0x3c)
    t7 = (v4850 >> 0x20)
    t8 = (v4852 >> (zext<64>(extract<7:0>(v4843)) & 0x3f))
    t9 = (v4859 ^ v4837)
   t10 = (v4884 * v4824)
   t11 = (v4897 ^ v4895)
   t12 = (v4899 * v4895)
   t13 = (v4910 >> 0x3c)
   t14 = (v4919 >> 0x20)
   t15 = (v4921 >> (zext<64>(extract<7:0>(v4912)) & 0x3f))
   t16 = (v4928 ^ v4906)
   t17 = (v4935 * v4895)
   t18 = (v4942 ^ v4891)
   t19 = (v4953 ^ v4946)
   t20 = (v4964 ^ v4962)
   t21 = (v4966 * v4962)
   t22 = (v4977 >> 0x3c)
   t23 = (v4986 >> 0x20)
   t24 = (v4988 >> (zext<64>(extract<7:0>(v4979)) & 0x3f))
   t25 = (v4995 ^ v4973)
   t26 = (v5002 * v4962)
   t27 = (v5009 ^ v4891)
   t28 = (v5022 ^ v5020)
   t29 = (v5026 * v5020)
   t30 = (v5037 >> 0x3c)
   t31 = (v5046 >> 0x20)
   t32 = (v5048 >> (zext<64>(extract<7:0>(v5039)) & 0x3f))
   t33 = (v5062 ^ v5013)
   t34 = (v5064 | v4955)
   t35 = (v5055 ^ v5033)
   t36 = (v5078 * v5020)
   t37 = (v5085 ^ v4891)
   t38 = (v5096 ^ v5089)
   t39 = (v5098 | v5071)
   t40 = concat(0x0, ((v5166 == 1) ? 0x1 : 0x0))
   t41 = (v5172 ^ v5170)
   t42 = (v5174 * v5170)
   t43 = (v5185 >> 0x3c)
   t44 = (v5194 >> 0x20)
   t45 = (v5196 >> (zext<64>(extract<7:0>(v5187)) & 0x3f))
   t46 = zext<?>(v5210)
   t47 = (v5203 ^ v5181)
   t48 = (v5229 * v5170)
   t49 = (v5236 ^ v4891)
   t50 = (v5240 - v5247)
   t51 = (v5263 + v5255)
   t52 = (v5265 * v5211)
   t53 = (v5273 + v5247)
   t54 = (v5578 - v5285)
   t55 = (v5698 - v5285)
   t56 = (v5743 + v5724)
   t57 = (v5908 - v5900)
   t58 = (v6213 - v5285)
   t59 = (v6247 + v6239)
   t60 = (v5900 + v2792)
   t61 = (v6273 + v6265)
   t62 = (v6345 - v6338)
   t63 = (v6369 | v5122)
   t64 = (v6378 - v6361)
   t65 = (v6380 * v6371)
   t66 = (v6424 - v6394)
   t67 = (v6464 - v6394)
   t68 = (v6480 - v6361)
   t69 = (v6482 - v6394)
   t70 = (v6394 + v6361)
   t71 = (v6590 - v6588)
   t72 = (v6608 - v6606)
   t73 = (v6610 * v6392)
   t74 = (v6592 - v6633)
   t75 = (v6649 - v6606)
   t76 = (v6651 - v6629)
   t77 = (v6629 + v6606)
   t78 = (v6861 * v6851)
   t79 = -(v6868)
   t80 = (v6851 - v6868)
   t81 = zext<?>(v6953)
   t82 = zext<?>(v6961)
   t83 = zext<?>(v6968)
   t84 = zext<?>(v6988)
   t85 = zext<?>(v6996)
   t86 = (v7004 >> 0x1e)
   t87 = zext<?>(v7033)
   t88 = zext<?>(v7036)
   t89 = concat(0x0, (((~(v7053) & ~(v7057)) == 1) ? 0x1 : 0x0))
   t90 = concat(0x0, (((~(v7070) & ~(v7074)) == 1) ? 0x1 : 0x0))
   t91 = zext<?>(v7078)
   t92 = zext<?>(v7089)
   t93 = zext<?>(v7098)
   t94 = (v7099 << 0x1e)
   t95 = (v6997 | v7109)
   t96 = zext<?>(v7123)
   t97 = zext<?>(v7131)
   t98 = (v7139 >> 0x3c)
   t99 = concat(0x0, (0x7 | extract<7:0>(v7141)))
  t100 = concat(0x1f4398, (((~(v7168) & ~(v7172)) == 1) ? 0x1 : 0x0))
  t101 = zext<?>(v7176)
  t102 = concat(extract<63:8>(v7177), ((v7190 == 1) ? 0x1 : 0x0))
  t103 = concat(0x0, ((((~(v7053) & ~(v7057)) == 1) ? 0x1 : 0x0) & ((v7190 == 1) ? 0x1 : 0x0)))
  t104 = concat(0x0, (((((~(v7053) & ~(v7057)) == 1) ? 0x1 : 0x0) & ((v7190 == 1) ? 0x1 : 0x0)) | (((~(v7168) & ~(v7172)) == 1) ? 0x1 : 0x0)))
  t105 = concat(extract<63:8>(v7177), (((~(v7210) & ~(v7214)) == 1) ? 0x1 : 0x0))
  t106 = zext<?>(v7218)
  t107 = zext<?>(v7227)
  t108 = concat(extract<63:8>(v7124), ((v7241 == 1) ? 0x1 : 0x0))
  t109 = concat(0x0, (0x7 + extract<7:0>(v7141)))
  t110 = concat(0x0, ((0x7 + extract<7:0>(v7141)) + (((((~(v7053) & ~(v7057)) == 1) ? 0x1 : 0x0) & ((v7190 == 1) ? 0x1 : 0x0)) | (((~(v7168) & ~(v7172)) == 1) ? 0x1 : 0x0))))
  t111 = concat(0x0, ((((~(v7070) & ~(v7074)) == 1) ? 0x1 : 0x0) & ((v7241 == 1) ? 0x1 : 0x0)))
  t112 = concat(0x0, (((((~(v7070) & ~(v7074)) == 1) ? 0x1 : 0x0) & ((v7241 == 1) ? 0x1 : 0x0)) | (((~(v7210) & ~(v7214)) == 1) ? 0x1 : 0x0)))
  t113 = concat(0x0, ((((((~(v7070) & ~(v7074)) == 1) ? 0x1 : 0x0) & ((v7241 == 1) ? 0x1 : 0x0)) | (((~(v7210) & ~(v7214)) == 1) ? 0x1 : 0x0)) + (0x7 | extract<7:0>(v7141))))
  t114 = concat(0x0, (((0x7 + extract<7:0>(v7141)) + (((((~(v7053) & ~(v7057)) == 1) ? 0x1 : 0x0) & ((v7190 == 1) ? 0x1 : 0x0)) | (((~(v7168) & ~(v7172)) == 1) ? 0x1 : 0x0))) - ((((((~(v7070) & ~(v7074)) == 1) ? 0x1 : 0x0) & ((v7241 == 1) ? 0x1 : 0x0)) | (((~(v7210) & ~(v7214)) == 1) ? 0x1 : 0x0)) + (0x7 | extract<7:0>(v7141)))))
  t115 = (v7291 & v7116)
  t116 = zext<?>(v7301)
  t117 = (v7302 << 0x3c)
  t118 = (v7293 | v7304)
  t119 = (v7318 | v6588)
  t120 = (v6413 + v6588)
  t121 = (v7329 - v7320)
  t122 = (v7339 - v7311)
  t123 = (v7372 - v7364)
  t124 = (v7374 * v6392)
  t125 = (v7388 & v7386)
  t126 = (v7397 & v7386)
  t127 = (v7415 >> 0x22)
  t128 = zext<?>(v7426)
  t129 = zext<?>(v7442)
  t130 = (v7386 & v7331)
  t131 = zext<?>(v7466)
  t132 = (v7467 << 0x22)
  t133 = (v7475 | v7451)
  t134 = (v7489 - v7364)
  t135 = (v7491 - v7382)
  t136 = (v7364 + v7382)
  t137 = (v7327 & v7521)
  t138 = (v7539 >> 0x27)
  t139 = zext<?>(v7557)
  t140 = zext<?>(v7573)
  t141 = (v7331 & v7521)
  t142 = zext<?>(v7597)
  t143 = (v7582 - v7364)
  t144 = (v7598 << 0x27)
  t145 = (v7606 + v7614)
  t146 = (v7621 - v7382)
  t147 = (v7645 - v7637)
  t148 = (v6588 - v7482)
  t149 = (v7765 + v7482)
  t150 = (v8066 * v8075)
  t151 = (v8089 - v8083)
  t152 = (v8075 - v8083)
  t153 = (v8164 - v2864)
  t154 = (v8166 - v3390)
  t155 = (v8182 + v8174)
  t156 = concat(extract<63:8>(v8174), 0xa2)
  t157 = concat(extract<63:8>(v8174), 0xa3)
  t158 = (v8219 + v3418)
  t159 = (v8362 - v8364)
  t160 = (v8388 * v8042)
  t161 = -(v8402)
  t162 = (v8422 - v8396)
  t163 = (v8424 - v8398)
  t164 = (v8398 + v8396)
  t165 = (v8588 * v5211)
  t166 = (v8578 - v8596)
  t167 = (v8608 + v8600)
  t168 = (v8630 + v8622)
  t169 = (v8652 + v8644)
  t170 = (v8674 + v8666)
  t171 = (v8696 + v8596)
  t172 = (v8744 + v8736)
  t173 = (v8746 + v7906)
  t174 = (v8818 << 0x2)
  t175 = (v8974 | v8788)
  t176 = (v8990 * v8988)
  t177 = (v8996 >> 0x20)
  t178 = (v9005 >> 0x3c)
  t179 = (v8998 >> (zext<64>(extract<7:0>(v9007)) & 0x3f))
  t180 = (v9014 ^ v8992)
  t181 = (v9021 * v8988)
  t182 = (v9028 ^ v8981)
  t183 = zext<?>(v9040)
  t184 = zext<?>(v9043)
  t185 = zext<?>(v9050)
  t186 = zext<?>(v9059)
  t187 = zext<?>(v9071)
  t188 = zext<?>(v9078)
  t189 = zext<?>(v9087)
  t190 = zext<?>(v9131)
  t191 = (v9147 * v9032)
  t192 = (v8981 ^ v9153)
  t193 = (v9155 ^ v9149)
  t194 = (v9169 * v9032)
  t195 = (v9175 - v9171)
  t196 = extract<63:56>(v2048)
  t197 = extract<55:48>(v2048)
  t198 = extract<47:40>(v2048)
  t199 = extract<39:32>(v2048)
  t200 = extract<31:24>(v2048)
  t201 = extract<23:16>(v2048)
  t202 = extract<15:8>(v2048)
  t203 = extract<63:56>(v2050)
  t204 = extract<55:48>(v2050)
  t205 = extract<47:40>(v2050)
  t206 = extract<39:32>(v2050)
  t207 = extract<31:24>(v2050)
  t208 = extract<23:16>(v2050)
  t209 = extract<15:8>(v2050)
  t210 = extract<63:56>(v2054)
  t211 = extract<55:48>(v2054)
  t212 = extract<47:40>(v2054)
  t213 = extract<39:32>(v2054)
  t214 = extract<31:24>(v2054)
  t215 = extract<23:16>(v2054)
  t216 = extract<15:8>(v2054)
  t217 = extract<63:56>(v2058)
  t218 = extract<55:48>(v2058)
  t219 = extract<47:40>(v2058)
  t220 = extract<39:32>(v2058)
  t221 = extract<31:24>(v2058)
  t222 = extract<23:16>(v2058)
  t223 = extract<15:8>(v2058)
  t224 = extract<63:56>(v2056)
  t225 = extract<55:48>(v2056)
  t226 = extract<47:40>(v2056)
  t227 = extract<39:32>(v2056)
  t228 = extract<31:24>(v2056)
  t229 = extract<23:16>(v2056)
  t230 = extract<15:8>(v2056)
  t231 = extract<63:56>(v2051)
  t232 = extract<55:48>(v2051)
  t233 = extract<47:40>(v2051)
  t234 = extract<39:32>(v2051)
  t235 = extract<31:24>(v2051)
  t236 = extract<23:16>(v2051)
  t237 = extract<15:8>(v2051)
  t238 = extract<63:56>(v2053)
  t239 = extract<55:48>(v2053)
  t240 = extract<47:40>(v2053)
  t241 = extract<39:32>(v2053)
  t242 = extract<31:24>(v2053)
  t243 = extract<23:16>(v2053)
  t244 = extract<15:8>(v2053)
  t245 = extract<63:56>(v2055)
  t246 = extract<55:48>(v2055)
  t247 = extract<47:40>(v2055)
  t248 = extract<39:32>(v2055)
  t249 = extract<31:24>(v2055)
  t250 = extract<23:16>(v2055)
  t251 = extract<15:8>(v2055)
  t252 = extract<63:56>(v2057)
  t253 = extract<55:48>(v2057)
  t254 = extract<47:40>(v2057)
  t255 = extract<39:32>(v2057)
  t256 = extract<31:24>(v2057)
  t257 = extract<23:16>(v2057)
  t258 = extract<15:8>(v2057)
  t259 = extract<63:56>(v2403)
  t260 = extract<55:48>(v2403)
  t261 = extract<47:40>(v2403)
  t262 = extract<39:32>(v2403)
  t263 = extract<31:24>(v2403)
  t264 = extract<23:16>(v2403)
  t265 = extract<15:8>(v2403)
  t266 = extract<63:56>(v2059)
  t267 = extract<55:48>(v2059)
  t268 = extract<47:40>(v2059)
  t269 = extract<39:32>(v2059)
  t270 = extract<31:24>(v2059)
  t271 = extract<23:16>(v2059)
  t272 = extract<15:8>(v2059)
  t273 = extract<63:56>(v2049)
  t274 = extract<55:48>(v2049)
  t275 = extract<47:40>(v2049)
  t276 = extract<39:32>(v2049)
  t277 = extract<31:24>(v2049)
  t278 = extract<23:16>(v2049)
  t279 = extract<15:8>(v2049)
  t280 = extract<63:56>(v2805)
  t281 = extract<55:48>(v2805)
  t282 = extract<47:40>(v2805)
  t283 = extract<39:32>(v2805)
  t284 = extract<31:24>(v2805)
  t285 = extract<23:16>(v2805)
  t286 = extract<15:8>(v2805)
  t287 = extract<63:56>(v2974)
  t288 = extract<55:48>(v2974)
  t289 = extract<47:40>(v2974)
  t290 = extract<39:32>(v2974)
  t291 = extract<31:24>(v2974)
  t292 = extract<23:16>(v2974)
  t293 = extract<15:8>(v2974)
  t294 = extract<63:56>(v3016)
  t295 = extract<55:48>(v3016)
  t296 = extract<47:40>(v3016)
  t297 = extract<39:32>(v3016)
  t298 = extract<31:24>(v3016)
  t299 = extract<23:16>(v3016)
  t300 = extract<15:8>(v3016)
  t301 = extract<63:56>(v3042)
  t302 = extract<55:48>(v3042)
  t303 = extract<47:40>(v3042)
  t304 = extract<39:32>(v3042)
  t305 = extract<31:24>(v3042)
  t306 = extract<23:16>(v3042)
  t307 = extract<15:8>(v3042)
  t308 = extract<63:56>(v3068)
  t309 = extract<55:48>(v3068)
  t310 = extract<47:40>(v3068)
  t311 = extract<39:32>(v3068)
  t312 = extract<31:24>(v3068)
  t313 = extract<23:16>(v3068)
  t314 = extract<15:8>(v3068)
  t315 = extract<63:56>(v3081)
  t316 = extract<55:48>(v3081)
  t317 = extract<47:40>(v3081)
  t318 = extract<39:32>(v3081)
  t319 = extract<31:24>(v3081)
  t320 = extract<23:16>(v3081)
  t321 = extract<15:8>(v3081)
  t322 = extract<63:56>(v3094)
  t323 = extract<55:48>(v3094)
  t324 = extract<47:40>(v3094)
  t325 = extract<39:32>(v3094)
  t326 = extract<31:24>(v3094)
  t327 = extract<23:16>(v3094)
  t328 = extract<15:8>(v3094)
  t329 = extract<63:56>(v3107)
  t330 = extract<55:48>(v3107)
  t331 = extract<47:40>(v3107)
  t332 = extract<39:32>(v3107)
  t333 = extract<31:24>(v3107)
  t334 = extract<23:16>(v3107)
  t335 = extract<15:8>(v3107)
  t336 = extract<63:56>(v3120)
  t337 = extract<55:48>(v3120)
  t338 = extract<47:40>(v3120)
  t339 = extract<39:32>(v3120)
  t340 = extract<31:24>(v3120)
  t341 = extract<23:16>(v3120)
  t342 = extract<15:8>(v3120)
  t343 = extract<63:56>(v3159)
  t344 = extract<55:48>(v3159)
  t345 = extract<47:40>(v3159)
  t346 = extract<39:32>(v3159)
  t347 = extract<31:24>(v3159)
  t348 = extract<23:16>(v3159)
  t349 = extract<15:8>(v3159)
  t350 = extract<63:56>(v3230)
  t351 = extract<55:48>(v3230)
  t352 = extract<47:40>(v3230)
  t353 = extract<39:32>(v3230)
  t354 = extract<31:24>(v3230)
  t355 = extract<23:16>(v3230)
  t356 = extract<15:8>(v3230)
  t357 = extract<15:0>(v3230)
  t358 = extract<63:56>(v3283)
  t359 = extract<55:48>(v3283)
  t360 = extract<47:40>(v3283)
  t361 = extract<39:32>(v3283)
  t362 = extract<31:24>(v3283)
  t363 = extract<23:16>(v3283)
  t364 = extract<15:8>(v3283)
  t365 = extract<15:0>(v3283)
  t366 = (extract<31:0>(v5168) & 0x1)
  t367 = extract<63:56>(v5211)
  t368 = extract<55:48>(v5211)
  t369 = extract<47:40>(v5211)
  t370 = extract<39:32>(v5211)
  t371 = extract<31:24>(v5210)
  t372 = extract<23:16>(v5210)
  t373 = extract<15:8>(v5210)
  t374 = extract<63:56>(v5285)
  t375 = extract<55:48>(v5285)
  t376 = extract<47:40>(v5285)
  t377 = extract<39:32>(v5285)
  t378 = extract<31:24>(v5285)
  t379 = extract<23:16>(v5285)
  t380 = extract<15:8>(v5285)
  t381 = extract<63:56>(v6298)
  t382 = extract<55:48>(v6298)
  t383 = extract<47:40>(v6298)
  t384 = extract<39:32>(v6298)
  t385 = extract<31:24>(v6298)
  t386 = extract<23:16>(v6298)
  t387 = extract<15:8>(v6298)
  t388 = extract<63:56>(v6569)
  t389 = extract<55:48>(v6569)
  t390 = extract<47:40>(v6569)
  t391 = extract<39:32>(v6569)
  t392 = extract<31:24>(v6569)
  t393 = extract<23:16>(v6569)
  t394 = extract<15:8>(v6569)
  t395 = extract<63:56>(v6392)
  t396 = extract<55:48>(v6392)
  t397 = extract<47:40>(v6392)
  t398 = extract<39:32>(v6392)
  t399 = extract<31:24>(v6392)
  t400 = extract<23:16>(v6392)
  t401 = extract<15:8>(v6392)
  t402 = extract<63:56>(v6743)
  t403 = extract<55:48>(v6743)
  t404 = extract<47:40>(v6743)
  t405 = extract<39:32>(v6743)
  t406 = extract<31:24>(v6743)
  t407 = extract<23:16>(v6743)
  t408 = extract<15:8>(v6743)
  t409 = extract<63:56>(v6930)
  t410 = extract<55:48>(v6930)
  t411 = extract<47:40>(v6930)
  t412 = extract<39:32>(v6930)
  t413 = extract<31:24>(v6930)
  t414 = extract<23:16>(v6930)
  t415 = extract<15:8>(v6930)
  t416 = (0x356cf1a6 | extract<31:0>(v6951))
  t417 = extract<31:0>((v6413 + v6951))
  t418 = (v6961 - v6953)
  t419 = (v6961 & 0x3fffffff)
  t420 = (v6968 & 0x3fffffff)
  t421 = extract<31:0>((v7008 + v7017))
  t422 = (0xdf439874 | extract<31:0>(v7008))
  t423 = (0x356cf1a6 - v6988)
  t424 = (v6996 - v6988)
  t425 = (v7033 + extract<31:0>(v7059))
  t426 = (v7078 - v7036)
  t427 = (v7089 - extract<31:0>(v7076))
  t428 = (v7078 & 0x3fffffff)
  t429 = (v7098 & 0x3fffffff)
  t430 = (0x1f439874 - v7123)
  t431 = (extract<31:0>(v7008) + extract<31:0>(v7059))
  t432 = (v7176 & 0x3fffffff)
  t433 = (v7131 - v7123)
  t434 = (v7036 + extract<31:0>(v7076))
  t435 = -(v7218)
  t436 = (v7227 & 0x3fffffff)
  t437 = (((0x7 + extract<7:0>(v7141)) + (((((~(v7053) & ~(v7057)) == 1) ? 0x1 : 0x0) & ((v7190 == 1) ? 0x1 : 0x0)) | (((~(v7168) & ~(v7172)) == 1) ? 0x1 : 0x0))) - ((((((~(v7070) & ~(v7074)) == 1) ? 0x1 : 0x0) & ((v7241 == 1) ? 0x1 : 0x0)) | (((~(v7210) & ~(v7214)) == 1) ? 0x1 : 0x0)) + (0x7 | extract<7:0>(v7141))))
  t438 = zext<?>(v7300)
  t439 = extract<63:56>(v7341)
  t440 = extract<55:48>(v7341)
  t441 = extract<47:40>(v7341)
  t442 = extract<39:32>(v7341)
  t443 = extract<31:24>(v7341)
  t444 = extract<23:16>(v7341)
  t445 = extract<15:8>(v7341)
  t446 = (0x1df43987 | extract<31:0>(v7417))
  t447 = (v7399 - v7390)
  t448 = ((0x1df43987 + extract<31:0>(v7417)) + zext<?>(v7436))
  t449 = (v7399 - v7451)
  t450 = (v7442 - (v7426 + zext<?>(v7460)))
  t451 = (0xefa1cc | extract<31:0>(v7541))
  t452 = (v7532 - v7525)
  t453 = ((0xefa1cc + extract<31:0>(v7541)) + zext<?>(v7567))
  t454 = (v7532 - v7582)
  t455 = (v7573 - (v7557 + zext<?>(v7591)))
  t456 = extract<63:56>(v7906)
  t457 = extract<55:48>(v7906)
  t458 = extract<47:40>(v7906)
  t459 = extract<39:32>(v7906)
  t460 = extract<31:24>(v7906)
  t461 = extract<23:16>(v7906)
  t462 = extract<15:8>(v7906)
  t463 = extract<63:56>(v7919)
  t464 = extract<55:48>(v7919)
  t465 = extract<47:40>(v7919)
  t466 = extract<39:32>(v7919)
  t467 = extract<31:24>(v7919)
  t468 = extract<23:16>(v7919)
  t469 = extract<15:8>(v7919)
  t470 = extract<63:56>(v7932)
  t471 = extract<55:48>(v7932)
  t472 = extract<47:40>(v7932)
  t473 = extract<39:32>(v7932)
  t474 = extract<31:24>(v7932)
  t475 = extract<23:16>(v7932)
  t476 = extract<15:8>(v7932)
  t477 = extract<63:56>(v7958)
  t478 = extract<55:48>(v7958)
  t479 = extract<47:40>(v7958)
  t480 = extract<39:32>(v7958)
  t481 = extract<31:24>(v7958)
  t482 = extract<23:16>(v7958)
  t483 = extract<15:8>(v7958)
  t484 = extract<63:56>(v7699)
  t485 = extract<55:48>(v7699)
  t486 = extract<47:40>(v7699)
  t487 = extract<39:32>(v7699)
  t488 = extract<31:24>(v7699)
  t489 = extract<23:16>(v7699)
  t490 = extract<15:8>(v7699)
  t491 = extract<63:56>(v7777)
  t492 = extract<55:48>(v7777)
  t493 = extract<47:40>(v7777)
  t494 = extract<39:32>(v7777)
  t495 = extract<31:24>(v7777)
  t496 = extract<23:16>(v7777)
  t497 = extract<15:8>(v7777)
  t498 = extract<63:56>(v8145)
  t499 = extract<55:48>(v8145)
  t500 = extract<47:40>(v8145)
  t501 = extract<39:32>(v8145)
  t502 = extract<31:24>(v8145)
  t503 = extract<23:16>(v8145)
  t504 = extract<15:8>(v8145)
  t505 = extract<63:56>(v8223)
  t506 = extract<55:48>(v8223)
  t507 = extract<47:40>(v8223)
  t508 = extract<39:32>(v8223)
  t509 = extract<31:24>(v8223)
  t510 = extract<23:16>(v8223)
  t511 = extract<15:8>(v8223)
  t512 = extract<63:56>(v8468)
  t513 = extract<55:48>(v8468)
  t514 = extract<47:40>(v8468)
  t515 = extract<39:32>(v8468)
  t516 = extract<31:24>(v8468)
  t517 = extract<23:16>(v8468)
  t518 = extract<15:8>(v8468)
  t519 = extract<63:56>(v8824)
  t520 = extract<55:48>(v8824)
  t521 = extract<47:40>(v8824)
  t522 = extract<39:32>(v8824)
  t523 = extract<31:24>(v8824)
  t524 = extract<23:16>(v8824)
  t525 = extract<15:8>(v8824)
  t526 = extract<63:56>(v8800)
  t527 = extract<55:48>(v8800)
  t528 = extract<47:40>(v8800)
  t529 = extract<39:32>(v8800)
  t530 = extract<31:24>(v8800)
  t531 = extract<23:16>(v8800)
  t532 = extract<15:8>(v8800)
  t533 = extract<63:56>(v8822)
  t534 = extract<55:48>(v8822)
  t535 = extract<47:40>(v8822)
  t536 = extract<39:32>(v8822)
  t537 = extract<31:24>(v8822)
  t538 = extract<23:16>(v8822)
  t539 = extract<15:8>(v8822)
  t540 = extract<63:56>(v8808)
  t541 = extract<55:48>(v8808)
  t542 = extract<47:40>(v8808)
  t543 = extract<39:32>(v8808)
  t544 = extract<31:24>(v8808)
  t545 = extract<23:16>(v8808)
  t546 = extract<15:8>(v8808)
  t547 = extract<63:56>(v8840)
  t548 = extract<55:48>(v8840)
  t549 = extract<47:40>(v8840)
  t550 = extract<39:32>(v8840)
  t551 = extract<31:24>(v8840)
  t552 = extract<23:16>(v8840)
  t553 = extract<15:8>(v8840)
  t554 = extract<63:56>(v8830)
  t555 = extract<55:48>(v8830)
  t556 = extract<47:40>(v8830)
  t557 = extract<39:32>(v8830)
  t558 = extract<31:24>(v8830)
  t559 = extract<23:16>(v8830)
  t560 = extract<15:8>(v8830)
  t561 = extract<63:56>(v8838)
  t562 = extract<55:48>(v8838)
  t563 = extract<47:40>(v8838)
  t564 = extract<39:32>(v8838)
  t565 = extract<31:24>(v8838)
  t566 = extract<23:16>(v8838)
  t567 = extract<15:8>(v8838)
  t568 = concat(v1151, v1149)
  t569 = zext<?>(v9039)
  t570 = (extract<31:0>(v9032) * 0x3f7e)
  t571 = (v9043 ^ v9040)
  t572 = extract<15:0>(v9050)
  t573 = zext<?>(v9058)
  t574 = (v9059 - 0x9f12)
  t575 = (extract<31:0>(v9032) * 0xffffeb8d)
  t576 = (v9071 ^ v9040)
  t577 = extract<15:0>(v9078)
  t578 = zext<?>(v9086)
  t579 = (v9087 - 0xe37d)
  t580 = extract<15:0>(v9071)
  t581 = zext<?>(v9130)
  t582 = (v9131 - 0xe37d)
  t583 = extract<7:0>(v9171)
  t584 = (0x2 * extract<7:0>(v9171))
  t585 = (0x3 * extract<7:0>(v9171))
  t586 = (0x4 * extract<7:0>(v9171))
  t587 = (0x5 * extract<7:0>(v9171))
  t588 = (0x6 * extract<7:0>(v9171))
  t589 = (0x7 * extract<7:0>(v9171))
  t590 = (0x8 * extract<7:0>(v9171))
  t591 = (0x9 * extract<7:0>(v9171))
  t592 = (0xa * extract<7:0>(v9171))
  t593 = (0xb * extract<7:0>(v9171))
  t594 = (0xc * extract<7:0>(v9171))
  t595 = (0xd * extract<7:0>(v9171))
  t596 = (0xe * extract<7:0>(v9171))
  t597 = (0xf * extract<7:0>(v9171))
  t598 = (0x10 * extract<7:0>(v9171))
  t599 = (0x11 * extract<7:0>(v9171))
  t600 = (0x12 * extract<7:0>(v9171))
  t601 = (0x13 * extract<7:0>(v9171))
  t602 = (0x14 * extract<7:0>(v9171))
  t603 = (0x15 * extract<7:0>(v9171))
  t604 = (0x16 * extract<7:0>(v9171))
  t605 = (0x17 * extract<7:0>(v9171))
  t606 = (0x18 * extract<7:0>(v9171))
  t607 = (0x19 * extract<7:0>(v9171))
  t608 = (0x1a * extract<7:0>(v9171))
  t609 = (0x1b * extract<7:0>(v9171))
  t610 = (0x1c * extract<7:0>(v9171))
  t611 = (0x1d * extract<7:0>(v9171))
  t612 = (0x1e * extract<7:0>(v9171))
  t613 = (0x1f * extract<7:0>(v9171))
  t614 = (0x20 * extract<7:0>(v9171))
  t615 = (0x21 * extract<7:0>(v9171))
  t616 = (0x22 * extract<7:0>(v9171))
  t617 = (0x23 * extract<7:0>(v9171))
  t618 = (0x24 * extract<7:0>(v9171))
  t619 = (0x25 * extract<7:0>(v9171))
  t620 = (0x26 * extract<7:0>(v9171))
  t621 = (0x27 * extract<7:0>(v9171))
  t622 = (0x28 * extract<7:0>(v9171))
  t623 = (0x29 * extract<7:0>(v9171))
  t624 = (0x2a * extract<7:0>(v9171))
  t625 = (0x2b * extract<7:0>(v9171))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14296a87e: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x142afb12d: mov rbp, rsp
    rbp = v2770;

    // 0x142afb137: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x142afb142: mov r13, qword ptr [r12 + 8]
    r13 = v2048;

    // 0x142afb14b: mov rdx, qword ptr [r12 + 0x198]
    rdx = v2731;

    // 0x142afb17a: mov r14, qword ptr [r12 + 0xa8]
    r14 = v2315;

    // 0x142afb1a3: setb bl
    rbx = t1;

    // 0x142afb1bb: mov r10, rcx
    r10 = v2918;

    // 0x142afb1d2: mov rsi, rcx
    rsi = v2931;

    // 0x142afb1e8: or bl, r10b
    rbx = t1;

    // 0x142afb1ee: imul rsi, r8
    rsi = v2953;

    // 0x142afb1f2: mov rdi, qword ptr [r12 + 0x30]
    rdi = v2050;

    // 0x142afb20a: mov rsi, qword ptr [r12 + 0x50]
    rsi = v2054;

    // 0x142afb213: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2390;

    // 0x142afb222: mov rsi, qword ptr [r12 + 0xe8]
    rsi = v2051;

    // 0x142afb22e: mov rdi, qword ptr [r12 + 0xf0]
    rdi = v2406;

    // 0x142afb23d: mov rsi, qword ptr [r12 + 0xf8]
    rsi = v2053;

    // 0x142afb24c: mov rsi, qword ptr [r12 + 0x100]
    rsi = v2055;

    // 0x142afb25b: mov rsi, qword ptr [r12 + 0x120]
    rsi = v2057;

    // 0x142afb26a: mov r9, qword ptr [r12 + 0x150]
    r9 = v2403;

    // 0x142afb276: mov rsi, qword ptr [r12 + 0x158]
    rsi = v2059;

    // 0x142afb2a3: mov r11, qword ptr [r12 + 0x170]
    r11 = v2049;

    // 0x142afb2d4: mov rsi, r14
    rsi = v2864;

    // 0x142afb2f8: imul rax, r13
    rax = t2;

    // 0x142afb330: imul rax, r11
    rax = t3;

    // 0x142afb3ca: mov r13, rbx
    r13 = v3380;

    // 0x142afb3ff: mov rax, r8
    rax = v3503;

    // 0x142afb4b6: mov rbx, r10
    rbx = v2920;

    // 0x142afb50e: mov r10, qword ptr [rbp - 0xd8]
    r10 = v3029;

    // 0x142afb518: mov r8, rcx
    r8 = v3835;

    // 0x142afb52b: imul rax, r15
    rax = v3855;

    // 0x142afb54f: mov r11, qword ptr [rbp - 0x10]
    r11 = v2851;

    // 0x142afb567: sub rsi, r8
    rsi = v3917;

    // 0x142afb57a: add rax, r8
    rax = v3943;

    // 0x142afb581: add rax, r9
    rax = v3951;

    // 0x142afb5b6: imul rax, r15
    rax = v4005;

    // 0x142afb5ee: sub rcx, rsi
    rcx = v4065;

    // 0x142afb601: add rax, rsi
    rax = v4091;

    // 0x142afb608: add rax, r8
    rax = v4099;

    // 0x142afb643: imul rdi, r15
    rdi = v4151;

    // 0x142afb67b: sub rax, rcx
    rax = v4211;

    // 0x142afb68e: add rdi, rcx
    rdi = v4237;

    // 0x142afb69c: add rdi, rsi
    rdi = v4245;

    // 0x142afb6d0: imul rax, r15
    rax = v4315;

    // 0x142afb705: mov r13, rdx
    r13 = v2818;

    // 0x142afb70b: sub rcx, rsi
    rcx = v4377;

    // 0x142afb71e: add rax, rsi
    rax = v4403;

    // 0x142afb732: add rcx, r8
    rcx = v4421;

    // 0x142afb746: mov rax, r9
    rax = v4121;

    // 0x142afb749: mov r8, r9
    r8 = v4121;

    // 0x142afb753: mov rcx, r8
    rcx = v4465;

    // 0x142afb75a: mov rbx, r8
    rbx = v4465;

    // 0x142afb76e: mov r10, rax
    r10 = v4454;

    // 0x142afb771: mov rdi, rax
    rdi = v4454;

    // 0x142afb77b: mov rcx, r10
    rcx = v4507;

    // 0x142afb782: mov rax, r10
    rax = v4507;

    // 0x142afb7a4: mov r9, rdi
    r9 = v4498;

    // 0x142afb7ae: mov rcx, r9
    rcx = v4569;

    // 0x142afb7b5: mov rsi, r9
    rsi = v4569;

    // 0x142afb7d3: mov r9, rdi
    r9 = v4498;

    // 0x142afb7e4: mov rcx, r9
    rcx = v4638;

    // 0x142afb7eb: mov r10, r9
    r10 = v4638;

    // 0x142afb842: mov r9, rdi
    r9 = v4498;

    // 0x142afb84c: mov rcx, r9
    rcx = v4758;

    // 0x142afb853: mov r10, r9
    r10 = v4758;

    // 0x142afb885: mov rdi, qword ptr [rbp - 0x20]
    rdi = v3016;

    // 0x142afb889: mov r8, rdi
    r8 = v4826;

    // 0x142afb88c: xor r8, rax
    r8 = t4;

    // 0x142afb88f: imul r8, rax
    r8 = t5;

    // 0x142afb893: mov rcx, r8
    rcx = v4837;

    // 0x142afb896: shr rcx, 0x3c
    rcx = t6;

    // 0x142afb89a: mov r9, r8
    r9 = v4837;

    // 0x142afb89d: shr r9, 0x20
    r9 = t7;

    // 0x142afb8a1: shr r9, cl
    r9 = t8;

    // 0x142afb8ab: xor r9, r8
    r9 = t9;

    // 0x142afb8ae: imul r9, rax
    r9 = t10;

    // 0x142afb8bc: mov r8, rdi
    r8 = v4826;

    // 0x142afb8bf: xor r8, rax
    r8 = t11;

    // 0x142afb8c2: imul r8, rax
    r8 = t12;

    // 0x142afb8c6: mov rcx, r8
    rcx = v4906;

    // 0x142afb8c9: shr rcx, 0x3c
    rcx = t13;

    // 0x142afb8cd: mov r10, r8
    r10 = v4906;

    // 0x142afb8d0: shr r10, 0x20
    r10 = t14;

    // 0x142afb8d4: shr r10, cl
    r10 = t15;

    // 0x142afb8d7: xor r10, r8
    r10 = t16;

    // 0x142afb8da: imul r10, rax
    r10 = t17;

    // 0x142afb8de: xor r10, r9
    r10 = t18;

    // 0x142afb8eb: xor rax, r10
    rax = t19;

    // 0x142afb8f8: mov rbx, rdi
    rbx = v4826;

    // 0x142afb8fb: xor rbx, r10
    rbx = t20;

    // 0x142afb8fe: imul rbx, r10
    rbx = t21;

    // 0x142afb902: mov rcx, rbx
    rcx = v4973;

    // 0x142afb905: shr rcx, 0x3c
    rcx = t22;

    // 0x142afb909: mov r8, rbx
    r8 = v4973;

    // 0x142afb90c: shr r8, 0x20
    r8 = t23;

    // 0x142afb910: shr r8, cl
    r8 = t24;

    // 0x142afb913: xor r8, rbx
    r8 = t25;

    // 0x142afb916: imul r8, r10
    r8 = t26;

    // 0x142afb91a: xor r8, r9
    r8 = t27;

    // 0x142afb927: mov rbx, rdi
    rbx = v4826;

    // 0x142afb92a: mov rdx, rdi
    rdx = v4826;

    // 0x142afb92d: xor rbx, r10
    rbx = t28;

    // 0x142afb930: imul rbx, r10
    rbx = t29;

    // 0x142afb934: mov rcx, rbx
    rcx = v5033;

    // 0x142afb937: shr rcx, 0x3c
    rcx = t30;

    // 0x142afb93b: mov r14, rbx
    r14 = v5033;

    // 0x142afb93e: shr r14, 0x20
    r14 = t31;

    // 0x142afb942: shr r14, cl
    r14 = t32;

    // 0x142afb94f: xor rcx, r8
    rcx = t33;

    // 0x142afb952: or rcx, rax
    rcx = t34;

    // 0x142afb955: xor r14, rbx
    r14 = t35;

    // 0x142afb958: imul r14, r10
    r14 = t36;

    // 0x142afb95c: xor r14, r9
    r14 = t37;

    // 0x142afb969: xor r8, r14
    r8 = t38;

    // 0x142afb98b: sub rax, rsi
    rax = v5140;

    // 0x142afb98e: imul rax, rdi
    rax = v5142;

    // 0x142afb994: or r8, rcx
    r8 = t39;

    // 0x142afb997: sete dil
    rdi = t40;

    // 0x142afb9a5: mov r10, rdx
    r10 = v5024;

    // 0x142afb9a8: xor r10, r8
    r10 = t41;

    // 0x142afb9ab: imul r10, r8
    r10 = t42;

    // 0x142afb9af: mov rcx, r10
    rcx = v5181;

    // 0x142afb9b2: shr rcx, 0x3c
    rcx = t43;

    // 0x142afb9b6: mov rbx, r10
    rbx = v5181;

    // 0x142afb9b9: shr rbx, 0x20
    rbx = t44;

    // 0x142afb9bd: shr rbx, cl
    rbx = t45;

    // 0x142afb9c0: and edi, r15d
    rdi = t46;

    // 0x142afb9ca: xor rbx, r10
    rbx = t47;

    // 0x142afb9cd: imul rbx, r8
    rbx = t48;

    // 0x142afb9d1: xor rbx, r9
    rbx = t49;

    // 0x142afb9d4: add rax, rsi
    rax = v5150;

    // 0x142afb9d7: sub rbx, rax
    rbx = t50;

    // 0x142afb9e4: add rcx, rbx
    rcx = t51;

    // 0x142afb9e7: imul rcx, rdi
    rcx = t52;

    // 0x142afb9eb: add rcx, rax
    rcx = t53;

    // 0x142afb9ee: mov r10, rcx
    r10 = v5277;

    // 0x142afba0a: mov rsi, rcx
    rsi = v5289;

    // 0x142afba0d: mov rdi, rcx
    rdi = v5289;

    // 0x142afba17: mov rcx, rsi
    rcx = v5306;

    // 0x142afba1e: mov rdx, rsi
    rdx = v5306;

    // 0x142afba32: mov rbx, rdi
    rbx = v5297;

    // 0x142afba3c: mov rcx, rbx
    rcx = v5346;

    // 0x142afba43: mov r14, rbx
    r14 = v5346;

    // 0x142afba75: mov r8, rdi
    r8 = v5297;

    // 0x142afba7f: mov rcx, r8
    rcx = v5424;

    // 0x142afba86: mov rbx, r8
    rbx = v5424;

    // 0x142afba8d: shr rbx, cl
    rbx = v5439;

    // 0x142afbab1: mov rbx, rdi
    rbx = v5297;

    // 0x142afbab4: mov r9, rdi
    r9 = v5297;

    // 0x142afbac5: mov rcx, rbx
    rcx = v5504;

    // 0x142afbacc: mov r14, rbx
    r14 = v5504;

    // 0x142afbaf0: mov r8, qword ptr [rbp - 0x10]
    r8 = v2851;

    // 0x142afbb04: mov r13, r10
    r13 = v5285;

    // 0x142afbb07: sub rbx, r10
    rbx = t54;

    // 0x142afbb20: mov rdi, rcx
    rdi = v5621;

    // 0x142afbb31: mov rsi, r9
    rsi = v5484;

    // 0x142afbb3b: mov rcx, rsi
    rcx = v5640;

    // 0x142afbb42: mov r14, rsi
    r14 = v5640;

    // 0x142afbb60: sub r14, r10
    r14 = t55;

    // 0x142afbb67: sub r14, rbx
    r14 = v5705;

    // 0x142afbb78: add r10, r14
    r10 = t56;

    // 0x142afbb85: mov r11, qword ptr [rbp - 0x48]
    r11 = v3343;

    // 0x142afbb89: mov rsi, r11
    rsi = v5755;

    // 0x142afbb8c: xor rsi, rdx
    rsi = v5753;

    // 0x142afbb93: mov rcx, rsi
    rcx = v5766;

    // 0x142afbb9a: mov r14, rsi
    r14 = v5766;

    // 0x142afbbb5: mov r12, r11
    r12 = v5755;

    // 0x142afbbb8: xor r12, r15
    r12 = v5795;

    // 0x142afbbbf: mov rcx, r12
    rcx = v5817;

    // 0x142afbbc6: mov rax, r12
    rax = v5817;

    // 0x142afbbe2: mov r9, qword ptr [rbp - 0x28]
    r9 = v4375;

    // 0x142afbbf2: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v3730;

    // 0x142afbc00: add rdx, r13
    rdx = v5580;

    // 0x142afbc0d: sub rsi, rdx
    rsi = t57;

    // 0x142afbc46: mov r15, r11
    r15 = v5755;

    // 0x142afbc49: xor r15, r14
    r15 = v5972;

    // 0x142afbc50: mov rcx, r15
    rcx = v5983;

    // 0x142afbc57: mov r12, r15
    r12 = v5983;

    // 0x142afbc88: mov r15, r11
    r15 = v5755;

    // 0x142afbc8b: xor r15, r14
    r15 = v6046;

    // 0x142afbc92: mov rcx, r15
    rcx = v6057;

    // 0x142afbc99: mov r12, r15
    r12 = v6057;

    // 0x142afbcd9: xor r11, r14
    r11 = v6146;

    // 0x142afbce0: mov rcx, r11
    rcx = v6155;

    // 0x142afbce7: mov r8, r11
    r8 = v6155;

    // 0x142afbcff: mov rax, r8
    rax = v6195;

    // 0x142afbd02: sub rax, qword ptr [rbp - 0x30]
    rax = t58;

    // 0x142afbd06: sub rax, qword ptr [rbp - 0x40]
    rax = v6215;

    // 0x142afbd0a: sub rax, r10
    rax = v6223;

    // 0x142afbd0d: sub rax, rsi
    rax = v6231;

    // 0x142afbd1a: add rcx, rax
    rcx = t59;

    // 0x142afbd1d: add rdx, qword ptr [rbp - 0xe8]
    rdx = t60;

    // 0x142afbd24: add rdx, rsi
    rdx = v6257;

    // 0x142afbd31: add rax, rdx
    rax = t61;

    // 0x142afbd3e: mov r11, rdx
    r11 = v6285;

    // 0x142afbd41: add rax, rcx
    rax = v6275;

    // 0x142afbd51: mov rdx, qword ptr [rbp - 0x108]
    rdx = v3973;

    // 0x142afbd58: mov rax, rdx
    rax = v6334;

    // 0x142afbd5e: mov rsi, qword ptr [rbp - 0x18]
    rsi = v2805;

    // 0x142afbd62: sub rsi, rax
    rsi = t62;

    // 0x142afbd65: mov rdi, qword ptr [rbp - 0x68]
    rdi = v4866;

    // 0x142afbd6d: add rsi, rax
    rsi = v6338;

    // 0x142afbd70: mov rax, qword ptr [rbp - 0xb0]
    rax = v5211;

    // 0x142afbd77: or rax, qword ptr [rbp - 0xb8]
    rax = t63;

    // 0x142afbd7e: mov r12, qword ptr [rbp - 0x70]
    r12 = v3107;

    // 0x142afbd82: sub r12, rsi
    r12 = t64;

    // 0x142afbd85: imul r12, rax
    r12 = t65;

    // 0x142afbd89: mov r8, rax
    r8 = v6371;

    // 0x142afbd8c: mov r10, r12
    r10 = v6388;

    // 0x142afbd98: mov r12, rdx
    r12 = v6334;

    // 0x142afbd9b: mov rax, rdx
    rax = v6334;

    // 0x142afbda4: sub rax, r10
    rax = t66;

    // 0x142afbdb8: sub rdx, r10
    rdx = t67;

    // 0x142afbdbb: mov rcx, qword ptr [rbp - 0x50]
    rcx = v3230;

    // 0x142afbdbf: sub rcx, rsi
    rcx = t68;

    // 0x142afbdc2: sub rcx, r10
    rcx = t69;

    // 0x142afbdc5: add r10, rsi
    r10 = t70;

    // 0x142afbdc8: mov rsi, qword ptr [rbp - 0x98]
    rsi = v5669;

    // 0x142afbdcf: or rsi, qword ptr [rbp - 0xa8]
    rsi = v5590;

    // 0x142afbdda: sub rdx, rax
    rdx = v6472;

    // 0x142afbddd: sub rcx, rax
    rcx = v6490;

    // 0x142afbde0: add r10, rax
    r10 = v6498;

    // 0x142afbde3: mov rbx, qword ptr [rbp - 0x90]
    rbx = v5918;

    // 0x142afbdee: sub rcx, rdx
    rcx = v6527;

    // 0x142afbdf1: add r10, rdx
    r10 = v6535;

    // 0x142afbdf8: add r10, rcx
    r10 = v6557;

    // 0x142afbdff: mov r14, qword ptr [rbp - 0x110]
    r14 = v3068;

    // 0x142afbe06: mov rdx, qword ptr [rbp - 0x58]
    rdx = v2974;

    // 0x142afbe0a: sub rdx, r14
    rdx = t71;

    // 0x142afbe0d: mov rax, rdi
    rax = v6355;

    // 0x142afbe14: lea rcx, [r14 + rax]
    rcx = v6588;

    // 0x142afbe18: mov r9, qword ptr [rbp - 0xe0]
    r9 = v3081;

    // 0x142afbe1f: sub r9, rcx
    r9 = t72;

    // 0x142afbe26: imul r9, r8
    r9 = t73;

    // 0x142afbe2a: add rax, r9
    rax = v6629;

    // 0x142afbe2d: sub rdx, rax
    rdx = t74;

    // 0x142afbe30: mov rax, qword ptr [rbp - 0xc8]
    rax = v3094;

    // 0x142afbe37: sub rax, rcx
    rax = t75;

    // 0x142afbe3a: sub rax, r9
    rax = t76;

    // 0x142afbe3d: add r9, rcx
    r9 = t77;

    // 0x142afbe40: mov r10, rsi
    r10 = v6508;

    // 0x142afbe47: mov rcx, rsi
    rcx = v6508;

    // 0x142afbe4a: or rcx, rbx
    rcx = v6543;

    // 0x142afbe55: sub rdx, rax
    rdx = v6641;

    // 0x142afbe58: add r9, rax
    r9 = v6667;

    // 0x142afbe63: add r9, rdx
    r9 = v6720;

    // 0x142afbe79: mov rax, r11
    rax = v6296;

    // 0x142afbe7c: or rax, rbx
    rax = v6543;

    // 0x142afbe82: or rdx, rax
    rdx = v6798;

    // 0x142afbe98: imul rcx, rdx
    rcx = v6820;

    // 0x142afbea7: mov rdx, qword ptr [rbp - 0x20]
    rdx = v3016;

    // 0x142afbeab: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v3055;

    // 0x142afbeb2: sub rdx, rsi
    rdx = v6847;

    // 0x142afbeb5: mov rcx, r8
    rcx = v6392;

    // 0x142afbeb8: or rcx, rdi
    rcx = v6859;

    // 0x142afbebb: imul rcx, rdx
    rcx = t78;

    // 0x142afbebf: mov rdi, qword ptr [rbp - 0x128]
    rdi = v3174;

    // 0x142afbec6: sub rdi, rsi
    rdi = v6872;

    // 0x142afbec9: sub rdi, rcx
    rdi = t79;

    // 0x142afbecc: sub rdx, rcx
    rdx = t80;

    // 0x142afbecf: add rcx, rsi
    rcx = v6868;

    // 0x142afbed6: add rcx, rdi
    rcx = v6898;

    // 0x142afbed9: sub rdx, rdi
    rdx = v6890;

    // 0x142afbee0: add rdx, rcx
    rdx = v6910;

    // 0x142afbeea: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v3120;

    // 0x142afbef1: or eax, ecx
    rax = t81;

    // 0x142afbef3: lea esi, [r12 + rcx]
    rsi = t82;

    // 0x142afbef7: mov rdi, rcx
    rdi = v6951;

    // 0x142afbefa: mov ecx, esi
    rcx = t82;

    // 0x142afbefc: sub esi, eax
    rsi = t83;

    // 0x142afbf0a: and ecx, r11d
    rcx = t84;

    // 0x142afbf0d: and esi, r11d
    rsi = t85;

    // 0x142afbf10: mov rax, rdi
    rax = v6964;

    // 0x142afbf13: mov r15, rdi
    r15 = v6964;

    // 0x142afbf16: shr rax, 0x1e
    rax = t86;

    // 0x142afbf1a: mov r13, r12
    r13 = v6413;

    // 0x142afbf27: lea ebx, [rax + r13]
    rbx = t87;

    // 0x142afbf2b: or r13d, eax
    r13 = t88;

    // 0x142afbf32: seta dil
    rdi = t89;

    // 0x142afbf3b: seta r8b
    r8 = t90;

    // 0x142afbf3f: add ebx, edi
    rbx = t91;

    // 0x142afbf41: mov edx, ebx
    rdx = t91;

    // 0x142afbf43: sub ebx, r13d
    rbx = t92;

    // 0x142afbf46: sub ebx, r8d
    rbx = t93;

    // 0x142afbf49: mov r9d, ebx
    r9 = t93;

    // 0x142afbf4c: shl rbx, 0x1e
    rbx = t94;

    // 0x142afbf50: or rsi, rbx
    rsi = t95;

    // 0x142afbf53: and edx, r11d
    rdx = t96;

    // 0x142afbf56: and r9d, r11d
    r9 = t97;

    // 0x142afbf59: mov rcx, r15
    rcx = v7006;

    // 0x142afbf5c: shr rcx, 0x3c
    rcx = t98;

    // 0x142afbf60: mov r15, r12
    r15 = v6413;

    // 0x142afbf6a: or bl, cl
    rbx = t99;

    // 0x142afbf6f: seta r10b
    r10 = t100;

    // 0x142afbf73: add eax, edi
    rax = t101;

    // 0x142afbf7a: sete al
    rax = t102;

    // 0x142afbf7d: and dil, al
    rdi = t103;

    // 0x142afbf80: or dil, r10b
    rdi = t104;

    // 0x142afbf86: seta al
    rax = t105;

    // 0x142afbf89: add r13d, r8d
    r13 = t106;

    // 0x142afbf8c: neg r13d
    r13 = t107;

    // 0x142afbf96: sete dl
    rdx = t108;

    // 0x142afbf99: add r15b, cl
    r15 = t109;

    // 0x142afbf9c: add r15b, dil
    r15 = t110;

    // 0x142afbf9f: and r8b, dl
    r8 = t111;

    // 0x142afbfa2: or r8b, al
    r8 = t112;

    // 0x142afbfa5: add r8b, bl
    r8 = t113;

    // 0x142afbfa8: sub r15b, r8b
    r15 = t114;

    // 0x142afbfb5: and rdi, rsi
    rdi = t115;

    // 0x142afbfb8: movzx eax, r15b
    rax = t116;

    // 0x142afbfbc: shl rax, 0x3c
    rax = t117;

    // 0x142afbfc0: or rdi, rax
    rdi = t118;

    // 0x142afbfc3: mov rcx, r12
    rcx = v6413;

    // 0x142afbfc6: or rcx, r14
    rcx = t119;

    // 0x142afbfc9: lea rax, [r12 + r14]
    rax = t120;

    // 0x142afbfcd: mov r8, rax
    r8 = v7327;

    // 0x142afbfd0: sub r8, rcx
    r8 = t121;

    // 0x142afbfd3: mov r13, qword ptr [rbp - 0x80]
    r13 = v3042;

    // 0x142afbfd7: sub r13, rdi
    r13 = t122;

    // 0x142afbfe3: add rdi, r13
    rdi = v7311;

    // 0x142afbfe6: mov r11, qword ptr [rbp - 0xc8]
    r11 = v3094;

    // 0x142afbfed: sub r11, rdi
    r11 = t123;

    // 0x142afbff0: imul r11, qword ptr [rbp - 0x18]
    r11 = t124;

    // 0x142afbfff: mov rdx, r14
    rdx = v6588;

    // 0x142afc002: and rdx, rcx
    rdx = t125;

    // 0x142afc005: mov rsi, rax
    rsi = v7327;

    // 0x142afc008: and rsi, rcx
    rsi = t126;

    // 0x142afc00b: mov r15, r12
    r15 = v6413;

    // 0x142afc012: mov r9, r14
    r9 = v6588;

    // 0x142afc015: shr r9, 0x22
    r9 = t127;

    // 0x142afc01c: or ebx, r9d
    rbx = t128;

    // 0x142afc022: adc r15d, r9d
    r15 = t129;

    // 0x142afc025: and rcx, r8
    rcx = t130;

    // 0x142afc02b: sbb r15d, ebx
    r15 = t131;

    // 0x142afc02e: shl r15, 0x22
    r15 = t132;

    // 0x142afc032: or r15, rcx
    r15 = t133;

    // 0x142afc035: mov rsi, r15
    rsi = v7482;

    // 0x142afc038: sub rsi, rdi
    rsi = t134;

    // 0x142afc03b: sub rsi, r11
    rsi = t135;

    // 0x142afc043: lea rdx, [rdi + r11]
    rdx = t136;

    // 0x142afc047: add rdx, rsi
    rdx = v7511;

    // 0x142afc054: mov r9, r12
    r9 = v6413;

    // 0x142afc05a: and rax, rcx
    rax = t137;

    // 0x142afc05d: mov r10, r14
    r10 = v6588;

    // 0x142afc060: shr r10, 0x27
    r10 = t138;

    // 0x142afc06b: or ebx, r10d
    rbx = t139;

    // 0x142afc071: adc r12d, r10d
    r12 = t140;

    // 0x142afc074: and r8, rcx
    r8 = t141;

    // 0x142afc07a: sbb r12d, ebx
    r12 = t142;

    // 0x142afc07d: sub r8, rdi
    r8 = t143;

    // 0x142afc080: shl r12, 0x27
    r12 = t144;

    // 0x142afc084: add r8, r12
    r8 = t145;

    // 0x142afc087: sub r8, r11
    r8 = t146;

    // 0x142afc08a: add r11, r13
    r11 = v7382;

    // 0x142afc08d: mov rdi, qword ptr [rbp - 0x80]
    rdi = v7341;

    // 0x142afc091: sub rdi, r11
    rdi = t147;

    // 0x142afc094: sub r8, rsi
    r8 = v7629;

    // 0x142afc097: sub rdi, rsi
    rdi = v7647;

    // 0x142afc09a: mov rbx, qword ptr [rbp - 0x90]
    rbx = v5918;

    // 0x142afc0a5: add rdx, r8
    rdx = v7513;

    // 0x142afc0a8: sub rdi, r8
    rdi = v7663;

    // 0x142afc0ab: mov r13, qword ptr [rbp - 0x30]
    r13 = v6296;

    // 0x142afc0b3: add rdi, rdx
    rdi = v7677;

    // 0x142afc0b6: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v3055;

    // 0x142afc0bd: mov rax, qword ptr [rbp - 0x148]
    rax = v3380;

    // 0x142afc0c4: sub rax, rsi
    rax = v7709;

    // 0x142afc0d9: sub r9, rax
    r9 = v7725;

    // 0x142afc0dc: add rax, rsi
    rax = v7707;

    // 0x142afc0e3: add r9, rax
    r9 = v7737;

    // 0x142afc0e6: sub r14, r15
    r14 = t148;

    // 0x142afc0e9: imul r14, qword ptr [rbp - 0x38]
    r14 = v7757;

    // 0x142afc0ee: add r14, r15
    r14 = t149;

    // 0x142afc0f1: mov r8, r14
    r8 = v7769;

    // 0x142afc0f4: mov rcx, rsi
    rcx = v7707;

    // 0x142afc135: mov r10, qword ptr [rbp - 0x130]
    r10 = v4268;

    // 0x142afc13c: mov r11, qword ptr [rbp - 0x118]
    r11 = v4433;

    // 0x142afc14a: mov r12, qword ptr [rbp - 0xf8]
    r12 = v2673;

    // 0x142afc151: mov r11, qword ptr [rbp - 0x40]
    r11 = v6298;

    // 0x142afc159: mov rcx, qword ptr [rbp - 0x70]
    rcx = v6569;

    // 0x142afc162: mov rcx, qword ptr [rbp - 0x50]
    rcx = v6743;

    // 0x142afc16b: mov rcx, qword ptr [rbp - 0x60]
    rcx = v6828;

    // 0x142afc174: mov rcx, qword ptr [rbp - 0x20]
    rcx = v6930;

    // 0x142afc1aa: or rax, rcx
    rax = v8014;

    // 0x142afc1ad: mov r14, qword ptr [rbp - 0x18]
    r14 = v6392;

    // 0x142afc1b1: mov rcx, r14
    rcx = v8042;

    // 0x142afc1b4: mov r9, qword ptr [rbp - 0xa8]
    r9 = v5590;

    // 0x142afc1bb: or rcx, r9
    rcx = v8044;

    // 0x142afc1be: mov r10, qword ptr [rbp - 0x98]
    r10 = v5669;

    // 0x142afc1c5: or rcx, r10
    rcx = v8048;

    // 0x142afc1c8: mov r15, qword ptr [rbp - 0x68]
    r15 = v4866;

    // 0x142afc1cc: or rcx, r15
    rcx = v8057;

    // 0x142afc1cf: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v3081;

    // 0x142afc1d6: sub rdx, rax
    rdx = v8073;

    // 0x142afc1d9: imul rcx, rdx
    rcx = t150;

    // 0x142afc1dd: mov rsi, qword ptr [rbp - 0x158]
    rsi = v3503;

    // 0x142afc1e4: sub rsi, rax
    rsi = v8087;

    // 0x142afc1e7: add rax, rcx
    rax = v8083;

    // 0x142afc1ea: sub rsi, rcx
    rsi = t151;

    // 0x142afc1ed: sub rdx, rcx
    rdx = t152;

    // 0x142afc1f4: add rax, rsi
    rax = v8097;

    // 0x142afc1f7: sub rdx, rsi
    rdx = v8113;

    // 0x142afc1fe: add rdx, rax
    rdx = v8125;

    // 0x142afc209: mov rax, qword ptr [rbp - 0xd0]
    rax = v3120;

    // 0x142afc210: sub rax, qword ptr [rbp - 0x140]
    rax = t153;

    // 0x142afc217: sub rax, qword ptr [rbp - 0x170]
    rax = t154;

    // 0x142afc228: add rcx, rax
    rcx = t155;

    // 0x142afc22b: mov al, byte ptr [rbp - 0x10]
    rax = t156;

    // 0x142afc22e: or al, byte ptr [rbp - 2]
    rax = t157;

    // 0x142afc237: mov rdx, rax
    rdx = v8203;

    // 0x142afc23a: or rdx, r13
    rdx = v8210;

    // 0x142afc23d: imul rdx, rcx
    rdx = v8184;

    // 0x142afc241: add rdx, qword ptr [rbp - 0x178]
    rdx = t158;

    // 0x142afc248: mov r8, qword ptr [rbp - 0x180]
    r8 = v3146;

    // 0x142afc260: mov rdi, qword ptr [rbp - 0x190]
    rdi = v3133;

    // 0x142afc294: mov rdx, qword ptr [rbp - 0x100]
    rdx = v5959;

    // 0x142afc29d: or rdx, rax
    rdx = v8203;

    // 0x142afc2a0: imul rdi, rdx
    rdi = v8263;

    // 0x142afc2a4: imul rdx, rsi
    rdx = v8255;

    // 0x142afc2c6: mov rcx, qword ptr [rbp - 0x188]
    rcx = v3159;

    // 0x142afc2cd: mov rdx, qword ptr [rbp - 0x120]
    rdx = v4498;

    // 0x142afc2d4: sub rcx, rdx
    rcx = t159;

    // 0x142afc2db: add rdx, rcx
    rdx = v8364;

    // 0x142afc2de: mov rax, qword ptr [rbp - 0x78]
    rax = v3003;

    // 0x142afc2e5: mov rsi, rdx
    rsi = v8378;

    // 0x142afc2e8: imul rax, r14
    rax = t160;

    // 0x142afc2ec: add rcx, rax
    rcx = v8398;

    // 0x142afc2ef: neg rcx
    rcx = t161;

    // 0x142afc2f7: mov rdx, qword ptr [rbp - 0x198]
    rdx = v3283;

    // 0x142afc2fe: sub rdx, rsi
    rdx = t162;

    // 0x142afc301: sub rdx, rax
    rdx = t163;

    // 0x142afc304: add rax, rsi
    rax = t164;

    // 0x142afc307: sub rdx, rcx
    rdx = v8432;

    // 0x142afc30a: add rax, rcx
    rax = v8440;

    // 0x142afc311: add rax, rdx
    rax = v8456;

    // 0x142afc31c: mov rcx, qword ptr [rbp - 0x138]
    rcx = v4703;

    // 0x142afc323: mov rdx, qword ptr [rbp - 0x48]
    rdx = v6195;

    // 0x142afc33e: mov rdx, rcx
    rdx = v8509;

    // 0x142afc352: add rcx, rax
    rcx = v8521;

    // 0x142afc383: add rcx, rdx
    rcx = v8564;

    // 0x142afc386: imul rcx, qword ptr [rbp - 0xb8]
    rcx = v8566;

    // 0x142afc39e: imul rsi, qword ptr [rbp - 0xb0]
    rsi = t165;

    // 0x142afc3a6: sub rdx, rsi
    rdx = t166;

    // 0x142afc3b3: add rdi, rdx
    rdi = t167;

    // 0x142afc3ba: sub rdx, rdi
    rdx = v8600;

    // 0x142afc3c7: add r8, rdx
    r8 = t168;

    // 0x142afc3ce: sub rdx, r8
    rdx = v8622;

    // 0x142afc3db: add r9, rdx
    r9 = t169;

    // 0x142afc3e2: sub rdx, r9
    rdx = v8644;

    // 0x142afc3ef: add r10, rdx
    r10 = t170;

    // 0x142afc3f6: add rax, qword ptr [rbp - 0xd8]
    rax = v3029;

    // 0x142afc400: add rax, rsi
    rax = t171;

    // 0x142afc403: add rax, rdi
    rax = v8704;

    // 0x142afc406: add rax, r8
    rax = v8712;

    // 0x142afc409: add rax, r9
    rax = v8720;

    // 0x142afc40c: add rax, r10
    rax = v8728;

    // 0x142afc419: add rcx, rax
    rcx = t172;

    // 0x142afc41c: add rcx, r11
    rcx = t173;

    // 0x142afc426: pop rbp
    rbp = v2057;

    // 0x1403a5c7f: mov rsp, r12
    rsp = v7904;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7919;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7932;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v7945;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7958;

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
    r9 = v7699;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7749;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v7777;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v8145;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v8223;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8468;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140146684: mov rsi, r8
    rsi = v8794;

    // 0x140146687: mov rdi, rdx
    rdi = v8844;

    // 0x14014668a: shl r9, 2
    r9 = t174;

    // 0x14014668e: or r9, rcx
    r9 = t175;

    // 0x14014669b: mov rdx, r9
    rdx = v8981;

    // 0x14014669e: imul rdx, rax
    rdx = t176;

    // 0x1401466a2: mov r15, rdx
    r15 = v8992;

    // 0x1401466a5: shr r15, 0x20
    r15 = t177;

    // 0x1401466a9: mov rcx, rdx
    rcx = v8992;

    // 0x1401466ac: shr rcx, 0x3c
    rcx = t178;

    // 0x1401466b0: shr r15, cl
    r15 = t179;

    // 0x1401466b3: xor r15, rdx
    r15 = t180;

    // 0x1401466b6: imul r15, rax
    r15 = t181;

    // 0x1401466ba: xor r15, r9
    r15 = t182;

    // 0x1401466bd: movzx ebx, word ptr [rdi + 0x3e]
    rbx = t183;

    // 0x1401466c1: imul ebp, r15d, 0x3f7e
    rbp = t184;

    // 0x1401466c8: mov eax, ebp
    rax = t184;

    // 0x1401466ca: xor eax, ebx
    rax = t185;

    // 0x1401466cc: movzx eax, ax
    rax = t186;

    // 0x14014673f: imul ebp, r15d, 0xffffeb8d
    rbp = t187;

    // 0x140146746: mov eax, ebp
    rax = t187;

    // 0x140146748: xor eax, ebx
    rax = t188;

    // 0x14014674a: movzx eax, ax
    rax = t189;

    // 0x140146779: mov r12, rax
    r12 = v9099;

    // 0x14014677c: mov ecx, ebp
    rcx = t187;

    // 0x14014677e: xor ecx, eax
    rcx = t187;

    // 0x140146780: movzx eax, cx
    rax = t190;

    // 0x140146783: mov r13, rsi
    r13 = v8970;

    // 0x140146791: lea r14, [rbx + r12]
    r14 = v9041;

    // 0x14014679f: imul rax, r15
    rax = t191;

    // 0x1401467ad: xor r9, rcx
    r9 = t192;

    // 0x1401467b0: xor r9, rax
    r9 = t193;

    // 0x1401467bd: imul rax, r15
    rax = t194;

    // 0x1401467c8: sub r10, rax
    r10 = t195;

    // 0x1401467cb: mov rcx, rsi
    rcx = v8970;

    // 0x1401467ce: mov rdx, r9
    rdx = v9162;

    // 0x1401467d1: mov r8, r14
    r8 = v9145;

    // 0x1401467d4: call r10
    rsp = 0x7fff001fef88;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t196;
    *(uint8_t*)0x7fff001fee4e = t197;
    *(uint8_t*)0x7fff001fee4d = t198;
    *(uint8_t*)0x7fff001fee4c = t199;
    *(uint8_t*)0x7fff001fee4b = t200;
    *(uint8_t*)0x7fff001fee4a = t201;
    *(uint8_t*)0x7fff001fee49 = t202;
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
    *(uint8_t*)0x7fff001fee77 = t203;
    *(uint8_t*)0x7fff001fee76 = t204;
    *(uint8_t*)0x7fff001fee75 = t205;
    *(uint8_t*)0x7fff001fee74 = t206;
    *(uint8_t*)0x7fff001fee73 = t207;
    *(uint8_t*)0x7fff001fee72 = t208;
    *(uint8_t*)0x7fff001fee71 = t209;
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
    *(uint8_t*)0x7fff001fee97 = t210;
    *(uint8_t*)0x7fff001fee96 = t211;
    *(uint8_t*)0x7fff001fee95 = t212;
    *(uint8_t*)0x7fff001fee94 = t213;
    *(uint8_t*)0x7fff001fee93 = t214;
    *(uint8_t*)0x7fff001fee92 = t215;
    *(uint8_t*)0x7fff001fee91 = t216;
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
    *(uint8_t*)0x7fff001feecf = t217;
    *(uint8_t*)0x7fff001feece = t218;
    *(uint8_t*)0x7fff001feecd = t219;
    *(uint8_t*)0x7fff001feecc = t220;
    *(uint8_t*)0x7fff001feecb = t221;
    *(uint8_t*)0x7fff001feeca = t222;
    *(uint8_t*)0x7fff001feec9 = t223;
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
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t224;
    *(uint8_t*)0x7fff001fee26 = t225;
    *(uint8_t*)0x7fff001fee25 = t226;
    *(uint8_t*)0x7fff001fee24 = t227;
    *(uint8_t*)0x7fff001fee23 = t228;
    *(uint8_t*)0x7fff001fee22 = t229;
    *(uint8_t*)0x7fff001fee21 = t230;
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
    *(uint8_t*)0x7fff001fef2f = t231;
    *(uint8_t*)0x7fff001fef2e = t232;
    *(uint8_t*)0x7fff001fef2d = t233;
    *(uint8_t*)0x7fff001fef2c = t234;
    *(uint8_t*)0x7fff001fef2b = t235;
    *(uint8_t*)0x7fff001fef2a = t236;
    *(uint8_t*)0x7fff001fef29 = t237;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t238;
    *(uint8_t*)0x7fff001fef3e = t239;
    *(uint8_t*)0x7fff001fef3d = t240;
    *(uint8_t*)0x7fff001fef3c = t241;
    *(uint8_t*)0x7fff001fef3b = t242;
    *(uint8_t*)0x7fff001fef3a = t243;
    *(uint8_t*)0x7fff001fef39 = t244;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t245;
    *(uint8_t*)0x7fff001fef46 = t246;
    *(uint8_t*)0x7fff001fef45 = t247;
    *(uint8_t*)0x7fff001fef44 = t248;
    *(uint8_t*)0x7fff001fef43 = t249;
    *(uint8_t*)0x7fff001fef42 = t250;
    *(uint8_t*)0x7fff001fef41 = t251;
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
    *(uint8_t*)0x7fff001fef67 = t252;
    *(uint8_t*)0x7fff001fef66 = t253;
    *(uint8_t*)0x7fff001fef65 = t254;
    *(uint8_t*)0x7fff001fef64 = t255;
    *(uint8_t*)0x7fff001fef63 = t256;
    *(uint8_t*)0x7fff001fef62 = t257;
    *(uint8_t*)0x7fff001fef61 = t258;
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
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t259;
    *(uint8_t*)0x7fff001fef96 = t260;
    *(uint8_t*)0x7fff001fef95 = t261;
    *(uint8_t*)0x7fff001fef94 = t262;
    *(uint8_t*)0x7fff001fef93 = t263;
    *(uint8_t*)0x7fff001fef92 = t264;
    *(uint8_t*)0x7fff001fef91 = t265;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t266;
    *(uint8_t*)0x7fff001fef9e = t267;
    *(uint8_t*)0x7fff001fef9d = t268;
    *(uint8_t*)0x7fff001fef9c = t269;
    *(uint8_t*)0x7fff001fef9b = t270;
    *(uint8_t*)0x7fff001fef9a = t271;
    *(uint8_t*)0x7fff001fef99 = t272;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t273;
    *(uint8_t*)0x7fff001fefb6 = t274;
    *(uint8_t*)0x7fff001fefb5 = t275;
    *(uint8_t*)0x7fff001fefb4 = t276;
    *(uint8_t*)0x7fff001fefb3 = t277;
    *(uint8_t*)0x7fff001fefb2 = t278;
    *(uint8_t*)0x7fff001fefb1 = t279;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x140425dbd: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14296a88f: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14296a8a0: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x142afb12c: push rbp
    *(uint8_t*)0x7fff001fee37 = t252;
    *(uint8_t*)0x7fff001fee36 = t253;
    *(uint8_t*)0x7fff001fee35 = t254;
    *(uint8_t*)0x7fff001fee34 = t255;
    *(uint8_t*)0x7fff001fee33 = t256;
    *(uint8_t*)0x7fff001fee32 = t257;
    *(uint8_t*)0x7fff001fee31 = t258;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x142afb13b: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x8c;
    *(uint8_t*)0x7fff001fed4e = 0x91;
    *(uint8_t*)0x7fff001fed4d = 0xac;
    *(uint8_t*)0x7fff001fed4c = 0x5f;
    *(uint8_t*)0x7fff001fed4b = 0x9a;
    *(uint8_t*)0x7fff001fed4a = 0x1e;
    *(uint8_t*)0x7fff001fed49 = 0x87;
    *(uint64_t*)0x7fff001fed48 = v2792;

    // 0x142afb147: mov qword ptr [rbp - 0x18], r13
    *(uint8_t*)0x7fff001fee1f = t280;
    *(uint8_t*)0x7fff001fee1e = t281;
    *(uint8_t*)0x7fff001fee1d = t282;
    *(uint8_t*)0x7fff001fee1c = t283;
    *(uint8_t*)0x7fff001fee1b = t284;
    *(uint8_t*)0x7fff001fee1a = t285;
    *(uint8_t*)0x7fff001fee19 = t286;
    *(uint64_t*)0x7fff001fee18 = v2805;

    // 0x142afb15d: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x976551c4e2062d5d;

    // 0x142afb160: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x142afb170: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xe91f696f2e025060;

    // 0x142afb176: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v2851;

    // 0x142afb18f: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x36834c6175db7de8;

    // 0x142afb1a0: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xe91f696f2e02505f;

    // 0x142afb1b5: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x976551c4e2062d5e;

    // 0x142afb1f7: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = t287;
    *(uint8_t*)0x7fff001fedde = t288;
    *(uint8_t*)0x7fff001feddd = t289;
    *(uint8_t*)0x7fff001feddc = t290;
    *(uint8_t*)0x7fff001feddb = t291;
    *(uint8_t*)0x7fff001fedda = t292;
    *(uint8_t*)0x7fff001fedd9 = t293;
    *(uint64_t*)0x7fff001fedd8 = v2974;

    // 0x142afb206: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x60;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x4;
    *(uint64_t*)0x7fff001fedb8 = v3003;

    // 0x142afb20f: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = t294;
    *(uint8_t*)0x7fff001fee16 = t295;
    *(uint8_t*)0x7fff001fee15 = t296;
    *(uint8_t*)0x7fff001fee14 = t297;
    *(uint8_t*)0x7fff001fee13 = t298;
    *(uint8_t*)0x7fff001fee12 = t299;
    *(uint8_t*)0x7fff001fee11 = t300;
    *(uint64_t*)0x7fff001fee10 = v3016;

    // 0x142afb21b: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x1;
    *(uint8_t*)0x7fff001fed5b = 0x40;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x3d;
    *(uint64_t*)0x7fff001fed58 = v3029;

    // 0x142afb22a: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = t301;
    *(uint8_t*)0x7fff001fedb6 = t302;
    *(uint8_t*)0x7fff001fedb5 = t303;
    *(uint8_t*)0x7fff001fedb4 = t304;
    *(uint8_t*)0x7fff001fedb3 = t305;
    *(uint8_t*)0x7fff001fedb2 = t306;
    *(uint8_t*)0x7fff001fedb1 = t307;
    *(uint64_t*)0x7fff001fedb0 = v3042;

    // 0x142afb236: mov qword ptr [rbp - 0xc0], rdi
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v3055;

    // 0x142afb245: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = t308;
    *(uint8_t*)0x7fff001fed26 = t309;
    *(uint8_t*)0x7fff001fed25 = t310;
    *(uint8_t*)0x7fff001fed24 = t311;
    *(uint8_t*)0x7fff001fed23 = t312;
    *(uint8_t*)0x7fff001fed22 = t313;
    *(uint8_t*)0x7fff001fed21 = t314;
    *(uint64_t*)0x7fff001fed20 = v3068;

    // 0x142afb254: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = t315;
    *(uint8_t*)0x7fff001fed56 = t316;
    *(uint8_t*)0x7fff001fed55 = t317;
    *(uint8_t*)0x7fff001fed54 = t318;
    *(uint8_t*)0x7fff001fed53 = t319;
    *(uint8_t*)0x7fff001fed52 = t320;
    *(uint8_t*)0x7fff001fed51 = t321;
    *(uint64_t*)0x7fff001fed50 = v3081;

    // 0x142afb263: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = t322;
    *(uint8_t*)0x7fff001fed6e = t323;
    *(uint8_t*)0x7fff001fed6d = t324;
    *(uint8_t*)0x7fff001fed6c = t325;
    *(uint8_t*)0x7fff001fed6b = t326;
    *(uint8_t*)0x7fff001fed6a = t327;
    *(uint8_t*)0x7fff001fed69 = t328;
    *(uint64_t*)0x7fff001fed68 = v3094;

    // 0x142afb272: mov qword ptr [rbp - 0x70], r9
    *(uint8_t*)0x7fff001fedc7 = t329;
    *(uint8_t*)0x7fff001fedc6 = t330;
    *(uint8_t*)0x7fff001fedc5 = t331;
    *(uint8_t*)0x7fff001fedc4 = t332;
    *(uint8_t*)0x7fff001fedc3 = t333;
    *(uint8_t*)0x7fff001fedc2 = t334;
    *(uint8_t*)0x7fff001fedc1 = t335;
    *(uint64_t*)0x7fff001fedc0 = v3107;

    // 0x142afb27e: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = t336;
    *(uint8_t*)0x7fff001fed66 = t337;
    *(uint8_t*)0x7fff001fed65 = t338;
    *(uint8_t*)0x7fff001fed64 = t339;
    *(uint8_t*)0x7fff001fed63 = t340;
    *(uint8_t*)0x7fff001fed62 = t341;
    *(uint8_t*)0x7fff001fed61 = t342;
    *(uint64_t*)0x7fff001fed60 = v3120;

    // 0x142afb28d: mov qword ptr [rbp - 0x190], rsi
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v3133;

    // 0x142afb29c: mov qword ptr [rbp - 0x180], rsi
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v3146;

    // 0x142afb2ab: mov qword ptr [rbp - 0x188], r11
    *(uint8_t*)0x7fff001fecaf = t343;
    *(uint8_t*)0x7fff001fecae = t344;
    *(uint8_t*)0x7fff001fecad = t345;
    *(uint8_t*)0x7fff001fecac = t346;
    *(uint8_t*)0x7fff001fecab = t347;
    *(uint8_t*)0x7fff001fecaa = t348;
    *(uint8_t*)0x7fff001feca9 = t349;
    *(uint64_t*)0x7fff001feca8 = v3159;

    // 0x142afb2c0: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v3174;

    // 0x142afb2fc: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t350;
    *(uint8_t*)0x7fff001fede6 = t351;
    *(uint8_t*)0x7fff001fede5 = t352;
    *(uint8_t*)0x7fff001fede4 = t353;
    *(uint8_t*)0x7fff001fede3 = t354;
    *(uint8_t*)0x7fff001fede2 = t355;
    *(uint8_t*)0x7fff001fede1 = t356;
    *(uint64_t*)0x7fff001fede0 = v3230;

    // 0x142afb300: mov word ptr [r8 + rcx], ax
    *(uint8_t*)0x7fff001fec81 = t356;
    *(uint16_t*)0x7fff001fec80 = t357;

    // 0x142afb334: mov qword ptr [rbp - 0x198], rax
    *(uint8_t*)0x7fff001fec9f = t358;
    *(uint8_t*)0x7fff001fec9e = t359;
    *(uint8_t*)0x7fff001fec9d = t360;
    *(uint8_t*)0x7fff001fec9c = t361;
    *(uint8_t*)0x7fff001fec9b = t362;
    *(uint8_t*)0x7fff001fec9a = t363;
    *(uint8_t*)0x7fff001fec99 = t364;
    *(uint64_t*)0x7fff001fec98 = v3283;

    // 0x142afb33b: mov word ptr [r8 + rcx], ax
    *(uint8_t*)0x7fff001fec81 = t364;
    *(uint16_t*)0x7fff001fec80 = t365;

    // 0x142afb372: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v3343;

    // 0x142afb376: mov qword ptr [r8 + rcx], rax
    *(uint64_t*)0x7fff001fec80 = v3343;

    // 0x142afb3a1: mov qword ptr [rbp - 0x170], r8
    *(uint8_t*)0x7fff001fecc7 = 0x25;
    *(uint8_t*)0x7fff001fecc6 = 0x2a;
    *(uint8_t*)0x7fff001fecc5 = 0x6b;
    *(uint8_t*)0x7fff001fecc4 = 0x8e;
    *(uint8_t*)0x7fff001fecc3 = 0x9e;
    *(uint8_t*)0x7fff001fecc2 = 0x7a;
    *(uint8_t*)0x7fff001fecc1 = 0x53;
    *(uint64_t*)0x7fff001fecc0 = v3390;

    // 0x142afb3b8: mov qword ptr [rbp - 0x178], rax
    *(uint8_t*)0x7fff001fecbf = 0x77;
    *(uint8_t*)0x7fff001fecbe = 0xcf;
    *(uint8_t*)0x7fff001fecbd = 0x5d;
    *(uint8_t*)0x7fff001fecbc = 0xa9;
    *(uint8_t*)0x7fff001fecbb = 0xc9;
    *(uint8_t*)0x7fff001fecba = 0x83;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v3418;

    // 0x142afb3c6: mov qword ptr [rax + rcx], rbx
    *(uint64_t*)0x7fff001fec80 = v3380;

    // 0x142afb3cd: mov qword ptr [rbp - 0x148], rbx
    *(uint8_t*)0x7fff001fecef = 0x87;
    *(uint8_t*)0x7fff001fecee = 0xcf;
    *(uint8_t*)0x7fff001feced = 0xe6;
    *(uint8_t*)0x7fff001fecec = 0x2a;
    *(uint8_t*)0x7fff001feceb = 0xb8;
    *(uint8_t*)0x7fff001fecea = 0x9a;
    *(uint8_t*)0x7fff001fece9 = 0xeb;
    *(uint64_t*)0x7fff001fece8 = v3380;

    // 0x142afb3ee: mov qword ptr [rbp - 0x140], r14
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x7f;
    *(uint8_t*)0x7fff001fecf4 = 0xff;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x1f;
    *(uint8_t*)0x7fff001fecf1 = 0xf0;
    *(uint64_t*)0x7fff001fecf0 = v2864;

    // 0x142afb3f8: mov qword ptr [rbp - 0x158], r8
    *(uint8_t*)0x7fff001fecdf = 0x78;
    *(uint8_t*)0x7fff001fecde = 0x50;
    *(uint8_t*)0x7fff001fecdd = 0xe1;
    *(uint8_t*)0x7fff001fecdc = 0xab;
    *(uint8_t*)0x7fff001fecdb = 0xb8;
    *(uint8_t*)0x7fff001fecda = 0xca;
    *(uint8_t*)0x7fff001fecd9 = 0xe8;
    *(uint64_t*)0x7fff001fecd8 = v3503;

    // 0x142afb43b: mov qword ptr [r8 + rcx], r13
    *(uint64_t*)0x7fff001fec80 = v3460;

    // 0x142afb46c: mov dword ptr [r8 + rcx], eax
    *(uint32_t*)0x7fff001fec80 = 0x4aeaf91e;

    // 0x142afb491: mov qword ptr [r8 + rcx], r9
    *(uint8_t*)0x7fff001fec87 = t329;
    *(uint8_t*)0x7fff001fec86 = t330;
    *(uint8_t*)0x7fff001fec85 = t331;
    *(uint8_t*)0x7fff001fec84 = t332;
    *(uint8_t*)0x7fff001fec83 = t333;
    *(uint8_t*)0x7fff001fec82 = t334;
    *(uint8_t*)0x7fff001fec81 = t335;
    *(uint64_t*)0x7fff001fec80 = v3107;

    // 0x142afb4c6: mov qword ptr [rbp - 0x150], r10
    *(uint8_t*)0x7fff001fece7 = 0xc4;
    *(uint8_t*)0x7fff001fece6 = 0xaf;
    *(uint8_t*)0x7fff001fece5 = 0x6e;
    *(uint8_t*)0x7fff001fece4 = 0xd7;
    *(uint8_t*)0x7fff001fece3 = 0x54;
    *(uint8_t*)0x7fff001fece2 = 0xef;
    *(uint8_t*)0x7fff001fece1 = 0x44;
    *(uint64_t*)0x7fff001fece0 = v3734;

    // 0x142afb4dc: mov qword ptr [rbp - 0x160], r8
    *(uint8_t*)0x7fff001fecd7 = 0x77;
    *(uint8_t*)0x7fff001fecd6 = 0xd0;
    *(uint8_t*)0x7fff001fecd5 = 0xe6;
    *(uint8_t*)0x7fff001fecd4 = 0x1d;
    *(uint8_t*)0x7fff001fecd3 = 0x35;
    *(uint8_t*)0x7fff001fecd2 = 0x6c;
    *(uint8_t*)0x7fff001fecd1 = 0xf1;
    *(uint64_t*)0x7fff001fecd0 = v3761;

    // 0x142afb4e7: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v3780;

    // 0x142afb4fc: movdqu xmmword ptr [rsi + rcx], xmm0
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint8_t*)0x7fff001fec88 = 0x0;
    *(uint8_t*)0x7fff001fec87 = 0x77;
    *(uint8_t*)0x7fff001fec86 = 0xd0;
    *(uint8_t*)0x7fff001fec85 = 0xe6;
    *(uint8_t*)0x7fff001fec84 = 0x1d;
    *(uint8_t*)0x7fff001fec83 = 0x35;
    *(uint8_t*)0x7fff001fec82 = 0x6c;
    *(uint8_t*)0x7fff001fec81 = 0xf1;
    *(uint128_t*)0x7fff001fec80 = 0x77d0e61d356cf1a6;

    // 0x142afb592: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0x77;
    *(uint8_t*)0x7fff001fed2e = 0xd0;
    *(uint8_t*)0x7fff001fed2d = 0xe6;
    *(uint8_t*)0x7fff001fed2c = 0x1d;
    *(uint8_t*)0x7fff001fed2b = 0x35;
    *(uint8_t*)0x7fff001fed2a = 0x6c;
    *(uint8_t*)0x7fff001fed29 = 0xf1;
    *(uint64_t*)0x7fff001fed28 = v3973;

    // 0x142afb695: mov qword ptr [rbp - 0xa0], rbx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v3730;

    // 0x142afb69f: mov qword ptr [rbp - 0x130], rdi
    *(uint8_t*)0x7fff001fed07 = 0xf1;
    *(uint8_t*)0x7fff001fed06 = 0x64;
    *(uint8_t*)0x7fff001fed05 = 0xa3;
    *(uint8_t*)0x7fff001fed04 = 0x2f;
    *(uint8_t*)0x7fff001fed03 = 0xe3;
    *(uint8_t*)0x7fff001fed02 = 0xb8;
    *(uint8_t*)0x7fff001fed01 = 0xd7;
    *(uint64_t*)0x7fff001fed00 = v4268;

    // 0x142afb735: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x1;
    *(uint8_t*)0x7fff001fed1b = 0x40;
    *(uint8_t*)0x7fff001fed1a = 0x14;
    *(uint8_t*)0x7fff001fed19 = 0x66;
    *(uint64_t*)0x7fff001fed18 = v4433;

    // 0x142afb7d6: mov qword ptr [rbp - 0x120], rdi
    *(uint8_t*)0x7fff001fed17 = 0x77;
    *(uint8_t*)0x7fff001fed16 = 0xd0;
    *(uint8_t*)0x7fff001fed15 = 0xe6;
    *(uint8_t*)0x7fff001fed14 = 0x1d;
    *(uint8_t*)0x7fff001fed13 = 0x35;
    *(uint8_t*)0x7fff001fed12 = 0x6c;
    *(uint8_t*)0x7fff001fed11 = 0xf1;
    *(uint64_t*)0x7fff001fed10 = v4498;

    // 0x142afb81c: mov qword ptr [rbp - 0x138], rbx
    *(uint8_t*)0x7fff001fecff = 0x9e;
    *(uint8_t*)0x7fff001fecfe = 0x8;
    *(uint8_t*)0x7fff001fecfd = 0x23;
    *(uint8_t*)0x7fff001fecfc = 0xa3;
    *(uint8_t*)0x7fff001fecfb = 0x94;
    *(uint8_t*)0x7fff001fecfa = 0x2f;
    *(uint8_t*)0x7fff001fecf9 = 0x16;
    *(uint64_t*)0x7fff001fecf8 = v4703;

    // 0x142afb874: cmp r10, rax
    *(bytes<0>*)<sym> = 0x9b990c159659065a;

    // 0x142afb8a7: mov qword ptr [rbp - 0x68], r11
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v4866;

    // 0x142afb970: mov qword ptr [rbp - 0x28], r13
    *(uint64_t*)0x7fff001fee08 = v4375;

    // 0x142afb97a: mov qword ptr [rbp - 0xb8], rdi
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v5122;

    // 0x142afb9c0: and edi, r15d
    *(bytes<0>*)<sym> = t366;

    // 0x142afb9c3: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = t367;
    *(uint8_t*)0x7fff001fed86 = t368;
    *(uint8_t*)0x7fff001fed85 = t369;
    *(uint8_t*)0x7fff001fed84 = t370;
    *(uint8_t*)0x7fff001fed83 = t371;
    *(uint8_t*)0x7fff001fed82 = t372;
    *(uint8_t*)0x7fff001fed81 = t373;
    *(uint64_t*)0x7fff001fed80 = v5211;

    // 0x142afbab7: mov qword ptr [rbp - 0xf0], rdi
    *(uint8_t*)0x7fff001fed47 = 0x4e;
    *(uint8_t*)0x7fff001fed46 = 0xb3;
    *(uint8_t*)0x7fff001fed45 = 0x5e;
    *(uint8_t*)0x7fff001fed44 = 0x18;
    *(uint8_t*)0x7fff001fed43 = 0x1f;
    *(uint8_t*)0x7fff001fed42 = 0x72;
    *(uint8_t*)0x7fff001fed41 = 0xb4;
    *(uint64_t*)0x7fff001fed40 = v5297;

    // 0x142afbb0d: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v5590;

    // 0x142afbb4f: mov qword ptr [rbp - 0x98], rdi
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v5669;

    // 0x142afbb63: mov qword ptr [rbp - 0x30], r10
    *(uint8_t*)0x7fff001fee07 = t374;
    *(uint8_t*)0x7fff001fee06 = t375;
    *(uint8_t*)0x7fff001fee05 = t376;
    *(uint8_t*)0x7fff001fee04 = t377;
    *(uint8_t*)0x7fff001fee03 = t378;
    *(uint8_t*)0x7fff001fee02 = t379;
    *(uint8_t*)0x7fff001fee01 = t380;
    *(uint64_t*)0x7fff001fee00 = v5285;

    // 0x142afbb6a: mov qword ptr [rbp - 0x40], rbx
    *(uint64_t*)0x7fff001fedf0 = v5603;

    // 0x142afbbae: mov qword ptr [rbp - 0xf8], r12
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x7f;
    *(uint8_t*)0x7fff001fed3c = 0xff;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x1f;
    *(uint8_t*)0x7fff001fed39 = 0xee;
    *(uint64_t*)0x7fff001fed38 = v2673;

    // 0x142afbc13: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v5918;

    // 0x142afbc2e: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xf190710c6fb955c6;

    // 0x142afbc35: mov qword ptr [rbp - 0x100], r8
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v5959;

    // 0x142afbc75: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xa4e6dd2f78c3b9a3;

    // 0x142afbc7b: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x142afbcc2: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x4db6d44effb201c2;

    // 0x142afbcc9: mov dword ptr [rbp - 0x84], edi
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint32_t*)0x7fff001fedac = 0x0;

    // 0x142afbcfb: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fedef = 0x11;
    *(uint8_t*)0x7fff001fedee = 0x42;
    *(uint8_t*)0x7fff001feded = 0x6a;
    *(uint8_t*)0x7fff001fedec = 0xf;
    *(uint8_t*)0x7fff001fedeb = 0x32;
    *(uint8_t*)0x7fff001fedea = 0x39;
    *(uint8_t*)0x7fff001fede9 = 0xff;
    *(uint64_t*)0x7fff001fede8 = v6195;

    // 0x142afbd44: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t381;
    *(uint8_t*)0x7fff001fedf6 = t382;
    *(uint8_t*)0x7fff001fedf5 = t383;
    *(uint8_t*)0x7fff001fedf4 = t384;
    *(uint8_t*)0x7fff001fedf3 = t385;
    *(uint8_t*)0x7fff001fedf2 = t386;
    *(uint8_t*)0x7fff001fedf1 = t387;
    *(uint64_t*)0x7fff001fedf0 = v6298;

    // 0x142afbdfb: mov qword ptr [rbp - 0x70], r10
    *(uint8_t*)0x7fff001fedc7 = t388;
    *(uint8_t*)0x7fff001fedc6 = t389;
    *(uint8_t*)0x7fff001fedc5 = t390;
    *(uint8_t*)0x7fff001fedc4 = t391;
    *(uint8_t*)0x7fff001fedc3 = t392;
    *(uint8_t*)0x7fff001fedc2 = t393;
    *(uint8_t*)0x7fff001fedc1 = t394;
    *(uint64_t*)0x7fff001fedc0 = v6569;

    // 0x142afbe22: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001fee1f = t395;
    *(uint8_t*)0x7fff001fee1e = t396;
    *(uint8_t*)0x7fff001fee1d = t397;
    *(uint8_t*)0x7fff001fee1c = t398;
    *(uint8_t*)0x7fff001fee1b = t399;
    *(uint8_t*)0x7fff001fee1a = t400;
    *(uint8_t*)0x7fff001fee19 = t401;
    *(uint64_t*)0x7fff001fee18 = v6392;

    // 0x142afbe43: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6508;

    // 0x142afbe4d: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v6690;

    // 0x142afbe5b: mov qword ptr [rbp - 0x30], r11
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6296;

    // 0x142afbe66: mov qword ptr [rbp - 0x50], r9
    *(uint8_t*)0x7fff001fede7 = t402;
    *(uint8_t*)0x7fff001fede6 = t403;
    *(uint8_t*)0x7fff001fede5 = t404;
    *(uint8_t*)0x7fff001fede4 = t405;
    *(uint8_t*)0x7fff001fede3 = t406;
    *(uint8_t*)0x7fff001fede2 = t407;
    *(uint8_t*)0x7fff001fede1 = t408;
    *(uint64_t*)0x7fff001fede0 = v6743;

    // 0x142afbe85: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6800;

    // 0x142afbea3: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x60;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x4;
    *(uint64_t*)0x7fff001fedd0 = v6828;

    // 0x142afbee3: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = t409;
    *(uint8_t*)0x7fff001fee16 = t410;
    *(uint8_t*)0x7fff001fee15 = t411;
    *(uint8_t*)0x7fff001fee14 = t412;
    *(uint8_t*)0x7fff001fee13 = t413;
    *(uint8_t*)0x7fff001fee12 = t414;
    *(uint8_t*)0x7fff001fee11 = t415;
    *(uint64_t*)0x7fff001fee10 = v6930;

    // 0x142afbef1: or eax, ecx
    *(bytes<0>*)<sym> = t416;

    // 0x142afbef3: lea esi, [r12 + rcx]
    *(bytes<0>*)<sym> = t417;

    // 0x142afbefc: sub esi, eax
    *(bytes<0>*)<sym> = t418;

    // 0x142afbf0a: and ecx, r11d
    *(bytes<0>*)<sym> = t419;

    // 0x142afbf0d: and esi, r11d
    *(bytes<0>*)<sym> = t420;

    // 0x142afbf27: lea ebx, [rax + r13]
    *(bytes<0>*)<sym> = t421;

    // 0x142afbf2b: or r13d, eax
    *(bytes<0>*)<sym> = t422;

    // 0x142afbf30: cmp edx, ecx
    *(bytes<0>*)<sym> = t423;

    // 0x142afbf39: cmp esi, ecx
    *(bytes<0>*)<sym> = t424;

    // 0x142afbf3f: add ebx, edi
    *(bytes<0>*)<sym> = t425;

    // 0x142afbf43: sub ebx, r13d
    *(bytes<0>*)<sym> = t426;

    // 0x142afbf46: sub ebx, r8d
    *(bytes<0>*)<sym> = t427;

    // 0x142afbf53: and edx, r11d
    *(bytes<0>*)<sym> = t428;

    // 0x142afbf56: and r9d, r11d
    *(bytes<0>*)<sym> = t429;

    // 0x142afbf6c: cmp r10d, edx
    *(bytes<0>*)<sym> = t430;

    // 0x142afbf73: add eax, edi
    *(bytes<0>*)<sym> = t431;

    // 0x142afbf75: test eax, 0x3fffffff
    *(bytes<0>*)<sym> = t432;

    // 0x142afbf83: cmp r9d, edx
    *(bytes<0>*)<sym> = t433;

    // 0x142afbf89: add r13d, r8d
    *(bytes<0>*)<sym> = t434;

    // 0x142afbf8c: neg r13d
    *(bytes<0>*)<sym> = t435;

    // 0x142afbf8f: test r13d, 0x3fffffff
    *(bytes<0>*)<sym> = t436;

    // 0x142afbfb8: movzx eax, r15b
    *(bytes<0>*)<sym> = t437;
    *(bytes<0>*)<sym> = t438;

    // 0x142afbfda: mov qword ptr [rbp - 0x80], r13
    *(uint8_t*)0x7fff001fedb7 = t439;
    *(uint8_t*)0x7fff001fedb6 = t440;
    *(uint8_t*)0x7fff001fedb5 = t441;
    *(uint8_t*)0x7fff001fedb4 = t442;
    *(uint8_t*)0x7fff001fedb3 = t443;
    *(uint8_t*)0x7fff001fedb2 = t444;
    *(uint8_t*)0x7fff001fedb1 = t445;
    *(uint64_t*)0x7fff001fedb0 = v7341;

    // 0x142afc01c: or ebx, r9d
    *(bytes<0>*)<sym> = t446;

    // 0x142afc01f: cmp rsi, rdx
    *(bytes<0>*)<sym> = t447;

    // 0x142afc022: adc r15d, r9d
    *(bytes<0>*)<sym> = t448;

    // 0x142afc028: cmp rsi, rcx
    *(bytes<0>*)<sym> = t449;

    // 0x142afc02b: sbb r15d, ebx
    *(bytes<0>*)<sym> = t450;

    // 0x142afc06b: or ebx, r10d
    *(bytes<0>*)<sym> = t451;

    // 0x142afc06e: cmp rax, r9
    *(bytes<0>*)<sym> = t452;

    // 0x142afc071: adc r12d, r10d
    *(bytes<0>*)<sym> = t453;

    // 0x142afc077: cmp rax, r8
    *(bytes<0>*)<sym> = t454;

    // 0x142afc07a: sbb r12d, ebx
    *(bytes<0>*)<sym> = t455;

    // 0x142afc125: cmp edx, ecx
    *(bytes<0>*)<sym> = 0x3ffffffc;

    // 0x142afc143: mov qword ptr [rcx + r10], r11
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0x66;
    *(uint64_t*)0x7fff001ff008 = v7883;

    // 0x142afc147: cmp edx, r14d
    *(bytes<0>*)<sym> = 0x3ffffffc;

    // 0x142afc155: mov qword ptr [r12], r11
    *(uint8_t*)0x7fff001fee47 = t456;
    *(uint8_t*)0x7fff001fee46 = t457;
    *(uint8_t*)0x7fff001fee45 = t458;
    *(uint8_t*)0x7fff001fee44 = t459;
    *(uint8_t*)0x7fff001fee43 = t460;
    *(uint8_t*)0x7fff001fee42 = t461;
    *(uint8_t*)0x7fff001fee41 = t462;
    *(uint64_t*)0x7fff001fee40 = v7906;

    // 0x142afc15d: mov qword ptr [r12 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t463;
    *(uint8_t*)0x7fff001fee4e = t464;
    *(uint8_t*)0x7fff001fee4d = t465;
    *(uint8_t*)0x7fff001fee4c = t466;
    *(uint8_t*)0x7fff001fee4b = t467;
    *(uint8_t*)0x7fff001fee4a = t468;
    *(uint8_t*)0x7fff001fee49 = t469;
    *(uint64_t*)0x7fff001fee48 = v7919;

    // 0x142afc166: mov qword ptr [r12 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t470;
    *(uint8_t*)0x7fff001fee76 = t471;
    *(uint8_t*)0x7fff001fee75 = t472;
    *(uint8_t*)0x7fff001fee74 = t473;
    *(uint8_t*)0x7fff001fee73 = t474;
    *(uint8_t*)0x7fff001fee72 = t475;
    *(uint8_t*)0x7fff001fee71 = t476;
    *(uint64_t*)0x7fff001fee70 = v7932;

    // 0x142afc16f: mov qword ptr [r12 + 0x48], rcx
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v7945;

    // 0x142afc178: mov qword ptr [r12 + 0x50], rcx
    *(uint8_t*)0x7fff001fee97 = t477;
    *(uint8_t*)0x7fff001fee96 = t478;
    *(uint8_t*)0x7fff001fee95 = t479;
    *(uint8_t*)0x7fff001fee94 = t480;
    *(uint8_t*)0x7fff001fee93 = t481;
    *(uint8_t*)0x7fff001fee92 = t482;
    *(uint8_t*)0x7fff001fee91 = t483;
    *(uint64_t*)0x7fff001fee90 = v7958;

    // 0x142afc17d: mov qword ptr [r12 + 0xe8], rdi
    *(uint8_t*)0x7fff001fef2f = t484;
    *(uint8_t*)0x7fff001fef2e = t485;
    *(uint8_t*)0x7fff001fef2d = t486;
    *(uint8_t*)0x7fff001fef2c = t487;
    *(uint8_t*)0x7fff001fef2b = t488;
    *(uint8_t*)0x7fff001fef2a = t489;
    *(uint8_t*)0x7fff001fef29 = t490;
    *(uint64_t*)0x7fff001fef28 = v7699;

    // 0x142afc185: mov qword ptr [r12 + 0xf0], r9
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v7749;

    // 0x142afc18d: mov qword ptr [r12 + 0xf8], r8
    *(uint8_t*)0x7fff001fef3f = t491;
    *(uint8_t*)0x7fff001fef3e = t492;
    *(uint8_t*)0x7fff001fef3d = t493;
    *(uint8_t*)0x7fff001fef3c = t494;
    *(uint8_t*)0x7fff001fef3b = t495;
    *(uint8_t*)0x7fff001fef3a = t496;
    *(uint8_t*)0x7fff001fef39 = t497;
    *(uint64_t*)0x7fff001fef38 = v7777;

    // 0x142afc201: mov qword ptr [r12 + 0x100], rdx
    *(uint8_t*)0x7fff001fef47 = t498;
    *(uint8_t*)0x7fff001fef46 = t499;
    *(uint8_t*)0x7fff001fef45 = t500;
    *(uint8_t*)0x7fff001fef44 = t501;
    *(uint8_t*)0x7fff001fef43 = t502;
    *(uint8_t*)0x7fff001fef42 = t503;
    *(uint8_t*)0x7fff001fef41 = t504;
    *(uint64_t*)0x7fff001fef40 = v8145;

    // 0x142afc27a: mov qword ptr [r12 + 0x158], rdx
    *(uint8_t*)0x7fff001fef9f = t505;
    *(uint8_t*)0x7fff001fef9e = t506;
    *(uint8_t*)0x7fff001fef9d = t507;
    *(uint8_t*)0x7fff001fef9c = t508;
    *(uint8_t*)0x7fff001fef9b = t509;
    *(uint8_t*)0x7fff001fef9a = t510;
    *(uint8_t*)0x7fff001fef99 = t511;
    *(uint64_t*)0x7fff001fef98 = v8223;

    // 0x142afc2b6: mov qword ptr [r12 + 0x168], rdi
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = v8332;

    // 0x142afc2be: mov qword ptr [r12 + 0x160], rdx
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v8324;

    // 0x142afc314: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t512;
    *(uint8_t*)0x7fff001fefb6 = t513;
    *(uint8_t*)0x7fff001fefb5 = t514;
    *(uint8_t*)0x7fff001fefb4 = t515;
    *(uint8_t*)0x7fff001fefb3 = t516;
    *(uint8_t*)0x7fff001fefb2 = t517;
    *(uint8_t*)0x7fff001fefb1 = t518;
    *(uint64_t*)0x7fff001fefb0 = v8468;

    // 0x142afc355: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v8533;

    // 0x1403a5c82: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0x5c;
    *(uint64_t*)0x7fff001fee38 = 0x1403a5c87;

    // 0x1403a5c8f: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0x5c;
    *(uint64_t*)0x7fff001feff8 = 0x1403a5c93;

    // 0x140146674: push r15
    *(uint8_t*)0x7fff001feff7 = t519;
    *(uint8_t*)0x7fff001feff6 = t520;
    *(uint8_t*)0x7fff001feff5 = t521;
    *(uint8_t*)0x7fff001feff4 = t522;
    *(uint8_t*)0x7fff001feff3 = t523;
    *(uint8_t*)0x7fff001feff2 = t524;
    *(uint8_t*)0x7fff001feff1 = t525;
    *(uint64_t*)0x7fff001feff0 = v8824;

    // 0x140146676: push r14
    *(uint8_t*)0x7fff001fefef = t526;
    *(uint8_t*)0x7fff001fefee = t527;
    *(uint8_t*)0x7fff001fefed = t528;
    *(uint8_t*)0x7fff001fefec = t529;
    *(uint8_t*)0x7fff001fefeb = t530;
    *(uint8_t*)0x7fff001fefea = t531;
    *(uint8_t*)0x7fff001fefe9 = t532;
    *(uint64_t*)0x7fff001fefe8 = v8800;

    // 0x140146678: push r13
    *(uint8_t*)0x7fff001fefe7 = t533;
    *(uint8_t*)0x7fff001fefe6 = t534;
    *(uint8_t*)0x7fff001fefe5 = t535;
    *(uint8_t*)0x7fff001fefe4 = t536;
    *(uint8_t*)0x7fff001fefe3 = t537;
    *(uint8_t*)0x7fff001fefe2 = t538;
    *(uint8_t*)0x7fff001fefe1 = t539;
    *(uint64_t*)0x7fff001fefe0 = v8822;

    // 0x14014667a: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v8798;

    // 0x14014667c: push rsi
    *(uint8_t*)0x7fff001fefd7 = t540;
    *(uint8_t*)0x7fff001fefd6 = t541;
    *(uint8_t*)0x7fff001fefd5 = t542;
    *(uint8_t*)0x7fff001fefd4 = t543;
    *(uint8_t*)0x7fff001fefd3 = t544;
    *(uint8_t*)0x7fff001fefd2 = t545;
    *(uint8_t*)0x7fff001fefd1 = t546;
    *(uint64_t*)0x7fff001fefd0 = v8808;

    // 0x14014667d: push rdi
    *(uint8_t*)0x7fff001fefcf = t547;
    *(uint8_t*)0x7fff001fefce = t548;
    *(uint8_t*)0x7fff001fefcd = t549;
    *(uint8_t*)0x7fff001fefcc = t550;
    *(uint8_t*)0x7fff001fefcb = t551;
    *(uint8_t*)0x7fff001fefca = t552;
    *(uint8_t*)0x7fff001fefc9 = t553;
    *(uint64_t*)0x7fff001fefc8 = v8840;

    // 0x14014667e: push rbp
    *(uint8_t*)0x7fff001fefc7 = t554;
    *(uint8_t*)0x7fff001fefc6 = t555;
    *(uint8_t*)0x7fff001fefc5 = t556;
    *(uint8_t*)0x7fff001fefc4 = t557;
    *(uint8_t*)0x7fff001fefc3 = t558;
    *(uint8_t*)0x7fff001fefc2 = t559;
    *(uint8_t*)0x7fff001fefc1 = t560;
    *(uint64_t*)0x7fff001fefc0 = v8830;

    // 0x14014667f: push rbx
    *(uint8_t*)0x7fff001fefbf = t561;
    *(uint8_t*)0x7fff001fefbe = t562;
    *(uint8_t*)0x7fff001fefbd = t563;
    *(uint8_t*)0x7fff001fefbc = t564;
    *(uint8_t*)0x7fff001fefbb = t565;
    *(uint8_t*)0x7fff001fefba = t566;
    *(uint8_t*)0x7fff001fefb9 = t567;
    *(uint64_t*)0x7fff001fefb8 = v8838;

    // 0x1401466bd: movzx ebx, word ptr [rdi + 0x3e]
    *(bytes<0>*)<sym> = t568;
    *(bytes<0>*)<sym> = t569;

    // 0x1401466c1: imul ebp, r15d, 0x3f7e
    *(bytes<0>*)<sym> = t570;

    // 0x1401466ca: xor eax, ebx
    *(bytes<0>*)<sym> = t571;

    // 0x1401466cc: movzx eax, ax
    *(bytes<0>*)<sym> = t572;
    *(bytes<0>*)<sym> = t573;

    // 0x1401466cf: cmp eax, 0x9f12
    *(bytes<0>*)<sym> = t574;

    // 0x14014673f: imul ebp, r15d, 0xffffeb8d
    *(bytes<0>*)<sym> = t575;

    // 0x140146748: xor eax, ebx
    *(bytes<0>*)<sym> = t576;

    // 0x14014674a: movzx eax, ax
    *(bytes<0>*)<sym> = t577;
    *(bytes<0>*)<sym> = t578;

    // 0x14014674d: cmp eax, 0xe37d
    *(bytes<0>*)<sym> = t579;

    // 0x140146760: cmp eax, 0xfffe
    *(bytes<0>*)<sym> = 0xffff0002;

    // 0x140146767: cmp eax, 0xffff
    *(bytes<0>*)<sym> = 0xffff0001;

    // 0x140146780: movzx eax, cx
    *(bytes<0>*)<sym> = t580;
    *(bytes<0>*)<sym> = t581;

    // 0x140146786: cmp eax, 0xe37d
    *(bytes<0>*)<sym> = t582;

    // 0x1401467d4: call r10
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x1;
    *(uint8_t*)0x7fff001fef8b = 0x40;
    *(uint8_t*)0x7fff001fef8a = 0x14;
    *(uint8_t*)0x7fff001fef89 = 0x67;
    *(uint64_t*)0x7fff001fef88 = 0x1401467d7;

    // 0xacb141101a6bb9d4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t583;
    *(uint8_t*)0x0 = t583;

    // 0xacb141101a6bb9d6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t584;
    *(uint8_t*)0x0 = t584;

    // 0xacb141101a6bb9d8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t585;
    *(uint8_t*)0x0 = t585;

    // 0xacb141101a6bb9da: add byte ptr [rax], al
    *(uint8_t*)0x0 = t586;
    *(uint8_t*)0x0 = t586;

    // 0xacb141101a6bb9dc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t587;
    *(uint8_t*)0x0 = t587;

    // 0xacb141101a6bb9de: add byte ptr [rax], al
    *(uint8_t*)0x0 = t588;
    *(uint8_t*)0x0 = t588;

    // 0xacb141101a6bb9e0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t589;
    *(uint8_t*)0x0 = t589;

    // 0xacb141101a6bb9e2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t590;
    *(uint8_t*)0x0 = t590;

    // 0xacb141101a6bb9e4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t591;
    *(uint8_t*)0x0 = t591;

    // 0xacb141101a6bb9e6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t592;
    *(uint8_t*)0x0 = t592;

    // 0xacb141101a6bb9e8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t593;
    *(uint8_t*)0x0 = t593;

    // 0xacb141101a6bb9ea: add byte ptr [rax], al
    *(uint8_t*)0x0 = t594;
    *(uint8_t*)0x0 = t594;

    // 0xacb141101a6bb9ec: add byte ptr [rax], al
    *(uint8_t*)0x0 = t595;
    *(uint8_t*)0x0 = t595;

    // 0xacb141101a6bb9ee: add byte ptr [rax], al
    *(uint8_t*)0x0 = t596;
    *(uint8_t*)0x0 = t596;

    // 0xacb141101a6bb9f0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t597;
    *(uint8_t*)0x0 = t597;

    // 0xacb141101a6bb9f2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t598;
    *(uint8_t*)0x0 = t598;

    // 0xacb141101a6bb9f4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t599;
    *(uint8_t*)0x0 = t599;

    // 0xacb141101a6bb9f6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t600;
    *(uint8_t*)0x0 = t600;

    // 0xacb141101a6bb9f8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t601;
    *(uint8_t*)0x0 = t601;

    // 0xacb141101a6bb9fa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t602;
    *(uint8_t*)0x0 = t602;

    // 0xacb141101a6bb9fc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t603;
    *(uint8_t*)0x0 = t603;

    // 0xacb141101a6bb9fe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t604;
    *(uint8_t*)0x0 = t604;

    // 0xacb141101a6bba00: add byte ptr [rax], al
    *(uint8_t*)0x0 = t605;
    *(uint8_t*)0x0 = t605;

    // 0xacb141101a6bba02: add byte ptr [rax], al
    *(uint8_t*)0x0 = t606;
    *(uint8_t*)0x0 = t606;

    // 0xacb141101a6bba04: add byte ptr [rax], al
    *(uint8_t*)0x0 = t607;
    *(uint8_t*)0x0 = t607;

    // 0xacb141101a6bba06: add byte ptr [rax], al
    *(uint8_t*)0x0 = t608;
    *(uint8_t*)0x0 = t608;

    // 0xacb141101a6bba08: add byte ptr [rax], al
    *(uint8_t*)0x0 = t609;
    *(uint8_t*)0x0 = t609;

    // 0xacb141101a6bba0a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t610;
    *(uint8_t*)0x0 = t610;

    // 0xacb141101a6bba0c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t611;
    *(uint8_t*)0x0 = t611;

    // 0xacb141101a6bba0e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t612;
    *(uint8_t*)0x0 = t612;

    // 0xacb141101a6bba10: add byte ptr [rax], al
    *(uint8_t*)0x0 = t613;
    *(uint8_t*)0x0 = t613;

    // 0xacb141101a6bba12: add byte ptr [rax], al
    *(uint8_t*)0x0 = t614;
    *(uint8_t*)0x0 = t614;

    // 0xacb141101a6bba14: add byte ptr [rax], al
    *(uint8_t*)0x0 = t615;
    *(uint8_t*)0x0 = t615;

    // 0xacb141101a6bba16: add byte ptr [rax], al
    *(uint8_t*)0x0 = t616;
    *(uint8_t*)0x0 = t616;

    // 0xacb141101a6bba18: add byte ptr [rax], al
    *(uint8_t*)0x0 = t617;
    *(uint8_t*)0x0 = t617;

    // 0xacb141101a6bba1a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t618;
    *(uint8_t*)0x0 = t618;

    // 0xacb141101a6bba1c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t619;
    *(uint8_t*)0x0 = t619;

    // 0xacb141101a6bba1e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t620;
    *(uint8_t*)0x0 = t620;

    // 0xacb141101a6bba20: add byte ptr [rax], al
    *(uint8_t*)0x0 = t621;
    *(uint8_t*)0x0 = t621;

    // 0xacb141101a6bba22: add byte ptr [rax], al
    *(uint8_t*)0x0 = t622;
    *(uint8_t*)0x0 = t622;

    // 0xacb141101a6bba24: add byte ptr [rax], al
    *(uint8_t*)0x0 = t623;
    *(uint8_t*)0x0 = t623;

    // 0xacb141101a6bba26: add byte ptr [rax], al
    *(uint8_t*)0x0 = t624;
    *(uint8_t*)0x0 = t624;

    // 0xacb141101a6bba28: add byte ptr [rax], al
    *(uint8_t*)0x0 = t625;
    *(uint8_t*)0x0 = t625;
```
