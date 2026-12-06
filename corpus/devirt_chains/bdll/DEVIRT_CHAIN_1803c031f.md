# Devirtualized pseudocode — chain bdll_1803c031f

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803c031f` |
| seed | `0x1623b55ee2880a4f` |
| insns_emulated | `3888` |
| expected_insns | `1225` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1452` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1125 |
| raw mem_writes | 6701 |
| stmts after lifting | 2708 |
| constant-only writes before fold | 1517 |
| constant-only writes after fold  | 1517 |
| byte-stores coalesced | 155 |
| stmts killed by DCE | 797 |
| CSE duplicate RHS avoided | 56 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.55 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x1802f4fc0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x1454
```

## CSE common sub-expressions

```
    t1 = (0x38 + v2813)
    t2 = (v2813 >> 0x2a)
    t3 = (v2828 & v2837)
    t4 = zext<?>(v2854)
    t5 = (v2855 << 0x2a)
    t6 = (v2863 | v2839)
    t7 = concat(extract<63:8>(v2051), 0x0)
    t8 = zext<?>(v3196)
    t9 = concat(extract<63:8>(v3197), 0x1)
   t10 = (v3206 - v2870)
   t11 = (v3404 ^ v3402)
   t12 = (v3408 * v3402)
   t13 = (v3419 >> 0x3c)
   t14 = (v3428 >> 0x20)
   t15 = (v3430 >> (zext<64>(extract<7:0>(v3421)) & 0x3f))
   t16 = (v3446 ^ v3444)
   t17 = (v3448 * v3444)
   t18 = (v3459 >> 0x3c)
   t19 = (v3468 >> 0x20)
   t20 = (v3470 >> (zext<64>(extract<7:0>(v3461)) & 0x3f))
   t21 = (v3437 ^ v3415)
   t22 = (v3484 * v3402)
   t23 = (v3477 ^ v3455)
   t24 = (v3495 * v3444)
   t25 = (v3502 ^ v3491)
   t26 = concat(extract<63:8>(v2055), ((v3521 == 1) ? 0x1 : 0x0))
   t27 = (v3542 ^ v3529)
   t28 = (v3544 * v3529)
   t29 = (v3555 >> 0x3c)
   t30 = (v3564 >> 0x20)
   t31 = (v3566 >> (zext<64>(extract<7:0>(v3557)) & 0x3f))
   t32 = (v3573 ^ v3551)
   t33 = (v3580 * v3529)
   t34 = (v3587 ^ v3491)
   t35 = concat(extract<63:8>(v3491), ((v3619 == 1) ? 0x1 : 0x0))
   t36 = (v3629 ^ v3627)
   t37 = (v3631 * v3627)
   t38 = (v3642 >> 0x3c)
   t39 = (v3651 >> 0x20)
   t40 = (v3653 >> (zext<64>(extract<7:0>(v3644)) & 0x3f))
   t41 = (v3660 ^ v3638)
   t42 = (v3667 * v3627)
   t43 = (v3674 ^ v3591)
   t44 = concat(extract<63:8>(v3406), ((v3693 == 1) ? 0x1 : 0x0))
   t45 = concat(extract<63:8>(v3491), (((v3619 == 1) ? 0x1 : 0x0) & ((v3521 == 1) ? 0x1 : 0x0)))
   t46 = concat(extract<63:8>(v3406), 0x0)
   t47 = (v4354 + v3275)
   t48 = (v5756 * v5752)
   t49 = (v5786 * v5754)
   t50 = (v5803 + v5788)
   t51 = concat(v1039, v1037, v1035, v1033, v1031, v1029, v1027, v1025)
   t52 = (v5838 - v5866)
   t53 = (v5866 - v5770)
   t54 = (v6129 ^ v6125)
   t55 = (v6131 * v6125)
   t56 = (v6142 >> 0x3c)
   t57 = (v6151 >> 0x20)
   t58 = (v6153 >> (zext<64>(extract<7:0>(v6144)) & 0x3f))
   t59 = (v6160 ^ v6138)
   t60 = (v6176 ^ v6174)
   t61 = (v6178 * v6174)
   t62 = (v6189 >> 0x3c)
   t63 = (v6198 >> 0x20)
   t64 = (v6200 >> (zext<64>(extract<7:0>(v6191)) & 0x3f))
   t65 = (v6167 * v6125)
   t66 = (v6207 ^ v6185)
   t67 = (v6218 * v6174)
   t68 = (v6225 ^ v6214)
   t69 = (v6290 ^ v6283)
   t70 = concat(0x2, ((v6297 == 1) ? 0x1 : 0x0))
   t71 = (v6318 ^ v6316)
   t72 = (v6320 * v6316)
   t73 = (v6331 >> 0x3c)
   t74 = (v6340 >> 0x20)
   t75 = (v6342 >> (zext<64>(extract<7:0>(v6333)) & 0x3f))
   t76 = (v6349 ^ v6327)
   t77 = (v6356 * v6316)
   t78 = (v6363 ^ v6214)
   t79 = (v6374 ^ v6367)
   t80 = concat(0x0, ((v6381 == 1) ? 0x1 : 0x0))
   t81 = (v6391 ^ v6389)
   t82 = (v6393 * v6389)
   t83 = (v6404 >> 0x3c)
   t84 = (v6413 >> 0x20)
   t85 = (v6415 >> (zext<64>(extract<7:0>(v6406)) & 0x3f))
   t86 = (v6422 ^ v6400)
   t87 = (v6429 * v6389)
   t88 = (v6436 ^ v6214)
   t89 = (v6447 ^ v6440)
   t90 = concat(0xc99a5cb8d2e757, ((v6454 == 1) ? 0x1 : 0x0))
   t91 = (v6464 ^ v6462)
   t92 = (v6466 * v6462)
   t93 = (v6477 >> 0x3c)
   t94 = (v6473 >> 0x20)
   t95 = (v6488 >> (zext<64>(extract<7:0>(v6481)) & 0x3f))
   t96 = (v6495 ^ v6479)
   t97 = (v6502 * v6462)
   t98 = (v6509 ^ v6214)
   t99 = (v6513 - v6520)
  t100 = (v6536 + v6528)
  t101 = concat(0x0, (((v6381 == 1) ? 0x1 : 0x0) & ((v6297 == 1) ? 0x1 : 0x0)))
  t102 = concat(0x0, ((((v6381 == 1) ? 0x1 : 0x0) & ((v6297 == 1) ? 0x1 : 0x0)) & ((v6454 == 1) ? 0x1 : 0x0)))
  t103 = zext<?>(v6561)
  t104 = zext<?>(v6564)
  t105 = (v6538 * v6565)
  t106 = (v6583 + v6520)
  t107 = (v6617 - v6587)
  t108 = (v6631 - v6587)
  t109 = (v6633 - v6627)
  t110 = (v6653 ^ v6649)
  t111 = (v6655 * v6649)
  t112 = (v6666 >> 0x3c)
  t113 = (v6675 >> 0x20)
  t114 = (v6677 >> (zext<64>(extract<7:0>(v6668)) & 0x3f))
  t115 = (v6684 ^ v6662)
  t116 = (v6691 * v6649)
  t117 = (v6698 ^ v3491)
  t118 = (v6726 - v6587)
  t119 = (v6728 - v6627)
  t120 = (v6752 + v6744)
  t121 = (v6587 + v4185)
  t122 = (v6762 + v6627)
  t123 = (v6376 | v6292)
  t124 = (v6834 - v6836)
  t125 = (v6798 | v6449)
  t126 = (0x768c + (v6888 + v6790))
  t127 = concat(extract<63:8>(v6890), ((v6869 == 0) ? 0x1 : 0x0))
  t128 = concat(extract<63:8>(v6890), (((v6869 == 0) ? 0x1 : 0x0) & 0x68))
  t129 = (v6921 * v6832)
  t130 = zext<?>(v6941)
  t131 = zext<?>(v6944)
  t132 = (v6956 | v6945)
  t133 = (v6945 | v6954)
  t134 = (v6977 * v6838)
  t135 = (v6923 - v6836)
  t136 = (v6983 - v6979)
  t137 = (v6999 + v6991)
  t138 = (v6838 - v6979)
  t139 = (v6979 + v6836)
  t140 = (v7093 - v4250)
  t141 = (v7139 - v7130)
  t142 = (v7149 | v6565)
  t143 = (v7141 + v7169)
  t144 = (v7171 * v7151)
  t145 = (v7169 - v7173)
  t146 = (v7177 + v7141)
  t147 = (v7195 * v7137)
  t148 = (v7185 - v7130)
  t149 = (v7209 + v7201)
  t150 = (v7197 + v7201)
  t151 = (v7173 + v7130)
  t152 = (v7187 - v7235)
  t153 = (v7219 - v7235)
  t154 = (v7227 + v7235)
  t155 = (v7283 + v7275)
  t156 = (v7329 - v7327)
  t157 = (v7331 - v7320)
  t158 = (v7349 + v7347)
  t159 = (v7402 * v4224)
  t160 = (v7409 * v7415)
  t161 = (v7422 + v5788)
  t162 = (v7454 - v7447)
  t163 = (v7464 + v7456)
  t164 = (v7466 * v7415)
  t165 = (v7480 + v7474)
  t166 = (v6963 * v7507)
  t167 = (v7513 * v7509)
  t168 = (v7515 + v4424)
  t169 = (v7509 * v7533)
  t170 = (v7535 + v7529)
  t171 = (v7592 * v7572)
  t172 = (v7666 * v7668)
  t173 = (v7668 - v7674)
  t174 = (v7670 - v7674)
  t175 = (v6970 * v7676)
  t176 = (v7674 + v7692)
  t177 = (v7684 - v7692)
  t178 = (v7676 - v7692)
  t179 = concat(0xdd3893, ((v6297 == 1) ? 0x1 : 0x0))
  t180 = concat(0xdd3893, (((v6297 == 1) ? 0x1 : 0x0) & ((v6454 == 1) ? 0x1 : 0x0)))
  t181 = concat(0xdd3893, ((((v6297 == 1) ? 0x1 : 0x0) & ((v6454 == 1) ? 0x1 : 0x0)) & ((v6381 == 1) ? 0x1 : 0x0)))
  t182 = zext<?>(v7846)
  t183 = zext<?>(v7851)
  t184 = concat(0x0, ((v3693 == 1) ? 0x1 : 0x0))
  t185 = concat(0x0, (((v3693 == 1) ? 0x1 : 0x0) & ((v3521 == 1) ? 0x1 : 0x0)))
  t186 = concat(0x0, ((v3619 == 1) ? 0x1 : 0x0))
  t187 = (v7966 | v7852)
  t188 = (v7994 * v7815)
  t189 = extract<127:64>((zext<?>(v7994) * 0xffffffff22c76ca8))
  t190 = (v7821 * v7987)
  t191 = (v7997 + v8001)
  t192 = (v7996 + v7800)
  t193 = (v8005 + zext<?>(v8015))
  t194 = (v8065 * v8057)
  t195 = -(v8067)
  t196 = (v8073 + v8053)
  t197 = (v8057 - v8067)
  t198 = (v8102 - v8089)
  t199 = (v8089 + v8067)
  t200 = (v8130 + v8122)
  t201 = (v8232 | v7852)
  t202 = (v8234 | v4650)
  t203 = (v8241 | v8218)
  t204 = (v8248 * v8196)
  t205 = extract<127:64>((zext<?>(v8248) * 0x325cb6c0da64a936))
  t206 = (v8311 - v8264)
  t207 = -((v8268 + zext<?>(v8329)))
  t208 = (v8351 + v8264)
  t209 = ((v8268 + v5002) + zext<?>(v8355))
  t210 = (v8361 + zext<?>(v8371))
  t211 = (v8445 + v6702)
  t212 = (v8499 - v8465)
  t213 = (v8577 + v8569)
  t214 = (v8834 * v6565)
  t215 = (v8824 - v8842)
  t216 = (v8854 + v8846)
  t217 = (v8846 - v8864)
  t218 = (v8876 + v8868)
  t219 = (v8898 + v8890)
  t220 = (v8930 + v8842)
  t221 = (v8938 + v8864)
  t222 = (v8962 + v6890)
  t223 = (v8978 + v8970)
  t224 = zext<?>(v9064)
  t225 = zext<?>(v9075)
  t226 = extract<63:56>(v2059)
  t227 = extract<55:48>(v2059)
  t228 = extract<47:40>(v2059)
  t229 = extract<39:32>(v2059)
  t230 = extract<31:24>(v2059)
  t231 = extract<23:16>(v2059)
  t232 = extract<15:8>(v2059)
  t233 = extract<63:56>(v2050)
  t234 = extract<55:48>(v2050)
  t235 = extract<47:40>(v2050)
  t236 = extract<39:32>(v2050)
  t237 = extract<31:24>(v2050)
  t238 = extract<23:16>(v2050)
  t239 = extract<15:8>(v2050)
  t240 = extract<63:56>(v2056)
  t241 = extract<55:48>(v2056)
  t242 = extract<47:40>(v2056)
  t243 = extract<39:32>(v2056)
  t244 = extract<31:24>(v2056)
  t245 = extract<23:16>(v2056)
  t246 = extract<15:8>(v2056)
  t247 = extract<63:56>(v2048)
  t248 = extract<55:48>(v2048)
  t249 = extract<47:40>(v2048)
  t250 = extract<39:32>(v2048)
  t251 = extract<31:24>(v2048)
  t252 = extract<23:16>(v2048)
  t253 = extract<15:8>(v2048)
  t254 = extract<63:56>(v2049)
  t255 = extract<55:48>(v2049)
  t256 = extract<47:40>(v2049)
  t257 = extract<39:32>(v2049)
  t258 = extract<31:24>(v2049)
  t259 = extract<23:16>(v2049)
  t260 = extract<15:8>(v2049)
  t261 = extract<63:56>(v2055)
  t262 = extract<55:48>(v2055)
  t263 = extract<47:40>(v2055)
  t264 = extract<39:32>(v2055)
  t265 = extract<31:24>(v2055)
  t266 = extract<23:16>(v2055)
  t267 = extract<15:8>(v2055)
  t268 = extract<63:56>(v2054)
  t269 = extract<55:48>(v2054)
  t270 = extract<47:40>(v2054)
  t271 = extract<39:32>(v2054)
  t272 = extract<31:24>(v2054)
  t273 = extract<23:16>(v2054)
  t274 = extract<15:8>(v2054)
  t275 = extract<63:56>(v2051)
  t276 = extract<55:48>(v2051)
  t277 = extract<47:40>(v2051)
  t278 = extract<39:32>(v2051)
  t279 = extract<31:24>(v2051)
  t280 = extract<23:16>(v2051)
  t281 = extract<15:8>(v2051)
  t282 = extract<63:56>(v2247)
  t283 = extract<55:48>(v2247)
  t284 = extract<47:40>(v2247)
  t285 = extract<39:32>(v2247)
  t286 = extract<31:24>(v2247)
  t287 = extract<23:16>(v2247)
  t288 = extract<15:8>(v2247)
  t289 = extract<63:56>(v2058)
  t290 = extract<55:48>(v2058)
  t291 = extract<47:40>(v2058)
  t292 = extract<39:32>(v2058)
  t293 = extract<31:24>(v2058)
  t294 = extract<23:16>(v2058)
  t295 = extract<15:8>(v2058)
  t296 = extract<63:56>(v2053)
  t297 = extract<55:48>(v2053)
  t298 = extract<47:40>(v2053)
  t299 = extract<39:32>(v2053)
  t300 = extract<31:24>(v2053)
  t301 = extract<23:16>(v2053)
  t302 = extract<15:8>(v2053)
  t303 = extract<63:56>(v2057)
  t304 = extract<55:48>(v2057)
  t305 = extract<47:40>(v2057)
  t306 = extract<39:32>(v2057)
  t307 = extract<31:24>(v2057)
  t308 = extract<23:16>(v2057)
  t309 = extract<15:8>(v2057)
  t310 = extract<63:56>(v2813)
  t311 = extract<55:48>(v2813)
  t312 = extract<47:40>(v2813)
  t313 = extract<39:32>(v2813)
  t314 = extract<31:24>(v2813)
  t315 = extract<23:16>(v2813)
  t316 = extract<15:8>(v2813)
  t317 = (v2839 - 0x38)
  t318 = (extract<31:0>(v2830) + zext<?>(v2848))
  t319 = extract<31:0>(v2992)
  t320 = (v3506 - v3513)
  t321 = ((v3521 == 1) ? 0x1 : 0x0)
  t322 = extract<63:56>(v3406)
  t323 = extract<55:48>(v3406)
  t324 = extract<47:40>(v3406)
  t325 = extract<39:32>(v3406)
  t326 = extract<31:24>(v3406)
  t327 = extract<23:16>(v3406)
  t328 = extract<15:8>(v3406)
  t329 = extract<63:56>(v3491)
  t330 = extract<55:48>(v3491)
  t331 = extract<47:40>(v3491)
  t332 = extract<39:32>(v3491)
  t333 = extract<31:24>(v3491)
  t334 = extract<23:16>(v3491)
  t335 = extract<15:8>(v3491)
  t336 = (v3604 - v3611)
  t337 = ((v3619 == 1) ? 0x1 : 0x0)
  t338 = (v3678 - v3685)
  t339 = ((v3693 == 1) ? 0x1 : 0x0)
  t340 = extract<63:56>(v4155)
  t341 = extract<55:48>(v4155)
  t342 = extract<47:40>(v4155)
  t343 = extract<39:32>(v4155)
  t344 = extract<31:24>(v4155)
  t345 = extract<23:16>(v4155)
  t346 = extract<15:8>(v4155)
  t347 = extract<63:56>(v4170)
  t348 = extract<55:48>(v4170)
  t349 = extract<47:40>(v4170)
  t350 = extract<39:32>(v4170)
  t351 = extract<31:24>(v4170)
  t352 = extract<23:16>(v4170)
  t353 = extract<15:8>(v4170)
  t354 = extract<63:56>(v4211)
  t355 = extract<55:48>(v4211)
  t356 = extract<47:40>(v4211)
  t357 = extract<39:32>(v4211)
  t358 = extract<31:24>(v4211)
  t359 = extract<23:16>(v4211)
  t360 = extract<15:8>(v4211)
  t361 = extract<63:56>(v4224)
  t362 = extract<55:48>(v4224)
  t363 = extract<47:40>(v4224)
  t364 = extract<39:32>(v4224)
  t365 = extract<31:24>(v4224)
  t366 = extract<23:16>(v4224)
  t367 = extract<15:8>(v4224)
  t368 = extract<63:56>(v4237)
  t369 = extract<55:48>(v4237)
  t370 = extract<47:40>(v4237)
  t371 = extract<39:32>(v4237)
  t372 = extract<31:24>(v4237)
  t373 = extract<23:16>(v4237)
  t374 = extract<15:8>(v4237)
  t375 = extract<63:56>(v4263)
  t376 = extract<55:48>(v4263)
  t377 = extract<47:40>(v4263)
  t378 = extract<39:32>(v4263)
  t379 = extract<31:24>(v4263)
  t380 = extract<23:16>(v4263)
  t381 = extract<15:8>(v4263)
  t382 = extract<63:56>(v4276)
  t383 = extract<55:48>(v4276)
  t384 = extract<47:40>(v4276)
  t385 = extract<39:32>(v4276)
  t386 = extract<31:24>(v4276)
  t387 = extract<23:16>(v4276)
  t388 = extract<15:8>(v4276)
  t389 = extract<63:56>(v4302)
  t390 = extract<55:48>(v4302)
  t391 = extract<47:40>(v4302)
  t392 = extract<39:32>(v4302)
  t393 = extract<31:24>(v4302)
  t394 = extract<23:16>(v4302)
  t395 = extract<15:8>(v4302)
  t396 = extract<63:56>(v4386)
  t397 = extract<55:48>(v4386)
  t398 = extract<47:40>(v4386)
  t399 = extract<39:32>(v4386)
  t400 = extract<31:24>(v4386)
  t401 = extract<23:16>(v4386)
  t402 = extract<15:8>(v4386)
  t403 = extract<63:56>(v5788)
  t404 = extract<55:48>(v5788)
  t405 = extract<47:40>(v5788)
  t406 = extract<39:32>(v5788)
  t407 = extract<31:24>(v5788)
  t408 = extract<23:16>(v5788)
  t409 = extract<15:8>(v5788)
  t410 = extract<63:56>(v5807)
  t411 = extract<55:48>(v5807)
  t412 = extract<47:40>(v5807)
  t413 = extract<39:32>(v5807)
  t414 = extract<31:24>(v5807)
  t415 = extract<23:16>(v5807)
  t416 = extract<15:8>(v5807)
  t417 = extract<63:56>(v6229)
  t418 = extract<55:48>(v6229)
  t419 = extract<47:40>(v6229)
  t420 = extract<39:32>(v6229)
  t421 = extract<31:24>(v6229)
  t422 = extract<23:16>(v6229)
  t423 = extract<15:8>(v6229)
  t424 = extract<63:56>(v6292)
  t425 = extract<55:48>(v6292)
  t426 = extract<47:40>(v6292)
  t427 = extract<39:32>(v6292)
  t428 = extract<31:24>(v6292)
  t429 = extract<23:16>(v6292)
  t430 = extract<15:8>(v6292)
  t431 = ((v6454 == 1) ? 0x1 : 0x0)
  t432 = ((((v6381 == 1) ? 0x1 : 0x0) & ((v6297 == 1) ? 0x1 : 0x0)) & ((v6454 == 1) ? 0x1 : 0x0))
  t433 = zext<?>(v6560)
  t434 = (v6561 & 0x1)
  t435 = extract<63:56>(v6565)
  t436 = extract<55:48>(v6565)
  t437 = extract<47:40>(v6565)
  t438 = extract<39:32>(v6565)
  t439 = extract<31:24>(v6564)
  t440 = extract<23:16>(v6564)
  t441 = extract<15:8>(v6564)
  t442 = extract<63:56>(v6702)
  t443 = extract<55:48>(v6702)
  t444 = extract<47:40>(v6702)
  t445 = extract<39:32>(v6702)
  t446 = extract<31:24>(v6702)
  t447 = extract<23:16>(v6702)
  t448 = extract<15:8>(v6702)
  t449 = extract<63:56>(v6890)
  t450 = extract<55:48>(v6890)
  t451 = extract<47:40>(v6890)
  t452 = extract<39:32>(v6890)
  t453 = extract<31:24>(v6890)
  t454 = extract<23:16>(v6890)
  t455 = extract<15:8>(v6890)
  t456 = (((v6869 == 0) ? 0x1 : 0x0) & 0x68)
  t457 = zext<?>(v6940)
  t458 = (v6941 & 0x1)
  t459 = extract<63:56>(v7047)
  t460 = extract<55:48>(v7047)
  t461 = extract<47:40>(v7047)
  t462 = extract<39:32>(v7047)
  t463 = extract<31:24>(v7047)
  t464 = extract<23:16>(v7047)
  t465 = extract<15:8>(v7047)
  t466 = extract<63:56>(v7151)
  t467 = extract<55:48>(v7151)
  t468 = extract<47:40>(v7151)
  t469 = extract<39:32>(v7151)
  t470 = extract<31:24>(v7151)
  t471 = extract<23:16>(v7151)
  t472 = extract<15:8>(v7151)
  t473 = extract<63:56>(v7299)
  t474 = extract<55:48>(v7299)
  t475 = extract<47:40>(v7299)
  t476 = extract<39:32>(v7299)
  t477 = extract<31:24>(v7299)
  t478 = extract<23:16>(v7299)
  t479 = extract<15:8>(v7299)
  t480 = extract<63:56>(v7426)
  t481 = extract<55:48>(v7426)
  t482 = extract<47:40>(v7426)
  t483 = extract<39:32>(v7426)
  t484 = extract<31:24>(v7426)
  t485 = extract<23:16>(v7426)
  t486 = extract<15:8>(v7426)
  t487 = extract<63:56>(v7488)
  t488 = extract<55:48>(v7488)
  t489 = extract<47:40>(v7488)
  t490 = extract<39:32>(v7488)
  t491 = extract<31:24>(v7488)
  t492 = extract<23:16>(v7488)
  t493 = extract<15:8>(v7488)
  t494 = extract<63:56>(v7551)
  t495 = extract<55:48>(v7551)
  t496 = extract<47:40>(v7551)
  t497 = extract<39:32>(v7551)
  t498 = extract<31:24>(v7551)
  t499 = extract<23:16>(v7551)
  t500 = extract<15:8>(v7551)
  t501 = extract<63:56>(v7616)
  t502 = extract<55:48>(v7616)
  t503 = extract<47:40>(v7616)
  t504 = extract<39:32>(v7616)
  t505 = extract<31:24>(v7616)
  t506 = extract<23:16>(v7616)
  t507 = extract<15:8>(v7616)
  t508 = extract<63:56>(v7744)
  t509 = extract<55:48>(v7744)
  t510 = extract<47:40>(v7744)
  t511 = extract<39:32>(v7744)
  t512 = extract<31:24>(v7744)
  t513 = extract<23:16>(v7744)
  t514 = extract<15:8>(v7744)
  t515 = extract<63:56>(v7763)
  t516 = extract<55:48>(v7763)
  t517 = extract<47:40>(v7763)
  t518 = extract<39:32>(v7763)
  t519 = extract<31:24>(v7763)
  t520 = extract<23:16>(v7763)
  t521 = extract<15:8>(v7763)
  t522 = ((((v6297 == 1) ? 0x1 : 0x0) & ((v6454 == 1) ? 0x1 : 0x0)) & ((v6381 == 1) ? 0x1 : 0x0))
  t523 = zext<?>(v7845)
  t524 = (v7846 & 0x1)
  t525 = extract<63:56>(v8021)
  t526 = extract<55:48>(v8021)
  t527 = extract<47:40>(v8021)
  t528 = extract<39:32>(v8021)
  t529 = extract<31:24>(v8021)
  t530 = extract<23:16>(v8021)
  t531 = extract<15:8>(v8021)
  t532 = extract<63:56>(v8013)
  t533 = extract<55:48>(v8013)
  t534 = extract<47:40>(v8013)
  t535 = extract<39:32>(v8013)
  t536 = extract<31:24>(v8013)
  t537 = extract<23:16>(v8013)
  t538 = extract<15:8>(v8013)
  t539 = extract<63:56>(v8140)
  t540 = extract<55:48>(v8140)
  t541 = extract<47:40>(v8140)
  t542 = extract<39:32>(v8140)
  t543 = extract<31:24>(v8140)
  t544 = extract<23:16>(v8140)
  t545 = extract<15:8>(v8140)
  t546 = extract<63:56>(v8159)
  t547 = extract<55:48>(v8159)
  t548 = extract<47:40>(v8159)
  t549 = extract<39:32>(v8159)
  t550 = extract<31:24>(v8159)
  t551 = extract<23:16>(v8159)
  t552 = extract<15:8>(v8159)
  t553 = extract<63:56>(v8377)
  t554 = extract<55:48>(v8377)
  t555 = extract<47:40>(v8377)
  t556 = extract<39:32>(v8377)
  t557 = extract<31:24>(v8377)
  t558 = extract<23:16>(v8377)
  t559 = extract<15:8>(v8377)
  t560 = extract<63:56>(v8369)
  t561 = extract<55:48>(v8369)
  t562 = extract<47:40>(v8369)
  t563 = extract<39:32>(v8369)
  t564 = extract<31:24>(v8369)
  t565 = extract<23:16>(v8369)
  t566 = extract<15:8>(v8369)
  t567 = concat(v8032, v8033, v8034, v8035, v8036, v8037, v8038, v8039, v8043, v8044, v8045, v8046, v8047, v8048, v8049, v8050)
  t568 = concat(v8386, v8387, v8388, v8389, v8390, v8391, v8392, v8393, v8397, v8398, v8399, v8400, v8401, v8402, v8403, v8404)
  t569 = extract<7:0>(v9071)
  t570 = (0x2 * extract<7:0>(v9071))
  t571 = (0x3 * extract<7:0>(v9071))
  t572 = (0x4 * extract<7:0>(v9071))
  t573 = (0x5 * extract<7:0>(v9071))
  t574 = (0x6 * extract<7:0>(v9071))
  t575 = (0x7 * extract<7:0>(v9071))
  t576 = (0x8 * extract<7:0>(v9071))
  t577 = (0x9 * extract<7:0>(v9071))
  t578 = (0xa * extract<7:0>(v9071))
  t579 = (0xb * extract<7:0>(v9071))
  t580 = (0xc * extract<7:0>(v9071))
  t581 = (0xd * extract<7:0>(v9071))
  t582 = (0xe * extract<7:0>(v9071))
  t583 = (0xf * extract<7:0>(v9071))
  t584 = (0x10 * extract<7:0>(v9071))
  t585 = (0x11 * extract<7:0>(v9071))
  t586 = (0x12 * extract<7:0>(v9071))
  t587 = (0x13 * extract<7:0>(v9071))
  t588 = (0x14 * extract<7:0>(v9071))
  t589 = (0x15 * extract<7:0>(v9071))
  t590 = (0x16 * extract<7:0>(v9071))
  t591 = (0x17 * extract<7:0>(v9071))
  t592 = (0x18 * extract<7:0>(v9071))
  t593 = (0x19 * extract<7:0>(v9071))
  t594 = (0x1a * extract<7:0>(v9071))
  t595 = (0x1b * extract<7:0>(v9071))
  t596 = (0x1c * extract<7:0>(v9071))
  t597 = (0x1d * extract<7:0>(v9071))
  t598 = (0x1e * extract<7:0>(v9071))
  t599 = (0x1f * extract<7:0>(v9071))
  t600 = (0x20 * extract<7:0>(v9071))
  t601 = (0x21 * extract<7:0>(v9071))
  t602 = (0x22 * extract<7:0>(v9071))
  t603 = (0x23 * extract<7:0>(v9071))
  t604 = (0x24 * extract<7:0>(v9071))
  t605 = (0x25 * extract<7:0>(v9071))
  t606 = (0x26 * extract<7:0>(v9071))
  t607 = (0x27 * extract<7:0>(v9071))
  t608 = (0x28 * extract<7:0>(v9071))
  t609 = (0x29 * extract<7:0>(v9071))
  t610 = (0x2a * extract<7:0>(v9071))
  t611 = (0x2b * extract<7:0>(v9071))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180a9bd57: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180f6e7d8: mov rbp, rsp
    rbp = v2791;

    // 0x180f6e7e2: mov rax, qword ptr [r12 + 0x78]
    rax = v2048;

    // 0x180f6e7ee: mov rbx, qword ptr [r12 + 0x170]
    rbx = v2411;

    // 0x180f6e7f6: lea rcx, [rax + 0x38]
    rcx = t1;

    // 0x180f6e7fa: shr rax, 0x2a
    rax = t2;

    // 0x180f6e808: and rcx, rdx
    rcx = t3;

    // 0x180f6e80f: adc eax, 0
    rax = t4;

    // 0x180f6e812: shl rax, 0x2a
    rax = t5;

    // 0x180f6e816: or rax, rcx
    rax = t6;

    // 0x180f6e819: mov r14, qword ptr [r12 + 0x1a8]
    r14 = v2752;

    // 0x180f6e849: mov r11, rdx
    r11 = v2926;

    // 0x180f6e87a: setb r9b
    r9 = t7;

    // 0x180f6e88c: mov rsi, rbx
    rsi = v2826;

    // 0x180f6e88f: xor rsi, rdx
    rsi = v2998;

    // 0x180f6e896: mov rcx, rsi
    rcx = v3009;

    // 0x180f6e89d: mov rdi, rsi
    rdi = v3009;

    // 0x180f6e8aa: mov r10, rdi
    r10 = v3038;

    // 0x180f6e8b7: mov r8, rbx
    r8 = v2826;

    // 0x180f6e8ba: xor r8, rdi
    r8 = v3047;

    // 0x180f6e8c1: mov rcx, r8
    rcx = v3058;

    // 0x180f6e8c8: mov rsi, r8
    rsi = v3058;

    // 0x180f6e8ea: mov rdi, rbx
    rdi = v2826;

    // 0x180f6e8ed: xor rdi, rdx
    rdi = v3109;

    // 0x180f6e8f4: mov rcx, rdi
    rcx = v3120;

    // 0x180f6e8fb: mov r8, rdi
    r8 = v3120;

    // 0x180f6e930: mov esi, r9d
    rsi = t8;

    // 0x180f6e933: or sil, r11b
    rsi = t9;

    // 0x180f6e93d: sub r11, rax
    r11 = t10;

    // 0x180f6e948: imul r11, rdx
    r11 = v3208;

    // 0x180f6e98a: mov r8, rbx
    r8 = v2826;

    // 0x180f6e98d: xor r8, rdi
    r8 = v3310;

    // 0x180f6e994: mov rcx, r8
    rcx = v3321;

    // 0x180f6e99b: mov r9, r8
    r9 = v3321;

    // 0x180f6e9ca: mov rcx, qword ptr [r12 + 8]
    rcx = v2059;

    // 0x180f6e9d9: mov rdi, rcx
    rdi = v3400;

    // 0x180f6e9dc: mov rdx, rcx
    rdx = v3400;

    // 0x180f6e9df: xor rdi, rsi
    rdi = t11;

    // 0x180f6e9e2: imul rdi, rsi
    rdi = t12;

    // 0x180f6e9e6: mov rcx, rdi
    rcx = v3415;

    // 0x180f6e9e9: shr rcx, 0x3c
    rcx = t13;

    // 0x180f6e9ed: mov r10, rdi
    r10 = v3415;

    // 0x180f6e9f0: shr r10, 0x20
    r10 = t14;

    // 0x180f6e9f4: shr r10, cl
    r10 = t15;

    // 0x180f6ea01: mov r9, rdx
    r9 = v3406;

    // 0x180f6ea04: xor r9, r8
    r9 = t16;

    // 0x180f6ea07: imul r9, r8
    r9 = t17;

    // 0x180f6ea0b: mov rcx, r9
    rcx = v3455;

    // 0x180f6ea0e: shr rcx, 0x3c
    rcx = t18;

    // 0x180f6ea12: mov r14, r9
    r14 = v3455;

    // 0x180f6ea15: shr r14, 0x20
    r14 = t19;

    // 0x180f6ea19: shr r14, cl
    r14 = t20;

    // 0x180f6ea1c: xor r10, rdi
    r10 = t21;

    // 0x180f6ea1f: imul r10, rsi
    r10 = t22;

    // 0x180f6ea23: xor r14, r9
    r14 = t23;

    // 0x180f6ea26: imul r14, r8
    r14 = t24;

    // 0x180f6ea2a: xor r14, r10
    r14 = t25;

    // 0x180f6ea3a: sete r15b
    r15 = t26;

    // 0x180f6ea53: mov rdi, rdx
    rdi = v3406;

    // 0x180f6ea56: xor rdi, rsi
    rdi = t27;

    // 0x180f6ea59: imul rdi, rsi
    rdi = t28;

    // 0x180f6ea5d: mov rcx, rdi
    rcx = v3551;

    // 0x180f6ea60: shr rcx, 0x3c
    rcx = t29;

    // 0x180f6ea64: mov r8, rdi
    r8 = v3551;

    // 0x180f6ea67: shr r8, 0x20
    r8 = t30;

    // 0x180f6ea6b: shr r8, cl
    r8 = t31;

    // 0x180f6ea6e: xor r8, rdi
    r8 = t32;

    // 0x180f6ea71: imul r8, rsi
    r8 = t33;

    // 0x180f6ea75: mov r9, r10
    r9 = v3491;

    // 0x180f6ea7f: xor r8, r10
    r8 = t34;

    // 0x180f6ea8f: sete r10b
    r10 = t35;

    // 0x180f6eaa1: mov rdi, rdx
    rdi = v3406;

    // 0x180f6eaa4: xor rdi, rsi
    rdi = t36;

    // 0x180f6eaa7: imul rdi, rsi
    rdi = t37;

    // 0x180f6eaab: mov rcx, rdi
    rcx = v3638;

    // 0x180f6eaae: shr rcx, 0x3c
    rcx = t38;

    // 0x180f6eab2: mov r8, rdi
    r8 = v3638;

    // 0x180f6eab5: shr r8, 0x20
    r8 = t39;

    // 0x180f6eab9: shr r8, cl
    r8 = t40;

    // 0x180f6eabc: xor r8, rdi
    r8 = t41;

    // 0x180f6eabf: imul r8, rsi
    r8 = t42;

    // 0x180f6eac3: xor r8, r9
    r8 = t43;

    // 0x180f6ead3: sete dl
    rdx = t44;

    // 0x180f6eae3: mov r8, rbx
    r8 = v2826;

    // 0x180f6eae6: xor r8, rdi
    r8 = v3701;

    // 0x180f6eaed: mov rcx, r8
    rcx = v3712;

    // 0x180f6eaf4: mov rsi, r8
    rsi = v3712;

    // 0x180f6eb08: mov r14, rbx
    r14 = v2826;

    // 0x180f6eb0b: xor r14, r9
    r14 = v3741;

    // 0x180f6eb12: mov rcx, r14
    rcx = v3752;

    // 0x180f6eb19: mov r13, r12
    r13 = v2673;

    // 0x180f6eb1c: mov r12, r14
    r12 = v3752;

    // 0x180f6eb5d: mov r8, rbx
    r8 = v2826;

    // 0x180f6eb60: xor r8, rdi
    r8 = v3828;

    // 0x180f6eb67: mov rcx, r8
    rcx = v3850;

    // 0x180f6eb6e: mov r9, r8
    r9 = v3850;

    // 0x180f6eba1: mov r8, rbx
    r8 = v2826;

    // 0x180f6eba4: xor r8, rdi
    r8 = v3913;

    // 0x180f6ebab: mov rcx, r8
    rcx = v3924;

    // 0x180f6ebb2: mov r9, r8
    r9 = v3924;

    // 0x180f6ebdf: and r10b, r15b
    r10 = t45;

    // 0x180f6ebe2: mov rdi, qword ptr [rbp - 0x20]
    rdi = v2926;

    // 0x180f6ebe9: mov r9, qword ptr [rbp - 0x18]
    r9 = v3235;

    // 0x180f6ebf4: and dl, r8b
    rdx = t46;

    // 0x180f6ebf7: and dl, r10b
    rdx = t46;

    // 0x180f6ec08: mov rsi, qword ptr [rbp - 0x40]
    rsi = v2896;

    // 0x180f6ec0c: or rsi, rcx
    rsi = v4045;

    // 0x180f6ec1c: or rdx, rsi
    rdx = v4092;

    // 0x180f6ec30: imul rcx, rdx
    rcx = v4112;

    // 0x180f6ec4b: imul rcx, rdx
    rcx = v4128;

    // 0x180f6ec63: imul rsi, qword ptr [r13 + 0x138]
    rsi = v2053;

    // 0x180f6ec72: imul rdx, qword ptr [r13 + 0x178]
    rdx = v2057;

    // 0x180f6ec81: mov rcx, qword ptr [r13]
    rcx = v2710;

    // 0x180f6ec8c: mov rcx, qword ptr [r13 + 0x50]
    rcx = v2234;

    // 0x180f6ec97: mov rcx, qword ptr [r13 + 0x80]
    rcx = v2049;

    // 0x180f6eca5: mov rcx, qword ptr [r13 + 0xa0]
    rcx = v2055;

    // 0x180f6ecb3: mov rcx, qword ptr [r13 + 0xb8]
    rcx = v2054;

    // 0x180f6ecc1: mov rdi, qword ptr [r13 + 0xc0]
    rdi = v2398;

    // 0x180f6eccf: mov rcx, qword ptr [r13 + 0xc8]
    rcx = v2051;

    // 0x180f6ecda: mov rcx, qword ptr [r13 + 0xf0]
    rcx = v2247;

    // 0x180f6ecf6: mov rcx, qword ptr [r13 + 0x120]
    rcx = v2058;

    // 0x180f6ed2e: mov rdx, qword ptr [r13 + 0x38]
    rdx = v2050;

    // 0x180f6ed59: add rdx, qword ptr [rbp - 0x38]
    rdx = t47;

    // 0x180f6ed89: mov rdi, rcx
    rdi = v4424;

    // 0x180f6edab: mov r12, rdi
    r12 = v4441;

    // 0x180f6edd0: mov rax, rsi
    rax = v4384;

    // 0x180f6edd3: xor rax, r14
    rax = v4517;

    // 0x180f6edda: mov rcx, rax
    rcx = v4528;

    // 0x180f6ede1: mov rdi, rax
    rdi = v4528;

    // 0x180f6edf5: mov r9, rsi
    r9 = v4384;

    // 0x180f6edf8: xor r9, r13
    r9 = v4557;

    // 0x180f6edff: mov rcx, r9
    rcx = v4568;

    // 0x180f6ee06: mov r8, r9
    r8 = v4568;

    // 0x180f6ee4e: mov r8, rsi
    r8 = v4384;

    // 0x180f6ee55: xor r8, rax
    r8 = v4667;

    // 0x180f6ee5c: mov rcx, r8
    rcx = v4689;

    // 0x180f6ee63: mov r9, r8
    r9 = v4689;

    // 0x180f6eea5: mov r9, rsi
    r9 = v4384;

    // 0x180f6eea8: xor r9, rax
    r9 = v4786;

    // 0x180f6eeaf: mov rcx, r9
    rcx = v4797;

    // 0x180f6eeb6: mov r14, r9
    r14 = v4797;

    // 0x180f6ef0f: mov r14, rcx
    r14 = v4918;

    // 0x180f6ef12: sub r14, rdx
    r14 = v4926;

    // 0x180f6ef15: add rdx, r11
    rdx = v4499;

    // 0x180f6ef18: mov rdi, qword ptr [rbp - 0x70]
    rdi = v3216;

    // 0x180f6ef1c: imul r14, rdi
    r14 = v4928;

    // 0x180f6ef2a: mov rsi, qword ptr [rbp - 0x28]
    rsi = v2877;

    // 0x180f6ef47: mov r9, r8
    r9 = v4981;

    // 0x180f6ef55: mov r10, rax
    r10 = v5002;

    // 0x180f6ef65: mov r13, qword ptr [rbp - 0xd8]
    r13 = v4424;

    // 0x180f6efa9: sub rcx, rax
    rcx = v4918;

    // 0x180f6efac: imul rcx, rdi
    rcx = v5108;

    // 0x180f6efb0: add rax, r11
    rax = v4499;

    // 0x180f6efb3: mov r8, rsi
    r8 = v4952;

    // 0x180f6efd5: mov rdi, rsi
    rdi = v4952;

    // 0x180f6efd8: mov rcx, r11
    rcx = v4499;

    // 0x180f6efdb: mov r9, qword ptr [rbp - 0xa0]
    r9 = v4250;

    // 0x180f6efe5: mov rdx, rcx
    rdx = v5169;

    // 0x180f6eff8: mov r15, r9
    r15 = v5167;

    // 0x180f6f015: mov r10, qword ptr [rbp - 0x18]
    r10 = v3235;

    // 0x180f6f01d: add rdx, r8
    rdx = v5219;

    // 0x180f6f020: mov rax, qword ptr [rbp - 0x20]
    rax = v2926;

    // 0x180f6f024: imul rdx, rax
    rdx = v5233;

    // 0x180f6f042: mov r8, rsi
    r8 = v5199;

    // 0x180f6f05e: mov rsi, qword ptr [rbp - 0x38]
    rsi = v3275;

    // 0x180f6f06c: add rdx, rsi
    rdx = v5322;

    // 0x180f6f06f: imul rdx, rax
    rdx = v5330;

    // 0x180f6f077: mov rax, r11
    rax = v4499;

    // 0x180f6f07a: mov rsi, r11
    rsi = v4499;

    // 0x180f6f084: mov r12, r13
    r12 = v5025;

    // 0x180f6f098: mov rdx, qword ptr [rbp - 0x30]
    rdx = v4441;

    // 0x180f6f0b3: mov rax, qword ptr [rbp - 0x28]
    rax = v2877;

    // 0x180f6f0ba: mov r8, rcx
    r8 = v5169;

    // 0x180f6f0d4: add rdx, r9
    rdx = v5454;

    // 0x180f6f0e2: add r11, rsi
    r11 = v5357;

    // 0x180f6f0e5: mov r13, qword ptr [rbp - 0xe0]
    r13 = v2958;

    // 0x180f6f0ec: imul r11, r13
    r11 = v5485;

    // 0x180f6f10d: mov r10, rax
    r10 = v5421;

    // 0x180f6f110: mov rax, qword ptr [rbp - 0x98]
    rax = v4198;

    // 0x180f6f13a: mov rax, qword ptr [rbp - 0x20]
    rax = v2926;

    // 0x180f6f13e: imul r9, rax
    r9 = v5548;

    // 0x180f6f14f: imul r8, rax
    r8 = v5509;

    // 0x180f6f16d: mov rdx, qword ptr [rbp - 0x30]
    rdx = v4441;

    // 0x180f6f189: add r11, rsi
    r11 = v5357;

    // 0x180f6f1ac: mov rbx, qword ptr [rbp - 0x18]
    rbx = v3235;

    // 0x180f6f1b4: add rdx, rsi
    rdx = v5706;

    // 0x180f6f1b7: imul r11, r13
    r11 = v5671;

    // 0x180f6f1bb: mov r8, r13
    r8 = v5493;

    // 0x180f6f1d8: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v4224;

    // 0x180f6f1df: mov rdx, rsi
    rdx = v5754;

    // 0x180f6f1e2: imul rdx, r9
    rdx = t48;

    // 0x180f6f1e6: add rdx, rdi
    rdx = v5758;

    // 0x180f6f1f3: mov r13, rax
    r13 = v5574;

    // 0x180f6f1f6: imul rcx, rax
    rcx = v5744;

    // 0x180f6f204: imul rax, rsi
    rax = t49;

    // 0x180f6f20f: imul rdx, r13
    rdx = v5762;

    // 0x180f6f213: add rdx, rax
    rdx = t50;

    // 0x180f6f21a: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v4289;

    // 0x180f6f221: mov rax, rdx
    rax = v5826;

    // 0x180f6f227: mov r11, r14
    r11 = v5649;

    // 0x180f6f22a: mov rcx, r14
    rcx = v5649;

    // 0x180f6f234: add rcx, rax
    rcx = v5830;

    // 0x180f6f237: imul rcx, r13
    rcx = v5854;

    // 0x180f6f23b: mov rax, qword ptr [rcx + rdi]
    rax = t51;

    // 0x180f6f246: sub r11, rax
    r11 = t52;

    // 0x180f6f24d: sub rax, rdi
    rax = t53;

    // 0x180f6f25a: mov rsi, qword ptr [rbp - 0x108]
    rsi = v2826;

    // 0x180f6f261: xor rsi, rdx
    rsi = v5899;

    // 0x180f6f268: mov rcx, rsi
    rcx = v5910;

    // 0x180f6f26f: mov rdi, rsi
    rdi = v5910;

    // 0x180f6f279: add r11, rax
    r11 = v5891;

    // 0x180f6f27c: mov r14, r11
    r14 = v5939;

    // 0x180f6f29e: mov rsi, qword ptr [rbp - 0x60]
    rsi = v4384;

    // 0x180f6f2a2: xor rsi, rax
    rsi = v5978;

    // 0x180f6f2a9: mov rcx, rsi
    rcx = v5989;

    // 0x180f6f2b0: mov rdx, rsi
    rdx = v5989;

    // 0x180f6f2db: mov r11, r10
    r11 = v5526;

    // 0x180f6f2f2: sub rbx, rax
    rbx = v6083;

    // 0x180f6f2f5: imul rbx, rcx
    rbx = v6085;

    // 0x180f6f2f9: add rbx, rax
    rbx = v6093;

    // 0x180f6f2fc: mov rax, rdx
    rax = v6029;

    // 0x180f6f319: mov r12, qword ptr [rbp - 0x68]
    r12 = v4263;

    // 0x180f6f31d: mov rsi, r12
    rsi = v6127;

    // 0x180f6f320: xor rsi, rdx
    rsi = t54;

    // 0x180f6f323: imul rsi, rdx
    rsi = t55;

    // 0x180f6f327: mov rcx, rsi
    rcx = v6138;

    // 0x180f6f32a: shr rcx, 0x3c
    rcx = t56;

    // 0x180f6f32e: mov rax, rsi
    rax = v6138;

    // 0x180f6f331: shr rax, 0x20
    rax = t57;

    // 0x180f6f335: shr rax, cl
    rax = t58;

    // 0x180f6f338: xor rax, rsi
    rax = t59;

    // 0x180f6f345: mov rdi, r12
    rdi = v6127;

    // 0x180f6f348: xor rdi, rsi
    rdi = t60;

    // 0x180f6f34b: imul rdi, rsi
    rdi = t61;

    // 0x180f6f34f: mov rcx, rdi
    rcx = v6185;

    // 0x180f6f352: shr rcx, 0x3c
    rcx = t62;

    // 0x180f6f356: mov r9, rdi
    r9 = v6185;

    // 0x180f6f359: shr r9, 0x20
    r9 = t63;

    // 0x180f6f35d: shr r9, cl
    r9 = t64;

    // 0x180f6f360: imul rax, rdx
    rax = t65;

    // 0x180f6f364: xor r9, rdi
    r9 = t66;

    // 0x180f6f367: imul r9, rsi
    r9 = t67;

    // 0x180f6f36b: imul r14, r13
    r14 = v5947;

    // 0x180f6f37c: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v4905;

    // 0x180f6f386: mov r13, r8
    r13 = v5732;

    // 0x180f6f394: xor r9, rax
    r9 = t68;

    // 0x180f6f3a1: xor rcx, r9
    rcx = t69;

    // 0x180f6f3ab: sete r15b
    r15 = t70;

    // 0x180f6f3bd: mov rsi, r12
    rsi = v6127;

    // 0x180f6f3c0: xor rsi, rdx
    rsi = t71;

    // 0x180f6f3c3: imul rsi, rdx
    rsi = t72;

    // 0x180f6f3c7: mov rcx, rsi
    rcx = v6327;

    // 0x180f6f3ca: shr rcx, 0x3c
    rcx = t73;

    // 0x180f6f3ce: mov rdi, rsi
    rdi = v6327;

    // 0x180f6f3d1: shr rdi, 0x20
    rdi = t74;

    // 0x180f6f3d5: shr rdi, cl
    rdi = t75;

    // 0x180f6f3d8: xor rdi, rsi
    rdi = t76;

    // 0x180f6f3db: imul rdi, rdx
    rdi = t77;

    // 0x180f6f3df: xor rdi, rax
    rdi = t78;

    // 0x180f6f3ec: xor r14, rdi
    r14 = t79;

    // 0x180f6f3ef: sete r8b
    r8 = t80;

    // 0x180f6f401: mov rdi, r12
    rdi = v6127;

    // 0x180f6f404: xor rdi, rsi
    rdi = t81;

    // 0x180f6f407: imul rdi, rsi
    rdi = t82;

    // 0x180f6f40b: mov rcx, rdi
    rcx = v6400;

    // 0x180f6f40e: shr rcx, 0x3c
    rcx = t83;

    // 0x180f6f412: mov r9, rdi
    r9 = v6400;

    // 0x180f6f415: shr r9, 0x20
    r9 = t84;

    // 0x180f6f419: shr r9, cl
    r9 = t85;

    // 0x180f6f41c: xor r9, rdi
    r9 = t86;

    // 0x180f6f41f: imul r9, rsi
    r9 = t87;

    // 0x180f6f423: xor r9, rax
    r9 = t88;

    // 0x180f6f430: xor rsi, r9
    rsi = t89;

    // 0x180f6f433: sete dl
    rdx = t90;

    // 0x180f6f443: mov r9, r12
    r9 = v6127;

    // 0x180f6f446: xor r9, rdi
    r9 = t91;

    // 0x180f6f449: imul r9, rdi
    r9 = t92;

    // 0x180f6f44d: mov rcx, r9
    rcx = v6473;

    // 0x180f6f450: mov r11, r9
    r11 = v6473;

    // 0x180f6f453: shr rcx, 0x3c
    rcx = t93;

    // 0x180f6f457: shr r9, 0x20
    r9 = t94;

    // 0x180f6f45b: shr r9, cl
    r9 = t95;

    // 0x180f6f45e: xor r9, r11
    r9 = t96;

    // 0x180f6f461: imul r9, rdi
    r9 = t97;

    // 0x180f6f465: xor r9, rax
    r9 = t98;

    // 0x180f6f468: add r10, rbx
    r10 = v6097;

    // 0x180f6f46b: sub r9, r10
    r9 = t99;

    // 0x180f6f478: add rax, r9
    rax = t100;

    // 0x180f6f47b: and r8b, r15b
    r8 = t101;

    // 0x180f6f47e: and r8b, dl
    r8 = t102;

    // 0x180f6f481: movzx ecx, r8b
    rcx = t103;

    // 0x180f6f485: and ecx, r13d
    rcx = t104;

    // 0x180f6f48c: imul rax, rcx
    rax = t105;

    // 0x180f6f490: add rax, r10
    rax = t106;

    // 0x180f6f493: mov rcx, qword ptr [rbp - 0x20]
    rcx = v2926;

    // 0x180f6f4ab: sub r9, rax
    r9 = t107;

    // 0x180f6f4ae: imul r9, rcx
    r9 = v6619;

    // 0x180f6f4bc: sub r10, rax
    r10 = t108;

    // 0x180f6f4bf: sub r10, r9
    r10 = t109;

    // 0x180f6f4cc: mov r13, qword ptr [rbp - 0x148]
    r13 = v3406;

    // 0x180f6f4d3: mov rbx, r13
    rbx = v6651;

    // 0x180f6f4d6: xor rbx, rdi
    rbx = t110;

    // 0x180f6f4d9: imul rbx, rdi
    rbx = t111;

    // 0x180f6f4dd: mov rcx, rbx
    rcx = v6662;

    // 0x180f6f4e0: shr rcx, 0x3c
    rcx = t112;

    // 0x180f6f4e4: mov r12, rbx
    r12 = v6662;

    // 0x180f6f4e7: shr r12, 0x20
    r12 = t113;

    // 0x180f6f4eb: shr r12, cl
    r12 = t114;

    // 0x180f6f4ee: xor r12, rbx
    r12 = t115;

    // 0x180f6f4f1: imul r12, rdi
    r12 = t116;

    // 0x180f6f4f5: xor r12, qword ptr [rbp - 0x88]
    r12 = t117;

    // 0x180f6f50c: mov rcx, r12
    rcx = v6702;

    // 0x180f6f50f: sub rcx, rax
    rcx = t118;

    // 0x180f6f512: sub rcx, r9
    rcx = t119;

    // 0x180f6f515: sub rcx, r10
    rcx = v6736;

    // 0x180f6f522: add rdi, rcx
    rdi = t120;

    // 0x180f6f525: add rax, qword ptr [rbp - 0x118]
    rax = t121;

    // 0x180f6f52c: add rax, r9
    rax = t122;

    // 0x180f6f52f: add rax, r10
    rax = v6770;

    // 0x180f6f537: add rax, rdi
    rax = v6778;

    // 0x180f6f53a: or r14, qword ptr [rbp - 0x128]
    r14 = t123;

    // 0x180f6f541: mov rcx, qword ptr [rbp - 0x100]
    rcx = v4650;

    // 0x180f6f55f: mov r9, r13
    r9 = v6651;

    // 0x180f6f562: mov rbx, r13
    rbx = v6651;

    // 0x180f6f565: mov r13, qword ptr [rbp - 0xe8]
    r13 = v4211;

    // 0x180f6f56c: sub rbx, r13
    rbx = t124;

    // 0x180f6f57d: or r14, rsi
    r14 = t125;

    // 0x180f6f587: mov rcx, qword ptr [rbp - 0x18]
    rcx = v6229;

    // 0x180f6f59d: lea rax, [rdx + rax + 0x768c]
    rax = t126;

    // 0x180f6f5a5: mov r12, qword ptr [rbp - 0x140]
    r12 = v3765;

    // 0x180f6f5b0: setne al
    rax = t127;

    // 0x180f6f5b3: or al, r10b
    rax = t127;

    // 0x180f6f5b6: and al, dil
    rax = t128;

    // 0x180f6f5c3: imul rdx, r9
    rdx = t129;

    // 0x180f6f5cf: movzx r14d, al
    r14 = t130;

    // 0x180f6f5d3: and r14d, ecx
    r14 = t131;

    // 0x180f6f5d6: mov rdi, r11
    rdi = v6720;

    // 0x180f6f5d9: mov rcx, qword ptr [rbp - 0x20]
    rcx = v6604;

    // 0x180f6f5dd: or rdi, rcx
    rdi = v6954;

    // 0x180f6f5e0: or rdi, r14
    rdi = t132;

    // 0x180f6f5e3: or r14, rcx
    r14 = t133;

    // 0x180f6f5e6: mov rsi, r14
    rsi = v6970;

    // 0x180f6f5e9: imul rsi, rbx
    rsi = t134;

    // 0x180f6f5ed: sub rdx, r13
    rdx = t135;

    // 0x180f6f5f0: sub rdx, rsi
    rdx = t136;

    // 0x180f6f5fd: add r8, rdx
    r8 = t137;

    // 0x180f6f600: sub rbx, rsi
    rbx = t138;

    // 0x180f6f603: lea rdx, [rsi + r13]
    rdx = t139;

    // 0x180f6f607: mov r10, r11
    r10 = v6720;

    // 0x180f6f60e: add rdx, r8
    rdx = v7017;

    // 0x180f6f611: sub rbx, r8
    rbx = v7009;

    // 0x180f6f614: mov r9, qword ptr [rbp - 0x48]
    r9 = v4045;

    // 0x180f6f61c: add rbx, rdx
    rbx = v7025;

    // 0x180f6f61f: mov r11, r12
    r11 = v6892;

    // 0x180f6f627: or r15, r10
    r15 = v7019;

    // 0x180f6f62a: or r15, qword ptr [rbp - 0x40]
    r15 = v4065;

    // 0x180f6f632: mov rdx, qword ptr [rbp - 0x150]
    rdx = v4386;

    // 0x180f6f639: sub rdx, qword ptr [rbp - 0xa0]
    rdx = t140;

    // 0x180f6f644: add rdx, qword ptr [rbp - 0x70]
    rdx = v5289;

    // 0x180f6f657: mov rax, qword ptr [rbp - 0x28]
    rax = v2877;

    // 0x180f6f65e: mov r13, qword ptr [rbp - 0x120]
    r13 = v2813;

    // 0x180f6f665: mov rsi, r13
    rsi = v7137;

    // 0x180f6f668: sub rsi, rdx
    rsi = t141;

    // 0x180f6f66b: mov r15, qword ptr [rbp - 0x18]
    r15 = v6927;

    // 0x180f6f66f: or r15, qword ptr [rbp - 0x30]
    r15 = t142;

    // 0x180f6f681: lea rbx, [rsi + r8]
    rbx = t143;

    // 0x180f6f685: imul rbx, r15
    rbx = t144;

    // 0x180f6f689: sub r8, rbx
    r8 = t145;

    // 0x180f6f68c: mov r12, r8
    r12 = v7177;

    // 0x180f6f68f: add r8, rsi
    r8 = t146;

    // 0x180f6f69c: imul rsi, r13
    rsi = t147;

    // 0x180f6f6a0: sub r12, rdx
    r12 = t148;

    // 0x180f6f6a3: mov r15, qword ptr [rbp - 0x130]
    r15 = v5866;

    // 0x180f6f6aa: add r15, r12
    r15 = t149;

    // 0x180f6f6ad: add rsi, r12
    rsi = t150;

    // 0x180f6f6b0: add rbx, rdx
    rbx = t151;

    // 0x180f6f6b3: imul r15, rcx
    r15 = v7211;

    // 0x180f6f6b7: sub r8, r15
    r8 = t152;

    // 0x180f6f6ba: sub rsi, r15
    rsi = t153;

    // 0x180f6f6bd: add rbx, r15
    rbx = t154;

    // 0x180f6f6c4: sub rsi, r8
    rsi = v7247;

    // 0x180f6f6c7: add rbx, r8
    rbx = v7255;

    // 0x180f6f6d4: add rdx, rbx
    rdx = t155;

    // 0x180f6f6d7: mov r13, r9
    r13 = v7041;

    // 0x180f6f6de: add rdx, rsi
    rdx = v7285;

    // 0x180f6f6f2: mov r8, qword ptr [rbp - 0x98]
    r8 = v4198;

    // 0x180f6f6f9: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v4211;

    // 0x180f6f700: sub rsi, r8
    rsi = t156;

    // 0x180f6f703: sub rsi, rdx
    rsi = t157;

    // 0x180f6f706: mov r9, rsi
    r9 = v7339;

    // 0x180f6f713: add rsi, r9
    rsi = t158;

    // 0x180f6f72b: add rcx, rsi
    rcx = v7373;

    // 0x180f6f742: imul rdx, qword ptr [rbp - 0xc8]
    rdx = t159;

    // 0x180f6f74a: mov rcx, rdi
    rcx = v6963;

    // 0x180f6f74d: or rcx, r13
    rcx = v7413;

    // 0x180f6f750: imul rdx, rcx
    rdx = t160;

    // 0x180f6f754: add rdx, qword ptr [rbp - 0x138]
    rdx = t161;

    // 0x180f6f76f: mov r8, qword ptr [rbp - 0x160]
    r8 = v4237;

    // 0x180f6f776: sub r8, rdx
    r8 = t162;

    // 0x180f6f783: add rsi, r8
    rsi = t163;

    // 0x180f6f786: imul rsi, rcx
    rsi = t164;

    // 0x180f6f797: add rcx, rsi
    rcx = t165;

    // 0x180f6f7a1: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v4250;

    // 0x180f6f7a8: imul rdi, rsi
    rdi = t166;

    // 0x180f6f7b6: imul rcx, rdi
    rcx = t167;

    // 0x180f6f7ba: add rcx, qword ptr [rbp - 0xd8]
    rcx = t168;

    // 0x180f6f7d9: imul rdi, rsi
    rdi = t169;

    // 0x180f6f7dd: add rdi, rdx
    rdi = t170;

    // 0x180f6f7e4: add rdi, rcx
    rdi = v7519;

    // 0x180f6f7ee: mov rcx, r10
    rcx = v7019;

    // 0x180f6f7f1: mov rdi, qword ptr [rbp - 0x168]
    rdi = v4276;

    // 0x180f6f80a: add rdx, rdi
    rdx = v7572;

    // 0x180f6f817: imul rsi, rdi
    rsi = t171;

    // 0x180f6f829: add rdi, rsi
    rdi = v7594;

    // 0x180f6f830: add rdi, rdx
    rdi = v7584;

    // 0x180f6f844: imul rcx, qword ptr [rbp - 0x180]
    rcx = v7635;

    // 0x180f6f859: imul rdx, qword ptr [rbp - 0xd0]
    rdx = v4289;

    // 0x180f6f872: mov rdx, qword ptr [rbp - 0x178]
    rdx = v4302;

    // 0x180f6f879: imul rcx, rdx
    rcx = t172;

    // 0x180f6f87d: mov rsi, qword ptr [rbp - 0x120]
    rsi = v2813;

    // 0x180f6f884: sub rdx, rsi
    rdx = t173;

    // 0x180f6f887: sub rcx, rsi
    rcx = t174;

    // 0x180f6f88a: imul r14, rdx
    r14 = t175;

    // 0x180f6f88e: add rsi, r14
    rsi = t176;

    // 0x180f6f891: sub rcx, r14
    rcx = t177;

    // 0x180f6f894: sub rdx, r14
    rdx = t178;

    // 0x180f6f89b: add rsi, rcx
    rsi = v7696;

    // 0x180f6f89e: sub rdx, rcx
    rdx = v7712;

    // 0x180f6f8a5: add rdx, rsi
    rdx = v7724;

    // 0x180f6f8af: mov rax, qword ptr [rbp - 0x1a8]
    rax = v4155;

    // 0x180f6f8c7: mov r12, qword ptr [rbp - 0x188]
    r12 = v4328;

    // 0x180f6f8db: or rsi, rax
    rsi = v7787;

    // 0x180f6f8e1: mov r13, r12
    r13 = v7807;

    // 0x180f6f8e4: mov r9, qword ptr [rbp - 0x1a0]
    r9 = v4315;

    // 0x180f6f8eb: mov rdi, r9
    rdi = v7817;

    // 0x180f6f8f1: mov al, byte ptr [rbp - 0x58]
    rax = t179;

    // 0x180f6f8f4: and al, byte ptr [rbp - 3]
    rax = t180;

    // 0x180f6f8f7: and al, byte ptr [rbp - 0x60]
    rax = t181;

    // 0x180f6f8fa: movzx r12d, al
    r12 = t182;

    // 0x180f6f8fe: mov rax, qword ptr [rbp - 0xe0]
    rax = v2958;

    // 0x180f6f905: and r12d, eax
    r12 = t183;

    // 0x180f6f908: mov r8, qword ptr [rbp - 0x158]
    r8 = v4890;

    // 0x180f6f924: mov cl, byte ptr [rbp - 5]
    rcx = t184;

    // 0x180f6f927: and cl, byte ptr [rbp - 6]
    rcx = t185;

    // 0x180f6f92a: mov al, byte ptr [rbp - 7]
    rax = t186;

    // 0x180f6f92d: mov r14, r10
    r14 = v7019;

    // 0x180f6f93f: mov r10, qword ptr [rbp - 0x20]
    r10 = v6604;

    // 0x180f6f951: mov rcx, r15
    rcx = v7955;

    // 0x180f6f958: or rcx, qword ptr [rbp - 0x50]
    rcx = v7959;

    // 0x180f6f95c: or rcx, r12
    rcx = t187;

    // 0x180f6f95f: or rcx, rbx
    rcx = v7973;

    // 0x180f6f962: or rcx, r8
    rcx = v7980;

    // 0x180f6f965: mov rax, rcx
    rax = v7987;

    // 0x180f6f968: mul r13
    rax = t188;
    rdx = t189;

    // 0x180f6f96b: imul rdi, rcx
    rdi = t190;

    // 0x180f6f96f: add rdx, rdi
    rdx = t191;

    // 0x180f6f972: add rax, rsi
    rax = t192;

    // 0x180f6f975: adc rdx, r9
    rdx = t193;

    // 0x180f6f978: mov r13, r11
    r13 = v7055;

    // 0x180f6f993: mov rcx, qword ptr [rbp - 0x108]
    rcx = v2826;

    // 0x180f6f99a: add rcx, rax
    rcx = v8053;

    // 0x180f6f99d: mov rsi, qword ptr [rbp - 0x18]
    rsi = v7151;

    // 0x180f6f9a1: imul rsi, rcx
    rsi = t194;

    // 0x180f6f9a5: mov rdx, qword ptr [rbp - 0x78]
    rdx = v6875;

    // 0x180f6f9a9: sub rdx, rsi
    rdx = t195;

    // 0x180f6f9ac: add rdx, rax
    rdx = t196;

    // 0x180f6f9af: imul rdx, r10
    rdx = v8081;

    // 0x180f6f9b3: mov rax, qword ptr [rbp - 0x48]
    rax = v4045;

    // 0x180f6f9b7: or rax, r14
    rax = v7904;

    // 0x180f6f9ba: sub rcx, rsi
    rcx = t197;

    // 0x180f6f9bd: sub rcx, rdx
    rcx = t198;

    // 0x180f6f9c4: add rdx, rsi
    rdx = t199;

    // 0x180f6f9d1: add rax, rdx
    rax = t200;

    // 0x180f6f9d4: add rax, rcx
    rax = v8132;

    // 0x180f6f9de: mov rax, qword ptr [rbp - 0x1c0]
    rax = v4170;

    // 0x180f6fa0a: mov rcx, rsi
    rcx = v8174;

    // 0x180f6fa0d: mov r9, qword ptr [rbp - 0x1b0]
    r9 = v4356;

    // 0x180f6fa14: add rcx, r9
    rcx = v8192;

    // 0x180f6fa17: mov r14, r10
    r14 = v8184;

    // 0x180f6fa1a: mov r11, qword ptr [rbp - 0x1b8]
    r11 = v4341;

    // 0x180f6fa24: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v4771;

    // 0x180f6fa3a: or rax, r12
    rax = t201;

    // 0x180f6fa3d: or rax, qword ptr [rbp - 0x100]
    rax = t202;

    // 0x180f6fa44: or rax, rdx
    rax = t203;

    // 0x180f6fa4b: mul rcx
    rax = t204;
    rdx = t205;

    // 0x180f6fa4e: mov rdi, rax
    rdi = v8259;

    // 0x180f6fa51: mov rcx, rdx
    rcx = v8260;

    // 0x180f6fa54: add rcx, r14
    rcx = v8266;

    // 0x180f6fa6f: mov rax, r9
    rax = v8194;

    // 0x180f6fa75: add rdx, r8
    rdx = v8278;

    // 0x180f6fa7c: add r11, rdx
    r11 = v8291;

    // 0x180f6fa7f: add rax, rsi
    rax = v8174;

    // 0x180f6fa85: sub rax, rdi
    rax = t206;

    // 0x180f6fa88: sbb r11, rcx
    r11 = t207;

    // 0x180f6fa93: mov rdx, qword ptr [rbp - 0x190]
    rdx = v4981;

    // 0x180f6fa9a: add rdx, rdi
    rdx = t208;

    // 0x180f6fa9d: adc rcx, qword ptr [rbp - 0x198]
    rcx = t209;

    // 0x180f6faa4: add rdx, rax
    rdx = v8353;

    // 0x180f6faa7: adc rcx, r11
    rcx = t210;

    // 0x180f6fabb: mov rdx, qword ptr [rbp - 0x110]
    rdx = v4369;

    // 0x180f6fac2: sub rdx, rax
    rdx = v8409;

    // 0x180f6fac5: mov rdi, qword ptr [rbp - 0x50]
    rdi = v3382;

    // 0x180f6facd: mov r8, qword ptr [rbp - 0x118]
    r8 = v4185;

    // 0x180f6fad4: mov rcx, r8
    rcx = v8425;

    // 0x180f6fad7: sub rcx, rax
    rcx = v8427;

    // 0x180f6fada: add rax, rdx
    rax = v8421;

    // 0x180f6fadd: sub rcx, rdx
    rcx = v8429;

    // 0x180f6faed: mov r9, qword ptr [rbp - 0x38]
    r9 = v6065;

    // 0x180f6faf1: imul rdx, r9
    rdx = v8455;

    // 0x180f6faf5: mov rsi, qword ptr [rbp - 0x80]
    rsi = v6029;

    // 0x180f6faff: mov r10, rsi
    r10 = v8479;

    // 0x180f6fb0f: add rcx, qword ptr [rbp - 0x88]
    rcx = t211;

    // 0x180f6fb16: add rax, rdx
    rax = v8465;

    // 0x180f6fb19: sub rcx, rdx
    rcx = t212;

    // 0x180f6fb1c: mov r10, qword ptr [rbp - 0xa8]
    r10 = v6259;

    // 0x180f6fb27: add rax, rsi
    rax = v8507;

    // 0x180f6fb2a: sub rcx, rsi
    rcx = v8515;

    // 0x180f6fb3a: mov r14, qword ptr [rbp - 0x68]
    r14 = v7904;

    // 0x180f6fb42: add rax, rdx
    rax = v8529;

    // 0x180f6fb45: sub rcx, rdx
    rcx = v8537;

    // 0x180f6fb52: add rdx, rcx
    rdx = t213;

    // 0x180f6fb55: mov r12, qword ptr [rbp - 0x48]
    r12 = v4045;

    // 0x180f6fb5d: add rdx, rax
    rdx = v8561;

    // 0x180f6fb71: mov rcx, qword ptr [rbp - 0x1c8]
    rcx = v4405;

    // 0x180f6fb78: sub rax, rcx
    rax = v8612;

    // 0x180f6fb7f: add rax, rcx
    rax = v8614;

    // 0x180f6fb89: mov rsi, r8
    rsi = v8425;

    // 0x180f6fb8c: mov rax, r8
    rax = v8425;

    // 0x180f6fb8f: mov r8, qword ptr [rbp - 0x28]
    r8 = v7787;

    // 0x180f6fbae: add r8, rcx
    r8 = v8651;

    // 0x180f6fbb1: sub rax, rcx
    rax = v8653;

    // 0x180f6fbc5: add rcx, r8
    rcx = v8683;

    // 0x180f6fbcf: mov rcx, rsi
    rcx = v8647;

    // 0x180f6fbd2: mov r15, qword ptr [rbp - 0x98]
    r15 = v4198;

    // 0x180f6fc21: add rax, rcx
    rax = v8788;

    // 0x180f6fc24: imul rax, r9
    rax = v8790;

    // 0x180f6fc3c: sub rcx, rdx
    rcx = v8802;

    // 0x180f6fc4c: imul rsi, qword ptr [rbp - 0x30]
    rsi = t214;

    // 0x180f6fc51: sub rcx, rsi
    rcx = t215;

    // 0x180f6fc5e: add rdi, rcx
    rdi = t216;

    // 0x180f6fc61: imul rdi, qword ptr [rbp - 0x20]
    rdi = v8856;

    // 0x180f6fc66: sub rcx, rdi
    rcx = t217;

    // 0x180f6fc73: add r8, rcx
    r8 = t218;

    // 0x180f6fc7a: sub rcx, r8
    rcx = v8868;

    // 0x180f6fc87: add r10, rcx
    r10 = t219;

    // 0x180f6fc8e: mov rcx, r11
    rcx = v8778;

    // 0x180f6fc91: add rcx, r15
    rcx = v8734;

    // 0x180f6fc97: add rcx, rdx
    rcx = v8922;

    // 0x180f6fc9a: add rcx, rsi
    rcx = t220;

    // 0x180f6fc9d: add rcx, rdi
    rcx = t221;

    // 0x180f6fca0: add rcx, r8
    rcx = v8946;

    // 0x180f6fca3: add rcx, r10
    rcx = v8954;

    // 0x180f6fca6: add rcx, qword ptr [r13]
    rcx = t222;

    // 0x180f6fcb4: add rax, rcx
    rax = t223;

    // 0x180f6fcb7: mov r12, r13
    r12 = v8029;

    // 0x180f6fcc1: pop rbp
    rbp = v2057;

    // 0x180392cfc: mov rsp, r12
    rsp = v8988;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v7047;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v7107;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v7299;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v7381;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v7426;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v7488;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v2051;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v7616;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v7651;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v7744;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v7763;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = t224;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v8140;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v8159;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = t225;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x180392d0c: call qword ptr [rax]
    rsp = 0x7fff001feff8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t226;
    *(uint8_t*)0x7fff001fee4e = t227;
    *(uint8_t*)0x7fff001fee4d = t228;
    *(uint8_t*)0x7fff001fee4c = t229;
    *(uint8_t*)0x7fff001fee4b = t230;
    *(uint8_t*)0x7fff001fee4a = t231;
    *(uint8_t*)0x7fff001fee49 = t232;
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
    *(uint8_t*)0x7fff001fee7f = t233;
    *(uint8_t*)0x7fff001fee7e = t234;
    *(uint8_t*)0x7fff001fee7d = t235;
    *(uint8_t*)0x7fff001fee7c = t236;
    *(uint8_t*)0x7fff001fee7b = t237;
    *(uint8_t*)0x7fff001fee7a = t238;
    *(uint8_t*)0x7fff001fee79 = t239;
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
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t240;
    *(uint8_t*)0x7fff001fee26 = t241;
    *(uint8_t*)0x7fff001fee25 = t242;
    *(uint8_t*)0x7fff001fee24 = t243;
    *(uint8_t*)0x7fff001fee23 = t244;
    *(uint8_t*)0x7fff001fee22 = t245;
    *(uint8_t*)0x7fff001fee21 = t246;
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
    *(uint8_t*)0x7fff001feebf = t247;
    *(uint8_t*)0x7fff001feebe = t248;
    *(uint8_t*)0x7fff001feebd = t249;
    *(uint8_t*)0x7fff001feebc = t250;
    *(uint8_t*)0x7fff001feebb = t251;
    *(uint8_t*)0x7fff001feeba = t252;
    *(uint8_t*)0x7fff001feeb9 = t253;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t254;
    *(uint8_t*)0x7fff001feec6 = t255;
    *(uint8_t*)0x7fff001feec5 = t256;
    *(uint8_t*)0x7fff001feec4 = t257;
    *(uint8_t*)0x7fff001feec3 = t258;
    *(uint8_t*)0x7fff001feec2 = t259;
    *(uint8_t*)0x7fff001feec1 = t260;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x180390179: mov qword ptr [rsp + 0x90], r11
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = 0x0;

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
    *(uint8_t*)0x7fff001feee7 = t261;
    *(uint8_t*)0x7fff001feee6 = t262;
    *(uint8_t*)0x7fff001feee5 = t263;
    *(uint8_t*)0x7fff001feee4 = t264;
    *(uint8_t*)0x7fff001feee3 = t265;
    *(uint8_t*)0x7fff001feee2 = t266;
    *(uint8_t*)0x7fff001feee1 = t267;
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
    *(uint8_t*)0x7fff001feeff = t268;
    *(uint8_t*)0x7fff001feefe = t269;
    *(uint8_t*)0x7fff001feefd = t270;
    *(uint8_t*)0x7fff001feefc = t271;
    *(uint8_t*)0x7fff001feefb = t272;
    *(uint8_t*)0x7fff001feefa = t273;
    *(uint8_t*)0x7fff001feef9 = t274;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t275;
    *(uint8_t*)0x7fff001fef0e = t276;
    *(uint8_t*)0x7fff001fef0d = t277;
    *(uint8_t*)0x7fff001fef0c = t278;
    *(uint8_t*)0x7fff001fef0b = t279;
    *(uint8_t*)0x7fff001fef0a = t280;
    *(uint8_t*)0x7fff001fef09 = t281;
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
    *(uint8_t*)0x7fff001fef37 = t282;
    *(uint8_t*)0x7fff001fef36 = t283;
    *(uint8_t*)0x7fff001fef35 = t284;
    *(uint8_t*)0x7fff001fef34 = t285;
    *(uint8_t*)0x7fff001fef33 = t286;
    *(uint8_t*)0x7fff001fef32 = t287;
    *(uint8_t*)0x7fff001fef31 = t288;
    *(uint64_t*)0x7fff001fef30 = v2247;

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
    *(uint8_t*)0x7fff001fef67 = t289;
    *(uint8_t*)0x7fff001fef66 = t290;
    *(uint8_t*)0x7fff001fef65 = t291;
    *(uint8_t*)0x7fff001fef64 = t292;
    *(uint8_t*)0x7fff001fef63 = t293;
    *(uint8_t*)0x7fff001fef62 = t294;
    *(uint8_t*)0x7fff001fef61 = t295;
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
    *(uint8_t*)0x7fff001fef7f = t296;
    *(uint8_t*)0x7fff001fef7e = t297;
    *(uint8_t*)0x7fff001fef7d = t298;
    *(uint8_t*)0x7fff001fef7c = t299;
    *(uint8_t*)0x7fff001fef7b = t300;
    *(uint8_t*)0x7fff001fef7a = t301;
    *(uint8_t*)0x7fff001fef79 = t302;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x180390210: movups xmmword ptr [rsp + 0x158], xmm6
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint8_t*)0x7fff001fef98 = 0x0;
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
    *(uint8_t*)0x7fff001fefbf = t303;
    *(uint8_t*)0x7fff001fefbe = t304;
    *(uint8_t*)0x7fff001fefbd = t305;
    *(uint8_t*)0x7fff001fefbc = t306;
    *(uint8_t*)0x7fff001fefbb = t307;
    *(uint8_t*)0x7fff001fefba = t308;
    *(uint8_t*)0x7fff001fefb9 = t309;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x180390239: mov qword ptr [rsp + 0x198], r10
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint64_t*)0x7fff001fefd0 = 0x0;

    // 0x1803c0336: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180a9bd68: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180a9bd73: movups xmmword ptr [r12 + 0x198], xmm0
    *(uint128_t*)0x7fff001fefd8 = 0x5b643a1b77eefa82112b9499dd389358;

    // 0x180a9bd89: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v2752;

    // 0x180f6e7d7: push rbp
    *(uint8_t*)0x7fff001fee37 = t303;
    *(uint8_t*)0x7fff001fee36 = t304;
    *(uint8_t*)0x7fff001fee35 = t305;
    *(uint8_t*)0x7fff001fee34 = t306;
    *(uint8_t*)0x7fff001fee33 = t307;
    *(uint8_t*)0x7fff001fee32 = t308;
    *(uint8_t*)0x7fff001fee31 = t309;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180f6e7e7: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = t310;
    *(uint8_t*)0x7fff001fed16 = t311;
    *(uint8_t*)0x7fff001fed15 = t312;
    *(uint8_t*)0x7fff001fed14 = t313;
    *(uint8_t*)0x7fff001fed13 = t314;
    *(uint8_t*)0x7fff001fed12 = t315;
    *(uint8_t*)0x7fff001fed11 = t316;
    *(uint64_t*)0x7fff001fed10 = v2813;

    // 0x180f6e80b: cmp rcx, 0x38
    *(bytes<0>*)<sym> = t317;

    // 0x180f6e80f: adc eax, 0
    *(bytes<0>*)<sym> = t318;

    // 0x180f6e82d: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x1f8202105e5ce969;

    // 0x180f6e833: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v2896;

    // 0x180f6e843: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x1f8202105e5ce96a;

    // 0x180f6e84c: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v2926;

    // 0x180f6e85c: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x3f81b2a44ef0d448;

    // 0x180f6e862: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v2958;

    // 0x180f6e873: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x3f81b2a44ef0d447;

    // 0x180f6e876: mov qword ptr [rbp - 0x28], r14
    *(uint64_t*)0x7fff001fee08 = v2877;

    // 0x180f6e87e: mov byte ptr [rbp - 1], r9b
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x180f6e91c: mov qword ptr [rbp - 0x90], r10
    *(uint64_t*)0x7fff001feda0 = v3087;

    // 0x180f6e930: mov esi, r9d
    *(bytes<0>*)<sym> = t319;

    // 0x180f6e944: mov qword ptr [rbp - 0x70], rdx
    *(uint64_t*)0x7fff001fedc0 = v3216;

    // 0x180f6e951: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v3235;

    // 0x180f6e962: mov qword ptr [rbp - 0x80], rdx
    *(uint64_t*)0x7fff001fedb0 = v3255;

    // 0x180f6e973: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v3275;

    // 0x180f6e9b9: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x3ff44d4677d896fd;

    // 0x180f6e9c6: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v3382;

    // 0x180f6ea37: cmp r14, rcx
    *(bytes<0>*)<sym> = t320;

    // 0x180f6ea3e: mov byte ptr [rbp - 6], r15b
    *(uint8_t*)0x7fff001fee2a = t321;
    *(uint8_t*)0x7fff001fee2a = t321;

    // 0x180f6ea4c: mov qword ptr [rbp - 0x148], rdx
    *(uint8_t*)0x7fff001fecef = t322;
    *(uint8_t*)0x7fff001fecee = t323;
    *(uint8_t*)0x7fff001feced = t324;
    *(uint8_t*)0x7fff001fecec = t325;
    *(uint8_t*)0x7fff001feceb = t326;
    *(uint8_t*)0x7fff001fecea = t327;
    *(uint8_t*)0x7fff001fece9 = t328;
    *(uint64_t*)0x7fff001fece8 = v3406;

    // 0x180f6ea78: mov qword ptr [rbp - 0x88], r10
    *(uint8_t*)0x7fff001fedaf = t329;
    *(uint8_t*)0x7fff001fedae = t330;
    *(uint8_t*)0x7fff001fedad = t331;
    *(uint8_t*)0x7fff001fedac = t332;
    *(uint8_t*)0x7fff001fedab = t333;
    *(uint8_t*)0x7fff001fedaa = t334;
    *(uint8_t*)0x7fff001feda9 = t335;
    *(uint64_t*)0x7fff001feda8 = v3491;

    // 0x180f6ea8c: cmp r8, rcx
    *(bytes<0>*)<sym> = t336;

    // 0x180f6ea93: mov byte ptr [rbp - 7], r10b
    *(uint8_t*)0x7fff001fee29 = t337;
    *(uint8_t*)0x7fff001fee29 = t337;

    // 0x180f6ead0: cmp r8, rcx
    *(bytes<0>*)<sym> = t338;

    // 0x180f6ead6: mov byte ptr [rbp - 5], dl
    *(uint8_t*)0x7fff001fee2b = t339;
    *(uint8_t*)0x7fff001fee2b = t339;

    // 0x180f6eb41: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x3976c811bd5cd781;

    // 0x180f6eb56: mov qword ptr [rbp - 0x108], rbx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v2826;

    // 0x180f6eb8c: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xe3a7038a6f28798b;

    // 0x180f6eb93: mov byte ptr [rbp - 9], r12b
    *(uint8_t*)0x7fff001fee27 = 0x1;

    // 0x180f6ebd6: cmp r9, rsi
    *(bytes<0>*)<sym> = 0x7669b70b5346e86e;

    // 0x180f6ebdc: mov byte ptr [rbp - 4], bl
    *(uint8_t*)0x7fff001fee2c = 0x1;

    // 0x180f6ec04: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v4045;

    // 0x180f6ec0f: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v4065;

    // 0x180f6ec1f: mov qword ptr [rbp - 0x180], rdx
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v4094;

    // 0x180f6ec5c: mov qword ptr [rbp - 0x140], r13
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x7f;
    *(uint8_t*)0x7fff001fecf4 = 0xff;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x1f;
    *(uint8_t*)0x7fff001fecf1 = 0xee;
    *(uint64_t*)0x7fff001fecf0 = v3765;

    // 0x180f6ec6b: mov qword ptr [rbp - 0x1a8], rsi
    *(uint8_t*)0x7fff001fec8f = t340;
    *(uint8_t*)0x7fff001fec8e = t341;
    *(uint8_t*)0x7fff001fec8d = t342;
    *(uint8_t*)0x7fff001fec8c = t343;
    *(uint8_t*)0x7fff001fec8b = t344;
    *(uint8_t*)0x7fff001fec8a = t345;
    *(uint8_t*)0x7fff001fec89 = t346;
    *(uint64_t*)0x7fff001fec88 = v4155;

    // 0x180f6ec7a: mov qword ptr [rbp - 0x1c0], rdx
    *(uint8_t*)0x7fff001fec77 = t347;
    *(uint8_t*)0x7fff001fec76 = t348;
    *(uint8_t*)0x7fff001fec75 = t349;
    *(uint8_t*)0x7fff001fec74 = t350;
    *(uint8_t*)0x7fff001fec73 = t351;
    *(uint8_t*)0x7fff001fec72 = t352;
    *(uint8_t*)0x7fff001fec71 = t353;
    *(uint64_t*)0x7fff001fec70 = v4170;

    // 0x180f6ec85: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0xa2;
    *(uint8_t*)0x7fff001fed1e = 0xd8;
    *(uint8_t*)0x7fff001fed1d = 0xc0;
    *(uint8_t*)0x7fff001fed1c = 0xb5;
    *(uint8_t*)0x7fff001fed1b = 0xba;
    *(uint8_t*)0x7fff001fed1a = 0x6f;
    *(uint8_t*)0x7fff001fed19 = 0x35;
    *(uint64_t*)0x7fff001fed18 = v4185;

    // 0x180f6ec90: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x1;
    *(uint8_t*)0x7fff001fed9b = 0x7f;
    *(uint8_t*)0x7fff001fed9a = 0xff;
    *(uint8_t*)0x7fff001fed99 = 0xb6;
    *(uint64_t*)0x7fff001fed98 = v4198;

    // 0x180f6ec9e: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t354;
    *(uint8_t*)0x7fff001fed4e = t355;
    *(uint8_t*)0x7fff001fed4d = t356;
    *(uint8_t*)0x7fff001fed4c = t357;
    *(uint8_t*)0x7fff001fed4b = t358;
    *(uint8_t*)0x7fff001fed4a = t359;
    *(uint8_t*)0x7fff001fed49 = t360;
    *(uint64_t*)0x7fff001fed48 = v4211;

    // 0x180f6ecac: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t361;
    *(uint8_t*)0x7fff001fed6e = t362;
    *(uint8_t*)0x7fff001fed6d = t363;
    *(uint8_t*)0x7fff001fed6c = t364;
    *(uint8_t*)0x7fff001fed6b = t365;
    *(uint8_t*)0x7fff001fed6a = t366;
    *(uint8_t*)0x7fff001fed69 = t367;
    *(uint64_t*)0x7fff001fed68 = v4224;

    // 0x180f6ecba: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = t368;
    *(uint8_t*)0x7fff001fecd6 = t369;
    *(uint8_t*)0x7fff001fecd5 = t370;
    *(uint8_t*)0x7fff001fecd4 = t371;
    *(uint8_t*)0x7fff001fecd3 = t372;
    *(uint8_t*)0x7fff001fecd2 = t373;
    *(uint8_t*)0x7fff001fecd1 = t374;
    *(uint64_t*)0x7fff001fecd0 = v4237;

    // 0x180f6ecc8: mov qword ptr [rbp - 0xa0], rdi
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x7f;
    *(uint8_t*)0x7fff001fed94 = 0xff;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x1f;
    *(uint8_t*)0x7fff001fed91 = 0xf0;
    *(uint64_t*)0x7fff001fed90 = v4250;

    // 0x180f6ecd6: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t375;
    *(uint8_t*)0x7fff001fedce = t376;
    *(uint8_t*)0x7fff001fedcd = t377;
    *(uint8_t*)0x7fff001fedcc = t378;
    *(uint8_t*)0x7fff001fedcb = t379;
    *(uint8_t*)0x7fff001fedca = t380;
    *(uint8_t*)0x7fff001fedc9 = t381;
    *(uint64_t*)0x7fff001fedc8 = v4263;

    // 0x180f6ece1: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = t382;
    *(uint8_t*)0x7fff001fecce = t383;
    *(uint8_t*)0x7fff001feccd = t384;
    *(uint8_t*)0x7fff001feccc = t385;
    *(uint8_t*)0x7fff001feccb = t386;
    *(uint8_t*)0x7fff001fecca = t387;
    *(uint8_t*)0x7fff001fecc9 = t388;
    *(uint64_t*)0x7fff001fecc8 = v4276;

    // 0x180f6ecef: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x60;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x4;
    *(uint64_t*)0x7fff001fed60 = v4289;

    // 0x180f6ecfd: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = t389;
    *(uint8_t*)0x7fff001fecbe = t390;
    *(uint8_t*)0x7fff001fecbd = t391;
    *(uint8_t*)0x7fff001fecbc = t392;
    *(uint8_t*)0x7fff001fecbb = t393;
    *(uint8_t*)0x7fff001fecba = t394;
    *(uint8_t*)0x7fff001fecb9 = t395;
    *(uint64_t*)0x7fff001fecb8 = v4302;

    // 0x180f6ed0b: mov qword ptr [rbp - 0x1a0], rcx
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v4315;

    // 0x180f6ed19: mov qword ptr [rbp - 0x188], rcx
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v4328;

    // 0x180f6ed27: mov qword ptr [rbp - 0x1b8], rcx
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint64_t*)0x7fff001fec78 = v4341;

    // 0x180f6ed39: mov qword ptr [rbp - 0x1b0], rcx
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v4356;

    // 0x180f6ed47: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0x11;
    *(uint8_t*)0x7fff001fed26 = 0x2b;
    *(uint8_t*)0x7fff001fed25 = 0x94;
    *(uint8_t*)0x7fff001fed24 = 0x99;
    *(uint8_t*)0x7fff001fed23 = 0xdd;
    *(uint8_t*)0x7fff001fed22 = 0x38;
    *(uint8_t*)0x7fff001fed21 = 0x93;
    *(uint64_t*)0x7fff001fed20 = v4369;

    // 0x180f6ed5d: mov qword ptr [rbp - 0x150], rdx
    *(uint8_t*)0x7fff001fece7 = t396;
    *(uint8_t*)0x7fff001fece6 = t397;
    *(uint8_t*)0x7fff001fece5 = t398;
    *(uint8_t*)0x7fff001fece4 = t399;
    *(uint8_t*)0x7fff001fece3 = t400;
    *(uint8_t*)0x7fff001fece2 = t401;
    *(uint8_t*)0x7fff001fece1 = t402;
    *(uint64_t*)0x7fff001fece0 = v4386;

    // 0x180f6ed69: mov qword ptr [rbp - 0x1c8], rcx
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint64_t*)0x7fff001fec68 = v4405;

    // 0x180f6ed82: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0xfd;
    *(uint8_t*)0x7fff001fed5e = 0xa3;
    *(uint8_t*)0x7fff001fed5d = 0x8a;
    *(uint8_t*)0x7fff001fed5c = 0x62;
    *(uint8_t*)0x7fff001fed5b = 0x36;
    *(uint8_t*)0x7fff001fed5a = 0xf8;
    *(uint8_t*)0x7fff001fed59 = 0xb0;
    *(uint64_t*)0x7fff001fed58 = v4424;

    // 0x180f6eda6: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x26236f8b000;

    // 0x180f6edae: mov qword ptr [rbp - 0x30], rdi
    *(uint64_t*)0x7fff001fee00 = v4441;

    // 0x180f6ee30: cmp r8, rax
    *(bytes<0>*)<sym> = 0xe6c111c02efb273e;

    // 0x180f6ee36: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v4650;

    // 0x180f6ee51: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v4384;

    // 0x180f6ee74: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = 0xb0;
    *(uint8_t*)0x7fff001fedde = 0x5c;
    *(uint8_t*)0x7fff001feddd = 0x1f;
    *(uint8_t*)0x7fff001feddc = 0x37;
    *(uint8_t*)0x7fff001feddb = 0x4c;
    *(uint8_t*)0x7fff001fedda = 0x4e;
    *(uint8_t*)0x7fff001fedd9 = 0x4a;
    *(uint64_t*)0x7fff001fedd8 = v4604;

    // 0x180f6ee8a: cmp r9, rax
    *(bytes<0>*)<sym> = 0x87e40e43c969b4e4;

    // 0x180f6ee90: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v4771;

    // 0x180f6eec3: mov dword ptr [rbp - 0xac], r10d
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint32_t*)0x7fff001fed84 = 0x0;

    // 0x180f6eee0: cmp r14, rax
    *(bytes<0>*)<sym> = 0x471adffa24f21c53;

    // 0x180f6eee6: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v4875;

    // 0x180f6eef5: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v4890;

    // 0x180f6ef31: mov qword ptr [rbp - 0x170], r9
    *(uint8_t*)0x7fff001fecc7 = 0x84;
    *(uint8_t*)0x7fff001fecc6 = 0x67;
    *(uint8_t*)0x7fff001fecc5 = 0x22;
    *(uint8_t*)0x7fff001fecc4 = 0x52;
    *(uint8_t*)0x7fff001fecc3 = 0x18;
    *(uint8_t*)0x7fff001fecc2 = 0x6e;
    *(uint8_t*)0x7fff001fecc1 = 0x1;
    *(uint64_t*)0x7fff001fecc0 = v4954;

    // 0x180f6ef4a: mov qword ptr [rbp - 0x190], r8
    *(uint8_t*)0x7fff001feca7 = 0xcd;
    *(uint8_t*)0x7fff001feca6 = 0xa3;
    *(uint8_t*)0x7fff001feca5 = 0x49;
    *(uint8_t*)0x7fff001feca4 = 0x3f;
    *(uint8_t*)0x7fff001feca3 = 0x25;
    *(uint8_t*)0x7fff001feca2 = 0x9b;
    *(uint8_t*)0x7fff001feca1 = 0x56;
    *(uint64_t*)0x7fff001feca0 = v4981;

    // 0x180f6ef58: mov qword ptr [rbp - 0x198], rax
    *(uint8_t*)0x7fff001fec9f = 0xff;
    *(uint8_t*)0x7fff001fec9e = 0xff;
    *(uint8_t*)0x7fff001fec9d = 0xff;
    *(uint8_t*)0x7fff001fec9c = 0xff;
    *(uint8_t*)0x7fff001fec9b = 0xff;
    *(uint8_t*)0x7fff001fec9a = 0xff;
    *(uint8_t*)0x7fff001fec99 = 0xff;
    *(uint64_t*)0x7fff001fec98 = v5002;

    // 0x180f6ef7d: cmp rax, r8
    *(bytes<0>*)<sym> = 0x26236f8b000;

    // 0x180f6ef95: movdqu xmmword ptr [r14 + rdx], xmm0
    *(uint8_t*)0x7fff001fed7f = 0xff;
    *(uint8_t*)0x7fff001fed7e = 0xff;
    *(uint8_t*)0x7fff001fed7d = 0xff;
    *(uint8_t*)0x7fff001fed7c = 0xff;
    *(uint8_t*)0x7fff001fed7b = 0xff;
    *(uint8_t*)0x7fff001fed7a = 0xff;
    *(uint8_t*)0x7fff001fed79 = 0xff;
    *(uint8_t*)0x7fff001fed78 = 0xff;
    *(uint8_t*)0x7fff001fed77 = 0xcd;
    *(uint8_t*)0x7fff001fed76 = 0xa3;
    *(uint8_t*)0x7fff001fed75 = 0x49;
    *(uint8_t*)0x7fff001fed74 = 0x3f;
    *(uint128_t*)0x7fff001fed70 = 0xffffffffffffffffcda3493f259b56ca;

    // 0x180f6efc5: mov dword ptr [rcx + rax], edx
    *(uint8_t*)0x7fff001fed73 = 0xea;
    *(uint8_t*)0x7fff001fed72 = 0x53;
    *(uint8_t*)0x7fff001fed71 = 0x99;
    *(uint32_t*)0x7fff001fed70 = 0xea539906;

    // 0x180f6f045: mov qword ptr [rdx + rsi], rdi
    *(uint8_t*)0x7fff001ff067 = 0x0;
    *(uint8_t*)0x7fff001ff066 = 0x0;
    *(uint8_t*)0x7fff001ff065 = 0x0;
    *(uint8_t*)0x7fff001ff064 = 0x0;
    *(uint8_t*)0x7fff001ff063 = 0x0;
    *(uint8_t*)0x7fff001ff062 = 0x0;
    *(uint8_t*)0x7fff001ff061 = 0x0;
    *(uint64_t*)0x7fff001ff060 = v5258;

    // 0x180f6f05a: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x7f;
    *(uint8_t*)0x7fff001fedc4 = 0xff;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x1f;
    *(uint8_t*)0x7fff001fedc1 = 0xf0;
    *(uint64_t*)0x7fff001fedc0 = v5289;

    // 0x180f6f073: mov qword ptr [rdx + r8], rdi
    *(uint8_t*)0x7fff001ff06f = 0x0;
    *(uint8_t*)0x7fff001ff06e = 0x0;
    *(uint8_t*)0x7fff001ff06d = 0x0;
    *(uint8_t*)0x7fff001ff06c = 0x0;
    *(uint8_t*)0x7fff001ff06b = 0x0;
    *(uint8_t*)0x7fff001ff06a = 0x0;
    *(uint8_t*)0x7fff001ff069 = 0x0;
    *(uint64_t*)0x7fff001ff068 = v5258;

    // 0x180f6f094: cmp r11, 0x78
    *(bytes<0>*)<sym> = 0x26236f8b000;

    // 0x180f6f0db: mov qword ptr [rbp - 0xa8], rbx
    *(uint64_t*)0x7fff001fed88 = v4905;

    // 0x180f6f153: mov qword ptr [r8 + r11], r14
    *(uint8_t*)0x7fff001ff077 = 0x0;
    *(uint8_t*)0x7fff001ff076 = 0x0;
    *(uint8_t*)0x7fff001ff075 = 0x0;
    *(uint8_t*)0x7fff001ff074 = 0x0;
    *(uint8_t*)0x7fff001ff073 = 0x0;
    *(uint8_t*)0x7fff001ff072 = 0x0;
    *(uint8_t*)0x7fff001ff071 = 0x0;
    *(uint64_t*)0x7fff001ff070 = v5580;

    // 0x180f6f169: cmp r11, 0x58
    *(bytes<0>*)<sym> = 0x26236f8b000;

    // 0x180f6f208: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = t403;
    *(uint8_t*)0x7fff001fecfe = t404;
    *(uint8_t*)0x7fff001fecfd = t405;
    *(uint8_t*)0x7fff001fecfc = t406;
    *(uint8_t*)0x7fff001fecfb = t407;
    *(uint8_t*)0x7fff001fecfa = t408;
    *(uint8_t*)0x7fff001fecf9 = t409;
    *(uint64_t*)0x7fff001fecf8 = v5788;

    // 0x180f6f216: mov qword ptr [rcx + r11], rdx
    *(uint8_t*)0x7fff001ff08f = t410;
    *(uint8_t*)0x7fff001ff08e = t411;
    *(uint8_t*)0x7fff001ff08d = t412;
    *(uint8_t*)0x7fff001ff08c = t413;
    *(uint8_t*)0x7fff001ff08b = t414;
    *(uint8_t*)0x7fff001ff08a = t415;
    *(uint8_t*)0x7fff001ff089 = t416;
    *(uint64_t*)0x7fff001ff088 = v5807;

    // 0x180f6f23f: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = v1039;
    *(uint8_t*)0x7fff001fed06 = v1037;
    *(uint8_t*)0x7fff001fed05 = v1035;
    *(uint8_t*)0x7fff001fed04 = v1033;
    *(uint8_t*)0x7fff001fed03 = v1031;
    *(uint8_t*)0x7fff001fed02 = v1029;
    *(uint8_t*)0x7fff001fed01 = v1027;
    *(uint64_t*)0x7fff001fed00 = v5866;

    // 0x180f6f28d: mov qword ptr [rbp - 0x90], rdi
    *(uint8_t*)0x7fff001feda7 = 0x3;
    *(uint8_t*)0x7fff001feda6 = 0x4d;
    *(uint8_t*)0x7fff001feda5 = 0xd9;
    *(uint8_t*)0x7fff001feda4 = 0x82;
    *(uint8_t*)0x7fff001feda3 = 0xd3;
    *(uint8_t*)0x7fff001feda2 = 0x35;
    *(uint8_t*)0x7fff001feda1 = 0xcb;
    *(uint64_t*)0x7fff001feda0 = v5960;

    // 0x180f6f2c5: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = 0xec;
    *(uint8_t*)0x7fff001fedb6 = 0xae;
    *(uint8_t*)0x7fff001fedb5 = 0x8a;
    *(uint8_t*)0x7fff001fedb4 = 0x25;
    *(uint8_t*)0x7fff001fedb3 = 0x12;
    *(uint8_t*)0x7fff001fedb2 = 0xf4;
    *(uint8_t*)0x7fff001fedb1 = 0x1f;
    *(uint64_t*)0x7fff001fedb0 = v6029;

    // 0x180f6f2e4: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6065;

    // 0x180f6f36f: mov qword ptr [rbp - 0x18], r14
    *(uint8_t*)0x7fff001fee1f = t417;
    *(uint8_t*)0x7fff001fee1e = t418;
    *(uint8_t*)0x7fff001fee1d = t419;
    *(uint8_t*)0x7fff001fee1c = t420;
    *(uint8_t*)0x7fff001fee1b = t421;
    *(uint8_t*)0x7fff001fee1a = t422;
    *(uint8_t*)0x7fff001fee19 = t423;
    *(uint64_t*)0x7fff001fee18 = v6229;

    // 0x180f6f379: mov byte ptr [rbp - 2], cl
    *(uint8_t*)0x7fff001fee2e = 0x68;

    // 0x180f6f389: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v6259;

    // 0x180f6f3a4: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = t424;
    *(uint8_t*)0x7fff001fed0e = t425;
    *(uint8_t*)0x7fff001fed0d = t426;
    *(uint8_t*)0x7fff001fed0c = t427;
    *(uint8_t*)0x7fff001fed0b = t428;
    *(uint8_t*)0x7fff001fed0a = t429;
    *(uint8_t*)0x7fff001fed09 = t430;
    *(uint64_t*)0x7fff001fed08 = v6292;

    // 0x180f6f436: mov byte ptr [rbp - 3], dl
    *(uint8_t*)0x7fff001fee2d = t431;
    *(uint8_t*)0x7fff001fee2d = t431;

    // 0x180f6f481: movzx ecx, r8b
    *(bytes<0>*)<sym> = t432;
    *(bytes<0>*)<sym> = t433;

    // 0x180f6f485: and ecx, r13d
    *(bytes<0>*)<sym> = t434;

    // 0x180f6f488: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t435;
    *(uint8_t*)0x7fff001fee06 = t436;
    *(uint8_t*)0x7fff001fee05 = t437;
    *(uint8_t*)0x7fff001fee04 = t438;
    *(uint8_t*)0x7fff001fee03 = t439;
    *(uint8_t*)0x7fff001fee02 = t440;
    *(uint8_t*)0x7fff001fee01 = t441;
    *(uint64_t*)0x7fff001fee00 = v6565;

    // 0x180f6f49d: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6604;

    // 0x180f6f4fc: mov qword ptr [rbp - 0x88], r12
    *(uint8_t*)0x7fff001fedaf = t442;
    *(uint8_t*)0x7fff001fedae = t443;
    *(uint8_t*)0x7fff001fedad = t444;
    *(uint8_t*)0x7fff001fedac = t445;
    *(uint8_t*)0x7fff001fedab = t446;
    *(uint8_t*)0x7fff001fedaa = t447;
    *(uint8_t*)0x7fff001feda9 = t448;
    *(uint64_t*)0x7fff001feda8 = v6702;

    // 0x180f6f58f: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v6875;

    // 0x180f6f5ac: mov qword ptr [r12], rax
    *(uint8_t*)0x7fff001fee47 = t449;
    *(uint8_t*)0x7fff001fee46 = t450;
    *(uint8_t*)0x7fff001fee45 = t451;
    *(uint8_t*)0x7fff001fee44 = t452;
    *(uint8_t*)0x7fff001fee43 = t453;
    *(uint8_t*)0x7fff001fee42 = t454;
    *(uint8_t*)0x7fff001fee41 = t455;
    *(uint64_t*)0x7fff001fee40 = v6890;

    // 0x180f6f5cb: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v6927;

    // 0x180f6f5cf: movzx r14d, al
    *(bytes<0>*)<sym> = t456;
    *(bytes<0>*)<sym> = t457;

    // 0x180f6f5d3: and r14d, ecx
    *(bytes<0>*)<sym> = t458;

    // 0x180f6f622: mov qword ptr [r12 + 8], rbx
    *(uint8_t*)0x7fff001fee4f = t459;
    *(uint8_t*)0x7fff001fee4e = t460;
    *(uint8_t*)0x7fff001fee4d = t461;
    *(uint8_t*)0x7fff001fee4c = t462;
    *(uint8_t*)0x7fff001fee4b = t463;
    *(uint8_t*)0x7fff001fee4a = t464;
    *(uint8_t*)0x7fff001fee49 = t465;
    *(uint64_t*)0x7fff001fee48 = v7047;

    // 0x180f6f62e: mov qword ptr [rbp - 0x40], r15
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v7075;

    // 0x180f6f648: mov qword ptr [r12 + 0x38], rdx
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x7f;
    *(uint8_t*)0x7fff001fee7c = 0xff;
    *(uint8_t*)0x7fff001fee7b = 0x0;
    *(uint8_t*)0x7fff001fee7a = 0x1f;
    *(uint8_t*)0x7fff001fee79 = 0xf0;
    *(uint64_t*)0x7fff001fee78 = v7107;

    // 0x180f6f673: mov qword ptr [rbp - 0x18], r15
    *(uint8_t*)0x7fff001fee1f = t466;
    *(uint8_t*)0x7fff001fee1e = t467;
    *(uint8_t*)0x7fff001fee1d = t468;
    *(uint8_t*)0x7fff001fee1c = t469;
    *(uint8_t*)0x7fff001fee1b = t470;
    *(uint8_t*)0x7fff001fee1a = t471;
    *(uint8_t*)0x7fff001fee19 = t472;
    *(uint64_t*)0x7fff001fee18 = v7151;

    // 0x180f6f6e1: mov qword ptr [r11 + 0x78], rdx
    *(uint8_t*)0x7fff001feebf = t473;
    *(uint8_t*)0x7fff001feebe = t474;
    *(uint8_t*)0x7fff001feebd = t475;
    *(uint8_t*)0x7fff001feebc = t476;
    *(uint8_t*)0x7fff001feebb = t477;
    *(uint8_t*)0x7fff001feeba = t478;
    *(uint8_t*)0x7fff001feeb9 = t479;
    *(uint64_t*)0x7fff001feeb8 = v7299;

    // 0x180f6f72e: mov qword ptr [r11 + 0x80], rcx
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x1;
    *(uint8_t*)0x7fff001feec3 = 0x80;
    *(uint8_t*)0x7fff001feec2 = 0x2f;
    *(uint8_t*)0x7fff001feec1 = 0x4f;
    *(uint64_t*)0x7fff001feec0 = v7381;

    // 0x180f6f75b: mov qword ptr [r11 + 0xa0], rdx
    *(uint8_t*)0x7fff001feee7 = t480;
    *(uint8_t*)0x7fff001feee6 = t481;
    *(uint8_t*)0x7fff001feee5 = t482;
    *(uint8_t*)0x7fff001feee4 = t483;
    *(uint8_t*)0x7fff001feee3 = t484;
    *(uint8_t*)0x7fff001feee2 = t485;
    *(uint8_t*)0x7fff001feee1 = t486;
    *(uint64_t*)0x7fff001feee0 = v7426;

    // 0x180f6f79a: mov qword ptr [r11 + 0xb8], rcx
    *(uint8_t*)0x7fff001feeff = t487;
    *(uint8_t*)0x7fff001feefe = t488;
    *(uint8_t*)0x7fff001feefd = t489;
    *(uint8_t*)0x7fff001feefc = t490;
    *(uint8_t*)0x7fff001feefb = t491;
    *(uint8_t*)0x7fff001feefa = t492;
    *(uint8_t*)0x7fff001feef9 = t493;
    *(uint64_t*)0x7fff001feef8 = v7488;

    // 0x180f6f7e7: mov qword ptr [r11 + 0xc0], rdi
    *(uint8_t*)0x7fff001fef07 = t494;
    *(uint8_t*)0x7fff001fef06 = t495;
    *(uint8_t*)0x7fff001fef05 = t496;
    *(uint8_t*)0x7fff001fef04 = t497;
    *(uint8_t*)0x7fff001fef03 = t498;
    *(uint8_t*)0x7fff001fef02 = t499;
    *(uint8_t*)0x7fff001fef01 = t500;
    *(uint64_t*)0x7fff001fef00 = v7551;

    // 0x180f6f833: mov qword ptr [r11 + 0xf0], rdi
    *(uint8_t*)0x7fff001fef37 = t501;
    *(uint8_t*)0x7fff001fef36 = t502;
    *(uint8_t*)0x7fff001fef35 = t503;
    *(uint8_t*)0x7fff001fef34 = t504;
    *(uint8_t*)0x7fff001fef33 = t505;
    *(uint8_t*)0x7fff001fef32 = t506;
    *(uint8_t*)0x7fff001fef31 = t507;
    *(uint64_t*)0x7fff001fef30 = v7616;

    // 0x180f6f861: mov qword ptr [r11 + 0xf8], rdx
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = v7651;

    // 0x180f6f8a8: mov qword ptr [r11 + 0x120], rdx
    *(uint8_t*)0x7fff001fef67 = t508;
    *(uint8_t*)0x7fff001fef66 = t509;
    *(uint8_t*)0x7fff001fef65 = t510;
    *(uint8_t*)0x7fff001fef64 = t511;
    *(uint8_t*)0x7fff001fef63 = t512;
    *(uint8_t*)0x7fff001fef62 = t513;
    *(uint8_t*)0x7fff001fef61 = t514;
    *(uint64_t*)0x7fff001fef60 = v7744;

    // 0x180f6f8b6: mov qword ptr [r11 + 0x138], rax
    *(uint8_t*)0x7fff001fef7f = t515;
    *(uint8_t*)0x7fff001fef7e = t516;
    *(uint8_t*)0x7fff001fef7d = t517;
    *(uint8_t*)0x7fff001fef7c = t518;
    *(uint8_t*)0x7fff001fef7b = t519;
    *(uint8_t*)0x7fff001fef7a = t520;
    *(uint8_t*)0x7fff001fef79 = t521;
    *(uint64_t*)0x7fff001fef78 = v7763;

    // 0x180f6f8d7: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0xdd;
    *(uint8_t*)0x7fff001fee0a = 0x38;
    *(uint8_t*)0x7fff001fee09 = 0x93;
    *(uint64_t*)0x7fff001fee08 = v7787;

    // 0x180f6f8fa: movzx r12d, al
    *(bytes<0>*)<sym> = t522;
    *(bytes<0>*)<sym> = t523;

    // 0x180f6f905: and r12d, eax
    *(bytes<0>*)<sym> = t524;

    // 0x180f6f949: mov qword ptr [rbp - 0x68], r14
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v7904;

    // 0x180f6f97b: mov qword ptr [r11 + 0x148], rdx
    *(uint8_t*)0x7fff001fef8f = t525;
    *(uint8_t*)0x7fff001fef8e = t526;
    *(uint8_t*)0x7fff001fef8d = t527;
    *(uint8_t*)0x7fff001fef8c = t528;
    *(uint8_t*)0x7fff001fef8b = t529;
    *(uint8_t*)0x7fff001fef8a = t530;
    *(uint8_t*)0x7fff001fef89 = t531;
    *(uint64_t*)0x7fff001fef88 = v8021;

    // 0x180f6f982: mov qword ptr [r11 + 0x140], rax
    *(uint8_t*)0x7fff001fef87 = t532;
    *(uint8_t*)0x7fff001fef86 = t533;
    *(uint8_t*)0x7fff001fef85 = t534;
    *(uint8_t*)0x7fff001fef84 = t535;
    *(uint8_t*)0x7fff001fef83 = t536;
    *(uint8_t*)0x7fff001fef82 = t537;
    *(uint8_t*)0x7fff001fef81 = t538;
    *(uint64_t*)0x7fff001fef80 = v8013;

    // 0x180f6f9d7: mov qword ptr [r11 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t539;
    *(uint8_t*)0x7fff001fefb6 = t540;
    *(uint8_t*)0x7fff001fefb5 = t541;
    *(uint8_t*)0x7fff001fefb4 = t542;
    *(uint8_t*)0x7fff001fefb3 = t543;
    *(uint8_t*)0x7fff001fefb2 = t544;
    *(uint8_t*)0x7fff001fefb1 = t545;
    *(uint64_t*)0x7fff001fefb0 = v8140;

    // 0x180f6f9e5: mov qword ptr [r11 + 0x178], rax
    *(uint8_t*)0x7fff001fefbf = t546;
    *(uint8_t*)0x7fff001fefbe = t547;
    *(uint8_t*)0x7fff001fefbd = t548;
    *(uint8_t*)0x7fff001fefbc = t549;
    *(uint8_t*)0x7fff001fefbb = t550;
    *(uint8_t*)0x7fff001fefba = t551;
    *(uint8_t*)0x7fff001fefb9 = t552;
    *(uint64_t*)0x7fff001fefb8 = v8159;

    // 0x180f6faaa: mov qword ptr [r13 + 0x188], rcx
    *(uint8_t*)0x7fff001fefcf = t553;
    *(uint8_t*)0x7fff001fefce = t554;
    *(uint8_t*)0x7fff001fefcd = t555;
    *(uint8_t*)0x7fff001fefcc = t556;
    *(uint8_t*)0x7fff001fefcb = t557;
    *(uint8_t*)0x7fff001fefca = t558;
    *(uint8_t*)0x7fff001fefc9 = t559;
    *(uint64_t*)0x7fff001fefc8 = v8377;

    // 0x180f6fab1: mov qword ptr [r13 + 0x180], rdx
    *(uint8_t*)0x7fff001fefc7 = t560;
    *(uint8_t*)0x7fff001fefc6 = t561;
    *(uint8_t*)0x7fff001fefc5 = t562;
    *(uint8_t*)0x7fff001fefc4 = t563;
    *(uint8_t*)0x7fff001fefc3 = t564;
    *(uint8_t*)0x7fff001fefc2 = t565;
    *(uint8_t*)0x7fff001fefc1 = t566;
    *(uint64_t*)0x7fff001fefc0 = v8369;

    // 0x180f6fb60: mov qword ptr [r13 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0x71;
    *(uint8_t*)0x7fff001fefde = 0xc5;
    *(uint8_t*)0x7fff001fefdd = 0xb;
    *(uint8_t*)0x7fff001fefdc = 0x1;
    *(uint8_t*)0x7fff001fefdb = 0x34;
    *(uint8_t*)0x7fff001fefda = 0x67;
    *(uint8_t*)0x7fff001fefd9 = 0x56;
    *(uint64_t*)0x7fff001fefd8 = v8593;

    // 0x180f6fb82: mov qword ptr [r13 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x0;
    *(uint8_t*)0x7fff001fefe4 = 0x0;
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x0;
    *(uint8_t*)0x7fff001fefe1 = 0x0;
    *(uint64_t*)0x7fff001fefe0 = v8628;

    // 0x180f6fbc8: mov qword ptr [r13 + 0x1a8], rcx
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x0;
    *(uint8_t*)0x7fff001fefeb = 0xdd;
    *(uint8_t*)0x7fff001fefea = 0x38;
    *(uint8_t*)0x7fff001fefe9 = 0x93;
    *(uint64_t*)0x7fff001fefe8 = v8713;

    // 0x180f6fbe9: mov qword ptr [r13 + 0x1b0], 0
    *(uint8_t*)0x7fff001feff7 = 0x0;
    *(uint8_t*)0x7fff001feff6 = 0x0;
    *(uint8_t*)0x7fff001feff5 = 0x0;
    *(uint8_t*)0x7fff001feff4 = 0x0;
    *(uint8_t*)0x7fff001feff3 = 0x0;
    *(uint8_t*)0x7fff001feff2 = 0x0;
    *(uint8_t*)0x7fff001feff1 = 0x0;
    *(uint64_t*)0x7fff001feff0 = 0x0;

    // 0x180f6fbf4: mov qword ptr [r13 + 0x1b8], rax
    *(uint64_t*)0x7fff001feff8 = v8746;

    // 0x180392cff: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x39;
    *(uint8_t*)0x7fff001fee39 = 0x2d;
    *(uint64_t*)0x7fff001fee38 = 0x180392d04;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    *(bytes<0>*)<sym> = t567;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    *(bytes<0>*)<sym> = t568;

    // 0x180392d0c: call qword ptr [rax]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x39;
    *(uint8_t*)0x7fff001feff9 = 0x2d;
    *(uint64_t*)0x7fff001feff8 = 0x180392d0e;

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
