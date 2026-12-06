# Devirtualized pseudocode — chain driver_1403f93c8

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403f93c8` |
| seed | `0x7f15bd8187386589` |
| insns_emulated | `4000` |
| expected_insns | `3982` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x140f5396e` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3708 |
| raw mem_writes | 2316 |
| stmts after lifting | 6024 |
| constant-only writes before fold | 4132 |
| constant-only writes after fold  | 4132 |
| byte-stores coalesced | 224 |
| stmts killed by DCE | 3054 |
| CSE duplicate RHS avoided | 19 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.15 |

## Final register state (meta.final_regs)

```
   rax = 0x3255c3e5580e070a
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
   t50 = concat(0xe7b88457d8dfa9, ((v3755 == 0) ? 0x1 : 0x0))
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
  t159 = concat(0x0, (0x1 & (((v10951 == 1) ? 0x1 : 0x0) & ((v11041 == 1) ? 0x1 : 0x0))))
  t160 = (v11102 ^ v10834)
  t161 = concat(0x0, ((v11147 == 1) ? 0x1 : 0x0))
  t162 = zext<?>(v11151)
  t163 = (v10775 ^ v11161)
  t164 = (v11163 * v11161)
  t165 = (v11174 >> 0x3c)
  t166 = (v11183 >> 0x20)
  t167 = (v11185 >> (zext<64>(extract<7:0>(v11176)) & 0x3f))
  t168 = (v11192 ^ v11170)
  t169 = (v11199 * v11161)
  t170 = (v11206 ^ v10834)
  t171 = (v11210 - v10819)
  t172 = (v11217 - v10927)
  t173 = (v11246 + v11238)
  t174 = zext<?>(v11444)
  t175 = zext<?>(v11447)
  t176 = (v11248 * v11448)
  t177 = (v11225 + v11466)
  t178 = (v11481 + v10819)
  t179 = (v11485 - v11483)
  t180 = (v11688 - v11466)
  t181 = (v11712 + v11704)
  t182 = (v11753 - v11745)
  t183 = (v11763 + v11481)
  t184 = (v11795 + v11787)
  t185 = concat(extract<63:8>(v11805), 0x0)
  t186 = (v11854 - v11852)
  t187 = (v11864 | v11866)
  t188 = (v11856 * v11868)
  t189 = (v11899 * v11852)
  t190 = (v11901 - v11886)
  t191 = (v11923 - v11852)
  t192 = (v11886 + v11852)
  t193 = (v11930 - v11886)
  t194 = (v11964 + v11956)
  t195 = zext<?>(v13655)
  t196 = zext<?>(v13658)
  t197 = zext<?>(v13668)
  t198 = zext<?>(v13676)
  t199 = zext<?>(v13703)
  t200 = (v13737 * v13711)
  t201 = (v13729 * v13711)
  t202 = (v13841 - v13810)
  t203 = (v13849 - (v13795 + zext<?>(v13859)))
  t204 = (v13989 - v13810)
  t205 = (v13997 - (v14013 + zext<?>(v14007)))
  t206 = (v14015 - zext<?>(v14025))
  t207 = (v13810 + v13463)
  t208 = ((v14013 + v13482) + zext<?>(v14049))
  t209 = (v14047 + v13688)
  t210 = ((v14055 + v13684) + zext<?>(v14065))
  t211 = (v14071 + zext<?>(v14081))
  t212 = (v14087 + zext<?>(v14097))
  t213 = (v14142 | v11448)
  t214 = (v14231 * v14233)
  t215 = (v14239 * v14233)
  t216 = (v14260 * v14254)
  t217 = (v14262 + v14235)
  t218 = (v14233 * v14258)
  t219 = (v14254 * v14229)
  t220 = (v14274 + v14292)
  t221 = (v14311 + v14278)
  t222 = (v14354 * v14356)
  t223 = (v14241 * v14356)
  t224 = (v14368 * v14362)
  t225 = (v14370 + v14358)
  t226 = (v14356 * v14366)
  t227 = (v14362 * v14352)
  t228 = (v14496 + v14488)
  t229 = (v19646 * v11868)
  t230 = (v19697 - v19654)
  t231 = (v19638 + v19654)
  t232 = (v19725 - v19654)
  t233 = (v19705 + v19642)
  t234 = -(v19753)
  t235 = (v19832 * v19834)
  t236 = (v19840 * v19834)
  t237 = (v19848 * v19842)
  t238 = (v19850 + v19836)
  t239 = (v19834 * v19846)
  t240 = (v19842 * v19830)
  t241 = (v19862 + v14292)
  t242 = (v19870 + v19866)
  t243 = (v22032 * v22040)
  t244 = (v22024 * v22040)
  t245 = (v21992 + v22046)
  t246 = ((v22000 + v22042) + zext<?>(v22052))
  t247 = (v22119 - v22046)
  t248 = (v22127 - (v22042 + zext<?>(v22137)))
  t249 = (v22058 + zext<?>(v22163))
  t250 = (v22260 - v22046)
  t251 = (v22268 - (v22042 + zext<?>(v22278)))
  t252 = (v22284 - zext<?>(v22322))
  t253 = (v22180 + zext<?>(v22361))
  t254 = -(v22386)
  t255 = (v23286 * v11448)
  t256 = (v23276 - v23288)
  t257 = (v23300 + v23292)
  t258 = (v23246 + v23314)
  t259 = (v23334 + v23284)
  t260 = (v23370 + v23288)
  t261 = extract<63:56>(v2048)
  t262 = extract<55:48>(v2048)
  t263 = extract<47:40>(v2048)
  t264 = extract<39:32>(v2048)
  t265 = extract<31:24>(v2048)
  t266 = extract<23:16>(v2048)
  t267 = extract<15:8>(v2048)
  t268 = extract<63:56>(v2050)
  t269 = extract<55:48>(v2050)
  t270 = extract<47:40>(v2050)
  t271 = extract<39:32>(v2050)
  t272 = extract<31:24>(v2050)
  t273 = extract<23:16>(v2050)
  t274 = extract<15:8>(v2050)
  t275 = extract<63:56>(v2054)
  t276 = extract<55:48>(v2054)
  t277 = extract<47:40>(v2054)
  t278 = extract<39:32>(v2054)
  t279 = extract<31:24>(v2054)
  t280 = extract<23:16>(v2054)
  t281 = extract<15:8>(v2054)
  t282 = extract<63:56>(v2058)
  t283 = extract<55:48>(v2058)
  t284 = extract<47:40>(v2058)
  t285 = extract<39:32>(v2058)
  t286 = extract<31:24>(v2058)
  t287 = extract<23:16>(v2058)
  t288 = extract<15:8>(v2058)
  t289 = extract<63:56>(v2056)
  t290 = extract<55:48>(v2056)
  t291 = extract<47:40>(v2056)
  t292 = extract<39:32>(v2056)
  t293 = extract<31:24>(v2056)
  t294 = extract<23:16>(v2056)
  t295 = extract<15:8>(v2056)
  t296 = extract<63:56>(v2051)
  t297 = extract<55:48>(v2051)
  t298 = extract<47:40>(v2051)
  t299 = extract<39:32>(v2051)
  t300 = extract<31:24>(v2051)
  t301 = extract<23:16>(v2051)
  t302 = extract<15:8>(v2051)
  t303 = extract<63:56>(v2053)
  t304 = extract<55:48>(v2053)
  t305 = extract<47:40>(v2053)
  t306 = extract<39:32>(v2053)
  t307 = extract<31:24>(v2053)
  t308 = extract<23:16>(v2053)
  t309 = extract<15:8>(v2053)
  t310 = extract<63:56>(v2055)
  t311 = extract<55:48>(v2055)
  t312 = extract<47:40>(v2055)
  t313 = extract<39:32>(v2055)
  t314 = extract<31:24>(v2055)
  t315 = extract<23:16>(v2055)
  t316 = extract<15:8>(v2055)
  t317 = extract<63:56>(v2057)
  t318 = extract<55:48>(v2057)
  t319 = extract<47:40>(v2057)
  t320 = extract<39:32>(v2057)
  t321 = extract<31:24>(v2057)
  t322 = extract<23:16>(v2057)
  t323 = extract<15:8>(v2057)
  t324 = extract<63:56>(v2403)
  t325 = extract<55:48>(v2403)
  t326 = extract<47:40>(v2403)
  t327 = extract<39:32>(v2403)
  t328 = extract<31:24>(v2403)
  t329 = extract<23:16>(v2403)
  t330 = extract<15:8>(v2403)
  t331 = extract<63:56>(v2059)
  t332 = extract<55:48>(v2059)
  t333 = extract<47:40>(v2059)
  t334 = extract<39:32>(v2059)
  t335 = extract<31:24>(v2059)
  t336 = extract<23:16>(v2059)
  t337 = extract<15:8>(v2059)
  t338 = extract<63:56>(v2049)
  t339 = extract<55:48>(v2049)
  t340 = extract<47:40>(v2049)
  t341 = extract<39:32>(v2049)
  t342 = extract<31:24>(v2049)
  t343 = extract<23:16>(v2049)
  t344 = extract<15:8>(v2049)
  t345 = extract<63:56>(v3085)
  t346 = extract<55:48>(v3085)
  t347 = extract<47:40>(v3085)
  t348 = extract<39:32>(v3085)
  t349 = extract<31:24>(v3085)
  t350 = extract<23:16>(v3085)
  t351 = extract<15:8>(v3085)
  t352 = extract<63:56>(v3124)
  t353 = extract<55:48>(v3124)
  t354 = extract<47:40>(v3124)
  t355 = extract<39:32>(v3124)
  t356 = extract<31:24>(v3124)
  t357 = extract<23:16>(v3124)
  t358 = extract<15:8>(v3124)
  t359 = extract<63:56>(v3189)
  t360 = extract<55:48>(v3189)
  t361 = extract<47:40>(v3189)
  t362 = extract<39:32>(v3189)
  t363 = extract<31:24>(v3189)
  t364 = extract<23:16>(v3189)
  t365 = extract<15:8>(v3189)
  t366 = extract<63:56>(v3215)
  t367 = extract<55:48>(v3215)
  t368 = extract<47:40>(v3215)
  t369 = extract<39:32>(v3215)
  t370 = extract<31:24>(v3215)
  t371 = extract<23:16>(v3215)
  t372 = extract<15:8>(v3215)
  t373 = extract<63:56>(v3254)
  t374 = extract<55:48>(v3254)
  t375 = extract<47:40>(v3254)
  t376 = extract<39:32>(v3254)
  t377 = extract<31:24>(v3254)
  t378 = extract<23:16>(v3254)
  t379 = extract<15:8>(v3254)
  t380 = extract<63:56>(v3293)
  t381 = extract<55:48>(v3293)
  t382 = extract<47:40>(v3293)
  t383 = extract<39:32>(v3293)
  t384 = extract<31:24>(v3293)
  t385 = extract<23:16>(v3293)
  t386 = extract<15:8>(v3293)
  t387 = extract<15:0>(v3367)
  t388 = zext<?>(v3371)
  t389 = extract<31:0>(v3367)
  t390 = (v3692 >> 0xe)
  t391 = (((extract<7:0>(v3367) + 0x65) & 0x7f) - 0x65)
  t392 = (v3731 >> 0x7)
  t393 = ((extract<7:0>(v3734) + ((v3723 == 1) ? 0x1 : 0x0)) & 0x7f)
  t394 = (extract<31:0>(v3367) >> 0xf)
  t395 = (((extract<7:0>(v3804) ^ (((((extract<7:0>(v3804) ^ ((((((((v3755 == 1) ? 0x1 : 0x0) & ((v3723 == 1) ? 0x1 : 0x0)) | ((v3755 == 0) ? 0x1 : 0x0)) + extract<7:0>(v3695)) - 0x1) & 0x2) >> 0x1)) & extract<7:0>(v3804)) ^ ((((((((v3755 == 1) ? 0x1 : 0x0) & ((v3723 == 1) ? 0x1 : 0x0)) | ((v3755 == 0) ? 0x1 : 0x0)) + extract<7:0>(v3695)) - 0x1) & 0x2) >> 0x1)) ^ 0x1) & ((v3658 == 0) ? 0x1 : 0x0))) & extract<7:0>(v3804)) ^ (((((extract<7:0>(v3804) ^ ((((((((v3755 == 1) ? 0x1 : 0x0) & ((v3723 == 1) ? 0x1 : 0x0)) | ((v3755 == 0) ? 0x1 : 0x0)) + extract<7:0>(v3695)) - 0x1) & 0x2) >> 0x1)) & extract<7:0>(v3804)) ^ ((((((((v3755 == 1) ? 0x1 : 0x0) & ((v3723 == 1) ? 0x1 : 0x0)) | ((v3755 == 0) ? 0x1 : 0x0)) + extract<7:0>(v3695)) - 0x1) & 0x2) >> 0x1)) ^ 0x1) & ((v3658 == 0) ? 0x1 : 0x0)))
  t396 = zext<?>(v3872)
  t397 = extract<63:56>(v3874)
  t398 = extract<55:48>(v3874)
  t399 = extract<47:40>(v3874)
  t400 = extract<39:32>(v3874)
  t401 = extract<31:24>(v3873)
  t402 = extract<23:16>(v3873)
  t403 = extract<15:8>(v3873)
  t404 = (v3873 & 0x1)
  t405 = (v4273 * 0x4eb28172)
  t406 = (0xa034041 + v4281)
  t407 = (v4286 + 0xeee20dc7)
  t408 = extract<31:24>(v4295)
  t409 = extract<23:16>(v4295)
  t410 = extract<15:8>(v4295)
  t411 = (v4377 - 0x10)
  t412 = extract<31:0>(v4368)
  t413 = (v4392 + zext<?>(v4386))
  t414 = (v4483 - 0x20)
  t415 = (v4498 + zext<?>(v4492))
  t416 = (v4570 - v4359)
  t417 = (v4585 + zext<?>(v4579))
  t418 = (v4657 - 0x3c)
  t419 = (extract<31:0>(v4368) + zext<?>(v4666))
  t420 = (v10929 - v10936)
  t421 = (v11019 - v11026)
  t422 = extract<31:0>(v11043)
  t423 = ((v11041 == 1) ? 0x1 : 0x0)
  t424 = extract<31:0>(v10955)
  t425 = (v11125 - v11132)
  t426 = extract<31:0>(v11149)
  t427 = ((v11147 == 1) ? 0x1 : 0x0)
  t428 = (0x1 & (((v10951 == 1) ? 0x1 : 0x0) & ((v11041 == 1) ? 0x1 : 0x0)))
  t429 = zext<?>(v11443)
  t430 = (v11444 & v11151)
  t431 = extract<63:56>(v11448)
  t432 = extract<55:48>(v11448)
  t433 = extract<47:40>(v11448)
  t434 = extract<39:32>(v11448)
  t435 = extract<31:24>(v11447)
  t436 = extract<23:16>(v11447)
  t437 = extract<15:8>(v11447)
  t438 = extract<63:56>(v11833)
  t439 = extract<55:48>(v11833)
  t440 = extract<47:40>(v11833)
  t441 = extract<39:32>(v11833)
  t442 = extract<31:24>(v11833)
  t443 = extract<23:16>(v11833)
  t444 = extract<15:8>(v11833)
  t445 = extract<63:56>(v11868)
  t446 = extract<55:48>(v11868)
  t447 = extract<47:40>(v11868)
  t448 = extract<39:32>(v11868)
  t449 = extract<31:24>(v11868)
  t450 = extract<23:16>(v11868)
  t451 = extract<15:8>(v11868)
  t452 = extract<63:56>(v12022)
  t453 = extract<55:48>(v12022)
  t454 = extract<47:40>(v12022)
  t455 = extract<39:32>(v12022)
  t456 = extract<31:24>(v12022)
  t457 = extract<23:16>(v12022)
  t458 = extract<15:8>(v12022)
  t459 = (v13655 & 0x1)
  t460 = (extract<31:0>(v13666) & extract<31:0>(v11149))
  t461 = (v13668 & v13658)
  t462 = (v13676 | 0x1)
  t463 = extract<63:56>(v13711)
  t464 = extract<55:48>(v13711)
  t465 = extract<47:40>(v13711)
  t466 = extract<39:32>(v13711)
  t467 = extract<31:24>(v13703)
  t468 = extract<23:16>(v13703)
  t469 = extract<15:8>(v13703)
  t470 = extract<63:56>(v13795)
  t471 = extract<55:48>(v13795)
  t472 = extract<47:40>(v13795)
  t473 = extract<39:32>(v13795)
  t474 = extract<31:24>(v13795)
  t475 = extract<23:16>(v13795)
  t476 = extract<15:8>(v13795)
  t477 = extract<63:56>(v14095)
  t478 = extract<55:48>(v14095)
  t479 = extract<47:40>(v14095)
  t480 = extract<39:32>(v14095)
  t481 = extract<31:24>(v14095)
  t482 = extract<23:16>(v14095)
  t483 = extract<15:8>(v14095)
  t484 = extract<63:56>(v14114)
  t485 = extract<55:48>(v14114)
  t486 = extract<47:40>(v14114)
  t487 = extract<39:32>(v14114)
  t488 = extract<31:24>(v14114)
  t489 = extract<23:16>(v14114)
  t490 = extract<15:8>(v14114)
  t491 = extract<63:56>(v14222)
  t492 = extract<55:48>(v14222)
  t493 = extract<47:40>(v14222)
  t494 = extract<39:32>(v14222)
  t495 = extract<31:24>(v14222)
  t496 = extract<23:16>(v14222)
  t497 = extract<15:8>(v14222)
  t498 = extract<63:56>(v14333)
  t499 = extract<55:48>(v14333)
  t500 = extract<47:40>(v14333)
  t501 = extract<39:32>(v14333)
  t502 = extract<31:24>(v14333)
  t503 = extract<23:16>(v14333)
  t504 = extract<15:8>(v14333)
  t505 = extract<63:56>(v14634)
  t506 = extract<55:48>(v14634)
  t507 = extract<47:40>(v14634)
  t508 = extract<39:32>(v14634)
  t509 = extract<31:24>(v14634)
  t510 = extract<23:16>(v14634)
  t511 = extract<15:8>(v14634)
  t512 = extract<63:56>(v19811)
  t513 = extract<55:48>(v19811)
  t514 = extract<47:40>(v19811)
  t515 = extract<39:32>(v19811)
  t516 = extract<31:24>(v19811)
  t517 = extract<23:16>(v19811)
  t518 = extract<15:8>(v19811)
  t519 = extract<63:56>(v19890)
  t520 = extract<55:48>(v19890)
  t521 = extract<47:40>(v19890)
  t522 = extract<39:32>(v19890)
  t523 = extract<31:24>(v19890)
  t524 = extract<23:16>(v19890)
  t525 = extract<15:8>(v19890)
  t526 = extract<63:56>(v22161)
  t527 = extract<55:48>(v22161)
  t528 = extract<47:40>(v22161)
  t529 = extract<39:32>(v22161)
  t530 = extract<31:24>(v22161)
  t531 = extract<23:16>(v22161)
  t532 = extract<15:8>(v22161)
  t533 = extract<63:56>(v22294)
  t534 = extract<55:48>(v22294)
  t535 = extract<47:40>(v22294)
  t536 = extract<39:32>(v22294)
  t537 = extract<31:24>(v22294)
  t538 = extract<23:16>(v22294)
  t539 = extract<15:8>(v22294)
  t540 = extract<63:56>(v22307)
  t541 = extract<55:48>(v22307)
  t542 = extract<47:40>(v22307)
  t543 = extract<39:32>(v22307)
  t544 = extract<31:24>(v22307)
  t545 = extract<23:16>(v22307)
  t546 = extract<15:8>(v22307)
  t547 = extract<63:56>(v22336)
  t548 = extract<55:48>(v22336)
  t549 = extract<47:40>(v22336)
  t550 = extract<39:32>(v22336)
  t551 = extract<31:24>(v22336)
  t552 = extract<23:16>(v22336)
  t553 = extract<15:8>(v22336)
  t554 = extract<63:56>(v22367)
  t555 = extract<55:48>(v22367)
  t556 = extract<47:40>(v22367)
  t557 = extract<39:32>(v22367)
  t558 = extract<31:24>(v22367)
  t559 = extract<23:16>(v22367)
  t560 = extract<15:8>(v22367)
  t561 = extract<63:56>(v22402)
  t562 = extract<55:48>(v22402)
  t563 = extract<47:40>(v22402)
  t564 = extract<39:32>(v22402)
  t565 = extract<31:24>(v22402)
  t566 = extract<23:16>(v22402)
  t567 = extract<15:8>(v22402)
  t568 = extract<63:56>(v22515)
  t569 = extract<55:48>(v22515)
  t570 = extract<47:40>(v22515)
  t571 = extract<39:32>(v22515)
  t572 = extract<31:24>(v22515)
  t573 = extract<23:16>(v22515)
  t574 = extract<15:8>(v22515)
  t575 = extract<63:56>(v22669)
  t576 = extract<55:48>(v22669)
  t577 = extract<47:40>(v22669)
  t578 = extract<39:32>(v22669)
  t579 = extract<31:24>(v22669)
  t580 = extract<23:16>(v22669)
  t581 = extract<15:8>(v22669)
  t582 = extract<63:56>(v22774)
  t583 = extract<55:48>(v22774)
  t584 = extract<47:40>(v22774)
  t585 = extract<39:32>(v22774)
  t586 = extract<31:24>(v22774)
  t587 = extract<23:16>(v22774)
  t588 = extract<15:8>(v22774)
  t589 = extract<63:56>(v22805)
  t590 = extract<55:48>(v22805)
  t591 = extract<47:40>(v22805)
  t592 = extract<39:32>(v22805)
  t593 = extract<31:24>(v22805)
  t594 = extract<23:16>(v22805)
  t595 = extract<15:8>(v22805)
  t596 = extract<63:56>(v22897)
  t597 = extract<55:48>(v22897)
  t598 = extract<47:40>(v22897)
  t599 = extract<39:32>(v22897)
  t600 = extract<31:24>(v22897)
  t601 = extract<23:16>(v22897)
  t602 = extract<15:8>(v22897)
  t603 = extract<63:56>(v22359)
  t604 = extract<55:48>(v22359)
  t605 = extract<47:40>(v22359)
  t606 = extract<39:32>(v22359)
  t607 = extract<31:24>(v22359)
  t608 = extract<23:16>(v22359)
  t609 = extract<15:8>(v22359)
  t610 = extract<63:56>(v23053)
  t611 = extract<55:48>(v23053)
  t612 = extract<47:40>(v23053)
  t613 = extract<39:32>(v23053)
  t614 = extract<31:24>(v23053)
  t615 = extract<23:16>(v23053)
  t616 = extract<15:8>(v23053)
  t617 = extract<63:56>(v23082)
  t618 = extract<55:48>(v23082)
  t619 = extract<47:40>(v23082)
  t620 = extract<39:32>(v23082)
  t621 = extract<31:24>(v23082)
  t622 = extract<23:16>(v23082)
  t623 = extract<15:8>(v23082)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1410921e0: mov rax, qword ptr [r12]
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

    // 0x140f4f956: imul rdx, rsi
    rdx = v2848;

    // 0x140f4f96d: mov rcx, r14
    rcx = v2828;

    // 0x140f4f980: imul rdi, rsi
    rdi = v2897;

    // 0x140f4f99e: mov rcx, r14
    rcx = v2828;

    // 0x140f4f9b5: imul rdi, rsi
    rdi = v2957;

    // 0x140f4f9c9: mov rdi, r10
    rdi = v2794;

    // 0x140f4f9df: imul r14, rsi
    r14 = v3017;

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

    // 0x140f4fce3: add r10, rdi
    r10 = t69;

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

    // 0x140f4ffb4: imul rsi, qword ptr [rbp - 0x38]
    rsi = v4890;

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

    // 0x140f510d8: imul rsi, rcx
    rsi = v10915;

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

    // 0x140f5117a: and bl, cl
    rbx = t159;

    // 0x140f5117c: xor r9, rdx
    r9 = t160;

    // 0x140f5118e: sete sil
    rsi = t161;

    // 0x140f51192: mov r10d, esi
    r10 = t162;

    // 0x140f511a5: xor rdi, rsi
    rdi = t163;

    // 0x140f511a8: imul rdi, rsi
    rdi = t164;

    // 0x140f511ac: mov rcx, rdi
    rcx = v11170;

    // 0x140f511af: shr rcx, 0x3c
    rcx = t165;

    // 0x140f511b3: mov r8, rdi
    r8 = v11170;

    // 0x140f511b6: shr r8, 0x20
    r8 = t166;

    // 0x140f511ba: shr r8, cl
    r8 = t167;

    // 0x140f511bd: xor r8, rdi
    r8 = t168;

    // 0x140f511c0: imul r8, rsi
    r8 = t169;

    // 0x140f511c4: xor r8, rdx
    r8 = t170;

    // 0x140f511c7: sub r8, r14
    r8 = t171;

    // 0x140f511ca: mov rdx, r15
    rdx = v10927;

    // 0x140f511d1: sub r8, r15
    r8 = t172;

    // 0x140f511de: add rdi, r8
    rdi = t173;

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

    // 0x140f51289: movzx r8d, bl
    r8 = t174;

    // 0x140f5128d: and r8d, r10d
    r8 = t175;

    // 0x140f51297: imul rdi, r8
    rdi = t176;

    // 0x140f5129d: mov r8, qword ptr [rbp - 0x78]
    r8 = v3072;

    // 0x140f512a4: lea r10, [rdx + rdi]
    r10 = t177;

    // 0x140f512a8: lea r11, [r10 + r14]
    r11 = t178;

    // 0x140f512b6: sub r9, r11
    r9 = t179;

    // 0x140f512d4: mov rdx, r13
    rdx = v11258;

    // 0x140f512d7: mov r12, r13
    r12 = v11258;

    // 0x140f512da: xor r12, r15
    r12 = v11521;

    // 0x140f512e1: mov rcx, r12
    rcx = v11534;

    // 0x140f512e8: mov r13, r12
    r13 = v11534;

    // 0x140f51326: xor rdx, rbx
    rdx = v11611;

    // 0x140f5132d: mov rcx, rdx
    rcx = v11620;

    // 0x140f51334: mov r13, rdx
    r13 = v11620;

    // 0x140f5134f: mov rcx, r13
    rcx = v11660;

    // 0x140f51359: sub rcx, rdi
    rcx = t180;

    // 0x140f5135c: sub rcx, r9
    rcx = v11696;

    // 0x140f51369: add rax, rcx
    rax = t181;

    // 0x140f51377: add r11, r9
    r11 = v11483;

    // 0x140f5137a: add r11, rax
    r11 = v11737;

    // 0x140f51387: sub rcx, r11
    rcx = t182;

    // 0x140f51391: add r14, r10
    r14 = t183;

    // 0x140f51394: add r14, r9
    r14 = v11771;

    // 0x140f51397: add r14, rax
    r14 = v11779;

    // 0x140f513a4: add rsi, r14
    rsi = t184;

    // 0x140f513a7: mov rax, qword ptr [rbp - 0x80]
    rax = v3874;

    // 0x140f513ab: and al, r8b
    rax = t185;

    // 0x140f513b5: mov rdi, rax
    rdi = v11814;

    // 0x140f513bc: add rsi, rcx
    rsi = v11797;

    // 0x140f513c3: mov rcx, qword ptr [rbp - 0x60]
    rcx = v3085;

    // 0x140f513c7: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v3163;

    // 0x140f513ce: sub rsi, rcx
    rsi = t186;

    // 0x140f513d1: mov rax, qword ptr [rbp - 0xb8]
    rax = v11448;

    // 0x140f513d8: mov r14, qword ptr [rbp - 0xb0]
    r14 = v10895;

    // 0x140f513df: or rax, r14
    rax = t187;

    // 0x140f513e9: imul rsi, rax
    rsi = t188;

    // 0x140f513ed: mov rax, r15
    rax = v11604;

    // 0x140f513f0: or rax, qword ptr [rbp - 0x30]
    rax = v11495;

    // 0x140f513fe: imul rdx, rcx
    rdx = t189;

    // 0x140f51402: sub rdx, rsi
    rdx = t190;

    // 0x140f51409: mov r8, rdx
    r8 = v11913;

    // 0x140f51416: mov r10, qword ptr [rbp - 0x10]
    r10 = v2998;

    // 0x140f5141d: sub rax, rcx
    rax = t191;

    // 0x140f51420: lea rdx, [rsi + rcx]
    rdx = t192;

    // 0x140f51424: sub rax, rsi
    rax = t193;

    // 0x140f51427: add rdx, r8
    rdx = v11938;

    // 0x140f5142a: sub rax, r8
    rax = v11940;

    // 0x140f51437: add rcx, rax
    rcx = t194;

    // 0x140f5143e: mov r8, rcx
    r8 = v11974;

    // 0x140f5144b: mov r9, qword ptr [rbp - 0xf8]
    r9 = v7641;

    // 0x140f51452: mov rdi, r9
    rdi = v11982;

    // 0x140f51455: xor rdi, rax
    rdi = v11980;

    // 0x140f5145c: mov rcx, rdi
    rcx = v11993;

    // 0x140f51463: mov rsi, rdi
    rsi = v11993;

    // 0x140f5146d: add r8, rdx
    r8 = v11948;

    // 0x140f51488: mov rdi, r9
    rdi = v11982;

    // 0x140f5148b: xor rdi, rdx
    rdi = v12052;

    // 0x140f51492: mov rcx, rdi
    rcx = v12063;

    // 0x140f51499: mov rax, rdi
    rax = v12063;

    // 0x140f514c4: mov rdi, r9
    rdi = v11982;

    // 0x140f514c7: xor rdi, rsi
    rdi = v12119;

    // 0x140f514ce: mov rcx, rdi
    rcx = v12130;

    // 0x140f514d5: mov r8, rdi
    r8 = v12130;

    // 0x140f51500: mov r8, r9
    r8 = v11982;

    // 0x140f51503: xor r8, rdi
    r8 = v12186;

    // 0x140f5150a: mov rcx, r8
    rcx = v12197;

    // 0x140f5150d: mov r9, r8
    r9 = v12197;

    // 0x140f5151b: or rsi, rdx
    rsi = v12112;

    // 0x140f51535: or rax, rsi
    rax = v12226;

    // 0x140f51557: mov rdi, rcx
    rdi = v12286;

    // 0x140f5155a: mov r11, rcx
    r11 = v12286;

    // 0x140f5155d: xor rdi, rsi
    rdi = v12288;

    // 0x140f51564: mov rcx, rdi
    rcx = v12301;

    // 0x140f5156b: mov rdx, rdi
    rdx = v12301;

    // 0x140f51582: mov r9, r11
    r9 = v12292;

    // 0x140f51585: xor r9, r8
    r9 = v12337;

    // 0x140f5158c: mov rcx, r9
    rcx = v12348;

    // 0x140f51593: mov rdi, r9
    rdi = v12348;

    // 0x140f515b5: mov r8, r11
    r8 = v12292;

    // 0x140f515bf: xor r8, rsi
    r8 = v12399;

    // 0x140f515c6: mov rcx, r8
    rcx = v12421;

    // 0x140f515cd: mov r9, r8
    r9 = v12421;

    // 0x140f515fb: or rsi, rcx
    rsi = v12452;

    // 0x140f51608: mov r8, r11
    r8 = v12292;

    // 0x140f5160b: xor r8, rdi
    r8 = v12493;

    // 0x140f51612: mov rcx, r8
    rcx = v12504;

    // 0x140f51619: mov r9, r8
    r9 = v12504;

    // 0x140f5163e: or rcx, rsi
    rcx = v12486;

    // 0x140f5166a: mov rax, rcx
    rax = v12618;

    // 0x140f5166d: mov r9, rcx
    r9 = v12618;

    // 0x140f51670: xor rax, rsi
    rax = v12620;

    // 0x140f51677: mov rcx, rax
    rcx = v12633;

    // 0x140f5167e: mov rdx, rax
    rdx = v12633;

    // 0x140f51695: mov r8, r9
    r8 = v12624;

    // 0x140f51698: xor r8, rdi
    r8 = v12669;

    // 0x140f5169f: mov rcx, r8
    rcx = v12680;

    // 0x140f516a6: mov rax, r8
    rax = v12680;

    // 0x140f516c8: mov rdi, r9
    rdi = v12624;

    // 0x140f516d2: xor rdi, rsi
    rdi = v12731;

    // 0x140f516d9: mov rcx, rdi
    rcx = v12753;

    // 0x140f516e0: mov r8, rdi
    r8 = v12753;

    // 0x140f5170e: or rdx, rcx
    rdx = v12784;

    // 0x140f5171b: mov rdi, r9
    rdi = v12624;

    // 0x140f5171e: xor rdi, rsi
    rdi = v12825;

    // 0x140f51725: mov rcx, rdi
    rcx = v12836;

    // 0x140f5172c: mov r8, rdi
    r8 = v12836;

    // 0x140f5174f: or rax, rdx
    rax = v12818;

    // 0x140f5177f: mov rdi, rax
    rdi = v12949;

    // 0x140f51782: xor rdi, rsi
    rdi = v12951;

    // 0x140f51789: mov rcx, rdi
    rcx = v12962;

    // 0x140f51790: mov rdx, rdi
    rdx = v12962;

    // 0x140f517a7: mov r9, rax
    r9 = v12949;

    // 0x140f517aa: xor r9, r8
    r9 = v12998;

    // 0x140f517b1: mov rcx, r9
    rcx = v13009;

    // 0x140f517b8: mov rdi, r9
    rdi = v13009;

    // 0x140f517da: mov r8, rax
    r8 = v12949;

    // 0x140f517dd: xor r8, rsi
    r8 = v13060;

    // 0x140f517e4: mov rcx, r8
    rcx = v13071;

    // 0x140f517eb: mov r9, r8
    r9 = v13071;

    // 0x140f51819: or rsi, rcx
    rsi = v13102;

    // 0x140f51826: xor rax, rdi
    rax = v13143;

    // 0x140f5182d: mov rcx, rax
    rcx = v13152;

    // 0x140f51834: mov r8, rax
    r8 = v13152;

    // 0x140f51857: or rax, rsi
    rax = v13136;

    // 0x140f518ac: mov rax, rbx
    rax = v13302;

    // 0x140f518b2: mov r8, rax
    r8 = v13313;

    // 0x140f518cd: mov r15, rcx
    r15 = v13338;

    // 0x140f518df: mov rdi, qword ptr [rbp - 0x28]
    rdi = v5504;

    // 0x140f518ef: mov rax, rbx
    rax = v13302;

    // 0x140f518f5: mov r11, rax
    r11 = v13372;

    // 0x140f51914: mov r10, qword ptr [rbp - 0x298]
    r10 = v3111;

    // 0x140f5191b: add r11, r10
    r11 = v13377;

    // 0x140f5191e: mov r12, r13
    r12 = v13408;

    // 0x140f51921: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v3098;

    // 0x140f51928: adc r12, rsi
    r12 = v13426;

    // 0x140f5192b: mov rcx, r12
    rcx = v13430;

    // 0x140f5192e: mov rax, rdi
    rax = v13361;

    // 0x140f51939: mov rdi, r11
    rdi = v13418;

    // 0x140f51940: add r8, rdi
    r8 = v13318;

    // 0x140f5194a: adc r15, rcx
    r15 = v13346;

    // 0x140f51970: mov rax, rbx
    rax = v13302;

    // 0x140f51976: mov r15, rax
    r15 = v13515;

    // 0x140f5197f: mov r8, rdi
    r8 = v13459;

    // 0x140f5198a: sbb rbx, rcx
    rbx = v13548;

    // 0x140f5198d: sub r15, rdi
    r15 = v13520;

    // 0x140f51990: sbb r9, rcx
    r9 = v13530;

    // 0x140f519bd: mov rax, qword ptr [rbp - 0x20]
    rax = v10182;

    // 0x140f519c9: mov rcx, rax
    rcx = v13635;

    // 0x140f519d0: mov edx, dword ptr [rbp - 0x1b8]
    rdx = t195;

    // 0x140f519d6: and edx, dword ptr [rbp - 0x38]
    rdx = t196;

    // 0x140f519d9: mov rax, qword ptr [rbp - 0x48]
    rax = v10953;

    // 0x140f519dd: and eax, dword ptr [rbp - 0x1b4]
    rax = t197;

    // 0x140f519e3: and eax, edx
    rax = t198;

    // 0x140f519e5: imul r9, rcx
    r9 = v13566;

    // 0x140f519e9: imul r15, rcx
    r15 = v13558;

    // 0x140f519f4: or eax, r14d
    rax = t199;

    // 0x140f519f7: mov rdi, rax
    rdi = v13704;

    // 0x140f51a10: mov r15, r10
    r15 = v13416;

    // 0x140f51a21: mov rax, r15
    rax = v13747;

    // 0x140f51a27: mov r14, rax
    r14 = v13757;

    // 0x140f51a2a: add rdx, rcx
    rdx = v13749;

    // 0x140f51a31: add r10, rdx
    r10 = v13764;

    // 0x140f51a38: imul r12, rdi
    r12 = t200;

    // 0x140f51a40: imul r11, rdi
    r11 = t201;

    // 0x140f51a44: mov rdi, qword ptr [rbp - 0x10]
    rdi = v2998;

    // 0x140f51a48: mov rax, qword ptr [rbp - 0x78]
    rax = v3072;

    // 0x140f51a4e: add r14, r8
    r14 = v13713;

    // 0x140f51a51: adc r10, rbx
    r10 = v13721;

    // 0x140f51a5b: sub r14, r11
    r14 = t202;

    // 0x140f51a5e: sbb r10, r12
    r10 = t203;

    // 0x140f51a61: mov rsi, qword ptr [rbp - 0x80]
    rsi = v3874;

    // 0x140f51a83: mov rax, r15
    rax = v13747;

    // 0x140f51a89: add rdx, rcx
    rdx = v13895;

    // 0x140f51a8c: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v3098;

    // 0x140f51a97: add rcx, rdx
    rcx = v13908;

    // 0x140f51a9a: mov rdx, rcx
    rdx = v13922;

    // 0x140f51aae: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v11604;

    // 0x140f51abb: add rax, r8
    rax = v13713;

    // 0x140f51abe: adc rdx, rbx
    rdx = v13721;

    // 0x140f51ac8: sub rax, r11
    rax = t204;

    // 0x140f51acb: mov rsi, qword ptr [rbp - 0x38]
    rsi = v13795;

    // 0x140f51acf: sbb rdx, rsi
    rdx = t205;

    // 0x140f51ad2: sub rax, r14
    rax = v14005;

    // 0x140f51ad5: sbb rdx, r10
    rdx = t206;

    // 0x140f51ae0: add r11, qword ptr [rbp - 0x128]
    r11 = t207;

    // 0x140f51ae7: adc rsi, qword ptr [rbp - 0x120]
    rsi = t208;

    // 0x140f51aee: add r11, qword ptr [rbp - 0x108]
    r11 = t209;

    // 0x140f51af5: adc rsi, r9
    rsi = t210;

    // 0x140f51af8: add r11, r14
    r11 = v14063;

    // 0x140f51afb: adc rsi, r10
    rsi = t211;

    // 0x140f51afe: add r11, rax
    r11 = v14079;

    // 0x140f51b08: adc rsi, rdx
    rsi = t212;

    // 0x140f51b0f: mov rax, qword ptr [rbp - 0x30]
    rax = v11495;

    // 0x140f51b13: or rax, qword ptr [rbp - 0xb0]
    rax = v10895;

    // 0x140f51b1a: or rax, rcx
    rax = v14135;

    // 0x140f51b1d: or rax, qword ptr [rbp - 0xb8]
    rax = t213;

    // 0x140f51b24: mov rcx, qword ptr [rbp - 0x248]
    rcx = v9864;

    // 0x140f51b2b: or rcx, rax
    rcx = v14149;

    // 0x140f51b2e: mov rax, qword ptr [rbp - 0x100]
    rax = v10057;

    // 0x140f51b35: or rax, qword ptr [rbp - 0x240]
    rax = v9958;

    // 0x140f51b3c: or rax, rcx
    rax = v14158;

    // 0x140f51b3f: mov rcx, qword ptr [rbp - 0x218]
    rcx = v10690;

    // 0x140f51b46: or rcx, rax
    rcx = v14174;

    // 0x140f51b49: mov rax, qword ptr [rbp - 0x238]
    rax = v10169;

    // 0x140f51b50: or rax, qword ptr [rbp - 0x230]
    rax = v10277;

    // 0x140f51b57: mov rsi, qword ptr [rbp - 0x98]
    rsi = v10383;

    // 0x140f51b5e: or rsi, qword ptr [rbp - 0x228]
    rsi = v10489;

    // 0x140f51b65: or rsi, rcx
    rsi = v14183;

    // 0x140f51b68: or rsi, qword ptr [rbp - 0x220]
    rsi = v14208;

    // 0x140f51b6f: or rsi, rax
    rsi = v14215;

    // 0x140f51b80: mov r8, qword ptr [rbp - 0x190]
    r8 = v3124;

    // 0x140f51b87: imul rcx, r8
    rcx = t214;

    // 0x140f51b8b: mov rdx, rsi
    rdx = v14222;

    // 0x140f51b8e: mov r10, rsi
    r10 = v14222;

    // 0x140f51b98: imul rdx, r8
    rdx = t215;

    // 0x140f51baa: imul rdi, rdx
    rdi = t216;

    // 0x140f51bae: add rdi, rcx
    rdi = t217;

    // 0x140f51bb1: imul r8, rsi
    r8 = t218;

    // 0x140f51bb5: imul rdx, rax
    rdx = t219;

    // 0x140f51bd5: add r8, rax
    r8 = t220;

    // 0x140f51bd8: add r8, rdx
    r8 = t221;

    // 0x140f51bdb: mov r14, qword ptr [rbp - 0x40]
    r14 = v11814;

    // 0x140f51be3: add r8, rdi
    r8 = v14266;

    // 0x140f51bfb: mov r9, qword ptr [rbp - 0x150]
    r9 = v3189;

    // 0x140f51c02: imul rcx, r9
    rcx = t222;

    // 0x140f51c06: imul r10, r9
    r10 = t223;

    // 0x140f51c18: imul rdx, r10
    rdx = t224;

    // 0x140f51c1c: add rdx, rcx
    rdx = t225;

    // 0x140f51c1f: imul r9, rsi
    r9 = t226;

    // 0x140f51c2b: mov rdi, rcx
    rdi = v14386;

    // 0x140f51c2e: or rdi, rsi
    rdi = v14388;

    // 0x140f51c31: add rsi, rcx
    rsi = v14388;

    // 0x140f51c37: add rdi, rcx
    rdi = v14407;

    // 0x140f51c5f: add rdi, r9
    rdi = v14382;

    // 0x140f51c66: add rdi, r8
    rdi = v14473;

    // 0x140f51c69: imul r10, rax
    r10 = t227;

    // 0x140f51c6d: add r10, rdi
    r10 = t228;

    // 0x140f51c70: mov rax, qword ptr [rbp - 0x250]
    rax = v9600;

    // 0x140f51c80: mov rsi, rax
    rsi = v14517;

    // 0x140f51cbd: mov r8, rax
    r8 = v14583;

    // 0x140f51cc0: xor r8, rdi
    r8 = v14590;

    // 0x140f51cc7: mov rcx, r8
    rcx = v14601;

    // 0x140f51cce: mov rsi, r8
    rsi = v14601;

    // 0x140f51cdc: add r10, rdx
    r10 = v14374;

    // 0x140f51cf7: mov r8, rax
    r8 = v14583;

    // 0x140f51cfa: xor r8, rdi
    r8 = v14664;

    // 0x140f51d01: mov rcx, r8
    rcx = v14675;

    // 0x140f51d08: mov rdx, r8
    rdx = v14675;

    // 0x140f51d26: mov r9, rax
    r9 = v14583;

    // 0x140f51d29: xor r9, r8
    r9 = v14722;

    // 0x140f51d30: mov rcx, r9
    rcx = v14733;

    // 0x140f51d37: mov rdi, r9
    rdi = v14733;

    // 0x140f51d62: xor rax, rsi
    rax = v14789;

    // 0x140f51d69: mov rcx, rax
    rcx = v14798;

    // 0x140f51d70: mov r8, rax
    r8 = v14798;

    // 0x140f51d87: or rcx, r10
    rcx = v14764;

    // 0x140f51da1: or rax, rcx
    rax = v14836;

    // 0x140f51da7: mov rcx, qword ptr [rbp - 0x260]
    rcx = v7959;

    // 0x140f51dd1: mov rdi, rcx
    rdi = v14919;

    // 0x140f51dd4: mov rbx, rcx
    rbx = v14919;

    // 0x140f51dd7: xor rdi, rax
    rdi = v14926;

    // 0x140f51dde: mov rcx, rdi
    rcx = v14939;

    // 0x140f51de5: mov rsi, rdi
    rsi = v14939;

    // 0x140f51e00: mov r8, rbx
    r8 = v14930;

    // 0x140f51e03: xor r8, rdi
    r8 = v14979;

    // 0x140f51e0a: mov rcx, r8
    rcx = v14990;

    // 0x140f51e11: mov rax, r8
    rax = v14990;

    // 0x140f51e2f: mov r9, rbx
    r9 = v14930;

    // 0x140f51e32: xor r9, r8
    r9 = v15037;

    // 0x140f51e39: mov rcx, r9
    rcx = v15048;

    // 0x140f51e40: mov rdi, r9
    rdi = v15048;

    // 0x140f51e6b: xor rbx, rsi
    rbx = v15104;

    // 0x140f51e72: mov rcx, rbx
    rcx = v15113;

    // 0x140f51e79: mov r8, rbx
    r8 = v15113;

    // 0x140f51e90: or rcx, r10
    rcx = v15079;

    // 0x140f51eaa: or rax, rcx
    rax = v15151;

    // 0x140f51eb0: mov r14, qword ptr [rbp - 0x258]
    r14 = v9131;

    // 0x140f51ec2: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v9270;

    // 0x140f51ee4: mov r8, r14
    r8 = v15236;

    // 0x140f51ee7: xor r8, rdi
    r8 = v15243;

    // 0x140f51eee: mov rcx, r8
    rcx = v15254;

    // 0x140f51ef5: mov rsi, r8
    rsi = v15254;

    // 0x140f51f10: mov r8, r14
    r8 = v15236;

    // 0x140f51f13: xor r8, rdi
    r8 = v15294;

    // 0x140f51f1a: mov rcx, r8
    rcx = v15305;

    // 0x140f51f21: mov r9, r8
    r9 = v15305;

    // 0x140f51f4c: mov r9, r14
    r9 = v15236;

    // 0x140f51f4f: xor r9, r8
    r9 = v15361;

    // 0x140f51f56: mov rcx, r9
    rcx = v15372;

    // 0x140f51f5d: mov r10, r9
    r10 = v15372;

    // 0x140f51f88: xor r14, r9
    r14 = v15428;

    // 0x140f51f8f: mov rcx, r14
    rcx = v15437;

    // 0x140f51f96: mov r10, r14
    r10 = v15437;

    // 0x140f51fa0: or r8, rdi
    r8 = v15354;

    // 0x140f51fbe: or rcx, r8
    rcx = v15466;

    // 0x140f51fc4: mov rcx, qword ptr [rbp - 0x280]
    rcx = v6718;

    // 0x140f51fd4: mov rdi, qword ptr [rbp - 0x268]
    rdi = v7773;

    // 0x140f52004: mov rsi, rdi
    rsi = v15593;

    // 0x140f52007: xor rsi, r9
    rsi = v15600;

    // 0x140f5200e: mov rcx, rsi
    rcx = v15611;

    // 0x140f52015: mov r8, rsi
    r8 = v15611;

    // 0x140f5202c: mov r11, rdi
    r11 = v15593;

    // 0x140f5202f: xor r11, r10
    r11 = v15647;

    // 0x140f52036: mov rcx, r11
    rcx = v15658;

    // 0x140f5203d: mov rsi, r11
    rsi = v15658;

    // 0x140f5205f: mov r10, rdi
    r10 = v15593;

    // 0x140f52062: xor r10, r9
    r10 = v15709;

    // 0x140f52069: mov rcx, r10
    rcx = v15720;

    // 0x140f52070: mov r11, r10
    r11 = v15720;

    // 0x140f5209e: or r8, rcx
    r8 = v15751;

    // 0x140f520ab: xor rdi, r9
    rdi = v15792;

    // 0x140f520b2: mov rcx, rdi
    rcx = v15801;

    // 0x140f520b9: mov r10, rdi
    r10 = v15801;

    // 0x140f520df: or rcx, r8
    rcx = v15785;

    // 0x140f520e5: mov rcx, qword ptr [rbp - 0x270]
    rcx = v7293;

    // 0x140f52102: mov r10, rsi
    r10 = v15897;

    // 0x140f52105: xor r10, r9
    r10 = v15899;

    // 0x140f5210c: mov rcx, r10
    rcx = v15910;

    // 0x140f52113: mov r8, r10
    r8 = v15910;

    // 0x140f5212a: mov r14, rsi
    r14 = v15897;

    // 0x140f5212d: xor r14, r11
    r14 = v15946;

    // 0x140f52134: mov rcx, r14
    rcx = v15957;

    // 0x140f5213b: mov r10, r14
    r10 = v15957;

    // 0x140f5215d: mov r11, rsi
    r11 = v15897;

    // 0x140f52160: xor r11, r9
    r11 = v16008;

    // 0x140f52167: mov rcx, r11
    rcx = v16019;

    // 0x140f5216e: mov r14, r11
    r14 = v16019;

    // 0x140f5219c: or r9, rcx
    r9 = v16050;

    // 0x140f521a9: xor rsi, r10
    rsi = v16091;

    // 0x140f521b0: mov rcx, rsi
    rcx = v16100;

    // 0x140f521b7: mov r11, rsi
    r11 = v16100;

    // 0x140f521df: or rcx, r9
    rcx = v16084;

    // 0x140f521e5: mov rdi, rdx
    rdi = v16184;

    // 0x140f52208: mov r9, rdx
    r9 = v16216;

    // 0x140f5220b: xor r9, r8
    r9 = v16218;

    // 0x140f52212: mov rcx, r9
    rcx = v16229;

    // 0x140f52219: mov rsi, r9
    rsi = v16229;

    // 0x140f52234: mov r9, rdx
    r9 = v16216;

    // 0x140f52237: xor r9, r8
    r9 = v16269;

    // 0x140f5223e: mov rcx, r9
    rcx = v16280;

    // 0x140f52245: mov r10, r9
    r10 = v16280;

    // 0x140f52270: mov r10, rdx
    r10 = v16216;

    // 0x140f52273: xor r10, r9
    r10 = v16336;

    // 0x140f5227a: mov rcx, r10
    rcx = v16347;

    // 0x140f52281: mov r11, r10
    r11 = v16347;

    // 0x140f522ac: xor rdx, r10
    rdx = v16403;

    // 0x140f522b3: mov rcx, rdx
    rcx = v16412;

    // 0x140f522ba: mov r11, rdx
    r11 = v16412;

    // 0x140f522c4: or r9, r8
    r9 = v16329;

    // 0x140f522e8: or rcx, r9
    rcx = v16441;

    // 0x140f522f9: mov rdi, qword ptr [rbp - 0x148]
    rdi = v5998;

    // 0x140f52300: mov rsi, rdi
    rsi = v16509;

    // 0x140f52303: xor rsi, rax
    rsi = v16507;

    // 0x140f5230a: mov rcx, rsi
    rcx = v16520;

    // 0x140f52311: mov r8, rsi
    r8 = v16520;

    // 0x140f5232c: mov r9, rdi
    r9 = v16509;

    // 0x140f5232f: xor r9, rsi
    r9 = v16560;

    // 0x140f52336: mov rcx, r9
    rcx = v16571;

    // 0x140f5233d: mov rax, r9
    rax = v16571;

    // 0x140f52368: mov r9, rdi
    r9 = v16509;

    // 0x140f5236b: xor r9, r8
    r9 = v16627;

    // 0x140f52372: mov rcx, r9
    rcx = v16638;

    // 0x140f52379: mov r11, r9
    r11 = v16638;

    // 0x140f523a4: xor rdi, r9
    rdi = v16694;

    // 0x140f523ab: mov rcx, rdi
    rcx = v16703;

    // 0x140f523b2: mov r11, rdi
    r11 = v16703;

    // 0x140f523bc: or r8, rsi
    r8 = v16620;

    // 0x140f523e0: or rcx, r8
    rcx = v16732;

    // 0x140f5240a: mov rsi, rdx
    rsi = v16824;

    // 0x140f5240d: xor rsi, r9
    rsi = v16826;

    // 0x140f52414: mov rcx, rsi
    rcx = v16837;

    // 0x140f5241b: mov r8, rsi
    r8 = v16837;

    // 0x140f52432: mov r14, rdx
    r14 = v16824;

    // 0x140f52435: xor r14, r11
    r14 = v16873;

    // 0x140f5243c: mov rcx, r14
    rcx = v16884;

    // 0x140f52443: mov rsi, r14
    rsi = v16884;

    // 0x140f52465: mov r11, rdx
    r11 = v16824;

    // 0x140f52468: xor r11, r9
    r11 = v16935;

    // 0x140f5246f: mov rcx, r11
    rcx = v16946;

    // 0x140f52476: mov r14, r11
    r14 = v16946;

    // 0x140f524a4: or r8, rcx
    r8 = v16977;

    // 0x140f524b1: xor rdx, r9
    rdx = v17018;

    // 0x140f524b8: mov rcx, rdx
    rcx = v17027;

    // 0x140f524bf: mov r11, rdx
    r11 = v17027;

    // 0x140f524e7: or rcx, r8
    rcx = v17011;

    // 0x140f52509: mov r14, rsi
    r14 = v17134;

    // 0x140f5250c: xor r14, r11
    r14 = v17136;

    // 0x140f52513: mov rcx, r14
    rcx = v17147;

    // 0x140f5251a: mov r9, r14
    r9 = v17147;

    // 0x140f5252e: mov r12, rsi
    r12 = v17134;

    // 0x140f52531: xor r12, r15
    r12 = v17176;

    // 0x140f52538: mov rcx, r12
    rcx = v17187;

    // 0x140f5253f: mov r8, r12
    r8 = v17187;

    // 0x140f52571: mov r14, rsi
    r14 = v17134;

    // 0x140f52574: xor r14, r9
    r14 = v17254;

    // 0x140f5257b: mov rcx, r14
    rcx = v17265;

    // 0x140f52582: mov r15, r14
    r15 = v17265;

    // 0x140f52589: shr r15, cl
    r15 = v17280;

    // 0x140f525a3: or r9, r11
    r9 = v17247;

    // 0x140f525b0: xor rsi, r11
    rsi = v17328;

    // 0x140f525b7: mov rcx, rsi
    rcx = v17337;

    // 0x140f525be: mov r14, rsi
    r14 = v17337;

    // 0x140f525eb: or rcx, r9
    rcx = v17321;

    // 0x140f5260d: mov rdi, qword ptr [rbp - 0x290]
    rdi = v8477;

    // 0x140f52614: mov rsi, rdi
    rsi = v17452;

    // 0x140f52617: xor rsi, rdx
    rsi = v17450;

    // 0x140f5261e: mov rcx, rsi
    rcx = v17463;

    // 0x140f52625: mov rax, rsi
    rax = v17463;

    // 0x140f52639: mov r9, rdi
    r9 = v17452;

    // 0x140f5263c: xor r9, r8
    r9 = v17492;

    // 0x140f52643: mov rcx, r9
    rcx = v17503;

    // 0x140f5264a: mov r11, r9
    r11 = v17503;

    // 0x140f5267c: mov r8, rdi
    r8 = v17452;

    // 0x140f5267f: xor r8, rdx
    r8 = v17570;

    // 0x140f52686: mov rcx, r8
    rcx = v17581;

    // 0x140f5268d: mov r9, r8
    r9 = v17581;

    // 0x140f526ae: or rdx, rsi
    rdx = v17563;

    // 0x140f526bb: xor rdi, rsi
    rdi = v17644;

    // 0x140f526c2: mov rcx, rdi
    rcx = v17653;

    // 0x140f526c9: mov r8, rdi
    r8 = v17653;

    // 0x140f526d0: shr r8, cl
    r8 = v17668;

    // 0x140f526ec: or rax, rdx
    rax = v17637;

    // 0x140f526f7: mov rax, qword ptr [rbp - 0x160]
    rax = v6907;

    // 0x140f52714: mov rdx, rax
    rdx = v17751;

    // 0x140f52717: xor rdx, r8
    rdx = v17753;

    // 0x140f5271e: mov rcx, rdx
    rcx = v17764;

    // 0x140f52725: mov rsi, rdx
    rsi = v17764;

    // 0x140f5273c: mov r11, rax
    r11 = v17751;

    // 0x140f5273f: xor r11, r9
    r11 = v17800;

    // 0x140f52746: mov rcx, r11
    rcx = v17811;

    // 0x140f5274d: mov rdx, r11
    rdx = v17811;

    // 0x140f5276f: mov r9, rax
    r9 = v17751;

    // 0x140f52772: xor r9, r8
    r9 = v17862;

    // 0x140f52779: mov rcx, r9
    rcx = v17873;

    // 0x140f52780: mov r11, r9
    r11 = v17873;

    // 0x140f527ae: or rsi, rcx
    rsi = v17904;

    // 0x140f527bb: xor rax, r8
    rax = v17945;

    // 0x140f527c2: mov rcx, rax
    rcx = v17954;

    // 0x140f527c9: mov r9, rax
    r9 = v17954;

    // 0x140f527ef: or rax, rsi
    rax = v17938;

    // 0x140f52822: mov rsi, rdx
    rsi = v18072;

    // 0x140f52825: xor rsi, r9
    rsi = v18074;

    // 0x140f5282c: mov rcx, rsi
    rcx = v18085;

    // 0x140f52833: mov r8, rsi
    r8 = v18085;

    // 0x140f5284a: mov r14, rdx
    r14 = v18072;

    // 0x140f5284d: xor r14, r11
    r14 = v18121;

    // 0x140f52854: mov rcx, r14
    rcx = v18132;

    // 0x140f5285b: mov rsi, r14
    rsi = v18132;

    // 0x140f5287d: mov r11, rdx
    r11 = v18072;

    // 0x140f52880: xor r11, r9
    r11 = v18183;

    // 0x140f52887: mov rcx, r11
    rcx = v18194;

    // 0x140f5288e: mov r14, r11
    r14 = v18194;

    // 0x140f528bc: or r8, rcx
    r8 = v18225;

    // 0x140f528c9: xor rdx, r9
    rdx = v18266;

    // 0x140f528d0: mov rcx, rdx
    rcx = v18275;

    // 0x140f528d7: mov r11, rdx
    r11 = v18275;

    // 0x140f528fa: or rcx, r8
    rcx = v18259;

    // 0x140f52928: mov r11, rdx
    r11 = v18384;

    // 0x140f5292b: xor r11, r9
    r11 = v18386;

    // 0x140f52932: mov rcx, r11
    rcx = v18397;

    // 0x140f52939: mov r8, r11
    r8 = v18397;

    // 0x140f52956: mov r9, rdx
    r9 = v18384;

    // 0x140f52959: xor r9, rax
    r9 = v18444;

    // 0x140f52960: mov rcx, r9
    rcx = v18455;

    // 0x140f52967: mov r11, r9
    r11 = v18455;

    // 0x140f52992: mov r11, rdx
    r11 = v18384;

    // 0x140f52995: xor r11, r9
    r11 = v18511;

    // 0x140f5299c: mov rcx, r11
    rcx = v18522;

    // 0x140f529a3: mov r12, r11
    r12 = v18522;

    // 0x140f529ce: xor rdx, r11
    rdx = v18578;

    // 0x140f529d5: mov rcx, rdx
    rcx = v18587;

    // 0x140f529dc: mov r12, rdx
    r12 = v18587;

    // 0x140f529e6: or r9, rax
    r9 = v18504;

    // 0x140f52a03: or rax, r9
    rax = v18616;

    // 0x140f52a12: mov rax, qword ptr [rbp - 0x2a0]
    rax = v9074;

    // 0x140f52a2f: mov r11, rdx
    r11 = v18699;

    // 0x140f52a32: xor r11, r9
    r11 = v18701;

    // 0x140f52a39: mov rcx, r11
    rcx = v18712;

    // 0x140f52a40: mov rsi, r11
    rsi = v18712;

    // 0x140f52a57: mov rax, rdx
    rax = v18699;

    // 0x140f52a5a: xor rax, r12
    rax = v18748;

    // 0x140f52a61: mov rcx, rax
    rcx = v18759;

    // 0x140f52a68: mov r11, rax
    r11 = v18759;

    // 0x140f52a8a: mov r9, rdx
    r9 = v18699;

    // 0x140f52a8d: xor r9, rax
    r9 = v18810;

    // 0x140f52a94: mov rcx, r9
    rcx = v18821;

    // 0x140f52a9b: mov r12, r9
    r12 = v18821;

    // 0x140f52ac9: or r11, rcx
    r11 = v18852;

    // 0x140f52ad6: xor rdx, rax
    rdx = v18893;

    // 0x140f52add: mov rcx, rdx
    rcx = v18902;

    // 0x140f52ae4: mov r9, rdx
    r9 = v18902;

    // 0x140f52b08: or rax, r11
    rax = v18886;

    // 0x140f52b0f: mov rax, qword ptr [rbp - 0x2b8]
    rax = v7053;

    // 0x140f52b32: mov r11, rax
    r11 = v19000;

    // 0x140f52b35: xor r11, rdx
    r11 = v19002;

    // 0x140f52b3c: mov rcx, r11
    rcx = v19013;

    // 0x140f52b43: mov r12, r11
    r12 = v19013;

    // 0x140f52b60: mov r11, rax
    r11 = v19000;

    // 0x140f52b63: xor r11, rdi
    r11 = v19060;

    // 0x140f52b6a: mov rcx, r11
    rcx = v19071;

    // 0x140f52b71: mov rdx, r11
    rdx = v19071;

    // 0x140f52b9c: mov rsi, rax
    rsi = v19000;

    // 0x140f52b9f: xor rsi, rdi
    rsi = v19127;

    // 0x140f52ba6: mov rcx, rsi
    rcx = v19138;

    // 0x140f52bad: mov r12, rsi
    r12 = v19138;

    // 0x140f52bd8: xor rax, rdi
    rax = v19194;

    // 0x140f52bdf: mov rcx, rax
    rcx = v19203;

    // 0x140f52be6: mov r12, rax
    r12 = v19203;

    // 0x140f52bf0: or rsi, r11
    rsi = v19120;

    // 0x140f52c0a: or rax, rsi
    rax = v19232;

    // 0x140f52c25: mov rax, qword ptr [rbp - 0x158]
    rax = v9425;

    // 0x140f52c42: mov rdi, rdx
    rdi = v19315;

    // 0x140f52c45: xor rdi, rsi
    rdi = v19317;

    // 0x140f52c4c: mov rcx, rdi
    rcx = v19328;

    // 0x140f52c53: mov rax, rdi
    rax = v19328;

    // 0x140f52c6a: mov rbx, rdx
    rbx = v19315;

    // 0x140f52c6d: xor rbx, rdi
    rbx = v19364;

    // 0x140f52c74: mov rcx, rbx
    rcx = v19375;

    // 0x140f52c7b: mov r11, rbx
    r11 = v19375;

    // 0x140f52c9d: mov rdi, rdx
    rdi = v19315;

    // 0x140f52ca0: xor rdi, rsi
    rdi = v19426;

    // 0x140f52ca7: mov rcx, rdi
    rcx = v19437;

    // 0x140f52cae: mov rbx, rdi
    rbx = v19437;

    // 0x140f52cb5: shr rbx, cl
    rbx = v19452;

    // 0x140f52cdc: or rsi, rcx
    rsi = v19468;

    // 0x140f52ce9: xor rdx, rdi
    rdx = v19509;

    // 0x140f52cf0: mov rcx, rdx
    rcx = v19518;

    // 0x140f52cf7: mov r11, rdx
    r11 = v19518;

    // 0x140f52d1b: or rax, rsi
    rax = v19502;

    // 0x140f52d45: mov rdi, qword ptr [rbp - 0x18]
    rdi = v3202;

    // 0x140f52d49: sub rcx, rdi
    rcx = v19624;

    // 0x140f52d4c: imul rcx, qword ptr [rbp - 0x70]
    rcx = v19630;

    // 0x140f52d51: lea rax, [rdi + rcx]
    rax = v19638;

    // 0x140f52d55: mov r8, qword ptr [rbp - 0x198]
    r8 = v5226;

    // 0x140f52d5f: imul r8, qword ptr [rbp - 0x138]
    r8 = t229;

    // 0x140f52d67: mov rdx, qword ptr [rbp - 0x10]
    rdx = v2998;

    // 0x140f52d7b: or rsi, rdi
    rsi = v19682;

    // 0x140f52d8f: mov rsi, r8
    rsi = v19654;

    // 0x140f52d92: sub rdx, r8
    rdx = t230;

    // 0x140f52d95: add rcx, r8
    rcx = t231;

    // 0x140f52d98: mov rdi, qword ptr [rbp - 0x2c0]
    rdi = v4815;

    // 0x140f52da2: sub rdi, r8
    rdi = t232;

    // 0x140f52da5: add rsi, rax
    rsi = t233;

    // 0x140f52dad: add rcx, rdx
    rcx = v19715;

    // 0x140f52db0: sub rdi, rdx
    rdi = v19733;

    // 0x140f52db3: add rsi, rdx
    rsi = v19741;

    // 0x140f52db6: neg rcx
    rcx = t234;

    // 0x140f52dc1: sub rdi, rcx
    rdi = v19761;

    // 0x140f52dc4: add rsi, rcx
    rsi = v19769;

    // 0x140f52dc7: mov r8, qword ptr [rbp - 0x40]
    r8 = v11814;

    // 0x140f52dcf: add rsi, rdi
    rsi = v19797;

    // 0x140f52de7: mov rdi, qword ptr [rbp - 0x1a0]
    rdi = v3215;

    // 0x140f52dee: imul rcx, rdi
    rcx = t235;

    // 0x140f52df2: mov rbx, qword ptr [rbp - 0x98]
    rbx = v14222;

    // 0x140f52df9: imul rbx, rdi
    rbx = t236;

    // 0x140f52e0b: imul rsi, rbx
    rsi = t237;

    // 0x140f52e0f: add rsi, rcx
    rsi = t238;

    // 0x140f52e12: imul rdi, rdx
    rdi = t239;

    // 0x140f52e16: imul rbx, rax
    rbx = t240;

    // 0x140f52e1a: add rdi, qword ptr [rbp - 0x60]
    rdi = t241;

    // 0x140f52e1e: add rdi, rbx
    rdi = t242;

    // 0x140f52e25: add rdi, rsi
    rdi = v19854;

    // 0x140f52e2f: mov rax, qword ptr [rbp - 0x90]
    rax = v4074;

    // 0x140f52e36: mov rsi, qword ptr [rbp - 0x2c8]
    rsi = v3241;

    // 0x140f52e3d: sub rax, rsi
    rax = v19909;

    // 0x140f52e40: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v4097;

    // 0x140f52e47: mov rdx, qword ptr [rbp - 0x2d0]
    rdx = v3228;

    // 0x140f52e4e: sbb rcx, rdx
    rcx = v19921;

    // 0x140f52e51: mov rdi, qword ptr [rbp - 0x80]
    rdi = v13875;

    // 0x140f52e5d: add rax, rsi
    rax = v19911;

    // 0x140f52e7b: mov r8, qword ptr [rbp - 0x150]
    r8 = v14538;

    // 0x140f52e82: mov rdx, r8
    rdx = v19983;

    // 0x140f52e85: xor rdx, rax
    rdx = v19981;

    // 0x140f52e8c: mov rcx, rdx
    rcx = v19994;

    // 0x140f52e93: mov r12, rdx
    r12 = v19994;

    // 0x140f52ebf: mov rsi, r8
    rsi = v19983;

    // 0x140f52ec2: xor rsi, rax
    rsi = v20043;

    // 0x140f52ec9: mov rcx, rsi
    rcx = v20054;

    // 0x140f52ed0: mov rdx, rsi
    rdx = v20054;

    // 0x140f52eee: mov rdi, r8
    rdi = v19983;

    // 0x140f52ef1: xor rdi, rsi
    rdi = v20101;

    // 0x140f52ef8: mov rcx, rdi
    rcx = v20112;

    // 0x140f52eff: mov rax, rdi
    rax = v20112;

    // 0x140f52f2a: mov rdi, r8
    rdi = v19983;

    // 0x140f52f2d: xor rdi, rdx
    rdi = v20168;

    // 0x140f52f34: mov rcx, rdi
    rcx = v20179;

    // 0x140f52f3b: mov rsi, rdi
    rsi = v20179;

    // 0x140f52f52: or rcx, rbx
    rcx = v20143;

    // 0x140f52f6c: or rax, rcx
    rax = v20217;

    // 0x140f52f8c: mov rsi, r8
    rsi = v20277;

    // 0x140f52f8f: xor rsi, rax
    rsi = v20279;

    // 0x140f52f96: mov rcx, rsi
    rcx = v20290;

    // 0x140f52f9d: mov rdx, rsi
    rdx = v20290;

    // 0x140f52fb8: mov rsi, r8
    rsi = v20277;

    // 0x140f52fbb: xor rsi, rax
    rsi = v20330;

    // 0x140f52fc2: mov rcx, rsi
    rcx = v20341;

    // 0x140f52fc9: mov rdi, rsi
    rdi = v20341;

    // 0x140f52ff4: mov r12, r8
    r12 = v20277;

    // 0x140f52ff7: xor r12, rax
    r12 = v20397;

    // 0x140f52ffe: mov rcx, r12
    rcx = v20408;

    // 0x140f53005: mov rdi, r12
    rdi = v20408;

    // 0x140f53030: xor r8, rdi
    r8 = v20464;

    // 0x140f53037: mov rcx, r8
    rcx = v20473;

    // 0x140f5303e: mov r12, r8
    r12 = v20473;

    // 0x140f53048: or rax, rsi
    rax = v20390;

    // 0x140f53066: or rcx, rax
    rcx = v20502;

    // 0x140f53074: mov rax, qword ptr [rbp - 0xe8]
    rax = v9270;

    // 0x140f53085: mov rdx, r12
    rdx = v20594;

    // 0x140f53092: xor rdx, r8
    rdx = v20598;

    // 0x140f53099: mov rcx, rdx
    rcx = v20607;

    // 0x140f530a0: mov rax, rdx
    rax = v20607;

    // 0x140f530b7: mov rdi, r12
    rdi = v20594;

    // 0x140f530ba: xor rdi, rsi
    rdi = v20643;

    // 0x140f530c1: mov rcx, rdi
    rcx = v20654;

    // 0x140f530c8: mov rdx, rdi
    rdx = v20654;

    // 0x140f530ea: mov rdi, r12
    rdi = v20594;

    // 0x140f530ed: xor rdi, rsi
    rdi = v20705;

    // 0x140f530f4: mov rcx, rdi
    rcx = v20716;

    // 0x140f530fb: mov r8, rdi
    r8 = v20716;

    // 0x140f53129: or rax, rcx
    rax = v20747;

    // 0x140f53136: xor r12, rsi
    r12 = v20788;

    // 0x140f5313d: mov rcx, r12
    rcx = v20797;

    // 0x140f53144: mov rdi, r12
    rdi = v20797;

    // 0x140f53167: or rcx, rax
    rcx = v20781;

    // 0x140f5317a: mov r9, qword ptr [rbp - 0x140]
    r9 = v15550;

    // 0x140f53181: mov rsi, r9
    rsi = v20878;

    // 0x140f53184: xor rsi, rax
    rsi = v20876;

    // 0x140f5318b: mov rcx, rsi
    rcx = v20889;

    // 0x140f53192: mov r12, rsi
    r12 = v20889;

    // 0x140f531b2: mov rsi, r9
    rsi = v20878;

    // 0x140f531b5: xor rsi, rax
    rsi = v20944;

    // 0x140f531bc: mov rcx, rsi
    rcx = v20955;

    // 0x140f531c3: mov rdx, rsi
    rdx = v20955;

    // 0x140f531e1: mov rdi, r9
    rdi = v20878;

    // 0x140f531e4: xor rdi, rsi
    rdi = v21002;

    // 0x140f531eb: mov rcx, rdi
    rcx = v21013;

    // 0x140f531f2: mov rax, rdi
    rax = v21013;

    // 0x140f5321d: xor r9, rsi
    r9 = v21069;

    // 0x140f53224: mov rcx, r9
    rcx = v21078;

    // 0x140f5322b: mov rdi, r9
    rdi = v21078;

    // 0x140f53242: or rcx, r8
    rcx = v21044;

    // 0x140f5325e: or rax, rcx
    rax = v21116;

    // 0x140f53270: mov rax, qword ptr [rbp - 0xd0]
    rax = v16184;

    // 0x140f5328a: and rbx, rax
    rbx = v21214;

    // 0x140f532a1: and rbx, rax
    rbx = v21245;

    // 0x140f532b5: mov r10, rbx
    r10 = v21273;

    // 0x140f532bf: mov rcx, rdi
    rcx = v21282;

    // 0x140f532f1: mov rdx, qword ptr [rbp - 0x168]
    rdx = v18028;

    // 0x140f53313: mov rax, qword ptr [rbp - 0x160]
    rax = v18345;

    // 0x140f5332d: and rax, rdx
    rax = v21449;

    // 0x140f53344: and rdx, rax
    rdx = v21480;

    // 0x140f5335e: and r10, r9
    r10 = v21513;

    // 0x140f53366: mov rax, rdx
    rax = v21506;

    // 0x140f53369: and rax, r9
    rax = v21513;

    // 0x140f53376: and rdi, r9
    rdi = v21293;

    // 0x140f5338a: mov r15, rcx
    r15 = v21589;

    // 0x140f5338d: mov r14, rcx
    r14 = v21589;

    // 0x140f533b5: and r15, r9
    r15 = v21513;

    // 0x140f533be: and rdx, r9
    rdx = v21513;

    // 0x140f5340f: mov rax, rcx
    rax = v21608;

    // 0x140f53415: mov r10, rax
    r10 = v21786;

    // 0x140f5343a: mov rax, rcx
    rax = v21608;

    // 0x140f5344e: mov r8, rax
    r8 = v21823;

    // 0x140f53451: mov rdi, qword ptr [rbp - 0x2f8]
    rdi = v3280;

    // 0x140f53458: add r8, rdi
    r8 = v21859;

    // 0x140f5345b: mov r9, r11
    r9 = v21851;

    // 0x140f5345e: adc r9, qword ptr [rbp - 0xc8]
    r9 = v21871;

    // 0x140f53465: mov r12, r9
    r12 = v21873;

    // 0x140f53468: mov rax, qword ptr [rbp - 0x28]
    rax = v13361;

    // 0x140f53470: mov r13, r8
    r13 = v21863;

    // 0x140f53477: add r10, r13
    r10 = v21791;

    // 0x140f5347a: adc rsi, r12
    rsi = v21805;

    // 0x140f53495: mov rax, rcx
    rax = v21608;

    // 0x140f534a5: mov r14, r13
    r14 = v21891;

    // 0x140f534b1: sbb r15, r12
    r15 = v21956;

    // 0x140f534b4: sub rax, r13
    rax = v21921;

    // 0x140f534b7: sbb rbx, r12
    rbx = v21938;

    // 0x140f534ba: mov rcx, qword ptr [rbp - 0x20]
    rcx = v13635;

    // 0x140f534be: imul rbx, rcx
    rbx = v21974;

    // 0x140f534c2: imul rax, rcx
    rax = v21966;

    // 0x140f534d8: mov rax, qword ptr [rbp - 0x48]
    rax = v13711;

    // 0x140f534dc: imul r9, rax
    r9 = t243;

    // 0x140f534e0: imul r8, rax
    r8 = t244;

    // 0x140f534e4: add r10, r8
    r10 = t245;

    // 0x140f534e7: adc rsi, r9
    rsi = t246;

    // 0x140f53502: mov rax, rdi
    rax = v21861;

    // 0x140f53508: mov rbx, rax
    rbx = v22076;

    // 0x140f5350b: add rdx, rcx
    rdx = v22068;

    // 0x140f53516: add r12, rdx
    r12 = v22083;

    // 0x140f53519: add rbx, r14
    rbx = v22008;

    // 0x140f5351c: adc r12, r15
    r12 = v22016;

    // 0x140f53526: sub rbx, r8
    rbx = t247;

    // 0x140f53529: sbb r12, r9
    r12 = t248;

    // 0x140f5352c: mov rax, qword ptr [rbp - 0xd8]
    rax = v13818;

    // 0x140f5353b: add r10, rbx
    r10 = v22050;

    // 0x140f53542: adc rsi, r12
    rsi = t249;

    // 0x140f5355d: mov rax, rdi
    rax = v21861;

    // 0x140f53563: mov r10, rax
    r10 = v22198;

    // 0x140f53566: add rdx, r13
    rdx = v22190;

    // 0x140f53569: mov rax, qword ptr [rbp - 0xc8]
    rax = v3267;

    // 0x140f53574: add rax, rdx
    rax = v22205;

    // 0x140f53577: add r10, r14
    r10 = v22008;

    // 0x140f5357a: adc rax, r15
    rax = v22016;

    // 0x140f5357d: mov rcx, qword ptr [rbp - 0x2e8]
    rcx = v4931;

    // 0x140f53584: mov rdx, qword ptr [rbp - 0x2e0]
    rdx = v5031;

    // 0x140f5358b: mov r14, qword ptr [rbp - 0x2d8]
    r14 = v5461;

    // 0x140f5359d: sub r10, r8
    r10 = t250;

    // 0x140f535a0: sbb rax, r9
    rax = t251;

    // 0x140f535a3: mov r11, qword ptr [rbp - 0x300]
    r11 = v2673;

    // 0x140f535aa: mov rcx, qword ptr [rbp - 0x68]
    rcx = v11833;

    // 0x140f535b1: mov rcx, qword ptr [rbp - 0x170]
    rcx = v12022;

    // 0x140f535bc: sub r10, rbx
    r10 = v22276;

    // 0x140f535bf: sbb rax, r12
    rax = t252;

    // 0x140f535c2: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v14095;

    // 0x140f535cd: mov rcx, qword ptr [rbp - 0x78]
    rcx = v13955;

    // 0x140f535d9: add r10, qword ptr [rbp - 0x18]
    r10 = v22161;

    // 0x140f535dd: adc rax, rsi
    rax = t253;

    // 0x140f535e7: mov rax, qword ptr [rbp - 0x308]
    rax = v3293;

    // 0x140f535ee: mov rcx, qword ptr [rbp - 0x1a8]
    rcx = v4914;

    // 0x140f535f5: sub rcx, rax
    rcx = t254;

    // 0x140f535fd: add rcx, rax
    rcx = v22386;

    // 0x140f53611: mov rcx, qword ptr [rbp - 0x88]
    rcx = v3662;

    // 0x140f53626: mov rax, rcx
    rax = v22423;

    // 0x140f5362c: mov r14, rax
    r14 = v22433;

    // 0x140f5362f: add rdx, rsi
    rdx = v22425;

    // 0x140f53632: mov r15, rdx
    r15 = v22440;

    // 0x140f5364d: mov rax, rcx
    rax = v22423;

    // 0x140f53657: add rdx, rsi
    rdx = v22452;

    // 0x140f5365e: mov rsi, rax
    rsi = v22460;

    // 0x140f53661: add rsi, qword ptr [rbp - 0x200]
    rsi = v3319;

    // 0x140f53668: mov r9, rdx
    r9 = v22476;

    // 0x140f53672: mov rax, qword ptr [rbp - 0x38]
    rax = v14114;

    // 0x140f5367a: mov rax, qword ptr [rbp - 0x28]
    rax = v13361;

    // 0x140f5367e: mov r8, rax
    r8 = v22528;

    // 0x140f53689: add r14, rax
    r14 = v22536;

    // 0x140f53690: mov r12, rax
    r12 = v22536;

    // 0x140f536a4: mov rax, rcx
    rax = v22423;

    // 0x140f536aa: mov r15, rax
    r15 = v22584;

    // 0x140f536ad: mov r14, rdx
    r14 = v22585;

    // 0x140f536be: add r14, rax
    r14 = v22595;

    // 0x140f536c1: mov r13, r12
    r13 = v22559;

    // 0x140f536cc: sbb rdi, r8
    rdi = v22617;

    // 0x140f536cf: sub r15, r12
    r15 = v22589;

    // 0x140f536d2: sbb r14, r8
    r14 = v22599;

    // 0x140f536d5: mov rcx, qword ptr [rbp - 0x20]
    rcx = v13635;

    // 0x140f536d9: imul r14, rcx
    r14 = 0x0;

    // 0x140f536dd: imul r15, rcx
    r15 = 0x0;

    // 0x140f536e1: sub r13, r15
    r13 = v22609;

    // 0x140f536e4: sbb rdi, r14
    rdi = v22619;

    // 0x140f536e7: mov rcx, qword ptr [rbp - 0x190]
    rcx = v14333;

    // 0x140f536f2: add rsi, r13
    rsi = v22653;

    // 0x140f536ff: mov rax, qword ptr [rbp - 0x48]
    rax = v13711;

    // 0x140f53715: mov rbx, qword ptr [rbp - 0x200]
    rbx = v3319;

    // 0x140f5372a: mov rax, rbx
    rax = v22721;

    // 0x140f53730: mov r8, rax
    r8 = v22731;

    // 0x140f53733: add rdx, rcx
    rdx = v22723;

    // 0x140f5373e: add r12, rdx
    r12 = v22738;

    // 0x140f53741: add r8, r13
    r8 = v22653;

    // 0x140f53747: mov rax, qword ptr [rbp - 0xa0]
    rax = v14634;

    // 0x140f5374e: mov rdi, r11
    rdi = v22292;

    // 0x140f53758: add r8, qword ptr [rbp - 0x10]
    r8 = v22460;

    // 0x140f53760: mov rax, qword ptr [rbp - 0x198]
    rax = v19811;

    // 0x140f5376e: sub r8, rsi
    r8 = v22789;

    // 0x140f53771: sbb r12, r9
    r12 = v22797;

    // 0x140f53774: mov rax, qword ptr [rbp - 0xd8]
    rax = v13818;

    // 0x140f5379b: mov rax, rbx
    rax = v22721;

    // 0x140f537a1: add rdx, rcx
    rdx = v22846;

    // 0x140f537a4: mov rcx, qword ptr [rbp - 0x1b0]
    rcx = v3306;

    // 0x140f537af: add rcx, rdx
    rcx = v22859;

    // 0x140f537b2: add rax, r13
    rax = v22653;

    // 0x140f537bc: mov rdx, qword ptr [rbp - 0x1a0]
    rdx = v19890;

    // 0x140f537ca: add rax, qword ptr [rbp - 0x10]
    rax = v22460;

    // 0x140f537d2: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v19962;

    // 0x140f537e0: sub rax, rsi
    rax = v22910;

    // 0x140f537e3: sbb rcx, r9
    rcx = v22918;

    // 0x140f537e6: sub rax, r8
    rax = v22939;

    // 0x140f537e9: sbb rcx, r12
    rcx = v22947;

    // 0x140f537ec: mov rdx, qword ptr [rbp - 0x78]
    rdx = v13955;

    // 0x140f537f8: add rsi, qword ptr [rbp - 0x28]
    rsi = v22540;

    // 0x140f53800: mov rdx, qword ptr [rbp - 0x90]
    rdx = v19943;

    // 0x140f5380e: add rsi, r15
    rsi = v22649;

    // 0x140f5381b: add rsi, r8
    rsi = v22840;

    // 0x140f53821: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v22367;

    // 0x140f5382f: add rsi, rax
    rsi = v22977;

    // 0x140f53835: mov rax, qword ptr [rbp - 0x1a8]
    rax = v22402;

    // 0x140f53851: mov r12, rdi
    r12 = v22776;

    // 0x140f53865: mov rdi, qword ptr [rbp - 0x70]
    rdi = v10753;

    // 0x140f53869: imul rax, rdi
    rax = v23121;

    // 0x140f5387a: mov r11, qword ptr [rbp - 0x30]
    r11 = v11495;

    // 0x140f53882: mov rdx, qword ptr [rbp - 0x180]
    rdx = v11660;

    // 0x140f5388c: sub rdx, rcx
    rdx = v23153;

    // 0x140f5388f: mov rsi, rdx
    rsi = v23161;

    // 0x140f538a6: mov rbx, qword ptr [rbp - 0xa8]
    rbx = v11604;

    // 0x140f538b1: add rax, rcx
    rax = v23181;

    // 0x140f538c1: add rcx, rdx
    rcx = v23205;

    // 0x140f538d6: mov rdx, qword ptr [rbp - 0x2f0]
    rdx = v5687;

    // 0x140f538f9: lea rsi, [rcx + rdx]
    rsi = v23246;

    // 0x140f538fd: imul rsi, rdi
    rsi = v23248;

    // 0x140f53911: imul rdi, qword ptr [rbp - 0xb0]
    rdi = v23264;

    // 0x140f5391c: movabs r9, 0xc4d0b9d4c44c3a44
    r9 = 0xc4d0b9d4c44c3a44;

    // 0x140f5392a: imul r8, qword ptr [rbp - 0xb8]
    r8 = t255;

    // 0x140f53932: sub rcx, r8
    rcx = t256;

    // 0x140f5393f: add r10, rcx
    r10 = t257;

    // 0x140f53942: imul r10, r11
    r10 = 0x0;

    // 0x140f53946: sub rcx, r10
    rcx = v23292;

    // 0x140f53949: add rdx, rcx
    rdx = t258;

    // 0x140f5394c: imul rdx, rbx
    rdx = 0x0;

    // 0x140f53950: sub rcx, rdx
    rcx = v23314;

    // 0x140f53953: add rcx, r9
    rcx = t259;

    // 0x140f53956: imul rcx, qword ptr [rbp - 0x40]
    rcx = 0x0;

    // 0x140f5395b: add rax, qword ptr [rbp - 0x210]
    rax = v3176;

    // 0x140f53968: add rax, r8
    rax = t260;

    // 0x140f5396b: add rax, r10
    rax = v23378;

    // 0x140f5396e: add rax, rdx
    rax = v23386;

    // 0x1403f93d0: call 0x14038d063
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0x93;
    *(uint64_t*)0x7fff001fee38 = 0x1403f93d5;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t261;
    *(uint8_t*)0x7fff001fee4e = t262;
    *(uint8_t*)0x7fff001fee4d = t263;
    *(uint8_t*)0x7fff001fee4c = t264;
    *(uint8_t*)0x7fff001fee4b = t265;
    *(uint8_t*)0x7fff001fee4a = t266;
    *(uint8_t*)0x7fff001fee49 = t267;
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
    *(uint8_t*)0x7fff001fee77 = t268;
    *(uint8_t*)0x7fff001fee76 = t269;
    *(uint8_t*)0x7fff001fee75 = t270;
    *(uint8_t*)0x7fff001fee74 = t271;
    *(uint8_t*)0x7fff001fee73 = t272;
    *(uint8_t*)0x7fff001fee72 = t273;
    *(uint8_t*)0x7fff001fee71 = t274;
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
    *(uint8_t*)0x7fff001fee97 = t275;
    *(uint8_t*)0x7fff001fee96 = t276;
    *(uint8_t*)0x7fff001fee95 = t277;
    *(uint8_t*)0x7fff001fee94 = t278;
    *(uint8_t*)0x7fff001fee93 = t279;
    *(uint8_t*)0x7fff001fee92 = t280;
    *(uint8_t*)0x7fff001fee91 = t281;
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
    *(uint8_t*)0x7fff001feecf = t282;
    *(uint8_t*)0x7fff001feece = t283;
    *(uint8_t*)0x7fff001feecd = t284;
    *(uint8_t*)0x7fff001feecc = t285;
    *(uint8_t*)0x7fff001feecb = t286;
    *(uint8_t*)0x7fff001feeca = t287;
    *(uint8_t*)0x7fff001feec9 = t288;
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
    *(uint8_t*)0x7fff001fee27 = t289;
    *(uint8_t*)0x7fff001fee26 = t290;
    *(uint8_t*)0x7fff001fee25 = t291;
    *(uint8_t*)0x7fff001fee24 = t292;
    *(uint8_t*)0x7fff001fee23 = t293;
    *(uint8_t*)0x7fff001fee22 = t294;
    *(uint8_t*)0x7fff001fee21 = t295;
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
    *(uint8_t*)0x7fff001fef2f = t296;
    *(uint8_t*)0x7fff001fef2e = t297;
    *(uint8_t*)0x7fff001fef2d = t298;
    *(uint8_t*)0x7fff001fef2c = t299;
    *(uint8_t*)0x7fff001fef2b = t300;
    *(uint8_t*)0x7fff001fef2a = t301;
    *(uint8_t*)0x7fff001fef29 = t302;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t303;
    *(uint8_t*)0x7fff001fef3e = t304;
    *(uint8_t*)0x7fff001fef3d = t305;
    *(uint8_t*)0x7fff001fef3c = t306;
    *(uint8_t*)0x7fff001fef3b = t307;
    *(uint8_t*)0x7fff001fef3a = t308;
    *(uint8_t*)0x7fff001fef39 = t309;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t310;
    *(uint8_t*)0x7fff001fef46 = t311;
    *(uint8_t*)0x7fff001fef45 = t312;
    *(uint8_t*)0x7fff001fef44 = t313;
    *(uint8_t*)0x7fff001fef43 = t314;
    *(uint8_t*)0x7fff001fef42 = t315;
    *(uint8_t*)0x7fff001fef41 = t316;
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
    *(uint8_t*)0x7fff001fef67 = t317;
    *(uint8_t*)0x7fff001fef66 = t318;
    *(uint8_t*)0x7fff001fef65 = t319;
    *(uint8_t*)0x7fff001fef64 = t320;
    *(uint8_t*)0x7fff001fef63 = t321;
    *(uint8_t*)0x7fff001fef62 = t322;
    *(uint8_t*)0x7fff001fef61 = t323;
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
    *(uint8_t*)0x7fff001fef97 = t324;
    *(uint8_t*)0x7fff001fef96 = t325;
    *(uint8_t*)0x7fff001fef95 = t326;
    *(uint8_t*)0x7fff001fef94 = t327;
    *(uint8_t*)0x7fff001fef93 = t328;
    *(uint8_t*)0x7fff001fef92 = t329;
    *(uint8_t*)0x7fff001fef91 = t330;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t331;
    *(uint8_t*)0x7fff001fef9e = t332;
    *(uint8_t*)0x7fff001fef9d = t333;
    *(uint8_t*)0x7fff001fef9c = t334;
    *(uint8_t*)0x7fff001fef9b = t335;
    *(uint8_t*)0x7fff001fef9a = t336;
    *(uint8_t*)0x7fff001fef99 = t337;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t338;
    *(uint8_t*)0x7fff001fefb6 = t339;
    *(uint8_t*)0x7fff001fefb5 = t340;
    *(uint8_t*)0x7fff001fefb4 = t341;
    *(uint8_t*)0x7fff001fefb3 = t342;
    *(uint8_t*)0x7fff001fefb2 = t343;
    *(uint8_t*)0x7fff001fefb1 = t344;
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

    // 0x1403f93df: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1410921f1: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141092202: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140f4f8fc: push rbp
    *(uint8_t*)0x7fff001fee37 = t317;
    *(uint8_t*)0x7fff001fee36 = t318;
    *(uint8_t*)0x7fff001fee35 = t319;
    *(uint8_t*)0x7fff001fee34 = t320;
    *(uint8_t*)0x7fff001fee33 = t321;
    *(uint8_t*)0x7fff001fee32 = t322;
    *(uint8_t*)0x7fff001fee31 = t323;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140f4f930: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x7ddc8913fca1336;

    // 0x140f4f984: mov qword ptr [rbp - 0xa0], r9
    *(uint64_t*)0x7fff001fed90 = v2792;

    // 0x140f4f9b1: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v2824;

    // 0x140f4f9ef: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xda4fc349c7209140;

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
    *(uint8_t*)0x7fff001fedd7 = t345;
    *(uint8_t*)0x7fff001fedd6 = t346;
    *(uint8_t*)0x7fff001fedd5 = t347;
    *(uint8_t*)0x7fff001fedd4 = t348;
    *(uint8_t*)0x7fff001fedd3 = t349;
    *(uint8_t*)0x7fff001fedd2 = t350;
    *(uint8_t*)0x7fff001fedd1 = t351;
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
    *(uint8_t*)0x7fff001feca7 = t352;
    *(uint8_t*)0x7fff001feca6 = t353;
    *(uint8_t*)0x7fff001feca5 = t354;
    *(uint8_t*)0x7fff001feca4 = t355;
    *(uint8_t*)0x7fff001feca3 = t356;
    *(uint8_t*)0x7fff001feca2 = t357;
    *(uint8_t*)0x7fff001feca1 = t358;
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
    *(uint8_t*)0x7fff001fece7 = t359;
    *(uint8_t*)0x7fff001fece6 = t360;
    *(uint8_t*)0x7fff001fece5 = t361;
    *(uint8_t*)0x7fff001fece4 = t362;
    *(uint8_t*)0x7fff001fece3 = t363;
    *(uint8_t*)0x7fff001fece2 = t364;
    *(uint8_t*)0x7fff001fece1 = t365;
    *(uint64_t*)0x7fff001fece0 = v3189;

    // 0x140f4fa7f: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v3202;

    // 0x140f4fa8b: mov qword ptr [rbp - 0x1a0], rcx
    *(uint8_t*)0x7fff001fec97 = t366;
    *(uint8_t*)0x7fff001fec96 = t367;
    *(uint8_t*)0x7fff001fec95 = t368;
    *(uint8_t*)0x7fff001fec94 = t369;
    *(uint8_t*)0x7fff001fec93 = t370;
    *(uint8_t*)0x7fff001fec92 = t371;
    *(uint8_t*)0x7fff001fec91 = t372;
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
    *(uint8_t*)0x7fff001fedf7 = t373;
    *(uint8_t*)0x7fff001fedf6 = t374;
    *(uint8_t*)0x7fff001fedf5 = t375;
    *(uint8_t*)0x7fff001fedf4 = t376;
    *(uint8_t*)0x7fff001fedf3 = t377;
    *(uint8_t*)0x7fff001fedf2 = t378;
    *(uint8_t*)0x7fff001fedf1 = t379;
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
    *(uint8_t*)0x7fff001feb2f = t380;
    *(uint8_t*)0x7fff001feb2e = t381;
    *(uint8_t*)0x7fff001feb2d = t382;
    *(uint8_t*)0x7fff001feb2c = t383;
    *(uint8_t*)0x7fff001feb2b = t384;
    *(uint8_t*)0x7fff001feb2a = t385;
    *(uint8_t*)0x7fff001feb29 = t386;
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
    *(bytes<0>*)<sym> = t387;
    *(bytes<0>*)<sym> = t388;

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
    *(bytes<0>*)<sym> = t389;

    // 0x140f4fc68: shr eax, 0xe
    *(bytes<0>*)<sym> = t390;

    // 0x140f4fc6b: mov edx, ebx
    *(bytes<0>*)<sym> = t389;

    // 0x140f4fc73: cmp dl, 0x65
    *(bytes<0>*)<sym> = t391;

    // 0x140f4fc79: mov esi, ebx
    *(bytes<0>*)<sym> = t389;

    // 0x140f4fc7b: shr esi, 7
    *(bytes<0>*)<sym> = t392;

    // 0x140f4fc81: test sil, 0x7f
    *(bytes<0>*)<sym> = t393;

    // 0x140f4fca0: shr ebx, 0xf
    *(bytes<0>*)<sym> = t394;

    // 0x140f4fcb9: movzx eax, cl
    *(bytes<0>*)<sym> = t395;
    *(bytes<0>*)<sym> = t396;

    // 0x140f4fcc1: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t397;
    *(uint8_t*)0x7fff001fedb6 = t398;
    *(uint8_t*)0x7fff001fedb5 = t399;
    *(uint8_t*)0x7fff001fedb4 = t400;
    *(uint8_t*)0x7fff001fedb3 = t401;
    *(uint8_t*)0x7fff001fedb2 = t402;
    *(uint8_t*)0x7fff001fedb1 = t403;
    *(uint64_t*)0x7fff001fedb0 = v3874;

    // 0x140f4fcc5: and edx, 1
    *(bytes<0>*)<sym> = t404;

    // 0x140f4fd25: mov qword ptr [rbp - 0x140], rsi
    *(uint64_t*)0x7fff001fecf0 = v3986;

    // 0x140f4fd74: mov qword ptr [rbp - 0x90], rax
    *(uint64_t*)0x7fff001feda0 = v4074;

    // 0x140f4fd87: mov qword ptr [rbp - 0xc0], rdi
    *(uint64_t*)0x7fff001fed70 = v4097;

    // 0x140f4fe15: and r8d, 1
    *(bytes<0>*)<sym> = t404;

    // 0x140f4fe19: imul r8d, edi
    *(bytes<0>*)<sym> = t405;

    // 0x140f4fe1d: add eax, r8d
    *(bytes<0>*)<sym> = t406;

    // 0x140f4fe20: add eax, 0xeee20dc7
    *(bytes<0>*)<sym> = t407;

    // 0x140f4fe29: mov dword ptr [rcx + r12], eax
    *(uint8_t*)0x7fff001feb03 = t408;
    *(uint8_t*)0x7fff001feb02 = t409;
    *(uint8_t*)0x7fff001feb01 = t410;
    *(uint32_t*)0x7fff001feb00 = v4295;

    // 0x140f4fe69: cmp r9, 0x10
    *(bytes<0>*)<sym> = t411;

    // 0x140f4fe6d: mov r10d, ecx
    *(bytes<0>*)<sym> = t412;

    // 0x140f4fe70: adc r10d, 0
    *(bytes<0>*)<sym> = t413;

    // 0x140f4fe9a: cmp rax, 0x20
    *(bytes<0>*)<sym> = t414;

    // 0x140f4fe9e: mov r9d, ecx
    *(bytes<0>*)<sym> = t412;

    // 0x140f4fea1: adc r9d, 0
    *(bytes<0>*)<sym> = t415;

    // 0x140f4fec6: cmp rax, r8
    *(bytes<0>*)<sym> = t416;

    // 0x140f4fec9: mov r8d, ecx
    *(bytes<0>*)<sym> = t412;

    // 0x140f4fecc: adc r8d, 0
    *(bytes<0>*)<sym> = t417;

    // 0x140f4fef1: cmp rax, 0x3c
    *(bytes<0>*)<sym> = t418;

    // 0x140f4fef5: adc ecx, 0
    *(bytes<0>*)<sym> = t419;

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
    *(uint8_t*)0x7fff001feb07 = 0x0;
    *(uint8_t*)0x7fff001feb06 = 0x0;
    *(uint8_t*)0x7fff001feb05 = 0x0;
    *(uint8_t*)0x7fff001feb04 = 0x0;
    *(uint8_t*)0x7fff001feb03 = 0x0;
    *(uint8_t*)0x7fff001feb02 = 0x0;
    *(uint8_t*)0x7fff001feb01 = 0x0;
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
    *(uint8_t*)0x7fff001feb49 = 0xf0;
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
    *(bytes<0>*)<sym> = t420;

    // 0x140f510f8: mov qword ptr [rbp - 0x48], rsi
    *(uint64_t*)0x7fff001fede8 = v10953;

    // 0x140f51137: cmp r9, rcx
    *(bytes<0>*)<sym> = t421;

    // 0x140f5113e: mov ebx, esi
    *(bytes<0>*)<sym> = t422;

    // 0x140f51140: mov dword ptr [rbp - 0x1b8], esi
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint8_t*)0x7fff001fec78 = t423;
    *(uint32_t*)0x7fff001fec78 = t422;

    // 0x140f51172: mov ecx, r11d
    *(bytes<0>*)<sym> = t424;

    // 0x140f5118b: cmp r9, rcx
    *(bytes<0>*)<sym> = t425;

    // 0x140f51192: mov r10d, esi
    *(bytes<0>*)<sym> = t426;

    // 0x140f51195: mov dword ptr [rbp - 0x1b4], esi
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = t427;
    *(uint32_t*)0x7fff001fec7c = t426;

    // 0x140f511cd: mov qword ptr [rbp - 0x68], r15
    *(uint64_t*)0x7fff001fedc8 = v10927;

    // 0x140f51289: movzx r8d, bl
    *(bytes<0>*)<sym> = t428;
    *(bytes<0>*)<sym> = t429;

    // 0x140f5128d: and r8d, r10d
    *(bytes<0>*)<sym> = t430;

    // 0x140f51290: mov qword ptr [rbp - 0xb8], r8
    *(uint8_t*)0x7fff001fed7f = t431;
    *(uint8_t*)0x7fff001fed7e = t432;
    *(uint8_t*)0x7fff001fed7d = t433;
    *(uint8_t*)0x7fff001fed7c = t434;
    *(uint8_t*)0x7fff001fed7b = t435;
    *(uint8_t*)0x7fff001fed7a = t436;
    *(uint8_t*)0x7fff001fed79 = t437;
    *(uint64_t*)0x7fff001fed78 = v11448;

    // 0x140f512bc: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v11495;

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
    *(uint64_t*)0x7fff001fecb0 = v11660;

    // 0x140f5136c: mov qword ptr [rbp - 0xa8], r15
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v11604;

    // 0x140f513b8: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v11814;

    // 0x140f513bf: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = t438;
    *(uint8_t*)0x7fff001fedce = t439;
    *(uint8_t*)0x7fff001fedcd = t440;
    *(uint8_t*)0x7fff001fedcc = t441;
    *(uint8_t*)0x7fff001fedcb = t442;
    *(uint8_t*)0x7fff001fedca = t443;
    *(uint8_t*)0x7fff001fedc9 = t444;
    *(uint64_t*)0x7fff001fedc8 = v11833;

    // 0x140f513e2: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = t445;
    *(uint8_t*)0x7fff001fecfe = t446;
    *(uint8_t*)0x7fff001fecfd = t447;
    *(uint8_t*)0x7fff001fecfc = t448;
    *(uint8_t*)0x7fff001fecfb = t449;
    *(uint8_t*)0x7fff001fecfa = t450;
    *(uint8_t*)0x7fff001fecf9 = t451;
    *(uint64_t*)0x7fff001fecf8 = v11868;

    // 0x140f51470: mov qword ptr [rbp - 0x170], r8
    *(uint8_t*)0x7fff001fecc7 = t452;
    *(uint8_t*)0x7fff001fecc6 = t453;
    *(uint8_t*)0x7fff001fecc5 = t454;
    *(uint8_t*)0x7fff001fecc4 = t455;
    *(uint8_t*)0x7fff001fecc3 = t456;
    *(uint8_t*)0x7fff001fecc2 = t457;
    *(uint8_t*)0x7fff001fecc1 = t458;
    *(uint64_t*)0x7fff001fecc0 = v12022;

    // 0x140f515b8: mov qword ptr [rbp - 0xf8], r11
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v12292;

    // 0x140f516cb: mov qword ptr [rbp - 0x118], r9
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v12624;

    // 0x140f5186b: mov qword ptr [rbp - 0x130], r11
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0xff;
    *(uint8_t*)0x7fff001fed02 = 0xff;
    *(uint8_t*)0x7fff001fed01 = 0xff;
    *(uint64_t*)0x7fff001fed00 = v13240;

    // 0x140f518f8: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v13372;

    // 0x140f51931: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v13361;

    // 0x140f51943: mov qword ptr [rbp - 0x128], r8
    *(uint8_t*)0x7fff001fed0f = 0xa7;
    *(uint8_t*)0x7fff001fed0e = 0xa3;
    *(uint8_t*)0x7fff001fed0d = 0xfd;
    *(uint8_t*)0x7fff001fed0c = 0xb0;
    *(uint8_t*)0x7fff001fed0b = 0x73;
    *(uint8_t*)0x7fff001fed0a = 0x1c;
    *(uint8_t*)0x7fff001fed09 = 0x30;
    *(uint64_t*)0x7fff001fed08 = v13463;

    // 0x140f5194d: mov qword ptr [rbp - 0x120], r15
    *(uint8_t*)0x7fff001fed17 = 0x63;
    *(uint8_t*)0x7fff001fed16 = 0xff;
    *(uint8_t*)0x7fff001fed15 = 0x76;
    *(uint8_t*)0x7fff001fed14 = 0xf8;
    *(uint8_t*)0x7fff001fed13 = 0xfe;
    *(uint8_t*)0x7fff001fed12 = 0xec;
    *(uint8_t*)0x7fff001fed11 = 0xd9;
    *(uint64_t*)0x7fff001fed10 = v13482;

    // 0x140f519cc: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v13635;

    // 0x140f519d0: mov edx, dword ptr [rbp - 0x1b8]
    *(bytes<0>*)<sym> = t422;

    // 0x140f519d6: and edx, dword ptr [rbp - 0x38]
    *(bytes<0>*)<sym> = t459;

    // 0x140f519dd: and eax, dword ptr [rbp - 0x1b4]
    *(bytes<0>*)<sym> = t460;

    // 0x140f519e3: and eax, edx
    *(bytes<0>*)<sym> = t461;

    // 0x140f519ed: mov qword ptr [rbp - 0x108], r15
    *(uint8_t*)0x7fff001fed2f = 0x81;
    *(uint8_t*)0x7fff001fed2e = 0x8f;
    *(uint8_t*)0x7fff001fed2d = 0xc2;
    *(uint8_t*)0x7fff001fed2c = 0xfe;
    *(uint8_t*)0x7fff001fed2b = 0xc9;
    *(uint8_t*)0x7fff001fed2a = 0x71;
    *(uint8_t*)0x7fff001fed29 = 0xa1;
    *(uint64_t*)0x7fff001fed28 = v13688;

    // 0x140f519f4: or eax, r14d
    *(bytes<0>*)<sym> = t462;

    // 0x140f51a34: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = t463;
    *(uint8_t*)0x7fff001fedee = t464;
    *(uint8_t*)0x7fff001feded = t465;
    *(uint8_t*)0x7fff001fedec = t466;
    *(uint8_t*)0x7fff001fedeb = t467;
    *(uint8_t*)0x7fff001fedea = t468;
    *(uint8_t*)0x7fff001fede9 = t469;
    *(uint64_t*)0x7fff001fede8 = v13711;

    // 0x140f51a3c: mov qword ptr [rbp - 0x38], r12
    *(uint8_t*)0x7fff001fedff = t470;
    *(uint8_t*)0x7fff001fedfe = t471;
    *(uint8_t*)0x7fff001fedfd = t472;
    *(uint8_t*)0x7fff001fedfc = t473;
    *(uint8_t*)0x7fff001fedfb = t474;
    *(uint8_t*)0x7fff001fedfa = t475;
    *(uint8_t*)0x7fff001fedf9 = t476;
    *(uint64_t*)0x7fff001fedf8 = v13795;

    // 0x140f51a67: mov qword ptr [rbp - 0x80], rsi
    *(uint64_t*)0x7fff001fedb0 = v13875;

    // 0x140f51a9d: mov qword ptr [rbp - 0xd8], rdi
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v13818;

    // 0x140f51ab7: mov qword ptr [rbp - 0x78], rdi
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v13955;

    // 0x140f51b01: mov qword ptr [rbp - 0xe0], r11
    *(uint8_t*)0x7fff001fed57 = t477;
    *(uint8_t*)0x7fff001fed56 = t478;
    *(uint8_t*)0x7fff001fed55 = t479;
    *(uint8_t*)0x7fff001fed54 = t480;
    *(uint8_t*)0x7fff001fed53 = t481;
    *(uint8_t*)0x7fff001fed52 = t482;
    *(uint8_t*)0x7fff001fed51 = t483;
    *(uint64_t*)0x7fff001fed50 = v14095;

    // 0x140f51b0b: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = t484;
    *(uint8_t*)0x7fff001fedfe = t485;
    *(uint8_t*)0x7fff001fedfd = t486;
    *(uint8_t*)0x7fff001fedfc = t487;
    *(uint8_t*)0x7fff001fedfb = t488;
    *(uint8_t*)0x7fff001fedfa = t489;
    *(uint8_t*)0x7fff001fedf9 = t490;
    *(uint64_t*)0x7fff001fedf8 = v14114;

    // 0x140f51b91: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = t491;
    *(uint8_t*)0x7fff001fed9e = t492;
    *(uint8_t*)0x7fff001fed9d = t493;
    *(uint8_t*)0x7fff001fed9c = t494;
    *(uint8_t*)0x7fff001fed9b = t495;
    *(uint8_t*)0x7fff001fed9a = t496;
    *(uint8_t*)0x7fff001fed99 = t497;
    *(uint64_t*)0x7fff001fed98 = v14222;

    // 0x140f51bd1: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x3f;
    *(uint8_t*)0x7fff001fedd6 = 0xe5;
    *(uint8_t*)0x7fff001fedd5 = 0x9b;
    *(uint8_t*)0x7fff001fedd4 = 0xe8;
    *(uint8_t*)0x7fff001fedd3 = 0x7c;
    *(uint8_t*)0x7fff001fedd2 = 0x56;
    *(uint8_t*)0x7fff001fedd1 = 0xe2;
    *(uint64_t*)0x7fff001fedd0 = v14292;

    // 0x140f51be6: mov qword ptr [rbp - 0x190], r8
    *(uint8_t*)0x7fff001feca7 = t498;
    *(uint8_t*)0x7fff001feca6 = t499;
    *(uint8_t*)0x7fff001feca5 = t500;
    *(uint8_t*)0x7fff001feca4 = t501;
    *(uint8_t*)0x7fff001feca3 = t502;
    *(uint8_t*)0x7fff001feca2 = t503;
    *(uint8_t*)0x7fff001feca1 = t504;
    *(uint64_t*)0x7fff001feca0 = v14333;

    // 0x140f51c44: cmp rcx, rsi
    *(bytes<0>*)<sym> = 0xfffffffffffc0001;

    // 0x140f51c4b: cmp rsi, rdi
    *(bytes<0>*)<sym> = v14399;

    // 0x140f51c95: mov qword ptr [rbp - 0x150], rsi
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v14538;

    // 0x140f51cdf: mov qword ptr [rbp - 0xa0], r10
    *(uint8_t*)0x7fff001fed97 = t505;
    *(uint8_t*)0x7fff001fed96 = t506;
    *(uint8_t*)0x7fff001fed95 = t507;
    *(uint8_t*)0x7fff001fed94 = t508;
    *(uint8_t*)0x7fff001fed93 = t509;
    *(uint8_t*)0x7fff001fed92 = t510;
    *(uint8_t*)0x7fff001fed91 = t511;
    *(uint64_t*)0x7fff001fed90 = v14634;

    // 0x140f51fe1: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v15550;

    // 0x140f521e8: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v16184;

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
    *(uint64_t*)0x7fff001fecc8 = v18028;

    // 0x140f52900: mov qword ptr [rbp - 0x160], rdx
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v18345;

    // 0x140f52c17: mov dword ptr [rbp - 0x178], r12d
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint32_t*)0x7fff001fecb8 = 0x1;

    // 0x140f52dd2: mov qword ptr [rbp - 0x198], rsi
    *(uint8_t*)0x7fff001fec9f = t512;
    *(uint8_t*)0x7fff001fec9e = t513;
    *(uint8_t*)0x7fff001fec9d = t514;
    *(uint8_t*)0x7fff001fec9c = t515;
    *(uint8_t*)0x7fff001fec9b = t516;
    *(uint8_t*)0x7fff001fec9a = t517;
    *(uint8_t*)0x7fff001fec99 = t518;
    *(uint64_t*)0x7fff001fec98 = v19811;

    // 0x140f52e28: mov qword ptr [rbp - 0x1a0], rdi
    *(uint8_t*)0x7fff001fec97 = t519;
    *(uint8_t*)0x7fff001fec96 = t520;
    *(uint8_t*)0x7fff001fec95 = t521;
    *(uint8_t*)0x7fff001fec94 = t522;
    *(uint8_t*)0x7fff001fec93 = t523;
    *(uint8_t*)0x7fff001fec92 = t524;
    *(uint8_t*)0x7fff001fec91 = t525;
    *(uint64_t*)0x7fff001fec90 = v19890;

    // 0x140f52e60: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v19943;

    // 0x140f52e6a: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v19962;

    // 0x140f5336f: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x1;

    // 0x140f5337c: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x1;

    // 0x140f533c5: cmp rax, rdx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140f533d4: cmp r15, rdx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140f53440: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v21823;

    // 0x140f5353e: mov qword ptr [rbp - 0x18], r10
    *(uint8_t*)0x7fff001fee1f = t526;
    *(uint8_t*)0x7fff001fee1e = t527;
    *(uint8_t*)0x7fff001fee1d = t528;
    *(uint8_t*)0x7fff001fee1c = t529;
    *(uint8_t*)0x7fff001fee1b = t530;
    *(uint8_t*)0x7fff001fee1a = t531;
    *(uint8_t*)0x7fff001fee19 = t532;
    *(uint64_t*)0x7fff001fee18 = v22161;

    // 0x140f53592: mov qword ptr [rdx + rcx], r14
    *(uint8_t*)0x7fff001ff00f = 0xe5;
    *(uint8_t*)0x7fff001ff00e = 0xed;
    *(uint8_t*)0x7fff001ff00d = 0x4c;
    *(uint8_t*)0x7fff001ff00c = 0xf;
    *(uint8_t*)0x7fff001ff00b = 0x95;
    *(uint8_t*)0x7fff001ff00a = 0x73;
    *(uint8_t*)0x7fff001ff009 = 0x40;
    *(uint64_t*)0x7fff001ff008 = v22247;

    // 0x140f535ae: mov qword ptr [r11], rcx
    *(uint8_t*)0x7fff001fee47 = t533;
    *(uint8_t*)0x7fff001fee46 = t534;
    *(uint8_t*)0x7fff001fee45 = t535;
    *(uint8_t*)0x7fff001fee44 = t536;
    *(uint8_t*)0x7fff001fee43 = t537;
    *(uint8_t*)0x7fff001fee42 = t538;
    *(uint8_t*)0x7fff001fee41 = t539;
    *(uint64_t*)0x7fff001fee40 = v22294;

    // 0x140f535b8: mov qword ptr [r11 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t540;
    *(uint8_t*)0x7fff001fee4e = t541;
    *(uint8_t*)0x7fff001fee4d = t542;
    *(uint8_t*)0x7fff001fee4c = t543;
    *(uint8_t*)0x7fff001fee4b = t544;
    *(uint8_t*)0x7fff001fee4a = t545;
    *(uint8_t*)0x7fff001fee49 = t546;
    *(uint64_t*)0x7fff001fee48 = v22307;

    // 0x140f535c9: mov qword ptr [r11 + 0x10], rcx
    *(uint8_t*)0x7fff001fee57 = t547;
    *(uint8_t*)0x7fff001fee56 = t548;
    *(uint8_t*)0x7fff001fee55 = t549;
    *(uint8_t*)0x7fff001fee54 = t550;
    *(uint8_t*)0x7fff001fee53 = t551;
    *(uint8_t*)0x7fff001fee52 = t552;
    *(uint8_t*)0x7fff001fee51 = t553;
    *(uint64_t*)0x7fff001fee50 = v22336;

    // 0x140f535e0: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t554;
    *(uint8_t*)0x7fff001fed6e = t555;
    *(uint8_t*)0x7fff001fed6d = t556;
    *(uint8_t*)0x7fff001fed6c = t557;
    *(uint8_t*)0x7fff001fed6b = t558;
    *(uint8_t*)0x7fff001fed6a = t559;
    *(uint8_t*)0x7fff001fed69 = t560;
    *(uint64_t*)0x7fff001fed68 = v22367;

    // 0x140f53600: mov qword ptr [rbp - 0x1a8], rcx
    *(uint8_t*)0x7fff001fec8f = t561;
    *(uint8_t*)0x7fff001fec8e = t562;
    *(uint8_t*)0x7fff001fec8d = t563;
    *(uint8_t*)0x7fff001fec8c = t564;
    *(uint8_t*)0x7fff001fec8b = t565;
    *(uint8_t*)0x7fff001fec8a = t566;
    *(uint8_t*)0x7fff001fec89 = t567;
    *(uint64_t*)0x7fff001fec88 = v22402;

    // 0x140f53653: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v22460;

    // 0x140f5365a: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v22476;

    // 0x140f53676: mov qword ptr [r11 + 0x18], rax
    *(uint8_t*)0x7fff001fee5f = t568;
    *(uint8_t*)0x7fff001fee5e = t569;
    *(uint8_t*)0x7fff001fee5d = t570;
    *(uint8_t*)0x7fff001fee5c = t571;
    *(uint8_t*)0x7fff001fee5b = t572;
    *(uint8_t*)0x7fff001fee5a = t573;
    *(uint8_t*)0x7fff001fee59 = t574;
    *(uint64_t*)0x7fff001fee58 = v22515;

    // 0x140f5368c: mov qword ptr [rbp - 0x28], r14
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v22540;

    // 0x140f53696: mov qword ptr [rbp - 0x80], r15
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v22561;

    // 0x140f536ee: mov qword ptr [r11 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t575;
    *(uint8_t*)0x7fff001fee76 = t576;
    *(uint8_t*)0x7fff001fee75 = t577;
    *(uint8_t*)0x7fff001fee74 = t578;
    *(uint8_t*)0x7fff001fee73 = t579;
    *(uint8_t*)0x7fff001fee72 = t580;
    *(uint8_t*)0x7fff001fee71 = t581;
    *(uint64_t*)0x7fff001fee70 = v22669;

    // 0x140f536f8: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v22661;

    // 0x140f53751: mov qword ptr [r11 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t582;
    *(uint8_t*)0x7fff001fef2e = t583;
    *(uint8_t*)0x7fff001fef2d = t584;
    *(uint8_t*)0x7fff001fef2c = t585;
    *(uint8_t*)0x7fff001fef2b = t586;
    *(uint8_t*)0x7fff001fef2a = t587;
    *(uint8_t*)0x7fff001fef29 = t588;
    *(uint64_t*)0x7fff001fef28 = v22774;

    // 0x140f53767: mov qword ptr [r11 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t589;
    *(uint8_t*)0x7fff001fef36 = t590;
    *(uint8_t*)0x7fff001fef35 = t591;
    *(uint8_t*)0x7fff001fef34 = t592;
    *(uint8_t*)0x7fff001fef33 = t593;
    *(uint8_t*)0x7fff001fef32 = t594;
    *(uint8_t*)0x7fff001fef31 = t595;
    *(uint64_t*)0x7fff001fef30 = v22805;

    // 0x140f537c3: mov qword ptr [rdi + 0xf8], rdx
    *(uint8_t*)0x7fff001fef3f = t596;
    *(uint8_t*)0x7fff001fef3e = t597;
    *(uint8_t*)0x7fff001fef3d = t598;
    *(uint8_t*)0x7fff001fef3c = t599;
    *(uint8_t*)0x7fff001fef3b = t600;
    *(uint8_t*)0x7fff001fef3a = t601;
    *(uint8_t*)0x7fff001fef39 = t602;
    *(uint64_t*)0x7fff001fef38 = v22897;

    // 0x140f537d9: mov qword ptr [rdi + 0x148], rdx
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x0;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x0;
    *(uint8_t*)0x7fff001fef89 = 0x0;
    *(uint64_t*)0x7fff001fef88 = v22926;

    // 0x140f53807: mov qword ptr [rdi + 0x140], rdx
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint64_t*)0x7fff001fef80 = v22997;

    // 0x140f53814: mov qword ptr [rdi + 0x160], r10
    *(uint8_t*)0x7fff001fefa7 = t603;
    *(uint8_t*)0x7fff001fefa6 = t604;
    *(uint8_t*)0x7fff001fefa5 = t605;
    *(uint8_t*)0x7fff001fefa4 = t606;
    *(uint8_t*)0x7fff001fefa3 = t607;
    *(uint8_t*)0x7fff001fefa2 = t608;
    *(uint8_t*)0x7fff001fefa1 = t609;
    *(uint64_t*)0x7fff001fefa0 = v22359;

    // 0x140f53828: mov qword ptr [rdi + 0x168], rdx
    *(uint8_t*)0x7fff001fefaf = t610;
    *(uint8_t*)0x7fff001fefae = t611;
    *(uint8_t*)0x7fff001fefad = t612;
    *(uint8_t*)0x7fff001fefac = t613;
    *(uint8_t*)0x7fff001fefab = t614;
    *(uint8_t*)0x7fff001fefaa = t615;
    *(uint8_t*)0x7fff001fefa9 = t616;
    *(uint64_t*)0x7fff001fefa8 = v23053;

    // 0x140f5383c: mov qword ptr [rdi + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t617;
    *(uint8_t*)0x7fff001fefb6 = t618;
    *(uint8_t*)0x7fff001fefb5 = t619;
    *(uint8_t*)0x7fff001fefb4 = t620;
    *(uint8_t*)0x7fff001fefb3 = t621;
    *(uint8_t*)0x7fff001fefb2 = t622;
    *(uint8_t*)0x7fff001fefb1 = t623;
    *(uint64_t*)0x7fff001fefb0 = v23082;

    // 0x140f53843: mov qword ptr [rdi + 0x178], rsi
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint64_t*)0x7fff001fefb8 = v23066;

    // 0x140f5384a: mov qword ptr [rdi + 0x180], r9
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v23074;

    // 0x140f538c4: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = 0x82;
    *(uint8_t*)0x7fff001fefde = 0xf4;
    *(uint8_t*)0x7fff001fefdd = 0x9a;
    *(uint8_t*)0x7fff001fefdc = 0x60;
    *(uint8_t*)0x7fff001fefdb = 0x8e;
    *(uint8_t*)0x7fff001fefda = 0xdf;
    *(uint8_t*)0x7fff001fefd9 = 0x30;
    *(uint64_t*)0x7fff001fefd8 = v23213;
```
