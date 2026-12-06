# Devirtualized pseudocode — chain driver_140419034

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140419034` |
| seed | `0xd6e291c747e36489` |
| insns_emulated | `3780` |
| expected_insns | `774` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x5be889171ed8b216` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 966 |
| raw mem_writes | 7346 |
| stmts after lifting | 3228 |
| constant-only writes before fold | 1810 |
| constant-only writes after fold  | 1810 |
| byte-stores coalesced | 236 |
| stmts killed by DCE | 1346 |
| CSE duplicate RHS avoided | 81 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.47 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x7c973848282c22c7
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fef38
   rip = 0x5be889171ed8b218
```

## CSE common sub-expressions

```
    t1 = (v2890 + v2871)
    t2 = (v3792 ^ v3790)
    t3 = (v3794 * v3790)
    t4 = (v3805 >> 0x3c)
    t5 = (v3814 >> 0x20)
    t6 = (v3816 >> (zext<64>(extract<7:0>(v3807)) & 0x3f))
    t7 = (v3832 ^ v3830)
    t8 = (v3834 * v3830)
    t9 = (v3845 >> 0x3c)
   t10 = (v3854 >> 0x20)
   t11 = (v3856 >> (zext<64>(extract<7:0>(v3847)) & 0x3f))
   t12 = (v3823 ^ v3801)
   t13 = (v3870 * v3790)
   t14 = (v3863 ^ v3841)
   t15 = (v3881 * v3830)
   t16 = (v3894 ^ v3892)
   t17 = (v3896 * v3892)
   t18 = (v3907 >> 0x3c)
   t19 = (v3916 >> 0x20)
   t20 = (v3918 >> (zext<64>(extract<7:0>(v3909)) & 0x3f))
   t21 = (v3925 ^ v3903)
   t22 = (v3932 * v3892)
   t23 = (v3939 ^ v3877)
   t24 = (v3952 ^ v3950)
   t25 = (v3954 * v3950)
   t26 = (v3965 >> 0x3c)
   t27 = (v3974 >> 0x20)
   t28 = (v3976 >> (zext<64>(extract<7:0>(v3967)) & 0x3f))
   t29 = (v3990 ^ v3943)
   t30 = (v3983 ^ v3961)
   t31 = (v3999 * v3950)
   t32 = (v4006 ^ v3877)
   t33 = (v4017 ^ v4010)
   t34 = (v3888 ^ v3877)
   t35 = (v4044 + v4026)
   t36 = (v4019 | v3992)
   t37 = concat(0x0, ((v4066 == 1) ? 0x1 : 0x0))
   t38 = (v3100 ^ v4070)
   t39 = (v4072 * v4070)
   t40 = (v4083 >> 0x3c)
   t41 = (v4092 >> 0x20)
   t42 = (v4094 >> (zext<64>(extract<7:0>(v4085)) & 0x3f))
   t43 = (v4101 ^ v4079)
   t44 = (v4108 * v4070)
   t45 = (v4115 ^ v3877)
   t46 = concat(0x0, ((v4134 == 1) ? 0x1 : 0x0))
   t47 = zext<?>(v4140)
   t48 = (v4165 ^ v4161)
   t49 = (v4167 * v4161)
   t50 = (v4178 >> 0x3c)
   t51 = (v4187 >> 0x20)
   t52 = (v4189 >> (zext<64>(extract<7:0>(v4180)) & 0x3f))
   t53 = (v4196 ^ v4174)
   t54 = (v4212 ^ v4210)
   t55 = (v4214 * v4210)
   t56 = (v4225 >> 0x3c)
   t57 = (v4234 >> 0x20)
   t58 = (v4236 >> (zext<64>(extract<7:0>(v4227)) & 0x3f))
   t59 = (v4203 * v4161)
   t60 = (v4243 ^ v4221)
   t61 = (v4254 * v4210)
   t62 = (v4261 ^ v4250)
   t63 = (v4274 ^ v4272)
   t64 = (v4276 * v4272)
   t65 = (v4287 >> 0x3c)
   t66 = (v4296 >> 0x20)
   t67 = (v4298 >> (zext<64>(extract<7:0>(v4289)) & 0x3f))
   t68 = (v4312 ^ v4265)
   t69 = (v4305 ^ v4283)
   t70 = (v4321 * v4272)
   t71 = (v4328 ^ v4250)
   t72 = (v4339 ^ v4332)
   t73 = (v4046 * v4148)
   t74 = (v4374 - v4348)
   t75 = (v4341 | v4314)
   t76 = concat(0x0, ((v4393 == 1) ? 0x1 : 0x0))
   t77 = (v4399 ^ v4397)
   t78 = (v4401 * v4397)
   t79 = (v4412 >> 0x3c)
   t80 = (v4421 >> 0x20)
   t81 = (v4423 >> (zext<64>(extract<7:0>(v4414)) & 0x3f))
   t82 = (v4430 ^ v4408)
   t83 = (v4450 * v4397)
   t84 = (v4457 ^ v4250)
   t85 = concat(0x0, ((v4485 == 1) ? 0x1 : 0x0))
   t86 = (v4515 ^ v4513)
   t87 = (v4517 * v4513)
   t88 = (v4528 >> 0x3c)
   t89 = (v4537 >> 0x20)
   t90 = (v4539 >> (zext<64>(extract<7:0>(v4530)) & 0x3f))
   t91 = (v4546 ^ v4524)
   t92 = (v4553 * v4513)
   t93 = (v4560 ^ v4250)
   t94 = (v4564 - v4571)
   t95 = (v4587 + v4579)
   t96 = (v4809 - v4601)
   t97 = (v5004 - v4601)
   t98 = (v5069 + v5019)
   t99 = (v5323 - v5315)
  t100 = (v5419 - v4601)
  t101 = (v5458 + v5450)
  t102 = (v5315 + v3061)
  t103 = (v5509 & v4163)
  t104 = (v5511 + v5511)
  t105 = (v5526 + v4163)
  t106 = (v5528 - v5518)
  t107 = (v5530 & v5540)
  t108 = (v5549 >> 0x2a)
  t109 = (v5558 >> 0x29)
  t110 = zext<?>(v5569)
  t111 = zext<?>(v5585)
  t112 = (v5532 & v5540)
  t113 = zext<?>(v5609)
  t114 = zext<?>(v5618)
  t115 = (v5619 << 0x2a)
  t116 = (v5627 | v5594)
  t117 = (v5641 - v5634)
  t118 = (v5651 * v5655)
  t119 = (v5685 + v5560)
  t120 = (v5695 - v5634)
  t121 = (v5746 * v5697)
  t122 = (v5697 - v5657)
  t123 = (v5653 - v5769)
  t124 = -(v5769)
  t125 = (v5769 + v5634)
  t126 = (v5813 - v5634)
  t127 = (v5501 + v5863)
  t128 = (v5865 + 0xa5d2a)
  t129 = (v5919 - v5912)
  t130 = (v5929 - v5912)
  t131 = (v5921 * v5949)
  t132 = (v5931 - v5958)
  t133 = (v5939 + v5958)
  t134 = (v5978 + v5970)
  t135 = (v5753 + v5634)
  t136 = (v6045 & v6055)
  t137 = (v6034 >> 0x27)
  t138 = zext<?>(v6089)
  t139 = zext<?>(v6105)
  t140 = zext<?>(v6129)
  t141 = (v6130 << 0x27)
  t142 = -(v6145)
  t143 = (v6147 + v6138)
  t144 = (v6215 * v6217)
  t145 = (v6188 + v6219)
  t146 = (v6231 - v6223)
  t147 = (v6233 + v6205)
  t148 = (v6207 - v6219)
  t149 = (v6288 + v6280)
  t150 = (v6319 - v6317)
  t151 = (v6321 * v5949)
  t152 = (v6317 + v6329)
  t153 = (v6335 - v6329)
  t154 = (v6382 - v6384)
  t155 = (v6384 + v3061)
  t156 = (v6404 + v6402)
  t157 = (v6439 * v6217)
  t158 = (v6445 * v6217)
  t159 = (v6451 + v6447)
  t160 = (v6473 + v6465)
  t161 = (v5863 + v6487)
  t162 = (v6507 + v6515)
  t163 = (v6531 + v6523)
  t164 = (v6545 + v6515)
  t165 = (v6441 + v2815)
  t166 = (v6621 + v6613)
  t167 = (v6623 + v5867)
  t168 = zext<?>(v7445)
  t169 = zext<?>(v7522)
  t170 = zext<?>(v7599)
  t171 = zext<?>(v7752)
  t172 = zext<?>(v7981)
  t173 = zext<?>(v8020)
  t174 = zext<?>(v8097)
  t175 = zext<?>(v8212)
  t176 = zext<?>(v8251)
  t177 = zext<?>(v8290)
  t178 = (0x20 + v8459)
  t179 = ((v8572 == 1) ? v8574 : v8565)
  t180 = concat(extract<63:8>(v8491), ((v8572 == 1) ? 0x1 : 0x0))
  t181 = concat(0x140400b, ((v8572 == 1) ? 0x1 : 0x0))
  t182 = (v8446 ^ v8612)
  t183 = ((v8626 == 0) ? v8578 : v8612)
  t184 = ((v8626 == 0) ? v8632 : v8630)
  t185 = ((v8626 == 0) ? v8649 : v8647)
  t186 = ((v8626 == 0) ? v8649 : v8653)
  t187 = ((v8626 == 1) ? v8459 : v8504)
  t188 = ((v8626 == 1) ? v8614 : v8506)
  t189 = ((v8626 == 0) ? v8508 : v8665)
  t190 = ((v8685 == 0) ? v8657 : v8614)
  t191 = ((v8685 == 0) ? v8461 : v8669)
  t192 = ((v8685 == 0) ? v8474 : v8508)
  t193 = ((v8685 == 0) ? v8491 : v8673)
  t194 = ((v8707 == 0) ? v8446 : v8695)
  t195 = ((v8716 == 0) ? v8720 : v8718)
  t196 = (v9029 * v9027)
  t197 = (v9035 >> 0x20)
  t198 = (v9044 >> 0x3c)
  t199 = (v9037 >> (zext<64>(extract<7:0>(v9046)) & 0x3f))
  t200 = (v9053 ^ v9031)
  t201 = (v9062 * v9027)
  t202 = (v9069 ^ v9023)
  t203 = (v9025 << 0x30)
  t204 = (v9080 | v8919)
  t205 = (v9094 * v9073)
  t206 = -(v9096)
  t207 = (v9112 * v9073)
  t208 = (v9118 ^ v9023)
  t209 = (v9120 ^ v9114)
  t210 = (v9134 * v9073)
  t211 = (v9140 - v9136)
  t212 = extract<63:56>(v2048)
  t213 = extract<55:48>(v2048)
  t214 = extract<47:40>(v2048)
  t215 = extract<39:32>(v2048)
  t216 = extract<31:24>(v2048)
  t217 = extract<23:16>(v2048)
  t218 = extract<15:8>(v2048)
  t219 = extract<63:56>(v2050)
  t220 = extract<55:48>(v2050)
  t221 = extract<47:40>(v2050)
  t222 = extract<39:32>(v2050)
  t223 = extract<31:24>(v2050)
  t224 = extract<23:16>(v2050)
  t225 = extract<15:8>(v2050)
  t226 = extract<63:56>(v2054)
  t227 = extract<55:48>(v2054)
  t228 = extract<47:40>(v2054)
  t229 = extract<39:32>(v2054)
  t230 = extract<31:24>(v2054)
  t231 = extract<23:16>(v2054)
  t232 = extract<15:8>(v2054)
  t233 = extract<63:56>(v2058)
  t234 = extract<55:48>(v2058)
  t235 = extract<47:40>(v2058)
  t236 = extract<39:32>(v2058)
  t237 = extract<31:24>(v2058)
  t238 = extract<23:16>(v2058)
  t239 = extract<15:8>(v2058)
  t240 = extract<63:56>(v2056)
  t241 = extract<55:48>(v2056)
  t242 = extract<47:40>(v2056)
  t243 = extract<39:32>(v2056)
  t244 = extract<31:24>(v2056)
  t245 = extract<23:16>(v2056)
  t246 = extract<15:8>(v2056)
  t247 = extract<63:56>(v2051)
  t248 = extract<55:48>(v2051)
  t249 = extract<47:40>(v2051)
  t250 = extract<39:32>(v2051)
  t251 = extract<31:24>(v2051)
  t252 = extract<23:16>(v2051)
  t253 = extract<15:8>(v2051)
  t254 = extract<63:56>(v2053)
  t255 = extract<55:48>(v2053)
  t256 = extract<47:40>(v2053)
  t257 = extract<39:32>(v2053)
  t258 = extract<31:24>(v2053)
  t259 = extract<23:16>(v2053)
  t260 = extract<15:8>(v2053)
  t261 = extract<63:56>(v2055)
  t262 = extract<55:48>(v2055)
  t263 = extract<47:40>(v2055)
  t264 = extract<39:32>(v2055)
  t265 = extract<31:24>(v2055)
  t266 = extract<23:16>(v2055)
  t267 = extract<15:8>(v2055)
  t268 = extract<63:56>(v2057)
  t269 = extract<55:48>(v2057)
  t270 = extract<47:40>(v2057)
  t271 = extract<39:32>(v2057)
  t272 = extract<31:24>(v2057)
  t273 = extract<23:16>(v2057)
  t274 = extract<15:8>(v2057)
  t275 = extract<63:56>(v2403)
  t276 = extract<55:48>(v2403)
  t277 = extract<47:40>(v2403)
  t278 = extract<39:32>(v2403)
  t279 = extract<31:24>(v2403)
  t280 = extract<23:16>(v2403)
  t281 = extract<15:8>(v2403)
  t282 = extract<63:56>(v2059)
  t283 = extract<55:48>(v2059)
  t284 = extract<47:40>(v2059)
  t285 = extract<39:32>(v2059)
  t286 = extract<31:24>(v2059)
  t287 = extract<23:16>(v2059)
  t288 = extract<15:8>(v2059)
  t289 = extract<63:56>(v2049)
  t290 = extract<55:48>(v2049)
  t291 = extract<47:40>(v2049)
  t292 = extract<39:32>(v2049)
  t293 = extract<31:24>(v2049)
  t294 = extract<23:16>(v2049)
  t295 = extract<15:8>(v2049)
  t296 = extract<63:56>(v2892)
  t297 = extract<55:48>(v2892)
  t298 = extract<47:40>(v2892)
  t299 = extract<39:32>(v2892)
  t300 = extract<31:24>(v2892)
  t301 = extract<23:16>(v2892)
  t302 = extract<15:8>(v2892)
  t303 = extract<63:56>(v3074)
  t304 = extract<55:48>(v3074)
  t305 = extract<47:40>(v3074)
  t306 = extract<39:32>(v3074)
  t307 = extract<31:24>(v3074)
  t308 = extract<23:16>(v3074)
  t309 = extract<15:8>(v3074)
  t310 = extract<63:56>(v3102)
  t311 = extract<55:48>(v3102)
  t312 = extract<47:40>(v3102)
  t313 = extract<39:32>(v3102)
  t314 = extract<31:24>(v3102)
  t315 = extract<23:16>(v3102)
  t316 = extract<15:8>(v3102)
  t317 = extract<63:56>(v3115)
  t318 = extract<55:48>(v3115)
  t319 = extract<47:40>(v3115)
  t320 = extract<39:32>(v3115)
  t321 = extract<31:24>(v3115)
  t322 = extract<23:16>(v3115)
  t323 = extract<15:8>(v3115)
  t324 = extract<63:56>(v3130)
  t325 = extract<55:48>(v3130)
  t326 = extract<47:40>(v3130)
  t327 = extract<39:32>(v3130)
  t328 = extract<31:24>(v3130)
  t329 = extract<23:16>(v3130)
  t330 = extract<15:8>(v3130)
  t331 = extract<63:56>(v3143)
  t332 = extract<55:48>(v3143)
  t333 = extract<47:40>(v3143)
  t334 = extract<39:32>(v3143)
  t335 = extract<31:24>(v3143)
  t336 = extract<23:16>(v3143)
  t337 = extract<15:8>(v3143)
  t338 = extract<63:56>(v4026)
  t339 = extract<55:48>(v4026)
  t340 = extract<47:40>(v4026)
  t341 = extract<39:32>(v4026)
  t342 = extract<31:24>(v4026)
  t343 = extract<23:16>(v4026)
  t344 = extract<15:8>(v4026)
  t345 = (v4119 - v4126)
  t346 = (extract<31:0>(v4138) & extract<31:0>(v4068))
  t347 = extract<63:56>(v4141)
  t348 = extract<55:48>(v4141)
  t349 = extract<47:40>(v4141)
  t350 = extract<39:32>(v4141)
  t351 = extract<31:24>(v4140)
  t352 = extract<23:16>(v4140)
  t353 = extract<15:8>(v4140)
  t354 = (v4470 - v4477)
  t355 = (extract<31:0>(v5562) & 0xf5857)
  t356 = (v5542 - v5526)
  t357 = (extract<31:0>(v5551) + zext<?>(v5579))
  t358 = (v5542 - v5594)
  t359 = (v5585 - (v5569 + zext<?>(v5603)))
  t360 = (v5609 + 0x27ac2b)
  t361 = extract<63:56>(v5867)
  t362 = extract<55:48>(v5867)
  t363 = extract<47:40>(v5867)
  t364 = extract<39:32>(v5867)
  t365 = extract<31:24>(v5867)
  t366 = extract<23:16>(v5867)
  t367 = extract<15:8>(v5867)
  t368 = extract<63:56>(v5855)
  t369 = extract<55:48>(v5855)
  t370 = extract<47:40>(v5855)
  t371 = extract<39:32>(v5855)
  t372 = extract<31:24>(v5855)
  t373 = extract<23:16>(v5855)
  t374 = extract<15:8>(v5855)
  t375 = extract<63:56>(v5992)
  t376 = extract<55:48>(v5992)
  t377 = extract<47:40>(v5992)
  t378 = extract<39:32>(v5992)
  t379 = extract<31:24>(v5992)
  t380 = extract<23:16>(v5992)
  t381 = extract<15:8>(v5992)
  t382 = extract<63:56>(v6011)
  t383 = extract<55:48>(v6011)
  t384 = extract<47:40>(v6011)
  t385 = extract<39:32>(v6011)
  t386 = extract<31:24>(v6011)
  t387 = extract<23:16>(v6011)
  t388 = extract<15:8>(v6011)
  t389 = extract<31:0>(v6073)
  t390 = (extract<31:0>(v6073) + zext<?>(v6099))
  t391 = (v6105 - (v6089 + zext<?>(v6123)))
  t392 = extract<63:56>(v6167)
  t393 = extract<55:48>(v6167)
  t394 = extract<47:40>(v6167)
  t395 = extract<39:32>(v6167)
  t396 = extract<31:24>(v6167)
  t397 = extract<23:16>(v6167)
  t398 = extract<15:8>(v6167)
  t399 = extract<63:56>(v6298)
  t400 = extract<55:48>(v6298)
  t401 = extract<47:40>(v6298)
  t402 = extract<39:32>(v6298)
  t403 = extract<31:24>(v6298)
  t404 = extract<23:16>(v6298)
  t405 = extract<15:8>(v6298)
  t406 = extract<63:56>(v6363)
  t407 = extract<55:48>(v6363)
  t408 = extract<47:40>(v6363)
  t409 = extract<39:32>(v6363)
  t410 = extract<31:24>(v6363)
  t411 = extract<23:16>(v6363)
  t412 = extract<15:8>(v6363)
  t413 = extract<63:56>(v6420)
  t414 = extract<55:48>(v6420)
  t415 = extract<47:40>(v6420)
  t416 = extract<39:32>(v6420)
  t417 = extract<31:24>(v6420)
  t418 = extract<23:16>(v6420)
  t419 = extract<15:8>(v6420)
  t420 = extract<63:56>(v6665)
  t421 = extract<55:48>(v6665)
  t422 = extract<47:40>(v6665)
  t423 = extract<39:32>(v6665)
  t424 = extract<31:24>(v6665)
  t425 = extract<23:16>(v6665)
  t426 = extract<15:8>(v6665)
  t427 = extract<63:56>(v6671)
  t428 = extract<55:48>(v6671)
  t429 = extract<47:40>(v6671)
  t430 = extract<39:32>(v6671)
  t431 = extract<31:24>(v6671)
  t432 = extract<23:16>(v6671)
  t433 = extract<15:8>(v6671)
  t434 = extract<63:56>(v6677)
  t435 = extract<55:48>(v6677)
  t436 = extract<47:40>(v6677)
  t437 = extract<39:32>(v6677)
  t438 = extract<31:24>(v6677)
  t439 = extract<23:16>(v6677)
  t440 = extract<15:8>(v6677)
  t441 = extract<63:56>(v6685)
  t442 = extract<55:48>(v6685)
  t443 = extract<47:40>(v6685)
  t444 = extract<39:32>(v6685)
  t445 = extract<31:24>(v6685)
  t446 = extract<23:16>(v6685)
  t447 = extract<15:8>(v6685)
  t448 = extract<63:56>(v6697)
  t449 = extract<55:48>(v6697)
  t450 = extract<47:40>(v6697)
  t451 = extract<39:32>(v6697)
  t452 = extract<31:24>(v6697)
  t453 = extract<23:16>(v6697)
  t454 = extract<15:8>(v6697)
  t455 = extract<63:56>(v6965)
  t456 = extract<55:48>(v6965)
  t457 = extract<47:40>(v6965)
  t458 = extract<39:32>(v6965)
  t459 = extract<31:24>(v6965)
  t460 = extract<23:16>(v6965)
  t461 = extract<15:8>(v6965)
  t462 = extract<63:56>(v7012)
  t463 = extract<55:48>(v7012)
  t464 = extract<47:40>(v7012)
  t465 = extract<39:32>(v7012)
  t466 = extract<31:24>(v7012)
  t467 = extract<23:16>(v7012)
  t468 = extract<15:8>(v7012)
  t469 = extract<63:56>(v6715)
  t470 = extract<55:48>(v6715)
  t471 = extract<47:40>(v6715)
  t472 = extract<39:32>(v6715)
  t473 = extract<31:24>(v6715)
  t474 = extract<23:16>(v6715)
  t475 = extract<15:8>(v6715)
  t476 = extract<63:56>(v6695)
  t477 = extract<55:48>(v6695)
  t478 = extract<47:40>(v6695)
  t479 = extract<39:32>(v6695)
  t480 = extract<31:24>(v6695)
  t481 = extract<23:16>(v6695)
  t482 = extract<15:8>(v6695)
  t483 = extract<63:56>(v7090)
  t484 = extract<55:48>(v7090)
  t485 = extract<47:40>(v7090)
  t486 = extract<39:32>(v7090)
  t487 = extract<31:24>(v7090)
  t488 = extract<23:16>(v7090)
  t489 = extract<15:8>(v7090)
  t490 = extract<63:56>(v6699)
  t491 = extract<55:48>(v6699)
  t492 = extract<47:40>(v6699)
  t493 = extract<39:32>(v6699)
  t494 = extract<31:24>(v6699)
  t495 = extract<23:16>(v6699)
  t496 = extract<15:8>(v6699)
  t497 = extract<63:56>(v6701)
  t498 = extract<55:48>(v6701)
  t499 = extract<47:40>(v6701)
  t500 = extract<39:32>(v6701)
  t501 = extract<31:24>(v6701)
  t502 = extract<23:16>(v6701)
  t503 = extract<15:8>(v6701)
  t504 = extract<63:56>(v6707)
  t505 = extract<55:48>(v6707)
  t506 = extract<47:40>(v6707)
  t507 = extract<39:32>(v6707)
  t508 = extract<31:24>(v6707)
  t509 = extract<23:16>(v6707)
  t510 = extract<15:8>(v6707)
  t511 = extract<63:56>(v7087)
  t512 = extract<55:48>(v7087)
  t513 = extract<47:40>(v7087)
  t514 = extract<39:32>(v7087)
  t515 = extract<31:24>(v7087)
  t516 = extract<23:16>(v7087)
  t517 = extract<15:8>(v7087)
  t518 = extract<63:56>(v6717)
  t519 = extract<55:48>(v6717)
  t520 = extract<47:40>(v6717)
  t521 = extract<39:32>(v6717)
  t522 = extract<31:24>(v6717)
  t523 = extract<23:16>(v6717)
  t524 = extract<15:8>(v6717)
  t525 = extract<63:56>(v6721)
  t526 = extract<55:48>(v6721)
  t527 = extract<47:40>(v6721)
  t528 = extract<39:32>(v6721)
  t529 = extract<31:24>(v6721)
  t530 = extract<23:16>(v6721)
  t531 = extract<15:8>(v6721)
  t532 = concat(v6778, v6779, v6780, v6781, v6782, v6783, v6784, v6785, v6759, v6760, v6761, v6762, v6763, v6764, v6765, v6766)
  t533 = concat(v6808, v6809, v6810, v6811, v6812, v6813, v6814, v6815, v6789, v6790, v6791, v6792, v6793, v6794, v6795, v6796)
  t534 = concat(v6849, v6850, v6851, v6852, v6853, v6854, v6855, v6856, v6838, v6839, v6840, v6841, v6842, v6843, v6844, v6845)
  t535 = concat(v6955, v6956, v6957, v6958, v6959, v6960, v6961, v6962, v6917, v6918, v6919, v6920, v6921, v6922, v6923, v6924)
  t536 = concat(v7145, v7146, v7147, v7148, v7149, v7150, v7151, v7152, v7134, v7135, v7136, v7137, v7138, v7139, v7140, v7141)
  t537 = concat(v7167, v7168, v7169, v7170, v7171, v7172, v7173, v7174, v7156, v7157, v7158, v7159, v7160, v7161, v7162, v7163)
  t538 = concat(v7208, v7209, v7210, v7211, v7212, v7213, v7214, v7215, v7189, v7190, v7191, v7192, v7193, v7194, v7195, v7196)
  t539 = concat(v7268, v7269, v7270, v7271, v7272, v7273, v7274, v7275, v7249, v7250, v7251, v7252, v7253, v7254, v7255, v7256)
  t540 = concat(v7298, v7299, v7300, v7301, v7302, v7303, v7304, v7305, v7279, v7280, v7281, v7282, v7283, v7284, v7285, v7286)
  t541 = concat(v7309, v7310, v7311, v7312, v7313, v7314, v7315, v7316, v7290, v7291, v7292, v7293, v7294, v7295, v7296, v7297)
  t542 = extract<63:56>(v8446)
  t543 = extract<55:48>(v8446)
  t544 = extract<47:40>(v8446)
  t545 = extract<39:32>(v8446)
  t546 = extract<31:24>(v8446)
  t547 = extract<23:16>(v8446)
  t548 = extract<15:8>(v8446)
  t549 = extract<63:56>(v8461)
  t550 = extract<55:48>(v8461)
  t551 = extract<47:40>(v8461)
  t552 = extract<39:32>(v8461)
  t553 = extract<31:24>(v8461)
  t554 = extract<23:16>(v8461)
  t555 = extract<15:8>(v8461)
  t556 = extract<63:56>(v8474)
  t557 = extract<55:48>(v8474)
  t558 = extract<47:40>(v8474)
  t559 = extract<39:32>(v8474)
  t560 = extract<31:24>(v8474)
  t561 = extract<23:16>(v8474)
  t562 = extract<15:8>(v8474)
  t563 = extract<63:56>(v8491)
  t564 = extract<55:48>(v8491)
  t565 = extract<47:40>(v8491)
  t566 = extract<39:32>(v8491)
  t567 = extract<31:24>(v8491)
  t568 = extract<23:16>(v8491)
  t569 = extract<15:8>(v8491)
  t570 = extract<63:56>(v8506)
  t571 = extract<55:48>(v8506)
  t572 = extract<47:40>(v8506)
  t573 = extract<39:32>(v8506)
  t574 = extract<31:24>(v8506)
  t575 = extract<23:16>(v8506)
  t576 = extract<15:8>(v8506)
  t577 = extract<63:56>(v8504)
  t578 = extract<55:48>(v8504)
  t579 = extract<47:40>(v8504)
  t580 = extract<39:32>(v8504)
  t581 = extract<31:24>(v8504)
  t582 = extract<23:16>(v8504)
  t583 = extract<15:8>(v8504)
  t584 = ((v8572 == 1) ? 0x1 : 0x0)
  t585 = extract<63:56>(v8634)
  t586 = extract<55:48>(v8634)
  t587 = extract<47:40>(v8634)
  t588 = extract<39:32>(v8634)
  t589 = extract<31:24>(v8634)
  t590 = extract<23:16>(v8634)
  t591 = extract<15:8>(v8634)
  t592 = extract<63:56>(v8709)
  t593 = extract<55:48>(v8709)
  t594 = extract<47:40>(v8709)
  t595 = extract<39:32>(v8709)
  t596 = extract<31:24>(v8709)
  t597 = extract<23:16>(v8709)
  t598 = extract<15:8>(v8709)
  t599 = extract<63:56>(v8687)
  t600 = extract<55:48>(v8687)
  t601 = extract<47:40>(v8687)
  t602 = extract<39:32>(v8687)
  t603 = extract<31:24>(v8687)
  t604 = extract<23:16>(v8687)
  t605 = extract<15:8>(v8687)
  t606 = extract<63:56>(v8689)
  t607 = extract<55:48>(v8689)
  t608 = extract<47:40>(v8689)
  t609 = extract<39:32>(v8689)
  t610 = extract<31:24>(v8689)
  t611 = extract<23:16>(v8689)
  t612 = extract<15:8>(v8689)
  t613 = extract<63:56>(v8691)
  t614 = extract<55:48>(v8691)
  t615 = extract<47:40>(v8691)
  t616 = extract<39:32>(v8691)
  t617 = extract<31:24>(v8691)
  t618 = extract<23:16>(v8691)
  t619 = extract<15:8>(v8691)
  t620 = extract<63:56>(v8693)
  t621 = extract<55:48>(v8693)
  t622 = extract<47:40>(v8693)
  t623 = extract<39:32>(v8693)
  t624 = extract<31:24>(v8693)
  t625 = extract<23:16>(v8693)
  t626 = extract<15:8>(v8693)
  t627 = extract<63:56>(v8628)
  t628 = extract<55:48>(v8628)
  t629 = extract<47:40>(v8628)
  t630 = extract<39:32>(v8628)
  t631 = extract<31:24>(v8628)
  t632 = extract<23:16>(v8628)
  t633 = extract<15:8>(v8628)
  t634 = extract<63:56>(v8659)
  t635 = extract<55:48>(v8659)
  t636 = extract<47:40>(v8659)
  t637 = extract<39:32>(v8659)
  t638 = extract<31:24>(v8659)
  t639 = extract<23:16>(v8659)
  t640 = extract<15:8>(v8659)
  t641 = extract<63:56>(v8663)
  t642 = extract<55:48>(v8663)
  t643 = extract<47:40>(v8663)
  t644 = extract<39:32>(v8663)
  t645 = extract<31:24>(v8663)
  t646 = extract<23:16>(v8663)
  t647 = extract<15:8>(v8663)
  t648 = extract<63:56>(v8667)
  t649 = extract<55:48>(v8667)
  t650 = extract<47:40>(v8667)
  t651 = extract<39:32>(v8667)
  t652 = extract<31:24>(v8667)
  t653 = extract<23:16>(v8667)
  t654 = extract<15:8>(v8667)
  t655 = extract<63:56>(v8901)
  t656 = extract<55:48>(v8901)
  t657 = extract<47:40>(v8901)
  t658 = extract<39:32>(v8901)
  t659 = extract<31:24>(v8901)
  t660 = extract<23:16>(v8901)
  t661 = extract<15:8>(v8901)
  t662 = extract<63:56>(v8909)
  t663 = extract<55:48>(v8909)
  t664 = extract<47:40>(v8909)
  t665 = extract<39:32>(v8909)
  t666 = extract<31:24>(v8909)
  t667 = extract<23:16>(v8909)
  t668 = extract<15:8>(v8909)
  t669 = extract<63:56>(v8941)
  t670 = extract<55:48>(v8941)
  t671 = extract<47:40>(v8941)
  t672 = extract<39:32>(v8941)
  t673 = extract<31:24>(v8941)
  t674 = extract<23:16>(v8941)
  t675 = extract<15:8>(v8941)
  t676 = extract<63:56>(v8939)
  t677 = extract<55:48>(v8939)
  t678 = extract<47:40>(v8939)
  t679 = extract<39:32>(v8939)
  t680 = extract<31:24>(v8939)
  t681 = extract<23:16>(v8939)
  t682 = extract<15:8>(v8939)
  t683 = extract<7:0>(v9087)
  t684 = (0x2 * extract<7:0>(v9087))
  t685 = (0x3 * extract<7:0>(v9087))
  t686 = (0x4 * extract<7:0>(v9087))
  t687 = (0x5 * extract<7:0>(v9087))
  t688 = (0x6 * extract<7:0>(v9087))
  t689 = (0x7 * extract<7:0>(v9087))
  t690 = (0x8 * extract<7:0>(v9087))
  t691 = (0x9 * extract<7:0>(v9087))
  t692 = (0xa * extract<7:0>(v9087))
  t693 = (0xb * extract<7:0>(v9087))
  t694 = (0xc * extract<7:0>(v9087))
  t695 = (0xd * extract<7:0>(v9087))
  t696 = (0xe * extract<7:0>(v9087))
  t697 = (0xf * extract<7:0>(v9087))
  t698 = (0x10 * extract<7:0>(v9087))
  t699 = (0x11 * extract<7:0>(v9087))
  t700 = (0x12 * extract<7:0>(v9087))
  t701 = (0x13 * extract<7:0>(v9087))
  t702 = (0x14 * extract<7:0>(v9087))
  t703 = (0x15 * extract<7:0>(v9087))
  t704 = (0x16 * extract<7:0>(v9087))
  t705 = (0x17 * extract<7:0>(v9087))
  t706 = (0x18 * extract<7:0>(v9087))
  t707 = (0x19 * extract<7:0>(v9087))
  t708 = (0x1a * extract<7:0>(v9087))
  t709 = (0x1b * extract<7:0>(v9087))
  t710 = (0x1c * extract<7:0>(v9087))
  t711 = (0x1d * extract<7:0>(v9087))
  t712 = (0x1e * extract<7:0>(v9087))
  t713 = (0x1f * extract<7:0>(v9087))
  t714 = (0x20 * extract<7:0>(v9087))
  t715 = (0x21 * extract<7:0>(v9087))
  t716 = (0x22 * extract<7:0>(v9087))
  t717 = (0x23 * extract<7:0>(v9087))
  t718 = (0x24 * extract<7:0>(v9087))
  t719 = (0x25 * extract<7:0>(v9087))
  t720 = (0x26 * extract<7:0>(v9087))
  t721 = (0x27 * extract<7:0>(v9087))
  t722 = (0x28 * extract<7:0>(v9087))
  t723 = (0x29 * extract<7:0>(v9087))
  t724 = (0x2a * extract<7:0>(v9087))
  t725 = (0x2b * extract<7:0>(v9087))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14100d40c: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1400e47f5: mov rbp, rsp
    rbp = v2770;

    // 0x1400e47ff: mov r9, qword ptr [r12 + 0xa8]
    r9 = v2315;

    // 0x1400e4807: mov r8, qword ptr [r12 + 0x198]
    r8 = v2731;

    // 0x1400e4823: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2390;

    // 0x1400e486b: mov rdi, qword ptr [r12 + 0x30]
    rdi = v2050;

    // 0x1400e4870: add rdi, rdx
    rdi = t1;

    // 0x1400e48fb: add r15, rsi
    r15 = v2944;

    // 0x1400e48fe: mov rsi, qword ptr [r12]
    rsi = v2710;

    // 0x1400e4906: mov rsi, qword ptr [r12 + 8]
    rsi = v2048;

    // 0x1400e4918: mov r11, qword ptr [r12 + 0x50]
    r11 = v2054;

    // 0x1400e491d: mov rsi, qword ptr [r12 + 0x88]
    rsi = v2058;

    // 0x1400e4929: mov rsi, qword ptr [r12 + 0xe8]
    rsi = v2051;

    // 0x1400e4938: mov rdi, qword ptr [r12 + 0xf0]
    rdi = v2406;

    // 0x1400e4940: mov rsi, qword ptr [r12 + 0x150]
    rsi = v2403;

    // 0x1400e494f: mov rsi, qword ptr [r12 + 0x170]
    rsi = v2049;

    // 0x1400e499f: sub rax, rcx
    rax = v3232;

    // 0x1400e49b2: add r15, rcx
    r15 = v3258;

    // 0x1400e49bd: add r15, rdx
    r15 = v3266;

    // 0x1400e49c5: mov r8, rdi
    r8 = v3128;

    // 0x1400e49c8: mov r10, rdi
    r10 = v3128;

    // 0x1400e49d5: mov r12, rdi
    r12 = v3128;

    // 0x1400e49ea: mov rcx, rsi
    rcx = v3348;

    // 0x1400e49f8: mov rax, rdx
    rax = v3361;

    // 0x1400e4a06: add rax, rbx
    rax = v3374;

    // 0x1400e4a09: mov r14, rax
    r14 = v3378;

    // 0x1400e4a0c: add rax, rcx
    rax = v3354;

    // 0x1400e4a2c: add rcx, rcx
    rcx = v3414;

    // 0x1400e4a39: add rax, rdi
    rax = v3429;

    // 0x1400e4a3c: mov rdi, rax
    rdi = v3431;

    // 0x1400e4a3f: sub rax, rcx
    rax = v3431;

    // 0x1400e4a77: mov r8, qword ptr [rbp - 0x30]
    r8 = v2794;

    // 0x1400e4a8b: mov r12, r9
    r12 = v3405;

    // 0x1400e4ae4: mov rax, qword ptr [rbp - 0x70]
    rax = v2815;

    // 0x1400e4aeb: mov rcx, r12
    rcx = v3669;

    // 0x1400e4b0b: mov r12, r8
    r12 = v3516;

    // 0x1400e4b11: mov rbx, qword ptr [rbp - 0x18]
    rbx = v2968;

    // 0x1400e4b19: sub rcx, rsi
    rcx = v3728;

    // 0x1400e4b29: add rsi, rax
    rsi = v3689;

    // 0x1400e4b3d: add rax, rdx
    rax = v3770;

    // 0x1400e4b4a: mov rsi, r11
    rsi = v3100;

    // 0x1400e4b4d: xor rsi, rdx
    rsi = t2;

    // 0x1400e4b50: imul rsi, rdx
    rsi = t3;

    // 0x1400e4b54: mov rcx, rsi
    rcx = v3801;

    // 0x1400e4b57: shr rcx, 0x3c
    rcx = t4;

    // 0x1400e4b5b: mov r14, rsi
    r14 = v3801;

    // 0x1400e4b5e: shr r14, 0x20
    r14 = t5;

    // 0x1400e4b62: shr r14, cl
    r14 = t6;

    // 0x1400e4b6f: mov r9, r11
    r9 = v3100;

    // 0x1400e4b72: xor r9, rdi
    r9 = t7;

    // 0x1400e4b75: imul r9, rdi
    r9 = t8;

    // 0x1400e4b79: mov rcx, r9
    rcx = v3841;

    // 0x1400e4b7c: shr rcx, 0x3c
    rcx = t9;

    // 0x1400e4b80: mov r10, r9
    r10 = v3841;

    // 0x1400e4b83: shr r10, 0x20
    r10 = t10;

    // 0x1400e4b87: shr r10, cl
    r10 = t11;

    // 0x1400e4b8a: xor r14, rsi
    r14 = t12;

    // 0x1400e4b8d: imul r14, rdx
    r14 = t13;

    // 0x1400e4b91: xor r10, r9
    r10 = t14;

    // 0x1400e4b94: imul r10, rdi
    r10 = t15;

    // 0x1400e4ba2: mov rdi, r11
    rdi = v3100;

    // 0x1400e4ba5: xor rdi, rsi
    rdi = t16;

    // 0x1400e4ba8: imul rdi, rsi
    rdi = t17;

    // 0x1400e4bac: mov rcx, rdi
    rcx = v3903;

    // 0x1400e4baf: shr rcx, 0x3c
    rcx = t18;

    // 0x1400e4bb3: mov rdx, rdi
    rdx = v3903;

    // 0x1400e4bb6: shr rdx, 0x20
    rdx = t19;

    // 0x1400e4bba: shr rdx, cl
    rdx = t20;

    // 0x1400e4bbd: xor rdx, rdi
    rdx = t21;

    // 0x1400e4bc0: imul rdx, rsi
    rdx = t22;

    // 0x1400e4bc4: xor rdx, r14
    rdx = t23;

    // 0x1400e4bd1: mov rdi, r11
    rdi = v3100;

    // 0x1400e4bd4: xor rdi, rsi
    rdi = t24;

    // 0x1400e4bd7: imul rdi, rsi
    rdi = t25;

    // 0x1400e4bdb: mov rcx, rdi
    rcx = v3961;

    // 0x1400e4bde: shr rcx, 0x3c
    rcx = t26;

    // 0x1400e4be2: mov r9, rdi
    r9 = v3961;

    // 0x1400e4be5: shr r9, 0x20
    r9 = t27;

    // 0x1400e4be9: shr r9, cl
    r9 = t28;

    // 0x1400e4bf6: xor rcx, rdx
    rcx = t29;

    // 0x1400e4bf9: xor r9, rdi
    r9 = t30;

    // 0x1400e4bfc: imul r9, rsi
    r9 = t31;

    // 0x1400e4c00: xor r9, r14
    r9 = t32;

    // 0x1400e4c0d: xor rdi, r9
    rdi = t33;

    // 0x1400e4c10: xor r10, r14
    r10 = t34;

    // 0x1400e4c24: add rdx, r10
    rdx = t35;

    // 0x1400e4c29: or rdi, rcx
    rdi = t36;

    // 0x1400e4c2c: sete sil
    rsi = t37;

    // 0x1400e4c3a: xor r11, rdi
    r11 = t38;

    // 0x1400e4c3d: imul r11, rdi
    r11 = t39;

    // 0x1400e4c41: mov rcx, r11
    rcx = v4079;

    // 0x1400e4c44: shr rcx, 0x3c
    rcx = t40;

    // 0x1400e4c48: mov r9, r11
    r9 = v4079;

    // 0x1400e4c4b: shr r9, 0x20
    r9 = t41;

    // 0x1400e4c4f: shr r9, cl
    r9 = t42;

    // 0x1400e4c52: xor r9, r11
    r9 = t43;

    // 0x1400e4c55: imul r9, rdi
    r9 = t44;

    // 0x1400e4c59: xor r9, r14
    r9 = t45;

    // 0x1400e4c6e: sete cl
    rcx = t46;

    // 0x1400e4c71: and ecx, esi
    rcx = t47;

    // 0x1400e4c73: mov r11, rcx
    r11 = v4141;

    // 0x1400e4c84: mov r13, qword ptr [rbp - 0x78]
    r13 = v3102;

    // 0x1400e4c88: mov r8, r13
    r8 = v4163;

    // 0x1400e4c8b: xor r8, rdi
    r8 = t48;

    // 0x1400e4c8e: imul r8, rdi
    r8 = t49;

    // 0x1400e4c92: mov rcx, r8
    rcx = v4174;

    // 0x1400e4c95: shr rcx, 0x3c
    rcx = t50;

    // 0x1400e4c99: mov rsi, r8
    rsi = v4174;

    // 0x1400e4c9c: shr rsi, 0x20
    rsi = t51;

    // 0x1400e4ca0: shr rsi, cl
    rsi = t52;

    // 0x1400e4ca3: xor rsi, r8
    rsi = t53;

    // 0x1400e4cb0: mov r9, r13
    r9 = v4163;

    // 0x1400e4cb3: xor r9, r8
    r9 = t54;

    // 0x1400e4cb6: imul r9, r8
    r9 = t55;

    // 0x1400e4cba: mov rcx, r9
    rcx = v4221;

    // 0x1400e4cbd: shr rcx, 0x3c
    rcx = t56;

    // 0x1400e4cc1: mov r10, r9
    r10 = v4221;

    // 0x1400e4cc4: shr r10, 0x20
    r10 = t57;

    // 0x1400e4cc8: shr r10, cl
    r10 = t58;

    // 0x1400e4ccb: imul rsi, rdi
    rsi = t59;

    // 0x1400e4ccf: xor r10, r9
    r10 = t60;

    // 0x1400e4cd2: imul r10, r8
    r10 = t61;

    // 0x1400e4cd6: xor r10, rsi
    r10 = t62;

    // 0x1400e4ce3: mov r8, r13
    r8 = v4163;

    // 0x1400e4ce6: xor r8, rdi
    r8 = t63;

    // 0x1400e4ce9: imul r8, rdi
    r8 = t64;

    // 0x1400e4ced: mov rcx, r8
    rcx = v4283;

    // 0x1400e4cf0: shr rcx, 0x3c
    rcx = t65;

    // 0x1400e4cf4: mov r9, r8
    r9 = v4283;

    // 0x1400e4cf7: shr r9, 0x20
    r9 = t66;

    // 0x1400e4cfb: shr r9, cl
    r9 = t67;

    // 0x1400e4d08: xor rcx, r10
    rcx = t68;

    // 0x1400e4d0b: xor r9, r8
    r9 = t69;

    // 0x1400e4d0e: imul r9, rdi
    r9 = t70;

    // 0x1400e4d12: xor r9, rsi
    r9 = t71;

    // 0x1400e4d1f: xor rdi, r9
    rdi = t72;

    // 0x1400e4d22: imul rdx, r11
    rdx = t73;

    // 0x1400e4d29: mov r10, rbx
    r10 = v3736;

    // 0x1400e4d3d: sub r11, rdx
    r11 = t74;

    // 0x1400e4d44: or rdi, rcx
    rdi = t75;

    // 0x1400e4d47: sete bl
    rbx = t76;

    // 0x1400e4d54: mov r8, r13
    r8 = v4163;

    // 0x1400e4d57: xor r8, rdi
    r8 = t77;

    // 0x1400e4d5a: imul r8, rdi
    r8 = t78;

    // 0x1400e4d5e: mov rcx, r8
    rcx = v4408;

    // 0x1400e4d61: shr rcx, 0x3c
    rcx = t79;

    // 0x1400e4d65: mov r9, r8
    r9 = v4408;

    // 0x1400e4d68: shr r9, 0x20
    r9 = t80;

    // 0x1400e4d6c: shr r9, cl
    r9 = t81;

    // 0x1400e4d7d: xor r9, r8
    r9 = t82;

    // 0x1400e4d80: imul r9, rdi
    r9 = t83;

    // 0x1400e4d84: mov rdi, r10
    rdi = v4354;

    // 0x1400e4d8a: xor r9, rsi
    r9 = t84;

    // 0x1400e4d9f: sete cl
    rcx = t85;

    // 0x1400e4da8: mov r9, rcx
    r9 = v4493;

    // 0x1400e4db9: mov rdi, r13
    rdi = v4163;

    // 0x1400e4dbc: xor rdi, rax
    rdi = t86;

    // 0x1400e4dbf: imul rdi, rax
    rdi = t87;

    // 0x1400e4dc3: mov rcx, rdi
    rcx = v4524;

    // 0x1400e4dc6: shr rcx, 0x3c
    rcx = t88;

    // 0x1400e4dca: mov r8, rdi
    r8 = v4524;

    // 0x1400e4dcd: shr r8, 0x20
    r8 = t89;

    // 0x1400e4dd1: shr r8, cl
    r8 = t90;

    // 0x1400e4dd4: xor r8, rdi
    r8 = t91;

    // 0x1400e4dd7: imul r8, rax
    r8 = t92;

    // 0x1400e4ddb: xor r8, rsi
    r8 = t93;

    // 0x1400e4dde: add r11, rdx
    r11 = v4348;

    // 0x1400e4de1: sub r8, r11
    r8 = t94;

    // 0x1400e4dee: add r14, r8
    r14 = t95;

    // 0x1400e4df5: add r14, r11
    r14 = v4571;

    // 0x1400e4e02: mov r10, qword ptr [rbp - 0x40]
    r10 = v3128;

    // 0x1400e4e06: mov rdi, r10
    rdi = v4611;

    // 0x1400e4e09: xor rdi, rsi
    rdi = v4609;

    // 0x1400e4e10: mov rcx, rdi
    rcx = v4622;

    // 0x1400e4e17: mov rdx, rdi
    rdx = v4622;

    // 0x1400e4e2b: mov r9, r10
    r9 = v4611;

    // 0x1400e4e2e: mov r15, r10
    r15 = v4611;

    // 0x1400e4e31: xor r9, r8
    r9 = v4651;

    // 0x1400e4e38: mov rcx, r9
    rcx = v4664;

    // 0x1400e4e3f: mov r10, r9
    r10 = v4664;

    // 0x1400e4e71: mov r8, r15
    r8 = v4655;

    // 0x1400e4e74: xor r8, rdi
    r8 = v4731;

    // 0x1400e4e7b: mov rcx, r8
    rcx = v4742;

    // 0x1400e4e82: mov r9, r8
    r9 = v4742;

    // 0x1400e4ea6: mov r11, qword ptr [rbp - 0x10]
    r11 = v3040;

    // 0x1400e4eb7: sub rdi, r14
    rdi = t96;

    // 0x1400e4ed7: mov r9, r15
    r9 = v4655;

    // 0x1400e4eda: xor r9, rsi
    r9 = v4845;

    // 0x1400e4ee1: mov rcx, r9
    rcx = v4856;

    // 0x1400e4ee8: mov r10, r9
    r10 = v4856;

    // 0x1400e4f12: mov r11, rsi
    r11 = v4927;

    // 0x1400e4f1f: mov r10, r15
    r10 = v4655;

    // 0x1400e4f22: xor r10, r9
    r10 = v4931;

    // 0x1400e4f29: mov rcx, r10
    rcx = v4942;

    // 0x1400e4f30: mov rsi, r10
    rsi = v4942;

    // 0x1400e4f41: mov rbx, r11
    rbx = v4973;

    // 0x1400e4f52: sub rsi, r14
    rsi = t97;

    // 0x1400e4f55: sub rsi, rdi
    rsi = v5011;

    // 0x1400e4f62: mov rax, qword ptr [rbp - 0x58]
    rax = v3087;

    // 0x1400e4f66: mov r9, rax
    r9 = v5029;

    // 0x1400e4f70: mov rcx, r9
    rcx = v5040;

    // 0x1400e4f77: mov r15, r9
    r15 = v5040;

    // 0x1400e4f8b: add r8, rsi
    r8 = t98;

    // 0x1400e4f9f: mov rsi, rax
    rsi = v5029;

    // 0x1400e4fa9: mov rcx, rsi
    rcx = v5101;

    // 0x1400e4fb0: mov r9, rsi
    r9 = v5101;

    // 0x1400e4fb7: shr r9, cl
    r9 = v5116;

    // 0x1400e4fdb: mov r10, rax
    r10 = v5029;

    // 0x1400e4fe5: mov rcx, r10
    rcx = v5168;

    // 0x1400e4fec: mov rsi, r10
    rsi = v5168;

    // 0x1400e500a: mov r10, rax
    r10 = v5029;

    // 0x1400e5014: mov rcx, r10
    rcx = v5226;

    // 0x1400e501b: mov r11, r10
    r11 = v5226;

    // 0x1400e5050: mov rsi, qword ptr [rbp - 0x20]
    rsi = v2813;

    // 0x1400e505d: add r12, r14
    r12 = v4601;

    // 0x1400e506a: sub rdx, r12
    rdx = t99;

    // 0x1400e5086: mov rsi, rcx
    rsi = v5361;

    // 0x1400e509a: mov rcx, rax
    rcx = v5379;

    // 0x1400e50a1: mov r11, rax
    r11 = v5379;

    // 0x1400e50a8: shr r11, cl
    r11 = v5394;

    // 0x1400e50b5: sub r11, r14
    r11 = t100;

    // 0x1400e50b8: sub r11, rdi
    r11 = v5426;

    // 0x1400e50bb: sub r11, r8
    r11 = v5434;

    // 0x1400e50be: sub r11, rdx
    r11 = v5442;

    // 0x1400e50cb: add rax, r11
    rax = t101;

    // 0x1400e50ce: add r12, qword ptr [rbp - 0x68]
    r12 = t102;

    // 0x1400e50d2: add r12, rdx
    r12 = v5468;

    // 0x1400e50d9: mov r11, rsi
    r11 = v5368;

    // 0x1400e50e0: add r12, rax
    r12 = v5476;

    // 0x1400e50ed: and rax, r13
    rax = t103;

    // 0x1400e50f0: add rax, rax
    rax = t104;

    // 0x1400e50fd: lea rcx, [rdx + r13]
    rcx = t105;

    // 0x1400e5101: mov rdi, rcx
    rdi = v5528;

    // 0x1400e5104: sub rcx, rax
    rcx = t106;

    // 0x1400e5111: and rdi, r8
    rdi = t107;

    // 0x1400e5114: mov rsi, r13
    rsi = v4163;

    // 0x1400e5117: shr rsi, 0x2a
    rsi = t108;

    // 0x1400e511b: mov r9, r13
    r9 = v4163;

    // 0x1400e511e: mov rax, r13
    rax = v4163;

    // 0x1400e5121: shr r9, 0x29
    r9 = t109;

    // 0x1400e5125: and r9d, 0xf5857
    r9 = t110;

    // 0x1400e512f: adc esi, 0
    rsi = t111;

    // 0x1400e5132: and rcx, r8
    rcx = t112;

    // 0x1400e5138: sbb esi, r9d
    rsi = t113;

    // 0x1400e513b: add esi, 0x27ac2b
    rsi = t114;

    // 0x1400e5141: shl rsi, 0x2a
    rsi = t115;

    // 0x1400e5145: or rsi, rcx
    rsi = t116;

    // 0x1400e5148: mov rdx, qword ptr [rbp - 8]
    rdx = v3074;

    // 0x1400e514c: sub rdx, rsi
    rdx = t117;

    // 0x1400e514f: mov rcx, rdx
    rcx = v5643;

    // 0x1400e5152: mov r13, rdx
    r13 = v5643;

    // 0x1400e5155: mov rdi, qword ptr [rbp - 0x50]
    rdi = v4141;

    // 0x1400e5159: imul rcx, rdi
    rcx = t118;

    // 0x1400e515d: mov r10, qword ptr [rbp - 0x80]
    r10 = v4493;

    // 0x1400e5161: mov rdx, r10
    rdx = v5661;

    // 0x1400e5164: mov r9, qword ptr [rbp - 0x48]
    r9 = v4356;

    // 0x1400e5168: or rdx, r9
    rdx = v5665;

    // 0x1400e516f: mov r14, qword ptr [rbp - 0x28]
    r14 = v2871;

    // 0x1400e5173: add r14, rax
    r14 = t119;

    // 0x1400e5176: mov r8, rax
    r8 = v5560;

    // 0x1400e5179: sub r8, rsi
    r8 = t120;

    // 0x1400e517c: mov r15, qword ptr [rbp - 0x38]
    r15 = v4973;

    // 0x1400e5180: or r15, qword ptr [rbp - 0x18]
    r15 = v4819;

    // 0x1400e5184: or r11, qword ptr [rbp - 0x10]
    r11 = v5333;

    // 0x1400e5188: mov rdx, r9
    rdx = v5665;

    // 0x1400e518b: or rdx, rdi
    rdx = v5655;

    // 0x1400e518e: or rdx, r15
    rdx = v5723;

    // 0x1400e5191: mov rdi, r11
    rdi = v5714;

    // 0x1400e5194: or rdi, r10
    rdi = v5661;

    // 0x1400e5197: or rdi, rdx
    rdi = v5730;

    // 0x1400e519a: imul rdi, r8
    rdi = t121;

    // 0x1400e519e: sub r8, rcx
    r8 = t122;

    // 0x1400e51a6: add r8, rcx
    r8 = v5657;

    // 0x1400e51a9: mov rbx, qword ptr [rbp - 0x30]
    rbx = v2794;

    // 0x1400e51b5: mov r9, qword ptr [rbp - 0x60]
    r9 = v3156;

    // 0x1400e51bc: sub r13, r8
    r13 = t123;

    // 0x1400e51bf: sub r9, r8
    r9 = t124;

    // 0x1400e51c2: lea rcx, [r8 + rsi]
    rcx = t125;

    // 0x1400e51ca: add rcx, r13
    rcx = v5821;

    // 0x1400e51cd: sub r9, rsi
    r9 = t126;

    // 0x1400e51d0: sub r9, r13
    r9 = v5835;

    // 0x1400e51d7: add r9, rcx
    r9 = v5827;

    // 0x1400e51e4: lea rax, [r12 + r13]
    rax = t127;

    // 0x1400e51e8: add rax, 0xa5d2a
    rax = t128;

    // 0x1400e51f2: mov r12, qword ptr [rbp - 0x98]
    r12 = v2673;

    // 0x1400e520f: mov rax, qword ptr [rbp - 0xb0]
    rax = v2892;

    // 0x1400e5216: sub rax, r9
    rax = t129;

    // 0x1400e5219: mov rcx, r14
    rcx = v5687;

    // 0x1400e521c: sub rcx, r9
    rcx = t130;

    // 0x1400e5226: mov r8, rdx
    r8 = v5730;

    // 0x1400e5229: or r8, r10
    r8 = v5947;

    // 0x1400e522c: mov r14, r10
    r14 = v5661;

    // 0x1400e522f: imul rax, r8
    rax = t131;

    // 0x1400e5233: sub rcx, rax
    rcx = t132;

    // 0x1400e5236: add r9, rax
    r9 = t133;

    // 0x1400e5243: add rdx, r9
    rdx = t134;

    // 0x1400e524a: add rdx, rcx
    rdx = v5980;

    // 0x1400e5252: add rdi, rsi
    rdi = t135;

    // 0x1400e525d: mov rsi, qword ptr [rbp - 0x60]
    rsi = v3156;

    // 0x1400e5261: mov rdx, rsi
    rdx = v6030;

    // 0x1400e5264: mov r10, qword ptr [rbp - 0xa8]
    r10 = v3130;

    // 0x1400e526b: or rdx, r10
    rdx = v6034;

    // 0x1400e526e: lea rax, [rsi + r10]
    rax = v6034;

    // 0x1400e5272: mov rdi, rax
    rdi = v6043;

    // 0x1400e5282: mov r9, rsi
    r9 = v6030;

    // 0x1400e5288: and rdi, rdx
    rdi = t136;

    // 0x1400e528b: shr r10, 0x27
    r10 = t137;

    // 0x1400e5295: or ecx, r10d
    rcx = t138;

    // 0x1400e529b: adc esi, r10d
    rsi = t139;

    // 0x1400e52a4: sbb esi, ecx
    rsi = t140;

    // 0x1400e52a6: shl rsi, 0x27
    rsi = t141;

    // 0x1400e52aa: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v3115;

    // 0x1400e52b1: sub rax, rcx
    rax = t142;

    // 0x1400e52b4: add rax, rsi
    rax = t143;

    // 0x1400e52bb: add rax, rcx
    rax = v6145;

    // 0x1400e52d3: mov rdi, qword ptr [rbp - 0x40]
    rdi = v3128;

    // 0x1400e52e7: mov rdx, rdi
    rdx = v6207;

    // 0x1400e52ea: mov r9, qword ptr [rbp - 0x50]
    r9 = v4141;

    // 0x1400e52ee: imul rdx, r9
    rdx = t144;

    // 0x1400e52f2: add rax, rdx
    rax = t145;

    // 0x1400e52f5: mov rsi, qword ptr [rbp - 0x90]
    rsi = v3669;

    // 0x1400e52fc: sub rsi, rax
    rsi = t146;

    // 0x1400e52ff: add rsi, rcx
    rsi = t147;

    // 0x1400e5307: sub rdi, rdx
    rdi = t148;

    // 0x1400e530a: or r15, r11
    r15 = v5714;

    // 0x1400e530d: sub rdi, rsi
    rdi = v6253;

    // 0x1400e5314: add rsi, rax
    rsi = v6223;

    // 0x1400e5321: add rax, rsi
    rax = t149;

    // 0x1400e5324: add rax, rdi
    rax = v6290;

    // 0x1400e532f: mov rax, qword ptr [rbp - 0x58]
    rax = v3087;

    // 0x1400e5333: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v3143;

    // 0x1400e533a: sub rdx, rax
    rdx = t150;

    // 0x1400e533d: imul rdx, r8
    rdx = t151;

    // 0x1400e5341: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v3169;

    // 0x1400e534b: add rax, rdx
    rax = t152;

    // 0x1400e534e: sub rcx, rdx
    rcx = t153;

    // 0x1400e5355: add rcx, rax
    rcx = v6343;

    // 0x1400e536a: mov rcx, qword ptr [rbp - 0x88]
    rcx = v4026;

    // 0x1400e5371: sub rax, rcx
    rax = t154;

    // 0x1400e5374: add rcx, qword ptr [rbp - 0x68]
    rcx = t155;

    // 0x1400e5378: mov rdx, rcx
    rdx = v6394;

    // 0x1400e5385: add rcx, rdx
    rcx = t156;

    // 0x1400e5388: mov rsi, qword ptr [rbp - 0x18]
    rsi = v4819;

    // 0x1400e5390: add rcx, rax
    rcx = v6406;

    // 0x1400e53a5: imul rax, r9
    rax = t157;

    // 0x1400e53b3: imul rcx, r9
    rcx = t158;

    // 0x1400e53c1: add rdx, rcx
    rdx = t159;

    // 0x1400e53c9: sub rcx, rdx
    rcx = v6447;

    // 0x1400e53d6: add rdi, rcx
    rdi = t160;

    // 0x1400e53dd: sub rcx, rdi
    rcx = v6465;

    // 0x1400e53e0: add r13, rcx
    r13 = t161;

    // 0x1400e53e7: sub rcx, r13
    rcx = v6487;

    // 0x1400e53f4: lea r9, [rcx + rsi]
    r9 = t162;

    // 0x1400e53fd: sub rcx, r9
    rcx = v6507;

    // 0x1400e540a: add r10, rcx
    r10 = t163;

    // 0x1400e5412: sub rcx, r10
    rcx = v6523;

    // 0x1400e5415: add rcx, rsi
    rcx = t164;

    // 0x1400e541d: add rax, qword ptr [rbp - 0x70]
    rax = t165;

    // 0x1400e5421: add rax, rdx
    rax = v6565;

    // 0x1400e5424: add rax, rdi
    rax = v6573;

    // 0x1400e5427: add rax, r13
    rax = v6581;

    // 0x1400e542a: add rax, r9
    rax = v6589;

    // 0x1400e542d: add rax, r10
    rax = v6597;

    // 0x1400e5430: add rax, rcx
    rax = v6605;

    // 0x1400e543d: add rcx, rax
    rcx = t166;

    // 0x1400e5440: add rcx, qword ptr [rbp - 0x28]
    rcx = t167;

    // 0x1400e544b: pop rbp
    rbp = v2057;

    // 0x140436c86: mov rsp, r12
    rsp = v5886;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5855;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v5992;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v6011;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v6167;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6298;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v6363;

    // 0x14038d2f8: pop rax
    rax = v6697;

    // 0x14038d313: pop rax
    rax = v6965;

    // 0x14038d3d5: pop rbx
    rbx = v6715;

    // 0x14038d3d6: pop rax
    rax = v7012;

    // 0x14017b895: mov rax, qword ptr [r12 + 0xb8]
    rax = v7074;

    // 0x14038efbe: mov rbx, qword ptr [r12 + 0x198]
    rbx = v7390;

    // 0x14038efcd: mov rsp, r12
    rsp = v7357;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    zmm0 = t168;
    zmm0 = t169;
    zmm0 = t170;
    zmm0 = t171;
    zmm0 = t172;
    zmm0 = t173;
    zmm0 = t174;
    zmm0 = t175;
    zmm0 = t176;
    zmm0 = t177;

    // 0x14038f004: mov r12, rsp
    r12 = v7430;

    // 0x141407120: mov rbp, rsp
    rbp = v8424;

    // 0x141407127: mov r8, qword ptr [r12]
    r8 = v6665;

    // 0x14140712f: mov r10, qword ptr [r12 + 0x28]
    r10 = v6671;

    // 0x141407134: mov rcx, qword ptr [r12 + 0x48]
    rcx = v6677;

    // 0x14140713d: mov rax, qword ptr [r12 + 0x80]
    rax = v6685;

    // 0x141407159: mov rdx, qword ptr [r12 + 0xe0]
    rdx = v6695;

    // 0x141407165: mov r14, qword ptr [r12 + 0x148]
    r14 = v7087;

    // 0x14140716d: mov r13, qword ptr [r12 + 0x150]
    r13 = v6717;

    // 0x141407175: mov r11, qword ptr [r12 + 0x168]
    r11 = v6721;

    // 0x141407195: lea rax, [r10 + 0x20]
    rax = t178;

    // 0x1414071a0: cmove rax, rcx
    rax = t179;

    // 0x1414071b2: sete dl
    rdx = t180;

    // 0x1414071bc: or bl, dl
    rbx = t181;

    // 0x1414071c8: xor r8, r15
    r8 = t182;

    // 0x1414071cd: cmovne r15, rcx
    r15 = t183;

    // 0x1414071df: cmovne rcx, rax
    rcx = t184;

    // 0x1414071f2: cmovne rax, rdx
    rax = t185;

    // 0x1414071fd: cmovne rcx, rdx
    rcx = t186;

    // 0x141407201: mov rdi, r10
    rdi = v8459;

    // 0x141407204: cmove r14, r10
    r14 = t187;

    // 0x14140720b: cmove r13, r8
    r13 = t188;

    // 0x141407212: cmovne r10, r11
    r10 = t189;

    // 0x141407220: mov rcx, rax
    rcx = v8661;

    // 0x141407228: cmovne r8, rdi
    r8 = t190;

    // 0x14140722c: cmovne rdx, qword ptr [rbp - 0x20]
    rdx = t191;

    // 0x141407231: cmovne r11, qword ptr [rbp - 0x28]
    r11 = t192;

    // 0x141407236: cmovne rcx, qword ptr [rbp - 0x30]
    rcx = t193;

    // 0x141407241: cmovne rax, qword ptr [rbp - 0x18]
    rax = t194;

    // 0x141407250: cmovne rbx, rdi
    rbx = t195;

    // 0x1414072a8: mov rax, qword ptr [rbp - 0x10]
    rax = v8634;

    // 0x1414072b0: pop rbp
    rbp = v6707;

    // 0x14040cf83: mov rsp, r12
    rsp = v8405;

    // 0x14038d3d8: mov rcx, qword ptr [rsp + 8]
    rcx = v8709;

    // 0x14038d3dd: movups xmm2, xmmword ptr [rsp + 0x10]
    zmm2 = 0x0;

    // 0x14038d3e2: movups xmm12, xmmword ptr [rsp + 0x20]
    zmm12 = 0x0;

    // 0x14038d3e8: mov r8, qword ptr [rsp + 0x30]
    r8 = v8687;

    // 0x14038d3ed: movups xmm9, xmmword ptr [rsp + 0x38]
    zmm9 = 0x0;

    // 0x14038d3f3: mov r12, qword ptr [rsp + 0x48]
    r12 = 0x600000000400;

    // 0x14038d3f8: mov r14, qword ptr [rsp + 0x50]
    r14 = v8689;

    // 0x14038d3fd: movups xmm3, xmmword ptr [rsp + 0x58]
    zmm3 = 0x0;

    // 0x14038d402: movups xmm8, xmmword ptr [rsp + 0x68]
    zmm8 = 0x0;

    // 0x14038d408: movups xmm5, xmmword ptr [rsp + 0x78]
    zmm5 = 0x0;

    // 0x14038d40d: mov rsi, qword ptr [rsp + 0x88]
    rsi = v8691;

    // 0x14038d415: movups xmm15, xmmword ptr [rsp + 0x98]
    zmm15 = 0x0;

    // 0x14038d41e: movups xmm7, xmmword ptr [rsp + 0xb0]
    zmm7 = 0x0;

    // 0x14038d426: movups xmm14, xmmword ptr [rsp + 0xc8]
    zmm14 = 0x0;

    // 0x14038d42f: movups xmm6, xmmword ptr [rsp + 0xd8]
    zmm6 = 0x0;

    // 0x14038d437: mov r9, qword ptr [rsp + 0xe8]
    r9 = v8693;

    // 0x14038d43f: mov rax, qword ptr [rsp + 0xf0]
    rax = v8628;

    // 0x14038d447: mov r13, qword ptr [rsp + 0xf8]
    r13 = v6699;

    // 0x14038d44f: mov r15, qword ptr [rsp + 0x100]
    r15 = v6701;

    // 0x14038d457: mov r11, qword ptr [rsp + 0x108]
    r11 = 0x0;

    // 0x14038d45f: movups xmm11, xmmword ptr [rsp + 0x110]
    zmm11 = 0x0;

    // 0x14038d468: mov rbp, qword ptr [rsp + 0x120]
    rbp = v6707;

    // 0x14038d478: movups xmm4, xmmword ptr [rsp + 0x130]
    zmm4 = 0x0;

    // 0x14038d480: movups xmm10, xmmword ptr [rsp + 0x140]
    zmm10 = 0x0;

    // 0x14038d489: mov rbx, qword ptr [rsp + 0x150]
    rbx = v8659;

    // 0x14038d491: mov rdi, qword ptr [rsp + 0x158]
    rdi = v8663;

    // 0x14038d499: movups xmm0, xmmword ptr [rsp + 0x160]
    zmm0 = 0x0;

    // 0x14038d4a1: mov rdx, qword ptr [rsp + 0x170]
    rdx = v8667;

    // 0x14038d4a9: movups xmm1, xmmword ptr [rsp + 0x178]
    zmm1 = 0x0;

    // 0x14038d4b1: movups xmm13, xmmword ptr [rsp + 0x188]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v8895;

    // 0x14014ff7b: mov rax, rcx
    rax = v8889;

    // 0x14014ff88: mov r10, rsi
    r10 = v9023;

    // 0x14014ff8b: imul r10, r8
    r10 = t196;

    // 0x14014ff8f: mov rbx, r10
    rbx = v9031;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t197;

    // 0x14014ff96: mov rcx, r10
    rcx = v9031;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t198;

    // 0x14014ff9d: shr rbx, cl
    rbx = t199;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v8945;

    // 0x14014ffa3: xor rbx, r10
    rbx = t200;

    // 0x14014ffa6: imul rbx, r8
    rbx = t201;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t202;

    // 0x14014ffad: shl rax, 0x30
    rax = t203;

    // 0x14014ffb1: or rax, r9
    rax = t204;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t205;

    // 0x14014ffc9: neg rcx
    rcx = t206;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t207;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t208;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t209;

    // 0x14014fff8: imul rdx, rbx
    rdx = t210;

    // 0x140150003: sub r9, rdx
    r9 = t211;

    // 0x140150006: mov rdx, rax
    rdx = v9087;

    // 0x140150009: call r9
    rsp = 0x7fff001fef38;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t212;
    *(uint8_t*)0x7fff001fee4e = t213;
    *(uint8_t*)0x7fff001fee4d = t214;
    *(uint8_t*)0x7fff001fee4c = t215;
    *(uint8_t*)0x7fff001fee4b = t216;
    *(uint8_t*)0x7fff001fee4a = t217;
    *(uint8_t*)0x7fff001fee49 = t218;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t219;
    *(uint8_t*)0x7fff001fee76 = t220;
    *(uint8_t*)0x7fff001fee75 = t221;
    *(uint8_t*)0x7fff001fee74 = t222;
    *(uint8_t*)0x7fff001fee73 = t223;
    *(uint8_t*)0x7fff001fee72 = t224;
    *(uint8_t*)0x7fff001fee71 = t225;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
    *(uint128_t*)0x7fff001fee78 = 0x0;

    // 0x14038d07e: mov qword ptr [rsp + 0x50], r12
    *(uint64_t*)0x7fff001fee88 = 0x600000000400;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t226;
    *(uint8_t*)0x7fff001fee96 = t227;
    *(uint8_t*)0x7fff001fee95 = t228;
    *(uint8_t*)0x7fff001fee94 = t229;
    *(uint8_t*)0x7fff001fee93 = t230;
    *(uint8_t*)0x7fff001fee92 = t231;
    *(uint8_t*)0x7fff001fee91 = t232;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d093: movups xmmword ptr [rsp + 0x80], xmm5
    *(uint128_t*)0x7fff001feeb8 = 0x0;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t233;
    *(uint8_t*)0x7fff001feece = t234;
    *(uint8_t*)0x7fff001feecd = t235;
    *(uint8_t*)0x7fff001feecc = t236;
    *(uint8_t*)0x7fff001feecb = t237;
    *(uint8_t*)0x7fff001feeca = t238;
    *(uint8_t*)0x7fff001feec9 = t239;
    *(uint64_t*)0x7fff001feec8 = v2058;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint64_t*)0x7fff001feed0 = v2267;

    // 0x14038d0af: movups xmmword ptr [rsp + 0xa0], xmm15
    *(uint128_t*)0x7fff001feed8 = 0x0;

    // 0x14038d0b8: push rax
    *(uint64_t*)0x7fff001fee30 = v2281;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint64_t*)0x7fff001feee8 = v2315;

    // 0x14038d171: push rax
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t240;
    *(uint8_t*)0x7fff001fee26 = t241;
    *(uint8_t*)0x7fff001fee25 = t242;
    *(uint8_t*)0x7fff001fee24 = t243;
    *(uint8_t*)0x7fff001fee23 = t244;
    *(uint8_t*)0x7fff001fee22 = t245;
    *(uint8_t*)0x7fff001fee21 = t246;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0e0: movups xmmword ptr [rsp + 0xe0], xmm6
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t247;
    *(uint8_t*)0x7fff001fef2e = t248;
    *(uint8_t*)0x7fff001fef2d = t249;
    *(uint8_t*)0x7fff001fef2c = t250;
    *(uint8_t*)0x7fff001fef2b = t251;
    *(uint8_t*)0x7fff001fef2a = t252;
    *(uint8_t*)0x7fff001fef29 = t253;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t254;
    *(uint8_t*)0x7fff001fef3e = t255;
    *(uint8_t*)0x7fff001fef3d = t256;
    *(uint8_t*)0x7fff001fef3c = t257;
    *(uint8_t*)0x7fff001fef3b = t258;
    *(uint8_t*)0x7fff001fef3a = t259;
    *(uint8_t*)0x7fff001fef39 = t260;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t261;
    *(uint8_t*)0x7fff001fef46 = t262;
    *(uint8_t*)0x7fff001fef45 = t263;
    *(uint8_t*)0x7fff001fef44 = t264;
    *(uint8_t*)0x7fff001fef43 = t265;
    *(uint8_t*)0x7fff001fef42 = t266;
    *(uint8_t*)0x7fff001fef41 = t267;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d108: mov qword ptr [rsp + 0x110], r11
    *(uint64_t*)0x7fff001fef48 = 0x0;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t268;
    *(uint8_t*)0x7fff001fef66 = t269;
    *(uint8_t*)0x7fff001fef65 = t270;
    *(uint8_t*)0x7fff001fef64 = t271;
    *(uint8_t*)0x7fff001fef63 = t272;
    *(uint8_t*)0x7fff001fef62 = t273;
    *(uint8_t*)0x7fff001fef61 = t274;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t275;
    *(uint8_t*)0x7fff001fef96 = t276;
    *(uint8_t*)0x7fff001fef95 = t277;
    *(uint8_t*)0x7fff001fef94 = t278;
    *(uint8_t*)0x7fff001fef93 = t279;
    *(uint8_t*)0x7fff001fef92 = t280;
    *(uint8_t*)0x7fff001fef91 = t281;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t282;
    *(uint8_t*)0x7fff001fef9e = t283;
    *(uint8_t*)0x7fff001fef9d = t284;
    *(uint8_t*)0x7fff001fef9c = t285;
    *(uint8_t*)0x7fff001fef9b = t286;
    *(uint8_t*)0x7fff001fef9a = t287;
    *(uint8_t*)0x7fff001fef99 = t288;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t289;
    *(uint8_t*)0x7fff001fefb6 = t290;
    *(uint8_t*)0x7fff001fefb5 = t291;
    *(uint8_t*)0x7fff001fefb4 = t292;
    *(uint8_t*)0x7fff001fefb3 = t293;
    *(uint8_t*)0x7fff001fefb2 = t294;
    *(uint8_t*)0x7fff001fefb1 = t295;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x14041904b: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14100d41d: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14100d42e: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1400e47f4: push rbp
    *(uint8_t*)0x7fff001fee37 = t268;
    *(uint8_t*)0x7fff001fee36 = t269;
    *(uint8_t*)0x7fff001fee35 = t270;
    *(uint8_t*)0x7fff001fee34 = t271;
    *(uint8_t*)0x7fff001fee33 = t272;
    *(uint8_t*)0x7fff001fee32 = t273;
    *(uint8_t*)0x7fff001fee31 = t274;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1400e481c: cmp r8, rax
    *(bytes<0>*)<sym> = 0x50ecefe04ccb318c;

    // 0x1400e482b: mov qword ptr [rbp - 0x70], rsi
    *(uint64_t*)0x7fff001fedc0 = v2815;

    // 0x1400e4867: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v2871;

    // 0x1400e4873: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = t296;
    *(uint8_t*)0x7fff001fed86 = t297;
    *(uint8_t*)0x7fff001fed85 = t298;
    *(uint8_t*)0x7fff001fed84 = t299;
    *(uint8_t*)0x7fff001fed83 = t300;
    *(uint8_t*)0x7fff001fed82 = t301;
    *(uint8_t*)0x7fff001fed81 = t302;
    *(uint64_t*)0x7fff001fed80 = v2892;

    // 0x1400e48b5: cmp r8, rdi
    *(bytes<0>*)<sym> = 0xe957d0aaa0b91770;

    // 0x1400e48bc: mov qword ptr [rbp - 0x18], r10
    *(uint64_t*)0x7fff001fee18 = v2968;

    // 0x1400e48ed: cmp r8, rdi
    *(bytes<0>*)<sym> = 0x7f03b1ba828b30c4;

    // 0x1400e48f0: mov qword ptr [rbp - 0x30], r8
    *(uint64_t*)0x7fff001fee00 = v2794;

    // 0x1400e48f7: mov qword ptr [rbp - 0x10], rbx
    *(uint64_t*)0x7fff001fee20 = v3040;

    // 0x1400e4902: mov qword ptr [rbp - 0x68], rsi
    *(uint64_t*)0x7fff001fedc8 = v3061;

    // 0x1400e490b: mov qword ptr [rbp - 8], rsi
    *(uint8_t*)0x7fff001fee2f = t303;
    *(uint8_t*)0x7fff001fee2e = t304;
    *(uint8_t*)0x7fff001fee2d = t305;
    *(uint8_t*)0x7fff001fee2c = t306;
    *(uint8_t*)0x7fff001fee2b = t307;
    *(uint8_t*)0x7fff001fee2a = t308;
    *(uint8_t*)0x7fff001fee29 = t309;
    *(uint64_t*)0x7fff001fee28 = v3074;

    // 0x1400e4914: mov qword ptr [rbp - 0x58], rsi
    *(uint64_t*)0x7fff001fedd8 = v3087;

    // 0x1400e4925: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = t310;
    *(uint8_t*)0x7fff001fedbe = t311;
    *(uint8_t*)0x7fff001fedbd = t312;
    *(uint8_t*)0x7fff001fedbc = t313;
    *(uint8_t*)0x7fff001fedbb = t314;
    *(uint8_t*)0x7fff001fedba = t315;
    *(uint8_t*)0x7fff001fedb9 = t316;
    *(uint64_t*)0x7fff001fedb8 = v3102;

    // 0x1400e4931: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = t317;
    *(uint8_t*)0x7fff001fed7e = t318;
    *(uint8_t*)0x7fff001fed7d = t319;
    *(uint8_t*)0x7fff001fed7c = t320;
    *(uint8_t*)0x7fff001fed7b = t321;
    *(uint8_t*)0x7fff001fed7a = t322;
    *(uint8_t*)0x7fff001fed79 = t323;
    *(uint64_t*)0x7fff001fed78 = v3115;

    // 0x1400e4948: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = t324;
    *(uint8_t*)0x7fff001fed8e = t325;
    *(uint8_t*)0x7fff001fed8d = t326;
    *(uint8_t*)0x7fff001fed8c = t327;
    *(uint8_t*)0x7fff001fed8b = t328;
    *(uint8_t*)0x7fff001fed8a = t329;
    *(uint8_t*)0x7fff001fed89 = t330;
    *(uint64_t*)0x7fff001fed88 = v3130;

    // 0x1400e4957: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = t331;
    *(uint8_t*)0x7fff001fed76 = t332;
    *(uint8_t*)0x7fff001fed75 = t333;
    *(uint8_t*)0x7fff001fed74 = t334;
    *(uint8_t*)0x7fff001fed73 = t335;
    *(uint8_t*)0x7fff001fed72 = t336;
    *(uint8_t*)0x7fff001fed71 = t337;
    *(uint64_t*)0x7fff001fed70 = v3143;

    // 0x1400e4962: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v3156;

    // 0x1400e496a: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v3169;

    // 0x1400e4974: mov qword ptr [rbp - 0xa0], r9
    *(uint64_t*)0x7fff001fed90 = v2792;

    // 0x1400e49b9: mov qword ptr [rbp - 0x20], r13
    *(uint64_t*)0x7fff001fee10 = v2813;

    // 0x1400e49ce: mov qword ptr [rbp - 0x98], r12
    *(uint64_t*)0x7fff001fed98 = v2673;

    // 0x1400e49d8: mov qword ptr [rbp - 0x40], rdi
    *(uint64_t*)0x7fff001fedf0 = v3128;

    // 0x1400e4a94: cmp rbx, r14
    *(bytes<0>*)<sym> = v3374;

    // 0x1400e4a9b: cmp r9, r14
    *(bytes<0>*)<sym> = v3405;

    // 0x1400e4ac0: cmp rdi, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1400e4ac9: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1400e4add: mov qword ptr [rbp - 0x90], r12
    *(uint64_t*)0x7fff001feda0 = v3669;

    // 0x1400e4c13: mov qword ptr [rbp - 0x88], r10
    *(uint8_t*)0x7fff001fedaf = t338;
    *(uint8_t*)0x7fff001fedae = t339;
    *(uint8_t*)0x7fff001fedad = t340;
    *(uint8_t*)0x7fff001fedac = t341;
    *(uint8_t*)0x7fff001fedab = t342;
    *(uint8_t*)0x7fff001fedaa = t343;
    *(uint8_t*)0x7fff001feda9 = t344;
    *(uint64_t*)0x7fff001feda8 = v4026;

    // 0x1400e4c66: cmp r9, rcx
    *(bytes<0>*)<sym> = t345;

    // 0x1400e4c71: and ecx, esi
    *(bytes<0>*)<sym> = t346;

    // 0x1400e4c76: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t347;
    *(uint8_t*)0x7fff001fede6 = t348;
    *(uint8_t*)0x7fff001fede5 = t349;
    *(uint8_t*)0x7fff001fede4 = t350;
    *(uint8_t*)0x7fff001fede3 = t351;
    *(uint8_t*)0x7fff001fede2 = t352;
    *(uint8_t*)0x7fff001fede1 = t353;
    *(uint64_t*)0x7fff001fede0 = v4141;

    // 0x1400e4d2f: mov qword ptr [rbp - 0x48], r8
    *(uint64_t*)0x7fff001fede8 = v4356;

    // 0x1400e4d79: mov qword ptr [rcx + r15], rax
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1b;
    *(uint8_t*)0x7fff001ff009 = 0x8d;
    *(uint64_t*)0x7fff001ff008 = v3782;

    // 0x1400e4d97: cmp r9, rax
    *(bytes<0>*)<sym> = t354;

    // 0x1400e4dab: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v4493;

    // 0x1400e4ebe: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v4819;

    // 0x1400e4f0b: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x24ed527af693ee05;

    // 0x1400e4f44: mov qword ptr [rbp - 0x38], r11
    *(uint64_t*)0x7fff001fedf8 = v4973;

    // 0x1400e5071: mov qword ptr [rbp - 0x10], r10
    *(uint64_t*)0x7fff001fee20 = v5333;

    // 0x1400e50dc: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v5368;

    // 0x1400e5125: and r9d, 0xf5857
    *(bytes<0>*)<sym> = t355;

    // 0x1400e512c: cmp rdi, rdx
    *(bytes<0>*)<sym> = t356;

    // 0x1400e512f: adc esi, 0
    *(bytes<0>*)<sym> = t357;

    // 0x1400e5135: cmp rdi, rcx
    *(bytes<0>*)<sym> = t358;

    // 0x1400e5138: sbb esi, r9d
    *(bytes<0>*)<sym> = t359;

    // 0x1400e513b: add esi, 0x27ac2b
    *(bytes<0>*)<sym> = t360;

    // 0x1400e516b: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v5667;

    // 0x1400e51ee: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t361;
    *(uint8_t*)0x7fff001fee0e = t362;
    *(uint8_t*)0x7fff001fee0d = t363;
    *(uint8_t*)0x7fff001fee0c = t364;
    *(uint8_t*)0x7fff001fee0b = t365;
    *(uint8_t*)0x7fff001fee0a = t366;
    *(uint8_t*)0x7fff001fee09 = t367;
    *(uint64_t*)0x7fff001fee08 = v5867;

    // 0x1400e51f9: mov qword ptr [r12], rax
    *(uint8_t*)0x7fff001fee47 = t361;
    *(uint8_t*)0x7fff001fee46 = t362;
    *(uint8_t*)0x7fff001fee45 = t363;
    *(uint8_t*)0x7fff001fee44 = t364;
    *(uint8_t*)0x7fff001fee43 = t365;
    *(uint8_t*)0x7fff001fee42 = t366;
    *(uint8_t*)0x7fff001fee41 = t367;
    *(uint64_t*)0x7fff001fee40 = v5867;

    // 0x1400e51fd: mov qword ptr [r12 + 8], r9
    *(uint8_t*)0x7fff001fee4f = t368;
    *(uint8_t*)0x7fff001fee4e = t369;
    *(uint8_t*)0x7fff001fee4d = t370;
    *(uint8_t*)0x7fff001fee4c = t371;
    *(uint8_t*)0x7fff001fee4b = t372;
    *(uint8_t*)0x7fff001fee4a = t373;
    *(uint8_t*)0x7fff001fee49 = t374;
    *(uint64_t*)0x7fff001fee48 = v5855;

    // 0x1400e524d: mov qword ptr [r12 + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t375;
    *(uint8_t*)0x7fff001fee76 = t376;
    *(uint8_t*)0x7fff001fee75 = t377;
    *(uint8_t*)0x7fff001fee74 = t378;
    *(uint8_t*)0x7fff001fee73 = t379;
    *(uint8_t*)0x7fff001fee72 = t380;
    *(uint8_t*)0x7fff001fee71 = t381;
    *(uint64_t*)0x7fff001fee70 = v5992;

    // 0x1400e5255: mov qword ptr [r12 + 0x88], rdi
    *(uint8_t*)0x7fff001feecf = t382;
    *(uint8_t*)0x7fff001feece = t383;
    *(uint8_t*)0x7fff001feecd = t384;
    *(uint8_t*)0x7fff001feecc = t385;
    *(uint8_t*)0x7fff001feecb = t386;
    *(uint8_t*)0x7fff001feeca = t387;
    *(uint8_t*)0x7fff001feec9 = t388;
    *(uint64_t*)0x7fff001feec8 = v6011;

    // 0x1400e5295: or ecx, r10d
    *(bytes<0>*)<sym> = t389;

    // 0x1400e5298: cmp rdi, r9
    *(bytes<0>*)<sym> = v6066;

    // 0x1400e529b: adc esi, r10d
    *(bytes<0>*)<sym> = t390;

    // 0x1400e52a1: cmp rdi, rax
    *(bytes<0>*)<sym> = v6066;

    // 0x1400e52a4: sbb esi, ecx
    *(bytes<0>*)<sym> = t391;

    // 0x1400e52be: mov qword ptr [r12 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t392;
    *(uint8_t*)0x7fff001fef2e = t393;
    *(uint8_t*)0x7fff001fef2d = t394;
    *(uint8_t*)0x7fff001fef2c = t395;
    *(uint8_t*)0x7fff001fef2b = t396;
    *(uint8_t*)0x7fff001fef2a = t397;
    *(uint8_t*)0x7fff001fef29 = t398;
    *(uint64_t*)0x7fff001fef28 = v6167;

    // 0x1400e5327: mov qword ptr [r12 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t399;
    *(uint8_t*)0x7fff001fef36 = t400;
    *(uint8_t*)0x7fff001fef35 = t401;
    *(uint8_t*)0x7fff001fef34 = t402;
    *(uint8_t*)0x7fff001fef33 = t403;
    *(uint8_t*)0x7fff001fef32 = t404;
    *(uint8_t*)0x7fff001fef31 = t405;
    *(uint64_t*)0x7fff001fef30 = v6298;

    // 0x1400e5358: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t406;
    *(uint8_t*)0x7fff001fefb6 = t407;
    *(uint8_t*)0x7fff001fefb5 = t408;
    *(uint8_t*)0x7fff001fefb4 = t409;
    *(uint8_t*)0x7fff001fefb3 = t410;
    *(uint8_t*)0x7fff001fefb2 = t411;
    *(uint8_t*)0x7fff001fefb1 = t412;
    *(uint64_t*)0x7fff001fefb0 = v6363;

    // 0x1400e5393: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t413;
    *(uint8_t*)0x7fff001fefde = t414;
    *(uint8_t*)0x7fff001fefdd = t415;
    *(uint8_t*)0x7fff001fefdc = t416;
    *(uint8_t*)0x7fff001fefdb = t417;
    *(uint8_t*)0x7fff001fefda = t418;
    *(uint8_t*)0x7fff001fefd9 = t419;
    *(uint64_t*)0x7fff001fefd8 = v6420;

    // 0x140436c96: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x43;
    *(uint8_t*)0x7fff001feff9 = 0x6c;
    *(uint64_t*)0x7fff001feff8 = 0x140436c9a;

    // 0x1403cfba7: call 0x14038d2b0
    *(uint64_t*)0x7fff001fee30 = 0x1403cfbac;

    // 0x14038d2b0: mov qword ptr [rsp + 8], rcx
    *(uint8_t*)0x7fff001fee3f = t420;
    *(uint8_t*)0x7fff001fee3e = t421;
    *(uint8_t*)0x7fff001fee3d = t422;
    *(uint8_t*)0x7fff001fee3c = t423;
    *(uint8_t*)0x7fff001fee3b = t424;
    *(uint8_t*)0x7fff001fee3a = t425;
    *(uint8_t*)0x7fff001fee39 = t426;
    *(uint64_t*)0x7fff001fee38 = v6665;

    // 0x14038d2c0: mov qword ptr [rsp + 0x30], r8
    *(uint8_t*)0x7fff001fee67 = t427;
    *(uint8_t*)0x7fff001fee66 = t428;
    *(uint8_t*)0x7fff001fee65 = t429;
    *(uint8_t*)0x7fff001fee64 = t430;
    *(uint8_t*)0x7fff001fee63 = t431;
    *(uint8_t*)0x7fff001fee62 = t432;
    *(uint8_t*)0x7fff001fee61 = t433;
    *(uint64_t*)0x7fff001fee60 = v6671;

    // 0x14038d2c5: movups xmmword ptr [rsp + 0x38], xmm9
    *(uint128_t*)0x7fff001fee68 = 0x0;

    // 0x14038d2cb: mov qword ptr [rsp + 0x48], r12
    *(uint64_t*)0x7fff001fee78 = v6675;

    // 0x14038d2d0: mov qword ptr [rsp + 0x50], r14
    *(uint8_t*)0x7fff001fee87 = t434;
    *(uint8_t*)0x7fff001fee86 = t435;
    *(uint8_t*)0x7fff001fee85 = t436;
    *(uint8_t*)0x7fff001fee84 = t437;
    *(uint8_t*)0x7fff001fee83 = t438;
    *(uint8_t*)0x7fff001fee82 = t439;
    *(uint8_t*)0x7fff001fee81 = t440;
    *(uint64_t*)0x7fff001fee80 = v6677;

    // 0x14038d2d5: movups xmmword ptr [rsp + 0x58], xmm3
    *(uint128_t*)0x7fff001fee88 = 0x0;

    // 0x14038d2da: movups xmmword ptr [rsp + 0x68], xmm8
    *(uint128_t*)0x7fff001fee98 = 0x0;

    // 0x14038d2e0: movups xmmword ptr [rsp + 0x78], xmm5
    *(uint128_t*)0x7fff001feea8 = 0x0;

    // 0x14038d2e5: mov qword ptr [rsp + 0x88], rsi
    *(uint8_t*)0x7fff001feebf = t441;
    *(uint8_t*)0x7fff001feebe = t442;
    *(uint8_t*)0x7fff001feebd = t443;
    *(uint8_t*)0x7fff001feebc = t444;
    *(uint8_t*)0x7fff001feebb = t445;
    *(uint8_t*)0x7fff001feeba = t446;
    *(uint8_t*)0x7fff001feeb9 = t447;
    *(uint64_t*)0x7fff001feeb8 = v6685;

    // 0x14038d2ed: push rax
    *(uint8_t*)0x7fff001fee2f = t448;
    *(uint8_t*)0x7fff001fee2e = t449;
    *(uint8_t*)0x7fff001fee2d = t450;
    *(uint8_t*)0x7fff001fee2c = t451;
    *(uint8_t*)0x7fff001fee2b = t452;
    *(uint8_t*)0x7fff001fee2a = t453;
    *(uint8_t*)0x7fff001fee29 = t454;
    *(uint64_t*)0x7fff001fee28 = v6697;

    // 0x14038d2f0: mov qword ptr [rsp + 0x98], rax
    *(uint64_t*)0x7fff001feec0 = v6951;

    // 0x14038d2f9: movups xmmword ptr [rsp + 0x98], xmm15
    *(uint128_t*)0x7fff001feec8 = 0x0;

    // 0x14038d302: push rax
    *(uint8_t*)0x7fff001fee2f = t455;
    *(uint8_t*)0x7fff001fee2e = t456;
    *(uint8_t*)0x7fff001fee2d = t457;
    *(uint8_t*)0x7fff001fee2c = t458;
    *(uint8_t*)0x7fff001fee2b = t459;
    *(uint8_t*)0x7fff001fee2a = t460;
    *(uint8_t*)0x7fff001fee29 = t461;
    *(uint64_t*)0x7fff001fee28 = v6965;

    // 0x14038d30b: mov qword ptr [rsp + 0xb0], rax
    *(uint64_t*)0x7fff001feed8 = v6999;

    // 0x14038d31c: call 0x14038d3bb
    *(uint64_t*)0x7fff001fee28 = 0x14038d321;

    // 0x14038d3bb: push rax
    *(uint8_t*)0x7fff001fee27 = t462;
    *(uint8_t*)0x7fff001fee26 = t463;
    *(uint8_t*)0x7fff001fee25 = t464;
    *(uint8_t*)0x7fff001fee24 = t465;
    *(uint8_t*)0x7fff001fee23 = t466;
    *(uint8_t*)0x7fff001fee22 = t467;
    *(uint8_t*)0x7fff001fee21 = t468;
    *(uint64_t*)0x7fff001fee20 = v7012;

    // 0x14038d3bc: push rbx
    *(uint8_t*)0x7fff001fee1f = t469;
    *(uint8_t*)0x7fff001fee1e = t470;
    *(uint8_t*)0x7fff001fee1d = t471;
    *(uint8_t*)0x7fff001fee1c = t472;
    *(uint8_t*)0x7fff001fee1b = t473;
    *(uint8_t*)0x7fff001fee1a = t474;
    *(uint8_t*)0x7fff001fee19 = t475;
    *(uint64_t*)0x7fff001fee18 = v6715;

    // 0x14038d3cd: mov qword ptr [rsp + 0xd8], rbx
    *(uint64_t*)0x7fff001feef0 = v7074;

    // 0x14038d321: movups xmmword ptr [rsp + 0xc8], xmm14
    *(uint128_t*)0x7fff001feef8 = 0x0;

    // 0x14038d32a: movups xmmword ptr [rsp + 0xd8], xmm6
    *(uint128_t*)0x7fff001fef08 = 0x0;

    // 0x14038d332: mov qword ptr [rsp + 0xe8], r9
    *(uint8_t*)0x7fff001fef1f = t476;
    *(uint8_t*)0x7fff001fef1e = t477;
    *(uint8_t*)0x7fff001fef1d = t478;
    *(uint8_t*)0x7fff001fef1c = t479;
    *(uint8_t*)0x7fff001fef1b = t480;
    *(uint8_t*)0x7fff001fef1a = t481;
    *(uint8_t*)0x7fff001fef19 = t482;
    *(uint64_t*)0x7fff001fef18 = v6695;

    // 0x14038d33a: mov qword ptr [rsp + 0xf0], rax
    *(uint8_t*)0x7fff001fef27 = t483;
    *(uint8_t*)0x7fff001fef26 = t484;
    *(uint8_t*)0x7fff001fef25 = t485;
    *(uint8_t*)0x7fff001fef24 = t486;
    *(uint8_t*)0x7fff001fef23 = t487;
    *(uint8_t*)0x7fff001fef22 = t488;
    *(uint8_t*)0x7fff001fef21 = t489;
    *(uint64_t*)0x7fff001fef20 = v7090;

    // 0x14038d342: mov qword ptr [rsp + 0xf8], r13
    *(uint8_t*)0x7fff001fef2f = t490;
    *(uint8_t*)0x7fff001fef2e = t491;
    *(uint8_t*)0x7fff001fef2d = t492;
    *(uint8_t*)0x7fff001fef2c = t493;
    *(uint8_t*)0x7fff001fef2b = t494;
    *(uint8_t*)0x7fff001fef2a = t495;
    *(uint8_t*)0x7fff001fef29 = t496;
    *(uint64_t*)0x7fff001fef28 = v6699;

    // 0x14038d34a: mov qword ptr [rsp + 0x100], r15
    *(uint8_t*)0x7fff001fef37 = t497;
    *(uint8_t*)0x7fff001fef36 = t498;
    *(uint8_t*)0x7fff001fef35 = t499;
    *(uint8_t*)0x7fff001fef34 = t500;
    *(uint8_t*)0x7fff001fef33 = t501;
    *(uint8_t*)0x7fff001fef32 = t502;
    *(uint8_t*)0x7fff001fef31 = t503;
    *(uint64_t*)0x7fff001fef30 = v6701;

    // 0x14038d352: mov qword ptr [rsp + 0x108], r11
    *(uint64_t*)0x7fff001fef38 = v6703;

    // 0x14038d363: mov qword ptr [rsp + 0x120], rbp
    *(uint8_t*)0x7fff001fef57 = t504;
    *(uint8_t*)0x7fff001fef56 = t505;
    *(uint8_t*)0x7fff001fef55 = t506;
    *(uint8_t*)0x7fff001fef54 = t507;
    *(uint8_t*)0x7fff001fef53 = t508;
    *(uint8_t*)0x7fff001fef52 = t509;
    *(uint8_t*)0x7fff001fef51 = t510;
    *(uint64_t*)0x7fff001fef50 = v6707;

    // 0x14038d36b: mov qword ptr [rsp + 0x128], r10
    *(uint64_t*)0x7fff001fef58 = v6709;

    // 0x14038d373: movups xmmword ptr [rsp + 0x130], xmm4
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint128_t*)0x7fff001fef60 = 0x0;

    // 0x14038d37b: movups xmmword ptr [rsp + 0x140], xmm10
    *(uint128_t*)0x7fff001fef70 = 0x0;

    // 0x14038d384: mov qword ptr [rsp + 0x150], rbx
    *(uint8_t*)0x7fff001fef87 = t511;
    *(uint8_t*)0x7fff001fef86 = t512;
    *(uint8_t*)0x7fff001fef85 = t513;
    *(uint8_t*)0x7fff001fef84 = t514;
    *(uint8_t*)0x7fff001fef83 = t515;
    *(uint8_t*)0x7fff001fef82 = t516;
    *(uint8_t*)0x7fff001fef81 = t517;
    *(uint64_t*)0x7fff001fef80 = v7087;

    // 0x14038d38c: mov qword ptr [rsp + 0x158], rdi
    *(uint8_t*)0x7fff001fef8f = t518;
    *(uint8_t*)0x7fff001fef8e = t519;
    *(uint8_t*)0x7fff001fef8d = t520;
    *(uint8_t*)0x7fff001fef8c = t521;
    *(uint8_t*)0x7fff001fef8b = t522;
    *(uint8_t*)0x7fff001fef8a = t523;
    *(uint8_t*)0x7fff001fef89 = t524;
    *(uint64_t*)0x7fff001fef88 = v6717;

    // 0x14038d394: movups xmmword ptr [rsp + 0x160], xmm0
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x14038d39c: mov qword ptr [rsp + 0x170], rdx
    *(uint8_t*)0x7fff001fefa7 = t525;
    *(uint8_t*)0x7fff001fefa6 = t526;
    *(uint8_t*)0x7fff001fefa5 = t527;
    *(uint8_t*)0x7fff001fefa4 = t528;
    *(uint8_t*)0x7fff001fefa3 = t529;
    *(uint8_t*)0x7fff001fefa2 = t530;
    *(uint8_t*)0x7fff001fefa1 = t531;
    *(uint64_t*)0x7fff001fefa0 = v6721;

    // 0x14038d3a4: movups xmmword ptr [rsp + 0x178], xmm1
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint128_t*)0x7fff001fefa8 = 0x0;

    // 0x14038d3ac: movups xmmword ptr [rsp + 0x188], xmm13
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

    // 0x14017b89d: mov qword ptr [r12 + 0x190], 0xffffffffffffff98
    *(uint8_t*)0x7fff001fefcf = 0xff;
    *(uint8_t*)0x7fff001fefce = 0xff;
    *(uint8_t*)0x7fff001fefcd = 0xff;
    *(uint8_t*)0x7fff001fefcc = 0xff;
    *(uint8_t*)0x7fff001fefcb = 0xff;
    *(uint8_t*)0x7fff001fefca = 0xff;
    *(uint8_t*)0x7fff001fefc9 = 0xff;
    *(uint64_t*)0x7fff001fefc8 = 0xffffffffffffff98;

    // 0x14017b8b0: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd0 = v7390;

    // 0x14038efd4: test rax, rax
    *(bytes<0>*)<sym> = v7412;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t532;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feddf = v6778;
    *(uint8_t*)0x7fff001fedde = v6779;
    *(uint8_t*)0x7fff001feddd = v6780;
    *(uint8_t*)0x7fff001feddc = v6781;
    *(uint8_t*)0x7fff001feddb = v6782;
    *(uint8_t*)0x7fff001fedda = v6783;
    *(uint8_t*)0x7fff001fedd9 = v6784;
    *(uint8_t*)0x7fff001fedd7 = v6759;
    *(uint8_t*)0x7fff001fedd6 = v6760;
    *(uint8_t*)0x7fff001fedd5 = v6761;
    *(uint8_t*)0x7fff001fedd4 = v6762;
    *(uint8_t*)0x7fff001fedd3 = v6763;
    *(uint8_t*)0x7fff001fedd2 = v6764;
    *(uint8_t*)0x7fff001fedd1 = v6765;
    *(uint128_t*)0x7fff001fedd0 = v7445;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe80;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint128_t*)0x7fff001fede0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe90;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t533;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedff = v6808;
    *(uint8_t*)0x7fff001fedfe = v6809;
    *(uint8_t*)0x7fff001fedfd = v6810;
    *(uint8_t*)0x7fff001fedfc = v6811;
    *(uint8_t*)0x7fff001fedfb = v6812;
    *(uint8_t*)0x7fff001fedfa = v6813;
    *(uint8_t*)0x7fff001fedf9 = v6814;
    *(uint8_t*)0x7fff001fedf7 = v6789;
    *(uint8_t*)0x7fff001fedf6 = v6790;
    *(uint8_t*)0x7fff001fedf5 = v6791;
    *(uint8_t*)0x7fff001fedf4 = v6792;
    *(uint8_t*)0x7fff001fedf3 = v6793;
    *(uint8_t*)0x7fff001fedf2 = v6794;
    *(uint8_t*)0x7fff001fedf1 = v6795;
    *(uint128_t*)0x7fff001fedf0 = v7522;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffea0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint128_t*)0x7fff001fee00 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffeb0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t534;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee1f = v6849;
    *(uint8_t*)0x7fff001fee1e = v6850;
    *(uint8_t*)0x7fff001fee1d = v6851;
    *(uint8_t*)0x7fff001fee1c = v6852;
    *(uint8_t*)0x7fff001fee1b = v6853;
    *(uint8_t*)0x7fff001fee1a = v6854;
    *(uint8_t*)0x7fff001fee19 = v6855;
    *(uint8_t*)0x7fff001fee17 = v6838;
    *(uint8_t*)0x7fff001fee16 = v6839;
    *(uint8_t*)0x7fff001fee15 = v6840;
    *(uint8_t*)0x7fff001fee14 = v6841;
    *(uint8_t*)0x7fff001fee13 = v6842;
    *(uint8_t*)0x7fff001fee12 = v6843;
    *(uint8_t*)0x7fff001fee11 = v6844;
    *(uint128_t*)0x7fff001fee10 = v7599;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffec0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint128_t*)0x7fff001fee20 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffed0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x0;
    *(uint8_t*)0x7fff001fee3b = 0x0;
    *(uint8_t*)0x7fff001fee3a = 0x0;
    *(uint8_t*)0x7fff001fee39 = 0x0;
    *(uint8_t*)0x7fff001fee37 = 0x0;
    *(uint8_t*)0x7fff001fee36 = 0x0;
    *(uint8_t*)0x7fff001fee35 = 0x0;
    *(uint8_t*)0x7fff001fee34 = 0x0;
    *(uint8_t*)0x7fff001fee33 = 0x0;
    *(uint8_t*)0x7fff001fee32 = 0x0;
    *(uint8_t*)0x7fff001fee31 = 0x0;
    *(uint128_t*)0x7fff001fee30 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffee0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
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

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffef0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t535;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee5f = v6955;
    *(uint8_t*)0x7fff001fee5e = v6956;
    *(uint8_t*)0x7fff001fee5d = v6957;
    *(uint8_t*)0x7fff001fee5c = v6958;
    *(uint8_t*)0x7fff001fee5b = v6959;
    *(uint8_t*)0x7fff001fee5a = v6960;
    *(uint8_t*)0x7fff001fee59 = v6961;
    *(uint8_t*)0x7fff001fee58 = v6962;
    *(uint8_t*)0x7fff001fee57 = v6917;
    *(uint8_t*)0x7fff001fee56 = v6918;
    *(uint8_t*)0x7fff001fee55 = v6919;
    *(uint8_t*)0x7fff001fee54 = v6920;
    *(uint8_t*)0x7fff001fee53 = v6921;
    *(uint8_t*)0x7fff001fee52 = v6922;
    *(uint8_t*)0x7fff001fee51 = v6923;
    *(uint128_t*)0x7fff001fee50 = v7752;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff00;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x0;
    *(uint8_t*)0x7fff001fee6c = 0x0;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x0;
    *(uint8_t*)0x7fff001fee69 = 0x0;
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x0;
    *(uint8_t*)0x7fff001fee64 = 0x0;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x0;
    *(uint8_t*)0x7fff001fee61 = 0x0;
    *(uint128_t*)0x7fff001fee60 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff10;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x0;
    *(uint8_t*)0x7fff001fee7b = 0x0;
    *(uint8_t*)0x7fff001fee7a = 0x0;
    *(uint8_t*)0x7fff001fee79 = 0x0;
    *(uint128_t*)0x7fff001fee70 = 0x7fff001feff8;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff20;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x1;
    *(uint8_t*)0x7fff001fee8b = 0x40;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x3d;
    *(uint8_t*)0x7fff001fee87 = 0x0;
    *(uint8_t*)0x7fff001fee86 = 0x0;
    *(uint8_t*)0x7fff001fee85 = 0x0;
    *(uint8_t*)0x7fff001fee84 = 0x0;
    *(uint8_t*)0x7fff001fee83 = 0x0;
    *(uint8_t*)0x7fff001fee82 = 0x0;
    *(uint8_t*)0x7fff001fee81 = 0x0;
    *(uint128_t*)0x7fff001fee80 = 0x140003dc30000000000000000;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff30;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee9f = 0x0;
    *(uint8_t*)0x7fff001fee9e = 0x0;
    *(uint8_t*)0x7fff001fee9d = 0x0;
    *(uint8_t*)0x7fff001fee9c = 0x0;
    *(uint8_t*)0x7fff001fee9b = 0x0;
    *(uint8_t*)0x7fff001fee9a = 0x0;
    *(uint8_t*)0x7fff001fee99 = 0x0;
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x0;
    *(uint8_t*)0x7fff001fee93 = 0x0;
    *(uint8_t*)0x7fff001fee92 = 0x0;
    *(uint8_t*)0x7fff001fee91 = 0x0;
    *(uint128_t*)0x7fff001fee90 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff40;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feeaf = 0x0;
    *(uint8_t*)0x7fff001feeae = 0x0;
    *(uint8_t*)0x7fff001feead = 0x0;
    *(uint8_t*)0x7fff001feeac = 0x0;
    *(uint8_t*)0x7fff001feeab = 0x0;
    *(uint8_t*)0x7fff001feeaa = 0x0;
    *(uint8_t*)0x7fff001feea9 = 0x0;
    *(uint8_t*)0x7fff001feea7 = 0x0;
    *(uint8_t*)0x7fff001feea6 = 0x0;
    *(uint8_t*)0x7fff001feea5 = 0x0;
    *(uint8_t*)0x7fff001feea4 = 0x0;
    *(uint8_t*)0x7fff001feea3 = 0x0;
    *(uint8_t*)0x7fff001feea2 = 0x0;
    *(uint8_t*)0x7fff001feea1 = 0x0;
    *(uint128_t*)0x7fff001feea0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff50;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t536;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feebf = v7145;
    *(uint8_t*)0x7fff001feebe = v7146;
    *(uint8_t*)0x7fff001feebd = v7147;
    *(uint8_t*)0x7fff001feebc = v7148;
    *(uint8_t*)0x7fff001feebb = v7149;
    *(uint8_t*)0x7fff001feeba = v7150;
    *(uint8_t*)0x7fff001feeb9 = v7151;
    *(uint8_t*)0x7fff001feeb7 = v7134;
    *(uint8_t*)0x7fff001feeb6 = v7135;
    *(uint8_t*)0x7fff001feeb5 = v7136;
    *(uint8_t*)0x7fff001feeb4 = v7137;
    *(uint8_t*)0x7fff001feeb3 = v7138;
    *(uint8_t*)0x7fff001feeb2 = v7139;
    *(uint8_t*)0x7fff001feeb1 = v7140;
    *(uint128_t*)0x7fff001feeb0 = v7981;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff60;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t537;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feecf = v7167;
    *(uint8_t*)0x7fff001feece = v7168;
    *(uint8_t*)0x7fff001feecd = v7169;
    *(uint8_t*)0x7fff001feecc = v7170;
    *(uint8_t*)0x7fff001feecb = v7171;
    *(uint8_t*)0x7fff001feeca = v7172;
    *(uint8_t*)0x7fff001feec9 = v7173;
    *(uint8_t*)0x7fff001feec7 = v7156;
    *(uint8_t*)0x7fff001feec6 = v7157;
    *(uint8_t*)0x7fff001feec5 = v7158;
    *(uint8_t*)0x7fff001feec4 = v7159;
    *(uint8_t*)0x7fff001feec3 = v7160;
    *(uint8_t*)0x7fff001feec2 = v7161;
    *(uint8_t*)0x7fff001feec1 = v7162;
    *(uint128_t*)0x7fff001feec0 = v8020;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff70;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x0;
    *(uint8_t*)0x7fff001feedb = 0x0;
    *(uint8_t*)0x7fff001feeda = 0x0;
    *(uint8_t*)0x7fff001feed9 = 0x0;
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint128_t*)0x7fff001feed0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff80;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t538;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feeef = v7208;
    *(uint8_t*)0x7fff001feeee = v7209;
    *(uint8_t*)0x7fff001feeed = v7210;
    *(uint8_t*)0x7fff001feeec = v7211;
    *(uint8_t*)0x7fff001feeeb = v7212;
    *(uint8_t*)0x7fff001feeea = v7213;
    *(uint8_t*)0x7fff001feee9 = v7214;
    *(uint8_t*)0x7fff001feee7 = v7189;
    *(uint8_t*)0x7fff001feee6 = v7190;
    *(uint8_t*)0x7fff001feee5 = v7191;
    *(uint8_t*)0x7fff001feee4 = v7192;
    *(uint8_t*)0x7fff001feee3 = v7193;
    *(uint8_t*)0x7fff001feee2 = v7194;
    *(uint8_t*)0x7fff001feee1 = v7195;
    *(uint128_t*)0x7fff001feee0 = v8097;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff90;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x0;
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x0;
    *(uint8_t*)0x7fff001feef9 = 0x0;
    *(uint8_t*)0x7fff001feef7 = 0x0;
    *(uint8_t*)0x7fff001feef6 = 0x0;
    *(uint8_t*)0x7fff001feef5 = 0x0;
    *(uint8_t*)0x7fff001feef4 = 0x0;
    *(uint8_t*)0x7fff001feef3 = 0x0;
    *(uint8_t*)0x7fff001feef2 = 0x0;
    *(uint8_t*)0x7fff001feef1 = 0x0;
    *(uint128_t*)0x7fff001feef0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffa0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef0f = 0x0;
    *(uint8_t*)0x7fff001fef0e = 0x0;
    *(uint8_t*)0x7fff001fef0d = 0x0;
    *(uint8_t*)0x7fff001fef0c = 0x0;
    *(uint8_t*)0x7fff001fef0b = 0x0;
    *(uint8_t*)0x7fff001fef0a = 0x0;
    *(uint8_t*)0x7fff001fef09 = 0x0;
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x0;
    *(uint8_t*)0x7fff001fef04 = 0x0;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x0;
    *(uint8_t*)0x7fff001fef01 = 0x0;
    *(uint128_t*)0x7fff001fef00 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffb0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t539;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef1f = v7268;
    *(uint8_t*)0x7fff001fef1e = v7269;
    *(uint8_t*)0x7fff001fef1d = v7270;
    *(uint8_t*)0x7fff001fef1c = v7271;
    *(uint8_t*)0x7fff001fef1b = v7272;
    *(uint8_t*)0x7fff001fef1a = v7273;
    *(uint8_t*)0x7fff001fef19 = v7274;
    *(uint8_t*)0x7fff001fef17 = v7249;
    *(uint8_t*)0x7fff001fef16 = v7250;
    *(uint8_t*)0x7fff001fef15 = v7251;
    *(uint8_t*)0x7fff001fef14 = v7252;
    *(uint8_t*)0x7fff001fef13 = v7253;
    *(uint8_t*)0x7fff001fef12 = v7254;
    *(uint8_t*)0x7fff001fef11 = v7255;
    *(uint128_t*)0x7fff001fef10 = v8212;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffc0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t540;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef2f = v7298;
    *(uint8_t*)0x7fff001fef2e = v7299;
    *(uint8_t*)0x7fff001fef2d = v7300;
    *(uint8_t*)0x7fff001fef2c = v7301;
    *(uint8_t*)0x7fff001fef2b = v7302;
    *(uint8_t*)0x7fff001fef2a = v7303;
    *(uint8_t*)0x7fff001fef29 = v7304;
    *(uint8_t*)0x7fff001fef27 = v7279;
    *(uint8_t*)0x7fff001fef26 = v7280;
    *(uint8_t*)0x7fff001fef25 = v7281;
    *(uint8_t*)0x7fff001fef24 = v7282;
    *(uint8_t*)0x7fff001fef23 = v7283;
    *(uint8_t*)0x7fff001fef22 = v7284;
    *(uint8_t*)0x7fff001fef21 = v7285;
    *(uint128_t*)0x7fff001fef20 = v8251;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffd0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t541;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef3f = v7309;
    *(uint8_t*)0x7fff001fef3e = v7310;
    *(uint8_t*)0x7fff001fef3d = v7311;
    *(uint8_t*)0x7fff001fef3c = v7312;
    *(uint8_t*)0x7fff001fef3b = v7313;
    *(uint8_t*)0x7fff001fef3a = v7314;
    *(uint8_t*)0x7fff001fef39 = v7315;
    *(uint8_t*)0x7fff001fef37 = v7290;
    *(uint8_t*)0x7fff001fef36 = v7291;
    *(uint8_t*)0x7fff001fef35 = v7292;
    *(uint8_t*)0x7fff001fef34 = v7293;
    *(uint8_t*)0x7fff001fef33 = v7294;
    *(uint8_t*)0x7fff001fef32 = v7295;
    *(uint8_t*)0x7fff001fef31 = v7296;
    *(uint128_t*)0x7fff001fef30 = v8290;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffe0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x0;
    *(uint8_t*)0x7fff001fef44 = 0x0;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x0;
    *(uint8_t*)0x7fff001fef41 = 0x0;
    *(uint128_t*)0x7fff001fef40 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffff0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef5f = 0x0;
    *(uint8_t*)0x7fff001fef5e = 0x0;
    *(uint8_t*)0x7fff001fef5d = 0x0;
    *(uint8_t*)0x7fff001fef5c = 0x0;
    *(uint8_t*)0x7fff001fef5b = 0x0;
    *(uint8_t*)0x7fff001fef5a = 0x0;
    *(uint8_t*)0x7fff001fef59 = 0x0;
    *(uint8_t*)0x7fff001fef57 = 0x0;
    *(uint8_t*)0x7fff001fef56 = 0x0;
    *(uint8_t*)0x7fff001fef55 = 0x0;
    *(uint8_t*)0x7fff001fef54 = 0x0;
    *(uint8_t*)0x7fff001fef53 = 0x0;
    *(uint8_t*)0x7fff001fef52 = 0x0;
    *(uint8_t*)0x7fff001fef51 = 0x0;
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14140711f: push rbp
    *(uint8_t*)0x7fff001fedc7 = t504;
    *(uint8_t*)0x7fff001fedc6 = t505;
    *(uint8_t*)0x7fff001fedc5 = t506;
    *(uint8_t*)0x7fff001fedc4 = t507;
    *(uint8_t*)0x7fff001fedc3 = t508;
    *(uint8_t*)0x7fff001fedc2 = t509;
    *(uint8_t*)0x7fff001fedc1 = t510;
    *(uint64_t*)0x7fff001fedc0 = v6707;

    // 0x14140712b: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001fedaf = t542;
    *(uint8_t*)0x7fff001fedae = t543;
    *(uint8_t*)0x7fff001fedad = t544;
    *(uint8_t*)0x7fff001fedac = t545;
    *(uint8_t*)0x7fff001fedab = t546;
    *(uint8_t*)0x7fff001fedaa = t547;
    *(uint8_t*)0x7fff001feda9 = t548;
    *(uint64_t*)0x7fff001feda8 = v8446;

    // 0x141407139: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001feda7 = t549;
    *(uint8_t*)0x7fff001feda6 = t550;
    *(uint8_t*)0x7fff001feda5 = t551;
    *(uint8_t*)0x7fff001feda4 = t552;
    *(uint8_t*)0x7fff001feda3 = t553;
    *(uint8_t*)0x7fff001feda2 = t554;
    *(uint8_t*)0x7fff001feda1 = t555;
    *(uint64_t*)0x7fff001feda0 = v8461;

    // 0x141407145: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fed9f = t556;
    *(uint8_t*)0x7fff001fed9e = t557;
    *(uint8_t*)0x7fff001fed9d = t558;
    *(uint8_t*)0x7fff001fed9c = t559;
    *(uint8_t*)0x7fff001fed9b = t560;
    *(uint8_t*)0x7fff001fed9a = t561;
    *(uint8_t*)0x7fff001fed99 = t562;
    *(uint64_t*)0x7fff001fed98 = v8474;

    // 0x141407161: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fed97 = t563;
    *(uint8_t*)0x7fff001fed96 = t564;
    *(uint8_t*)0x7fff001fed95 = t565;
    *(uint8_t*)0x7fff001fed94 = t566;
    *(uint8_t*)0x7fff001fed93 = t567;
    *(uint8_t*)0x7fff001fed92 = t568;
    *(uint8_t*)0x7fff001fed91 = t569;
    *(uint64_t*)0x7fff001fed90 = v8491;

    // 0x14140717d: mov qword ptr [rsi - 8], rcx
    *(uint8_t*)0x7fff001feff7 = t549;
    *(uint8_t*)0x7fff001feff6 = t550;
    *(uint8_t*)0x7fff001feff5 = t551;
    *(uint8_t*)0x7fff001feff4 = t552;
    *(uint8_t*)0x7fff001feff3 = t553;
    *(uint8_t*)0x7fff001feff2 = t554;
    *(uint8_t*)0x7fff001feff1 = t555;
    *(uint64_t*)0x7fff001feff0 = v8461;

    // 0x141407181: mov qword ptr [rsi - 0x10], rax
    *(uint8_t*)0x7fff001fefef = t556;
    *(uint8_t*)0x7fff001fefee = t557;
    *(uint8_t*)0x7fff001fefed = t558;
    *(uint8_t*)0x7fff001fefec = t559;
    *(uint8_t*)0x7fff001fefeb = t560;
    *(uint8_t*)0x7fff001fefea = t561;
    *(uint8_t*)0x7fff001fefe9 = t562;
    *(uint64_t*)0x7fff001fefe8 = v8474;

    // 0x141407185: mov qword ptr [rsi - 0x18], r13
    *(uint8_t*)0x7fff001fefe7 = t570;
    *(uint8_t*)0x7fff001fefe6 = t571;
    *(uint8_t*)0x7fff001fefe5 = t572;
    *(uint8_t*)0x7fff001fefe4 = t573;
    *(uint8_t*)0x7fff001fefe3 = t574;
    *(uint8_t*)0x7fff001fefe2 = t575;
    *(uint8_t*)0x7fff001fefe1 = t576;
    *(uint64_t*)0x7fff001fefe0 = v8506;

    // 0x141407189: mov qword ptr [rsi - 0x20], r14
    *(uint8_t*)0x7fff001fefdf = t577;
    *(uint8_t*)0x7fff001fefde = t578;
    *(uint8_t*)0x7fff001fefdd = t579;
    *(uint8_t*)0x7fff001fefdc = t580;
    *(uint8_t*)0x7fff001fefdb = t581;
    *(uint8_t*)0x7fff001fefda = t582;
    *(uint8_t*)0x7fff001fefd9 = t583;
    *(uint64_t*)0x7fff001fefd8 = v8504;

    // 0x14140718d: mov qword ptr [rsi - 0x28], 0xeacf907
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0xe;
    *(uint8_t*)0x7fff001fefd2 = 0xac;
    *(uint8_t*)0x7fff001fefd1 = 0xf9;
    *(uint64_t*)0x7fff001fefd0 = 0xeacf907;

    // 0x141407199: test r11, r11
    *(bytes<0>*)<sym> = v8508;

    // 0x1414071a8: mov qword ptr [r9 + 0x373f55], rcx
    *(uint8_t*)0x140377d1f = 0x0;
    *(uint8_t*)0x140377d1e = 0x0;
    *(uint8_t*)0x140377d1d = 0x7f;
    *(uint8_t*)0x140377d1c = 0xff;
    *(uint8_t*)0x140377d1b = 0x0;
    *(uint8_t*)0x140377d1a = 0x1f;
    *(uint8_t*)0x140377d19 = 0xef;
    *(uint64_t*)0x140377d18 = v8578;

    // 0x1414071b5: cmp rax, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x1414071cb: test bl, bl
    *(bytes<0>*)<sym> = t584;

    // 0x1414071e3: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fedb7 = t585;
    *(uint8_t*)0x7fff001fedb6 = t586;
    *(uint8_t*)0x7fff001fedb5 = t587;
    *(uint8_t*)0x7fff001fedb4 = t588;
    *(uint8_t*)0x7fff001fedb3 = t589;
    *(uint8_t*)0x7fff001fedb2 = t590;
    *(uint8_t*)0x7fff001fedb1 = t591;
    *(uint64_t*)0x7fff001fedb0 = v8634;

    // 0x141407226: test bl, bl
    *(bytes<0>*)<sym> = t584;

    // 0x14140723f: test bl, bl
    *(bytes<0>*)<sym> = t584;

    // 0x141407246: test bl, bl
    *(bytes<0>*)<sym> = t584;

    // 0x14140725b: mov qword ptr [rbx], r9
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x1;
    *(uint8_t*)0x7fff001fef9b = 0x40;
    *(uint8_t*)0x7fff001fef9a = 0x14;
    *(uint8_t*)0x7fff001fef99 = 0xff;
    *(uint64_t*)0x7fff001fef98 = v8724;

    // 0x14140725e: mov qword ptr [r12], rax
    *(uint8_t*)0x7fff001fedd7 = t592;
    *(uint8_t*)0x7fff001fedd6 = t593;
    *(uint8_t*)0x7fff001fedd5 = t594;
    *(uint8_t*)0x7fff001fedd4 = t595;
    *(uint8_t*)0x7fff001fedd3 = t596;
    *(uint8_t*)0x7fff001fedd2 = t597;
    *(uint8_t*)0x7fff001fedd1 = t598;
    *(uint64_t*)0x7fff001fedd0 = v8709;

    // 0x141407262: mov qword ptr [r12 + 0x28], r8
    *(uint8_t*)0x7fff001fedff = t599;
    *(uint8_t*)0x7fff001fedfe = t600;
    *(uint8_t*)0x7fff001fedfd = t601;
    *(uint8_t*)0x7fff001fedfc = t602;
    *(uint8_t*)0x7fff001fedfb = t603;
    *(uint8_t*)0x7fff001fedfa = t604;
    *(uint8_t*)0x7fff001fedf9 = t605;
    *(uint64_t*)0x7fff001fedf8 = v8687;

    // 0x141407267: mov qword ptr [r12 + 0x48], rdx
    *(uint8_t*)0x7fff001fee1f = t606;
    *(uint8_t*)0x7fff001fee1e = t607;
    *(uint8_t*)0x7fff001fee1d = t608;
    *(uint8_t*)0x7fff001fee1c = t609;
    *(uint8_t*)0x7fff001fee1b = t610;
    *(uint8_t*)0x7fff001fee1a = t611;
    *(uint8_t*)0x7fff001fee19 = t612;
    *(uint64_t*)0x7fff001fee18 = v8689;

    // 0x14140726c: mov qword ptr [r12 + 0x80], r11
    *(uint8_t*)0x7fff001fee57 = t613;
    *(uint8_t*)0x7fff001fee56 = t614;
    *(uint8_t*)0x7fff001fee55 = t615;
    *(uint8_t*)0x7fff001fee54 = t616;
    *(uint8_t*)0x7fff001fee53 = t617;
    *(uint8_t*)0x7fff001fee52 = t618;
    *(uint8_t*)0x7fff001fee51 = t619;
    *(uint64_t*)0x7fff001fee50 = v8691;

    // 0x141407278: mov qword ptr [r12 + 0xa0], rsi
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x7f;
    *(uint8_t*)0x7fff001fee74 = 0xff;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x1f;
    *(uint8_t*)0x7fff001fee71 = 0xef;
    *(uint64_t*)0x7fff001fee70 = v8787;

    // 0x141407280: mov qword ptr [r12 + 0xe0], rcx
    *(uint8_t*)0x7fff001feeb7 = t620;
    *(uint8_t*)0x7fff001feeb6 = t621;
    *(uint8_t*)0x7fff001feeb5 = t622;
    *(uint8_t*)0x7fff001feeb4 = t623;
    *(uint8_t*)0x7fff001feeb3 = t624;
    *(uint8_t*)0x7fff001feeb2 = t625;
    *(uint8_t*)0x7fff001feeb1 = t626;
    *(uint64_t*)0x7fff001feeb0 = v8693;

    // 0x141407288: mov qword ptr [r12 + 0xe8], r15
    *(uint8_t*)0x7fff001feebf = t627;
    *(uint8_t*)0x7fff001feebe = t628;
    *(uint8_t*)0x7fff001feebd = t629;
    *(uint8_t*)0x7fff001feebc = t630;
    *(uint8_t*)0x7fff001feebb = t631;
    *(uint8_t*)0x7fff001feeba = t632;
    *(uint8_t*)0x7fff001feeb9 = t633;
    *(uint64_t*)0x7fff001feeb8 = v8628;

    // 0x141407290: mov qword ptr [r12 + 0x148], r14
    *(uint8_t*)0x7fff001fef1f = t634;
    *(uint8_t*)0x7fff001fef1e = t635;
    *(uint8_t*)0x7fff001fef1d = t636;
    *(uint8_t*)0x7fff001fef1c = t637;
    *(uint8_t*)0x7fff001fef1b = t638;
    *(uint8_t*)0x7fff001fef1a = t639;
    *(uint8_t*)0x7fff001fef19 = t640;
    *(uint64_t*)0x7fff001fef18 = v8659;

    // 0x141407298: mov qword ptr [r12 + 0x150], r13
    *(uint8_t*)0x7fff001fef27 = t641;
    *(uint8_t*)0x7fff001fef26 = t642;
    *(uint8_t*)0x7fff001fef25 = t643;
    *(uint8_t*)0x7fff001fef24 = t644;
    *(uint8_t*)0x7fff001fef23 = t645;
    *(uint8_t*)0x7fff001fef22 = t646;
    *(uint8_t*)0x7fff001fef21 = t647;
    *(uint64_t*)0x7fff001fef20 = v8663;

    // 0x1414072a0: mov qword ptr [r12 + 0x168], r10
    *(uint8_t*)0x7fff001fef3f = t648;
    *(uint8_t*)0x7fff001fef3e = t649;
    *(uint8_t*)0x7fff001fef3d = t650;
    *(uint8_t*)0x7fff001fef3c = t651;
    *(uint8_t*)0x7fff001fef3b = t652;
    *(uint8_t*)0x7fff001fef3a = t653;
    *(uint8_t*)0x7fff001fef39 = t654;
    *(uint64_t*)0x7fff001fef38 = v8667;

    // 0x14040cf86: call 0x14038d3d8
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x1;
    *(uint8_t*)0x7fff001fedcb = 0x40;
    *(uint8_t*)0x7fff001fedca = 0x40;
    *(uint8_t*)0x7fff001fedc9 = 0xcf;
    *(uint64_t*)0x7fff001fedc8 = 0x14040cf8b;

    // 0x14040cf93: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x1;
    *(uint8_t*)0x7fff001fef8b = 0x40;
    *(uint8_t*)0x7fff001fef8a = 0x40;
    *(uint8_t*)0x7fff001fef89 = 0xcf;
    *(uint64_t*)0x7fff001fef88 = 0x14040cf97;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001fef87 = t655;
    *(uint8_t*)0x7fff001fef86 = t656;
    *(uint8_t*)0x7fff001fef85 = t657;
    *(uint8_t*)0x7fff001fef84 = t658;
    *(uint8_t*)0x7fff001fef83 = t659;
    *(uint8_t*)0x7fff001fef82 = t660;
    *(uint8_t*)0x7fff001fef81 = t661;
    *(uint64_t*)0x7fff001fef80 = v8901;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fef7f = t662;
    *(uint8_t*)0x7fff001fef7e = t663;
    *(uint8_t*)0x7fff001fef7d = t664;
    *(uint8_t*)0x7fff001fef7c = t665;
    *(uint8_t*)0x7fff001fef7b = t666;
    *(uint8_t*)0x7fff001fef7a = t667;
    *(uint8_t*)0x7fff001fef79 = t668;
    *(uint64_t*)0x7fff001fef78 = v8909;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fef77 = t669;
    *(uint8_t*)0x7fff001fef76 = t670;
    *(uint8_t*)0x7fff001fef75 = t671;
    *(uint8_t*)0x7fff001fef74 = t672;
    *(uint8_t*)0x7fff001fef73 = t673;
    *(uint8_t*)0x7fff001fef72 = t674;
    *(uint8_t*)0x7fff001fef71 = t675;
    *(uint64_t*)0x7fff001fef70 = v8941;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fef6f = t676;
    *(uint8_t*)0x7fff001fef6e = t677;
    *(uint8_t*)0x7fff001fef6d = t678;
    *(uint8_t*)0x7fff001fef6c = t679;
    *(uint8_t*)0x7fff001fef6b = t680;
    *(uint8_t*)0x7fff001fef6a = t681;
    *(uint8_t*)0x7fff001fef69 = t682;
    *(uint64_t*)0x7fff001fef68 = v8939;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x1;
    *(uint8_t*)0x7fff001fef3b = 0x40;
    *(uint8_t*)0x7fff001fef3a = 0x15;
    *(uint8_t*)0x7fff001fef39 = 0x0;
    *(uint64_t*)0x7fff001fef38 = 0x14015000c;

    // 0x5be889171ed89de6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t683;
    *(uint8_t*)0x0 = t683;

    // 0x5be889171ed89de8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t684;
    *(uint8_t*)0x0 = t684;

    // 0x5be889171ed89dea: add byte ptr [rax], al
    *(uint8_t*)0x0 = t685;
    *(uint8_t*)0x0 = t685;

    // 0x5be889171ed89dec: add byte ptr [rax], al
    *(uint8_t*)0x0 = t686;
    *(uint8_t*)0x0 = t686;

    // 0x5be889171ed89dee: add byte ptr [rax], al
    *(uint8_t*)0x0 = t687;
    *(uint8_t*)0x0 = t687;

    // 0x5be889171ed89df0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t688;
    *(uint8_t*)0x0 = t688;

    // 0x5be889171ed89df2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t689;
    *(uint8_t*)0x0 = t689;

    // 0x5be889171ed89df4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t690;
    *(uint8_t*)0x0 = t690;

    // 0x5be889171ed89df6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t691;
    *(uint8_t*)0x0 = t691;

    // 0x5be889171ed89df8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t692;
    *(uint8_t*)0x0 = t692;

    // 0x5be889171ed89dfa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t693;
    *(uint8_t*)0x0 = t693;

    // 0x5be889171ed89dfc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t694;
    *(uint8_t*)0x0 = t694;

    // 0x5be889171ed89dfe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t695;
    *(uint8_t*)0x0 = t695;

    // 0x5be889171ed89e00: add byte ptr [rax], al
    *(uint8_t*)0x0 = t696;
    *(uint8_t*)0x0 = t696;

    // 0x5be889171ed89e02: add byte ptr [rax], al
    *(uint8_t*)0x0 = t697;
    *(uint8_t*)0x0 = t697;

    // 0x5be889171ed89e04: add byte ptr [rax], al
    *(uint8_t*)0x0 = t698;
    *(uint8_t*)0x0 = t698;

    // 0x5be889171ed89e06: add byte ptr [rax], al
    *(uint8_t*)0x0 = t699;
    *(uint8_t*)0x0 = t699;

    // 0x5be889171ed89e08: add byte ptr [rax], al
    *(uint8_t*)0x0 = t700;
    *(uint8_t*)0x0 = t700;

    // 0x5be889171ed89e0a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t701;
    *(uint8_t*)0x0 = t701;

    // 0x5be889171ed89e0c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t702;
    *(uint8_t*)0x0 = t702;

    // 0x5be889171ed89e0e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t703;
    *(uint8_t*)0x0 = t703;

    // 0x5be889171ed89e10: add byte ptr [rax], al
    *(uint8_t*)0x0 = t704;
    *(uint8_t*)0x0 = t704;

    // 0x5be889171ed89e12: add byte ptr [rax], al
    *(uint8_t*)0x0 = t705;
    *(uint8_t*)0x0 = t705;

    // 0x5be889171ed89e14: add byte ptr [rax], al
    *(uint8_t*)0x0 = t706;
    *(uint8_t*)0x0 = t706;

    // 0x5be889171ed89e16: add byte ptr [rax], al
    *(uint8_t*)0x0 = t707;
    *(uint8_t*)0x0 = t707;

    // 0x5be889171ed89e18: add byte ptr [rax], al
    *(uint8_t*)0x0 = t708;
    *(uint8_t*)0x0 = t708;

    // 0x5be889171ed89e1a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t709;
    *(uint8_t*)0x0 = t709;

    // 0x5be889171ed89e1c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t710;
    *(uint8_t*)0x0 = t710;

    // 0x5be889171ed89e1e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t711;
    *(uint8_t*)0x0 = t711;

    // 0x5be889171ed89e20: add byte ptr [rax], al
    *(uint8_t*)0x0 = t712;
    *(uint8_t*)0x0 = t712;

    // 0x5be889171ed89e22: add byte ptr [rax], al
    *(uint8_t*)0x0 = t713;
    *(uint8_t*)0x0 = t713;

    // 0x5be889171ed89e24: add byte ptr [rax], al
    *(uint8_t*)0x0 = t714;
    *(uint8_t*)0x0 = t714;

    // 0x5be889171ed89e26: add byte ptr [rax], al
    *(uint8_t*)0x0 = t715;
    *(uint8_t*)0x0 = t715;

    // 0x5be889171ed89e28: add byte ptr [rax], al
    *(uint8_t*)0x0 = t716;
    *(uint8_t*)0x0 = t716;

    // 0x5be889171ed89e2a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t717;
    *(uint8_t*)0x0 = t717;

    // 0x5be889171ed89e2c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t718;
    *(uint8_t*)0x0 = t718;

    // 0x5be889171ed89e2e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t719;
    *(uint8_t*)0x0 = t719;

    // 0x5be889171ed89e30: add byte ptr [rax], al
    *(uint8_t*)0x0 = t720;
    *(uint8_t*)0x0 = t720;

    // 0x5be889171ed89e32: add byte ptr [rax], al
    *(uint8_t*)0x0 = t721;
    *(uint8_t*)0x0 = t721;

    // 0x5be889171ed89e34: add byte ptr [rax], al
    *(uint8_t*)0x0 = t722;
    *(uint8_t*)0x0 = t722;

    // 0x5be889171ed89e36: add byte ptr [rax], al
    *(uint8_t*)0x0 = t723;
    *(uint8_t*)0x0 = t723;

    // 0x5be889171ed89e38: add byte ptr [rax], al
    *(uint8_t*)0x0 = t724;
    *(uint8_t*)0x0 = t724;

    // 0x5be889171ed89e3a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t725;
    *(uint8_t*)0x0 = t725;
```
