# Devirtualized pseudocode — chain driver_1403fca08

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403fca08` |
| seed | `0xeede429f6c7add9f` |
| insns_emulated | `3449` |
| expected_insns | `849` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x6000000017d4` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 808 |
| raw mem_writes | 6135 |
| stmts after lifting | 1949 |
| constant-only writes before fold | 998 |
| constant-only writes after fold  | 998 |
| byte-stores coalesced | 103 |
| stmts killed by DCE | 477 |
| CSE duplicate RHS avoided | 52 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.44 |

## Final register state (meta.final_regs)

```
   rax = 0x600000000400
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x6000000017d6
```

## CSE common sub-expressions

```
    t1 = (v3090 >> 0x21)
    t2 = (v3135 & v3092)
    t3 = (v3545 & v3620)
    t4 = (v3636 >> 0x23)
    t5 = (v3524 >> 0x22)
    t6 = zext<?>(v3739)
    t7 = (v3547 & v3620)
    t8 = (v3771 << 0x23)
    t9 = (v3779 | v3756)
   t10 = (v3786 - v3804)
   t11 = (v3861 ^ v3859)
   t12 = (v3863 * v3859)
   t13 = (v3874 >> 0x3c)
   t14 = (v3883 >> 0x20)
   t15 = (v3885 >> (zext<64>(extract<7:0>(v3876)) & 0x3f))
   t16 = (v3892 ^ v3870)
   t17 = (v3910 ^ v3908)
   t18 = (v3912 * v3908)
   t19 = (v3923 >> 0x3c)
   t20 = (v3932 >> 0x20)
   t21 = (v3934 >> (zext<64>(extract<7:0>(v3925)) & 0x3f))
   t22 = (v3906 * v3859)
   t23 = (v3941 ^ v3919)
   t24 = (v3952 * v3908)
   t25 = (v3959 ^ v3948)
   t26 = (v3972 ^ v3963)
   t27 = concat(0x0, ((v3986 == 0) ? 0x1 : 0x0))
   t28 = (v4003 ^ v4001)
   t29 = (v4005 * v4001)
   t30 = (v4016 >> 0x3c)
   t31 = (v4025 >> 0x20)
   t32 = (v4027 >> (zext<64>(extract<7:0>(v4018)) & 0x3f))
   t33 = (v4034 ^ v4012)
   t34 = (v4041 * v4001)
   t35 = (v4048 ^ v3970)
   t36 = (v4070 ^ v4052)
   t37 = concat(0x0, ((v4084 == 0) ? 0x1 : 0x0))
   t38 = (v4079 | v3981)
   t39 = concat(0x0, ((v4100 == 1) ? 0x1 : 0x0))
   t40 = (v4106 ^ v4104)
   t41 = (v4108 * v4104)
   t42 = (v4119 >> 0x3c)
   t43 = (v4128 >> 0x20)
   t44 = (v4130 >> (zext<64>(extract<7:0>(v4121)) & 0x3f))
   t45 = (v4137 ^ v4115)
   t46 = (v4144 * v4104)
   t47 = (v4151 ^ v3970)
   t48 = concat(0x0, ((v4177 == 0) ? 0x1 : 0x0))
   t49 = concat(0x0, ((v4177 == 1) ? 0x1 : 0x0))
   t50 = zext<?>(v4185)
   t51 = (v4208 ^ v4206)
   t52 = (v4212 * v4206)
   t53 = (v4223 >> 0x3c)
   t54 = (v4232 >> 0x20)
   t55 = (v4234 >> (zext<64>(extract<7:0>(v4225)) & 0x3f))
   t56 = (v4250 ^ v4248)
   t57 = (v4252 * v4248)
   t58 = (v4263 >> 0x3c)
   t59 = (v4272 >> 0x20)
   t60 = (v4274 >> (zext<64>(extract<7:0>(v4265)) & 0x3f))
   t61 = (v4241 ^ v4219)
   t62 = (v4288 * v4206)
   t63 = (v4281 ^ v4259)
   t64 = (v4299 * v4248)
   t65 = (v4295 ^ v4306)
   t66 = (v4317 ^ v4310)
   t67 = (v4339 ^ v4326)
   t68 = (v4341 * v4326)
   t69 = (v4352 >> 0x3c)
   t70 = (v4361 >> 0x20)
   t71 = (v4363 >> (zext<64>(extract<7:0>(v4354)) & 0x3f))
   t72 = (v4370 ^ v4348)
   t73 = (v4377 * v4326)
   t74 = (v4384 ^ v4306)
   t75 = (v4406 ^ v4388)
   t76 = (v4408 | v4319)
   t77 = concat(extract<63:8>(v4348), ((v4437 == 1) ? 0x1 : 0x0))
   t78 = (v4454 ^ v4452)
   t79 = (v4456 * v4452)
   t80 = (v4467 >> 0x3c)
   t81 = (v4476 >> 0x20)
   t82 = (v4478 >> (zext<64>(extract<7:0>(v4469)) & 0x3f))
   t83 = concat(extract<63:8>(v4348), 0x0)
   t84 = (v4485 ^ v4463)
   t85 = (v4499 * v4452)
   t86 = (v4506 ^ v4306)
   t87 = (v4517 ^ v4510)
   t88 = concat(0x0, ((v4531 == 1) ? 0x1 : 0x0))
   t89 = (v5201 | v4179)
   t90 = (v4086 | v5203)
   t91 = (v5326 * v5319)
   t92 = (v5332 + v5328)
   t93 = (v5342 * v5319)
   t94 = (v5348 + v5344)
   t95 = (v5334 * v2050)
   t96 = (v5350 * v2051)
   t97 = (v5390 * v5403)
   t98 = (v5405 + v2049)
   t99 = (v3857 ^ v5428)
  t100 = (v5430 * v5428)
  t101 = (v5441 >> 0x3c)
  t102 = (v5450 >> 0x20)
  t103 = (v5452 >> (zext<64>(extract<7:0>(v5443)) & 0x3f))
  t104 = (v5459 ^ v5437)
  t105 = (v5533 * v5535)
  t106 = (v5552 * v5535)
  t107 = (v5574 * v5535)
  t108 = (v5591 * v5535)
  t109 = (v5535 ^ v5597)
  t110 = (v5599 * v5597)
  t111 = (v5610 >> 0x3c)
  t112 = (v5619 >> 0x20)
  t113 = (v5621 >> (zext<64>(extract<7:0>(v5612)) & 0x3f))
  t114 = (v5524 * v5428)
  t115 = (v5635 ^ v3970)
  t116 = (v5628 ^ v5606)
  t117 = (v5657 * v5597)
  t118 = (v5664 ^ v4306)
  t119 = (v5675 + v5639)
  t120 = (v5677 * v5685)
  t121 = (v5691 - v5687)
  t122 = (v5713 - v5705)
  t123 = (v5723 + v5715)
  t124 = (v5747 * v5685)
  t125 = (v5772 * v5749)
  t126 = (v5774 - v5745)
  t127 = (v5875 - v5737)
  t128 = (v5889 - v5737)
  t129 = (v5947 + v5899)
  t130 = (v5989 - v5737)
  t131 = (v6015 - v5981)
  t132 = (v6017 + 0x6d67e)
  t133 = (v6045 + v6037)
  t134 = (v5981 + v5468)
  t135 = (v6063 + v6075)
  t136 = (v5685 * v6093)
  t137 = (v6099 * v6095)
  t138 = (v6105 * v6095)
  t139 = (v6101 - v6093)
  t140 = (v6119 + v6111)
  t141 = (v6129 + v6111)
  t142 = (v6111 + v3032)
  t143 = (v6107 + v6093)
  t144 = (v6264 * v5749)
  t145 = (v6266 + v3358)
  t146 = (v3786 + v5778)
  t147 = (v6351 * v6353)
  t148 = (v6355 + v5537)
  t149 = (v6353 * v6367)
  t150 = (v6373 + v6369)
  t151 = (v5593 + v6369)
  t152 = (v6429 * v6431)
  t153 = (v6448 | v4432)
  t154 = concat(extract<63:8>(v6496), ((v6455 == 0) ? 0x1 : 0x0))
  t155 = concat(extract<63:8>(v6496), (((v6455 == 0) ? 0x1 : 0x0) | 0x1))
  t156 = concat(extract<63:8>(v6496), ((((v6455 == 0) ? 0x1 : 0x0) | 0x1) & 0xe3))
  t157 = zext<?>(v6555)
  t158 = (v6567 * v6431)
  t159 = (v6574 * v6558)
  t160 = (v6578 + v6433)
  t161 = (v6558 * v5409)
  t162 = (v6601 + v6433)
  t163 = (v5668 - v6624)
  t164 = (v6634 + v6626)
  t165 = (v5868 - v6650)
  t166 = (v6660 + v6652)
  t167 = (v6676 - v6650)
  t168 = (v5968 - v6650)
  t169 = (v6724 + v6716)
  t170 = (v6734 + v5468)
  t171 = (v6768 + v6760)
  t172 = (v6803 * v6807)
  t173 = (v6813 + v6809)
  t174 = (v6827 + v6835)
  t175 = (v6837 + 0x56f51)
  t176 = (v6859 + v6851)
  t177 = (v6881 + v6873)
  t178 = (v6805 * v6895)
  t179 = (v6895 + v6901)
  t180 = (v6931 + v6929)
  t181 = (v6897 + v3338)
  t182 = (v7001 + v6993)
  t183 = (v7003 + v6085)
  t184 = extract<63:56>(v2048)
  t185 = extract<55:48>(v2048)
  t186 = extract<47:40>(v2048)
  t187 = extract<39:32>(v2048)
  t188 = extract<31:24>(v2048)
  t189 = extract<23:16>(v2048)
  t190 = extract<15:8>(v2048)
  t191 = extract<63:56>(v2050)
  t192 = extract<55:48>(v2050)
  t193 = extract<47:40>(v2050)
  t194 = extract<39:32>(v2050)
  t195 = extract<31:24>(v2050)
  t196 = extract<23:16>(v2050)
  t197 = extract<15:8>(v2050)
  t198 = extract<63:56>(v2054)
  t199 = extract<55:48>(v2054)
  t200 = extract<47:40>(v2054)
  t201 = extract<39:32>(v2054)
  t202 = extract<31:24>(v2054)
  t203 = extract<23:16>(v2054)
  t204 = extract<15:8>(v2054)
  t205 = extract<63:56>(v2058)
  t206 = extract<55:48>(v2058)
  t207 = extract<47:40>(v2058)
  t208 = extract<39:32>(v2058)
  t209 = extract<31:24>(v2058)
  t210 = extract<23:16>(v2058)
  t211 = extract<15:8>(v2058)
  t212 = extract<63:56>(v2056)
  t213 = extract<55:48>(v2056)
  t214 = extract<47:40>(v2056)
  t215 = extract<39:32>(v2056)
  t216 = extract<31:24>(v2056)
  t217 = extract<23:16>(v2056)
  t218 = extract<15:8>(v2056)
  t219 = extract<63:56>(v2051)
  t220 = extract<55:48>(v2051)
  t221 = extract<47:40>(v2051)
  t222 = extract<39:32>(v2051)
  t223 = extract<31:24>(v2051)
  t224 = extract<23:16>(v2051)
  t225 = extract<15:8>(v2051)
  t226 = extract<63:56>(v2053)
  t227 = extract<55:48>(v2053)
  t228 = extract<47:40>(v2053)
  t229 = extract<39:32>(v2053)
  t230 = extract<31:24>(v2053)
  t231 = extract<23:16>(v2053)
  t232 = extract<15:8>(v2053)
  t233 = extract<63:56>(v2055)
  t234 = extract<55:48>(v2055)
  t235 = extract<47:40>(v2055)
  t236 = extract<39:32>(v2055)
  t237 = extract<31:24>(v2055)
  t238 = extract<23:16>(v2055)
  t239 = extract<15:8>(v2055)
  t240 = extract<63:56>(v2057)
  t241 = extract<55:48>(v2057)
  t242 = extract<47:40>(v2057)
  t243 = extract<39:32>(v2057)
  t244 = extract<31:24>(v2057)
  t245 = extract<23:16>(v2057)
  t246 = extract<15:8>(v2057)
  t247 = extract<63:56>(v2403)
  t248 = extract<55:48>(v2403)
  t249 = extract<47:40>(v2403)
  t250 = extract<39:32>(v2403)
  t251 = extract<31:24>(v2403)
  t252 = extract<23:16>(v2403)
  t253 = extract<15:8>(v2403)
  t254 = extract<63:56>(v2059)
  t255 = extract<55:48>(v2059)
  t256 = extract<47:40>(v2059)
  t257 = extract<39:32>(v2059)
  t258 = extract<31:24>(v2059)
  t259 = extract<23:16>(v2059)
  t260 = extract<15:8>(v2059)
  t261 = extract<63:56>(v2049)
  t262 = extract<55:48>(v2049)
  t263 = extract<47:40>(v2049)
  t264 = extract<39:32>(v2049)
  t265 = extract<31:24>(v2049)
  t266 = extract<23:16>(v2049)
  t267 = extract<15:8>(v2049)
  t268 = extract<63:56>(v3032)
  t269 = extract<55:48>(v3032)
  t270 = extract<47:40>(v3032)
  t271 = extract<39:32>(v3032)
  t272 = extract<31:24>(v3032)
  t273 = extract<23:16>(v3032)
  t274 = extract<15:8>(v3032)
  t275 = (extract<31:0>(v3638) + zext<?>(v3733))
  t276 = extract<63:56>(v3786)
  t277 = extract<55:48>(v3786)
  t278 = extract<47:40>(v3786)
  t279 = extract<39:32>(v3786)
  t280 = extract<31:24>(v3786)
  t281 = extract<23:16>(v3786)
  t282 = extract<15:8>(v3786)
  t283 = extract<63:56>(v3970)
  t284 = extract<55:48>(v3970)
  t285 = extract<47:40>(v3970)
  t286 = extract<39:32>(v3970)
  t287 = extract<31:24>(v3970)
  t288 = extract<23:16>(v3970)
  t289 = extract<15:8>(v3970)
  t290 = (v4155 - v4162)
  t291 = (extract<31:0>(v4183) & extract<31:0>(v4102))
  t292 = extract<63:56>(v4186)
  t293 = extract<55:48>(v4186)
  t294 = extract<47:40>(v4186)
  t295 = extract<39:32>(v4186)
  t296 = extract<31:24>(v4185)
  t297 = extract<23:16>(v4185)
  t298 = extract<15:8>(v4185)
  t299 = extract<63:56>(v4210)
  t300 = extract<55:48>(v4210)
  t301 = extract<47:40>(v4210)
  t302 = extract<39:32>(v4210)
  t303 = extract<31:24>(v4210)
  t304 = extract<23:16>(v4210)
  t305 = extract<15:8>(v4210)
  t306 = extract<63:56>(v4306)
  t307 = extract<55:48>(v4306)
  t308 = extract<47:40>(v4306)
  t309 = extract<39:32>(v4306)
  t310 = extract<31:24>(v4306)
  t311 = extract<23:16>(v4306)
  t312 = extract<15:8>(v4306)
  t313 = extract<63:56>(v4432)
  t314 = extract<55:48>(v4432)
  t315 = extract<47:40>(v4432)
  t316 = extract<39:32>(v4432)
  t317 = extract<31:24>(v4432)
  t318 = extract<23:16>(v4432)
  t319 = extract<15:8>(v4432)
  t320 = extract<63:56>(v4526)
  t321 = extract<55:48>(v4526)
  t322 = extract<47:40>(v4526)
  t323 = extract<39:32>(v4526)
  t324 = extract<31:24>(v4526)
  t325 = extract<23:16>(v4526)
  t326 = extract<15:8>(v4526)
  t327 = extract<63:56>(v5360)
  t328 = extract<55:48>(v5360)
  t329 = extract<47:40>(v5360)
  t330 = extract<39:32>(v5360)
  t331 = extract<31:24>(v5360)
  t332 = extract<23:16>(v5360)
  t333 = extract<15:8>(v5360)
  t334 = extract<63:56>(v5375)
  t335 = extract<55:48>(v5375)
  t336 = extract<47:40>(v5375)
  t337 = extract<39:32>(v5375)
  t338 = extract<31:24>(v5375)
  t339 = extract<23:16>(v5375)
  t340 = extract<15:8>(v5375)
  t341 = extract<63:56>(v5390)
  t342 = extract<55:48>(v5390)
  t343 = extract<47:40>(v5390)
  t344 = extract<39:32>(v5390)
  t345 = extract<31:24>(v5390)
  t346 = extract<23:16>(v5390)
  t347 = extract<15:8>(v5390)
  t348 = extract<63:56>(v5409)
  t349 = extract<55:48>(v5409)
  t350 = extract<47:40>(v5409)
  t351 = extract<39:32>(v5409)
  t352 = extract<31:24>(v5409)
  t353 = extract<23:16>(v5409)
  t354 = extract<15:8>(v5409)
  t355 = extract<63:56>(v5481)
  t356 = extract<55:48>(v5481)
  t357 = extract<47:40>(v5481)
  t358 = extract<39:32>(v5481)
  t359 = extract<31:24>(v5481)
  t360 = extract<23:16>(v5481)
  t361 = extract<15:8>(v5481)
  t362 = extract<63:56>(v5494)
  t363 = extract<55:48>(v5494)
  t364 = extract<47:40>(v5494)
  t365 = extract<39:32>(v5494)
  t366 = extract<31:24>(v5494)
  t367 = extract<23:16>(v5494)
  t368 = extract<15:8>(v5494)
  t369 = extract<63:56>(v5537)
  t370 = extract<55:48>(v5537)
  t371 = extract<47:40>(v5537)
  t372 = extract<39:32>(v5537)
  t373 = extract<31:24>(v5537)
  t374 = extract<23:16>(v5537)
  t375 = extract<15:8>(v5537)
  t376 = extract<63:56>(v5559)
  t377 = extract<55:48>(v5559)
  t378 = extract<47:40>(v5559)
  t379 = extract<39:32>(v5559)
  t380 = extract<31:24>(v5559)
  t381 = extract<23:16>(v5559)
  t382 = extract<15:8>(v5559)
  t383 = extract<63:56>(v5576)
  t384 = extract<55:48>(v5576)
  t385 = extract<47:40>(v5576)
  t386 = extract<39:32>(v5576)
  t387 = extract<31:24>(v5576)
  t388 = extract<23:16>(v5576)
  t389 = extract<15:8>(v5576)
  t390 = extract<63:56>(v5639)
  t391 = extract<55:48>(v5639)
  t392 = extract<47:40>(v5639)
  t393 = extract<39:32>(v5639)
  t394 = extract<31:24>(v5639)
  t395 = extract<23:16>(v5639)
  t396 = extract<15:8>(v5639)
  t397 = extract<63:56>(v5749)
  t398 = extract<55:48>(v5749)
  t399 = extract<47:40>(v5749)
  t400 = extract<39:32>(v5749)
  t401 = extract<31:24>(v5749)
  t402 = extract<23:16>(v5749)
  t403 = extract<15:8>(v5749)
  t404 = extract<63:56>((v3786 + v5778))
  t405 = extract<55:48>((v3786 + v5778))
  t406 = extract<47:40>((v3786 + v5778))
  t407 = extract<39:32>((v3786 + v5778))
  t408 = extract<31:24>((v3786 + v5778))
  t409 = extract<23:16>((v3786 + v5778))
  t410 = extract<15:8>((v3786 + v5778))
  t411 = extract<63:56>(v6245)
  t412 = extract<55:48>(v6245)
  t413 = extract<47:40>(v6245)
  t414 = extract<39:32>(v6245)
  t415 = extract<31:24>(v6245)
  t416 = extract<23:16>(v6245)
  t417 = extract<15:8>(v6245)
  t418 = extract<63:56>(v6085)
  t419 = extract<55:48>(v6085)
  t420 = extract<47:40>(v6085)
  t421 = extract<39:32>(v6085)
  t422 = extract<31:24>(v6085)
  t423 = extract<23:16>(v6085)
  t424 = extract<15:8>(v6085)
  t425 = extract<63:56>(v6470)
  t426 = extract<55:48>(v6470)
  t427 = extract<47:40>(v6470)
  t428 = extract<39:32>(v6470)
  t429 = extract<31:24>(v6470)
  t430 = extract<23:16>(v6470)
  t431 = extract<15:8>(v6470)
  t432 = extract<63:56>(v6483)
  t433 = extract<55:48>(v6483)
  t434 = extract<47:40>(v6483)
  t435 = extract<39:32>(v6483)
  t436 = extract<31:24>(v6483)
  t437 = extract<23:16>(v6483)
  t438 = extract<15:8>(v6483)
  t439 = extract<63:56>(v6496)
  t440 = extract<55:48>(v6496)
  t441 = extract<47:40>(v6496)
  t442 = extract<39:32>(v6496)
  t443 = extract<31:24>(v6496)
  t444 = extract<23:16>(v6496)
  t445 = extract<15:8>(v6496)
  t446 = extract<63:56>(v6343)
  t447 = extract<55:48>(v6343)
  t448 = extract<47:40>(v6343)
  t449 = extract<39:32>(v6343)
  t450 = extract<31:24>(v6343)
  t451 = extract<23:16>(v6343)
  t452 = extract<15:8>(v6343)
  t453 = extract<63:56>(v6417)
  t454 = extract<55:48>(v6417)
  t455 = extract<47:40>(v6417)
  t456 = extract<39:32>(v6417)
  t457 = extract<31:24>(v6417)
  t458 = extract<23:16>(v6417)
  t459 = extract<15:8>(v6417)
  t460 = ((((v6455 == 0) ? 0x1 : 0x0) | 0x1) & 0xe3)
  t461 = zext<?>(v6554)
  t462 = extract<63:56>(v6582)
  t463 = extract<55:48>(v6582)
  t464 = extract<47:40>(v6582)
  t465 = extract<39:32>(v6582)
  t466 = extract<31:24>(v6582)
  t467 = extract<23:16>(v6582)
  t468 = extract<15:8>(v6582)
  t469 = extract<63:56>(v6605)
  t470 = extract<55:48>(v6605)
  t471 = extract<47:40>(v6605)
  t472 = extract<39:32>(v6605)
  t473 = extract<31:24>(v6605)
  t474 = extract<23:16>(v6605)
  t475 = extract<15:8>(v6605)
  t476 = extract<63:56>(v6784)
  t477 = extract<55:48>(v6784)
  t478 = extract<47:40>(v6784)
  t479 = extract<39:32>(v6784)
  t480 = extract<31:24>(v6784)
  t481 = extract<23:16>(v6784)
  t482 = extract<15:8>(v6784)
  t483 = (vip_ctx_200 + extract<7:0>(v7079))
  t484 = ((vip_ctx_200 + extract<7:0>(v7079)) + extract<7:0>(v7079))
  t485 = (((vip_ctx_200 + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079))
  t486 = ((((vip_ctx_200 + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079))
  t487 = (((((vip_ctx_200 + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079))
  t488 = ((((((vip_ctx_200 + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079))
  t489 = (((((((vip_ctx_200 + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079))
  t490 = ((((((((vip_ctx_200 + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079))
  t491 = (((((((((vip_ctx_200 + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079))
  t492 = ((((((((((vip_ctx_200 + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079))
  t493 = (((((((((((vip_ctx_200 + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079))
  t494 = ((((((((((((vip_ctx_200 + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079))
  t495 = (((((((((((((vip_ctx_200 + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079))
  t496 = ((((((((((((((vip_ctx_200 + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079))
  t497 = (((((((((((((((vip_ctx_200 + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079))
  t498 = ((((((((((((((((vip_ctx_200 + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079))
  t499 = (((((((((((((((((vip_ctx_200 + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079))
  t500 = ((((((((((((((((((vip_ctx_200 + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079))
  t501 = (((((((((((((((((((vip_ctx_200 + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079))
  t502 = ((((((((((((((((((((vip_ctx_200 + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079))
  t503 = (((((((((((((((((((((vip_ctx_200 + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079))
  t504 = ((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079))
  t505 = (((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079))
  t506 = ((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079))
  t507 = (((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079))
  t508 = ((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079))
  t509 = (((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079))
  t510 = ((((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079))
  t511 = (((((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079))
  t512 = ((((((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079))
  t513 = (((((((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079))
  t514 = ((((((((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079))
  t515 = (((((((((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079))
  t516 = ((((((((((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079))
  t517 = (((((((((((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079))
  t518 = ((((((((((((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079))
  t519 = (((((((((((((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079))
  t520 = ((((((((((((((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079))
  t521 = (((((((((((((((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079))
  t522 = ((((((((((((((((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079))
  t523 = (((((((((((((((((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079))
  t524 = ((((((((((((((((((((((((((((((((((((((((((vip_ctx_200 + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079)) + extract<7:0>(v7079))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140f65d46: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141afc3f2: mov rbp, rsp
    rbp = v2770;

    // 0x141afc401: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x141afc409: mov rbx, qword ptr [r12 + 0x198]
    rbx = v2731;

    // 0x141afc446: mov r8, qword ptr [r12 + 0xf0]
    r8 = v2406;

    // 0x141afc493: add r9, rcx
    r9 = v2800;

    // 0x141afc4c1: mov r11, rdi
    r11 = v2981;

    // 0x141afc4d2: sub rdi, rcx
    rdi = v2998;

    // 0x141afc4e5: mov rsi, qword ptr [r12 + 0x100]
    rsi = v2055;

    // 0x141afc4f4: add r9, rcx
    r9 = v3038;

    // 0x141afc4f7: add r9, rdx
    r9 = v3046;

    // 0x141afc508: mov r11, r8
    r11 = v2851;

    // 0x141afc50b: mov rax, r8
    rax = v2851;

    // 0x141afc516: mov rdx, rsi
    rdx = v3032;

    // 0x141afc519: mov r8, rsi
    r8 = v3032;

    // 0x141afc523: shr rdx, 0x21
    rdx = t1;

    // 0x141afc52b: add rdx, rax
    rdx = v3086;

    // 0x141afc52e: mov rsi, rdx
    rsi = v3116;

    // 0x141afc531: mov rdi, r10
    rdi = v2792;

    // 0x141afc541: mov rdx, r11
    rdx = v3075;

    // 0x141afc547: and rax, r8
    rax = t2;

    // 0x141afc54d: mov r8, rsi
    r8 = v3124;

    // 0x141afc558: add r8, rax
    r8 = v3153;

    // 0x141afc55d: mov r9, r8
    r9 = v3174;

    // 0x141afc563: add r9, r9
    r9 = v3192;

    // 0x141afc566: lea rax, [r8 + r10]
    rax = v2792;

    // 0x141afc571: mov rdx, rax
    rdx = v3207;

    // 0x141afc574: sub rax, r9
    rax = v3207;

    // 0x141afc57a: mov r9, r8
    r9 = v3174;

    // 0x141afc587: mov r9, r10
    r9 = v2792;

    // 0x141afc598: mov r9, r10
    r9 = v2792;

    // 0x141afc5ae: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x141afc5ed: mov r14, r11
    r14 = v3075;

    // 0x141afc5f3: mov rdx, r12
    rdx = v2673;

    // 0x141afc5fa: mov r12, r11
    r12 = v3075;

    // 0x141afc612: mov rbx, r10
    rbx = v3462;

    // 0x141afc620: add rbx, r13
    rbx = v3475;

    // 0x141afc62a: mov rdi, r15
    rdi = v3487;

    // 0x141afc631: add rdi, rbx
    rdi = v3479;

    // 0x141afc644: mov r8, qword ptr [rdx + 0x120]
    r8 = v2057;

    // 0x141afc64b: mov rsi, rdi
    rsi = v3500;

    // 0x141afc64e: lea rdx, [rdi + r8]
    rdx = v3524;

    // 0x141afc655: add rdi, rdi
    rdi = v3530;

    // 0x141afc658: mov r9, rdx
    r9 = v3528;

    // 0x141afc65b: sub rdx, rdi
    rdx = v3528;

    // 0x141afc696: and r9, r14
    r9 = t3;

    // 0x141afc699: mov r15, r8
    r15 = v3524;

    // 0x141afc69c: shr r15, 0x23
    r15 = t4;

    // 0x141afc6a0: mov r12, rcx
    r12 = v3517;

    // 0x141afc6c1: shr r8, 0x22
    r8 = t5;

    // 0x141afc6ce: adc r12d, r15d
    r12 = t6;

    // 0x141afc6d1: add r12d, ebx
    r12 = t6;

    // 0x141afc6d4: and rdx, r14
    rdx = t7;

    // 0x141afc6da: sbb r12d, ecx
    r12 = t6;

    // 0x141afc6dd: shl r12, 0x23
    r12 = t8;

    // 0x141afc6e1: or r12, rdx
    r12 = t9;

    // 0x141afc6eb: mov r13, qword ptr [rbp - 0x60]
    r13 = v3358;

    // 0x141afc6ef: sub r12, r13
    r12 = t10;

    // 0x141afc6f2: sub r12, rax
    r12 = v3806;

    // 0x141afc6f5: add rax, r13
    rax = v3804;

    // 0x141afc6f8: mov r14, qword ptr [rbp - 0x30]
    r14 = v2901;

    // 0x141afc700: add r12, rax
    r12 = v3822;

    // 0x141afc707: mov r10, qword ptr [rbp - 0x58]
    r10 = v2673;

    // 0x141afc70b: mov rbx, qword ptr [r10 + 0x88]
    rbx = v2058;

    // 0x141afc71c: mov rdx, rbx
    rdx = v3857;

    // 0x141afc71f: xor rdx, rax
    rdx = t11;

    // 0x141afc722: imul rdx, rax
    rdx = t12;

    // 0x141afc726: mov rcx, rdx
    rcx = v3870;

    // 0x141afc729: shr rcx, 0x3c
    rcx = t13;

    // 0x141afc72d: mov rsi, rdx
    rsi = v3870;

    // 0x141afc730: shr rsi, 0x20
    rsi = t14;

    // 0x141afc734: shr rsi, cl
    rsi = t15;

    // 0x141afc737: xor rsi, rdx
    rsi = t16;

    // 0x141afc73a: mov r8, rsi
    r8 = v3899;

    // 0x141afc747: mov rsi, rbx
    rsi = v3857;

    // 0x141afc74a: xor rsi, rdx
    rsi = t17;

    // 0x141afc74d: imul rsi, rdx
    rsi = t18;

    // 0x141afc751: mov rcx, rsi
    rcx = v3919;

    // 0x141afc754: shr rcx, 0x3c
    rcx = t19;

    // 0x141afc758: mov rdi, rsi
    rdi = v3919;

    // 0x141afc75b: shr rdi, 0x20
    rdi = t20;

    // 0x141afc75f: shr rdi, cl
    rdi = t21;

    // 0x141afc762: imul r8, rax
    r8 = t22;

    // 0x141afc766: xor rdi, rsi
    rdi = t23;

    // 0x141afc769: imul rdi, rdx
    rdi = t24;

    // 0x141afc76d: xor rdi, r8
    rdi = t25;

    // 0x141afc770: mov r9, r8
    r9 = v3948;

    // 0x141afc77f: xor rdx, rdi
    rdx = t26;

    // 0x141afc782: setne al
    rax = t27;

    // 0x141afc793: mov rdi, rbx
    rdi = v3857;

    // 0x141afc796: xor rdi, rsi
    rdi = t28;

    // 0x141afc799: imul rdi, rsi
    rdi = t29;

    // 0x141afc79d: mov rcx, rdi
    rcx = v4012;

    // 0x141afc7a0: shr rcx, 0x3c
    rcx = t30;

    // 0x141afc7a4: mov r8, rdi
    r8 = v4012;

    // 0x141afc7a7: shr r8, 0x20
    r8 = t31;

    // 0x141afc7ab: shr r8, cl
    r8 = t32;

    // 0x141afc7ae: xor r8, rdi
    r8 = t33;

    // 0x141afc7b1: imul r8, rsi
    r8 = t34;

    // 0x141afc7b5: xor r8, r9
    r8 = t35;

    // 0x141afc7c9: xor rcx, r8
    rcx = t36;

    // 0x141afc7cc: setne r12b
    r12 = t37;

    // 0x141afc7d2: or rcx, rdx
    rcx = t38;

    // 0x141afc7d5: sete dil
    rdi = t39;

    // 0x141afc7e3: mov rsi, rbx
    rsi = v3857;

    // 0x141afc7e6: xor rsi, rdx
    rsi = t40;

    // 0x141afc7e9: imul rsi, rdx
    rsi = t41;

    // 0x141afc7ed: mov rcx, rsi
    rcx = v4115;

    // 0x141afc7f0: shr rcx, 0x3c
    rcx = t42;

    // 0x141afc7f4: mov r8, rsi
    r8 = v4115;

    // 0x141afc7f7: shr r8, 0x20
    r8 = t43;

    // 0x141afc7fb: shr r8, cl
    r8 = t44;

    // 0x141afc7fe: xor r8, rsi
    r8 = t45;

    // 0x141afc801: imul r8, rdx
    r8 = t46;

    // 0x141afc805: xor r8, r9
    r8 = t47;

    // 0x141afc817: setne dl
    rdx = t48;

    // 0x141afc81f: sete cl
    rcx = t49;

    // 0x141afc822: and ecx, edi
    rcx = t50;

    // 0x141afc82b: mov rcx, qword ptr [r10 + 0xf8]
    rcx = v2053;

    // 0x141afc83c: mov r9, rcx
    r9 = v4204;

    // 0x141afc83f: mov rax, rcx
    rax = v4204;

    // 0x141afc842: xor r9, r8
    r9 = t51;

    // 0x141afc845: imul r9, r8
    r9 = t52;

    // 0x141afc849: mov rcx, r9
    rcx = v4219;

    // 0x141afc84c: shr rcx, 0x3c
    rcx = t53;

    // 0x141afc850: mov rdi, r9
    rdi = v4219;

    // 0x141afc853: shr rdi, 0x20
    rdi = t54;

    // 0x141afc857: shr rdi, cl
    rdi = t55;

    // 0x141afc864: mov r10, rax
    r10 = v4210;

    // 0x141afc867: xor r10, rsi
    r10 = t56;

    // 0x141afc86a: imul r10, rsi
    r10 = t57;

    // 0x141afc86e: mov rcx, r10
    rcx = v4259;

    // 0x141afc871: shr rcx, 0x3c
    rcx = t58;

    // 0x141afc875: mov r11, r10
    r11 = v4259;

    // 0x141afc878: shr r11, 0x20
    r11 = t59;

    // 0x141afc87c: shr r11, cl
    r11 = t60;

    // 0x141afc87f: xor rdi, r9
    rdi = t61;

    // 0x141afc882: imul rdi, r8
    rdi = t62;

    // 0x141afc886: xor r11, r10
    r11 = t63;

    // 0x141afc889: imul r11, rsi
    r11 = t64;

    // 0x141afc88d: xor rdi, r11
    rdi = t65;

    // 0x141afc89a: xor rsi, rdi
    rsi = t66;

    // 0x141afc8ae: mov r8, rax
    r8 = v4210;

    // 0x141afc8b1: xor r8, rdi
    r8 = t67;

    // 0x141afc8b4: imul r8, rdi
    r8 = t68;

    // 0x141afc8b8: mov rcx, r8
    rcx = v4348;

    // 0x141afc8bb: shr rcx, 0x3c
    rcx = t69;

    // 0x141afc8bf: mov r9, r8
    r9 = v4348;

    // 0x141afc8c2: shr r9, 0x20
    r9 = t70;

    // 0x141afc8c6: shr r9, cl
    r9 = t71;

    // 0x141afc8c9: xor r9, r8
    r9 = t72;

    // 0x141afc8cc: imul r9, rdi
    r9 = t73;

    // 0x141afc8d0: xor r9, r11
    r9 = t74;

    // 0x141afc8e4: xor rcx, r9
    rcx = t75;

    // 0x141afc8e7: mov r15, qword ptr [rbp - 0x10]
    r15 = v2838;

    // 0x141afc8ee: mov r13, qword ptr [rbp - 0x80]
    r13 = v2796;

    // 0x141afc8f9: or rcx, rsi
    rcx = t76;

    // 0x141afc903: sete r8b
    r8 = t77;

    // 0x141afc911: mov r9, rax
    r9 = v4210;

    // 0x141afc914: xor r9, rsi
    r9 = t78;

    // 0x141afc917: imul r9, rsi
    r9 = t79;

    // 0x141afc91b: mov rcx, r9
    rcx = v4463;

    // 0x141afc91e: shr rcx, 0x3c
    rcx = t80;

    // 0x141afc922: mov r10, r9
    r10 = v4463;

    // 0x141afc925: shr r10, 0x20
    r10 = t81;

    // 0x141afc929: shr r10, cl
    r10 = t82;

    // 0x141afc92c: and r8b, r15b
    r8 = t83;

    // 0x141afc92f: xor r10, r9
    r10 = t84;

    // 0x141afc932: imul r10, rsi
    r10 = t85;

    // 0x141afc936: xor r10, r11
    r10 = t86;

    // 0x141afc945: xor rsi, r10
    rsi = t87;

    // 0x141afc94f: sete cl
    rcx = t88;

    // 0x141afc952: mov rdi, rcx
    rdi = v4544;

    // 0x141afc95f: mov r10, qword ptr [rbp - 0x90]
    r10 = v3075;

    // 0x141afc966: mov r9, r10
    r9 = v4550;

    // 0x141afc969: xor r9, rsi
    r9 = v4548;

    // 0x141afc970: mov rcx, r9
    rcx = v4561;

    // 0x141afc977: mov rax, r9
    rax = v4561;

    // 0x141afc99c: mov r9, r10
    r9 = v4550;

    // 0x141afc99f: xor r9, r8
    r9 = v4621;

    // 0x141afc9a6: mov rcx, r9
    rcx = v4632;

    // 0x141afc9ad: mov rsi, r9
    rsi = v4632;

    // 0x141afc9cb: mov r9, r10
    r9 = v4550;

    // 0x141afc9ce: mov r11, r10
    r11 = v4550;

    // 0x141afc9d1: xor r9, r8
    r9 = v4679;

    // 0x141afc9d8: mov rcx, r9
    rcx = v4692;

    // 0x141afc9df: mov r10, r9
    r10 = v4692;

    // 0x141afca00: mov r15, rax
    r15 = v4617;

    // 0x141afca1a: mov rax, r14
    rax = v3830;

    // 0x141afca34: mov r10, r11
    r10 = v4683;

    // 0x141afca37: xor r10, r9
    r10 = v4797;

    // 0x141afca3e: mov rcx, r10
    rcx = v4808;

    // 0x141afca45: mov r11, r10
    r11 = v4808;

    // 0x141afca83: mov rax, qword ptr [rbp - 0x88]
    rax = v2792;

    // 0x141afca8a: mov r10, rax
    r10 = v4891;

    // 0x141afca94: mov rcx, r10
    rcx = v4902;

    // 0x141afca9b: mov r9, r10
    r9 = v4902;

    // 0x141afcaaf: mov r14, rax
    r14 = v4891;

    // 0x141afcab9: mov rcx, r14
    rcx = v4942;

    // 0x141afcac0: mov r15, r14
    r15 = v4942;

    // 0x141afcaf2: mov r10, rax
    r10 = v4891;

    // 0x141afcafc: mov rcx, r10
    rcx = v5020;

    // 0x141afcb03: mov r11, r10
    r11 = v5020;

    // 0x141afcb3c: mov rcx, rax
    rcx = v5096;

    // 0x141afcb43: mov r14, rax
    r14 = v5096;

    // 0x141afcb67: mov r10, qword ptr [rbp - 0x18]
    r10 = v2981;

    // 0x141afcb81: mov r9, r8
    r9 = v5181;

    // 0x141afcb88: mov rax, qword ptr [rbp - 0x28]
    rax = v3988;

    // 0x141afcb8c: or rax, rdx
    rax = t89;

    // 0x141afcb8f: or r12, rax
    r12 = t90;

    // 0x141afcb96: or rdi, rdx
    rdi = v5217;

    // 0x141afcb9d: mov r8, rdx
    r8 = v5217;

    // 0x141afcbab: or r12, rax
    r12 = v5210;

    // 0x141afcbae: mov r10, rax
    r10 = v5250;

    // 0x141afcbb5: or r12, rdi
    r12 = v5252;

    // 0x141afcbbf: or rax, r9
    rax = v5188;

    // 0x141afcbc9: mov rdi, qword ptr [rbp - 0x50]
    rdi = v4592;

    // 0x141afcbcd: or rax, rdi
    rax = v5310;

    // 0x141afcbd0: or rax, r12
    rax = v5272;

    // 0x141afcbdd: imul rcx, rax
    rcx = t91;

    // 0x141afcbeb: add rdx, rcx
    rdx = t92;

    // 0x141afcbf8: imul rcx, rax
    rcx = t93;

    // 0x141afcc06: add rsi, rcx
    rsi = t94;

    // 0x141afcc09: mov rax, qword ptr [rbp - 0x58]
    rax = v2673;

    // 0x141afcc0d: imul rdx, qword ptr [rax + 0x30]
    rdx = t95;

    // 0x141afcc19: imul rsi, qword ptr [rax + 0xe8]
    rsi = t96;

    // 0x141afcc28: mov rcx, qword ptr [rax + 0x150]
    rcx = v2403;

    // 0x141afcc3d: imul rcx, rdx
    rcx = t97;

    // 0x141afcc41: add rcx, qword ptr [rax + 0x170]
    rcx = t98;

    // 0x141afcc59: xor rbx, r9
    rbx = t99;

    // 0x141afcc5c: imul rbx, r9
    rbx = t100;

    // 0x141afcc60: mov rcx, rbx
    rcx = v5437;

    // 0x141afcc63: shr rcx, 0x3c
    rcx = t101;

    // 0x141afcc67: mov rsi, rbx
    rsi = v5437;

    // 0x141afcc6a: shr rsi, 0x20
    rsi = t102;

    // 0x141afcc6e: shr rsi, cl
    rsi = t103;

    // 0x141afcc71: mov rcx, rax
    rcx = v5358;

    // 0x141afcc74: mov rax, qword ptr [rax]
    rax = v2710;

    // 0x141afcc7b: mov rax, qword ptr [rcx + 8]
    rax = v2048;

    // 0x141afcc83: mov rax, qword ptr [rcx + 0x158]
    rax = v2059;

    // 0x141afcc9b: mov rcx, qword ptr [rbp - 0x48]
    rcx = v3054;

    // 0x141afcc9f: mov rdx, qword ptr [rbp - 0x38]
    rdx = v3836;

    // 0x141afcca7: xor rsi, rbx
    rsi = t104;

    // 0x141afccb8: mov rax, qword ptr [rbp - 0xf8]
    rax = v4210;

    // 0x141afccbf: imul rcx, rax
    rcx = t105;

    // 0x141afccc7: or r12, rdi
    r12 = v5272;

    // 0x141afccca: imul r12, rax
    r12 = t106;

    // 0x141afccdf: imul rcx, rax
    rcx = t107;

    // 0x141afccf4: imul r12, rax
    r12 = t108;

    // 0x141afcd02: xor rax, rdx
    rax = t109;

    // 0x141afcd05: imul rax, rdx
    rax = t110;

    // 0x141afcd09: mov rcx, rax
    rcx = v5606;

    // 0x141afcd0c: shr rcx, 0x3c
    rcx = t111;

    // 0x141afcd10: mov r15, rax
    r15 = v5606;

    // 0x141afcd13: shr r15, 0x20
    r15 = t112;

    // 0x141afcd17: shr r15, cl
    r15 = t113;

    // 0x141afcd1a: imul rsi, r9
    rsi = t114;

    // 0x141afcd1e: xor rsi, qword ptr [rbp - 0x40]
    rsi = t115;

    // 0x141afcd26: xor r15, rax
    r15 = t116;

    // 0x141afcd29: imul r15, rdx
    r15 = t117;

    // 0x141afcd2d: xor r15, qword ptr [rbp - 0x100]
    r15 = t118;

    // 0x141afcd3e: add rax, rsi
    rax = t119;

    // 0x141afcd41: mov r11, qword ptr [rbp - 0x98]
    r11 = v4186;

    // 0x141afcd48: imul rax, r11
    rax = t120;

    // 0x141afcd56: sub rcx, rax
    rcx = t121;

    // 0x141afcd5d: add rcx, rax
    rcx = v5687;

    // 0x141afcd60: mov rdx, r15
    rdx = v5668;

    // 0x141afcd63: sub rdx, rcx
    rdx = t122;

    // 0x141afcd70: add rax, rdx
    rax = t123;

    // 0x141afcd77: add rax, rcx
    rax = v5705;

    // 0x141afcd7a: mov rcx, qword ptr [rbp - 0x60]
    rcx = v3358;

    // 0x141afcd7e: mov rdi, rcx
    rdi = v5745;

    // 0x141afcd81: imul rdi, r11
    rdi = t124;

    // 0x141afcd93: mov rsi, qword ptr [rbp - 0x90]
    rsi = v3075;

    // 0x141afcda8: imul rdx, rdi
    rdx = t125;

    // 0x141afcdac: sub rdx, rcx
    rdx = t126;

    // 0x141afcdaf: add r14, rdx
    r14 = v5778;

    // 0x141afcdb9: add rdx, rsi
    rdx = v5778;

    // 0x141afcdc6: xor rsi, r10
    rsi = v5819;

    // 0x141afcdcd: mov rcx, rsi
    rcx = v5828;

    // 0x141afcdd4: mov rbx, rsi
    rbx = v5828;

    // 0x141afcdf6: sub r10, rax
    r10 = t127;

    // 0x141afcdfd: mov rdi, rbx
    rdi = v5868;

    // 0x141afce00: sub rdi, rax
    rdi = t128;

    // 0x141afce03: sub rdi, r10
    rdi = v5891;

    // 0x141afce10: mov r8, qword ptr [rbp - 0x88]
    r8 = v2792;

    // 0x141afce1e: mov rcx, r8
    rcx = v5918;

    // 0x141afce25: mov rsi, r8
    rsi = v5918;

    // 0x141afce39: add rcx, rdi
    rcx = t129;

    // 0x141afce53: add r13, rax
    r13 = v5737;

    // 0x141afce56: mov rdi, rsi
    rdi = v5968;

    // 0x141afce59: sub rdi, rax
    rdi = t130;

    // 0x141afce5c: sub rdi, r10
    rdi = v5991;

    // 0x141afce5f: sub rdi, rcx
    rdi = v5999;

    // 0x141afce6c: sub rax, r13
    rax = t131;

    // 0x141afce6f: add rax, 0x6d67e
    rax = t132;

    // 0x141afce7a: sub rdi, rax
    rdi = v6007;

    // 0x141afce87: add rcx, rdi
    rcx = t133;

    // 0x141afce8a: add r13, qword ptr [rbp - 0x28]
    r13 = t134;

    // 0x141afce8e: add r13, rax
    r13 = v6055;

    // 0x141afcea0: add r13, rax
    r13 = t135;

    // 0x141afcea3: add r13, rcx
    r13 = v6077;

    // 0x141afcea6: mov r8, qword ptr [rbp - 0x70]
    r8 = v5390;

    // 0x141afceaa: imul r11, r8
    r11 = t136;

    // 0x141afceb8: imul rcx, r11
    rcx = t137;

    // 0x141afcec6: imul rdi, r11
    rdi = t138;

    // 0x141afceca: sub rcx, r8
    rcx = t139;

    // 0x141afcecd: mov rax, qword ptr [rbp - 0x18]
    rax = v5481;

    // 0x141afced1: add rax, rcx
    rax = t140;

    // 0x141afced4: mov r10, qword ptr [rbp - 0xc0]
    r10 = v5494;

    // 0x141afcedb: add r10, rcx
    r10 = t141;

    // 0x141afcede: add rcx, qword ptr [rbp - 0x118]
    rcx = t142;

    // 0x141afcee5: add rdi, r8
    rdi = t143;

    // 0x141afcee8: mov r11, qword ptr [rbp - 0x68]
    r11 = v5250;

    // 0x141afcef0: add rdi, rcx
    rdi = v6147;

    // 0x141afcef3: sub rax, rcx
    rax = v6121;

    // 0x141afcef6: sub r10, rcx
    r10 = v6131;

    // 0x141afcef9: mov rcx, rax
    rcx = v6169;

    // 0x141afcefc: mov r8, qword ptr [rbp - 0x50]
    r8 = v4592;

    // 0x141afcf04: add rdi, rax
    rdi = v6161;

    // 0x141afcf07: sub r10, rax
    r10 = v6177;

    // 0x141afcf0a: sub rcx, rax
    rcx = v6185;

    // 0x141afcf0d: mov r9, qword ptr [rbp - 0x78]
    r9 = v5219;

    // 0x141afcf15: add rdi, r10
    rdi = v6193;

    // 0x141afcf18: sub rcx, r10
    rcx = v6209;

    // 0x141afcf1b: mov r10, qword ptr [rbp - 0xc8]
    r10 = v5292;

    // 0x141afcf26: add rcx, rdi
    rcx = v6223;

    // 0x141afcf37: imul rax, qword ptr [rbp - 0x40]
    rax = t144;

    // 0x141afcf3c: add rax, qword ptr [rbp - 0x60]
    rax = t145;

    // 0x141afcf40: mov rcx, r8
    rcx = v6187;

    // 0x141afcf43: or rcx, r11
    rcx = v6155;

    // 0x141afcf4a: add rax, r14
    rax = v6270;

    // 0x141afcf4d: mov rcx, qword ptr [rbp - 0xa0]
    rcx = t146;

    // 0x141afcf54: sub rcx, r14
    rcx = v6299;

    // 0x141afcf57: sub rdx, r14
    rdx = v5811;

    // 0x141afcf5e: add rax, rcx
    rax = v6291;

    // 0x141afcf61: sub rdx, rcx
    rdx = v6309;

    // 0x141afcf68: mov r9, r10
    r9 = v6239;

    // 0x141afcf6b: add rdx, rax
    rdx = v6321;

    // 0x141afcf78: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v5559;

    // 0x141afcf7f: imul rax, rcx
    rax = t147;

    // 0x141afcf83: add rax, qword ptr [rbp - 0x38]
    rax = t148;

    // 0x141afcf91: imul rcx, rdi
    rcx = t149;

    // 0x141afcf95: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v5576;

    // 0x141afcf9c: add rdi, rcx
    rdi = t150;

    // 0x141afcf9f: add r12, rcx
    r12 = t151;

    // 0x141afcfa2: mov r14, qword ptr [rbp - 0x20]
    r14 = v5279;

    // 0x141afcfaa: add rax, rdi
    rax = v6359;

    // 0x141afcfad: sub r12, rdi
    r12 = v6383;

    // 0x141afcfb5: add r12, rax
    r12 = v6397;

    // 0x141afcfb8: mov rcx, qword ptr [rbp - 0x80]
    rcx = v2796;

    // 0x141afcfc8: mov r11, qword ptr [rbp - 0x70]
    r11 = v5390;

    // 0x141afcfcc: imul rax, r11
    rax = t152;

    // 0x141afcfd7: mov r8, rcx
    r8 = v6439;

    // 0x141afcfda: mov rcx, qword ptr [rbp - 0x108]
    rcx = v4526;

    // 0x141afcfe1: or rcx, qword ptr [rbp - 0x110]
    rcx = t153;

    // 0x141afcfe8: mov r10, qword ptr [rbp - 0x58]
    r10 = v2673;

    // 0x141afcfef: mov rcx, qword ptr [rbp - 0x18]
    rcx = v6245;

    // 0x141afcff7: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v5360;

    // 0x141afd002: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v5375;

    // 0x141afd01e: setne cl
    rcx = t154;

    // 0x141afd021: or cl, dil
    rcx = t155;

    // 0x141afd024: and cl, r8b
    rcx = t156;

    // 0x141afd027: or r9, qword ptr [rbp - 0x78]
    r9 = v5219;

    // 0x141afd02b: movzx ecx, cl
    rcx = t157;

    // 0x141afd02e: or r9, rcx
    r9 = v6556;

    // 0x141afd03e: imul rcx, r11
    rcx = t158;

    // 0x141afd042: imul rcx, r9
    rcx = t159;

    // 0x141afd046: add rcx, rax
    rcx = t160;

    // 0x141afd050: imul r9, qword ptr [rbp - 0xe8]
    r9 = t161;

    // 0x141afd058: add r9, rax
    r9 = t162;

    // 0x141afd062: mov r9, qword ptr [rbp - 0x48]
    r9 = v5639;

    // 0x141afd066: sub r15, r9
    r15 = t163;

    // 0x141afd073: add rax, r15
    rax = t164;

    // 0x141afd076: mov r15, qword ptr [rbp - 0x50]
    r15 = v4592;

    // 0x141afd07e: lea rcx, [r9 + rax]
    rcx = v6624;

    // 0x141afd082: sub rbx, rcx
    rbx = t165;

    // 0x141afd08f: add rdx, rbx
    rdx = t166;

    // 0x141afd092: mov r11, qword ptr [rbp - 0x30]
    r11 = v4871;

    // 0x141afd0a4: sub r8, rcx
    r8 = t167;

    // 0x141afd0a7: sub r8, rdx
    r8 = v6678;

    // 0x141afd0aa: sub rsi, rcx
    rsi = t168;

    // 0x141afd0ad: mov rbx, r14
    rbx = v6391;

    // 0x141afd0b4: sub rsi, rdx
    rsi = v6694;

    // 0x141afd0b7: sub rsi, r8
    rsi = v6708;

    // 0x141afd0c4: add rcx, rsi
    rcx = t169;

    // 0x141afd0c7: mov rsi, r9
    rsi = v6624;

    // 0x141afd0ca: add rsi, qword ptr [rbp - 0x28]
    rsi = t170;

    // 0x141afd0ce: add rsi, rax
    rsi = v6736;

    // 0x141afd0d1: add rsi, rdx
    rsi = v6744;

    // 0x141afd0d4: add rsi, r8
    rsi = v6752;

    // 0x141afd0e1: add rax, rsi
    rax = t171;

    // 0x141afd0e4: mov r14, qword ptr [rbp - 0x10]
    r14 = v5181;

    // 0x141afd0ec: add rax, rcx
    rax = v6770;

    // 0x141afd0f6: mov r9, qword ptr [rbp - 0x98]
    r9 = v4186;

    // 0x141afd0fd: mov rax, r9
    rax = v6803;

    // 0x141afd10a: imul r9, rcx
    r9 = t172;

    // 0x141afd118: add rdx, r9
    rdx = t173;

    // 0x141afd120: sub r9, rdx
    r9 = v6809;

    // 0x141afd12d: lea rsi, [r9 + rcx]
    rsi = t174;

    // 0x141afd131: add rsi, 0x56f51
    rsi = t175;

    // 0x141afd13c: sub r9, rsi
    r9 = v6827;

    // 0x141afd149: add rdi, r9
    rdi = t176;

    // 0x141afd154: sub r9, rdi
    r9 = v6851;

    // 0x141afd161: add r8, r9
    r8 = t177;

    // 0x141afd172: imul rax, rcx
    rax = t178;

    // 0x141afd176: sub r9, r8
    r9 = v6873;

    // 0x141afd179: add rcx, r9
    rcx = t179;

    // 0x141afd180: sub r9, rcx
    r9 = v6901;

    // 0x141afd183: mov r11, r9
    r11 = v6921;

    // 0x141afd190: add r9, r11
    r9 = t180;

    // 0x141afd197: add rax, qword ptr [rbp - 0x120]
    rax = t181;

    // 0x141afd19e: add rax, rdx
    rax = v6945;

    // 0x141afd1a1: add rax, rsi
    rax = v6953;

    // 0x141afd1a4: add rax, rdi
    rax = v6961;

    // 0x141afd1a7: add rax, r8
    rax = v6969;

    // 0x141afd1aa: add rax, rcx
    rax = v6977;

    // 0x141afd1ad: add rax, r9
    rax = v6985;

    // 0x141afd1ba: add rcx, rax
    rcx = t182;

    // 0x141afd1bd: add rcx, r13
    rcx = t183;

    // 0x141afd1c0: mov r12, r10
    r12 = v6457;

    // 0x141afd1ca: pop rbp
    rbp = v2057;

    // 0x1403d91c6: mov rsp, r12
    rsp = v7019;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6470;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6483;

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
    r9 = v6496;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6343;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v6417;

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
    rbx = v6582;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v6605;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403d91d6: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t184;
    *(uint8_t*)0x7fff001fee4e = t185;
    *(uint8_t*)0x7fff001fee4d = t186;
    *(uint8_t*)0x7fff001fee4c = t187;
    *(uint8_t*)0x7fff001fee4b = t188;
    *(uint8_t*)0x7fff001fee4a = t189;
    *(uint8_t*)0x7fff001fee49 = t190;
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
    *(uint8_t*)0x7fff001fee77 = t191;
    *(uint8_t*)0x7fff001fee76 = t192;
    *(uint8_t*)0x7fff001fee75 = t193;
    *(uint8_t*)0x7fff001fee74 = t194;
    *(uint8_t*)0x7fff001fee73 = t195;
    *(uint8_t*)0x7fff001fee72 = t196;
    *(uint8_t*)0x7fff001fee71 = t197;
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
    *(uint8_t*)0x7fff001fee97 = t198;
    *(uint8_t*)0x7fff001fee96 = t199;
    *(uint8_t*)0x7fff001fee95 = t200;
    *(uint8_t*)0x7fff001fee94 = t201;
    *(uint8_t*)0x7fff001fee93 = t202;
    *(uint8_t*)0x7fff001fee92 = t203;
    *(uint8_t*)0x7fff001fee91 = t204;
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
    *(uint8_t*)0x7fff001feecf = t205;
    *(uint8_t*)0x7fff001feece = t206;
    *(uint8_t*)0x7fff001feecd = t207;
    *(uint8_t*)0x7fff001feecc = t208;
    *(uint8_t*)0x7fff001feecb = t209;
    *(uint8_t*)0x7fff001feeca = t210;
    *(uint8_t*)0x7fff001feec9 = t211;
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
    *(uint8_t*)0x7fff001fee27 = t212;
    *(uint8_t*)0x7fff001fee26 = t213;
    *(uint8_t*)0x7fff001fee25 = t214;
    *(uint8_t*)0x7fff001fee24 = t215;
    *(uint8_t*)0x7fff001fee23 = t216;
    *(uint8_t*)0x7fff001fee22 = t217;
    *(uint8_t*)0x7fff001fee21 = t218;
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
    *(uint8_t*)0x7fff001fef2f = t219;
    *(uint8_t*)0x7fff001fef2e = t220;
    *(uint8_t*)0x7fff001fef2d = t221;
    *(uint8_t*)0x7fff001fef2c = t222;
    *(uint8_t*)0x7fff001fef2b = t223;
    *(uint8_t*)0x7fff001fef2a = t224;
    *(uint8_t*)0x7fff001fef29 = t225;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t226;
    *(uint8_t*)0x7fff001fef3e = t227;
    *(uint8_t*)0x7fff001fef3d = t228;
    *(uint8_t*)0x7fff001fef3c = t229;
    *(uint8_t*)0x7fff001fef3b = t230;
    *(uint8_t*)0x7fff001fef3a = t231;
    *(uint8_t*)0x7fff001fef39 = t232;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t233;
    *(uint8_t*)0x7fff001fef46 = t234;
    *(uint8_t*)0x7fff001fef45 = t235;
    *(uint8_t*)0x7fff001fef44 = t236;
    *(uint8_t*)0x7fff001fef43 = t237;
    *(uint8_t*)0x7fff001fef42 = t238;
    *(uint8_t*)0x7fff001fef41 = t239;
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
    *(uint8_t*)0x7fff001fef67 = t240;
    *(uint8_t*)0x7fff001fef66 = t241;
    *(uint8_t*)0x7fff001fef65 = t242;
    *(uint8_t*)0x7fff001fef64 = t243;
    *(uint8_t*)0x7fff001fef63 = t244;
    *(uint8_t*)0x7fff001fef62 = t245;
    *(uint8_t*)0x7fff001fef61 = t246;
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
    *(uint8_t*)0x7fff001fef97 = t247;
    *(uint8_t*)0x7fff001fef96 = t248;
    *(uint8_t*)0x7fff001fef95 = t249;
    *(uint8_t*)0x7fff001fef94 = t250;
    *(uint8_t*)0x7fff001fef93 = t251;
    *(uint8_t*)0x7fff001fef92 = t252;
    *(uint8_t*)0x7fff001fef91 = t253;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t254;
    *(uint8_t*)0x7fff001fef9e = t255;
    *(uint8_t*)0x7fff001fef9d = t256;
    *(uint8_t*)0x7fff001fef9c = t257;
    *(uint8_t*)0x7fff001fef9b = t258;
    *(uint8_t*)0x7fff001fef9a = t259;
    *(uint8_t*)0x7fff001fef99 = t260;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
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

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t261;
    *(uint8_t*)0x7fff001fefb6 = t262;
    *(uint8_t*)0x7fff001fefb5 = t263;
    *(uint8_t*)0x7fff001fefb4 = t264;
    *(uint8_t*)0x7fff001fefb3 = t265;
    *(uint8_t*)0x7fff001fefb2 = t266;
    *(uint8_t*)0x7fff001fefb1 = t267;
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

    // 0x1403fca1f: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140f65d57: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140f65d68: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141afc3f1: push rbp
    *(uint8_t*)0x7fff001fee37 = t240;
    *(uint8_t*)0x7fff001fee36 = t241;
    *(uint8_t*)0x7fff001fee35 = t242;
    *(uint8_t*)0x7fff001fee34 = t243;
    *(uint8_t*)0x7fff001fee33 = t244;
    *(uint8_t*)0x7fff001fee32 = t245;
    *(uint8_t*)0x7fff001fee31 = t246;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141afc428: cmp rbx, rdx
    *(bytes<0>*)<sym> = 0xf7702e5d9fac35dd;

    // 0x141afc42b: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x141afc43b: cmp rbx, rdx
    *(bytes<0>*)<sym> = 0xf7702e5d9fac35de;

    // 0x141afc442: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v2838;

    // 0x141afc47b: cmp rbx, rdx
    *(bytes<0>*)<sym> = 0xc7465b51ad74a8be;

    // 0x141afc482: mov qword ptr [rbp - 0x30], rdi
    *(uint64_t*)0x7fff001fee00 = v2901;

    // 0x141afc4b6: cmp rbx, rdx
    *(bytes<0>*)<sym> = 0x6365166b0ad3c63e;

    // 0x141afc4b9: mov qword ptr [rbp - 0x80], rbx
    *(uint8_t*)0x7fff001fedb7 = 0x56;
    *(uint8_t*)0x7fff001fedb6 = 0x6d;
    *(uint8_t*)0x7fff001fedb5 = 0xa4;
    *(uint8_t*)0x7fff001fedb4 = 0xd5;
    *(uint8_t*)0x7fff001fedb3 = 0x28;
    *(uint8_t*)0x7fff001fedb2 = 0x24;
    *(uint8_t*)0x7fff001fedb1 = 0xf8;
    *(uint64_t*)0x7fff001fedb0 = v2796;

    // 0x141afc4c4: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v2981;

    // 0x141afc4fa: mov qword ptr [rbp - 0x48], r9
    *(uint64_t*)0x7fff001fede8 = v3054;

    // 0x141afc51c: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = t268;
    *(uint8_t*)0x7fff001fed1e = t269;
    *(uint8_t*)0x7fff001fed1d = t270;
    *(uint8_t*)0x7fff001fed1c = t271;
    *(uint8_t*)0x7fff001fed1b = t272;
    *(uint8_t*)0x7fff001fed1a = t273;
    *(uint8_t*)0x7fff001fed19 = t274;
    *(uint64_t*)0x7fff001fed18 = v3032;

    // 0x141afc56a: mov qword ptr [rbp - 0x88], r10
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x60;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x4;
    *(uint64_t*)0x7fff001feda8 = v2792;

    // 0x141afc59f: cmp rdx, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141afc5a8: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141afc5b6: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x1;
    *(uint8_t*)0x7fff001fed13 = 0x40;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x3d;
    *(uint64_t*)0x7fff001fed10 = v3338;

    // 0x141afc5c4: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x60;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x4;
    *(uint64_t*)0x7fff001fedd0 = v3358;

    // 0x141afc5f6: mov qword ptr [rbp - 0x58], r12
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x7f;
    *(uint8_t*)0x7fff001feddc = 0xff;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x1f;
    *(uint8_t*)0x7fff001fedd9 = 0xee;
    *(uint64_t*)0x7fff001fedd8 = v2673;

    // 0x141afc5fd: mov qword ptr [rbp - 0x90], r11
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v3075;

    // 0x141afc6a9: cmp r13, rbx
    *(bytes<0>*)<sym> = v3475;

    // 0x141afc6b0: cmp rcx, rbx
    *(bytes<0>*)<sym> = v3517;

    // 0x141afc6cb: cmp r9, rsi
    *(bytes<0>*)<sym> = v3629;

    // 0x141afc6ce: adc r12d, r15d
    *(bytes<0>*)<sym> = t275;

    // 0x141afc6d7: cmp r9, rdx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141afc6e4: mov qword ptr [rbp - 0xa0], r12
    *(uint8_t*)0x7fff001fed97 = t276;
    *(uint8_t*)0x7fff001fed96 = t277;
    *(uint8_t*)0x7fff001fed95 = t278;
    *(uint8_t*)0x7fff001fed94 = t279;
    *(uint8_t*)0x7fff001fed93 = t280;
    *(uint8_t*)0x7fff001fed92 = t281;
    *(uint8_t*)0x7fff001fed91 = t282;
    *(uint64_t*)0x7fff001fed90 = v3786;

    // 0x141afc703: mov qword ptr [rbp - 0x38], r12
    *(uint64_t*)0x7fff001fedf8 = v3836;

    // 0x141afc785: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v3988;

    // 0x141afc7b8: mov qword ptr [rbp - 0x40], r9
    *(uint8_t*)0x7fff001fedf7 = t283;
    *(uint8_t*)0x7fff001fedf6 = t284;
    *(uint8_t*)0x7fff001fedf5 = t285;
    *(uint8_t*)0x7fff001fedf4 = t286;
    *(uint8_t*)0x7fff001fedf3 = t287;
    *(uint8_t*)0x7fff001fedf2 = t288;
    *(uint8_t*)0x7fff001fedf1 = t289;
    *(uint64_t*)0x7fff001fedf0 = v3970;

    // 0x141afc814: cmp r8, rcx
    *(bytes<0>*)<sym> = t290;

    // 0x141afc822: and ecx, edi
    *(bytes<0>*)<sym> = t291;

    // 0x141afc824: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t292;
    *(uint8_t*)0x7fff001fed9e = t293;
    *(uint8_t*)0x7fff001fed9d = t294;
    *(uint8_t*)0x7fff001fed9c = t295;
    *(uint8_t*)0x7fff001fed9b = t296;
    *(uint8_t*)0x7fff001fed9a = t297;
    *(uint8_t*)0x7fff001fed99 = t298;
    *(uint64_t*)0x7fff001fed98 = v4186;

    // 0x141afc8a7: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t299;
    *(uint8_t*)0x7fff001fed3e = t300;
    *(uint8_t*)0x7fff001fed3d = t301;
    *(uint8_t*)0x7fff001fed3c = t302;
    *(uint8_t*)0x7fff001fed3b = t303;
    *(uint8_t*)0x7fff001fed3a = t304;
    *(uint8_t*)0x7fff001fed39 = t305;
    *(uint64_t*)0x7fff001fed38 = v4210;

    // 0x141afc8d3: mov qword ptr [rbp - 0x100], r11
    *(uint8_t*)0x7fff001fed37 = t306;
    *(uint8_t*)0x7fff001fed36 = t307;
    *(uint8_t*)0x7fff001fed35 = t308;
    *(uint8_t*)0x7fff001fed34 = t309;
    *(uint8_t*)0x7fff001fed33 = t310;
    *(uint8_t*)0x7fff001fed32 = t311;
    *(uint8_t*)0x7fff001fed31 = t312;
    *(uint64_t*)0x7fff001fed30 = v4306;

    // 0x141afc8fc: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t313;
    *(uint8_t*)0x7fff001fed26 = t314;
    *(uint8_t*)0x7fff001fed25 = t315;
    *(uint8_t*)0x7fff001fed24 = t316;
    *(uint8_t*)0x7fff001fed23 = t317;
    *(uint8_t*)0x7fff001fed22 = t318;
    *(uint8_t*)0x7fff001fed21 = t319;
    *(uint64_t*)0x7fff001fed20 = v4432;

    // 0x141afc948: mov qword ptr [rbp - 0x108], rsi
    *(uint8_t*)0x7fff001fed2f = t320;
    *(uint8_t*)0x7fff001fed2e = t321;
    *(uint8_t*)0x7fff001fed2d = t322;
    *(uint8_t*)0x7fff001fed2c = t323;
    *(uint8_t*)0x7fff001fed2b = t324;
    *(uint8_t*)0x7fff001fed2a = t325;
    *(uint8_t*)0x7fff001fed29 = t326;
    *(uint64_t*)0x7fff001fed28 = v4526;

    // 0x141afc987: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v4592;

    // 0x141afca03: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0x85;
    *(uint8_t*)0x7fff001fed46 = 0xd1;
    *(uint8_t*)0x7fff001fed45 = 0xa3;
    *(uint8_t*)0x7fff001fed44 = 0x31;
    *(uint8_t*)0x7fff001fed43 = 0xb2;
    *(uint8_t*)0x7fff001fed42 = 0x28;
    *(uint8_t*)0x7fff001fed41 = 0xb5;
    *(uint64_t*)0x7fff001fed40 = v4617;

    // 0x141afca63: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xf557dc30aa2f6ca1;

    // 0x141afca75: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v4871;

    // 0x141afcb17: mov qword ptr [rbp - 0xd0], r15
    *(uint8_t*)0x7fff001fed67 = 0x16;
    *(uint8_t*)0x7fff001fed66 = 0xfe;
    *(uint8_t*)0x7fff001fed65 = 0x7d;
    *(uint8_t*)0x7fff001fed64 = 0x8d;
    *(uint8_t*)0x7fff001fed63 = 0x6f;
    *(uint8_t*)0x7fff001fed62 = 0x9f;
    *(uint8_t*)0x7fff001fed61 = 0x3f;
    *(uint64_t*)0x7fff001fed60 = v4989;

    // 0x141afcb84: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5181;

    // 0x141afcb99: mov qword ptr [rbp - 0x78], rdi
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v5219;

    // 0x141afcba0: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v5217;

    // 0x141afcbb1: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v5250;

    // 0x141afcbbb: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5279;

    // 0x141afcbc2: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v5292;

    // 0x141afcc12: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = t327;
    *(uint8_t*)0x7fff001fed56 = t328;
    *(uint8_t*)0x7fff001fed55 = t329;
    *(uint8_t*)0x7fff001fed54 = t330;
    *(uint8_t*)0x7fff001fed53 = t331;
    *(uint8_t*)0x7fff001fed52 = t332;
    *(uint8_t*)0x7fff001fed51 = t333;
    *(uint64_t*)0x7fff001fed50 = v5360;

    // 0x141afcc21: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = t334;
    *(uint8_t*)0x7fff001fed5e = t335;
    *(uint8_t*)0x7fff001fed5d = t336;
    *(uint8_t*)0x7fff001fed5c = t337;
    *(uint8_t*)0x7fff001fed5b = t338;
    *(uint8_t*)0x7fff001fed5a = t339;
    *(uint8_t*)0x7fff001fed59 = t340;
    *(uint64_t*)0x7fff001fed58 = v5375;

    // 0x141afcc2f: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t341;
    *(uint8_t*)0x7fff001fedc6 = t342;
    *(uint8_t*)0x7fff001fedc5 = t343;
    *(uint8_t*)0x7fff001fedc4 = t344;
    *(uint8_t*)0x7fff001fedc3 = t345;
    *(uint8_t*)0x7fff001fedc2 = t346;
    *(uint8_t*)0x7fff001fedc1 = t347;
    *(uint64_t*)0x7fff001fedc0 = v5390;

    // 0x141afcc48: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t348;
    *(uint8_t*)0x7fff001fed4e = t349;
    *(uint8_t*)0x7fff001fed4d = t350;
    *(uint8_t*)0x7fff001fed4c = t351;
    *(uint8_t*)0x7fff001fed4b = t352;
    *(uint8_t*)0x7fff001fed4a = t353;
    *(uint8_t*)0x7fff001fed49 = t354;
    *(uint64_t*)0x7fff001fed48 = v5409;

    // 0x141afcc77: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x5d;
    *(uint8_t*)0x7fff001fee0e = 0xef;
    *(uint8_t*)0x7fff001fee0d = 0x6e;
    *(uint8_t*)0x7fff001fee0c = 0xc6;
    *(uint8_t*)0x7fff001fee0b = 0xce;
    *(uint8_t*)0x7fff001fee0a = 0x5c;
    *(uint8_t*)0x7fff001fee09 = 0xd3;
    *(uint64_t*)0x7fff001fee08 = v5468;

    // 0x141afcc7f: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t355;
    *(uint8_t*)0x7fff001fee1e = t356;
    *(uint8_t*)0x7fff001fee1d = t357;
    *(uint8_t*)0x7fff001fee1c = t358;
    *(uint8_t*)0x7fff001fee1b = t359;
    *(uint8_t*)0x7fff001fee1a = t360;
    *(uint8_t*)0x7fff001fee19 = t361;
    *(uint64_t*)0x7fff001fee18 = v5481;

    // 0x141afcc8a: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t362;
    *(uint8_t*)0x7fff001fed76 = t363;
    *(uint8_t*)0x7fff001fed75 = t364;
    *(uint8_t*)0x7fff001fed74 = t365;
    *(uint8_t*)0x7fff001fed73 = t366;
    *(uint8_t*)0x7fff001fed72 = t367;
    *(uint8_t*)0x7fff001fed71 = t368;
    *(uint64_t*)0x7fff001fed70 = v5494;

    // 0x141afcca3: mov qword ptr [rax + rcx], rdx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x60;
    *(uint8_t*)0x7fff001ff00c = 0x0;
    *(uint8_t*)0x7fff001ff00b = 0x0;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0x4;
    *(uint64_t*)0x7fff001ff008 = v5511;

    // 0x141afccc3: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t369;
    *(uint8_t*)0x7fff001fedfe = t370;
    *(uint8_t*)0x7fff001fedfd = t371;
    *(uint8_t*)0x7fff001fedfc = t372;
    *(uint8_t*)0x7fff001fedfb = t373;
    *(uint8_t*)0x7fff001fedfa = t374;
    *(uint8_t*)0x7fff001fedf9 = t375;
    *(uint64_t*)0x7fff001fedf8 = v5537;

    // 0x141afccce: mov qword ptr [rbp - 0xb0], r12
    *(uint8_t*)0x7fff001fed87 = t376;
    *(uint8_t*)0x7fff001fed86 = t377;
    *(uint8_t*)0x7fff001fed85 = t378;
    *(uint8_t*)0x7fff001fed84 = t379;
    *(uint8_t*)0x7fff001fed83 = t380;
    *(uint8_t*)0x7fff001fed82 = t381;
    *(uint8_t*)0x7fff001fed81 = t382;
    *(uint64_t*)0x7fff001fed80 = v5559;

    // 0x141afcce3: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t383;
    *(uint8_t*)0x7fff001fed8e = t384;
    *(uint8_t*)0x7fff001fed8d = t385;
    *(uint8_t*)0x7fff001fed8c = t386;
    *(uint8_t*)0x7fff001fed8b = t387;
    *(uint8_t*)0x7fff001fed8a = t388;
    *(uint8_t*)0x7fff001fed89 = t389;
    *(uint64_t*)0x7fff001fed88 = v5576;

    // 0x141afcd22: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = t390;
    *(uint8_t*)0x7fff001fedee = t391;
    *(uint8_t*)0x7fff001feded = t392;
    *(uint8_t*)0x7fff001fedec = t393;
    *(uint8_t*)0x7fff001fedeb = t394;
    *(uint8_t*)0x7fff001fedea = t395;
    *(uint8_t*)0x7fff001fede9 = t396;
    *(uint64_t*)0x7fff001fede8 = v5639;

    // 0x141afcd85: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fedf7 = t397;
    *(uint8_t*)0x7fff001fedf6 = t398;
    *(uint8_t*)0x7fff001fedf5 = t399;
    *(uint8_t*)0x7fff001fedf4 = t400;
    *(uint8_t*)0x7fff001fedf3 = t401;
    *(uint8_t*)0x7fff001fedf2 = t402;
    *(uint8_t*)0x7fff001fedf1 = t403;
    *(uint64_t*)0x7fff001fedf0 = v5749;

    // 0x141afcdb2: add qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = t404;
    *(uint8_t*)0x7fff001fed96 = t405;
    *(uint8_t*)0x7fff001fed95 = t406;
    *(uint8_t*)0x7fff001fed94 = t407;
    *(uint8_t*)0x7fff001fed93 = t408;
    *(uint8_t*)0x7fff001fed92 = t409;
    *(uint8_t*)0x7fff001fed91 = t410;
    *(uint64_t*)0x7fff001fed90 = t146;

    // 0x141afcf29: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t411;
    *(uint8_t*)0x7fff001fee1e = t412;
    *(uint8_t*)0x7fff001fee1d = t413;
    *(uint8_t*)0x7fff001fee1c = t414;
    *(uint8_t*)0x7fff001fee1b = t415;
    *(uint8_t*)0x7fff001fee1a = t416;
    *(uint8_t*)0x7fff001fee19 = t417;
    *(uint64_t*)0x7fff001fee18 = v6245;

    // 0x141afcfec: mov qword ptr [r10], r13
    *(uint8_t*)0x7fff001fee47 = t418;
    *(uint8_t*)0x7fff001fee46 = t419;
    *(uint8_t*)0x7fff001fee45 = t420;
    *(uint8_t*)0x7fff001fee44 = t421;
    *(uint8_t*)0x7fff001fee43 = t422;
    *(uint8_t*)0x7fff001fee42 = t423;
    *(uint8_t*)0x7fff001fee41 = t424;
    *(uint64_t*)0x7fff001fee40 = v6085;

    // 0x141afcff3: mov qword ptr [r10 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t425;
    *(uint8_t*)0x7fff001fee4e = t426;
    *(uint8_t*)0x7fff001fee4d = t427;
    *(uint8_t*)0x7fff001fee4c = t428;
    *(uint8_t*)0x7fff001fee4b = t429;
    *(uint8_t*)0x7fff001fee4a = t430;
    *(uint8_t*)0x7fff001fee49 = t431;
    *(uint64_t*)0x7fff001fee48 = v6470;

    // 0x141afcffe: mov qword ptr [r10 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t432;
    *(uint8_t*)0x7fff001fee76 = t433;
    *(uint8_t*)0x7fff001fee75 = t434;
    *(uint8_t*)0x7fff001fee74 = t435;
    *(uint8_t*)0x7fff001fee73 = t436;
    *(uint8_t*)0x7fff001fee72 = t437;
    *(uint8_t*)0x7fff001fee71 = t438;
    *(uint64_t*)0x7fff001fee70 = v6483;

    // 0x141afd009: mov qword ptr [r10 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t439;
    *(uint8_t*)0x7fff001fef2e = t440;
    *(uint8_t*)0x7fff001fef2d = t441;
    *(uint8_t*)0x7fff001fef2c = t442;
    *(uint8_t*)0x7fff001fef2b = t443;
    *(uint8_t*)0x7fff001fef2a = t444;
    *(uint8_t*)0x7fff001fef29 = t445;
    *(uint64_t*)0x7fff001fef28 = v6496;

    // 0x141afd010: mov qword ptr [r10 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = t446;
    *(uint8_t*)0x7fff001fef36 = t447;
    *(uint8_t*)0x7fff001fef35 = t448;
    *(uint8_t*)0x7fff001fef34 = t449;
    *(uint8_t*)0x7fff001fef33 = t450;
    *(uint8_t*)0x7fff001fef32 = t451;
    *(uint8_t*)0x7fff001fef31 = t452;
    *(uint64_t*)0x7fff001fef30 = v6343;

    // 0x141afd017: mov qword ptr [r10 + 0xf8], r12
    *(uint8_t*)0x7fff001fef3f = t453;
    *(uint8_t*)0x7fff001fef3e = t454;
    *(uint8_t*)0x7fff001fef3d = t455;
    *(uint8_t*)0x7fff001fef3c = t456;
    *(uint8_t*)0x7fff001fef3b = t457;
    *(uint8_t*)0x7fff001fef3a = t458;
    *(uint8_t*)0x7fff001fef39 = t459;
    *(uint64_t*)0x7fff001fef38 = v6417;

    // 0x141afd02b: movzx ecx, cl
    *(bytes<0>*)<sym> = t460;
    *(bytes<0>*)<sym> = t461;

    // 0x141afd049: mov qword ptr [r10 + 0x150], rcx
    *(uint8_t*)0x7fff001fef97 = t462;
    *(uint8_t*)0x7fff001fef96 = t463;
    *(uint8_t*)0x7fff001fef95 = t464;
    *(uint8_t*)0x7fff001fef94 = t465;
    *(uint8_t*)0x7fff001fef93 = t466;
    *(uint8_t*)0x7fff001fef92 = t467;
    *(uint8_t*)0x7fff001fef91 = t468;
    *(uint64_t*)0x7fff001fef90 = v6582;

    // 0x141afd05b: mov qword ptr [r10 + 0x170], r9
    *(uint8_t*)0x7fff001fefb7 = t469;
    *(uint8_t*)0x7fff001fefb6 = t470;
    *(uint8_t*)0x7fff001fefb5 = t471;
    *(uint8_t*)0x7fff001fefb4 = t472;
    *(uint8_t*)0x7fff001fefb3 = t473;
    *(uint8_t*)0x7fff001fefb2 = t474;
    *(uint8_t*)0x7fff001fefb1 = t475;
    *(uint64_t*)0x7fff001fefb0 = v6605;

    // 0x141afd0ef: mov qword ptr [r10 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t476;
    *(uint8_t*)0x7fff001fefde = t477;
    *(uint8_t*)0x7fff001fefdd = t478;
    *(uint8_t*)0x7fff001fefdc = t479;
    *(uint8_t*)0x7fff001fefdb = t480;
    *(uint8_t*)0x7fff001fefda = t481;
    *(uint8_t*)0x7fff001fefd9 = t482;
    *(uint64_t*)0x7fff001fefd8 = v6784;

    // 0x1403d91c9: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0x91;
    *(uint64_t*)0x7fff001fee38 = 0x1403d91ce;

    // 0x1403d91d6: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3d;
    *(uint8_t*)0x7fff001feff9 = 0x91;
    *(uint64_t*)0x7fff001feff8 = 0x1403d91da;

    // 0x600000000400: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t483;
    *(uint8_t*)0x600000000400 = t483;

    // 0x600000000402: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t484;
    *(uint8_t*)0x600000000400 = t484;

    // 0x600000000404: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t485;
    *(uint8_t*)0x600000000400 = t485;

    // 0x600000000406: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t486;
    *(uint8_t*)0x600000000400 = t486;

    // 0x600000000408: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t487;
    *(uint8_t*)0x600000000400 = t487;

    // 0x60000000040a: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t488;
    *(uint8_t*)0x600000000400 = t488;

    // 0x60000000040c: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t489;
    *(uint8_t*)0x600000000400 = t489;

    // 0x60000000040e: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t490;
    *(uint8_t*)0x600000000400 = t490;

    // 0x600000000410: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t491;
    *(uint8_t*)0x600000000400 = t491;

    // 0x600000000412: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t492;
    *(uint8_t*)0x600000000400 = t492;

    // 0x600000000414: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t493;
    *(uint8_t*)0x600000000400 = t493;

    // 0x600000000416: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t494;
    *(uint8_t*)0x600000000400 = t494;

    // 0x600000000418: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t495;
    *(uint8_t*)0x600000000400 = t495;

    // 0x60000000041a: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t496;
    *(uint8_t*)0x600000000400 = t496;

    // 0x60000000041c: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t497;
    *(uint8_t*)0x600000000400 = t497;

    // 0x60000000041e: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t498;
    *(uint8_t*)0x600000000400 = t498;

    // 0x600000000420: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t499;
    *(uint8_t*)0x600000000400 = t499;

    // 0x600000000422: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t500;
    *(uint8_t*)0x600000000400 = t500;

    // 0x600000000424: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t501;
    *(uint8_t*)0x600000000400 = t501;

    // 0x600000000426: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t502;
    *(uint8_t*)0x600000000400 = t502;

    // 0x600000000428: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t503;
    *(uint8_t*)0x600000000400 = t503;

    // 0x60000000042a: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t504;
    *(uint8_t*)0x600000000400 = t504;

    // 0x60000000042c: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t505;
    *(uint8_t*)0x600000000400 = t505;

    // 0x60000000042e: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t506;
    *(uint8_t*)0x600000000400 = t506;

    // 0x600000000430: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t507;
    *(uint8_t*)0x600000000400 = t507;

    // 0x600000000432: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t508;
    *(uint8_t*)0x600000000400 = t508;

    // 0x600000000434: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t509;
    *(uint8_t*)0x600000000400 = t509;

    // 0x600000000436: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t510;
    *(uint8_t*)0x600000000400 = t510;

    // 0x600000000438: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t511;
    *(uint8_t*)0x600000000400 = t511;

    // 0x60000000043a: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t512;
    *(uint8_t*)0x600000000400 = t512;

    // 0x60000000043c: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t513;
    *(uint8_t*)0x600000000400 = t513;

    // 0x60000000043e: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t514;
    *(uint8_t*)0x600000000400 = t514;

    // 0x600000000440: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t515;
    *(uint8_t*)0x600000000400 = t515;

    // 0x600000000442: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t516;
    *(uint8_t*)0x600000000400 = t516;

    // 0x600000000444: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t517;
    *(uint8_t*)0x600000000400 = t517;

    // 0x600000000446: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t518;
    *(uint8_t*)0x600000000400 = t518;

    // 0x600000000448: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t519;
    *(uint8_t*)0x600000000400 = t519;

    // 0x60000000044a: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t520;
    *(uint8_t*)0x600000000400 = t520;

    // 0x60000000044c: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t521;
    *(uint8_t*)0x600000000400 = t521;

    // 0x60000000044e: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t522;
    *(uint8_t*)0x600000000400 = t522;

    // 0x600000000450: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t523;
    *(uint8_t*)0x600000000400 = t523;

    // 0x600000000452: add byte ptr [rax], al
    *(uint8_t*)0x600000000400 = t524;
    *(uint8_t*)0x600000000400 = t524;
```
