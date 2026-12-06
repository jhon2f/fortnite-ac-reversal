# Devirtualized pseudocode — chain driver_140412cb2

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140412cb2` |
| seed | `0xf79f94ea2412e9d0` |
| insns_emulated | `1367` |
| expected_insns | `1222` |
| halt_reason | `cpu_fault=3 (disasm='xgetbv' va=0x140272053)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x140272053` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1219 |
| raw mem_writes | 1633 |
| stmts after lifting | 2851 |
| constant-only writes before fold | 1589 |
| constant-only writes after fold  | 1589 |
| byte-stores coalesced | 162 |
| stmts killed by DCE | 994 |
| CSE duplicate RHS avoided | 25 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.08 |

## Final register state (meta.final_regs)

```
   rax = 0x306a9
   rcx = 0x0
   rdx = 0xbfebfbff
   r12 = 0x284e605932263a14
   r13 = 0x0
   rsp = 0x7fff001fee00
   rip = 0x140272053
```

## CSE common sub-expressions

```
    t1 = (v2869 - v2865)
    t2 = (v3043 - v3036)
    t3 = (v3053 + v3045)
    t4 = (v3036 + v2865)
    t5 = (v3078 + v3063)
    t6 = (v2873 - v3131)
    t7 = (v3146 + v3138)
    t8 = (v3131 + v2865)
    t9 = (v3160 + v3156)
   t10 = (v3402 * v2805)
   t11 = (v3416 & v3414)
   t12 = (v3389 + v3410)
   t13 = (v3425 & v3414)
   t14 = (v3441 >> 0x24)
   t15 = zext<?>(v3458)
   t16 = (v3459 << 0x24)
   t17 = (v3467 | v3427)
   t18 = (v3481 - v3474)
   t19 = (v3410 + v3559)
   t20 = (v3570 & v3414)
   t21 = zext<?>(v3600)
   t22 = (v3601 << 0x24)
   t23 = (v3609 | v3578)
   t24 = (v2871 - v3616)
   t25 = (v3657 * v3010)
   t26 = (v3663 >> 0x11)
   t27 = zext<?>(v3672)
   t28 = zext<?>(v3688)
   t29 = (v3696 >> 0x4)
   t30 = concat(extract<63:8>(v3698), (extract<7:0>(v3698) ^ extract<7:0>(v3688)))
   t31 = (v3723 >> 0x5)
   t32 = (v3732 >> 0x12)
   t33 = zext<?>(v3741)
   t34 = zext<?>(v3744)
   t35 = (v3752 >> 0x1)
   t36 = zext<?>(v3761)
   t37 = zext<?>(v3769)
   t38 = zext<?>(v3777)
   t39 = zext<?>(v3786)
   t40 = zext<?>(v3789)
   t41 = zext<?>(v3797)
   t42 = zext<?>(v3805)
   t43 = zext<?>(v3813)
   t44 = zext<?>(v3822)
   t45 = zext<?>(v3830)
   t46 = zext<?>(v3841)
   t47 = zext<?>(v3872)
   t48 = zext<?>(v3880)
   t49 = concat(0x0, (((~(v3924) & ~(v3928)) == 1) ? 0x1 : 0x0))
   t50 = (v3939 >> 0xc)
   t51 = zext<?>(v3948)
   t52 = zext<?>(v3951)
   t53 = zext<?>(v3959)
   t54 = zext<?>(v3962)
   t55 = zext<?>(v3970)
   t56 = zext<?>(v3995)
   t57 = zext<?>(v3998)
   t58 = zext<?>(v4015)
   t59 = zext<?>(v4023)
   t60 = zext<?>(v4031)
   t61 = zext<?>(v4034)
   t62 = zext<?>(v4042)
   t63 = zext<?>(v4045)
   t64 = zext<?>(v4053)
   t65 = zext<?>(v4061)
   t66 = zext<?>(v4069)
   t67 = zext<?>(v4072)
   t68 = zext<?>(v4080)
   t69 = zext<?>(v4083)
   t70 = zext<?>(v4091)
   t71 = zext<?>(v4099)
   t72 = zext<?>(v4107)
   t73 = (v4115 >> 0x7)
   t74 = zext<?>(v4135)
   t75 = zext<?>(v4143)
   t76 = zext<?>(v4146)
   t77 = zext<?>(v4154)
   t78 = zext<?>(v4157)
   t79 = zext<?>(v4165)
   t80 = zext<?>(v4168)
   t81 = zext<?>(v4176)
   t82 = zext<?>(v4185)
   t83 = zext<?>(v4188)
   t84 = zext<?>(v4196)
   t85 = zext<?>(v4204)
   t86 = zext<?>(v4207)
   t87 = zext<?>(v4215)
   t88 = zext<?>(v4218)
   t89 = zext<?>(v4226)
   t90 = zext<?>(v4234)
   t91 = zext<?>(v4237)
   t92 = zext<?>(v4245)
   t93 = zext<?>(v4253)
   t94 = zext<?>(v4272)
   t95 = zext<?>(v4280)
   t96 = zext<?>(v4289)
   t97 = zext<?>(v4302)
   t98 = concat(0x0, (((~(v4319) & ~(v4323)) == 1) ? 0x1 : 0x0))
   t99 = zext<?>(v4327)
  t100 = zext<?>(v4336)
  t101 = zext<?>(v4345)
  t102 = zext<?>(v4360)
  t103 = zext<?>(v4368)
  t104 = zext<?>(v4376)
  t105 = zext<?>(v4379)
  t106 = zext<?>(v4387)
  t107 = zext<?>(v4395)
  t108 = zext<?>(v4409)
  t109 = zext<?>(v4417)
  t110 = zext<?>(v4425)
  t111 = zext<?>(v4442)
  t112 = zext<?>(v4452)
  t113 = zext<?>(v4460)
  t114 = concat(extract<63:8>(v4461), (extract<7:0>(v3659) ^ extract<7:0>(v4452)))
  t115 = zext<?>(v4470)
  t116 = zext<?>(v4478)
  t117 = zext<?>(v4481)
  t118 = zext<?>(v4489)
  t119 = concat(extract<63:8>(v3941), (extract<7:0>(v3941) ^ extract<7:0>(v4489)))
  t120 = concat(extract<63:8>(v4461), ((extract<7:0>(v3659) ^ extract<7:0>(v4452)) << 0x7))
  t121 = concat(0x8bb4cb, (0xc | ((extract<7:0>(v3659) ^ extract<7:0>(v4452)) << 0x7)))
  t122 = concat(extract<63:8>(v3941), ((extract<7:0>(v3941) ^ extract<7:0>(v4489)) & 0x7f))
  t123 = concat(extract<63:8>(v3941), (((extract<7:0>(v3941) ^ extract<7:0>(v4489)) & 0x7f) | (0xc | ((extract<7:0>(v3659) ^ extract<7:0>(v4452)) << 0x7))))
  t124 = concat(0x8bb4cb, (((~(v4583) & ~(v4587)) == 1) ? 0x1 : 0x0))
  t125 = concat(extract<63:8>(v4281), ((v4596 == 1) ? 0x1 : 0x0))
  t126 = zext<?>(v4600)
  t127 = concat(extract<63:8>(v4601), ((((~(v3924) & ~(v3928)) == 1) ? 0x1 : 0x0) & ((v4596 == 1) ? 0x1 : 0x0)))
  t128 = concat(extract<63:8>(v4601), (((((~(v3924) & ~(v3928)) == 1) ? 0x1 : 0x0) & ((v4596 == 1) ? 0x1 : 0x0)) | (((~(v4583) & ~(v4587)) == 1) ? 0x1 : 0x0)))
  t129 = concat(extract<63:8>(v4281), (((~(v4619) & ~(v4623)) == 1) ? 0x1 : 0x0))
  t130 = concat(0xbda56a868bb4cb, ((v4632 == 1) ? 0x1 : 0x0))
  t131 = concat(0x0, ((((~(v4319) & ~(v4323)) == 1) ? 0x1 : 0x0) & ((v4632 == 1) ? 0x1 : 0x0)))
  t132 = concat(0x0, (((((~(v4319) & ~(v4323)) == 1) ? 0x1 : 0x0) & ((v4632 == 1) ? 0x1 : 0x0)) | (((~(v4619) & ~(v4623)) == 1) ? 0x1 : 0x0)))
  t133 = concat(0x0, ((((((~(v4319) & ~(v4323)) == 1) ? 0x1 : 0x0) & ((v4632 == 1) ? 0x1 : 0x0)) | (((~(v4619) & ~(v4623)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v4442)))
  t134 = zext<?>(v4658)
  t135 = concat(extract<63:16>(v4659), (zext<16>(((((((~(v4319) & ~(v4323)) == 1) ? 0x1 : 0x0) & ((v4632 == 1) ? 0x1 : 0x0)) | (((~(v4619) & ~(v4623)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v4442))) * 0x8b))
  t136 = concat(extract<63:8>(v3941), ((((extract<7:0>(v3941) ^ extract<7:0>(v4489)) & 0x7f) | (0xc | ((extract<7:0>(v3659) ^ extract<7:0>(v4452)) << 0x7))) + 0x68))
  t137 = concat(extract<63:8>(v3941), (((((extract<7:0>(v3941) ^ extract<7:0>(v4489)) & 0x7f) | (0xc | ((extract<7:0>(v3659) ^ extract<7:0>(v4452)) << 0x7))) + 0x68) + (((((~(v3924) & ~(v3928)) == 1) ? 0x1 : 0x0) & ((v4596 == 1) ? 0x1 : 0x0)) | (((~(v4583) & ~(v4587)) == 1) ? 0x1 : 0x0))))
  t138 = concat(extract<63:8>(v3941), ((((((extract<7:0>(v3941) ^ extract<7:0>(v4489)) & 0x7f) | (0xc | ((extract<7:0>(v3659) ^ extract<7:0>(v4452)) << 0x7))) + 0x68) + (((((~(v3924) & ~(v3928)) == 1) ? 0x1 : 0x0) & ((v4596 == 1) ? 0x1 : 0x0)) | (((~(v4583) & ~(v4587)) == 1) ? 0x1 : 0x0))) + extract<7:0>((zext<16>(((((((~(v4319) & ~(v4323)) == 1) ? 0x1 : 0x0) & ((v4632 == 1) ? 0x1 : 0x0)) | (((~(v4619) & ~(v4623)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v4442))) * 0x8b))))
  t139 = zext<?>(v4690)
  t140 = zext<?>(v4693)
  t141 = zext<?>(v4701)
  t142 = zext<?>(v4751)
  t143 = concat(v3024, v3025, v3026, v3027, v4764, v4765, v4766, v4767)
  t144 = (v5324 - v5337)
  t145 = (v5427 - v5365)
  t146 = (v5365 + v5337)
  t147 = (v5934 - v5936)
  t148 = (v5948 + v5938)
  t149 = (v5963 + v5955)
  t150 = (v5975 + v5938)
  t151 = (v5936 + v5990)
  t152 = (v5982 - v5990)
  t153 = (v6012 + v6004)
  t154 = (v6024 + v6002)
  t155 = (v7047 ^ v7043)
  t156 = (v7049 * v7043)
  t157 = (v7060 >> 0x3c)
  t158 = (v7069 >> 0x20)
  t159 = (v7071 >> (zext<64>(extract<7:0>(v7062)) & 0x3f))
  t160 = (v7078 ^ v7056)
  t161 = (v7095 * v7043)
  t162 = (v7108 ^ v7106)
  t163 = (v7110 * v7106)
  t164 = (v7121 >> 0x3c)
  t165 = (v7130 >> 0x20)
  t166 = (v7132 >> (zext<64>(extract<7:0>(v7123)) & 0x3f))
  t167 = (v7139 ^ v7117)
  t168 = (v7146 * v7106)
  t169 = (v7153 ^ v7102)
  t170 = (v7166 ^ v7164)
  t171 = (v7168 * v7164)
  t172 = (v7179 >> 0x3c)
  t173 = (v7188 >> 0x20)
  t174 = (v7190 >> (zext<64>(extract<7:0>(v7181)) & 0x3f))
  t175 = (v7204 ^ v7157)
  t176 = (v7197 ^ v7175)
  t177 = (v7213 * v7164)
  t178 = (v7220 ^ v7102)
  t179 = (v7231 ^ v7224)
  t180 = (v7233 | v7206)
  t181 = concat(0x0, ((v7275 == 1) ? 0x1 : 0x0))
  t182 = (v7281 ^ v7279)
  t183 = (v7283 * v7279)
  t184 = (v7294 >> 0x3c)
  t185 = (v7303 >> 0x20)
  t186 = (v7305 >> (zext<64>(extract<7:0>(v7296)) & 0x3f))
  t187 = concat(0x0, (((v7275 == 1) ? 0x1 : 0x0) & 0x1))
  t188 = (v7312 ^ v7290)
  t189 = (v7326 * v7279)
  t190 = (v7333 ^ v7102)
  t191 = concat(0x0, ((v7359 == 1) ? 0x1 : 0x0))
  t192 = (v7045 ^ v7363)
  t193 = (v7365 * v7363)
  t194 = (v7376 >> 0x3c)
  t195 = (v7385 >> 0x20)
  t196 = (v7387 >> (zext<64>(extract<7:0>(v7378)) & 0x3f))
  t197 = zext<?>(v7402)
  t198 = zext<?>(v7405)
  t199 = (v7394 ^ v7372)
  t200 = (v7413 * v7363)
  t201 = (v7420 ^ v7102)
  t202 = (v7442 - v6984)
  t203 = (v7444 - v7002)
  t204 = (v7460 - v7266)
  t205 = (v7476 + v7468)
  t206 = (v7478 * v7406)
  t207 = (v7528 + v7536)
  t208 = (v7569 + v7565)
  t209 = (v7571 + v7588)
  t210 = (v7588 - v7592)
  t211 = (v7596 + v7565)
  t212 = (v7565 - v7592)
  t213 = (v7615 + v7606)
  t214 = (v7631 + v7613)
  t215 = (v7623 - v7641)
  t216 = (v7653 + v7645)
  t217 = (v7596 + v7571)
  t218 = (v7592 + v7673)
  t219 = (v7613 + v2984)
  t220 = (v7685 - v7641)
  t221 = (v7663 - v7641)
  t222 = (v7677 + v7641)
  t223 = (v7731 - v7749)
  t224 = (v7739 + v7749)
  t225 = (v7769 + v7761)
  t226 = (v7753 * v7406)
  t227 = (v7771 + v7790)
  t228 = (v7819 - v7811)
  t229 = (v7821 + v7829)
  t230 = (v7947 - v7963)
  t231 = (v7967 * v7406)
  t232 = (v7985 + v7993)
  t233 = (v8035 & 0xffffffffffffff00)
  t234 = (v8044 | v8037)
  t235 = (v8072 | v8037)
  t236 = (v8081 * v8046)
  t237 = (v8046 * v8087)
  t238 = (v8083 + v8033)
  t239 = (v8087 * v8074)
  t240 = (v8083 - v8097)
  t241 = (v8101 + v8105)
  t242 = (v8097 + v8121)
  t243 = (v8089 + v8125)
  t244 = (v8093 - v8125)
  t245 = (v8201 + v8199)
  t246 = (v8074 * v8242)
  t247 = (v8244 + v8105)
  t248 = (v8248 - v8121)
  t249 = (v8199 - v8205)
  t250 = (v8278 + v8270)
  t251 = (v8242 * v8416)
  t252 = (v8418 + v8105)
  t253 = (v8422 - v8121)
  t254 = zext<?>(v8475)
  t255 = zext<?>(v8478)
  t256 = (v8438 + v8412)
  t257 = (v8446 - v8412)
  t258 = zext<?>(v8502)
  t259 = (v8494 * v7406)
  t260 = zext<?>(v8533)
  t261 = (v8510 + v8486)
  t262 = zext<?>(v8549)
  t263 = zext<?>(v8585)
  t264 = zext<?>(v8606)
  t265 = zext<?>(v8614)
  t266 = (v8619 * v8615)
  t267 = (v8205 + v8625)
  t268 = (v8635 - v8627)
  t269 = (v8637 + v8561)
  t270 = (v8621 + v8270)
  t271 = (v8653 - v8625)
  t272 = (v8681 + v8673)
  t273 = (v8691 - v8416)
  t274 = (v8701 | v8751)
  t275 = (v8762 * v8693)
  t276 = (v8769 + v8416)
  t277 = (v8806 * v8753)
  t278 = (v8826 + v8814)
  t279 = (v8270 + v3010)
  t280 = (v8855 - v8290)
  t281 = (v8871 - v8703)
  t282 = (v8879 + v8703)
  t283 = (v8903 + v8895)
  t284 = (v8887 * v8751)
  t285 = (v8905 + v8915)
  t286 = (v8966 + v7424)
  t287 = (v9034 + v9026)
  t288 = (v9036 * v8913)
  t289 = (v9062 + v9070)
  t290 = (v9130 * v8913)
  t291 = (v9174 + v9138)
  t292 = (v9190 + v9182)
  t293 = (v9192 + v7540)
  t294 = (v9507 * v9505)
  t295 = (v9513 >> 0x20)
  t296 = (v9522 >> 0x3c)
  t297 = (v9515 >> (zext<64>(extract<7:0>(v9524)) & 0x3f))
  t298 = (v9531 ^ v9509)
  t299 = (v9540 * v9505)
  t300 = (v9547 ^ v9503)
  t301 = (v9558 * v9551)
  t302 = (v9564 ^ v9560)
  t303 = concat(extract<63:8>(v9566), 0x0)
  t304 = concat(extract<63:8>(v9566), 0x8)
  t305 = extract<63:56>(v2048)
  t306 = extract<55:48>(v2048)
  t307 = extract<47:40>(v2048)
  t308 = extract<39:32>(v2048)
  t309 = extract<31:24>(v2048)
  t310 = extract<23:16>(v2048)
  t311 = extract<15:8>(v2048)
  t312 = extract<63:56>(v2050)
  t313 = extract<55:48>(v2050)
  t314 = extract<47:40>(v2050)
  t315 = extract<39:32>(v2050)
  t316 = extract<31:24>(v2050)
  t317 = extract<23:16>(v2050)
  t318 = extract<15:8>(v2050)
  t319 = extract<63:56>(v2054)
  t320 = extract<55:48>(v2054)
  t321 = extract<47:40>(v2054)
  t322 = extract<39:32>(v2054)
  t323 = extract<31:24>(v2054)
  t324 = extract<23:16>(v2054)
  t325 = extract<15:8>(v2054)
  t326 = extract<63:56>(v2058)
  t327 = extract<55:48>(v2058)
  t328 = extract<47:40>(v2058)
  t329 = extract<39:32>(v2058)
  t330 = extract<31:24>(v2058)
  t331 = extract<23:16>(v2058)
  t332 = extract<15:8>(v2058)
  t333 = extract<63:56>(v2056)
  t334 = extract<55:48>(v2056)
  t335 = extract<47:40>(v2056)
  t336 = extract<39:32>(v2056)
  t337 = extract<31:24>(v2056)
  t338 = extract<23:16>(v2056)
  t339 = extract<15:8>(v2056)
  t340 = extract<63:56>(v2051)
  t341 = extract<55:48>(v2051)
  t342 = extract<47:40>(v2051)
  t343 = extract<39:32>(v2051)
  t344 = extract<31:24>(v2051)
  t345 = extract<23:16>(v2051)
  t346 = extract<15:8>(v2051)
  t347 = extract<63:56>(v2053)
  t348 = extract<55:48>(v2053)
  t349 = extract<47:40>(v2053)
  t350 = extract<39:32>(v2053)
  t351 = extract<31:24>(v2053)
  t352 = extract<23:16>(v2053)
  t353 = extract<15:8>(v2053)
  t354 = extract<63:56>(v2055)
  t355 = extract<55:48>(v2055)
  t356 = extract<47:40>(v2055)
  t357 = extract<39:32>(v2055)
  t358 = extract<31:24>(v2055)
  t359 = extract<23:16>(v2055)
  t360 = extract<15:8>(v2055)
  t361 = extract<63:56>(v2057)
  t362 = extract<55:48>(v2057)
  t363 = extract<47:40>(v2057)
  t364 = extract<39:32>(v2057)
  t365 = extract<31:24>(v2057)
  t366 = extract<23:16>(v2057)
  t367 = extract<15:8>(v2057)
  t368 = extract<63:56>(v2403)
  t369 = extract<55:48>(v2403)
  t370 = extract<47:40>(v2403)
  t371 = extract<39:32>(v2403)
  t372 = extract<31:24>(v2403)
  t373 = extract<23:16>(v2403)
  t374 = extract<15:8>(v2403)
  t375 = extract<63:56>(v2059)
  t376 = extract<55:48>(v2059)
  t377 = extract<47:40>(v2059)
  t378 = extract<39:32>(v2059)
  t379 = extract<31:24>(v2059)
  t380 = extract<23:16>(v2059)
  t381 = extract<15:8>(v2059)
  t382 = extract<63:56>(v2049)
  t383 = extract<55:48>(v2049)
  t384 = extract<47:40>(v2049)
  t385 = extract<39:32>(v2049)
  t386 = extract<31:24>(v2049)
  t387 = extract<23:16>(v2049)
  t388 = extract<15:8>(v2049)
  t389 = extract<63:56>(v2805)
  t390 = extract<55:48>(v2805)
  t391 = extract<47:40>(v2805)
  t392 = extract<39:32>(v2805)
  t393 = extract<31:24>(v2805)
  t394 = extract<23:16>(v2805)
  t395 = extract<15:8>(v2805)
  t396 = extract<63:56>(v2818)
  t397 = extract<55:48>(v2818)
  t398 = extract<47:40>(v2818)
  t399 = extract<39:32>(v2818)
  t400 = extract<31:24>(v2818)
  t401 = extract<23:16>(v2818)
  t402 = extract<15:8>(v2818)
  t403 = extract<63:56>(v2930)
  t404 = extract<55:48>(v2930)
  t405 = extract<47:40>(v2930)
  t406 = extract<39:32>(v2930)
  t407 = extract<31:24>(v2930)
  t408 = extract<23:16>(v2930)
  t409 = extract<15:8>(v2930)
  t410 = extract<63:56>(v2958)
  t411 = extract<55:48>(v2958)
  t412 = extract<47:40>(v2958)
  t413 = extract<39:32>(v2958)
  t414 = extract<31:24>(v2958)
  t415 = extract<23:16>(v2958)
  t416 = extract<15:8>(v2958)
  t417 = extract<63:56>(v2984)
  t418 = extract<55:48>(v2984)
  t419 = extract<47:40>(v2984)
  t420 = extract<39:32>(v2984)
  t421 = extract<31:24>(v2984)
  t422 = extract<23:16>(v2984)
  t423 = extract<15:8>(v2984)
  t424 = extract<63:56>(v2997)
  t425 = extract<55:48>(v2997)
  t426 = extract<47:40>(v2997)
  t427 = extract<39:32>(v2997)
  t428 = extract<31:24>(v2997)
  t429 = extract<23:16>(v2997)
  t430 = extract<15:8>(v2997)
  t431 = extract<63:56>(v3010)
  t432 = extract<55:48>(v3010)
  t433 = extract<47:40>(v3010)
  t434 = extract<39:32>(v3010)
  t435 = extract<31:24>(v3010)
  t436 = extract<23:16>(v3010)
  t437 = extract<15:8>(v3010)
  t438 = extract<63:56>(v2865)
  t439 = extract<55:48>(v2865)
  t440 = extract<47:40>(v2865)
  t441 = extract<39:32>(v2865)
  t442 = extract<31:24>(v2865)
  t443 = extract<23:16>(v2865)
  t444 = extract<15:8>(v2865)
  t445 = (v3427 - v3418)
  t446 = ((0x7dcf304 + extract<31:0>(v3443)) + zext<?>(v3452))
  t447 = (v3578 - v3563)
  t448 = ((0x7dcf304 + extract<31:0>(v3443)) + zext<?>(v3594))
  t449 = extract<63:56>(v3616)
  t450 = extract<55:48>(v3616)
  t451 = extract<47:40>(v3616)
  t452 = extract<39:32>(v3616)
  t453 = extract<31:24>(v3616)
  t454 = extract<23:16>(v3616)
  t455 = extract<15:8>(v3616)
  t456 = extract<63:56>(v3642)
  t457 = extract<55:48>(v3642)
  t458 = extract<47:40>(v3642)
  t459 = extract<39:32>(v3642)
  t460 = extract<31:24>(v3642)
  t461 = extract<23:16>(v3642)
  t462 = extract<15:8>(v3642)
  t463 = extract<31:0>(v3665)
  t464 = extract<63:56>(v3665)
  t465 = extract<55:48>(v3665)
  t466 = extract<47:40>(v3665)
  t467 = extract<39:32>(v3665)
  t468 = extract<31:24>(v3665)
  t469 = extract<23:16>(v3665)
  t470 = extract<15:8>(v3665)
  t471 = (v3672 ^ extract<31:0>(v3659))
  t472 = extract<63:56>(v3698)
  t473 = extract<55:48>(v3698)
  t474 = extract<47:40>(v3698)
  t475 = extract<39:32>(v3698)
  t476 = extract<31:24>(v3698)
  t477 = extract<23:16>(v3698)
  t478 = extract<15:8>(v3698)
  t479 = extract<31:0>(v3734)
  t480 = (v3741 ^ extract<31:0>(v3725))
  t481 = (v3744 ^ extract<31:0>(v3754))
  t482 = (extract<31:0>(v3725) ^ extract<31:0>(v3754))
  t483 = (v3769 ^ extract<31:0>(v3734))
  t484 = (extract<7:0>(v3698) ^ extract<7:0>(v3688))
  t485 = zext<?>(v3785)
  t486 = (v3786 << 0x4)
  t487 = (v3761 ^ v3789)
  t488 = (v3777 ^ v3789)
  t489 = (v3797 + 0x68e465ae)
  t490 = (v3805 & 0x68e465ae)
  t491 = (v3822 + v3822)
  t492 = (v3813 - v3830)
  t493 = (v3813 & 0xfff)
  t494 = (v3841 & 0xfff)
  t495 = (0x5ae - extract<15:0>(v3872))
  t496 = extract<31:0>(v3930)
  t497 = extract<31:0>(v3941)
  t498 = (v3948 & 0x7f)
  t499 = extract<31:0>(v3659)
  t500 = (v3959 >> 0x1e)
  t501 = (v3962 ^ v3951)
  t502 = (v3995 << 0x5)
  t503 = (0x1c | v3998)
  t504 = (v4015 ^ v3970)
  t505 = (v4031 >> 0xd)
  t506 = (v4042 >> 0x8)
  t507 = (v4034 ^ extract<31:0>(v3659))
  t508 = (v4053 ^ v4045)
  t509 = extract<31:0>(v3675)
  t510 = (v4069 & 0x3)
  t511 = (v4080 >> 0x19)
  t512 = (v4072 ^ v4083)
  t513 = (v4091 ^ v4061)
  t514 = (v4099 ^ v4023)
  t515 = extract<63:56>(v4117)
  t516 = extract<55:48>(v4117)
  t517 = extract<47:40>(v4117)
  t518 = extract<39:32>(v4117)
  t519 = extract<31:24>(v4117)
  t520 = extract<23:16>(v4117)
  t521 = extract<15:8>(v4117)
  t522 = (extract<31:0>(v4117) ^ extract<31:0>(v3941))
  t523 = extract<31:0>((v3659 + v3659))
  t524 = (v4143 ^ v4135)
  t525 = (v4154 >> 0xb)
  t526 = (v4165 >> 0x10)
  t527 = (v4168 & 0x7)
  t528 = extract<7:0>(v4157)
  t529 = zext<?>(v4184)
  t530 = (v4176 ^ v4185)
  t531 = (v4188 ^ v4146)
  t532 = (v4204 << 0x6)
  t533 = (v4215 >> 0x1d)
  t534 = (v4218 ^ v4207)
  t535 = (v4234 >> 0x18)
  t536 = (v4226 ^ v4237)
  t537 = (v4245 ^ v4196)
  t538 = (v4253 & 0xd1c8c)
  t539 = (v4107 + extract<31:0>(v3930))
  t540 = (0x68e46 + v4280)
  t541 = (v4289 & 0xfff)
  t542 = (extract<15:0>(v3880) - extract<15:0>(v3872))
  t543 = (v4272 + extract<31:0>(v4325))
  t544 = (v4289 - v4327)
  t545 = (0xfff & v4336)
  t546 = extract<31:24>(v4345)
  t547 = extract<23:16>(v4345)
  t548 = extract<15:8>(v4345)
  t549 = (v4336 << 0xc)
  t550 = (v4360 | v3880)
  t551 = (v4376 >> 0x13)
  t552 = (v4379 ^ v4237)
  t553 = extract<63:56>(v3659)
  t554 = extract<55:48>(v3659)
  t555 = extract<47:40>(v3659)
  t556 = extract<39:32>(v3659)
  t557 = extract<31:24>(v3659)
  t558 = extract<23:16>(v3659)
  t559 = extract<15:8>(v3659)
  t560 = (v4395 >> 0x6)
  t561 = (v4409 ^ v4157)
  t562 = (v4417 ^ v4387)
  t563 = (v4425 & 0xd1)
  t564 = (extract<31:0>(v4450) ^ extract<31:0>(v3665))
  t565 = (v4083 ^ extract<31:0>(v4117))
  t566 = (v4478 >> 0x14)
  t567 = (v4481 ^ v4470)
  t568 = (0xe46 - extract<15:0>(v4302))
  t569 = (v4280 & 0xfff)
  t570 = (extract<15:0>(v4345) - extract<15:0>(v4302))
  t571 = (v4327 & 0xfff)
  t572 = extract<31:0>(v4650)
  t573 = ((((((extract<7:0>(v3941) ^ extract<7:0>(v4489)) & 0x7f) | (0xc | ((extract<7:0>(v3659) ^ extract<7:0>(v4452)) << 0x7))) + 0x68) + (((((~(v3924) & ~(v3928)) == 1) ? 0x1 : 0x0) & ((v4596 == 1) ? 0x1 : 0x0)) | (((~(v4583) & ~(v4587)) == 1) ? 0x1 : 0x0))) + extract<7:0>((zext<16>(((((((~(v4319) & ~(v4323)) == 1) ? 0x1 : 0x0) & ((v4632 == 1) ? 0x1 : 0x0)) | (((~(v4619) & ~(v4623)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v4442))) * 0x8b)))
  t574 = zext<?>(v4689)
  t575 = (v4690 << 0x18)
  t576 = (v4368 & 0xffffff)
  t577 = (v4701 | v4693)
  t578 = extract<31:24>(v4751)
  t579 = extract<23:16>(v4751)
  t580 = extract<15:8>(v4751)
  t581 = extract<63:56>(v6070)
  t582 = extract<55:48>(v6070)
  t583 = extract<47:40>(v6070)
  t584 = extract<39:32>(v6070)
  t585 = extract<31:24>(v6070)
  t586 = extract<23:16>(v6070)
  t587 = extract<15:8>(v6070)
  t588 = (v7337 - v7344)
  t589 = (((v7275 == 1) ? 0x1 : 0x0) & 0x1)
  t590 = zext<?>(v7401)
  t591 = (extract<31:0>(v7361) & v7402)
  t592 = extract<63:56>(v7424)
  t593 = extract<55:48>(v7424)
  t594 = extract<47:40>(v7424)
  t595 = extract<39:32>(v7424)
  t596 = extract<31:24>(v7424)
  t597 = extract<23:16>(v7424)
  t598 = extract<15:8>(v7424)
  t599 = extract<63:56>(v7540)
  t600 = extract<55:48>(v7540)
  t601 = extract<47:40>(v7540)
  t602 = extract<39:32>(v7540)
  t603 = extract<31:24>(v7540)
  t604 = extract<23:16>(v7540)
  t605 = extract<15:8>(v7540)
  t606 = extract<63:56>(v7406)
  t607 = extract<55:48>(v7406)
  t608 = extract<47:40>(v7406)
  t609 = extract<39:32>(v7406)
  t610 = extract<31:24>(v7405)
  t611 = extract<23:16>(v7405)
  t612 = extract<15:8>(v7405)
  t613 = extract<63:56>(v7548)
  t614 = extract<55:48>(v7548)
  t615 = extract<47:40>(v7548)
  t616 = extract<39:32>(v7548)
  t617 = extract<31:24>(v7548)
  t618 = extract<23:16>(v7548)
  t619 = extract<15:8>(v7548)
  t620 = extract<63:56>(v7794)
  t621 = extract<55:48>(v7794)
  t622 = extract<47:40>(v7794)
  t623 = extract<39:32>(v7794)
  t624 = extract<31:24>(v7794)
  t625 = extract<23:16>(v7794)
  t626 = extract<15:8>(v7794)
  t627 = extract<63:56>(v7997)
  t628 = extract<55:48>(v7997)
  t629 = extract<47:40>(v7997)
  t630 = extract<39:32>(v7997)
  t631 = extract<31:24>(v7997)
  t632 = extract<23:16>(v7997)
  t633 = extract<15:8>(v7997)
  t634 = extract<63:56>(v8290)
  t635 = extract<55:48>(v8290)
  t636 = extract<47:40>(v8290)
  t637 = extract<39:32>(v8290)
  t638 = extract<31:24>(v8290)
  t639 = extract<23:16>(v8290)
  t640 = extract<15:8>(v8290)
  t641 = extract<31:0>(v8473)
  t642 = (v8475 << 0x1)
  t643 = (v8478 ^ extract<31:0>(v8473))
  t644 = (v8502 >> 0xd)
  t645 = (v8533 ^ v8502)
  t646 = (v8549 << 0x1)
  t647 = extract<63:56>(v8541)
  t648 = extract<55:48>(v8541)
  t649 = extract<47:40>(v8541)
  t650 = extract<39:32>(v8541)
  t651 = extract<31:24>(v8541)
  t652 = extract<23:16>(v8541)
  t653 = extract<15:8>(v8541)
  t654 = (v8585 ^ v8549)
  t655 = extract<63:56>(v8773)
  t656 = extract<55:48>(v8773)
  t657 = extract<47:40>(v8773)
  t658 = extract<39:32>(v8773)
  t659 = extract<31:24>(v8773)
  t660 = extract<23:16>(v8773)
  t661 = extract<15:8>(v8773)
  t662 = extract<63:56>(v8834)
  t663 = extract<55:48>(v8834)
  t664 = extract<47:40>(v8834)
  t665 = extract<39:32>(v8834)
  t666 = extract<31:24>(v8834)
  t667 = extract<23:16>(v8834)
  t668 = extract<15:8>(v8834)
  t669 = extract<63:56>(v8919)
  t670 = extract<55:48>(v8919)
  t671 = extract<47:40>(v8919)
  t672 = extract<39:32>(v8919)
  t673 = extract<31:24>(v8919)
  t674 = extract<23:16>(v8919)
  t675 = extract<15:8>(v8919)
  t676 = extract<63:56>(v9074)
  t677 = extract<55:48>(v9074)
  t678 = extract<47:40>(v9074)
  t679 = extract<39:32>(v9074)
  t680 = extract<31:24>(v9074)
  t681 = extract<23:16>(v9074)
  t682 = extract<15:8>(v9074)
  t683 = extract<63:56>(v9270)
  t684 = extract<55:48>(v9270)
  t685 = extract<47:40>(v9270)
  t686 = extract<39:32>(v9270)
  t687 = extract<31:24>(v9270)
  t688 = extract<23:16>(v9270)
  t689 = extract<15:8>(v9270)
  t690 = extract<63:56>(v9246)
  t691 = extract<55:48>(v9246)
  t692 = extract<47:40>(v9246)
  t693 = extract<39:32>(v9246)
  t694 = extract<31:24>(v9246)
  t695 = extract<23:16>(v9246)
  t696 = extract<15:8>(v9246)
  t697 = extract<63:56>(v9268)
  t698 = extract<55:48>(v9268)
  t699 = extract<47:40>(v9268)
  t700 = extract<39:32>(v9268)
  t701 = extract<31:24>(v9268)
  t702 = extract<23:16>(v9268)
  t703 = extract<15:8>(v9268)
  t704 = extract<63:56>(v9254)
  t705 = extract<55:48>(v9254)
  t706 = extract<47:40>(v9254)
  t707 = extract<39:32>(v9254)
  t708 = extract<31:24>(v9254)
  t709 = extract<23:16>(v9254)
  t710 = extract<15:8>(v9254)
  t711 = extract<63:56>(v9286)
  t712 = extract<55:48>(v9286)
  t713 = extract<47:40>(v9286)
  t714 = extract<39:32>(v9286)
  t715 = extract<31:24>(v9286)
  t716 = extract<23:16>(v9286)
  t717 = extract<15:8>(v9286)
  t718 = extract<63:56>(v9284)
  t719 = extract<55:48>(v9284)
  t720 = extract<47:40>(v9284)
  t721 = extract<39:32>(v9284)
  t722 = extract<31:24>(v9284)
  t723 = extract<23:16>(v9284)
  t724 = extract<15:8>(v9284)
  t725 = (v9566 - 0x40)
  t726 = (v9566 - 0x320)
  t727 = extract<63:56>(v9501)
  t728 = extract<55:48>(v9501)
  t729 = extract<47:40>(v9501)
  t730 = extract<39:32>(v9501)
  t731 = extract<31:24>(v9501)
  t732 = extract<23:16>(v9501)
  t733 = extract<15:8>(v9501)
  t734 = extract<63:56>(v9566)
  t735 = extract<55:48>(v9566)
  t736 = extract<47:40>(v9566)
  t737 = extract<39:32>(v9566)
  t738 = extract<31:24>(v9566)
  t739 = extract<23:16>(v9566)
  t740 = extract<15:8>(v9566)
  t741 = extract<63:56>(v9503)
  t742 = extract<55:48>(v9503)
  t743 = extract<47:40>(v9503)
  t744 = extract<39:32>(v9503)
  t745 = extract<31:24>(v9503)
  t746 = extract<23:16>(v9503)
  t747 = extract<15:8>(v9503)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14013294e: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1414be889: mov rbp, rsp
    rbp = v2770;

    // 0x1414be893: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1414be89e: mov r8, qword ptr [r12 + 8]
    r8 = v2048;

    // 0x1414be8aa: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x1414be8c2: mov rbx, qword ptr [r12 + 0x198]
    rbx = v2731;

    // 0x1414be8dc: mov r9, qword ptr [r12 + 0xf8]
    r9 = v2053;

    // 0x1414be8eb: mov rax, rsi
    rax = v2867;

    // 0x1414be8ee: mov r11, rsi
    r11 = v2867;

    // 0x1414be8f1: sub rax, r9
    rax = t1;

    // 0x1414be8f4: mov rcx, rdx
    rcx = v2863;

    // 0x1414be8f7: mov r14, rdx
    r14 = v2863;

    // 0x1414be8fa: imul rcx, rax
    rcx = v2873;

    // 0x1414be926: mov rsi, qword ptr [r12 + 0x50]
    rsi = v2054;

    // 0x1414be932: mov rdi, qword ptr [r12 + 0xa8]
    rdi = v2315;

    // 0x1414be93a: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2390;

    // 0x1414be949: mov rsi, qword ptr [r12 + 0xe8]
    rsi = v2051;

    // 0x1414be958: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2406;

    // 0x1414be964: mov rsi, qword ptr [r12 + 0x100]
    rsi = v2055;

    // 0x1414be970: mov rsi, qword ptr [r12 + 0x158]
    rsi = v2059;

    // 0x1414be97c: mov r10, qword ptr [r12 + 0x170]
    r10 = v2049;

    // 0x1414be99c: mov rdx, rax
    rdx = v2873;

    // 0x1414be99f: sub rdx, rcx
    rdx = t2;

    // 0x1414be9ac: add rsi, rdx
    rsi = t3;

    // 0x1414be9af: imul rsi, r14
    rsi = v3055;

    // 0x1414be9b7: add rcx, r9
    rcx = t4;

    // 0x1414be9be: add rcx, rsi
    rcx = t5;

    // 0x1414be9ea: sub rax, rdx
    rax = t6;

    // 0x1414be9f7: add rcx, rax
    rcx = t7;

    // 0x1414be9fa: imul rcx, r14
    rcx = v3148;

    // 0x1414be9fe: add rdx, r9
    rdx = t8;

    // 0x1414bea01: add rdx, rcx
    rdx = t9;

    // 0x1414bea61: mov r15, rbx
    r15 = v2844;

    // 0x1414bea67: mov rsi, rdx
    rsi = v3287;

    // 0x1414bea71: mov rdx, r11
    rdx = v2871;

    // 0x1414bea77: mov rax, rdx
    rax = v3304;

    // 0x1414bea7a: mov r14, rdx
    r14 = v3304;

    // 0x1414bea91: mov rax, rsi
    rax = v3289;

    // 0x1414bea94: or rax, r9
    rax = v3219;

    // 0x1414bea97: imul rdx, rax
    rdx = v3337;

    // 0x1414bea9e: mov rbx, rdi
    rbx = v2943;

    // 0x1414bead3: imul rcx, r8
    rcx = t10;

    // 0x1414beae1: mov r8, rcx
    r8 = v3410;

    // 0x1414beae4: and r8, rdx
    r8 = t11;

    // 0x1414beae7: lea r9, [rdi + rcx]
    r9 = t12;

    // 0x1414beaeb: and r9, rdx
    r9 = t13;

    // 0x1414beaf2: mov rsi, rcx
    rsi = v3410;

    // 0x1414beaf5: shr rsi, 0x24
    rsi = t14;

    // 0x1414beafc: adc edi, esi
    rdi = t15;

    // 0x1414beafe: shl rdi, 0x24
    rdi = t16;

    // 0x1414beb02: or rdi, r9
    rdi = t17;

    // 0x1414beb05: mov r8, r11
    r8 = v2871;

    // 0x1414beb08: sub r8, rdi
    r8 = t18;

    // 0x1414beb0b: imul r8, rax
    r8 = v3483;

    // 0x1414beb24: mov r8, r14
    r8 = v3314;

    // 0x1414beb37: imul r9, rax
    r9 = v3529;

    // 0x1414beb4f: mov rdi, r8
    rdi = v3559;

    // 0x1414beb55: add rcx, r8
    rcx = t19;

    // 0x1414beb58: and rcx, rdx
    rcx = t20;

    // 0x1414beb62: adc r8d, esi
    r8 = t21;

    // 0x1414beb65: shl r8, 0x24
    r8 = t22;

    // 0x1414beb69: or r8, rcx
    r8 = t23;

    // 0x1414beb70: sub r11, r8
    r11 = t24;

    // 0x1414beb73: imul r11, rax
    r11 = v3634;

    // 0x1414beb85: imul r9, r10
    r9 = t25;

    // 0x1414beb89: mov rcx, r9
    rcx = v3659;

    // 0x1414beb8c: shr rcx, 0x11
    rcx = t26;

    // 0x1414beb90: mov eax, ecx
    rax = t27;

    // 0x1414beb92: mov r8, rcx
    r8 = v3665;

    // 0x1414beb9c: xor eax, r9d
    rax = t28;

    // 0x1414beb9f: mov rcx, r9
    rcx = v3659;

    // 0x1414beba2: shr rcx, 4
    rcx = t29;

    // 0x1414bebaa: xor cl, al
    rcx = t30;

    // 0x1414bebac: mov rax, r9
    rax = v3659;

    // 0x1414bebaf: shr rax, 5
    rax = t31;

    // 0x1414bebb3: mov rdx, r9
    rdx = v3659;

    // 0x1414bebb6: shr rdx, 0x12
    rdx = t32;

    // 0x1414bebba: mov ebx, edx
    rbx = t33;

    // 0x1414bebbc: xor ebx, eax
    rbx = t34;

    // 0x1414bebbe: mov rsi, r9
    rsi = v3659;

    // 0x1414bebc1: shr rsi, 1
    rsi = t35;

    // 0x1414bebc4: xor ebx, esi
    rbx = t36;

    // 0x1414bebc6: xor eax, esi
    rax = t37;

    // 0x1414bebc8: xor eax, edx
    rax = t38;

    // 0x1414bebca: movzx ecx, cl
    rcx = t39;

    // 0x1414bebcd: shl ecx, 4
    rcx = t40;

    // 0x1414bebd0: xor ebx, ecx
    rbx = t41;

    // 0x1414bebd2: xor eax, ecx
    rax = t42;

    // 0x1414bebd4: add ebx, r13d
    rbx = t43;

    // 0x1414bebd7: and eax, r13d
    rax = t44;

    // 0x1414bebda: add eax, eax
    rax = t45;

    // 0x1414bebdc: mov r14d, ebx
    r14 = t43;

    // 0x1414bebdf: sub ebx, eax
    rbx = t46;

    // 0x1414bebf2: and r14d, edx
    r14 = t47;

    // 0x1414bebf5: and ebx, edx
    rbx = t48;

    // 0x1414bec0f: seta cl
    rcx = t49;

    // 0x1414bec15: mov r13, r9
    r13 = v3659;

    // 0x1414bec18: shr r13, 0xc
    r13 = t50;

    // 0x1414bec1c: mov eax, r13d
    rax = t51;

    // 0x1414bec1f: and eax, 0x7f
    rax = t52;

    // 0x1414bec22: mov ecx, r9d
    rcx = t53;

    // 0x1414bec25: shr ecx, 0x1e
    rcx = t54;

    // 0x1414bec28: xor ecx, eax
    rcx = t55;

    // 0x1414bec31: mov edx, r9d
    rdx = t56;

    // 0x1414bec34: shl edx, 5
    rdx = t57;

    // 0x1414bec3d: or eax, edx
    rax = t58;

    // 0x1414bec3f: xor eax, ecx
    rax = t59;

    // 0x1414bec41: mov ecx, r9d
    rcx = t60;

    // 0x1414bec44: shr ecx, 0xd
    rcx = t61;

    // 0x1414bec47: mov edx, r9d
    rdx = t62;

    // 0x1414bec4a: shr edx, 8
    rdx = t63;

    // 0x1414bec4d: xor ecx, r9d
    rcx = t64;

    // 0x1414bec50: xor ecx, edx
    rcx = t65;

    // 0x1414bec52: mov edx, r8d
    rdx = t66;

    // 0x1414bec55: and edx, 3
    rdx = t67;

    // 0x1414bec58: mov r15d, r9d
    r15 = t68;

    // 0x1414bec5b: shr r15d, 0x19
    r15 = t69;

    // 0x1414bec5f: xor edx, r15d
    rdx = t70;

    // 0x1414bec62: xor edx, ecx
    rdx = t71;

    // 0x1414bec64: xor edx, eax
    rdx = t72;

    // 0x1414bec66: mov rax, r9
    rax = v3659;

    // 0x1414bec69: shr rax, 7
    rax = t73;

    // 0x1414bec74: xor eax, r13d
    rax = t74;

    // 0x1414bec77: lea ecx, [r9 + r9]
    rcx = t75;

    // 0x1414bec7b: xor ecx, eax
    rcx = t76;

    // 0x1414bec7d: mov edi, r9d
    rdi = t77;

    // 0x1414bec80: shr edi, 0xb
    rdi = t78;

    // 0x1414bec83: mov r8d, r9d
    r8 = t79;

    // 0x1414bec86: shr r8d, 0x10
    r8 = t80;

    // 0x1414bec8a: and r8d, 7
    r8 = t81;

    // 0x1414bec8e: movzx eax, dil
    rax = t82;

    // 0x1414bec92: xor r8d, eax
    r8 = t83;

    // 0x1414bec95: xor r8d, ecx
    r8 = t84;

    // 0x1414bec98: mov ecx, r9d
    rcx = t85;

    // 0x1414bec9b: shl ecx, 6
    rcx = t86;

    // 0x1414bec9e: mov r10d, r9d
    r10 = t87;

    // 0x1414beca1: shr r10d, 0x1d
    r10 = t88;

    // 0x1414beca5: xor r10d, ecx
    r10 = t89;

    // 0x1414beca8: mov esi, r9d
    rsi = t90;

    // 0x1414becab: shr esi, 0x18
    rsi = t91;

    // 0x1414becae: xor r10d, esi
    r10 = t92;

    // 0x1414becb1: xor r10d, r8d
    r10 = t93;

    // 0x1414becbd: and r10d, ecx
    r10 = t94;

    // 0x1414becc0: add edx, dword ptr [rbp - 8]
    rdx = t95;

    // 0x1414becc3: add r11d, edx
    r11 = t96;

    // 0x1414becc6: mov r12d, r11d
    r12 = t96;

    // 0x1414becce: and r12d, eax
    r12 = t97;

    // 0x1414becd7: seta cl
    rcx = t98;

    // 0x1414becda: add r10d, ecx
    r10 = t99;

    // 0x1414becdd: sub r11d, r10d
    r11 = t100;

    // 0x1414bece0: and eax, r11d
    rax = t101;

    // 0x1414bece6: shl r11d, 0xc
    r11 = t102;

    // 0x1414becea: or r11d, ebx
    r11 = t103;

    // 0x1414beced: mov ebx, r9d
    rbx = t104;

    // 0x1414becf0: shr ebx, 0x13
    rbx = t105;

    // 0x1414becf3: xor ebx, esi
    rbx = t106;

    // 0x1414becf5: mov r14d, r9d
    r14 = t107;

    // 0x1414becff: shr r14d, 6
    r14 = t108;

    // 0x1414bed03: xor r14d, edi
    r14 = t109;

    // 0x1414bed06: xor r14d, ebx
    r14 = t110;

    // 0x1414bed10: and r14d, r8d
    r14 = t111;

    // 0x1414bed13: mov rdi, qword ptr [rbp - 0x30]
    rdi = v3698;

    // 0x1414bed17: xor edi, dword ptr [rbp - 0x90]
    rdi = t112;

    // 0x1414bed1d: mov esi, r9d
    rsi = t113;

    // 0x1414bed20: xor sil, dil
    rsi = t114;

    // 0x1414bed23: xor r15d, dword ptr [rbp - 0x88]
    r15 = t115;

    // 0x1414bed2a: mov edi, r9d
    rdi = t116;

    // 0x1414bed2d: shr edi, 0x14
    rdi = t117;

    // 0x1414bed30: xor edi, r15d
    rdi = t118;

    // 0x1414bed33: xor r13b, dil
    r13 = t119;

    // 0x1414bed36: mov rax, qword ptr [rbp - 0x68]
    rax = v3285;

    // 0x1414bed43: shl sil, 7
    rsi = t120;

    // 0x1414bed4b: or dil, sil
    rdi = t121;

    // 0x1414bed4e: and r13b, 0x7f
    r13 = t122;

    // 0x1414bed52: or r13b, dil
    r13 = t123;

    // 0x1414bed67: seta dil
    rdi = t124;

    // 0x1414bed71: sete dl
    rdx = t125;

    // 0x1414bed74: mov r9d, dword ptr [rbp - 8]
    r9 = t126;

    // 0x1414bed78: and r9b, dl
    r9 = t127;

    // 0x1414bed7b: or r9b, dil
    r9 = t128;

    // 0x1414bed83: seta dl
    rdx = t129;

    // 0x1414bed8d: sete al
    rax = t130;

    // 0x1414bed90: and cl, al
    rcx = t131;

    // 0x1414bed92: or cl, dl
    rcx = t132;

    // 0x1414bed94: add cl, r14b
    rcx = t133;

    // 0x1414bed97: mov eax, ecx
    rax = t134;

    // 0x1414bed99: mul sil
    rax = t135;

    // 0x1414bed9c: add r13b, bl
    r13 = t136;

    // 0x1414bed9f: add r13b, r9b
    r13 = t137;

    // 0x1414beda2: add r13b, al
    r13 = t138;

    // 0x1414beda5: movzx eax, r13b
    rax = t139;

    // 0x1414beda9: shl eax, 0x18
    rax = t140;

    // 0x1414bedac: and r11d, 0xffffff
    r11 = t141;

    // 0x1414bedbd: mov r15, qword ptr [rbp - 0x48]
    r15 = v2971;

    // 0x1414bedc1: mov rdi, r15
    rdi = v4711;

    // 0x1414bedc4: xor rdi, rsi
    rdi = v4709;

    // 0x1414bedcb: mov rcx, rdi
    rcx = v4722;

    // 0x1414bedd2: mov rdx, rdi
    rdx = v4722;

    // 0x1414beddc: or r11d, eax
    r11 = t142;

    // 0x1414beddf: mov rax, qword ptr [rbp - 0x40]
    rax = v3616;

    // 0x1414bede3: mov rcx, qword ptr [rbp - 0x38]
    rcx = v3642;

    // 0x1414bedfc: mov rdi, r15
    rdi = v4711;

    // 0x1414bedff: xor rdi, rax
    rdi = v4781;

    // 0x1414bee06: mov rcx, rdi
    rcx = v4792;

    // 0x1414bee0d: mov rsi, rdi
    rsi = v4792;

    // 0x1414bee2b: mov r9, r15
    r9 = v4711;

    // 0x1414bee2e: xor r9, r8
    r9 = v4839;

    // 0x1414bee35: mov rcx, r9
    rcx = v4850;

    // 0x1414bee3c: mov rax, r9
    rax = v4850;

    // 0x1414bee67: mov r8, r15
    r8 = v4711;

    // 0x1414bee6a: xor r8, rsi
    r8 = v4906;

    // 0x1414bee71: mov rcx, r8
    rcx = v4917;

    // 0x1414bee78: mov r9, r8
    r9 = v4917;

    // 0x1414beea0: mov r14, qword ptr [rbp - 0x68]
    r14 = v3285;

    // 0x1414beeae: mov r8, qword ptr [rbp - 0xa8]
    r8 = v2943;

    // 0x1414beeb8: mov rsi, r13
    rsi = v4981;

    // 0x1414beef3: or r10, rdi
    r10 = v4881;

    // 0x1414bef08: imul rsi, r9
    rsi = v5001;

    // 0x1414bef3a: mov rdi, r13
    rdi = v4981;

    // 0x1414bef6a: add r11, rbx
    r11 = v5194;

    // 0x1414bef6d: mov rdi, qword ptr [rbp - 0x20]
    rdi = v2883;

    // 0x1414bef71: imul r9, rdi
    r9 = v5129;

    // 0x1414bef85: mov rax, qword ptr [rbp - 0x10]
    rax = v3304;

    // 0x1414bef8c: mov r11, qword ptr [rbp - 0x18]
    r11 = v3255;

    // 0x1414bef90: imul rbx, r11
    rbx = v5226;

    // 0x1414befa7: mov r10, r8
    r10 = v4979;

    // 0x1414befb6: imul rax, qword ptr [rbp - 0x28]
    rax = v5268;

    // 0x1414befc8: mov rax, qword ptr [rsi + rcx]
    rax = t143;

    // 0x1414befda: sub rax, rcx
    rax = t144;

    // 0x1414befdd: mov r9, rdi
    r9 = v5210;

    // 0x1414befe0: mov rsi, rdi
    rsi = v5210;

    // 0x1414befe3: or rsi, qword ptr [rbp - 8]
    rsi = v5349;

    // 0x1414befe7: or rsi, r12
    rsi = v5351;

    // 0x1414befea: imul rsi, rax
    rsi = v5339;

    // 0x1414befee: mov rdi, qword ptr [rbp - 0x68]
    rdi = v3285;

    // 0x1414bf00e: mov r8, rbx
    r8 = v5419;

    // 0x1414bf011: sub r8, rsi
    r8 = t145;

    // 0x1414bf014: add rsi, rcx
    rsi = t146;

    // 0x1414bf017: imul r8, r11
    r8 = v5429;

    // 0x1414bf02e: mov rax, r10
    rax = v5276;

    // 0x1414bf044: mov r15, qword ptr [rbp - 0x38]
    r15 = v5086;

    // 0x1414bf048: imul r8, r15
    r8 = v5490;

    // 0x1414bf04c: mov rsi, rbx
    rsi = v5419;

    // 0x1414bf055: mov r10, r9
    r10 = v5347;

    // 0x1414bf058: imul rsi, r9
    rsi = v5506;

    // 0x1414bf05c: mov r9, qword ptr [rbp - 0xb0]
    r9 = v2911;

    // 0x1414bf084: imul r8, r15
    r8 = v5560;

    // 0x1414bf088: mov rsi, rbx
    rsi = v5419;

    // 0x1414bf091: imul rsi, r10
    rsi = v5574;

    // 0x1414bf0cd: mov r10, qword ptr [rbp - 0xa0]
    r10 = v2945;

    // 0x1414bf11f: add r9, r8
    r9 = v5730;

    // 0x1414bf122: imul rsi, r15
    rsi = v5691;

    // 0x1414bf126: mov rcx, rbx
    rcx = v5419;

    // 0x1414bf129: mov r11, rbx
    r11 = v5419;

    // 0x1414bf12f: mov rbx, qword ptr [rbp - 0x20]
    rbx = v2883;

    // 0x1414bf133: imul rcx, rbx
    rcx = v5754;

    // 0x1414bf13d: mov r8, rcx
    r8 = v5764;

    // 0x1414bf15d: imul r12, r15
    r12 = v5624;

    // 0x1414bf182: mov r8, qword ptr [rbp - 0x18]
    r8 = v3255;

    // 0x1414bf186: imul rcx, r8
    rcx = v5788;

    // 0x1414bf1a1: mov r12, r13
    r12 = v5924;

    // 0x1414bf1a4: mov rax, r10
    rax = v5643;

    // 0x1414bf1a7: mov r9, qword ptr [rbp - 0x60]
    r9 = v2865;

    // 0x1414bf1ab: sub rax, r9
    rax = t147;

    // 0x1414bf1bb: add rcx, rax
    rcx = t148;

    // 0x1414bf1c8: add rsi, rcx
    rsi = t149;

    // 0x1414bf1d8: add rcx, rax
    rcx = t150;

    // 0x1414bf1db: imul rsi, r8
    rsi = v5965;

    // 0x1414bf1df: add r9, rsi
    r9 = t151;

    // 0x1414bf1e2: mov r10, r9
    r10 = v5994;

    // 0x1414bf1e5: sub rcx, rsi
    rcx = t152;

    // 0x1414bf1f2: add r14, rcx
    r14 = t153;

    // 0x1414bf1f5: mov r11, qword ptr [rbp - 0x28]
    r11 = v3219;

    // 0x1414bf1f9: imul r14, r11
    r14 = v6014;

    // 0x1414bf207: mov rax, qword ptr [rbp - 0x48]
    rax = v2971;

    // 0x1414bf20b: mov r9, rax
    r9 = v6030;

    // 0x1414bf20e: xor r9, rsi
    r9 = v6028;

    // 0x1414bf215: mov rcx, r9
    rcx = v6041;

    // 0x1414bf21c: mov r8, r9
    r8 = v6041;

    // 0x1414bf226: add r14, r10
    r14 = t154;

    // 0x1414bf23e: mov r10, qword ptr [rbp - 8]
    r10 = v5033;

    // 0x1414bf242: or r10, rcx
    r10 = v6098;

    // 0x1414bf245: or r10, qword ptr [rbp - 0x40]
    r10 = v6118;

    // 0x1414bf257: mov rbx, rax
    rbx = v6030;

    // 0x1414bf25a: mov rdi, rax
    rdi = v6030;

    // 0x1414bf25d: xor rbx, r9
    rbx = v6143;

    // 0x1414bf264: mov rcx, rbx
    rcx = v6156;

    // 0x1414bf26b: mov rdx, rbx
    rdx = v6156;

    // 0x1414bf27f: mov rsi, rax
    rsi = v6030;

    // 0x1414bf282: xor rsi, r15
    rsi = v6185;

    // 0x1414bf289: mov rcx, rsi
    rcx = v6196;

    // 0x1414bf290: mov rax, rsi
    rax = v6196;

    // 0x1414bf2c2: mov rsi, rdi
    rsi = v6147;

    // 0x1414bf2c5: mov r15, rdi
    r15 = v6147;

    // 0x1414bf2c8: xor rsi, rdx
    rsi = v6263;

    // 0x1414bf2cf: mov rcx, rsi
    rcx = v6276;

    // 0x1414bf2d6: mov rbx, rsi
    rbx = v6276;

    // 0x1414bf2f7: mov r13, qword ptr [rbp - 0x58]
    r13 = v5817;

    // 0x1414bf2fb: mov rdx, qword ptr [rbp - 0x20]
    rdx = v2883;

    // 0x1414bf2ff: imul r13, rdx
    r13 = v6332;

    // 0x1414bf303: imul r12, r11
    r12 = v5932;

    // 0x1414bf307: mov r11, r12
    r11 = v6340;

    // 0x1414bf317: imul rdi, r10
    rdi = v6348;

    // 0x1414bf32d: mov r9, r15
    r9 = v6267;

    // 0x1414bf330: mov r10, r15
    r10 = v6267;

    // 0x1414bf333: xor r9, rsi
    r9 = v6376;

    // 0x1414bf33a: mov rcx, r9
    rcx = v6389;

    // 0x1414bf341: mov r15, r9
    r15 = v6389;

    // 0x1414bf371: mov r9, r10
    r9 = v6380;

    // 0x1414bf374: xor r9, rsi
    r9 = v6455;

    // 0x1414bf37b: mov rcx, r9
    rcx = v6466;

    // 0x1414bf382: mov r10, r9
    r10 = v6466;

    // 0x1414bf3a3: mov rax, qword ptr [rbp - 0xd0]
    rax = v2792;

    // 0x1414bf3b4: mov rax, r10
    rax = v6526;

    // 0x1414bf3c4: mov rsi, qword ptr [rbp - 0x50]
    rsi = v5168;

    // 0x1414bf3c8: mov r15, rsi
    r15 = v6585;

    // 0x1414bf3cb: xor r15, rbx
    r15 = v6583;

    // 0x1414bf3d2: mov rcx, r15
    rcx = v6596;

    // 0x1414bf3d9: mov r9, r15
    r9 = v6596;

    // 0x1414bf401: mov rbx, rsi
    rbx = v6585;

    // 0x1414bf404: xor rbx, rax
    rbx = v6646;

    // 0x1414bf40b: mov rcx, rbx
    rcx = v6657;

    // 0x1414bf412: mov r15, rbx
    r15 = v6657;

    // 0x1414bf451: mov rax, rsi
    rax = v6585;

    // 0x1414bf454: xor rax, rdx
    rax = v6748;

    // 0x1414bf45b: mov rcx, rax
    rcx = v6759;

    // 0x1414bf462: mov r15, rax
    r15 = v6759;

    // 0x1414bf46c: mov rcx, qword ptr [rbp - 0x10]
    rcx = v5653;

    // 0x1414bf470: mov r10, qword ptr [rbp - 0x30]
    r10 = v5838;

    // 0x1414bf479: mov rcx, qword ptr [rbp - 0x80]
    rcx = v5895;

    // 0x1414bf498: mov r11, rax
    r11 = v6836;

    // 0x1414bf4ac: mov rdx, rsi
    rdx = v6585;

    // 0x1414bf4af: xor rdx, rax
    rdx = v6856;

    // 0x1414bf4b6: mov rcx, rdx
    rcx = v6867;

    // 0x1414bf4bd: mov r10, rdx
    r10 = v6867;

    // 0x1414bf4f0: mov rax, qword ptr [rbp - 0x18]
    rax = v3255;

    // 0x1414bf4fd: add r8, r12
    r8 = v6565;

    // 0x1414bf50d: imul r14, rcx
    r14 = v6994;

    // 0x1414bf52d: add rbx, r10
    rbx = v7019;

    // 0x1414bf53a: mov rsi, qword ptr [rbp - 0x78]
    rsi = v2997;

    // 0x1414bf53e: mov r15, rsi
    r15 = v7045;

    // 0x1414bf541: xor r15, rdx
    r15 = t155;

    // 0x1414bf544: imul r15, rdx
    r15 = t156;

    // 0x1414bf548: mov rcx, r15
    rcx = v7056;

    // 0x1414bf54b: shr rcx, 0x3c
    rcx = t157;

    // 0x1414bf54f: mov r11, r15
    r11 = v7056;

    // 0x1414bf552: shr r11, 0x20
    r11 = t158;

    // 0x1414bf556: shr r11, cl
    r11 = t159;

    // 0x1414bf566: xor r11, r15
    r11 = t160;

    // 0x1414bf569: imul r11, rdx
    r11 = t161;

    // 0x1414bf577: mov r15, rsi
    r15 = v7045;

    // 0x1414bf57a: xor r15, rdx
    r15 = t162;

    // 0x1414bf57d: imul r15, rdx
    r15 = t163;

    // 0x1414bf581: mov rcx, r15
    rcx = v7117;

    // 0x1414bf584: shr rcx, 0x3c
    rcx = t164;

    // 0x1414bf588: mov rbx, r15
    rbx = v7117;

    // 0x1414bf58b: shr rbx, 0x20
    rbx = t165;

    // 0x1414bf58f: shr rbx, cl
    rbx = t166;

    // 0x1414bf592: xor rbx, r15
    rbx = t167;

    // 0x1414bf595: imul rbx, rdx
    rbx = t168;

    // 0x1414bf599: xor rbx, r11
    rbx = t169;

    // 0x1414bf5a6: mov r15, rsi
    r15 = v7045;

    // 0x1414bf5a9: xor r15, rdx
    r15 = t170;

    // 0x1414bf5ac: imul r15, rdx
    r15 = t171;

    // 0x1414bf5b0: mov rcx, r15
    rcx = v7175;

    // 0x1414bf5b3: shr rcx, 0x3c
    rcx = t172;

    // 0x1414bf5b7: mov r13, r15
    r13 = v7175;

    // 0x1414bf5ba: shr r13, 0x20
    r13 = t173;

    // 0x1414bf5be: shr r13, cl
    r13 = t174;

    // 0x1414bf5cb: xor rcx, rbx
    rcx = t175;

    // 0x1414bf5ce: xor r13, r15
    r13 = t176;

    // 0x1414bf5d1: imul r13, rdx
    r13 = t177;

    // 0x1414bf5d5: xor r13, r11
    r13 = t178;

    // 0x1414bf5e2: xor rdx, r13
    rdx = t179;

    // 0x1414bf5e5: mov r12, qword ptr [rbp - 0x68]
    r12 = v3285;

    // 0x1414bf5ec: mov rax, qword ptr [rbp - 0x28]
    rax = v3219;

    // 0x1414bf5f9: imul r9, rbx
    r9 = v7087;

    // 0x1414bf5fd: or rdx, rcx
    rdx = t180;

    // 0x1414bf600: sete bl
    rbx = t181;

    // 0x1414bf60d: mov r15, rsi
    r15 = v7045;

    // 0x1414bf610: xor r15, rdx
    r15 = t182;

    // 0x1414bf613: imul r15, rdx
    r15 = t183;

    // 0x1414bf617: mov rcx, r15
    rcx = v7290;

    // 0x1414bf61a: shr rcx, 0x3c
    rcx = t184;

    // 0x1414bf61e: mov r13, r15
    r13 = v7290;

    // 0x1414bf621: shr r13, 0x20
    r13 = t185;

    // 0x1414bf625: shr r13, cl
    r13 = t186;

    // 0x1414bf628: and bl, al
    rbx = t187;

    // 0x1414bf62a: xor r13, r15
    r13 = t188;

    // 0x1414bf62d: imul r13, rdx
    r13 = t189;

    // 0x1414bf631: xor r13, r11
    r13 = t190;

    // 0x1414bf644: sete r15b
    r15 = t191;

    // 0x1414bf652: xor rsi, rdx
    rsi = t192;

    // 0x1414bf655: imul rsi, rdx
    rsi = t193;

    // 0x1414bf659: mov rcx, rsi
    rcx = v7372;

    // 0x1414bf65c: shr rcx, 0x3c
    rcx = t194;

    // 0x1414bf660: mov rax, rsi
    rax = v7372;

    // 0x1414bf663: shr rax, 0x20
    rax = t195;

    // 0x1414bf667: shr rax, cl
    rax = t196;

    // 0x1414bf66a: movzx ecx, bl
    rcx = t197;

    // 0x1414bf66d: and r15d, ecx
    r15 = t198;

    // 0x1414bf670: xor rax, rsi
    rax = t199;

    // 0x1414bf673: imul rax, rdx
    rax = t200;

    // 0x1414bf677: xor rax, r11
    rax = t201;

    // 0x1414bf67e: mov rcx, rax
    rcx = v7424;

    // 0x1414bf681: sub rcx, r8
    rcx = t202;

    // 0x1414bf684: sub rcx, r14
    rcx = t203;

    // 0x1414bf687: sub rcx, r10
    rcx = v7452;

    // 0x1414bf68a: sub rcx, r9
    rcx = t204;

    // 0x1414bf697: add rdx, rcx
    rdx = t205;

    // 0x1414bf69e: add rdi, qword ptr [rbp - 0xe0]
    rdi = v7486;

    // 0x1414bf6a8: add rdi, r10
    rdi = v7502;

    // 0x1414bf6bb: imul rdx, r15
    rdx = t206;

    // 0x1414bf6bf: add rax, rdx
    rax = t207;

    // 0x1414bf6c2: mov rbx, rax
    rbx = v7540;

    // 0x1414bf6d3: mov r8, qword ptr [rbp - 0xa0]
    r8 = v2945;

    // 0x1414bf6de: mov r9, qword ptr [rbp - 0xf8]
    r9 = v2805;

    // 0x1414bf6e5: add r9, rdi
    r9 = t208;

    // 0x1414bf6e8: mov r13, qword ptr [rbp - 0x20]
    r13 = v6497;

    // 0x1414bf6ec: or r13, qword ptr [rbp - 8]
    r13 = v6125;

    // 0x1414bf6fa: lea rcx, [r9 + rax]
    rcx = t209;

    // 0x1414bf6fe: imul rcx, r13
    rcx = v7590;

    // 0x1414bf702: sub rax, rcx
    rax = t210;

    // 0x1414bf712: lea rdx, [rax + rdi]
    rdx = t211;

    // 0x1414bf716: sub rdi, rcx
    rdi = t212;

    // 0x1414bf719: add rdi, rsi
    rdi = t213;

    // 0x1414bf71c: mov r10, qword ptr [rbp - 0x90]
    r10 = v5324;

    // 0x1414bf723: add r10, rdx
    r10 = t214;

    // 0x1414bf726: imul r10, qword ptr [rbp - 0x30]
    r10 = v7633;

    // 0x1414bf72b: sub rdi, r10
    rdi = t215;

    // 0x1414bf738: add rsi, rdi
    rsi = t216;

    // 0x1414bf73b: add rax, r9
    rax = t217;

    // 0x1414bf74c: add rcx, rdi
    rcx = t218;

    // 0x1414bf74f: add rdx, qword ptr [rbp - 0x70]
    rdx = t219;

    // 0x1414bf753: sub rdx, r10
    rdx = t220;

    // 0x1414bf756: sub rax, r10
    rax = t221;

    // 0x1414bf759: add rcx, r10
    rcx = t222;

    // 0x1414bf75c: mov rdi, qword ptr [rbp - 0x10]
    rdi = v7006;

    // 0x1414bf764: sub rdx, rsi
    rdx = v7693;

    // 0x1414bf767: sub rax, rsi
    rax = v7701;

    // 0x1414bf76a: add rcx, rsi
    rcx = v7709;

    // 0x1414bf76d: mov r14, qword ptr [rbp - 0x18]
    r14 = v7253;

    // 0x1414bf771: imul rdx, r14
    rdx = v7723;

    // 0x1414bf775: sub rax, rdx
    rax = t223;

    // 0x1414bf778: add rcx, rdx
    rcx = t224;

    // 0x1414bf785: add rdx, rcx
    rdx = t225;

    // 0x1414bf78c: imul rax, r15
    rax = t226;

    // 0x1414bf790: add rdx, rax
    rdx = t227;

    // 0x1414bf7a7: mov r8, qword ptr [rbp - 0x110]
    r8 = v2818;

    // 0x1414bf7ae: sub r8, rax
    r8 = t228;

    // 0x1414bf7bb: add r8, rcx
    r8 = t229;

    // 0x1414bf7be: mov r9, qword ptr [rbp - 0x100]
    r9 = v3287;

    // 0x1414bf7c5: or r9, rdi
    r9 = v7717;

    // 0x1414bf7ca: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v6916;

    // 0x1414bf7d8: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v2673;

    // 0x1414bf7ea: mov rdx, qword ptr [rbp - 0x60]
    rdx = v6735;

    // 0x1414bf7f0: or rdx, r9
    rdx = v7841;

    // 0x1414bf7fb: mov rsi, qword ptr [rbp - 0x118]
    rsi = v2831;

    // 0x1414bf805: sub rsi, rdx
    rsi = v7923;

    // 0x1414bf80b: sub r8, rdx
    r8 = v7831;

    // 0x1414bf80e: add rdx, rax
    rdx = v7811;

    // 0x1414bf811: imul rsi, r14
    rsi = v7939;

    // 0x1414bf815: sub r8, rsi
    r8 = t230;

    // 0x1414bf828: imul r8, r15
    r8 = t231;

    // 0x1414bf82c: add rax, r8
    rax = t232;

    // 0x1414bf83a: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v2930;

    // 0x1414bf841: mov rdx, rsi
    rdx = v8033;

    // 0x1414bf844: and rdx, 0xffffffffffffff00
    rdx = t233;

    // 0x1414bf84f: or r14, rdx
    r14 = t234;

    // 0x1414bf855: mov rdi, r12
    rdi = v7240;

    // 0x1414bf860: or r9, rdx
    r9 = t235;

    // 0x1414bf86d: imul r12, r14
    r12 = t236;

    // 0x1414bf87b: imul r14, r10
    r14 = t237;

    // 0x1414bf87f: lea r11, [r12 + rsi]
    r11 = t238;

    // 0x1414bf883: mov rax, qword ptr [rbp - 0x38]
    rax = v5086;

    // 0x1414bf887: imul rax, r11
    rax = v8093;

    // 0x1414bf88b: imul r10, r9
    r10 = t239;

    // 0x1414bf88f: sub r12, rax
    r12 = t240;

    // 0x1414bf892: add r10, r12
    r10 = t241;

    // 0x1414bf895: imul r10, qword ptr [rbp - 0x88]
    r10 = v8113;

    // 0x1414bf89d: add rax, r10
    rax = t242;

    // 0x1414bf8a0: add r14, rax
    r14 = t243;

    // 0x1414bf8a3: sub r11, rax
    r11 = t244;

    // 0x1414bf8a6: mov rdx, qword ptr [rbp - 0x98]
    rdx = v2891;

    // 0x1414bf8ad: mov rax, qword ptr [rbp - 0x48]
    rax = v2971;

    // 0x1414bf8df: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v3010;

    // 0x1414bf8e6: lea r15, [rdx + r8]
    r15 = t245;

    // 0x1414bf8ea: imul r15, r13
    r15 = v8203;

    // 0x1414bf8ee: imul r13, rsi
    r13 = v8163;

    // 0x1414bf910: imul r9, rsi
    r9 = t246;

    // 0x1414bf914: add r9, r12
    r9 = t247;

    // 0x1414bf917: sub r9, r10
    r9 = t248;

    // 0x1414bf91a: mov rcx, qword ptr [rbp - 0x20]
    rcx = v6497;

    // 0x1414bf922: sub r8, r15
    r8 = t249;

    // 0x1414bf925: mov rax, qword ptr [rbp - 0x70]
    rax = v2984;

    // 0x1414bf929: add rax, r8
    rax = t250;

    // 0x1414bf92c: mov rbx, qword ptr [rbp - 0x30]
    rbx = v6959;

    // 0x1414bf930: imul rax, rbx
    rax = v8280;

    // 0x1414bf942: imul rdx, qword ptr [rbp - 8]
    rdx = v8305;

    // 0x1414bf95f: sub rdx, rax
    rdx = v8307;

    // 0x1414bf96f: mov rax, rbx
    rax = v8288;

    // 0x1414bf972: imul rcx, rbx
    rcx = v8346;

    // 0x1414bf97a: mov rbx, qword ptr [rbp - 0x10]
    rbx = v7006;

    // 0x1414bf97e: or rax, rbx
    rax = v8354;

    // 0x1414bf981: mov rcx, qword ptr [rbp - 0x28]
    rcx = v8223;

    // 0x1414bf985: imul rcx, rax
    rcx = v8380;

    // 0x1414bf991: sub r11, r9
    r11 = v8141;

    // 0x1414bf994: imul r11, rax
    r11 = v8404;

    // 0x1414bf998: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v2930;

    // 0x1414bf99f: imul rsi, rdi
    rsi = t251;

    // 0x1414bf9a3: add rsi, r12
    rsi = t252;

    // 0x1414bf9a6: sub rsi, r10
    rsi = t253;

    // 0x1414bf9a9: add r14, r9
    r14 = v8133;

    // 0x1414bf9ac: sub rsi, r9
    rsi = v8430;

    // 0x1414bf9af: mov r12, qword ptr [rbp - 0x68]
    r12 = v3285;

    // 0x1414bf9bc: mov r9, qword ptr [rbp - 0x108]
    r9 = v3659;

    // 0x1414bf9c3: mov eax, r9d
    rax = t254;

    // 0x1414bf9c6: shl eax, cl
    rax = t255;

    // 0x1414bf9c8: add r14, r11
    r14 = t256;

    // 0x1414bf9cb: sub rsi, r11
    rsi = t257;

    // 0x1414bf9ce: xor eax, r9d
    rax = t258;

    // 0x1414bf9d1: imul rsi, qword ptr [rbp - 0x78]
    rsi = t259;

    // 0x1414bf9df: mov r9d, eax
    r9 = t258;

    // 0x1414bf9e2: shr r9d, cl
    r9 = t260;

    // 0x1414bf9e5: add rsi, r14
    rsi = t261;

    // 0x1414bf9e8: xor r9d, eax
    r9 = t262;

    // 0x1414bf9f5: mov rcx, r12
    rcx = v8454;

    // 0x1414bfa01: mov r11d, r9d
    r11 = t262;

    // 0x1414bfa04: shl r11d, cl
    r11 = t263;

    // 0x1414bfa07: mov r10, qword ptr [rbp - 0xb8]
    r10 = v2673;

    // 0x1414bfa12: xor r11d, r9d
    r11 = t264;

    // 0x1414bfa15: ror r11d, 1
    r11 = t265;

    // 0x1414bfa22: imul r9, r11
    r9 = t266;

    // 0x1414bfa26: mov rsi, qword ptr [rbp - 0x70]
    rsi = v8290;

    // 0x1414bfa2a: add r15, rsi
    r15 = t267;

    // 0x1414bfa2d: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v2943;

    // 0x1414bfa34: sub rcx, r15
    rcx = t268;

    // 0x1414bfa37: add rcx, rax
    rcx = t269;

    // 0x1414bfa3a: add r9, r8
    r9 = t270;

    // 0x1414bfa3d: sub r9, rsi
    r9 = t271;

    // 0x1414bfa44: sub rcx, r9
    rcx = v8645;

    // 0x1414bfa51: add r11, rcx
    r11 = t272;

    // 0x1414bfa54: mov r14, qword ptr [rbp - 0x120]
    r14 = v2958;

    // 0x1414bfa5b: sub r14, rdi
    r14 = t273;

    // 0x1414bfa5e: mov rsi, qword ptr [rbp - 0x18]
    rsi = v7253;

    // 0x1414bfa62: imul r11, rsi
    r11 = v8683;

    // 0x1414bfa7b: sub rdx, rcx
    rdx = v8707;

    // 0x1414bfa8b: imul rax, rsi
    rax = v8739;

    // 0x1414bfa8f: mov rbx, qword ptr [rbp - 0x78]
    rbx = v7406;

    // 0x1414bfa93: or rsi, rbx
    rsi = t274;

    // 0x1414bfa96: mov r12, qword ptr [rbp - 0x60]
    r12 = v7899;

    // 0x1414bfa9a: or r12, rsi
    r12 = v8753;

    // 0x1414bfa9d: imul r12, r14
    r12 = t275;

    // 0x1414bfaa1: add r12, rdi
    r12 = t276;

    // 0x1414bfaa4: mov r14, r10
    r14 = v8593;

    // 0x1414bfaae: mov rdi, qword ptr [rbp - 0x38]
    rdi = v8163;

    // 0x1414bfab5: mov r10, qword ptr [rbp - 0x28]
    r10 = v8382;

    // 0x1414bfabc: imul rdi, rsi
    rdi = t277;

    // 0x1414bfac7: add r13, r10
    r13 = v8804;

    // 0x1414bfaca: add r13, rdi
    r13 = t278;

    // 0x1414bfad4: mov r12, r14
    r12 = v8781;

    // 0x1414bfad7: add r8, qword ptr [rbp - 0xc8]
    r8 = t279;

    // 0x1414bfade: sub r8, qword ptr [rbp - 0x70]
    r8 = t280;

    // 0x1414bfae2: sub r8, r9
    r8 = v8863;

    // 0x1414bfae5: add r15, r9
    r15 = v8627;

    // 0x1414bfae8: sub r8, r11
    r8 = t281;

    // 0x1414bfaeb: add r15, r11
    r15 = t282;

    // 0x1414bfaf8: add rsi, r15
    rsi = t283;

    // 0x1414bfafb: mov r14, rbx
    r14 = v8751;

    // 0x1414bfafe: imul r8, rbx
    r8 = t284;

    // 0x1414bfb02: add rsi, r8
    rsi = t285;

    // 0x1414bfb25: mov r11, qword ptr [rbp - 0xd0]
    r11 = v2792;

    // 0x1414bfb2f: mov rbx, qword ptr [rbp - 8]
    rbx = v6125;

    // 0x1414bfb33: imul rdi, rbx
    rdi = v8952;

    // 0x1414bfb42: mov r8, r11
    r8 = v8966;

    // 0x1414bfb45: sub r8, rsi
    r8 = v8986;

    // 0x1414bfb5a: add r11, qword ptr [rbp - 0x50]
    r11 = t286;

    // 0x1414bfb5e: sub r11, rsi
    r11 = v9010;

    // 0x1414bfb61: sub r11, r9
    r11 = v9018;

    // 0x1414bfb6e: add r8, r11
    r8 = t287;

    // 0x1414bfb71: add rsi, rdi
    rsi = v8962;

    // 0x1414bfb74: add rsi, r9
    rsi = v9044;

    // 0x1414bfb84: imul r8, r14
    r8 = t288;

    // 0x1414bfb88: add rdi, r8
    rdi = t289;

    // 0x1414bfbb3: imul rsi, rbx
    rsi = v9114;

    // 0x1414bfbc7: imul rdx, r14
    rdx = t290;

    // 0x1414bfbd2: add rsi, qword ptr [rbp - 0x98]
    rsi = v9142;

    // 0x1414bfbdd: add rsi, rcx
    rsi = v9158;

    // 0x1414bfbe3: add rsi, rdx
    rsi = t291;

    // 0x1414bfbf0: add rax, rsi
    rax = t292;

    // 0x1414bfbf3: add rax, qword ptr [rbp - 0x80]
    rax = t293;

    // 0x1414bfbfe: pop rbp
    rbp = v2057;

    // 0x140402981: mov rsp, r12
    rsp = v8853;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7794;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7997;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v8541;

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
    r9 = v8773;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8834;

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
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8919;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140043b58: mov rsi, r8
    rsi = v9240;

    // 0x140043b5b: mov rdi, rdx
    rdi = v9290;

    // 0x140043b5e: mov rbx, rcx
    rbx = v9234;

    // 0x140043b6b: mov rdx, rcx
    rdx = v9234;

    // 0x140043b6e: imul rdx, rax
    rdx = t294;

    // 0x140043b72: mov r15, rdx
    r15 = v9509;

    // 0x140043b75: shr r15, 0x20
    r15 = t295;

    // 0x140043b79: mov rcx, rdx
    rcx = v9509;

    // 0x140043b7c: shr rcx, 0x3c
    rcx = t296;

    // 0x140043b80: shr r15, cl
    r15 = t297;

    // 0x140043b83: movabs r12, 0x284e605932263a14
    r12 = 0x284e605932263a14;

    // 0x140043b8d: xor r15, rdx
    r15 = t298;

    // 0x140043b90: imul r15, rax
    r15 = t299;

    // 0x140043b94: xor r15, rbx
    r15 = t300;

    // 0x140043ba1: imul rax, r15
    rax = t301;

    // 0x140043baf: xor r8, rax
    r8 = t302;

    // 0x140043bb2: xor r13d, r13d
    r13 = 0x0;

    // 0x140043bb5: lea r14, [rsp + 0x30]
    r14 = 0x7fff001feec0;

    // 0x140043bba: mov rcx, r14
    rcx = v9580;

    // 0x14027c200: mov rax, rcx
    rax = v9582;

    // 0x14027c219: movlhps xmm0, xmm0
    zmm0 = 0x0;

    // 0x140272012: sub rsp, 0x10
    rsp = 0x7fff001fee00;

    // 0x14027201c: mov r9d, eax
    r9 = 0xd;

    // 0x140272026: xor r8b, r8b
    r8 = t303;

    // 0x140272029: cpuid
    rax = 0x306a9;
    rdx = 0xbfebfbff;

    // 0x140272040: mov bl, 8
    rbx = 0x2100808;

    // 0x140272042: mov r8b, bl
    r8 = t304;

    // 0x140272051: xor ecx, ecx
    rcx = 0x0;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t305;
    *(uint8_t*)0x7fff001fee4e = t306;
    *(uint8_t*)0x7fff001fee4d = t307;
    *(uint8_t*)0x7fff001fee4c = t308;
    *(uint8_t*)0x7fff001fee4b = t309;
    *(uint8_t*)0x7fff001fee4a = t310;
    *(uint8_t*)0x7fff001fee49 = t311;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d068: movups xmmword ptr [rsp + 0x18], xmm2
    *(uint128_t*)0x7fff001fee50 = 0x0;

    // 0x14038d06d: movups xmmword ptr [rsp + 0x28], xmm12
    *(uint128_t*)0x7fff001fee60 = 0x0;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t312;
    *(uint8_t*)0x7fff001fee76 = t313;
    *(uint8_t*)0x7fff001fee75 = t314;
    *(uint8_t*)0x7fff001fee74 = t315;
    *(uint8_t*)0x7fff001fee73 = t316;
    *(uint8_t*)0x7fff001fee72 = t317;
    *(uint8_t*)0x7fff001fee71 = t318;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
    *(uint128_t*)0x7fff001fee78 = 0x0;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t319;
    *(uint8_t*)0x7fff001fee96 = t320;
    *(uint8_t*)0x7fff001fee95 = t321;
    *(uint8_t*)0x7fff001fee94 = t322;
    *(uint8_t*)0x7fff001fee93 = t323;
    *(uint8_t*)0x7fff001fee92 = t324;
    *(uint8_t*)0x7fff001fee91 = t325;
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
    *(uint8_t*)0x7fff001feecf = t326;
    *(uint8_t*)0x7fff001feece = t327;
    *(uint8_t*)0x7fff001feecd = t328;
    *(uint8_t*)0x7fff001feecc = t329;
    *(uint8_t*)0x7fff001feecb = t330;
    *(uint8_t*)0x7fff001feeca = t331;
    *(uint8_t*)0x7fff001feec9 = t332;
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
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t333;
    *(uint8_t*)0x7fff001fee26 = t334;
    *(uint8_t*)0x7fff001fee25 = t335;
    *(uint8_t*)0x7fff001fee24 = t336;
    *(uint8_t*)0x7fff001fee23 = t337;
    *(uint8_t*)0x7fff001fee22 = t338;
    *(uint8_t*)0x7fff001fee21 = t339;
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
    *(uint8_t*)0x7fff001fef2f = t340;
    *(uint8_t*)0x7fff001fef2e = t341;
    *(uint8_t*)0x7fff001fef2d = t342;
    *(uint8_t*)0x7fff001fef2c = t343;
    *(uint8_t*)0x7fff001fef2b = t344;
    *(uint8_t*)0x7fff001fef2a = t345;
    *(uint8_t*)0x7fff001fef29 = t346;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t347;
    *(uint8_t*)0x7fff001fef3e = t348;
    *(uint8_t*)0x7fff001fef3d = t349;
    *(uint8_t*)0x7fff001fef3c = t350;
    *(uint8_t*)0x7fff001fef3b = t351;
    *(uint8_t*)0x7fff001fef3a = t352;
    *(uint8_t*)0x7fff001fef39 = t353;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t354;
    *(uint8_t*)0x7fff001fef46 = t355;
    *(uint8_t*)0x7fff001fef45 = t356;
    *(uint8_t*)0x7fff001fef44 = t357;
    *(uint8_t*)0x7fff001fef43 = t358;
    *(uint8_t*)0x7fff001fef42 = t359;
    *(uint8_t*)0x7fff001fef41 = t360;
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
    *(uint8_t*)0x7fff001fef67 = t361;
    *(uint8_t*)0x7fff001fef66 = t362;
    *(uint8_t*)0x7fff001fef65 = t363;
    *(uint8_t*)0x7fff001fef64 = t364;
    *(uint8_t*)0x7fff001fef63 = t365;
    *(uint8_t*)0x7fff001fef62 = t366;
    *(uint8_t*)0x7fff001fef61 = t367;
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

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t368;
    *(uint8_t*)0x7fff001fef96 = t369;
    *(uint8_t*)0x7fff001fef95 = t370;
    *(uint8_t*)0x7fff001fef94 = t371;
    *(uint8_t*)0x7fff001fef93 = t372;
    *(uint8_t*)0x7fff001fef92 = t373;
    *(uint8_t*)0x7fff001fef91 = t374;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t375;
    *(uint8_t*)0x7fff001fef9e = t376;
    *(uint8_t*)0x7fff001fef9d = t377;
    *(uint8_t*)0x7fff001fef9c = t378;
    *(uint8_t*)0x7fff001fef9b = t379;
    *(uint8_t*)0x7fff001fef9a = t380;
    *(uint8_t*)0x7fff001fef99 = t381;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t382;
    *(uint8_t*)0x7fff001fefb6 = t383;
    *(uint8_t*)0x7fff001fefb5 = t384;
    *(uint8_t*)0x7fff001fefb4 = t385;
    *(uint8_t*)0x7fff001fefb3 = t386;
    *(uint8_t*)0x7fff001fefb2 = t387;
    *(uint8_t*)0x7fff001fefb1 = t388;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x140412cc9: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14013295f: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140132970: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1414be888: push rbp
    *(uint8_t*)0x7fff001fee37 = t361;
    *(uint8_t*)0x7fff001fee36 = t362;
    *(uint8_t*)0x7fff001fee35 = t363;
    *(uint8_t*)0x7fff001fee34 = t364;
    *(uint8_t*)0x7fff001fee33 = t365;
    *(uint8_t*)0x7fff001fee32 = t366;
    *(uint8_t*)0x7fff001fee31 = t367;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1414be897: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x8f;
    *(uint8_t*)0x7fff001fed66 = 0x8e;
    *(uint8_t*)0x7fff001fed65 = 0x77;
    *(uint8_t*)0x7fff001fed64 = 0xb4;
    *(uint8_t*)0x7fff001fed63 = 0x66;
    *(uint8_t*)0x7fff001fed62 = 0xc;
    *(uint8_t*)0x7fff001fed61 = 0xbd;
    *(uint64_t*)0x7fff001fed60 = v2792;

    // 0x1414be8a3: mov qword ptr [rbp - 0xf8], r8
    *(uint8_t*)0x7fff001fed3f = t389;
    *(uint8_t*)0x7fff001fed3e = t390;
    *(uint8_t*)0x7fff001fed3d = t391;
    *(uint8_t*)0x7fff001fed3c = t392;
    *(uint8_t*)0x7fff001fed3b = t393;
    *(uint8_t*)0x7fff001fed3a = t394;
    *(uint8_t*)0x7fff001fed39 = t395;
    *(uint64_t*)0x7fff001fed38 = v2805;

    // 0x1414be8af: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t396;
    *(uint8_t*)0x7fff001fed26 = t397;
    *(uint8_t*)0x7fff001fed25 = t398;
    *(uint8_t*)0x7fff001fed24 = t399;
    *(uint8_t*)0x7fff001fed23 = t400;
    *(uint8_t*)0x7fff001fed22 = t401;
    *(uint8_t*)0x7fff001fed21 = t402;
    *(uint64_t*)0x7fff001fed20 = v2818;

    // 0x1414be8bb: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x60;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x4;
    *(uint64_t*)0x7fff001fed18 = v2831;

    // 0x1414be8d6: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x683297a173d6a84e;

    // 0x1414be90b: mov qword ptr [rbp - 0x98], rsi
    *(uint64_t*)0x7fff001fed98 = v2891;

    // 0x1414be91f: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = 0x7d;
    *(uint8_t*)0x7fff001fed86 = 0xcf;
    *(uint8_t*)0x7fff001fed85 = 0x30;
    *(uint8_t*)0x7fff001fed84 = 0x46;
    *(uint8_t*)0x7fff001fed83 = 0x68;
    *(uint8_t*)0x7fff001fed82 = 0xe4;
    *(uint8_t*)0x7fff001fed81 = 0x6a;
    *(uint64_t*)0x7fff001fed80 = v2911;

    // 0x1414be92b: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = t403;
    *(uint8_t*)0x7fff001fed76 = t404;
    *(uint8_t*)0x7fff001fed75 = t405;
    *(uint8_t*)0x7fff001fed74 = t406;
    *(uint8_t*)0x7fff001fed73 = t407;
    *(uint8_t*)0x7fff001fed72 = t408;
    *(uint8_t*)0x7fff001fed71 = t409;
    *(uint64_t*)0x7fff001fed70 = v2930;

    // 0x1414be942: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x1;
    *(uint8_t*)0x7fff001fed93 = 0x40;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x3d;
    *(uint64_t*)0x7fff001fed90 = v2945;

    // 0x1414be951: mov qword ptr [rbp - 0x120], rsi
    *(uint8_t*)0x7fff001fed17 = t410;
    *(uint8_t*)0x7fff001fed16 = t411;
    *(uint8_t*)0x7fff001fed15 = t412;
    *(uint8_t*)0x7fff001fed14 = t413;
    *(uint8_t*)0x7fff001fed13 = t414;
    *(uint8_t*)0x7fff001fed12 = t415;
    *(uint8_t*)0x7fff001fed11 = t416;
    *(uint64_t*)0x7fff001fed10 = v2958;

    // 0x1414be960: mov qword ptr [rbp - 0x48], rsi
    *(uint64_t*)0x7fff001fede8 = v2971;

    // 0x1414be96c: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = t417;
    *(uint8_t*)0x7fff001fedc6 = t418;
    *(uint8_t*)0x7fff001fedc5 = t419;
    *(uint8_t*)0x7fff001fedc4 = t420;
    *(uint8_t*)0x7fff001fedc3 = t421;
    *(uint8_t*)0x7fff001fedc2 = t422;
    *(uint8_t*)0x7fff001fedc1 = t423;
    *(uint64_t*)0x7fff001fedc0 = v2984;

    // 0x1414be978: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = t424;
    *(uint8_t*)0x7fff001fedbe = t425;
    *(uint8_t*)0x7fff001fedbd = t426;
    *(uint8_t*)0x7fff001fedbc = t427;
    *(uint8_t*)0x7fff001fedbb = t428;
    *(uint8_t*)0x7fff001fedba = t429;
    *(uint8_t*)0x7fff001fedb9 = t430;
    *(uint64_t*)0x7fff001fedb8 = v2997;

    // 0x1414be984: mov qword ptr [rbp - 0xc8], r10
    *(uint8_t*)0x7fff001fed6f = t431;
    *(uint8_t*)0x7fff001fed6e = t432;
    *(uint8_t*)0x7fff001fed6d = t433;
    *(uint8_t*)0x7fff001fed6c = t434;
    *(uint8_t*)0x7fff001fed6b = t435;
    *(uint8_t*)0x7fff001fed6a = t436;
    *(uint8_t*)0x7fff001fed69 = t437;
    *(uint64_t*)0x7fff001fed68 = v3010;

    // 0x1414be98b: mov qword ptr [rcx + r9], rdx
    *(uint64_t*)0x7fff001fed08 = v2911;

    // 0x1414be9b3: mov qword ptr [rbp - 0x20], r14
    *(uint64_t*)0x7fff001fee10 = v2883;

    // 0x1414be9ba: mov qword ptr [rbp - 0x60], r9
    *(uint8_t*)0x7fff001fedd7 = t438;
    *(uint8_t*)0x7fff001fedd6 = t439;
    *(uint8_t*)0x7fff001fedd5 = t440;
    *(uint8_t*)0x7fff001fedd4 = t441;
    *(uint8_t*)0x7fff001fedd3 = t442;
    *(uint8_t*)0x7fff001fedd2 = t443;
    *(uint8_t*)0x7fff001fedd1 = t444;
    *(uint64_t*)0x7fff001fedd0 = v2865;

    // 0x1414be9d9: mov word ptr [rsi + rcx], dx
    *(uint16_t*)0x7fff001fed08 = 0x654e;

    // 0x1414bea24: cmp rbx, rsi
    *(bytes<0>*)<sym> = 0x11e66381ef1107de;

    // 0x1414bea2b: mov qword ptr [rbp - 0x28], r9
    *(uint64_t*)0x7fff001fee08 = v3219;

    // 0x1414bea48: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x29d2e6557743bc60;

    // 0x1414bea4e: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v3255;

    // 0x1414bea5e: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x29d2e6557743bc5f;

    // 0x1414bea6a: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v3287;

    // 0x1414bea7d: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v3304;

    // 0x1414beaa1: mov qword ptr [rbp - 0xa8], rdi
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x7f;
    *(uint8_t*)0x7fff001fed8c = 0xff;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x1f;
    *(uint8_t*)0x7fff001fed89 = 0xf0;
    *(uint64_t*)0x7fff001fed88 = v2943;

    // 0x1414beaf9: cmp r9, r8
    *(bytes<0>*)<sym> = t445;

    // 0x1414beafc: adc edi, esi
    *(bytes<0>*)<sym> = t446;

    // 0x1414beb20: mov qword ptr [rbp - 0x68], r15
    *(uint8_t*)0x7fff001fedcf = 0xbd;
    *(uint8_t*)0x7fff001fedce = 0xa5;
    *(uint8_t*)0x7fff001fedcd = 0x6a;
    *(uint8_t*)0x7fff001fedcc = 0x86;
    *(uint8_t*)0x7fff001fedcb = 0x8b;
    *(uint8_t*)0x7fff001fedca = 0xb4;
    *(uint8_t*)0x7fff001fedc9 = 0xcb;
    *(uint64_t*)0x7fff001fedc8 = v3285;

    // 0x1414beb5f: cmp rcx, rdi
    *(bytes<0>*)<sym> = t447;

    // 0x1414beb62: adc r8d, esi
    *(bytes<0>*)<sym> = t448;

    // 0x1414beb6c: mov qword ptr [rbp - 0x40], r8
    *(uint8_t*)0x7fff001fedf7 = t449;
    *(uint8_t*)0x7fff001fedf6 = t450;
    *(uint8_t*)0x7fff001fedf5 = t451;
    *(uint8_t*)0x7fff001fedf4 = t452;
    *(uint8_t*)0x7fff001fedf3 = t453;
    *(uint8_t*)0x7fff001fedf2 = t454;
    *(uint8_t*)0x7fff001fedf1 = t455;
    *(uint64_t*)0x7fff001fedf0 = v3616;

    // 0x1414beb77: mov qword ptr [rbp - 0x38], r11
    *(uint8_t*)0x7fff001fedff = t456;
    *(uint8_t*)0x7fff001fedfe = t457;
    *(uint8_t*)0x7fff001fedfd = t458;
    *(uint8_t*)0x7fff001fedfc = t459;
    *(uint8_t*)0x7fff001fedfb = t460;
    *(uint8_t*)0x7fff001fedfa = t461;
    *(uint8_t*)0x7fff001fedf9 = t462;
    *(uint64_t*)0x7fff001fedf8 = v3642;

    // 0x1414beb90: mov eax, ecx
    *(bytes<0>*)<sym> = t463;

    // 0x1414beb95: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t464;
    *(uint8_t*)0x7fff001feda6 = t465;
    *(uint8_t*)0x7fff001feda5 = t466;
    *(uint8_t*)0x7fff001feda4 = t467;
    *(uint8_t*)0x7fff001feda3 = t468;
    *(uint8_t*)0x7fff001feda2 = t469;
    *(uint8_t*)0x7fff001feda1 = t470;
    *(uint64_t*)0x7fff001feda0 = v3665;

    // 0x1414beb9c: xor eax, r9d
    *(bytes<0>*)<sym> = t471;

    // 0x1414beba6: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t472;
    *(uint8_t*)0x7fff001fee06 = t473;
    *(uint8_t*)0x7fff001fee05 = t474;
    *(uint8_t*)0x7fff001fee04 = t475;
    *(uint8_t*)0x7fff001fee03 = t476;
    *(uint8_t*)0x7fff001fee02 = t477;
    *(uint8_t*)0x7fff001fee01 = t478;
    *(uint64_t*)0x7fff001fee00 = v3698;

    // 0x1414bebba: mov ebx, edx
    *(bytes<0>*)<sym> = t479;

    // 0x1414bebbc: xor ebx, eax
    *(bytes<0>*)<sym> = t480;

    // 0x1414bebc4: xor ebx, esi
    *(bytes<0>*)<sym> = t481;

    // 0x1414bebc6: xor eax, esi
    *(bytes<0>*)<sym> = t482;

    // 0x1414bebc8: xor eax, edx
    *(bytes<0>*)<sym> = t483;

    // 0x1414bebca: movzx ecx, cl
    *(bytes<0>*)<sym> = t484;
    *(bytes<0>*)<sym> = t485;

    // 0x1414bebcd: shl ecx, 4
    *(bytes<0>*)<sym> = t486;

    // 0x1414bebd0: xor ebx, ecx
    *(bytes<0>*)<sym> = t487;

    // 0x1414bebd2: xor eax, ecx
    *(bytes<0>*)<sym> = t488;

    // 0x1414bebd4: add ebx, r13d
    *(bytes<0>*)<sym> = t489;

    // 0x1414bebd7: and eax, r13d
    *(bytes<0>*)<sym> = t490;

    // 0x1414bebda: add eax, eax
    *(bytes<0>*)<sym> = t491;

    // 0x1414bebdf: sub ebx, eax
    *(bytes<0>*)<sym> = t492;

    // 0x1414bebe1: mov qword ptr [rbp - 0xb8], r12
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x7f;
    *(uint8_t*)0x7fff001fed7c = 0xff;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x1f;
    *(uint8_t*)0x7fff001fed79 = 0xee;
    *(uint64_t*)0x7fff001fed78 = v2673;

    // 0x1414bebf2: and r14d, edx
    *(bytes<0>*)<sym> = t493;

    // 0x1414bebf5: and ebx, edx
    *(bytes<0>*)<sym> = t494;

    // 0x1414bec06: mov dword ptr [rbp - 0x58], ecx
    *(uint32_t*)0x7fff001fedd8 = 0xe46;

    // 0x1414bec0b: cmp ax, r14w
    *(bytes<0>*)<sym> = t495;

    // 0x1414bec12: mov dword ptr [rbp - 8], ecx
    *(uint32_t*)0x7fff001fee28 = t496;

    // 0x1414bec1c: mov eax, r13d
    *(bytes<0>*)<sym> = t497;

    // 0x1414bec1f: and eax, 0x7f
    *(bytes<0>*)<sym> = t498;

    // 0x1414bec22: mov ecx, r9d
    *(bytes<0>*)<sym> = t499;

    // 0x1414bec25: shr ecx, 0x1e
    *(bytes<0>*)<sym> = t500;

    // 0x1414bec28: xor ecx, eax
    *(bytes<0>*)<sym> = t501;

    // 0x1414bec31: mov edx, r9d
    *(bytes<0>*)<sym> = t499;

    // 0x1414bec34: shl edx, 5
    *(bytes<0>*)<sym> = t502;

    // 0x1414bec3d: or eax, edx
    *(bytes<0>*)<sym> = t503;

    // 0x1414bec3f: xor eax, ecx
    *(bytes<0>*)<sym> = t504;

    // 0x1414bec41: mov ecx, r9d
    *(bytes<0>*)<sym> = t499;

    // 0x1414bec44: shr ecx, 0xd
    *(bytes<0>*)<sym> = t505;

    // 0x1414bec47: mov edx, r9d
    *(bytes<0>*)<sym> = t499;

    // 0x1414bec4a: shr edx, 8
    *(bytes<0>*)<sym> = t506;

    // 0x1414bec4d: xor ecx, r9d
    *(bytes<0>*)<sym> = t507;

    // 0x1414bec50: xor ecx, edx
    *(bytes<0>*)<sym> = t508;

    // 0x1414bec52: mov edx, r8d
    *(bytes<0>*)<sym> = t509;

    // 0x1414bec55: and edx, 3
    *(bytes<0>*)<sym> = t510;

    // 0x1414bec58: mov r15d, r9d
    *(bytes<0>*)<sym> = t499;

    // 0x1414bec5b: shr r15d, 0x19
    *(bytes<0>*)<sym> = t511;

    // 0x1414bec5f: xor edx, r15d
    *(bytes<0>*)<sym> = t512;

    // 0x1414bec62: xor edx, ecx
    *(bytes<0>*)<sym> = t513;

    // 0x1414bec64: xor edx, eax
    *(bytes<0>*)<sym> = t514;

    // 0x1414bec6d: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t515;
    *(uint8_t*)0x7fff001fedae = t516;
    *(uint8_t*)0x7fff001fedad = t517;
    *(uint8_t*)0x7fff001fedac = t518;
    *(uint8_t*)0x7fff001fedab = t519;
    *(uint8_t*)0x7fff001fedaa = t520;
    *(uint8_t*)0x7fff001feda9 = t521;
    *(uint64_t*)0x7fff001feda8 = v4117;

    // 0x1414bec74: xor eax, r13d
    *(bytes<0>*)<sym> = t522;

    // 0x1414bec77: lea ecx, [r9 + r9]
    *(bytes<0>*)<sym> = t523;

    // 0x1414bec7b: xor ecx, eax
    *(bytes<0>*)<sym> = t524;

    // 0x1414bec7d: mov edi, r9d
    *(bytes<0>*)<sym> = t499;

    // 0x1414bec80: shr edi, 0xb
    *(bytes<0>*)<sym> = t525;

    // 0x1414bec83: mov r8d, r9d
    *(bytes<0>*)<sym> = t499;

    // 0x1414bec86: shr r8d, 0x10
    *(bytes<0>*)<sym> = t526;

    // 0x1414bec8a: and r8d, 7
    *(bytes<0>*)<sym> = t527;

    // 0x1414bec8e: movzx eax, dil
    *(bytes<0>*)<sym> = t528;
    *(bytes<0>*)<sym> = t529;

    // 0x1414bec92: xor r8d, eax
    *(bytes<0>*)<sym> = t530;

    // 0x1414bec95: xor r8d, ecx
    *(bytes<0>*)<sym> = t531;

    // 0x1414bec98: mov ecx, r9d
    *(bytes<0>*)<sym> = t499;

    // 0x1414bec9b: shl ecx, 6
    *(bytes<0>*)<sym> = t532;

    // 0x1414bec9e: mov r10d, r9d
    *(bytes<0>*)<sym> = t499;

    // 0x1414beca1: shr r10d, 0x1d
    *(bytes<0>*)<sym> = t533;

    // 0x1414beca5: xor r10d, ecx
    *(bytes<0>*)<sym> = t534;

    // 0x1414beca8: mov esi, r9d
    *(bytes<0>*)<sym> = t499;

    // 0x1414becab: shr esi, 0x18
    *(bytes<0>*)<sym> = t535;

    // 0x1414becae: xor r10d, esi
    *(bytes<0>*)<sym> = t536;

    // 0x1414becb1: xor r10d, r8d
    *(bytes<0>*)<sym> = t537;

    // 0x1414becbd: and r10d, ecx
    *(bytes<0>*)<sym> = t538;

    // 0x1414becc0: add edx, dword ptr [rbp - 8]
    *(bytes<0>*)<sym> = t539;

    // 0x1414becc3: add r11d, edx
    *(bytes<0>*)<sym> = t540;

    // 0x1414becce: and r12d, eax
    *(bytes<0>*)<sym> = t541;

    // 0x1414becd3: cmp bx, r14w
    *(bytes<0>*)<sym> = t542;

    // 0x1414becda: add r10d, ecx
    *(bytes<0>*)<sym> = t543;

    // 0x1414becdd: sub r11d, r10d
    *(bytes<0>*)<sym> = t544;

    // 0x1414bece0: and eax, r11d
    *(bytes<0>*)<sym> = t545;

    // 0x1414bece3: mov dword ptr [rbp - 0x50], eax
    *(uint8_t*)0x7fff001fede3 = t546;
    *(uint8_t*)0x7fff001fede2 = t547;
    *(uint8_t*)0x7fff001fede1 = t548;
    *(uint32_t*)0x7fff001fede0 = v4345;

    // 0x1414bece6: shl r11d, 0xc
    *(bytes<0>*)<sym> = t549;

    // 0x1414becea: or r11d, ebx
    *(bytes<0>*)<sym> = t550;

    // 0x1414beced: mov ebx, r9d
    *(bytes<0>*)<sym> = t499;

    // 0x1414becf0: shr ebx, 0x13
    *(bytes<0>*)<sym> = t551;

    // 0x1414becf3: xor ebx, esi
    *(bytes<0>*)<sym> = t552;

    // 0x1414becf5: mov r14d, r9d
    *(bytes<0>*)<sym> = t499;

    // 0x1414becf8: mov qword ptr [rbp - 0x108], r9
    *(uint8_t*)0x7fff001fed2f = t553;
    *(uint8_t*)0x7fff001fed2e = t554;
    *(uint8_t*)0x7fff001fed2d = t555;
    *(uint8_t*)0x7fff001fed2c = t556;
    *(uint8_t*)0x7fff001fed2b = t557;
    *(uint8_t*)0x7fff001fed2a = t558;
    *(uint8_t*)0x7fff001fed29 = t559;
    *(uint64_t*)0x7fff001fed28 = v3659;

    // 0x1414becff: shr r14d, 6
    *(bytes<0>*)<sym> = t560;

    // 0x1414bed03: xor r14d, edi
    *(bytes<0>*)<sym> = t561;

    // 0x1414bed06: xor r14d, ebx
    *(bytes<0>*)<sym> = t562;

    // 0x1414bed10: and r14d, r8d
    *(bytes<0>*)<sym> = t563;

    // 0x1414bed17: xor edi, dword ptr [rbp - 0x90]
    *(bytes<0>*)<sym> = t564;

    // 0x1414bed1d: mov esi, r9d
    *(bytes<0>*)<sym> = t499;

    // 0x1414bed23: xor r15d, dword ptr [rbp - 0x88]
    *(bytes<0>*)<sym> = t565;

    // 0x1414bed2a: mov edi, r9d
    *(bytes<0>*)<sym> = t499;

    // 0x1414bed2d: shr edi, 0x14
    *(bytes<0>*)<sym> = t566;

    // 0x1414bed30: xor edi, r15d
    *(bytes<0>*)<sym> = t567;

    // 0x1414bed62: cmp word ptr [rbp - 0x58], r12w
    *(bytes<0>*)<sym> = t568;

    // 0x1414bed6b: test edx, 0xfff
    *(bytes<0>*)<sym> = t569;

    // 0x1414bed74: mov r9d, dword ptr [rbp - 8]
    *(bytes<0>*)<sym> = t496;

    // 0x1414bed7e: cmp word ptr [rbp - 0x50], r12w
    *(bytes<0>*)<sym> = t570;

    // 0x1414bed86: test r10d, 0xfff
    *(bytes<0>*)<sym> = t571;

    // 0x1414bed97: mov eax, ecx
    *(bytes<0>*)<sym> = t572;

    // 0x1414beda5: movzx eax, r13b
    *(bytes<0>*)<sym> = t573;
    *(bytes<0>*)<sym> = t574;

    // 0x1414beda9: shl eax, 0x18
    *(bytes<0>*)<sym> = t575;

    // 0x1414bedac: and r11d, 0xffffff
    *(bytes<0>*)<sym> = t576;

    // 0x1414beddc: or r11d, eax
    *(bytes<0>*)<sym> = t577;

    // 0x1414bede7: mov dword ptr [rcx + rax], r11d
    *(uint8_t*)0x7fff001fed0b = t578;
    *(uint8_t*)0x7fff001fed0a = t579;
    *(uint8_t*)0x7fff001fed09 = t580;
    *(uint32_t*)0x7fff001fed08 = v4751;

    // 0x1414beeda: cmp r9, r11
    *(bytes<0>*)<sym> = 0x0;

    // 0x1414beee0: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v5033;

    // 0x1414beefd: mov qword ptr [rbp - 0x40], r12
    *(uint64_t*)0x7fff001fedf0 = v5073;

    // 0x1414bef04: mov qword ptr [rbp - 0x38], r9
    *(uint64_t*)0x7fff001fedf8 = v5086;

    // 0x1414bef5b: mov qword ptr [rbp - 0x50], r14
    *(uint64_t*)0x7fff001fede0 = v5168;

    // 0x1414befcc: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = v3024;
    *(uint8_t*)0x7fff001feda6 = v3025;
    *(uint8_t*)0x7fff001feda5 = v3026;
    *(uint8_t*)0x7fff001feda4 = v3027;
    *(uint8_t*)0x7fff001feda3 = v4764;
    *(uint8_t*)0x7fff001feda2 = v4765;
    *(uint8_t*)0x7fff001feda1 = v4766;
    *(uint64_t*)0x7fff001feda0 = v5324;

    // 0x1414bf063: mov qword ptr [rsi + r8], r9
    *(uint64_t*)0x7fff001fed08 = v5528;

    // 0x1414bf095: mov qword ptr [rsi + r8], r9
    *(uint64_t*)0x7fff001fed08 = v5528;

    // 0x1414bf0da: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v5653;

    // 0x1414bf164: mov qword ptr [rbp - 0x58], r11
    *(uint64_t*)0x7fff001fedd8 = v5817;

    // 0x1414bf172: mov qword ptr [rbp - 0x30], r12
    *(uint64_t*)0x7fff001fee00 = v5838;

    // 0x1414bf18d: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v5895;

    // 0x1414bf237: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v6098;

    // 0x1414bf249: mov qword ptr [rbp - 8], r10
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v6125;

    // 0x1414bf361: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x86814806a11ea6f2;

    // 0x1414bf391: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v6497;

    // 0x1414bf39f: mov qword ptr [rbp - 0x58], r10
    *(uint8_t*)0x7fff001feddf = 0x5;
    *(uint8_t*)0x7fff001fedde = 0xe2;
    *(uint8_t*)0x7fff001feddd = 0x3c;
    *(uint8_t*)0x7fff001feddc = 0xb9;
    *(uint8_t*)0x7fff001feddb = 0x90;
    *(uint8_t*)0x7fff001fedda = 0xf4;
    *(uint8_t*)0x7fff001fedd9 = 0x5;
    *(uint64_t*)0x7fff001fedd8 = v6526;

    // 0x1414bf3ad: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0xda;
    *(uint8_t*)0x7fff001fedf6 = 0xa7;
    *(uint8_t*)0x7fff001fedf5 = 0x13;
    *(uint8_t*)0x7fff001fedf4 = 0x97;
    *(uint8_t*)0x7fff001fedf3 = 0x9a;
    *(uint8_t*)0x7fff001fedf2 = 0xba;
    *(uint8_t*)0x7fff001fedf1 = 0xec;
    *(uint64_t*)0x7fff001fedf0 = v6546;

    // 0x1414bf427: mov qword ptr [rbp - 0xe0], r12
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v6697;

    // 0x1414bf443: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v6735;

    // 0x1414bf474: mov qword ptr [r13 + r10], rcx
    *(uint8_t*)0x7fff001fed0f = 0x7e;
    *(uint8_t*)0x7fff001fed0e = 0x4c;
    *(uint8_t*)0x7fff001fed0d = 0xcf;
    *(uint8_t*)0x7fff001fed0c = 0xbd;
    *(uint8_t*)0x7fff001fed0b = 0xc6;
    *(uint8_t*)0x7fff001fed0a = 0xc5;
    *(uint8_t*)0x7fff001fed09 = 0xb2;
    *(uint64_t*)0x7fff001fed08 = v6788;

    // 0x1414bf47d: mov qword ptr [r11 + rcx], r14
    *(uint8_t*)0x7fff001ff00f = t581;
    *(uint8_t*)0x7fff001ff00e = t582;
    *(uint8_t*)0x7fff001ff00d = t583;
    *(uint8_t*)0x7fff001ff00c = t584;
    *(uint8_t*)0x7fff001ff00b = t585;
    *(uint8_t*)0x7fff001ff00a = t586;
    *(uint8_t*)0x7fff001ff009 = t587;
    *(uint64_t*)0x7fff001ff008 = v6070;

    // 0x1414bf49b: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0x99;
    *(uint8_t*)0x7fff001fed46 = 0x77;
    *(uint8_t*)0x7fff001fed45 = 0x10;
    *(uint8_t*)0x7fff001fed44 = 0xeb;
    *(uint8_t*)0x7fff001fed43 = 0x9;
    *(uint8_t*)0x7fff001fed42 = 0x60;
    *(uint8_t*)0x7fff001fed41 = 0x37;
    *(uint64_t*)0x7fff001fed40 = v6836;

    // 0x1414bf4de: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0xfd;
    *(uint8_t*)0x7fff001fed4e = 0xf6;
    *(uint8_t*)0x7fff001fed4d = 0x4f;
    *(uint8_t*)0x7fff001fed4c = 0x23;
    *(uint8_t*)0x7fff001fed4b = 0xb7;
    *(uint8_t*)0x7fff001fed4a = 0x75;
    *(uint8_t*)0x7fff001fed49 = 0xe4;
    *(uint64_t*)0x7fff001fed48 = v6916;

    // 0x1414bf4f6: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v6959;

    // 0x1414bf514: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v7006;

    // 0x1414bf5f5: mov qword ptr [rbp - 0x18], rbx
    *(uint64_t*)0x7fff001fee18 = v7253;

    // 0x1414bf641: cmp r13, rcx
    *(bytes<0>*)<sym> = t588;

    // 0x1414bf66a: movzx ecx, bl
    *(bytes<0>*)<sym> = t589;
    *(bytes<0>*)<sym> = t590;

    // 0x1414bf66d: and r15d, ecx
    *(bytes<0>*)<sym> = t591;

    // 0x1414bf67a: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t592;
    *(uint8_t*)0x7fff001fede6 = t593;
    *(uint8_t*)0x7fff001fede5 = t594;
    *(uint8_t*)0x7fff001fede4 = t595;
    *(uint8_t*)0x7fff001fede3 = t596;
    *(uint8_t*)0x7fff001fede2 = t597;
    *(uint8_t*)0x7fff001fede1 = t598;
    *(uint64_t*)0x7fff001fede0 = v7424;

    // 0x1414bf6c5: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t599;
    *(uint8_t*)0x7fff001fedb6 = t600;
    *(uint8_t*)0x7fff001fedb5 = t601;
    *(uint8_t*)0x7fff001fedb4 = t602;
    *(uint8_t*)0x7fff001fedb3 = t603;
    *(uint8_t*)0x7fff001fedb2 = t604;
    *(uint8_t*)0x7fff001fedb1 = t605;
    *(uint64_t*)0x7fff001fedb0 = v7540;

    // 0x1414bf788: mov qword ptr [rbp - 0x78], r15
    *(uint8_t*)0x7fff001fedbf = t606;
    *(uint8_t*)0x7fff001fedbe = t607;
    *(uint8_t*)0x7fff001fedbd = t608;
    *(uint8_t*)0x7fff001fedbc = t609;
    *(uint8_t*)0x7fff001fedbb = t610;
    *(uint8_t*)0x7fff001fedba = t611;
    *(uint8_t*)0x7fff001fedb9 = t612;
    *(uint64_t*)0x7fff001fedb8 = v7406;

    // 0x1414bf7df: mov qword ptr [rdi], rbx
    *(uint8_t*)0x7fff001fee47 = t613;
    *(uint8_t*)0x7fff001fee46 = t614;
    *(uint8_t*)0x7fff001fee45 = t615;
    *(uint8_t*)0x7fff001fee44 = t616;
    *(uint8_t*)0x7fff001fee43 = t617;
    *(uint8_t*)0x7fff001fee42 = t618;
    *(uint8_t*)0x7fff001fee41 = t619;
    *(uint64_t*)0x7fff001fee40 = v7548;

    // 0x1414bf7e2: mov qword ptr [rdi + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t620;
    *(uint8_t*)0x7fff001fee4e = t621;
    *(uint8_t*)0x7fff001fee4d = t622;
    *(uint8_t*)0x7fff001fee4c = t623;
    *(uint8_t*)0x7fff001fee4b = t624;
    *(uint8_t*)0x7fff001fee4a = t625;
    *(uint8_t*)0x7fff001fee49 = t626;
    *(uint64_t*)0x7fff001fee48 = v7794;

    // 0x1414bf7f3: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v7899;

    // 0x1414bf82f: mov qword ptr [rdi + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t627;
    *(uint8_t*)0x7fff001fee76 = t628;
    *(uint8_t*)0x7fff001fee75 = t629;
    *(uint8_t*)0x7fff001fee74 = t630;
    *(uint8_t*)0x7fff001fee73 = t631;
    *(uint8_t*)0x7fff001fee72 = t632;
    *(uint8_t*)0x7fff001fee71 = t633;
    *(uint64_t*)0x7fff001fee70 = v7997;

    // 0x1414bf8c1: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = 0x82;
    *(uint8_t*)0x7fff001fedfe = 0x30;
    *(uint8_t*)0x7fff001fedfd = 0xcf;
    *(uint8_t*)0x7fff001fedfc = 0xb9;
    *(uint8_t*)0x7fff001fedfb = 0x97;
    *(uint8_t*)0x7fff001fedfa = 0x1b;
    *(uint8_t*)0x7fff001fedf9 = 0x95;
    *(uint64_t*)0x7fff001fedf8 = v8163;

    // 0x1414bf902: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v8223;

    // 0x1414bf934: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t634;
    *(uint8_t*)0x7fff001fedc6 = t635;
    *(uint8_t*)0x7fff001fedc5 = t636;
    *(uint8_t*)0x7fff001fedc4 = t637;
    *(uint8_t*)0x7fff001fedc3 = t638;
    *(uint8_t*)0x7fff001fedc2 = t639;
    *(uint8_t*)0x7fff001fedc1 = t640;
    *(uint64_t*)0x7fff001fedc0 = v8290;

    // 0x1414bf958: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v8321;

    // 0x1414bf976: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x7d;
    *(uint8_t*)0x7fff001fedee = 0xe9;
    *(uint8_t*)0x7fff001feded = 0xb3;
    *(uint8_t*)0x7fff001fedec = 0xb5;
    *(uint8_t*)0x7fff001fedeb = 0x32;
    *(uint8_t*)0x7fff001fedea = 0xc4;
    *(uint8_t*)0x7fff001fede9 = 0x8a;
    *(uint64_t*)0x7fff001fede8 = v8356;

    // 0x1414bf989: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v8382;

    // 0x1414bf9c3: mov eax, r9d
    *(bytes<0>*)<sym> = t641;

    // 0x1414bf9c6: shl eax, cl
    *(bytes<0>*)<sym> = t642;

    // 0x1414bf9ce: xor eax, r9d
    *(bytes<0>*)<sym> = t643;

    // 0x1414bf9e2: shr r9d, cl
    *(bytes<0>*)<sym> = t644;

    // 0x1414bf9e8: xor r9d, eax
    *(bytes<0>*)<sym> = t645;

    // 0x1414bfa04: shl r11d, cl
    *(bytes<0>*)<sym> = t646;

    // 0x1414bfa0e: mov qword ptr [r10 + 0x50], rsi
    *(uint8_t*)0x7fff001fee97 = t647;
    *(uint8_t*)0x7fff001fee96 = t648;
    *(uint8_t*)0x7fff001fee95 = t649;
    *(uint8_t*)0x7fff001fee94 = t650;
    *(uint8_t*)0x7fff001fee93 = t651;
    *(uint8_t*)0x7fff001fee92 = t652;
    *(uint8_t*)0x7fff001fee91 = t653;
    *(uint64_t*)0x7fff001fee90 = v8541;

    // 0x1414bfa12: xor r11d, r9d
    *(bytes<0>*)<sym> = t654;

    // 0x1414bfaa7: mov qword ptr [r10 + 0xe8], r12
    *(uint8_t*)0x7fff001fef2f = t655;
    *(uint8_t*)0x7fff001fef2e = t656;
    *(uint8_t*)0x7fff001fef2d = t657;
    *(uint8_t*)0x7fff001fef2c = t658;
    *(uint8_t*)0x7fff001fef2b = t659;
    *(uint8_t*)0x7fff001fef2a = t660;
    *(uint8_t*)0x7fff001fef29 = t661;
    *(uint64_t*)0x7fff001fef28 = v8773;

    // 0x1414bfacd: mov qword ptr [r14 + 0xf0], r13
    *(uint8_t*)0x7fff001fef37 = t662;
    *(uint8_t*)0x7fff001fef36 = t663;
    *(uint8_t*)0x7fff001fef35 = t664;
    *(uint8_t*)0x7fff001fef34 = t665;
    *(uint8_t*)0x7fff001fef33 = t666;
    *(uint8_t*)0x7fff001fef32 = t667;
    *(uint8_t*)0x7fff001fef31 = t668;
    *(uint64_t*)0x7fff001fef30 = v8834;

    // 0x1414bfb05: mov qword ptr [r12 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = t669;
    *(uint8_t*)0x7fff001fefb6 = t670;
    *(uint8_t*)0x7fff001fefb5 = t671;
    *(uint8_t*)0x7fff001fefb4 = t672;
    *(uint8_t*)0x7fff001fefb3 = t673;
    *(uint8_t*)0x7fff001fefb2 = t674;
    *(uint8_t*)0x7fff001fefb1 = t675;
    *(uint64_t*)0x7fff001fefb0 = v8919;

    // 0x1414bfb8b: mov qword ptr [r12 + 0x198], rdi
    *(uint8_t*)0x7fff001fefdf = t676;
    *(uint8_t*)0x7fff001fefde = t677;
    *(uint8_t*)0x7fff001fefdd = t678;
    *(uint8_t*)0x7fff001fefdc = t679;
    *(uint8_t*)0x7fff001fefdb = t680;
    *(uint8_t*)0x7fff001fefda = t681;
    *(uint8_t*)0x7fff001fefd9 = t682;
    *(uint64_t*)0x7fff001fefd8 = v9074;

    // 0x1414bfba1: mov qword ptr [r12 + 0x1a0], rsi
    *(uint64_t*)0x7fff001fefe0 = v9095;

    // 0x140402984: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x40;
    *(uint8_t*)0x7fff001fee39 = 0x29;
    *(uint64_t*)0x7fff001fee38 = 0x140402989;

    // 0x140402991: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x40;
    *(uint8_t*)0x7fff001feff9 = 0x29;
    *(uint64_t*)0x7fff001feff8 = 0x140402995;

    // 0x140043b16: push r15
    *(uint8_t*)0x7fff001feff7 = t683;
    *(uint8_t*)0x7fff001feff6 = t684;
    *(uint8_t*)0x7fff001feff5 = t685;
    *(uint8_t*)0x7fff001feff4 = t686;
    *(uint8_t*)0x7fff001feff3 = t687;
    *(uint8_t*)0x7fff001feff2 = t688;
    *(uint8_t*)0x7fff001feff1 = t689;
    *(uint64_t*)0x7fff001feff0 = v9270;

    // 0x140043b18: push r14
    *(uint8_t*)0x7fff001fefef = t690;
    *(uint8_t*)0x7fff001fefee = t691;
    *(uint8_t*)0x7fff001fefed = t692;
    *(uint8_t*)0x7fff001fefec = t693;
    *(uint8_t*)0x7fff001fefeb = t694;
    *(uint8_t*)0x7fff001fefea = t695;
    *(uint8_t*)0x7fff001fefe9 = t696;
    *(uint64_t*)0x7fff001fefe8 = v9246;

    // 0x140043b1a: push r13
    *(uint8_t*)0x7fff001fefe7 = t697;
    *(uint8_t*)0x7fff001fefe6 = t698;
    *(uint8_t*)0x7fff001fefe5 = t699;
    *(uint8_t*)0x7fff001fefe4 = t700;
    *(uint8_t*)0x7fff001fefe3 = t701;
    *(uint8_t*)0x7fff001fefe2 = t702;
    *(uint8_t*)0x7fff001fefe1 = t703;
    *(uint64_t*)0x7fff001fefe0 = v9268;

    // 0x140043b1c: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v9244;

    // 0x140043b1e: push rsi
    *(uint8_t*)0x7fff001fefd7 = t704;
    *(uint8_t*)0x7fff001fefd6 = t705;
    *(uint8_t*)0x7fff001fefd5 = t706;
    *(uint8_t*)0x7fff001fefd4 = t707;
    *(uint8_t*)0x7fff001fefd3 = t708;
    *(uint8_t*)0x7fff001fefd2 = t709;
    *(uint8_t*)0x7fff001fefd1 = t710;
    *(uint64_t*)0x7fff001fefd0 = v9254;

    // 0x140043b1f: push rdi
    *(uint8_t*)0x7fff001fefcf = t711;
    *(uint8_t*)0x7fff001fefce = t712;
    *(uint8_t*)0x7fff001fefcd = t713;
    *(uint8_t*)0x7fff001fefcc = t714;
    *(uint8_t*)0x7fff001fefcb = t715;
    *(uint8_t*)0x7fff001fefca = t716;
    *(uint8_t*)0x7fff001fefc9 = t717;
    *(uint64_t*)0x7fff001fefc8 = v9286;

    // 0x140043b20: push rbx
    *(uint8_t*)0x7fff001fefc7 = t718;
    *(uint8_t*)0x7fff001fefc6 = t719;
    *(uint8_t*)0x7fff001fefc5 = t720;
    *(uint8_t*)0x7fff001fefc4 = t721;
    *(uint8_t*)0x7fff001fefc3 = t722;
    *(uint8_t*)0x7fff001fefc2 = t723;
    *(uint8_t*)0x7fff001fefc1 = t724;
    *(uint64_t*)0x7fff001fefc0 = v9284;

    // 0x140043b28: movdqa xmmword ptr [rsp + 0x120], xmm10
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint128_t*)0x7fff001fefb0 = 0x0;

    // 0x140043b32: movdqa xmmword ptr [rsp + 0x110], xmm9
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

    // 0x140043b3c: movdqa xmmword ptr [rsp + 0x100], xmm8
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

    // 0x140043b46: movdqa xmmword ptr [rsp + 0xf0], xmm7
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

    // 0x140043b4f: movdqa xmmword ptr [rsp + 0xe0], xmm6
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

    // 0x140043bbf: call 0x14027c200
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x1;
    *(uint8_t*)0x7fff001fee8b = 0x40;
    *(uint8_t*)0x7fff001fee8a = 0x4;
    *(uint8_t*)0x7fff001fee89 = 0x3b;
    *(uint64_t*)0x7fff001fee88 = 0x140043bc4;

    // 0x14027c21c: cmp r8, 0x40
    *(bytes<0>*)<sym> = t725;

    // 0x14027c222: test byte ptr [rip + 0xab017], 2
    *(bytes<0>*)<sym> = 0x2;

    // 0x14027c22b: cmp r8, 0x320
    *(bytes<0>*)<sym> = t726;

    // 0x14027c340: push rdi
    *(uint8_t*)0x7fff001fee87 = t727;
    *(uint8_t*)0x7fff001fee86 = t728;
    *(uint8_t*)0x7fff001fee85 = t729;
    *(uint8_t*)0x7fff001fee84 = t730;
    *(uint8_t*)0x7fff001fee83 = t731;
    *(uint8_t*)0x7fff001fee82 = t732;
    *(uint8_t*)0x7fff001fee81 = t733;
    *(uint64_t*)0x7fff001fee80 = v9501;

    // 0x14027c341: test byte ptr [rip + 0xaaef8], 1
    *(bytes<0>*)<sym> = 0x0;

    // 0x14027c37c: call 0x14027c3c0
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x1;
    *(uint8_t*)0x7fff001fee7b = 0x40;
    *(uint8_t*)0x7fff001fee7a = 0x27;
    *(uint8_t*)0x7fff001fee79 = 0xc3;
    *(uint64_t*)0x7fff001fee78 = 0x14027c381;

    // 0x14027c3c0: push r9
    *(uint8_t*)0x7fff001fee77 = 0x1;
    *(uint8_t*)0x7fff001fee76 = 0x1;
    *(uint8_t*)0x7fff001fee75 = 0x1;
    *(uint8_t*)0x7fff001fee74 = 0x1;
    *(uint8_t*)0x7fff001fee73 = 0x1;
    *(uint8_t*)0x7fff001fee72 = 0x1;
    *(uint8_t*)0x7fff001fee71 = 0x1;
    *(uint64_t*)0x7fff001fee70 = v9607;

    // 0x14027c3c2: push r8
    *(uint8_t*)0x7fff001fee6f = t734;
    *(uint8_t*)0x7fff001fee6e = t735;
    *(uint8_t*)0x7fff001fee6d = t736;
    *(uint8_t*)0x7fff001fee6c = t737;
    *(uint8_t*)0x7fff001fee6b = t738;
    *(uint8_t*)0x7fff001fee6a = t739;
    *(uint8_t*)0x7fff001fee69 = t740;
    *(uint64_t*)0x7fff001fee68 = v9566;

    // 0x14027c3c4: push rdx
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x0;
    *(uint8_t*)0x7fff001fee64 = 0x0;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x0;
    *(uint8_t*)0x7fff001fee61 = 0x0;
    *(uint64_t*)0x7fff001fee60 = v9609;

    // 0x14027c3c5: push rcx
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x7f;
    *(uint8_t*)0x7fff001fee5c = 0xff;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x1f;
    *(uint8_t*)0x7fff001fee59 = 0xee;
    *(uint64_t*)0x7fff001fee58 = v9582;

    // 0x14027c3c6: push rax
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x7f;
    *(uint8_t*)0x7fff001fee54 = 0xff;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x1f;
    *(uint8_t*)0x7fff001fee51 = 0xee;
    *(uint64_t*)0x7fff001fee50 = v9603;

    // 0x14027c3cb: movaps xmmword ptr [rsp + 0x20], xmm0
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

    // 0x14027c3d0: call 0x140272010
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x1;
    *(uint8_t*)0x7fff001fee1b = 0x40;
    *(uint8_t*)0x7fff001fee1a = 0x27;
    *(uint8_t*)0x7fff001fee19 = 0xc3;
    *(uint64_t*)0x7fff001fee18 = 0x14027c3d5;

    // 0x140272010: push rbx
    *(uint8_t*)0x7fff001fee17 = t741;
    *(uint8_t*)0x7fff001fee16 = t742;
    *(uint8_t*)0x7fff001fee15 = t743;
    *(uint8_t*)0x7fff001fee14 = t744;
    *(uint8_t*)0x7fff001fee13 = t745;
    *(uint8_t*)0x7fff001fee12 = t746;
    *(uint8_t*)0x7fff001fee11 = t747;
    *(uint64_t*)0x7fff001fee10 = v9503;

    // 0x14027202b: mov dword ptr [rsp], eax
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x3;
    *(uint8_t*)0x7fff001fee01 = 0x6;
    *(uint32_t*)0x7fff001fee00 = 0x306a9;

    // 0x14027202e: mov dword ptr [rsp + 4], ebx
    *(uint8_t*)0x7fff001fee07 = 0x2;
    *(uint8_t*)0x7fff001fee06 = 0x10;
    *(uint8_t*)0x7fff001fee05 = 0x8;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint32_t*)0x7fff001fee04 = 0x2100800;

    // 0x140272032: mov dword ptr [rsp + 8], ecx
    *(uint8_t*)0x7fff001fee0b = 0x7f;
    *(uint8_t*)0x7fff001fee0a = 0xba;
    *(uint8_t*)0x7fff001fee09 = 0xe3;
    *(uint32_t*)0x7fff001fee08 = 0x7fbae3ff;

    // 0x140272036: mov dword ptr [rsp + 0xc], edx
    *(uint8_t*)0x7fff001fee0f = 0xbf;
    *(uint8_t*)0x7fff001fee0e = 0xeb;
    *(uint8_t*)0x7fff001fee0d = 0xfb;
    *(uint8_t*)0x7fff001fee0c = 0xff;
    *(uint32_t*)0x7fff001fee0c = 0xbfebfbff;
```
