# Devirtualized pseudocode — chain driver_14042d931

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14042d931` |
| seed | `0x67fd6e053c0f1163` |
| insns_emulated | `4000` |
| expected_insns | `1494` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x5938f5aa17dab682` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1408 |
| raw mem_writes | 6377 |
| stmts after lifting | 3050 |
| constant-only writes before fold | 1601 |
| constant-only writes after fold  | 1601 |
| byte-stores coalesced | 148 |
| stmts killed by DCE | 906 |
| CSE duplicate RHS avoided | 76 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.62 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x2b12e4be86dd4ecf
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x5938f5aa17dab684
```

## CSE common sub-expressions

```
    t1 = (v3344 * v3091)
    t2 = zext<?>(v3350)
    t3 = zext<?>(v3353)
    t4 = zext<?>(v3361)
    t5 = zext<?>(v3364)
    t6 = zext<?>(v3373)
    t7 = (v3421 >> 0x1f)
    t8 = concat(0x0, (((~(v3439) & ~(v3443)) == 1) ? 0x1 : 0x0))
    t9 = zext<?>(v3447)
   t10 = zext<?>(v3452)
   t11 = zext<?>(v3468)
   t12 = (v3469 << 0x1f)
   t13 = (v3374 | v3479)
   t14 = zext<?>(v3493)
   t15 = (v3508 >> 0x3e)
   t16 = concat(0x0, (extract<7:0>(v3512) + zext<?>(v3521)))
   t17 = concat(extract<63:8>(v3453), (((~(v3537) & ~(v3541)) == 1) ? 0x1 : 0x0))
   t18 = concat(extract<63:8>(v3448), ((v3550 == 1) ? 0x1 : 0x0))
   t19 = concat(0x0, ((((~(v3439) & ~(v3443)) == 1) ? 0x1 : 0x0) & ((v3550 == 1) ? 0x1 : 0x0)))
   t20 = concat(0x0, (((((~(v3439) & ~(v3443)) == 1) ? 0x1 : 0x0) & ((v3550 == 1) ? 0x1 : 0x0)) | (((~(v3537) & ~(v3541)) == 1) ? 0x1 : 0x0)))
   t21 = concat(0x0, ((((((~(v3439) & ~(v3443)) == 1) ? 0x1 : 0x0) & ((v3550 == 1) ? 0x1 : 0x0)) | (((~(v3537) & ~(v3541)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v3512) + zext<?>(v3521))))
   t22 = zext<?>(v3577)
   t23 = (v3578 << 0x3e)
   t24 = (v3486 & v3587)
   t25 = (v3589 | v3580)
   t26 = concat(extract<63:8>(v3448), 0x1)
   t27 = (v3616 - v3596)
   t28 = concat(extract<63:8>(v3596), 0x0)
   t29 = zext<?>(v4057)
   t30 = zext<?>(v4060)
   t31 = zext<?>(v4068)
   t32 = zext<?>(v4071)
   t33 = zext<?>(v4080)
   t34 = concat(0x0, (((~(v4128) & ~(v4132)) == 1) ? 0x1 : 0x0))
   t35 = zext<?>(v4136)
   t36 = zext<?>(v4147)
   t37 = zext<?>(v4163)
   t38 = (v4164 << 0x1f)
   t39 = (v4081 | v4174)
   t40 = zext<?>(v4188)
   t41 = concat(0x0, (extract<7:0>(v3512) + zext<?>(v4207)))
   t42 = concat(extract<63:8>(v4148), (((~(v4223) & ~(v4227)) == 1) ? 0x1 : 0x0))
   t43 = concat(extract<63:8>(v4189), ((v4236 == 1) ? 0x1 : 0x0))
   t44 = concat(0x0, ((((~(v4128) & ~(v4132)) == 1) ? 0x1 : 0x0) & ((v4236 == 1) ? 0x1 : 0x0)))
   t45 = concat(0x0, (((((~(v4128) & ~(v4132)) == 1) ? 0x1 : 0x0) & ((v4236 == 1) ? 0x1 : 0x0)) | (((~(v4223) & ~(v4227)) == 1) ? 0x1 : 0x0)))
   t46 = concat(0x0, ((((((~(v4128) & ~(v4132)) == 1) ? 0x1 : 0x0) & ((v4236 == 1) ? 0x1 : 0x0)) | (((~(v4223) & ~(v4227)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v3512) + zext<?>(v4207))))
   t47 = zext<?>(v4263)
   t48 = (v4264 << 0x3e)
   t49 = (v4181 & v4273)
   t50 = (v4275 | v4266)
   t51 = (v4300 * v2839)
   t52 = zext<?>(v4306)
   t53 = concat(extract<63:8>(v4307), 0x0)
   t54 = zext<?>(v4316)
   t55 = zext<?>(v4334)
   t56 = concat(extract<63:8>(v4317), (extract<7:0>((v3643 + v4302)) - extract<7:0>((v4309 + v4309))))
   t57 = (v4345 - v4282)
   t58 = zext<?>(v4370)
   t59 = concat(extract<63:8>(v4371), 0x0)
   t60 = concat(extract<63:8>(v4332), (extract<7:0>((v3643 + v4302)) & 0x1f))
   t61 = zext<?>(v4394)
   t62 = concat(extract<63:8>(v4395), (extract<7:0>(v4319) >> 0x5))
   t63 = concat(extract<63:8>(v4395), ((extract<7:0>(v4319) >> 0x5) + zext<?>(v4413)))
   t64 = concat(extract<63:8>(v4317), ((extract<7:0>((v3643 + v4302)) - extract<7:0>((v4309 + v4309))) & 0x1f))
   t65 = concat(extract<63:8>(v4395), (((extract<7:0>(v4319) >> 0x5) + zext<?>(v4413)) - zext<?>(v4436)))
   t66 = concat(extract<63:8>(v4395), ((((extract<7:0>(v4319) >> 0x5) + zext<?>(v4413)) - zext<?>(v4436)) << 0x5))
   t67 = concat(extract<63:8>(v4395), (((((extract<7:0>(v4319) >> 0x5) + zext<?>(v4413)) - zext<?>(v4436)) << 0x5) | ((extract<7:0>((v3643 + v4302)) - extract<7:0>((v4309 + v4309))) & 0x1f)))
   t68 = (v4468 ^ v4464)
   t69 = (v4470 * v4464)
   t70 = (v4481 >> 0x3c)
   t71 = (v4490 >> 0x20)
   t72 = (v4492 >> (zext<64>(extract<7:0>(v4483)) & 0x3f))
   t73 = (v3510 ^ v4506)
   t74 = (v4508 * v4506)
   t75 = (v4519 >> 0x3c)
   t76 = (v4528 >> 0x20)
   t77 = (v4530 >> (zext<64>(extract<7:0>(v4521)) & 0x3f))
   t78 = (v4499 ^ v4477)
   t79 = (v4544 * v4464)
   t80 = (v4537 ^ v4515)
   t81 = (v4555 * v4506)
   t82 = (v4551 ^ v4562)
   t83 = concat(0x0, ((v4602 == 1) ? 0x1 : 0x0))
   t84 = zext<?>(v4606)
   t85 = (v4629 ^ v4616)
   t86 = (v4631 * v4616)
   t87 = (v4642 >> 0x3c)
   t88 = (v4651 >> 0x20)
   t89 = (v4653 >> (zext<64>(extract<7:0>(v4644)) & 0x3f))
   t90 = (v4660 ^ v4638)
   t91 = (v4667 * v4616)
   t92 = (v4674 ^ v4562)
   t93 = concat(0x0, ((v4700 == 1) ? 0x1 : 0x0))
   t94 = zext<?>(v4704)
   t95 = (v4716 ^ v4714)
   t96 = (v4718 * v4714)
   t97 = (v4729 >> 0x3c)
   t98 = (v4738 >> 0x20)
   t99 = (v4740 >> (zext<64>(extract<7:0>(v4731)) & 0x3f))
  t100 = (v4747 ^ v4725)
  t101 = (v4754 * v4714)
  t102 = zext<?>(v4765)
  t103 = (v4761 ^ v4562)
  t104 = concat(0x0, ((v4795 == 1) ? 0x1 : 0x0))
  t105 = zext<?>(v4799)
  t106 = zext<?>(v4863)
  t107 = (v4838 * v4864)
  t108 = (v4871 + v4566)
  t109 = (v4875 - v4888)
  t110 = (v4572 * v4864)
  t111 = (v4968 - v4962)
  t112 = (v4962 + v4966)
  t113 = (v5150 * v4864)
  t114 = (v5227 - v5223)
  t115 = (v5223 + v5005)
  t116 = (v5177 * v4864)
  t117 = (v5251 - v5247)
  t118 = (v5247 + v5005)
  t119 = (v5204 * v4864)
  t120 = (v5005 + v5280)
  t121 = (v5303 - v5280)
  t122 = (v4976 - v4871)
  t123 = concat(extract<63:8>(v4395), 0x1)
  t124 = zext<?>(v6187)
  t125 = concat(extract<63:8>(v6188), 0x1)
  t126 = (v6215 ^ v6213)
  t127 = (v6217 * v6213)
  t128 = (v6228 >> 0x3c)
  t129 = (v6237 >> 0x20)
  t130 = (v6239 >> (zext<64>(extract<7:0>(v6230)) & 0x3f))
  t131 = zext<?>(v6257)
  t132 = zext<?>(v6264)
  t133 = (v6246 ^ v6224)
  t134 = (v6267 * v6213)
  t135 = (v6274 ^ v4562)
  t136 = zext<?>(v6323)
  t137 = zext<?>(v6331)
  t138 = zext<?>(v6349)
  t139 = zext<?>(v6358)
  t140 = zext<?>(v6371)
  t141 = zext<?>(v6379)
  t142 = zext<?>(v6387)
  t143 = (v6434 + v6426)
  t144 = zext<?>(v6478)
  t145 = zext<?>(v6486)
  t146 = zext<?>(v6494)
  t147 = concat(extract<63:16>(v6495), (extract<15:0>(v6494) + zext<?>(v6504)))
  t148 = zext<?>(v6529)
  t149 = concat(extract<63:16>(v6487), ((extract<15:0>(v6486) + extract<15:0>(v6478)) + zext<?>(v6520)))
  t150 = zext<?>(v6545)
  t151 = concat(extract<63:8>(v6380), 0x5a)
  t152 = zext<?>(v6558)
  t153 = zext<?>(v6567)
  t154 = zext<?>(v6575)
  t155 = zext<?>(v6583)
  t156 = zext<?>(v6586)
  t157 = zext<?>(v6594)
  t158 = zext<?>(v6605)
  t159 = (v6614 << 0x20)
  t160 = (v6576 | v6616)
  t161 = concat(0x0, (((~(v6639) & ~(v6643)) == 1) ? 0x1 : 0x0))
  t162 = concat(0x0, (extract<15:0>(v6645) - zext<?>(v6649)))
  t163 = (v6663 & v6623)
  t164 = zext<?>(v6673)
  t165 = (v6674 << 0x35)
  t166 = (v6665 | v6676)
  t167 = (v6692 ^ v6690)
  t168 = (v6694 * v6690)
  t169 = (v6705 >> 0x3c)
  t170 = (v6714 >> 0x20)
  t171 = (v6716 >> (zext<64>(extract<7:0>(v6707)) & 0x3f))
  t172 = (v6732 ^ v6730)
  t173 = (v6734 * v6730)
  t174 = (v6745 >> 0x3c)
  t175 = (v6754 >> 0x20)
  t176 = (v6756 >> (zext<64>(extract<7:0>(v6747)) & 0x3f))
  t177 = (v6723 ^ v6701)
  t178 = (v6770 * v6690)
  t179 = (v6763 ^ v6741)
  t180 = (v6781 * v6730)
  t181 = (v6811 + v6803)
  t182 = (v6788 ^ v6777)
  t183 = (v6847 ^ v6845)
  t184 = (v6849 * v6845)
  t185 = (v6860 >> 0x3c)
  t186 = (v6869 >> 0x20)
  t187 = (v6871 >> (zext<64>(extract<7:0>(v6862)) & 0x3f))
  t188 = (v6878 ^ v6856)
  t189 = (v6885 * v6845)
  t190 = (v6813 + v6830)
  t191 = (v6892 ^ v6777)
  t192 = concat(0x0, ((v6926 == 1) ? 0x1 : 0x0))
  t193 = zext<?>(v6930)
  t194 = (v6942 ^ v6940)
  t195 = (v6944 * v6940)
  t196 = (v6955 >> 0x3c)
  t197 = (v6964 >> 0x20)
  t198 = (v6966 >> (zext<64>(extract<7:0>(v6957)) & 0x3f))
  t199 = (v6973 ^ v6951)
  t200 = (v6980 * v6940)
  t201 = (v6987 ^ v6777)
  t202 = concat(0x0, ((v7022 == 1) ? 0x1 : 0x0))
  t203 = (v6683 ^ v7026)
  t204 = (v7028 * v7026)
  t205 = (v7039 >> 0x3c)
  t206 = (v7048 >> 0x20)
  t207 = (v7050 >> (zext<64>(extract<7:0>(v7041)) & 0x3f))
  t208 = (v7057 ^ v7035)
  t209 = (v7064 * v7026)
  t210 = (v7071 ^ v6777)
  t211 = concat(0x0, ((v7090 == 1) ? 0x1 : 0x0))
  t212 = zext<?>(v7096)
  t213 = (v7184 ^ v7180)
  t214 = (v7186 * v7180)
  t215 = (v7197 >> 0x3c)
  t216 = (v7206 >> 0x20)
  t217 = (v7208 >> (zext<64>(extract<7:0>(v7199)) & 0x3f))
  t218 = (v7215 ^ v7193)
  t219 = (v7231 ^ v7229)
  t220 = (v7233 * v7229)
  t221 = (v7244 >> 0x3c)
  t222 = (v7253 >> 0x20)
  t223 = (v7255 >> (zext<64>(extract<7:0>(v7246)) & 0x3f))
  t224 = (v7222 * v7180)
  t225 = (v7262 ^ v7240)
  t226 = (v7273 * v7229)
  t227 = (v7280 ^ v7269)
  t228 = (v7293 ^ v7291)
  t229 = (v7295 * v7291)
  t230 = (v7306 >> 0x3c)
  t231 = (v7315 >> 0x20)
  t232 = (v7317 >> (zext<64>(extract<7:0>(v7308)) & 0x3f))
  t233 = (v7331 ^ v7284)
  t234 = (v7324 ^ v7302)
  t235 = (v7340 * v7291)
  t236 = (v7347 ^ v7269)
  t237 = (v7358 ^ v7351)
  t238 = (v7360 | v7333)
  t239 = (v7376 ^ v7374)
  t240 = (v7378 * v7374)
  t241 = (v7389 >> 0x3c)
  t242 = (v7398 >> 0x20)
  t243 = (v7400 >> (zext<64>(extract<7:0>(v7391)) & 0x3f))
  t244 = (v7407 ^ v7385)
  t245 = (v7414 * v7374)
  t246 = (v7421 ^ v7269)
  t247 = (v7432 ^ v7425)
  t248 = (v7434 | v7367)
  t249 = concat(0x0, ((v7481 == 1) ? 0x1 : 0x0))
  t250 = (v7487 ^ v7485)
  t251 = (v7489 * v7485)
  t252 = (v7500 >> 0x3c)
  t253 = (v7509 >> 0x20)
  t254 = (v7511 >> (zext<64>(extract<7:0>(v7502)) & 0x3f))
  t255 = (v7518 ^ v7496)
  t256 = (v7525 * v7485)
  t257 = (v7532 ^ v7269)
  t258 = (v7567 + v7559)
  t259 = (v8168 & 0xffffffffffffff00)
  t260 = (v8181 | v8179)
  t261 = (v8190 * v8183)
  t262 = (v8356 & v8358)
  t263 = (v8360 + v8360)
  t264 = (v8358 + v8375)
  t265 = (v8377 - v8367)
  t266 = (v8379 & v8389)
  t267 = (v8398 >> 0x23)
  t268 = (v8358 >> 0x22)
  t269 = zext<?>(v8414)
  t270 = zext<?>(v8430)
  t271 = (v8381 & v8389)
  t272 = zext<?>(v8454)
  t273 = zext<?>(v8489)
  t274 = (v8490 << 0x23)
  t275 = (v8498 | v8439)
  t276 = zext<?>(v8531)
  t277 = zext<?>(v8534)
  t278 = (v8542 * v8535)
  t279 = (v8548 - v8505)
  t280 = (v8544 - v8564)
  t281 = (v8529 - v8564)
  t282 = (v8689 & v8701)
  t283 = (v8678 >> 0x23)
  t284 = zext<?>(v8733)
  t285 = zext<?>(v8749)
  t286 = zext<?>(v8773)
  t287 = (v8774 << 0x23)
  t288 = (v8798 - v8789)
  t289 = (v8867 * v8869)
  t290 = (v8891 * v8869)
  t291 = (v9058 - v8505)
  t292 = (v9343 - v9323)
  t293 = (v9420 + v9412)
  t294 = zext<?>(v9772)
  t295 = zext<?>(v9782)
  t296 = zext<?>(v9785)
  t297 = (v9847 + v9725)
  t298 = (v9857 + v9849)
  t299 = zext<?>(v9867)
  t300 = zext<?>(v9870)
  t301 = (v9907 + v9849)
  t302 = (v9909 + v6830)
  t303 = zext<?>(v9990)
  t304 = zext<?>(v9993)
  t305 = (v9859 >> 0x20)
  t306 = zext<?>(v10139)
  t307 = (v9917 >> 0x20)
  t308 = zext<?>(v10167)
  t309 = (v10611 * v10609)
  t310 = (v10617 >> 0x20)
  t311 = (v10626 >> 0x3c)
  t312 = (v10619 >> (zext<64>(extract<7:0>(v10628)) & 0x3f))
  t313 = (v10635 ^ v10613)
  t314 = (v10644 * v10609)
  t315 = (v10651 ^ v10605)
  t316 = (v10676 * v10655)
  t317 = -(v10678)
  t318 = (v10694 * v10655)
  t319 = (v10700 ^ v10605)
  t320 = (v10702 ^ v10696)
  t321 = (v10716 * v10655)
  t322 = (v10722 - v10718)
  t323 = extract<63:56>(v2048)
  t324 = extract<55:48>(v2048)
  t325 = extract<47:40>(v2048)
  t326 = extract<39:32>(v2048)
  t327 = extract<31:24>(v2048)
  t328 = extract<23:16>(v2048)
  t329 = extract<15:8>(v2048)
  t330 = extract<63:56>(v2050)
  t331 = extract<55:48>(v2050)
  t332 = extract<47:40>(v2050)
  t333 = extract<39:32>(v2050)
  t334 = extract<31:24>(v2050)
  t335 = extract<23:16>(v2050)
  t336 = extract<15:8>(v2050)
  t337 = extract<63:56>(v2054)
  t338 = extract<55:48>(v2054)
  t339 = extract<47:40>(v2054)
  t340 = extract<39:32>(v2054)
  t341 = extract<31:24>(v2054)
  t342 = extract<23:16>(v2054)
  t343 = extract<15:8>(v2054)
  t344 = extract<63:56>(v2058)
  t345 = extract<55:48>(v2058)
  t346 = extract<47:40>(v2058)
  t347 = extract<39:32>(v2058)
  t348 = extract<31:24>(v2058)
  t349 = extract<23:16>(v2058)
  t350 = extract<15:8>(v2058)
  t351 = extract<63:56>(v2056)
  t352 = extract<55:48>(v2056)
  t353 = extract<47:40>(v2056)
  t354 = extract<39:32>(v2056)
  t355 = extract<31:24>(v2056)
  t356 = extract<23:16>(v2056)
  t357 = extract<15:8>(v2056)
  t358 = extract<63:56>(v2051)
  t359 = extract<55:48>(v2051)
  t360 = extract<47:40>(v2051)
  t361 = extract<39:32>(v2051)
  t362 = extract<31:24>(v2051)
  t363 = extract<23:16>(v2051)
  t364 = extract<15:8>(v2051)
  t365 = extract<63:56>(v2053)
  t366 = extract<55:48>(v2053)
  t367 = extract<47:40>(v2053)
  t368 = extract<39:32>(v2053)
  t369 = extract<31:24>(v2053)
  t370 = extract<23:16>(v2053)
  t371 = extract<15:8>(v2053)
  t372 = extract<63:56>(v2055)
  t373 = extract<55:48>(v2055)
  t374 = extract<47:40>(v2055)
  t375 = extract<39:32>(v2055)
  t376 = extract<31:24>(v2055)
  t377 = extract<23:16>(v2055)
  t378 = extract<15:8>(v2055)
  t379 = extract<63:56>(v2057)
  t380 = extract<55:48>(v2057)
  t381 = extract<47:40>(v2057)
  t382 = extract<39:32>(v2057)
  t383 = extract<31:24>(v2057)
  t384 = extract<23:16>(v2057)
  t385 = extract<15:8>(v2057)
  t386 = extract<63:56>(v2403)
  t387 = extract<55:48>(v2403)
  t388 = extract<47:40>(v2403)
  t389 = extract<39:32>(v2403)
  t390 = extract<31:24>(v2403)
  t391 = extract<23:16>(v2403)
  t392 = extract<15:8>(v2403)
  t393 = extract<63:56>(v2059)
  t394 = extract<55:48>(v2059)
  t395 = extract<47:40>(v2059)
  t396 = extract<39:32>(v2059)
  t397 = extract<31:24>(v2059)
  t398 = extract<23:16>(v2059)
  t399 = extract<15:8>(v2059)
  t400 = extract<63:56>(v2049)
  t401 = extract<55:48>(v2049)
  t402 = extract<47:40>(v2049)
  t403 = extract<39:32>(v2049)
  t404 = extract<31:24>(v2049)
  t405 = extract<23:16>(v2049)
  t406 = extract<15:8>(v2049)
  t407 = extract<63:56>(v2826)
  t408 = extract<55:48>(v2826)
  t409 = extract<47:40>(v2826)
  t410 = extract<39:32>(v2826)
  t411 = extract<31:24>(v2826)
  t412 = extract<23:16>(v2826)
  t413 = extract<15:8>(v2826)
  t414 = extract<63:56>(v2839)
  t415 = extract<55:48>(v2839)
  t416 = extract<47:40>(v2839)
  t417 = extract<39:32>(v2839)
  t418 = extract<31:24>(v2839)
  t419 = extract<23:16>(v2839)
  t420 = extract<15:8>(v2839)
  t421 = extract<63:56>(v2941)
  t422 = extract<55:48>(v2941)
  t423 = extract<47:40>(v2941)
  t424 = extract<39:32>(v2941)
  t425 = extract<31:24>(v2941)
  t426 = extract<23:16>(v2941)
  t427 = extract<15:8>(v2941)
  t428 = extract<63:56>(v2998)
  t429 = extract<55:48>(v2998)
  t430 = extract<47:40>(v2998)
  t431 = extract<39:32>(v2998)
  t432 = extract<31:24>(v2998)
  t433 = extract<23:16>(v2998)
  t434 = extract<15:8>(v2998)
  t435 = extract<63:56>(v3013)
  t436 = extract<55:48>(v3013)
  t437 = extract<47:40>(v3013)
  t438 = extract<39:32>(v3013)
  t439 = extract<31:24>(v3013)
  t440 = extract<23:16>(v3013)
  t441 = extract<15:8>(v3013)
  t442 = extract<63:56>(v3039)
  t443 = extract<55:48>(v3039)
  t444 = extract<47:40>(v3039)
  t445 = extract<39:32>(v3039)
  t446 = extract<31:24>(v3039)
  t447 = extract<23:16>(v3039)
  t448 = extract<15:8>(v3039)
  t449 = extract<63:56>(v3052)
  t450 = extract<55:48>(v3052)
  t451 = extract<47:40>(v3052)
  t452 = extract<39:32>(v3052)
  t453 = extract<31:24>(v3052)
  t454 = extract<23:16>(v3052)
  t455 = extract<15:8>(v3052)
  t456 = extract<63:56>(v3078)
  t457 = extract<55:48>(v3078)
  t458 = extract<47:40>(v3078)
  t459 = extract<39:32>(v3078)
  t460 = extract<31:24>(v3078)
  t461 = extract<23:16>(v3078)
  t462 = extract<15:8>(v3078)
  t463 = extract<63:56>(v3091)
  t464 = extract<55:48>(v3091)
  t465 = extract<47:40>(v3091)
  t466 = extract<39:32>(v3091)
  t467 = extract<31:24>(v3091)
  t468 = extract<23:16>(v3091)
  t469 = extract<15:8>(v3091)
  t470 = extract<31:0>(v3346)
  t471 = (v3350 & 0x7fffffff)
  t472 = (v3361 + 0x4)
  t473 = (v3364 & 0x7fffffff)
  t474 = -(v3353)
  t475 = extract<31:0>((v3445 + v3423))
  t476 = (v3447 & 0x7fffffff)
  t477 = (v3373 - v3353)
  t478 = (v3447 + zext<?>(v3462))
  t479 = (v3468 & 0x7fffffff)
  t480 = (v3493 - v3452)
  t481 = -(v3452)
  t482 = ((((((~(v3439) & ~(v3443)) == 1) ? 0x1 : 0x0) & ((v3550 == 1) ? 0x1 : 0x0)) | (((~(v3537) & ~(v3541)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v3512) + zext<?>(v3521)))
  t483 = zext<?>(v3576)
  t484 = extract<31:0>(v3510)
  t485 = (v4057 & 0x7fffffff)
  t486 = (v4068 + 0x4)
  t487 = (v4071 & 0x7fffffff)
  t488 = -(v4060)
  t489 = (extract<31:0>(v3423) + extract<31:0>(v4134))
  t490 = (v4136 & 0x7fffffff)
  t491 = (v4080 - v4060)
  t492 = (v4136 + zext<?>(v4157))
  t493 = (v4163 & 0x7fffffff)
  t494 = (v4188 - v4147)
  t495 = -(v4147)
  t496 = ((((((~(v4128) & ~(v4132)) == 1) ? 0x1 : 0x0) & ((v4236 == 1) ? 0x1 : 0x0)) | (((~(v4223) & ~(v4227)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v3512) + zext<?>(v4207)))
  t497 = zext<?>(v4262)
  t498 = extract<63:56>(v4282)
  t499 = extract<55:48>(v4282)
  t500 = extract<47:40>(v4282)
  t501 = extract<39:32>(v4282)
  t502 = extract<31:24>(v4282)
  t503 = extract<23:16>(v4282)
  t504 = extract<15:8>(v4282)
  t505 = extract<31:0>(v3643)
  t506 = extract<31:0>((v3643 + v4302))
  t507 = extract<63:56>(v4302)
  t508 = extract<55:48>(v4302)
  t509 = extract<47:40>(v4302)
  t510 = extract<39:32>(v4302)
  t511 = extract<31:24>(v4302)
  t512 = extract<23:16>(v4302)
  t513 = extract<15:8>(v4302)
  t514 = extract<31:0>((v4309 + v4309))
  t515 = extract<63:56>(v4355)
  t516 = extract<55:48>(v4355)
  t517 = extract<47:40>(v4355)
  t518 = extract<39:32>(v4355)
  t519 = extract<31:24>(v4355)
  t520 = extract<23:16>(v4355)
  t521 = extract<15:8>(v4355)
  t522 = extract<31:0>(v4319)
  t523 = (extract<7:0>((v3643 + v4302)) & 0x1f)
  t524 = ((extract<7:0>((v3643 + v4302)) & 0x1f) - ((extract<7:0>((v3643 + v4302)) - extract<7:0>((v4309 + v4309))) & 0x1f))
  t525 = (v4580 - v4587)
  t526 = extract<31:0>(v4604)
  t527 = ((v4602 == 1) ? 0x1 : 0x0)
  t528 = extract<63:56>(v4466)
  t529 = extract<55:48>(v4466)
  t530 = extract<47:40>(v4466)
  t531 = extract<39:32>(v4466)
  t532 = extract<31:24>(v4466)
  t533 = extract<23:16>(v4466)
  t534 = extract<15:8>(v4466)
  t535 = (v4678 - v4685)
  t536 = extract<31:0>(v4702)
  t537 = ((v4700 == 1) ? 0x1 : 0x0)
  t538 = (v4704 & v4606)
  t539 = (v4773 - v4780)
  t540 = extract<31:0>(v4797)
  t541 = ((v4795 == 1) ? 0x1 : 0x0)
  t542 = (v4765 & v4799)
  t543 = extract<63:56>(v4875)
  t544 = extract<55:48>(v4875)
  t545 = extract<47:40>(v4875)
  t546 = extract<39:32>(v4875)
  t547 = extract<31:24>(v4875)
  t548 = extract<23:16>(v4875)
  t549 = extract<15:8>(v4875)
  t550 = extract<63:56>(v4986)
  t551 = extract<55:48>(v4986)
  t552 = extract<47:40>(v4986)
  t553 = extract<39:32>(v4986)
  t554 = extract<31:24>(v4986)
  t555 = extract<23:16>(v4986)
  t556 = extract<15:8>(v4986)
  t557 = extract<63:56>(v5009)
  t558 = extract<55:48>(v5009)
  t559 = extract<47:40>(v5009)
  t560 = extract<39:32>(v5009)
  t561 = extract<31:24>(v5009)
  t562 = extract<23:16>(v5009)
  t563 = extract<15:8>(v5009)
  t564 = extract<63:56>(v4864)
  t565 = extract<55:48>(v4864)
  t566 = extract<47:40>(v4864)
  t567 = extract<39:32>(v4864)
  t568 = extract<31:24>(v4863)
  t569 = extract<23:16>(v4863)
  t570 = extract<15:8>(v4863)
  t571 = extract<63:56>(v5261)
  t572 = extract<55:48>(v5261)
  t573 = extract<47:40>(v5261)
  t574 = extract<39:32>(v5261)
  t575 = extract<31:24>(v5261)
  t576 = extract<23:16>(v5261)
  t577 = extract<15:8>(v5261)
  t578 = extract<63:56>(v5284)
  t579 = extract<55:48>(v5284)
  t580 = extract<47:40>(v5284)
  t581 = extract<39:32>(v5284)
  t582 = extract<31:24>(v5284)
  t583 = extract<23:16>(v5284)
  t584 = extract<15:8>(v5284)
  t585 = extract<63:56>(v5321)
  t586 = extract<55:48>(v5321)
  t587 = extract<47:40>(v5321)
  t588 = extract<39:32>(v5321)
  t589 = extract<31:24>(v5321)
  t590 = extract<23:16>(v5321)
  t591 = extract<15:8>(v5321)
  t592 = extract<63:56>(v5336)
  t593 = extract<55:48>(v5336)
  t594 = extract<47:40>(v5336)
  t595 = extract<39:32>(v5336)
  t596 = extract<31:24>(v5336)
  t597 = extract<23:16>(v5336)
  t598 = extract<15:8>(v5336)
  t599 = extract<63:56>(v5351)
  t600 = extract<55:48>(v5351)
  t601 = extract<47:40>(v5351)
  t602 = extract<39:32>(v5351)
  t603 = extract<31:24>(v5351)
  t604 = extract<23:16>(v5351)
  t605 = extract<15:8>(v5351)
  t606 = extract<63:56>(v5366)
  t607 = extract<55:48>(v5366)
  t608 = extract<47:40>(v5366)
  t609 = extract<39:32>(v5366)
  t610 = extract<31:24>(v5366)
  t611 = extract<23:16>(v5366)
  t612 = extract<15:8>(v5366)
  t613 = (((((extract<7:0>(v4319) >> 0x5) + zext<?>(v4413)) - zext<?>(v4436)) << 0x5) | ((extract<7:0>((v3643 + v4302)) - extract<7:0>((v4309 + v4309))) & 0x1f))
  t614 = extract<31:0>(v6123)
  t615 = concat(v3815, v3816, v3817, v6092)
  t616 = extract<63:56>(v6278)
  t617 = extract<55:48>(v6278)
  t618 = extract<47:40>(v6278)
  t619 = extract<39:32>(v6278)
  t620 = extract<31:24>(v6278)
  t621 = extract<23:16>(v6278)
  t622 = extract<15:8>(v6278)
  t623 = (v6264 & v6257)
  t624 = extract<31:0>((v6265 + v6258))
  t625 = extract<63:56>(v6265)
  t626 = extract<55:48>(v6265)
  t627 = extract<47:40>(v6265)
  t628 = extract<39:32>(v6265)
  t629 = (v6331 - v6323)
  t630 = (v6349 - v6323)
  t631 = (v6257 & 0x1fffff)
  t632 = (v6331 & 0x1fffff)
  t633 = (v6358 & 0x1fffff)
  t634 = (v6264 >> 0x15)
  t635 = (v6257 >> 0x15)
  t636 = (v6323 >> 0x14)
  t637 = (v6379 - v6387)
  t638 = (v6379 - v6371)
  t639 = concat(v3817, v6092)
  t640 = zext<?>(v6528)
  t641 = zext<?>(v6544)
  t642 = (extract<31:0>(v6532) - extract<31:0>(v6510))
  t643 = (v6558 << 0x15)
  t644 = (v6567 | v6387)
  t645 = extract<31:0>((v6546 + v6530))
  t646 = (v6529 & v6545)
  t647 = (v6586 + v6586)
  t648 = (v6583 - v6594)
  t649 = (v6545 - v6583)
  t650 = (v6583 - v6605)
  t651 = (extract<15:0>(v6645) - zext<?>(v6649))
  t652 = zext<?>(v6672)
  t653 = extract<63:56>(v6830)
  t654 = extract<55:48>(v6830)
  t655 = extract<47:40>(v6830)
  t656 = extract<39:32>(v6830)
  t657 = extract<31:24>(v6830)
  t658 = extract<23:16>(v6830)
  t659 = extract<15:8>(v6830)
  t660 = (v6904 - v6911)
  t661 = extract<31:0>(v6928)
  t662 = (v7000 - v7007)
  t663 = (v7075 - v7082)
  t664 = (extract<31:0>(v7094) & extract<31:0>(v7024))
  t665 = extract<31:24>(v7096)
  t666 = extract<23:16>(v7096)
  t667 = extract<15:8>(v7096)
  t668 = (extract<31:0>(v8407) & 0x113ec4d9)
  t669 = (v8391 - v8375)
  t670 = (extract<31:0>(v8400) + zext<?>(v8424))
  t671 = (v8391 - v8439)
  t672 = (v8430 - (v8414 + zext<?>(v8448)))
  t673 = (v8454 + 0x189f626c)
  t674 = extract<31:0>(v8529)
  t675 = (v8531 >> 0x2)
  t676 = extract<63:56>(v8655)
  t677 = extract<55:48>(v8655)
  t678 = extract<47:40>(v8655)
  t679 = extract<39:32>(v8655)
  t680 = extract<31:24>(v8655)
  t681 = extract<23:16>(v8655)
  t682 = extract<15:8>(v8655)
  t683 = extract<31:0>(v8717)
  t684 = (extract<31:0>(v8717) + zext<?>(v8743))
  t685 = (v8749 - (v8733 + zext<?>(v8767)))
  t686 = extract<63:56>(v8828)
  t687 = extract<55:48>(v8828)
  t688 = extract<47:40>(v8828)
  t689 = extract<39:32>(v8828)
  t690 = extract<31:24>(v8828)
  t691 = extract<23:16>(v8828)
  t692 = extract<15:8>(v8828)
  t693 = extract<63:56>(v9041)
  t694 = extract<55:48>(v9041)
  t695 = extract<47:40>(v9041)
  t696 = extract<39:32>(v9041)
  t697 = extract<31:24>(v9041)
  t698 = extract<23:16>(v9041)
  t699 = extract<15:8>(v9041)
  t700 = extract<63:56>(v9072)
  t701 = extract<55:48>(v9072)
  t702 = extract<47:40>(v9072)
  t703 = extract<39:32>(v9072)
  t704 = extract<31:24>(v9072)
  t705 = extract<23:16>(v9072)
  t706 = extract<15:8>(v9072)
  t707 = extract<63:56>(v9371)
  t708 = extract<55:48>(v9371)
  t709 = extract<47:40>(v9371)
  t710 = extract<39:32>(v9371)
  t711 = extract<31:24>(v9371)
  t712 = extract<23:16>(v9371)
  t713 = extract<15:8>(v9371)
  t714 = (v9782 & extract<31:0>(v4604))
  t715 = extract<31:0>(v9859)
  t716 = (v9867 - 0x242ea06d)
  t717 = extract<31:0>(v9917)
  t718 = (v9990 - 0x242ea06d)
  t719 = (extract<31:0>(v10132) - 0x41b56655)
  t720 = (extract<31:0>(v10160) - 0x41b56655)
  t721 = extract<63:56>(v10483)
  t722 = extract<55:48>(v10483)
  t723 = extract<47:40>(v10483)
  t724 = extract<39:32>(v10483)
  t725 = extract<31:24>(v10483)
  t726 = extract<23:16>(v10483)
  t727 = extract<15:8>(v10483)
  t728 = extract<63:56>(v10491)
  t729 = extract<55:48>(v10491)
  t730 = extract<47:40>(v10491)
  t731 = extract<39:32>(v10491)
  t732 = extract<31:24>(v10491)
  t733 = extract<23:16>(v10491)
  t734 = extract<15:8>(v10491)
  t735 = extract<63:56>(v10523)
  t736 = extract<55:48>(v10523)
  t737 = extract<47:40>(v10523)
  t738 = extract<39:32>(v10523)
  t739 = extract<31:24>(v10523)
  t740 = extract<23:16>(v10523)
  t741 = extract<15:8>(v10523)
  t742 = extract<63:56>(v10521)
  t743 = extract<55:48>(v10521)
  t744 = extract<47:40>(v10521)
  t745 = extract<39:32>(v10521)
  t746 = extract<31:24>(v10521)
  t747 = extract<23:16>(v10521)
  t748 = extract<15:8>(v10521)
  t749 = extract<7:0>(v10669)
  t750 = (0x2 * extract<7:0>(v10669))
  t751 = (0x3 * extract<7:0>(v10669))
  t752 = (0x4 * extract<7:0>(v10669))
  t753 = (0x5 * extract<7:0>(v10669))
  t754 = (0x6 * extract<7:0>(v10669))
  t755 = (0x7 * extract<7:0>(v10669))
  t756 = (0x8 * extract<7:0>(v10669))
  t757 = (0x9 * extract<7:0>(v10669))
  t758 = (0xa * extract<7:0>(v10669))
  t759 = (0xb * extract<7:0>(v10669))
  t760 = (0xc * extract<7:0>(v10669))
  t761 = (0xd * extract<7:0>(v10669))
  t762 = (0xe * extract<7:0>(v10669))
  t763 = (0xf * extract<7:0>(v10669))
  t764 = (0x10 * extract<7:0>(v10669))
  t765 = (0x11 * extract<7:0>(v10669))
  t766 = (0x12 * extract<7:0>(v10669))
  t767 = (0x13 * extract<7:0>(v10669))
  t768 = (0x14 * extract<7:0>(v10669))
  t769 = (0x15 * extract<7:0>(v10669))
  t770 = (0x16 * extract<7:0>(v10669))
  t771 = (0x17 * extract<7:0>(v10669))
  t772 = (0x18 * extract<7:0>(v10669))
  t773 = (0x19 * extract<7:0>(v10669))
  t774 = (0x1a * extract<7:0>(v10669))
  t775 = (0x1b * extract<7:0>(v10669))
  t776 = (0x1c * extract<7:0>(v10669))
  t777 = (0x1d * extract<7:0>(v10669))
  t778 = (0x1e * extract<7:0>(v10669))
  t779 = (0x1f * extract<7:0>(v10669))
  t780 = (0x20 * extract<7:0>(v10669))
  t781 = (0x21 * extract<7:0>(v10669))
  t782 = (0x22 * extract<7:0>(v10669))
  t783 = (0x23 * extract<7:0>(v10669))
  t784 = (0x24 * extract<7:0>(v10669))
  t785 = (0x25 * extract<7:0>(v10669))
  t786 = (0x26 * extract<7:0>(v10669))
  t787 = (0x27 * extract<7:0>(v10669))
  t788 = (0x28 * extract<7:0>(v10669))
  t789 = (0x29 * extract<7:0>(v10669))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1429c4643: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14287d58c: mov rbp, rsp
    rbp = v2791;

    // 0x14287d596: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x14287d5a1: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x14287d5ad: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x14287d5b6: mov r15, qword ptr [r12 + 0xa8]
    r15 = v2315;

    // 0x14287d5be: mov r13, qword ptr [r12 + 0x1a8]
    r13 = v2752;

    // 0x14287d5fd: mov rax, rsi
    rax = v2898;

    // 0x14287d600: mov r9, rsi
    r9 = v2898;

    // 0x14287d61a: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x14287d627: mov r8, rdx
    r8 = v2896;

    // 0x14287d635: add rcx, rsi
    rcx = v2971;

    // 0x14287d638: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x14287d647: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2390;

    // 0x14287d64f: mov rax, qword ptr [r12 + 0xe8]
    rax = v2051;

    // 0x14287d65e: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2406;

    // 0x14287d66d: mov rax, qword ptr [r12 + 0xf8]
    rax = v2053;

    // 0x14287d67c: mov rax, qword ptr [r12 + 0x100]
    rax = v2055;

    // 0x14287d69a: mov rax, qword ptr [r12 + 0x150]
    rax = v2403;

    // 0x14287d6a9: mov r11, qword ptr [r12 + 0x170]
    r11 = v2049;

    // 0x14287d75e: mov rax, r9
    rax = v2902;

    // 0x14287d764: sub rax, rsi
    rax = v3283;

    // 0x14287d774: add rcx, rsi
    rcx = v3273;

    // 0x14287d77b: add rcx, r9
    rcx = v3309;

    // 0x14287d7a2: imul rdi, r11
    rdi = t1;

    // 0x14287d7a6: lea ebx, [r8 + rdi]
    rbx = t2;

    // 0x14287d7aa: and ebx, r10d
    rbx = t3;

    // 0x14287d7ad: lea esi, [r8 + rdi]
    rsi = t4;

    // 0x14287d7b1: add esi, 4
    rsi = t5;

    // 0x14287d7b4: and esi, r10d
    rsi = t6;

    // 0x14287d7b7: mov r11, r8
    r11 = v3331;

    // 0x14287d7cf: mov r14, rdi
    r14 = v3346;

    // 0x14287d7d2: shr r14, 0x1f
    r14 = t7;

    // 0x14287d7db: seta r9b
    r9 = t8;

    // 0x14287d7df: lea edx, [r9 + r14]
    rdx = t9;

    // 0x14287d7e3: lea ecx, [rdx + r11]
    rcx = t9;

    // 0x14287d7e7: and ecx, r10d
    rcx = t10;

    // 0x14287d7ec: adc r11d, edx
    r11 = t11;

    // 0x14287d7ef: mov ebx, r11d
    rbx = t11;

    // 0x14287d7f2: shl r11, 0x1f
    r11 = t12;

    // 0x14287d7f6: or rsi, r11
    rsi = t13;

    // 0x14287d7f9: and ebx, r10d
    rbx = t14;

    // 0x14287d800: mov r11, rdi
    r11 = v3346;

    // 0x14287d803: mov r10, rdi
    r10 = v3346;

    // 0x14287d806: shr r11, 0x3e
    r11 = t15;

    // 0x14287d80c: adc r8b, r11b
    r8 = t16;

    // 0x14287d812: seta cl
    rcx = t17;

    // 0x14287d81b: sete dl
    rdx = t18;

    // 0x14287d81e: and r9b, dl
    r9 = t19;

    // 0x14287d821: or r9b, cl
    r9 = t20;

    // 0x14287d824: add r9b, r8b
    r9 = t21;

    // 0x14287d827: movzx eax, r9b
    rax = t22;

    // 0x14287d82b: shl rax, 0x3e
    rax = t23;

    // 0x14287d839: and rsi, rcx
    rsi = t24;

    // 0x14287d83c: or rsi, rax
    rsi = t25;

    // 0x14287d83f: mov r8, qword ptr [rbp - 0x70]
    r8 = v3260;

    // 0x14287d843: mov dl, byte ptr [rbp - 0x10]
    rdx = t26;

    // 0x14287d846: or dl, r8b
    rdx = t26;

    // 0x14287d850: mov rax, rcx
    rax = v3614;

    // 0x14287d853: sub rax, rsi
    rax = t27;

    // 0x14287d85d: imul rax, rdx
    rax = v3618;

    // 0x14287d861: mov sil, byte ptr [rax + rsi]
    rsi = t28;

    // 0x14287d865: mov r9, qword ptr [rbp - 0x18]
    r9 = v2852;

    // 0x14287d869: mov r12, r9
    r12 = v3645;

    // 0x14287d86f: mov rdx, rcx
    rdx = v3614;

    // 0x14287d908: mov rbx, r8
    rbx = v3603;

    // 0x14287d94e: mov r15, qword ptr [rbp - 0x78]
    r15 = v2896;

    // 0x14287d959: sub rax, rcx
    rax = v3888;

    // 0x14287d969: mov rdi, qword ptr [rbp - 0x130]
    rdi = v3011;

    // 0x14287d973: add r8, rcx
    r8 = v3916;

    // 0x14287d97a: add r8, rdx
    r8 = v3924;

    // 0x14287d998: mov r8, qword ptr [rbp - 0x20]
    r8 = v2904;

    // 0x14287d9b3: add rdx, rax
    rdx = v3981;

    // 0x14287d9db: mov rdi, rcx
    rdi = v3946;

    // 0x14287d9e7: lea edx, [rdi + r10]
    rdx = t29;

    // 0x14287d9eb: and edx, r9d
    rdx = t30;

    // 0x14287d9ee: lea r15d, [rdi + r10]
    r15 = t31;

    // 0x14287d9f2: add r15d, 4
    r15 = t32;

    // 0x14287d9f6: and r15d, r9d
    r15 = t33;

    // 0x14287d9f9: mov r8, rdi
    r8 = v4046;

    // 0x14287d9fc: mov rbx, rdi
    rbx = v4046;

    // 0x14287da11: seta al
    rax = t34;

    // 0x14287da14: add r14d, eax
    r14 = t35;

    // 0x14287da17: lea ecx, [r14 + r8]
    rcx = t35;

    // 0x14287da1b: and ecx, r9d
    rcx = t36;

    // 0x14287da21: adc r8d, r14d
    r8 = t37;

    // 0x14287da24: mov edx, r8d
    rdx = t37;

    // 0x14287da27: shl r8, 0x1f
    r8 = t38;

    // 0x14287da2b: or r15, r8
    r15 = t39;

    // 0x14287da2e: and edx, r9d
    rdx = t40;

    // 0x14287da31: mov r8, rbx
    r8 = v4090;

    // 0x14287da3a: adc r8b, r11b
    r8 = t41;

    // 0x14287da3f: seta cl
    rcx = t42;

    // 0x14287da49: sete dl
    rdx = t43;

    // 0x14287da4c: and al, dl
    rax = t44;

    // 0x14287da4e: or al, cl
    rax = t45;

    // 0x14287da50: add al, r8b
    rax = t46;

    // 0x14287da53: movzx eax, al
    rax = t47;

    // 0x14287da56: shl rax, 0x3e
    rax = t48;

    // 0x14287da64: and r15, rcx
    r15 = t49;

    // 0x14287da67: or r15, rax
    r15 = t50;

    // 0x14287da78: imul rdx, qword ptr [rbp - 0x68]
    rdx = t51;

    // 0x14287da7d: mov ecx, esi
    rcx = t52;

    // 0x14287da7f: and cl, dl
    rcx = t53;

    // 0x14287da81: lea eax, [rsi + rdx]
    rax = t54;

    // 0x14287da84: mov r8, rdx
    r8 = v4302;

    // 0x14287da8e: mov edx, eax
    rdx = t54;

    // 0x14287da90: lea edi, [rcx + rcx]
    rdi = t55;

    // 0x14287da93: sub al, dil
    rax = t56;

    // 0x14287da9d: sub rdi, r15
    rdi = t57;

    // 0x14287daa0: imul rdi, qword ptr [rbp - 0x10]
    rdi = v4347;

    // 0x14287daac: mov edi, esi
    rdi = t58;

    // 0x14287daae: and dil, 0x1f
    rdi = t59;

    // 0x14287dab2: and dl, 0x1f
    rdx = t60;

    // 0x14287dab5: shr sil, 5
    rsi = t28;

    // 0x14287dab9: mov ebx, r8d
    rbx = t61;

    // 0x14287dabc: shr bl, 5
    rbx = t62;

    // 0x14287dabf: shr cl, 4
    rcx = t53;

    // 0x14287dac5: adc bl, sil
    rbx = t63;

    // 0x14287dac8: and al, 0x1f
    rax = t64;

    // 0x14287dacc: sbb bl, cl
    rbx = t65;

    // 0x14287dace: shl bl, 5
    rbx = t66;

    // 0x14287dad1: or bl, al
    rbx = t67;

    // 0x14287dadd: mov r14, r10
    r14 = v3510;

    // 0x14287dae0: mov r8, r10
    r8 = v3510;

    // 0x14287dae3: xor r8, rsi
    r8 = t68;

    // 0x14287dae6: imul r8, rsi
    r8 = t69;

    // 0x14287daea: mov rcx, r8
    rcx = v4477;

    // 0x14287daed: shr rcx, 0x3c
    rcx = t70;

    // 0x14287daf1: mov rax, r8
    rax = v4477;

    // 0x14287daf4: shr rax, 0x20
    rax = t71;

    // 0x14287daf8: shr rax, cl
    rax = t72;

    // 0x14287db05: xor r10, rdx
    r10 = t73;

    // 0x14287db08: imul r10, rdx
    r10 = t74;

    // 0x14287db0c: mov rcx, r10
    rcx = v4515;

    // 0x14287db0f: shr rcx, 0x3c
    rcx = t75;

    // 0x14287db13: mov r11, r10
    r11 = v4515;

    // 0x14287db16: shr r11, 0x20
    r11 = t76;

    // 0x14287db1a: shr r11, cl
    r11 = t77;

    // 0x14287db1d: xor rax, r8
    rax = t78;

    // 0x14287db20: imul rax, rsi
    rax = t79;

    // 0x14287db24: xor r11, r10
    r11 = t80;

    // 0x14287db27: imul r11, rdx
    r11 = t81;

    // 0x14287db32: mov r9, qword ptr [rbp - 0x118]
    r9 = v3026;

    // 0x14287db39: mov r15, r9
    r15 = v4568;

    // 0x14287db3f: xor rax, r11
    rax = t82;

    // 0x14287db51: sete dl
    rdx = t83;

    // 0x14287db54: mov edi, edx
    rdi = t84;

    // 0x14287db6d: mov rdx, r14
    rdx = v4466;

    // 0x14287db70: xor rdx, rax
    rdx = t85;

    // 0x14287db73: imul rdx, rax
    rdx = t86;

    // 0x14287db77: mov rcx, rdx
    rcx = v4638;

    // 0x14287db7a: shr rcx, 0x3c
    rcx = t87;

    // 0x14287db7e: mov rsi, rdx
    rsi = v4638;

    // 0x14287db81: shr rsi, 0x20
    rsi = t88;

    // 0x14287db85: shr rsi, cl
    rsi = t89;

    // 0x14287db88: xor rsi, rdx
    rsi = t90;

    // 0x14287db8b: imul rsi, rax
    rsi = t91;

    // 0x14287db8f: xor rsi, r11
    rsi = t92;

    // 0x14287dba1: sete cl
    rcx = t93;

    // 0x14287dba4: mov r8d, ecx
    r8 = t94;

    // 0x14287dbb7: mov rdx, r14
    rdx = v4466;

    // 0x14287dbba: xor rdx, rax
    rdx = t95;

    // 0x14287dbbd: imul rdx, rax
    rdx = t96;

    // 0x14287dbc1: mov rcx, rdx
    rcx = v4725;

    // 0x14287dbc4: shr rcx, 0x3c
    rcx = t97;

    // 0x14287dbc8: mov rsi, rdx
    rsi = v4725;

    // 0x14287dbcb: shr rsi, 0x20
    rsi = t98;

    // 0x14287dbcf: shr rsi, cl
    rsi = t99;

    // 0x14287dbd2: xor rsi, rdx
    rsi = t100;

    // 0x14287dbd5: imul rsi, rax
    rsi = t101;

    // 0x14287dbd9: and r8d, edi
    r8 = t102;

    // 0x14287dbdc: xor rsi, r11
    rsi = t103;

    // 0x14287dbee: sete cl
    rcx = t104;

    // 0x14287dbf1: mov edx, ecx
    rdx = t105;

    // 0x14287dc06: mov r14, qword ptr [rbp - 0x18]
    r14 = v2852;

    // 0x14287dc2d: and r8d, edx
    r8 = t106;

    // 0x14287dc30: imul rax, r8
    rax = t107;

    // 0x14287dc34: lea rdx, [rax + r10]
    rdx = t108;

    // 0x14287dc46: sub rdx, rsi
    rdx = t109;

    // 0x14287dc4e: mov rdi, rsi
    rdi = v4888;

    // 0x14287dc51: add rsi, rdx
    rsi = v4888;

    // 0x14287dc5b: sub rcx, rdx
    rcx = v4855;

    // 0x14287dc6b: mov rsi, rdx
    rsi = v4933;

    // 0x14287dc6e: mov rcx, r9
    rcx = v4568;

    // 0x14287dc7d: imul r15, r8
    r15 = t110;

    // 0x14287dc81: mov rdx, r10
    rdx = v4566;

    // 0x14287dc87: mov r10, rdi
    r10 = v4968;

    // 0x14287dc8a: sub rdi, r15
    rdi = t111;

    // 0x14287dc8d: add r15, rdx
    r15 = t112;

    // 0x14287dc97: mov r12, rdx
    r12 = v4966;

    // 0x14287dc9a: mov r15, qword ptr [rbp - 0x10]
    r15 = v3626;

    // 0x14287dc9e: imul rdi, r15
    rdi = v4978;

    // 0x14287dcb5: mov rdx, rcx
    rdx = v4943;

    // 0x14287dcb8: mov rdi, rcx
    rdi = v4943;

    // 0x14287dcca: mov rsi, rdx
    rsi = v5067;

    // 0x14287dcd1: or r9, rsi
    r9 = v4955;

    // 0x14287dcd4: mov rsi, rdi
    rsi = v5041;

    // 0x14287dd00: add r9, rcx
    r9 = v5142;

    // 0x14287dd41: imul r9, r8
    r9 = t113;

    // 0x14287dd45: mov rcx, r10
    rcx = v4976;

    // 0x14287dd48: sub rcx, r9
    rcx = t114;

    // 0x14287dd4b: mov rdi, rcx
    rdi = v5229;

    // 0x14287dd4e: add r9, r12
    r9 = t115;

    // 0x14287dd51: imul rsi, r8
    rsi = t116;

    // 0x14287dd55: mov rcx, r10
    rcx = v4976;

    // 0x14287dd58: sub rcx, rsi
    rcx = t117;

    // 0x14287dd5b: add rsi, r12
    rsi = t118;

    // 0x14287dd62: imul rdx, r8
    rdx = t119;

    // 0x14287dd66: add r12, rdx
    r12 = t120;

    // 0x14287dd70: mov rsi, r10
    rsi = v4976;

    // 0x14287dd73: sub rsi, rdx
    rsi = t121;

    // 0x14287dd76: sub r10, rax
    r10 = t122;

    // 0x14287dd79: imul rdi, r15
    rdi = v5237;

    // 0x14287dd81: imul rcx, r15
    rcx = v5253;

    // 0x14287dd89: imul rsi, r15
    rsi = v5305;

    // 0x14287dd94: imul r10, r15
    r10 = v5313;

    // 0x14287dda9: mov rdi, qword ptr [rbp - 0x40]
    rdi = v3331;

    // 0x14287ddad: mov rdx, rdi
    rdx = v5383;

    // 0x14287ddb0: xor rdx, rax
    rdx = v5381;

    // 0x14287ddb7: mov rcx, rdx
    rcx = v5394;

    // 0x14287ddbe: mov r10, rdx
    r10 = v5394;

    // 0x14287ddd5: mov rsi, rdi
    rsi = v5383;

    // 0x14287ddd8: mov r8, rdi
    r8 = v5383;

    // 0x14287dddb: xor rsi, rdx
    rsi = v5430;

    // 0x14287dde2: mov rcx, rsi
    rcx = v5443;

    // 0x14287dde9: mov rdi, rsi
    rdi = v5443;

    // 0x14287de08: mov rdx, r8
    rdx = v5434;

    // 0x14287de0b: xor rdx, rax
    rdx = v5487;

    // 0x14287de12: mov rcx, rdx
    rcx = v5498;

    // 0x14287de19: mov rsi, rdx
    rsi = v5498;

    // 0x14287de44: mov rsi, r8
    rsi = v5434;

    // 0x14287de47: xor rsi, rdx
    rsi = v5554;

    // 0x14287de4e: mov rcx, rsi
    rcx = v5565;

    // 0x14287de55: mov r14, rsi
    r14 = v5565;

    // 0x14287de9a: mov r12, r13
    r12 = v2854;

    // 0x14287ded8: mov rax, r8
    rax = v5434;

    // 0x14287dedb: xor rax, rsi
    rax = v5736;

    // 0x14287dee2: mov rcx, rax
    rcx = v5747;

    // 0x14287dee9: mov r14, rax
    r14 = v5747;

    // 0x14287df14: mov r13, rax
    r13 = v5808;

    // 0x14287df28: mov rdi, qword ptr [rbp - 0x110]
    rdi = v3065;

    // 0x14287df2f: mov r10, rdi
    r10 = v5830;

    // 0x14287df32: xor r10, r8
    r10 = v5828;

    // 0x14287df39: mov rcx, r10
    rcx = v5841;

    // 0x14287df40: mov rdx, r10
    rdx = v5841;

    // 0x14287df54: mov rax, rdi
    rax = v5830;

    // 0x14287df57: xor rax, rsi
    rax = v5870;

    // 0x14287df5e: mov rcx, rax
    rcx = v5881;

    // 0x14287df65: mov r14, rax
    r14 = v5881;

    // 0x14287df6c: shr r14, cl
    r14 = v5896;

    // 0x14287df81: mov r13, r12
    r13 = v5668;

    // 0x14287df87: mov rax, qword ptr [rbp - 0x78]
    rax = v2896;

    // 0x14287df9e: sub rsi, r15
    rsi = v5960;

    // 0x14287dfa9: mov rcx, qword ptr [rbp - 0x18]
    rcx = v4864;

    // 0x14287dfd5: mov r8, rdi
    r8 = v5830;

    // 0x14287dfd8: mov rsi, rdi
    rsi = v5830;

    // 0x14287dfdb: xor rsi, rax
    rsi = v6028;

    // 0x14287dfe2: mov rcx, rsi
    rcx = v6041;

    // 0x14287dfe9: mov rdi, rsi
    rdi = v6041;

    // 0x14287dffd: mov r14, qword ptr [rbp - 0x20]
    r14 = v3989;

    // 0x14287e001: mov r12, qword ptr [rbp - 0x38]
    r12 = v4027;

    // 0x14287e009: mov rcx, qword ptr [rbp - 0x50]
    rcx = v4282;

    // 0x14287e00d: mov r14, qword ptr [rbp - 0xc8]
    r14 = v4355;

    // 0x14287e02f: setne bl
    rbx = t123;

    // 0x14287e042: mov rsi, r8
    rsi = v6030;

    // 0x14287e045: xor rsi, rax
    rsi = v6129;

    // 0x14287e04c: mov rcx, rsi
    rcx = v6140;

    // 0x14287e053: mov rdi, rsi
    rdi = v6140;

    // 0x14287e067: mov eax, ebx
    rax = t124;

    // 0x14287e069: or al, r10b
    rax = t125;

    // 0x14287e08b: mov rsi, qword ptr [rbp - 0x128]
    rsi = v4466;

    // 0x14287e092: xor rsi, rdx
    rsi = t126;

    // 0x14287e095: imul rsi, rdx
    rsi = t127;

    // 0x14287e099: mov rcx, rsi
    rcx = v6224;

    // 0x14287e09c: shr rcx, 0x3c
    rcx = t128;

    // 0x14287e0a0: mov rdi, rsi
    rdi = v6224;

    // 0x14287e0a3: shr rdi, 0x20
    rdi = t129;

    // 0x14287e0a7: shr rdi, cl
    rdi = t130;

    // 0x14287e0aa: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v4986;

    // 0x14287e0b1: mov r8, qword ptr [rbp - 0xa8]
    r8 = v5009;

    // 0x14287e0b8: mov ecx, dword ptr [r8 + rcx]
    rcx = t131;

    // 0x14287e0bc: mov r8, qword ptr [rbp - 0xc0]
    r8 = v4904;

    // 0x14287e0c3: mov rbx, qword ptr [rbp - 0xb0]
    rbx = v5024;

    // 0x14287e0ca: mov r8d, dword ptr [rbx + r8]
    r8 = t132;

    // 0x14287e0ce: xor rdi, rsi
    rdi = t133;

    // 0x14287e0d1: imul rdi, rdx
    rdi = t134;

    // 0x14287e0d5: xor rdi, r11
    rdi = t135;

    // 0x14287e0d8: mov r11, rdi
    r11 = v6278;

    // 0x14287e0e2: mov rbx, qword ptr [rbp - 0x10]
    rbx = v5970;

    // 0x14287e0e6: add rbx, r15
    rbx = v5932;

    // 0x14287e0ed: mov rdx, r8
    rdx = v6265;

    // 0x14287e0f0: mov edi, edx
    rdi = t132;

    // 0x14287e0f2: and edi, ecx
    rdi = t136;

    // 0x14287e0f4: lea esi, [r8 + rcx]
    rsi = t137;

    // 0x14287e0f8: mov r15, r8
    r15 = v6265;

    // 0x14287e102: mov r14d, esi
    r14 = t137;

    // 0x14287e105: sub esi, edi
    rsi = t138;

    // 0x14287e107: sub esi, edi
    rsi = t139;

    // 0x14287e10f: mov edx, ecx
    rdx = t131;

    // 0x14287e111: and edx, r8d
    rdx = t140;

    // 0x14287e114: and r14d, r8d
    r14 = t141;

    // 0x14287e117: and esi, r8d
    rsi = t142;

    // 0x14287e11a: or al, r10b
    rax = t125;

    // 0x14287e120: mov r12, qword ptr [rbp - 0x18]
    r12 = v5987;

    // 0x14287e12b: mov r8, r11
    r8 = v6285;

    // 0x14287e12e: sub r8, rbx
    r8 = v6424;

    // 0x14287e13b: add rbx, r8
    rbx = t143;

    // 0x14287e151: mov r11d, r15d
    r11 = t132;

    // 0x14287e154: shr r11d, 0x15
    r11 = t144;

    // 0x14287e158: shr ecx, 0x15
    rcx = t145;

    // 0x14287e15b: shr edi, 0x14
    rdi = t146;

    // 0x14287e161: adc di, 0
    rdi = t147;

    // 0x14287e168: mov rdx, qword ptr [rbp - 0x80]
    rdx = v5321;

    // 0x14287e16c: movzx edx, word ptr [rdx + r9]
    rdx = t148;

    // 0x14287e171: adc cx, r11w
    rcx = t149;

    // 0x14287e175: mov r9, qword ptr [rbp - 0x30]
    r9 = v5261;

    // 0x14287e179: mov r10, qword ptr [rbp - 0x28]
    r10 = v5336;

    // 0x14287e17d: movzx r9d, word ptr [r10 + r9]
    r9 = t150;

    // 0x14287e182: mov r10, qword ptr [rbp - 0x98]
    r10 = v5284;

    // 0x14287e189: mov r11, qword ptr [rbp - 0x90]
    r11 = v5351;

    // 0x14287e190: mov r14b, byte ptr [rbp - 1]
    r14 = t151;

    // 0x14287e198: sub ecx, edi
    rcx = t152;

    // 0x14287e19a: shl ecx, 0x15
    rcx = t153;

    // 0x14287e19d: or ecx, esi
    rcx = t154;

    // 0x14287e19f: lea esi, [r9 + rdx]
    rsi = t155;

    // 0x14287e1a3: and edx, r9d
    rdx = t156;

    // 0x14287e1a6: add edx, edx
    rdx = t157;

    // 0x14287e1a8: mov edi, esi
    rdi = t155;

    // 0x14287e1aa: sub edi, edx
    rdi = t158;

    // 0x14287e1ac: mov rdx, rdi
    rdx = v6606;

    // 0x14287e1af: shl rdx, 0x20
    rdx = t159;

    // 0x14287e1b3: or rcx, rdx
    rcx = t160;

    // 0x14287e1bb: seta dl
    rdx = t161;

    // 0x14287e1c0: sbb dx, 0
    rdx = t162;

    // 0x14287e1ce: and rdi, rcx
    rdi = t163;

    // 0x14287e1d1: movzx ecx, dx
    rcx = t164;

    // 0x14287e1d4: shl rcx, 0x35
    rcx = t165;

    // 0x14287e1d8: or rdi, rcx
    rdi = t166;

    // 0x14287e1e5: mov r9, rdi
    r9 = v6683;

    // 0x14287e1e8: xor r9, rdx
    r9 = t167;

    // 0x14287e1eb: imul r9, rdx
    r9 = t168;

    // 0x14287e1ef: mov rcx, r9
    rcx = v6701;

    // 0x14287e1f2: shr rcx, 0x3c
    rcx = t169;

    // 0x14287e1f6: mov rsi, r9
    rsi = v6701;

    // 0x14287e1f9: shr rsi, 0x20
    rsi = t170;

    // 0x14287e1fd: shr rsi, cl
    rsi = t171;

    // 0x14287e20a: mov r14, rdi
    r14 = v6683;

    // 0x14287e20d: xor r14, r11
    r14 = t172;

    // 0x14287e210: imul r14, r11
    r14 = t173;

    // 0x14287e214: mov rcx, r14
    rcx = v6741;

    // 0x14287e217: shr rcx, 0x3c
    rcx = t174;

    // 0x14287e21b: mov r10, r14
    r10 = v6741;

    // 0x14287e21e: shr r10, 0x20
    r10 = t175;

    // 0x14287e222: shr r10, cl
    r10 = t176;

    // 0x14287e225: xor rsi, r9
    rsi = t177;

    // 0x14287e228: imul rsi, rdx
    rsi = t178;

    // 0x14287e22c: xor r10, r14
    r10 = t179;

    // 0x14287e22f: imul r10, r11
    r10 = t180;

    // 0x14287e23a: sub r8, rbx
    r8 = v6426;

    // 0x14287e247: add r15, r8
    r15 = t181;

    // 0x14287e24a: xor r10, rsi
    r10 = t182;

    // 0x14287e263: mov r8, rdi
    r8 = v6683;

    // 0x14287e266: xor r8, rax
    r8 = t183;

    // 0x14287e269: imul r8, rax
    r8 = t184;

    // 0x14287e26d: mov rcx, r8
    rcx = v6856;

    // 0x14287e270: shr rcx, 0x3c
    rcx = t185;

    // 0x14287e274: mov r9, r8
    r9 = v6856;

    // 0x14287e277: shr r9, 0x20
    r9 = t186;

    // 0x14287e27b: shr r9, cl
    r9 = t187;

    // 0x14287e27e: xor r9, r8
    r9 = t188;

    // 0x14287e281: imul r9, rax
    r9 = t189;

    // 0x14287e285: add r15, r10
    r15 = t190;

    // 0x14287e288: xor r9, rsi
    r9 = t191;

    // 0x14287e29a: sete cl
    rcx = t192;

    // 0x14287e29d: mov edx, ecx
    rdx = t193;

    // 0x14287e2af: mov r8, rdi
    r8 = v6683;

    // 0x14287e2b2: xor r8, rax
    r8 = t194;

    // 0x14287e2b5: imul r8, rax
    r8 = t195;

    // 0x14287e2b9: mov rcx, r8
    rcx = v6951;

    // 0x14287e2bc: shr rcx, 0x3c
    rcx = t196;

    // 0x14287e2c0: mov r9, r8
    r9 = v6951;

    // 0x14287e2c3: shr r9, 0x20
    r9 = t197;

    // 0x14287e2c7: shr r9, cl
    r9 = t198;

    // 0x14287e2ca: xor r9, r8
    r9 = t199;

    // 0x14287e2cd: imul r9, rax
    r9 = t200;

    // 0x14287e2d1: mov r10, r12
    r10 = v6404;

    // 0x14287e2d7: xor r9, rsi
    r9 = t201;

    // 0x14287e2e9: sete al
    rax = t202;

    // 0x14287e2f6: xor rdi, r8
    rdi = t203;

    // 0x14287e2f9: imul rdi, r8
    rdi = t204;

    // 0x14287e2fd: mov rcx, rdi
    rcx = v7035;

    // 0x14287e300: shr rcx, 0x3c
    rcx = t205;

    // 0x14287e304: mov r9, rdi
    r9 = v7035;

    // 0x14287e307: shr r9, 0x20
    r9 = t206;

    // 0x14287e30b: shr r9, cl
    r9 = t207;

    // 0x14287e30e: xor r9, rdi
    r9 = t208;

    // 0x14287e311: imul r9, r8
    r9 = t209;

    // 0x14287e315: xor r9, rsi
    r9 = t210;

    // 0x14287e32a: sete cl
    rcx = t211;

    // 0x14287e32d: and ecx, eax
    rcx = t212;

    // 0x14287e335: mov rax, r10
    rax = v6993;

    // 0x14287e342: mov rax, qword ptr [rbp - 0x10]
    rax = v6300;

    // 0x14287e34a: mov rax, rcx
    rax = v7137;

    // 0x14287e34d: mov r11, rcx
    r11 = v7137;

    // 0x14287e357: sub rax, r15
    rax = v7154;

    // 0x14287e364: add r12, rax
    r12 = v7170;

    // 0x14287e371: mov r10, qword ptr [rbp - 0x60]
    r10 = v2941;

    // 0x14287e375: mov rdi, r10
    rdi = v7182;

    // 0x14287e378: xor rdi, rsi
    rdi = t213;

    // 0x14287e37b: imul rdi, rsi
    rdi = t214;

    // 0x14287e37f: mov rcx, rdi
    rcx = v7193;

    // 0x14287e382: shr rcx, 0x3c
    rcx = t215;

    // 0x14287e386: mov rax, rdi
    rax = v7193;

    // 0x14287e389: shr rax, 0x20
    rax = t216;

    // 0x14287e38d: shr rax, cl
    rax = t217;

    // 0x14287e390: xor rax, rdi
    rax = t218;

    // 0x14287e39d: mov r9, r10
    r9 = v7182;

    // 0x14287e3a0: xor r9, r8
    r9 = t219;

    // 0x14287e3a3: imul r9, r8
    r9 = t220;

    // 0x14287e3a7: mov rcx, r9
    rcx = v7240;

    // 0x14287e3aa: shr rcx, 0x3c
    rcx = t221;

    // 0x14287e3ae: mov rdi, r9
    rdi = v7240;

    // 0x14287e3b1: shr rdi, 0x20
    rdi = t222;

    // 0x14287e3b5: shr rdi, cl
    rdi = t223;

    // 0x14287e3b8: imul rax, rsi
    rax = t224;

    // 0x14287e3bc: xor rdi, r9
    rdi = t225;

    // 0x14287e3bf: imul rdi, r8
    rdi = t226;

    // 0x14287e3c3: xor rdi, rax
    rdi = t227;

    // 0x14287e3d0: mov r8, r10
    r8 = v7182;

    // 0x14287e3d3: xor r8, rsi
    r8 = t228;

    // 0x14287e3d6: imul r8, rsi
    r8 = t229;

    // 0x14287e3da: mov rcx, r8
    rcx = v7302;

    // 0x14287e3dd: shr rcx, 0x3c
    rcx = t230;

    // 0x14287e3e1: mov r9, r8
    r9 = v7302;

    // 0x14287e3e4: shr r9, 0x20
    r9 = t231;

    // 0x14287e3e8: shr r9, cl
    r9 = t232;

    // 0x14287e3f5: xor rcx, rdi
    rcx = t233;

    // 0x14287e3f8: xor r9, r8
    r9 = t234;

    // 0x14287e3fb: imul r9, rsi
    r9 = t235;

    // 0x14287e3ff: xor r9, rax
    r9 = t236;

    // 0x14287e40c: xor rsi, r9
    rsi = t237;

    // 0x14287e40f: or rsi, rcx
    rsi = t238;

    // 0x14287e41c: mov r8, r10
    r8 = v7182;

    // 0x14287e41f: xor r8, rdi
    r8 = t239;

    // 0x14287e422: imul r8, rdi
    r8 = t240;

    // 0x14287e426: mov rcx, r8
    rcx = v7385;

    // 0x14287e429: shr rcx, 0x3c
    rcx = t241;

    // 0x14287e42d: mov r9, r8
    r9 = v7385;

    // 0x14287e430: shr r9, 0x20
    r9 = t242;

    // 0x14287e434: shr r9, cl
    r9 = t243;

    // 0x14287e437: xor r9, r8
    r9 = t244;

    // 0x14287e43a: imul r9, rdi
    r9 = t245;

    // 0x14287e43e: xor r9, rax
    r9 = t246;

    // 0x14287e44b: xor rcx, r9
    rcx = t247;

    // 0x14287e451: mov r14, qword ptr [rbp - 0x70]
    r14 = v3260;

    // 0x14287e466: or rcx, rsi
    rcx = t248;

    // 0x14287e469: sete dl
    rdx = t249;

    // 0x14287e476: mov rdi, r10
    rdi = v7182;

    // 0x14287e479: xor rdi, rsi
    rdi = t250;

    // 0x14287e47c: imul rdi, rsi
    rdi = t251;

    // 0x14287e480: mov rcx, rdi
    rcx = v7496;

    // 0x14287e483: shr rcx, 0x3c
    rcx = t252;

    // 0x14287e487: mov r9, rdi
    r9 = v7496;

    // 0x14287e48a: shr r9, 0x20
    r9 = t253;

    // 0x14287e48e: shr r9, cl
    r9 = t254;

    // 0x14287e491: xor r9, rdi
    r9 = t255;

    // 0x14287e494: imul r9, rsi
    r9 = t256;

    // 0x14287e498: xor r9, rax
    r9 = t257;

    // 0x14287e49b: sub r9, r11
    r9 = v7536;

    // 0x14287e49e: sub r9, r15
    r9 = v7543;

    // 0x14287e4a1: sub r9, r12
    r9 = v7551;

    // 0x14287e4ae: add r8, r9
    r8 = t258;

    // 0x14287e4bb: mov rbx, qword ptr [rbp - 0x58]
    rbx = v4046;

    // 0x14287e4bf: mov rdi, rbx
    rdi = v7579;

    // 0x14287e4c2: xor rdi, rsi
    rdi = v7577;

    // 0x14287e4c9: mov rcx, rdi
    rcx = v7590;

    // 0x14287e4d0: mov rax, rdi
    rax = v7590;

    // 0x14287e4e4: mov r11, rbx
    r11 = v7579;

    // 0x14287e4e7: xor r11, r9
    r11 = v7619;

    // 0x14287e4ee: mov rcx, r11
    rcx = v7630;

    // 0x14287e4f5: mov r13, r11
    r13 = v7630;

    // 0x14287e53d: mov rdi, rbx
    rdi = v7579;

    // 0x14287e540: xor rdi, rsi
    rdi = v7736;

    // 0x14287e547: mov rcx, rdi
    rcx = v7747;

    // 0x14287e54e: mov r9, rdi
    r9 = v7747;

    // 0x14287e589: mov r9, rbx
    r9 = v7579;

    // 0x14287e58c: xor r9, rdi
    r9 = v7829;

    // 0x14287e593: mov rcx, r9
    rcx = v7840;

    // 0x14287e59a: mov r11, r9
    r11 = v7840;

    // 0x14287e5a4: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v4875;

    // 0x14287e5ab: mov r10, qword ptr [rbp - 0x88]
    r10 = v5366;

    // 0x14287e5bd: mov rcx, qword ptr [rbp - 0x30]
    rcx = v5261;

    // 0x14287e5c1: mov r10, qword ptr [rbp - 0x28]
    r10 = v5336;

    // 0x14287e5fd: mov rdx, rcx
    rdx = v7941;

    // 0x14287e60a: xor rbx, rsi
    rbx = v7950;

    // 0x14287e611: mov rcx, rbx
    rcx = v7959;

    // 0x14287e618: mov rdi, rbx
    rdi = v7959;

    // 0x14287e633: mov rax, rdi
    rax = v7999;

    // 0x14287e636: sub rax, qword ptr [rbp - 0x80]
    rax = v8017;

    // 0x14287e63a: sub rax, r15
    rax = v8019;

    // 0x14287e63d: sub rax, r12
    rax = v8027;

    // 0x14287e640: sub rax, r8
    rax = v8035;

    // 0x14287e650: mov r13, qword ptr [rbp - 0x10]
    r13 = v6300;

    // 0x14287e654: add r13, qword ptr [rbp - 0xd8]
    r13 = v2813;

    // 0x14287e65b: add r13, qword ptr [rbp - 0x138]
    r13 = v8063;

    // 0x14287e662: add r13, r15
    r13 = v8071;

    // 0x14287e665: add r13, r12
    r13 = v8079;

    // 0x14287e668: add r13, r8
    r13 = v8087;

    // 0x14287e66f: mov r9, rdx
    r9 = v7948;

    // 0x14287e683: add r13, rcx
    r13 = v8122;

    // 0x14287e68a: mov r12, qword ptr [rbp - 0x48]
    r12 = v5936;

    // 0x14287e695: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v2826;

    // 0x14287e69c: mov r8, rcx
    r8 = v8168;

    // 0x14287e69f: and rcx, 0xffffffffffffff00
    rcx = t259;

    // 0x14287e6a6: mov rdx, rcx
    rdx = v8172;

    // 0x14287e6ac: or rcx, rdx
    rcx = t260;

    // 0x14287e6b9: imul rax, rcx
    rax = t261;

    // 0x14287e6c6: mov rdx, qword ptr [rbp - 0x40]
    rdx = v3331;

    // 0x14287e6cd: sub r8, rdx
    r8 = v8170;

    // 0x14287e6d0: mov r14, qword ptr [rbp - 0x50]
    r14 = v6406;

    // 0x14287e6d4: mov rbx, r14
    rbx = v8230;

    // 0x14287e6d7: mov rdi, qword ptr [rbp - 0x100]
    rdi = v5942;

    // 0x14287e6de: or rbx, rdi
    rbx = v8234;

    // 0x14287e6e1: mov r11, qword ptr [rbp - 0x108]
    r11 = v5808;

    // 0x14287e6e8: or rbx, r11
    rbx = v8243;

    // 0x14287e6eb: mov rcx, rbx
    rcx = v8245;

    // 0x14287e6f2: sub rax, rdx
    rax = v8192;

    // 0x14287e6f9: sub rax, rcx
    rax = v8258;

    // 0x14287e6fc: sub r8, rcx
    r8 = v8222;

    // 0x14287e6ff: mov rdx, qword ptr [rbp - 0x18]
    rdx = v7113;

    // 0x14287e707: add rsi, rax
    rsi = v8286;

    // 0x14287e70a: sub r8, rax
    r8 = v8276;

    // 0x14287e70d: mov rax, r9
    rax = v8107;

    // 0x14287e710: or rax, qword ptr [rbp - 0x38]
    rax = v7681;

    // 0x14287e71b: or rax, qword ptr [rbp - 0x20]
    rax = v7452;

    // 0x14287e727: add r8, rsi
    r8 = v8290;

    // 0x14287e734: mov r10, qword ptr [rbp - 0x158]
    r10 = v2998;

    // 0x14287e73b: and rax, r10
    rax = t262;

    // 0x14287e73e: add rax, rax
    rax = t263;

    // 0x14287e74b: lea rcx, [r10 + rsi]
    rcx = t264;

    // 0x14287e74f: mov r9, rcx
    r9 = v8377;

    // 0x14287e752: sub rcx, rax
    rcx = t265;

    // 0x14287e75f: and r9, rax
    r9 = t266;

    // 0x14287e762: mov r15, r10
    r15 = v8358;

    // 0x14287e765: shr r15, 0x23
    r15 = t267;

    // 0x14287e769: shr r10, 0x22
    r10 = t268;

    // 0x14287e76d: and r10d, 0x113ec4d9
    r10 = t269;

    // 0x14287e777: adc r15d, 0
    r15 = t270;

    // 0x14287e77b: and rcx, rax
    rcx = t271;

    // 0x14287e781: sbb r15d, r10d
    r15 = t272;

    // 0x14287e784: mov rsi, qword ptr [rbp - 0x120]
    rsi = v2673;

    // 0x14287e792: mov r13, rsi
    r13 = v8463;

    // 0x14287e795: add r15d, 0x189f626c
    r15 = t273;

    // 0x14287e79c: shl r15, 0x23
    r15 = t274;

    // 0x14287e7a0: or r15, rcx
    r15 = t275;

    // 0x14287e7ac: mov rax, qword ptr [rbp - 0x148]
    rax = v4302;

    // 0x14287e7b3: mov r8d, eax
    r8 = t276;

    // 0x14287e7b6: shr r8d, cl
    r8 = t277;

    // 0x14287e7c3: imul rsi, r8
    rsi = t278;

    // 0x14287e7c7: mov r9, qword ptr [rbp - 0x68]
    r9 = v2839;

    // 0x14287e7cb: sub r9, r15
    r9 = t279;

    // 0x14287e7ce: mov rcx, r11
    rcx = v8243;

    // 0x14287e7d5: lea r8, [r15 + rcx]
    r8 = v8505;

    // 0x14287e7d9: sub rsi, r8
    rsi = t280;

    // 0x14287e7e0: add rcx, rsi
    rcx = v8574;

    // 0x14287e7e3: sub r9, rcx
    r9 = v8550;

    // 0x14287e7e6: sub rax, r8
    rax = t281;

    // 0x14287e7e9: sub rax, rsi
    rax = v8594;

    // 0x14287e7ec: add rsi, r8
    rsi = v8564;

    // 0x14287e7ef: mov r12, rdx
    r12 = v8284;

    // 0x14287e7f2: mov rcx, rdx
    rcx = v8284;

    // 0x14287e7f5: or rcx, r14
    rcx = v8230;

    // 0x14287e7fc: sub r9, rax
    r9 = v8586;

    // 0x14287e7ff: add rsi, rax
    rsi = v8610;

    // 0x14287e802: mov rdx, qword ptr [rbp - 0x30]
    rdx = v8326;

    // 0x14287e80a: add rsi, r9
    rsi = v8641;

    // 0x14287e811: mov rsi, qword ptr [rbp - 0x40]
    rsi = v3331;

    // 0x14287e815: mov r11, rsi
    r11 = v8674;

    // 0x14287e818: mov r10, qword ptr [rbp - 0x60]
    r10 = v2941;

    // 0x14287e81c: or r11, r10
    r11 = v8678;

    // 0x14287e81f: lea r8, [rsi + r10]
    r8 = v8678;

    // 0x14287e823: mov r9, r8
    r9 = v8687;

    // 0x14287e829: mov rax, rsi
    rax = v8674;

    // 0x14287e839: and r9, rdi
    r9 = t282;

    // 0x14287e83c: shr r10, 0x23
    r10 = t283;

    // 0x14287e847: or r11d, r10d
    r11 = t284;

    // 0x14287e84d: adc esi, r10d
    rsi = t285;

    // 0x14287e856: sbb esi, r11d
    rsi = t286;

    // 0x14287e859: shl rsi, 0x23
    rsi = t287;

    // 0x14287e85d: or rsi, r8
    rsi = v8782;

    // 0x14287e860: mov r10, qword ptr [rbp - 0x160]
    r10 = v3013;

    // 0x14287e867: mov rax, r10
    rax = v8796;

    // 0x14287e86a: sub rax, rsi
    rax = t288;

    // 0x14287e86d: or rbx, rdx
    rbx = v8649;

    // 0x14287e870: mov rdi, r12
    rdi = v8618;

    // 0x14287e873: or rbx, r12
    rbx = v8618;

    // 0x14287e87a: add rax, rsi
    rax = v8789;

    // 0x14287e884: mov rsi, r12
    rsi = v8618;

    // 0x14287e887: mov rdx, qword ptr [rbp - 0x118]
    rdx = v3026;

    // 0x14287e8b8: mov r11, qword ptr [rbp - 0x140]
    r11 = v6265;

    // 0x14287e8bf: imul rsi, r11
    rsi = t289;

    // 0x14287e8c3: sub r8, rdx
    r8 = v8863;

    // 0x14287e8c6: add rsi, r8
    rsi = v8871;

    // 0x14287e8d3: imul r9, r11
    r9 = t290;

    // 0x14287e8d7: add r11, r8
    r11 = v8869;

    // 0x14287e8da: add r9, r8
    r9 = v8893;

    // 0x14287e8dd: add rax, rdx
    rax = v8849;

    // 0x14287e8e0: mov rdx, qword ptr [rbp - 0x20]
    rdx = v7452;

    // 0x14287e8e8: sub r11, rsi
    r11 = v8897;

    // 0x14287e8eb: sub r9, rsi
    r9 = v8905;

    // 0x14287e8ee: add rax, rsi
    rax = v8923;

    // 0x14287e8f1: mov r12, qword ptr [rbp - 0x38]
    r12 = v7681;

    // 0x14287e8f9: sub r9, r11
    r9 = v8935;

    // 0x14287e8fc: add rax, r11
    rax = v8953;

    // 0x14287e8ff: mov r11, qword ptr [rbp - 0x28]
    r11 = v7948;

    // 0x14287e907: add rax, r9
    rax = v8975;

    // 0x14287e911: mov rax, qword ptr [rbp - 0x48]
    rax = v5936;

    // 0x14287e91d: or rax, qword ptr [rbp - 0x168]
    rax = v3230;

    // 0x14287e924: or rax, qword ptr [rbp - 0xd0]
    rax = v9011;

    // 0x14287e935: imul rsi, rax
    rsi = v9025;

    // 0x14287e946: imul rax, qword ptr [rbp - 0x170]
    rax = v3039;

    // 0x14287e94e: mov r14, r13
    r14 = v8487;

    // 0x14287e958: mov rax, qword ptr [rbp - 0x178]
    rax = v3052;

    // 0x14287e95f: sub rax, r15
    rax = t291;

    // 0x14287e966: add rax, r15
    rax = v8505;

    // 0x14287e970: mov r15, qword ptr [rbp - 0x58]
    r15 = v4046;

    // 0x14287e974: mov rax, r15
    rax = v9091;

    // 0x14287e977: mov r8, qword ptr [rbp - 0x110]
    r8 = v3065;

    // 0x14287e97e: sub rax, r8
    rax = v9093;

    // 0x14287e993: sub rsi, rax
    rsi = v9111;

    // 0x14287e99a: add rsi, rax
    rsi = v9105;

    // 0x14287e9ab: add r8, rsi
    r8 = v9127;

    // 0x14287e9ae: sub rax, rsi
    rax = v9137;

    // 0x14287e9b8: mov r13, r12
    r13 = v8951;

    // 0x14287e9bb: add r8, rsi
    r8 = v9165;

    // 0x14287e9be: sub rax, rsi
    rax = v9149;

    // 0x14287e9c5: mov r12, r11
    r12 = v8973;

    // 0x14287e9c8: add rax, r8
    rax = v9171;

    // 0x14287e9dc: mov rdx, qword ptr [rbp - 0x108]
    rdx = v5808;

    // 0x14287e9f1: add rax, rbx
    rax = v9220;

    // 0x14287e9fa: mov r11, qword ptr [rbp - 0x100]
    r11 = v5942;

    // 0x14287ea09: sub rbx, rax
    rbx = v9216;

    // 0x14287ea16: add rax, rbx
    rax = v9263;

    // 0x14287ea22: sub rbx, rax
    rbx = v9255;

    // 0x14287ea2f: add rax, rbx
    rax = v9296;

    // 0x14287ea3a: mov rax, rdi
    rax = v8815;

    // 0x14287ea3d: mov r9, qword ptr [rbp - 0x188]
    r9 = v3078;

    // 0x14287ea56: add rsi, r9
    rsi = v9323;

    // 0x14287ea59: mov r8, r10
    r8 = v8796;

    // 0x14287ea5c: sub r8, r9
    r8 = t292;

    // 0x14287ea6d: add r9, r8
    r9 = v9345;

    // 0x14287ea75: add r9, rsi
    r9 = v9335;

    // 0x14287ea7f: mov rax, qword ptr [rbp - 0x180]
    rax = v3091;

    // 0x14287ea86: sub rax, r15
    rax = v9390;

    // 0x14287ea93: mov rsi, rdx
    rsi = v9214;

    // 0x14287ea9e: sub rax, rsi
    rax = v9392;

    // 0x14287eaab: add rdx, rax
    rdx = t293;

    // 0x14287eab2: mov rax, r15
    rax = v9091;

    // 0x14287eab5: add rsi, r15
    rsi = v9091;

    // 0x14287eab8: add rdx, rsi
    rdx = v9436;

    // 0x14287eabb: mov r8, qword ptr [rbp - 0x128]
    r8 = v4466;

    // 0x14287eac2: sub r8, rdx
    r8 = v9452;

    // 0x14287ead3: mov r9, r15
    r9 = v9091;

    // 0x14287ead6: xor r9, rsi
    r9 = v9466;

    // 0x14287eadd: mov rcx, r9
    rcx = v9477;

    // 0x14287eae4: mov r11, r9
    r11 = v9477;

    // 0x14287eaff: xor rax, rsi
    rax = v9517;

    // 0x14287eb06: mov rcx, rax
    rcx = v9526;

    // 0x14287eb0d: mov r9, rax
    r9 = v9526;

    // 0x14287eb3c: sub r9, rsi
    r9 = v9584;

    // 0x14287eb52: sub rcx, rdx
    rcx = v9575;

    // 0x14287eb55: sub rcx, r8
    rcx = v9604;

    // 0x14287eb58: sub rcx, r9
    rcx = v9612;

    // 0x14287eb68: sub r11, rdx
    r11 = v9600;

    // 0x14287eb6b: sub r11, r8
    r11 = v9638;

    // 0x14287eb6e: add rsi, r9
    rsi = v9594;

    // 0x14287eb71: sub r11, r9
    r11 = v9646;

    // 0x14287eb78: add rsi, rax
    rsi = v9670;

    // 0x14287eb7b: sub r11, rax
    r11 = v9662;

    // 0x14287eb8f: add rax, rsi
    rax = v9674;

    // 0x14287eba3: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v2813;

    // 0x14287ebb4: mov rax, qword ptr [rbp - 0x48]
    rax = v5936;

    // 0x14287ebbd: mov r15, rax
    r15 = v9745;

    // 0x14287ebc0: mov rax, qword ptr [rbp - 0x78]
    rax = v2896;

    // 0x14287ebc9: mov ecx, dword ptr [rbp - 0xf0]
    rcx = t294;

    // 0x14287ebd1: mov eax, dword ptr [rbp - 0xec]
    rax = t295;

    // 0x14287ebd7: and eax, dword ptr [rbp - 0xf4]
    rax = t296;

    // 0x14287ec00: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v6278;

    // 0x14287ec07: add rcx, rdi
    rcx = t297;

    // 0x14287ec14: add r8, rcx
    r8 = t298;

    // 0x14287ec17: mov esi, r8d
    rsi = t299;

    // 0x14287ec1a: sub esi, edx
    rsi = t300;

    // 0x14287ec3b: add r11, rcx
    r11 = t301;

    // 0x14287ec3e: add r11, qword ptr [rbp - 0xa8]
    r11 = t302;

    // 0x14287ec45: mov rax, qword ptr [rbp - 0x70]
    rax = v3260;

    // 0x14287ec73: mov rax, rdi
    rax = v9725;

    // 0x14287ec80: mov edx, r11d
    rdx = t303;

    // 0x14287ec83: sub edx, esi
    rdx = t304;

    // 0x14287eca5: mov rdx, qword ptr [rbp - 0x48]
    rdx = v9927;

    // 0x14287ecb6: mov rcx, qword ptr [rbp - 0x120]
    rcx = v2673;

    // 0x14287ecd6: shr r8, 0x20
    r8 = t305;

    // 0x14287ecda: sub r8d, eax
    r8 = t306;

    // 0x14287ece4: shr r11, 0x20
    r11 = t307;

    // 0x14287ece8: sub r11d, r8d
    r11 = t308;

    // 0x14287ed46: mov r12, rcx
    r12 = v10094;

    // 0x14287ed49: mov rsi, qword ptr [rbp - 0x60]
    rsi = v9306;

    // 0x14287ed4d: sub rbx, rsi
    rbx = v9288;

    // 0x14287ed5a: add rax, rbx
    rax = v10313;

    // 0x14287ed62: sub rbx, rax
    rbx = v10305;

    // 0x14287ed6f: add rcx, rbx
    rcx = v10335;

    // 0x14287ed77: sub rbx, rcx
    rbx = v10327;

    // 0x14287ed84: add rdx, rbx
    rdx = v10357;

    // 0x14287ed8c: add r10, qword ptr [rbp - 0x130]
    r10 = v3011;

    // 0x14287ed93: add r10, qword ptr [rbp - 0x40]
    r10 = v10371;

    // 0x14287ed97: add r10, qword ptr [rbp - 0x68]
    r10 = v10379;

    // 0x14287ed9b: add r10, rsi
    r10 = v10387;

    // 0x14287ed9e: add r10, rax
    r10 = v10395;

    // 0x14287eda1: add r10, rcx
    r10 = v10403;

    // 0x14287eda4: add r10, rdx
    r10 = v10411;

    // 0x14287edbf: pop rbp
    rbp = v2057;

    // 0x14047a2c3: mov rsp, r12
    rsp = v10301;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8348;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8655;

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
    r9 = v8828;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8979;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v9041;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v9072;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v9193;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v9371;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v9704;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v10477;

    // 0x14014ff7b: mov rax, rcx
    rax = v10471;

    // 0x14014ff88: mov r10, rsi
    r10 = v10605;

    // 0x14014ff8b: imul r10, r8
    r10 = t309;

    // 0x14014ff8f: mov rbx, r10
    rbx = v10613;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t310;

    // 0x14014ff96: mov rcx, r10
    rcx = v10613;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t311;

    // 0x14014ff9d: shr rbx, cl
    rbx = t312;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v10527;

    // 0x14014ffa3: xor rbx, r10
    rbx = t313;

    // 0x14014ffa6: imul rbx, r8
    rbx = t314;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t315;

    // 0x14014ffb1: or rax, r9
    rax = v10501;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t316;

    // 0x14014ffc9: neg rcx
    rcx = t317;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t318;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t319;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t320;

    // 0x14014fff8: imul rdx, rbx
    rdx = t321;

    // 0x140150003: sub r9, rdx
    r9 = t322;

    // 0x140150006: mov rdx, rax
    rdx = v10669;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t323;
    *(uint8_t*)0x7fff001fee4e = t324;
    *(uint8_t*)0x7fff001fee4d = t325;
    *(uint8_t*)0x7fff001fee4c = t326;
    *(uint8_t*)0x7fff001fee4b = t327;
    *(uint8_t*)0x7fff001fee4a = t328;
    *(uint8_t*)0x7fff001fee49 = t329;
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
    *(uint8_t*)0x7fff001fee77 = t330;
    *(uint8_t*)0x7fff001fee76 = t331;
    *(uint8_t*)0x7fff001fee75 = t332;
    *(uint8_t*)0x7fff001fee74 = t333;
    *(uint8_t*)0x7fff001fee73 = t334;
    *(uint8_t*)0x7fff001fee72 = t335;
    *(uint8_t*)0x7fff001fee71 = t336;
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
    *(uint8_t*)0x7fff001fee97 = t337;
    *(uint8_t*)0x7fff001fee96 = t338;
    *(uint8_t*)0x7fff001fee95 = t339;
    *(uint8_t*)0x7fff001fee94 = t340;
    *(uint8_t*)0x7fff001fee93 = t341;
    *(uint8_t*)0x7fff001fee92 = t342;
    *(uint8_t*)0x7fff001fee91 = t343;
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
    *(uint8_t*)0x7fff001feecf = t344;
    *(uint8_t*)0x7fff001feece = t345;
    *(uint8_t*)0x7fff001feecd = t346;
    *(uint8_t*)0x7fff001feecc = t347;
    *(uint8_t*)0x7fff001feecb = t348;
    *(uint8_t*)0x7fff001feeca = t349;
    *(uint8_t*)0x7fff001feec9 = t350;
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
    *(uint8_t*)0x7fff001fee27 = t351;
    *(uint8_t*)0x7fff001fee26 = t352;
    *(uint8_t*)0x7fff001fee25 = t353;
    *(uint8_t*)0x7fff001fee24 = t354;
    *(uint8_t*)0x7fff001fee23 = t355;
    *(uint8_t*)0x7fff001fee22 = t356;
    *(uint8_t*)0x7fff001fee21 = t357;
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
    *(uint8_t*)0x7fff001fef2f = t358;
    *(uint8_t*)0x7fff001fef2e = t359;
    *(uint8_t*)0x7fff001fef2d = t360;
    *(uint8_t*)0x7fff001fef2c = t361;
    *(uint8_t*)0x7fff001fef2b = t362;
    *(uint8_t*)0x7fff001fef2a = t363;
    *(uint8_t*)0x7fff001fef29 = t364;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t365;
    *(uint8_t*)0x7fff001fef3e = t366;
    *(uint8_t*)0x7fff001fef3d = t367;
    *(uint8_t*)0x7fff001fef3c = t368;
    *(uint8_t*)0x7fff001fef3b = t369;
    *(uint8_t*)0x7fff001fef3a = t370;
    *(uint8_t*)0x7fff001fef39 = t371;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t372;
    *(uint8_t*)0x7fff001fef46 = t373;
    *(uint8_t*)0x7fff001fef45 = t374;
    *(uint8_t*)0x7fff001fef44 = t375;
    *(uint8_t*)0x7fff001fef43 = t376;
    *(uint8_t*)0x7fff001fef42 = t377;
    *(uint8_t*)0x7fff001fef41 = t378;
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
    *(uint8_t*)0x7fff001fef67 = t379;
    *(uint8_t*)0x7fff001fef66 = t380;
    *(uint8_t*)0x7fff001fef65 = t381;
    *(uint8_t*)0x7fff001fef64 = t382;
    *(uint8_t*)0x7fff001fef63 = t383;
    *(uint8_t*)0x7fff001fef62 = t384;
    *(uint8_t*)0x7fff001fef61 = t385;
    *(uint64_t*)0x7fff001fef60 = v2057;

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
    *(uint8_t*)0x7fff001fef97 = t386;
    *(uint8_t*)0x7fff001fef96 = t387;
    *(uint8_t*)0x7fff001fef95 = t388;
    *(uint8_t*)0x7fff001fef94 = t389;
    *(uint8_t*)0x7fff001fef93 = t390;
    *(uint8_t*)0x7fff001fef92 = t391;
    *(uint8_t*)0x7fff001fef91 = t392;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t393;
    *(uint8_t*)0x7fff001fef9e = t394;
    *(uint8_t*)0x7fff001fef9d = t395;
    *(uint8_t*)0x7fff001fef9c = t396;
    *(uint8_t*)0x7fff001fef9b = t397;
    *(uint8_t*)0x7fff001fef9a = t398;
    *(uint8_t*)0x7fff001fef99 = t399;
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
    *(uint8_t*)0x7fff001fefb7 = t400;
    *(uint8_t*)0x7fff001fefb6 = t401;
    *(uint8_t*)0x7fff001fefb5 = t402;
    *(uint8_t*)0x7fff001fefb4 = t403;
    *(uint8_t*)0x7fff001fefb3 = t404;
    *(uint8_t*)0x7fff001fefb2 = t405;
    *(uint8_t*)0x7fff001fefb1 = t406;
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

    // 0x14042d948: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1429c4654: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1429c465f: movups xmmword ptr [r12 + 0x198], xmm0
    *(uint128_t*)0x7fff001fefd8 = 0xba0741c78a494174b414be885b58fc12;

    // 0x1429c4675: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v2752;

    // 0x14287d58b: push rbp
    *(uint8_t*)0x7fff001fee37 = t379;
    *(uint8_t*)0x7fff001fee36 = t380;
    *(uint8_t*)0x7fff001fee35 = t381;
    *(uint8_t*)0x7fff001fee34 = t382;
    *(uint8_t*)0x7fff001fee33 = t383;
    *(uint8_t*)0x7fff001fee32 = t384;
    *(uint8_t*)0x7fff001fee31 = t385;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14287d59a: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0xc;
    *(uint8_t*)0x7fff001fed5e = 0x3f;
    *(uint8_t*)0x7fff001fed5d = 0x75;
    *(uint8_t*)0x7fff001fed5c = 0xc2;
    *(uint8_t*)0x7fff001fed5b = 0xda;
    *(uint8_t*)0x7fff001fed5a = 0xfb;
    *(uint8_t*)0x7fff001fed59 = 0x95;
    *(uint64_t*)0x7fff001fed58 = v2813;

    // 0x14287d5a6: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t407;
    *(uint8_t*)0x7fff001fed66 = t408;
    *(uint8_t*)0x7fff001fed65 = t409;
    *(uint8_t*)0x7fff001fed64 = t410;
    *(uint8_t*)0x7fff001fed63 = t411;
    *(uint8_t*)0x7fff001fed62 = t412;
    *(uint8_t*)0x7fff001fed61 = t413;
    *(uint64_t*)0x7fff001fed60 = v2826;

    // 0x14287d5b2: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t414;
    *(uint8_t*)0x7fff001fedce = t415;
    *(uint8_t*)0x7fff001fedcd = t416;
    *(uint8_t*)0x7fff001fedcc = t417;
    *(uint8_t*)0x7fff001fedcb = t418;
    *(uint8_t*)0x7fff001fedca = t419;
    *(uint8_t*)0x7fff001fedc9 = t420;
    *(uint64_t*)0x7fff001fedc8 = v2839;

    // 0x14287d5dd: cmp r13, rax
    *(bytes<0>*)<sym> = 0x9f735ac8b7a08c8d;

    // 0x14287d5f0: cmp r13, rax
    *(bytes<0>*)<sym> = 0x9f735ac8b7a08c8e;

    // 0x14287d606: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v2904;

    // 0x14287d61f: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t421;
    *(uint8_t*)0x7fff001fedd6 = t422;
    *(uint8_t*)0x7fff001fedd5 = t423;
    *(uint8_t*)0x7fff001fedd4 = t424;
    *(uint8_t*)0x7fff001fedd3 = t425;
    *(uint8_t*)0x7fff001fedd2 = t426;
    *(uint8_t*)0x7fff001fedd1 = t427;
    *(uint64_t*)0x7fff001fedd0 = v2941;

    // 0x14287d62a: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v2896;

    // 0x14287d631: mov qword ptr [rbp - 0x18], r15
    *(uint64_t*)0x7fff001fee18 = v2852;

    // 0x14287d640: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = t428;
    *(uint8_t*)0x7fff001fecde = t429;
    *(uint8_t*)0x7fff001fecdd = t430;
    *(uint8_t*)0x7fff001fecdc = t431;
    *(uint8_t*)0x7fff001fecdb = t432;
    *(uint8_t*)0x7fff001fecda = t433;
    *(uint8_t*)0x7fff001fecd9 = t434;
    *(uint64_t*)0x7fff001fecd8 = v2998;

    // 0x14287d657: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = t435;
    *(uint8_t*)0x7fff001fecd6 = t436;
    *(uint8_t*)0x7fff001fecd5 = t437;
    *(uint8_t*)0x7fff001fecd4 = t438;
    *(uint8_t*)0x7fff001fecd3 = t439;
    *(uint8_t*)0x7fff001fecd2 = t440;
    *(uint8_t*)0x7fff001fecd1 = t441;
    *(uint64_t*)0x7fff001fecd0 = v3013;

    // 0x14287d666: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v3026;

    // 0x14287d675: mov qword ptr [rbp - 0x170], rax
    *(uint8_t*)0x7fff001fecc7 = t442;
    *(uint8_t*)0x7fff001fecc6 = t443;
    *(uint8_t*)0x7fff001fecc5 = t444;
    *(uint8_t*)0x7fff001fecc4 = t445;
    *(uint8_t*)0x7fff001fecc3 = t446;
    *(uint8_t*)0x7fff001fecc2 = t447;
    *(uint8_t*)0x7fff001fecc1 = t448;
    *(uint64_t*)0x7fff001fecc0 = v3039;

    // 0x14287d684: mov qword ptr [rbp - 0x178], rax
    *(uint8_t*)0x7fff001fecbf = t449;
    *(uint8_t*)0x7fff001fecbe = t450;
    *(uint8_t*)0x7fff001fecbd = t451;
    *(uint8_t*)0x7fff001fecbc = t452;
    *(uint8_t*)0x7fff001fecbb = t453;
    *(uint8_t*)0x7fff001fecba = t454;
    *(uint8_t*)0x7fff001fecb9 = t455;
    *(uint64_t*)0x7fff001fecb8 = v3052;

    // 0x14287d693: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v3065;

    // 0x14287d6a2: mov qword ptr [rbp - 0x188], rax
    *(uint8_t*)0x7fff001fecaf = t456;
    *(uint8_t*)0x7fff001fecae = t457;
    *(uint8_t*)0x7fff001fecad = t458;
    *(uint8_t*)0x7fff001fecac = t459;
    *(uint8_t*)0x7fff001fecab = t460;
    *(uint8_t*)0x7fff001fecaa = t461;
    *(uint8_t*)0x7fff001feca9 = t462;
    *(uint64_t*)0x7fff001feca8 = v3078;

    // 0x14287d6b1: mov qword ptr [rbp - 0x180], r11
    *(uint8_t*)0x7fff001fecb7 = t463;
    *(uint8_t*)0x7fff001fecb6 = t464;
    *(uint8_t*)0x7fff001fecb5 = t465;
    *(uint8_t*)0x7fff001fecb4 = t466;
    *(uint8_t*)0x7fff001fecb3 = t467;
    *(uint8_t*)0x7fff001fecb2 = t468;
    *(uint8_t*)0x7fff001fecb1 = t469;
    *(uint64_t*)0x7fff001fecb0 = v3091;

    // 0x14287d6c0: mov dword ptr [rbp - 0x28], eax
    *(uint32_t*)0x7fff001fee08 = 0x5b58fc12;

    // 0x14287d6cb: mov dword ptr [rbp - 0x30], eax
    *(uint32_t*)0x7fff001fee00 = 0xb414be88;

    // 0x14287d6d6: mov dword ptr [rbp - 0x58], eax
    *(uint32_t*)0x7fff001fedd8 = 0x8a494174;

    // 0x14287d6e1: mov dword ptr [rbp - 0x38], eax
    *(uint32_t*)0x7fff001fedf8 = 0xba0741c7;

    // 0x14287d6ee: mov byte ptr [rax + rcx], dl
    *(uint8_t*)0x7fff001ff047 = 0x0;

    // 0x14287d70b: mov qword ptr [rbp - 0x130], rdi
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x1;
    *(uint8_t*)0x7fff001fed03 = 0x40;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x3d;
    *(uint64_t*)0x7fff001fed00 = v3011;

    // 0x14287d738: cmp r13, rax
    *(bytes<0>*)<sym> = 0x5cbd039c68c47799;

    // 0x14287d73e: mov qword ptr [rbp - 0x168], rdx
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v3230;

    // 0x14287d751: cmp r13, rax
    *(bytes<0>*)<sym> = 0x5cbd039c68c4779a;

    // 0x14287d757: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v3260;

    // 0x14287d7a6: lea ebx, [r8 + rdi]
    *(bytes<0>*)<sym> = t470;

    // 0x14287d7aa: and ebx, r10d
    *(bytes<0>*)<sym> = t471;

    // 0x14287d7ad: lea esi, [r8 + rdi]
    *(bytes<0>*)<sym> = t470;

    // 0x14287d7b1: add esi, 4
    *(bytes<0>*)<sym> = t472;

    // 0x14287d7b4: and esi, r10d
    *(bytes<0>*)<sym> = t473;

    // 0x14287d7ba: mov qword ptr [rbp - 0x40], r8
    *(uint64_t*)0x7fff001fedf0 = v3331;

    // 0x14287d7c2: mov qword ptr [rbp - 0x120], r12
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x7f;
    *(uint8_t*)0x7fff001fed14 = 0xff;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x1f;
    *(uint8_t*)0x7fff001fed11 = 0xee;
    *(uint64_t*)0x7fff001fed10 = v2673;

    // 0x14287d7d9: cmp eax, ebx
    *(bytes<0>*)<sym> = t474;

    // 0x14287d7df: lea edx, [r9 + r14]
    *(bytes<0>*)<sym> = t475;

    // 0x14287d7e7: and ecx, r10d
    *(bytes<0>*)<sym> = t476;

    // 0x14287d7ea: cmp esi, ebx
    *(bytes<0>*)<sym> = t477;

    // 0x14287d7ec: adc r11d, edx
    *(bytes<0>*)<sym> = t478;

    // 0x14287d7f9: and ebx, r10d
    *(bytes<0>*)<sym> = t479;

    // 0x14287d80a: cmp ebx, ecx
    *(bytes<0>*)<sym> = t480;

    // 0x14287d80f: cmp r12d, ecx
    *(bytes<0>*)<sym> = t481;

    // 0x14287d815: test edx, 0x7fffffff
    *(bytes<0>*)<sym> = t476;

    // 0x14287d827: movzx eax, r9b
    *(bytes<0>*)<sym> = t482;
    *(bytes<0>*)<sym> = t483;

    // 0x14287d859: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v3626;

    // 0x14287d9b6: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v3989;

    // 0x14287d9d7: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v4027;

    // 0x14287d9e7: lea edx, [rdi + r10]
    *(bytes<0>*)<sym> = t484;

    // 0x14287d9eb: and edx, r9d
    *(bytes<0>*)<sym> = t485;

    // 0x14287d9ee: lea r15d, [rdi + r10]
    *(bytes<0>*)<sym> = t484;

    // 0x14287d9f2: add r15d, 4
    *(bytes<0>*)<sym> = t486;

    // 0x14287d9f6: and r15d, r9d
    *(bytes<0>*)<sym> = t487;

    // 0x14287d9ff: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v4046;

    // 0x14287da0f: cmp ecx, edx
    *(bytes<0>*)<sym> = t488;

    // 0x14287da14: add r14d, eax
    *(bytes<0>*)<sym> = t489;

    // 0x14287da1b: and ecx, r9d
    *(bytes<0>*)<sym> = t490;

    // 0x14287da1e: cmp r15d, edx
    *(bytes<0>*)<sym> = t491;

    // 0x14287da21: adc r8d, r14d
    *(bytes<0>*)<sym> = t492;

    // 0x14287da2e: and edx, r9d
    *(bytes<0>*)<sym> = t493;

    // 0x14287da38: cmp edx, ecx
    *(bytes<0>*)<sym> = t494;

    // 0x14287da3d: cmp edi, ecx
    *(bytes<0>*)<sym> = t495;

    // 0x14287da42: test r14d, 0x7fffffff
    *(bytes<0>*)<sym> = t490;

    // 0x14287da53: movzx eax, al
    *(bytes<0>*)<sym> = t496;
    *(bytes<0>*)<sym> = t497;

    // 0x14287da6a: mov qword ptr [rbp - 0x50], r15
    *(uint8_t*)0x7fff001fede7 = t498;
    *(uint8_t*)0x7fff001fede6 = t499;
    *(uint8_t*)0x7fff001fede5 = t500;
    *(uint8_t*)0x7fff001fede4 = t501;
    *(uint8_t*)0x7fff001fede3 = t502;
    *(uint8_t*)0x7fff001fede2 = t503;
    *(uint8_t*)0x7fff001fede1 = t504;
    *(uint64_t*)0x7fff001fede0 = v4282;

    // 0x14287da7d: mov ecx, esi
    *(bytes<0>*)<sym> = t505;

    // 0x14287da81: lea eax, [rsi + rdx]
    *(bytes<0>*)<sym> = t506;

    // 0x14287da87: mov qword ptr [rbp - 0x148], rdx
    *(uint8_t*)0x7fff001fecef = t507;
    *(uint8_t*)0x7fff001fecee = t508;
    *(uint8_t*)0x7fff001feced = t509;
    *(uint8_t*)0x7fff001fecec = t510;
    *(uint8_t*)0x7fff001feceb = t511;
    *(uint8_t*)0x7fff001fecea = t512;
    *(uint8_t*)0x7fff001fece9 = t513;
    *(uint64_t*)0x7fff001fece8 = v4302;

    // 0x14287da90: lea edi, [rcx + rcx]
    *(bytes<0>*)<sym> = t514;

    // 0x14287daa5: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = t515;
    *(uint8_t*)0x7fff001fed6e = t516;
    *(uint8_t*)0x7fff001fed6d = t517;
    *(uint8_t*)0x7fff001fed6c = t518;
    *(uint8_t*)0x7fff001fed6b = t519;
    *(uint8_t*)0x7fff001fed6a = t520;
    *(uint8_t*)0x7fff001fed69 = t521;
    *(uint64_t*)0x7fff001fed68 = v4355;

    // 0x14287daac: mov edi, esi
    *(bytes<0>*)<sym> = t505;

    // 0x14287dab9: mov ebx, r8d
    *(bytes<0>*)<sym> = t522;

    // 0x14287dac2: cmp dl, dil
    *(bytes<0>*)<sym> = t523;

    // 0x14287daca: cmp dl, al
    *(bytes<0>*)<sym> = t524;

    // 0x14287db4e: cmp rax, rcx
    *(bytes<0>*)<sym> = t525;

    // 0x14287db54: mov edi, edx
    *(bytes<0>*)<sym> = t526;

    // 0x14287db56: mov dword ptr [rbp - 0xf4], edx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = t527;
    *(uint32_t*)0x7fff001fed3c = t526;

    // 0x14287db66: mov qword ptr [rbp - 0x128], r14
    *(uint8_t*)0x7fff001fed0f = t528;
    *(uint8_t*)0x7fff001fed0e = t529;
    *(uint8_t*)0x7fff001fed0d = t530;
    *(uint8_t*)0x7fff001fed0c = t531;
    *(uint8_t*)0x7fff001fed0b = t532;
    *(uint8_t*)0x7fff001fed0a = t533;
    *(uint8_t*)0x7fff001fed09 = t534;
    *(uint64_t*)0x7fff001fed08 = v4466;

    // 0x14287db9e: cmp rsi, rax
    *(bytes<0>*)<sym> = t535;

    // 0x14287dba4: mov r8d, ecx
    *(bytes<0>*)<sym> = t536;

    // 0x14287dba7: mov dword ptr [rbp - 0xf0], ecx
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint8_t*)0x7fff001fed40 = t537;
    *(uint32_t*)0x7fff001fed40 = t536;

    // 0x14287dbd9: and r8d, edi
    *(bytes<0>*)<sym> = t538;

    // 0x14287dbeb: cmp rsi, rax
    *(bytes<0>*)<sym> = t539;

    // 0x14287dbf1: mov edx, ecx
    *(bytes<0>*)<sym> = t540;

    // 0x14287dbf3: mov dword ptr [rbp - 0xec], ecx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = t541;
    *(uint32_t*)0x7fff001fed44 = t540;

    // 0x14287dc2d: and r8d, edx
    *(bytes<0>*)<sym> = t542;

    // 0x14287dc38: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = t543;
    *(uint8_t*)0x7fff001fed96 = t544;
    *(uint8_t*)0x7fff001fed95 = t545;
    *(uint8_t*)0x7fff001fed94 = t546;
    *(uint8_t*)0x7fff001fed93 = t547;
    *(uint8_t*)0x7fff001fed92 = t548;
    *(uint8_t*)0x7fff001fed91 = t549;
    *(uint64_t*)0x7fff001fed90 = v4875;

    // 0x14287dc54: mov qword ptr [rbp - 0xc0], rsi
    *(uint64_t*)0x7fff001fed70 = v4904;

    // 0x14287dc90: mov qword ptr [rbp - 0xb8], r15
    *(uint8_t*)0x7fff001fed7f = t550;
    *(uint8_t*)0x7fff001fed7e = t551;
    *(uint8_t*)0x7fff001fed7d = t552;
    *(uint8_t*)0x7fff001fed7c = t553;
    *(uint8_t*)0x7fff001fed7b = t554;
    *(uint8_t*)0x7fff001fed7a = t555;
    *(uint8_t*)0x7fff001fed79 = t556;
    *(uint64_t*)0x7fff001fed78 = v4986;

    // 0x14287dca2: mov qword ptr [rbp - 0xa8], rdi
    *(uint8_t*)0x7fff001fed8f = t557;
    *(uint8_t*)0x7fff001fed8e = t558;
    *(uint8_t*)0x7fff001fed8d = t559;
    *(uint8_t*)0x7fff001fed8c = t560;
    *(uint8_t*)0x7fff001fed8b = t561;
    *(uint8_t*)0x7fff001fed8a = t562;
    *(uint8_t*)0x7fff001fed89 = t563;
    *(uint64_t*)0x7fff001fed88 = v5009;

    // 0x14287dcae: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v5024;

    // 0x14287dcc1: cmp r9d, 4
    *(bytes<0>*)<sym> = 0x0;

    // 0x14287dcdb: test edx, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14287dd3d: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001fee1f = t564;
    *(uint8_t*)0x7fff001fee1e = t565;
    *(uint8_t*)0x7fff001fee1d = t566;
    *(uint8_t*)0x7fff001fee1c = t567;
    *(uint8_t*)0x7fff001fee1b = t568;
    *(uint8_t*)0x7fff001fee1a = t569;
    *(uint8_t*)0x7fff001fee19 = t570;
    *(uint64_t*)0x7fff001fee18 = v4864;

    // 0x14287dd5e: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = t571;
    *(uint8_t*)0x7fff001fee06 = t572;
    *(uint8_t*)0x7fff001fee05 = t573;
    *(uint8_t*)0x7fff001fee04 = t574;
    *(uint8_t*)0x7fff001fee03 = t575;
    *(uint8_t*)0x7fff001fee02 = t576;
    *(uint8_t*)0x7fff001fee01 = t577;
    *(uint64_t*)0x7fff001fee00 = v5261;

    // 0x14287dd69: mov qword ptr [rbp - 0x98], r12
    *(uint8_t*)0x7fff001fed9f = t578;
    *(uint8_t*)0x7fff001fed9e = t579;
    *(uint8_t*)0x7fff001fed9d = t580;
    *(uint8_t*)0x7fff001fed9c = t581;
    *(uint8_t*)0x7fff001fed9b = t582;
    *(uint8_t*)0x7fff001fed9a = t583;
    *(uint8_t*)0x7fff001fed99 = t584;
    *(uint64_t*)0x7fff001fed98 = v5284;

    // 0x14287dd7d: mov qword ptr [rbp - 0x80], rdi
    *(uint8_t*)0x7fff001fedb7 = t585;
    *(uint8_t*)0x7fff001fedb6 = t586;
    *(uint8_t*)0x7fff001fedb5 = t587;
    *(uint8_t*)0x7fff001fedb4 = t588;
    *(uint8_t*)0x7fff001fedb3 = t589;
    *(uint8_t*)0x7fff001fedb2 = t590;
    *(uint8_t*)0x7fff001fedb1 = t591;
    *(uint64_t*)0x7fff001fedb0 = v5321;

    // 0x14287dd85: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t592;
    *(uint8_t*)0x7fff001fee0e = t593;
    *(uint8_t*)0x7fff001fee0d = t594;
    *(uint8_t*)0x7fff001fee0c = t595;
    *(uint8_t*)0x7fff001fee0b = t596;
    *(uint8_t*)0x7fff001fee0a = t597;
    *(uint8_t*)0x7fff001fee09 = t598;
    *(uint64_t*)0x7fff001fee08 = v5336;

    // 0x14287dd8d: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = t599;
    *(uint8_t*)0x7fff001feda6 = t600;
    *(uint8_t*)0x7fff001feda5 = t601;
    *(uint8_t*)0x7fff001feda4 = t602;
    *(uint8_t*)0x7fff001feda3 = t603;
    *(uint8_t*)0x7fff001feda2 = t604;
    *(uint8_t*)0x7fff001feda1 = t605;
    *(uint64_t*)0x7fff001feda0 = v5351;

    // 0x14287dd98: mov qword ptr [rbp - 0x88], r10
    *(uint8_t*)0x7fff001fedaf = t606;
    *(uint8_t*)0x7fff001fedae = t607;
    *(uint8_t*)0x7fff001fedad = t608;
    *(uint8_t*)0x7fff001fedac = t609;
    *(uint8_t*)0x7fff001fedab = t610;
    *(uint8_t*)0x7fff001fedaa = t611;
    *(uint8_t*)0x7fff001feda9 = t612;
    *(uint64_t*)0x7fff001feda8 = v5366;

    // 0x14287de7f: mov byte ptr [rbp - 1], dl
    *(uint8_t*)0x7fff001fee2f = 0x5a;

    // 0x14287de91: mov dword ptr [rbp - 0xe8], edx
    *(uint8_t*)0x7fff001fed4b = 0xef;
    *(uint8_t*)0x7fff001fed4a = 0x8d;
    *(uint8_t*)0x7fff001fed49 = 0xa5;
    *(uint8_t*)0x7fff001fed48 = 0x56;
    *(uint32_t*)0x7fff001fed48 = 0xef8da556;

    // 0x14287dea9: mov dword ptr [rbp - 0xe4], edx
    *(uint8_t*)0x7fff001fed4f = 0x1f;
    *(uint8_t*)0x7fff001fed4e = 0xb5;
    *(uint8_t*)0x7fff001fed4d = 0xa4;
    *(uint8_t*)0x7fff001fed4c = 0x46;
    *(uint32_t*)0x7fff001fed4c = 0x1fb5a446;

    // 0x14287deb2: mov qword ptr [rbp - 0x150], rdi
    *(uint8_t*)0x7fff001fece7 = 0xf3;
    *(uint8_t*)0x7fff001fece6 = 0x11;
    *(uint8_t*)0x7fff001fece5 = 0xd;
    *(uint8_t*)0x7fff001fece4 = 0x7d;
    *(uint8_t*)0x7fff001fece3 = 0x95;
    *(uint8_t*)0x7fff001fece2 = 0xcb;
    *(uint8_t*)0x7fff001fece1 = 0x35;
    *(uint64_t*)0x7fff001fece0 = v5692;

    // 0x14287df07: cmp r14, rax
    *(bytes<0>*)<sym> = 0xbf4915c0dc483a24;

    // 0x14287df17: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v5808;

    // 0x14287df8d: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v5942;

    // 0x14287dfa5: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v5970;

    // 0x14287dfaf: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v5987;

    // 0x14287dfc0: cmp r14, rax
    *(bytes<0>*)<sym> = 0x2839ea34778701fd;

    // 0x14287dfc7: mov byte ptr [rbp - 3], r10b
    *(uint8_t*)0x7fff001fee2d = 0x1;

    // 0x14287e005: mov qword ptr [rcx + r14], r12
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v6074;

    // 0x14287e014: mov byte ptr [r14 + rcx], bl
    *(uint8_t*)0x7fff001fed50 = t613;
    *(uint8_t*)0x7fff001fed50 = t613;

    // 0x14287e02c: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x448f748c4f6f5c55;

    // 0x14287e067: mov eax, ebx
    *(bytes<0>*)<sym> = t614;

    // 0x14287e076: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x2dd5fd200adfc8e2;

    // 0x14287e07d: mov byte ptr [rbp - 2], r10b
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x14287e0b8: mov ecx, dword ptr [r8 + rcx]
    *(bytes<0>*)<sym> = t615;

    // 0x14287e0ca: mov r8d, dword ptr [rbx + r8]
    *(bytes<0>*)<sym> = t615;

    // 0x14287e0db: mov qword ptr [rbp - 0xc0], rdi
    *(uint8_t*)0x7fff001fed77 = t616;
    *(uint8_t*)0x7fff001fed76 = t617;
    *(uint8_t*)0x7fff001fed75 = t618;
    *(uint8_t*)0x7fff001fed74 = t619;
    *(uint8_t*)0x7fff001fed73 = t620;
    *(uint8_t*)0x7fff001fed72 = t621;
    *(uint8_t*)0x7fff001fed71 = t622;
    *(uint64_t*)0x7fff001fed70 = v6278;

    // 0x14287e0e9: mov qword ptr [rbp - 0x10], rbx
    *(uint64_t*)0x7fff001fee20 = v6300;

    // 0x14287e0f2: and edi, ecx
    *(bytes<0>*)<sym> = t623;

    // 0x14287e0f4: lea esi, [r8 + rcx]
    *(bytes<0>*)<sym> = t624;

    // 0x14287e0fb: mov qword ptr [rbp - 0x140], r8
    *(uint8_t*)0x7fff001fecf7 = t625;
    *(uint8_t*)0x7fff001fecf6 = t626;
    *(uint8_t*)0x7fff001fecf5 = t627;
    *(uint8_t*)0x7fff001fecf4 = t628;
    *(uint8_t*)0x7fff001fecf3 = v3815;
    *(uint8_t*)0x7fff001fecf2 = v3816;
    *(uint8_t*)0x7fff001fecf1 = v3817;
    *(uint64_t*)0x7fff001fecf0 = v6265;

    // 0x14287e105: sub esi, edi
    *(bytes<0>*)<sym> = t629;

    // 0x14287e107: sub esi, edi
    *(bytes<0>*)<sym> = t630;

    // 0x14287e111: and edx, r8d
    *(bytes<0>*)<sym> = t631;

    // 0x14287e114: and r14d, r8d
    *(bytes<0>*)<sym> = t632;

    // 0x14287e117: and esi, r8d
    *(bytes<0>*)<sym> = t633;

    // 0x14287e127: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6406;

    // 0x14287e145: mov qword ptr [rbp - 0x48], r13
    *(uint64_t*)0x7fff001fede8 = v5936;

    // 0x14287e154: shr r11d, 0x15
    *(bytes<0>*)<sym> = t634;

    // 0x14287e158: shr ecx, 0x15
    *(bytes<0>*)<sym> = t635;

    // 0x14287e15b: shr edi, 0x14
    *(bytes<0>*)<sym> = t636;

    // 0x14287e15e: cmp r14d, esi
    *(bytes<0>*)<sym> = t637;

    // 0x14287e165: cmp r14d, edx
    *(bytes<0>*)<sym> = t638;

    // 0x14287e16c: movzx edx, word ptr [rdx + r9]
    *(bytes<0>*)<sym> = t639;
    *(bytes<0>*)<sym> = t640;

    // 0x14287e17d: movzx r9d, word ptr [r10 + r9]
    *(bytes<0>*)<sym> = t639;
    *(bytes<0>*)<sym> = t641;

    // 0x14287e198: sub ecx, edi
    *(bytes<0>*)<sym> = t642;

    // 0x14287e19a: shl ecx, 0x15
    *(bytes<0>*)<sym> = t643;

    // 0x14287e19d: or ecx, esi
    *(bytes<0>*)<sym> = t644;

    // 0x14287e19f: lea esi, [r9 + rdx]
    *(bytes<0>*)<sym> = t645;

    // 0x14287e1a3: and edx, r9d
    *(bytes<0>*)<sym> = t646;

    // 0x14287e1a6: add edx, edx
    *(bytes<0>*)<sym> = t647;

    // 0x14287e1aa: sub edi, edx
    *(bytes<0>*)<sym> = t648;

    // 0x14287e1b8: cmp r9d, esi
    *(bytes<0>*)<sym> = t649;

    // 0x14287e1be: cmp esi, edi
    *(bytes<0>*)<sym> = t650;

    // 0x14287e1d1: movzx ecx, dx
    *(bytes<0>*)<sym> = t651;
    *(bytes<0>*)<sym> = t652;

    // 0x14287e233: mov qword ptr [rbp - 0x138], rbx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v6444;

    // 0x14287e252: mov qword ptr [rbp - 0xa8], r10
    *(uint8_t*)0x7fff001fed8f = t653;
    *(uint8_t*)0x7fff001fed8e = t654;
    *(uint8_t*)0x7fff001fed8d = t655;
    *(uint8_t*)0x7fff001fed8c = t656;
    *(uint8_t*)0x7fff001fed8b = t657;
    *(uint8_t*)0x7fff001fed8a = t658;
    *(uint8_t*)0x7fff001fed89 = t659;
    *(uint64_t*)0x7fff001fed88 = v6830;

    // 0x14287e297: cmp r9, rax
    *(bytes<0>*)<sym> = t660;

    // 0x14287e29d: mov edx, ecx
    *(bytes<0>*)<sym> = t661;

    // 0x14287e29f: mov dword ptr [rbp - 0xb8], ecx
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint32_t*)0x7fff001fed78 = t661;

    // 0x14287e2e6: cmp r9, rcx
    *(bytes<0>*)<sym> = t662;

    // 0x14287e322: cmp r9, rcx
    *(bytes<0>*)<sym> = t663;

    // 0x14287e32d: and ecx, eax
    *(bytes<0>*)<sym> = t664;

    // 0x14287e32f: mov dword ptr [rbp - 0xb0], ecx
    *(uint8_t*)0x7fff001fed83 = t665;
    *(uint8_t*)0x7fff001fed82 = t666;
    *(uint8_t*)0x7fff001fed81 = t667;
    *(uint32_t*)0x7fff001fed80 = v7096;

    // 0x14287e33a: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint64_t*)0x7fff001fee18 = v7113;

    // 0x14287e350: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v7137;

    // 0x14287e45c: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v7452;

    // 0x14287e510: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v7681;

    // 0x14287e527: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14287e52d: mov dword ptr [rbp - 0x98], edx
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint32_t*)0x7fff001fed98 = 0x1;

    // 0x14287e573: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14287e579: mov dword ptr [rbp - 0x90], edx
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint32_t*)0x7fff001feda0 = 0x1;

    // 0x14287e5b9: mov dword ptr [r10 + rcx], r14d
    *(uint8_t*)0x7fff001fed53 = 0xef;
    *(uint8_t*)0x7fff001fed52 = 0x8d;
    *(uint32_t*)0x7fff001fed50 = 0xef8da556;

    // 0x14287e5cc: mov word ptr [r10 + rcx], r14w
    *(uint8_t*)0x7fff001fed51 = 0xa4;
    *(uint8_t*)0x7fff001fed50 = 0x46;
    *(uint16_t*)0x7fff001fed50 = 0xa446;

    // 0x14287e5e5: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14287e5f1: mov dword ptr [rbp - 0xa0], edi
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint32_t*)0x7fff001fed90 = 0x1;

    // 0x14287e62c: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001fedaf = 0xaf;
    *(uint8_t*)0x7fff001fedae = 0x69;
    *(uint8_t*)0x7fff001fedad = 0x7f;
    *(uint8_t*)0x7fff001fedac = 0x1b;
    *(uint8_t*)0x7fff001fedab = 0x1;
    *(uint8_t*)0x7fff001fedaa = 0x94;
    *(uint8_t*)0x7fff001feda9 = 0x16;
    *(uint64_t*)0x7fff001feda8 = v7999;

    // 0x14287e672: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v7948;

    // 0x14287e686: mov qword ptr [rbp - 0x10], r13
    *(uint8_t*)0x7fff001fee27 = 0x5e;
    *(uint8_t*)0x7fff001fee26 = 0xf2;
    *(uint8_t*)0x7fff001fee25 = 0xe6;
    *(uint8_t*)0x7fff001fee24 = 0xe0;
    *(uint8_t*)0x7fff001fee23 = 0xb3;
    *(uint8_t*)0x7fff001fee22 = 0xde;
    *(uint8_t*)0x7fff001fee21 = 0xd7;
    *(uint64_t*)0x7fff001fee20 = v8130;

    // 0x14287e714: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v8308;

    // 0x14287e71f: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v8326;

    // 0x14287e76d: and r10d, 0x113ec4d9
    *(bytes<0>*)<sym> = t668;

    // 0x14287e774: cmp r9, rsi
    *(bytes<0>*)<sym> = t669;

    // 0x14287e777: adc r15d, 0
    *(bytes<0>*)<sym> = t670;

    // 0x14287e77e: cmp r9, rcx
    *(bytes<0>*)<sym> = t671;

    // 0x14287e781: sbb r15d, r10d
    *(bytes<0>*)<sym> = t672;

    // 0x14287e78b: mov qword ptr [rsi], r13
    *(uint8_t*)0x7fff001fee47 = 0x5e;
    *(uint8_t*)0x7fff001fee46 = 0xf2;
    *(uint8_t*)0x7fff001fee45 = 0xe6;
    *(uint8_t*)0x7fff001fee44 = 0xe0;
    *(uint8_t*)0x7fff001fee43 = 0xb3;
    *(uint8_t*)0x7fff001fee42 = 0xde;
    *(uint8_t*)0x7fff001fee41 = 0xd7;
    *(uint64_t*)0x7fff001fee40 = v8130;

    // 0x14287e78e: mov qword ptr [rsi + 8], r8
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v8348;

    // 0x14287e795: add r15d, 0x189f626c
    *(bytes<0>*)<sym> = t673;

    // 0x14287e7b3: mov r8d, eax
    *(bytes<0>*)<sym> = t674;

    // 0x14287e7b6: shr r8d, cl
    *(bytes<0>*)<sym> = t675;

    // 0x14287e80d: mov qword ptr [r13 + 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = t676;
    *(uint8_t*)0x7fff001fee76 = t677;
    *(uint8_t*)0x7fff001fee75 = t678;
    *(uint8_t*)0x7fff001fee74 = t679;
    *(uint8_t*)0x7fff001fee73 = t680;
    *(uint8_t*)0x7fff001fee72 = t681;
    *(uint8_t*)0x7fff001fee71 = t682;
    *(uint64_t*)0x7fff001fee70 = v8655;

    // 0x14287e847: or r11d, r10d
    *(bytes<0>*)<sym> = t683;

    // 0x14287e84a: cmp r9, rax
    *(bytes<0>*)<sym> = v8710;

    // 0x14287e84d: adc esi, r10d
    *(bytes<0>*)<sym> = t684;

    // 0x14287e853: cmp r9, r8
    *(bytes<0>*)<sym> = v8710;

    // 0x14287e856: sbb esi, r11d
    *(bytes<0>*)<sym> = t685;

    // 0x14287e87d: mov qword ptr [r13 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t686;
    *(uint8_t*)0x7fff001fef2e = t687;
    *(uint8_t*)0x7fff001fef2d = t688;
    *(uint8_t*)0x7fff001fef2c = t689;
    *(uint8_t*)0x7fff001fef2b = t690;
    *(uint8_t*)0x7fff001fef2a = t691;
    *(uint8_t*)0x7fff001fef29 = t692;
    *(uint64_t*)0x7fff001fef28 = v8828;

    // 0x14287e90a: mov qword ptr [r13 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v8979;

    // 0x14287e951: mov qword ptr [r13 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = t693;
    *(uint8_t*)0x7fff001fef3e = t694;
    *(uint8_t*)0x7fff001fef3d = t695;
    *(uint8_t*)0x7fff001fef3c = t696;
    *(uint8_t*)0x7fff001fef3b = t697;
    *(uint8_t*)0x7fff001fef3a = t698;
    *(uint8_t*)0x7fff001fef39 = t699;
    *(uint64_t*)0x7fff001fef38 = v9041;

    // 0x14287e969: mov qword ptr [r13 + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = t700;
    *(uint8_t*)0x7fff001fef46 = t701;
    *(uint8_t*)0x7fff001fef45 = t702;
    *(uint8_t*)0x7fff001fef44 = t703;
    *(uint8_t*)0x7fff001fef43 = t704;
    *(uint8_t*)0x7fff001fef42 = t705;
    *(uint8_t*)0x7fff001fef41 = t706;
    *(uint64_t*)0x7fff001fef40 = v9072;

    // 0x14287e9cb: mov qword ptr [r14 + 0x128], rax
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v9193;

    // 0x14287ea05: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v9240;

    // 0x14287ea1e: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v9273;

    // 0x14287ea36: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v9306;

    // 0x14287ea78: mov qword ptr [r14 + 0x150], r9
    *(uint8_t*)0x7fff001fef97 = t707;
    *(uint8_t*)0x7fff001fef96 = t708;
    *(uint8_t*)0x7fff001fef95 = t709;
    *(uint8_t*)0x7fff001fef94 = t710;
    *(uint8_t*)0x7fff001fef93 = t711;
    *(uint8_t*)0x7fff001fef92 = t712;
    *(uint8_t*)0x7fff001fef91 = t713;
    *(uint64_t*)0x7fff001fef90 = v9371;

    // 0x14287eb92: mov qword ptr [r14 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v9704;

    // 0x14287ebc6: mov dword ptr [rbp - 0x18], esi
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint32_t*)0x7fff001fee18 = 0x0;

    // 0x14287ebc9: mov ecx, dword ptr [rbp - 0xf0]
    *(bytes<0>*)<sym> = t536;

    // 0x14287ebd1: mov eax, dword ptr [rbp - 0xec]
    *(bytes<0>*)<sym> = t540;

    // 0x14287ebd7: and eax, dword ptr [rbp - 0xf4]
    *(bytes<0>*)<sym> = t714;

    // 0x14287ec17: mov esi, r8d
    *(bytes<0>*)<sym> = t715;

    // 0x14287ec1a: sub esi, edx
    *(bytes<0>*)<sym> = t716;

    // 0x14287ec4c: mov qword ptr [rbp - 0x48], r15
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v9927;

    // 0x14287ec80: mov edx, r11d
    *(bytes<0>*)<sym> = t717;

    // 0x14287ec83: sub edx, esi
    *(bytes<0>*)<sym> = t718;

    // 0x14287ecbd: mov dword ptr [rcx + 0x198], eax
    *(uint32_t*)0x7fff001fefd8 = 0x242ea06d;

    // 0x14287ecda: sub r8d, eax
    *(bytes<0>*)<sym> = t719;

    // 0x14287ece8: sub r11d, r8d
    *(bytes<0>*)<sym> = t720;

    // 0x14287ed16: mov dword ptr [rcx + 0x19c], r12d
    *(uint32_t*)0x7fff001fefdc = 0x41b56655;

    // 0x14287ed27: mov qword ptr [rcx + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v10267;

    // 0x14287ed3f: mov qword ptr [rcx + 0x1a8], rax
    *(uint64_t*)0x7fff001fefe8 = v10282;

    // 0x14047a2c6: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x47;
    *(uint8_t*)0x7fff001fee39 = 0xa2;
    *(uint64_t*)0x7fff001fee38 = 0x14047a2cb;

    // 0x14047a2d3: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x47;
    *(uint8_t*)0x7fff001feff9 = 0xa2;
    *(uint64_t*)0x7fff001feff8 = 0x14047a2d7;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t721;
    *(uint8_t*)0x7fff001feff6 = t722;
    *(uint8_t*)0x7fff001feff5 = t723;
    *(uint8_t*)0x7fff001feff4 = t724;
    *(uint8_t*)0x7fff001feff3 = t725;
    *(uint8_t*)0x7fff001feff2 = t726;
    *(uint8_t*)0x7fff001feff1 = t727;
    *(uint64_t*)0x7fff001feff0 = v10483;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t728;
    *(uint8_t*)0x7fff001fefee = t729;
    *(uint8_t*)0x7fff001fefed = t730;
    *(uint8_t*)0x7fff001fefec = t731;
    *(uint8_t*)0x7fff001fefeb = t732;
    *(uint8_t*)0x7fff001fefea = t733;
    *(uint8_t*)0x7fff001fefe9 = t734;
    *(uint64_t*)0x7fff001fefe8 = v10491;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t735;
    *(uint8_t*)0x7fff001fefe6 = t736;
    *(uint8_t*)0x7fff001fefe5 = t737;
    *(uint8_t*)0x7fff001fefe4 = t738;
    *(uint8_t*)0x7fff001fefe3 = t739;
    *(uint8_t*)0x7fff001fefe2 = t740;
    *(uint8_t*)0x7fff001fefe1 = t741;
    *(uint64_t*)0x7fff001fefe0 = v10523;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t742;
    *(uint8_t*)0x7fff001fefde = t743;
    *(uint8_t*)0x7fff001fefdd = t744;
    *(uint8_t*)0x7fff001fefdc = t745;
    *(uint8_t*)0x7fff001fefdb = t746;
    *(uint8_t*)0x7fff001fefda = t747;
    *(uint8_t*)0x7fff001fefd9 = t748;
    *(uint64_t*)0x7fff001fefd8 = v10521;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x15;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x14015000c;

    // 0x5938f5aa17daa3b4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t749;
    *(uint8_t*)0x0 = t749;

    // 0x5938f5aa17daa3b6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t750;
    *(uint8_t*)0x0 = t750;

    // 0x5938f5aa17daa3b8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t751;
    *(uint8_t*)0x0 = t751;

    // 0x5938f5aa17daa3ba: add byte ptr [rax], al
    *(uint8_t*)0x0 = t752;
    *(uint8_t*)0x0 = t752;

    // 0x5938f5aa17daa3bc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t753;
    *(uint8_t*)0x0 = t753;

    // 0x5938f5aa17daa3be: add byte ptr [rax], al
    *(uint8_t*)0x0 = t754;
    *(uint8_t*)0x0 = t754;

    // 0x5938f5aa17daa3c0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t755;
    *(uint8_t*)0x0 = t755;

    // 0x5938f5aa17daa3c2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t756;
    *(uint8_t*)0x0 = t756;

    // 0x5938f5aa17daa3c4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t757;
    *(uint8_t*)0x0 = t757;

    // 0x5938f5aa17daa3c6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t758;
    *(uint8_t*)0x0 = t758;

    // 0x5938f5aa17daa3c8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t759;
    *(uint8_t*)0x0 = t759;

    // 0x5938f5aa17daa3ca: add byte ptr [rax], al
    *(uint8_t*)0x0 = t760;
    *(uint8_t*)0x0 = t760;

    // 0x5938f5aa17daa3cc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t761;
    *(uint8_t*)0x0 = t761;

    // 0x5938f5aa17daa3ce: add byte ptr [rax], al
    *(uint8_t*)0x0 = t762;
    *(uint8_t*)0x0 = t762;

    // 0x5938f5aa17daa3d0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t763;
    *(uint8_t*)0x0 = t763;

    // 0x5938f5aa17daa3d2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t764;
    *(uint8_t*)0x0 = t764;

    // 0x5938f5aa17daa3d4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t765;
    *(uint8_t*)0x0 = t765;

    // 0x5938f5aa17daa3d6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t766;
    *(uint8_t*)0x0 = t766;

    // 0x5938f5aa17daa3d8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t767;
    *(uint8_t*)0x0 = t767;

    // 0x5938f5aa17daa3da: add byte ptr [rax], al
    *(uint8_t*)0x0 = t768;
    *(uint8_t*)0x0 = t768;

    // 0x5938f5aa17daa3dc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t769;
    *(uint8_t*)0x0 = t769;

    // 0x5938f5aa17daa3de: add byte ptr [rax], al
    *(uint8_t*)0x0 = t770;
    *(uint8_t*)0x0 = t770;

    // 0x5938f5aa17daa3e0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t771;
    *(uint8_t*)0x0 = t771;

    // 0x5938f5aa17daa3e2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t772;
    *(uint8_t*)0x0 = t772;

    // 0x5938f5aa17daa3e4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t773;
    *(uint8_t*)0x0 = t773;

    // 0x5938f5aa17daa3e6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t774;
    *(uint8_t*)0x0 = t774;

    // 0x5938f5aa17daa3e8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t775;
    *(uint8_t*)0x0 = t775;

    // 0x5938f5aa17daa3ea: add byte ptr [rax], al
    *(uint8_t*)0x0 = t776;
    *(uint8_t*)0x0 = t776;

    // 0x5938f5aa17daa3ec: add byte ptr [rax], al
    *(uint8_t*)0x0 = t777;
    *(uint8_t*)0x0 = t777;

    // 0x5938f5aa17daa3ee: add byte ptr [rax], al
    *(uint8_t*)0x0 = t778;
    *(uint8_t*)0x0 = t778;

    // 0x5938f5aa17daa3f0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t779;
    *(uint8_t*)0x0 = t779;

    // 0x5938f5aa17daa3f2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t780;
    *(uint8_t*)0x0 = t780;

    // 0x5938f5aa17daa3f4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t781;
    *(uint8_t*)0x0 = t781;

    // 0x5938f5aa17daa3f6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t782;
    *(uint8_t*)0x0 = t782;

    // 0x5938f5aa17daa3f8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t783;
    *(uint8_t*)0x0 = t783;

    // 0x5938f5aa17daa3fa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t784;
    *(uint8_t*)0x0 = t784;

    // 0x5938f5aa17daa3fc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t785;
    *(uint8_t*)0x0 = t785;

    // 0x5938f5aa17daa3fe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t786;
    *(uint8_t*)0x0 = t786;

    // 0x5938f5aa17daa400: add byte ptr [rax], al
    *(uint8_t*)0x0 = t787;
    *(uint8_t*)0x0 = t787;

    // 0x5938f5aa17daa402: add byte ptr [rax], al
    *(uint8_t*)0x0 = t788;
    *(uint8_t*)0x0 = t788;

    // 0x5938f5aa17daa404: add byte ptr [rax], al
    *(uint8_t*)0x0 = t789;
    *(uint8_t*)0x0 = t789;
```
