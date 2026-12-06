# Devirtualized pseudocode — chain driver_140443da0

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140443da0` |
| seed | `0xd6d915e351e04330` |
| insns_emulated | `3920` |
| expected_insns | `1263` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1446` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1171 |
| raw mem_writes | 6660 |
| stmts after lifting | 2725 |
| constant-only writes before fold | 1617 |
| constant-only writes after fold  | 1617 |
| byte-stores coalesced | 139 |
| stmts killed by DCE | 800 |
| CSE duplicate RHS avoided | 60 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.44 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x67
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x1448
```

## CSE common sub-expressions

```
    t1 = zext<?>(v2798)
    t2 = (v2803 - v2794)
    t3 = zext<?>(v2958)
    t4 = (v3020 * v2959)
    t5 = (v3064 - v3022)
    t6 = (v3080 + v3022)
    t7 = (v3099 + v3116)
    t8 = (v3369 * v3751)
    t9 = (v3776 - v3758)
   t10 = (v3758 + v3766)
   t11 = (v3961 * v3762)
   t12 = (v3980 - v3976)
   t13 = (v3976 + v3766)
   t14 = (v3926 * v3963)
   t15 = (v4017 - v4013)
   t16 = (v4013 + v3766)
   t17 = (v3953 * v3963)
   t18 = (v3992 + v4046)
   t19 = (v3778 - v4046)
   t20 = (v4603 * v3762)
   t21 = (v4629 + v4617)
   t22 = (v3501 + v3245)
   t23 = (v4772 - v4753)
   t24 = (v4780 - v4768)
   t25 = (v6217 ^ v6213)
   t26 = (v6219 * v6213)
   t27 = (v6230 >> 0x3c)
   t28 = (v6239 >> 0x20)
   t29 = (v6241 >> (zext<64>(extract<7:0>(v6232)) & 0x3f))
   t30 = (v6248 ^ v6226)
   t31 = (v6264 ^ v6262)
   t32 = (v6268 * v6262)
   t33 = (v6279 >> 0x3c)
   t34 = (v6288 >> 0x20)
   t35 = (v6290 >> (zext<64>(extract<7:0>(v6281)) & 0x3f))
   t36 = (v6255 * v6213)
   t37 = (v6297 ^ v6275)
   t38 = (v6308 * v6262)
   t39 = (v6315 ^ v6304)
   t40 = concat(0x0, ((v6364 == 1) ? 0x1 : 0x0))
   t41 = (v6374 ^ v6372)
   t42 = (v6376 * v6372)
   t43 = (v6387 >> 0x3c)
   t44 = (v6396 >> 0x20)
   t45 = (v6398 >> (zext<64>(extract<7:0>(v6389)) & 0x3f))
   t46 = (v6405 ^ v6383)
   t47 = (v6412 * v6372)
   t48 = (v6419 ^ v6304)
   t49 = concat(0x0, ((v6445 == 1) ? 0x1 : 0x0))
   t50 = (v6466 ^ v6464)
   t51 = (v6468 * v6464)
   t52 = (v6479 >> 0x3c)
   t53 = (v6488 >> 0x20)
   t54 = (v6490 >> (zext<64>(extract<7:0>(v6481)) & 0x3f))
   t55 = (v6497 ^ v6475)
   t56 = (v6529 * v6464)
   t57 = zext<?>(v6540)
   t58 = concat(extract<63:8>(v6541), (((v6364 == 1) ? 0x1 : 0x0) & ((v6445 == 1) ? 0x1 : 0x0)))
   t59 = concat(extract<63:8>(v6541), 0x0)
   t60 = (v6536 ^ v6304)
   t61 = concat(0x0, ((v6579 == 1) ? 0x1 : 0x0))
   t62 = zext<?>(v6583)
   t63 = (v6595 ^ v6593)
   t64 = (v6597 * v6593)
   t65 = (v6608 >> 0x3c)
   t66 = (v6617 >> 0x20)
   t67 = (v6619 >> (zext<64>(extract<7:0>(v6610)) & 0x3f))
   t68 = (v6626 ^ v6604)
   t69 = (v6673 * v6593)
   t70 = (v6680 ^ v6304)
   t71 = (v6702 - v5819)
   t72 = (v6736 + v6728)
   t73 = (v6856 + v6864)
   t74 = (v6896 - v6883)
   t75 = (v6912 + v6904)
   t76 = (v6922 * v6864)
   t77 = (v6883 + v6936)
   t78 = (v6866 - v6951)
   t79 = (v6924 + v6868)
   t80 = (v6976 - v6883)
   t81 = (v6984 - v6936)
   t82 = (v6928 - v6883)
   t83 = (v7012 - v6936)
   t84 = (v7044 + v7036)
   t85 = zext<?>(v7089)
   t86 = zext<?>(v7092)
   t87 = zext<?>(v7100)
   t88 = zext<?>(v7111)
   t89 = zext<?>(v7116)
   t90 = zext<?>(v7124)
   t91 = zext<?>(v7133)
   t92 = zext<?>(v7136)
   t93 = zext<?>(v7145)
   t94 = (v7153 >> 0x1e)
   t95 = (v7162 >> 0x1d)
   t96 = zext<?>(v7171)
   t97 = concat(0x0, ((v7188 == 1) ? 0x1 : 0x0))
   t98 = concat(0x0, (((~(v7205) & ~(v7209)) == 1) ? 0x1 : 0x0))
   t99 = zext<?>(v7230)
  t100 = zext<?>(v7241)
  t101 = zext<?>(v7246)
  t102 = zext<?>(v7254)
  t103 = zext<?>(v7263)
  t104 = zext<?>(v7272)
  t105 = (v7264 << 0x1e)
  t106 = (v7146 | v7280)
  t107 = (v7294 >> 0x3c)
  t108 = concat(0x181ecc, ((v7305 == 1) ? 0x1 : 0x0))
  t109 = concat(extract<63:8>(v7231), ((v7318 == 1) ? 0x1 : 0x0))
  t110 = concat(0x0, (((v7188 == 1) ? 0x1 : 0x0) & ((v7318 == 1) ? 0x1 : 0x0)))
  t111 = concat(0x0, ((((v7188 == 1) ? 0x1 : 0x0) & ((v7318 == 1) ? 0x1 : 0x0)) | ((v7305 == 1) ? 0x1 : 0x0)))
  t112 = concat(0x0, (((((v7188 == 1) ? 0x1 : 0x0) & ((v7318 == 1) ? 0x1 : 0x0)) | ((v7305 == 1) ? 0x1 : 0x0)) + extract<7:0>(v7296)))
  t113 = concat(extract<63:8>(v7296), (((~(v7346) & ~(v7350)) == 1) ? 0x1 : 0x0))
  t114 = zext<?>(v7371)
  t115 = zext<?>(v7380)
  t116 = concat(extract<63:8>(v7381), ((v7394 == 1) ? 0x1 : 0x0))
  t117 = concat(0x0, ((((~(v7205) & ~(v7209)) == 1) ? 0x1 : 0x0) & ((v7394 == 1) ? 0x1 : 0x0)))
  t118 = concat(0x0, (((((~(v7205) & ~(v7209)) == 1) ? 0x1 : 0x0) & ((v7394 == 1) ? 0x1 : 0x0)) | (((~(v7346) & ~(v7350)) == 1) ? 0x1 : 0x0)))
  t119 = concat(0x0, ((((((v7188 == 1) ? 0x1 : 0x0) & ((v7318 == 1) ? 0x1 : 0x0)) | ((v7305 == 1) ? 0x1 : 0x0)) + extract<7:0>(v7296)) - (((((~(v7205) & ~(v7209)) == 1) ? 0x1 : 0x0) & ((v7394 == 1) ? 0x1 : 0x0)) | (((~(v7346) & ~(v7350)) == 1) ? 0x1 : 0x0))))
  t120 = (v7420 & v7287)
  t121 = (v7422 + v6856)
  t122 = zext<?>(v7438)
  t123 = (v7439 << 0x3c)
  t124 = (v7429 + v7441)
  t125 = (v7448 - v6883)
  t126 = (v7456 - v6936)
  t127 = (v7472 + v6951)
  t128 = (v7538 + v7530)
  t129 = zext<?>(v7573)
  t130 = zext<?>(v7576)
  t131 = (v7577 + v7577)
  t132 = (v7087 + v7592)
  t133 = (v7594 - v7584)
  t134 = (v7596 & v7606)
  t135 = (v7615 >> 0x21)
  t136 = (v7087 >> 0x20)
  t137 = zext<?>(v7631)
  t138 = zext<?>(v7647)
  t139 = (v7598 & v7606)
  t140 = zext<?>(v7671)
  t141 = zext<?>(v7680)
  t142 = (v7681 << 0x21)
  t143 = (v7689 | v7656)
  t144 = (v7703 - v7696)
  t145 = (v7719 - v7696)
  t146 = (v7721 - v7715)
  t147 = (v7739 + v7737)
  t148 = (v7696 + v7715)
  t149 = (v7705 - v7715)
  t150 = (v7749 + v7765)
  t151 = (v7757 - v7765)
  t152 = zext<?>(v7853)
  t153 = concat(extract<63:8>(v7854), (((v6579 == 1) ? 0x1 : 0x0) & ((v6364 == 1) ? 0x1 : 0x0)))
  t154 = concat(extract<63:8>(v7854), 0x0)
  t155 = (v8161 - v8154)
  t156 = (v8171 + v8163)
  t157 = concat(extract<63:8>(v8325), (extract<7:0>(v2958) ^ 0x1))
  t158 = zext<?>(v8425)
  t159 = zext<?>(v8428)
  t160 = (v8445 | v8429)
  t161 = (v8452 * v8275)
  t162 = (v8465 + v8459)
  t163 = (v8688 * v8690)
  t164 = (v8690 + v8680)
  t165 = (v8704 + v8680)
  t166 = (v8692 + v8680)
  t167 = (v8706 - v8736)
  t168 = (v8714 - v8736)
  t169 = (v8670 - v8736)
  t170 = (v8736 + v8750)
  t171 = (v8754 - v8750)
  t172 = (v8762 - v8750)
  t173 = (v8696 - v8770)
  t174 = (v8840 + v8832)
  t175 = (v8882 + v8770)
  t176 = (v8922 + v8914)
  t177 = (v8999 - v8977)
  t178 = (v9049 + v9047)
  t179 = extract<63:56>(v2048)
  t180 = extract<55:48>(v2048)
  t181 = extract<47:40>(v2048)
  t182 = extract<39:32>(v2048)
  t183 = extract<31:24>(v2048)
  t184 = extract<23:16>(v2048)
  t185 = extract<15:8>(v2048)
  t186 = extract<63:56>(v2050)
  t187 = extract<55:48>(v2050)
  t188 = extract<47:40>(v2050)
  t189 = extract<39:32>(v2050)
  t190 = extract<31:24>(v2050)
  t191 = extract<23:16>(v2050)
  t192 = extract<15:8>(v2050)
  t193 = extract<63:56>(v2054)
  t194 = extract<55:48>(v2054)
  t195 = extract<47:40>(v2054)
  t196 = extract<39:32>(v2054)
  t197 = extract<31:24>(v2054)
  t198 = extract<23:16>(v2054)
  t199 = extract<15:8>(v2054)
  t200 = extract<63:56>(v2058)
  t201 = extract<55:48>(v2058)
  t202 = extract<47:40>(v2058)
  t203 = extract<39:32>(v2058)
  t204 = extract<31:24>(v2058)
  t205 = extract<23:16>(v2058)
  t206 = extract<15:8>(v2058)
  t207 = extract<63:56>(v2056)
  t208 = extract<55:48>(v2056)
  t209 = extract<47:40>(v2056)
  t210 = extract<39:32>(v2056)
  t211 = extract<31:24>(v2056)
  t212 = extract<23:16>(v2056)
  t213 = extract<15:8>(v2056)
  t214 = extract<63:56>(v2051)
  t215 = extract<55:48>(v2051)
  t216 = extract<47:40>(v2051)
  t217 = extract<39:32>(v2051)
  t218 = extract<31:24>(v2051)
  t219 = extract<23:16>(v2051)
  t220 = extract<15:8>(v2051)
  t221 = extract<63:56>(v2053)
  t222 = extract<55:48>(v2053)
  t223 = extract<47:40>(v2053)
  t224 = extract<39:32>(v2053)
  t225 = extract<31:24>(v2053)
  t226 = extract<23:16>(v2053)
  t227 = extract<15:8>(v2053)
  t228 = extract<63:56>(v2055)
  t229 = extract<55:48>(v2055)
  t230 = extract<47:40>(v2055)
  t231 = extract<39:32>(v2055)
  t232 = extract<31:24>(v2055)
  t233 = extract<23:16>(v2055)
  t234 = extract<15:8>(v2055)
  t235 = extract<63:56>(v2057)
  t236 = extract<55:48>(v2057)
  t237 = extract<47:40>(v2057)
  t238 = extract<39:32>(v2057)
  t239 = extract<31:24>(v2057)
  t240 = extract<23:16>(v2057)
  t241 = extract<15:8>(v2057)
  t242 = extract<63:56>(v2403)
  t243 = extract<55:48>(v2403)
  t244 = extract<47:40>(v2403)
  t245 = extract<39:32>(v2403)
  t246 = extract<31:24>(v2403)
  t247 = extract<23:16>(v2403)
  t248 = extract<15:8>(v2403)
  t249 = extract<63:56>(v2059)
  t250 = extract<55:48>(v2059)
  t251 = extract<47:40>(v2059)
  t252 = extract<39:32>(v2059)
  t253 = extract<31:24>(v2059)
  t254 = extract<23:16>(v2059)
  t255 = extract<15:8>(v2059)
  t256 = extract<63:56>(v2049)
  t257 = extract<55:48>(v2049)
  t258 = extract<47:40>(v2049)
  t259 = extract<39:32>(v2049)
  t260 = extract<31:24>(v2049)
  t261 = extract<23:16>(v2049)
  t262 = extract<15:8>(v2049)
  t263 = extract<31:0>(v2057)
  t264 = (v2798 >> 0x1f)
  t265 = extract<63:56>(v2959)
  t266 = extract<55:48>(v2959)
  t267 = extract<47:40>(v2959)
  t268 = extract<39:32>(v2959)
  t269 = extract<31:24>(v2958)
  t270 = extract<23:16>(v2958)
  t271 = extract<15:8>(v2958)
  t272 = extract<63:56>(v3152)
  t273 = extract<55:48>(v3152)
  t274 = extract<47:40>(v3152)
  t275 = extract<39:32>(v3152)
  t276 = extract<31:24>(v3152)
  t277 = extract<23:16>(v3152)
  t278 = extract<15:8>(v3152)
  t279 = extract<63:56>(v3165)
  t280 = extract<55:48>(v3165)
  t281 = extract<47:40>(v3165)
  t282 = extract<39:32>(v3165)
  t283 = extract<31:24>(v3165)
  t284 = extract<23:16>(v3165)
  t285 = extract<15:8>(v3165)
  t286 = extract<63:56>(v3178)
  t287 = extract<55:48>(v3178)
  t288 = extract<47:40>(v3178)
  t289 = extract<39:32>(v3178)
  t290 = extract<31:24>(v3178)
  t291 = extract<23:16>(v3178)
  t292 = extract<15:8>(v3178)
  t293 = extract<63:56>(v3219)
  t294 = extract<55:48>(v3219)
  t295 = extract<47:40>(v3219)
  t296 = extract<39:32>(v3219)
  t297 = extract<31:24>(v3219)
  t298 = extract<23:16>(v3219)
  t299 = extract<15:8>(v3219)
  t300 = extract<63:56>(v3245)
  t301 = extract<55:48>(v3245)
  t302 = extract<47:40>(v3245)
  t303 = extract<39:32>(v3245)
  t304 = extract<31:24>(v3245)
  t305 = extract<23:16>(v3245)
  t306 = extract<15:8>(v3245)
  t307 = extract<63:56>(v3258)
  t308 = extract<55:48>(v3258)
  t309 = extract<47:40>(v3258)
  t310 = extract<39:32>(v3258)
  t311 = extract<31:24>(v3258)
  t312 = extract<23:16>(v3258)
  t313 = extract<15:8>(v3258)
  t314 = extract<63:56>(v3271)
  t315 = extract<55:48>(v3271)
  t316 = extract<47:40>(v3271)
  t317 = extract<39:32>(v3271)
  t318 = extract<31:24>(v3271)
  t319 = extract<23:16>(v3271)
  t320 = extract<15:8>(v3271)
  t321 = extract<63:56>(v3310)
  t322 = extract<55:48>(v3310)
  t323 = extract<47:40>(v3310)
  t324 = extract<39:32>(v3310)
  t325 = extract<31:24>(v3310)
  t326 = extract<23:16>(v3310)
  t327 = extract<15:8>(v3310)
  t328 = extract<63:56>(v3788)
  t329 = extract<55:48>(v3788)
  t330 = extract<47:40>(v3788)
  t331 = extract<39:32>(v3788)
  t332 = extract<31:24>(v3788)
  t333 = extract<23:16>(v3788)
  t334 = extract<15:8>(v3788)
  t335 = extract<63:56>(v3807)
  t336 = extract<55:48>(v3807)
  t337 = extract<47:40>(v3807)
  t338 = extract<39:32>(v3807)
  t339 = extract<31:24>(v3807)
  t340 = extract<23:16>(v3807)
  t341 = extract<15:8>(v3807)
  t342 = extract<63:56>(v3762)
  t343 = extract<55:48>(v3762)
  t344 = extract<47:40>(v3762)
  t345 = extract<39:32>(v3762)
  t346 = extract<63:56>(v3994)
  t347 = extract<55:48>(v3994)
  t348 = extract<47:40>(v3994)
  t349 = extract<39:32>(v3994)
  t350 = extract<31:24>(v3994)
  t351 = extract<23:16>(v3994)
  t352 = extract<15:8>(v3994)
  t353 = extract<63:56>(v4027)
  t354 = extract<55:48>(v4027)
  t355 = extract<47:40>(v4027)
  t356 = extract<39:32>(v4027)
  t357 = extract<31:24>(v4027)
  t358 = extract<23:16>(v4027)
  t359 = extract<15:8>(v4027)
  t360 = extract<63:56>(v4050)
  t361 = extract<55:48>(v4050)
  t362 = extract<47:40>(v4050)
  t363 = extract<39:32>(v4050)
  t364 = extract<31:24>(v4050)
  t365 = extract<23:16>(v4050)
  t366 = extract<15:8>(v4050)
  t367 = extract<63:56>(v4077)
  t368 = extract<55:48>(v4077)
  t369 = extract<47:40>(v4077)
  t370 = extract<39:32>(v4077)
  t371 = extract<31:24>(v4077)
  t372 = extract<23:16>(v4077)
  t373 = extract<15:8>(v4077)
  t374 = extract<63:56>(v4092)
  t375 = extract<55:48>(v4092)
  t376 = extract<47:40>(v4092)
  t377 = extract<39:32>(v4092)
  t378 = extract<31:24>(v4092)
  t379 = extract<23:16>(v4092)
  t380 = extract<15:8>(v4092)
  t381 = extract<63:56>(v4107)
  t382 = extract<55:48>(v4107)
  t383 = extract<47:40>(v4107)
  t384 = extract<39:32>(v4107)
  t385 = extract<31:24>(v4107)
  t386 = extract<23:16>(v4107)
  t387 = extract<15:8>(v4107)
  t388 = (v6349 - v6356)
  t389 = ((v6364 == 1) ? 0x1 : 0x0)
  t390 = (v6423 - v6430)
  t391 = extract<31:0>(v6366)
  t392 = (v6557 - v6564)
  t393 = extract<31:0>(v6581)
  t394 = ((v6579 == 1) ? 0x1 : 0x0)
  t395 = extract<63:56>(v6684)
  t396 = extract<55:48>(v6684)
  t397 = extract<47:40>(v6684)
  t398 = extract<39:32>(v6684)
  t399 = extract<31:24>(v6684)
  t400 = extract<23:16>(v6684)
  t401 = extract<15:8>(v6684)
  t402 = extract<63:56>(v6883)
  t403 = extract<55:48>(v6883)
  t404 = extract<47:40>(v6883)
  t405 = extract<39:32>(v6883)
  t406 = extract<31:24>(v6883)
  t407 = extract<23:16>(v6883)
  t408 = extract<15:8>(v6883)
  t409 = extract<63:56>(v6951)
  t410 = extract<55:48>(v6951)
  t411 = extract<47:40>(v6951)
  t412 = extract<39:32>(v6951)
  t413 = extract<31:24>(v6951)
  t414 = extract<23:16>(v6951)
  t415 = extract<15:8>(v6951)
  t416 = extract<31:0>(v7087)
  t417 = (v7089 & 0x1d8ca58c)
  t418 = (v7092 + v7092)
  t419 = extract<31:0>((v7087 + v7109))
  t420 = (v7111 & 0x3fffffff)
  t421 = -(v7100)
  t422 = extract<31:0>((v7087 + v7125))
  t423 = (v7133 + 0x3d8ca58c)
  t424 = (v7136 & 0x3fffffff)
  t425 = (extract<31:0>(v7164) & 0x303d9859)
  t426 = (v7116 - 0x3d8ca58c)
  t427 = (v7145 - v7116)
  t428 = (extract<31:0>(v7155) + extract<31:0>(v7194))
  t429 = extract<31:0>((v7231 + v7239))
  t430 = (v7241 & 0x3fffffff)
  t431 = (v7241 - v7171)
  t432 = (v7254 - extract<31:0>(v7211))
  t433 = (0x3fffffff & v7263)
  t434 = (v7246 - 0x181ecc2c)
  t435 = (v7230 & 0x3fffffff)
  t436 = (v7272 - v7246)
  t437 = (v7171 + extract<31:0>(v7211))
  t438 = -(v7371)
  t439 = (v7380 & 0x3fffffff)
  t440 = ((((((v7188 == 1) ? 0x1 : 0x0) & ((v7318 == 1) ? 0x1 : 0x0)) | ((v7305 == 1) ? 0x1 : 0x0)) + extract<7:0>(v7296)) - (((((~(v7205) & ~(v7209)) == 1) ? 0x1 : 0x0) & ((v7394 == 1) ? 0x1 : 0x0)) | (((~(v7346) & ~(v7350)) == 1) ? 0x1 : 0x0)))
  t441 = zext<?>(v7437)
  t442 = extract<63:56>(v7554)
  t443 = extract<55:48>(v7554)
  t444 = extract<47:40>(v7554)
  t445 = extract<39:32>(v7554)
  t446 = extract<31:24>(v7554)
  t447 = extract<23:16>(v7554)
  t448 = extract<15:8>(v7554)
  t449 = (v7573 & 0x46c080dd)
  t450 = (extract<31:0>(v7624) & 0x18ef90cd)
  t451 = (v7608 - v7592)
  t452 = (extract<31:0>(v7617) + zext<?>(v7641))
  t453 = (v7608 - v7656)
  t454 = (v7647 - (v7631 + zext<?>(v7665)))
  t455 = (v7671 + 0xc77c866)
  t456 = extract<63:56>(v8363)
  t457 = extract<55:48>(v8363)
  t458 = extract<47:40>(v8363)
  t459 = extract<39:32>(v8363)
  t460 = extract<31:24>(v8363)
  t461 = extract<23:16>(v8363)
  t462 = extract<15:8>(v8363)
  t463 = extract<63:56>(v7816)
  t464 = extract<55:48>(v7816)
  t465 = extract<47:40>(v7816)
  t466 = extract<39:32>(v7816)
  t467 = extract<31:24>(v7816)
  t468 = extract<23:16>(v7816)
  t469 = extract<15:8>(v7816)
  t470 = (extract<7:0>(v2958) ^ 0x1)
  t471 = zext<?>(v8424)
  t472 = (v8425 & 0x1)
  t473 = extract<63:56>(v8473)
  t474 = extract<55:48>(v8473)
  t475 = extract<47:40>(v8473)
  t476 = extract<39:32>(v8473)
  t477 = extract<31:24>(v8473)
  t478 = extract<23:16>(v8473)
  t479 = extract<15:8>(v8473)
  t480 = extract<63:56>(v8524)
  t481 = extract<55:48>(v8524)
  t482 = extract<47:40>(v8524)
  t483 = extract<39:32>(v8524)
  t484 = extract<31:24>(v8524)
  t485 = extract<23:16>(v8524)
  t486 = extract<15:8>(v8524)
  t487 = extract<63:56>(v8555)
  t488 = extract<55:48>(v8555)
  t489 = extract<47:40>(v8555)
  t490 = extract<39:32>(v8555)
  t491 = extract<31:24>(v8555)
  t492 = extract<23:16>(v8555)
  t493 = extract<15:8>(v8555)
  t494 = extract<63:56>(v8932)
  t495 = extract<55:48>(v8932)
  t496 = extract<47:40>(v8932)
  t497 = extract<39:32>(v8932)
  t498 = extract<31:24>(v8932)
  t499 = extract<23:16>(v8932)
  t500 = extract<15:8>(v8932)
  t501 = extract<7:0>(v9368)
  t502 = (0x2 * extract<7:0>(v9368))
  t503 = (0x3 * extract<7:0>(v9368))
  t504 = (0x4 * extract<7:0>(v9368))
  t505 = (0x5 * extract<7:0>(v9368))
  t506 = (0x6 * extract<7:0>(v9368))
  t507 = (0x7 * extract<7:0>(v9368))
  t508 = (0x8 * extract<7:0>(v9368))
  t509 = (0x9 * extract<7:0>(v9368))
  t510 = (0xa * extract<7:0>(v9368))
  t511 = (0xb * extract<7:0>(v9368))
  t512 = (0xc * extract<7:0>(v9368))
  t513 = (0xd * extract<7:0>(v9368))
  t514 = (0xe * extract<7:0>(v9368))
  t515 = (0xf * extract<7:0>(v9368))
  t516 = (0x10 * extract<7:0>(v9368))
  t517 = (0x11 * extract<7:0>(v9368))
  t518 = (0x12 * extract<7:0>(v9368))
  t519 = (0x13 * extract<7:0>(v9368))
  t520 = (0x14 * extract<7:0>(v9368))
  t521 = (0x15 * extract<7:0>(v9368))
  t522 = (0x16 * extract<7:0>(v9368))
  t523 = (0x17 * extract<7:0>(v9368))
  t524 = (0x18 * extract<7:0>(v9368))
  t525 = (0x19 * extract<7:0>(v9368))
  t526 = (0x1a * extract<7:0>(v9368))
  t527 = (0x1b * extract<7:0>(v9368))
  t528 = (0x1c * extract<7:0>(v9368))
  t529 = (0x1d * extract<7:0>(v9368))
  t530 = (0x1e * extract<7:0>(v9368))
  t531 = (0x1f * extract<7:0>(v9368))
  t532 = (0x20 * extract<7:0>(v9368))
  t533 = (0x21 * extract<7:0>(v9368))
  t534 = (0x22 * extract<7:0>(v9368))
  t535 = (0x23 * extract<7:0>(v9368))
  t536 = (0x24 * extract<7:0>(v9368))
  t537 = (0x25 * extract<7:0>(v9368))
  t538 = (0x26 * extract<7:0>(v9368))
  t539 = (0x27 * extract<7:0>(v9368))
  t540 = (0x28 * extract<7:0>(v9368))
  t541 = (0x29 * extract<7:0>(v9368))
  t542 = (0x2a * extract<7:0>(v9368))
  t543 = (0x2b * extract<7:0>(v9368))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14005d078: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140b41fd5: mov rbp, rsp
    rbp = v2770;

    // 0x140b41fdf: mov r14, r12
    r14 = v2673;

    // 0x140b41fe2: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x140b41fe7: mov rdi, qword ptr [r12 + 0xa8]
    rdi = v2315;

    // 0x140b41fef: mov r9d, dword ptr [r12 + 0x120]
    r9 = t1;

    // 0x140b41ffe: mov rdx, rcx
    rdx = v2801;

    // 0x140b42001: mov r15, rcx
    r15 = v2801;

    // 0x140b42004: sub rdx, rax
    rdx = t2;

    // 0x140b42007: mov rsi, qword ptr [r12 + 0x198]
    rsi = v2731;

    // 0x140b42023: mov r11, r8
    r11 = v2834;

    // 0x140b42041: mov r10, r8
    r10 = v2866;

    // 0x140b42073: mov r8, rsi
    r8 = v2815;

    // 0x140b42085: or rcx, r10
    rcx = v2868;

    // 0x140b42099: shr r9d, 0x1f
    r9 = t3;

    // 0x140b420a4: mov rdx, rdi
    rdx = v2796;

    // 0x140b420bb: mov r10, rdi
    r10 = v2796;

    // 0x140b420cf: imul rdi, r9
    rdi = t4;

    // 0x140b420ef: sub rdx, rdi
    rdx = t5;

    // 0x140b420fc: add rsi, rdi
    rsi = t6;

    // 0x140b420ff: mov r9, r11
    r9 = v2836;

    // 0x140b42102: or r9, rbx
    r9 = v3107;

    // 0x140b42105: imul rdx, r9
    rdx = v3072;

    // 0x140b42109: add rsi, rdx
    rsi = t7;

    // 0x140b42113: mov rdx, qword ptr [r14]
    rdx = v2710;

    // 0x140b4211d: mov rdx, qword ptr [r14 + 8]
    rdx = v2048;

    // 0x140b42125: mov rdx, qword ptr [r14 + 0x30]
    rdx = v2050;

    // 0x140b42130: mov rdx, qword ptr [r14 + 0x88]
    rdx = v2058;

    // 0x140b4213e: mov r13, qword ptr [r14 + 0xc0]
    r13 = v2390;

    // 0x140b42161: mov rdx, qword ptr [r14 + 0xe8]
    rdx = v2051;

    // 0x140b4216f: mov rdx, qword ptr [r14 + 0xf0]
    rdx = v2406;

    // 0x140b4217d: mov rdx, qword ptr [r14 + 0x100]
    rdx = v2055;

    // 0x140b4218b: mov rdx, qword ptr [r14 + 0x150]
    rdx = v2403;

    // 0x140b42199: mov rdx, qword ptr [r14 + 0x158]
    rdx = v2059;

    // 0x140b421c3: mov rdx, qword ptr [r14 + 0x170]
    rdx = v2049;

    // 0x140b4221a: mov rbx, rsi
    rbx = v3377;

    // 0x140b4221d: xor rbx, rdi
    rbx = v3384;

    // 0x140b42224: mov rcx, rbx
    rcx = v3395;

    // 0x140b4222b: mov r11, rbx
    r11 = v3395;

    // 0x140b4223f: mov r15, rsi
    r15 = v3377;

    // 0x140b42242: xor r15, r14
    r15 = v3424;

    // 0x140b42249: mov rcx, r15
    rcx = v3435;

    // 0x140b42250: mov r10, r15
    r10 = v3435;

    // 0x140b42272: mov r15, r13
    r15 = v3191;

    // 0x140b4227f: add rdx, rdi
    rdx = v3501;

    // 0x140b422b1: mov rbx, rsi
    rbx = v3377;

    // 0x140b422b4: xor rbx, r11
    rbx = v3562;

    // 0x140b422bb: mov rcx, rbx
    rcx = v3573;

    // 0x140b422c2: mov r14, rbx
    r14 = v3573;

    // 0x140b422fc: xor rsi, r11
    rsi = v3646;

    // 0x140b42303: mov rcx, rsi
    rcx = v3655;

    // 0x140b4230a: mov rbx, rsi
    rbx = v3655;

    // 0x140b4234b: or ecx, dword ptr [rbp - 0xb8]
    rcx = t3;

    // 0x140b42351: imul rax, rcx
    rax = t8;

    // 0x140b42355: mov rbx, rcx
    rbx = v3751;

    // 0x140b42369: mov rsi, rcx
    rsi = v3768;

    // 0x140b4236c: mov r11, rcx
    r11 = v3768;

    // 0x140b4236f: sub rsi, rax
    rsi = t9;

    // 0x140b42372: add rax, r13
    rax = t10;

    // 0x140b42379: imul rsi, r9
    rsi = v3780;

    // 0x140b423b6: mov r10, qword ptr [rbp - 0x18]
    r10 = v3331;

    // 0x140b42404: mov rcx, rax
    rcx = v3899;

    // 0x140b42407: mov r14, rbx
    r14 = v3762;

    // 0x140b4240e: imul rcx, rbx
    rcx = t11;

    // 0x140b42412: mov rax, r11
    rax = v3778;

    // 0x140b42415: sub rax, rcx
    rax = t12;

    // 0x140b42418: mov rbx, rax
    rbx = v3982;

    // 0x140b4241b: mov rax, r13
    rax = v3766;

    // 0x140b4241e: add rcx, r13
    rcx = t13;

    // 0x140b42425: imul rsi, r14
    rsi = t14;

    // 0x140b42429: mov rcx, r11
    rcx = v3778;

    // 0x140b4242c: sub rcx, rsi
    rcx = t15;

    // 0x140b4242f: add rsi, r13
    rsi = t16;

    // 0x140b42436: imul r10, r14
    r10 = t17;

    // 0x140b4243a: add rax, r10
    rax = t18;

    // 0x140b42441: sub r11, r10
    r11 = t19;

    // 0x140b42444: imul rbx, r9
    rbx = v3990;

    // 0x140b4244c: imul rcx, r9
    rcx = v4019;

    // 0x140b42454: imul r11, r9
    r11 = v4069;

    // 0x140b42469: mov r13, r8
    r13 = v2921;

    // 0x140b424a8: mov r14, r10
    r14 = v4179;

    // 0x140b424ab: xor r14, rbx
    r14 = v4181;

    // 0x140b424b2: mov rcx, r14
    rcx = v4192;

    // 0x140b424b9: mov r11, r14
    r11 = v4192;

    // 0x140b424e1: mov r14, r10
    r14 = v4179;

    // 0x140b424e4: xor r14, r8
    r14 = v4242;

    // 0x140b424eb: mov rcx, r14
    rcx = v4253;

    // 0x140b424f2: mov rbx, r14
    rbx = v4253;

    // 0x140b4251d: mov r14, r10
    r14 = v4179;

    // 0x140b42520: xor r14, r11
    r14 = v4309;

    // 0x140b42527: mov rcx, r14
    rcx = v4320;

    // 0x140b4252e: mov r15, r14
    r15 = v4320;

    // 0x140b4257a: or rcx, r8
    rcx = v4302;

    // 0x140b42592: mov r14, r10
    r14 = v4179;

    // 0x140b42595: xor r14, r8
    r14 = v4444;

    // 0x140b4259c: mov rcx, r14
    rcx = v4455;

    // 0x140b425a3: mov r15, r14
    r15 = v4455;

    // 0x140b425d5: mov rcx, r8
    rcx = v4531;

    // 0x140b425d8: imul rcx, r9
    rcx = v4223;

    // 0x140b42622: mov r12, qword ptr [rbp - 0xd8]
    r12 = v2898;

    // 0x140b42629: imul r11, r12
    r11 = v4576;

    // 0x140b4262d: imul rax, qword ptr [rbp - 0x10]
    rax = t20;

    // 0x140b42638: add r9, rax
    r9 = t21;

    // 0x140b4264b: mov r15, qword ptr [rbp - 0x88]
    r15 = v2866;

    // 0x140b42659: sub rax, r9
    rax = v4668;

    // 0x140b42676: add rsi, r9
    rsi = v4710;

    // 0x140b42679: mov r9, qword ptr [rbp - 0x80]
    r9 = v3043;

    // 0x140b42681: add rsi, r14
    rsi = v4718;

    // 0x140b4269b: imul rdx, r12
    rdx = v4760;

    // 0x140b4269f: add rdi, qword ptr [rbp - 0xf0]
    rdi = t22;

    // 0x140b426a6: sub rdi, rax
    rdi = t23;

    // 0x140b426a9: sub rdi, rdx
    rdi = t24;

    // 0x140b426c3: sub rax, rdi
    rax = v4817;

    // 0x140b426da: add rdx, rdi
    rdx = v4843;

    // 0x140b426ee: add rax, rcx
    rax = v4869;

    // 0x140b42702: xor r10, rax
    r10 = v4892;

    // 0x140b42709: mov rcx, r10
    rcx = v4901;

    // 0x140b42710: mov rdx, r10
    rdx = v4901;

    // 0x140b4271d: mov r10, rdx
    r10 = v4930;

    // 0x140b4272a: mov r15, qword ptr [rbp - 0xa0]
    r15 = v3232;

    // 0x140b42731: mov r9, r15
    r9 = v4941;

    // 0x140b42734: xor r9, rdi
    r9 = v4939;

    // 0x140b4273b: mov rcx, r9
    rcx = v4952;

    // 0x140b42742: mov rdx, r9
    rdx = v4952;

    // 0x140b42753: mov r11, r10
    r11 = v4985;

    // 0x140b4276e: mov r9, r15
    r9 = v4941;

    // 0x140b42771: xor r9, rdi
    r9 = v5016;

    // 0x140b42778: mov rcx, r9
    rcx = v5027;

    // 0x140b4277f: mov rax, r9
    rax = v5027;

    // 0x140b4279d: mov r9, r15
    r9 = v4941;

    // 0x140b427a0: xor r9, rdi
    r9 = v5074;

    // 0x140b427a7: mov rcx, r9
    rcx = v5085;

    // 0x140b427ae: mov r10, r9
    r10 = v5085;

    // 0x140b42803: mov r10, r15
    r10 = v4941;

    // 0x140b42806: xor r10, r9
    r10 = v5187;

    // 0x140b4280d: mov rcx, r10
    rcx = v5198;

    // 0x140b42814: mov r11, r10
    r11 = v5198;

    // 0x140b42849: mov rsi, rcx
    rsi = v5276;

    // 0x140b4285a: mov r9, r15
    r9 = v4941;

    // 0x140b4285d: xor r9, rdx
    r9 = v5296;

    // 0x140b42864: mov rcx, r9
    rcx = v5307;

    // 0x140b4286b: mov r8, r9
    r8 = v5307;

    // 0x140b4287f: mov r11, r15
    r11 = v4941;

    // 0x140b42882: xor r11, r10
    r11 = v5336;

    // 0x140b42889: mov rcx, r11
    rcx = v5347;

    // 0x140b42890: mov rdi, r11
    rdi = v5347;

    // 0x140b428a8: imul rax, rsi
    rax = v5152;

    // 0x140b428ac: mov rsi, r12
    rsi = v4611;

    // 0x140b428cf: imul rdx, rcx
    rdx = v5426;

    // 0x140b428f8: mov r9, r15
    r9 = v4941;

    // 0x140b428fb: xor r9, r8
    r9 = v5484;

    // 0x140b42902: mov rcx, r9
    rcx = v5495;

    // 0x140b42909: mov r10, r9
    r10 = v5495;

    // 0x140b4293c: mov r9, r15
    r9 = v4941;

    // 0x140b4293f: xor r9, r8
    r9 = v5558;

    // 0x140b42946: mov rcx, r9
    rcx = v5569;

    // 0x140b4294d: mov r10, r9
    r10 = v5569;

    // 0x140b4298a: mov r9, r15
    r9 = v4941;

    // 0x140b4298d: xor r9, r8
    r9 = v5656;

    // 0x140b42994: mov rcx, r9
    rcx = v5667;

    // 0x140b4299b: mov r10, r9
    r10 = v5667;

    // 0x140b429b9: mov rax, r10
    rax = v5707;

    // 0x140b429d1: mov rsi, rax
    rsi = v5755;

    // 0x140b429e5: mov r8, r15
    r8 = v4941;

    // 0x140b429e8: xor r8, rax
    r8 = v5775;

    // 0x140b429ef: mov rcx, r8
    rcx = v5786;

    // 0x140b429f6: mov rdi, r8
    rdi = v5786;

    // 0x140b42a04: add r14, rdx
    r14 = v5725;

    // 0x140b42a18: mov r8, r15
    r8 = v4941;

    // 0x140b42a1b: xor r8, rdx
    r8 = v5838;

    // 0x140b42a22: mov rcx, r8
    rcx = v5849;

    // 0x140b42a29: mov rax, r8
    rax = v5849;

    // 0x140b42a30: shr rax, cl
    rax = v5864;

    // 0x140b42a3d: mov r11, qword ptr [rbp - 0x88]
    r11 = v2866;

    // 0x140b42a86: mov r8, r15
    r8 = v4941;

    // 0x140b42a89: xor r8, rdi
    r8 = v5960;

    // 0x140b42a90: mov rcx, r8
    rcx = v5971;

    // 0x140b42a97: mov r9, r8
    r9 = v5971;

    // 0x140b42ad1: xor r15, rdi
    r15 = v6044;

    // 0x140b42ad8: mov rcx, r15
    rcx = v6053;

    // 0x140b42adf: mov r9, r15
    r9 = v6053;

    // 0x140b42b27: lea rcx, [r14 + r13]
    rcx = v5819;

    // 0x140b42b3c: add rcx, rdx
    rcx = v6179;

    // 0x140b42b56: mov r11, qword ptr [rbp - 0xe0]
    r11 = v3310;

    // 0x140b42b5d: mov r9, r11
    r9 = v6215;

    // 0x140b42b60: xor r9, r8
    r9 = t25;

    // 0x140b42b63: imul r9, r8
    r9 = t26;

    // 0x140b42b67: mov rcx, r9
    rcx = v6226;

    // 0x140b42b6a: shr rcx, 0x3c
    rcx = t27;

    // 0x140b42b6e: mov rdi, r9
    rdi = v6226;

    // 0x140b42b71: shr rdi, 0x20
    rdi = t28;

    // 0x140b42b75: shr rdi, cl
    rdi = t29;

    // 0x140b42b78: xor rdi, r9
    rdi = t30;

    // 0x140b42b85: mov r10, r11
    r10 = v6215;

    // 0x140b42b88: mov r15, r11
    r15 = v6215;

    // 0x140b42b8b: xor r10, r9
    r10 = t31;

    // 0x140b42b8e: imul r10, r9
    r10 = t32;

    // 0x140b42b92: mov rcx, r10
    rcx = v6275;

    // 0x140b42b95: shr rcx, 0x3c
    rcx = t33;

    // 0x140b42b99: mov r11, r10
    r11 = v6275;

    // 0x140b42b9c: shr r11, 0x20
    r11 = t34;

    // 0x140b42ba0: shr r11, cl
    r11 = t35;

    // 0x140b42ba3: imul rdi, r8
    rdi = t36;

    // 0x140b42ba7: xor r11, r10
    r11 = t37;

    // 0x140b42baa: imul r11, r9
    r11 = t38;

    // 0x140b42bae: mov rax, qword ptr [rbp - 0x38]
    rax = v4124;

    // 0x140b42bb4: mov rbx, qword ptr [rbp - 0x80]
    rbx = v3043;

    // 0x140b42bc8: xor r11, rdi
    r11 = t39;

    // 0x140b42bd8: sete sil
    rsi = t40;

    // 0x140b42bea: mov r9, r15
    r9 = v6266;

    // 0x140b42bed: xor r9, r8
    r9 = t41;

    // 0x140b42bf0: imul r9, r8
    r9 = t42;

    // 0x140b42bf4: mov rcx, r9
    rcx = v6383;

    // 0x140b42bf7: shr rcx, 0x3c
    rcx = t43;

    // 0x140b42bfb: mov r10, r9
    r10 = v6383;

    // 0x140b42bfe: shr r10, 0x20
    r10 = t44;

    // 0x140b42c02: shr r10, cl
    r10 = t45;

    // 0x140b42c05: xor r10, r9
    r10 = t46;

    // 0x140b42c08: imul r10, r8
    r10 = t47;

    // 0x140b42c0c: xor r10, rdi
    r10 = t48;

    // 0x140b42c28: sete al
    rax = t49;

    // 0x140b42c39: mov r9, r15
    r9 = v6266;

    // 0x140b42c3c: xor r9, r8
    r9 = t50;

    // 0x140b42c3f: imul r9, r8
    r9 = t51;

    // 0x140b42c43: mov rcx, r9
    rcx = v6475;

    // 0x140b42c46: shr rcx, 0x3c
    rcx = t52;

    // 0x140b42c4a: mov r10, r9
    r10 = v6475;

    // 0x140b42c4d: shr r10, 0x20
    r10 = t53;

    // 0x140b42c51: shr r10, cl
    r10 = t54;

    // 0x140b42c57: mov rcx, qword ptr [rbp - 0x30]
    rcx = v3788;

    // 0x140b42c5b: mov r11, qword ptr [rbp - 0x68]
    r11 = v3807;

    // 0x140b42c64: xor r10, r9
    r10 = t55;

    // 0x140b42c67: imul r10, r8
    r10 = t56;

    // 0x140b42c6b: mov r8d, esi
    r8 = t57;

    // 0x140b42c6e: and r8b, al
    r8 = t58;

    // 0x140b42c71: and r8b, bl
    r8 = t59;

    // 0x140b42c74: xor r10, rdi
    r10 = t60;

    // 0x140b42c86: sete al
    rax = t61;

    // 0x140b42c89: mov esi, eax
    rsi = t62;

    // 0x140b42c9b: mov r10, r15
    r10 = v6266;

    // 0x140b42c9e: xor r10, r9
    r10 = t63;

    // 0x140b42ca1: imul r10, r9
    r10 = t64;

    // 0x140b42ca5: mov rcx, r10
    rcx = v6604;

    // 0x140b42ca8: shr rcx, 0x3c
    rcx = t65;

    // 0x140b42cac: mov rbx, r10
    rbx = v6604;

    // 0x140b42caf: shr rbx, 0x20
    rbx = t66;

    // 0x140b42cb3: shr rbx, cl
    rbx = t67;

    // 0x140b42cb6: mov rcx, qword ptr [rbp - 0x58]
    rcx = v3994;

    // 0x140b42cba: mov r11, qword ptr [rbp - 0x48]
    r11 = v4077;

    // 0x140b42cc3: mov rcx, qword ptr [rbp - 0x50]
    rcx = v4027;

    // 0x140b42cc7: mov r11, qword ptr [rbp - 0x40]
    r11 = v4092;

    // 0x140b42ccb: mov r15, qword ptr [rbp - 0x118]
    r15 = v4398;

    // 0x140b42cd6: xor rbx, r10
    rbx = t68;

    // 0x140b42cd9: imul rbx, r9
    rbx = t69;

    // 0x140b42cdd: xor rbx, rdi
    rbx = t70;

    // 0x140b42ce4: mov rcx, rbx
    rcx = v6684;

    // 0x140b42ce7: sub rcx, r14
    rcx = t71;

    // 0x140b42cea: sub rcx, r13
    rcx = v6704;

    // 0x140b42ced: sub rcx, rdx
    rcx = v6712;

    // 0x140b42cf0: sub rcx, r12
    rcx = v6720;

    // 0x140b42cfd: add rdi, rcx
    rdi = t72;

    // 0x140b42d07: add r14, r13
    r14 = v6746;

    // 0x140b42d0a: add r14, rdx
    r14 = v6754;

    // 0x140b42d0d: add r14, r12
    r14 = v6762;

    // 0x140b42d27: mov rsi, rcx
    rsi = v6790;

    // 0x140b42d2e: add rax, rdi
    rax = v6780;

    // 0x140b42d3f: mov rdi, qword ptr [rbp - 0x38]
    rdi = v4124;

    // 0x140b42d46: mov rax, qword ptr [rbp - 0x100]
    rax = v2979;

    // 0x140b42d5d: mov rdx, qword ptr [rbp - 0x20]
    rdx = v3152;

    // 0x140b42d61: lea r12, [rcx + rdx]
    r12 = t73;

    // 0x140b42d65: mov r11, rcx
    r11 = v6856;

    // 0x140b42d6c: mov r10, qword ptr [rbp - 0x18]
    r10 = v5276;

    // 0x140b42d70: imul r10, r12
    r10 = v6866;

    // 0x140b42d84: sub rcx, r10
    rcx = t74;

    // 0x140b42d91: add r14, rcx
    r14 = t75;

    // 0x140b42d9e: imul r8, rdx
    r8 = t76;

    // 0x140b42da9: imul r14, qword ptr [rbp - 0x98]
    r14 = v6914;

    // 0x140b42db5: lea rcx, [r10 + r14]
    rcx = t77;

    // 0x140b42dbd: sub r12, rcx
    r12 = t78;

    // 0x140b42dc8: add r8, r11
    r8 = t79;

    // 0x140b42dcb: sub r8, r10
    r8 = t80;

    // 0x140b42dce: sub r8, r14
    r8 = t81;

    // 0x140b42dd1: sub r8, r12
    r8 = v6992;

    // 0x140b42dd9: sub rax, r10
    rax = t82;

    // 0x140b42ddc: sub rax, r14
    rax = t83;

    // 0x140b42ddf: sub rax, r12
    rax = v7020;

    // 0x140b42de2: sub rax, r8
    rax = v7028;

    // 0x140b42def: add rcx, rax
    rcx = t84;

    // 0x140b42dfb: or rsi, qword ptr [rbp - 0xe8]
    rsi = v6332;

    // 0x140b42e06: mov r15, qword ptr [rbp - 0x188]
    r15 = v3178;

    // 0x140b42e0d: mov eax, r15d
    rax = t85;

    // 0x140b42e10: and eax, 0x1d8ca58c
    rax = t86;

    // 0x140b42e15: add eax, eax
    rax = t87;

    // 0x140b42e1c: lea ebx, [r15 + rsi]
    rbx = t88;

    // 0x140b42e26: and ebx, r13d
    rbx = t89;

    // 0x140b42e29: neg eax
    rax = t90;

    // 0x140b42e2b: lea r10d, [r15 + rax]
    r10 = t91;

    // 0x140b42e2f: add r10d, 0x3d8ca58c
    r10 = t92;

    // 0x140b42e36: and r10d, r13d
    r10 = t93;

    // 0x140b42e39: mov rdi, r15
    rdi = v7087;

    // 0x140b42e3c: shr rdi, 0x1e
    rdi = t94;

    // 0x140b42e40: mov rcx, r15
    rcx = v7087;

    // 0x140b42e43: shr rcx, 0x1d
    rcx = t95;

    // 0x140b42e47: and ecx, 0x303d9859
    rcx = t96;

    // 0x140b42e51: setb dl
    rdx = t97;

    // 0x140b42e59: seta sil
    rsi = t98;

    // 0x140b42e5d: mov rax, qword ptr [rbp - 0x70]
    rax = v4050;

    // 0x140b42e61: mov r11, qword ptr [rbp - 0x158]
    r11 = v4107;

    // 0x140b42e68: mov rbx, qword ptr [rbp - 0x150]
    rbx = v4143;

    // 0x140b42e73: add edi, edx
    rdi = t99;

    // 0x140b42e7b: lea eax, [rdi + r11]
    rax = t100;

    // 0x140b42e7f: mov ebx, eax
    rbx = t100;

    // 0x140b42e81: and ebx, r13d
    rbx = t101;

    // 0x140b42e84: sub eax, ecx
    rax = t102;

    // 0x140b42e86: sub eax, esi
    rax = t103;

    // 0x140b42e88: and r13d, eax
    r13 = t104;

    // 0x140b42e8b: shl rax, 0x1e
    rax = t105;

    // 0x140b42e8f: or r10, rax
    r10 = t106;

    // 0x140b42e92: mov rax, r15
    rax = v7087;

    // 0x140b42e95: shr rax, 0x3c
    rax = t107;

    // 0x140b42e9c: setb r11b
    r11 = t108;

    // 0x140b42ea6: sete dil
    rdi = t109;

    // 0x140b42eaa: and dl, dil
    rdx = t110;

    // 0x140b42ead: or dl, r11b
    rdx = t111;

    // 0x140b42eb0: add dl, al
    rdx = t112;

    // 0x140b42eb5: seta al
    rax = t113;

    // 0x140b42ec2: mov r11, qword ptr [rbp - 0x138]
    r11 = v4732;

    // 0x140b42ec9: mov rbx, qword ptr [rbp - 0x128]
    rbx = v4873;

    // 0x140b42ed4: add ecx, esi
    rcx = t114;

    // 0x140b42ed6: neg ecx
    rcx = t115;

    // 0x140b42ede: sete cl
    rcx = t116;

    // 0x140b42ee1: and sil, cl
    rsi = t117;

    // 0x140b42ee4: or sil, al
    rsi = t118;

    // 0x140b42ee7: sub dl, sil
    rdx = t119;

    // 0x140b42ef4: and rcx, r10
    rcx = t120;

    // 0x140b42ef7: add rcx, qword ptr [rbp - 0x48]
    rcx = t121;

    // 0x140b42efb: movzx eax, dl
    rax = t122;

    // 0x140b42efe: shl rax, 0x3c
    rax = t123;

    // 0x140b42f02: add rcx, rax
    rcx = t124;

    // 0x140b42f05: sub rcx, qword ptr [rbp - 0x50]
    rcx = t125;

    // 0x140b42f09: sub rcx, r14
    rcx = t126;

    // 0x140b42f13: add r9, qword ptr [rbp - 0x58]
    r9 = t127;

    // 0x140b42f17: sub rcx, r12
    rcx = v7464;

    // 0x140b42f1a: add r9, r12
    r9 = v7480;

    // 0x140b42f1d: sub rcx, r8
    rcx = v7488;

    // 0x140b42f20: add r9, r8
    r9 = v7496;

    // 0x140b42f23: mov rax, qword ptr [rbp - 0x40]
    rax = v7054;

    // 0x140b42f27: sub rcx, rax
    rcx = v7504;

    // 0x140b42f2a: add r9, rax
    r9 = v7512;

    // 0x140b42f37: add rax, r9
    rax = t128;

    // 0x140b42f3a: mov rsi, qword ptr [rbp - 0x20]
    rsi = v7069;

    // 0x140b42f42: add rax, rcx
    rax = v7540;

    // 0x140b42f49: mov eax, r15d
    rax = t129;

    // 0x140b42f4c: and eax, 0x46c080dd
    rax = t130;

    // 0x140b42f51: add rax, rax
    rax = t131;

    // 0x140b42f5e: lea rcx, [r15 + rdx]
    rcx = t132;

    // 0x140b42f62: mov rdi, rcx
    rdi = v7594;

    // 0x140b42f65: sub rcx, rax
    rcx = t133;

    // 0x140b42f72: and rdi, r8
    rdi = t134;

    // 0x140b42f75: mov rax, r15
    rax = v7087;

    // 0x140b42f78: shr rax, 0x21
    rax = t135;

    // 0x140b42f7c: shr r15, 0x20
    r15 = t136;

    // 0x140b42f80: and r15d, 0x18ef90cd
    r15 = t137;

    // 0x140b42f8a: adc eax, 0
    rax = t138;

    // 0x140b42f8d: and rcx, r8
    rcx = t139;

    // 0x140b42f93: sbb eax, r15d
    rax = t140;

    // 0x140b42f96: add eax, 0xc77c866
    rax = t141;

    // 0x140b42f9b: shl rax, 0x21
    rax = t142;

    // 0x140b42f9f: or rax, rcx
    rax = t143;

    // 0x140b42fa2: mov r12, qword ptr [rbp - 0x198]
    r12 = v3165;

    // 0x140b42fa9: sub r12, rax
    r12 = t144;

    // 0x140b42fac: mov rcx, qword ptr [rbp - 0x18]
    rcx = v5276;

    // 0x140b42fb0: imul rcx, r12
    rcx = v7705;

    // 0x140b42fb4: mov rdx, qword ptr [rbp - 0x160]
    rdx = v4546;

    // 0x140b42fbb: sub rdx, rax
    rdx = t145;

    // 0x140b42fbe: sub rdx, rcx
    rdx = t146;

    // 0x140b42fc1: mov rdi, rdx
    rdi = v7729;

    // 0x140b42fce: add rdx, rdi
    rdx = t147;

    // 0x140b42fd1: add rax, rcx
    rax = t148;

    // 0x140b42fd4: sub r12, rcx
    r12 = t149;

    // 0x140b42fd7: imul rdx, qword ptr [rbp - 0x98]
    rdx = v7741;

    // 0x140b42fdf: add rax, rdx
    rax = t150;

    // 0x140b42fe2: sub r12, rdx
    r12 = t151;

    // 0x140b42fe5: mov r14, qword ptr [rbp - 0x78]
    r14 = v5910;

    // 0x140b42fe9: mov rcx, r14
    rcx = v7785;

    // 0x140b42fec: mov r15, qword ptr [rbp - 0x90]
    r15 = v5755;

    // 0x140b42ff3: or rcx, r15
    rcx = v7789;

    // 0x140b42ff6: or rcx, rsi
    rcx = v7548;

    // 0x140b42ff9: or rcx, qword ptr [rbp - 0x10]
    rcx = v6161;

    // 0x140b43001: add r12, rax
    r12 = v7769;

    // 0x140b4300d: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v2898;

    // 0x140b43023: mov eax, dword ptr [rbp - 0xbc]
    rax = t152;

    // 0x140b43029: and al, byte ptr [rbp - 1]
    rax = t153;

    // 0x140b4302c: mov r8, qword ptr [rbp - 0x80]
    r8 = v3043;

    // 0x140b43030: and al, r8b
    rax = t154;

    // 0x140b43036: mov r10, qword ptr [rbp - 0x28]
    r10 = v6451;

    // 0x140b43046: mov r13, qword ptr [rbp - 0x38]
    r13 = v4124;

    // 0x140b43052: mov rdx, qword ptr [rbp - 0x88]
    rdx = v2866;

    // 0x140b43071: or edi, dword ptr [rbp - 0xb8]
    rdi = t3;

    // 0x140b43084: mov rsi, qword ptr [rbp - 0x140]
    rsi = v5247;

    // 0x140b43098: mov r9, qword ptr [rbp - 0x170]
    r9 = v4511;

    // 0x140b4309f: or r9, qword ptr [rbp - 0x178]
    r9 = v4424;

    // 0x140b430cb: imul rdi, rax
    rdi = v8074;

    // 0x140b430d9: mul rcx
    rax = v8080;

    // 0x140b430dc: mov rcx, rax
    rcx = v8082;

    // 0x140b430df: add rdx, rdi
    rdx = v8076;

    // 0x140b430fc: mov rdx, qword ptr [rbp - 0x1b0]
    rdx = v3206;

    // 0x140b43107: mov rax, rcx
    rax = v8099;

    // 0x140b4310d: mov r8, qword ptr [rbp - 0x1c0]
    r8 = v3193;

    // 0x140b43118: add rdx, r8
    rdx = v8132;

    // 0x140b4311b: add rdx, rdi
    rdx = v8119;

    // 0x140b4312b: mov rcx, qword ptr [rbp - 0x1c8]
    rcx = v3219;

    // 0x140b43132: sub rcx, rdi
    rcx = t155;

    // 0x140b4313f: add r8, rcx
    r8 = t156;

    // 0x140b4314f: mov r9, qword ptr [rbp - 0x1d0]
    r9 = v2925;

    // 0x140b43156: or r9, r10
    r9 = v8187;

    // 0x140b43159: or r9, r14
    r9 = v7785;

    // 0x140b4315c: or r9, r15
    r9 = v7789;

    // 0x140b4315f: mov rsi, qword ptr [rbp - 0x20]
    rsi = v7069;

    // 0x140b43163: or r9, rsi
    r9 = v8217;

    // 0x140b43166: mov r14, qword ptr [rbp - 0x10]
    r14 = v6161;

    // 0x140b4316a: or r9, r14
    r9 = v8226;

    // 0x140b4317e: add r8, r9
    r8 = v8235;

    // 0x140b4318b: add rdi, qword ptr [rbp - 0xa0]
    rdi = v8257;

    // 0x140b4319c: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v3191;

    // 0x140b431ba: mov rcx, qword ptr [rbp - 0x110]
    rcx = v6020;

    // 0x140b431cb: mov rcx, qword ptr [rbp - 0x108]
    rcx = v6126;

    // 0x140b431d4: mov r13, qword ptr [rbp - 0x1a0]
    r13 = v3713;

    // 0x140b431e2: mov r15, qword ptr [rbp - 0xb8]
    r15 = v2959;

    // 0x140b431e9: xor r15b, 1
    r15 = t157;

    // 0x140b431f6: mov r13, qword ptr [rbp - 0x180]
    r13 = v2792;

    // 0x140b431fd: mov r11, qword ptr [rbp - 0x30]
    r11 = v6814;

    // 0x140b43205: mov r11, qword ptr [rbp - 0x70]
    r11 = v7554;

    // 0x140b43226: mov r11, r13
    r11 = v8348;

    // 0x140b4322c: movzx eax, r15b
    rax = t158;

    // 0x140b43230: and eax, ebx
    rax = t159;

    // 0x140b43232: mov rdx, qword ptr [rbp - 0x1d8]
    rdx = v2834;

    // 0x140b43239: or rdx, rsi
    rdx = v8436;

    // 0x140b4323c: or rcx, rdx
    rcx = v8438;

    // 0x140b4323f: or rcx, rax
    rcx = t160;

    // 0x140b43242: imul rcx, rdi
    rcx = t161;

    // 0x140b43253: add rax, rcx
    rax = t162;

    // 0x140b4325d: or rdx, r10
    rdx = v8438;

    // 0x140b43260: or rdx, r14
    rdx = v8492;

    // 0x140b43263: mov r13, r14
    r13 = v8226;

    // 0x140b43270: imul rax, rdx
    rax = v8508;

    // 0x140b43281: imul rcx, qword ptr [rbp - 0x1e0]
    rcx = v3258;

    // 0x140b4329a: imul rax, rdx
    rax = v8539;

    // 0x140b432ab: imul rcx, qword ptr [rbp - 0x1e8]
    rcx = v3271;

    // 0x140b432ba: mov r8, qword ptr [rbp - 0x1f0]
    r8 = v3284;

    // 0x140b432c1: mov rcx, r8
    rcx = v8570;

    // 0x140b432c4: mov r9, qword ptr [rbp - 0x28]
    r9 = v8021;

    // 0x140b432d6: mov rax, rcx
    rax = v8576;

    // 0x140b432ea: mov rcx, qword ptr [rbp - 0x1f8]
    rcx = v3297;

    // 0x140b432f9: add rsi, rdx
    rsi = v8585;

    // 0x140b432fc: add rsi, rdi
    rsi = v8591;

    // 0x140b432ff: add rax, r8
    rax = v8570;

    // 0x140b43321: mov rbx, qword ptr [rbp - 0x100]
    rbx = v2979;

    // 0x140b43342: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v3310;

    // 0x140b43349: imul rdx, rcx
    rdx = t163;

    // 0x140b4334d: add rcx, rsi
    rcx = t164;

    // 0x140b43350: mov r9, qword ptr [rbp - 0xf0]
    r9 = v3245;

    // 0x140b43357: add r9, rsi
    r9 = t165;

    // 0x140b4335a: add rdx, rsi
    rdx = t166;

    // 0x140b43367: mov r8, qword ptr [rbp - 0x18]
    r8 = v5276;

    // 0x140b4336b: imul rsi, r8
    rsi = v8722;

    // 0x140b43379: imul rdi, r8
    rdi = v8730;

    // 0x140b4337d: imul r8, rcx
    r8 = v8696;

    // 0x140b43381: sub r9, r8
    r9 = t167;

    // 0x140b43384: mov r15, qword ptr [rbp - 0x98]
    r15 = v5434;

    // 0x140b4338b: imul r9, r15
    r9 = v8740;

    // 0x140b4338f: sub rdx, r8
    rdx = t168;

    // 0x140b43392: sub rbx, r8
    rbx = t169;

    // 0x140b43395: add r8, r9
    r8 = t170;

    // 0x140b43398: sub rdx, r9
    rdx = t171;

    // 0x140b4339b: sub rbx, r9
    rbx = t172;

    // 0x140b4339e: sub rcx, r8
    rcx = t173;

    // 0x140b433a1: mov r9, rcx
    r9 = v8794;

    // 0x140b433a4: mov r14, qword ptr [rbp - 0x90]
    r14 = v5755;

    // 0x140b433af: sub rdx, r9
    rdx = v8778;

    // 0x140b433b2: mov r12, qword ptr [rbp - 0x78]
    r12 = v5910;

    // 0x140b433ba: sub rbx, r9
    rbx = v8786;

    // 0x140b433bd: sub rbx, rdx
    rbx = v8824;

    // 0x140b433ca: add r10, rbx
    r10 = t174;

    // 0x140b433d1: sub rcx, r9
    rcx = v8794;

    // 0x140b433d4: sub rcx, rdx
    rcx = v8854;

    // 0x140b433d7: sub rcx, r10
    rcx = v8862;

    // 0x140b433e6: add rax, r8
    rax = t175;

    // 0x140b433e9: add rax, r9
    rax = v8890;

    // 0x140b433ec: add rax, rdx
    rax = v8898;

    // 0x140b433ef: add rax, r10
    rax = v8906;

    // 0x140b433fc: add rdx, rax
    rdx = t176;

    // 0x140b433ff: add rdx, rcx
    rdx = v8924;

    // 0x140b43409: mov rcx, qword ptr [rbp - 0x190]
    rcx = v4985;

    // 0x140b43410: mov rdx, qword ptr [rbp - 0x168]
    rdx = v5707;

    // 0x140b4342b: add rax, rcx
    rax = v8951;

    // 0x140b4343f: mov rdx, qword ptr [rbp - 0x68]
    rdx = v6684;

    // 0x140b43443: sub rdx, rax
    rdx = t177;

    // 0x140b43446: add rax, rcx
    rax = v8977;

    // 0x140b43449: sub rdx, rcx
    rdx = v9001;

    // 0x140b4345d: sub rdx, rcx
    rdx = v9017;

    // 0x140b43460: mov rbx, rdx
    rbx = v9039;

    // 0x140b4346d: add rdx, rbx
    rdx = t178;

    // 0x140b43477: add rax, rcx
    rax = v9059;

    // 0x140b43487: mov rbx, qword ptr [rbp - 0x60]
    rbx = v6790;

    // 0x140b4348f: add rcx, rdx
    rcx = v9077;

    // 0x140b434a6: imul rax, r15
    rax = v9112;

    // 0x140b434be: sub rdi, rcx
    rdi = v9124;

    // 0x140b434d2: sub rdi, rdx
    rdi = v9146;

    // 0x140b434e6: sub rdi, r8
    rdi = v9168;

    // 0x140b434fe: sub rdi, r9
    rdi = v9190;

    // 0x140b4351c: add rsi, rcx
    rsi = v9242;

    // 0x140b4351f: add rsi, rdx
    rsi = v9250;

    // 0x140b43522: add rsi, r8
    rsi = v9258;

    // 0x140b43525: add rsi, r9
    rsi = v9266;

    // 0x140b43528: add rsi, r10
    rsi = v9274;

    // 0x140b4353c: mov r12, r11
    r12 = v8420;

    // 0x140b43546: pop rbp
    rbp = v2057;

    // 0x1403aed40: mov rsp, r12
    rsp = v9308;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8363;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7816;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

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
    r9 = v8249;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8473;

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
    rbx = v8524;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v8555;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8932;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403aed50: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t179;
    *(uint8_t*)0x7fff001fee4e = t180;
    *(uint8_t*)0x7fff001fee4d = t181;
    *(uint8_t*)0x7fff001fee4c = t182;
    *(uint8_t*)0x7fff001fee4b = t183;
    *(uint8_t*)0x7fff001fee4a = t184;
    *(uint8_t*)0x7fff001fee49 = t185;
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
    *(uint8_t*)0x7fff001fee77 = t186;
    *(uint8_t*)0x7fff001fee76 = t187;
    *(uint8_t*)0x7fff001fee75 = t188;
    *(uint8_t*)0x7fff001fee74 = t189;
    *(uint8_t*)0x7fff001fee73 = t190;
    *(uint8_t*)0x7fff001fee72 = t191;
    *(uint8_t*)0x7fff001fee71 = t192;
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
    *(uint8_t*)0x7fff001fee97 = t193;
    *(uint8_t*)0x7fff001fee96 = t194;
    *(uint8_t*)0x7fff001fee95 = t195;
    *(uint8_t*)0x7fff001fee94 = t196;
    *(uint8_t*)0x7fff001fee93 = t197;
    *(uint8_t*)0x7fff001fee92 = t198;
    *(uint8_t*)0x7fff001fee91 = t199;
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
    *(uint8_t*)0x7fff001feecf = t200;
    *(uint8_t*)0x7fff001feece = t201;
    *(uint8_t*)0x7fff001feecd = t202;
    *(uint8_t*)0x7fff001feecc = t203;
    *(uint8_t*)0x7fff001feecb = t204;
    *(uint8_t*)0x7fff001feeca = t205;
    *(uint8_t*)0x7fff001feec9 = t206;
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
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t207;
    *(uint8_t*)0x7fff001fee26 = t208;
    *(uint8_t*)0x7fff001fee25 = t209;
    *(uint8_t*)0x7fff001fee24 = t210;
    *(uint8_t*)0x7fff001fee23 = t211;
    *(uint8_t*)0x7fff001fee22 = t212;
    *(uint8_t*)0x7fff001fee21 = t213;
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
    *(uint8_t*)0x7fff001fef2f = t214;
    *(uint8_t*)0x7fff001fef2e = t215;
    *(uint8_t*)0x7fff001fef2d = t216;
    *(uint8_t*)0x7fff001fef2c = t217;
    *(uint8_t*)0x7fff001fef2b = t218;
    *(uint8_t*)0x7fff001fef2a = t219;
    *(uint8_t*)0x7fff001fef29 = t220;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t221;
    *(uint8_t*)0x7fff001fef3e = t222;
    *(uint8_t*)0x7fff001fef3d = t223;
    *(uint8_t*)0x7fff001fef3c = t224;
    *(uint8_t*)0x7fff001fef3b = t225;
    *(uint8_t*)0x7fff001fef3a = t226;
    *(uint8_t*)0x7fff001fef39 = t227;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t228;
    *(uint8_t*)0x7fff001fef46 = t229;
    *(uint8_t*)0x7fff001fef45 = t230;
    *(uint8_t*)0x7fff001fef44 = t231;
    *(uint8_t*)0x7fff001fef43 = t232;
    *(uint8_t*)0x7fff001fef42 = t233;
    *(uint8_t*)0x7fff001fef41 = t234;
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
    *(uint8_t*)0x7fff001fef67 = t235;
    *(uint8_t*)0x7fff001fef66 = t236;
    *(uint8_t*)0x7fff001fef65 = t237;
    *(uint8_t*)0x7fff001fef64 = t238;
    *(uint8_t*)0x7fff001fef63 = t239;
    *(uint8_t*)0x7fff001fef62 = t240;
    *(uint8_t*)0x7fff001fef61 = t241;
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
    *(uint8_t*)0x7fff001fef97 = t242;
    *(uint8_t*)0x7fff001fef96 = t243;
    *(uint8_t*)0x7fff001fef95 = t244;
    *(uint8_t*)0x7fff001fef94 = t245;
    *(uint8_t*)0x7fff001fef93 = t246;
    *(uint8_t*)0x7fff001fef92 = t247;
    *(uint8_t*)0x7fff001fef91 = t248;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t249;
    *(uint8_t*)0x7fff001fef9e = t250;
    *(uint8_t*)0x7fff001fef9d = t251;
    *(uint8_t*)0x7fff001fef9c = t252;
    *(uint8_t*)0x7fff001fef9b = t253;
    *(uint8_t*)0x7fff001fef9a = t254;
    *(uint8_t*)0x7fff001fef99 = t255;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t256;
    *(uint8_t*)0x7fff001fefb6 = t257;
    *(uint8_t*)0x7fff001fefb5 = t258;
    *(uint8_t*)0x7fff001fefb4 = t259;
    *(uint8_t*)0x7fff001fefb3 = t260;
    *(uint8_t*)0x7fff001fefb2 = t261;
    *(uint8_t*)0x7fff001fefb1 = t262;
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

    // 0x140443db7: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14005d089: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14005d09a: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140b41fd4: push rbp
    *(uint8_t*)0x7fff001fee37 = t235;
    *(uint8_t*)0x7fff001fee36 = t236;
    *(uint8_t*)0x7fff001fee35 = t237;
    *(uint8_t*)0x7fff001fee34 = t238;
    *(uint8_t*)0x7fff001fee33 = t239;
    *(uint8_t*)0x7fff001fee32 = t240;
    *(uint8_t*)0x7fff001fee31 = t241;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140b41fef: mov r9d, dword ptr [r12 + 0x120]
    *(bytes<0>*)<sym> = t263;

    // 0x140b4201c: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0xed90a8175e3ac0a5;

    // 0x140b42026: mov qword ptr [rbp - 0x1d8], r8
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x0;
    *(uint8_t*)0x7fff001fec5c = 0x0;
    *(uint8_t*)0x7fff001fec5b = 0x0;
    *(uint8_t*)0x7fff001fec5a = 0x0;
    *(uint8_t*)0x7fff001fec59 = 0x0;
    *(uint64_t*)0x7fff001fec58 = v2834;

    // 0x140b4203a: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0xed90a8175e3ac0a6;

    // 0x140b42044: mov qword ptr [rbp - 0x88], r8
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v2866;

    // 0x140b42058: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x164aaf95aa14ea1e;

    // 0x140b4205f: mov qword ptr [rbp - 0xd8], r8
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v2898;

    // 0x140b42070: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x164aaf95aa14ea1d;

    // 0x140b4207e: mov qword ptr [rbp - 0x1d0], rcx
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x0;
    *(uint8_t*)0x7fff001fec64 = 0x0;
    *(uint8_t*)0x7fff001fec63 = 0x0;
    *(uint8_t*)0x7fff001fec62 = 0x0;
    *(uint8_t*)0x7fff001fec61 = 0x0;
    *(uint64_t*)0x7fff001fec60 = v2925;

    // 0x140b42099: shr r9d, 0x1f
    *(bytes<0>*)<sym> = t264;

    // 0x140b4209d: mov qword ptr [rbp - 0xb8], r9
    *(uint8_t*)0x7fff001fed7f = t265;
    *(uint8_t*)0x7fff001fed7e = t266;
    *(uint8_t*)0x7fff001fed7d = t267;
    *(uint8_t*)0x7fff001fed7c = t268;
    *(uint8_t*)0x7fff001fed7b = t269;
    *(uint8_t*)0x7fff001fed7a = t270;
    *(uint8_t*)0x7fff001fed79 = t271;
    *(uint64_t*)0x7fff001fed78 = v2959;

    // 0x140b420aa: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = 0xff;
    *(uint8_t*)0x7fff001fed36 = 0xff;
    *(uint8_t*)0x7fff001fed35 = 0x80;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0xff;
    *(uint8_t*)0x7fff001fed32 = 0xe0;
    *(uint8_t*)0x7fff001fed31 = 0x10;
    *(uint64_t*)0x7fff001fed30 = v2979;

    // 0x140b420df: cmp r8, r9
    *(bytes<0>*)<sym> = 0xbce5b088569494b8;

    // 0x140b420e5: mov qword ptr [rbp - 0x80], rbx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v3043;

    // 0x140b420f5: mov qword ptr [rbp - 0xb0], r10
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x7f;
    *(uint8_t*)0x7fff001fed84 = 0xff;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x1f;
    *(uint8_t*)0x7fff001fed81 = 0xf0;
    *(uint64_t*)0x7fff001fed80 = v3008;

    // 0x140b4210c: mov qword ptr [rbp - 0x180], r14
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x7f;
    *(uint8_t*)0x7fff001fecb4 = 0xff;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x1f;
    *(uint8_t*)0x7fff001fecb1 = 0xee;
    *(uint64_t*)0x7fff001fecb0 = v2792;

    // 0x140b42116: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = 0x7f;
    *(uint8_t*)0x7fff001fed3e = 0x2;
    *(uint8_t*)0x7fff001fed3d = 0xc5;
    *(uint8_t*)0x7fff001fed3c = 0xc1;
    *(uint8_t*)0x7fff001fed3b = 0x1;
    *(uint8_t*)0x7fff001fed3a = 0x94;
    *(uint8_t*)0x7fff001fed39 = 0x29;
    *(uint64_t*)0x7fff001fed38 = v3139;

    // 0x140b42121: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = t272;
    *(uint8_t*)0x7fff001fee16 = t273;
    *(uint8_t*)0x7fff001fee15 = t274;
    *(uint8_t*)0x7fff001fee14 = t275;
    *(uint8_t*)0x7fff001fee13 = t276;
    *(uint8_t*)0x7fff001fee12 = t277;
    *(uint8_t*)0x7fff001fee11 = t278;
    *(uint64_t*)0x7fff001fee10 = v3152;

    // 0x140b42129: mov qword ptr [rbp - 0x198], rdx
    *(uint8_t*)0x7fff001fec9f = t279;
    *(uint8_t*)0x7fff001fec9e = t280;
    *(uint8_t*)0x7fff001fec9d = t281;
    *(uint8_t*)0x7fff001fec9c = t282;
    *(uint8_t*)0x7fff001fec9b = t283;
    *(uint8_t*)0x7fff001fec9a = t284;
    *(uint8_t*)0x7fff001fec99 = t285;
    *(uint64_t*)0x7fff001fec98 = v3165;

    // 0x140b42137: mov qword ptr [rbp - 0x188], rdx
    *(uint8_t*)0x7fff001fecaf = t286;
    *(uint8_t*)0x7fff001fecae = t287;
    *(uint8_t*)0x7fff001fecad = t288;
    *(uint8_t*)0x7fff001fecac = t289;
    *(uint8_t*)0x7fff001fecab = t290;
    *(uint8_t*)0x7fff001fecaa = t291;
    *(uint8_t*)0x7fff001feca9 = t292;
    *(uint64_t*)0x7fff001feca8 = v3178;

    // 0x140b4214c: mov qword ptr [rbp - 0x1c0], rdx
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint64_t*)0x7fff001fec70 = v3193;

    // 0x140b4215a: mov qword ptr [rbp - 0x1b0], rdx
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v3206;

    // 0x140b42168: mov qword ptr [rbp - 0x1c8], rdx
    *(uint8_t*)0x7fff001fec6f = t293;
    *(uint8_t*)0x7fff001fec6e = t294;
    *(uint8_t*)0x7fff001fec6d = t295;
    *(uint8_t*)0x7fff001fec6c = t296;
    *(uint8_t*)0x7fff001fec6b = t297;
    *(uint8_t*)0x7fff001fec6a = t298;
    *(uint8_t*)0x7fff001fec69 = t299;
    *(uint64_t*)0x7fff001fec68 = v3219;

    // 0x140b42176: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v3232;

    // 0x140b42184: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = t300;
    *(uint8_t*)0x7fff001fed46 = t301;
    *(uint8_t*)0x7fff001fed45 = t302;
    *(uint8_t*)0x7fff001fed44 = t303;
    *(uint8_t*)0x7fff001fed43 = t304;
    *(uint8_t*)0x7fff001fed42 = t305;
    *(uint8_t*)0x7fff001fed41 = t306;
    *(uint64_t*)0x7fff001fed40 = v3245;

    // 0x140b42192: mov qword ptr [rbp - 0x1e0], rdx
    *(uint8_t*)0x7fff001fec57 = t307;
    *(uint8_t*)0x7fff001fec56 = t308;
    *(uint8_t*)0x7fff001fec55 = t309;
    *(uint8_t*)0x7fff001fec54 = t310;
    *(uint8_t*)0x7fff001fec53 = t311;
    *(uint8_t*)0x7fff001fec52 = t312;
    *(uint8_t*)0x7fff001fec51 = t313;
    *(uint64_t*)0x7fff001fec50 = v3258;

    // 0x140b421a0: mov qword ptr [rbp - 0x1e8], rdx
    *(uint8_t*)0x7fff001fec4f = t314;
    *(uint8_t*)0x7fff001fec4e = t315;
    *(uint8_t*)0x7fff001fec4d = t316;
    *(uint8_t*)0x7fff001fec4c = t317;
    *(uint8_t*)0x7fff001fec4b = t318;
    *(uint8_t*)0x7fff001fec4a = t319;
    *(uint8_t*)0x7fff001fec49 = t320;
    *(uint64_t*)0x7fff001fec48 = v3271;

    // 0x140b421ae: mov qword ptr [rbp - 0x1f0], rdx
    *(uint8_t*)0x7fff001fec47 = 0x0;
    *(uint8_t*)0x7fff001fec46 = 0x0;
    *(uint8_t*)0x7fff001fec45 = 0x0;
    *(uint8_t*)0x7fff001fec44 = 0x0;
    *(uint8_t*)0x7fff001fec43 = 0x0;
    *(uint8_t*)0x7fff001fec42 = 0x0;
    *(uint8_t*)0x7fff001fec41 = 0x0;
    *(uint64_t*)0x7fff001fec40 = v3284;

    // 0x140b421bc: mov qword ptr [rbp - 0x1f8], rdx
    *(uint8_t*)0x7fff001fec3f = 0x0;
    *(uint8_t*)0x7fff001fec3e = 0x0;
    *(uint8_t*)0x7fff001fec3d = 0x0;
    *(uint8_t*)0x7fff001fec3c = 0x0;
    *(uint8_t*)0x7fff001fec3b = 0x0;
    *(uint8_t*)0x7fff001fec3a = 0x0;
    *(uint8_t*)0x7fff001fec39 = 0x0;
    *(uint64_t*)0x7fff001fec38 = v3297;

    // 0x140b421ca: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = t321;
    *(uint8_t*)0x7fff001fed56 = t322;
    *(uint8_t*)0x7fff001fed55 = t323;
    *(uint8_t*)0x7fff001fed54 = t324;
    *(uint8_t*)0x7fff001fed53 = t325;
    *(uint8_t*)0x7fff001fed52 = t326;
    *(uint8_t*)0x7fff001fed51 = t327;
    *(uint64_t*)0x7fff001fed50 = v3310;

    // 0x140b421ec: mov qword ptr [rbp - 0x18], r10
    *(uint64_t*)0x7fff001fee18 = v3331;

    // 0x140b42275: mov qword ptr [rbp - 0xa8], r13
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x1;
    *(uint8_t*)0x7fff001fed8b = 0x40;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x3d;
    *(uint64_t*)0x7fff001fed88 = v3191;

    // 0x140b42294: mov qword ptr [rbp - 0x1b8], rcx
    *(uint8_t*)0x7fff001fec7f = 0xa7;
    *(uint8_t*)0x7fff001fec7e = 0xcd;
    *(uint8_t*)0x7fff001fec7d = 0xb0;
    *(uint8_t*)0x7fff001fec7c = 0x85;
    *(uint8_t*)0x7fff001fec7b = 0x7a;
    *(uint8_t*)0x7fff001fec7a = 0xa9;
    *(uint8_t*)0x7fff001fec79 = 0xce;
    *(uint64_t*)0x7fff001fec78 = v3533;

    // 0x140b422a1: mov dword ptr [rbp - 0xcc], ebx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint32_t*)0x7fff001fed64 = 0x0;

    // 0x140b422e3: mov qword ptr [rbp - 0x1a8], rcx
    *(uint8_t*)0x7fff001fec8f = 0xa1;
    *(uint8_t*)0x7fff001fec8e = 0x68;
    *(uint8_t*)0x7fff001fec8d = 0x58;
    *(uint8_t*)0x7fff001fec8c = 0xe8;
    *(uint8_t*)0x7fff001fec8b = 0xd7;
    *(uint8_t*)0x7fff001fec8a = 0x5f;
    *(uint8_t*)0x7fff001fec89 = 0xc8;
    *(uint64_t*)0x7fff001fec88 = v3622;

    // 0x140b422ee: mov byte ptr [rbp - 6], r14b
    *(uint8_t*)0x7fff001fee2a = 0x0;

    // 0x140b42331: mov qword ptr [rbp - 0x1a0], rsi
    *(uint8_t*)0x7fff001fec97 = 0x89;
    *(uint8_t*)0x7fff001fec96 = 0xcb;
    *(uint8_t*)0x7fff001fec95 = 0x30;
    *(uint8_t*)0x7fff001fec94 = 0x30;
    *(uint8_t*)0x7fff001fec93 = 0x99;
    *(uint8_t*)0x7fff001fec92 = 0x3;
    *(uint8_t*)0x7fff001fec91 = 0xe0;
    *(uint64_t*)0x7fff001fec90 = v3713;

    // 0x140b42340: mov dword ptr [rbp - 0xc8], ebx
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint8_t*)0x7fff001fed68 = 0x0;
    *(uint32_t*)0x7fff001fed68 = 0x0;

    // 0x140b42375: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t328;
    *(uint8_t*)0x7fff001fee06 = t329;
    *(uint8_t*)0x7fff001fee05 = t330;
    *(uint8_t*)0x7fff001fee04 = t331;
    *(uint8_t*)0x7fff001fee03 = t332;
    *(uint8_t*)0x7fff001fee02 = t333;
    *(uint8_t*)0x7fff001fee01 = t334;
    *(uint64_t*)0x7fff001fee00 = v3788;

    // 0x140b4237d: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = t335;
    *(uint8_t*)0x7fff001fedce = t336;
    *(uint8_t*)0x7fff001fedcd = t337;
    *(uint8_t*)0x7fff001fedcc = t338;
    *(uint8_t*)0x7fff001fedcb = t339;
    *(uint8_t*)0x7fff001fedca = t340;
    *(uint8_t*)0x7fff001fedc9 = t341;
    *(uint64_t*)0x7fff001fedc8 = v3807;

    // 0x140b4239d: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v3840;

    // 0x140b423a5: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v3859;

    // 0x140b4240a: mov qword ptr [rbp - 0x10], rbx
    *(uint8_t*)0x7fff001fee27 = t342;
    *(uint8_t*)0x7fff001fee26 = t343;
    *(uint8_t*)0x7fff001fee25 = t344;
    *(uint8_t*)0x7fff001fee24 = t345;
    *(uint8_t*)0x7fff001fee23 = t269;
    *(uint8_t*)0x7fff001fee22 = t270;
    *(uint8_t*)0x7fff001fee21 = t271;
    *(uint64_t*)0x7fff001fee20 = v3762;

    // 0x140b42421: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t346;
    *(uint8_t*)0x7fff001fedde = t347;
    *(uint8_t*)0x7fff001feddd = t348;
    *(uint8_t*)0x7fff001feddc = t349;
    *(uint8_t*)0x7fff001feddb = t350;
    *(uint8_t*)0x7fff001fedda = t351;
    *(uint8_t*)0x7fff001fedd9 = t352;
    *(uint64_t*)0x7fff001fedd8 = v3994;

    // 0x140b42432: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = t353;
    *(uint8_t*)0x7fff001fede6 = t354;
    *(uint8_t*)0x7fff001fede5 = t355;
    *(uint8_t*)0x7fff001fede4 = t356;
    *(uint8_t*)0x7fff001fede3 = t357;
    *(uint8_t*)0x7fff001fede2 = t358;
    *(uint8_t*)0x7fff001fede1 = t359;
    *(uint64_t*)0x7fff001fede0 = v4027;

    // 0x140b4243d: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t360;
    *(uint8_t*)0x7fff001fedc6 = t361;
    *(uint8_t*)0x7fff001fedc5 = t362;
    *(uint8_t*)0x7fff001fedc4 = t363;
    *(uint8_t*)0x7fff001fedc3 = t364;
    *(uint8_t*)0x7fff001fedc2 = t365;
    *(uint8_t*)0x7fff001fedc1 = t366;
    *(uint64_t*)0x7fff001fedc0 = v4050;

    // 0x140b42448: mov qword ptr [rbp - 0x48], rbx
    *(uint8_t*)0x7fff001fedef = t367;
    *(uint8_t*)0x7fff001fedee = t368;
    *(uint8_t*)0x7fff001feded = t369;
    *(uint8_t*)0x7fff001fedec = t370;
    *(uint8_t*)0x7fff001fedeb = t371;
    *(uint8_t*)0x7fff001fedea = t372;
    *(uint8_t*)0x7fff001fede9 = t373;
    *(uint64_t*)0x7fff001fede8 = v4077;

    // 0x140b42450: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t374;
    *(uint8_t*)0x7fff001fedf6 = t375;
    *(uint8_t*)0x7fff001fedf5 = t376;
    *(uint8_t*)0x7fff001fedf4 = t377;
    *(uint8_t*)0x7fff001fedf3 = t378;
    *(uint8_t*)0x7fff001fedf2 = t379;
    *(uint8_t*)0x7fff001fedf1 = t380;
    *(uint64_t*)0x7fff001fedf0 = v4092;

    // 0x140b42458: mov qword ptr [rbp - 0x158], r11
    *(uint8_t*)0x7fff001fecdf = t381;
    *(uint8_t*)0x7fff001fecde = t382;
    *(uint8_t*)0x7fff001fecdd = t383;
    *(uint8_t*)0x7fff001fecdc = t384;
    *(uint8_t*)0x7fff001fecdb = t385;
    *(uint8_t*)0x7fff001fecda = t386;
    *(uint8_t*)0x7fff001fecd9 = t387;
    *(uint64_t*)0x7fff001fecd8 = v4107;

    // 0x140b4247f: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = 0x16;
    *(uint8_t*)0x7fff001fece6 = 0x8f;
    *(uint8_t*)0x7fff001fece5 = 0xa0;
    *(uint8_t*)0x7fff001fece4 = 0xa8;
    *(uint8_t*)0x7fff001fece3 = 0x15;
    *(uint8_t*)0x7fff001fece2 = 0xe3;
    *(uint8_t*)0x7fff001fece1 = 0x5a;
    *(uint64_t*)0x7fff001fece0 = v4143;

    // 0x140b4255c: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = 0xd8;
    *(uint8_t*)0x7fff001fed06 = 0x82;
    *(uint8_t*)0x7fff001fed05 = 0x55;
    *(uint8_t*)0x7fff001fed04 = 0x5a;
    *(uint8_t*)0x7fff001fed03 = 0xa9;
    *(uint8_t*)0x7fff001fed02 = 0x99;
    *(uint8_t*)0x7fff001fed01 = 0x6e;
    *(uint64_t*)0x7fff001fed00 = v4378;

    // 0x140b42570: mov qword ptr [rbp - 0x118], r11
    *(uint8_t*)0x7fff001fed1f = 0xa;
    *(uint8_t*)0x7fff001fed1e = 0x6e;
    *(uint8_t*)0x7fff001fed1d = 0x5f;
    *(uint8_t*)0x7fff001fed1c = 0x68;
    *(uint8_t*)0x7fff001fed1b = 0xaa;
    *(uint8_t*)0x7fff001fed1a = 0x46;
    *(uint8_t*)0x7fff001fed19 = 0x65;
    *(uint64_t*)0x7fff001fed18 = v4398;

    // 0x140b4257d: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v4424;

    // 0x140b425c7: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v4511;

    // 0x140b425e9: mov qword ptr [rbp - 0x160], r15
    *(uint8_t*)0x7fff001fecd7 = 0x10;
    *(uint8_t*)0x7fff001fecd6 = 0xa8;
    *(uint8_t*)0x7fff001fecd5 = 0x82;
    *(uint8_t*)0x7fff001fecd4 = 0xd9;
    *(uint8_t*)0x7fff001fecd3 = 0xaf;
    *(uint8_t*)0x7fff001fecd2 = 0x50;
    *(uint8_t*)0x7fff001fecd1 = 0x43;
    *(uint64_t*)0x7fff001fecd0 = v4546;

    // 0x140b42684: mov qword ptr [rbp - 0x138], rsi
    *(uint8_t*)0x7fff001fecff = 0xb6;
    *(uint8_t*)0x7fff001fecfe = 0xa6;
    *(uint8_t*)0x7fff001fecfd = 0x98;
    *(uint8_t*)0x7fff001fecfc = 0x73;
    *(uint8_t*)0x7fff001fecfb = 0xb0;
    *(uint8_t*)0x7fff001fecfa = 0x10;
    *(uint8_t*)0x7fff001fecf9 = 0xd2;
    *(uint64_t*)0x7fff001fecf8 = v4732;

    // 0x140b426f1: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v4873;

    // 0x140b42756: mov qword ptr [rbp - 0x190], r10
    *(uint8_t*)0x7fff001feca7 = 0x66;
    *(uint8_t*)0x7fff001feca6 = 0x86;
    *(uint8_t*)0x7fff001feca5 = 0xb0;
    *(uint8_t*)0x7fff001feca4 = 0xd4;
    *(uint8_t*)0x7fff001feca3 = 0x9e;
    *(uint8_t*)0x7fff001feca2 = 0xe8;
    *(uint8_t*)0x7fff001feca1 = 0x57;
    *(uint64_t*)0x7fff001feca0 = v4985;

    // 0x140b427ee: mov qword ptr [rbp - 0x148], rsi
    *(uint8_t*)0x7fff001fecef = 0xee;
    *(uint8_t*)0x7fff001fecee = 0x8f;
    *(uint8_t*)0x7fff001feced = 0x73;
    *(uint8_t*)0x7fff001fecec = 0xfe;
    *(uint8_t*)0x7fff001feceb = 0xfd;
    *(uint8_t*)0x7fff001fecea = 0x4d;
    *(uint8_t*)0x7fff001fece9 = 0x6f;
    *(uint64_t*)0x7fff001fece8 = v5167;

    // 0x140b42835: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = 0xd4;
    *(uint8_t*)0x7fff001fecf6 = 0x9a;
    *(uint8_t*)0x7fff001fecf5 = 0x31;
    *(uint8_t*)0x7fff001fecf4 = 0xf;
    *(uint8_t*)0x7fff001fecf3 = 0xc2;
    *(uint8_t*)0x7fff001fecf2 = 0xd0;
    *(uint8_t*)0x7fff001fecf1 = 0xf2;
    *(uint64_t*)0x7fff001fecf0 = v5247;

    // 0x140b4284c: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5276;

    // 0x140b428b4: mov qword ptr [rbp - 0x38], r13
    *(uint8_t*)0x7fff001fedff = 0x41;
    *(uint8_t*)0x7fff001fedfe = 0xfc;
    *(uint8_t*)0x7fff001fedfd = 0x41;
    *(uint8_t*)0x7fff001fedfc = 0xbc;
    *(uint8_t*)0x7fff001fedfb = 0xc1;
    *(uint8_t*)0x7fff001fedfa = 0xb8;
    *(uint8_t*)0x7fff001fedf9 = 0x72;
    *(uint64_t*)0x7fff001fedf8 = v4124;

    // 0x140b428c8: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v5434;

    // 0x140b428e2: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xeeec33f70f592803;

    // 0x140b428e8: mov dword ptr [rbp - 0xc4], ebx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint32_t*)0x7fff001fed6c = 0x0;

    // 0x140b42927: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x3c4f872c69fb8b1e;

    // 0x140b4292e: mov byte ptr [rbp - 5], r11b
    *(uint8_t*)0x7fff001fee2b = 0x0;

    // 0x140b42973: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xc3a06c46e1f53484;

    // 0x140b4297a: mov dword ptr [rbp - 0xc0], esi
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint8_t*)0x7fff001fed70 = 0x0;
    *(uint32_t*)0x7fff001fed70 = 0x0;

    // 0x140b429af: mov qword ptr [rbp - 0x168], r10
    *(uint8_t*)0x7fff001feccf = 0x8;
    *(uint8_t*)0x7fff001fecce = 0xcd;
    *(uint8_t*)0x7fff001feccd = 0xf3;
    *(uint8_t*)0x7fff001feccc = 0xd8;
    *(uint8_t*)0x7fff001feccb = 0x20;
    *(uint8_t*)0x7fff001fecca = 0xfc;
    *(uint8_t*)0x7fff001fecc9 = 0xd2;
    *(uint64_t*)0x7fff001fecc8 = v5707;

    // 0x140b429d4: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v5755;

    // 0x140b42a57: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v5910;

    // 0x140b42a6f: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = 0xc1;
    *(uint8_t*)0x7fff001fed16 = 0x2;
    *(uint8_t*)0x7fff001fed15 = 0xfa;
    *(uint8_t*)0x7fff001fed14 = 0x58;
    *(uint8_t*)0x7fff001fed13 = 0x87;
    *(uint8_t*)0x7fff001fed12 = 0x8b;
    *(uint8_t*)0x7fff001fed11 = 0x22;
    *(uint64_t*)0x7fff001fed10 = v5936;

    // 0x140b42a79: mov byte ptr [rbp - 4], bl
    *(uint8_t*)0x7fff001fee2c = 0x1;

    // 0x140b42ab8: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0xcf;
    *(uint8_t*)0x7fff001fed26 = 0x55;
    *(uint8_t*)0x7fff001fed25 = 0x1b;
    *(uint8_t*)0x7fff001fed24 = 0xd1;
    *(uint8_t*)0x7fff001fed23 = 0x22;
    *(uint8_t*)0x7fff001fed22 = 0x96;
    *(uint8_t*)0x7fff001fed21 = 0x7b;
    *(uint64_t*)0x7fff001fed20 = v6020;

    // 0x140b42ac3: mov byte ptr [rbp - 3], r10b
    *(uint8_t*)0x7fff001fee2d = 0x1;

    // 0x140b42b04: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x97ea66452200b1ce;

    // 0x140b42b0b: mov qword ptr [rbp - 0x108], rsi
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v6126;

    // 0x140b42b15: mov byte ptr [rbp - 2], cl
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x140b42b23: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6161;

    // 0x140b42bbd: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v6332;

    // 0x140b42bd5: cmp r11, rcx
    *(bytes<0>*)<sym> = t388;

    // 0x140b42bdc: mov byte ptr [rbp - 1], sil
    *(uint8_t*)0x7fff001fee2f = t389;
    *(uint8_t*)0x7fff001fee2f = t389;

    // 0x140b42c1b: cmp r10, rcx
    *(bytes<0>*)<sym> = t390;

    // 0x140b42c2b: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v6451;

    // 0x140b42c6b: mov r8d, esi
    *(bytes<0>*)<sym> = t391;

    // 0x140b42c83: cmp r10, rcx
    *(bytes<0>*)<sym> = t392;

    // 0x140b42c89: mov esi, eax
    *(bytes<0>*)<sym> = t393;

    // 0x140b42c8b: mov dword ptr [rbp - 0xbc], eax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = t394;
    *(uint32_t*)0x7fff001fed74 = t393;

    // 0x140b42cbe: movups xmmword ptr [r11 + rcx], xmm0
    *(uint8_t*)0x7fff001fec1f = 0xff;
    *(uint8_t*)0x7fff001fec1e = 0xff;
    *(uint8_t*)0x7fff001fec1d = 0xff;
    *(uint8_t*)0x7fff001fec1c = 0xff;
    *(uint8_t*)0x7fff001fec1b = 0xff;
    *(uint8_t*)0x7fff001fec1a = 0xff;
    *(uint8_t*)0x7fff001fec19 = 0xff;
    *(uint8_t*)0x7fff001fec18 = 0xff;
    *(uint128_t*)0x7fff001fec10 = 0xffffffffffffffffea705fa9313626e8;

    // 0x140b42cd2: mov qword ptr [r11 + rcx], r15
    *(uint64_t*)0x7fff001fec10 = v6660;

    // 0x140b42ce0: mov qword ptr [rbp - 0x68], rbx
    *(uint8_t*)0x7fff001fedcf = t395;
    *(uint8_t*)0x7fff001fedce = t396;
    *(uint8_t*)0x7fff001fedcd = t397;
    *(uint8_t*)0x7fff001fedcc = t398;
    *(uint8_t*)0x7fff001fedcb = t399;
    *(uint8_t*)0x7fff001fedca = t400;
    *(uint8_t*)0x7fff001fedc9 = t401;
    *(uint64_t*)0x7fff001fedc8 = v6684;

    // 0x140b42d2a: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v6790;

    // 0x140b42d31: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0xd;
    *(uint8_t*)0x7fff001fee06 = 0x2d;
    *(uint8_t*)0x7fff001fee05 = 0x6e;
    *(uint8_t*)0x7fff001fee04 = 0xf0;
    *(uint8_t*)0x7fff001fee03 = 0xbe;
    *(uint8_t*)0x7fff001fee02 = 0xd7;
    *(uint8_t*)0x7fff001fee01 = 0xb3;
    *(uint64_t*)0x7fff001fee00 = v6814;

    // 0x140b42d68: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x24;
    *(uint8_t*)0x7fff001fedee = 0x7;
    *(uint8_t*)0x7fff001feded = 0x63;
    *(uint8_t*)0x7fff001fedec = 0x5e;
    *(uint8_t*)0x7fff001fedeb = 0xd5;
    *(uint8_t*)0x7fff001fedea = 0xbe;
    *(uint8_t*)0x7fff001fede9 = 0xc0;
    *(uint64_t*)0x7fff001fede8 = v6856;

    // 0x140b42db1: mov qword ptr [rbp - 0x50], r10
    *(uint8_t*)0x7fff001fede7 = t402;
    *(uint8_t*)0x7fff001fede6 = t403;
    *(uint8_t*)0x7fff001fede5 = t404;
    *(uint8_t*)0x7fff001fede4 = t405;
    *(uint8_t*)0x7fff001fede3 = t406;
    *(uint8_t*)0x7fff001fede2 = t407;
    *(uint8_t*)0x7fff001fede1 = t408;
    *(uint64_t*)0x7fff001fede0 = v6883;

    // 0x140b42db9: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t409;
    *(uint8_t*)0x7fff001fedde = t410;
    *(uint8_t*)0x7fff001feddd = t411;
    *(uint8_t*)0x7fff001feddc = t412;
    *(uint8_t*)0x7fff001feddb = t413;
    *(uint8_t*)0x7fff001fedda = t414;
    *(uint8_t*)0x7fff001fedd9 = t415;
    *(uint64_t*)0x7fff001fedd8 = v6951;

    // 0x140b42df7: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v7054;

    // 0x140b42e02: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v7069;

    // 0x140b42e0d: mov eax, r15d
    *(bytes<0>*)<sym> = t416;

    // 0x140b42e10: and eax, 0x1d8ca58c
    *(bytes<0>*)<sym> = t417;

    // 0x140b42e15: add eax, eax
    *(bytes<0>*)<sym> = t418;

    // 0x140b42e1c: lea ebx, [r15 + rsi]
    *(bytes<0>*)<sym> = t419;

    // 0x140b42e26: and ebx, r13d
    *(bytes<0>*)<sym> = t420;

    // 0x140b42e29: neg eax
    *(bytes<0>*)<sym> = t421;

    // 0x140b42e2b: lea r10d, [r15 + rax]
    *(bytes<0>*)<sym> = t422;

    // 0x140b42e2f: add r10d, 0x3d8ca58c
    *(bytes<0>*)<sym> = t423;

    // 0x140b42e36: and r10d, r13d
    *(bytes<0>*)<sym> = t424;

    // 0x140b42e47: and ecx, 0x303d9859
    *(bytes<0>*)<sym> = t425;

    // 0x140b42e4f: cmp ebx, esi
    *(bytes<0>*)<sym> = t426;

    // 0x140b42e56: cmp r10d, ebx
    *(bytes<0>*)<sym> = t427;

    // 0x140b42e6f: mov qword ptr [r11 + rax], rbx
    *(uint8_t*)0x7fff001fec17 = 0x16;
    *(uint8_t*)0x7fff001fec16 = 0x8f;
    *(uint8_t*)0x7fff001fec15 = 0xa0;
    *(uint8_t*)0x7fff001fec14 = 0xa8;
    *(uint8_t*)0x7fff001fec13 = 0x15;
    *(uint8_t*)0x7fff001fec12 = 0xe3;
    *(uint8_t*)0x7fff001fec11 = 0x5a;
    *(uint64_t*)0x7fff001fec10 = v7217;

    // 0x140b42e73: add edi, edx
    *(bytes<0>*)<sym> = t428;

    // 0x140b42e7b: lea eax, [rdi + r11]
    *(bytes<0>*)<sym> = t429;

    // 0x140b42e81: and ebx, r13d
    *(bytes<0>*)<sym> = t430;

    // 0x140b42e84: sub eax, ecx
    *(bytes<0>*)<sym> = t431;

    // 0x140b42e86: sub eax, esi
    *(bytes<0>*)<sym> = t432;

    // 0x140b42e88: and r13d, eax
    *(bytes<0>*)<sym> = t433;

    // 0x140b42e99: cmp ebx, r11d
    *(bytes<0>*)<sym> = t434;

    // 0x140b42ea0: test edi, 0x3fffffff
    *(bytes<0>*)<sym> = t435;

    // 0x140b42eb2: cmp r13d, ebx
    *(bytes<0>*)<sym> = t436;

    // 0x140b42ed0: mov qword ptr [rdi + r11], rbx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x0;
    *(uint8_t*)0x7fff001ff00b = 0x0;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0x0;
    *(uint64_t*)0x7fff001ff008 = v7358;

    // 0x140b42ed4: add ecx, esi
    *(bytes<0>*)<sym> = t437;

    // 0x140b42ed6: neg ecx
    *(bytes<0>*)<sym> = t438;

    // 0x140b42ed8: test ecx, 0x3fffffff
    *(bytes<0>*)<sym> = t439;

    // 0x140b42efb: movzx eax, dl
    *(bytes<0>*)<sym> = t440;
    *(bytes<0>*)<sym> = t441;

    // 0x140b42f45: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t442;
    *(uint8_t*)0x7fff001fedc6 = t443;
    *(uint8_t*)0x7fff001fedc5 = t444;
    *(uint8_t*)0x7fff001fedc4 = t445;
    *(uint8_t*)0x7fff001fedc3 = t446;
    *(uint8_t*)0x7fff001fedc2 = t447;
    *(uint8_t*)0x7fff001fedc1 = t448;
    *(uint64_t*)0x7fff001fedc0 = v7554;

    // 0x140b42f49: mov eax, r15d
    *(bytes<0>*)<sym> = t416;

    // 0x140b42f4c: and eax, 0x46c080dd
    *(bytes<0>*)<sym> = t449;

    // 0x140b42f80: and r15d, 0x18ef90cd
    *(bytes<0>*)<sym> = t450;

    // 0x140b42f87: cmp rdi, rdx
    *(bytes<0>*)<sym> = t451;

    // 0x140b42f8a: adc eax, 0
    *(bytes<0>*)<sym> = t452;

    // 0x140b42f90: cmp rdi, rcx
    *(bytes<0>*)<sym> = t453;

    // 0x140b42f93: sbb eax, r15d
    *(bytes<0>*)<sym> = t454;

    // 0x140b42f96: add eax, 0xc77c866
    *(bytes<0>*)<sym> = t455;

    // 0x140b43023: mov eax, dword ptr [rbp - 0xbc]
    *(bytes<0>*)<sym> = t393;

    // 0x140b430b0: mov qword ptr [rbp - 0x28], r10
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v8021;

    // 0x140b43201: mov qword ptr [r13], r11
    *(uint8_t*)0x7fff001fee47 = 0xd;
    *(uint8_t*)0x7fff001fee46 = 0x2d;
    *(uint8_t*)0x7fff001fee45 = 0x6e;
    *(uint8_t*)0x7fff001fee44 = 0xf0;
    *(uint8_t*)0x7fff001fee43 = 0xbe;
    *(uint8_t*)0x7fff001fee42 = 0xd7;
    *(uint8_t*)0x7fff001fee41 = 0xb3;
    *(uint64_t*)0x7fff001fee40 = v8350;

    // 0x140b43209: mov qword ptr [r13 + 8], r11
    *(uint8_t*)0x7fff001fee4f = t456;
    *(uint8_t*)0x7fff001fee4e = t457;
    *(uint8_t*)0x7fff001fee4d = t458;
    *(uint8_t*)0x7fff001fee4c = t459;
    *(uint8_t*)0x7fff001fee4b = t460;
    *(uint8_t*)0x7fff001fee4a = t461;
    *(uint8_t*)0x7fff001fee49 = t462;
    *(uint64_t*)0x7fff001fee48 = v8363;

    // 0x140b4320d: mov qword ptr [r13 + 0x30], r12
    *(uint8_t*)0x7fff001fee77 = t463;
    *(uint8_t*)0x7fff001fee76 = t464;
    *(uint8_t*)0x7fff001fee75 = t465;
    *(uint8_t*)0x7fff001fee74 = t466;
    *(uint8_t*)0x7fff001fee73 = t467;
    *(uint8_t*)0x7fff001fee72 = t468;
    *(uint8_t*)0x7fff001fee71 = t469;
    *(uint64_t*)0x7fff001fee70 = v7816;

    // 0x140b43211: mov qword ptr [r13 + 0xe0], rdx
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint64_t*)0x7fff001fef20 = v8144;

    // 0x140b43218: mov qword ptr [r13 + 0xd8], rax
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint64_t*)0x7fff001fef18 = v8125;

    // 0x140b4321f: mov qword ptr [r13 + 0xe8], r8
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint64_t*)0x7fff001fef28 = v8249;

    // 0x140b4322c: movzx eax, r15b
    *(bytes<0>*)<sym> = t470;
    *(bytes<0>*)<sym> = t471;

    // 0x140b43230: and eax, ebx
    *(bytes<0>*)<sym> = t472;

    // 0x140b43256: mov qword ptr [r13 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t473;
    *(uint8_t*)0x7fff001fef36 = t474;
    *(uint8_t*)0x7fff001fef35 = t475;
    *(uint8_t*)0x7fff001fef34 = t476;
    *(uint8_t*)0x7fff001fef33 = t477;
    *(uint8_t*)0x7fff001fef32 = t478;
    *(uint8_t*)0x7fff001fef31 = t479;
    *(uint64_t*)0x7fff001fef30 = v8473;

    // 0x140b43289: mov qword ptr [r11 + 0x150], rcx
    *(uint8_t*)0x7fff001fef97 = t480;
    *(uint8_t*)0x7fff001fef96 = t481;
    *(uint8_t*)0x7fff001fef95 = t482;
    *(uint8_t*)0x7fff001fef94 = t483;
    *(uint8_t*)0x7fff001fef93 = t484;
    *(uint8_t*)0x7fff001fef92 = t485;
    *(uint8_t*)0x7fff001fef91 = t486;
    *(uint64_t*)0x7fff001fef90 = v8524;

    // 0x140b432b3: mov qword ptr [r11 + 0x158], rcx
    *(uint8_t*)0x7fff001fef9f = t487;
    *(uint8_t*)0x7fff001fef9e = t488;
    *(uint8_t*)0x7fff001fef9d = t489;
    *(uint8_t*)0x7fff001fef9c = t490;
    *(uint8_t*)0x7fff001fef9b = t491;
    *(uint8_t*)0x7fff001fef9a = t492;
    *(uint8_t*)0x7fff001fef99 = t493;
    *(uint64_t*)0x7fff001fef98 = v8555;

    // 0x140b43305: mov qword ptr [r11 + 0x168], rsi
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = v8629;

    // 0x140b4330c: mov qword ptr [r11 + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v8621;

    // 0x140b43402: mov qword ptr [r11 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t494;
    *(uint8_t*)0x7fff001fefb6 = t495;
    *(uint8_t*)0x7fff001fefb5 = t496;
    *(uint8_t*)0x7fff001fefb4 = t497;
    *(uint8_t*)0x7fff001fefb3 = t498;
    *(uint8_t*)0x7fff001fefb2 = t499;
    *(uint8_t*)0x7fff001fefb1 = t500;
    *(uint64_t*)0x7fff001fefb0 = v8932;

    // 0x140b43492: mov qword ptr [r11 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = 0xa2;
    *(uint8_t*)0x7fff001fefde = 0x26;
    *(uint8_t*)0x7fff001fefdd = 0x23;
    *(uint8_t*)0x7fff001fefdc = 0xff;
    *(uint8_t*)0x7fff001fefdb = 0xc3;
    *(uint8_t*)0x7fff001fefda = 0xc3;
    *(uint8_t*)0x7fff001fefd9 = 0x7f;
    *(uint64_t*)0x7fff001fefd8 = v9091;

    // 0x1403aed43: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0xed;
    *(uint64_t*)0x7fff001fee38 = 0x1403aed48;

    // 0x1403aed50: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0xed;
    *(uint64_t*)0x7fff001feff8 = 0x1403aed54;

    // 0x0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t501;
    *(uint8_t*)0x0 = t501;

    // 0x2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t502;
    *(uint8_t*)0x0 = t502;

    // 0x4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t503;
    *(uint8_t*)0x0 = t503;

    // 0x6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t504;
    *(uint8_t*)0x0 = t504;

    // 0x8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t505;
    *(uint8_t*)0x0 = t505;

    // 0xa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t506;
    *(uint8_t*)0x0 = t506;

    // 0xc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t507;
    *(uint8_t*)0x0 = t507;

    // 0xe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t508;
    *(uint8_t*)0x0 = t508;

    // 0x10: add byte ptr [rax], al
    *(uint8_t*)0x0 = t509;
    *(uint8_t*)0x0 = t509;

    // 0x12: add byte ptr [rax], al
    *(uint8_t*)0x0 = t510;
    *(uint8_t*)0x0 = t510;

    // 0x14: add byte ptr [rax], al
    *(uint8_t*)0x0 = t511;
    *(uint8_t*)0x0 = t511;

    // 0x16: add byte ptr [rax], al
    *(uint8_t*)0x0 = t512;
    *(uint8_t*)0x0 = t512;

    // 0x18: add byte ptr [rax], al
    *(uint8_t*)0x0 = t513;
    *(uint8_t*)0x0 = t513;

    // 0x1a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t514;
    *(uint8_t*)0x0 = t514;

    // 0x1c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t515;
    *(uint8_t*)0x0 = t515;

    // 0x1e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t516;
    *(uint8_t*)0x0 = t516;

    // 0x20: add byte ptr [rax], al
    *(uint8_t*)0x0 = t517;
    *(uint8_t*)0x0 = t517;

    // 0x22: add byte ptr [rax], al
    *(uint8_t*)0x0 = t518;
    *(uint8_t*)0x0 = t518;

    // 0x24: add byte ptr [rax], al
    *(uint8_t*)0x0 = t519;
    *(uint8_t*)0x0 = t519;

    // 0x26: add byte ptr [rax], al
    *(uint8_t*)0x0 = t520;
    *(uint8_t*)0x0 = t520;

    // 0x28: add byte ptr [rax], al
    *(uint8_t*)0x0 = t521;
    *(uint8_t*)0x0 = t521;

    // 0x2a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t522;
    *(uint8_t*)0x0 = t522;

    // 0x2c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t523;
    *(uint8_t*)0x0 = t523;

    // 0x2e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t524;
    *(uint8_t*)0x0 = t524;

    // 0x30: add byte ptr [rax], al
    *(uint8_t*)0x0 = t525;
    *(uint8_t*)0x0 = t525;

    // 0x32: add byte ptr [rax], al
    *(uint8_t*)0x0 = t526;
    *(uint8_t*)0x0 = t526;

    // 0x34: add byte ptr [rax], al
    *(uint8_t*)0x0 = t527;
    *(uint8_t*)0x0 = t527;

    // 0x36: add byte ptr [rax], al
    *(uint8_t*)0x0 = t528;
    *(uint8_t*)0x0 = t528;

    // 0x38: add byte ptr [rax], al
    *(uint8_t*)0x0 = t529;
    *(uint8_t*)0x0 = t529;

    // 0x3a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t530;
    *(uint8_t*)0x0 = t530;

    // 0x3c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t531;
    *(uint8_t*)0x0 = t531;

    // 0x3e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t532;
    *(uint8_t*)0x0 = t532;

    // 0x40: add byte ptr [rax], al
    *(uint8_t*)0x0 = t533;
    *(uint8_t*)0x0 = t533;

    // 0x42: add byte ptr [rax], al
    *(uint8_t*)0x0 = t534;
    *(uint8_t*)0x0 = t534;

    // 0x44: add byte ptr [rax], al
    *(uint8_t*)0x0 = t535;
    *(uint8_t*)0x0 = t535;

    // 0x46: add byte ptr [rax], al
    *(uint8_t*)0x0 = t536;
    *(uint8_t*)0x0 = t536;

    // 0x48: add byte ptr [rax], al
    *(uint8_t*)0x0 = t537;
    *(uint8_t*)0x0 = t537;

    // 0x4a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t538;
    *(uint8_t*)0x0 = t538;

    // 0x4c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t539;
    *(uint8_t*)0x0 = t539;

    // 0x4e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t540;
    *(uint8_t*)0x0 = t540;

    // 0x50: add byte ptr [rax], al
    *(uint8_t*)0x0 = t541;
    *(uint8_t*)0x0 = t541;

    // 0x52: add byte ptr [rax], al
    *(uint8_t*)0x0 = t542;
    *(uint8_t*)0x0 = t542;

    // 0x54: add byte ptr [rax], al
    *(uint8_t*)0x0 = t543;
    *(uint8_t*)0x0 = t543;
```
