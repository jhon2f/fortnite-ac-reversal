# Devirtualized pseudocode — chain driver_1403bb51b

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403bb51b` |
| seed | `0xdadd840e72f6a3b2` |
| insns_emulated | `3651` |
| expected_insns | `1170` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x103c1ae4313bdd0f` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1080 |
| raw mem_writes | 6286 |
| stmts after lifting | 2612 |
| constant-only writes before fold | 1436 |
| constant-only writes after fold  | 1436 |
| byte-stores coalesced | 155 |
| stmts killed by DCE | 835 |
| CSE duplicate RHS avoided | 53 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.89 |

## Final register state (meta.final_regs)

```
   rax = 0x103c1ae4313bca29
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x103c1ae4313bdd11
```

## CSE common sub-expressions

```
    t1 = (v3031 ^ v3029)
    t2 = (v3035 * v3029)
    t3 = (v3046 >> 0x3c)
    t4 = (v3072 >> 0x3e)
    t5 = zext<?>(v3083)
    t6 = (v3076 >> (zext<64>(extract<7:0>(v3048)) & 0x3f))
    t7 = (v3086 ^ v3042)
    t8 = (v3093 * v3029)
    t9 = (v3106 ^ v3104)
   t10 = (v3110 * v3104)
   t11 = (v3121 >> 0x3c)
   t12 = (v3130 >> 0x3e)
   t13 = zext<?>(v3141)
   t14 = (v3134 >> (zext<64>(extract<7:0>(v3123)) & 0x3f))
   t15 = (v3144 ^ v3117)
   t16 = (v3151 * v3104)
   t17 = (v3158 ^ v3100)
   t18 = concat(0x0, ((v3191 == 0) ? 0x1 : 0x0))
   t19 = concat(0x0, ((v3191 == 1) ? 0x1 : 0x0))
   t20 = (v3217 ^ v3215)
   t21 = (v3230 * v3215)
   t22 = (v3241 >> 0x3c)
   t23 = (v3250 >> 0x3e)
   t24 = zext<?>(v3265)
   t25 = (v3258 >> (zext<64>(extract<7:0>(v3243)) & 0x3f))
   t26 = (v3268 ^ v3237)
   t27 = (v3275 * v3215)
   t28 = (v3282 ^ v3100)
   t29 = concat(0x0, ((v3319 == 0) ? 0x1 : 0x0))
   t30 = (v3340 ^ v3338)
   t31 = (v3342 * v3338)
   t32 = (v3353 >> 0x3c)
   t33 = (v3362 >> 0x3e)
   t34 = zext<?>(v3373)
   t35 = (v3366 >> (zext<64>(extract<7:0>(v3355)) & 0x3f))
   t36 = (v3376 ^ v3349)
   t37 = (v3383 * v3338)
   t38 = (v3390 ^ v3100)
   t39 = concat(0x0, ((v3423 == 0) ? 0x1 : 0x0))
   t40 = concat(0x0, ((v3423 == 1) ? 0x1 : 0x0))
   t41 = (v3895 ^ v3893)
   t42 = (v3899 * v3893)
   t43 = (v3910 >> 0x3c)
   t44 = (v3938 >> 0x20)
   t45 = zext<?>(v3949)
   t46 = (v3942 >> (zext<64>(extract<7:0>(v3912)) & 0x3f))
   t47 = (v3952 ^ v3906)
   t48 = (v3968 ^ v3966)
   t49 = (v3970 * v3966)
   t50 = (v3981 >> 0x3c)
   t51 = (v3990 >> 0x20)
   t52 = zext<?>(v4001)
   t53 = (v3994 >> (zext<64>(extract<7:0>(v3983)) & 0x3f))
   t54 = (v3959 * v3893)
   t55 = (v4004 ^ v3977)
   t56 = (v4015 * v3966)
   t57 = (v4022 ^ v4011)
   t58 = (v4046 ^ v4033)
   t59 = (v4048 * v4033)
   t60 = (v4059 >> 0x3c)
   t61 = (v4068 >> 0x20)
   t62 = zext<?>(v4083)
   t63 = (v4076 >> (zext<64>(extract<7:0>(v4061)) & 0x3f))
   t64 = (v4093 ^ v4026)
   t65 = (v4086 ^ v4055)
   t66 = (v4102 * v4033)
   t67 = (v4109 ^ v4011)
   t68 = (v4133 ^ v4126)
   t69 = (v4135 | v4095)
   t70 = concat(0x2478c7f31947ef, ((v4178 == 1) ? 0x1 : 0x0))
   t71 = (v4184 ^ v4182)
   t72 = (v4186 * v4182)
   t73 = (v4197 >> 0x3c)
   t74 = (v4206 >> 0x20)
   t75 = zext<?>(v4217)
   t76 = (v4210 >> (zext<64>(extract<7:0>(v4199)) & 0x3f))
   t77 = (v4220 ^ v4193)
   t78 = (v4227 * v4182)
   t79 = concat(0x2478c7f31947ef, (((v4178 == 1) ? 0x1 : 0x0) & 0x1))
   t80 = (v4234 ^ v4113)
   t81 = concat(0x0, ((v4262 == 1) ? 0x1 : 0x0))
   t82 = zext<?>(v4269)
   t83 = zext<?>(v4272)
   t84 = concat(extract<63:8>(v3897), 0x70)
   t85 = concat(0x0, (((v3423 == 1) ? 0x1 : 0x0) & ((v3319 == 1) ? 0x1 : 0x0)))
   t86 = concat(0x0, ((((v3423 == 1) ? 0x1 : 0x0) & ((v3319 == 1) ? 0x1 : 0x0)) & v2873))
   t87 = zext<?>(v4391)
   t88 = zext<?>(v4394)
   t89 = (v4342 | v4280)
   t90 = (v4402 | v4409)
   t91 = (v4438 * v4436)
   t92 = extract<127:64>((zext<?>(v4438) * 0x809cf30369e25e18))
   t93 = (v4449 * v4429)
   t94 = (v4447 + v4451)
   t95 = (v4463 * v4429)
   t96 = (v4471 * v4469)
   t97 = extract<127:64>((zext<?>(v4471) * 0xf1270228c433b0b0))
   t98 = (v4480 + v4465)
   t99 = (v4490 * v4429)
  t100 = (v4498 * v4496)
  t101 = extract<127:64>((zext<?>(v4498) * 0xe7ee1c3463a8d796))
  t102 = (v4501 + v4492)
  t103 = (v4416 | v4513)
  t104 = (v4500 + v4533)
  t105 = ((v4556 + v4505) + zext<?>(v4537))
  t106 = (v4577 + v4478)
  t107 = ((v4600 + v4482) + zext<?>(v4581))
  t108 = (v4621 + v4445)
  t109 = ((v4644 + v4455) + zext<?>(v4625))
  t110 = (v4745 * v4738)
  t111 = (v4751 + v4747)
  t112 = (v4763 * v4738)
  t113 = (v4769 + v4765)
  t114 = (v4794 | v4781)
  t115 = (v4818 | v3321)
  t116 = (v4825 | v3193)
  t117 = (v4839 | v4803)
  t118 = (v4853 * v4846)
  t119 = (v4859 + v4855)
  t120 = (v4877 & v4875)
  t121 = (0x1c + v4873)
  t122 = (v4886 & v4875)
  t123 = (v4869 * v2403)
  t124 = (v4873 >> 0x29)
  t125 = zext<?>(v4989)
  t126 = (v4990 << 0x29)
  t127 = (v5134 | v4888)
  t128 = (v5148 - v5141)
  t129 = zext<?>(v6497)
  t130 = concat(extract<63:8>(v6498), (((v3191 == 1) ? 0x1 : 0x0) & ((v3319 == 1) ? 0x1 : 0x0)))
  t131 = concat(extract<63:8>(v6498), ((((v3191 == 1) ? 0x1 : 0x0) & ((v3319 == 1) ? 0x1 : 0x0)) & 0x1))
  t132 = zext<?>(v6516)
  t133 = (v6521 ^ v6519)
  t134 = (v6523 * v6519)
  t135 = (v6534 >> 0x3c)
  t136 = (v6543 >> 0x3e)
  t137 = zext<?>(v6554)
  t138 = (v6547 >> (zext<64>(extract<7:0>(v6536)) & 0x3f))
  t139 = zext<?>(v6565)
  t140 = zext<?>(v6570)
  t141 = (v6557 ^ v6530)
  t142 = (v6578 * v6519)
  t143 = (v6585 ^ v3100)
  t144 = (v6652 + v6589)
  t145 = (v6589 - v6636)
  t146 = (v6676 + v6668)
  t147 = (v6740 | v4796)
  t148 = (v6754 * v6747)
  t149 = (v6760 + v6756)
  t150 = (v6678 * v6571)
  t151 = (v6762 * v6774)
  t152 = concat(extract<63:8>(v6756), 0xda)
  t153 = (v6770 + v6636)
  t154 = (v6859 - v6833)
  t155 = (v6852 - v6833)
  t156 = (v6873 - v6869)
  t157 = (v6889 + v6881)
  t158 = (v6899 + v6901)
  t159 = (v6901 ^ v6922)
  t160 = (v6924 * v6922)
  t161 = (v6935 >> 0x3c)
  t162 = (v6944 >> 0x20)
  t163 = zext<?>(v6955)
  t164 = (v6948 >> (zext<64>(extract<7:0>(v6937)) & 0x3f))
  t165 = (v6958 ^ v6931)
  t166 = (v6965 * v6922)
  t167 = (v6972 ^ v4011)
  t168 = (v6987 + v6833)
  t169 = (v6660 * v6571)
  t170 = (v6646 - v6997)
  t171 = (v7020 + v7012)
  t172 = (v7012 + v6976)
  t173 = (v6976 - v6833)
  t174 = (v7060 - v6869)
  t175 = (v7084 - v6989)
  t176 = (v7076 - v7094)
  t177 = (v7106 + v7098)
  t178 = (v6989 + v4998)
  t179 = (v7116 + v7094)
  t180 = (v7132 + v7124)
  t181 = (v7108 * v4280)
  t182 = (v7134 + v7142)
  t183 = (v7281 * v7277)
  t184 = (v7287 * v7277)
  t185 = (v7283 + v7275)
  t186 = (v7301 * v7275)
  t187 = (v7303 + v7289)
  t188 = (v7307 * v6571)
  t189 = (v7293 + v7315)
  t190 = (v7289 - v7315)
  t191 = concat(0x0, (((v3319 == 0) ? 0x1 : 0x0) | v3435))
  t192 = concat(0x0, (((v3191 == 0) ? 0x1 : 0x0) | (((v3319 == 0) ? 0x1 : 0x0) | v3435)))
  t193 = zext<?>(v7361)
  t194 = (v7412 * v6571)
  t195 = (v7402 - v7420)
  t196 = (v7443 + v7435)
  t197 = (v7435 - v7455)
  t198 = (v7478 + v7470)
  t199 = (v7319 + v7512)
  t200 = (v7512 + v5011)
  t201 = (v7327 + v3108)
  t202 = (v7532 - v7524)
  t203 = (v7540 * v7548)
  t204 = (v7550 + v7516)
  t205 = (v7668 * v7676)
  t206 = (v7720 + v7716)
  t207 = (v7722 * v7676)
  t208 = (v7736 + v7730)
  t209 = (v7808 * v7802)
  t210 = (v7804 * v7814)
  t211 = (v7810 + v7818)
  t212 = (v7822 * v7796)
  t213 = (v7796 * v7834)
  t214 = (v7840 * v7836)
  t215 = (v7842 + v7834)
  t216 = (v7854 * v7834)
  t217 = (v7860 * v7836)
  t218 = (v7856 + v7862)
  t219 = (v7846 + v7874)
  t220 = (v7862 - v7874)
  t221 = (v7886 * v7894)
  t222 = (v7896 + v7878)
  t223 = (v8023 * v7894)
  t224 = (v8102 - v8095)
  t225 = (v8112 + v8104)
  t226 = (v8124 * v8114)
  t227 = (v8137 + v8131)
  t228 = (v8219 * v8226)
  t229 = (v7816 * v8232)
  t230 = (v8234 + v8228)
  t231 = (v8238 + v7830)
  t232 = (v7818 - v7830)
  t233 = (v8262 * v8226)
  t234 = (v8264 + v8254)
  t235 = (v8226 * v8232)
  t236 = (v8280 + v8254)
  t237 = (v8246 + v8276)
  t238 = (v8284 - v8276)
  t239 = (v8300 * v7894)
  t240 = (v8308 + v8292)
  t241 = (v8390 - v8386)
  t242 = (v8402 + v8392)
  t243 = (v8414 + v6997)
  t244 = (v8422 + v8400)
  t245 = (v8438 + v8430)
  t246 = (v8404 * v8448)
  t247 = (v8440 + v8450)
  t248 = (v8493 + v8485)
  t249 = (v8485 - v8503)
  t250 = (v8507 * v8448)
  t251 = (v8519 + v7420)
  t252 = (v8527 + v7455)
  t253 = (v8543 + v8503)
  t254 = (v8551 + v8515)
  t255 = (v8567 + v8559)
  t256 = (v8569 + v7146)
  t257 = extract<63:56>(v2048)
  t258 = extract<55:48>(v2048)
  t259 = extract<47:40>(v2048)
  t260 = extract<39:32>(v2048)
  t261 = extract<31:24>(v2048)
  t262 = extract<23:16>(v2048)
  t263 = extract<15:8>(v2048)
  t264 = extract<63:56>(v2050)
  t265 = extract<55:48>(v2050)
  t266 = extract<47:40>(v2050)
  t267 = extract<39:32>(v2050)
  t268 = extract<31:24>(v2050)
  t269 = extract<23:16>(v2050)
  t270 = extract<15:8>(v2050)
  t271 = extract<63:56>(v2054)
  t272 = extract<55:48>(v2054)
  t273 = extract<47:40>(v2054)
  t274 = extract<39:32>(v2054)
  t275 = extract<31:24>(v2054)
  t276 = extract<23:16>(v2054)
  t277 = extract<15:8>(v2054)
  t278 = extract<63:56>(v2058)
  t279 = extract<55:48>(v2058)
  t280 = extract<47:40>(v2058)
  t281 = extract<39:32>(v2058)
  t282 = extract<31:24>(v2058)
  t283 = extract<23:16>(v2058)
  t284 = extract<15:8>(v2058)
  t285 = extract<63:56>(v2056)
  t286 = extract<55:48>(v2056)
  t287 = extract<47:40>(v2056)
  t288 = extract<39:32>(v2056)
  t289 = extract<31:24>(v2056)
  t290 = extract<23:16>(v2056)
  t291 = extract<15:8>(v2056)
  t292 = extract<63:56>(v2051)
  t293 = extract<55:48>(v2051)
  t294 = extract<47:40>(v2051)
  t295 = extract<39:32>(v2051)
  t296 = extract<31:24>(v2051)
  t297 = extract<23:16>(v2051)
  t298 = extract<15:8>(v2051)
  t299 = extract<63:56>(v2053)
  t300 = extract<55:48>(v2053)
  t301 = extract<47:40>(v2053)
  t302 = extract<39:32>(v2053)
  t303 = extract<31:24>(v2053)
  t304 = extract<23:16>(v2053)
  t305 = extract<15:8>(v2053)
  t306 = extract<63:56>(v2055)
  t307 = extract<55:48>(v2055)
  t308 = extract<47:40>(v2055)
  t309 = extract<39:32>(v2055)
  t310 = extract<31:24>(v2055)
  t311 = extract<23:16>(v2055)
  t312 = extract<15:8>(v2055)
  t313 = extract<63:56>(v2057)
  t314 = extract<55:48>(v2057)
  t315 = extract<47:40>(v2057)
  t316 = extract<39:32>(v2057)
  t317 = extract<31:24>(v2057)
  t318 = extract<23:16>(v2057)
  t319 = extract<15:8>(v2057)
  t320 = extract<63:56>(v2403)
  t321 = extract<55:48>(v2403)
  t322 = extract<47:40>(v2403)
  t323 = extract<39:32>(v2403)
  t324 = extract<31:24>(v2403)
  t325 = extract<23:16>(v2403)
  t326 = extract<15:8>(v2403)
  t327 = extract<63:56>(v2059)
  t328 = extract<55:48>(v2059)
  t329 = extract<47:40>(v2059)
  t330 = extract<39:32>(v2059)
  t331 = extract<31:24>(v2059)
  t332 = extract<23:16>(v2059)
  t333 = extract<15:8>(v2059)
  t334 = extract<63:56>(v2049)
  t335 = extract<55:48>(v2049)
  t336 = extract<47:40>(v2049)
  t337 = extract<39:32>(v2049)
  t338 = extract<31:24>(v2049)
  t339 = extract<23:16>(v2049)
  t340 = extract<15:8>(v2049)
  t341 = extract<31:0>(v3048)
  t342 = extract<31:0>(v3123)
  t343 = (v3162 - v3169)
  t344 = extract<31:0>(v3206)
  t345 = extract<63:56>(v3108)
  t346 = extract<55:48>(v3108)
  t347 = extract<47:40>(v3108)
  t348 = extract<39:32>(v3108)
  t349 = extract<31:24>(v3108)
  t350 = extract<23:16>(v3108)
  t351 = extract<15:8>(v3108)
  t352 = extract<31:0>(v3243)
  t353 = extract<63:56>(v3100)
  t354 = extract<55:48>(v3100)
  t355 = extract<47:40>(v3100)
  t356 = extract<39:32>(v3100)
  t357 = extract<31:24>(v3100)
  t358 = extract<23:16>(v3100)
  t359 = extract<15:8>(v3100)
  t360 = (v3286 - v3304)
  t361 = extract<31:0>(v3355)
  t362 = (v3394 - v3401)
  t363 = extract<31:0>(v3912)
  t364 = extract<31:0>(v3983)
  t365 = extract<63:56>(v3897)
  t366 = extract<55:48>(v3897)
  t367 = extract<47:40>(v3897)
  t368 = extract<39:32>(v3897)
  t369 = extract<31:24>(v3897)
  t370 = extract<23:16>(v3897)
  t371 = extract<15:8>(v3897)
  t372 = extract<31:0>(v4061)
  t373 = extract<63:56>(v4011)
  t374 = extract<55:48>(v4011)
  t375 = extract<47:40>(v4011)
  t376 = extract<39:32>(v4011)
  t377 = extract<31:24>(v4011)
  t378 = extract<23:16>(v4011)
  t379 = extract<15:8>(v4011)
  t380 = extract<31:0>(v4199)
  t381 = (v4247 - v4254)
  t382 = (((v4178 == 1) ? 0x1 : 0x0) & 0x1)
  t383 = zext<?>(v4268)
  t384 = (extract<31:0>(v4266) & v4269)
  t385 = ((((v3423 == 1) ? 0x1 : 0x0) & ((v3319 == 1) ? 0x1 : 0x0)) & v2873)
  t386 = zext<?>(v4390)
  t387 = (v4391 & extract<31:0>(v3206))
  t388 = extract<63:56>(v4280)
  t389 = extract<55:48>(v4280)
  t390 = extract<47:40>(v4280)
  t391 = extract<39:32>(v4280)
  t392 = extract<31:24>(v4272)
  t393 = extract<23:16>(v4272)
  t394 = extract<15:8>(v4272)
  t395 = extract<63:56>(v4535)
  t396 = extract<55:48>(v4535)
  t397 = extract<47:40>(v4535)
  t398 = extract<39:32>(v4535)
  t399 = extract<31:24>(v4535)
  t400 = extract<23:16>(v4535)
  t401 = extract<15:8>(v4535)
  t402 = extract<63:56>(v4558)
  t403 = extract<55:48>(v4558)
  t404 = extract<47:40>(v4558)
  t405 = extract<39:32>(v4558)
  t406 = extract<31:24>(v4558)
  t407 = extract<23:16>(v4558)
  t408 = extract<15:8>(v4558)
  t409 = extract<63:56>(v4579)
  t410 = extract<55:48>(v4579)
  t411 = extract<47:40>(v4579)
  t412 = extract<39:32>(v4579)
  t413 = extract<31:24>(v4579)
  t414 = extract<23:16>(v4579)
  t415 = extract<15:8>(v4579)
  t416 = extract<63:56>(v4602)
  t417 = extract<55:48>(v4602)
  t418 = extract<47:40>(v4602)
  t419 = extract<39:32>(v4602)
  t420 = extract<31:24>(v4602)
  t421 = extract<23:16>(v4602)
  t422 = extract<15:8>(v4602)
  t423 = extract<63:56>(v4623)
  t424 = extract<55:48>(v4623)
  t425 = extract<47:40>(v4623)
  t426 = extract<39:32>(v4623)
  t427 = extract<31:24>(v4623)
  t428 = extract<23:16>(v4623)
  t429 = extract<15:8>(v4623)
  t430 = extract<63:56>(v4646)
  t431 = extract<55:48>(v4646)
  t432 = extract<47:40>(v4646)
  t433 = extract<39:32>(v4646)
  t434 = extract<31:24>(v4646)
  t435 = extract<23:16>(v4646)
  t436 = extract<15:8>(v4646)
  t437 = extract<63:56>(v4526)
  t438 = extract<55:48>(v4526)
  t439 = extract<47:40>(v4526)
  t440 = extract<39:32>(v4526)
  t441 = extract<31:24>(v4526)
  t442 = extract<23:16>(v4526)
  t443 = extract<15:8>(v4526)
  t444 = extract<63:56>(v4796)
  t445 = extract<55:48>(v4796)
  t446 = extract<47:40>(v4796)
  t447 = extract<39:32>(v4796)
  t448 = extract<31:24>(v4796)
  t449 = extract<23:16>(v4796)
  t450 = extract<15:8>(v4796)
  t451 = extract<63:56>(v4925)
  t452 = extract<55:48>(v4925)
  t453 = extract<47:40>(v4925)
  t454 = extract<39:32>(v4925)
  t455 = extract<31:24>(v4925)
  t456 = extract<23:16>(v4925)
  t457 = extract<15:8>(v4925)
  t458 = (v4888 - v4879)
  t459 = (extract<31:0>(v4974) + zext<?>(v4983))
  t460 = extract<63:56>(v5011)
  t461 = extract<55:48>(v5011)
  t462 = extract<47:40>(v5011)
  t463 = extract<39:32>(v5011)
  t464 = extract<31:24>(v5011)
  t465 = extract<23:16>(v5011)
  t466 = extract<15:8>(v5011)
  t467 = extract<63:56>(v5037)
  t468 = extract<55:48>(v5037)
  t469 = extract<47:40>(v5037)
  t470 = extract<39:32>(v5037)
  t471 = extract<31:24>(v5037)
  t472 = extract<23:16>(v5037)
  t473 = extract<15:8>(v5037)
  t474 = extract<63:56>(v5063)
  t475 = extract<55:48>(v5063)
  t476 = extract<47:40>(v5063)
  t477 = extract<39:32>(v5063)
  t478 = extract<31:24>(v5063)
  t479 = extract<23:16>(v5063)
  t480 = extract<15:8>(v5063)
  t481 = extract<63:56>(v5102)
  t482 = extract<55:48>(v5102)
  t483 = extract<47:40>(v5102)
  t484 = extract<39:32>(v5102)
  t485 = extract<31:24>(v5102)
  t486 = extract<23:16>(v5102)
  t487 = extract<15:8>(v5102)
  t488 = extract<63:56>(v5158)
  t489 = extract<55:48>(v5158)
  t490 = extract<47:40>(v5158)
  t491 = extract<39:32>(v5158)
  t492 = extract<31:24>(v5158)
  t493 = extract<23:16>(v5158)
  t494 = extract<15:8>(v5158)
  t495 = extract<31:0>(v6509)
  t496 = extract<31:0>(v6536)
  t497 = ((((v3191 == 1) ? 0x1 : 0x0) & ((v3319 == 1) ? 0x1 : 0x0)) & 0x1)
  t498 = zext<?>(v6564)
  t499 = (extract<31:0>(v6568) & v6565)
  t500 = extract<63:56>(v6776)
  t501 = extract<55:48>(v6776)
  t502 = extract<47:40>(v6776)
  t503 = extract<39:32>(v6776)
  t504 = extract<31:24>(v6776)
  t505 = extract<23:16>(v6776)
  t506 = extract<15:8>(v6776)
  t507 = extract<63:56>(v6903)
  t508 = extract<55:48>(v6903)
  t509 = extract<47:40>(v6903)
  t510 = extract<39:32>(v6903)
  t511 = extract<31:24>(v6903)
  t512 = extract<23:16>(v6903)
  t513 = extract<15:8>(v6903)
  t514 = extract<31:0>(v6937)
  t515 = extract<63:56>(v6997)
  t516 = extract<55:48>(v6997)
  t517 = extract<47:40>(v6997)
  t518 = extract<39:32>(v6997)
  t519 = extract<31:24>(v6997)
  t520 = extract<23:16>(v6997)
  t521 = extract<15:8>(v6997)
  t522 = extract<63:56>(v7022)
  t523 = extract<55:48>(v7022)
  t524 = extract<47:40>(v7022)
  t525 = extract<39:32>(v7022)
  t526 = extract<31:24>(v7022)
  t527 = extract<23:16>(v7022)
  t528 = extract<15:8>(v7022)
  t529 = extract<63:56>(v7041)
  t530 = extract<55:48>(v7041)
  t531 = extract<47:40>(v7041)
  t532 = extract<39:32>(v7041)
  t533 = extract<31:24>(v7041)
  t534 = extract<23:16>(v7041)
  t535 = extract<15:8>(v7041)
  t536 = extract<63:56>(v7146)
  t537 = extract<55:48>(v7146)
  t538 = extract<47:40>(v7146)
  t539 = extract<39:32>(v7146)
  t540 = extract<31:24>(v7146)
  t541 = extract<23:16>(v7146)
  t542 = extract<15:8>(v7146)
  t543 = (((v3191 == 0) ? 0x1 : 0x0) | (((v3319 == 0) ? 0x1 : 0x0) | v3435))
  t544 = zext<?>(v7360)
  t545 = extract<63:56>(v7420)
  t546 = extract<55:48>(v7420)
  t547 = extract<47:40>(v7420)
  t548 = extract<39:32>(v7420)
  t549 = extract<31:24>(v7420)
  t550 = extract<23:16>(v7420)
  t551 = extract<15:8>(v7420)
  t552 = extract<63:56>(v7455)
  t553 = extract<55:48>(v7455)
  t554 = extract<47:40>(v7455)
  t555 = extract<39:32>(v7455)
  t556 = extract<31:24>(v7455)
  t557 = extract<23:16>(v7455)
  t558 = extract<15:8>(v7455)
  t559 = extract<63:56>(v7564)
  t560 = extract<55:48>(v7564)
  t561 = extract<47:40>(v7564)
  t562 = extract<39:32>(v7564)
  t563 = extract<31:24>(v7564)
  t564 = extract<23:16>(v7564)
  t565 = extract<15:8>(v7564)
  t566 = extract<63:56>(v7554)
  t567 = extract<55:48>(v7554)
  t568 = extract<47:40>(v7554)
  t569 = extract<39:32>(v7554)
  t570 = extract<31:24>(v7554)
  t571 = extract<23:16>(v7554)
  t572 = extract<15:8>(v7554)
  t573 = extract<63:56>(v7641)
  t574 = extract<55:48>(v7641)
  t575 = extract<47:40>(v7641)
  t576 = extract<39:32>(v7641)
  t577 = extract<31:24>(v7641)
  t578 = extract<23:16>(v7641)
  t579 = extract<15:8>(v7641)
  t580 = extract<63:56>(v7687)
  t581 = extract<55:48>(v7687)
  t582 = extract<47:40>(v7687)
  t583 = extract<39:32>(v7687)
  t584 = extract<31:24>(v7687)
  t585 = extract<23:16>(v7687)
  t586 = extract<15:8>(v7687)
  t587 = extract<63:56>(v7744)
  t588 = extract<55:48>(v7744)
  t589 = extract<47:40>(v7744)
  t590 = extract<39:32>(v7744)
  t591 = extract<31:24>(v7744)
  t592 = extract<23:16>(v7744)
  t593 = extract<15:8>(v7744)
  t594 = extract<63:56>(v7900)
  t595 = extract<55:48>(v7900)
  t596 = extract<47:40>(v7900)
  t597 = extract<39:32>(v7900)
  t598 = extract<31:24>(v7900)
  t599 = extract<23:16>(v7900)
  t600 = extract<15:8>(v7900)
  t601 = extract<63:56>(v8035)
  t602 = extract<55:48>(v8035)
  t603 = extract<47:40>(v8035)
  t604 = extract<39:32>(v8035)
  t605 = extract<31:24>(v8035)
  t606 = extract<23:16>(v8035)
  t607 = extract<15:8>(v8035)
  t608 = extract<63:56>(v8080)
  t609 = extract<55:48>(v8080)
  t610 = extract<47:40>(v8080)
  t611 = extract<39:32>(v8080)
  t612 = extract<31:24>(v8080)
  t613 = extract<23:16>(v8080)
  t614 = extract<15:8>(v8080)
  t615 = extract<63:56>(v8145)
  t616 = extract<55:48>(v8145)
  t617 = extract<47:40>(v8145)
  t618 = extract<39:32>(v8145)
  t619 = extract<31:24>(v8145)
  t620 = extract<23:16>(v8145)
  t621 = extract<15:8>(v8145)
  t622 = extract<63:56>(v8312)
  t623 = extract<55:48>(v8312)
  t624 = extract<47:40>(v8312)
  t625 = extract<39:32>(v8312)
  t626 = extract<31:24>(v8312)
  t627 = extract<23:16>(v8312)
  t628 = extract<15:8>(v8312)
  t629 = extract<63:56>(v8454)
  t630 = extract<55:48>(v8454)
  t631 = extract<47:40>(v8454)
  t632 = extract<39:32>(v8454)
  t633 = extract<31:24>(v8454)
  t634 = extract<23:16>(v8454)
  t635 = extract<15:8>(v8454)
  t636 = extract<7:0>(v8643)
  t637 = (0x2 * extract<7:0>(v8643))
  t638 = (0x3 * extract<7:0>(v8643))
  t639 = (0x4 * extract<7:0>(v8643))
  t640 = (0x5 * extract<7:0>(v8643))
  t641 = (0x6 * extract<7:0>(v8643))
  t642 = (0x7 * extract<7:0>(v8643))
  t643 = (0x8 * extract<7:0>(v8643))
  t644 = (0x9 * extract<7:0>(v8643))
  t645 = (0xa * extract<7:0>(v8643))
  t646 = (0xb * extract<7:0>(v8643))
  t647 = (0xc * extract<7:0>(v8643))
  t648 = (0xd * extract<7:0>(v8643))
  t649 = (0xe * extract<7:0>(v8643))
  t650 = (0xf * extract<7:0>(v8643))
  t651 = (0x10 * extract<7:0>(v8643))
  t652 = (0x11 * extract<7:0>(v8643))
  t653 = (0x12 * extract<7:0>(v8643))
  t654 = (0x13 * extract<7:0>(v8643))
  t655 = (0x14 * extract<7:0>(v8643))
  t656 = (0x15 * extract<7:0>(v8643))
  t657 = (0x16 * extract<7:0>(v8643))
  t658 = (0x17 * extract<7:0>(v8643))
  t659 = (0x18 * extract<7:0>(v8643))
  t660 = (0x19 * extract<7:0>(v8643))
  t661 = (0x1a * extract<7:0>(v8643))
  t662 = (0x1b * extract<7:0>(v8643))
  t663 = (0x1c * extract<7:0>(v8643))
  t664 = (0x1d * extract<7:0>(v8643))
  t665 = (0x1e * extract<7:0>(v8643))
  t666 = (0x1f * extract<7:0>(v8643))
  t667 = (0x20 * extract<7:0>(v8643))
  t668 = (0x21 * extract<7:0>(v8643))
  t669 = (0x22 * extract<7:0>(v8643))
  t670 = (0x23 * extract<7:0>(v8643))
  t671 = (0x24 * extract<7:0>(v8643))
  t672 = (0x25 * extract<7:0>(v8643))
  t673 = (0x26 * extract<7:0>(v8643))
  t674 = (0x27 * extract<7:0>(v8643))
  t675 = (0x28 * extract<7:0>(v8643))
  t676 = (0x29 * extract<7:0>(v8643))
  t677 = (0x2a * extract<7:0>(v8643))
  t678 = (0x2b * extract<7:0>(v8643))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14005ea9c: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141ad3c0f: mov rbp, rsp
    rbp = v2770;

    // 0x141ad3c19: mov rsi, qword ptr [r12 + 0xa8]
    rsi = v2315;

    // 0x141ad3c28: mov r9, qword ptr [r12 + 0x198]
    r9 = v2731;

    // 0x141ad3c8a: imul rcx, rdx
    rcx = v2907;

    // 0x141ad3cd9: mov rax, qword ptr [r12 + 0x158]
    rax = v2059;

    // 0x141ad3ceb: mov rdi, rax
    rdi = v3027;

    // 0x141ad3cee: mov r8, rax
    r8 = v3027;

    // 0x141ad3cf1: xor rdi, rsi
    rdi = t1;

    // 0x141ad3cf4: imul rdi, rsi
    rdi = t2;

    // 0x141ad3cf8: mov rax, rdi
    rax = v3042;

    // 0x141ad3cfb: shr rax, 0x3c
    rax = t3;

    // 0x141ad3d08: mov rdx, rdi
    rdx = v3042;

    // 0x141ad3d0d: shr rdx, cl
    rdx = t4;

    // 0x141ad3d10: mov ecx, eax
    rcx = t5;

    // 0x141ad3d12: shr rdx, cl
    rdx = t6;

    // 0x141ad3d15: xor rdx, rdi
    rdx = t7;

    // 0x141ad3d18: imul rdx, rsi
    rdx = t8;

    // 0x141ad3d26: mov rdi, r8
    rdi = v3033;

    // 0x141ad3d29: mov r10, r8
    r10 = v3033;

    // 0x141ad3d2c: xor rdi, rsi
    rdi = t9;

    // 0x141ad3d2f: imul rdi, rsi
    rdi = t10;

    // 0x141ad3d33: mov rax, rdi
    rax = v3117;

    // 0x141ad3d36: shr rax, 0x3c
    rax = t11;

    // 0x141ad3d3a: mov r8, rdi
    r8 = v3117;

    // 0x141ad3d3f: shr r8, cl
    r8 = t12;

    // 0x141ad3d42: mov ecx, eax
    rcx = t13;

    // 0x141ad3d44: shr r8, cl
    r8 = t14;

    // 0x141ad3d47: xor r8, rdi
    r8 = t15;

    // 0x141ad3d4a: imul r8, rsi
    r8 = t16;

    // 0x141ad3d4e: xor r8, rdx
    r8 = t17;

    // 0x141ad3d62: setne cl
    rcx = t18;

    // 0x141ad3d6c: sete sil
    rsi = t19;

    // 0x141ad3d7d: mov rdi, r10
    rdi = v3108;

    // 0x141ad3d87: xor rdi, rsi
    rdi = t20;

    // 0x141ad3d8a: imul rdi, rsi
    rdi = t21;

    // 0x141ad3d8e: mov rax, rdi
    rax = v3237;

    // 0x141ad3d91: shr rax, 0x3c
    rax = t22;

    // 0x141ad3d95: mov r8, rdi
    r8 = v3237;

    // 0x141ad3da0: shr r8, cl
    r8 = t23;

    // 0x141ad3da3: mov ecx, eax
    rcx = t24;

    // 0x141ad3da5: shr r8, cl
    r8 = t25;

    // 0x141ad3da8: xor r8, rdi
    r8 = t26;

    // 0x141ad3dab: imul r8, rsi
    r8 = t27;

    // 0x141ad3daf: xor r8, rdx
    r8 = t28;

    // 0x141ad3dc8: setne cl
    rcx = t29;

    // 0x141ad3de0: mov rdi, r10
    rdi = v3108;

    // 0x141ad3de3: xor rdi, rsi
    rdi = t30;

    // 0x141ad3de6: imul rdi, rsi
    rdi = t31;

    // 0x141ad3dea: mov rax, rdi
    rax = v3349;

    // 0x141ad3ded: shr rax, 0x3c
    rax = t32;

    // 0x141ad3df1: mov r8, rdi
    r8 = v3349;

    // 0x141ad3df6: shr r8, cl
    r8 = t33;

    // 0x141ad3df9: mov ecx, eax
    rcx = t34;

    // 0x141ad3dfb: shr r8, cl
    r8 = t35;

    // 0x141ad3dfe: xor r8, rdi
    r8 = t36;

    // 0x141ad3e01: imul r8, rsi
    r8 = t37;

    // 0x141ad3e05: xor r8, rdx
    r8 = t38;

    // 0x141ad3e19: setne cl
    rcx = t39;

    // 0x141ad3e23: sete dl
    rdx = t40;

    // 0x141ad3e39: mov r8, rax
    r8 = v3451;

    // 0x141ad3e3c: mov r10, rax
    r10 = v3451;

    // 0x141ad3e46: mov rax, r8
    rax = v3466;

    // 0x141ad3e56: mov rsi, r8
    rsi = v3466;

    // 0x141ad3e74: mov r8, r10
    r8 = v3457;

    // 0x141ad3e7e: mov rax, r8
    rax = v3538;

    // 0x141ad3e85: mov r14, r8
    r14 = v3538;

    // 0x141ad3ea4: mov r8, r9
    r8 = v2805;

    // 0x141ad3eb6: mov r15, r14
    r15 = v3578;

    // 0x141ad3edf: mov r9, r10
    r9 = v3457;

    // 0x141ad3ee9: mov rdi, r10
    rdi = v3457;

    // 0x141ad3ef3: mov rax, rdi
    rax = v3678;

    // 0x141ad3efa: mov r10, rdi
    r10 = v3678;

    // 0x141ad3f17: mov r13, r15
    r13 = v3626;

    // 0x141ad3f42: mov r11, r9
    r11 = v3656;

    // 0x141ad3f4c: mov rax, r11
    rax = v3786;

    // 0x141ad3f53: mov r15, r11
    r15 = v3786;

    // 0x141ad3f88: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x141ad3fa1: mov r15, rax
    r15 = v3880;

    // 0x141ad3fa4: mov rbx, rax
    rbx = v3880;

    // 0x141ad3fa7: xor r15, r12
    r15 = t41;

    // 0x141ad3faa: imul r15, r12
    r15 = t42;

    // 0x141ad3fae: mov rax, r15
    rax = v3906;

    // 0x141ad3fb1: shr rax, 0x3c
    rax = t43;

    // 0x141ad3fb5: mov r10, r8
    r10 = v3597;

    // 0x141ad3fc1: mov rdi, r15
    rdi = v3906;

    // 0x141ad3fc6: shr rdi, cl
    rdi = t44;

    // 0x141ad3fc9: mov ecx, eax
    rcx = t45;

    // 0x141ad3fcb: shr rdi, cl
    rdi = t46;

    // 0x141ad3fce: xor rdi, r15
    rdi = t47;

    // 0x141ad3fdb: mov rax, rbx
    rax = v3897;

    // 0x141ad3fde: xor rax, r13
    rax = t48;

    // 0x141ad3fe1: imul rax, r13
    rax = t49;

    // 0x141ad3fe5: mov r9, rax
    r9 = v3977;

    // 0x141ad3fe8: shr r9, 0x3c
    r9 = t50;

    // 0x141ad3fec: mov r15, rax
    r15 = v3977;

    // 0x141ad3ff1: shr r15, cl
    r15 = t51;

    // 0x141ad3ff4: mov ecx, r9d
    rcx = t52;

    // 0x141ad3ff7: shr r15, cl
    r15 = t53;

    // 0x141ad3ffa: imul rdi, r12
    rdi = t54;

    // 0x141ad3ffe: xor r15, rax
    r15 = t55;

    // 0x141ad4001: imul r15, r13
    r15 = t56;

    // 0x141ad4005: xor r15, rdi
    r15 = t57;

    // 0x141ad4019: mov r12, rbx
    r12 = v3897;

    // 0x141ad401c: xor r12, r9
    r12 = t58;

    // 0x141ad401f: imul r12, r9
    r12 = t59;

    // 0x141ad4023: mov rax, r12
    rax = v4055;

    // 0x141ad4026: shr rax, 0x3c
    rax = t60;

    // 0x141ad402a: mov r13, r12
    r13 = v4055;

    // 0x141ad4032: shr r13, cl
    r13 = t61;

    // 0x141ad4035: mov ecx, eax
    rcx = t62;

    // 0x141ad4037: shr r13, cl
    r13 = t63;

    // 0x141ad4044: xor rax, r15
    rax = t64;

    // 0x141ad4047: xor r13, r12
    r13 = t65;

    // 0x141ad404a: imul r13, r9
    r13 = t66;

    // 0x141ad404e: mov r8, rdi
    r8 = v4011;

    // 0x141ad4058: xor r13, rdi
    r13 = t67;

    // 0x141ad4065: xor rcx, r13
    rcx = t68;

    // 0x141ad4076: mov r9, qword ptr [rbp - 0x50]
    r9 = v2963;

    // 0x141ad407d: or rcx, rax
    rcx = t69;

    // 0x141ad4080: sete r14b
    r14 = t70;

    // 0x141ad408e: mov r15, rbx
    r15 = v3897;

    // 0x141ad4091: xor r15, rdi
    r15 = t71;

    // 0x141ad4094: imul r15, rdi
    r15 = t72;

    // 0x141ad4098: mov rax, r15
    rax = v4193;

    // 0x141ad409b: shr rax, 0x3c
    rax = t73;

    // 0x141ad409f: mov r13, r15
    r13 = v4193;

    // 0x141ad40a4: shr r13, cl
    r13 = t74;

    // 0x141ad40a7: mov ecx, eax
    rcx = t75;

    // 0x141ad40a9: shr r13, cl
    r13 = t76;

    // 0x141ad40ac: xor r13, r15
    r13 = t77;

    // 0x141ad40af: imul r13, rdi
    r13 = t78;

    // 0x141ad40b3: and r14b, r9b
    r14 = t79;

    // 0x141ad40b6: mov rdx, r9
    rdx = v4164;

    // 0x141ad40b9: xor r13, r8
    r13 = t80;

    // 0x141ad40ce: sete cl
    rcx = t81;

    // 0x141ad40d1: movzx eax, r14b
    rax = t82;

    // 0x141ad40d5: and ecx, eax
    rcx = t83;

    // 0x141ad40d7: mov r9, rcx
    r9 = v4273;

    // 0x141ad40da: mov r15, qword ptr [rbp - 0x40]
    r15 = v2833;

    // 0x141ad40e1: mov bl, byte ptr [rbp - 0x30]
    rbx = t84;

    // 0x141ad40f8: or rcx, rax
    rcx = v4317;

    // 0x141ad4117: mov rcx, qword ptr [rbp - 0x58]
    rcx = v3438;

    // 0x141ad411b: and cl, byte ptr [rbp - 0x60]
    rcx = t85;

    // 0x141ad411e: and cl, byte ptr [rbp - 0x10]
    rcx = t86;

    // 0x141ad4121: movzx ecx, cl
    rcx = t87;

    // 0x141ad4124: and ecx, dword ptr [rbp - 0x68]
    rcx = t88;

    // 0x141ad4127: or rsi, rcx
    rsi = v4395;

    // 0x141ad412a: or rax, r9
    rax = t89;

    // 0x141ad412d: mov r13, r9
    r13 = v4280;

    // 0x141ad4137: or rsi, rax
    rsi = t90;

    // 0x141ad4144: mov rax, rsi
    rax = v4429;

    // 0x141ad4147: mul rcx
    rax = t91;
    rdx = t92;

    // 0x141ad414a: mov r11, rax
    r11 = v4440;

    // 0x141ad414d: mov rcx, rdx
    rcx = v4441;

    // 0x141ad415a: imul rax, rsi
    rax = t93;

    // 0x141ad415e: add rcx, rax
    rcx = t94;

    // 0x141ad416b: imul r8, rsi
    r8 = t95;

    // 0x141ad4179: mov rax, rsi
    rax = v4429;

    // 0x141ad417c: mul rdx
    rax = t96;
    rdx = t97;

    // 0x141ad417f: mov r14, rax
    r14 = v4473;

    // 0x141ad4182: mov r9, rdx
    r9 = v4474;

    // 0x141ad4185: add r9, r8
    r9 = t98;

    // 0x141ad4192: imul r8, rsi
    r8 = t99;

    // 0x141ad41a0: mov rax, rsi
    rax = v4429;

    // 0x141ad41a3: mul rdx
    rax = t100;
    rdx = t101;

    // 0x141ad41a6: add rdx, r8
    rdx = t102;

    // 0x141ad41b4: or r13, rsi
    r13 = t103;

    // 0x141ad41c1: add rax, rsi
    rax = t104;

    // 0x141ad41c4: mov r8, rax
    r8 = v4535;

    // 0x141ad41d8: adc rax, rdx
    rax = t105;

    // 0x141ad41ec: add rax, r14
    rax = t106;

    // 0x141ad41ef: mov r14, rax
    r14 = v4579;

    // 0x141ad4203: adc rax, r9
    rax = t107;

    // 0x141ad4217: add rax, r11
    rax = t108;

    // 0x141ad421a: mov rdx, rax
    rdx = v4623;

    // 0x141ad422e: adc rax, rcx
    rax = t109;

    // 0x141ad4238: mov rcx, qword ptr [rbp - 0x80]
    rcx = v3755;

    // 0x141ad4240: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v2673;

    // 0x141ad4256: mov rdx, qword ptr [rbp - 0x20]
    rdx = v2993;

    // 0x141ad425a: or bl, dl
    rbx = t84;

    // 0x141ad426e: or rax, r13
    rax = v4526;

    // 0x141ad427b: imul rcx, rax
    rcx = t110;

    // 0x141ad4289: add rdx, rcx
    rdx = t111;

    // 0x141ad428c: mov r9, rdx
    r9 = v4753;

    // 0x141ad4299: imul rcx, rax
    rcx = t112;

    // 0x141ad42a7: add rax, rcx
    rax = t113;

    // 0x141ad42aa: mov r10, rax
    r10 = v4771;

    // 0x141ad42b5: mov rax, r13
    rax = v4526;

    // 0x141ad42b8: or rax, rcx
    rax = t114;

    // 0x141ad42bb: mov rcx, rax
    rcx = v4796;

    // 0x141ad42c2: mov rax, qword ptr [rbp - 0x108]
    rax = v3425;

    // 0x141ad42c9: or rax, r15
    rax = v4816;

    // 0x141ad42cc: or rax, qword ptr [rbp - 0x110]
    rax = t115;

    // 0x141ad42d3: or rax, qword ptr [rbp - 0x90]
    rax = t116;

    // 0x141ad42da: or rax, qword ptr [rbp - 0x38]
    rax = v4832;

    // 0x141ad42de: or rax, rcx
    rax = t117;

    // 0x141ad42eb: imul rcx, rax
    rcx = t118;

    // 0x141ad42f9: add rax, rcx
    rax = t119;

    // 0x141ad42fc: mov r11, rax
    r11 = v4861;

    // 0x141ad42ff: mov rdx, rsi
    rdx = v4674;

    // 0x141ad4302: mov rdi, qword ptr [rsi + 0x30]
    rdi = v2050;

    // 0x141ad4310: mov rsi, rdi
    rsi = v4873;

    // 0x141ad4313: and rsi, rcx
    rsi = t120;

    // 0x141ad4316: lea rax, [rdi + 0x1c]
    rax = t121;

    // 0x141ad431a: and rax, rcx
    rax = t122;

    // 0x141ad433b: imul r11, qword ptr [rdx + 0x150]
    r11 = t123;

    // 0x141ad436e: shr rdi, 0x29
    rdi = t124;

    // 0x141ad4375: adc edi, 0
    rdi = t125;

    // 0x141ad4378: mov rcx, qword ptr [rdx]
    rcx = v2710;

    // 0x141ad437f: mov rcx, qword ptr [rdx + 8]
    rcx = v2048;

    // 0x141ad4395: mov rcx, qword ptr [rdx + 0x50]
    rcx = v2054;

    // 0x141ad43a0: mov rcx, qword ptr [rdx + 0xc0]
    rcx = v2390;

    // 0x141ad43ae: mov rcx, qword ptr [rdx + 0xe8]
    rcx = v2051;

    // 0x141ad43bc: mov rcx, qword ptr [rdx + 0xf0]
    rcx = v2406;

    // 0x141ad43d5: mov rcx, qword ptr [rdx + 0x170]
    rcx = v2049;

    // 0x141ad43fb: mov rdx, qword ptr [rbp - 0x28]
    rdx = v2927;

    // 0x141ad4402: shl rdi, 0x29
    rdi = t126;

    // 0x141ad4406: or rdi, rax
    rdi = t127;

    // 0x141ad4410: sub r15, rdi
    r15 = t128;

    // 0x141ad4413: imul r15, qword ptr [rbp - 0x10]
    r15 = v5150;

    // 0x141ad44f6: mov rax, qword ptr [rbp - 0x118]
    rax = v5158;

    // 0x141ad450a: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v3919;

    // 0x141ad4514: mov rcx, qword ptr [rbp - 0x98]
    rcx = v2878;

    // 0x141ad452b: mov rcx, qword ptr [rbp - 0x20]
    rcx = v2993;

    // 0x141ad452f: mov r9, qword ptr [rbp - 0x50]
    r9 = v2963;

    // 0x141ad4533: or rcx, r9
    rcx = v5600;

    // 0x141ad4536: imul rcx, rax
    rcx = v5590;

    // 0x141ad453a: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v2792;

    // 0x141ad4554: mov rcx, rdx
    rcx = v5613;

    // 0x141ad4571: imul r8, r9
    r8 = v5662;

    // 0x141ad4575: mov rdi, qword ptr [rbp - 0x18]
    rdi = v5076;

    // 0x141ad4579: mov rcx, rdi
    rcx = v5674;

    // 0x141ad458a: mov rax, rcx
    rax = v5678;

    // 0x141ad4590: mov r11, rax
    r11 = v5689;

    // 0x141ad45a8: mov rdi, rax
    rdi = v5702;

    // 0x141ad45af: sub rdi, rax
    rdi = v5711;

    // 0x141ad45bf: add rdx, rdi
    rdx = v5718;

    // 0x141ad45c2: add rax, r11
    rax = v5694;

    // 0x141ad45f0: mov r11, rax
    r11 = v5741;

    // 0x141ad45f7: mov r9, rax
    r9 = v5741;

    // 0x141ad469f: or rdx, rax
    rdx = v6046;

    // 0x141ad46bb: mov rbx, qword ptr [rbp - 0x28]
    rbx = v5173;

    // 0x141ad46bf: mov rdi, rbx
    rdi = v6103;

    // 0x141ad46c2: xor rdi, r8
    rdi = v6101;

    // 0x141ad46c9: mov rdx, rdi
    rdx = v6114;

    // 0x141ad46d0: mov r14, qword ptr [rbp - 0xc8]
    r14 = v3919;

    // 0x141ad46de: mov rsi, rdi
    rsi = v6114;

    // 0x141ad46f8: mov r10, rbx
    r10 = v6103;

    // 0x141ad46fb: xor r10, rdi
    r10 = v6173;

    // 0x141ad4702: mov rdx, r10
    rdx = v6184;

    // 0x141ad4709: mov r9, r10
    r9 = v6184;

    // 0x141ad472e: mov r11, rbx
    r11 = v6103;

    // 0x141ad4731: xor r11, r10
    r11 = v6239;

    // 0x141ad4738: mov rdx, r11
    rdx = v6250;

    // 0x141ad473f: mov rdi, r11
    rdi = v6250;

    // 0x141ad4749: shr rdi, cl
    rdi = v6267;

    // 0x141ad476d: mov r10, rbx
    r10 = v6103;

    // 0x141ad4770: xor r10, r9
    r10 = v6311;

    // 0x141ad4777: mov rdx, r10
    rdx = v6322;

    // 0x141ad477e: mov r11, r10
    r11 = v6322;

    // 0x141ad47c2: mov rcx, rbx
    rcx = v6103;

    // 0x141ad47c5: xor rcx, r9
    rcx = v6407;

    // 0x141ad47cc: mov rdx, rcx
    rdx = v6418;

    // 0x141ad47d3: mov r10, rcx
    r10 = v6418;

    // 0x141ad47d6: mov r11, rcx
    r11 = v6418;

    // 0x141ad4804: mov eax, dword ptr [rbp - 0x68]
    rax = t129;

    // 0x141ad4807: and al, byte ptr [rbp - 0x60]
    rax = t130;

    // 0x141ad480a: mov r9, qword ptr [rbp - 0x10]
    r9 = v2863;

    // 0x141ad480e: and al, r9b
    rax = t131;

    // 0x141ad4811: mov r10d, eax
    r10 = t132;

    // 0x141ad481e: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v3108;

    // 0x141ad4825: xor rdi, rsi
    rdi = t133;

    // 0x141ad4828: imul rdi, rsi
    rdi = t134;

    // 0x141ad482c: mov rax, rdi
    rax = v6530;

    // 0x141ad482f: shr rax, 0x3c
    rax = t135;

    // 0x141ad4833: mov rbx, rdi
    rbx = v6530;

    // 0x141ad483c: shr rbx, cl
    rbx = t136;

    // 0x141ad483f: mov ecx, eax
    rcx = t137;

    // 0x141ad4841: shr rbx, cl
    rbx = t138;

    // 0x141ad4844: movzx eax, r10b
    rax = t139;

    // 0x141ad4848: mov r11, qword ptr [rbp - 0x58]
    r11 = v3438;

    // 0x141ad484c: and r11d, eax
    r11 = t140;

    // 0x141ad484f: xor rbx, rdi
    rbx = t141;

    // 0x141ad4852: imul rbx, rsi
    rbx = t142;

    // 0x141ad4856: xor rbx, qword ptr [rbp - 0xa8]
    rbx = t143;

    // 0x141ad4871: sub rsi, r8
    rsi = v6609;

    // 0x141ad4877: imul rsi, rax
    rsi = v6611;

    // 0x141ad4882: add rsi, r8
    rsi = v6621;

    // 0x141ad488f: imul r15, rax
    r15 = v6644;

    // 0x141ad48a0: add rdx, rbx
    rdx = t144;

    // 0x141ad48a3: sub rbx, rsi
    rbx = t145;

    // 0x141ad48b0: add rdi, rbx
    rdi = t146;

    // 0x141ad48be: or rbx, qword ptr [rbp - 0x40]
    rbx = v2833;

    // 0x141ad48c6: mov rax, rbx
    rax = v6711;

    // 0x141ad48c9: or rax, r11
    rax = v6571;

    // 0x141ad48cc: mov rbx, qword ptr [rbp - 0x38]
    rbx = v4144;

    // 0x141ad48d0: or rax, rbx
    rax = v6731;

    // 0x141ad48d3: or rax, qword ptr [rbp - 0x78]
    rax = t147;

    // 0x141ad48e1: imul rcx, rax
    rcx = t148;

    // 0x141ad48ef: add rax, rcx
    rax = t149;

    // 0x141ad48f2: imul rdi, r11
    rdi = t150;

    // 0x141ad48f6: mov r8, qword ptr [rbp - 0xb8]
    r8 = v3457;

    // 0x141ad48fd: imul rax, r8
    rax = t151;

    // 0x141ad4919: mov rax, r8
    rax = v6800;

    // 0x141ad4920: mov r10, r8
    r10 = v6800;

    // 0x141ad4923: mov cl, byte ptr [rbp - 0xc0]
    rcx = t152;

    // 0x141ad4931: add rdi, rsi
    rdi = t153;

    // 0x141ad494c: sub rsi, rdi
    rsi = t154;

    // 0x141ad494f: imul rsi, qword ptr [rbp - 0x48]
    rsi = v6861;

    // 0x141ad4954: sub r10, rdi
    r10 = t155;

    // 0x141ad4957: sub r10, rsi
    r10 = t156;

    // 0x141ad4964: add r8, r10
    r8 = t157;

    // 0x141ad4971: mov r9, qword ptr [rbp - 0x180]
    r9 = v3897;

    // 0x141ad4978: add rax, r9
    rax = t158;

    // 0x141ad4989: xor r9, r10
    r9 = t159;

    // 0x141ad498c: imul r9, r10
    r9 = t160;

    // 0x141ad4990: mov rax, r9
    rax = v6931;

    // 0x141ad4993: shr rax, 0x3c
    rax = t161;

    // 0x141ad4997: mov r14, r9
    r14 = v6931;

    // 0x141ad499d: shr r14, cl
    r14 = t162;

    // 0x141ad49a0: mov ecx, eax
    rcx = t163;

    // 0x141ad49a2: shr r14, cl
    r14 = t164;

    // 0x141ad49a5: xor r14, r9
    r14 = t165;

    // 0x141ad49a8: imul r14, r10
    r14 = t166;

    // 0x141ad49ac: xor r14, qword ptr [rbp - 0x170]
    r14 = t167;

    // 0x141ad49b7: lea rax, [rsi + r8]
    rax = v6869;

    // 0x141ad49bb: add rax, rdi
    rax = t168;

    // 0x141ad49be: imul rdx, r11
    rdx = t169;

    // 0x141ad49c6: sub r15, rdx
    r15 = t170;

    // 0x141ad49d3: add rcx, r15
    rcx = t171;

    // 0x141ad49da: add r15, r14
    r15 = t172;

    // 0x141ad49e1: sub r14, rdi
    r14 = t173;

    // 0x141ad49e4: sub r14, rsi
    r14 = t174;

    // 0x141ad49e7: sub r14, r8
    r14 = v7068;

    // 0x141ad49f4: sub rcx, rax
    rcx = t175;

    // 0x141ad49f7: imul rcx, qword ptr [rbp - 0x88]
    rcx = v7086;

    // 0x141ad49ff: sub r14, rcx
    r14 = t176;

    // 0x141ad4a0c: add rsi, r14
    rsi = t177;

    // 0x141ad4a0f: add rax, qword ptr [rbp - 0x80]
    rax = t178;

    // 0x141ad4a13: add rax, rcx
    rax = t179;

    // 0x141ad4a20: add rcx, rax
    rcx = t180;

    // 0x141ad4a23: imul rsi, qword ptr [rbp - 0x100]
    rsi = t181;

    // 0x141ad4a2b: add rcx, rsi
    rcx = t182;

    // 0x141ad4a55: mov r10, r12
    r10 = v6490;

    // 0x141ad4a58: mov rax, qword ptr [rbp - 0x18]
    rax = v5076;

    // 0x141ad4a87: add r13, rax
    r13 = v7217;

    // 0x141ad4a8a: mov r14, rax
    r14 = v7217;

    // 0x141ad4a8d: mov r12, qword ptr [rbp - 0xa0]
    r12 = v6619;

    // 0x141ad4a98: or r10, r12
    r10 = v7231;

    // 0x141ad4aa5: imul rax, r12
    rax = v7244;

    // 0x141ad4aba: add r9, r15
    r9 = v7261;

    // 0x141ad4abd: imul r9, r12
    r9 = v7263;

    // 0x141ad4ac1: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v5011;

    // 0x141ad4ac8: imul r12, rsi
    r12 = v7275;

    // 0x141ad4ad6: imul rax, r12
    rax = t183;

    // 0x141ad4ae4: imul rcx, r12
    rcx = t184;

    // 0x141ad4ae8: add rax, rsi
    rax = t185;

    // 0x141ad4af5: imul rdx, rsi
    rdx = t186;

    // 0x141ad4af9: add rdx, rcx
    rdx = t187;

    // 0x141ad4afc: imul rdx, r11
    rdx = t188;

    // 0x141ad4b00: add rax, rdx
    rax = t189;

    // 0x141ad4b03: sub rcx, rdx
    rcx = t190;

    // 0x141ad4b06: mov rsi, qword ptr [rbp - 0x110]
    rsi = v3321;

    // 0x141ad4b0d: or sil, byte ptr [rbp - 0x108]
    rsi = t191;

    // 0x141ad4b14: mov rdx, qword ptr [rbp - 0x90]
    rdx = v3193;

    // 0x141ad4b1b: or dl, byte ptr [rbp - 0x40]
    rdx = t18;

    // 0x141ad4b1e: or dl, sil
    rdx = t192;

    // 0x141ad4b21: movzx edx, dl
    rdx = t193;

    // 0x141ad4b24: mov rsi, qword ptr [rbp - 0x10]
    rsi = v6711;

    // 0x141ad4b2a: mov rbx, qword ptr [rbp - 0x38]
    rbx = v4144;

    // 0x141ad4b2e: mov r8, qword ptr [rbp - 0x20]
    r8 = v6688;

    // 0x141ad4b32: or r8, rbx
    r8 = v7373;

    // 0x141ad4b35: or rsi, rbx
    rsi = v7373;

    // 0x141ad4b4c: imul rdx, r11
    rdx = t194;

    // 0x141ad4b54: sub r15, rdx
    r15 = t195;

    // 0x141ad4b61: add rsi, r15
    rsi = t196;

    // 0x141ad4b64: mov rdx, qword ptr [rbp - 0x48]
    rdx = v4781;

    // 0x141ad4b68: imul rsi, rdx
    rsi = v7445;

    // 0x141ad4b70: sub r15, rsi
    r15 = t197;

    // 0x141ad4b7d: add rsi, r15
    rsi = t198;

    // 0x141ad4b8b: or rbx, rdx
    rbx = v7453;

    // 0x141ad4b8e: mov rdx, rcx
    rdx = v7327;

    // 0x141ad4b91: imul rdx, rbx
    rdx = v7510;

    // 0x141ad4b95: add rax, rdx
    rax = t199;

    // 0x141ad4b98: add rdx, qword ptr [rbp - 0xe8]
    rdx = t200;

    // 0x141ad4b9f: add rcx, qword ptr [rbp - 0xd0]
    rcx = t201;

    // 0x141ad4ba6: sub rcx, rdx
    rcx = t202;

    // 0x141ad4ba9: mov rsi, qword ptr [rbp - 0x70]
    rsi = v4526;

    // 0x141ad4bad: imul rcx, rsi
    rcx = t203;

    // 0x141ad4bb1: add rcx, rax
    rcx = t204;

    // 0x141ad4bb4: mov r12, qword ptr [rbp - 0xf0]
    r12 = v2673;

    // 0x141ad4bbb: mov rax, qword ptr [rbp - 0x30]
    rax = v7146;

    // 0x141ad4bc8: mov rcx, qword ptr [rbp - 0x168]
    rcx = v4646;

    // 0x141ad4bcf: mov rdx, qword ptr [rbp - 0x120]
    rdx = v5024;

    // 0x141ad4bda: mov rax, qword ptr [rbp - 0x140]
    rax = v4623;

    // 0x141ad4be4: add rdx, rcx
    rdx = v7592;

    // 0x141ad4be7: add rdx, qword ptr [rbp - 0x160]
    rdx = v4678;

    // 0x141ad4bf8: mov rax, qword ptr [rbp - 0xa8]
    rax = v6776;

    // 0x141ad4c0e: mov rdx, qword ptr [rbp - 0x98]
    rdx = v6022;

    // 0x141ad4c27: add rcx, qword ptr [rbp - 0x128]
    rcx = v5037;

    // 0x141ad4c2e: or r8, rsi
    r8 = v7548;

    // 0x141ad4c31: imul rcx, r8
    rcx = t205;

    // 0x141ad4c35: add rcx, rax
    rcx = v7683;

    // 0x141ad4c47: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v2792;

    // 0x141ad4c60: mov rsi, qword ptr [rbp - 0x28]
    rsi = v6903;

    // 0x141ad4c64: add rsi, rcx
    rsi = t206;

    // 0x141ad4c67: imul rsi, r8
    rsi = t207;

    // 0x141ad4c78: add rcx, rsi
    rcx = t208;

    // 0x141ad4c92: sub r14, r13
    r14 = v7229;

    // 0x141ad4c99: add rdi, r14
    rdi = v7769;

    // 0x141ad4c9c: mov rsi, r11
    rsi = v6571;

    // 0x141ad4ca3: mov rax, qword ptr [rbp - 0xf8]
    rax = v5102;

    // 0x141ad4caa: imul r10, rax
    r10 = v7802;

    // 0x141ad4cb8: imul r8, rax
    r8 = t209;

    // 0x141ad4cc6: mov r11, r10
    r11 = v7804;

    // 0x141ad4cc9: imul r10, rax
    r10 = t210;

    // 0x141ad4ccd: add r8, r10
    r8 = t211;

    // 0x141ad4cd0: imul r8, rsi
    r8 = t212;

    // 0x141ad4cd4: mov rax, qword ptr [rbp - 0x130]
    rax = v5063;

    // 0x141ad4cdb: imul rsi, rax
    rsi = t213;

    // 0x141ad4ce9: imul rdx, rsi
    rdx = t214;

    // 0x141ad4ced: add rdx, rax
    rdx = t215;

    // 0x141ad4cfa: imul rcx, rax
    rcx = t216;

    // 0x141ad4d08: imul rax, rsi
    rax = t217;

    // 0x141ad4d0c: add rcx, rax
    rcx = t218;

    // 0x141ad4d0f: imul rcx, rbx
    rcx = v7866;

    // 0x141ad4d13: add rdx, rcx
    rdx = t219;

    // 0x141ad4d16: sub rax, rcx
    rax = t220;

    // 0x141ad4d19: mov r14, qword ptr [rbp - 0x70]
    r14 = v4526;

    // 0x141ad4d1d: imul rax, r14
    rax = t221;

    // 0x141ad4d21: add rax, rdx
    rax = t222;

    // 0x141ad4d48: mov rdx, qword ptr [rbp - 0x18]
    rdx = v5076;

    // 0x141ad4d50: add rax, rcx
    rax = v7929;

    // 0x141ad4d53: add rax, r13
    rax = v7233;

    // 0x141ad4d72: add rdx, qword ptr [rbp - 0x50]
    rdx = v6070;

    // 0x141ad4d76: mov rsi, qword ptr [rbp - 0x38]
    rsi = v7769;

    // 0x141ad4d7a: add rcx, rsi
    rcx = v7969;

    // 0x141ad4d7d: add rdx, rsi
    rdx = v7961;

    // 0x141ad4d80: add rax, rdi
    rax = v7798;

    // 0x141ad4d83: sub rcx, rdi
    rcx = v7971;

    // 0x141ad4d86: sub rdx, rdi
    rdx = v7979;

    // 0x141ad4d8d: add rax, rcx
    rax = v8011;

    // 0x141ad4d90: sub rdx, rcx
    rdx = v8003;

    // 0x141ad4d93: imul rdx, r14
    rdx = t223;

    // 0x141ad4d97: add rdx, rax
    rdx = v8031;

    // 0x141ad4da2: mov rax, qword ptr [rbp - 0x158]
    rax = v4895;

    // 0x141ad4db1: mov rax, qword ptr [rbp - 0x150]
    rax = v4910;

    // 0x141ad4dc0: mov rax, qword ptr [rbp - 0x148]
    rax = v4925;

    // 0x141ad4de0: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v3108;

    // 0x141ad4de7: sub rdx, rax
    rdx = t224;

    // 0x141ad4df4: add rcx, rdx
    rcx = t225;

    // 0x141ad4df7: mov rdx, qword ptr [rbp - 0x10]
    rdx = v7384;

    // 0x141ad4dfb: or rdx, qword ptr [rbp - 0x78]
    rdx = v4796;

    // 0x141ad4dff: imul rdx, rcx
    rdx = t226;

    // 0x141ad4e10: add rcx, rdx
    rcx = t227;

    // 0x141ad4e1b: mov rax, qword ptr [rbp - 0x178]
    rax = v4579;

    // 0x141ad4e22: mov rdi, qword ptr [rbp - 0x138]
    rdi = v5089;

    // 0x141ad4e2c: mov rcx, qword ptr [rbp - 0x1b0]
    rcx = v4602;

    // 0x141ad4e37: add rdx, rcx
    rdx = v8175;

    // 0x141ad4e3a: add rdx, qword ptr [rbp - 0x188]
    rdx = v4942;

    // 0x141ad4e5e: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v5102;

    // 0x141ad4e65: imul rax, rdx
    rax = t228;

    // 0x141ad4e73: imul r11, rcx
    r11 = t229;

    // 0x141ad4e77: add r11, rax
    r11 = t230;

    // 0x141ad4e7a: add r11, r8
    r11 = t231;

    // 0x141ad4e7d: sub r10, r8
    r10 = t232;

    // 0x141ad4e8a: imul rax, rdx
    rax = t233;

    // 0x141ad4e8e: add rax, r10
    rax = t234;

    // 0x141ad4e91: imul rax, rbx
    rax = v8268;

    // 0x141ad4e95: imul rdx, rcx
    rdx = t235;

    // 0x141ad4e99: add rdx, r10
    rdx = t236;

    // 0x141ad4e9c: add r11, rax
    r11 = t237;

    // 0x141ad4e9f: sub rdx, rax
    rdx = t238;

    // 0x141ad4ea2: imul rdx, r14
    rdx = t239;

    // 0x141ad4ea6: add rdx, r11
    rdx = t240;

    // 0x141ad4eb1: mov rax, qword ptr [rbp - 0x198]
    rax = v4535;

    // 0x141ad4eb8: mov rdi, qword ptr [rbp - 0x190]
    rdi = v5115;

    // 0x141ad4ec2: mov rcx, qword ptr [rbp - 0x1b8]
    rcx = v4558;

    // 0x141ad4ecd: add rdx, rcx
    rdx = v8342;

    // 0x141ad4ed0: add rdx, qword ptr [rbp - 0x1a0]
    rdx = v4959;

    // 0x141ad4ee7: mov rax, qword ptr [rbp - 0x60]
    rax = v7022;

    // 0x141ad4eeb: imul rax, qword ptr [rbp - 0x48]
    rax = v8384;

    // 0x141ad4ef0: mov rdx, qword ptr [rbp - 0x58]
    rdx = v7041;

    // 0x141ad4ef4: sub rdx, rax
    rdx = t241;

    // 0x141ad4ef7: mov rcx, rax
    rcx = v8386;

    // 0x141ad4f04: add rax, rdx
    rax = t242;

    // 0x141ad4f07: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v7246;

    // 0x141ad4f12: add rdx, qword ptr [rbp - 0x68]
    rdx = t243;

    // 0x141ad4f16: add rdx, rcx
    rdx = t244;

    // 0x141ad4f23: add rcx, rdx
    rcx = t245;

    // 0x141ad4f26: mov rdx, qword ptr [rbp - 0x100]
    rdx = v4280;

    // 0x141ad4f2d: imul rax, rdx
    rax = t246;

    // 0x141ad4f31: add rcx, rax
    rcx = t247;

    // 0x141ad4f3c: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v7167;

    // 0x141ad4f43: add rcx, qword ptr [rbp - 0x1a8]
    rcx = v5050;

    // 0x141ad4f4a: mov rdi, qword ptr [rbp - 0x90]
    rdi = v7488;

    // 0x141ad4f51: sub r15, rdi
    r15 = v7470;

    // 0x141ad4f5e: add rax, r15
    rax = t248;

    // 0x141ad4f61: imul rax, qword ptr [rbp - 0x88]
    rax = v8495;

    // 0x141ad4f69: sub r15, rax
    r15 = t249;

    // 0x141ad4f6c: imul r15, rdx
    r15 = t250;

    // 0x141ad4f73: add r9, qword ptr [rbp - 0x20]
    r9 = t251;

    // 0x141ad4f77: add r9, qword ptr [rbp - 0x40]
    r9 = t252;

    // 0x141ad4f7b: add r9, rdi
    r9 = v8535;

    // 0x141ad4f7e: add r9, rax
    r9 = t253;

    // 0x141ad4f81: add r9, r15
    r9 = t254;

    // 0x141ad4f8e: add rax, r9
    rax = t255;

    // 0x141ad4f91: add rax, qword ptr [rbp - 0x30]
    rax = t256;

    // 0x141ad4f9c: pop rbp
    rbp = v2057;

    // 0x1404348f0: mov rsp, r12
    rsp = v7562;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7554;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v2050;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v7641;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7687;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v7744;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v7900;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8035;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = v8054;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v8067;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v8080;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v8145;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8312;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140434900: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t257;
    *(uint8_t*)0x7fff001fee4e = t258;
    *(uint8_t*)0x7fff001fee4d = t259;
    *(uint8_t*)0x7fff001fee4c = t260;
    *(uint8_t*)0x7fff001fee4b = t261;
    *(uint8_t*)0x7fff001fee4a = t262;
    *(uint8_t*)0x7fff001fee49 = t263;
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
    *(uint8_t*)0x7fff001fee77 = t264;
    *(uint8_t*)0x7fff001fee76 = t265;
    *(uint8_t*)0x7fff001fee75 = t266;
    *(uint8_t*)0x7fff001fee74 = t267;
    *(uint8_t*)0x7fff001fee73 = t268;
    *(uint8_t*)0x7fff001fee72 = t269;
    *(uint8_t*)0x7fff001fee71 = t270;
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
    *(uint8_t*)0x7fff001fee97 = t271;
    *(uint8_t*)0x7fff001fee96 = t272;
    *(uint8_t*)0x7fff001fee95 = t273;
    *(uint8_t*)0x7fff001fee94 = t274;
    *(uint8_t*)0x7fff001fee93 = t275;
    *(uint8_t*)0x7fff001fee92 = t276;
    *(uint8_t*)0x7fff001fee91 = t277;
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
    *(uint8_t*)0x7fff001feecf = t278;
    *(uint8_t*)0x7fff001feece = t279;
    *(uint8_t*)0x7fff001feecd = t280;
    *(uint8_t*)0x7fff001feecc = t281;
    *(uint8_t*)0x7fff001feecb = t282;
    *(uint8_t*)0x7fff001feeca = t283;
    *(uint8_t*)0x7fff001feec9 = t284;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t285;
    *(uint8_t*)0x7fff001fee26 = t286;
    *(uint8_t*)0x7fff001fee25 = t287;
    *(uint8_t*)0x7fff001fee24 = t288;
    *(uint8_t*)0x7fff001fee23 = t289;
    *(uint8_t*)0x7fff001fee22 = t290;
    *(uint8_t*)0x7fff001fee21 = t291;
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
    *(uint8_t*)0x7fff001fef2f = t292;
    *(uint8_t*)0x7fff001fef2e = t293;
    *(uint8_t*)0x7fff001fef2d = t294;
    *(uint8_t*)0x7fff001fef2c = t295;
    *(uint8_t*)0x7fff001fef2b = t296;
    *(uint8_t*)0x7fff001fef2a = t297;
    *(uint8_t*)0x7fff001fef29 = t298;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t299;
    *(uint8_t*)0x7fff001fef3e = t300;
    *(uint8_t*)0x7fff001fef3d = t301;
    *(uint8_t*)0x7fff001fef3c = t302;
    *(uint8_t*)0x7fff001fef3b = t303;
    *(uint8_t*)0x7fff001fef3a = t304;
    *(uint8_t*)0x7fff001fef39 = t305;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t306;
    *(uint8_t*)0x7fff001fef46 = t307;
    *(uint8_t*)0x7fff001fef45 = t308;
    *(uint8_t*)0x7fff001fef44 = t309;
    *(uint8_t*)0x7fff001fef43 = t310;
    *(uint8_t*)0x7fff001fef42 = t311;
    *(uint8_t*)0x7fff001fef41 = t312;
    *(uint64_t*)0x7fff001fef40 = v2055;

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
    *(uint8_t*)0x7fff001fef67 = t313;
    *(uint8_t*)0x7fff001fef66 = t314;
    *(uint8_t*)0x7fff001fef65 = t315;
    *(uint8_t*)0x7fff001fef64 = t316;
    *(uint8_t*)0x7fff001fef63 = t317;
    *(uint8_t*)0x7fff001fef62 = t318;
    *(uint8_t*)0x7fff001fef61 = t319;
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
    *(uint8_t*)0x7fff001fef97 = t320;
    *(uint8_t*)0x7fff001fef96 = t321;
    *(uint8_t*)0x7fff001fef95 = t322;
    *(uint8_t*)0x7fff001fef94 = t323;
    *(uint8_t*)0x7fff001fef93 = t324;
    *(uint8_t*)0x7fff001fef92 = t325;
    *(uint8_t*)0x7fff001fef91 = t326;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t327;
    *(uint8_t*)0x7fff001fef9e = t328;
    *(uint8_t*)0x7fff001fef9d = t329;
    *(uint8_t*)0x7fff001fef9c = t330;
    *(uint8_t*)0x7fff001fef9b = t331;
    *(uint8_t*)0x7fff001fef9a = t332;
    *(uint8_t*)0x7fff001fef99 = t333;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t334;
    *(uint8_t*)0x7fff001fefb6 = t335;
    *(uint8_t*)0x7fff001fefb5 = t336;
    *(uint8_t*)0x7fff001fefb4 = t337;
    *(uint8_t*)0x7fff001fefb3 = t338;
    *(uint8_t*)0x7fff001fefb2 = t339;
    *(uint8_t*)0x7fff001fefb1 = t340;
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

    // 0x1403bb532: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14005eaad: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14005eabe: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141ad3c0e: push rbp
    *(uint8_t*)0x7fff001fee37 = t313;
    *(uint8_t*)0x7fff001fee36 = t314;
    *(uint8_t*)0x7fff001fee35 = t315;
    *(uint8_t*)0x7fff001fee34 = t316;
    *(uint8_t*)0x7fff001fee33 = t317;
    *(uint8_t*)0x7fff001fee32 = t318;
    *(uint8_t*)0x7fff001fee31 = t319;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141ad3c21: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x7f;
    *(uint8_t*)0x7fff001fed54 = 0xff;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x1f;
    *(uint8_t*)0x7fff001fed51 = 0xf0;
    *(uint64_t*)0x7fff001fed50 = v2792;

    // 0x141ad3c49: cmp r9, rax
    *(bytes<0>*)<sym> = 0xa4cfb4e0a26a5e01;

    // 0x141ad3c4f: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v2833;

    // 0x141ad3c5f: cmp r9, rax
    *(bytes<0>*)<sym> = 0xa4cfb4e0a26a5e02;

    // 0x141ad3c65: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v2863;

    // 0x141ad3c73: mov qword ptr [rbp - 0x98], rax
    *(uint64_t*)0x7fff001fed98 = v2878;

    // 0x141ad3c94: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v2927;

    // 0x141ad3ca4: cmp r9, rax
    *(bytes<0>*)<sym> = 0x47910c6415c2bf80;

    // 0x141ad3caa: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v2963;

    // 0x141ad3cba: cmp r9, rax
    *(bytes<0>*)<sym> = 0x48744be76c55c1dd;

    // 0x141ad3cc0: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v2993;

    // 0x141ad3cd0: cmp r9, rax
    *(bytes<0>*)<sym> = 0x48744be76c55c1de;

    // 0x141ad3d10: mov ecx, eax
    *(bytes<0>*)<sym> = t341;

    // 0x141ad3d42: mov ecx, eax
    *(bytes<0>*)<sym> = t342;

    // 0x141ad3d5f: cmp r8, rax
    *(bytes<0>*)<sym> = t343;

    // 0x141ad3d65: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001feda0 = v3193;

    // 0x141ad3d70: mov dword ptr [rbp - 0x68], esi
    *(uint32_t*)0x7fff001fedc8 = t344;

    // 0x141ad3d80: mov qword ptr [rbp - 0xd0], r10
    *(uint8_t*)0x7fff001fed67 = t345;
    *(uint8_t*)0x7fff001fed66 = t346;
    *(uint8_t*)0x7fff001fed65 = t347;
    *(uint8_t*)0x7fff001fed64 = t348;
    *(uint8_t*)0x7fff001fed63 = t349;
    *(uint8_t*)0x7fff001fed62 = t350;
    *(uint8_t*)0x7fff001fed61 = t351;
    *(uint64_t*)0x7fff001fed60 = v3108;

    // 0x141ad3da3: mov ecx, eax
    *(bytes<0>*)<sym> = t352;

    // 0x141ad3db2: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = t353;
    *(uint8_t*)0x7fff001fed8e = t354;
    *(uint8_t*)0x7fff001fed8d = t355;
    *(uint8_t*)0x7fff001fed8c = t356;
    *(uint8_t*)0x7fff001fed8b = t357;
    *(uint8_t*)0x7fff001fed8a = t358;
    *(uint8_t*)0x7fff001fed89 = t359;
    *(uint64_t*)0x7fff001fed88 = v3100;

    // 0x141ad3dc5: cmp r8, rax
    *(bytes<0>*)<sym> = t360;

    // 0x141ad3dcb: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v3321;

    // 0x141ad3df9: mov ecx, eax
    *(bytes<0>*)<sym> = t361;

    // 0x141ad3e16: cmp r8, rax
    *(bytes<0>*)<sym> = t362;

    // 0x141ad3e1c: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v3425;

    // 0x141ad3e26: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v3438;

    // 0x141ad3eaa: mov dword ptr [rbp - 0x70], r15d
    *(uint32_t*)0x7fff001fedc0 = 0x1;

    // 0x141ad3ec6: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v3630;

    // 0x141ad3ee2: mov qword ptr [rbp - 0xb8], r10
    *(uint64_t*)0x7fff001fed78 = v3457;

    // 0x141ad3f1a: mov qword ptr [rbp - 0xb0], r15
    *(uint64_t*)0x7fff001fed80 = v3626;

    // 0x141ad3f30: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v3755;

    // 0x141ad3f80: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v3860;

    // 0x141ad3f90: mov qword ptr [rbp - 0xf0], r12
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x7f;
    *(uint8_t*)0x7fff001fed44 = 0xff;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x1f;
    *(uint8_t*)0x7fff001fed41 = 0xee;
    *(uint64_t*)0x7fff001fed40 = v2673;

    // 0x141ad3fc9: mov ecx, eax
    *(bytes<0>*)<sym> = t363;

    // 0x141ad3ff4: mov ecx, r9d
    *(bytes<0>*)<sym> = t364;

    // 0x141ad4012: mov qword ptr [rbp - 0x180], rbx
    *(uint8_t*)0x7fff001fecb7 = t365;
    *(uint8_t*)0x7fff001fecb6 = t366;
    *(uint8_t*)0x7fff001fecb5 = t367;
    *(uint8_t*)0x7fff001fecb4 = t368;
    *(uint8_t*)0x7fff001fecb3 = t369;
    *(uint8_t*)0x7fff001fecb2 = t370;
    *(uint8_t*)0x7fff001fecb1 = t371;
    *(uint64_t*)0x7fff001fecb0 = v3897;

    // 0x141ad402f: mov byte ptr [rbp - 1], dl
    *(uint8_t*)0x7fff001fee2f = 0x20;

    // 0x141ad4035: mov ecx, eax
    *(bytes<0>*)<sym> = t372;

    // 0x141ad4051: mov qword ptr [rbp - 0x170], rdi
    *(uint8_t*)0x7fff001fecc7 = t373;
    *(uint8_t*)0x7fff001fecc6 = t374;
    *(uint8_t*)0x7fff001fecc5 = t375;
    *(uint8_t*)0x7fff001fecc4 = t376;
    *(uint8_t*)0x7fff001fecc3 = t377;
    *(uint8_t*)0x7fff001fecc2 = t378;
    *(uint8_t*)0x7fff001fecc1 = t379;
    *(uint64_t*)0x7fff001fecc0 = v4011;

    // 0x141ad406f: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v4144;

    // 0x141ad40a7: mov ecx, eax
    *(bytes<0>*)<sym> = t380;

    // 0x141ad40c6: cmp r13, rax
    *(bytes<0>*)<sym> = t381;

    // 0x141ad40d1: movzx eax, r14b
    *(bytes<0>*)<sym> = t382;
    *(bytes<0>*)<sym> = t383;

    // 0x141ad40d5: and ecx, eax
    *(bytes<0>*)<sym> = t384;

    // 0x141ad40ec: mov qword ptr [rbp - 0xc8], r10
    *(uint8_t*)0x7fff001fed6f = 0xe4;
    *(uint8_t*)0x7fff001fed6e = 0xf6;
    *(uint8_t*)0x7fff001fed6d = 0x9c;
    *(uint8_t*)0x7fff001fed6c = 0xc9;
    *(uint8_t*)0x7fff001fed6b = 0x4;
    *(uint8_t*)0x7fff001fed6a = 0x94;
    *(uint8_t*)0x7fff001fed69 = 0xd4;
    *(uint64_t*)0x7fff001fed68 = v3919;

    // 0x141ad4121: movzx ecx, cl
    *(bytes<0>*)<sym> = t385;
    *(bytes<0>*)<sym> = t386;

    // 0x141ad4124: and ecx, dword ptr [rbp - 0x68]
    *(bytes<0>*)<sym> = t387;

    // 0x141ad4130: mov qword ptr [rbp - 0x100], r9
    *(uint8_t*)0x7fff001fed37 = t388;
    *(uint8_t*)0x7fff001fed36 = t389;
    *(uint8_t*)0x7fff001fed35 = t390;
    *(uint8_t*)0x7fff001fed34 = t391;
    *(uint8_t*)0x7fff001fed33 = t392;
    *(uint8_t*)0x7fff001fed32 = t393;
    *(uint8_t*)0x7fff001fed31 = t394;
    *(uint64_t*)0x7fff001fed30 = v4280;

    // 0x141ad41ad: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v4513;

    // 0x141ad41c7: mov qword ptr [rbp - 0x198], rax
    *(uint8_t*)0x7fff001fec9f = t395;
    *(uint8_t*)0x7fff001fec9e = t396;
    *(uint8_t*)0x7fff001fec9d = t397;
    *(uint8_t*)0x7fff001fec9c = t398;
    *(uint8_t*)0x7fff001fec9b = t399;
    *(uint8_t*)0x7fff001fec9a = t400;
    *(uint8_t*)0x7fff001fec99 = t401;
    *(uint64_t*)0x7fff001fec98 = v4535;

    // 0x141ad41db: mov qword ptr [rbp - 0x1b8], rax
    *(uint8_t*)0x7fff001fec7f = t402;
    *(uint8_t*)0x7fff001fec7e = t403;
    *(uint8_t*)0x7fff001fec7d = t404;
    *(uint8_t*)0x7fff001fec7c = t405;
    *(uint8_t*)0x7fff001fec7b = t406;
    *(uint8_t*)0x7fff001fec7a = t407;
    *(uint8_t*)0x7fff001fec79 = t408;
    *(uint64_t*)0x7fff001fec78 = v4558;

    // 0x141ad41f2: mov qword ptr [rbp - 0x178], rax
    *(uint8_t*)0x7fff001fecbf = t409;
    *(uint8_t*)0x7fff001fecbe = t410;
    *(uint8_t*)0x7fff001fecbd = t411;
    *(uint8_t*)0x7fff001fecbc = t412;
    *(uint8_t*)0x7fff001fecbb = t413;
    *(uint8_t*)0x7fff001fecba = t414;
    *(uint8_t*)0x7fff001fecb9 = t415;
    *(uint64_t*)0x7fff001fecb8 = v4579;

    // 0x141ad4206: mov qword ptr [rbp - 0x1b0], rax
    *(uint8_t*)0x7fff001fec87 = t416;
    *(uint8_t*)0x7fff001fec86 = t417;
    *(uint8_t*)0x7fff001fec85 = t418;
    *(uint8_t*)0x7fff001fec84 = t419;
    *(uint8_t*)0x7fff001fec83 = t420;
    *(uint8_t*)0x7fff001fec82 = t421;
    *(uint8_t*)0x7fff001fec81 = t422;
    *(uint64_t*)0x7fff001fec80 = v4602;

    // 0x141ad421d: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = t423;
    *(uint8_t*)0x7fff001fecf6 = t424;
    *(uint8_t*)0x7fff001fecf5 = t425;
    *(uint8_t*)0x7fff001fecf4 = t426;
    *(uint8_t*)0x7fff001fecf3 = t427;
    *(uint8_t*)0x7fff001fecf2 = t428;
    *(uint8_t*)0x7fff001fecf1 = t429;
    *(uint64_t*)0x7fff001fecf0 = v4623;

    // 0x141ad4231: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = t430;
    *(uint8_t*)0x7fff001fecce = t431;
    *(uint8_t*)0x7fff001feccd = t432;
    *(uint8_t*)0x7fff001feccc = t433;
    *(uint8_t*)0x7fff001feccb = t434;
    *(uint8_t*)0x7fff001fecca = t435;
    *(uint8_t*)0x7fff001fecc9 = t436;
    *(uint64_t*)0x7fff001fecc8 = v4646;

    // 0x141ad424f: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v4678;

    // 0x141ad426a: mov qword ptr [rbp - 0x70], r13
    *(uint8_t*)0x7fff001fedc7 = t437;
    *(uint8_t*)0x7fff001fedc6 = t438;
    *(uint8_t*)0x7fff001fedc5 = t439;
    *(uint8_t*)0x7fff001fedc4 = t440;
    *(uint8_t*)0x7fff001fedc3 = t441;
    *(uint8_t*)0x7fff001fedc2 = t442;
    *(uint8_t*)0x7fff001fedc1 = t443;
    *(uint64_t*)0x7fff001fedc0 = v4526;

    // 0x141ad42b1: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v4781;

    // 0x141ad42be: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t444;
    *(uint8_t*)0x7fff001fedbe = t445;
    *(uint8_t*)0x7fff001fedbd = t446;
    *(uint8_t*)0x7fff001fedbc = t447;
    *(uint8_t*)0x7fff001fedbb = t448;
    *(uint8_t*)0x7fff001fedba = t449;
    *(uint8_t*)0x7fff001fedb9 = t450;
    *(uint64_t*)0x7fff001fedb8 = v4796;

    // 0x141ad4325: mov qword ptr [rbp - 0x158], r9
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v4895;

    // 0x141ad4334: mov qword ptr [rbp - 0x150], r10
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v4910;

    // 0x141ad4343: mov qword ptr [rbp - 0x148], r11
    *(uint8_t*)0x7fff001fecef = t451;
    *(uint8_t*)0x7fff001fecee = t452;
    *(uint8_t*)0x7fff001feced = t453;
    *(uint8_t*)0x7fff001fecec = t454;
    *(uint8_t*)0x7fff001feceb = t455;
    *(uint8_t*)0x7fff001fecea = t456;
    *(uint8_t*)0x7fff001fece9 = t457;
    *(uint64_t*)0x7fff001fece8 = v4925;

    // 0x141ad4355: mov qword ptr [rbp - 0x188], rcx
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v4942;

    // 0x141ad4367: mov qword ptr [rbp - 0x1a0], rcx
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v4959;

    // 0x141ad4372: cmp rax, rsi
    *(bytes<0>*)<sym> = t458;

    // 0x141ad4375: adc edi, 0
    *(bytes<0>*)<sym> = t459;

    // 0x141ad437b: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x8;
    *(uint8_t*)0x7fff001fedb6 = 0x52;
    *(uint8_t*)0x7fff001fedb5 = 0x59;
    *(uint8_t*)0x7fff001fedb4 = 0xea;
    *(uint8_t*)0x7fff001fedb3 = 0xa4;
    *(uint8_t*)0x7fff001fedb2 = 0xf8;
    *(uint8_t*)0x7fff001fedb1 = 0x5;
    *(uint64_t*)0x7fff001fedb0 = v4998;

    // 0x141ad4383: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t460;
    *(uint8_t*)0x7fff001fed4e = t461;
    *(uint8_t*)0x7fff001fed4d = t462;
    *(uint8_t*)0x7fff001fed4c = t463;
    *(uint8_t*)0x7fff001fed4b = t464;
    *(uint8_t*)0x7fff001fed4a = t465;
    *(uint8_t*)0x7fff001fed49 = t466;
    *(uint64_t*)0x7fff001fed48 = v5011;

    // 0x141ad438e: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v5024;

    // 0x141ad4399: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = t467;
    *(uint8_t*)0x7fff001fed0e = t468;
    *(uint8_t*)0x7fff001fed0d = t469;
    *(uint8_t*)0x7fff001fed0c = t470;
    *(uint8_t*)0x7fff001fed0b = t471;
    *(uint8_t*)0x7fff001fed0a = t472;
    *(uint8_t*)0x7fff001fed09 = t473;
    *(uint64_t*)0x7fff001fed08 = v5037;

    // 0x141ad43a7: mov qword ptr [rbp - 0x1a8], rcx
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x1;
    *(uint8_t*)0x7fff001fec8b = 0x40;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x3d;
    *(uint64_t*)0x7fff001fec88 = v5050;

    // 0x141ad43b5: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = t474;
    *(uint8_t*)0x7fff001fed06 = t475;
    *(uint8_t*)0x7fff001fed05 = t476;
    *(uint8_t*)0x7fff001fed04 = t477;
    *(uint8_t*)0x7fff001fed03 = t478;
    *(uint8_t*)0x7fff001fed02 = t479;
    *(uint8_t*)0x7fff001fed01 = t480;
    *(uint64_t*)0x7fff001fed00 = v5063;

    // 0x141ad43c3: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5076;

    // 0x141ad43ce: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v5089;

    // 0x141ad43dc: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t481;
    *(uint8_t*)0x7fff001fed3e = t482;
    *(uint8_t*)0x7fff001fed3d = t483;
    *(uint8_t*)0x7fff001fed3c = t484;
    *(uint8_t*)0x7fff001fed3b = t485;
    *(uint8_t*)0x7fff001fed3a = t486;
    *(uint8_t*)0x7fff001fed39 = t487;
    *(uint64_t*)0x7fff001fed38 = v5102;

    // 0x141ad43ea: mov qword ptr [rbp - 0x190], rcx
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v5115;

    // 0x141ad4418: mov qword ptr [rbp - 0x118], r15
    *(uint8_t*)0x7fff001fed1f = t488;
    *(uint8_t*)0x7fff001fed1e = t489;
    *(uint8_t*)0x7fff001fed1d = t490;
    *(uint8_t*)0x7fff001fed1c = t491;
    *(uint8_t*)0x7fff001fed1b = t492;
    *(uint8_t*)0x7fff001fed1a = t493;
    *(uint8_t*)0x7fff001fed19 = t494;
    *(uint64_t*)0x7fff001fed18 = v5158;

    // 0x141ad4451: mov qword ptr [rbp - 0x28], r15
    *(uint64_t*)0x7fff001fee08 = v5173;

    // 0x141ad446a: cmp r10w, ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ad4475: cmp r11w, ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ad44a3: cmp r13w, dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ad44b0: test r14d, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ad44c3: cmp r8w, dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ad44d2: test r9d, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ad44fd: mov dword ptr [rax + rdi], ebx
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint8_t*)0x7fff001fed58 = 0x0;
    *(uint32_t*)0x7fff001fed58 = 0x0;

    // 0x141ad4607: cmp r10d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ad460f: cmp r12d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ad4642: cmp r13d, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ad4648: test r11d, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ad4660: test r9d, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ad466c: cmp edi, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ad467d: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v6022;

    // 0x141ad46a2: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = 0x10;
    *(uint8_t*)0x7fff001fede6 = 0x3c;
    *(uint8_t*)0x7fff001fede5 = 0x1a;
    *(uint8_t*)0x7fff001fede4 = 0xe4;
    *(uint8_t*)0x7fff001fede3 = 0x31;
    *(uint8_t*)0x7fff001fede2 = 0x3b;
    *(uint8_t*)0x7fff001fede1 = 0xca;
    *(uint64_t*)0x7fff001fede0 = v6070;

    // 0x141ad46ad: mov qword ptr [r8 + rax], rdx
    *(uint8_t*)0x7fff001ff00f = 0x10;
    *(uint8_t*)0x7fff001ff00e = 0x3c;
    *(uint8_t*)0x7fff001ff00d = 0x1a;
    *(uint8_t*)0x7fff001ff00c = 0xe4;
    *(uint8_t*)0x7fff001ff00b = 0x31;
    *(uint8_t*)0x7fff001ff00a = 0x3b;
    *(uint8_t*)0x7fff001ff009 = 0xca;
    *(uint64_t*)0x7fff001ff008 = v6070;

    // 0x141ad47fa: cmp r10, rax
    *(bytes<0>*)<sym> = 0x74dd90e8afa93990;

    // 0x141ad4804: mov eax, dword ptr [rbp - 0x68]
    *(bytes<0>*)<sym> = t344;

    // 0x141ad4811: mov r10d, eax
    *(bytes<0>*)<sym> = t495;

    // 0x141ad483f: mov ecx, eax
    *(bytes<0>*)<sym> = t496;

    // 0x141ad4844: movzx eax, r10b
    *(bytes<0>*)<sym> = t497;
    *(bytes<0>*)<sym> = t498;

    // 0x141ad484c: and r11d, eax
    *(bytes<0>*)<sym> = t499;

    // 0x141ad487b: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v6619;

    // 0x141ad48ba: or qword ptr [rbp - 0x20], rbx
    *(uint64_t*)0x7fff001fee10 = v6688;

    // 0x141ad48c2: mov qword ptr [rbp - 0x10], rbx
    *(uint64_t*)0x7fff001fee20 = v6711;

    // 0x141ad4901: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t500;
    *(uint8_t*)0x7fff001fed8e = t501;
    *(uint8_t*)0x7fff001fed8d = t502;
    *(uint8_t*)0x7fff001fed8c = t503;
    *(uint8_t*)0x7fff001fed8b = t504;
    *(uint8_t*)0x7fff001fed8a = t505;
    *(uint8_t*)0x7fff001fed89 = t506;
    *(uint64_t*)0x7fff001fed88 = v6776;

    // 0x141ad497b: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t507;
    *(uint8_t*)0x7fff001fee0e = t508;
    *(uint8_t*)0x7fff001fee0d = t509;
    *(uint8_t*)0x7fff001fee0c = t510;
    *(uint8_t*)0x7fff001fee0b = t511;
    *(uint8_t*)0x7fff001fee0a = t512;
    *(uint8_t*)0x7fff001fee09 = t513;
    *(uint64_t*)0x7fff001fee08 = v6903;

    // 0x141ad49a0: mov ecx, eax
    *(bytes<0>*)<sym> = t514;

    // 0x141ad49c2: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = t515;
    *(uint8_t*)0x7fff001fedce = t516;
    *(uint8_t*)0x7fff001fedcd = t517;
    *(uint8_t*)0x7fff001fedcc = t518;
    *(uint8_t*)0x7fff001fedcb = t519;
    *(uint8_t*)0x7fff001fedca = t520;
    *(uint8_t*)0x7fff001fedc9 = t521;
    *(uint64_t*)0x7fff001fedc8 = v6997;

    // 0x141ad49d6: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t522;
    *(uint8_t*)0x7fff001fedd6 = t523;
    *(uint8_t*)0x7fff001fedd5 = t524;
    *(uint8_t*)0x7fff001fedd4 = t525;
    *(uint8_t*)0x7fff001fedd3 = t526;
    *(uint8_t*)0x7fff001fedd2 = t527;
    *(uint8_t*)0x7fff001fedd1 = t528;
    *(uint64_t*)0x7fff001fedd0 = v7022;

    // 0x141ad49dd: mov qword ptr [rbp - 0x58], r15
    *(uint8_t*)0x7fff001feddf = t529;
    *(uint8_t*)0x7fff001fedde = t530;
    *(uint8_t*)0x7fff001feddd = t531;
    *(uint8_t*)0x7fff001feddc = t532;
    *(uint8_t*)0x7fff001feddb = t533;
    *(uint8_t*)0x7fff001fedda = t534;
    *(uint8_t*)0x7fff001fedd9 = t535;
    *(uint64_t*)0x7fff001fedd8 = v7041;

    // 0x141ad4a2e: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t536;
    *(uint8_t*)0x7fff001fee06 = t537;
    *(uint8_t*)0x7fff001fee05 = t538;
    *(uint8_t*)0x7fff001fee04 = t539;
    *(uint8_t*)0x7fff001fee03 = t540;
    *(uint8_t*)0x7fff001fee02 = t541;
    *(uint8_t*)0x7fff001fee01 = t542;
    *(uint64_t*)0x7fff001fee00 = v7146;

    // 0x141ad4a40: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v7167;

    // 0x141ad4a60: mov qword ptr [rbp - 0xb0], r12
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v7192;

    // 0x141ad4aa9: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0xac;
    *(uint8_t*)0x7fff001fed7e = 0xae;
    *(uint8_t*)0x7fff001fed7d = 0xa1;
    *(uint8_t*)0x7fff001fed7c = 0x1c;
    *(uint8_t*)0x7fff001fed7b = 0xa4;
    *(uint8_t*)0x7fff001fed7a = 0x60;
    *(uint8_t*)0x7fff001fed79 = 0x77;
    *(uint64_t*)0x7fff001fed78 = v7246;

    // 0x141ad4b21: movzx edx, dl
    *(bytes<0>*)<sym> = t543;
    *(bytes<0>*)<sym> = t544;

    // 0x141ad4b38: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v7384;

    // 0x141ad4b50: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = t545;
    *(uint8_t*)0x7fff001fee16 = t546;
    *(uint8_t*)0x7fff001fee15 = t547;
    *(uint8_t*)0x7fff001fee14 = t548;
    *(uint8_t*)0x7fff001fee13 = t549;
    *(uint8_t*)0x7fff001fee12 = t550;
    *(uint8_t*)0x7fff001fee11 = t551;
    *(uint64_t*)0x7fff001fee10 = v7420;

    // 0x141ad4b6c: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = t552;
    *(uint8_t*)0x7fff001fedf6 = t553;
    *(uint8_t*)0x7fff001fedf5 = t554;
    *(uint8_t*)0x7fff001fedf4 = t555;
    *(uint8_t*)0x7fff001fedf3 = t556;
    *(uint8_t*)0x7fff001fedf2 = t557;
    *(uint8_t*)0x7fff001fedf1 = t558;
    *(uint64_t*)0x7fff001fedf0 = v7455;

    // 0x141ad4b84: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v7488;

    // 0x141ad4bbf: mov qword ptr [r12], rax
    *(uint8_t*)0x7fff001fee47 = t559;
    *(uint8_t*)0x7fff001fee46 = t560;
    *(uint8_t*)0x7fff001fee45 = t561;
    *(uint8_t*)0x7fff001fee44 = t562;
    *(uint8_t*)0x7fff001fee43 = t563;
    *(uint8_t*)0x7fff001fee42 = t564;
    *(uint8_t*)0x7fff001fee41 = t565;
    *(uint64_t*)0x7fff001fee40 = v7564;

    // 0x141ad4bc3: mov qword ptr [r12 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t566;
    *(uint8_t*)0x7fff001fee4e = t567;
    *(uint8_t*)0x7fff001fee4d = t568;
    *(uint8_t*)0x7fff001fee4c = t569;
    *(uint8_t*)0x7fff001fee4b = t570;
    *(uint8_t*)0x7fff001fee4a = t571;
    *(uint8_t*)0x7fff001fee49 = t572;
    *(uint64_t*)0x7fff001fee48 = v7554;

    // 0x141ad4bee: mov qword ptr [r12 + 0x18], rdx
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint64_t*)0x7fff001fee58 = v7611;

    // 0x141ad4bf3: mov qword ptr [r12 + 0x10], rax
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v7598;

    // 0x141ad4bff: mov qword ptr [r12 + 0x48], rax
    *(uint8_t*)0x7fff001fee8f = t573;
    *(uint8_t*)0x7fff001fee8e = t574;
    *(uint8_t*)0x7fff001fee8d = t575;
    *(uint8_t*)0x7fff001fee8c = t576;
    *(uint8_t*)0x7fff001fee8b = t577;
    *(uint8_t*)0x7fff001fee8a = t578;
    *(uint8_t*)0x7fff001fee89 = t579;
    *(uint64_t*)0x7fff001fee88 = v7641;

    // 0x141ad4c38: mov qword ptr [r12 + 0x50], rcx
    *(uint8_t*)0x7fff001fee97 = t580;
    *(uint8_t*)0x7fff001fee96 = t581;
    *(uint8_t*)0x7fff001fee95 = t582;
    *(uint8_t*)0x7fff001fee94 = t583;
    *(uint8_t*)0x7fff001fee93 = t584;
    *(uint8_t*)0x7fff001fee92 = t585;
    *(uint8_t*)0x7fff001fee91 = t586;
    *(uint64_t*)0x7fff001fee90 = v7687;

    // 0x141ad4c7b: mov qword ptr [r12 + 0x88], rcx
    *(uint8_t*)0x7fff001feecf = t587;
    *(uint8_t*)0x7fff001feece = t588;
    *(uint8_t*)0x7fff001feecd = t589;
    *(uint8_t*)0x7fff001feecc = t590;
    *(uint8_t*)0x7fff001feecb = t591;
    *(uint8_t*)0x7fff001feeca = t592;
    *(uint8_t*)0x7fff001feec9 = t593;
    *(uint64_t*)0x7fff001feec8 = v7744;

    // 0x141ad4c95: mov qword ptr [rbp - 0x38], r14
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v7769;

    // 0x141ad4d24: mov qword ptr [r12 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t594;
    *(uint8_t*)0x7fff001fef2e = t595;
    *(uint8_t*)0x7fff001fef2d = t596;
    *(uint8_t*)0x7fff001fef2c = t597;
    *(uint8_t*)0x7fff001fef2b = t598;
    *(uint8_t*)0x7fff001fef2a = t599;
    *(uint8_t*)0x7fff001fef29 = t600;
    *(uint64_t*)0x7fff001fef28 = v7900;

    // 0x141ad4d9a: mov qword ptr [r12 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = t601;
    *(uint8_t*)0x7fff001fef36 = t602;
    *(uint8_t*)0x7fff001fef35 = t603;
    *(uint8_t*)0x7fff001fef34 = t604;
    *(uint8_t*)0x7fff001fef33 = t605;
    *(uint8_t*)0x7fff001fef32 = t606;
    *(uint8_t*)0x7fff001fef31 = t607;
    *(uint64_t*)0x7fff001fef30 = v8035;

    // 0x141ad4da9: mov qword ptr [r12 + 0x108], rax
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v8054;

    // 0x141ad4db8: mov qword ptr [r12 + 0x128], rax
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v8067;

    // 0x141ad4dc7: mov qword ptr [r12 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t608;
    *(uint8_t*)0x7fff001fef96 = t609;
    *(uint8_t*)0x7fff001fef95 = t610;
    *(uint8_t*)0x7fff001fef94 = t611;
    *(uint8_t*)0x7fff001fef93 = t612;
    *(uint8_t*)0x7fff001fef92 = t613;
    *(uint8_t*)0x7fff001fef91 = t614;
    *(uint64_t*)0x7fff001fef90 = v8080;

    // 0x141ad4e13: mov qword ptr [r12 + 0x158], rcx
    *(uint8_t*)0x7fff001fef9f = t615;
    *(uint8_t*)0x7fff001fef9e = t616;
    *(uint8_t*)0x7fff001fef9d = t617;
    *(uint8_t*)0x7fff001fef9c = t618;
    *(uint8_t*)0x7fff001fef9b = t619;
    *(uint8_t*)0x7fff001fef9a = t620;
    *(uint8_t*)0x7fff001fef99 = t621;
    *(uint64_t*)0x7fff001fef98 = v8145;

    // 0x141ad4e41: mov qword ptr [r12 + 0x168], rdx
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = v8187;

    // 0x141ad4e49: mov qword ptr [r12 + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v8168;

    // 0x141ad4ea9: mov qword ptr [r12 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t622;
    *(uint8_t*)0x7fff001fefb6 = t623;
    *(uint8_t*)0x7fff001fefb5 = t624;
    *(uint8_t*)0x7fff001fefb4 = t625;
    *(uint8_t*)0x7fff001fefb3 = t626;
    *(uint8_t*)0x7fff001fefb2 = t627;
    *(uint8_t*)0x7fff001fefb1 = t628;
    *(uint64_t*)0x7fff001fefb0 = v8312;

    // 0x141ad4ed7: mov qword ptr [r12 + 0x180], rdx
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v8354;

    // 0x141ad4edf: mov qword ptr [r12 + 0x178], rax
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint64_t*)0x7fff001fefb8 = v8335;

    // 0x141ad4f34: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t629;
    *(uint8_t*)0x7fff001fefde = t630;
    *(uint8_t*)0x7fff001fefdd = t631;
    *(uint8_t*)0x7fff001fefdc = t632;
    *(uint8_t*)0x7fff001fefdb = t633;
    *(uint8_t*)0x7fff001fefda = t634;
    *(uint8_t*)0x7fff001fefd9 = t635;
    *(uint64_t*)0x7fff001fefd8 = v8454;

    // 0x1404348f3: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x43;
    *(uint8_t*)0x7fff001fee39 = 0x48;
    *(uint64_t*)0x7fff001fee38 = 0x1404348f8;

    // 0x140434900: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x43;
    *(uint8_t*)0x7fff001feff9 = 0x49;
    *(uint64_t*)0x7fff001feff8 = 0x140434904;

    // 0x103c1ae4313bca29: add byte ptr [rax], al
    *(uint8_t*)0x103c1ae4313bca29 = t636;
    *(uint8_t*)0x103c1ae4313bca29 = t636;

    // 0x103c1ae4313bca2b: add byte ptr [rax], al
    *(uint8_t*)0x103c1ae4313bca29 = t637;
    *(uint8_t*)0x103c1ae4313bca29 = t637;

    // 0x103c1ae4313bca2d: add byte ptr [rax], al
    *(uint8_t*)0x103c1ae4313bca29 = t638;
    *(uint8_t*)0x103c1ae4313bca29 = t638;

    // 0x103c1ae4313bca2f: add byte ptr [rax], al
    *(uint8_t*)0x103c1ae4313bca29 = t639;
    *(uint8_t*)0x103c1ae4313bca29 = t639;

    // 0x103c1ae4313bca31: add byte ptr [rax], al
    *(uint8_t*)0x103c1ae4313bca29 = t640;
    *(uint8_t*)0x103c1ae4313bca29 = t640;

    // 0x103c1ae4313bca33: add byte ptr [rax], al
    *(uint8_t*)0x103c1ae4313bca29 = t641;
    *(uint8_t*)0x103c1ae4313bca29 = t641;

    // 0x103c1ae4313bca35: add byte ptr [rax], al
    *(uint8_t*)0x103c1ae4313bca29 = t642;
    *(uint8_t*)0x103c1ae4313bca29 = t642;

    // 0x103c1ae4313bca37: add byte ptr [rax], al
    *(uint8_t*)0x103c1ae4313bca29 = t643;
    *(uint8_t*)0x103c1ae4313bca29 = t643;

    // 0x103c1ae4313bca39: add byte ptr [rax], al
    *(uint8_t*)0x103c1ae4313bca29 = t644;
    *(uint8_t*)0x103c1ae4313bca29 = t644;

    // 0x103c1ae4313bca3b: add byte ptr [rax], al
    *(uint8_t*)0x103c1ae4313bca29 = t645;
    *(uint8_t*)0x103c1ae4313bca29 = t645;

    // 0x103c1ae4313bca3d: add byte ptr [rax], al
    *(uint8_t*)0x103c1ae4313bca29 = t646;
    *(uint8_t*)0x103c1ae4313bca29 = t646;

    // 0x103c1ae4313bca3f: add byte ptr [rax], al
    *(uint8_t*)0x103c1ae4313bca29 = t647;
    *(uint8_t*)0x103c1ae4313bca29 = t647;

    // 0x103c1ae4313bca41: add byte ptr [rax], al
    *(uint8_t*)0x103c1ae4313bca29 = t648;
    *(uint8_t*)0x103c1ae4313bca29 = t648;

    // 0x103c1ae4313bca43: add byte ptr [rax], al
    *(uint8_t*)0x103c1ae4313bca29 = t649;
    *(uint8_t*)0x103c1ae4313bca29 = t649;

    // 0x103c1ae4313bca45: add byte ptr [rax], al
    *(uint8_t*)0x103c1ae4313bca29 = t650;
    *(uint8_t*)0x103c1ae4313bca29 = t650;

    // 0x103c1ae4313bca47: add byte ptr [rax], al
    *(uint8_t*)0x103c1ae4313bca29 = t651;
    *(uint8_t*)0x103c1ae4313bca29 = t651;

    // 0x103c1ae4313bca49: add byte ptr [rax], al
    *(uint8_t*)0x103c1ae4313bca29 = t652;
    *(uint8_t*)0x103c1ae4313bca29 = t652;

    // 0x103c1ae4313bca4b: add byte ptr [rax], al
    *(uint8_t*)0x103c1ae4313bca29 = t653;
    *(uint8_t*)0x103c1ae4313bca29 = t653;

    // 0x103c1ae4313bca4d: add byte ptr [rax], al
    *(uint8_t*)0x103c1ae4313bca29 = t654;
    *(uint8_t*)0x103c1ae4313bca29 = t654;

    // 0x103c1ae4313bca4f: add byte ptr [rax], al
    *(uint8_t*)0x103c1ae4313bca29 = t655;
    *(uint8_t*)0x103c1ae4313bca29 = t655;

    // 0x103c1ae4313bca51: add byte ptr [rax], al
    *(uint8_t*)0x103c1ae4313bca29 = t656;
    *(uint8_t*)0x103c1ae4313bca29 = t656;

    // 0x103c1ae4313bca53: add byte ptr [rax], al
    *(uint8_t*)0x103c1ae4313bca29 = t657;
    *(uint8_t*)0x103c1ae4313bca29 = t657;

    // 0x103c1ae4313bca55: add byte ptr [rax], al
    *(uint8_t*)0x103c1ae4313bca29 = t658;
    *(uint8_t*)0x103c1ae4313bca29 = t658;

    // 0x103c1ae4313bca57: add byte ptr [rax], al
    *(uint8_t*)0x103c1ae4313bca29 = t659;
    *(uint8_t*)0x103c1ae4313bca29 = t659;

    // 0x103c1ae4313bca59: add byte ptr [rax], al
    *(uint8_t*)0x103c1ae4313bca29 = t660;
    *(uint8_t*)0x103c1ae4313bca29 = t660;

    // 0x103c1ae4313bca5b: add byte ptr [rax], al
    *(uint8_t*)0x103c1ae4313bca29 = t661;
    *(uint8_t*)0x103c1ae4313bca29 = t661;

    // 0x103c1ae4313bca5d: add byte ptr [rax], al
    *(uint8_t*)0x103c1ae4313bca29 = t662;
    *(uint8_t*)0x103c1ae4313bca29 = t662;

    // 0x103c1ae4313bca5f: add byte ptr [rax], al
    *(uint8_t*)0x103c1ae4313bca29 = t663;
    *(uint8_t*)0x103c1ae4313bca29 = t663;

    // 0x103c1ae4313bca61: add byte ptr [rax], al
    *(uint8_t*)0x103c1ae4313bca29 = t664;
    *(uint8_t*)0x103c1ae4313bca29 = t664;

    // 0x103c1ae4313bca63: add byte ptr [rax], al
    *(uint8_t*)0x103c1ae4313bca29 = t665;
    *(uint8_t*)0x103c1ae4313bca29 = t665;

    // 0x103c1ae4313bca65: add byte ptr [rax], al
    *(uint8_t*)0x103c1ae4313bca29 = t666;
    *(uint8_t*)0x103c1ae4313bca29 = t666;

    // 0x103c1ae4313bca67: add byte ptr [rax], al
    *(uint8_t*)0x103c1ae4313bca29 = t667;
    *(uint8_t*)0x103c1ae4313bca29 = t667;

    // 0x103c1ae4313bca69: add byte ptr [rax], al
    *(uint8_t*)0x103c1ae4313bca29 = t668;
    *(uint8_t*)0x103c1ae4313bca29 = t668;

    // 0x103c1ae4313bca6b: add byte ptr [rax], al
    *(uint8_t*)0x103c1ae4313bca29 = t669;
    *(uint8_t*)0x103c1ae4313bca29 = t669;

    // 0x103c1ae4313bca6d: add byte ptr [rax], al
    *(uint8_t*)0x103c1ae4313bca29 = t670;
    *(uint8_t*)0x103c1ae4313bca29 = t670;

    // 0x103c1ae4313bca6f: add byte ptr [rax], al
    *(uint8_t*)0x103c1ae4313bca29 = t671;
    *(uint8_t*)0x103c1ae4313bca29 = t671;

    // 0x103c1ae4313bca71: add byte ptr [rax], al
    *(uint8_t*)0x103c1ae4313bca29 = t672;
    *(uint8_t*)0x103c1ae4313bca29 = t672;

    // 0x103c1ae4313bca73: add byte ptr [rax], al
    *(uint8_t*)0x103c1ae4313bca29 = t673;
    *(uint8_t*)0x103c1ae4313bca29 = t673;

    // 0x103c1ae4313bca75: add byte ptr [rax], al
    *(uint8_t*)0x103c1ae4313bca29 = t674;
    *(uint8_t*)0x103c1ae4313bca29 = t674;

    // 0x103c1ae4313bca77: add byte ptr [rax], al
    *(uint8_t*)0x103c1ae4313bca29 = t675;
    *(uint8_t*)0x103c1ae4313bca29 = t675;

    // 0x103c1ae4313bca79: add byte ptr [rax], al
    *(uint8_t*)0x103c1ae4313bca29 = t676;
    *(uint8_t*)0x103c1ae4313bca29 = t676;

    // 0x103c1ae4313bca7b: add byte ptr [rax], al
    *(uint8_t*)0x103c1ae4313bca29 = t677;
    *(uint8_t*)0x103c1ae4313bca29 = t677;

    // 0x103c1ae4313bca7d: add byte ptr [rax], al
    *(uint8_t*)0x103c1ae4313bca29 = t678;
    *(uint8_t*)0x103c1ae4313bca29 = t678;
```
