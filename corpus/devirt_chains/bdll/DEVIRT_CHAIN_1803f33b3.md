# Devirtualized pseudocode — chain bdll_1803f33b3

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803f33b3` |
| seed | `0x9dbc5b9810af9a82` |
| insns_emulated | `3770` |
| expected_insns | `1053` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x215cec3007f7748` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1017 |
| raw mem_writes | 6653 |
| stmts after lifting | 2544 |
| constant-only writes before fold | 1299 |
| constant-only writes after fold  | 1299 |
| byte-stores coalesced | 147 |
| stmts killed by DCE | 628 |
| CSE duplicate RHS avoided | 61 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.45 |

## Final register state (meta.final_regs)

```
   rax = 0xc606ba6cb3fe5fec
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fef98
   rip = 0x215cec3007f774a
```

## CSE common sub-expressions

```
    t1 = (v3383 - v2820)
    t2 = (v3427 - v3396)
    t3 = (v3533 + v3437)
    t4 = (v3545 - v3537)
    t5 = (v3525 + v3547)
    t6 = (v3425 & v3576)
    t7 = (0x8 + v3578)
    t8 = (v3598 & v3576)
    t9 = (v3624 >> 0x21)
   t10 = zext<?>(v3641)
   t11 = (v3642 << 0x21)
   t12 = (v3600 - v3555)
   t13 = (v3657 + v3650)
   t14 = (v3665 - v3609)
   t15 = (v4190 + v3398)
   t16 = (v4205 + v4197)
   t17 = (v4236 - v4244)
   t18 = (v4256 + v4248)
   t19 = (v4266 + v4244)
   t20 = (v4270 + v2795)
   t21 = (v4635 + 0xffffffffffffff00)
   t22 = -(v4270)
   t23 = concat(extract<63:8>(v5027), 0x0)
   t24 = (v5305 ^ v5301)
   t25 = (v5307 * v5301)
   t26 = (v5318 >> 0x3c)
   t27 = (v5327 >> 0x20)
   t28 = (v5329 >> (zext<64>(extract<7:0>(v5320)) & 0x3f))
   t29 = (v5336 ^ v5314)
   t30 = (v5355 * v5301)
   t31 = (v5368 ^ v5366)
   t32 = (v5372 * v5366)
   t33 = (v5383 >> 0x3c)
   t34 = (v5392 >> 0x20)
   t35 = (v5394 >> (zext<64>(extract<7:0>(v5385)) & 0x3f))
   t36 = (v5401 ^ v5379)
   t37 = (v5408 * v5366)
   t38 = (v5415 ^ v5362)
   t39 = concat(0x852e0538ca9f14, ((v5470 == 1) ? 0x1 : 0x0))
   t40 = (v5482 ^ v5478)
   t41 = (v5484 * v5478)
   t42 = (v5495 >> 0x3c)
   t43 = (v5504 >> 0x20)
   t44 = (v5506 >> (zext<64>(extract<7:0>(v5497)) & 0x3f))
   t45 = (v5513 ^ v5491)
   t46 = (v5537 * v5478)
   t47 = (v5544 ^ v5362)
   t48 = concat(extract<63:8>(v5522), ((v5563 == 1) ? 0x1 : 0x0))
   t49 = (v5573 ^ v5571)
   t50 = (v5577 * v5571)
   t51 = (v5588 >> 0x3c)
   t52 = (v5597 >> 0x20)
   t53 = (v5599 >> (zext<64>(extract<7:0>(v5590)) & 0x3f))
   t54 = (v5606 ^ v5584)
   t55 = (v5639 * v5571)
   t56 = (v5646 ^ v5362)
   t57 = concat(extract<63:8>(v5630), ((v5665 == 1) ? 0x1 : 0x0))
   t58 = (v5675 ^ v5673)
   t59 = (v5677 * v5673)
   t60 = (v5688 >> 0x3c)
   t61 = (v5697 >> 0x20)
   t62 = (v5699 >> (zext<64>(extract<7:0>(v5690)) & 0x3f))
   t63 = (v5706 ^ v5684)
   t64 = (v5713 * v5673)
   t65 = (v5720 ^ v5362)
   t66 = (v5742 - v5347)
   t67 = (v5744 - v5451)
   t68 = (v5760 + v5752)
   t69 = (v5774 ^ v5770)
   t70 = (v5776 * v5770)
   t71 = (v5787 >> 0x3c)
   t72 = (v5796 >> 0x20)
   t73 = (v5798 >> (zext<64>(extract<7:0>(v5789)) & 0x3f))
   t74 = (v5118 ^ v5812)
   t75 = (v5814 * v5812)
   t76 = (v5825 >> 0x3c)
   t77 = (v5834 >> 0x20)
   t78 = (v5836 >> (zext<64>(extract<7:0>(v5827)) & 0x3f))
   t79 = (v5805 ^ v5783)
   t80 = (v5850 * v5770)
   t81 = (v5843 ^ v5821)
   t82 = (v5861 * v5812)
   t83 = zext<?>(v5872)
   t84 = concat(extract<63:8>(v5873), (((v5563 == 1) ? 0x1 : 0x0) & ((v5470 == 1) ? 0x1 : 0x0)))
   t85 = concat(extract<63:8>(v5873), ((((v5563 == 1) ? 0x1 : 0x0) & ((v5470 == 1) ? 0x1 : 0x0)) & ((v5665 == 1) ? 0x1 : 0x0)))
   t86 = zext<?>(v5890)
   t87 = zext<?>(v5893)
   t88 = (v5762 * v5894)
   t89 = (v5451 + v5912)
   t90 = (v5940 + v5347)
   t91 = (v5950 - v5942)
   t92 = (v5868 ^ v5857)
   t93 = (v5994 + v5996)
   t94 = (v6014 ^ v6010)
   t95 = (v6016 * v6010)
   t96 = (v6027 >> 0x3c)
   t97 = (v6036 >> 0x20)
   t98 = (v6038 >> (zext<64>(extract<7:0>(v6029)) & 0x3f))
   t99 = (v6045 ^ v6023)
  t100 = (v6073 * v6010)
  t101 = (v6080 ^ v5857)
  t102 = concat(extract<63:8>(v5772), ((v6099 == 1) ? 0x1 : 0x0))
  t103 = (v6109 ^ v6107)
  t104 = (v6111 * v6107)
  t105 = (v6122 >> 0x3c)
  t106 = (v6131 >> 0x20)
  t107 = (v6133 >> (zext<64>(extract<7:0>(v6124)) & 0x3f))
  t108 = (v6140 ^ v6118)
  t109 = (v6181 * v6107)
  t110 = (v6188 ^ v5857)
  t111 = concat(extract<63:8>(v6192), ((v6207 == 1) ? 0x1 : 0x0))
  t112 = (v6012 ^ v6215)
  t113 = (v6217 * v6215)
  t114 = (v6228 >> 0x3c)
  t115 = (v6237 >> 0x20)
  t116 = (v6239 >> (zext<64>(extract<7:0>(v6230)) & 0x3f))
  t117 = (v6246 ^ v6224)
  t118 = (v6253 * v6215)
  t119 = (v6260 ^ v5857)
  t120 = (v6264 - v5347)
  t121 = (v6271 - v5451)
  t122 = (v6279 - v5912)
  t123 = (v6287 - v5973)
  t124 = (v6303 + v6295)
  t125 = (v5942 + v3738)
  t126 = (v6313 + v5973)
  t127 = (v6329 + v6321)
  t128 = concat(extract<63:8>(v5772), (((v6099 == 1) ? 0x1 : 0x0) & ((v5992 == 1) ? 0x1 : 0x0)))
  t129 = concat(extract<63:8>(v5772), ((((v6099 == 1) ? 0x1 : 0x0) & ((v5992 == 1) ? 0x1 : 0x0)) & ((v6207 == 1) ? 0x1 : 0x0)))
  t130 = zext<?>(v6354)
  t131 = zext<?>(v6357)
  t132 = (v6305 * v6358)
  t133 = (v6331 + v6365)
  t134 = zext<?>(v6405)
  t135 = zext<?>(v6408)
  t136 = zext<?>(v6416)
  t137 = (v6425 & 0xfffffffffff00000)
  t138 = (v6417 + (v6427 * 0x2))
  t139 = (v6436 & v6434)
  t140 = (v6434 + v6445)
  t141 = (v6434 & v6445)
  t142 = (v6447 - v6449)
  t143 = (v6466 >> 0x28)
  t144 = zext<?>(v6475)
  t145 = (v6403 >> 0x27)
  t146 = zext<?>(v6490)
  t147 = zext<?>(v6493)
  t148 = zext<?>(v6501)
  t149 = zext<?>(v6504)
  t150 = zext<?>(v6512)
  t151 = (v6524 & v6520)
  t152 = (v6456 & v6520)
  t153 = (v6522 >> 0x28)
  t154 = zext<?>(v6555)
  t155 = zext<?>(v6566)
  t156 = zext<?>(v6582)
  t157 = (v6458 & v6520)
  t158 = zext<?>(v6606)
  t159 = (v6607 << 0x28)
  t160 = (v6615 | v6591)
  t161 = (v6358 | v5960)
  t162 = (v6669 | v6651)
  t163 = (v6685 - v6622)
  t164 = (v6687 * v6676)
  t165 = (v6695 + v6622)
  t166 = (v6731 & v6733)
  t167 = (v6735 + v6735)
  t168 = (v6750 + v6733)
  t169 = (v6752 - v6742)
  t170 = (v6770 - v6683)
  t171 = (v6813 & v6520)
  t172 = (v6760 & v6520)
  t173 = (v6829 >> 0x28)
  t174 = (v6733 >> 0x27)
  t175 = zext<?>(v6845)
  t176 = zext<?>(v6861)
  t177 = (v6762 & v6520)
  t178 = zext<?>(v6885)
  t179 = zext<?>(v6894)
  t180 = (v6895 << 0x28)
  t181 = (v6870 - v6912)
  t182 = (v6920 + v6903)
  t183 = (v6772 - v6944)
  t184 = (v6973 ^ v6981)
  t185 = (v6983 - v6928)
  t186 = (v6990 - v6940)
  t187 = (v6940 + v6928)
  t188 = (v6952 * v6667)
  t189 = (v6998 - v7014)
  t190 = (v7006 + v7014)
  t191 = (v7018 * v6651)
  t192 = (v7026 + v7034)
  t193 = (v7099 ^ v6981)
  t194 = (v7125 - v7118)
  t195 = (v7141 - v7118)
  t196 = (v7127 - v7167)
  t197 = (v7185 - v7165)
  t198 = (v7165 + v7159)
  t199 = (v7192 - v7159)
  t200 = (v7175 * v7216)
  t201 = (v7200 + v7218)
  t202 = (v7208 - v7218)
  t203 = (v7238 + v7230)
  t204 = (v7240 * v6651)
  t205 = (v7248 + v7222)
  t206 = (v7271 - v7273)
  t207 = (v7285 | v7216)
  t208 = (v7292 | v6651)
  t209 = (v7306 * v7275)
  t210 = (v7313 + v7273)
  t211 = (v7080 - v7336)
  t212 = (v7354 - v7336)
  t213 = (v7358 - v7346)
  t214 = (v7376 + v7368)
  t215 = (v7378 * v7216)
  t216 = (v7386 + v7346)
  t217 = (v7366 + v7390)
  t218 = -(v7390)
  t219 = (v7406 * v6651)
  t220 = (v7414 + v7398)
  t221 = (v7437 - v7118)
  t222 = (v7453 | v7350)
  t223 = (v7464 - v7118)
  t224 = (v7474 * v7457)
  t225 = (v7486 + v7482)
  t226 = (v7496 - v7482)
  t227 = (v7512 * v6651)
  t228 = (v7520 + v7504)
  t229 = concat(0xebd9b8022a3dd9, ((v6207 == 1) ? 0x1 : 0x0))
  t230 = concat(0xebd9b8022a3dd9, (((v6207 == 1) ? 0x1 : 0x0) & ((v6099 == 1) ? 0x1 : 0x0)))
  t231 = concat(0xebd9b8022a3dd9, ((((v6207 == 1) ? 0x1 : 0x0) & ((v6099 == 1) ? 0x1 : 0x0)) & ((v5992 == 1) ? 0x1 : 0x0)))
  t232 = zext<?>(v7606)
  t233 = zext<?>(v7609)
  t234 = zext<?>(v7617)
  t235 = (v7751 * v7455)
  t236 = (v7761 - v7769)
  t237 = (v7775 + v7681)
  t238 = (v7783 * v6651)
  t239 = (v7805 + v7769)
  t240 = (v7813 + v7791)
  t241 = concat(0x25aa3cef2a41b2, ((v5665 == 1) ? 0x1 : 0x0))
  t242 = concat(0x25aa3cef2a41b2, (((v5665 == 1) ? 0x1 : 0x0) & ((v5563 == 1) ? 0x1 : 0x0)))
  t243 = concat(0x25aa3cef2a41b2, ((((v5665 == 1) ? 0x1 : 0x0) & ((v5563 == 1) ? 0x1 : 0x0)) & ((v5470 == 1) ? 0x1 : 0x0)))
  t244 = zext<?>(v7856)
  t245 = zext<?>(v7869)
  t246 = zext<?>(v7872)
  t247 = (v7916 | v7873)
  t248 = (v7923 | v7618)
  t249 = (v7944 * v7937)
  t250 = (v7937 * v3004)
  t251 = extract<127:64>((zext<?>(v7937) * 0x8bd852fdae4debc2))
  t252 = (v7951 + v7946)
  t253 = (v7950 + v4014)
  t254 = (v7955 + zext<?>(v7965))
  t255 = (v8003 + v5724)
  t256 = (v8075 * v7773)
  t257 = (v8065 - v8083)
  t258 = (v8095 + v8087)
  t259 = (v8087 - v8105)
  t260 = (v8119 + v8117)
  t261 = (v8121 * v6358)
  t262 = (v8141 + v8083)
  t263 = (v8149 + v8105)
  t264 = (v8157 + v8129)
  t265 = (v8173 + v8165)
  t266 = (v8175 + v6380)
  t267 = zext<?>(v8275)
  t268 = (v8382 * v8380)
  t269 = (v8388 >> 0x20)
  t270 = (v8397 >> 0x3c)
  t271 = (v8390 >> (zext<64>(extract<7:0>(v8399)) & 0x3f))
  t272 = (v8406 ^ v8384)
  t273 = (v8413 * v8380)
  t274 = (v8420 ^ v8378)
  t275 = (v8431 * v8424)
  t276 = -(v8433)
  t277 = (v8449 * v8424)
  t278 = -(v8451)
  t279 = (v8467 * v8424)
  t280 = -(v8469)
  t281 = (v8485 * v8424)
  t282 = -(v8487)
  t283 = (v8503 * v8424)
  t284 = (v8509 ^ v8378)
  t285 = (v8511 ^ v8505)
  t286 = (v8525 * v8424)
  t287 = (v8531 - v8527)
  t288 = extract<63:56>(v2059)
  t289 = extract<55:48>(v2059)
  t290 = extract<47:40>(v2059)
  t291 = extract<39:32>(v2059)
  t292 = extract<31:24>(v2059)
  t293 = extract<23:16>(v2059)
  t294 = extract<15:8>(v2059)
  t295 = extract<63:56>(v2050)
  t296 = extract<55:48>(v2050)
  t297 = extract<47:40>(v2050)
  t298 = extract<39:32>(v2050)
  t299 = extract<31:24>(v2050)
  t300 = extract<23:16>(v2050)
  t301 = extract<15:8>(v2050)
  t302 = extract<63:56>(v2056)
  t303 = extract<55:48>(v2056)
  t304 = extract<47:40>(v2056)
  t305 = extract<39:32>(v2056)
  t306 = extract<31:24>(v2056)
  t307 = extract<23:16>(v2056)
  t308 = extract<15:8>(v2056)
  t309 = extract<63:56>(v2048)
  t310 = extract<55:48>(v2048)
  t311 = extract<47:40>(v2048)
  t312 = extract<39:32>(v2048)
  t313 = extract<31:24>(v2048)
  t314 = extract<23:16>(v2048)
  t315 = extract<15:8>(v2048)
  t316 = extract<63:56>(v2049)
  t317 = extract<55:48>(v2049)
  t318 = extract<47:40>(v2049)
  t319 = extract<39:32>(v2049)
  t320 = extract<31:24>(v2049)
  t321 = extract<23:16>(v2049)
  t322 = extract<15:8>(v2049)
  t323 = extract<63:56>(v2055)
  t324 = extract<55:48>(v2055)
  t325 = extract<47:40>(v2055)
  t326 = extract<39:32>(v2055)
  t327 = extract<31:24>(v2055)
  t328 = extract<23:16>(v2055)
  t329 = extract<15:8>(v2055)
  t330 = extract<63:56>(v2054)
  t331 = extract<55:48>(v2054)
  t332 = extract<47:40>(v2054)
  t333 = extract<39:32>(v2054)
  t334 = extract<31:24>(v2054)
  t335 = extract<23:16>(v2054)
  t336 = extract<15:8>(v2054)
  t337 = extract<63:56>(v2051)
  t338 = extract<55:48>(v2051)
  t339 = extract<47:40>(v2051)
  t340 = extract<39:32>(v2051)
  t341 = extract<31:24>(v2051)
  t342 = extract<23:16>(v2051)
  t343 = extract<15:8>(v2051)
  t344 = extract<63:56>(v2247)
  t345 = extract<55:48>(v2247)
  t346 = extract<47:40>(v2247)
  t347 = extract<39:32>(v2247)
  t348 = extract<31:24>(v2247)
  t349 = extract<23:16>(v2247)
  t350 = extract<15:8>(v2247)
  t351 = extract<63:56>(v2058)
  t352 = extract<55:48>(v2058)
  t353 = extract<47:40>(v2058)
  t354 = extract<39:32>(v2058)
  t355 = extract<31:24>(v2058)
  t356 = extract<23:16>(v2058)
  t357 = extract<15:8>(v2058)
  t358 = extract<63:56>(v2053)
  t359 = extract<55:48>(v2053)
  t360 = extract<47:40>(v2053)
  t361 = extract<39:32>(v2053)
  t362 = extract<31:24>(v2053)
  t363 = extract<23:16>(v2053)
  t364 = extract<15:8>(v2053)
  t365 = extract<63:56>(v2057)
  t366 = extract<55:48>(v2057)
  t367 = extract<47:40>(v2057)
  t368 = extract<39:32>(v2057)
  t369 = extract<31:24>(v2057)
  t370 = extract<23:16>(v2057)
  t371 = extract<15:8>(v2057)
  t372 = extract<63:56>(v3383)
  t373 = extract<55:48>(v3383)
  t374 = extract<47:40>(v3383)
  t375 = extract<39:32>(v3383)
  t376 = extract<31:24>(v3383)
  t377 = extract<23:16>(v3383)
  t378 = extract<15:8>(v3383)
  t379 = extract<63:56>(v3410)
  t380 = extract<55:48>(v3410)
  t381 = extract<47:40>(v3410)
  t382 = extract<39:32>(v3410)
  t383 = extract<31:24>(v3410)
  t384 = extract<23:16>(v3410)
  t385 = extract<15:8>(v3410)
  t386 = extract<63:56>(v3439)
  t387 = extract<55:48>(v3439)
  t388 = extract<47:40>(v3439)
  t389 = extract<39:32>(v3439)
  t390 = extract<31:24>(v3439)
  t391 = extract<23:16>(v3439)
  t392 = extract<15:8>(v3439)
  t393 = extract<63:56>(v3537)
  t394 = extract<55:48>(v3537)
  t395 = extract<47:40>(v3537)
  t396 = extract<39:32>(v3537)
  t397 = extract<31:24>(v3537)
  t398 = extract<23:16>(v3537)
  t399 = extract<15:8>(v3537)
  t400 = extract<63:56>(v3425)
  t401 = extract<55:48>(v3425)
  t402 = extract<47:40>(v3425)
  t403 = extract<39:32>(v3425)
  t404 = extract<31:24>(v3425)
  t405 = extract<23:16>(v3425)
  t406 = extract<15:8>(v3425)
  t407 = extract<63:56>(v3609)
  t408 = extract<55:48>(v3609)
  t409 = extract<47:40>(v3609)
  t410 = extract<39:32>(v3609)
  t411 = extract<31:24>(v3609)
  t412 = extract<23:16>(v3609)
  t413 = extract<15:8>(v3609)
  t414 = (v3600 - v3591)
  t415 = (extract<31:0>(v3626) + zext<?>(v3635))
  t416 = extract<63:56>(v3681)
  t417 = extract<55:48>(v3681)
  t418 = extract<47:40>(v3681)
  t419 = extract<39:32>(v3681)
  t420 = extract<31:24>(v3681)
  t421 = extract<23:16>(v3681)
  t422 = extract<15:8>(v3681)
  t423 = extract<63:56>(v3764)
  t424 = extract<55:48>(v3764)
  t425 = extract<47:40>(v3764)
  t426 = extract<39:32>(v3764)
  t427 = extract<31:24>(v3764)
  t428 = extract<23:16>(v3764)
  t429 = extract<15:8>(v3764)
  t430 = extract<63:56>(v3790)
  t431 = extract<55:48>(v3790)
  t432 = extract<47:40>(v3790)
  t433 = extract<39:32>(v3790)
  t434 = extract<31:24>(v3790)
  t435 = extract<23:16>(v3790)
  t436 = extract<15:8>(v3790)
  t437 = extract<63:56>(v3803)
  t438 = extract<55:48>(v3803)
  t439 = extract<47:40>(v3803)
  t440 = extract<39:32>(v3803)
  t441 = extract<31:24>(v3803)
  t442 = extract<23:16>(v3803)
  t443 = extract<15:8>(v3803)
  t444 = extract<63:56>(v3816)
  t445 = extract<55:48>(v3816)
  t446 = extract<47:40>(v3816)
  t447 = extract<39:32>(v3816)
  t448 = extract<31:24>(v3816)
  t449 = extract<23:16>(v3816)
  t450 = extract<15:8>(v3816)
  t451 = extract<63:56>(v3833)
  t452 = extract<55:48>(v3833)
  t453 = extract<47:40>(v3833)
  t454 = extract<39:32>(v3833)
  t455 = extract<31:24>(v3833)
  t456 = extract<23:16>(v3833)
  t457 = extract<15:8>(v3833)
  t458 = extract<63:56>(v3829)
  t459 = extract<55:48>(v3829)
  t460 = extract<47:40>(v3829)
  t461 = extract<39:32>(v3829)
  t462 = extract<31:24>(v3829)
  t463 = extract<23:16>(v3829)
  t464 = extract<15:8>(v3829)
  t465 = extract<63:56>(v4637)
  t466 = extract<55:48>(v4637)
  t467 = extract<47:40>(v4637)
  t468 = extract<39:32>(v4637)
  t469 = extract<31:24>(v4637)
  t470 = extract<23:16>(v4637)
  t471 = extract<15:8>(v4637)
  t472 = extract<63:56>(v4664)
  t473 = extract<55:48>(v4664)
  t474 = extract<47:40>(v4664)
  t475 = extract<39:32>(v4664)
  t476 = extract<31:24>(v4664)
  t477 = extract<23:16>(v4664)
  t478 = extract<15:8>(v4664)
  t479 = extract<63:56>(v5027)
  t480 = extract<55:48>(v5027)
  t481 = extract<47:40>(v5027)
  t482 = extract<39:32>(v5027)
  t483 = extract<31:24>(v5027)
  t484 = extract<23:16>(v5027)
  t485 = extract<15:8>(v5027)
  t486 = extract<63:56>(v5118)
  t487 = extract<55:48>(v5118)
  t488 = extract<47:40>(v5118)
  t489 = extract<39:32>(v5118)
  t490 = extract<31:24>(v5118)
  t491 = extract<23:16>(v5118)
  t492 = extract<15:8>(v5118)
  t493 = (v5455 - v5462)
  t494 = ((v5470 == 1) ? 0x1 : 0x0)
  t495 = extract<63:56>(v5522)
  t496 = extract<55:48>(v5522)
  t497 = extract<47:40>(v5522)
  t498 = extract<39:32>(v5522)
  t499 = extract<31:24>(v5522)
  t500 = extract<23:16>(v5522)
  t501 = extract<15:8>(v5522)
  t502 = (v5548 - v5555)
  t503 = ((v5563 == 1) ? 0x1 : 0x0)
  t504 = (v5650 - v5657)
  t505 = ((v5665 == 1) ? 0x1 : 0x0)
  t506 = extract<63:56>(v5724)
  t507 = extract<55:48>(v5724)
  t508 = extract<47:40>(v5724)
  t509 = extract<39:32>(v5724)
  t510 = extract<31:24>(v5724)
  t511 = extract<23:16>(v5724)
  t512 = extract<15:8>(v5724)
  t513 = extract<31:0>(v5565)
  t514 = ((((v5563 == 1) ? 0x1 : 0x0) & ((v5470 == 1) ? 0x1 : 0x0)) & ((v5665 == 1) ? 0x1 : 0x0))
  t515 = zext<?>(v5889)
  t516 = (v5890 & 0x1)
  t517 = extract<63:56>(v5894)
  t518 = extract<55:48>(v5894)
  t519 = extract<47:40>(v5894)
  t520 = extract<39:32>(v5894)
  t521 = extract<31:24>(v5893)
  t522 = extract<23:16>(v5893)
  t523 = extract<15:8>(v5893)
  t524 = (v5977 - v5984)
  t525 = (v6084 - v6091)
  t526 = (v6192 - v6199)
  t527 = ((((v6099 == 1) ? 0x1 : 0x0) & ((v5992 == 1) ? 0x1 : 0x0)) & ((v6207 == 1) ? 0x1 : 0x0))
  t528 = zext<?>(v6353)
  t529 = (v6354 & 0x1)
  t530 = extract<63:56>(v6358)
  t531 = extract<55:48>(v6358)
  t532 = extract<47:40>(v6358)
  t533 = extract<39:32>(v6358)
  t534 = extract<31:24>(v6357)
  t535 = extract<23:16>(v6357)
  t536 = extract<15:8>(v6357)
  t537 = extract<63:56>(v6380)
  t538 = extract<55:48>(v6380)
  t539 = extract<47:40>(v6380)
  t540 = extract<39:32>(v6380)
  t541 = extract<31:24>(v6380)
  t542 = extract<23:16>(v6380)
  t543 = extract<15:8>(v6380)
  t544 = extract<31:0>(v6403)
  t545 = (v6405 & 0xfffff)
  t546 = (v6408 + v6408)
  t547 = (extract<31:0>(v6468) & 0xfffff)
  t548 = extract<31:0>(v6483)
  t549 = (v6490 & 0x1)
  t550 = extract<31:0>((v6494 + (v6476 * 0x2)))
  t551 = (extract<31:0>(v6483) & 0x1e00000)
  t552 = (v6504 | v6501)
  t553 = (v6438 - v6417)
  t554 = (v6512 + zext<?>(v6549))
  t555 = (v6555 & extract<31:0>(v6540))
  t556 = (v6533 - v6526)
  t557 = ((v6555 + extract<31:0>(v6540)) + zext<?>(v6576))
  t558 = (v6533 - v6591)
  t559 = (v6582 - (v6566 + zext<?>(v6600)))
  t560 = extract<63:56>(v6388)
  t561 = extract<55:48>(v6388)
  t562 = extract<47:40>(v6388)
  t563 = extract<39:32>(v6388)
  t564 = extract<31:24>(v6388)
  t565 = extract<23:16>(v6388)
  t566 = extract<15:8>(v6388)
  t567 = extract<63:56>(v6699)
  t568 = extract<55:48>(v6699)
  t569 = extract<47:40>(v6699)
  t570 = extract<39:32>(v6699)
  t571 = extract<31:24>(v6699)
  t572 = extract<23:16>(v6699)
  t573 = extract<15:8>(v6699)
  t574 = (extract<31:0>(v6838) & 0x78e38d)
  t575 = (v6822 - v6815)
  t576 = (extract<31:0>(v6831) + zext<?>(v6855))
  t577 = (v6822 - v6870)
  t578 = (v6861 - (v6845 + zext<?>(v6879)))
  t579 = (v6885 + 0xffbc71c6)
  t580 = extract<63:56>(v7038)
  t581 = extract<55:48>(v7038)
  t582 = extract<47:40>(v7038)
  t583 = extract<39:32>(v7038)
  t584 = extract<31:24>(v7038)
  t585 = extract<23:16>(v7038)
  t586 = extract<15:8>(v7038)
  t587 = extract<63:56>(v7252)
  t588 = extract<55:48>(v7252)
  t589 = extract<47:40>(v7252)
  t590 = extract<39:32>(v7252)
  t591 = extract<31:24>(v7252)
  t592 = extract<23:16>(v7252)
  t593 = extract<15:8>(v7252)
  t594 = extract<63:56>(v7317)
  t595 = extract<55:48>(v7317)
  t596 = extract<47:40>(v7317)
  t597 = extract<39:32>(v7317)
  t598 = extract<31:24>(v7317)
  t599 = extract<23:16>(v7317)
  t600 = extract<15:8>(v7317)
  t601 = extract<63:56>(v7418)
  t602 = extract<55:48>(v7418)
  t603 = extract<47:40>(v7418)
  t604 = extract<39:32>(v7418)
  t605 = extract<31:24>(v7418)
  t606 = extract<23:16>(v7418)
  t607 = extract<15:8>(v7418)
  t608 = extract<63:56>(v7532)
  t609 = extract<55:48>(v7532)
  t610 = extract<47:40>(v7532)
  t611 = extract<39:32>(v7532)
  t612 = extract<31:24>(v7532)
  t613 = extract<23:16>(v7532)
  t614 = extract<15:8>(v7532)
  t615 = ((((v6207 == 1) ? 0x1 : 0x0) & ((v6099 == 1) ? 0x1 : 0x0)) & ((v5992 == 1) ? 0x1 : 0x0))
  t616 = zext<?>(v7605)
  t617 = (v7606 | 0xfddc8d83)
  t618 = (v7609 & 0x1)
  t619 = extract<63:56>(v7821)
  t620 = extract<55:48>(v7821)
  t621 = extract<47:40>(v7821)
  t622 = extract<39:32>(v7821)
  t623 = extract<31:24>(v7821)
  t624 = extract<23:16>(v7821)
  t625 = extract<15:8>(v7821)
  t626 = extract<31:0>(v7849)
  t627 = ((((v5665 == 1) ? 0x1 : 0x0) & ((v5563 == 1) ? 0x1 : 0x0)) & ((v5470 == 1) ? 0x1 : 0x0))
  t628 = zext<?>(v7868)
  t629 = (v7869 & 0x1)
  t630 = extract<63:56>(v7963)
  t631 = extract<55:48>(v7963)
  t632 = extract<47:40>(v7963)
  t633 = extract<39:32>(v7963)
  t634 = extract<31:24>(v7963)
  t635 = extract<23:16>(v7963)
  t636 = extract<15:8>(v7963)
  t637 = extract<63:56>(v7971)
  t638 = extract<55:48>(v7971)
  t639 = extract<47:40>(v7971)
  t640 = extract<39:32>(v7971)
  t641 = extract<31:24>(v7971)
  t642 = extract<23:16>(v7971)
  t643 = extract<15:8>(v7971)
  t644 = extract<63:56>(v8011)
  t645 = extract<55:48>(v8011)
  t646 = extract<47:40>(v8011)
  t647 = extract<39:32>(v8011)
  t648 = extract<31:24>(v8011)
  t649 = extract<23:16>(v8011)
  t650 = extract<15:8>(v8011)
  t651 = concat(v7991, v7992, v7993, v7994, v7995, v7996, v7997, v7998, v7980, v7981, v7982, v7983, v7984, v7985, v7986, v7987)
  t652 = extract<63:56>(v8239)
  t653 = extract<55:48>(v8239)
  t654 = extract<47:40>(v8239)
  t655 = extract<39:32>(v8239)
  t656 = extract<31:24>(v8239)
  t657 = extract<23:16>(v8239)
  t658 = extract<15:8>(v8239)
  t659 = extract<63:56>(v8243)
  t660 = extract<55:48>(v8243)
  t661 = extract<47:40>(v8243)
  t662 = extract<39:32>(v8243)
  t663 = extract<31:24>(v8243)
  t664 = extract<23:16>(v8243)
  t665 = extract<15:8>(v8243)
  t666 = extract<63:56>(v8259)
  t667 = extract<55:48>(v8259)
  t668 = extract<47:40>(v8259)
  t669 = extract<39:32>(v8259)
  t670 = extract<31:24>(v8259)
  t671 = extract<23:16>(v8259)
  t672 = extract<15:8>(v8259)
  t673 = extract<63:56>(v8217)
  t674 = extract<55:48>(v8217)
  t675 = extract<47:40>(v8217)
  t676 = extract<39:32>(v8217)
  t677 = extract<31:24>(v8217)
  t678 = extract<23:16>(v8217)
  t679 = extract<15:8>(v8217)
  t680 = extract<63:56>(v8251)
  t681 = extract<55:48>(v8251)
  t682 = extract<47:40>(v8251)
  t683 = extract<39:32>(v8251)
  t684 = extract<31:24>(v8251)
  t685 = extract<23:16>(v8251)
  t686 = extract<15:8>(v8251)
  t687 = extract<7:0>(v8527)
  t688 = (0x2 * extract<7:0>(v8527))
  t689 = (0x3 * extract<7:0>(v8527))
  t690 = (0x4 * extract<7:0>(v8527))
  t691 = (0x5 * extract<7:0>(v8527))
  t692 = (0x6 * extract<7:0>(v8527))
  t693 = (0x7 * extract<7:0>(v8527))
  t694 = (0x8 * extract<7:0>(v8527))
  t695 = (0x9 * extract<7:0>(v8527))
  t696 = (0xa * extract<7:0>(v8527))
  t697 = (0xb * extract<7:0>(v8527))
  t698 = (0xc * extract<7:0>(v8527))
  t699 = (0xd * extract<7:0>(v8527))
  t700 = (0xe * extract<7:0>(v8527))
  t701 = (0xf * extract<7:0>(v8527))
  t702 = (0x10 * extract<7:0>(v8527))
  t703 = (0x11 * extract<7:0>(v8527))
  t704 = (0x12 * extract<7:0>(v8527))
  t705 = (0x13 * extract<7:0>(v8527))
  t706 = (0x14 * extract<7:0>(v8527))
  t707 = (0x15 * extract<7:0>(v8527))
  t708 = (0x16 * extract<7:0>(v8527))
  t709 = (0x17 * extract<7:0>(v8527))
  t710 = (0x18 * extract<7:0>(v8527))
  t711 = (0x19 * extract<7:0>(v8527))
  t712 = (0x1a * extract<7:0>(v8527))
  t713 = (0x1b * extract<7:0>(v8527))
  t714 = (0x1c * extract<7:0>(v8527))
  t715 = (0x1d * extract<7:0>(v8527))
  t716 = (0x1e * extract<7:0>(v8527))
  t717 = (0x1f * extract<7:0>(v8527))
  t718 = (0x20 * extract<7:0>(v8527))
  t719 = (0x21 * extract<7:0>(v8527))
  t720 = (0x22 * extract<7:0>(v8527))
  t721 = (0x23 * extract<7:0>(v8527))
  t722 = (0x24 * extract<7:0>(v8527))
  t723 = (0x25 * extract<7:0>(v8527))
  t724 = (0x26 * extract<7:0>(v8527))
  t725 = (0x27 * extract<7:0>(v8527))
  t726 = (0x28 * extract<7:0>(v8527))
  t727 = (0x29 * extract<7:0>(v8527))
  t728 = (0x2a * extract<7:0>(v8527))
  t729 = (0x2b * extract<7:0>(v8527))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180f39d8c: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x18178af89: mov rbp, rsp
    rbp = v2783;

    // 0x18178af93: mov r9, r12
    r9 = v2673;

    // 0x18178af96: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2398;

    // 0x18178af9e: mov r12, qword ptr [r12 + 0x1a0]
    r12 = v2744;

    // 0x18178afba: mov rcx, r11
    rcx = v2820;

    // 0x18178afc0: mov rax, rcx
    rax = v2824;

    // 0x18178afc3: mov rsi, rcx
    rsi = v2824;

    // 0x18178b01d: or r10, r13
    r10 = v2871;

    // 0x18178b020: imul rcx, r10
    rcx = v2846;

    // 0x18178b024: mov rbx, r10
    rbx = v2933;

    // 0x18178b05f: add rax, r8
    rax = v2984;

    // 0x18178b070: adc rax, r10
    rax = v2994;

    // 0x18178b087: mov rdx, rsi
    rdx = v2834;

    // 0x18178b08a: mov rcx, rsi
    rcx = v2834;

    // 0x18178b09d: imul rsi, rbx
    rsi = v3067;

    // 0x18178b0a1: mov rax, rdi
    rax = v2807;

    // 0x18178b0be: mov rsi, rdx
    rsi = v3053;

    // 0x18178b0d1: imul rdi, rbx
    rdi = v3129;

    // 0x18178b0ef: mov rsi, rdx
    rsi = v3053;

    // 0x18178b102: imul rdi, rbx
    rdi = v3189;

    // 0x18178b121: mov rsi, rdx
    rsi = v3053;

    // 0x18178b134: imul rdi, rbx
    rdi = v3260;

    // 0x18178b156: mov rsi, rdx
    rsi = v3053;

    // 0x18178b169: imul rdi, rbx
    rdi = v3331;

    // 0x18178b170: mov rdx, rax
    rdx = v3079;

    // 0x18178b181: mov rsi, qword ptr [r9 + 0xf0]
    rsi = v2247;

    // 0x18178b18f: mov rax, r11
    rax = v2820;

    // 0x18178b192: sub rsi, r11
    rsi = t1;

    // 0x18178b195: mov r15, r13
    r15 = v2871;

    // 0x18178b198: mov rcx, r13
    rcx = v2871;

    // 0x18178b19b: imul rcx, rsi
    rcx = v3398;

    // 0x18178b1a3: mov r11, qword ptr [r9 + 8]
    r11 = v2059;

    // 0x18178b1a7: mov rcx, r11
    rcx = v3425;

    // 0x18178b1aa: sub rcx, rax
    rcx = t2;

    // 0x18178b1ad: mov r13, rax
    r13 = v3396;

    // 0x18178b1b0: imul rcx, r15
    rcx = v3429;

    // 0x18178b204: imul rax, rsi
    rax = v3398;

    // 0x18178b208: add rax, r13
    rax = t3;

    // 0x18178b20b: mov rdi, rdx
    rdi = v3351;

    // 0x18178b20e: sub rdi, rax
    rdi = t4;

    // 0x18178b211: mov rdx, rax
    rdx = v3537;

    // 0x18178b218: add rbx, rdi
    rbx = t5;

    // 0x18178b225: mov rax, r11
    rax = v3425;

    // 0x18178b22c: and r11, rdi
    r11 = t6;

    // 0x18178b22f: lea rcx, [rax + 8]
    rcx = t7;

    // 0x18178b233: and rcx, rdi
    rcx = t8;

    // 0x18178b236: mov r13, qword ptr [rbp - 0x40]
    r13 = v2890;

    // 0x18178b23a: imul rbx, r13
    rbx = v3568;

    // 0x18178b242: mov rdi, rax
    rdi = v3578;

    // 0x18178b245: shr rdi, 0x21
    rdi = t9;

    // 0x18178b24c: adc edi, 0
    rdi = t10;

    // 0x18178b24f: shl rdi, 0x21
    rdi = t11;

    // 0x18178b253: sub rcx, rdx
    rcx = t12;

    // 0x18178b256: add rcx, rdi
    rcx = t13;

    // 0x18178b259: sub rcx, rbx
    rcx = t14;

    // 0x18178b25c: imul rcx, r15
    rcx = v3673;

    // 0x18178b272: add r8, rax
    r8 = v2984;

    // 0x18178b283: adc r10, rax
    r10 = v2994;

    // 0x18178b286: mov rax, qword ptr [r9]
    rax = v2710;

    // 0x18178b290: mov rax, r9
    rax = v2805;

    // 0x18178b29a: mov rcx, qword ptr [r9 + 0x38]
    rcx = v2050;

    // 0x18178b2a2: mov r11, qword ptr [r9 + 0x50]
    r11 = v2234;

    // 0x18178b2ad: mov rcx, qword ptr [r9 + 0x78]
    rcx = v2048;

    // 0x18178b2b8: mov rcx, qword ptr [r9 + 0x80]
    rcx = v2049;

    // 0x18178b2c6: mov rcx, qword ptr [r9 + 0xa0]
    rcx = v2055;

    // 0x18178b2d4: mov rbx, qword ptr [r9 + 0xb8]
    rbx = v2054;

    // 0x18178b2e2: mov r9, qword ptr [r9 + 0x120]
    r9 = v2058;

    // 0x18178b2f0: mov rdx, qword ptr [rax + 0x170]
    rdx = v2411;

    // 0x18178b2fe: mov r9, qword ptr [rax + 0x198]
    r9 = v2729;

    // 0x18178b31a: imul r10, r13
    r10 = v3730;

    // 0x18178b31e: imul r8, r13
    r8 = v3709;

    // 0x18178b336: mov rcx, qword ptr [rbp - 0x38]
    rcx = v2964;

    // 0x18178b357: sbb r14, r10
    r14 = v3927;

    // 0x18178b37e: mov rdx, qword ptr [rbp - 0x98]
    rdx = v3089;

    // 0x18178b3c9: mov rcx, qword ptr [rbp - 0x90]
    rcx = v3149;

    // 0x18178b3d4: add r8, rax
    r8 = v3990;

    // 0x18178b3f2: mov rcx, qword ptr [rbp - 0x78]
    rcx = v3053;

    // 0x18178b3f9: mov r9, rax
    r9 = v4123;

    // 0x18178b409: imul rax, qword ptr [rbp - 0x88]
    rax = v4144;

    // 0x18178b411: mov rbx, rax
    rbx = v4152;

    // 0x18178b43f: add rax, rsi
    rax = t15;

    // 0x18178b44c: add rcx, rax
    rcx = t16;

    // 0x18178b45c: mov rdx, r11
    rdx = v3777;

    // 0x18178b46c: imul rcx, qword ptr [rbp - 0xb0]
    rcx = v4207;

    // 0x18178b474: sub rdx, rcx
    rdx = t17;

    // 0x18178b481: add r14, rdx
    r14 = t18;

    // 0x18178b484: imul r14, r13
    r14 = v4258;

    // 0x18178b488: add r14, rcx
    r14 = t19;

    // 0x18178b49f: mov rcx, r9
    rcx = v4278;

    // 0x18178b4a2: mov r11, r9
    r11 = v4278;

    // 0x18178b4c9: mov r9, rcx
    r9 = v4330;

    // 0x18178b4cc: imul rdx, r13
    rdx = v4320;

    // 0x18178b4da: mov r8, rdi
    r8 = v3831;

    // 0x18178b4e4: mov rcx, r8
    rcx = v4355;

    // 0x18178b4eb: mov rax, r8
    rax = v4355;

    // 0x18178b4f2: shr rax, cl
    rax = v4370;

    // 0x18178b510: mov rsi, rdi
    rsi = v3831;

    // 0x18178b51a: mov rcx, rsi
    rcx = v4425;

    // 0x18178b521: mov r8, rsi
    r8 = v4425;

    // 0x18178b54c: mov r9, rdi
    r9 = v3831;

    // 0x18178b556: mov rcx, r9
    rcx = v4493;

    // 0x18178b55d: mov rsi, r9
    rsi = v4493;

    // 0x18178b57b: mov r9, rdi
    r9 = v3831;

    // 0x18178b585: mov rcx, r9
    rcx = v4551;

    // 0x18178b58c: mov r10, r9
    r10 = v4551;

    // 0x18178b5c4: lea rsi, [r14 + rbp]
    rsi = t20;

    // 0x18178b5c8: add rsi, -0x100
    rsi = t21;

    // 0x18178b5d6: neg r14
    r14 = t22;

    // 0x18178b5d9: imul r14, r15
    r14 = v4656;

    // 0x18178b5fe: mov rcx, rdi
    rcx = v4704;

    // 0x18178b605: mov r9, rdi
    r9 = v4704;

    // 0x18178b63b: mov r9, qword ptr [rbp - 0xd0]
    r9 = v3846;

    // 0x18178b642: mov rdi, r9
    rdi = v4783;

    // 0x18178b645: xor rdi, rdx
    rdi = v4781;

    // 0x18178b64c: mov rcx, rdi
    rcx = v4794;

    // 0x18178b653: mov rsi, rdi
    rsi = v4794;

    // 0x18178b66a: mov r8, r9
    r8 = v4783;

    // 0x18178b66d: mov r11, r9
    r11 = v4783;

    // 0x18178b670: xor r8, rdi
    r8 = v4830;

    // 0x18178b677: mov rcx, r8
    rcx = v4843;

    // 0x18178b67e: mov r9, r8
    r9 = v4843;

    // 0x18178b693: mov rbx, r12
    rbx = v2809;

    // 0x18178b69f: mov r10, qword ptr [rbp - 0xb0]
    r10 = v3501;

    // 0x18178b6b7: sub rdx, rax
    rdx = v4922;

    // 0x18178b6c1: imul rdx, rcx
    rdx = v4932;

    // 0x18178b6db: mov r14, rdi
    r14 = v4968;

    // 0x18178b6ef: mov r8, r11
    r8 = v4834;

    // 0x18178b6f2: mov r15, r11
    r15 = v4834;

    // 0x18178b6f5: xor r8, rdi
    r8 = v4983;

    // 0x18178b6fc: mov rcx, r8
    rcx = v4996;

    // 0x18178b703: mov r9, r8
    r9 = v4996;

    // 0x18178b717: mov r11, qword ptr [rbp - 0xb8]
    r11 = v3833;

    // 0x18178b71e: mov r12, qword ptr [rbp - 0x80]
    r12 = v3209;

    // 0x18178b73d: sete r11b
    r11 = t23;

    // 0x18178b74f: mov r8, r15
    r8 = v4987;

    // 0x18178b752: xor r8, rdi
    r8 = v5076;

    // 0x18178b759: mov rcx, r8
    rcx = v5087;

    // 0x18178b760: mov r9, r8
    r9 = v5087;

    // 0x18178b774: mov r13, qword ptr [rbp - 0x20]
    r13 = v3425;

    // 0x18178b778: mov r12, qword ptr [rbp - 0x10]
    r12 = v3291;

    // 0x18178b7b6: mov r9, r15
    r9 = v4987;

    // 0x18178b7b9: xor r9, rdi
    r9 = v5195;

    // 0x18178b7c0: mov rcx, r9
    rcx = v5206;

    // 0x18178b7c7: mov r10, r9
    r10 = v5206;

    // 0x18178b7db: add rdx, rax
    rdx = v4940;

    // 0x18178b7f5: mov r8, rax
    r8 = v5281;

    // 0x18178b806: mov r12, qword ptr [rbp - 0xa8]
    r12 = v3803;

    // 0x18178b80d: mov rdi, r12
    rdi = v5303;

    // 0x18178b810: xor rdi, rsi
    rdi = t24;

    // 0x18178b813: imul rdi, rsi
    rdi = t25;

    // 0x18178b817: mov rcx, rdi
    rcx = v5314;

    // 0x18178b81a: shr rcx, 0x3c
    rcx = t26;

    // 0x18178b81e: mov rax, rdi
    rax = v5314;

    // 0x18178b821: shr rax, 0x20
    rax = t27;

    // 0x18178b825: shr rax, cl
    rax = t28;

    // 0x18178b82c: add r14, rdx
    r14 = v5253;

    // 0x18178b82f: xor rax, rdi
    rax = t29;

    // 0x18178b832: imul rax, rsi
    rax = t30;

    // 0x18178b840: mov rsi, r12
    rsi = v5303;

    // 0x18178b843: mov r8, r12
    r8 = v5303;

    // 0x18178b846: xor rsi, rdx
    rsi = t31;

    // 0x18178b849: imul rsi, rdx
    rsi = t32;

    // 0x18178b84d: mov rcx, rsi
    rcx = v5379;

    // 0x18178b850: shr rcx, 0x3c
    rcx = t33;

    // 0x18178b854: mov rdi, rsi
    rdi = v5379;

    // 0x18178b857: shr rdi, 0x20
    rdi = t34;

    // 0x18178b85b: shr rdi, cl
    rdi = t35;

    // 0x18178b85e: xor rdi, rsi
    rdi = t36;

    // 0x18178b861: imul rdi, rdx
    rdi = t37;

    // 0x18178b865: mov rcx, qword ptr [rbp - 0x40]
    rcx = v2890;

    // 0x18178b882: imul r12, rcx
    r12 = v5430;

    // 0x18178b886: xor rdi, rax
    rdi = t38;

    // 0x18178b896: sete r9b
    r9 = t39;

    // 0x18178b8a8: mov rbx, r8
    rbx = v5370;

    // 0x18178b8ab: mov rsi, r8
    rsi = v5370;

    // 0x18178b8ae: xor rsi, rdx
    rsi = t40;

    // 0x18178b8b1: imul rsi, rdx
    rsi = t41;

    // 0x18178b8b5: mov rcx, rsi
    rcx = v5491;

    // 0x18178b8b8: shr rcx, 0x3c
    rcx = t42;

    // 0x18178b8bc: mov rdi, rsi
    rdi = v5491;

    // 0x18178b8bf: shr rdi, 0x20
    rdi = t43;

    // 0x18178b8c3: shr rdi, cl
    rdi = t44;

    // 0x18178b8d0: mov r8, qword ptr [rbp - 0xe8]
    r8 = v3383;

    // 0x18178b8d7: mov r10, qword ptr [rbp - 0x60]
    r10 = v3364;

    // 0x18178b8df: xor rdi, rsi
    rdi = t45;

    // 0x18178b8e2: imul rdi, rdx
    rdi = t46;

    // 0x18178b8e6: xor rdi, rax
    rdi = t47;

    // 0x18178b8f6: sete r8b
    r8 = t48;

    // 0x18178b908: mov rsi, rbx
    rsi = v5480;

    // 0x18178b90b: mov r11, rbx
    r11 = v5480;

    // 0x18178b90e: xor rsi, rdx
    rsi = t49;

    // 0x18178b911: imul rsi, rdx
    rsi = t50;

    // 0x18178b915: mov rcx, rsi
    rcx = v5584;

    // 0x18178b918: shr rcx, 0x3c
    rcx = t51;

    // 0x18178b91c: mov rdi, rsi
    rdi = v5584;

    // 0x18178b91f: shr rdi, 0x20
    rdi = t52;

    // 0x18178b923: shr rdi, cl
    rdi = t53;

    // 0x18178b926: mov rcx, qword ptr [rbp - 0x30]
    rcx = v3410;

    // 0x18178b93c: mov rbx, qword ptr [rbp - 0x18]
    rbx = v3439;

    // 0x18178b944: xor rdi, rsi
    rdi = t54;

    // 0x18178b947: imul rdi, rdx
    rdi = t55;

    // 0x18178b94b: xor rdi, rax
    rdi = t56;

    // 0x18178b95b: sete bl
    rbx = t57;

    // 0x18178b96b: mov rsi, r11
    rsi = v5575;

    // 0x18178b96e: xor rsi, rdx
    rsi = t58;

    // 0x18178b971: imul rsi, rdx
    rsi = t59;

    // 0x18178b975: mov rcx, rsi
    rcx = v5684;

    // 0x18178b978: shr rcx, 0x3c
    rcx = t60;

    // 0x18178b97c: mov rdi, rsi
    rdi = v5684;

    // 0x18178b97f: shr rdi, 0x20
    rdi = t61;

    // 0x18178b983: shr rdi, cl
    rdi = t62;

    // 0x18178b986: xor rdi, rsi
    rdi = t63;

    // 0x18178b989: imul rdi, rdx
    rdi = t64;

    // 0x18178b98d: xor rdi, rax
    rdi = t65;

    // 0x18178b994: mov rax, rdi
    rax = v5724;

    // 0x18178b997: sub rax, r14
    rax = t66;

    // 0x18178b99a: sub rax, r12
    rax = t67;

    // 0x18178b9a7: add r10, rax
    r10 = t68;

    // 0x18178b9b4: mov r11, r13
    r11 = v5118;

    // 0x18178b9b7: mov rdi, r13
    rdi = v5118;

    // 0x18178b9ba: xor rdi, rsi
    rdi = t69;

    // 0x18178b9bd: imul rdi, rsi
    rdi = t70;

    // 0x18178b9c1: mov rcx, rdi
    rcx = v5783;

    // 0x18178b9c4: shr rcx, 0x3c
    rcx = t71;

    // 0x18178b9c8: mov rdx, rdi
    rdx = v5783;

    // 0x18178b9cb: shr rdx, 0x20
    rdx = t72;

    // 0x18178b9cf: shr rdx, cl
    rdx = t73;

    // 0x18178b9dc: xor r13, r15
    r13 = t74;

    // 0x18178b9df: imul r13, r15
    r13 = t75;

    // 0x18178b9e3: mov rcx, r13
    rcx = v5821;

    // 0x18178b9e6: shr rcx, 0x3c
    rcx = t76;

    // 0x18178b9ea: mov rax, r13
    rax = v5821;

    // 0x18178b9ed: shr rax, 0x20
    rax = t77;

    // 0x18178b9f1: shr rax, cl
    rax = t78;

    // 0x18178b9f4: xor rdx, rdi
    rdx = t79;

    // 0x18178b9f7: imul rdx, rsi
    rdx = t80;

    // 0x18178b9fb: xor rax, r13
    rax = t81;

    // 0x18178b9fe: imul rax, r15
    rax = t82;

    // 0x18178ba02: mov ecx, r8d
    rcx = t83;

    // 0x18178ba05: and cl, r9b
    rcx = t84;

    // 0x18178ba08: and cl, bl
    rcx = t85;

    // 0x18178ba0a: movzx ecx, cl
    rcx = t86;

    // 0x18178ba0d: and ecx, dword ptr [rbp - 0x40]
    rcx = t87;

    // 0x18178ba14: imul r10, rcx
    r10 = t88;

    // 0x18178ba18: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v2809;

    // 0x18178ba27: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v3406;

    // 0x18178ba31: lea rsi, [r12 + r10]
    rsi = t89;

    // 0x18178ba35: add rsi, r14
    rsi = t90;

    // 0x18178ba42: sub rdi, rsi
    rdi = t91;

    // 0x18178ba4c: imul rdi, rcx
    rdi = v5952;

    // 0x18178ba50: xor rax, rdx
    rax = t92;

    // 0x18178ba60: mov rax, qword ptr [rbp - 0x28]
    rax = v3537;

    // 0x18178ba64: mov rcx, qword ptr [rbp - 0x58]
    rcx = v3609;

    // 0x18178ba68: lea r8, [rax + rcx]
    r8 = t93;

    // 0x18178ba8a: mov r9, r11
    r9 = v5772;

    // 0x18178ba8d: mov rax, r11
    rax = v5772;

    // 0x18178ba90: xor rax, r15
    rax = t94;

    // 0x18178ba93: imul rax, r15
    rax = t95;

    // 0x18178ba97: mov rcx, rax
    rcx = v6023;

    // 0x18178ba9a: shr rcx, 0x3c
    rcx = t96;

    // 0x18178ba9e: mov r13, rax
    r13 = v6023;

    // 0x18178baa1: shr r13, 0x20
    r13 = t97;

    // 0x18178baa5: shr r13, cl
    r13 = t98;

    // 0x18178baa8: mov rcx, qword ptr [rbp - 0x68]
    rcx = v3681;

    // 0x18178bab1: xor r13, rax
    r13 = t99;

    // 0x18178bab4: imul r13, r15
    r13 = t100;

    // 0x18178bab8: xor r13, rdx
    r13 = t101;

    // 0x18178bac8: sete r11b
    r11 = t102;

    // 0x18178bada: mov r8, r9
    r8 = v6012;

    // 0x18178badd: xor r8, rax
    r8 = t103;

    // 0x18178bae0: imul r8, rax
    r8 = t104;

    // 0x18178bae4: mov rcx, r8
    rcx = v6118;

    // 0x18178bae7: shr rcx, 0x3c
    rcx = t105;

    // 0x18178baeb: mov r15, r8
    r15 = v6118;

    // 0x18178baee: shr r15, 0x20
    r15 = t106;

    // 0x18178baf2: shr r15, cl
    r15 = t107;

    // 0x18178baff: mov rbx, qword ptr [rbp - 0x50]
    rbx = v4169;

    // 0x18178bb03: mov r13, qword ptr [rbp - 0x118]
    r13 = v4616;

    // 0x18178bb0e: mov rcx, qword ptr [rbp - 0x128]
    rcx = v4384;

    // 0x18178bb15: mov rbx, qword ptr [rbp - 0x120]
    rbx = v4637;

    // 0x18178bb1c: mov r13, qword ptr [rbp - 0x110]
    r13 = v4664;

    // 0x18178bb28: xor r15, r8
    r15 = t108;

    // 0x18178bb2b: imul r15, rax
    r15 = t109;

    // 0x18178bb2f: xor r15, rdx
    r15 = t110;

    // 0x18178bb3f: sete r15b
    r15 = t111;

    // 0x18178bb51: xor r9, rax
    r9 = t112;

    // 0x18178bb54: imul r9, rax
    r9 = t113;

    // 0x18178bb58: mov rcx, r9
    rcx = v6224;

    // 0x18178bb5b: shr rcx, 0x3c
    rcx = t114;

    // 0x18178bb5f: mov rbx, r9
    rbx = v6224;

    // 0x18178bb62: shr rbx, 0x20
    rbx = t115;

    // 0x18178bb66: shr rbx, cl
    rbx = t116;

    // 0x18178bb69: xor rbx, r9
    rbx = t117;

    // 0x18178bb6c: imul rbx, rax
    rbx = t118;

    // 0x18178bb70: xor rbx, rdx
    rbx = t119;

    // 0x18178bb73: sub rbx, r14
    rbx = t120;

    // 0x18178bb76: sub rbx, r12
    rbx = t121;

    // 0x18178bb79: sub rbx, r10
    rbx = t122;

    // 0x18178bb7c: sub rbx, rdi
    rbx = t123;

    // 0x18178bb89: add rax, rbx
    rax = t124;

    // 0x18178bb8c: add rsi, qword ptr [rbp - 0xf0]
    rsi = t125;

    // 0x18178bb93: add rsi, rdi
    rsi = t126;

    // 0x18178bba0: add rdx, rsi
    rdx = t127;

    // 0x18178bba3: and r11b, byte ptr [rbp - 0x28]
    r11 = t128;

    // 0x18178bba7: and r11b, r15b
    r11 = t129;

    // 0x18178bbaa: movzx r14d, r11b
    r14 = t130;

    // 0x18178bbae: and r14d, dword ptr [rbp - 0xa0]
    r14 = t131;

    // 0x18178bbb5: imul rax, r14
    rax = t132;

    // 0x18178bbbd: add rdx, rax
    rdx = t133;

    // 0x18178bbc0: mov r11, rdx
    r11 = v6380;

    // 0x18178bbcc: mov r10, qword ptr [rbp - 0x70]
    r10 = v3764;

    // 0x18178bbd0: mov ecx, r10d
    rcx = t134;

    // 0x18178bbd3: and ecx, edx
    rcx = t135;

    // 0x18178bbd5: add ecx, ecx
    rcx = t136;

    // 0x18178bbd7: mov rax, r10
    rax = v6403;

    // 0x18178bbda: and rax, 0xfffffffffff00000
    rax = t137;

    // 0x18178bbe0: lea r8, [rcx + rax*2]
    r8 = t138;

    // 0x18178bbee: and rdi, r8
    rdi = t139;

    // 0x18178bbf1: mov rbx, qword ptr [rbp - 0xa8]
    rbx = v3803;

    // 0x18178bbf8: lea rax, [r8 + rbx]
    rax = t140;

    // 0x18178bbfc: and r8, rbx
    r8 = t141;

    // 0x18178bbff: mov rsi, rax
    rsi = v6447;

    // 0x18178bc02: sub rax, r8
    rax = t142;

    // 0x18178bc05: mov r8, r10
    r8 = v6403;

    // 0x18178bc08: shr r8, 0x28
    r8 = t143;

    // 0x18178bc0c: and r8d, edx
    r8 = t144;

    // 0x18178bc0f: shr r10, 0x27
    r10 = t145;

    // 0x18178bc13: mov edx, r10d
    rdx = t146;

    // 0x18178bc16: and edx, 1
    rdx = t147;

    // 0x18178bc19: lea edx, [rdx + r8*2]
    rdx = t148;

    // 0x18178bc1d: and r10d, 0x1e00000
    r10 = t149;

    // 0x18178bc24: or r10d, edx
    r10 = t150;

    // 0x18178bc31: mov r9, rbx
    r9 = v6445;

    // 0x18178bc34: mov r8, rbx
    r8 = v6445;

    // 0x18178bc37: and r8, rdx
    r8 = t151;

    // 0x18178bc3a: and rsi, rdx
    rsi = t152;

    // 0x18178bc3d: shr r9, 0x28
    r9 = t153;

    // 0x18178bc44: adc r10d, 0
    r10 = t154;

    // 0x18178bc48: mov ecx, r10d
    rcx = t154;

    // 0x18178bc4b: and ecx, r9d
    rcx = t155;

    // 0x18178bc51: adc r10d, r9d
    r10 = t156;

    // 0x18178bc54: and rax, rdx
    rax = t157;

    // 0x18178bc5a: sbb r10d, ecx
    r10 = t158;

    // 0x18178bc5d: shl r10, 0x28
    r10 = t159;

    // 0x18178bc61: or r10, rax
    r10 = t160;

    // 0x18178bc71: or r14, qword ptr [rbp - 0x30]
    r14 = t161;

    // 0x18178bc75: mov rcx, qword ptr [rbp - 0x158]
    rcx = v2920;

    // 0x18178bc7c: or rcx, rsi
    rcx = v6633;

    // 0x18178bc7f: mov r13, qword ptr [rbp - 0x18]
    r13 = v5894;

    // 0x18178bc83: or rcx, r13
    rcx = v6667;

    // 0x18178bc86: or rcx, r14
    rcx = t162;

    // 0x18178bc89: mov r8, qword ptr [rbp - 0x20]
    r8 = v3425;

    // 0x18178bc8d: mov rsi, r8
    rsi = v6683;

    // 0x18178bc90: sub rsi, r10
    rsi = t163;

    // 0x18178bc93: imul rsi, rcx
    rsi = t164;

    // 0x18178bc97: add rsi, r10
    rsi = t165;

    // 0x18178bc9a: mov r12, qword ptr [rbp - 0x140]
    r12 = v2805;

    // 0x18178bcb4: mov r15, qword ptr [rbp - 0xd8]
    r15 = v3790;

    // 0x18178bcbb: and rdi, r15
    rdi = t166;

    // 0x18178bcbe: add rdi, rdi
    rdi = t167;

    // 0x18178bccb: add rsi, r15
    rsi = t168;

    // 0x18178bcce: mov r9, rsi
    r9 = v6752;

    // 0x18178bcd1: sub rsi, rdi
    rsi = t169;

    // 0x18178bcd4: mov rdi, r15
    rdi = v6733;

    // 0x18178bcd7: sub rdi, r8
    rdi = t170;

    // 0x18178bcda: mov rcx, r8
    rcx = v6683;

    // 0x18178bce9: mov rax, qword ptr [rbp - 0x10]
    rax = v5281;

    // 0x18178bced: or rbx, rax
    rbx = v6798;

    // 0x18178bcf0: mov r8, rbx
    r8 = v6800;

    // 0x18178bcf7: mov rax, r15
    rax = v6733;

    // 0x18178bcfa: and rax, rdx
    rax = t171;

    // 0x18178bcfd: and r9, rdx
    r9 = t172;

    // 0x18178bd00: mov r11, r15
    r11 = v6733;

    // 0x18178bd03: shr r11, 0x28
    r11 = t173;

    // 0x18178bd07: shr r15, 0x27
    r15 = t174;

    // 0x18178bd0b: and r15d, 0x78e38d
    r15 = t175;

    // 0x18178bd15: adc r11d, 0
    r11 = t176;

    // 0x18178bd19: and rsi, rdx
    rsi = t177;

    // 0x18178bd1f: sbb r11d, r15d
    r11 = t178;

    // 0x18178bd22: add r11d, 0xffbc71c6
    r11 = t179;

    // 0x18178bd29: shl r11, 0x28
    r11 = t180;

    // 0x18178bd2d: mov rax, rcx
    rax = v6780;

    // 0x18178bd30: add rax, r8
    rax = v6910;

    // 0x18178bd33: sub rsi, rax
    rsi = t181;

    // 0x18178bd36: mov r9, rax
    r9 = v6912;

    // 0x18178bd39: add rsi, r11
    rsi = t182;

    // 0x18178bd3c: mov rcx, qword ptr [rbp - 0x108]
    rcx = v5438;

    // 0x18178bd43: imul rsi, rcx
    rsi = v6930;

    // 0x18178bd47: add r8, rsi
    r8 = v6940;

    // 0x18178bd4a: sub rdi, r8
    rdi = t183;

    // 0x18178bd57: mov r10, qword ptr [rbp - 0xc8]
    r10 = v2809;

    // 0x18178bd6e: mov rax, qword ptr [rbp - 0xb8]
    rax = v3833;

    // 0x18178bd75: xor r8, rax
    r8 = t184;

    // 0x18178bd78: sub r8, r9
    r8 = t185;

    // 0x18178bd7b: sub r8, rsi
    r8 = t186;

    // 0x18178bd7e: add rsi, r9
    rsi = t187;

    // 0x18178bd81: imul rdi, r13
    rdi = t188;

    // 0x18178bd85: sub r8, rdi
    r8 = t189;

    // 0x18178bd88: add rsi, rdi
    rsi = t190;

    // 0x18178bd8b: imul r8, r14
    r8 = t191;

    // 0x18178bd8f: add rsi, r8
    rsi = t192;

    // 0x18178bda1: mov r13, r10
    r13 = v6962;

    // 0x18178bdb1: mov r15, qword ptr [rbp - 0xc0]
    r15 = v3079;

    // 0x18178bddc: xor rdi, rax
    rdi = t193;

    // 0x18178bddf: mov rax, qword ptr [rbp - 0xa8]
    rax = v3803;

    // 0x18178bde6: sub rax, rdi
    rax = t194;

    // 0x18178bde9: mov r9, rbx
    r9 = v6800;

    // 0x18178bdf0: mov r10, r8
    r10 = v7080;

    // 0x18178bdf3: sub r10, rdi
    r10 = t195;

    // 0x18178bdf6: sub r10, r9
    r10 = v7143;

    // 0x18178bdf9: imul r10, rcx
    r10 = v7151;

    // 0x18178bdfd: mov rdx, rcx
    rdx = v6938;

    // 0x18178be00: lea r11, [r9 + rdi]
    r11 = v7118;

    // 0x18178be04: add r9, r10
    r9 = v7159;

    // 0x18178be07: sub rax, r9
    rax = t196;

    // 0x18178be17: sub r9, r11
    r9 = t197;

    // 0x18178be1a: add r11, r10
    r11 = t198;

    // 0x18178be1d: sub r9, r10
    r9 = t199;

    // 0x18178be20: mov rcx, qword ptr [rbp - 0x18]
    rcx = v5894;

    // 0x18178be24: imul rax, rcx
    rax = t200;

    // 0x18178be28: add r11, rax
    r11 = t201;

    // 0x18178be2b: sub r9, rax
    r9 = t202;

    // 0x18178be38: add r10, r9
    r10 = t203;

    // 0x18178be3b: imul r10, r14
    r10 = t204;

    // 0x18178be3f: add r10, r11
    r10 = t205;

    // 0x18178be4a: mov r10, qword ptr [rbp - 0x148]
    r10 = v3816;

    // 0x18178be51: mov r11, qword ptr [rbp - 0x150]
    r11 = v3859;

    // 0x18178be58: sub r10, r11
    r10 = t206;

    // 0x18178be5b: mov r9, qword ptr [rbp - 0x38]
    r9 = v4904;

    // 0x18178be62: or r9, rcx
    r9 = t207;

    // 0x18178be65: or r9, r14
    r9 = t208;

    // 0x18178be68: or r9, qword ptr [rbp - 0x10]
    r9 = v7299;

    // 0x18178be6c: imul r9, r10
    r9 = t209;

    // 0x18178be70: add r9, r11
    r9 = t210;

    // 0x18178be7b: mov r10, qword ptr [rbp - 0xe8]
    r10 = v3383;

    // 0x18178be82: sub r8, r10
    r8 = t211;

    // 0x18178be85: imul r8, rdx
    r8 = v7338;

    // 0x18178be89: mov r11, rdx
    r11 = v7163;

    // 0x18178be9a: sub r9, r10
    r9 = t212;

    // 0x18178be9d: mov r15, r10
    r15 = v7336;

    // 0x18178bea0: sub r9, r8
    r9 = t213;

    // 0x18178bead: add r10, r9
    r10 = t214;

    // 0x18178beb0: imul r10, rcx
    r10 = t215;

    // 0x18178beb4: add r10, r8
    r10 = t216;

    // 0x18178beb7: add r15, r10
    r15 = t217;

    // 0x18178beba: neg r10
    r10 = t218;

    // 0x18178bebd: imul r10, r14
    r10 = t219;

    // 0x18178bec1: add r10, r15
    r10 = t220;

    // 0x18178becc: mov rax, qword ptr [rbp - 0xb8]
    rax = v3833;

    // 0x18178bed3: sub rax, rdi
    rax = t221;

    // 0x18178bed6: mov r8, rbx
    r8 = v6800;

    // 0x18178bedd: mov r9, rcx
    r9 = v7216;

    // 0x18178bee0: mov rdx, rcx
    rdx = v7216;

    // 0x18178bee3: or r9, r11
    r9 = t222;

    // 0x18178bee6: mov r10, qword ptr [rbp - 0xd8]
    r10 = v3790;

    // 0x18178beed: sub r10, rdi
    r10 = t223;

    // 0x18178bef0: sub r10, r8
    r10 = v7466;

    // 0x18178bef3: imul r10, r9
    r10 = t224;

    // 0x18178bef7: add rdi, r8
    rdi = v7118;

    // 0x18178befa: mov r9, rax
    r9 = v7439;

    // 0x18178befd: sub r9, r8
    r9 = v7494;

    // 0x18178bf00: add rdi, r10
    rdi = t225;

    // 0x18178bf03: sub r9, r10
    r9 = t226;

    // 0x18178bf06: imul r9, r14
    r9 = t227;

    // 0x18178bf0a: add r9, rdi
    r9 = t228;

    // 0x18178bf0d: mov rdi, r9
    rdi = v7524;

    // 0x18178bf10: mov r10, qword ptr [rbp - 0x170]
    r10 = v3696;

    // 0x18178bf17: mov r9, qword ptr [rbp - 0x160]
    r9 = v3895;

    // 0x18178bf1e: sub r9, r10
    r9 = v7536;

    // 0x18178bf21: mov r15, qword ptr [rbp - 0x168]
    r15 = v3717;

    // 0x18178bf32: sbb rax, r15
    rax = v7548;

    // 0x18178bf57: mov al, byte ptr [rbp - 0x50]
    rax = t229;

    // 0x18178bf5a: and al, byte ptr [rbp - 0x48]
    rax = t230;

    // 0x18178bf5d: and al, byte ptr [rbp - 0x28]
    rax = t231;

    // 0x18178bf60: movzx edi, al
    rdi = t232;

    // 0x18178bf63: or edi, r13d
    rdi = t233;

    // 0x18178bf66: and edi, dword ptr [rbp - 0xa0]
    rdi = t234;

    // 0x18178bf74: add r8, r10
    r8 = v7534;

    // 0x18178bf8a: mov r15, qword ptr [rbp - 0xd0]
    r15 = v3846;

    // 0x18178bfa5: add rsi, r15
    rsi = v7090;

    // 0x18178bfa8: mov rcx, qword ptr [rbp - 0x90]
    rcx = v4278;

    // 0x18178bfd1: imul rax, r11
    rax = v7715;

    // 0x18178bfe8: mov rcx, qword ptr [rbp - 0x138]
    rcx = v5617;

    // 0x18178bff2: imul r10, rdx
    r10 = t235;

    // 0x18178bff6: mov r9, rdx
    r9 = v7455;

    // 0x18178bff9: sub rcx, r10
    rcx = t236;

    // 0x18178bffc: add rcx, r8
    rcx = t237;

    // 0x18178bfff: imul rcx, r14
    rcx = t238;

    // 0x18178c003: mov rsi, r15
    rsi = v7691;

    // 0x18178c006: add rsi, qword ptr [rbp - 0x20]
    rsi = v7099;

    // 0x18178c00d: add rsi, r10
    rsi = t239;

    // 0x18178c010: add rsi, rcx
    rsi = t240;

    // 0x18178c01b: mov al, byte ptr [rbp - 2]
    rax = t241;

    // 0x18178c01e: and al, byte ptr [rbp - 3]
    rax = t242;

    // 0x18178c021: and al, byte ptr [rbp - 4]
    rax = t243;

    // 0x18178c024: mov ecx, eax
    rcx = t244;

    // 0x18178c026: mov rax, qword ptr [rbp - 0x40]
    rax = v2890;

    // 0x18178c02d: movzx esi, cl
    rsi = t245;

    // 0x18178c030: and esi, eax
    rsi = t246;

    // 0x18178c041: mov rcx, qword ptr [rbp - 0x88]
    rcx = v4968;

    // 0x18178c04a: mov rax, qword ptr [rbp - 0xe0]
    rax = v3471;

    // 0x18178c051: or rax, qword ptr [rbp - 0x70]
    rax = v6633;

    // 0x18178c055: or rax, r13
    rax = v7861;

    // 0x18178c058: or rax, rsi
    rax = t247;

    // 0x18178c05b: or rax, rdi
    rax = t248;

    // 0x18178c05e: or rax, rcx
    rax = v7930;

    // 0x18178c061: mov rcx, qword ptr [rbp - 0x188]
    rcx = v3025;

    // 0x18178c068: imul rcx, rax
    rcx = t249;

    // 0x18178c06c: mul qword ptr [rbp - 0x190]
    rax = t250;
    rdx = t251;

    // 0x18178c073: add rdx, rcx
    rdx = t252;

    // 0x18178c076: add rax, qword ptr [rbp - 0x180]
    rax = t253;

    // 0x18178c07d: adc rdx, qword ptr [rbp - 0x98]
    rdx = t254;

    // 0x18178c0a5: add rax, qword ptr [rbp - 0x60]
    rax = t255;

    // 0x18178c0b1: mov rdi, qword ptr [rbp - 0x10]
    rdi = v5281;

    // 0x18178c0b5: or rdi, qword ptr [rbp - 0x38]
    rdi = v4904;

    // 0x18178c0c3: imul rax, rdi
    rax = v8039;

    // 0x18178c0d1: imul rdi, rcx
    rdi = v8045;

    // 0x18178c0e2: imul rcx, r11
    rcx = v8053;

    // 0x18178c0f6: imul rdx, r9
    rdx = t256;

    // 0x18178c0fa: sub rdi, rdx
    rdi = t257;

    // 0x18178c107: add rsi, rdi
    rsi = t258;

    // 0x18178c10a: imul rsi, qword ptr [rbp - 0x30]
    rsi = v8097;

    // 0x18178c10f: sub rdi, rsi
    rdi = t259;

    // 0x18178c112: mov r8, rdi
    r8 = v8109;

    // 0x18178c11f: add rdi, r8
    rdi = t260;

    // 0x18178c122: imul rdi, qword ptr [rbp - 0x58]
    rdi = t261;

    // 0x18178c131: add rax, rdx
    rax = t262;

    // 0x18178c134: add rax, rsi
    rax = t263;

    // 0x18178c137: add rax, rdi
    rax = t264;

    // 0x18178c144: add rcx, rax
    rcx = t265;

    // 0x18178c147: add rcx, qword ptr [rbp - 0x68]
    rcx = t266;

    // 0x18178c152: pop rbp
    rbp = v2057;

    // 0x1803df884: mov rsp, r12
    rsp = v6707;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v6699;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v2050;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v7038;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v7252;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v7317;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v2051;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v7418;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = 0x600000000400;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v7532;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v2053;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v7821;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = t267;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x180185a9d: mov rsi, rdx
    rsi = v8233;

    // 0x180185aa0: mov rbx, rcx
    rbx = v8231;

    // 0x180185aad: mov rdx, rcx
    rdx = v8231;

    // 0x180185ab0: imul rdx, rax
    rdx = t268;

    // 0x180185ab4: mov r15, rdx
    r15 = v8384;

    // 0x180185ab7: shr r15, 0x20
    r15 = t269;

    // 0x180185abb: mov rcx, rdx
    rcx = v8384;

    // 0x180185abe: shr rcx, 0x3c
    rcx = t270;

    // 0x180185ac2: shr r15, cl
    r15 = t271;

    // 0x180185ac5: xor r15, rdx
    r15 = t272;

    // 0x180185ac8: imul r15, rax
    r15 = t273;

    // 0x180185acc: xor r15, rbx
    r15 = t274;

    // 0x180185ad9: imul rax, r15
    rax = t275;

    // 0x180185ae4: neg rax
    rax = t276;

    // 0x180185ae7: mov rdi, qword ptr [rcx + rax]
    rdi = 0x0;

    // 0x180185af5: imul rax, r15
    rax = t277;

    // 0x180185b00: neg rax
    rax = t278;

    // 0x180185b03: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x180185b11: imul rax, r15
    rax = t279;

    // 0x180185b1c: neg rax
    rax = t280;

    // 0x180185b1f: mov r14, qword ptr [rdx + rax]
    r14 = 0x0;

    // 0x180185b2d: imul rax, r15
    rax = t281;

    // 0x180185b38: neg rax
    rax = t282;

    // 0x180185b3b: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x180185b49: imul rax, r15
    rax = t283;

    // 0x180185b57: xor r8, rbx
    r8 = t284;

    // 0x180185b5a: xor r8, rax
    r8 = t285;

    // 0x180185b67: imul rax, r15
    rax = t286;

    // 0x180185b72: sub r9, rax
    r9 = t287;

    // 0x180185b75: call r9
    rsp = 0x7fff001fef98;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t288;
    *(uint8_t*)0x7fff001fee4e = t289;
    *(uint8_t*)0x7fff001fee4d = t290;
    *(uint8_t*)0x7fff001fee4c = t291;
    *(uint8_t*)0x7fff001fee4b = t292;
    *(uint8_t*)0x7fff001fee4a = t293;
    *(uint8_t*)0x7fff001fee49 = t294;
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
    *(uint8_t*)0x7fff001fee7f = t295;
    *(uint8_t*)0x7fff001fee7e = t296;
    *(uint8_t*)0x7fff001fee7d = t297;
    *(uint8_t*)0x7fff001fee7c = t298;
    *(uint8_t*)0x7fff001fee7b = t299;
    *(uint8_t*)0x7fff001fee7a = t300;
    *(uint8_t*)0x7fff001fee79 = t301;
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
    *(uint8_t*)0x7fff001fee27 = t302;
    *(uint8_t*)0x7fff001fee26 = t303;
    *(uint8_t*)0x7fff001fee25 = t304;
    *(uint8_t*)0x7fff001fee24 = t305;
    *(uint8_t*)0x7fff001fee23 = t306;
    *(uint8_t*)0x7fff001fee22 = t307;
    *(uint8_t*)0x7fff001fee21 = t308;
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
    *(uint8_t*)0x7fff001feebf = t309;
    *(uint8_t*)0x7fff001feebe = t310;
    *(uint8_t*)0x7fff001feebd = t311;
    *(uint8_t*)0x7fff001feebc = t312;
    *(uint8_t*)0x7fff001feebb = t313;
    *(uint8_t*)0x7fff001feeba = t314;
    *(uint8_t*)0x7fff001feeb9 = t315;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t316;
    *(uint8_t*)0x7fff001feec6 = t317;
    *(uint8_t*)0x7fff001feec5 = t318;
    *(uint8_t*)0x7fff001feec4 = t319;
    *(uint8_t*)0x7fff001feec3 = t320;
    *(uint8_t*)0x7fff001feec2 = t321;
    *(uint8_t*)0x7fff001feec1 = t322;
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
    *(uint8_t*)0x7fff001feee7 = t323;
    *(uint8_t*)0x7fff001feee6 = t324;
    *(uint8_t*)0x7fff001feee5 = t325;
    *(uint8_t*)0x7fff001feee4 = t326;
    *(uint8_t*)0x7fff001feee3 = t327;
    *(uint8_t*)0x7fff001feee2 = t328;
    *(uint8_t*)0x7fff001feee1 = t329;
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
    *(uint8_t*)0x7fff001feeff = t330;
    *(uint8_t*)0x7fff001feefe = t331;
    *(uint8_t*)0x7fff001feefd = t332;
    *(uint8_t*)0x7fff001feefc = t333;
    *(uint8_t*)0x7fff001feefb = t334;
    *(uint8_t*)0x7fff001feefa = t335;
    *(uint8_t*)0x7fff001feef9 = t336;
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
    *(uint8_t*)0x7fff001fef0f = t337;
    *(uint8_t*)0x7fff001fef0e = t338;
    *(uint8_t*)0x7fff001fef0d = t339;
    *(uint8_t*)0x7fff001fef0c = t340;
    *(uint8_t*)0x7fff001fef0b = t341;
    *(uint8_t*)0x7fff001fef0a = t342;
    *(uint8_t*)0x7fff001fef09 = t343;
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
    *(uint8_t*)0x7fff001fef37 = t344;
    *(uint8_t*)0x7fff001fef36 = t345;
    *(uint8_t*)0x7fff001fef35 = t346;
    *(uint8_t*)0x7fff001fef34 = t347;
    *(uint8_t*)0x7fff001fef33 = t348;
    *(uint8_t*)0x7fff001fef32 = t349;
    *(uint8_t*)0x7fff001fef31 = t350;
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
    *(uint8_t*)0x7fff001fef67 = t351;
    *(uint8_t*)0x7fff001fef66 = t352;
    *(uint8_t*)0x7fff001fef65 = t353;
    *(uint8_t*)0x7fff001fef64 = t354;
    *(uint8_t*)0x7fff001fef63 = t355;
    *(uint8_t*)0x7fff001fef62 = t356;
    *(uint8_t*)0x7fff001fef61 = t357;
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
    *(uint8_t*)0x7fff001fef7f = t358;
    *(uint8_t*)0x7fff001fef7e = t359;
    *(uint8_t*)0x7fff001fef7d = t360;
    *(uint8_t*)0x7fff001fef7c = t361;
    *(uint8_t*)0x7fff001fef7b = t362;
    *(uint8_t*)0x7fff001fef7a = t363;
    *(uint8_t*)0x7fff001fef79 = t364;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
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

    // 0x180390210: movups xmmword ptr [rsp + 0x158], xmm6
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
    *(uint8_t*)0x7fff001fefbf = t365;
    *(uint8_t*)0x7fff001fefbe = t366;
    *(uint8_t*)0x7fff001fefbd = t367;
    *(uint8_t*)0x7fff001fefbc = t368;
    *(uint8_t*)0x7fff001fefbb = t369;
    *(uint8_t*)0x7fff001fefba = t370;
    *(uint8_t*)0x7fff001fefb9 = t371;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803f33ca: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180f39d9d: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180f39dab: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x180f39dc0: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x18178af88: push rbp
    *(uint8_t*)0x7fff001fee37 = t365;
    *(uint8_t*)0x7fff001fee36 = t366;
    *(uint8_t*)0x7fff001fee35 = t367;
    *(uint8_t*)0x7fff001fee34 = t368;
    *(uint8_t*)0x7fff001fee33 = t369;
    *(uint8_t*)0x7fff001fee32 = t370;
    *(uint8_t*)0x7fff001fee31 = t371;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x18178afe3: cmp r12, rax
    *(bytes<0>*)<sym> = 0x239902a243a1ffc4;

    // 0x18178aff7: cmp r12, rax
    *(bytes<0>*)<sym> = 0x69ec8e99764f7252;

    // 0x18178affe: mov qword ptr [rbp - 0x40], r8
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v2890;

    // 0x18178b00f: cmp r12, rax
    *(bytes<0>*)<sym> = 0x69ec8e99764f7251;

    // 0x18178b016: mov qword ptr [rbp - 0x158], r10
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v2920;

    // 0x18178b03a: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v2964;

    // 0x18178b062: mov qword ptr [rbp - 0x190], rax
    *(uint8_t*)0x7fff001feca7 = 0x8b;
    *(uint8_t*)0x7fff001feca6 = 0xd8;
    *(uint8_t*)0x7fff001feca5 = 0x52;
    *(uint8_t*)0x7fff001feca4 = 0xfd;
    *(uint8_t*)0x7fff001feca3 = 0xae;
    *(uint8_t*)0x7fff001feca2 = 0x4d;
    *(uint8_t*)0x7fff001feca1 = 0xeb;
    *(uint64_t*)0x7fff001feca0 = v3004;

    // 0x18178b073: mov qword ptr [rbp - 0x188], rax
    *(uint8_t*)0x7fff001fecaf = 0xff;
    *(uint8_t*)0x7fff001fecae = 0xff;
    *(uint8_t*)0x7fff001fecad = 0xff;
    *(uint8_t*)0x7fff001fecac = 0xff;
    *(uint8_t*)0x7fff001fecab = 0xff;
    *(uint8_t*)0x7fff001fecaa = 0xff;
    *(uint8_t*)0x7fff001feca9 = 0xff;
    *(uint64_t*)0x7fff001feca8 = v3025;

    // 0x18178b0aa: mov qword ptr [rbp - 0x98], r15
    *(uint64_t*)0x7fff001fed98 = v3089;

    // 0x18178b0db: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001feda0 = v3149;

    // 0x18178b10c: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0xb4;
    *(uint8_t*)0x7fff001fedb6 = 0xd;
    *(uint8_t*)0x7fff001fedb5 = 0x48;
    *(uint8_t*)0x7fff001fedb4 = 0xa9;
    *(uint8_t*)0x7fff001fedb3 = 0x39;
    *(uint8_t*)0x7fff001fedb2 = 0x5e;
    *(uint8_t*)0x7fff001fedb1 = 0x2b;
    *(uint64_t*)0x7fff001fedb0 = v3209;

    // 0x18178b11d: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = 0xff;
    *(uint8_t*)0x7fff001fedbe = 0xff;
    *(uint8_t*)0x7fff001fedbd = 0xff;
    *(uint8_t*)0x7fff001fedbc = 0xff;
    *(uint64_t*)0x7fff001fedb8 = v3053;

    // 0x18178b138: mov qword ptr [rbp - 0x88], rbx
    *(uint64_t*)0x7fff001feda8 = v2944;

    // 0x18178b145: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v3291;

    // 0x18178b173: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x7f;
    *(uint8_t*)0x7fff001fed74 = 0xff;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x1f;
    *(uint8_t*)0x7fff001fed71 = 0xf0;
    *(uint64_t*)0x7fff001fed70 = v3079;

    // 0x18178b17d: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v3364;

    // 0x18178b188: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = t372;
    *(uint8_t*)0x7fff001fed4e = t373;
    *(uint8_t*)0x7fff001fed4d = t374;
    *(uint8_t*)0x7fff001fed4c = t375;
    *(uint8_t*)0x7fff001fed4b = t376;
    *(uint8_t*)0x7fff001fed4a = t377;
    *(uint8_t*)0x7fff001fed49 = t378;
    *(uint64_t*)0x7fff001fed48 = v3383;

    // 0x18178b19f: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t379;
    *(uint8_t*)0x7fff001fee06 = t380;
    *(uint8_t*)0x7fff001fee05 = t381;
    *(uint8_t*)0x7fff001fee04 = t382;
    *(uint8_t*)0x7fff001fee03 = t383;
    *(uint8_t*)0x7fff001fee02 = t384;
    *(uint8_t*)0x7fff001fee01 = t385;
    *(uint64_t*)0x7fff001fee00 = v3410;

    // 0x18178b1b4: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t386;
    *(uint8_t*)0x7fff001fee1e = t387;
    *(uint8_t*)0x7fff001fee1d = t388;
    *(uint8_t*)0x7fff001fee1c = t389;
    *(uint8_t*)0x7fff001fee1b = t390;
    *(uint8_t*)0x7fff001fee1a = t391;
    *(uint8_t*)0x7fff001fee19 = t392;
    *(uint64_t*)0x7fff001fee18 = v3439;

    // 0x18178b1c4: cmp r12, rdi
    *(bytes<0>*)<sym> = 0x86d43e56f558057f;

    // 0x18178b1ca: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v3471;

    // 0x18178b1dd: cmp r12, rdi
    *(bytes<0>*)<sym> = 0x86d43e56f5580580;

    // 0x18178b1e3: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v3501;

    // 0x18178b214: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t393;
    *(uint8_t*)0x7fff001fee0e = t394;
    *(uint8_t*)0x7fff001fee0d = t395;
    *(uint8_t*)0x7fff001fee0c = t396;
    *(uint8_t*)0x7fff001fee0b = t397;
    *(uint8_t*)0x7fff001fee0a = t398;
    *(uint8_t*)0x7fff001fee09 = t399;
    *(uint64_t*)0x7fff001fee08 = v3537;

    // 0x18178b228: mov qword ptr [rbp - 0x20], r11
    *(uint8_t*)0x7fff001fee17 = t400;
    *(uint8_t*)0x7fff001fee16 = t401;
    *(uint8_t*)0x7fff001fee15 = t402;
    *(uint8_t*)0x7fff001fee14 = t403;
    *(uint8_t*)0x7fff001fee13 = t404;
    *(uint8_t*)0x7fff001fee12 = t405;
    *(uint8_t*)0x7fff001fee11 = t406;
    *(uint64_t*)0x7fff001fee10 = v3425;

    // 0x18178b23e: mov qword ptr [rbp - 0x58], rbx
    *(uint8_t*)0x7fff001feddf = t407;
    *(uint8_t*)0x7fff001fedde = t408;
    *(uint8_t*)0x7fff001feddd = t409;
    *(uint8_t*)0x7fff001feddc = t410;
    *(uint8_t*)0x7fff001feddb = t411;
    *(uint8_t*)0x7fff001fedda = t412;
    *(uint8_t*)0x7fff001fedd9 = t413;
    *(uint64_t*)0x7fff001fedd8 = v3609;

    // 0x18178b249: cmp rcx, r11
    *(bytes<0>*)<sym> = t414;

    // 0x18178b24c: adc edi, 0
    *(bytes<0>*)<sym> = t415;

    // 0x18178b260: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t416;
    *(uint8_t*)0x7fff001fedce = t417;
    *(uint8_t*)0x7fff001fedcd = t418;
    *(uint8_t*)0x7fff001fedcc = t419;
    *(uint8_t*)0x7fff001fedcb = t420;
    *(uint8_t*)0x7fff001fedca = t421;
    *(uint8_t*)0x7fff001fedc9 = t422;
    *(uint64_t*)0x7fff001fedc8 = v3681;

    // 0x18178b26b: mov qword ptr [rbp - 0x170], rax
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v3696;

    // 0x18178b27c: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v3717;

    // 0x18178b289: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0xcf;
    *(uint8_t*)0x7fff001fed46 = 0xc8;
    *(uint8_t*)0x7fff001fed45 = 0x82;
    *(uint8_t*)0x7fff001fed44 = 0x43;
    *(uint8_t*)0x7fff001fed43 = 0x5f;
    *(uint8_t*)0x7fff001fed42 = 0xdc;
    *(uint8_t*)0x7fff001fed41 = 0x7d;
    *(uint64_t*)0x7fff001fed40 = v3738;

    // 0x18178b293: mov qword ptr [rbp - 0x140], r9
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x7f;
    *(uint8_t*)0x7fff001fecf4 = 0xff;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x1f;
    *(uint8_t*)0x7fff001fecf1 = 0xee;
    *(uint64_t*)0x7fff001fecf0 = v2805;

    // 0x18178b29e: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t423;
    *(uint8_t*)0x7fff001fedc6 = t424;
    *(uint8_t*)0x7fff001fedc5 = t425;
    *(uint8_t*)0x7fff001fedc4 = t426;
    *(uint8_t*)0x7fff001fedc3 = t427;
    *(uint8_t*)0x7fff001fedc2 = t428;
    *(uint8_t*)0x7fff001fedc1 = t429;
    *(uint64_t*)0x7fff001fedc0 = v3764;

    // 0x18178b2a6: mov qword ptr [rbp - 0x178], r11
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x1;
    *(uint8_t*)0x7fff001fecbb = 0x7f;
    *(uint8_t*)0x7fff001fecba = 0xff;
    *(uint8_t*)0x7fff001fecb9 = 0xb6;
    *(uint64_t*)0x7fff001fecb8 = v3777;

    // 0x18178b2b1: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t430;
    *(uint8_t*)0x7fff001fed5e = t431;
    *(uint8_t*)0x7fff001fed5d = t432;
    *(uint8_t*)0x7fff001fed5c = t433;
    *(uint8_t*)0x7fff001fed5b = t434;
    *(uint8_t*)0x7fff001fed5a = t435;
    *(uint8_t*)0x7fff001fed59 = t436;
    *(uint64_t*)0x7fff001fed58 = v3790;

    // 0x18178b2bf: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t437;
    *(uint8_t*)0x7fff001fed8e = t438;
    *(uint8_t*)0x7fff001fed8d = t439;
    *(uint8_t*)0x7fff001fed8c = t440;
    *(uint8_t*)0x7fff001fed8b = t441;
    *(uint8_t*)0x7fff001fed8a = t442;
    *(uint8_t*)0x7fff001fed89 = t443;
    *(uint64_t*)0x7fff001fed88 = v3803;

    // 0x18178b2cd: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = t444;
    *(uint8_t*)0x7fff001fecee = t445;
    *(uint8_t*)0x7fff001feced = t446;
    *(uint8_t*)0x7fff001fecec = t447;
    *(uint8_t*)0x7fff001feceb = t448;
    *(uint8_t*)0x7fff001fecea = t449;
    *(uint8_t*)0x7fff001fece9 = t450;
    *(uint64_t*)0x7fff001fece8 = v3816;

    // 0x18178b2e9: mov qword ptr [rbp - 0xb8], r9
    *(uint8_t*)0x7fff001fed7f = t451;
    *(uint8_t*)0x7fff001fed7e = t452;
    *(uint8_t*)0x7fff001fed7d = t453;
    *(uint8_t*)0x7fff001fed7c = t454;
    *(uint8_t*)0x7fff001fed7b = t455;
    *(uint8_t*)0x7fff001fed7a = t456;
    *(uint8_t*)0x7fff001fed79 = t457;
    *(uint64_t*)0x7fff001fed78 = v3833;

    // 0x18178b2f7: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v3846;

    // 0x18178b305: mov qword ptr [rbp - 0x150], r9
    *(uint8_t*)0x7fff001fece7 = 0x44;
    *(uint8_t*)0x7fff001fece6 = 0x59;
    *(uint8_t*)0x7fff001fece5 = 0x2d;
    *(uint8_t*)0x7fff001fece4 = 0x37;
    *(uint8_t*)0x7fff001fece3 = 0xe5;
    *(uint8_t*)0x7fff001fece2 = 0xf7;
    *(uint8_t*)0x7fff001fece1 = 0x72;
    *(uint64_t*)0x7fff001fece0 = v3859;

    // 0x18178b316: mov qword ptr [r9 + r14], rcx
    *(uint8_t*)0x7fff001fed37 = t444;
    *(uint8_t*)0x7fff001fed36 = t445;
    *(uint8_t*)0x7fff001fed35 = t446;
    *(uint8_t*)0x7fff001fed34 = t447;
    *(uint8_t*)0x7fff001fed33 = t448;
    *(uint8_t*)0x7fff001fed32 = t449;
    *(uint8_t*)0x7fff001fed31 = t450;
    *(uint64_t*)0x7fff001fed30 = v3816;

    // 0x18178b32f: mov qword ptr [rbp - 0x160], r9
    *(uint8_t*)0x7fff001fecd7 = 0x80;
    *(uint8_t*)0x7fff001fecd6 = 0x1b;
    *(uint8_t*)0x7fff001fecd5 = 0xdd;
    *(uint8_t*)0x7fff001fecd4 = 0x2a;
    *(uint8_t*)0x7fff001fecd3 = 0x13;
    *(uint8_t*)0x7fff001fecd2 = 0x37;
    *(uint8_t*)0x7fff001fecd1 = 0x4b;
    *(uint64_t*)0x7fff001fecd0 = v3895;

    // 0x18178b385: mov qword ptr [r14 + rdx], rbx
    *(uint8_t*)0x7fff001fed37 = t458;
    *(uint8_t*)0x7fff001fed36 = t459;
    *(uint8_t*)0x7fff001fed35 = t460;
    *(uint8_t*)0x7fff001fed34 = t461;
    *(uint8_t*)0x7fff001fed33 = t462;
    *(uint8_t*)0x7fff001fed32 = t463;
    *(uint8_t*)0x7fff001fed31 = t464;
    *(uint64_t*)0x7fff001fed30 = v3829;

    // 0x18178b391: mov qword ptr [rbp - 0xa0], r15
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v3406;

    // 0x18178b3a7: mov qword ptr [rbp - 0x180], rbx
    *(uint8_t*)0x7fff001fecb7 = 0x74;
    *(uint8_t*)0x7fff001fecb6 = 0x27;
    *(uint8_t*)0x7fff001fecb5 = 0xad;
    *(uint8_t*)0x7fff001fecb4 = 0x2;
    *(uint8_t*)0x7fff001fecb3 = 0x51;
    *(uint8_t*)0x7fff001fecb2 = 0xb2;
    *(uint8_t*)0x7fff001fecb1 = 0x14;
    *(uint64_t*)0x7fff001fecb0 = v4014;

    // 0x18178b3b2: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v4033;

    // 0x18178b3d0: mov qword ptr [rdx + rcx], rdi
    *(uint64_t*)0x7fff001fed30 = v3831;

    // 0x18178b3d7: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v4083;

    // 0x18178b3de: mov qword ptr [rbp - 0x130], r10
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v4102;

    // 0x18178b42e: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0xbf;
    *(uint8_t*)0x7fff001fede6 = 0x4e;
    *(uint8_t*)0x7fff001fede5 = 0x51;
    *(uint8_t*)0x7fff001fede4 = 0x6d;
    *(uint8_t*)0x7fff001fede3 = 0x8c;
    *(uint8_t*)0x7fff001fede2 = 0xf2;
    *(uint8_t*)0x7fff001fede1 = 0x8c;
    *(uint64_t*)0x7fff001fede0 = v4169;

    // 0x18178b4a5: mov qword ptr [rbp - 0x90], r9
    *(uint8_t*)0x7fff001feda7 = 0xbf;
    *(uint8_t*)0x7fff001feda6 = 0x65;
    *(uint8_t*)0x7fff001feda5 = 0xd7;
    *(uint8_t*)0x7fff001feda4 = 0x2f;
    *(uint8_t*)0x7fff001feda3 = 0x45;
    *(uint8_t*)0x7fff001feda2 = 0xce;
    *(uint8_t*)0x7fff001feda1 = 0xd1;
    *(uint64_t*)0x7fff001feda0 = v4278;

    // 0x18178b4f8: mov qword ptr [rbp - 0x128], r9
    *(uint8_t*)0x7fff001fed0f = 0xc6;
    *(uint8_t*)0x7fff001fed0e = 0xba;
    *(uint8_t*)0x7fff001fed0d = 0x35;
    *(uint8_t*)0x7fff001fed0c = 0xa8;
    *(uint8_t*)0x7fff001fed0b = 0x81;
    *(uint8_t*)0x7fff001fed0a = 0x6d;
    *(uint8_t*)0x7fff001fed09 = 0x53;
    *(uint64_t*)0x7fff001fed08 = v4384;

    // 0x18178b5bd: mov qword ptr [rbp - 0x118], rbx
    *(uint8_t*)0x7fff001fed1f = 0xf8;
    *(uint8_t*)0x7fff001fed1e = 0xac;
    *(uint8_t*)0x7fff001fed1d = 0x21;
    *(uint8_t*)0x7fff001fed1c = 0x85;
    *(uint8_t*)0x7fff001fed1b = 0xc4;
    *(uint8_t*)0x7fff001fed1a = 0x81;
    *(uint8_t*)0x7fff001fed19 = 0x6b;
    *(uint64_t*)0x7fff001fed18 = v4616;

    // 0x18178b5cf: mov qword ptr [rbp - 0x120], rsi
    *(uint8_t*)0x7fff001fed17 = t465;
    *(uint8_t*)0x7fff001fed16 = t466;
    *(uint8_t*)0x7fff001fed15 = t467;
    *(uint8_t*)0x7fff001fed14 = t468;
    *(uint8_t*)0x7fff001fed13 = t469;
    *(uint8_t*)0x7fff001fed12 = t470;
    *(uint8_t*)0x7fff001fed11 = t471;
    *(uint64_t*)0x7fff001fed10 = v4637;

    // 0x18178b5dd: mov qword ptr [rbp - 0x110], r14
    *(uint8_t*)0x7fff001fed27 = t472;
    *(uint8_t*)0x7fff001fed26 = t473;
    *(uint8_t*)0x7fff001fed25 = t474;
    *(uint8_t*)0x7fff001fed24 = t475;
    *(uint8_t*)0x7fff001fed23 = t476;
    *(uint8_t*)0x7fff001fed22 = t477;
    *(uint8_t*)0x7fff001fed21 = t478;
    *(uint64_t*)0x7fff001fed20 = v4664;

    // 0x18178b625: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xf277674054cd56bf;

    // 0x18178b696: mov qword ptr [rbp - 0xc8], r12
    *(uint8_t*)0x7fff001fed6f = 0xfb;
    *(uint8_t*)0x7fff001fed6e = 0x77;
    *(uint8_t*)0x7fff001fed6d = 0x60;
    *(uint8_t*)0x7fff001fed6c = 0xe7;
    *(uint8_t*)0x7fff001fed6b = 0xfd;
    *(uint8_t*)0x7fff001fed6a = 0xdc;
    *(uint8_t*)0x7fff001fed69 = 0x8d;
    *(uint64_t*)0x7fff001fed68 = v2809;

    // 0x18178b6a9: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v4904;

    // 0x18178b6d4: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x1438eef446360a54;

    // 0x18178b6de: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v4968;

    // 0x18178b722: mov qword ptr [rcx + r12], r11
    *(uint8_t*)0x7fff001fed37 = t479;
    *(uint8_t*)0x7fff001fed36 = t480;
    *(uint8_t*)0x7fff001fed35 = t481;
    *(uint8_t*)0x7fff001fed34 = t482;
    *(uint8_t*)0x7fff001fed33 = t483;
    *(uint8_t*)0x7fff001fed32 = t484;
    *(uint8_t*)0x7fff001fed31 = t485;
    *(uint64_t*)0x7fff001fed30 = v5027;

    // 0x18178b73a: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xa8d55cef4c13ef52;

    // 0x18178b77c: mov qword ptr [rcx + r12], r13
    *(uint8_t*)0x7fff001fed37 = t486;
    *(uint8_t*)0x7fff001fed36 = t487;
    *(uint8_t*)0x7fff001fed35 = t488;
    *(uint8_t*)0x7fff001fed34 = t489;
    *(uint8_t*)0x7fff001fed33 = t490;
    *(uint8_t*)0x7fff001fed32 = t491;
    *(uint8_t*)0x7fff001fed31 = t492;
    *(uint64_t*)0x7fff001fed30 = v5118;

    // 0x18178b79f: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x2c8bf52a899aa84f;

    // 0x18178b7a9: mov dword ptr [rbp - 0x78], edi
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint32_t*)0x7fff001fedb8 = 0x0;

    // 0x18178b7f8: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5281;

    // 0x18178b87b: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v5438;

    // 0x18178b893: cmp rdi, rcx
    *(bytes<0>*)<sym> = t493;

    // 0x18178b89a: mov byte ptr [rbp - 4], r9b
    *(uint8_t*)0x7fff001fee2c = t494;
    *(uint8_t*)0x7fff001fee2c = t494;

    // 0x18178b8db: mov qword ptr [rcx + r10], r8
    *(uint8_t*)0x7fff001fed37 = t495;
    *(uint8_t*)0x7fff001fed36 = t496;
    *(uint8_t*)0x7fff001fed35 = t497;
    *(uint8_t*)0x7fff001fed34 = t498;
    *(uint8_t*)0x7fff001fed33 = t499;
    *(uint8_t*)0x7fff001fed32 = t500;
    *(uint8_t*)0x7fff001fed31 = t501;
    *(uint64_t*)0x7fff001fed30 = v5522;

    // 0x18178b8f3: cmp rdi, rcx
    *(bytes<0>*)<sym> = t502;

    // 0x18178b8fa: mov byte ptr [rbp - 3], r8b
    *(uint8_t*)0x7fff001fee2d = t503;
    *(uint8_t*)0x7fff001fee2d = t503;

    // 0x18178b935: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v5617;

    // 0x18178b940: mov dword ptr [rbx + r10], ecx
    *(uint8_t*)0x3 = 0x0;
    *(uint8_t*)0x2 = 0x0;
    *(uint8_t*)0x1 = 0x0;
    *(uint8_t*)0x0 = 0x0;
    *(uint32_t*)0x0 = 0x0;

    // 0x18178b958: cmp rdi, rcx
    *(bytes<0>*)<sym> = t504;

    // 0x18178b95e: mov byte ptr [rbp - 2], bl
    *(uint8_t*)0x7fff001fee2e = t505;
    *(uint8_t*)0x7fff001fee2e = t505;

    // 0x18178b990: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = t506;
    *(uint8_t*)0x7fff001fedd6 = t507;
    *(uint8_t*)0x7fff001fedd5 = t508;
    *(uint8_t*)0x7fff001fedd4 = t509;
    *(uint8_t*)0x7fff001fedd3 = t510;
    *(uint8_t*)0x7fff001fedd2 = t511;
    *(uint8_t*)0x7fff001fedd1 = t512;
    *(uint64_t*)0x7fff001fedd0 = v5724;

    // 0x18178ba02: mov ecx, r8d
    *(bytes<0>*)<sym> = t513;

    // 0x18178ba0a: movzx ecx, cl
    *(bytes<0>*)<sym> = t514;
    *(bytes<0>*)<sym> = t515;

    // 0x18178ba0d: and ecx, dword ptr [rbp - 0x40]
    *(bytes<0>*)<sym> = t516;

    // 0x18178ba10: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t517;
    *(uint8_t*)0x7fff001fee1e = t518;
    *(uint8_t*)0x7fff001fee1d = t519;
    *(uint8_t*)0x7fff001fee1c = t520;
    *(uint8_t*)0x7fff001fee1b = t521;
    *(uint8_t*)0x7fff001fee1a = t522;
    *(uint8_t*)0x7fff001fee19 = t523;
    *(uint64_t*)0x7fff001fee18 = v5894;

    // 0x18178ba24: mov byte ptr [rbp - 1], cl
    *(uint8_t*)0x7fff001fee2f = 0x82;

    // 0x18178ba48: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5960;

    // 0x18178ba5d: cmp rax, rcx
    *(bytes<0>*)<sym> = t524;

    // 0x18178baac: movups xmmword ptr [rcx + r8], xmm1
    *(uint8_t*)0x17 = 0x0;
    *(uint8_t*)0x16 = 0x0;
    *(uint8_t*)0x15 = 0x0;
    *(uint8_t*)0x14 = 0x0;
    *(uint8_t*)0x13 = 0x0;
    *(uint8_t*)0x12 = 0x0;
    *(uint8_t*)0x11 = 0x0;
    *(uint8_t*)0x10 = 0x0;
    *(uint8_t*)0xf = 0x0;
    *(uint8_t*)0xe = 0x0;
    *(uint8_t*)0xd = 0x0;
    *(uint8_t*)0xc = 0x0;
    *(uint8_t*)0xb = 0x0;
    *(uint8_t*)0xa = 0x0;
    *(uint8_t*)0x9 = 0x0;
    *(uint128_t*)0x8 = 0x0;

    // 0x18178bac5: cmp r13, rax
    *(bytes<0>*)<sym> = t525;

    // 0x18178bb0a: mov qword ptr [rcx + r13], rbx
    *(uint64_t*)0x7fff001fed30 = v6149;

    // 0x18178bb23: mov qword ptr [r13 + rbx], rcx
    *(uint8_t*)0x7fff001fed37 = 0xc6;
    *(uint8_t*)0x7fff001fed36 = 0xba;
    *(uint8_t*)0x7fff001fed35 = 0x35;
    *(uint8_t*)0x7fff001fed34 = 0xa8;
    *(uint8_t*)0x7fff001fed33 = 0x81;
    *(uint8_t*)0x7fff001fed32 = 0x6d;
    *(uint8_t*)0x7fff001fed31 = 0x53;
    *(uint64_t*)0x7fff001fed30 = v6164;

    // 0x18178bb3c: cmp r15, rax
    *(bytes<0>*)<sym> = t526;

    // 0x18178bbaa: movzx r14d, r11b
    *(bytes<0>*)<sym> = t527;
    *(bytes<0>*)<sym> = t528;

    // 0x18178bbae: and r14d, dword ptr [rbp - 0xa0]
    *(bytes<0>*)<sym> = t529;

    // 0x18178bbb9: mov qword ptr [rbp - 0x58], r14
    *(uint8_t*)0x7fff001feddf = t530;
    *(uint8_t*)0x7fff001fedde = t531;
    *(uint8_t*)0x7fff001feddd = t532;
    *(uint8_t*)0x7fff001feddc = t533;
    *(uint8_t*)0x7fff001feddb = t534;
    *(uint8_t*)0x7fff001fedda = t535;
    *(uint8_t*)0x7fff001fedd9 = t536;
    *(uint64_t*)0x7fff001fedd8 = v6358;

    // 0x18178bbc3: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = t537;
    *(uint8_t*)0x7fff001fedce = t538;
    *(uint8_t*)0x7fff001fedcd = t539;
    *(uint8_t*)0x7fff001fedcc = t540;
    *(uint8_t*)0x7fff001fedcb = t541;
    *(uint8_t*)0x7fff001fedca = t542;
    *(uint8_t*)0x7fff001fedc9 = t543;
    *(uint64_t*)0x7fff001fedc8 = v6380;

    // 0x18178bbd0: mov ecx, r10d
    *(bytes<0>*)<sym> = t544;

    // 0x18178bbd3: and ecx, edx
    *(bytes<0>*)<sym> = t545;

    // 0x18178bbd5: add ecx, ecx
    *(bytes<0>*)<sym> = t546;

    // 0x18178bc0c: and r8d, edx
    *(bytes<0>*)<sym> = t547;

    // 0x18178bc13: mov edx, r10d
    *(bytes<0>*)<sym> = t548;

    // 0x18178bc16: and edx, 1
    *(bytes<0>*)<sym> = t549;

    // 0x18178bc19: lea edx, [rdx + r8*2]
    *(bytes<0>*)<sym> = t550;

    // 0x18178bc1d: and r10d, 0x1e00000
    *(bytes<0>*)<sym> = t551;

    // 0x18178bc24: or r10d, edx
    *(bytes<0>*)<sym> = t552;

    // 0x18178bc41: cmp rdi, rcx
    *(bytes<0>*)<sym> = t553;

    // 0x18178bc44: adc r10d, 0
    *(bytes<0>*)<sym> = t554;

    // 0x18178bc4b: and ecx, r9d
    *(bytes<0>*)<sym> = t555;

    // 0x18178bc4e: cmp rsi, r8
    *(bytes<0>*)<sym> = t556;

    // 0x18178bc51: adc r10d, r9d
    *(bytes<0>*)<sym> = t557;

    // 0x18178bc57: cmp rsi, rax
    *(bytes<0>*)<sym> = t558;

    // 0x18178bc5a: sbb r10d, ecx
    *(bytes<0>*)<sym> = t559;

    // 0x18178bc6d: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v6633;

    // 0x18178bca1: mov qword ptr [r12], r11
    *(uint8_t*)0x7fff001fee47 = t560;
    *(uint8_t*)0x7fff001fee46 = t561;
    *(uint8_t*)0x7fff001fee45 = t562;
    *(uint8_t*)0x7fff001fee44 = t563;
    *(uint8_t*)0x7fff001fee43 = t564;
    *(uint8_t*)0x7fff001fee42 = t565;
    *(uint8_t*)0x7fff001fee41 = t566;
    *(uint64_t*)0x7fff001fee40 = v6388;

    // 0x18178bca5: mov qword ptr [r12 + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t567;
    *(uint8_t*)0x7fff001fee4e = t568;
    *(uint8_t*)0x7fff001fee4d = t569;
    *(uint8_t*)0x7fff001fee4c = t570;
    *(uint8_t*)0x7fff001fee4b = t571;
    *(uint8_t*)0x7fff001fee4a = t572;
    *(uint8_t*)0x7fff001fee49 = t573;
    *(uint64_t*)0x7fff001fee48 = v6699;

    // 0x18178bd0b: and r15d, 0x78e38d
    *(bytes<0>*)<sym> = t574;

    // 0x18178bd12: cmp r9, rax
    *(bytes<0>*)<sym> = t575;

    // 0x18178bd15: adc r11d, 0
    *(bytes<0>*)<sym> = t576;

    // 0x18178bd1c: cmp r9, rsi
    *(bytes<0>*)<sym> = t577;

    // 0x18178bd1f: sbb r11d, r15d
    *(bytes<0>*)<sym> = t578;

    // 0x18178bd22: add r11d, 0xffbc71c6
    *(bytes<0>*)<sym> = t579;

    // 0x18178bd92: mov qword ptr [r12 + 0x78], rsi
    *(uint8_t*)0x7fff001feebf = t580;
    *(uint8_t*)0x7fff001feebe = t581;
    *(uint8_t*)0x7fff001feebd = t582;
    *(uint8_t*)0x7fff001feebc = t583;
    *(uint8_t*)0x7fff001feebb = t584;
    *(uint8_t*)0x7fff001feeba = t585;
    *(uint8_t*)0x7fff001feeb9 = t586;
    *(uint64_t*)0x7fff001feeb8 = v7038;

    // 0x18178bdd8: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = 0xa1;
    *(uint8_t*)0x7fff001fee16 = 0xf;
    *(uint8_t*)0x7fff001fee15 = 0xf8;
    *(uint8_t*)0x7fff001fee14 = 0xb9;
    *(uint8_t*)0x7fff001fee13 = 0x57;
    *(uint8_t*)0x7fff001fee12 = 0x2b;
    *(uint8_t*)0x7fff001fee11 = 0xa1;
    *(uint64_t*)0x7fff001fee10 = v7099;

    // 0x18178be42: mov qword ptr [r12 + 0x80], r10
    *(uint8_t*)0x7fff001feec7 = t587;
    *(uint8_t*)0x7fff001feec6 = t588;
    *(uint8_t*)0x7fff001feec5 = t589;
    *(uint8_t*)0x7fff001feec4 = t590;
    *(uint8_t*)0x7fff001feec3 = t591;
    *(uint8_t*)0x7fff001feec2 = t592;
    *(uint8_t*)0x7fff001feec1 = t593;
    *(uint64_t*)0x7fff001feec0 = v7252;

    // 0x18178be73: mov qword ptr [r12 + 0xa0], r9
    *(uint8_t*)0x7fff001feee7 = t594;
    *(uint8_t*)0x7fff001feee6 = t595;
    *(uint8_t*)0x7fff001feee5 = t596;
    *(uint8_t*)0x7fff001feee4 = t597;
    *(uint8_t*)0x7fff001feee3 = t598;
    *(uint8_t*)0x7fff001feee2 = t599;
    *(uint8_t*)0x7fff001feee1 = t600;
    *(uint64_t*)0x7fff001feee0 = v7317;

    // 0x18178bec4: mov qword ptr [r12 + 0xf0], r10
    *(uint8_t*)0x7fff001fef37 = t601;
    *(uint8_t*)0x7fff001fef36 = t602;
    *(uint8_t*)0x7fff001fef35 = t603;
    *(uint8_t*)0x7fff001fef34 = t604;
    *(uint8_t*)0x7fff001fef33 = t605;
    *(uint8_t*)0x7fff001fef32 = t606;
    *(uint8_t*)0x7fff001fef31 = t607;
    *(uint64_t*)0x7fff001fef30 = v7418;

    // 0x18178bf4f: mov qword ptr [r12 + 0x120], rdi
    *(uint8_t*)0x7fff001fef67 = t608;
    *(uint8_t*)0x7fff001fef66 = t609;
    *(uint8_t*)0x7fff001fef65 = t610;
    *(uint8_t*)0x7fff001fef64 = t611;
    *(uint8_t*)0x7fff001fef63 = t612;
    *(uint8_t*)0x7fff001fef62 = t613;
    *(uint8_t*)0x7fff001fef61 = t614;
    *(uint64_t*)0x7fff001fef60 = v7532;

    // 0x18178bf60: movzx edi, al
    *(bytes<0>*)<sym> = t615;
    *(bytes<0>*)<sym> = t616;

    // 0x18178bf63: or edi, r13d
    *(bytes<0>*)<sym> = t617;

    // 0x18178bf66: and edi, dword ptr [rbp - 0xa0]
    *(bytes<0>*)<sym> = t618;

    // 0x18178bf7a: mov qword ptr [r12 + 0x158], r9
    *(uint64_t*)0x7fff001fef98 = v7641;

    // 0x18178bf82: mov qword ptr [r12 + 0x150], r8
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint64_t*)0x7fff001fef90 = v7633;

    // 0x18178c013: mov qword ptr [r12 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = t619;
    *(uint8_t*)0x7fff001fefb6 = t620;
    *(uint8_t*)0x7fff001fefb5 = t621;
    *(uint8_t*)0x7fff001fefb4 = t622;
    *(uint8_t*)0x7fff001fefb3 = t623;
    *(uint8_t*)0x7fff001fefb2 = t624;
    *(uint8_t*)0x7fff001fefb1 = t625;
    *(uint64_t*)0x7fff001fefb0 = v7821;

    // 0x18178c024: mov ecx, eax
    *(bytes<0>*)<sym> = t626;

    // 0x18178c02d: movzx esi, cl
    *(bytes<0>*)<sym> = t627;
    *(bytes<0>*)<sym> = t628;

    // 0x18178c030: and esi, eax
    *(bytes<0>*)<sym> = t629;

    // 0x18178c084: mov qword ptr [r12 + 0x180], rax
    *(uint8_t*)0x7fff001fefc7 = t630;
    *(uint8_t*)0x7fff001fefc6 = t631;
    *(uint8_t*)0x7fff001fefc5 = t632;
    *(uint8_t*)0x7fff001fefc4 = t633;
    *(uint8_t*)0x7fff001fefc3 = t634;
    *(uint8_t*)0x7fff001fefc2 = t635;
    *(uint8_t*)0x7fff001fefc1 = t636;
    *(uint64_t*)0x7fff001fefc0 = v7963;

    // 0x18178c08c: mov qword ptr [r12 + 0x188], rdx
    *(uint8_t*)0x7fff001fefcf = t637;
    *(uint8_t*)0x7fff001fefce = t638;
    *(uint8_t*)0x7fff001fefcd = t639;
    *(uint8_t*)0x7fff001fefcc = t640;
    *(uint8_t*)0x7fff001fefcb = t641;
    *(uint8_t*)0x7fff001fefca = t642;
    *(uint8_t*)0x7fff001fefc9 = t643;
    *(uint64_t*)0x7fff001fefc8 = v7971;

    // 0x18178c0a9: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t644;
    *(uint8_t*)0x7fff001fefde = t645;
    *(uint8_t*)0x7fff001fefdd = t646;
    *(uint8_t*)0x7fff001fefdc = t647;
    *(uint8_t*)0x7fff001fefdb = t648;
    *(uint8_t*)0x7fff001fefda = t649;
    *(uint8_t*)0x7fff001fefd9 = t650;
    *(uint64_t*)0x7fff001fefd8 = v8011;

    // 0x1803df887: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0xf8;
    *(uint64_t*)0x7fff001fee38 = 0x1803df88c;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    *(bytes<0>*)<sym> = t651;

    // 0x1803df894: call 0x180185a90
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3d;
    *(uint8_t*)0x7fff001feff9 = 0xf8;
    *(uint64_t*)0x7fff001feff8 = 0x1803df899;

    // 0x180185a90: push r15
    *(uint8_t*)0x7fff001feff7 = t652;
    *(uint8_t*)0x7fff001feff6 = t653;
    *(uint8_t*)0x7fff001feff5 = t654;
    *(uint8_t*)0x7fff001feff4 = t655;
    *(uint8_t*)0x7fff001feff3 = t656;
    *(uint8_t*)0x7fff001feff2 = t657;
    *(uint8_t*)0x7fff001feff1 = t658;
    *(uint64_t*)0x7fff001feff0 = v8239;

    // 0x180185a92: push r14
    *(uint8_t*)0x7fff001fefef = t659;
    *(uint8_t*)0x7fff001fefee = t660;
    *(uint8_t*)0x7fff001fefed = t661;
    *(uint8_t*)0x7fff001fefec = t662;
    *(uint8_t*)0x7fff001fefeb = t663;
    *(uint8_t*)0x7fff001fefea = t664;
    *(uint8_t*)0x7fff001fefe9 = t665;
    *(uint64_t*)0x7fff001fefe8 = v8243;

    // 0x180185a94: push r12
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x60;
    *(uint8_t*)0x7fff001fefe4 = 0x0;
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x0;
    *(uint8_t*)0x7fff001fefe1 = 0x4;
    *(uint64_t*)0x7fff001fefe0 = v8253;

    // 0x180185a96: push rsi
    *(uint8_t*)0x7fff001fefdf = t666;
    *(uint8_t*)0x7fff001fefde = t667;
    *(uint8_t*)0x7fff001fefdd = t668;
    *(uint8_t*)0x7fff001fefdc = t669;
    *(uint8_t*)0x7fff001fefdb = t670;
    *(uint8_t*)0x7fff001fefda = t671;
    *(uint8_t*)0x7fff001fefd9 = t672;
    *(uint64_t*)0x7fff001fefd8 = v8259;

    // 0x180185a97: push rdi
    *(uint8_t*)0x7fff001fefd7 = t673;
    *(uint8_t*)0x7fff001fefd6 = t674;
    *(uint8_t*)0x7fff001fefd5 = t675;
    *(uint8_t*)0x7fff001fefd4 = t676;
    *(uint8_t*)0x7fff001fefd3 = t677;
    *(uint8_t*)0x7fff001fefd2 = t678;
    *(uint8_t*)0x7fff001fefd1 = t679;
    *(uint64_t*)0x7fff001fefd0 = v8217;

    // 0x180185a98: push rbx
    *(uint8_t*)0x7fff001fefcf = t680;
    *(uint8_t*)0x7fff001fefce = t681;
    *(uint8_t*)0x7fff001fefcd = t682;
    *(uint8_t*)0x7fff001fefcc = t683;
    *(uint8_t*)0x7fff001fefcb = t684;
    *(uint8_t*)0x7fff001fefca = t685;
    *(uint8_t*)0x7fff001fefc9 = t686;
    *(uint64_t*)0x7fff001fefc8 = v8251;

    // 0x180185b75: call r9
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x1;
    *(uint8_t*)0x7fff001fef9b = 0x80;
    *(uint8_t*)0x7fff001fef9a = 0x18;
    *(uint8_t*)0x7fff001fef99 = 0x5b;
    *(uint64_t*)0x7fff001fef98 = 0x180185b78;

    // 0x215cec3007f62ee: add byte ptr [rax], al
    *(uint8_t*)0xc606ba6cb3fe5fec = t687;
    *(uint8_t*)0xc606ba6cb3fe5fec = t687;

    // 0x215cec3007f62f0: add byte ptr [rax], al
    *(uint8_t*)0xc606ba6cb3fe5fec = t688;
    *(uint8_t*)0xc606ba6cb3fe5fec = t688;

    // 0x215cec3007f62f2: add byte ptr [rax], al
    *(uint8_t*)0xc606ba6cb3fe5fec = t689;
    *(uint8_t*)0xc606ba6cb3fe5fec = t689;

    // 0x215cec3007f62f4: add byte ptr [rax], al
    *(uint8_t*)0xc606ba6cb3fe5fec = t690;
    *(uint8_t*)0xc606ba6cb3fe5fec = t690;

    // 0x215cec3007f62f6: add byte ptr [rax], al
    *(uint8_t*)0xc606ba6cb3fe5fec = t691;
    *(uint8_t*)0xc606ba6cb3fe5fec = t691;

    // 0x215cec3007f62f8: add byte ptr [rax], al
    *(uint8_t*)0xc606ba6cb3fe5fec = t692;
    *(uint8_t*)0xc606ba6cb3fe5fec = t692;

    // 0x215cec3007f62fa: add byte ptr [rax], al
    *(uint8_t*)0xc606ba6cb3fe5fec = t693;
    *(uint8_t*)0xc606ba6cb3fe5fec = t693;

    // 0x215cec3007f62fc: add byte ptr [rax], al
    *(uint8_t*)0xc606ba6cb3fe5fec = t694;
    *(uint8_t*)0xc606ba6cb3fe5fec = t694;

    // 0x215cec3007f62fe: add byte ptr [rax], al
    *(uint8_t*)0xc606ba6cb3fe5fec = t695;
    *(uint8_t*)0xc606ba6cb3fe5fec = t695;

    // 0x215cec3007f6300: add byte ptr [rax], al
    *(uint8_t*)0xc606ba6cb3fe5fec = t696;
    *(uint8_t*)0xc606ba6cb3fe5fec = t696;

    // 0x215cec3007f6302: add byte ptr [rax], al
    *(uint8_t*)0xc606ba6cb3fe5fec = t697;
    *(uint8_t*)0xc606ba6cb3fe5fec = t697;

    // 0x215cec3007f6304: add byte ptr [rax], al
    *(uint8_t*)0xc606ba6cb3fe5fec = t698;
    *(uint8_t*)0xc606ba6cb3fe5fec = t698;

    // 0x215cec3007f6306: add byte ptr [rax], al
    *(uint8_t*)0xc606ba6cb3fe5fec = t699;
    *(uint8_t*)0xc606ba6cb3fe5fec = t699;

    // 0x215cec3007f6308: add byte ptr [rax], al
    *(uint8_t*)0xc606ba6cb3fe5fec = t700;
    *(uint8_t*)0xc606ba6cb3fe5fec = t700;

    // 0x215cec3007f630a: add byte ptr [rax], al
    *(uint8_t*)0xc606ba6cb3fe5fec = t701;
    *(uint8_t*)0xc606ba6cb3fe5fec = t701;

    // 0x215cec3007f630c: add byte ptr [rax], al
    *(uint8_t*)0xc606ba6cb3fe5fec = t702;
    *(uint8_t*)0xc606ba6cb3fe5fec = t702;

    // 0x215cec3007f630e: add byte ptr [rax], al
    *(uint8_t*)0xc606ba6cb3fe5fec = t703;
    *(uint8_t*)0xc606ba6cb3fe5fec = t703;

    // 0x215cec3007f6310: add byte ptr [rax], al
    *(uint8_t*)0xc606ba6cb3fe5fec = t704;
    *(uint8_t*)0xc606ba6cb3fe5fec = t704;

    // 0x215cec3007f6312: add byte ptr [rax], al
    *(uint8_t*)0xc606ba6cb3fe5fec = t705;
    *(uint8_t*)0xc606ba6cb3fe5fec = t705;

    // 0x215cec3007f6314: add byte ptr [rax], al
    *(uint8_t*)0xc606ba6cb3fe5fec = t706;
    *(uint8_t*)0xc606ba6cb3fe5fec = t706;

    // 0x215cec3007f6316: add byte ptr [rax], al
    *(uint8_t*)0xc606ba6cb3fe5fec = t707;
    *(uint8_t*)0xc606ba6cb3fe5fec = t707;

    // 0x215cec3007f6318: add byte ptr [rax], al
    *(uint8_t*)0xc606ba6cb3fe5fec = t708;
    *(uint8_t*)0xc606ba6cb3fe5fec = t708;

    // 0x215cec3007f631a: add byte ptr [rax], al
    *(uint8_t*)0xc606ba6cb3fe5fec = t709;
    *(uint8_t*)0xc606ba6cb3fe5fec = t709;

    // 0x215cec3007f631c: add byte ptr [rax], al
    *(uint8_t*)0xc606ba6cb3fe5fec = t710;
    *(uint8_t*)0xc606ba6cb3fe5fec = t710;

    // 0x215cec3007f631e: add byte ptr [rax], al
    *(uint8_t*)0xc606ba6cb3fe5fec = t711;
    *(uint8_t*)0xc606ba6cb3fe5fec = t711;

    // 0x215cec3007f6320: add byte ptr [rax], al
    *(uint8_t*)0xc606ba6cb3fe5fec = t712;
    *(uint8_t*)0xc606ba6cb3fe5fec = t712;

    // 0x215cec3007f6322: add byte ptr [rax], al
    *(uint8_t*)0xc606ba6cb3fe5fec = t713;
    *(uint8_t*)0xc606ba6cb3fe5fec = t713;

    // 0x215cec3007f6324: add byte ptr [rax], al
    *(uint8_t*)0xc606ba6cb3fe5fec = t714;
    *(uint8_t*)0xc606ba6cb3fe5fec = t714;

    // 0x215cec3007f6326: add byte ptr [rax], al
    *(uint8_t*)0xc606ba6cb3fe5fec = t715;
    *(uint8_t*)0xc606ba6cb3fe5fec = t715;

    // 0x215cec3007f6328: add byte ptr [rax], al
    *(uint8_t*)0xc606ba6cb3fe5fec = t716;
    *(uint8_t*)0xc606ba6cb3fe5fec = t716;

    // 0x215cec3007f632a: add byte ptr [rax], al
    *(uint8_t*)0xc606ba6cb3fe5fec = t717;
    *(uint8_t*)0xc606ba6cb3fe5fec = t717;

    // 0x215cec3007f632c: add byte ptr [rax], al
    *(uint8_t*)0xc606ba6cb3fe5fec = t718;
    *(uint8_t*)0xc606ba6cb3fe5fec = t718;

    // 0x215cec3007f632e: add byte ptr [rax], al
    *(uint8_t*)0xc606ba6cb3fe5fec = t719;
    *(uint8_t*)0xc606ba6cb3fe5fec = t719;

    // 0x215cec3007f6330: add byte ptr [rax], al
    *(uint8_t*)0xc606ba6cb3fe5fec = t720;
    *(uint8_t*)0xc606ba6cb3fe5fec = t720;

    // 0x215cec3007f6332: add byte ptr [rax], al
    *(uint8_t*)0xc606ba6cb3fe5fec = t721;
    *(uint8_t*)0xc606ba6cb3fe5fec = t721;

    // 0x215cec3007f6334: add byte ptr [rax], al
    *(uint8_t*)0xc606ba6cb3fe5fec = t722;
    *(uint8_t*)0xc606ba6cb3fe5fec = t722;

    // 0x215cec3007f6336: add byte ptr [rax], al
    *(uint8_t*)0xc606ba6cb3fe5fec = t723;
    *(uint8_t*)0xc606ba6cb3fe5fec = t723;

    // 0x215cec3007f6338: add byte ptr [rax], al
    *(uint8_t*)0xc606ba6cb3fe5fec = t724;
    *(uint8_t*)0xc606ba6cb3fe5fec = t724;

    // 0x215cec3007f633a: add byte ptr [rax], al
    *(uint8_t*)0xc606ba6cb3fe5fec = t725;
    *(uint8_t*)0xc606ba6cb3fe5fec = t725;

    // 0x215cec3007f633c: add byte ptr [rax], al
    *(uint8_t*)0xc606ba6cb3fe5fec = t726;
    *(uint8_t*)0xc606ba6cb3fe5fec = t726;

    // 0x215cec3007f633e: add byte ptr [rax], al
    *(uint8_t*)0xc606ba6cb3fe5fec = t727;
    *(uint8_t*)0xc606ba6cb3fe5fec = t727;

    // 0x215cec3007f6340: add byte ptr [rax], al
    *(uint8_t*)0xc606ba6cb3fe5fec = t728;
    *(uint8_t*)0xc606ba6cb3fe5fec = t728;

    // 0x215cec3007f6342: add byte ptr [rax], al
    *(uint8_t*)0xc606ba6cb3fe5fec = t729;
    *(uint8_t*)0xc606ba6cb3fe5fec = t729;
```
