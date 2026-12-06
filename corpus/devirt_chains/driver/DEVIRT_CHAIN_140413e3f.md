# Devirtualized pseudocode — chain driver_140413e3f

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140413e3f` |
| seed | `0xbfb34afc727ff52f` |
| insns_emulated | `3968` |
| expected_insns | `1008` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xa4886b32d6c492f6` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1142 |
| raw mem_writes | 7532 |
| stmts after lifting | 3580 |
| constant-only writes before fold | 1955 |
| constant-only writes after fold  | 1955 |
| byte-stores coalesced | 249 |
| stmts killed by DCE | 1343 |
| CSE duplicate RHS avoided | 69 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.51 |

## Final register state (meta.final_regs)

```
   rax = 0xeae7d925cf485c72
   rcx = 0x86d5a0c7e6e0c498
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feef8
   rip = 0xa4886b32d6c492f8
```

## CSE common sub-expressions

```
    t1 = (v2871 - v2869)
    t2 = (v2883 + v2873)
    t3 = (v2898 + v2890)
    t4 = (v3006 + v2873)
    t5 = (v3021 + v3013)
    t6 = (v3056 + v2873)
    t7 = (v3071 + v3063)
    t8 = (v3106 + v2873)
    t9 = (v3121 + v3113)
   t10 = (v3156 + v2873)
   t11 = (v3171 + v3163)
   t12 = (v3251 + v2846)
   t13 = -(v3277)
   t14 = (v3279 - v3209)
   t15 = (v3308 + v3298)
   t16 = (v3258 + v3298)
   t17 = (v3324 - v3332)
   t18 = (v3355 + v3347)
   t19 = (v3209 + v2955)
   t20 = (v3365 + v3332)
   t21 = (v3373 + v3381)
   t22 = (v3487 * v2831)
   t23 = (v3479 + v3489)
   t24 = (v3546 - v3501)
   t25 = (v3562 + v3554)
   t26 = (v3572 + v3501)
   t27 = (v3576 + v2782)
   t28 = (v3584 + 0xfffffffffffffee0)
   t29 = -(v3576)
   t30 = (v4393 ^ v4389)
   t31 = (v4395 * v4389)
   t32 = (v4406 >> 0x3c)
   t33 = (v4415 >> 0x20)
   t34 = (v4417 >> (zext<64>(extract<7:0>(v4408)) & 0x3f))
   t35 = (v4424 ^ v4402)
   t36 = (v4450 * v4389)
   t37 = (v4463 ^ v4461)
   t38 = (v4465 * v4461)
   t39 = (v4476 >> 0x3c)
   t40 = (v4485 >> 0x20)
   t41 = (v4487 >> (zext<64>(extract<7:0>(v4478)) & 0x3f))
   t42 = (v4494 ^ v4472)
   t43 = (v4510 ^ v4508)
   t44 = (v4512 * v4508)
   t45 = (v4523 >> 0x3c)
   t46 = (v4532 >> 0x20)
   t47 = (v4534 >> (zext<64>(extract<7:0>(v4525)) & 0x3f))
   t48 = (v4501 * v4461)
   t49 = (v4541 ^ v4519)
   t50 = (v4552 * v4508)
   t51 = (v4559 ^ v4548)
   t52 = (v4572 ^ v4570)
   t53 = (v4574 * v4570)
   t54 = (v4585 >> 0x3c)
   t55 = (v4594 >> 0x20)
   t56 = (v4596 >> (zext<64>(extract<7:0>(v4587)) & 0x3f))
   t57 = (v4610 ^ v4563)
   t58 = (v4603 ^ v4581)
   t59 = (v4619 * v4570)
   t60 = (v4626 ^ v4548)
   t61 = (v4637 ^ v4630)
   t62 = (v4457 ^ v4548)
   t63 = (v4686 + v4668)
   t64 = (v4639 | v4612)
   t65 = concat(0x0, ((v4708 == 1) ? 0x1 : 0x0))
   t66 = (v4714 ^ v4712)
   t67 = (v4716 * v4712)
   t68 = (v4727 >> 0x3c)
   t69 = (v4736 >> 0x20)
   t70 = (v4738 >> (zext<64>(extract<7:0>(v4729)) & 0x3f))
   t71 = (v4745 ^ v4723)
   t72 = (v4752 * v4712)
   t73 = (v4759 ^ v4548)
   t74 = concat(0x0, ((v4778 == 1) ? 0x1 : 0x0))
   t75 = zext<?>(v4786)
   t76 = (v4688 * v4794)
   t77 = (v5046 - v5020)
   t78 = (v5056 + v5020)
   t79 = (v5268 - v5260)
   t80 = (v5278 + v5270)
   t81 = (v5400 - v5332)
   t82 = (v5358 - v5332)
   t83 = (v5427 - v5423)
   t84 = (v5445 ^ v5443)
   t85 = (v5447 * v5443)
   t86 = (v5458 >> 0x3c)
   t87 = (v5467 >> 0x20)
   t88 = (v5469 >> (zext<64>(extract<7:0>(v5460)) & 0x3f))
   t89 = (v5483 + v5435)
   t90 = (v5476 ^ v5454)
   t91 = (v5493 * v5443)
   t92 = (v5506 ^ v5504)
   t93 = (v5508 * v5504)
   t94 = (v5519 >> 0x3c)
   t95 = (v5528 >> 0x20)
   t96 = (v5530 >> (zext<64>(extract<7:0>(v5521)) & 0x3f))
   t97 = (v5537 ^ v5515)
   t98 = (v5544 * v5504)
   t99 = (v5551 ^ v5500)
  t100 = (v5562 ^ v5555)
  t101 = (v5573 ^ v5571)
  t102 = (v5575 * v5571)
  t103 = (v5586 >> 0x3c)
  t104 = (v5595 >> 0x20)
  t105 = (v5597 >> (zext<64>(extract<7:0>(v5588)) & 0x3f))
  t106 = (v5604 ^ v5582)
  t107 = (v5611 * v5571)
  t108 = (v5618 ^ v5500)
  t109 = (v5631 ^ v5629)
  t110 = (v5633 * v5629)
  t111 = (v5644 >> 0x3c)
  t112 = (v5653 >> 0x20)
  t113 = (v5655 >> (zext<64>(extract<7:0>(v5646)) & 0x3f))
  t114 = (v5669 ^ v5622)
  t115 = (v5671 | v5564)
  t116 = (v5662 ^ v5640)
  t117 = (v5685 * v5629)
  t118 = (v5692 ^ v5500)
  t119 = (v5703 ^ v5696)
  t120 = (v5423 + v5712)
  t121 = (v5738 + v5332)
  t122 = (v5748 - v5740)
  t123 = (v5705 | v5678)
  t124 = concat(0x0, ((v5787 == 1) ? 0x1 : 0x0))
  t125 = (v5795 ^ v5793)
  t126 = (v5797 * v5793)
  t127 = (v5808 >> 0x3c)
  t128 = (v5817 >> 0x20)
  t129 = (v5819 >> (zext<64>(extract<7:0>(v5810)) & 0x3f))
  t130 = zext<?>(v5850)
  t131 = (v5826 ^ v5804)
  t132 = (v5858 * v5793)
  t133 = (v5865 ^ v5500)
  t134 = (v5869 - v5332)
  t135 = (v5876 - v5423)
  t136 = (v5884 - v5712)
  t137 = (v5892 - v5771)
  t138 = (v5908 + v5900)
  t139 = (v5740 + v2792)
  t140 = (v5918 + v5771)
  t141 = (v5910 * v5851)
  t142 = (v5926 + v5951)
  t143 = (v5953 + v5934)
  t144 = (v6009 - v6011)
  t145 = (v6023 * v6013)
  t146 = (v6079 - v6025)
  t147 = (v6072 + v6081)
  t148 = (v6025 + v6099)
  t149 = (v6011 + v6103)
  t150 = (v6013 - v6103)
  t151 = (v6081 - v6099)
  t152 = (v6111 + v6169)
  t153 = (v6119 - v6169)
  t154 = (v6189 + v6153)
  t155 = (v6204 - v6165)
  t156 = (v6212 - v6224)
  t157 = (v6236 + v6228)
  t158 = (v6171 + v6224)
  t159 = (v6254 - v6224)
  t160 = (v6268 + v6264)
  t161 = (v6256 - v6264)
  t162 = (v6278 * v5938)
  t163 = (v6286 + v6270)
  t164 = (v6320 - v6313)
  t165 = (v6322 + v6330)
  t166 = (v6364 * v6021)
  t167 = (v6313 + v6366)
  t168 = (v6330 - v6370)
  t169 = (v6357 + v6378)
  t170 = (v6366 + v6394)
  t171 = (v6332 - v6398)
  t172 = (v6431 - v6394)
  t173 = (v6406 - v6453)
  t174 = zext<?>(v6497)
  t175 = zext<?>(v6500)
  t176 = zext<?>(v6510)
  t177 = zext<?>(v6513)
  t178 = zext<?>(v6521)
  t179 = zext<?>(v6530)
  t180 = zext<?>(v6539)
  t181 = zext<?>(v6547)
  t182 = zext<?>(v6556)
  t183 = zext<?>(v6559)
  t184 = zext<?>(v6568)
  t185 = (v6576 >> 0x1c)
  t186 = zext<?>(v6585)
  t187 = zext<?>(v6588)
  t188 = (v6596 >> 0x1b)
  t189 = zext<?>(v6605)
  t190 = concat(0x0, (((~(v6622) & ~(v6626)) == 1) ? 0x1 : 0x0))
  t191 = zext<?>(v6638)
  t192 = zext<?>(v6649)
  t193 = zext<?>(v6658)
  t194 = (v6659 << 0x1c)
  t195 = (v6569 | v6669)
  t196 = zext<?>(v6683)
  t197 = zext<?>(v6691)
  t198 = (v6699 >> 0x38)
  t199 = (v6495 >> 0x37)
  t200 = concat(extract<63:8>(v6708), (extract<7:0>(v6708) & 0x24))
  t201 = concat(extract<63:8>(v6669), (((~(v6724) & ~(v6728)) == 1) ? 0x1 : 0x0))
  t202 = zext<?>(v6732)
  t203 = zext<?>(v6740)
  t204 = concat(extract<63:8>(v6741), ((v6754 == 1) ? 0x1 : 0x0))
  t205 = concat(0x0, ((((~(v6622) & ~(v6626)) == 1) ? 0x1 : 0x0) & ((v6754 == 1) ? 0x1 : 0x0)))
  t206 = concat(0x0, (((((~(v6622) & ~(v6626)) == 1) ? 0x1 : 0x0) & ((v6754 == 1) ? 0x1 : 0x0)) | (((~(v6724) & ~(v6728)) == 1) ? 0x1 : 0x0)))
  t207 = concat(0x0, ((((((~(v6622) & ~(v6626)) == 1) ? 0x1 : 0x0) & ((v6754 == 1) ? 0x1 : 0x0)) | (((~(v6724) & ~(v6728)) == 1) ? 0x1 : 0x0)) | (extract<7:0>(v6708) & 0x24)))
  t208 = concat(extract<63:8>(v6701), (extract<7:0>(v6701) + zext<?>(v6781)))
  t209 = concat(extract<63:8>(v6701), ((extract<7:0>(v6701) + zext<?>(v6781)) - ((((((~(v6622) & ~(v6626)) == 1) ? 0x1 : 0x0) & ((v6754 == 1) ? 0x1 : 0x0)) | (((~(v6724) & ~(v6728)) == 1) ? 0x1 : 0x0)) | (extract<7:0>(v6708) & 0x24))))
  t210 = (v6803 & v6676)
  t211 = concat(extract<63:8>(v6701), (((extract<7:0>(v6701) + zext<?>(v6781)) - ((((((~(v6622) & ~(v6626)) == 1) ? 0x1 : 0x0) & ((v6754 == 1) ? 0x1 : 0x0)) | (((~(v6724) & ~(v6728)) == 1) ? 0x1 : 0x0)) | (extract<7:0>(v6708) & 0x24))) + 0x92))
  t212 = zext<?>(v6821)
  t213 = (v6822 << 0x38)
  t214 = (v6805 + v6824)
  t215 = (v6831 + v6378)
  t216 = (v6839 - v6394)
  t217 = (v6855 - v6449)
  t218 = (v6394 + v6370)
  t219 = (v6871 + v6453)
  t220 = (v6863 - v6887)
  t221 = (v6476 - v6887)
  t222 = (v6879 + v6887)
  t223 = (v6897 - v6915)
  t224 = (v6905 + v6915)
  t225 = (v6935 + v6927)
  t226 = (v6919 * v6945)
  t227 = (v6937 + v6947)
  t228 = (v6959 * v6961)
  t229 = (v6967 * v6963)
  t230 = (v6969 + v6961)
  t231 = (v6981 * v6961)
  t232 = (v6987 * v6963)
  t233 = (v6983 + v6989)
  t234 = (v6973 + v7010)
  t235 = (v6989 - v7010)
  t236 = (v7039 | v6945)
  t237 = (v7041 | v7032)
  t238 = (v7022 * v7048)
  t239 = (v7055 + v7014)
  t240 = concat(extract<63:8>(v6701), 0x0)
  t241 = concat(extract<63:8>(v7127), 0x1)
  t242 = (v7082 & 0xffffffffffffff00)
  t243 = (v7215 | v7208)
  t244 = concat(extract<63:8>(v7127), 0x0)
  t245 = (v7251 - v7247)
  t246 = (v7088 - v7247)
  t247 = (v7259 + v7277)
  t248 = (v7269 - v7277)
  t249 = (v7289 * v5851)
  t250 = (v7297 + v7281)
  t251 = (v7332 * v7340)
  t252 = (v7347 + v6051)
  t253 = (v7374 * v7340)
  t254 = (v7405 - v7166)
  t255 = (v7407 + v7415)
  t256 = (v7425 * v7427)
  t257 = (v7166 + v7429)
  t258 = -(v7433)
  t259 = (v7441 + v7415)
  t260 = (v7429 + v7459)
  t261 = (v7417 - v7463)
  t262 = (v7479 - v4668)
  t263 = (v7489 + v7481)
  t264 = (v7499 * v7427)
  t265 = (v7505 + v7501)
  t266 = (v7501 - v7515)
  t267 = (v7525 + v7533)
  t268 = (v7175 - v7433)
  t269 = (v7545 - v7459)
  t270 = (v7569 + v7561)
  t271 = (v7579 - v7433)
  t272 = (v7581 + v7184)
  t273 = (v7589 - v7459)
  t274 = (v7611 - v7599)
  t275 = (v7471 - v7619)
  t276 = (v7621 - v7641)
  t277 = (v7653 + v7645)
  t278 = (v7459 + v7433)
  t279 = (v7663 + v7619)
  t280 = (v7629 - v7641)
  t281 = (v7671 + v7641)
  t282 = (v7679 - v7697)
  t283 = (v7687 + v7697)
  t284 = (v7717 + v7709)
  t285 = (v7701 * v7727)
  t286 = (v7719 + v7729)
  t287 = (v7756 - v7754)
  t288 = (v7776 + v7774)
  t289 = (v7754 + v2792)
  t290 = (v7804 + v7802)
  t291 = (v7806 + v7814)
  t292 = (v7839 * v4787)
  t293 = (v7859 + v7851)
  t294 = (v7851 - v7869)
  t295 = (v7533 + v7873)
  t296 = (v7873 - v7889)
  t297 = (v7901 + v7893)
  t298 = (v7893 - v7911)
  t299 = (v7915 * v7727)
  t300 = (v7847 + v2927)
  t301 = (v7927 + v7515)
  t302 = (v7943 + v7869)
  t303 = (v7951 + v7889)
  t304 = (v7959 + v7911)
  t305 = (v7967 + v7923)
  t306 = (v7983 + v7975)
  t307 = (v7985 + v5961)
  t308 = zext<?>(v8809)
  t309 = zext<?>(v8886)
  t310 = zext<?>(v8963)
  t311 = zext<?>(v9116)
  t312 = zext<?>(v9345)
  t313 = zext<?>(v9384)
  t314 = zext<?>(v9461)
  t315 = zext<?>(v9576)
  t316 = zext<?>(v9615)
  t317 = zext<?>(v9654)
  t318 = zext<?>(v9800)
  t319 = concat(0x14041a4, v9364)
  t320 = (v9969 ^ v9803)
  t321 = (v10187 * v10185)
  t322 = (v10193 >> 0x20)
  t323 = (v10202 >> 0x3c)
  t324 = (v10195 >> (zext<64>(extract<7:0>(v10204)) & 0x3f))
  t325 = (v10211 ^ v10189)
  t326 = (v10218 * v10185)
  t327 = (v10225 ^ v10183)
  t328 = (v10236 * v10229)
  t329 = (v10242 ^ v10183)
  t330 = (v10244 ^ v10238)
  t331 = (v10258 * v10229)
  t332 = (v10264 ^ v10260)
  t333 = (v10273 * v10229)
  t334 = (v10279 - v10275)
  t335 = extract<63:56>(v2048)
  t336 = extract<55:48>(v2048)
  t337 = extract<47:40>(v2048)
  t338 = extract<39:32>(v2048)
  t339 = extract<31:24>(v2048)
  t340 = extract<23:16>(v2048)
  t341 = extract<15:8>(v2048)
  t342 = extract<63:56>(v2050)
  t343 = extract<55:48>(v2050)
  t344 = extract<47:40>(v2050)
  t345 = extract<39:32>(v2050)
  t346 = extract<31:24>(v2050)
  t347 = extract<23:16>(v2050)
  t348 = extract<15:8>(v2050)
  t349 = extract<63:56>(v2054)
  t350 = extract<55:48>(v2054)
  t351 = extract<47:40>(v2054)
  t352 = extract<39:32>(v2054)
  t353 = extract<31:24>(v2054)
  t354 = extract<23:16>(v2054)
  t355 = extract<15:8>(v2054)
  t356 = extract<63:56>(v2058)
  t357 = extract<55:48>(v2058)
  t358 = extract<47:40>(v2058)
  t359 = extract<39:32>(v2058)
  t360 = extract<31:24>(v2058)
  t361 = extract<23:16>(v2058)
  t362 = extract<15:8>(v2058)
  t363 = extract<63:56>(v2056)
  t364 = extract<55:48>(v2056)
  t365 = extract<47:40>(v2056)
  t366 = extract<39:32>(v2056)
  t367 = extract<31:24>(v2056)
  t368 = extract<23:16>(v2056)
  t369 = extract<15:8>(v2056)
  t370 = extract<63:56>(v2051)
  t371 = extract<55:48>(v2051)
  t372 = extract<47:40>(v2051)
  t373 = extract<39:32>(v2051)
  t374 = extract<31:24>(v2051)
  t375 = extract<23:16>(v2051)
  t376 = extract<15:8>(v2051)
  t377 = extract<63:56>(v2053)
  t378 = extract<55:48>(v2053)
  t379 = extract<47:40>(v2053)
  t380 = extract<39:32>(v2053)
  t381 = extract<31:24>(v2053)
  t382 = extract<23:16>(v2053)
  t383 = extract<15:8>(v2053)
  t384 = extract<63:56>(v2055)
  t385 = extract<55:48>(v2055)
  t386 = extract<47:40>(v2055)
  t387 = extract<39:32>(v2055)
  t388 = extract<31:24>(v2055)
  t389 = extract<23:16>(v2055)
  t390 = extract<15:8>(v2055)
  t391 = extract<63:56>(v2057)
  t392 = extract<55:48>(v2057)
  t393 = extract<47:40>(v2057)
  t394 = extract<39:32>(v2057)
  t395 = extract<31:24>(v2057)
  t396 = extract<23:16>(v2057)
  t397 = extract<15:8>(v2057)
  t398 = extract<63:56>(v2403)
  t399 = extract<55:48>(v2403)
  t400 = extract<47:40>(v2403)
  t401 = extract<39:32>(v2403)
  t402 = extract<31:24>(v2403)
  t403 = extract<23:16>(v2403)
  t404 = extract<15:8>(v2403)
  t405 = extract<63:56>(v2059)
  t406 = extract<55:48>(v2059)
  t407 = extract<47:40>(v2059)
  t408 = extract<39:32>(v2059)
  t409 = extract<31:24>(v2059)
  t410 = extract<23:16>(v2059)
  t411 = extract<15:8>(v2059)
  t412 = extract<63:56>(v2049)
  t413 = extract<55:48>(v2049)
  t414 = extract<47:40>(v2049)
  t415 = extract<39:32>(v2049)
  t416 = extract<31:24>(v2049)
  t417 = extract<23:16>(v2049)
  t418 = extract<15:8>(v2049)
  t419 = extract<63:56>(v2805)
  t420 = extract<55:48>(v2805)
  t421 = extract<47:40>(v2805)
  t422 = extract<39:32>(v2805)
  t423 = extract<31:24>(v2805)
  t424 = extract<23:16>(v2805)
  t425 = extract<15:8>(v2805)
  t426 = extract<63:56>(v2818)
  t427 = extract<55:48>(v2818)
  t428 = extract<47:40>(v2818)
  t429 = extract<39:32>(v2818)
  t430 = extract<31:24>(v2818)
  t431 = extract<23:16>(v2818)
  t432 = extract<15:8>(v2818)
  t433 = extract<63:56>(v2833)
  t434 = extract<55:48>(v2833)
  t435 = extract<47:40>(v2833)
  t436 = extract<39:32>(v2833)
  t437 = extract<31:24>(v2833)
  t438 = extract<23:16>(v2833)
  t439 = extract<15:8>(v2833)
  t440 = extract<63:56>(v2940)
  t441 = extract<55:48>(v2940)
  t442 = extract<47:40>(v2940)
  t443 = extract<39:32>(v2940)
  t444 = extract<31:24>(v2940)
  t445 = extract<23:16>(v2940)
  t446 = extract<15:8>(v2940)
  t447 = extract<63:56>(v2957)
  t448 = extract<55:48>(v2957)
  t449 = extract<47:40>(v2957)
  t450 = extract<39:32>(v2957)
  t451 = extract<31:24>(v2957)
  t452 = extract<23:16>(v2957)
  t453 = extract<15:8>(v2957)
  t454 = extract<63:56>(v2972)
  t455 = extract<55:48>(v2972)
  t456 = extract<47:40>(v2972)
  t457 = extract<39:32>(v2972)
  t458 = extract<31:24>(v2972)
  t459 = extract<23:16>(v2972)
  t460 = extract<15:8>(v2972)
  t461 = extract<63:56>(v2831)
  t462 = extract<55:48>(v2831)
  t463 = extract<47:40>(v2831)
  t464 = extract<39:32>(v2831)
  t465 = extract<31:24>(v2831)
  t466 = extract<23:16>(v2831)
  t467 = extract<15:8>(v2831)
  t468 = extract<63:56>(v2955)
  t469 = extract<55:48>(v2955)
  t470 = extract<47:40>(v2955)
  t471 = extract<39:32>(v2955)
  t472 = extract<31:24>(v2955)
  t473 = extract<23:16>(v2955)
  t474 = extract<15:8>(v2955)
  t475 = extract<63:56>(v3279)
  t476 = extract<55:48>(v3279)
  t477 = extract<47:40>(v3279)
  t478 = extract<39:32>(v3279)
  t479 = extract<31:24>(v3279)
  t480 = extract<23:16>(v3279)
  t481 = extract<15:8>(v3279)
  t482 = extract<63:56>(v3427)
  t483 = extract<55:48>(v3427)
  t484 = extract<47:40>(v3427)
  t485 = extract<39:32>(v3427)
  t486 = extract<31:24>(v3427)
  t487 = extract<23:16>(v3427)
  t488 = extract<15:8>(v3427)
  t489 = extract<63:56>(v4668)
  t490 = extract<55:48>(v4668)
  t491 = extract<47:40>(v4668)
  t492 = extract<39:32>(v4668)
  t493 = extract<31:24>(v4668)
  t494 = extract<23:16>(v4668)
  t495 = extract<15:8>(v4668)
  t496 = (v4763 - v4770)
  t497 = (extract<31:0>(v4784) & extract<31:0>(v4710))
  t498 = extract<63:56>(v4787)
  t499 = extract<55:48>(v4787)
  t500 = extract<47:40>(v4787)
  t501 = extract<39:32>(v4787)
  t502 = extract<31:24>(v4786)
  t503 = extract<23:16>(v4786)
  t504 = extract<15:8>(v4786)
  t505 = (extract<31:0>(v5791) & 0x1)
  t506 = extract<63:56>(v5851)
  t507 = extract<55:48>(v5851)
  t508 = extract<47:40>(v5851)
  t509 = extract<39:32>(v5851)
  t510 = extract<31:24>(v5850)
  t511 = extract<23:16>(v5850)
  t512 = extract<15:8>(v5850)
  t513 = extract<63:56>(v5961)
  t514 = extract<55:48>(v5961)
  t515 = extract<47:40>(v5961)
  t516 = extract<39:32>(v5961)
  t517 = extract<31:24>(v5961)
  t518 = extract<23:16>(v5961)
  t519 = extract<15:8>(v5961)
  t520 = extract<63:56>(v6290)
  t521 = extract<55:48>(v6290)
  t522 = extract<47:40>(v6290)
  t523 = extract<39:32>(v6290)
  t524 = extract<31:24>(v6290)
  t525 = extract<23:16>(v6290)
  t526 = extract<15:8>(v6290)
  t527 = extract<63:56>(v6453)
  t528 = extract<55:48>(v6453)
  t529 = extract<47:40>(v6453)
  t530 = extract<39:32>(v6453)
  t531 = extract<31:24>(v6453)
  t532 = extract<23:16>(v6453)
  t533 = extract<15:8>(v6453)
  t534 = extract<63:56>(v6478)
  t535 = extract<55:48>(v6478)
  t536 = extract<47:40>(v6478)
  t537 = extract<39:32>(v6478)
  t538 = extract<31:24>(v6478)
  t539 = extract<23:16>(v6478)
  t540 = extract<15:8>(v6478)
  t541 = extract<31:0>(v6495)
  t542 = (v6497 & 0xfffffff)
  t543 = (v6510 & 0x4f7b116)
  t544 = (v6513 + v6513)
  t545 = (0x4f7b116 + extract<31:0>(v6495))
  t546 = (v6530 & 0xfffffff)
  t547 = -(v6521)
  t548 = extract<31:0>((v6495 + v6548))
  t549 = (v6556 + 0x4f7b116)
  t550 = (v6559 & 0xfffffff)
  t551 = extract<31:0>(v6578)
  t552 = (v6585 & 0xfffffff)
  t553 = (extract<31:0>(v6598) & 0xce250d6)
  t554 = (v6568 - v6539)
  t555 = (v6539 - v6500)
  t556 = ((extract<31:0>(v6578) + 0x671286b) + zext<?>(v6632))
  t557 = (v6638 - v6605)
  t558 = (v6649 - extract<31:0>(v6628))
  t559 = (v6658 & 0xfffffff)
  t560 = (v6638 & 0xfffffff)
  t561 = (v6683 - v6691)
  t562 = (v6605 | extract<31:0>(v6628))
  t563 = -(v6732)
  t564 = (v6740 & 0xfffffff)
  t565 = (v6691 - v6588)
  t566 = (((extract<7:0>(v6701) + zext<?>(v6781)) - ((((((~(v6622) & ~(v6626)) == 1) ? 0x1 : 0x0) & ((v6754 == 1) ? 0x1 : 0x0)) | (((~(v6724) & ~(v6728)) == 1) ? 0x1 : 0x0)) | (extract<7:0>(v6708) & 0x24))) + 0x92)
  t567 = zext<?>(v6820)
  t568 = extract<63:56>(v7114)
  t569 = extract<55:48>(v7114)
  t570 = extract<47:40>(v7114)
  t571 = extract<39:32>(v7114)
  t572 = extract<31:24>(v7114)
  t573 = extract<23:16>(v7114)
  t574 = extract<15:8>(v7114)
  t575 = extract<63:56>(v7127)
  t576 = extract<55:48>(v7127)
  t577 = extract<47:40>(v7127)
  t578 = extract<39:32>(v7127)
  t579 = extract<31:24>(v7127)
  t580 = extract<23:16>(v7127)
  t581 = extract<15:8>(v7127)
  t582 = extract<63:56>(v6951)
  t583 = extract<55:48>(v6951)
  t584 = extract<47:40>(v6951)
  t585 = extract<39:32>(v6951)
  t586 = extract<31:24>(v6951)
  t587 = extract<23:16>(v6951)
  t588 = extract<15:8>(v6951)
  t589 = extract<63:56>(v7059)
  t590 = extract<55:48>(v7059)
  t591 = extract<47:40>(v7059)
  t592 = extract<39:32>(v7059)
  t593 = extract<31:24>(v7059)
  t594 = extract<23:16>(v7059)
  t595 = extract<15:8>(v7059)
  t596 = extract<63:56>(v7301)
  t597 = extract<55:48>(v7301)
  t598 = extract<47:40>(v7301)
  t599 = extract<39:32>(v7301)
  t600 = extract<31:24>(v7301)
  t601 = extract<23:16>(v7301)
  t602 = extract<15:8>(v7301)
  t603 = extract<63:56>(v7351)
  t604 = extract<55:48>(v7351)
  t605 = extract<47:40>(v7351)
  t606 = extract<39:32>(v7351)
  t607 = extract<31:24>(v7351)
  t608 = extract<23:16>(v7351)
  t609 = extract<15:8>(v7351)
  t610 = extract<63:56>(v7386)
  t611 = extract<55:48>(v7386)
  t612 = extract<47:40>(v7386)
  t613 = extract<39:32>(v7386)
  t614 = extract<31:24>(v7386)
  t615 = extract<23:16>(v7386)
  t616 = extract<15:8>(v7386)
  t617 = extract<63:56>(v7733)
  t618 = extract<55:48>(v7733)
  t619 = extract<47:40>(v7733)
  t620 = extract<39:32>(v7733)
  t621 = extract<31:24>(v7733)
  t622 = extract<23:16>(v7733)
  t623 = extract<15:8>(v7733)
  t624 = extract<63:56>(v7818)
  t625 = extract<55:48>(v7818)
  t626 = extract<47:40>(v7818)
  t627 = extract<39:32>(v7818)
  t628 = extract<31:24>(v7818)
  t629 = extract<23:16>(v7818)
  t630 = extract<15:8>(v7818)
  t631 = extract<63:56>(v8029)
  t632 = extract<55:48>(v8029)
  t633 = extract<47:40>(v8029)
  t634 = extract<39:32>(v8029)
  t635 = extract<31:24>(v8029)
  t636 = extract<23:16>(v8029)
  t637 = extract<15:8>(v8029)
  t638 = extract<63:56>(v8035)
  t639 = extract<55:48>(v8035)
  t640 = extract<47:40>(v8035)
  t641 = extract<39:32>(v8035)
  t642 = extract<31:24>(v8035)
  t643 = extract<23:16>(v8035)
  t644 = extract<15:8>(v8035)
  t645 = extract<63:56>(v8041)
  t646 = extract<55:48>(v8041)
  t647 = extract<47:40>(v8041)
  t648 = extract<39:32>(v8041)
  t649 = extract<31:24>(v8041)
  t650 = extract<23:16>(v8041)
  t651 = extract<15:8>(v8041)
  t652 = extract<63:56>(v8049)
  t653 = extract<55:48>(v8049)
  t654 = extract<47:40>(v8049)
  t655 = extract<39:32>(v8049)
  t656 = extract<31:24>(v8049)
  t657 = extract<23:16>(v8049)
  t658 = extract<15:8>(v8049)
  t659 = extract<63:56>(v8061)
  t660 = extract<55:48>(v8061)
  t661 = extract<47:40>(v8061)
  t662 = extract<39:32>(v8061)
  t663 = extract<31:24>(v8061)
  t664 = extract<23:16>(v8061)
  t665 = extract<15:8>(v8061)
  t666 = extract<63:56>(v8329)
  t667 = extract<55:48>(v8329)
  t668 = extract<47:40>(v8329)
  t669 = extract<39:32>(v8329)
  t670 = extract<31:24>(v8329)
  t671 = extract<23:16>(v8329)
  t672 = extract<15:8>(v8329)
  t673 = extract<63:56>(v8376)
  t674 = extract<55:48>(v8376)
  t675 = extract<47:40>(v8376)
  t676 = extract<39:32>(v8376)
  t677 = extract<31:24>(v8376)
  t678 = extract<23:16>(v8376)
  t679 = extract<15:8>(v8376)
  t680 = extract<63:56>(v8079)
  t681 = extract<55:48>(v8079)
  t682 = extract<47:40>(v8079)
  t683 = extract<39:32>(v8079)
  t684 = extract<31:24>(v8079)
  t685 = extract<23:16>(v8079)
  t686 = extract<15:8>(v8079)
  t687 = extract<63:56>(v8059)
  t688 = extract<55:48>(v8059)
  t689 = extract<47:40>(v8059)
  t690 = extract<39:32>(v8059)
  t691 = extract<31:24>(v8059)
  t692 = extract<23:16>(v8059)
  t693 = extract<15:8>(v8059)
  t694 = extract<63:56>(v8454)
  t695 = extract<55:48>(v8454)
  t696 = extract<47:40>(v8454)
  t697 = extract<39:32>(v8454)
  t698 = extract<31:24>(v8454)
  t699 = extract<23:16>(v8454)
  t700 = extract<15:8>(v8454)
  t701 = extract<63:56>(v8063)
  t702 = extract<55:48>(v8063)
  t703 = extract<47:40>(v8063)
  t704 = extract<39:32>(v8063)
  t705 = extract<31:24>(v8063)
  t706 = extract<23:16>(v8063)
  t707 = extract<15:8>(v8063)
  t708 = extract<63:56>(v8065)
  t709 = extract<55:48>(v8065)
  t710 = extract<47:40>(v8065)
  t711 = extract<39:32>(v8065)
  t712 = extract<31:24>(v8065)
  t713 = extract<23:16>(v8065)
  t714 = extract<15:8>(v8065)
  t715 = extract<63:56>(v8071)
  t716 = extract<55:48>(v8071)
  t717 = extract<47:40>(v8071)
  t718 = extract<39:32>(v8071)
  t719 = extract<31:24>(v8071)
  t720 = extract<23:16>(v8071)
  t721 = extract<15:8>(v8071)
  t722 = extract<63:56>(v8451)
  t723 = extract<55:48>(v8451)
  t724 = extract<47:40>(v8451)
  t725 = extract<39:32>(v8451)
  t726 = extract<31:24>(v8451)
  t727 = extract<23:16>(v8451)
  t728 = extract<15:8>(v8451)
  t729 = extract<63:56>(v8081)
  t730 = extract<55:48>(v8081)
  t731 = extract<47:40>(v8081)
  t732 = extract<39:32>(v8081)
  t733 = extract<31:24>(v8081)
  t734 = extract<23:16>(v8081)
  t735 = extract<15:8>(v8081)
  t736 = extract<63:56>(v8085)
  t737 = extract<55:48>(v8085)
  t738 = extract<47:40>(v8085)
  t739 = extract<39:32>(v8085)
  t740 = extract<31:24>(v8085)
  t741 = extract<23:16>(v8085)
  t742 = extract<15:8>(v8085)
  t743 = concat(v8142, v8143, v8144, v8145, v8146, v8147, v8148, v8149, v8123, v8124, v8125, v8126, v8127, v8128, v8129, v8130)
  t744 = concat(v8172, v8173, v8174, v8175, v8176, v8177, v8178, v8179, v8153, v8154, v8155, v8156, v8157, v8158, v8159, v8160)
  t745 = concat(v8213, v8214, v8215, v8216, v8217, v8218, v8219, v8220, v8202, v8203, v8204, v8205, v8206, v8207, v8208, v8209)
  t746 = concat(v8319, v8320, v8321, v8322, v8323, v8324, v8325, v8326, v8281, v8282, v8283, v8284, v8285, v8286, v8287, v8288)
  t747 = concat(v8509, v8510, v8511, v8512, v8513, v8514, v8515, v8516, v8498, v8499, v8500, v8501, v8502, v8503, v8504, v8505)
  t748 = concat(v8531, v8532, v8533, v8534, v8535, v8536, v8537, v8538, v8520, v8521, v8522, v8523, v8524, v8525, v8526, v8527)
  t749 = concat(v8572, v8573, v8574, v8575, v8576, v8577, v8578, v8579, v8553, v8554, v8555, v8556, v8557, v8558, v8559, v8560)
  t750 = concat(v8632, v8633, v8634, v8635, v8636, v8637, v8638, v8639, v8613, v8614, v8615, v8616, v8617, v8618, v8619, v8620)
  t751 = concat(v8662, v8663, v8664, v8665, v8666, v8667, v8668, v8669, v8643, v8644, v8645, v8646, v8647, v8648, v8649, v8650)
  t752 = concat(v8673, v8674, v8675, v8676, v8677, v8678, v8679, v8680, v8654, v8655, v8656, v8657, v8658, v8659, v8660, v8661)
  t753 = extract<31:0>(v8029)
  t754 = extract<63:56>(v9819)
  t755 = extract<55:48>(v9819)
  t756 = extract<47:40>(v9819)
  t757 = extract<39:32>(v9819)
  t758 = extract<31:24>(v9819)
  t759 = extract<23:16>(v9819)
  t760 = extract<15:8>(v9819)
  t761 = extract<63:56>(v9807)
  t762 = extract<55:48>(v9807)
  t763 = extract<47:40>(v9807)
  t764 = extract<39:32>(v9807)
  t765 = extract<31:24>(v9807)
  t766 = extract<23:16>(v9807)
  t767 = extract<15:8>(v9807)
  t768 = extract<63:56>(v9817)
  t769 = extract<55:48>(v9817)
  t770 = extract<47:40>(v9817)
  t771 = extract<39:32>(v9817)
  t772 = extract<31:24>(v9817)
  t773 = extract<23:16>(v9817)
  t774 = extract<15:8>(v9817)
  t775 = extract<63:56>(v9809)
  t776 = extract<55:48>(v9809)
  t777 = extract<47:40>(v9809)
  t778 = extract<39:32>(v9809)
  t779 = extract<31:24>(v9809)
  t780 = extract<23:16>(v9809)
  t781 = extract<15:8>(v9809)
  t782 = extract<63:56>(v9825)
  t783 = extract<55:48>(v9825)
  t784 = extract<47:40>(v9825)
  t785 = extract<39:32>(v9825)
  t786 = extract<31:24>(v9825)
  t787 = extract<23:16>(v9825)
  t788 = extract<15:8>(v9825)
  t789 = extract<63:56>(v9821)
  t790 = extract<55:48>(v9821)
  t791 = extract<47:40>(v9821)
  t792 = extract<39:32>(v9821)
  t793 = extract<31:24>(v9821)
  t794 = extract<23:16>(v9821)
  t795 = extract<15:8>(v9821)
  t796 = extract<63:56>(v9823)
  t797 = extract<55:48>(v9823)
  t798 = extract<47:40>(v9823)
  t799 = extract<39:32>(v9823)
  t800 = extract<31:24>(v9823)
  t801 = extract<23:16>(v9823)
  t802 = extract<15:8>(v9823)
  t803 = extract<63:56>(v9827)
  t804 = extract<55:48>(v9827)
  t805 = extract<47:40>(v9827)
  t806 = extract<39:32>(v9827)
  t807 = extract<31:24>(v9827)
  t808 = extract<23:16>(v9827)
  t809 = extract<15:8>(v9827)
  t810 = extract<63:56>(v9971)
  t811 = extract<55:48>(v9971)
  t812 = extract<47:40>(v9971)
  t813 = extract<39:32>(v9971)
  t814 = extract<31:24>(v9971)
  t815 = extract<23:16>(v9971)
  t816 = extract<15:8>(v9971)
  t817 = extract<63:56>(v9803)
  t818 = extract<55:48>(v9803)
  t819 = extract<47:40>(v9803)
  t820 = extract<39:32>(v9803)
  t821 = extract<31:24>(v9803)
  t822 = extract<23:16>(v9803)
  t823 = extract<15:8>(v9803)
  t824 = extract<63:56>(v9801)
  t825 = extract<55:48>(v9801)
  t826 = extract<47:40>(v9801)
  t827 = extract<39:32>(v9801)
  t828 = extract<63:56>(v10079)
  t829 = extract<55:48>(v10079)
  t830 = extract<47:40>(v10079)
  t831 = extract<39:32>(v10079)
  t832 = extract<31:24>(v10079)
  t833 = extract<23:16>(v10079)
  t834 = extract<15:8>(v10079)
  t835 = extract<63:56>(v10111)
  t836 = extract<55:48>(v10111)
  t837 = extract<47:40>(v10111)
  t838 = extract<39:32>(v10111)
  t839 = extract<31:24>(v10111)
  t840 = extract<23:16>(v10111)
  t841 = extract<15:8>(v10111)
  t842 = extract<63:56>(v10109)
  t843 = extract<55:48>(v10109)
  t844 = extract<47:40>(v10109)
  t845 = extract<39:32>(v10109)
  t846 = extract<31:24>(v10109)
  t847 = extract<23:16>(v10109)
  t848 = extract<15:8>(v10109)
  t849 = extract<7:0>(v10275)
  t850 = (0x2 * extract<7:0>(v10275))
  t851 = (0x3 * extract<7:0>(v10275))
  t852 = (0x4 * extract<7:0>(v10275))
  t853 = (0x5 * extract<7:0>(v10275))
  t854 = (0x6 * extract<7:0>(v10275))
  t855 = (0x7 * extract<7:0>(v10275))
  t856 = (0x8 * extract<7:0>(v10275))
  t857 = (0x9 * extract<7:0>(v10275))
  t858 = (0xa * extract<7:0>(v10275))
  t859 = (0xb * extract<7:0>(v10275))
  t860 = (0xc * extract<7:0>(v10275))
  t861 = (0xd * extract<7:0>(v10275))
  t862 = (0xe * extract<7:0>(v10275))
  t863 = (0xf * extract<7:0>(v10275))
  t864 = (0x10 * extract<7:0>(v10275))
  t865 = (0x11 * extract<7:0>(v10275))
  t866 = (0x12 * extract<7:0>(v10275))
  t867 = (0x13 * extract<7:0>(v10275))
  t868 = (0x14 * extract<7:0>(v10275))
  t869 = (0x15 * extract<7:0>(v10275))
  t870 = (0x16 * extract<7:0>(v10275))
  t871 = (0x17 * extract<7:0>(v10275))
  t872 = (0x18 * extract<7:0>(v10275))
  t873 = (0x19 * extract<7:0>(v10275))
  t874 = (0x1a * extract<7:0>(v10275))
  t875 = (0x1b * extract<7:0>(v10275))
  t876 = (0x1c * extract<7:0>(v10275))
  t877 = (0x1d * extract<7:0>(v10275))
  t878 = (0x1e * extract<7:0>(v10275))
  t879 = (0x1f * extract<7:0>(v10275))
  t880 = (0x20 * extract<7:0>(v10275))
  t881 = (0x21 * extract<7:0>(v10275))
  t882 = (0x22 * extract<7:0>(v10275))
  t883 = (0x23 * extract<7:0>(v10275))
  t884 = (0x24 * extract<7:0>(v10275))
  t885 = (0x25 * extract<7:0>(v10275))
  t886 = (0x26 * extract<7:0>(v10275))
  t887 = (0x27 * extract<7:0>(v10275))
  t888 = (0x28 * extract<7:0>(v10275))
  t889 = (0x29 * extract<7:0>(v10275))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141a356f6: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x142258eb0: mov rbp, rsp
    rbp = v2770;

    // 0x142258eba: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x142258ec5: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x142258ed1: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x142258eda: mov rbx, qword ptr [r12 + 0x50]
    rbx = v2054;

    // 0x142258edf: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x142258eee: mov rsi, qword ptr [r12 + 0x150]
    rsi = v2403;

    // 0x142258ef6: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x142258f19: mov rax, rsi
    rax = v2846;

    // 0x142258f1c: sub rax, rcx
    rax = t1;

    // 0x142258f2c: add rdx, rax
    rdx = t2;

    // 0x142258f39: add rdi, rdx
    rdi = t3;

    // 0x142258f3c: mov rdx, qword ptr [r12 + 0xa8]
    rdx = v2315;

    // 0x142258f51: imul rdi, r13
    rdi = v2900;

    // 0x142258f55: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x142258f64: mov rdx, qword ptr [r12 + 0xe8]
    rdx = v2051;

    // 0x142258f73: mov r11, qword ptr [r12 + 0xf0]
    r11 = v2406;

    // 0x142258f7b: mov r15, qword ptr [r12 + 0xf8]
    r15 = v2053;

    // 0x142258f83: mov rdx, qword ptr [r12 + 0x100]
    rdx = v2055;

    // 0x142258f92: mov rdx, qword ptr [r12 + 0x158]
    rdx = v2059;

    // 0x142258f9a: mov r8, qword ptr [r12 + 0x170]
    r8 = v2049;

    // 0x142258fba: add rdi, rax
    rdi = t4;

    // 0x142258fc7: add r8, rdi
    r8 = t5;

    // 0x142258fca: imul r8, r13
    r8 = v3023;

    // 0x142258fe0: add rdi, rax
    rdi = t6;

    // 0x142258fed: add r8, rdi
    r8 = t7;

    // 0x142258ff0: imul r8, r13
    r8 = v3073;

    // 0x142259006: add rdi, rax
    rdi = t8;

    // 0x142259013: add r8, rdi
    r8 = t9;

    // 0x142259016: imul r8, r13
    r8 = v3123;

    // 0x14225902c: add rdi, rax
    rdi = t10;

    // 0x142259039: add rax, rdi
    rax = t11;

    // 0x14225903c: imul rax, r13
    rax = v3173;

    // 0x14225908a: add r8, rsi
    r8 = t12;

    // 0x142259091: mov rsi, r15
    rsi = v2955;

    // 0x142259094: neg rsi
    rsi = t13;

    // 0x14225909b: sub rsi, rdi
    rsi = t14;

    // 0x1422590ab: add r9, rsi
    r9 = t15;

    // 0x1422590ae: add r8, rsi
    r8 = t16;

    // 0x1422590b1: imul r9, r10
    r9 = v3316;

    // 0x1422590b9: sub r8, r9
    r8 = t17;

    // 0x1422590c6: add rsi, r8
    rsi = t18;

    // 0x1422590c9: add rdi, r15
    rdi = t19;

    // 0x1422590cc: add rdi, r9
    rdi = t20;

    // 0x1422590cf: imul rsi, r13
    rsi = v3357;

    // 0x1422590d3: add rdi, rsi
    rdi = t21;

    // 0x1422590dd: sub rdx, r11
    rdx = v2970;

    // 0x1422590e0: imul rdx, r13
    rdx = v3404;

    // 0x1422590e8: add rdx, r11
    rdx = v3412;

    // 0x1422590f9: mov rax, qword ptr [rbp - 0x40]
    rax = v2908;

    // 0x1422590fd: mov rdx, rax
    rdx = v3448;

    // 0x14225912a: imul rsi, rbx
    rsi = t22;

    // 0x14225912e: add rcx, rsi
    rcx = t23;

    // 0x142259131: imul rcx, r10
    rcx = v3493;

    // 0x142259148: mov r8, rdi
    r8 = v3522;

    // 0x14225915f: sub rsi, rcx
    rsi = t24;

    // 0x14225916c: add rdi, rsi
    rdi = t25;

    // 0x14225916f: imul rdi, r8
    rdi = v3564;

    // 0x142259173: add rdi, rcx
    rdi = t26;

    // 0x142259176: lea rcx, [rdi + rbp]
    rcx = t27;

    // 0x14225917a: add rcx, -0x120
    rcx = t28;

    // 0x142259181: neg rdi
    rdi = t29;

    // 0x142259184: imul rdi, r13
    rdi = v3594;

    // 0x1422591c0: mov rcx, rsi
    rcx = v3646;

    // 0x1422591e4: mov rbx, r15
    rbx = v3606;

    // 0x1422591e7: xor rbx, r10
    rbx = v3685;

    // 0x1422591ee: mov rcx, rbx
    rcx = v3696;

    // 0x1422591f5: mov rdi, rbx
    rdi = v3696;

    // 0x142259209: mov r9, r15
    r9 = v3606;

    // 0x14225920c: xor r9, rax
    r9 = v3725;

    // 0x142259213: mov rcx, r9
    rcx = v3736;

    // 0x14225921a: mov r13, r9
    r13 = v3736;

    // 0x14225924c: mov r10, r15
    r10 = v3606;

    // 0x142259253: xor r10, rdi
    r10 = v3803;

    // 0x14225925a: mov rcx, r10
    rcx = v3825;

    // 0x142259261: mov rbx, r10
    rbx = v3825;

    // 0x142259275: mov rax, r13
    rax = v3783;

    // 0x142259289: mov r13, qword ptr [rbp - 0x20]
    r13 = v3247;

    // 0x14225928d: imul r8, r13
    r8 = v3627;

    // 0x142259293: or rcx, r9
    rcx = v3796;

    // 0x1422592a4: xor r15, r9
    r15 = v3916;

    // 0x1422592ab: mov rcx, r15
    rcx = v3925;

    // 0x1422592b2: mov rbx, r15
    rbx = v3925;

    // 0x1422592f0: imul r12, rax
    r12 = v3677;

    // 0x1422592fb: mov r10, qword ptr [rbp - 0x10]
    r10 = v3522;

    // 0x1422592ff: imul rdi, r10
    rdi = v4034;

    // 0x142259310: mov r15, r14
    r15 = v2848;

    // 0x142259350: imul r11, r13
    r11 = v4086;

    // 0x142259367: imul r9, rax
    r9 = v4113;

    // 0x14225936e: imul rcx, r10
    rcx = v4155;

    // 0x142259399: mov r8, qword ptr [rbp - 0x18]
    r8 = v2867;

    // 0x14225939d: imul rsi, r8
    rsi = v4194;

    // 0x1422593d2: imul rcx, r13
    rcx = v4271;

    // 0x1422593f6: imul rsi, r10
    rsi = v4310;

    // 0x142259431: mov r11, rax
    r11 = v4375;

    // 0x142259434: imul rdx, r8
    rdx = v4349;

    // 0x142259442: mov r12, qword ptr [rbp - 0x98]
    r12 = v2833;

    // 0x142259449: mov r9, r12
    r9 = v4391;

    // 0x14225944c: xor r9, rsi
    r9 = t30;

    // 0x14225944f: imul r9, rsi
    r9 = t31;

    // 0x142259453: mov rcx, r9
    rcx = v4402;

    // 0x142259456: shr rcx, 0x3c
    rcx = t32;

    // 0x14225945a: mov rax, r9
    rax = v4402;

    // 0x14225945d: shr rax, 0x20
    rax = t33;

    // 0x142259461: shr rax, cl
    rax = t34;

    // 0x14225946b: xor rax, r9
    rax = t35;

    // 0x14225946e: imul rax, rsi
    rax = t36;

    // 0x14225947c: mov r9, r12
    r9 = v4391;

    // 0x14225947f: xor r9, rsi
    r9 = t37;

    // 0x142259482: imul r9, rsi
    r9 = t38;

    // 0x142259486: mov rcx, r9
    rcx = v4472;

    // 0x142259489: shr rcx, 0x3c
    rcx = t39;

    // 0x14225948d: mov rdx, r9
    rdx = v4472;

    // 0x142259490: shr rdx, 0x20
    rdx = t40;

    // 0x142259494: shr rdx, cl
    rdx = t41;

    // 0x142259497: xor rdx, r9
    rdx = t42;

    // 0x1422594a4: mov r11, r12
    r11 = v4391;

    // 0x1422594a7: xor r11, r9
    r11 = t43;

    // 0x1422594aa: imul r11, r9
    r11 = t44;

    // 0x1422594ae: mov rcx, r11
    rcx = v4519;

    // 0x1422594b1: shr rcx, 0x3c
    rcx = t45;

    // 0x1422594b5: mov r10, r11
    r10 = v4519;

    // 0x1422594b8: shr r10, 0x20
    r10 = t46;

    // 0x1422594bc: shr r10, cl
    r10 = t47;

    // 0x1422594bf: imul rdx, rsi
    rdx = t48;

    // 0x1422594c3: xor r10, r11
    r10 = t49;

    // 0x1422594c6: imul r10, r9
    r10 = t50;

    // 0x1422594ca: xor r10, rdx
    r10 = t51;

    // 0x1422594d7: mov r9, r12
    r9 = v4391;

    // 0x1422594da: xor r9, rsi
    r9 = t52;

    // 0x1422594dd: imul r9, rsi
    r9 = t53;

    // 0x1422594e1: mov rcx, r9
    rcx = v4581;

    // 0x1422594e4: shr rcx, 0x3c
    rcx = t54;

    // 0x1422594e8: mov r11, r9
    r11 = v4581;

    // 0x1422594eb: shr r11, 0x20
    r11 = t55;

    // 0x1422594ef: shr r11, cl
    r11 = t56;

    // 0x1422594fc: xor rcx, r10
    rcx = t57;

    // 0x1422594ff: xor r11, r9
    r11 = t58;

    // 0x142259502: imul r11, rsi
    r11 = t59;

    // 0x142259506: xor r11, rdx
    r11 = t60;

    // 0x142259513: xor r9, r11
    r9 = t61;

    // 0x142259524: imul rdi, r8
    rdi = v4656;

    // 0x142259528: xor rax, rdx
    rax = t62;

    // 0x14225953c: add r8, rax
    r8 = t63;

    // 0x142259541: or r9, rcx
    r9 = t64;

    // 0x142259544: sete bl
    rbx = t65;

    // 0x142259551: mov r11, r12
    r11 = v4391;

    // 0x142259554: xor r11, r9
    r11 = t66;

    // 0x142259557: imul r11, r9
    r11 = t67;

    // 0x14225955b: mov rcx, r11
    rcx = v4723;

    // 0x14225955e: shr rcx, 0x3c
    rcx = t68;

    // 0x142259562: mov r14, r11
    r14 = v4723;

    // 0x142259565: shr r14, 0x20
    r14 = t69;

    // 0x142259569: shr r14, cl
    r14 = t70;

    // 0x14225956c: xor r14, r11
    r14 = t71;

    // 0x14225956f: imul r14, r9
    r14 = t72;

    // 0x142259573: xor r14, rdx
    r14 = t73;

    // 0x14225958c: sete al
    rax = t74;

    // 0x14225958f: and eax, ebx
    rax = t75;

    // 0x142259591: mov rsi, rax
    rsi = v4787;

    // 0x1422595a2: mov rax, rcx
    rax = v4780;

    // 0x1422595a5: mov rdx, rcx
    rdx = v4780;

    // 0x1422595a8: xor rdx, r10
    rdx = v4807;

    // 0x1422595af: mov rcx, rdx
    rcx = v4820;

    // 0x1422595b6: mov rdi, rdx
    rdi = v4820;

    // 0x1422595cd: mov r11, rax
    r11 = v4809;

    // 0x1422595d0: xor r11, r9
    r11 = v4856;

    // 0x1422595d7: mov rcx, r11
    rcx = v4867;

    // 0x1422595de: mov rdx, r11
    rdx = v4867;

    // 0x142259600: mov r10, rax
    r10 = v4809;

    // 0x142259603: mov r14, rax
    r14 = v4809;

    // 0x142259606: xor r10, r9
    r10 = v4918;

    // 0x14225960d: mov rcx, r10
    rcx = v4931;

    // 0x142259614: mov r11, r10
    r11 = v4931;

    // 0x14225962b: mov rcx, rax
    rcx = v4962;

    // 0x142259653: imul r8, rsi
    r8 = t76;

    // 0x14225965a: mov rsi, qword ptr [rbp - 0x20]
    rsi = v3247;

    // 0x14225966e: sub rdi, r8
    rdi = t77;

    // 0x142259671: imul rdi, rax
    rdi = v5048;

    // 0x142259685: mov r10, r14
    r10 = v4922;

    // 0x14225968f: xor r10, r9
    r10 = v5069;

    // 0x142259696: mov rcx, r10
    rcx = v5091;

    // 0x14225969d: mov r11, r10
    r11 = v5091;

    // 0x1422596d6: mov r11, rax
    r11 = v5171;

    // 0x1422596e7: mov r10, r14
    r10 = v4922;

    // 0x1422596ea: xor r10, r9
    r10 = v5191;

    // 0x1422596f1: mov rcx, r10
    rcx = v5202;

    // 0x1422596f8: mov rax, r10
    rax = v5202;

    // 0x142259713: add rdi, r8
    rdi = t78;

    // 0x142259716: mov rcx, rax
    rcx = v5242;

    // 0x142259719: sub rcx, rdi
    rcx = t79;

    // 0x142259726: add rsi, rcx
    rsi = t80;

    // 0x142259733: mov r9, qword ptr [rbp - 0x80]
    r9 = v3606;

    // 0x142259737: xor r9, rdx
    r9 = v5288;

    // 0x14225973e: mov rcx, r9
    rcx = v5299;

    // 0x142259745: mov rax, r9
    rax = v5299;

    // 0x142259753: add rsi, rdi
    rsi = v5260;

    // 0x142259761: mov rdi, rax
    rdi = v5351;

    // 0x142259768: mov r14, qword ptr [rbp - 0x28]
    r14 = v3986;

    // 0x14225976c: mov rax, qword ptr [rbp - 0x10]
    rax = v3522;

    // 0x142259784: sub r8, rsi
    r8 = t81;

    // 0x14225978e: imul r8, rax
    r8 = v5402;

    // 0x142259792: sub rdi, rsi
    rdi = t82;

    // 0x142259795: sub rdi, r8
    rdi = t83;

    // 0x1422597a2: mov r10, r12
    r10 = v4391;

    // 0x1422597a5: xor r10, r9
    r10 = t84;

    // 0x1422597a8: imul r10, r9
    r10 = t85;

    // 0x1422597ac: mov rcx, r10
    rcx = v5454;

    // 0x1422597af: shr rcx, 0x3c
    rcx = t86;

    // 0x1422597b3: mov rax, r10
    rax = v5454;

    // 0x1422597b6: shr rax, 0x20
    rax = t87;

    // 0x1422597ba: shr rax, cl
    rax = t88;

    // 0x1422597c7: add r13, rdi
    r13 = t89;

    // 0x1422597ca: xor rax, r10
    rax = t90;

    // 0x1422597cd: imul rax, r9
    rax = t91;

    // 0x1422597db: mov r9, r12
    r9 = v4391;

    // 0x1422597de: xor r9, rdi
    r9 = t92;

    // 0x1422597e1: imul r9, rdi
    r9 = t93;

    // 0x1422597e5: mov rcx, r9
    rcx = v5515;

    // 0x1422597e8: shr rcx, 0x3c
    rcx = t94;

    // 0x1422597ec: mov r10, r9
    r10 = v5515;

    // 0x1422597ef: shr r10, 0x20
    r10 = t95;

    // 0x1422597f3: shr r10, cl
    r10 = t96;

    // 0x1422597f6: xor r10, r9
    r10 = t97;

    // 0x1422597f9: imul r10, rdi
    r10 = t98;

    // 0x1422597fd: xor r10, rax
    r10 = t99;

    // 0x14225980a: xor rdi, r10
    rdi = t100;

    // 0x142259817: mov r11, r12
    r11 = v4391;

    // 0x14225981a: xor r11, r10
    r11 = t101;

    // 0x14225981d: imul r11, r10
    r11 = t102;

    // 0x142259821: mov rcx, r11
    rcx = v5582;

    // 0x142259824: shr rcx, 0x3c
    rcx = t103;

    // 0x142259828: mov r9, r11
    r9 = v5582;

    // 0x14225982b: shr r9, 0x20
    r9 = t104;

    // 0x14225982f: shr r9, cl
    r9 = t105;

    // 0x142259832: xor r9, r11
    r9 = t106;

    // 0x142259835: imul r9, r10
    r9 = t107;

    // 0x142259839: xor r9, rax
    r9 = t108;

    // 0x142259846: mov r11, r12
    r11 = v4391;

    // 0x142259849: xor r11, r10
    r11 = t109;

    // 0x14225984c: imul r11, r10
    r11 = t110;

    // 0x142259850: mov rcx, r11
    rcx = v5640;

    // 0x142259853: shr rcx, 0x3c
    rcx = t111;

    // 0x142259857: mov rbx, r11
    rbx = v5640;

    // 0x14225985a: shr rbx, 0x20
    rbx = t112;

    // 0x14225985e: shr rbx, cl
    rbx = t113;

    // 0x14225986b: xor rcx, r9
    rcx = t114;

    // 0x14225986e: or rcx, rdi
    rcx = t115;

    // 0x142259871: xor rbx, r11
    rbx = t116;

    // 0x142259874: imul rbx, r10
    rbx = t117;

    // 0x142259878: xor rbx, rax
    rbx = t118;

    // 0x142259885: xor r9, rbx
    r9 = t119;

    // 0x142259888: imul r13, r14
    r13 = v5485;

    // 0x14225988c: mov r14, qword ptr [rbp - 0x18]
    r14 = v2867;

    // 0x14225989d: lea rdx, [r8 + r13]
    rdx = t120;

    // 0x1422598a1: add rdx, rsi
    rdx = t121;

    // 0x1422598ae: sub rdi, rdx
    rdi = t122;

    // 0x1422598b9: imul rdi, r10
    rdi = v5750;

    // 0x1422598c0: or r9, rcx
    r9 = t123;

    // 0x1422598c3: sete r10b
    r10 = t124;

    // 0x1422598c7: mov rbx, r10
    rbx = v5789;

    // 0x1422598d4: mov r10, r12
    r10 = v4391;

    // 0x1422598d7: xor r10, r9
    r10 = t125;

    // 0x1422598da: imul r10, r9
    r10 = t126;

    // 0x1422598de: mov rcx, r10
    rcx = v5804;

    // 0x1422598e1: shr rcx, 0x3c
    rcx = t127;

    // 0x1422598e5: mov r11, r10
    r11 = v5804;

    // 0x1422598e8: shr r11, 0x20
    r11 = t128;

    // 0x1422598ec: shr r11, cl
    r11 = t129;

    // 0x1422598f9: mov r15, qword ptr [rbp - 0x30]
    r15 = v4431;

    // 0x1422598fd: mov r12, qword ptr [rbp - 0x48]
    r12 = v4224;

    // 0x142259905: and ebx, r14d
    rbx = t130;

    // 0x142259908: xor r11, r10
    r11 = t131;

    // 0x14225990b: imul r11, r9
    r11 = t132;

    // 0x14225990f: xor r11, rax
    r11 = t133;

    // 0x142259912: sub r11, rsi
    r11 = t134;

    // 0x142259915: sub r11, r8
    r11 = t135;

    // 0x142259918: sub r11, r13
    r11 = t136;

    // 0x14225991b: sub r11, rdi
    r11 = t137;

    // 0x142259928: add rax, r11
    rax = t138;

    // 0x14225992b: add rdx, qword ptr [rbp - 0xc0]
    rdx = t139;

    // 0x142259932: add rdx, rdi
    rdx = t140;

    // 0x142259935: imul rax, rbx
    rax = t141;

    // 0x142259939: mov r12, rbx
    r12 = v5851;

    // 0x14225994a: add rdx, rcx
    rdx = t142;

    // 0x14225994d: add rdx, rax
    rdx = t143;

    // 0x14225995e: mov r13, qword ptr [rbp - 0x90]
    r13 = v4058;

    // 0x142259979: mov rdi, qword ptr [rbp - 0x88]
    rdi = v2805;

    // 0x142259980: mov r8, qword ptr [rbp - 0x58]
    r8 = v2955;

    // 0x142259984: sub rdi, r8
    rdi = t144;

    // 0x142259987: mov r10, qword ptr [rbp - 0x38]
    r10 = v4787;

    // 0x14225998b: mov rax, r10
    rax = v6021;

    // 0x14225998e: imul rax, rdi
    rax = t145;

    // 0x1422599b7: mov rcx, rsi
    rcx = v6001;

    // 0x1422599bd: mov rdx, qword ptr [rbp - 0x60]
    rdx = v3279;

    // 0x1422599c1: sub rdx, rax
    rdx = t146;

    // 0x1422599c4: add rcx, rdx
    rcx = t147;

    // 0x1422599c7: mov r11, qword ptr [rbp - 0x70]
    r11 = v5028;

    // 0x1422599cb: imul rcx, r11
    rcx = v6089;

    // 0x1422599cf: add rax, rcx
    rax = t148;

    // 0x1422599d2: add r8, rax
    r8 = t149;

    // 0x1422599d5: sub rdi, rax
    rdi = t150;

    // 0x1422599d8: sub rdx, rcx
    rdx = t151;

    // 0x1422599db: mov rbx, qword ptr [rbp - 0x78]
    rbx = v5171;

    // 0x1422599df: mov rax, rbx
    rax = v6135;

    // 0x1422599e6: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v4922;

    // 0x1422599ed: add rcx, rdx
    rcx = v6127;

    // 0x1422599f0: mov r9, rdx
    r9 = v6127;

    // 0x1422599f3: sub rcx, rax
    rcx = v6145;

    // 0x1422599f6: mov r14, qword ptr [rbp - 0x20]
    r14 = v5410;

    // 0x1422599fa: imul rcx, r14
    rcx = v6155;

    // 0x1422599fe: lea rdx, [rax + rcx]
    rdx = v6165;

    // 0x142259a02: add r8, rdx
    r8 = t152;

    // 0x142259a05: sub rdi, rdx
    rdi = t153;

    // 0x142259a15: add rdx, r9
    rdx = t154;

    // 0x142259a18: sub rdx, rax
    rdx = v6196;

    // 0x142259a1b: sub rdx, rcx
    rdx = t155;

    // 0x142259a1e: mov rax, rdi
    rax = v6179;

    // 0x142259a21: mov r15, qword ptr [rbp - 0x28]
    r15 = v5375;

    // 0x142259a25: imul rax, r15
    rax = v6220;

    // 0x142259a29: sub rdx, rax
    rdx = t156;

    // 0x142259a36: add rcx, rdx
    rcx = t157;

    // 0x142259a39: add r8, rax
    r8 = t158;

    // 0x142259a3c: mov rdx, rdi
    rdx = v6179;

    // 0x142259a3f: sub rdx, rax
    rdx = t159;

    // 0x142259a42: imul rcx, qword ptr [rbp - 0x10]
    rcx = v6238;

    // 0x142259a47: mov rax, r8
    rax = v6246;

    // 0x142259a4a: add rax, rcx
    rax = t160;

    // 0x142259a4d: sub rdx, rcx
    rdx = t161;

    // 0x142259a50: imul rdx, r12
    rdx = t162;

    // 0x142259a54: add rdx, rax
    rdx = t163;

    // 0x142259a68: mov rax, r13
    rax = v5982;

    // 0x142259a6e: mov rdx, qword ptr [rbp - 0x68]
    rdx = v2818;

    // 0x142259a72: sub rdx, r12
    rdx = t164;

    // 0x142259a7f: add rdx, r13
    rdx = t165;

    // 0x142259a8d: mov rax, rdx
    rax = v6332;

    // 0x142259a90: imul rax, r10
    rax = t166;

    // 0x142259a94: add r12, rax
    r12 = t167;

    // 0x142259a97: sub r13, r12
    r13 = t168;

    // 0x142259a9a: add rsi, r13
    rsi = t169;

    // 0x142259a9d: imul rsi, r11
    rsi = v6386;

    // 0x142259aa1: add rax, rsi
    rax = t170;

    // 0x142259aa4: sub rdx, rax
    rdx = t171;

    // 0x142259aaf: mov rax, qword ptr [rbp - 0x80]
    rax = v3606;

    // 0x142259ab3: lea r9, [rax + r13]
    r9 = v6378;

    // 0x142259ab7: sub r9, rsi
    r9 = t172;

    // 0x142259aba: sub r9, rbx
    r9 = v6433;

    // 0x142259abd: imul r9, r14
    r9 = v6441;

    // 0x142259ac1: lea rax, [rbx + r9]
    rax = v6449;

    // 0x142259ac9: sub rdx, rax
    rdx = t173;

    // 0x142259acc: mov rax, rdx
    rax = v6466;

    // 0x142259acf: mov r14, rdx
    r14 = v6466;

    // 0x142259ad2: imul rax, r15
    rax = v6474;

    // 0x142259ae0: mov rbx, qword ptr [rbp - 0x98]
    rbx = v2833;

    // 0x142259ae7: mov edi, ebx
    rdi = t174;

    // 0x142259ae9: and edi, r11d
    rdi = t175;

    // 0x142259af1: mov eax, ebx
    rax = t176;

    // 0x142259af3: and eax, edx
    rax = t177;

    // 0x142259af5: add eax, eax
    rax = t178;

    // 0x142259af7: add edx, ebx
    rdx = t179;

    // 0x142259af9: and edx, r11d
    rdx = t180;

    // 0x142259afc: neg eax
    rax = t181;

    // 0x142259afe: lea r8d, [rbx + rax]
    r8 = t182;

    // 0x142259b02: add r8d, 0x4f7b116
    r8 = t183;

    // 0x142259b09: and r8d, r11d
    r8 = t184;

    // 0x142259b0c: mov r10, rbx
    r10 = v6495;

    // 0x142259b0f: shr r10, 0x1c
    r10 = t185;

    // 0x142259b13: mov r15d, r10d
    r15 = t186;

    // 0x142259b16: and r15d, r11d
    r15 = t187;

    // 0x142259b19: mov rax, rbx
    rax = v6495;

    // 0x142259b1c: shr rax, 0x1b
    rax = t188;

    // 0x142259b20: and eax, 0xce250d6
    rax = t189;

    // 0x142259b2a: seta cl
    rcx = t190;

    // 0x142259b2f: adc r10d, 0x671286b
    r10 = t191;

    // 0x142259b36: mov edx, r10d
    rdx = t191;

    // 0x142259b39: sub edx, eax
    rdx = t192;

    // 0x142259b3b: sub edx, ecx
    rdx = t193;

    // 0x142259b3d: mov edi, edx
    rdi = t193;

    // 0x142259b3f: shl rdx, 0x1c
    rdx = t194;

    // 0x142259b43: or r8, rdx
    r8 = t195;

    // 0x142259b46: and edi, r11d
    rdi = t196;

    // 0x142259b49: and r10d, r11d
    r10 = t197;

    // 0x142259b4c: mov r11, rbx
    r11 = v6495;

    // 0x142259b4f: shr r11, 0x38
    r11 = t198;

    // 0x142259b53: shr rbx, 0x37
    rbx = t199;

    // 0x142259b57: and bl, 0x24
    rbx = t200;

    // 0x142259b5d: seta dl
    rdx = t201;

    // 0x142259b60: or eax, ecx
    rax = t202;

    // 0x142259b62: neg eax
    rax = t203;

    // 0x142259b69: sete al
    rax = t204;

    // 0x142259b6c: and cl, al
    rcx = t205;

    // 0x142259b6e: or cl, dl
    rcx = t206;

    // 0x142259b70: or cl, bl
    rcx = t207;

    // 0x142259b75: adc r11b, 0
    r11 = t208;

    // 0x142259b79: sub r11b, cl
    r11 = t209;

    // 0x142259b86: and rax, r8
    rax = t210;

    // 0x142259b89: add r11b, 0x92
    r11 = t211;

    // 0x142259b8d: movzx ecx, r11b
    rcx = t212;

    // 0x142259b91: shl rcx, 0x38
    rcx = t213;

    // 0x142259b95: add rax, rcx
    rax = t214;

    // 0x142259b98: add rax, r13
    rax = t215;

    // 0x142259b9b: sub rax, rsi
    rax = t216;

    // 0x142259b9e: sub rax, qword ptr [rbp - 0x58]
    rax = v6847;

    // 0x142259ba2: sub rax, r9
    rax = t217;

    // 0x142259ba5: add rsi, r12
    rsi = t218;

    // 0x142259ba8: add rsi, qword ptr [rbp - 0x68]
    rsi = t219;

    // 0x142259bac: mov rcx, qword ptr [rbp - 0x60]
    rcx = v6478;

    // 0x142259bb0: sub rax, rcx
    rax = t220;

    // 0x142259bb3: sub r14, rcx
    r14 = t221;

    // 0x142259bb6: add rsi, rcx
    rsi = t222;

    // 0x142259bb9: mov r8, qword ptr [rbp - 0x10]
    r8 = v5758;

    // 0x142259bbd: imul rax, r8
    rax = v6889;

    // 0x142259bc1: sub r14, rax
    r14 = t223;

    // 0x142259bc4: add rsi, rax
    rsi = t224;

    // 0x142259bd1: add rax, rsi
    rax = t225;

    // 0x142259bd4: mov r9, qword ptr [rbp - 0x18]
    r9 = v5851;

    // 0x142259bd8: imul r14, r9
    r14 = t226;

    // 0x142259bdc: add rax, r14
    rax = t227;

    // 0x142259bdf: mov rcx, qword ptr [rbp - 0x38]
    rcx = v4787;

    // 0x142259be3: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v2831;

    // 0x142259bea: imul rcx, rdx
    rcx = t228;

    // 0x142259bf8: imul rsi, rcx
    rsi = t229;

    // 0x142259bfc: add rsi, rdx
    rsi = t230;

    // 0x142259c09: imul rdi, rdx
    rdi = t231;

    // 0x142259c17: imul rdx, rcx
    rdx = t232;

    // 0x142259c1b: mov rcx, qword ptr [rbp - 0x78]
    rcx = v5171;

    // 0x142259c1f: or rcx, qword ptr [rbp - 0x70]
    rcx = v5028;

    // 0x142259c23: add rdi, rdx
    rdi = t233;

    // 0x142259c26: imul rdi, rcx
    rdi = v7002;

    // 0x142259c2a: add rsi, rdi
    rsi = t234;

    // 0x142259c2d: sub rdx, rdi
    rdx = t235;

    // 0x142259c30: mov r10, qword ptr [rbp - 0x28]
    r10 = v5375;

    // 0x142259c38: mov rcx, r8
    rcx = v6913;

    // 0x142259c3b: or rcx, r9
    rcx = t236;

    // 0x142259c3e: or rcx, r10
    rcx = t237;

    // 0x142259c41: imul rdx, rcx
    rdx = t238;

    // 0x142259c45: add rdx, rsi
    rdx = t239;

    // 0x142259c48: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v5147;

    // 0x142259c56: mov r8, qword ptr [rbp - 0x90]
    r8 = v4058;

    // 0x142259c63: mov r9, qword ptr [rbp - 0xf8]
    r9 = v2940;

    // 0x142259c6a: mov r13, r9
    r13 = v7082;

    // 0x142259c6d: mov r14, qword ptr [rbp - 0xa0]
    r14 = v4922;

    // 0x142259c74: sub r13, r14
    r13 = v7084;

    // 0x142259c77: mov r11b, byte ptr [rbp - 1]
    r11 = t240;

    // 0x142259c85: mov r12, qword ptr [rbp - 0xb0]
    r12 = v2673;

    // 0x142259c8c: mov rdi, qword ptr [rbp - 0x30]
    rdi = v5961;

    // 0x142259c94: mov rdi, qword ptr [rbp - 0x88]
    rdi = v6290;

    // 0x142259caa: setne dil
    rdi = t241;

    // 0x142259cde: and r9, 0xffffffffffffff00
    r9 = t242;

    // 0x142259ce9: or r8, r9
    r8 = t243;

    // 0x142259cec: or dil, r11b
    rdi = t241;

    // 0x142259cef: and dil, sil
    rdi = t244;

    // 0x142259cf6: or r10, rsi
    r10 = v7032;

    // 0x142259cf9: imul r10, r13
    r10 = v7088;

    // 0x142259cfd: sub r8, r14
    r8 = v7217;

    // 0x142259d00: lea rdi, [r10 + r14]
    rdi = v7247;

    // 0x142259d04: sub r8, r10
    r8 = t245;

    // 0x142259d07: sub r13, r10
    r13 = t246;

    // 0x142259d0a: imul r8, qword ptr [rbp - 0x10]
    r8 = v7261;

    // 0x142259d0f: add rdi, r8
    rdi = t247;

    // 0x142259d12: sub r13, r8
    r13 = t248;

    // 0x142259d15: imul r13, qword ptr [rbp - 0x18]
    r13 = t249;

    // 0x142259d1a: add r13, rdi
    r13 = t250;

    // 0x142259d25: mov r8, qword ptr [rbp - 0x100]
    r8 = v2953;

    // 0x142259d40: or rcx, rsi
    rcx = v7048;

    // 0x142259d43: imul rdi, rcx
    rdi = t251;

    // 0x142259d47: add rdi, qword ptr [rbp - 0x48]
    rdi = t252;

    // 0x142259d53: mov rsi, qword ptr [rbp - 0x108]
    rsi = v2957;

    // 0x142259d5a: mov r13, qword ptr [rbp - 0x80]
    r13 = v3606;

    // 0x142259d5e: sub rsi, r13
    rsi = v7370;

    // 0x142259d61: imul rsi, rcx
    rsi = t253;

    // 0x142259d65: add rsi, r13
    rsi = v7382;

    // 0x142259d70: mov rbx, qword ptr [rbp - 0x110]
    rbx = v2972;

    // 0x142259d77: sub rbx, rax
    rbx = t254;

    // 0x142259d84: add rbx, rcx
    rbx = t255;

    // 0x142259d87: mov rsi, rbx
    rsi = v7417;

    // 0x142259d8a: mov rdi, qword ptr [rbp - 0x38]
    rdi = v4787;

    // 0x142259d8e: imul rsi, rdi
    rsi = t256;

    // 0x142259d92: add rax, rsi
    rax = t257;

    // 0x142259d95: sub r13, rax
    r13 = t258;

    // 0x142259d98: add r13, rcx
    r13 = t259;

    // 0x142259d9b: mov r8, qword ptr [rbp - 0x70]
    r8 = v5028;

    // 0x142259d9f: imul r13, r8
    r13 = v7449;

    // 0x142259da3: add rsi, r13
    rsi = t260;

    // 0x142259da6: sub rbx, rsi
    rbx = t261;

    // 0x142259da9: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v5242;

    // 0x142259db0: sub rcx, qword ptr [rbp - 0xa8]
    rcx = t262;

    // 0x142259dc1: add r9, rcx
    r9 = t263;

    // 0x142259dce: imul rcx, rdi
    rcx = t264;

    // 0x142259ddc: add rsi, rcx
    rsi = t265;

    // 0x142259ddf: imul rsi, r8
    rsi = v7507;

    // 0x142259de3: mov r8, qword ptr [rbp - 0x78]
    r8 = v5171;

    // 0x142259deb: sub rcx, rsi
    rcx = t266;

    // 0x142259df8: lea r10, [rcx + rdi]
    r10 = t267;

    // 0x142259e04: sub rdx, rax
    rdx = t268;

    // 0x142259e07: sub rdx, r13
    rdx = t269;

    // 0x142259e0a: sub rdx, r8
    rdx = v7553;

    // 0x142259e17: add r11, rdx
    r11 = t270;

    // 0x142259e1a: mov r14, qword ptr [rbp - 0x40]
    r14 = v2908;

    // 0x142259e1e: sub r14, rax
    r14 = t271;

    // 0x142259e21: add r14, r15
    r14 = t272;

    // 0x142259e24: mov r12, qword ptr [rbp - 0x20]
    r12 = v5410;

    // 0x142259e28: imul r11, r12
    r11 = v7571;

    // 0x142259e2c: sub r14, r13
    r14 = t273;

    // 0x142259e2f: sub r14, r8
    r14 = v7603;

    // 0x142259e32: lea rdx, [r8 + r11]
    rdx = v7599;

    // 0x142259e36: sub r14, r11
    r14 = t274;

    // 0x142259e39: sub rbx, rdx
    rbx = t275;

    // 0x142259e3c: mov r8, rbx
    r8 = v7629;

    // 0x142259e3f: mov r15, qword ptr [rbp - 0x28]
    r15 = v5375;

    // 0x142259e43: imul r8, r15
    r8 = v7637;

    // 0x142259e47: sub r14, r8
    r14 = t276;

    // 0x142259e54: add r11, r14
    r11 = t277;

    // 0x142259e57: add r13, rax
    r13 = t278;

    // 0x142259e5a: add r13, rdx
    r13 = t279;

    // 0x142259e5d: sub rbx, r8
    rbx = t280;

    // 0x142259e60: add r13, r8
    r13 = t281;

    // 0x142259e63: mov r14, qword ptr [rbp - 0x10]
    r14 = v5758;

    // 0x142259e67: imul r11, r14
    r11 = v7655;

    // 0x142259e6b: sub rbx, r11
    rbx = t282;

    // 0x142259e6e: add r13, r11
    r13 = t283;

    // 0x142259e7b: add rax, r13
    rax = t284;

    // 0x142259e7e: mov r11, qword ptr [rbp - 0x18]
    r11 = v5851;

    // 0x142259e82: imul rbx, r11
    rbx = t285;

    // 0x142259e86: add rax, rbx
    rax = t286;

    // 0x142259e89: mov rbx, qword ptr [rbp - 0xb0]
    rbx = v2673;

    // 0x142259e97: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v4668;

    // 0x142259e9e: mov rax, qword ptr [rbp - 0x50]
    rax = v5351;

    // 0x142259ea2: sub rax, rdx
    rax = t287;

    // 0x142259ea5: sub rax, r9
    rax = v7758;

    // 0x142259ea8: mov r8, rax
    r8 = v7766;

    // 0x142259eb5: add rax, r8
    rax = t288;

    // 0x142259eb8: add rdx, qword ptr [rbp - 0xc0]
    rdx = t289;

    // 0x142259ebf: add rdx, r9
    rdx = v7786;

    // 0x142259ec2: mov r8, rdx
    r8 = v7794;

    // 0x142259ecf: add rdx, r8
    rdx = t290;

    // 0x142259ed2: imul rax, r15
    rax = v7778;

    // 0x142259ed6: add rdx, rax
    rdx = t291;

    // 0x142259ef1: imul r8, qword ptr [rbp - 0x38]
    r8 = t292;

    // 0x142259ef6: sub rcx, r10
    rcx = v7525;

    // 0x142259f03: add rax, rcx
    rax = t293;

    // 0x142259f06: imul rax, r12
    rax = v7861;

    // 0x142259f0a: sub rcx, rax
    rcx = t294;

    // 0x142259f0d: add rdi, rcx
    rdi = t295;

    // 0x142259f10: imul rdi, r15
    rdi = v7881;

    // 0x142259f14: sub rcx, rdi
    rcx = t296;

    // 0x142259f21: add rdx, rcx
    rdx = t297;

    // 0x142259f24: imul rdx, r14
    rdx = v7903;

    // 0x142259f28: sub rcx, rdx
    rcx = t298;

    // 0x142259f2b: imul rcx, r11
    rcx = t299;

    // 0x142259f2f: add r8, qword ptr [rbp - 0xb8]
    r8 = t300;

    // 0x142259f36: add r8, rsi
    r8 = t301;

    // 0x142259f39: add r8, r10
    r8 = v7935;

    // 0x142259f3c: add r8, rax
    r8 = t302;

    // 0x142259f3f: add r8, rdi
    r8 = t303;

    // 0x142259f42: add r8, rdx
    r8 = t304;

    // 0x142259f45: add r8, rcx
    r8 = t305;

    // 0x142259f52: add rax, r8
    rax = t306;

    // 0x142259f55: add rax, qword ptr [rbp - 0x30]
    rax = t307;

    // 0x142259f59: mov r12, rbx
    r12 = v7741;

    // 0x142259f63: pop rbp
    rbp = v2057;

    // 0x140414cce: mov rsp, r12
    rsp = v8001;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7127;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6951;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7059;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v2058;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v7301;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7351;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7386;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7733;

    // 0x14038d2f8: pop rax
    rax = v8061;

    // 0x14038d313: pop rax
    rax = v8329;

    // 0x14038d3d5: pop rbx
    rbx = v8079;

    // 0x14038d3d6: pop rax
    rax = v8376;

    // 0x1400df799: mov rax, qword ptr [r12 + 0xb8]
    rax = v8438;

    // 0x14038efbe: mov rbx, qword ptr [r12 + 0x198]
    rbx = v8754;

    // 0x14038efcd: mov rsp, r12
    rsp = v8721;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    zmm0 = t308;
    zmm0 = t309;
    zmm0 = t310;
    zmm0 = t311;
    zmm0 = t312;
    zmm0 = t313;
    zmm0 = t314;
    zmm0 = t315;
    zmm0 = t316;
    zmm0 = t317;

    // 0x14038f004: mov r12, rsp
    r12 = v8794;

    // 0x1417c318a: mov eax, dword ptr [r12]
    rax = t318;

    // 0x1417c318e: mov rdx, qword ptr [r12 + 0x28]
    rdx = v8035;

    // 0x1417c3198: mov rdi, qword ptr [r12 + 0x48]
    rdi = v8041;

    // 0x1417c319d: mov r8, qword ptr [r12 + 0x80]
    r8 = v8049;

    // 0x1417c31b5: mov bl, byte ptr [r12 + 0xe0]
    rbx = t319;

    // 0x1417c31bd: mov r10, qword ptr [r12 + 0xf0]
    r10 = v8063;

    // 0x1417c31c5: mov r11, qword ptr [r12 + 0xf8]
    r11 = v8065;

    // 0x1417c31cd: mov r14, qword ptr [r12 + 0x118]
    r14 = v8071;

    // 0x1417c31d5: mov r15, qword ptr [r12 + 0x148]
    r15 = v8451;

    // 0x1417c31dd: mov r13, qword ptr [r12 + 0x150]
    r13 = v8081;

    // 0x1417c31e5: mov rbp, qword ptr [r12 + 0x168]
    rbp = v8085;

    // 0x1417c3243: xor rdi, rdx
    rdi = t320;

    // 0x1417c3275: pop rbp
    rbp = v8071;

    // 0x14044baf9: mov rsp, r12
    rsp = v9769;

    // 0x14038d3d8: mov rcx, qword ptr [rsp + 8]
    rcx = v9971;

    // 0x14038d3dd: movups xmm2, xmmword ptr [rsp + 0x10]
    zmm2 = 0x0;

    // 0x14038d3e2: movups xmm12, xmmword ptr [rsp + 0x20]
    zmm12 = 0x0;

    // 0x14038d3e8: mov r8, qword ptr [rsp + 0x30]
    r8 = v8035;

    // 0x14038d3ed: movups xmm9, xmmword ptr [rsp + 0x38]
    zmm9 = 0x0;

    // 0x14038d3f3: mov r12, qword ptr [rsp + 0x48]
    r12 = 0x600000000400;

    // 0x14038d3f8: mov r14, qword ptr [rsp + 0x50]
    r14 = v8041;

    // 0x14038d3fd: movups xmm3, xmmword ptr [rsp + 0x58]
    zmm3 = 0x0;

    // 0x14038d402: movups xmm8, xmmword ptr [rsp + 0x68]
    zmm8 = 0x0;

    // 0x14038d408: movups xmm5, xmmword ptr [rsp + 0x78]
    zmm5 = 0x0;

    // 0x14038d40d: mov rsi, qword ptr [rsp + 0x88]
    rsi = v9803;

    // 0x14038d415: movups xmm15, xmmword ptr [rsp + 0x98]
    zmm15 = 0x0;

    // 0x14038d41e: movups xmm7, xmmword ptr [rsp + 0xb0]
    zmm7 = 0x0;

    // 0x14038d426: movups xmm14, xmmword ptr [rsp + 0xc8]
    zmm14 = 0x0;

    // 0x14038d42f: movups xmm6, xmmword ptr [rsp + 0xd8]
    zmm6 = 0x0;

    // 0x14038d437: mov r9, qword ptr [rsp + 0xe8]
    r9 = v8059;

    // 0x14038d43f: mov rax, qword ptr [rsp + 0xf0]
    rax = v9932;

    // 0x14038d447: mov r13, qword ptr [rsp + 0xf8]
    r13 = v8063;

    // 0x14038d44f: mov r15, qword ptr [rsp + 0x100]
    r15 = v8065;

    // 0x14038d457: mov r11, qword ptr [rsp + 0x108]
    r11 = 0x0;

    // 0x14038d45f: movups xmm11, xmmword ptr [rsp + 0x110]
    zmm11 = 0x0;

    // 0x14038d468: mov rbp, qword ptr [rsp + 0x120]
    rbp = v9801;

    // 0x14038d470: mov r10, qword ptr [rsp + 0x128]
    r10 = 0x0;

    // 0x14038d478: movups xmm4, xmmword ptr [rsp + 0x130]
    zmm4 = 0x0;

    // 0x14038d480: movups xmm10, xmmword ptr [rsp + 0x140]
    zmm10 = 0x0;

    // 0x14038d489: mov rbx, qword ptr [rsp + 0x150]
    rbx = v8451;

    // 0x14038d491: mov rdi, qword ptr [rsp + 0x158]
    rdi = v8081;

    // 0x14038d499: movups xmm0, xmmword ptr [rsp + 0x160]
    zmm0 = 0x0;

    // 0x14038d4a9: movups xmm1, xmmword ptr [rsp + 0x178]
    zmm1 = 0x0;

    // 0x14038d4b1: movups xmm13, xmmword ptr [rsp + 0x188]
    zmm13 = 0x0;

    // 0x1401b0885: mov rsi, rdx
    rsi = v10115;

    // 0x1401b0888: mov rdi, rcx
    rdi = v10059;

    // 0x1401b0895: mov rdx, rcx
    rdx = v10059;

    // 0x1401b0898: imul rdx, rax
    rdx = t321;

    // 0x1401b089c: mov rbx, rdx
    rbx = v10189;

    // 0x1401b089f: shr rbx, 0x20
    rbx = t322;

    // 0x1401b08a3: mov rcx, rdx
    rcx = v10189;

    // 0x1401b08a6: shr rcx, 0x3c
    rcx = t323;

    // 0x1401b08aa: shr rbx, cl
    rbx = t324;

    // 0x1401b08ad: xor rbx, rdx
    rbx = t325;

    // 0x1401b08b0: imul rbx, rax
    rbx = t326;

    // 0x1401b08b4: xor rbx, rdi
    rbx = t327;

    // 0x1401b08c1: imul rax, rbx
    rax = t328;

    // 0x1401b08cf: xor rcx, rdi
    rcx = t329;

    // 0x1401b08d2: xor rcx, rax
    rcx = t330;

    // 0x1401b08df: imul rax, rbx
    rax = t331;

    // 0x1401b08ed: xor r8, rax
    r8 = t332;

    // 0x1401b08fa: imul rax, rbx
    rax = t333;

    // 0x1401b0905: sub r9, rax
    r9 = t334;

    // 0x1401b0908: xor edx, edx
    rdx = 0x0;

    // 0x1401b090a: call r9
    rsp = 0x7fff001feef8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t335;
    *(uint8_t*)0x7fff001fee4e = t336;
    *(uint8_t*)0x7fff001fee4d = t337;
    *(uint8_t*)0x7fff001fee4c = t338;
    *(uint8_t*)0x7fff001fee4b = t339;
    *(uint8_t*)0x7fff001fee4a = t340;
    *(uint8_t*)0x7fff001fee49 = t341;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t342;
    *(uint8_t*)0x7fff001fee76 = t343;
    *(uint8_t*)0x7fff001fee75 = t344;
    *(uint8_t*)0x7fff001fee74 = t345;
    *(uint8_t*)0x7fff001fee73 = t346;
    *(uint8_t*)0x7fff001fee72 = t347;
    *(uint8_t*)0x7fff001fee71 = t348;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
    *(uint128_t*)0x7fff001fee78 = 0x0;

    // 0x14038d07e: mov qword ptr [rsp + 0x50], r12
    *(uint64_t*)0x7fff001fee88 = 0x600000000400;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t349;
    *(uint8_t*)0x7fff001fee96 = t350;
    *(uint8_t*)0x7fff001fee95 = t351;
    *(uint8_t*)0x7fff001fee94 = t352;
    *(uint8_t*)0x7fff001fee93 = t353;
    *(uint8_t*)0x7fff001fee92 = t354;
    *(uint8_t*)0x7fff001fee91 = t355;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d093: movups xmmword ptr [rsp + 0x80], xmm5
    *(uint128_t*)0x7fff001feeb8 = 0x0;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t356;
    *(uint8_t*)0x7fff001feece = t357;
    *(uint8_t*)0x7fff001feecd = t358;
    *(uint8_t*)0x7fff001feecc = t359;
    *(uint8_t*)0x7fff001feecb = t360;
    *(uint8_t*)0x7fff001feeca = t361;
    *(uint8_t*)0x7fff001feec9 = t362;
    *(uint64_t*)0x7fff001feec8 = v2058;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint64_t*)0x7fff001feed0 = v2267;

    // 0x14038d0af: movups xmmword ptr [rsp + 0xa0], xmm15
    *(uint128_t*)0x7fff001feed8 = 0x0;

    // 0x14038d0b8: push rax
    *(uint64_t*)0x7fff001fee30 = v2281;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint64_t*)0x7fff001feee8 = v2315;

    // 0x14038d171: push rax
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t363;
    *(uint8_t*)0x7fff001fee26 = t364;
    *(uint8_t*)0x7fff001fee25 = t365;
    *(uint8_t*)0x7fff001fee24 = t366;
    *(uint8_t*)0x7fff001fee23 = t367;
    *(uint8_t*)0x7fff001fee22 = t368;
    *(uint8_t*)0x7fff001fee21 = t369;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0e0: movups xmmword ptr [rsp + 0xe0], xmm6
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t370;
    *(uint8_t*)0x7fff001fef2e = t371;
    *(uint8_t*)0x7fff001fef2d = t372;
    *(uint8_t*)0x7fff001fef2c = t373;
    *(uint8_t*)0x7fff001fef2b = t374;
    *(uint8_t*)0x7fff001fef2a = t375;
    *(uint8_t*)0x7fff001fef29 = t376;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t377;
    *(uint8_t*)0x7fff001fef3e = t378;
    *(uint8_t*)0x7fff001fef3d = t379;
    *(uint8_t*)0x7fff001fef3c = t380;
    *(uint8_t*)0x7fff001fef3b = t381;
    *(uint8_t*)0x7fff001fef3a = t382;
    *(uint8_t*)0x7fff001fef39 = t383;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t384;
    *(uint8_t*)0x7fff001fef46 = t385;
    *(uint8_t*)0x7fff001fef45 = t386;
    *(uint8_t*)0x7fff001fef44 = t387;
    *(uint8_t*)0x7fff001fef43 = t388;
    *(uint8_t*)0x7fff001fef42 = t389;
    *(uint8_t*)0x7fff001fef41 = t390;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d110: movups xmmword ptr [rsp + 0x118], xmm11
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t391;
    *(uint8_t*)0x7fff001fef66 = t392;
    *(uint8_t*)0x7fff001fef65 = t393;
    *(uint8_t*)0x7fff001fef64 = t394;
    *(uint8_t*)0x7fff001fef63 = t395;
    *(uint8_t*)0x7fff001fef62 = t396;
    *(uint8_t*)0x7fff001fef61 = t397;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d121: mov qword ptr [rsp + 0x130], r10
    *(uint64_t*)0x7fff001fef68 = 0x0;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t398;
    *(uint8_t*)0x7fff001fef96 = t399;
    *(uint8_t*)0x7fff001fef95 = t400;
    *(uint8_t*)0x7fff001fef94 = t401;
    *(uint8_t*)0x7fff001fef93 = t402;
    *(uint8_t*)0x7fff001fef92 = t403;
    *(uint8_t*)0x7fff001fef91 = t404;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t405;
    *(uint8_t*)0x7fff001fef9e = t406;
    *(uint8_t*)0x7fff001fef9d = t407;
    *(uint8_t*)0x7fff001fef9c = t408;
    *(uint8_t*)0x7fff001fef9b = t409;
    *(uint8_t*)0x7fff001fef9a = t410;
    *(uint8_t*)0x7fff001fef99 = t411;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t412;
    *(uint8_t*)0x7fff001fefb6 = t413;
    *(uint8_t*)0x7fff001fefb5 = t414;
    *(uint8_t*)0x7fff001fefb4 = t415;
    *(uint8_t*)0x7fff001fefb3 = t416;
    *(uint8_t*)0x7fff001fefb2 = t417;
    *(uint8_t*)0x7fff001fefb1 = t418;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x140413e56: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141a35707: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141a35718: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x142258eaf: push rbp
    *(uint8_t*)0x7fff001fee37 = t391;
    *(uint8_t*)0x7fff001fee36 = t392;
    *(uint8_t*)0x7fff001fee35 = t393;
    *(uint8_t*)0x7fff001fee34 = t394;
    *(uint8_t*)0x7fff001fee33 = t395;
    *(uint8_t*)0x7fff001fee32 = t396;
    *(uint8_t*)0x7fff001fee31 = t397;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x142258ebe: mov qword ptr [rbp - 0xc0], rax
    *(uint64_t*)0x7fff001fed70 = v2792;

    // 0x142258eca: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t419;
    *(uint8_t*)0x7fff001fedae = t420;
    *(uint8_t*)0x7fff001fedad = t421;
    *(uint8_t*)0x7fff001fedac = t422;
    *(uint8_t*)0x7fff001fedab = t423;
    *(uint8_t*)0x7fff001fedaa = t424;
    *(uint8_t*)0x7fff001feda9 = t425;
    *(uint64_t*)0x7fff001feda8 = v2805;

    // 0x142258ed6: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t426;
    *(uint8_t*)0x7fff001fedce = t427;
    *(uint8_t*)0x7fff001fedcd = t428;
    *(uint8_t*)0x7fff001fedcc = t429;
    *(uint8_t*)0x7fff001fedcb = t430;
    *(uint8_t*)0x7fff001fedca = t431;
    *(uint8_t*)0x7fff001fedc9 = t432;
    *(uint64_t*)0x7fff001fedc8 = v2818;

    // 0x142258ee7: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t433;
    *(uint8_t*)0x7fff001fed9e = t434;
    *(uint8_t*)0x7fff001fed9d = t435;
    *(uint8_t*)0x7fff001fed9c = t436;
    *(uint8_t*)0x7fff001fed9b = t437;
    *(uint8_t*)0x7fff001fed9a = t438;
    *(uint8_t*)0x7fff001fed99 = t439;
    *(uint64_t*)0x7fff001fed98 = v2833;

    // 0x142258f0b: cmp r14, rax
    *(bytes<0>*)<sym> = 0x1b1a19643fcf9f12;

    // 0x142258f44: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v2908;

    // 0x142258f5d: mov qword ptr [rbp - 0xb8], rdx
    *(uint64_t*)0x7fff001fed78 = v2927;

    // 0x142258f6c: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = t440;
    *(uint8_t*)0x7fff001fed3e = t441;
    *(uint8_t*)0x7fff001fed3d = t442;
    *(uint8_t*)0x7fff001fed3c = t443;
    *(uint8_t*)0x7fff001fed3b = t444;
    *(uint8_t*)0x7fff001fed3a = t445;
    *(uint8_t*)0x7fff001fed39 = t446;
    *(uint64_t*)0x7fff001fed38 = v2940;

    // 0x142258f8b: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = t447;
    *(uint8_t*)0x7fff001fed2e = t448;
    *(uint8_t*)0x7fff001fed2d = t449;
    *(uint8_t*)0x7fff001fed2c = t450;
    *(uint8_t*)0x7fff001fed2b = t451;
    *(uint8_t*)0x7fff001fed2a = t452;
    *(uint8_t*)0x7fff001fed29 = t453;
    *(uint64_t*)0x7fff001fed28 = v2957;

    // 0x142258fa2: mov qword ptr [rbp - 0x110], r8
    *(uint8_t*)0x7fff001fed27 = t454;
    *(uint8_t*)0x7fff001fed26 = t455;
    *(uint8_t*)0x7fff001fed25 = t456;
    *(uint8_t*)0x7fff001fed24 = t457;
    *(uint8_t*)0x7fff001fed23 = t458;
    *(uint8_t*)0x7fff001fed22 = t459;
    *(uint8_t*)0x7fff001fed21 = t460;
    *(uint64_t*)0x7fff001fed20 = v2972;

    // 0x142258fa9: movups xmmword ptr [rdi + rcx], xmm0
    *(uint8_t*)0xc7 = 0x0;
    *(uint8_t*)0xc6 = 0x0;
    *(uint8_t*)0xc5 = 0x0;
    *(uint8_t*)0xc4 = 0x0;
    *(uint8_t*)0xc3 = 0x0;
    *(uint8_t*)0xc2 = 0x0;
    *(uint8_t*)0xc1 = 0x0;
    *(uint8_t*)0xc0 = 0x0;
    *(uint8_t*)0xbf = 0x0;
    *(uint8_t*)0xbe = 0x0;
    *(uint8_t*)0xbd = 0x0;
    *(uint8_t*)0xbc = 0x0;
    *(uint8_t*)0xbb = 0x0;
    *(uint8_t*)0xba = 0x0;
    *(uint8_t*)0xb9 = 0x0;
    *(uint128_t*)0xb8 = 0x0;

    // 0x142258fce: movups xmmword ptr [r8 + rcx], xmm0
    *(uint8_t*)0xd7 = 0x0;
    *(uint8_t*)0xd6 = 0x0;
    *(uint8_t*)0xd5 = 0x0;
    *(uint8_t*)0xd4 = 0x0;
    *(uint8_t*)0xd3 = 0x0;
    *(uint8_t*)0xd2 = 0x0;
    *(uint8_t*)0xd1 = 0x0;
    *(uint8_t*)0xd0 = 0x0;
    *(uint8_t*)0xcf = 0x0;
    *(uint8_t*)0xce = 0x0;
    *(uint8_t*)0xcd = 0x0;
    *(uint8_t*)0xcc = 0x0;
    *(uint8_t*)0xcb = 0x0;
    *(uint8_t*)0xca = 0x0;
    *(uint8_t*)0xc9 = 0x0;
    *(uint128_t*)0xc8 = 0x0;

    // 0x142258ff4: movups xmmword ptr [r8 + rcx], xmm0
    *(uint8_t*)0xe7 = 0x0;
    *(uint8_t*)0xe6 = 0x0;
    *(uint8_t*)0xe5 = 0x0;
    *(uint8_t*)0xe4 = 0x0;
    *(uint8_t*)0xe3 = 0x0;
    *(uint8_t*)0xe2 = 0x0;
    *(uint8_t*)0xe1 = 0x0;
    *(uint8_t*)0xe0 = 0x0;
    *(uint8_t*)0xdf = 0x0;
    *(uint8_t*)0xde = 0x0;
    *(uint8_t*)0xdd = 0x0;
    *(uint8_t*)0xdc = 0x0;
    *(uint8_t*)0xdb = 0x0;
    *(uint8_t*)0xda = 0x0;
    *(uint8_t*)0xd9 = 0x0;
    *(uint128_t*)0xd8 = 0x0;

    // 0x14225901a: movups xmmword ptr [r8 + rcx], xmm0
    *(uint8_t*)0xf7 = 0x0;
    *(uint8_t*)0xf6 = 0x0;
    *(uint8_t*)0xf5 = 0x0;
    *(uint8_t*)0xf4 = 0x0;
    *(uint8_t*)0xf3 = 0x0;
    *(uint8_t*)0xf2 = 0x0;
    *(uint8_t*)0xf1 = 0x0;
    *(uint8_t*)0xf0 = 0x0;
    *(uint8_t*)0xef = 0x0;
    *(uint8_t*)0xee = 0x0;
    *(uint8_t*)0xed = 0x0;
    *(uint8_t*)0xec = 0x0;
    *(uint8_t*)0xeb = 0x0;
    *(uint8_t*)0xea = 0x0;
    *(uint8_t*)0xe9 = 0x0;
    *(uint128_t*)0xe8 = 0x0;

    // 0x142259040: mov qword ptr [rax + rcx], rbx
    *(uint8_t*)0xff = t461;
    *(uint8_t*)0xfe = t462;
    *(uint8_t*)0xfd = t463;
    *(uint8_t*)0xfc = t464;
    *(uint8_t*)0xfb = t465;
    *(uint8_t*)0xfa = t466;
    *(uint8_t*)0xf9 = t467;
    *(uint64_t*)0xf8 = v2831;

    // 0x142259044: mov qword ptr [rbp - 0xf0], rbx
    *(uint8_t*)0x7fff001fed47 = t461;
    *(uint8_t*)0x7fff001fed46 = t462;
    *(uint8_t*)0x7fff001fed45 = t463;
    *(uint8_t*)0x7fff001fed44 = t464;
    *(uint8_t*)0x7fff001fed43 = t465;
    *(uint8_t*)0x7fff001fed42 = t466;
    *(uint8_t*)0x7fff001fed41 = t467;
    *(uint64_t*)0x7fff001fed40 = v2831;

    // 0x142259062: cmp r14, rax
    *(bytes<0>*)<sym> = 0xa43eb9312dc0fae3;

    // 0x142259076: cmp r14, r8
    *(bytes<0>*)<sym> = 0xa43eb9312dc0fae4;

    // 0x14225908d: mov qword ptr [rbp - 0x58], r15
    *(uint8_t*)0x7fff001feddf = t468;
    *(uint8_t*)0x7fff001fedde = t469;
    *(uint8_t*)0x7fff001feddd = t470;
    *(uint8_t*)0x7fff001feddc = t471;
    *(uint8_t*)0x7fff001feddb = t472;
    *(uint8_t*)0x7fff001fedda = t473;
    *(uint8_t*)0x7fff001fedd9 = t474;
    *(uint64_t*)0x7fff001fedd8 = v2955;

    // 0x142259097: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = t475;
    *(uint8_t*)0x7fff001fedd6 = t476;
    *(uint8_t*)0x7fff001fedd5 = t477;
    *(uint8_t*)0x7fff001fedd4 = t478;
    *(uint8_t*)0x7fff001fedd3 = t479;
    *(uint8_t*)0x7fff001fedd2 = t480;
    *(uint8_t*)0x7fff001fedd1 = t481;
    *(uint64_t*)0x7fff001fedd0 = v3279;

    // 0x1422590b5: mov qword ptr [rbp - 0x20], r10
    *(uint64_t*)0x7fff001fee10 = v3247;

    // 0x1422590d6: mov qword ptr [rbp - 0x100], r11
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v2953;

    // 0x1422590e4: mov qword ptr [rbp - 0x18], r13
    *(uint64_t*)0x7fff001fee18 = v2867;

    // 0x1422590f5: mov qword ptr [rsi + rdi], rdx
    *(uint8_t*)0xb7 = t482;
    *(uint8_t*)0xb6 = t483;
    *(uint8_t*)0xb5 = t484;
    *(uint8_t*)0xb4 = t485;
    *(uint8_t*)0xb3 = t486;
    *(uint8_t*)0xb2 = t487;
    *(uint8_t*)0xb1 = t488;
    *(uint64_t*)0xb0 = v3427;

    // 0x142259141: cmp r14, rsi
    *(bytes<0>*)<sym> = 0x32617111669c3b7e;

    // 0x14225914b: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v3522;

    // 0x1422591c6: mov qword ptr [rbp - 0xb0], r12
    *(uint64_t*)0x7fff001fed80 = v2673;

    // 0x14225924f: mov qword ptr [rbp - 0x80], r15
    *(uint64_t*)0x7fff001fedb0 = v3606;

    // 0x142259278: mov qword ptr [rbp - 0x50], r13
    *(uint64_t*)0x7fff001fede0 = v3783;

    // 0x1422592d0: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1422592f4: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v3986;

    // 0x1422593a4: mov qword ptr [rbp - 0x48], r11
    *(uint64_t*)0x7fff001fede8 = v4224;

    // 0x142259467: mov qword ptr [rbp - 0x30], r11
    *(uint64_t*)0x7fff001fee00 = v4431;

    // 0x14225952b: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t489;
    *(uint8_t*)0x7fff001fed8e = t490;
    *(uint8_t*)0x7fff001fed8d = t491;
    *(uint8_t*)0x7fff001fed8c = t492;
    *(uint8_t*)0x7fff001fed8b = t493;
    *(uint8_t*)0x7fff001fed8a = t494;
    *(uint8_t*)0x7fff001fed89 = t495;
    *(uint64_t*)0x7fff001fed88 = v4668;

    // 0x142259580: cmp r14, rcx
    *(bytes<0>*)<sym> = t496;

    // 0x14225958f: and eax, ebx
    *(bytes<0>*)<sym> = t497;

    // 0x142259594: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t498;
    *(uint8_t*)0x7fff001fedfe = t499;
    *(uint8_t*)0x7fff001fedfd = t500;
    *(uint8_t*)0x7fff001fedfc = t501;
    *(uint8_t*)0x7fff001fedfb = t502;
    *(uint8_t*)0x7fff001fedfa = t503;
    *(uint8_t*)0x7fff001fedf9 = t504;
    *(uint64_t*)0x7fff001fedf8 = v4787;

    // 0x14225962e: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0xe7;
    *(uint8_t*)0x7fff001fed56 = 0xd1;
    *(uint8_t*)0x7fff001fed55 = 0xf;
    *(uint8_t*)0x7fff001fed54 = 0x2a;
    *(uint8_t*)0x7fff001fed53 = 0xe;
    *(uint8_t*)0x7fff001fed52 = 0x33;
    *(uint8_t*)0x7fff001fed51 = 0xd4;
    *(uint64_t*)0x7fff001fed50 = v4962;

    // 0x14225964c: mov qword ptr [rbp - 0xd8], r9
    *(uint8_t*)0x7fff001fed5f = 0x91;
    *(uint8_t*)0x7fff001fed5e = 0x74;
    *(uint8_t*)0x7fff001fed5d = 0x79;
    *(uint8_t*)0x7fff001fed5c = 0xe4;
    *(uint8_t*)0x7fff001fed5b = 0x7a;
    *(uint8_t*)0x7fff001fed5a = 0x3d;
    *(uint8_t*)0x7fff001fed59 = 0x3e;
    *(uint64_t*)0x7fff001fed58 = v5002;

    // 0x142259660: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v5028;

    // 0x142259688: mov qword ptr [rbp - 0xa0], r14
    *(uint64_t*)0x7fff001fed90 = v4922;

    // 0x1422596c1: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x12;
    *(uint8_t*)0x7fff001fed66 = 0x42;
    *(uint8_t*)0x7fff001fed65 = 0x8;
    *(uint8_t*)0x7fff001fed64 = 0x18;
    *(uint8_t*)0x7fff001fed63 = 0x4b;
    *(uint8_t*)0x7fff001fed62 = 0x45;
    *(uint8_t*)0x7fff001fed61 = 0xf3;
    *(uint64_t*)0x7fff001fed60 = v5147;

    // 0x1422596d9: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v5171;

    // 0x14225970c: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0xd1;
    *(uint8_t*)0x7fff001fed4e = 0xa1;
    *(uint8_t*)0x7fff001fed4d = 0xc6;
    *(uint8_t*)0x7fff001fed4c = 0x82;
    *(uint8_t*)0x7fff001fed4b = 0xc3;
    *(uint8_t*)0x7fff001fed4a = 0xb7;
    *(uint8_t*)0x7fff001fed49 = 0x1a;
    *(uint64_t*)0x7fff001fed48 = v5242;

    // 0x142259764: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v5351;

    // 0x142259773: mov qword ptr [rbp - 0x28], r14
    *(uint64_t*)0x7fff001fee08 = v5375;

    // 0x14225978a: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v5410;

    // 0x142259893: mov qword ptr [rbp - 0x90], r15
    *(uint64_t*)0x7fff001feda0 = v4058;

    // 0x1422598b5: mov qword ptr [rbp - 0x10], r10
    *(uint64_t*)0x7fff001fee20 = v5758;

    // 0x142259901: mov qword ptr [rcx + r12], r15
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0xd;
    *(uint8_t*)0x7fff001ff009 = 0x1f;
    *(uint64_t*)0x7fff001ff008 = v5835;

    // 0x142259905: and ebx, r14d
    *(bytes<0>*)<sym> = t505;

    // 0x14225993c: mov qword ptr [rbp - 0x18], rbx
    *(uint8_t*)0x7fff001fee1f = t506;
    *(uint8_t*)0x7fff001fee1e = t507;
    *(uint8_t*)0x7fff001fee1d = t508;
    *(uint8_t*)0x7fff001fee1c = t509;
    *(uint8_t*)0x7fff001fee1b = t510;
    *(uint8_t*)0x7fff001fee1a = t511;
    *(uint8_t*)0x7fff001fee19 = t512;
    *(uint64_t*)0x7fff001fee18 = v5851;

    // 0x142259950: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = t513;
    *(uint8_t*)0x7fff001fee06 = t514;
    *(uint8_t*)0x7fff001fee05 = t515;
    *(uint8_t*)0x7fff001fee04 = t516;
    *(uint8_t*)0x7fff001fee03 = t517;
    *(uint8_t*)0x7fff001fee02 = t518;
    *(uint8_t*)0x7fff001fee01 = t519;
    *(uint64_t*)0x7fff001fee00 = v5961;

    // 0x14225999f: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x61;
    *(uint8_t*)0x7fff001fed6e = 0x6f;
    *(uint8_t*)0x7fff001fed6d = 0x32;
    *(uint8_t*)0x7fff001fed6c = 0x2c;
    *(uint8_t*)0x7fff001fed6b = 0xdd;
    *(uint8_t*)0x7fff001fed6a = 0x26;
    *(uint8_t*)0x7fff001fed69 = 0x9e;
    *(uint64_t*)0x7fff001fed68 = v6031;

    // 0x1422599b3: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v6051;

    // 0x142259a57: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = t520;
    *(uint8_t*)0x7fff001fedae = t521;
    *(uint8_t*)0x7fff001fedad = t522;
    *(uint8_t*)0x7fff001fedac = t523;
    *(uint8_t*)0x7fff001fedab = t524;
    *(uint8_t*)0x7fff001fedaa = t525;
    *(uint8_t*)0x7fff001feda9 = t526;
    *(uint64_t*)0x7fff001feda8 = v6290;

    // 0x142259aab: mov qword ptr [rbp - 0x58], rbx
    *(uint64_t*)0x7fff001fedd8 = v6414;

    // 0x142259ac5: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t527;
    *(uint8_t*)0x7fff001fedce = t528;
    *(uint8_t*)0x7fff001fedcd = t529;
    *(uint8_t*)0x7fff001fedcc = t530;
    *(uint8_t*)0x7fff001fedcb = t531;
    *(uint8_t*)0x7fff001fedca = t532;
    *(uint8_t*)0x7fff001fedc9 = t533;
    *(uint64_t*)0x7fff001fedc8 = v6453;

    // 0x142259ad6: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t534;
    *(uint8_t*)0x7fff001fedd6 = t535;
    *(uint8_t*)0x7fff001fedd5 = t536;
    *(uint8_t*)0x7fff001fedd4 = t537;
    *(uint8_t*)0x7fff001fedd3 = t538;
    *(uint8_t*)0x7fff001fedd2 = t539;
    *(uint8_t*)0x7fff001fedd1 = t540;
    *(uint64_t*)0x7fff001fedd0 = v6478;

    // 0x142259ae7: mov edi, ebx
    *(bytes<0>*)<sym> = t541;

    // 0x142259ae9: and edi, r11d
    *(bytes<0>*)<sym> = t542;

    // 0x142259af1: mov eax, ebx
    *(bytes<0>*)<sym> = t541;

    // 0x142259af3: and eax, edx
    *(bytes<0>*)<sym> = t543;

    // 0x142259af5: add eax, eax
    *(bytes<0>*)<sym> = t544;

    // 0x142259af7: add edx, ebx
    *(bytes<0>*)<sym> = t545;

    // 0x142259af9: and edx, r11d
    *(bytes<0>*)<sym> = t546;

    // 0x142259afc: neg eax
    *(bytes<0>*)<sym> = t547;

    // 0x142259afe: lea r8d, [rbx + rax]
    *(bytes<0>*)<sym> = t548;

    // 0x142259b02: add r8d, 0x4f7b116
    *(bytes<0>*)<sym> = t549;

    // 0x142259b09: and r8d, r11d
    *(bytes<0>*)<sym> = t550;

    // 0x142259b13: mov r15d, r10d
    *(bytes<0>*)<sym> = t551;

    // 0x142259b16: and r15d, r11d
    *(bytes<0>*)<sym> = t552;

    // 0x142259b20: and eax, 0xce250d6
    *(bytes<0>*)<sym> = t553;

    // 0x142259b27: cmp r8d, edx
    *(bytes<0>*)<sym> = t554;

    // 0x142259b2d: cmp edx, edi
    *(bytes<0>*)<sym> = t555;

    // 0x142259b2f: adc r10d, 0x671286b
    *(bytes<0>*)<sym> = t556;

    // 0x142259b39: sub edx, eax
    *(bytes<0>*)<sym> = t557;

    // 0x142259b3b: sub edx, ecx
    *(bytes<0>*)<sym> = t558;

    // 0x142259b46: and edi, r11d
    *(bytes<0>*)<sym> = t559;

    // 0x142259b49: and r10d, r11d
    *(bytes<0>*)<sym> = t560;

    // 0x142259b5a: cmp edi, r10d
    *(bytes<0>*)<sym> = t561;

    // 0x142259b60: or eax, ecx
    *(bytes<0>*)<sym> = t562;

    // 0x142259b62: neg eax
    *(bytes<0>*)<sym> = t563;

    // 0x142259b64: test eax, 0xfffffff
    *(bytes<0>*)<sym> = t564;

    // 0x142259b72: cmp r10d, r15d
    *(bytes<0>*)<sym> = t565;

    // 0x142259b8d: movzx ecx, r11b
    *(bytes<0>*)<sym> = t566;
    *(bytes<0>*)<sym> = t567;

    // 0x142259c90: mov qword ptr [r12], rdi
    *(uint8_t*)0x7fff001fee47 = t568;
    *(uint8_t*)0x7fff001fee46 = t569;
    *(uint8_t*)0x7fff001fee45 = t570;
    *(uint8_t*)0x7fff001fee44 = t571;
    *(uint8_t*)0x7fff001fee43 = t572;
    *(uint8_t*)0x7fff001fee42 = t573;
    *(uint8_t*)0x7fff001fee41 = t574;
    *(uint64_t*)0x7fff001fee40 = v7114;

    // 0x142259c9b: mov qword ptr [r12 + 8], rdi
    *(uint8_t*)0x7fff001fee4f = t575;
    *(uint8_t*)0x7fff001fee4e = t576;
    *(uint8_t*)0x7fff001fee4d = t577;
    *(uint8_t*)0x7fff001fee4c = t578;
    *(uint8_t*)0x7fff001fee4b = t579;
    *(uint8_t*)0x7fff001fee4a = t580;
    *(uint8_t*)0x7fff001fee49 = t581;
    *(uint64_t*)0x7fff001fee48 = v7127;

    // 0x142259ca0: mov qword ptr [r12 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t582;
    *(uint8_t*)0x7fff001fee76 = t583;
    *(uint8_t*)0x7fff001fee75 = t584;
    *(uint8_t*)0x7fff001fee74 = t585;
    *(uint8_t*)0x7fff001fee73 = t586;
    *(uint8_t*)0x7fff001fee72 = t587;
    *(uint8_t*)0x7fff001fee71 = t588;
    *(uint64_t*)0x7fff001fee70 = v6951;

    // 0x142259ca5: mov qword ptr [r12 + 0x50], rdx
    *(uint8_t*)0x7fff001fee97 = t589;
    *(uint8_t*)0x7fff001fee96 = t590;
    *(uint8_t*)0x7fff001fee95 = t591;
    *(uint8_t*)0x7fff001fee94 = t592;
    *(uint8_t*)0x7fff001fee93 = t593;
    *(uint8_t*)0x7fff001fee92 = t594;
    *(uint8_t*)0x7fff001fee91 = t595;
    *(uint64_t*)0x7fff001fee90 = v7059;

    // 0x142259d1d: mov qword ptr [r12 + 0xe8], r13
    *(uint8_t*)0x7fff001fef2f = t596;
    *(uint8_t*)0x7fff001fef2e = t597;
    *(uint8_t*)0x7fff001fef2d = t598;
    *(uint8_t*)0x7fff001fef2c = t599;
    *(uint8_t*)0x7fff001fef2b = t600;
    *(uint8_t*)0x7fff001fef2a = t601;
    *(uint8_t*)0x7fff001fef29 = t602;
    *(uint64_t*)0x7fff001fef28 = v7301;

    // 0x142259d4b: mov qword ptr [r12 + 0xf0], rdi
    *(uint8_t*)0x7fff001fef37 = t603;
    *(uint8_t*)0x7fff001fef36 = t604;
    *(uint8_t*)0x7fff001fef35 = t605;
    *(uint8_t*)0x7fff001fef34 = t606;
    *(uint8_t*)0x7fff001fef33 = t607;
    *(uint8_t*)0x7fff001fef32 = t608;
    *(uint8_t*)0x7fff001fef31 = t609;
    *(uint64_t*)0x7fff001fef30 = v7351;

    // 0x142259d68: mov qword ptr [r12 + 0x100], rsi
    *(uint8_t*)0x7fff001fef47 = t610;
    *(uint8_t*)0x7fff001fef46 = t611;
    *(uint8_t*)0x7fff001fef45 = t612;
    *(uint8_t*)0x7fff001fef44 = t613;
    *(uint8_t*)0x7fff001fef43 = t614;
    *(uint8_t*)0x7fff001fef42 = t615;
    *(uint8_t*)0x7fff001fef41 = t616;
    *(uint64_t*)0x7fff001fef40 = v7386;

    // 0x142259e90: mov qword ptr [rbx + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t617;
    *(uint8_t*)0x7fff001fefb6 = t618;
    *(uint8_t*)0x7fff001fefb5 = t619;
    *(uint8_t*)0x7fff001fefb4 = t620;
    *(uint8_t*)0x7fff001fefb3 = t621;
    *(uint8_t*)0x7fff001fefb2 = t622;
    *(uint8_t*)0x7fff001fefb1 = t623;
    *(uint64_t*)0x7fff001fefb0 = v7733;

    // 0x142259ed9: mov qword ptr [rbx + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t624;
    *(uint8_t*)0x7fff001fefde = t625;
    *(uint8_t*)0x7fff001fefdd = t626;
    *(uint8_t*)0x7fff001fefdc = t627;
    *(uint8_t*)0x7fff001fefdb = t628;
    *(uint8_t*)0x7fff001fefda = t629;
    *(uint8_t*)0x7fff001fefd9 = t630;
    *(uint64_t*)0x7fff001fefd8 = v7818;

    // 0x140414cde: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x41;
    *(uint8_t*)0x7fff001feff9 = 0x4c;
    *(uint64_t*)0x7fff001feff8 = 0x140414ce2;

    // 0x1403b050f: call 0x14038d2b0
    *(uint64_t*)0x7fff001fee30 = 0x1403b0514;

    // 0x14038d2b0: mov qword ptr [rsp + 8], rcx
    *(uint8_t*)0x7fff001fee3f = t631;
    *(uint8_t*)0x7fff001fee3e = t632;
    *(uint8_t*)0x7fff001fee3d = t633;
    *(uint8_t*)0x7fff001fee3c = t634;
    *(uint8_t*)0x7fff001fee3b = t635;
    *(uint8_t*)0x7fff001fee3a = t636;
    *(uint8_t*)0x7fff001fee39 = t637;
    *(uint64_t*)0x7fff001fee38 = v8029;

    // 0x14038d2c0: mov qword ptr [rsp + 0x30], r8
    *(uint8_t*)0x7fff001fee67 = t638;
    *(uint8_t*)0x7fff001fee66 = t639;
    *(uint8_t*)0x7fff001fee65 = t640;
    *(uint8_t*)0x7fff001fee64 = t641;
    *(uint8_t*)0x7fff001fee63 = t642;
    *(uint8_t*)0x7fff001fee62 = t643;
    *(uint8_t*)0x7fff001fee61 = t644;
    *(uint64_t*)0x7fff001fee60 = v8035;

    // 0x14038d2c5: movups xmmword ptr [rsp + 0x38], xmm9
    *(uint128_t*)0x7fff001fee68 = 0x0;

    // 0x14038d2cb: mov qword ptr [rsp + 0x48], r12
    *(uint64_t*)0x7fff001fee78 = v8039;

    // 0x14038d2d0: mov qword ptr [rsp + 0x50], r14
    *(uint8_t*)0x7fff001fee87 = t645;
    *(uint8_t*)0x7fff001fee86 = t646;
    *(uint8_t*)0x7fff001fee85 = t647;
    *(uint8_t*)0x7fff001fee84 = t648;
    *(uint8_t*)0x7fff001fee83 = t649;
    *(uint8_t*)0x7fff001fee82 = t650;
    *(uint8_t*)0x7fff001fee81 = t651;
    *(uint64_t*)0x7fff001fee80 = v8041;

    // 0x14038d2d5: movups xmmword ptr [rsp + 0x58], xmm3
    *(uint128_t*)0x7fff001fee88 = 0x0;

    // 0x14038d2da: movups xmmword ptr [rsp + 0x68], xmm8
    *(uint128_t*)0x7fff001fee98 = 0x0;

    // 0x14038d2e0: movups xmmword ptr [rsp + 0x78], xmm5
    *(uint128_t*)0x7fff001feea8 = 0x0;

    // 0x14038d2e5: mov qword ptr [rsp + 0x88], rsi
    *(uint8_t*)0x7fff001feebf = t652;
    *(uint8_t*)0x7fff001feebe = t653;
    *(uint8_t*)0x7fff001feebd = t654;
    *(uint8_t*)0x7fff001feebc = t655;
    *(uint8_t*)0x7fff001feebb = t656;
    *(uint8_t*)0x7fff001feeba = t657;
    *(uint8_t*)0x7fff001feeb9 = t658;
    *(uint64_t*)0x7fff001feeb8 = v8049;

    // 0x14038d2ed: push rax
    *(uint8_t*)0x7fff001fee2f = t659;
    *(uint8_t*)0x7fff001fee2e = t660;
    *(uint8_t*)0x7fff001fee2d = t661;
    *(uint8_t*)0x7fff001fee2c = t662;
    *(uint8_t*)0x7fff001fee2b = t663;
    *(uint8_t*)0x7fff001fee2a = t664;
    *(uint8_t*)0x7fff001fee29 = t665;
    *(uint64_t*)0x7fff001fee28 = v8061;

    // 0x14038d2f0: mov qword ptr [rsp + 0x98], rax
    *(uint64_t*)0x7fff001feec0 = v8315;

    // 0x14038d2f9: movups xmmword ptr [rsp + 0x98], xmm15
    *(uint128_t*)0x7fff001feec8 = 0x0;

    // 0x14038d302: push rax
    *(uint8_t*)0x7fff001fee2f = t666;
    *(uint8_t*)0x7fff001fee2e = t667;
    *(uint8_t*)0x7fff001fee2d = t668;
    *(uint8_t*)0x7fff001fee2c = t669;
    *(uint8_t*)0x7fff001fee2b = t670;
    *(uint8_t*)0x7fff001fee2a = t671;
    *(uint8_t*)0x7fff001fee29 = t672;
    *(uint64_t*)0x7fff001fee28 = v8329;

    // 0x14038d30b: mov qword ptr [rsp + 0xb0], rax
    *(uint64_t*)0x7fff001feed8 = v8363;

    // 0x14038d31c: call 0x14038d3bb
    *(uint64_t*)0x7fff001fee28 = 0x14038d321;

    // 0x14038d3bb: push rax
    *(uint8_t*)0x7fff001fee27 = t673;
    *(uint8_t*)0x7fff001fee26 = t674;
    *(uint8_t*)0x7fff001fee25 = t675;
    *(uint8_t*)0x7fff001fee24 = t676;
    *(uint8_t*)0x7fff001fee23 = t677;
    *(uint8_t*)0x7fff001fee22 = t678;
    *(uint8_t*)0x7fff001fee21 = t679;
    *(uint64_t*)0x7fff001fee20 = v8376;

    // 0x14038d3bc: push rbx
    *(uint8_t*)0x7fff001fee1f = t680;
    *(uint8_t*)0x7fff001fee1e = t681;
    *(uint8_t*)0x7fff001fee1d = t682;
    *(uint8_t*)0x7fff001fee1c = t683;
    *(uint8_t*)0x7fff001fee1b = t684;
    *(uint8_t*)0x7fff001fee1a = t685;
    *(uint8_t*)0x7fff001fee19 = t686;
    *(uint64_t*)0x7fff001fee18 = v8079;

    // 0x14038d3cd: mov qword ptr [rsp + 0xd8], rbx
    *(uint64_t*)0x7fff001feef0 = v8438;

    // 0x14038d321: movups xmmword ptr [rsp + 0xc8], xmm14
    *(uint128_t*)0x7fff001feef8 = 0x0;

    // 0x14038d32a: movups xmmword ptr [rsp + 0xd8], xmm6
    *(uint8_t*)0x7fff001fef17 = 0x0;
    *(uint8_t*)0x7fff001fef16 = 0x0;
    *(uint8_t*)0x7fff001fef15 = 0x0;
    *(uint8_t*)0x7fff001fef14 = 0x0;
    *(uint8_t*)0x7fff001fef13 = 0x0;
    *(uint8_t*)0x7fff001fef12 = 0x0;
    *(uint8_t*)0x7fff001fef11 = 0x0;
    *(uint8_t*)0x7fff001fef10 = 0x0;
    *(uint128_t*)0x7fff001fef08 = 0x0;

    // 0x14038d332: mov qword ptr [rsp + 0xe8], r9
    *(uint8_t*)0x7fff001fef1f = t687;
    *(uint8_t*)0x7fff001fef1e = t688;
    *(uint8_t*)0x7fff001fef1d = t689;
    *(uint8_t*)0x7fff001fef1c = t690;
    *(uint8_t*)0x7fff001fef1b = t691;
    *(uint8_t*)0x7fff001fef1a = t692;
    *(uint8_t*)0x7fff001fef19 = t693;
    *(uint64_t*)0x7fff001fef18 = v8059;

    // 0x14038d33a: mov qword ptr [rsp + 0xf0], rax
    *(uint8_t*)0x7fff001fef27 = t694;
    *(uint8_t*)0x7fff001fef26 = t695;
    *(uint8_t*)0x7fff001fef25 = t696;
    *(uint8_t*)0x7fff001fef24 = t697;
    *(uint8_t*)0x7fff001fef23 = t698;
    *(uint8_t*)0x7fff001fef22 = t699;
    *(uint8_t*)0x7fff001fef21 = t700;
    *(uint64_t*)0x7fff001fef20 = v8454;

    // 0x14038d342: mov qword ptr [rsp + 0xf8], r13
    *(uint8_t*)0x7fff001fef2f = t701;
    *(uint8_t*)0x7fff001fef2e = t702;
    *(uint8_t*)0x7fff001fef2d = t703;
    *(uint8_t*)0x7fff001fef2c = t704;
    *(uint8_t*)0x7fff001fef2b = t705;
    *(uint8_t*)0x7fff001fef2a = t706;
    *(uint8_t*)0x7fff001fef29 = t707;
    *(uint64_t*)0x7fff001fef28 = v8063;

    // 0x14038d34a: mov qword ptr [rsp + 0x100], r15
    *(uint8_t*)0x7fff001fef37 = t708;
    *(uint8_t*)0x7fff001fef36 = t709;
    *(uint8_t*)0x7fff001fef35 = t710;
    *(uint8_t*)0x7fff001fef34 = t711;
    *(uint8_t*)0x7fff001fef33 = t712;
    *(uint8_t*)0x7fff001fef32 = t713;
    *(uint8_t*)0x7fff001fef31 = t714;
    *(uint64_t*)0x7fff001fef30 = v8065;

    // 0x14038d352: mov qword ptr [rsp + 0x108], r11
    *(uint64_t*)0x7fff001fef38 = v8067;

    // 0x14038d35a: movups xmmword ptr [rsp + 0x110], xmm11
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x0;
    *(uint8_t*)0x7fff001fef44 = 0x0;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x0;
    *(uint8_t*)0x7fff001fef41 = 0x0;
    *(uint128_t*)0x7fff001fef40 = 0x0;

    // 0x14038d363: mov qword ptr [rsp + 0x120], rbp
    *(uint8_t*)0x7fff001fef57 = t715;
    *(uint8_t*)0x7fff001fef56 = t716;
    *(uint8_t*)0x7fff001fef55 = t717;
    *(uint8_t*)0x7fff001fef54 = t718;
    *(uint8_t*)0x7fff001fef53 = t719;
    *(uint8_t*)0x7fff001fef52 = t720;
    *(uint8_t*)0x7fff001fef51 = t721;
    *(uint64_t*)0x7fff001fef50 = v8071;

    // 0x14038d36b: mov qword ptr [rsp + 0x128], r10
    *(uint8_t*)0x7fff001fef5f = 0x0;
    *(uint8_t*)0x7fff001fef5e = 0x0;
    *(uint8_t*)0x7fff001fef5d = 0x0;
    *(uint8_t*)0x7fff001fef5c = 0x0;
    *(uint8_t*)0x7fff001fef5b = 0x0;
    *(uint8_t*)0x7fff001fef5a = 0x0;
    *(uint8_t*)0x7fff001fef59 = 0x0;
    *(uint64_t*)0x7fff001fef58 = v8073;

    // 0x14038d373: movups xmmword ptr [rsp + 0x130], xmm4
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint128_t*)0x7fff001fef60 = 0x0;

    // 0x14038d37b: movups xmmword ptr [rsp + 0x140], xmm10
    *(uint8_t*)0x7fff001fef7f = 0x0;
    *(uint8_t*)0x7fff001fef7e = 0x0;
    *(uint8_t*)0x7fff001fef7d = 0x0;
    *(uint8_t*)0x7fff001fef7c = 0x0;
    *(uint8_t*)0x7fff001fef7b = 0x0;
    *(uint8_t*)0x7fff001fef7a = 0x0;
    *(uint8_t*)0x7fff001fef79 = 0x0;
    *(uint8_t*)0x7fff001fef78 = 0x0;
    *(uint8_t*)0x7fff001fef76 = 0x0;
    *(uint8_t*)0x7fff001fef75 = 0x0;
    *(uint8_t*)0x7fff001fef74 = 0x0;
    *(uint8_t*)0x7fff001fef73 = 0x0;
    *(uint8_t*)0x7fff001fef72 = 0x0;
    *(uint8_t*)0x7fff001fef71 = 0x0;
    *(uint128_t*)0x7fff001fef70 = 0x0;

    // 0x14038d384: mov qword ptr [rsp + 0x150], rbx
    *(uint8_t*)0x7fff001fef87 = t722;
    *(uint8_t*)0x7fff001fef86 = t723;
    *(uint8_t*)0x7fff001fef85 = t724;
    *(uint8_t*)0x7fff001fef84 = t725;
    *(uint8_t*)0x7fff001fef83 = t726;
    *(uint8_t*)0x7fff001fef82 = t727;
    *(uint8_t*)0x7fff001fef81 = t728;
    *(uint64_t*)0x7fff001fef80 = v8451;

    // 0x14038d38c: mov qword ptr [rsp + 0x158], rdi
    *(uint8_t*)0x7fff001fef8f = t729;
    *(uint8_t*)0x7fff001fef8e = t730;
    *(uint8_t*)0x7fff001fef8d = t731;
    *(uint8_t*)0x7fff001fef8c = t732;
    *(uint8_t*)0x7fff001fef8b = t733;
    *(uint8_t*)0x7fff001fef8a = t734;
    *(uint8_t*)0x7fff001fef89 = t735;
    *(uint64_t*)0x7fff001fef88 = v8081;

    // 0x14038d394: movups xmmword ptr [rsp + 0x160], xmm0
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x14038d39c: mov qword ptr [rsp + 0x170], rdx
    *(uint8_t*)0x7fff001fefa7 = t736;
    *(uint8_t*)0x7fff001fefa6 = t737;
    *(uint8_t*)0x7fff001fefa5 = t738;
    *(uint8_t*)0x7fff001fefa4 = t739;
    *(uint8_t*)0x7fff001fefa3 = t740;
    *(uint8_t*)0x7fff001fefa2 = t741;
    *(uint8_t*)0x7fff001fefa1 = t742;
    *(uint64_t*)0x7fff001fefa0 = v8085;

    // 0x14038d3a4: movups xmmword ptr [rsp + 0x178], xmm1
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint128_t*)0x7fff001fefa8 = 0x0;

    // 0x14038d3ac: movups xmmword ptr [rsp + 0x188], xmm13
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x1400df7b4: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd0 = v8754;

    // 0x14038efd4: test rax, rax
    *(bytes<0>*)<sym> = v8776;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t743;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed8f = v8142;
    *(uint8_t*)0x7fff001fed8e = v8143;
    *(uint8_t*)0x7fff001fed8d = v8144;
    *(uint8_t*)0x7fff001fed8c = v8145;
    *(uint8_t*)0x7fff001fed8b = v8146;
    *(uint8_t*)0x7fff001fed8a = v8147;
    *(uint8_t*)0x7fff001fed89 = v8148;
    *(uint8_t*)0x7fff001fed87 = v8123;
    *(uint8_t*)0x7fff001fed86 = v8124;
    *(uint8_t*)0x7fff001fed85 = v8125;
    *(uint8_t*)0x7fff001fed84 = v8126;
    *(uint8_t*)0x7fff001fed83 = v8127;
    *(uint8_t*)0x7fff001fed82 = v8128;
    *(uint8_t*)0x7fff001fed81 = v8129;
    *(uint128_t*)0x7fff001fed80 = v8809;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe80;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint128_t*)0x7fff001fed90 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe90;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t744;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedaf = v8172;
    *(uint8_t*)0x7fff001fedae = v8173;
    *(uint8_t*)0x7fff001fedad = v8174;
    *(uint8_t*)0x7fff001fedac = v8175;
    *(uint8_t*)0x7fff001fedab = v8176;
    *(uint8_t*)0x7fff001fedaa = v8177;
    *(uint8_t*)0x7fff001feda9 = v8178;
    *(uint8_t*)0x7fff001feda7 = v8153;
    *(uint8_t*)0x7fff001feda6 = v8154;
    *(uint8_t*)0x7fff001feda5 = v8155;
    *(uint8_t*)0x7fff001feda4 = v8156;
    *(uint8_t*)0x7fff001feda3 = v8157;
    *(uint8_t*)0x7fff001feda2 = v8158;
    *(uint8_t*)0x7fff001feda1 = v8159;
    *(uint128_t*)0x7fff001feda0 = v8886;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffea0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint128_t*)0x7fff001fedb0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffeb0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t745;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedcf = v8213;
    *(uint8_t*)0x7fff001fedce = v8214;
    *(uint8_t*)0x7fff001fedcd = v8215;
    *(uint8_t*)0x7fff001fedcc = v8216;
    *(uint8_t*)0x7fff001fedcb = v8217;
    *(uint8_t*)0x7fff001fedca = v8218;
    *(uint8_t*)0x7fff001fedc9 = v8219;
    *(uint8_t*)0x7fff001fedc7 = v8202;
    *(uint8_t*)0x7fff001fedc6 = v8203;
    *(uint8_t*)0x7fff001fedc5 = v8204;
    *(uint8_t*)0x7fff001fedc4 = v8205;
    *(uint8_t*)0x7fff001fedc3 = v8206;
    *(uint8_t*)0x7fff001fedc2 = v8207;
    *(uint8_t*)0x7fff001fedc1 = v8208;
    *(uint128_t*)0x7fff001fedc0 = v8963;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffec0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint128_t*)0x7fff001fedd0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffed0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint128_t*)0x7fff001fede0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffee0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint128_t*)0x7fff001fedf0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffef0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t746;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee0f = v8319;
    *(uint8_t*)0x7fff001fee0e = v8320;
    *(uint8_t*)0x7fff001fee0d = v8321;
    *(uint8_t*)0x7fff001fee0c = v8322;
    *(uint8_t*)0x7fff001fee0b = v8323;
    *(uint8_t*)0x7fff001fee0a = v8324;
    *(uint8_t*)0x7fff001fee09 = v8325;
    *(uint8_t*)0x7fff001fee07 = v8281;
    *(uint8_t*)0x7fff001fee06 = v8282;
    *(uint8_t*)0x7fff001fee05 = v8283;
    *(uint8_t*)0x7fff001fee04 = v8284;
    *(uint8_t*)0x7fff001fee03 = v8285;
    *(uint8_t*)0x7fff001fee02 = v8286;
    *(uint8_t*)0x7fff001fee01 = v8287;
    *(uint128_t*)0x7fff001fee00 = v9116;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff00;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint128_t*)0x7fff001fee10 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff10;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x7f;
    *(uint8_t*)0x7fff001fee24 = 0xff;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x1f;
    *(uint8_t*)0x7fff001fee21 = 0xef;
    *(uint128_t*)0x7fff001fee20 = 0x7fff001feff8;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff20;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x0;
    *(uint8_t*)0x7fff001fee39 = 0x3d;
    *(uint8_t*)0x7fff001fee37 = 0x0;
    *(uint8_t*)0x7fff001fee36 = 0x0;
    *(uint8_t*)0x7fff001fee35 = 0x0;
    *(uint8_t*)0x7fff001fee34 = 0x0;
    *(uint8_t*)0x7fff001fee33 = 0x0;
    *(uint8_t*)0x7fff001fee32 = 0x0;
    *(uint8_t*)0x7fff001fee31 = 0x0;
    *(uint128_t*)0x7fff001fee30 = 0x140003dc30000000000000000;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff30;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint8_t*)0x7fff001fee47 = 0x0;
    *(uint8_t*)0x7fff001fee46 = 0x0;
    *(uint8_t*)0x7fff001fee45 = 0x0;
    *(uint8_t*)0x7fff001fee44 = 0x0;
    *(uint8_t*)0x7fff001fee43 = 0x0;
    *(uint8_t*)0x7fff001fee42 = 0x0;
    *(uint8_t*)0x7fff001fee41 = 0x0;
    *(uint128_t*)0x7fff001fee40 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff40;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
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

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff50;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t747;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee6f = v8509;
    *(uint8_t*)0x7fff001fee6e = v8510;
    *(uint8_t*)0x7fff001fee6d = v8511;
    *(uint8_t*)0x7fff001fee6c = v8512;
    *(uint8_t*)0x7fff001fee6b = v8513;
    *(uint8_t*)0x7fff001fee6a = v8514;
    *(uint8_t*)0x7fff001fee69 = v8515;
    *(uint8_t*)0x7fff001fee67 = v8498;
    *(uint8_t*)0x7fff001fee66 = v8499;
    *(uint8_t*)0x7fff001fee65 = v8500;
    *(uint8_t*)0x7fff001fee64 = v8501;
    *(uint8_t*)0x7fff001fee63 = v8502;
    *(uint8_t*)0x7fff001fee62 = v8503;
    *(uint8_t*)0x7fff001fee61 = v8504;
    *(uint128_t*)0x7fff001fee60 = v9345;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff60;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t748;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee7f = v8531;
    *(uint8_t*)0x7fff001fee7e = v8532;
    *(uint8_t*)0x7fff001fee7d = v8533;
    *(uint8_t*)0x7fff001fee7c = v8534;
    *(uint8_t*)0x7fff001fee7b = v8535;
    *(uint8_t*)0x7fff001fee7a = v8536;
    *(uint8_t*)0x7fff001fee79 = v8537;
    *(uint8_t*)0x7fff001fee77 = v8520;
    *(uint8_t*)0x7fff001fee76 = v8521;
    *(uint8_t*)0x7fff001fee75 = v8522;
    *(uint8_t*)0x7fff001fee74 = v8523;
    *(uint8_t*)0x7fff001fee73 = v8524;
    *(uint8_t*)0x7fff001fee72 = v8525;
    *(uint8_t*)0x7fff001fee71 = v8526;
    *(uint128_t*)0x7fff001fee70 = v9384;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff70;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x0;
    *(uint8_t*)0x7fff001fee87 = 0x0;
    *(uint8_t*)0x7fff001fee86 = 0x0;
    *(uint8_t*)0x7fff001fee85 = 0x0;
    *(uint8_t*)0x7fff001fee84 = 0x0;
    *(uint8_t*)0x7fff001fee83 = 0x0;
    *(uint8_t*)0x7fff001fee82 = 0x0;
    *(uint8_t*)0x7fff001fee81 = 0x0;
    *(uint128_t*)0x7fff001fee80 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff80;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t749;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee9f = v8572;
    *(uint8_t*)0x7fff001fee9e = v8573;
    *(uint8_t*)0x7fff001fee9d = v8574;
    *(uint8_t*)0x7fff001fee9c = v8575;
    *(uint8_t*)0x7fff001fee9b = v8576;
    *(uint8_t*)0x7fff001fee9a = v8577;
    *(uint8_t*)0x7fff001fee99 = v8578;
    *(uint8_t*)0x7fff001fee97 = v8553;
    *(uint8_t*)0x7fff001fee96 = v8554;
    *(uint8_t*)0x7fff001fee95 = v8555;
    *(uint8_t*)0x7fff001fee94 = v8556;
    *(uint8_t*)0x7fff001fee93 = v8557;
    *(uint8_t*)0x7fff001fee92 = v8558;
    *(uint8_t*)0x7fff001fee91 = v8559;
    *(uint128_t*)0x7fff001fee90 = v9461;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff90;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feeaf = 0x0;
    *(uint8_t*)0x7fff001feeae = 0x0;
    *(uint8_t*)0x7fff001feead = 0x0;
    *(uint8_t*)0x7fff001feeac = 0x0;
    *(uint8_t*)0x7fff001feeab = 0x0;
    *(uint8_t*)0x7fff001feeaa = 0x0;
    *(uint8_t*)0x7fff001feea9 = 0x0;
    *(uint8_t*)0x7fff001feea7 = 0x0;
    *(uint8_t*)0x7fff001feea6 = 0x0;
    *(uint8_t*)0x7fff001feea5 = 0x0;
    *(uint8_t*)0x7fff001feea4 = 0x0;
    *(uint8_t*)0x7fff001feea3 = 0x0;
    *(uint8_t*)0x7fff001feea2 = 0x0;
    *(uint8_t*)0x7fff001feea1 = 0x0;
    *(uint128_t*)0x7fff001feea0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffa0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint8_t*)0x7fff001feeb7 = 0x0;
    *(uint8_t*)0x7fff001feeb6 = 0x0;
    *(uint8_t*)0x7fff001feeb5 = 0x0;
    *(uint8_t*)0x7fff001feeb4 = 0x0;
    *(uint8_t*)0x7fff001feeb3 = 0x0;
    *(uint8_t*)0x7fff001feeb2 = 0x0;
    *(uint8_t*)0x7fff001feeb1 = 0x0;
    *(uint128_t*)0x7fff001feeb0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffb0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t750;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feecf = v8632;
    *(uint8_t*)0x7fff001feece = v8633;
    *(uint8_t*)0x7fff001feecd = v8634;
    *(uint8_t*)0x7fff001feecc = v8635;
    *(uint8_t*)0x7fff001feecb = v8636;
    *(uint8_t*)0x7fff001feeca = v8637;
    *(uint8_t*)0x7fff001feec9 = v8638;
    *(uint8_t*)0x7fff001feec7 = v8613;
    *(uint8_t*)0x7fff001feec6 = v8614;
    *(uint8_t*)0x7fff001feec5 = v8615;
    *(uint8_t*)0x7fff001feec4 = v8616;
    *(uint8_t*)0x7fff001feec3 = v8617;
    *(uint8_t*)0x7fff001feec2 = v8618;
    *(uint8_t*)0x7fff001feec1 = v8619;
    *(uint128_t*)0x7fff001feec0 = v9576;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffc0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t751;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feedf = v8662;
    *(uint8_t*)0x7fff001feede = v8663;
    *(uint8_t*)0x7fff001feedd = v8664;
    *(uint8_t*)0x7fff001feedc = v8665;
    *(uint8_t*)0x7fff001feedb = v8666;
    *(uint8_t*)0x7fff001feeda = v8667;
    *(uint8_t*)0x7fff001feed9 = v8668;
    *(uint8_t*)0x7fff001feed7 = v8643;
    *(uint8_t*)0x7fff001feed6 = v8644;
    *(uint8_t*)0x7fff001feed5 = v8645;
    *(uint8_t*)0x7fff001feed4 = v8646;
    *(uint8_t*)0x7fff001feed3 = v8647;
    *(uint8_t*)0x7fff001feed2 = v8648;
    *(uint8_t*)0x7fff001feed1 = v8649;
    *(uint128_t*)0x7fff001feed0 = v9615;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffd0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t752;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feeef = v8673;
    *(uint8_t*)0x7fff001feeee = v8674;
    *(uint8_t*)0x7fff001feeed = v8675;
    *(uint8_t*)0x7fff001feeec = v8676;
    *(uint8_t*)0x7fff001feeeb = v8677;
    *(uint8_t*)0x7fff001feeea = v8678;
    *(uint8_t*)0x7fff001feee9 = v8679;
    *(uint8_t*)0x7fff001feee7 = v8654;
    *(uint8_t*)0x7fff001feee6 = v8655;
    *(uint8_t*)0x7fff001feee5 = v8656;
    *(uint8_t*)0x7fff001feee4 = v8657;
    *(uint8_t*)0x7fff001feee3 = v8658;
    *(uint8_t*)0x7fff001feee2 = v8659;
    *(uint8_t*)0x7fff001feee1 = v8660;
    *(uint128_t*)0x7fff001feee0 = v9654;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffe0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feef7 = 0x0;
    *(uint8_t*)0x7fff001feef6 = 0x0;
    *(uint8_t*)0x7fff001feef5 = 0x0;
    *(uint8_t*)0x7fff001feef4 = 0x0;
    *(uint8_t*)0x7fff001feef3 = 0x0;
    *(uint8_t*)0x7fff001feef2 = 0x0;
    *(uint8_t*)0x7fff001feef1 = 0x0;
    *(uint128_t*)0x7fff001feef0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffff0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef0f = 0x0;
    *(uint8_t*)0x7fff001fef0e = 0x0;
    *(uint8_t*)0x7fff001fef0d = 0x0;
    *(uint8_t*)0x7fff001fef0c = 0x0;
    *(uint8_t*)0x7fff001fef0b = 0x0;
    *(uint8_t*)0x7fff001fef0a = 0x0;
    *(uint8_t*)0x7fff001fef09 = 0x0;
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x0;
    *(uint8_t*)0x7fff001fef04 = 0x0;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x0;
    *(uint8_t*)0x7fff001fef01 = 0x0;
    *(uint128_t*)0x7fff001fef00 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417c3189: push rbp
    *(uint8_t*)0x7fff001fed77 = t715;
    *(uint8_t*)0x7fff001fed76 = t716;
    *(uint8_t*)0x7fff001fed75 = t717;
    *(uint8_t*)0x7fff001fed74 = t718;
    *(uint8_t*)0x7fff001fed73 = t719;
    *(uint8_t*)0x7fff001fed72 = t720;
    *(uint8_t*)0x7fff001fed71 = t721;
    *(uint64_t*)0x7fff001fed70 = v8071;

    // 0x1417c318a: mov eax, dword ptr [r12]
    *(bytes<0>*)<sym> = t753;

    // 0x1417c31ed: mov qword ptr [r9 - 8], r11
    *(uint8_t*)0x7fff001feff7 = t754;
    *(uint8_t*)0x7fff001feff6 = t755;
    *(uint8_t*)0x7fff001feff5 = t756;
    *(uint8_t*)0x7fff001feff4 = t757;
    *(uint8_t*)0x7fff001feff3 = t758;
    *(uint8_t*)0x7fff001feff2 = t759;
    *(uint8_t*)0x7fff001feff1 = t760;
    *(uint64_t*)0x7fff001feff0 = v9819;

    // 0x1417c31f1: mov qword ptr [r9 - 0x10], rdi
    *(uint8_t*)0x7fff001fefef = t761;
    *(uint8_t*)0x7fff001fefee = t762;
    *(uint8_t*)0x7fff001fefed = t763;
    *(uint8_t*)0x7fff001fefec = t764;
    *(uint8_t*)0x7fff001fefeb = t765;
    *(uint8_t*)0x7fff001fefea = t766;
    *(uint8_t*)0x7fff001fefe9 = t767;
    *(uint64_t*)0x7fff001fefe8 = v9807;

    // 0x1417c31f5: mov qword ptr [r9 - 0x18], r10
    *(uint8_t*)0x7fff001fefe7 = t768;
    *(uint8_t*)0x7fff001fefe6 = t769;
    *(uint8_t*)0x7fff001fefe5 = t770;
    *(uint8_t*)0x7fff001fefe4 = t771;
    *(uint8_t*)0x7fff001fefe3 = t772;
    *(uint8_t*)0x7fff001fefe2 = t773;
    *(uint8_t*)0x7fff001fefe1 = t774;
    *(uint64_t*)0x7fff001fefe0 = v9817;

    // 0x1417c31f9: mov qword ptr [r9 - 0x20], rsi
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v9805;

    // 0x1417c31fd: mov qword ptr [r9 - 0x28], r8
    *(uint8_t*)0x7fff001fefd7 = t775;
    *(uint8_t*)0x7fff001fefd6 = t776;
    *(uint8_t*)0x7fff001fefd5 = t777;
    *(uint8_t*)0x7fff001fefd4 = t778;
    *(uint8_t*)0x7fff001fefd3 = t779;
    *(uint8_t*)0x7fff001fefd2 = t780;
    *(uint8_t*)0x7fff001fefd1 = t781;
    *(uint64_t*)0x7fff001fefd0 = v9809;

    // 0x1417c3201: mov qword ptr [r9 - 0x30], r13
    *(uint8_t*)0x7fff001fefcf = t782;
    *(uint8_t*)0x7fff001fefce = t783;
    *(uint8_t*)0x7fff001fefcd = t784;
    *(uint8_t*)0x7fff001fefcc = t785;
    *(uint8_t*)0x7fff001fefcb = t786;
    *(uint8_t*)0x7fff001fefca = t787;
    *(uint8_t*)0x7fff001fefc9 = t788;
    *(uint64_t*)0x7fff001fefc8 = v9825;

    // 0x1417c3205: mov qword ptr [r9 - 0x38], r14
    *(uint8_t*)0x7fff001fefc7 = t789;
    *(uint8_t*)0x7fff001fefc6 = t790;
    *(uint8_t*)0x7fff001fefc5 = t791;
    *(uint8_t*)0x7fff001fefc4 = t792;
    *(uint8_t*)0x7fff001fefc3 = t793;
    *(uint8_t*)0x7fff001fefc2 = t794;
    *(uint8_t*)0x7fff001fefc1 = t795;
    *(uint64_t*)0x7fff001fefc0 = v9821;

    // 0x1417c3209: mov qword ptr [r9 - 0x40], r15
    *(uint8_t*)0x7fff001fefbf = t796;
    *(uint8_t*)0x7fff001fefbe = t797;
    *(uint8_t*)0x7fff001fefbd = t798;
    *(uint8_t*)0x7fff001fefbc = t799;
    *(uint8_t*)0x7fff001fefbb = t800;
    *(uint8_t*)0x7fff001fefba = t801;
    *(uint8_t*)0x7fff001fefb9 = t802;
    *(uint64_t*)0x7fff001fefb8 = v9823;

    // 0x1417c320d: mov byte ptr [r9 - 0x81], bl
    *(uint8_t*)0x7fff001fef77 = v9364;
    *(uint8_t*)0x7fff001fef77 = v9364;

    // 0x1417c3214: mov qword ptr [r9 - 0x70], rbp
    *(uint8_t*)0x7fff001fef8f = t803;
    *(uint8_t*)0x7fff001fef8e = t804;
    *(uint8_t*)0x7fff001fef8d = t805;
    *(uint8_t*)0x7fff001fef8c = t806;
    *(uint8_t*)0x7fff001fef8b = t807;
    *(uint8_t*)0x7fff001fef8a = t808;
    *(uint8_t*)0x7fff001fef89 = t809;
    *(uint64_t*)0x7fff001fef88 = v9827;

    // 0x1417c321c: mov qword ptr [r9 - 0x48], 0xeacc8e7
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0xe;
    *(uint8_t*)0x7fff001fefb2 = 0xac;
    *(uint8_t*)0x7fff001fefb1 = 0xc8;
    *(uint64_t*)0x7fff001fefb0 = 0xeacc8e7;

    // 0x1417c3224: mov qword ptr [rcx + 0x373f55], rsi
    *(uint8_t*)0x140377d1f = 0x0;
    *(uint8_t*)0x140377d1e = 0x0;
    *(uint8_t*)0x140377d1d = 0x7f;
    *(uint8_t*)0x140377d1c = 0xff;
    *(uint8_t*)0x140377d1b = 0x0;
    *(uint8_t*)0x140377d1a = 0x1f;
    *(uint8_t*)0x140377d19 = 0xef;
    *(uint64_t*)0x140377d18 = v9932;

    // 0x1417c3232: mov qword ptr [r9 - 0xb0], rdi
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x1;
    *(uint8_t*)0x7fff001fef4b = 0x40;
    *(uint8_t*)0x7fff001fef4a = 0x1b;
    *(uint8_t*)0x7fff001fef49 = 0x8;
    *(uint64_t*)0x7fff001fef48 = v9956;

    // 0x1417c3246: mov qword ptr [r12], rdi
    *(uint8_t*)0x7fff001fed87 = t810;
    *(uint8_t*)0x7fff001fed86 = t811;
    *(uint8_t*)0x7fff001fed85 = t812;
    *(uint8_t*)0x7fff001fed84 = t813;
    *(uint8_t*)0x7fff001fed83 = t814;
    *(uint8_t*)0x7fff001fed82 = t815;
    *(uint8_t*)0x7fff001fed81 = t816;
    *(uint64_t*)0x7fff001fed80 = v9971;

    // 0x1417c324a: mov qword ptr [r12 + 0x80], rdx
    *(uint8_t*)0x7fff001fee07 = t817;
    *(uint8_t*)0x7fff001fee06 = t818;
    *(uint8_t*)0x7fff001fee05 = t819;
    *(uint8_t*)0x7fff001fee04 = t820;
    *(uint8_t*)0x7fff001fee03 = t821;
    *(uint8_t*)0x7fff001fee02 = t822;
    *(uint8_t*)0x7fff001fee01 = t823;
    *(uint64_t*)0x7fff001fee00 = v9803;

    // 0x1417c3252: mov qword ptr [r12 + 0xe8], rsi
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x7f;
    *(uint8_t*)0x7fff001fee6c = 0xff;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x1f;
    *(uint8_t*)0x7fff001fee69 = 0xef;
    *(uint64_t*)0x7fff001fee68 = v9932;

    // 0x1417c325a: mov qword ptr [r12 + 0x118], rax
    *(uint8_t*)0x7fff001fee9f = t824;
    *(uint8_t*)0x7fff001fee9e = t825;
    *(uint8_t*)0x7fff001fee9d = t826;
    *(uint8_t*)0x7fff001fee9c = t827;
    *(uint8_t*)0x7fff001fee9b = t635;
    *(uint8_t*)0x7fff001fee9a = t636;
    *(uint8_t*)0x7fff001fee99 = t637;
    *(uint64_t*)0x7fff001fee98 = v9801;

    // 0x1417c3262: mov qword ptr [r12 + 0x168], 0x13880
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x0;
    *(uint8_t*)0x7fff001feeec = 0x0;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1;
    *(uint8_t*)0x7fff001feee9 = 0x38;
    *(uint64_t*)0x7fff001feee8 = 0x13880;

    // 0x14044bafc: call 0x14038d3d8
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x1;
    *(uint8_t*)0x7fff001fed7b = 0x40;
    *(uint8_t*)0x7fff001fed7a = 0x44;
    *(uint8_t*)0x7fff001fed79 = 0xbb;
    *(uint64_t*)0x7fff001fed78 = 0x14044bb01;

    // 0x14044bb09: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x1;
    *(uint8_t*)0x7fff001fef3b = 0x40;
    *(uint8_t*)0x7fff001fef3a = 0x44;
    *(uint8_t*)0x7fff001fef39 = 0xbb;
    *(uint64_t*)0x7fff001fef38 = 0x14044bb0d;

    // 0x1401b087e: push rsi
    *(uint8_t*)0x7fff001fef37 = t828;
    *(uint8_t*)0x7fff001fef36 = t829;
    *(uint8_t*)0x7fff001fef35 = t830;
    *(uint8_t*)0x7fff001fef34 = t831;
    *(uint8_t*)0x7fff001fef33 = t832;
    *(uint8_t*)0x7fff001fef32 = t833;
    *(uint8_t*)0x7fff001fef31 = t834;
    *(uint64_t*)0x7fff001fef30 = v10079;

    // 0x1401b087f: push rdi
    *(uint8_t*)0x7fff001fef2f = t835;
    *(uint8_t*)0x7fff001fef2e = t836;
    *(uint8_t*)0x7fff001fef2d = t837;
    *(uint8_t*)0x7fff001fef2c = t838;
    *(uint8_t*)0x7fff001fef2b = t839;
    *(uint8_t*)0x7fff001fef2a = t840;
    *(uint8_t*)0x7fff001fef29 = t841;
    *(uint64_t*)0x7fff001fef28 = v10111;

    // 0x1401b0880: push rbx
    *(uint8_t*)0x7fff001fef27 = t842;
    *(uint8_t*)0x7fff001fef26 = t843;
    *(uint8_t*)0x7fff001fef25 = t844;
    *(uint8_t*)0x7fff001fef24 = t845;
    *(uint8_t*)0x7fff001fef23 = t846;
    *(uint8_t*)0x7fff001fef22 = t847;
    *(uint8_t*)0x7fff001fef21 = t848;
    *(uint64_t*)0x7fff001fef20 = v10109;

    // 0x1401b090a: call r9
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x1;
    *(uint8_t*)0x7fff001feefb = 0x40;
    *(uint8_t*)0x7fff001feefa = 0x1b;
    *(uint8_t*)0x7fff001feef9 = 0x9;
    *(uint64_t*)0x7fff001feef8 = 0x1401b090d;

    // 0xa4886b32d6c47ec0: add byte ptr [rax], al
    *(uint8_t*)0xeae7d925cf485c72 = t849;
    *(uint8_t*)0xeae7d925cf485c72 = t849;

    // 0xa4886b32d6c47ec2: add byte ptr [rax], al
    *(uint8_t*)0xeae7d925cf485c72 = t850;
    *(uint8_t*)0xeae7d925cf485c72 = t850;

    // 0xa4886b32d6c47ec4: add byte ptr [rax], al
    *(uint8_t*)0xeae7d925cf485c72 = t851;
    *(uint8_t*)0xeae7d925cf485c72 = t851;

    // 0xa4886b32d6c47ec6: add byte ptr [rax], al
    *(uint8_t*)0xeae7d925cf485c72 = t852;
    *(uint8_t*)0xeae7d925cf485c72 = t852;

    // 0xa4886b32d6c47ec8: add byte ptr [rax], al
    *(uint8_t*)0xeae7d925cf485c72 = t853;
    *(uint8_t*)0xeae7d925cf485c72 = t853;

    // 0xa4886b32d6c47eca: add byte ptr [rax], al
    *(uint8_t*)0xeae7d925cf485c72 = t854;
    *(uint8_t*)0xeae7d925cf485c72 = t854;

    // 0xa4886b32d6c47ecc: add byte ptr [rax], al
    *(uint8_t*)0xeae7d925cf485c72 = t855;
    *(uint8_t*)0xeae7d925cf485c72 = t855;

    // 0xa4886b32d6c47ece: add byte ptr [rax], al
    *(uint8_t*)0xeae7d925cf485c72 = t856;
    *(uint8_t*)0xeae7d925cf485c72 = t856;

    // 0xa4886b32d6c47ed0: add byte ptr [rax], al
    *(uint8_t*)0xeae7d925cf485c72 = t857;
    *(uint8_t*)0xeae7d925cf485c72 = t857;

    // 0xa4886b32d6c47ed2: add byte ptr [rax], al
    *(uint8_t*)0xeae7d925cf485c72 = t858;
    *(uint8_t*)0xeae7d925cf485c72 = t858;

    // 0xa4886b32d6c47ed4: add byte ptr [rax], al
    *(uint8_t*)0xeae7d925cf485c72 = t859;
    *(uint8_t*)0xeae7d925cf485c72 = t859;

    // 0xa4886b32d6c47ed6: add byte ptr [rax], al
    *(uint8_t*)0xeae7d925cf485c72 = t860;
    *(uint8_t*)0xeae7d925cf485c72 = t860;

    // 0xa4886b32d6c47ed8: add byte ptr [rax], al
    *(uint8_t*)0xeae7d925cf485c72 = t861;
    *(uint8_t*)0xeae7d925cf485c72 = t861;

    // 0xa4886b32d6c47eda: add byte ptr [rax], al
    *(uint8_t*)0xeae7d925cf485c72 = t862;
    *(uint8_t*)0xeae7d925cf485c72 = t862;

    // 0xa4886b32d6c47edc: add byte ptr [rax], al
    *(uint8_t*)0xeae7d925cf485c72 = t863;
    *(uint8_t*)0xeae7d925cf485c72 = t863;

    // 0xa4886b32d6c47ede: add byte ptr [rax], al
    *(uint8_t*)0xeae7d925cf485c72 = t864;
    *(uint8_t*)0xeae7d925cf485c72 = t864;

    // 0xa4886b32d6c47ee0: add byte ptr [rax], al
    *(uint8_t*)0xeae7d925cf485c72 = t865;
    *(uint8_t*)0xeae7d925cf485c72 = t865;

    // 0xa4886b32d6c47ee2: add byte ptr [rax], al
    *(uint8_t*)0xeae7d925cf485c72 = t866;
    *(uint8_t*)0xeae7d925cf485c72 = t866;

    // 0xa4886b32d6c47ee4: add byte ptr [rax], al
    *(uint8_t*)0xeae7d925cf485c72 = t867;
    *(uint8_t*)0xeae7d925cf485c72 = t867;

    // 0xa4886b32d6c47ee6: add byte ptr [rax], al
    *(uint8_t*)0xeae7d925cf485c72 = t868;
    *(uint8_t*)0xeae7d925cf485c72 = t868;

    // 0xa4886b32d6c47ee8: add byte ptr [rax], al
    *(uint8_t*)0xeae7d925cf485c72 = t869;
    *(uint8_t*)0xeae7d925cf485c72 = t869;

    // 0xa4886b32d6c47eea: add byte ptr [rax], al
    *(uint8_t*)0xeae7d925cf485c72 = t870;
    *(uint8_t*)0xeae7d925cf485c72 = t870;

    // 0xa4886b32d6c47eec: add byte ptr [rax], al
    *(uint8_t*)0xeae7d925cf485c72 = t871;
    *(uint8_t*)0xeae7d925cf485c72 = t871;

    // 0xa4886b32d6c47eee: add byte ptr [rax], al
    *(uint8_t*)0xeae7d925cf485c72 = t872;
    *(uint8_t*)0xeae7d925cf485c72 = t872;

    // 0xa4886b32d6c47ef0: add byte ptr [rax], al
    *(uint8_t*)0xeae7d925cf485c72 = t873;
    *(uint8_t*)0xeae7d925cf485c72 = t873;

    // 0xa4886b32d6c47ef2: add byte ptr [rax], al
    *(uint8_t*)0xeae7d925cf485c72 = t874;
    *(uint8_t*)0xeae7d925cf485c72 = t874;

    // 0xa4886b32d6c47ef4: add byte ptr [rax], al
    *(uint8_t*)0xeae7d925cf485c72 = t875;
    *(uint8_t*)0xeae7d925cf485c72 = t875;

    // 0xa4886b32d6c47ef6: add byte ptr [rax], al
    *(uint8_t*)0xeae7d925cf485c72 = t876;
    *(uint8_t*)0xeae7d925cf485c72 = t876;

    // 0xa4886b32d6c47ef8: add byte ptr [rax], al
    *(uint8_t*)0xeae7d925cf485c72 = t877;
    *(uint8_t*)0xeae7d925cf485c72 = t877;

    // 0xa4886b32d6c47efa: add byte ptr [rax], al
    *(uint8_t*)0xeae7d925cf485c72 = t878;
    *(uint8_t*)0xeae7d925cf485c72 = t878;

    // 0xa4886b32d6c47efc: add byte ptr [rax], al
    *(uint8_t*)0xeae7d925cf485c72 = t879;
    *(uint8_t*)0xeae7d925cf485c72 = t879;

    // 0xa4886b32d6c47efe: add byte ptr [rax], al
    *(uint8_t*)0xeae7d925cf485c72 = t880;
    *(uint8_t*)0xeae7d925cf485c72 = t880;

    // 0xa4886b32d6c47f00: add byte ptr [rax], al
    *(uint8_t*)0xeae7d925cf485c72 = t881;
    *(uint8_t*)0xeae7d925cf485c72 = t881;

    // 0xa4886b32d6c47f02: add byte ptr [rax], al
    *(uint8_t*)0xeae7d925cf485c72 = t882;
    *(uint8_t*)0xeae7d925cf485c72 = t882;

    // 0xa4886b32d6c47f04: add byte ptr [rax], al
    *(uint8_t*)0xeae7d925cf485c72 = t883;
    *(uint8_t*)0xeae7d925cf485c72 = t883;

    // 0xa4886b32d6c47f06: add byte ptr [rax], al
    *(uint8_t*)0xeae7d925cf485c72 = t884;
    *(uint8_t*)0xeae7d925cf485c72 = t884;

    // 0xa4886b32d6c47f08: add byte ptr [rax], al
    *(uint8_t*)0xeae7d925cf485c72 = t885;
    *(uint8_t*)0xeae7d925cf485c72 = t885;

    // 0xa4886b32d6c47f0a: add byte ptr [rax], al
    *(uint8_t*)0xeae7d925cf485c72 = t886;
    *(uint8_t*)0xeae7d925cf485c72 = t886;

    // 0xa4886b32d6c47f0c: add byte ptr [rax], al
    *(uint8_t*)0xeae7d925cf485c72 = t887;
    *(uint8_t*)0xeae7d925cf485c72 = t887;

    // 0xa4886b32d6c47f0e: add byte ptr [rax], al
    *(uint8_t*)0xeae7d925cf485c72 = t888;
    *(uint8_t*)0xeae7d925cf485c72 = t888;

    // 0xa4886b32d6c47f10: add byte ptr [rax], al
    *(uint8_t*)0xeae7d925cf485c72 = t889;
    *(uint8_t*)0xeae7d925cf485c72 = t889;
```
