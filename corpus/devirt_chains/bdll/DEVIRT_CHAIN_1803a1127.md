# Devirtualized pseudocode — chain bdll_1803a1127

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803a1127` |
| seed | `0x961e32e0971f5f34` |
| insns_emulated | `3612` |
| expected_insns | `1169` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xf8d9d311a58088e6` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1157 |
| raw mem_writes | 6008 |
| stmts after lifting | 2609 |
| constant-only writes before fold | 1300 |
| constant-only writes after fold  | 1300 |
| byte-stores coalesced | 217 |
| stmts killed by DCE | 720 |
| CSE duplicate RHS avoided | 22 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.51 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001fef98
   rip = 0xf8d9d311a58088e8
```

## CSE common sub-expressions

```
    t1 = (v2822 - v2792)
    t2 = (v3372 & v3348)
    t3 = (v3359 >> 0x27)
    t4 = zext<?>(v3407)
    t5 = (v3408 << 0x27)
    t6 = (v3374 - v2820)
    t7 = (v3423 + v3416)
    t8 = (v4043 * v3981)
    t9 = zext<?>(v4053)
   t10 = (v4128 & v4126)
   t11 = (v4087 & v3348)
   t12 = (v4045 >> 0x27)
   t13 = zext<?>(v4159)
   t14 = (v4089 & v3348)
   t15 = (v4183 << 0x27)
   t16 = (v4168 | v4191)
   t17 = (v4126 & v4198)
   t18 = (v4212 >> 0x28)
   t19 = (v4214 * v4198)
   t20 = (v4191 >> 0x28)
   t21 = (v4225 * v3929)
   t22 = (v4221 + v4232)
   t23 = (v4205 * v4130)
   t24 = extract<127:64>((zext<?>(v4205) * zext<?>(v4130)))
   t25 = (v4249 >> 0x18)
   t26 = (v4236 << 0x28)
   t27 = (v4258 + v4244)
   t28 = zext<?>(v4273)
   t29 = (v4293 - v4286)
   t30 = (v4305 << 0x4)
   t31 = (v4314 & v4307)
   t32 = zext<?>(v4325)
   t33 = (v4344 >> 0x27)
   t34 = zext<?>(v4353)
   t35 = (v4361 & v3348)
   t36 = (v4295 & v3348)
   t37 = (v4377 & v3348)
   t38 = zext<?>(v4390)
   t39 = zext<?>(v4393)
   t40 = zext<?>(v4401)
   t41 = (v4323 | v4402)
   t42 = (v4297 >> 0x22)
   t43 = zext<?>(v4423)
   t44 = (v4431 >> 0x26)
   t45 = zext<?>(v4464)
   t46 = zext<?>(v4481)
   t47 = zext<?>(v4490)
   t48 = zext<?>(v4493)
   t49 = zext<?>(v4501)
   t50 = zext<?>(v4528)
   t51 = zext<?>(v4537)
   t52 = zext<?>(v4545)
   t53 = zext<?>(v4553)
   t54 = (v4564 >> 0x27)
   t55 = zext<?>(v4575)
   t56 = zext<?>(v4583)
   t57 = (v4573 << 0x26)
   t58 = (v4592 + v4409)
   t59 = (v4629 & v4610)
   t60 = (v4610 + v4562)
   t61 = (v4638 & v4386)
   t62 = concat(0x0, (((~(v4656) & ~(v4660)) == 1) ? 0x1 : 0x0))
   t63 = zext<?>(v4675)
   t64 = (v4676 << 0x27)
   t65 = (v4640 - v4685)
   t66 = (v4687 + v4678)
   t67 = (v4719 * v4562)
   t68 = zext<?>(v4727)
   t69 = zext<?>(v4730)
   t70 = zext<?>(v4740)
   t71 = zext<?>(v4743)
   t72 = zext<?>(v4751)
   t73 = zext<?>(v4754)
   t74 = zext<?>(v4763)
   t75 = (v4771 >> 0x1f)
   t76 = (v4782 >> 0x1f)
   t77 = zext<?>(v4802)
   t78 = zext<?>(v4805)
   t79 = concat(0x0, (((~(v4822) & ~(v4826)) == 1) ? 0x1 : 0x0))
   t80 = zext<?>(v4830)
   t81 = zext<?>(v4839)
   t82 = zext<?>(v4842)
   t83 = zext<?>(v4858)
   t84 = zext<?>(v4869)
   t85 = (v4859 << 0x1f)
   t86 = (v4877 | v4764)
   t87 = (v4891 >> 0x3e)
   t88 = (v4900 >> 0x3e)
   t89 = concat(extract<63:8>(v4902), ((extract<7:0>(v4902) + extract<7:0>(v4893)) + zext<?>(v4911)))
   t90 = concat(extract<63:8>(v4870), (((~(v4927) & ~(v4931)) == 1) ? 0x1 : 0x0))
   t91 = concat(extract<63:8>(v4843), ((v4940 == 1) ? 0x1 : 0x0))
   t92 = concat(0x0, ((((~(v4822) & ~(v4826)) == 1) ? 0x1 : 0x0) & ((v4940 == 1) ? 0x1 : 0x0)))
   t93 = concat(0x0, (((((~(v4822) & ~(v4826)) == 1) ? 0x1 : 0x0) & ((v4940 == 1) ? 0x1 : 0x0)) | (((~(v4927) & ~(v4931)) == 1) ? 0x1 : 0x0)))
   t94 = concat(0x0, ((((((~(v4822) & ~(v4826)) == 1) ? 0x1 : 0x0) & ((v4940 == 1) ? 0x1 : 0x0)) | (((~(v4927) & ~(v4931)) == 1) ? 0x1 : 0x0)) + ((extract<7:0>(v4902) + extract<7:0>(v4893)) + zext<?>(v4911))))
   t95 = (v4966 & v4884)
   t96 = zext<?>(v4976)
   t97 = (v4977 << 0x3e)
   t98 = (v4968 | v4979)
   t99 = (v5055 - v4986)
  t100 = (v5065 + v4986)
  t101 = (v5096 - v5069)
  t102 = (v5088 + v5098)
  t103 = (v5127 - v5069)
  t104 = (v5069 + v5168)
  t105 = (v5172 - v5168)
  t106 = (v5212 - v5219)
  t107 = (v5229 + v5221)
  t108 = (v5245 - v5219)
  t109 = (v5247 - v5239)
  t110 = (v5239 + v5219)
  t111 = (v5287 * v5285)
  t112 = (v5243 + v5329)
  t113 = (v5331 + 0x8)
  t114 = (v5333 & v5395)
  t115 = zext<?>(v5412)
  t116 = (v5397 - v5383)
  t117 = (v5413 << 0x27)
  t118 = (v5421 + v5429)
  t119 = (v6178 ^ v6174)
  t120 = (v6180 * v6174)
  t121 = (v6191 >> 0x3c)
  t122 = (v6200 >> 0x20)
  t123 = (v6202 >> (zext<64>(extract<7:0>(v6193)) & 0x3f))
  t124 = (v6218 ^ v6216)
  t125 = (v6220 * v6216)
  t126 = (v6231 >> 0x3c)
  t127 = (v6240 >> 0x20)
  t128 = (v6242 >> (zext<64>(extract<7:0>(v6233)) & 0x3f))
  t129 = (v6209 ^ v6187)
  t130 = (v6256 * v6174)
  t131 = (v6249 ^ v6227)
  t132 = (v6267 * v6216)
  t133 = (v6274 ^ v6263)
  t134 = (v6285 ^ v6278)
  t135 = (v6296 ^ v6294)
  t136 = (v6298 * v6294)
  t137 = (v6309 >> 0x3c)
  t138 = (v6318 >> 0x20)
  t139 = (v6320 >> (zext<64>(extract<7:0>(v6311)) & 0x3f))
  t140 = (v6327 ^ v6305)
  t141 = (v6334 * v6294)
  t142 = (v6341 ^ v6263)
  t143 = (v6352 ^ v6345)
  t144 = (v6363 ^ v6361)
  t145 = (v6365 * v6361)
  t146 = (v6376 >> 0x3c)
  t147 = (v6385 >> 0x20)
  t148 = (v6387 >> (zext<64>(extract<7:0>(v6378)) & 0x3f))
  t149 = (v6354 | v6287)
  t150 = (v6394 ^ v6372)
  t151 = (v6408 * v6361)
  t152 = (v6415 ^ v6263)
  t153 = (v6426 ^ v6419)
  t154 = (v6428 | v6401)
  t155 = concat(0x0, ((v6480 == 1) ? 0x1 : 0x0))
  t156 = zext<?>(v6486)
  t157 = (v6498 ^ v6496)
  t158 = (v6500 * v6496)
  t159 = (v6511 >> 0x3c)
  t160 = (v6520 >> 0x20)
  t161 = (v6522 >> (zext<64>(extract<7:0>(v6513)) & 0x3f))
  t162 = (v6529 ^ v6507)
  t163 = (v6536 * v6496)
  t164 = (v6543 ^ v6263)
  t165 = (v6565 - v6166)
  t166 = (v6567 - v6471)
  t167 = (v6583 + v6575)
  t168 = (v6585 * v6494)
  t169 = (v6471 + v6651)
  t170 = (v6668 + v6166)
  t171 = (v6686 - v6651)
  t172 = (v6722 - v6670)
  t173 = (v6746 + v6738)
  t174 = (v6670 + v3827)
  t175 = (v6786 * v6788)
  t176 = (v6827 | v6798)
  t177 = (v6891 * v6788)
  t178 = (v6904 * v6898)
  t179 = (v6898 * v6784)
  t180 = (v6915 + v5295)
  t181 = (v6911 + v6790)
  t182 = (v6947 + v6776)
  t183 = (v6949 + 0x10426)
  t184 = zext<?>(v7025)
  t185 = (v7030 | v7028)
  t186 = (v7028 + v7026)
  t187 = -(v7032)
  t188 = concat(0x0, (((~(v7064) & ~(v7068)) == 1) ? 0x1 : 0x0))
  t189 = (v7047 + v7026)
  t190 = (v7072 + 0x1ff)
  t191 = zext<?>(v7096)
  t192 = (v7105 & v7080)
  t193 = (v7097 << 0x24)
  t194 = (v7123 + v7114)
  t195 = (v7004 - v7143)
  t196 = (v7159 * v7000)
  t197 = (v7165 - v7139)
  t198 = (v7151 * v7191)
  t199 = (v7173 - v7198)
  t200 = (v7181 + v7198)
  t201 = (v7260 - v7294)
  t202 = (v7302 * v7191)
  t203 = (v7455 - v7447)
  t204 = (v7457 - v7341)
  t205 = (v7447 + v7341)
  t206 = (v7528 * v7526)
  t207 = (v7534 * v7508)
  t208 = (v6790 + v7545)
  t209 = -(v7563)
  t210 = (v7567 + v7541)
  t211 = (v7595 + v7545)
  t212 = (v7602 - v7563)
  t213 = (v7626 + v7618)
  t214 = (v7647 + v7545)
  t215 = (v7655 - v7563)
  t216 = (v7675 - v7663)
  t217 = (v7575 - v7683)
  t218 = (v7693 * v7191)
  t219 = (v7685 - v7701)
  t220 = (v7713 + v7705)
  t221 = (v7723 + v7563)
  t222 = (v7731 + v7683)
  t223 = (v7739 + v7701)
  t224 = (v7800 | v7811)
  t225 = (v7791 | v7818)
  t226 = (v7845 * v7838)
  t227 = (v7851 + v7847)
  t228 = -(v7876)
  t229 = (v7918 * v7911)
  t230 = (v7924 + v7920)
  t231 = (v7926 * v7645)
  t232 = (v7993 >> 0x9)
  t233 = (v8002 - v7995)
  t234 = (v8004 * v7972)
  t235 = (v8012 + v7995)
  t236 = (v7440 - v8035)
  t237 = (v8079 - v8081)
  t238 = (v8114 - v7995)
  t239 = (v8116 * v7972)
  t240 = (v8124 + v7995)
  t241 = (v8416 + v8408)
  t242 = (v8418 * v8426)
  t243 = (v8426 | v8432)
  t244 = (v8546 * v4265)
  t245 = (v8548 - v8552)
  t246 = (v8574 - v8566)
  t247 = (v8576 + v4592)
  t248 = (v8623 - v8615)
  t249 = (v8615 + v3827)
  t250 = (v8645 + v8637)
  t251 = (v8706 * v7191)
  t252 = (v8696 - v8714)
  t253 = (v8728 + v8718)
  t254 = (v8758 + v8726)
  t255 = (v8782 + v8774)
  t256 = (v8784 + v6957)
  t257 = (v9002 * v9000)
  t258 = (v9008 >> 0x20)
  t259 = (v9017 >> 0x3c)
  t260 = zext<?>(v9028)
  t261 = (v9026 >> (zext<64>(extract<7:0>(v9019)) & 0x3f))
  t262 = (v9031 ^ v9004)
  t263 = (v9038 * v9000)
  t264 = (v9045 ^ v8998)
  t265 = (v8996 << 0x9)
  t266 = (v9056 | v8832)
  t267 = zext<?>(v9071)
  t268 = (v9010 >> (zext<64>(extract<7:0>(v9019)) & 0x3f))
  t269 = (v9004 ^ v9074)
  t270 = (v9081 * v9000)
  t271 = (v9088 ^ v8998)
  t272 = (v9099 * v9049)
  t273 = -(v9101)
  t274 = (v9117 * v9049)
  t275 = -(v9119)
  t276 = (v9135 * v9049)
  t277 = -(v9137)
  t278 = (v9153 * v9049)
  t279 = -(v9155)
  t280 = (v9171 * v9092)
  t281 = (v9177 ^ v8998)
  t282 = (v9179 ^ v9173)
  t283 = (v9193 * v9049)
  t284 = (v9199 - v9195)
  t285 = extract<63:56>(v2059)
  t286 = extract<55:48>(v2059)
  t287 = extract<47:40>(v2059)
  t288 = extract<39:32>(v2059)
  t289 = extract<31:24>(v2059)
  t290 = extract<23:16>(v2059)
  t291 = extract<15:8>(v2059)
  t292 = extract<63:56>(v2050)
  t293 = extract<55:48>(v2050)
  t294 = extract<47:40>(v2050)
  t295 = extract<39:32>(v2050)
  t296 = extract<31:24>(v2050)
  t297 = extract<23:16>(v2050)
  t298 = extract<15:8>(v2050)
  t299 = extract<63:56>(v2056)
  t300 = extract<55:48>(v2056)
  t301 = extract<47:40>(v2056)
  t302 = extract<39:32>(v2056)
  t303 = extract<31:24>(v2056)
  t304 = extract<23:16>(v2056)
  t305 = extract<15:8>(v2056)
  t306 = extract<63:56>(v2048)
  t307 = extract<55:48>(v2048)
  t308 = extract<47:40>(v2048)
  t309 = extract<39:32>(v2048)
  t310 = extract<31:24>(v2048)
  t311 = extract<23:16>(v2048)
  t312 = extract<15:8>(v2048)
  t313 = extract<63:56>(v2049)
  t314 = extract<55:48>(v2049)
  t315 = extract<47:40>(v2049)
  t316 = extract<39:32>(v2049)
  t317 = extract<31:24>(v2049)
  t318 = extract<23:16>(v2049)
  t319 = extract<15:8>(v2049)
  t320 = extract<63:56>(v2055)
  t321 = extract<55:48>(v2055)
  t322 = extract<47:40>(v2055)
  t323 = extract<39:32>(v2055)
  t324 = extract<31:24>(v2055)
  t325 = extract<23:16>(v2055)
  t326 = extract<15:8>(v2055)
  t327 = extract<63:56>(v2054)
  t328 = extract<55:48>(v2054)
  t329 = extract<47:40>(v2054)
  t330 = extract<39:32>(v2054)
  t331 = extract<31:24>(v2054)
  t332 = extract<23:16>(v2054)
  t333 = extract<15:8>(v2054)
  t334 = extract<63:56>(v2051)
  t335 = extract<55:48>(v2051)
  t336 = extract<47:40>(v2051)
  t337 = extract<39:32>(v2051)
  t338 = extract<31:24>(v2051)
  t339 = extract<23:16>(v2051)
  t340 = extract<15:8>(v2051)
  t341 = extract<63:56>(v2247)
  t342 = extract<55:48>(v2247)
  t343 = extract<47:40>(v2247)
  t344 = extract<39:32>(v2247)
  t345 = extract<31:24>(v2247)
  t346 = extract<23:16>(v2247)
  t347 = extract<15:8>(v2247)
  t348 = extract<63:56>(v2058)
  t349 = extract<55:48>(v2058)
  t350 = extract<47:40>(v2058)
  t351 = extract<39:32>(v2058)
  t352 = extract<31:24>(v2058)
  t353 = extract<23:16>(v2058)
  t354 = extract<15:8>(v2058)
  t355 = extract<63:56>(v2053)
  t356 = extract<55:48>(v2053)
  t357 = extract<47:40>(v2053)
  t358 = extract<39:32>(v2053)
  t359 = extract<31:24>(v2053)
  t360 = extract<23:16>(v2053)
  t361 = extract<15:8>(v2053)
  t362 = extract<63:56>(v2057)
  t363 = extract<55:48>(v2057)
  t364 = extract<47:40>(v2057)
  t365 = extract<39:32>(v2057)
  t366 = extract<31:24>(v2057)
  t367 = extract<23:16>(v2057)
  t368 = extract<15:8>(v2057)
  t369 = extract<63:56>(v2792)
  t370 = extract<55:48>(v2792)
  t371 = extract<47:40>(v2792)
  t372 = extract<39:32>(v2792)
  t373 = extract<31:24>(v2792)
  t374 = extract<23:16>(v2792)
  t375 = extract<15:8>(v2792)
  t376 = extract<63:56>(v3359)
  t377 = extract<55:48>(v3359)
  t378 = extract<47:40>(v3359)
  t379 = extract<39:32>(v3359)
  t380 = extract<31:24>(v3359)
  t381 = extract<23:16>(v3359)
  t382 = extract<15:8>(v3359)
  t383 = (extract<31:0>(v3381) + zext<?>(v3401))
  t384 = extract<63:56>(v3840)
  t385 = extract<55:48>(v3840)
  t386 = extract<47:40>(v3840)
  t387 = extract<39:32>(v3840)
  t388 = extract<31:24>(v3840)
  t389 = extract<23:16>(v3840)
  t390 = extract<15:8>(v3840)
  t391 = extract<63:56>(v3853)
  t392 = extract<55:48>(v3853)
  t393 = extract<47:40>(v3853)
  t394 = extract<39:32>(v3853)
  t395 = extract<31:24>(v3853)
  t396 = extract<23:16>(v3853)
  t397 = extract<15:8>(v3853)
  t398 = extract<63:56>(v3866)
  t399 = extract<55:48>(v3866)
  t400 = extract<47:40>(v3866)
  t401 = extract<39:32>(v3866)
  t402 = extract<31:24>(v3866)
  t403 = extract<23:16>(v3866)
  t404 = extract<15:8>(v3866)
  t405 = extract<63:56>(v3879)
  t406 = extract<55:48>(v3879)
  t407 = extract<47:40>(v3879)
  t408 = extract<39:32>(v3879)
  t409 = extract<31:24>(v3879)
  t410 = extract<23:16>(v3879)
  t411 = extract<15:8>(v3879)
  t412 = extract<63:56>(v3905)
  t413 = extract<55:48>(v3905)
  t414 = extract<47:40>(v3905)
  t415 = extract<39:32>(v3905)
  t416 = extract<31:24>(v3905)
  t417 = extract<23:16>(v3905)
  t418 = extract<15:8>(v3905)
  t419 = extract<63:56>(v3929)
  t420 = extract<55:48>(v3929)
  t421 = extract<47:40>(v3929)
  t422 = extract<39:32>(v3929)
  t423 = extract<31:24>(v3929)
  t424 = extract<23:16>(v3929)
  t425 = extract<15:8>(v3929)
  t426 = extract<63:56>(v3955)
  t427 = extract<55:48>(v3955)
  t428 = extract<47:40>(v3955)
  t429 = extract<39:32>(v3955)
  t430 = extract<31:24>(v3955)
  t431 = extract<23:16>(v3955)
  t432 = extract<15:8>(v3955)
  t433 = extract<63:56>(v3968)
  t434 = extract<55:48>(v3968)
  t435 = extract<47:40>(v3968)
  t436 = extract<39:32>(v3968)
  t437 = extract<31:24>(v3968)
  t438 = extract<23:16>(v3968)
  t439 = extract<15:8>(v3968)
  t440 = extract<63:56>(v3981)
  t441 = extract<55:48>(v3981)
  t442 = extract<47:40>(v3981)
  t443 = extract<39:32>(v3981)
  t444 = extract<31:24>(v3981)
  t445 = extract<23:16>(v3981)
  t446 = extract<15:8>(v3981)
  t447 = extract<31:0>(v4045)
  t448 = (extract<31:0>(v4144) + zext<?>(v4153))
  t449 = ((extract<95:64>((zext<?>(v4205) * zext<?>(v4130))) + extract<31:0>(v4251)) + zext<?>(v4267))
  t450 = (v4273 << 0x19)
  t451 = extract<63:56>(v4265)
  t452 = extract<55:48>(v4265)
  t453 = extract<47:40>(v4265)
  t454 = extract<39:32>(v4265)
  t455 = extract<31:24>(v4265)
  t456 = extract<23:16>(v4265)
  t457 = extract<15:8>(v4265)
  t458 = (extract<31:0>(v4346) | v4325)
  t459 = extract<31:0>(v4297)
  t460 = (v4390 & 0x7ffff)
  t461 = (v4393 << 0x4)
  t462 = (extract<31:0>(v4416) & 0xf)
  t463 = (v4370 - v4363)
  t464 = (v4353 + zext<?>(v4458))
  t465 = (v4370 - v4379)
  t466 = (v4464 - (v4353 + zext<?>(v4475)))
  t467 = extract<31:0>((v4433 + (v4482 * 0x2)))
  t468 = (v4490 & 0x7ffff)
  t469 = (v4493 << 0x4)
  t470 = extract<63:56>(v4409)
  t471 = extract<55:48>(v4409)
  t472 = extract<47:40>(v4409)
  t473 = extract<39:32>(v4409)
  t474 = extract<31:24>(v4409)
  t475 = extract<23:16>(v4409)
  t476 = extract<15:8>(v4409)
  t477 = (v4409 - v4402)
  t478 = ((v4501 + v4423) + zext<?>(v4522))
  t479 = (v4481 << 0x5)
  t480 = (v4537 & 0x3f800000)
  t481 = (v4545 + v4528)
  t482 = (v4553 >> 0x1)
  t483 = (v4575 + extract<31:0>(v4566))
  t484 = extract<63:56>(v4592)
  t485 = extract<55:48>(v4592)
  t486 = extract<47:40>(v4592)
  t487 = extract<39:32>(v4592)
  t488 = extract<31:24>(v4592)
  t489 = extract<23:16>(v4592)
  t490 = extract<15:8>(v4592)
  t491 = extract<63:56>(v4610)
  t492 = extract<55:48>(v4610)
  t493 = extract<47:40>(v4610)
  t494 = extract<39:32>(v4610)
  t495 = extract<31:24>(v4610)
  t496 = extract<23:16>(v4610)
  t497 = extract<15:8>(v4610)
  t498 = (v4631 - v4640)
  t499 = extract<31:0>((v4584 + v4662))
  t500 = extract<31:0>(v4721)
  t501 = (v4727 & 0x7fffffff)
  t502 = extract<31:0>((v4738 + v4721))
  t503 = (v4740 & 0x7fffffff)
  t504 = extract<31:0>((v4721 + v4738))
  t505 = (v4751 + 0x8)
  t506 = (v4754 & 0x7fffffff)
  t507 = extract<63:56>(v4721)
  t508 = extract<55:48>(v4721)
  t509 = extract<47:40>(v4721)
  t510 = extract<39:32>(v4721)
  t511 = extract<31:24>(v4721)
  t512 = extract<23:16>(v4721)
  t513 = extract<15:8>(v4721)
  t514 = extract<31:0>(v4795)
  t515 = (v4802 & 0x7fffffff)
  t516 = (v4730 - v4743)
  t517 = (extract<31:0>(v4775) + extract<31:0>(v4828))
  t518 = extract<31:0>((v4831 + v4795))
  t519 = (v4839 & 0x7fffffff)
  t520 = (v4763 - v4743)
  t521 = ((extract<31:0>(v4795) + v4830) + zext<?>(v4852))
  t522 = (v4858 & 0x7fffffff)
  t523 = (v4869 - v4842)
  t524 = (v4805 - v4842)
  t525 = (v4830 & 0x7fffffff)
  t526 = ((((((~(v4822) & ~(v4826)) == 1) ? 0x1 : 0x0) & ((v4940 == 1) ? 0x1 : 0x0)) | (((~(v4927) & ~(v4931)) == 1) ? 0x1 : 0x0)) + ((extract<7:0>(v4902) + extract<7:0>(v4893)) + zext<?>(v4911)))
  t527 = zext<?>(v4975)
  t528 = extract<63:56>(v5295)
  t529 = extract<55:48>(v5295)
  t530 = extract<47:40>(v5295)
  t531 = extract<39:32>(v5295)
  t532 = extract<31:24>(v5295)
  t533 = extract<23:16>(v5295)
  t534 = extract<15:8>(v5295)
  t535 = extract<63:56>(v5277)
  t536 = extract<55:48>(v5277)
  t537 = extract<47:40>(v5277)
  t538 = extract<39:32>(v5277)
  t539 = extract<31:24>(v5277)
  t540 = extract<23:16>(v5277)
  t541 = extract<15:8>(v5277)
  t542 = (v5397 - 0x8)
  t543 = ((v4583 + concat(v4669, v4670, v4671, v4672)) + zext<?>(v5406))
  t544 = (extract<31:0>(v6484) & 0x1)
  t545 = extract<63:56>(v6547)
  t546 = extract<55:48>(v6547)
  t547 = extract<47:40>(v6547)
  t548 = extract<39:32>(v6547)
  t549 = extract<31:24>(v6547)
  t550 = extract<23:16>(v6547)
  t551 = extract<15:8>(v6547)
  t552 = extract<63:56>(v6494)
  t553 = extract<55:48>(v6494)
  t554 = extract<47:40>(v6494)
  t555 = extract<39:32>(v6494)
  t556 = extract<31:24>(v6486)
  t557 = extract<23:16>(v6486)
  t558 = extract<15:8>(v6486)
  t559 = extract<63:56>(v6957)
  t560 = extract<55:48>(v6957)
  t561 = extract<47:40>(v6957)
  t562 = extract<39:32>(v6957)
  t563 = extract<31:24>(v6957)
  t564 = extract<23:16>(v6957)
  t565 = extract<15:8>(v6957)
  t566 = extract<63:56>(v6939)
  t567 = extract<55:48>(v6939)
  t568 = extract<47:40>(v6939)
  t569 = extract<39:32>(v6939)
  t570 = extract<31:24>(v6939)
  t571 = extract<23:16>(v6939)
  t572 = extract<15:8>(v6939)
  t573 = extract<31:0>(v3968)
  t574 = (v7026 - v7039)
  t575 = (v7039 - v7080)
  t576 = (extract<31:0>(v7070) - zext<?>(v7090))
  t577 = extract<63:56>(v7191)
  t578 = extract<55:48>(v7191)
  t579 = extract<47:40>(v7191)
  t580 = extract<39:32>(v7191)
  t581 = extract<63:56>(v7235)
  t582 = extract<55:48>(v7235)
  t583 = extract<47:40>(v7235)
  t584 = extract<39:32>(v7235)
  t585 = extract<31:24>(v7235)
  t586 = extract<23:16>(v7235)
  t587 = extract<15:8>(v7235)
  t588 = extract<63:56>(v7487)
  t589 = extract<55:48>(v7487)
  t590 = extract<47:40>(v7487)
  t591 = extract<39:32>(v7487)
  t592 = extract<31:24>(v7487)
  t593 = extract<23:16>(v7487)
  t594 = extract<15:8>(v7487)
  t595 = extract<63:56>(v7759)
  t596 = extract<55:48>(v7759)
  t597 = extract<47:40>(v7759)
  t598 = extract<39:32>(v7759)
  t599 = extract<31:24>(v7759)
  t600 = extract<23:16>(v7759)
  t601 = extract<15:8>(v7759)
  t602 = extract<63:56>(v7892)
  t603 = extract<55:48>(v7892)
  t604 = extract<47:40>(v7892)
  t605 = extract<39:32>(v7892)
  t606 = extract<31:24>(v7892)
  t607 = extract<23:16>(v7892)
  t608 = extract<15:8>(v7892)
  t609 = extract<63:56>(v7934)
  t610 = extract<55:48>(v7934)
  t611 = extract<47:40>(v7934)
  t612 = extract<39:32>(v7934)
  t613 = extract<31:24>(v7934)
  t614 = extract<23:16>(v7934)
  t615 = extract<15:8>(v7934)
  t616 = extract<63:56>(v8016)
  t617 = extract<55:48>(v8016)
  t618 = extract<47:40>(v8016)
  t619 = extract<39:32>(v8016)
  t620 = extract<31:24>(v8016)
  t621 = extract<23:16>(v8016)
  t622 = extract<15:8>(v8016)
  t623 = extract<63:56>(v8060)
  t624 = extract<55:48>(v8060)
  t625 = extract<47:40>(v8060)
  t626 = extract<39:32>(v8060)
  t627 = extract<31:24>(v8060)
  t628 = extract<23:16>(v8060)
  t629 = extract<15:8>(v8060)
  t630 = extract<63:56>(v8128)
  t631 = extract<55:48>(v8128)
  t632 = extract<47:40>(v8128)
  t633 = extract<39:32>(v8128)
  t634 = extract<31:24>(v8128)
  t635 = extract<23:16>(v8128)
  t636 = extract<15:8>(v8128)
  t637 = extract<63:56>(v8596)
  t638 = extract<55:48>(v8596)
  t639 = extract<47:40>(v8596)
  t640 = extract<39:32>(v8596)
  t641 = extract<31:24>(v8596)
  t642 = extract<23:16>(v8596)
  t643 = extract<15:8>(v8596)
  t644 = extract<63:56>(v8655)
  t645 = extract<55:48>(v8655)
  t646 = extract<47:40>(v8655)
  t647 = extract<39:32>(v8655)
  t648 = extract<31:24>(v8655)
  t649 = extract<23:16>(v8655)
  t650 = extract<15:8>(v8655)
  t651 = extract<63:56>(v8848)
  t652 = extract<55:48>(v8848)
  t653 = extract<47:40>(v8848)
  t654 = extract<39:32>(v8848)
  t655 = extract<31:24>(v8848)
  t656 = extract<23:16>(v8848)
  t657 = extract<15:8>(v8848)
  t658 = extract<63:56>(v8852)
  t659 = extract<55:48>(v8852)
  t660 = extract<47:40>(v8852)
  t661 = extract<39:32>(v8852)
  t662 = extract<31:24>(v8852)
  t663 = extract<23:16>(v8852)
  t664 = extract<15:8>(v8852)
  t665 = extract<63:56>(v8872)
  t666 = extract<55:48>(v8872)
  t667 = extract<47:40>(v8872)
  t668 = extract<39:32>(v8872)
  t669 = extract<31:24>(v8872)
  t670 = extract<23:16>(v8872)
  t671 = extract<15:8>(v8872)
  t672 = extract<63:56>(v8868)
  t673 = extract<55:48>(v8868)
  t674 = extract<47:40>(v8868)
  t675 = extract<39:32>(v8868)
  t676 = extract<31:24>(v8868)
  t677 = extract<23:16>(v8868)
  t678 = extract<15:8>(v8868)
  t679 = extract<63:56>(v8826)
  t680 = extract<55:48>(v8826)
  t681 = extract<47:40>(v8826)
  t682 = extract<39:32>(v8826)
  t683 = extract<31:24>(v8826)
  t684 = extract<23:16>(v8826)
  t685 = extract<15:8>(v8826)
  t686 = extract<63:56>(v8860)
  t687 = extract<55:48>(v8860)
  t688 = extract<47:40>(v8860)
  t689 = extract<39:32>(v8860)
  t690 = extract<31:24>(v8860)
  t691 = extract<23:16>(v8860)
  t692 = extract<15:8>(v8860)
  t693 = extract<31:0>(v9019)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180bf4a8e: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1811a55ff: mov rbp, rsp
    rbp = v2770;

    // 0x1811a5609: mov rax, qword ptr [r12 + 0xf0]
    rax = v2247;

    // 0x1811a561d: mov rsi, qword ptr [r12 + 0x198]
    rsi = v2731;

    // 0x1811a5630: mov rdx, r14
    rdx = v2820;

    // 0x1811a5633: sub rdx, rax
    rdx = t1;

    // 0x1811a5672: mov rax, rcx
    rax = v2898;

    // 0x1811a5686: mov rdi, r10
    rdi = v2805;

    // 0x1811a5689: xor rdi, rsi
    rdi = v2913;

    // 0x1811a5690: mov rcx, rdi
    rcx = v2924;

    // 0x1811a5697: mov r9, rdi
    r9 = v2924;

    // 0x1811a56a1: or rax, r15
    rax = v2849;

    // 0x1811a56b9: mov rsi, r10
    rsi = v2805;

    // 0x1811a56bc: xor rsi, r8
    rsi = v2975;

    // 0x1811a56c3: mov rcx, rsi
    rcx = v2986;

    // 0x1811a56ca: mov rdx, rsi
    rdx = v2986;

    // 0x1811a56de: mov rbx, r10
    rbx = v2805;

    // 0x1811a56e5: xor rbx, r11
    rbx = v3015;

    // 0x1811a56ec: mov rcx, rbx
    rcx = v3037;

    // 0x1811a56f3: mov rdi, rbx
    rdi = v3037;

    // 0x1811a5715: mov r8, r10
    r8 = v2805;

    // 0x1811a5718: xor r8, rsi
    r8 = v3088;

    // 0x1811a571f: mov rcx, r8
    rcx = v3099;

    // 0x1811a5726: mov r11, r8
    r11 = v3099;

    // 0x1811a57b6: add rcx, qword ptr [r12 + 0x50]
    rcx = v2234;

    // 0x1811a57c2: mov rdx, qword ptr [r12 + 0x170]
    rdx = v2411;

    // 0x1811a57ed: mov rcx, r8
    rcx = v3344;

    // 0x1811a57f3: mov rsi, qword ptr [r12 + 0x138]
    rsi = v2053;

    // 0x1811a5802: lea rdx, [r8 + rsi]
    rdx = v3359;

    // 0x1811a5806: and rdx, r13
    rdx = t2;

    // 0x1811a5809: shr rsi, 0x27
    rsi = t3;

    // 0x1811a580d: mov rdi, r8
    rdi = v3344;

    // 0x1811a5810: mov r9, r8
    r9 = v3344;

    // 0x1811a581a: adc edi, esi
    rdi = t4;

    // 0x1811a581c: shl rdi, 0x27
    rdi = t5;

    // 0x1811a5820: sub rdx, r14
    rdx = t6;

    // 0x1811a5823: add rdx, rdi
    rdx = t7;

    // 0x1811a5831: mov rbx, rcx
    rbx = v3443;

    // 0x1811a5834: mov rdi, rcx
    rdi = v3443;

    // 0x1811a5849: mov rcx, rsi
    rcx = v3457;

    // 0x1811a5871: xor r8, rdi
    r8 = v3526;

    // 0x1811a5878: mov rcx, r8
    rcx = v3535;

    // 0x1811a587f: mov r14, r8
    r14 = v3535;

    // 0x1811a589d: mov rdi, r9
    rdi = v3390;

    // 0x1811a58a0: xor rdi, rsi
    rdi = v3583;

    // 0x1811a58a7: mov rcx, rdi
    rcx = v3594;

    // 0x1811a58ae: mov r8, rdi
    r8 = v3594;

    // 0x1811a58c2: mov r10, r14
    r10 = v3579;

    // 0x1811a58dc: mov r8, r9
    r8 = v3390;

    // 0x1811a58e6: xor r8, rdi
    r8 = v3652;

    // 0x1811a58ed: mov rcx, r8
    rcx = v3674;

    // 0x1811a58f4: mov r14, r8
    r14 = v3674;

    // 0x1811a592c: mov r8, r9
    r8 = v3390;

    // 0x1811a592f: xor r8, rsi
    r8 = v3757;

    // 0x1811a5936: mov rcx, r8
    rcx = v3768;

    // 0x1811a593d: mov r14, r8
    r14 = v3768;

    // 0x1811a5944: shr r14, cl
    r14 = v3783;

    // 0x1811a5967: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x1811a5972: mov rcx, qword ptr [r12 + 8]
    rcx = v2059;

    // 0x1811a597b: mov rcx, qword ptr [r12 + 0x38]
    rcx = v2050;

    // 0x1811a5987: mov rcx, qword ptr [r12 + 0x78]
    rcx = v2048;

    // 0x1811a5993: mov rcx, qword ptr [r12 + 0x80]
    rcx = v2049;

    // 0x1811a59ae: mov rcx, qword ptr [r12 + 0xa0]
    rcx = v2055;

    // 0x1811a59c1: mov r9, qword ptr [r12 + 0xb8]
    r9 = v2054;

    // 0x1811a59d0: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2398;

    // 0x1811a59df: mov rsi, qword ptr [r12 + 0xc8]
    rsi = v2051;

    // 0x1811a59ee: mov rsi, qword ptr [r12 + 0x120]
    rsi = v2058;

    // 0x1811a59fd: mov rsi, qword ptr [r12 + 0x178]
    rsi = v2057;

    // 0x1811a5a0c: mov rcx, qword ptr [rbp - 0x80]
    rcx = v2792;

    // 0x1811a5a1e: mov r8, rax
    r8 = v4019;

    // 0x1811a5a3b: imul rcx, rsi
    rcx = t8;

    // 0x1811a5a3f: mov rax, qword ptr [rbp - 0x60]
    rax = v2807;

    // 0x1811a5a45: mov esi, ecx
    rsi = t9;

    // 0x1811a5a5a: lea rdi, [rdx + rcx]
    rdi = v4045;

    // 0x1811a5a5e: mov rsi, rdi
    rsi = v4085;

    // 0x1811a5a61: sub rdi, rax
    rdi = v4085;

    // 0x1811a5a68: add r11, rbx
    r11 = v3449;

    // 0x1811a5a6b: mov r12, r15
    r12 = v2849;

    // 0x1811a5a80: mov r8, r9
    r8 = v3929;

    // 0x1811a5a83: and r8, rax
    r8 = t10;

    // 0x1811a5a86: and rsi, r13
    rsi = t11;

    // 0x1811a5a89: shr rcx, 0x27
    rcx = t12;

    // 0x1811a5a90: adc ecx, 0
    rcx = t13;

    // 0x1811a5a93: and rdi, r13
    rdi = t14;

    // 0x1811a5a99: sbb ecx, 0
    rcx = t13;

    // 0x1811a5a9c: shl rcx, 0x27
    rcx = t15;

    // 0x1811a5aa0: or rdi, rcx
    rdi = t16;

    // 0x1811a5aa3: and rax, rdi
    rax = t17;

    // 0x1811a5aa6: mov rsi, r9
    rsi = v3929;

    // 0x1811a5aa9: shr rsi, 0x28
    rsi = t18;

    // 0x1811a5aad: imul rsi, rdi
    rsi = t19;

    // 0x1811a5ab1: shr rcx, 0x28
    rcx = t20;

    // 0x1811a5ab5: imul rcx, r9
    rcx = t21;

    // 0x1811a5ab9: add rsi, rcx
    rsi = t22;

    // 0x1811a5abc: mul r8
    rax = t23;
    rdx = t24;

    // 0x1811a5abf: mov rcx, rsi
    rcx = v4236;

    // 0x1811a5ac2: shr rcx, 0x18
    rcx = t25;

    // 0x1811a5ac6: shl rsi, 0x28
    rsi = t26;

    // 0x1811a5aca: add rsi, rax
    rsi = t27;

    // 0x1811a5acd: adc edx, ecx
    rdx = t28;

    // 0x1811a5ad3: mov rcx, rsi
    rcx = v4265;

    // 0x1811a5ad6: or rcx, rdi
    rcx = v4284;

    // 0x1811a5ad9: lea rax, [rsi + rdi]
    rax = v4265;

    // 0x1811a5add: mov r11, rax
    r11 = v4293;

    // 0x1811a5ae0: sub rax, rcx
    rax = t29;

    // 0x1811a5ae3: mov rcx, rax
    rcx = v4297;

    // 0x1811a5ae6: shl rcx, 4
    rcx = t30;

    // 0x1811a5af4: and r8, rcx
    r8 = t31;

    // 0x1811a5af7: mov r15, r8
    r15 = v4316;

    // 0x1811a5afa: shl edx, 0x19
    rdx = t32;

    // 0x1811a5b04: mov r9, rsi
    r9 = v4265;

    // 0x1811a5b07: shr r9, 0x27
    r9 = t33;

    // 0x1811a5b0b: or r9d, edx
    r9 = t34;

    // 0x1811a5b0e: mov rdx, rsi
    rdx = v4265;

    // 0x1811a5b11: and rdx, r13
    rdx = t35;

    // 0x1811a5b14: and r11, r13
    r11 = t36;

    // 0x1811a5b17: mov rsi, rax
    rsi = v4297;

    // 0x1811a5b1a: and rsi, r13
    rsi = t37;

    // 0x1811a5b1d: mov r10, r13
    r10 = v3348;

    // 0x1811a5b26: mov r14d, eax
    r14 = t38;

    // 0x1811a5b29: and r14d, r8d
    r14 = t39;

    // 0x1811a5b2c: shl r14d, 4
    r14 = t40;

    // 0x1811a5b30: or r15, r14
    r15 = t41;

    // 0x1811a5b33: shr rax, 0x22
    rax = t42;

    // 0x1811a5b37: and eax, 0xf
    rax = t43;

    // 0x1811a5b3a: mov r13, rsi
    r13 = v4379;

    // 0x1811a5b3d: shr r13, 0x26
    r13 = t44;

    // 0x1811a5b45: mov ecx, r9d
    rcx = t34;

    // 0x1811a5b48: or ecx, edi
    rcx = t34;

    // 0x1811a5b4d: adc r9d, edi
    r9 = t45;

    // 0x1811a5b53: sbb r9d, ecx
    r9 = t46;

    // 0x1811a5b56: lea ecx, [r13 + r9*2]
    rcx = t47;

    // 0x1811a5b5b: and ecx, r8d
    rcx = t48;

    // 0x1811a5b5e: shl ecx, 4
    rcx = t49;

    // 0x1811a5b6b: adc ecx, eax
    rcx = t50;

    // 0x1811a5b6d: shl r9d, 5
    r9 = t51;

    // 0x1811a5b71: and r9d, 0x3f800000
    r9 = t52;

    // 0x1811a5b78: add r9d, ecx
    r9 = t53;

    // 0x1811a5b7b: mov rdx, qword ptr [rbp - 0x68]
    rdx = v3879;

    // 0x1811a5b7f: mov rax, rdx
    rax = v4562;

    // 0x1811a5b82: shr rax, 0x27
    rax = t54;

    // 0x1811a5b86: mov rcx, r9
    rcx = v4554;

    // 0x1811a5b89: shr r9d, 1
    r9 = t55;

    // 0x1811a5b8c: add r9d, eax
    r9 = t56;

    // 0x1811a5b8f: shl rcx, 0x26
    rcx = t57;

    // 0x1811a5b9a: add rcx, r15
    rcx = t58;

    // 0x1811a5bab: and rax, rcx
    rax = t59;

    // 0x1811a5bae: lea rdi, [rcx + rdx]
    rdi = t60;

    // 0x1811a5bb2: and rdi, r10
    rdi = t61;

    // 0x1811a5bba: seta cl
    rcx = t62;

    // 0x1811a5bc1: lea eax, [r9 + rcx]
    rax = t63;

    // 0x1811a5bc5: shl rax, 0x27
    rax = t64;

    // 0x1811a5bd0: sub rdi, rcx
    rdi = t65;

    // 0x1811a5bd3: add rdi, rax
    rdi = t66;

    // 0x1811a5bdb: add rdi, rbx
    rdi = v3449;

    // 0x1811a5bec: imul r10, rdx
    r10 = t67;

    // 0x1811a5bf6: mov ecx, r10d
    rcx = t68;

    // 0x1811a5bf9: and ecx, r14d
    rcx = t69;

    // 0x1811a5bfc: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v3853;

    // 0x1811a5c03: lea eax, [rdx + r10]
    rax = t70;

    // 0x1811a5c07: and eax, r14d
    rax = t71;

    // 0x1811a5c0a: lea esi, [r10 + rdx]
    rsi = t72;

    // 0x1811a5c0e: add esi, 8
    rsi = t73;

    // 0x1811a5c11: and esi, r14d
    rsi = t74;

    // 0x1811a5c14: mov r8, rdx
    r8 = v4738;

    // 0x1811a5c17: mov r11, rdx
    r11 = v4738;

    // 0x1811a5c1a: shr r8, 0x1f
    r8 = t75;

    // 0x1811a5c1e: mov rdx, r10
    rdx = v4721;

    // 0x1811a5c28: shr rdx, 0x1f
    rdx = t76;

    // 0x1811a5c2c: mov r13d, edx
    r13 = t77;

    // 0x1811a5c2f: and r13d, r14d
    r13 = t78;

    // 0x1811a5c36: seta bl
    rbx = t79;

    // 0x1811a5c39: add r8d, ebx
    r8 = t80;

    // 0x1811a5c3c: lea ecx, [r8 + rdx]
    rcx = t81;

    // 0x1811a5c40: and ecx, r14d
    rcx = t82;

    // 0x1811a5c45: adc edx, r8d
    rdx = t83;

    // 0x1811a5c48: mov eax, edx
    rax = t83;

    // 0x1811a5c4a: and eax, r14d
    rax = t84;

    // 0x1811a5c4d: shl rdx, 0x1f
    rdx = t85;

    // 0x1811a5c51: or rdx, rsi
    rdx = t86;

    // 0x1811a5c54: mov rsi, r11
    rsi = v4773;

    // 0x1811a5c57: shr rsi, 0x3e
    rsi = t87;

    // 0x1811a5c5b: mov r14, r10
    r14 = v4721;

    // 0x1811a5c5e: shr r14, 0x3e
    r14 = t88;

    // 0x1811a5c64: adc r14b, sil
    r14 = t89;

    // 0x1811a5c6a: seta al
    rax = t90;

    // 0x1811a5c74: sete cl
    rcx = t91;

    // 0x1811a5c77: and bl, cl
    rbx = t92;

    // 0x1811a5c79: or bl, al
    rbx = t93;

    // 0x1811a5c7b: add bl, r14b
    rbx = t94;

    // 0x1811a5c88: and rax, rdx
    rax = t95;

    // 0x1811a5c8b: movzx ecx, bl
    rcx = t96;

    // 0x1811a5c8e: shl rcx, 0x3e
    rcx = t97;

    // 0x1811a5c92: or rax, rcx
    rax = t98;

    // 0x1811a5ca1: mov r11, qword ptr [rbp - 0x60]
    r11 = v2807;

    // 0x1811a5cd1: sub r14, rax
    r14 = t99;

    // 0x1811a5cd4: imul r14, rsi
    r14 = v5057;

    // 0x1811a5cd8: add r14, rax
    r14 = t100;

    // 0x1811a5cf5: mov rax, qword ptr [rbp - 0x80]
    rax = v2792;

    // 0x1811a5cf9: sub rax, r14
    rax = t101;

    // 0x1811a5cfc: add rcx, rax
    rcx = t102;

    // 0x1811a5d0c: mov r15, qword ptr [rbp - 0xa8]
    r15 = v3942;

    // 0x1811a5d13: mov rsi, r15
    rsi = v5123;

    // 0x1811a5d34: mov r10, qword ptr [rbp - 8]
    r10 = v2868;

    // 0x1811a5d38: imul rcx, r10
    rcx = v5106;

    // 0x1811a5d3c: sub r8, r14
    r8 = t103;

    // 0x1811a5d3f: add r14, rcx
    r14 = t104;

    // 0x1811a5d42: sub r8, rcx
    r8 = t105;

    // 0x1811a5d45: mov r12, qword ptr [rbp - 0x20]
    r12 = v4019;

    // 0x1811a5d4d: add r8, rsi
    r8 = v5188;

    // 0x1811a5d5d: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v3866;

    // 0x1811a5d64: sub rax, rsi
    rax = t106;

    // 0x1811a5d71: add rcx, rax
    rcx = t107;

    // 0x1811a5d74: imul rcx, r10
    rcx = v5231;

    // 0x1811a5d78: mov rdx, qword ptr [rbp - 0x68]
    rdx = v3879;

    // 0x1811a5d7c: mov rax, rdx
    rax = v5243;

    // 0x1811a5d7f: sub rax, rsi
    rax = t108;

    // 0x1811a5d82: sub rax, rcx
    rax = t109;

    // 0x1811a5d85: add rcx, rsi
    rcx = t110;

    // 0x1811a5d88: mov rsi, qword ptr [rbp - 0x10]
    rsi = v2849;

    // 0x1811a5d90: add rax, rcx
    rax = v5263;

    // 0x1811a5d9d: mov rcx, qword ptr [rbp - 0x40]
    rcx = v3840;

    // 0x1811a5da1: imul rcx, rbx
    rcx = t111;

    // 0x1811a5dac: add rcx, qword ptr [rdi + rbx]
    rcx = v5289;

    // 0x1811a5dbf: mov rax, qword ptr [rbp - 0x58]
    rax = v4610;

    // 0x1811a5dc3: lea r13, [rdx + rax]
    r13 = t112;

    // 0x1811a5dc7: add r13, 8
    r13 = t113;

    // 0x1811a5dd8: mov r14, qword ptr [rbp - 0x90]
    r14 = v5012;

    // 0x1811a5ddf: or r14, r10
    r14 = v5166;

    // 0x1811a5df6: imul rsi, r14
    rsi = v5377;

    // 0x1811a5e01: mov rax, r10
    rax = v5383;

    // 0x1811a5e11: and r13, rcx
    r13 = t114;

    // 0x1811a5e18: adc r9d, dword ptr [rbp - 0x28]
    r9 = t115;

    // 0x1811a5e1c: sub r13, r10
    r13 = t116;

    // 0x1811a5e1f: shl r9, 0x27
    r9 = t117;

    // 0x1811a5e23: add r13, r9
    r13 = t118;

    // 0x1811a5e30: add r8, r13
    r8 = v5456;

    // 0x1811a5e39: mov r10, qword ptr [rbp - 0x10]
    r10 = v2849;

    // 0x1811a5e41: add rdi, r8
    rdi = v5480;

    // 0x1811a5e6f: imul rbx, r14
    rbx = v5525;

    // 0x1811a5e73: mov rdi, rbx
    rdi = v5533;

    // 0x1811a5e83: mov rbx, r11
    rbx = v5002;

    // 0x1811a5ea1: add rcx, rdx
    rcx = v5580;

    // 0x1811a5eae: add r13, rcx
    r13 = v5604;

    // 0x1811a5ec2: mov rsi, qword ptr [rbp - 0x30]
    rsi = v2805;

    // 0x1811a5ec6: xor rsi, rax
    rsi = v5635;

    // 0x1811a5ecd: mov rcx, rsi
    rcx = v5646;

    // 0x1811a5ed4: mov rdx, rsi
    rdx = v5646;

    // 0x1811a5ee1: mov r9, rdx
    r9 = v5675;

    // 0x1811a5eee: mov rdi, r8
    rdi = v5504;

    // 0x1811a5ef1: xor rdi, rsi
    rdi = v5684;

    // 0x1811a5ef8: mov rcx, rdi
    rcx = v5695;

    // 0x1811a5eff: mov rdx, rdi
    rdx = v5695;

    // 0x1811a5f11: mov r11, r9
    r11 = v5728;

    // 0x1811a5f29: mov rdi, r8
    rdi = v5504;

    // 0x1811a5f2c: xor rdi, rsi
    rdi = v5759;

    // 0x1811a5f33: mov rcx, rdi
    rcx = v5770;

    // 0x1811a5f3a: mov rax, rdi
    rax = v5770;

    // 0x1811a5f58: mov rdi, r8
    rdi = v5504;

    // 0x1811a5f5b: xor rdi, rsi
    rdi = v5817;

    // 0x1811a5f62: mov rcx, rdi
    rcx = v5828;

    // 0x1811a5f69: mov r9, rdi
    r9 = v5828;

    // 0x1811a5fa9: mov r11, rbx
    r11 = v5548;

    // 0x1811a5faf: mov rbx, qword ptr [rbp - 0x50]
    rbx = v5042;

    // 0x1811a5fc3: sub rdx, rsi
    rdx = v5931;

    // 0x1811a5fc6: imul rdx, rdi
    rdx = v5933;

    // 0x1811a5fdb: mov r14, r8
    r14 = v5504;

    // 0x1811a5fe2: xor r14, r9
    r14 = v5954;

    // 0x1811a5fe9: mov rcx, r14
    rcx = v5976;

    // 0x1811a5ff0: mov r15, r14
    r15 = v5976;

    // 0x1811a6001: mov rcx, rbx
    rcx = v5911;

    // 0x1811a602c: mov r15, rdi
    r15 = v6058;

    // 0x1811a603d: mov r9, r8
    r9 = v5504;

    // 0x1811a6040: xor r9, rdi
    r9 = v6078;

    // 0x1811a6047: mov rcx, r9
    rcx = v6089;

    // 0x1811a604e: mov rbx, r9
    rbx = v6089;

    // 0x1811a6062: add rdx, rsi
    rdx = v5941;

    // 0x1811a6079: add r8, rdx
    r8 = v6136;

    // 0x1811a6086: mov r12, qword ptr [rbp - 0x98]
    r12 = v3929;

    // 0x1811a608d: mov rsi, r12
    rsi = v6176;

    // 0x1811a6090: xor rsi, rdx
    rsi = t119;

    // 0x1811a6093: imul rsi, rdx
    rsi = t120;

    // 0x1811a6097: mov rcx, rsi
    rcx = v6187;

    // 0x1811a609a: shr rcx, 0x3c
    rcx = t121;

    // 0x1811a609e: mov rax, rsi
    rax = v6187;

    // 0x1811a60a1: shr rax, 0x20
    rax = t122;

    // 0x1811a60a5: shr rax, cl
    rax = t123;

    // 0x1811a60b2: mov rbx, r12
    rbx = v6176;

    // 0x1811a60b5: xor rbx, r9
    rbx = t124;

    // 0x1811a60b8: imul rbx, r9
    rbx = t125;

    // 0x1811a60bc: mov rcx, rbx
    rcx = v6227;

    // 0x1811a60bf: shr rcx, 0x3c
    rcx = t126;

    // 0x1811a60c3: mov r15, rbx
    r15 = v6227;

    // 0x1811a60c6: shr r15, 0x20
    r15 = t127;

    // 0x1811a60ca: shr r15, cl
    r15 = t128;

    // 0x1811a60cd: xor rax, rsi
    rax = t129;

    // 0x1811a60d0: imul rax, rdx
    rax = t130;

    // 0x1811a60d4: xor r15, rbx
    r15 = t131;

    // 0x1811a60d7: imul r15, r9
    r15 = t132;

    // 0x1811a60db: xor r15, rax
    r15 = t133;

    // 0x1811a60e8: xor rdx, r15
    rdx = t134;

    // 0x1811a60f5: mov r9, r12
    r9 = v6176;

    // 0x1811a60f8: xor r9, rsi
    r9 = t135;

    // 0x1811a60fb: imul r9, rsi
    r9 = t136;

    // 0x1811a60ff: mov rcx, r9
    rcx = v6305;

    // 0x1811a6102: shr rcx, 0x3c
    rcx = t137;

    // 0x1811a6106: mov rbx, r9
    rbx = v6305;

    // 0x1811a6109: shr rbx, 0x20
    rbx = t138;

    // 0x1811a610d: shr rbx, cl
    rbx = t139;

    // 0x1811a6110: xor rbx, r9
    rbx = t140;

    // 0x1811a6113: imul rbx, rsi
    rbx = t141;

    // 0x1811a6117: xor rbx, rax
    rbx = t142;

    // 0x1811a6124: xor r9, rbx
    r9 = t143;

    // 0x1811a6131: mov rbx, r12
    rbx = v6176;

    // 0x1811a6134: xor rbx, rsi
    rbx = t144;

    // 0x1811a6137: imul rbx, rsi
    rbx = t145;

    // 0x1811a613b: mov rcx, rbx
    rcx = v6372;

    // 0x1811a613e: shr rcx, 0x3c
    rcx = t146;

    // 0x1811a6142: mov r15, rbx
    r15 = v6372;

    // 0x1811a6145: shr r15, 0x20
    r15 = t147;

    // 0x1811a6149: shr r15, cl
    r15 = t148;

    // 0x1811a614c: or r9, rdx
    r9 = t149;

    // 0x1811a614f: xor r15, rbx
    r15 = t150;

    // 0x1811a6152: imul r15, rsi
    r15 = t151;

    // 0x1811a6156: xor r15, rax
    r15 = t152;

    // 0x1811a6163: xor rcx, r15
    rcx = t153;

    // 0x1811a6166: mov rdi, qword ptr [rbp - 8]
    rdi = v2868;

    // 0x1811a616f: mov rbx, r11
    rbx = v5907;

    // 0x1811a6186: imul rsi, rdx
    rsi = v6450;

    // 0x1811a618a: or rcx, r9
    rcx = t154;

    // 0x1811a6192: sete cl
    rcx = t155;

    // 0x1811a6195: and ecx, edi
    rcx = t156;

    // 0x1811a6197: mov r9, rcx
    r9 = v6487;

    // 0x1811a61a4: mov r15, r12
    r15 = v6176;

    // 0x1811a61a7: xor r15, rdx
    r15 = t157;

    // 0x1811a61aa: imul r15, rdx
    r15 = t158;

    // 0x1811a61ae: mov rcx, r15
    rcx = v6507;

    // 0x1811a61b1: shr rcx, 0x3c
    rcx = t159;

    // 0x1811a61b5: mov r11, r15
    r11 = v6507;

    // 0x1811a61b8: shr r11, 0x20
    r11 = t160;

    // 0x1811a61bc: shr r11, cl
    r11 = t161;

    // 0x1811a61bf: xor r11, r15
    r11 = t162;

    // 0x1811a61c2: imul r11, rdx
    r11 = t163;

    // 0x1811a61c6: xor r11, rax
    r11 = t164;

    // 0x1811a61cd: mov rax, r11
    rax = v6547;

    // 0x1811a61d0: sub rax, r8
    rax = t165;

    // 0x1811a61d3: sub rax, rsi
    rax = t166;

    // 0x1811a61e0: add rdx, rax
    rdx = t167;

    // 0x1811a61ed: mov r13, qword ptr [rbp - 0xc8]
    r13 = v3390;

    // 0x1811a61f4: xor r13, rax
    r13 = v6593;

    // 0x1811a61fb: mov rcx, r13
    rcx = v6604;

    // 0x1811a6202: mov r15, r13
    r15 = v6604;

    // 0x1811a6217: imul rdx, r9
    rdx = t168;

    // 0x1811a621b: mov r11, r9
    r11 = v6494;

    // 0x1811a6222: lea rdi, [rsi + rdx]
    rdi = t169;

    // 0x1811a6226: add rdi, r8
    rdi = t170;

    // 0x1811a622f: sub r15, rdx
    r15 = t171;

    // 0x1811a6232: mov r9, qword ptr [rbp - 0x20]
    r9 = v4019;

    // 0x1811a6236: mov rax, qword ptr [rbp - 0x10]
    rax = v2849;

    // 0x1811a624b: sub rdx, rdi
    rdx = t172;

    // 0x1811a6256: sub r15, rdx
    r15 = v6694;

    // 0x1811a6263: add rcx, r15
    rcx = t173;

    // 0x1811a6266: add rdi, qword ptr [rbp - 0xd0]
    rdi = t174;

    // 0x1811a626d: add rdi, rdx
    rdi = v6756;

    // 0x1811a6274: add rdi, rcx
    rdi = v6764;

    // 0x1811a6285: mov rcx, qword ptr [rbp - 0x40]
    rcx = v3840;

    // 0x1811a6289: imul r15, rcx
    r15 = t175;

    // 0x1811a628d: mov rbx, qword ptr [rbp - 0x18]
    rbx = v6458;

    // 0x1811a6291: mov rax, rbx
    rax = v6794;

    // 0x1811a6294: or rax, r12
    rax = v6796;

    // 0x1811a62a2: mov r13, r11
    r13 = v6655;

    // 0x1811a62a5: or r13, rax
    r13 = t176;

    // 0x1811a62a8: mov r11, qword ptr [rbp - 0xb8]
    r11 = v4065;

    // 0x1811a62af: mov rdx, r11
    rdx = v6836;

    // 0x1811a62b2: mov rax, qword ptr [rbp - 0x90]
    rax = v5012;

    // 0x1811a62b9: or rdx, rax
    rdx = v6840;

    // 0x1811a62cd: mov r8, qword ptr [rbp - 0xf8]
    r8 = v5616;

    // 0x1811a62e9: or r10, r13
    r10 = v6829;

    // 0x1811a62ec: imul r10, rcx
    r10 = t177;

    // 0x1811a62fd: imul rax, r10
    rax = t178;

    // 0x1811a6301: imul r10, r14
    r10 = t179;

    // 0x1811a6305: add r10, qword ptr [rbp - 0x100]
    r10 = t180;

    // 0x1811a630c: add rax, r15
    rax = t181;

    // 0x1811a6313: add r10, rax
    r10 = v6927;

    // 0x1811a6320: add rcx, rdi
    rcx = t182;

    // 0x1811a6323: add rcx, 0x10426
    rcx = t183;

    // 0x1811a632e: mov rax, qword ptr [rbp - 0x70]
    rax = v2673;

    // 0x1811a6339: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v3853;

    // 0x1811a6340: mov rax, rcx
    rax = v7000;

    // 0x1811a6343: sub rax, rsi
    rax = v7002;

    // 0x1811a6346: or rdx, qword ptr [rbp - 0x30]
    rdx = v6058;

    // 0x1811a634a: mov r8, rdx
    r8 = v7012;

    // 0x1811a6351: mov edi, dword ptr [rbp - 0xc0]
    rdi = t184;

    // 0x1811a635d: mov r14, rdi
    r14 = v7026;

    // 0x1811a6360: or r14, r10
    r14 = t185;

    // 0x1811a6363: add r10, rdi
    r10 = t186;

    // 0x1811a6366: neg r14
    r14 = t187;

    // 0x1811a636f: seta r13b
    r13 = t188;

    // 0x1811a6373: add r14, rdi
    r14 = t189;

    // 0x1811a6376: add r14, 0x1ff
    r14 = t190;

    // 0x1811a6380: sbb r13d, 0
    r13 = t191;

    // 0x1811a638e: and rdi, r14
    rdi = t192;

    // 0x1811a6391: shl r13, 0x24
    r13 = t193;

    // 0x1811a6399: sub rdi, r10
    rdi = v7107;

    // 0x1811a639c: add rdi, r13
    rdi = t194;

    // 0x1811a639f: imul rdi, rbx
    rdi = v7131;

    // 0x1811a63a3: add r8, rdi
    r8 = v7139;

    // 0x1811a63a6: sub rax, r8
    rax = t195;

    // 0x1811a63b3: imul r8, rcx
    r8 = t196;

    // 0x1811a63b7: sub r8, r10
    r8 = v7161;

    // 0x1811a63ba: sub r8, rdi
    r8 = t197;

    // 0x1811a63bd: add rdi, r10
    rdi = v7139;

    // 0x1811a63c0: mov rcx, qword ptr [rbp - 8]
    rcx = v6494;

    // 0x1811a63c4: or rcx, r12
    rcx = v7189;

    // 0x1811a63c7: imul rax, rcx
    rax = t198;

    // 0x1811a63cf: sub r8, rax
    r8 = t199;

    // 0x1811a63d2: add rdi, rax
    rdi = t200;

    // 0x1811a63d5: mov r13, r9
    r13 = v6706;

    // 0x1811a63dc: add rdi, r8
    rdi = v7221;

    // 0x1811a63df: mov r9, qword ptr [rbp - 0x70]
    r9 = v2673;

    // 0x1811a63e7: mov r14, qword ptr [rbp - 0xa0]
    r14 = v3866;

    // 0x1811a63ee: mov rax, qword ptr [rbp - 0x28]
    rax = v5504;

    // 0x1811a63f2: sub r14, rax
    r14 = v7256;

    // 0x1811a63f9: add rax, rdx
    rax = v7268;

    // 0x1811a63fc: mov r12, qword ptr [rbp - 0x98]
    r12 = v3929;

    // 0x1811a6403: sub r12, rax
    r12 = v7280;

    // 0x1811a6406: imul r12, rbx
    r12 = v7282;

    // 0x1811a640a: add rdx, r12
    rdx = v7290;

    // 0x1811a640d: sub r14, rdx
    r14 = t201;

    // 0x1811a642b: add rdx, rsi
    rdx = v7321;

    // 0x1811a642e: mov r8, rdx
    r8 = v7323;

    // 0x1811a6431: sub rdx, rdi
    rdx = v7323;

    // 0x1811a6434: imul r14, rcx
    r14 = t202;

    // 0x1811a6438: mov rdi, rsi
    rdi = v6869;

    // 0x1811a644b: mov r10, rsi
    r10 = v6869;

    // 0x1811a647a: add r12, rax
    r12 = v7290;

    // 0x1811a647d: mov rax, r10
    rax = v7440;

    // 0x1811a6480: sub rax, r12
    rax = t203;

    // 0x1811a6483: sub rax, r14
    rax = t204;

    // 0x1811a6486: add r12, r14
    r12 = t205;

    // 0x1811a648d: mov r14, r13
    r14 = v7229;

    // 0x1811a6490: add r12, rax
    r12 = v7473;

    // 0x1811a6497: mov rsi, qword ptr [rbp - 0x78]
    rsi = v3284;

    // 0x1811a649b: mov r8, qword ptr [rbp - 0x68]
    r8 = v3879;

    // 0x1811a64c9: mov rsi, r8
    rsi = v7508;

    // 0x1811a64cc: imul rsi, rdi
    rsi = t206;

    // 0x1811a64d3: imul rdi, r8
    rdi = t207;

    // 0x1811a64d7: add rsi, rdx
    rsi = v7530;

    // 0x1811a64da: add r15, rsi
    r15 = t208;

    // 0x1811a64dd: mov rcx, qword ptr [rbp - 0x48]
    rcx = v5913;

    // 0x1811a64e1: imul r15, rcx
    r15 = v7553;

    // 0x1811a64e5: sub rdx, r15
    rdx = t209;

    // 0x1811a64e8: add rdx, rdi
    rdx = t210;

    // 0x1811a64eb: mov rbx, qword ptr [rbp - 0x30]
    rbx = v6058;

    // 0x1811a64ef: mov rdi, rbx
    rdi = v7583;

    // 0x1811a6500: mov r13, qword ptr [rbp - 0x60]
    r13 = v2807;

    // 0x1811a6507: add r8, rsi
    r8 = t211;

    // 0x1811a650a: sub r8, r15
    r8 = t212;

    // 0x1811a650d: sub r8, rdi
    r8 = v7610;

    // 0x1811a651a: add r12, r8
    r12 = t213;

    // 0x1811a652a: mov r11, qword ptr [rbp - 0xa8]
    r11 = v3942;

    // 0x1811a6534: add r8, rsi
    r8 = t214;

    // 0x1811a6537: imul r12, qword ptr [rbp - 0x18]
    r12 = v7628;

    // 0x1811a653c: sub r8, r15
    r8 = t215;

    // 0x1811a653f: sub r8, rdi
    r8 = v7667;

    // 0x1811a6542: lea rsi, [rdi + r12]
    rsi = v7663;

    // 0x1811a6546: sub r8, r12
    r8 = t216;

    // 0x1811a6549: sub rdx, rsi
    rdx = t217;

    // 0x1811a654c: imul rdx, qword ptr [rbp - 0x10]
    rdx = t218;

    // 0x1811a6551: sub r8, rdx
    r8 = t219;

    // 0x1811a655e: add rdi, r8
    rdi = t220;

    // 0x1811a6561: add rax, qword ptr [rbp - 0x108]
    rax = v4721;

    // 0x1811a6568: add rax, r15
    rax = t221;

    // 0x1811a656b: add rax, rsi
    rax = t222;

    // 0x1811a656e: add rax, rdx
    rax = t223;

    // 0x1811a6575: add rax, rdi
    rax = v7747;

    // 0x1811a6578: mov r15, r9
    r15 = v7243;

    // 0x1811a6582: mov rax, qword ptr [rbp - 0x140]
    rax = v3255;

    // 0x1811a6590: mov rdx, qword ptr [rbp - 0x148]
    rdx = v3226;

    // 0x1811a659a: mov r9, qword ptr [rbp - 0xf0]
    r9 = v6798;

    // 0x1811a65a4: mov r8, rcx
    r8 = v7561;

    // 0x1811a65a7: mov rax, r14
    rax = v7485;

    // 0x1811a65aa: or rax, qword ptr [rbp - 8]
    rax = v6494;

    // 0x1811a65ae: or r9, rax
    r9 = t224;

    // 0x1811a65b1: or rdx, r9
    rdx = t225;

    // 0x1811a65b4: mov rdi, rdx
    rdi = v7825;

    // 0x1811a65b7: mov rcx, r9
    rcx = v7818;

    // 0x1811a65ba: mov r9, rbx
    r9 = v7583;

    // 0x1811a65bd: or rcx, rbx
    rcx = v7834;

    // 0x1811a65ca: imul rdx, rcx
    rdx = t226;

    // 0x1811a65d8: add rcx, rdx
    rcx = t227;

    // 0x1811a65ea: mov rcx, qword ptr [rbp - 0x118]
    rcx = v3905;

    // 0x1811a65f1: mov rdx, qword ptr [rbp - 0x28]
    rdx = v5504;

    // 0x1811a65f5: sub rdx, rcx
    rdx = t228;

    // 0x1811a65fc: add rdx, rcx
    rdx = v7876;

    // 0x1811a6606: or rdi, rbx
    rdi = v7832;

    // 0x1811a6613: imul rcx, rdi
    rcx = t229;

    // 0x1811a6621: add rdx, rcx
    rdx = t230;

    // 0x1811a6624: imul rdx, r11
    rdx = t231;

    // 0x1811a662f: mov rcx, qword ptr [rbp - 0x170]
    rcx = v2898;

    // 0x1811a6636: or rcx, qword ptr [rbp - 0xb8]
    rcx = v4065;

    // 0x1811a663d: or rcx, qword ptr [rbp - 0x38]
    rcx = v6732;

    // 0x1811a6641: or rcx, rax
    rcx = v7811;

    // 0x1811a6644: mov rdx, rcx
    rdx = v7965;

    // 0x1811a6647: mov rcx, r13
    rcx = v7593;

    // 0x1811a6650: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v3968;

    // 0x1811a6657: mov rax, rdi
    rax = v7991;

    // 0x1811a665a: shr rax, cl
    rax = t232;

    // 0x1811a665d: mov rcx, qword ptr [rbp - 0x120]
    rcx = v3955;

    // 0x1811a6664: sub rcx, rax
    rcx = t233;

    // 0x1811a6667: imul rcx, rdx
    rcx = t234;

    // 0x1811a666b: add rcx, rax
    rcx = t235;

    // 0x1811a6675: mov rcx, qword ptr [rbp - 0x80]
    rcx = v2792;

    // 0x1811a6679: sub r10, rcx
    r10 = t236;

    // 0x1811a6684: add r10, rcx
    r10 = v8035;

    // 0x1811a668e: mov rcx, qword ptr [rbp - 0x160]
    rcx = v3359;

    // 0x1811a6695: mov rsi, qword ptr [rbp - 0x150]
    rsi = v3457;

    // 0x1811a669c: sub rcx, rsi
    rcx = t237;

    // 0x1811a66a3: add rcx, rsi
    rcx = v8081;

    // 0x1811a66ad: mov rcx, rdi
    rcx = v7991;

    // 0x1811a66b0: sub rcx, rax
    rcx = t238;

    // 0x1811a66b3: imul rcx, rdx
    rcx = t239;

    // 0x1811a66b7: add rcx, rax
    rcx = t240;

    // 0x1811a66cb: mov r11, qword ptr [rbp - 0x78]
    r11 = v3284;

    // 0x1811a66dd: add rdi, rsi
    rdi = v8155;

    // 0x1811a66e0: imul rdi, r8
    rdi = v8157;

    // 0x1811a66f4: mov rcx, rbx
    rcx = v7583;

    // 0x1811a66fb: or rcx, r8
    rcx = v7807;

    // 0x1811a6710: mov r9, qword ptr [rbp - 0x178]
    r9 = v3327;

    // 0x1811a6745: add r11, r10
    r11 = v8228;

    // 0x1811a674c: add rdx, r9
    rdx = v8214;

    // 0x1811a674f: add rdx, r11
    rdx = v8246;

    // 0x1811a6752: sub r10, r11
    r10 = v8228;

    // 0x1811a676d: mov rax, qword ptr [rbp - 0xc8]
    rax = v3390;

    // 0x1811a6774: mov r15, rax
    r15 = v8282;

    // 0x1811a6777: xor r15, r11
    r15 = v8280;

    // 0x1811a677e: mov rcx, r15
    rcx = v8293;

    // 0x1811a6785: mov r12, r15
    r12 = v8293;

    // 0x1811a679c: xor rax, r15
    rax = v8329;

    // 0x1811a67a3: mov rcx, rax
    rcx = v8338;

    // 0x1811a67aa: mov r13, rax
    r13 = v8338;

    // 0x1811a67cf: add r11, r9
    r11 = v8391;

    // 0x1811a67d2: mov rax, qword ptr [rbp - 0x50]
    rax = v6547;

    // 0x1811a67d6: sub rax, r8
    rax = v8406;

    // 0x1811a67e3: add rcx, rax
    rcx = t241;

    // 0x1811a67e6: mov rbx, qword ptr [rbp - 8]
    rbx = v6494;

    // 0x1811a67ea: imul rcx, rbx
    rcx = t242;

    // 0x1811a67ee: mov r15, qword ptr [rbp - 0x18]
    r15 = v6458;

    // 0x1811a67f2: or rbx, r15
    rbx = t243;

    // 0x1811a67f9: add r11, r10
    r11 = v8398;

    // 0x1811a67fc: sub r10, rbx
    r10 = v8266;

    // 0x1811a6809: add r9, r10
    r9 = v8461;

    // 0x1811a680c: add rdx, rbx
    rdx = v8441;

    // 0x1811a680f: sub r11, rbx
    r11 = v8445;

    // 0x1811a6812: mov r10, qword ptr [rbp - 0x38]
    r10 = v6732;

    // 0x1811a681a: add rdx, r9
    rdx = v8489;

    // 0x1811a681d: sub r11, r9
    r11 = v8479;

    // 0x1811a682d: mov rax, qword ptr [rbp - 0x20]
    rax = v7485;

    // 0x1811a6835: add r9, rdx
    r9 = v8493;

    // 0x1811a6838: mov r12, qword ptr [rbp - 0x70]
    r12 = v2673;

    // 0x1811a684e: imul rdx, qword ptr [rbp - 0x138]
    rdx = t244;

    // 0x1811a6856: mov r9, qword ptr [rbp - 0x168]
    r9 = v3981;

    // 0x1811a685d: sub rdx, r9
    rdx = t245;

    // 0x1811a6864: add rdx, r9
    rdx = v8552;

    // 0x1811a6867: mov r9, qword ptr [rbp - 0x128]
    r9 = v4409;

    // 0x1811a686e: sub r9, rdx
    r9 = t246;

    // 0x1811a6871: add r9, qword ptr [rbp - 0x130]
    r9 = t247;

    // 0x1811a687c: add r9, rdx
    r9 = v8566;

    // 0x1811a6887: add rcx, r8
    rcx = v8428;

    // 0x1811a6894: sub rdx, rcx
    rdx = t248;

    // 0x1811a689b: add rcx, qword ptr [rbp - 0xd0]
    rcx = t249;

    // 0x1811a68ac: add r8, rcx
    r8 = t250;

    // 0x1811a68af: add r8, rdx
    r8 = v8647;

    // 0x1811a68ba: sub rsi, r14
    rsi = v8169;

    // 0x1811a68ca: imul rcx, r15
    rcx = v8684;

    // 0x1811a68de: imul rdx, qword ptr [rbp - 0x10]
    rdx = t251;

    // 0x1811a68e3: sub rsi, rdx
    rsi = t252;

    // 0x1811a68e6: mov r8, rdx
    r8 = v8714;

    // 0x1811a68f3: add rdx, rsi
    rdx = t253;

    // 0x1811a6901: add rdi, r14
    rdi = v8742;

    // 0x1811a6907: add rdi, r8
    rdi = t254;

    // 0x1811a690a: add rdi, rdx
    rdi = v8766;

    // 0x1811a6917: add rcx, rdi
    rcx = t255;

    // 0x1811a691a: add rcx, qword ptr [rbp - 0x40]
    rcx = t256;

    // 0x1811a6925: pop rbp
    rbp = v2057;

    // 0x1804029d3: mov rsp, r12
    rsp = v8533;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v6939;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v7235;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v7487;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v7759;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = v7861;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v7892;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v8016;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v8060;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v8095;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v8128;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v2053;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v8525;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v8596;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x180185f47: mov rsi, r9
    rsi = v8854;

    // 0x180185f4a: mov rdi, rcx
    rdi = v8840;

    // 0x180185f57: mov r15, rcx
    r15 = v8840;

    // 0x180185f5a: imul r15, r14
    r15 = t257;

    // 0x180185f5e: mov r13, r15
    r13 = v9004;

    // 0x180185f61: shr r13, 0x20
    r13 = t258;

    // 0x180185f65: mov rbx, r15
    rbx = v9004;

    // 0x180185f68: shr rbx, 0x3c
    rbx = t259;

    // 0x180185f6c: mov r12, r13
    r12 = v9010;

    // 0x180185f6f: mov ecx, ebx
    rcx = t260;

    // 0x180185f71: shr r12, cl
    r12 = t261;

    // 0x180185f74: xor r12, r15
    r12 = t262;

    // 0x180185f77: imul r12, r14
    r12 = t263;

    // 0x180185f7b: xor r12, rdi
    r12 = t264;

    // 0x180185f7e: shl rsi, 9
    rsi = t265;

    // 0x180185f82: or rsi, r8
    rsi = t266;

    // 0x180185f97: mov ecx, ebx
    rcx = t267;

    // 0x180185f99: shr r13, cl
    r13 = t268;

    // 0x180185f9c: xor r15, r13
    r15 = t269;

    // 0x180185f9f: imul r15, r14
    r15 = t270;

    // 0x180185fa3: xor r15, rdi
    r15 = t271;

    // 0x180185fb0: imul rax, r12
    rax = t272;

    // 0x180185fbb: neg rax
    rax = t273;

    // 0x180185fbe: mov rbx, qword ptr [rcx + rax]
    rbx = 0x0;

    // 0x180185fcc: imul rax, r12
    rax = t274;

    // 0x180185fd7: neg rax
    rax = t275;

    // 0x180185fda: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x180185fe8: imul rax, r12
    rax = t276;

    // 0x180185ff3: neg rax
    rax = t277;

    // 0x180185ff6: mov r14, qword ptr [rdx + rax]
    r14 = 0x0;

    // 0x180186004: imul rax, r12
    rax = t278;

    // 0x18018600f: neg rax
    rax = t279;

    // 0x180186012: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x180186020: imul rax, r15
    rax = t280;

    // 0x18018602e: xor r8, rdi
    r8 = t281;

    // 0x180186031: xor r8, rax
    r8 = t282;

    // 0x18018603e: imul rax, r12
    rax = t283;

    // 0x180186049: sub r9, rax
    r9 = t284;

    // 0x18018604c: call r9
    rsp = 0x7fff001fef98;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t285;
    *(uint8_t*)0x7fff001fee4e = t286;
    *(uint8_t*)0x7fff001fee4d = t287;
    *(uint8_t*)0x7fff001fee4c = t288;
    *(uint8_t*)0x7fff001fee4b = t289;
    *(uint8_t*)0x7fff001fee4a = t290;
    *(uint8_t*)0x7fff001fee49 = t291;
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
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x0;
    *(uint8_t*)0x7fff001fee64 = 0x0;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x0;
    *(uint8_t*)0x7fff001fee61 = 0x0;
    *(uint8_t*)0x7fff001fee60 = 0x0;
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint128_t*)0x7fff001fee58 = 0x0;

    // 0x180390149: movups xmmword ptr [rsp + 0x30], xmm3
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint8_t*)0x7fff001fee70 = 0x0;
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x0;
    *(uint8_t*)0x7fff001fee6c = 0x0;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x0;
    *(uint8_t*)0x7fff001fee69 = 0x0;
    *(uint128_t*)0x7fff001fee68 = 0x0;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t292;
    *(uint8_t*)0x7fff001fee7e = t293;
    *(uint8_t*)0x7fff001fee7d = t294;
    *(uint8_t*)0x7fff001fee7c = t295;
    *(uint8_t*)0x7fff001fee7b = t296;
    *(uint8_t*)0x7fff001fee7a = t297;
    *(uint8_t*)0x7fff001fee79 = t298;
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
    *(uint8_t*)0x7fff001fee27 = t299;
    *(uint8_t*)0x7fff001fee26 = t300;
    *(uint8_t*)0x7fff001fee25 = t301;
    *(uint8_t*)0x7fff001fee24 = t302;
    *(uint8_t*)0x7fff001fee23 = t303;
    *(uint8_t*)0x7fff001fee22 = t304;
    *(uint8_t*)0x7fff001fee21 = t305;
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
    *(uint8_t*)0x7fff001feebf = t306;
    *(uint8_t*)0x7fff001feebe = t307;
    *(uint8_t*)0x7fff001feebd = t308;
    *(uint8_t*)0x7fff001feebc = t309;
    *(uint8_t*)0x7fff001feebb = t310;
    *(uint8_t*)0x7fff001feeba = t311;
    *(uint8_t*)0x7fff001feeb9 = t312;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t313;
    *(uint8_t*)0x7fff001feec6 = t314;
    *(uint8_t*)0x7fff001feec5 = t315;
    *(uint8_t*)0x7fff001feec4 = t316;
    *(uint8_t*)0x7fff001feec3 = t317;
    *(uint8_t*)0x7fff001feec2 = t318;
    *(uint8_t*)0x7fff001feec1 = t319;
    *(uint64_t*)0x7fff001feec0 = v2049;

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
    *(uint8_t*)0x7fff001feee7 = t320;
    *(uint8_t*)0x7fff001feee6 = t321;
    *(uint8_t*)0x7fff001feee5 = t322;
    *(uint8_t*)0x7fff001feee4 = t323;
    *(uint8_t*)0x7fff001feee3 = t324;
    *(uint8_t*)0x7fff001feee2 = t325;
    *(uint8_t*)0x7fff001feee1 = t326;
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
    *(uint8_t*)0x7fff001feeff = t327;
    *(uint8_t*)0x7fff001feefe = t328;
    *(uint8_t*)0x7fff001feefd = t329;
    *(uint8_t*)0x7fff001feefc = t330;
    *(uint8_t*)0x7fff001feefb = t331;
    *(uint8_t*)0x7fff001feefa = t332;
    *(uint8_t*)0x7fff001feef9 = t333;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t334;
    *(uint8_t*)0x7fff001fef0e = t335;
    *(uint8_t*)0x7fff001fef0d = t336;
    *(uint8_t*)0x7fff001fef0c = t337;
    *(uint8_t*)0x7fff001fef0b = t338;
    *(uint8_t*)0x7fff001fef0a = t339;
    *(uint8_t*)0x7fff001fef09 = t340;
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
    *(uint8_t*)0x7fff001fef37 = t341;
    *(uint8_t*)0x7fff001fef36 = t342;
    *(uint8_t*)0x7fff001fef35 = t343;
    *(uint8_t*)0x7fff001fef34 = t344;
    *(uint8_t*)0x7fff001fef33 = t345;
    *(uint8_t*)0x7fff001fef32 = t346;
    *(uint8_t*)0x7fff001fef31 = t347;
    *(uint64_t*)0x7fff001fef30 = v2247;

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
    *(uint8_t*)0x7fff001fef67 = t348;
    *(uint8_t*)0x7fff001fef66 = t349;
    *(uint8_t*)0x7fff001fef65 = t350;
    *(uint8_t*)0x7fff001fef64 = t351;
    *(uint8_t*)0x7fff001fef63 = t352;
    *(uint8_t*)0x7fff001fef62 = t353;
    *(uint8_t*)0x7fff001fef61 = t354;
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
    *(uint8_t*)0x7fff001fef7f = t355;
    *(uint8_t*)0x7fff001fef7e = t356;
    *(uint8_t*)0x7fff001fef7d = t357;
    *(uint8_t*)0x7fff001fef7c = t358;
    *(uint8_t*)0x7fff001fef7b = t359;
    *(uint8_t*)0x7fff001fef7a = t360;
    *(uint8_t*)0x7fff001fef79 = t361;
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
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t362;
    *(uint8_t*)0x7fff001fefbe = t363;
    *(uint8_t*)0x7fff001fefbd = t364;
    *(uint8_t*)0x7fff001fefbc = t365;
    *(uint8_t*)0x7fff001fefbb = t366;
    *(uint8_t*)0x7fff001fefba = t367;
    *(uint8_t*)0x7fff001fefb9 = t368;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803a113e: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180bf4a9f: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180bf4ab0: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1811a55fe: push rbp
    *(uint8_t*)0x7fff001fee37 = t362;
    *(uint8_t*)0x7fff001fee36 = t363;
    *(uint8_t*)0x7fff001fee35 = t364;
    *(uint8_t*)0x7fff001fee34 = t365;
    *(uint8_t*)0x7fff001fee33 = t366;
    *(uint8_t*)0x7fff001fee32 = t367;
    *(uint8_t*)0x7fff001fee31 = t368;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1811a5611: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t369;
    *(uint8_t*)0x7fff001fedb6 = t370;
    *(uint8_t*)0x7fff001fedb5 = t371;
    *(uint8_t*)0x7fff001fedb4 = t372;
    *(uint8_t*)0x7fff001fedb3 = t373;
    *(uint8_t*)0x7fff001fedb2 = t374;
    *(uint8_t*)0x7fff001fedb1 = t375;
    *(uint64_t*)0x7fff001fedb0 = v2792;

    // 0x1811a5625: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = 0xcb;
    *(uint8_t*)0x7fff001fedd6 = 0x5b;
    *(uint8_t*)0x7fff001fedd5 = 0x3d;
    *(uint8_t*)0x7fff001fedd4 = 0xc3;
    *(uint8_t*)0x7fff001fedd3 = 0xe7;
    *(uint8_t*)0x7fff001fedd2 = 0x12;
    *(uint8_t*)0x7fff001fedd1 = 0xf1;
    *(uint64_t*)0x7fff001fedd0 = v2807;

    // 0x1811a5643: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xf1bf446b11ae22d0;

    // 0x1811a5656: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x235cfa54013fab58;

    // 0x1811a565c: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v2868;

    // 0x1811a566c: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x235cfa54013fab57;

    // 0x1811a5675: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v2898;

    // 0x1811a56e1: mov qword ptr [rbp - 0x30], r10
    *(uint64_t*)0x7fff001fee00 = v2805;

    // 0x1811a5737: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fee18 = v2971;

    // 0x1811a5753: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xa7f1e68d6abbe610;

    // 0x1811a575a: mov qword ptr [rbp - 0x158], rsi
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v3195;

    // 0x1811a5778: mov qword ptr [rbp - 0x148], rsi
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v3226;

    // 0x1811a5792: mov qword ptr [rbp - 0x140], rdi
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v3255;

    // 0x1811a57a4: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v3284;

    // 0x1811a57bb: mov qword ptr [rbp - 0x180], rcx
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x1;
    *(uint8_t*)0x7fff001fecb3 = 0x7f;
    *(uint8_t*)0x7fff001fecb2 = 0xff;
    *(uint8_t*)0x7fff001fecb1 = 0xb6;
    *(uint64_t*)0x7fff001fecb0 = v3308;

    // 0x1811a57ca: mov qword ptr [rbp - 0x178], rdx
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v3327;

    // 0x1811a57fb: mov qword ptr [rbp - 0x160], rsi
    *(uint8_t*)0x7fff001fecd7 = t376;
    *(uint8_t*)0x7fff001fecd6 = t377;
    *(uint8_t*)0x7fff001fecd5 = t378;
    *(uint8_t*)0x7fff001fecd4 = t379;
    *(uint8_t*)0x7fff001fecd3 = t380;
    *(uint8_t*)0x7fff001fecd2 = t381;
    *(uint8_t*)0x7fff001fecd1 = t382;
    *(uint64_t*)0x7fff001fecd0 = v3359;

    // 0x1811a5817: cmp rdx, rcx
    *(bytes<0>*)<sym> = v3374;

    // 0x1811a581a: adc edi, esi
    *(bytes<0>*)<sym> = t383;

    // 0x1811a5842: mov qword ptr [rbp - 0x150], rsi
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x60;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x4;
    *(uint64_t*)0x7fff001fece0 = v3457;

    // 0x1811a585a: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x58;

    // 0x1811a58df: mov qword ptr [rbp - 0xc8], r9
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v3390;

    // 0x1811a5908: mov qword ptr [rbp - 0x38], r10
    *(uint64_t*)0x7fff001fedf8 = v3641;

    // 0x1811a595b: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xafeb001dbf7e530f;

    // 0x1811a596b: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x2f;
    *(uint8_t*)0x7fff001fed66 = 0x3b;
    *(uint8_t*)0x7fff001fed65 = 0x53;
    *(uint8_t*)0x7fff001fed64 = 0x55;
    *(uint8_t*)0x7fff001fed63 = 0x14;
    *(uint8_t*)0x7fff001fed62 = 0x33;
    *(uint8_t*)0x7fff001fed61 = 0xff;
    *(uint64_t*)0x7fff001fed60 = v3827;

    // 0x1811a5977: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t384;
    *(uint8_t*)0x7fff001fedf6 = t385;
    *(uint8_t*)0x7fff001fedf5 = t386;
    *(uint8_t*)0x7fff001fedf4 = t387;
    *(uint8_t*)0x7fff001fedf3 = t388;
    *(uint8_t*)0x7fff001fedf2 = t389;
    *(uint8_t*)0x7fff001fedf1 = t390;
    *(uint64_t*)0x7fff001fedf0 = v3840;

    // 0x1811a5980: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t391;
    *(uint8_t*)0x7fff001fed86 = t392;
    *(uint8_t*)0x7fff001fed85 = t393;
    *(uint8_t*)0x7fff001fed84 = t394;
    *(uint8_t*)0x7fff001fed83 = t395;
    *(uint8_t*)0x7fff001fed82 = t396;
    *(uint8_t*)0x7fff001fed81 = t397;
    *(uint64_t*)0x7fff001fed80 = v3853;

    // 0x1811a598c: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t398;
    *(uint8_t*)0x7fff001fed96 = t399;
    *(uint8_t*)0x7fff001fed95 = t400;
    *(uint8_t*)0x7fff001fed94 = t401;
    *(uint8_t*)0x7fff001fed93 = t402;
    *(uint8_t*)0x7fff001fed92 = t403;
    *(uint8_t*)0x7fff001fed91 = t404;
    *(uint64_t*)0x7fff001fed90 = v3866;

    // 0x1811a599b: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t405;
    *(uint8_t*)0x7fff001fedce = t406;
    *(uint8_t*)0x7fff001fedcd = t407;
    *(uint8_t*)0x7fff001fedcc = t408;
    *(uint8_t*)0x7fff001fedcb = t409;
    *(uint8_t*)0x7fff001fedca = t410;
    *(uint8_t*)0x7fff001fedc9 = t411;
    *(uint64_t*)0x7fff001fedc8 = v3879;

    // 0x1811a59a7: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v3892;

    // 0x1811a59b6: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = t412;
    *(uint8_t*)0x7fff001fed1e = t413;
    *(uint8_t*)0x7fff001fed1d = t414;
    *(uint8_t*)0x7fff001fed1c = t415;
    *(uint8_t*)0x7fff001fed1b = t416;
    *(uint8_t*)0x7fff001fed1a = t417;
    *(uint8_t*)0x7fff001fed19 = t418;
    *(uint64_t*)0x7fff001fed18 = v3905;

    // 0x1811a59bd: mov qword ptr [rbp - 0x70], r12
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x7f;
    *(uint8_t*)0x7fff001fedc4 = 0xff;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x1f;
    *(uint8_t*)0x7fff001fedc1 = 0xee;
    *(uint64_t*)0x7fff001fedc0 = v2673;

    // 0x1811a59c9: mov qword ptr [rbp - 0x98], r9
    *(uint8_t*)0x7fff001fed9f = t419;
    *(uint8_t*)0x7fff001fed9e = t420;
    *(uint8_t*)0x7fff001fed9d = t421;
    *(uint8_t*)0x7fff001fed9c = t422;
    *(uint8_t*)0x7fff001fed9b = t423;
    *(uint8_t*)0x7fff001fed9a = t424;
    *(uint8_t*)0x7fff001fed99 = t425;
    *(uint64_t*)0x7fff001fed98 = v3929;

    // 0x1811a59d8: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x7f;
    *(uint8_t*)0x7fff001fed8c = 0xff;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x1f;
    *(uint8_t*)0x7fff001fed89 = 0xf0;
    *(uint64_t*)0x7fff001fed88 = v3942;

    // 0x1811a59e7: mov qword ptr [rbp - 0x120], rsi
    *(uint8_t*)0x7fff001fed17 = t426;
    *(uint8_t*)0x7fff001fed16 = t427;
    *(uint8_t*)0x7fff001fed15 = t428;
    *(uint8_t*)0x7fff001fed14 = t429;
    *(uint8_t*)0x7fff001fed13 = t430;
    *(uint8_t*)0x7fff001fed12 = t431;
    *(uint8_t*)0x7fff001fed11 = t432;
    *(uint64_t*)0x7fff001fed10 = v3955;

    // 0x1811a59f6: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = t433;
    *(uint8_t*)0x7fff001fed76 = t434;
    *(uint8_t*)0x7fff001fed75 = t435;
    *(uint8_t*)0x7fff001fed74 = t436;
    *(uint8_t*)0x7fff001fed73 = t437;
    *(uint8_t*)0x7fff001fed72 = t438;
    *(uint8_t*)0x7fff001fed71 = t439;
    *(uint64_t*)0x7fff001fed70 = v3968;

    // 0x1811a5a05: mov qword ptr [rbp - 0x168], rsi
    *(uint8_t*)0x7fff001feccf = t440;
    *(uint8_t*)0x7fff001fecce = t441;
    *(uint8_t*)0x7fff001feccd = t442;
    *(uint8_t*)0x7fff001feccc = t443;
    *(uint8_t*)0x7fff001feccb = t444;
    *(uint8_t*)0x7fff001fecca = t445;
    *(uint8_t*)0x7fff001fecc9 = t446;
    *(uint64_t*)0x7fff001fecc8 = v3981;

    // 0x1811a5a10: movups xmmword ptr [rax + rcx], xmm0
    *(uint8_t*)0xf = 0x0;
    *(uint8_t*)0xe = 0x0;
    *(uint8_t*)0xd = 0x0;
    *(uint8_t*)0xc = 0x0;
    *(uint8_t*)0xb = 0x0;
    *(uint8_t*)0xa = 0x0;
    *(uint8_t*)0x9 = 0x0;
    *(uint8_t*)0x8 = 0x0;
    *(uint8_t*)0x7 = 0x0;
    *(uint8_t*)0x6 = 0x0;
    *(uint8_t*)0x5 = 0x0;
    *(uint8_t*)0x4 = 0x0;
    *(uint8_t*)0x3 = 0x0;
    *(uint8_t*)0x2 = 0x0;
    *(uint8_t*)0x1 = 0x0;
    *(uint128_t*)0x0 = 0x0;

    // 0x1811a5a21: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v4019;

    // 0x1811a5a45: mov esi, ecx
    *(bytes<0>*)<sym> = t447;

    // 0x1811a5a4f: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v4065;

    // 0x1811a5a6e: mov qword ptr [rbp - 0x10], r15
    *(uint64_t*)0x7fff001fee20 = v2849;

    // 0x1811a5a8d: cmp rsi, rdx
    *(bytes<0>*)<sym> = v4137;

    // 0x1811a5a90: adc ecx, 0
    *(bytes<0>*)<sym> = t448;

    // 0x1811a5a96: cmp rsi, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811a5acd: adc edx, ecx
    *(bytes<0>*)<sym> = t449;

    // 0x1811a5afa: shl edx, 0x19
    *(bytes<0>*)<sym> = t450;

    // 0x1811a5afd: mov qword ptr [rbp - 0x138], rsi
    *(uint8_t*)0x7fff001fecff = t451;
    *(uint8_t*)0x7fff001fecfe = t452;
    *(uint8_t*)0x7fff001fecfd = t453;
    *(uint8_t*)0x7fff001fecfc = t454;
    *(uint8_t*)0x7fff001fecfb = t455;
    *(uint8_t*)0x7fff001fecfa = t456;
    *(uint8_t*)0x7fff001fecf9 = t457;
    *(uint64_t*)0x7fff001fecf8 = v4265;

    // 0x1811a5b0b: or r9d, edx
    *(bytes<0>*)<sym> = t458;

    // 0x1811a5b26: mov r14d, eax
    *(bytes<0>*)<sym> = t459;

    // 0x1811a5b29: and r14d, r8d
    *(bytes<0>*)<sym> = t460;

    // 0x1811a5b2c: shl r14d, 4
    *(bytes<0>*)<sym> = t461;

    // 0x1811a5b37: and eax, 0xf
    *(bytes<0>*)<sym> = t462;

    // 0x1811a5b4a: cmp r11, rdx
    *(bytes<0>*)<sym> = t463;

    // 0x1811a5b4d: adc r9d, edi
    *(bytes<0>*)<sym> = t464;

    // 0x1811a5b50: cmp r11, rsi
    *(bytes<0>*)<sym> = t465;

    // 0x1811a5b53: sbb r9d, ecx
    *(bytes<0>*)<sym> = t466;

    // 0x1811a5b56: lea ecx, [r13 + r9*2]
    *(bytes<0>*)<sym> = t467;

    // 0x1811a5b5b: and ecx, r8d
    *(bytes<0>*)<sym> = t468;

    // 0x1811a5b5e: shl ecx, 4
    *(bytes<0>*)<sym> = t469;

    // 0x1811a5b61: mov qword ptr [rbp - 0x128], r15
    *(uint8_t*)0x7fff001fed0f = t470;
    *(uint8_t*)0x7fff001fed0e = t471;
    *(uint8_t*)0x7fff001fed0d = t472;
    *(uint8_t*)0x7fff001fed0c = t473;
    *(uint8_t*)0x7fff001fed0b = t474;
    *(uint8_t*)0x7fff001fed0a = t475;
    *(uint8_t*)0x7fff001fed09 = t476;
    *(uint64_t*)0x7fff001fed08 = v4409;

    // 0x1811a5b68: cmp r15, r14
    *(bytes<0>*)<sym> = t477;

    // 0x1811a5b6b: adc ecx, eax
    *(bytes<0>*)<sym> = t478;

    // 0x1811a5b6d: shl r9d, 5
    *(bytes<0>*)<sym> = t479;

    // 0x1811a5b71: and r9d, 0x3f800000
    *(bytes<0>*)<sym> = t480;

    // 0x1811a5b78: add r9d, ecx
    *(bytes<0>*)<sym> = t481;

    // 0x1811a5b89: shr r9d, 1
    *(bytes<0>*)<sym> = t482;

    // 0x1811a5b8c: add r9d, eax
    *(bytes<0>*)<sym> = t483;

    // 0x1811a5b93: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = t484;
    *(uint8_t*)0x7fff001fed06 = t485;
    *(uint8_t*)0x7fff001fed05 = t486;
    *(uint8_t*)0x7fff001fed04 = t487;
    *(uint8_t*)0x7fff001fed03 = t488;
    *(uint8_t*)0x7fff001fed02 = t489;
    *(uint8_t*)0x7fff001fed01 = t490;
    *(uint64_t*)0x7fff001fed00 = v4592;

    // 0x1811a5b9d: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t491;
    *(uint8_t*)0x7fff001fedde = t492;
    *(uint8_t*)0x7fff001feddd = t493;
    *(uint8_t*)0x7fff001feddc = t494;
    *(uint8_t*)0x7fff001feddb = t495;
    *(uint8_t*)0x7fff001fedda = t496;
    *(uint8_t*)0x7fff001fedd9 = t497;
    *(uint64_t*)0x7fff001fedd8 = v4610;

    // 0x1811a5bb7: cmp rax, rdi
    *(bytes<0>*)<sym> = t498;

    // 0x1811a5bbd: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v4662;

    // 0x1811a5bc1: lea eax, [r9 + rcx]
    *(bytes<0>*)<sym> = t499;

    // 0x1811a5bf6: mov ecx, r10d
    *(bytes<0>*)<sym> = t500;

    // 0x1811a5bf9: and ecx, r14d
    *(bytes<0>*)<sym> = t501;

    // 0x1811a5c03: lea eax, [rdx + r10]
    *(bytes<0>*)<sym> = t502;

    // 0x1811a5c07: and eax, r14d
    *(bytes<0>*)<sym> = t503;

    // 0x1811a5c0a: lea esi, [r10 + rdx]
    *(bytes<0>*)<sym> = t504;

    // 0x1811a5c0e: add esi, 8
    *(bytes<0>*)<sym> = t505;

    // 0x1811a5c11: and esi, r14d
    *(bytes<0>*)<sym> = t506;

    // 0x1811a5c21: mov qword ptr [rbp - 0x108], r10
    *(uint8_t*)0x7fff001fed2f = t507;
    *(uint8_t*)0x7fff001fed2e = t508;
    *(uint8_t*)0x7fff001fed2d = t509;
    *(uint8_t*)0x7fff001fed2c = t510;
    *(uint8_t*)0x7fff001fed2b = t511;
    *(uint8_t*)0x7fff001fed2a = t512;
    *(uint8_t*)0x7fff001fed29 = t513;
    *(uint64_t*)0x7fff001fed28 = v4721;

    // 0x1811a5c2c: mov r13d, edx
    *(bytes<0>*)<sym> = t514;

    // 0x1811a5c2f: and r13d, r14d
    *(bytes<0>*)<sym> = t515;

    // 0x1811a5c34: cmp ecx, eax
    *(bytes<0>*)<sym> = t516;

    // 0x1811a5c39: add r8d, ebx
    *(bytes<0>*)<sym> = t517;

    // 0x1811a5c3c: lea ecx, [r8 + rdx]
    *(bytes<0>*)<sym> = t518;

    // 0x1811a5c40: and ecx, r14d
    *(bytes<0>*)<sym> = t519;

    // 0x1811a5c43: cmp esi, eax
    *(bytes<0>*)<sym> = t520;

    // 0x1811a5c45: adc edx, r8d
    *(bytes<0>*)<sym> = t521;

    // 0x1811a5c4a: and eax, r14d
    *(bytes<0>*)<sym> = t522;

    // 0x1811a5c62: cmp eax, ecx
    *(bytes<0>*)<sym> = t523;

    // 0x1811a5c67: cmp r13d, ecx
    *(bytes<0>*)<sym> = t524;

    // 0x1811a5c6d: test r8d, 0x7fffffff
    *(bytes<0>*)<sym> = t525;

    // 0x1811a5c8b: movzx ecx, bl
    *(bytes<0>*)<sym> = t526;
    *(bytes<0>*)<sym> = t527;

    // 0x1811a5ca5: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x352cf85992487d13;

    // 0x1811a5cac: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v5012;

    // 0x1811a5cbf: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x352cf85992487d14;

    // 0x1811a5cc6: mov qword ptr [rbp - 0x50], rsi
    *(uint64_t*)0x7fff001fede0 = v5042;

    // 0x1811a5d20: mov qword ptr [rbp - 0x48], rsi
    *(uint64_t*)0x7fff001fede8 = v5129;

    // 0x1811a5db0: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t528;
    *(uint8_t*)0x7fff001fed36 = t529;
    *(uint8_t*)0x7fff001fed35 = t530;
    *(uint8_t*)0x7fff001fed34 = t531;
    *(uint8_t*)0x7fff001fed33 = t532;
    *(uint8_t*)0x7fff001fed32 = t533;
    *(uint8_t*)0x7fff001fed31 = t534;
    *(uint64_t*)0x7fff001fed30 = v5295;

    // 0x1811a5dbb: mov qword ptr [r8 + r14], rax
    *(uint8_t*)0x17 = t535;
    *(uint8_t*)0x16 = t536;
    *(uint8_t*)0x15 = t537;
    *(uint8_t*)0x14 = t538;
    *(uint8_t*)0x13 = t539;
    *(uint8_t*)0x12 = t540;
    *(uint8_t*)0x11 = t541;
    *(uint64_t*)0x10 = v5277;

    // 0x1811a5e14: cmp r13, 8
    *(bytes<0>*)<sym> = t542;

    // 0x1811a5e18: adc r9d, dword ptr [rbp - 0x28]
    *(bytes<0>*)<sym> = t543;

    // 0x1811a5eb1: mov qword ptr [rbp - 0xf8], r13
    *(uint8_t*)0x7fff001fed3f = 0xd5;
    *(uint8_t*)0x7fff001fed3e = 0x37;
    *(uint8_t*)0x7fff001fed3d = 0xb;
    *(uint8_t*)0x7fff001fed3c = 0x42;
    *(uint8_t*)0x7fff001fed3b = 0x5b;
    *(uint8_t*)0x7fff001fed3a = 0xe3;
    *(uint8_t*)0x7fff001fed39 = 0xd1;
    *(uint64_t*)0x7fff001fed38 = v5616;

    // 0x1811a5f14: mov qword ptr [rbp - 0x58], r9
    *(uint8_t*)0x7fff001feddf = 0xe4;
    *(uint8_t*)0x7fff001fedde = 0x7c;
    *(uint8_t*)0x7fff001feddd = 0x47;
    *(uint8_t*)0x7fff001feddc = 0x7c;
    *(uint8_t*)0x7fff001feddb = 0xb2;
    *(uint8_t*)0x7fff001fedda = 0x13;
    *(uint8_t*)0x7fff001fedd9 = 0x5d;
    *(uint64_t*)0x7fff001fedd8 = v5728;

    // 0x1811a5fb5: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5913;

    // 0x1811a5fde: mov qword ptr [rbp - 0x28], r8
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5504;

    // 0x1811a6017: mov qword ptr [rbp - 0xe8], rdi
    *(uint64_t*)0x7fff001fed48 = v6034;

    // 0x1811a602f: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6058;

    // 0x1811a6182: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6458;

    // 0x1811a6195: and ecx, edi
    *(bytes<0>*)<sym> = t544;

    // 0x1811a61c9: mov qword ptr [rbp - 0x50], r11
    *(uint8_t*)0x7fff001fede7 = t545;
    *(uint8_t*)0x7fff001fede6 = t546;
    *(uint8_t*)0x7fff001fede5 = t547;
    *(uint8_t*)0x7fff001fede4 = t548;
    *(uint8_t*)0x7fff001fede3 = t549;
    *(uint8_t*)0x7fff001fede2 = t550;
    *(uint8_t*)0x7fff001fede1 = t551;
    *(uint64_t*)0x7fff001fede0 = v6547;

    // 0x1811a621e: mov qword ptr [rbp - 8], r9
    *(uint8_t*)0x7fff001fee2f = t552;
    *(uint8_t*)0x7fff001fee2e = t553;
    *(uint8_t*)0x7fff001fee2d = t554;
    *(uint8_t*)0x7fff001fee2c = t555;
    *(uint8_t*)0x7fff001fee2b = t556;
    *(uint8_t*)0x7fff001fee2a = t557;
    *(uint8_t*)0x7fff001fee29 = t558;
    *(uint64_t*)0x7fff001fee28 = v6494;

    // 0x1811a6297: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v6798;

    // 0x1811a629e: mov qword ptr [rbp - 0x38], r12
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6732;

    // 0x1811a62bc: or qword ptr [rbp - 0xe8], r10
    *(uint8_t*)0x7fff001fed4f = 0xeb;
    *(uint8_t*)0x7fff001fed4e = 0xdf;
    *(uint8_t*)0x7fff001fed4d = 0xfb;
    *(uint8_t*)0x7fff001fed4c = 0xef;
    *(uint8_t*)0x7fff001fed4b = 0xff;
    *(uint8_t*)0x7fff001fed4a = 0x9f;
    *(uint8_t*)0x7fff001fed49 = 0xff;
    *(uint64_t*)0x7fff001fed48 = 0xebdffbefff9fffff;

    // 0x1811a632a: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t559;
    *(uint8_t*)0x7fff001fedf6 = t560;
    *(uint8_t*)0x7fff001fedf5 = t561;
    *(uint8_t*)0x7fff001fedf4 = t562;
    *(uint8_t*)0x7fff001fedf3 = t563;
    *(uint8_t*)0x7fff001fedf2 = t564;
    *(uint8_t*)0x7fff001fedf1 = t565;
    *(uint64_t*)0x7fff001fedf0 = v6957;

    // 0x1811a6332: mov qword ptr [rax], rcx
    *(uint8_t*)0x7fff001fee47 = t559;
    *(uint8_t*)0x7fff001fee46 = t560;
    *(uint8_t*)0x7fff001fee45 = t561;
    *(uint8_t*)0x7fff001fee44 = t562;
    *(uint8_t*)0x7fff001fee43 = t563;
    *(uint8_t*)0x7fff001fee42 = t564;
    *(uint8_t*)0x7fff001fee41 = t565;
    *(uint64_t*)0x7fff001fee40 = v6957;

    // 0x1811a6335: mov qword ptr [rax + 8], r10
    *(uint8_t*)0x7fff001fee4f = t566;
    *(uint8_t*)0x7fff001fee4e = t567;
    *(uint8_t*)0x7fff001fee4d = t568;
    *(uint8_t*)0x7fff001fee4c = t569;
    *(uint8_t*)0x7fff001fee4b = t570;
    *(uint8_t*)0x7fff001fee4a = t571;
    *(uint8_t*)0x7fff001fee49 = t572;
    *(uint64_t*)0x7fff001fee48 = v6939;

    // 0x1811a6351: mov edi, dword ptr [rbp - 0xc0]
    *(bytes<0>*)<sym> = t573;

    // 0x1811a636c: cmp rdi, r10
    *(bytes<0>*)<sym> = t574;

    // 0x1811a637d: cmp r10, r14
    *(bytes<0>*)<sym> = t575;

    // 0x1811a6380: sbb r13d, 0
    *(bytes<0>*)<sym> = t576;

    // 0x1811a63cb: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t577;
    *(uint8_t*)0x7fff001fee26 = t578;
    *(uint8_t*)0x7fff001fee25 = t579;
    *(uint8_t*)0x7fff001fee24 = t580;
    *(uint8_t*)0x7fff001fee23 = t556;
    *(uint8_t*)0x7fff001fee22 = t557;
    *(uint8_t*)0x7fff001fee21 = t558;
    *(uint64_t*)0x7fff001fee20 = v7191;

    // 0x1811a63e3: mov qword ptr [r9 + 0x38], rdi
    *(uint8_t*)0x7fff001fee7f = t581;
    *(uint8_t*)0x7fff001fee7e = t582;
    *(uint8_t*)0x7fff001fee7d = t583;
    *(uint8_t*)0x7fff001fee7c = t584;
    *(uint8_t*)0x7fff001fee7b = t585;
    *(uint8_t*)0x7fff001fee7a = t586;
    *(uint8_t*)0x7fff001fee79 = t587;
    *(uint64_t*)0x7fff001fee78 = v7235;

    // 0x1811a645c: cmp r8, rdi
    *(bytes<0>*)<sym> = v7356;

    // 0x1811a6466: cmp r8, rdx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811a6493: mov qword ptr [r9 + 0x78], r12
    *(uint8_t*)0x7fff001feebf = t588;
    *(uint8_t*)0x7fff001feebe = t589;
    *(uint8_t*)0x7fff001feebd = t590;
    *(uint8_t*)0x7fff001feebc = t591;
    *(uint8_t*)0x7fff001feebb = t592;
    *(uint8_t*)0x7fff001feeba = t593;
    *(uint8_t*)0x7fff001feeb9 = t594;
    *(uint64_t*)0x7fff001feeb8 = v7487;

    // 0x1811a657b: mov qword ptr [r9 + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = t595;
    *(uint8_t*)0x7fff001feec6 = t596;
    *(uint8_t*)0x7fff001feec5 = t597;
    *(uint8_t*)0x7fff001feec4 = t598;
    *(uint8_t*)0x7fff001feec3 = t599;
    *(uint8_t*)0x7fff001feec2 = t600;
    *(uint8_t*)0x7fff001feec1 = t601;
    *(uint64_t*)0x7fff001feec0 = v7759;

    // 0x1811a65e3: mov qword ptr [r15 + 0x88], rcx
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v7861;

    // 0x1811a65ff: mov qword ptr [r15 + 0xa0], rdx
    *(uint8_t*)0x7fff001feee7 = t602;
    *(uint8_t*)0x7fff001feee6 = t603;
    *(uint8_t*)0x7fff001feee5 = t604;
    *(uint8_t*)0x7fff001feee4 = t605;
    *(uint8_t*)0x7fff001feee3 = t606;
    *(uint8_t*)0x7fff001feee2 = t607;
    *(uint8_t*)0x7fff001feee1 = t608;
    *(uint64_t*)0x7fff001feee0 = v7892;

    // 0x1811a6628: mov qword ptr [r15 + 0xc0], rdx
    *(uint8_t*)0x7fff001fef07 = t609;
    *(uint8_t*)0x7fff001fef06 = t610;
    *(uint8_t*)0x7fff001fef05 = t611;
    *(uint8_t*)0x7fff001fef04 = t612;
    *(uint8_t*)0x7fff001fef03 = t613;
    *(uint8_t*)0x7fff001fef02 = t614;
    *(uint8_t*)0x7fff001fef01 = t615;
    *(uint64_t*)0x7fff001fef00 = v7934;

    // 0x1811a666e: mov qword ptr [r15 + 0xc8], rcx
    *(uint8_t*)0x7fff001fef0f = t616;
    *(uint8_t*)0x7fff001fef0e = t617;
    *(uint8_t*)0x7fff001fef0d = t618;
    *(uint8_t*)0x7fff001fef0c = t619;
    *(uint8_t*)0x7fff001fef0b = t620;
    *(uint8_t*)0x7fff001fef0a = t621;
    *(uint8_t*)0x7fff001fef09 = t622;
    *(uint64_t*)0x7fff001fef08 = v8016;

    // 0x1811a667c: mov qword ptr [rbp - 0x20], r14
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v7485;

    // 0x1811a6687: mov qword ptr [r15 + 0xf0], r10
    *(uint8_t*)0x7fff001fef37 = t623;
    *(uint8_t*)0x7fff001fef36 = t624;
    *(uint8_t*)0x7fff001fef35 = t625;
    *(uint8_t*)0x7fff001fef34 = t626;
    *(uint8_t*)0x7fff001fef33 = t627;
    *(uint8_t*)0x7fff001fef32 = t628;
    *(uint8_t*)0x7fff001fef31 = t629;
    *(uint64_t*)0x7fff001fef30 = v8060;

    // 0x1811a66a6: mov qword ptr [r15 + 0xf8], rcx
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = v8095;

    // 0x1811a66ba: mov qword ptr [r15 + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t630;
    *(uint8_t*)0x7fff001fef66 = t631;
    *(uint8_t*)0x7fff001fef65 = t632;
    *(uint8_t*)0x7fff001fef64 = t633;
    *(uint8_t*)0x7fff001fef63 = t634;
    *(uint8_t*)0x7fff001fef62 = t635;
    *(uint8_t*)0x7fff001fef61 = t636;
    *(uint64_t*)0x7fff001fef60 = v8128;

    // 0x1811a683c: mov qword ptr [r12 + 0x170], r9
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v8525;

    // 0x1811a687f: mov qword ptr [r12 + 0x178], r9
    *(uint8_t*)0x7fff001fefbf = t637;
    *(uint8_t*)0x7fff001fefbe = t638;
    *(uint8_t*)0x7fff001fefbd = t639;
    *(uint8_t*)0x7fff001fefbc = t640;
    *(uint8_t*)0x7fff001fefbb = t641;
    *(uint8_t*)0x7fff001fefba = t642;
    *(uint8_t*)0x7fff001fefb9 = t643;
    *(uint64_t*)0x7fff001fefb8 = v8596;

    // 0x1811a68b2: mov qword ptr [r12 + 0x198], r8
    *(uint8_t*)0x7fff001fefdf = t644;
    *(uint8_t*)0x7fff001fefde = t645;
    *(uint8_t*)0x7fff001fefdd = t646;
    *(uint8_t*)0x7fff001fefdc = t647;
    *(uint8_t*)0x7fff001fefdb = t648;
    *(uint8_t*)0x7fff001fefda = t649;
    *(uint8_t*)0x7fff001fefd9 = t650;
    *(uint64_t*)0x7fff001fefd8 = v8655;

    // 0x1804029d6: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x40;
    *(uint8_t*)0x7fff001fee39 = 0x29;
    *(uint64_t*)0x7fff001fee38 = 0x1804029db;

    // 0x1804029e3: call 0x180185f38
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x40;
    *(uint8_t*)0x7fff001feff9 = 0x29;
    *(uint64_t*)0x7fff001feff8 = 0x1804029e8;

    // 0x180185f38: push r15
    *(uint8_t*)0x7fff001feff7 = t651;
    *(uint8_t*)0x7fff001feff6 = t652;
    *(uint8_t*)0x7fff001feff5 = t653;
    *(uint8_t*)0x7fff001feff4 = t654;
    *(uint8_t*)0x7fff001feff3 = t655;
    *(uint8_t*)0x7fff001feff2 = t656;
    *(uint8_t*)0x7fff001feff1 = t657;
    *(uint64_t*)0x7fff001feff0 = v8848;

    // 0x180185f3a: push r14
    *(uint8_t*)0x7fff001fefef = t658;
    *(uint8_t*)0x7fff001fefee = t659;
    *(uint8_t*)0x7fff001fefed = t660;
    *(uint8_t*)0x7fff001fefec = t661;
    *(uint8_t*)0x7fff001fefeb = t662;
    *(uint8_t*)0x7fff001fefea = t663;
    *(uint8_t*)0x7fff001fefe9 = t664;
    *(uint64_t*)0x7fff001fefe8 = v8852;

    // 0x180185f3c: push r13
    *(uint8_t*)0x7fff001fefe7 = t665;
    *(uint8_t*)0x7fff001fefe6 = t666;
    *(uint8_t*)0x7fff001fefe5 = t667;
    *(uint8_t*)0x7fff001fefe4 = t668;
    *(uint8_t*)0x7fff001fefe3 = t669;
    *(uint8_t*)0x7fff001fefe2 = t670;
    *(uint8_t*)0x7fff001fefe1 = t671;
    *(uint64_t*)0x7fff001fefe0 = v8872;

    // 0x180185f3e: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v8862;

    // 0x180185f40: push rsi
    *(uint8_t*)0x7fff001fefd7 = t672;
    *(uint8_t*)0x7fff001fefd6 = t673;
    *(uint8_t*)0x7fff001fefd5 = t674;
    *(uint8_t*)0x7fff001fefd4 = t675;
    *(uint8_t*)0x7fff001fefd3 = t676;
    *(uint8_t*)0x7fff001fefd2 = t677;
    *(uint8_t*)0x7fff001fefd1 = t678;
    *(uint64_t*)0x7fff001fefd0 = v8868;

    // 0x180185f41: push rdi
    *(uint8_t*)0x7fff001fefcf = t679;
    *(uint8_t*)0x7fff001fefce = t680;
    *(uint8_t*)0x7fff001fefcd = t681;
    *(uint8_t*)0x7fff001fefcc = t682;
    *(uint8_t*)0x7fff001fefcb = t683;
    *(uint8_t*)0x7fff001fefca = t684;
    *(uint8_t*)0x7fff001fefc9 = t685;
    *(uint64_t*)0x7fff001fefc8 = v8826;

    // 0x180185f42: push rbx
    *(uint8_t*)0x7fff001fefc7 = t686;
    *(uint8_t*)0x7fff001fefc6 = t687;
    *(uint8_t*)0x7fff001fefc5 = t688;
    *(uint8_t*)0x7fff001fefc4 = t689;
    *(uint8_t*)0x7fff001fefc3 = t690;
    *(uint8_t*)0x7fff001fefc2 = t691;
    *(uint8_t*)0x7fff001fefc1 = t692;
    *(uint64_t*)0x7fff001fefc0 = v8860;

    // 0x180185f6f: mov ecx, ebx
    *(bytes<0>*)<sym> = t693;

    // 0x180185f97: mov ecx, ebx
    *(bytes<0>*)<sym> = t693;

    // 0x18018604c: call r9
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x1;
    *(uint8_t*)0x7fff001fef9b = 0x80;
    *(uint8_t*)0x7fff001fef9a = 0x18;
    *(uint8_t*)0x7fff001fef99 = 0x60;
    *(uint64_t*)0x7fff001fef98 = 0x18018604f;
```
