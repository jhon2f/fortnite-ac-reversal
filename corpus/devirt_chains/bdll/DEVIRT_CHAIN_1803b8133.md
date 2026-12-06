# Devirtualized pseudocode — chain bdll_1803b8133

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803b8133` |
| seed | `0x637daa573ffbd1c` |
| insns_emulated | `808` |
| expected_insns | `3828` |
| halt_reason | `cpu_fault=3 (disasm='cvttss2si rax, xmm0' va=0x1803c6ac8)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1803c6ac8` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 696 |
| raw mem_writes | 1044 |
| stmts after lifting | 1740 |
| constant-only writes before fold | 982 |
| constant-only writes after fold  | 982 |
| byte-stores coalesced | 86 |
| stmts killed by DCE | 450 |
| CSE duplicate RHS avoided | 38 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.06 |

## Final register state (meta.final_regs)

```
   rax = 0x1803c6ab7
   rcx = 0x0
   rdx = 0x3253f251b86d6b02
   r12 = 0x7fff001fee40
   r13 = 0x3cf6fbe9
   rsp = 0x7fff001fee38
   rip = 0x1803c6ac8
```

## CSE common sub-expressions

```
    t1 = (v3303 ^ v3301)
    t2 = (v3305 * v3301)
    t3 = (v3316 >> 0x3c)
    t4 = (v3325 >> 0x20)
    t5 = (v3327 >> (zext<64>(extract<7:0>(v3318)) & 0x3f))
    t6 = (v3343 ^ v3341)
    t7 = (v3347 * v3341)
    t8 = (v3358 >> 0x3c)
    t9 = (v3367 >> 0x20)
   t10 = (v3369 >> (zext<64>(extract<7:0>(v3360)) & 0x3f))
   t11 = (v3334 ^ v3312)
   t12 = (v3383 * v3301)
   t13 = (v3376 ^ v3354)
   t14 = (v3394 * v3341)
   t15 = (v3390 ^ v3401)
   t16 = concat(0x0, ((v3470 == 1) ? 0x1 : 0x0))
   t17 = zext<?>(v3474)
   t18 = (v3490 ^ v3488)
   t19 = (v3492 * v3488)
   t20 = (v3503 >> 0x3c)
   t21 = (v3512 >> 0x20)
   t22 = (v3514 >> (zext<64>(extract<7:0>(v3505)) & 0x3f))
   t23 = (v3521 ^ v3499)
   t24 = (v3528 * v3488)
   t25 = (v3535 ^ v3401)
   t26 = concat(0x0, ((v3561 == 1) ? 0x1 : 0x0))
   t27 = zext<?>(v3565)
   t28 = (v3579 ^ v2813)
   t29 = (v3592 * v2813)
   t30 = (v3603 >> 0x3c)
   t31 = (v3612 >> 0x20)
   t32 = (v3614 >> (zext<64>(extract<7:0>(v3605)) & 0x3f))
   t33 = (v3621 ^ v3599)
   t34 = (v3628 * v2813)
   t35 = concat(extract<63:8>(v3639), (((v3470 == 1) ? 0x1 : 0x0) & ((v3561 == 1) ? 0x1 : 0x0)))
   t36 = concat(extract<63:8>(v3639), ((((v3470 == 1) ? 0x1 : 0x0) & ((v3561 == 1) ? 0x1 : 0x0)) & 0x1))
   t37 = (v3635 ^ v3401)
   t38 = concat(0x0, ((v3677 == 1) ? 0x1 : 0x0))
   t39 = zext<?>(v3681)
   t40 = (v3697 ^ v3695)
   t41 = (v3699 * v3695)
   t42 = (v3710 >> 0x3c)
   t43 = (v3719 >> 0x20)
   t44 = (v3721 >> (zext<64>(extract<7:0>(v3712)) & 0x3f))
   t45 = (v3728 ^ v3706)
   t46 = (v3735 * v3695)
   t47 = (v3742 ^ v3401)
   t48 = (v3772 - v3764)
   t49 = (v3782 + v3774)
   t50 = zext<?>(v3793)
   t51 = zext<?>(v3796)
   t52 = (v3784 * v3797)
   t53 = (v3815 + v3764)
   t54 = (v3866 ^ v3864)
   t55 = (v3868 * v3864)
   t56 = (v3879 >> 0x3c)
   t57 = (v3888 >> 0x20)
   t58 = (v3890 >> (zext<64>(extract<7:0>(v3881)) & 0x3f))
   t59 = (v3906 ^ v3904)
   t60 = (v3908 * v3904)
   t61 = (v3919 >> 0x3c)
   t62 = (v3928 >> 0x20)
   t63 = (v3930 >> (zext<64>(extract<7:0>(v3921)) & 0x3f))
   t64 = (v3897 ^ v3875)
   t65 = (v3944 * v3864)
   t66 = (v3937 ^ v3915)
   t67 = (v3955 * v3904)
   t68 = (v3997 - v3854)
   t69 = (v3962 ^ v3951)
   t70 = (v4031 ^ v4024)
   t71 = concat(extract<63:8>(v4024), ((v4038 == 1) ? 0x1 : 0x0))
   t72 = (v4059 ^ v4057)
   t73 = (v4061 * v4057)
   t74 = (v4072 >> 0x3c)
   t75 = (v4081 >> 0x20)
   t76 = (v4083 >> (zext<64>(extract<7:0>(v4074)) & 0x3f))
   t77 = (v4090 ^ v4068)
   t78 = (v4097 * v4057)
   t79 = (v4104 ^ v3951)
   t80 = (v4115 ^ v4108)
   t81 = concat(0x0, ((v4129 == 1) ? 0x1 : 0x0))
   t82 = (v4146 ^ v4144)
   t83 = (v4148 * v4144)
   t84 = (v4159 >> 0x3c)
   t85 = (v4168 >> 0x20)
   t86 = (v4170 >> (zext<64>(extract<7:0>(v4161)) & 0x3f))
   t87 = (v4177 ^ v4155)
   t88 = (v4184 * v4144)
   t89 = concat(extract<63:8>(v4024), (((v4038 == 1) ? 0x1 : 0x0) & ((v4129 == 1) ? 0x1 : 0x0)))
   t90 = concat(extract<63:8>(v4024), ((((v4038 == 1) ? 0x1 : 0x0) & ((v4129 == 1) ? 0x1 : 0x0)) & 0x1))
   t91 = (v4191 ^ v3951)
   t92 = (v4216 ^ v4209)
   t93 = concat(0x0, ((v4230 == 1) ? 0x1 : 0x0))
   t94 = (v3862 ^ v4252)
   t95 = (v4254 * v4252)
   t96 = (v4265 >> 0x3c)
   t97 = (v4274 >> 0x20)
   t98 = (v4276 >> (zext<64>(extract<7:0>(v4267)) & 0x3f))
   t99 = (v4283 ^ v4261)
  t100 = (v4290 * v4252)
  t101 = (v4297 ^ v3951)
  t102 = (v4301 - v3854)
  t103 = (v4308 - v4020)
  t104 = (v4324 + v4316)
  t105 = zext<?>(v4335)
  t106 = zext<?>(v4338)
  t107 = (v4326 * v4339)
  t108 = (v4020 + v4357)
  t109 = (v4511 + v3854)
  t110 = (v4521 - v4513)
  t111 = (v4814 - v3854)
  t112 = (v4816 - v4020)
  t113 = (v4824 - v4357)
  t114 = (v4832 - v4544)
  t115 = (v4848 + v4840)
  t116 = (v4513 + v4860)
  t117 = (v4873 + v4544)
  t118 = (v4889 + v4881)
  t119 = concat(extract<63:8>(v4544), 0x3c)
  t120 = zext<?>(v5142)
  t121 = concat(extract<63:8>(v5143), (((v4230 == 1) ? 0x1 : 0x0) & ((v4038 == 1) ? 0x1 : 0x0)))
  t122 = concat(0x0, (0x1 & (((v4230 == 1) ? 0x1 : 0x0) & ((v4038 == 1) ? 0x1 : 0x0))))
  t123 = zext<?>(v5160)
  t124 = zext<?>(v5163)
  t125 = (v5164 | v5135)
  t126 = zext<?>(v5203)
  t127 = concat(extract<63:8>(v5206), (((v3677 == 1) ? 0x1 : 0x0) & v3481))
  t128 = concat(extract<63:8>(v5206), ((((v3677 == 1) ? 0x1 : 0x0) & v3481) & v3418))
  t129 = zext<?>(v5223)
  t130 = zext<?>(v5226)
  t131 = (v5234 | v5171)
  t132 = (v5248 * v5053)
  t133 = extract<127:64>((zext<?>(v5248) * 0xffffffffc3090417))
  t134 = (v5063 * v5241)
  t135 = (v5257 + v5259)
  t136 = (v5255 + v5046)
  t137 = (v5263 + zext<?>(v5273))
  t138 = (v5342 | v4033)
  t139 = (v5351 - v5353)
  t140 = (v5344 | v4225)
  t141 = concat(0x0, ((v5386 == 0) ? 0x1 : 0x0))
  t142 = concat(0x0, (((v5386 == 0) ? 0x1 : 0x0) & 0x3c))
  t143 = zext<?>(v5451)
  t144 = (v5452 | v5365)
  t145 = (v5454 * v5355)
  t146 = (v5461 + v5353)
  t147 = concat(extract<63:8>(v5465), ((v3677 == 0) ? 0x1 : 0x0))
  t148 = concat(extract<63:8>(v5465), (((v3677 == 0) ? 0x1 : 0x0) | ((v3470 == 0) ? 0x1 : 0x0)))
  t149 = concat(0x1fee, ((v3561 == 0) ? 0x1 : 0x0))
  t150 = concat(0x1fee, (((v3561 == 0) ? 0x1 : 0x0) | (((v3677 == 0) ? 0x1 : 0x0) | ((v3470 == 0) ? 0x1 : 0x0))))
  t151 = zext<?>(v5528)
  t152 = zext<?>(v5535)
  t153 = zext<?>(v5543)
  t154 = zext<?>(v5546)
  t155 = zext<?>(v5563)
  t156 = zext<?>(v5566)
  t157 = zext<?>(v5576)
  t158 = zext<?>(v5621)
  t159 = zext<?>(v5626)
  t160 = zext<?>(v5634)
  t161 = zext<?>(v5642)
  t162 = zext<?>(v5711)
  t163 = zext<?>(v5724)
  t164 = zext<?>(v5746)
  t165 = (v5838 * v5747)
  t166 = -(v5846)
  t167 = (v5901 - v5897)
  t168 = (v5909 - v5846)
  t169 = (v5945 + v5897)
  t170 = (v5961 >> 0x20)
  t171 = zext<?>(v6022)
  t172 = zext<?>(v6032)
  t173 = zext<?>(v6042)
  t174 = zext<?>(v6049)
  t175 = concat(extract<63:8>(v6050), 0x0)
  t176 = concat(extract<63:8>(v6050), ((v3677 == 0) ? 0x1 : 0x0))
  t177 = concat(0x0, ((v3561 == 0) ? 0x1 : 0x0))
  t178 = concat(0x0, (((v3561 == 0) ? 0x1 : 0x0) | ((v3470 == 0) ? 0x1 : 0x0)))
  t179 = concat(extract<63:8>(v6050), (((v3677 == 0) ? 0x1 : 0x0) | (((v3561 == 0) ? 0x1 : 0x0) | ((v3470 == 0) ? 0x1 : 0x0))))
  t180 = zext<?>(v6166)
  t181 = zext<?>(v6169)
  t182 = zext<?>(v6186)
  t183 = (v6187 * v6177)
  t184 = (v6177 - v6194)
  t185 = (v6198 >> 0x20)
  t186 = zext<?>(v6227)
  t187 = zext<?>(v6265)
  t188 = zext<?>(v6282)
  t189 = zext<?>(v6291)
  t190 = zext<?>(v6304)
  t191 = (v6328 + v3746)
  t192 = (v6344 - v6318)
  t193 = (v6346 * v5747)
  t194 = (v6318 + v6354)
  t195 = (v6387 - v6354)
  t196 = (v6411 + v6395)
  t197 = (v6415 >> 0x20)
  t198 = (v6336 >> 0x30)
  t199 = zext<?>(v6449)
  t200 = (v6506 * v3797)
  t201 = (v6518 | v4007)
  t202 = (v6496 - v6514)
  t203 = (v6535 + v6527)
  t204 = (v6537 * v6520)
  t205 = (v6527 - v6545)
  t206 = (v6557 + v6549)
  t207 = (v6549 - v6567)
  t208 = (v6579 + v6571)
  t209 = (v6601 + v6514)
  t210 = (v6609 + v6545)
  t211 = (v6617 + v6567)
  t212 = (v6641 + v6633)
  t213 = (v6643 + v4932)
  t214 = concat(v6438, v6439, v6424, v6425, v6426, v6427, v6314, v6315)
  t215 = zext<?>(v6673)
  t216 = extract<63:56>(v2059)
  t217 = extract<55:48>(v2059)
  t218 = extract<47:40>(v2059)
  t219 = extract<39:32>(v2059)
  t220 = extract<31:24>(v2059)
  t221 = extract<23:16>(v2059)
  t222 = extract<15:8>(v2059)
  t223 = extract<63:56>(v2050)
  t224 = extract<55:48>(v2050)
  t225 = extract<47:40>(v2050)
  t226 = extract<39:32>(v2050)
  t227 = extract<31:24>(v2050)
  t228 = extract<23:16>(v2050)
  t229 = extract<15:8>(v2050)
  t230 = extract<63:56>(v2056)
  t231 = extract<55:48>(v2056)
  t232 = extract<47:40>(v2056)
  t233 = extract<39:32>(v2056)
  t234 = extract<31:24>(v2056)
  t235 = extract<23:16>(v2056)
  t236 = extract<15:8>(v2056)
  t237 = extract<63:56>(v2048)
  t238 = extract<55:48>(v2048)
  t239 = extract<47:40>(v2048)
  t240 = extract<39:32>(v2048)
  t241 = extract<31:24>(v2048)
  t242 = extract<23:16>(v2048)
  t243 = extract<15:8>(v2048)
  t244 = extract<63:56>(v2049)
  t245 = extract<55:48>(v2049)
  t246 = extract<47:40>(v2049)
  t247 = extract<39:32>(v2049)
  t248 = extract<31:24>(v2049)
  t249 = extract<23:16>(v2049)
  t250 = extract<15:8>(v2049)
  t251 = extract<63:56>(v2055)
  t252 = extract<55:48>(v2055)
  t253 = extract<47:40>(v2055)
  t254 = extract<39:32>(v2055)
  t255 = extract<31:24>(v2055)
  t256 = extract<23:16>(v2055)
  t257 = extract<15:8>(v2055)
  t258 = extract<63:56>(v2054)
  t259 = extract<55:48>(v2054)
  t260 = extract<47:40>(v2054)
  t261 = extract<39:32>(v2054)
  t262 = extract<31:24>(v2054)
  t263 = extract<23:16>(v2054)
  t264 = extract<15:8>(v2054)
  t265 = extract<63:56>(v2051)
  t266 = extract<55:48>(v2051)
  t267 = extract<47:40>(v2051)
  t268 = extract<39:32>(v2051)
  t269 = extract<31:24>(v2051)
  t270 = extract<23:16>(v2051)
  t271 = extract<15:8>(v2051)
  t272 = extract<63:56>(v2247)
  t273 = extract<55:48>(v2247)
  t274 = extract<47:40>(v2247)
  t275 = extract<39:32>(v2247)
  t276 = extract<31:24>(v2247)
  t277 = extract<23:16>(v2247)
  t278 = extract<15:8>(v2247)
  t279 = extract<63:56>(v2058)
  t280 = extract<55:48>(v2058)
  t281 = extract<47:40>(v2058)
  t282 = extract<39:32>(v2058)
  t283 = extract<31:24>(v2058)
  t284 = extract<23:16>(v2058)
  t285 = extract<15:8>(v2058)
  t286 = extract<63:56>(v2053)
  t287 = extract<55:48>(v2053)
  t288 = extract<47:40>(v2053)
  t289 = extract<39:32>(v2053)
  t290 = extract<31:24>(v2053)
  t291 = extract<23:16>(v2053)
  t292 = extract<15:8>(v2053)
  t293 = extract<63:56>(v2057)
  t294 = extract<55:48>(v2057)
  t295 = extract<47:40>(v2057)
  t296 = extract<39:32>(v2057)
  t297 = extract<31:24>(v2057)
  t298 = extract<23:16>(v2057)
  t299 = extract<15:8>(v2057)
  t300 = (v3448 - v3455)
  t301 = extract<31:0>(v3472)
  t302 = ((v3470 == 1) ? 0x1 : 0x0)
  t303 = ((v3470 == 0) ? 0x1 : 0x0)
  t304 = (v3539 - v3546)
  t305 = extract<31:0>(v3563)
  t306 = ((v3561 == 0) ? 0x1 : 0x0)
  t307 = extract<63:56>(v3345)
  t308 = extract<55:48>(v3345)
  t309 = extract<47:40>(v3345)
  t310 = extract<39:32>(v3345)
  t311 = extract<31:24>(v3345)
  t312 = extract<23:16>(v3345)
  t313 = extract<15:8>(v3345)
  t314 = (v3655 - v3662)
  t315 = extract<31:0>(v3679)
  t316 = ((v3677 == 1) ? 0x1 : 0x0)
  t317 = ((v3677 == 0) ? 0x1 : 0x0)
  t318 = extract<63:56>(v3746)
  t319 = extract<55:48>(v3746)
  t320 = extract<47:40>(v3746)
  t321 = extract<39:32>(v3746)
  t322 = extract<31:24>(v3746)
  t323 = extract<23:16>(v3746)
  t324 = extract<15:8>(v3746)
  t325 = ((((v3470 == 1) ? 0x1 : 0x0) & ((v3561 == 1) ? 0x1 : 0x0)) & 0x1)
  t326 = zext<?>(v3792)
  t327 = (v3793 & v3681)
  t328 = extract<63:56>(v3797)
  t329 = extract<55:48>(v3797)
  t330 = extract<47:40>(v3797)
  t331 = extract<39:32>(v3797)
  t332 = extract<31:24>(v3796)
  t333 = extract<23:16>(v3796)
  t334 = extract<15:8>(v3796)
  t335 = extract<63:56>(v4033)
  t336 = extract<55:48>(v4033)
  t337 = extract<47:40>(v4033)
  t338 = extract<39:32>(v4033)
  t339 = extract<31:24>(v4033)
  t340 = extract<23:16>(v4033)
  t341 = extract<15:8>(v4033)
  t342 = ((v4038 == 1) ? 0x1 : 0x0)
  t343 = extract<63:56>(v4124)
  t344 = extract<55:48>(v4124)
  t345 = extract<47:40>(v4124)
  t346 = extract<39:32>(v4124)
  t347 = extract<31:24>(v4124)
  t348 = extract<23:16>(v4124)
  t349 = extract<15:8>(v4124)
  t350 = extract<63:56>(v4225)
  t351 = extract<55:48>(v4225)
  t352 = extract<47:40>(v4225)
  t353 = extract<39:32>(v4225)
  t354 = extract<31:24>(v4225)
  t355 = extract<23:16>(v4225)
  t356 = extract<15:8>(v4225)
  t357 = ((v4230 == 1) ? 0x1 : 0x0)
  t358 = extract<31:0>(v4243)
  t359 = ((((v4038 == 1) ? 0x1 : 0x0) & ((v4129 == 1) ? 0x1 : 0x0)) & 0x1)
  t360 = zext<?>(v4334)
  t361 = (v4335 & extract<31:0>(v4243))
  t362 = extract<63:56>(v4339)
  t363 = extract<55:48>(v4339)
  t364 = extract<47:40>(v4339)
  t365 = extract<39:32>(v4339)
  t366 = extract<31:24>(v4338)
  t367 = extract<23:16>(v4338)
  t368 = extract<15:8>(v4338)
  t369 = extract<63:56>(v4932)
  t370 = extract<55:48>(v4932)
  t371 = extract<47:40>(v4932)
  t372 = extract<39:32>(v4932)
  t373 = extract<31:24>(v4932)
  t374 = extract<23:16>(v4932)
  t375 = extract<15:8>(v4932)
  t376 = (0x1 & (((v4230 == 1) ? 0x1 : 0x0) & ((v4038 == 1) ? 0x1 : 0x0)))
  t377 = zext<?>(v5159)
  t378 = (extract<31:0>(v4142) & v5160)
  t379 = ((((v3677 == 1) ? 0x1 : 0x0) & v3481) & v3418)
  t380 = zext<?>(v5222)
  t381 = (v5223 & extract<31:0>(v3563))
  t382 = extract<63:56>(v5271)
  t383 = extract<55:48>(v5271)
  t384 = extract<47:40>(v5271)
  t385 = extract<39:32>(v5271)
  t386 = extract<31:24>(v5271)
  t387 = extract<23:16>(v5271)
  t388 = extract<15:8>(v5271)
  t389 = extract<63:56>(v5279)
  t390 = extract<55:48>(v5279)
  t391 = extract<47:40>(v5279)
  t392 = extract<39:32>(v5279)
  t393 = extract<31:24>(v5279)
  t394 = extract<23:16>(v5279)
  t395 = extract<15:8>(v5279)
  t396 = (((v5386 == 0) ? 0x1 : 0x0) & 0x3c)
  t397 = zext<?>(v5450)
  t398 = extract<63:56>(v5465)
  t399 = extract<55:48>(v5465)
  t400 = extract<47:40>(v5465)
  t401 = extract<39:32>(v5465)
  t402 = extract<31:24>(v5465)
  t403 = extract<23:16>(v5465)
  t404 = extract<15:8>(v5465)
  t405 = (v5528 & 0x1)
  t406 = (v5528 & v5543)
  t407 = extract<31:24>(v5546)
  t408 = extract<23:16>(v5546)
  t409 = extract<15:8>(v5546)
  t410 = extract<7:0>(v5546)
  t411 = (v5543 & v5563)
  t412 = (v5563 & 0x1)
  t413 = extract<31:24>(v5576)
  t414 = extract<23:16>(v5576)
  t415 = extract<15:8>(v5576)
  t416 = extract<7:0>(v5576)
  t417 = (((v3561 == 0) ? 0x1 : 0x0) | (((v3677 == 0) ? 0x1 : 0x0) | ((v3470 == 0) ? 0x1 : 0x0)))
  t418 = zext<?>(v5620)
  t419 = (v5621 & 0x1)
  t420 = (v5626 | 0x1)
  t421 = (v5634 * 0xc3090417)
  t422 = (0xb65ec445 - v5642)
  t423 = (v5642 + 0x3cf6fbe9)
  t424 = extract<15:8>(v5724)
  t425 = extract<15:0>(v5724)
  t426 = (v5566 & v5535)
  t427 = extract<63:56>(v5747)
  t428 = extract<55:48>(v5747)
  t429 = extract<47:40>(v5747)
  t430 = extract<39:32>(v5747)
  t431 = extract<31:24>(v5746)
  t432 = extract<23:16>(v5746)
  t433 = extract<15:8>(v5746)
  t434 = extract<31:24>(v5961)
  t435 = extract<23:16>(v5961)
  t436 = extract<15:8>(v5961)
  t437 = extract<7:0>(v5961)
  t438 = extract<31:0>(v5961)
  t439 = extract<15:8>(v5976)
  t440 = extract<7:0>(v5976)
  t441 = extract<15:0>(v5976)
  t442 = (v6022 | 0x1)
  t443 = (v6032 * 0x88e2ad70)
  t444 = (0x88e2ad70 - v6042)
  t445 = extract<15:8>(v6049)
  t446 = extract<7:0>(v6049)
  t447 = extract<15:0>(v6049)
  t448 = (((v3677 == 0) ? 0x1 : 0x0) | (((v3561 == 0) ? 0x1 : 0x0) | ((v3470 == 0) ? 0x1 : 0x0)))
  t449 = zext<?>(v6165)
  t450 = (0x1 & v6166)
  t451 = (v6169 | 0x1)
  t452 = extract<31:24>(v6198)
  t453 = extract<23:16>(v6198)
  t454 = extract<15:8>(v6198)
  t455 = extract<7:0>(v6198)
  t456 = extract<31:0>(v6198)
  t457 = extract<15:8>(v6213)
  t458 = extract<7:0>(v6213)
  t459 = extract<15:0>(v6213)
  t460 = (v5546 & v5576)
  t461 = (0xc3088589 * v6227)
  t462 = (0x3cf6fbe9 + v6265)
  t463 = (0x43471198 - v6265)
  t464 = (v6291 + v6282)
  t465 = extract<15:8>(v6304)
  t466 = extract<15:0>(v6304)
  t467 = extract<31:24>(v6415)
  t468 = extract<23:16>(v6415)
  t469 = extract<15:8>(v6415)
  t470 = extract<7:0>(v6415)
  t471 = extract<31:0>(v6415)
  t472 = extract<15:8>(v6430)
  t473 = extract<7:0>(v6430)
  t474 = extract<15:0>(v6430)
  t475 = (extract<31:0>(v6442) * v6227)
  t476 = extract<15:8>(v6449)
  t477 = extract<7:0>(v6449)
  t478 = extract<15:0>(v6449)
  t479 = concat(v6221, v6222, v6207, v6208, v6209, v6210, v6059, v6060, v5984, v5985, v5970, v5971, v5972, v5973, v5742, v5743)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180e39d04: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180c26376: mov rax, qword ptr [r12 + 0x170]
    rax = v2411;

    // 0x180c26388: mov rdx, rax
    rdx = v2811;

    // 0x180c2638b: xor rdx, rsi
    rdx = v2813;

    // 0x180c26392: mov rcx, rdx
    rcx = v2824;

    // 0x180c26399: mov rdi, rdx
    rdi = v2824;

    // 0x180c263b4: mov r8, rax
    r8 = v2811;

    // 0x180c263b7: xor r8, rdx
    r8 = v2864;

    // 0x180c263be: mov rcx, r8
    rcx = v2875;

    // 0x180c263c5: mov r9, r8
    r9 = v2875;

    // 0x180c263d9: mov r11, r9
    r11 = v2915;

    // 0x180c263f8: mov r9, rax
    r9 = v2811;

    // 0x180c263fb: xor r9, r8
    r9 = v2937;

    // 0x180c26402: mov rcx, r9
    rcx = v2948;

    // 0x180c26409: mov r10, r9
    r10 = v2948;

    // 0x180c26444: mov r10, rax
    r10 = v2811;

    // 0x180c26447: xor r10, r9
    r10 = v3032;

    // 0x180c2644e: mov rcx, r10
    rcx = v3043;

    // 0x180c26455: mov r11, r10
    r11 = v3043;

    // 0x180c2645f: mov r13, qword ptr [r12 + 0x178]
    r13 = v2057;

    // 0x180c2649f: mov r9, rax
    r9 = v2811;

    // 0x180c264a2: xor r9, r8
    r9 = v3137;

    // 0x180c264a9: mov rcx, r9
    rcx = v3148;

    // 0x180c264b0: mov r10, r9
    r10 = v3148;

    // 0x180c264f5: mov r14, qword ptr [r12 + 0x1a8]
    r14 = v2752;

    // 0x180c264fd: mov rbp, r12
    rbp = v2673;

    // 0x180c26537: mov r10, r13
    r10 = v3072;

    // 0x180c2653a: xor r10, r8
    r10 = t1;

    // 0x180c2653d: imul r10, r8
    r10 = t2;

    // 0x180c26541: mov rcx, r10
    rcx = v3312;

    // 0x180c26544: shr rcx, 0x3c
    rcx = t3;

    // 0x180c26548: mov r9, r10
    r9 = v3312;

    // 0x180c2654b: shr r9, 0x20
    r9 = t4;

    // 0x180c2654f: shr r9, cl
    r9 = t5;

    // 0x180c2655c: mov rbx, r13
    rbx = v3072;

    // 0x180c2655f: mov r12, r13
    r12 = v3072;

    // 0x180c26562: xor rbx, r11
    rbx = t6;

    // 0x180c26565: imul rbx, r11
    rbx = t7;

    // 0x180c26569: mov rcx, rbx
    rcx = v3354;

    // 0x180c2656c: shr rcx, 0x3c
    rcx = t8;

    // 0x180c26570: mov rdi, rbx
    rdi = v3354;

    // 0x180c26573: shr rdi, 0x20
    rdi = t9;

    // 0x180c26577: shr rdi, cl
    rdi = t10;

    // 0x180c2657a: xor r9, r10
    r9 = t11;

    // 0x180c2657d: imul r9, r8
    r9 = t12;

    // 0x180c26581: xor rdi, rbx
    rdi = t13;

    // 0x180c26584: imul rdi, r11
    rdi = t14;

    // 0x180c2659d: sub r8, rdx
    r8 = v3421;

    // 0x180c265a8: imul r8, rcx
    r8 = v3423;

    // 0x180c265ac: xor r9, rdi
    r9 = t15;

    // 0x180c265be: sete bl
    rbx = t16;

    // 0x180c265c1: mov r13d, ebx
    r13 = t17;

    // 0x180c265d7: mov r10, r12
    r10 = v3345;

    // 0x180c265da: xor r10, r9
    r10 = t18;

    // 0x180c265dd: imul r10, r9
    r10 = t19;

    // 0x180c265e1: mov rcx, r10
    rcx = v3499;

    // 0x180c265e4: shr rcx, 0x3c
    rcx = t20;

    // 0x180c265e8: mov r11, r10
    r11 = v3499;

    // 0x180c265eb: shr r11, 0x20
    r11 = t21;

    // 0x180c265ef: shr r11, cl
    r11 = t22;

    // 0x180c265f2: xor r11, r10
    r11 = t23;

    // 0x180c265f5: imul r11, r9
    r11 = t24;

    // 0x180c265f9: xor r11, rdi
    r11 = t25;

    // 0x180c2660b: sete bl
    rbx = t26;

    // 0x180c2660e: mov r11d, ebx
    r11 = t27;

    // 0x180c2661a: mov r9, r12
    r9 = v3345;

    // 0x180c26625: xor r9, rsi
    r9 = t28;

    // 0x180c26628: imul r9, rsi
    r9 = t29;

    // 0x180c2662c: mov rcx, r9
    rcx = v3599;

    // 0x180c2662f: shr rcx, 0x3c
    rcx = t30;

    // 0x180c26633: mov r10, r9
    r10 = v3599;

    // 0x180c26636: shr r10, 0x20
    r10 = t31;

    // 0x180c2663a: shr r10, cl
    r10 = t32;

    // 0x180c2663d: xor r10, r9
    r10 = t33;

    // 0x180c26640: imul r10, rsi
    r10 = t34;

    // 0x180c26644: mov ebx, r13d
    rbx = t17;

    // 0x180c26647: and bl, r11b
    rbx = t35;

    // 0x180c2664a: and bl, r15b
    rbx = t36;

    // 0x180c2664d: xor r10, rdi
    r10 = t37;

    // 0x180c2665f: sete sil
    rsi = t38;

    // 0x180c26663: mov r11d, esi
    r11 = t39;

    // 0x180c26679: mov r9, r12
    r9 = v3345;

    // 0x180c2667c: xor r9, rsi
    r9 = t40;

    // 0x180c2667f: imul r9, rsi
    r9 = t41;

    // 0x180c26683: mov rcx, r9
    rcx = v3706;

    // 0x180c26686: shr rcx, 0x3c
    rcx = t42;

    // 0x180c2668a: mov r10, r9
    r10 = v3706;

    // 0x180c2668d: shr r10, 0x20
    r10 = t43;

    // 0x180c26691: shr r10, cl
    r10 = t44;

    // 0x180c26694: xor r10, r9
    r10 = t45;

    // 0x180c26697: imul r10, rsi
    r10 = t46;

    // 0x180c2669b: xor r10, rdi
    r10 = t47;

    // 0x180c266a6: add r8, rdx
    r8 = v3444;

    // 0x180c266a9: mov rcx, r10
    rcx = v3746;

    // 0x180c266ac: sub rcx, r8
    rcx = t48;

    // 0x180c266b9: add rdi, rcx
    rdi = t49;

    // 0x180c266bc: movzx ecx, bl
    rcx = t50;

    // 0x180c266bf: and ecx, r11d
    rcx = t51;

    // 0x180c266ca: imul rdi, rcx
    rdi = t52;

    // 0x180c266f5: add rdi, r8
    rdi = t53;

    // 0x180c266f8: mov r9, qword ptr [rbp + 0x138]
    r9 = v2053;

    // 0x180c26709: mov rsi, r9
    rsi = v3862;

    // 0x180c2670c: xor rsi, rdx
    rsi = t54;

    // 0x180c2670f: imul rsi, rdx
    rsi = t55;

    // 0x180c26713: mov rcx, rsi
    rcx = v3875;

    // 0x180c26716: shr rcx, 0x3c
    rcx = t56;

    // 0x180c2671a: mov r10, rsi
    r10 = v3875;

    // 0x180c2671d: shr r10, 0x20
    r10 = t57;

    // 0x180c26721: shr r10, cl
    r10 = t58;

    // 0x180c2672e: mov r11, r9
    r11 = v3862;

    // 0x180c26731: xor r11, r8
    r11 = t59;

    // 0x180c26734: imul r11, r8
    r11 = t60;

    // 0x180c26738: mov rcx, r11
    rcx = v3915;

    // 0x180c2673b: shr rcx, 0x3c
    rcx = t61;

    // 0x180c2673f: mov rbx, r11
    rbx = v3915;

    // 0x180c26742: shr rbx, 0x20
    rbx = t62;

    // 0x180c26746: shr rbx, cl
    rbx = t63;

    // 0x180c26749: xor r10, rsi
    r10 = t64;

    // 0x180c2674c: imul r10, rdx
    r10 = t65;

    // 0x180c26750: xor rbx, r11
    rbx = t66;

    // 0x180c26753: imul rbx, r8
    rbx = t67;

    // 0x180c26757: mov rbp, r14
    rbp = v3251;

    // 0x180c26777: sub r8, rdi
    r8 = t68;

    // 0x180c26785: imul r8, rcx
    r8 = v3999;

    // 0x180c26789: xor rbx, r10
    rbx = t69;

    // 0x180c26796: xor rcx, rbx
    rcx = t70;

    // 0x180c267a1: sete bl
    rbx = t71;

    // 0x180c267b2: mov rsi, r9
    rsi = v3862;

    // 0x180c267b5: xor rsi, rdx
    rsi = t72;

    // 0x180c267b8: imul rsi, rdx
    rsi = t73;

    // 0x180c267bc: mov rcx, rsi
    rcx = v4068;

    // 0x180c267bf: shr rcx, 0x3c
    rcx = t74;

    // 0x180c267c3: mov r11, rsi
    r11 = v4068;

    // 0x180c267c6: shr r11, 0x20
    r11 = t75;

    // 0x180c267ca: shr r11, cl
    r11 = t76;

    // 0x180c267cd: xor r11, rsi
    r11 = t77;

    // 0x180c267d0: imul r11, rdx
    r11 = t78;

    // 0x180c267d4: xor r11, r10
    r11 = t79;

    // 0x180c267e4: xor rcx, r11
    rcx = t80;

    // 0x180c267ef: sete r12b
    r12 = t81;

    // 0x180c267fd: mov r11, r9
    r11 = v3862;

    // 0x180c26800: xor r11, rdx
    r11 = t82;

    // 0x180c26803: imul r11, rdx
    r11 = t83;

    // 0x180c26807: mov rcx, r11
    rcx = v4155;

    // 0x180c2680a: shr rcx, 0x3c
    rcx = t84;

    // 0x180c2680e: mov r14, r11
    r14 = v4155;

    // 0x180c26811: shr r14, 0x20
    r14 = t85;

    // 0x180c26815: shr r14, cl
    r14 = t86;

    // 0x180c26818: xor r14, r11
    r14 = t87;

    // 0x180c2681b: imul r14, rdx
    r14 = t88;

    // 0x180c2681f: and bl, r12b
    rbx = t89;

    // 0x180c26822: and bl, r15b
    rbx = t90;

    // 0x180c26825: xor r14, r10
    r14 = t91;

    // 0x180c26834: xor rcx, r14
    rcx = t92;

    // 0x180c2683f: sete dl
    rdx = t93;

    // 0x180c26850: xor r9, r11
    r9 = t94;

    // 0x180c26853: imul r9, r11
    r9 = t95;

    // 0x180c26857: mov rcx, r9
    rcx = v4261;

    // 0x180c2685a: shr rcx, 0x3c
    rcx = t96;

    // 0x180c2685e: mov r14, r9
    r14 = v4261;

    // 0x180c26861: shr r14, 0x20
    r14 = t97;

    // 0x180c26865: shr r14, cl
    r14 = t98;

    // 0x180c26868: xor r14, r9
    r14 = t99;

    // 0x180c2686b: imul r14, r11
    r14 = t100;

    // 0x180c2686f: xor r14, r10
    r14 = t101;

    // 0x180c26872: sub r14, rdi
    r14 = t102;

    // 0x180c26875: sub r14, r8
    r14 = t103;

    // 0x180c26882: add r10, r14
    r10 = t104;

    // 0x180c26885: movzx ecx, bl
    rcx = t105;

    // 0x180c26888: and ecx, edx
    rcx = t106;

    // 0x180c26892: imul r10, rcx
    r10 = t107;

    // 0x180c268b8: mov rbx, rax
    rbx = v2811;

    // 0x180c268bb: xor rbx, r9
    rbx = v4391;

    // 0x180c268c2: mov rcx, rbx
    rcx = v4402;

    // 0x180c268c9: mov r11, rbx
    r11 = v4402;

    // 0x180c268e0: mov r14, rax
    r14 = v2811;

    // 0x180c268e3: xor r14, rbx
    r14 = v4438;

    // 0x180c268ea: mov rcx, r14
    rcx = v4449;

    // 0x180c268f1: mov r15, r14
    r15 = v4449;

    // 0x180c26911: lea r9, [r8 + r10]
    r9 = t108;

    // 0x180c26915: add r9, rdi
    r9 = t109;

    // 0x180c26922: sub r14, r9
    r14 = t110;

    // 0x180c2692d: imul r14, rcx
    r14 = v4523;

    // 0x180c26955: mov rbx, rax
    rbx = v2811;

    // 0x180c26958: xor rbx, r11
    rbx = v4581;

    // 0x180c2695f: mov rcx, rbx
    rcx = v4592;

    // 0x180c26966: mov r13, rbx
    r13 = v4592;

    // 0x180c2699a: mov rbx, rax
    rbx = v2811;

    // 0x180c2699d: xor rbx, r11
    rbx = v4665;

    // 0x180c269a4: mov rcx, rbx
    rcx = v4676;

    // 0x180c269ab: mov r13, rbx
    r13 = v4676;

    // 0x180c269e2: xor rax, r13
    rax = v4758;

    // 0x180c269e9: mov rcx, rax
    rcx = v4767;

    // 0x180c269f0: mov r11, rax
    r11 = v4767;

    // 0x180c26a04: mov rax, r11
    rax = v4807;

    // 0x180c26a07: sub rax, rdi
    rax = t111;

    // 0x180c26a0a: sub rax, r8
    rax = t112;

    // 0x180c26a0d: sub rax, r10
    rax = t113;

    // 0x180c26a10: sub rax, r14
    rax = t114;

    // 0x180c26a1d: add rcx, rax
    rcx = t115;

    // 0x180c26a20: mov rbp, qword ptr [rsp + 0x48]
    rbp = v2673;

    // 0x180c26a25: mov rax, qword ptr [rbp]
    rax = v2710;

    // 0x180c26a2e: add r9, rax
    r9 = t116;

    // 0x180c26a31: add r9, r14
    r9 = t117;

    // 0x180c26a3e: add rax, r9
    rax = t118;

    // 0x180c26a56: add rax, rcx
    rax = v4891;

    // 0x180c26a71: mov rcx, qword ptr [rbp + 0x50]
    rcx = v2234;

    // 0x180c26ac6: or rbx, rax
    rbx = v5044;

    // 0x180c26acc: mov r15, r13
    r15 = v4951;

    // 0x180c26ad9: mov r14b, byte ptr [rsp + 6]
    r14 = t119;

    // 0x180c26ae7: mov rcx, qword ptr [rsp + 0x28]
    rcx = v3966;

    // 0x180c26af9: or rax, rdi
    rax = v5099;

    // 0x180c26b07: mov eax, dword ptr [rsp + 0x34]
    rax = t120;

    // 0x180c26b0b: and al, byte ptr [rsp + 5]
    rax = t121;

    // 0x180c26b0f: and cl, al
    rcx = t122;

    // 0x180c26b11: movzx eax, cl
    rax = t123;

    // 0x180c26b14: and r12d, eax
    r12 = t124;

    // 0x180c26b17: or r12, rdi
    r12 = t125;

    // 0x180c26b2a: mov ecx, dword ptr [rsp + 8]
    rcx = t126;

    // 0x180c26b2e: mov edx, ecx
    rdx = t126;

    // 0x180c26b30: and dl, byte ptr [rsp + 0xc]
    rdx = t127;

    // 0x180c26b34: and dl, byte ptr [rsp + 0x24]
    rdx = t128;

    // 0x180c26b38: movzx edi, dl
    rdi = t129;

    // 0x180c26b3b: and edi, dword ptr [rsp + 0x18]
    rdi = t130;

    // 0x180c26b3f: or rdi, rax
    rdi = v5227;

    // 0x180c26b42: or rdi, r12
    rdi = t131;

    // 0x180c26b45: mov rax, rdi
    rax = v5241;

    // 0x180c26b48: mul rsi
    rax = t132;
    rdx = t133;

    // 0x180c26b4b: mov rcx, rax
    rcx = v5250;

    // 0x180c26b4e: mov rsi, rdx
    rsi = v5251;

    // 0x180c26b51: imul r15, rdi
    r15 = t134;

    // 0x180c26b55: add rsi, r15
    rsi = t135;

    // 0x180c26b58: add rcx, rbx
    rcx = t136;

    // 0x180c26b5b: adc rsi, r13
    rsi = t137;

    // 0x180c26b5e: mov r13, qword ptr [rsp + 0x80]
    r13 = v4985;

    // 0x180c26b66: sub r10, r13
    r10 = v4957;

    // 0x180c26b69: mov rbx, qword ptr [rsp + 0x88]
    rbx = v4972;

    // 0x180c26b71: sbb r8, rbx
    r8 = v4955;

    // 0x180c26b78: mov rax, rdi
    rax = v5241;

    // 0x180c26b7e: add rdx, r8
    rdx = v5307;

    // 0x180c26b81: add rax, r13
    rax = v5287;

    // 0x180c26b87: mov r10, qword ptr [rsp + 0x98]
    r10 = v4124;

    // 0x180c26b8f: or r10, qword ptr [rsp + 0xa0]
    r10 = t138;

    // 0x180c26b97: mov r8, qword ptr [rsp + 0xa8]
    r8 = v3345;

    // 0x180c26b9f: mov r9, qword ptr [rsp + 0x40]
    r9 = v5031;

    // 0x180c26ba4: sub r8, r9
    r8 = t139;

    // 0x180c26ba7: mov rdi, qword ptr [rsp + 0x68]
    rdi = v4901;

    // 0x180c26bac: or rdi, qword ptr [rsp + 0x70]
    rdi = v4531;

    // 0x180c26bb5: or r14b, bl
    r14 = t119;

    // 0x180c26bb8: or r10, qword ptr [rsp + 0x90]
    r10 = t140;

    // 0x180c26bc0: mov r12, qword ptr [rsp + 0x48]
    r12 = v2673;

    // 0x180c26bd9: setne al
    rax = t141;

    // 0x180c26bdc: or al, bl
    rax = t141;

    // 0x180c26bde: and al, r14b
    rax = t142;

    // 0x180c26be1: movzx eax, al
    rax = t143;

    // 0x180c26be4: or rax, rdi
    rax = t144;

    // 0x180c26be7: imul rax, r8
    rax = t145;

    // 0x180c26beb: add rax, r9
    rax = t146;

    // 0x180c26bf6: mov al, byte ptr [rsp + 1]
    rax = t147;

    // 0x180c26bfa: or al, byte ptr [rsp + 3]
    rax = t148;

    // 0x180c26c00: or dl, byte ptr [rsp + 2]
    rdx = t149;

    // 0x180c26c04: or dl, al
    rdx = t150;

    // 0x180c26c0c: mov r8, qword ptr [rsp + 0x28]
    r8 = v3966;

    // 0x180c26c15: mov eax, dword ptr [rsp + 8]
    rax = t151;

    // 0x180c26c19: mov esi, eax
    rsi = t151;

    // 0x180c26c1f: and esi, ebx
    rsi = t152;

    // 0x180c26c21: mov edi, dword ptr [rsp + 0x18]
    rdi = t153;

    // 0x180c26c25: and eax, edi
    rax = t154;

    // 0x180c26c2b: mov eax, edi
    rax = t153;

    // 0x180c26c2d: mov edi, dword ptr [rsp + 0xc]
    rdi = t155;

    // 0x180c26c31: and eax, edi
    rax = t156;

    // 0x180c26c33: mov rbp, rax
    rbp = v5567;

    // 0x180c26c36: and edi, ebx
    rdi = t157;

    // 0x180c26c3c: mov rax, r8
    rax = v5521;

    // 0x180c26c4e: movzx edi, dl
    rdi = t158;

    // 0x180c26c51: mov edx, edi
    rdx = t158;

    // 0x180c26c53: and edx, ebx
    rdx = t159;

    // 0x180c26c55: or edx, eax
    rdx = t160;

    // 0x180c26c57: imul edx, ecx
    rdx = t161;

    // 0x180c26c89: mov rax, r9
    rax = v5353;

    // 0x180c26c8f: sub r8d, edx
    r8 = t162;

    // 0x180c26c96: add edx, eax
    rdx = t163;

    // 0x180c26c98: add r8d, edx
    r8 = t163;

    // 0x180c26ca4: and ebp, esi
    rbp = t164;

    // 0x180c26cab: mov r8, r9
    r8 = v5353;

    // 0x180c26cae: mov rax, qword ptr [rsp + 0x58]
    rax = v4998;

    // 0x180c26ccd: mov r10, qword ptr [rsp + 0xe0]
    r10 = v3229;

    // 0x180c26ceb: mov r9, r13
    r9 = v5287;

    // 0x180c26cf2: lea r11, [rcx + r10]
    r11 = v5776;

    // 0x180c26cf9: mov r13, r9
    r13 = v5814;

    // 0x180c26cfc: mov rax, qword ptr [rsp + 0x78]
    rax = v3431;

    // 0x180c26d01: imul r13, rax
    r13 = v5822;

    // 0x180c26d05: sub r8, r10
    r8 = v5778;

    // 0x180c26d0b: imul r8, qword ptr [rsp + 0x18]
    r8 = t165;

    // 0x180c26d14: sub r9, r8
    r9 = t166;

    // 0x180c26d2b: imul r9, qword ptr [rsp + 0x50]
    r9 = v5858;

    // 0x180c26d34: sub r15, r9
    r15 = t167;

    // 0x180c26d37: sub r15, r8
    r15 = t168;

    // 0x180c26d3e: add r10, rcx
    r10 = v5776;

    // 0x180c26d44: add r10, r8
    r10 = v5846;

    // 0x180c26d47: add r10, r9
    r10 = t169;

    // 0x180c26d4a: add r10, r15
    r10 = v5953;

    // 0x180c26d55: shr r10, 0x20
    r10 = t170;

    // 0x180c26d62: mov r14, qword ptr [rsp + 0xe8]
    r14 = v3212;

    // 0x180c26d6d: mov r8, qword ptr [rsp + 0xf0]
    r8 = v3108;

    // 0x180c26d75: or r14, r8
    r14 = v5988;

    // 0x180c26d78: mov r11, qword ptr [rsp + 0xf8]
    r11 = v3019;

    // 0x180c26d86: and edi, r8d
    rdi = t171;

    // 0x180c26d89: mov r15, qword ptr [rsp + 0x28]
    r15 = v5602;

    // 0x180c26d8e: or edi, r15d
    rdi = t172;

    // 0x180c26d91: mov rbx, qword ptr [rsp + 0x58]
    rbx = v4998;

    // 0x180c26d96: imul edi, ebx
    rdi = t173;

    // 0x180c26d99: mov r10, rbx
    r10 = v6040;

    // 0x180c26d9c: sub ebx, edi
    rbx = t174;

    // 0x180c26da7: or r11, rax
    r11 = v6006;

    // 0x180c26daa: or r14, r11
    r14 = v5999;

    // 0x180c26db7: mov r9, qword ptr [rsp + 0x60]
    r9 = v4860;

    // 0x180c26dc7: mov r13, qword ptr [rsp + 0x40]
    r13 = v5031;

    // 0x180c26dd3: mov bl, byte ptr [rsp + 4]
    rbx = t175;

    // 0x180c26dd7: or bl, byte ptr [rsp + 1]
    rbx = t176;

    // 0x180c26ddb: mov al, byte ptr [rsp + 2]
    rax = t177;

    // 0x180c26ddf: or al, byte ptr [rsp + 3]
    rax = t178;

    // 0x180c26de3: or bl, al
    rbx = t179;

    // 0x180c26def: imul rcx, r14
    rcx = v6151;

    // 0x180c26df6: movzx ebx, bl
    rbx = t180;

    // 0x180c26df9: and r8d, ebx
    r8 = t181;

    // 0x180c26e00: mov rbp, qword ptr [rsp + 0x50]
    rbp = v5099;

    // 0x180c26e05: or r8d, ebp
    r8 = t182;

    // 0x180c26e08: imul r8, r10
    r8 = t183;

    // 0x180c26e0c: sub r10, r8
    r10 = t184;

    // 0x180c26e17: shr r10, 0x20
    r10 = t185;

    // 0x180c26e24: mov eax, dword ptr [rsp + 8]
    rax = t154;

    // 0x180c26e28: and eax, dword ptr [rsp + 0xc]
    rax = t186;

    // 0x180c26e2c: mov r14, qword ptr [rsp + 0xb0]
    r14 = v4959;

    // 0x180c26e4c: imul ebx, eax
    rbx = t187;

    // 0x180c26e4f: mov r11d, eax
    r11 = t186;

    // 0x180c26e58: add r13d, ebx
    r13 = t188;

    // 0x180c26e5b: sub r8d, ebx
    r8 = t189;

    // 0x180c26e5e: imul r8d, r15d
    r8 = t189;

    // 0x180c26e62: add r8d, r13d
    r8 = t190;

    // 0x180c26e7e: add rdi, qword ptr [rsp + 0xd0]
    rdi = t191;

    // 0x180c26e86: mov r8, rdi
    r8 = v6336;

    // 0x180c26e89: sub r8, rcx
    r8 = t192;

    // 0x180c26e8c: imul r8, qword ptr [rsp + 0x18]
    r8 = t193;

    // 0x180c26e92: mov r9, qword ptr [rsp + 0x78]
    r9 = v3431;

    // 0x180c26eae: add rcx, r8
    rcx = t194;

    // 0x180c26eb1: sub r10, r8
    r10 = t195;

    // 0x180c26eb4: imul r10, rbp
    r10 = v6403;

    // 0x180c26eb8: add r10, rcx
    r10 = t196;

    // 0x180c26ec3: shr r10, 0x20
    r10 = t197;

    // 0x180c26ed0: shr rdi, 0x30
    rdi = t198;

    // 0x180c26ed4: imul edi, r11d
    rdi = t199;

    // 0x180c26f0a: add rax, rsi
    rax = v6482;

    // 0x180c26f0d: imul rax, r9
    rax = v6484;

    // 0x180c26f21: imul rcx, qword ptr [rsp + 0xd8]
    rcx = t200;

    // 0x180c26f2a: mov r8, qword ptr [rsp + 0xc0]
    r8 = v4339;

    // 0x180c26f32: or r8, qword ptr [rsp + 0xc8]
    r8 = t201;

    // 0x180c26f3a: sub rsi, rcx
    rsi = t202;

    // 0x180c26f47: add rdi, rsi
    rdi = t203;

    // 0x180c26f4a: imul rdi, r8
    rdi = t204;

    // 0x180c26f4e: sub rsi, rdi
    rsi = t205;

    // 0x180c26f5b: add r8, rsi
    r8 = t206;

    // 0x180c26f5e: imul r8, qword ptr [rsp + 0x70]
    r8 = v6559;

    // 0x180c26f64: sub rsi, r8
    rsi = t207;

    // 0x180c26f71: add r9, rsi
    r9 = t208;

    // 0x180c26f74: imul r9, qword ptr [rsp + 0x68]
    r9 = 0x0;

    // 0x180c26f7a: add rdx, r14
    rdx = v6235;

    // 0x180c26f80: add rdx, rcx
    rdx = t209;

    // 0x180c26f83: add rdx, rdi
    rdx = t210;

    // 0x180c26f86: add rdx, r8
    rdx = t211;

    // 0x180c26f89: add rdx, r9
    rdx = v6625;

    // 0x180c26f96: add rax, rdx
    rax = t212;

    // 0x180c26f99: add rax, qword ptr [rsp + 0xb8]
    rax = t213;

    // 0x180c26fa8: pop rbp
    rbp = v2057;
    rsp = 0x7fff001fee38;

    // 0x1803c6ab7: mov rbp, qword ptr [r12 + 0x1a8]
    rbp = t214;

    // 0x1803c6abf: movups xmm0, xmmword ptr [r12 + 0x198]
    zmm0 = t215;

    // 0x1803b813b: call 0x180390136
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0x81;
    *(uint64_t*)0x7fff001fee38 = 0x1803b8140;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t216;
    *(uint8_t*)0x7fff001fee4e = t217;
    *(uint8_t*)0x7fff001fee4d = t218;
    *(uint8_t*)0x7fff001fee4c = t219;
    *(uint8_t*)0x7fff001fee4b = t220;
    *(uint8_t*)0x7fff001fee4a = t221;
    *(uint8_t*)0x7fff001fee49 = t222;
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
    *(uint128_t*)0x7fff001fee58 = 0x0;

    // 0x180390149: movups xmmword ptr [rsp + 0x30], xmm3
    *(uint128_t*)0x7fff001fee68 = 0x0;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t223;
    *(uint8_t*)0x7fff001fee7e = t224;
    *(uint8_t*)0x7fff001fee7d = t225;
    *(uint8_t*)0x7fff001fee7c = t226;
    *(uint8_t*)0x7fff001fee7b = t227;
    *(uint8_t*)0x7fff001fee7a = t228;
    *(uint8_t*)0x7fff001fee79 = t229;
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
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t230;
    *(uint8_t*)0x7fff001fee26 = t231;
    *(uint8_t*)0x7fff001fee25 = t232;
    *(uint8_t*)0x7fff001fee24 = t233;
    *(uint8_t*)0x7fff001fee23 = t234;
    *(uint8_t*)0x7fff001fee22 = t235;
    *(uint8_t*)0x7fff001fee21 = t236;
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
    *(uint8_t*)0x7fff001feebf = t237;
    *(uint8_t*)0x7fff001feebe = t238;
    *(uint8_t*)0x7fff001feebd = t239;
    *(uint8_t*)0x7fff001feebc = t240;
    *(uint8_t*)0x7fff001feebb = t241;
    *(uint8_t*)0x7fff001feeba = t242;
    *(uint8_t*)0x7fff001feeb9 = t243;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t244;
    *(uint8_t*)0x7fff001feec6 = t245;
    *(uint8_t*)0x7fff001feec5 = t246;
    *(uint8_t*)0x7fff001feec4 = t247;
    *(uint8_t*)0x7fff001feec3 = t248;
    *(uint8_t*)0x7fff001feec2 = t249;
    *(uint8_t*)0x7fff001feec1 = t250;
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
    *(uint8_t*)0x7fff001feee7 = t251;
    *(uint8_t*)0x7fff001feee6 = t252;
    *(uint8_t*)0x7fff001feee5 = t253;
    *(uint8_t*)0x7fff001feee4 = t254;
    *(uint8_t*)0x7fff001feee3 = t255;
    *(uint8_t*)0x7fff001feee2 = t256;
    *(uint8_t*)0x7fff001feee1 = t257;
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
    *(uint8_t*)0x7fff001feeff = t258;
    *(uint8_t*)0x7fff001feefe = t259;
    *(uint8_t*)0x7fff001feefd = t260;
    *(uint8_t*)0x7fff001feefc = t261;
    *(uint8_t*)0x7fff001feefb = t262;
    *(uint8_t*)0x7fff001feefa = t263;
    *(uint8_t*)0x7fff001feef9 = t264;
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
    *(uint8_t*)0x7fff001fef0f = t265;
    *(uint8_t*)0x7fff001fef0e = t266;
    *(uint8_t*)0x7fff001fef0d = t267;
    *(uint8_t*)0x7fff001fef0c = t268;
    *(uint8_t*)0x7fff001fef0b = t269;
    *(uint8_t*)0x7fff001fef0a = t270;
    *(uint8_t*)0x7fff001fef09 = t271;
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
    *(uint8_t*)0x7fff001fef37 = t272;
    *(uint8_t*)0x7fff001fef36 = t273;
    *(uint8_t*)0x7fff001fef35 = t274;
    *(uint8_t*)0x7fff001fef34 = t275;
    *(uint8_t*)0x7fff001fef33 = t276;
    *(uint8_t*)0x7fff001fef32 = t277;
    *(uint8_t*)0x7fff001fef31 = t278;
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
    *(uint8_t*)0x7fff001fef67 = t279;
    *(uint8_t*)0x7fff001fef66 = t280;
    *(uint8_t*)0x7fff001fef65 = t281;
    *(uint8_t*)0x7fff001fef64 = t282;
    *(uint8_t*)0x7fff001fef63 = t283;
    *(uint8_t*)0x7fff001fef62 = t284;
    *(uint8_t*)0x7fff001fef61 = t285;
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
    *(uint8_t*)0x7fff001fef7f = t286;
    *(uint8_t*)0x7fff001fef7e = t287;
    *(uint8_t*)0x7fff001fef7d = t288;
    *(uint8_t*)0x7fff001fef7c = t289;
    *(uint8_t*)0x7fff001fef7b = t290;
    *(uint8_t*)0x7fff001fef7a = t291;
    *(uint8_t*)0x7fff001fef79 = t292;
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
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint8_t*)0x7fff001fef98 = 0x0;
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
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
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t293;
    *(uint8_t*)0x7fff001fefbe = t294;
    *(uint8_t*)0x7fff001fefbd = t295;
    *(uint8_t*)0x7fff001fefbc = t296;
    *(uint8_t*)0x7fff001fefbb = t297;
    *(uint8_t*)0x7fff001fefba = t298;
    *(uint8_t*)0x7fff001fefb9 = t299;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint8_t*)0x7fff001fefc8 = 0x0;
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x180390239: mov qword ptr [rsp + 0x198], r10
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint64_t*)0x7fff001fefd0 = 0x0;

    // 0x1803b814a: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180e39d15: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180e39d20: movups xmmword ptr [r12 + 0x198], xmm0
    *(uint128_t*)0x7fff001fefd8 = 0xc732513f88e2ad70af70a6523cf6fbe9;

    // 0x180e39d36: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v2752;

    // 0x180c2636e: push rbp
    *(uint8_t*)0x7fff001fee37 = t293;
    *(uint8_t*)0x7fff001fee36 = t294;
    *(uint8_t*)0x7fff001fee35 = t295;
    *(uint8_t*)0x7fff001fee34 = t296;
    *(uint8_t*)0x7fff001fee33 = t297;
    *(uint8_t*)0x7fff001fee32 = t298;
    *(uint8_t*)0x7fff001fee31 = t299;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180c263dc: mov qword ptr [rsp + 0x100], r9
    *(uint8_t*)0x7fff001fee2f = 0x39;
    *(uint8_t*)0x7fff001fee2e = 0x25;
    *(uint8_t*)0x7fff001fee2d = 0x19;
    *(uint8_t*)0x7fff001fee2c = 0xe6;
    *(uint8_t*)0x7fff001fee2b = 0xf2;
    *(uint8_t*)0x7fff001fee2a = 0x6e;
    *(uint8_t*)0x7fff001fee29 = 0xe0;
    *(uint64_t*)0x7fff001fee28 = v2915;

    // 0x180c26432: mov qword ptr [rsp + 0xf8], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v3019;

    // 0x180c26485: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v3108;

    // 0x180c264d0: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x70bcf58e11b9f2b1;

    // 0x180c264d7: mov qword ptr [rsp + 0xe8], rdi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v3212;

    // 0x180c264e9: mov qword ptr [rsp + 0xe0], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v3229;

    // 0x180c26500: mov qword ptr [rsp + 0x48], r12
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x7f;
    *(uint8_t*)0x7fff001fed74 = 0xff;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x1f;
    *(uint8_t*)0x7fff001fed71 = 0xee;
    *(uint64_t*)0x7fff001fed70 = v2673;

    // 0x180c2650f: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xa81b8e0fc153a2c5;

    // 0x180c26512: setb byte ptr [rsp + 4]
    *(uint8_t*)0x7fff001fed2c = 0x0;

    // 0x180c26523: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xa81b8e0fc153a2c6;

    // 0x180c2658e: mov dword ptr [rsp + 0x24], r15d
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x1;
    *(uint32_t*)0x7fff001fed4c = 0x1;

    // 0x180c265a3: mov qword ptr [rsp + 0x78], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v3431;

    // 0x180c265bb: cmp r9, rcx
    *(bytes<0>*)<sym> = t300;

    // 0x180c265c1: mov r13d, ebx
    *(bytes<0>*)<sym> = t301;

    // 0x180c265c4: mov dword ptr [rsp + 0xc], ebx
    *(uint8_t*)0x7fff001fed34 = t302;
    *(uint32_t*)0x7fff001fed34 = t301;

    // 0x180c265c8: setne byte ptr [rsp + 3]
    *(uint8_t*)0x7fff001fed2b = t303;
    *(uint8_t*)0x7fff001fed2b = t303;

    // 0x180c26608: cmp r11, rcx
    *(bytes<0>*)<sym> = t304;

    // 0x180c2660e: mov r11d, ebx
    *(bytes<0>*)<sym> = t305;

    // 0x180c26611: mov dword ptr [rsp + 0x18], ebx
    *(uint32_t*)0x7fff001fed40 = t305;

    // 0x180c26615: setne byte ptr [rsp + 2]
    *(uint8_t*)0x7fff001fed2a = t306;
    *(uint8_t*)0x7fff001fed2a = t306;

    // 0x180c2661d: mov qword ptr [rsp + 0xa8], r12
    *(uint8_t*)0x7fff001fedd7 = t307;
    *(uint8_t*)0x7fff001fedd6 = t308;
    *(uint8_t*)0x7fff001fedd5 = t309;
    *(uint8_t*)0x7fff001fedd4 = t310;
    *(uint8_t*)0x7fff001fedd3 = t311;
    *(uint8_t*)0x7fff001fedd2 = t312;
    *(uint8_t*)0x7fff001fedd1 = t313;
    *(uint64_t*)0x7fff001fedd0 = v3345;

    // 0x180c2665c: cmp r10, rcx
    *(bytes<0>*)<sym> = t314;

    // 0x180c26663: mov r11d, esi
    *(bytes<0>*)<sym> = t315;

    // 0x180c26666: mov dword ptr [rsp + 8], esi
    *(uint8_t*)0x7fff001fed30 = t316;
    *(uint32_t*)0x7fff001fed30 = t315;

    // 0x180c2666a: setne byte ptr [rsp + 1]
    *(uint8_t*)0x7fff001fed29 = t317;
    *(uint8_t*)0x7fff001fed29 = t317;

    // 0x180c2669e: mov qword ptr [rsp + 0xd0], r10
    *(uint8_t*)0x7fff001fedff = t318;
    *(uint8_t*)0x7fff001fedfe = t319;
    *(uint8_t*)0x7fff001fedfd = t320;
    *(uint8_t*)0x7fff001fedfc = t321;
    *(uint8_t*)0x7fff001fedfb = t322;
    *(uint8_t*)0x7fff001fedfa = t323;
    *(uint8_t*)0x7fff001fedf9 = t324;
    *(uint64_t*)0x7fff001fedf8 = v3746;

    // 0x180c266bc: movzx ecx, bl
    *(bytes<0>*)<sym> = t325;
    *(bytes<0>*)<sym> = t326;

    // 0x180c266bf: and ecx, r11d
    *(bytes<0>*)<sym> = t327;

    // 0x180c266c2: mov qword ptr [rsp + 0xd8], rcx
    *(uint8_t*)0x7fff001fee07 = t328;
    *(uint8_t*)0x7fff001fee06 = t329;
    *(uint8_t*)0x7fff001fee05 = t330;
    *(uint8_t*)0x7fff001fee04 = t331;
    *(uint8_t*)0x7fff001fee03 = t332;
    *(uint8_t*)0x7fff001fee02 = t333;
    *(uint8_t*)0x7fff001fee01 = t334;
    *(uint64_t*)0x7fff001fee00 = v3797;

    // 0x180c266d8: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x6e99b2a9ce005e11;

    // 0x180c266db: setb byte ptr [rsp + 7]
    *(uint8_t*)0x7fff001fed2f = 0x0;

    // 0x180c266ec: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x6e99b2a9ce005e12;

    // 0x180c2675f: mov byte ptr [rsp + 6], cl
    *(uint8_t*)0x7fff001fed2e = 0x3c;

    // 0x180c26768: mov dword ptr [rsp + 0x38], r15d
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint8_t*)0x7fff001fed60 = 0x1;
    *(uint32_t*)0x7fff001fed60 = 0x1;

    // 0x180c2677d: mov qword ptr [rsp + 0xc8], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v4007;

    // 0x180c26799: mov qword ptr [rsp + 0xa0], rcx
    *(uint8_t*)0x7fff001fedcf = t335;
    *(uint8_t*)0x7fff001fedce = t336;
    *(uint8_t*)0x7fff001fedcd = t337;
    *(uint8_t*)0x7fff001fedcc = t338;
    *(uint8_t*)0x7fff001fedcb = t339;
    *(uint8_t*)0x7fff001fedca = t340;
    *(uint8_t*)0x7fff001fedc9 = t341;
    *(uint64_t*)0x7fff001fedc8 = v4033;

    // 0x180c267a4: mov byte ptr [rsp + 5], bl
    *(uint8_t*)0x7fff001fed2d = t342;
    *(uint8_t*)0x7fff001fed2d = t342;

    // 0x180c267e7: mov qword ptr [rsp + 0x98], rcx
    *(uint8_t*)0x7fff001fedc7 = t343;
    *(uint8_t*)0x7fff001fedc6 = t344;
    *(uint8_t*)0x7fff001fedc5 = t345;
    *(uint8_t*)0x7fff001fedc4 = t346;
    *(uint8_t*)0x7fff001fedc3 = t347;
    *(uint8_t*)0x7fff001fedc2 = t348;
    *(uint8_t*)0x7fff001fedc1 = t349;
    *(uint64_t*)0x7fff001fedc0 = v4124;

    // 0x180c26837: mov qword ptr [rsp + 0x90], rcx
    *(uint8_t*)0x7fff001fedbf = t350;
    *(uint8_t*)0x7fff001fedbe = t351;
    *(uint8_t*)0x7fff001fedbd = t352;
    *(uint8_t*)0x7fff001fedbc = t353;
    *(uint8_t*)0x7fff001fedbb = t354;
    *(uint8_t*)0x7fff001fedba = t355;
    *(uint8_t*)0x7fff001fedb9 = t356;
    *(uint64_t*)0x7fff001fedb8 = v4225;

    // 0x180c26842: mov dword ptr [rsp + 0x34], edx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = t357;
    *(uint32_t*)0x7fff001fed5c = t358;

    // 0x180c26885: movzx ecx, bl
    *(bytes<0>*)<sym> = t359;
    *(bytes<0>*)<sym> = t360;

    // 0x180c26888: and ecx, edx
    *(bytes<0>*)<sym> = t361;

    // 0x180c2688a: mov qword ptr [rsp + 0xc0], rcx
    *(uint8_t*)0x7fff001fedef = t362;
    *(uint8_t*)0x7fff001fedee = t363;
    *(uint8_t*)0x7fff001feded = t364;
    *(uint8_t*)0x7fff001fedec = t365;
    *(uint8_t*)0x7fff001fedeb = t366;
    *(uint8_t*)0x7fff001fedea = t367;
    *(uint8_t*)0x7fff001fede9 = t368;
    *(uint64_t*)0x7fff001fede8 = v4339;

    // 0x180c268a2: mov qword ptr [rsp + 0x28], rbp
    *(uint64_t*)0x7fff001fed50 = v3966;

    // 0x180c268a7: cmp rbp, rcx
    *(bytes<0>*)<sym> = 0xe7d0326923ab9c8;

    // 0x180c2690a: mov dword ptr [rsp + 0x10], esi
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint8_t*)0x7fff001fed38 = 0x1;
    *(uint32_t*)0x7fff001fed38 = 0x1;

    // 0x180c26928: mov qword ptr [rsp + 0x70], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v4531;

    // 0x180c26940: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x1b47e63e8e865a91;

    // 0x180c26947: mov dword ptr [rsp + 0x14], esi
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint32_t*)0x7fff001fed3c = 0x0;

    // 0x180c26986: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xb716fbe0940f995f;

    // 0x180c2698c: mov dword ptr [rsp + 0x20], edx
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint8_t*)0x7fff001fed48 = 0x0;
    *(uint32_t*)0x7fff001fed48 = 0x0;

    // 0x180c269d2: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x99e170cf054446d1;

    // 0x180c26a29: mov qword ptr [rsp + 0x60], rax
    *(uint8_t*)0x7fff001fed8f = 0xc;
    *(uint8_t*)0x7fff001fed8e = 0xf4;
    *(uint8_t*)0x7fff001fed8d = 0x5e;
    *(uint8_t*)0x7fff001fed8c = 0x73;
    *(uint8_t*)0x7fff001fed8b = 0xbf;
    *(uint8_t*)0x7fff001fed8a = 0x1f;
    *(uint8_t*)0x7fff001fed89 = 0xb;
    *(uint64_t*)0x7fff001fed88 = v4860;

    // 0x180c26a49: mov dword ptr [rsp + 0x3c], edx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint32_t*)0x7fff001fed64 = 0x0;

    // 0x180c26a4d: mov qword ptr [rsp + 0x68], rsi
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v4901;

    // 0x180c26a59: mov qword ptr [rsp + 0xb8], rax
    *(uint8_t*)0x7fff001fede7 = t369;
    *(uint8_t*)0x7fff001fede6 = t370;
    *(uint8_t*)0x7fff001fede5 = t371;
    *(uint8_t*)0x7fff001fede4 = t372;
    *(uint8_t*)0x7fff001fede3 = t373;
    *(uint8_t*)0x7fff001fede2 = t374;
    *(uint8_t*)0x7fff001fede1 = t375;
    *(uint64_t*)0x7fff001fede0 = v4932;

    // 0x180c26a75: mov qword ptr [rsp + 0xb0], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x1;
    *(uint8_t*)0x7fff001feddb = 0x7f;
    *(uint8_t*)0x7fff001fedda = 0xff;
    *(uint8_t*)0x7fff001fedd9 = 0xb6;
    *(uint64_t*)0x7fff001fedd8 = v4959;

    // 0x180c26a84: mov qword ptr [rsp + 0x88], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v4972;

    // 0x180c26a93: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v4985;

    // 0x180c26aa2: mov qword ptr [rsp + 0x58], rcx
    *(uint8_t*)0x7fff001fed87 = 0xc7;
    *(uint8_t*)0x7fff001fed86 = 0x32;
    *(uint8_t*)0x7fff001fed85 = 0x51;
    *(uint8_t*)0x7fff001fed84 = 0x3f;
    *(uint8_t*)0x7fff001fed83 = 0x88;
    *(uint8_t*)0x7fff001fed82 = 0xe2;
    *(uint8_t*)0x7fff001fed81 = 0xad;
    *(uint64_t*)0x7fff001fed80 = v4998;

    // 0x180c26aa7: mov qword ptr [rbp], rax
    *(uint8_t*)0x7fff001fee47 = t369;
    *(uint8_t*)0x7fff001fee46 = t370;
    *(uint8_t*)0x7fff001fee45 = t371;
    *(uint8_t*)0x7fff001fee44 = t372;
    *(uint8_t*)0x7fff001fee43 = t373;
    *(uint8_t*)0x7fff001fee42 = t374;
    *(uint8_t*)0x7fff001fee41 = t375;
    *(uint64_t*)0x7fff001fee40 = v4932;

    // 0x180c26abf: mov qword ptr [rsp + 0x40], rcx
    *(uint8_t*)0x7fff001fed6f = 0xaf;
    *(uint8_t*)0x7fff001fed6e = 0x70;
    *(uint8_t*)0x7fff001fed6d = 0xa6;
    *(uint8_t*)0x7fff001fed6c = 0x52;
    *(uint8_t*)0x7fff001fed6b = 0x3c;
    *(uint8_t*)0x7fff001fed6a = 0xf6;
    *(uint8_t*)0x7fff001fed69 = 0xfb;
    *(uint64_t*)0x7fff001fed68 = v5031;

    // 0x180c26af4: mov qword ptr [rsp + 0x50], rdi
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v5099;

    // 0x180c26b07: mov eax, dword ptr [rsp + 0x34]
    *(bytes<0>*)<sym> = t358;

    // 0x180c26b11: movzx eax, cl
    *(bytes<0>*)<sym> = t376;
    *(bytes<0>*)<sym> = t377;

    // 0x180c26b14: and r12d, eax
    *(bytes<0>*)<sym> = t378;

    // 0x180c26b2a: mov ecx, dword ptr [rsp + 8]
    *(bytes<0>*)<sym> = t315;

    // 0x180c26b38: movzx edi, dl
    *(bytes<0>*)<sym> = t379;
    *(bytes<0>*)<sym> = t380;

    // 0x180c26b3b: and edi, dword ptr [rsp + 0x18]
    *(bytes<0>*)<sym> = t381;

    // 0x180c26bc5: mov qword ptr [r12 + 0x18], rcx
    *(uint8_t*)0x7fff001fee5f = t382;
    *(uint8_t*)0x7fff001fee5e = t383;
    *(uint8_t*)0x7fff001fee5d = t384;
    *(uint8_t*)0x7fff001fee5c = t385;
    *(uint8_t*)0x7fff001fee5b = t386;
    *(uint8_t*)0x7fff001fee5a = t387;
    *(uint8_t*)0x7fff001fee59 = t388;
    *(uint64_t*)0x7fff001fee58 = v5271;

    // 0x180c26bca: mov qword ptr [r12 + 0x20], rsi
    *(uint8_t*)0x7fff001fee67 = t389;
    *(uint8_t*)0x7fff001fee66 = t390;
    *(uint8_t*)0x7fff001fee65 = t391;
    *(uint8_t*)0x7fff001fee64 = t392;
    *(uint8_t*)0x7fff001fee63 = t393;
    *(uint8_t*)0x7fff001fee62 = t394;
    *(uint8_t*)0x7fff001fee61 = t395;
    *(uint64_t*)0x7fff001fee60 = v5279;

    // 0x180c26bcf: mov qword ptr [r12 + 0x28], rax
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x0;
    *(uint8_t*)0x7fff001fee6c = 0x0;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x0;
    *(uint8_t*)0x7fff001fee69 = 0x0;
    *(uint64_t*)0x7fff001fee68 = v5326;

    // 0x180c26bd4: mov qword ptr [r12 + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint64_t*)0x7fff001fee70 = v5334;

    // 0x180c26be1: movzx eax, al
    *(bytes<0>*)<sym> = t396;
    *(bytes<0>*)<sym> = t397;

    // 0x180c26bee: mov qword ptr [r12 + 0x178], rax
    *(uint8_t*)0x7fff001fefbf = t398;
    *(uint8_t*)0x7fff001fefbe = t399;
    *(uint8_t*)0x7fff001fefbd = t400;
    *(uint8_t*)0x7fff001fefbc = t401;
    *(uint8_t*)0x7fff001fefbb = t402;
    *(uint8_t*)0x7fff001fefba = t403;
    *(uint8_t*)0x7fff001fefb9 = t404;
    *(uint64_t*)0x7fff001fefb8 = v5465;

    // 0x180c26c15: mov eax, dword ptr [rsp + 8]
    *(bytes<0>*)<sym> = t315;

    // 0x180c26c1f: and esi, ebx
    *(bytes<0>*)<sym> = t405;

    // 0x180c26c21: mov edi, dword ptr [rsp + 0x18]
    *(bytes<0>*)<sym> = t305;

    // 0x180c26c25: and eax, edi
    *(bytes<0>*)<sym> = t406;

    // 0x180c26c27: mov dword ptr [rsp + 8], eax
    *(uint8_t*)0x7fff001fed33 = t407;
    *(uint8_t*)0x7fff001fed32 = t408;
    *(uint8_t*)0x7fff001fed31 = t409;
    *(uint8_t*)0x7fff001fed30 = t410;
    *(uint32_t*)0x7fff001fed30 = v5546;

    // 0x180c26c2d: mov edi, dword ptr [rsp + 0xc]
    *(bytes<0>*)<sym> = t301;

    // 0x180c26c31: and eax, edi
    *(bytes<0>*)<sym> = t411;

    // 0x180c26c36: and edi, ebx
    *(bytes<0>*)<sym> = t412;

    // 0x180c26c38: mov dword ptr [rsp + 0xc], edi
    *(uint8_t*)0x7fff001fed37 = t413;
    *(uint8_t*)0x7fff001fed36 = t414;
    *(uint8_t*)0x7fff001fed35 = t415;
    *(uint8_t*)0x7fff001fed34 = t416;
    *(uint32_t*)0x7fff001fed34 = v5576;

    // 0x180c26c49: mov qword ptr [rsp + 0x28], rax
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v5602;

    // 0x180c26c4e: movzx edi, dl
    *(bytes<0>*)<sym> = t417;
    *(bytes<0>*)<sym> = t418;

    // 0x180c26c53: and edx, ebx
    *(bytes<0>*)<sym> = t419;

    // 0x180c26c55: or edx, eax
    *(bytes<0>*)<sym> = t420;

    // 0x180c26c57: imul edx, ecx
    *(bytes<0>*)<sym> = t421;

    // 0x180c26c8f: sub r8d, edx
    *(bytes<0>*)<sym> = t422;

    // 0x180c26c96: add edx, eax
    *(bytes<0>*)<sym> = t423;

    // 0x180c26c9b: mov word ptr [r12 + 0x198], r8w
    *(uint8_t*)0x7fff001fefd9 = t424;
    *(uint16_t*)0x7fff001fefd8 = t425;

    // 0x180c26ca4: and ebp, esi
    *(bytes<0>*)<sym> = t426;

    // 0x180c26ca6: mov qword ptr [rsp + 0x18], rbp
    *(uint8_t*)0x7fff001fed47 = t427;
    *(uint8_t*)0x7fff001fed46 = t428;
    *(uint8_t*)0x7fff001fed45 = t429;
    *(uint8_t*)0x7fff001fed44 = t430;
    *(uint8_t*)0x7fff001fed43 = t431;
    *(uint8_t*)0x7fff001fed42 = t432;
    *(uint8_t*)0x7fff001fed41 = t433;
    *(uint64_t*)0x7fff001fed40 = v5747;

    // 0x180c26d4d: mov dword ptr [r12 + 0x19a], r10d
    *(uint8_t*)0x7fff001fefdd = t434;
    *(uint8_t*)0x7fff001fefdc = t435;
    *(uint8_t*)0x7fff001fefdb = t436;
    *(uint8_t*)0x7fff001fefda = t437;
    *(uint32_t*)0x7fff001fefda = t438;

    // 0x180c26d59: mov word ptr [r12 + 0x19e], r10w
    *(uint8_t*)0x7fff001fefdf = t439;
    *(uint8_t*)0x7fff001fefde = t440;
    *(uint16_t*)0x7fff001fefde = t441;

    // 0x180c26d86: and edi, r8d
    *(bytes<0>*)<sym> = t419;

    // 0x180c26d8e: or edi, r15d
    *(bytes<0>*)<sym> = t442;

    // 0x180c26d96: imul edi, ebx
    *(bytes<0>*)<sym> = t443;

    // 0x180c26d9c: sub ebx, edi
    *(bytes<0>*)<sym> = t444;

    // 0x180c26d9e: mov word ptr [r12 + 0x1a0], bx
    *(uint8_t*)0x7fff001fefe1 = t445;
    *(uint8_t*)0x7fff001fefe0 = t446;
    *(uint16_t*)0x7fff001fefe0 = t447;

    // 0x180c26df6: movzx ebx, bl
    *(bytes<0>*)<sym> = t448;
    *(bytes<0>*)<sym> = t449;

    // 0x180c26df9: and r8d, ebx
    *(bytes<0>*)<sym> = t450;

    // 0x180c26e05: or r8d, ebp
    *(bytes<0>*)<sym> = t451;

    // 0x180c26e0f: mov dword ptr [r12 + 0x1a2], r10d
    *(uint8_t*)0x7fff001fefe5 = t452;
    *(uint8_t*)0x7fff001fefe4 = t453;
    *(uint8_t*)0x7fff001fefe3 = t454;
    *(uint8_t*)0x7fff001fefe2 = t455;
    *(uint32_t*)0x7fff001fefe2 = t456;

    // 0x180c26e1b: mov word ptr [r12 + 0x1a6], r10w
    *(uint8_t*)0x7fff001fefe7 = t457;
    *(uint8_t*)0x7fff001fefe6 = t458;
    *(uint16_t*)0x7fff001fefe6 = t459;

    // 0x180c26e28: and eax, dword ptr [rsp + 0xc]
    *(bytes<0>*)<sym> = t460;

    // 0x180c26e4c: imul ebx, eax
    *(bytes<0>*)<sym> = t461;

    // 0x180c26e58: add r13d, ebx
    *(bytes<0>*)<sym> = t462;

    // 0x180c26e5b: sub r8d, ebx
    *(bytes<0>*)<sym> = t463;

    // 0x180c26e62: add r8d, r13d
    *(bytes<0>*)<sym> = t464;

    // 0x180c26e65: mov word ptr [r12 + 0x1a8], r8w
    *(uint8_t*)0x7fff001fefe9 = t465;
    *(uint16_t*)0x7fff001fefe8 = t466;

    // 0x180c26ebb: mov dword ptr [r12 + 0x1aa], r10d
    *(uint8_t*)0x7fff001fefed = t467;
    *(uint8_t*)0x7fff001fefec = t468;
    *(uint8_t*)0x7fff001fefeb = t469;
    *(uint8_t*)0x7fff001fefea = t470;
    *(uint32_t*)0x7fff001fefea = t471;

    // 0x180c26ec7: mov word ptr [r12 + 0x1ae], r10w
    *(uint8_t*)0x7fff001fefef = t472;
    *(uint8_t*)0x7fff001fefee = t473;
    *(uint16_t*)0x7fff001fefee = t474;

    // 0x180c26ed4: imul edi, r11d
    *(bytes<0>*)<sym> = t475;

    // 0x180c26ed8: mov word ptr [r12 + 0x1b0], di
    *(uint8_t*)0x7fff001feff1 = t476;
    *(uint8_t*)0x7fff001feff0 = t477;
    *(uint16_t*)0x7fff001feff0 = t478;

    // 0x180c26ee1: mov word ptr [r12 + 0x1b6], 0
    *(uint8_t*)0x7fff001feff7 = 0x0;
    *(uint8_t*)0x7fff001feff6 = 0x0;
    *(uint16_t*)0x7fff001feff6 = 0x0;

    // 0x180c26eec: mov dword ptr [r12 + 0x1b2], 0
    *(uint8_t*)0x7fff001feff5 = 0x0;
    *(uint8_t*)0x7fff001feff4 = 0x0;
    *(uint8_t*)0x7fff001feff3 = 0x0;
    *(uint8_t*)0x7fff001feff2 = 0x0;
    *(uint32_t*)0x7fff001feff2 = 0x0;

    // 0x180c26ef8: mov qword ptr [r12 + 0x1b8], rax
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x40;
    *(uint8_t*)0x7fff001feff9 = 0xa;
    *(uint64_t*)0x7fff001feff8 = v6372;

    // 0x1803c6abf: movups xmm0, xmmword ptr [r12 + 0x198]
    *(bytes<0>*)<sym> = t479;
```
