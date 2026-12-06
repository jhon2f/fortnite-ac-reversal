# Devirtualized pseudocode — chain driver_14042d140

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14042d140` |
| seed | `0xb99781a7236a8e29` |
| insns_emulated | `4000` |
| expected_insns | `13987` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x140f5396e` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3708 |
| raw mem_writes | 2310 |
| stmts after lifting | 6018 |
| constant-only writes before fold | 4299 |
| constant-only writes after fold  | 4299 |
| byte-stores coalesced | 224 |
| stmts killed by DCE | 3107 |
| CSE duplicate RHS avoided | 19 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.15 |

## Final register state (meta.final_regs)

```
   rax = 0xcc733b9e65a7534e
   rcx = 0x0
   rdx = 0x0
   r12 = 0x7fff001fee40
   r13 = 0x0
   rsp = 0x7fff001feb00
   rip = 0x140f53971
```

## CSE common sub-expressions

```
    t1 = (v3365 * v3085)
    t2 = zext<?>(v3372)
    t3 = (v3388 ^ v3375)
    t4 = (v3390 * v3375)
    t5 = (v3401 >> 0x3c)
    t6 = (v3410 >> 0x20)
    t7 = (v3412 >> (zext<64>(extract<7:0>(v3403)) & 0x3f))
    t8 = (v3419 ^ v3397)
    t9 = (v3436 * v3375)
   t10 = (v3449 ^ v3447)
   t11 = (v3451 * v3447)
   t12 = (v3462 >> 0x3c)
   t13 = (v3471 >> 0x20)
   t14 = (v3473 >> (zext<64>(extract<7:0>(v3464)) & 0x3f))
   t15 = (v3480 ^ v3458)
   t16 = (v3487 * v3447)
   t17 = (v3494 ^ v3443)
   t18 = (v3505 ^ v3498)
   t19 = (v3516 ^ v3514)
   t20 = (v3518 * v3514)
   t21 = (v3529 >> 0x3c)
   t22 = (v3538 >> 0x20)
   t23 = (v3540 >> (zext<64>(extract<7:0>(v3531)) & 0x3f))
   t24 = (v3547 ^ v3525)
   t25 = (v3554 * v3514)
   t26 = (v3561 ^ v3443)
   t27 = (v3572 ^ v3565)
   t28 = (v3373 ^ v3581)
   t29 = (v3583 * v3581)
   t30 = (v3594 >> 0x3c)
   t31 = (v3603 >> 0x20)
   t32 = (v3605 >> (zext<64>(extract<7:0>(v3596)) & 0x3f))
   t33 = (v3574 | v3507)
   t34 = (v3612 ^ v3590)
   t35 = (v3626 * v3581)
   t36 = (v3633 ^ v3443)
   t37 = (v3644 ^ v3637)
   t38 = (v3646 | v3619)
   t39 = concat(extract<63:8>(v3596), ((v3658 == 0) ? 0x1 : 0x0))
   t40 = zext<?>(v3692)
   t41 = zext<?>(v3695)
   t42 = zext<?>(v3703)
   t43 = concat(extract<63:8>(v3704), (extract<7:0>(v3367) + 0x65))
   t44 = concat(extract<63:8>(v3704), ((extract<7:0>(v3367) + 0x65) & 0x7f))
   t45 = concat(extract<63:8>(v3704), ((v3723 == 1) ? 0x1 : 0x0))
   t46 = zext<?>(v3731)
   t47 = zext<?>(v3734)
   t48 = concat(extract<63:8>(v3735), (extract<7:0>(v3734) + ((v3723 == 1) ? 0x1 : 0x0)))
   t49 = concat(extract<63:8>(v3735), ((v3755 == 1) ? 0x1 : 0x0))
   t50 = concat(0xe7b88457d8dfae, ((v3755 == 0) ? 0x1 : 0x0))
   t51 = concat(extract<63:8>(v3735), (((v3755 == 1) ? 0x1 : 0x0) & ((v3723 == 1) ? 0x1 : 0x0)))
   t52 = concat(extract<63:8>(v3735), ((((v3755 == 1) ? 0x1 : 0x0) & ((v3723 == 1) ? 0x1 : 0x0)) | ((v3755 == 0) ? 0x1 : 0x0)))
   t53 = concat(extract<63:8>(v3735), (((((v3755 == 1) ? 0x1 : 0x0) & ((v3723 == 1) ? 0x1 : 0x0)) | ((v3755 == 0) ? 0x1 : 0x0)) + extract<7:0>(v3695)))
   t54 = concat(extract<63:8>(v3735), ((((((v3755 == 1) ? 0x1 : 0x0) & ((v3723 == 1) ? 0x1 : 0x0)) | ((v3755 == 0) ? 0x1 : 0x0)) + extract<7:0>(v3695)) - 0x1))
   t55 = concat(extract<63:8>(v3735), (((((((v3755 == 1) ? 0x1 : 0x0) & ((v3723 == 1) ? 0x1 : 0x0)) | ((v3755 == 0) ? 0x1 : 0x0)) + extract<7:0>(v3695)) - 0x1) & 0x2))
   t56 = concat(extract<63:8>(v3735), ((((((((v3755 == 1) ? 0x1 : 0x0) & ((v3723 == 1) ? 0x1 : 0x0)) | ((v3755 == 0) ? 0x1 : 0x0)) + extract<7:0>(v3695)) - 0x1) & 0x2) >> 0x1))
   t57 = zext<?>(v3804)
   t58 = concat(extract<63:8>(v3812), (extract<7:0>(v3804) ^ ((((((((v3755 == 1) ? 0x1 : 0x0) & ((v3723 == 1) ? 0x1 : 0x0)) | ((v3755 == 0) ? 0x1 : 0x0)) + extract<7:0>(v3695)) - 0x1) & 0x2) >> 0x1)))
   t59 = concat(extract<63:8>(v3812), ((extract<7:0>(v3804) ^ ((((((((v3755 == 1) ? 0x1 : 0x0) & ((v3723 == 1) ? 0x1 : 0x0)) | ((v3755 == 0) ? 0x1 : 0x0)) + extract<7:0>(v3695)) - 0x1) & 0x2) >> 0x1)) & extract<7:0>(v3804)))
   t60 = concat(extract<63:8>(v3812), (((extract<7:0>(v3804) ^ ((((((((v3755 == 1) ? 0x1 : 0x0) & ((v3723 == 1) ? 0x1 : 0x0)) | ((v3755 == 0) ? 0x1 : 0x0)) + extract<7:0>(v3695)) - 0x1) & 0x2) >> 0x1)) & extract<7:0>(v3804)) ^ ((((((((v3755 == 1) ? 0x1 : 0x0) & ((v3723 == 1) ? 0x1 : 0x0)) | ((v3755 == 0) ? 0x1 : 0x0)) + extract<7:0>(v3695)) - 0x1) & 0x2) >> 0x1)))
   t61 = concat(extract<63:8>(v3812), ((((extract<7:0>(v3804) ^ ((((((((v3755 == 1) ? 0x1 : 0x0) & ((v3723 == 1) ? 0x1 : 0x0)) | ((v3755 == 0) ? 0x1 : 0x0)) + extract<7:0>(v3695)) - 0x1) & 0x2) >> 0x1)) & extract<7:0>(v3804)) ^ ((((((((v3755 == 1) ? 0x1 : 0x0) & ((v3723 == 1) ? 0x1 : 0x0)) | ((v3755 == 0) ? 0x1 : 0x0)) + extract<7:0>(v3695)) - 0x1) & 0x2) >> 0x1)) ^ 0x1))
   t62 = concat(extract<63:8>(v3812), (((((extract<7:0>(v3804) ^ ((((((((v3755 == 1) ? 0x1 : 0x0) & ((v3723 == 1) ? 0x1 : 0x0)) | ((v3755 == 0) ? 0x1 : 0x0)) + extract<7:0>(v3695)) - 0x1) & 0x2) >> 0x1)) & extract<7:0>(v3804)) ^ ((((((((v3755 == 1) ? 0x1 : 0x0) & ((v3723 == 1) ? 0x1 : 0x0)) | ((v3755 == 0) ? 0x1 : 0x0)) + extract<7:0>(v3695)) - 0x1) & 0x2) >> 0x1)) ^ 0x1) & ((v3658 == 0) ? 0x1 : 0x0)))
   t63 = concat(extract<63:8>(v3849), (extract<7:0>(v3804) ^ (((((extract<7:0>(v3804) ^ ((((((((v3755 == 1) ? 0x1 : 0x0) & ((v3723 == 1) ? 0x1 : 0x0)) | ((v3755 == 0) ? 0x1 : 0x0)) + extract<7:0>(v3695)) - 0x1) & 0x2) >> 0x1)) & extract<7:0>(v3804)) ^ ((((((((v3755 == 1) ? 0x1 : 0x0) & ((v3723 == 1) ? 0x1 : 0x0)) | ((v3755 == 0) ? 0x1 : 0x0)) + extract<7:0>(v3695)) - 0x1) & 0x2) >> 0x1)) ^ 0x1) & ((v3658 == 0) ? 0x1 : 0x0))))
   t64 = concat(extract<63:8>(v3849), ((extract<7:0>(v3804) ^ (((((extract<7:0>(v3804) ^ ((((((((v3755 == 1) ? 0x1 : 0x0) & ((v3723 == 1) ? 0x1 : 0x0)) | ((v3755 == 0) ? 0x1 : 0x0)) + extract<7:0>(v3695)) - 0x1) & 0x2) >> 0x1)) & extract<7:0>(v3804)) ^ ((((((((v3755 == 1) ? 0x1 : 0x0) & ((v3723 == 1) ? 0x1 : 0x0)) | ((v3755 == 0) ? 0x1 : 0x0)) + extract<7:0>(v3695)) - 0x1) & 0x2) >> 0x1)) ^ 0x1) & ((v3658 == 0) ? 0x1 : 0x0))) & extract<7:0>(v3804)))
   t65 = concat(extract<63:8>(v3849), (((extract<7:0>(v3804) ^ (((((extract<7:0>(v3804) ^ ((((((((v3755 == 1) ? 0x1 : 0x0) & ((v3723 == 1) ? 0x1 : 0x0)) | ((v3755 == 0) ? 0x1 : 0x0)) + extract<7:0>(v3695)) - 0x1) & 0x2) >> 0x1)) & extract<7:0>(v3804)) ^ ((((((((v3755 == 1) ? 0x1 : 0x0) & ((v3723 == 1) ? 0x1 : 0x0)) | ((v3755 == 0) ? 0x1 : 0x0)) + extract<7:0>(v3695)) - 0x1) & 0x2) >> 0x1)) ^ 0x1) & ((v3658 == 0) ? 0x1 : 0x0))) & extract<7:0>(v3804)) ^ (((((extract<7:0>(v3804) ^ ((((((((v3755 == 1) ? 0x1 : 0x0) & ((v3723 == 1) ? 0x1 : 0x0)) | ((v3755 == 0) ? 0x1 : 0x0)) + extract<7:0>(v3695)) - 0x1) & 0x2) >> 0x1)) & extract<7:0>(v3804)) ^ ((((((((v3755 == 1) ? 0x1 : 0x0) & ((v3723 == 1) ? 0x1 : 0x0)) | ((v3755 == 0) ? 0x1 : 0x0)) + extract<7:0>(v3695)) - 0x1) & 0x2) >> 0x1)) ^ 0x1) & ((v3658 == 0) ? 0x1 : 0x0))))
   t66 = zext<?>(v3873)
   t67 = zext<?>(v3891)
   t68 = (v3428 * v3892)
   t69 = (v3923 + v3899)
   t70 = (v4016 * v3892)
   t71 = (v4046 + v4054)
   t72 = (v4199 * v3892)
   t73 = (v4217 + v4225)
   t74 = zext<?>(v4273)
   t75 = zext<?>(v4281)
   t76 = zext<?>(v4286)
   t77 = zext<?>(v4295)
   t78 = (v4329 - v3903)
   t79 = (v4331 * v3892)
   t80 = (v4339 + v4319)
   t81 = (v4357 & v4355)
   t82 = (v4366 >> 0x27)
   t83 = (0x10 + v4327)
   t84 = (v4375 & v4355)
   t85 = zext<?>(v4392)
   t86 = zext<?>(v4395)
   t87 = (v4396 << 0x27)
   t88 = (v4377 - v4315)
   t89 = (v4430 + v4423)
   t90 = (v4438 * v3892)
   t91 = (v4446 + v4319)
   t92 = (0x20 + v4327)
   t93 = (v4481 & v4355)
   t94 = zext<?>(v4498)
   t95 = zext<?>(v4501)
   t96 = (v4502 << 0x27)
   t97 = (v4483 - v4315)
   t98 = (v4517 + v4510)
   t99 = (v4525 * v3892)
  t100 = (v4533 + v4319)
  t101 = (0x30 + v4327)
  t102 = (v4568 & v4355)
  t103 = zext<?>(v4585)
  t104 = zext<?>(v4588)
  t105 = (v4589 << 0x27)
  t106 = (v4570 - v4315)
  t107 = (v4604 + v4597)
  t108 = (v4612 * v3892)
  t109 = (v4620 + v4319)
  t110 = (0x3c + v4327)
  t111 = (v4655 & v4355)
  t112 = zext<?>(v4672)
  t113 = (v4673 << 0x27)
  t114 = (v4657 - v4315)
  t115 = (v4688 + v4681)
  t116 = (v4696 * v3892)
  t117 = (v4704 + v4319)
  t118 = (v4768 * v3892)
  t119 = (v4776 + v4319)
  t120 = (v4863 * v3892)
  t121 = (v4898 + v4319)
  t122 = (v4977 * v3892)
  t123 = (v4985 + v4950)
  t124 = (v10777 ^ v10773)
  t125 = (v10779 * v10773)
  t126 = (v10790 >> 0x3c)
  t127 = (v10799 >> 0x20)
  t128 = (v10801 >> (zext<64>(extract<7:0>(v10792)) & 0x3f))
  t129 = (v10808 ^ v10786)
  t130 = (v10827 * v10773)
  t131 = (v10840 ^ v10838)
  t132 = (v10842 * v10838)
  t133 = (v10853 >> 0x3c)
  t134 = (v10862 >> 0x20)
  t135 = (v10864 >> (zext<64>(extract<7:0>(v10855)) & 0x3f))
  t136 = (v10871 ^ v10849)
  t137 = (v10878 * v10838)
  t138 = (v10885 ^ v10834)
  t139 = concat(0x0, ((v10951 == 1) ? 0x1 : 0x0))
  t140 = (v10970 ^ v10968)
  t141 = (v10972 * v10968)
  t142 = (v10983 >> 0x3c)
  t143 = (v10992 >> 0x20)
  t144 = (v10994 >> (zext<64>(extract<7:0>(v10985)) & 0x3f))
  t145 = (v11001 ^ v10979)
  t146 = (v11008 * v10968)
  t147 = (v11015 ^ v10834)
  t148 = concat(0x0, ((v11041 == 1) ? 0x1 : 0x0))
  t149 = zext<?>(v11045)
  t150 = (v11057 ^ v11055)
  t151 = (v11059 * v11055)
  t152 = (v11070 >> 0x3c)
  t153 = (v11079 >> 0x20)
  t154 = (v11081 >> (zext<64>(extract<7:0>(v11072)) & 0x3f))
  t155 = (v11088 ^ v11066)
  t156 = (v11095 * v11055)
  t157 = zext<?>(v11106)
  t158 = concat(extract<63:8>(v11107), (((v10951 == 1) ? 0x1 : 0x0) & ((v11041 == 1) ? 0x1 : 0x0)))
  t159 = (v11102 ^ v10834)
  t160 = concat(0x0, ((v11147 == 1) ? 0x1 : 0x0))
  t161 = zext<?>(v11151)
  t162 = (v10775 ^ v11161)
  t163 = (v11163 * v11161)
  t164 = (v11174 >> 0x3c)
  t165 = (v11183 >> 0x20)
  t166 = (v11185 >> (zext<64>(extract<7:0>(v11176)) & 0x3f))
  t167 = (v11192 ^ v11170)
  t168 = (v11199 * v11161)
  t169 = (v11206 ^ v10834)
  t170 = (v11210 - v10819)
  t171 = (v11246 + v11238)
  t172 = concat(extract<63:8>(v11802), 0x0)
  t173 = (v11851 - v11849)
  t174 = (v11896 * v11849)
  t175 = (v11920 - v11849)
  t176 = (v11961 + v11953)
  t177 = zext<?>(v13652)
  t178 = zext<?>(v13664)
  t179 = (v14225 * v14227)
  t180 = (v14227 * v14252)
  t181 = (v14268 + v14286)
  t182 = (v14348 * v14350)
  t183 = (v14350 * v14360)
  t184 = (v19826 * v19828)
  t185 = (v19828 * v19840)
  t186 = (v19856 + v14286)
  t187 = -(v22380)
  t188 = extract<63:56>(v2048)
  t189 = extract<55:48>(v2048)
  t190 = extract<47:40>(v2048)
  t191 = extract<39:32>(v2048)
  t192 = extract<31:24>(v2048)
  t193 = extract<23:16>(v2048)
  t194 = extract<15:8>(v2048)
  t195 = extract<63:56>(v2050)
  t196 = extract<55:48>(v2050)
  t197 = extract<47:40>(v2050)
  t198 = extract<39:32>(v2050)
  t199 = extract<31:24>(v2050)
  t200 = extract<23:16>(v2050)
  t201 = extract<15:8>(v2050)
  t202 = extract<63:56>(v2054)
  t203 = extract<55:48>(v2054)
  t204 = extract<47:40>(v2054)
  t205 = extract<39:32>(v2054)
  t206 = extract<31:24>(v2054)
  t207 = extract<23:16>(v2054)
  t208 = extract<15:8>(v2054)
  t209 = extract<63:56>(v2058)
  t210 = extract<55:48>(v2058)
  t211 = extract<47:40>(v2058)
  t212 = extract<39:32>(v2058)
  t213 = extract<31:24>(v2058)
  t214 = extract<23:16>(v2058)
  t215 = extract<15:8>(v2058)
  t216 = extract<63:56>(v2056)
  t217 = extract<55:48>(v2056)
  t218 = extract<47:40>(v2056)
  t219 = extract<39:32>(v2056)
  t220 = extract<31:24>(v2056)
  t221 = extract<23:16>(v2056)
  t222 = extract<15:8>(v2056)
  t223 = extract<63:56>(v2051)
  t224 = extract<55:48>(v2051)
  t225 = extract<47:40>(v2051)
  t226 = extract<39:32>(v2051)
  t227 = extract<31:24>(v2051)
  t228 = extract<23:16>(v2051)
  t229 = extract<15:8>(v2051)
  t230 = extract<63:56>(v2053)
  t231 = extract<55:48>(v2053)
  t232 = extract<47:40>(v2053)
  t233 = extract<39:32>(v2053)
  t234 = extract<31:24>(v2053)
  t235 = extract<23:16>(v2053)
  t236 = extract<15:8>(v2053)
  t237 = extract<63:56>(v2055)
  t238 = extract<55:48>(v2055)
  t239 = extract<47:40>(v2055)
  t240 = extract<39:32>(v2055)
  t241 = extract<31:24>(v2055)
  t242 = extract<23:16>(v2055)
  t243 = extract<15:8>(v2055)
  t244 = extract<63:56>(v2057)
  t245 = extract<55:48>(v2057)
  t246 = extract<47:40>(v2057)
  t247 = extract<39:32>(v2057)
  t248 = extract<31:24>(v2057)
  t249 = extract<23:16>(v2057)
  t250 = extract<15:8>(v2057)
  t251 = extract<63:56>(v2403)
  t252 = extract<55:48>(v2403)
  t253 = extract<47:40>(v2403)
  t254 = extract<39:32>(v2403)
  t255 = extract<31:24>(v2403)
  t256 = extract<23:16>(v2403)
  t257 = extract<15:8>(v2403)
  t258 = extract<63:56>(v2059)
  t259 = extract<55:48>(v2059)
  t260 = extract<47:40>(v2059)
  t261 = extract<39:32>(v2059)
  t262 = extract<31:24>(v2059)
  t263 = extract<23:16>(v2059)
  t264 = extract<15:8>(v2059)
  t265 = extract<63:56>(v2049)
  t266 = extract<55:48>(v2049)
  t267 = extract<47:40>(v2049)
  t268 = extract<39:32>(v2049)
  t269 = extract<31:24>(v2049)
  t270 = extract<23:16>(v2049)
  t271 = extract<15:8>(v2049)
  t272 = extract<63:56>(v3085)
  t273 = extract<55:48>(v3085)
  t274 = extract<47:40>(v3085)
  t275 = extract<39:32>(v3085)
  t276 = extract<31:24>(v3085)
  t277 = extract<23:16>(v3085)
  t278 = extract<15:8>(v3085)
  t279 = extract<63:56>(v3124)
  t280 = extract<55:48>(v3124)
  t281 = extract<47:40>(v3124)
  t282 = extract<39:32>(v3124)
  t283 = extract<31:24>(v3124)
  t284 = extract<23:16>(v3124)
  t285 = extract<15:8>(v3124)
  t286 = extract<63:56>(v3189)
  t287 = extract<55:48>(v3189)
  t288 = extract<47:40>(v3189)
  t289 = extract<39:32>(v3189)
  t290 = extract<31:24>(v3189)
  t291 = extract<23:16>(v3189)
  t292 = extract<15:8>(v3189)
  t293 = extract<63:56>(v3215)
  t294 = extract<55:48>(v3215)
  t295 = extract<47:40>(v3215)
  t296 = extract<39:32>(v3215)
  t297 = extract<31:24>(v3215)
  t298 = extract<23:16>(v3215)
  t299 = extract<15:8>(v3215)
  t300 = extract<63:56>(v3254)
  t301 = extract<55:48>(v3254)
  t302 = extract<47:40>(v3254)
  t303 = extract<39:32>(v3254)
  t304 = extract<31:24>(v3254)
  t305 = extract<23:16>(v3254)
  t306 = extract<15:8>(v3254)
  t307 = extract<63:56>(v3293)
  t308 = extract<55:48>(v3293)
  t309 = extract<47:40>(v3293)
  t310 = extract<39:32>(v3293)
  t311 = extract<31:24>(v3293)
  t312 = extract<23:16>(v3293)
  t313 = extract<15:8>(v3293)
  t314 = extract<15:0>(v3367)
  t315 = zext<?>(v3371)
  t316 = extract<31:0>(v3367)
  t317 = (v3692 >> 0xe)
  t318 = (((extract<7:0>(v3367) + 0x65) & 0x7f) - 0x65)
  t319 = (v3731 >> 0x7)
  t320 = ((extract<7:0>(v3734) + ((v3723 == 1) ? 0x1 : 0x0)) & 0x7f)
  t321 = (extract<31:0>(v3367) >> 0xf)
  t322 = (((extract<7:0>(v3804) ^ (((((extract<7:0>(v3804) ^ ((((((((v3755 == 1) ? 0x1 : 0x0) & ((v3723 == 1) ? 0x1 : 0x0)) | ((v3755 == 0) ? 0x1 : 0x0)) + extract<7:0>(v3695)) - 0x1) & 0x2) >> 0x1)) & extract<7:0>(v3804)) ^ ((((((((v3755 == 1) ? 0x1 : 0x0) & ((v3723 == 1) ? 0x1 : 0x0)) | ((v3755 == 0) ? 0x1 : 0x0)) + extract<7:0>(v3695)) - 0x1) & 0x2) >> 0x1)) ^ 0x1) & ((v3658 == 0) ? 0x1 : 0x0))) & extract<7:0>(v3804)) ^ (((((extract<7:0>(v3804) ^ ((((((((v3755 == 1) ? 0x1 : 0x0) & ((v3723 == 1) ? 0x1 : 0x0)) | ((v3755 == 0) ? 0x1 : 0x0)) + extract<7:0>(v3695)) - 0x1) & 0x2) >> 0x1)) & extract<7:0>(v3804)) ^ ((((((((v3755 == 1) ? 0x1 : 0x0) & ((v3723 == 1) ? 0x1 : 0x0)) | ((v3755 == 0) ? 0x1 : 0x0)) + extract<7:0>(v3695)) - 0x1) & 0x2) >> 0x1)) ^ 0x1) & ((v3658 == 0) ? 0x1 : 0x0)))
  t323 = zext<?>(v3872)
  t324 = extract<63:56>(v3874)
  t325 = extract<55:48>(v3874)
  t326 = extract<47:40>(v3874)
  t327 = extract<39:32>(v3874)
  t328 = extract<31:24>(v3873)
  t329 = extract<23:16>(v3873)
  t330 = extract<15:8>(v3873)
  t331 = (v3873 & 0x1)
  t332 = (v4273 * 0x2cb67f52)
  t333 = (0x7bc561db + v4281)
  t334 = (v4286 + 0xeee20dc7)
  t335 = extract<31:24>(v4295)
  t336 = extract<23:16>(v4295)
  t337 = extract<15:8>(v4295)
  t338 = (v4377 - 0x10)
  t339 = extract<31:0>(v4368)
  t340 = (v4392 + zext<?>(v4386))
  t341 = (v4483 - 0x20)
  t342 = (v4498 + zext<?>(v4492))
  t343 = (v4570 - v4359)
  t344 = (v4585 + zext<?>(v4579))
  t345 = (v4657 - 0x3c)
  t346 = (extract<31:0>(v4368) + zext<?>(v4666))
  t347 = (v10929 - v10936)
  t348 = (v11019 - v11026)
  t349 = extract<31:0>(v11043)
  t350 = ((v11041 == 1) ? 0x1 : 0x0)
  t351 = extract<31:0>(v10955)
  t352 = (v11125 - v11132)
  t353 = extract<31:0>(v11149)
  t354 = ((v11147 == 1) ? 0x1 : 0x0)
  t355 = extract<63:56>(v12019)
  t356 = extract<55:48>(v12019)
  t357 = extract<47:40>(v12019)
  t358 = extract<39:32>(v12019)
  t359 = extract<31:24>(v12019)
  t360 = extract<23:16>(v12019)
  t361 = extract<15:8>(v12019)
  t362 = (extract<31:0>(v13662) & extract<31:0>(v11149))
  t363 = extract<63:56>(v14327)
  t364 = extract<55:48>(v14327)
  t365 = extract<47:40>(v14327)
  t366 = extract<39:32>(v14327)
  t367 = extract<31:24>(v14327)
  t368 = extract<23:16>(v14327)
  t369 = extract<15:8>(v14327)
  t370 = extract<63:56>(v14628)
  t371 = extract<55:48>(v14628)
  t372 = extract<47:40>(v14628)
  t373 = extract<39:32>(v14628)
  t374 = extract<31:24>(v14628)
  t375 = extract<23:16>(v14628)
  t376 = extract<15:8>(v14628)
  t377 = extract<63:56>(v19884)
  t378 = extract<55:48>(v19884)
  t379 = extract<47:40>(v19884)
  t380 = extract<39:32>(v19884)
  t381 = extract<31:24>(v19884)
  t382 = extract<23:16>(v19884)
  t383 = extract<15:8>(v19884)
  t384 = extract<63:56>(v22301)
  t385 = extract<55:48>(v22301)
  t386 = extract<47:40>(v22301)
  t387 = extract<39:32>(v22301)
  t388 = extract<31:24>(v22301)
  t389 = extract<23:16>(v22301)
  t390 = extract<15:8>(v22301)
  t391 = extract<63:56>(v22396)
  t392 = extract<55:48>(v22396)
  t393 = extract<47:40>(v22396)
  t394 = extract<39:32>(v22396)
  t395 = extract<31:24>(v22396)
  t396 = extract<23:16>(v22396)
  t397 = extract<15:8>(v22396)
  t398 = extract<63:56>(v22663)
  t399 = extract<55:48>(v22663)
  t400 = extract<47:40>(v22663)
  t401 = extract<39:32>(v22663)
  t402 = extract<31:24>(v22663)
  t403 = extract<23:16>(v22663)
  t404 = extract<15:8>(v22663)
  t405 = extract<63:56>(v22768)
  t406 = extract<55:48>(v22768)
  t407 = extract<47:40>(v22768)
  t408 = extract<39:32>(v22768)
  t409 = extract<31:24>(v22768)
  t410 = extract<23:16>(v22768)
  t411 = extract<15:8>(v22768)
  t412 = extract<63:56>(v22891)
  t413 = extract<55:48>(v22891)
  t414 = extract<47:40>(v22891)
  t415 = extract<39:32>(v22891)
  t416 = extract<31:24>(v22891)
  t417 = extract<23:16>(v22891)
  t418 = extract<15:8>(v22891)
  t419 = extract<63:56>(v23076)
  t420 = extract<55:48>(v23076)
  t421 = extract<47:40>(v23076)
  t422 = extract<39:32>(v23076)
  t423 = extract<31:24>(v23076)
  t424 = extract<23:16>(v23076)
  t425 = extract<15:8>(v23076)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14153a861: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140f4f8fd: mov rbp, rsp
    rbp = v2770;

    // 0x140f4f900: sub rsp, 0x330
    rsp = 0x7fff001feb00;

    // 0x140f4f907: mov r9, qword ptr [r12 + 0xa8]
    r9 = v2315;

    // 0x140f4f90f: mov r10, qword ptr [r12 + 0x198]
    r10 = v2731;

    // 0x140f4f936: mov rsi, rdx
    rsi = v2822;

    // 0x140f4f943: mov rcx, r14
    rcx = v2828;

    // 0x140f4f95d: add rax, rdx
    rax = v2860;

    // 0x140f4f96d: mov rcx, r14
    rcx = v2828;

    // 0x140f4f98e: add r8, rdi
    r8 = v2920;

    // 0x140f4f99e: mov rcx, r14
    rcx = v2828;

    // 0x140f4f9bc: add r11, rdi
    r11 = v2980;

    // 0x140f4f9c9: mov rdi, r10
    rdi = v2794;

    // 0x140f4f9f6: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x140f4fa0e: mov rdx, qword ptr [r12 + 8]
    rdx = v2048;

    // 0x140f4fa2f: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2050;

    // 0x140f4fa59: mov r13, qword ptr [r12 + 0xc0]
    r13 = v2390;

    // 0x140f4fa68: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x140f4fa77: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x140f4fa83: mov rcx, qword ptr [r12 + 0xf8]
    rcx = v2053;

    // 0x140f4fab0: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x140f4fada: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x140f4fb11: movdqu xmm0, xmmword ptr [rcx + rax]
    zmm0 = 0x0;

    // 0x140f4fb3e: imul rbx, rdx
    rbx = t1;

    // 0x140f4fb42: movzx edx, bx
    rdx = t2;

    // 0x140f4fb56: mov r12, rdx
    r12 = v3373;

    // 0x140f4fb59: xor r12, r15
    r12 = t3;

    // 0x140f4fb5c: imul r12, r15
    r12 = t4;

    // 0x140f4fb60: mov rcx, r12
    rcx = v3397;

    // 0x140f4fb63: shr rcx, 0x3c
    rcx = t5;

    // 0x140f4fb67: mov rax, r12
    rax = v3397;

    // 0x140f4fb6a: shr rax, 0x20
    rax = t6;

    // 0x140f4fb6e: shr rax, cl
    rax = t7;

    // 0x140f4fb7e: xor rax, r12
    rax = t8;

    // 0x140f4fb81: imul rax, r15
    rax = t9;

    // 0x140f4fb8f: mov r13, rdx
    r13 = v3373;

    // 0x140f4fb92: xor r13, r15
    r13 = t10;

    // 0x140f4fb95: imul r13, r15
    r13 = t11;

    // 0x140f4fb99: mov rcx, r13
    rcx = v3458;

    // 0x140f4fb9c: shr rcx, 0x3c
    rcx = t12;

    // 0x140f4fba0: mov r12, r13
    r12 = v3458;

    // 0x140f4fba3: shr r12, 0x20
    r12 = t13;

    // 0x140f4fba7: shr r12, cl
    r12 = t14;

    // 0x140f4fbaa: xor r12, r13
    r12 = t15;

    // 0x140f4fbad: imul r12, r15
    r12 = t16;

    // 0x140f4fbb1: xor r12, rax
    r12 = t17;

    // 0x140f4fbbe: xor r13, r12
    r13 = t18;

    // 0x140f4fbcb: mov r15, rdx
    r15 = v3373;

    // 0x140f4fbce: xor r15, rsi
    r15 = t19;

    // 0x140f4fbd1: imul r15, rsi
    r15 = t20;

    // 0x140f4fbd5: mov rcx, r15
    rcx = v3525;

    // 0x140f4fbd8: shr rcx, 0x3c
    rcx = t21;

    // 0x140f4fbdc: mov r12, r15
    r12 = v3525;

    // 0x140f4fbdf: shr r12, 0x20
    r12 = t22;

    // 0x140f4fbe3: shr r12, cl
    r12 = t23;

    // 0x140f4fbe6: xor r12, r15
    r12 = t24;

    // 0x140f4fbe9: imul r12, rsi
    r12 = t25;

    // 0x140f4fbed: xor r12, rax
    r12 = t26;

    // 0x140f4fbfa: xor r15, r12
    r15 = t27;

    // 0x140f4fc07: xor rdx, rsi
    rdx = t28;

    // 0x140f4fc0a: imul rdx, rsi
    rdx = t29;

    // 0x140f4fc0e: mov rcx, rdx
    rcx = v3590;

    // 0x140f4fc11: shr rcx, 0x3c
    rcx = t30;

    // 0x140f4fc15: mov r12, rdx
    r12 = v3590;

    // 0x140f4fc18: shr r12, 0x20
    r12 = t31;

    // 0x140f4fc1c: shr r12, cl
    r12 = t32;

    // 0x140f4fc1f: or r15, r13
    r15 = t33;

    // 0x140f4fc22: xor r12, rdx
    r12 = t34;

    // 0x140f4fc25: imul r12, rsi
    r12 = t35;

    // 0x140f4fc29: xor r12, rax
    r12 = t36;

    // 0x140f4fc36: xor rax, r12
    rax = t37;

    // 0x140f4fc39: or rax, r15
    rax = t38;

    // 0x140f4fc63: setne cl
    rcx = t39;

    // 0x140f4fc66: mov eax, ebx
    rax = t40;

    // 0x140f4fc68: shr eax, 0xe
    rax = t41;

    // 0x140f4fc6b: mov edx, ebx
    rdx = t42;

    // 0x140f4fc6d: add dl, 0x65
    rdx = t43;

    // 0x140f4fc70: and dl, 0x7f
    rdx = t44;

    // 0x140f4fc76: setb dl
    rdx = t45;

    // 0x140f4fc79: mov esi, ebx
    rsi = t46;

    // 0x140f4fc7b: shr esi, 7
    rsi = t47;

    // 0x140f4fc7e: add sil, dl
    rsi = t48;

    // 0x140f4fc85: sete sil
    rsi = t49;

    // 0x140f4fc89: setne r8b
    r8 = t50;

    // 0x140f4fc8d: and sil, dl
    rsi = t51;

    // 0x140f4fc90: or sil, r8b
    rsi = t52;

    // 0x140f4fc93: add sil, al
    rsi = t53;

    // 0x140f4fc96: dec sil
    rsi = t54;

    // 0x140f4fc99: and sil, 2
    rsi = t55;

    // 0x140f4fc9d: shr sil, 1
    rsi = t56;

    // 0x140f4fca0: shr ebx, 0xf
    rbx = t57;

    // 0x140f4fca3: mov eax, ebx
    rax = t57;

    // 0x140f4fca5: xor al, sil
    rax = t58;

    // 0x140f4fca8: and al, bl
    rax = t59;

    // 0x140f4fcaa: xor al, sil
    rax = t60;

    // 0x140f4fcad: xor al, 1
    rax = t61;

    // 0x140f4fcaf: and al, cl
    rax = t62;

    // 0x140f4fcb1: mov ecx, ebx
    rcx = t57;

    // 0x140f4fcb3: xor cl, al
    rcx = t63;

    // 0x140f4fcb5: and cl, bl
    rcx = t64;

    // 0x140f4fcb7: xor cl, al
    rcx = t65;

    // 0x140f4fcb9: movzx eax, cl
    rax = t66;

    // 0x140f4fcbc: mov edx, eax
    rdx = t66;

    // 0x140f4fcbe: mov r13, rax
    r13 = v3874;

    // 0x140f4fcc5: and edx, 1
    rdx = t67;

    // 0x140f4fcc8: imul rdi, rdx
    rdi = t68;

    // 0x140f4fcd6: mov r11, qword ptr [rbp - 0xa0]
    r11 = v2792;

    // 0x140f4fce0: sub r10, r14
    r10 = v3915;

    // 0x140f4fce3: add r10, rdi
    r10 = t69;

    // 0x140f4fce9: add r9, r14
    r9 = v3939;

    // 0x140f4fcec: mov rbx, qword ptr [rbp - 0x78]
    rbx = v3072;

    // 0x140f4fcf4: add r9, r10
    r9 = v3947;

    // 0x140f4fd11: mov r8, qword ptr [rbp - 0x10]
    r8 = v2998;

    // 0x140f4fd2c: mov rcx, rsi
    rcx = v3986;

    // 0x140f4fd3f: mov r14, r11
    r14 = v3913;

    // 0x140f4fd5c: imul rdi, rdx
    rdi = t70;

    // 0x140f4fd60: add rcx, rdi
    rcx = t71;

    // 0x140f4fd6c: mov rsi, rbx
    rsi = v3955;

    // 0x140f4fd7b: mov r11, qword ptr [rbp - 0x20]
    r11 = v3150;

    // 0x140f4fd7f: sub rax, r11
    rax = v4074;

    // 0x140f4fd8e: mov r10, qword ptr [rbp - 0x28]
    r10 = v3137;

    // 0x140f4fd92: sbb rdi, r10
    rdi = v4097;

    // 0x140f4fd9d: add rax, r11
    rax = v4087;

    // 0x140f4fda3: movq xmm2, rdi
    zmm2 = 0x0;

    // 0x140f4fdad: punpcklqdq xmm3, xmm2
    zmm3 = 0x0;

    // 0x140f4fdd1: mov rbx, r8
    rbx = v3975;

    // 0x140f4fdf4: imul rdi, rdx
    rdi = t72;

    // 0x140f4fdf8: add rcx, rdi
    rcx = t73;

    // 0x140f4fe12: mov r8d, r13d
    r8 = t66;

    // 0x140f4fe15: and r8d, 1
    r8 = t74;

    // 0x140f4fe19: imul r8d, edi
    r8 = t75;

    // 0x140f4fe1d: add eax, r8d
    rax = t76;

    // 0x140f4fe20: add eax, 0xeee20dc7
    rax = t77;

    // 0x140f4fe2d: mov r11, r15
    r11 = v3903;

    // 0x140f4fe30: mov rdi, r15
    rdi = v3903;

    // 0x140f4fe36: mov r13, qword ptr [rbp - 0x40]
    r13 = v3254;

    // 0x140f4fe3a: mov rax, r13
    rax = v4327;

    // 0x140f4fe3d: sub rax, r15
    rax = t78;

    // 0x140f4fe40: imul rax, rdx
    rax = t79;

    // 0x140f4fe44: add rax, rdi
    rax = t80;

    // 0x140f4fe55: mov r8, r13
    r8 = v4327;

    // 0x140f4fe58: and r8, r15
    r8 = t81;

    // 0x140f4fe5b: mov rcx, r13
    rcx = v4327;

    // 0x140f4fe5e: shr rcx, 0x27
    rcx = t82;

    // 0x140f4fe62: lea r9, [r13 + 0x10]
    r9 = t83;

    // 0x140f4fe66: and r9, r15
    r9 = t84;

    // 0x140f4fe6d: mov r10d, ecx
    r10 = t85;

    // 0x140f4fe70: adc r10d, 0
    r10 = t86;

    // 0x140f4fe79: shl r10, 0x27
    r10 = t87;

    // 0x140f4fe7d: sub r9, r11
    r9 = t88;

    // 0x140f4fe80: add r9, r10
    r9 = t89;

    // 0x140f4fe83: imul r9, rdx
    r9 = t90;

    // 0x140f4fe87: add r9, rdi
    r9 = t91;

    // 0x140f4fe93: lea rax, [r13 + 0x20]
    rax = t92;

    // 0x140f4fe97: and rax, r15
    rax = t93;

    // 0x140f4fe9e: mov r9d, ecx
    r9 = t94;

    // 0x140f4fea1: adc r9d, 0
    r9 = t95;

    // 0x140f4fea5: shl r9, 0x27
    r9 = t96;

    // 0x140f4fea9: sub rax, r11
    rax = t97;

    // 0x140f4feac: add rax, r9
    rax = t98;

    // 0x140f4feaf: imul rax, rdx
    rax = t99;

    // 0x140f4feb3: add rax, rdi
    rax = t100;

    // 0x140f4febf: lea rax, [r13 + 0x30]
    rax = t101;

    // 0x140f4fec3: and rax, r15
    rax = t102;

    // 0x140f4fec9: mov r8d, ecx
    r8 = t103;

    // 0x140f4fecc: adc r8d, 0
    r8 = t104;

    // 0x140f4fed0: shl r8, 0x27
    r8 = t105;

    // 0x140f4fed4: sub rax, r11
    rax = t106;

    // 0x140f4fed7: add rax, r8
    rax = t107;

    // 0x140f4feda: imul rax, rdx
    rax = t108;

    // 0x140f4fede: add rax, rdi
    rax = t109;

    // 0x140f4feea: lea rax, [r13 + 0x3c]
    rax = t110;

    // 0x140f4feee: and rax, r15
    rax = t111;

    // 0x140f4fef5: adc ecx, 0
    rcx = t112;

    // 0x140f4fef8: shl rcx, 0x27
    rcx = t113;

    // 0x140f4fefc: sub rax, r11
    rax = t114;

    // 0x140f4feff: add rax, rcx
    rax = t115;

    // 0x140f4ff02: imul rax, rdx
    rax = t116;

    // 0x140f4ff06: add rax, rdi
    rax = t117;

    // 0x140f4ff12: mov r8, qword ptr [rbp - 0xa0]
    r8 = v2792;

    // 0x140f4ff39: imul r9, rdx
    r9 = t118;

    // 0x140f4ff3d: add r9, rdi
    r9 = t119;

    // 0x140f4ff44: mov r10, rsi
    r10 = v4072;

    // 0x140f4ff4f: mov r15, qword ptr [rbp - 0x18]
    r15 = v3202;

    // 0x140f4ff53: mov rax, r15
    rax = v4811;

    // 0x140f4ff9e: imul rcx, rdx
    rcx = t120;

    // 0x140f4ffa2: add rcx, rdi
    rcx = t121;

    // 0x140f4ffa9: mov rax, qword ptr [rcx + r12]
    rax = v4815;

    // 0x140f4ffb9: add r12, rsi
    r12 = v4026;

    // 0x140f4ffc3: sub rdi, rsi
    rdi = v4319;

    // 0x140f4ffe3: imul rcx, rdx
    rcx = t122;

    // 0x140f4ffe7: add rcx, rdi
    rcx = t123;

    // 0x140f4ffea: mov rsi, rcx
    rsi = v4989;

    // 0x140f4ffed: mov rcx, r15
    rcx = v4811;

    // 0x140f4fffe: mov rax, rcx
    rax = v5001;

    // 0x140f50004: mov r11, rax
    r11 = v5012;

    // 0x140f50013: mov r14, r10
    r14 = v4792;

    // 0x140f50037: add rax, r11
    rax = v5017;

    // 0x140f5004e: add rcx, rax
    rcx = v5089;

    // 0x140f50051: add rdi, rdi
    rdi = v5082;

    // 0x140f50054: mov rsi, rcx
    rsi = v5091;

    // 0x140f50057: sub rcx, rdi
    rcx = v5091;

    // 0x140f5005a: mov rdi, rax
    rdi = v5064;

    // 0x140f50070: mov rdi, rax
    rdi = v5064;

    // 0x140f500b4: mov r11, rdx
    r11 = v5226;

    // 0x140f500d5: mov r9, qword ptr [rbp - 0x30]
    r9 = v3677;

    // 0x140f500d9: mov rsi, r9
    rsi = v5283;

    // 0x140f500dc: xor rsi, rdx
    rsi = v5281;

    // 0x140f500e3: mov rcx, rsi
    rcx = v5294;

    // 0x140f500ea: mov rax, rsi
    rax = v5294;

    // 0x140f500fe: mov r8, r9
    r8 = v5283;

    // 0x140f50101: mov rbx, r9
    rbx = v5283;

    // 0x140f50104: xor r8, rdi
    r8 = v5323;

    // 0x140f5010b: mov rcx, r8
    rcx = v5336;

    // 0x140f50112: mov r9, r8
    r9 = v5336;

    // 0x140f5013a: mov r9, rcx
    r9 = v5396;

    // 0x140f50147: mov rsi, rbx
    rsi = v5327;

    // 0x140f5014a: xor rsi, rdx
    rsi = v5406;

    // 0x140f50151: mov rcx, rsi
    rcx = v5417;

    // 0x140f50158: mov rdi, rsi
    rdi = v5417;

    // 0x140f5016d: add r10, r11
    r10 = v5258;

    // 0x140f5018c: mov r8, rdx
    r8 = v5504;

    // 0x140f5019d: mov r10, rbx
    r10 = v5327;

    // 0x140f501a0: mov rsi, rbx
    rsi = v5327;

    // 0x140f501a3: xor rsi, rdx
    rsi = v5519;

    // 0x140f501aa: mov rcx, rsi
    rcx = v5532;

    // 0x140f501b1: mov rdi, rsi
    rdi = v5532;

    // 0x140f501e5: mov rsi, r10
    rsi = v5521;

    // 0x140f501e8: xor rsi, rdx
    rsi = v5595;

    // 0x140f501ef: mov rcx, rsi
    rcx = v5606;

    // 0x140f501f6: mov rdi, rsi
    rdi = v5606;

    // 0x140f5021c: pshufd xmm1, xmm0, 0xee
    zmm1 = 0x0;

    // 0x140f50248: mov r15, r12
    r15 = v5720;

    // 0x140f50254: mov rdx, rdi
    rdx = v5731;

    // 0x140f5025b: mov r14, qword ptr [rbp - 0xc0]
    r14 = v4097;

    // 0x140f50262: mov rax, r14
    rax = v5742;

    // 0x140f50270: mov rsi, qword ptr [rbp - 0x90]
    rsi = v4074;

    // 0x140f50277: mov r9, rsi
    r9 = v5764;

    // 0x140f50288: mov rcx, r12
    rcx = v5720;

    // 0x140f50293: mov r8, rdi
    r8 = v5731;

    // 0x140f5029a: mov rcx, r14
    rcx = v5742;

    // 0x140f502a1: mov r11, rsi
    r11 = v5764;

    // 0x140f502c4: mov rdx, r14
    rdx = v5742;

    // 0x140f502d2: mov rdx, rsi
    rdx = v5764;

    // 0x140f502d9: mov rax, r12
    rax = v5720;

    // 0x140f502e7: mov r9, rdi
    r9 = v5731;

    // 0x140f5030d: mov rax, r14
    rax = v5742;

    // 0x140f5031b: mov r8, rsi
    r8 = v5764;

    // 0x140f50322: mov rax, r12
    rax = v5720;

    // 0x140f50330: mov r11, rdi
    r11 = v5731;

    // 0x140f503bc: mov r11, r10
    r11 = v5521;

    // 0x140f503c6: mov r13, qword ptr [rbp - 0x88]
    r13 = v3662;

    // 0x140f50436: mov r13, rsi
    r13 = v5764;

    // 0x140f50440: mov r10, rdi
    r10 = v5731;

    // 0x140f50450: mov r8, rax
    r8 = v6535;

    // 0x140f50457: or rdx, r8
    rdx = v6539;

    // 0x140f50477: mov rdi, r14
    rdi = v5742;

    // 0x140f50482: mov r8, rsi
    r8 = v5764;

    // 0x140f50489: mov rsi, r12
    rsi = v5720;

    // 0x140f50497: mov r9, r10
    r9 = v6516;

    // 0x140f5049a: mov rsi, r10
    rsi = v6516;

    // 0x140f504d6: or rdx, r8
    rdx = v6731;

    // 0x140f504f1: mov r8, rax
    r8 = v6782;

    // 0x140f50505: or rdx, r8
    rdx = v6786;

    // 0x140f50556: or rdx, r8
    rdx = v6920;

    // 0x140f50559: mov rax, qword ptr [rbp - 0xf0]
    rax = v5746;

    // 0x140f50567: mov rdi, r9
    rdi = v6953;

    // 0x140f5057b: or rdx, rdi
    rdx = v6957;

    // 0x140f505bb: or rdx, rax
    rdx = v7066;

    // 0x140f505be: mov rax, r13
    rax = v6505;

    // 0x140f505c5: mov r15, rsi
    r15 = v6651;

    // 0x140f505c8: mov r9, rsi
    r9 = v6651;

    // 0x140f505d8: mov rax, r10
    rax = v7119;

    // 0x140f505ec: or rdx, rax
    rdx = v7123;

    // 0x140f505ef: mov rsi, r14
    rsi = v5742;

    // 0x140f505fd: mov rdi, r12
    rdi = v5720;

    // 0x140f5060b: mov rax, r14
    rax = v5742;

    // 0x140f50612: mov r11, r13
    r11 = v6505;

    // 0x140f50619: mov r8, r12
    r8 = v5720;

    // 0x140f50620: mov rbx, r15
    rbx = v7098;

    // 0x140f50623: mov r14, r15
    r14 = v7098;

    // 0x140f50663: or rdx, rcx
    rdx = v7306;

    // 0x140f50670: mov r11, rdx
    r11 = v7322;

    // 0x140f5067a: xor r11, r9
    r11 = v7329;

    // 0x140f50681: mov rcx, r11
    rcx = v7351;

    // 0x140f50688: mov r10, r11
    r10 = v7351;

    // 0x140f506a7: mov r11, rdx
    r11 = v7322;

    // 0x140f506aa: xor r11, r9
    r11 = v7402;

    // 0x140f506b1: mov rcx, r11
    rcx = v7413;

    // 0x140f506b8: mov rbx, r11
    rbx = v7413;

    // 0x140f506d3: mov r9, qword ptr [rbp - 0x30]
    r9 = v3677;

    // 0x140f506da: mov r12, qword ptr [rbp - 0x88]
    r12 = v3662;

    // 0x140f506f5: mov rbx, r9
    rbx = v7471;

    // 0x140f507e6: mov rdi, r13
    rdi = v6505;

    // 0x140f507ee: mov rcx, r14
    rcx = v7226;

    // 0x140f50817: mov r14, qword ptr [rbp - 0xc0]
    r14 = v4097;

    // 0x140f50827: mov rbx, qword ptr [rbp - 0x20]
    rbx = v5720;

    // 0x140f5083c: mov r13, r14
    r13 = v7997;

    // 0x140f50852: mov r15, rcx
    r15 = v7938;

    // 0x140f50895: mov r14, r10
    r14 = v8157;

    // 0x140f50898: xor r14, r11
    r14 = v8164;

    // 0x140f5089f: mov rcx, r14
    rcx = v8175;

    // 0x140f508a6: mov rbx, r14
    rbx = v8175;

    // 0x140f508c1: mov rsi, r10
    rsi = v8157;

    // 0x140f508c4: xor rsi, r14
    rsi = v8215;

    // 0x140f508cb: mov rcx, rsi
    rcx = v8226;

    // 0x140f508d2: mov rdx, rsi
    rdx = v8226;

    // 0x140f508d9: shr rdx, cl
    rdx = v8241;

    // 0x140f50919: mov r9, r13
    r9 = v8043;

    // 0x140f50920: mov rdx, qword ptr [rbp - 0x90]
    rdx = v4074;

    // 0x140f50927: mov rax, rdx
    rax = v8390;

    // 0x140f50934: mov r8, qword ptr [rbp - 0x20]
    r8 = v5720;

    // 0x140f50938: mov r11, r8
    r11 = v8410;

    // 0x140f5093f: mov rcx, r15
    rcx = v8072;

    // 0x140f50949: mov r14, r15
    r14 = v8072;

    // 0x140f50971: mov rsi, rdx
    rsi = v8390;

    // 0x140f50978: mov r12, r13
    r12 = v8043;

    // 0x140f5097b: mov rdx, r13
    rdx = v8043;

    // 0x140f50989: mov r13, rcx
    r13 = v8421;

    // 0x140f50999: mov rcx, r8
    rcx = v8539;

    // 0x140f50a08: mov rsi, qword ptr [rbp - 0x68]
    rsi = v6602;

    // 0x140f50a28: mov rdi, rsi
    rdi = v8742;

    // 0x140f50a41: mov r14, qword ptr [rbp - 0x88]
    r14 = v3662;

    // 0x140f50a4e: mov rdx, qword ptr [rbp - 0x30]
    rdx = v3677;

    // 0x140f50ab2: mov r14, qword ptr [rbp - 0xa8]
    r14 = v5937;

    // 0x140f50ab9: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v5908;

    // 0x140f50ac7: mov rsi, rdi
    rsi = v8970;

    // 0x140f50ace: or rax, rsi
    rax = v8974;

    // 0x140f50ad1: mov rsi, r14
    rsi = v8958;

    // 0x140f50adf: mov r14, qword ptr [rbp - 0xb0]
    r14 = v6020;

    // 0x140f50b1f: or rax, rsi
    rax = v9087;

    // 0x140f50b22: mov r13, qword ptr [rbp - 0x110]
    r13 = v8072;

    // 0x140f50b2f: mov r12, qword ptr [rbp - 0x90]
    r12 = v4074;

    // 0x140f50b43: mov rsi, r14
    rsi = v9131;

    // 0x140f50b46: mov r15, r14
    r15 = v9131;

    // 0x140f50b61: or rax, rsi
    rax = v9148;

    // 0x140f50b6e: mov rdx, r13
    rdx = v9101;

    // 0x140f50b77: mov r13, r12
    r13 = v9112;

    // 0x140f50bb7: or rax, rsi
    rax = v9283;

    // 0x140f50bc4: mov rdi, r14
    rdi = v9307;

    // 0x140f50bd8: or rax, rdi
    rax = v9311;

    // 0x140f50bf4: mov rsi, rcx
    rsi = v8546;

    // 0x140f50c26: or rax, rcx
    rax = v9438;

    // 0x140f50c39: mov r14, rdx
    r14 = v9188;

    // 0x140f50c43: mov rcx, r8
    rcx = v9473;

    // 0x140f50c4a: or rax, rcx
    rax = v9477;

    // 0x140f50ca0: or rax, rcx
    rax = v9613;

    // 0x140f50cad: mov rsi, rax
    rsi = v9620;

    // 0x140f50cb0: xor rsi, rdi
    rsi = v9627;

    // 0x140f50cb7: mov rcx, rsi
    rcx = v9638;

    // 0x140f50cbe: mov r15, rsi
    r15 = v9638;

    // 0x140f50cd5: mov r14, rax
    r14 = v9620;

    // 0x140f50cd8: xor r14, r8
    r14 = v9674;

    // 0x140f50cdf: mov rcx, r14
    rcx = v9685;

    // 0x140f50ce6: mov rsi, r14
    rsi = v9685;

    // 0x140f50cfb: mov rcx, r15
    rcx = v9714;

    // 0x140f50d15: sub rcx, qword ptr [rbp - 0x48]
    rcx = v9750;

    // 0x140f50d30: mov r9, r10
    r9 = v8157;

    // 0x140f50d33: xor r9, r8
    r9 = v9787;

    // 0x140f50d3a: mov rcx, r9
    rcx = v9798;

    // 0x140f50d41: mov rbx, r9
    rbx = v9798;

    // 0x140f50d52: mov rdx, qword ptr [rbp - 0x100]
    rdx = v8262;

    // 0x140f50d88: mov r9, r10
    r9 = v8157;

    // 0x140f50d8b: xor r9, r8
    r9 = v9883;

    // 0x140f50d92: mov rcx, r9
    rcx = v9894;

    // 0x140f50d99: mov rbx, r9
    rbx = v9894;

    // 0x140f50dd7: xor r10, r8
    r10 = v9977;

    // 0x140f50dde: mov rcx, r10
    rcx = v9986;

    // 0x140f50de5: mov r9, r10
    r9 = v9986;

    // 0x140f50e28: mov rdx, qword ptr [rbp - 0x138]
    rdx = v7322;

    // 0x140f50e2f: mov r8, rdx
    r8 = v10078;

    // 0x140f50e32: xor r8, r10
    r8 = v10076;

    // 0x140f50e39: mov rcx, r8
    rcx = v10089;

    // 0x140f50e40: mov r9, r8
    r9 = v10089;

    // 0x140f50e54: mov r11, qword ptr [rbp - 0x70]
    r11 = v7387;

    // 0x140f50e8a: mov r9, rdx
    r9 = v10078;

    // 0x140f50e8d: xor r9, r8
    r9 = v10195;

    // 0x140f50e94: mov rcx, r9
    rcx = v10206;

    // 0x140f50e9b: mov r10, r9
    r10 = v10206;

    // 0x140f50ee4: mov r9, rax
    r9 = v9620;

    // 0x140f50ee7: xor r9, r8
    r9 = v10301;

    // 0x140f50eee: mov rcx, r9
    rcx = v10312;

    // 0x140f50ef5: mov r10, r9
    r10 = v10312;

    // 0x140f50f3e: mov r9, rax
    r9 = v9620;

    // 0x140f50f41: xor r9, r8
    r9 = v10407;

    // 0x140f50f48: mov rcx, r9
    rcx = v10418;

    // 0x140f50f4f: mov r10, r9
    r10 = v10418;

    // 0x140f50f98: xor rdx, r8
    rdx = v10513;

    // 0x140f50f9f: mov rcx, rdx
    rcx = v10522;

    // 0x140f50fa6: mov r9, rdx
    r9 = v10522;

    // 0x140f50fee: xor rax, rdx
    rax = v10617;

    // 0x140f50ff5: mov rcx, rax
    rcx = v10626;

    // 0x140f50ffc: mov r8, rax
    r8 = v10626;

    // 0x140f5104c: mov r8, rax
    r8 = v10753;

    // 0x140f5105d: mov rdi, qword ptr [rbp - 0x40]
    rdi = v3254;

    // 0x140f51061: mov rsi, rdi
    rsi = v10775;

    // 0x140f51064: xor rsi, rax
    rsi = t124;

    // 0x140f51067: imul rsi, rax
    rsi = t125;

    // 0x140f5106b: mov rcx, rsi
    rcx = v10786;

    // 0x140f5106e: shr rcx, 0x3c
    rcx = t126;

    // 0x140f51072: mov rdx, rsi
    rdx = v10786;

    // 0x140f51075: shr rdx, 0x20
    rdx = t127;

    // 0x140f51079: shr rdx, cl
    rdx = t128;

    // 0x140f5107c: imul r14, r8
    r14 = v9779;

    // 0x140f51080: add r14, qword ptr [rbp - 0x48]
    r14 = v10815;

    // 0x140f51084: xor rdx, rsi
    rdx = t129;

    // 0x140f51087: imul rdx, rax
    rdx = t130;

    // 0x140f51095: mov rsi, rdi
    rsi = v10775;

    // 0x140f51098: xor rsi, rax
    rsi = t131;

    // 0x140f5109b: imul rsi, rax
    rsi = t132;

    // 0x140f5109f: mov rcx, rsi
    rcx = v10849;

    // 0x140f510a2: shr rcx, 0x3c
    rcx = t133;

    // 0x140f510a6: mov r8, rsi
    r8 = v10849;

    // 0x140f510a9: shr r8, 0x20
    r8 = t134;

    // 0x140f510ad: shr r8, cl
    r8 = t135;

    // 0x140f510b0: xor r8, rsi
    r8 = t136;

    // 0x140f510b3: imul r8, rax
    r8 = t137;

    // 0x140f510b7: mov rax, qword ptr [rbp - 0x10]
    rax = v2998;

    // 0x140f510bd: mov r10, qword ptr [rbp - 0x38]
    r10 = v2824;

    // 0x140f510dc: mov r15, rsi
    r15 = v10923;

    // 0x140f510df: xor r8, rdx
    r8 = t138;

    // 0x140f510f1: sete sil
    rsi = t139;

    // 0x140f510f5: mov r11, rsi
    r11 = v10953;

    // 0x140f51106: mov r8, rdi
    r8 = v10775;

    // 0x140f51109: xor r8, rsi
    r8 = t140;

    // 0x140f5110c: imul r8, rsi
    r8 = t141;

    // 0x140f51110: mov rcx, r8
    rcx = v10979;

    // 0x140f51113: shr rcx, 0x3c
    rcx = t142;

    // 0x140f51117: mov r9, r8
    r9 = v10979;

    // 0x140f5111a: shr r9, 0x20
    r9 = t143;

    // 0x140f5111e: shr r9, cl
    r9 = t144;

    // 0x140f51121: xor r9, r8
    r9 = t145;

    // 0x140f51124: imul r9, rsi
    r9 = t146;

    // 0x140f51128: xor r9, rdx
    r9 = t147;

    // 0x140f5113a: sete sil
    rsi = t148;

    // 0x140f5113e: mov ebx, esi
    rbx = t149;

    // 0x140f51150: mov r8, rdi
    r8 = v10775;

    // 0x140f51153: xor r8, rsi
    r8 = t150;

    // 0x140f51156: imul r8, rsi
    r8 = t151;

    // 0x140f5115a: mov rcx, r8
    rcx = v11066;

    // 0x140f5115d: shr rcx, 0x3c
    rcx = t152;

    // 0x140f51161: mov r9, r8
    r9 = v11066;

    // 0x140f51164: shr r9, 0x20
    r9 = t153;

    // 0x140f51168: shr r9, cl
    r9 = t154;

    // 0x140f5116b: xor r9, r8
    r9 = t155;

    // 0x140f5116e: imul r9, rsi
    r9 = t156;

    // 0x140f51172: mov ecx, r11d
    rcx = t157;

    // 0x140f51175: and cl, bl
    rcx = t158;

    // 0x140f5117c: xor r9, rdx
    r9 = t159;

    // 0x140f5118e: sete sil
    rsi = t160;

    // 0x140f51192: mov r10d, esi
    r10 = t161;

    // 0x140f511a5: xor rdi, rsi
    rdi = t162;

    // 0x140f511a8: imul rdi, rsi
    rdi = t163;

    // 0x140f511ac: mov rcx, rdi
    rcx = v11170;

    // 0x140f511af: shr rcx, 0x3c
    rcx = t164;

    // 0x140f511b3: mov r8, rdi
    r8 = v11170;

    // 0x140f511b6: shr r8, 0x20
    r8 = t165;

    // 0x140f511ba: shr r8, cl
    r8 = t166;

    // 0x140f511bd: xor r8, rdi
    r8 = t167;

    // 0x140f511c0: imul r8, rsi
    r8 = t168;

    // 0x140f511c4: xor r8, rdx
    r8 = t169;

    // 0x140f511c7: sub r8, r14
    r8 = t170;

    // 0x140f511ca: mov rdx, r15
    rdx = v10927;

    // 0x140f511d1: sub r8, r15
    r8 = v11217;

    // 0x140f511de: add rdi, r8
    rdi = t171;

    // 0x140f511eb: mov r13, qword ptr [rbp - 0x18]
    r13 = v3202;

    // 0x140f511ef: mov rsi, r13
    rsi = v11258;

    // 0x140f511f2: xor rsi, r9
    rsi = v11256;

    // 0x140f511f9: mov rcx, rsi
    rcx = v11269;

    // 0x140f51200: mov r8, rsi
    r8 = v11269;

    // 0x140f51217: mov r15, r13
    r15 = v11258;

    // 0x140f5121a: xor r15, r11
    r15 = v11305;

    // 0x140f51221: mov rcx, r15
    rcx = v11316;

    // 0x140f51228: mov rsi, r15
    rsi = v11316;

    // 0x140f5124a: mov r11, r13
    r11 = v11258;

    // 0x140f5124d: xor r11, r9
    r11 = v11367;

    // 0x140f51254: mov rcx, r11
    rcx = v11378;

    // 0x140f5125b: mov r15, r11
    r15 = v11378;

    // 0x140f5129d: mov r8, qword ptr [rbp - 0x78]
    r8 = v3072;

    // 0x140f512a8: lea r11, [r10 + r14]
    r11 = v10819;

    // 0x140f512d4: mov rdx, r13
    rdx = v11258;

    // 0x140f512d7: mov r12, r13
    r12 = v11258;

    // 0x140f512da: xor r12, r15
    r12 = v11518;

    // 0x140f512e1: mov rcx, r12
    rcx = v11531;

    // 0x140f512e8: mov r13, r12
    r13 = v11531;

    // 0x140f51326: xor rdx, rbx
    rdx = v11608;

    // 0x140f5132d: mov rcx, rdx
    rcx = v11617;

    // 0x140f51334: mov r13, rdx
    r13 = v11617;

    // 0x140f5134f: mov rcx, r13
    rcx = v11657;

    // 0x140f51355: sub rcx, qword ptr [rbp - 0x68]
    rcx = v11677;

    // 0x140f51359: sub rcx, rdi
    rcx = v11685;

    // 0x140f5135c: sub rcx, r9
    rcx = v11693;

    // 0x140f51377: add r11, r9
    r11 = v11480;

    // 0x140f5137a: add r11, rax
    r11 = v11734;

    // 0x140f51391: add r14, r10
    r14 = v11760;

    // 0x140f51394: add r14, r9
    r14 = v11768;

    // 0x140f51397: add r14, rax
    r14 = v11776;

    // 0x140f513a7: mov rax, qword ptr [rbp - 0x80]
    rax = v3874;

    // 0x140f513ab: and al, r8b
    rax = t172;

    // 0x140f513b5: mov rdi, rax
    rdi = v11811;

    // 0x140f513bc: add rsi, rcx
    rsi = v11794;

    // 0x140f513c3: mov rcx, qword ptr [rbp - 0x60]
    rcx = v3085;

    // 0x140f513c7: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v3163;

    // 0x140f513ce: sub rsi, rcx
    rsi = t173;

    // 0x140f513d1: mov rax, qword ptr [rbp - 0xb8]
    rax = v11445;

    // 0x140f513d8: mov r14, qword ptr [rbp - 0xb0]
    r14 = v10895;

    // 0x140f513df: or rax, r14
    rax = v11863;

    // 0x140f513ed: mov rax, r15
    rax = v11601;

    // 0x140f513f0: or rax, qword ptr [rbp - 0x30]
    rax = v11492;

    // 0x140f513fe: imul rdx, rcx
    rdx = t174;

    // 0x140f51402: sub rdx, rsi
    rdx = v11898;

    // 0x140f51409: mov r8, rdx
    r8 = v11910;

    // 0x140f51416: mov r10, qword ptr [rbp - 0x10]
    r10 = v2998;

    // 0x140f5141d: sub rax, rcx
    rax = t175;

    // 0x140f51420: lea rdx, [rsi + rcx]
    rdx = v11849;

    // 0x140f51424: sub rax, rsi
    rax = v11927;

    // 0x140f51427: add rdx, r8
    rdx = v11935;

    // 0x140f5142a: sub rax, r8
    rax = v11937;

    // 0x140f51437: add rcx, rax
    rcx = t176;

    // 0x140f5143e: mov r8, rcx
    r8 = v11971;

    // 0x140f5144b: mov r9, qword ptr [rbp - 0xf8]
    r9 = v7641;

    // 0x140f51452: mov rdi, r9
    rdi = v11979;

    // 0x140f51455: xor rdi, rax
    rdi = v11977;

    // 0x140f5145c: mov rcx, rdi
    rcx = v11990;

    // 0x140f51463: mov rsi, rdi
    rsi = v11990;

    // 0x140f5146d: add r8, rdx
    r8 = v11945;

    // 0x140f51488: mov rdi, r9
    rdi = v11979;

    // 0x140f5148b: xor rdi, rdx
    rdi = v12049;

    // 0x140f51492: mov rcx, rdi
    rcx = v12060;

    // 0x140f51499: mov rax, rdi
    rax = v12060;

    // 0x140f514c4: mov rdi, r9
    rdi = v11979;

    // 0x140f514c7: xor rdi, rsi
    rdi = v12116;

    // 0x140f514ce: mov rcx, rdi
    rcx = v12127;

    // 0x140f514d5: mov r8, rdi
    r8 = v12127;

    // 0x140f51500: mov r8, r9
    r8 = v11979;

    // 0x140f51503: xor r8, rdi
    r8 = v12183;

    // 0x140f5150a: mov rcx, r8
    rcx = v12194;

    // 0x140f5150d: mov r9, r8
    r9 = v12194;

    // 0x140f5151b: or rsi, rdx
    rsi = v12109;

    // 0x140f51535: or rax, rsi
    rax = v12223;

    // 0x140f51557: mov rdi, rcx
    rdi = v12283;

    // 0x140f5155a: mov r11, rcx
    r11 = v12283;

    // 0x140f5155d: xor rdi, rsi
    rdi = v12285;

    // 0x140f51564: mov rcx, rdi
    rcx = v12298;

    // 0x140f5156b: mov rdx, rdi
    rdx = v12298;

    // 0x140f51582: mov r9, r11
    r9 = v12289;

    // 0x140f51585: xor r9, r8
    r9 = v12334;

    // 0x140f5158c: mov rcx, r9
    rcx = v12345;

    // 0x140f51593: mov rdi, r9
    rdi = v12345;

    // 0x140f515b5: mov r8, r11
    r8 = v12289;

    // 0x140f515bf: xor r8, rsi
    r8 = v12396;

    // 0x140f515c6: mov rcx, r8
    rcx = v12418;

    // 0x140f515cd: mov r9, r8
    r9 = v12418;

    // 0x140f515fb: or rsi, rcx
    rsi = v12449;

    // 0x140f51608: mov r8, r11
    r8 = v12289;

    // 0x140f5160b: xor r8, rdi
    r8 = v12490;

    // 0x140f51612: mov rcx, r8
    rcx = v12501;

    // 0x140f51619: mov r9, r8
    r9 = v12501;

    // 0x140f5163e: or rcx, rsi
    rcx = v12483;

    // 0x140f5166a: mov rax, rcx
    rax = v12615;

    // 0x140f5166d: mov r9, rcx
    r9 = v12615;

    // 0x140f51670: xor rax, rsi
    rax = v12617;

    // 0x140f51677: mov rcx, rax
    rcx = v12630;

    // 0x140f5167e: mov rdx, rax
    rdx = v12630;

    // 0x140f51695: mov r8, r9
    r8 = v12621;

    // 0x140f51698: xor r8, rdi
    r8 = v12666;

    // 0x140f5169f: mov rcx, r8
    rcx = v12677;

    // 0x140f516a6: mov rax, r8
    rax = v12677;

    // 0x140f516c8: mov rdi, r9
    rdi = v12621;

    // 0x140f516d2: xor rdi, rsi
    rdi = v12728;

    // 0x140f516d9: mov rcx, rdi
    rcx = v12750;

    // 0x140f516e0: mov r8, rdi
    r8 = v12750;

    // 0x140f5170e: or rdx, rcx
    rdx = v12781;

    // 0x140f5171b: mov rdi, r9
    rdi = v12621;

    // 0x140f5171e: xor rdi, rsi
    rdi = v12822;

    // 0x140f51725: mov rcx, rdi
    rcx = v12833;

    // 0x140f5172c: mov r8, rdi
    r8 = v12833;

    // 0x140f5174f: or rax, rdx
    rax = v12815;

    // 0x140f5177f: mov rdi, rax
    rdi = v12946;

    // 0x140f51782: xor rdi, rsi
    rdi = v12948;

    // 0x140f51789: mov rcx, rdi
    rcx = v12959;

    // 0x140f51790: mov rdx, rdi
    rdx = v12959;

    // 0x140f517a7: mov r9, rax
    r9 = v12946;

    // 0x140f517aa: xor r9, r8
    r9 = v12995;

    // 0x140f517b1: mov rcx, r9
    rcx = v13006;

    // 0x140f517b8: mov rdi, r9
    rdi = v13006;

    // 0x140f517da: mov r8, rax
    r8 = v12946;

    // 0x140f517dd: xor r8, rsi
    r8 = v13057;

    // 0x140f517e4: mov rcx, r8
    rcx = v13068;

    // 0x140f517eb: mov r9, r8
    r9 = v13068;

    // 0x140f51819: or rsi, rcx
    rsi = v13099;

    // 0x140f51826: xor rax, rdi
    rax = v13140;

    // 0x140f5182d: mov rcx, rax
    rcx = v13149;

    // 0x140f51834: mov r8, rax
    r8 = v13149;

    // 0x140f51857: or rax, rsi
    rax = v13133;

    // 0x140f518ac: mov rax, rbx
    rax = v13299;

    // 0x140f518b2: mov r8, rax
    r8 = v13310;

    // 0x140f518cd: mov r15, rcx
    r15 = v13335;

    // 0x140f518df: mov rdi, qword ptr [rbp - 0x28]
    rdi = v5504;

    // 0x140f518ef: mov rax, rbx
    rax = v13299;

    // 0x140f518f5: mov r11, rax
    r11 = v13369;

    // 0x140f51914: mov r10, qword ptr [rbp - 0x298]
    r10 = v3111;

    // 0x140f5191b: add r11, r10
    r11 = v13374;

    // 0x140f5191e: mov r12, r13
    r12 = v13405;

    // 0x140f51921: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v3098;

    // 0x140f51928: adc r12, rsi
    r12 = v13423;

    // 0x140f5192b: mov rcx, r12
    rcx = v13427;

    // 0x140f5192e: mov rax, rdi
    rax = v13358;

    // 0x140f51939: mov rdi, r11
    rdi = v13415;

    // 0x140f51940: add r8, rdi
    r8 = v13315;

    // 0x140f5194a: adc r15, rcx
    r15 = v13343;

    // 0x140f51970: mov rax, rbx
    rax = v13299;

    // 0x140f51976: mov r15, rax
    r15 = v13512;

    // 0x140f5197f: mov r8, rdi
    r8 = v13456;

    // 0x140f5198a: sbb rbx, rcx
    rbx = v13545;

    // 0x140f5198d: sub r15, rdi
    r15 = v13517;

    // 0x140f51990: sbb r9, rcx
    r9 = v13527;

    // 0x140f519bd: mov rax, qword ptr [rbp - 0x20]
    rax = v10182;

    // 0x140f519c9: mov rcx, rax
    rcx = v13632;

    // 0x140f519d0: mov edx, dword ptr [rbp - 0x1b8]
    rdx = t177;

    // 0x140f519d9: mov rax, qword ptr [rbp - 0x48]
    rax = v10953;

    // 0x140f519dd: and eax, dword ptr [rbp - 0x1b4]
    rax = t178;

    // 0x140f519e5: imul r9, rcx
    r9 = v13563;

    // 0x140f519e9: imul r15, rcx
    r15 = v13555;

    // 0x140f519f7: mov rdi, rax
    rdi = v13698;

    // 0x140f51a10: mov r15, r10
    r15 = v13413;

    // 0x140f51a21: mov rax, r15
    rax = v13741;

    // 0x140f51a27: mov r14, rax
    r14 = v13751;

    // 0x140f51a2a: add rdx, rcx
    rdx = v13743;

    // 0x140f51a31: add r10, rdx
    r10 = v13758;

    // 0x140f51a44: mov rdi, qword ptr [rbp - 0x10]
    rdi = v2998;

    // 0x140f51a48: mov rax, qword ptr [rbp - 0x78]
    rax = v3072;

    // 0x140f51a4e: add r14, r8
    r14 = v13707;

    // 0x140f51a51: adc r10, rbx
    r10 = v13715;

    // 0x140f51a5b: sub r14, r11
    r14 = v13835;

    // 0x140f51a5e: sbb r10, r12
    r10 = v13843;

    // 0x140f51a61: mov rsi, qword ptr [rbp - 0x80]
    rsi = v3874;

    // 0x140f51a83: mov rax, r15
    rax = v13741;

    // 0x140f51a89: add rdx, rcx
    rdx = v13889;

    // 0x140f51a8c: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v3098;

    // 0x140f51a97: add rcx, rdx
    rcx = v13902;

    // 0x140f51a9a: mov rdx, rcx
    rdx = v13916;

    // 0x140f51aae: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v11601;

    // 0x140f51abb: add rax, r8
    rax = v13707;

    // 0x140f51abe: adc rdx, rbx
    rdx = v13715;

    // 0x140f51ac8: sub rax, r11
    rax = v13983;

    // 0x140f51acb: mov rsi, qword ptr [rbp - 0x38]
    rsi = v13789;

    // 0x140f51acf: sbb rdx, rsi
    rdx = v13991;

    // 0x140f51ad2: sub rax, r14
    rax = v13999;

    // 0x140f51ad5: sbb rdx, r10
    rdx = v14009;

    // 0x140f51ae0: add r11, qword ptr [rbp - 0x128]
    r11 = v13460;

    // 0x140f51ae7: adc rsi, qword ptr [rbp - 0x120]
    rsi = v13479;

    // 0x140f51af8: add r11, r14
    r11 = v14057;

    // 0x140f51afb: adc rsi, r10
    rsi = v14065;

    // 0x140f51afe: add r11, rax
    r11 = v14073;

    // 0x140f51b08: adc rsi, rdx
    rsi = v14081;

    // 0x140f51b0f: mov rax, qword ptr [rbp - 0x30]
    rax = v11492;

    // 0x140f51b13: or rax, qword ptr [rbp - 0xb0]
    rax = v10895;

    // 0x140f51b1a: or rax, rcx
    rax = v13947;

    // 0x140f51b1d: or rax, qword ptr [rbp - 0xb8]
    rax = v11445;

    // 0x140f51b24: mov rcx, qword ptr [rbp - 0x248]
    rcx = v9864;

    // 0x140f51b2b: or rcx, rax
    rcx = v14143;

    // 0x140f51b2e: mov rax, qword ptr [rbp - 0x100]
    rax = v10057;

    // 0x140f51b35: or rax, qword ptr [rbp - 0x240]
    rax = v9958;

    // 0x140f51b3c: or rax, rcx
    rax = v14152;

    // 0x140f51b3f: mov rcx, qword ptr [rbp - 0x218]
    rcx = v10690;

    // 0x140f51b46: or rcx, rax
    rcx = v14168;

    // 0x140f51b49: mov rax, qword ptr [rbp - 0x238]
    rax = v10169;

    // 0x140f51b50: or rax, qword ptr [rbp - 0x230]
    rax = v10277;

    // 0x140f51b57: mov rsi, qword ptr [rbp - 0x98]
    rsi = v10383;

    // 0x140f51b5e: or rsi, qword ptr [rbp - 0x228]
    rsi = v10489;

    // 0x140f51b65: or rsi, rcx
    rsi = v14177;

    // 0x140f51b68: or rsi, qword ptr [rbp - 0x220]
    rsi = v10593;

    // 0x140f51b6f: or rsi, rax
    rsi = v14186;

    // 0x140f51b80: mov r8, qword ptr [rbp - 0x190]
    r8 = v3124;

    // 0x140f51b87: imul rcx, r8
    rcx = t179;

    // 0x140f51b8b: mov rdx, rsi
    rdx = v14216;

    // 0x140f51b8e: mov r10, rsi
    r10 = v14216;

    // 0x140f51bae: add rdi, rcx
    rdi = v14229;

    // 0x140f51bb1: imul r8, rsi
    r8 = t180;

    // 0x140f51bd5: add r8, rax
    r8 = t181;

    // 0x140f51bd8: add r8, rdx
    r8 = v14305;

    // 0x140f51bdb: mov r14, qword ptr [rbp - 0x40]
    r14 = v11811;

    // 0x140f51be3: add r8, rdi
    r8 = v14260;

    // 0x140f51bfb: mov r9, qword ptr [rbp - 0x150]
    r9 = v3189;

    // 0x140f51c02: imul rcx, r9
    rcx = t182;

    // 0x140f51c1c: add rdx, rcx
    rdx = v14352;

    // 0x140f51c1f: imul r9, rsi
    r9 = t183;

    // 0x140f51c2b: mov rdi, rcx
    rdi = v14380;

    // 0x140f51c2e: or rdi, rsi
    rdi = v14382;

    // 0x140f51c31: add rsi, rcx
    rsi = v14382;

    // 0x140f51c37: add rdi, rcx
    rdi = v14401;

    // 0x140f51c5f: add rdi, r9
    rdi = v14376;

    // 0x140f51c66: add rdi, r8
    rdi = v14467;

    // 0x140f51c6d: add r10, rdi
    r10 = v14482;

    // 0x140f51c70: mov rax, qword ptr [rbp - 0x250]
    rax = v9600;

    // 0x140f51c80: mov rsi, rax
    rsi = v14511;

    // 0x140f51cbd: mov r8, rax
    r8 = v14577;

    // 0x140f51cc0: xor r8, rdi
    r8 = v14584;

    // 0x140f51cc7: mov rcx, r8
    rcx = v14595;

    // 0x140f51cce: mov rsi, r8
    rsi = v14595;

    // 0x140f51cdc: add r10, rdx
    r10 = v14368;

    // 0x140f51cf7: mov r8, rax
    r8 = v14577;

    // 0x140f51cfa: xor r8, rdi
    r8 = v14658;

    // 0x140f51d01: mov rcx, r8
    rcx = v14669;

    // 0x140f51d08: mov rdx, r8
    rdx = v14669;

    // 0x140f51d26: mov r9, rax
    r9 = v14577;

    // 0x140f51d29: xor r9, r8
    r9 = v14716;

    // 0x140f51d30: mov rcx, r9
    rcx = v14727;

    // 0x140f51d37: mov rdi, r9
    rdi = v14727;

    // 0x140f51d62: xor rax, rsi
    rax = v14783;

    // 0x140f51d69: mov rcx, rax
    rcx = v14792;

    // 0x140f51d70: mov r8, rax
    r8 = v14792;

    // 0x140f51d87: or rcx, r10
    rcx = v14758;

    // 0x140f51da1: or rax, rcx
    rax = v14830;

    // 0x140f51da7: mov rcx, qword ptr [rbp - 0x260]
    rcx = v7959;

    // 0x140f51dd1: mov rdi, rcx
    rdi = v14913;

    // 0x140f51dd4: mov rbx, rcx
    rbx = v14913;

    // 0x140f51dd7: xor rdi, rax
    rdi = v14920;

    // 0x140f51dde: mov rcx, rdi
    rcx = v14933;

    // 0x140f51de5: mov rsi, rdi
    rsi = v14933;

    // 0x140f51e00: mov r8, rbx
    r8 = v14924;

    // 0x140f51e03: xor r8, rdi
    r8 = v14973;

    // 0x140f51e0a: mov rcx, r8
    rcx = v14984;

    // 0x140f51e11: mov rax, r8
    rax = v14984;

    // 0x140f51e2f: mov r9, rbx
    r9 = v14924;

    // 0x140f51e32: xor r9, r8
    r9 = v15031;

    // 0x140f51e39: mov rcx, r9
    rcx = v15042;

    // 0x140f51e40: mov rdi, r9
    rdi = v15042;

    // 0x140f51e6b: xor rbx, rsi
    rbx = v15098;

    // 0x140f51e72: mov rcx, rbx
    rcx = v15107;

    // 0x140f51e79: mov r8, rbx
    r8 = v15107;

    // 0x140f51e90: or rcx, r10
    rcx = v15073;

    // 0x140f51eaa: or rax, rcx
    rax = v15145;

    // 0x140f51eb0: mov r14, qword ptr [rbp - 0x258]
    r14 = v9131;

    // 0x140f51ec2: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v9270;

    // 0x140f51ee4: mov r8, r14
    r8 = v15230;

    // 0x140f51ee7: xor r8, rdi
    r8 = v15237;

    // 0x140f51eee: mov rcx, r8
    rcx = v15248;

    // 0x140f51ef5: mov rsi, r8
    rsi = v15248;

    // 0x140f51f10: mov r8, r14
    r8 = v15230;

    // 0x140f51f13: xor r8, rdi
    r8 = v15288;

    // 0x140f51f1a: mov rcx, r8
    rcx = v15299;

    // 0x140f51f21: mov r9, r8
    r9 = v15299;

    // 0x140f51f4c: mov r9, r14
    r9 = v15230;

    // 0x140f51f4f: xor r9, r8
    r9 = v15355;

    // 0x140f51f56: mov rcx, r9
    rcx = v15366;

    // 0x140f51f5d: mov r10, r9
    r10 = v15366;

    // 0x140f51f88: xor r14, r9
    r14 = v15422;

    // 0x140f51f8f: mov rcx, r14
    rcx = v15431;

    // 0x140f51f96: mov r10, r14
    r10 = v15431;

    // 0x140f51fa0: or r8, rdi
    r8 = v15348;

    // 0x140f51fbe: or rcx, r8
    rcx = v15460;

    // 0x140f51fc4: mov rcx, qword ptr [rbp - 0x280]
    rcx = v6718;

    // 0x140f51fd4: mov rdi, qword ptr [rbp - 0x268]
    rdi = v7773;

    // 0x140f52004: mov rsi, rdi
    rsi = v15587;

    // 0x140f52007: xor rsi, r9
    rsi = v15594;

    // 0x140f5200e: mov rcx, rsi
    rcx = v15605;

    // 0x140f52015: mov r8, rsi
    r8 = v15605;

    // 0x140f5202c: mov r11, rdi
    r11 = v15587;

    // 0x140f5202f: xor r11, r10
    r11 = v15641;

    // 0x140f52036: mov rcx, r11
    rcx = v15652;

    // 0x140f5203d: mov rsi, r11
    rsi = v15652;

    // 0x140f5205f: mov r10, rdi
    r10 = v15587;

    // 0x140f52062: xor r10, r9
    r10 = v15703;

    // 0x140f52069: mov rcx, r10
    rcx = v15714;

    // 0x140f52070: mov r11, r10
    r11 = v15714;

    // 0x140f5209e: or r8, rcx
    r8 = v15745;

    // 0x140f520ab: xor rdi, r9
    rdi = v15786;

    // 0x140f520b2: mov rcx, rdi
    rcx = v15795;

    // 0x140f520b9: mov r10, rdi
    r10 = v15795;

    // 0x140f520df: or rcx, r8
    rcx = v15779;

    // 0x140f520e5: mov rcx, qword ptr [rbp - 0x270]
    rcx = v7293;

    // 0x140f52102: mov r10, rsi
    r10 = v15891;

    // 0x140f52105: xor r10, r9
    r10 = v15893;

    // 0x140f5210c: mov rcx, r10
    rcx = v15904;

    // 0x140f52113: mov r8, r10
    r8 = v15904;

    // 0x140f5212a: mov r14, rsi
    r14 = v15891;

    // 0x140f5212d: xor r14, r11
    r14 = v15940;

    // 0x140f52134: mov rcx, r14
    rcx = v15951;

    // 0x140f5213b: mov r10, r14
    r10 = v15951;

    // 0x140f5215d: mov r11, rsi
    r11 = v15891;

    // 0x140f52160: xor r11, r9
    r11 = v16002;

    // 0x140f52167: mov rcx, r11
    rcx = v16013;

    // 0x140f5216e: mov r14, r11
    r14 = v16013;

    // 0x140f5219c: or r9, rcx
    r9 = v16044;

    // 0x140f521a9: xor rsi, r10
    rsi = v16085;

    // 0x140f521b0: mov rcx, rsi
    rcx = v16094;

    // 0x140f521b7: mov r11, rsi
    r11 = v16094;

    // 0x140f521df: or rcx, r9
    rcx = v16078;

    // 0x140f521e5: mov rdi, rdx
    rdi = v16178;

    // 0x140f52208: mov r9, rdx
    r9 = v16210;

    // 0x140f5220b: xor r9, r8
    r9 = v16212;

    // 0x140f52212: mov rcx, r9
    rcx = v16223;

    // 0x140f52219: mov rsi, r9
    rsi = v16223;

    // 0x140f52234: mov r9, rdx
    r9 = v16210;

    // 0x140f52237: xor r9, r8
    r9 = v16263;

    // 0x140f5223e: mov rcx, r9
    rcx = v16274;

    // 0x140f52245: mov r10, r9
    r10 = v16274;

    // 0x140f52270: mov r10, rdx
    r10 = v16210;

    // 0x140f52273: xor r10, r9
    r10 = v16330;

    // 0x140f5227a: mov rcx, r10
    rcx = v16341;

    // 0x140f52281: mov r11, r10
    r11 = v16341;

    // 0x140f522ac: xor rdx, r10
    rdx = v16397;

    // 0x140f522b3: mov rcx, rdx
    rcx = v16406;

    // 0x140f522ba: mov r11, rdx
    r11 = v16406;

    // 0x140f522c4: or r9, r8
    r9 = v16323;

    // 0x140f522e8: or rcx, r9
    rcx = v16435;

    // 0x140f522f9: mov rdi, qword ptr [rbp - 0x148]
    rdi = v5998;

    // 0x140f52300: mov rsi, rdi
    rsi = v16503;

    // 0x140f52303: xor rsi, rax
    rsi = v16501;

    // 0x140f5230a: mov rcx, rsi
    rcx = v16514;

    // 0x140f52311: mov r8, rsi
    r8 = v16514;

    // 0x140f5232c: mov r9, rdi
    r9 = v16503;

    // 0x140f5232f: xor r9, rsi
    r9 = v16554;

    // 0x140f52336: mov rcx, r9
    rcx = v16565;

    // 0x140f5233d: mov rax, r9
    rax = v16565;

    // 0x140f52368: mov r9, rdi
    r9 = v16503;

    // 0x140f5236b: xor r9, r8
    r9 = v16621;

    // 0x140f52372: mov rcx, r9
    rcx = v16632;

    // 0x140f52379: mov r11, r9
    r11 = v16632;

    // 0x140f523a4: xor rdi, r9
    rdi = v16688;

    // 0x140f523ab: mov rcx, rdi
    rcx = v16697;

    // 0x140f523b2: mov r11, rdi
    r11 = v16697;

    // 0x140f523bc: or r8, rsi
    r8 = v16614;

    // 0x140f523e0: or rcx, r8
    rcx = v16726;

    // 0x140f5240a: mov rsi, rdx
    rsi = v16818;

    // 0x140f5240d: xor rsi, r9
    rsi = v16820;

    // 0x140f52414: mov rcx, rsi
    rcx = v16831;

    // 0x140f5241b: mov r8, rsi
    r8 = v16831;

    // 0x140f52432: mov r14, rdx
    r14 = v16818;

    // 0x140f52435: xor r14, r11
    r14 = v16867;

    // 0x140f5243c: mov rcx, r14
    rcx = v16878;

    // 0x140f52443: mov rsi, r14
    rsi = v16878;

    // 0x140f52465: mov r11, rdx
    r11 = v16818;

    // 0x140f52468: xor r11, r9
    r11 = v16929;

    // 0x140f5246f: mov rcx, r11
    rcx = v16940;

    // 0x140f52476: mov r14, r11
    r14 = v16940;

    // 0x140f524a4: or r8, rcx
    r8 = v16971;

    // 0x140f524b1: xor rdx, r9
    rdx = v17012;

    // 0x140f524b8: mov rcx, rdx
    rcx = v17021;

    // 0x140f524bf: mov r11, rdx
    r11 = v17021;

    // 0x140f524e7: or rcx, r8
    rcx = v17005;

    // 0x140f52509: mov r14, rsi
    r14 = v17128;

    // 0x140f5250c: xor r14, r11
    r14 = v17130;

    // 0x140f52513: mov rcx, r14
    rcx = v17141;

    // 0x140f5251a: mov r9, r14
    r9 = v17141;

    // 0x140f5252e: mov r12, rsi
    r12 = v17128;

    // 0x140f52531: xor r12, r15
    r12 = v17170;

    // 0x140f52538: mov rcx, r12
    rcx = v17181;

    // 0x140f5253f: mov r8, r12
    r8 = v17181;

    // 0x140f52571: mov r14, rsi
    r14 = v17128;

    // 0x140f52574: xor r14, r9
    r14 = v17248;

    // 0x140f5257b: mov rcx, r14
    rcx = v17259;

    // 0x140f52582: mov r15, r14
    r15 = v17259;

    // 0x140f52589: shr r15, cl
    r15 = v17274;

    // 0x140f525a3: or r9, r11
    r9 = v17241;

    // 0x140f525b0: xor rsi, r11
    rsi = v17322;

    // 0x140f525b7: mov rcx, rsi
    rcx = v17331;

    // 0x140f525be: mov r14, rsi
    r14 = v17331;

    // 0x140f525eb: or rcx, r9
    rcx = v17315;

    // 0x140f5260d: mov rdi, qword ptr [rbp - 0x290]
    rdi = v8477;

    // 0x140f52614: mov rsi, rdi
    rsi = v17446;

    // 0x140f52617: xor rsi, rdx
    rsi = v17444;

    // 0x140f5261e: mov rcx, rsi
    rcx = v17457;

    // 0x140f52625: mov rax, rsi
    rax = v17457;

    // 0x140f52639: mov r9, rdi
    r9 = v17446;

    // 0x140f5263c: xor r9, r8
    r9 = v17486;

    // 0x140f52643: mov rcx, r9
    rcx = v17497;

    // 0x140f5264a: mov r11, r9
    r11 = v17497;

    // 0x140f5267c: mov r8, rdi
    r8 = v17446;

    // 0x140f5267f: xor r8, rdx
    r8 = v17564;

    // 0x140f52686: mov rcx, r8
    rcx = v17575;

    // 0x140f5268d: mov r9, r8
    r9 = v17575;

    // 0x140f526ae: or rdx, rsi
    rdx = v17557;

    // 0x140f526bb: xor rdi, rsi
    rdi = v17638;

    // 0x140f526c2: mov rcx, rdi
    rcx = v17647;

    // 0x140f526c9: mov r8, rdi
    r8 = v17647;

    // 0x140f526d0: shr r8, cl
    r8 = v17662;

    // 0x140f526ec: or rax, rdx
    rax = v17631;

    // 0x140f526f7: mov rax, qword ptr [rbp - 0x160]
    rax = v6907;

    // 0x140f52714: mov rdx, rax
    rdx = v17745;

    // 0x140f52717: xor rdx, r8
    rdx = v17747;

    // 0x140f5271e: mov rcx, rdx
    rcx = v17758;

    // 0x140f52725: mov rsi, rdx
    rsi = v17758;

    // 0x140f5273c: mov r11, rax
    r11 = v17745;

    // 0x140f5273f: xor r11, r9
    r11 = v17794;

    // 0x140f52746: mov rcx, r11
    rcx = v17805;

    // 0x140f5274d: mov rdx, r11
    rdx = v17805;

    // 0x140f5276f: mov r9, rax
    r9 = v17745;

    // 0x140f52772: xor r9, r8
    r9 = v17856;

    // 0x140f52779: mov rcx, r9
    rcx = v17867;

    // 0x140f52780: mov r11, r9
    r11 = v17867;

    // 0x140f527ae: or rsi, rcx
    rsi = v17898;

    // 0x140f527bb: xor rax, r8
    rax = v17939;

    // 0x140f527c2: mov rcx, rax
    rcx = v17948;

    // 0x140f527c9: mov r9, rax
    r9 = v17948;

    // 0x140f527ef: or rax, rsi
    rax = v17932;

    // 0x140f52822: mov rsi, rdx
    rsi = v18066;

    // 0x140f52825: xor rsi, r9
    rsi = v18068;

    // 0x140f5282c: mov rcx, rsi
    rcx = v18079;

    // 0x140f52833: mov r8, rsi
    r8 = v18079;

    // 0x140f5284a: mov r14, rdx
    r14 = v18066;

    // 0x140f5284d: xor r14, r11
    r14 = v18115;

    // 0x140f52854: mov rcx, r14
    rcx = v18126;

    // 0x140f5285b: mov rsi, r14
    rsi = v18126;

    // 0x140f5287d: mov r11, rdx
    r11 = v18066;

    // 0x140f52880: xor r11, r9
    r11 = v18177;

    // 0x140f52887: mov rcx, r11
    rcx = v18188;

    // 0x140f5288e: mov r14, r11
    r14 = v18188;

    // 0x140f528bc: or r8, rcx
    r8 = v18219;

    // 0x140f528c9: xor rdx, r9
    rdx = v18260;

    // 0x140f528d0: mov rcx, rdx
    rcx = v18269;

    // 0x140f528d7: mov r11, rdx
    r11 = v18269;

    // 0x140f528fa: or rcx, r8
    rcx = v18253;

    // 0x140f52928: mov r11, rdx
    r11 = v18378;

    // 0x140f5292b: xor r11, r9
    r11 = v18380;

    // 0x140f52932: mov rcx, r11
    rcx = v18391;

    // 0x140f52939: mov r8, r11
    r8 = v18391;

    // 0x140f52956: mov r9, rdx
    r9 = v18378;

    // 0x140f52959: xor r9, rax
    r9 = v18438;

    // 0x140f52960: mov rcx, r9
    rcx = v18449;

    // 0x140f52967: mov r11, r9
    r11 = v18449;

    // 0x140f52992: mov r11, rdx
    r11 = v18378;

    // 0x140f52995: xor r11, r9
    r11 = v18505;

    // 0x140f5299c: mov rcx, r11
    rcx = v18516;

    // 0x140f529a3: mov r12, r11
    r12 = v18516;

    // 0x140f529ce: xor rdx, r11
    rdx = v18572;

    // 0x140f529d5: mov rcx, rdx
    rcx = v18581;

    // 0x140f529dc: mov r12, rdx
    r12 = v18581;

    // 0x140f529e6: or r9, rax
    r9 = v18498;

    // 0x140f52a03: or rax, r9
    rax = v18610;

    // 0x140f52a12: mov rax, qword ptr [rbp - 0x2a0]
    rax = v9074;

    // 0x140f52a2f: mov r11, rdx
    r11 = v18693;

    // 0x140f52a32: xor r11, r9
    r11 = v18695;

    // 0x140f52a39: mov rcx, r11
    rcx = v18706;

    // 0x140f52a40: mov rsi, r11
    rsi = v18706;

    // 0x140f52a57: mov rax, rdx
    rax = v18693;

    // 0x140f52a5a: xor rax, r12
    rax = v18742;

    // 0x140f52a61: mov rcx, rax
    rcx = v18753;

    // 0x140f52a68: mov r11, rax
    r11 = v18753;

    // 0x140f52a8a: mov r9, rdx
    r9 = v18693;

    // 0x140f52a8d: xor r9, rax
    r9 = v18804;

    // 0x140f52a94: mov rcx, r9
    rcx = v18815;

    // 0x140f52a9b: mov r12, r9
    r12 = v18815;

    // 0x140f52ac9: or r11, rcx
    r11 = v18846;

    // 0x140f52ad6: xor rdx, rax
    rdx = v18887;

    // 0x140f52add: mov rcx, rdx
    rcx = v18896;

    // 0x140f52ae4: mov r9, rdx
    r9 = v18896;

    // 0x140f52b08: or rax, r11
    rax = v18880;

    // 0x140f52b0f: mov rax, qword ptr [rbp - 0x2b8]
    rax = v7053;

    // 0x140f52b32: mov r11, rax
    r11 = v18994;

    // 0x140f52b35: xor r11, rdx
    r11 = v18996;

    // 0x140f52b3c: mov rcx, r11
    rcx = v19007;

    // 0x140f52b43: mov r12, r11
    r12 = v19007;

    // 0x140f52b60: mov r11, rax
    r11 = v18994;

    // 0x140f52b63: xor r11, rdi
    r11 = v19054;

    // 0x140f52b6a: mov rcx, r11
    rcx = v19065;

    // 0x140f52b71: mov rdx, r11
    rdx = v19065;

    // 0x140f52b9c: mov rsi, rax
    rsi = v18994;

    // 0x140f52b9f: xor rsi, rdi
    rsi = v19121;

    // 0x140f52ba6: mov rcx, rsi
    rcx = v19132;

    // 0x140f52bad: mov r12, rsi
    r12 = v19132;

    // 0x140f52bd8: xor rax, rdi
    rax = v19188;

    // 0x140f52bdf: mov rcx, rax
    rcx = v19197;

    // 0x140f52be6: mov r12, rax
    r12 = v19197;

    // 0x140f52bf0: or rsi, r11
    rsi = v19114;

    // 0x140f52c0a: or rax, rsi
    rax = v19226;

    // 0x140f52c25: mov rax, qword ptr [rbp - 0x158]
    rax = v9425;

    // 0x140f52c42: mov rdi, rdx
    rdi = v19309;

    // 0x140f52c45: xor rdi, rsi
    rdi = v19311;

    // 0x140f52c4c: mov rcx, rdi
    rcx = v19322;

    // 0x140f52c53: mov rax, rdi
    rax = v19322;

    // 0x140f52c6a: mov rbx, rdx
    rbx = v19309;

    // 0x140f52c6d: xor rbx, rdi
    rbx = v19358;

    // 0x140f52c74: mov rcx, rbx
    rcx = v19369;

    // 0x140f52c7b: mov r11, rbx
    r11 = v19369;

    // 0x140f52c9d: mov rdi, rdx
    rdi = v19309;

    // 0x140f52ca0: xor rdi, rsi
    rdi = v19420;

    // 0x140f52ca7: mov rcx, rdi
    rcx = v19431;

    // 0x140f52cae: mov rbx, rdi
    rbx = v19431;

    // 0x140f52cb5: shr rbx, cl
    rbx = v19446;

    // 0x140f52cdc: or rsi, rcx
    rsi = v19462;

    // 0x140f52ce9: xor rdx, rdi
    rdx = v19503;

    // 0x140f52cf0: mov rcx, rdx
    rcx = v19512;

    // 0x140f52cf7: mov r11, rdx
    r11 = v19512;

    // 0x140f52d1b: or rax, rsi
    rax = v19496;

    // 0x140f52d45: mov rdi, qword ptr [rbp - 0x18]
    rdi = v3202;

    // 0x140f52d49: sub rcx, rdi
    rcx = v19618;

    // 0x140f52d4c: imul rcx, qword ptr [rbp - 0x70]
    rcx = v19624;

    // 0x140f52d51: lea rax, [rdi + rcx]
    rax = v19632;

    // 0x140f52d55: mov r8, qword ptr [rbp - 0x198]
    r8 = v5226;

    // 0x140f52d67: mov rdx, qword ptr [rbp - 0x10]
    rdx = v2998;

    // 0x140f52d7b: or rsi, rdi
    rsi = v19676;

    // 0x140f52d8f: mov rsi, r8
    rsi = v19648;

    // 0x140f52d92: sub rdx, r8
    rdx = v19691;

    // 0x140f52d95: add rcx, r8
    rcx = v19632;

    // 0x140f52d98: mov rdi, qword ptr [rbp - 0x2c0]
    rdi = v4815;

    // 0x140f52da2: sub rdi, r8
    rdi = v19719;

    // 0x140f52da5: add rsi, rax
    rsi = v19636;

    // 0x140f52dad: add rcx, rdx
    rcx = v19709;

    // 0x140f52db0: sub rdi, rdx
    rdi = v19727;

    // 0x140f52db3: add rsi, rdx
    rsi = v19735;

    // 0x140f52dc1: sub rdi, rcx
    rdi = v19755;

    // 0x140f52dc4: add rsi, rcx
    rsi = v19763;

    // 0x140f52dc7: mov r8, qword ptr [rbp - 0x40]
    r8 = v11811;

    // 0x140f52dcf: add rsi, rdi
    rsi = v19791;

    // 0x140f52de7: mov rdi, qword ptr [rbp - 0x1a0]
    rdi = v3215;

    // 0x140f52dee: imul rcx, rdi
    rcx = t184;

    // 0x140f52df2: mov rbx, qword ptr [rbp - 0x98]
    rbx = v14216;

    // 0x140f52e0f: add rsi, rcx
    rsi = v19830;

    // 0x140f52e12: imul rdi, rdx
    rdi = t185;

    // 0x140f52e1a: add rdi, qword ptr [rbp - 0x60]
    rdi = t186;

    // 0x140f52e1e: add rdi, rbx
    rdi = v19864;

    // 0x140f52e25: add rdi, rsi
    rdi = v19848;

    // 0x140f52e2f: mov rax, qword ptr [rbp - 0x90]
    rax = v4074;

    // 0x140f52e36: mov rsi, qword ptr [rbp - 0x2c8]
    rsi = v3241;

    // 0x140f52e3d: sub rax, rsi
    rax = v19903;

    // 0x140f52e40: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v4097;

    // 0x140f52e47: mov rdx, qword ptr [rbp - 0x2d0]
    rdx = v3228;

    // 0x140f52e4e: sbb rcx, rdx
    rcx = v19915;

    // 0x140f52e51: mov rdi, qword ptr [rbp - 0x80]
    rdi = v13869;

    // 0x140f52e5d: add rax, rsi
    rax = v19905;

    // 0x140f52e7b: mov r8, qword ptr [rbp - 0x150]
    r8 = v14532;

    // 0x140f52e82: mov rdx, r8
    rdx = v19977;

    // 0x140f52e85: xor rdx, rax
    rdx = v19975;

    // 0x140f52e8c: mov rcx, rdx
    rcx = v19988;

    // 0x140f52e93: mov r12, rdx
    r12 = v19988;

    // 0x140f52ebf: mov rsi, r8
    rsi = v19977;

    // 0x140f52ec2: xor rsi, rax
    rsi = v20037;

    // 0x140f52ec9: mov rcx, rsi
    rcx = v20048;

    // 0x140f52ed0: mov rdx, rsi
    rdx = v20048;

    // 0x140f52eee: mov rdi, r8
    rdi = v19977;

    // 0x140f52ef1: xor rdi, rsi
    rdi = v20095;

    // 0x140f52ef8: mov rcx, rdi
    rcx = v20106;

    // 0x140f52eff: mov rax, rdi
    rax = v20106;

    // 0x140f52f2a: mov rdi, r8
    rdi = v19977;

    // 0x140f52f2d: xor rdi, rdx
    rdi = v20162;

    // 0x140f52f34: mov rcx, rdi
    rcx = v20173;

    // 0x140f52f3b: mov rsi, rdi
    rsi = v20173;

    // 0x140f52f52: or rcx, rbx
    rcx = v20137;

    // 0x140f52f6c: or rax, rcx
    rax = v20211;

    // 0x140f52f8c: mov rsi, r8
    rsi = v20271;

    // 0x140f52f8f: xor rsi, rax
    rsi = v20273;

    // 0x140f52f96: mov rcx, rsi
    rcx = v20284;

    // 0x140f52f9d: mov rdx, rsi
    rdx = v20284;

    // 0x140f52fb8: mov rsi, r8
    rsi = v20271;

    // 0x140f52fbb: xor rsi, rax
    rsi = v20324;

    // 0x140f52fc2: mov rcx, rsi
    rcx = v20335;

    // 0x140f52fc9: mov rdi, rsi
    rdi = v20335;

    // 0x140f52ff4: mov r12, r8
    r12 = v20271;

    // 0x140f52ff7: xor r12, rax
    r12 = v20391;

    // 0x140f52ffe: mov rcx, r12
    rcx = v20402;

    // 0x140f53005: mov rdi, r12
    rdi = v20402;

    // 0x140f53030: xor r8, rdi
    r8 = v20458;

    // 0x140f53037: mov rcx, r8
    rcx = v20467;

    // 0x140f5303e: mov r12, r8
    r12 = v20467;

    // 0x140f53048: or rax, rsi
    rax = v20384;

    // 0x140f53066: or rcx, rax
    rcx = v20496;

    // 0x140f53074: mov rax, qword ptr [rbp - 0xe8]
    rax = v9270;

    // 0x140f53085: mov rdx, r12
    rdx = v20588;

    // 0x140f53092: xor rdx, r8
    rdx = v20592;

    // 0x140f53099: mov rcx, rdx
    rcx = v20601;

    // 0x140f530a0: mov rax, rdx
    rax = v20601;

    // 0x140f530b7: mov rdi, r12
    rdi = v20588;

    // 0x140f530ba: xor rdi, rsi
    rdi = v20637;

    // 0x140f530c1: mov rcx, rdi
    rcx = v20648;

    // 0x140f530c8: mov rdx, rdi
    rdx = v20648;

    // 0x140f530ea: mov rdi, r12
    rdi = v20588;

    // 0x140f530ed: xor rdi, rsi
    rdi = v20699;

    // 0x140f530f4: mov rcx, rdi
    rcx = v20710;

    // 0x140f530fb: mov r8, rdi
    r8 = v20710;

    // 0x140f53129: or rax, rcx
    rax = v20741;

    // 0x140f53136: xor r12, rsi
    r12 = v20782;

    // 0x140f5313d: mov rcx, r12
    rcx = v20791;

    // 0x140f53144: mov rdi, r12
    rdi = v20791;

    // 0x140f53167: or rcx, rax
    rcx = v20775;

    // 0x140f5317a: mov r9, qword ptr [rbp - 0x140]
    r9 = v15544;

    // 0x140f53181: mov rsi, r9
    rsi = v20872;

    // 0x140f53184: xor rsi, rax
    rsi = v20870;

    // 0x140f5318b: mov rcx, rsi
    rcx = v20883;

    // 0x140f53192: mov r12, rsi
    r12 = v20883;

    // 0x140f531b2: mov rsi, r9
    rsi = v20872;

    // 0x140f531b5: xor rsi, rax
    rsi = v20938;

    // 0x140f531bc: mov rcx, rsi
    rcx = v20949;

    // 0x140f531c3: mov rdx, rsi
    rdx = v20949;

    // 0x140f531e1: mov rdi, r9
    rdi = v20872;

    // 0x140f531e4: xor rdi, rsi
    rdi = v20996;

    // 0x140f531eb: mov rcx, rdi
    rcx = v21007;

    // 0x140f531f2: mov rax, rdi
    rax = v21007;

    // 0x140f5321d: xor r9, rsi
    r9 = v21063;

    // 0x140f53224: mov rcx, r9
    rcx = v21072;

    // 0x140f5322b: mov rdi, r9
    rdi = v21072;

    // 0x140f53242: or rcx, r8
    rcx = v21038;

    // 0x140f5325e: or rax, rcx
    rax = v21110;

    // 0x140f53270: mov rax, qword ptr [rbp - 0xd0]
    rax = v16178;

    // 0x140f5328a: and rbx, rax
    rbx = v21208;

    // 0x140f532a1: and rbx, rax
    rbx = v21239;

    // 0x140f532b5: mov r10, rbx
    r10 = v21267;

    // 0x140f532bf: mov rcx, rdi
    rcx = v21276;

    // 0x140f532f1: mov rdx, qword ptr [rbp - 0x168]
    rdx = v18022;

    // 0x140f53313: mov rax, qword ptr [rbp - 0x160]
    rax = v18339;

    // 0x140f5332d: and rax, rdx
    rax = v21443;

    // 0x140f53344: and rdx, rax
    rdx = v21474;

    // 0x140f5335e: and r10, r9
    r10 = v21507;

    // 0x140f53366: mov rax, rdx
    rax = v21500;

    // 0x140f53369: and rax, r9
    rax = v21507;

    // 0x140f53376: and rdi, r9
    rdi = v21287;

    // 0x140f5338a: mov r15, rcx
    r15 = v21583;

    // 0x140f5338d: mov r14, rcx
    r14 = v21583;

    // 0x140f533b5: and r15, r9
    r15 = v21507;

    // 0x140f533be: and rdx, r9
    rdx = v21507;

    // 0x140f5340f: mov rax, rcx
    rax = v21602;

    // 0x140f53415: mov r10, rax
    r10 = v21780;

    // 0x140f5343a: mov rax, rcx
    rax = v21602;

    // 0x140f5344e: mov r8, rax
    r8 = v21817;

    // 0x140f53451: mov rdi, qword ptr [rbp - 0x2f8]
    rdi = v3280;

    // 0x140f53458: add r8, rdi
    r8 = v21853;

    // 0x140f5345b: mov r9, r11
    r9 = v21845;

    // 0x140f5345e: adc r9, qword ptr [rbp - 0xc8]
    r9 = v21865;

    // 0x140f53465: mov r12, r9
    r12 = v21867;

    // 0x140f53468: mov rax, qword ptr [rbp - 0x28]
    rax = v13358;

    // 0x140f53470: mov r13, r8
    r13 = v21857;

    // 0x140f53477: add r10, r13
    r10 = v21785;

    // 0x140f5347a: adc rsi, r12
    rsi = v21799;

    // 0x140f53495: mov rax, rcx
    rax = v21602;

    // 0x140f534a5: mov r14, r13
    r14 = v21885;

    // 0x140f534b1: sbb r15, r12
    r15 = v21950;

    // 0x140f534b4: sub rax, r13
    rax = v21915;

    // 0x140f534b7: sbb rbx, r12
    rbx = v21932;

    // 0x140f534ba: mov rcx, qword ptr [rbp - 0x20]
    rcx = v13632;

    // 0x140f534be: imul rbx, rcx
    rbx = v21968;

    // 0x140f534c2: imul rax, rcx
    rax = v21960;

    // 0x140f534d8: mov rax, qword ptr [rbp - 0x48]
    rax = v13705;

    // 0x140f534e4: add r10, r8
    r10 = v21986;

    // 0x140f534e7: adc rsi, r9
    rsi = v21994;

    // 0x140f53502: mov rax, rdi
    rax = v21855;

    // 0x140f53508: mov rbx, rax
    rbx = v22070;

    // 0x140f5350b: add rdx, rcx
    rdx = v22062;

    // 0x140f53516: add r12, rdx
    r12 = v22077;

    // 0x140f53519: add rbx, r14
    rbx = v22002;

    // 0x140f5351c: adc r12, r15
    r12 = v22010;

    // 0x140f53526: sub rbx, r8
    rbx = v22113;

    // 0x140f53529: sbb r12, r9
    r12 = v22121;

    // 0x140f5352c: mov rax, qword ptr [rbp - 0xd8]
    rax = v13812;

    // 0x140f5353b: add r10, rbx
    r10 = v22044;

    // 0x140f53542: adc rsi, r12
    rsi = v22052;

    // 0x140f5355d: mov rax, rdi
    rax = v21855;

    // 0x140f53563: mov r10, rax
    r10 = v22192;

    // 0x140f53566: add rdx, r13
    rdx = v22184;

    // 0x140f53569: mov rax, qword ptr [rbp - 0xc8]
    rax = v3267;

    // 0x140f53574: add rax, rdx
    rax = v22199;

    // 0x140f53577: add r10, r14
    r10 = v22002;

    // 0x140f5357a: adc rax, r15
    rax = v22010;

    // 0x140f5357d: mov rcx, qword ptr [rbp - 0x2e8]
    rcx = v4931;

    // 0x140f53584: mov rdx, qword ptr [rbp - 0x2e0]
    rdx = v5031;

    // 0x140f5358b: mov r14, qword ptr [rbp - 0x2d8]
    r14 = v5461;

    // 0x140f5359d: sub r10, r8
    r10 = v22254;

    // 0x140f535a0: sbb rax, r9
    rax = v22262;

    // 0x140f535a3: mov r11, qword ptr [rbp - 0x300]
    r11 = v2673;

    // 0x140f535aa: mov rcx, qword ptr [rbp - 0x68]
    rcx = v11830;

    // 0x140f535b1: mov rcx, qword ptr [rbp - 0x170]
    rcx = v12019;

    // 0x140f535bc: sub r10, rbx
    r10 = v22270;

    // 0x140f535bf: sbb rax, r12
    rax = v22278;

    // 0x140f535c2: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v14089;

    // 0x140f535cd: mov rcx, qword ptr [rbp - 0x78]
    rcx = v13949;

    // 0x140f535d9: add r10, qword ptr [rbp - 0x18]
    r10 = v22155;

    // 0x140f535dd: adc rax, rsi
    rax = v22174;

    // 0x140f535e7: mov rax, qword ptr [rbp - 0x308]
    rax = v3293;

    // 0x140f535ee: mov rcx, qword ptr [rbp - 0x1a8]
    rcx = v4914;

    // 0x140f535f5: sub rcx, rax
    rcx = t187;

    // 0x140f535fd: add rcx, rax
    rcx = v22380;

    // 0x140f53611: mov rcx, qword ptr [rbp - 0x88]
    rcx = v3662;

    // 0x140f53626: mov rax, rcx
    rax = v22417;

    // 0x140f5362c: mov r14, rax
    r14 = v22427;

    // 0x140f5362f: add rdx, rsi
    rdx = v22419;

    // 0x140f53632: mov r15, rdx
    r15 = v22434;

    // 0x140f5364d: mov rax, rcx
    rax = v22417;

    // 0x140f53657: add rdx, rsi
    rdx = v22446;

    // 0x140f5365e: mov rsi, rax
    rsi = v22454;

    // 0x140f53661: add rsi, qword ptr [rbp - 0x200]
    rsi = v3319;

    // 0x140f53668: mov r9, rdx
    r9 = v22470;

    // 0x140f53672: mov rax, qword ptr [rbp - 0x38]
    rax = v14108;

    // 0x140f5367a: mov rax, qword ptr [rbp - 0x28]
    rax = v13358;

    // 0x140f5367e: mov r8, rax
    r8 = v22522;

    // 0x140f53689: add r14, rax
    r14 = v22530;

    // 0x140f53690: mov r12, rax
    r12 = v22530;

    // 0x140f536a4: mov rax, rcx
    rax = v22417;

    // 0x140f536aa: mov r15, rax
    r15 = v22578;

    // 0x140f536ad: mov r14, rdx
    r14 = v22579;

    // 0x140f536be: add r14, rax
    r14 = v22589;

    // 0x140f536c1: mov r13, r12
    r13 = v22553;

    // 0x140f536cc: sbb rdi, r8
    rdi = v22611;

    // 0x140f536cf: sub r15, r12
    r15 = v22583;

    // 0x140f536d2: sbb r14, r8
    r14 = v22593;

    // 0x140f536d5: mov rcx, qword ptr [rbp - 0x20]
    rcx = v13632;

    // 0x140f536d9: imul r14, rcx
    r14 = 0x0;

    // 0x140f536dd: imul r15, rcx
    r15 = 0x0;

    // 0x140f536e1: sub r13, r15
    r13 = v22603;

    // 0x140f536e4: sbb rdi, r14
    rdi = v22613;

    // 0x140f536e7: mov rcx, qword ptr [rbp - 0x190]
    rcx = v14327;

    // 0x140f536f2: add rsi, r13
    rsi = v22647;

    // 0x140f536ff: mov rax, qword ptr [rbp - 0x48]
    rax = v13705;

    // 0x140f53715: mov rbx, qword ptr [rbp - 0x200]
    rbx = v3319;

    // 0x140f5372a: mov rax, rbx
    rax = v22715;

    // 0x140f53730: mov r8, rax
    r8 = v22725;

    // 0x140f53733: add rdx, rcx
    rdx = v22717;

    // 0x140f5373e: add r12, rdx
    r12 = v22732;

    // 0x140f53741: add r8, r13
    r8 = v22647;

    // 0x140f53747: mov rax, qword ptr [rbp - 0xa0]
    rax = v14628;

    // 0x140f5374e: mov rdi, r11
    rdi = v22286;

    // 0x140f53758: add r8, qword ptr [rbp - 0x10]
    r8 = v22454;

    // 0x140f53760: mov rax, qword ptr [rbp - 0x198]
    rax = v19805;

    // 0x140f5376e: sub r8, rsi
    r8 = v22783;

    // 0x140f53771: sbb r12, r9
    r12 = v22791;

    // 0x140f53774: mov rax, qword ptr [rbp - 0xd8]
    rax = v13812;

    // 0x140f5379b: mov rax, rbx
    rax = v22715;

    // 0x140f537a1: add rdx, rcx
    rdx = v22840;

    // 0x140f537a4: mov rcx, qword ptr [rbp - 0x1b0]
    rcx = v3306;

    // 0x140f537af: add rcx, rdx
    rcx = v22853;

    // 0x140f537b2: add rax, r13
    rax = v22647;

    // 0x140f537bc: mov rdx, qword ptr [rbp - 0x1a0]
    rdx = v19884;

    // 0x140f537ca: add rax, qword ptr [rbp - 0x10]
    rax = v22454;

    // 0x140f537d2: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v19956;

    // 0x140f537e0: sub rax, rsi
    rax = v22904;

    // 0x140f537e3: sbb rcx, r9
    rcx = v22912;

    // 0x140f537e6: sub rax, r8
    rax = v22933;

    // 0x140f537e9: sbb rcx, r12
    rcx = v22941;

    // 0x140f537ec: mov rdx, qword ptr [rbp - 0x78]
    rdx = v13949;

    // 0x140f537f8: add rsi, qword ptr [rbp - 0x28]
    rsi = v22534;

    // 0x140f53800: mov rdx, qword ptr [rbp - 0x90]
    rdx = v19937;

    // 0x140f5380e: add rsi, r15
    rsi = v22643;

    // 0x140f5381b: add rsi, r8
    rsi = v22834;

    // 0x140f53821: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v22361;

    // 0x140f5382f: add rsi, rax
    rsi = v22971;

    // 0x140f53835: mov rax, qword ptr [rbp - 0x1a8]
    rax = v22396;

    // 0x140f53851: mov r12, rdi
    r12 = v22770;

    // 0x140f53865: mov rdi, qword ptr [rbp - 0x70]
    rdi = v10753;

    // 0x140f53869: imul rax, rdi
    rax = v23115;

    // 0x140f5387a: mov r11, qword ptr [rbp - 0x30]
    r11 = v11492;

    // 0x140f53882: mov rdx, qword ptr [rbp - 0x180]
    rdx = v11657;

    // 0x140f5388c: sub rdx, rcx
    rdx = v23147;

    // 0x140f5388f: mov rsi, rdx
    rsi = v23155;

    // 0x140f538a6: mov rbx, qword ptr [rbp - 0xa8]
    rbx = v11601;

    // 0x140f538b1: add rax, rcx
    rax = v23175;

    // 0x140f538c1: add rcx, rdx
    rcx = v23199;

    // 0x140f538d6: mov rdx, qword ptr [rbp - 0x2f0]
    rdx = v5687;

    // 0x140f538f9: lea rsi, [rcx + rdx]
    rsi = v23240;

    // 0x140f538fd: imul rsi, rdi
    rsi = v23242;

    // 0x140f53911: imul rdi, qword ptr [rbp - 0xb0]
    rdi = 0x0;

    // 0x140f53919: sub rcx, rdi
    rcx = v23248;

    // 0x140f5391c: movabs r9, 0xc4d0b9d4c44c3a44
    r9 = 0xc4d0b9d4c44c3a44;

    // 0x140f5392a: imul r8, qword ptr [rbp - 0xb8]
    r8 = 0x0;

    // 0x140f53932: sub rcx, r8
    rcx = v23270;

    // 0x140f53942: imul r10, r11
    r10 = 0x0;

    // 0x140f53946: sub rcx, r10
    rcx = v23286;

    // 0x140f5394c: imul rdx, rbx
    rdx = 0x0;

    // 0x140f53950: sub rcx, rdx
    rcx = v23308;

    // 0x140f53956: imul rcx, qword ptr [rbp - 0x40]
    rcx = 0x0;

    // 0x140f5395b: add rax, qword ptr [rbp - 0x210]
    rax = v3176;

    // 0x140f53965: add rax, rdi
    rax = v23356;

    // 0x140f53968: add rax, r8
    rax = v23364;

    // 0x140f5396b: add rax, r10
    rax = v23372;

    // 0x140f5396e: add rax, rdx
    rax = v23380;

    // 0x14042d148: call 0x14038d063
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x42;
    *(uint8_t*)0x7fff001fee39 = 0xd1;
    *(uint64_t*)0x7fff001fee38 = 0x14042d14d;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t188;
    *(uint8_t*)0x7fff001fee4e = t189;
    *(uint8_t*)0x7fff001fee4d = t190;
    *(uint8_t*)0x7fff001fee4c = t191;
    *(uint8_t*)0x7fff001fee4b = t192;
    *(uint8_t*)0x7fff001fee4a = t193;
    *(uint8_t*)0x7fff001fee49 = t194;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d068: movups xmmword ptr [rsp + 0x18], xmm2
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
    *(uint8_t*)0x7fff001fee77 = t195;
    *(uint8_t*)0x7fff001fee76 = t196;
    *(uint8_t*)0x7fff001fee75 = t197;
    *(uint8_t*)0x7fff001fee74 = t198;
    *(uint8_t*)0x7fff001fee73 = t199;
    *(uint8_t*)0x7fff001fee72 = t200;
    *(uint8_t*)0x7fff001fee71 = t201;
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
    *(uint8_t*)0x7fff001fee97 = t202;
    *(uint8_t*)0x7fff001fee96 = t203;
    *(uint8_t*)0x7fff001fee95 = t204;
    *(uint8_t*)0x7fff001fee94 = t205;
    *(uint8_t*)0x7fff001fee93 = t206;
    *(uint8_t*)0x7fff001fee92 = t207;
    *(uint8_t*)0x7fff001fee91 = t208;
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
    *(uint8_t*)0x7fff001feecf = t209;
    *(uint8_t*)0x7fff001feece = t210;
    *(uint8_t*)0x7fff001feecd = t211;
    *(uint8_t*)0x7fff001feecc = t212;
    *(uint8_t*)0x7fff001feecb = t213;
    *(uint8_t*)0x7fff001feeca = t214;
    *(uint8_t*)0x7fff001feec9 = t215;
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
    *(uint8_t*)0x7fff001fee27 = t216;
    *(uint8_t*)0x7fff001fee26 = t217;
    *(uint8_t*)0x7fff001fee25 = t218;
    *(uint8_t*)0x7fff001fee24 = t219;
    *(uint8_t*)0x7fff001fee23 = t220;
    *(uint8_t*)0x7fff001fee22 = t221;
    *(uint8_t*)0x7fff001fee21 = t222;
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
    *(uint8_t*)0x7fff001fef2f = t223;
    *(uint8_t*)0x7fff001fef2e = t224;
    *(uint8_t*)0x7fff001fef2d = t225;
    *(uint8_t*)0x7fff001fef2c = t226;
    *(uint8_t*)0x7fff001fef2b = t227;
    *(uint8_t*)0x7fff001fef2a = t228;
    *(uint8_t*)0x7fff001fef29 = t229;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t230;
    *(uint8_t*)0x7fff001fef3e = t231;
    *(uint8_t*)0x7fff001fef3d = t232;
    *(uint8_t*)0x7fff001fef3c = t233;
    *(uint8_t*)0x7fff001fef3b = t234;
    *(uint8_t*)0x7fff001fef3a = t235;
    *(uint8_t*)0x7fff001fef39 = t236;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t237;
    *(uint8_t*)0x7fff001fef46 = t238;
    *(uint8_t*)0x7fff001fef45 = t239;
    *(uint8_t*)0x7fff001fef44 = t240;
    *(uint8_t*)0x7fff001fef43 = t241;
    *(uint8_t*)0x7fff001fef42 = t242;
    *(uint8_t*)0x7fff001fef41 = t243;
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
    *(uint8_t*)0x7fff001fef67 = t244;
    *(uint8_t*)0x7fff001fef66 = t245;
    *(uint8_t*)0x7fff001fef65 = t246;
    *(uint8_t*)0x7fff001fef64 = t247;
    *(uint8_t*)0x7fff001fef63 = t248;
    *(uint8_t*)0x7fff001fef62 = t249;
    *(uint8_t*)0x7fff001fef61 = t250;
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
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t251;
    *(uint8_t*)0x7fff001fef96 = t252;
    *(uint8_t*)0x7fff001fef95 = t253;
    *(uint8_t*)0x7fff001fef94 = t254;
    *(uint8_t*)0x7fff001fef93 = t255;
    *(uint8_t*)0x7fff001fef92 = t256;
    *(uint8_t*)0x7fff001fef91 = t257;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t258;
    *(uint8_t*)0x7fff001fef9e = t259;
    *(uint8_t*)0x7fff001fef9d = t260;
    *(uint8_t*)0x7fff001fef9c = t261;
    *(uint8_t*)0x7fff001fef9b = t262;
    *(uint8_t*)0x7fff001fef9a = t263;
    *(uint8_t*)0x7fff001fef99 = t264;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t265;
    *(uint8_t*)0x7fff001fefb6 = t266;
    *(uint8_t*)0x7fff001fefb5 = t267;
    *(uint8_t*)0x7fff001fefb4 = t268;
    *(uint8_t*)0x7fff001fefb3 = t269;
    *(uint8_t*)0x7fff001fefb2 = t270;
    *(uint8_t*)0x7fff001fefb1 = t271;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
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

    // 0x14042d157: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14153a872: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14153a883: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140f4f8fc: push rbp
    *(uint8_t*)0x7fff001fee37 = t244;
    *(uint8_t*)0x7fff001fee36 = t245;
    *(uint8_t*)0x7fff001fee35 = t246;
    *(uint8_t*)0x7fff001fee34 = t247;
    *(uint8_t*)0x7fff001fee33 = t248;
    *(uint8_t*)0x7fff001fee32 = t249;
    *(uint8_t*)0x7fff001fee31 = t250;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140f4f930: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xfab6c9df100432c0;

    // 0x140f4f984: mov qword ptr [rbp - 0xa0], r9
    *(uint64_t*)0x7fff001fed90 = v2792;

    // 0x140f4f9b1: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v2824;

    // 0x140f4f9ef: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xcd28c497975ab0ca;

    // 0x140f4f9f2: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v2998;

    // 0x140f4f9fa: mov qword ptr [rbp - 0x208], rcx
    *(uint8_t*)0x7fff001fec2f = 0x67;
    *(uint8_t*)0x7fff001fec2e = 0xd6;
    *(uint8_t*)0x7fff001fec2d = 0x66;
    *(uint8_t*)0x7fff001fec2c = 0x39;
    *(uint8_t*)0x7fff001fec2b = 0xd8;
    *(uint8_t*)0x7fff001fec2a = 0x4;
    *(uint8_t*)0x7fff001fec29 = 0x2a;
    *(uint64_t*)0x7fff001fec28 = v3057;

    // 0x140f4fa0a: mov qword ptr [rbp - 0x78], rdx
    *(uint64_t*)0x7fff001fedb8 = v3072;

    // 0x140f4fa13: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = t272;
    *(uint8_t*)0x7fff001fedd6 = t273;
    *(uint8_t*)0x7fff001fedd5 = t274;
    *(uint8_t*)0x7fff001fedd4 = t275;
    *(uint8_t*)0x7fff001fedd3 = t276;
    *(uint8_t*)0x7fff001fedd2 = t277;
    *(uint8_t*)0x7fff001fedd1 = t278;
    *(uint64_t*)0x7fff001fedd0 = v3085;

    // 0x140f4fa1c: mov qword ptr [rbp - 0xe0], rcx
    *(uint64_t*)0x7fff001fed50 = v3098;

    // 0x140f4fa28: mov qword ptr [rbp - 0x298], rcx
    *(uint8_t*)0x7fff001feb9f = 0x0;
    *(uint8_t*)0x7fff001feb9e = 0x0;
    *(uint8_t*)0x7fff001feb9d = 0x0;
    *(uint8_t*)0x7fff001feb9c = 0x0;
    *(uint8_t*)0x7fff001feb9b = 0x0;
    *(uint8_t*)0x7fff001feb9a = 0x0;
    *(uint8_t*)0x7fff001feb99 = 0x0;
    *(uint64_t*)0x7fff001feb98 = v3111;

    // 0x140f4fa34: mov qword ptr [rbp - 0x190], rcx
    *(uint8_t*)0x7fff001feca7 = t279;
    *(uint8_t*)0x7fff001feca6 = t280;
    *(uint8_t*)0x7fff001feca5 = t281;
    *(uint8_t*)0x7fff001feca4 = t282;
    *(uint8_t*)0x7fff001feca3 = t283;
    *(uint8_t*)0x7fff001feca2 = t284;
    *(uint8_t*)0x7fff001feca1 = t285;
    *(uint64_t*)0x7fff001feca0 = v3124;

    // 0x140f4fa40: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v3137;

    // 0x140f4fa49: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v3150;

    // 0x140f4fa52: mov qword ptr [rbp - 0xd8], rcx
    *(uint64_t*)0x7fff001fed58 = v3163;

    // 0x140f4fa61: mov qword ptr [rbp - 0x210], r13
    *(uint8_t*)0x7fff001fec27 = 0x0;
    *(uint8_t*)0x7fff001fec26 = 0x0;
    *(uint8_t*)0x7fff001fec25 = 0x0;
    *(uint8_t*)0x7fff001fec24 = 0x1;
    *(uint8_t*)0x7fff001fec23 = 0x40;
    *(uint8_t*)0x7fff001fec22 = 0x0;
    *(uint8_t*)0x7fff001fec21 = 0x3d;
    *(uint64_t*)0x7fff001fec20 = v3176;

    // 0x140f4fa70: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = t286;
    *(uint8_t*)0x7fff001fece6 = t287;
    *(uint8_t*)0x7fff001fece5 = t288;
    *(uint8_t*)0x7fff001fece4 = t289;
    *(uint8_t*)0x7fff001fece3 = t290;
    *(uint8_t*)0x7fff001fece2 = t291;
    *(uint8_t*)0x7fff001fece1 = t292;
    *(uint64_t*)0x7fff001fece0 = v3189;

    // 0x140f4fa7f: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v3202;

    // 0x140f4fa8b: mov qword ptr [rbp - 0x1a0], rcx
    *(uint8_t*)0x7fff001fec97 = t293;
    *(uint8_t*)0x7fff001fec96 = t294;
    *(uint8_t*)0x7fff001fec95 = t295;
    *(uint8_t*)0x7fff001fec94 = t296;
    *(uint8_t*)0x7fff001fec93 = t297;
    *(uint8_t*)0x7fff001fec92 = t298;
    *(uint8_t*)0x7fff001fec91 = t299;
    *(uint64_t*)0x7fff001fec90 = v3215;

    // 0x140f4fa9a: mov qword ptr [rbp - 0x2d0], rcx
    *(uint8_t*)0x7fff001feb67 = 0x0;
    *(uint8_t*)0x7fff001feb66 = 0x0;
    *(uint8_t*)0x7fff001feb65 = 0x0;
    *(uint8_t*)0x7fff001feb64 = 0x0;
    *(uint8_t*)0x7fff001feb63 = 0x0;
    *(uint8_t*)0x7fff001feb62 = 0x0;
    *(uint8_t*)0x7fff001feb61 = 0x0;
    *(uint64_t*)0x7fff001feb60 = v3228;

    // 0x140f4faa9: mov qword ptr [rbp - 0x2c8], rcx
    *(uint8_t*)0x7fff001feb6f = 0x0;
    *(uint8_t*)0x7fff001feb6e = 0x0;
    *(uint8_t*)0x7fff001feb6d = 0x0;
    *(uint8_t*)0x7fff001feb6c = 0x0;
    *(uint8_t*)0x7fff001feb6b = 0x0;
    *(uint8_t*)0x7fff001feb6a = 0x0;
    *(uint8_t*)0x7fff001feb69 = 0x0;
    *(uint64_t*)0x7fff001feb68 = v3241;

    // 0x140f4fab8: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t300;
    *(uint8_t*)0x7fff001fedf6 = t301;
    *(uint8_t*)0x7fff001fedf5 = t302;
    *(uint8_t*)0x7fff001fedf4 = t303;
    *(uint8_t*)0x7fff001fedf3 = t304;
    *(uint8_t*)0x7fff001fedf2 = t305;
    *(uint8_t*)0x7fff001fedf1 = t306;
    *(uint64_t*)0x7fff001fedf0 = v3254;

    // 0x140f4fac4: mov qword ptr [rbp - 0xc8], rcx
    *(uint64_t*)0x7fff001fed68 = v3267;

    // 0x140f4fad3: mov qword ptr [rbp - 0x2f8], rcx
    *(uint8_t*)0x7fff001feb3f = 0x0;
    *(uint8_t*)0x7fff001feb3e = 0x0;
    *(uint8_t*)0x7fff001feb3d = 0x0;
    *(uint8_t*)0x7fff001feb3c = 0x0;
    *(uint8_t*)0x7fff001feb3b = 0x0;
    *(uint8_t*)0x7fff001feb3a = 0x0;
    *(uint8_t*)0x7fff001feb39 = 0x0;
    *(uint64_t*)0x7fff001feb38 = v3280;

    // 0x140f4fae2: mov qword ptr [rbp - 0x308], rcx
    *(uint8_t*)0x7fff001feb2f = t307;
    *(uint8_t*)0x7fff001feb2e = t308;
    *(uint8_t*)0x7fff001feb2d = t309;
    *(uint8_t*)0x7fff001feb2c = t310;
    *(uint8_t*)0x7fff001feb2b = t311;
    *(uint8_t*)0x7fff001feb2a = t312;
    *(uint8_t*)0x7fff001feb29 = t313;
    *(uint64_t*)0x7fff001feb28 = v3293;

    // 0x140f4faf1: mov qword ptr [rbp - 0x1b0], rcx
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v3306;

    // 0x140f4fb00: mov qword ptr [rbp - 0x200], rcx
    *(uint8_t*)0x7fff001fec37 = 0x0;
    *(uint8_t*)0x7fff001fec36 = 0x0;
    *(uint8_t*)0x7fff001fec35 = 0x0;
    *(uint8_t*)0x7fff001fec34 = 0x0;
    *(uint8_t*)0x7fff001fec33 = 0x0;
    *(uint8_t*)0x7fff001fec32 = 0x0;
    *(uint8_t*)0x7fff001fec31 = 0x0;
    *(uint64_t*)0x7fff001fec30 = v3319;

    // 0x140f4fb42: movzx edx, bx
    *(bytes<0>*)<sym> = t314;
    *(bytes<0>*)<sym> = t315;

    // 0x140f4fb4f: mov qword ptr [rbp - 0x300], r12
    *(uint8_t*)0x7fff001feb37 = 0x0;
    *(uint8_t*)0x7fff001feb36 = 0x0;
    *(uint8_t*)0x7fff001feb35 = 0x7f;
    *(uint8_t*)0x7fff001feb34 = 0xff;
    *(uint8_t*)0x7fff001feb33 = 0x0;
    *(uint8_t*)0x7fff001feb32 = 0x1f;
    *(uint8_t*)0x7fff001feb31 = 0xee;
    *(uint64_t*)0x7fff001feb30 = v2673;

    // 0x140f4fc4a: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v3662;

    // 0x140f4fc5f: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v3677;

    // 0x140f4fc66: mov eax, ebx
    *(bytes<0>*)<sym> = t316;

    // 0x140f4fc68: shr eax, 0xe
    *(bytes<0>*)<sym> = t317;

    // 0x140f4fc6b: mov edx, ebx
    *(bytes<0>*)<sym> = t316;

    // 0x140f4fc73: cmp dl, 0x65
    *(bytes<0>*)<sym> = t318;

    // 0x140f4fc79: mov esi, ebx
    *(bytes<0>*)<sym> = t316;

    // 0x140f4fc7b: shr esi, 7
    *(bytes<0>*)<sym> = t319;

    // 0x140f4fc81: test sil, 0x7f
    *(bytes<0>*)<sym> = t320;

    // 0x140f4fca0: shr ebx, 0xf
    *(bytes<0>*)<sym> = t321;

    // 0x140f4fcb9: movzx eax, cl
    *(bytes<0>*)<sym> = t322;
    *(bytes<0>*)<sym> = t323;

    // 0x140f4fcc1: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t324;
    *(uint8_t*)0x7fff001fedb6 = t325;
    *(uint8_t*)0x7fff001fedb5 = t326;
    *(uint8_t*)0x7fff001fedb4 = t327;
    *(uint8_t*)0x7fff001fedb3 = t328;
    *(uint8_t*)0x7fff001fedb2 = t329;
    *(uint8_t*)0x7fff001fedb1 = t330;
    *(uint64_t*)0x7fff001fedb0 = v3874;

    // 0x140f4fcc5: and edx, 1
    *(bytes<0>*)<sym> = t331;

    // 0x140f4fd25: mov qword ptr [rbp - 0x140], rsi
    *(uint64_t*)0x7fff001fecf0 = v3986;

    // 0x140f4fd74: mov qword ptr [rbp - 0x90], rax
    *(uint64_t*)0x7fff001feda0 = v4074;

    // 0x140f4fd87: mov qword ptr [rbp - 0xc0], rdi
    *(uint64_t*)0x7fff001fed70 = v4097;

    // 0x140f4fe15: and r8d, 1
    *(bytes<0>*)<sym> = t331;

    // 0x140f4fe19: imul r8d, edi
    *(bytes<0>*)<sym> = t332;

    // 0x140f4fe1d: add eax, r8d
    *(bytes<0>*)<sym> = t333;

    // 0x140f4fe20: add eax, 0xeee20dc7
    *(bytes<0>*)<sym> = t334;

    // 0x140f4fe29: mov dword ptr [rcx + r12], eax
    *(uint8_t*)0x7fff001feb03 = t335;
    *(uint8_t*)0x7fff001feb02 = t336;
    *(uint8_t*)0x7fff001feb01 = t337;
    *(uint32_t*)0x7fff001feb00 = v4295;

    // 0x140f4fe69: cmp r9, 0x10
    *(bytes<0>*)<sym> = t338;

    // 0x140f4fe6d: mov r10d, ecx
    *(bytes<0>*)<sym> = t339;

    // 0x140f4fe70: adc r10d, 0
    *(bytes<0>*)<sym> = t340;

    // 0x140f4fe9a: cmp rax, 0x20
    *(bytes<0>*)<sym> = t341;

    // 0x140f4fe9e: mov r9d, ecx
    *(bytes<0>*)<sym> = t339;

    // 0x140f4fea1: adc r9d, 0
    *(bytes<0>*)<sym> = t342;

    // 0x140f4fec6: cmp rax, r8
    *(bytes<0>*)<sym> = t343;

    // 0x140f4fec9: mov r8d, ecx
    *(bytes<0>*)<sym> = t339;

    // 0x140f4fecc: adc r8d, 0
    *(bytes<0>*)<sym> = t344;

    // 0x140f4fef1: cmp rax, 0x3c
    *(bytes<0>*)<sym> = t345;

    // 0x140f4fef5: adc ecx, 0
    *(bytes<0>*)<sym> = t346;

    // 0x140f4ff0d: movups xmmword ptr [rax + r12], xmm1
    *(uint8_t*)0x7fff001feb0f = 0x0;
    *(uint8_t*)0x7fff001feb0e = 0x0;
    *(uint8_t*)0x7fff001feb0d = 0x0;
    *(uint8_t*)0x7fff001feb0c = 0x0;
    *(uint8_t*)0x7fff001feb0b = 0x0;
    *(uint8_t*)0x7fff001feb0a = 0x0;
    *(uint8_t*)0x7fff001feb09 = 0x0;
    *(uint8_t*)0x7fff001feb08 = 0x0;
    *(uint128_t*)0x7fff001feb00 = 0x0;

    // 0x140f4ff59: mov qword ptr [rbp - 0x2c0], rax
    *(uint8_t*)0x7fff001feb77 = 0x0;
    *(uint8_t*)0x7fff001feb76 = 0x0;
    *(uint8_t*)0x7fff001feb75 = 0x0;
    *(uint8_t*)0x7fff001feb74 = 0x0;
    *(uint8_t*)0x7fff001feb73 = 0x0;
    *(uint8_t*)0x7fff001feb72 = 0x0;
    *(uint8_t*)0x7fff001feb71 = 0x0;
    *(uint64_t*)0x7fff001feb70 = v4815;

    // 0x140f4ff60: mov qword ptr [r9 + r12], rax
    *(uint64_t*)0x7fff001feb00 = v4815;

    // 0x140f4ffad: mov qword ptr [rbp - 0x1a8], rax
    *(uint64_t*)0x7fff001fec88 = v4914;

    // 0x140f4ffbc: mov qword ptr [rbp - 0x2e8], r12
    *(uint8_t*)0x7fff001feb4f = 0x0;
    *(uint8_t*)0x7fff001feb4e = 0x0;
    *(uint8_t*)0x7fff001feb4d = 0x7f;
    *(uint8_t*)0x7fff001feb4c = 0xff;
    *(uint8_t*)0x7fff001feb4b = 0x0;
    *(uint8_t*)0x7fff001feb4a = 0x1f;
    *(uint8_t*)0x7fff001feb49 = 0xeb;
    *(uint64_t*)0x7fff001feb48 = v4931;

    // 0x140f50016: mov qword ptr [rbp - 0x2e0], rsi
    *(uint8_t*)0x7fff001feb57 = 0x0;
    *(uint8_t*)0x7fff001feb56 = 0x0;
    *(uint8_t*)0x7fff001feb55 = 0x0;
    *(uint8_t*)0x7fff001feb54 = 0x0;
    *(uint8_t*)0x7fff001feb53 = 0x0;
    *(uint8_t*)0x7fff001feb52 = 0x0;
    *(uint8_t*)0x7fff001feb51 = 0x0;
    *(uint64_t*)0x7fff001feb50 = v5031;

    // 0x140f50082: cmp rsi, rdi
    *(bytes<0>*)<sym> = v5151;

    // 0x140f5008b: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140f500b7: mov qword ptr [rbp - 0x198], rdx
    *(uint64_t*)0x7fff001fec98 = v5226;

    // 0x140f50170: mov qword ptr [rbp - 0x2d8], r10
    *(uint8_t*)0x7fff001feb5f = 0xe5;
    *(uint8_t*)0x7fff001feb5e = 0xed;
    *(uint8_t*)0x7fff001feb5d = 0x4c;
    *(uint8_t*)0x7fff001feb5c = 0xf;
    *(uint8_t*)0x7fff001feb5b = 0x95;
    *(uint8_t*)0x7fff001feb5a = 0x73;
    *(uint8_t*)0x7fff001feb59 = 0x40;
    *(uint64_t*)0x7fff001feb58 = v5461;

    // 0x140f50186: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xa7be0f1cac81db7b;

    // 0x140f5018f: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v5504;

    // 0x140f501cf: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xb490a2b4d9f9b038;

    // 0x140f50219: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xae5568c4615cf840;

    // 0x140f50229: mov dword ptr [rbp - 0x120], ecx
    *(uint32_t*)0x7fff001fed10 = 0x0;

    // 0x140f50234: mov qword ptr [rbp - 0x2f0], rax
    *(uint8_t*)0x7fff001feb47 = 0x0;
    *(uint8_t*)0x7fff001feb46 = 0x0;
    *(uint8_t*)0x7fff001feb45 = 0x0;
    *(uint8_t*)0x7fff001feb44 = 0x0;
    *(uint8_t*)0x7fff001feb43 = 0x0;
    *(uint8_t*)0x7fff001feb42 = 0x0;
    *(uint8_t*)0x7fff001feb41 = 0x0;
    *(uint64_t*)0x7fff001feb40 = v5687;

    // 0x140f5023f: mov qword ptr [rbp - 0x48], r9
    *(uint64_t*)0x7fff001fede8 = v5705;

    // 0x140f50269: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v5746;

    // 0x140f5028f: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v5800;

    // 0x140f502ab: cmp dl, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x140f502b2: cmp r9b, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x140f502cb: mov qword ptr [rbp - 0xb8], rdx
    *(uint64_t*)0x7fff001fed78 = v5908;

    // 0x140f502e0: mov qword ptr [rbp - 0xa8], rax
    *(uint64_t*)0x7fff001fed88 = v5937;

    // 0x140f50304: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint64_t*)0x7fff001fece8 = v5998;

    // 0x140f50314: mov qword ptr [rbp - 0xb0], rax
    *(uint64_t*)0x7fff001fed80 = v6020;

    // 0x140f50329: mov qword ptr [rbp - 0x98], rax
    *(uint64_t*)0x7fff001fed98 = v6049;

    // 0x140f50337: cmp r9b, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x140f50348: cmp bl, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x140f50353: mov dword ptr [rbp - 0x1ec], ebx
    *(uint8_t*)0x7fff001fec47 = 0x0;
    *(uint8_t*)0x7fff001fec46 = 0x0;
    *(uint8_t*)0x7fff001fec45 = 0x0;
    *(uint8_t*)0x7fff001fec44 = 0x0;
    *(uint32_t*)0x7fff001fec44 = 0x0;

    // 0x140f50394: cmp bl, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x140f503a3: cmp al, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x140f50409: mov dword ptr [rbp - 0x130], eax
    *(uint32_t*)0x7fff001fed00 = 0x0;

    // 0x140f5040f: cmp al, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x140f50416: cmp bl, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x140f50424: mov dword ptr [rbp - 0x118], ebx
    *(uint32_t*)0x7fff001fed18 = 0x0;

    // 0x140f50460: mov dword ptr [rbp - 0x188], edi
    *(uint32_t*)0x7fff001feca8 = 0x0;

    // 0x140f5046c: mov dword ptr [rbp - 0x180], edi
    *(uint32_t*)0x7fff001fecb0 = 0x0;

    // 0x140f5047e: mov qword ptr [rbp - 0x68], rdi
    *(uint64_t*)0x7fff001fedc8 = v6602;

    // 0x140f50490: mov qword ptr [rbp - 0xe8], rsi
    *(uint64_t*)0x7fff001fed48 = v6631;

    // 0x140f504a1: cmp bl, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x140f504ad: mov qword ptr [rbp - 0x288], rax
    *(uint8_t*)0x7fff001febaf = 0x0;
    *(uint8_t*)0x7fff001febae = 0x0;
    *(uint8_t*)0x7fff001febad = 0x0;
    *(uint8_t*)0x7fff001febac = 0x0;
    *(uint8_t*)0x7fff001febab = 0x0;
    *(uint8_t*)0x7fff001febaa = 0x0;
    *(uint8_t*)0x7fff001feba9 = 0x0;
    *(uint64_t*)0x7fff001feba8 = v6684;

    // 0x140f504b4: cmp al, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x140f504be: mov qword ptr [rbp - 0x280], r8
    *(uint8_t*)0x7fff001febb7 = 0x0;
    *(uint8_t*)0x7fff001febb6 = 0x0;
    *(uint8_t*)0x7fff001febb5 = 0x0;
    *(uint8_t*)0x7fff001febb4 = 0x0;
    *(uint8_t*)0x7fff001febb3 = 0x0;
    *(uint8_t*)0x7fff001febb2 = 0x0;
    *(uint8_t*)0x7fff001febb1 = 0x0;
    *(uint64_t*)0x7fff001febb0 = v6718;

    // 0x140f50520: cmp r9b, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x140f5052d: mov qword ptr [rbp - 0x168], rax
    *(uint64_t*)0x7fff001fecc8 = v6873;

    // 0x140f50534: cmp al, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x140f5053e: mov qword ptr [rbp - 0x160], r8
    *(uint64_t*)0x7fff001fecd0 = v6907;

    // 0x140f50585: cmp r15b, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x140f50593: mov qword ptr [rbp - 0x178], r9
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v7019;

    // 0x140f5059a: cmp r9b, r15b
    *(bytes<0>*)<sym> = 0x0;

    // 0x140f505a3: mov qword ptr [rbp - 0x2b8], rax
    *(uint8_t*)0x7fff001feb7f = 0x0;
    *(uint8_t*)0x7fff001feb7e = 0x0;
    *(uint8_t*)0x7fff001feb7d = 0x0;
    *(uint8_t*)0x7fff001feb7c = 0x0;
    *(uint8_t*)0x7fff001feb7b = 0x0;
    *(uint8_t*)0x7fff001feb7a = 0x0;
    *(uint8_t*)0x7fff001feb79 = 0x0;
    *(uint64_t*)0x7fff001feb78 = v7053;

    // 0x140f505f9: mov qword ptr [rbp - 0x20], r12
    *(uint64_t*)0x7fff001fee10 = v5720;

    // 0x140f5062a: cmp r9b, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x140f50639: mov qword ptr [rbp - 0x278], r10
    *(uint8_t*)0x7fff001febbf = 0x0;
    *(uint8_t*)0x7fff001febbe = 0x0;
    *(uint8_t*)0x7fff001febbd = 0x0;
    *(uint8_t*)0x7fff001febbc = 0x0;
    *(uint8_t*)0x7fff001febbb = 0x0;
    *(uint8_t*)0x7fff001febba = 0x0;
    *(uint8_t*)0x7fff001febb9 = 0x0;
    *(uint64_t*)0x7fff001febb8 = v7259;

    // 0x140f50640: cmp r10b, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x140f5064b: mov qword ptr [rbp - 0x270], rcx
    *(uint8_t*)0x7fff001febc7 = 0x0;
    *(uint8_t*)0x7fff001febc6 = 0x0;
    *(uint8_t*)0x7fff001febc5 = 0x0;
    *(uint8_t*)0x7fff001febc4 = 0x0;
    *(uint8_t*)0x7fff001febc3 = 0x0;
    *(uint8_t*)0x7fff001febc2 = 0x0;
    *(uint8_t*)0x7fff001febc1 = 0x0;
    *(uint64_t*)0x7fff001febc0 = v7293;

    // 0x140f50673: mov qword ptr [rbp - 0x138], rdx
    *(uint64_t*)0x7fff001fecf8 = v7322;

    // 0x140f50699: mov qword ptr [rbp - 0x70], r10
    *(uint64_t*)0x7fff001fedc0 = v7387;

    // 0x140f506cc: mov qword ptr [rbp - 0x170], rbx
    *(uint64_t*)0x7fff001fecc0 = v7453;

    // 0x140f506e7: mov byte ptr [rbp - 4], cl
    *(uint8_t*)0x7fff001fee2c = 0x0;

    // 0x140f50707: cmp r11b, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x140f5070e: cmp cl, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x140f50718: mov dword ptr [rbp - 0x1d8], r15d
    *(uint8_t*)0x7fff001fec5b = 0x0;
    *(uint8_t*)0x7fff001fec5a = 0x0;
    *(uint8_t*)0x7fff001fec59 = 0x0;
    *(uint8_t*)0x7fff001fec58 = 0x0;
    *(uint32_t*)0x7fff001fec58 = 0x0;

    // 0x140f50747: mov qword ptr [rbp - 0xf8], rcx
    *(uint64_t*)0x7fff001fed38 = v7641;

    // 0x140f50751: cmp dil, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x140f5075e: mov dword ptr [rbp - 0x1f4], esi
    *(uint8_t*)0x7fff001fec3f = 0x0;
    *(uint8_t*)0x7fff001fec3e = 0x0;
    *(uint8_t*)0x7fff001fec3d = 0x0;
    *(uint8_t*)0x7fff001fec3c = 0x0;
    *(uint32_t*)0x7fff001fec3c = 0x0;

    // 0x140f50764: cmp sil, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x140f5076c: mov dword ptr [rbp - 0x1f0], eax
    *(uint8_t*)0x7fff001fec43 = 0x0;
    *(uint8_t*)0x7fff001fec42 = 0x0;
    *(uint8_t*)0x7fff001fec41 = 0x0;
    *(uint8_t*)0x7fff001fec40 = 0x0;
    *(uint32_t*)0x7fff001fec40 = 0x0;

    // 0x140f50792: mov qword ptr [rbp - 0x268], rsi
    *(uint8_t*)0x7fff001febcf = 0x0;
    *(uint8_t*)0x7fff001febce = 0x0;
    *(uint8_t*)0x7fff001febcd = 0x0;
    *(uint8_t*)0x7fff001febcc = 0x0;
    *(uint8_t*)0x7fff001febcb = 0x0;
    *(uint8_t*)0x7fff001febca = 0x0;
    *(uint8_t*)0x7fff001febc9 = 0x0;
    *(uint64_t*)0x7fff001febc8 = v7773;

    // 0x140f507c1: cmp sil, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x140f507c7: cmp al, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x140f507d2: mov dword ptr [rbp - 0xd0], eax
    *(uint32_t*)0x7fff001fed60 = 0x0;

    // 0x140f50802: mov qword ptr [rbp - 0x260], rsi
    *(uint8_t*)0x7fff001febd7 = 0x0;
    *(uint8_t*)0x7fff001febd6 = 0x0;
    *(uint8_t*)0x7fff001febd5 = 0x0;
    *(uint8_t*)0x7fff001febd4 = 0x0;
    *(uint8_t*)0x7fff001febd3 = 0x0;
    *(uint8_t*)0x7fff001febd2 = 0x0;
    *(uint8_t*)0x7fff001febd1 = 0x0;
    *(uint64_t*)0x7fff001febd0 = v7959;

    // 0x140f50859: cmp r9b, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x140f50868: mov byte ptr [rbp - 6], sil
    *(uint8_t*)0x7fff001fee2a = 0x0;

    // 0x140f5086c: cmp sil, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x140f50877: mov dword ptr [rbp - 0xf0], ecx
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint32_t*)0x7fff001fed40 = 0x0;

    // 0x140f508e3: mov qword ptr [rbp - 0x100], rdx
    *(uint64_t*)0x7fff001fed30 = v8262;

    // 0x140f508ff: cmp r8b, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x140f5090c: cmp al, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x140f50942: mov qword ptr [rbp - 0x110], r15
    *(uint64_t*)0x7fff001fed20 = v8072;

    // 0x140f50968: mov qword ptr [rbp - 0x290], rsi
    *(uint8_t*)0x7fff001feba7 = 0x0;
    *(uint8_t*)0x7fff001feba6 = 0x0;
    *(uint8_t*)0x7fff001feba5 = 0x0;
    *(uint8_t*)0x7fff001feba4 = 0x0;
    *(uint8_t*)0x7fff001feba3 = 0x0;
    *(uint8_t*)0x7fff001feba2 = 0x0;
    *(uint8_t*)0x7fff001feba1 = 0x0;
    *(uint64_t*)0x7fff001feba0 = v8477;

    // 0x140f50982: mov qword ptr [rbp - 0x158], rdx
    *(uint64_t*)0x7fff001fecd8 = v8510;

    // 0x140f5099c: cmp r14b, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x140f509af: mov dword ptr [rbp - 0x1e0], r15d
    *(uint8_t*)0x7fff001fec53 = 0x0;
    *(uint8_t*)0x7fff001fec52 = 0x0;
    *(uint8_t*)0x7fff001fec51 = 0x0;
    *(uint8_t*)0x7fff001fec50 = 0x0;
    *(uint32_t*)0x7fff001fec50 = 0x0;

    // 0x140f509b6: cmp r15b, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x140f509c1: mov dword ptr [rbp - 0x1dc], esi
    *(uint8_t*)0x7fff001fec57 = 0x0;
    *(uint8_t*)0x7fff001fec56 = 0x0;
    *(uint8_t*)0x7fff001fec55 = 0x0;
    *(uint8_t*)0x7fff001fec54 = 0x0;
    *(uint32_t*)0x7fff001fec54 = 0x0;

    // 0x140f50a01: cmp sil, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x140f50a1b: mov dword ptr [rbp - 0x1e8], edi
    *(uint8_t*)0x7fff001fec4b = 0x0;
    *(uint8_t*)0x7fff001fec4a = 0x0;
    *(uint8_t*)0x7fff001fec49 = 0x0;
    *(uint8_t*)0x7fff001fec48 = 0x0;
    *(uint32_t*)0x7fff001fec48 = 0x0;

    // 0x140f50a21: cmp dil, r14b
    *(bytes<0>*)<sym> = 0x0;

    // 0x140f50a36: mov dword ptr [rbp - 0x1e4], esi
    *(uint8_t*)0x7fff001fec4f = 0x0;
    *(uint8_t*)0x7fff001fec4e = 0x0;
    *(uint8_t*)0x7fff001fec4d = 0x0;
    *(uint8_t*)0x7fff001fec4c = 0x0;
    *(uint32_t*)0x7fff001fec4c = 0x0;

    // 0x140f50a83: mov dword ptr [rbp - 0x1d4], r15d
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x0;
    *(uint8_t*)0x7fff001fec5c = 0x0;
    *(uint32_t*)0x7fff001fec5c = 0x0;

    // 0x140f50a8a: cmp r15b, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x140f50a91: cmp dil, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x140f50aa7: mov dword ptr [rbp - 0x1d0], esi
    *(uint8_t*)0x7fff001fec63 = 0x0;
    *(uint8_t*)0x7fff001fec62 = 0x0;
    *(uint8_t*)0x7fff001fec61 = 0x0;
    *(uint8_t*)0x7fff001fec60 = 0x0;
    *(uint32_t*)0x7fff001fec60 = 0x0;

    // 0x140f50adb: cmp sil, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x140f50af5: mov qword ptr [rbp - 0x2a8], rdi
    *(uint8_t*)0x7fff001feb8f = 0x0;
    *(uint8_t*)0x7fff001feb8e = 0x0;
    *(uint8_t*)0x7fff001feb8d = 0x0;
    *(uint8_t*)0x7fff001feb8c = 0x0;
    *(uint8_t*)0x7fff001feb8b = 0x0;
    *(uint8_t*)0x7fff001feb8a = 0x0;
    *(uint8_t*)0x7fff001feb89 = 0x0;
    *(uint64_t*)0x7fff001feb88 = v9031;

    // 0x140f50afc: cmp dil, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x140f50b14: mov qword ptr [rbp - 0x2a0], rsi
    *(uint8_t*)0x7fff001feb97 = 0x0;
    *(uint8_t*)0x7fff001feb96 = 0x0;
    *(uint8_t*)0x7fff001feb95 = 0x0;
    *(uint8_t*)0x7fff001feb94 = 0x0;
    *(uint8_t*)0x7fff001feb93 = 0x0;
    *(uint8_t*)0x7fff001feb92 = 0x0;
    *(uint8_t*)0x7fff001feb91 = 0x0;
    *(uint64_t*)0x7fff001feb90 = v9074;

    // 0x140f50b49: mov qword ptr [rbp - 0x258], r14
    *(uint8_t*)0x7fff001febdf = 0x0;
    *(uint8_t*)0x7fff001febde = 0x0;
    *(uint8_t*)0x7fff001febdd = 0x0;
    *(uint8_t*)0x7fff001febdc = 0x0;
    *(uint8_t*)0x7fff001febdb = 0x0;
    *(uint8_t*)0x7fff001febda = 0x0;
    *(uint8_t*)0x7fff001febd9 = 0x0;
    *(uint64_t*)0x7fff001febd8 = v9131;

    // 0x140f50b85: mov byte ptr [rbp - 5], r12b
    *(uint8_t*)0x7fff001fee2b = 0x0;

    // 0x140f50b89: cmp r12b, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x140f50b90: cmp dil, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x140f50bac: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v9270;

    // 0x140f50bea: mov qword ptr [rbp - 0x2b0], r14
    *(uint8_t*)0x7fff001feb87 = 0x0;
    *(uint8_t*)0x7fff001feb86 = 0x0;
    *(uint8_t*)0x7fff001feb85 = 0x0;
    *(uint8_t*)0x7fff001feb84 = 0x0;
    *(uint8_t*)0x7fff001feb83 = 0x0;
    *(uint8_t*)0x7fff001feb82 = 0x0;
    *(uint8_t*)0x7fff001feb81 = 0x0;
    *(uint64_t*)0x7fff001feb80 = v9356;

    // 0x140f50bf1: cmp r14b, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x140f50bfb: cmp r9b, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x140f50c1b: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v9425;

    // 0x140f50c67: cmp sil, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x140f50c76: mov qword ptr [rbp - 0x110], r8
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v9557;

    // 0x140f50c7d: cmp r8b, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x140f50c95: mov qword ptr [rbp - 0x250], rcx
    *(uint8_t*)0x7fff001febe7 = 0x0;
    *(uint8_t*)0x7fff001febe6 = 0x0;
    *(uint8_t*)0x7fff001febe5 = 0x0;
    *(uint8_t*)0x7fff001febe4 = 0x0;
    *(uint8_t*)0x7fff001febe3 = 0x0;
    *(uint8_t*)0x7fff001febe2 = 0x0;
    *(uint8_t*)0x7fff001febe1 = 0x0;
    *(uint64_t*)0x7fff001febe0 = v9600;

    // 0x140f50d0e: mov qword ptr [rbp - 0x188], rcx
    *(uint8_t*)0x7fff001fecaf = 0xa5;
    *(uint8_t*)0x7fff001fecae = 0x89;
    *(uint8_t*)0x7fff001fecad = 0xb7;
    *(uint8_t*)0x7fff001fecac = 0x7b;
    *(uint8_t*)0x7fff001fecab = 0x6d;
    *(uint8_t*)0x7fff001fecaa = 0x42;
    *(uint8_t*)0x7fff001feca9 = 0xb1;
    *(uint64_t*)0x7fff001feca8 = v9750;

    // 0x140f50d68: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140f50d6f: mov qword ptr [rbp - 0x248], rdi
    *(uint8_t*)0x7fff001febef = 0x0;
    *(uint8_t*)0x7fff001febee = 0x0;
    *(uint8_t*)0x7fff001febed = 0x0;
    *(uint8_t*)0x7fff001febec = 0x0;
    *(uint8_t*)0x7fff001febeb = 0x0;
    *(uint8_t*)0x7fff001febea = 0x0;
    *(uint8_t*)0x7fff001febe9 = 0x0;
    *(uint64_t*)0x7fff001febe8 = v9864;

    // 0x140f50d7a: mov byte ptr [rbp - 2], r12b
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x140f50db9: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140f50dc0: mov qword ptr [rbp - 0x240], rdi
    *(uint8_t*)0x7fff001febf7 = 0x0;
    *(uint8_t*)0x7fff001febf6 = 0x0;
    *(uint8_t*)0x7fff001febf5 = 0x0;
    *(uint8_t*)0x7fff001febf4 = 0x0;
    *(uint8_t*)0x7fff001febf3 = 0x0;
    *(uint8_t*)0x7fff001febf2 = 0x0;
    *(uint8_t*)0x7fff001febf1 = 0x0;
    *(uint64_t*)0x7fff001febf0 = v9958;

    // 0x140f50dca: mov byte ptr [rbp - 3], bl
    *(uint8_t*)0x7fff001fee2d = 0x1;

    // 0x140f50e08: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140f50e0f: mov qword ptr [rbp - 0x100], rdi
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v10057;

    // 0x140f50e1a: mov byte ptr [rbp - 1], dil
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x140f50e6a: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140f50e71: mov qword ptr [rbp - 0x238], rdi
    *(uint8_t*)0x7fff001febff = 0x0;
    *(uint8_t*)0x7fff001febfe = 0x0;
    *(uint8_t*)0x7fff001febfd = 0x0;
    *(uint8_t*)0x7fff001febfc = 0x0;
    *(uint8_t*)0x7fff001febfb = 0x0;
    *(uint8_t*)0x7fff001febfa = 0x0;
    *(uint8_t*)0x7fff001febf9 = 0x0;
    *(uint64_t*)0x7fff001febf8 = v10169;

    // 0x140f50e7c: mov qword ptr [rbp - 0x20], r15
    *(uint64_t*)0x7fff001fee10 = v10182;

    // 0x140f50ebe: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140f50ec5: mov qword ptr [rbp - 0x230], rdi
    *(uint8_t*)0x7fff001fec07 = 0x0;
    *(uint8_t*)0x7fff001fec06 = 0x0;
    *(uint8_t*)0x7fff001fec05 = 0x0;
    *(uint8_t*)0x7fff001fec04 = 0x0;
    *(uint8_t*)0x7fff001fec03 = 0x0;
    *(uint8_t*)0x7fff001fec02 = 0x0;
    *(uint8_t*)0x7fff001fec01 = 0x0;
    *(uint64_t*)0x7fff001fec00 = v10277;

    // 0x140f50ed3: mov dword ptr [rbp - 0x1c8], r8d
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint8_t*)0x7fff001fec68 = 0x1;
    *(uint32_t*)0x7fff001fec68 = 0x1;

    // 0x140f50f18: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140f50f1f: mov qword ptr [rbp - 0x98], rdi
    *(uint64_t*)0x7fff001fed98 = v10383;

    // 0x140f50f2d: mov dword ptr [rbp - 0x1cc], r8d
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x0;
    *(uint8_t*)0x7fff001fec64 = 0x1;
    *(uint32_t*)0x7fff001fec64 = 0x1;

    // 0x140f50f72: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140f50f79: mov qword ptr [rbp - 0x228], rdi
    *(uint8_t*)0x7fff001fec0f = 0x0;
    *(uint8_t*)0x7fff001fec0e = 0x0;
    *(uint8_t*)0x7fff001fec0d = 0x0;
    *(uint8_t*)0x7fff001fec0c = 0x0;
    *(uint8_t*)0x7fff001fec0b = 0x0;
    *(uint8_t*)0x7fff001fec0a = 0x0;
    *(uint8_t*)0x7fff001fec09 = 0x0;
    *(uint64_t*)0x7fff001fec08 = v10489;

    // 0x140f50f87: mov dword ptr [rbp - 0x1bc], r8d
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x1;
    *(uint32_t*)0x7fff001fec74 = 0x1;

    // 0x140f50fc9: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140f50fcf: mov qword ptr [rbp - 0x220], rdx
    *(uint8_t*)0x7fff001fec17 = 0x0;
    *(uint8_t*)0x7fff001fec16 = 0x0;
    *(uint8_t*)0x7fff001fec15 = 0x0;
    *(uint8_t*)0x7fff001fec14 = 0x0;
    *(uint8_t*)0x7fff001fec13 = 0x0;
    *(uint8_t*)0x7fff001fec12 = 0x0;
    *(uint8_t*)0x7fff001fec11 = 0x0;
    *(uint64_t*)0x7fff001fec10 = v10593;

    // 0x140f50fdd: mov dword ptr [rbp - 0x1c0], r8d
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint8_t*)0x7fff001fec70 = 0x1;
    *(uint32_t*)0x7fff001fec70 = 0x1;

    // 0x140f5101c: cmp r8, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140f51022: mov qword ptr [rbp - 0x218], rcx
    *(uint8_t*)0x7fff001fec1f = 0x0;
    *(uint8_t*)0x7fff001fec1e = 0x0;
    *(uint8_t*)0x7fff001fec1d = 0x0;
    *(uint8_t*)0x7fff001fec1c = 0x0;
    *(uint8_t*)0x7fff001fec1b = 0x0;
    *(uint8_t*)0x7fff001fec1a = 0x0;
    *(uint8_t*)0x7fff001fec19 = 0x0;
    *(uint64_t*)0x7fff001fec18 = v10690;

    // 0x140f51031: mov dword ptr [rbp - 0x1c4], ecx
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x1;
    *(uint32_t*)0x7fff001fec6c = 0x1;

    // 0x140f5104f: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v10753;

    // 0x140f510c4: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v10895;

    // 0x140f510ee: cmp r8, rcx
    *(bytes<0>*)<sym> = t347;

    // 0x140f510f8: mov qword ptr [rbp - 0x48], rsi
    *(uint64_t*)0x7fff001fede8 = v10953;

    // 0x140f51137: cmp r9, rcx
    *(bytes<0>*)<sym> = t348;

    // 0x140f5113e: mov ebx, esi
    *(bytes<0>*)<sym> = t349;

    // 0x140f51140: mov dword ptr [rbp - 0x1b8], esi
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint8_t*)0x7fff001fec78 = t350;
    *(uint32_t*)0x7fff001fec78 = t349;

    // 0x140f51172: mov ecx, r11d
    *(bytes<0>*)<sym> = t351;

    // 0x140f5118b: cmp r9, rcx
    *(bytes<0>*)<sym> = t352;

    // 0x140f51192: mov r10d, esi
    *(bytes<0>*)<sym> = t353;

    // 0x140f51195: mov dword ptr [rbp - 0x1b4], esi
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = t354;
    *(uint32_t*)0x7fff001fec7c = t353;

    // 0x140f511cd: mov qword ptr [rbp - 0x68], r15
    *(uint64_t*)0x7fff001fedc8 = v10927;

    // 0x140f51290: mov qword ptr [rbp - 0xb8], r8
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v11445;

    // 0x140f512bc: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v11492;

    // 0x140f51309: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x19dac3a5ed295d5c;

    // 0x140f51348: mov qword ptr [rbp - 0x180], r13
    *(uint8_t*)0x7fff001fecb7 = 0xf1;
    *(uint8_t*)0x7fff001fecb6 = 0xd8;
    *(uint8_t*)0x7fff001fecb5 = 0x95;
    *(uint8_t*)0x7fff001fecb4 = 0x7;
    *(uint8_t*)0x7fff001fecb3 = 0x95;
    *(uint8_t*)0x7fff001fecb2 = 0x4a;
    *(uint8_t*)0x7fff001fecb1 = 0x53;
    *(uint64_t*)0x7fff001fecb0 = v11657;

    // 0x140f5136c: mov qword ptr [rbp - 0xa8], r15
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v11601;

    // 0x140f513b8: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v11811;

    // 0x140f513bf: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = 0x9;
    *(uint8_t*)0x7fff001fedce = 0x93;
    *(uint8_t*)0x7fff001fedcd = 0x32;
    *(uint8_t*)0x7fff001fedcc = 0x78;
    *(uint8_t*)0x7fff001fedcb = 0xf4;
    *(uint8_t*)0x7fff001fedca = 0x99;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v11830;

    // 0x140f513e2: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v11865;

    // 0x140f51470: mov qword ptr [rbp - 0x170], r8
    *(uint8_t*)0x7fff001fecc7 = t355;
    *(uint8_t*)0x7fff001fecc6 = t356;
    *(uint8_t*)0x7fff001fecc5 = t357;
    *(uint8_t*)0x7fff001fecc4 = t358;
    *(uint8_t*)0x7fff001fecc3 = t359;
    *(uint8_t*)0x7fff001fecc2 = t360;
    *(uint8_t*)0x7fff001fecc1 = t361;
    *(uint64_t*)0x7fff001fecc0 = v12019;

    // 0x140f515b8: mov qword ptr [rbp - 0xf8], r11
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v12289;

    // 0x140f516cb: mov qword ptr [rbp - 0x118], r9
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v12621;

    // 0x140f5186b: mov qword ptr [rbp - 0x130], r11
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0xff;
    *(uint8_t*)0x7fff001fed02 = 0xff;
    *(uint8_t*)0x7fff001fed01 = 0xff;
    *(uint64_t*)0x7fff001fed00 = v13237;

    // 0x140f518f8: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v13369;

    // 0x140f51931: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v13358;

    // 0x140f51943: mov qword ptr [rbp - 0x128], r8
    *(uint8_t*)0x7fff001fed0f = 0x8c;
    *(uint8_t*)0x7fff001fed0e = 0x3;
    *(uint8_t*)0x7fff001fed0d = 0xd7;
    *(uint8_t*)0x7fff001fed0c = 0xaa;
    *(uint8_t*)0x7fff001fed0b = 0x73;
    *(uint8_t*)0x7fff001fed0a = 0x1c;
    *(uint8_t*)0x7fff001fed09 = 0x30;
    *(uint64_t*)0x7fff001fed08 = v13460;

    // 0x140f5194d: mov qword ptr [rbp - 0x120], r15
    *(uint8_t*)0x7fff001fed17 = 0x8e;
    *(uint8_t*)0x7fff001fed16 = 0x3f;
    *(uint8_t*)0x7fff001fed15 = 0xc8;
    *(uint8_t*)0x7fff001fed14 = 0xec;
    *(uint8_t*)0x7fff001fed13 = 0xbe;
    *(uint8_t*)0x7fff001fed12 = 0xe0;
    *(uint8_t*)0x7fff001fed11 = 0x49;
    *(uint64_t*)0x7fff001fed10 = v13479;

    // 0x140f519cc: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v13632;

    // 0x140f519d0: mov edx, dword ptr [rbp - 0x1b8]
    *(bytes<0>*)<sym> = t349;

    // 0x140f519dd: and eax, dword ptr [rbp - 0x1b4]
    *(bytes<0>*)<sym> = t362;

    // 0x140f519ed: mov qword ptr [rbp - 0x108], r15
    *(uint8_t*)0x7fff001fed2f = 0x46;
    *(uint8_t*)0x7fff001fed2e = 0x7;
    *(uint8_t*)0x7fff001fed2d = 0x58;
    *(uint8_t*)0x7fff001fed2c = 0x6e;
    *(uint8_t*)0x7fff001fed2b = 0xc9;
    *(uint8_t*)0x7fff001fed2a = 0x71;
    *(uint8_t*)0x7fff001fed29 = 0xa1;
    *(uint64_t*)0x7fff001fed28 = v13683;

    // 0x140f51a34: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v13705;

    // 0x140f51a3c: mov qword ptr [rbp - 0x38], r12
    *(uint64_t*)0x7fff001fedf8 = v13789;

    // 0x140f51a67: mov qword ptr [rbp - 0x80], rsi
    *(uint64_t*)0x7fff001fedb0 = v13869;

    // 0x140f51a9d: mov qword ptr [rbp - 0xd8], rdi
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v13812;

    // 0x140f51ab7: mov qword ptr [rbp - 0x78], rdi
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v13949;

    // 0x140f51b01: mov qword ptr [rbp - 0xe0], r11
    *(uint8_t*)0x7fff001fed57 = 0xd2;
    *(uint8_t*)0x7fff001fed56 = 0xb;
    *(uint8_t*)0x7fff001fed55 = 0x30;
    *(uint8_t*)0x7fff001fed54 = 0x19;
    *(uint8_t*)0x7fff001fed53 = 0x3c;
    *(uint8_t*)0x7fff001fed52 = 0x8d;
    *(uint8_t*)0x7fff001fed51 = 0xd1;
    *(uint64_t*)0x7fff001fed50 = v14089;

    // 0x140f51b0b: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = 0xcc;
    *(uint8_t*)0x7fff001fedfe = 0x33;
    *(uint8_t*)0x7fff001fedfd = 0x10;
    *(uint8_t*)0x7fff001fedfc = 0xcf;
    *(uint8_t*)0x7fff001fedfb = 0xd9;
    *(uint8_t*)0x7fff001fedfa = 0x64;
    *(uint8_t*)0x7fff001fedf9 = 0x58;
    *(uint64_t*)0x7fff001fedf8 = v14108;

    // 0x140f51b91: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v14216;

    // 0x140f51bd1: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x45;
    *(uint8_t*)0x7fff001fedd6 = 0x1c;
    *(uint8_t*)0x7fff001fedd5 = 0x8c;
    *(uint8_t*)0x7fff001fedd4 = 0x5a;
    *(uint8_t*)0x7fff001fedd3 = 0x2d;
    *(uint8_t*)0x7fff001fedd2 = 0x9c;
    *(uint8_t*)0x7fff001fedd1 = 0xc1;
    *(uint64_t*)0x7fff001fedd0 = v14286;

    // 0x140f51be6: mov qword ptr [rbp - 0x190], r8
    *(uint8_t*)0x7fff001feca7 = t363;
    *(uint8_t*)0x7fff001feca6 = t364;
    *(uint8_t*)0x7fff001feca5 = t365;
    *(uint8_t*)0x7fff001feca4 = t366;
    *(uint8_t*)0x7fff001feca3 = t367;
    *(uint8_t*)0x7fff001feca2 = t368;
    *(uint8_t*)0x7fff001feca1 = t369;
    *(uint64_t*)0x7fff001feca0 = v14327;

    // 0x140f51c44: cmp rcx, rsi
    *(bytes<0>*)<sym> = 0xfffffffffffc0001;

    // 0x140f51c4b: cmp rsi, rdi
    *(bytes<0>*)<sym> = v14393;

    // 0x140f51c95: mov qword ptr [rbp - 0x150], rsi
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v14532;

    // 0x140f51cdf: mov qword ptr [rbp - 0xa0], r10
    *(uint8_t*)0x7fff001fed97 = t370;
    *(uint8_t*)0x7fff001fed96 = t371;
    *(uint8_t*)0x7fff001fed95 = t372;
    *(uint8_t*)0x7fff001fed94 = t373;
    *(uint8_t*)0x7fff001fed93 = t374;
    *(uint8_t*)0x7fff001fed92 = t375;
    *(uint8_t*)0x7fff001fed91 = t376;
    *(uint64_t*)0x7fff001fed90 = v14628;

    // 0x140f51fe1: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v15544;

    // 0x140f521e8: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v16178;

    // 0x140f523e8: mov dword ptr [rbp - 0x148], edx
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint32_t*)0x7fff001fece8 = 0x1;

    // 0x140f524f0: mov dword ptr [rbp - 0x4c], esi
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x1;
    *(uint32_t*)0x7fff001fede4 = 0x1;

    // 0x140f525f6: mov dword ptr [rbp - 0x54], eax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x1;
    *(uint32_t*)0x7fff001feddc = 0x1;

    // 0x140f526f4: mov dword ptr [rbp - 0x50], ecx
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint8_t*)0x7fff001fede0 = 0x1;
    *(uint32_t*)0x7fff001fede0 = 0x1;

    // 0x140f527fa: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v18022;

    // 0x140f52900: mov qword ptr [rbp - 0x160], rdx
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v18339;

    // 0x140f52c17: mov dword ptr [rbp - 0x178], r12d
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint32_t*)0x7fff001fecb8 = 0x1;

    // 0x140f52dd2: mov qword ptr [rbp - 0x198], rsi
    *(uint8_t*)0x7fff001fec9f = 0xa2;
    *(uint8_t*)0x7fff001fec9e = 0x8a;
    *(uint8_t*)0x7fff001fec9d = 0x8d;
    *(uint8_t*)0x7fff001fec9c = 0xaf;
    *(uint8_t*)0x7fff001fec9b = 0x7b;
    *(uint8_t*)0x7fff001fec9a = 0xb6;
    *(uint8_t*)0x7fff001fec99 = 0x94;
    *(uint64_t*)0x7fff001fec98 = v19805;

    // 0x140f52e28: mov qword ptr [rbp - 0x1a0], rdi
    *(uint8_t*)0x7fff001fec97 = t377;
    *(uint8_t*)0x7fff001fec96 = t378;
    *(uint8_t*)0x7fff001fec95 = t379;
    *(uint8_t*)0x7fff001fec94 = t380;
    *(uint8_t*)0x7fff001fec93 = t381;
    *(uint8_t*)0x7fff001fec92 = t382;
    *(uint8_t*)0x7fff001fec91 = t383;
    *(uint64_t*)0x7fff001fec90 = v19884;

    // 0x140f52e60: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v19937;

    // 0x140f52e6a: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v19956;

    // 0x140f5336f: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x1;

    // 0x140f5337c: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x1;

    // 0x140f533c5: cmp rax, rdx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140f533d4: cmp r15, rdx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140f53440: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v21817;

    // 0x140f5353e: mov qword ptr [rbp - 0x18], r10
    *(uint64_t*)0x7fff001fee18 = v22155;

    // 0x140f53592: mov qword ptr [rdx + rcx], r14
    *(uint8_t*)0x7fff001feb07 = 0xe5;
    *(uint8_t*)0x7fff001feb06 = 0xed;
    *(uint8_t*)0x7fff001feb05 = 0x4c;
    *(uint8_t*)0x7fff001feb04 = 0xf;
    *(uint8_t*)0x7fff001feb03 = 0x95;
    *(uint8_t*)0x7fff001feb02 = 0x73;
    *(uint8_t*)0x7fff001feb01 = 0x40;
    *(uint64_t*)0x7fff001feb00 = v22241;

    // 0x140f535ae: mov qword ptr [r11], rcx
    *(uint8_t*)0x7fff001fee47 = 0x9;
    *(uint8_t*)0x7fff001fee46 = 0x93;
    *(uint8_t*)0x7fff001fee45 = 0x32;
    *(uint8_t*)0x7fff001fee44 = 0x78;
    *(uint8_t*)0x7fff001fee43 = 0xf4;
    *(uint8_t*)0x7fff001fee42 = 0x99;
    *(uint8_t*)0x7fff001fee41 = 0x0;
    *(uint64_t*)0x7fff001fee40 = v22288;

    // 0x140f535b8: mov qword ptr [r11 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t384;
    *(uint8_t*)0x7fff001fee4e = t385;
    *(uint8_t*)0x7fff001fee4d = t386;
    *(uint8_t*)0x7fff001fee4c = t387;
    *(uint8_t*)0x7fff001fee4b = t388;
    *(uint8_t*)0x7fff001fee4a = t389;
    *(uint8_t*)0x7fff001fee49 = t390;
    *(uint64_t*)0x7fff001fee48 = v22301;

    // 0x140f535c9: mov qword ptr [r11 + 0x10], rcx
    *(uint8_t*)0x7fff001fee57 = 0xd2;
    *(uint8_t*)0x7fff001fee56 = 0xb;
    *(uint8_t*)0x7fff001fee55 = 0x30;
    *(uint8_t*)0x7fff001fee54 = 0x19;
    *(uint8_t*)0x7fff001fee53 = 0x3c;
    *(uint8_t*)0x7fff001fee52 = 0x8d;
    *(uint8_t*)0x7fff001fee51 = 0xd1;
    *(uint64_t*)0x7fff001fee50 = v22330;

    // 0x140f535e0: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0xa4;
    *(uint8_t*)0x7fff001fed6e = 0x48;
    *(uint8_t*)0x7fff001fed6d = 0x96;
    *(uint8_t*)0x7fff001fed6c = 0x93;
    *(uint8_t*)0x7fff001fed6b = 0x87;
    *(uint8_t*)0x7fff001fed6a = 0xd2;
    *(uint8_t*)0x7fff001fed69 = 0x2;
    *(uint64_t*)0x7fff001fed68 = v22361;

    // 0x140f53600: mov qword ptr [rbp - 0x1a8], rcx
    *(uint8_t*)0x7fff001fec8f = t391;
    *(uint8_t*)0x7fff001fec8e = t392;
    *(uint8_t*)0x7fff001fec8d = t393;
    *(uint8_t*)0x7fff001fec8c = t394;
    *(uint8_t*)0x7fff001fec8b = t395;
    *(uint8_t*)0x7fff001fec8a = t396;
    *(uint8_t*)0x7fff001fec89 = t397;
    *(uint64_t*)0x7fff001fec88 = v22396;

    // 0x140f53653: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v22454;

    // 0x140f5365a: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v22470;

    // 0x140f53676: mov qword ptr [r11 + 0x18], rax
    *(uint8_t*)0x7fff001fee5f = 0xcc;
    *(uint8_t*)0x7fff001fee5e = 0x33;
    *(uint8_t*)0x7fff001fee5d = 0x10;
    *(uint8_t*)0x7fff001fee5c = 0xcf;
    *(uint8_t*)0x7fff001fee5b = 0xd9;
    *(uint8_t*)0x7fff001fee5a = 0x64;
    *(uint8_t*)0x7fff001fee59 = 0x58;
    *(uint64_t*)0x7fff001fee58 = v22509;

    // 0x140f5368c: mov qword ptr [rbp - 0x28], r14
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v22534;

    // 0x140f53696: mov qword ptr [rbp - 0x80], r15
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v22555;

    // 0x140f536ee: mov qword ptr [r11 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t398;
    *(uint8_t*)0x7fff001fee76 = t399;
    *(uint8_t*)0x7fff001fee75 = t400;
    *(uint8_t*)0x7fff001fee74 = t401;
    *(uint8_t*)0x7fff001fee73 = t402;
    *(uint8_t*)0x7fff001fee72 = t403;
    *(uint8_t*)0x7fff001fee71 = t404;
    *(uint64_t*)0x7fff001fee70 = v22663;

    // 0x140f536f8: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v22655;

    // 0x140f53751: mov qword ptr [r11 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t405;
    *(uint8_t*)0x7fff001fef2e = t406;
    *(uint8_t*)0x7fff001fef2d = t407;
    *(uint8_t*)0x7fff001fef2c = t408;
    *(uint8_t*)0x7fff001fef2b = t409;
    *(uint8_t*)0x7fff001fef2a = t410;
    *(uint8_t*)0x7fff001fef29 = t411;
    *(uint64_t*)0x7fff001fef28 = v22768;

    // 0x140f53767: mov qword ptr [r11 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = 0xa2;
    *(uint8_t*)0x7fff001fef36 = 0x8a;
    *(uint8_t*)0x7fff001fef35 = 0x8d;
    *(uint8_t*)0x7fff001fef34 = 0xaf;
    *(uint8_t*)0x7fff001fef33 = 0x7b;
    *(uint8_t*)0x7fff001fef32 = 0xb6;
    *(uint8_t*)0x7fff001fef31 = 0x94;
    *(uint64_t*)0x7fff001fef30 = v22799;

    // 0x140f537c3: mov qword ptr [rdi + 0xf8], rdx
    *(uint8_t*)0x7fff001fef3f = t412;
    *(uint8_t*)0x7fff001fef3e = t413;
    *(uint8_t*)0x7fff001fef3d = t414;
    *(uint8_t*)0x7fff001fef3c = t415;
    *(uint8_t*)0x7fff001fef3b = t416;
    *(uint8_t*)0x7fff001fef3a = t417;
    *(uint8_t*)0x7fff001fef39 = t418;
    *(uint64_t*)0x7fff001fef38 = v22891;

    // 0x140f537d9: mov qword ptr [rdi + 0x148], rdx
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x0;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x0;
    *(uint8_t*)0x7fff001fef89 = 0x0;
    *(uint64_t*)0x7fff001fef88 = v22920;

    // 0x140f53807: mov qword ptr [rdi + 0x140], rdx
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint64_t*)0x7fff001fef80 = v22991;

    // 0x140f53814: mov qword ptr [rdi + 0x160], r10
    *(uint8_t*)0x7fff001fefa7 = 0x94;
    *(uint8_t*)0x7fff001fefa6 = 0x7e;
    *(uint8_t*)0x7fff001fefa5 = 0xb;
    *(uint8_t*)0x7fff001fefa4 = 0xad;
    *(uint8_t*)0x7fff001fefa3 = 0xaf;
    *(uint8_t*)0x7fff001fefa2 = 0x6f;
    *(uint8_t*)0x7fff001fefa1 = 0xa;
    *(uint64_t*)0x7fff001fefa0 = v22353;

    // 0x140f53828: mov qword ptr [rdi + 0x168], rdx
    *(uint8_t*)0x7fff001fefaf = 0xa4;
    *(uint8_t*)0x7fff001fefae = 0x48;
    *(uint8_t*)0x7fff001fefad = 0x96;
    *(uint8_t*)0x7fff001fefac = 0x93;
    *(uint8_t*)0x7fff001fefab = 0x87;
    *(uint8_t*)0x7fff001fefaa = 0xd2;
    *(uint8_t*)0x7fff001fefa9 = 0x2;
    *(uint64_t*)0x7fff001fefa8 = v23047;

    // 0x140f5383c: mov qword ptr [rdi + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t419;
    *(uint8_t*)0x7fff001fefb6 = t420;
    *(uint8_t*)0x7fff001fefb5 = t421;
    *(uint8_t*)0x7fff001fefb4 = t422;
    *(uint8_t*)0x7fff001fefb3 = t423;
    *(uint8_t*)0x7fff001fefb2 = t424;
    *(uint8_t*)0x7fff001fefb1 = t425;
    *(uint64_t*)0x7fff001fefb0 = v23076;

    // 0x140f53843: mov qword ptr [rdi + 0x178], rsi
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint64_t*)0x7fff001fefb8 = v23060;

    // 0x140f5384a: mov qword ptr [rdi + 0x180], r9
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v23068;

    // 0x140f538c4: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = 0x82;
    *(uint8_t*)0x7fff001fefde = 0xf4;
    *(uint8_t*)0x7fff001fefdd = 0x9a;
    *(uint8_t*)0x7fff001fefdc = 0x60;
    *(uint8_t*)0x7fff001fefdb = 0x8e;
    *(uint8_t*)0x7fff001fefda = 0xdf;
    *(uint8_t*)0x7fff001fefd9 = 0x30;
    *(uint64_t*)0x7fff001fefd8 = v23207;
```
