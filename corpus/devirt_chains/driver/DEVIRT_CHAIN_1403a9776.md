# Devirtualized pseudocode — chain driver_1403a9776

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403a9776` |
| seed | `0x48052dbfb376adcf` |
| insns_emulated | `4000` |
| expected_insns | `2043` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1409d62fc` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3404 |
| raw mem_writes | 5246 |
| stmts after lifting | 8650 |
| constant-only writes before fold | 5903 |
| constant-only writes after fold  | 5903 |
| byte-stores coalesced | 547 |
| stmts killed by DCE | 4779 |
| CSE duplicate RHS avoided | 69 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.23 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0xda98f6f510e4d82
   rdx = 0xb12583823c07e4ec
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001fec30
   rip = 0x1409d62ff
```

## CSE common sub-expressions

```
    t1 = (v2860 - v2807)
    t2 = (v2951 * v2949)
    t3 = (v2968 + v2953)
    t4 = (v2953 + v2057)
    t5 = (v3172 + v2862)
    t6 = (v3182 + v2807)
    t7 = (v3228 + v2862)
    t8 = (v3238 + v2807)
    t9 = (v2862 + v3297)
   t10 = (v3307 + v3254)
   t11 = (v3355 - v3060)
   t12 = (v3172 + v3357)
   t13 = (v3182 + v3060)
   t14 = (v3228 + v3357)
   t15 = (v3238 + v3060)
   t16 = (v3297 + v3357)
   t17 = (v3307 + v3060)
   t18 = (v3516 - v3509)
   t19 = (v3526 + v3518)
   t20 = (v3509 + v3060)
   t21 = (v3586 - v3579)
   t22 = (v3596 + v3588)
   t23 = (v3579 + v3060)
   t24 = (v3635 - v3628)
   t25 = (v3645 + v3637)
   t26 = (v3628 + v3060)
   t27 = (v3357 - v3677)
   t28 = (v3692 + v3684)
   t29 = (v3677 + v3060)
   t30 = (v3934 & v3921)
   t31 = (v3945 & v3921)
   t32 = (v3060 >> 0x25)
   t33 = zext<?>(v3995)
   t34 = (v3996 << 0x25)
   t35 = (v3947 - v3893)
   t36 = (v4032 + v4025)
   t37 = (v5494 ^ v5490)
   t38 = (v5496 * v5490)
   t39 = (v5507 >> 0x3c)
   t40 = (v5516 >> 0x20)
   t41 = (v5518 >> (zext<64>(extract<7:0>(v5509)) & 0x3f))
   t42 = (v5525 ^ v5503)
   t43 = (v5541 ^ v5539)
   t44 = (v5543 * v5539)
   t45 = (v5554 >> 0x3c)
   t46 = (v5563 >> 0x20)
   t47 = (v5565 >> (zext<64>(extract<7:0>(v5556)) & 0x3f))
   t48 = (v5532 * v5490)
   t49 = (v5572 ^ v5550)
   t50 = (v5583 * v5539)
   t51 = (v5590 ^ v5579)
   t52 = concat(0x0, ((v5690 == 0) ? 0x1 : 0x0))
   t53 = concat(0x0, ((v5690 == 1) ? 0x1 : 0x0))
   t54 = (v5722 ^ v5720)
   t55 = (v5724 * v5720)
   t56 = (v5735 >> 0x3c)
   t57 = (v5744 >> 0x20)
   t58 = (v5746 >> (zext<64>(extract<7:0>(v5737)) & 0x3f))
   t59 = (v5753 ^ v5731)
   t60 = (v5760 * v5720)
   t61 = (v5767 ^ v5579)
   t62 = concat(0x0, ((v5793 == 0) ? 0x1 : 0x0))
   t63 = concat(0x0, ((v5793 == 1) ? 0x1 : 0x0))
   t64 = (v5816 ^ v5814)
   t65 = (v5820 * v5814)
   t66 = (v5831 >> 0x3c)
   t67 = (v5840 >> 0x20)
   t68 = (v5842 >> (zext<64>(extract<7:0>(v5833)) & 0x3f))
   t69 = (v5849 ^ v5827)
   t70 = (v5856 * v5814)
   t71 = zext<?>(v5867)
   t72 = concat(extract<63:8>(v5868), (((v5690 == 1) ? 0x1 : 0x0) & ((v5793 == 1) ? 0x1 : 0x0)))
   t73 = concat(extract<63:8>(v5868), 0x0)
   t74 = (v5863 ^ v5579)
   t75 = concat(0x0, ((v5913 == 0) ? 0x1 : 0x0))
   t76 = concat(0x0, ((v5913 == 1) ? 0x1 : 0x0))
   t77 = zext<?>(v5930)
   t78 = (v5942 ^ v5940)
   t79 = (v5944 * v5940)
   t80 = (v5955 >> 0x3c)
   t81 = (v5964 >> 0x20)
   t82 = (v5966 >> (zext<64>(extract<7:0>(v5957)) & 0x3f))
   t83 = (v5973 ^ v5951)
   t84 = (v5980 * v5940)
   t85 = (v5987 ^ v5579)
   t86 = (v6019 + v5991)
   t87 = (v6043 ^ v6039)
   t88 = (v6045 * v6039)
   t89 = (v6056 >> 0x3c)
   t90 = (v6065 >> 0x20)
   t91 = (v6067 >> (zext<64>(extract<7:0>(v6058)) & 0x3f))
   t92 = (v6074 ^ v6052)
   t93 = (v6090 ^ v6088)
   t94 = (v6092 * v6088)
   t95 = (v6103 >> 0x3c)
   t96 = (v6112 >> 0x20)
   t97 = (v6114 >> (zext<64>(extract<7:0>(v6105)) & 0x3f))
   t98 = (v6081 * v6039)
   t99 = (v6121 ^ v6099)
  t100 = (v6132 * v6088)
  t101 = (v6139 ^ v6128)
  t102 = (v6152 ^ v6150)
  t103 = (v6154 * v6150)
  t104 = (v6165 >> 0x3c)
  t105 = (v6174 >> 0x20)
  t106 = (v6176 >> (zext<64>(extract<7:0>(v6167)) & 0x3f))
  t107 = (v6190 ^ v6143)
  t108 = (v6183 ^ v6161)
  t109 = (v6199 * v6150)
  t110 = (v6206 ^ v6128)
  t111 = (v6217 ^ v6210)
  t112 = (v6226 | v6192)
  t113 = concat(0x0, ((v6336 == 1) ? 0x1 : 0x0))
  t114 = (v6353 ^ v6351)
  t115 = (v6357 * v6351)
  t116 = (v6368 >> 0x3c)
  t117 = (v6377 >> 0x20)
  t118 = (v6379 >> (zext<64>(extract<7:0>(v6370)) & 0x3f))
  t119 = (v6386 ^ v6364)
  t120 = (v6393 * v6351)
  t121 = (v6400 ^ v6128)
  t122 = (v6418 ^ v6411)
  t123 = concat(0x0, ((v6432 == 1) ? 0x1 : 0x0))
  t124 = (v6451 ^ v6449)
  t125 = (v6453 * v6449)
  t126 = (v6464 >> 0x3c)
  t127 = (v6473 >> 0x20)
  t128 = (v6475 >> (zext<64>(extract<7:0>(v6466)) & 0x3f))
  t129 = (v6482 ^ v6460)
  t130 = (v6509 * v6449)
  t131 = (v6516 ^ v6128)
  t132 = (v6564 + v6556)
  t133 = (v6608 ^ v6604)
  t134 = (v6610 * v6604)
  t135 = (v6621 >> 0x3c)
  t136 = (v6630 >> 0x20)
  t137 = (v6632 >> (zext<64>(extract<7:0>(v6623)) & 0x3f))
  t138 = (v6648 ^ v6646)
  t139 = (v6652 * v6646)
  t140 = (v6663 >> 0x3c)
  t141 = (v6672 >> 0x20)
  t142 = (v6674 >> (zext<64>(extract<7:0>(v6665)) & 0x3f))
  t143 = (v6639 ^ v6617)
  t144 = (v6688 * v6604)
  t145 = (v6681 ^ v6659)
  t146 = (v6699 * v6646)
  t147 = (v6695 ^ v6706)
  t148 = (v6717 ^ v6710)
  t149 = (v6728 ^ v6726)
  t150 = (v6730 * v6726)
  t151 = (v6741 >> 0x3c)
  t152 = (v6750 >> 0x20)
  t153 = (v6752 >> (zext<64>(extract<7:0>(v6743)) & 0x3f))
  t154 = (v6759 ^ v6737)
  t155 = (v6766 * v6726)
  t156 = (v6773 ^ v6706)
  t157 = (v6784 ^ v6777)
  t158 = (v6786 | v6719)
  t159 = concat(extract<63:8>(v6836), ((v6841 == 1) ? 0x1 : 0x0))
  t160 = (v6847 ^ v6845)
  t161 = (v6849 * v6845)
  t162 = (v6860 >> 0x3c)
  t163 = (v6869 >> 0x20)
  t164 = (v6871 >> (zext<64>(extract<7:0>(v6862)) & 0x3f))
  t165 = (v6878 ^ v6856)
  t166 = (v6885 * v6845)
  t167 = concat(extract<63:8>(v6836), 0x0)
  t168 = (v6892 ^ v6706)
  t169 = concat(0x0, ((v6918 == 1) ? 0x1 : 0x0))
  t170 = (v6943 ^ v6941)
  t171 = (v6945 * v6941)
  t172 = (v6956 >> 0x3c)
  t173 = (v6965 >> 0x20)
  t174 = (v6967 >> (zext<64>(extract<7:0>(v6958)) & 0x3f))
  t175 = (v6974 ^ v6952)
  t176 = (v6981 * v6941)
  t177 = (v6988 ^ v6706)
  t178 = (v7043 + v7035)
  t179 = (v7160 * v7162)
  t180 = (v7170 * v7168)
  t181 = (v7176 * v7162)
  t182 = (v7249 + v7241)
  t183 = zext<?>(v7381)
  t184 = concat(extract<63:8>(v7382), (((v5913 == 0) ? 0x1 : 0x0) | ((v5793 == 0) ? 0x1 : 0x0)))
  t185 = (v7379 | v7393)
  t186 = (v7395 | v7384)
  t187 = (v7402 | v7416)
  t188 = (v7441 * v7434)
  t189 = (v7447 + v7443)
  t190 = (v7449 * v3060)
  t191 = zext<?>(v7495)
  t192 = concat(extract<63:8>(v7496), (((v5690 == 0) ? 0x1 : 0x0) | 0x1))
  t193 = concat(extract<63:8>(v7496), ((((v5690 == 0) ? 0x1 : 0x0) | 0x1) | (((v5913 == 0) ? 0x1 : 0x0) | ((v5793 == 0) ? 0x1 : 0x0))))
  t194 = concat(extract<63:8>(v7496), (((((v5690 == 0) ? 0x1 : 0x0) | 0x1) | (((v5913 == 0) ? 0x1 : 0x0) | ((v5793 == 0) ? 0x1 : 0x0))) & 0x59))
  t195 = (v7532 * v2794)
  t196 = zext<?>(v7570)
  t197 = (v7591 * v7584)
  t198 = (v7593 + v7534)
  t199 = (v7616 * v7618)
  t200 = (v7618 * v7624)
  t201 = (v7632 & v7630)
  t202 = (v7485 & v7630)
  t203 = (v7474 >> 0x26)
  t204 = zext<?>(v7664)
  t205 = zext<?>(v7680)
  t206 = zext<?>(v7704)
  t207 = (v7705 << 0x26)
  t208 = (v7727 * v7720)
  t209 = (v7720 + v7626)
  t210 = (v7729 + v7626)
  t211 = (v7743 * v3077)
  t212 = (v7952 * v7934)
  t213 = (v7584 * v2989)
  t214 = (v8022 + v7534)
  t215 = zext<?>(v8129)
  t216 = concat(extract<63:8>(v8130), (((v5913 == 1) ? 0x1 : 0x0) & ((v5793 == 1) ? 0x1 : 0x0)))
  t217 = concat(extract<63:8>(v8130), 0x0)
  t218 = (v8253 | v6331)
  t219 = concat(0x0, ((v8260 == 0) ? 0x1 : 0x0))
  t220 = concat(0x0, (((v8260 == 0) ? 0x1 : 0x0) | 0x1))
  t221 = concat(extract<63:8>(v8393), (v7569 & 0x59))
  t222 = zext<?>(v8403)
  t223 = zext<?>(v8407)
  t224 = zext<?>(v8410)
  t225 = (v8418 * v8234)
  t226 = (v8486 + v8478)
  t227 = (v8516 + v8508)
  t228 = (v8577 + v5991)
  t229 = (v9044 + v9025)
  t230 = (v9097 - v9095)
  t231 = (v9099 - v9067)
  t232 = (v9120 - v9118)
  t233 = (v9136 + v9128)
  t234 = (v9118 + v9095)
  t235 = (v9161 + v9067)
  t236 = (v9169 + v9157)
  t237 = (v12206 * v12208)
  t238 = (v12233 >> 0x2c)
  t239 = (v12210 + v12242)
  t240 = (v12252 * v12235)
  t241 = (v12242 + v12235)
  t242 = (v12254 + v12242)
  t243 = (v12268 * v12208)
  t244 = (v12270 + v12242)
  t245 = (v12242 + v12208)
  t246 = (v12522 - v12520)
  t247 = (v12554 | v12556)
  t248 = (v12231 + v12556)
  t249 = (v12565 - v12558)
  t250 = (v12618 + v12520)
  t251 = (v12641 * v12643)
  t252 = (v12651 * v12649)
  t253 = (v12659 & v12657)
  t254 = (v12567 & v12657)
  t255 = (v12556 >> 0x28)
  t256 = (v12231 >> 0x28)
  t257 = zext<?>(v12689)
  t258 = zext<?>(v12692)
  t259 = zext<?>(v12708)
  t260 = (v12569 & v12657)
  t261 = zext<?>(v12732)
  t262 = (v12733 << 0x28)
  t263 = (v12741 | v12717)
  t264 = (v12755 * v12748)
  t265 = (v12748 + v12653)
  t266 = (v12757 + v12653)
  t267 = (v12797 * v12643)
  t268 = (v12803 * v12643)
  t269 = concat(extract<63:8>(v12990), 0x1)
  t270 = zext<?>(v14542)
  t271 = zext<?>(v14619)
  t272 = zext<?>(v15000)
  t273 = zext<?>(v15039)
  t274 = zext<?>(v15116)
  t275 = zext<?>(v15269)
  t276 = concat(extract<63:8>(v13491), 0x0)
  t277 = concat(extract<63:8>(v13515), 0x1)
  t278 = sext<?>(v16144)
  t279 = (0x50 + v16145)
  t280 = zext<?>(v16151)
  t281 = zext<?>(v16602)
  t282 = (v18115 + v17192)
  t283 = (v21302 + v18130)
  t284 = (v21322 + v21393)
  t285 = (v22067 + v18201)
  t286 = (v22079 + v22061)
  t287 = -(v22140)
  t288 = (v22152 + v22140)
  t289 = (v22555 * v22542)
  t290 = (v22576 * v22574)
  t291 = (v22578 + v22593)
  t292 = (v24232 * v24230)
  t293 = extract<63:56>(v2048)
  t294 = extract<55:48>(v2048)
  t295 = extract<47:40>(v2048)
  t296 = extract<39:32>(v2048)
  t297 = extract<31:24>(v2048)
  t298 = extract<23:16>(v2048)
  t299 = extract<15:8>(v2048)
  t300 = extract<63:56>(v2050)
  t301 = extract<55:48>(v2050)
  t302 = extract<47:40>(v2050)
  t303 = extract<39:32>(v2050)
  t304 = extract<31:24>(v2050)
  t305 = extract<23:16>(v2050)
  t306 = extract<15:8>(v2050)
  t307 = extract<63:56>(v2054)
  t308 = extract<55:48>(v2054)
  t309 = extract<47:40>(v2054)
  t310 = extract<39:32>(v2054)
  t311 = extract<31:24>(v2054)
  t312 = extract<23:16>(v2054)
  t313 = extract<15:8>(v2054)
  t314 = extract<63:56>(v2058)
  t315 = extract<55:48>(v2058)
  t316 = extract<47:40>(v2058)
  t317 = extract<39:32>(v2058)
  t318 = extract<31:24>(v2058)
  t319 = extract<23:16>(v2058)
  t320 = extract<15:8>(v2058)
  t321 = extract<63:56>(v2056)
  t322 = extract<55:48>(v2056)
  t323 = extract<47:40>(v2056)
  t324 = extract<39:32>(v2056)
  t325 = extract<31:24>(v2056)
  t326 = extract<23:16>(v2056)
  t327 = extract<15:8>(v2056)
  t328 = extract<63:56>(v2051)
  t329 = extract<55:48>(v2051)
  t330 = extract<47:40>(v2051)
  t331 = extract<39:32>(v2051)
  t332 = extract<31:24>(v2051)
  t333 = extract<23:16>(v2051)
  t334 = extract<15:8>(v2051)
  t335 = extract<63:56>(v2053)
  t336 = extract<55:48>(v2053)
  t337 = extract<47:40>(v2053)
  t338 = extract<39:32>(v2053)
  t339 = extract<31:24>(v2053)
  t340 = extract<23:16>(v2053)
  t341 = extract<15:8>(v2053)
  t342 = extract<63:56>(v2055)
  t343 = extract<55:48>(v2055)
  t344 = extract<47:40>(v2055)
  t345 = extract<39:32>(v2055)
  t346 = extract<31:24>(v2055)
  t347 = extract<23:16>(v2055)
  t348 = extract<15:8>(v2055)
  t349 = extract<63:56>(v2057)
  t350 = extract<55:48>(v2057)
  t351 = extract<47:40>(v2057)
  t352 = extract<39:32>(v2057)
  t353 = extract<31:24>(v2057)
  t354 = extract<23:16>(v2057)
  t355 = extract<15:8>(v2057)
  t356 = extract<63:56>(v2403)
  t357 = extract<55:48>(v2403)
  t358 = extract<47:40>(v2403)
  t359 = extract<39:32>(v2403)
  t360 = extract<31:24>(v2403)
  t361 = extract<23:16>(v2403)
  t362 = extract<15:8>(v2403)
  t363 = extract<63:56>(v2059)
  t364 = extract<55:48>(v2059)
  t365 = extract<47:40>(v2059)
  t366 = extract<39:32>(v2059)
  t367 = extract<31:24>(v2059)
  t368 = extract<23:16>(v2059)
  t369 = extract<15:8>(v2059)
  t370 = extract<63:56>(v2049)
  t371 = extract<55:48>(v2049)
  t372 = extract<47:40>(v2049)
  t373 = extract<39:32>(v2049)
  t374 = extract<31:24>(v2049)
  t375 = extract<23:16>(v2049)
  t376 = extract<15:8>(v2049)
  t377 = extract<63:56>(v2794)
  t378 = extract<55:48>(v2794)
  t379 = extract<47:40>(v2794)
  t380 = extract<39:32>(v2794)
  t381 = extract<31:24>(v2794)
  t382 = extract<23:16>(v2794)
  t383 = extract<15:8>(v2794)
  t384 = extract<63:56>(v2970)
  t385 = extract<55:48>(v2970)
  t386 = extract<47:40>(v2970)
  t387 = extract<39:32>(v2970)
  t388 = extract<31:24>(v2970)
  t389 = extract<23:16>(v2970)
  t390 = extract<15:8>(v2970)
  t391 = extract<63:56>(v2989)
  t392 = extract<55:48>(v2989)
  t393 = extract<47:40>(v2989)
  t394 = extract<39:32>(v2989)
  t395 = extract<31:24>(v2989)
  t396 = extract<23:16>(v2989)
  t397 = extract<15:8>(v2989)
  t398 = extract<63:56>(v3021)
  t399 = extract<55:48>(v3021)
  t400 = extract<47:40>(v3021)
  t401 = extract<39:32>(v3021)
  t402 = extract<31:24>(v3021)
  t403 = extract<23:16>(v3021)
  t404 = extract<15:8>(v3021)
  t405 = extract<63:56>(v3047)
  t406 = extract<55:48>(v3047)
  t407 = extract<47:40>(v3047)
  t408 = extract<39:32>(v3047)
  t409 = extract<31:24>(v3047)
  t410 = extract<23:16>(v3047)
  t411 = extract<15:8>(v3047)
  t412 = extract<63:56>(v3077)
  t413 = extract<55:48>(v3077)
  t414 = extract<47:40>(v3077)
  t415 = extract<39:32>(v3077)
  t416 = extract<31:24>(v3077)
  t417 = extract<23:16>(v3077)
  t418 = extract<15:8>(v3077)
  t419 = extract<63:56>(v3129)
  t420 = extract<55:48>(v3129)
  t421 = extract<47:40>(v3129)
  t422 = extract<39:32>(v3129)
  t423 = extract<31:24>(v3129)
  t424 = extract<23:16>(v3129)
  t425 = extract<15:8>(v3129)
  t426 = extract<63:56>(v2807)
  t427 = extract<55:48>(v2807)
  t428 = extract<47:40>(v2807)
  t429 = extract<39:32>(v2807)
  t430 = extract<31:24>(v2807)
  t431 = extract<23:16>(v2807)
  t432 = extract<15:8>(v2807)
  t433 = extract<63:56>(v3714)
  t434 = extract<55:48>(v3714)
  t435 = extract<47:40>(v3714)
  t436 = extract<39:32>(v3714)
  t437 = extract<31:24>(v3714)
  t438 = extract<23:16>(v3714)
  t439 = extract<15:8>(v3714)
  t440 = extract<63:56>(v3060)
  t441 = extract<55:48>(v3060)
  t442 = extract<47:40>(v3060)
  t443 = extract<39:32>(v3060)
  t444 = extract<31:24>(v3060)
  t445 = extract<23:16>(v3060)
  t446 = extract<15:8>(v3060)
  t447 = extract<31:0>(v3969)
  t448 = (v5661 - v5668)
  t449 = (v5771 - v5778)
  t450 = ((v5793 == 1) ? 0x1 : 0x0)
  t451 = extract<31:0>(v5707)
  t452 = (v5884 - v5891)
  t453 = extract<31:0>(v5928)
  t454 = ((v5913 == 1) ? 0x1 : 0x0)
  t455 = extract<63:56>(v5991)
  t456 = extract<55:48>(v5991)
  t457 = extract<47:40>(v5991)
  t458 = extract<39:32>(v5991)
  t459 = extract<31:24>(v5991)
  t460 = extract<23:16>(v5991)
  t461 = extract<15:8>(v5991)
  t462 = extract<63:56>(v6331)
  t463 = extract<55:48>(v6331)
  t464 = extract<47:40>(v6331)
  t465 = extract<39:32>(v6331)
  t466 = extract<31:24>(v6331)
  t467 = extract<23:16>(v6331)
  t468 = extract<15:8>(v6331)
  t469 = extract<63:56>(v6427)
  t470 = extract<55:48>(v6427)
  t471 = extract<47:40>(v6427)
  t472 = extract<39:32>(v6427)
  t473 = extract<31:24>(v6427)
  t474 = extract<23:16>(v6427)
  t475 = extract<15:8>(v6427)
  t476 = extract<63:56>(v6527)
  t477 = extract<55:48>(v6527)
  t478 = extract<47:40>(v6527)
  t479 = extract<39:32>(v6527)
  t480 = extract<31:24>(v6527)
  t481 = extract<23:16>(v6527)
  t482 = extract<15:8>(v6527)
  t483 = (v6903 - v6910)
  t484 = extract<63:56>(v7360)
  t485 = extract<55:48>(v7360)
  t486 = extract<47:40>(v7360)
  t487 = extract<39:32>(v7360)
  t488 = extract<31:24>(v7360)
  t489 = extract<23:16>(v7360)
  t490 = extract<15:8>(v7360)
  t491 = extract<31:0>(v7379)
  t492 = extract<63:56>(v7457)
  t493 = extract<55:48>(v7457)
  t494 = extract<47:40>(v7457)
  t495 = extract<39:32>(v7457)
  t496 = extract<31:24>(v7457)
  t497 = extract<23:16>(v7457)
  t498 = extract<15:8>(v7457)
  t499 = extract<31:0>(v7416)
  t500 = extract<63:56>(v7534)
  t501 = extract<55:48>(v7534)
  t502 = extract<47:40>(v7534)
  t503 = extract<39:32>(v7534)
  t504 = extract<31:24>(v7534)
  t505 = extract<23:16>(v7534)
  t506 = extract<15:8>(v7534)
  t507 = (((((v5690 == 0) ? 0x1 : 0x0) | 0x1) | (((v5913 == 0) ? 0x1 : 0x0) | ((v5793 == 0) ? 0x1 : 0x0))) & 0x59)
  t508 = zext<?>(v7569)
  t509 = extract<63:56>(v7571)
  t510 = extract<55:48>(v7571)
  t511 = extract<47:40>(v7571)
  t512 = extract<39:32>(v7571)
  t513 = extract<31:24>(v7570)
  t514 = extract<23:16>(v7570)
  t515 = extract<15:8>(v7570)
  t516 = extract<63:56>(v7597)
  t517 = extract<55:48>(v7597)
  t518 = extract<47:40>(v7597)
  t519 = extract<39:32>(v7597)
  t520 = extract<31:24>(v7597)
  t521 = extract<23:16>(v7597)
  t522 = extract<15:8>(v7597)
  t523 = extract<31:0>(v7655)
  t524 = (v7641 - v7634)
  t525 = (extract<31:0>(v7655) + zext<?>(v7674))
  t526 = (v7680 - (v7664 + zext<?>(v7698)))
  t527 = extract<63:56>(v8003)
  t528 = extract<55:48>(v8003)
  t529 = extract<47:40>(v8003)
  t530 = extract<39:32>(v8003)
  t531 = extract<31:24>(v8003)
  t532 = extract<23:16>(v8003)
  t533 = extract<15:8>(v8003)
  t534 = extract<63:56>(v8277)
  t535 = extract<55:48>(v8277)
  t536 = extract<47:40>(v8277)
  t537 = extract<39:32>(v8277)
  t538 = extract<31:24>(v8277)
  t539 = extract<23:16>(v8277)
  t540 = extract<15:8>(v8277)
  t541 = extract<63:56>(v8290)
  t542 = extract<55:48>(v8290)
  t543 = extract<47:40>(v8290)
  t544 = extract<39:32>(v8290)
  t545 = extract<31:24>(v8290)
  t546 = extract<23:16>(v8290)
  t547 = extract<15:8>(v8290)
  t548 = extract<63:56>(v8303)
  t549 = extract<55:48>(v8303)
  t550 = extract<47:40>(v8303)
  t551 = extract<39:32>(v8303)
  t552 = extract<31:24>(v8303)
  t553 = extract<23:16>(v8303)
  t554 = extract<15:8>(v8303)
  t555 = extract<63:56>(v7812)
  t556 = extract<55:48>(v7812)
  t557 = extract<47:40>(v7812)
  t558 = extract<39:32>(v7812)
  t559 = extract<31:24>(v7812)
  t560 = extract<23:16>(v7812)
  t561 = extract<15:8>(v7812)
  t562 = extract<63:56>(v8338)
  t563 = extract<55:48>(v8338)
  t564 = extract<47:40>(v8338)
  t565 = extract<39:32>(v8338)
  t566 = extract<31:24>(v8338)
  t567 = extract<23:16>(v8338)
  t568 = extract<15:8>(v8338)
  t569 = extract<63:56>(v8026)
  t570 = extract<55:48>(v8026)
  t571 = extract<47:40>(v8026)
  t572 = extract<39:32>(v8026)
  t573 = extract<31:24>(v8026)
  t574 = extract<23:16>(v8026)
  t575 = extract<15:8>(v8026)
  t576 = (v7569 & 0x59)
  t577 = zext<?>(v8402)
  t578 = (((v8260 == 0) ? 0x1 : 0x0) | 0x1)
  t579 = zext<?>(v8406)
  t580 = (v8407 & v8403)
  t581 = extract<63:56>(v8429)
  t582 = extract<55:48>(v8429)
  t583 = extract<47:40>(v8429)
  t584 = extract<39:32>(v8429)
  t585 = extract<31:24>(v8429)
  t586 = extract<23:16>(v8429)
  t587 = extract<15:8>(v8429)
  t588 = extract<63:56>(v8585)
  t589 = extract<55:48>(v8585)
  t590 = extract<47:40>(v8585)
  t591 = extract<39:32>(v8585)
  t592 = extract<31:24>(v8585)
  t593 = extract<23:16>(v8585)
  t594 = extract<15:8>(v8585)
  t595 = extract<63:56>(v8806)
  t596 = extract<55:48>(v8806)
  t597 = extract<47:40>(v8806)
  t598 = extract<39:32>(v8806)
  t599 = extract<31:24>(v8806)
  t600 = extract<23:16>(v8806)
  t601 = extract<15:8>(v8806)
  t602 = extract<63:56>(v9046)
  t603 = extract<55:48>(v9046)
  t604 = extract<47:40>(v9046)
  t605 = extract<39:32>(v9046)
  t606 = extract<31:24>(v9046)
  t607 = extract<23:16>(v9046)
  t608 = extract<15:8>(v9046)
  t609 = extract<63:56>(v9095)
  t610 = extract<55:48>(v9095)
  t611 = extract<47:40>(v9095)
  t612 = extract<39:32>(v9095)
  t613 = extract<31:24>(v9095)
  t614 = extract<23:16>(v9095)
  t615 = extract<15:8>(v9095)
  t616 = extract<63:56>(v9177)
  t617 = extract<55:48>(v9177)
  t618 = extract<47:40>(v9177)
  t619 = extract<39:32>(v9177)
  t620 = extract<31:24>(v9177)
  t621 = extract<23:16>(v9177)
  t622 = extract<15:8>(v9177)
  t623 = extract<63:56>(v10128)
  t624 = extract<55:48>(v10128)
  t625 = extract<47:40>(v10128)
  t626 = extract<39:32>(v10128)
  t627 = extract<31:24>(v10128)
  t628 = extract<23:16>(v10128)
  t629 = extract<15:8>(v10128)
  t630 = extract<63:56>(v10141)
  t631 = extract<55:48>(v10141)
  t632 = extract<47:40>(v10141)
  t633 = extract<39:32>(v10141)
  t634 = extract<31:24>(v10141)
  t635 = extract<23:16>(v10141)
  t636 = extract<15:8>(v10141)
  t637 = extract<63:56>(v10156)
  t638 = extract<55:48>(v10156)
  t639 = extract<47:40>(v10156)
  t640 = extract<39:32>(v10156)
  t641 = extract<31:24>(v10156)
  t642 = extract<23:16>(v10156)
  t643 = extract<15:8>(v10156)
  t644 = extract<63:56>(v10169)
  t645 = extract<55:48>(v10169)
  t646 = extract<47:40>(v10169)
  t647 = extract<39:32>(v10169)
  t648 = extract<31:24>(v10169)
  t649 = extract<23:16>(v10169)
  t650 = extract<15:8>(v10169)
  t651 = extract<63:56>(v10182)
  t652 = extract<55:48>(v10182)
  t653 = extract<47:40>(v10182)
  t654 = extract<39:32>(v10182)
  t655 = extract<31:24>(v10182)
  t656 = extract<23:16>(v10182)
  t657 = extract<15:8>(v10182)
  t658 = extract<63:56>(v10199)
  t659 = extract<55:48>(v10199)
  t660 = extract<47:40>(v10199)
  t661 = extract<39:32>(v10199)
  t662 = extract<31:24>(v10199)
  t663 = extract<23:16>(v10199)
  t664 = extract<15:8>(v10199)
  t665 = extract<63:56>(v12622)
  t666 = extract<55:48>(v12622)
  t667 = extract<47:40>(v12622)
  t668 = extract<39:32>(v12622)
  t669 = extract<31:24>(v12622)
  t670 = extract<23:16>(v12622)
  t671 = extract<15:8>(v12622)
  t672 = extract<31:0>(v12682)
  t673 = (v12689 | extract<31:0>(v12675))
  t674 = (v12668 - v12661)
  t675 = ((extract<31:0>(v12682) + extract<31:0>(v12675)) + zext<?>(v12702))
  t676 = (v12668 - v12717)
  t677 = (v12708 - (v12692 + zext<?>(v12726)))
  t678 = extract<63:56>(v12990)
  t679 = extract<55:48>(v12990)
  t680 = extract<47:40>(v12990)
  t681 = extract<39:32>(v12990)
  t682 = extract<31:24>(v12990)
  t683 = extract<23:16>(v12990)
  t684 = extract<15:8>(v12990)
  t685 = extract<63:56>(v12864)
  t686 = extract<55:48>(v12864)
  t687 = extract<47:40>(v12864)
  t688 = extract<39:32>(v12864)
  t689 = extract<31:24>(v12864)
  t690 = extract<23:16>(v12864)
  t691 = extract<15:8>(v12864)
  t692 = extract<63:56>(v13054)
  t693 = extract<55:48>(v13054)
  t694 = extract<47:40>(v13054)
  t695 = extract<39:32>(v13054)
  t696 = extract<31:24>(v13054)
  t697 = extract<23:16>(v13054)
  t698 = extract<15:8>(v13054)
  t699 = extract<63:56>(v13087)
  t700 = extract<55:48>(v13087)
  t701 = extract<47:40>(v13087)
  t702 = extract<39:32>(v13087)
  t703 = extract<31:24>(v13087)
  t704 = extract<23:16>(v13087)
  t705 = extract<15:8>(v13087)
  t706 = extract<63:56>(v13515)
  t707 = extract<55:48>(v13515)
  t708 = extract<47:40>(v13515)
  t709 = extract<39:32>(v13515)
  t710 = extract<31:24>(v13515)
  t711 = extract<23:16>(v13515)
  t712 = extract<15:8>(v13515)
  t713 = extract<63:56>(v13491)
  t714 = extract<55:48>(v13491)
  t715 = extract<47:40>(v13491)
  t716 = extract<39:32>(v13491)
  t717 = extract<31:24>(v13491)
  t718 = extract<23:16>(v13491)
  t719 = extract<15:8>(v13491)
  t720 = extract<63:56>(v13513)
  t721 = extract<55:48>(v13513)
  t722 = extract<47:40>(v13513)
  t723 = extract<39:32>(v13513)
  t724 = extract<31:24>(v13513)
  t725 = extract<23:16>(v13513)
  t726 = extract<15:8>(v13513)
  t727 = extract<63:56>(v13499)
  t728 = extract<55:48>(v13499)
  t729 = extract<47:40>(v13499)
  t730 = extract<39:32>(v13499)
  t731 = extract<31:24>(v13499)
  t732 = extract<23:16>(v13499)
  t733 = extract<15:8>(v13499)
  t734 = extract<63:56>(v13531)
  t735 = extract<55:48>(v13531)
  t736 = extract<47:40>(v13531)
  t737 = extract<39:32>(v13531)
  t738 = extract<31:24>(v13531)
  t739 = extract<23:16>(v13531)
  t740 = extract<15:8>(v13531)
  t741 = extract<63:56>(v13521)
  t742 = extract<55:48>(v13521)
  t743 = extract<47:40>(v13521)
  t744 = extract<39:32>(v13521)
  t745 = extract<31:24>(v13521)
  t746 = extract<23:16>(v13521)
  t747 = extract<15:8>(v13521)
  t748 = extract<63:56>(v13529)
  t749 = extract<55:48>(v13529)
  t750 = extract<47:40>(v13529)
  t751 = extract<39:32>(v13529)
  t752 = extract<31:24>(v13529)
  t753 = extract<23:16>(v13529)
  t754 = extract<15:8>(v13529)
  t755 = extract<63:56>(v13485)
  t756 = extract<55:48>(v13485)
  t757 = extract<47:40>(v13485)
  t758 = extract<39:32>(v13485)
  t759 = extract<31:24>(v13485)
  t760 = extract<23:16>(v13485)
  t761 = extract<15:8>(v13485)
  t762 = extract<63:56>(v13509)
  t763 = extract<55:48>(v13509)
  t764 = extract<47:40>(v13509)
  t765 = extract<39:32>(v13509)
  t766 = extract<31:24>(v13509)
  t767 = extract<23:16>(v13509)
  t768 = extract<15:8>(v13509)
  t769 = concat(v13829, v13830, v13831, v13832, v13833, v13834, v13835, v13836, v13810, v13811, v13812, v13813, v13814, v13815, v13816, v13817)
  t770 = concat(v13870, v13871, v13872, v13873, v13874, v13875, v13876, v13877, v13859, v13860, v13861, v13862, v13863, v13864, v13865, v13866)
  t771 = concat(v14166, v14167, v14168, v14169, v14170, v14171, v14172, v14173, v14155, v14156, v14157, v14158, v14159, v14160, v14161, v14162)
  t772 = concat(v14188, v14189, v14190, v14191, v14192, v14193, v14194, v14195, v14177, v14178, v14179, v14180, v14181, v14182, v14183, v14184)
  t773 = concat(v14229, v14230, v14231, v14232, v14233, v14234, v14235, v14236, v14210, v14211, v14212, v14213, v14214, v14215, v14216, v14217)
  t774 = concat(v14319, v14320, v14321, v14322, v14323, v14324, v14325, v14326, v14300, v14301, v14302, v14303, v14304, v14305, v14306, v14307)
  t775 = extract<63:56>(v16041)
  t776 = extract<55:48>(v16041)
  t777 = extract<47:40>(v16041)
  t778 = extract<39:32>(v16041)
  t779 = extract<31:24>(v16041)
  t780 = extract<23:16>(v16041)
  t781 = extract<15:8>(v16041)
  t782 = concat(v15626, v15622, v15645, v3001)
  t783 = concat(v16170, v16171, v16172, v16173, v16174, v16175, v16176, v16177, v15012, v15013, v15014, v15015, v15016, v15017, v15018, v15019)
  t784 = extract<63:56>(v17104)
  t785 = extract<55:48>(v17104)
  t786 = extract<47:40>(v17104)
  t787 = extract<39:32>(v17104)
  t788 = extract<31:24>(v17104)
  t789 = extract<23:16>(v17104)
  t790 = extract<15:8>(v17104)
  t791 = extract<63:56>(v17201)
  t792 = extract<55:48>(v17201)
  t793 = extract<47:40>(v17201)
  t794 = extract<39:32>(v17201)
  t795 = extract<31:24>(v17201)
  t796 = extract<23:16>(v17201)
  t797 = extract<15:8>(v17201)
  t798 = extract<63:56>(v17192)
  t799 = extract<55:48>(v17192)
  t800 = extract<47:40>(v17192)
  t801 = extract<39:32>(v17192)
  t802 = extract<31:24>(v17192)
  t803 = extract<23:16>(v17192)
  t804 = extract<15:8>(v17192)
  t805 = extract<63:56>(v17183)
  t806 = extract<55:48>(v17183)
  t807 = extract<47:40>(v17183)
  t808 = extract<39:32>(v17183)
  t809 = extract<31:24>(v17183)
  t810 = extract<23:16>(v17183)
  t811 = extract<15:8>(v17183)
  t812 = extract<63:56>(v17128)
  t813 = extract<55:48>(v17128)
  t814 = extract<47:40>(v17128)
  t815 = extract<39:32>(v17128)
  t816 = extract<31:24>(v17128)
  t817 = extract<23:16>(v17128)
  t818 = extract<15:8>(v17128)
  t819 = extract<63:56>(v17198)
  t820 = extract<55:48>(v17198)
  t821 = extract<47:40>(v17198)
  t822 = extract<39:32>(v17198)
  t823 = extract<31:24>(v17198)
  t824 = extract<23:16>(v17198)
  t825 = extract<15:8>(v17198)
  t826 = extract<63:56>(v17204)
  t827 = extract<55:48>(v17204)
  t828 = extract<47:40>(v17204)
  t829 = extract<39:32>(v17204)
  t830 = extract<31:24>(v17204)
  t831 = extract<23:16>(v17204)
  t832 = extract<15:8>(v17204)
  t833 = extract<63:56>(v17186)
  t834 = extract<55:48>(v17186)
  t835 = extract<47:40>(v17186)
  t836 = extract<39:32>(v17186)
  t837 = extract<31:24>(v17186)
  t838 = extract<23:16>(v17186)
  t839 = extract<15:8>(v17186)
  t840 = extract<63:56>(v17552)
  t841 = extract<55:48>(v17552)
  t842 = extract<47:40>(v17552)
  t843 = extract<39:32>(v17552)
  t844 = extract<31:24>(v17552)
  t845 = extract<23:16>(v17552)
  t846 = extract<15:8>(v17552)
  t847 = extract<63:56>(v17189)
  t848 = extract<55:48>(v17189)
  t849 = extract<47:40>(v17189)
  t850 = extract<39:32>(v17189)
  t851 = extract<31:24>(v17189)
  t852 = extract<23:16>(v17189)
  t853 = extract<15:8>(v17189)
  t854 = extract<63:56>(v18130)
  t855 = extract<55:48>(v18130)
  t856 = extract<47:40>(v18130)
  t857 = extract<39:32>(v18130)
  t858 = extract<31:24>(v18130)
  t859 = extract<23:16>(v18130)
  t860 = extract<15:8>(v18130)
  t861 = extract<63:56>(v18188)
  t862 = extract<55:48>(v18188)
  t863 = extract<47:40>(v18188)
  t864 = extract<39:32>(v18188)
  t865 = extract<31:24>(v18188)
  t866 = extract<23:16>(v18188)
  t867 = extract<15:8>(v18188)
  t868 = extract<63:56>(v18201)
  t869 = extract<55:48>(v18201)
  t870 = extract<47:40>(v18201)
  t871 = extract<39:32>(v18201)
  t872 = extract<31:24>(v18201)
  t873 = extract<23:16>(v18201)
  t874 = extract<15:8>(v18201)
  t875 = extract<63:56>(v21397)
  t876 = extract<55:48>(v21397)
  t877 = extract<47:40>(v21397)
  t878 = extract<39:32>(v21397)
  t879 = extract<31:24>(v21397)
  t880 = extract<23:16>(v21397)
  t881 = extract<15:8>(v21397)
  t882 = extract<63:56>(v21964)
  t883 = extract<55:48>(v21964)
  t884 = extract<47:40>(v21964)
  t885 = extract<39:32>(v21964)
  t886 = extract<31:24>(v21964)
  t887 = extract<23:16>(v21964)
  t888 = extract<15:8>(v21964)
  t889 = extract<63:56>(v22083)
  t890 = extract<55:48>(v22083)
  t891 = extract<47:40>(v22083)
  t892 = extract<39:32>(v22083)
  t893 = extract<31:24>(v22083)
  t894 = extract<23:16>(v22083)
  t895 = extract<15:8>(v22083)
  t896 = extract<63:56>(v22156)
  t897 = extract<55:48>(v22156)
  t898 = extract<47:40>(v22156)
  t899 = extract<39:32>(v22156)
  t900 = extract<31:24>(v22156)
  t901 = extract<23:16>(v22156)
  t902 = extract<15:8>(v22156)
  t903 = extract<63:56>(v22515)
  t904 = extract<55:48>(v22515)
  t905 = extract<47:40>(v22515)
  t906 = extract<39:32>(v22515)
  t907 = extract<31:24>(v22515)
  t908 = extract<23:16>(v22515)
  t909 = extract<15:8>(v22515)
  t910 = extract<63:56>(v22542)
  t911 = extract<55:48>(v22542)
  t912 = extract<47:40>(v22542)
  t913 = extract<39:32>(v22542)
  t914 = extract<31:24>(v22542)
  t915 = extract<23:16>(v22542)
  t916 = extract<15:8>(v22542)
  t917 = extract<63:56>(v22557)
  t918 = extract<55:48>(v22557)
  t919 = extract<47:40>(v22557)
  t920 = extract<39:32>(v22557)
  t921 = extract<31:24>(v22557)
  t922 = extract<23:16>(v22557)
  t923 = extract<15:8>(v22557)
  t924 = extract<63:56>(v22578)
  t925 = extract<55:48>(v22578)
  t926 = extract<47:40>(v22578)
  t927 = extract<39:32>(v22578)
  t928 = extract<31:24>(v22578)
  t929 = extract<23:16>(v22578)
  t930 = extract<15:8>(v22578)
  t931 = extract<63:56>(v22882)
  t932 = extract<55:48>(v22882)
  t933 = extract<47:40>(v22882)
  t934 = extract<39:32>(v22882)
  t935 = extract<31:24>(v22882)
  t936 = extract<23:16>(v22882)
  t937 = extract<15:8>(v22882)
  t938 = extract<63:56>(v22908)
  t939 = extract<55:48>(v22908)
  t940 = extract<47:40>(v22908)
  t941 = extract<39:32>(v22908)
  t942 = extract<31:24>(v22908)
  t943 = extract<23:16>(v22908)
  t944 = extract<15:8>(v22908)
  t945 = extract<63:56>(v22960)
  t946 = extract<55:48>(v22960)
  t947 = extract<47:40>(v22960)
  t948 = extract<39:32>(v22960)
  t949 = extract<31:24>(v22960)
  t950 = extract<23:16>(v22960)
  t951 = extract<15:8>(v22960)
  t952 = extract<63:56>(v22986)
  t953 = extract<55:48>(v22986)
  t954 = extract<47:40>(v22986)
  t955 = extract<39:32>(v22986)
  t956 = extract<31:24>(v22986)
  t957 = extract<23:16>(v22986)
  t958 = extract<15:8>(v22986)
  t959 = extract<63:56>(v22999)
  t960 = extract<55:48>(v22999)
  t961 = extract<47:40>(v22999)
  t962 = extract<39:32>(v22999)
  t963 = extract<31:24>(v22999)
  t964 = extract<23:16>(v22999)
  t965 = extract<15:8>(v22999)
  t966 = extract<63:56>(v23012)
  t967 = extract<55:48>(v23012)
  t968 = extract<47:40>(v23012)
  t969 = extract<39:32>(v23012)
  t970 = extract<31:24>(v23012)
  t971 = extract<23:16>(v23012)
  t972 = extract<15:8>(v23012)
  t973 = extract<63:56>(v23025)
  t974 = extract<55:48>(v23025)
  t975 = extract<47:40>(v23025)
  t976 = extract<39:32>(v23025)
  t977 = extract<31:24>(v23025)
  t978 = extract<23:16>(v23025)
  t979 = extract<15:8>(v23025)
  t980 = extract<63:56>(v23064)
  t981 = extract<55:48>(v23064)
  t982 = extract<47:40>(v23064)
  t983 = extract<39:32>(v23064)
  t984 = extract<31:24>(v23064)
  t985 = extract<23:16>(v23064)
  t986 = extract<15:8>(v23064)
  t987 = extract<63:56>(v24240)
  t988 = extract<55:48>(v24240)
  t989 = extract<47:40>(v24240)
  t990 = extract<39:32>(v24240)
  t991 = extract<31:24>(v24240)
  t992 = extract<23:16>(v24240)
  t993 = extract<15:8>(v24240)
  t994 = extract<63:56>(v24312)
  t995 = extract<55:48>(v24312)
  t996 = extract<47:40>(v24312)
  t997 = extract<39:32>(v24312)
  t998 = extract<31:24>(v24312)
  t999 = extract<23:16>(v24312)
  t1000 = extract<15:8>(v24312)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1401a9944: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14198dcc9: mov rbp, rsp
    rbp = v2770;

    // 0x14198dcd3: mov r9, r12
    r9 = v2673;

    // 0x14198dcd6: mov r8, qword ptr [r12 + 0x100]
    r8 = v2055;

    // 0x14198dce5: mov r11, qword ptr [r12 + 0x158]
    r11 = v2059;

    // 0x14198dced: mov r12, qword ptr [r12 + 0x198]
    r12 = v2731;

    // 0x14198dd26: sub rcx, r11
    rcx = t1;

    // 0x14198dd29: mov rdx, r13
    rdx = v2858;

    // 0x14198dd7d: mov rax, r8
    rax = v2794;

    // 0x14198dd80: imul rax, rsi
    rax = t2;

    // 0x14198dd8b: mov rsi, qword ptr [r9 + 0x30]
    rsi = v2050;

    // 0x14198dd8f: add rsi, rax
    rsi = t3;

    // 0x14198dd99: add rax, qword ptr [r9 + 0x120]
    rax = t4;

    // 0x14198dda7: mov rax, qword ptr [r9]
    rax = v2710;

    // 0x14198ddb1: mov rax, qword ptr [r9 + 8]
    rax = v2048;

    // 0x14198ddc1: mov rax, qword ptr [r9 + 0x50]
    rax = v2054;

    // 0x14198ddc9: mov r15, qword ptr [r9 + 0x88]
    r15 = v2058;

    // 0x14198ddd0: mov rax, qword ptr [r9 + 0xa8]
    rax = v2315;

    // 0x14198dddb: mov r14, qword ptr [r9 + 0xc0]
    r14 = v2390;

    // 0x14198dde2: mov rsi, qword ptr [r9 + 0xe8]
    rsi = v2051;

    // 0x14198ddf0: mov rax, qword ptr [r9 + 0xf0]
    rax = v2406;

    // 0x14198de1a: mov rsi, qword ptr [r9 + 0x170]
    rsi = v2049;

    // 0x14198de55: lea rdx, [rsi + rcx]
    rdx = t5;

    // 0x14198de5d: lea r8, [rdi + r11]
    r8 = t6;

    // 0x14198de8e: lea rdx, [r8 + rcx]
    rdx = t7;

    // 0x14198de96: lea r10, [r9 + r11]
    r10 = t8;

    // 0x14198de9a: mov rax, r11
    rax = v2807;

    // 0x14198dece: add rcx, r10
    rcx = t9;

    // 0x14198dee4: lea rbx, [r11 + rax]
    rbx = t10;

    // 0x14198def2: mov rdx, rbx
    rdx = v3353;

    // 0x14198def5: sub rdx, r15
    rdx = t11;

    // 0x14198def8: mov rcx, r13
    rcx = v2858;

    // 0x14198df05: add rsi, rdx
    rsi = t12;

    // 0x14198df0c: add rdi, r15
    rdi = t13;

    // 0x14198df14: add r8, rdx
    r8 = t14;

    // 0x14198df1b: add r9, r15
    r9 = t15;

    // 0x14198df24: add r10, rdx
    r10 = t16;

    // 0x14198df2b: add r11, r15
    r11 = t17;

    // 0x14198df41: mov rsi, rdx
    rsi = v3357;

    // 0x14198df44: sub rsi, rcx
    rsi = t18;

    // 0x14198df51: add rdi, rsi
    rdi = t19;

    // 0x14198df58: add rcx, r15
    rcx = t20;

    // 0x14198df5b: add rcx, rdi
    rcx = v3540;

    // 0x14198df7a: mov rsi, rdx
    rsi = v3357;

    // 0x14198df7d: sub rsi, rcx
    rsi = t21;

    // 0x14198df8a: add rdi, rsi
    rdi = t22;

    // 0x14198df91: add rcx, r15
    rcx = t23;

    // 0x14198df94: add rcx, rdi
    rcx = v3610;

    // 0x14198dfa4: mov rsi, rdx
    rsi = v3357;

    // 0x14198dfa7: sub rsi, r10
    rsi = t24;

    // 0x14198dfb4: add rdi, rsi
    rdi = t25;

    // 0x14198dfbb: add r10, r15
    r10 = t26;

    // 0x14198dfbe: add r10, rdi
    r10 = v3659;

    // 0x14198dfce: sub rdx, rax
    rdx = t27;

    // 0x14198dfdb: add rsi, rdx
    rsi = t28;

    // 0x14198dfe2: add rax, r15
    rax = t29;

    // 0x14198dfe5: add rax, rsi
    rax = v3706;

    // 0x14198dff9: mov r9, rbx
    r9 = v3353;

    // 0x14198dffc: mov rdx, rbx
    rdx = v3353;

    // 0x14198e04d: mov rdx, qword ptr [rbp - 0x58]
    rdx = v2828;

    // 0x14198e051: or rdx, rdi
    rdx = v3840;

    // 0x14198e054: mov rbx, rdi
    rbx = v3838;

    // 0x14198e057: imul rdx, rsi
    rdx = v3775;

    // 0x14198e072: mov rsi, r14
    rsi = v3075;

    // 0x14198e075: mov r14, r9
    r14 = v3742;

    // 0x14198e099: mov rdi, r15
    rdi = v3060;

    // 0x14198e09c: and rdi, rsi
    rdi = t30;

    // 0x14198e09f: mov r9, qword ptr [rbp - 0xc0]
    r9 = v3090;

    // 0x14198e0a6: lea rax, [r9 + r15]
    rax = v3060;

    // 0x14198e0aa: and rax, rsi
    rax = t31;

    // 0x14198e0b8: shr r15, 0x25
    r15 = t32;

    // 0x14198e0bc: mov r8, r9
    r8 = v3943;

    // 0x14198e0bf: mov r11, r9
    r11 = v3943;

    // 0x14198e0c9: adc r8d, r15d
    r8 = t33;

    // 0x14198e0db: shl r8, 0x25
    r8 = t34;

    // 0x14198e0df: sub rax, r14
    rax = t35;

    // 0x14198e0e2: mov r15, r14
    r15 = v3893;

    // 0x14198e0e5: add rax, r8
    rax = t36;

    // 0x14198e0e8: sub rax, rdx
    rax = v4042;

    // 0x14198e0ef: add rax, rdx
    rax = v3965;

    // 0x14198e0f2: mov r8, rax
    r8 = v4062;

    // 0x14198e108: mov rax, qword ptr [rbp - 0x10]
    rax = v3062;

    // 0x14198e130: add r15, rdx
    r15 = v4040;

    // 0x14198e133: sub rax, rdx
    rax = v4093;

    // 0x14198e16e: add r15, rdx
    r15 = v4132;

    // 0x14198e178: sub rcx, rdx
    rcx = v4184;

    // 0x14198e188: mov r9, rax
    r9 = v4236;

    // 0x14198e1c0: mov r14, rcx
    r14 = v4296;

    // 0x14198e1c3: mov rcx, r11
    rcx = v3978;

    // 0x14198e1d4: mov rax, rcx
    rax = v4308;

    // 0x14198e1da: mov rsi, rax
    rsi = v4319;

    // 0x14198e1e5: lea rax, [r8 + rbp]
    rax = v2782;

    // 0x14198e238: mov rdi, rax
    rdi = v4426;

    // 0x14198e23b: add rdi, rsi
    rdi = v4324;

    // 0x14198e27a: mov rcx, rdi
    rcx = v4433;

    // 0x14198e281: mov rax, rdi
    rax = v4433;

    // 0x14198e284: mov r12, rdi
    r12 = v4433;

    // 0x14198e2c2: mov rbx, r12
    rbx = v4537;

    // 0x14198e35d: mov r8, qword ptr [rbp - 0x10]
    r8 = v4537;

    // 0x14198e365: mov rdi, qword ptr [rbp - 0x30]
    rdi = v4441;

    // 0x14198e3ad: btr r15, 0x3f
    r15 = v4890;

    // 0x14198e3b2: or r15, rax
    r15 = v5030;

    // 0x14198e3bc: mov rcx, qword ptr [rbp - 0x48]
    rcx = v4259;

    // 0x14198e3c7: add rcx, qword ptr [rbp - 0x38]
    rcx = v5052;

    // 0x14198e3cb: mov rax, r15
    rax = v5032;

    // 0x14198e3eb: mov r8, rax
    r8 = v5090;

    // 0x14198e400: mov r10, qword ptr [rbp - 0x28]
    r10 = v3034;

    // 0x14198e404: mov rdi, r10
    rdi = v5106;

    // 0x14198e40e: mov rcx, rdi
    rcx = v5117;

    // 0x14198e415: mov rsi, rdi
    rsi = v5117;

    // 0x14198e41f: add r8, rdx
    r8 = v5098;

    // 0x14198e43a: mov rdi, r10
    rdi = v5106;

    // 0x14198e444: mov rcx, rdi
    rcx = v5187;

    // 0x14198e44b: mov rdx, rdi
    rdx = v5187;

    // 0x14198e476: mov r8, r10
    r8 = v5106;

    // 0x14198e480: mov rcx, r8
    rcx = v5255;

    // 0x14198e487: mov rsi, r8
    rsi = v5255;

    // 0x14198e4a5: mov r8, r10
    r8 = v5106;

    // 0x14198e4af: mov rcx, r8
    rcx = v5313;

    // 0x14198e4b6: mov r9, r8
    r9 = v5313;

    // 0x14198e4f7: mov r9, r10
    r9 = v5106;

    // 0x14198e501: mov rcx, r9
    rcx = v5405;

    // 0x14198e508: mov r8, r9
    r8 = v5405;

    // 0x14198e51c: mov r10, qword ptr [rbp - 0x18]
    r10 = v3714;

    // 0x14198e54d: mov r11, rcx
    r11 = v5484;

    // 0x14198e55a: mov r8, qword ptr [rbp - 0x20]
    r8 = v2807;

    // 0x14198e55e: mov rsi, r8
    rsi = v5492;

    // 0x14198e561: xor rsi, rdx
    rsi = t37;

    // 0x14198e564: imul rsi, rdx
    rsi = t38;

    // 0x14198e568: mov rcx, rsi
    rcx = v5503;

    // 0x14198e56b: shr rcx, 0x3c
    rcx = t39;

    // 0x14198e56f: mov rax, rsi
    rax = v5503;

    // 0x14198e572: shr rax, 0x20
    rax = t40;

    // 0x14198e576: shr rax, cl
    rax = t41;

    // 0x14198e579: xor rax, rsi
    rax = t42;

    // 0x14198e586: mov rdi, r8
    rdi = v5492;

    // 0x14198e589: xor rdi, rsi
    rdi = t43;

    // 0x14198e58c: imul rdi, rsi
    rdi = t44;

    // 0x14198e590: mov rcx, rdi
    rcx = v5550;

    // 0x14198e593: shr rcx, 0x3c
    rcx = t45;

    // 0x14198e597: mov r9, rdi
    r9 = v5550;

    // 0x14198e59a: shr r9, 0x20
    r9 = t46;

    // 0x14198e59e: shr r9, cl
    r9 = t47;

    // 0x14198e5a1: imul rax, rdx
    rax = t48;

    // 0x14198e5a5: xor r9, rdi
    r9 = t49;

    // 0x14198e5a8: imul r9, rsi
    r9 = t50;

    // 0x14198e5ac: mov r10, qword ptr [rbp - 0xb0]
    r10 = v2858;

    // 0x14198e5b6: mov r12, qword ptr [rbp - 0x88]
    r12 = v2809;

    // 0x14198e5c0: mov rsi, r11
    rsi = v5488;

    // 0x14198e5c3: mov rdx, r11
    rdx = v5488;

    // 0x14198e5c9: mov r11, rdx
    r11 = v5611;

    // 0x14198e5dd: sub rbx, rsi
    rbx = v5632;

    // 0x14198e5e0: mov r13, rsi
    r13 = v5607;

    // 0x14198e5ee: xor r9, rax
    r9 = t51;

    // 0x14198e602: setne sil
    rsi = t52;

    // 0x14198e60a: sete dl
    rdx = t53;

    // 0x14198e60d: mov r9, rdx
    r9 = v5705;

    // 0x14198e621: mov rsi, r8
    rsi = v5492;

    // 0x14198e624: xor rsi, rdx
    rsi = t54;

    // 0x14198e627: imul rsi, rdx
    rsi = t55;

    // 0x14198e62b: mov rcx, rsi
    rcx = v5731;

    // 0x14198e62e: shr rcx, 0x3c
    rcx = t56;

    // 0x14198e632: mov rdi, rsi
    rdi = v5731;

    // 0x14198e635: shr rdi, 0x20
    rdi = t57;

    // 0x14198e639: shr rdi, cl
    rdi = t58;

    // 0x14198e63c: xor rdi, rsi
    rdi = t59;

    // 0x14198e63f: imul rdi, rdx
    rdi = t60;

    // 0x14198e643: xor rdi, rax
    rdi = t61;

    // 0x14198e655: setne dl
    rdx = t62;

    // 0x14198e65f: sete r14b
    r14 = t63;

    // 0x14198e671: mov rsi, r8
    rsi = v5492;

    // 0x14198e674: mov r15, r8
    r15 = v5492;

    // 0x14198e677: xor rsi, rdx
    rsi = t64;

    // 0x14198e67a: imul rsi, rdx
    rsi = t65;

    // 0x14198e67e: mov rcx, rsi
    rcx = v5827;

    // 0x14198e681: shr rcx, 0x3c
    rcx = t66;

    // 0x14198e685: mov rdi, rsi
    rdi = v5827;

    // 0x14198e688: shr rdi, 0x20
    rdi = t67;

    // 0x14198e68c: shr rdi, cl
    rdi = t68;

    // 0x14198e68f: xor rdi, rsi
    rdi = t69;

    // 0x14198e692: imul rdi, rdx
    rdi = t70;

    // 0x14198e696: mov edx, r9d
    rdx = t71;

    // 0x14198e699: and dl, r14b
    rdx = t72;

    // 0x14198e69c: and dl, r10b
    rdx = t73;

    // 0x14198e69f: xor rdi, rax
    rdi = t74;

    // 0x14198e6b4: setne r8b
    r8 = t75;

    // 0x14198e6bf: sete sil
    rsi = t76;

    // 0x14198e6c3: mov r8d, esi
    r8 = t77;

    // 0x14198e6d6: mov rdi, r15
    rdi = v5818;

    // 0x14198e6d9: xor rdi, rsi
    rdi = t78;

    // 0x14198e6dc: imul rdi, rsi
    rdi = t79;

    // 0x14198e6e0: mov rcx, rdi
    rcx = v5951;

    // 0x14198e6e3: shr rcx, 0x3c
    rcx = t80;

    // 0x14198e6e7: mov r9, rdi
    r9 = v5951;

    // 0x14198e6ea: shr r9, 0x20
    r9 = t81;

    // 0x14198e6ee: shr r9, cl
    r9 = t82;

    // 0x14198e6f1: xor r9, rdi
    r9 = t83;

    // 0x14198e6f4: imul r9, rsi
    r9 = t84;

    // 0x14198e6f8: xor r9, rax
    r9 = t85;

    // 0x14198e702: mov rax, r11
    rax = v5619;

    // 0x14198e705: sub rax, rbx
    rax = v6009;

    // 0x14198e712: add rcx, r9
    rcx = t86;

    // 0x14198e715: add rcx, rax
    rcx = v6021;

    // 0x14198e718: mov r14, rcx
    r14 = v6029;

    // 0x14198e725: mov r11, qword ptr [rbp - 0xb8]
    r11 = v3129;

    // 0x14198e72c: mov rdi, r11
    rdi = v6041;

    // 0x14198e72f: xor rdi, rsi
    rdi = t87;

    // 0x14198e732: imul rdi, rsi
    rdi = t88;

    // 0x14198e736: mov rcx, rdi
    rcx = v6052;

    // 0x14198e739: shr rcx, 0x3c
    rcx = t89;

    // 0x14198e73d: mov rax, rdi
    rax = v6052;

    // 0x14198e740: shr rax, 0x20
    rax = t90;

    // 0x14198e744: shr rax, cl
    rax = t91;

    // 0x14198e747: xor rax, rdi
    rax = t92;

    // 0x14198e754: mov r10, r11
    r10 = v6041;

    // 0x14198e757: xor r10, r9
    r10 = t93;

    // 0x14198e75a: imul r10, r9
    r10 = t94;

    // 0x14198e75e: mov rcx, r10
    rcx = v6099;

    // 0x14198e761: shr rcx, 0x3c
    rcx = t95;

    // 0x14198e765: mov rdi, r10
    rdi = v6099;

    // 0x14198e768: shr rdi, 0x20
    rdi = t96;

    // 0x14198e76c: shr rdi, cl
    rdi = t97;

    // 0x14198e76f: imul rax, rsi
    rax = t98;

    // 0x14198e773: xor rdi, r10
    rdi = t99;

    // 0x14198e776: imul rdi, r9
    rdi = t100;

    // 0x14198e77a: xor rdi, rax
    rdi = t101;

    // 0x14198e787: mov r9, r11
    r9 = v6041;

    // 0x14198e78a: xor r9, rsi
    r9 = t102;

    // 0x14198e78d: imul r9, rsi
    r9 = t103;

    // 0x14198e791: mov rcx, r9
    rcx = v6161;

    // 0x14198e794: shr rcx, 0x3c
    rcx = t104;

    // 0x14198e798: mov r10, r9
    r10 = v6161;

    // 0x14198e79b: shr r10, 0x20
    r10 = t105;

    // 0x14198e79f: shr r10, cl
    r10 = t106;

    // 0x14198e7ac: xor rcx, rdi
    rcx = t107;

    // 0x14198e7af: xor r10, r9
    r10 = t108;

    // 0x14198e7b2: imul r10, rsi
    r10 = t109;

    // 0x14198e7b6: xor r10, rax
    r10 = t110;

    // 0x14198e7c3: xor rsi, r10
    rsi = t111;

    // 0x14198e7c6: mov r9, rsi
    r9 = v6219;

    // 0x14198e7d3: mov rsi, r14
    rsi = v6037;

    // 0x14198e7e4: mov r14, qword ptr [rbp - 0xa8]
    r14 = v3849;

    // 0x14198e7f2: mov r8, r13
    r8 = v5642;

    // 0x14198e80e: sub r13, rdi
    r13 = v6304;

    // 0x14198e81c: or r9, rcx
    r9 = t112;

    // 0x14198e826: sete dl
    rdx = t113;

    // 0x14198e833: mov r10, r11
    r10 = v6041;

    // 0x14198e836: mov rsi, r11
    rsi = v6041;

    // 0x14198e839: xor r10, r9
    r10 = t114;

    // 0x14198e83c: imul r10, r9
    r10 = t115;

    // 0x14198e840: mov rcx, r10
    rcx = v6364;

    // 0x14198e843: shr rcx, 0x3c
    rcx = t116;

    // 0x14198e847: mov r11, r10
    r11 = v6364;

    // 0x14198e84a: shr r11, 0x20
    r11 = t117;

    // 0x14198e84e: shr r11, cl
    r11 = t118;

    // 0x14198e851: xor r11, r10
    r11 = t119;

    // 0x14198e854: imul r11, r9
    r11 = t120;

    // 0x14198e85b: xor r11, rax
    r11 = t121;

    // 0x14198e86a: xor r9, r11
    r9 = t122;

    // 0x14198e874: sete cl
    rcx = t123;

    // 0x14198e877: mov r11, rcx
    r11 = v6445;

    // 0x14198e884: mov r10, rsi
    r10 = v6355;

    // 0x14198e887: xor r10, r9
    r10 = t124;

    // 0x14198e88a: imul r10, r9
    r10 = t125;

    // 0x14198e88e: mov rcx, r10
    rcx = v6460;

    // 0x14198e891: shr rcx, 0x3c
    rcx = t126;

    // 0x14198e895: mov rsi, r10
    rsi = v6460;

    // 0x14198e898: shr rsi, 0x20
    rsi = t127;

    // 0x14198e89c: shr rsi, cl
    rsi = t128;

    // 0x14198e8a9: xor rsi, r10
    rsi = t129;

    // 0x14198e8ac: imul rsi, r9
    rsi = t130;

    // 0x14198e8b0: xor rsi, rax
    rsi = t131;

    // 0x14198e8b3: sub rsi, r8
    rsi = v6520;

    // 0x14198e8bd: mov rax, rsi
    rax = v6527;

    // 0x14198e8c0: sub rax, r15
    rax = v6546;

    // 0x14198e8c3: sub rax, r13
    rax = v6548;

    // 0x14198e8d0: add r14, rax
    r14 = t132;

    // 0x14198e8d7: add rdi, r13
    rdi = v6327;

    // 0x14198e8da: add rdi, r14
    rdi = v6574;

    // 0x14198e8e7: sub rdx, rdi
    rdx = v6594;

    // 0x14198e8f4: mov r9, qword ptr [rbp - 0x20]
    r9 = v2807;

    // 0x14198e8f8: mov r10, r9
    r10 = v6606;

    // 0x14198e8fb: xor r10, rdi
    r10 = t133;

    // 0x14198e8fe: imul r10, rdi
    r10 = t134;

    // 0x14198e902: mov rcx, r10
    rcx = v6617;

    // 0x14198e905: shr rcx, 0x3c
    rcx = t135;

    // 0x14198e909: mov rax, r10
    rax = v6617;

    // 0x14198e90c: shr rax, 0x20
    rax = t136;

    // 0x14198e910: shr rax, cl
    rax = t137;

    // 0x14198e91d: mov r15, r9
    r15 = v6606;

    // 0x14198e920: mov r8, r9
    r8 = v6606;

    // 0x14198e923: xor r15, r11
    r15 = t138;

    // 0x14198e926: imul r15, r11
    r15 = t139;

    // 0x14198e92a: mov rcx, r15
    rcx = v6659;

    // 0x14198e92d: shr rcx, 0x3c
    rcx = t140;

    // 0x14198e931: mov r9, r15
    r9 = v6659;

    // 0x14198e934: shr r9, 0x20
    r9 = t141;

    // 0x14198e938: shr r9, cl
    r9 = t142;

    // 0x14198e93b: xor rax, r10
    rax = t143;

    // 0x14198e93e: imul rax, rdi
    rax = t144;

    // 0x14198e942: xor r9, r15
    r9 = t145;

    // 0x14198e945: imul r9, r11
    r9 = t146;

    // 0x14198e949: xor rax, r9
    rax = t147;

    // 0x14198e956: xor rdi, rax
    rdi = t148;

    // 0x14198e963: mov r10, r8
    r10 = v6650;

    // 0x14198e966: xor r10, rax
    r10 = t149;

    // 0x14198e969: imul r10, rax
    r10 = t150;

    // 0x14198e96d: mov rcx, r10
    rcx = v6737;

    // 0x14198e970: shr rcx, 0x3c
    rcx = t151;

    // 0x14198e974: mov r11, r10
    r11 = v6737;

    // 0x14198e977: shr r11, 0x20
    r11 = t152;

    // 0x14198e97b: shr r11, cl
    r11 = t153;

    // 0x14198e97e: xor r11, r10
    r11 = t154;

    // 0x14198e981: imul r11, rax
    r11 = t155;

    // 0x14198e985: xor r11, r9
    r11 = t156;

    // 0x14198e992: xor rax, r11
    rax = t157;

    // 0x14198e995: mov rsi, r12
    rsi = v5598;

    // 0x14198e9a2: mov rsi, qword ptr [rbp - 0x90]
    rsi = v4089;

    // 0x14198e9b7: or rax, rdi
    rax = t158;

    // 0x14198e9ba: sete al
    rax = t159;

    // 0x14198e9c7: mov r10, r8
    r10 = v6650;

    // 0x14198e9ca: xor r10, rdi
    r10 = t160;

    // 0x14198e9cd: imul r10, rdi
    r10 = t161;

    // 0x14198e9d1: mov rcx, r10
    rcx = v6856;

    // 0x14198e9d4: shr rcx, 0x3c
    rcx = t162;

    // 0x14198e9d8: mov r11, r10
    r11 = v6856;

    // 0x14198e9db: shr r11, 0x20
    r11 = t163;

    // 0x14198e9df: shr r11, cl
    r11 = t164;

    // 0x14198e9e2: xor r11, r10
    r11 = t165;

    // 0x14198e9e5: imul r11, rdi
    r11 = t166;

    // 0x14198e9e9: and al, sil
    rax = t167;

    // 0x14198e9ec: xor r11, r9
    r11 = t168;

    // 0x14198ea06: mov rdi, qword ptr [rbp - 0x40]
    rdi = v3863;

    // 0x14198ea13: sete cl
    rcx = t169;

    // 0x14198ea1b: mov rsi, rcx
    rsi = v6932;

    // 0x14198ea28: mov rdi, r8
    rdi = v6650;

    // 0x14198ea2b: xor rdi, rax
    rdi = t170;

    // 0x14198ea2e: imul rdi, rax
    rdi = t171;

    // 0x14198ea32: mov rcx, rdi
    rcx = v6952;

    // 0x14198ea35: shr rcx, 0x3c
    rcx = t172;

    // 0x14198ea39: mov r12, rdi
    r12 = v6952;

    // 0x14198ea3c: shr r12, 0x20
    r12 = t173;

    // 0x14198ea40: shr r12, cl
    r12 = t174;

    // 0x14198ea43: xor r12, rdi
    r12 = t175;

    // 0x14198ea46: imul r12, rax
    r12 = t176;

    // 0x14198ea4a: xor r12, r9
    r12 = t177;

    // 0x14198ea4d: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v5642;

    // 0x14198ea54: sub r12, rdi
    r12 = v6992;

    // 0x14198ea57: mov rax, r12
    rax = v7001;

    // 0x14198ea5a: sub rax, qword ptr [rbp - 0x60]
    rax = v7009;

    // 0x14198ea5e: sub rax, r13
    rax = v7011;

    // 0x14198ea61: sub rax, rdx
    rax = v7019;

    // 0x14198ea64: sub rax, r14
    rax = v7027;

    // 0x14198ea71: add rcx, rax
    rcx = t178;

    // 0x14198ea74: mov rax, qword ptr [rbp - 0xe0]
    rax = v3008;

    // 0x14198ea7b: add rax, rdi
    rax = v7053;

    // 0x14198ea82: add rbx, rax
    rbx = v7055;

    // 0x14198ea85: add rbx, qword ptr [rbp - 0xf0]
    rbx = v7074;

    // 0x14198ea8c: add rbx, r13
    rbx = v7082;

    // 0x14198ea8f: add rbx, r14
    rbx = v7090;

    // 0x14198ea92: add rbx, rdx
    rbx = v7098;

    // 0x14198eaa2: mov r8, rsi
    r8 = v6939;

    // 0x14198eab0: add rax, rcx
    rax = v7116;

    // 0x14198eac1: mov rcx, qword ptr [rbp - 0x78]
    rcx = v3021;

    // 0x14198eac5: imul rsi, rcx
    rsi = t179;

    // 0x14198ead3: mov rax, rcx
    rax = v7162;

    // 0x14198ead6: imul rax, rdx
    rax = t180;

    // 0x14198eadd: imul rdx, rcx
    rdx = t181;

    // 0x14198eae1: mov rcx, qword ptr [rbp - 0x88]
    rcx = v2809;

    // 0x14198eaee: mov rdi, r11
    rdi = v6924;

    // 0x14198eaf4: add rdi, rax
    rdi = v7172;

    // 0x14198eafc: add rsi, rdi
    rsi = v7164;

    // 0x14198eaff: sub rdx, rdi
    rdx = v7183;

    // 0x14198eb02: sub rax, rdi
    rax = v7172;

    // 0x14198eb05: mov rcx, qword ptr [rbp - 0x80]
    rcx = v3047;

    // 0x14198eb09: add rcx, rax
    rcx = t182;

    // 0x14198eb0c: mov rdi, qword ptr [rbp - 0x10]
    rdi = v4537;

    // 0x14198eb10: add rdi, rax
    rdi = v7241;

    // 0x14198eb18: add rsi, rdx
    rsi = v7225;

    // 0x14198eb1b: mov rax, rcx
    rax = v7251;

    // 0x14198eb1e: sub rax, rdx
    rax = v7281;

    // 0x14198eb21: mov rcx, rdi
    rcx = v7261;

    // 0x14198eb24: sub rcx, rdx
    rcx = v7291;

    // 0x14198eb27: mov rdi, qword ptr [rbp - 0x30]
    rdi = v6491;

    // 0x14198eb2b: mov r15, rdi
    r15 = v7301;

    // 0x14198eb2e: mov rdx, qword ptr [rbp - 0x38]
    rdx = v6314;

    // 0x14198eb32: or r15, rdx
    r15 = v7305;

    // 0x14198eb39: add rsi, rax
    rsi = v7273;

    // 0x14198eb3c: sub rcx, rax
    rcx = v7293;

    // 0x14198eb3f: mov rax, r8
    rax = v7124;

    // 0x14198eb42: or rax, qword ptr [rbp - 0x50]
    rax = v6819;

    // 0x14198eb4a: mov r14, rax
    r14 = v7336;

    // 0x14198eb51: add rcx, rsi
    rcx = v7318;

    // 0x14198eb58: mov rsi, qword ptr [rbp - 0x100]
    rsi = v5915;

    // 0x14198eb5f: mov r13d, esi
    r13 = t183;

    // 0x14198eb62: mov rax, qword ptr [rbp - 0x108]
    rax = v5795;

    // 0x14198eb69: or r13b, al
    r13 = t184;

    // 0x14198eb6c: mov r8, qword ptr [rbp - 0x58]
    r8 = v2828;

    // 0x14198eb70: or rsi, r8
    rsi = t185;

    // 0x14198eb73: or rsi, rax
    rsi = t186;

    // 0x14198eb76: or r14, rdx
    r14 = v7305;

    // 0x14198eb79: mov r10, qword ptr [rbp - 0x68]
    r10 = v5692;

    // 0x14198eb7d: or rsi, r10
    rsi = t187;

    // 0x14198eb80: or rsi, rdi
    rsi = v7418;

    // 0x14198eb83: mov rcx, rdi
    rcx = v7301;

    // 0x14198eb86: or rsi, r14
    rsi = v7425;

    // 0x14198eb93: imul rax, rsi
    rax = t188;

    // 0x14198eba1: add rdx, rax
    rdx = t189;

    // 0x14198eba4: imul rdx, qword ptr [rbp - 0x70]
    rdx = t190;

    // 0x14198ebad: mov rdx, r11
    rdx = v6924;

    // 0x14198ebb0: mov rdi, qword ptr [rbp - 0x20]
    rdi = v2807;

    // 0x14198ebb4: or rdx, rdi
    rdx = v7474;

    // 0x14198ebb7: lea rsi, [r11 + rdi]
    rsi = v7474;

    // 0x14198ebbb: mov r9, rsi
    r9 = v7483;

    // 0x14198ebc1: mov edx, r10d
    rdx = t191;

    // 0x14198ebc4: mov rax, r8
    rax = v7393;

    // 0x14198ebc7: or dl, al
    rdx = t192;

    // 0x14198ebcb: or dl, r13b
    rdx = t193;

    // 0x14198ebd1: and dl, bl
    rdx = t194;

    // 0x14198ebe1: imul r8, qword ptr [rbp - 0xd8]
    r8 = t195;

    // 0x14198ebed: mov rax, r14
    rax = v7409;

    // 0x14198ebf0: or rax, rcx
    rax = v7432;

    // 0x14198ebf7: movzx r14d, dl
    r14 = t196;

    // 0x14198ebff: or r14, rax
    r14 = v7571;

    // 0x14198ec02: mov rax, qword ptr [rbp - 0x98]
    rax = v2970;

    // 0x14198ec09: imul rax, r14
    rax = t197;

    // 0x14198ec0d: add rax, r8
    rax = t198;

    // 0x14198ec21: mov r8, qword ptr [rbp - 0xc8]
    r8 = v3077;

    // 0x14198ec28: imul rdx, r8
    rdx = t199;

    // 0x14198ec36: imul r8, r10
    r8 = t200;

    // 0x14198ec44: mov rcx, rdi
    rcx = v7474;

    // 0x14198ec47: and rcx, rbx
    rcx = t201;

    // 0x14198ec4a: and r9, rbx
    r9 = t202;

    // 0x14198ec51: shr rdi, 0x26
    rdi = t203;

    // 0x14198ec58: or eax, edi
    rax = t204;

    // 0x14198ec5d: adc r11d, edi
    r11 = t205;

    // 0x14198ec66: sbb r11d, eax
    r11 = t206;

    // 0x14198ec69: shl r11, 0x26
    r11 = t207;

    // 0x14198ec6d: or r11, rsi
    r11 = v7713;

    // 0x14198ec7a: imul rax, r11
    rax = t208;

    // 0x14198ec7e: lea rcx, [r11 + r8]
    rcx = t209;

    // 0x14198ec82: add rax, r8
    rax = t210;

    // 0x14198ec88: imul r10, qword ptr [rbp - 0xc8]
    r10 = t211;

    // 0x14198ec90: mov rsi, qword ptr [rbp - 0x28]
    rsi = v5644;

    // 0x14198ec98: add rdx, rcx
    rdx = v7620;

    // 0x14198ec9b: sub rax, rcx
    rax = v7735;

    // 0x14198ec9e: sub r10, rcx
    r10 = v7750;

    // 0x14198eca1: mov r9, qword ptr [rbp - 0x18]
    r9 = v6230;

    // 0x14198eca9: add rdx, rax
    rdx = v7760;

    // 0x14198ecac: sub r10, rax
    r10 = v7776;

    // 0x14198ecaf: mov r11, qword ptr [rbp - 0x68]
    r11 = v7551;

    // 0x14198ecb7: add r10, rdx
    r10 = v7790;

    // 0x14198ecba: mov rdx, rsi
    rdx = v7754;

    // 0x14198ecbd: mov r8, rsi
    r8 = v7754;

    // 0x14198ecc0: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v3090;

    // 0x14198ece7: add rax, rsi
    rax = v7824;

    // 0x14198ecf8: add rdx, rcx
    rdx = v7838;

    // 0x14198ecff: add rax, rdx
    rax = v7864;

    // 0x14198ed02: sub rcx, rdx
    rcx = v7838;

    // 0x14198ed09: add rax, r15
    rax = v7884;

    // 0x14198ed0c: add r15, rsi
    r15 = v7824;

    // 0x14198ed0f: sub rcx, r15
    rcx = v7876;

    // 0x14198ed12: add rcx, qword ptr [rbp - 0x140]
    rcx = v5032;

    // 0x14198ed1e: add rcx, rax
    rcx = v7888;

    // 0x14198ed21: mov rax, r8
    rax = v7822;

    // 0x14198ed24: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v2794;

    // 0x14198ed33: add r13, rsi
    r13 = v7934;

    // 0x14198ed40: imul rdx, rsi
    rdx = t212;

    // 0x14198ed55: add rdx, rsi
    rdx = v7954;

    // 0x14198ed5c: add r13, rdx
    r13 = v7944;

    // 0x14198ed5f: sub rsi, rdx
    rsi = v7967;

    // 0x14198ed66: add rsi, r13
    rsi = v7983;

    // 0x14198ed6d: imul r14, qword ptr [rbp - 0x188]
    r14 = t213;

    // 0x14198ed75: add r14, qword ptr [rbp - 0x70]
    r14 = t214;

    // 0x14198ed79: mov rsi, qword ptr [rbp - 0x178]
    rsi = v3116;

    // 0x14198ed91: mov r8, qword ptr [rbp - 0x180]
    r8 = v3103;

    // 0x14198edab: mov rax, qword ptr [rbp - 0x160]
    rax = v4332;

    // 0x14198edb2: mov rsi, qword ptr [rbp - 0x158]
    rsi = v4370;

    // 0x14198edbd: mov r9, qword ptr [rbp - 0xb0]
    r9 = v2858;

    // 0x14198edc4: mov rax, qword ptr [rbp - 0xa8]
    rax = v3849;

    // 0x14198edd6: mov r11, qword ptr [rbp - 0x88]
    r11 = v2809;

    // 0x14198ede2: mov rax, qword ptr [rbp - 0x90]
    rax = v4089;

    // 0x14198edee: mov r11, rax
    r11 = v8120;

    // 0x14198edf1: mov eax, dword ptr [rbp - 0x9c]
    rax = t215;

    // 0x14198edf7: and al, byte ptr [rbp - 1]
    rax = t216;

    // 0x14198edfa: and al, r9b
    rax = t217;

    // 0x14198ee00: mov rax, qword ptr [rbp - 0x128]
    rax = v5705;

    // 0x14198ee0c: mov r13, qword ptr [rbp - 0xf8]
    r13 = v6939;

    // 0x14198ee16: mov rdi, qword ptr [rbp - 0x30]
    rdi = v6491;

    // 0x14198ee23: add rdx, r8
    rdx = v8182;

    // 0x14198ee26: add rax, qword ptr [rbp - 0x198]
    rax = v2905;

    // 0x14198ee34: mov r8, qword ptr [rbp - 0x170]
    r8 = v4207;

    // 0x14198ee3b: mov r9, qword ptr [rbp - 0x168]
    r9 = v4385;

    // 0x14198ee42: mov r11, qword ptr [rbp - 0x148]
    r11 = v5146;

    // 0x14198ee4d: mov r8, qword ptr [rbp - 0xb8]
    r8 = v3129;

    // 0x14198ee54: sub r8, rsi
    r8 = v8232;

    // 0x14198ee61: mov r9, qword ptr [rbp - 0x110]
    r9 = v6427;

    // 0x14198ee68: or r9, qword ptr [rbp - 0x120]
    r9 = t218;

    // 0x14198ee6f: mov r9, qword ptr [rbp - 0x150]
    r9 = v2792;

    // 0x14198ee76: mov r11, qword ptr [rbp - 0x40]
    r11 = v7141;

    // 0x14198ee7d: mov r11, qword ptr [rbp - 0x80]
    r11 = v7360;

    // 0x14198ee85: mov r11, qword ptr [rbp - 0x98]
    r11 = v7597;

    // 0x14198ee90: mov r11, qword ptr [rbp - 0x78]
    r11 = v7457;

    // 0x14198eea9: mov rcx, qword ptr [rbp - 0x20]
    rcx = v8003;

    // 0x14198eec9: setne al
    rax = t219;

    // 0x14198eecc: or al, bl
    rax = t220;

    // 0x14198eece: mov rcx, qword ptr [rbp - 0x58]
    rcx = v7571;

    // 0x14198eed2: and cl, r15b
    rcx = t221;

    // 0x14198eed5: movzx ecx, cl
    rcx = t222;

    // 0x14198eed8: movzx eax, al
    rax = t223;

    // 0x14198eedb: and eax, ecx
    rax = t224;

    // 0x14198eedd: or rax, qword ptr [rbp - 0x10]
    rax = v8411;

    // 0x14198eee1: imul rax, r8
    rax = t225;

    // 0x14198eee5: add rax, rsi
    rax = v8425;

    // 0x14198eeef: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v3008;

    // 0x14198eef6: mov rcx, qword ptr [rbp - 0x130]
    rcx = v5611;

    // 0x14198ef0d: mov r10, qword ptr [rbp - 0x18]
    r10 = v6230;

    // 0x14198ef15: mov rdx, qword ptr [rbp - 0x118]
    rdx = v6527;

    // 0x14198ef1c: sub rdx, rax
    rdx = v8476;

    // 0x14198ef29: add rcx, rdx
    rcx = t226;

    // 0x14198ef30: sub r12, rax
    r12 = v7001;

    // 0x14198ef33: sub r12, rcx
    r12 = v8500;

    // 0x14198ef40: add rdx, r12
    rdx = t227;

    // 0x14198ef43: add rax, qword ptr [rbp - 0x60]
    rax = v7055;

    // 0x14198ef47: add rax, rcx
    rax = v8526;

    // 0x14198ef5b: add rcx, rdx
    rcx = v8544;

    // 0x14198ef72: add rax, qword ptr [rbp - 0x138]
    rax = t228;

    // 0x14198ef8a: mov rcx, qword ptr [rbp - 0x28]
    rcx = v5644;

    // 0x14198efb1: add rcx, r8
    rcx = v8626;

    // 0x14198efb8: sub r8, rcx
    r8 = v8622;

    // 0x14198efc5: add rdx, r8
    rdx = v8648;

    // 0x14198efcd: sub r8, rdx
    r8 = v8640;

    // 0x14198efda: add rsi, r8
    rsi = v8670;

    // 0x14198efe1: sub r8, rsi
    r8 = v8662;

    // 0x14198efee: add rdi, r8
    rdi = v8692;

    // 0x14198eff6: sub r8, rdi
    r8 = v8684;

    // 0x14198eff9: mov r10, r8
    r10 = v8706;

    // 0x14198f006: add r8, r10
    r8 = v8716;

    // 0x14198f00d: add rax, qword ptr [rbp - 0xd0]
    rax = v3075;

    // 0x14198f014: add rax, rcx
    rax = v8730;

    // 0x14198f017: add rax, rdx
    rax = v8738;

    // 0x14198f01a: add rax, rsi
    rax = v8746;

    // 0x14198f01d: add rax, rdi
    rax = v8754;

    // 0x14198f020: add rax, r8
    rax = v8762;

    // 0x14198f034: mov r12, r9
    r12 = v8262;

    // 0x14198f03e: pop rbp
    rbp = v2057;

    // 0x142993edf: mov rbp, rsp
    rbp = v8811;

    // 0x142993ee9: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2390;

    // 0x142993ef1: mov r14, qword ptr [r12 + 0x198]
    r14 = v8556;

    // 0x142993f0d: mov rcx, rax
    rcx = v8846;

    // 0x142993f5d: mov r11, r8
    r11 = v8928;

    // 0x142993f76: mov r10, rdi
    r10 = v8909;

    // 0x142993f7c: imul rcx, rdx
    rcx = v8868;

    // 0x142993f83: mov rdi, rsi
    rdi = v8833;

    // 0x142993fb9: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2054;

    // 0x142993fbe: add rcx, rdx
    rcx = t229;

    // 0x142993fe8: mov r9, rsi
    r9 = v9091;

    // 0x142993feb: mov r8, qword ptr [r12 + 0x120]
    r8 = v8026;

    // 0x142993ff3: mov rdx, rax
    rdx = v8846;

    // 0x142993ff6: sub rdx, r8
    rdx = t230;

    // 0x142993ffd: mov r15, qword ptr [r12 + 0x88]
    r15 = v8303;

    // 0x142994005: sub rdx, rcx
    rdx = t231;

    // 0x142994008: sub rdx, r15
    rdx = t232;

    // 0x142994015: add rsi, rdx
    rsi = t233;

    // 0x142994020: imul rsi, rdx
    rsi = v9138;

    // 0x142994024: add r15, r8
    r15 = t234;

    // 0x142994027: add r15, rcx
    r15 = t235;

    // 0x14299402a: add r15, rsi
    r15 = t236;

    // 0x142994031: mov rcx, rdi
    rcx = v8971;

    // 0x142994068: sub rdx, rsi
    rdx = v9242;

    // 0x142994080: add rbx, rsi
    rbx = v9250;

    // 0x1429940b5: add rsi, rcx
    rsi = v9297;

    // 0x1429940bb: mov rdi, rsi
    rdi = v9346;

    // 0x1429940be: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x1429940ea: sub rax, rdx
    rax = v9397;

    // 0x1429940fd: add rdi, rdx
    rdi = v9423;

    // 0x142994108: add rdi, rsi
    rdi = v9431;

    // 0x14299410f: mov rsi, r12
    rsi = v8796;

    // 0x142994147: mov rdx, rcx
    rdx = v9525;

    // 0x14299414a: mov rcx, qword ptr [rsi + 0xf0]
    rcx = v7924;

    // 0x142994156: mov r8, rcx
    r8 = v9535;

    // 0x142994167: lea rax, [rbx + rbp]
    rax = v8823;

    // 0x14299418f: mov r11, r15
    r11 = v9632;

    // 0x1429941a1: add r11, rax
    r11 = v9645;

    // 0x1429941ab: mov r14, rdx
    r14 = v9668;

    // 0x1429941b2: add r14, r11
    r14 = v9660;

    // 0x1429941f3: mov r13, r14
    r13 = v9681;

    // 0x14299424c: mov rax, qword ptr [rbp - 0x70]
    rax = v9535;

    // 0x142994264: mov rcx, rsi
    rcx = v9698;

    // 0x1429942ad: mov rsi, qword ptr [rbp - 0x78]
    rsi = v8796;

    // 0x1429942b8: mov rax, qword ptr [rsi]
    rax = v8264;

    // 0x1429942bf: mov rax, qword ptr [rsi + 8]
    rax = v8277;

    // 0x1429942ca: mov rax, qword ptr [rsi + 0x30]
    rax = v8290;

    // 0x1429942d6: mov rdi, qword ptr [rsi + 0xe8]
    rdi = v7812;

    // 0x1429942e4: mov rdi, qword ptr [rsi + 0x158]
    rdi = v2059;

    // 0x1429942f2: mov rdi, qword ptr [rsi + 0x170]
    rdi = v8429;

    // 0x14299430a: mov rdi, qword ptr [rbp - 0x10]
    rdi = v8984;

    // 0x14299430e: mov rsi, qword ptr [rsi + rdi]
    rsi = v6331;

    // 0x142994327: mov rdi, qword ptr [rbp - 0x28]
    rdi = v9177;

    // 0x142994359: add r12, qword ptr [rbp - 0x60]
    r12 = v10293;

    // 0x14299435d: mov rcx, rdx
    rcx = v10275;

    // 0x14299438c: mov rdi, rax
    rdi = v10154;

    // 0x142994396: mov rcx, rdi
    rcx = v10354;

    // 0x14299439d: mov r9, rdi
    r9 = v10354;

    // 0x1429943a7: add r8, rdx
    r8 = v10331;

    // 0x1429943b1: mov r11, r9
    r11 = v10398;

    // 0x1429943be: mov rdi, rax
    rdi = v10154;

    // 0x1429943c8: mov rcx, rdi
    rcx = v10415;

    // 0x1429943cf: mov rdx, rdi
    rdx = v10415;

    // 0x1429943e6: mov r10, rax
    r10 = v10154;

    // 0x1429943f0: mov rcx, r10
    rcx = v10462;

    // 0x1429943f7: mov rdi, r10
    rdi = v10462;

    // 0x142994419: mov r9, rax
    r9 = v10154;

    // 0x142994423: mov rcx, r9
    rcx = v10524;

    // 0x14299442a: mov r10, r9
    r10 = v10524;

    // 0x142994486: mov rcx, rax
    rcx = v10642;

    // 0x14299448d: mov r9, rax
    r9 = v10642;

    // 0x1429944b0: mov rax, qword ptr [rbp - 0x50]
    rax = v9575;

    // 0x1429944b4: mov rdx, qword ptr [rbp - 0x48]
    rdx = v9602;

    // 0x1429944bf: mov r9, rcx
    r9 = v10712;

    // 0x1429944cc: mov rdx, r11
    rdx = v10710;

    // 0x1429944cf: xor rdx, rax
    rdx = v10716;

    // 0x1429944d6: mov rcx, rdx
    rcx = v10727;

    // 0x1429944dd: mov rdi, rdx
    rdi = v10727;

    // 0x1429944ea: mov r10, r9
    r10 = v10756;

    // 0x142994502: mov rsi, r11
    rsi = v10710;

    // 0x142994505: xor rsi, rdx
    rsi = v10787;

    // 0x14299450c: mov rcx, rsi
    rcx = v10798;

    // 0x142994513: mov rax, rsi
    rax = v10798;

    // 0x14299451a: shr rax, cl
    rax = v10813;

    // 0x14299453e: mov rdi, r11
    rdi = v10710;

    // 0x142994541: mov rbx, r11
    rbx = v10710;

    // 0x142994544: xor rdi, rsi
    rdi = v10854;

    // 0x14299454b: mov rcx, rdi
    rcx = v10867;

    // 0x142994552: mov r9, rdi
    r9 = v10867;

    // 0x142994577: mov r12, qword ptr [rbp - 0x98]
    r12 = v8835;

    // 0x14299458a: mov r11, qword ptr [rbp - 0x40]
    r11 = v8930;

    // 0x14299459f: sub rsi, r15
    rsi = v10964;

    // 0x1429945bd: mov r9, rbx
    r9 = v10858;

    // 0x1429945c0: xor r9, rdi
    r9 = v10998;

    // 0x1429945c7: mov rcx, r9
    rcx = v11009;

    // 0x1429945ce: mov r10, r9
    r10 = v11009;

    // 0x1429945df: mov rdi, r11
    rdi = v10944;

    // 0x142994601: mov r10, rcx
    r10 = v11092;

    // 0x142994612: mov r9, rbx
    r9 = v10858;

    // 0x142994615: mov r13, rbx
    r13 = v10858;

    // 0x142994618: xor r9, rdi
    r9 = v11098;

    // 0x14299461f: mov rcx, r9
    rcx = v11111;

    // 0x142994626: mov rbx, r9
    rbx = v11111;

    // 0x142994630: mov rcx, r10
    rcx = v11094;

    // 0x14299464a: add rsi, r15
    rsi = v10923;

    // 0x14299464d: mov rax, rbx
    rax = v11171;

    // 0x142994650: sub rax, rsi
    rax = v11197;

    // 0x142994664: add r10, rsi
    r10 = v11189;

    // 0x142994671: mov rax, r13
    rax = v11102;

    // 0x142994674: xor rax, rdi
    rax = v11229;

    // 0x14299467b: mov rcx, rax
    rcx = v11240;

    // 0x142994682: mov rsi, rax
    rsi = v11240;

    // 0x142994699: mov rbx, r13
    rbx = v11102;

    // 0x14299469c: xor rbx, r9
    rbx = v11276;

    // 0x1429946a3: mov rcx, rbx
    rcx = v11287;

    // 0x1429946aa: mov rax, rbx
    rax = v11287;

    // 0x1429946cc: mov r9, r13
    r9 = v11102;

    // 0x1429946cf: xor r9, rdi
    r9 = v11338;

    // 0x1429946d6: mov rcx, r9
    rcx = v11349;

    // 0x1429946dd: mov rbx, r9
    rbx = v11349;

    // 0x14299470e: mov rdx, qword ptr [rbp - 0x20]
    rdx = v8955;

    // 0x14299471e: sub r11, r10
    r11 = v11425;

    // 0x142994743: mov r9, r13
    r9 = v11102;

    // 0x142994746: mov rsi, r13
    rsi = v11102;

    // 0x142994750: xor r9, rdi
    r9 = v11472;

    // 0x142994757: mov rcx, r9
    rcx = v11496;

    // 0x14299475e: mov r15, r9
    r15 = v11496;

    // 0x142994772: mov r13, qword ptr [rbp - 0x38]
    r13 = v9454;

    // 0x1429947a7: mov rdi, rdx
    rdi = v11591;

    // 0x1429947b8: xor rsi, r8
    rsi = v11611;

    // 0x1429947bf: mov rcx, rsi
    rcx = v11620;

    // 0x1429947c6: mov rdx, rsi
    rdx = v11620;

    // 0x1429947e1: mov rcx, rdx
    rcx = v11660;

    // 0x1429947e4: sub rcx, r10
    rcx = v11678;

    // 0x1429947e7: sub rcx, r11
    rcx = v11680;

    // 0x142994801: mov r14, qword ptr [rbp - 0x70]
    r14 = v9535;

    // 0x142994805: mov rbx, r14
    rbx = v11708;

    // 0x142994808: xor rbx, r9
    rbx = v11706;

    // 0x14299480f: mov rcx, rbx
    rcx = v11719;

    // 0x142994816: mov r8, rbx
    r8 = v11719;

    // 0x14299482d: mov r15, r14
    r15 = v11708;

    // 0x142994830: xor r15, rbx
    r15 = v11755;

    // 0x142994837: mov rcx, r15
    rcx = v11766;

    // 0x14299483e: mov r13, r15
    r13 = v11766;

    // 0x142994860: mov rbx, r14
    rbx = v11708;

    // 0x142994863: xor rbx, r9
    rbx = v11817;

    // 0x14299486a: mov rcx, rbx
    rcx = v11828;

    // 0x142994871: mov r15, rbx
    r15 = v11828;

    // 0x1429948a3: mov r9, r12
    r9 = v10927;

    // 0x1429948a9: mov rax, qword ptr [rbp - 0x30]
    rax = v9093;

    // 0x1429948b4: add rsi, r10
    rsi = v11221;

    // 0x1429948c1: sub rbx, rsi
    rbx = v11920;

    // 0x1429948e4: mov rax, r14
    rax = v11708;

    // 0x1429948e7: xor rax, r15
    rax = v11963;

    // 0x1429948ee: mov rcx, rax
    rcx = v11974;

    // 0x1429948f5: mov r12, rax
    r12 = v11974;

    // 0x142994924: mov rdi, rcx
    rdi = v12037;

    // 0x142994931: xor r14, rax
    r14 = v12046;

    // 0x142994938: mov rcx, r14
    rcx = v12055;

    // 0x14299493f: mov r15, r14
    r15 = v12055;

    // 0x142994953: sub r15, r10
    r15 = v12095;

    // 0x142994956: sub r15, r11
    r15 = v12102;

    // 0x142994959: sub r15, rdx
    r15 = v12110;

    // 0x14299495c: sub r15, rbx
    r15 = v12118;

    // 0x14299496c: add rsi, qword ptr [rbp - 0x58]
    rsi = v10115;

    // 0x142994970: add rsi, rbx
    rsi = v12144;

    // 0x142994977: mov r15, rdi
    r15 = v12044;

    // 0x14299498e: add rsi, rax
    rsi = v12179;

    // 0x14299499f: mov r8, qword ptr [rbp - 0xd8]
    r8 = v10128;

    // 0x1429949a6: imul rax, r8
    rax = t237;

    // 0x1429949aa: mov rcx, r9
    rcx = v11897;

    // 0x1429949b3: mov r14, qword ptr [rbp - 0xe0]
    r14 = v10199;

    // 0x1429949ba: mov rdx, r14
    rdx = v12231;

    // 0x1429949bd: shr rdx, cl
    rdx = t238;

    // 0x1429949c0: mov rdi, qword ptr [rbp - 0x108]
    rdi = v9025;

    // 0x1429949c7: add rax, rdi
    rax = t239;

    // 0x1429949d4: imul rcx, rdx
    rcx = t240;

    // 0x1429949d8: lea rsi, [rdi + rdx]
    rsi = t241;

    // 0x1429949dc: add rcx, rdi
    rcx = t242;

    // 0x1429949e9: imul rdx, r8
    rdx = t243;

    // 0x1429949ed: add rdx, rdi
    rdx = t244;

    // 0x1429949f0: add rdi, r8
    rdi = t245;

    // 0x1429949f8: sub rsi, rax
    rsi = v12258;

    // 0x1429949fb: sub rcx, rax
    rcx = v12260;

    // 0x1429949fe: sub rdx, rax
    rdx = v12274;

    // 0x142994a01: sub rdi, rax
    rdi = v12282;

    // 0x142994a04: mov r8, qword ptr [rbp - 0x110]
    r8 = v9046;

    // 0x142994a0b: sub r8, rax
    r8 = v12326;

    // 0x142994a0e: add rax, qword ptr [rbp - 0x68]
    rax = v9005;

    // 0x142994a17: sub rcx, rsi
    rcx = v12302;

    // 0x142994a1a: sub rdx, rsi
    rdx = v12310;

    // 0x142994a1d: sub rdi, rsi
    rdi = v12318;

    // 0x142994a20: sub r8, rsi
    r8 = v12328;

    // 0x142994a23: add rax, rsi
    rax = v12336;

    // 0x142994a2b: sub rdx, rcx
    rdx = v12356;

    // 0x142994a2e: sub rdi, rcx
    rdi = v12364;

    // 0x142994a31: sub r8, rcx
    r8 = v12372;

    // 0x142994a34: add rax, rcx
    rax = v12380;

    // 0x142994a37: mov r11, qword ptr [rbp - 0x28]
    r11 = v11435;

    // 0x142994a3f: sub rdi, rdx
    rdi = v12400;

    // 0x142994a42: mov rcx, r8
    rcx = v12408;

    // 0x142994a45: sub rcx, rdx
    rcx = v12438;

    // 0x142994a48: add rax, rdx
    rax = v12416;

    // 0x142994a4b: mov rdx, rdi
    rdx = v12430;

    // 0x142994a4e: mov r9, qword ptr [rbp - 0x20]
    r9 = v11591;

    // 0x142994a56: sub rcx, rdx
    rcx = v12440;

    // 0x142994a59: add rax, rdx
    rax = v12448;

    // 0x142994a69: or r15, qword ptr [rbp - 0x38]
    r15 = v11930;

    // 0x142994a71: add rdx, rcx
    rdx = v12482;

    // 0x142994a78: mov r10, qword ptr [rbp - 0x80]
    r10 = v9095;

    // 0x142994a7c: mov r8, qword ptr [rbp - 0x18]
    r8 = v10141;

    // 0x142994a80: sub r8, r10
    r8 = t246;

    // 0x142994a8b: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v11074;

    // 0x142994a9d: mov rcx, r14
    rcx = v12231;

    // 0x142994aa0: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v10169;

    // 0x142994aa7: or rcx, rdx
    rcx = t247;

    // 0x142994aaa: lea r13, [r14 + rdx]
    r13 = t248;

    // 0x142994aae: mov rdi, r13
    rdi = v12565;

    // 0x142994ab1: sub r13, rcx
    r13 = t249;

    // 0x142994aba: mov rbx, r15
    rbx = v12490;

    // 0x142994abd: or rbx, r9
    rbx = v12458;

    // 0x142994ac4: or r9, r11
    r9 = v12600;

    // 0x142994ac7: or r9, rbx
    r9 = v12602;

    // 0x142994aca: mov rax, r8
    rax = v12524;

    // 0x142994acd: imul rax, r9
    rax = v12616;

    // 0x142994ad1: add rax, r10
    rax = t250;

    // 0x142994ae2: mov r11, qword ptr [rbp - 0xf0]
    r11 = v10156;

    // 0x142994ae9: imul r12, r11
    r12 = t251;

    // 0x142994af7: mov r8, r11
    r8 = v12643;

    // 0x142994afa: imul r8, rsi
    r8 = t252;

    // 0x142994b08: mov rcx, r14
    rcx = v12231;

    // 0x142994b0b: and rcx, r10
    rcx = t253;

    // 0x142994b0e: and rdi, r10
    rdi = t254;

    // 0x142994b11: shr rdx, 0x28
    rdx = t255;

    // 0x142994b15: shr r14, 0x28
    r14 = t256;

    // 0x142994b19: mov eax, r14d
    rax = t257;

    // 0x142994b1c: or eax, edx
    rax = t258;

    // 0x142994b21: adc r14d, edx
    r14 = t259;

    // 0x142994b24: and r13, r10
    r13 = t260;

    // 0x142994b2a: sbb r14d, eax
    r14 = t261;

    // 0x142994b2d: shl r14, 0x28
    r14 = t262;

    // 0x142994b31: or r14, r13
    r14 = t263;

    // 0x142994b3e: imul rax, r14
    rax = t264;

    // 0x142994b42: lea rdx, [r14 + r8]
    rdx = t265;

    // 0x142994b46: add rax, r8
    rax = t266;

    // 0x142994b4e: sub rax, rdx
    rax = v12763;

    // 0x142994b51: mov r14, qword ptr [rbp - 0x40]
    r14 = v11142;

    // 0x142994b59: add rax, rdx
    rax = v12771;

    // 0x142994b66: imul rcx, r11
    rcx = t267;

    // 0x142994b6d: imul rsi, r11
    rsi = t268;

    // 0x142994b71: add r12, rax
    r12 = v12645;

    // 0x142994b74: sub rcx, rax
    rcx = v12799;

    // 0x142994b77: sub rsi, rax
    rsi = v12810;

    // 0x142994b7a: mov r8, qword ptr [rbp - 0x28]
    r8 = v11435;

    // 0x142994b82: add r12, rcx
    r12 = v12814;

    // 0x142994b85: sub rsi, rcx
    rsi = v12830;

    // 0x142994b8c: add rsi, r12
    rsi = v12844;

    // 0x142994b8f: mov r11, qword ptr [rbp - 0x20]
    r11 = v11591;

    // 0x142994b93: mov rax, r11
    rax = v12872;

    // 0x142994b96: mov r10, qword ptr [rbp - 0x70]
    r10 = v9535;

    // 0x142994bba: add rcx, r10
    rcx = v12876;

    // 0x142994bbd: sub rdx, r10
    rdx = v12890;

    // 0x142994bc0: add rdx, qword ptr [rbp - 0xf8]
    rdx = v10275;

    // 0x142994bcb: add rdx, rcx
    rdx = v12894;

    // 0x142994bce: mov r10, qword ptr [rbp - 0x80]
    r10 = v9095;

    // 0x142994bd2: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v11102;

    // 0x142994bd9: sub r10, rdi
    r10 = v12930;

    // 0x142994be4: mov rax, qword ptr [rbp - 0xa8]
    rax = v11567;

    // 0x142994bf2: mov r12, qword ptr [rbp - 0x78]
    r12 = v8796;

    // 0x142994bf6: mov r13, qword ptr [rbp - 0x30]
    r13 = v12187;

    // 0x142994bfe: mov rax, qword ptr [rbp - 0x68]
    rax = v12501;

    // 0x142994c07: mov rax, qword ptr [rbp - 0x18]
    rax = v12622;

    // 0x142994c20: setne al
    rax = t269;

    // 0x142994c23: or al, cl
    rax = t269;

    // 0x142994c25: and al, bl
    rax = t269;

    // 0x142994c2a: or rax, r15
    rax = v13041;

    // 0x142994c2d: imul rax, r10
    rax = v12934;

    // 0x142994c31: add rax, rdi
    rax = v13050;

    // 0x142994c3c: mov rax, qword ptr [rbp - 0x100]
    rax = v10182;

    // 0x142994c43: sub rax, rdi
    rax = v13073;

    // 0x142994c46: imul rax, r9
    rax = v13075;

    // 0x142994c4a: add rax, rdi
    rax = v13083;

    // 0x142994c55: mov rcx, qword ptr [rbp - 0x60]
    rcx = v10589;

    // 0x142994c59: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v11171;

    // 0x142994c74: add rax, rcx
    rax = v13106;

    // 0x142994c88: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v11660;

    // 0x142994c92: sub rdx, rcx
    rdx = v13156;

    // 0x142994c95: mov rsi, rdx
    rsi = v13164;

    // 0x142994ca9: add rax, rcx
    rax = v13184;

    // 0x142994cbd: add rcx, rdx
    rcx = v13202;

    // 0x142994cd2: mov rcx, qword ptr [rbp - 0x48]
    rcx = v10756;

    // 0x142994cf2: add rcx, rdx
    rcx = v13247;

    // 0x142994cfa: sub rdx, rcx
    rdx = v13243;

    // 0x142994d07: add rsi, rdx
    rsi = v13269;

    // 0x142994d15: sub rdx, rsi
    rdx = v13261;

    // 0x142994d22: add rdi, rdx
    rdi = v13299;

    // 0x142994d29: sub rdx, rdi
    rdx = v13291;

    // 0x142994d36: add r8, rdx
    r8 = v13321;

    // 0x142994d3d: sub rdx, r8
    rdx = v13313;

    // 0x142994d4a: add r10, rdx
    r10 = v13343;

    // 0x142994d52: sub rdx, r10
    rdx = v13335;

    // 0x142994d5f: add r11, rdx
    r11 = v13365;

    // 0x142994d6a: add rax, qword ptr [rbp - 0x88]
    rax = v8833;

    // 0x142994d71: add rax, rcx
    rax = v13379;

    // 0x142994d74: add rax, rsi
    rax = v13387;

    // 0x142994d77: add rax, rdi
    rax = v13395;

    // 0x142994d7a: add rax, r8
    rax = v13403;

    // 0x142994d7d: add rax, r10
    rax = v13411;

    // 0x142994d80: add rax, r11
    rax = v13419;

    // 0x142994d9a: pop rbp
    rbp = v8806;

    // 0x1403f4112: mov rsp, r12
    rsp = v12962;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v12977;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v12990;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v8303;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v12864;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v12922;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v8338;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v13054;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v13087;

    // 0x1400bc2e5: mov rsi, rcx
    rsi = v13479;

    // 0x1400bc2f2: mov rdx, rcx
    rdx = v13479;

    // 0x1400bc2f9: mov rbx, rdx
    rbx = v13667;

    // 0x1400bc300: mov rcx, rdx
    rcx = v13667;

    // 0x14038d2f8: pop rax
    rax = v13738;

    // 0x14038d313: pop rax
    rax = v13986;

    // 0x14038d3d5: pop rbx
    rbx = v13707;

    // 0x14038d3d6: pop rax
    rax = v14033;

    // 0x1401f60b3: mov rax, qword ptr [r12 + 0xb8]
    rax = v14095;

    // 0x14038efbe: mov rbx, qword ptr [r12 + 0x198]
    rbx = v14411;

    // 0x14038efcd: mov rsp, r12
    rsp = v14378;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    zmm0 = t270;
    zmm0 = t271;
    zmm0 = t272;
    zmm0 = t273;
    zmm0 = t274;
    zmm0 = t275;

    // 0x14038f004: mov r12, rsp
    r12 = v14451;

    // 0x1400c5c51: mov rbp, rsp
    rbp = v15441;

    // 0x1400c5ca5: cmovne rax, rsi
    rax = v15515;

    // 0x1400c5cad: mov rax, rsi
    rax = v15527;

    // 0x1400c5cb0: cmove rax, r9
    rax = v15517;

    // 0x1400c5cc5: mov r14b, byte ptr [r13 + 0x327fce]
    r14 = t276;

    // 0x1400c5cd6: cmove rax, rsi
    rax = v15567;

    // 0x1400c5ce8: cmove rax, rsi
    rax = v15581;

    // 0x1400c5d03: mov rax, r8
    rax = v15601;

    // 0x1400c5d06: cmovne rax, rsi
    rax = v15527;

    // 0x1400c5d19: mov rax, rbx
    rax = v15633;

    // 0x1400c5d1c: cmovne rax, rsi
    rax = v15527;

    // 0x1400c5d23: cmove rax, rsi
    rax = v15527;

    // 0x1400c5d27: mov rcx, rsi
    rcx = v15527;

    // 0x1400c5d36: sete r15b
    r15 = t277;

    // 0x1400c5d41: cmovne rax, rcx
    rax = v15668;

    // 0x1400c5d4a: cmove rax, r9
    rax = v15699;

    // 0x1400c5d5b: lea rdx, [rcx + rax]
    rdx = v15715;

    // 0x1400c5d69: mov rax, rdx
    rax = v15717;

    // 0x1400c5d72: mov r9, rax
    r9 = v15723;

    // 0x1400c5d7f: cmovne r9, rsi
    r9 = v15739;

    // 0x1400c5d86: cmove rax, rdx
    rax = v15717;

    // 0x1400c5d8d: cmove rax, rsi
    rax = v15739;

    // 0x1400c5d9b: cmove rax, rdx
    rax = v15761;

    // 0x1400c5da2: cmove rax, rsi
    rax = v15739;

    // 0x1400c5da6: cmove rax, rdx
    rax = v15761;

    // 0x1400c5dad: cmove rax, rsi
    rax = v15739;

    // 0x1400c5db6: cmove rax, rcx
    rax = v15783;

    // 0x1400c5dc4: mov r14, qword ptr [rbp - 0x10]
    r14 = v15517;

    // 0x1400c5dc8: cmove r14, r8
    r14 = v15809;

    // 0x1400c5dd3: cmove rdx, r8
    rdx = v15813;

    // 0x1400c5dda: cmovne rdi, rcx
    rdi = v15670;

    // 0x1400c5de4: cmove rdi, rbx
    rdi = v15633;

    // 0x1400c5df0: cmovne rdi, qword ptr [rbp - 0x18]
    rdi = v15478;

    // 0x1400c5e09: cmovne rsi, r8
    rsi = v15807;

    // 0x1400c5e15: cmovne rcx, r8
    rcx = v15807;

    // 0x1400c5e1b: or r15b, byte ptr [rbp - 3]
    r15 = t277;

    // 0x1400c5e21: or r15b, dl
    r15 = t277;

    // 0x1400c5e24: cmove rsi, rcx
    rsi = v15910;

    // 0x1400c5e32: cmovne rdx, rcx
    rdx = v15926;

    // 0x1400c5e3c: cmovne rsi, r11
    rsi = v15719;

    // 0x1400c5e45: cmove rax, rdx
    rax = v15952;

    // 0x1400c5e49: mov rdx, qword ptr [rbp - 0x20]
    rdx = v15463;

    // 0x1400c5e8b: pop rbp
    rbp = v13521;

    // 0x141820ac4: mov rbp, rsp
    rbp = v16046;

    // 0x141820acb: mov rdi, qword ptr [r12]
    rdi = v15795;

    // 0x141820acf: mov rcx, qword ptr [r12 + 0xa0]
    rcx = v15958;

    // 0x141820adf: mov rdx, qword ptr [r12 + 0xe8]
    rdx = v15950;

    // 0x141820b2b: cmove r8, rbx
    r8 = v16140;

    // 0x141820b2f: movsxd r8, dword ptr [r8]
    r8 = t278;

    // 0x141820b32: lea r8, [r8 + rsi + 0x50]
    r8 = t279;

    // 0x141820b37: cmove r8, rbx
    r8 = v16140;

    // 0x141820b3b: mov r8d, dword ptr [r8]
    r8 = t280;

    // 0x141820b3e: cmovne rdx, rdi
    rdx = v16076;

    // 0x141820b42: cmovne r11, r8
    r11 = v16123;

    // 0x141820b6a: cmovne rax, r10
    rax = v16115;

    // 0x141820b72: pop rbp
    rbp = v16041;

    // 0x1401be316: mov rax, qword ptr [r12 + 0xa0]
    rax = v15958;

    // 0x14038efbe: mov rbx, qword ptr [r12 + 0x198]
    rbx = v16254;

    // 0x14038efcd: mov rsp, r12
    rsp = v15422;

    // 0x14038efdd: movups xmm0, xmmword ptr [r12 + rcx]
    zmm0 = t275;
    zmm0 = t274;
    zmm0 = t273;
    zmm0 = t281;
    zmm0 = t271;
    zmm0 = t270;

    // 0x14038f004: mov r12, rsp
    r12 = v17045;

    // 0x14043afc9: mov rsp, r12
    rsp = v17054;

    // 0x14038d3dd: movups xmm2, xmmword ptr [rsp + 0x10]
    zmm2 = 0x0;

    // 0x14038d3e2: movups xmm12, xmmword ptr [rsp + 0x20]
    zmm12 = 0x0;

    // 0x14038d3e8: mov r8, qword ptr [rsp + 0x30]
    r8 = v13485;

    // 0x14038d3ed: movups xmm9, xmmword ptr [rsp + 0x38]
    zmm9 = 0x0;

    // 0x14038d3f8: mov r14, qword ptr [rsp + 0x50]
    r14 = v13491;

    // 0x14038d3fd: movups xmm3, xmmword ptr [rsp + 0x58]
    zmm3 = 0x0;

    // 0x14038d402: movups xmm8, xmmword ptr [rsp + 0x68]
    zmm8 = 0x0;

    // 0x14038d408: movups xmm5, xmmword ptr [rsp + 0x78]
    zmm5 = 0x0;

    // 0x14038d415: movups xmm15, xmmword ptr [rsp + 0x98]
    zmm15 = 0x0;

    // 0x14038d41e: movups xmm7, xmmword ptr [rsp + 0xb0]
    zmm7 = 0x0;

    // 0x14038d426: movups xmm14, xmmword ptr [rsp + 0xc8]
    zmm14 = 0x0;

    // 0x14038d42f: movups xmm6, xmmword ptr [rsp + 0xd8]
    zmm6 = 0x0;

    // 0x14038d437: mov r9, qword ptr [rsp + 0xe8]
    r9 = v13509;

    // 0x14038d447: mov r13, qword ptr [rsp + 0xf8]
    r13 = v13513;

    // 0x14038d44f: mov r15, qword ptr [rsp + 0x100]
    r15 = v13515;

    // 0x14038d45f: movups xmm11, xmmword ptr [rsp + 0x110]
    zmm11 = 0x0;

    // 0x14038d468: mov rbp, qword ptr [rsp + 0x120]
    rbp = v13521;

    // 0x14038d478: movups xmm4, xmmword ptr [rsp + 0x130]
    zmm4 = 0x0;

    // 0x14038d480: movups xmm10, xmmword ptr [rsp + 0x140]
    zmm10 = 0x0;

    // 0x14038d491: mov rdi, qword ptr [rsp + 0x158]
    rdi = v13531;

    // 0x14038d4b1: movups xmm13, xmmword ptr [rsp + 0x188]
    zmm13 = 0x0;

    // 0x1400bc65b: pop rbx
    rbx = v13529;

    // 0x1400bc65c: pop rbp
    rbp = v13521;

    // 0x1400bc65d: pop rdi
    rdi = v13531;

    // 0x1400bc65e: pop rsi
    rsi = v13499;

    // 0x1400bc65f: pop r12
    r12 = v13489;

    // 0x1400bc661: pop r13
    r13 = v13513;

    // 0x1400bc663: pop r14
    r14 = v13491;

    // 0x1400bc665: pop r15
    r15 = v13515;

    // 0x14038d0ae: pop rax
    rax = v17130;

    // 0x14038d0c9: pop rax
    rax = v17430;

    // 0x14038d18b: pop rbx
    rbx = v17183;

    // 0x14038d18c: pop rax
    rax = v17477;

    // 0x1416e1923: mov rax, qword ptr [r12]
    rax = v17826;

    // 0x141797528: mov rbp, rsp
    rbp = v17919;

    // 0x141797532: mov rax, qword ptr [r12]
    rax = v17859;

    // 0x14179753d: mov r8, qword ptr [r12 + 0xc0]
    r8 = v17539;

    // 0x141797545: mov r13, qword ptr [r12 + 0x198]
    r13 = v17880;

    // 0x14179755a: mov rbx, rax
    rbx = v17960;

    // 0x1417975bd: mov r10, r8
    r10 = v17954;

    // 0x1417975d0: mov rsi, r8
    rsi = v17954;

    // 0x1417975eb: add rcx, qword ptr [r12 + 0x88]
    rcx = t282;

    // 0x1417975f7: mov rcx, qword ptr [r12 + 8]
    rcx = v17098;

    // 0x141797600: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v17464;

    // 0x14179760c: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v17555;

    // 0x141797618: mov rcx, qword ptr [r12 + 0x100]
    rcx = v17204;

    // 0x141797627: mov rcx, qword ptr [r12 + 0x158]
    rcx = v17189;

    // 0x141797636: mov rcx, qword ptr [r12 + 0x170]
    rcx = v17154;

    // 0x141797653: mov r14, rax
    r14 = v18227;

    // 0x141797656: xor r14, rbx
    r14 = v18229;

    // 0x14179765d: mov rcx, r14
    rcx = v18240;

    // 0x141797664: mov r8, r14
    r8 = v18240;

    // 0x14179768c: mov rbx, rax
    rbx = v18227;

    // 0x14179768f: xor rbx, rsi
    rbx = v18290;

    // 0x141797696: mov rcx, rbx
    rcx = v18301;

    // 0x14179769d: mov r15, rbx
    r15 = v18301;

    // 0x1417976c8: mov rbx, rax
    rbx = v18227;

    // 0x1417976cf: xor rbx, rsi
    rbx = v18357;

    // 0x1417976d6: mov rcx, rbx
    rcx = v18379;

    // 0x1417976dd: mov r15, rbx
    r15 = v18379;

    // 0x141797715: or rcx, r14
    rcx = v18350;

    // 0x141797726: mov r15, rax
    r15 = v18227;

    // 0x141797729: xor r15, r14
    r15 = v18484;

    // 0x141797730: mov rcx, r15
    rcx = v18495;

    // 0x14179773e: mov r12, r15
    r12 = v18495;

    // 0x14179777a: mov r10, r13
    r10 = v17956;

    // 0x1417977a6: mov r15, rax
    r15 = v18616;

    // 0x1417977a9: xor r15, rbx
    r15 = v18618;

    // 0x1417977b0: mov rcx, r15
    rcx = v18629;

    // 0x1417977b7: mov rdi, r15
    rdi = v18629;

    // 0x1417977cb: mov r9, rax
    r9 = v18616;

    // 0x1417977ce: xor r9, r12
    r9 = v18658;

    // 0x1417977d5: mov rcx, r9
    rcx = v18669;

    // 0x1417977dc: mov r13, r9
    r13 = v18669;

    // 0x141797812: mov r15, rax
    r15 = v18616;

    // 0x141797815: xor r15, rbx
    r15 = v18736;

    // 0x14179781c: mov rcx, r15
    rcx = v18758;

    // 0x141797823: mov r12, r15
    r12 = v18758;

    // 0x141797848: imul rdx, r8
    rdx = v18460;

    // 0x14179784e: or rcx, r9
    rcx = v18729;

    // 0x14179785e: xor rax, r9
    rax = v18845;

    // 0x141797865: mov rcx, rax
    rcx = v18854;

    // 0x14179786c: mov r12, rax
    r12 = v18854;

    // 0x14179789b: imul r14, rcx
    r14 = v18606;

    // 0x14179789f: mov rax, rcx
    rax = v18915;

    // 0x1417978bc: mov r12, qword ptr [rbp - 8]
    r12 = v18027;

    // 0x1417978d5: mov r11, qword ptr [rbp - 0x20]
    r11 = v18162;

    // 0x1417978f5: mov rbx, r13
    rbx = v18987;

    // 0x1417978f8: xor rbx, r9
    rbx = v19020;

    // 0x1417978ff: mov rcx, rbx
    rcx = v19031;

    // 0x141797906: mov r8, rbx
    r8 = v19031;

    // 0x14179792e: mov rbx, r13
    rbx = v18987;

    // 0x141797931: xor rbx, r9
    rbx = v19081;

    // 0x141797938: mov rcx, rbx
    rcx = v19092;

    // 0x14179793f: mov rdi, rbx
    rdi = v19092;

    // 0x14179796a: mov rbx, r13
    rbx = v18987;

    // 0x14179796d: xor rbx, r8
    rbx = v19148;

    // 0x141797974: mov rcx, rbx
    rcx = v19159;

    // 0x14179797b: mov r14, rbx
    r14 = v19159;

    // 0x1417979a2: or rcx, r9
    rcx = v19141;

    // 0x1417979b2: mov r9, r13
    r9 = v18987;

    // 0x1417979b5: xor r9, r8
    r9 = v19242;

    // 0x1417979bc: mov rcx, r9
    rcx = v19253;

    // 0x1417979c3: mov r14, r9
    r14 = v19253;

    // 0x1417979fa: imul rcx, rsi
    rcx = v19062;

    // 0x141797a05: mov rax, r11
    rax = v18998;

    // 0x141797a0e: mov rdx, rax
    rdx = v19357;

    // 0x141797a2e: mov r15, r10
    r15 = v18587;

    // 0x141797a42: mov r9, r13
    r9 = v18987;

    // 0x141797a45: xor r9, r8
    r9 = v19407;

    // 0x141797a4c: mov rcx, r9
    rcx = v19418;

    // 0x141797a53: mov rdx, r9
    rdx = v19418;

    // 0x141797a86: mov r8, r13
    r8 = v18987;

    // 0x141797a89: xor r8, rsi
    r8 = v19487;

    // 0x141797a90: mov rcx, r8
    rcx = v19498;

    // 0x141797a97: mov r14, r8
    r14 = v19498;

    // 0x141797aab: mov r10, r13
    r10 = v18987;

    // 0x141797aae: xor r10, r9
    r10 = v19527;

    // 0x141797ab5: mov rcx, r10
    rcx = v19538;

    // 0x141797abc: mov rbx, r10
    rbx = v19538;

    // 0x141797aee: mov r9, r13
    r9 = v18987;

    // 0x141797af1: xor r9, rsi
    r9 = v19605;

    // 0x141797af8: mov rcx, r9
    rcx = v19616;

    // 0x141797aff: mov r10, r9
    r10 = v19616;

    // 0x141797b59: mov r9, r13
    r9 = v18987;

    // 0x141797b5c: xor r9, r8
    r9 = v19742;

    // 0x141797b63: mov rcx, r9
    rcx = v19753;

    // 0x141797b6a: mov r10, r9
    r10 = v19753;

    // 0x141797ba7: mov r8, r13
    r8 = v18987;

    // 0x141797baa: xor r8, rsi
    r8 = v19842;

    // 0x141797bb1: mov rcx, r8
    rcx = v19853;

    // 0x141797bb8: mov rdx, r8
    rdx = v19853;

    // 0x141797bcf: mov r10, r13
    r10 = v18987;

    // 0x141797bd2: xor r10, r9
    r10 = v19889;

    // 0x141797bd9: mov rcx, r10
    rcx = v19900;

    // 0x141797be0: mov r8, r10
    r8 = v19900;

    // 0x141797c02: mov r9, r13
    r9 = v18987;

    // 0x141797c05: xor r9, rsi
    r9 = v19951;

    // 0x141797c0c: mov rcx, r9
    rcx = v19962;

    // 0x141797c13: mov r10, r9
    r10 = v19962;

    // 0x141797c47: or r8, rcx
    r8 = v19993;

    // 0x141797c58: mov r9, r13
    r9 = v18987;

    // 0x141797c62: xor r9, r8
    r9 = v20047;

    // 0x141797c69: mov rcx, r9
    rcx = v20069;

    // 0x141797c70: mov r10, r9
    r10 = v20069;

    // 0x141797c77: shr r10, cl
    r10 = v20084;

    // 0x141797c9b: mov rdi, rax
    rdi = v20130;

    // 0x141797caf: xor r13, rsi
    r13 = v20150;

    // 0x141797cb6: mov rcx, r13
    rcx = v20159;

    // 0x141797cbd: mov rax, r13
    rax = v20159;

    // 0x141797cd8: mov rdx, rax
    rdx = v20199;

    // 0x141797cdb: sub rdx, rbx
    rdx = v20217;

    // 0x141797ce8: mov rax, qword ptr [rbp - 0x48]
    rax = v18227;

    // 0x141797cec: xor rax, r8
    rax = v20227;

    // 0x141797cf3: mov rcx, rax
    rcx = v20238;

    // 0x141797cfa: mov r9, rax
    r9 = v20238;

    // 0x141797d24: add rsi, rbx
    rsi = v20027;

    // 0x141797d27: mov rdx, r9
    rdx = v20288;

    // 0x141797d2a: sub rdx, rsi
    rdx = v20318;

    // 0x141797d37: mov r12, qword ptr [rbp - 0x38]
    r12 = v18616;

    // 0x141797d3b: mov r9, r12
    r9 = v20330;

    // 0x141797d3e: xor r9, r8
    r9 = v20328;

    // 0x141797d45: mov rcx, r9
    rcx = v20341;

    // 0x141797d4c: mov rax, r9
    rax = v20341;

    // 0x141797d74: mov r8, r12
    r8 = v20330;

    // 0x141797d77: xor r8, rdx
    r8 = v20391;

    // 0x141797d7e: mov rcx, r8
    rcx = v20402;

    // 0x141797d85: mov r11, r8
    r11 = v20402;

    // 0x141797da3: mov r8, r12
    r8 = v20330;

    // 0x141797da6: xor r8, rdx
    r8 = v20449;

    // 0x141797dad: mov rcx, r8
    rcx = v20460;

    // 0x141797db4: mov r9, r8
    r9 = v20460;

    // 0x141797dea: mov rbx, qword ptr [rbp - 8]
    rbx = v18027;

    // 0x141797e02: sub rdx, rax
    rdx = v20553;

    // 0x141797e1a: mov r10, r12
    r10 = v20330;

    // 0x141797e1d: xor r10, r9
    r10 = v20576;

    // 0x141797e24: mov rcx, r10
    rcx = v20587;

    // 0x141797e2b: mov r14, r10
    r14 = v20587;

    // 0x141797e61: mov r14, r12
    r14 = v20330;

    // 0x141797e64: xor r14, rdi
    r14 = v20662;

    // 0x141797e6b: mov rcx, r14
    rcx = v20673;

    // 0x141797e72: mov r10, r14
    r10 = v20673;

    // 0x141797e8c: sub r10, rsi
    r10 = v20722;

    // 0x141797e8f: sub r10, r13
    r10 = v20729;

    // 0x141797e92: sub r10, rdx
    r10 = v20737;

    // 0x141797e9f: mov r15, qword ptr [rbp - 0xa0]
    r15 = v18987;

    // 0x141797ea6: mov r11, r15
    r11 = v20755;

    // 0x141797ea9: xor r11, r9
    r11 = v20753;

    // 0x141797eb0: mov rcx, r11
    rcx = v20766;

    // 0x141797eb7: mov rdi, r11
    rdi = v20766;

    // 0x141797ee8: mov rcx, rdi
    rcx = v20816;

    // 0x141797eeb: sub rcx, rsi
    rcx = v20849;

    // 0x141797eee: sub rcx, r13
    rcx = v20851;

    // 0x141797ef1: sub rcx, rdx
    rcx = v20859;

    // 0x141797ef4: sub rcx, r8
    rcx = v20867;

    // 0x141797f0e: xor r12, r9
    r12 = v20893;

    // 0x141797f15: mov rcx, r12
    rcx = v20902;

    // 0x141797f1c: mov r14, r12
    r14 = v20902;

    // 0x141797f1f: mov r11, r12
    r11 = v20902;

    // 0x141797f29: mov r10, qword ptr [rbp - 0x10]
    r10 = v19314;

    // 0x141797f2d: mov rcx, qword ptr [rbp - 8]
    rcx = v18027;

    // 0x141797f34: mov r12, qword ptr [rbp - 0x68]
    r12 = v18915;

    // 0x141797f4a: mov rcx, r14
    rcx = v20964;

    // 0x141797f4d: sub rcx, rsi
    rcx = v20982;

    // 0x141797f50: sub rcx, r13
    rcx = v20984;

    // 0x141797f57: mov r11, r10
    r11 = v20937;

    // 0x141797f5e: sub rcx, rdx
    rcx = v20992;

    // 0x141797f61: sub rcx, r8
    rcx = v21017;

    // 0x141797f64: sub rcx, rdi
    rcx = v21025;

    // 0x141797f74: add rax, qword ptr [rbp - 0x98]
    rax = v17941;

    // 0x141797f7b: add rax, rdx
    rax = v21051;

    // 0x141797f7e: add rax, r8
    rax = v21059;

    // 0x141797f81: add rax, rdi
    rax = v21067;

    // 0x141797f95: add rcx, rsi
    rcx = v21085;

    // 0x141797faa: mov r9, qword ptr [rbp - 0x80]
    r9 = v18149;

    // 0x141797fb2: mov rax, qword ptr [rbp - 0x28]
    rax = v19802;

    // 0x141797fc2: mov r8, qword ptr [rbp - 0x70]
    r8 = v18567;

    // 0x141797fc9: mov r14, qword ptr [rbp - 0x90]
    r14 = v20130;

    // 0x141797fd7: imul rcx, r9
    rcx = v21120;

    // 0x141797fe5: mov rax, rcx
    rax = v21168;

    // 0x141797fff: mov r10, r15
    r10 = v20755;

    // 0x141798002: add rdx, r15
    rdx = v21194;

    // 0x14179800b: mov rsi, qword ptr [rbp - 0x18]
    rsi = v20533;

    // 0x141798013: add rax, rdx
    rax = v21180;

    // 0x141798016: sub r9, rdx
    r9 = v21220;

    // 0x141798019: mov rdx, r9
    rdx = v21242;

    // 0x14179801c: or rbx, r11
    rbx = v21004;

    // 0x14179801f: mov rcx, rbx
    rcx = v21252;

    // 0x141798026: or rcx, r12
    rcx = v20946;

    // 0x14179802d: add rdx, rax
    rdx = v21234;

    // 0x14179803e: add rcx, qword ptr [rbp - 0x58]
    rcx = t283;

    // 0x14179804c: mov r15, qword ptr [rbp - 0x78]
    r15 = v17954;

    // 0x141798061: mov rax, r8
    rax = v21139;

    // 0x141798064: or rax, rsi
    rax = v21330;

    // 0x141798067: or rax, rbx
    rax = v21332;

    // 0x14179806a: mov rsi, r14
    rsi = v21148;

    // 0x14179806d: mov rdx, qword ptr [rbp - 0x20]
    rdx = v19824;

    // 0x141798071: or rsi, rdx
    rsi = v21346;

    // 0x141798074: or rsi, r12
    rsi = v21350;

    // 0x14179807b: or rsi, rax
    rsi = v21357;

    // 0x141798082: imul rcx, rsi
    rcx = v21304;

    // 0x141798086: add rdi, rcx
    rdi = t284;

    // 0x14179808d: mov rcx, rdx
    rcx = v21348;

    // 0x141798090: mov rdi, qword ptr [rbp - 0x60]
    rdi = v18175;

    // 0x1417980a6: add rdx, rdi
    rdx = v21418;

    // 0x1417980a9: mov rsi, r10
    rsi = v21202;

    // 0x1417980ac: sub rsi, rdi
    rsi = v21438;

    // 0x1417980bd: add rsi, r9
    rsi = v21450;

    // 0x1417980c4: add rdx, rsi
    rdx = v21462;

    // 0x1417980c7: sub r9, rsi
    r9 = v21450;

    // 0x1417980ca: or rax, r12
    rax = v21339;

    // 0x1417980d1: add r9, rdx
    r9 = v21466;

    // 0x1417980e6: mov rdi, r10
    rdi = v21202;

    // 0x1417980fb: mov r8, r10
    r8 = v21202;

    // 0x14179813a: mov rdx, r15
    rdx = v21314;

    // 0x14179815a: mov rax, rdx
    rax = v21634;

    // 0x1417981bf: mov r15, qword ptr [rbp - 0x78]
    r15 = v17954;

    // 0x1417981c3: mov rax, r15
    rax = v21870;

    // 0x1417981da: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v19457;

    // 0x1417981e1: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v19672;

    // 0x1417981f1: mov r12, qword ptr [rbp - 0xd8]
    r12 = v17822;

    // 0x1417981f8: mov r8, qword ptr [rbp - 0x38]
    r8 = v21097;

    // 0x141798200: mov rdx, qword ptr [rbp - 0x80]
    rdx = v21283;

    // 0x141798209: mov rdx, qword ptr [rbp - 0x28]
    rdx = v21397;

    // 0x141798246: or rax, rdx
    rax = v22038;

    // 0x141798265: add rdx, qword ptr [rbp - 0xe0]
    rdx = t285;

    // 0x14179826c: imul rdx, qword ptr [rbp - 0x58]
    rdx = v22071;

    // 0x141798271: add rdx, rcx
    rdx = t286;

    // 0x14179827c: mov rax, qword ptr [rbp - 0xb0]
    rax = v18587;

    // 0x14179828b: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v17997;

    // 0x141798292: or rcx, rax
    rcx = v22115;

    // 0x141798295: mov r10, qword ptr [rbp - 0x68]
    r10 = v20946;

    // 0x141798299: or rcx, r10
    rcx = v22117;

    // 0x14179829c: or rcx, qword ptr [rbp - 0x30]
    rcx = v22126;

    // 0x1417982a0: mov rax, qword ptr [rbp - 0xf0]
    rax = v18188;

    // 0x1417982a7: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v18214;

    // 0x1417982ae: sub rdx, rax
    rdx = t287;

    // 0x1417982b1: imul rcx, rdx
    rcx = v22144;

    // 0x1417982b5: add rcx, rax
    rcx = t288;

    // 0x1417982d6: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v20199;

    // 0x1417982dd: sub rdx, rcx
    rdx = v22189;

    // 0x1417982ed: imul rax, qword ptr [rbp - 0x90]
    rax = v22201;

    // 0x1417982f5: add rax, rcx
    rax = v22209;

    // 0x1417982f8: mov rdx, qword ptr [rbp - 0x48]
    rdx = v20288;

    // 0x141798311: mov rdx, qword ptr [rbp - 0x40]
    rdx = v20816;

    // 0x141798318: sub rdx, rcx
    rdx = v22247;

    // 0x14179831b: mov rsi, rdx
    rsi = v22255;

    // 0x14179832b: mov rdi, qword ptr [rbp - 0x10]
    rdi = v20937;

    // 0x141798333: mov rsi, qword ptr [rbp - 8]
    rsi = v20964;

    // 0x14179833a: sub rsi, rcx
    rsi = v22283;

    // 0x14179833d: sub rsi, rdx
    rsi = v22291;

    // 0x141798340: mov r9, rsi
    r9 = v22299;

    // 0x141798357: add rax, rcx
    rax = v22319;

    // 0x14179835a: add rax, rdx
    rax = v22327;

    // 0x14179836e: add rcx, rsi
    rcx = v22345;

    // 0x141798383: mov rdx, qword ptr [rbp - 0x50]
    rdx = v21150;

    // 0x141798387: imul rax, rdx
    rax = v22376;

    // 0x14179838b: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v20704;

    // 0x141798392: or rsi, qword ptr [rbp - 0x18]
    rsi = v20533;

    // 0x1417983a0: imul rcx, rdx
    rcx = v22393;

    // 0x1417983b5: sub rcx, rdx
    rcx = v22395;

    // 0x1417983c9: sub rcx, rsi
    rcx = v22413;

    // 0x1417983e0: add rax, rdx
    rax = v22457;

    // 0x1417983e3: add rax, rsi
    rax = v22465;

    // 0x1417983e6: add rax, rdi
    rax = v22473;

    // 0x141798400: pop rbp
    rbp = v17186;

    // 0x1409d5bef: mov rbp, rsp
    rbp = v22520;

    // 0x1409d5bf2: sub rsp, 0x200
    rsp = 0x7fff001fec30;

    // 0x1409d5bf9: mov rax, qword ptr [r12 + 0x88]
    rax = v21964;

    // 0x1409d5c12: imul rcx, rax
    rcx = t289;

    // 0x1409d5c16: mov r11, rcx
    r11 = v22557;

    // 0x1409d5c2a: mov rcx, rax
    rcx = v22542;

    // 0x1409d5c2d: imul rcx, rdx
    rcx = t290;

    // 0x1409d5c3c: add rcx, r9
    rcx = t291;

    // 0x1409d5c3f: mov r14, qword ptr [r12 + 0x198]
    r14 = v22357;

    // 0x1409d5c71: imul rcx, rsi
    rcx = v22595;

    // 0x1409d5caf: mov rax, rsi
    rax = v22711;

    // 0x1409d5cb6: mov rsi, qword ptr [r12 + 0xa8]
    rsi = v17464;

    // 0x1409d5cc1: mov rdx, r9
    rdx = v22728;

    // 0x1409d5ce3: add rdi, r8
    rdi = v22771;

    // 0x1409d5d14: mov r8, rax
    r8 = v22835;

    // 0x1409d5d1e: mov rax, qword ptr [r12]
    rax = v21938;

    // 0x1409d5d29: mov rax, qword ptr [r12 + 8]
    rax = v21951;

    // 0x1409d5d35: mov rax, qword ptr [r12 + 0x30]
    rax = v17104;

    // 0x1409d5d41: mov rax, qword ptr [r12 + 0x48]
    rax = v17195;

    // 0x1409d5d4d: mov rax, qword ptr [r12 + 0x50]
    rax = v17201;

    // 0x1409d5d56: mov rax, qword ptr [r12 + 0xc0]
    rax = v17539;

    // 0x1409d5d83: mov rax, qword ptr [r12 + 0xe8]
    rax = v17128;

    // 0x1409d5d92: mov rax, qword ptr [r12 + 0xf0]
    rax = v21493;

    // 0x1409d5da1: mov rax, qword ptr [r12 + 0xf8]
    rax = v17198;

    // 0x1409d5db0: mov rax, qword ptr [r12 + 0x120]
    rax = v17186;

    // 0x1409d5dbf: mov rax, qword ptr [r12 + 0x150]
    rax = v17552;

    // 0x1409d5dce: mov rax, qword ptr [r12 + 0x158]
    rax = v22083;

    // 0x1409d5df8: mov rax, qword ptr [r12 + 0x170]
    rax = v22156;

    // 0x1409d5e07: mov r13, qword ptr [rcx + r11]
    r13 = 0x0;

    // 0x1409d5e10: movq xmm1, r8
    zmm1 = 0x0;

    // 0x1409d5e35: mov rdi, r9
    rdi = v22728;

    // 0x1409d5e4f: add rcx, r8
    rcx = v23139;

    // 0x1409d5e6e: mov rdi, r9
    rdi = v22728;

    // 0x1409d5e88: add rcx, r8
    rcx = v23209;

    // 0x1409d5ea7: mov rdi, r9
    rdi = v22728;

    // 0x1409d5ec1: add rcx, r8
    rcx = v23279;

    // 0x1409d5eee: mov rcx, r9
    rcx = v22728;

    // 0x1409d5f0c: add r15, rdi
    r15 = v23354;

    // 0x1409d5f37: mov r8, r13
    r8 = v23077;

    // 0x1409d5f3a: xor r8, rdi
    r8 = v23411;

    // 0x1409d5f41: mov rcx, r8
    rcx = v23422;

    // 0x1409d5f4f: mov r12, r8
    r12 = v23422;

    // 0x1409d5f66: mov rbx, r13
    rbx = v23077;

    // 0x1409d5f69: xor rbx, r8
    rbx = v23469;

    // 0x1409d5f70: mov rcx, rbx
    rcx = v23480;

    // 0x1409d5f77: mov rax, rbx
    rax = v23480;

    // 0x1409d5fa3: mov r8, rcx
    r8 = v23535;

    // 0x1409d5fba: mov rdi, rax
    rdi = v23520;

    // 0x1409d5fe0: mov rdx, r13
    rdx = v23077;

    // 0x1409d5fe3: xor rdx, r12
    rdx = v23604;

    // 0x1409d5fea: mov rcx, rdx
    rcx = v23615;

    // 0x1409d5ff1: mov rax, rdx
    rax = v23615;

    // 0x1409d6033: or rcx, rsi
    rcx = v23584;

    // 0x1409d6036: sete r15b
    r15 = 0x1;

    // 0x1409d6044: mov rdx, r13
    rdx = v23077;

    // 0x1409d6047: xor rdx, rax
    rdx = v23731;

    // 0x1409d604e: mov rcx, rdx
    rcx = v23742;

    // 0x1409d6055: mov r12, rdx
    r12 = v23742;

    // 0x1409d6098: imul rax, rcx
    rax = v23841;

    // 0x1409d60a6: mov rdi, qword ptr [rbp - 0x40]
    rdi = v22603;

    // 0x1409d60c0: mov rcx, qword ptr [rbp - 0x28]
    rcx = v22638;

    // 0x1409d60c4: imul rdx, rcx
    rdx = v23876;

    // 0x1409d60d1: mov rsi, qword ptr [rbp - 0x18]
    rsi = v22726;

    // 0x1409d60de: mov r12, qword ptr [rbp - 0x38]
    r12 = v22711;

    // 0x1409d60e2: imul r14, r12
    r14 = 0x0;

    // 0x1409d60e6: add rbx, r14
    rbx = v23932;

    // 0x1409d60f0: sub r11, r13
    r11 = v23403;

    // 0x1409d60f7: add r11, r13
    r11 = v23077;

    // 0x1409d6115: mov rcx, r9
    rcx = v22728;

    // 0x1409d612c: mov r11, rsi
    r11 = v23914;

    // 0x1409d6132: add rax, rdx
    rax = v24033;

    // 0x1409d613f: movdqu xmm0, xmmword ptr [rcx + rax]
    zmm0 = 0x0;

    // 0x1409d6151: mov rcx, r9
    rcx = v22728;

    // 0x1409d616b: add rax, rdx
    rax = v24086;

    // 0x1409d6190: mov rcx, r9
    rcx = v22728;

    // 0x1409d61aa: add rax, rdx
    rax = v24150;

    // 0x1409d61cf: mov rax, r9
    rax = v22728;

    // 0x1409d61e9: add rcx, rdx
    rcx = v24214;

    // 0x1409d61f6: mov rdx, qword ptr [rbp - 0x48]
    rdx = v23025;

    // 0x1409d61fa: imul rdx, rax
    rdx = t292;

    // 0x1409d6208: add rdx, qword ptr [rax + rcx]
    rdx = v24234;

    // 0x1409d6220: mov rcx, r9
    rcx = v22728;

    // 0x1409d623a: add rax, rdx
    rax = v24292;

    // 0x1409d6247: mov rdx, qword ptr [rbp - 0x30]
    rdx = v22578;

    // 0x1409d624b: add rdx, qword ptr [rcx + rax]
    rdx = v24310;

    // 0x1409d6260: mov rcx, r9
    rcx = v22728;

    // 0x1409d627a: add rax, rdx
    rax = v24364;

    // 0x1409d629f: sub r9, rax
    r9 = 0x2da8f5a37e1ff2df;

    // 0x1409d62b6: add rax, rcx
    rax = v24426;

    // 0x1409d62c3: mov rax, qword ptr [rcx + rax]
    rax = 0x0;

    // 0x1409d62ce: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v22921;

    // 0x1409d62d5: mov r8, rsi
    r8 = v24457;

    // 0x1409d62d8: lea r10, [rbp - 0x130]
    r10 = 0x7fff001fed00;

    // 0x1409d62df: sub r8, r10
    r8 = 0xffff80023fe050c3;

    // 0x1409d62ef: add rcx, r8
    rcx = 0xda98f6f510e4d82;

    // 0x1409d62fc: add rdx, rcx
    rdx = 0xb12583823c07e4ec;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t293;
    *(uint8_t*)0x7fff001fee4e = t294;
    *(uint8_t*)0x7fff001fee4d = t295;
    *(uint8_t*)0x7fff001fee4c = t296;
    *(uint8_t*)0x7fff001fee4b = t297;
    *(uint8_t*)0x7fff001fee4a = t298;
    *(uint8_t*)0x7fff001fee49 = t299;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t300;
    *(uint8_t*)0x7fff001fee76 = t301;
    *(uint8_t*)0x7fff001fee75 = t302;
    *(uint8_t*)0x7fff001fee74 = t303;
    *(uint8_t*)0x7fff001fee73 = t304;
    *(uint8_t*)0x7fff001fee72 = t305;
    *(uint8_t*)0x7fff001fee71 = t306;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t307;
    *(uint8_t*)0x7fff001fee96 = t308;
    *(uint8_t*)0x7fff001fee95 = t309;
    *(uint8_t*)0x7fff001fee94 = t310;
    *(uint8_t*)0x7fff001fee93 = t311;
    *(uint8_t*)0x7fff001fee92 = t312;
    *(uint8_t*)0x7fff001fee91 = t313;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t314;
    *(uint8_t*)0x7fff001feece = t315;
    *(uint8_t*)0x7fff001feecd = t316;
    *(uint8_t*)0x7fff001feecc = t317;
    *(uint8_t*)0x7fff001feecb = t318;
    *(uint8_t*)0x7fff001feeca = t319;
    *(uint8_t*)0x7fff001feec9 = t320;
    *(uint64_t*)0x7fff001feec8 = v2058;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint64_t*)0x7fff001feed0 = v2267;

    // 0x14038d0b8: push rax
    *(uint64_t*)0x7fff001fee30 = v2281;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint64_t*)0x7fff001feee8 = v2315;

    // 0x14038d171: push rax
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t321;
    *(uint8_t*)0x7fff001fee26 = t322;
    *(uint8_t*)0x7fff001fee25 = t323;
    *(uint8_t*)0x7fff001fee24 = t324;
    *(uint8_t*)0x7fff001fee23 = t325;
    *(uint8_t*)0x7fff001fee22 = t326;
    *(uint8_t*)0x7fff001fee21 = t327;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t328;
    *(uint8_t*)0x7fff001fef2e = t329;
    *(uint8_t*)0x7fff001fef2d = t330;
    *(uint8_t*)0x7fff001fef2c = t331;
    *(uint8_t*)0x7fff001fef2b = t332;
    *(uint8_t*)0x7fff001fef2a = t333;
    *(uint8_t*)0x7fff001fef29 = t334;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t335;
    *(uint8_t*)0x7fff001fef3e = t336;
    *(uint8_t*)0x7fff001fef3d = t337;
    *(uint8_t*)0x7fff001fef3c = t338;
    *(uint8_t*)0x7fff001fef3b = t339;
    *(uint8_t*)0x7fff001fef3a = t340;
    *(uint8_t*)0x7fff001fef39 = t341;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t342;
    *(uint8_t*)0x7fff001fef46 = t343;
    *(uint8_t*)0x7fff001fef45 = t344;
    *(uint8_t*)0x7fff001fef44 = t345;
    *(uint8_t*)0x7fff001fef43 = t346;
    *(uint8_t*)0x7fff001fef42 = t347;
    *(uint8_t*)0x7fff001fef41 = t348;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t349;
    *(uint8_t*)0x7fff001fef66 = t350;
    *(uint8_t*)0x7fff001fef65 = t351;
    *(uint8_t*)0x7fff001fef64 = t352;
    *(uint8_t*)0x7fff001fef63 = t353;
    *(uint8_t*)0x7fff001fef62 = t354;
    *(uint8_t*)0x7fff001fef61 = t355;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t356;
    *(uint8_t*)0x7fff001fef96 = t357;
    *(uint8_t*)0x7fff001fef95 = t358;
    *(uint8_t*)0x7fff001fef94 = t359;
    *(uint8_t*)0x7fff001fef93 = t360;
    *(uint8_t*)0x7fff001fef92 = t361;
    *(uint8_t*)0x7fff001fef91 = t362;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t363;
    *(uint8_t*)0x7fff001fef9e = t364;
    *(uint8_t*)0x7fff001fef9d = t365;
    *(uint8_t*)0x7fff001fef9c = t366;
    *(uint8_t*)0x7fff001fef9b = t367;
    *(uint8_t*)0x7fff001fef9a = t368;
    *(uint8_t*)0x7fff001fef99 = t369;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t370;
    *(uint8_t*)0x7fff001fefb6 = t371;
    *(uint8_t*)0x7fff001fefb5 = t372;
    *(uint8_t*)0x7fff001fefb4 = t373;
    *(uint8_t*)0x7fff001fefb3 = t374;
    *(uint8_t*)0x7fff001fefb2 = t375;
    *(uint8_t*)0x7fff001fefb1 = t376;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x1403a978d: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1401a9955: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1401a9966: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14198dcc8: push rbp
    *(uint8_t*)0x7fff001fee37 = t349;
    *(uint8_t*)0x7fff001fee36 = t350;
    *(uint8_t*)0x7fff001fee35 = t351;
    *(uint8_t*)0x7fff001fee34 = t352;
    *(uint8_t*)0x7fff001fee33 = t353;
    *(uint8_t*)0x7fff001fee32 = t354;
    *(uint8_t*)0x7fff001fee31 = t355;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14198dcde: mov qword ptr [rbp - 0xd8], r8
    *(uint8_t*)0x7fff001fed5f = t377;
    *(uint8_t*)0x7fff001fed5e = t378;
    *(uint8_t*)0x7fff001fed5d = t379;
    *(uint8_t*)0x7fff001fed5c = t380;
    *(uint8_t*)0x7fff001fed5b = t381;
    *(uint8_t*)0x7fff001fed5a = t382;
    *(uint8_t*)0x7fff001fed59 = t383;
    *(uint64_t*)0x7fff001fed58 = v2794;

    // 0x14198dd01: cmp r12, rax
    *(bytes<0>*)<sym> = 0xe786c1b9d5c66f21;

    // 0x14198dd07: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v2828;

    // 0x14198dd18: cmp r12, rax
    *(bytes<0>*)<sym> = 0xe786c1b9d5c66f22;

    // 0x14198dd3d: mov qword ptr [rbp - 0x190], rdi
    *(uint64_t*)0x7fff001feca0 = v2878;

    // 0x14198dd53: mov qword ptr [rbp - 0x198], rsi
    *(uint64_t*)0x7fff001fec98 = v2905;

    // 0x14198dd5e: mov qword ptr [rbp - 0x1a0], rax
    *(uint64_t*)0x7fff001fec90 = v2924;

    // 0x14198dd84: mov qword ptr [rbp - 0x150], r9
    *(uint64_t*)0x7fff001fece0 = v2792;

    // 0x14198dd92: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = t384;
    *(uint8_t*)0x7fff001fed9e = t385;
    *(uint8_t*)0x7fff001fed9d = t386;
    *(uint8_t*)0x7fff001fed9c = t387;
    *(uint8_t*)0x7fff001fed9b = t388;
    *(uint8_t*)0x7fff001fed9a = t389;
    *(uint8_t*)0x7fff001fed99 = t390;
    *(uint64_t*)0x7fff001fed98 = v2970;

    // 0x14198dda0: mov qword ptr [rbp - 0x188], rax
    *(uint8_t*)0x7fff001fecaf = t391;
    *(uint8_t*)0x7fff001fecae = t392;
    *(uint8_t*)0x7fff001fecad = t393;
    *(uint8_t*)0x7fff001fecac = t394;
    *(uint8_t*)0x7fff001fecab = t395;
    *(uint8_t*)0x7fff001fecaa = t396;
    *(uint8_t*)0x7fff001feca9 = t397;
    *(uint64_t*)0x7fff001feca8 = v2989;

    // 0x14198ddaa: mov qword ptr [rbp - 0xe0], rax
    *(uint64_t*)0x7fff001fed50 = v3008;

    // 0x14198ddb5: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t398;
    *(uint8_t*)0x7fff001fedbe = t399;
    *(uint8_t*)0x7fff001fedbd = t400;
    *(uint8_t*)0x7fff001fedbc = t401;
    *(uint8_t*)0x7fff001fedbb = t402;
    *(uint8_t*)0x7fff001fedba = t403;
    *(uint8_t*)0x7fff001fedb9 = t404;
    *(uint64_t*)0x7fff001fedb8 = v3021;

    // 0x14198ddbd: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v3034;

    // 0x14198ddc5: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t405;
    *(uint8_t*)0x7fff001fedb6 = t406;
    *(uint8_t*)0x7fff001fedb5 = t407;
    *(uint8_t*)0x7fff001fedb4 = t408;
    *(uint8_t*)0x7fff001fedb3 = t409;
    *(uint8_t*)0x7fff001fedb2 = t410;
    *(uint8_t*)0x7fff001fedb1 = t411;
    *(uint64_t*)0x7fff001fedb0 = v3047;

    // 0x14198ddd7: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v3062;

    // 0x14198dde9: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = t412;
    *(uint8_t*)0x7fff001fed6e = t413;
    *(uint8_t*)0x7fff001fed6d = t414;
    *(uint8_t*)0x7fff001fed6c = t415;
    *(uint8_t*)0x7fff001fed6b = t416;
    *(uint8_t*)0x7fff001fed6a = t417;
    *(uint8_t*)0x7fff001fed69 = t418;
    *(uint64_t*)0x7fff001fed68 = v3077;

    // 0x14198ddf7: mov qword ptr [rbp - 0xc0], rax
    *(uint64_t*)0x7fff001fed70 = v3090;

    // 0x14198de05: mov qword ptr [rbp - 0x180], rsi
    *(uint64_t*)0x7fff001fecb0 = v3103;

    // 0x14198de13: mov qword ptr [rbp - 0x178], rsi
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v3116;

    // 0x14198de21: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = t419;
    *(uint8_t*)0x7fff001fed7e = t420;
    *(uint8_t*)0x7fff001fed7d = t421;
    *(uint8_t*)0x7fff001fed7c = t422;
    *(uint8_t*)0x7fff001fed7b = t423;
    *(uint8_t*)0x7fff001fed7a = t424;
    *(uint8_t*)0x7fff001fed79 = t425;
    *(uint64_t*)0x7fff001fed78 = v3129;

    // 0x14198de9d: mov qword ptr [rbp - 0x20], r11
    *(uint8_t*)0x7fff001fee17 = t426;
    *(uint8_t*)0x7fff001fee16 = t427;
    *(uint8_t*)0x7fff001fee15 = t428;
    *(uint8_t*)0x7fff001fee14 = t429;
    *(uint8_t*)0x7fff001fee13 = t430;
    *(uint8_t*)0x7fff001fee12 = t431;
    *(uint8_t*)0x7fff001fee11 = t432;
    *(uint64_t*)0x7fff001fee10 = v2807;

    // 0x14198dee8: mov dword ptr [rcx + rbx], edx
    *(uint32_t*)0x30 = 0x0;

    // 0x14198deff: movdqu xmmword ptr [rcx + r15], xmm0
    *(uint8_t*)0xf = 0x0;
    *(uint8_t*)0xe = 0x0;
    *(uint8_t*)0xd = 0x0;
    *(uint8_t*)0xc = 0x0;
    *(uint8_t*)0xb = 0x0;
    *(uint8_t*)0xa = 0x0;
    *(uint8_t*)0x9 = 0x0;
    *(uint8_t*)0x8 = 0x0;
    *(uint8_t*)0x7 = 0x0;
    *(uint8_t*)0x6 = 0x0;
    *(uint8_t*)0x5 = 0x0;
    *(uint8_t*)0x4 = 0x0;
    *(uint8_t*)0x3 = 0x0;
    *(uint8_t*)0x2 = 0x0;
    *(uint8_t*)0x1 = 0x0;
    *(uint128_t*)0x0 = 0x0;

    // 0x14198df0f: movdqu xmmword ptr [rsi + rdi], xmm0
    *(uint8_t*)0x1f = 0x0;
    *(uint8_t*)0x1e = 0x0;
    *(uint8_t*)0x1d = 0x0;
    *(uint8_t*)0x1c = 0x0;
    *(uint8_t*)0x1b = 0x0;
    *(uint8_t*)0x1a = 0x0;
    *(uint8_t*)0x19 = 0x0;
    *(uint8_t*)0x18 = 0x0;
    *(uint8_t*)0x17 = 0x0;
    *(uint8_t*)0x16 = 0x0;
    *(uint8_t*)0x15 = 0x0;
    *(uint8_t*)0x14 = 0x0;
    *(uint8_t*)0x13 = 0x0;
    *(uint8_t*)0x12 = 0x0;
    *(uint8_t*)0x11 = 0x0;
    *(uint128_t*)0x10 = 0x0;

    // 0x14198df1e: movdqu xmmword ptr [r8 + r9], xmm0
    *(uint8_t*)0x2f = 0x0;
    *(uint8_t*)0x2e = 0x0;
    *(uint8_t*)0x2d = 0x0;
    *(uint8_t*)0x2c = 0x0;
    *(uint8_t*)0x2b = 0x0;
    *(uint8_t*)0x2a = 0x0;
    *(uint8_t*)0x29 = 0x0;
    *(uint8_t*)0x28 = 0x0;
    *(uint8_t*)0x27 = 0x0;
    *(uint8_t*)0x26 = 0x0;
    *(uint8_t*)0x25 = 0x0;
    *(uint8_t*)0x24 = 0x0;
    *(uint8_t*)0x23 = 0x0;
    *(uint8_t*)0x22 = 0x0;
    *(uint8_t*)0x21 = 0x0;
    *(uint128_t*)0x20 = 0x0;

    // 0x14198df2e: movdqu xmmword ptr [r10 + r11], xmm0
    *(uint8_t*)0x3f = 0x0;
    *(uint8_t*)0x3e = 0x0;
    *(uint8_t*)0x3d = 0x0;
    *(uint8_t*)0x3c = 0x0;
    *(uint8_t*)0x3b = 0x0;
    *(uint8_t*)0x3a = 0x0;
    *(uint8_t*)0x39 = 0x0;
    *(uint8_t*)0x38 = 0x0;
    *(uint8_t*)0x37 = 0x0;
    *(uint8_t*)0x36 = 0x0;
    *(uint8_t*)0x35 = 0x0;
    *(uint8_t*)0x34 = 0x0;
    *(uint8_t*)0x33 = 0x0;
    *(uint8_t*)0x32 = 0x0;
    *(uint8_t*)0x31 = 0x0;
    *(uint128_t*)0x30 = 0x0;

    // 0x14198df68: movdqu xmmword ptr [rsi + rcx], xmm0
    *(uint8_t*)0x4f = 0x0;
    *(uint8_t*)0x4e = 0x0;
    *(uint8_t*)0x4d = 0x0;
    *(uint8_t*)0x4c = 0x0;
    *(uint8_t*)0x4b = 0x0;
    *(uint8_t*)0x4a = 0x0;
    *(uint8_t*)0x49 = 0x0;
    *(uint8_t*)0x48 = 0x0;
    *(uint8_t*)0x47 = 0x0;
    *(uint8_t*)0x46 = 0x0;
    *(uint8_t*)0x45 = 0x0;
    *(uint8_t*)0x44 = 0x0;
    *(uint8_t*)0x43 = 0x0;
    *(uint8_t*)0x42 = 0x0;
    *(uint8_t*)0x41 = 0x0;
    *(uint128_t*)0x40 = 0x0;

    // 0x14198dfe8: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t433;
    *(uint8_t*)0x7fff001fee1e = t434;
    *(uint8_t*)0x7fff001fee1d = t435;
    *(uint8_t*)0x7fff001fee1c = t436;
    *(uint8_t*)0x7fff001fee1b = t437;
    *(uint8_t*)0x7fff001fee1a = t438;
    *(uint8_t*)0x7fff001fee19 = t439;
    *(uint64_t*)0x7fff001fee18 = v3714;

    // 0x14198dfff: mov qword ptr [rbp - 0xd0], r14
    *(uint64_t*)0x7fff001fed60 = v3075;

    // 0x14198e026: mov dword ptr [rbp - 0x50], eax
    *(uint32_t*)0x7fff001fede0 = 0x53050000;

    // 0x14198e033: cmp r12, rdx
    *(bytes<0>*)<sym> = 0xd07b633a81a7f731;

    // 0x14198e046: cmp r12, rdx
    *(bytes<0>*)<sym> = 0xd07b633a81a7f732;

    // 0x14198e061: mov qword ptr [rbp - 0x40], r8
    *(uint64_t*)0x7fff001fedf0 = v3863;

    // 0x14198e095: mov qword ptr [rbp - 0x70], r15
    *(uint8_t*)0x7fff001fedc7 = t440;
    *(uint8_t*)0x7fff001fedc6 = t441;
    *(uint8_t*)0x7fff001fedc5 = t442;
    *(uint8_t*)0x7fff001fedc4 = t443;
    *(uint8_t*)0x7fff001fedc3 = t444;
    *(uint8_t*)0x7fff001fedc2 = t445;
    *(uint8_t*)0x7fff001fedc1 = t446;
    *(uint64_t*)0x7fff001fedc0 = v3060;

    // 0x14198e0ad: mov qword ptr [rbp - 0xb0], r13
    *(uint64_t*)0x7fff001fed80 = v2858;

    // 0x14198e0c6: cmp rax, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14198e0c9: adc r8d, r15d
    *(bytes<0>*)<sym> = t447;

    // 0x14198e0d6: movdqu xmmword ptr [rsi + rcx], xmm0
    *(uint8_t*)0x5f = 0x0;
    *(uint8_t*)0x5e = 0x0;
    *(uint8_t*)0x5d = 0x0;
    *(uint8_t*)0x5c = 0x0;
    *(uint8_t*)0x5b = 0x0;
    *(uint8_t*)0x5a = 0x0;
    *(uint8_t*)0x59 = 0x0;
    *(uint8_t*)0x58 = 0x0;
    *(uint8_t*)0x57 = 0x0;
    *(uint8_t*)0x56 = 0x0;
    *(uint8_t*)0x55 = 0x0;
    *(uint8_t*)0x54 = 0x0;
    *(uint8_t*)0x53 = 0x0;
    *(uint8_t*)0x52 = 0x0;
    *(uint8_t*)0x51 = 0x0;
    *(uint128_t*)0x50 = 0x0;

    // 0x14198e101: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x8ab18946d2e3bf96;

    // 0x14198e163: mov qword ptr [rbp - 0xa8], rbx
    *(uint64_t*)0x7fff001fed88 = v3849;

    // 0x14198e171: mov qword ptr [rbp - 0x170], r15
    *(uint64_t*)0x7fff001fecc0 = v4207;

    // 0x14198e195: mov qword ptr [rbp - 0x88], r12
    *(uint64_t*)0x7fff001feda8 = v2809;

    // 0x14198e19f: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v4259;

    // 0x14198e1ef: mov qword ptr [rbp - 0x160], rax
    *(uint64_t*)0x7fff001fecd0 = v4332;

    // 0x14198e1f9: mov qword ptr [rbp - 0x90], rdi
    *(uint64_t*)0x7fff001feda0 = v4089;

    // 0x14198e204: mov qword ptr [rbp - 0x158], r8
    *(uint64_t*)0x7fff001fecd8 = v4370;

    // 0x14198e20f: mov qword ptr [rbp - 0x168], r9
    *(uint64_t*)0x7fff001fecc8 = v4385;

    // 0x14198e21a: mov qword ptr [rbp - 0x38], r14
    *(uint64_t*)0x7fff001fedf8 = v4400;

    // 0x14198e241: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v4441;

    // 0x14198e293: cmp esi, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14198e29c: cmp r8d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14198e2be: mov qword ptr [rbp - 0x10], r12
    *(uint64_t*)0x7fff001fee20 = v4537;

    // 0x14198e2e3: cmp edx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14198e2ea: test ecx, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14198e2fe: cmp edi, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14198e30e: movdqu xmmword ptr [rdx + r10], xmm0
    *(uint8_t*)0x6f = 0x0;
    *(uint8_t*)0x6e = 0x0;
    *(uint8_t*)0x6d = 0x0;
    *(uint8_t*)0x6c = 0x0;
    *(uint8_t*)0x6b = 0x0;
    *(uint8_t*)0x6a = 0x0;
    *(uint8_t*)0x69 = 0x0;
    *(uint8_t*)0x68 = 0x0;
    *(uint8_t*)0x67 = 0x0;
    *(uint8_t*)0x66 = 0x0;
    *(uint8_t*)0x65 = 0x0;
    *(uint8_t*)0x64 = 0x0;
    *(uint8_t*)0x63 = 0x0;
    *(uint8_t*)0x62 = 0x0;
    *(uint8_t*)0x61 = 0x0;
    *(uint128_t*)0x60 = 0x0;

    // 0x14198e31c: test eax, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14198e373: test ecx, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14198e383: cmp edx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14198e38d: cmp r9d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14198e3b5: mov qword ptr [rbp - 0x140], r15
    *(uint64_t*)0x7fff001fecf0 = v5032;

    // 0x14198e422: mov qword ptr [rbp - 0x148], r8
    *(uint64_t*)0x7fff001fece8 = v5146;

    // 0x14198e523: mov word ptr [rcx + r10], bx
    *(uint8_t*)0x71 = 0x0;
    *(uint8_t*)0x70 = 0x0;
    *(uint16_t*)0x70 = 0x0;

    // 0x14198e53c: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x466fe3d2918124d4;

    // 0x14198e5cc: mov qword ptr [rbp - 0x130], rdx
    *(uint64_t*)0x7fff001fed00 = v5611;

    // 0x14198e5e6: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v5644;

    // 0x14198e5ff: cmp r9, rcx
    *(bytes<0>*)<sym> = t448;

    // 0x14198e606: mov qword ptr [rbp - 0x68], rsi
    *(uint64_t*)0x7fff001fedc8 = v5692;

    // 0x14198e610: mov qword ptr [rbp - 0x128], rdx
    *(uint64_t*)0x7fff001fed08 = v5705;

    // 0x14198e652: cmp rdi, rcx
    *(bytes<0>*)<sym> = t449;

    // 0x14198e658: mov qword ptr [rbp - 0x108], rdx
    *(uint64_t*)0x7fff001fed28 = v5795;

    // 0x14198e663: mov byte ptr [rbp - 1], r14b
    *(uint8_t*)0x7fff001fee2f = t450;
    *(uint8_t*)0x7fff001fee2f = t450;

    // 0x14198e696: mov edx, r9d
    *(bytes<0>*)<sym> = t451;

    // 0x14198e6b1: cmp rdi, rcx
    *(bytes<0>*)<sym> = t452;

    // 0x14198e6b8: mov qword ptr [rbp - 0x100], r8
    *(uint64_t*)0x7fff001fed30 = v5915;

    // 0x14198e6c3: mov r8d, esi
    *(bytes<0>*)<sym> = t453;

    // 0x14198e6c6: mov dword ptr [rbp - 0x9c], esi
    *(uint8_t*)0x7fff001fed94 = t454;
    *(uint32_t*)0x7fff001fed94 = t453;

    // 0x14198e6fb: mov qword ptr [rbp - 0x138], r9
    *(uint8_t*)0x7fff001fecff = t455;
    *(uint8_t*)0x7fff001fecfe = t456;
    *(uint8_t*)0x7fff001fecfd = t457;
    *(uint8_t*)0x7fff001fecfc = t458;
    *(uint8_t*)0x7fff001fecfb = t459;
    *(uint8_t*)0x7fff001fecfa = t460;
    *(uint8_t*)0x7fff001fecf9 = t461;
    *(uint64_t*)0x7fff001fecf8 = v5991;

    // 0x14198e7cf: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v6230;

    // 0x14198e7da: mov qword ptr [rbp - 0xf0], rsi
    *(uint64_t*)0x7fff001fed40 = v6250;

    // 0x14198e7f5: mov qword ptr [rbp - 0xe8], r13
    *(uint64_t*)0x7fff001fed48 = v5642;

    // 0x14198e800: mov qword ptr [rbp - 0x60], r15
    *(uint64_t*)0x7fff001fedd0 = v6276;

    // 0x14198e814: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v6314;

    // 0x14198e81f: mov qword ptr [rbp - 0x120], r9
    *(uint8_t*)0x7fff001fed17 = t462;
    *(uint8_t*)0x7fff001fed16 = t463;
    *(uint8_t*)0x7fff001fed15 = t464;
    *(uint8_t*)0x7fff001fed14 = t465;
    *(uint8_t*)0x7fff001fed13 = t466;
    *(uint8_t*)0x7fff001fed12 = t467;
    *(uint8_t*)0x7fff001fed11 = t468;
    *(uint64_t*)0x7fff001fed10 = v6331;

    // 0x14198e86d: mov qword ptr [rbp - 0x110], r9
    *(uint8_t*)0x7fff001fed27 = t469;
    *(uint8_t*)0x7fff001fed26 = t470;
    *(uint8_t*)0x7fff001fed25 = t471;
    *(uint8_t*)0x7fff001fed24 = t472;
    *(uint8_t*)0x7fff001fed23 = t473;
    *(uint8_t*)0x7fff001fed22 = t474;
    *(uint8_t*)0x7fff001fed21 = t475;
    *(uint64_t*)0x7fff001fed20 = v6427;

    // 0x14198e8a5: mov qword ptr [rbp - 0x30], r11
    *(uint64_t*)0x7fff001fee00 = v6491;

    // 0x14198e8b6: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = t476;
    *(uint8_t*)0x7fff001fed1e = t477;
    *(uint8_t*)0x7fff001fed1d = t478;
    *(uint8_t*)0x7fff001fed1c = t479;
    *(uint8_t*)0x7fff001fed1b = t480;
    *(uint8_t*)0x7fff001fed1a = t481;
    *(uint8_t*)0x7fff001fed19 = t482;
    *(uint64_t*)0x7fff001fed18 = v6527;

    // 0x14198e9af: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v6819;

    // 0x14198e9f9: cmp r11, rcx
    *(bytes<0>*)<sym> = t483;

    // 0x14198ea7e: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v7055;

    // 0x14198eaa5: mov qword ptr [rbp - 0xf8], rsi
    *(uint64_t*)0x7fff001fed38 = v6939;

    // 0x14198eab3: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v7141;

    // 0x14198eb4d: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v7336;

    // 0x14198eb54: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t484;
    *(uint8_t*)0x7fff001fedb6 = t485;
    *(uint8_t*)0x7fff001fedb5 = t486;
    *(uint8_t*)0x7fff001fedb4 = t487;
    *(uint8_t*)0x7fff001fedb3 = t488;
    *(uint8_t*)0x7fff001fedb2 = t489;
    *(uint8_t*)0x7fff001fedb1 = t490;
    *(uint64_t*)0x7fff001fedb0 = v7360;

    // 0x14198eb5f: mov r13d, esi
    *(bytes<0>*)<sym> = t491;

    // 0x14198eba9: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = t492;
    *(uint8_t*)0x7fff001fedbe = t493;
    *(uint8_t*)0x7fff001fedbd = t494;
    *(uint8_t*)0x7fff001fedbc = t495;
    *(uint8_t*)0x7fff001fedbb = t496;
    *(uint8_t*)0x7fff001fedba = t497;
    *(uint8_t*)0x7fff001fedb9 = t498;
    *(uint64_t*)0x7fff001fedb8 = v7457;

    // 0x14198ebc1: mov edx, r10d
    *(bytes<0>*)<sym> = t499;

    // 0x14198ebe9: mov qword ptr [rbp - 0x70], r8
    *(uint8_t*)0x7fff001fedc7 = t500;
    *(uint8_t*)0x7fff001fedc6 = t501;
    *(uint8_t*)0x7fff001fedc5 = t502;
    *(uint8_t*)0x7fff001fedc4 = t503;
    *(uint8_t*)0x7fff001fedc3 = t504;
    *(uint8_t*)0x7fff001fedc2 = t505;
    *(uint8_t*)0x7fff001fedc1 = t506;
    *(uint64_t*)0x7fff001fedc0 = v7534;

    // 0x14198ebf3: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v7551;

    // 0x14198ebf7: movzx r14d, dl
    *(bytes<0>*)<sym> = t507;
    *(bytes<0>*)<sym> = t508;

    // 0x14198ebfb: mov qword ptr [rbp - 0x58], r14
    *(uint8_t*)0x7fff001feddf = t509;
    *(uint8_t*)0x7fff001fedde = t510;
    *(uint8_t*)0x7fff001feddd = t511;
    *(uint8_t*)0x7fff001feddc = t512;
    *(uint8_t*)0x7fff001feddb = t513;
    *(uint8_t*)0x7fff001fedda = t514;
    *(uint8_t*)0x7fff001fedd9 = t515;
    *(uint64_t*)0x7fff001fedd8 = v7571;

    // 0x14198ec10: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t516;
    *(uint8_t*)0x7fff001fed9e = t517;
    *(uint8_t*)0x7fff001fed9d = t518;
    *(uint8_t*)0x7fff001fed9c = t519;
    *(uint8_t*)0x7fff001fed9b = t520;
    *(uint8_t*)0x7fff001fed9a = t521;
    *(uint8_t*)0x7fff001fed99 = t522;
    *(uint64_t*)0x7fff001fed98 = v7597;

    // 0x14198ec58: or eax, edi
    *(bytes<0>*)<sym> = t523;

    // 0x14198ec5a: cmp r9, rcx
    *(bytes<0>*)<sym> = t524;

    // 0x14198ec5d: adc r11d, edi
    *(bytes<0>*)<sym> = t525;

    // 0x14198ec63: cmp r9, rsi
    *(bytes<0>*)<sym> = v7641;

    // 0x14198ec66: sbb r11d, eax
    *(bytes<0>*)<sym> = t526;

    // 0x14198ed69: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = t527;
    *(uint8_t*)0x7fff001fee16 = t528;
    *(uint8_t*)0x7fff001fee15 = t529;
    *(uint8_t*)0x7fff001fee14 = t530;
    *(uint8_t*)0x7fff001fee13 = t531;
    *(uint8_t*)0x7fff001fee12 = t532;
    *(uint8_t*)0x7fff001fee11 = t533;
    *(uint64_t*)0x7fff001fee10 = v8003;

    // 0x14198edf1: mov eax, dword ptr [rbp - 0x9c]
    *(bytes<0>*)<sym> = t453;

    // 0x14198ee49: mov qword ptr [r9 + r8], r11
    *(uint64_t*)0x7fff001fec80 = v8219;

    // 0x14198ee7a: mov qword ptr [r9], r11
    *(uint64_t*)0x7fff001fee40 = v8264;

    // 0x14198ee81: mov qword ptr [r9 + 8], r11
    *(uint8_t*)0x7fff001fee4f = t534;
    *(uint8_t*)0x7fff001fee4e = t535;
    *(uint8_t*)0x7fff001fee4d = t536;
    *(uint8_t*)0x7fff001fee4c = t537;
    *(uint8_t*)0x7fff001fee4b = t538;
    *(uint8_t*)0x7fff001fee4a = t539;
    *(uint8_t*)0x7fff001fee49 = t540;
    *(uint64_t*)0x7fff001fee48 = v8277;

    // 0x14198ee8c: mov qword ptr [r9 + 0x30], r11
    *(uint8_t*)0x7fff001fee77 = t541;
    *(uint8_t*)0x7fff001fee76 = t542;
    *(uint8_t*)0x7fff001fee75 = t543;
    *(uint8_t*)0x7fff001fee74 = t544;
    *(uint8_t*)0x7fff001fee73 = t545;
    *(uint8_t*)0x7fff001fee72 = t546;
    *(uint8_t*)0x7fff001fee71 = t547;
    *(uint64_t*)0x7fff001fee70 = v8290;

    // 0x14198ee94: mov qword ptr [r9 + 0x88], r11
    *(uint8_t*)0x7fff001feecf = t548;
    *(uint8_t*)0x7fff001feece = t549;
    *(uint8_t*)0x7fff001feecd = t550;
    *(uint8_t*)0x7fff001feecc = t551;
    *(uint8_t*)0x7fff001feecb = t552;
    *(uint8_t*)0x7fff001feeca = t553;
    *(uint8_t*)0x7fff001feec9 = t554;
    *(uint64_t*)0x7fff001feec8 = v8303;

    // 0x14198ee9b: mov qword ptr [r9 + 0xe8], r10
    *(uint8_t*)0x7fff001fef2f = t555;
    *(uint8_t*)0x7fff001fef2e = t556;
    *(uint8_t*)0x7fff001fef2d = t557;
    *(uint8_t*)0x7fff001fef2c = t558;
    *(uint8_t*)0x7fff001fef2b = t559;
    *(uint8_t*)0x7fff001fef2a = t560;
    *(uint8_t*)0x7fff001fef29 = t561;
    *(uint64_t*)0x7fff001fef28 = v7812;

    // 0x14198eea2: mov qword ptr [r9 + 0xf0], rcx
    *(uint64_t*)0x7fff001fef30 = v7924;

    // 0x14198eead: mov qword ptr [r9 + 0x100], rcx
    *(uint8_t*)0x7fff001fef47 = t562;
    *(uint8_t*)0x7fff001fef46 = t563;
    *(uint8_t*)0x7fff001fef45 = t564;
    *(uint8_t*)0x7fff001fef44 = t565;
    *(uint8_t*)0x7fff001fef43 = t566;
    *(uint8_t*)0x7fff001fef42 = t567;
    *(uint8_t*)0x7fff001fef41 = t568;
    *(uint64_t*)0x7fff001fef40 = v8338;

    // 0x14198eeb4: mov qword ptr [r9 + 0x120], r14
    *(uint8_t*)0x7fff001fef67 = t569;
    *(uint8_t*)0x7fff001fef66 = t570;
    *(uint8_t*)0x7fff001fef65 = t571;
    *(uint8_t*)0x7fff001fef64 = t572;
    *(uint8_t*)0x7fff001fef63 = t573;
    *(uint8_t*)0x7fff001fef62 = t574;
    *(uint8_t*)0x7fff001fef61 = t575;
    *(uint64_t*)0x7fff001fef60 = v8026;

    // 0x14198eebb: mov qword ptr [r9 + 0x168], rdx
    *(uint64_t*)0x7fff001fefa8 = v8207;

    // 0x14198eec2: mov qword ptr [r9 + 0x160], rax
    *(uint64_t*)0x7fff001fefa0 = v8199;

    // 0x14198eed5: movzx ecx, cl
    *(bytes<0>*)<sym> = t576;
    *(bytes<0>*)<sym> = t577;

    // 0x14198eed8: movzx eax, al
    *(bytes<0>*)<sym> = t578;
    *(bytes<0>*)<sym> = t579;

    // 0x14198eedb: and eax, ecx
    *(bytes<0>*)<sym> = t580;

    // 0x14198eee8: mov qword ptr [r9 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t581;
    *(uint8_t*)0x7fff001fefb6 = t582;
    *(uint8_t*)0x7fff001fefb5 = t583;
    *(uint8_t*)0x7fff001fefb4 = t584;
    *(uint8_t*)0x7fff001fefb3 = t585;
    *(uint8_t*)0x7fff001fefb2 = t586;
    *(uint8_t*)0x7fff001fefb1 = t587;
    *(uint64_t*)0x7fff001fefb0 = v8429;

    // 0x14198ef5e: mov qword ptr [r9 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v8556;

    // 0x14198ef79: mov qword ptr [r9 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t588;
    *(uint8_t*)0x7fff001fefe6 = t589;
    *(uint8_t*)0x7fff001fefe5 = t590;
    *(uint8_t*)0x7fff001fefe4 = t591;
    *(uint8_t*)0x7fff001fefe3 = t592;
    *(uint8_t*)0x7fff001fefe2 = t593;
    *(uint8_t*)0x7fff001fefe1 = t594;
    *(uint64_t*)0x7fff001fefe0 = v8585;

    // 0x142993ede: push rbp
    *(uint8_t*)0x7fff001fee37 = t595;
    *(uint8_t*)0x7fff001fee36 = t596;
    *(uint8_t*)0x7fff001fee35 = t597;
    *(uint8_t*)0x7fff001fee34 = t598;
    *(uint8_t*)0x7fff001fee33 = t599;
    *(uint8_t*)0x7fff001fee32 = t600;
    *(uint8_t*)0x7fff001fee31 = t601;
    *(uint64_t*)0x7fff001fee30 = v8806;

    // 0x142993f2d: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xcf6264aff2643ded;

    // 0x142993f42: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xcf6264aff2643dee;

    // 0x142993f56: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xf00894c77fa16c04;

    // 0x142993f6a: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xf00894c77fa16c03;

    // 0x142993f86: mov qword ptr [rbp - 0x88], rsi
    *(uint64_t*)0x7fff001feda8 = v8833;

    // 0x142993f90: mov qword ptr [rbp - 0x10], r15
    *(uint64_t*)0x7fff001fee20 = v8984;

    // 0x142993fa1: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v9005;

    // 0x142993fb2: mov qword ptr [rbp - 0x108], rdx
    *(uint64_t*)0x7fff001fed28 = v9025;

    // 0x142993fc1: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t602;
    *(uint8_t*)0x7fff001fed26 = t603;
    *(uint8_t*)0x7fff001fed25 = t604;
    *(uint8_t*)0x7fff001fed24 = t605;
    *(uint8_t*)0x7fff001fed23 = t606;
    *(uint8_t*)0x7fff001fed22 = t607;
    *(uint8_t*)0x7fff001fed21 = t608;
    *(uint64_t*)0x7fff001fed20 = v9046;

    // 0x142993fe1: cmp r14, rdx
    *(bytes<0>*)<sym> = 0xaca7b5e20157db90;

    // 0x142993ff9: mov qword ptr [rbp - 0x80], r8
    *(uint8_t*)0x7fff001fedb7 = t609;
    *(uint8_t*)0x7fff001fedb6 = t610;
    *(uint8_t*)0x7fff001fedb5 = t611;
    *(uint8_t*)0x7fff001fedb4 = t612;
    *(uint8_t*)0x7fff001fedb3 = t613;
    *(uint8_t*)0x7fff001fedb2 = t614;
    *(uint8_t*)0x7fff001fedb1 = t615;
    *(uint64_t*)0x7fff001fedb0 = v9095;

    // 0x14299402d: mov qword ptr [rbp - 0x28], r15
    *(uint8_t*)0x7fff001fee0f = t616;
    *(uint8_t*)0x7fff001fee0e = t617;
    *(uint8_t*)0x7fff001fee0d = t618;
    *(uint8_t*)0x7fff001fee0c = t619;
    *(uint8_t*)0x7fff001fee0b = t620;
    *(uint8_t*)0x7fff001fee0a = t621;
    *(uint8_t*)0x7fff001fee09 = t622;
    *(uint64_t*)0x7fff001fee08 = v9177;

    // 0x142994078: mov qword ptr [rbp - 0x20], r10
    *(uint64_t*)0x7fff001fee10 = v8955;

    // 0x1429940b1: mov qword ptr [rbp - 0x40], r11
    *(uint64_t*)0x7fff001fedf0 = v8930;

    // 0x142994100: mov qword ptr [rbp - 0x30], r9
    *(uint64_t*)0x7fff001fee00 = v9093;

    // 0x14299410b: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v9454;

    // 0x142994112: mov qword ptr [rbp - 0x78], r12
    *(uint64_t*)0x7fff001fedb8 = v8796;

    // 0x142994120: mov qword ptr [rbp - 0x98], r14
    *(uint64_t*)0x7fff001fed98 = v8835;

    // 0x142994159: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v9535;

    // 0x142994171: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v9575;

    // 0x14299417c: mov qword ptr [rbp - 0x48], rbx
    *(uint64_t*)0x7fff001fede8 = v9602;

    // 0x142994184: mov qword ptr [rbp - 0x60], rdx
    *(uint64_t*)0x7fff001fedd0 = v9617;

    // 0x14299419d: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v9645;

    // 0x142994200: mov dword ptr [rbp - 0x18], edi
    *(uint32_t*)0x7fff001fee18 = 0x0;

    // 0x142994210: cmp r10d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x142994217: cmp eax, ebx
    *(bytes<0>*)<sym> = 0x27a36c;

    // 0x14299426d: cmp qword ptr [rbp - 0x58], r11
    *(bytes<0>*)<sym> = v9645;

    // 0x142994274: cmp rsi, r11
    *(bytes<0>*)<sym> = v9698;

    // 0x142994292: cmp ebx, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1429942a9: cmp r13d, dword ptr [rbp - 0x18]
    *(bytes<0>*)<sym> = 0x104684b;

    // 0x1429942bb: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v10115;

    // 0x1429942c3: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t623;
    *(uint8_t*)0x7fff001fed5e = t624;
    *(uint8_t*)0x7fff001fed5d = t625;
    *(uint8_t*)0x7fff001fed5c = t626;
    *(uint8_t*)0x7fff001fed5b = t627;
    *(uint8_t*)0x7fff001fed5a = t628;
    *(uint8_t*)0x7fff001fed59 = t629;
    *(uint64_t*)0x7fff001fed58 = v10128;

    // 0x1429942ce: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t630;
    *(uint8_t*)0x7fff001fee1e = t631;
    *(uint8_t*)0x7fff001fee1d = t632;
    *(uint8_t*)0x7fff001fee1c = t633;
    *(uint8_t*)0x7fff001fee1b = t634;
    *(uint8_t*)0x7fff001fee1a = t635;
    *(uint8_t*)0x7fff001fee19 = t636;
    *(uint64_t*)0x7fff001fee18 = v10141;

    // 0x1429942dd: mov qword ptr [rbp - 0xf0], rdi
    *(uint8_t*)0x7fff001fed47 = t637;
    *(uint8_t*)0x7fff001fed46 = t638;
    *(uint8_t*)0x7fff001fed45 = t639;
    *(uint8_t*)0x7fff001fed44 = t640;
    *(uint8_t*)0x7fff001fed43 = t641;
    *(uint8_t*)0x7fff001fed42 = t642;
    *(uint8_t*)0x7fff001fed41 = t643;
    *(uint64_t*)0x7fff001fed40 = v10156;

    // 0x1429942eb: mov qword ptr [rbp - 0xe8], rdi
    *(uint8_t*)0x7fff001fed4f = t644;
    *(uint8_t*)0x7fff001fed4e = t645;
    *(uint8_t*)0x7fff001fed4d = t646;
    *(uint8_t*)0x7fff001fed4c = t647;
    *(uint8_t*)0x7fff001fed4b = t648;
    *(uint8_t*)0x7fff001fed4a = t649;
    *(uint8_t*)0x7fff001fed49 = t650;
    *(uint64_t*)0x7fff001fed48 = v10169;

    // 0x1429942f9: mov qword ptr [rbp - 0x100], rdi
    *(uint8_t*)0x7fff001fed37 = t651;
    *(uint8_t*)0x7fff001fed36 = t652;
    *(uint8_t*)0x7fff001fed35 = t653;
    *(uint8_t*)0x7fff001fed34 = t654;
    *(uint8_t*)0x7fff001fed33 = t655;
    *(uint8_t*)0x7fff001fed32 = t656;
    *(uint8_t*)0x7fff001fed31 = t657;
    *(uint64_t*)0x7fff001fed30 = v10182;

    // 0x142994312: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = t658;
    *(uint8_t*)0x7fff001fed56 = t659;
    *(uint8_t*)0x7fff001fed55 = t660;
    *(uint8_t*)0x7fff001fed54 = t661;
    *(uint8_t*)0x7fff001fed53 = t662;
    *(uint8_t*)0x7fff001fed52 = t663;
    *(uint8_t*)0x7fff001fed51 = t664;
    *(uint64_t*)0x7fff001fed50 = v10199;

    // 0x14299434b: mov qword ptr [rbp - 0xf8], rdx
    *(uint64_t*)0x7fff001fed38 = v10275;

    // 0x14299445b: mov qword ptr [rbp - 0x60], r11
    *(uint64_t*)0x7fff001fedd0 = v10589;

    // 0x1429944ad: cmp r9, rax
    *(bytes<0>*)<sym> = 0xc0987a8843c71e05;

    // 0x1429944ed: mov qword ptr [rbp - 0x48], r9
    *(uint64_t*)0x7fff001fede8 = v10756;

    // 0x142994591: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v10946;

    // 0x1429945a9: mov qword ptr [rbp - 0xc8], rdi
    *(uint64_t*)0x7fff001fed68 = v10978;

    // 0x1429945f7: mov qword ptr [rbp - 0xb0], rdx
    *(uint64_t*)0x7fff001fed80 = v11074;

    // 0x142994635: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v11142;

    // 0x142994643: mov qword ptr [rbp - 0xd0], rbx
    *(uint64_t*)0x7fff001fed60 = v11171;

    // 0x142994724: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v11435;

    // 0x14299472f: mov qword ptr [rbp - 0xc0], r9
    *(uint64_t*)0x7fff001fed70 = v11452;

    // 0x142994749: mov qword ptr [rbp - 0xa0], r13
    *(uint64_t*)0x7fff001fed90 = v11102;

    // 0x142994776: mov qword ptr [rcx + r13], r8
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0xb;
    *(uint8_t*)0x7fff001ff009 = 0xc2;
    *(uint64_t*)0x7fff001ff008 = v10383;

    // 0x142994793: mov qword ptr [rbp - 0xa8], rcx
    *(uint64_t*)0x7fff001fed88 = v11567;

    // 0x1429947aa: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v11591;

    // 0x1429947da: mov qword ptr [rbp - 0xb8], rdx
    *(uint64_t*)0x7fff001fed78 = v11660;

    // 0x1429948c8: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v11930;

    // 0x142994913: cmp r12, rax
    *(bytes<0>*)<sym> = 0x3f1000e8e55e488c;

    // 0x14299497a: mov qword ptr [rbp - 0x90], rdi
    *(uint64_t*)0x7fff001feda0 = v12044;

    // 0x142994991: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v12187;

    // 0x142994a74: mov qword ptr [rbp - 0x68], rdx
    *(uint64_t*)0x7fff001fedc8 = v12501;

    // 0x142994ad4: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t665;
    *(uint8_t*)0x7fff001fee1e = t666;
    *(uint8_t*)0x7fff001fee1d = t667;
    *(uint8_t*)0x7fff001fee1c = t668;
    *(uint8_t*)0x7fff001fee1b = t669;
    *(uint8_t*)0x7fff001fee1a = t670;
    *(uint8_t*)0x7fff001fee19 = t671;
    *(uint64_t*)0x7fff001fee18 = v12622;

    // 0x142994b19: mov eax, r14d
    *(bytes<0>*)<sym> = t672;

    // 0x142994b1c: or eax, edx
    *(bytes<0>*)<sym> = t673;

    // 0x142994b1e: cmp rdi, rcx
    *(bytes<0>*)<sym> = t674;

    // 0x142994b21: adc r14d, edx
    *(bytes<0>*)<sym> = t675;

    // 0x142994b27: cmp rdi, r13
    *(bytes<0>*)<sym> = t676;

    // 0x142994b2a: sbb r14d, eax
    *(bytes<0>*)<sym> = t677;

    // 0x142994bfa: mov qword ptr [r12], r13
    *(uint64_t*)0x7fff001fee40 = v12964;

    // 0x142994c02: mov qword ptr [r12 + 8], rax
    *(uint64_t*)0x7fff001fee48 = v12977;

    // 0x142994c0b: mov qword ptr [r12 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t678;
    *(uint8_t*)0x7fff001fee76 = t679;
    *(uint8_t*)0x7fff001fee75 = t680;
    *(uint8_t*)0x7fff001fee74 = t681;
    *(uint8_t*)0x7fff001fee73 = t682;
    *(uint8_t*)0x7fff001fee72 = t683;
    *(uint8_t*)0x7fff001fee71 = t684;
    *(uint64_t*)0x7fff001fee70 = v12990;

    // 0x142994c10: mov qword ptr [r12 + 0xe8], rsi
    *(uint8_t*)0x7fff001fef2f = t685;
    *(uint8_t*)0x7fff001fef2e = t686;
    *(uint8_t*)0x7fff001fef2d = t687;
    *(uint8_t*)0x7fff001fef2c = t688;
    *(uint8_t*)0x7fff001fef2b = t689;
    *(uint8_t*)0x7fff001fef2a = t690;
    *(uint8_t*)0x7fff001fef29 = t691;
    *(uint64_t*)0x7fff001fef28 = v12864;

    // 0x142994c18: mov qword ptr [r12 + 0xf0], rdx
    *(uint64_t*)0x7fff001fef30 = v12922;

    // 0x142994c34: mov qword ptr [r12 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t692;
    *(uint8_t*)0x7fff001fef66 = t693;
    *(uint8_t*)0x7fff001fef65 = t694;
    *(uint8_t*)0x7fff001fef64 = t695;
    *(uint8_t*)0x7fff001fef63 = t696;
    *(uint8_t*)0x7fff001fef62 = t697;
    *(uint8_t*)0x7fff001fef61 = t698;
    *(uint64_t*)0x7fff001fef60 = v13054;

    // 0x142994c4d: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t699;
    *(uint8_t*)0x7fff001fefb6 = t700;
    *(uint8_t*)0x7fff001fefb5 = t701;
    *(uint8_t*)0x7fff001fefb4 = t702;
    *(uint8_t*)0x7fff001fefb3 = t703;
    *(uint8_t*)0x7fff001fefb2 = t704;
    *(uint8_t*)0x7fff001fefb1 = t705;
    *(uint64_t*)0x7fff001fefb0 = v13087;

    // 0x142994cc0: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v13214;

    // 0x1403f4122: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3f;
    *(uint8_t*)0x7fff001feff9 = 0x41;
    *(uint64_t*)0x7fff001feff8 = 0x1403f4126;

    // 0x1400bc2d2: push r15
    *(uint8_t*)0x7fff001feff7 = t706;
    *(uint8_t*)0x7fff001feff6 = t707;
    *(uint8_t*)0x7fff001feff5 = t708;
    *(uint8_t*)0x7fff001feff4 = t709;
    *(uint8_t*)0x7fff001feff3 = t710;
    *(uint8_t*)0x7fff001feff2 = t711;
    *(uint8_t*)0x7fff001feff1 = t712;
    *(uint64_t*)0x7fff001feff0 = v13515;

    // 0x1400bc2d4: push r14
    *(uint8_t*)0x7fff001fefef = t713;
    *(uint8_t*)0x7fff001fefee = t714;
    *(uint8_t*)0x7fff001fefed = t715;
    *(uint8_t*)0x7fff001fefec = t716;
    *(uint8_t*)0x7fff001fefeb = t717;
    *(uint8_t*)0x7fff001fefea = t718;
    *(uint8_t*)0x7fff001fefe9 = t719;
    *(uint64_t*)0x7fff001fefe8 = v13491;

    // 0x1400bc2d6: push r13
    *(uint8_t*)0x7fff001fefe7 = t720;
    *(uint8_t*)0x7fff001fefe6 = t721;
    *(uint8_t*)0x7fff001fefe5 = t722;
    *(uint8_t*)0x7fff001fefe4 = t723;
    *(uint8_t*)0x7fff001fefe3 = t724;
    *(uint8_t*)0x7fff001fefe2 = t725;
    *(uint8_t*)0x7fff001fefe1 = t726;
    *(uint64_t*)0x7fff001fefe0 = v13513;

    // 0x1400bc2d8: push r12
    *(uint64_t*)0x7fff001fefd8 = v13489;

    // 0x1400bc2da: push rsi
    *(uint8_t*)0x7fff001fefd7 = t727;
    *(uint8_t*)0x7fff001fefd6 = t728;
    *(uint8_t*)0x7fff001fefd5 = t729;
    *(uint8_t*)0x7fff001fefd4 = t730;
    *(uint8_t*)0x7fff001fefd3 = t731;
    *(uint8_t*)0x7fff001fefd2 = t732;
    *(uint8_t*)0x7fff001fefd1 = t733;
    *(uint64_t*)0x7fff001fefd0 = v13499;

    // 0x1400bc2db: push rdi
    *(uint8_t*)0x7fff001fefcf = t734;
    *(uint8_t*)0x7fff001fefce = t735;
    *(uint8_t*)0x7fff001fefcd = t736;
    *(uint8_t*)0x7fff001fefcc = t737;
    *(uint8_t*)0x7fff001fefcb = t738;
    *(uint8_t*)0x7fff001fefca = t739;
    *(uint8_t*)0x7fff001fefc9 = t740;
    *(uint64_t*)0x7fff001fefc8 = v13531;

    // 0x1400bc2dc: push rbp
    *(uint8_t*)0x7fff001fefc7 = t741;
    *(uint8_t*)0x7fff001fefc6 = t742;
    *(uint8_t*)0x7fff001fefc5 = t743;
    *(uint8_t*)0x7fff001fefc4 = t744;
    *(uint8_t*)0x7fff001fefc3 = t745;
    *(uint8_t*)0x7fff001fefc2 = t746;
    *(uint8_t*)0x7fff001fefc1 = t747;
    *(uint64_t*)0x7fff001fefc0 = v13521;

    // 0x1400bc2dd: push rbx
    *(uint8_t*)0x7fff001fefbf = t748;
    *(uint8_t*)0x7fff001fefbe = t749;
    *(uint8_t*)0x7fff001fefbd = t750;
    *(uint8_t*)0x7fff001fefbc = t751;
    *(uint8_t*)0x7fff001fefbb = t752;
    *(uint8_t*)0x7fff001fefba = t753;
    *(uint8_t*)0x7fff001fefb9 = t754;
    *(uint64_t*)0x7fff001fefb8 = v13529;

    // 0x1400bc34a: call rdx
    *(uint64_t*)0x7fff001feeb8 = 0x1400bc34c;

    // 0x14038d2b0: mov qword ptr [rsp + 8], rcx
    *(uint64_t*)0x7fff001fecf8 = v13729;

    // 0x14038d2c0: mov qword ptr [rsp + 0x30], r8
    *(uint8_t*)0x7fff001fed27 = t755;
    *(uint8_t*)0x7fff001fed26 = t756;
    *(uint8_t*)0x7fff001fed25 = t757;
    *(uint8_t*)0x7fff001fed24 = t758;
    *(uint8_t*)0x7fff001fed23 = t759;
    *(uint8_t*)0x7fff001fed22 = t760;
    *(uint8_t*)0x7fff001fed21 = t761;
    *(uint64_t*)0x7fff001fed20 = v13485;

    // 0x14038d2cb: mov qword ptr [rsp + 0x48], r12
    *(uint64_t*)0x7fff001fed38 = v13489;

    // 0x14038d2d0: mov qword ptr [rsp + 0x50], r14
    *(uint8_t*)0x7fff001fed47 = t713;
    *(uint8_t*)0x7fff001fed46 = t714;
    *(uint8_t*)0x7fff001fed45 = t715;
    *(uint8_t*)0x7fff001fed44 = t716;
    *(uint8_t*)0x7fff001fed43 = t717;
    *(uint8_t*)0x7fff001fed42 = t718;
    *(uint8_t*)0x7fff001fed41 = t719;
    *(uint64_t*)0x7fff001fed40 = v13491;

    // 0x14038d2e5: mov qword ptr [rsp + 0x88], rsi
    *(uint64_t*)0x7fff001fed78 = v13661;

    // 0x14038d2ed: push rax
    *(uint64_t*)0x7fff001fece8 = v13738;

    // 0x14038d2f0: mov qword ptr [rsp + 0x98], rax
    *(uint64_t*)0x7fff001fed80 = v13972;

    // 0x14038d302: push rax
    *(uint64_t*)0x7fff001fece8 = v13986;

    // 0x14038d30b: mov qword ptr [rsp + 0xb0], rax
    *(uint64_t*)0x7fff001fed98 = v14020;

    // 0x14038d31c: call 0x14038d3bb
    *(uint64_t*)0x7fff001fece8 = 0x14038d321;

    // 0x14038d3bb: push rax
    *(uint64_t*)0x7fff001fece0 = v14033;

    // 0x14038d3bc: push rbx
    *(uint64_t*)0x7fff001fecd8 = v13707;

    // 0x14038d3cd: mov qword ptr [rsp + 0xd8], rbx
    *(uint64_t*)0x7fff001fedb0 = v14095;

    // 0x14038d332: mov qword ptr [rsp + 0xe8], r9
    *(uint8_t*)0x7fff001feddf = t762;
    *(uint8_t*)0x7fff001fedde = t763;
    *(uint8_t*)0x7fff001feddd = t764;
    *(uint8_t*)0x7fff001feddc = t765;
    *(uint8_t*)0x7fff001feddb = t766;
    *(uint8_t*)0x7fff001fedda = t767;
    *(uint8_t*)0x7fff001fedd9 = t768;
    *(uint64_t*)0x7fff001fedd8 = v13509;

    // 0x14038d33a: mov qword ptr [rsp + 0xf0], rax
    *(uint64_t*)0x7fff001fede0 = v14111;

    // 0x14038d342: mov qword ptr [rsp + 0xf8], r13
    *(uint8_t*)0x7fff001fedef = t720;
    *(uint8_t*)0x7fff001fedee = t721;
    *(uint8_t*)0x7fff001feded = t722;
    *(uint8_t*)0x7fff001fedec = t723;
    *(uint8_t*)0x7fff001fedeb = t724;
    *(uint8_t*)0x7fff001fedea = t725;
    *(uint8_t*)0x7fff001fede9 = t726;
    *(uint64_t*)0x7fff001fede8 = v13513;

    // 0x14038d34a: mov qword ptr [rsp + 0x100], r15
    *(uint8_t*)0x7fff001fedf7 = t706;
    *(uint8_t*)0x7fff001fedf6 = t707;
    *(uint8_t*)0x7fff001fedf5 = t708;
    *(uint8_t*)0x7fff001fedf4 = t709;
    *(uint8_t*)0x7fff001fedf3 = t710;
    *(uint8_t*)0x7fff001fedf2 = t711;
    *(uint8_t*)0x7fff001fedf1 = t712;
    *(uint64_t*)0x7fff001fedf0 = v13515;

    // 0x14038d352: mov qword ptr [rsp + 0x108], r11
    *(uint64_t*)0x7fff001fedf8 = v13517;

    // 0x14038d363: mov qword ptr [rsp + 0x120], rbp
    *(uint8_t*)0x7fff001fee17 = t741;
    *(uint8_t*)0x7fff001fee16 = t742;
    *(uint8_t*)0x7fff001fee15 = t743;
    *(uint8_t*)0x7fff001fee14 = t744;
    *(uint8_t*)0x7fff001fee13 = t745;
    *(uint8_t*)0x7fff001fee12 = t746;
    *(uint8_t*)0x7fff001fee11 = t747;
    *(uint64_t*)0x7fff001fee10 = v13521;

    // 0x14038d36b: mov qword ptr [rsp + 0x128], r10
    *(uint64_t*)0x7fff001fee18 = v13523;

    // 0x14038d384: mov qword ptr [rsp + 0x150], rbx
    *(uint64_t*)0x7fff001fee40 = v14108;

    // 0x14038d38c: mov qword ptr [rsp + 0x158], rdi
    *(uint8_t*)0x7fff001fee4f = t734;
    *(uint8_t*)0x7fff001fee4e = t735;
    *(uint8_t*)0x7fff001fee4d = t736;
    *(uint8_t*)0x7fff001fee4c = t737;
    *(uint8_t*)0x7fff001fee4b = t738;
    *(uint8_t*)0x7fff001fee4a = t739;
    *(uint8_t*)0x7fff001fee49 = t740;
    *(uint64_t*)0x7fff001fee48 = v13531;

    // 0x14038d39c: mov qword ptr [rsp + 0x170], rdx
    *(uint64_t*)0x7fff001fee60 = v13744;

    // 0x1401f60ce: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fee90 = v14411;

    // 0x14038efd4: test rax, rax
    *(bytes<0>*)<sym> = v14433;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001fecc0 = 0x71e817f2b468bfdc;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe80;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint128_t*)0x7fff001fecd0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe90;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t769;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fecef = v13829;
    *(uint8_t*)0x7fff001fecee = v13830;
    *(uint8_t*)0x7fff001feced = v13831;
    *(uint8_t*)0x7fff001fecec = v13832;
    *(uint8_t*)0x7fff001feceb = v13833;
    *(uint8_t*)0x7fff001fecea = v13834;
    *(uint8_t*)0x7fff001fece9 = v13835;
    *(uint8_t*)0x7fff001fece7 = v13810;
    *(uint8_t*)0x7fff001fece6 = v13811;
    *(uint8_t*)0x7fff001fece5 = v13812;
    *(uint8_t*)0x7fff001fece4 = v13813;
    *(uint8_t*)0x7fff001fece3 = v13814;
    *(uint8_t*)0x7fff001fece2 = v13815;
    *(uint8_t*)0x7fff001fece1 = v13816;
    *(uint128_t*)0x7fff001fece0 = v14542;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffea0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001fecf0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffeb0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t770;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed0f = v13870;
    *(uint8_t*)0x7fff001fed0e = v13871;
    *(uint8_t*)0x7fff001fed0d = v13872;
    *(uint8_t*)0x7fff001fed0c = v13873;
    *(uint8_t*)0x7fff001fed0b = v13874;
    *(uint8_t*)0x7fff001fed0a = v13875;
    *(uint8_t*)0x7fff001fed09 = v13876;
    *(uint8_t*)0x7fff001fed07 = v13859;
    *(uint8_t*)0x7fff001fed06 = v13860;
    *(uint8_t*)0x7fff001fed05 = v13861;
    *(uint8_t*)0x7fff001fed04 = v13862;
    *(uint8_t*)0x7fff001fed03 = v13863;
    *(uint8_t*)0x7fff001fed02 = v13864;
    *(uint8_t*)0x7fff001fed01 = v13865;
    *(uint128_t*)0x7fff001fed00 = v14619;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffec0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001fed10 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffed0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001fed20 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffee0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001fed30 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffef0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001fed40 = 0x67a1650807eb0b94f;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff00;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001fed50 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff10;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001fed60 = 0x7fff001feeb8;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff20;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001fed70 = 0x140003dc30000000000000000;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff30;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001fed80 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff40;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001fed90 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff50;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t771;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedaf = v14166;
    *(uint8_t*)0x7fff001fedae = v14167;
    *(uint8_t*)0x7fff001fedad = v14168;
    *(uint8_t*)0x7fff001fedac = v14169;
    *(uint8_t*)0x7fff001fedab = v14170;
    *(uint8_t*)0x7fff001fedaa = v14171;
    *(uint8_t*)0x7fff001feda9 = v14172;
    *(uint8_t*)0x7fff001feda7 = v14155;
    *(uint8_t*)0x7fff001feda6 = v14156;
    *(uint8_t*)0x7fff001feda5 = v14157;
    *(uint8_t*)0x7fff001feda4 = v14158;
    *(uint8_t*)0x7fff001feda3 = v14159;
    *(uint8_t*)0x7fff001feda2 = v14160;
    *(uint8_t*)0x7fff001feda1 = v14161;
    *(uint128_t*)0x7fff001feda0 = v15000;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff60;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t772;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedbf = v14188;
    *(uint8_t*)0x7fff001fedbe = v14189;
    *(uint8_t*)0x7fff001fedbd = v14190;
    *(uint8_t*)0x7fff001fedbc = v14191;
    *(uint8_t*)0x7fff001fedbb = v14192;
    *(uint8_t*)0x7fff001fedba = v14193;
    *(uint8_t*)0x7fff001fedb9 = v14194;
    *(uint8_t*)0x7fff001fedb7 = v14177;
    *(uint8_t*)0x7fff001fedb6 = v14178;
    *(uint8_t*)0x7fff001fedb5 = v14179;
    *(uint8_t*)0x7fff001fedb4 = v14180;
    *(uint8_t*)0x7fff001fedb3 = v14181;
    *(uint8_t*)0x7fff001fedb2 = v14182;
    *(uint8_t*)0x7fff001fedb1 = v14183;
    *(uint128_t*)0x7fff001fedb0 = v15039;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff70;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001fedc0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff80;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t773;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feddf = v14229;
    *(uint8_t*)0x7fff001fedde = v14230;
    *(uint8_t*)0x7fff001feddd = v14231;
    *(uint8_t*)0x7fff001feddc = v14232;
    *(uint8_t*)0x7fff001feddb = v14233;
    *(uint8_t*)0x7fff001fedda = v14234;
    *(uint8_t*)0x7fff001fedd9 = v14235;
    *(uint8_t*)0x7fff001fedd7 = v14210;
    *(uint8_t*)0x7fff001fedd6 = v14211;
    *(uint8_t*)0x7fff001fedd5 = v14212;
    *(uint8_t*)0x7fff001fedd4 = v14213;
    *(uint8_t*)0x7fff001fedd3 = v14214;
    *(uint8_t*)0x7fff001fedd2 = v14215;
    *(uint8_t*)0x7fff001fedd1 = v14216;
    *(uint128_t*)0x7fff001fedd0 = v15116;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff90;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001fede0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffa0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001fedf0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffb0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001fee00 = 0xbab61ac8e4f941d80000000000000000;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffc0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t774;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee1f = v14319;
    *(uint8_t*)0x7fff001fee1e = v14320;
    *(uint8_t*)0x7fff001fee1d = v14321;
    *(uint8_t*)0x7fff001fee1c = v14322;
    *(uint8_t*)0x7fff001fee1b = v14323;
    *(uint8_t*)0x7fff001fee1a = v14324;
    *(uint8_t*)0x7fff001fee19 = v14325;
    *(uint8_t*)0x7fff001fee17 = v14300;
    *(uint8_t*)0x7fff001fee16 = v14301;
    *(uint8_t*)0x7fff001fee15 = v14302;
    *(uint8_t*)0x7fff001fee14 = v14303;
    *(uint8_t*)0x7fff001fee13 = v14304;
    *(uint8_t*)0x7fff001fee12 = v14305;
    *(uint8_t*)0x7fff001fee11 = v14306;
    *(uint128_t*)0x7fff001fee10 = v15269;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffd0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001fee20 = 0x1400cb7530000000000000000;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffe0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001fee30 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffff0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001fee40 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1400c5c50: push rbp
    *(uint8_t*)0x7fff001fecb7 = t741;
    *(uint8_t*)0x7fff001fecb6 = t742;
    *(uint8_t*)0x7fff001fecb5 = t743;
    *(uint8_t*)0x7fff001fecb4 = t744;
    *(uint8_t*)0x7fff001fecb3 = t745;
    *(uint8_t*)0x7fff001fecb2 = t746;
    *(uint8_t*)0x7fff001fecb1 = t747;
    *(uint64_t*)0x7fff001fecb0 = v13521;

    // 0x1400c5c60: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fec90 = v15463;

    // 0x1400c5c74: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fec98 = v15478;

    // 0x1400c5c84: mov qword ptr [r13 + 0x373f55], rax
    *(uint8_t*)0x140377d1f = 0x0;
    *(uint8_t*)0x140377d1e = 0x0;
    *(uint8_t*)0x140377d1d = 0x7f;
    *(uint8_t*)0x140377d1c = 0xff;
    *(uint8_t*)0x140377d1b = 0x0;
    *(uint8_t*)0x140377d1a = 0x1f;
    *(uint8_t*)0x140377d19 = 0xee;
    *(uint64_t*)0x140377d18 = v15491;

    // 0x1400c5c99: cmp byte ptr [r13 + 0x327fcd], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1400c5cab: mov byte ptr [rax], cl
    *(uint8_t*)0x14032bd90 = 0x1;

    // 0x1400c5cb4: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001feca0 = v15517;

    // 0x1400c5cc2: mov qword ptr [rax], rdx
    *(uint64_t*)0x14032bd88 = v15552;

    // 0x1400c5cd3: cmp r14b, cl
    *(bytes<0>*)<sym> = 0xff;

    // 0x1400c5ce1: cmp r14b, cl
    *(bytes<0>*)<sym> = 0xff;

    // 0x1400c5cef: test r8, r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1400c5d0d: test rbx, rbx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1400c5d20: test r8, r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1400c5d33: test rdi, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1400c5d47: cmp r14b, cl
    *(bytes<0>*)<sym> = 0xff;

    // 0x1400c5d6f: test sil, sil
    *(bytes<0>*)<sym> = 0x1;

    // 0x1400c5d83: test rcx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1400c5d8a: test rdi, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1400c5d9f: test rbx, rbx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1400c5daa: test r8, r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1400c5db3: cmp r14b, dl
    *(bytes<0>*)<sym> = 0xff;

    // 0x1400c5dba: cmp r14b, dl
    *(bytes<0>*)<sym> = 0xff;

    // 0x1400c5dd7: test rdi, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1400c5dde: mov qword ptr [r14], r9
    *(uint8_t*)0x14032bd8f = 0x3c;
    *(uint8_t*)0x14032bd8e = 0xd3;
    *(uint8_t*)0x14032bd8d = 0x91;
    *(uint8_t*)0x14032bd8c = 0x2d;
    *(uint8_t*)0x14032bd8b = 0x58;
    *(uint8_t*)0x14032bd8a = 0xab;
    *(uint8_t*)0x14032bd89 = 0x3d;
    *(uint64_t*)0x14032bd88 = v15741;

    // 0x1400c5de1: test rbx, rbx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1400c5de8: mov byte ptr [rdx], sil
    *(uint8_t*)0x14032bd91 = 0x1;

    // 0x1400c5dee: test bl, bl
    *(bytes<0>*)<sym> = 0x1;

    // 0x1400c5df5: test rcx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1400c5e36: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fecc0 = v15795;

    // 0x1400c5e3a: test bl, bl
    *(bytes<0>*)<sym> = 0x1;

    // 0x1400c5e51: mov qword ptr [r12 + 0xa0], rcx
    *(uint64_t*)0x7fff001fed60 = v15958;

    // 0x1400c5e59: mov qword ptr [r12 + 0xe8], rsi
    *(uint64_t*)0x7fff001feda8 = v15950;

    // 0x1400c5e61: mov qword ptr [r12 + 0x168], rdi
    *(uint64_t*)0x7fff001fee28 = v15859;

    // 0x1400c5e6d: mov qword ptr [r12 + 0x190], rdx
    *(uint64_t*)0x7fff001fee50 = v15993;

    // 0x1400c5e7c: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fee58 = v16012;

    // 0x141820ac3: push rbp
    *(uint8_t*)0x7fff001fecb7 = t775;
    *(uint8_t*)0x7fff001fecb6 = t776;
    *(uint8_t*)0x7fff001fecb5 = t777;
    *(uint8_t*)0x7fff001fecb4 = t778;
    *(uint8_t*)0x7fff001fecb3 = t779;
    *(uint8_t*)0x7fff001fecb2 = t780;
    *(uint8_t*)0x7fff001fecb1 = t781;
    *(uint64_t*)0x7fff001fecb0 = v16041;

    // 0x141820b24: cmp rdx, rbx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141820b2f: movsxd r8, dword ptr [r8]
    *(bytes<0>*)<sym> = t782;

    // 0x141820b3b: mov r8d, dword ptr [r8]
    *(bytes<0>*)<sym> = t782;

    // 0x141820b46: mov qword ptr [r12], rdx
    *(uint8_t*)0x7fff001fecc7 = 0x87;
    *(uint8_t*)0x7fff001fecc6 = 0x44;
    *(uint8_t*)0x7fff001fecc5 = 0x85;
    *(uint8_t*)0x7fff001fecc4 = 0x15;
    *(uint8_t*)0x7fff001fecc3 = 0x44;
    *(uint8_t*)0x7fff001fecc2 = 0x59;
    *(uint8_t*)0x7fff001fecc1 = 0x74;
    *(uint64_t*)0x7fff001fecc0 = v16154;

    // 0x141820b4a: mov qword ptr [r12 + 0xe8], r11
    *(uint64_t*)0x7fff001feda8 = v16156;

    // 0x141820b52: mov qword ptr [r12 + 0x168], rsi
    *(uint64_t*)0x7fff001fee28 = v16095;

    // 0x141820b5a: mov qword ptr [r12 + 0x190], rcx
    *(uint64_t*)0x7fff001fee50 = v16103;

    // 0x141820b62: mov qword ptr [r12 + 0x198], r9
    *(uint64_t*)0x7fff001fee58 = v16111;

    // 0x1401be326: mov qword ptr [rax + 0x30], 0
    *(uint64_t*)0x7fff001feeb0 = 0x0;

    // 0x1401be32e: mov qword ptr [r12 + 0x190], 0x38
    *(uint64_t*)0x7fff001fee50 = 0x38;

    // 0x1401be341: mov qword ptr [r12 + 0x198], rax
    *(uint64_t*)0x7fff001fee58 = v16254;

    // 0x14038efd4: test rax, rax
    *(bytes<0>*)<sym> = v16276;

    // 0x14038efe2: movups xmmword ptr [rdx + rcx], xmm0
    *(uint128_t*)0x7fff001fee68 = 0x0;
    *(uint128_t*)0x7fff001fee58 = 0x0;
    *(uint8_t*)0x7fff001fee57 = v14319;
    *(uint8_t*)0x7fff001fee56 = v14320;
    *(uint8_t*)0x7fff001fee55 = v14321;
    *(uint8_t*)0x7fff001fee54 = v14322;
    *(uint8_t*)0x7fff001fee53 = v14323;
    *(uint8_t*)0x7fff001fee52 = v14324;
    *(uint8_t*)0x7fff001fee51 = v14325;
    *(uint8_t*)0x7fff001fee4f = v14300;
    *(uint8_t*)0x7fff001fee4e = v14301;
    *(uint8_t*)0x7fff001fee4d = v14302;
    *(uint8_t*)0x7fff001fee4c = v14303;
    *(uint8_t*)0x7fff001fee4b = v14304;
    *(uint8_t*)0x7fff001fee4a = v14305;
    *(uint8_t*)0x7fff001fee49 = v14306;
    *(uint128_t*)0x7fff001fee48 = v15269;
    *(uint128_t*)0x7fff001fee38 = 0xbab61ac8e4f941d80000000000000000;
    *(uint128_t*)0x7fff001fee28 = 0x0;
    *(uint128_t*)0x7fff001fee18 = 0x0;
    *(uint8_t*)0x7fff001fee17 = v14229;
    *(uint8_t*)0x7fff001fee16 = v14230;
    *(uint8_t*)0x7fff001fee15 = v14231;
    *(uint8_t*)0x7fff001fee14 = v14232;
    *(uint8_t*)0x7fff001fee13 = v14233;
    *(uint8_t*)0x7fff001fee12 = v14234;
    *(uint8_t*)0x7fff001fee11 = v14235;
    *(uint8_t*)0x7fff001fee0f = v14210;
    *(uint8_t*)0x7fff001fee0e = v14211;
    *(uint8_t*)0x7fff001fee0d = v14212;
    *(uint8_t*)0x7fff001fee0c = v14213;
    *(uint8_t*)0x7fff001fee0b = v14214;
    *(uint8_t*)0x7fff001fee0a = v14215;
    *(uint8_t*)0x7fff001fee09 = v14216;
    *(uint128_t*)0x7fff001fee08 = v15116;
    *(uint128_t*)0x7fff001fedf8 = 0x0;
    *(uint8_t*)0x7fff001fedf7 = v14188;
    *(uint8_t*)0x7fff001fedf6 = v14189;
    *(uint8_t*)0x7fff001fedf5 = v14190;
    *(uint8_t*)0x7fff001fedf4 = v14191;
    *(uint8_t*)0x7fff001fedf3 = v14192;
    *(uint8_t*)0x7fff001fedf2 = v14193;
    *(uint8_t*)0x7fff001fedf1 = v14194;
    *(uint8_t*)0x7fff001fedef = v14177;
    *(uint8_t*)0x7fff001fedee = v14178;
    *(uint8_t*)0x7fff001feded = v14179;
    *(uint8_t*)0x7fff001fedec = v14180;
    *(uint8_t*)0x7fff001fedeb = v14181;
    *(uint8_t*)0x7fff001fedea = v14182;
    *(uint8_t*)0x7fff001fede9 = v14183;
    *(uint128_t*)0x7fff001fede8 = v15039;

    // 0x14038efdd: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t783;

    // 0x14038efe2: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fede7 = v16170;
    *(uint8_t*)0x7fff001fede6 = v16171;
    *(uint8_t*)0x7fff001fede5 = v16172;
    *(uint8_t*)0x7fff001fede4 = v16173;
    *(uint8_t*)0x7fff001fede3 = v16174;
    *(uint8_t*)0x7fff001fede2 = v16175;
    *(uint8_t*)0x7fff001fede1 = v16176;
    *(uint8_t*)0x7fff001feddf = v15012;
    *(uint8_t*)0x7fff001fedde = v15013;
    *(uint8_t*)0x7fff001feddd = v15014;
    *(uint8_t*)0x7fff001feddc = v15015;
    *(uint8_t*)0x7fff001feddb = v15016;
    *(uint8_t*)0x7fff001fedda = v15017;
    *(uint8_t*)0x7fff001fedd9 = v15018;
    *(uint128_t*)0x7fff001fedd8 = v16602;
    *(uint128_t*)0x7fff001fedc8 = 0x0;
    *(uint128_t*)0x7fff001fedb8 = 0x0;
    *(uint128_t*)0x7fff001feda8 = 0x140003dc30000000000000000;
    *(uint128_t*)0x7fff001fed98 = 0x7fff001fee80;
    *(uint128_t*)0x7fff001fed88 = 0x0;
    *(uint128_t*)0x7fff001fed78 = 0x67a1650807eb0b94f;
    *(uint128_t*)0x7fff001fed68 = 0x0;
    *(uint128_t*)0x7fff001fed58 = 0x0;
    *(uint128_t*)0x7fff001fed48 = 0x0;
    *(uint8_t*)0x7fff001fed47 = v13870;
    *(uint8_t*)0x7fff001fed46 = v13871;
    *(uint8_t*)0x7fff001fed45 = v13872;
    *(uint8_t*)0x7fff001fed44 = v13873;
    *(uint8_t*)0x7fff001fed43 = v13874;
    *(uint8_t*)0x7fff001fed42 = v13875;
    *(uint8_t*)0x7fff001fed41 = v13876;
    *(uint8_t*)0x7fff001fed3f = v13859;
    *(uint8_t*)0x7fff001fed3e = v13860;
    *(uint8_t*)0x7fff001fed3d = v13861;
    *(uint8_t*)0x7fff001fed3c = v13862;
    *(uint8_t*)0x7fff001fed3b = v13863;
    *(uint8_t*)0x7fff001fed3a = v13864;
    *(uint8_t*)0x7fff001fed39 = v13865;
    *(uint128_t*)0x7fff001fed38 = v14619;
    *(uint128_t*)0x7fff001fed28 = 0x0;
    *(uint8_t*)0x7fff001fed27 = v13829;
    *(uint8_t*)0x7fff001fed26 = v13830;
    *(uint8_t*)0x7fff001fed25 = v13831;
    *(uint8_t*)0x7fff001fed24 = v13832;
    *(uint8_t*)0x7fff001fed23 = v13833;
    *(uint8_t*)0x7fff001fed22 = v13834;
    *(uint8_t*)0x7fff001fed21 = v13835;
    *(uint8_t*)0x7fff001fed1f = v13810;
    *(uint8_t*)0x7fff001fed1e = v13811;
    *(uint8_t*)0x7fff001fed1d = v13812;
    *(uint8_t*)0x7fff001fed1c = v13813;
    *(uint8_t*)0x7fff001fed1b = v13814;
    *(uint8_t*)0x7fff001fed1a = v13815;
    *(uint8_t*)0x7fff001fed19 = v13816;
    *(uint128_t*)0x7fff001fed18 = v14542;
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint128_t*)0x7fff001fed08 = 0x0;
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint8_t*)0x7fff001fecff = 0x87;
    *(uint8_t*)0x7fff001fecfe = 0x44;
    *(uint8_t*)0x7fff001fecfd = 0x85;
    *(uint8_t*)0x7fff001fecfc = 0x15;
    *(uint8_t*)0x7fff001fecfb = 0x44;
    *(uint8_t*)0x7fff001fecfa = 0x59;
    *(uint8_t*)0x7fff001fecf9 = 0x74;
    *(uint128_t*)0x7fff001fecf8 = 0x874485154459741e;

    // 0x14043afcc: call 0x14038d3d8
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x1;
    *(uint8_t*)0x7fff001fecf3 = 0x40;
    *(uint8_t*)0x7fff001fecf2 = 0x43;
    *(uint8_t*)0x7fff001fecf1 = 0xaf;
    *(uint64_t*)0x7fff001fecf0 = 0x14043afd1;

    // 0x1400bc34c: test rax, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1403f412e: call 0x14038d063
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0x41;
    *(uint64_t*)0x7fff001fee38 = 0x1403f4133;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint64_t*)0x7fff001fee48 = v17098;

    // 0x14038d068: movups xmmword ptr [rsp + 0x18], xmm2
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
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
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x0;
    *(uint8_t*)0x7fff001fee64 = 0x0;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x0;
    *(uint8_t*)0x7fff001fee61 = 0x0;
    *(uint128_t*)0x7fff001fee60 = 0x0;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t784;
    *(uint8_t*)0x7fff001fee76 = t785;
    *(uint8_t*)0x7fff001fee75 = t786;
    *(uint8_t*)0x7fff001fee74 = t787;
    *(uint8_t*)0x7fff001fee73 = t788;
    *(uint8_t*)0x7fff001fee72 = t789;
    *(uint8_t*)0x7fff001fee71 = t790;
    *(uint64_t*)0x7fff001fee70 = v17104;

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
    *(uint64_t*)0x7fff001fee88 = v17195;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t791;
    *(uint8_t*)0x7fff001fee96 = t792;
    *(uint8_t*)0x7fff001fee95 = t793;
    *(uint8_t*)0x7fff001fee94 = t794;
    *(uint8_t*)0x7fff001fee93 = t795;
    *(uint8_t*)0x7fff001fee92 = t796;
    *(uint8_t*)0x7fff001fee91 = t797;
    *(uint64_t*)0x7fff001fee90 = v17201;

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
    *(uint8_t*)0x7fff001feecf = t798;
    *(uint8_t*)0x7fff001feece = t799;
    *(uint8_t*)0x7fff001feecd = t800;
    *(uint8_t*)0x7fff001feecc = t801;
    *(uint8_t*)0x7fff001feecb = t802;
    *(uint8_t*)0x7fff001feeca = t803;
    *(uint8_t*)0x7fff001feec9 = t804;
    *(uint64_t*)0x7fff001feec8 = v17192;

    // 0x14038d0a3: push rax
    *(uint64_t*)0x7fff001fee30 = v17130;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint64_t*)0x7fff001feed0 = v17416;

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
    *(uint64_t*)0x7fff001fee30 = v17430;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v17464;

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
    *(uint64_t*)0x7fff001fee28 = v17477;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t805;
    *(uint8_t*)0x7fff001fee26 = t806;
    *(uint8_t*)0x7fff001fee25 = t807;
    *(uint8_t*)0x7fff001fee24 = t808;
    *(uint8_t*)0x7fff001fee23 = t809;
    *(uint8_t*)0x7fff001fee22 = t810;
    *(uint8_t*)0x7fff001fee21 = t811;
    *(uint64_t*)0x7fff001fee20 = v17183;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x0;
    *(uint8_t*)0x7fff001fef04 = 0x1;
    *(uint8_t*)0x7fff001fef03 = 0x40;
    *(uint8_t*)0x7fff001fef02 = 0x0;
    *(uint8_t*)0x7fff001fef01 = 0x3d;
    *(uint64_t*)0x7fff001fef00 = v17539;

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
    *(uint8_t*)0x7fff001fef2f = t812;
    *(uint8_t*)0x7fff001fef2e = t813;
    *(uint8_t*)0x7fff001fef2d = t814;
    *(uint8_t*)0x7fff001fef2c = t815;
    *(uint8_t*)0x7fff001fef2b = t816;
    *(uint8_t*)0x7fff001fef2a = t817;
    *(uint8_t*)0x7fff001fef29 = t818;
    *(uint64_t*)0x7fff001fef28 = v17128;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v17555;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t819;
    *(uint8_t*)0x7fff001fef3e = t820;
    *(uint8_t*)0x7fff001fef3d = t821;
    *(uint8_t*)0x7fff001fef3c = t822;
    *(uint8_t*)0x7fff001fef3b = t823;
    *(uint8_t*)0x7fff001fef3a = t824;
    *(uint8_t*)0x7fff001fef39 = t825;
    *(uint64_t*)0x7fff001fef38 = v17198;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t826;
    *(uint8_t*)0x7fff001fef46 = t827;
    *(uint8_t*)0x7fff001fef45 = t828;
    *(uint8_t*)0x7fff001fef44 = t829;
    *(uint8_t*)0x7fff001fef43 = t830;
    *(uint8_t*)0x7fff001fef42 = t831;
    *(uint8_t*)0x7fff001fef41 = t832;
    *(uint64_t*)0x7fff001fef40 = v17204;

    // 0x14038d108: mov qword ptr [rsp + 0x110], r11
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v17136;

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
    *(uint8_t*)0x7fff001fef67 = t833;
    *(uint8_t*)0x7fff001fef66 = t834;
    *(uint8_t*)0x7fff001fef65 = t835;
    *(uint8_t*)0x7fff001fef64 = t836;
    *(uint8_t*)0x7fff001fef63 = t837;
    *(uint8_t*)0x7fff001fef62 = t838;
    *(uint8_t*)0x7fff001fef61 = t839;
    *(uint64_t*)0x7fff001fef60 = v17186;

    // 0x14038d121: mov qword ptr [rsp + 0x130], r10
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v17142;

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
    *(uint8_t*)0x7fff001fef97 = t840;
    *(uint8_t*)0x7fff001fef96 = t841;
    *(uint8_t*)0x7fff001fef95 = t842;
    *(uint8_t*)0x7fff001fef94 = t843;
    *(uint8_t*)0x7fff001fef93 = t844;
    *(uint8_t*)0x7fff001fef92 = t845;
    *(uint8_t*)0x7fff001fef91 = t846;
    *(uint64_t*)0x7fff001fef90 = v17552;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t847;
    *(uint8_t*)0x7fff001fef9e = t848;
    *(uint8_t*)0x7fff001fef9d = t849;
    *(uint8_t*)0x7fff001fef9c = t850;
    *(uint8_t*)0x7fff001fef9b = t851;
    *(uint8_t*)0x7fff001fef9a = t852;
    *(uint8_t*)0x7fff001fef99 = t853;
    *(uint64_t*)0x7fff001fef98 = v17189;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint64_t*)0x7fff001fefb0 = v17154;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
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
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x1403f413d: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v17826;

    // 0x1416e1934: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v17859;

    // 0x1416e1945: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v17880;

    // 0x141797527: push rbp
    *(uint8_t*)0x7fff001fee37 = t833;
    *(uint8_t*)0x7fff001fee36 = t834;
    *(uint8_t*)0x7fff001fee35 = t835;
    *(uint8_t*)0x7fff001fee34 = t836;
    *(uint8_t*)0x7fff001fee33 = t837;
    *(uint8_t*)0x7fff001fee32 = t838;
    *(uint8_t*)0x7fff001fee31 = t839;
    *(uint64_t*)0x7fff001fee30 = v17186;

    // 0x141797536: mov qword ptr [rbp - 0x98], rax
    *(uint64_t*)0x7fff001fed98 = v17941;

    // 0x14179755d: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v17960;

    // 0x14179756d: cmp r13, rax
    *(bytes<0>*)<sym> = 0x6209d5b70ae9d767;

    // 0x141797573: mov qword ptr [rbp - 0xf8], rcx
    *(uint64_t*)0x7fff001fed38 = v17997;

    // 0x141797586: cmp r13, rax
    *(bytes<0>*)<sym> = 0x6209d5b70ae9d768;

    // 0x1417975ac: mov qword ptr [rbp - 8], rdi
    *(uint64_t*)0x7fff001fee28 = v18027;

    // 0x1417975e7: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x1;
    *(uint8_t*)0x7fff001fedbb = 0x40;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x3d;
    *(uint64_t*)0x7fff001fedb8 = v17954;

    // 0x1417975f3: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t854;
    *(uint8_t*)0x7fff001fedde = t855;
    *(uint8_t*)0x7fff001feddd = t856;
    *(uint8_t*)0x7fff001feddc = t857;
    *(uint8_t*)0x7fff001feddb = t858;
    *(uint8_t*)0x7fff001fedda = t859;
    *(uint8_t*)0x7fff001fedd9 = t860;
    *(uint64_t*)0x7fff001fedd8 = v18130;

    // 0x1417975fc: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v18149;

    // 0x141797608: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v18162;

    // 0x141797614: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v18175;

    // 0x141797620: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t861;
    *(uint8_t*)0x7fff001fed46 = t862;
    *(uint8_t*)0x7fff001fed45 = t863;
    *(uint8_t*)0x7fff001fed44 = t864;
    *(uint8_t*)0x7fff001fed43 = t865;
    *(uint8_t*)0x7fff001fed42 = t866;
    *(uint8_t*)0x7fff001fed41 = t867;
    *(uint64_t*)0x7fff001fed40 = v18188;

    // 0x14179762f: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t868;
    *(uint8_t*)0x7fff001fed56 = t869;
    *(uint8_t*)0x7fff001fed55 = t870;
    *(uint8_t*)0x7fff001fed54 = t871;
    *(uint8_t*)0x7fff001fed53 = t872;
    *(uint8_t*)0x7fff001fed52 = t873;
    *(uint8_t*)0x7fff001fed51 = t874;
    *(uint64_t*)0x7fff001fed50 = v18201;

    // 0x14179763e: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v18214;

    // 0x1417976cb: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v18227;

    // 0x1417976f1: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v18286;

    // 0x141797737: mov qword ptr [rbp - 0xd8], r12
    *(uint64_t*)0x7fff001fed58 = v17822;

    // 0x14179775c: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14179776c: mov qword ptr [rbp - 0x70], r8
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v18567;

    // 0x14179780e: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v18616;

    // 0x141797834: mov qword ptr [rbp - 0x50], rdi
    *(uint64_t*)0x7fff001fede0 = v18705;

    // 0x14179788a: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417978a2: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v18915;

    // 0x14179798f: mov qword ptr [rbp - 0x40], rdi
    *(uint64_t*)0x7fff001fedf0 = v19128;

    // 0x1417979e1: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417979f1: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v19314;

    // 0x141797a31: mov qword ptr [rbp - 0xb0], r10
    *(uint64_t*)0x7fff001fed80 = v18587;

    // 0x141797a6e: mov qword ptr [rbp - 0xd0], rcx
    *(uint64_t*)0x7fff001fed60 = v19457;

    // 0x141797b24: mov qword ptr [rbp - 0xc0], rax
    *(uint64_t*)0x7fff001fed70 = v19672;

    // 0x141797b2e: mov qword ptr [rbp - 0xc8], r14
    *(uint64_t*)0x7fff001fed68 = v19687;

    // 0x141797b47: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v19722;

    // 0x141797b8b: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v19802;

    // 0x141797b99: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v19824;

    // 0x141797c5b: mov qword ptr [rbp - 0xa0], r13
    *(uint64_t*)0x7fff001fed90 = v18987;

    // 0x141797c8e: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141797c9e: mov qword ptr [rbp - 0x90], rax
    *(uint64_t*)0x7fff001feda0 = v20130;

    // 0x141797cd1: mov qword ptr [rbp - 0xb8], rax
    *(uint64_t*)0x7fff001fed78 = v20199;

    // 0x141797d1c: mov qword ptr [rbp - 0x48], r9
    *(uint64_t*)0x7fff001fede8 = v20288;

    // 0x141797df0: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v20533;

    // 0x141797e51: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xab036077c070b0ff;

    // 0x141797ed9: mov qword ptr [rbp - 0x40], rdi
    *(uint64_t*)0x7fff001fedf0 = v20816;

    // 0x141797ee1: mov qword ptr [rbp - 0xa8], rbx
    *(uint64_t*)0x7fff001fed88 = v20704;

    // 0x141797f46: mov qword ptr [rbp - 8], r14
    *(uint8_t*)0x7fff001fee2f = 0xe9;
    *(uint8_t*)0x7fff001fee2e = 0x51;
    *(uint8_t*)0x7fff001fee2c = 0xb6;
    *(uint8_t*)0x7fff001fee2b = 0xf9;
    *(uint8_t*)0x7fff001fee2a = 0xe;
    *(uint8_t*)0x7fff001fee29 = 0x89;
    *(uint64_t*)0x7fff001fee28 = v20964;

    // 0x141797f5a: mov qword ptr [rbp - 0x10], r10
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v20937;

    // 0x141797f98: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v21097;

    // 0x141797fd3: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v21150;

    // 0x141798022: mov qword ptr [rbp - 0x30], rbx
    *(uint64_t*)0x7fff001fee00 = v21252;

    // 0x141798030: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = 0x87;
    *(uint8_t*)0x7fff001fedb6 = 0x44;
    *(uint8_t*)0x7fff001fedb5 = 0x85;
    *(uint8_t*)0x7fff001fedb4 = 0x15;
    *(uint8_t*)0x7fff001fedb3 = 0x44;
    *(uint8_t*)0x7fff001fedb2 = 0x59;
    *(uint8_t*)0x7fff001fedb1 = 0x74;
    *(uint64_t*)0x7fff001fedb0 = v21283;

    // 0x141798077: mov qword ptr [rbp - 0x68], r12
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v20946;

    // 0x14179807e: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v21375;

    // 0x141798089: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = t875;
    *(uint8_t*)0x7fff001fee0e = t876;
    *(uint8_t*)0x7fff001fee0d = t877;
    *(uint8_t*)0x7fff001fee0c = t878;
    *(uint8_t*)0x7fff001fee0b = t879;
    *(uint8_t*)0x7fff001fee0a = t880;
    *(uint8_t*)0x7fff001fee09 = t881;
    *(uint64_t*)0x7fff001fee08 = v21397;

    // 0x14179812d: cmp eax, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141798166: mov dword ptr [rbp - 0x60], edx
    *(uint32_t*)0x7fff001fedd0 = 0xa0;

    // 0x14179816c: cmp ebx, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141798191: cmp ecx, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141798197: cmp esi, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417981b0: cmp r13d, r15d
    *(bytes<0>*)<sym> = 0x32629d;

    // 0x1417981cd: cmp r11d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417981e8: mov qword ptr [rdi + rax], rsi
    *(uint8_t*)0x7fff001fedaf = 0xae;
    *(uint8_t*)0x7fff001fedae = 0xf3;
    *(uint8_t*)0x7fff001fedad = 0x4f;
    *(uint8_t*)0x7fff001fedac = 0x73;
    *(uint8_t*)0x7fff001fedab = 0xb5;
    *(uint8_t*)0x7fff001fedaa = 0x10;
    *(uint8_t*)0x7fff001feda9 = 0x20;
    *(uint64_t*)0x7fff001feda8 = v21906;

    // 0x1417981ee: cmp dword ptr [rbp - 0x60], edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417981fc: mov qword ptr [r12], r8
    *(uint8_t*)0x7fff001fee47 = 0xa0;
    *(uint8_t*)0x7fff001fee46 = 0x33;
    *(uint8_t*)0x7fff001fee45 = 0x93;
    *(uint8_t*)0x7fff001fee44 = 0xf4;
    *(uint8_t*)0x7fff001fee43 = 0x2c;
    *(uint8_t*)0x7fff001fee42 = 0x90;
    *(uint8_t*)0x7fff001fee41 = 0x3a;
    *(uint64_t*)0x7fff001fee40 = v21938;

    // 0x141798204: mov qword ptr [r12 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = 0x87;
    *(uint8_t*)0x7fff001fee4e = 0x44;
    *(uint8_t*)0x7fff001fee4d = 0x85;
    *(uint8_t*)0x7fff001fee4c = 0x15;
    *(uint8_t*)0x7fff001fee4b = 0x44;
    *(uint8_t*)0x7fff001fee4a = 0x59;
    *(uint8_t*)0x7fff001fee49 = 0x74;
    *(uint64_t*)0x7fff001fee48 = v21951;

    // 0x14179820d: mov qword ptr [r12 + 0x88], rdx
    *(uint8_t*)0x7fff001feecf = t882;
    *(uint8_t*)0x7fff001feece = t883;
    *(uint8_t*)0x7fff001feecd = t884;
    *(uint8_t*)0x7fff001feecc = t885;
    *(uint8_t*)0x7fff001feecb = t886;
    *(uint8_t*)0x7fff001feeca = t887;
    *(uint8_t*)0x7fff001feec9 = t888;
    *(uint64_t*)0x7fff001feec8 = v21964;

    // 0x141798218: mov qword ptr [r12 + 0xf0], r9
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v21493;

    // 0x141798225: test ecx, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141798274: mov qword ptr [r12 + 0x158], rdx
    *(uint8_t*)0x7fff001fef9f = t889;
    *(uint8_t*)0x7fff001fef9e = t890;
    *(uint8_t*)0x7fff001fef9d = t891;
    *(uint8_t*)0x7fff001fef9c = t892;
    *(uint8_t*)0x7fff001fef9b = t893;
    *(uint8_t*)0x7fff001fef9a = t894;
    *(uint8_t*)0x7fff001fef99 = t895;
    *(uint64_t*)0x7fff001fef98 = v22083;

    // 0x1417982b8: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t896;
    *(uint8_t*)0x7fff001fefb6 = t897;
    *(uint8_t*)0x7fff001fefb5 = t898;
    *(uint8_t*)0x7fff001fefb4 = t899;
    *(uint8_t*)0x7fff001fefb3 = t900;
    *(uint8_t*)0x7fff001fefb2 = t901;
    *(uint8_t*)0x7fff001fefb1 = t902;
    *(uint64_t*)0x7fff001fefb0 = v22156;

    // 0x141798371: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = 0x93;
    *(uint8_t*)0x7fff001fefde = 0xa5;
    *(uint8_t*)0x7fff001fefdd = 0x6d;
    *(uint8_t*)0x7fff001fefdc = 0x54;
    *(uint8_t*)0x7fff001fefdb = 0x55;
    *(uint8_t*)0x7fff001fefda = 0xf0;
    *(uint8_t*)0x7fff001fefd9 = 0x6d;
    *(uint64_t*)0x7fff001fefd8 = v22357;

    // 0x1409d5bee: push rbp
    *(uint8_t*)0x7fff001fee37 = t903;
    *(uint8_t*)0x7fff001fee36 = t904;
    *(uint8_t*)0x7fff001fee35 = t905;
    *(uint8_t*)0x7fff001fee34 = t906;
    *(uint8_t*)0x7fff001fee33 = t907;
    *(uint8_t*)0x7fff001fee32 = t908;
    *(uint8_t*)0x7fff001fee31 = t909;
    *(uint64_t*)0x7fff001fee30 = v22515;

    // 0x1409d5c01: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t910;
    *(uint8_t*)0x7fff001fed7e = t911;
    *(uint8_t*)0x7fff001fed7d = t912;
    *(uint8_t*)0x7fff001fed7c = t913;
    *(uint8_t*)0x7fff001fed7b = t914;
    *(uint8_t*)0x7fff001fed7a = t915;
    *(uint8_t*)0x7fff001fed79 = t916;
    *(uint64_t*)0x7fff001fed78 = v22542;

    // 0x1409d5c19: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t917;
    *(uint8_t*)0x7fff001fed96 = t918;
    *(uint8_t*)0x7fff001fed95 = t919;
    *(uint8_t*)0x7fff001fed94 = t920;
    *(uint8_t*)0x7fff001fed93 = t921;
    *(uint8_t*)0x7fff001fed92 = t922;
    *(uint8_t*)0x7fff001fed91 = t923;
    *(uint64_t*)0x7fff001fed90 = v22557;

    // 0x1409d5c31: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t924;
    *(uint8_t*)0x7fff001fee06 = t925;
    *(uint8_t*)0x7fff001fee05 = t926;
    *(uint8_t*)0x7fff001fee04 = t927;
    *(uint8_t*)0x7fff001fee03 = t928;
    *(uint8_t*)0x7fff001fee02 = t929;
    *(uint8_t*)0x7fff001fee01 = t930;
    *(uint64_t*)0x7fff001fee00 = v22578;

    // 0x1409d5c51: cmp r14, rax
    *(bytes<0>*)<sym> = 0x36894e6fcd691bd9;

    // 0x1409d5c57: mov byte ptr [rbp - 3], bl
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x1409d5c66: cmp r14, rax
    *(bytes<0>*)<sym> = 0x36894e6fcd691bda;

    // 0x1409d5c6d: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v22638;

    // 0x1409d5c8e: cmp r14, rax
    *(bytes<0>*)<sym> = 0xff71c993f45530b3;

    // 0x1409d5c95: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v22681;

    // 0x1409d5ca8: cmp r14, rax
    *(bytes<0>*)<sym> = 0xff71c993f45530b4;

    // 0x1409d5cb2: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v22711;

    // 0x1409d5cf3: mov qword ptr [rbp - 0x1f0], r8
    *(uint8_t*)0x7fff001fec47 = 0xa0;
    *(uint8_t*)0x7fff001fec46 = 0x8a;
    *(uint8_t*)0x7fff001fec45 = 0x97;
    *(uint8_t*)0x7fff001fec44 = 0xc8;
    *(uint8_t*)0x7fff001fec43 = 0x8;
    *(uint8_t*)0x7fff001fec42 = 0x57;
    *(uint8_t*)0x7fff001fec41 = 0xd7;
    *(uint64_t*)0x7fff001fec40 = v22789;

    // 0x1409d5d09: mov qword ptr [rbp - 0x1e0], rdx
    *(uint8_t*)0x7fff001fec57 = 0x0;
    *(uint8_t*)0x7fff001fec56 = 0x0;
    *(uint8_t*)0x7fff001fec55 = 0x0;
    *(uint8_t*)0x7fff001fec54 = 0x0;
    *(uint8_t*)0x7fff001fec53 = 0x0;
    *(uint8_t*)0x7fff001fec52 = 0x0;
    *(uint8_t*)0x7fff001fec51 = 0x0;
    *(uint64_t*)0x7fff001fec50 = v22816;

    // 0x1409d5d17: mov qword ptr [rbp - 0x1e8], rax
    *(uint8_t*)0x7fff001fec4f = 0x0;
    *(uint8_t*)0x7fff001fec4e = 0x0;
    *(uint8_t*)0x7fff001fec4d = 0x0;
    *(uint8_t*)0x7fff001fec4c = 0x0;
    *(uint8_t*)0x7fff001fec4b = 0x0;
    *(uint8_t*)0x7fff001fec4a = 0x0;
    *(uint8_t*)0x7fff001fec49 = 0x0;
    *(uint64_t*)0x7fff001fec48 = v22835;

    // 0x1409d5d22: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = 0xa0;
    *(uint8_t*)0x7fff001fed16 = 0x33;
    *(uint8_t*)0x7fff001fed15 = 0x93;
    *(uint8_t*)0x7fff001fed14 = 0xf4;
    *(uint8_t*)0x7fff001fed13 = 0x2c;
    *(uint8_t*)0x7fff001fed12 = 0x90;
    *(uint8_t*)0x7fff001fed11 = 0x3a;
    *(uint64_t*)0x7fff001fed10 = v22856;

    // 0x1409d5d2e: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x87;
    *(uint8_t*)0x7fff001fed6e = 0x44;
    *(uint8_t*)0x7fff001fed6d = 0x85;
    *(uint8_t*)0x7fff001fed6c = 0x15;
    *(uint8_t*)0x7fff001fed6b = 0x44;
    *(uint8_t*)0x7fff001fed6a = 0x59;
    *(uint8_t*)0x7fff001fed69 = 0x74;
    *(uint64_t*)0x7fff001fed68 = v22869;

    // 0x1409d5d3a: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t931;
    *(uint8_t*)0x7fff001fed5e = t932;
    *(uint8_t*)0x7fff001fed5d = t933;
    *(uint8_t*)0x7fff001fed5c = t934;
    *(uint8_t*)0x7fff001fed5b = t935;
    *(uint8_t*)0x7fff001fed5a = t936;
    *(uint8_t*)0x7fff001fed59 = t937;
    *(uint64_t*)0x7fff001fed58 = v22882;

    // 0x1409d5d46: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x60;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x4;
    *(uint64_t*)0x7fff001fed60 = v22895;

    // 0x1409d5d52: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t938;
    *(uint8_t*)0x7fff001fedd6 = t939;
    *(uint8_t*)0x7fff001fedd5 = t940;
    *(uint8_t*)0x7fff001fedd4 = t941;
    *(uint8_t*)0x7fff001fedd3 = t942;
    *(uint8_t*)0x7fff001fedd2 = t943;
    *(uint8_t*)0x7fff001fedd1 = t944;
    *(uint64_t*)0x7fff001fedd0 = v22908;

    // 0x1409d5d5e: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x1;
    *(uint8_t*)0x7fff001fed3b = 0x40;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x3d;
    *(uint64_t*)0x7fff001fed38 = v22921;

    // 0x1409d5d6d: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v22934;

    // 0x1409d5d7c: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v22947;

    // 0x1409d5d8b: mov qword ptr [rbp - 0x1b0], rax
    *(uint8_t*)0x7fff001fec87 = t945;
    *(uint8_t*)0x7fff001fec86 = t946;
    *(uint8_t*)0x7fff001fec85 = t947;
    *(uint8_t*)0x7fff001fec84 = t948;
    *(uint8_t*)0x7fff001fec83 = t949;
    *(uint8_t*)0x7fff001fec82 = t950;
    *(uint8_t*)0x7fff001fec81 = t951;
    *(uint64_t*)0x7fff001fec80 = v22960;

    // 0x1409d5d9a: mov qword ptr [rbp - 0x1b8], rax
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint64_t*)0x7fff001fec78 = v22973;

    // 0x1409d5da9: mov qword ptr [rbp - 0x1c0], rax
    *(uint8_t*)0x7fff001fec77 = t952;
    *(uint8_t*)0x7fff001fec76 = t953;
    *(uint8_t*)0x7fff001fec75 = t954;
    *(uint8_t*)0x7fff001fec74 = t955;
    *(uint8_t*)0x7fff001fec73 = t956;
    *(uint8_t*)0x7fff001fec72 = t957;
    *(uint8_t*)0x7fff001fec71 = t958;
    *(uint64_t*)0x7fff001fec70 = v22986;

    // 0x1409d5db8: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t959;
    *(uint8_t*)0x7fff001fed36 = t960;
    *(uint8_t*)0x7fff001fed35 = t961;
    *(uint8_t*)0x7fff001fed34 = t962;
    *(uint8_t*)0x7fff001fed33 = t963;
    *(uint8_t*)0x7fff001fed32 = t964;
    *(uint8_t*)0x7fff001fed31 = t965;
    *(uint64_t*)0x7fff001fed30 = v22999;

    // 0x1409d5dc7: mov qword ptr [rbp - 0x1c8], rax
    *(uint8_t*)0x7fff001fec6f = t966;
    *(uint8_t*)0x7fff001fec6e = t967;
    *(uint8_t*)0x7fff001fec6d = t968;
    *(uint8_t*)0x7fff001fec6c = t969;
    *(uint8_t*)0x7fff001fec6b = t970;
    *(uint8_t*)0x7fff001fec6a = t971;
    *(uint8_t*)0x7fff001fec69 = t972;
    *(uint64_t*)0x7fff001fec68 = v23012;

    // 0x1409d5dd6: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t973;
    *(uint8_t*)0x7fff001fedee = t974;
    *(uint8_t*)0x7fff001feded = t975;
    *(uint8_t*)0x7fff001fedec = t976;
    *(uint8_t*)0x7fff001fedeb = t977;
    *(uint8_t*)0x7fff001fedea = t978;
    *(uint8_t*)0x7fff001fede9 = t979;
    *(uint64_t*)0x7fff001fede8 = v23025;

    // 0x1409d5de2: mov qword ptr [rbp - 0x1d8], rax
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x0;
    *(uint8_t*)0x7fff001fec5c = 0x0;
    *(uint8_t*)0x7fff001fec5b = 0x0;
    *(uint8_t*)0x7fff001fec5a = 0x0;
    *(uint8_t*)0x7fff001fec59 = 0x0;
    *(uint64_t*)0x7fff001fec58 = v23038;

    // 0x1409d5df1: mov qword ptr [rbp - 0x1d0], rax
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x0;
    *(uint8_t*)0x7fff001fec64 = 0x0;
    *(uint8_t*)0x7fff001fec63 = 0x0;
    *(uint8_t*)0x7fff001fec62 = 0x0;
    *(uint8_t*)0x7fff001fec61 = 0x0;
    *(uint64_t*)0x7fff001fec60 = v23051;

    // 0x1409d5e00: mov qword ptr [rbp - 0x1f8], rax
    *(uint8_t*)0x7fff001fec3f = t980;
    *(uint8_t*)0x7fff001fec3e = t981;
    *(uint8_t*)0x7fff001fec3d = t982;
    *(uint8_t*)0x7fff001fec3c = t983;
    *(uint8_t*)0x7fff001fec3b = t984;
    *(uint8_t*)0x7fff001fec3a = t985;
    *(uint8_t*)0x7fff001fec39 = t986;
    *(uint64_t*)0x7fff001fec38 = v23064;

    // 0x1409d5e23: movdqu xmmword ptr [rcx + rdi], xmm0
    *(uint8_t*)0x7fff001ff10f = 0x0;
    *(uint8_t*)0x7fff001ff10e = 0x0;
    *(uint8_t*)0x7fff001ff10d = 0x0;
    *(uint8_t*)0x7fff001ff10c = 0x0;
    *(uint8_t*)0x7fff001ff10b = 0x0;
    *(uint8_t*)0x7fff001ff10a = 0x0;
    *(uint8_t*)0x7fff001ff109 = 0x0;
    *(uint8_t*)0x7fff001ff108 = 0x0;
    *(uint8_t*)0x7fff001ff107 = 0x0;
    *(uint8_t*)0x7fff001ff106 = 0x0;
    *(uint8_t*)0x7fff001ff105 = 0x0;
    *(uint8_t*)0x7fff001ff104 = 0x0;
    *(uint8_t*)0x7fff001ff103 = 0x0;
    *(uint8_t*)0x7fff001ff102 = 0x0;
    *(uint8_t*)0x7fff001ff101 = 0x0;
    *(uint128_t*)0x7fff001ff100 = 0x0;

    // 0x1409d5e5c: movdqu xmmword ptr [rdi + rcx], xmm0
    *(uint8_t*)0x7fff001ff0ff = 0x0;
    *(uint8_t*)0x7fff001ff0fe = 0x0;
    *(uint8_t*)0x7fff001ff0fd = 0x0;
    *(uint8_t*)0x7fff001ff0fc = 0x0;
    *(uint8_t*)0x7fff001ff0fb = 0x0;
    *(uint8_t*)0x7fff001ff0fa = 0x0;
    *(uint8_t*)0x7fff001ff0f9 = 0x0;
    *(uint8_t*)0x7fff001ff0f8 = 0x0;
    *(uint8_t*)0x7fff001ff0f7 = 0x0;
    *(uint8_t*)0x7fff001ff0f6 = 0x0;
    *(uint8_t*)0x7fff001ff0f5 = 0x0;
    *(uint8_t*)0x7fff001ff0f4 = 0x0;
    *(uint8_t*)0x7fff001ff0f3 = 0x0;
    *(uint8_t*)0x7fff001ff0f2 = 0x0;
    *(uint8_t*)0x7fff001ff0f1 = 0x0;
    *(uint128_t*)0x7fff001ff0f0 = 0x0;

    // 0x1409d5e95: movdqu xmmword ptr [rdi + rcx], xmm0
    *(uint8_t*)0x7fff001ff0ef = 0x0;
    *(uint8_t*)0x7fff001ff0ee = 0x0;
    *(uint8_t*)0x7fff001ff0ed = 0x0;
    *(uint8_t*)0x7fff001ff0ec = 0x0;
    *(uint8_t*)0x7fff001ff0eb = 0x0;
    *(uint8_t*)0x7fff001ff0ea = 0x0;
    *(uint8_t*)0x7fff001ff0e9 = 0x0;
    *(uint8_t*)0x7fff001ff0e8 = 0x0;
    *(uint8_t*)0x7fff001ff0e7 = 0x0;
    *(uint8_t*)0x7fff001ff0e6 = 0x0;
    *(uint8_t*)0x7fff001ff0e5 = 0x0;
    *(uint8_t*)0x7fff001ff0e4 = 0x0;
    *(uint8_t*)0x7fff001ff0e3 = 0x0;
    *(uint8_t*)0x7fff001ff0e2 = 0x0;
    *(uint8_t*)0x7fff001ff0e1 = 0x0;
    *(uint128_t*)0x7fff001ff0e0 = 0x0;

    // 0x1409d5edd: mov dword ptr [r8 + rcx], edi
    *(uint8_t*)0x7fff001ff11b = 0x0;
    *(uint8_t*)0x7fff001ff11a = 0x0;
    *(uint8_t*)0x7fff001ff119 = 0x0;
    *(uint8_t*)0x7fff001ff118 = 0x0;
    *(uint32_t*)0x7fff001ff118 = 0x0;

    // 0x1409d5f08: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x7f;
    *(uint8_t*)0x7fff001fee1c = 0xff;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x1f;
    *(uint8_t*)0x7fff001fee19 = 0xf0;
    *(uint64_t*)0x7fff001fee18 = v22726;

    // 0x1409d5f1c: mov qword ptr [rbp - 0x40], r14
    *(uint8_t*)0x7fff001fedf7 = 0x93;
    *(uint8_t*)0x7fff001fedf6 = 0xa5;
    *(uint8_t*)0x7fff001fedf5 = 0x6d;
    *(uint8_t*)0x7fff001fedf4 = 0x54;
    *(uint8_t*)0x7fff001fedf3 = 0x55;
    *(uint8_t*)0x7fff001fedf2 = 0xf0;
    *(uint8_t*)0x7fff001fedf1 = 0x6d;
    *(uint64_t*)0x7fff001fedf0 = v22603;

    // 0x1409d5f48: mov qword ptr [rbp - 0x1a8], r12
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x7f;
    *(uint8_t*)0x7fff001fec8c = 0xff;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x1f;
    *(uint8_t*)0x7fff001fec89 = 0xee;
    *(uint64_t*)0x7fff001fec88 = v21936;

    // 0x1409d5fa6: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0xff;
    *(uint8_t*)0x7fff001fee16 = 0xff;
    *(uint8_t*)0x7fff001fee15 = 0xff;
    *(uint8_t*)0x7fff001fee14 = 0xff;
    *(uint8_t*)0x7fff001fee13 = 0xff;
    *(uint8_t*)0x7fff001fee12 = 0xff;
    *(uint8_t*)0x7fff001fee11 = 0xfc;
    *(uint64_t*)0x7fff001fee10 = v23535;

    // 0x1409d5fcf: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v23591;

    // 0x1409d6005: mov qword ptr [rcx + r15], r11
    *(uint8_t*)0x7fff001ff117 = 0x0;
    *(uint8_t*)0x7fff001ff116 = 0x0;
    *(uint8_t*)0x7fff001ff115 = 0x0;
    *(uint8_t*)0x7fff001ff114 = 0x0;
    *(uint8_t*)0x7fff001ff113 = 0x0;
    *(uint8_t*)0x7fff001ff112 = 0x0;
    *(uint8_t*)0x7fff001ff111 = 0x0;
    *(uint64_t*)0x7fff001ff110 = v23403;

    // 0x1409d6013: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = 0x50;
    *(uint8_t*)0x7fff001fede6 = 0x42;
    *(uint8_t*)0x7fff001fede5 = 0x65;
    *(uint8_t*)0x7fff001fede4 = 0xc2;
    *(uint8_t*)0x7fff001fede3 = 0x79;
    *(uint8_t*)0x7fff001fede2 = 0xb3;
    *(uint8_t*)0x7fff001fede1 = 0x84;
    *(uint64_t*)0x7fff001fede0 = v23573;

    // 0x1409d6029: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v23702;

    // 0x1409d6075: cmp r12, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409d607b: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v23806;

    // 0x1409d608d: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v23823;

    // 0x1409d60e9: mov qword ptr [rbp - 0x108], r13
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v23077;

    // 0x1409d6104: mov qword ptr [rax + rbx], r11
    *(uint8_t*)0x7fff001ff18f = 0x0;
    *(uint8_t*)0x7fff001ff18e = 0x0;
    *(uint8_t*)0x7fff001ff18d = 0x0;
    *(uint8_t*)0x7fff001ff18c = 0x0;
    *(uint8_t*)0x7fff001ff18b = 0x0;
    *(uint8_t*)0x7fff001ff18a = 0x0;
    *(uint8_t*)0x7fff001ff189 = 0x0;
    *(uint64_t*)0x7fff001ff188 = v23977;

    // 0x1409d617c: mov qword ptr [rbp - 0x1a0], rax
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v24104;

    // 0x1409d61bb: mov qword ptr [rbp - 0x198], rax
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v24168;

    // 0x1409d620c: mov qword ptr [rbp - 0x190], rdx
    *(uint8_t*)0x7fff001feca7 = t987;
    *(uint8_t*)0x7fff001feca6 = t988;
    *(uint8_t*)0x7fff001feca5 = t989;
    *(uint8_t*)0x7fff001feca4 = t990;
    *(uint8_t*)0x7fff001feca3 = t991;
    *(uint8_t*)0x7fff001feca2 = t992;
    *(uint8_t*)0x7fff001feca1 = t993;
    *(uint64_t*)0x7fff001feca0 = v24240;

    // 0x1409d624f: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = t994;
    *(uint8_t*)0x7fff001fee06 = t995;
    *(uint8_t*)0x7fff001fee05 = t996;
    *(uint8_t*)0x7fff001fee04 = t997;
    *(uint8_t*)0x7fff001fee03 = t998;
    *(uint8_t*)0x7fff001fee02 = t999;
    *(uint8_t*)0x7fff001fee01 = t1000;
    *(uint64_t*)0x7fff001fee00 = v24312;

    // 0x1409d628b: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v24382;

    // 0x1409d62c7: mov qword ptr [rbp - 0x188], rax
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v24444;
```
