# Devirtualized pseudocode — chain driver_1403bd776

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403bd776` |
| seed | `0xf5fced247dd453e1` |
| insns_emulated | `3551` |
| expected_insns | `1036` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xc7ac146427048ae3` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1038 |
| raw mem_writes | 6043 |
| stmts after lifting | 2371 |
| constant-only writes before fold | 1439 |
| constant-only writes after fold  | 1439 |
| byte-stores coalesced | 124 |
| stmts killed by DCE | 841 |
| CSE duplicate RHS avoided | 56 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.94 |

## Final register state (meta.final_regs)

```
   rax = 0xc7ac146427047829
   rcx = 0x0
   rdx = 0x0
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001feed8
   rip = 0xc7ac146427048ae5
```

## CSE common sub-expressions

```
    t1 = zext<?>(v4067)
    t2 = zext<?>(v4076)
    t3 = zext<?>(v4245)
    t4 = zext<?>(v6483)
    t5 = zext<?>(v6486)
    t6 = zext<?>(v6496)
    t7 = zext<?>(v6499)
    t8 = zext<?>(v6507)
    t9 = zext<?>(v6516)
   t10 = zext<?>(v6525)
   t11 = zext<?>(v6533)
   t12 = zext<?>(v6542)
   t13 = zext<?>(v6551)
   t14 = zext<?>(v6560)
   t15 = (v6568 >> 0x1f)
   t16 = zext<?>(v6577)
   t17 = zext<?>(v6580)
   t18 = (v6588 >> 0x1e)
   t19 = zext<?>(v6597)
   t20 = concat(0x0, (((~(v6614) & ~(v6618)) == 1) ? 0x1 : 0x0))
   t21 = zext<?>(v6630)
   t22 = zext<?>(v6641)
   t23 = zext<?>(v6650)
   t24 = (v6651 << 0x1f)
   t25 = (v6561 | v6661)
   t26 = zext<?>(v6675)
   t27 = zext<?>(v6683)
   t28 = (v6693 >> 0x3e)
   t29 = (v6691 >> 0x3d)
   t30 = concat(extract<63:8>(v6676), (((~(v6711) & ~(v6715)) == 1) ? 0x1 : 0x0))
   t31 = zext<?>(v6719)
   t32 = zext<?>(v6727)
   t33 = concat(extract<63:8>(v6728), ((v6741 == 1) ? 0x1 : 0x0))
   t34 = concat(0x0, ((((~(v6614) & ~(v6618)) == 1) ? 0x1 : 0x0) & ((v6741 == 1) ? 0x1 : 0x0)))
   t35 = concat(0x0, (((((~(v6614) & ~(v6618)) == 1) ? 0x1 : 0x0) & ((v6741 == 1) ? 0x1 : 0x0)) | (((~(v6711) & ~(v6715)) == 1) ? 0x1 : 0x0)))
   t36 = concat(0x0, ((((((~(v6614) & ~(v6618)) == 1) ? 0x1 : 0x0) & ((v6741 == 1) ? 0x1 : 0x0)) | (((~(v6711) & ~(v6715)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v6702)))
   t37 = concat(extract<63:8>(v6695), (extract<7:0>(v6695) + zext<?>(v6769)))
   t38 = concat(extract<63:8>(v6695), ((extract<7:0>(v6695) + zext<?>(v6769)) - ((((((~(v6614) & ~(v6618)) == 1) ? 0x1 : 0x0) & ((v6741 == 1) ? 0x1 : 0x0)) | (((~(v6711) & ~(v6715)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v6702))))
   t39 = (v6791 & v6668)
   t40 = concat(extract<63:8>(v6695), (((extract<7:0>(v6695) + zext<?>(v6769)) - ((((((~(v6614) & ~(v6618)) == 1) ? 0x1 : 0x0) & ((v6741 == 1) ? 0x1 : 0x0)) | (((~(v6711) & ~(v6715)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v6702))) + 0x1))
   t41 = zext<?>(v6808)
   t42 = (v6809 << 0x3e)
   t43 = (v6793 | v6811)
   t44 = -(v6818)
   t45 = (v6818 + v6855)
   t46 = (v6861 - v6859)
   t47 = (v6855 + v6873)
   t48 = (v6847 - v6877)
   t49 = (v6893 - v6859)
   t50 = (v6895 - v6873)
   t51 = (v6873 + v6859)
   t52 = (v6885 - v6921)
   t53 = (v6911 + v6921)
   t54 = (v6933 + v6959)
   t55 = (v6990 - v6992)
   t56 = concat(extract<63:8>(v6963), 0x0)
   t57 = concat(extract<63:8>(v6676), 0x1)
   t58 = concat(extract<63:8>(v6676), 0x0)
   t59 = (v7084 * v6988)
   t60 = (v7080 + v6992)
   t61 = (v7115 - v7090)
   t62 = (v7125 + v7100)
   t63 = (v7086 - v7090)
   t64 = (v7133 - v7151)
   t65 = (v7163 + v7155)
   t66 = (v7151 + v7090)
   t67 = (v7173 + v7183)
   t68 = (v7278 - v6818)
   t69 = (v7288 + v6818)
   t70 = (v7320 - v7313)
   t71 = (v7330 + v7322)
   t72 = (v7342 - v7340)
   t73 = (v7340 + v7352)
   t74 = (v7369 - v7376)
   t75 = (v7403 + v7395)
   t76 = (v7494 - v7481)
   t77 = (v7510 + v7502)
   t78 = (v7481 + v7313)
   t79 = (v7528 + v7520)
   t80 = (v7530 + v7540)
   t81 = (v7764 + v7435)
   t82 = -(v7766)
   t83 = (v7788 - v7790)
   t84 = (v7792 - v7435)
   t85 = (v7800 - v7784)
   t86 = (v7820 + v7818)
   t87 = (v7435 + v7790)
   t88 = (v7834 + v7816)
   t89 = (v7842 + v7830)
   t90 = (v8303 * v8301)
   t91 = (v8309 >> 0x20)
   t92 = (v8318 >> 0x3c)
   t93 = (v8311 >> (zext<64>(extract<7:0>(v8320)) & 0x3f))
   t94 = (v8327 ^ v8305)
   t95 = (v8334 * v8301)
   t96 = (v8341 ^ v8295)
   t97 = (v8352 * v8345)
   t98 = (v8358 ^ v8354)
   t99 = (v8360 * v8293)
  t100 = (v8371 * v8345)
  t101 = -(v8373)
  t102 = (v8389 * v8345)
  t103 = -(v8391)
  t104 = (v8407 * v8345)
  t105 = (v8413 ^ v8295)
  t106 = (v8415 ^ v8409)
  t107 = (v8297 * v8345)
  t108 = (v8449 - v8445)
  t109 = extract<63:56>(v2048)
  t110 = extract<55:48>(v2048)
  t111 = extract<47:40>(v2048)
  t112 = extract<39:32>(v2048)
  t113 = extract<31:24>(v2048)
  t114 = extract<23:16>(v2048)
  t115 = extract<15:8>(v2048)
  t116 = extract<63:56>(v2050)
  t117 = extract<55:48>(v2050)
  t118 = extract<47:40>(v2050)
  t119 = extract<39:32>(v2050)
  t120 = extract<31:24>(v2050)
  t121 = extract<23:16>(v2050)
  t122 = extract<15:8>(v2050)
  t123 = extract<63:56>(v2054)
  t124 = extract<55:48>(v2054)
  t125 = extract<47:40>(v2054)
  t126 = extract<39:32>(v2054)
  t127 = extract<31:24>(v2054)
  t128 = extract<23:16>(v2054)
  t129 = extract<15:8>(v2054)
  t130 = extract<63:56>(v2058)
  t131 = extract<55:48>(v2058)
  t132 = extract<47:40>(v2058)
  t133 = extract<39:32>(v2058)
  t134 = extract<31:24>(v2058)
  t135 = extract<23:16>(v2058)
  t136 = extract<15:8>(v2058)
  t137 = extract<63:56>(v2056)
  t138 = extract<55:48>(v2056)
  t139 = extract<47:40>(v2056)
  t140 = extract<39:32>(v2056)
  t141 = extract<31:24>(v2056)
  t142 = extract<23:16>(v2056)
  t143 = extract<15:8>(v2056)
  t144 = extract<63:56>(v2051)
  t145 = extract<55:48>(v2051)
  t146 = extract<47:40>(v2051)
  t147 = extract<39:32>(v2051)
  t148 = extract<31:24>(v2051)
  t149 = extract<23:16>(v2051)
  t150 = extract<15:8>(v2051)
  t151 = extract<63:56>(v2053)
  t152 = extract<55:48>(v2053)
  t153 = extract<47:40>(v2053)
  t154 = extract<39:32>(v2053)
  t155 = extract<31:24>(v2053)
  t156 = extract<23:16>(v2053)
  t157 = extract<15:8>(v2053)
  t158 = extract<63:56>(v2055)
  t159 = extract<55:48>(v2055)
  t160 = extract<47:40>(v2055)
  t161 = extract<39:32>(v2055)
  t162 = extract<31:24>(v2055)
  t163 = extract<23:16>(v2055)
  t164 = extract<15:8>(v2055)
  t165 = extract<63:56>(v2057)
  t166 = extract<55:48>(v2057)
  t167 = extract<47:40>(v2057)
  t168 = extract<39:32>(v2057)
  t169 = extract<31:24>(v2057)
  t170 = extract<23:16>(v2057)
  t171 = extract<15:8>(v2057)
  t172 = extract<63:56>(v2403)
  t173 = extract<55:48>(v2403)
  t174 = extract<47:40>(v2403)
  t175 = extract<39:32>(v2403)
  t176 = extract<31:24>(v2403)
  t177 = extract<23:16>(v2403)
  t178 = extract<15:8>(v2403)
  t179 = extract<63:56>(v2059)
  t180 = extract<55:48>(v2059)
  t181 = extract<47:40>(v2059)
  t182 = extract<39:32>(v2059)
  t183 = extract<31:24>(v2059)
  t184 = extract<23:16>(v2059)
  t185 = extract<15:8>(v2059)
  t186 = extract<63:56>(v2049)
  t187 = extract<55:48>(v2049)
  t188 = extract<47:40>(v2049)
  t189 = extract<39:32>(v2049)
  t190 = extract<31:24>(v2049)
  t191 = extract<23:16>(v2049)
  t192 = extract<15:8>(v2049)
  t193 = extract<63:56>(v3079)
  t194 = extract<55:48>(v3079)
  t195 = extract<47:40>(v3079)
  t196 = extract<39:32>(v3079)
  t197 = extract<31:24>(v3079)
  t198 = extract<23:16>(v3079)
  t199 = extract<15:8>(v3079)
  t200 = extract<63:56>(v3092)
  t201 = extract<55:48>(v3092)
  t202 = extract<47:40>(v3092)
  t203 = extract<39:32>(v3092)
  t204 = extract<31:24>(v3092)
  t205 = extract<23:16>(v3092)
  t206 = extract<15:8>(v3092)
  t207 = extract<63:56>(v3105)
  t208 = extract<55:48>(v3105)
  t209 = extract<47:40>(v3105)
  t210 = extract<39:32>(v3105)
  t211 = extract<31:24>(v3105)
  t212 = extract<23:16>(v3105)
  t213 = extract<15:8>(v3105)
  t214 = extract<63:56>(v3118)
  t215 = extract<55:48>(v3118)
  t216 = extract<47:40>(v3118)
  t217 = extract<39:32>(v3118)
  t218 = extract<31:24>(v3118)
  t219 = extract<23:16>(v3118)
  t220 = extract<15:8>(v3118)
  t221 = extract<63:56>(v3133)
  t222 = extract<55:48>(v3133)
  t223 = extract<47:40>(v3133)
  t224 = extract<39:32>(v3133)
  t225 = extract<31:24>(v3133)
  t226 = extract<23:16>(v3133)
  t227 = extract<15:8>(v3133)
  t228 = extract<63:56>(v3161)
  t229 = extract<55:48>(v3161)
  t230 = extract<47:40>(v3161)
  t231 = extract<39:32>(v3161)
  t232 = extract<31:24>(v3161)
  t233 = extract<23:16>(v3161)
  t234 = extract<15:8>(v3161)
  t235 = extract<63:56>(v3174)
  t236 = extract<55:48>(v3174)
  t237 = extract<47:40>(v3174)
  t238 = extract<39:32>(v3174)
  t239 = extract<31:24>(v3174)
  t240 = extract<23:16>(v3174)
  t241 = extract<15:8>(v3174)
  t242 = extract<63:56>(v3187)
  t243 = extract<55:48>(v3187)
  t244 = extract<47:40>(v3187)
  t245 = extract<39:32>(v3187)
  t246 = extract<31:24>(v3187)
  t247 = extract<23:16>(v3187)
  t248 = extract<15:8>(v3187)
  t249 = extract<63:56>(v3159)
  t250 = extract<55:48>(v3159)
  t251 = extract<47:40>(v3159)
  t252 = extract<39:32>(v3159)
  t253 = extract<31:24>(v3159)
  t254 = extract<23:16>(v3159)
  t255 = extract<15:8>(v3159)
  t256 = (extract<31:0>(v4065) - 0x8c9faf80)
  t257 = (v4067 + 0x83ac2cf8)
  t258 = extract<31:0>((0x7c53d308 + (v4058 + v4085)))
  t259 = extract<31:24>((0x7c53d308 + (v4058 + v4085)))
  t260 = extract<23:16>((0x7c53d308 + (v4058 + v4085)))
  t261 = extract<15:8>((0x7c53d308 + (v4058 + v4085)))
  t262 = extract<7:0>((0x7c53d308 + (v4058 + v4085)))
  t263 = extract<31:0>(v6481)
  t264 = (v6483 & 0x7fffffff)
  t265 = (v6496 & 0x12412ffe)
  t266 = (v6499 + v6499)
  t267 = (0x12412ffe + extract<31:0>(v6481))
  t268 = (v6516 & 0x7fffffff)
  t269 = -(v6507)
  t270 = (v6533 + extract<31:0>(v6481))
  t271 = (v6542 + 0x12412ffe)
  t272 = (v6551 & 0x7fffffff)
  t273 = extract<31:0>(v6570)
  t274 = (v6577 & 0x7fffffff)
  t275 = (extract<31:0>(v6590) & 0x6ed993c8)
  t276 = (v6560 - v6525)
  t277 = (v6525 - v6486)
  t278 = ((extract<31:0>(v6570) + 0x776cc9e4) + zext<?>(v6624))
  t279 = (v6630 - v6597)
  t280 = (v6641 - extract<31:0>(v6620))
  t281 = (v6650 & 0x7fffffff)
  t282 = (v6630 & 0x7fffffff)
  t283 = (v6675 - v6683)
  t284 = (v6597 | extract<31:0>(v6620))
  t285 = -(v6719)
  t286 = (v6727 & 0x7fffffff)
  t287 = (v6683 - v6580)
  t288 = (((extract<7:0>(v6695) + zext<?>(v6769)) - ((((((~(v6614) & ~(v6618)) == 1) ? 0x1 : 0x0) & ((v6741 == 1) ? 0x1 : 0x0)) | (((~(v6711) & ~(v6715)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v6702))) + 0x1)
  t289 = zext<?>(v6807)
  t290 = extract<63:56>(v6971)
  t291 = extract<55:48>(v6971)
  t292 = extract<47:40>(v6971)
  t293 = extract<39:32>(v6971)
  t294 = extract<31:24>(v6971)
  t295 = extract<23:16>(v6971)
  t296 = extract<15:8>(v6971)
  t297 = extract<63:56>(v7187)
  t298 = extract<55:48>(v7187)
  t299 = extract<47:40>(v7187)
  t300 = extract<39:32>(v7187)
  t301 = extract<31:24>(v7187)
  t302 = extract<23:16>(v7187)
  t303 = extract<15:8>(v7187)
  t304 = extract<63:56>(v7292)
  t305 = extract<55:48>(v7292)
  t306 = extract<47:40>(v7292)
  t307 = extract<39:32>(v7292)
  t308 = extract<31:24>(v7292)
  t309 = extract<23:16>(v7292)
  t310 = extract<15:8>(v7292)
  t311 = extract<63:56>(v7352)
  t312 = extract<55:48>(v7352)
  t313 = extract<47:40>(v7352)
  t314 = extract<39:32>(v7352)
  t315 = extract<31:24>(v7352)
  t316 = extract<23:16>(v7352)
  t317 = extract<15:8>(v7352)
  t318 = extract<63:56>(v7376)
  t319 = extract<55:48>(v7376)
  t320 = extract<47:40>(v7376)
  t321 = extract<39:32>(v7376)
  t322 = extract<31:24>(v7376)
  t323 = extract<23:16>(v7376)
  t324 = extract<15:8>(v7376)
  t325 = extract<63:56>(v7544)
  t326 = extract<55:48>(v7544)
  t327 = extract<47:40>(v7544)
  t328 = extract<39:32>(v7544)
  t329 = extract<31:24>(v7544)
  t330 = extract<23:16>(v7544)
  t331 = extract<15:8>(v7544)
  t332 = extract<63:56>(v7749)
  t333 = extract<55:48>(v7749)
  t334 = extract<47:40>(v7749)
  t335 = extract<39:32>(v7749)
  t336 = extract<31:24>(v7749)
  t337 = extract<23:16>(v7749)
  t338 = extract<15:8>(v7749)
  t339 = extract<63:56>(v7850)
  t340 = extract<55:48>(v7850)
  t341 = extract<47:40>(v7850)
  t342 = extract<39:32>(v7850)
  t343 = extract<31:24>(v7850)
  t344 = extract<23:16>(v7850)
  t345 = extract<15:8>(v7850)
  t346 = extract<63:56>(v8130)
  t347 = extract<55:48>(v8130)
  t348 = extract<47:40>(v8130)
  t349 = extract<39:32>(v8130)
  t350 = extract<31:24>(v8130)
  t351 = extract<23:16>(v8130)
  t352 = extract<15:8>(v8130)
  t353 = extract<63:56>(v8106)
  t354 = extract<55:48>(v8106)
  t355 = extract<47:40>(v8106)
  t356 = extract<39:32>(v8106)
  t357 = extract<31:24>(v8106)
  t358 = extract<23:16>(v8106)
  t359 = extract<15:8>(v8106)
  t360 = extract<63:56>(v8128)
  t361 = extract<55:48>(v8128)
  t362 = extract<47:40>(v8128)
  t363 = extract<39:32>(v8128)
  t364 = extract<31:24>(v8128)
  t365 = extract<23:16>(v8128)
  t366 = extract<15:8>(v8128)
  t367 = extract<63:56>(v8114)
  t368 = extract<55:48>(v8114)
  t369 = extract<47:40>(v8114)
  t370 = extract<39:32>(v8114)
  t371 = extract<31:24>(v8114)
  t372 = extract<23:16>(v8114)
  t373 = extract<15:8>(v8114)
  t374 = extract<63:56>(v8146)
  t375 = extract<55:48>(v8146)
  t376 = extract<47:40>(v8146)
  t377 = extract<39:32>(v8146)
  t378 = extract<31:24>(v8146)
  t379 = extract<23:16>(v8146)
  t380 = extract<15:8>(v8146)
  t381 = extract<63:56>(v8136)
  t382 = extract<55:48>(v8136)
  t383 = extract<47:40>(v8136)
  t384 = extract<39:32>(v8136)
  t385 = extract<31:24>(v8136)
  t386 = extract<23:16>(v8136)
  t387 = extract<15:8>(v8136)
  t388 = extract<63:56>(v8144)
  t389 = extract<55:48>(v8144)
  t390 = extract<47:40>(v8144)
  t391 = extract<39:32>(v8144)
  t392 = extract<31:24>(v8144)
  t393 = extract<23:16>(v8144)
  t394 = extract<15:8>(v8144)
  t395 = extract<63:56>(v8150)
  t396 = extract<55:48>(v8150)
  t397 = extract<47:40>(v8150)
  t398 = extract<39:32>(v8150)
  t399 = extract<31:24>(v8150)
  t400 = extract<23:16>(v8150)
  t401 = extract<15:8>(v8150)
  t402 = extract<7:0>(v8451)
  t403 = (0x2 * extract<7:0>(v8451))
  t404 = (0x3 * extract<7:0>(v8451))
  t405 = (0x4 * extract<7:0>(v8451))
  t406 = (0x5 * extract<7:0>(v8451))
  t407 = (0x6 * extract<7:0>(v8451))
  t408 = (0x7 * extract<7:0>(v8451))
  t409 = (0x8 * extract<7:0>(v8451))
  t410 = (0x9 * extract<7:0>(v8451))
  t411 = (0xa * extract<7:0>(v8451))
  t412 = (0xb * extract<7:0>(v8451))
  t413 = (0xc * extract<7:0>(v8451))
  t414 = (0xd * extract<7:0>(v8451))
  t415 = (0xe * extract<7:0>(v8451))
  t416 = (0xf * extract<7:0>(v8451))
  t417 = (0x10 * extract<7:0>(v8451))
  t418 = (0x11 * extract<7:0>(v8451))
  t419 = (0x12 * extract<7:0>(v8451))
  t420 = (0x13 * extract<7:0>(v8451))
  t421 = (0x14 * extract<7:0>(v8451))
  t422 = (0x15 * extract<7:0>(v8451))
  t423 = (0x16 * extract<7:0>(v8451))
  t424 = (0x17 * extract<7:0>(v8451))
  t425 = (0x18 * extract<7:0>(v8451))
  t426 = (0x19 * extract<7:0>(v8451))
  t427 = (0x1a * extract<7:0>(v8451))
  t428 = (0x1b * extract<7:0>(v8451))
  t429 = (0x1c * extract<7:0>(v8451))
  t430 = (0x1d * extract<7:0>(v8451))
  t431 = (0x1e * extract<7:0>(v8451))
  t432 = (0x1f * extract<7:0>(v8451))
  t433 = (0x20 * extract<7:0>(v8451))
  t434 = (0x21 * extract<7:0>(v8451))
  t435 = (0x22 * extract<7:0>(v8451))
  t436 = (0x23 * extract<7:0>(v8451))
  t437 = (0x24 * extract<7:0>(v8451))
  t438 = (0x25 * extract<7:0>(v8451))
  t439 = (0x26 * extract<7:0>(v8451))
  t440 = (0x27 * extract<7:0>(v8451))
  t441 = (0x28 * extract<7:0>(v8451))
  t442 = (0x29 * extract<7:0>(v8451))
  t443 = (0x2a * extract<7:0>(v8451))
  t444 = (0x2b * extract<7:0>(v8451))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14229631e: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140bc1958: mov rbp, rsp
    rbp = v2770;

    // 0x140bc1962: mov r11, qword ptr [r12 + 0xc0]
    r11 = v2390;

    // 0x140bc196a: mov r10, r12
    r10 = v2673;

    // 0x140bc196d: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x140bc1989: mov rax, rcx
    rax = v2807;

    // 0x140bc19ca: mov r8, rdx
    r8 = v2884;

    // 0x140bc1a03: imul rdi, r12
    rdi = v2829;

    // 0x140bc1a3c: mov r13, r11
    r13 = v2792;

    // 0x140bc1a4d: mov rax, qword ptr [r10]
    rax = v2710;

    // 0x140bc1a57: imul r9, rdx
    r9 = v3006;

    // 0x140bc1a5e: mov rax, qword ptr [r10 + 8]
    rax = v2048;

    // 0x140bc1a69: mov rax, qword ptr [r10 + 0x30]
    rax = v2050;

    // 0x140bc1a74: mov rax, qword ptr [r10 + 0x50]
    rax = v2054;

    // 0x140bc1a7f: mov rax, qword ptr [r10 + 0x88]
    rax = v2058;

    // 0x140bc1a8a: mov r9, qword ptr [r10 + 0xa8]
    r9 = v2315;

    // 0x140bc1a91: mov rax, qword ptr [r10 + 0xe8]
    rax = v2051;

    // 0x140bc1a9f: mov rax, qword ptr [r10 + 0xf0]
    rax = v2406;

    // 0x140bc1aaa: mov r8, qword ptr [r10 + 0x100]
    r8 = v2055;

    // 0x140bc1ab1: mov rax, qword ptr [r10 + 0x150]
    rax = v2403;

    // 0x140bc1abf: mov rax, qword ptr [r10 + 0x158]
    rax = v2059;

    // 0x140bc1acd: mov rax, qword ptr [r10 + 0x170]
    rax = v2049;

    // 0x140bc1af7: mov rdi, rcx
    rdi = v2807;

    // 0x140bc1afd: mov r11, rdi
    r11 = v3226;

    // 0x140bc1b10: imul rbx, r12
    rbx = v3246;

    // 0x140bc1b3a: imul r14, rdx
    r14 = v3285;

    // 0x140bc1b5c: mov rsi, rdi
    rsi = v3226;

    // 0x140bc1b6f: imul r11, r12
    r11 = v3355;

    // 0x140bc1b9d: imul rbx, rdx
    rbx = v3394;

    // 0x140bc1bd5: mov r11, rsi
    r11 = v3480;

    // 0x140bc1bd8: imul r11, rdx
    r11 = v3488;

    // 0x140bc1c12: mov r8, r9
    r8 = v3131;

    // 0x140bc1c42: imul r11, qword ptr [rbp - 0x10]
    r11 = v3576;

    // 0x140bc1c4a: mov rbx, r13
    rbx = v3022;

    // 0x140bc1c66: mov r9, qword ptr [rbp - 0x28]
    r9 = v2884;

    // 0x140bc1c6a: imul r14, r9
    r14 = v3625;

    // 0x140bc1c81: mov r13, qword ptr [rbp - 0x78]
    r13 = v3146;

    // 0x140bc1c85: mov r11, r13
    r11 = v3690;

    // 0x140bc1c98: imul rbx, r9
    rbx = v3704;

    // 0x140bc1c9f: mov r9, rdx
    r9 = v2977;

    // 0x140bc1ca9: add rbx, rsi
    rbx = v3726;

    // 0x140bc1cac: imul r8, rdx
    r8 = v3682;

    // 0x140bc1cd1: imul rcx, r12
    rcx = v3780;

    // 0x140bc1cf5: mov rdx, qword ptr [rbp - 0x20]
    rdx = v3131;

    // 0x140bc1cff: imul rsi, r9
    rsi = v3819;

    // 0x140bc1d69: mov r10, r13
    r10 = v3690;

    // 0x140bc1d6c: mov rdi, r13
    rdi = v3690;

    // 0x140bc1d6f: xor rdi, rsi
    rdi = v3952;

    // 0x140bc1d76: mov rcx, rdi
    rcx = v3965;

    // 0x140bc1d7d: mov rdx, rdi
    rdx = v3965;

    // 0x140bc1d91: mov rax, r13
    rax = v3690;

    // 0x140bc1d94: xor rax, r8
    rax = v3994;

    // 0x140bc1d9b: mov rcx, rax
    rcx = v4005;

    // 0x140bc1da2: mov r13, rax
    r13 = v4005;

    // 0x140bc1dc3: mov rdi, qword ptr [rbp - 0x88]
    rdi = v3174;

    // 0x140bc1dca: sub edi, esi
    rdi = t1;

    // 0x140bc1dcc: add edi, 0x83ac2cf8
    rdi = t2;

    // 0x140bc1dd2: imul edi, r9d
    rdi = t2;

    // 0x140bc1dd6: mov r15, r9
    r15 = v3724;

    // 0x140bc1dd9: imul r12, qword ptr [rbp - 0x10]
    r12 = v3896;

    // 0x140bc1de1: mov r9, rdx
    r9 = v4041;

    // 0x140bc1e07: mov rax, r10
    rax = v3954;

    // 0x140bc1e0a: xor rax, r8
    rax = v4133;

    // 0x140bc1e11: mov rcx, rax
    rcx = v4144;

    // 0x140bc1e18: mov r13, rax
    r13 = v4144;

    // 0x140bc1e4c: or rax, rdx
    rax = v4113;

    // 0x140bc1e4f: lea eax, [rsi + rdi + 0x7c53d308]
    rax = t3;

    // 0x140bc1e64: mov rsi, r10
    rsi = v3954;

    // 0x140bc1e67: xor rsi, rdx
    rsi = v4250;

    // 0x140bc1e6e: mov rcx, rsi
    rcx = v4261;

    // 0x140bc1e75: mov rdi, rsi
    rdi = v4261;

    // 0x140bc1ebb: mov rcx, rax
    rcx = v4351;

    // 0x140bc1ed6: imul rbx, rcx
    rbx = v3944;

    // 0x140bc1edd: mov r13, qword ptr [rbp - 0x28]
    r13 = v2884;

    // 0x140bc1ee1: imul rax, r13
    rax = v4401;

    // 0x140bc1eef: mov rbx, qword ptr [rbp - 0x60]
    rbx = v2796;

    // 0x140bc1f10: mov rdi, r15
    rdi = v4089;

    // 0x140bc1f17: imul rdx, r15
    rdx = v4444;

    // 0x140bc1f4c: mov r15, qword ptr [rbp - 0x10]
    r15 = v2916;

    // 0x140bc1f50: imul rcx, r15
    rcx = v4532;

    // 0x140bc1f74: imul rdx, r13
    rdx = v4573;

    // 0x140bc1fac: imul rsi, rdi
    rsi = v4612;

    // 0x140bc1fc1: mov rax, r10
    rax = v3954;

    // 0x140bc1fc4: xor rax, rdi
    rax = v4669;

    // 0x140bc1fcb: mov rcx, rax
    rcx = v4680;

    // 0x140bc1fd2: mov rdx, rax
    rdx = v4680;

    // 0x140bc1fd9: shr rdx, cl
    rdx = v4695;

    // 0x140bc1fdf: mov r9, rdx
    r9 = v4709;

    // 0x140bc1fec: mov rdx, r10
    rdx = v3954;

    // 0x140bc1fef: xor rdx, rax
    rdx = v4718;

    // 0x140bc1ff6: mov rcx, rdx
    rcx = v4729;

    // 0x140bc1ffd: mov rsi, rdx
    rsi = v4729;

    // 0x140bc201c: mov rdx, r10
    rdx = v3954;

    // 0x140bc201f: xor rdx, rax
    rdx = v4773;

    // 0x140bc2026: mov rcx, rdx
    rcx = v4784;

    // 0x140bc202d: mov rdi, rdx
    rdi = v4784;

    // 0x140bc2058: mov rdx, r10
    rdx = v3954;

    // 0x140bc205b: xor rdx, rax
    rdx = v4840;

    // 0x140bc2062: mov rcx, rdx
    rcx = v4851;

    // 0x140bc2069: mov rdi, rdx
    rdi = v4851;

    // 0x140bc208a: mov rcx, r9
    rcx = v4758;

    // 0x140bc20b7: mov rdx, r10
    rdx = v3954;

    // 0x140bc20ba: xor rdx, rax
    rdx = v4953;

    // 0x140bc20c1: mov rcx, rdx
    rcx = v4964;

    // 0x140bc20c8: mov r8, rdx
    r8 = v4964;

    // 0x140bc20f3: mov r8, rax
    r8 = v5025;

    // 0x140bc2107: mov r12, qword ptr [rbp - 0x18]
    r12 = v3202;

    // 0x140bc210b: mov rax, r12
    rax = v5047;

    // 0x140bc210e: xor rax, rsi
    rax = v5045;

    // 0x140bc2115: mov rcx, rax
    rcx = v5058;

    // 0x140bc211c: mov r11, rax
    r11 = v5058;

    // 0x140bc2133: mov rdx, r12
    rdx = v5047;

    // 0x140bc2136: xor rdx, rax
    rdx = v5094;

    // 0x140bc213d: mov rcx, rdx
    rcx = v5105;

    // 0x140bc2144: mov rdi, rdx
    rdi = v5105;

    // 0x140bc2166: mov rdx, r12
    rdx = v5047;

    // 0x140bc2169: xor rdx, rax
    rdx = v5156;

    // 0x140bc2170: mov rcx, rdx
    rcx = v5167;

    // 0x140bc2177: mov rsi, rdx
    rsi = v5167;

    // 0x140bc21b9: mov r8, r15
    r8 = v4540;

    // 0x140bc21cd: sub rbx, r9
    rbx = v5280;

    // 0x140bc21d0: imul rbx, rax
    rbx = v5282;

    // 0x140bc21d4: mov rax, rcx
    rax = v5198;

    // 0x140bc21e7: mov rsi, r12
    rsi = v5047;

    // 0x140bc21ea: xor rsi, rdx
    rsi = v5305;

    // 0x140bc21f1: mov rcx, rsi
    rcx = v5316;

    // 0x140bc21f8: mov rdi, rsi
    rdi = v5316;

    // 0x140bc2228: mov rdi, rax
    rdi = v5397;

    // 0x140bc2235: mov rdx, r12
    rdx = v5047;

    // 0x140bc2238: xor rdx, rax
    rdx = v5401;

    // 0x140bc223f: mov rcx, rdx
    rcx = v5412;

    // 0x140bc2246: mov rsi, rdx
    rsi = v5412;

    // 0x140bc2256: mov r15, rdi
    r15 = v5443;

    // 0x140bc2267: add rbx, r9
    rbx = v5290;

    // 0x140bc2277: mov rdx, r10
    rdx = v3954;

    // 0x140bc227a: xor rdx, rax
    rdx = v5497;

    // 0x140bc2281: mov rcx, rdx
    rcx = v5508;

    // 0x140bc2288: mov rdi, rdx
    rdi = v5508;

    // 0x140bc22b0: mov rsi, r10
    rsi = v3954;

    // 0x140bc22b3: xor rsi, rdx
    rsi = v5558;

    // 0x140bc22ba: mov rcx, rsi
    rcx = v5569;

    // 0x140bc22c1: mov rax, rsi
    rax = v5569;

    // 0x140bc22ec: mov r9, r10
    r9 = v3954;

    // 0x140bc22ef: xor r9, rdx
    r9 = v5625;

    // 0x140bc22f6: mov rcx, r9
    rcx = v5636;

    // 0x140bc22fd: mov rdi, r9
    rdi = v5636;

    // 0x140bc231b: mov r9, r10
    r9 = v3954;

    // 0x140bc231e: xor r9, rdx
    r9 = v5683;

    // 0x140bc2325: mov rcx, r9
    rcx = v5694;

    // 0x140bc232c: mov r11, r9
    r11 = v5694;

    // 0x140bc2369: mov rdi, rdx
    rdi = v5784;

    // 0x140bc236c: add r14, rbx
    r14 = v5481;

    // 0x140bc2379: xor r10, rax
    r10 = v5796;

    // 0x140bc2380: mov rcx, r10
    rcx = v5805;

    // 0x140bc2387: mov rsi, r10
    rsi = v5805;

    // 0x140bc239b: mov r8, qword ptr [rbp - 0x38]
    r8 = v4351;

    // 0x140bc23c2: imul r9, rdi
    r9 = v5903;

    // 0x140bc23c6: mov rdx, rsi
    rdx = v5883;

    // 0x140bc23d9: mov rdi, r12
    rdi = v5047;

    // 0x140bc23dc: xor rdi, rsi
    rdi = v5933;

    // 0x140bc23e3: mov rcx, rdi
    rcx = v5944;

    // 0x140bc23ea: mov rax, rdi
    rax = v5944;

    // 0x140bc2412: mov rdi, r12
    rdi = v5047;

    // 0x140bc2415: xor rdi, rsi
    rdi = v5994;

    // 0x140bc241c: mov rcx, rdi
    rcx = v6005;

    // 0x140bc2423: mov rdx, rdi
    rdx = v6005;

    // 0x140bc2434: imul r15, r8
    r15 = v5975;

    // 0x140bc2438: mov r8, qword ptr [rbp - 0x40]
    r8 = v4089;

    // 0x140bc245d: imul r13, rcx
    r13 = v6072;

    // 0x140bc2484: mov rax, r12
    rax = v5047;

    // 0x140bc2487: xor rax, r8
    rax = v6130;

    // 0x140bc248e: mov rcx, rax
    rcx = v6141;

    // 0x140bc2495: mov r10, rax
    r10 = v6141;

    // 0x140bc24c5: mov rax, r12
    rax = v5047;

    // 0x140bc24c8: xor rax, r8
    rax = v6207;

    // 0x140bc24cf: mov rcx, rax
    rcx = v6218;

    // 0x140bc24d6: mov r10, rax
    r10 = v6218;

    // 0x140bc24dd: shr r10, cl
    r10 = v6233;

    // 0x140bc24ea: mov r11, qword ptr [rbp - 8]
    r11 = v4485;

    // 0x140bc24ee: mov r12, qword ptr [rbp - 0x48]
    r12 = v4650;

    // 0x140bc251e: mov r12, qword ptr [rbp - 0x18]
    r12 = v3202;

    // 0x140bc2522: mov r8, r12
    r8 = v6303;

    // 0x140bc2525: xor r8, rax
    r8 = v6301;

    // 0x140bc252c: mov rcx, r8
    rcx = v6314;

    // 0x140bc2533: mov r10, r8
    r10 = v6314;

    // 0x140bc2581: mov r15, r11
    r15 = v6350;

    // 0x140bc2588: add r13, rax
    r13 = v6435;

    // 0x140bc2594: mov r11, qword ptr [rbp - 0x80]
    r11 = v3118;

    // 0x140bc2598: mov ebx, r11d
    rbx = t4;

    // 0x140bc259b: and ebx, edx
    rbx = t5;

    // 0x140bc25a3: mov eax, r11d
    rax = t6;

    // 0x140bc25a6: and eax, r10d
    rax = t7;

    // 0x140bc25a9: add eax, eax
    rax = t8;

    // 0x140bc25ab: add r10d, r11d
    r10 = t9;

    // 0x140bc25ae: and r10d, edx
    r10 = t10;

    // 0x140bc25b1: neg eax
    rax = t11;

    // 0x140bc25b3: add eax, r11d
    rax = t12;

    // 0x140bc25b6: add eax, 0x12412ffe
    rax = t13;

    // 0x140bc25bb: and eax, edx
    rax = t14;

    // 0x140bc25bd: mov rcx, r11
    rcx = v6481;

    // 0x140bc25c0: shr rcx, 0x1f
    rcx = t15;

    // 0x140bc25c4: mov esi, ecx
    rsi = t16;

    // 0x140bc25c6: and esi, edx
    rsi = t17;

    // 0x140bc25c8: mov r8, r11
    r8 = v6481;

    // 0x140bc25cb: shr r8, 0x1e
    r8 = t18;

    // 0x140bc25cf: and r8d, 0x6ed993c8
    r8 = t19;

    // 0x140bc25db: seta dil
    rdi = t20;

    // 0x140bc25e2: adc ecx, 0x776cc9e4
    rcx = t21;

    // 0x140bc25e8: mov r9d, ecx
    r9 = t21;

    // 0x140bc25eb: sub r9d, r8d
    r9 = t22;

    // 0x140bc25ee: sub r9d, edi
    r9 = t23;

    // 0x140bc25f1: mov ebx, r9d
    rbx = t23;

    // 0x140bc25f4: shl r9, 0x1f
    r9 = t24;

    // 0x140bc25f8: or rax, r9
    rax = t25;

    // 0x140bc25fb: and ebx, edx
    rbx = t26;

    // 0x140bc25fd: and ecx, edx
    rcx = t27;

    // 0x140bc25ff: mov r9, r11
    r9 = v6481;

    // 0x140bc2602: mov rdx, r11
    rdx = v6481;

    // 0x140bc2605: shr rdx, 0x3e
    rdx = t28;

    // 0x140bc2609: shr r9, 0x3d
    r9 = t29;

    // 0x140bc260f: seta bl
    rbx = t30;

    // 0x140bc2612: or r8d, edi
    r8 = t31;

    // 0x140bc2615: neg r8d
    r8 = t32;

    // 0x140bc261f: sete r8b
    r8 = t33;

    // 0x140bc2623: and dil, r8b
    rdi = t34;

    // 0x140bc2626: or dil, bl
    rdi = t35;

    // 0x140bc2629: add dil, r9b
    rdi = t36;

    // 0x140bc262e: adc dl, 0
    rdx = t37;

    // 0x140bc2631: sub dl, dil
    rdx = t38;

    // 0x140bc263e: and rcx, rax
    rcx = t39;

    // 0x140bc2641: inc dl
    rdx = t40;

    // 0x140bc2643: movzx eax, dl
    rax = t41;

    // 0x140bc2646: shl rax, 0x3e
    rax = t42;

    // 0x140bc264a: or rcx, rax
    rcx = t43;

    // 0x140bc264d: mov rax, qword ptr [rbp - 0x10]
    rax = v5443;

    // 0x140bc2651: or rax, qword ptr [rbp - 0x20]
    rax = v5262;

    // 0x140bc2659: mov rdi, r12
    rdi = v6303;

    // 0x140bc265c: sub rdi, rcx
    rdi = t44;

    // 0x140bc265f: imul rax, rdi
    rax = v6847;

    // 0x140bc2663: lea rdx, [rcx + rax]
    rdx = t45;

    // 0x140bc2667: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v3161;

    // 0x140bc266e: sub rsi, rdx
    rsi = t46;

    // 0x140bc2671: mov r14, qword ptr [rbp - 0x98]
    r14 = v5834;

    // 0x140bc2678: imul rsi, r14
    rsi = v6863;

    // 0x140bc267c: add rax, rsi
    rax = t47;

    // 0x140bc267f: sub rdi, rax
    rdi = t48;

    // 0x140bc2682: mov rax, qword ptr [rbp - 0xd0]
    rax = v3079;

    // 0x140bc2689: sub rax, rdx
    rax = t49;

    // 0x140bc268c: sub rax, rsi
    rax = t50;

    // 0x140bc268f: add rsi, rdx
    rsi = t51;

    // 0x140bc2692: mov r11, qword ptr [rbp - 0x38]
    r11 = v5854;

    // 0x140bc2696: imul rax, r11
    rax = v6903;

    // 0x140bc269a: sub rdi, rax
    rdi = t52;

    // 0x140bc269d: add rsi, rax
    rsi = t53;

    // 0x140bc26a0: or r15, qword ptr [rbp - 0x28]
    r15 = v6080;

    // 0x140bc26a8: imul rdi, r15
    rdi = v6925;

    // 0x140bc26ac: add rsi, rdi
    rsi = t54;

    // 0x140bc26af: mov r9, rsi
    r9 = v6963;

    // 0x140bc26b2: mov r10, qword ptr [rbp - 0xa0]
    r10 = v5379;

    // 0x140bc26c0: mov r12, qword ptr [rbp - 0x60]
    r12 = v2796;

    // 0x140bc26c9: mov r8, qword ptr [rbp - 0xe0]
    r8 = v3092;

    // 0x140bc26d0: mov rdx, r8
    rdx = v6988;

    // 0x140bc26d3: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v3105;

    // 0x140bc26da: sub rdx, rdi
    rdx = t55;

    // 0x140bc26dd: mov sil, byte ptr [rbp - 0x58]
    rsi = t56;

    // 0x140bc26eb: mov r15, qword ptr [rbp - 0xd8]
    r15 = v2794;

    // 0x140bc26f9: setne bl
    rbx = t57;

    // 0x140bc26fc: or bl, sil
    rbx = t57;

    // 0x140bc26ff: and bl, al
    rbx = t58;

    // 0x140bc2708: or rax, r14
    rax = v6871;

    // 0x140bc270b: mov r13, r14
    r13 = v6871;

    // 0x140bc270e: imul rax, rdx
    rax = v6994;

    // 0x140bc271c: imul r14, r8
    r14 = t59;

    // 0x140bc2720: add rax, rdi
    rax = t60;

    // 0x140bc273a: mov r9, qword ptr [rbp - 0xb8]
    r9 = v5025;

    // 0x140bc2745: mov rdx, qword ptr [rbp - 0x30]
    rdx = v2792;

    // 0x140bc2749: add rdi, rdx
    rdi = v7115;

    // 0x140bc274c: sub rdx, rax
    rdx = t61;

    // 0x140bc274f: add rdx, rbx
    rdx = t62;

    // 0x140bc2752: sub r14, rax
    r14 = t63;

    // 0x140bc2755: mov r10, r11
    r10 = v6919;

    // 0x140bc2758: imul r14, r11
    r14 = v7141;

    // 0x140bc275c: sub rdx, r14
    rdx = t64;

    // 0x140bc2769: add rsi, rdx
    rsi = t65;

    // 0x140bc276c: add r14, rax
    r14 = t66;

    // 0x140bc276f: mov r11, qword ptr [rbp - 0x18]
    r11 = v6941;

    // 0x140bc2773: imul rsi, r11
    rsi = v7165;

    // 0x140bc2777: add r14, rsi
    r14 = t67;

    // 0x140bc2796: add rsi, rbx
    rsi = v7212;

    // 0x140bc2799: mov rdx, qword ptr [rbp - 0x20]
    rdx = v5262;

    // 0x140bc279d: imul rsi, rdx
    rsi = v7214;

    // 0x140bc27a5: or rdx, r9
    rdx = v7222;

    // 0x140bc27a8: or rdx, r10
    rdx = v7239;

    // 0x140bc27ab: mov r10, r13
    r10 = v7078;

    // 0x140bc27b4: mov r13, qword ptr [rbp - 0x10]
    r13 = v5443;

    // 0x140bc27b8: or rdx, r13
    rdx = v7262;

    // 0x140bc27bb: mov rax, qword ptr [rbp - 0x80]
    rax = v3118;

    // 0x140bc27bf: sub rax, rcx
    rax = t68;

    // 0x140bc27c2: imul rax, rdx
    rax = v7280;

    // 0x140bc27c6: add rax, rcx
    rax = t69;

    // 0x140bc27dd: mov rax, qword ptr [rbp - 0x118]
    rax = v3133;

    // 0x140bc27e4: sub rax, r14
    rax = t70;

    // 0x140bc27f1: add r9, rax
    r9 = t71;

    // 0x140bc27f4: mov rdx, qword ptr [rbp - 0x70]
    rdx = v3187;

    // 0x140bc27f8: mov rax, qword ptr [rbp - 0x68]
    rax = v3496;

    // 0x140bc27fc: sub rax, rdx
    rax = t72;

    // 0x140bc27ff: imul rax, qword ptr [rbp - 8]
    rax = v7344;

    // 0x140bc2815: add rdx, rax
    rdx = t73;

    // 0x140bc281c: sub rcx, rdx
    rcx = t74;

    // 0x140bc2829: add rsi, rcx
    rsi = t75;

    // 0x140bc2841: imul rsi, r10
    rsi = v7405;

    // 0x140bc2845: sub rbx, rcx
    rbx = v7413;

    // 0x140bc2855: imul rdx, r10
    rdx = v7449;

    // 0x140bc2859: mov r13, r10
    r13 = v7253;

    // 0x140bc285c: mov r11, qword ptr [rbp - 0x38]
    r11 = v5854;

    // 0x140bc2863: mov r10, qword ptr [rbp - 0x58]
    r10 = v7058;

    // 0x140bc2867: or r10, r13
    r10 = v7465;

    // 0x140bc286a: imul r10, r9
    r10 = v7332;

    // 0x140bc287e: sub r9, r10
    r9 = t76;

    // 0x140bc288b: add rax, r9
    rax = t77;

    // 0x140bc288e: add r10, r14
    r10 = t78;

    // 0x140bc289b: add r9, r10
    r9 = t79;

    // 0x140bc289e: mov r8, qword ptr [rbp - 0x18]
    r8 = v6941;

    // 0x140bc28a2: imul rax, r8
    rax = v7512;

    // 0x140bc28a6: add r9, rax
    r9 = t80;

    // 0x140bc28bd: mov r10, qword ptr [rbp - 0x108]
    r10 = v3443;

    // 0x140bc28d4: imul r9, qword ptr [rbp - 8]
    r9 = v7584;

    // 0x140bc28dc: mov r10, qword ptr [rbp - 0x78]
    r10 = v3146;

    // 0x140bc28f0: imul rax, r13
    rax = v7616;

    // 0x140bc28f4: mov r13, qword ptr [rbp - 0x110]
    r13 = v3452;

    // 0x140bc28fb: mov r10, r13
    r10 = v7628;

    // 0x140bc2925: add r9, r14
    r9 = v7676;

    // 0x140bc292f: mov r9, qword ptr [rbp - 0xf8]
    r9 = v4218;

    // 0x140bc2936: or r9, qword ptr [rbp - 0x120]
    r9 = v2854;

    // 0x140bc293d: mov rax, qword ptr [rbp - 0x100]
    rax = v4120;

    // 0x140bc2944: or rax, r9
    rax = v7701;

    // 0x140bc2947: mov r9, qword ptr [rbp - 0xf0]
    r9 = v4334;

    // 0x140bc294e: or r9, rax
    r9 = v7710;

    // 0x140bc2951: or r9, r8
    r9 = v7538;

    // 0x140bc295e: imul rax, r9
    rax = v7733;

    // 0x140bc296f: imul r9, qword ptr [rbp - 0x88]
    r9 = v3174;

    // 0x140bc297e: mov r9, qword ptr [rbp - 0x68]
    r9 = v7352;

    // 0x140bc2982: add r9, rsi
    r9 = t81;

    // 0x140bc2985: neg r9
    r9 = t82;

    // 0x140bc2988: mov r12, r11
    r12 = v7463;

    // 0x140bc298b: imul r9, r11
    r9 = v7774;

    // 0x140bc298f: mov rax, r13
    rax = v7628;

    // 0x140bc2992: mov r11, qword ptr [rbp - 0x70]
    r11 = v7376;

    // 0x140bc2996: sub rax, r11
    rax = t83;

    // 0x140bc2999: sub rax, rsi
    rax = t84;

    // 0x140bc299c: sub rax, r9
    rax = t85;

    // 0x140bc299f: mov r10, r9
    r10 = v7784;

    // 0x140bc29a2: mov r9, rax
    r9 = v7808;

    // 0x140bc29af: add rax, r9
    rax = t86;

    // 0x140bc29b2: imul rax, r8
    rax = v7822;

    // 0x140bc29b6: add rsi, r11
    rsi = t87;

    // 0x140bc29b9: add rsi, r10
    rsi = t88;

    // 0x140bc29bc: add rsi, rax
    rsi = t89;

    // 0x140bc29c6: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v4909;

    // 0x140bc29cd: mov r8, qword ptr [rbp - 0x50]
    r8 = v5883;

    // 0x140bc29e8: mov r8, rsi
    r8 = v7891;

    // 0x140bc29f8: imul rax, r12
    rax = v7883;

    // 0x140bc2a16: imul rax, r12
    rax = v7944;

    // 0x140bc2a2a: imul rsi, qword ptr [rbp - 0x28]
    rsi = v7966;

    // 0x140bc2a48: add rdi, rcx
    rdi = v8000;

    // 0x140bc2a54: add rdi, r9
    rdi = v8032;

    // 0x140bc2a68: mov r12, r15
    r12 = v7018;

    // 0x140bc2a72: pop rbp
    rbp = v2057;

    // 0x1403a659a: mov rsp, r12
    rsp = v8066;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6971;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7187;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v7292;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v7544;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7680;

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

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v7749;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7850;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1401c07e9: mov rdi, r9
    rdi = v8124;

    // 0x1401c07ec: mov rsi, r8
    rsi = v8100;

    // 0x1401c07f4: mov r15, rcx
    r15 = v8094;

    // 0x1401c07f7: mov eax, dword ptr [rsp + 0x140]
    rax = t3;

    // 0x1401c07fe: mov rbx, qword ptr [rsp + 0x158]
    rbx = v3159;

    // 0x1401c0810: movabs r10, 0xffffffffffff
    r10 = 0xffffffffffff;

    // 0x1401c0824: mov r8, rbx
    r8 = v8295;

    // 0x1401c0827: imul r8, rdx
    r8 = t90;

    // 0x1401c082b: mov r13, r8
    r13 = v8305;

    // 0x1401c082e: shr r13, 0x20
    r13 = t91;

    // 0x1401c0832: mov rcx, r8
    rcx = v8305;

    // 0x1401c0835: shr rcx, 0x3c
    rcx = t92;

    // 0x1401c0839: shr r13, cl
    r13 = t93;

    // 0x1401c083c: xor r13, r8
    r13 = t94;

    // 0x1401c083f: imul r13, rdx
    r13 = t95;

    // 0x1401c0843: xor r13, rbx
    r13 = t96;

    // 0x1401c0850: imul rcx, r13
    rcx = t97;

    // 0x1401c085e: xor r14, rcx
    r14 = t98;

    // 0x1401c0861: imul r14, rax
    r14 = t99;

    // 0x1401c086f: imul rax, r13
    rax = t100;

    // 0x1401c087a: neg rax
    rax = t101;

    // 0x1401c088b: imul rax, r13
    rax = t102;

    // 0x1401c0896: neg rax
    rax = t103;

    // 0x1401c0899: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x1401c08a7: imul rax, r13
    rax = t104;

    // 0x1401c08b5: xor rbp, rbx
    rbp = t105;

    // 0x1401c08b8: xor rbp, rax
    rbp = t106;

    // 0x1401c08bb: mov r9, rcx
    r9 = v8387;

    // 0x1401c08be: and r9, r10
    r9 = 0x0;

    // 0x1401c08c1: shr rcx, 0x30
    rcx = 0x0;

    // 0x1401c08c5: imul r12, r13
    r12 = t107;

    // 0x1401c08d0: sub rax, r12
    rax = t108;

    // 0x1401c08d3: mov r8, rbp
    r8 = v8422;

    // 0x1401c08d6: call rax
    rsp = 0x7fff001feed8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t109;
    *(uint8_t*)0x7fff001fee4e = t110;
    *(uint8_t*)0x7fff001fee4d = t111;
    *(uint8_t*)0x7fff001fee4c = t112;
    *(uint8_t*)0x7fff001fee4b = t113;
    *(uint8_t*)0x7fff001fee4a = t114;
    *(uint8_t*)0x7fff001fee49 = t115;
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
    *(uint8_t*)0x7fff001fee77 = t116;
    *(uint8_t*)0x7fff001fee76 = t117;
    *(uint8_t*)0x7fff001fee75 = t118;
    *(uint8_t*)0x7fff001fee74 = t119;
    *(uint8_t*)0x7fff001fee73 = t120;
    *(uint8_t*)0x7fff001fee72 = t121;
    *(uint8_t*)0x7fff001fee71 = t122;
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
    *(uint8_t*)0x7fff001fee97 = t123;
    *(uint8_t*)0x7fff001fee96 = t124;
    *(uint8_t*)0x7fff001fee95 = t125;
    *(uint8_t*)0x7fff001fee94 = t126;
    *(uint8_t*)0x7fff001fee93 = t127;
    *(uint8_t*)0x7fff001fee92 = t128;
    *(uint8_t*)0x7fff001fee91 = t129;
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
    *(uint8_t*)0x7fff001feecf = t130;
    *(uint8_t*)0x7fff001feece = t131;
    *(uint8_t*)0x7fff001feecd = t132;
    *(uint8_t*)0x7fff001feecc = t133;
    *(uint8_t*)0x7fff001feecb = t134;
    *(uint8_t*)0x7fff001feeca = t135;
    *(uint8_t*)0x7fff001feec9 = t136;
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
    *(uint8_t*)0x7fff001fee27 = t137;
    *(uint8_t*)0x7fff001fee26 = t138;
    *(uint8_t*)0x7fff001fee25 = t139;
    *(uint8_t*)0x7fff001fee24 = t140;
    *(uint8_t*)0x7fff001fee23 = t141;
    *(uint8_t*)0x7fff001fee22 = t142;
    *(uint8_t*)0x7fff001fee21 = t143;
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
    *(uint8_t*)0x7fff001fef2f = t144;
    *(uint8_t*)0x7fff001fef2e = t145;
    *(uint8_t*)0x7fff001fef2d = t146;
    *(uint8_t*)0x7fff001fef2c = t147;
    *(uint8_t*)0x7fff001fef2b = t148;
    *(uint8_t*)0x7fff001fef2a = t149;
    *(uint8_t*)0x7fff001fef29 = t150;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t151;
    *(uint8_t*)0x7fff001fef3e = t152;
    *(uint8_t*)0x7fff001fef3d = t153;
    *(uint8_t*)0x7fff001fef3c = t154;
    *(uint8_t*)0x7fff001fef3b = t155;
    *(uint8_t*)0x7fff001fef3a = t156;
    *(uint8_t*)0x7fff001fef39 = t157;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t158;
    *(uint8_t*)0x7fff001fef46 = t159;
    *(uint8_t*)0x7fff001fef45 = t160;
    *(uint8_t*)0x7fff001fef44 = t161;
    *(uint8_t*)0x7fff001fef43 = t162;
    *(uint8_t*)0x7fff001fef42 = t163;
    *(uint8_t*)0x7fff001fef41 = t164;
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
    *(uint8_t*)0x7fff001fef67 = t165;
    *(uint8_t*)0x7fff001fef66 = t166;
    *(uint8_t*)0x7fff001fef65 = t167;
    *(uint8_t*)0x7fff001fef64 = t168;
    *(uint8_t*)0x7fff001fef63 = t169;
    *(uint8_t*)0x7fff001fef62 = t170;
    *(uint8_t*)0x7fff001fef61 = t171;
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
    *(uint8_t*)0x7fff001fef97 = t172;
    *(uint8_t*)0x7fff001fef96 = t173;
    *(uint8_t*)0x7fff001fef95 = t174;
    *(uint8_t*)0x7fff001fef94 = t175;
    *(uint8_t*)0x7fff001fef93 = t176;
    *(uint8_t*)0x7fff001fef92 = t177;
    *(uint8_t*)0x7fff001fef91 = t178;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t179;
    *(uint8_t*)0x7fff001fef9e = t180;
    *(uint8_t*)0x7fff001fef9d = t181;
    *(uint8_t*)0x7fff001fef9c = t182;
    *(uint8_t*)0x7fff001fef9b = t183;
    *(uint8_t*)0x7fff001fef9a = t184;
    *(uint8_t*)0x7fff001fef99 = t185;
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
    *(uint8_t*)0x7fff001fefb7 = t186;
    *(uint8_t*)0x7fff001fefb6 = t187;
    *(uint8_t*)0x7fff001fefb5 = t188;
    *(uint8_t*)0x7fff001fefb4 = t189;
    *(uint8_t*)0x7fff001fefb3 = t190;
    *(uint8_t*)0x7fff001fefb2 = t191;
    *(uint8_t*)0x7fff001fefb1 = t192;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x1403bd78d: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14229632f: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x142296340: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140bc1957: push rbp
    *(uint8_t*)0x7fff001fee37 = t165;
    *(uint8_t*)0x7fff001fee36 = t166;
    *(uint8_t*)0x7fff001fee35 = t167;
    *(uint8_t*)0x7fff001fee34 = t168;
    *(uint8_t*)0x7fff001fee33 = t169;
    *(uint8_t*)0x7fff001fee32 = t170;
    *(uint8_t*)0x7fff001fee31 = t171;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140bc19ab: cmp r15, rax
    *(bytes<0>*)<sym> = 0x35a360634c90616d;

    // 0x140bc19b1: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v2854;

    // 0x140bc19c4: cmp r15, rax
    *(bytes<0>*)<sym> = 0x35a360634c90616e;

    // 0x140bc19cd: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v2884;

    // 0x140bc19dd: cmp r15, rdx
    *(bytes<0>*)<sym> = 0x75d0b03dd73818d2;

    // 0x140bc19e3: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v2916;

    // 0x140bc19f1: cmp r15, rdx
    *(bytes<0>*)<sym> = 0x75d0b03dd73818d1;

    // 0x140bc1a13: cmp r15, r8
    *(bytes<0>*)<sym> = 0xd99b7087e9d2718;

    // 0x140bc1a3f: mov qword ptr [rbp - 0x30], r11
    *(uint64_t*)0x7fff001fee00 = v2792;

    // 0x140bc1a46: mov qword ptr [rbp - 0xd8], r10
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x7f;
    *(uint8_t*)0x7fff001fed5c = 0xff;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x1f;
    *(uint8_t*)0x7fff001fed59 = 0xee;
    *(uint64_t*)0x7fff001fed58 = v2794;

    // 0x140bc1a50: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x2b;
    *(uint8_t*)0x7fff001feda6 = 0x2c;
    *(uint8_t*)0x7fff001feda5 = 0x15;
    *(uint8_t*)0x7fff001feda4 = 0x1e;
    *(uint8_t*)0x7fff001feda3 = 0xc5;
    *(uint8_t*)0x7fff001feda2 = 0x89;
    *(uint8_t*)0x7fff001feda1 = 0xd6;
    *(uint64_t*)0x7fff001feda0 = v3054;

    // 0x140bc1a62: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t193;
    *(uint8_t*)0x7fff001fed66 = t194;
    *(uint8_t*)0x7fff001fed65 = t195;
    *(uint8_t*)0x7fff001fed64 = t196;
    *(uint8_t*)0x7fff001fed63 = t197;
    *(uint8_t*)0x7fff001fed62 = t198;
    *(uint8_t*)0x7fff001fed61 = t199;
    *(uint64_t*)0x7fff001fed60 = v3079;

    // 0x140bc1a6d: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t200;
    *(uint8_t*)0x7fff001fed56 = t201;
    *(uint8_t*)0x7fff001fed55 = t202;
    *(uint8_t*)0x7fff001fed54 = t203;
    *(uint8_t*)0x7fff001fed53 = t204;
    *(uint8_t*)0x7fff001fed52 = t205;
    *(uint8_t*)0x7fff001fed51 = t206;
    *(uint64_t*)0x7fff001fed50 = v3092;

    // 0x140bc1a78: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t207;
    *(uint8_t*)0x7fff001fed4e = t208;
    *(uint8_t*)0x7fff001fed4d = t209;
    *(uint8_t*)0x7fff001fed4c = t210;
    *(uint8_t*)0x7fff001fed4b = t211;
    *(uint8_t*)0x7fff001fed4a = t212;
    *(uint8_t*)0x7fff001fed49 = t213;
    *(uint64_t*)0x7fff001fed48 = v3105;

    // 0x140bc1a86: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t214;
    *(uint8_t*)0x7fff001fedb6 = t215;
    *(uint8_t*)0x7fff001fedb5 = t216;
    *(uint8_t*)0x7fff001fedb4 = t217;
    *(uint8_t*)0x7fff001fedb3 = t218;
    *(uint8_t*)0x7fff001fedb2 = t219;
    *(uint8_t*)0x7fff001fedb1 = t220;
    *(uint64_t*)0x7fff001fedb0 = v3118;

    // 0x140bc1a98: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = t221;
    *(uint8_t*)0x7fff001fed1e = t222;
    *(uint8_t*)0x7fff001fed1d = t223;
    *(uint8_t*)0x7fff001fed1c = t224;
    *(uint8_t*)0x7fff001fed1b = t225;
    *(uint8_t*)0x7fff001fed1a = t226;
    *(uint8_t*)0x7fff001fed19 = t227;
    *(uint64_t*)0x7fff001fed18 = v3133;

    // 0x140bc1aa6: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v3146;

    // 0x140bc1ab8: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t228;
    *(uint8_t*)0x7fff001fed6e = t229;
    *(uint8_t*)0x7fff001fed6d = t230;
    *(uint8_t*)0x7fff001fed6c = t231;
    *(uint8_t*)0x7fff001fed6b = t232;
    *(uint8_t*)0x7fff001fed6a = t233;
    *(uint8_t*)0x7fff001fed69 = t234;
    *(uint64_t*)0x7fff001fed68 = v3161;

    // 0x140bc1ac6: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t235;
    *(uint8_t*)0x7fff001fedae = t236;
    *(uint8_t*)0x7fff001fedad = t237;
    *(uint8_t*)0x7fff001fedac = t238;
    *(uint8_t*)0x7fff001fedab = t239;
    *(uint8_t*)0x7fff001fedaa = t240;
    *(uint8_t*)0x7fff001feda9 = t241;
    *(uint64_t*)0x7fff001feda8 = v3174;

    // 0x140bc1ad4: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t242;
    *(uint8_t*)0x7fff001fedc6 = t243;
    *(uint8_t*)0x7fff001fedc5 = t244;
    *(uint8_t*)0x7fff001fedc4 = t245;
    *(uint8_t*)0x7fff001fedc3 = t246;
    *(uint8_t*)0x7fff001fedc2 = t247;
    *(uint8_t*)0x7fff001fedc1 = t248;
    *(uint64_t*)0x7fff001fedc0 = v3187;

    // 0x140bc1ae6: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v3202;

    // 0x140bc1b4b: mov qword ptr [r11 + rsi], r8
    *(uint8_t*)0x7fff001ff03f = t249;
    *(uint8_t*)0x7fff001ff03e = t250;
    *(uint8_t*)0x7fff001ff03d = t251;
    *(uint8_t*)0x7fff001ff03c = t252;
    *(uint8_t*)0x7fff001ff03b = t253;
    *(uint8_t*)0x7fff001ff03a = t254;
    *(uint8_t*)0x7fff001ff039 = t255;
    *(uint64_t*)0x7fff001ff038 = v3159;

    // 0x140bc1b93: mov qword ptr [rbp - 0x20], r9
    *(uint64_t*)0x7fff001fee10 = v3131;

    // 0x140bc1bbe: mov qword ptr [rbp - 0x110], r11
    *(uint8_t*)0x7fff001fed27 = 0x68;
    *(uint8_t*)0x7fff001fed26 = 0xfe;
    *(uint8_t*)0x7fff001fed25 = 0x44;
    *(uint8_t*)0x7fff001fed24 = 0x3a;
    *(uint8_t*)0x7fff001fed23 = 0x8b;
    *(uint8_t*)0x7fff001fed22 = 0x46;
    *(uint8_t*)0x7fff001fed21 = 0xa4;
    *(uint64_t*)0x7fff001fed20 = v3452;

    // 0x140bc1be9: mov qword ptr [rbp - 0x108], r10
    *(uint8_t*)0x7fff001fed2f = 0x26;
    *(uint8_t*)0x7fff001fed2e = 0x96;
    *(uint8_t*)0x7fff001fed2d = 0x2c;
    *(uint8_t*)0x7fff001fed2c = 0x48;
    *(uint8_t*)0x7fff001fed2b = 0xc1;
    *(uint8_t*)0x7fff001fed2a = 0x77;
    *(uint8_t*)0x7fff001fed29 = 0x7d;
    *(uint64_t*)0x7fff001fed28 = v3443;

    // 0x140bc1bf3: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v3496;

    // 0x140bc1c01: mov qword ptr [rbx + r8], r11
    *(uint8_t*)0x7fff001ff037 = 0x0;
    *(uint8_t*)0x7fff001ff036 = 0x0;
    *(uint8_t*)0x7fff001ff035 = 0x0;
    *(uint8_t*)0x7fff001ff034 = 0x0;
    *(uint8_t*)0x7fff001ff033 = 0x0;
    *(uint8_t*)0x7fff001ff032 = 0x0;
    *(uint8_t*)0x7fff001ff031 = 0x0;
    *(uint64_t*)0x7fff001ff030 = v3515;

    // 0x140bc1cb0: mov qword ptr [r8 + rcx], rbx
    *(uint8_t*)0x7fff001ff02f = 0x0;
    *(uint8_t*)0x7fff001ff02e = 0x0;
    *(uint8_t*)0x7fff001ff02d = 0x0;
    *(uint8_t*)0x7fff001ff02c = 0x0;
    *(uint8_t*)0x7fff001ff02b = 0x0;
    *(uint8_t*)0x7fff001ff02a = 0x0;
    *(uint8_t*)0x7fff001ff029 = 0x0;
    *(uint64_t*)0x7fff001ff028 = v3738;

    // 0x140bc1d13: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v3859;

    // 0x140bc1d41: mov qword ptr [rbp - 0x60], r15
    *(uint8_t*)0x7fff001fedd7 = 0xd6;
    *(uint8_t*)0x7fff001fedd6 = 0x58;
    *(uint8_t*)0x7fff001fedd5 = 0x9;
    *(uint8_t*)0x7fff001fedd4 = 0x3c;
    *(uint8_t*)0x7fff001fedd3 = 0x25;
    *(uint8_t*)0x7fff001fedd2 = 0xc;
    *(uint8_t*)0x7fff001fedd1 = 0x3b;
    *(uint64_t*)0x7fff001fedd0 = v2796;

    // 0x140bc1dca: sub edi, esi
    *(bytes<0>*)<sym> = t256;

    // 0x140bc1dcc: add edi, 0x83ac2cf8
    *(bytes<0>*)<sym> = t257;

    // 0x140bc1df6: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v4120;

    // 0x140bc1e2c: mov qword ptr [rbp - 0x50], r9
    *(uint64_t*)0x7fff001fede0 = v4102;

    // 0x140bc1e42: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v4218;

    // 0x140bc1e4f: lea eax, [rsi + rdi + 0x7c53d308]
    *(bytes<0>*)<sym> = t258;

    // 0x140bc1e89: mov dword ptr [rcx + r11], eax
    *(uint8_t*)0x7fff001ff023 = t259;
    *(uint8_t*)0x7fff001ff022 = t260;
    *(uint8_t*)0x7fff001ff021 = t261;
    *(uint8_t*)0x7fff001ff020 = t262;
    *(uint32_t*)0x7fff001ff020 = v4245;

    // 0x140bc1ea3: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140bc1ea9: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v4334;

    // 0x140bc1ebe: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v4351;

    // 0x140bc1f13: mov qword ptr [rbp - 0x40], r15
    *(uint64_t*)0x7fff001fedf0 = v4089;

    // 0x140bc1f1e: mov qword ptr [rbp - 8], r12
    *(uint64_t*)0x7fff001fee28 = v4485;

    // 0x140bc1fb3: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v4650;

    // 0x140bc2090: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0xa8;
    *(uint8_t*)0x7fff001fed76 = 0xf8;
    *(uint8_t*)0x7fff001fed75 = 0xc3;
    *(uint8_t*)0x7fff001fed74 = 0xb4;
    *(uint8_t*)0x7fff001fed73 = 0xc5;
    *(uint8_t*)0x7fff001fed72 = 0x42;
    *(uint8_t*)0x7fff001fed71 = 0xea;
    *(uint64_t*)0x7fff001fed70 = v4909;

    // 0x140bc20e6: cmp r8, rax
    *(bytes<0>*)<sym> = 0xea7815df0182a43c;

    // 0x140bc20f6: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v5025;

    // 0x140bc218e: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x2c;
    *(uint8_t*)0x7fff001fed86 = 0xaa;
    *(uint8_t*)0x7fff001fed85 = 0xee;
    *(uint8_t*)0x7fff001fed84 = 0xab;
    *(uint8_t*)0x7fff001fed83 = 0xf7;
    *(uint8_t*)0x7fff001fed82 = 0x25;
    *(uint8_t*)0x7fff001fed81 = 0x77;
    *(uint64_t*)0x7fff001fed80 = v5198;

    // 0x140bc21ac: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = 0x39;
    *(uint8_t*)0x7fff001fed8e = 0xf0;
    *(uint8_t*)0x7fff001fed8d = 0xb9;
    *(uint8_t*)0x7fff001fed8c = 0x4c;
    *(uint8_t*)0x7fff001fed8b = 0x9d;
    *(uint8_t*)0x7fff001fed8a = 0x58;
    *(uint8_t*)0x7fff001fed89 = 0xf9;
    *(uint64_t*)0x7fff001fed88 = v5236;

    // 0x140bc21bf: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5262;

    // 0x140bc221e: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0xa7;
    *(uint8_t*)0x7fff001fed96 = 0xd3;
    *(uint8_t*)0x7fff001fed95 = 0xbb;
    *(uint8_t*)0x7fff001fed94 = 0xc4;
    *(uint8_t*)0x7fff001fed93 = 0xff;
    *(uint8_t*)0x7fff001fed92 = 0x45;
    *(uint8_t*)0x7fff001fed91 = 0x53;
    *(uint64_t*)0x7fff001fed90 = v5379;

    // 0x140bc2259: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5443;

    // 0x140bc2394: mov qword ptr [rbp - 0x98], rdi
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v5834;

    // 0x140bc23a2: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5854;

    // 0x140bc23b1: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = 0xe3;
    *(uint8_t*)0x7fff001fede6 = 0x8d;
    *(uint8_t*)0x7fff001fede5 = 0xee;
    *(uint8_t*)0x7fff001fede4 = 0xd1;
    *(uint8_t*)0x7fff001fede3 = 0xd8;
    *(uint8_t*)0x7fff001fede2 = 0x38;
    *(uint8_t*)0x7fff001fede1 = 0xb4;
    *(uint64_t*)0x7fff001fede0 = v5883;

    // 0x140bc2459: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6080;

    // 0x140bc2470: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x3a042fa4c4b23f45;

    // 0x140bc24b5: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x71dfb2651bcdbb93;

    // 0x140bc24f2: mov qword ptr [rcx + r11], r12
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1c;
    *(uint8_t*)0x7fff001ff009 = 0x7;
    *(uint64_t*)0x7fff001ff008 = v6251;

    // 0x140bc250d: cmp r10, rax
    *(bytes<0>*)<sym> = 0x5c0b8a3cf890da82;

    // 0x140bc2584: mov qword ptr [rbp - 0x48], r11
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6350;

    // 0x140bc258b: mov qword ptr [rbp - 0x40], r13
    *(uint8_t*)0x7fff001fedf7 = 0x54;
    *(uint8_t*)0x7fff001fedf6 = 0x81;
    *(uint8_t*)0x7fff001fedf5 = 0x74;
    *(uint8_t*)0x7fff001fedf4 = 0xc5;
    *(uint8_t*)0x7fff001fedf3 = 0xed;
    *(uint8_t*)0x7fff001fedf2 = 0xce;
    *(uint8_t*)0x7fff001fedf1 = 0x3;
    *(uint64_t*)0x7fff001fedf0 = v6460;

    // 0x140bc2598: mov ebx, r11d
    *(bytes<0>*)<sym> = t263;

    // 0x140bc259b: and ebx, edx
    *(bytes<0>*)<sym> = t264;

    // 0x140bc25a3: mov eax, r11d
    *(bytes<0>*)<sym> = t263;

    // 0x140bc25a6: and eax, r10d
    *(bytes<0>*)<sym> = t265;

    // 0x140bc25a9: add eax, eax
    *(bytes<0>*)<sym> = t266;

    // 0x140bc25ab: add r10d, r11d
    *(bytes<0>*)<sym> = t267;

    // 0x140bc25ae: and r10d, edx
    *(bytes<0>*)<sym> = t268;

    // 0x140bc25b1: neg eax
    *(bytes<0>*)<sym> = t269;

    // 0x140bc25b3: add eax, r11d
    *(bytes<0>*)<sym> = t270;

    // 0x140bc25b6: add eax, 0x12412ffe
    *(bytes<0>*)<sym> = t271;

    // 0x140bc25bb: and eax, edx
    *(bytes<0>*)<sym> = t272;

    // 0x140bc25c4: mov esi, ecx
    *(bytes<0>*)<sym> = t273;

    // 0x140bc25c6: and esi, edx
    *(bytes<0>*)<sym> = t274;

    // 0x140bc25cf: and r8d, 0x6ed993c8
    *(bytes<0>*)<sym> = t275;

    // 0x140bc25d8: cmp eax, r10d
    *(bytes<0>*)<sym> = t276;

    // 0x140bc25df: cmp r10d, ebx
    *(bytes<0>*)<sym> = t277;

    // 0x140bc25e2: adc ecx, 0x776cc9e4
    *(bytes<0>*)<sym> = t278;

    // 0x140bc25eb: sub r9d, r8d
    *(bytes<0>*)<sym> = t279;

    // 0x140bc25ee: sub r9d, edi
    *(bytes<0>*)<sym> = t280;

    // 0x140bc25fb: and ebx, edx
    *(bytes<0>*)<sym> = t281;

    // 0x140bc25fd: and ecx, edx
    *(bytes<0>*)<sym> = t282;

    // 0x140bc260d: cmp ebx, ecx
    *(bytes<0>*)<sym> = t283;

    // 0x140bc2612: or r8d, edi
    *(bytes<0>*)<sym> = t284;

    // 0x140bc2615: neg r8d
    *(bytes<0>*)<sym> = t285;

    // 0x140bc2618: test r8d, 0x7fffffff
    *(bytes<0>*)<sym> = t286;

    // 0x140bc262c: cmp ecx, esi
    *(bytes<0>*)<sym> = t287;

    // 0x140bc2643: movzx eax, dl
    *(bytes<0>*)<sym> = t288;
    *(bytes<0>*)<sym> = t289;

    // 0x140bc2655: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v6827;

    // 0x140bc26a4: mov qword ptr [rbp - 0x18], r15
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6941;

    // 0x140bc26f2: mov qword ptr [r15], r13
    *(uint8_t*)0x7fff001fee47 = 0x54;
    *(uint8_t*)0x7fff001fee46 = 0x81;
    *(uint8_t*)0x7fff001fee45 = 0x74;
    *(uint8_t*)0x7fff001fee44 = 0xc5;
    *(uint8_t*)0x7fff001fee43 = 0xed;
    *(uint8_t*)0x7fff001fee42 = 0xce;
    *(uint8_t*)0x7fff001fee41 = 0x3;
    *(uint64_t*)0x7fff001fee40 = v6460;

    // 0x140bc26f5: mov qword ptr [r15 + 8], r9
    *(uint8_t*)0x7fff001fee4f = t290;
    *(uint8_t*)0x7fff001fee4e = t291;
    *(uint8_t*)0x7fff001fee4d = t292;
    *(uint8_t*)0x7fff001fee4c = t293;
    *(uint8_t*)0x7fff001fee4b = t294;
    *(uint8_t*)0x7fff001fee4a = t295;
    *(uint8_t*)0x7fff001fee49 = t296;
    *(uint64_t*)0x7fff001fee48 = v6971;

    // 0x140bc2704: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v7058;

    // 0x140bc277a: mov qword ptr [r15 + 0x30], r14
    *(uint8_t*)0x7fff001fee77 = t297;
    *(uint8_t*)0x7fff001fee76 = t298;
    *(uint8_t*)0x7fff001fee75 = t299;
    *(uint8_t*)0x7fff001fee74 = t300;
    *(uint8_t*)0x7fff001fee73 = t301;
    *(uint8_t*)0x7fff001fee72 = t302;
    *(uint8_t*)0x7fff001fee71 = t303;
    *(uint64_t*)0x7fff001fee70 = v7187;

    // 0x140bc27a1: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = 0x5e;
    *(uint8_t*)0x7fff001fee06 = 0x19;
    *(uint8_t*)0x7fff001fee05 = 0x5e;
    *(uint8_t*)0x7fff001fee04 = 0xde;
    *(uint8_t*)0x7fff001fee03 = 0xe1;
    *(uint8_t*)0x7fff001fee02 = 0xeb;
    *(uint8_t*)0x7fff001fee01 = 0x9c;
    *(uint64_t*)0x7fff001fee00 = v7224;

    // 0x140bc27c9: mov qword ptr [r15 + 0x88], rax
    *(uint8_t*)0x7fff001feecf = t304;
    *(uint8_t*)0x7fff001feece = t305;
    *(uint8_t*)0x7fff001feecd = t306;
    *(uint8_t*)0x7fff001feecc = t307;
    *(uint8_t*)0x7fff001feecb = t308;
    *(uint8_t*)0x7fff001feeca = t309;
    *(uint8_t*)0x7fff001feec9 = t310;
    *(uint64_t*)0x7fff001feec8 = v7292;

    // 0x140bc2804: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t311;
    *(uint8_t*)0x7fff001fedce = t312;
    *(uint8_t*)0x7fff001fedcd = t313;
    *(uint8_t*)0x7fff001fedcc = t314;
    *(uint8_t*)0x7fff001fedcb = t315;
    *(uint8_t*)0x7fff001fedca = t316;
    *(uint8_t*)0x7fff001fedc9 = t317;
    *(uint64_t*)0x7fff001fedc8 = v7352;

    // 0x140bc2818: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = t318;
    *(uint8_t*)0x7fff001fedc6 = t319;
    *(uint8_t*)0x7fff001fedc5 = t320;
    *(uint8_t*)0x7fff001fedc4 = t321;
    *(uint8_t*)0x7fff001fedc3 = t322;
    *(uint8_t*)0x7fff001fedc2 = t323;
    *(uint8_t*)0x7fff001fedc1 = t324;
    *(uint64_t*)0x7fff001fedc0 = v7376;

    // 0x140bc28a9: mov qword ptr [r15 + 0xe8], r9
    *(uint8_t*)0x7fff001fef2f = t325;
    *(uint8_t*)0x7fff001fef2e = t326;
    *(uint8_t*)0x7fff001fef2d = t327;
    *(uint8_t*)0x7fff001fef2c = t328;
    *(uint8_t*)0x7fff001fef2b = t329;
    *(uint8_t*)0x7fff001fef2a = t330;
    *(uint8_t*)0x7fff001fef29 = t331;
    *(uint64_t*)0x7fff001fef28 = v7544;

    // 0x140bc2928: mov qword ptr [r15 + 0xf0], r9
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v7680;

    // 0x140bc2977: mov qword ptr [r15 + 0x158], r9
    *(uint8_t*)0x7fff001fef9f = t332;
    *(uint8_t*)0x7fff001fef9e = t333;
    *(uint8_t*)0x7fff001fef9d = t334;
    *(uint8_t*)0x7fff001fef9c = t335;
    *(uint8_t*)0x7fff001fef9b = t336;
    *(uint8_t*)0x7fff001fef9a = t337;
    *(uint8_t*)0x7fff001fef99 = t338;
    *(uint64_t*)0x7fff001fef98 = v7749;

    // 0x140bc29bf: mov qword ptr [r15 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = t339;
    *(uint8_t*)0x7fff001fefb6 = t340;
    *(uint8_t*)0x7fff001fefb5 = t341;
    *(uint8_t*)0x7fff001fefb4 = t342;
    *(uint8_t*)0x7fff001fefb3 = t343;
    *(uint8_t*)0x7fff001fefb2 = t344;
    *(uint8_t*)0x7fff001fefb1 = t345;
    *(uint64_t*)0x7fff001fefb0 = v7850;

    // 0x140bc29ff: mov qword ptr [r15 + 0x198], rsi
    *(uint64_t*)0x7fff001fefd8 = v7915;

    // 0x1403a659d: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0x65;
    *(uint64_t*)0x7fff001fee38 = 0x1403a65a2;

    // 0x1403a65aa: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0x65;
    *(uint64_t*)0x7fff001feff8 = 0x1403a65ae;

    // 0x1401c07d6: push r15
    *(uint8_t*)0x7fff001feff7 = t346;
    *(uint8_t*)0x7fff001feff6 = t347;
    *(uint8_t*)0x7fff001feff5 = t348;
    *(uint8_t*)0x7fff001feff4 = t349;
    *(uint8_t*)0x7fff001feff3 = t350;
    *(uint8_t*)0x7fff001feff2 = t351;
    *(uint8_t*)0x7fff001feff1 = t352;
    *(uint64_t*)0x7fff001feff0 = v8130;

    // 0x1401c07d8: push r14
    *(uint8_t*)0x7fff001fefef = t353;
    *(uint8_t*)0x7fff001fefee = t354;
    *(uint8_t*)0x7fff001fefed = t355;
    *(uint8_t*)0x7fff001fefec = t356;
    *(uint8_t*)0x7fff001fefeb = t357;
    *(uint8_t*)0x7fff001fefea = t358;
    *(uint8_t*)0x7fff001fefe9 = t359;
    *(uint64_t*)0x7fff001fefe8 = v8106;

    // 0x1401c07da: push r13
    *(uint8_t*)0x7fff001fefe7 = t360;
    *(uint8_t*)0x7fff001fefe6 = t361;
    *(uint8_t*)0x7fff001fefe5 = t362;
    *(uint8_t*)0x7fff001fefe4 = t363;
    *(uint8_t*)0x7fff001fefe3 = t364;
    *(uint8_t*)0x7fff001fefe2 = t365;
    *(uint8_t*)0x7fff001fefe1 = t366;
    *(uint64_t*)0x7fff001fefe0 = v8128;

    // 0x1401c07dc: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v8104;

    // 0x1401c07de: push rsi
    *(uint8_t*)0x7fff001fefd7 = t367;
    *(uint8_t*)0x7fff001fefd6 = t368;
    *(uint8_t*)0x7fff001fefd5 = t369;
    *(uint8_t*)0x7fff001fefd4 = t370;
    *(uint8_t*)0x7fff001fefd3 = t371;
    *(uint8_t*)0x7fff001fefd2 = t372;
    *(uint8_t*)0x7fff001fefd1 = t373;
    *(uint64_t*)0x7fff001fefd0 = v8114;

    // 0x1401c07df: push rdi
    *(uint8_t*)0x7fff001fefcf = t374;
    *(uint8_t*)0x7fff001fefce = t375;
    *(uint8_t*)0x7fff001fefcd = t376;
    *(uint8_t*)0x7fff001fefcc = t377;
    *(uint8_t*)0x7fff001fefcb = t378;
    *(uint8_t*)0x7fff001fefca = t379;
    *(uint8_t*)0x7fff001fefc9 = t380;
    *(uint64_t*)0x7fff001fefc8 = v8146;

    // 0x1401c07e0: push rbp
    *(uint8_t*)0x7fff001fefc7 = t381;
    *(uint8_t*)0x7fff001fefc6 = t382;
    *(uint8_t*)0x7fff001fefc5 = t383;
    *(uint8_t*)0x7fff001fefc4 = t384;
    *(uint8_t*)0x7fff001fefc3 = t385;
    *(uint8_t*)0x7fff001fefc2 = t386;
    *(uint8_t*)0x7fff001fefc1 = t387;
    *(uint64_t*)0x7fff001fefc0 = v8136;

    // 0x1401c07e1: push rbx
    *(uint8_t*)0x7fff001fefbf = t388;
    *(uint8_t*)0x7fff001fefbe = t389;
    *(uint8_t*)0x7fff001fefbd = t390;
    *(uint8_t*)0x7fff001fefbc = t391;
    *(uint8_t*)0x7fff001fefbb = t392;
    *(uint8_t*)0x7fff001fefba = t393;
    *(uint8_t*)0x7fff001fefb9 = t394;
    *(uint64_t*)0x7fff001fefb8 = v8144;

    // 0x1401c07ef: mov qword ptr [rsp + 0x30], rdx
    *(uint8_t*)0x7fff001fef17 = t395;
    *(uint8_t*)0x7fff001fef16 = t396;
    *(uint8_t*)0x7fff001fef15 = t397;
    *(uint8_t*)0x7fff001fef14 = t398;
    *(uint8_t*)0x7fff001fef13 = t399;
    *(uint8_t*)0x7fff001fef12 = t400;
    *(uint8_t*)0x7fff001fef11 = t401;
    *(uint64_t*)0x7fff001fef10 = v8150;

    // 0x1401c08d6: call rax
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x1;
    *(uint8_t*)0x7fff001feedb = 0x40;
    *(uint8_t*)0x7fff001feeda = 0x1c;
    *(uint8_t*)0x7fff001feed9 = 0x8;
    *(uint64_t*)0x7fff001feed8 = 0x1401c08d8;

    // 0xc7ac146427047829: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t402;
    *(uint8_t*)0xc7ac146427047829 = t402;

    // 0xc7ac14642704782b: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t403;
    *(uint8_t*)0xc7ac146427047829 = t403;

    // 0xc7ac14642704782d: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t404;
    *(uint8_t*)0xc7ac146427047829 = t404;

    // 0xc7ac14642704782f: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t405;
    *(uint8_t*)0xc7ac146427047829 = t405;

    // 0xc7ac146427047831: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t406;
    *(uint8_t*)0xc7ac146427047829 = t406;

    // 0xc7ac146427047833: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t407;
    *(uint8_t*)0xc7ac146427047829 = t407;

    // 0xc7ac146427047835: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t408;
    *(uint8_t*)0xc7ac146427047829 = t408;

    // 0xc7ac146427047837: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t409;
    *(uint8_t*)0xc7ac146427047829 = t409;

    // 0xc7ac146427047839: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t410;
    *(uint8_t*)0xc7ac146427047829 = t410;

    // 0xc7ac14642704783b: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t411;
    *(uint8_t*)0xc7ac146427047829 = t411;

    // 0xc7ac14642704783d: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t412;
    *(uint8_t*)0xc7ac146427047829 = t412;

    // 0xc7ac14642704783f: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t413;
    *(uint8_t*)0xc7ac146427047829 = t413;

    // 0xc7ac146427047841: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t414;
    *(uint8_t*)0xc7ac146427047829 = t414;

    // 0xc7ac146427047843: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t415;
    *(uint8_t*)0xc7ac146427047829 = t415;

    // 0xc7ac146427047845: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t416;
    *(uint8_t*)0xc7ac146427047829 = t416;

    // 0xc7ac146427047847: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t417;
    *(uint8_t*)0xc7ac146427047829 = t417;

    // 0xc7ac146427047849: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t418;
    *(uint8_t*)0xc7ac146427047829 = t418;

    // 0xc7ac14642704784b: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t419;
    *(uint8_t*)0xc7ac146427047829 = t419;

    // 0xc7ac14642704784d: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t420;
    *(uint8_t*)0xc7ac146427047829 = t420;

    // 0xc7ac14642704784f: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t421;
    *(uint8_t*)0xc7ac146427047829 = t421;

    // 0xc7ac146427047851: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t422;
    *(uint8_t*)0xc7ac146427047829 = t422;

    // 0xc7ac146427047853: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t423;
    *(uint8_t*)0xc7ac146427047829 = t423;

    // 0xc7ac146427047855: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t424;
    *(uint8_t*)0xc7ac146427047829 = t424;

    // 0xc7ac146427047857: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t425;
    *(uint8_t*)0xc7ac146427047829 = t425;

    // 0xc7ac146427047859: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t426;
    *(uint8_t*)0xc7ac146427047829 = t426;

    // 0xc7ac14642704785b: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t427;
    *(uint8_t*)0xc7ac146427047829 = t427;

    // 0xc7ac14642704785d: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t428;
    *(uint8_t*)0xc7ac146427047829 = t428;

    // 0xc7ac14642704785f: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t429;
    *(uint8_t*)0xc7ac146427047829 = t429;

    // 0xc7ac146427047861: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t430;
    *(uint8_t*)0xc7ac146427047829 = t430;

    // 0xc7ac146427047863: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t431;
    *(uint8_t*)0xc7ac146427047829 = t431;

    // 0xc7ac146427047865: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t432;
    *(uint8_t*)0xc7ac146427047829 = t432;

    // 0xc7ac146427047867: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t433;
    *(uint8_t*)0xc7ac146427047829 = t433;

    // 0xc7ac146427047869: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t434;
    *(uint8_t*)0xc7ac146427047829 = t434;

    // 0xc7ac14642704786b: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t435;
    *(uint8_t*)0xc7ac146427047829 = t435;

    // 0xc7ac14642704786d: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t436;
    *(uint8_t*)0xc7ac146427047829 = t436;

    // 0xc7ac14642704786f: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t437;
    *(uint8_t*)0xc7ac146427047829 = t437;

    // 0xc7ac146427047871: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t438;
    *(uint8_t*)0xc7ac146427047829 = t438;

    // 0xc7ac146427047873: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t439;
    *(uint8_t*)0xc7ac146427047829 = t439;

    // 0xc7ac146427047875: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t440;
    *(uint8_t*)0xc7ac146427047829 = t440;

    // 0xc7ac146427047877: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t441;
    *(uint8_t*)0xc7ac146427047829 = t441;

    // 0xc7ac146427047879: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t442;
    *(uint8_t*)0xc7ac146427047829 = t442;

    // 0xc7ac14642704787b: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t443;
    *(uint8_t*)0xc7ac146427047829 = t443;

    // 0xc7ac14642704787d: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t444;
    *(uint8_t*)0xc7ac146427047829 = t444;
```
