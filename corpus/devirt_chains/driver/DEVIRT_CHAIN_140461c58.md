# Devirtualized pseudocode — chain driver_140461c58

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140461c58` |
| seed | `0x8feea803a786f376` |
| insns_emulated | `4000` |
| expected_insns | `1378` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x600000001800` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1259 |
| raw mem_writes | 6653 |
| stmts after lifting | 2872 |
| constant-only writes before fold | 1600 |
| constant-only writes after fold  | 1600 |
| byte-stores coalesced | 151 |
| stmts killed by DCE | 921 |
| CSE duplicate RHS avoided | 101 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.41 |

## Final register state (meta.final_regs)

```
   rax = 0x600000000400
   rcx = 0x1403342b8
   rdx = 0x1
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x600000001802
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v2053), 0x0)
    t2 = zext<?>(v3041)
    t3 = concat(extract<63:8>(v2053), 0x1)
    t4 = zext<?>(v3067)
    t5 = concat(extract<63:8>(v3068), 0x1)
    t6 = concat(extract<63:8>(v3042), 0x6)
    t7 = zext<?>(v3109)
    t8 = concat(extract<63:8>(v3042), 0xc)
    t9 = concat(extract<63:8>(v3042), 0x4)
   t10 = concat(extract<63:8>(v3042), 0x5)
   t11 = concat(extract<63:8>(v2053), 0xfc)
   t12 = zext<?>(v3150)
   t13 = concat(extract<63:8>(v2053), 0xe0)
   t14 = concat(extract<63:8>(v2053), 0xe6)
   t15 = concat(extract<63:8>(v3110), 0x6)
   t16 = concat(extract<63:8>(v3151), 0x4)
   t17 = concat(extract<63:8>(v3042), 0x0)
   t18 = concat(extract<63:8>(v3042), 0x1)
   t19 = concat(extract<63:8>(v3042), 0xfe)
   t20 = concat(extract<63:8>(v3042), 0xff)
   t21 = concat(extract<63:8>(v3042), 0xc0)
   t22 = concat(extract<63:8>(v2053), 0x26)
   t23 = zext<?>(v4157)
   t24 = zext<?>(v4160)
   t25 = zext<?>(v4168)
   t26 = (v4176 & v4155)
   t27 = (v4169 + (v4178 * 0x8))
   t28 = (v4189 & v4191)
   t29 = (v4187 + v4191)
   t30 = (v4200 - v4193)
   t31 = (v4223 >> 0x26)
   t32 = zext<?>(v4232)
   t33 = (v4240 >> 0x23)
   t34 = zext<?>(v4249)
   t35 = zext<?>(v4252)
   t36 = zext<?>(v4260)
   t37 = zext<?>(v4263)
   t38 = zext<?>(v4271)
   t39 = (v4202 & v4353)
   t40 = (v4362 & v4353)
   t41 = (v4191 >> 0x26)
   t42 = zext<?>(v4386)
   t43 = zext<?>(v4405)
   t44 = zext<?>(v4433)
   t45 = zext<?>(v4442)
   t46 = zext<?>(v4450)
   t47 = (v4508 << 0x26)
   t48 = (v4510 | v4364)
   t49 = (v4737 & v4733)
   t50 = (v4735 >> 0x15)
   t51 = (v4775 & v4733)
   t52 = (v5070 >> 0x2a)
   t53 = zext<?>(v5079)
   t54 = zext<?>(v5117)
   t55 = zext<?>(v5142)
   t56 = (v5618 + v5620)
   t57 = (v5622 & v5632)
   t58 = (v5634 + v5634)
   t59 = (v5649 + v5620)
   t60 = (v5651 - v5641)
   t61 = (v5695 & v5697)
   t62 = (v5630 & v5697)
   t63 = (v5659 & v5697)
   t64 = (v5620 >> 0x26)
   t65 = concat(0x0, (((~(v5736) & ~(v5740)) == 1) ? 0x1 : 0x0))
   t66 = zext<?>(v5744)
   t67 = zext<?>(v5747)
   t68 = zext<?>(v5750)
   t69 = (v5661 & v5697)
   t70 = concat(0x0, (((~(v5774) & ~(v5778)) == 1) ? 0x1 : 0x0))
   t71 = zext<?>(v5799)
   t72 = zext<?>(v5830)
   t73 = zext<?>(v5839)
   t74 = (v5758 + v5681)
   t75 = zext<?>(v5856)
   t76 = (v5857 << 0x26)
   t77 = (v5848 + v5865)
   t78 = (v5872 - v5691)
   t79 = (v5980 + 0x18)
   t80 = (v5982 & v5697)
   t81 = zext<?>(v6007)
   t82 = (v6008 << 0x26)
   t83 = (v5990 - v5972)
   t84 = (v6023 + v6016)
   t85 = (v6043 + v6074)
   t86 = (v6086 & v6078)
   t87 = (v6088 + v6088)
   t88 = (v6103 + v6076)
   t89 = (v6105 - v6095)
   t90 = (v6078 & v5697)
   t91 = (v6126 & v5697)
   t92 = (v6165 >> 0x26)
   t93 = concat(0x0, ((v6183 == 1) ? 0x1 : 0x0))
   t94 = (v6191 >> 0x25)
   t95 = zext<?>(v6200)
   t96 = zext<?>(v6203)
   t97 = zext<?>(v6206)
   t98 = zext<?>(v6215)
   t99 = zext<?>(v6231)
  t100 = (v6128 & v5697)
  t101 = zext<?>(v6255)
  t102 = zext<?>(v6264)
  t103 = (v6265 << 0x26)
  t104 = (v6315 | v6240)
  t105 = (v6738 ^ v6734)
  t106 = (v6740 * v6734)
  t107 = (v6751 >> 0x3c)
  t108 = (v6760 >> 0x20)
  t109 = (v6762 >> (zext<64>(extract<7:0>(v6753)) & 0x3f))
  t110 = (v6769 ^ v6747)
  t111 = (v6785 ^ v6783)
  t112 = (v6787 * v6783)
  t113 = (v6798 >> 0x3c)
  t114 = (v6807 >> 0x20)
  t115 = (v6809 >> (zext<64>(extract<7:0>(v6800)) & 0x3f))
  t116 = (v6776 * v6734)
  t117 = (v6816 ^ v6794)
  t118 = (v6827 * v6783)
  t119 = (v6823 ^ v6834)
  t120 = (v6847 ^ v6845)
  t121 = (v6849 * v6845)
  t122 = (v6860 >> 0x3c)
  t123 = (v6869 >> 0x20)
  t124 = (v6871 >> (zext<64>(extract<7:0>(v6862)) & 0x3f))
  t125 = (v6885 ^ v6838)
  t126 = (v6878 ^ v6856)
  t127 = (v6894 * v6845)
  t128 = (v6901 ^ v6834)
  t129 = (v6912 ^ v6905)
  t130 = (v6914 | v6887)
  t131 = concat(0x0, ((v6968 == 1) ? 0x1 : 0x0))
  t132 = (v6974 ^ v6972)
  t133 = (v6976 * v6972)
  t134 = (v6987 >> 0x3c)
  t135 = (v6996 >> 0x20)
  t136 = (v6998 >> (zext<64>(extract<7:0>(v6989)) & 0x3f))
  t137 = (v7005 ^ v6983)
  t138 = (v7012 * v6972)
  t139 = concat(0x0, (((v6968 == 1) ? 0x1 : 0x0) & 0x1))
  t140 = (v7019 ^ v6834)
  t141 = concat(0x0, ((v7052 == 1) ? 0x1 : 0x0))
  t142 = (v7058 ^ v7056)
  t143 = (v7060 * v7056)
  t144 = (v7071 >> 0x3c)
  t145 = (v7080 >> 0x20)
  t146 = (v7082 >> (zext<64>(extract<7:0>(v7073)) & 0x3f))
  t147 = (v7089 ^ v7067)
  t148 = (v7096 * v7056)
  t149 = (v7103 ^ v6834)
  t150 = (v7107 - v7114)
  t151 = (v7130 + v7122)
  t152 = zext<?>(v7141)
  t153 = zext<?>(v7144)
  t154 = (v7132 * v7145)
  t155 = (v7163 + v7114)
  t156 = -(v7288)
  t157 = (v7298 - v7167)
  t158 = (v7617 + v7607)
  t159 = (v7664 + v7656)
  t160 = (v7680 ^ v7676)
  t161 = (v7682 * v7676)
  t162 = (v7693 >> 0x3c)
  t163 = (v7702 >> 0x20)
  t164 = (v7704 >> (zext<64>(extract<7:0>(v7695)) & 0x3f))
  t165 = (v7720 ^ v7718)
  t166 = (v7724 * v7718)
  t167 = (v7735 >> 0x3c)
  t168 = (v7744 >> 0x20)
  t169 = (v7746 >> (zext<64>(extract<7:0>(v7737)) & 0x3f))
  t170 = (v7711 ^ v7689)
  t171 = (v7760 * v7676)
  t172 = (v7753 ^ v7731)
  t173 = (v7771 * v7718)
  t174 = (v7767 ^ v7778)
  t175 = concat(0x0, ((v7836 == 1) ? 0x1 : 0x0))
  t176 = (v7846 ^ v7844)
  t177 = (v7848 * v7844)
  t178 = (v7859 >> 0x3c)
  t179 = (v7868 >> 0x20)
  t180 = (v7870 >> (zext<64>(extract<7:0>(v7861)) & 0x3f))
  t181 = (v7877 ^ v7855)
  t182 = (v7884 * v7844)
  t183 = (v7891 ^ v7778)
  t184 = concat(0x0, ((v7917 == 1) ? 0x1 : 0x0))
  t185 = (v7936 ^ v7934)
  t186 = (v7938 * v7934)
  t187 = (v7949 >> 0x3c)
  t188 = (v7958 >> 0x20)
  t189 = (v7960 >> (zext<64>(extract<7:0>(v7951)) & 0x3f))
  t190 = (v7967 ^ v7945)
  t191 = (v7974 * v7934)
  t192 = concat(0x0, (((v7836 == 1) ? 0x1 : 0x0) & ((v7917 == 1) ? 0x1 : 0x0)))
  t193 = (v7981 ^ v7778)
  t194 = concat(0x0, ((v8021 == 1) ? 0x1 : 0x0))
  t195 = (v8082 ^ v8080)
  t196 = (v8086 * v8080)
  t197 = (v8097 >> 0x3c)
  t198 = (v8106 >> 0x20)
  t199 = (v8108 >> (zext<64>(extract<7:0>(v8099)) & 0x3f))
  t200 = (v8045 ^ v3402)
  t201 = -(v8122)
  t202 = (v8072 + v8141)
  t203 = (v8141 - v8157)
  t204 = (v8161 + v8169)
  t205 = (v8173 * v7145)
  t206 = (v8161 - v8175)
  t207 = (v8179 + v8084)
  t208 = (v8115 ^ v8093)
  t209 = (v8195 * v8202)
  t210 = (v8204 ^ v7778)
  t211 = (v8244 + v8208)
  t212 = (v8246 + v8236)
  t213 = (v7167 + v3263)
  t214 = (v8286 + v8278)
  t215 = (v8336 + v8157)
  t216 = (v8344 + v8175)
  t217 = (v8171 - v8175)
  t218 = (v8431 - v8424)
  t219 = (v8441 + v8433)
  t220 = (v8507 * v8443)
  t221 = (v8568 | v8473)
  t222 = (v8600 * v8582)
  t223 = (v8606 + v8602)
  t224 = (v8608 * v3361)
  t225 = (v8620 + v3374)
  t226 = (v8622 + v8634)
  t227 = (v8663 + v8680)
  t228 = (v9106 * v9116)
  t229 = (v9123 + v9098)
  t230 = (v9148 - v9146)
  t231 = (v9158 + v9146)
  t232 = (v9181 * v8582)
  t233 = (v9187 + v9183)
  t234 = (v9189 * v3415)
  t235 = concat(extract<63:8>(v9183), 0x0)
  t236 = zext<?>(v9217)
  t237 = concat(extract<63:8>(v9218), (((v8021 == 1) ? 0x1 : 0x0) & ((v7836 == 1) ? 0x1 : 0x0)))
  t238 = concat(extract<63:8>(v9218), 0x0)
  t239 = (v9331 | v9024)
  t240 = (v9352 * v9345)
  t241 = (v9345 * v9358)
  t242 = extract<127:64>((zext<?>(v9345) * 0x82b78e0ac511fb82))
  t243 = (v9361 + v9354)
  t244 = (v9360 + v9373)
  t245 = ((v9383 + v9365) + zext<?>(v9377))
  t246 = (v9468 * v4517)
  t247 = (v9474 - v9461)
  t248 = (v9476 + v9484)
  t249 = (v9494 * v9486)
  t250 = (v9461 + v9496)
  t251 = (v9470 - v9500)
  t252 = (v9508 + v9484)
  t253 = (v9486 - v9496)
  t254 = (v9552 + v9544)
  t255 = (v9693 + v8208)
  t256 = (v9815 * v9024)
  t257 = (v9805 - v9823)
  t258 = (v9835 + v9827)
  t259 = (v9857 + v9849)
  t260 = (v9879 + v9871)
  t261 = (v9901 + v9893)
  t262 = (v9923 + v9823)
  t263 = (v9971 + v9963)
  t264 = (v9973 + v8311)
  t265 = extract<63:56>(v2048)
  t266 = extract<55:48>(v2048)
  t267 = extract<47:40>(v2048)
  t268 = extract<39:32>(v2048)
  t269 = extract<31:24>(v2048)
  t270 = extract<23:16>(v2048)
  t271 = extract<15:8>(v2048)
  t272 = extract<63:56>(v2050)
  t273 = extract<55:48>(v2050)
  t274 = extract<47:40>(v2050)
  t275 = extract<39:32>(v2050)
  t276 = extract<31:24>(v2050)
  t277 = extract<23:16>(v2050)
  t278 = extract<15:8>(v2050)
  t279 = extract<63:56>(v2054)
  t280 = extract<55:48>(v2054)
  t281 = extract<47:40>(v2054)
  t282 = extract<39:32>(v2054)
  t283 = extract<31:24>(v2054)
  t284 = extract<23:16>(v2054)
  t285 = extract<15:8>(v2054)
  t286 = extract<63:56>(v2058)
  t287 = extract<55:48>(v2058)
  t288 = extract<47:40>(v2058)
  t289 = extract<39:32>(v2058)
  t290 = extract<31:24>(v2058)
  t291 = extract<23:16>(v2058)
  t292 = extract<15:8>(v2058)
  t293 = extract<63:56>(v2056)
  t294 = extract<55:48>(v2056)
  t295 = extract<47:40>(v2056)
  t296 = extract<39:32>(v2056)
  t297 = extract<31:24>(v2056)
  t298 = extract<23:16>(v2056)
  t299 = extract<15:8>(v2056)
  t300 = extract<63:56>(v2051)
  t301 = extract<55:48>(v2051)
  t302 = extract<47:40>(v2051)
  t303 = extract<39:32>(v2051)
  t304 = extract<31:24>(v2051)
  t305 = extract<23:16>(v2051)
  t306 = extract<15:8>(v2051)
  t307 = extract<63:56>(v2053)
  t308 = extract<55:48>(v2053)
  t309 = extract<47:40>(v2053)
  t310 = extract<39:32>(v2053)
  t311 = extract<31:24>(v2053)
  t312 = extract<23:16>(v2053)
  t313 = extract<15:8>(v2053)
  t314 = extract<63:56>(v2055)
  t315 = extract<55:48>(v2055)
  t316 = extract<47:40>(v2055)
  t317 = extract<39:32>(v2055)
  t318 = extract<31:24>(v2055)
  t319 = extract<23:16>(v2055)
  t320 = extract<15:8>(v2055)
  t321 = extract<63:56>(v2057)
  t322 = extract<55:48>(v2057)
  t323 = extract<47:40>(v2057)
  t324 = extract<39:32>(v2057)
  t325 = extract<31:24>(v2057)
  t326 = extract<23:16>(v2057)
  t327 = extract<15:8>(v2057)
  t328 = extract<63:56>(v2403)
  t329 = extract<55:48>(v2403)
  t330 = extract<47:40>(v2403)
  t331 = extract<39:32>(v2403)
  t332 = extract<31:24>(v2403)
  t333 = extract<23:16>(v2403)
  t334 = extract<15:8>(v2403)
  t335 = extract<63:56>(v2059)
  t336 = extract<55:48>(v2059)
  t337 = extract<47:40>(v2059)
  t338 = extract<39:32>(v2059)
  t339 = extract<31:24>(v2059)
  t340 = extract<23:16>(v2059)
  t341 = extract<15:8>(v2059)
  t342 = extract<63:56>(v2049)
  t343 = extract<55:48>(v2049)
  t344 = extract<47:40>(v2049)
  t345 = extract<39:32>(v2049)
  t346 = extract<31:24>(v2049)
  t347 = extract<23:16>(v2049)
  t348 = extract<15:8>(v2049)
  t349 = extract<31:0>(v3039)
  t350 = extract<31:0>(v3059)
  t351 = extract<31:0>(v3101)
  t352 = extract<31:0>(v3142)
  t353 = extract<63:56>(v3318)
  t354 = extract<55:48>(v3318)
  t355 = extract<47:40>(v3318)
  t356 = extract<39:32>(v3318)
  t357 = extract<31:24>(v3318)
  t358 = extract<23:16>(v3318)
  t359 = extract<15:8>(v3318)
  t360 = extract<63:56>(v3335)
  t361 = extract<55:48>(v3335)
  t362 = extract<47:40>(v3335)
  t363 = extract<39:32>(v3335)
  t364 = extract<31:24>(v3335)
  t365 = extract<23:16>(v3335)
  t366 = extract<15:8>(v3335)
  t367 = extract<63:56>(v3361)
  t368 = extract<55:48>(v3361)
  t369 = extract<47:40>(v3361)
  t370 = extract<39:32>(v3361)
  t371 = extract<31:24>(v3361)
  t372 = extract<23:16>(v3361)
  t373 = extract<15:8>(v3361)
  t374 = extract<63:56>(v3374)
  t375 = extract<55:48>(v3374)
  t376 = extract<47:40>(v3374)
  t377 = extract<39:32>(v3374)
  t378 = extract<31:24>(v3374)
  t379 = extract<23:16>(v3374)
  t380 = extract<15:8>(v3374)
  t381 = extract<63:56>(v3389)
  t382 = extract<55:48>(v3389)
  t383 = extract<47:40>(v3389)
  t384 = extract<39:32>(v3389)
  t385 = extract<31:24>(v3389)
  t386 = extract<23:16>(v3389)
  t387 = extract<15:8>(v3389)
  t388 = extract<63:56>(v3402)
  t389 = extract<55:48>(v3402)
  t390 = extract<47:40>(v3402)
  t391 = extract<39:32>(v3402)
  t392 = extract<31:24>(v3402)
  t393 = extract<23:16>(v3402)
  t394 = extract<15:8>(v3402)
  t395 = extract<63:56>(v3415)
  t396 = extract<55:48>(v3415)
  t397 = extract<47:40>(v3415)
  t398 = extract<39:32>(v3415)
  t399 = extract<31:24>(v3415)
  t400 = extract<23:16>(v3415)
  t401 = extract<15:8>(v3415)
  t402 = extract<63:56>(v3428)
  t403 = extract<55:48>(v3428)
  t404 = extract<47:40>(v3428)
  t405 = extract<39:32>(v3428)
  t406 = extract<31:24>(v3428)
  t407 = extract<23:16>(v3428)
  t408 = extract<15:8>(v3428)
  t409 = extract<63:56>(v3441)
  t410 = extract<55:48>(v3441)
  t411 = extract<47:40>(v3441)
  t412 = extract<39:32>(v3441)
  t413 = extract<31:24>(v3441)
  t414 = extract<23:16>(v3441)
  t415 = extract<15:8>(v3441)
  t416 = extract<63:56>(v3454)
  t417 = extract<55:48>(v3454)
  t418 = extract<47:40>(v3454)
  t419 = extract<39:32>(v3454)
  t420 = extract<31:24>(v3454)
  t421 = extract<23:16>(v3454)
  t422 = extract<15:8>(v3454)
  t423 = extract<63:56>(v3493)
  t424 = extract<55:48>(v3493)
  t425 = extract<47:40>(v3493)
  t426 = extract<39:32>(v3493)
  t427 = extract<31:24>(v3493)
  t428 = extract<23:16>(v3493)
  t429 = extract<15:8>(v3493)
  t430 = extract<63:56>(v3865)
  t431 = extract<55:48>(v3865)
  t432 = extract<47:40>(v3865)
  t433 = extract<39:32>(v3865)
  t434 = extract<31:24>(v3865)
  t435 = extract<23:16>(v3865)
  t436 = extract<15:8>(v3865)
  t437 = extract<63:56>(v3909)
  t438 = extract<55:48>(v3909)
  t439 = extract<47:40>(v3909)
  t440 = extract<39:32>(v3909)
  t441 = extract<31:24>(v3909)
  t442 = extract<23:16>(v3909)
  t443 = extract<15:8>(v3909)
  t444 = extract<31:0>(v4155)
  t445 = (v4157 & 0x7ffff)
  t446 = (v4160 << 0x3)
  t447 = extract<63:56>(v4204)
  t448 = extract<55:48>(v4204)
  t449 = extract<47:40>(v4204)
  t450 = extract<39:32>(v4204)
  t451 = extract<31:24>(v4204)
  t452 = extract<23:16>(v4204)
  t453 = extract<15:8>(v4204)
  t454 = (extract<31:0>(v4225) & 0x7ffff)
  t455 = extract<31:0>(v4242)
  t456 = (v4249 & 0x7)
  t457 = extract<31:0>((v4253 + (v4233 * 0x8)))
  t458 = (extract<31:0>(v4242) & 0x1fc00000)
  t459 = (v4263 | v4260)
  t460 = (v4187 - v4169)
  t461 = (v4271 + zext<?>(v4380))
  t462 = (v4355 - v4187)
  t463 = ((v4386 + extract<31:0>(v4371)) + zext<?>(v4397))
  t464 = (v4355 - v4364)
  t465 = extract<63:56>(v4364)
  t466 = extract<55:48>(v4364)
  t467 = extract<47:40>(v4364)
  t468 = extract<39:32>(v4364)
  t469 = extract<31:24>(v4364)
  t470 = extract<23:16>(v4364)
  t471 = extract<15:8>(v4364)
  t472 = (v4405 - zext<?>(v4416))
  t473 = (v4386 & extract<31:0>(v4371))
  t474 = (v4433 - v4442)
  t475 = extract<63:56>(v4451)
  t476 = extract<55:48>(v4451)
  t477 = extract<47:40>(v4451)
  t478 = extract<39:32>(v4451)
  t479 = extract<31:24>(v4450)
  t480 = extract<23:16>(v4450)
  t481 = extract<15:8>(v4450)
  t482 = extract<63:56>(v4517)
  t483 = extract<55:48>(v4517)
  t484 = extract<47:40>(v4517)
  t485 = extract<39:32>(v4517)
  t486 = extract<31:24>(v4517)
  t487 = extract<23:16>(v4517)
  t488 = extract<15:8>(v4517)
  t489 = (0x1fffff & extract<31:0>(v5072))
  t490 = extract<31:0>(v4782)
  t491 = (extract<31:0>(v5072) >> 0x15)
  t492 = (v5699 - v5706)
  t493 = extract<31:0>((v5742 + v5720))
  t494 = extract<31:0>((0x1f91a86 + (v5745 * 0x2)))
  t495 = (v5747 & 0x139a428)
  t496 = (v5758 - v5713)
  t497 = (extract<31:0>(v5780) | v5750)
  t498 = (v5713 - v5632)
  t499 = extract<63:56>(v5815)
  t500 = extract<55:48>(v5815)
  t501 = extract<47:40>(v5815)
  t502 = extract<39:32>(v5815)
  t503 = extract<31:24>(v5815)
  t504 = extract<23:16>(v5815)
  t505 = extract<15:8>(v5815)
  t506 = ((extract<31:0>(v5742) + extract<31:0>(v5720)) + zext<?>(v5809))
  t507 = (v5830 - v5799)
  t508 = (v5839 + 0x3995f57)
  t509 = (v5990 - v4364)
  t510 = (v4450 + zext<?>(v5999))
  t511 = extract<63:56>(v6076)
  t512 = extract<55:48>(v6076)
  t513 = extract<47:40>(v6076)
  t514 = extract<39:32>(v6076)
  t515 = extract<31:24>(v6076)
  t516 = extract<23:16>(v6076)
  t517 = extract<15:8>(v6076)
  t518 = (v6151 - v6074)
  t519 = extract<31:0>((v6189 + v6167))
  t520 = extract<31:0>((v6193 + (v6201 * 0x2)))
  t521 = (v6203 + 0x3a2428)
  t522 = (v6206 & 0x1dcb8a1)
  t523 = (v6158 - v6151)
  t524 = ((extract<31:0>(v6189) + extract<31:0>(v6167)) + zext<?>(v6225))
  t525 = (v6158 - v6240)
  t526 = (v6231 - (v6215 + zext<?>(v6249)))
  t527 = (v6255 + 0x10b6e64)
  t528 = extract<63:56>(v6322)
  t529 = extract<55:48>(v6322)
  t530 = extract<47:40>(v6322)
  t531 = extract<39:32>(v6322)
  t532 = extract<31:24>(v6322)
  t533 = extract<23:16>(v6322)
  t534 = extract<15:8>(v6322)
  t535 = (v7030 - v7037)
  t536 = (((v6968 == 1) ? 0x1 : 0x0) & 0x1)
  t537 = zext<?>(v7140)
  t538 = (extract<31:0>(v7054) & v7141)
  t539 = extract<63:56>(v7145)
  t540 = extract<55:48>(v7145)
  t541 = extract<47:40>(v7145)
  t542 = extract<39:32>(v7145)
  t543 = extract<31:24>(v7144)
  t544 = extract<23:16>(v7144)
  t545 = extract<15:8>(v7144)
  t546 = (v7821 - v7828)
  t547 = ((v7836 == 1) ? 0x1 : 0x0)
  t548 = (v7895 - v7902)
  t549 = (v7999 - v8006)
  t550 = extract<31:0>(v8023)
  t551 = extract<63:56>(v8208)
  t552 = extract<55:48>(v8208)
  t553 = extract<47:40>(v8208)
  t554 = extract<39:32>(v8208)
  t555 = extract<31:24>(v8208)
  t556 = extract<23:16>(v8208)
  t557 = extract<15:8>(v8208)
  t558 = extract<63:56>(v8311)
  t559 = extract<55:48>(v8311)
  t560 = extract<47:40>(v8311)
  t561 = extract<39:32>(v8311)
  t562 = extract<31:24>(v8311)
  t563 = extract<23:16>(v8311)
  t564 = extract<15:8>(v8311)
  t565 = extract<63:56>(v8482)
  t566 = extract<55:48>(v8482)
  t567 = extract<47:40>(v8482)
  t568 = extract<39:32>(v8482)
  t569 = extract<63:56>(v8810)
  t570 = extract<55:48>(v8810)
  t571 = extract<47:40>(v8810)
  t572 = extract<39:32>(v8810)
  t573 = extract<31:24>(v8810)
  t574 = extract<23:16>(v8810)
  t575 = extract<15:8>(v8810)
  t576 = extract<63:56>(v8897)
  t577 = extract<55:48>(v8897)
  t578 = extract<47:40>(v8897)
  t579 = extract<39:32>(v8897)
  t580 = extract<31:24>(v8897)
  t581 = extract<23:16>(v8897)
  t582 = extract<15:8>(v8897)
  t583 = extract<63:56>(v8412)
  t584 = extract<55:48>(v8412)
  t585 = extract<47:40>(v8412)
  t586 = extract<39:32>(v8412)
  t587 = extract<31:24>(v8412)
  t588 = extract<23:16>(v8412)
  t589 = extract<15:8>(v8412)
  t590 = extract<63:56>(v8528)
  t591 = extract<55:48>(v8528)
  t592 = extract<47:40>(v8528)
  t593 = extract<39:32>(v8528)
  t594 = extract<31:24>(v8528)
  t595 = extract<23:16>(v8528)
  t596 = extract<15:8>(v8528)
  t597 = extract<63:56>(v8616)
  t598 = extract<55:48>(v8616)
  t599 = extract<47:40>(v8616)
  t600 = extract<39:32>(v8616)
  t601 = extract<31:24>(v8616)
  t602 = extract<23:16>(v8616)
  t603 = extract<15:8>(v8616)
  t604 = extract<63:56>(v8697)
  t605 = extract<55:48>(v8697)
  t606 = extract<47:40>(v8697)
  t607 = extract<39:32>(v8697)
  t608 = extract<31:24>(v8697)
  t609 = extract<23:16>(v8697)
  t610 = extract<15:8>(v8697)
  t611 = extract<63:56>(v9127)
  t612 = extract<55:48>(v9127)
  t613 = extract<47:40>(v9127)
  t614 = extract<39:32>(v9127)
  t615 = extract<31:24>(v9127)
  t616 = extract<23:16>(v9127)
  t617 = extract<15:8>(v9127)
  t618 = extract<63:56>(v9162)
  t619 = extract<55:48>(v9162)
  t620 = extract<47:40>(v9162)
  t621 = extract<39:32>(v9162)
  t622 = extract<31:24>(v9162)
  t623 = extract<23:16>(v9162)
  t624 = extract<15:8>(v9162)
  t625 = extract<63:56>(v9197)
  t626 = extract<55:48>(v9197)
  t627 = extract<47:40>(v9197)
  t628 = extract<39:32>(v9197)
  t629 = extract<31:24>(v9197)
  t630 = extract<23:16>(v9197)
  t631 = extract<15:8>(v9197)
  t632 = extract<63:56>(v9566)
  t633 = extract<55:48>(v9566)
  t634 = extract<47:40>(v9566)
  t635 = extract<39:32>(v9566)
  t636 = extract<31:24>(v9566)
  t637 = extract<23:16>(v9566)
  t638 = extract<15:8>(v9566)
  t639 = (vip_ctx_200 + extract<7:0>(v10047))
  t640 = ((vip_ctx_200 + extract<7:0>(v10047)) + extract<7:0>(v10047))
  t641 = (((vip_ctx_200 + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047))
  t642 = ((((vip_ctx_200 + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047))
  t643 = (((((vip_ctx_200 + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047))
  t644 = ((((((vip_ctx_200 + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047))
  t645 = (((((((vip_ctx_200 + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047))
  t646 = ((((((((vip_ctx_200 + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047))
  t647 = (((((((((vip_ctx_200 + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047))
  t648 = ((((((((((vip_ctx_200 + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047))
  t649 = (((((((((((vip_ctx_200 + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047))
  t650 = ((((((((((((vip_ctx_200 + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047))
  t651 = (((((((((((((vip_ctx_200 + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047))
  t652 = ((((((((((((((vip_ctx_200 + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047))
  t653 = (((((((((((((((vip_ctx_200 + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047))
  t654 = ((((((((((((((((vip_ctx_200 + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047))
  t655 = (((((((((((((((((vip_ctx_200 + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047))
  t656 = ((((((((((((((((((vip_ctx_200 + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047))
  t657 = (((((((((((((((((((vip_ctx_200 + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047))
  t658 = ((((((((((((((((((((vip_ctx_200 + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047))
  t659 = (((((((((((((((((((((vip_ctx_200 + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047))
  t660 = ((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047))
  t661 = (((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047))
  t662 = ((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047))
  t663 = (((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047))
  t664 = ((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047))
  t665 = (((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047))
  t666 = ((((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047))
  t667 = (((((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047))
  t668 = ((((((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047))
  t669 = (((((((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047))
  t670 = ((((((((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047))
  t671 = (((((((((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047))
  t672 = ((((((((((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047))
  t673 = (((((((((((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047))
  t674 = ((((((((((((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047))
  t675 = (((((((((((((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047))
  t676 = ((((((((((((((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047))
  t677 = (((((((((((((((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047))
  t678 = ((((((((((((((((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047))
  t679 = (((((((((((((((((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047)) + extract<7:0>(v10047))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1412afec3: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1405be788: mov rbp, rsp
    rbp = v2770;

    // 0x1405be792: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2390;

    // 0x1405be79e: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x1405be7e4: mov r8, qword ptr [r12 + 0xf0]
    r8 = v2406;

    // 0x1405be7f3: mov rax, rdx
    rax = v2878;

    // 0x1405be7f6: mov r15, rdx
    r15 = v2878;

    // 0x1405be80c: imul rdx, rdi
    rdx = v2902;

    // 0x1405be868: sete r13b
    r13 = t1;

    // 0x1405be86c: lea esi, [rdi + r13]
    rsi = t2;

    // 0x1405be876: adc r13b, dil
    r13 = t3;

    // 0x1405be879: mov edi, r13d
    rdi = t4;

    // 0x1405be87c: and dil, 7
    rdi = t5;

    // 0x1405be88e: add sil, 6
    rsi = t6;

    // 0x1405be892: mov r9d, esi
    r9 = t7;

    // 0x1405be895: add sil, sil
    rsi = t8;

    // 0x1405be898: or sil, r10b
    rsi = t8;

    // 0x1405be89b: and sil, 5
    rsi = t9;

    // 0x1405be89f: add sil, r8b
    rsi = t10;

    // 0x1405be8a2: sub r13b, sil
    r13 = t11;

    // 0x1405be8a5: mov r10d, r13d
    r10 = t12;

    // 0x1405be8a8: shl r13b, 3
    r13 = t13;

    // 0x1405be8ac: or r13b, bl
    r13 = t14;

    // 0x1405be8af: and r9b, 7
    r9 = t15;

    // 0x1405be8b3: and r10b, 7
    r10 = t16;

    // 0x1405be8d2: sete sil
    rsi = t17;

    // 0x1405be8d6: and sil, r8b
    rsi = t17;

    // 0x1405be8d9: or sil, dl
    rsi = t18;

    // 0x1405be8e1: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1405be8ec: not sil
    rsi = t19;

    // 0x1405be8ef: add sil, bl
    rsi = t20;

    // 0x1405be8f2: shl sil, 6
    rsi = t21;

    // 0x1405be8f6: and r13b, 0x3f
    r13 = t22;

    // 0x1405be8fa: or r13b, sil
    r13 = t14;

    // 0x1405be904: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x1405be922: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x1405be937: mov rdx, qword ptr [r12 + 0x50]
    rdx = v2054;

    // 0x1405be943: mov rbx, qword ptr [r12 + 0x88]
    rbx = v2058;

    // 0x1405be952: mov r11, qword ptr [r12 + 0xa8]
    r11 = v2315;

    // 0x1405be95a: mov rax, qword ptr [r12 + 0xe8]
    rax = v2051;

    // 0x1405be966: mov r10, qword ptr [r12 + 0xf8]
    r10 = v2053;

    // 0x1405be975: mov rax, qword ptr [r12 + 0x100]
    rax = v2055;

    // 0x1405be984: mov rdi, qword ptr [r12 + 0x120]
    rdi = v2057;

    // 0x1405be990: mov rdi, qword ptr [r12 + 0x150]
    rdi = v2403;

    // 0x1405be99c: mov r9, qword ptr [r12 + 0x158]
    r9 = v2059;

    // 0x1405be9c6: mov rdi, qword ptr [r12 + 0x170]
    rdi = v2049;

    // 0x1405bea1e: mov rcx, r11
    rcx = v3387;

    // 0x1405beb1d: mov rax, qword ptr [rbp - 0x28]
    rax = v3428;

    // 0x1405beb46: mov rax, qword ptr [rbp - 0x10]
    rax = v3441;

    // 0x1405bebe1: mov rax, qword ptr [rbp - 0x38]
    rax = v2792;

    // 0x1405bec1e: mov rdi, qword ptr [rbp - 0x110]
    rdi = v3493;

    // 0x1405bec25: mov edx, edi
    rdx = t23;

    // 0x1405bec27: and edx, ebx
    rdx = t24;

    // 0x1405bec29: shl edx, 3
    rdx = t25;

    // 0x1405bec36: and rsi, rdi
    rsi = t26;

    // 0x1405bec39: mov r10, rdi
    r10 = v4155;

    // 0x1405bec3c: lea r11, [rdx + rsi*8]
    r11 = t27;

    // 0x1405bec40: mov r8, r11
    r8 = v4187;

    // 0x1405bec43: mov rsi, qword ptr [rbp - 0x70]
    rsi = v3389;

    // 0x1405bec47: and r8, rsi
    r8 = t28;

    // 0x1405bec4a: lea rax, [r11 + rsi]
    rax = t29;

    // 0x1405bec4e: mov rdi, rax
    rdi = v4200;

    // 0x1405bec51: sub rax, r8
    rax = t30;

    // 0x1405bec58: mov r9, r10
    r9 = v4185;

    // 0x1405bec5b: shr r9, 0x26
    r9 = t31;

    // 0x1405bec5f: and r9d, ebx
    r9 = t32;

    // 0x1405bec62: mov r8, r10
    r8 = v4185;

    // 0x1405bec65: shr r8, 0x23
    r8 = t33;

    // 0x1405bec69: mov r10d, r8d
    r10 = t34;

    // 0x1405bec6c: and r10d, 7
    r10 = t35;

    // 0x1405bec70: lea ebx, [r10 + r9*8]
    rbx = t36;

    // 0x1405bec74: and r8d, 0x1fc00000
    r8 = t37;

    // 0x1405bec7b: or r8d, ebx
    r8 = t38;

    // 0x1405bec7e: mov r10, qword ptr [rbp - 0x20]
    r10 = v3991;

    // 0x1405bec86: mov r9, qword ptr [rbp - 0x10]
    r9 = v4029;

    // 0x1405becc0: and rdi, r9
    rdi = t39;

    // 0x1405becc3: mov rcx, rax
    rcx = v4204;

    // 0x1405becc6: and rcx, r9
    rcx = t40;

    // 0x1405becc9: shr rsi, 0x26
    rsi = t41;

    // 0x1405becd0: adc r8d, 0
    r8 = t42;

    // 0x1405becd7: mov eax, r8d
    rax = t42;

    // 0x1405becda: adc eax, esi
    rax = t43;

    // 0x1405bece3: sbb eax, 0
    rax = t44;

    // 0x1405bece6: and r8d, esi
    r8 = t45;

    // 0x1405bece9: sub eax, r8d
    rax = t46;

    // 0x1405becec: mov rsi, rax
    rsi = v4451;

    // 0x1405bed1d: mov rdx, rsi
    rdx = v4459;

    // 0x1405bed20: shl rdx, 0x26
    rdx = t47;

    // 0x1405bed24: or rdx, rcx
    rdx = t48;

    // 0x1405bed2b: imul rax, qword ptr [rbp - 0x80]
    rax = v4500;

    // 0x1405bed47: mov rdi, rsi
    rdi = v4567;

    // 0x1405bed51: mov rcx, rbx
    rcx = v4287;

    // 0x1405bed80: mov rsi, qword ptr [rbp - 0x38]
    rsi = v2792;

    // 0x1405bed91: sub rsi, rdx
    rsi = v4668;

    // 0x1405beda4: add r8, rdx
    r8 = v4694;

    // 0x1405bedab: add r8, rcx
    r8 = v4702;

    // 0x1405bedb7: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v3415;

    // 0x1405bedbe: mov r11, rdi
    r11 = v4735;

    // 0x1405bedc1: and r11, rax
    r11 = t49;

    // 0x1405bedc4: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v2876;

    // 0x1405bedcb: mov r15, rcx
    r15 = v4746;

    // 0x1405bedd1: mov r9, rcx
    r9 = v4746;

    // 0x1405bedd4: mov rbx, rcx
    rbx = v4746;

    // 0x1405bedde: shr rdi, 0x15
    rdi = t50;

    // 0x1405bede2: and rdi, rax
    rdi = t51;

    // 0x1405bede5: mov rax, r11
    rax = v4739;

    // 0x1405bedf3: mov r14, r11
    r14 = v4739;

    // 0x1405bedfa: mov r13, r14
    r13 = v4808;

    // 0x1405bee01: add r13, rax
    r13 = v4791;

    // 0x1405bee04: mov r10, rdi
    r10 = v4782;

    // 0x1405bee0b: mov rax, r10
    rax = v4831;

    // 0x1405bee12: add rax, r13
    rax = v4821;

    // 0x1405bee2e: mov rdx, qword ptr [rbp - 0x30]
    rdx = v3348;

    // 0x1405bee61: mov rax, r13
    rax = v4946;

    // 0x1405bee72: mov r13, rdx
    r13 = v4881;

    // 0x1405bee99: mov rcx, rbx
    rcx = v4759;

    // 0x1405bee9c: mov r12, rbx
    r12 = v4759;

    // 0x1405beeb0: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v3415;

    // 0x1405beeb7: mov rax, rdx
    rax = v5068;

    // 0x1405beeba: shr rax, 0x2a
    rax = t52;

    // 0x1405beebe: and esi, eax
    rsi = t53;

    // 0x1405beecc: mov rsi, r8
    rsi = v4872;

    // 0x1405beed6: mov ebx, edi
    rbx = t54;

    // 0x1405beee8: shr eax, 0x15
    rax = t55;

    // 0x1405beef1: mov r12, qword ptr [rbp - 0x90]
    r12 = v4854;

    // 0x1405bef34: mov r9, qword ptr [rbp - 0x30]
    r9 = v3348;

    // 0x1405bef38: mov rax, r9
    rax = v5299;

    // 0x1405bef5a: mov r14, qword ptr [rbp - 0xa8]
    r14 = v4946;

    // 0x1405bef64: mov rax, r9
    rax = v5299;

    // 0x1405bef73: mov r11, r9
    r11 = v5381;

    // 0x1405befaf: mov rdi, qword ptr [rbp - 0x18]
    rdi = v4059;

    // 0x1405befba: mov r10, qword ptr [rbp - 0xc0]
    r10 = v4297;

    // 0x1405beffc: or rax, rdx
    rax = v5584;

    // 0x1405befff: mov r10, rax
    r10 = v5598;

    // 0x1405bf013: mov r11, qword ptr [rbp - 0x100]
    r11 = v3335;

    // 0x1405bf01a: add rcx, r11
    rcx = t56;

    // 0x1405bf01d: mov r9, rcx
    r9 = v5622;

    // 0x1405bf02a: and rcx, rdx
    rcx = t57;

    // 0x1405bf02d: add rcx, rcx
    rcx = t58;

    // 0x1405bf03a: add rax, r11
    rax = t59;

    // 0x1405bf03d: mov rdi, rax
    rdi = v5651;

    // 0x1405bf040: sub rax, rcx
    rax = t60;

    // 0x1405bf043: mov r15, qword ptr [rbp - 0xb8]
    r15 = v4912;

    // 0x1405bf05f: imul rcx, qword ptr [rbp - 0x80]
    rcx = v5689;

    // 0x1405bf064: mov r10, r11
    r10 = v5620;

    // 0x1405bf071: and r10, r14
    r10 = t61;

    // 0x1405bf074: and r9, r14
    r9 = t62;

    // 0x1405bf077: and rdi, r14
    rdi = t63;

    // 0x1405bf07a: shr r11, 0x26
    r11 = t64;

    // 0x1405bf084: seta r8b
    r8 = t65;

    // 0x1405bf088: lea r9d, [r8 + r11]
    r9 = t66;

    // 0x1405bf08c: lea ebx, [r9*2 + 0x1f91a86]
    rbx = t67;

    // 0x1405bf094: and ebx, 0x139a428
    rbx = t68;

    // 0x1405bf09a: and rax, r14
    rax = t69;

    // 0x1405bf0a3: seta r9b
    r9 = t70;

    // 0x1405bf0a7: mov r10, r12
    r10 = v5481;

    // 0x1405bf0aa: mov r12, qword ptr [rbp - 0x10]
    r12 = v4029;

    // 0x1405bf0ae: mov r13, qword ptr [rbp - 0x48]
    r13 = v4312;

    // 0x1405bf0b7: or r9d, ebx
    r9 = t71;

    // 0x1405bf0bd: mov rdx, qword ptr [rbp - 0x70]
    rdx = v4517;

    // 0x1405bf0c1: mov rdi, qword ptr [rbp - 0x50]
    rdi = v4327;

    // 0x1405bf0c9: adc r8d, r11d
    r8 = t72;

    // 0x1405bf0cc: sub r8d, r9d
    r8 = t73;

    // 0x1405bf0cf: add rax, rsi
    rax = t74;

    // 0x1405bf0d2: add r8d, 0x3995f57
    r8 = t75;

    // 0x1405bf0d9: shl r8, 0x26
    r8 = t76;

    // 0x1405bf0dd: add rax, r8
    rax = t77;

    // 0x1405bf0e0: sub rax, rcx
    rax = t78;

    // 0x1405bf0f3: mov r8, qword ptr [rbp - 0xd0]
    r8 = v3559;

    // 0x1405bf0fe: add rdx, rax
    rdx = v5898;

    // 0x1405bf10b: mov rcx, qword ptr [rbp - 0x40]
    rcx = v4714;

    // 0x1405bf11d: mov r12, qword ptr [rbp - 0x78]
    r12 = v2805;

    // 0x1405bf124: mov rdx, qword ptr [rbp - 0x28]
    rdx = v4089;

    // 0x1405bf138: mov r13, qword ptr [rbp - 0xf8]
    r13 = v4567;

    // 0x1405bf143: add rcx, r10
    rcx = v5782;

    // 0x1405bf146: mov rax, qword ptr [rbp - 0x68]
    rax = v4204;

    // 0x1405bf14a: add rax, 0x18
    rax = t79;

    // 0x1405bf14e: and rax, r14
    rax = t80;

    // 0x1405bf155: mov rdi, qword ptr [rbp - 0x20]
    rdi = v4451;

    // 0x1405bf159: adc edi, 0
    rdi = t81;

    // 0x1405bf15c: shl rdi, 0x26
    rdi = t82;

    // 0x1405bf160: sub rax, rcx
    rax = t83;

    // 0x1405bf163: add rax, rdi
    rax = t84;

    // 0x1405bf16a: mov rsi, qword ptr [rax + rcx]
    rsi = v5815;

    // 0x1405bf18b: mov r9, rcx
    r9 = v6064;

    // 0x1405bf198: mov rcx, rsi
    rcx = v6043;

    // 0x1405bf19b: add rsi, rdx
    rsi = t85;

    // 0x1405bf1a8: and rdi, rsi
    rdi = t86;

    // 0x1405bf1ab: add rdi, rdi
    rdi = t87;

    // 0x1405bf1b8: add rax, rcx
    rax = t88;

    // 0x1405bf1bb: mov r10, rcx
    r10 = v6076;

    // 0x1405bf1c2: mov rcx, rax
    rcx = v6105;

    // 0x1405bf1c5: sub rax, rdi
    rax = t89;

    // 0x1405bf1d3: and rsi, r14
    rsi = t90;

    // 0x1405bf1d6: and rcx, r14
    rcx = t91;

    // 0x1405bf1d9: mov rdi, r10
    rdi = v6113;

    // 0x1405bf1dc: shr rdi, 0x26
    rdi = t92;

    // 0x1405bf1e6: setb r9b
    r9 = t93;

    // 0x1405bf1ea: mov rdx, rsi
    rdx = v6151;

    // 0x1405bf1ed: shr rdx, 0x25
    rdx = t94;

    // 0x1405bf1f1: lea r8d, [r9 + rdi]
    r8 = t95;

    // 0x1405bf1f5: lea edx, [rdx + r8*2]
    rdx = t96;

    // 0x1405bf1f9: add edx, 0x3a2428
    rdx = t97;

    // 0x1405bf1ff: and edx, 0x1dcb8a1
    rdx = t98;

    // 0x1405bf208: adc r9d, edi
    r9 = t99;

    // 0x1405bf20b: and rax, r14
    rax = t100;

    // 0x1405bf211: sbb r9d, edx
    r9 = t101;

    // 0x1405bf214: add r9d, 0x10b6e64
    r9 = t102;

    // 0x1405bf225: mov r14, qword ptr [rbp - 0xc8]
    r14 = v2876;

    // 0x1405bf22c: mov rsi, r14
    rsi = v6275;

    // 0x1405bf22f: xor rsi, rdx
    rsi = v6273;

    // 0x1405bf236: mov rcx, rsi
    rcx = v6286;

    // 0x1405bf23d: mov rdi, rsi
    rdi = v6286;

    // 0x1405bf247: shl r9, 0x26
    r9 = t103;

    // 0x1405bf24b: or r9, rax
    r9 = t104;

    // 0x1405bf25c: mov r10, rdi
    r10 = v6347;

    // 0x1405bf269: mov rsi, r14
    rsi = v6275;

    // 0x1405bf26c: xor rsi, rax
    rsi = v6353;

    // 0x1405bf273: mov rcx, rsi
    rcx = v6364;

    // 0x1405bf27a: mov rdx, rsi
    rdx = v6364;

    // 0x1405bf28e: mov r8, r14
    r8 = v6275;

    // 0x1405bf291: xor r8, rdi
    r8 = v6393;

    // 0x1405bf298: mov rcx, r8
    rcx = v6404;

    // 0x1405bf29f: mov r9, r8
    r9 = v6404;

    // 0x1405bf2f1: mov r8, r14
    r8 = v6275;

    // 0x1405bf2f4: xor r8, rsi
    r8 = v6519;

    // 0x1405bf2fb: mov rcx, r8
    rcx = v6530;

    // 0x1405bf302: mov r9, r8
    r9 = v6530;

    // 0x1405bf340: mov r8, r14
    r8 = v6275;

    // 0x1405bf343: xor r8, rdi
    r8 = v6622;

    // 0x1405bf34a: mov rcx, r8
    rcx = v6633;

    // 0x1405bf351: mov r9, r8
    r9 = v6633;

    // 0x1405bf385: mov r10, rcx
    r10 = v6714;

    // 0x1405bf396: mov r11, qword ptr [rbp - 0x60]
    r11 = v3454;

    // 0x1405bf39a: mov rdx, r11
    rdx = v6736;

    // 0x1405bf39d: xor rdx, rdi
    rdx = t105;

    // 0x1405bf3a0: imul rdx, rdi
    rdx = t106;

    // 0x1405bf3a4: mov rcx, rdx
    rcx = v6747;

    // 0x1405bf3a7: shr rcx, 0x3c
    rcx = t107;

    // 0x1405bf3ab: mov rsi, rdx
    rsi = v6747;

    // 0x1405bf3ae: shr rsi, 0x20
    rsi = t108;

    // 0x1405bf3b2: shr rsi, cl
    rsi = t109;

    // 0x1405bf3b5: xor rsi, rdx
    rsi = t110;

    // 0x1405bf3c2: mov r9, r11
    r9 = v6736;

    // 0x1405bf3c5: xor r9, r8
    r9 = t111;

    // 0x1405bf3c8: imul r9, r8
    r9 = t112;

    // 0x1405bf3cc: mov rcx, r9
    rcx = v6794;

    // 0x1405bf3cf: shr rcx, 0x3c
    rcx = t113;

    // 0x1405bf3d3: mov rdx, r9
    rdx = v6794;

    // 0x1405bf3d6: shr rdx, 0x20
    rdx = t114;

    // 0x1405bf3da: shr rdx, cl
    rdx = t115;

    // 0x1405bf3dd: imul rsi, rdi
    rsi = t116;

    // 0x1405bf3e1: xor rdx, r9
    rdx = t117;

    // 0x1405bf3e4: imul rdx, r8
    rdx = t118;

    // 0x1405bf3e8: xor rsi, rdx
    rsi = t119;

    // 0x1405bf3f5: mov r8, r11
    r8 = v6736;

    // 0x1405bf3f8: xor r8, rdi
    r8 = t120;

    // 0x1405bf3fb: imul r8, rdi
    r8 = t121;

    // 0x1405bf3ff: mov rcx, r8
    rcx = v6856;

    // 0x1405bf402: shr rcx, 0x3c
    rcx = t122;

    // 0x1405bf406: mov r9, r8
    r9 = v6856;

    // 0x1405bf409: shr r9, 0x20
    r9 = t123;

    // 0x1405bf40d: shr r9, cl
    r9 = t124;

    // 0x1405bf41a: xor rcx, rsi
    rcx = t125;

    // 0x1405bf41d: xor r9, r8
    r9 = t126;

    // 0x1405bf420: imul r9, rdi
    r9 = t127;

    // 0x1405bf424: xor r9, rdx
    r9 = t128;

    // 0x1405bf431: xor rdi, r9
    rdi = t129;

    // 0x1405bf438: mov r10, qword ptr [rbp - 0x80]
    r10 = v2863;

    // 0x1405bf44c: sub rsi, rax
    rsi = v6936;

    // 0x1405bf457: imul rsi, r8
    rsi = v6938;

    // 0x1405bf45b: or rdi, rcx
    rdi = t130;

    // 0x1405bf45e: sete bl
    rbx = t131;

    // 0x1405bf46b: mov r8, r11
    r8 = v6736;

    // 0x1405bf46e: xor r8, rdi
    r8 = t132;

    // 0x1405bf471: imul r8, rdi
    r8 = t133;

    // 0x1405bf475: mov rcx, r8
    rcx = v6983;

    // 0x1405bf478: shr rcx, 0x3c
    rcx = t134;

    // 0x1405bf47c: mov r9, r8
    r9 = v6983;

    // 0x1405bf47f: shr r9, 0x20
    r9 = t135;

    // 0x1405bf483: shr r9, cl
    r9 = t136;

    // 0x1405bf486: xor r9, r8
    r9 = t137;

    // 0x1405bf489: imul r9, rdi
    r9 = t138;

    // 0x1405bf48d: and bl, r10b
    rbx = t139;

    // 0x1405bf490: xor r9, rdx
    r9 = t140;

    // 0x1405bf4a3: sete r10b
    r10 = t141;

    // 0x1405bf4b1: mov r9, r11
    r9 = v6736;

    // 0x1405bf4b4: xor r9, rdi
    r9 = t142;

    // 0x1405bf4b7: imul r9, rdi
    r9 = t143;

    // 0x1405bf4bb: mov rcx, r9
    rcx = v7067;

    // 0x1405bf4be: shr rcx, 0x3c
    rcx = t144;

    // 0x1405bf4c2: mov r8, r9
    r8 = v7067;

    // 0x1405bf4c5: shr r8, 0x20
    r8 = t145;

    // 0x1405bf4c9: shr r8, cl
    r8 = t146;

    // 0x1405bf4cc: xor r8, r9
    r8 = t147;

    // 0x1405bf4cf: imul r8, rdi
    r8 = t148;

    // 0x1405bf4d3: xor r8, rdx
    r8 = t149;

    // 0x1405bf4d6: add rsi, rax
    rsi = v6959;

    // 0x1405bf4d9: sub r8, rsi
    r8 = t150;

    // 0x1405bf4e6: add r15, r8
    r15 = t151;

    // 0x1405bf4e9: movzx eax, bl
    rax = t152;

    // 0x1405bf4ec: and r10d, eax
    r10 = t153;

    // 0x1405bf4f3: imul r15, r10
    r15 = t154;

    // 0x1405bf4f7: add r15, rsi
    r15 = t155;

    // 0x1405bf504: mov rsi, r14
    rsi = v6275;

    // 0x1405bf507: xor rsi, rdx
    rsi = v7175;

    // 0x1405bf50e: mov rcx, rsi
    rcx = v7186;

    // 0x1405bf515: mov rax, rsi
    rax = v7186;

    // 0x1405bf529: mov r8, r14
    r8 = v6275;

    // 0x1405bf52c: xor r8, rdi
    r8 = v7215;

    // 0x1405bf533: mov rcx, r8
    rcx = v7226;

    // 0x1405bf53a: mov r11, r8
    r11 = v7226;

    // 0x1405bf552: mov r8, r13
    r8 = v5966;

    // 0x1405bf55b: mov r10, r15
    r10 = v7167;

    // 0x1405bf55e: neg r10
    r10 = t156;

    // 0x1405bf56b: sub rdx, r15
    rdx = t157;

    // 0x1405bf579: mov r9, rdx
    r9 = v7321;

    // 0x1405bf59f: mov rsi, r14
    rsi = v6275;

    // 0x1405bf5a2: xor rsi, rdx
    rsi = v7350;

    // 0x1405bf5a9: mov rcx, rsi
    rcx = v7361;

    // 0x1405bf5b0: mov rdi, rsi
    rdi = v7361;

    // 0x1405bf5e6: mov rsi, r14
    rsi = v6275;

    // 0x1405bf5e9: mov r13, r14
    r13 = v6275;

    // 0x1405bf5ec: xor rsi, rdx
    rsi = v7424;

    // 0x1405bf5f3: mov rcx, rsi
    rcx = v7437;

    // 0x1405bf5fa: mov rdi, rsi
    rdi = v7437;

    // 0x1405bf62d: mov rsi, r13
    rsi = v7428;

    // 0x1405bf630: xor rsi, rdx
    rsi = v7500;

    // 0x1405bf637: mov rcx, rsi
    rcx = v7511;

    // 0x1405bf63e: mov rdi, rsi
    rdi = v7511;

    // 0x1405bf66b: mov rbx, r10
    rbx = v7290;

    // 0x1405bf66e: sub rbx, r9
    rbx = v7605;

    // 0x1405bf67e: add r11, rbx
    r11 = t158;

    // 0x1405bf685: add r9, r11
    r9 = v7633;

    // 0x1405bf68f: sub r10, r9
    r10 = v7290;

    // 0x1405bf69c: add rax, r10
    rax = t159;

    // 0x1405bf69f: mov r9, rax
    r9 = v7666;

    // 0x1405bf6ac: mov r8, qword ptr [rbp - 0x18]
    r8 = v6076;

    // 0x1405bf6b0: mov rsi, r8
    rsi = v7678;

    // 0x1405bf6b3: xor rsi, rdx
    rsi = t160;

    // 0x1405bf6b6: imul rsi, rdx
    rsi = t161;

    // 0x1405bf6ba: mov rcx, rsi
    rcx = v7689;

    // 0x1405bf6bd: shr rcx, 0x3c
    rcx = t162;

    // 0x1405bf6c1: mov rax, rsi
    rax = v7689;

    // 0x1405bf6c4: shr rax, 0x20
    rax = t163;

    // 0x1405bf6c8: shr rax, cl
    rax = t164;

    // 0x1405bf6d5: mov r10, r8
    r10 = v7678;

    // 0x1405bf6d8: mov r14, r8
    r14 = v7678;

    // 0x1405bf6db: xor r10, rdi
    r10 = t165;

    // 0x1405bf6de: imul r10, rdi
    r10 = t166;

    // 0x1405bf6e2: mov rcx, r10
    rcx = v7731;

    // 0x1405bf6e5: shr rcx, 0x3c
    rcx = t167;

    // 0x1405bf6e9: mov r8, r10
    r8 = v7731;

    // 0x1405bf6ec: shr r8, 0x20
    r8 = t168;

    // 0x1405bf6f0: shr r8, cl
    r8 = t169;

    // 0x1405bf6f3: xor rax, rsi
    rax = t170;

    // 0x1405bf6f6: imul rax, rdx
    rax = t171;

    // 0x1405bf6fa: xor r8, r10
    r8 = t172;

    // 0x1405bf6fd: imul r8, rdi
    r8 = t173;

    // 0x1405bf701: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v3559;

    // 0x1405bf71f: xor rax, r8
    rax = t174;

    // 0x1405bf72f: sete r13b
    r13 = t175;

    // 0x1405bf741: mov rdx, r14
    rdx = v7722;

    // 0x1405bf744: xor rdx, rax
    rdx = t176;

    // 0x1405bf747: imul rdx, rax
    rdx = t177;

    // 0x1405bf74b: mov rcx, rdx
    rcx = v7855;

    // 0x1405bf74e: shr rcx, 0x3c
    rcx = t178;

    // 0x1405bf752: mov rsi, rdx
    rsi = v7855;

    // 0x1405bf755: shr rsi, 0x20
    rsi = t179;

    // 0x1405bf759: shr rsi, cl
    rsi = t180;

    // 0x1405bf75c: xor rsi, rdx
    rsi = t181;

    // 0x1405bf75f: imul rsi, rax
    rsi = t182;

    // 0x1405bf763: xor rsi, r8
    rsi = t183;

    // 0x1405bf775: sete cl
    rcx = t184;

    // 0x1405bf778: mov r10, rcx
    r10 = v7919;

    // 0x1405bf78c: mov rdx, r14
    rdx = v7722;

    // 0x1405bf78f: xor rdx, rax
    rdx = t185;

    // 0x1405bf792: imul rdx, rax
    rdx = t186;

    // 0x1405bf796: mov rcx, rdx
    rcx = v7945;

    // 0x1405bf799: shr rcx, 0x3c
    rcx = t187;

    // 0x1405bf79d: mov rsi, rdx
    rsi = v7945;

    // 0x1405bf7a0: shr rsi, 0x20
    rsi = t188;

    // 0x1405bf7a4: shr rsi, cl
    rsi = t189;

    // 0x1405bf7a7: xor rsi, rdx
    rsi = t190;

    // 0x1405bf7aa: imul rsi, rax
    rsi = t191;

    // 0x1405bf7ae: and r13b, r10b
    r13 = t192;

    // 0x1405bf7b4: xor rsi, r8
    rsi = t193;

    // 0x1405bf7c6: sete cl
    rcx = t194;

    // 0x1405bf7d6: mov rcx, r12
    rcx = v5937;

    // 0x1405bf811: mov rdx, r14
    rdx = v7722;

    // 0x1405bf814: mov r10, r14
    r10 = v7722;

    // 0x1405bf817: xor rdx, rax
    rdx = t195;

    // 0x1405bf81a: imul rdx, rax
    rdx = t196;

    // 0x1405bf81e: mov rcx, rdx
    rcx = v8093;

    // 0x1405bf821: shr rcx, 0x3c
    rcx = t197;

    // 0x1405bf825: mov r9, rdx
    r9 = v8093;

    // 0x1405bf828: shr r9, 0x20
    r9 = t198;

    // 0x1405bf82c: shr r9, cl
    r9 = t199;

    // 0x1405bf82f: xor r12, qword ptr [rbp - 0x118]
    r12 = t200;

    // 0x1405bf836: mov rcx, qword ptr [rbp - 0x58]
    rcx = v6714;

    // 0x1405bf84c: sub rax, r12
    rax = t201;

    // 0x1405bf84f: add rsi, rax
    rsi = t202;

    // 0x1405bf852: imul rsi, qword ptr [rbp - 0x10]
    rsi = v8149;

    // 0x1405bf857: sub rax, rsi
    rax = t203;

    // 0x1405bf85a: mov rdi, qword ptr [rbp - 0x120]
    rdi = v3318;

    // 0x1405bf861: lea r14, [rax + rdi]
    r14 = t204;

    // 0x1405bf865: mov rdi, r14
    rdi = v8171;

    // 0x1405bf868: imul rdi, qword ptr [rbp - 0x30]
    rdi = t205;

    // 0x1405bf86d: sub rax, rdi
    rax = t206;

    // 0x1405bf870: add rax, r10
    rax = t207;

    // 0x1405bf873: xor r9, rdx
    r9 = t208;

    // 0x1405bf880: imul r9, rdx
    r9 = t209;

    // 0x1405bf884: xor r9, r8
    r9 = t210;

    // 0x1405bf88e: sub rbx, r11
    rbx = v7607;

    // 0x1405bf891: mov r8, qword ptr [rbp - 0x148]
    r8 = v7806;

    // 0x1405bf898: sub rbx, r8
    rbx = v8226;

    // 0x1405bf8a5: add rdx, r9
    rdx = t211;

    // 0x1405bf8a8: add rdx, rbx
    rdx = t212;

    // 0x1405bf8ab: add r15, qword ptr [rbp - 0x128]
    r15 = t213;

    // 0x1405bf8b2: add r15, qword ptr [rbp - 0x88]
    r15 = v8262;

    // 0x1405bf8b9: add r15, r8
    r15 = v8270;

    // 0x1405bf8c6: add r8, r15
    r8 = t214;

    // 0x1405bf8d5: mov r10, r9
    r10 = v8298;

    // 0x1405bf8d8: add r8, rdx
    r8 = v8288;

    // 0x1405bf8ed: add rdx, r12
    rdx = v8122;

    // 0x1405bf8f0: add rdx, rsi
    rdx = t215;

    // 0x1405bf8f3: add rdx, rdi
    rdx = t216;

    // 0x1405bf8f6: sub r14, rdi
    r14 = t217;

    // 0x1405bf8f9: mov rcx, qword ptr [rbp - 0x50]
    rcx = v7587;

    // 0x1405bf8fd: or rcx, qword ptr [rbp - 0x60]
    rcx = v7308;

    // 0x1405bf905: add rdx, rax
    rdx = v8352;

    // 0x1405bf908: sub r14, rax
    r14 = v8360;

    // 0x1405bf90b: mov rax, r9
    rax = v8298;

    // 0x1405bf90e: mov r9, qword ptr [rbp - 0x40]
    r9 = v7793;

    // 0x1405bf912: or rax, r9
    rax = v8399;

    // 0x1405bf919: add r14, rdx
    r14 = v8381;

    // 0x1405bf926: mov rsi, qword ptr [rbp - 0x78]
    rsi = v2805;

    // 0x1405bf92d: mov rdi, qword ptr [rbp - 0x100]
    rdi = v3335;

    // 0x1405bf934: sub rdi, rax
    rdi = t218;

    // 0x1405bf941: add rdx, rdi
    rdx = t219;

    // 0x1405bf950: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v2833;

    // 0x1405bf957: or rsi, r12
    rsi = v8457;

    // 0x1405bf95a: mov r8, qword ptr [rbp - 0x30]
    r8 = v7145;

    // 0x1405bf95e: or rsi, r8
    rsi = v8473;

    // 0x1405bf961: or rsi, rcx
    rsi = v8475;

    // 0x1405bf96b: or rsi, r9
    rsi = v8482;

    // 0x1405bf96e: or rsi, r10
    rsi = v8500;

    // 0x1405bf971: imul rsi, rdx
    rsi = t220;

    // 0x1405bf982: add rdi, rsi
    rdi = v8514;

    // 0x1405bf985: mov rax, qword ptr [rbp - 0x68]
    rax = v6593;

    // 0x1405bf98d: mov rdx, qword ptr [rbp - 0x28]
    rdx = v6506;

    // 0x1405bf994: or rdx, r9
    rdx = v8547;

    // 0x1405bf99b: or rdx, rcx
    rdx = v8561;

    // 0x1405bf99e: or rdx, r8
    rdx = t221;

    // 0x1405bf9a1: or rdx, r10
    rdx = v8575;

    // 0x1405bf9b5: imul rax, rdx
    rax = t222;

    // 0x1405bf9c3: add r9, rax
    r9 = t223;

    // 0x1405bf9c6: imul r9, qword ptr [rbp - 0x170]
    r9 = t224;

    // 0x1405bf9d8: add rax, qword ptr [rbp - 0x168]
    rax = t225;

    // 0x1405bf9e9: mov r8, qword ptr [rbp - 0x108]
    r8 = v3387;

    // 0x1405bf9f4: add rax, rsi
    rax = t226;

    // 0x1405bf9f7: mov r11, qword ptr [rbp - 0xe0]
    r11 = v3529;

    // 0x1405bf9fe: or r11, r12
    r11 = v8646;

    // 0x1405bfa1c: mov rsi, r11
    rsi = v8648;

    // 0x1405bfa1f: or rsi, r10
    rsi = v8671;

    // 0x1405bfa22: imul rax, rsi
    rax = v8638;

    // 0x1405bfa26: mov r10, rsi
    r10 = v8673;

    // 0x1405bfa30: add r12, rax
    r12 = t227;

    // 0x1405bfa69: imul r8, r10
    r8 = v8719;

    // 0x1405bfaa2: mov r13, qword ptr [rbp - 0xb0]
    r13 = v6136;

    // 0x1405bfaa9: mov r10, qword ptr [rbp - 0xa8]
    r10 = v6322;

    // 0x1405bfad9: mov rsi, qword ptr [rbp - 0x160]
    rsi = v2673;

    // 0x1405bfae0: mov r8, qword ptr [rbp - 0x18]
    r8 = v8311;

    // 0x1405bfb05: mov r12, rsi
    r12 = v8895;

    // 0x1405bfb1e: or rax, rbx
    rax = v9011;

    // 0x1405bfb21: mov r9, qword ptr [rbp - 0x40]
    r9 = v7793;

    // 0x1405bfb25: mov rsi, r9
    rsi = v9020;

    // 0x1405bfb28: mov r14, qword ptr [rbp - 0x30]
    r14 = v7145;

    // 0x1405bfb2c: or rsi, r14
    rsi = v9024;

    // 0x1405bfb2f: or rsi, rcx
    rsi = v9026;

    // 0x1405bfb32: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v2876;

    // 0x1405bfb3c: mov rcx, rdi
    rcx = v9042;

    // 0x1405bfb3f: mov r11, qword ptr [rbp - 0x58]
    r11 = v6714;

    // 0x1405bfb47: mov r8, qword ptr [rbp - 0xc0]
    r8 = v5598;

    // 0x1405bfb51: add rax, rcx
    rax = v9013;

    // 0x1405bfb54: sub r8, rcx
    r8 = v9060;

    // 0x1405bfb57: sub rdi, rcx
    rdi = v9042;

    // 0x1405bfb5a: mov r15, qword ptr [rbp - 0x10]
    r15 = v6946;

    // 0x1405bfb5e: imul r8, r15
    r8 = v9076;

    // 0x1405bfb68: mov r13, qword ptr [rbp - 0x88]
    r13 = v8309;

    // 0x1405bfb6f: or rsi, r13
    rsi = v9033;

    // 0x1405bfb72: imul rdi, rsi
    rdi = t228;

    // 0x1405bfb76: add rdi, rax
    rdi = t229;

    // 0x1405bfb81: mov rax, qword ptr [rbp - 0x120]
    rax = v3318;

    // 0x1405bfb88: mov rcx, qword ptr [rbp - 0x118]
    rcx = v3402;

    // 0x1405bfb8f: sub rcx, rax
    rcx = t230;

    // 0x1405bfb92: imul rcx, qword ptr [rbp - 0xe0]
    rcx = v9150;

    // 0x1405bfb9a: add rcx, rax
    rcx = t231;

    // 0x1405bfbaf: imul rax, rdx
    rax = t232;

    // 0x1405bfbbd: add rcx, rax
    rcx = t233;

    // 0x1405bfbc0: imul rcx, qword ptr [rbp - 0xd8]
    rcx = t234;

    // 0x1405bfbc8: mov al, byte ptr [rbp - 0x90]
    rax = t235;

    // 0x1405bfbce: and al, byte ptr [rbp - 2]
    rax = t235;

    // 0x1405bfbd1: and al, byte ptr [rbp - 0x98]
    rax = t235;

    // 0x1405bfbd7: mov ebx, dword ptr [rbp - 0x48]
    rbx = t236;

    // 0x1405bfbda: and bl, byte ptr [rbp - 1]
    rbx = t237;

    // 0x1405bfbdd: mov r10, qword ptr [rbp - 0x78]
    r10 = v2805;

    // 0x1405bfbea: mov rax, qword ptr [rbp - 0xf8]
    rax = v4567;

    // 0x1405bfbf5: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v3559;

    // 0x1405bfbfc: and bl, dil
    rbx = t238;

    // 0x1405bfc01: or rdi, rax
    rdi = v9249;

    // 0x1405bfc07: or rdx, rdi
    rdx = v9279;

    // 0x1405bfc0d: mov r8, qword ptr [rbp - 0x150]
    r8 = v7919;

    // 0x1405bfc17: mov rax, qword ptr [rbp - 0x28]
    rax = v6506;

    // 0x1405bfc1e: mov rdi, qword ptr [rbp - 0x68]
    rdi = v6593;

    // 0x1405bfc2c: or rax, rsi
    rax = v9324;

    // 0x1405bfc2f: or rax, r14
    rax = t239;

    // 0x1405bfc32: or rax, r8
    rax = v9338;

    // 0x1405bfc3f: imul rsi, rax
    rsi = t240;

    // 0x1405bfc4d: mul rdx
    rax = t241;
    rdx = t242;

    // 0x1405bfc50: add rdx, rsi
    rdx = t243;

    // 0x1405bfc5d: add rax, rsi
    rax = t244;

    // 0x1405bfc6a: adc rsi, rdx
    rsi = t245;

    // 0x1405bfc75: mov rdx, qword ptr [rbp - 0x180]
    rdx = v3480;

    // 0x1405bfc80: mov rcx, qword ptr [rbp - 0x188]
    rcx = v3467;

    // 0x1405bfc8e: add rdx, rcx
    rdx = v9412;

    // 0x1405bfc91: add rdx, rsi
    rdx = v9406;

    // 0x1405bfcbb: imul rcx, qword ptr [rbp - 0x70]
    rcx = t246;

    // 0x1405bfcc0: mov rsi, qword ptr [rbp - 0x110]
    rsi = v3493;

    // 0x1405bfcc7: sub rsi, rax
    rsi = t247;

    // 0x1405bfcd4: add rsi, rdx
    rsi = t248;

    // 0x1405bfcd7: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v8482;

    // 0x1405bfcde: imul rdi, rsi
    rdi = t249;

    // 0x1405bfce2: add rax, rdi
    rax = t250;

    // 0x1405bfce5: sub rcx, rax
    rcx = t251;

    // 0x1405bfce8: add rcx, rdx
    rcx = t252;

    // 0x1405bfceb: sub rsi, rdi
    rsi = t253;

    // 0x1405bfcf2: sub rsi, rcx
    rsi = v9524;

    // 0x1405bfcf5: add rcx, rax
    rcx = v9500;

    // 0x1405bfd02: add rax, rcx
    rax = t254;

    // 0x1405bfd09: add rax, rsi
    rax = v9554;

    // 0x1405bfd1e: mov rax, qword ptr [rbp - 0xb8]
    rax = v6455;

    // 0x1405bfd28: mov r8, qword ptr [rbp - 0x60]
    r8 = v7308;

    // 0x1405bfd30: add rcx, rax
    rcx = v9587;

    // 0x1405bfd33: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v7551;

    // 0x1405bfd4a: mov r10, qword ptr [rbp - 0x50]
    r10 = v7587;

    // 0x1405bfd52: add rax, rcx
    rax = v9603;

    // 0x1405bfd55: mov rcx, rax
    rcx = v9637;

    // 0x1405bfd5b: mov rdx, rcx
    rdx = v9647;

    // 0x1405bfd5e: mov rdi, qword ptr [rbp - 0x128]
    rdi = v3263;

    // 0x1405bfd79: mov rbx, r9
    rbx = v9020;

    // 0x1405bfd7c: sub rcx, rsi
    rcx = v9647;

    // 0x1405bfd8c: add rdx, qword ptr [rbp - 0x158]
    rdx = t255;

    // 0x1405bfd96: add rax, rsi
    rax = v9709;

    // 0x1405bfdaa: add rcx, rdx
    rcx = v9727;

    // 0x1405bfdf0: add rcx, rdx
    rcx = v9791;

    // 0x1405bfdf3: imul rcx, r15
    rcx = v9793;

    // 0x1405bfe07: imul rdi, r14
    rdi = t256;

    // 0x1405bfe0b: sub rdx, rdi
    rdx = t257;

    // 0x1405bfe18: add rsi, rdx
    rsi = t258;

    // 0x1405bfe1f: sub rdx, rsi
    rdx = v9827;

    // 0x1405bfe2c: add r8, rdx
    r8 = t259;

    // 0x1405bfe33: sub rdx, r8
    rdx = v9849;

    // 0x1405bfe40: add r9, rdx
    r9 = t260;

    // 0x1405bfe47: sub rdx, r9
    rdx = v9871;

    // 0x1405bfe54: add r11, rdx
    r11 = t261;

    // 0x1405bfe5b: add rax, qword ptr [rbp - 0x38]
    rax = v2792;

    // 0x1405bfe62: add rax, rdi
    rax = t262;

    // 0x1405bfe65: add rax, rsi
    rax = v9931;

    // 0x1405bfe68: add rax, r8
    rax = v9939;

    // 0x1405bfe6b: add rax, r9
    rax = v9947;

    // 0x1405bfe6e: add rax, r11
    rax = v9955;

    // 0x1405bfe7b: add rcx, rax
    rcx = t263;

    // 0x1405bfe7e: add rcx, qword ptr [rbp - 0x18]
    rcx = t264;

    // 0x1405bfe89: pop rbp
    rbp = v2057;

    // 0x14043cecd: mov rsp, r12
    rsp = v8973;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8412;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8528;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v8616;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v8697;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v2051;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v9127;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v9162;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v9197;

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
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v9566;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14043cedd: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t265;
    *(uint8_t*)0x7fff001fee4e = t266;
    *(uint8_t*)0x7fff001fee4d = t267;
    *(uint8_t*)0x7fff001fee4c = t268;
    *(uint8_t*)0x7fff001fee4b = t269;
    *(uint8_t*)0x7fff001fee4a = t270;
    *(uint8_t*)0x7fff001fee49 = t271;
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
    *(uint8_t*)0x7fff001fee77 = t272;
    *(uint8_t*)0x7fff001fee76 = t273;
    *(uint8_t*)0x7fff001fee75 = t274;
    *(uint8_t*)0x7fff001fee74 = t275;
    *(uint8_t*)0x7fff001fee73 = t276;
    *(uint8_t*)0x7fff001fee72 = t277;
    *(uint8_t*)0x7fff001fee71 = t278;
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
    *(uint8_t*)0x7fff001fee97 = t279;
    *(uint8_t*)0x7fff001fee96 = t280;
    *(uint8_t*)0x7fff001fee95 = t281;
    *(uint8_t*)0x7fff001fee94 = t282;
    *(uint8_t*)0x7fff001fee93 = t283;
    *(uint8_t*)0x7fff001fee92 = t284;
    *(uint8_t*)0x7fff001fee91 = t285;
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
    *(uint8_t*)0x7fff001feecf = t286;
    *(uint8_t*)0x7fff001feece = t287;
    *(uint8_t*)0x7fff001feecd = t288;
    *(uint8_t*)0x7fff001feecc = t289;
    *(uint8_t*)0x7fff001feecb = t290;
    *(uint8_t*)0x7fff001feeca = t291;
    *(uint8_t*)0x7fff001feec9 = t292;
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
    *(uint8_t*)0x7fff001fee27 = t293;
    *(uint8_t*)0x7fff001fee26 = t294;
    *(uint8_t*)0x7fff001fee25 = t295;
    *(uint8_t*)0x7fff001fee24 = t296;
    *(uint8_t*)0x7fff001fee23 = t297;
    *(uint8_t*)0x7fff001fee22 = t298;
    *(uint8_t*)0x7fff001fee21 = t299;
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
    *(uint8_t*)0x7fff001fef2f = t300;
    *(uint8_t*)0x7fff001fef2e = t301;
    *(uint8_t*)0x7fff001fef2d = t302;
    *(uint8_t*)0x7fff001fef2c = t303;
    *(uint8_t*)0x7fff001fef2b = t304;
    *(uint8_t*)0x7fff001fef2a = t305;
    *(uint8_t*)0x7fff001fef29 = t306;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t307;
    *(uint8_t*)0x7fff001fef3e = t308;
    *(uint8_t*)0x7fff001fef3d = t309;
    *(uint8_t*)0x7fff001fef3c = t310;
    *(uint8_t*)0x7fff001fef3b = t311;
    *(uint8_t*)0x7fff001fef3a = t312;
    *(uint8_t*)0x7fff001fef39 = t313;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t314;
    *(uint8_t*)0x7fff001fef46 = t315;
    *(uint8_t*)0x7fff001fef45 = t316;
    *(uint8_t*)0x7fff001fef44 = t317;
    *(uint8_t*)0x7fff001fef43 = t318;
    *(uint8_t*)0x7fff001fef42 = t319;
    *(uint8_t*)0x7fff001fef41 = t320;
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
    *(uint8_t*)0x7fff001fef67 = t321;
    *(uint8_t*)0x7fff001fef66 = t322;
    *(uint8_t*)0x7fff001fef65 = t323;
    *(uint8_t*)0x7fff001fef64 = t324;
    *(uint8_t*)0x7fff001fef63 = t325;
    *(uint8_t*)0x7fff001fef62 = t326;
    *(uint8_t*)0x7fff001fef61 = t327;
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
    *(uint8_t*)0x7fff001fef97 = t328;
    *(uint8_t*)0x7fff001fef96 = t329;
    *(uint8_t*)0x7fff001fef95 = t330;
    *(uint8_t*)0x7fff001fef94 = t331;
    *(uint8_t*)0x7fff001fef93 = t332;
    *(uint8_t*)0x7fff001fef92 = t333;
    *(uint8_t*)0x7fff001fef91 = t334;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t335;
    *(uint8_t*)0x7fff001fef9e = t336;
    *(uint8_t*)0x7fff001fef9d = t337;
    *(uint8_t*)0x7fff001fef9c = t338;
    *(uint8_t*)0x7fff001fef9b = t339;
    *(uint8_t*)0x7fff001fef9a = t340;
    *(uint8_t*)0x7fff001fef99 = t341;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t342;
    *(uint8_t*)0x7fff001fefb6 = t343;
    *(uint8_t*)0x7fff001fefb5 = t344;
    *(uint8_t*)0x7fff001fefb4 = t345;
    *(uint8_t*)0x7fff001fefb3 = t346;
    *(uint8_t*)0x7fff001fefb2 = t347;
    *(uint8_t*)0x7fff001fefb1 = t348;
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

    // 0x140461c6f: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1412afed4: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1412afee5: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1405be787: push rbp
    *(uint8_t*)0x7fff001fee37 = t321;
    *(uint8_t*)0x7fff001fee36 = t322;
    *(uint8_t*)0x7fff001fee35 = t323;
    *(uint8_t*)0x7fff001fee34 = t324;
    *(uint8_t*)0x7fff001fee33 = t325;
    *(uint8_t*)0x7fff001fee32 = t326;
    *(uint8_t*)0x7fff001fee31 = t327;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1405be79a: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x1;
    *(uint8_t*)0x7fff001fedfb = 0x40;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x3d;
    *(uint64_t*)0x7fff001fedf8 = v2792;

    // 0x1405be7bf: cmp r14, rax
    *(bytes<0>*)<sym> = 0x18c809ddee7797a3;

    // 0x1405be7c6: mov qword ptr [rbp - 0xe8], rdi
    *(uint64_t*)0x7fff001fed48 = v2833;

    // 0x1405be7d9: cmp r14, rax
    *(bytes<0>*)<sym> = 0x18c809ddee7797a4;

    // 0x1405be7e0: mov qword ptr [rbp - 0x80], rdi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v2863;

    // 0x1405be816: mov qword ptr [rbp - 0xc8], r8
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v2876;

    // 0x1405be833: mov dword ptr [rbp - 0xf0], edx
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint8_t*)0x7fff001fed40 = 0x0;
    *(uint32_t*)0x7fff001fed40 = 0x0;

    // 0x1405be84c: mov dword ptr [rbp - 0xec], esi
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint32_t*)0x7fff001fed44 = 0x0;

    // 0x1405be865: test r10b, r10b
    *(bytes<0>*)<sym> = 0x1;

    // 0x1405be86c: lea esi, [rdi + r13]
    *(bytes<0>*)<sym> = t349;

    // 0x1405be873: cmp r8b, r10b
    *(bytes<0>*)<sym> = 0xff;

    // 0x1405be879: mov edi, r13d
    *(bytes<0>*)<sym> = t350;

    // 0x1405be883: cmp bl, r8b
    *(bytes<0>*)<sym> = 0x6;

    // 0x1405be892: mov r9d, esi
    *(bytes<0>*)<sym> = t351;

    // 0x1405be8a5: mov r10d, r13d
    *(bytes<0>*)<sym> = t352;

    // 0x1405be8ba: test dl, 7
    *(bytes<0>*)<sym> = 0x1;

    // 0x1405be8c0: cmp r9b, 6
    *(bytes<0>*)<sym> = 0x0;

    // 0x1405be8c9: cmp r10b, dil
    *(bytes<0>*)<sym> = 0x3;

    // 0x1405be8cf: test sil, sil
    *(bytes<0>*)<sym> = 0x5;

    // 0x1405be8dc: cmp dil, r9b
    *(bytes<0>*)<sym> = 0xfb;

    // 0x1405be8e5: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = 0xa0;
    *(uint8_t*)0x7fff001fed0e = 0x8a;
    *(uint8_t*)0x7fff001fed0d = 0x19;
    *(uint8_t*)0x7fff001fed0c = 0x58;
    *(uint8_t*)0x7fff001fed0b = 0x34;
    *(uint8_t*)0x7fff001fed0a = 0x56;
    *(uint8_t*)0x7fff001fed09 = 0x6c;
    *(uint64_t*)0x7fff001fed08 = v3263;

    // 0x1405be8fd: mov qword ptr [rbp - 0x178], r13
    *(uint8_t*)0x7fff001fecbf = t307;
    *(uint8_t*)0x7fff001fecbe = t308;
    *(uint8_t*)0x7fff001fecbd = t309;
    *(uint8_t*)0x7fff001fecbc = t310;
    *(uint8_t*)0x7fff001fecbb = t311;
    *(uint8_t*)0x7fff001fecba = t312;
    *(uint8_t*)0x7fff001fecb9 = t313;
    *(uint64_t*)0x7fff001fecb8 = v3300;

    // 0x1405be909: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = t353;
    *(uint8_t*)0x7fff001fed16 = t354;
    *(uint8_t*)0x7fff001fed15 = t355;
    *(uint8_t*)0x7fff001fed14 = t356;
    *(uint8_t*)0x7fff001fed13 = t357;
    *(uint8_t*)0x7fff001fed12 = t358;
    *(uint8_t*)0x7fff001fed11 = t359;
    *(uint64_t*)0x7fff001fed10 = v3318;

    // 0x1405be927: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t360;
    *(uint8_t*)0x7fff001fed36 = t361;
    *(uint8_t*)0x7fff001fed35 = t362;
    *(uint8_t*)0x7fff001fed34 = t363;
    *(uint8_t*)0x7fff001fed33 = t364;
    *(uint8_t*)0x7fff001fed32 = t365;
    *(uint8_t*)0x7fff001fed31 = t366;
    *(uint64_t*)0x7fff001fed30 = v3335;

    // 0x1405be933: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v3348;

    // 0x1405be93c: mov qword ptr [rbp - 0x170], rdx
    *(uint8_t*)0x7fff001fecc7 = t367;
    *(uint8_t*)0x7fff001fecc6 = t368;
    *(uint8_t*)0x7fff001fecc5 = t369;
    *(uint8_t*)0x7fff001fecc4 = t370;
    *(uint8_t*)0x7fff001fecc3 = t371;
    *(uint8_t*)0x7fff001fecc2 = t372;
    *(uint8_t*)0x7fff001fecc1 = t373;
    *(uint64_t*)0x7fff001fecc0 = v3361;

    // 0x1405be94b: mov qword ptr [rbp - 0x168], rbx
    *(uint8_t*)0x7fff001feccf = t374;
    *(uint8_t*)0x7fff001fecce = t375;
    *(uint8_t*)0x7fff001feccd = t376;
    *(uint8_t*)0x7fff001feccc = t377;
    *(uint8_t*)0x7fff001feccb = t378;
    *(uint8_t*)0x7fff001fecca = t379;
    *(uint8_t*)0x7fff001fecc9 = t380;
    *(uint64_t*)0x7fff001fecc8 = v3374;

    // 0x1405be962: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t381;
    *(uint8_t*)0x7fff001fedc6 = t382;
    *(uint8_t*)0x7fff001fedc5 = t383;
    *(uint8_t*)0x7fff001fedc4 = t384;
    *(uint8_t*)0x7fff001fedc3 = t385;
    *(uint8_t*)0x7fff001fedc2 = t386;
    *(uint8_t*)0x7fff001fedc1 = t387;
    *(uint64_t*)0x7fff001fedc0 = v3389;

    // 0x1405be96e: mov qword ptr [rbp - 0x118], r10
    *(uint8_t*)0x7fff001fed1f = t388;
    *(uint8_t*)0x7fff001fed1e = t389;
    *(uint8_t*)0x7fff001fed1d = t390;
    *(uint8_t*)0x7fff001fed1c = t391;
    *(uint8_t*)0x7fff001fed1b = t392;
    *(uint8_t*)0x7fff001fed1a = t393;
    *(uint8_t*)0x7fff001fed19 = t394;
    *(uint64_t*)0x7fff001fed18 = v3402;

    // 0x1405be97d: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t395;
    *(uint8_t*)0x7fff001fed5e = t396;
    *(uint8_t*)0x7fff001fed5d = t397;
    *(uint8_t*)0x7fff001fed5c = t398;
    *(uint8_t*)0x7fff001fed5b = t399;
    *(uint8_t*)0x7fff001fed5a = t400;
    *(uint8_t*)0x7fff001fed59 = t401;
    *(uint64_t*)0x7fff001fed58 = v3415;

    // 0x1405be98c: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = t402;
    *(uint8_t*)0x7fff001fee0e = t403;
    *(uint8_t*)0x7fff001fee0d = t404;
    *(uint8_t*)0x7fff001fee0c = t405;
    *(uint8_t*)0x7fff001fee0b = t406;
    *(uint8_t*)0x7fff001fee0a = t407;
    *(uint8_t*)0x7fff001fee09 = t408;
    *(uint64_t*)0x7fff001fee08 = v3428;

    // 0x1405be998: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = t409;
    *(uint8_t*)0x7fff001fee26 = t410;
    *(uint8_t*)0x7fff001fee25 = t411;
    *(uint8_t*)0x7fff001fee24 = t412;
    *(uint8_t*)0x7fff001fee23 = t413;
    *(uint8_t*)0x7fff001fee22 = t414;
    *(uint8_t*)0x7fff001fee21 = t415;
    *(uint64_t*)0x7fff001fee20 = v3441;

    // 0x1405be9a4: mov qword ptr [rbp - 0x60], r9
    *(uint8_t*)0x7fff001fedd7 = t416;
    *(uint8_t*)0x7fff001fedd6 = t417;
    *(uint8_t*)0x7fff001fedd5 = t418;
    *(uint8_t*)0x7fff001fedd4 = t419;
    *(uint8_t*)0x7fff001fedd3 = t420;
    *(uint8_t*)0x7fff001fedd2 = t421;
    *(uint8_t*)0x7fff001fedd1 = t422;
    *(uint64_t*)0x7fff001fedd0 = v3454;

    // 0x1405be9b0: mov qword ptr [rbp - 0x188], rdi
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v3467;

    // 0x1405be9bf: mov qword ptr [rbp - 0x180], rdi
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v3480;

    // 0x1405be9ce: mov qword ptr [rbp - 0x110], rdi
    *(uint8_t*)0x7fff001fed27 = t423;
    *(uint8_t*)0x7fff001fed26 = t424;
    *(uint8_t*)0x7fff001fed25 = t425;
    *(uint8_t*)0x7fff001fed24 = t426;
    *(uint8_t*)0x7fff001fed23 = t427;
    *(uint8_t*)0x7fff001fed22 = t428;
    *(uint8_t*)0x7fff001fed21 = t429;
    *(uint64_t*)0x7fff001fed20 = v3493;

    // 0x1405be9ef: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x87a9f42068217529;

    // 0x1405be9f6: mov qword ptr [rbp - 0xe0], rdi
    *(uint64_t*)0x7fff001fed50 = v3529;

    // 0x1405bea0a: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x87a9f4206821752a;

    // 0x1405bea21: mov qword ptr [rbp - 0x108], r11
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x7f;
    *(uint8_t*)0x7fff001fed2c = 0xff;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x1f;
    *(uint8_t*)0x7fff001fed29 = 0xf0;
    *(uint64_t*)0x7fff001fed28 = v3387;

    // 0x1405bea3f: mov qword ptr [r8 + r15], rax
    *(uint8_t*)0x7fff001fecf7 = t395;
    *(uint8_t*)0x7fff001fecf6 = t396;
    *(uint8_t*)0x7fff001fecf5 = t397;
    *(uint8_t*)0x7fff001fecf4 = t398;
    *(uint8_t*)0x7fff001fecf3 = t399;
    *(uint8_t*)0x7fff001fecf2 = t400;
    *(uint8_t*)0x7fff001fecf1 = t401;
    *(uint64_t*)0x7fff001fecf0 = v3415;

    // 0x1405bea64: mov qword ptr [r8 + r15], rdx
    *(uint8_t*)0x7fff001fecf7 = t367;
    *(uint8_t*)0x7fff001fecf6 = t368;
    *(uint8_t*)0x7fff001fecf5 = t369;
    *(uint8_t*)0x7fff001fecf4 = t370;
    *(uint8_t*)0x7fff001fecf3 = t371;
    *(uint8_t*)0x7fff001fecf2 = t372;
    *(uint8_t*)0x7fff001fecf1 = t373;
    *(uint64_t*)0x7fff001fecf0 = v3361;

    // 0x1405bea89: mov qword ptr [r8 + r15], r10
    *(uint8_t*)0x7fff001fecf7 = t388;
    *(uint8_t*)0x7fff001fecf6 = t389;
    *(uint8_t*)0x7fff001fecf5 = t390;
    *(uint8_t*)0x7fff001fecf4 = t391;
    *(uint8_t*)0x7fff001fecf3 = t392;
    *(uint8_t*)0x7fff001fecf2 = t393;
    *(uint8_t*)0x7fff001fecf1 = t394;
    *(uint64_t*)0x7fff001fecf0 = v3402;

    // 0x1405beaae: mov qword ptr [r8 + r15], rsi
    *(uint64_t*)0x7fff001fecf0 = v3348;

    // 0x1405bead3: mov qword ptr [r8 + r15], rbx
    *(uint8_t*)0x7fff001fecf7 = t374;
    *(uint8_t*)0x7fff001fecf6 = t375;
    *(uint8_t*)0x7fff001fecf5 = t376;
    *(uint8_t*)0x7fff001fecf4 = t377;
    *(uint8_t*)0x7fff001fecf3 = t378;
    *(uint8_t*)0x7fff001fecf2 = t379;
    *(uint8_t*)0x7fff001fecf1 = t380;
    *(uint64_t*)0x7fff001fecf0 = v3374;

    // 0x1405beaf8: mov qword ptr [r8 + r15], r9
    *(uint8_t*)0x7fff001fecf7 = t416;
    *(uint8_t*)0x7fff001fecf6 = t417;
    *(uint8_t*)0x7fff001fecf5 = t418;
    *(uint8_t*)0x7fff001fecf4 = t419;
    *(uint8_t*)0x7fff001fecf3 = t420;
    *(uint8_t*)0x7fff001fecf2 = t421;
    *(uint8_t*)0x7fff001fecf1 = t422;
    *(uint64_t*)0x7fff001fecf0 = v3454;

    // 0x1405beb21: mov qword ptr [r8 + r15], rax
    *(uint8_t*)0x7fff001fecf7 = t430;
    *(uint8_t*)0x7fff001fecf6 = t431;
    *(uint8_t*)0x7fff001fecf5 = t432;
    *(uint8_t*)0x7fff001fecf4 = t433;
    *(uint8_t*)0x7fff001fecf3 = t434;
    *(uint8_t*)0x7fff001fecf2 = t435;
    *(uint8_t*)0x7fff001fecf1 = t436;
    *(uint64_t*)0x7fff001fecf0 = v3865;

    // 0x1405beb4a: mov qword ptr [rdi + r15], rax
    *(uint8_t*)0x7fff001fecf7 = t437;
    *(uint8_t*)0x7fff001fecf6 = t438;
    *(uint8_t*)0x7fff001fecf5 = t439;
    *(uint8_t*)0x7fff001fecf4 = t440;
    *(uint8_t*)0x7fff001fecf3 = t441;
    *(uint8_t*)0x7fff001fecf2 = t442;
    *(uint8_t*)0x7fff001fecf1 = t443;
    *(uint64_t*)0x7fff001fecf0 = v3909;

    // 0x1405beb91: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v3991;

    // 0x1405bebb2: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v4029;

    // 0x1405bebd0: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v4059;

    // 0x1405bebeb: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v4089;

    // 0x1405bec25: mov edx, edi
    *(bytes<0>*)<sym> = t444;

    // 0x1405bec27: and edx, ebx
    *(bytes<0>*)<sym> = t445;

    // 0x1405bec29: shl edx, 3
    *(bytes<0>*)<sym> = t446;

    // 0x1405bec54: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t447;
    *(uint8_t*)0x7fff001fedce = t448;
    *(uint8_t*)0x7fff001fedcd = t449;
    *(uint8_t*)0x7fff001fedcc = t450;
    *(uint8_t*)0x7fff001fedcb = t451;
    *(uint8_t*)0x7fff001fedca = t452;
    *(uint8_t*)0x7fff001fedc9 = t453;
    *(uint64_t*)0x7fff001fedc8 = v4204;

    // 0x1405bec5f: and r9d, ebx
    *(bytes<0>*)<sym> = t454;

    // 0x1405bec69: mov r10d, r8d
    *(bytes<0>*)<sym> = t455;

    // 0x1405bec6c: and r10d, 7
    *(bytes<0>*)<sym> = t456;

    // 0x1405bec70: lea ebx, [r10 + r9*8]
    *(bytes<0>*)<sym> = t457;

    // 0x1405bec74: and r8d, 0x1fc00000
    *(bytes<0>*)<sym> = t458;

    // 0x1405bec7b: or r8d, ebx
    *(bytes<0>*)<sym> = t459;

    // 0x1405bec98: mov qword ptr [rbp - 0xc0], r9
    *(uint64_t*)0x7fff001fed70 = v4297;

    // 0x1405beca3: mov qword ptr [rbp - 0x48], r15
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint64_t*)0x7fff001fede8 = v4312;

    // 0x1405becab: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v4327;

    // 0x1405becaf: mov qword ptr [rbp - 0xd0], r13
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v3559;

    // 0x1405beccd: cmp r11, rdx
    *(bytes<0>*)<sym> = t460;

    // 0x1405becd0: adc r8d, 0
    *(bytes<0>*)<sym> = t461;

    // 0x1405becd4: cmp rdi, r11
    *(bytes<0>*)<sym> = t462;

    // 0x1405becda: adc eax, esi
    *(bytes<0>*)<sym> = t463;

    // 0x1405becdc: cmp rdi, rcx
    *(bytes<0>*)<sym> = t464;

    // 0x1405becdf: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t465;
    *(uint8_t*)0x7fff001fedde = t466;
    *(uint8_t*)0x7fff001feddd = t467;
    *(uint8_t*)0x7fff001feddc = t468;
    *(uint8_t*)0x7fff001feddb = t469;
    *(uint8_t*)0x7fff001fedda = t470;
    *(uint8_t*)0x7fff001fedd9 = t471;
    *(uint64_t*)0x7fff001fedd8 = v4364;

    // 0x1405bece3: sbb eax, 0
    *(bytes<0>*)<sym> = t472;

    // 0x1405bece6: and r8d, esi
    *(bytes<0>*)<sym> = t473;

    // 0x1405bece9: sub eax, r8d
    *(bytes<0>*)<sym> = t474;

    // 0x1405becef: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t475;
    *(uint8_t*)0x7fff001fee16 = t476;
    *(uint8_t*)0x7fff001fee15 = t477;
    *(uint8_t*)0x7fff001fee14 = t478;
    *(uint8_t*)0x7fff001fee13 = t479;
    *(uint8_t*)0x7fff001fee12 = t480;
    *(uint8_t*)0x7fff001fee11 = t481;
    *(uint64_t*)0x7fff001fee10 = v4451;

    // 0x1405bed27: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = t482;
    *(uint8_t*)0x7fff001fedc6 = t483;
    *(uint8_t*)0x7fff001fedc5 = t484;
    *(uint8_t*)0x7fff001fedc4 = t485;
    *(uint8_t*)0x7fff001fedc3 = t486;
    *(uint8_t*)0x7fff001fedc2 = t487;
    *(uint8_t*)0x7fff001fedc1 = t488;
    *(uint64_t*)0x7fff001fedc0 = v4517;

    // 0x1405bed3c: cmp r14, rdx
    *(bytes<0>*)<sym> = 0xdf141d60bd3202cc;

    // 0x1405bed3f: mov qword ptr [rbp - 0x78], r14
    *(uint8_t*)0x7fff001fedbf = 0x64;
    *(uint8_t*)0x7fff001fedbe = 0x7f;
    *(uint8_t*)0x7fff001fedbd = 0x61;
    *(uint8_t*)0x7fff001fedbc = 0xd8;
    *(uint8_t*)0x7fff001fedbb = 0x8b;
    *(uint8_t*)0x7fff001fedba = 0x9e;
    *(uint8_t*)0x7fff001fedb9 = 0xa;
    *(uint64_t*)0x7fff001fedb8 = v2805;

    // 0x1405bed4a: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v4567;

    // 0x1405bed54: movups xmmword ptr [r10 + rbx], xmm0
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint8_t*)0x7fff001fecf8 = 0x0;
    *(uint128_t*)0x7fff001fecf0 = 0x0;

    // 0x1405bedae: mov qword ptr [rbp - 0x40], r8
    *(uint64_t*)0x7fff001fedf0 = v4714;

    // 0x1405bedec: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v4791;

    // 0x1405bee22: mov qword ptr [rbp - 0x90], r13
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v4854;

    // 0x1405bee4e: mov qword ptr [rbp - 0xb8], rax
    *(uint64_t*)0x7fff001fed78 = v4912;

    // 0x1405bee64: mov qword ptr [rbp - 0xa8], r13
    *(uint64_t*)0x7fff001fed88 = v4946;

    // 0x1405bee6b: mov qword ptr [rbp - 0x160], r12
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x7f;
    *(uint8_t*)0x7fff001fecd4 = 0xff;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x1f;
    *(uint8_t*)0x7fff001fecd1 = 0xee;
    *(uint64_t*)0x7fff001fecd0 = v2673;

    // 0x1405bee7c: cmp ecx, esi
    *(bytes<0>*)<sym> = 0xfffffc00;

    // 0x1405bee82: mov dword ptr [rbp - 0xb0], r12d
    *(uint32_t*)0x7fff001fed80 = 0x0;

    // 0x1405bee8e: cmp eax, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1405bee93: mov dword ptr [rbp - 0xa0], ecx
    *(uint32_t*)0x7fff001fed90 = 0x0;

    // 0x1405beebe: and esi, eax
    *(bytes<0>*)<sym> = t489;

    // 0x1405beed6: mov ebx, edi
    *(bytes<0>*)<sym> = t490;

    // 0x1405beee8: shr eax, 0x15
    *(bytes<0>*)<sym> = t491;

    // 0x1405beef8: cmp qword ptr [rbp - 0x98], r12
    *(bytes<0>*)<sym> = v4791;

    // 0x1405bef19: cmp r8, r12
    *(bytes<0>*)<sym> = v4872;

    // 0x1405bef90: test r13d, 0x7ffffff
    *(bytes<0>*)<sym> = 0xc0000;

    // 0x1405befa9: cmp edi, esi
    *(bytes<0>*)<sym> = 0xfff40000;

    // 0x1405befc1: mov qword ptr [r10 + r12], rdi
    *(uint64_t*)0x7fff001fecf0 = v5479;

    // 0x1405befca: cmp ecx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1405befd2: test r8d, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1405bf002: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x60;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x4;
    *(uint64_t*)0x7fff001fed70 = v5598;

    // 0x1405bf081: cmp r10, r9
    *(bytes<0>*)<sym> = t492;

    // 0x1405bf088: lea r9d, [r8 + r11]
    *(bytes<0>*)<sym> = t493;

    // 0x1405bf08c: lea ebx, [r9*2 + 0x1f91a86]
    *(bytes<0>*)<sym> = t494;

    // 0x1405bf094: and ebx, 0x139a428
    *(bytes<0>*)<sym> = t495;

    // 0x1405bf0a0: cmp rax, rdi
    *(bytes<0>*)<sym> = t496;

    // 0x1405bf0b2: mov qword ptr [r13 + r10], r12
    *(uint64_t*)0x7fff001fecf0 = v5784;

    // 0x1405bf0b7: or r9d, ebx
    *(bytes<0>*)<sym> = t497;

    // 0x1405bf0ba: cmp rdi, rdx
    *(bytes<0>*)<sym> = t498;

    // 0x1405bf0c5: mov qword ptr [rdi + r10], rdx
    *(uint8_t*)0x7fff001fecf7 = t499;
    *(uint8_t*)0x7fff001fecf6 = t500;
    *(uint8_t*)0x7fff001fecf5 = t501;
    *(uint8_t*)0x7fff001fecf4 = t502;
    *(uint8_t*)0x7fff001fecf3 = t503;
    *(uint8_t*)0x7fff001fecf2 = t504;
    *(uint8_t*)0x7fff001fecf1 = t505;
    *(uint64_t*)0x7fff001fecf0 = v5815;

    // 0x1405bf0c9: adc r8d, r11d
    *(bytes<0>*)<sym> = t506;

    // 0x1405bf0cc: sub r8d, r9d
    *(bytes<0>*)<sym> = t507;

    // 0x1405bf0d2: add r8d, 0x3995f57
    *(bytes<0>*)<sym> = t508;

    // 0x1405bf10f: mov qword ptr [rax + rcx], rdx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x60;
    *(uint8_t*)0x7fff001ff00c = 0x0;
    *(uint8_t*)0x7fff001ff00b = 0x0;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0x4;
    *(uint64_t*)0x7fff001ff008 = v5912;

    // 0x1405bf151: cmp rax, qword ptr [rbp - 0x58]
    *(bytes<0>*)<sym> = t509;

    // 0x1405bf159: adc edi, 0
    *(bytes<0>*)<sym> = t510;

    // 0x1405bf1be: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t511;
    *(uint8_t*)0x7fff001fee1e = t512;
    *(uint8_t*)0x7fff001fee1d = t513;
    *(uint8_t*)0x7fff001fee1c = t514;
    *(uint8_t*)0x7fff001fee1b = t515;
    *(uint8_t*)0x7fff001fee1a = t516;
    *(uint8_t*)0x7fff001fee19 = t517;
    *(uint64_t*)0x7fff001fee18 = v6076;

    // 0x1405bf1cc: mov qword ptr [rbp - 0xb0], r9
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v6136;

    // 0x1405bf1e3: cmp rsi, rdx
    *(bytes<0>*)<sym> = t518;

    // 0x1405bf1f1: lea r8d, [r9 + rdi]
    *(bytes<0>*)<sym> = t519;

    // 0x1405bf1f5: lea edx, [rdx + r8*2]
    *(bytes<0>*)<sym> = t520;

    // 0x1405bf1f9: add edx, 0x3a2428
    *(bytes<0>*)<sym> = t521;

    // 0x1405bf1ff: and edx, 0x1dcb8a1
    *(bytes<0>*)<sym> = t522;

    // 0x1405bf205: cmp rcx, rsi
    *(bytes<0>*)<sym> = t523;

    // 0x1405bf208: adc r9d, edi
    *(bytes<0>*)<sym> = t524;

    // 0x1405bf20e: cmp rcx, rax
    *(bytes<0>*)<sym> = t525;

    // 0x1405bf211: sbb r9d, edx
    *(bytes<0>*)<sym> = t526;

    // 0x1405bf214: add r9d, 0x10b6e64
    *(bytes<0>*)<sym> = t527;

    // 0x1405bf24e: mov qword ptr [rbp - 0xa8], r9
    *(uint8_t*)0x7fff001fed8f = t528;
    *(uint8_t*)0x7fff001fed8e = t529;
    *(uint8_t*)0x7fff001fed8d = t530;
    *(uint8_t*)0x7fff001fed8c = t531;
    *(uint8_t*)0x7fff001fed8b = t532;
    *(uint8_t*)0x7fff001fed8a = t533;
    *(uint8_t*)0x7fff001fed89 = t534;
    *(uint64_t*)0x7fff001fed88 = v6322;

    // 0x1405bf2ba: mov qword ptr [rbp - 0xb8], r10
    *(uint8_t*)0x7fff001fed7f = 0xbb;
    *(uint8_t*)0x7fff001fed7e = 0x46;
    *(uint8_t*)0x7fff001fed7d = 0xe0;
    *(uint8_t*)0x7fff001fed7c = 0x9a;
    *(uint8_t*)0x7fff001fed7b = 0x7c;
    *(uint8_t*)0x7fff001fed7a = 0x15;
    *(uint8_t*)0x7fff001fed79 = 0x3f;
    *(uint64_t*)0x7fff001fed78 = v6455;

    // 0x1405bf2e3: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6506;

    // 0x1405bf329: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v6593;

    // 0x1405bf371: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x62451d7bffc80ebe;

    // 0x1405bf377: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6697;

    // 0x1405bf388: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v6714;

    // 0x1405bf453: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6946;

    // 0x1405bf4a0: cmp r9, rcx
    *(bytes<0>*)<sym> = t535;

    // 0x1405bf4e9: movzx eax, bl
    *(bytes<0>*)<sym> = t536;
    *(bytes<0>*)<sym> = t537;

    // 0x1405bf4ec: and r10d, eax
    *(bytes<0>*)<sym> = t538;

    // 0x1405bf4ef: mov qword ptr [rbp - 0x30], r10
    *(uint8_t*)0x7fff001fee07 = t539;
    *(uint8_t*)0x7fff001fee06 = t540;
    *(uint8_t*)0x7fff001fee05 = t541;
    *(uint8_t*)0x7fff001fee04 = t542;
    *(uint8_t*)0x7fff001fee03 = t543;
    *(uint8_t*)0x7fff001fee02 = t544;
    *(uint8_t*)0x7fff001fee01 = t545;
    *(uint64_t*)0x7fff001fee00 = v7145;

    // 0x1405bf571: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v7308;

    // 0x1405bf589: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x69f5501232905fbf;

    // 0x1405bf5ce: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x11a7bde7ab64da13;

    // 0x1405bf618: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xad2507d6e6b854df;

    // 0x1405bf61f: mov byte ptr [rbp - 2], r14b
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x1405bf652: mov qword ptr [rbp - 0xa0], rdi
    *(uint8_t*)0x7fff001fed97 = 0xbf;
    *(uint8_t*)0x7fff001fed96 = 0x57;
    *(uint8_t*)0x7fff001fed95 = 0x90;
    *(uint8_t*)0x7fff001fed94 = 0x22;
    *(uint8_t*)0x7fff001fed93 = 0x44;
    *(uint8_t*)0x7fff001fed92 = 0x30;
    *(uint8_t*)0x7fff001fed91 = 0xc0;
    *(uint64_t*)0x7fff001fed90 = v7551;

    // 0x1405bf667: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v7587;

    // 0x1405bf688: mov qword ptr [rbp - 0x88], r9
    *(uint64_t*)0x7fff001feda8 = v7637;

    // 0x1405bf710: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v7793;

    // 0x1405bf718: mov qword ptr [rbp - 0x148], r9
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v7806;

    // 0x1405bf72c: cmp rax, rcx
    *(bytes<0>*)<sym> = t546;

    // 0x1405bf733: mov byte ptr [rbp - 1], r13b
    *(uint8_t*)0x7fff001fee2f = t547;
    *(uint8_t*)0x7fff001fee2f = t547;

    // 0x1405bf772: cmp rsi, rax
    *(bytes<0>*)<sym> = t548;

    // 0x1405bf77b: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v7919;

    // 0x1405bf7c3: cmp rsi, rax
    *(bytes<0>*)<sym> = t549;

    // 0x1405bf7c9: mov dword ptr [rbp - 0x48], ecx
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint32_t*)0x7fff001fede8 = t550;

    // 0x1405bf887: mov qword ptr [rbp - 0x158], r9
    *(uint8_t*)0x7fff001fecdf = t551;
    *(uint8_t*)0x7fff001fecde = t552;
    *(uint8_t*)0x7fff001fecdd = t553;
    *(uint8_t*)0x7fff001fecdc = t554;
    *(uint8_t*)0x7fff001fecdb = t555;
    *(uint8_t*)0x7fff001fecda = t556;
    *(uint8_t*)0x7fff001fecd9 = t557;
    *(uint64_t*)0x7fff001fecd8 = v8208;

    // 0x1405bf8db: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001fee1f = t558;
    *(uint8_t*)0x7fff001fee1e = t559;
    *(uint8_t*)0x7fff001fee1d = t560;
    *(uint8_t*)0x7fff001fee1c = t561;
    *(uint8_t*)0x7fff001fee1b = t562;
    *(uint8_t*)0x7fff001fee1a = t563;
    *(uint8_t*)0x7fff001fee19 = t564;
    *(uint64_t*)0x7fff001fee18 = v8311;

    // 0x1405bf964: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = t565;
    *(uint8_t*)0x7fff001fed4e = t566;
    *(uint8_t*)0x7fff001fed4d = t567;
    *(uint8_t*)0x7fff001fed4c = t568;
    *(uint8_t*)0x7fff001fed4b = t543;
    *(uint8_t*)0x7fff001fed4a = t544;
    *(uint8_t*)0x7fff001fed49 = t545;
    *(uint64_t*)0x7fff001fed48 = v8482;

    // 0x1405bf9a4: mov qword ptr [rbp - 0x88], r10
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v8309;

    // 0x1405bfa29: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v8673;

    // 0x1405bfa85: test ebx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1405bfa91: cmp r15w, bx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1405bfab0: mov qword ptr [r13 + r15], r10
    *(uint8_t*)0x7fff001fecf7 = t569;
    *(uint8_t*)0x7fff001fecf6 = t570;
    *(uint8_t*)0x7fff001fecf5 = t571;
    *(uint8_t*)0x7fff001fecf4 = t572;
    *(uint8_t*)0x7fff001fecf3 = t573;
    *(uint8_t*)0x7fff001fecf2 = t574;
    *(uint8_t*)0x7fff001fecf1 = t575;
    *(uint64_t*)0x7fff001fecf0 = v8810;

    // 0x1405bfac5: test r8w, r8w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1405bfad5: cmp r15w, r8w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1405bfae4: mov qword ptr [rsi], r8
    *(uint8_t*)0x7fff001fee47 = t576;
    *(uint8_t*)0x7fff001fee46 = t577;
    *(uint8_t*)0x7fff001fee45 = t578;
    *(uint8_t*)0x7fff001fee44 = t579;
    *(uint8_t*)0x7fff001fee43 = t580;
    *(uint8_t*)0x7fff001fee42 = t581;
    *(uint8_t*)0x7fff001fee41 = t582;
    *(uint64_t*)0x7fff001fee40 = v8897;

    // 0x1405bfae7: mov qword ptr [rsi + 8], r14
    *(uint8_t*)0x7fff001fee4f = t583;
    *(uint8_t*)0x7fff001fee4e = t584;
    *(uint8_t*)0x7fff001fee4d = t585;
    *(uint8_t*)0x7fff001fee4c = t586;
    *(uint8_t*)0x7fff001fee4b = t587;
    *(uint8_t*)0x7fff001fee4a = t588;
    *(uint8_t*)0x7fff001fee49 = t589;
    *(uint64_t*)0x7fff001fee48 = v8412;

    // 0x1405bfaeb: mov qword ptr [rsi + 0x30], rdi
    *(uint8_t*)0x7fff001fee77 = t590;
    *(uint8_t*)0x7fff001fee76 = t591;
    *(uint8_t*)0x7fff001fee75 = t592;
    *(uint8_t*)0x7fff001fee74 = t593;
    *(uint8_t*)0x7fff001fee73 = t594;
    *(uint8_t*)0x7fff001fee72 = t595;
    *(uint8_t*)0x7fff001fee71 = t596;
    *(uint64_t*)0x7fff001fee70 = v8528;

    // 0x1405bfaef: mov qword ptr [rsi + 0x50], r9
    *(uint8_t*)0x7fff001fee97 = t597;
    *(uint8_t*)0x7fff001fee96 = t598;
    *(uint8_t*)0x7fff001fee95 = t599;
    *(uint8_t*)0x7fff001fee94 = t600;
    *(uint8_t*)0x7fff001fee93 = t601;
    *(uint8_t*)0x7fff001fee92 = t602;
    *(uint8_t*)0x7fff001fee91 = t603;
    *(uint64_t*)0x7fff001fee90 = v8616;

    // 0x1405bfaf3: mov qword ptr [rsi + 0x88], r12
    *(uint8_t*)0x7fff001feecf = t604;
    *(uint8_t*)0x7fff001feece = t605;
    *(uint8_t*)0x7fff001feecd = t606;
    *(uint8_t*)0x7fff001feecc = t607;
    *(uint8_t*)0x7fff001feecb = t608;
    *(uint8_t*)0x7fff001feeca = t609;
    *(uint8_t*)0x7fff001feec9 = t610;
    *(uint64_t*)0x7fff001feec8 = v8697;

    // 0x1405bfafe: mov qword ptr [rsi + 0xa8], r11
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v8741;

    // 0x1405bfb79: mov qword ptr [r12 + 0xf0], rdi
    *(uint8_t*)0x7fff001fef37 = t611;
    *(uint8_t*)0x7fff001fef36 = t612;
    *(uint8_t*)0x7fff001fef35 = t613;
    *(uint8_t*)0x7fff001fef34 = t614;
    *(uint8_t*)0x7fff001fef33 = t615;
    *(uint8_t*)0x7fff001fef32 = t616;
    *(uint8_t*)0x7fff001fef31 = t617;
    *(uint64_t*)0x7fff001fef30 = v9127;

    // 0x1405bfb9d: mov qword ptr [r12 + 0xf8], rcx
    *(uint8_t*)0x7fff001fef3f = t618;
    *(uint8_t*)0x7fff001fef3e = t619;
    *(uint8_t*)0x7fff001fef3d = t620;
    *(uint8_t*)0x7fff001fef3c = t621;
    *(uint8_t*)0x7fff001fef3b = t622;
    *(uint8_t*)0x7fff001fef3a = t623;
    *(uint8_t*)0x7fff001fef39 = t624;
    *(uint64_t*)0x7fff001fef38 = v9162;

    // 0x1405bfbd7: mov ebx, dword ptr [rbp - 0x48]
    *(bytes<0>*)<sym> = t550;

    // 0x1405bfc6d: mov qword ptr [r12 + 0x100], rcx
    *(uint8_t*)0x7fff001fef47 = t625;
    *(uint8_t*)0x7fff001fef46 = t626;
    *(uint8_t*)0x7fff001fef45 = t627;
    *(uint8_t*)0x7fff001fef44 = t628;
    *(uint8_t*)0x7fff001fef43 = t629;
    *(uint8_t*)0x7fff001fef42 = t630;
    *(uint8_t*)0x7fff001fef41 = t631;
    *(uint64_t*)0x7fff001fef40 = v9197;

    // 0x1405bfc94: mov qword ptr [r12 + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v9416;

    // 0x1405bfc9c: mov qword ptr [r12 + 0x168], rdx
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = v9429;

    // 0x1405bfd0c: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t632;
    *(uint8_t*)0x7fff001fefb6 = t633;
    *(uint8_t*)0x7fff001fefb5 = t634;
    *(uint8_t*)0x7fff001fefb4 = t635;
    *(uint8_t*)0x7fff001fefb3 = t636;
    *(uint8_t*)0x7fff001fefb2 = t637;
    *(uint8_t*)0x7fff001fefb1 = t638;
    *(uint64_t*)0x7fff001fefb0 = v9566;

    // 0x1405bfdad: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = 0x28;
    *(uint8_t*)0x7fff001fefde = 0x95;
    *(uint8_t*)0x7fff001fefdd = 0x28;
    *(uint8_t*)0x7fff001fefdc = 0x25;
    *(uint8_t*)0x7fff001fefdb = 0xca;
    *(uint8_t*)0x7fff001fefda = 0x2e;
    *(uint8_t*)0x7fff001fefd9 = 0x9;
    *(uint64_t*)0x7fff001fefd8 = v9739;

    // 0x1405bfdc2: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = 0xa2;
    *(uint8_t*)0x7fff001fefe6 = 0x11;
    *(uint8_t*)0x7fff001fefe5 = 0xbe;
    *(uint8_t*)0x7fff001fefe4 = 0x8a;
    *(uint8_t*)0x7fff001fefe3 = 0x31;
    *(uint8_t*)0x7fff001fefe2 = 0x3b;
    *(uint8_t*)0x7fff001fefe1 = 0x12;
    *(uint64_t*)0x7fff001fefe0 = v9760;

    // 0x14043ced0: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x43;
    *(uint8_t*)0x7fff001fee39 = 0xce;
    *(uint64_t*)0x7fff001fee38 = 0x14043ced5;

    // 0x14043cedd: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x43;
    *(uint8_t*)0x7fff001feff9 = 0xce;
    *(uint64_t*)0x7fff001feff8 = 0x14043cee1;

    // 0x600000000400: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t639;
    *(uint8_t*)0x600000000400 = t639;

    // 0x600000000402: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t640;
    *(uint8_t*)0x600000000400 = t640;

    // 0x600000000404: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t641;
    *(uint8_t*)0x600000000400 = t641;

    // 0x600000000406: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t642;
    *(uint8_t*)0x600000000400 = t642;

    // 0x600000000408: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t643;
    *(uint8_t*)0x600000000400 = t643;

    // 0x60000000040a: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t644;
    *(uint8_t*)0x600000000400 = t644;

    // 0x60000000040c: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t645;
    *(uint8_t*)0x600000000400 = t645;

    // 0x60000000040e: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t646;
    *(uint8_t*)0x600000000400 = t646;

    // 0x600000000410: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t647;
    *(uint8_t*)0x600000000400 = t647;

    // 0x600000000412: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t648;
    *(uint8_t*)0x600000000400 = t648;

    // 0x600000000414: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t649;
    *(uint8_t*)0x600000000400 = t649;

    // 0x600000000416: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t650;
    *(uint8_t*)0x600000000400 = t650;

    // 0x600000000418: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t651;
    *(uint8_t*)0x600000000400 = t651;

    // 0x60000000041a: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t652;
    *(uint8_t*)0x600000000400 = t652;

    // 0x60000000041c: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t653;
    *(uint8_t*)0x600000000400 = t653;

    // 0x60000000041e: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t654;
    *(uint8_t*)0x600000000400 = t654;

    // 0x600000000420: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t655;
    *(uint8_t*)0x600000000400 = t655;

    // 0x600000000422: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t656;
    *(uint8_t*)0x600000000400 = t656;

    // 0x600000000424: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t657;
    *(uint8_t*)0x600000000400 = t657;

    // 0x600000000426: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t658;
    *(uint8_t*)0x600000000400 = t658;

    // 0x600000000428: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t659;
    *(uint8_t*)0x600000000400 = t659;

    // 0x60000000042a: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t660;
    *(uint8_t*)0x600000000400 = t660;

    // 0x60000000042c: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t661;
    *(uint8_t*)0x600000000400 = t661;

    // 0x60000000042e: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t662;
    *(uint8_t*)0x600000000400 = t662;

    // 0x600000000430: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t663;
    *(uint8_t*)0x600000000400 = t663;

    // 0x600000000432: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t664;
    *(uint8_t*)0x600000000400 = t664;

    // 0x600000000434: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t665;
    *(uint8_t*)0x600000000400 = t665;

    // 0x600000000436: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t666;
    *(uint8_t*)0x600000000400 = t666;

    // 0x600000000438: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t667;
    *(uint8_t*)0x600000000400 = t667;

    // 0x60000000043a: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t668;
    *(uint8_t*)0x600000000400 = t668;

    // 0x60000000043c: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t669;
    *(uint8_t*)0x600000000400 = t669;

    // 0x60000000043e: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t670;
    *(uint8_t*)0x600000000400 = t670;

    // 0x600000000440: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t671;
    *(uint8_t*)0x600000000400 = t671;

    // 0x600000000442: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t672;
    *(uint8_t*)0x600000000400 = t672;

    // 0x600000000444: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t673;
    *(uint8_t*)0x600000000400 = t673;

    // 0x600000000446: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t674;
    *(uint8_t*)0x600000000400 = t674;

    // 0x600000000448: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t675;
    *(uint8_t*)0x600000000400 = t675;

    // 0x60000000044a: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t676;
    *(uint8_t*)0x600000000400 = t676;

    // 0x60000000044c: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t677;
    *(uint8_t*)0x600000000400 = t677;

    // 0x60000000044e: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t678;
    *(uint8_t*)0x600000000400 = t678;

    // 0x600000000450: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t679;
    *(uint8_t*)0x600000000400 = t679;
```
