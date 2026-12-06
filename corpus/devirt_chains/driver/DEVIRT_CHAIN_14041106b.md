# Devirtualized pseudocode — chain driver_14041106b

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14041106b` |
| seed | `0x5038e210793c5058` |
| insns_emulated | `3729` |
| expected_insns | `1061` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x145c` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 998 |
| raw mem_writes | 6416 |
| stmts after lifting | 2286 |
| constant-only writes before fold | 1062 |
| constant-only writes after fold  | 1062 |
| byte-stores coalesced | 115 |
| stmts killed by DCE | 535 |
| CSE duplicate RHS avoided | 67 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.33 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x54454157
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x145e
```

## CSE common sub-expressions

```
    t1 = (v3359 * v2818)
    t2 = (v3402 - v3389)
    t3 = zext<?>(v3416)
    t4 = (v2844 - v3419)
    t5 = zext<?>(v3448)
    t6 = zext<?>(v3458)
    t7 = zext<?>(v3466)
    t8 = zext<?>(v3486)
    t9 = zext<?>(v3489)
   t10 = zext<?>(v3497)
   t11 = zext<?>(v3506)
   t12 = zext<?>(v3509)
   t13 = zext<?>(v3518)
   t14 = zext<?>(v3528)
   t15 = zext<?>(v3538)
   t16 = zext<?>(v3548)
   t17 = zext<?>(v3556)
   t18 = concat(0x0, (((~(v3573) & ~(v3577)) == 1) ? 0x1 : 0x0))
   t19 = concat(extract<63:16>(v3529), (extract<15:0>(v3528) + zext<?>(v3583)))
   t20 = zext<?>(v3597)
   t21 = zext<?>(v3608)
   t22 = zext<?>(v3617)
   t23 = zext<?>(v3628)
   t24 = zext<?>(v3636)
   t25 = zext<?>(v3644)
   t26 = zext<?>(v3652)
   t27 = zext<?>(v3662)
   t28 = zext<?>(v3670)
   t29 = concat(extract<63:8>(v3671), (extract<7:0>(v3670) & 0x5))
   t30 = concat(extract<63:8>(v3519), (((~(v3687) & ~(v3691)) == 1) ? 0x1 : 0x0))
   t31 = zext<?>(v3695)
   t32 = concat(extract<63:16>(v3696), (extract<15:0>(v3579) + extract<15:0>(v3556)))
   t33 = concat(extract<63:8>(v3557), ((v3704 == 1) ? 0x1 : 0x0))
   t34 = concat(0x0, ((((~(v3573) & ~(v3577)) == 1) ? 0x1 : 0x0) & ((v3704 == 1) ? 0x1 : 0x0)))
   t35 = concat(0x0, (((((~(v3573) & ~(v3577)) == 1) ? 0x1 : 0x0) & ((v3704 == 1) ? 0x1 : 0x0)) | (((~(v3687) & ~(v3691)) == 1) ? 0x1 : 0x0)))
   t36 = concat(0x0, ((((((~(v3573) & ~(v3577)) == 1) ? 0x1 : 0x0) & ((v3704 == 1) ? 0x1 : 0x0)) | (((~(v3687) & ~(v3691)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v3670) & 0x5)))
   t37 = concat(extract<63:8>(v3663), (extract<7:0>(v3662) + zext<?>(v3732)))
   t38 = concat(extract<63:8>(v3663), ((extract<7:0>(v3662) + zext<?>(v3732)) - ((((((~(v3573) & ~(v3577)) == 1) ? 0x1 : 0x0) & ((v3704 == 1) ? 0x1 : 0x0)) | (((~(v3687) & ~(v3691)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v3670) & 0x5))))
   t39 = concat(extract<63:8>(v3663), (((extract<7:0>(v3662) + zext<?>(v3732)) - ((((((~(v3573) & ~(v3577)) == 1) ? 0x1 : 0x0) & ((v3704 == 1) ? 0x1 : 0x0)) | (((~(v3687) & ~(v3691)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v3670) & 0x5))) + 0x2))
   t40 = zext<?>(v3763)
   t41 = zext<?>(v3766)
   t42 = zext<?>(v3774)
   t43 = zext<?>(v3782)
   t44 = (v4462 & v4447)
   t45 = (v4460 >> 0x16)
   t46 = (v4487 & v4447)
   t47 = (v4624 >> 0x2c)
   t48 = (v4610 & v4663)
   t49 = (v4703 >> 0x21)
   t50 = (v4864 >> 0x20)
   t51 = zext<?>(v4899)
   t52 = (v4612 & v4916)
   t53 = zext<?>(v4933)
   t54 = (v4934 << 0x21)
   t55 = (v4942 | v4918)
   t56 = (v4977 + v4949)
   t57 = (v4977 + v3361)
   t58 = (v4987 - v4997)
   t59 = (v4997 + v4967)
   t60 = (v5017 + v5009)
   t61 = (v5114 ^ v5110)
   t62 = (v5116 * v5110)
   t63 = (v5127 >> 0x3c)
   t64 = (v5136 >> 0x20)
   t65 = (v5138 >> (zext<64>(extract<7:0>(v5129)) & 0x3f))
   t66 = (v5145 ^ v5123)
   t67 = (v5162 * v5110)
   t68 = (v5175 ^ v5173)
   t69 = (v5177 * v5173)
   t70 = (v5188 >> 0x3c)
   t71 = (v5197 >> 0x20)
   t72 = (v5199 >> (zext<64>(extract<7:0>(v5190)) & 0x3f))
   t73 = (v5206 ^ v5184)
   t74 = (v5213 * v5173)
   t75 = (v5169 ^ v5220)
   t76 = (v5231 ^ v5224)
   t77 = (v5242 ^ v5240)
   t78 = (v5244 * v5240)
   t79 = (v5255 >> 0x3c)
   t80 = (v5264 >> 0x20)
   t81 = (v5266 >> (zext<64>(extract<7:0>(v5257)) & 0x3f))
   t82 = (v5273 ^ v5251)
   t83 = (v5280 * v5240)
   t84 = (v5287 ^ v5220)
   t85 = (v5298 ^ v5291)
   t86 = (v5300 | v5233)
   t87 = concat(0x732062, ((v5369 == 1) ? 0x1 : 0x0))
   t88 = (v5375 ^ v5373)
   t89 = (v5377 * v5373)
   t90 = (v5388 >> 0x3c)
   t91 = (v5397 >> 0x20)
   t92 = (v5399 >> (zext<64>(extract<7:0>(v5390)) & 0x3f))
   t93 = (v5406 ^ v5384)
   t94 = (v5413 * v5373)
   t95 = concat(0x0, (0x1 & ((v5369 == 1) ? 0x1 : 0x0)))
   t96 = (v5420 ^ v5220)
   t97 = concat(0x0, ((v5448 == 1) ? 0x1 : 0x0))
   t98 = zext<?>(v5455)
   t99 = zext<?>(v5458)
  t100 = (v5481 ^ v5479)
  t101 = (v5483 * v5479)
  t102 = (v5494 >> 0x3c)
  t103 = (v5503 >> 0x20)
  t104 = (v5505 >> (zext<64>(extract<7:0>(v5496)) & 0x3f))
  t105 = (v5512 ^ v5490)
  t106 = (v5519 * v5479)
  t107 = (v5526 ^ v5220)
  t108 = (v5556 - v5548)
  t109 = (v5566 + v5558)
  t110 = (v5580 ^ v5576)
  t111 = (v5582 * v5576)
  t112 = (v5593 >> 0x3c)
  t113 = (v5602 >> 0x20)
  t114 = (v5604 >> (zext<64>(extract<7:0>(v5595)) & 0x3f))
  t115 = (v5568 * v5466)
  t116 = (v5618 + v5548)
  t117 = (v5611 ^ v5589)
  t118 = (v5630 * v5576)
  t119 = (v5643 ^ v5641)
  t120 = (v5645 * v5641)
  t121 = (v5656 >> 0x3c)
  t122 = (v5665 >> 0x20)
  t123 = (v5667 >> (zext<64>(extract<7:0>(v5658)) & 0x3f))
  t124 = (v5674 ^ v5652)
  t125 = (v5681 * v5641)
  t126 = (v5688 ^ v5637)
  t127 = (v5701 ^ v5699)
  t128 = (v5703 * v5699)
  t129 = (v5714 >> 0x3c)
  t130 = (v5723 >> 0x20)
  t131 = (v5725 >> (zext<64>(extract<7:0>(v5716)) & 0x3f))
  t132 = (v5739 ^ v5692)
  t133 = (v5732 ^ v5710)
  t134 = (v5761 * v5699)
  t135 = (v5768 ^ v5637)
  t136 = (v5779 ^ v5772)
  t137 = -(v5808)
  t138 = (v5837 | v5781)
  t139 = concat(extract<63:8>(v5466), ((v5844 == 1) ? 0x1 : 0x0))
  t140 = (v5850 ^ v5848)
  t141 = (v5852 * v5848)
  t142 = (v5863 >> 0x3c)
  t143 = (v5872 >> 0x20)
  t144 = (v5874 >> (zext<64>(extract<7:0>(v5865)) & 0x3f))
  t145 = concat(extract<63:8>(v5466), 0x0)
  t146 = (v5881 ^ v5859)
  t147 = (v5895 * v5848)
  t148 = (v5902 ^ v5637)
  t149 = (v5913 ^ v5906)
  t150 = concat(0x0, ((v5927 == 1) ? 0x1 : 0x0))
  t151 = (v5946 ^ v5944)
  t152 = (v5948 * v5944)
  t153 = (v5959 >> 0x3c)
  t154 = (v5968 >> 0x20)
  t155 = (v5970 >> (zext<64>(extract<7:0>(v5961)) & 0x3f))
  t156 = (v5977 ^ v5955)
  t157 = (v6004 * v5944)
  t158 = (v6011 ^ v5637)
  t159 = (v6033 - v5622)
  t160 = (v6051 + v6043)
  t161 = (v6090 ^ v6086)
  t162 = (v6092 * v6086)
  t163 = (v6103 >> 0x3c)
  t164 = (v6112 >> 0x20)
  t165 = (v6114 >> (zext<64>(extract<7:0>(v6105)) & 0x3f))
  t166 = (v6128 + v6078)
  t167 = (v6121 ^ v6099)
  t168 = (v6138 * v6086)
  t169 = (v6151 ^ v6149)
  t170 = (v6153 * v6149)
  t171 = (v6164 >> 0x3c)
  t172 = (v6173 >> 0x20)
  t173 = (v6175 >> (zext<64>(extract<7:0>(v6166)) & 0x3f))
  t174 = (v6182 ^ v6160)
  t175 = (v6189 * v6149)
  t176 = (v6145 ^ v6196)
  t177 = (v6209 ^ v6207)
  t178 = (v6213 * v6207)
  t179 = (v6224 >> 0x3c)
  t180 = (v6233 >> 0x20)
  t181 = (v6235 >> (zext<64>(extract<7:0>(v6226)) & 0x3f))
  t182 = (v6249 ^ v6200)
  t183 = (v6242 ^ v6220)
  t184 = (v6258 * v6207)
  t185 = (v6265 ^ v6196)
  t186 = (v6276 ^ v6269)
  t187 = (v6278 | v6251)
  t188 = concat(0x732062, ((v6320 == 1) ? 0x1 : 0x0))
  t189 = (v6326 ^ v6324)
  t190 = (v6330 * v6324)
  t191 = (v6341 >> 0x3c)
  t192 = (v6350 >> 0x20)
  t193 = (v6352 >> (zext<64>(extract<7:0>(v6343)) & 0x3f))
  t194 = (v6359 ^ v6337)
  t195 = (v6390 * v6324)
  t196 = (v6397 ^ v6196)
  t197 = concat(0x0, ((v6423 == 1) ? 0x1 : 0x0))
  t198 = (v6328 ^ v6436)
  t199 = (v6438 * v6436)
  t200 = (v6449 >> 0x3c)
  t201 = (v6458 >> 0x20)
  t202 = (v6460 >> (zext<64>(extract<7:0>(v6451)) & 0x3f))
  t203 = (v6467 ^ v6445)
  t204 = (v6474 * v6436)
  t205 = (v6481 ^ v6196)
  t206 = (v6485 - v5622)
  t207 = (v6524 + v6516)
  t208 = (v5622 + v2805)
  t209 = (v6558 + v6550)
  t210 = (v6591 & v6593)
  t211 = (v6595 + v6595)
  t212 = (v6593 + v6610)
  t213 = (v6612 - v6602)
  t214 = (v6624 * v6626)
  t215 = (v6634 * v6632)
  t216 = (v6614 & v6661)
  t217 = (v6670 >> 0x29)
  t218 = (v6593 >> 0x28)
  t219 = zext<?>(v6686)
  t220 = zext<?>(v6702)
  t221 = (v6616 & v6661)
  t222 = zext<?>(v6726)
  t223 = zext<?>(v6735)
  t224 = (v6736 << 0x29)
  t225 = (v6744 | v6711)
  t226 = (v6751 >> 0x3e)
  t227 = (v6758 + v6638)
  t228 = (v6800 - v6775)
  t229 = (v6816 + v6775)
  t230 = (v6828 * v6636)
  t231 = (v6839 * v6636)
  t232 = (v6845 * v6636)
  t233 = (v6628 + v6820)
  t234 = (v6835 - v6820)
  t235 = (v6841 - v6820)
  t236 = (v6847 - v6820)
  t237 = (v6883 * v6885)
  t238 = (v6867 - v6887)
  t239 = (v6875 - v6887)
  t240 = (v6851 + v6913)
  t241 = (v6859 - v6913)
  t242 = (v6995 - v6993)
  t243 = (v6997 + v6986)
  t244 = (v7013 + v7005)
  t245 = (v7027 * v7029)
  t246 = (v7029 - v6781)
  t247 = (v7035 + v7043)
  t248 = (v7080 * v7045)
  t249 = (v7031 - v7082)
  t250 = (v7045 - v7082)
  t251 = -(v6993)
  t252 = (v7110 - v7023)
  t253 = (v7126 + v7023)
  t254 = -(v7138)
  t255 = (v7148 * v6885)
  t256 = (v7140 - v6993)
  t257 = (v7154 - v7150)
  t258 = (v7170 + v7162)
  t259 = (v7184 * v6993)
  t260 = (v7186 - v7130)
  t261 = (v7190 - v7150)
  t262 = (v7130 + v6993)
  t263 = (v7222 + v7206)
  t264 = (v7130 + v7206)
  t265 = -(v7254)
  t266 = (v7086 - v6781)
  t267 = (v7282 + v7290)
  t268 = -(v7356)
  t269 = (v7341 * v7358)
  t270 = (v7356 + v7366)
  t271 = (v7370 - v7366)
  t272 = (v7358 - v7366)
  t273 = (v7434 - v7436)
  t274 = (v7458 | v5781)
  t275 = concat(extract<63:8>(v7406), 0x1)
  t276 = (v7460 | v5741)
  t277 = concat(extract<63:8>(v7476), ((v7481 == 0) ? 0x1 : 0x0))
  t278 = concat(extract<63:8>(v7476), (((v7481 == 0) ? 0x1 : 0x0) | 0x1))
  t279 = concat(extract<63:8>(v7476), ((((v7481 == 0) ? 0x1 : 0x0) | 0x1) & 0x81))
  t280 = zext<?>(v7500)
  t281 = (v7510 * v7503)
  t282 = (v7516 + v7512)
  t283 = (v7518 * v3089)
  t284 = zext<?>(v7532)
  t285 = zext<?>(v7535)
  t286 = (v7536 + v7536)
  t287 = (v7533 - v7543)
  t288 = (v7559 + v7551)
  t289 = (v7569 + v7561)
  t290 = (v7571 | v7579)
  t291 = (v7588 - v7581)
  t292 = (v7598 & v7600)
  t293 = concat(0x0, ((v7618 == 1) ? 0x1 : 0x0))
  t294 = (v7590 & v7600)
  t295 = zext<?>(v7711)
  t296 = (v7712 << 0x29)
  t297 = (v7696 - v7738)
  t298 = (v7740 + v7731)
  t299 = (v7738 + v7758)
  t300 = (v7766 - v7773)
  t301 = (v7783 + v7775)
  t302 = (v7758 + v7804)
  t303 = -(v7816)
  t304 = (v7818 - v7738)
  t305 = (v7828 + v7795)
  t306 = (v7826 * v7844)
  t307 = (v7836 - v7846)
  t308 = (v7858 + v7850)
  t309 = (v7868 * v7738)
  t310 = (v7870 - v7808)
  t311 = (v7878 - v7846)
  t312 = (v7804 + v7773)
  t313 = (v7808 + v7902)
  t314 = (v7910 + v7902)
  t315 = -(v7940)
  t316 = (v7987 + v5530)
  t317 = (v7989 * v7844)
  t318 = (v8001 - v7997)
  t319 = (v8015 - v7997)
  t320 = (v8035 + v8033)
  t321 = (v7997 + v2805)
  t322 = (v8065 + v8057)
  t323 = (v8130 * v7844)
  t324 = (v8120 - v8132)
  t325 = (v8128 + v8148)
  t326 = (v8176 + v8168)
  t327 = (v8198 + v8132)
  t328 = (v8238 + v8230)
  t329 = (v8240 + v7626)
  t330 = extract<63:56>(v2048)
  t331 = extract<55:48>(v2048)
  t332 = extract<47:40>(v2048)
  t333 = extract<39:32>(v2048)
  t334 = extract<31:24>(v2048)
  t335 = extract<23:16>(v2048)
  t336 = extract<15:8>(v2048)
  t337 = extract<63:56>(v2050)
  t338 = extract<55:48>(v2050)
  t339 = extract<47:40>(v2050)
  t340 = extract<39:32>(v2050)
  t341 = extract<31:24>(v2050)
  t342 = extract<23:16>(v2050)
  t343 = extract<15:8>(v2050)
  t344 = extract<63:56>(v2054)
  t345 = extract<55:48>(v2054)
  t346 = extract<47:40>(v2054)
  t347 = extract<39:32>(v2054)
  t348 = extract<31:24>(v2054)
  t349 = extract<23:16>(v2054)
  t350 = extract<15:8>(v2054)
  t351 = extract<63:56>(v2058)
  t352 = extract<55:48>(v2058)
  t353 = extract<47:40>(v2058)
  t354 = extract<39:32>(v2058)
  t355 = extract<31:24>(v2058)
  t356 = extract<23:16>(v2058)
  t357 = extract<15:8>(v2058)
  t358 = extract<63:56>(v2056)
  t359 = extract<55:48>(v2056)
  t360 = extract<47:40>(v2056)
  t361 = extract<39:32>(v2056)
  t362 = extract<31:24>(v2056)
  t363 = extract<23:16>(v2056)
  t364 = extract<15:8>(v2056)
  t365 = extract<63:56>(v2051)
  t366 = extract<55:48>(v2051)
  t367 = extract<47:40>(v2051)
  t368 = extract<39:32>(v2051)
  t369 = extract<31:24>(v2051)
  t370 = extract<23:16>(v2051)
  t371 = extract<15:8>(v2051)
  t372 = extract<63:56>(v2053)
  t373 = extract<55:48>(v2053)
  t374 = extract<47:40>(v2053)
  t375 = extract<39:32>(v2053)
  t376 = extract<31:24>(v2053)
  t377 = extract<23:16>(v2053)
  t378 = extract<15:8>(v2053)
  t379 = extract<63:56>(v2055)
  t380 = extract<55:48>(v2055)
  t381 = extract<47:40>(v2055)
  t382 = extract<39:32>(v2055)
  t383 = extract<31:24>(v2055)
  t384 = extract<23:16>(v2055)
  t385 = extract<15:8>(v2055)
  t386 = extract<63:56>(v2057)
  t387 = extract<55:48>(v2057)
  t388 = extract<47:40>(v2057)
  t389 = extract<39:32>(v2057)
  t390 = extract<31:24>(v2057)
  t391 = extract<23:16>(v2057)
  t392 = extract<15:8>(v2057)
  t393 = extract<63:56>(v2403)
  t394 = extract<55:48>(v2403)
  t395 = extract<47:40>(v2403)
  t396 = extract<39:32>(v2403)
  t397 = extract<31:24>(v2403)
  t398 = extract<23:16>(v2403)
  t399 = extract<15:8>(v2403)
  t400 = extract<63:56>(v2059)
  t401 = extract<55:48>(v2059)
  t402 = extract<47:40>(v2059)
  t403 = extract<39:32>(v2059)
  t404 = extract<31:24>(v2059)
  t405 = extract<23:16>(v2059)
  t406 = extract<15:8>(v2059)
  t407 = extract<63:56>(v2049)
  t408 = extract<55:48>(v2049)
  t409 = extract<47:40>(v2049)
  t410 = extract<39:32>(v2049)
  t411 = extract<31:24>(v2049)
  t412 = extract<23:16>(v2049)
  t413 = extract<15:8>(v2049)
  t414 = extract<63:56>(v2818)
  t415 = extract<55:48>(v2818)
  t416 = extract<47:40>(v2818)
  t417 = extract<39:32>(v2818)
  t418 = extract<31:24>(v2818)
  t419 = extract<23:16>(v2818)
  t420 = extract<15:8>(v2818)
  t421 = extract<63:56>(v2998)
  t422 = extract<55:48>(v2998)
  t423 = extract<47:40>(v2998)
  t424 = extract<39:32>(v2998)
  t425 = extract<31:24>(v2998)
  t426 = extract<23:16>(v2998)
  t427 = extract<15:8>(v2998)
  t428 = extract<63:56>(v3011)
  t429 = extract<55:48>(v3011)
  t430 = extract<47:40>(v3011)
  t431 = extract<39:32>(v3011)
  t432 = extract<31:24>(v3011)
  t433 = extract<23:16>(v3011)
  t434 = extract<15:8>(v3011)
  t435 = extract<63:56>(v3024)
  t436 = extract<55:48>(v3024)
  t437 = extract<47:40>(v3024)
  t438 = extract<39:32>(v3024)
  t439 = extract<31:24>(v3024)
  t440 = extract<23:16>(v3024)
  t441 = extract<15:8>(v3024)
  t442 = extract<63:56>(v3050)
  t443 = extract<55:48>(v3050)
  t444 = extract<47:40>(v3050)
  t445 = extract<39:32>(v3050)
  t446 = extract<31:24>(v3050)
  t447 = extract<23:16>(v3050)
  t448 = extract<15:8>(v3050)
  t449 = extract<63:56>(v3076)
  t450 = extract<55:48>(v3076)
  t451 = extract<47:40>(v3076)
  t452 = extract<39:32>(v3076)
  t453 = extract<31:24>(v3076)
  t454 = extract<23:16>(v3076)
  t455 = extract<15:8>(v3076)
  t456 = extract<63:56>(v3089)
  t457 = extract<55:48>(v3089)
  t458 = extract<47:40>(v3089)
  t459 = extract<39:32>(v3089)
  t460 = extract<31:24>(v3089)
  t461 = extract<23:16>(v3089)
  t462 = extract<15:8>(v3089)
  t463 = extract<63:56>(v3102)
  t464 = extract<55:48>(v3102)
  t465 = extract<47:40>(v3102)
  t466 = extract<39:32>(v3102)
  t467 = extract<31:24>(v3102)
  t468 = extract<23:16>(v3102)
  t469 = extract<15:8>(v3102)
  t470 = extract<63:56>(v3115)
  t471 = extract<55:48>(v3115)
  t472 = extract<47:40>(v3115)
  t473 = extract<39:32>(v3115)
  t474 = extract<31:24>(v3115)
  t475 = extract<23:16>(v3115)
  t476 = extract<15:8>(v3115)
  t477 = extract<63:56>(v3361)
  t478 = extract<55:48>(v3361)
  t479 = extract<47:40>(v3361)
  t480 = extract<39:32>(v3361)
  t481 = extract<31:24>(v3361)
  t482 = extract<23:16>(v3361)
  t483 = extract<15:8>(v3361)
  t484 = extract<63:56>(v3389)
  t485 = extract<55:48>(v3389)
  t486 = extract<47:40>(v3389)
  t487 = extract<39:32>(v3389)
  t488 = extract<31:24>(v3389)
  t489 = extract<23:16>(v3389)
  t490 = extract<15:8>(v3389)
  t491 = extract<31:0>(v3361)
  t492 = extract<63:56>(v3419)
  t493 = extract<55:48>(v3419)
  t494 = extract<47:40>(v3419)
  t495 = extract<39:32>(v3419)
  t496 = extract<31:24>(v3419)
  t497 = extract<23:16>(v3419)
  t498 = extract<15:8>(v3419)
  t499 = (v3416 & 0x3fff)
  t500 = (v3416 & 0x1830)
  t501 = (v3458 + v3458)
  t502 = extract<31:0>((0x3830 + v3417))
  t503 = (v3486 & 0x3fff)
  t504 = -(v3466)
  t505 = extract<31:0>((v3417 + v3498))
  t506 = (v3506 + 0x3830)
  t507 = (v3509 & 0x3fff)
  t508 = (v3416 >> 0xe)
  t509 = (v3528 & 0x3fff)
  t510 = (v3416 >> 0xd)
  t511 = (v3548 & 0xcfb)
  t512 = (extract<15:0>(v3518) - extract<15:0>(v3489))
  t513 = (extract<15:0>(v3489) - extract<15:0>(v3448))
  t514 = (extract<31:0>(v3589) + 0x267d)
  t515 = (v3597 - v3556)
  t516 = (v3608 - extract<31:0>(v3579))
  t517 = (v3617 << 0xe)
  t518 = (v3628 | v3518)
  t519 = (v3617 & 0x3fff)
  t520 = (v3597 & 0x3fff)
  t521 = (v3416 >> 0x1c)
  t522 = (v3416 >> 0x1b)
  t523 = (extract<15:0>(v3644) - extract<15:0>(v3652))
  t524 = extract<31:0>(v3579)
  t525 = (extract<15:0>(v3652) - extract<15:0>(v3538))
  t526 = (((extract<7:0>(v3662) + zext<?>(v3732)) - ((((((~(v3573) & ~(v3577)) == 1) ? 0x1 : 0x0) & ((v3704 == 1) ? 0x1 : 0x0)) | (((~(v3687) & ~(v3691)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v3670) & 0x5))) + 0x2)
  t527 = zext<?>(v3762)
  t528 = (v3763 << 0x1c)
  t529 = (v3636 & 0xfffffff)
  t530 = (v3774 | v3766)
  t531 = extract<31:24>(v3782)
  t532 = extract<23:16>(v3782)
  t533 = extract<15:8>(v3782)
  t534 = extract<63:56>(v4683)
  t535 = extract<55:48>(v4683)
  t536 = extract<47:40>(v4683)
  t537 = extract<39:32>(v4683)
  t538 = extract<31:24>(v4683)
  t539 = extract<23:16>(v4683)
  t540 = extract<15:8>(v4683)
  t541 = extract<63:56>(v4705)
  t542 = extract<55:48>(v4705)
  t543 = extract<47:40>(v4705)
  t544 = extract<39:32>(v4705)
  t545 = extract<31:24>(v4705)
  t546 = extract<23:16>(v4705)
  t547 = extract<15:8>(v4705)
  t548 = (extract<31:0>(v4705) + zext<?>(v4891))
  t549 = (v4887 - v4918)
  t550 = (v4899 - zext<?>(v4927))
  t551 = extract<63:56>(v4949)
  t552 = extract<55:48>(v4949)
  t553 = extract<47:40>(v4949)
  t554 = extract<39:32>(v4949)
  t555 = extract<31:24>(v4949)
  t556 = extract<23:16>(v4949)
  t557 = extract<15:8>(v4949)
  t558 = extract<63:56>(v5033)
  t559 = extract<55:48>(v5033)
  t560 = extract<47:40>(v5033)
  t561 = extract<39:32>(v5033)
  t562 = extract<31:24>(v5033)
  t563 = extract<23:16>(v5033)
  t564 = extract<15:8>(v5033)
  t565 = (v5433 - v5440)
  t566 = (0x1 & ((v5369 == 1) ? 0x1 : 0x0))
  t567 = zext<?>(v5454)
  t568 = (extract<31:0>(v5452) & v5455)
  t569 = extract<63:56>(v5459)
  t570 = extract<55:48>(v5459)
  t571 = extract<47:40>(v5459)
  t572 = extract<39:32>(v5459)
  t573 = extract<31:24>(v5458)
  t574 = extract<23:16>(v5458)
  t575 = extract<15:8>(v5458)
  t576 = extract<63:56>(v5530)
  t577 = extract<55:48>(v5530)
  t578 = extract<47:40>(v5530)
  t579 = extract<39:32>(v5530)
  t580 = extract<31:24>(v5530)
  t581 = extract<23:16>(v5530)
  t582 = extract<15:8>(v5530)
  t583 = extract<63:56>(v5741)
  t584 = extract<55:48>(v5741)
  t585 = extract<47:40>(v5741)
  t586 = extract<39:32>(v5741)
  t587 = extract<31:24>(v5741)
  t588 = extract<23:16>(v5741)
  t589 = extract<15:8>(v5741)
  t590 = extract<63:56>(v5781)
  t591 = extract<55:48>(v5781)
  t592 = extract<47:40>(v5781)
  t593 = extract<39:32>(v5781)
  t594 = extract<31:24>(v5781)
  t595 = extract<23:16>(v5781)
  t596 = extract<15:8>(v5781)
  t597 = extract<63:56>(v5922)
  t598 = extract<55:48>(v5922)
  t599 = extract<47:40>(v5922)
  t600 = extract<39:32>(v5922)
  t601 = extract<31:24>(v5922)
  t602 = extract<23:16>(v5922)
  t603 = extract<15:8>(v5922)
  t604 = extract<63:56>(v6015)
  t605 = extract<55:48>(v6015)
  t606 = extract<47:40>(v6015)
  t607 = extract<39:32>(v6015)
  t608 = extract<31:24>(v6015)
  t609 = extract<23:16>(v6015)
  t610 = extract<15:8>(v6015)
  t611 = extract<63:56>(v6370)
  t612 = extract<55:48>(v6370)
  t613 = extract<47:40>(v6370)
  t614 = extract<39:32>(v6370)
  t615 = extract<31:24>(v6370)
  t616 = extract<23:16>(v6370)
  t617 = extract<15:8>(v6370)
  t618 = (v6401 - v6408)
  t619 = extract<63:56>(v6572)
  t620 = extract<55:48>(v6572)
  t621 = extract<47:40>(v6572)
  t622 = extract<39:32>(v6572)
  t623 = extract<31:24>(v6572)
  t624 = extract<23:16>(v6572)
  t625 = extract<15:8>(v6572)
  t626 = (extract<31:0>(v6679) & 0x7b4c15)
  t627 = (v6663 - v6610)
  t628 = (extract<31:0>(v6672) + zext<?>(v6696))
  t629 = (v6663 - v6711)
  t630 = (v6702 - (v6686 + zext<?>(v6720)))
  t631 = (v6726 + 0x7da60a)
  t632 = ((((v7481 == 0) ? 0x1 : 0x0) | 0x1) & 0x81)
  t633 = zext<?>(v7499)
  t634 = extract<31:0>(v7530)
  t635 = (extract<31:0>(v7530) & 0xbb6a449c)
  t636 = (v7561 - v7579)
  t637 = extract<63:56>(v7626)
  t638 = extract<55:48>(v7626)
  t639 = extract<47:40>(v7626)
  t640 = extract<39:32>(v7626)
  t641 = extract<31:24>(v7626)
  t642 = extract<23:16>(v7626)
  t643 = extract<15:8>(v7626)
  t644 = extract<63:56>(v6976)
  t645 = extract<55:48>(v6976)
  t646 = extract<47:40>(v6976)
  t647 = extract<39:32>(v6976)
  t648 = extract<31:24>(v6976)
  t649 = extract<23:16>(v6976)
  t650 = extract<15:8>(v6976)
  t651 = extract<63:56>(v7274)
  t652 = extract<55:48>(v7274)
  t653 = extract<47:40>(v7274)
  t654 = extract<39:32>(v7274)
  t655 = extract<31:24>(v7274)
  t656 = extract<23:16>(v7274)
  t657 = extract<15:8>(v7274)
  t658 = extract<63:56>(v7333)
  t659 = extract<55:48>(v7333)
  t660 = extract<47:40>(v7333)
  t661 = extract<39:32>(v7333)
  t662 = extract<31:24>(v7333)
  t663 = extract<23:16>(v7333)
  t664 = extract<15:8>(v7333)
  t665 = extract<63:56>(v7426)
  t666 = extract<55:48>(v7426)
  t667 = extract<47:40>(v7426)
  t668 = extract<39:32>(v7426)
  t669 = extract<31:24>(v7426)
  t670 = extract<23:16>(v7426)
  t671 = extract<15:8>(v7426)
  t672 = extract<63:56>(v7450)
  t673 = extract<55:48>(v7450)
  t674 = extract<47:40>(v7450)
  t675 = extract<39:32>(v7450)
  t676 = extract<31:24>(v7450)
  t677 = extract<23:16>(v7450)
  t678 = extract<15:8>(v7450)
  t679 = (v7602 - v7696)
  t680 = (extract<31:0>(v7694) - zext<?>(v7705))
  t681 = extract<63:56>(v7526)
  t682 = extract<55:48>(v7526)
  t683 = extract<47:40>(v7526)
  t684 = extract<39:32>(v7526)
  t685 = extract<31:24>(v7526)
  t686 = extract<23:16>(v7526)
  t687 = extract<15:8>(v7526)
  t688 = extract<63:56>(v7968)
  t689 = extract<55:48>(v7968)
  t690 = extract<47:40>(v7968)
  t691 = extract<39:32>(v7968)
  t692 = extract<31:24>(v7968)
  t693 = extract<23:16>(v7968)
  t694 = extract<15:8>(v7968)
  t695 = extract<63:56>(v8075)
  t696 = extract<55:48>(v8075)
  t697 = extract<47:40>(v8075)
  t698 = extract<39:32>(v8075)
  t699 = extract<31:24>(v8075)
  t700 = extract<23:16>(v8075)
  t701 = extract<15:8>(v8075)
  t702 = extract<7:0>(v8316)
  t703 = (0x2 * extract<7:0>(v8316))
  t704 = (0x3 * extract<7:0>(v8316))
  t705 = (0x4 * extract<7:0>(v8316))
  t706 = (0x5 * extract<7:0>(v8316))
  t707 = (0x6 * extract<7:0>(v8316))
  t708 = (0x7 * extract<7:0>(v8316))
  t709 = (0x8 * extract<7:0>(v8316))
  t710 = (0x9 * extract<7:0>(v8316))
  t711 = (0xa * extract<7:0>(v8316))
  t712 = (0xb * extract<7:0>(v8316))
  t713 = (0xc * extract<7:0>(v8316))
  t714 = (0xd * extract<7:0>(v8316))
  t715 = (0xe * extract<7:0>(v8316))
  t716 = (0xf * extract<7:0>(v8316))
  t717 = (0x10 * extract<7:0>(v8316))
  t718 = (0x11 * extract<7:0>(v8316))
  t719 = (0x12 * extract<7:0>(v8316))
  t720 = (0x13 * extract<7:0>(v8316))
  t721 = (0x14 * extract<7:0>(v8316))
  t722 = (0x15 * extract<7:0>(v8316))
  t723 = (0x16 * extract<7:0>(v8316))
  t724 = (0x17 * extract<7:0>(v8316))
  t725 = (0x18 * extract<7:0>(v8316))
  t726 = (0x19 * extract<7:0>(v8316))
  t727 = (0x1a * extract<7:0>(v8316))
  t728 = (0x1b * extract<7:0>(v8316))
  t729 = (0x1c * extract<7:0>(v8316))
  t730 = (0x1d * extract<7:0>(v8316))
  t731 = (0x1e * extract<7:0>(v8316))
  t732 = (0x1f * extract<7:0>(v8316))
  t733 = (0x20 * extract<7:0>(v8316))
  t734 = (0x21 * extract<7:0>(v8316))
  t735 = (0x22 * extract<7:0>(v8316))
  t736 = (0x23 * extract<7:0>(v8316))
  t737 = (0x24 * extract<7:0>(v8316))
  t738 = (0x25 * extract<7:0>(v8316))
  t739 = (0x26 * extract<7:0>(v8316))
  t740 = (0x27 * extract<7:0>(v8316))
  t741 = (0x28 * extract<7:0>(v8316))
  t742 = (0x29 * extract<7:0>(v8316))
  t743 = (0x2a * extract<7:0>(v8316))
  t744 = (0x2b * extract<7:0>(v8316))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14282d800: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140cfe8f2: mov rbp, rsp
    rbp = v2783;

    // 0x140cfe8fc: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x140cfe907: mov r10, qword ptr [r12 + 8]
    r10 = v2048;

    // 0x140cfe913: mov r15, qword ptr [r12 + 0xa8]
    r15 = v2315;

    // 0x140cfe91b: mov rbx, qword ptr [r12 + 0x1a0]
    rbx = v2744;

    // 0x140cfe937: mov rcx, r13
    rcx = v2844;

    // 0x140cfe93d: mov rdx, rcx
    rdx = v2848;

    // 0x140cfe99b: imul rsi, rdi
    rsi = v2868;

    // 0x140cfe9b3: mov rsi, qword ptr [r12 + 0x30]
    rsi = v2050;

    // 0x140cfe9bf: mov rsi, qword ptr [r12 + 0x50]
    rsi = v2054;

    // 0x140cfe9c8: mov rsi, qword ptr [r12 + 0x88]
    rsi = v2058;

    // 0x140cfe9d7: mov r9, qword ptr [r12 + 0xc0]
    r9 = v2390;

    // 0x140cfe9e6: mov rsi, qword ptr [r12 + 0xe8]
    rsi = v2051;

    // 0x140cfe9f5: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2406;

    // 0x140cfea04: mov rsi, qword ptr [r12 + 0x100]
    rsi = v2055;

    // 0x140cfea13: mov rsi, qword ptr [r12 + 0x150]
    rsi = v2403;

    // 0x140cfea22: mov rsi, qword ptr [r12 + 0x158]
    rsi = v2059;

    // 0x140cfea31: mov rsi, qword ptr [r12 + 0x170]
    rsi = v2049;

    // 0x140cfea40: mov rsi, qword ptr [r12 + 0x198]
    rsi = v2729;

    // 0x140cfea69: mov rsi, rcx
    rsi = v2848;

    // 0x140cfea7c: imul r8, rdi
    r8 = v3171;

    // 0x140cfeaa0: mov rdx, rcx
    rdx = v2848;

    // 0x140cfeab3: imul rsi, rdi
    rsi = v3229;

    // 0x140cfeada: mov r9, rsi
    r9 = v3276;

    // 0x140cfeaee: mov rsi, rcx
    rsi = v2848;

    // 0x140cfeb01: imul r8, rdi
    r8 = v3318;

    // 0x140cfeb23: imul r9, r10
    r9 = t1;

    // 0x140cfeb39: mov rsi, qword ptr [rsi + rax]
    rsi = v3361;

    // 0x140cfeb41: mov rax, r13
    rax = v2844;

    // 0x140cfeb44: sub rax, rsi
    rax = t2;

    // 0x140cfeb47: imul rax, rdi
    rax = v3404;

    // 0x140cfeb4b: mov eax, dword ptr [rax + rsi]
    rax = t3;

    // 0x140cfeb4e: mov rdx, qword ptr [r8 + rdx]
    rdx = v3361;

    // 0x140cfeb56: sub r13, rdx
    r13 = t4;

    // 0x140cfeb59: imul r13, rdi
    r13 = v3432;

    // 0x140cfeb62: mov r14d, eax
    r14 = t3;

    // 0x140cfeb65: and r14d, edx
    r14 = t5;

    // 0x140cfeb68: mov esi, eax
    rsi = t3;

    // 0x140cfeb6a: and esi, 0x1830
    rsi = t6;

    // 0x140cfeb70: add esi, esi
    rsi = t7;

    // 0x140cfeb79: lea r12d, [rax + 0x3830]
    r12 = t8;

    // 0x140cfeb80: and r12d, edx
    r12 = t9;

    // 0x140cfeb83: neg esi
    rsi = t10;

    // 0x140cfeb85: lea r11d, [rax + rsi]
    r11 = t11;

    // 0x140cfeb89: add r11d, 0x3830
    r11 = t12;

    // 0x140cfeb90: and r11d, edx
    r11 = t13;

    // 0x140cfeb93: mov esi, eax
    rsi = t3;

    // 0x140cfeb95: shr esi, 0xe
    rsi = t14;

    // 0x140cfeb98: mov r8d, esi
    r8 = t14;

    // 0x140cfeb9b: and r8d, edx
    r8 = t15;

    // 0x140cfeb9e: mov r10d, eax
    r10 = t3;

    // 0x140cfeba1: shr r10d, 0xd
    r10 = t16;

    // 0x140cfeba5: and r10d, 0xcfb
    r10 = t17;

    // 0x140cfebb3: seta r9b
    r9 = t18;

    // 0x140cfebbb: adc si, 0
    rsi = t19;

    // 0x140cfebbf: add esi, 0x267d
    rsi = t20;

    // 0x140cfebc5: mov r14d, esi
    r14 = t20;

    // 0x140cfebc8: sub r14d, r10d
    r14 = t21;

    // 0x140cfebcb: sub r14d, r9d
    r14 = t22;

    // 0x140cfebce: mov r12d, r14d
    r12 = t22;

    // 0x140cfebd1: shl r14d, 0xe
    r14 = t23;

    // 0x140cfebd5: or r14d, r11d
    r14 = t24;

    // 0x140cfebd8: and r12d, edx
    r12 = t25;

    // 0x140cfebdb: and esi, edx
    rsi = t26;

    // 0x140cfebdd: mov edx, eax
    rdx = t3;

    // 0x140cfebdf: shr edx, 0x1c
    rdx = t27;

    // 0x140cfebe2: shr eax, 0x1b
    rax = t28;

    // 0x140cfebe5: and al, 5
    rax = t29;

    // 0x140cfebeb: seta r11b
    r11 = t30;

    // 0x140cfebef: mov r12d, r9d
    r12 = t31;

    // 0x140cfebf2: add r12w, r10w
    r12 = t32;

    // 0x140cfebf6: sete r10b
    r10 = t33;

    // 0x140cfebfa: and r9b, r10b
    r9 = t34;

    // 0x140cfebfd: or r9b, r11b
    r9 = t35;

    // 0x140cfec00: add r9b, al
    r9 = t36;

    // 0x140cfec07: adc dl, 0
    rdx = t37;

    // 0x140cfec0a: sub dl, r9b
    rdx = t38;

    // 0x140cfec0d: add dl, 2
    rdx = t39;

    // 0x140cfec10: movzx eax, dl
    rax = t40;

    // 0x140cfec13: shl eax, 0x1c
    rax = t41;

    // 0x140cfec16: and r14d, 0xfffffff
    r14 = t42;

    // 0x140cfec1d: or r14d, eax
    r14 = t43;

    // 0x140cfec3d: imul rax, rdi
    rax = v3809;

    // 0x140cfec59: mov rdx, r15
    rdx = v2831;

    // 0x140cfec6f: mov r11, qword ptr [rbp - 0xa8]
    r11 = v3063;

    // 0x140cfec84: mov r10, rax
    r10 = v3890;

    // 0x140cfec87: mov r15, rax
    r15 = v3890;

    // 0x140cfec8a: xor r10, r9
    r10 = v3892;

    // 0x140cfec91: mov rcx, r10
    rcx = v3905;

    // 0x140cfec98: mov rdi, r10
    rdi = v3905;

    // 0x140cfecc0: mov r9, r15
    r9 = v3896;

    // 0x140cfecc3: xor r9, r8
    r9 = v3955;

    // 0x140cfecca: mov rcx, r9
    rcx = v3966;

    // 0x140cfecd1: mov r10, r9
    r10 = v3966;

    // 0x140cfece5: mov r12, r10
    r12 = v4002;

    // 0x140cfecff: mov r9, r15
    r9 = v3896;

    // 0x140cfed06: xor r9, rdi
    r9 = v4024;

    // 0x140cfed0d: mov rcx, r9
    rcx = v4046;

    // 0x140cfed14: mov r10, r9
    r10 = v4046;

    // 0x140cfed3b: or rcx, r8
    rcx = v4017;

    // 0x140cfed4c: mov r9, r15
    r9 = v3896;

    // 0x140cfed4f: xor r9, r8
    r9 = v4129;

    // 0x140cfed56: mov rcx, r9
    rcx = v4140;

    // 0x140cfed5d: mov r10, r9
    r10 = v4140;

    // 0x140cfed67: mov rcx, qword ptr [rbp - 0x20]
    rcx = v3419;

    // 0x140cfed98: imul rax, rcx
    rax = v3936;

    // 0x140cfedc3: mov r8, rdi
    r8 = v4271;

    // 0x140cfee01: imul rcx, r8
    rcx = v4324;

    // 0x140cfee2a: add rsi, rax
    rsi = v4389;

    // 0x140cfee34: sub rdx, rax
    rdx = v4397;

    // 0x140cfee40: mov rdx, r11
    rdx = v3888;

    // 0x140cfee43: mov r13, r11
    r13 = v3888;

    // 0x140cfee49: mov r8, qword ptr [rbp - 0x98]
    r8 = v3076;

    // 0x140cfee50: mov r9, r8
    r9 = v4460;

    // 0x140cfee53: and r9, rdi
    r9 = t44;

    // 0x140cfee56: mov rcx, r11
    rcx = v3888;

    // 0x140cfee60: shr r8, 0x16
    r8 = t45;

    // 0x140cfee64: and r8, rdi
    r8 = t46;

    // 0x140cfee6f: mov r10, r9
    r10 = v4464;

    // 0x140cfee7a: mov rdi, r10
    rdi = v4518;

    // 0x140cfee81: add rdi, r9
    rdi = v4514;

    // 0x140cfee84: mov rsi, r8
    rsi = v4494;

    // 0x140cfee8b: mov rax, rsi
    rax = v4541;

    // 0x140cfee92: add rax, rdi
    rax = v4531;

    // 0x140cfeeac: mov rdi, rax
    rdi = v4554;

    // 0x140cfeeaf: mov rbx, qword ptr [rbp - 0x38]
    rbx = v3011;

    // 0x140cfeeb3: lea r11, [rax + rbx]
    r11 = v4591;

    // 0x140cfeeb9: add rax, rax
    rax = v4595;

    // 0x140cfeebc: mov r12, r11
    r12 = v4593;

    // 0x140cfeebf: sub r11, rax
    r11 = v4593;

    // 0x140cfeec6: mov rcx, qword ptr [rbp - 0x98]
    rcx = v3076;

    // 0x140cfeecd: shr rcx, 0x2c
    rcx = t47;

    // 0x140cfeed5: mov rax, qword ptr [rbp - 0x18]
    rax = v4428;

    // 0x140cfef04: and r12, rax
    r12 = t48;

    // 0x140cfef0b: mov r12, rbx
    r12 = v4591;

    // 0x140cfef0e: mov rax, rbx
    rax = v4591;

    // 0x140cfef11: shr rax, 0x21
    rax = t49;

    // 0x140cfef19: mov rax, r14
    rax = v4582;

    // 0x140cfef2e: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v4564;

    // 0x140cfef45: mov r13, qword ptr [rbp - 0x78]
    r13 = v3276;

    // 0x140cfef49: mov rbx, qword ptr [rbp - 0x70]
    rbx = v3840;

    // 0x140cfef6d: mov rax, r12
    rax = v4701;

    // 0x140cfef70: shr rax, 0x20
    rax = t50;

    // 0x140cfef7a: mov rax, qword ptr [rbp - 0x40]
    rax = v4683;

    // 0x140cfef82: mov rbx, qword ptr [rbp - 0x20]
    rbx = v4725;

    // 0x140cfef86: adc ebx, dword ptr [rbp - 0x48]
    rbx = t51;

    // 0x140cfef89: add ebx, ecx
    rbx = t51;

    // 0x140cfef95: and r11, rcx
    r11 = t52;

    // 0x140cfef9b: sbb ebx, r14d
    rbx = t53;

    // 0x140cfef9e: shl rbx, 0x21
    rbx = t54;

    // 0x140cfefa2: or rbx, r11
    rbx = t55;

    // 0x140cfefbd: lea rcx, [rax + rbx]
    rcx = t56;

    // 0x140cfefc1: add rax, qword ptr [rbp - 0x28]
    rax = t57;

    // 0x140cfefc5: mov r12, qword ptr [rbp - 0x50]
    r12 = v4271;

    // 0x140cfefc9: imul rcx, r12
    rcx = v4985;

    // 0x140cfefcd: sub rax, rcx
    rax = t58;

    // 0x140cfefd0: add rcx, r15
    rcx = t59;

    // 0x140cfefdd: add rdx, rcx
    rdx = t60;

    // 0x140cfefe0: mov r11, qword ptr [rbp - 0x10]
    r11 = v2923;

    // 0x140cfefe8: add rdx, rax
    rdx = v5019;

    // 0x140cfeff9: mov rsi, qword ptr [rbp - 0x68]
    rsi = v3896;

    // 0x140cfeffd: xor rsi, rax
    rsi = v5052;

    // 0x140cff004: mov rcx, rsi
    rcx = v5063;

    // 0x140cff00b: mov rdx, rsi
    rdx = v5063;

    // 0x140cff02a: mov r10, qword ptr [rbp - 0x88]
    r10 = v3102;

    // 0x140cff031: mov r8, r10
    r8 = v5112;

    // 0x140cff034: xor r8, rsi
    r8 = t61;

    // 0x140cff037: imul r8, rsi
    r8 = t62;

    // 0x140cff03b: mov rcx, r8
    rcx = v5123;

    // 0x140cff03e: shr rcx, 0x3c
    rcx = t63;

    // 0x140cff042: mov rdi, r8
    rdi = v5123;

    // 0x140cff045: shr rdi, 0x20
    rdi = t64;

    // 0x140cff049: shr rdi, cl
    rdi = t65;

    // 0x140cff059: xor rdi, r8
    rdi = t66;

    // 0x140cff05c: imul rdi, rsi
    rdi = t67;

    // 0x140cff06a: mov r8, r10
    r8 = v5112;

    // 0x140cff06d: xor r8, rsi
    r8 = t68;

    // 0x140cff070: imul r8, rsi
    r8 = t69;

    // 0x140cff074: mov rcx, r8
    rcx = v5184;

    // 0x140cff077: shr rcx, 0x3c
    rcx = t70;

    // 0x140cff07b: mov rdx, r8
    rdx = v5184;

    // 0x140cff07e: shr rdx, 0x20
    rdx = t71;

    // 0x140cff082: shr rdx, cl
    rdx = t72;

    // 0x140cff085: xor rdx, r8
    rdx = t73;

    // 0x140cff088: imul rdx, rsi
    rdx = t74;

    // 0x140cff08c: xor rdi, rdx
    rdi = t75;

    // 0x140cff099: xor rsi, rdi
    rsi = t76;

    // 0x140cff0a6: mov r8, r10
    r8 = v5112;

    // 0x140cff0a9: xor r8, rdi
    r8 = t77;

    // 0x140cff0ac: imul r8, rdi
    r8 = t78;

    // 0x140cff0b0: mov rcx, r8
    rcx = v5251;

    // 0x140cff0b3: shr rcx, 0x3c
    rcx = t79;

    // 0x140cff0b7: mov r9, r8
    r9 = v5251;

    // 0x140cff0ba: shr r9, 0x20
    r9 = t80;

    // 0x140cff0be: shr r9, cl
    r9 = t81;

    // 0x140cff0c1: xor r9, r8
    r9 = t82;

    // 0x140cff0c4: imul r9, rdi
    r9 = t83;

    // 0x140cff0c8: xor r9, rdx
    r9 = t84;

    // 0x140cff0d5: xor rcx, r9
    rcx = t85;

    // 0x140cff0d8: imul rax, qword ptr [rbp - 0x90]
    rax = v5154;

    // 0x140cff0e0: mov rdi, qword ptr [rbp - 0x30]
    rdi = v2833;

    // 0x140cff0ef: mov r14, rdi
    r14 = v5311;

    // 0x140cff0f2: mov r15, r12
    r15 = v4995;

    // 0x140cff109: imul rdi, r8
    rdi = v5352;

    // 0x140cff10d: or rcx, rsi
    rcx = t86;

    // 0x140cff110: sete bl
    rbx = t87;

    // 0x140cff11d: mov r8, r10
    r8 = v5112;

    // 0x140cff120: xor r8, rsi
    r8 = t88;

    // 0x140cff123: imul r8, rsi
    r8 = t89;

    // 0x140cff127: mov rcx, r8
    rcx = v5384;

    // 0x140cff12a: shr rcx, 0x3c
    rcx = t90;

    // 0x140cff12e: mov r9, r8
    r9 = v5384;

    // 0x140cff131: shr r9, 0x20
    r9 = t91;

    // 0x140cff135: shr r9, cl
    r9 = t92;

    // 0x140cff138: xor r9, r8
    r9 = t93;

    // 0x140cff13b: imul r9, rsi
    r9 = t94;

    // 0x140cff13f: mov r8, r12
    r8 = v4995;

    // 0x140cff142: and r8b, bl
    r8 = t95;

    // 0x140cff145: xor r9, rdx
    r9 = t96;

    // 0x140cff15a: sete sil
    rsi = t97;

    // 0x140cff15e: movzx ecx, r8b
    rcx = t98;

    // 0x140cff162: and esi, ecx
    rsi = t99;

    // 0x140cff164: mov rbx, rsi
    rbx = v5459;

    // 0x140cff175: mov r9, r10
    r9 = v5112;

    // 0x140cff178: xor r9, rsi
    r9 = t100;

    // 0x140cff17b: imul r9, rsi
    r9 = t101;

    // 0x140cff17f: mov rcx, r9
    rcx = v5490;

    // 0x140cff182: shr rcx, 0x3c
    rcx = t102;

    // 0x140cff186: mov r8, r9
    r8 = v5490;

    // 0x140cff189: shr r8, 0x20
    r8 = t103;

    // 0x140cff18d: shr r8, cl
    r8 = t104;

    // 0x140cff190: xor r8, r9
    r8 = t105;

    // 0x140cff193: imul r8, rsi
    r8 = t106;

    // 0x140cff197: xor r8, rdx
    r8 = t107;

    // 0x140cff1a4: mov rax, r8
    rax = v5530;

    // 0x140cff1a7: sub rax, rdi
    rax = t108;

    // 0x140cff1b4: add rsi, rax
    rsi = t109;

    // 0x140cff1c1: mov r15, qword ptr [rbp - 0x80]
    r15 = v3389;

    // 0x140cff1c5: mov r8, r15
    r8 = v5578;

    // 0x140cff1c8: xor r8, rax
    r8 = t110;

    // 0x140cff1cb: imul r8, rax
    r8 = t111;

    // 0x140cff1cf: mov rcx, r8
    rcx = v5589;

    // 0x140cff1d2: shr rcx, 0x3c
    rcx = t112;

    // 0x140cff1d6: mov rdx, r8
    rdx = v5589;

    // 0x140cff1d9: shr rdx, 0x20
    rdx = t113;

    // 0x140cff1dd: shr rdx, cl
    rdx = t114;

    // 0x140cff1e0: imul rsi, rbx
    rsi = t115;

    // 0x140cff1e4: add rsi, rdi
    rsi = t116;

    // 0x140cff1e7: xor rdx, r8
    rdx = t117;

    // 0x140cff1ea: imul rdx, rax
    rdx = t118;

    // 0x140cff1f8: mov r8, r15
    r8 = v5578;

    // 0x140cff1fb: xor r8, rdi
    r8 = t119;

    // 0x140cff1fe: imul r8, rdi
    r8 = t120;

    // 0x140cff202: mov rcx, r8
    rcx = v5652;

    // 0x140cff205: shr rcx, 0x3c
    rcx = t121;

    // 0x140cff209: mov rax, r8
    rax = v5652;

    // 0x140cff20c: shr rax, 0x20
    rax = t122;

    // 0x140cff210: shr rax, cl
    rax = t123;

    // 0x140cff213: xor rax, r8
    rax = t124;

    // 0x140cff216: imul rax, rdi
    rax = t125;

    // 0x140cff21a: xor rax, rdx
    rax = t126;

    // 0x140cff227: mov r8, r15
    r8 = v5578;

    // 0x140cff22a: xor r8, rdi
    r8 = t127;

    // 0x140cff22d: imul r8, rdi
    r8 = t128;

    // 0x140cff231: mov rcx, r8
    rcx = v5710;

    // 0x140cff234: shr rcx, 0x3c
    rcx = t129;

    // 0x140cff238: mov r9, r8
    r9 = v5710;

    // 0x140cff23b: shr r9, 0x20
    r9 = t130;

    // 0x140cff23f: shr r9, cl
    r9 = t131;

    // 0x140cff24c: xor rcx, rax
    rcx = t132;

    // 0x140cff24f: mov r10, rcx
    r10 = v5741;

    // 0x140cff256: xor r9, r8
    r9 = t133;

    // 0x140cff259: imul r9, rdi
    r9 = t134;

    // 0x140cff25d: xor r9, rdx
    r9 = t135;

    // 0x140cff26a: xor r8, r9
    r8 = t136;

    // 0x140cff277: mov rax, rsi
    rax = v5622;

    // 0x140cff27a: neg rax
    rax = t137;

    // 0x140cff284: mov r14, rax
    r14 = v5810;

    // 0x140cff28b: mov rcx, r10
    rcx = v5748;

    // 0x140cff28e: or rcx, r8
    rcx = t138;

    // 0x140cff291: sete bl
    rbx = t139;

    // 0x140cff29e: mov r9, r15
    r9 = v5578;

    // 0x140cff2a1: xor r9, r8
    r9 = t140;

    // 0x140cff2a4: imul r9, r8
    r9 = t141;

    // 0x140cff2a8: mov rcx, r9
    rcx = v5859;

    // 0x140cff2ab: shr rcx, 0x3c
    rcx = t142;

    // 0x140cff2af: mov r10, r9
    r10 = v5859;

    // 0x140cff2b2: shr r10, 0x20
    r10 = t143;

    // 0x140cff2b6: shr r10, cl
    r10 = t144;

    // 0x140cff2b9: and bl, r11b
    rbx = t145;

    // 0x140cff2bc: xor r10, r9
    r10 = t146;

    // 0x140cff2bf: imul r10, r8
    r10 = t147;

    // 0x140cff2c3: xor r10, rdx
    r10 = t148;

    // 0x140cff2d2: xor rcx, r10
    rcx = t149;

    // 0x140cff2d9: sete dil
    rdi = t150;

    // 0x140cff2dd: mov r11, rdi
    r11 = v5940;

    // 0x140cff2ea: mov r9, r15
    r9 = v5578;

    // 0x140cff2ed: xor r9, r8
    r9 = t151;

    // 0x140cff2f0: imul r9, r8
    r9 = t152;

    // 0x140cff2f4: mov rcx, r9
    rcx = v5955;

    // 0x140cff2f7: shr rcx, 0x3c
    rcx = t153;

    // 0x140cff2fb: mov r10, r9
    r10 = v5955;

    // 0x140cff2fe: shr r10, 0x20
    r10 = t154;

    // 0x140cff302: shr r10, cl
    r10 = t155;

    // 0x140cff30f: xor r10, r9
    r10 = t156;

    // 0x140cff312: imul r10, r8
    r10 = t157;

    // 0x140cff316: xor r10, rdx
    r10 = t158;

    // 0x140cff31d: mov rcx, r10
    rcx = v6015;

    // 0x140cff320: sub rcx, rsi
    rcx = t159;

    // 0x140cff323: sub rcx, r14
    rcx = v6035;

    // 0x140cff330: add rdi, rcx
    rdi = t160;

    // 0x140cff33f: sub rax, rcx
    rax = v5810;

    // 0x140cff34c: mov r13, qword ptr [rbp - 0xa0]
    r13 = v3115;

    // 0x140cff353: mov r15, r13
    r15 = v6088;

    // 0x140cff356: xor r15, rbx
    r15 = t161;

    // 0x140cff359: imul r15, rbx
    r15 = t162;

    // 0x140cff35d: mov rcx, r15
    rcx = v6099;

    // 0x140cff360: shr rcx, 0x3c
    rcx = t163;

    // 0x140cff364: mov r8, r15
    r8 = v6099;

    // 0x140cff367: shr r8, 0x20
    r8 = t164;

    // 0x140cff36b: shr r8, cl
    r8 = t165;

    // 0x140cff378: add r11, rax
    r11 = t166;

    // 0x140cff37b: xor r8, r15
    r8 = t167;

    // 0x140cff37e: imul r8, rbx
    r8 = t168;

    // 0x140cff38c: mov r15, r13
    r15 = v6088;

    // 0x140cff38f: xor r15, rbx
    r15 = t169;

    // 0x140cff392: imul r15, rbx
    r15 = t170;

    // 0x140cff396: mov rcx, r15
    rcx = v6160;

    // 0x140cff399: shr rcx, 0x3c
    rcx = t171;

    // 0x140cff39d: mov rax, r15
    rax = v6160;

    // 0x140cff3a0: shr rax, 0x20
    rax = t172;

    // 0x140cff3a4: shr rax, cl
    rax = t173;

    // 0x140cff3a7: xor rax, r15
    rax = t174;

    // 0x140cff3aa: imul rax, rbx
    rax = t175;

    // 0x140cff3ae: xor r8, rax
    r8 = t176;

    // 0x140cff3bb: mov r15, r13
    r15 = v6088;

    // 0x140cff3be: mov r12, r13
    r12 = v6088;

    // 0x140cff3c1: xor r15, rbx
    r15 = t177;

    // 0x140cff3c4: imul r15, rbx
    r15 = t178;

    // 0x140cff3c8: mov rcx, r15
    rcx = v6220;

    // 0x140cff3cb: shr rcx, 0x3c
    rcx = t179;

    // 0x140cff3cf: mov r13, r15
    r13 = v6220;

    // 0x140cff3d2: shr r13, 0x20
    r13 = t180;

    // 0x140cff3d6: shr r13, cl
    r13 = t181;

    // 0x140cff3e3: xor rcx, r8
    rcx = t182;

    // 0x140cff3e6: xor r13, r15
    r13 = t183;

    // 0x140cff3e9: imul r13, rbx
    r13 = t184;

    // 0x140cff3ed: xor r13, rax
    r13 = t185;

    // 0x140cff3fa: xor r8, r13
    r8 = t186;

    // 0x140cff3fd: mov rdx, qword ptr [rbp - 0x30]
    rdx = v2833;

    // 0x140cff403: mov r10, qword ptr [rbp - 0xb0]
    r10 = v2893;

    // 0x140cff418: or r8, rcx
    r8 = t187;

    // 0x140cff41b: sete bl
    rbx = t188;

    // 0x140cff428: mov r15, r12
    r15 = v6211;

    // 0x140cff42b: mov rdx, r12
    rdx = v6211;

    // 0x140cff42e: xor r15, r8
    r15 = t189;

    // 0x140cff431: imul r15, r8
    r15 = t190;

    // 0x140cff435: mov rcx, r15
    rcx = v6337;

    // 0x140cff438: shr rcx, 0x3c
    rcx = t191;

    // 0x140cff43c: mov r13, r15
    r13 = v6337;

    // 0x140cff43f: shr r13, 0x20
    r13 = t192;

    // 0x140cff443: shr r13, cl
    r13 = t193;

    // 0x140cff446: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v4409;

    // 0x140cff44d: mov r12, qword ptr [rbp - 0x18]
    r12 = v4639;

    // 0x140cff451: mov r9, qword ptr [rbp - 0x58]
    r9 = v5033;

    // 0x140cff45c: xor r13, r15
    r13 = t194;

    // 0x140cff45f: imul r13, r8
    r13 = t195;

    // 0x140cff463: xor r13, rax
    r13 = t196;

    // 0x140cff476: sete r10b
    r10 = t197;

    // 0x140cff48a: xor rdx, r8
    rdx = t198;

    // 0x140cff48d: imul rdx, r8
    rdx = t199;

    // 0x140cff491: mov rcx, rdx
    rcx = v6445;

    // 0x140cff494: shr rcx, 0x3c
    rcx = t200;

    // 0x140cff498: mov r15, rdx
    r15 = v6445;

    // 0x140cff49b: shr r15, 0x20
    r15 = t201;

    // 0x140cff49f: shr r15, cl
    r15 = t202;

    // 0x140cff4a2: xor r15, rdx
    r15 = t203;

    // 0x140cff4a5: imul r15, r8
    r15 = t204;

    // 0x140cff4a9: xor r15, rax
    r15 = t205;

    // 0x140cff4ac: sub r15, rsi
    r15 = t206;

    // 0x140cff4af: sub r15, r14
    r15 = v6492;

    // 0x140cff4b2: sub r15, rdi
    r15 = v6500;

    // 0x140cff4b5: sub r15, r11
    r15 = v6508;

    // 0x140cff4c2: add rax, r15
    rax = t207;

    // 0x140cff4c5: add rsi, qword ptr [rbp - 0xc8]
    rsi = t208;

    // 0x140cff4cc: add rsi, qword ptr [rbp - 0x40]
    rsi = v6534;

    // 0x140cff4d0: add rsi, r11
    rsi = v6542;

    // 0x140cff4dd: add rcx, rsi
    rcx = t209;

    // 0x140cff4e4: add rcx, rax
    rcx = v6560;

    // 0x140cff4f5: mov rbx, qword ptr [rbp - 0xb8]
    rbx = v3024;

    // 0x140cff4fc: and rax, rbx
    rax = t210;

    // 0x140cff4ff: add rax, rax
    rax = t211;

    // 0x140cff50c: lea rdx, [rbx + rdi]
    rdx = t212;

    // 0x140cff510: mov r11, rdx
    r11 = v6612;

    // 0x140cff513: sub rdx, rax
    rdx = t213;

    // 0x140cff520: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v2818;

    // 0x140cff527: imul r9, rcx
    r9 = t214;

    // 0x140cff535: mov rax, rcx
    rax = v6626;

    // 0x140cff538: mov r15, rcx
    r15 = v6626;

    // 0x140cff53b: imul rax, r8
    rax = t215;

    // 0x140cff53f: mov r13, qword ptr [rbp - 0x30]
    r13 = v2833;

    // 0x140cff556: and r11, r14
    r11 = t216;

    // 0x140cff559: mov rsi, rbx
    rsi = v6593;

    // 0x140cff55c: shr rsi, 0x29
    rsi = t217;

    // 0x140cff560: shr rbx, 0x28
    rbx = t218;

    // 0x140cff564: and ebx, 0x7b4c15
    rbx = t219;

    // 0x140cff56d: adc esi, 0
    rsi = t220;

    // 0x140cff570: and rdx, r14
    rdx = t221;

    // 0x140cff576: sbb esi, ebx
    rsi = t222;

    // 0x140cff578: add esi, 0x7da60a
    rsi = t223;

    // 0x140cff57e: shl rsi, 0x29
    rsi = t224;

    // 0x140cff582: or rsi, rdx
    rsi = t225;

    // 0x140cff585: shr rsi, cl
    rsi = t226;

    // 0x140cff588: add rsi, rax
    rsi = t227;

    // 0x140cff58b: mov rbx, qword ptr [rbp - 0x90]
    rbx = v4210;

    // 0x140cff592: imul rsi, rbx
    rsi = v6765;

    // 0x140cff5a3: mov rdx, r13
    rdx = v6642;

    // 0x140cff5b3: add rax, rcx
    rax = v6638;

    // 0x140cff5b6: sub rax, rsi
    rax = t228;

    // 0x140cff5b9: imul rax, qword ptr [rbp - 0x28]
    rax = v6808;

    // 0x140cff5be: add rax, rsi
    rax = t229;

    // 0x140cff5c4: imul r8, r15
    r8 = t230;

    // 0x140cff5d2: imul rdi, r15
    rdi = t231;

    // 0x140cff5e0: imul rsi, r15
    rsi = t232;

    // 0x140cff5e4: add r9, rax
    r9 = t233;

    // 0x140cff5e7: sub r8, rax
    r8 = t234;

    // 0x140cff5ea: sub rdi, rax
    rdi = t235;

    // 0x140cff5ed: sub rsi, rax
    rsi = t236;

    // 0x140cff5f0: mov rax, r8
    rax = v6859;

    // 0x140cff5f3: mov r13, qword ptr [rbp - 0x38]
    r13 = v5459;

    // 0x140cff5f7: imul rax, r13
    rax = t237;

    // 0x140cff5fb: sub rdi, rax
    rdi = t238;

    // 0x140cff5fe: mov r12, qword ptr [rbp - 0x50]
    r12 = v5818;

    // 0x140cff606: sub rsi, rax
    rsi = t239;

    // 0x140cff609: add rax, rdi
    rax = v6887;

    // 0x140cff60c: sub rsi, rdi
    rsi = v6905;

    // 0x140cff60f: or r10, qword ptr [rbp - 0x48]
    r10 = v6298;

    // 0x140cff613: add r9, rax
    r9 = t240;

    // 0x140cff616: sub r8, rax
    r8 = t241;

    // 0x140cff61e: add r9, rsi
    r9 = v6936;

    // 0x140cff621: sub r8, rsi
    r8 = v6944;

    // 0x140cff628: add r8, r9
    r8 = v6956;

    // 0x140cff638: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v2998;

    // 0x140cff63f: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v2831;

    // 0x140cff646: sub rsi, rdx
    rsi = t242;

    // 0x140cff649: add rsi, rax
    rsi = t243;

    // 0x140cff656: add r11, rsi
    r11 = t244;

    // 0x140cff659: imul r11, rbx
    r11 = v7015;

    // 0x140cff667: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v3050;

    // 0x140cff66e: imul rax, rsi
    rax = t245;

    // 0x140cff672: sub rsi, r14
    rsi = t246;

    // 0x140cff67f: add rsi, rdi
    rsi = t247;

    // 0x140cff694: or r9, r13
    r9 = v6885;

    // 0x140cff697: mov rdi, r9
    rdi = v7073;

    // 0x140cff69a: imul rdi, rsi
    rdi = t248;

    // 0x140cff69e: sub rax, rdi
    rax = t249;

    // 0x140cff6a1: sub rsi, rdi
    rsi = t250;

    // 0x140cff6a4: add rdi, rcx
    rdi = v7082;

    // 0x140cff6a7: sub rcx, rdx
    rcx = t251;

    // 0x140cff6aa: sub rcx, r11
    rcx = t252;

    // 0x140cff6ad: imul rcx, qword ptr [rbp - 0x28]
    rcx = v7118;

    // 0x140cff6b2: add rcx, r11
    rcx = t253;

    // 0x140cff6b5: mov r11, rcx
    r11 = v7130;

    // 0x140cff6b8: neg r11
    r11 = t254;

    // 0x140cff6bb: mov r15, r11
    r15 = v7140;

    // 0x140cff6be: imul r15, r13
    r15 = t255;

    // 0x140cff6c2: sub r11, rdx
    r11 = t256;

    // 0x140cff6c5: sub r11, r15
    r11 = t257;

    // 0x140cff6d2: add r13, r11
    r13 = t258;

    // 0x140cff6e3: imul r11, rdx
    r11 = t259;

    // 0x140cff6e7: sub r11, rcx
    r11 = t260;

    // 0x140cff6ea: sub r11, r15
    r11 = t261;

    // 0x140cff6ed: add r15, r13
    r15 = v7150;

    // 0x140cff6f0: sub r11, r13
    r11 = v7198;

    // 0x140cff6f3: lea r13, [rcx + rdx]
    r13 = t262;

    // 0x140cff6f7: add r13, r15
    r13 = t263;

    // 0x140cff6fa: add rcx, r15
    rcx = t264;

    // 0x140cff6fd: mov r15, qword ptr [rbp - 0x10]
    r15 = v5986;

    // 0x140cff705: add r13, r11
    r13 = v7224;

    // 0x140cff708: add rcx, r11
    rcx = v7232;

    // 0x140cff70b: neg rcx
    rcx = t265;

    // 0x140cff712: add rcx, r13
    rcx = v7246;

    // 0x140cff715: sub rax, r14
    rax = t266;

    // 0x140cff722: add rax, rdx
    rax = t267;

    // 0x140cff725: mov rdx, r15
    rdx = v7240;

    // 0x140cff728: or rdx, r12
    rdx = v6899;

    // 0x140cff72f: sub rsi, rax
    rsi = v7094;

    // 0x140cff732: add rdi, rax
    rdi = v7102;

    // 0x140cff739: add rdi, rsi
    rdi = v7321;

    // 0x140cff73c: or r9, r12
    r9 = v7073;

    // 0x140cff749: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v3063;

    // 0x140cff754: mov rdx, qword ptr [rbp - 0x20]
    rdx = v4949;

    // 0x140cff758: sub rsi, rdx
    rsi = t268;

    // 0x140cff75b: imul r9, rsi
    r9 = t269;

    // 0x140cff75f: sub rax, rdx
    rax = t268;

    // 0x140cff762: add rdx, r9
    rdx = t270;

    // 0x140cff765: sub rax, r9
    rax = t271;

    // 0x140cff768: sub rsi, r9
    rsi = t272;

    // 0x140cff76f: add rdx, rax
    rdx = v7378;

    // 0x140cff772: sub rsi, rax
    rsi = v7394;

    // 0x140cff779: add rsi, rdx
    rsi = v7406;

    // 0x140cff77c: mov r13, qword ptr [rbp - 0x108]
    r13 = v3128;

    // 0x140cff783: mov rax, qword ptr [rbp - 0x98]
    rax = v3076;

    // 0x140cff78a: sub r13, rax
    r13 = t273;

    // 0x140cff791: add r13, rax
    r13 = v7436;

    // 0x140cff794: mov rax, qword ptr [rbp - 0x60]
    rax = v5922;

    // 0x140cff798: or rax, qword ptr [rbp - 0x68]
    rax = t274;

    // 0x140cff79c: mov dl, byte ptr [rbp - 2]
    rdx = t275;

    // 0x140cff7a1: or rax, qword ptr [rbp - 0x70]
    rax = t276;

    // 0x140cff7a5: setne al
    rax = t277;

    // 0x140cff7a8: or al, dl
    rax = t278;

    // 0x140cff7aa: and al, bl
    rax = t279;

    // 0x140cff7ac: movzx eax, al
    rax = t280;

    // 0x140cff7af: or rax, r10
    rax = v7501;

    // 0x140cff7bc: imul rdx, rax
    rdx = t281;

    // 0x140cff7ca: add rax, rdx
    rax = t282;

    // 0x140cff7cd: imul rax, qword ptr [rbp - 0x110]
    rax = t283;

    // 0x140cff7d5: mov r9, qword ptr [rbp - 0xb8]
    r9 = v3024;

    // 0x140cff7dc: mov edx, r9d
    rdx = t284;

    // 0x140cff7df: and r9d, 0xbb6a449c
    r9 = t285;

    // 0x140cff7e6: add r9, r9
    r9 = t286;

    // 0x140cff7e9: sub rdx, r9
    rdx = t287;

    // 0x140cff7f2: add r9, rdx
    r9 = t288;

    // 0x140cff7ff: add r11, r9
    r11 = t289;

    // 0x140cff807: or r11, rbx
    r11 = t290;

    // 0x140cff80a: mov rdx, r9
    rdx = v7561;

    // 0x140cff80d: sub rdx, r11
    rdx = t291;

    // 0x140cff810: mov r11, r9
    r11 = v7561;

    // 0x140cff81d: and r11, r14
    r11 = t292;

    // 0x140cff826: mov r9, qword ptr [rbp - 0x100]
    r9 = v2673;

    // 0x140cff82d: mov rbx, qword ptr [rbp - 0x18]
    rbx = v6572;

    // 0x140cff851: setb r15b
    r15 = t293;

    // 0x140cff855: and rdx, r14
    rdx = t294;

    // 0x140cff85b: sbb r15d, 0
    r15 = t295;

    // 0x140cff866: shl r15, 0x29
    r15 = t296;

    // 0x140cff86a: mov r11, qword ptr [rbp - 0xa0]
    r11 = v3115;

    // 0x140cff871: sub rdx, r11
    rdx = t297;

    // 0x140cff874: add rdx, r15
    rdx = t298;

    // 0x140cff877: mov r15, qword ptr [rbp - 0x90]
    r15 = v4210;

    // 0x140cff87e: imul rdx, r15
    rdx = v7748;

    // 0x140cff88c: mov rdi, qword ptr [rbp - 0x30]
    rdi = v2833;

    // 0x140cff893: lea rcx, [r11 + rdx]
    rcx = t299;

    // 0x140cff897: sub rsi, rcx
    rsi = t300;

    // 0x140cff8a4: add rax, rsi
    rax = t301;

    // 0x140cff8b4: mov r14, qword ptr [rbp - 0x28]
    r14 = v5332;

    // 0x140cff8b8: imul rax, r14
    rax = v7785;

    // 0x140cff8bc: add rdx, rax
    rdx = t302;

    // 0x140cff8bf: mov rdi, rdx
    rdi = v7808;

    // 0x140cff8c2: neg rdi
    rdi = t303;

    // 0x140cff8c5: mov r8, rdi
    r8 = v7818;

    // 0x140cff8c8: sub rdi, r11
    rdi = t304;

    // 0x140cff8cb: add rdi, rsi
    rdi = t305;

    // 0x140cff8ce: mov r13, qword ptr [rbp - 0x38]
    r13 = v5459;

    // 0x140cff8d2: imul r8, r13
    r8 = t306;

    // 0x140cff8d6: sub rdi, r8
    rdi = t307;

    // 0x140cff8e3: add rsi, rdi
    rsi = t308;

    // 0x140cff8f0: imul rdi, r11
    rdi = t309;

    // 0x140cff8f8: sub rdi, rdx
    rdi = t310;

    // 0x140cff8fb: sub rdi, r8
    rdi = t311;

    // 0x140cff8fe: sub rdi, rsi
    rdi = v7886;

    // 0x140cff901: add rsi, r8
    rsi = v7846;

    // 0x140cff904: add rax, rcx
    rax = t312;

    // 0x140cff907: add rdx, rsi
    rdx = t313;

    // 0x140cff90a: add rax, rsi
    rax = t314;

    // 0x140cff90d: mov r8, qword ptr [rbp - 0x10]
    r8 = v5986;

    // 0x140cff915: add rdx, rdi
    rdx = v7918;

    // 0x140cff918: add rax, rdi
    rax = v7926;

    // 0x140cff91b: neg rdx
    rdx = t315;

    // 0x140cff922: add rax, rdx
    rax = v7948;

    // 0x140cff936: add rax, qword ptr [rbp - 0x88]
    rax = t316;

    // 0x140cff93d: imul rax, r13
    rax = t317;

    // 0x140cff94b: sub rcx, rax
    rcx = t318;

    // 0x140cff952: mov rdx, qword ptr [rbp - 0x80]
    rdx = v6015;

    // 0x140cff956: sub rdx, rax
    rdx = t319;

    // 0x140cff959: sub rdx, rcx
    rdx = v8017;

    // 0x140cff95c: mov rsi, rdx
    rsi = v8025;

    // 0x140cff969: add rdx, rsi
    rdx = t320;

    // 0x140cff96c: add rax, qword ptr [rbp - 0xc8]
    rax = t321;

    // 0x140cff977: add rax, rcx
    rax = v8045;

    // 0x140cff984: add rcx, rax
    rcx = t322;

    // 0x140cff987: add rcx, rdx
    rcx = v8067;

    // 0x140cff99b: imul rax, r15
    rax = v8094;

    // 0x140cff9a9: imul rsi, r15
    rsi = v8100;

    // 0x140cff9ba: imul rcx, r14
    rcx = v8108;

    // 0x140cff9cf: imul rdi, r13
    rdi = t323;

    // 0x140cff9d3: sub rsi, rdi
    rsi = t324;

    // 0x140cff9da: sub rsi, r12
    rsi = v8136;

    // 0x140cff9dd: add rdx, rsi
    rdx = t325;

    // 0x140cff9e4: sub rsi, rdx
    rsi = v8148;

    // 0x140cff9f1: add r8, rsi
    r8 = t326;

    // 0x140cffa02: add rax, rdi
    rax = t327;

    // 0x140cffa05: add rax, r12
    rax = v8206;

    // 0x140cffa08: add rax, rdx
    rax = v8214;

    // 0x140cffa0b: add rax, r8
    rax = v8222;

    // 0x140cffa18: add rcx, rax
    rcx = t328;

    // 0x140cffa1b: add rcx, rbx
    rcx = t329;

    // 0x140cffa1e: mov r12, r9
    r12 = v7624;

    // 0x140cffa28: pop rbp
    rbp = v2057;

    // 0x14044a7fd: mov rsp, r12
    rsp = v8256;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6976;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7274;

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
    r9 = v7333;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7426;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7450;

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
    rbx = v7526;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7968;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14044a80d: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t330;
    *(uint8_t*)0x7fff001fee4e = t331;
    *(uint8_t*)0x7fff001fee4d = t332;
    *(uint8_t*)0x7fff001fee4c = t333;
    *(uint8_t*)0x7fff001fee4b = t334;
    *(uint8_t*)0x7fff001fee4a = t335;
    *(uint8_t*)0x7fff001fee49 = t336;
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
    *(uint8_t*)0x7fff001fee77 = t337;
    *(uint8_t*)0x7fff001fee76 = t338;
    *(uint8_t*)0x7fff001fee75 = t339;
    *(uint8_t*)0x7fff001fee74 = t340;
    *(uint8_t*)0x7fff001fee73 = t341;
    *(uint8_t*)0x7fff001fee72 = t342;
    *(uint8_t*)0x7fff001fee71 = t343;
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
    *(uint8_t*)0x7fff001fee97 = t344;
    *(uint8_t*)0x7fff001fee96 = t345;
    *(uint8_t*)0x7fff001fee95 = t346;
    *(uint8_t*)0x7fff001fee94 = t347;
    *(uint8_t*)0x7fff001fee93 = t348;
    *(uint8_t*)0x7fff001fee92 = t349;
    *(uint8_t*)0x7fff001fee91 = t350;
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
    *(uint8_t*)0x7fff001feecf = t351;
    *(uint8_t*)0x7fff001feece = t352;
    *(uint8_t*)0x7fff001feecd = t353;
    *(uint8_t*)0x7fff001feecc = t354;
    *(uint8_t*)0x7fff001feecb = t355;
    *(uint8_t*)0x7fff001feeca = t356;
    *(uint8_t*)0x7fff001feec9 = t357;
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
    *(uint8_t*)0x7fff001fee27 = t358;
    *(uint8_t*)0x7fff001fee26 = t359;
    *(uint8_t*)0x7fff001fee25 = t360;
    *(uint8_t*)0x7fff001fee24 = t361;
    *(uint8_t*)0x7fff001fee23 = t362;
    *(uint8_t*)0x7fff001fee22 = t363;
    *(uint8_t*)0x7fff001fee21 = t364;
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
    *(uint8_t*)0x7fff001fef2f = t365;
    *(uint8_t*)0x7fff001fef2e = t366;
    *(uint8_t*)0x7fff001fef2d = t367;
    *(uint8_t*)0x7fff001fef2c = t368;
    *(uint8_t*)0x7fff001fef2b = t369;
    *(uint8_t*)0x7fff001fef2a = t370;
    *(uint8_t*)0x7fff001fef29 = t371;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t372;
    *(uint8_t*)0x7fff001fef3e = t373;
    *(uint8_t*)0x7fff001fef3d = t374;
    *(uint8_t*)0x7fff001fef3c = t375;
    *(uint8_t*)0x7fff001fef3b = t376;
    *(uint8_t*)0x7fff001fef3a = t377;
    *(uint8_t*)0x7fff001fef39 = t378;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t379;
    *(uint8_t*)0x7fff001fef46 = t380;
    *(uint8_t*)0x7fff001fef45 = t381;
    *(uint8_t*)0x7fff001fef44 = t382;
    *(uint8_t*)0x7fff001fef43 = t383;
    *(uint8_t*)0x7fff001fef42 = t384;
    *(uint8_t*)0x7fff001fef41 = t385;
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
    *(uint8_t*)0x7fff001fef67 = t386;
    *(uint8_t*)0x7fff001fef66 = t387;
    *(uint8_t*)0x7fff001fef65 = t388;
    *(uint8_t*)0x7fff001fef64 = t389;
    *(uint8_t*)0x7fff001fef63 = t390;
    *(uint8_t*)0x7fff001fef62 = t391;
    *(uint8_t*)0x7fff001fef61 = t392;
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
    *(uint8_t*)0x7fff001fef97 = t393;
    *(uint8_t*)0x7fff001fef96 = t394;
    *(uint8_t*)0x7fff001fef95 = t395;
    *(uint8_t*)0x7fff001fef94 = t396;
    *(uint8_t*)0x7fff001fef93 = t397;
    *(uint8_t*)0x7fff001fef92 = t398;
    *(uint8_t*)0x7fff001fef91 = t399;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t400;
    *(uint8_t*)0x7fff001fef9e = t401;
    *(uint8_t*)0x7fff001fef9d = t402;
    *(uint8_t*)0x7fff001fef9c = t403;
    *(uint8_t*)0x7fff001fef9b = t404;
    *(uint8_t*)0x7fff001fef9a = t405;
    *(uint8_t*)0x7fff001fef99 = t406;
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
    *(uint8_t*)0x7fff001fefb7 = t407;
    *(uint8_t*)0x7fff001fefb6 = t408;
    *(uint8_t*)0x7fff001fefb5 = t409;
    *(uint8_t*)0x7fff001fefb4 = t410;
    *(uint8_t*)0x7fff001fefb3 = t411;
    *(uint8_t*)0x7fff001fefb2 = t412;
    *(uint8_t*)0x7fff001fefb1 = t413;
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

    // 0x140411082: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14282d811: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14282d81f: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x14282d834: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = 0x7f;
    *(uint8_t*)0x7fff001fefe6 = 0x22;
    *(uint8_t*)0x7fff001fefe5 = 0xff;
    *(uint8_t*)0x7fff001fefe4 = 0xb3;
    *(uint8_t*)0x7fff001fefe3 = 0x73;
    *(uint8_t*)0x7fff001fefe2 = 0x20;
    *(uint8_t*)0x7fff001fefe1 = 0x62;
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x140cfe8f1: push rbp
    *(uint8_t*)0x7fff001fee37 = t386;
    *(uint8_t*)0x7fff001fee36 = t387;
    *(uint8_t*)0x7fff001fee35 = t388;
    *(uint8_t*)0x7fff001fee34 = t389;
    *(uint8_t*)0x7fff001fee33 = t390;
    *(uint8_t*)0x7fff001fee32 = t391;
    *(uint8_t*)0x7fff001fee31 = t392;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140cfe900: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x92;
    *(uint8_t*)0x7fff001fed6e = 0x8;
    *(uint8_t*)0x7fff001fed6d = 0x4;
    *(uint8_t*)0x7fff001fed6c = 0xeb;
    *(uint8_t*)0x7fff001fed6b = 0xc8;
    *(uint8_t*)0x7fff001fed6a = 0xa;
    *(uint8_t*)0x7fff001fed69 = 0xa3;
    *(uint64_t*)0x7fff001fed68 = v2805;

    // 0x140cfe90c: mov qword ptr [rbp - 0xe8], r10
    *(uint8_t*)0x7fff001fed4f = t414;
    *(uint8_t*)0x7fff001fed4e = t415;
    *(uint8_t*)0x7fff001fed4d = t416;
    *(uint8_t*)0x7fff001fed4c = t417;
    *(uint8_t*)0x7fff001fed4b = t418;
    *(uint8_t*)0x7fff001fed4a = t419;
    *(uint8_t*)0x7fff001fed49 = t420;
    *(uint64_t*)0x7fff001fed48 = v2818;

    // 0x140cfe95c: cmp rbx, rdx
    *(bytes<0>*)<sym> = 0xaeb7a63c2f67a526;

    // 0x140cfe963: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v2893;

    // 0x140cfe977: cmp rbx, rdx
    *(bytes<0>*)<sym> = 0xd00686230d99e64a;

    // 0x140cfe97e: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v2923;

    // 0x140cfe98c: cmp rbx, rdx
    *(bytes<0>*)<sym> = 0xd00686230d99e649;

    // 0x140cfe992: mov byte ptr [rbp - 2], dl
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x140cfe9b8: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = t421;
    *(uint8_t*)0x7fff001fed46 = t422;
    *(uint8_t*)0x7fff001fed45 = t423;
    *(uint8_t*)0x7fff001fed44 = t424;
    *(uint8_t*)0x7fff001fed43 = t425;
    *(uint8_t*)0x7fff001fed42 = t426;
    *(uint8_t*)0x7fff001fed41 = t427;
    *(uint64_t*)0x7fff001fed40 = v2998;

    // 0x140cfe9c4: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = t428;
    *(uint8_t*)0x7fff001fedfe = t429;
    *(uint8_t*)0x7fff001fedfd = t430;
    *(uint8_t*)0x7fff001fedfc = t431;
    *(uint8_t*)0x7fff001fedfb = t432;
    *(uint8_t*)0x7fff001fedfa = t433;
    *(uint8_t*)0x7fff001fedf9 = t434;
    *(uint64_t*)0x7fff001fedf8 = v3011;

    // 0x140cfe9d0: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = t435;
    *(uint8_t*)0x7fff001fed7e = t436;
    *(uint8_t*)0x7fff001fed7d = t437;
    *(uint8_t*)0x7fff001fed7c = t438;
    *(uint8_t*)0x7fff001fed7b = t439;
    *(uint8_t*)0x7fff001fed7a = t440;
    *(uint8_t*)0x7fff001fed79 = t441;
    *(uint64_t*)0x7fff001fed78 = v3024;

    // 0x140cfe9df: mov qword ptr [rbp - 0xc0], r9
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x1;
    *(uint8_t*)0x7fff001fed73 = 0x40;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x3d;
    *(uint64_t*)0x7fff001fed70 = v3037;

    // 0x140cfe9ee: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = t442;
    *(uint8_t*)0x7fff001fed3e = t443;
    *(uint8_t*)0x7fff001fed3d = t444;
    *(uint8_t*)0x7fff001fed3c = t445;
    *(uint8_t*)0x7fff001fed3b = t446;
    *(uint8_t*)0x7fff001fed3a = t447;
    *(uint8_t*)0x7fff001fed39 = t448;
    *(uint64_t*)0x7fff001fed38 = v3050;

    // 0x140cfe9fd: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v3063;

    // 0x140cfea0c: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = t449;
    *(uint8_t*)0x7fff001fed9e = t450;
    *(uint8_t*)0x7fff001fed9d = t451;
    *(uint8_t*)0x7fff001fed9c = t452;
    *(uint8_t*)0x7fff001fed9b = t453;
    *(uint8_t*)0x7fff001fed9a = t454;
    *(uint8_t*)0x7fff001fed99 = t455;
    *(uint64_t*)0x7fff001fed98 = v3076;

    // 0x140cfea1b: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = t456;
    *(uint8_t*)0x7fff001fed26 = t457;
    *(uint8_t*)0x7fff001fed25 = t458;
    *(uint8_t*)0x7fff001fed24 = t459;
    *(uint8_t*)0x7fff001fed23 = t460;
    *(uint8_t*)0x7fff001fed22 = t461;
    *(uint8_t*)0x7fff001fed21 = t462;
    *(uint64_t*)0x7fff001fed20 = v3089;

    // 0x140cfea2a: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = t463;
    *(uint8_t*)0x7fff001fedae = t464;
    *(uint8_t*)0x7fff001fedad = t465;
    *(uint8_t*)0x7fff001fedac = t466;
    *(uint8_t*)0x7fff001fedab = t467;
    *(uint8_t*)0x7fff001fedaa = t468;
    *(uint8_t*)0x7fff001feda9 = t469;
    *(uint64_t*)0x7fff001feda8 = v3102;

    // 0x140cfea39: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = t470;
    *(uint8_t*)0x7fff001fed96 = t471;
    *(uint8_t*)0x7fff001fed95 = t472;
    *(uint8_t*)0x7fff001fed94 = t473;
    *(uint8_t*)0x7fff001fed93 = t474;
    *(uint8_t*)0x7fff001fed92 = t475;
    *(uint8_t*)0x7fff001fed91 = t476;
    *(uint64_t*)0x7fff001fed90 = v3115;

    // 0x140cfea48: mov qword ptr [rbp - 0x108], rsi
    *(uint8_t*)0x7fff001fed2f = 0x76;
    *(uint8_t*)0x7fff001fed2e = 0xcc;
    *(uint8_t*)0x7fff001fed2d = 0xc;
    *(uint8_t*)0x7fff001fed2c = 0x94;
    *(uint8_t*)0x7fff001fed2b = 0x77;
    *(uint8_t*)0x7fff001fed2a = 0x4e;
    *(uint8_t*)0x7fff001fed29 = 0x38;
    *(uint64_t*)0x7fff001fed28 = v3128;

    // 0x140cfeadd: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = 0xc3;
    *(uint8_t*)0x7fff001fedbe = 0x6d;
    *(uint8_t*)0x7fff001fedbd = 0xc8;
    *(uint8_t*)0x7fff001fedbc = 0x10;
    *(uint8_t*)0x7fff001fedbb = 0x18;
    *(uint8_t*)0x7fff001fedba = 0x24;
    *(uint8_t*)0x7fff001fedb9 = 0x40;
    *(uint64_t*)0x7fff001fedb8 = v3276;

    // 0x140cfeb15: mov qword ptr [rsi + rax], r9
    *(uint64_t*)0x7fff001fed18 = v3284;

    // 0x140cfeb27: mov qword ptr [rbp - 0x28], r9
    *(uint8_t*)0x7fff001fee0f = t477;
    *(uint8_t*)0x7fff001fee0e = t478;
    *(uint8_t*)0x7fff001fee0d = t479;
    *(uint8_t*)0x7fff001fee0c = t480;
    *(uint8_t*)0x7fff001fee0b = t481;
    *(uint8_t*)0x7fff001fee0a = t482;
    *(uint8_t*)0x7fff001fee09 = t483;
    *(uint64_t*)0x7fff001fee08 = v3361;

    // 0x140cfeb35: mov qword ptr [r8 + rdx], r9
    *(uint8_t*)0x7fff001fed1f = t477;
    *(uint8_t*)0x7fff001fed1e = t478;
    *(uint8_t*)0x7fff001fed1d = t479;
    *(uint8_t*)0x7fff001fed1c = t480;
    *(uint8_t*)0x7fff001fed1b = t481;
    *(uint8_t*)0x7fff001fed1a = t482;
    *(uint8_t*)0x7fff001fed19 = t483;
    *(uint64_t*)0x7fff001fed18 = v3361;

    // 0x140cfeb3d: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = t484;
    *(uint8_t*)0x7fff001fedb6 = t485;
    *(uint8_t*)0x7fff001fedb5 = t486;
    *(uint8_t*)0x7fff001fedb4 = t487;
    *(uint8_t*)0x7fff001fedb3 = t488;
    *(uint8_t*)0x7fff001fedb2 = t489;
    *(uint8_t*)0x7fff001fedb1 = t490;
    *(uint64_t*)0x7fff001fedb0 = v3389;

    // 0x140cfeb4b: mov eax, dword ptr [rax + rsi]
    *(bytes<0>*)<sym> = t491;

    // 0x140cfeb52: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = t492;
    *(uint8_t*)0x7fff001fee16 = t493;
    *(uint8_t*)0x7fff001fee15 = t494;
    *(uint8_t*)0x7fff001fee14 = t495;
    *(uint8_t*)0x7fff001fee13 = t496;
    *(uint8_t*)0x7fff001fee12 = t497;
    *(uint8_t*)0x7fff001fee11 = t498;
    *(uint64_t*)0x7fff001fee10 = v3419;

    // 0x140cfeb65: and r14d, edx
    *(bytes<0>*)<sym> = t499;

    // 0x140cfeb6a: and esi, 0x1830
    *(bytes<0>*)<sym> = t500;

    // 0x140cfeb70: add esi, esi
    *(bytes<0>*)<sym> = t501;

    // 0x140cfeb72: mov qword ptr [rbp - 0x100], r12
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x7f;
    *(uint8_t*)0x7fff001fed34 = 0xff;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x1f;
    *(uint8_t*)0x7fff001fed31 = 0xee;
    *(uint64_t*)0x7fff001fed30 = v2673;

    // 0x140cfeb79: lea r12d, [rax + 0x3830]
    *(bytes<0>*)<sym> = t502;

    // 0x140cfeb80: and r12d, edx
    *(bytes<0>*)<sym> = t503;

    // 0x140cfeb83: neg esi
    *(bytes<0>*)<sym> = t504;

    // 0x140cfeb85: lea r11d, [rax + rsi]
    *(bytes<0>*)<sym> = t505;

    // 0x140cfeb89: add r11d, 0x3830
    *(bytes<0>*)<sym> = t506;

    // 0x140cfeb90: and r11d, edx
    *(bytes<0>*)<sym> = t507;

    // 0x140cfeb95: shr esi, 0xe
    *(bytes<0>*)<sym> = t508;

    // 0x140cfeb9b: and r8d, edx
    *(bytes<0>*)<sym> = t509;

    // 0x140cfeba1: shr r10d, 0xd
    *(bytes<0>*)<sym> = t510;

    // 0x140cfeba5: and r10d, 0xcfb
    *(bytes<0>*)<sym> = t511;

    // 0x140cfebaf: cmp r11w, r12w
    *(bytes<0>*)<sym> = t512;

    // 0x140cfebb7: cmp r12w, r14w
    *(bytes<0>*)<sym> = t513;

    // 0x140cfebbf: add esi, 0x267d
    *(bytes<0>*)<sym> = t514;

    // 0x140cfebc8: sub r14d, r10d
    *(bytes<0>*)<sym> = t515;

    // 0x140cfebcb: sub r14d, r9d
    *(bytes<0>*)<sym> = t516;

    // 0x140cfebd1: shl r14d, 0xe
    *(bytes<0>*)<sym> = t517;

    // 0x140cfebd5: or r14d, r11d
    *(bytes<0>*)<sym> = t518;

    // 0x140cfebd8: and r12d, edx
    *(bytes<0>*)<sym> = t519;

    // 0x140cfebdb: and esi, edx
    *(bytes<0>*)<sym> = t520;

    // 0x140cfebdf: shr edx, 0x1c
    *(bytes<0>*)<sym> = t521;

    // 0x140cfebe2: shr eax, 0x1b
    *(bytes<0>*)<sym> = t522;

    // 0x140cfebe7: cmp r12w, si
    *(bytes<0>*)<sym> = t523;

    // 0x140cfebef: mov r12d, r9d
    *(bytes<0>*)<sym> = t524;

    // 0x140cfec03: cmp si, r8w
    *(bytes<0>*)<sym> = t525;

    // 0x140cfec10: movzx eax, dl
    *(bytes<0>*)<sym> = t526;
    *(bytes<0>*)<sym> = t527;

    // 0x140cfec13: shl eax, 0x1c
    *(bytes<0>*)<sym> = t528;

    // 0x140cfec16: and r14d, 0xfffffff
    *(bytes<0>*)<sym> = t529;

    // 0x140cfec1d: or r14d, eax
    *(bytes<0>*)<sym> = t530;

    // 0x140cfec41: mov qword ptr [rbp - 0xe0], r15
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x7f;
    *(uint8_t*)0x7fff001fed54 = 0xff;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x1f;
    *(uint8_t*)0x7fff001fed51 = 0xf0;
    *(uint64_t*)0x7fff001fed50 = v2831;

    // 0x140cfec4e: mov qword ptr [rbp - 0x70], rsi
    *(uint64_t*)0x7fff001fedc0 = v3840;

    // 0x140cfed02: mov qword ptr [rbp - 0x68], r15
    *(uint64_t*)0x7fff001fedc8 = v3896;

    // 0x140cfed25: mov qword ptr [rbp - 0x60], r12
    *(uint64_t*)0x7fff001fedd0 = v4013;

    // 0x140cfed6b: mov dword ptr [r13 + rcx], r14d
    *(uint8_t*)0x7fff001fed1b = t531;
    *(uint8_t*)0x7fff001fed1a = t532;
    *(uint8_t*)0x7fff001fed19 = t533;
    *(uint32_t*)0x7fff001fed18 = v3782;

    // 0x140cfed84: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140cfed91: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v4210;

    // 0x140cfeda9: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x3a2db4840ae6d555;

    // 0x140cfedac: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x140cfedbc: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x3a2db4840ae6d556;

    // 0x140cfedc6: mov qword ptr [rbp - 0x50], rdi
    *(uint64_t*)0x7fff001fede0 = v4271;

    // 0x140cfedd7: mov qword ptr [rbp - 0x30], rbx
    *(uint8_t*)0x7fff001fee07 = 0x7f;
    *(uint8_t*)0x7fff001fee06 = 0x22;
    *(uint8_t*)0x7fff001fee05 = 0xff;
    *(uint8_t*)0x7fff001fee04 = 0xb3;
    *(uint8_t*)0x7fff001fee03 = 0x73;
    *(uint8_t*)0x7fff001fee02 = 0x20;
    *(uint8_t*)0x7fff001fee01 = 0x62;
    *(uint64_t*)0x7fff001fee00 = v2833;

    // 0x140cfee2d: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x7f;
    *(uint8_t*)0x7fff001fed5c = 0xff;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x1f;
    *(uint8_t*)0x7fff001fed59 = 0xf0;
    *(uint64_t*)0x7fff001fed58 = v4409;

    // 0x140cfee37: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v4428;

    // 0x140cfeea2: mov qword ptr [rbp - 0xd0], rdi
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v4564;

    // 0x140cfeee1: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v4639;

    // 0x140cfef00: mov qword ptr [rbp - 0x58], rdi
    *(uint64_t*)0x7fff001fedd8 = v4665;

    // 0x140cfef07: mov qword ptr [rbp - 0x40], r12
    *(uint8_t*)0x7fff001fedf7 = t534;
    *(uint8_t*)0x7fff001fedf6 = t535;
    *(uint8_t*)0x7fff001fedf5 = t536;
    *(uint8_t*)0x7fff001fedf4 = t537;
    *(uint8_t*)0x7fff001fedf3 = t538;
    *(uint8_t*)0x7fff001fedf2 = t539;
    *(uint8_t*)0x7fff001fedf1 = t540;
    *(uint64_t*)0x7fff001fedf0 = v4683;

    // 0x140cfef15: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t541;
    *(uint8_t*)0x7fff001fedee = t542;
    *(uint8_t*)0x7fff001feded = t543;
    *(uint8_t*)0x7fff001fedec = t544;
    *(uint8_t*)0x7fff001fedeb = t545;
    *(uint8_t*)0x7fff001fedea = t546;
    *(uint8_t*)0x7fff001fede9 = t547;
    *(uint64_t*)0x7fff001fede8 = v4705;

    // 0x140cfef20: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v4725;

    // 0x140cfef35: cmp r9, rdi
    *(bytes<0>*)<sym> = v4514;

    // 0x140cfef4d: mov qword ptr [r9 + rbx], r13
    *(uint8_t*)0x7fff001fed1f = 0xc3;
    *(uint8_t*)0x7fff001fed1e = 0x6d;
    *(uint8_t*)0x7fff001fed1d = 0xc8;
    *(uint8_t*)0x7fff001fed1c = 0x10;
    *(uint8_t*)0x7fff001fed1b = 0x18;
    *(uint8_t*)0x7fff001fed1a = 0x24;
    *(uint8_t*)0x7fff001fed19 = 0x40;
    *(uint64_t*)0x7fff001fed18 = v4778;

    // 0x140cfef5c: cmp r14, rdi
    *(bytes<0>*)<sym> = v4582;

    // 0x140cfef7e: cmp rax, qword ptr [rbp - 0x58]
    *(bytes<0>*)<sym> = v4887;

    // 0x140cfef86: adc ebx, dword ptr [rbp - 0x48]
    *(bytes<0>*)<sym> = t548;

    // 0x140cfef98: cmp rax, r11
    *(bytes<0>*)<sym> = t549;

    // 0x140cfef9b: sbb ebx, r14d
    *(bytes<0>*)<sym> = t550;

    // 0x140cfefa5: mov qword ptr [rbp - 0x20], rbx
    *(uint8_t*)0x7fff001fee17 = t551;
    *(uint8_t*)0x7fff001fee16 = t552;
    *(uint8_t*)0x7fff001fee15 = t553;
    *(uint8_t*)0x7fff001fee14 = t554;
    *(uint8_t*)0x7fff001fee13 = t555;
    *(uint8_t*)0x7fff001fee12 = t556;
    *(uint8_t*)0x7fff001fee11 = t557;
    *(uint64_t*)0x7fff001fee10 = v4949;

    // 0x140cfefeb: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = t558;
    *(uint8_t*)0x7fff001fedde = t559;
    *(uint8_t*)0x7fff001feddd = t560;
    *(uint8_t*)0x7fff001feddc = t561;
    *(uint8_t*)0x7fff001feddb = t562;
    *(uint8_t*)0x7fff001fedda = t563;
    *(uint8_t*)0x7fff001fedd9 = t564;
    *(uint64_t*)0x7fff001fedd8 = v5033;

    // 0x140cff0f8: mov qword ptr [rbp - 0x28], r8
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5332;

    // 0x140cff152: cmp r9, rcx
    *(bytes<0>*)<sym> = t565;

    // 0x140cff15e: movzx ecx, r8b
    *(bytes<0>*)<sym> = t566;
    *(bytes<0>*)<sym> = t567;

    // 0x140cff162: and esi, ecx
    *(bytes<0>*)<sym> = t568;

    // 0x140cff167: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = t569;
    *(uint8_t*)0x7fff001fedfe = t570;
    *(uint8_t*)0x7fff001fedfd = t571;
    *(uint8_t*)0x7fff001fedfc = t572;
    *(uint8_t*)0x7fff001fedfb = t573;
    *(uint8_t*)0x7fff001fedfa = t574;
    *(uint8_t*)0x7fff001fedf9 = t575;
    *(uint64_t*)0x7fff001fedf8 = v5459;

    // 0x140cff19a: mov qword ptr [rbp - 0x88], r8
    *(uint8_t*)0x7fff001fedaf = t576;
    *(uint8_t*)0x7fff001fedae = t577;
    *(uint8_t*)0x7fff001fedad = t578;
    *(uint8_t*)0x7fff001fedac = t579;
    *(uint8_t*)0x7fff001fedab = t580;
    *(uint8_t*)0x7fff001fedaa = t581;
    *(uint8_t*)0x7fff001feda9 = t582;
    *(uint64_t*)0x7fff001feda8 = v5530;

    // 0x140cff252: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t583;
    *(uint8_t*)0x7fff001fedc6 = t584;
    *(uint8_t*)0x7fff001fedc5 = t585;
    *(uint8_t*)0x7fff001fedc4 = t586;
    *(uint8_t*)0x7fff001fedc3 = t587;
    *(uint8_t*)0x7fff001fedc2 = t588;
    *(uint8_t*)0x7fff001fedc1 = t589;
    *(uint64_t*)0x7fff001fedc0 = v5741;

    // 0x140cff26d: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001fedcf = t590;
    *(uint8_t*)0x7fff001fedce = t591;
    *(uint8_t*)0x7fff001fedcd = t592;
    *(uint8_t*)0x7fff001fedcc = t593;
    *(uint8_t*)0x7fff001fedcb = t594;
    *(uint8_t*)0x7fff001fedca = t595;
    *(uint8_t*)0x7fff001fedc9 = t596;
    *(uint64_t*)0x7fff001fedc8 = v5781;

    // 0x140cff280: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v5818;

    // 0x140cff2d5: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t597;
    *(uint8_t*)0x7fff001fedd6 = t598;
    *(uint8_t*)0x7fff001fedd5 = t599;
    *(uint8_t*)0x7fff001fedd4 = t600;
    *(uint8_t*)0x7fff001fedd3 = t601;
    *(uint8_t*)0x7fff001fedd2 = t602;
    *(uint8_t*)0x7fff001fedd1 = t603;
    *(uint64_t*)0x7fff001fedd0 = v5922;

    // 0x140cff30b: mov qword ptr [rbp - 0x10], r11
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5986;

    // 0x140cff319: mov qword ptr [rbp - 0x80], r10
    *(uint8_t*)0x7fff001fedb7 = t604;
    *(uint8_t*)0x7fff001fedb6 = t605;
    *(uint8_t*)0x7fff001fedb5 = t606;
    *(uint8_t*)0x7fff001fedb4 = t607;
    *(uint8_t*)0x7fff001fedb3 = t608;
    *(uint8_t*)0x7fff001fedb2 = t609;
    *(uint8_t*)0x7fff001fedb1 = t610;
    *(uint64_t*)0x7fff001fedb0 = v6015;

    // 0x140cff33b: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6065;

    // 0x140cff410: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6298;

    // 0x140cff455: mov qword ptr [r12 + rcx], r9
    *(uint8_t*)0x7fff001ff00f = t611;
    *(uint8_t*)0x7fff001ff00e = t612;
    *(uint8_t*)0x7fff001ff00d = t613;
    *(uint8_t*)0x7fff001ff00c = t614;
    *(uint8_t*)0x7fff001ff00b = t615;
    *(uint8_t*)0x7fff001ff00a = t616;
    *(uint8_t*)0x7fff001ff009 = t617;
    *(uint64_t*)0x7fff001ff008 = v6370;

    // 0x140cff473: cmp r13, rcx
    *(bytes<0>*)<sym> = t618;

    // 0x140cff4e7: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t619;
    *(uint8_t*)0x7fff001fee1e = t620;
    *(uint8_t*)0x7fff001fee1d = t621;
    *(uint8_t*)0x7fff001fee1c = t622;
    *(uint8_t*)0x7fff001fee1b = t623;
    *(uint8_t*)0x7fff001fee1a = t624;
    *(uint8_t*)0x7fff001fee19 = t625;
    *(uint64_t*)0x7fff001fee18 = v6572;

    // 0x140cff564: and ebx, 0x7b4c15
    *(bytes<0>*)<sym> = t626;

    // 0x140cff56a: cmp r11, rdi
    *(bytes<0>*)<sym> = t627;

    // 0x140cff56d: adc esi, 0
    *(bytes<0>*)<sym> = t628;

    // 0x140cff573: cmp r11, rdx
    *(bytes<0>*)<sym> = t629;

    // 0x140cff576: sbb esi, ebx
    *(bytes<0>*)<sym> = t630;

    // 0x140cff578: add esi, 0x7da60a
    *(bytes<0>*)<sym> = t631;

    // 0x140cff7ac: movzx eax, al
    *(bytes<0>*)<sym> = t632;
    *(bytes<0>*)<sym> = t633;

    // 0x140cff7dc: mov edx, r9d
    *(bytes<0>*)<sym> = t634;

    // 0x140cff7df: and r9d, 0xbb6a449c
    *(bytes<0>*)<sym> = t635;

    // 0x140cff823: cmp r9, rbx
    *(bytes<0>*)<sym> = t636;

    // 0x140cff831: mov qword ptr [r9], rbx
    *(uint8_t*)0x7fff001fee47 = t637;
    *(uint8_t*)0x7fff001fee46 = t638;
    *(uint8_t*)0x7fff001fee45 = t639;
    *(uint8_t*)0x7fff001fee44 = t640;
    *(uint8_t*)0x7fff001fee43 = t641;
    *(uint8_t*)0x7fff001fee42 = t642;
    *(uint8_t*)0x7fff001fee41 = t643;
    *(uint64_t*)0x7fff001fee40 = v7626;

    // 0x140cff834: mov qword ptr [r9 + 8], r8
    *(uint8_t*)0x7fff001fee4f = t644;
    *(uint8_t*)0x7fff001fee4e = t645;
    *(uint8_t*)0x7fff001fee4d = t646;
    *(uint8_t*)0x7fff001fee4c = t647;
    *(uint8_t*)0x7fff001fee4b = t648;
    *(uint8_t*)0x7fff001fee4a = t649;
    *(uint8_t*)0x7fff001fee49 = t650;
    *(uint64_t*)0x7fff001fee48 = v6976;

    // 0x140cff838: mov qword ptr [r9 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t651;
    *(uint8_t*)0x7fff001fee76 = t652;
    *(uint8_t*)0x7fff001fee75 = t653;
    *(uint8_t*)0x7fff001fee74 = t654;
    *(uint8_t*)0x7fff001fee73 = t655;
    *(uint8_t*)0x7fff001fee72 = t656;
    *(uint8_t*)0x7fff001fee71 = t657;
    *(uint64_t*)0x7fff001fee70 = v7274;

    // 0x140cff83c: mov qword ptr [r9 + 0xe8], rdi
    *(uint8_t*)0x7fff001fef2f = t658;
    *(uint8_t*)0x7fff001fef2e = t659;
    *(uint8_t*)0x7fff001fef2d = t660;
    *(uint8_t*)0x7fff001fef2c = t661;
    *(uint8_t*)0x7fff001fef2b = t662;
    *(uint8_t*)0x7fff001fef2a = t663;
    *(uint8_t*)0x7fff001fef29 = t664;
    *(uint64_t*)0x7fff001fef28 = v7333;

    // 0x140cff843: mov qword ptr [r9 + 0xf0], rsi
    *(uint8_t*)0x7fff001fef37 = t665;
    *(uint8_t*)0x7fff001fef36 = t666;
    *(uint8_t*)0x7fff001fef35 = t667;
    *(uint8_t*)0x7fff001fef34 = t668;
    *(uint8_t*)0x7fff001fef33 = t669;
    *(uint8_t*)0x7fff001fef32 = t670;
    *(uint8_t*)0x7fff001fef31 = t671;
    *(uint64_t*)0x7fff001fef30 = v7426;

    // 0x140cff84a: mov qword ptr [r9 + 0x100], r13
    *(uint8_t*)0x7fff001fef47 = t672;
    *(uint8_t*)0x7fff001fef46 = t673;
    *(uint8_t*)0x7fff001fef45 = t674;
    *(uint8_t*)0x7fff001fef44 = t675;
    *(uint8_t*)0x7fff001fef43 = t676;
    *(uint8_t*)0x7fff001fef42 = t677;
    *(uint8_t*)0x7fff001fef41 = t678;
    *(uint64_t*)0x7fff001fef40 = v7450;

    // 0x140cff858: cmp r11, rdx
    *(bytes<0>*)<sym> = t679;

    // 0x140cff85b: sbb r15d, 0
    *(bytes<0>*)<sym> = t680;

    // 0x140cff85f: mov qword ptr [r9 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t681;
    *(uint8_t*)0x7fff001fef96 = t682;
    *(uint8_t*)0x7fff001fef95 = t683;
    *(uint8_t*)0x7fff001fef94 = t684;
    *(uint8_t*)0x7fff001fef93 = t685;
    *(uint8_t*)0x7fff001fef92 = t686;
    *(uint8_t*)0x7fff001fef91 = t687;
    *(uint64_t*)0x7fff001fef90 = v7526;

    // 0x140cff925: mov qword ptr [r9 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t688;
    *(uint8_t*)0x7fff001fefb6 = t689;
    *(uint8_t*)0x7fff001fefb5 = t690;
    *(uint8_t*)0x7fff001fefb4 = t691;
    *(uint8_t*)0x7fff001fefb3 = t692;
    *(uint8_t*)0x7fff001fefb2 = t693;
    *(uint8_t*)0x7fff001fefb1 = t694;
    *(uint64_t*)0x7fff001fefb0 = v7968;

    // 0x140cff98a: mov qword ptr [r9 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t695;
    *(uint8_t*)0x7fff001fefde = t696;
    *(uint8_t*)0x7fff001fefdd = t697;
    *(uint8_t*)0x7fff001fefdc = t698;
    *(uint8_t*)0x7fff001fefdb = t699;
    *(uint8_t*)0x7fff001fefda = t700;
    *(uint8_t*)0x7fff001fefd9 = t701;
    *(uint64_t*)0x7fff001fefd8 = v8075;

    // 0x14044a800: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x44;
    *(uint8_t*)0x7fff001fee39 = 0xa8;
    *(uint64_t*)0x7fff001fee38 = 0x14044a805;

    // 0x14044a80d: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x44;
    *(uint8_t*)0x7fff001feff9 = 0xa8;
    *(uint64_t*)0x7fff001feff8 = 0x14044a811;

    // 0x0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t702;
    *(uint8_t*)0x0 = t702;

    // 0x2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t703;
    *(uint8_t*)0x0 = t703;

    // 0x4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t704;
    *(uint8_t*)0x0 = t704;

    // 0x6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t705;
    *(uint8_t*)0x0 = t705;

    // 0x8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t706;
    *(uint8_t*)0x0 = t706;

    // 0xa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t707;
    *(uint8_t*)0x0 = t707;

    // 0xc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t708;
    *(uint8_t*)0x0 = t708;

    // 0xe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t709;
    *(uint8_t*)0x0 = t709;

    // 0x10: add byte ptr [rax], al
    *(uint8_t*)0x0 = t710;
    *(uint8_t*)0x0 = t710;

    // 0x12: add byte ptr [rax], al
    *(uint8_t*)0x0 = t711;
    *(uint8_t*)0x0 = t711;

    // 0x14: add byte ptr [rax], al
    *(uint8_t*)0x0 = t712;
    *(uint8_t*)0x0 = t712;

    // 0x16: add byte ptr [rax], al
    *(uint8_t*)0x0 = t713;
    *(uint8_t*)0x0 = t713;

    // 0x18: add byte ptr [rax], al
    *(uint8_t*)0x0 = t714;
    *(uint8_t*)0x0 = t714;

    // 0x1a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t715;
    *(uint8_t*)0x0 = t715;

    // 0x1c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t716;
    *(uint8_t*)0x0 = t716;

    // 0x1e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t717;
    *(uint8_t*)0x0 = t717;

    // 0x20: add byte ptr [rax], al
    *(uint8_t*)0x0 = t718;
    *(uint8_t*)0x0 = t718;

    // 0x22: add byte ptr [rax], al
    *(uint8_t*)0x0 = t719;
    *(uint8_t*)0x0 = t719;

    // 0x24: add byte ptr [rax], al
    *(uint8_t*)0x0 = t720;
    *(uint8_t*)0x0 = t720;

    // 0x26: add byte ptr [rax], al
    *(uint8_t*)0x0 = t721;
    *(uint8_t*)0x0 = t721;

    // 0x28: add byte ptr [rax], al
    *(uint8_t*)0x0 = t722;
    *(uint8_t*)0x0 = t722;

    // 0x2a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t723;
    *(uint8_t*)0x0 = t723;

    // 0x2c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t724;
    *(uint8_t*)0x0 = t724;

    // 0x2e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t725;
    *(uint8_t*)0x0 = t725;

    // 0x30: add byte ptr [rax], al
    *(uint8_t*)0x0 = t726;
    *(uint8_t*)0x0 = t726;

    // 0x32: add byte ptr [rax], al
    *(uint8_t*)0x0 = t727;
    *(uint8_t*)0x0 = t727;

    // 0x34: add byte ptr [rax], al
    *(uint8_t*)0x0 = t728;
    *(uint8_t*)0x0 = t728;

    // 0x36: add byte ptr [rax], al
    *(uint8_t*)0x0 = t729;
    *(uint8_t*)0x0 = t729;

    // 0x38: add byte ptr [rax], al
    *(uint8_t*)0x0 = t730;
    *(uint8_t*)0x0 = t730;

    // 0x3a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t731;
    *(uint8_t*)0x0 = t731;

    // 0x3c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t732;
    *(uint8_t*)0x0 = t732;

    // 0x3e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t733;
    *(uint8_t*)0x0 = t733;

    // 0x40: add byte ptr [rax], al
    *(uint8_t*)0x0 = t734;
    *(uint8_t*)0x0 = t734;

    // 0x42: add byte ptr [rax], al
    *(uint8_t*)0x0 = t735;
    *(uint8_t*)0x0 = t735;

    // 0x44: add byte ptr [rax], al
    *(uint8_t*)0x0 = t736;
    *(uint8_t*)0x0 = t736;

    // 0x46: add byte ptr [rax], al
    *(uint8_t*)0x0 = t737;
    *(uint8_t*)0x0 = t737;

    // 0x48: add byte ptr [rax], al
    *(uint8_t*)0x0 = t738;
    *(uint8_t*)0x0 = t738;

    // 0x4a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t739;
    *(uint8_t*)0x0 = t739;

    // 0x4c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t740;
    *(uint8_t*)0x0 = t740;

    // 0x4e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t741;
    *(uint8_t*)0x0 = t741;

    // 0x50: add byte ptr [rax], al
    *(uint8_t*)0x0 = t742;
    *(uint8_t*)0x0 = t742;

    // 0x52: add byte ptr [rax], al
    *(uint8_t*)0x0 = t743;
    *(uint8_t*)0x0 = t743;

    // 0x54: add byte ptr [rax], al
    *(uint8_t*)0x0 = t744;
    *(uint8_t*)0x0 = t744;
```
