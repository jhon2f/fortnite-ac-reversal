# Devirtualized pseudocode — chain driver_140463689

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140463689` |
| seed | `0x97cc5b05ed98a1f9` |
| insns_emulated | `4000` |
| expected_insns | `1371` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd259d6` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1326 |
| raw mem_writes | 6478 |
| stmts after lifting | 2824 |
| constant-only writes before fold | 1445 |
| constant-only writes after fold  | 1445 |
| byte-stores coalesced | 138 |
| stmts killed by DCE | 755 |
| CSE duplicate RHS avoided | 62 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.50 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x2c2f8fea117c2f95
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd259d8
```

## CSE common sub-expressions

```
    t1 = (v2862 - v2860)
    t2 = (v2894 - v2798)
    t3 = (v2904 + v2896)
    t4 = (v2798 + v2860)
    t5 = (v3141 >> 0x1c)
    t6 = zext<?>(v3177)
    t7 = zext<?>(v3193)
    t8 = zext<?>(v3237)
    t9 = (v3258 >> 0x1d)
   t10 = concat(0x0, (((~(v3305) & ~(v3309)) == 1) ? 0x1 : 0x0))
   t11 = (v3364 >> 0x3a)
   t12 = concat(0x0, extract<7:0>(v3366))
   t13 = (v3381 >> 0x39)
   t14 = zext<?>(v3432)
   t15 = zext<?>(v3445)
   t16 = zext<?>(v3456)
   t17 = (v3446 << 0x1d)
   t18 = zext<?>(v3478)
   t19 = zext<?>(v3487)
   t20 = concat(0x0, (((~(v3497) & ~(v3501)) == 1) ? 0x1 : 0x0))
   t21 = zext<?>(v3505)
   t22 = concat(extract<63:8>(v3506), ((v3513 == 1) ? 0x1 : 0x0))
   t23 = zext<?>(v3517)
   t24 = concat(extract<63:8>(v3518), ((((~(v3305) & ~(v3309)) == 1) ? 0x1 : 0x0) & ((v3513 == 1) ? 0x1 : 0x0)))
   t25 = concat(extract<63:8>(v3518), (((((~(v3305) & ~(v3309)) == 1) ? 0x1 : 0x0) & ((v3513 == 1) ? 0x1 : 0x0)) | (((~(v3497) & ~(v3501)) == 1) ? 0x1 : 0x0)))
   t26 = concat(extract<63:8>(v3518), ((((((~(v3305) & ~(v3309)) == 1) ? 0x1 : 0x0) & ((v3513 == 1) ? 0x1 : 0x0)) | (((~(v3497) & ~(v3501)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v3366)))
   t27 = concat(extract<63:8>(v3488), 0x0)
   t28 = (v3583 + v3471)
   t29 = zext<?>(v3588)
   t30 = (v3591 << 0x3a)
   t31 = (v3585 & v3600)
   t32 = (v3602 | v3593)
   t33 = zext<?>(v3656)
   t34 = (v3609 - v3680)
   t35 = (v3690 - v3667)
   t36 = zext<?>(v3722)
   t37 = concat(0x0, (((~(v3748) & ~(v3752)) == 1) ? 0x1 : 0x0))
   t38 = zext<?>(v3758)
   t39 = zext<?>(v3767)
   t40 = zext<?>(v3776)
   t41 = zext<?>(v3785)
   t42 = zext<?>(v3794)
   t43 = zext<?>(v3803)
   t44 = (v3795 << 0x1d)
   t45 = (v3723 | v3811)
   t46 = concat(extract<63:8>(v3759), (((~(v3834) & ~(v3838)) == 1) ? 0x1 : 0x0))
   t47 = zext<?>(v3842)
   t48 = concat(extract<63:8>(v3804), ((v3856 == 1) ? 0x1 : 0x0))
   t49 = concat(0x0, ((((~(v3748) & ~(v3752)) == 1) ? 0x1 : 0x0) & ((v3856 == 1) ? 0x1 : 0x0)))
   t50 = concat(0x0, (((((~(v3748) & ~(v3752)) == 1) ? 0x1 : 0x0) & ((v3856 == 1) ? 0x1 : 0x0)) | (((~(v3834) & ~(v3838)) == 1) ? 0x1 : 0x0)))
   t51 = concat(0x0, ((((((~(v3748) & ~(v3752)) == 1) ? 0x1 : 0x0) & ((v3856 == 1) ? 0x1 : 0x0)) | (((~(v3834) & ~(v3838)) == 1) ? 0x1 : 0x0)) + 0x27))
   t52 = concat(extract<63:8>(v3589), (v3587 + ((((((~(v3748) & ~(v3752)) == 1) ? 0x1 : 0x0) & ((v3856 == 1) ? 0x1 : 0x0)) | (((~(v3834) & ~(v3838)) == 1) ? 0x1 : 0x0)) + 0x27)))
   t53 = (v3818 & v3890)
   t54 = zext<?>(v3900)
   t55 = (v3901 << 0x3a)
   t56 = (v3892 | v3903)
   t57 = (v3919 ^ v3917)
   t58 = (v3921 * v3917)
   t59 = (v3932 >> 0x3c)
   t60 = (v3941 >> 0x20)
   t61 = (v3943 >> (zext<64>(extract<7:0>(v3934)) & 0x3f))
   t62 = (v3950 ^ v3928)
   t63 = (v3957 * v3917)
   t64 = (v3970 ^ v3968)
   t65 = (v3972 * v3968)
   t66 = (v3983 >> 0x3c)
   t67 = (v3992 >> 0x20)
   t68 = (v3994 >> (zext<64>(extract<7:0>(v3985)) & 0x3f))
   t69 = (v4001 ^ v3979)
   t70 = (v4008 * v3968)
   t71 = (v3964 ^ v4015)
   t72 = (v4026 ^ v4019)
   t73 = (v4037 ^ v4035)
   t74 = (v4039 * v4035)
   t75 = (v4050 >> 0x3c)
   t76 = (v4059 >> 0x20)
   t77 = (v4061 >> (zext<64>(extract<7:0>(v4052)) & 0x3f))
   t78 = (v4068 ^ v4046)
   t79 = (v4075 * v4035)
   t80 = (v4082 ^ v4015)
   t81 = (v4093 ^ v4086)
   t82 = (v4095 | v4028)
   t83 = concat(0x0, ((v4114 == 1) ? 0x1 : 0x0))
   t84 = (v3910 ^ v4118)
   t85 = (v4120 * v4118)
   t86 = (v4131 >> 0x3c)
   t87 = (v4140 >> 0x20)
   t88 = (v4142 >> (zext<64>(extract<7:0>(v4133)) & 0x3f))
   t89 = (v4149 ^ v4127)
   t90 = (v4156 * v4118)
   t91 = (v4163 ^ v4015)
   t92 = concat(0x0, ((v4182 == 1) ? 0x1 : 0x0))
   t93 = zext<?>(v4188)
   t94 = (v4189 * v3703)
   t95 = (v3682 + v4196)
   t96 = (v4382 - v4373)
   t97 = (v4392 + v4384)
   t98 = (v4408 - v4410)
   t99 = (v4422 + v4412)
  t100 = (v4429 - v4373)
  t101 = (v4453 + v4445)
  t102 = (v4373 + v4410)
  t103 = (v4594 - v4587)
  t104 = (v4604 + v4596)
  t105 = (v4410 + v4653)
  t106 = (v4682 - v4680)
  t107 = (v4672 + v4684)
  t108 = (v4412 - v4653)
  t109 = (v4700 + v4710)
  t110 = (v4737 + v4729)
  t111 = (v6284 ^ v6280)
  t112 = (v6286 * v6280)
  t113 = (v6297 >> 0x3c)
  t114 = (v6306 >> 0x20)
  t115 = (v6308 >> (zext<64>(extract<7:0>(v6299)) & 0x3f))
  t116 = (v6315 ^ v6293)
  t117 = (v6342 * v6280)
  t118 = (v6355 ^ v6353)
  t119 = (v6357 * v6353)
  t120 = (v6368 >> 0x3c)
  t121 = (v6377 >> 0x20)
  t122 = (v6379 >> (zext<64>(extract<7:0>(v6370)) & 0x3f))
  t123 = (v6386 ^ v6364)
  t124 = (v6393 * v6353)
  t125 = (v6400 ^ v6349)
  t126 = (v6411 ^ v6404)
  t127 = (v6422 ^ v6420)
  t128 = (v6424 * v6420)
  t129 = (v6435 >> 0x3c)
  t130 = (v6444 >> 0x20)
  t131 = (v6446 >> (zext<64>(extract<7:0>(v6437)) & 0x3f))
  t132 = (v6453 ^ v6431)
  t133 = (v6460 * v6420)
  t134 = (v6467 ^ v6349)
  t135 = (v6480 ^ v6478)
  t136 = (v6482 * v6478)
  t137 = (v6493 >> 0x3c)
  t138 = (v6502 >> 0x20)
  t139 = (v6504 >> (zext<64>(extract<7:0>(v6495)) & 0x3f))
  t140 = (v6518 ^ v6471)
  t141 = (v6520 | v6413)
  t142 = (v6511 ^ v6489)
  t143 = (v6534 * v6478)
  t144 = (v6541 ^ v6349)
  t145 = (v6552 ^ v6545)
  t146 = (v6554 | v6527)
  t147 = concat(0x0, ((v6621 == 1) ? 0x1 : 0x0))
  t148 = (v6649 ^ v6647)
  t149 = (v6651 * v6647)
  t150 = (v6662 >> 0x3c)
  t151 = (v6671 >> 0x20)
  t152 = (v6673 >> (zext<64>(extract<7:0>(v6664)) & 0x3f))
  t153 = (v6680 ^ v6658)
  t154 = (v6687 * v6647)
  t155 = (v6694 ^ v6349)
  t156 = (v6721 + v6713)
  t157 = (v6745 ^ v6743)
  t158 = (v6747 * v6743)
  t159 = (v6758 >> 0x3c)
  t160 = (v6767 >> 0x20)
  t161 = (v6769 >> (zext<64>(extract<7:0>(v6760)) & 0x3f))
  t162 = (v6785 ^ v6783)
  t163 = (v6787 * v6783)
  t164 = (v6798 >> 0x3c)
  t165 = (v6807 >> 0x20)
  t166 = (v6809 >> (zext<64>(extract<7:0>(v6800)) & 0x3f))
  t167 = (v6776 ^ v6754)
  t168 = (v6823 * v6743)
  t169 = (v6816 ^ v6794)
  t170 = (v6834 * v6783)
  t171 = (v6830 ^ v6841)
  t172 = (v6852 ^ v6845)
  t173 = (v6876 ^ v6874)
  t174 = (v6878 * v6874)
  t175 = (v6889 >> 0x3c)
  t176 = (v6898 >> 0x20)
  t177 = (v6900 >> (zext<64>(extract<7:0>(v6891)) & 0x3f))
  t178 = (v6907 ^ v6885)
  t179 = (v6914 * v6874)
  t180 = (v6921 ^ v6841)
  t181 = (v6932 ^ v6925)
  t182 = (v6956 ^ v6954)
  t183 = (v6958 * v6954)
  t184 = (v6969 >> 0x3c)
  t185 = (v6978 >> 0x20)
  t186 = (v6980 >> (zext<64>(extract<7:0>(v6971)) & 0x3f))
  t187 = (v6987 ^ v6965)
  t188 = (v6994 * v6954)
  t189 = (v7001 ^ v6841)
  t190 = (v7012 ^ v7005)
  t191 = (v7070 | v6861)
  t192 = (v7072 | v7021)
  t193 = concat(0x0, ((v7091 == 1) ? 0x1 : 0x0))
  t194 = (v7099 ^ v7097)
  t195 = (v7101 * v7097)
  t196 = (v7112 >> 0x3c)
  t197 = (v7121 >> 0x20)
  t198 = (v7123 >> (zext<64>(extract<7:0>(v7114)) & 0x3f))
  t199 = (v7130 ^ v7108)
  t200 = (v7157 * v7097)
  t201 = (v7164 ^ v6841)
  t202 = (v7246 + v7196)
  t203 = (v7794 * v7796)
  t204 = (v8020 & v8022)
  t205 = (v8024 + v8024)
  t206 = (v8018 + v8022)
  t207 = (v8039 - v8031)
  t208 = (v8051 >> 0x26)
  t209 = (v8060 >> 0x26)
  t210 = zext<?>(v8069)
  t211 = (v8079 & v8077)
  t212 = (v8041 & v8077)
  t213 = (v8095 >> 0x27)
  t214 = (v8104 >> 0x27)
  t215 = zext<?>(v8121)
  t216 = (v8043 & v8077)
  t217 = zext<?>(v8145)
  t218 = (v8146 << 0x27)
  t219 = (v8171 | v8130)
  t220 = (v8185 - v8178)
  t221 = (v8207 - v8178)
  t222 = (v8230 + v8222)
  t223 = (v8512 - v8514)
  t224 = (v8516 + v8524)
  t225 = (v8514 + v8559)
  t226 = -(v8563)
  t227 = (v8575 + v8524)
  t228 = (v8526 - v8559)
  t229 = (v8615 + v8623)
  t230 = (v8645 - v8178)
  t231 = -(v8178)
  t232 = (v8765 & v8767)
  t233 = (v8755 & v8767)
  t234 = (v8790 >> 0x27)
  t235 = zext<?>(v8801)
  t236 = zext<?>(v8817)
  t237 = zext<?>(v8841)
  t238 = (v8842 << 0x27)
  t239 = (v8873 - v8857)
  t240 = (v9021 | v6934)
  t241 = concat(extract<63:8>(v8769), 0xdc)
  t242 = concat(extract<63:8>(v8769), 0xdd)
  t243 = (v9023 | v6854)
  t244 = concat(0x1402472, ((v9058 == 0) ? 0x1 : 0x0))
  t245 = concat(0x1402472, (((v9058 == 0) ? 0x1 : 0x0) | 0x1))
  t246 = concat(0x1402472, ((((v9058 == 0) ? 0x1 : 0x0) | 0x1) & 0xdd))
  t247 = zext<?>(v9173)
  t248 = (v9194 * v9187)
  t249 = (v9221 - v9219)
  t250 = -(v9254)
  t251 = (v9278 - v9270)
  t252 = (v9280 + v4196)
  t253 = (v9323 * v9187)
  t254 = (v9358 * v9187)
  t255 = (v9389 * v9391)
  t256 = (v9668 + v7168)
  t257 = (v10055 * v10053)
  t258 = (v10061 >> 0x20)
  t259 = (v10070 >> 0x3c)
  t260 = (v10063 >> (zext<64>(extract<7:0>(v10072)) & 0x3f))
  t261 = (v10079 ^ v10057)
  t262 = (v10088 * v10053)
  t263 = (v10095 ^ v10049)
  t264 = (v10120 * v10099)
  t265 = -(v10122)
  t266 = (v10138 * v10099)
  t267 = (v10144 ^ v10049)
  t268 = (v10146 ^ v10140)
  t269 = (v10160 * v10099)
  t270 = (v10166 - v10162)
  t271 = extract<63:56>(v2048)
  t272 = extract<55:48>(v2048)
  t273 = extract<47:40>(v2048)
  t274 = extract<39:32>(v2048)
  t275 = extract<31:24>(v2048)
  t276 = extract<23:16>(v2048)
  t277 = extract<15:8>(v2048)
  t278 = extract<63:56>(v2050)
  t279 = extract<55:48>(v2050)
  t280 = extract<47:40>(v2050)
  t281 = extract<39:32>(v2050)
  t282 = extract<31:24>(v2050)
  t283 = extract<23:16>(v2050)
  t284 = extract<15:8>(v2050)
  t285 = extract<63:56>(v2054)
  t286 = extract<55:48>(v2054)
  t287 = extract<47:40>(v2054)
  t288 = extract<39:32>(v2054)
  t289 = extract<31:24>(v2054)
  t290 = extract<23:16>(v2054)
  t291 = extract<15:8>(v2054)
  t292 = extract<63:56>(v2058)
  t293 = extract<55:48>(v2058)
  t294 = extract<47:40>(v2058)
  t295 = extract<39:32>(v2058)
  t296 = extract<31:24>(v2058)
  t297 = extract<23:16>(v2058)
  t298 = extract<15:8>(v2058)
  t299 = extract<63:56>(v2056)
  t300 = extract<55:48>(v2056)
  t301 = extract<47:40>(v2056)
  t302 = extract<39:32>(v2056)
  t303 = extract<31:24>(v2056)
  t304 = extract<23:16>(v2056)
  t305 = extract<15:8>(v2056)
  t306 = extract<63:56>(v2051)
  t307 = extract<55:48>(v2051)
  t308 = extract<47:40>(v2051)
  t309 = extract<39:32>(v2051)
  t310 = extract<31:24>(v2051)
  t311 = extract<23:16>(v2051)
  t312 = extract<15:8>(v2051)
  t313 = extract<63:56>(v2053)
  t314 = extract<55:48>(v2053)
  t315 = extract<47:40>(v2053)
  t316 = extract<39:32>(v2053)
  t317 = extract<31:24>(v2053)
  t318 = extract<23:16>(v2053)
  t319 = extract<15:8>(v2053)
  t320 = extract<63:56>(v2055)
  t321 = extract<55:48>(v2055)
  t322 = extract<47:40>(v2055)
  t323 = extract<39:32>(v2055)
  t324 = extract<31:24>(v2055)
  t325 = extract<23:16>(v2055)
  t326 = extract<15:8>(v2055)
  t327 = extract<63:56>(v2057)
  t328 = extract<55:48>(v2057)
  t329 = extract<47:40>(v2057)
  t330 = extract<39:32>(v2057)
  t331 = extract<31:24>(v2057)
  t332 = extract<23:16>(v2057)
  t333 = extract<15:8>(v2057)
  t334 = extract<63:56>(v2403)
  t335 = extract<55:48>(v2403)
  t336 = extract<47:40>(v2403)
  t337 = extract<39:32>(v2403)
  t338 = extract<31:24>(v2403)
  t339 = extract<23:16>(v2403)
  t340 = extract<15:8>(v2403)
  t341 = extract<63:56>(v2059)
  t342 = extract<55:48>(v2059)
  t343 = extract<47:40>(v2059)
  t344 = extract<39:32>(v2059)
  t345 = extract<31:24>(v2059)
  t346 = extract<23:16>(v2059)
  t347 = extract<15:8>(v2059)
  t348 = extract<63:56>(v2049)
  t349 = extract<55:48>(v2049)
  t350 = extract<47:40>(v2049)
  t351 = extract<39:32>(v2049)
  t352 = extract<31:24>(v2049)
  t353 = extract<23:16>(v2049)
  t354 = extract<15:8>(v2049)
  t355 = extract<63:56>(v2864)
  t356 = extract<55:48>(v2864)
  t357 = extract<47:40>(v2864)
  t358 = extract<39:32>(v2864)
  t359 = extract<31:24>(v2864)
  t360 = extract<23:16>(v2864)
  t361 = extract<15:8>(v2864)
  t362 = extract<63:56>(v2860)
  t363 = extract<55:48>(v2860)
  t364 = extract<47:40>(v2860)
  t365 = extract<39:32>(v2860)
  t366 = extract<31:24>(v2860)
  t367 = extract<23:16>(v2860)
  t368 = extract<15:8>(v2860)
  t369 = extract<63:56>(v3018)
  t370 = extract<55:48>(v3018)
  t371 = extract<47:40>(v3018)
  t372 = extract<39:32>(v3018)
  t373 = extract<31:24>(v3018)
  t374 = extract<23:16>(v3018)
  t375 = extract<15:8>(v3018)
  t376 = extract<31:0>(v3139)
  t377 = extract<63:56>(v3178)
  t378 = extract<55:48>(v3178)
  t379 = extract<47:40>(v3178)
  t380 = extract<39:32>(v3178)
  t381 = extract<31:24>(v3139)
  t382 = extract<23:16>(v3139)
  t383 = extract<15:8>(v3139)
  t384 = (v3177 & 0x1fffffff)
  t385 = extract<63:56>(v3238)
  t386 = extract<55:48>(v3238)
  t387 = extract<47:40>(v3238)
  t388 = extract<39:32>(v3238)
  t389 = extract<31:24>(v3237)
  t390 = extract<23:16>(v3237)
  t391 = extract<15:8>(v3237)
  t392 = extract<63:56>(v3260)
  t393 = extract<55:48>(v3260)
  t394 = extract<47:40>(v3260)
  t395 = extract<39:32>(v3260)
  t396 = extract<31:24>(v3260)
  t397 = extract<23:16>(v3260)
  t398 = extract<15:8>(v3260)
  t399 = -(v3193)
  t400 = extract<63:56>(v3139)
  t401 = extract<55:48>(v3139)
  t402 = extract<47:40>(v3139)
  t403 = extract<39:32>(v3139)
  t404 = extract<31:0>(v3430)
  t405 = (v3432 + extract<31:0>(v3311))
  t406 = (v3445 & 0x1fffffff)
  t407 = extract<31:24>(v3456)
  t408 = extract<23:16>(v3456)
  t409 = extract<15:8>(v3456)
  t410 = (v3478 & 0x1fffffff)
  t411 = -(v3487)
  t412 = extract<31:0>((v3311 + v3430))
  t413 = (v3505 & 0x1fffffff)
  t414 = extract<31:0>(v3311)
  t415 = ((((((~(v3305) & ~(v3309)) == 1) ? 0x1 : 0x0) & ((v3513 == 1) ? 0x1 : 0x0)) | (((~(v3497) & ~(v3501)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v3366))
  t416 = zext<?>(v3587)
  t417 = extract<31:0>((v3650 + v3654))
  t418 = extract<63:56>(v3609)
  t419 = extract<55:48>(v3609)
  t420 = extract<47:40>(v3609)
  t421 = extract<39:32>(v3609)
  t422 = extract<31:24>(v3609)
  t423 = extract<23:16>(v3609)
  t424 = extract<15:8>(v3609)
  t425 = extract<63:56>(v3690)
  t426 = extract<55:48>(v3690)
  t427 = extract<47:40>(v3690)
  t428 = extract<39:32>(v3690)
  t429 = extract<31:24>(v3690)
  t430 = extract<23:16>(v3690)
  t431 = extract<15:8>(v3690)
  t432 = extract<63:56>(v3703)
  t433 = extract<55:48>(v3703)
  t434 = extract<47:40>(v3703)
  t435 = extract<39:32>(v3703)
  t436 = extract<31:24>(v3703)
  t437 = extract<23:16>(v3703)
  t438 = extract<15:8>(v3703)
  t439 = (v3656 & 0x1fffffff)
  t440 = (v3237 - v3722)
  t441 = extract<31:0>(v3756)
  t442 = (v3767 + 0xf1a7e7ee)
  t443 = (v3776 + extract<31:0>(v3754))
  t444 = (v3785 + v3758)
  t445 = (0x1fffffff & v3794)
  t446 = (v3456 - v3803)
  t447 = (0xf1a7e7ee + extract<31:0>(v3754))
  t448 = (v3842 & 0x1fffffff)
  t449 = (v3587 + ((((((~(v3748) & ~(v3752)) == 1) ? 0x1 : 0x0) & ((v3856 == 1) ? 0x1 : 0x0)) | (((~(v3834) & ~(v3838)) == 1) ? 0x1 : 0x0)) + 0x27))
  t450 = zext<?>(v3899)
  t451 = (v4167 - v4174)
  t452 = (extract<31:0>(v4186) & extract<31:0>(v4116))
  t453 = extract<63:56>(v4196)
  t454 = extract<55:48>(v4196)
  t455 = extract<47:40>(v4196)
  t456 = extract<39:32>(v4196)
  t457 = extract<31:24>(v4196)
  t458 = extract<23:16>(v4196)
  t459 = extract<15:8>(v4196)
  t460 = extract<63:56>(v4248)
  t461 = extract<55:48>(v4248)
  t462 = extract<47:40>(v4248)
  t463 = extract<39:32>(v4248)
  t464 = extract<31:24>(v4248)
  t465 = extract<23:16>(v4248)
  t466 = extract<15:8>(v4248)
  t467 = extract<63:56>(v4261)
  t468 = extract<55:48>(v4261)
  t469 = extract<47:40>(v4261)
  t470 = extract<39:32>(v4261)
  t471 = extract<31:24>(v4261)
  t472 = extract<23:16>(v4261)
  t473 = extract<15:8>(v4261)
  t474 = extract<63:56>(v4274)
  t475 = extract<55:48>(v4274)
  t476 = extract<47:40>(v4274)
  t477 = extract<39:32>(v4274)
  t478 = extract<31:24>(v4274)
  t479 = extract<23:16>(v4274)
  t480 = extract<15:8>(v4274)
  t481 = extract<63:56>(v4289)
  t482 = extract<55:48>(v4289)
  t483 = extract<47:40>(v4289)
  t484 = extract<39:32>(v4289)
  t485 = extract<31:24>(v4289)
  t486 = extract<23:16>(v4289)
  t487 = extract<15:8>(v4289)
  t488 = extract<63:56>(v4302)
  t489 = extract<55:48>(v4302)
  t490 = extract<47:40>(v4302)
  t491 = extract<39:32>(v4302)
  t492 = extract<31:24>(v4302)
  t493 = extract<23:16>(v4302)
  t494 = extract<15:8>(v4302)
  t495 = extract<63:56>(v4315)
  t496 = extract<55:48>(v4315)
  t497 = extract<47:40>(v4315)
  t498 = extract<39:32>(v4315)
  t499 = extract<31:24>(v4315)
  t500 = extract<23:16>(v4315)
  t501 = extract<15:8>(v4315)
  t502 = extract<63:56>(v4328)
  t503 = extract<55:48>(v4328)
  t504 = extract<47:40>(v4328)
  t505 = extract<39:32>(v4328)
  t506 = extract<31:24>(v4328)
  t507 = extract<23:16>(v4328)
  t508 = extract<15:8>(v4328)
  t509 = extract<63:56>(v4341)
  t510 = extract<55:48>(v4341)
  t511 = extract<47:40>(v4341)
  t512 = extract<39:32>(v4341)
  t513 = extract<31:24>(v4341)
  t514 = extract<23:16>(v4341)
  t515 = extract<15:8>(v4341)
  t516 = extract<63:56>(v4225)
  t517 = extract<55:48>(v4225)
  t518 = extract<47:40>(v4225)
  t519 = extract<39:32>(v4225)
  t520 = extract<31:24>(v4225)
  t521 = extract<23:16>(v4225)
  t522 = extract<15:8>(v4225)
  t523 = extract<63:56>(v6854)
  t524 = extract<55:48>(v6854)
  t525 = extract<47:40>(v6854)
  t526 = extract<39:32>(v6854)
  t527 = extract<31:24>(v6854)
  t528 = extract<23:16>(v6854)
  t529 = extract<15:8>(v6854)
  t530 = extract<63:56>(v6934)
  t531 = extract<55:48>(v6934)
  t532 = extract<47:40>(v6934)
  t533 = extract<39:32>(v6934)
  t534 = extract<31:24>(v6934)
  t535 = extract<23:16>(v6934)
  t536 = extract<15:8>(v6934)
  t537 = extract<63:56>(v7014)
  t538 = extract<55:48>(v7014)
  t539 = extract<47:40>(v7014)
  t540 = extract<39:32>(v7014)
  t541 = extract<31:24>(v7014)
  t542 = extract<23:16>(v7014)
  t543 = extract<15:8>(v7014)
  t544 = extract<63:56>(v7168)
  t545 = extract<55:48>(v7168)
  t546 = extract<47:40>(v7168)
  t547 = extract<39:32>(v7168)
  t548 = extract<31:24>(v7168)
  t549 = extract<23:16>(v7168)
  t550 = extract<15:8>(v7168)
  t551 = (extract<31:0>(v8062) & extract<31:0>(v8053))
  t552 = (v8088 - v8081)
  t553 = ((extract<31:0>(v8106) + extract<31:0>(v8097)) + zext<?>(v8115))
  t554 = (v8088 - v8130)
  t555 = (v8121 - (v8069 + zext<?>(v8139)))
  t556 = extract<63:56>(v8331)
  t557 = extract<55:48>(v8331)
  t558 = extract<47:40>(v8331)
  t559 = extract<39:32>(v8331)
  t560 = extract<31:24>(v8331)
  t561 = extract<23:16>(v8331)
  t562 = extract<15:8>(v8331)
  t563 = extract<63:56>(v8721)
  t564 = extract<55:48>(v8721)
  t565 = extract<47:40>(v8721)
  t566 = extract<39:32>(v8721)
  t567 = extract<31:24>(v8721)
  t568 = extract<23:16>(v8721)
  t569 = extract<15:8>(v8721)
  t570 = extract<31:0>(v8792)
  t571 = (v8776 - v8769)
  t572 = (extract<31:0>(v8792) + zext<?>(v8811))
  t573 = (v8817 - (v8801 + zext<?>(v8835)))
  t574 = extract<63:56>(v9086)
  t575 = extract<55:48>(v9086)
  t576 = extract<47:40>(v9086)
  t577 = extract<39:32>(v9086)
  t578 = extract<31:24>(v9086)
  t579 = extract<23:16>(v9086)
  t580 = extract<15:8>(v9086)
  t581 = extract<63:56>(v8637)
  t582 = extract<55:48>(v8637)
  t583 = extract<47:40>(v8637)
  t584 = extract<39:32>(v8637)
  t585 = extract<31:24>(v8637)
  t586 = extract<23:16>(v8637)
  t587 = extract<15:8>(v8637)
  t588 = extract<63:56>(v9121)
  t589 = extract<55:48>(v9121)
  t590 = extract<47:40>(v9121)
  t591 = extract<39:32>(v9121)
  t592 = extract<31:24>(v9121)
  t593 = extract<23:16>(v9121)
  t594 = extract<15:8>(v9121)
  t595 = extract<63:56>(v8901)
  t596 = extract<55:48>(v8901)
  t597 = extract<47:40>(v8901)
  t598 = extract<39:32>(v8901)
  t599 = extract<31:24>(v8901)
  t600 = extract<23:16>(v8901)
  t601 = extract<15:8>(v8901)
  t602 = ((((v9058 == 0) ? 0x1 : 0x0) | 0x1) & 0xdd)
  t603 = zext<?>(v9172)
  t604 = extract<63:56>(v9200)
  t605 = extract<55:48>(v9200)
  t606 = extract<47:40>(v9200)
  t607 = extract<39:32>(v9200)
  t608 = extract<31:24>(v9200)
  t609 = extract<23:16>(v9200)
  t610 = extract<15:8>(v9200)
  t611 = extract<63:56>(v9300)
  t612 = extract<55:48>(v9300)
  t613 = extract<47:40>(v9300)
  t614 = extract<39:32>(v9300)
  t615 = extract<31:24>(v9300)
  t616 = extract<23:16>(v9300)
  t617 = extract<15:8>(v9300)
  t618 = extract<63:56>(v9335)
  t619 = extract<55:48>(v9335)
  t620 = extract<47:40>(v9335)
  t621 = extract<39:32>(v9335)
  t622 = extract<31:24>(v9335)
  t623 = extract<23:16>(v9335)
  t624 = extract<15:8>(v9335)
  t625 = extract<63:56>(v9370)
  t626 = extract<55:48>(v9370)
  t627 = extract<47:40>(v9370)
  t628 = extract<39:32>(v9370)
  t629 = extract<31:24>(v9370)
  t630 = extract<23:16>(v9370)
  t631 = extract<15:8>(v9370)
  t632 = extract<63:56>(v9927)
  t633 = extract<55:48>(v9927)
  t634 = extract<47:40>(v9927)
  t635 = extract<39:32>(v9927)
  t636 = extract<31:24>(v9927)
  t637 = extract<23:16>(v9927)
  t638 = extract<15:8>(v9927)
  t639 = extract<63:56>(v9935)
  t640 = extract<55:48>(v9935)
  t641 = extract<47:40>(v9935)
  t642 = extract<39:32>(v9935)
  t643 = extract<31:24>(v9935)
  t644 = extract<23:16>(v9935)
  t645 = extract<15:8>(v9935)
  t646 = extract<63:56>(v9967)
  t647 = extract<55:48>(v9967)
  t648 = extract<47:40>(v9967)
  t649 = extract<39:32>(v9967)
  t650 = extract<31:24>(v9967)
  t651 = extract<23:16>(v9967)
  t652 = extract<15:8>(v9967)
  t653 = extract<63:56>(v9965)
  t654 = extract<55:48>(v9965)
  t655 = extract<47:40>(v9965)
  t656 = extract<39:32>(v9965)
  t657 = extract<31:24>(v9965)
  t658 = extract<23:16>(v9965)
  t659 = extract<15:8>(v9965)
  t660 = extract<7:0>(v10113)
  t661 = (0x2 * extract<7:0>(v10113))
  t662 = (0x3 * extract<7:0>(v10113))
  t663 = (0x4 * extract<7:0>(v10113))
  t664 = (0x5 * extract<7:0>(v10113))
  t665 = (0x6 * extract<7:0>(v10113))
  t666 = (0x7 * extract<7:0>(v10113))
  t667 = (0x8 * extract<7:0>(v10113))
  t668 = (0x9 * extract<7:0>(v10113))
  t669 = (0xa * extract<7:0>(v10113))
  t670 = (0xb * extract<7:0>(v10113))
  t671 = (0xc * extract<7:0>(v10113))
  t672 = (0xd * extract<7:0>(v10113))
  t673 = (0xe * extract<7:0>(v10113))
  t674 = (0xf * extract<7:0>(v10113))
  t675 = (0x10 * extract<7:0>(v10113))
  t676 = (0x11 * extract<7:0>(v10113))
  t677 = (0x12 * extract<7:0>(v10113))
  t678 = (0x13 * extract<7:0>(v10113))
  t679 = (0x14 * extract<7:0>(v10113))
  t680 = (0x15 * extract<7:0>(v10113))
  t681 = (0x16 * extract<7:0>(v10113))
  t682 = (0x17 * extract<7:0>(v10113))
  t683 = (0x18 * extract<7:0>(v10113))
  t684 = (0x19 * extract<7:0>(v10113))
  t685 = (0x1a * extract<7:0>(v10113))
  t686 = (0x1b * extract<7:0>(v10113))
  t687 = (0x1c * extract<7:0>(v10113))
  t688 = (0x1d * extract<7:0>(v10113))
  t689 = (0x1e * extract<7:0>(v10113))
  t690 = (0x1f * extract<7:0>(v10113))
  t691 = (0x20 * extract<7:0>(v10113))
  t692 = (0x21 * extract<7:0>(v10113))
  t693 = (0x22 * extract<7:0>(v10113))
  t694 = (0x23 * extract<7:0>(v10113))
  t695 = (0x24 * extract<7:0>(v10113))
  t696 = (0x25 * extract<7:0>(v10113))
  t697 = (0x26 * extract<7:0>(v10113))
  t698 = (0x27 * extract<7:0>(v10113))
  t699 = (0x28 * extract<7:0>(v10113))
  t700 = (0x29 * extract<7:0>(v10113))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1421f6b26: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140fa1244: mov rbp, rsp
    rbp = v2770;

    // 0x140fa1253: mov rdi, qword ptr [r12 + 0x198]
    rdi = v2731;

    // 0x140fa1293: mov r10, qword ptr [r12 + 0x50]
    r10 = v2054;

    // 0x140fa129f: sub rcx, r10
    rcx = t1;

    // 0x140fa12ad: mov rax, rcx
    rax = v2864;

    // 0x140fa12b0: sub rax, r9
    rax = t2;

    // 0x140fa12bd: add rcx, rax
    rcx = t3;

    // 0x140fa12d6: mov r8, rdx
    r8 = v2935;

    // 0x140fa12ed: sub rax, rcx
    rax = v2959;

    // 0x140fa12fd: mov rdi, qword ptr [r12 + 0xf0]
    rdi = v2406;

    // 0x140fa1310: add r9, r10
    r9 = t4;

    // 0x140fa1313: add r9, rcx
    r9 = v3002;

    // 0x140fa1316: add r9, rdx
    r9 = v3010;

    // 0x140fa131d: mov rax, rdi
    rax = v2985;

    // 0x140fa1328: mov r13, rsi
    r13 = v2792;

    // 0x140fa133a: add r13, rax
    r13 = v3046;

    // 0x140fa1347: mov rax, rdi
    rax = v2985;

    // 0x140fa1353: mov rcx, rdx
    rcx = v3101;

    // 0x140fa1356: mov r11, r13
    r11 = v3074;

    // 0x140fa1361: add r11, rax
    r11 = v3100;

    // 0x140fa1367: mov rcx, qword ptr [r12 + 0x100]
    rcx = v2055;

    // 0x140fa136f: mov rax, rcx
    rax = v3139;

    // 0x140fa1372: shr rax, 0x1c
    rax = t5;

    // 0x140fa1376: mov r15, r11
    r15 = v3123;

    // 0x140fa138a: lea esi, [r11 + rcx]
    rsi = t6;

    // 0x140fa1392: mov edx, esi
    rdx = t6;

    // 0x140fa1394: and edx, ebx
    rdx = t7;

    // 0x140fa13a3: sub esi, r9d
    rsi = t6;

    // 0x140fa13a6: and esi, ebx
    rsi = t8;

    // 0x140fa13a8: mov rdi, rsi
    rdi = v3238;

    // 0x140fa13af: mov rsi, rcx
    rsi = v3139;

    // 0x140fa13b2: shr rsi, 0x1d
    rsi = t9;

    // 0x140fa13ba: mov r10, r11
    r10 = v3123;

    // 0x140fa13cc: seta r12b
    r12 = t10;

    // 0x140fa13dd: mov rdx, r11
    rdx = v3123;

    // 0x140fa13ee: mov rax, rcx
    rax = v3139;

    // 0x140fa13f1: shr rax, 0x3a
    rax = t11;

    // 0x140fa13f5: add dl, al
    rdx = t12;

    // 0x140fa13f7: mov rax, rcx
    rax = v3139;

    // 0x140fa13fa: shr rax, 0x39
    rax = t13;

    // 0x140fa1405: sub dl, al
    rdx = t12;

    // 0x140fa140f: mov rax, qword ptr [rbp - 0x18]
    rax = v3260;

    // 0x140fa1413: lea ecx, [r10 + rax]
    rcx = t14;

    // 0x140fa1417: mov r13d, ecx
    r13 = t14;

    // 0x140fa141a: sub r13d, r15d
    r13 = t14;

    // 0x140fa141d: add r13d, r12d
    r13 = t15;

    // 0x140fa1420: mov edi, r13d
    rdi = t15;

    // 0x140fa1423: and edi, ebx
    rdi = t16;

    // 0x140fa1428: shl r13, 0x1d
    r13 = t17;

    // 0x140fa142c: add ecx, r12d
    rcx = t18;

    // 0x140fa142f: and ecx, ebx
    rcx = t19;

    // 0x140fa1434: seta r14b
    r14 = t20;

    // 0x140fa1438: lea r11d, [r12 + rax]
    r11 = t21;

    // 0x140fa1443: sete r11b
    r11 = t22;

    // 0x140fa1447: mov eax, r12d
    rax = t23;

    // 0x140fa144a: and al, r11b
    rax = t24;

    // 0x140fa144d: or al, r14b
    rax = t25;

    // 0x140fa1450: add al, dl
    rax = t26;

    // 0x140fa1454: seta cl
    rcx = t27;

    // 0x140fa1466: sub al, r8b
    rax = t26;

    // 0x140fa1469: mov rdi, qword ptr [rbp - 0x38]
    rdi = v3238;

    // 0x140fa146d: lea rdx, [rdi + r13]
    rdx = t28;

    // 0x140fa1471: movzx r8d, al
    r8 = t29;

    // 0x140fa1475: mov rax, r8
    rax = v3589;

    // 0x140fa1478: shl rax, 0x3a
    rax = t30;

    // 0x140fa1486: and rdx, rcx
    rdx = t31;

    // 0x140fa1489: or rdx, rax
    rdx = t32;

    // 0x140fa14a7: mov rsi, qword ptr [rbp - 0x80]
    rsi = v2673;

    // 0x140fa14ab: mov rcx, qword ptr [rsi + 0xc0]
    rcx = v2390;

    // 0x140fa14bd: mov rcx, qword ptr [rbp - 0x10]
    rcx = v3178;

    // 0x140fa14c1: lea r13d, [rax + rcx]
    r13 = t33;

    // 0x140fa14c5: sub r13d, r9d
    r13 = t33;

    // 0x140fa14c8: mov rcx, rdx
    rcx = v3609;

    // 0x140fa14d2: mov r11, qword ptr [rbp - 0xd0]
    r11 = v3139;

    // 0x140fa14d9: sub rdx, r11
    rdx = t34;

    // 0x140fa14dc: mov rsi, qword ptr [rsi + 0x120]
    rsi = v2057;

    // 0x140fa14ea: sub rsi, rcx
    rsi = t35;

    // 0x140fa14f1: and r13d, ebx
    r13 = t36;

    // 0x140fa14f4: mov r9, rax
    r9 = v3650;

    // 0x140fa1501: seta r14b
    r14 = t37;

    // 0x140fa1505: mov rcx, qword ptr [rbp - 0x18]
    rcx = v3260;

    // 0x140fa1509: sub ecx, r15d
    rcx = t38;

    // 0x140fa150c: add r10d, r12d
    r10 = t39;

    // 0x140fa150f: add r10d, r9d
    r10 = t40;

    // 0x140fa1512: add r10d, r14d
    r10 = t41;

    // 0x140fa1515: add r10d, ecx
    r10 = t42;

    // 0x140fa1518: and ebx, r10d
    rbx = t43;

    // 0x140fa151b: shl r10, 0x1d
    r10 = t44;

    // 0x140fa151f: or r13, r10
    r13 = t45;

    // 0x140fa1529: seta cl
    rcx = t46;

    // 0x140fa152c: add r9d, r14d
    r9 = t47;

    // 0x140fa1536: sete bl
    rbx = t48;

    // 0x140fa1539: and r14b, bl
    r14 = t49;

    // 0x140fa153c: or r14b, cl
    r14 = t50;

    // 0x140fa153f: add r14b, al
    r14 = t51;

    // 0x140fa1542: add r8b, r14b
    r8 = t52;

    // 0x140fa154f: and r13, rax
    r13 = t53;

    // 0x140fa1552: movzx eax, r8b
    rax = t54;

    // 0x140fa1556: shl rax, 0x3a
    rax = t55;

    // 0x140fa155a: or r13, rax
    r13 = t56;

    // 0x140fa1567: mov rdi, r13
    rdi = v3910;

    // 0x140fa156a: xor rdi, rax
    rdi = t57;

    // 0x140fa156d: imul rdi, rax
    rdi = t58;

    // 0x140fa1571: mov rcx, rdi
    rcx = v3928;

    // 0x140fa1574: shr rcx, 0x3c
    rcx = t59;

    // 0x140fa1578: mov rsi, rdi
    rsi = v3928;

    // 0x140fa157b: shr rsi, 0x20
    rsi = t60;

    // 0x140fa157f: shr rsi, cl
    rsi = t61;

    // 0x140fa1582: xor rsi, rdi
    rsi = t62;

    // 0x140fa1585: imul rsi, rax
    rsi = t63;

    // 0x140fa1593: mov r8, r13
    r8 = v3910;

    // 0x140fa1596: xor r8, rdi
    r8 = t64;

    // 0x140fa1599: imul r8, rdi
    r8 = t65;

    // 0x140fa159d: mov rcx, r8
    rcx = v3979;

    // 0x140fa15a0: shr rcx, 0x3c
    rcx = t66;

    // 0x140fa15a4: mov rax, r8
    rax = v3979;

    // 0x140fa15a7: shr rax, 0x20
    rax = t67;

    // 0x140fa15ab: shr rax, cl
    rax = t68;

    // 0x140fa15ae: xor rax, r8
    rax = t69;

    // 0x140fa15b1: imul rax, rdi
    rax = t70;

    // 0x140fa15b5: xor rsi, rax
    rsi = t71;

    // 0x140fa15c2: xor rdi, rsi
    rdi = t72;

    // 0x140fa15cf: mov r8, r13
    r8 = v3910;

    // 0x140fa15d2: xor r8, rsi
    r8 = t73;

    // 0x140fa15d5: imul r8, rsi
    r8 = t74;

    // 0x140fa15d9: mov rcx, r8
    rcx = v4046;

    // 0x140fa15dc: shr rcx, 0x3c
    rcx = t75;

    // 0x140fa15e0: mov r9, r8
    r9 = v4046;

    // 0x140fa15e3: shr r9, 0x20
    r9 = t76;

    // 0x140fa15e7: shr r9, cl
    r9 = t77;

    // 0x140fa15ea: xor r9, r8
    r9 = t78;

    // 0x140fa15ed: imul r9, rsi
    r9 = t79;

    // 0x140fa15f1: xor r9, rax
    r9 = t80;

    // 0x140fa15fe: xor rcx, r9
    rcx = t81;

    // 0x140fa1603: or rcx, rdi
    rcx = t82;

    // 0x140fa1606: sete sil
    rsi = t83;

    // 0x140fa1614: xor r13, rdi
    r13 = t84;

    // 0x140fa1617: imul r13, rdi
    r13 = t85;

    // 0x140fa161b: mov rcx, r13
    rcx = v4127;

    // 0x140fa161e: shr rcx, 0x3c
    rcx = t86;

    // 0x140fa1622: mov r8, r13
    r8 = v4127;

    // 0x140fa1625: shr r8, 0x20
    r8 = t87;

    // 0x140fa1629: shr r8, cl
    r8 = t88;

    // 0x140fa162c: xor r8, r13
    r8 = t89;

    // 0x140fa162f: imul r8, rdi
    r8 = t90;

    // 0x140fa1633: xor r8, rax
    r8 = t91;

    // 0x140fa1648: sete al
    rax = t92;

    // 0x140fa164b: and eax, esi
    rax = t93;

    // 0x140fa164d: imul rax, qword ptr [rbp - 0x10]
    rax = t94;

    // 0x140fa1659: add rdx, rax
    rdx = t95;

    // 0x140fa165c: mov rbx, qword ptr [rbp - 0x20]
    rbx = v2935;

    // 0x140fa1664: add rdx, r11
    rdx = v3680;

    // 0x140fa1667: mov rax, qword ptr [rbp - 0x80]
    rax = v2673;

    // 0x140fa166b: mov rcx, qword ptr [rax]
    rcx = v2710;

    // 0x140fa1675: mov rcx, qword ptr [rax + 8]
    rcx = v2048;

    // 0x140fa167d: mov rcx, qword ptr [rax + 0x30]
    rcx = v2050;

    // 0x140fa1685: mov rcx, qword ptr [rax + 0x88]
    rcx = v2058;

    // 0x140fa1690: mov r13, qword ptr [rax + 0xa8]
    r13 = v2315;

    // 0x140fa1697: mov rcx, qword ptr [rax + 0xe8]
    rcx = v2051;

    // 0x140fa16a5: mov rcx, qword ptr [rax + 0xf8]
    rcx = v2053;

    // 0x140fa16b3: mov rsi, qword ptr [rax + 0x150]
    rsi = v2403;

    // 0x140fa16c1: mov rcx, qword ptr [rax + 0x158]
    rcx = v2059;

    // 0x140fa16cf: mov rcx, qword ptr [rax + 0x170]
    rcx = v2049;

    // 0x140fa16e7: mov rcx, qword ptr [rbp - 0x40]
    rcx = v3018;

    // 0x140fa16f9: mov r15, qword ptr [rbp - 0x78]
    r15 = v2794;

    // 0x140fa1700: mov r10, qword ptr [rbp - 0x48]
    r10 = v2864;

    // 0x140fa1704: mov rax, r10
    rax = v4380;

    // 0x140fa1707: sub rax, rcx
    rax = t96;

    // 0x140fa1714: add rdx, rax
    rdx = t97;

    // 0x140fa1717: mov r12, qword ptr [rbp - 0x28]
    r12 = v2847;

    // 0x140fa171f: mov rax, rsi
    rax = v4315;

    // 0x140fa1722: mov r9, qword ptr [rbp - 0xa8]
    r9 = v2860;

    // 0x140fa1729: sub rax, r9
    rax = t98;

    // 0x140fa1739: add rsi, rax
    rsi = t99;

    // 0x140fa173c: sub rsi, rcx
    rsi = t100;

    // 0x140fa173f: sub rsi, rdx
    rsi = v4437;

    // 0x140fa174c: add rdi, rsi
    rdi = t101;

    // 0x140fa174f: add rcx, r9
    rcx = t102;

    // 0x140fa1752: add rcx, rdx
    rcx = v4463;

    // 0x140fa1755: mov r8, rbx
    r8 = v4219;

    // 0x140fa175c: add rcx, rdi
    rcx = v4471;

    // 0x140fa1790: mov r14, qword ptr [rbp - 0xb0]
    r14 = v3637;

    // 0x140fa17ab: add rsi, rdi
    rsi = v4552;

    // 0x140fa17c9: mov rsi, r10
    rsi = v4380;

    // 0x140fa17cc: sub rsi, rcx
    rsi = t103;

    // 0x140fa17d9: add rdx, rsi
    rdx = t104;

    // 0x140fa1807: add rdx, rcx
    rdx = v4587;

    // 0x140fa1824: lea rsi, [r9 + rdx]
    rsi = t105;

    // 0x140fa1828: mov rdi, r13
    rdi = v4287;

    // 0x140fa182b: sub rdi, rsi
    rdi = t106;

    // 0x140fa182e: add rcx, rdi
    rcx = t107;

    // 0x140fa1831: sub rax, rdx
    rax = t108;

    // 0x140fa1841: add rax, rdx
    rax = t109;

    // 0x140fa1848: sub rax, rcx
    rax = v4717;

    // 0x140fa1855: add rdx, rax
    rdx = t110;

    // 0x140fa1858: add rcx, rsi
    rcx = v4680;

    // 0x140fa185f: add rcx, rdx
    rcx = v4747;

    // 0x140fa1887: mov r9, r14
    r9 = v4540;

    // 0x140fa18b5: sub rax, rdx
    rax = v4842;

    // 0x140fa18dd: add rdx, rax
    rdx = v4874;

    // 0x140fa18e0: add rdx, rsi
    rdx = v4893;

    // 0x140fa1905: mov r10, rax
    r10 = v4931;

    // 0x140fa190b: mov rcx, r10
    rcx = v4935;

    // 0x140fa1923: mov r14, r8
    r14 = v4479;

    // 0x140fa1929: imul rsi, rcx
    rsi = v4955;

    // 0x140fa1955: mov rsi, r10
    rsi = v4935;

    // 0x140fa1968: imul rdi, rcx
    rdi = v5032;

    // 0x140fa1994: mov rsi, r10
    rsi = v4935;

    // 0x140fa19a7: imul rdi, rcx
    rdi = v5096;

    // 0x140fa19d3: mov rsi, r10
    rsi = v4935;

    // 0x140fa19e6: imul rdi, rcx
    rdi = v5160;

    // 0x140fa1a12: mov rsi, r10
    rsi = v4935;

    // 0x140fa1a25: imul rdi, rcx
    rdi = v5224;

    // 0x140fa1a4e: mov rsi, r10
    rsi = v4935;

    // 0x140fa1a61: imul rdi, rcx
    rdi = v5288;

    // 0x140fa1a90: mov rcx, rax
    rcx = v5340;

    // 0x140fa1aa3: mov rdi, rsi
    rdi = v5360;

    // 0x140fa1ab7: mov rcx, r13
    rcx = v4287;

    // 0x140fa1ac1: mov rbx, r9
    rbx = v4798;

    // 0x140fa1aca: sub r8, rdi
    r8 = v5414;

    // 0x140fa1ada: sub rsi, rdi
    rsi = v5360;

    // 0x140fa1ae0: add rdx, rdi
    rdx = v5448;

    // 0x140fa1ae7: sub rsi, r9
    rsi = v5440;

    // 0x140fa1aea: add rdx, r9
    rdx = v5456;

    // 0x140fa1af1: add rdx, rsi
    rdx = v5476;

    // 0x140fa1b36: mov rcx, rsi
    rcx = v5530;

    // 0x140fa1b40: sub rdi, rcx
    rdi = v5561;

    // 0x140fa1b50: sub rsi, rcx
    rsi = v5530;

    // 0x140fa1b56: add rdx, rcx
    rdx = v5595;

    // 0x140fa1b5d: sub rsi, r8
    rsi = v5587;

    // 0x140fa1b60: add rdx, r8
    rdx = v5603;

    // 0x140fa1b67: add rdx, rsi
    rdx = v5623;

    // 0x140fa1ba6: add rax, rcx
    rax = v5649;

    // 0x140fa1bac: mov rdx, rax
    rdx = v5687;

    // 0x140fa1bd0: sub rax, rcx
    rax = v5728;

    // 0x140fa1be3: add rdx, rcx
    rdx = v5754;

    // 0x140fa1bea: add rdx, rsi
    rdx = v5762;

    // 0x140fa1c2f: sub rcx, rsi
    rcx = v5842;

    // 0x140fa1c42: add rax, rsi
    rax = v5868;

    // 0x140fa1c56: add rcx, rdi
    rcx = v5886;

    // 0x140fa1c67: mov rbx, r8
    rbx = v5645;

    // 0x140fa1c6a: mov rdi, r8
    rdi = v5645;

    // 0x140fa1c6d: xor rdi, rax
    rdi = v5917;

    // 0x140fa1c74: mov rcx, rdi
    rcx = v5930;

    // 0x140fa1c7b: mov rsi, rdi
    rsi = v5930;

    // 0x140fa1c8f: mov r9, rbx
    r9 = v5919;

    // 0x140fa1c92: mov r14, rbx
    r14 = v5919;

    // 0x140fa1c95: xor r9, r8
    r9 = v5959;

    // 0x140fa1c9c: mov rcx, r9
    rcx = v5972;

    // 0x140fa1ca3: mov rbx, r9
    rbx = v5972;

    // 0x140fa1cd5: mov r8, r14
    r8 = v5963;

    // 0x140fa1cd8: xor r8, rdi
    r8 = v6040;

    // 0x140fa1cdf: mov rcx, r8
    rcx = v6051;

    // 0x140fa1ce6: mov r9, r8
    r9 = v6051;

    // 0x140fa1d11: mov r9, r14
    r9 = v5963;

    // 0x140fa1d1b: xor r9, rdi
    r9 = v6107;

    // 0x140fa1d22: mov rcx, r9
    rcx = v6129;

    // 0x140fa1d29: mov rbx, r9
    rbx = v6129;

    // 0x140fa1d5d: mov r9, r14
    r9 = v5963;

    // 0x140fa1d60: xor r9, r8
    r9 = v6201;

    // 0x140fa1d67: mov rcx, r9
    rcx = v6212;

    // 0x140fa1d6e: mov rbx, r9
    rbx = v6212;

    // 0x140fa1d95: mov rbx, rsi
    rbx = v6276;

    // 0x140fa1da2: mov r10, qword ptr [rbp - 0x18]
    r10 = v4274;

    // 0x140fa1da6: mov r9, r10
    r9 = v6282;

    // 0x140fa1da9: xor r9, r8
    r9 = t111;

    // 0x140fa1dac: imul r9, r8
    r9 = t112;

    // 0x140fa1db0: mov rcx, r9
    rcx = v6293;

    // 0x140fa1db3: shr rcx, 0x3c
    rcx = t113;

    // 0x140fa1db7: mov rsi, r9
    rsi = v6293;

    // 0x140fa1dba: shr rsi, 0x20
    rsi = t114;

    // 0x140fa1dbe: shr rsi, cl
    rsi = t115;

    // 0x140fa1dc3: mov rdx, rbx
    rdx = v6322;

    // 0x140fa1dca: xor rsi, r9
    rsi = t116;

    // 0x140fa1dcd: imul rsi, r8
    rsi = t117;

    // 0x140fa1ddb: mov r8, r10
    r8 = v6282;

    // 0x140fa1dde: xor r8, rdi
    r8 = t118;

    // 0x140fa1de1: imul r8, rdi
    r8 = t119;

    // 0x140fa1de5: mov rcx, r8
    rcx = v6364;

    // 0x140fa1de8: shr rcx, 0x3c
    rcx = t120;

    // 0x140fa1dec: mov r9, r8
    r9 = v6364;

    // 0x140fa1def: shr r9, 0x20
    r9 = t121;

    // 0x140fa1df3: shr r9, cl
    r9 = t122;

    // 0x140fa1df6: xor r9, r8
    r9 = t123;

    // 0x140fa1df9: imul r9, rdi
    r9 = t124;

    // 0x140fa1dfd: xor r9, rsi
    r9 = t125;

    // 0x140fa1e0a: xor rdi, r9
    rdi = t126;

    // 0x140fa1e17: mov rbx, r10
    rbx = v6282;

    // 0x140fa1e1a: xor rbx, r9
    rbx = t127;

    // 0x140fa1e1d: imul rbx, r9
    rbx = t128;

    // 0x140fa1e21: mov rcx, rbx
    rcx = v6431;

    // 0x140fa1e24: shr rcx, 0x3c
    rcx = t129;

    // 0x140fa1e28: mov r8, rbx
    r8 = v6431;

    // 0x140fa1e2b: shr r8, 0x20
    r8 = t130;

    // 0x140fa1e2f: shr r8, cl
    r8 = t131;

    // 0x140fa1e32: xor r8, rbx
    r8 = t132;

    // 0x140fa1e35: imul r8, r9
    r8 = t133;

    // 0x140fa1e39: xor r8, rsi
    r8 = t134;

    // 0x140fa1e46: mov rbx, r10
    rbx = v6282;

    // 0x140fa1e49: xor rbx, r9
    rbx = t135;

    // 0x140fa1e4c: imul rbx, r9
    rbx = t136;

    // 0x140fa1e50: mov rcx, rbx
    rcx = v6489;

    // 0x140fa1e53: shr rcx, 0x3c
    rcx = t137;

    // 0x140fa1e57: mov r14, rbx
    r14 = v6489;

    // 0x140fa1e5a: shr r14, 0x20
    r14 = t138;

    // 0x140fa1e5e: shr r14, cl
    r14 = t139;

    // 0x140fa1e6b: xor rcx, r8
    rcx = t140;

    // 0x140fa1e6e: or rcx, rdi
    rcx = t141;

    // 0x140fa1e71: xor r14, rbx
    r14 = t142;

    // 0x140fa1e74: imul r14, r9
    r14 = t143;

    // 0x140fa1e78: xor r14, rsi
    r14 = t144;

    // 0x140fa1e85: xor r8, r14
    r8 = t145;

    // 0x140fa1e8c: mov rdi, r15
    rdi = v4371;

    // 0x140fa1e99: mov r9, r12
    r9 = v4402;

    // 0x140fa1ead: sub rdi, rax
    rdi = v6602;

    // 0x140fa1eb4: or r8, rcx
    r8 = t146;

    // 0x140fa1ebc: sete cl
    rcx = t147;

    // 0x140fa1ec2: mov r14, rcx
    r14 = v6627;

    // 0x140fa1ed3: mov r9, r10
    r9 = v6282;

    // 0x140fa1ed6: xor r9, r8
    r9 = t148;

    // 0x140fa1ed9: imul r9, r8
    r9 = t149;

    // 0x140fa1edd: mov rcx, r9
    rcx = v6658;

    // 0x140fa1ee0: shr rcx, 0x3c
    rcx = t150;

    // 0x140fa1ee4: mov rbx, r9
    rbx = v6658;

    // 0x140fa1ee7: shr rbx, 0x20
    rbx = t151;

    // 0x140fa1eeb: shr rbx, cl
    rbx = t152;

    // 0x140fa1eee: xor rbx, r9
    rbx = t153;

    // 0x140fa1ef1: imul rbx, r8
    rbx = t154;

    // 0x140fa1ef5: xor rbx, rsi
    rbx = t155;

    // 0x140fa1ef8: add rdi, rax
    rdi = v6561;

    // 0x140fa1efb: sub rbx, rdi
    rbx = v6698;

    // 0x140fa1f08: add r13, rbx
    r13 = t156;

    // 0x140fa1f0f: add r13, rdi
    r13 = v6705;

    // 0x140fa1f1c: mov r9, r10
    r9 = v6282;

    // 0x140fa1f1f: xor r9, r8
    r9 = t157;

    // 0x140fa1f22: imul r9, r8
    r9 = t158;

    // 0x140fa1f26: mov rcx, r9
    rcx = v6754;

    // 0x140fa1f29: shr rcx, 0x3c
    rcx = t159;

    // 0x140fa1f2d: mov rdi, r9
    rdi = v6754;

    // 0x140fa1f30: shr rdi, 0x20
    rdi = t160;

    // 0x140fa1f34: shr rdi, cl
    rdi = t161;

    // 0x140fa1f41: mov r14, r10
    r14 = v6282;

    // 0x140fa1f44: xor r14, rbx
    r14 = t162;

    // 0x140fa1f47: imul r14, rbx
    r14 = t163;

    // 0x140fa1f4b: mov rcx, r14
    rcx = v6794;

    // 0x140fa1f4e: shr rcx, 0x3c
    rcx = t164;

    // 0x140fa1f52: mov rsi, r14
    rsi = v6794;

    // 0x140fa1f55: shr rsi, 0x20
    rsi = t165;

    // 0x140fa1f59: shr rsi, cl
    rsi = t166;

    // 0x140fa1f5c: xor rdi, r9
    rdi = t167;

    // 0x140fa1f5f: imul rdi, r8
    rdi = t168;

    // 0x140fa1f63: xor rsi, r14
    rsi = t169;

    // 0x140fa1f66: imul rsi, rbx
    rsi = t170;

    // 0x140fa1f6a: xor rdi, rsi
    rdi = t171;

    // 0x140fa1f77: xor rcx, rdi
    rcx = t172;

    // 0x140fa1f7a: mov rbx, rcx
    rbx = v6854;

    // 0x140fa1f8e: mov r8, r10
    r8 = v6282;

    // 0x140fa1f91: xor r8, rdi
    r8 = t173;

    // 0x140fa1f94: imul r8, rdi
    r8 = t174;

    // 0x140fa1f98: mov rcx, r8
    rcx = v6885;

    // 0x140fa1f9b: shr rcx, 0x3c
    rcx = t175;

    // 0x140fa1f9f: mov r9, r8
    r9 = v6885;

    // 0x140fa1fa2: shr r9, 0x20
    r9 = t176;

    // 0x140fa1fa6: shr r9, cl
    r9 = t177;

    // 0x140fa1fa9: xor r9, r8
    r9 = t178;

    // 0x140fa1fac: imul r9, rdi
    r9 = t179;

    // 0x140fa1fb0: xor r9, rsi
    r9 = t180;

    // 0x140fa1fbd: xor rcx, r9
    rcx = t181;

    // 0x140fa1fc0: mov r14, rcx
    r14 = v6934;

    // 0x140fa1fd4: mov r8, r10
    r8 = v6282;

    // 0x140fa1fd7: xor r8, rdi
    r8 = t182;

    // 0x140fa1fda: imul r8, rdi
    r8 = t183;

    // 0x140fa1fde: mov rcx, r8
    rcx = v6965;

    // 0x140fa1fe1: shr rcx, 0x3c
    rcx = t184;

    // 0x140fa1fe5: mov r9, r8
    r9 = v6965;

    // 0x140fa1fe8: shr r9, 0x20
    r9 = t185;

    // 0x140fa1fec: shr r9, cl
    r9 = t186;

    // 0x140fa1fef: xor r9, r8
    r9 = t187;

    // 0x140fa1ff2: imul r9, rdi
    r9 = t188;

    // 0x140fa1ff6: xor r9, rsi
    r9 = t189;

    // 0x140fa2003: xor rcx, r9
    rcx = t190;

    // 0x140fa2006: mov rax, rcx
    rax = v7014;

    // 0x140fa2020: sub rdi, r13
    rdi = v7043;

    // 0x140fa202e: mov rcx, r14
    rcx = v6941;

    // 0x140fa2031: or rcx, rbx
    rcx = t191;

    // 0x140fa2037: or rcx, rax
    rcx = t192;

    // 0x140fa203a: sete r8b
    r8 = t193;

    // 0x140fa203e: mov rbx, r8
    rbx = v7093;

    // 0x140fa204b: mov r9, r10
    r9 = v6282;

    // 0x140fa204e: xor r9, r8
    r9 = t194;

    // 0x140fa2051: imul r9, r8
    r9 = t195;

    // 0x140fa2055: mov rcx, r9
    rcx = v7108;

    // 0x140fa2058: shr rcx, 0x3c
    rcx = t196;

    // 0x140fa205c: mov r14, r9
    r14 = v7108;

    // 0x140fa205f: shr r14, 0x20
    r14 = t197;

    // 0x140fa2063: shr r14, cl
    r14 = t198;

    // 0x140fa2069: mov rax, rbx
    rax = v7137;

    // 0x140fa2073: xor r14, r9
    r14 = t199;

    // 0x140fa2076: imul r14, r8
    r14 = t200;

    // 0x140fa207a: xor r14, rsi
    r14 = t201;

    // 0x140fa2084: mov r8, r14
    r8 = v7168;

    // 0x140fa2087: sub r8, r13
    r8 = v7186;

    // 0x140fa208a: sub r8, rdi
    r8 = v7188;

    // 0x140fa2097: mov r14, qword ptr [rbp - 0xb8]
    r14 = v2985;

    // 0x140fa209e: mov rbx, r14
    rbx = v7206;

    // 0x140fa20a1: xor rbx, r9
    rbx = v7204;

    // 0x140fa20a8: mov rcx, rbx
    rcx = v7217;

    // 0x140fa20af: mov r11, rbx
    r11 = v7217;

    // 0x140fa20c3: add rsi, r8
    rsi = t202;

    // 0x140fa20d7: mov rbx, r14
    rbx = v7206;

    // 0x140fa20da: xor rbx, r9
    rbx = v7267;

    // 0x140fa20e1: mov rcx, rbx
    rcx = v7278;

    // 0x140fa20e8: mov r8, rbx
    r8 = v7278;

    // 0x140fa2113: mov rbx, r14
    rbx = v7206;

    // 0x140fa2116: mov r12, r14
    r12 = v7206;

    // 0x140fa2119: xor rbx, r11
    rbx = v7334;

    // 0x140fa2120: mov rcx, rbx
    rcx = v7347;

    // 0x140fa2127: mov r14, rbx
    r14 = v7347;

    // 0x140fa214c: mov rax, qword ptr [rbp - 0x20]
    rax = v2935;

    // 0x140fa2156: mov r10, r15
    r10 = v4371;

    // 0x140fa215d: add rbx, r13
    rbx = v6735;

    // 0x140fa216a: sub r14, rbx
    r14 = v7430;

    // 0x140fa218a: mov r11, r12
    r11 = v7338;

    // 0x140fa218d: mov rdx, r12
    rdx = v7338;

    // 0x140fa2190: xor r11, r9
    r11 = v7466;

    // 0x140fa2197: mov rcx, r11
    rcx = v7479;

    // 0x140fa219e: mov r12, r11
    r12 = v7479;

    // 0x140fa21d3: xor rdx, r12
    rdx = v7552;

    // 0x140fa21da: mov rcx, rdx
    rcx = v7561;

    // 0x140fa21e1: mov r11, rdx
    r11 = v7561;

    // 0x140fa2203: sub r11, r13
    r11 = v7610;

    // 0x140fa2206: sub r11, rdi
    r11 = v7628;

    // 0x140fa2209: sub r11, rsi
    r11 = v7636;

    // 0x140fa220c: sub r11, r14
    r11 = v7644;

    // 0x140fa221c: add rbx, qword ptr [rbp - 0xd8]
    rbx = v4235;

    // 0x140fa2223: add rbx, r14
    rbx = v7670;

    // 0x140fa2233: mov r8, rax
    r8 = v7688;

    // 0x140fa2236: mov rdi, r10
    rdi = v7418;

    // 0x140fa2241: mov rax, qword ptr [rbp - 0x98]
    rax = v5498;

    // 0x140fa224f: mov r10, r9
    r10 = v7592;

    // 0x140fa2256: add r8, rsi
    r8 = v7696;

    // 0x140fa226d: mov r9, rdi
    r9 = v7698;

    // 0x140fa2274: mov r13, rcx
    r13 = v7773;

    // 0x140fa2285: mov rsi, qword ptr [rbp - 0x50]
    rsi = v4248;

    // 0x140fa2289: imul rdi, rsi
    rdi = t203;

    // 0x140fa228d: sub rsi, rax
    rsi = v7796;

    // 0x140fa2290: mov rdx, qword ptr [rbp - 0x38]
    rdx = v6322;

    // 0x140fa2294: mov r8, rdx
    r8 = v7810;

    // 0x140fa229b: add rax, r8
    rax = v7814;

    // 0x140fa229e: sub r13, rax
    r13 = v7781;

    // 0x140fa22b3: add r8, r13
    r8 = v7844;

    // 0x140fa22b6: sub rsi, r8
    rsi = v7802;

    // 0x140fa22b9: mov r11, rsi
    r11 = v7856;

    // 0x140fa22c1: mov r12, qword ptr [rbp - 0x88]
    r12 = v7137;

    // 0x140fa22c8: mov rcx, r12
    rcx = v7870;

    // 0x140fa22cb: or rcx, qword ptr [rbp - 0x28]
    rcx = v7053;

    // 0x140fa22d3: sub rdi, rax
    rdi = v7798;

    // 0x140fa22d6: sub rdi, r13
    rdi = v7892;

    // 0x140fa22d9: sub rdi, r11
    rdi = v7900;

    // 0x140fa22e0: mov rbx, qword ptr [rbp - 0xc8]
    rbx = v4315;

    // 0x140fa22e7: sub rbx, rax
    rbx = v7920;

    // 0x140fa22ea: sub rbx, r13
    rbx = v7922;

    // 0x140fa22ed: sub rbx, r11
    rbx = v7930;

    // 0x140fa22f0: sub rbx, rdi
    rbx = v7938;

    // 0x140fa22f3: add rdi, r11
    rdi = v7866;

    // 0x140fa22f6: add r13, rax
    r13 = v7818;

    // 0x140fa22f9: sub rsi, rdi
    rsi = v7856;

    // 0x140fa22fc: add r13, rdi
    r13 = v7954;

    // 0x140fa2304: sub rsi, rbx
    rsi = v7970;

    // 0x140fa2307: add r13, rbx
    r13 = v7986;

    // 0x140fa230e: add r13, rsi
    r13 = v8006;

    // 0x140fa2311: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v4302;

    // 0x140fa2318: mov rax, rcx
    rax = v8018;

    // 0x140fa231b: mov r10, qword ptr [rbp - 0x18]
    r10 = v4274;

    // 0x140fa231f: and rax, r10
    rax = t204;

    // 0x140fa2322: add rax, rax
    rax = t205;

    // 0x140fa2325: lea rsi, [rcx + r10]
    rsi = t206;

    // 0x140fa2329: mov rdi, rsi
    rdi = v8039;

    // 0x140fa232c: sub rsi, rax
    rsi = t207;

    // 0x140fa232f: mov rax, r10
    rax = v8022;

    // 0x140fa2332: shr rax, 0x26
    rax = t208;

    // 0x140fa2336: mov r11, rcx
    r11 = v8018;

    // 0x140fa2339: shr r11, 0x26
    r11 = t209;

    // 0x140fa233d: and r11d, eax
    r11 = t210;

    // 0x140fa234a: mov rbx, rcx
    rbx = v8018;

    // 0x140fa234d: and rbx, r8
    rbx = t211;

    // 0x140fa2350: and rdi, r8
    rdi = t212;

    // 0x140fa2353: mov r14, r10
    r14 = v8022;

    // 0x140fa2356: shr r14, 0x27
    r14 = t213;

    // 0x140fa235a: mov rax, rcx
    rax = v8018;

    // 0x140fa235d: shr rax, 0x27
    rax = t214;

    // 0x140fa2364: adc eax, r14d
    rax = t215;

    // 0x140fa2367: and rsi, r8
    rsi = t216;

    // 0x140fa236d: sbb eax, r11d
    rax = t217;

    // 0x140fa237a: mov r8, qword ptr [rbp - 0x68]
    r8 = v5898;

    // 0x140fa237e: mov rcx, qword ptr [rbp - 0x60]
    rcx = v5774;

    // 0x140fa2386: shl rax, 0x27
    rax = t218;

    // 0x140fa238a: or rax, rsi
    rax = t219;

    // 0x140fa238d: mov r8, qword ptr [rbp - 0x10]
    r8 = v4261;

    // 0x140fa2391: sub r8, rax
    r8 = t220;

    // 0x140fa2394: mov rbx, rdx
    rbx = v7810;

    // 0x140fa239b: mov r14, r8
    r14 = v8187;

    // 0x140fa23a8: mov r11, r9
    r11 = v7771;

    // 0x140fa23ae: sub rsi, rax
    rsi = t221;

    // 0x140fa23b1: sub rsi, rdx
    rsi = v8214;

    // 0x140fa23be: add rdi, rsi
    rdi = t222;

    // 0x140fa23c1: sub r14, rdx
    r14 = v8201;

    // 0x140fa23c4: add rdx, rax
    rdx = v8178;

    // 0x140fa23c7: mov r15, qword ptr [rbp - 0x48]
    r15 = v6584;

    // 0x140fa23cf: add rdx, rdi
    rdx = v8248;

    // 0x140fa23d2: sub r14, rdi
    r14 = v8240;

    // 0x140fa23d5: mov r9, qword ptr [rbp - 0x30]
    r9 = v7440;

    // 0x140fa23d9: mov rdi, qword ptr [rbp - 0x28]
    rdi = v7053;

    // 0x140fa23dd: or rdi, r9
    rdi = v8278;

    // 0x140fa23e0: or rdi, r12
    rdi = v7870;

    // 0x140fa23e7: mov r8, qword ptr [rbp - 0x20]
    r8 = v7592;

    // 0x140fa23eb: mov rsi, r8
    rsi = v8307;

    // 0x140fa23ee: mov rcx, qword ptr [rbp - 0x40]
    rcx = v6627;

    // 0x140fa23f2: or rsi, rcx
    rsi = v8311;

    // 0x140fa23f5: or rsi, rdi
    rsi = v8289;

    // 0x140fa23fc: add r14, rdx
    r14 = v8262;

    // 0x140fa2410: mov r14, qword ptr [rbp - 0xe0]
    r14 = v2792;

    // 0x140fa2427: mov rdx, rcx
    rdx = v8311;

    // 0x140fa242a: mov rsi, rcx
    rsi = v8311;

    // 0x140fa242d: or rdx, r15
    rdx = v8256;

    // 0x140fa2434: or rdx, rbx
    rdx = v8195;

    // 0x140fa243b: mov rbx, rdx
    rbx = v8401;

    // 0x140fa2442: add rdi, rbx
    rdi = v8352;

    // 0x140fa2445: mov rdx, qword ptr [rbp - 0x70]
    rdx = v5254;

    // 0x140fa244f: mov r11, qword ptr [rbp - 0x50]
    r11 = v7874;

    // 0x140fa2457: sub r14, rdx
    r14 = v8371;

    // 0x140fa245a: sub r14, rbx
    r14 = v8457;

    // 0x140fa245d: add rdx, rdi
    rdx = v8425;

    // 0x140fa246d: or r8, r9
    r8 = v8278;

    // 0x140fa2474: mov rbx, r8
    rbx = v8491;

    // 0x140fa2477: add rdi, r14
    rdi = v8483;

    // 0x140fa247a: mov r12, qword ptr [rbp - 0xa8]
    r12 = v2860;

    // 0x140fa2481: mov r8, qword ptr [rbp - 0x58]
    r8 = v7773;

    // 0x140fa2485: sub r12, r8
    r12 = t223;

    // 0x140fa2492: add r12, rcx
    r12 = t224;

    // 0x140fa24a5: or r14, rsi
    r14 = v8545;

    // 0x140fa24a8: imul r14, r12
    r14 = v8526;

    // 0x140fa24ac: add r8, r14
    r8 = t225;

    // 0x140fa24af: mov rdx, qword ptr [rbp - 0x98]
    rdx = v5498;

    // 0x140fa24b6: mov r15, rdx
    r15 = v8571;

    // 0x140fa24b9: sub r15, r8
    r15 = t226;

    // 0x140fa24bc: mov rsi, r8
    rsi = v8563;

    // 0x140fa24bf: add r15, rcx
    r15 = t227;

    // 0x140fa24c2: sub r12, r14
    r12 = t228;

    // 0x140fa24c5: mov r8, r11
    r8 = v8451;

    // 0x140fa24cc: sub r12, r15
    r12 = v8593;

    // 0x140fa24cf: add r15, rsi
    r15 = v8583;

    // 0x140fa24dc: add r15, rcx
    r15 = t229;

    // 0x140fa24e3: add r15, r12
    r15 = v8625;

    // 0x140fa24e6: mov rsi, r10
    rsi = v8022;

    // 0x140fa24e9: sub rsi, rax
    rsi = t230;

    // 0x140fa24ec: mov r9, qword ptr [rbp - 0x60]
    r9 = v8401;

    // 0x140fa24f0: mov rcx, r9
    rcx = v8655;

    // 0x140fa24f7: mov r11, qword ptr [rbp - 0x118]
    r11 = v5190;

    // 0x140fa24fe: sub r11, rax
    r11 = t231;

    // 0x140fa2501: add rax, rcx
    rax = v8178;

    // 0x140fa2504: sub r11, rcx
    r11 = v8665;

    // 0x140fa2507: sub rsi, rcx
    rsi = v8647;

    // 0x140fa250e: add rax, r11
    rax = v8673;

    // 0x140fa2511: sub rsi, r11
    rsi = v8689;

    // 0x140fa2518: add rsi, rax
    rsi = v8701;

    // 0x140fa251f: mov rax, rdx
    rax = v8571;

    // 0x140fa2522: mov r14, rdx
    r14 = v8571;

    // 0x140fa2525: mov r10, qword ptr [rbp - 0xc0]
    r10 = v4328;

    // 0x140fa252c: or r14, r10
    r14 = v8744;

    // 0x140fa252f: lea rcx, [rdx + r10]
    rcx = v8744;

    // 0x140fa2533: mov r11, rcx
    r11 = v8753;

    // 0x140fa2539: mov rdx, r10
    rdx = v8744;

    // 0x140fa2546: and rdx, rsi
    rdx = t232;

    // 0x140fa2549: and r11, rsi
    r11 = t233;

    // 0x140fa2550: mov r14, r10
    r14 = v8744;

    // 0x140fa2553: shr r14, 0x27
    r14 = t234;

    // 0x140fa255a: or r12d, r14d
    r12 = t235;

    // 0x140fa2560: adc eax, r14d
    rax = t236;

    // 0x140fa2569: sbb eax, r12d
    rax = t237;

    // 0x140fa256c: shl rax, 0x27
    rax = t238;

    // 0x140fa2570: or rax, rcx
    rax = v8850;

    // 0x140fa2573: mov r10, qword ptr [rbp - 0x68]
    r10 = v8383;

    // 0x140fa2577: or r10, qword ptr [rbp - 0x28]
    r10 = v8289;

    // 0x140fa257b: mov r14, qword ptr [rbp - 0x160]
    r14 = v4289;

    // 0x140fa2582: sub r14, rax
    r14 = t239;

    // 0x140fa2585: or r10, qword ptr [rbp - 0x20]
    r10 = v7592;

    // 0x140fa2589: or r10, qword ptr [rbp - 0x38]
    r10 = v6322;

    // 0x140fa2591: add r14, rax
    r14 = v8857;

    // 0x140fa25a5: mov r11, qword ptr [rbp - 0xb8]
    r11 = v2985;

    // 0x140fa25ac: lea rax, [rcx + r11]
    rax = v8911;

    // 0x140fa25c2: add rsi, rcx
    rsi = v8911;

    // 0x140fa25c5: mov r11, qword ptr [rbp - 0x148]
    r11 = v4769;

    // 0x140fa25cc: add r11, rax
    r11 = v8941;

    // 0x140fa25cf: mov rcx, qword ptr [rbp - 0x158]
    rcx = v4504;

    // 0x140fa25d9: sub rsi, rax
    rsi = v8933;

    // 0x140fa25e0: sub rcx, rsi
    rcx = v8953;

    // 0x140fa25e3: mov r11, rcx
    r11 = v8973;

    // 0x140fa25f3: add rax, qword ptr [rbp - 0x130]
    rax = v4874;

    // 0x140fa25fa: add rax, rsi
    rax = v8993;

    // 0x140fa2601: add rax, rcx
    rax = v9001;

    // 0x140fa2604: mov r9, qword ptr [rbp - 0xf0]
    r9 = v7014;

    // 0x140fa260b: or r9, qword ptr [rbp - 0xf8]
    r9 = t240;

    // 0x140fa2612: mov rsi, qword ptr [rbp - 0x120]
    rsi = v5318;

    // 0x140fa2619: mov r11, qword ptr [rbp - 0xa0]
    r11 = v4302;

    // 0x140fa2620: sub r11, rsi
    r11 = v9032;

    // 0x140fa2626: mov dl, byte ptr [rbp - 1]
    rdx = t241;

    // 0x140fa2629: or dl, cl
    rdx = t242;

    // 0x140fa262b: or r9, qword ptr [rbp - 0x100]
    r9 = t243;

    // 0x140fa2632: mov r12, qword ptr [rbp - 0x80]
    r12 = v2673;

    // 0x140fa2636: mov r9, qword ptr [rbp - 0x90]
    r9 = v7743;

    // 0x140fa2646: mov r9, qword ptr [rbp - 0x10]
    r9 = v8331;

    // 0x140fa2659: mov rdi, qword ptr [rbp - 0x18]
    rdi = v8721;

    // 0x140fa2675: setne al
    rax = t244;

    // 0x140fa2678: or al, cl
    rax = t245;

    // 0x140fa267a: and al, dl
    rax = t246;

    // 0x140fa267c: movzx eax, al
    rax = t247;

    // 0x140fa2683: or rax, rbx
    rax = v9174;

    // 0x140fa2686: mov rcx, r11
    rcx = v9034;

    // 0x140fa2689: imul rcx, rax
    rcx = t248;

    // 0x140fa268d: add rcx, rsi
    rcx = v9196;

    // 0x140fa2698: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v2792;

    // 0x140fa269f: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v3139;

    // 0x140fa26a6: sub rsi, rcx
    rsi = t249;

    // 0x140fa26ad: add rsi, rcx
    rsi = v9219;

    // 0x140fa26b8: mov rcx, qword ptr [rbp - 0x178]
    rcx = v3690;

    // 0x140fa26bf: mov rdx, qword ptr [rbp - 0x138]
    rdx = v5062;

    // 0x140fa26c6: sub rdx, rcx
    rdx = t250;

    // 0x140fa26cd: add rdx, rcx
    rdx = v9254;

    // 0x140fa26d0: mov rcx, qword ptr [rbp - 0x180]
    rcx = v3609;

    // 0x140fa26d7: sub rcx, rdx
    rcx = t251;

    // 0x140fa26da: add rcx, qword ptr [rbp - 0x168]
    rcx = t252;

    // 0x140fa26e5: add rcx, rdx
    rcx = v9270;

    // 0x140fa26f0: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v4315;

    // 0x140fa26f7: mov rdx, qword ptr [rbp - 0x150]
    rdx = v4998;

    // 0x140fa26fe: sub rcx, rdx
    rcx = v9319;

    // 0x140fa2701: imul rcx, rax
    rcx = t253;

    // 0x140fa2705: add rcx, rdx
    rcx = v9331;

    // 0x140fa2710: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v4328;

    // 0x140fa2717: mov rdx, qword ptr [rbp - 0x140]
    rdx = v5126;

    // 0x140fa271e: sub rcx, rdx
    rcx = v9354;

    // 0x140fa2721: imul rcx, rax
    rcx = t254;

    // 0x140fa2725: add rcx, rdx
    rcx = v9366;

    // 0x140fa273a: mov rdx, qword ptr [rbp - 0x170]
    rdx = v4341;

    // 0x140fa2741: imul rcx, rdx
    rcx = t255;

    // 0x140fa2745: mov r8, qword ptr [rbp - 0x110]
    r8 = v5963;

    // 0x140fa274c: sub rdx, r8
    rdx = v9391;

    // 0x140fa2759: mov rdi, qword ptr [rbp - 0x38]
    rdi = v6322;

    // 0x140fa277d: mov r13, qword ptr [rbp - 0x78]
    r13 = v2794;

    // 0x140fa2788: sub r10, r11
    r10 = v9429;

    // 0x140fa2798: mov r15, qword ptr [rbp - 0x48]
    r15 = v6584;

    // 0x140fa27a0: add rdi, r14
    rdi = v9458;

    // 0x140fa27a3: sub rdx, rdi
    rdx = v9399;

    // 0x140fa27a6: mov rdi, rdx
    rdi = v9470;

    // 0x140fa27a9: mov r9, qword ptr [rbp - 0x40]
    r9 = v6627;

    // 0x140fa27b1: sub rcx, r11
    rcx = v9393;

    // 0x140fa27b4: sub rcx, r14
    rcx = v9486;

    // 0x140fa27b7: sub rcx, rdi
    rcx = v9494;

    // 0x140fa27ba: mov rbx, qword ptr [rbp - 0x50]
    rbx = v7874;

    // 0x140fa27c2: sub rdx, rdi
    rdx = v9470;

    // 0x140fa27c5: sub rdx, rcx
    rdx = v9516;

    // 0x140fa27cd: add r14, r11
    r14 = v9436;

    // 0x140fa27d0: add r14, rdi
    r14 = v9482;

    // 0x140fa27d3: add r14, rcx
    r14 = v9512;

    // 0x140fa27d6: add r14, rdx
    r14 = v9532;

    // 0x140fa27e1: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v4235;

    // 0x140fa27e8: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v7610;

    // 0x140fa27f2: mov rdx, r8
    rdx = v9397;

    // 0x140fa27f5: sub rcx, r8
    rcx = v9583;

    // 0x140fa27f8: mov r8, rcx
    r8 = v9593;

    // 0x140fa2808: mov r11, qword ptr [rbp - 0x20]
    r11 = v7592;

    // 0x140fa2810: add rcx, rdx
    rcx = v9591;

    // 0x140fa2847: add rcx, qword ptr [rbp - 0x108]
    rcx = t256;

    // 0x140fa2856: mov r10, qword ptr [rbp - 0xb0]
    r10 = v3637;

    // 0x140fa286d: add rdx, rcx
    rdx = v9694;

    // 0x140fa2882: add rcx, rsi
    rcx = v9721;

    // 0x140fa2889: sub rsi, rcx
    rsi = v9417;

    // 0x140fa2896: add rdx, rsi
    rdx = v9743;

    // 0x140fa289d: sub rsi, rdx
    rsi = v9735;

    // 0x140fa28aa: add rdi, rsi
    rdi = v9765;

    // 0x140fa28b1: sub rsi, rdi
    rsi = v9757;

    // 0x140fa28be: add r8, rsi
    r8 = v9787;

    // 0x140fa28c6: sub rsi, r8
    rsi = v9779;

    // 0x140fa28d3: add r9, rsi
    r9 = v9809;

    // 0x140fa28da: add rax, r10
    rax = v9682;

    // 0x140fa28dd: add rax, rcx
    rax = v9823;

    // 0x140fa28e0: add rax, rdx
    rax = v9831;

    // 0x140fa28e3: add rax, rdi
    rax = v9839;

    // 0x140fa28e6: add rax, r8
    rax = v9847;

    // 0x140fa28e9: add rax, r9
    rax = v9855;

    // 0x140fa2907: pop rbp
    rbp = v2057;

    // 0x1403a0659: mov rsp, r12
    rsp = v9060;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8010;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v9086;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v8504;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v8637;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v9121;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v8901;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v9013;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v9200;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v9235;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v9300;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v9335;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v9370;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v9560;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v9921;

    // 0x14014ff7b: mov rax, rcx
    rax = v9915;

    // 0x14014ff88: mov r10, rsi
    r10 = v10049;

    // 0x14014ff8b: imul r10, r8
    r10 = t257;

    // 0x14014ff8f: mov rbx, r10
    rbx = v10057;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t258;

    // 0x14014ff96: mov rcx, r10
    rcx = v10057;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t259;

    // 0x14014ff9d: shr rbx, cl
    rbx = t260;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v9971;

    // 0x14014ffa3: xor rbx, r10
    rbx = t261;

    // 0x14014ffa6: imul rbx, r8
    rbx = t262;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t263;

    // 0x14014ffb1: or rax, r9
    rax = v9945;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t264;

    // 0x14014ffc9: neg rcx
    rcx = t265;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t266;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t267;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t268;

    // 0x14014fff8: imul rdx, rbx
    rdx = t269;

    // 0x140150003: sub r9, rdx
    r9 = t270;

    // 0x140150006: mov rdx, rax
    rdx = v10113;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t271;
    *(uint8_t*)0x7fff001fee4e = t272;
    *(uint8_t*)0x7fff001fee4d = t273;
    *(uint8_t*)0x7fff001fee4c = t274;
    *(uint8_t*)0x7fff001fee4b = t275;
    *(uint8_t*)0x7fff001fee4a = t276;
    *(uint8_t*)0x7fff001fee49 = t277;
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
    *(uint8_t*)0x7fff001fee77 = t278;
    *(uint8_t*)0x7fff001fee76 = t279;
    *(uint8_t*)0x7fff001fee75 = t280;
    *(uint8_t*)0x7fff001fee74 = t281;
    *(uint8_t*)0x7fff001fee73 = t282;
    *(uint8_t*)0x7fff001fee72 = t283;
    *(uint8_t*)0x7fff001fee71 = t284;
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
    *(uint8_t*)0x7fff001fee97 = t285;
    *(uint8_t*)0x7fff001fee96 = t286;
    *(uint8_t*)0x7fff001fee95 = t287;
    *(uint8_t*)0x7fff001fee94 = t288;
    *(uint8_t*)0x7fff001fee93 = t289;
    *(uint8_t*)0x7fff001fee92 = t290;
    *(uint8_t*)0x7fff001fee91 = t291;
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
    *(uint8_t*)0x7fff001feecf = t292;
    *(uint8_t*)0x7fff001feece = t293;
    *(uint8_t*)0x7fff001feecd = t294;
    *(uint8_t*)0x7fff001feecc = t295;
    *(uint8_t*)0x7fff001feecb = t296;
    *(uint8_t*)0x7fff001feeca = t297;
    *(uint8_t*)0x7fff001feec9 = t298;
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
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t299;
    *(uint8_t*)0x7fff001fee26 = t300;
    *(uint8_t*)0x7fff001fee25 = t301;
    *(uint8_t*)0x7fff001fee24 = t302;
    *(uint8_t*)0x7fff001fee23 = t303;
    *(uint8_t*)0x7fff001fee22 = t304;
    *(uint8_t*)0x7fff001fee21 = t305;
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
    *(uint8_t*)0x7fff001fef2f = t306;
    *(uint8_t*)0x7fff001fef2e = t307;
    *(uint8_t*)0x7fff001fef2d = t308;
    *(uint8_t*)0x7fff001fef2c = t309;
    *(uint8_t*)0x7fff001fef2b = t310;
    *(uint8_t*)0x7fff001fef2a = t311;
    *(uint8_t*)0x7fff001fef29 = t312;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t313;
    *(uint8_t*)0x7fff001fef3e = t314;
    *(uint8_t*)0x7fff001fef3d = t315;
    *(uint8_t*)0x7fff001fef3c = t316;
    *(uint8_t*)0x7fff001fef3b = t317;
    *(uint8_t*)0x7fff001fef3a = t318;
    *(uint8_t*)0x7fff001fef39 = t319;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t320;
    *(uint8_t*)0x7fff001fef46 = t321;
    *(uint8_t*)0x7fff001fef45 = t322;
    *(uint8_t*)0x7fff001fef44 = t323;
    *(uint8_t*)0x7fff001fef43 = t324;
    *(uint8_t*)0x7fff001fef42 = t325;
    *(uint8_t*)0x7fff001fef41 = t326;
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
    *(uint8_t*)0x7fff001fef67 = t327;
    *(uint8_t*)0x7fff001fef66 = t328;
    *(uint8_t*)0x7fff001fef65 = t329;
    *(uint8_t*)0x7fff001fef64 = t330;
    *(uint8_t*)0x7fff001fef63 = t331;
    *(uint8_t*)0x7fff001fef62 = t332;
    *(uint8_t*)0x7fff001fef61 = t333;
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
    *(uint8_t*)0x7fff001fef97 = t334;
    *(uint8_t*)0x7fff001fef96 = t335;
    *(uint8_t*)0x7fff001fef95 = t336;
    *(uint8_t*)0x7fff001fef94 = t337;
    *(uint8_t*)0x7fff001fef93 = t338;
    *(uint8_t*)0x7fff001fef92 = t339;
    *(uint8_t*)0x7fff001fef91 = t340;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t341;
    *(uint8_t*)0x7fff001fef9e = t342;
    *(uint8_t*)0x7fff001fef9d = t343;
    *(uint8_t*)0x7fff001fef9c = t344;
    *(uint8_t*)0x7fff001fef9b = t345;
    *(uint8_t*)0x7fff001fef9a = t346;
    *(uint8_t*)0x7fff001fef99 = t347;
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
    *(uint8_t*)0x7fff001fefb7 = t348;
    *(uint8_t*)0x7fff001fefb6 = t349;
    *(uint8_t*)0x7fff001fefb5 = t350;
    *(uint8_t*)0x7fff001fefb4 = t351;
    *(uint8_t*)0x7fff001fefb3 = t352;
    *(uint8_t*)0x7fff001fefb2 = t353;
    *(uint8_t*)0x7fff001fefb1 = t354;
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

    // 0x1404636a0: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1421f6b37: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1421f6b48: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140fa1243: push rbp
    *(uint8_t*)0x7fff001fee37 = t327;
    *(uint8_t*)0x7fff001fee36 = t328;
    *(uint8_t*)0x7fff001fee35 = t329;
    *(uint8_t*)0x7fff001fee34 = t330;
    *(uint8_t*)0x7fff001fee33 = t331;
    *(uint8_t*)0x7fff001fee32 = t332;
    *(uint8_t*)0x7fff001fee31 = t333;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140fa1272: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xfbdb332efbd7dc01;

    // 0x140fa1275: setb byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = 0x1;

    // 0x140fa1285: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xfbdb332efbd7dc02;

    // 0x140fa1288: mov qword ptr [rbp - 0x78], rdi
    *(uint8_t*)0x7fff001fedbf = 0x43;
    *(uint8_t*)0x7fff001fedbe = 0x4a;
    *(uint8_t*)0x7fff001fedbd = 0x3d;
    *(uint8_t*)0x7fff001fedbc = 0x12;
    *(uint8_t*)0x7fff001fedbb = 0xee;
    *(uint8_t*)0x7fff001fedba = 0x8;
    *(uint8_t*)0x7fff001fedb9 = 0xeb;
    *(uint64_t*)0x7fff001fedb8 = v2794;

    // 0x140fa128f: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v2847;

    // 0x140fa12a2: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t355;
    *(uint8_t*)0x7fff001fedee = t356;
    *(uint8_t*)0x7fff001feded = t357;
    *(uint8_t*)0x7fff001fedec = t358;
    *(uint8_t*)0x7fff001fedeb = t359;
    *(uint8_t*)0x7fff001fedea = t360;
    *(uint8_t*)0x7fff001fede9 = t361;
    *(uint64_t*)0x7fff001fede8 = v2864;

    // 0x140fa12a6: mov qword ptr [rbp - 0xa8], r10
    *(uint8_t*)0x7fff001fed8f = t362;
    *(uint8_t*)0x7fff001fed8e = t363;
    *(uint8_t*)0x7fff001fed8d = t364;
    *(uint8_t*)0x7fff001fed8c = t365;
    *(uint8_t*)0x7fff001fed8b = t366;
    *(uint8_t*)0x7fff001fed8a = t367;
    *(uint8_t*)0x7fff001fed89 = t368;
    *(uint64_t*)0x7fff001fed88 = v2860;

    // 0x140fa12d0: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x9303526697c5e6ae;

    // 0x140fa12d9: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v2935;

    // 0x140fa1305: mov qword ptr [rbp - 0xb8], rdi
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v2985;

    // 0x140fa1319: mov qword ptr [rbp - 0x40], r9
    *(uint8_t*)0x7fff001fedf7 = t369;
    *(uint8_t*)0x7fff001fedf6 = t370;
    *(uint8_t*)0x7fff001fedf5 = t371;
    *(uint8_t*)0x7fff001fedf4 = t372;
    *(uint8_t*)0x7fff001fedf3 = t373;
    *(uint8_t*)0x7fff001fedf2 = t374;
    *(uint8_t*)0x7fff001fedf1 = t375;
    *(uint64_t*)0x7fff001fedf0 = v3018;

    // 0x140fa132b: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x60;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x4;
    *(uint64_t*)0x7fff001fed50 = v2792;

    // 0x140fa138a: lea esi, [r11 + rcx]
    *(bytes<0>*)<sym> = t376;

    // 0x140fa138e: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = t377;
    *(uint8_t*)0x7fff001fee26 = t378;
    *(uint8_t*)0x7fff001fee25 = t379;
    *(uint8_t*)0x7fff001fee24 = t380;
    *(uint8_t*)0x7fff001fee23 = t381;
    *(uint8_t*)0x7fff001fee22 = t382;
    *(uint8_t*)0x7fff001fee21 = t383;
    *(uint64_t*)0x7fff001fee20 = v3178;

    // 0x140fa1394: and edx, ebx
    *(bytes<0>*)<sym> = t384;

    // 0x140fa139f: mov qword ptr [rbp - 0x80], r12
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x7f;
    *(uint8_t*)0x7fff001fedb4 = 0xff;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x1f;
    *(uint8_t*)0x7fff001fedb1 = 0xee;
    *(uint64_t*)0x7fff001fedb0 = v2673;

    // 0x140fa13a6: and esi, ebx
    *(bytes<0>*)<sym> = t384;

    // 0x140fa13ab: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = t385;
    *(uint8_t*)0x7fff001fedfe = t386;
    *(uint8_t*)0x7fff001fedfd = t387;
    *(uint8_t*)0x7fff001fedfc = t388;
    *(uint8_t*)0x7fff001fedfb = t389;
    *(uint8_t*)0x7fff001fedfa = t390;
    *(uint8_t*)0x7fff001fedf9 = t391;
    *(uint64_t*)0x7fff001fedf8 = v3238;

    // 0x140fa13b6: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = t392;
    *(uint8_t*)0x7fff001fee1e = t393;
    *(uint8_t*)0x7fff001fee1d = t394;
    *(uint8_t*)0x7fff001fee1c = t395;
    *(uint8_t*)0x7fff001fee1b = t396;
    *(uint8_t*)0x7fff001fee1a = t397;
    *(uint8_t*)0x7fff001fee19 = t398;
    *(uint64_t*)0x7fff001fee18 = v3260;

    // 0x140fa13ca: cmp eax, edx
    *(bytes<0>*)<sym> = t399;

    // 0x140fa13d3: cmp edi, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140fa13e7: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t400;
    *(uint8_t*)0x7fff001fed66 = t401;
    *(uint8_t*)0x7fff001fed65 = t402;
    *(uint8_t*)0x7fff001fed64 = t403;
    *(uint8_t*)0x7fff001fed63 = t381;
    *(uint8_t*)0x7fff001fed62 = t382;
    *(uint8_t*)0x7fff001fed61 = t383;
    *(uint64_t*)0x7fff001fed60 = v3139;

    // 0x140fa1413: lea ecx, [r10 + rax]
    *(bytes<0>*)<sym> = t404;

    // 0x140fa141d: add r13d, r12d
    *(bytes<0>*)<sym> = t405;

    // 0x140fa1423: and edi, ebx
    *(bytes<0>*)<sym> = t406;

    // 0x140fa1425: mov dword ptr [rbp - 0x30], edi
    *(uint8_t*)0x7fff001fee03 = t407;
    *(uint8_t*)0x7fff001fee02 = t408;
    *(uint8_t*)0x7fff001fee01 = t409;
    *(uint32_t*)0x7fff001fee00 = v3456;

    // 0x140fa142c: add ecx, r12d
    *(bytes<0>*)<sym> = t405;

    // 0x140fa142f: and ecx, ebx
    *(bytes<0>*)<sym> = t410;

    // 0x140fa1431: cmp r14d, ecx
    *(bytes<0>*)<sym> = t411;

    // 0x140fa1438: lea r11d, [r12 + rax]
    *(bytes<0>*)<sym> = t412;

    // 0x140fa143c: test r11d, 0x1fffffff
    *(bytes<0>*)<sym> = t413;

    // 0x140fa1447: mov eax, r12d
    *(bytes<0>*)<sym> = t414;

    // 0x140fa1452: cmp edi, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140fa1457: test esi, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140fa1471: movzx r8d, al
    *(bytes<0>*)<sym> = t415;
    *(bytes<0>*)<sym> = t416;

    // 0x140fa14b2: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x1;
    *(uint8_t*)0x7fff001fed83 = 0x40;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x3d;
    *(uint64_t*)0x7fff001fed80 = v3637;

    // 0x140fa14c1: lea r13d, [rax + rcx]
    *(bytes<0>*)<sym> = t417;

    // 0x140fa14cb: mov qword ptr [rbp - 0x180], rdx
    *(uint8_t*)0x7fff001fecb7 = t418;
    *(uint8_t*)0x7fff001fecb6 = t419;
    *(uint8_t*)0x7fff001fecb5 = t420;
    *(uint8_t*)0x7fff001fecb4 = t421;
    *(uint8_t*)0x7fff001fecb3 = t422;
    *(uint8_t*)0x7fff001fecb2 = t423;
    *(uint8_t*)0x7fff001fecb1 = t424;
    *(uint64_t*)0x7fff001fecb0 = v3609;

    // 0x140fa14e3: mov qword ptr [rbp - 0x178], rsi
    *(uint8_t*)0x7fff001fecbf = t425;
    *(uint8_t*)0x7fff001fecbe = t426;
    *(uint8_t*)0x7fff001fecbd = t427;
    *(uint8_t*)0x7fff001fecbc = t428;
    *(uint8_t*)0x7fff001fecbb = t429;
    *(uint8_t*)0x7fff001fecba = t430;
    *(uint8_t*)0x7fff001fecb9 = t431;
    *(uint64_t*)0x7fff001fecb8 = v3690;

    // 0x140fa14ed: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = t432;
    *(uint8_t*)0x7fff001fee26 = t433;
    *(uint8_t*)0x7fff001fee25 = t434;
    *(uint8_t*)0x7fff001fee24 = t435;
    *(uint8_t*)0x7fff001fee23 = t436;
    *(uint8_t*)0x7fff001fee22 = t437;
    *(uint8_t*)0x7fff001fee21 = t438;
    *(uint64_t*)0x7fff001fee20 = v3703;

    // 0x140fa14f1: and r13d, ebx
    *(bytes<0>*)<sym> = t439;

    // 0x140fa14fe: cmp edi, r13d
    *(bytes<0>*)<sym> = t440;

    // 0x140fa1509: sub ecx, r15d
    *(bytes<0>*)<sym> = t441;

    // 0x140fa150c: add r10d, r12d
    *(bytes<0>*)<sym> = t414;

    // 0x140fa150f: add r10d, r9d
    *(bytes<0>*)<sym> = t442;

    // 0x140fa1512: add r10d, r14d
    *(bytes<0>*)<sym> = t443;

    // 0x140fa1515: add r10d, ecx
    *(bytes<0>*)<sym> = t444;

    // 0x140fa1518: and ebx, r10d
    *(bytes<0>*)<sym> = t445;

    // 0x140fa1526: cmp dword ptr [rbp - 0x30], ebx
    *(bytes<0>*)<sym> = t446;

    // 0x140fa152c: add r9d, r14d
    *(bytes<0>*)<sym> = t447;

    // 0x140fa152f: test r9d, 0x1fffffff
    *(bytes<0>*)<sym> = t448;

    // 0x140fa1552: movzx eax, r8b
    *(bytes<0>*)<sym> = t449;
    *(bytes<0>*)<sym> = t450;

    // 0x140fa1640: cmp r8, rax
    *(bytes<0>*)<sym> = t451;

    // 0x140fa164b: and eax, esi
    *(bytes<0>*)<sym> = t452;

    // 0x140fa1652: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = t453;
    *(uint8_t*)0x7fff001fecce = t454;
    *(uint8_t*)0x7fff001feccd = t455;
    *(uint8_t*)0x7fff001feccc = t456;
    *(uint8_t*)0x7fff001feccb = t457;
    *(uint8_t*)0x7fff001fecca = t458;
    *(uint8_t*)0x7fff001fecc9 = t459;
    *(uint64_t*)0x7fff001fecc8 = v4196;

    // 0x140fa166e: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0xf8;
    *(uint8_t*)0x7fff001fed5e = 0xd;
    *(uint8_t*)0x7fff001fed5d = 0xad;
    *(uint8_t*)0x7fff001fed5c = 0xc7;
    *(uint8_t*)0x7fff001fed5b = 0x73;
    *(uint8_t*)0x7fff001fed5a = 0x93;
    *(uint8_t*)0x7fff001fed59 = 0x88;
    *(uint64_t*)0x7fff001fed58 = v4235;

    // 0x140fa1679: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t460;
    *(uint8_t*)0x7fff001fede6 = t461;
    *(uint8_t*)0x7fff001fede5 = t462;
    *(uint8_t*)0x7fff001fede4 = t463;
    *(uint8_t*)0x7fff001fede3 = t464;
    *(uint8_t*)0x7fff001fede2 = t465;
    *(uint8_t*)0x7fff001fede1 = t466;
    *(uint64_t*)0x7fff001fede0 = v4248;

    // 0x140fa1681: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t467;
    *(uint8_t*)0x7fff001fee26 = t468;
    *(uint8_t*)0x7fff001fee25 = t469;
    *(uint8_t*)0x7fff001fee24 = t470;
    *(uint8_t*)0x7fff001fee23 = t471;
    *(uint8_t*)0x7fff001fee22 = t472;
    *(uint8_t*)0x7fff001fee21 = t473;
    *(uint64_t*)0x7fff001fee20 = v4261;

    // 0x140fa168c: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t474;
    *(uint8_t*)0x7fff001fee1e = t475;
    *(uint8_t*)0x7fff001fee1d = t476;
    *(uint8_t*)0x7fff001fee1c = t477;
    *(uint8_t*)0x7fff001fee1b = t478;
    *(uint8_t*)0x7fff001fee1a = t479;
    *(uint8_t*)0x7fff001fee19 = t480;
    *(uint64_t*)0x7fff001fee18 = v4274;

    // 0x140fa169e: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = t481;
    *(uint8_t*)0x7fff001fecd6 = t482;
    *(uint8_t*)0x7fff001fecd5 = t483;
    *(uint8_t*)0x7fff001fecd4 = t484;
    *(uint8_t*)0x7fff001fecd3 = t485;
    *(uint8_t*)0x7fff001fecd2 = t486;
    *(uint8_t*)0x7fff001fecd1 = t487;
    *(uint64_t*)0x7fff001fecd0 = v4289;

    // 0x140fa16ac: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t488;
    *(uint8_t*)0x7fff001fed96 = t489;
    *(uint8_t*)0x7fff001fed95 = t490;
    *(uint8_t*)0x7fff001fed94 = t491;
    *(uint8_t*)0x7fff001fed93 = t492;
    *(uint8_t*)0x7fff001fed92 = t493;
    *(uint8_t*)0x7fff001fed91 = t494;
    *(uint64_t*)0x7fff001fed90 = v4302;

    // 0x140fa16ba: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = t495;
    *(uint8_t*)0x7fff001fed6e = t496;
    *(uint8_t*)0x7fff001fed6d = t497;
    *(uint8_t*)0x7fff001fed6c = t498;
    *(uint8_t*)0x7fff001fed6b = t499;
    *(uint8_t*)0x7fff001fed6a = t500;
    *(uint8_t*)0x7fff001fed69 = t501;
    *(uint64_t*)0x7fff001fed68 = v4315;

    // 0x140fa16c8: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t502;
    *(uint8_t*)0x7fff001fed76 = t503;
    *(uint8_t*)0x7fff001fed75 = t504;
    *(uint8_t*)0x7fff001fed74 = t505;
    *(uint8_t*)0x7fff001fed73 = t506;
    *(uint8_t*)0x7fff001fed72 = t507;
    *(uint8_t*)0x7fff001fed71 = t508;
    *(uint64_t*)0x7fff001fed70 = v4328;

    // 0x140fa16d6: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = t509;
    *(uint8_t*)0x7fff001fecc6 = t510;
    *(uint8_t*)0x7fff001fecc5 = t511;
    *(uint8_t*)0x7fff001fecc4 = t512;
    *(uint8_t*)0x7fff001fecc3 = t513;
    *(uint8_t*)0x7fff001fecc2 = t514;
    *(uint8_t*)0x7fff001fecc1 = t515;
    *(uint64_t*)0x7fff001fecc0 = v4341;

    // 0x140fa16eb: mov qword ptr [rax + rcx], rdx
    *(uint8_t*)0xffffffffffffffdf = t516;
    *(uint8_t*)0xffffffffffffffde = t517;
    *(uint8_t*)0xffffffffffffffdd = t518;
    *(uint8_t*)0xffffffffffffffdc = t519;
    *(uint8_t*)0xffffffffffffffdb = t520;
    *(uint8_t*)0xffffffffffffffda = t521;
    *(uint8_t*)0xffffffffffffffd9 = t522;
    *(uint64_t*)0xffffffffffffffd8 = v4225;

    // 0x140fa1779: mov qword ptr [rbp - 0x158], rsi
    *(uint8_t*)0x7fff001fecdf = 0x38;
    *(uint8_t*)0x7fff001fecde = 0xc7;
    *(uint8_t*)0x7fff001fecdd = 0xaa;
    *(uint8_t*)0x7fff001fecdc = 0x45;
    *(uint8_t*)0x7fff001fecdb = 0xd0;
    *(uint8_t*)0x7fff001fecda = 0x7e;
    *(uint8_t*)0x7fff001fecd9 = 0xbb;
    *(uint64_t*)0x7fff001fecd8 = v4504;

    // 0x140fa17b8: mov qword ptr [rdx + rcx], rsi
    *(uint8_t*)0xfffffffffffffff7 = 0x0;
    *(uint8_t*)0xfffffffffffffff6 = 0x0;
    *(uint8_t*)0xfffffffffffffff5 = 0x0;
    *(uint8_t*)0xfffffffffffffff4 = 0x1;
    *(uint8_t*)0xfffffffffffffff3 = 0x40;
    *(uint8_t*)0xfffffffffffffff2 = 0x1;
    *(uint8_t*)0xfffffffffffffff1 = 0x6e;
    *(uint64_t*)0xfffffffffffffff0 = v4564;

    // 0x140fa17ea: cmp r15, rsi
    *(bytes<0>*)<sym> = 0xc8e46e06cf9d945d;

    // 0x140fa17f0: mov byte ptr [rbp - 2], bl
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x140fa1800: cmp r15, rsi
    *(bytes<0>*)<sym> = 0xc8e46e06cf9d945e;

    // 0x140fa186f: mov qword ptr [rbp - 0x148], rdx
    *(uint8_t*)0x7fff001fecef = 0x7a;
    *(uint8_t*)0x7fff001fecee = 0x9e;
    *(uint8_t*)0x7fff001feced = 0xc0;
    *(uint8_t*)0x7fff001fecec = 0x3c;
    *(uint8_t*)0x7fff001feceb = 0xb;
    *(uint8_t*)0x7fff001fecea = 0xd;
    *(uint8_t*)0x7fff001fece9 = 0x73;
    *(uint64_t*)0x7fff001fece8 = v4769;

    // 0x140fa188a: mov qword ptr [rbp - 0x128], rdi
    *(uint8_t*)0x7fff001fed0f = 0x7a;
    *(uint8_t*)0x7fff001fed0e = 0x9e;
    *(uint8_t*)0x7fff001fed0d = 0xc0;
    *(uint8_t*)0x7fff001fed0c = 0x3d;
    *(uint8_t*)0x7fff001fed0b = 0x4b;
    *(uint8_t*)0x7fff001fed0a = 0xd;
    *(uint8_t*)0x7fff001fed09 = 0xb0;
    *(uint64_t*)0x7fff001fed08 = v4796;

    // 0x140fa18d6: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x1;
    *(uint8_t*)0x7fff001fed03 = 0x40;
    *(uint8_t*)0x7fff001fed02 = 0x24;
    *(uint8_t*)0x7fff001fed01 = 0x72;
    *(uint64_t*)0x7fff001fed00 = v4874;

    // 0x140fa18ed: mov qword ptr [rax + rcx], rdx
    *(uint8_t*)0xffffffffffffffff = 0x0;
    *(uint8_t*)0xfffffffffffffffe = 0x0;
    *(uint8_t*)0xfffffffffffffffd = 0x0;
    *(uint8_t*)0xfffffffffffffffc = 0x1;
    *(uint8_t*)0xfffffffffffffffb = 0x40;
    *(uint8_t*)0xfffffffffffffffa = 0x24;
    *(uint8_t*)0xfffffffffffffff9 = 0x72;
    *(uint64_t*)0xfffffffffffffff8 = v4901;

    // 0x140fa1941: mov qword ptr [rbp - 0x150], rdx
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v4998;

    // 0x140fa1980: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v5062;

    // 0x140fa19bf: mov qword ptr [rbp - 0x140], rdx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v5126;

    // 0x140fa19fe: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v5190;

    // 0x140fa1a3d: mov qword ptr [rbp - 0x70], rdx
    *(uint64_t*)0x7fff001fedc0 = v5254;

    // 0x140fa1a79: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v5318;

    // 0x140fa1aba: mov qword ptr [rbp - 0x58], r13
    *(uint64_t*)0x7fff001fedd8 = v4287;

    // 0x140fa1b02: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v5498;

    // 0x140fa1bed: mov qword ptr [rbp - 0x60], rdx
    *(uint64_t*)0x7fff001fedd0 = v5774;

    // 0x140fa1c59: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v5898;

    // 0x140fa1d14: mov qword ptr [rbp - 0x110], r14
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v5963;

    // 0x140fa1d8e: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x657ffa09119ec4af;

    // 0x140fa1dc6: mov qword ptr [rbp - 0x38], rbx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6322;

    // 0x140fa1e94: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = 0xdc;

    // 0x140fa1e9f: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6584;

    // 0x140fa1ec5: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6627;

    // 0x140fa1f7d: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t523;
    *(uint8_t*)0x7fff001fed36 = t524;
    *(uint8_t*)0x7fff001fed35 = t525;
    *(uint8_t*)0x7fff001fed34 = t526;
    *(uint8_t*)0x7fff001fed33 = t527;
    *(uint8_t*)0x7fff001fed32 = t528;
    *(uint8_t*)0x7fff001fed31 = t529;
    *(uint64_t*)0x7fff001fed30 = v6854;

    // 0x140fa1fc3: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t530;
    *(uint8_t*)0x7fff001fed3e = t531;
    *(uint8_t*)0x7fff001fed3d = t532;
    *(uint8_t*)0x7fff001fed3c = t533;
    *(uint8_t*)0x7fff001fed3b = t534;
    *(uint8_t*)0x7fff001fed3a = t535;
    *(uint8_t*)0x7fff001fed39 = t536;
    *(uint64_t*)0x7fff001fed38 = v6934;

    // 0x140fa2009: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t537;
    *(uint8_t*)0x7fff001fed46 = t538;
    *(uint8_t*)0x7fff001fed45 = t539;
    *(uint8_t*)0x7fff001fed44 = t540;
    *(uint8_t*)0x7fff001fed43 = t541;
    *(uint8_t*)0x7fff001fed42 = t542;
    *(uint8_t*)0x7fff001fed41 = t543;
    *(uint64_t*)0x7fff001fed40 = v7014;

    // 0x140fa2026: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v7053;

    // 0x140fa206c: mov qword ptr [rbp - 0x88], rbx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v7137;

    // 0x140fa207d: mov qword ptr [rbp - 0x108], r14
    *(uint8_t*)0x7fff001fed2f = t544;
    *(uint8_t*)0x7fff001fed2e = t545;
    *(uint8_t*)0x7fff001fed2d = t546;
    *(uint8_t*)0x7fff001fed2c = t547;
    *(uint8_t*)0x7fff001fed2b = t548;
    *(uint8_t*)0x7fff001fed2a = t549;
    *(uint8_t*)0x7fff001fed29 = t550;
    *(uint64_t*)0x7fff001fed28 = v7168;

    // 0x140fa2171: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v7440;

    // 0x140fa21c2: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x90c9ab53c4f6719e;

    // 0x140fa21fc: mov qword ptr [rbp - 0xe8], r11
    *(uint8_t*)0x7fff001fed4f = 0xdc;
    *(uint8_t*)0x7fff001fed4e = 0xd2;
    *(uint8_t*)0x7fff001fed4d = 0xd6;
    *(uint8_t*)0x7fff001fed4c = 0x8c;
    *(uint8_t*)0x7fff001fed4b = 0x8;
    *(uint8_t*)0x7fff001fed4a = 0x3e;
    *(uint8_t*)0x7fff001fed49 = 0x9;
    *(uint64_t*)0x7fff001fed48 = v7610;

    // 0x140fa2252: mov qword ptr [rbp - 0x20], r9
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v7592;

    // 0x140fa2259: mov qword ptr [rbp - 0x90], r8
    *(uint8_t*)0x7fff001feda7 = 0xa5;
    *(uint8_t*)0x7fff001feda6 = 0x33;
    *(uint8_t*)0x7fff001feda5 = 0xea;
    *(uint8_t*)0x7fff001feda4 = 0xba;
    *(uint8_t*)0x7fff001feda3 = 0x6e;
    *(uint8_t*)0x7fff001feda2 = 0x57;
    *(uint8_t*)0x7fff001feda1 = 0xae;
    *(uint64_t*)0x7fff001feda0 = v7743;

    // 0x140fa2277: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0xdb;
    *(uint8_t*)0x7fff001fedde = 0x63;
    *(uint8_t*)0x7fff001feddd = 0xf3;
    *(uint8_t*)0x7fff001feddc = 0xd8;
    *(uint8_t*)0x7fff001feddb = 0x7;
    *(uint8_t*)0x7fff001fedda = 0xf5;
    *(uint8_t*)0x7fff001fedd9 = 0x73;
    *(uint64_t*)0x7fff001fedd8 = v7773;

    // 0x140fa22cf: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v7874;

    // 0x140fa233d: and r11d, eax
    *(bytes<0>*)<sym> = t551;

    // 0x140fa2361: cmp rdi, rbx
    *(bytes<0>*)<sym> = t552;

    // 0x140fa2364: adc eax, r14d
    *(bytes<0>*)<sym> = t553;

    // 0x140fa236a: cmp rdi, rsi
    *(bytes<0>*)<sym> = t554;

    // 0x140fa236d: sbb eax, r11d
    *(bytes<0>*)<sym> = t555;

    // 0x140fa2382: mov qword ptr [rdi + rcx], r8
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v8156;

    // 0x140fa23e3: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v8289;

    // 0x140fa23ff: mov qword ptr [rbp - 0x10], r14
    *(uint8_t*)0x7fff001fee27 = t556;
    *(uint8_t*)0x7fff001fee26 = t557;
    *(uint8_t*)0x7fff001fee25 = t558;
    *(uint8_t*)0x7fff001fee24 = t559;
    *(uint8_t*)0x7fff001fee23 = t560;
    *(uint8_t*)0x7fff001fee22 = t561;
    *(uint8_t*)0x7fff001fee21 = t562;
    *(uint64_t*)0x7fff001fee20 = v8331;

    // 0x140fa2430: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v8383;

    // 0x140fa2437: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v8401;

    // 0x140fa251b: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = t563;
    *(uint8_t*)0x7fff001fee1e = t564;
    *(uint8_t*)0x7fff001fee1d = t565;
    *(uint8_t*)0x7fff001fee1c = t566;
    *(uint8_t*)0x7fff001fee1b = t567;
    *(uint8_t*)0x7fff001fee1a = t568;
    *(uint8_t*)0x7fff001fee19 = t569;
    *(uint64_t*)0x7fff001fee18 = v8721;

    // 0x140fa255a: or r12d, r14d
    *(bytes<0>*)<sym> = t570;

    // 0x140fa255d: cmp r11, rdx
    *(bytes<0>*)<sym> = t571;

    // 0x140fa2560: adc eax, r14d
    *(bytes<0>*)<sym> = t572;

    // 0x140fa2566: cmp r11, rcx
    *(bytes<0>*)<sym> = v8776;

    // 0x140fa2569: sbb eax, r12d
    *(bytes<0>*)<sym> = t573;

    // 0x140fa263d: mov qword ptr [r12], r9
    *(uint8_t*)0x7fff001fee47 = 0xa5;
    *(uint8_t*)0x7fff001fee46 = 0x33;
    *(uint8_t*)0x7fff001fee45 = 0xea;
    *(uint8_t*)0x7fff001fee44 = 0xba;
    *(uint8_t*)0x7fff001fee43 = 0x6e;
    *(uint8_t*)0x7fff001fee42 = 0x57;
    *(uint8_t*)0x7fff001fee41 = 0xae;
    *(uint64_t*)0x7fff001fee40 = v9062;

    // 0x140fa2641: mov qword ptr [r12 + 8], r13
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v8010;

    // 0x140fa264a: mov qword ptr [r12 + 0x30], r9
    *(uint8_t*)0x7fff001fee77 = t574;
    *(uint8_t*)0x7fff001fee76 = t575;
    *(uint8_t*)0x7fff001fee75 = t576;
    *(uint8_t*)0x7fff001fee74 = t577;
    *(uint8_t*)0x7fff001fee73 = t578;
    *(uint8_t*)0x7fff001fee72 = t579;
    *(uint8_t*)0x7fff001fee71 = t580;
    *(uint64_t*)0x7fff001fee70 = v9086;

    // 0x140fa264f: mov qword ptr [r12 + 0x48], rdi
    *(uint8_t*)0x7fff001fee8f = 0x2c;
    *(uint8_t*)0x7fff001fee8e = 0x2f;
    *(uint8_t*)0x7fff001fee8d = 0x8f;
    *(uint8_t*)0x7fff001fee8c = 0xea;
    *(uint8_t*)0x7fff001fee8b = 0x11;
    *(uint8_t*)0x7fff001fee8a = 0x7c;
    *(uint8_t*)0x7fff001fee89 = 0x2f;
    *(uint64_t*)0x7fff001fee88 = v8504;

    // 0x140fa2654: mov qword ptr [r12 + 0x50], r15
    *(uint8_t*)0x7fff001fee97 = t581;
    *(uint8_t*)0x7fff001fee96 = t582;
    *(uint8_t*)0x7fff001fee95 = t583;
    *(uint8_t*)0x7fff001fee94 = t584;
    *(uint8_t*)0x7fff001fee93 = t585;
    *(uint8_t*)0x7fff001fee92 = t586;
    *(uint8_t*)0x7fff001fee91 = t587;
    *(uint64_t*)0x7fff001fee90 = v8637;

    // 0x140fa265d: mov qword ptr [r12 + 0x88], rdi
    *(uint8_t*)0x7fff001feecf = t588;
    *(uint8_t*)0x7fff001feece = t589;
    *(uint8_t*)0x7fff001feecd = t590;
    *(uint8_t*)0x7fff001feecc = t591;
    *(uint8_t*)0x7fff001feecb = t592;
    *(uint8_t*)0x7fff001feeca = t593;
    *(uint8_t*)0x7fff001feec9 = t594;
    *(uint64_t*)0x7fff001feec8 = v9121;

    // 0x140fa2665: mov qword ptr [r12 + 0xe8], r14
    *(uint8_t*)0x7fff001fef2f = t595;
    *(uint8_t*)0x7fff001fef2e = t596;
    *(uint8_t*)0x7fff001fef2d = t597;
    *(uint8_t*)0x7fff001fef2c = t598;
    *(uint8_t*)0x7fff001fef2b = t599;
    *(uint8_t*)0x7fff001fef2a = t600;
    *(uint8_t*)0x7fff001fef29 = t601;
    *(uint64_t*)0x7fff001fef28 = v8901;

    // 0x140fa266d: mov qword ptr [r12 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x1;
    *(uint8_t*)0x7fff001fef33 = 0x40;
    *(uint8_t*)0x7fff001fef32 = 0x24;
    *(uint8_t*)0x7fff001fef31 = 0x72;
    *(uint64_t*)0x7fff001fef30 = v9013;

    // 0x140fa267c: movzx eax, al
    *(bytes<0>*)<sym> = t602;
    *(bytes<0>*)<sym> = t603;

    // 0x140fa267f: mov qword ptr [rbp - 0x70], rbx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v8502;

    // 0x140fa2690: mov qword ptr [r12 + 0xf8], rcx
    *(uint8_t*)0x7fff001fef3f = t604;
    *(uint8_t*)0x7fff001fef3e = t605;
    *(uint8_t*)0x7fff001fef3d = t606;
    *(uint8_t*)0x7fff001fef3c = t607;
    *(uint8_t*)0x7fff001fef3b = t608;
    *(uint8_t*)0x7fff001fef3a = t609;
    *(uint8_t*)0x7fff001fef39 = t610;
    *(uint64_t*)0x7fff001fef38 = v9200;

    // 0x140fa26b0: mov qword ptr [r12 + 0x100], rsi
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x60;
    *(uint8_t*)0x7fff001fef44 = 0x0;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x0;
    *(uint8_t*)0x7fff001fef41 = 0x4;
    *(uint64_t*)0x7fff001fef40 = v9235;

    // 0x140fa26e8: mov qword ptr [r12 + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t611;
    *(uint8_t*)0x7fff001fef66 = t612;
    *(uint8_t*)0x7fff001fef65 = t613;
    *(uint8_t*)0x7fff001fef64 = t614;
    *(uint8_t*)0x7fff001fef63 = t615;
    *(uint8_t*)0x7fff001fef62 = t616;
    *(uint8_t*)0x7fff001fef61 = t617;
    *(uint64_t*)0x7fff001fef60 = v9300;

    // 0x140fa2708: mov qword ptr [r12 + 0x150], rcx
    *(uint8_t*)0x7fff001fef97 = t618;
    *(uint8_t*)0x7fff001fef96 = t619;
    *(uint8_t*)0x7fff001fef95 = t620;
    *(uint8_t*)0x7fff001fef94 = t621;
    *(uint8_t*)0x7fff001fef93 = t622;
    *(uint8_t*)0x7fff001fef92 = t623;
    *(uint8_t*)0x7fff001fef91 = t624;
    *(uint64_t*)0x7fff001fef90 = v9335;

    // 0x140fa2728: mov qword ptr [r12 + 0x158], rcx
    *(uint8_t*)0x7fff001fef9f = t625;
    *(uint8_t*)0x7fff001fef9e = t626;
    *(uint8_t*)0x7fff001fef9d = t627;
    *(uint8_t*)0x7fff001fef9c = t628;
    *(uint8_t*)0x7fff001fef9b = t629;
    *(uint8_t*)0x7fff001fef9a = t630;
    *(uint8_t*)0x7fff001fef99 = t631;
    *(uint64_t*)0x7fff001fef98 = v9370;

    // 0x140fa27d9: mov qword ptr [r12 + 0x170], r14
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v9560;

    // 0x140fa2813: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v9619;

    // 0x140fa2835: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v9649;

    // 0x140fa2870: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v9702;

    // 0x1403a065c: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0x6;
    *(uint64_t*)0x7fff001fee38 = 0x1403a0661;

    // 0x1403a0669: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0x6;
    *(uint64_t*)0x7fff001feff8 = 0x1403a066d;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t632;
    *(uint8_t*)0x7fff001feff6 = t633;
    *(uint8_t*)0x7fff001feff5 = t634;
    *(uint8_t*)0x7fff001feff4 = t635;
    *(uint8_t*)0x7fff001feff3 = t636;
    *(uint8_t*)0x7fff001feff2 = t637;
    *(uint8_t*)0x7fff001feff1 = t638;
    *(uint64_t*)0x7fff001feff0 = v9927;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t639;
    *(uint8_t*)0x7fff001fefee = t640;
    *(uint8_t*)0x7fff001fefed = t641;
    *(uint8_t*)0x7fff001fefec = t642;
    *(uint8_t*)0x7fff001fefeb = t643;
    *(uint8_t*)0x7fff001fefea = t644;
    *(uint8_t*)0x7fff001fefe9 = t645;
    *(uint64_t*)0x7fff001fefe8 = v9935;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t646;
    *(uint8_t*)0x7fff001fefe6 = t647;
    *(uint8_t*)0x7fff001fefe5 = t648;
    *(uint8_t*)0x7fff001fefe4 = t649;
    *(uint8_t*)0x7fff001fefe3 = t650;
    *(uint8_t*)0x7fff001fefe2 = t651;
    *(uint8_t*)0x7fff001fefe1 = t652;
    *(uint64_t*)0x7fff001fefe0 = v9967;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t653;
    *(uint8_t*)0x7fff001fefde = t654;
    *(uint8_t*)0x7fff001fefdd = t655;
    *(uint8_t*)0x7fff001fefdc = t656;
    *(uint8_t*)0x7fff001fefdb = t657;
    *(uint8_t*)0x7fff001fefda = t658;
    *(uint8_t*)0x7fff001fefd9 = t659;
    *(uint64_t*)0x7fff001fefd8 = v9965;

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
    *(uint8_t*)0x0 = t660;
    *(uint8_t*)0x0 = t660;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t661;
    *(uint8_t*)0x0 = t661;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t662;
    *(uint8_t*)0x0 = t662;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t663;
    *(uint8_t*)0x0 = t663;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t664;
    *(uint8_t*)0x0 = t664;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t665;
    *(uint8_t*)0x0 = t665;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t666;
    *(uint8_t*)0x0 = t666;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t667;
    *(uint8_t*)0x0 = t667;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t668;
    *(uint8_t*)0x0 = t668;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t669;
    *(uint8_t*)0x0 = t669;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t670;
    *(uint8_t*)0x0 = t670;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t671;
    *(uint8_t*)0x0 = t671;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t672;
    *(uint8_t*)0x0 = t672;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t673;
    *(uint8_t*)0x0 = t673;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t674;
    *(uint8_t*)0x0 = t674;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t675;
    *(uint8_t*)0x0 = t675;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t676;
    *(uint8_t*)0x0 = t676;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t677;
    *(uint8_t*)0x0 = t677;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t678;
    *(uint8_t*)0x0 = t678;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t679;
    *(uint8_t*)0x0 = t679;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t680;
    *(uint8_t*)0x0 = t680;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t681;
    *(uint8_t*)0x0 = t681;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t682;
    *(uint8_t*)0x0 = t682;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t683;
    *(uint8_t*)0x0 = t683;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t684;
    *(uint8_t*)0x0 = t684;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t685;
    *(uint8_t*)0x0 = t685;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t686;
    *(uint8_t*)0x0 = t686;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t687;
    *(uint8_t*)0x0 = t687;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t688;
    *(uint8_t*)0x0 = t688;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t689;
    *(uint8_t*)0x0 = t689;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t690;
    *(uint8_t*)0x0 = t690;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t691;
    *(uint8_t*)0x0 = t691;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t692;
    *(uint8_t*)0x0 = t692;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t693;
    *(uint8_t*)0x0 = t693;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t694;
    *(uint8_t*)0x0 = t694;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t695;
    *(uint8_t*)0x0 = t695;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t696;
    *(uint8_t*)0x0 = t696;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t697;
    *(uint8_t*)0x0 = t697;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t698;
    *(uint8_t*)0x0 = t698;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t699;
    *(uint8_t*)0x0 = t699;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t700;
    *(uint8_t*)0x0 = t700;
```
