# Devirtualized pseudocode — chain driver_14041fe72

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14041fe72` |
| seed | `0xdaf0060ba1960289` |
| insns_emulated | `4000` |
| expected_insns | `1437` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd25952` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1394 |
| raw mem_writes | 6261 |
| stmts after lifting | 2807 |
| constant-only writes before fold | 1480 |
| constant-only writes after fold  | 1480 |
| byte-stores coalesced | 127 |
| stmts killed by DCE | 849 |
| CSE duplicate RHS avoided | 68 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.38 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd25954
```

## CSE common sub-expressions

```
    t1 = (v2936 * v2403)
    t2 = zext<?>(v3511)
    t3 = zext<?>(v3514)
    t4 = zext<?>(v3524)
    t5 = zext<?>(v3533)
    t6 = (v3563 >> 0x1a)
    t7 = zext<?>(v3572)
    t8 = zext<?>(v3575)
    t9 = concat(0x0, (((~(v3592) & ~(v3596)) == 1) ? 0x1 : 0x0))
   t10 = zext<?>(v3600)
   t11 = zext<?>(v3609)
   t12 = (v3610 << 0x1a)
   t13 = (v3534 | v3620)
   t14 = (v2963 >> 0x34)
   t15 = zext<?>(v3650)
   t16 = zext<?>(v3659)
   t17 = concat(0x0, (((~(v3676) & ~(v3680)) == 1) ? 0x1 : 0x0))
   t18 = concat(0x0, ((v3696 == 1) ? 0x1 : 0x0))
   t19 = zext<?>(v3700)
   t20 = zext<?>(v3708)
   t21 = zext<?>(v3716)
   t22 = (v3717 << 0x34)
   t23 = (v3627 & v3732)
   t24 = (v3734 | v3725)
   t25 = (v3750 ^ v3748)
   t26 = (v3752 * v3748)
   t27 = (v3763 >> 0x3c)
   t28 = (v3772 >> 0x20)
   t29 = (v3774 >> (zext<64>(extract<7:0>(v3765)) & 0x3f))
   t30 = (v3790 ^ v3788)
   t31 = (v3792 * v3788)
   t32 = (v3803 >> 0x3c)
   t33 = (v3812 >> 0x20)
   t34 = (v3814 >> (zext<64>(extract<7:0>(v3805)) & 0x3f))
   t35 = (v3781 ^ v3759)
   t36 = (v3828 * v3748)
   t37 = (v3821 ^ v3799)
   t38 = (v3839 * v3788)
   t39 = (v3846 ^ v3835)
   t40 = (v3857 ^ v3850)
   t41 = (v3868 ^ v3866)
   t42 = (v3870 * v3866)
   t43 = (v3881 >> 0x3c)
   t44 = (v3890 >> 0x20)
   t45 = (v3892 >> (zext<64>(extract<7:0>(v3883)) & 0x3f))
   t46 = (v3899 ^ v3877)
   t47 = (v3906 * v3866)
   t48 = (v3913 ^ v3835)
   t49 = (v3924 ^ v3917)
   t50 = (v3926 | v3859)
   t51 = (v3741 ^ v3940)
   t52 = (v3942 * v3940)
   t53 = (v3953 >> 0x3c)
   t54 = (v3962 >> 0x20)
   t55 = (v3964 >> (zext<64>(extract<7:0>(v3955)) & 0x3f))
   t56 = (v3971 ^ v3949)
   t57 = (v3978 * v3940)
   t58 = (v3985 ^ v3835)
   t59 = (v3996 ^ v3989)
   t60 = (v3998 | v3933)
   t61 = concat(extract<63:8>(v3955), ((v4010 == 0) ? 0x1 : 0x0))
   t62 = zext<?>(v4022)
   t63 = concat(extract<63:8>(v4023), (((v4010 == 0) ? 0x1 : 0x0) - 0xff))
   t64 = (v4005 | v3498)
   t65 = concat(extract<63:8>(v4033), ((v4038 == 0) ? 0x1 : 0x0))
   t66 = zext<?>(v4042)
   t67 = concat(extract<63:8>(v4043), ((((v4010 == 0) ? 0x1 : 0x0) - 0xff) - ((v4038 == 0) ? 0x1 : 0x0)))
   t68 = concat(extract<63:8>(v4033), (((~(v4055) & ~(v4059)) == 1) ? 0x1 : 0x0))
   t69 = concat(extract<63:8>(v4043), (((((v4010 == 0) ? 0x1 : 0x0) - 0xff) - ((v4038 == 0) ? 0x1 : 0x0)) & 0x7))
   t70 = zext<?>(v4078)
   t71 = concat(extract<63:8>(v4079), ((((~(v4055) & ~(v4059)) == 1) ? 0x1 : 0x0) - zext<?>(v4072)))
   t72 = zext<?>(v4089)
   t73 = concat(extract<63:8>(v4090), (extract<7:0>((v4081 * 0x8)) | (((((v4010 == 0) ? 0x1 : 0x0) - 0xff) - ((v4038 == 0) ? 0x1 : 0x0)) & 0x7)))
   t74 = concat(extract<63:8>(v4023), (((~(v4101) & ~(v4105)) == 1) ? 0x1 : 0x0))
   t75 = (v4132 ^ v4130)
   t76 = (v4134 * v4130)
   t77 = (v4145 >> 0x3c)
   t78 = (v4154 >> 0x20)
   t79 = (v4156 >> (zext<64>(extract<7:0>(v4147)) & 0x3f))
   t80 = (v4163 ^ v4141)
   t81 = (v4180 * v4130)
   t82 = (v4193 ^ v4191)
   t83 = (v4195 * v4191)
   t84 = (v4206 >> 0x3c)
   t85 = (v4215 >> 0x20)
   t86 = (v4217 >> (zext<64>(extract<7:0>(v4208)) & 0x3f))
   t87 = (v4224 ^ v4202)
   t88 = (v4231 * v4191)
   t89 = (v4238 ^ v4187)
   t90 = (v4251 ^ v4249)
   t91 = (v4253 * v4249)
   t92 = (v4264 >> 0x3c)
   t93 = (v4273 >> 0x20)
   t94 = (v4275 >> (zext<64>(extract<7:0>(v4266)) & 0x3f))
   t95 = (v4289 ^ v4242)
   t96 = (v4282 ^ v4260)
   t97 = (v4298 * v4249)
   t98 = (v4305 ^ v4187)
   t99 = (v3058 ^ v4316)
  t100 = (v4318 * v4316)
  t101 = (v4329 >> 0x3c)
  t102 = (v4338 >> 0x20)
  t103 = (v4340 >> (zext<64>(extract<7:0>(v4331)) & 0x3f))
  t104 = (v4354 ^ v4309)
  t105 = (v4356 | v4291)
  t106 = (v4347 ^ v4325)
  t107 = (v4370 * v4316)
  t108 = (v4377 ^ v4187)
  t109 = (v4388 ^ v4381)
  t110 = concat(extract<63:8>(v4090), ((extract<7:0>((v4081 * 0x8)) | (((((v4010 == 0) ? 0x1 : 0x0) - 0xff) - ((v4038 == 0) ? 0x1 : 0x0)) & 0x7)) & 0x3f))
  t111 = concat(extract<63:8>(v4023), ((((~(v4101) & ~(v4105)) == 1) ? 0x1 : 0x0) << 0x6))
  t112 = concat(extract<63:8>(v4090), (((extract<7:0>((v4081 * 0x8)) | (((((v4010 == 0) ? 0x1 : 0x0) - 0xff) - ((v4038 == 0) ? 0x1 : 0x0)) & 0x7)) & 0x3f) - ((((~(v4101) & ~(v4105)) == 1) ? 0x1 : 0x0) << 0x6)))
  t113 = (v4390 | v4363)
  t114 = (v4470 ^ v4466)
  t115 = (v4472 * v4466)
  t116 = (v4483 >> 0x3c)
  t117 = (v4492 >> 0x20)
  t118 = (v4494 >> (zext<64>(extract<7:0>(v4485)) & 0x3f))
  t119 = (v4501 ^ v4479)
  t120 = (v4518 * v4466)
  t121 = (v4531 ^ v4529)
  t122 = (v4533 * v4529)
  t123 = (v4544 >> 0x3c)
  t124 = (v4553 >> 0x20)
  t125 = (v4555 >> (zext<64>(extract<7:0>(v4546)) & 0x3f))
  t126 = (v4562 ^ v4540)
  t127 = (v4569 * v4529)
  t128 = (v4576 ^ v4525)
  t129 = (v4589 ^ v4587)
  t130 = (v4591 * v4587)
  t131 = (v4602 >> 0x3c)
  t132 = (v4611 >> 0x20)
  t133 = (v4613 >> (zext<64>(extract<7:0>(v4604)) & 0x3f))
  t134 = (v4627 ^ v4580)
  t135 = (v4620 ^ v4598)
  t136 = (v4636 * v4587)
  t137 = (v4643 ^ v4525)
  t138 = (v4468 ^ v4654)
  t139 = (v4656 * v4654)
  t140 = (v4667 >> 0x3c)
  t141 = (v4676 >> 0x20)
  t142 = (v4678 >> (zext<64>(extract<7:0>(v4669)) & 0x3f))
  t143 = (v4692 ^ v4647)
  t144 = (v4694 | v4629)
  t145 = (v4685 ^ v4663)
  t146 = (v4708 * v4654)
  t147 = (v4715 ^ v4525)
  t148 = (v4726 ^ v4719)
  t149 = (v4728 | v4701)
  t150 = (v6051 ^ v6047)
  t151 = (v6053 * v6047)
  t152 = (v6064 >> 0x3c)
  t153 = (v6073 >> 0x20)
  t154 = (v6075 >> (zext<64>(extract<7:0>(v6066)) & 0x3f))
  t155 = (v6082 ^ v6060)
  t156 = (v6108 * v6047)
  t157 = (v6121 ^ v6119)
  t158 = (v6125 * v6119)
  t159 = (v6136 >> 0x3c)
  t160 = (v6145 >> 0x20)
  t161 = (v6147 >> (zext<64>(extract<7:0>(v6138)) & 0x3f))
  t162 = (v6154 ^ v6132)
  t163 = (v6049 ^ v6170)
  t164 = (v6172 * v6170)
  t165 = (v6183 >> 0x3c)
  t166 = (v6192 >> 0x20)
  t167 = (v6194 >> (zext<64>(extract<7:0>(v6185)) & 0x3f))
  t168 = (v6168 * v6119)
  t169 = (v6201 ^ v6179)
  t170 = (v6212 * v6170)
  t171 = (v6219 ^ v6115)
  t172 = (v6232 ^ v6230)
  t173 = (v6234 * v6230)
  t174 = (v6245 >> 0x3c)
  t175 = (v6254 >> 0x20)
  t176 = (v6256 >> (zext<64>(extract<7:0>(v6247)) & 0x3f))
  t177 = (v6270 ^ v6223)
  t178 = (v6263 ^ v6241)
  t179 = (v6292 * v6230)
  t180 = (v6299 ^ v6115)
  t181 = (v6310 ^ v6303)
  t182 = (v6334 ^ v6332)
  t183 = (v6336 * v6332)
  t184 = (v6347 >> 0x3c)
  t185 = (v6356 >> 0x20)
  t186 = (v6358 >> (zext<64>(extract<7:0>(v6349)) & 0x3f))
  t187 = (v6365 ^ v6343)
  t188 = (v6372 * v6332)
  t189 = (v6208 ^ v6115)
  t190 = (v6379 ^ v6115)
  t191 = (v6408 ^ v6401)
  t192 = (v6526 + v6383)
  t193 = (v6542 | v6279)
  t194 = (v6544 | v6417)
  t195 = concat(0x0, ((v6563 == 1) ? 0x1 : 0x0))
  t196 = (v7895 - v7897)
  t197 = (v7962 | v6312)
  t198 = (v7964 | v6272)
  t199 = concat(0x0, ((v8005 == 0) ? 0x1 : 0x0))
  t200 = concat(0x0, (((v8005 == 0) ? 0x1 : 0x0) | 0x1))
  t201 = zext<?>(v8019)
  t202 = zext<?>(v8022)
  t203 = zext<?>(v8039)
  t204 = (v8047 * v7893)
  t205 = (v7899 * v8053)
  t206 = (v8049 - v7897)
  t207 = (v8075 - v8071)
  t208 = (v8106 + v7897)
  t209 = zext<?>(v8283)
  t210 = zext<?>(v8291)
  t211 = zext<?>(v8322)
  t212 = zext<?>(v8327)
  t213 = zext<?>(v8335)
  t214 = (v8352 >> 0x1a)
  t215 = zext<?>(v8361)
  t216 = zext<?>(v8364)
  t217 = zext<?>(v8383)
  t218 = zext<?>(v8386)
  t219 = concat(0x0, (((~(v8420) & ~(v8424)) == 1) ? 0x1 : 0x0))
  t220 = zext<?>(v8438)
  t221 = zext<?>(v8454)
  t222 = zext<?>(v8463)
  t223 = (v8455 << 0x1a)
  t224 = (v8485 >> 0x34)
  t225 = zext<?>(v8505)
  t226 = concat(0x0, (((~(v8577) & ~(v8581)) == 1) ? 0x1 : 0x0))
  t227 = zext<?>(v8602)
  t228 = zext<?>(v8611)
  t229 = concat(0x0, ((v8632 == 1) ? 0x1 : 0x0))
  t230 = zext<?>(v8636)
  t231 = zext<?>(v8644)
  t232 = zext<?>(v8652)
  t233 = zext<?>(v8661)
  t234 = zext<?>(v8678)
  t235 = (v8478 & v8687)
  t236 = (v8679 << 0x34)
  t237 = (v8689 | v8696)
  t238 = (v8721 - v8281)
  t239 = (v8735 * v8703)
  t240 = (v8737 - v8281)
  t241 = (v8802 & v8800)
  t242 = (v8790 & v8800)
  t243 = (v8827 >> 0x21)
  t244 = zext<?>(v8838)
  t245 = zext<?>(v8854)
  t246 = zext<?>(v8878)
  t247 = (v8879 << 0x21)
  t248 = (v8901 - v8894)
  t249 = zext<?>(v8960)
  t250 = (v8995 >> 0x1c)
  t251 = zext<?>(v9004)
  t252 = zext<?>(v9007)
  t253 = concat(0x0, (((~(v9024) & ~(v9028)) == 1) ? 0x1 : 0x0))
  t254 = concat(0x0, (((~(v9041) & ~(v9045)) == 1) ? 0x1 : 0x0))
  t255 = zext<?>(v9051)
  t256 = zext<?>(v9062)
  t257 = zext<?>(v9070)
  t258 = zext<?>(v9079)
  t259 = zext<?>(v9088)
  t260 = (v9080 << 0x1c)
  t261 = (v8281 >> 0x38)
  t262 = concat(0x0, extract<7:0>(v9121))
  t263 = concat(0x0, (((~(v9157) & ~(v9161)) == 1) ? 0x1 : 0x0))
  t264 = zext<?>(v9182)
  t265 = concat(extract<63:8>(v9183), ((v9196 == 1) ? 0x1 : 0x0))
  t266 = concat(0x0, ((((~(v9024) & ~(v9028)) == 1) ? 0x1 : 0x0) & ((v9196 == 1) ? 0x1 : 0x0)))
  t267 = concat(0x0, (((((~(v9024) & ~(v9028)) == 1) ? 0x1 : 0x0) & ((v9196 == 1) ? 0x1 : 0x0)) | (((~(v9157) & ~(v9161)) == 1) ? 0x1 : 0x0)))
  t268 = concat(extract<63:8>(v9183), (((~(v9216) & ~(v9220)) == 1) ? 0x1 : 0x0))
  t269 = zext<?>(v9289)
  t270 = zext<?>(v9298)
  t271 = concat(0x0, ((v9312 == 1) ? 0x1 : 0x0))
  t272 = concat(0x0, v9136)
  t273 = concat(0x0, (v9136 + (((((~(v9024) & ~(v9028)) == 1) ? 0x1 : 0x0) & ((v9196 == 1) ? 0x1 : 0x0)) | (((~(v9157) & ~(v9161)) == 1) ? 0x1 : 0x0))))
  t274 = concat(0x0, ((((~(v9041) & ~(v9045)) == 1) ? 0x1 : 0x0) & ((v9312 == 1) ? 0x1 : 0x0)))
  t275 = concat(0x0, (((((~(v9041) & ~(v9045)) == 1) ? 0x1 : 0x0) & ((v9312 == 1) ? 0x1 : 0x0)) | (((~(v9216) & ~(v9220)) == 1) ? 0x1 : 0x0)))
  t276 = concat(0x0, ((((((~(v9041) & ~(v9045)) == 1) ? 0x1 : 0x0) & ((v9312 == 1) ? 0x1 : 0x0)) | (((~(v9216) & ~(v9220)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v9121)))
  t277 = concat(0x0, ((v9136 + (((((~(v9024) & ~(v9028)) == 1) ? 0x1 : 0x0) & ((v9196 == 1) ? 0x1 : 0x0)) | (((~(v9157) & ~(v9161)) == 1) ? 0x1 : 0x0))) - ((((((~(v9041) & ~(v9045)) == 1) ? 0x1 : 0x0) & ((v9312 == 1) ? 0x1 : 0x0)) | (((~(v9216) & ~(v9220)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v9121))))
  t278 = (v9362 & v9103)
  t279 = zext<?>(v9372)
  t280 = (v9373 << 0x38)
  t281 = (v9364 - v8939)
  t282 = (v9382 + v9375)
  t283 = (v9432 * v9434)
  t284 = (v9434 - v8939)
  t285 = (v9436 - v8939)
  t286 = zext<?>(v9633)
  t287 = (v9634 | v9626)
  t288 = (v9643 * v9636)
  t289 = -(v9779)
  t290 = (v9781 * v8053)
  t291 = (v9779 + v9789)
  t292 = (v9793 - v9789)
  t293 = (v9934 + v6383)
  t294 = (v10351 * v10349)
  t295 = (v10357 >> 0x20)
  t296 = (v10366 >> 0x3c)
  t297 = (v10359 >> (zext<64>(extract<7:0>(v10368)) & 0x3f))
  t298 = (v10375 ^ v10353)
  t299 = (v10384 * v10349)
  t300 = (v10391 ^ v10345)
  t301 = (v10416 * v10395)
  t302 = -(v10418)
  t303 = (v10434 * v10395)
  t304 = (v10440 ^ v10345)
  t305 = (v10442 ^ v10436)
  t306 = (v10456 * v10395)
  t307 = (v10462 - v10458)
  t308 = extract<63:56>(v2048)
  t309 = extract<55:48>(v2048)
  t310 = extract<47:40>(v2048)
  t311 = extract<39:32>(v2048)
  t312 = extract<31:24>(v2048)
  t313 = extract<23:16>(v2048)
  t314 = extract<15:8>(v2048)
  t315 = extract<63:56>(v2050)
  t316 = extract<55:48>(v2050)
  t317 = extract<47:40>(v2050)
  t318 = extract<39:32>(v2050)
  t319 = extract<31:24>(v2050)
  t320 = extract<23:16>(v2050)
  t321 = extract<15:8>(v2050)
  t322 = extract<63:56>(v2054)
  t323 = extract<55:48>(v2054)
  t324 = extract<47:40>(v2054)
  t325 = extract<39:32>(v2054)
  t326 = extract<31:24>(v2054)
  t327 = extract<23:16>(v2054)
  t328 = extract<15:8>(v2054)
  t329 = extract<63:56>(v2058)
  t330 = extract<55:48>(v2058)
  t331 = extract<47:40>(v2058)
  t332 = extract<39:32>(v2058)
  t333 = extract<31:24>(v2058)
  t334 = extract<23:16>(v2058)
  t335 = extract<15:8>(v2058)
  t336 = extract<63:56>(v2056)
  t337 = extract<55:48>(v2056)
  t338 = extract<47:40>(v2056)
  t339 = extract<39:32>(v2056)
  t340 = extract<31:24>(v2056)
  t341 = extract<23:16>(v2056)
  t342 = extract<15:8>(v2056)
  t343 = extract<63:56>(v2051)
  t344 = extract<55:48>(v2051)
  t345 = extract<47:40>(v2051)
  t346 = extract<39:32>(v2051)
  t347 = extract<31:24>(v2051)
  t348 = extract<23:16>(v2051)
  t349 = extract<15:8>(v2051)
  t350 = extract<63:56>(v2053)
  t351 = extract<55:48>(v2053)
  t352 = extract<47:40>(v2053)
  t353 = extract<39:32>(v2053)
  t354 = extract<31:24>(v2053)
  t355 = extract<23:16>(v2053)
  t356 = extract<15:8>(v2053)
  t357 = extract<63:56>(v2055)
  t358 = extract<55:48>(v2055)
  t359 = extract<47:40>(v2055)
  t360 = extract<39:32>(v2055)
  t361 = extract<31:24>(v2055)
  t362 = extract<23:16>(v2055)
  t363 = extract<15:8>(v2055)
  t364 = extract<63:56>(v2057)
  t365 = extract<55:48>(v2057)
  t366 = extract<47:40>(v2057)
  t367 = extract<39:32>(v2057)
  t368 = extract<31:24>(v2057)
  t369 = extract<23:16>(v2057)
  t370 = extract<15:8>(v2057)
  t371 = extract<63:56>(v2403)
  t372 = extract<55:48>(v2403)
  t373 = extract<47:40>(v2403)
  t374 = extract<39:32>(v2403)
  t375 = extract<31:24>(v2403)
  t376 = extract<23:16>(v2403)
  t377 = extract<15:8>(v2403)
  t378 = extract<63:56>(v2059)
  t379 = extract<55:48>(v2059)
  t380 = extract<47:40>(v2059)
  t381 = extract<39:32>(v2059)
  t382 = extract<31:24>(v2059)
  t383 = extract<23:16>(v2059)
  t384 = extract<15:8>(v2059)
  t385 = extract<63:56>(v2049)
  t386 = extract<55:48>(v2049)
  t387 = extract<47:40>(v2049)
  t388 = extract<39:32>(v2049)
  t389 = extract<31:24>(v2049)
  t390 = extract<23:16>(v2049)
  t391 = extract<15:8>(v2049)
  t392 = extract<63:56>(v2805)
  t393 = extract<55:48>(v2805)
  t394 = extract<47:40>(v2805)
  t395 = extract<39:32>(v2805)
  t396 = extract<31:24>(v2805)
  t397 = extract<23:16>(v2805)
  t398 = extract<15:8>(v2805)
  t399 = extract<63:56>(v2818)
  t400 = extract<55:48>(v2818)
  t401 = extract<47:40>(v2818)
  t402 = extract<39:32>(v2818)
  t403 = extract<31:24>(v2818)
  t404 = extract<23:16>(v2818)
  t405 = extract<15:8>(v2818)
  t406 = extract<63:56>(v2967)
  t407 = extract<55:48>(v2967)
  t408 = extract<47:40>(v2967)
  t409 = extract<39:32>(v2967)
  t410 = extract<31:24>(v2967)
  t411 = extract<23:16>(v2967)
  t412 = extract<15:8>(v2967)
  t413 = extract<63:56>(v2980)
  t414 = extract<55:48>(v2980)
  t415 = extract<47:40>(v2980)
  t416 = extract<39:32>(v2980)
  t417 = extract<31:24>(v2980)
  t418 = extract<23:16>(v2980)
  t419 = extract<15:8>(v2980)
  t420 = extract<63:56>(v3006)
  t421 = extract<55:48>(v3006)
  t422 = extract<47:40>(v3006)
  t423 = extract<39:32>(v3006)
  t424 = extract<31:24>(v3006)
  t425 = extract<23:16>(v3006)
  t426 = extract<15:8>(v3006)
  t427 = extract<63:56>(v3032)
  t428 = extract<55:48>(v3032)
  t429 = extract<47:40>(v3032)
  t430 = extract<39:32>(v3032)
  t431 = extract<31:24>(v3032)
  t432 = extract<23:16>(v3032)
  t433 = extract<15:8>(v3032)
  t434 = extract<63:56>(v3045)
  t435 = extract<55:48>(v3045)
  t436 = extract<47:40>(v3045)
  t437 = extract<39:32>(v3045)
  t438 = extract<31:24>(v3045)
  t439 = extract<23:16>(v3045)
  t440 = extract<15:8>(v3045)
  t441 = extract<63:56>(v3060)
  t442 = extract<55:48>(v3060)
  t443 = extract<47:40>(v3060)
  t444 = extract<39:32>(v3060)
  t445 = extract<31:24>(v3060)
  t446 = extract<23:16>(v3060)
  t447 = extract<15:8>(v3060)
  t448 = extract<31:0>(v2963)
  t449 = (v3511 & 0x3ffffff)
  t450 = (0xb4e36e84 + extract<31:0>(v2963))
  t451 = (v3524 & 0x3ffffff)
  t452 = extract<31:0>(v3565)
  t453 = (v3572 & 0x3ffffff)
  t454 = (v3514 - v3533)
  t455 = (0x2d + extract<31:0>(v3598))
  t456 = (extract<31:0>(v3565) + v3600)
  t457 = extract<31:0>(v3643)
  t458 = (v3609 & 0x3ffffff)
  t459 = (v3575 - v3659)
  t460 = (v3600 & 0x3ffffff)
  t461 = (extract<31:0>(v3698) & extract<31:0>(v3598))
  t462 = (v3700 | extract<31:0>(v3682))
  t463 = (v3708 + v3650)
  t464 = extract<31:0>(v4012)
  t465 = extract<31:0>(v4025)
  t466 = (((v4010 == 0) ? 0x1 : 0x0) - (((v4010 == 0) ? 0x1 : 0x0) - 0xff))
  t467 = ((((v4010 == 0) ? 0x1 : 0x0) - 0xff) - (((((v4010 == 0) ? 0x1 : 0x0) - 0xff) - ((v4038 == 0) ? 0x1 : 0x0)) & 0x7))
  t468 = extract<31:0>(v4061)
  t469 = extract<31:0>((v4081 * 0x8))
  t470 = (((((~(v4055) & ~(v4059)) == 1) ? 0x1 : 0x0) - zext<?>(v4072)) - (((~(v4055) & ~(v4059)) == 1) ? 0x1 : 0x0))
  t471 = extract<31:24>((v4081 * 0x8))
  t472 = extract<23:16>((v4081 * 0x8))
  t473 = extract<15:8>((v4081 * 0x8))
  t474 = (((extract<7:0>((v4081 * 0x8)) | (((((v4010 == 0) ? 0x1 : 0x0) - 0xff) - ((v4038 == 0) ? 0x1 : 0x0)) & 0x7)) & 0x3f) - ((((~(v4101) & ~(v4105)) == 1) ? 0x1 : 0x0) << 0x6))
  t475 = extract<31:0>(v4411)
  t476 = ((v4437 == 1) ? 0x1 : 0x0)
  t477 = ((v4746 == 1) ? 0x1 : 0x0)
  t478 = extract<63:56>(v6272)
  t479 = extract<55:48>(v6272)
  t480 = extract<47:40>(v6272)
  t481 = extract<39:32>(v6272)
  t482 = extract<31:24>(v6272)
  t483 = extract<23:16>(v6272)
  t484 = extract<15:8>(v6272)
  t485 = extract<63:56>(v6312)
  t486 = extract<55:48>(v6312)
  t487 = extract<47:40>(v6312)
  t488 = extract<39:32>(v6312)
  t489 = extract<31:24>(v6312)
  t490 = extract<23:16>(v6312)
  t491 = extract<15:8>(v6312)
  t492 = extract<63:56>(v6383)
  t493 = extract<55:48>(v6383)
  t494 = extract<47:40>(v6383)
  t495 = extract<39:32>(v6383)
  t496 = extract<31:24>(v6383)
  t497 = extract<23:16>(v6383)
  t498 = extract<15:8>(v6383)
  t499 = extract<63:56>(v6410)
  t500 = extract<55:48>(v6410)
  t501 = extract<47:40>(v6410)
  t502 = extract<39:32>(v6410)
  t503 = extract<31:24>(v6410)
  t504 = extract<23:16>(v6410)
  t505 = extract<15:8>(v6410)
  t506 = (((v8005 == 0) ? 0x1 : 0x0) | 0x1)
  t507 = zext<?>(v8018)
  t508 = (v8019 & 0x1)
  t509 = (0x1 & v8022)
  t510 = extract<63:56>(v8053)
  t511 = extract<55:48>(v8053)
  t512 = extract<47:40>(v8053)
  t513 = extract<39:32>(v8053)
  t514 = extract<31:24>(v8039)
  t515 = extract<23:16>(v8039)
  t516 = extract<15:8>(v8039)
  t517 = extract<63:56>(v8114)
  t518 = extract<55:48>(v8114)
  t519 = extract<47:40>(v8114)
  t520 = extract<39:32>(v8114)
  t521 = extract<31:24>(v8114)
  t522 = extract<23:16>(v8114)
  t523 = extract<15:8>(v8114)
  t524 = extract<31:0>(v8281)
  t525 = extract<31:24>(v8281)
  t526 = extract<23:16>(v8281)
  t527 = extract<15:8>(v8281)
  t528 = (v8322 & 0x3ffffff)
  t529 = (v8291 & 0x3ffffff)
  t530 = extract<31:0>(v8354)
  t531 = (v8361 & 0x3ffffff)
  t532 = -(v8335)
  t533 = (v8383 & 0x3ffffff)
  t534 = -(extract<31:0>(v8426))
  t535 = (0x3ffffff & v8454)
  t536 = extract<31:0>(v8487)
  t537 = (v8463 - v8438)
  t538 = (v8386 + extract<31:0>(v8426))
  t539 = -(v8602)
  t540 = (v8611 & 0x3ffffff)
  t541 = (extract<31:0>(v8634) & extract<31:0>(v8426))
  t542 = (v8636 | extract<31:0>(v8600))
  t543 = (v8644 + v8505)
  t544 = (v8661 - v8652)
  t545 = extract<63:56>(v8703)
  t546 = extract<55:48>(v8703)
  t547 = extract<47:40>(v8703)
  t548 = extract<39:32>(v8703)
  t549 = extract<31:24>(v8703)
  t550 = extract<23:16>(v8703)
  t551 = extract<15:8>(v8703)
  t552 = extract<31:0>(v8829)
  t553 = (v8811 - v8804)
  t554 = (extract<31:0>(v8829) + zext<?>(v8848))
  t555 = (v8854 - (v8838 + zext<?>(v8872)))
  t556 = extract<63:56>(v8903)
  t557 = extract<55:48>(v8903)
  t558 = extract<47:40>(v8903)
  t559 = extract<39:32>(v8903)
  t560 = extract<31:24>(v8903)
  t561 = extract<23:16>(v8903)
  t562 = extract<15:8>(v8903)
  t563 = (v8291 & 0xfffffff)
  t564 = extract<31:0>(v8997)
  t565 = -(v8960)
  t566 = (v9004 + extract<31:0>(v9030))
  t567 = (v9051 & 0xfffffff)
  t568 = (v9051 - v9007)
  t569 = (v9070 - extract<31:0>(v9049))
  t570 = (0xfffffff & v9079)
  t571 = extract<63:56>(v9103)
  t572 = extract<55:48>(v9103)
  t573 = extract<47:40>(v9103)
  t574 = extract<39:32>(v9103)
  t575 = extract<31:24>(v9103)
  t576 = extract<23:16>(v9103)
  t577 = extract<15:8>(v9103)
  t578 = extract<63:56>(v9121)
  t579 = extract<55:48>(v9121)
  t580 = extract<47:40>(v9121)
  t581 = extract<39:32>(v9121)
  t582 = extract<31:24>(v9121)
  t583 = extract<23:16>(v9121)
  t584 = extract<15:8>(v9121)
  t585 = -(v9062)
  t586 = (extract<31:0>(v8997) + extract<31:0>(v9030))
  t587 = (v9182 & 0xfffffff)
  t588 = (v9088 - v9062)
  t589 = extract<63:56>(v9250)
  t590 = extract<55:48>(v9250)
  t591 = extract<47:40>(v9250)
  t592 = extract<39:32>(v9250)
  t593 = extract<31:24>(v9250)
  t594 = extract<23:16>(v9250)
  t595 = extract<15:8>(v9250)
  t596 = extract<63:56>(v8769)
  t597 = extract<55:48>(v8769)
  t598 = extract<47:40>(v8769)
  t599 = extract<39:32>(v8769)
  t600 = extract<31:24>(v8769)
  t601 = extract<23:16>(v8769)
  t602 = extract<15:8>(v8769)
  t603 = (v9007 + extract<31:0>(v9049))
  t604 = -(v9289)
  t605 = (v9298 & 0xfffffff)
  t606 = ((v9136 + (((((~(v9024) & ~(v9028)) == 1) ? 0x1 : 0x0) & ((v9196 == 1) ? 0x1 : 0x0)) | (((~(v9157) & ~(v9161)) == 1) ? 0x1 : 0x0))) - ((((((~(v9041) & ~(v9045)) == 1) ? 0x1 : 0x0) & ((v9312 == 1) ? 0x1 : 0x0)) | (((~(v9216) & ~(v9220)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v9121)))
  t607 = zext<?>(v9371)
  t608 = extract<63:56>(v9532)
  t609 = extract<55:48>(v9532)
  t610 = extract<47:40>(v9532)
  t611 = extract<39:32>(v9532)
  t612 = extract<31:24>(v9532)
  t613 = extract<23:16>(v9532)
  t614 = extract<15:8>(v9532)
  t615 = zext<?>(v4423)
  t616 = extract<63:56>(v9752)
  t617 = extract<55:48>(v9752)
  t618 = extract<47:40>(v9752)
  t619 = extract<39:32>(v9752)
  t620 = extract<31:24>(v9752)
  t621 = extract<23:16>(v9752)
  t622 = extract<15:8>(v9752)
  t623 = extract<63:56>(v9821)
  t624 = extract<55:48>(v9821)
  t625 = extract<47:40>(v9821)
  t626 = extract<39:32>(v9821)
  t627 = extract<31:24>(v9821)
  t628 = extract<23:16>(v9821)
  t629 = extract<15:8>(v9821)
  t630 = extract<63:56>(v10223)
  t631 = extract<55:48>(v10223)
  t632 = extract<47:40>(v10223)
  t633 = extract<39:32>(v10223)
  t634 = extract<31:24>(v10223)
  t635 = extract<23:16>(v10223)
  t636 = extract<15:8>(v10223)
  t637 = extract<63:56>(v10231)
  t638 = extract<55:48>(v10231)
  t639 = extract<47:40>(v10231)
  t640 = extract<39:32>(v10231)
  t641 = extract<31:24>(v10231)
  t642 = extract<23:16>(v10231)
  t643 = extract<15:8>(v10231)
  t644 = extract<63:56>(v10263)
  t645 = extract<55:48>(v10263)
  t646 = extract<47:40>(v10263)
  t647 = extract<39:32>(v10263)
  t648 = extract<31:24>(v10263)
  t649 = extract<23:16>(v10263)
  t650 = extract<15:8>(v10263)
  t651 = extract<63:56>(v10261)
  t652 = extract<55:48>(v10261)
  t653 = extract<47:40>(v10261)
  t654 = extract<39:32>(v10261)
  t655 = extract<31:24>(v10261)
  t656 = extract<23:16>(v10261)
  t657 = extract<15:8>(v10261)
  t658 = extract<7:0>(v10409)
  t659 = (0x2 * extract<7:0>(v10409))
  t660 = (0x3 * extract<7:0>(v10409))
  t661 = (0x4 * extract<7:0>(v10409))
  t662 = (0x5 * extract<7:0>(v10409))
  t663 = (0x6 * extract<7:0>(v10409))
  t664 = (0x7 * extract<7:0>(v10409))
  t665 = (0x8 * extract<7:0>(v10409))
  t666 = (0x9 * extract<7:0>(v10409))
  t667 = (0xa * extract<7:0>(v10409))
  t668 = (0xb * extract<7:0>(v10409))
  t669 = (0xc * extract<7:0>(v10409))
  t670 = (0xd * extract<7:0>(v10409))
  t671 = (0xe * extract<7:0>(v10409))
  t672 = (0xf * extract<7:0>(v10409))
  t673 = (0x10 * extract<7:0>(v10409))
  t674 = (0x11 * extract<7:0>(v10409))
  t675 = (0x12 * extract<7:0>(v10409))
  t676 = (0x13 * extract<7:0>(v10409))
  t677 = (0x14 * extract<7:0>(v10409))
  t678 = (0x15 * extract<7:0>(v10409))
  t679 = (0x16 * extract<7:0>(v10409))
  t680 = (0x17 * extract<7:0>(v10409))
  t681 = (0x18 * extract<7:0>(v10409))
  t682 = (0x19 * extract<7:0>(v10409))
  t683 = (0x1a * extract<7:0>(v10409))
  t684 = (0x1b * extract<7:0>(v10409))
  t685 = (0x1c * extract<7:0>(v10409))
  t686 = (0x1d * extract<7:0>(v10409))
  t687 = (0x1e * extract<7:0>(v10409))
  t688 = (0x1f * extract<7:0>(v10409))
  t689 = (0x20 * extract<7:0>(v10409))
  t690 = (0x21 * extract<7:0>(v10409))
  t691 = (0x22 * extract<7:0>(v10409))
  t692 = (0x23 * extract<7:0>(v10409))
  t693 = (0x24 * extract<7:0>(v10409))
  t694 = (0x25 * extract<7:0>(v10409))
  t695 = (0x26 * extract<7:0>(v10409))
  t696 = (0x27 * extract<7:0>(v10409))
  t697 = (0x28 * extract<7:0>(v10409))
  t698 = (0x29 * extract<7:0>(v10409))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14221ffac: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141bbc4ed: mov rbp, rsp
    rbp = v2770;

    // 0x141bbc4f7: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x141bbc502: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x141bbc50b: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x141bbc51d: mov rdi, qword ptr [r12 + 0xa8]
    rdi = v2315;

    // 0x141bbc529: mov r9, qword ptr [r12 + 0x198]
    r9 = v2731;

    // 0x141bbc559: mov rax, rdi
    rax = v2844;

    // 0x141bbc562: mov r8, rax
    r8 = v2891;

    // 0x141bbc580: mov rax, r9
    rax = v2857;

    // 0x141bbc595: mov rdx, rax
    rdx = v2925;

    // 0x141bbc5a4: imul r9, qword ptr [r12 + 0x150]
    r9 = t1;

    // 0x141bbc5ad: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x141bbc5b9: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x141bbc5c5: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x141bbc5d4: mov rax, qword ptr [r12 + 0xe8]
    rax = v2051;

    // 0x141bbc5e3: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x141bbc5f2: mov rax, qword ptr [r12 + 0xf8]
    rax = v2053;

    // 0x141bbc601: mov rax, qword ptr [r12 + 0x100]
    rax = v2055;

    // 0x141bbc60d: mov rdi, qword ptr [r12 + 0x120]
    rdi = v2057;

    // 0x141bbc615: mov rax, qword ptr [r12 + 0x170]
    rax = v2049;

    // 0x141bbc658: mov rdx, r8
    rdx = v2907;

    // 0x141bbc67e: mov rbx, rax
    rbx = v3162;

    // 0x141bbc688: mov rcx, rbx
    rcx = v3175;

    // 0x141bbc68f: mov r10, rbx
    r10 = v3175;

    // 0x141bbc6aa: mov r12, rax
    r12 = v3162;

    // 0x141bbc6b4: mov rcx, r12
    rcx = v3226;

    // 0x141bbc6bb: mov r13, r12
    r13 = v3226;

    // 0x141bbc6ed: mov r15, rax
    r15 = v3162;

    // 0x141bbc6f7: mov rcx, r15
    rcx = v3304;

    // 0x141bbc6fe: mov r12, r15
    r12 = v3304;

    // 0x141bbc729: mov r12, rax
    r12 = v3162;

    // 0x141bbc733: mov rcx, r12
    rcx = v3371;

    // 0x141bbc73a: mov r13, r12
    r13 = v3371;

    // 0x141bbc741: shr r13, cl
    r13 = v3386;

    // 0x141bbc763: mov rcx, rbx
    rcx = v3353;

    // 0x141bbc77b: mov rsi, qword ptr [rbp - 0x38]
    rsi = v2946;

    // 0x141bbc7a1: mov r12d, r9d
    r12 = t2;

    // 0x141bbc7a4: and r12d, edx
    r12 = t3;

    // 0x141bbc7a7: mov r11, rax
    r11 = v3162;

    // 0x141bbc7aa: add eax, r9d
    rax = t4;

    // 0x141bbc7ad: and eax, edx
    rax = t5;

    // 0x141bbc7af: mov rcx, r11
    rcx = v3522;

    // 0x141bbc7b2: mov rbx, r11
    rbx = v3522;

    // 0x141bbc7c0: mov r13, r9
    r13 = v2963;

    // 0x141bbc7c3: shr r13, 0x1a
    r13 = t6;

    // 0x141bbc7c7: mov r15d, r13d
    r15 = t7;

    // 0x141bbc7ca: and r15d, edx
    r15 = t8;

    // 0x141bbc7d3: seta r11b
    r11 = t9;

    // 0x141bbc7d7: add ecx, r11d
    rcx = t10;

    // 0x141bbc7da: add r13d, ecx
    r13 = t11;

    // 0x141bbc7dd: mov r12d, r13d
    r12 = t11;

    // 0x141bbc7e0: shl r13, 0x1a
    r13 = t12;

    // 0x141bbc7e4: or rax, r13
    rax = t13;

    // 0x141bbc7e7: mov r13, rbx
    r13 = v3543;

    // 0x141bbc7ee: shr r9, 0x34
    r9 = t14;

    // 0x141bbc7f2: add r9d, r13d
    r9 = t15;

    // 0x141bbc7f5: and r12d, edx
    r12 = t16;

    // 0x141bbc7fe: seta r13b
    r13 = t17;

    // 0x141bbc80b: sete r15b
    r15 = t18;

    // 0x141bbc80f: and r15d, r11d
    r15 = t19;

    // 0x141bbc812: or r15d, r13d
    r15 = t20;

    // 0x141bbc815: add r15d, r9d
    r15 = t21;

    // 0x141bbc818: shl r15, 0x34
    r15 = t22;

    // 0x141bbc826: and rax, rcx
    rax = t23;

    // 0x141bbc829: or rax, r15
    rax = t24;

    // 0x141bbc836: mov r15, rax
    r15 = v3741;

    // 0x141bbc839: xor r15, r11
    r15 = t25;

    // 0x141bbc83c: imul r15, r11
    r15 = t26;

    // 0x141bbc840: mov rcx, r15
    rcx = v3759;

    // 0x141bbc843: shr rcx, 0x3c
    rcx = t27;

    // 0x141bbc847: mov r9, r15
    r9 = v3759;

    // 0x141bbc84a: shr r9, 0x20
    r9 = t28;

    // 0x141bbc84e: shr r9, cl
    r9 = t29;

    // 0x141bbc85b: mov rbx, rax
    rbx = v3741;

    // 0x141bbc85e: xor rbx, r12
    rbx = t30;

    // 0x141bbc861: imul rbx, r12
    rbx = t31;

    // 0x141bbc865: mov rcx, rbx
    rcx = v3799;

    // 0x141bbc868: shr rcx, 0x3c
    rcx = t32;

    // 0x141bbc86c: mov r13, rbx
    r13 = v3799;

    // 0x141bbc86f: shr r13, 0x20
    r13 = t33;

    // 0x141bbc873: shr r13, cl
    r13 = t34;

    // 0x141bbc876: xor r9, r15
    r9 = t35;

    // 0x141bbc879: imul r9, r11
    r9 = t36;

    // 0x141bbc87d: xor r13, rbx
    r13 = t37;

    // 0x141bbc880: imul r13, r12
    r13 = t38;

    // 0x141bbc884: xor r13, r9
    r13 = t39;

    // 0x141bbc891: xor r11, r13
    r11 = t40;

    // 0x141bbc89e: mov r15, rax
    r15 = v3741;

    // 0x141bbc8a1: xor r15, rbx
    r15 = t41;

    // 0x141bbc8a4: imul r15, rbx
    r15 = t42;

    // 0x141bbc8a8: mov rcx, r15
    rcx = v3877;

    // 0x141bbc8ab: shr rcx, 0x3c
    rcx = t43;

    // 0x141bbc8af: mov r12, r15
    r12 = v3877;

    // 0x141bbc8b2: shr r12, 0x20
    r12 = t44;

    // 0x141bbc8b6: shr r12, cl
    r12 = t45;

    // 0x141bbc8b9: xor r12, r15
    r12 = t46;

    // 0x141bbc8bc: imul r12, rbx
    r12 = t47;

    // 0x141bbc8c0: xor r12, r9
    r12 = t48;

    // 0x141bbc8cd: xor rbx, r12
    rbx = t49;

    // 0x141bbc8d0: or rbx, r11
    rbx = t50;

    // 0x141bbc8dd: xor rax, r11
    rax = t51;

    // 0x141bbc8e0: imul rax, r11
    rax = t52;

    // 0x141bbc8e4: mov rcx, rax
    rcx = v3949;

    // 0x141bbc8e7: shr rcx, 0x3c
    rcx = t53;

    // 0x141bbc8eb: mov r15, rax
    r15 = v3949;

    // 0x141bbc8ee: shr r15, 0x20
    r15 = t54;

    // 0x141bbc8f2: shr r15, cl
    r15 = t55;

    // 0x141bbc8f5: xor r15, rax
    r15 = t56;

    // 0x141bbc8f8: imul r15, r11
    r15 = t57;

    // 0x141bbc8fc: xor r15, r9
    r15 = t58;

    // 0x141bbc909: xor rax, r15
    rax = t59;

    // 0x141bbc90c: or rax, rbx
    rax = t60;

    // 0x141bbc90f: setne cl
    rcx = t61;

    // 0x141bbc916: mov ebx, ecx
    rbx = t62;

    // 0x141bbc918: sbb bl, 0xff
    rbx = t63;

    // 0x141bbc91b: or rax, r10
    rax = t64;

    // 0x141bbc91e: setne al
    rax = t65;

    // 0x141bbc921: mov r9d, ebx
    r9 = t66;

    // 0x141bbc924: sub r9b, al
    r9 = t67;

    // 0x141bbc929: seta al
    rax = t68;

    // 0x141bbc92c: and r9b, 7
    r9 = t69;

    // 0x141bbc933: mov ecx, eax
    rcx = t70;

    // 0x141bbc935: sbb cl, 0
    rcx = t71;

    // 0x141bbc938: lea edx, [rcx*8]
    rdx = t72;

    // 0x141bbc93f: or dl, r9b
    rdx = t73;

    // 0x141bbc944: seta bl
    rbx = t74;

    // 0x141bbc954: mov r14, rsi
    r14 = v3464;

    // 0x141bbc957: mov rsi, qword ptr [rbp - 0x18]
    rsi = v2907;

    // 0x141bbc968: mov r15, rdi
    r15 = v3058;

    // 0x141bbc96b: xor r15, r11
    r15 = t75;

    // 0x141bbc96e: imul r15, r11
    r15 = t76;

    // 0x141bbc972: mov rcx, r15
    rcx = v4141;

    // 0x141bbc975: shr rcx, 0x3c
    rcx = t77;

    // 0x141bbc979: mov r10, r15
    r10 = v4141;

    // 0x141bbc97c: shr r10, 0x20
    r10 = t78;

    // 0x141bbc980: shr r10, cl
    r10 = t79;

    // 0x141bbc990: xor r10, r15
    r10 = t80;

    // 0x141bbc993: imul r10, r11
    r10 = t81;

    // 0x141bbc9a1: mov r11, rdi
    r11 = v3058;

    // 0x141bbc9a4: xor r11, rax
    r11 = t82;

    // 0x141bbc9a7: imul r11, rax
    r11 = t83;

    // 0x141bbc9ab: mov rcx, r11
    rcx = v4202;

    // 0x141bbc9ae: shr rcx, 0x3c
    rcx = t84;

    // 0x141bbc9b2: mov r15, r11
    r15 = v4202;

    // 0x141bbc9b5: shr r15, 0x20
    r15 = t85;

    // 0x141bbc9b9: shr r15, cl
    r15 = t86;

    // 0x141bbc9bc: xor r15, r11
    r15 = t87;

    // 0x141bbc9bf: imul r15, rax
    r15 = t88;

    // 0x141bbc9c3: xor r15, r10
    r15 = t89;

    // 0x141bbc9d0: mov r12, rdi
    r12 = v3058;

    // 0x141bbc9d3: xor r12, rax
    r12 = t90;

    // 0x141bbc9d6: imul r12, rax
    r12 = t91;

    // 0x141bbc9da: mov rcx, r12
    rcx = v4260;

    // 0x141bbc9dd: shr rcx, 0x3c
    rcx = t92;

    // 0x141bbc9e1: mov r11, r12
    r11 = v4260;

    // 0x141bbc9e4: shr r11, 0x20
    r11 = t93;

    // 0x141bbc9e8: shr r11, cl
    r11 = t94;

    // 0x141bbc9f5: xor r13, r15
    r13 = t95;

    // 0x141bbc9f8: xor r11, r12
    r11 = t96;

    // 0x141bbc9fb: imul r11, rax
    r11 = t97;

    // 0x141bbc9ff: xor r11, r10
    r11 = t98;

    // 0x141bbca0c: xor rdi, rax
    rdi = t99;

    // 0x141bbca0f: imul rdi, rax
    rdi = t100;

    // 0x141bbca13: mov rcx, rdi
    rcx = v4325;

    // 0x141bbca16: shr rcx, 0x3c
    rcx = t101;

    // 0x141bbca1a: mov r15, rdi
    r15 = v4325;

    // 0x141bbca1d: shr r15, 0x20
    r15 = t102;

    // 0x141bbca21: shr r15, cl
    r15 = t103;

    // 0x141bbca2e: xor rcx, r11
    rcx = t104;

    // 0x141bbca31: or rcx, r13
    rcx = t105;

    // 0x141bbca34: xor r15, rdi
    r15 = t106;

    // 0x141bbca37: imul r15, rax
    r15 = t107;

    // 0x141bbca3b: xor r15, r10
    r15 = t108;

    // 0x141bbca48: xor rax, r15
    rax = t109;

    // 0x141bbca4b: and dl, 0x3f
    rdx = t110;

    // 0x141bbca4e: shl bl, 6
    rbx = t111;

    // 0x141bbca51: sub dl, bl
    rdx = t112;

    // 0x141bbca59: mov r12, qword ptr [rbp - 0x20]
    r12 = v2876;

    // 0x141bbca61: or rax, rcx
    rax = t113;

    // 0x141bbca8e: mov rdx, qword ptr [rbp - 0x30]
    rdx = v2980;

    // 0x141bbca92: mov r10, rdx
    r10 = v4468;

    // 0x141bbca95: xor r10, r9
    r10 = t114;

    // 0x141bbca98: imul r10, r9
    r10 = t115;

    // 0x141bbca9c: mov rcx, r10
    rcx = v4479;

    // 0x141bbca9f: shr rcx, 0x3c
    rcx = t116;

    // 0x141bbcaa3: mov r8, r10
    r8 = v4479;

    // 0x141bbcaa6: shr r8, 0x20
    r8 = t117;

    // 0x141bbcaaa: shr r8, cl
    r8 = t118;

    // 0x141bbcaba: xor r8, r10
    r8 = t119;

    // 0x141bbcabd: imul r8, r9
    r8 = t120;

    // 0x141bbcacb: mov r9, rdx
    r9 = v4468;

    // 0x141bbcace: xor r9, rax
    r9 = t121;

    // 0x141bbcad1: imul r9, rax
    r9 = t122;

    // 0x141bbcad5: mov rcx, r9
    rcx = v4540;

    // 0x141bbcad8: shr rcx, 0x3c
    rcx = t123;

    // 0x141bbcadc: mov r10, r9
    r10 = v4540;

    // 0x141bbcadf: shr r10, 0x20
    r10 = t124;

    // 0x141bbcae3: shr r10, cl
    r10 = t125;

    // 0x141bbcae6: xor r10, r9
    r10 = t126;

    // 0x141bbcae9: imul r10, rax
    r10 = t127;

    // 0x141bbcaed: xor r10, r8
    r10 = t128;

    // 0x141bbcafa: mov r11, rdx
    r11 = v4468;

    // 0x141bbcafd: xor r11, rax
    r11 = t129;

    // 0x141bbcb00: imul r11, rax
    r11 = t130;

    // 0x141bbcb04: mov rcx, r11
    rcx = v4598;

    // 0x141bbcb07: shr rcx, 0x3c
    rcx = t131;

    // 0x141bbcb0b: mov r9, r11
    r9 = v4598;

    // 0x141bbcb0e: shr r9, 0x20
    r9 = t132;

    // 0x141bbcb12: shr r9, cl
    r9 = t133;

    // 0x141bbcb1f: xor rbx, r10
    rbx = t134;

    // 0x141bbcb22: xor r9, r11
    r9 = t135;

    // 0x141bbcb25: imul r9, rax
    r9 = t136;

    // 0x141bbcb29: xor r9, r8
    r9 = t137;

    // 0x141bbcb36: xor rdx, rax
    rdx = t138;

    // 0x141bbcb39: imul rdx, rax
    rdx = t139;

    // 0x141bbcb3d: mov rcx, rdx
    rcx = v4663;

    // 0x141bbcb40: shr rcx, 0x3c
    rcx = t140;

    // 0x141bbcb44: mov r10, rdx
    r10 = v4663;

    // 0x141bbcb47: shr r10, 0x20
    r10 = t141;

    // 0x141bbcb4b: shr r10, cl
    r10 = t142;

    // 0x141bbcb58: xor rcx, r9
    rcx = t143;

    // 0x141bbcb5b: or rcx, rbx
    rcx = t144;

    // 0x141bbcb5e: xor r10, rdx
    r10 = t145;

    // 0x141bbcb61: imul r10, rax
    r10 = t146;

    // 0x141bbcb65: xor r10, r8
    r10 = t147;

    // 0x141bbcb72: xor rax, r10
    rax = t148;

    // 0x141bbcb75: mov rsi, r12
    rsi = v4426;

    // 0x141bbcb7c: or rax, rcx
    rax = t149;

    // 0x141bbcb8e: mov r10, r14
    r10 = v4118;

    // 0x141bbcb94: mov rax, qword ptr [rbp - 0x98]
    rax = v3019;

    // 0x141bbcbac: mov rcx, r12
    rcx = v4783;

    // 0x141bbcbaf: mov r9, qword ptr [rbp - 8]
    r9 = v2844;

    // 0x141bbcbf5: mov r11, r13
    r11 = v4439;

    // 0x141bbcbfe: sub rdi, rcx
    rdi = v4884;

    // 0x141bbcc01: add rcx, r8
    rcx = v4756;

    // 0x141bbcc18: sub rax, rdi
    rax = v4921;

    // 0x141bbcc2b: add rcx, rdi
    rcx = v4947;

    // 0x141bbcc32: add rcx, r8
    rcx = v4955;

    // 0x141bbcc6b: mov rbx, rdx
    rbx = v4977;

    // 0x141bbcc6e: xor rbx, r8
    rbx = v5006;

    // 0x141bbcc75: mov rcx, rbx
    rcx = v5017;

    // 0x141bbcc7c: mov r9, rbx
    r9 = v5017;

    // 0x141bbcc90: mov r15, rdx
    r15 = v4977;

    // 0x141bbcc93: xor r15, r14
    r15 = v5046;

    // 0x141bbcc9a: mov rcx, r15
    rcx = v5057;

    // 0x141bbcca1: mov rdi, r15
    rdi = v5057;

    // 0x141bbccd7: mov rbx, rdx
    rbx = v4977;

    // 0x141bbccda: xor rbx, r9
    rbx = v5124;

    // 0x141bbcce1: mov rcx, rbx
    rcx = v5146;

    // 0x141bbcce8: mov r14, rbx
    r14 = v5146;

    // 0x141bbccef: shr r14, cl
    r14 = v5161;

    // 0x141bbcd13: xor rdx, rbx
    rdx = v5202;

    // 0x141bbcd1a: mov rcx, rdx
    rcx = v5211;

    // 0x141bbcd21: mov r15, rdx
    r15 = v5211;

    // 0x141bbcd2b: or r9, r8
    r9 = v5117;

    // 0x141bbcd49: or rcx, r9
    rcx = v5240;

    // 0x141bbcd5e: mov r14, qword ptr [rbp - 0xd0]
    r14 = v2993;

    // 0x141bbcd68: mov rax, r12
    rax = v5300;

    // 0x141bbcd7b: mov r15, qword ptr [rbp - 0x90]
    r15 = v4765;

    // 0x141bbcd86: add rax, rcx
    rax = v5291;

    // 0x141bbcd8c: mov rcx, r13
    rcx = v5342;

    // 0x141bbcd95: mov rdx, qword ptr [rbp - 0x28]
    rdx = v4861;

    // 0x141bbcddb: sub r8, rcx
    r8 = v5432;

    // 0x141bbcdff: sub r8, rcx
    r8 = v5471;

    // 0x141bbce02: sub r8, r9
    r8 = v5479;

    // 0x141bbce15: add rax, rcx
    rax = v5505;

    // 0x141bbce18: add rax, r9
    rax = v5513;

    // 0x141bbce1f: add rax, rbx
    rax = v5521;

    // 0x141bbce55: add r12, rax
    r12 = v5558;

    // 0x141bbce72: sub rax, r13
    rax = v5624;

    // 0x141bbce96: sub rax, r13
    rax = v5663;

    // 0x141bbce99: sub rax, rcx
    rax = v5671;

    // 0x141bbceac: add r12, r13
    r12 = v5697;

    // 0x141bbceaf: add r12, rcx
    r12 = v5705;

    // 0x141bbceb6: mov r9, rsi
    r9 = v4735;

    // 0x141bbceb9: add r12, r8
    r12 = v5713;

    // 0x141bbced0: mov r12, qword ptr [rbp - 0x30]
    r12 = v4789;

    // 0x141bbcee8: add r12, rax
    r12 = v5748;

    // 0x141bbcef5: mov r13, rdx
    r13 = v5368;

    // 0x141bbcf08: sub rax, r11
    rax = v5818;

    // 0x141bbcf2c: sub rax, r11
    rax = v5857;

    // 0x141bbcf2f: sub rax, rcx
    rax = v5865;

    // 0x141bbcf43: add r12, r11
    r12 = v5891;

    // 0x141bbcf46: add r12, rcx
    r12 = v5899;

    // 0x141bbcf4d: add r12, rsi
    r12 = v5907;

    // 0x141bbcf6e: mov rdx, r10
    rdx = v4754;

    // 0x141bbcf95: sub rcx, r8
    rcx = v5989;

    // 0x141bbcfa8: add rax, r8
    rax = v6015;

    // 0x141bbcfb8: mov r11, rcx
    r11 = v6033;

    // 0x141bbcfc9: mov r10, qword ptr [rbp - 0x10]
    r10 = v2805;

    // 0x141bbcfcd: mov r9, r10
    r9 = v6049;

    // 0x141bbcfd0: xor r9, r8
    r9 = t150;

    // 0x141bbcfd3: imul r9, r8
    r9 = t151;

    // 0x141bbcfd7: mov rcx, r9
    rcx = v6060;

    // 0x141bbcfda: shr rcx, 0x3c
    rcx = t152;

    // 0x141bbcfde: mov rax, r9
    rax = v6060;

    // 0x141bbcfe1: shr rax, 0x20
    rax = t153;

    // 0x141bbcfe5: shr rax, cl
    rax = t154;

    // 0x141bbcfe8: add r11, rsi
    r11 = v6041;

    // 0x141bbcff2: xor rax, r9
    rax = t155;

    // 0x141bbcff5: imul rax, r8
    rax = t156;

    // 0x141bbd003: mov r8, r10
    r8 = v6049;

    // 0x141bbd006: mov r11, r10
    r11 = v6049;

    // 0x141bbd009: xor r8, rsi
    r8 = t157;

    // 0x141bbd00c: imul r8, rsi
    r8 = t158;

    // 0x141bbd010: mov rcx, r8
    rcx = v6132;

    // 0x141bbd013: shr rcx, 0x3c
    rcx = t159;

    // 0x141bbd017: mov r9, r8
    r9 = v6132;

    // 0x141bbd01a: shr r9, 0x20
    r9 = t160;

    // 0x141bbd01e: shr r9, cl
    r9 = t161;

    // 0x141bbd021: xor r9, r8
    r9 = t162;

    // 0x141bbd024: mov rbx, r9
    rbx = v6161;

    // 0x141bbd031: xor r10, r9
    r10 = t163;

    // 0x141bbd034: imul r10, r9
    r10 = t164;

    // 0x141bbd038: mov rcx, r10
    rcx = v6179;

    // 0x141bbd03b: shr rcx, 0x3c
    rcx = t165;

    // 0x141bbd03f: mov r8, r10
    r8 = v6179;

    // 0x141bbd042: shr r8, 0x20
    r8 = t166;

    // 0x141bbd046: shr r8, cl
    r8 = t167;

    // 0x141bbd049: imul rbx, rsi
    rbx = t168;

    // 0x141bbd04d: xor r8, r10
    r8 = t169;

    // 0x141bbd050: imul r8, r9
    r8 = t170;

    // 0x141bbd054: xor r8, rax
    r8 = t171;

    // 0x141bbd061: mov r9, r11
    r9 = v6123;

    // 0x141bbd064: xor r9, rsi
    r9 = t172;

    // 0x141bbd067: imul r9, rsi
    r9 = t173;

    // 0x141bbd06b: mov rcx, r9
    rcx = v6241;

    // 0x141bbd06e: shr rcx, 0x3c
    rcx = t174;

    // 0x141bbd072: mov r10, r9
    r10 = v6241;

    // 0x141bbd075: shr r10, 0x20
    r10 = t175;

    // 0x141bbd079: shr r10, cl
    r10 = t176;

    // 0x141bbd086: xor rcx, r8
    rcx = t177;

    // 0x141bbd089: mov r14, rcx
    r14 = v6272;

    // 0x141bbd090: xor r10, r9
    r10 = t178;

    // 0x141bbd093: imul r10, rsi
    r10 = t179;

    // 0x141bbd097: xor r10, rax
    r10 = t180;

    // 0x141bbd0a4: xor rcx, r10
    rcx = t181;

    // 0x141bbd0a7: mov r10, rcx
    r10 = v6312;

    // 0x141bbd0b8: mov r8, r11
    r8 = v6123;

    // 0x141bbd0bb: xor r8, rsi
    r8 = t182;

    // 0x141bbd0be: imul r8, rsi
    r8 = t183;

    // 0x141bbd0c2: mov rcx, r8
    rcx = v6343;

    // 0x141bbd0c5: shr rcx, 0x3c
    rcx = t184;

    // 0x141bbd0c9: mov r9, r8
    r9 = v6343;

    // 0x141bbd0cc: shr r9, 0x20
    r9 = t185;

    // 0x141bbd0d0: shr r9, cl
    r9 = t186;

    // 0x141bbd0d3: xor r9, r8
    r9 = t187;

    // 0x141bbd0d6: imul r9, rsi
    r9 = t188;

    // 0x141bbd0da: xor rbx, rax
    rbx = t189;

    // 0x141bbd0e4: xor r9, rax
    r9 = t190;

    // 0x141bbd0f1: xor rax, r9
    rax = t191;

    // 0x141bbd0f4: mov r8, rax
    r8 = v6410;

    // 0x141bbd125: mov r12, r15
    r12 = v5328;

    // 0x141bbd136: add rsi, r12
    rsi = v6465;

    // 0x141bbd139: mov rax, rdx
    rax = v5956;

    // 0x141bbd146: mov r15, rdx
    r15 = v5956;

    // 0x141bbd154: sub r12, rsi
    r12 = v6461;

    // 0x141bbd161: add rax, r12
    rax = v6524;

    // 0x141bbd164: add rax, rbx
    rax = t192;

    // 0x141bbd167: mov rcx, r10
    rcx = v6319;

    // 0x141bbd16a: or rcx, r14
    rcx = t193;

    // 0x141bbd16f: or rcx, r8
    rcx = t194;

    // 0x141bbd172: sete dl
    rdx = t195;

    // 0x141bbd17f: mov rbx, qword ptr [rbp - 0x80]
    rbx = v5543;

    // 0x141bbd183: mov r9, rbx
    r9 = v6569;

    // 0x141bbd186: xor r9, r8
    r9 = v6567;

    // 0x141bbd18d: mov rcx, r9
    rcx = v6580;

    // 0x141bbd194: mov r10, r9
    r10 = v6580;

    // 0x141bbd1a1: mov r11, rdx
    r11 = v6609;

    // 0x141bbd1bc: mov r9, rbx
    r9 = v6569;

    // 0x141bbd1bf: xor r9, rdx
    r9 = v6640;

    // 0x141bbd1c6: mov rcx, r9
    rcx = v6651;

    // 0x141bbd1cd: mov r8, r9
    r8 = v6651;

    // 0x141bbd1f8: mov r10, rbx
    r10 = v6569;

    // 0x141bbd1fb: mov r14, rbx
    r14 = v6569;

    // 0x141bbd1fe: xor r10, rdx
    r10 = v6707;

    // 0x141bbd205: mov rcx, r10
    rcx = v6720;

    // 0x141bbd20c: mov rbx, r10
    rbx = v6720;

    // 0x141bbd237: sub r12, rax
    r12 = v6516;

    // 0x141bbd244: add rdx, r12
    rdx = v6797;

    // 0x141bbd26f: mov r9, r14
    r9 = v6711;

    // 0x141bbd272: xor r9, rdi
    r9 = v6851;

    // 0x141bbd279: mov rcx, r9
    rcx = v6862;

    // 0x141bbd280: mov r10, r9
    r10 = v6862;

    // 0x141bbd2ad: mov r11, rcx
    r11 = v6936;

    // 0x141bbd2ba: mov r9, r14
    r9 = v6711;

    // 0x141bbd2bd: xor r9, rdi
    r9 = v6940;

    // 0x141bbd2c4: mov rcx, r9
    rcx = v6951;

    // 0x141bbd2cb: mov r10, r9
    r10 = v6951;

    // 0x141bbd2ec: mov rcx, r12
    rcx = v6789;

    // 0x141bbd2ef: sub rcx, rdx
    rcx = v7018;

    // 0x141bbd2fc: add rdi, rcx
    rdi = v7028;

    // 0x141bbd306: mov r10, r12
    r10 = v6789;

    // 0x141bbd309: sub r10, rdx
    r10 = v7050;

    // 0x141bbd30c: sub r10, rdi
    r10 = v7052;

    // 0x141bbd32b: mov r15, r9
    r15 = v7070;

    // 0x141bbd32e: xor r15, r14
    r15 = v7074;

    // 0x141bbd335: mov rcx, r15
    rcx = v7085;

    // 0x141bbd33c: mov rbx, r15
    rbx = v7085;

    // 0x141bbd350: add r8, r10
    r8 = v7114;

    // 0x141bbd364: mov r15, r9
    r15 = v7070;

    // 0x141bbd367: xor r15, r14
    r15 = v7135;

    // 0x141bbd36e: mov rcx, r15
    rcx = v7146;

    // 0x141bbd375: mov r10, r15
    r10 = v7146;

    // 0x141bbd3a0: mov r14, r9
    r14 = v7070;

    // 0x141bbd3a3: xor r14, rbx
    r14 = v7202;

    // 0x141bbd3aa: mov rcx, r14
    rcx = v7213;

    // 0x141bbd3b1: mov r13, r14
    r13 = v7213;

    // 0x141bbd3d2: mov r11, qword ptr [rbp - 0x38]
    r11 = v2946;

    // 0x141bbd3d9: mov r11, qword ptr [rbp - 0x20]
    r11 = v2876;

    // 0x141bbd3fe: mov r15, r9
    r15 = v7070;

    // 0x141bbd401: xor r15, r14
    r15 = v7315;

    // 0x141bbd408: mov rcx, r15
    rcx = v7326;

    // 0x141bbd40f: mov r13, r15
    r13 = v7326;

    // 0x141bbd44a: xor r9, rbx
    r9 = v7396;

    // 0x141bbd451: mov rcx, r9
    rcx = v7405;

    // 0x141bbd458: mov r11, r9
    r11 = v7405;

    // 0x141bbd473: add r12, r11
    r12 = v7445;

    // 0x141bbd476: sub r12, rdx
    r12 = v7463;

    // 0x141bbd479: sub r12, r8
    r12 = v7471;

    // 0x141bbd47c: sub r12, rdi
    r12 = v7479;

    // 0x141bbd48c: mov rcx, qword ptr [rbp - 0x88]
    rcx = v6442;

    // 0x141bbd493: add rcx, qword ptr [rbp - 0xe0]
    rcx = v2792;

    // 0x141bbd49a: add rcx, rsi
    rcx = v7507;

    // 0x141bbd49d: add rcx, rax
    rcx = v7515;

    // 0x141bbd4a0: add rcx, rdx
    rcx = v7523;

    // 0x141bbd4a3: add rcx, rdi
    rcx = v7531;

    // 0x141bbd4a6: add rcx, r8
    rcx = v7539;

    // 0x141bbd4a9: mov rsi, rcx
    rsi = v7547;

    // 0x141bbd4b0: mov rdx, qword ptr [rbp - 0x38]
    rdx = v2946;

    // 0x141bbd4bc: mov r15, qword ptr [rbp - 0x80]
    r15 = v5543;

    // 0x141bbd4c0: mov rax, r15
    rax = v7580;

    // 0x141bbd4d3: add rsi, r9
    rsi = v7593;

    // 0x141bbd4dd: mov r8, qword ptr [rbp - 0x10]
    r8 = v2805;

    // 0x141bbd4e1: sub r8, rax
    r8 = v7620;

    // 0x141bbd4e4: mov rcx, qword ptr [rbp - 0x18]
    rcx = v6494;

    // 0x141bbd4e8: or rcx, qword ptr [rbp - 0xc8]
    rcx = v6609;

    // 0x141bbd4f3: mov r9, qword ptr [rbp - 0x90]
    r9 = v4765;

    // 0x141bbd4fa: or rcx, r9
    rcx = v7650;

    // 0x141bbd501: mov rsi, r8
    rsi = v7622;

    // 0x141bbd50a: mov rdi, rdx
    rdi = v7561;

    // 0x141bbd513: mov rdx, r15
    rdx = v7580;

    // 0x141bbd516: mov r10, r15
    r10 = v7580;

    // 0x141bbd51c: add rax, rsi
    rax = v7672;

    // 0x141bbd51f: sub rdx, rax
    rdx = v7699;

    // 0x141bbd522: mov r15, qword ptr [rbp - 0xb8]
    r15 = v6807;

    // 0x141bbd52d: add rsi, rdx
    rsi = v7724;

    // 0x141bbd538: mov rdi, r10
    rdi = v7697;

    // 0x141bbd53e: sub r8, rsi
    r8 = v7622;

    // 0x141bbd54f: sub rdi, rax
    rdi = v7755;

    // 0x141bbd552: sub rsi, rax
    rsi = v7772;

    // 0x141bbd555: add rax, rdx
    rax = v7724;

    // 0x141bbd558: sub rdi, rdx
    rdi = v7776;

    // 0x141bbd55b: sub rsi, rdx
    rsi = v7784;

    // 0x141bbd55e: mov rcx, r8
    rcx = v7762;

    // 0x141bbd561: mov r11, qword ptr [rbp - 0xc0]
    r11 = v6982;

    // 0x141bbd56c: add rax, rcx
    rax = v7820;

    // 0x141bbd56f: sub rdi, rcx
    rdi = v7800;

    // 0x141bbd572: sub rsi, rcx
    rsi = v7808;

    // 0x141bbd575: mov r14, qword ptr [rbp - 0x28]
    r14 = v7282;

    // 0x141bbd57d: add rax, rdi
    rax = v7850;

    // 0x141bbd580: sub rsi, rdi
    rsi = v7840;

    // 0x141bbd587: add rsi, rax
    rsi = v7854;

    // 0x141bbd591: mov r8, qword ptr [rbp - 0x68]
    r8 = v3045;

    // 0x141bbd595: mov rdi, r8
    rdi = v7893;

    // 0x141bbd598: mov r10, qword ptr [rbp - 0x70]
    r10 = v2818;

    // 0x141bbd59c: sub rdi, r10
    rdi = t196;

    // 0x141bbd59f: mov rax, qword ptr [rbp - 0xe8]
    rax = v6918;

    // 0x141bbd5d0: mov rax, qword ptr [rbp - 0x100]
    rax = v6410;

    // 0x141bbd5d7: or rax, qword ptr [rbp - 0x50]
    rax = t197;

    // 0x141bbd5db: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v5391;

    // 0x141bbd5ee: or rax, qword ptr [rbp - 0x48]
    rax = t198;

    // 0x141bbd5f2: setne cl
    rcx = t199;

    // 0x141bbd5f5: or cl, r9b
    rcx = t200;

    // 0x141bbd5fb: movzx ecx, cl
    rcx = t201;

    // 0x141bbd5fe: and ecx, edx
    rcx = t202;

    // 0x141bbd600: or ecx, r15d
    rcx = t202;

    // 0x141bbd606: and edx, ecx
    rdx = t203;

    // 0x141bbd612: imul rax, r8
    rax = t204;

    // 0x141bbd616: or rdx, r14
    rdx = v8040;

    // 0x141bbd61d: imul rdi, rdx
    rdi = t205;

    // 0x141bbd621: sub rax, r10
    rax = t206;

    // 0x141bbd624: sub rax, rdi
    rax = t207;

    // 0x141bbd62f: add rax, rdi
    rax = v8071;

    // 0x141bbd632: add rax, r10
    rax = t208;

    // 0x141bbd639: mov rcx, qword ptr [rbp - 0x78]
    rcx = v2831;

    // 0x141bbd63d: mov rdx, qword ptr [rbp - 0x58]
    rdx = v4977;

    // 0x141bbd641: sub rcx, rdx
    rcx = v8133;

    // 0x141bbd644: mov rax, qword ptr [rbp - 0x10]
    rax = v7652;

    // 0x141bbd648: or rax, r15
    rax = v7722;

    // 0x141bbd64b: or rax, r11
    rax = v7818;

    // 0x141bbd652: add rax, rdx
    rax = v8135;

    // 0x141bbd67a: mov rdx, qword ptr [rbp - 8]
    rdx = v2844;

    // 0x141bbd682: sub rdx, rax
    rdx = v8194;

    // 0x141bbd68c: sub rcx, rax
    rcx = v8196;

    // 0x141bbd68f: sub rcx, rsi
    rcx = v8220;

    // 0x141bbd69f: add rsi, rax
    rsi = v8165;

    // 0x141bbd6a6: add rsi, rdx
    rsi = v8254;

    // 0x141bbd6ad: mov r13, qword ptr [rbp - 0x80]
    r13 = v5543;

    // 0x141bbd6b4: mov r12, qword ptr [rbp - 0xa0]
    r12 = v2967;

    // 0x141bbd6bb: or eax, r12d
    rax = t209;

    // 0x141bbd6be: lea edx, [r12 + r13]
    rdx = t210;

    // 0x141bbd6c5: mov edi, edx
    rdi = t210;

    // 0x141bbd6cd: mov ecx, r12d
    rcx = t211;

    // 0x141bbd6d5: and ecx, esi
    rcx = t212;

    // 0x141bbd6d7: and edx, esi
    rdx = t213;

    // 0x141bbd6df: mov rax, r12
    rax = v8281;

    // 0x141bbd6e2: shr rax, 0x1a
    rax = t214;

    // 0x141bbd6e6: mov r9d, eax
    r9 = t215;

    // 0x141bbd6e9: and r9d, esi
    r9 = t216;

    // 0x141bbd6f2: mov rsi, r13
    rsi = v8277;

    // 0x141bbd6f9: lea ebx, [rsi + rax]
    rbx = t217;

    // 0x141bbd6fc: or eax, esi
    rax = t218;

    // 0x141bbd70c: seta r10b
    r10 = t219;

    // 0x141bbd710: add ebx, edi
    rbx = t217;

    // 0x141bbd712: mov r8d, ebx
    r8 = t217;

    // 0x141bbd715: and r8d, r11d
    r8 = t220;

    // 0x141bbd71a: sub ebx, r10d
    rbx = t221;

    // 0x141bbd71d: and r11d, ebx
    r11 = t222;

    // 0x141bbd720: shl rbx, 0x1a
    rbx = t223;

    // 0x141bbd724: or r15, rbx
    r15 = v8471;

    // 0x141bbd727: mov r14, r12
    r14 = v8281;

    // 0x141bbd72a: shr r14, 0x34
    r14 = t224;

    // 0x141bbd72e: mov rdx, r13
    rdx = v8277;

    // 0x141bbd737: or ebx, r14d
    rbx = t225;

    // 0x141bbd766: mov rdi, qword ptr [rbp - 0x110]
    rdi = v5727;

    // 0x141bbd775: seta cl
    rcx = t226;

    // 0x141bbd778: add eax, r10d
    rax = t227;

    // 0x141bbd77b: neg eax
    rax = t228;

    // 0x141bbd784: sete sil
    rsi = t229;

    // 0x141bbd788: and esi, r10d
    rsi = t230;

    // 0x141bbd78b: or esi, ecx
    rsi = t231;

    // 0x141bbd78d: add esi, ebx
    rsi = t232;

    // 0x141bbd78f: add edx, r14d
    rdx = t233;

    // 0x141bbd792: add edx, r9d
    rdx = t233;

    // 0x141bbd795: sub edx, esi
    rdx = t234;

    // 0x141bbd7a1: and r15, rax
    r15 = t235;

    // 0x141bbd7a4: shl rdx, 0x34
    rdx = t236;

    // 0x141bbd7a8: or r15, rdx
    r15 = t237;

    // 0x141bbd7af: mov rax, r15
    rax = v8703;

    // 0x141bbd7b2: sub rax, r12
    rax = t238;

    // 0x141bbd7c4: imul rdi, r15
    rdi = t239;

    // 0x141bbd7c8: sub rdi, r12
    rdi = t240;

    // 0x141bbd7cb: sub rdi, rax
    rdi = v8741;

    // 0x141bbd7ce: add rax, r12
    rax = v8281;

    // 0x141bbd7d6: add rdi, rax
    rdi = v8757;

    // 0x141bbd7d9: mov rax, r13
    rax = v8277;

    // 0x141bbd7dc: or rax, r12
    rax = v8281;

    // 0x141bbd7df: lea rcx, [r12 + r13]
    rcx = v8281;

    // 0x141bbd7e3: mov r15, r13
    r15 = v8277;

    // 0x141bbd7e6: mov rdx, rcx
    rdx = v8786;

    // 0x141bbd7f6: mov rsi, r12
    rsi = v8281;

    // 0x141bbd7f9: and rsi, rax
    rsi = t241;

    // 0x141bbd7fc: and rdx, rax
    rdx = t242;

    // 0x141bbd7ff: mov r11, r13
    r11 = v8277;

    // 0x141bbd806: mov r8, r12
    r8 = v8281;

    // 0x141bbd809: shr r8, 0x21
    r8 = t243;

    // 0x141bbd810: or ebx, r8d
    rbx = t244;

    // 0x141bbd816: adc r11d, r8d
    r11 = t245;

    // 0x141bbd81f: sbb r11d, ebx
    r11 = t246;

    // 0x141bbd822: shl r11, 0x21
    r11 = t247;

    // 0x141bbd826: or r11, rcx
    r11 = v8887;

    // 0x141bbd829: mov rax, qword ptr [rbp - 0xa8]
    rax = v3006;

    // 0x141bbd830: sub rax, r11
    rax = t248;

    // 0x141bbd83a: mov rcx, qword ptr [rbp - 0x10]
    rcx = v7652;

    // 0x141bbd846: add r11, rcx
    r11 = v8894;

    // 0x141bbd853: mov ebx, dword ptr [rbp - 0x48]
    rbx = t210;

    // 0x141bbd856: and ebx, esi
    rbx = t249;

    // 0x141bbd858: mov r9, qword ptr [rbp - 8]
    r9 = v8303;

    // 0x141bbd85f: mov r14, r13
    r14 = v8277;

    // 0x141bbd86c: mov rcx, r12
    rcx = v8281;

    // 0x141bbd86f: shr rcx, 0x1c
    rcx = t250;

    // 0x141bbd873: lea r10d, [r14 + rcx]
    r10 = t251;

    // 0x141bbd877: or r14d, ecx
    r14 = t252;

    // 0x141bbd87e: seta dl
    rdx = t253;

    // 0x141bbd886: mov rbx, r9
    rbx = v8970;

    // 0x141bbd889: seta al
    rax = t254;

    // 0x141bbd88c: add r10d, edx
    r10 = t255;

    // 0x141bbd88f: mov r9d, r10d
    r9 = t255;

    // 0x141bbd892: and r9d, esi
    r9 = t256;

    // 0x141bbd895: sub r10d, r14d
    r10 = t257;

    // 0x141bbd898: sub r10d, eax
    r10 = t258;

    // 0x141bbd89b: and esi, r10d
    rsi = t259;

    // 0x141bbd89e: shl r10, 0x1c
    r10 = t260;

    // 0x141bbd8a2: or rbx, r10
    rbx = v9096;

    // 0x141bbd8a9: shr r12, 0x38
    r12 = t261;

    // 0x141bbd8bb: or bl, r12b
    rbx = t262;

    // 0x141bbd8c1: seta r8b
    r8 = t263;

    // 0x141bbd8cf: mov r13, qword ptr [rbp - 0x30]
    r13 = v5919;

    // 0x141bbd8d3: mov r12, qword ptr [rbp - 0x118]
    r12 = v6089;

    // 0x141bbd8de: add ecx, edx
    rcx = t264;

    // 0x141bbd8e6: sete cl
    rcx = t265;

    // 0x141bbd8e9: and dl, cl
    rdx = t266;

    // 0x141bbd8eb: or dl, r8b
    rdx = t267;

    // 0x141bbd8f1: mov r10, qword ptr [rbp - 0x130]
    r10 = v2673;

    // 0x141bbd8f8: mov r12, qword ptr [rbp - 0x88]
    r12 = v7601;

    // 0x141bbd902: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v7874;

    // 0x141bbd90d: mov rsi, qword ptr [rbp - 0x70]
    rsi = v8114;

    // 0x141bbd915: mov rsi, qword ptr [rbp - 0x60]
    rsi = v8258;

    // 0x141bbd921: seta cl
    rcx = t268;

    // 0x141bbd924: add r14d, eax
    r14 = t269;

    // 0x141bbd927: neg r14d
    r14 = t270;

    // 0x141bbd931: sete sil
    rsi = t271;

    // 0x141bbd935: add r15b, byte ptr [rbp - 0xa0]
    r15 = t272;

    // 0x141bbd93c: add r15b, dl
    r15 = t273;

    // 0x141bbd93f: and al, sil
    rax = t274;

    // 0x141bbd942: or al, cl
    rax = t275;

    // 0x141bbd944: add al, bl
    rax = t276;

    // 0x141bbd946: sub r15b, al
    r15 = t277;

    // 0x141bbd953: and rax, qword ptr [rbp - 8]
    rax = t278;

    // 0x141bbd957: movzx ecx, r15b
    rcx = t279;

    // 0x141bbd95b: shl rcx, 0x38
    rcx = t280;

    // 0x141bbd95f: sub rax, r11
    rax = t281;

    // 0x141bbd962: add rax, rcx
    rax = t282;

    // 0x141bbd965: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v6807;

    // 0x141bbd970: mov rdx, qword ptr [rbp - 0x10]
    rdx = v8924;

    // 0x141bbd974: add rdx, rax
    rdx = v9400;

    // 0x141bbd977: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v8903;

    // 0x141bbd97e: sub rcx, rdx
    rcx = v9414;

    // 0x141bbd981: mov r8, qword ptr [rbp - 0xc0]
    r8 = v6982;

    // 0x141bbd98c: mov rdx, rcx
    rdx = v9426;

    // 0x141bbd999: mov r13, qword ptr [rbp - 0x58]
    r13 = v8703;

    // 0x141bbd99d: imul rcx, r13
    rcx = t283;

    // 0x141bbd9a1: sub r13, r11
    r13 = t284;

    // 0x141bbd9a4: sub r13, rdx
    r13 = v9440;

    // 0x141bbd9a7: sub r13, rax
    r13 = v9448;

    // 0x141bbd9aa: sub rcx, r11
    rcx = t285;

    // 0x141bbd9ad: sub rcx, rdx
    rcx = v9464;

    // 0x141bbd9b0: sub rcx, rax
    rcx = v9472;

    // 0x141bbd9b3: add rax, r11
    rax = v8939;

    // 0x141bbd9b6: add rax, rdx
    rax = v9488;

    // 0x141bbd9b9: mov rbx, qword ptr [rbp - 0x28]
    rbx = v7282;

    // 0x141bbd9c1: sub rcx, r13
    rcx = v9480;

    // 0x141bbd9c4: add rax, r13
    rax = v9496;

    // 0x141bbd9c7: mov r14, qword ptr [rbp - 0x20]
    r14 = v7389;

    // 0x141bbd9cf: add rax, rcx
    rax = v9518;

    // 0x141bbd9e7: mov rdi, qword ptr [rbp - 0x98]
    rdi = v3019;

    // 0x141bbd9f2: mov r11, qword ptr [rbp - 0x40]
    r11 = v7940;

    // 0x141bbd9f6: or r11, rsi
    r11 = v9561;

    // 0x141bbd9f9: mov r13, rsi
    r13 = v9398;

    // 0x141bbd9fc: mov r15, qword ptr [rbp - 0x18]
    r15 = v7632;

    // 0x141bbda00: or r11, r15
    r11 = v9563;

    // 0x141bbda03: or r11, r8
    r11 = v9574;

    // 0x141bbda1c: add rax, rdx
    rax = v9557;

    // 0x141bbda27: add r11, rsi
    r11 = v9612;

    // 0x141bbda2a: mov rdx, qword ptr [rbp - 0x128]
    rdx = v3522;

    // 0x141bbda38: movzx ecx, byte ptr [rbp - 0xac]
    rcx = t286;

    // 0x141bbda3f: or rcx, rdx
    rcx = t287;

    // 0x141bbda4c: imul rdx, rcx
    rdx = t288;

    // 0x141bbda50: add rcx, r11
    rcx = v9636;

    // 0x141bbda53: add rdx, r11
    rdx = v9645;

    // 0x141bbda5a: add rax, rcx
    rax = v9665;

    // 0x141bbda5d: sub rdx, rcx
    rdx = v9657;

    // 0x141bbda64: add rdx, rax
    rdx = v9669;

    // 0x141bbda6e: mov rcx, qword ptr [rbp - 0x50]
    rcx = v7982;

    // 0x141bbda72: or rcx, qword ptr [rbp - 0xd8]
    rcx = v5391;

    // 0x141bbda79: mov rax, qword ptr [rbp - 0x138]
    rax = v3032;

    // 0x141bbda80: sub rax, rdi
    rax = v9717;

    // 0x141bbda83: or rcx, rbx
    rcx = v9710;

    // 0x141bbda86: or rcx, r14
    rcx = v9727;

    // 0x141bbda89: or rcx, r8
    rcx = v9734;

    // 0x141bbda8c: imul rcx, rax
    rcx = v9719;

    // 0x141bbda90: add rcx, rdi
    rcx = v9748;

    // 0x141bbdaa4: mov rcx, qword ptr [rbp - 0x78]
    rcx = v8587;

    // 0x141bbdaac: mov rdx, qword ptr [rbp - 0x140]
    rdx = v3060;

    // 0x141bbdab3: sub rcx, rdx
    rcx = t289;

    // 0x141bbdab6: imul rcx, qword ptr [rbp - 0x68]
    rcx = t290;

    // 0x141bbdabb: sub rax, rdx
    rax = t289;

    // 0x141bbdabe: add rdx, rcx
    rdx = t291;

    // 0x141bbdac1: sub rax, rcx
    rax = t292;

    // 0x141bbdac8: add rax, rdx
    rax = v9801;

    // 0x141bbdae0: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v2792;

    // 0x141bbdafb: mov rdx, qword ptr [rbp - 0x108]
    rdx = v7445;

    // 0x141bbdb02: sub rdx, rcx
    rdx = v9873;

    // 0x141bbdb12: add rcx, rsi
    rcx = v9849;

    // 0x141bbdb26: add rdx, rax
    rdx = v9903;

    // 0x141bbdb3a: add rax, qword ptr [rbp - 0x120]
    rax = t293;

    // 0x141bbdb49: mov rdx, rsi
    rdx = v9849;

    // 0x141bbdb4c: mov r9, qword ptr [rbp - 0xd0]
    r9 = v2993;

    // 0x141bbdb63: add rcx, rax
    rcx = v9962;

    // 0x141bbdb7f: mov rdi, qword ptr [rbp - 0x90]
    rdi = v4765;

    // 0x141bbdba2: add rax, rdi
    rax = v10013;

    // 0x141bbdba9: sub rdi, rax
    rdi = v10009;

    // 0x141bbdbb6: add rcx, rdi
    rcx = v10035;

    // 0x141bbdbbd: sub rdi, rcx
    rdi = v10027;

    // 0x141bbdbca: add rdx, rdi
    rdx = v10057;

    // 0x141bbdbd1: sub rdi, rdx
    rdi = v10049;

    // 0x141bbdbde: add rsi, rdi
    rsi = v10079;

    // 0x141bbdbe5: sub rdi, rsi
    rdi = v10071;

    // 0x141bbdbe8: mov r8, rdi
    r8 = v10093;

    // 0x141bbdbf5: add rdi, r8
    rdi = v10103;

    // 0x141bbdbfc: add r11, r9
    r11 = v9950;

    // 0x141bbdbff: add r11, rax
    r11 = v10117;

    // 0x141bbdc02: add r11, rcx
    r11 = v10125;

    // 0x141bbdc05: add r11, rdx
    r11 = v10133;

    // 0x141bbdc08: add r11, rsi
    r11 = v10141;

    // 0x141bbdc0b: add r11, rdi
    r11 = v10149;

    // 0x141bbdc1e: mov r12, r10
    r12 = v9222;

    // 0x141bbdc28: pop rbp
    rbp = v2057;

    // 0x1403974c6: mov rsp, r12
    rsp = v10183;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v9237;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v9250;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v9263;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v8769;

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
    r9 = v9532;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v9689;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v9752;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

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
    rdx = v9821;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v10217;

    // 0x14014ff7b: mov rax, rcx
    rax = v10211;

    // 0x14014ff88: mov r10, rsi
    r10 = v10345;

    // 0x14014ff8b: imul r10, r8
    r10 = t294;

    // 0x14014ff8f: mov rbx, r10
    rbx = v10353;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t295;

    // 0x14014ff96: mov rcx, r10
    rcx = v10353;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t296;

    // 0x14014ff9d: shr rbx, cl
    rbx = t297;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v10267;

    // 0x14014ffa3: xor rbx, r10
    rbx = t298;

    // 0x14014ffa6: imul rbx, r8
    rbx = t299;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t300;

    // 0x14014ffb1: or rax, r9
    rax = v10241;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t301;

    // 0x14014ffc9: neg rcx
    rcx = t302;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t303;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t304;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t305;

    // 0x14014fff8: imul rdx, rbx
    rdx = t306;

    // 0x140150003: sub r9, rdx
    r9 = t307;

    // 0x140150006: mov rdx, rax
    rdx = v10409;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t308;
    *(uint8_t*)0x7fff001fee4e = t309;
    *(uint8_t*)0x7fff001fee4d = t310;
    *(uint8_t*)0x7fff001fee4c = t311;
    *(uint8_t*)0x7fff001fee4b = t312;
    *(uint8_t*)0x7fff001fee4a = t313;
    *(uint8_t*)0x7fff001fee49 = t314;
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
    *(uint8_t*)0x7fff001fee77 = t315;
    *(uint8_t*)0x7fff001fee76 = t316;
    *(uint8_t*)0x7fff001fee75 = t317;
    *(uint8_t*)0x7fff001fee74 = t318;
    *(uint8_t*)0x7fff001fee73 = t319;
    *(uint8_t*)0x7fff001fee72 = t320;
    *(uint8_t*)0x7fff001fee71 = t321;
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
    *(uint8_t*)0x7fff001fee97 = t322;
    *(uint8_t*)0x7fff001fee96 = t323;
    *(uint8_t*)0x7fff001fee95 = t324;
    *(uint8_t*)0x7fff001fee94 = t325;
    *(uint8_t*)0x7fff001fee93 = t326;
    *(uint8_t*)0x7fff001fee92 = t327;
    *(uint8_t*)0x7fff001fee91 = t328;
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
    *(uint8_t*)0x7fff001feecf = t329;
    *(uint8_t*)0x7fff001feece = t330;
    *(uint8_t*)0x7fff001feecd = t331;
    *(uint8_t*)0x7fff001feecc = t332;
    *(uint8_t*)0x7fff001feecb = t333;
    *(uint8_t*)0x7fff001feeca = t334;
    *(uint8_t*)0x7fff001feec9 = t335;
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
    *(uint8_t*)0x7fff001fee27 = t336;
    *(uint8_t*)0x7fff001fee26 = t337;
    *(uint8_t*)0x7fff001fee25 = t338;
    *(uint8_t*)0x7fff001fee24 = t339;
    *(uint8_t*)0x7fff001fee23 = t340;
    *(uint8_t*)0x7fff001fee22 = t341;
    *(uint8_t*)0x7fff001fee21 = t342;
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
    *(uint8_t*)0x7fff001fef2f = t343;
    *(uint8_t*)0x7fff001fef2e = t344;
    *(uint8_t*)0x7fff001fef2d = t345;
    *(uint8_t*)0x7fff001fef2c = t346;
    *(uint8_t*)0x7fff001fef2b = t347;
    *(uint8_t*)0x7fff001fef2a = t348;
    *(uint8_t*)0x7fff001fef29 = t349;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t350;
    *(uint8_t*)0x7fff001fef3e = t351;
    *(uint8_t*)0x7fff001fef3d = t352;
    *(uint8_t*)0x7fff001fef3c = t353;
    *(uint8_t*)0x7fff001fef3b = t354;
    *(uint8_t*)0x7fff001fef3a = t355;
    *(uint8_t*)0x7fff001fef39 = t356;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t357;
    *(uint8_t*)0x7fff001fef46 = t358;
    *(uint8_t*)0x7fff001fef45 = t359;
    *(uint8_t*)0x7fff001fef44 = t360;
    *(uint8_t*)0x7fff001fef43 = t361;
    *(uint8_t*)0x7fff001fef42 = t362;
    *(uint8_t*)0x7fff001fef41 = t363;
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
    *(uint8_t*)0x7fff001fef67 = t364;
    *(uint8_t*)0x7fff001fef66 = t365;
    *(uint8_t*)0x7fff001fef65 = t366;
    *(uint8_t*)0x7fff001fef64 = t367;
    *(uint8_t*)0x7fff001fef63 = t368;
    *(uint8_t*)0x7fff001fef62 = t369;
    *(uint8_t*)0x7fff001fef61 = t370;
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
    *(uint8_t*)0x7fff001fef97 = t371;
    *(uint8_t*)0x7fff001fef96 = t372;
    *(uint8_t*)0x7fff001fef95 = t373;
    *(uint8_t*)0x7fff001fef94 = t374;
    *(uint8_t*)0x7fff001fef93 = t375;
    *(uint8_t*)0x7fff001fef92 = t376;
    *(uint8_t*)0x7fff001fef91 = t377;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t378;
    *(uint8_t*)0x7fff001fef9e = t379;
    *(uint8_t*)0x7fff001fef9d = t380;
    *(uint8_t*)0x7fff001fef9c = t381;
    *(uint8_t*)0x7fff001fef9b = t382;
    *(uint8_t*)0x7fff001fef9a = t383;
    *(uint8_t*)0x7fff001fef99 = t384;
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
    *(uint8_t*)0x7fff001fefb7 = t385;
    *(uint8_t*)0x7fff001fefb6 = t386;
    *(uint8_t*)0x7fff001fefb5 = t387;
    *(uint8_t*)0x7fff001fefb4 = t388;
    *(uint8_t*)0x7fff001fefb3 = t389;
    *(uint8_t*)0x7fff001fefb2 = t390;
    *(uint8_t*)0x7fff001fefb1 = t391;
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

    // 0x14041fe89: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14221ffbd: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14221ffce: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141bbc4ec: push rbp
    *(uint8_t*)0x7fff001fee37 = t364;
    *(uint8_t*)0x7fff001fee36 = t365;
    *(uint8_t*)0x7fff001fee35 = t366;
    *(uint8_t*)0x7fff001fee34 = t367;
    *(uint8_t*)0x7fff001fee33 = t368;
    *(uint8_t*)0x7fff001fee32 = t369;
    *(uint8_t*)0x7fff001fee31 = t370;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141bbc4fb: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0xf9;
    *(uint8_t*)0x7fff001fed56 = 0x6c;
    *(uint8_t*)0x7fff001fed55 = 0xb5;
    *(uint8_t*)0x7fff001fed54 = 0x14;
    *(uint8_t*)0x7fff001fed53 = 0x2a;
    *(uint8_t*)0x7fff001fed52 = 0x3f;
    *(uint8_t*)0x7fff001fed51 = 0x4;
    *(uint64_t*)0x7fff001fed50 = v2792;

    // 0x141bbc507: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t392;
    *(uint8_t*)0x7fff001fee26 = t393;
    *(uint8_t*)0x7fff001fee25 = t394;
    *(uint8_t*)0x7fff001fee24 = t395;
    *(uint8_t*)0x7fff001fee23 = t396;
    *(uint8_t*)0x7fff001fee22 = t397;
    *(uint8_t*)0x7fff001fee21 = t398;
    *(uint64_t*)0x7fff001fee20 = v2805;

    // 0x141bbc510: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t399;
    *(uint8_t*)0x7fff001fedc6 = t400;
    *(uint8_t*)0x7fff001fedc5 = t401;
    *(uint8_t*)0x7fff001fedc4 = t402;
    *(uint8_t*)0x7fff001fedc3 = t403;
    *(uint8_t*)0x7fff001fedc2 = t404;
    *(uint8_t*)0x7fff001fedc1 = t405;
    *(uint64_t*)0x7fff001fedc0 = v2818;

    // 0x141bbc519: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v2831;

    // 0x141bbc525: mov qword ptr [rbp - 8], rdi
    *(uint64_t*)0x7fff001fee28 = v2844;

    // 0x141bbc53e: cmp r9, rax
    *(bytes<0>*)<sym> = 0x7d2b270b6804e9c0;

    // 0x141bbc5b2: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t406;
    *(uint8_t*)0x7fff001fed96 = t407;
    *(uint8_t*)0x7fff001fed95 = t408;
    *(uint8_t*)0x7fff001fed94 = t409;
    *(uint8_t*)0x7fff001fed93 = t410;
    *(uint8_t*)0x7fff001fed92 = t411;
    *(uint8_t*)0x7fff001fed91 = t412;
    *(uint64_t*)0x7fff001fed90 = v2967;

    // 0x141bbc5c1: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t413;
    *(uint8_t*)0x7fff001fee06 = t414;
    *(uint8_t*)0x7fff001fee05 = t415;
    *(uint8_t*)0x7fff001fee04 = t416;
    *(uint8_t*)0x7fff001fee03 = t417;
    *(uint8_t*)0x7fff001fee02 = t418;
    *(uint8_t*)0x7fff001fee01 = t419;
    *(uint64_t*)0x7fff001fee00 = v2980;

    // 0x141bbc5cd: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x1;
    *(uint8_t*)0x7fff001fed63 = 0x40;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x3d;
    *(uint64_t*)0x7fff001fed60 = v2993;

    // 0x141bbc5dc: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t420;
    *(uint8_t*)0x7fff001fed8e = t421;
    *(uint8_t*)0x7fff001fed8d = t422;
    *(uint8_t*)0x7fff001fed8c = t423;
    *(uint8_t*)0x7fff001fed8b = t424;
    *(uint8_t*)0x7fff001fed8a = t425;
    *(uint8_t*)0x7fff001fed89 = t426;
    *(uint64_t*)0x7fff001fed88 = v3006;

    // 0x141bbc5eb: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v3019;

    // 0x141bbc5fa: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = t427;
    *(uint8_t*)0x7fff001fecfe = t428;
    *(uint8_t*)0x7fff001fecfd = t429;
    *(uint8_t*)0x7fff001fecfc = t430;
    *(uint8_t*)0x7fff001fecfb = t431;
    *(uint8_t*)0x7fff001fecfa = t432;
    *(uint8_t*)0x7fff001fecf9 = t433;
    *(uint64_t*)0x7fff001fecf8 = v3032;

    // 0x141bbc609: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t434;
    *(uint8_t*)0x7fff001fedce = t435;
    *(uint8_t*)0x7fff001fedcd = t436;
    *(uint8_t*)0x7fff001fedcc = t437;
    *(uint8_t*)0x7fff001fedcb = t438;
    *(uint8_t*)0x7fff001fedca = t439;
    *(uint8_t*)0x7fff001fedc9 = t440;
    *(uint64_t*)0x7fff001fedc8 = v3045;

    // 0x141bbc61d: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = t441;
    *(uint8_t*)0x7fff001fecf6 = t442;
    *(uint8_t*)0x7fff001fecf5 = t443;
    *(uint8_t*)0x7fff001fecf4 = t444;
    *(uint8_t*)0x7fff001fecf3 = t445;
    *(uint8_t*)0x7fff001fecf2 = t446;
    *(uint8_t*)0x7fff001fecf1 = t447;
    *(uint64_t*)0x7fff001fecf0 = v3060;

    // 0x141bbc624: mov dword ptr [rcx + rsi], ebx
    *(uint8_t*)0x7fff001feceb = 0xb4;
    *(uint8_t*)0x7fff001fecea = 0xe3;
    *(uint8_t*)0x7fff001fece9 = 0x6e;
    *(uint32_t*)0x7fff001fece8 = 0xb4e36e84;

    // 0x141bbc631: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = 0x14;
    *(uint8_t*)0x7fff001fedfe = 0xfb;
    *(uint8_t*)0x7fff001fedfd = 0xe6;
    *(uint8_t*)0x7fff001fedfc = 0xdd;
    *(uint8_t*)0x7fff001fedfb = 0x1f;
    *(uint8_t*)0x7fff001fedfa = 0xf4;
    *(uint8_t*)0x7fff001fedf9 = 0xd1;
    *(uint64_t*)0x7fff001fedf8 = v2946;

    // 0x141bbc65b: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v2907;

    // 0x141bbc6a3: mov qword ptr [rbp - 0x130], r12
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x7f;
    *(uint8_t*)0x7fff001fed04 = 0xff;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x1f;
    *(uint8_t*)0x7fff001fed01 = 0xee;
    *(uint64_t*)0x7fff001fed00 = v2673;

    // 0x141bbc75b: mov qword ptr [rbp - 0x20], r14
    *(uint64_t*)0x7fff001fee10 = v2876;

    // 0x141bbc7a1: mov r12d, r9d
    *(bytes<0>*)<sym> = t448;

    // 0x141bbc7a4: and r12d, edx
    *(bytes<0>*)<sym> = t449;

    // 0x141bbc7aa: add eax, r9d
    *(bytes<0>*)<sym> = t450;

    // 0x141bbc7ad: and eax, edx
    *(bytes<0>*)<sym> = t451;

    // 0x141bbc7b5: mov qword ptr [rbp - 0x128], r11
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0xb4;
    *(uint8_t*)0x7fff001fed0a = 0xe3;
    *(uint8_t*)0x7fff001fed09 = 0x6e;
    *(uint64_t*)0x7fff001fed08 = v3522;

    // 0x141bbc7c7: mov r15d, r13d
    *(bytes<0>*)<sym> = t452;

    // 0x141bbc7ca: and r15d, edx
    *(bytes<0>*)<sym> = t453;

    // 0x141bbc7d0: cmp r12d, eax
    *(bytes<0>*)<sym> = t454;

    // 0x141bbc7d7: add ecx, r11d
    *(bytes<0>*)<sym> = t455;

    // 0x141bbc7da: add r13d, ecx
    *(bytes<0>*)<sym> = t456;

    // 0x141bbc7f2: add r9d, r13d
    *(bytes<0>*)<sym> = t457;

    // 0x141bbc7f5: and r12d, edx
    *(bytes<0>*)<sym> = t458;

    // 0x141bbc7fb: cmp r15d, r12d
    *(bytes<0>*)<sym> = t459;

    // 0x141bbc805: test ecx, 0x3ffffff
    *(bytes<0>*)<sym> = t460;

    // 0x141bbc80f: and r15d, r11d
    *(bytes<0>*)<sym> = t461;

    // 0x141bbc812: or r15d, r13d
    *(bytes<0>*)<sym> = t462;

    // 0x141bbc815: add r15d, r9d
    *(bytes<0>*)<sym> = t463;

    // 0x141bbc912: cmp r10, 1
    *(bytes<0>*)<sym> = 0xefee7fff7beffffd;

    // 0x141bbc916: mov ebx, ecx
    *(bytes<0>*)<sym> = t464;

    // 0x141bbc921: mov r9d, ebx
    *(bytes<0>*)<sym> = t465;

    // 0x141bbc927: cmp cl, bl
    *(bytes<0>*)<sym> = t466;

    // 0x141bbc930: cmp bl, r9b
    *(bytes<0>*)<sym> = t467;

    // 0x141bbc933: mov ecx, eax
    *(bytes<0>*)<sym> = t468;

    // 0x141bbc938: lea edx, [rcx*8]
    *(bytes<0>*)<sym> = t469;

    // 0x141bbc942: cmp cl, al
    *(bytes<0>*)<sym> = t470;

    // 0x141bbca53: mov dword ptr [rbp - 0xac], edx
    *(uint8_t*)0x7fff001fed87 = t471;
    *(uint8_t*)0x7fff001fed86 = t472;
    *(uint8_t*)0x7fff001fed85 = t473;
    *(uint8_t*)0x7fff001fed84 = t474;
    *(uint32_t*)0x7fff001fed84 = t475;

    // 0x141bbca6b: mov byte ptr [r8 + r13], dl
    *(uint8_t*)0x7fff001fece8 = t474;
    *(uint8_t*)0x7fff001fece8 = t474;

    // 0x141bbca6f: sete byte ptr [r9 + r13]
    *(uint8_t*)0x7fff001fece8 = t476;
    *(uint8_t*)0x7fff001fece8 = t476;

    // 0x141bbcb7f: sete byte ptr [rdi + r13]
    *(uint8_t*)0x7fff001fece8 = t477;
    *(uint8_t*)0x7fff001fece8 = t477;

    // 0x141bbcb9e: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v4765;

    // 0x141bbcbb6: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v4789;

    // 0x141bbcbd8: cmp r14, rax
    *(bytes<0>*)<sym> = 0x914d0cd414777e3d;

    // 0x141bbcbeb: cmp r14, rax
    *(bytes<0>*)<sym> = 0x914d0cd414777e3e;

    // 0x141bbcbf1: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v4861;

    // 0x141bbccd3: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v4977;

    // 0x141bbcd4c: sete byte ptr [rax + r13]
    *(uint8_t*)0x7fff001fece8 = 0x1;

    // 0x141bbcdaa: cmp r10, rdi
    *(bytes<0>*)<sym> = 0x8bb89564d469abf9;

    // 0x141bbcdb1: mov qword ptr [rbp - 0xd8], r8
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v5391;

    // 0x141bbcdc4: cmp r10, r8
    *(bytes<0>*)<sym> = 0x8bb89564d469abfa;

    // 0x141bbce30: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v5543;

    // 0x141bbcebc: mov qword ptr [rbp - 0x110], r12
    *(uint8_t*)0x7fff001fed27 = 0xd;
    *(uint8_t*)0x7fff001fed26 = 0x58;
    *(uint8_t*)0x7fff001fed25 = 0x91;
    *(uint8_t*)0x7fff001fed24 = 0xe9;
    *(uint8_t*)0x7fff001fed23 = 0x2d;
    *(uint8_t*)0x7fff001fed22 = 0xef;
    *(uint8_t*)0x7fff001fed21 = 0xc1;
    *(uint64_t*)0x7fff001fed20 = v5727;

    // 0x141bbcf50: mov qword ptr [rbp - 0x30], r12
    *(uint8_t*)0x7fff001fee07 = 0xc1;
    *(uint8_t*)0x7fff001fee06 = 0x8b;
    *(uint8_t*)0x7fff001fee05 = 0x35;
    *(uint8_t*)0x7fff001fee04 = 0x23;
    *(uint8_t*)0x7fff001fee03 = 0x17;
    *(uint8_t*)0x7fff001fee02 = 0x4e;
    *(uint8_t*)0x7fff001fee01 = 0xfc;
    *(uint64_t*)0x7fff001fee00 = v5919;

    // 0x141bbcfeb: mov qword ptr [rbp - 0x118], r11
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x1;
    *(uint8_t*)0x7fff001fed1b = 0x40;
    *(uint8_t*)0x7fff001fed1a = 0x14;
    *(uint8_t*)0x7fff001fed19 = 0xff;
    *(uint64_t*)0x7fff001fed18 = v6089;

    // 0x141bbd08c: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t478;
    *(uint8_t*)0x7fff001fedee = t479;
    *(uint8_t*)0x7fff001feded = t480;
    *(uint8_t*)0x7fff001fedec = t481;
    *(uint8_t*)0x7fff001fedeb = t482;
    *(uint8_t*)0x7fff001fedea = t483;
    *(uint8_t*)0x7fff001fede9 = t484;
    *(uint64_t*)0x7fff001fede8 = v6272;

    // 0x141bbd0aa: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t485;
    *(uint8_t*)0x7fff001fede6 = t486;
    *(uint8_t*)0x7fff001fede5 = t487;
    *(uint8_t*)0x7fff001fede4 = t488;
    *(uint8_t*)0x7fff001fede3 = t489;
    *(uint8_t*)0x7fff001fede2 = t490;
    *(uint8_t*)0x7fff001fede1 = t491;
    *(uint64_t*)0x7fff001fede0 = v6312;

    // 0x141bbd0dd: mov qword ptr [rbp - 0x120], rbx
    *(uint8_t*)0x7fff001fed17 = t492;
    *(uint8_t*)0x7fff001fed16 = t493;
    *(uint8_t*)0x7fff001fed15 = t494;
    *(uint8_t*)0x7fff001fed14 = t495;
    *(uint8_t*)0x7fff001fed13 = t496;
    *(uint8_t*)0x7fff001fed12 = t497;
    *(uint8_t*)0x7fff001fed11 = t498;
    *(uint64_t*)0x7fff001fed10 = v6383;

    // 0x141bbd0f7: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t499;
    *(uint8_t*)0x7fff001fed36 = t500;
    *(uint8_t*)0x7fff001fed35 = t501;
    *(uint8_t*)0x7fff001fed34 = t502;
    *(uint8_t*)0x7fff001fed33 = t503;
    *(uint8_t*)0x7fff001fed32 = t504;
    *(uint8_t*)0x7fff001fed31 = t505;
    *(uint64_t*)0x7fff001fed30 = v6410;

    // 0x141bbd114: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v6442;

    // 0x141bbd14c: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v6494;

    // 0x141bbd1a4: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v6609;

    // 0x141bbd24a: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v6807;

    // 0x141bbd258: mov qword ptr [rbp - 0xf0], r10
    *(uint8_t*)0x7fff001fed47 = 0x5f;
    *(uint8_t*)0x7fff001fed46 = 0x7e;
    *(uint8_t*)0x7fff001fed45 = 0x7e;
    *(uint8_t*)0x7fff001fed44 = 0xbb;
    *(uint8_t*)0x7fff001fed43 = 0xff;
    *(uint8_t*)0x7fff001fed42 = 0xf7;
    *(uint8_t*)0x7fff001fed41 = 0xe5;
    *(uint64_t*)0x7fff001fed40 = v6824;

    // 0x141bbd2a3: mov qword ptr [rbp - 0xe8], rdi
    *(uint8_t*)0x7fff001fed4f = 0x1d;
    *(uint8_t*)0x7fff001fed4e = 0x10;
    *(uint8_t*)0x7fff001fed4d = 0xc6;
    *(uint8_t*)0x7fff001fed4c = 0xde;
    *(uint8_t*)0x7fff001fed4b = 0xa9;
    *(uint8_t*)0x7fff001fed4a = 0x6a;
    *(uint8_t*)0x7fff001fed49 = 0x41;
    *(uint64_t*)0x7fff001fed48 = v6918;

    // 0x141bbd2db: mov qword ptr [rbp - 0xc0], r11
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v6982;

    // 0x141bbd3e3: mov qword ptr [rbp - 0x28], rbx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v7282;

    // 0x141bbd42d: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x4cbbf11bae9f84f0;

    // 0x141bbd46c: mov qword ptr [rbp - 0x108], r11
    *(uint8_t*)0x7fff001fed2f = 0x9e;
    *(uint8_t*)0x7fff001fed2e = 0x1c;
    *(uint8_t*)0x7fff001fed2d = 0xb5;
    *(uint8_t*)0x7fff001fed2c = 0xd8;
    *(uint8_t*)0x7fff001fed2b = 0x4d;
    *(uint8_t*)0x7fff001fed2a = 0x36;
    *(uint8_t*)0x7fff001fed29 = 0x45;
    *(uint64_t*)0x7fff001fed28 = v7445;

    // 0x141bbd4d6: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = 0xf9;
    *(uint8_t*)0x7fff001fedae = 0xc5;
    *(uint8_t*)0x7fff001fedad = 0xfb;
    *(uint8_t*)0x7fff001fedac = 0xd0;
    *(uint8_t*)0x7fff001fedab = 0x98;
    *(uint8_t*)0x7fff001fedaa = 0x9a;
    *(uint8_t*)0x7fff001feda9 = 0x30;
    *(uint64_t*)0x7fff001feda8 = v7601;

    // 0x141bbd4ef: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v7632;

    // 0x141bbd4fd: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v7652;

    // 0x141bbd58a: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v7874;

    // 0x141bbd5c7: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v7940;

    // 0x141bbd5ea: mov qword ptr [rbp - 0x50], r12
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v7982;

    // 0x141bbd5fb: movzx ecx, cl
    *(bytes<0>*)<sym> = t506;
    *(bytes<0>*)<sym> = t507;

    // 0x141bbd5fe: and ecx, edx
    *(bytes<0>*)<sym> = t508;

    // 0x141bbd606: and edx, ecx
    *(bytes<0>*)<sym> = t509;

    // 0x141bbd619: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = t510;
    *(uint8_t*)0x7fff001fedce = t511;
    *(uint8_t*)0x7fff001fedcd = t512;
    *(uint8_t*)0x7fff001fedcc = t513;
    *(uint8_t*)0x7fff001fedcb = t514;
    *(uint8_t*)0x7fff001fedca = t515;
    *(uint8_t*)0x7fff001fedc9 = t516;
    *(uint64_t*)0x7fff001fedc8 = v8053;

    // 0x141bbd627: mov qword ptr [rbp - 0x20], r13
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v7389;

    // 0x141bbd635: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t517;
    *(uint8_t*)0x7fff001fedc6 = t518;
    *(uint8_t*)0x7fff001fedc5 = t519;
    *(uint8_t*)0x7fff001fedc4 = t520;
    *(uint8_t*)0x7fff001fedc3 = t521;
    *(uint8_t*)0x7fff001fedc2 = t522;
    *(uint8_t*)0x7fff001fedc1 = t523;
    *(uint64_t*)0x7fff001fedc0 = v8114;

    // 0x141bbd6a9: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v8258;

    // 0x141bbd6bb: or eax, r12d
    *(bytes<0>*)<sym> = t524;

    // 0x141bbd6be: lea edx, [r12 + r13]
    *(bytes<0>*)<sym> = t524;

    // 0x141bbd6c2: mov dword ptr [rbp - 0x48], edx
    *(uint8_t*)0x7fff001fedeb = t525;
    *(uint8_t*)0x7fff001fedea = t526;
    *(uint8_t*)0x7fff001fede9 = t527;
    *(uint32_t*)0x7fff001fede8 = v8291;

    // 0x141bbd6c9: mov qword ptr [rbp - 8], rdi
    *(uint64_t*)0x7fff001fee28 = v8303;

    // 0x141bbd6cd: mov ecx, r12d
    *(bytes<0>*)<sym> = t524;

    // 0x141bbd6d5: and ecx, esi
    *(bytes<0>*)<sym> = t528;

    // 0x141bbd6d7: and edx, esi
    *(bytes<0>*)<sym> = t529;

    // 0x141bbd6e6: mov r9d, eax
    *(bytes<0>*)<sym> = t530;

    // 0x141bbd6e9: and r9d, esi
    *(bytes<0>*)<sym> = t531;

    // 0x141bbd6f9: lea ebx, [rsi + rax]
    *(bytes<0>*)<sym> = t530;

    // 0x141bbd6fc: or eax, esi
    *(bytes<0>*)<sym> = t530;

    // 0x141bbd700: cmp ecx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141bbd709: cmp r15d, edx
    *(bytes<0>*)<sym> = t532;

    // 0x141bbd715: and r8d, r11d
    *(bytes<0>*)<sym> = t533;

    // 0x141bbd71a: sub ebx, r10d
    *(bytes<0>*)<sym> = t534;

    // 0x141bbd71d: and r11d, ebx
    *(bytes<0>*)<sym> = t535;

    // 0x141bbd737: or ebx, r14d
    *(bytes<0>*)<sym> = t536;

    // 0x141bbd73c: cmp r9d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141bbd747: test esi, 0x3ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141bbd759: cmp r11d, r8d
    *(bytes<0>*)<sym> = t537;

    // 0x141bbd771: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v8587;

    // 0x141bbd778: add eax, r10d
    *(bytes<0>*)<sym> = t538;

    // 0x141bbd77b: neg eax
    *(bytes<0>*)<sym> = t539;

    // 0x141bbd77f: test eax, 0x3ffffff
    *(bytes<0>*)<sym> = t540;

    // 0x141bbd788: and esi, r10d
    *(bytes<0>*)<sym> = t541;

    // 0x141bbd78b: or esi, ecx
    *(bytes<0>*)<sym> = t542;

    // 0x141bbd78d: add esi, ebx
    *(bytes<0>*)<sym> = t543;

    // 0x141bbd78f: add edx, r14d
    *(bytes<0>*)<sym> = t536;

    // 0x141bbd795: sub edx, esi
    *(bytes<0>*)<sym> = t544;

    // 0x141bbd7ab: mov qword ptr [rbp - 0x58], r15
    *(uint8_t*)0x7fff001feddf = t545;
    *(uint8_t*)0x7fff001fedde = t546;
    *(uint8_t*)0x7fff001feddd = t547;
    *(uint8_t*)0x7fff001feddc = t548;
    *(uint8_t*)0x7fff001feddb = t549;
    *(uint8_t*)0x7fff001fedda = t550;
    *(uint8_t*)0x7fff001fedd9 = t551;
    *(uint64_t*)0x7fff001fedd8 = v8703;

    // 0x141bbd810: or ebx, r8d
    *(bytes<0>*)<sym> = t552;

    // 0x141bbd813: cmp rdx, rsi
    *(bytes<0>*)<sym> = t553;

    // 0x141bbd816: adc r11d, r8d
    *(bytes<0>*)<sym> = t554;

    // 0x141bbd81c: cmp rdx, rcx
    *(bytes<0>*)<sym> = v8811;

    // 0x141bbd81f: sbb r11d, ebx
    *(bytes<0>*)<sym> = t555;

    // 0x141bbd833: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t556;
    *(uint8_t*)0x7fff001fed8e = t557;
    *(uint8_t*)0x7fff001fed8d = t558;
    *(uint8_t*)0x7fff001fed8c = t559;
    *(uint8_t*)0x7fff001fed8b = t560;
    *(uint8_t*)0x7fff001fed8a = t561;
    *(uint8_t*)0x7fff001fed89 = t562;
    *(uint64_t*)0x7fff001fed88 = v8903;

    // 0x141bbd842: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v8924;

    // 0x141bbd856: and ebx, esi
    *(bytes<0>*)<sym> = t563;

    // 0x141bbd873: lea r10d, [r14 + rcx]
    *(bytes<0>*)<sym> = t564;

    // 0x141bbd877: or r14d, ecx
    *(bytes<0>*)<sym> = t564;

    // 0x141bbd87c: cmp eax, ebx
    *(bytes<0>*)<sym> = t565;

    // 0x141bbd883: cmp r9d, ebx
    *(bytes<0>*)<sym> = t565;

    // 0x141bbd88c: add r10d, edx
    *(bytes<0>*)<sym> = t566;

    // 0x141bbd892: and r9d, esi
    *(bytes<0>*)<sym> = t567;

    // 0x141bbd895: sub r10d, r14d
    *(bytes<0>*)<sym> = t568;

    // 0x141bbd898: sub r10d, eax
    *(bytes<0>*)<sym> = t569;

    // 0x141bbd89b: and esi, r10d
    *(bytes<0>*)<sym> = t570;

    // 0x141bbd8a5: mov qword ptr [rbp - 8], rbx
    *(uint8_t*)0x7fff001fee2f = t571;
    *(uint8_t*)0x7fff001fee2e = t572;
    *(uint8_t*)0x7fff001fee2d = t573;
    *(uint8_t*)0x7fff001fee2c = t574;
    *(uint8_t*)0x7fff001fee2b = t575;
    *(uint8_t*)0x7fff001fee2a = t576;
    *(uint8_t*)0x7fff001fee29 = t577;
    *(uint64_t*)0x7fff001fee28 = v9103;

    // 0x141bbd8ad: mov qword ptr [rbp - 0xa0], r12
    *(uint8_t*)0x7fff001fed97 = t578;
    *(uint8_t*)0x7fff001fed96 = t579;
    *(uint8_t*)0x7fff001fed95 = t580;
    *(uint8_t*)0x7fff001fed94 = t581;
    *(uint8_t*)0x7fff001fed93 = t582;
    *(uint8_t*)0x7fff001fed92 = t583;
    *(uint8_t*)0x7fff001fed91 = t584;
    *(uint64_t*)0x7fff001fed90 = v9121;

    // 0x141bbd8be: cmp r8d, r9d
    *(bytes<0>*)<sym> = t585;

    // 0x141bbd8da: mov qword ptr [r10 + r13], r12
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v9169;

    // 0x141bbd8de: add ecx, edx
    *(bytes<0>*)<sym> = t586;

    // 0x141bbd8e0: test ecx, 0xfffffff
    *(bytes<0>*)<sym> = t587;

    // 0x141bbd8ee: cmp esi, r9d
    *(bytes<0>*)<sym> = t588;

    // 0x141bbd8ff: mov qword ptr [r10], r12
    *(uint8_t*)0x7fff001fee47 = 0xf9;
    *(uint8_t*)0x7fff001fee46 = 0xc5;
    *(uint8_t*)0x7fff001fee45 = 0xfb;
    *(uint8_t*)0x7fff001fee44 = 0xd0;
    *(uint8_t*)0x7fff001fee43 = 0x98;
    *(uint8_t*)0x7fff001fee42 = 0x9a;
    *(uint8_t*)0x7fff001fee41 = 0x30;
    *(uint64_t*)0x7fff001fee40 = v9224;

    // 0x141bbd909: mov qword ptr [r10 + 8], rsi
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v9237;

    // 0x141bbd911: mov qword ptr [r10 + 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = t589;
    *(uint8_t*)0x7fff001fee76 = t590;
    *(uint8_t*)0x7fff001fee75 = t591;
    *(uint8_t*)0x7fff001fee74 = t592;
    *(uint8_t*)0x7fff001fee73 = t593;
    *(uint8_t*)0x7fff001fee72 = t594;
    *(uint8_t*)0x7fff001fee71 = t595;
    *(uint64_t*)0x7fff001fee70 = v9250;

    // 0x141bbd919: mov qword ptr [r10 + 0x48], rsi
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x0;
    *(uint64_t*)0x7fff001fee88 = v9263;

    // 0x141bbd91d: mov qword ptr [r10 + 0x50], rdi
    *(uint8_t*)0x7fff001fee97 = t596;
    *(uint8_t*)0x7fff001fee96 = t597;
    *(uint8_t*)0x7fff001fee95 = t598;
    *(uint8_t*)0x7fff001fee94 = t599;
    *(uint8_t*)0x7fff001fee93 = t600;
    *(uint8_t*)0x7fff001fee92 = t601;
    *(uint8_t*)0x7fff001fee91 = t602;
    *(uint64_t*)0x7fff001fee90 = v8769;

    // 0x141bbd924: add r14d, eax
    *(bytes<0>*)<sym> = t603;

    // 0x141bbd927: neg r14d
    *(bytes<0>*)<sym> = t604;

    // 0x141bbd92a: test r14d, 0xfffffff
    *(bytes<0>*)<sym> = t605;

    // 0x141bbd957: movzx ecx, r15b
    *(bytes<0>*)<sym> = t606;
    *(bytes<0>*)<sym> = t607;

    // 0x141bbd9d2: mov qword ptr [r10 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t608;
    *(uint8_t*)0x7fff001fef2e = t609;
    *(uint8_t*)0x7fff001fef2d = t610;
    *(uint8_t*)0x7fff001fef2c = t611;
    *(uint8_t*)0x7fff001fef2b = t612;
    *(uint8_t*)0x7fff001fef2a = t613;
    *(uint8_t*)0x7fff001fef29 = t614;
    *(uint64_t*)0x7fff001fef28 = v9532;

    // 0x141bbda38: movzx ecx, byte ptr [rbp - 0xac]
    *(bytes<0>*)<sym> = t615;

    // 0x141bbda67: mov qword ptr [r10 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v9689;

    // 0x141bbda93: mov qword ptr [r10 + 0xf8], rcx
    *(uint8_t*)0x7fff001fef3f = t616;
    *(uint8_t*)0x7fff001fef3e = t617;
    *(uint8_t*)0x7fff001fef3d = t618;
    *(uint8_t*)0x7fff001fef3c = t619;
    *(uint8_t*)0x7fff001fef3b = t620;
    *(uint8_t*)0x7fff001fef3a = t621;
    *(uint8_t*)0x7fff001fef39 = t622;
    *(uint64_t*)0x7fff001fef38 = v9752;

    // 0x141bbdacb: mov qword ptr [r10 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t623;
    *(uint8_t*)0x7fff001fefb6 = t624;
    *(uint8_t*)0x7fff001fefb5 = t625;
    *(uint8_t*)0x7fff001fefb4 = t626;
    *(uint8_t*)0x7fff001fefb3 = t627;
    *(uint8_t*)0x7fff001fefb2 = t628;
    *(uint8_t*)0x7fff001fefb1 = t629;
    *(uint64_t*)0x7fff001fefb0 = v9821;

    // 0x141bbdb29: mov qword ptr [r10 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v9915;

    // 0x141bbdb66: mov qword ptr [r10 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v9970;

    // 0x1403974c9: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x39;
    *(uint8_t*)0x7fff001fee39 = 0x74;
    *(uint64_t*)0x7fff001fee38 = 0x1403974ce;

    // 0x1403974d6: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x39;
    *(uint8_t*)0x7fff001feff9 = 0x74;
    *(uint64_t*)0x7fff001feff8 = 0x1403974da;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t630;
    *(uint8_t*)0x7fff001feff6 = t631;
    *(uint8_t*)0x7fff001feff5 = t632;
    *(uint8_t*)0x7fff001feff4 = t633;
    *(uint8_t*)0x7fff001feff3 = t634;
    *(uint8_t*)0x7fff001feff2 = t635;
    *(uint8_t*)0x7fff001feff1 = t636;
    *(uint64_t*)0x7fff001feff0 = v10223;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t637;
    *(uint8_t*)0x7fff001fefee = t638;
    *(uint8_t*)0x7fff001fefed = t639;
    *(uint8_t*)0x7fff001fefec = t640;
    *(uint8_t*)0x7fff001fefeb = t641;
    *(uint8_t*)0x7fff001fefea = t642;
    *(uint8_t*)0x7fff001fefe9 = t643;
    *(uint64_t*)0x7fff001fefe8 = v10231;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t644;
    *(uint8_t*)0x7fff001fefe6 = t645;
    *(uint8_t*)0x7fff001fefe5 = t646;
    *(uint8_t*)0x7fff001fefe4 = t647;
    *(uint8_t*)0x7fff001fefe3 = t648;
    *(uint8_t*)0x7fff001fefe2 = t649;
    *(uint8_t*)0x7fff001fefe1 = t650;
    *(uint64_t*)0x7fff001fefe0 = v10263;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t651;
    *(uint8_t*)0x7fff001fefde = t652;
    *(uint8_t*)0x7fff001fefdd = t653;
    *(uint8_t*)0x7fff001fefdc = t654;
    *(uint8_t*)0x7fff001fefdb = t655;
    *(uint8_t*)0x7fff001fefda = t656;
    *(uint8_t*)0x7fff001fefd9 = t657;
    *(uint64_t*)0x7fff001fefd8 = v10261;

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
    *(uint8_t*)0x0 = t658;
    *(uint8_t*)0x0 = t658;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t659;
    *(uint8_t*)0x0 = t659;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t660;
    *(uint8_t*)0x0 = t660;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t661;
    *(uint8_t*)0x0 = t661;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t662;
    *(uint8_t*)0x0 = t662;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t663;
    *(uint8_t*)0x0 = t663;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t664;
    *(uint8_t*)0x0 = t664;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t665;
    *(uint8_t*)0x0 = t665;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t666;
    *(uint8_t*)0x0 = t666;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t667;
    *(uint8_t*)0x0 = t667;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t668;
    *(uint8_t*)0x0 = t668;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t669;
    *(uint8_t*)0x0 = t669;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t670;
    *(uint8_t*)0x0 = t670;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t671;
    *(uint8_t*)0x0 = t671;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t672;
    *(uint8_t*)0x0 = t672;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t673;
    *(uint8_t*)0x0 = t673;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t674;
    *(uint8_t*)0x0 = t674;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t675;
    *(uint8_t*)0x0 = t675;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t676;
    *(uint8_t*)0x0 = t676;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t677;
    *(uint8_t*)0x0 = t677;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t678;
    *(uint8_t*)0x0 = t678;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t679;
    *(uint8_t*)0x0 = t679;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t680;
    *(uint8_t*)0x0 = t680;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t681;
    *(uint8_t*)0x0 = t681;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t682;
    *(uint8_t*)0x0 = t682;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t683;
    *(uint8_t*)0x0 = t683;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t684;
    *(uint8_t*)0x0 = t684;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t685;
    *(uint8_t*)0x0 = t685;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t686;
    *(uint8_t*)0x0 = t686;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t687;
    *(uint8_t*)0x0 = t687;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t688;
    *(uint8_t*)0x0 = t688;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t689;
    *(uint8_t*)0x0 = t689;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t690;
    *(uint8_t*)0x0 = t690;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t691;
    *(uint8_t*)0x0 = t691;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t692;
    *(uint8_t*)0x0 = t692;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t693;
    *(uint8_t*)0x0 = t693;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t694;
    *(uint8_t*)0x0 = t694;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t695;
    *(uint8_t*)0x0 = t695;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t696;
    *(uint8_t*)0x0 = t696;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t697;
    *(uint8_t*)0x0 = t697;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t698;
    *(uint8_t*)0x0 = t698;
```
