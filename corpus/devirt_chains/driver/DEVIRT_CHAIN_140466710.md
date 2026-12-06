# Devirtualized pseudocode — chain driver_140466710

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140466710` |
| seed | `0xcfbc2c6c75897039` |
| insns_emulated | `3656` |
| expected_insns | `954` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd25a68` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 952 |
| raw mem_writes | 6318 |
| stmts after lifting | 2148 |
| constant-only writes before fold | 1081 |
| constant-only writes after fold  | 1081 |
| byte-stores coalesced | 107 |
| stmts killed by DCE | 552 |
| CSE duplicate RHS avoided | 70 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.48 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd25a6a
```

## CSE common sub-expressions

```
    t1 = (v4066 + v3443)
    t2 = (v4068 + v4021)
    t3 = (v4129 ^ v4125)
    t4 = (v4131 * v4125)
    t5 = (v4142 >> 0x3c)
    t6 = (v4151 >> 0x20)
    t7 = (v4153 >> (zext<64>(extract<7:0>(v4144)) & 0x3f))
    t8 = (v4160 ^ v4138)
    t9 = (v4176 ^ v4174)
   t10 = (v4178 * v4174)
   t11 = (v4189 >> 0x3c)
   t12 = (v4198 >> 0x20)
   t13 = (v4200 >> (zext<64>(extract<7:0>(v4191)) & 0x3f))
   t14 = (v4167 * v4125)
   t15 = (v4207 ^ v4185)
   t16 = (v4218 * v4174)
   t17 = (v4214 ^ v4225)
   t18 = (v4238 ^ v4236)
   t19 = (v4240 * v4236)
   t20 = (v4251 >> 0x3c)
   t21 = (v4260 >> 0x20)
   t22 = (v4262 >> (zext<64>(extract<7:0>(v4253)) & 0x3f))
   t23 = (v4276 ^ v4229)
   t24 = (v4269 ^ v4247)
   t25 = (v4285 * v4236)
   t26 = (v4292 ^ v4225)
   t27 = (v4303 ^ v4296)
   t28 = (v4305 | v4278)
   t29 = concat(0x0, ((v4344 == 1) ? 0x1 : 0x0))
   t30 = (v4350 ^ v4348)
   t31 = (v4352 * v4348)
   t32 = (v4363 >> 0x3c)
   t33 = (v4372 >> 0x20)
   t34 = (v4374 >> (zext<64>(extract<7:0>(v4365)) & 0x3f))
   t35 = (v4381 ^ v4359)
   t36 = (v4388 * v4348)
   t37 = (v4395 ^ v4225)
   t38 = concat(0x0, ((v4414 == 1) ? 0x1 : 0x0))
   t39 = zext<?>(v4420)
   t40 = (v4443 ^ v4441)
   t41 = (v4445 * v4441)
   t42 = (v4456 >> 0x3c)
   t43 = (v4465 >> 0x20)
   t44 = (v4467 >> (zext<64>(extract<7:0>(v4458)) & 0x3f))
   t45 = (v4474 ^ v4452)
   t46 = (v4481 * v4441)
   t47 = (v4488 ^ v4225)
   t48 = (v4492 - v4328)
   t49 = (v4507 + v4499)
   t50 = (v4509 * v4428)
   t51 = (v4517 + v4328)
   t52 = (v4736 - v4521)
   t53 = (v4949 - v4521)
   t54 = (v4971 ^ v4967)
   t55 = (v4973 * v4967)
   t56 = (v4984 >> 0x3c)
   t57 = (v4993 >> 0x20)
   t58 = (v4995 >> (zext<64>(extract<7:0>(v4986)) & 0x3f))
   t59 = (v5009 + v4959)
   t60 = (v5002 ^ v4980)
   t61 = (v5019 * v4967)
   t62 = (v5032 ^ v5030)
   t63 = (v5034 * v5030)
   t64 = (v5045 >> 0x3c)
   t65 = (v5054 >> 0x20)
   t66 = (v5056 >> (zext<64>(extract<7:0>(v5047)) & 0x3f))
   t67 = (v5063 ^ v5041)
   t68 = (v5070 * v5030)
   t69 = (v5026 ^ v5077)
   t70 = (v5090 ^ v5088)
   t71 = (v5092 * v5088)
   t72 = (v5103 >> 0x3c)
   t73 = (v5112 >> 0x20)
   t74 = (v5114 >> (zext<64>(extract<7:0>(v5105)) & 0x3f))
   t75 = (v5128 ^ v5081)
   t76 = (v5121 ^ v5099)
   t77 = (v5137 * v5088)
   t78 = (v5144 ^ v5077)
   t79 = (v5155 ^ v5148)
   t80 = (v5157 | v5130)
   t81 = (v5173 ^ v5171)
   t82 = (v5175 * v5171)
   t83 = (v5186 >> 0x3c)
   t84 = (v5195 >> 0x20)
   t85 = (v5197 >> (zext<64>(extract<7:0>(v5188)) & 0x3f))
   t86 = (v5204 ^ v5182)
   t87 = (v5211 * v5171)
   t88 = (v5218 ^ v5077)
   t89 = (v5229 ^ v5222)
   t90 = (v5257 - v5255)
   t91 = (v5231 | v5164)
   t92 = concat(0x0, ((v5296 == 1) ? 0x1 : 0x0))
   t93 = (v4969 ^ v5300)
   t94 = (v5302 * v5300)
   t95 = (v5313 >> 0x3c)
   t96 = (v5322 >> 0x20)
   t97 = (v5324 >> (zext<64>(extract<7:0>(v5315)) & 0x3f))
   t98 = (v5331 ^ v5309)
   t99 = (v5338 * v5300)
  t100 = (v5345 ^ v5077)
  t101 = (v5349 - v4521)
  t102 = (v5388 + v5380)
  t103 = (v5438 - v5430)
  t104 = (v4521 + v3339)
  t105 = (v5480 + v5472)
  t106 = (v5579 * v5551)
  t107 = (v5600 - v5607)
  t108 = (v5623 + v5615)
  t109 = (v5551 - v5639)
  t110 = (v5655 * v5547)
  t111 = (v5669 - v5607)
  t112 = (v5657 - v5607)
  t113 = (v5823 - v5821)
  t114 = (v5833 * v5825)
  t115 = (v5821 + v5835)
  t116 = (v5841 - v5848)
  t117 = (v5864 + v5856)
  t118 = (v5886 - v5878)
  t119 = (v5906 - v5848)
  t120 = (v5937 + v5929)
  t121 = (v6036 - v6034)
  t122 = (v6038 - v6027)
  t123 = (v6056 + v6054)
  t124 = zext<?>(v6146)
  t125 = zext<?>(v6154)
  t126 = (v6107 + v6121)
  t127 = zext<?>(v6177)
  t128 = zext<?>(v6180)
  t129 = zext<?>(v6188)
  t130 = (v6144 >> 0x1c)
  t131 = zext<?>(v6219)
  t132 = zext<?>(v6222)
  t133 = zext<?>(v6230)
  t134 = zext<?>(v6233)
  t135 = concat(0x0, (((~(v6267) & ~(v6271)) == 1) ? 0x1 : 0x0))
  t136 = zext<?>(v6285)
  t137 = zext<?>(v6301)
  t138 = zext<?>(v6310)
  t139 = (v6302 << 0x1c)
  t140 = (v6332 >> 0x38)
  t141 = concat(0x0, extract<7:0>(v6334))
  t142 = concat(extract<63:8>(v6223), 0x0)
  t143 = concat(extract<63:8>(v5813), (((~(v6400) & ~(v6404)) == 1) ? 0x1 : 0x0))
  t144 = zext<?>(v6456)
  t145 = zext<?>(v6465)
  t146 = concat(extract<63:8>(v6223), ((v6479 == 1) ? 0x1 : 0x0))
  t147 = concat(0x0, ((((~(v6267) & ~(v6271)) == 1) ? 0x1 : 0x0) & ((v6479 == 1) ? 0x1 : 0x0)))
  t148 = concat(0x0, (((((~(v6267) & ~(v6271)) == 1) ? 0x1 : 0x0) & ((v6479 == 1) ? 0x1 : 0x0)) | (((~(v6400) & ~(v6404)) == 1) ? 0x1 : 0x0)))
  t149 = concat(0x0, ((((((~(v6267) & ~(v6271)) == 1) ? 0x1 : 0x0) & ((v6479 == 1) ? 0x1 : 0x0)) | (((~(v6400) & ~(v6404)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v6334)))
  t150 = concat(0x0, (extract<7:0>(v6334) - ((((((~(v6267) & ~(v6271)) == 1) ? 0x1 : 0x0) & ((v6479 == 1) ? 0x1 : 0x0)) | (((~(v6400) & ~(v6404)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v6334))))
  t151 = (v6531 & v6325)
  t152 = zext<?>(v6541)
  t153 = (v6542 << 0x38)
  t154 = (v6533 | v6544)
  t155 = (v6558 * v6560)
  t156 = (v6560 - v6551)
  t157 = (v6574 * v5572)
  t158 = (v6551 + v6576)
  t159 = (v6599 - v6580)
  t160 = (v6601 + v6609)
  t161 = (v6566 - v6625)
  t162 = (v3506 & v4084)
  t163 = (v6649 - v6580)
  t164 = (v6562 - v6580)
  t165 = (v6807 | v6819)
  t166 = (v6848 * v6830)
  t167 = (v6854 + v6850)
  t168 = (v6898 & 0xffffffffffffff00)
  t169 = (v6907 | v6900)
  t170 = (v6916 * v6909)
  t171 = (v6922 * v6909)
  t172 = (v6896 + v6924)
  t173 = (v6821 * v6928)
  t174 = (v6592 + v6924)
  t175 = (v6940 - v6936)
  t176 = (v6948 + v6956)
  t177 = (v6918 + v6972)
  t178 = (v6928 - v6972)
  t179 = (v6992 * v6819)
  t180 = (v6815 - v7000)
  t181 = (v7023 + v7015)
  t182 = (v7045 + v7037)
  t183 = (v7069 + v7061)
  t184 = (v7093 + v7085)
  t185 = (v7127 * v3430)
  t186 = (v6924 - v6936)
  t187 = (v7133 + v7129)
  t188 = (v7200 * v6830)
  t189 = (v7206 + v7202)
  t190 = (v7208 * v3443)
  t191 = (v7235 - v7242)
  t192 = (v7252 + v7244)
  t193 = (v7299 * v7291)
  t194 = (v7307 - v7301)
  t195 = (v7291 - v7335)
  t196 = (v7368 >> 0x6)
  t197 = (v7370 - v7327)
  t198 = (v7547 + v7539)
  t199 = (v7561 + v7000)
  t200 = (v7617 + v7609)
  t201 = (v7619 + v5528)
  t202 = (v7801 * v7799)
  t203 = (v7807 >> 0x20)
  t204 = (v7816 >> 0x3c)
  t205 = (v7809 >> (zext<64>(extract<7:0>(v7818)) & 0x3f))
  t206 = (v7825 ^ v7803)
  t207 = (v7834 * v7799)
  t208 = (v7841 ^ v7795)
  t209 = (v7797 << 0x30)
  t210 = (v7852 | v7691)
  t211 = (v7866 * v7845)
  t212 = -(v7868)
  t213 = (v7884 * v7845)
  t214 = (v7890 ^ v7795)
  t215 = (v7892 ^ v7886)
  t216 = (v7906 * v7845)
  t217 = (v7912 - v7908)
  t218 = extract<63:56>(v2048)
  t219 = extract<55:48>(v2048)
  t220 = extract<47:40>(v2048)
  t221 = extract<39:32>(v2048)
  t222 = extract<31:24>(v2048)
  t223 = extract<23:16>(v2048)
  t224 = extract<15:8>(v2048)
  t225 = extract<63:56>(v2050)
  t226 = extract<55:48>(v2050)
  t227 = extract<47:40>(v2050)
  t228 = extract<39:32>(v2050)
  t229 = extract<31:24>(v2050)
  t230 = extract<23:16>(v2050)
  t231 = extract<15:8>(v2050)
  t232 = extract<63:56>(v2054)
  t233 = extract<55:48>(v2054)
  t234 = extract<47:40>(v2054)
  t235 = extract<39:32>(v2054)
  t236 = extract<31:24>(v2054)
  t237 = extract<23:16>(v2054)
  t238 = extract<15:8>(v2054)
  t239 = extract<63:56>(v2058)
  t240 = extract<55:48>(v2058)
  t241 = extract<47:40>(v2058)
  t242 = extract<39:32>(v2058)
  t243 = extract<31:24>(v2058)
  t244 = extract<23:16>(v2058)
  t245 = extract<15:8>(v2058)
  t246 = extract<63:56>(v2056)
  t247 = extract<55:48>(v2056)
  t248 = extract<47:40>(v2056)
  t249 = extract<39:32>(v2056)
  t250 = extract<31:24>(v2056)
  t251 = extract<23:16>(v2056)
  t252 = extract<15:8>(v2056)
  t253 = extract<63:56>(v2051)
  t254 = extract<55:48>(v2051)
  t255 = extract<47:40>(v2051)
  t256 = extract<39:32>(v2051)
  t257 = extract<31:24>(v2051)
  t258 = extract<23:16>(v2051)
  t259 = extract<15:8>(v2051)
  t260 = extract<63:56>(v2053)
  t261 = extract<55:48>(v2053)
  t262 = extract<47:40>(v2053)
  t263 = extract<39:32>(v2053)
  t264 = extract<31:24>(v2053)
  t265 = extract<23:16>(v2053)
  t266 = extract<15:8>(v2053)
  t267 = extract<63:56>(v2055)
  t268 = extract<55:48>(v2055)
  t269 = extract<47:40>(v2055)
  t270 = extract<39:32>(v2055)
  t271 = extract<31:24>(v2055)
  t272 = extract<23:16>(v2055)
  t273 = extract<15:8>(v2055)
  t274 = extract<63:56>(v2057)
  t275 = extract<55:48>(v2057)
  t276 = extract<47:40>(v2057)
  t277 = extract<39:32>(v2057)
  t278 = extract<31:24>(v2057)
  t279 = extract<23:16>(v2057)
  t280 = extract<15:8>(v2057)
  t281 = extract<63:56>(v2403)
  t282 = extract<55:48>(v2403)
  t283 = extract<47:40>(v2403)
  t284 = extract<39:32>(v2403)
  t285 = extract<31:24>(v2403)
  t286 = extract<23:16>(v2403)
  t287 = extract<15:8>(v2403)
  t288 = extract<63:56>(v2059)
  t289 = extract<55:48>(v2059)
  t290 = extract<47:40>(v2059)
  t291 = extract<39:32>(v2059)
  t292 = extract<31:24>(v2059)
  t293 = extract<23:16>(v2059)
  t294 = extract<15:8>(v2059)
  t295 = extract<63:56>(v2049)
  t296 = extract<55:48>(v2049)
  t297 = extract<47:40>(v2049)
  t298 = extract<39:32>(v2049)
  t299 = extract<31:24>(v2049)
  t300 = extract<23:16>(v2049)
  t301 = extract<15:8>(v2049)
  t302 = extract<63:56>(v3352)
  t303 = extract<55:48>(v3352)
  t304 = extract<47:40>(v3352)
  t305 = extract<39:32>(v3352)
  t306 = extract<31:24>(v3352)
  t307 = extract<23:16>(v3352)
  t308 = extract<15:8>(v3352)
  t309 = extract<63:56>(v3365)
  t310 = extract<55:48>(v3365)
  t311 = extract<47:40>(v3365)
  t312 = extract<39:32>(v3365)
  t313 = extract<31:24>(v3365)
  t314 = extract<23:16>(v3365)
  t315 = extract<15:8>(v3365)
  t316 = extract<63:56>(v3391)
  t317 = extract<55:48>(v3391)
  t318 = extract<47:40>(v3391)
  t319 = extract<39:32>(v3391)
  t320 = extract<31:24>(v3391)
  t321 = extract<23:16>(v3391)
  t322 = extract<15:8>(v3391)
  t323 = extract<63:56>(v3417)
  t324 = extract<55:48>(v3417)
  t325 = extract<47:40>(v3417)
  t326 = extract<39:32>(v3417)
  t327 = extract<31:24>(v3417)
  t328 = extract<23:16>(v3417)
  t329 = extract<15:8>(v3417)
  t330 = extract<63:56>(v3430)
  t331 = extract<55:48>(v3430)
  t332 = extract<47:40>(v3430)
  t333 = extract<39:32>(v3430)
  t334 = extract<31:24>(v3430)
  t335 = extract<23:16>(v3430)
  t336 = extract<15:8>(v3430)
  t337 = extract<63:56>(v3443)
  t338 = extract<55:48>(v3443)
  t339 = extract<47:40>(v3443)
  t340 = extract<39:32>(v3443)
  t341 = extract<31:24>(v3443)
  t342 = extract<23:16>(v3443)
  t343 = extract<15:8>(v3443)
  t344 = extract<63:56>(v3456)
  t345 = extract<55:48>(v3456)
  t346 = extract<47:40>(v3456)
  t347 = extract<39:32>(v3456)
  t348 = extract<31:24>(v3456)
  t349 = extract<23:16>(v3456)
  t350 = extract<15:8>(v3456)
  t351 = extract<63:56>(v3469)
  t352 = extract<55:48>(v3469)
  t353 = extract<47:40>(v3469)
  t354 = extract<39:32>(v3469)
  t355 = extract<31:24>(v3469)
  t356 = extract<23:16>(v3469)
  t357 = extract<15:8>(v3469)
  t358 = extract<63:56>(v3482)
  t359 = extract<55:48>(v3482)
  t360 = extract<47:40>(v3482)
  t361 = extract<39:32>(v3482)
  t362 = extract<31:24>(v3482)
  t363 = extract<23:16>(v3482)
  t364 = extract<15:8>(v3482)
  t365 = extract<63:56>(v3506)
  t366 = extract<55:48>(v3506)
  t367 = extract<47:40>(v3506)
  t368 = extract<39:32>(v3506)
  t369 = extract<31:24>(v3506)
  t370 = extract<23:16>(v3506)
  t371 = extract<15:8>(v3506)
  t372 = extract<63:56>(v4076)
  t373 = extract<55:48>(v4076)
  t374 = extract<47:40>(v4076)
  t375 = extract<39:32>(v4076)
  t376 = extract<31:24>(v4076)
  t377 = extract<23:16>(v4076)
  t378 = extract<15:8>(v4076)
  t379 = extract<63:56>((v3506 & v4084))
  t380 = extract<55:48>((v3506 & v4084))
  t381 = extract<47:40>((v3506 & v4084))
  t382 = extract<39:32>((v3506 & v4084))
  t383 = extract<31:24>((v3506 & v4084))
  t384 = extract<23:16>((v3506 & v4084))
  t385 = extract<15:8>((v3506 & v4084))
  t386 = (v4399 - v4406)
  t387 = (extract<31:0>(v4418) & extract<31:0>(v4346))
  t388 = extract<63:56>(v4421)
  t389 = extract<55:48>(v4421)
  t390 = extract<47:40>(v4421)
  t391 = extract<39:32>(v4421)
  t392 = extract<31:24>(v4420)
  t393 = extract<23:16>(v4420)
  t394 = extract<15:8>(v4420)
  t395 = extract<63:56>(v5528)
  t396 = extract<55:48>(v5528)
  t397 = extract<47:40>(v5528)
  t398 = extract<39:32>(v5528)
  t399 = extract<31:24>(v5528)
  t400 = extract<23:16>(v5528)
  t401 = extract<15:8>(v5528)
  t402 = extract<63:56>(v5572)
  t403 = extract<55:48>(v5572)
  t404 = extract<47:40>(v5572)
  t405 = extract<39:32>(v5572)
  t406 = extract<31:0>(v6144)
  t407 = (v6177 & 0xfffffff)
  t408 = (v6154 & 0xfffffff)
  t409 = extract<31:0>(v6212)
  t410 = (v6219 & 0xfffffff)
  t411 = -(v6188)
  t412 = (v6230 & 0xfffffff)
  t413 = -(extract<31:0>(v6273))
  t414 = (0xfffffff & v6301)
  t415 = (v6310 - v6285)
  t416 = extract<63:56>(v6408)
  t417 = extract<55:48>(v6408)
  t418 = extract<47:40>(v6408)
  t419 = extract<39:32>(v6408)
  t420 = extract<31:24>(v6408)
  t421 = extract<23:16>(v6408)
  t422 = extract<15:8>(v6408)
  t423 = extract<63:56>(v5813)
  t424 = extract<55:48>(v5813)
  t425 = extract<47:40>(v5813)
  t426 = extract<39:32>(v5813)
  t427 = extract<31:24>(v5813)
  t428 = extract<23:16>(v5813)
  t429 = extract<15:8>(v5813)
  t430 = extract<63:56>(v6017)
  t431 = extract<55:48>(v6017)
  t432 = extract<47:40>(v6017)
  t433 = extract<39:32>(v6017)
  t434 = extract<31:24>(v6017)
  t435 = extract<23:16>(v6017)
  t436 = extract<15:8>(v6017)
  t437 = extract<63:56>(v6167)
  t438 = extract<55:48>(v6167)
  t439 = extract<47:40>(v6167)
  t440 = extract<39:32>(v6167)
  t441 = extract<31:24>(v6167)
  t442 = extract<23:16>(v6167)
  t443 = extract<15:8>(v6167)
  t444 = (v6233 + extract<31:0>(v6273))
  t445 = -(v6456)
  t446 = (v6465 & 0xfffffff)
  t447 = (extract<7:0>(v6334) - ((((((~(v6267) & ~(v6271)) == 1) ? 0x1 : 0x0) & ((v6479 == 1) ? 0x1 : 0x0)) | (((~(v6400) & ~(v6404)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v6334)))
  t448 = zext<?>(v6540)
  t449 = extract<63:56>(v6757)
  t450 = extract<55:48>(v6757)
  t451 = extract<47:40>(v6757)
  t452 = extract<39:32>(v6757)
  t453 = extract<31:24>(v6757)
  t454 = extract<23:16>(v6757)
  t455 = extract<15:8>(v6757)
  t456 = extract<63:56>(v6830)
  t457 = extract<55:48>(v6830)
  t458 = extract<47:40>(v6830)
  t459 = extract<39:32>(v6830)
  t460 = extract<31:24>(v6830)
  t461 = extract<23:16>(v6830)
  t462 = extract<15:8>(v6830)
  t463 = extract<63:56>(v7000)
  t464 = extract<55:48>(v7000)
  t465 = extract<47:40>(v7000)
  t466 = extract<39:32>(v7000)
  t467 = extract<31:24>(v7000)
  t468 = extract<23:16>(v7000)
  t469 = extract<15:8>(v7000)
  t470 = extract<63:56>(v7179)
  t471 = extract<55:48>(v7179)
  t472 = extract<47:40>(v7179)
  t473 = extract<39:32>(v7179)
  t474 = extract<31:24>(v7179)
  t475 = extract<23:16>(v7179)
  t476 = extract<15:8>(v7179)
  t477 = extract<63:56>(v7216)
  t478 = extract<55:48>(v7216)
  t479 = extract<47:40>(v7216)
  t480 = extract<39:32>(v7216)
  t481 = extract<31:24>(v7216)
  t482 = extract<23:16>(v7216)
  t483 = extract<15:8>(v7216)
  t484 = extract<63:56>(v7268)
  t485 = extract<55:48>(v7268)
  t486 = extract<47:40>(v7268)
  t487 = extract<39:32>(v7268)
  t488 = extract<31:24>(v7268)
  t489 = extract<23:16>(v7268)
  t490 = extract<15:8>(v7268)
  t491 = extract<63:56>(v7455)
  t492 = extract<55:48>(v7455)
  t493 = extract<47:40>(v7455)
  t494 = extract<39:32>(v7455)
  t495 = extract<31:24>(v7455)
  t496 = extract<23:16>(v7455)
  t497 = extract<15:8>(v7455)
  t498 = extract<63:56>(v7673)
  t499 = extract<55:48>(v7673)
  t500 = extract<47:40>(v7673)
  t501 = extract<39:32>(v7673)
  t502 = extract<31:24>(v7673)
  t503 = extract<23:16>(v7673)
  t504 = extract<15:8>(v7673)
  t505 = extract<63:56>(v7681)
  t506 = extract<55:48>(v7681)
  t507 = extract<47:40>(v7681)
  t508 = extract<39:32>(v7681)
  t509 = extract<31:24>(v7681)
  t510 = extract<23:16>(v7681)
  t511 = extract<15:8>(v7681)
  t512 = extract<63:56>(v7713)
  t513 = extract<55:48>(v7713)
  t514 = extract<47:40>(v7713)
  t515 = extract<39:32>(v7713)
  t516 = extract<31:24>(v7713)
  t517 = extract<23:16>(v7713)
  t518 = extract<15:8>(v7713)
  t519 = extract<63:56>(v7711)
  t520 = extract<55:48>(v7711)
  t521 = extract<47:40>(v7711)
  t522 = extract<39:32>(v7711)
  t523 = extract<31:24>(v7711)
  t524 = extract<23:16>(v7711)
  t525 = extract<15:8>(v7711)
  t526 = extract<7:0>(v7859)
  t527 = (0x2 * extract<7:0>(v7859))
  t528 = (0x3 * extract<7:0>(v7859))
  t529 = (0x4 * extract<7:0>(v7859))
  t530 = (0x5 * extract<7:0>(v7859))
  t531 = (0x6 * extract<7:0>(v7859))
  t532 = (0x7 * extract<7:0>(v7859))
  t533 = (0x8 * extract<7:0>(v7859))
  t534 = (0x9 * extract<7:0>(v7859))
  t535 = (0xa * extract<7:0>(v7859))
  t536 = (0xb * extract<7:0>(v7859))
  t537 = (0xc * extract<7:0>(v7859))
  t538 = (0xd * extract<7:0>(v7859))
  t539 = (0xe * extract<7:0>(v7859))
  t540 = (0xf * extract<7:0>(v7859))
  t541 = (0x10 * extract<7:0>(v7859))
  t542 = (0x11 * extract<7:0>(v7859))
  t543 = (0x12 * extract<7:0>(v7859))
  t544 = (0x13 * extract<7:0>(v7859))
  t545 = (0x14 * extract<7:0>(v7859))
  t546 = (0x15 * extract<7:0>(v7859))
  t547 = (0x16 * extract<7:0>(v7859))
  t548 = (0x17 * extract<7:0>(v7859))
  t549 = (0x18 * extract<7:0>(v7859))
  t550 = (0x19 * extract<7:0>(v7859))
  t551 = (0x1a * extract<7:0>(v7859))
  t552 = (0x1b * extract<7:0>(v7859))
  t553 = (0x1c * extract<7:0>(v7859))
  t554 = (0x1d * extract<7:0>(v7859))
  t555 = (0x1e * extract<7:0>(v7859))
  t556 = (0x1f * extract<7:0>(v7859))
  t557 = (0x20 * extract<7:0>(v7859))
  t558 = (0x21 * extract<7:0>(v7859))
  t559 = (0x22 * extract<7:0>(v7859))
  t560 = (0x23 * extract<7:0>(v7859))
  t561 = (0x24 * extract<7:0>(v7859))
  t562 = (0x25 * extract<7:0>(v7859))
  t563 = (0x26 * extract<7:0>(v7859))
  t564 = (0x27 * extract<7:0>(v7859))
  t565 = (0x28 * extract<7:0>(v7859))
  t566 = (0x29 * extract<7:0>(v7859))
  t567 = (0x2a * extract<7:0>(v7859))
  t568 = (0x2b * extract<7:0>(v7859))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14015042b: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140fd8b6b: mov rbp, rsp
    rbp = v2770;

    // 0x140fd8b75: mov rax, r12
    rax = v2673;

    // 0x140fd8b78: mov r11, qword ptr [r12 + 0xa8]
    r11 = v2315;

    // 0x140fd8b84: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x140fd8b93: mov rbx, qword ptr [r12 + 0x198]
    rbx = v2731;

    // 0x140fd8bcd: mov r8, r12
    r8 = v2851;

    // 0x140fd8bd0: xor r8, rdi
    r8 = v2853;

    // 0x140fd8bd7: mov rcx, r8
    rcx = v2864;

    // 0x140fd8bde: mov r9, r8
    r9 = v2864;

    // 0x140fd8bfc: mov rdi, r12
    rdi = v2851;

    // 0x140fd8bff: xor rdi, rsi
    rdi = v2912;

    // 0x140fd8c06: mov rcx, rdi
    rcx = v2923;

    // 0x140fd8c0d: mov r8, rdi
    r8 = v2923;

    // 0x140fd8c38: mov r8, r12
    r8 = v2851;

    // 0x140fd8c3b: xor r8, rsi
    r8 = v2979;

    // 0x140fd8c42: mov rcx, r8
    rcx = v2990;

    // 0x140fd8c49: mov r10, r8
    r10 = v2990;

    // 0x140fd8c6c: or rcx, rdi
    rcx = v2972;

    // 0x140fd8c81: mov r8, r12
    r8 = v2851;

    // 0x140fd8c84: xor r8, rdi
    r8 = v3073;

    // 0x140fd8c8b: mov rcx, r8
    rcx = v3084;

    // 0x140fd8c92: mov r10, r8
    r10 = v3084;

    // 0x140fd8cc8: imul rdx, rcx
    rdx = v2893;

    // 0x140fd8d07: mov rdi, rcx
    rdi = v3239;

    // 0x140fd8d15: add rsi, rdi
    rsi = v3261;

    // 0x140fd8d3f: sub r10, rdi
    r10 = v3307;

    // 0x140fd8d53: mov r10, rax
    r10 = v2792;

    // 0x140fd8d56: mov rdi, qword ptr [rax]
    rdi = v2710;

    // 0x140fd8d60: mov rax, qword ptr [rax + 8]
    rax = v2048;

    // 0x140fd8d6b: mov rdi, qword ptr [r10 + 0x30]
    rdi = v2050;

    // 0x140fd8d7e: mov rdi, qword ptr [r10 + 0x50]
    rdi = v2054;

    // 0x140fd8d86: mov rdi, qword ptr [r10 + 0xc0]
    rdi = v2390;

    // 0x140fd8d94: mov r8, qword ptr [r10 + 0xe8]
    r8 = v2051;

    // 0x140fd8da2: mov r8, qword ptr [r10 + 0xf8]
    r8 = v2053;

    // 0x140fd8db0: mov r14, qword ptr [r10 + 0x100]
    r14 = v2055;

    // 0x140fd8dbe: mov r8, qword ptr [r10 + 0x150]
    r8 = v2403;

    // 0x140fd8dcc: mov r8, qword ptr [r10 + 0x158]
    r8 = v2059;

    // 0x140fd8dd7: mov r8, qword ptr [r10 + 0x170]
    r8 = v2049;

    // 0x140fd8de9: mov r8, qword ptr [r10 + 0x120]
    r8 = v2057;

    // 0x140fd8e05: mov rsi, rdi
    rsi = v3404;

    // 0x140fd8e1b: mov r14, qword ptr [rbp - 0x10]
    r14 = v3155;

    // 0x140fd8e1f: imul rdi, r14
    rdi = v3559;

    // 0x140fd8e23: mov rdx, rcx
    rdx = v3239;

    // 0x140fd8e2c: mov r10, qword ptr [rbp - 8]
    r10 = v3224;

    // 0x140fd8e59: imul rsi, r14
    rsi = v3629;

    // 0x140fd8e6d: add rsi, rax
    rsi = v3665;

    // 0x140fd8e70: sub rcx, rax
    rcx = v3657;

    // 0x140fd8e9f: imul rdx, r14
    rdx = v3729;

    // 0x140fd8eeb: mov r15, qword ptr [rbp - 0x90]
    r15 = v2807;

    // 0x140fd8f00: add rdi, r14
    rdi = v3813;

    // 0x140fd8f0a: add rcx, rsi
    rcx = v3785;

    // 0x140fd8f0d: sub rdi, rsi
    rdi = v3855;

    // 0x140fd8f2a: mov rax, qword ptr [rbp - 0x98]
    rax = v3404;

    // 0x140fd8f59: sub r11, r14
    r11 = v3933;

    // 0x140fd8f69: add r14, rdi
    r14 = v3904;

    // 0x140fd8f81: add rdi, rsi
    rdi = v3973;

    // 0x140fd8fa3: xor r12, rsi
    r12 = v4028;

    // 0x140fd8faa: mov rcx, r12
    rcx = v4037;

    // 0x140fd8fb1: mov rdi, r12
    rdi = v4037;

    // 0x140fd8fc5: add rcx, qword ptr [rbp - 0xa8]
    rcx = t1;

    // 0x140fd8fcc: add rcx, rdx
    rcx = t2;

    // 0x140fd8fcf: mov r8, rcx
    r8 = v4076;

    // 0x140fd8ffa: mov r10, qword ptr [rbp - 0x48]
    r10 = v3469;

    // 0x140fd8ffe: mov rax, r10
    rax = v4127;

    // 0x140fd9001: xor rax, rdi
    rax = t3;

    // 0x140fd9004: imul rax, rdi
    rax = t4;

    // 0x140fd9008: mov rcx, rax
    rcx = v4138;

    // 0x140fd900b: shr rcx, 0x3c
    rcx = t5;

    // 0x140fd900f: mov rsi, rax
    rsi = v4138;

    // 0x140fd9012: shr rsi, 0x20
    rsi = t6;

    // 0x140fd9016: shr rsi, cl
    rsi = t7;

    // 0x140fd9019: xor rsi, rax
    rsi = t8;

    // 0x140fd9026: mov r11, r10
    r11 = v4127;

    // 0x140fd9029: xor r11, r9
    r11 = t9;

    // 0x140fd902c: imul r11, r9
    r11 = t10;

    // 0x140fd9030: mov rcx, r11
    rcx = v4185;

    // 0x140fd9033: shr rcx, 0x3c
    rcx = t11;

    // 0x140fd9037: mov rax, r11
    rax = v4185;

    // 0x140fd903a: shr rax, 0x20
    rax = t12;

    // 0x140fd903e: shr rax, cl
    rax = t13;

    // 0x140fd9041: imul rsi, rdi
    rsi = t14;

    // 0x140fd9045: xor rax, r11
    rax = t15;

    // 0x140fd9048: imul rax, r9
    rax = t16;

    // 0x140fd904c: xor rsi, rax
    rsi = t17;

    // 0x140fd9059: mov r9, r10
    r9 = v4127;

    // 0x140fd905c: xor r9, rdi
    r9 = t18;

    // 0x140fd905f: imul r9, rdi
    r9 = t19;

    // 0x140fd9063: mov rcx, r9
    rcx = v4247;

    // 0x140fd9066: shr rcx, 0x3c
    rcx = t20;

    // 0x140fd906a: mov r11, r9
    r11 = v4247;

    // 0x140fd906d: shr r11, 0x20
    r11 = t21;

    // 0x140fd9071: shr r11, cl
    r11 = t22;

    // 0x140fd907e: xor rcx, rsi
    rcx = t23;

    // 0x140fd9081: xor r11, r9
    r11 = t24;

    // 0x140fd9084: imul r11, rdi
    r11 = t25;

    // 0x140fd9088: xor r11, rax
    r11 = t26;

    // 0x140fd9095: xor rdi, r11
    rdi = t27;

    // 0x140fd909c: imul rdx, qword ptr [rbp - 0x10]
    rdx = v4117;

    // 0x140fd90a3: or rdi, rcx
    rdi = t28;

    // 0x140fd90a6: sete sil
    rsi = t29;

    // 0x140fd90b4: mov r9, r10
    r9 = v4127;

    // 0x140fd90b7: xor r9, rdi
    r9 = t30;

    // 0x140fd90ba: imul r9, rdi
    r9 = t31;

    // 0x140fd90be: mov rcx, r9
    rcx = v4359;

    // 0x140fd90c1: shr rcx, 0x3c
    rcx = t32;

    // 0x140fd90c5: mov r11, r9
    r11 = v4359;

    // 0x140fd90c8: shr r11, 0x20
    r11 = t33;

    // 0x140fd90cc: shr r11, cl
    r11 = t34;

    // 0x140fd90cf: xor r11, r9
    r11 = t35;

    // 0x140fd90d2: imul r11, rdi
    r11 = t36;

    // 0x140fd90d6: xor r11, rax
    r11 = t37;

    // 0x140fd90eb: sete cl
    rcx = t38;

    // 0x140fd90ee: and ecx, esi
    rcx = t39;

    // 0x140fd90f0: mov r8, rcx
    r8 = v4421;

    // 0x140fd9104: mov rdi, r10
    rdi = v4127;

    // 0x140fd9107: xor rdi, rsi
    rdi = t40;

    // 0x140fd910a: imul rdi, rsi
    rdi = t41;

    // 0x140fd910e: mov rcx, rdi
    rcx = v4452;

    // 0x140fd9111: shr rcx, 0x3c
    rcx = t42;

    // 0x140fd9115: mov r9, rdi
    r9 = v4452;

    // 0x140fd9118: shr r9, 0x20
    r9 = t43;

    // 0x140fd911c: shr r9, cl
    r9 = t44;

    // 0x140fd911f: xor r9, rdi
    r9 = t45;

    // 0x140fd9122: imul r9, rsi
    r9 = t46;

    // 0x140fd9126: xor r9, rax
    r9 = t47;

    // 0x140fd9129: sub r9, rdx
    r9 = t48;

    // 0x140fd9136: add rsi, r9
    rsi = t49;

    // 0x140fd9139: imul rsi, r8
    rsi = t50;

    // 0x140fd913d: add rsi, rdx
    rsi = t51;

    // 0x140fd914a: mov r9, r15
    r9 = v3821;

    // 0x140fd914d: xor r9, rdi
    r9 = v4529;

    // 0x140fd9154: mov rcx, r9
    rcx = v4540;

    // 0x140fd915b: mov rax, r9
    rax = v4540;

    // 0x140fd916f: mov r14, r15
    r14 = v3821;

    // 0x140fd9172: xor r14, r11
    r14 = v4569;

    // 0x140fd9179: mov rcx, r14
    rcx = v4580;

    // 0x140fd9180: mov rdx, r14
    rdx = v4580;

    // 0x140fd91b2: mov rdi, r15
    rdi = v3821;

    // 0x140fd91b5: xor rdi, rax
    rdi = v4647;

    // 0x140fd91bc: mov rcx, rdi
    rcx = v4658;

    // 0x140fd91c3: mov r11, rdi
    r11 = v4658;

    // 0x140fd91e4: mov rdi, qword ptr [rbp - 8]
    rdi = v3224;

    // 0x140fd91fa: sub r10, rsi
    r10 = t52;

    // 0x140fd9218: mov r11, r15
    r11 = v3821;

    // 0x140fd921b: xor r11, r9
    r11 = v4772;

    // 0x140fd9222: mov rcx, r11
    rcx = v4783;

    // 0x140fd9229: mov r14, r11
    r14 = v4783;

    // 0x140fd9254: mov rdi, r8
    rdi = v4854;

    // 0x140fd9261: mov r9, r15
    r9 = v3821;

    // 0x140fd9264: xor r9, r8
    r9 = v4858;

    // 0x140fd926b: mov rcx, r9
    rcx = v4869;

    // 0x140fd9272: mov r11, r9
    r11 = v4869;

    // 0x140fd9281: mov r12, rdi
    r12 = v4900;

    // 0x140fd9299: mov rax, r11
    rax = v4931;

    // 0x140fd929c: sub rax, rsi
    rax = t53;

    // 0x140fd929f: sub rax, r10
    rax = v4951;

    // 0x140fd92ac: mov r13, qword ptr [rbp - 0x70]
    r13 = v3391;

    // 0x140fd92b0: mov r11, r13
    r11 = v4969;

    // 0x140fd92b3: xor r11, r9
    r11 = t54;

    // 0x140fd92b6: imul r11, r9
    r11 = t55;

    // 0x140fd92ba: mov rcx, r11
    rcx = v4980;

    // 0x140fd92bd: shr rcx, 0x3c
    rcx = t56;

    // 0x140fd92c1: mov r8, r11
    r8 = v4980;

    // 0x140fd92c4: shr r8, 0x20
    r8 = t57;

    // 0x140fd92c8: shr r8, cl
    r8 = t58;

    // 0x140fd92d5: add rdi, rax
    rdi = t59;

    // 0x140fd92d8: xor r8, r11
    r8 = t60;

    // 0x140fd92db: imul r8, r9
    r8 = t61;

    // 0x140fd92e9: mov r11, r13
    r11 = v4969;

    // 0x140fd92ec: xor r11, r9
    r11 = t62;

    // 0x140fd92ef: imul r11, r9
    r11 = t63;

    // 0x140fd92f3: mov rcx, r11
    rcx = v5041;

    // 0x140fd92f6: shr rcx, 0x3c
    rcx = t64;

    // 0x140fd92fa: mov rax, r11
    rax = v5041;

    // 0x140fd92fd: shr rax, 0x20
    rax = t65;

    // 0x140fd9301: shr rax, cl
    rax = t66;

    // 0x140fd9304: xor rax, r11
    rax = t67;

    // 0x140fd9307: imul rax, r9
    rax = t68;

    // 0x140fd930b: xor r8, rax
    r8 = t69;

    // 0x140fd9318: mov r11, r13
    r11 = v4969;

    // 0x140fd931b: xor r11, r9
    r11 = t70;

    // 0x140fd931e: imul r11, r9
    r11 = t71;

    // 0x140fd9322: mov rcx, r11
    rcx = v5099;

    // 0x140fd9325: shr rcx, 0x3c
    rcx = t72;

    // 0x140fd9329: mov r15, r11
    r15 = v5099;

    // 0x140fd932c: shr r15, 0x20
    r15 = t73;

    // 0x140fd9330: shr r15, cl
    r15 = t74;

    // 0x140fd933d: xor rcx, r8
    rcx = t75;

    // 0x140fd9340: xor r15, r11
    r15 = t76;

    // 0x140fd9343: imul r15, r9
    r15 = t77;

    // 0x140fd9347: xor r15, rax
    r15 = t78;

    // 0x140fd9354: xor r14, r15
    r14 = t79;

    // 0x140fd9357: or r14, rcx
    r14 = t80;

    // 0x140fd9364: mov r9, r13
    r9 = v4969;

    // 0x140fd9367: xor r9, r8
    r9 = t81;

    // 0x140fd936a: imul r9, r8
    r9 = t82;

    // 0x140fd936e: mov rcx, r9
    rcx = v5182;

    // 0x140fd9371: shr rcx, 0x3c
    rcx = t83;

    // 0x140fd9375: mov r11, r9
    r11 = v5182;

    // 0x140fd9378: shr r11, 0x20
    r11 = t84;

    // 0x140fd937c: shr r11, cl
    r11 = t85;

    // 0x140fd937f: xor r11, r9
    r11 = t86;

    // 0x140fd9382: imul r11, r8
    r11 = t87;

    // 0x140fd9386: xor r11, rax
    r11 = t88;

    // 0x140fd9393: xor rcx, r11
    rcx = t89;

    // 0x140fd939d: mov rbx, qword ptr [rbp - 0x18]
    rbx = v3288;

    // 0x140fd93a8: lea r11, [r8 + rsi]
    r11 = v4521;

    // 0x140fd93b6: sub r9, r11
    r9 = t90;

    // 0x140fd93c7: or rcx, r14
    rcx = t91;

    // 0x140fd93ca: sete dl
    rdx = t92;

    // 0x140fd93d7: xor r13, r14
    r13 = t93;

    // 0x140fd93da: imul r13, r14
    r13 = t94;

    // 0x140fd93de: mov rcx, r13
    rcx = v5309;

    // 0x140fd93e1: shr rcx, 0x3c
    rcx = t95;

    // 0x140fd93e5: mov r12, r13
    r12 = v5309;

    // 0x140fd93e8: shr r12, 0x20
    r12 = t96;

    // 0x140fd93ec: shr r12, cl
    r12 = t97;

    // 0x140fd93ef: xor r12, r13
    r12 = t98;

    // 0x140fd93f2: imul r12, r14
    r12 = t99;

    // 0x140fd93f6: xor r12, rax
    r12 = t100;

    // 0x140fd93f9: sub r12, rsi
    r12 = t101;

    // 0x140fd93fc: sub r12, r10
    r12 = v5356;

    // 0x140fd93ff: sub r12, rdi
    r12 = v5364;

    // 0x140fd9402: sub r12, r9
    r12 = v5372;

    // 0x140fd940f: add rcx, r12
    rcx = t102;

    // 0x140fd9412: mov rax, rbx
    rax = v5244;

    // 0x140fd9417: mov rdi, qword ptr [rbp - 0x30]
    rdi = v3825;

    // 0x140fd9422: mov r10, rdx
    r10 = v5400;

    // 0x140fd9425: add r11, r9
    r11 = v5255;

    // 0x140fd9428: add r11, rcx
    r11 = v5422;

    // 0x140fd9435: sub rax, r11
    rax = t103;

    // 0x140fd9438: add rsi, qword ptr [rbp - 0xb0]
    rsi = t104;

    // 0x140fd943f: add rsi, r8
    rsi = v5448;

    // 0x140fd9442: add rsi, r9
    rsi = v5456;

    // 0x140fd9445: add rsi, rcx
    rsi = v5464;

    // 0x140fd9452: add rcx, rsi
    rcx = t105;

    // 0x140fd9455: mov rsi, rcx
    rsi = v5482;

    // 0x140fd9460: mov rbx, rcx
    rbx = v5492;

    // 0x140fd9463: mov r12, qword ptr [rbp - 0x50]
    r12 = v2820;

    // 0x140fd9470: mov rdx, qword ptr [rbp - 0x80]
    rdx = v3597;

    // 0x140fd9477: add rsi, rax
    rsi = v5490;

    // 0x140fd947e: mov r8, qword ptr [rbp - 0xc0]
    r8 = v3352;

    // 0x140fd9485: mov rcx, r8
    rcx = v5547;

    // 0x140fd9488: sub rcx, rdx
    rcx = v5549;

    // 0x140fd948b: mov rax, qword ptr [rbp - 0xc8]
    rax = v3133;

    // 0x140fd9492: or rax, qword ptr [rbp - 0x28]
    rax = v3053;

    // 0x140fd949e: or rax, qword ptr [rbp - 0x88]
    rax = v4421;

    // 0x140fd94a5: mov rsi, rax
    rsi = v5572;

    // 0x140fd94a8: mov r14, rax
    r14 = v5572;

    // 0x140fd94af: imul rsi, rcx
    rsi = t106;

    // 0x140fd94c0: add rdx, rsi
    rdx = v5594;

    // 0x140fd94c3: sub rdi, rdx
    rdi = t107;

    // 0x140fd94d0: add rax, rdi
    rax = t108;

    // 0x140fd94d3: mov r15, qword ptr [rbp - 0x58]
    r15 = v4746;

    // 0x140fd94db: add rsi, rax
    rsi = v5594;

    // 0x140fd94de: sub rcx, rsi
    rcx = t109;

    // 0x140fd94eb: imul rsi, r8
    rsi = t110;

    // 0x140fd94ef: mov rdi, rcx
    rdi = v5647;

    // 0x140fd94f2: mov r13, qword ptr [rbp - 0x60]
    r13 = v4900;

    // 0x140fd94fa: mov r8, qword ptr [rbp - 0xb8]
    r8 = v3378;

    // 0x140fd9501: sub r8, rdx
    r8 = t111;

    // 0x140fd9504: sub r8, rax
    r8 = v5671;

    // 0x140fd9507: sub r8, rdi
    r8 = v5679;

    // 0x140fd950a: mov r11, qword ptr [rbp - 8]
    r11 = v5267;

    // 0x140fd9512: sub rsi, rdx
    rsi = t112;

    // 0x140fd9515: sub rsi, rax
    rsi = v5701;

    // 0x140fd9518: sub rsi, rdi
    rsi = v5709;

    // 0x140fd951b: add rdi, r8
    rdi = v5697;

    // 0x140fd951e: sub rsi, r8
    rsi = v5717;

    // 0x140fd9521: add rax, rdx
    rax = v5607;

    // 0x140fd9524: sub rcx, rdi
    rcx = v5647;

    // 0x140fd9527: add rax, rdi
    rax = v5741;

    // 0x140fd952a: mov r9, r10
    r9 = v5420;

    // 0x140fd9535: sub rsi, rcx
    rsi = v5733;

    // 0x140fd9538: add rax, rcx
    rax = v5757;

    // 0x140fd9543: add rax, rsi
    rax = v5790;

    // 0x140fd9546: mov r8, qword ptr [rbp - 0xd0]
    r8 = v3456;

    // 0x140fd954d: mov rsi, qword ptr [rbp - 0x20]
    rsi = v3365;

    // 0x140fd9551: sub rsi, r8
    rsi = t113;

    // 0x140fd9554: mov rcx, r14
    rcx = v5581;

    // 0x140fd9557: imul rcx, rsi
    rcx = t114;

    // 0x140fd9568: add r8, rcx
    r8 = t115;

    // 0x140fd956b: sub rdx, r8
    rdx = t116;

    // 0x140fd9578: add r10, rdx
    r10 = t117;

    // 0x140fd957f: add rcx, r10
    rcx = v5835;

    // 0x140fd9582: mov rdx, rsi
    rdx = v5825;

    // 0x140fd9585: sub rdx, rcx
    rdx = t118;

    // 0x140fd9588: mov rcx, rdx
    rcx = v5888;

    // 0x140fd958b: mov rdi, rdx
    rdi = v5888;

    // 0x140fd959f: sub rdx, r8
    rdx = t119;

    // 0x140fd95a2: sub rdx, r10
    rdx = v5913;

    // 0x140fd95a5: sub rdx, rcx
    rdx = v5921;

    // 0x140fd95b2: add rsi, rdx
    rsi = t120;

    // 0x140fd95b5: add r10, r8
    r10 = v5848;

    // 0x140fd95b8: sub rdi, rcx
    rdi = v5898;

    // 0x140fd95bb: add r10, rcx
    r10 = v5947;

    // 0x140fd95c2: sub rdi, rsi
    rdi = v5955;

    // 0x140fd95c5: add r10, rsi
    r10 = v5963;

    // 0x140fd95c8: mov rcx, r9
    rcx = v5765;

    // 0x140fd95cb: or rcx, rbx
    rcx = v5498;

    // 0x140fd95d2: mov r9, rcx
    r9 = v5993;

    // 0x140fd95d9: add r10, rdi
    r10 = v5983;

    // 0x140fd95e9: mov rdi, qword ptr [rbp - 0x38]
    rdi = v2794;

    // 0x140fd95ed: mov rdx, qword ptr [rbp - 0x70]
    rdx = v3391;

    // 0x140fd95f1: sub rdx, rdi
    rdx = t121;

    // 0x140fd95f4: sub rdx, rcx
    rdx = t122;

    // 0x140fd95f7: mov r8, rdx
    r8 = v6046;

    // 0x140fd9604: add rdx, r8
    rdx = t123;

    // 0x140fd9614: or r8, qword ptr [rbp - 0xd8]
    r8 = v3194;

    // 0x140fd961b: or r8, r11
    r8 = v6079;

    // 0x140fd961e: or r8, r13
    r8 = v6086;

    // 0x140fd9621: or r8, r9
    r8 = v6093;

    // 0x140fd9624: imul r8, rdx
    r8 = v6058;

    // 0x140fd963c: mov r12, qword ptr [rbp - 0x80]
    r12 = v3597;

    // 0x140fd9643: mov rsi, qword ptr [rbp - 0x48]
    rsi = v3469;

    // 0x140fd9647: or ecx, esi
    rcx = t124;

    // 0x140fd9649: lea r13d, [r12 + rsi]
    r13 = t125;

    // 0x140fd964d: mov r11d, r13d
    r11 = t125;

    // 0x140fd9653: add r8, rdx
    r8 = t126;

    // 0x140fd965b: mov edx, esi
    rdx = t127;

    // 0x140fd965d: and edx, edi
    rdx = t128;

    // 0x140fd965f: and r11d, edi
    r11 = t129;

    // 0x140fd9665: mov r9, r12
    r9 = v6140;

    // 0x140fd966c: shr rsi, 0x1c
    rsi = t130;

    // 0x140fd9670: mov ebx, esi
    rbx = t131;

    // 0x140fd9672: and ebx, edi
    rbx = t132;

    // 0x140fd9674: lea r14d, [r9 + rsi]
    r14 = t133;

    // 0x140fd9678: or esi, r9d
    rsi = t134;

    // 0x140fd9688: seta dl
    rdx = t135;

    // 0x140fd968b: add r14d, ecx
    r14 = t133;

    // 0x140fd968e: mov r15d, r14d
    r15 = t133;

    // 0x140fd9691: and r15d, edi
    r15 = t136;

    // 0x140fd9697: sub r14d, edx
    r14 = t137;

    // 0x140fd969a: and edi, r14d
    rdi = t138;

    // 0x140fd969d: shl r14, 0x1c
    r14 = t139;

    // 0x140fd96a1: or r13, r14
    r13 = v6318;

    // 0x140fd96a4: mov r11, qword ptr [rbp - 0x48]
    r11 = v3469;

    // 0x140fd96a8: shr r11, 0x38
    r11 = t140;

    // 0x140fd96b3: or r14b, r11b
    r14 = t141;

    // 0x140fd96b9: seta bl
    rbx = t142;

    // 0x140fd96d2: mov r15, qword ptr [rbp - 0x78]
    r15 = v3337;

    // 0x140fd96d6: mov r9, qword ptr [rbp - 0x30]
    r9 = v5528;

    // 0x140fd96e9: seta al
    rax = t143;

    // 0x140fd96ec: add esi, edx
    rsi = t144;

    // 0x140fd96ee: neg esi
    rsi = t145;

    // 0x140fd96f6: sete bl
    rbx = t146;

    // 0x140fd96f9: mov rsi, r12
    rsi = v6341;

    // 0x140fd96fc: add sil, r11b
    rsi = t141;

    // 0x140fd96ff: add sil, cl
    rsi = t141;

    // 0x140fd9702: and dl, bl
    rdx = t147;

    // 0x140fd9704: or dl, al
    rdx = t148;

    // 0x140fd9706: add dl, r14b
    rdx = t149;

    // 0x140fd9709: sub sil, dl
    rsi = t150;

    // 0x140fd9716: and rdx, r13
    rdx = t151;

    // 0x140fd9719: movzx eax, sil
    rax = t152;

    // 0x140fd971d: shl rax, 0x38
    rax = t153;

    // 0x140fd9721: or rdx, rax
    rdx = t154;

    // 0x140fd972e: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v3417;

    // 0x140fd9735: imul rax, rcx
    rax = t155;

    // 0x140fd9739: sub rcx, rdx
    rcx = t156;

    // 0x140fd973c: mov rsi, rcx
    rsi = v6566;

    // 0x140fd973f: imul rsi, qword ptr [rbp - 0x28]
    rsi = t157;

    // 0x140fd9744: add rdx, rsi
    rdx = t158;

    // 0x140fd9751: mov rdi, qword ptr [rbp - 0x50]
    rdi = v2820;

    // 0x140fd9758: mov r8, r14
    r8 = v6592;

    // 0x140fd975b: sub r8, rdx
    r8 = t159;

    // 0x140fd9768: add r8, r9
    r8 = t160;

    // 0x140fd976b: mov r12, qword ptr [rbp - 0x58]
    r12 = v4746;

    // 0x140fd9773: add rsi, r8
    rsi = v6576;

    // 0x140fd9776: sub rcx, rsi
    rcx = t161;

    // 0x140fd9779: mov rsi, rcx
    rsi = v6633;

    // 0x140fd977c: mov rbx, qword ptr [rbp - 0x60]
    rbx = v4900;

    // 0x140fd9784: mov r11, qword ptr [rbp - 0x40]
    r11 = t162;

    // 0x140fd9788: sub r11, rdx
    r11 = t163;

    // 0x140fd978b: sub r11, r8
    r11 = v6651;

    // 0x140fd978e: sub r11, rsi
    r11 = v6659;

    // 0x140fd9791: mov r13, qword ptr [rbp - 8]
    r13 = v5267;

    // 0x140fd9799: lea r9, [rdx + r8]
    r9 = v6580;

    // 0x140fd97a1: add r9, r10
    r9 = v6681;

    // 0x140fd97a4: sub rcx, r10
    rcx = v6633;

    // 0x140fd97a7: sub rax, rdx
    rax = t164;

    // 0x140fd97aa: sub rax, r8
    rax = v6701;

    // 0x140fd97ad: sub rax, rsi
    rax = v6709;

    // 0x140fd97b0: sub rax, r11
    rax = v6717;

    // 0x140fd97b8: add r9, rcx
    r9 = v6685;

    // 0x140fd97bb: sub rax, rcx
    rax = v6725;

    // 0x140fd97c3: add rax, r9
    rax = v6737;

    // 0x140fd97cd: mov r8, r15
    r8 = v6406;

    // 0x140fd97d0: mov rax, r12
    rax = v6619;

    // 0x140fd97d3: mov r15, r12
    r15 = v6619;

    // 0x140fd97d6: or rax, r13
    rax = v6675;

    // 0x140fd97d9: or rax, rbx
    rax = v6643;

    // 0x140fd97dc: mov r12, rbx
    r12 = v6643;

    // 0x140fd97df: or rax, qword ptr [rbp - 0x20]
    rax = v5993;

    // 0x140fd97ed: mov rsi, qword ptr [rbp - 0x10]
    rsi = v3155;

    // 0x140fd97f1: imul rbx, rsi
    rbx = v6805;

    // 0x140fd97ff: imul r13, rsi
    r13 = v6813;

    // 0x140fd9803: mov r11, qword ptr [rbp - 0x88]
    r11 = v4421;

    // 0x140fd980a: or rsi, r11
    rsi = t165;

    // 0x140fd980d: mov rcx, rax
    rcx = v6798;

    // 0x140fd9810: or rcx, rsi
    rcx = v6821;

    // 0x140fd9821: imul rax, rcx
    rax = t166;

    // 0x140fd982f: add rcx, rax
    rcx = t167;

    // 0x140fd9847: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v3430;

    // 0x140fd984e: mov rcx, rdx
    rcx = v6896;

    // 0x140fd9851: and rcx, 0xffffffffffffff00
    rcx = t168;

    // 0x140fd985c: or r8, rcx
    r8 = t169;

    // 0x140fd9869: imul r10, r8
    r10 = t170;

    // 0x140fd9877: imul rax, r8
    rax = t171;

    // 0x140fd987b: add rdx, rax
    rdx = t172;

    // 0x140fd987e: imul rsi, rdx
    rsi = t173;

    // 0x140fd9882: add r14, rax
    r14 = t174;

    // 0x140fd9885: sub r14, rsi
    r14 = t175;

    // 0x140fd9892: add r14, rcx
    r14 = t176;

    // 0x140fd9895: mov r8, r15
    r8 = v6780;

    // 0x140fd989c: lea rdi, [rsi + r14]
    rdi = v6936;

    // 0x140fd98a0: add r10, rdi
    r10 = t177;

    // 0x140fd98a3: sub rdx, rdi
    rdx = t178;

    // 0x140fd98b3: imul rcx, r11
    rcx = t179;

    // 0x140fd98bb: sub r13, rcx
    r13 = t180;

    // 0x140fd98c8: add r15, r13
    r15 = t181;

    // 0x140fd98cf: sub r13, r15
    r13 = v7015;

    // 0x140fd98dc: add r11, r13
    r11 = t182;

    // 0x140fd98df: mov rdi, r12
    rdi = v6796;

    // 0x140fd98e6: sub r13, r11
    r13 = v7037;

    // 0x140fd98f3: add r9, r13
    r9 = t183;

    // 0x140fd98f6: mov rcx, qword ptr [rbp - 8]
    rcx = v5267;

    // 0x140fd98fe: sub r13, r9
    r13 = v7061;

    // 0x140fd990b: add r8, r13
    r8 = t184;

    // 0x140fd990e: mov r12, qword ptr [rbp - 0x68]
    r12 = v5420;

    // 0x140fd9916: or r12, rcx
    r12 = v7079;

    // 0x140fd9919: or r12, rdi
    r12 = v7055;

    // 0x140fd992a: imul r12, qword ptr [rbp - 0xa0]
    r12 = t185;

    // 0x140fd9932: sub rax, rsi
    rax = t186;

    // 0x140fd9935: add rax, r12
    rax = t187;

    // 0x140fd9938: sub rax, r14
    rax = v7141;

    // 0x140fd993b: add r10, rdx
    r10 = v6974;

    // 0x140fd993e: sub rax, rdx
    rax = v7149;

    // 0x140fd9941: mov rdx, qword ptr [rbp - 0x18]
    rdx = v5498;

    // 0x140fd9949: add rax, r10
    rax = v7157;

    // 0x140fd994c: mov r12, qword ptr [rbp - 0x78]
    r12 = v3337;

    // 0x140fd9962: imul rax, qword ptr [rbp - 0x40]
    rax = t188;

    // 0x140fd9971: add rcx, rax
    rcx = t189;

    // 0x140fd9974: imul rcx, qword ptr [rbp - 0xa8]
    rcx = t190;

    // 0x140fd998e: mov rsi, qword ptr [rbp - 0x50]
    rsi = v2820;

    // 0x140fd9995: mov r14, qword ptr [rbp - 0x48]
    r14 = v3469;

    // 0x140fd9999: sub rax, r14
    rax = t191;

    // 0x140fd99a6: add rcx, rax
    rcx = t192;

    // 0x140fd99ad: mov r10, rdx
    r10 = v7173;

    // 0x140fd99b0: add rcx, r14
    rcx = v7242;

    // 0x140fd99bb: mov rdx, qword ptr [rbp - 0x100]
    rdx = v3482;

    // 0x140fd99c2: mov rax, qword ptr [rbp - 0xf8]
    rax = v3697;

    // 0x140fd99c9: sub rdx, rax
    rdx = v7287;

    // 0x140fd99cc: mov rcx, qword ptr [rbp - 0x28]
    rcx = v5572;

    // 0x140fd99d0: imul rcx, rdx
    rcx = t193;

    // 0x140fd99d4: mov r14, qword ptr [rbp - 0x38]
    r14 = v6121;

    // 0x140fd99d8: sub r14, rax
    r14 = v7305;

    // 0x140fd99db: sub r14, rcx
    r14 = t194;

    // 0x140fd99e3: add rax, rcx
    rax = v7301;

    // 0x140fd99e6: add rcx, r14
    rcx = v7301;

    // 0x140fd99e9: sub rdx, rcx
    rdx = t195;

    // 0x140fd99ec: mov rcx, rsi
    rcx = v7233;

    // 0x140fd99f5: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v4076;

    // 0x140fd99fc: shr rsi, cl
    rsi = t196;

    // 0x140fd99ff: sub rsi, rax
    rsi = t197;

    // 0x140fd9a02: add rax, r14
    rax = v7327;

    // 0x140fd9a05: sub rsi, r14
    rsi = v7377;

    // 0x140fd9a08: mov rcx, rdx
    rcx = v7343;

    // 0x140fd9a0f: sub rsi, rcx
    rsi = v7393;

    // 0x140fd9a17: add rax, rcx
    rax = v7385;

    // 0x140fd9a1a: sub rdx, rcx
    rdx = v7343;

    // 0x140fd9a1d: add rax, rsi
    rax = v7419;

    // 0x140fd9a20: sub rdx, rsi
    rdx = v7427;

    // 0x140fd9a28: add rdx, rax
    rdx = v7435;

    // 0x140fd9a52: sub rcx, rax
    rcx = v7488;

    // 0x140fd9a55: add rax, qword ptr [rbp - 0xb0]
    rax = v3339;

    // 0x140fd9a6d: add rdx, rcx
    rdx = v7508;

    // 0x140fd9a78: sub r13, r8
    r13 = v7085;

    // 0x140fd9a85: add rax, r13
    rax = t198;

    // 0x140fd9a93: add rbx, qword ptr [rbp - 0x10]
    rbx = t199;

    // 0x140fd9a97: add rbx, r15
    rbx = v7569;

    // 0x140fd9a9a: add rbx, r11
    rbx = v7577;

    // 0x140fd9a9d: add rbx, r9
    rbx = v7585;

    // 0x140fd9aa0: add rbx, r8
    rbx = v7593;

    // 0x140fd9aa3: add rbx, rax
    rbx = v7601;

    // 0x140fd9ab0: add rax, rbx
    rax = t200;

    // 0x140fd9ab3: add rax, qword ptr [rbp - 0x30]
    rax = t201;

    // 0x140fd9abe: pop rbp
    rbp = v2057;

    // 0x14044f4d4: mov rsp, r12
    rsp = v7187;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5813;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6017;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v6167;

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
    r9 = v6757;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6864;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v7179;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7216;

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
    rdi = v7268;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7455;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v7667;

    // 0x14014ff7b: mov rax, rcx
    rax = v7661;

    // 0x14014ff88: mov r10, rsi
    r10 = v7795;

    // 0x14014ff8b: imul r10, r8
    r10 = t202;

    // 0x14014ff8f: mov rbx, r10
    rbx = v7803;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t203;

    // 0x14014ff96: mov rcx, r10
    rcx = v7803;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t204;

    // 0x14014ff9d: shr rbx, cl
    rbx = t205;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v7717;

    // 0x14014ffa3: xor rbx, r10
    rbx = t206;

    // 0x14014ffa6: imul rbx, r8
    rbx = t207;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t208;

    // 0x14014ffad: shl rax, 0x30
    rax = t209;

    // 0x14014ffb1: or rax, r9
    rax = t210;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t211;

    // 0x14014ffc9: neg rcx
    rcx = t212;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t213;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t214;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t215;

    // 0x14014fff8: imul rdx, rbx
    rdx = t216;

    // 0x140150003: sub r9, rdx
    r9 = t217;

    // 0x140150006: mov rdx, rax
    rdx = v7859;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t218;
    *(uint8_t*)0x7fff001fee4e = t219;
    *(uint8_t*)0x7fff001fee4d = t220;
    *(uint8_t*)0x7fff001fee4c = t221;
    *(uint8_t*)0x7fff001fee4b = t222;
    *(uint8_t*)0x7fff001fee4a = t223;
    *(uint8_t*)0x7fff001fee49 = t224;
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
    *(uint8_t*)0x7fff001fee77 = t225;
    *(uint8_t*)0x7fff001fee76 = t226;
    *(uint8_t*)0x7fff001fee75 = t227;
    *(uint8_t*)0x7fff001fee74 = t228;
    *(uint8_t*)0x7fff001fee73 = t229;
    *(uint8_t*)0x7fff001fee72 = t230;
    *(uint8_t*)0x7fff001fee71 = t231;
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
    *(uint8_t*)0x7fff001fee97 = t232;
    *(uint8_t*)0x7fff001fee96 = t233;
    *(uint8_t*)0x7fff001fee95 = t234;
    *(uint8_t*)0x7fff001fee94 = t235;
    *(uint8_t*)0x7fff001fee93 = t236;
    *(uint8_t*)0x7fff001fee92 = t237;
    *(uint8_t*)0x7fff001fee91 = t238;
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
    *(uint8_t*)0x7fff001feecf = t239;
    *(uint8_t*)0x7fff001feece = t240;
    *(uint8_t*)0x7fff001feecd = t241;
    *(uint8_t*)0x7fff001feecc = t242;
    *(uint8_t*)0x7fff001feecb = t243;
    *(uint8_t*)0x7fff001feeca = t244;
    *(uint8_t*)0x7fff001feec9 = t245;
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
    *(uint8_t*)0x7fff001fee27 = t246;
    *(uint8_t*)0x7fff001fee26 = t247;
    *(uint8_t*)0x7fff001fee25 = t248;
    *(uint8_t*)0x7fff001fee24 = t249;
    *(uint8_t*)0x7fff001fee23 = t250;
    *(uint8_t*)0x7fff001fee22 = t251;
    *(uint8_t*)0x7fff001fee21 = t252;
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
    *(uint8_t*)0x7fff001fef2f = t253;
    *(uint8_t*)0x7fff001fef2e = t254;
    *(uint8_t*)0x7fff001fef2d = t255;
    *(uint8_t*)0x7fff001fef2c = t256;
    *(uint8_t*)0x7fff001fef2b = t257;
    *(uint8_t*)0x7fff001fef2a = t258;
    *(uint8_t*)0x7fff001fef29 = t259;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t260;
    *(uint8_t*)0x7fff001fef3e = t261;
    *(uint8_t*)0x7fff001fef3d = t262;
    *(uint8_t*)0x7fff001fef3c = t263;
    *(uint8_t*)0x7fff001fef3b = t264;
    *(uint8_t*)0x7fff001fef3a = t265;
    *(uint8_t*)0x7fff001fef39 = t266;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t267;
    *(uint8_t*)0x7fff001fef46 = t268;
    *(uint8_t*)0x7fff001fef45 = t269;
    *(uint8_t*)0x7fff001fef44 = t270;
    *(uint8_t*)0x7fff001fef43 = t271;
    *(uint8_t*)0x7fff001fef42 = t272;
    *(uint8_t*)0x7fff001fef41 = t273;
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
    *(uint8_t*)0x7fff001fef67 = t274;
    *(uint8_t*)0x7fff001fef66 = t275;
    *(uint8_t*)0x7fff001fef65 = t276;
    *(uint8_t*)0x7fff001fef64 = t277;
    *(uint8_t*)0x7fff001fef63 = t278;
    *(uint8_t*)0x7fff001fef62 = t279;
    *(uint8_t*)0x7fff001fef61 = t280;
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
    *(uint8_t*)0x7fff001fef97 = t281;
    *(uint8_t*)0x7fff001fef96 = t282;
    *(uint8_t*)0x7fff001fef95 = t283;
    *(uint8_t*)0x7fff001fef94 = t284;
    *(uint8_t*)0x7fff001fef93 = t285;
    *(uint8_t*)0x7fff001fef92 = t286;
    *(uint8_t*)0x7fff001fef91 = t287;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t288;
    *(uint8_t*)0x7fff001fef9e = t289;
    *(uint8_t*)0x7fff001fef9d = t290;
    *(uint8_t*)0x7fff001fef9c = t291;
    *(uint8_t*)0x7fff001fef9b = t292;
    *(uint8_t*)0x7fff001fef9a = t293;
    *(uint8_t*)0x7fff001fef99 = t294;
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
    *(uint8_t*)0x7fff001fefb7 = t295;
    *(uint8_t*)0x7fff001fefb6 = t296;
    *(uint8_t*)0x7fff001fefb5 = t297;
    *(uint8_t*)0x7fff001fefb4 = t298;
    *(uint8_t*)0x7fff001fefb3 = t299;
    *(uint8_t*)0x7fff001fefb2 = t300;
    *(uint8_t*)0x7fff001fefb1 = t301;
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

    // 0x140466727: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14015043c: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14015044d: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140fd8b6a: push rbp
    *(uint8_t*)0x7fff001fee37 = t274;
    *(uint8_t*)0x7fff001fee36 = t275;
    *(uint8_t*)0x7fff001fee35 = t276;
    *(uint8_t*)0x7fff001fee34 = t277;
    *(uint8_t*)0x7fff001fee33 = t278;
    *(uint8_t*)0x7fff001fee32 = t279;
    *(uint8_t*)0x7fff001fee31 = t280;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140fd8b80: mov qword ptr [rbp - 0x38], r11
    *(uint64_t*)0x7fff001fedf8 = v2794;

    // 0x140fd8b8c: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v2807;

    // 0x140fd8c6f: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v3053;

    // 0x140fd8cb3: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v3133;

    // 0x140fd8cc4: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v3155;

    // 0x140fd8cd8: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xf054cd814cdec3f9;

    // 0x140fd8cdf: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v3194;

    // 0x140fd8cf2: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xf054cd814cdec3fa;

    // 0x140fd8cf9: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fee28 = v3224;

    // 0x140fd8d25: cmp rbx, r10
    *(bytes<0>*)<sym> = 0x9e0b9569681c6898;

    // 0x140fd8d59: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = 0x1a;
    *(uint8_t*)0x7fff001fed86 = 0x3f;
    *(uint8_t*)0x7fff001fed85 = 0x30;
    *(uint8_t*)0x7fff001fed84 = 0xdc;
    *(uint8_t*)0x7fff001fed83 = 0xf6;
    *(uint8_t*)0x7fff001fed82 = 0xeb;
    *(uint8_t*)0x7fff001fed81 = 0x95;
    *(uint64_t*)0x7fff001fed80 = v3339;

    // 0x140fd8d64: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t302;
    *(uint8_t*)0x7fff001fed76 = t303;
    *(uint8_t*)0x7fff001fed75 = t304;
    *(uint8_t*)0x7fff001fed74 = t305;
    *(uint8_t*)0x7fff001fed73 = t306;
    *(uint8_t*)0x7fff001fed72 = t307;
    *(uint8_t*)0x7fff001fed71 = t308;
    *(uint64_t*)0x7fff001fed70 = v3352;

    // 0x140fd8d6f: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = t309;
    *(uint8_t*)0x7fff001fee16 = t310;
    *(uint8_t*)0x7fff001fee15 = t311;
    *(uint8_t*)0x7fff001fee14 = t312;
    *(uint8_t*)0x7fff001fee13 = t313;
    *(uint8_t*)0x7fff001fee12 = t314;
    *(uint8_t*)0x7fff001fee11 = t315;
    *(uint64_t*)0x7fff001fee10 = v3365;

    // 0x140fd8d77: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x60;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x4;
    *(uint64_t*)0x7fff001fed78 = v3378;

    // 0x140fd8d82: mov qword ptr [rbp - 0x70], rdi
    *(uint8_t*)0x7fff001fedc7 = t316;
    *(uint8_t*)0x7fff001fedc6 = t317;
    *(uint8_t*)0x7fff001fedc5 = t318;
    *(uint8_t*)0x7fff001fedc4 = t319;
    *(uint8_t*)0x7fff001fedc3 = t320;
    *(uint8_t*)0x7fff001fedc2 = t321;
    *(uint8_t*)0x7fff001fedc1 = t322;
    *(uint64_t*)0x7fff001fedc0 = v3391;

    // 0x140fd8d8d: mov qword ptr [rbp - 0x98], rdi
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x1;
    *(uint8_t*)0x7fff001fed9b = 0x40;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x3d;
    *(uint64_t*)0x7fff001fed98 = v3404;

    // 0x140fd8d9b: mov qword ptr [rbp - 0xe8], r8
    *(uint8_t*)0x7fff001fed4f = t323;
    *(uint8_t*)0x7fff001fed4e = t324;
    *(uint8_t*)0x7fff001fed4d = t325;
    *(uint8_t*)0x7fff001fed4c = t326;
    *(uint8_t*)0x7fff001fed4b = t327;
    *(uint8_t*)0x7fff001fed4a = t328;
    *(uint8_t*)0x7fff001fed49 = t329;
    *(uint64_t*)0x7fff001fed48 = v3417;

    // 0x140fd8da9: mov qword ptr [rbp - 0xa0], r8
    *(uint8_t*)0x7fff001fed97 = t330;
    *(uint8_t*)0x7fff001fed96 = t331;
    *(uint8_t*)0x7fff001fed95 = t332;
    *(uint8_t*)0x7fff001fed94 = t333;
    *(uint8_t*)0x7fff001fed93 = t334;
    *(uint8_t*)0x7fff001fed92 = t335;
    *(uint8_t*)0x7fff001fed91 = t336;
    *(uint64_t*)0x7fff001fed90 = v3430;

    // 0x140fd8db7: mov qword ptr [rbp - 0xa8], r14
    *(uint8_t*)0x7fff001fed8f = t337;
    *(uint8_t*)0x7fff001fed8e = t338;
    *(uint8_t*)0x7fff001fed8d = t339;
    *(uint8_t*)0x7fff001fed8c = t340;
    *(uint8_t*)0x7fff001fed8b = t341;
    *(uint8_t*)0x7fff001fed8a = t342;
    *(uint8_t*)0x7fff001fed89 = t343;
    *(uint64_t*)0x7fff001fed88 = v3443;

    // 0x140fd8dc5: mov qword ptr [rbp - 0xd0], r8
    *(uint8_t*)0x7fff001fed67 = t344;
    *(uint8_t*)0x7fff001fed66 = t345;
    *(uint8_t*)0x7fff001fed65 = t346;
    *(uint8_t*)0x7fff001fed64 = t347;
    *(uint8_t*)0x7fff001fed63 = t348;
    *(uint8_t*)0x7fff001fed62 = t349;
    *(uint8_t*)0x7fff001fed61 = t350;
    *(uint64_t*)0x7fff001fed60 = v3456;

    // 0x140fd8dd3: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fedef = t351;
    *(uint8_t*)0x7fff001fedee = t352;
    *(uint8_t*)0x7fff001feded = t353;
    *(uint8_t*)0x7fff001fedec = t354;
    *(uint8_t*)0x7fff001fedeb = t355;
    *(uint8_t*)0x7fff001fedea = t356;
    *(uint8_t*)0x7fff001fede9 = t357;
    *(uint64_t*)0x7fff001fede8 = v3469;

    // 0x140fd8dde: mov qword ptr [rbp - 0x78], r10
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x7f;
    *(uint8_t*)0x7fff001fedbc = 0xff;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x1f;
    *(uint8_t*)0x7fff001fedb9 = 0xee;
    *(uint64_t*)0x7fff001fedb8 = v3337;

    // 0x140fd8de2: mov qword ptr [rbp - 0x100], r8
    *(uint8_t*)0x7fff001fed37 = t358;
    *(uint8_t*)0x7fff001fed36 = t359;
    *(uint8_t*)0x7fff001fed35 = t360;
    *(uint8_t*)0x7fff001fed34 = t361;
    *(uint8_t*)0x7fff001fed33 = t362;
    *(uint8_t*)0x7fff001fed32 = t363;
    *(uint8_t*)0x7fff001fed31 = t364;
    *(uint64_t*)0x7fff001fed30 = v3482;

    // 0x140fd8df0: mov qword ptr [rbp - 0x40], r8
    *(uint8_t*)0x7fff001fedf7 = t365;
    *(uint8_t*)0x7fff001fedf6 = t366;
    *(uint8_t*)0x7fff001fedf5 = t367;
    *(uint8_t*)0x7fff001fedf4 = t368;
    *(uint8_t*)0x7fff001fedf3 = t369;
    *(uint8_t*)0x7fff001fedf2 = t370;
    *(uint8_t*)0x7fff001fedf1 = t371;
    *(uint64_t*)0x7fff001fedf0 = v3506;

    // 0x140fd8df4: mov qword ptr [rdx + rsi], r14
    *(uint8_t*)0x7fff001ff037 = t337;
    *(uint8_t*)0x7fff001ff036 = t338;
    *(uint8_t*)0x7fff001ff035 = t339;
    *(uint8_t*)0x7fff001ff034 = t340;
    *(uint8_t*)0x7fff001ff033 = t341;
    *(uint8_t*)0x7fff001ff032 = t342;
    *(uint8_t*)0x7fff001ff031 = t343;
    *(uint64_t*)0x7fff001ff030 = v3443;

    // 0x140fd8e38: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v3597;

    // 0x140fd8e7b: mov qword ptr [rbp - 0xf8], r8
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v3697;

    // 0x140fd8ef8: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v3825;

    // 0x140fd8f79: mov qword ptr [rbp - 0x18], r13
    *(uint64_t*)0x7fff001fee18 = v3288;

    // 0x140fd8f88: mov qword ptr [rdx + rcx], rdi
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v3996;

    // 0x140fd8fd2: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t372;
    *(uint8_t*)0x7fff001fed46 = t373;
    *(uint8_t*)0x7fff001fed45 = t374;
    *(uint8_t*)0x7fff001fed44 = t375;
    *(uint8_t*)0x7fff001fed43 = t376;
    *(uint8_t*)0x7fff001fed42 = t377;
    *(uint8_t*)0x7fff001fed41 = t378;
    *(uint64_t*)0x7fff001fed40 = v4076;

    // 0x140fd9098: and qword ptr [rbp - 0x40], r8
    *(uint8_t*)0x7fff001fedf7 = t379;
    *(uint8_t*)0x7fff001fedf6 = t380;
    *(uint8_t*)0x7fff001fedf5 = t381;
    *(uint8_t*)0x7fff001fedf4 = t382;
    *(uint8_t*)0x7fff001fedf3 = t383;
    *(uint8_t*)0x7fff001fedf2 = t384;
    *(uint8_t*)0x7fff001fedf1 = t385;
    *(uint64_t*)0x7fff001fedf0 = t162;

    // 0x140fd90e3: cmp r11, rcx
    *(bytes<0>*)<sym> = t386;

    // 0x140fd90ee: and ecx, esi
    *(bytes<0>*)<sym> = t387;

    // 0x140fd90f3: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t388;
    *(uint8_t*)0x7fff001fedae = t389;
    *(uint8_t*)0x7fff001fedad = t390;
    *(uint8_t*)0x7fff001fedac = t391;
    *(uint8_t*)0x7fff001fedab = t392;
    *(uint8_t*)0x7fff001fedaa = t393;
    *(uint8_t*)0x7fff001feda9 = t394;
    *(uint64_t*)0x7fff001feda8 = v4421;

    // 0x140fd91ea: mov qword ptr [rbp - 0x50], rbx
    *(uint8_t*)0x7fff001fede7 = 0x4f;
    *(uint8_t*)0x7fff001fede6 = 0x4a;
    *(uint8_t*)0x7fff001fede5 = 0x55;
    *(uint8_t*)0x7fff001fede4 = 0xe3;
    *(uint8_t*)0x7fff001fede3 = 0xa8;
    *(uint8_t*)0x7fff001fede2 = 0xe7;
    *(uint8_t*)0x7fff001fede1 = 0x59;
    *(uint64_t*)0x7fff001fede0 = v2820;

    // 0x140fd9200: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v4746;

    // 0x140fd924d: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x31c1174b93b6deff;

    // 0x140fd9284: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v4900;

    // 0x140fd9292: mov qword ptr [rbp - 0xe0], r11
    *(uint8_t*)0x7fff001fed57 = 0x8d;
    *(uint8_t*)0x7fff001fed56 = 0xc5;
    *(uint8_t*)0x7fff001fed55 = 0x66;
    *(uint8_t*)0x7fff001fed54 = 0xc2;
    *(uint8_t*)0x7fff001fed53 = 0x8a;
    *(uint8_t*)0x7fff001fed52 = 0x3;
    *(uint8_t*)0x7fff001fed51 = 0xf6;
    *(uint64_t*)0x7fff001fed50 = v4931;

    // 0x140fd93bd: mov qword ptr [rbp - 8], rdx
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v5267;

    // 0x140fd947a: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = t395;
    *(uint8_t*)0x7fff001fee06 = t396;
    *(uint8_t*)0x7fff001fee05 = t397;
    *(uint8_t*)0x7fff001fee04 = t398;
    *(uint8_t*)0x7fff001fee03 = t399;
    *(uint8_t*)0x7fff001fee02 = t400;
    *(uint8_t*)0x7fff001fee01 = t401;
    *(uint64_t*)0x7fff001fee00 = v5528;

    // 0x140fd94ab: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t402;
    *(uint8_t*)0x7fff001fee0e = t403;
    *(uint8_t*)0x7fff001fee0d = t404;
    *(uint8_t*)0x7fff001fee0c = t405;
    *(uint8_t*)0x7fff001fee0b = t392;
    *(uint8_t*)0x7fff001fee0a = t393;
    *(uint8_t*)0x7fff001fee09 = t394;
    *(uint64_t*)0x7fff001fee08 = v5572;

    // 0x140fd952d: mov qword ptr [rbp - 0x68], r10
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v5420;

    // 0x140fd953f: mov qword ptr [rbp - 0x18], rbx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5498;

    // 0x140fd95d5: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5993;

    // 0x140fd9638: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = 0x1b;
    *(uint8_t*)0x7fff001fedfe = 0xdf;
    *(uint8_t*)0x7fff001fedfd = 0x2e;
    *(uint8_t*)0x7fff001fedfc = 0x89;
    *(uint8_t*)0x7fff001fedfb = 0xc7;
    *(uint8_t*)0x7fff001fedfa = 0xbf;
    *(uint8_t*)0x7fff001fedf9 = 0xf2;
    *(uint64_t*)0x7fff001fedf8 = v6121;

    // 0x140fd9647: or ecx, esi
    *(bytes<0>*)<sym> = t406;

    // 0x140fd9649: lea r13d, [r12 + rsi]
    *(bytes<0>*)<sym> = t406;

    // 0x140fd965b: mov edx, esi
    *(bytes<0>*)<sym> = t406;

    // 0x140fd965d: and edx, edi
    *(bytes<0>*)<sym> = t407;

    // 0x140fd965f: and r11d, edi
    *(bytes<0>*)<sym> = t408;

    // 0x140fd9670: mov ebx, esi
    *(bytes<0>*)<sym> = t409;

    // 0x140fd9672: and ebx, edi
    *(bytes<0>*)<sym> = t410;

    // 0x140fd9674: lea r14d, [r9 + rsi]
    *(bytes<0>*)<sym> = t409;

    // 0x140fd9678: or esi, r9d
    *(bytes<0>*)<sym> = t409;

    // 0x140fd967d: cmp edx, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140fd9685: cmp r13d, r11d
    *(bytes<0>*)<sym> = t411;

    // 0x140fd9691: and r15d, edi
    *(bytes<0>*)<sym> = t412;

    // 0x140fd9697: sub r14d, edx
    *(bytes<0>*)<sym> = t413;

    // 0x140fd969a: and edi, r14d
    *(bytes<0>*)<sym> = t414;

    // 0x140fd96b6: cmp ebx, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140fd96bf: test r9d, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140fd96cf: cmp edi, r15d
    *(bytes<0>*)<sym> = t415;

    // 0x140fd96da: mov qword ptr [r15], r9
    *(uint8_t*)0x7fff001fee47 = t416;
    *(uint8_t*)0x7fff001fee46 = t417;
    *(uint8_t*)0x7fff001fee45 = t418;
    *(uint8_t*)0x7fff001fee44 = t419;
    *(uint8_t*)0x7fff001fee43 = t420;
    *(uint8_t*)0x7fff001fee42 = t421;
    *(uint8_t*)0x7fff001fee41 = t422;
    *(uint64_t*)0x7fff001fee40 = v6408;

    // 0x140fd96dd: mov qword ptr [r15 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t423;
    *(uint8_t*)0x7fff001fee4e = t424;
    *(uint8_t*)0x7fff001fee4d = t425;
    *(uint8_t*)0x7fff001fee4c = t426;
    *(uint8_t*)0x7fff001fee4b = t427;
    *(uint8_t*)0x7fff001fee4a = t428;
    *(uint8_t*)0x7fff001fee49 = t429;
    *(uint64_t*)0x7fff001fee48 = v5813;

    // 0x140fd96e1: mov qword ptr [r15 + 0x30], r10
    *(uint8_t*)0x7fff001fee77 = t430;
    *(uint8_t*)0x7fff001fee76 = t431;
    *(uint8_t*)0x7fff001fee75 = t432;
    *(uint8_t*)0x7fff001fee74 = t433;
    *(uint8_t*)0x7fff001fee73 = t434;
    *(uint8_t*)0x7fff001fee72 = t435;
    *(uint8_t*)0x7fff001fee71 = t436;
    *(uint64_t*)0x7fff001fee70 = v6017;

    // 0x140fd96e5: mov qword ptr [r15 + 0x50], r8
    *(uint8_t*)0x7fff001fee97 = t437;
    *(uint8_t*)0x7fff001fee96 = t438;
    *(uint8_t*)0x7fff001fee95 = t439;
    *(uint8_t*)0x7fff001fee94 = t440;
    *(uint8_t*)0x7fff001fee93 = t441;
    *(uint8_t*)0x7fff001fee92 = t442;
    *(uint8_t*)0x7fff001fee91 = t443;
    *(uint64_t*)0x7fff001fee90 = v6167;

    // 0x140fd96ec: add esi, edx
    *(bytes<0>*)<sym> = t444;

    // 0x140fd96ee: neg esi
    *(bytes<0>*)<sym> = t445;

    // 0x140fd96f0: test esi, 0xfffffff
    *(bytes<0>*)<sym> = t446;

    // 0x140fd9719: movzx eax, sil
    *(bytes<0>*)<sym> = t447;
    *(bytes<0>*)<sym> = t448;

    // 0x140fd97c6: mov qword ptr [r15 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t449;
    *(uint8_t*)0x7fff001fef2e = t450;
    *(uint8_t*)0x7fff001fef2d = t451;
    *(uint8_t*)0x7fff001fef2c = t452;
    *(uint8_t*)0x7fff001fef2b = t453;
    *(uint8_t*)0x7fff001fef2a = t454;
    *(uint8_t*)0x7fff001fef29 = t455;
    *(uint64_t*)0x7fff001fef28 = v6757;

    // 0x140fd9813: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t456;
    *(uint8_t*)0x7fff001fedf6 = t457;
    *(uint8_t*)0x7fff001fedf5 = t458;
    *(uint8_t*)0x7fff001fedf4 = t459;
    *(uint8_t*)0x7fff001fedf3 = t460;
    *(uint8_t*)0x7fff001fedf2 = t461;
    *(uint8_t*)0x7fff001fedf1 = t462;
    *(uint64_t*)0x7fff001fedf0 = v6830;

    // 0x140fd983a: mov qword ptr [r8 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v6864;

    // 0x140fd98b7: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t463;
    *(uint8_t*)0x7fff001fee26 = t464;
    *(uint8_t*)0x7fff001fee25 = t465;
    *(uint8_t*)0x7fff001fee24 = t466;
    *(uint8_t*)0x7fff001fee23 = t467;
    *(uint8_t*)0x7fff001fee22 = t468;
    *(uint8_t*)0x7fff001fee21 = t469;
    *(uint64_t*)0x7fff001fee20 = v7000;

    // 0x140fd9950: mov qword ptr [r12 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = t470;
    *(uint8_t*)0x7fff001fef3e = t471;
    *(uint8_t*)0x7fff001fef3d = t472;
    *(uint8_t*)0x7fff001fef3c = t473;
    *(uint8_t*)0x7fff001fef3b = t474;
    *(uint8_t*)0x7fff001fef3a = t475;
    *(uint8_t*)0x7fff001fef39 = t476;
    *(uint64_t*)0x7fff001fef38 = v7179;

    // 0x140fd997c: mov qword ptr [r12 + 0x100], rcx
    *(uint8_t*)0x7fff001fef47 = t477;
    *(uint8_t*)0x7fff001fef46 = t478;
    *(uint8_t*)0x7fff001fef45 = t479;
    *(uint8_t*)0x7fff001fef44 = t480;
    *(uint8_t*)0x7fff001fef43 = t481;
    *(uint8_t*)0x7fff001fef42 = t482;
    *(uint8_t*)0x7fff001fef41 = t483;
    *(uint64_t*)0x7fff001fef40 = v7216;

    // 0x140fd99b3: mov qword ptr [r12 + 0x158], rcx
    *(uint8_t*)0x7fff001fef9f = t484;
    *(uint8_t*)0x7fff001fef9e = t485;
    *(uint8_t*)0x7fff001fef9d = t486;
    *(uint8_t*)0x7fff001fef9c = t487;
    *(uint8_t*)0x7fff001fef9b = t488;
    *(uint8_t*)0x7fff001fef9a = t489;
    *(uint8_t*)0x7fff001fef99 = t490;
    *(uint64_t*)0x7fff001fef98 = v7268;

    // 0x140fd9a2b: mov qword ptr [r12 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t491;
    *(uint8_t*)0x7fff001fefb6 = t492;
    *(uint8_t*)0x7fff001fefb5 = t493;
    *(uint8_t*)0x7fff001fefb4 = t494;
    *(uint8_t*)0x7fff001fefb3 = t495;
    *(uint8_t*)0x7fff001fefb2 = t496;
    *(uint8_t*)0x7fff001fefb1 = t497;
    *(uint64_t*)0x7fff001fefb0 = v7455;

    // 0x140fd9a70: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v7520;

    // 0x14044f4d7: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x44;
    *(uint8_t*)0x7fff001fee39 = 0xf4;
    *(uint64_t*)0x7fff001fee38 = 0x14044f4dc;

    // 0x14044f4e4: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x44;
    *(uint8_t*)0x7fff001feff9 = 0xf4;
    *(uint64_t*)0x7fff001feff8 = 0x14044f4e8;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t498;
    *(uint8_t*)0x7fff001feff6 = t499;
    *(uint8_t*)0x7fff001feff5 = t500;
    *(uint8_t*)0x7fff001feff4 = t501;
    *(uint8_t*)0x7fff001feff3 = t502;
    *(uint8_t*)0x7fff001feff2 = t503;
    *(uint8_t*)0x7fff001feff1 = t504;
    *(uint64_t*)0x7fff001feff0 = v7673;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t505;
    *(uint8_t*)0x7fff001fefee = t506;
    *(uint8_t*)0x7fff001fefed = t507;
    *(uint8_t*)0x7fff001fefec = t508;
    *(uint8_t*)0x7fff001fefeb = t509;
    *(uint8_t*)0x7fff001fefea = t510;
    *(uint8_t*)0x7fff001fefe9 = t511;
    *(uint64_t*)0x7fff001fefe8 = v7681;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t512;
    *(uint8_t*)0x7fff001fefe6 = t513;
    *(uint8_t*)0x7fff001fefe5 = t514;
    *(uint8_t*)0x7fff001fefe4 = t515;
    *(uint8_t*)0x7fff001fefe3 = t516;
    *(uint8_t*)0x7fff001fefe2 = t517;
    *(uint8_t*)0x7fff001fefe1 = t518;
    *(uint64_t*)0x7fff001fefe0 = v7713;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t519;
    *(uint8_t*)0x7fff001fefde = t520;
    *(uint8_t*)0x7fff001fefdd = t521;
    *(uint8_t*)0x7fff001fefdc = t522;
    *(uint8_t*)0x7fff001fefdb = t523;
    *(uint8_t*)0x7fff001fefda = t524;
    *(uint8_t*)0x7fff001fefd9 = t525;
    *(uint64_t*)0x7fff001fefd8 = v7711;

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
    *(uint8_t*)0x0 = t526;
    *(uint8_t*)0x0 = t526;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t527;
    *(uint8_t*)0x0 = t527;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t528;
    *(uint8_t*)0x0 = t528;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t529;
    *(uint8_t*)0x0 = t529;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t530;
    *(uint8_t*)0x0 = t530;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t531;
    *(uint8_t*)0x0 = t531;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t532;
    *(uint8_t*)0x0 = t532;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t533;
    *(uint8_t*)0x0 = t533;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t534;
    *(uint8_t*)0x0 = t534;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t535;
    *(uint8_t*)0x0 = t535;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t536;
    *(uint8_t*)0x0 = t536;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t537;
    *(uint8_t*)0x0 = t537;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t538;
    *(uint8_t*)0x0 = t538;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t539;
    *(uint8_t*)0x0 = t539;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t540;
    *(uint8_t*)0x0 = t540;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t541;
    *(uint8_t*)0x0 = t541;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t542;
    *(uint8_t*)0x0 = t542;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t543;
    *(uint8_t*)0x0 = t543;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t544;
    *(uint8_t*)0x0 = t544;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t545;
    *(uint8_t*)0x0 = t545;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t546;
    *(uint8_t*)0x0 = t546;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t547;
    *(uint8_t*)0x0 = t547;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t548;
    *(uint8_t*)0x0 = t548;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t549;
    *(uint8_t*)0x0 = t549;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t550;
    *(uint8_t*)0x0 = t550;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t551;
    *(uint8_t*)0x0 = t551;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t552;
    *(uint8_t*)0x0 = t552;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t553;
    *(uint8_t*)0x0 = t553;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t554;
    *(uint8_t*)0x0 = t554;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t555;
    *(uint8_t*)0x0 = t555;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t556;
    *(uint8_t*)0x0 = t556;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t557;
    *(uint8_t*)0x0 = t557;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t558;
    *(uint8_t*)0x0 = t558;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t559;
    *(uint8_t*)0x0 = t559;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t560;
    *(uint8_t*)0x0 = t560;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t561;
    *(uint8_t*)0x0 = t561;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t562;
    *(uint8_t*)0x0 = t562;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t563;
    *(uint8_t*)0x0 = t563;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t564;
    *(uint8_t*)0x0 = t564;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t565;
    *(uint8_t*)0x0 = t565;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t566;
    *(uint8_t*)0x0 = t566;

    // 0x17d7a31d5cd24664: add byte ptr [rax], al
    *(uint8_t*)0x0 = t567;
    *(uint8_t*)0x0 = t567;

    // 0x17d7a31d5cd24666: add byte ptr [rax], al
    *(uint8_t*)0x0 = t568;
    *(uint8_t*)0x0 = t568;
```
