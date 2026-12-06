# Devirtualized pseudocode — chain driver_14044ee08

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14044ee08` |
| seed | `0xa29b170c79295a21` |
| insns_emulated | `3605` |
| expected_insns | `915` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1a250b10d72eb5a2` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 900 |
| raw mem_writes | 6280 |
| stmts after lifting | 2062 |
| constant-only writes before fold | 991 |
| constant-only writes after fold  | 991 |
| byte-stores coalesced | 98 |
| stmts killed by DCE | 475 |
| CSE duplicate RHS avoided | 59 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.43 |

## Final register state (meta.final_regs)

```
   rax = 0x9910d0a4264aca68
   rcx = 0xed13076c074f7b04
   rdx = 0x1a250b10d72ea150
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefb8
   rip = 0x1a250b10d72eb5a4
```

## CSE common sub-expressions

```
    t1 = (v4042 ^ v4038)
    t2 = (v4044 * v4038)
    t3 = (v4055 >> 0x3c)
    t4 = (v4064 >> 0x20)
    t5 = (v4066 >> (zext<64>(extract<7:0>(v4057)) & 0x3f))
    t6 = (v4082 ^ v4080)
    t7 = (v4084 * v4080)
    t8 = (v4095 >> 0x3c)
    t9 = (v4104 >> 0x20)
   t10 = (v4106 >> (zext<64>(extract<7:0>(v4097)) & 0x3f))
   t11 = (v4073 ^ v4051)
   t12 = (v4120 * v4038)
   t13 = (v4113 ^ v4091)
   t14 = (v4131 * v4080)
   t15 = (v4127 ^ v4138)
   t16 = (v4149 + v4142)
   t17 = (v4161 ^ v4159)
   t18 = (v4163 * v4159)
   t19 = (v4174 >> 0x3c)
   t20 = (v4183 >> 0x20)
   t21 = (v4185 >> (zext<64>(extract<7:0>(v4176)) & 0x3f))
   t22 = (v4192 ^ v4170)
   t23 = (v4199 * v4159)
   t24 = (v4206 ^ v4138)
   t25 = (v4217 ^ v4210)
   t26 = (v4228 ^ v4226)
   t27 = (v4230 * v4226)
   t28 = (v4241 >> 0x3c)
   t29 = (v4250 >> 0x20)
   t30 = (v4252 >> (zext<64>(extract<7:0>(v4243)) & 0x3f))
   t31 = (v4259 ^ v4237)
   t32 = (v4266 * v4226)
   t33 = (v4273 ^ v4138)
   t34 = (v4284 ^ v4277)
   t35 = (v4286 | v4219)
   t36 = concat(0x0, ((v4320 == 1) ? 0x1 : 0x0))
   t37 = (v4326 ^ v4324)
   t38 = (v4328 * v4324)
   t39 = (v4339 >> 0x3c)
   t40 = (v4348 >> 0x20)
   t41 = (v4350 >> (zext<64>(extract<7:0>(v4341)) & 0x3f))
   t42 = (v4357 ^ v4335)
   t43 = (v4364 * v4324)
   t44 = (v4371 ^ v4138)
   t45 = concat(0x0, ((v4390 == 1) ? 0x1 : 0x0))
   t46 = zext<?>(v4396)
   t47 = (v4421 ^ v4417)
   t48 = (v4423 * v4417)
   t49 = (v4434 >> 0x3c)
   t50 = (v4443 >> 0x20)
   t51 = (v4445 >> (zext<64>(extract<7:0>(v4436)) & 0x3f))
   t52 = (v4461 ^ v4459)
   t53 = (v4465 * v4459)
   t54 = (v4476 >> 0x3c)
   t55 = (v4485 >> 0x20)
   t56 = (v4487 >> (zext<64>(extract<7:0>(v4478)) & 0x3f))
   t57 = (v4452 ^ v4430)
   t58 = (v4501 * v4417)
   t59 = (v4494 ^ v4472)
   t60 = (v4512 * v4459)
   t61 = (v4508 ^ v4519)
   t62 = (v4530 ^ v4523)
   t63 = (v4541 ^ v4539)
   t64 = (v4543 * v4539)
   t65 = (v4554 >> 0x3c)
   t66 = (v4563 >> 0x20)
   t67 = (v4565 >> (zext<64>(extract<7:0>(v4556)) & 0x3f))
   t68 = (v4572 ^ v4550)
   t69 = (v4579 * v4539)
   t70 = (v4586 ^ v4519)
   t71 = (v4597 ^ v4590)
   t72 = (v4151 * v4404)
   t73 = (v4632 - v4606)
   t74 = (v4599 | v4532)
   t75 = concat(0x0, ((v4651 == 1) ? 0x1 : 0x0))
   t76 = (v4657 ^ v4655)
   t77 = (v4659 * v4655)
   t78 = (v4670 >> 0x3c)
   t79 = (v4679 >> 0x20)
   t80 = (v4681 >> (zext<64>(extract<7:0>(v4672)) & 0x3f))
   t81 = (v4688 ^ v4666)
   t82 = (v4695 * v4655)
   t83 = concat(0x0, (0x1 & ((v4651 == 1) ? 0x1 : 0x0)))
   t84 = (v4702 ^ v4519)
   t85 = concat(0x0, ((v4730 == 1) ? 0x1 : 0x0))
   t86 = zext<?>(v4737)
   t87 = zext<?>(v4740)
   t88 = (v4763 ^ v4761)
   t89 = (v4765 * v4761)
   t90 = (v4776 >> 0x3c)
   t91 = (v4785 >> 0x20)
   t92 = (v4787 >> (zext<64>(extract<7:0>(v4778)) & 0x3f))
   t93 = (v4794 ^ v4772)
   t94 = (v4801 * v4761)
   t95 = (v4808 ^ v4519)
   t96 = (v4642 + v4606)
   t97 = (v4838 - v4830)
   t98 = (v4848 + v4840)
   t99 = (v4850 * v4748)
  t100 = (v4866 ^ v4862)
  t101 = (v4868 * v4862)
  t102 = (v4879 >> 0x3c)
  t103 = (v4888 >> 0x20)
  t104 = (v4890 >> (zext<64>(extract<7:0>(v4881)) & 0x3f))
  t105 = (v4858 + v4830)
  t106 = (v4897 ^ v4875)
  t107 = (v4912 * v4862)
  t108 = (v4925 ^ v4923)
  t109 = (v4927 * v4923)
  t110 = (v4938 >> 0x3c)
  t111 = (v4947 >> 0x20)
  t112 = (v4949 >> (zext<64>(extract<7:0>(v4940)) & 0x3f))
  t113 = (v4956 ^ v4934)
  t114 = (v4963 * v4923)
  t115 = (v4919 ^ v4970)
  t116 = (v4981 ^ v4974)
  t117 = (v4992 ^ v4990)
  t118 = (v4994 * v4990)
  t119 = (v5005 >> 0x3c)
  t120 = (v5014 >> 0x20)
  t121 = (v5016 >> (zext<64>(extract<7:0>(v5007)) & 0x3f))
  t122 = (v5023 ^ v5001)
  t123 = (v5030 * v4990)
  t124 = (v5037 ^ v4970)
  t125 = (v5050 ^ v5048)
  t126 = (v5052 * v5048)
  t127 = (v5063 >> 0x3c)
  t128 = (v5072 >> 0x20)
  t129 = (v5074 >> (zext<64>(extract<7:0>(v5065)) & 0x3f))
  t130 = (v5088 ^ v5041)
  t131 = (v5090 | v4983)
  t132 = (v5081 ^ v5059)
  t133 = (v5104 * v5048)
  t134 = (v5111 ^ v4970)
  t135 = (v5122 ^ v5115)
  t136 = (v5140 - v4904)
  t137 = (v5124 | v5097)
  t138 = concat(0x0, ((v5179 == 1) ? 0x1 : 0x0))
  t139 = (v5187 ^ v5185)
  t140 = (v5189 * v5185)
  t141 = (v5200 >> 0x3c)
  t142 = (v5209 >> 0x20)
  t143 = (v5211 >> (zext<64>(extract<7:0>(v5202)) & 0x3f))
  t144 = zext<?>(v5225)
  t145 = (v5218 ^ v5196)
  t146 = (v5246 * v5185)
  t147 = (v5253 ^ v4970)
  t148 = (v5257 - v4904)
  t149 = (v5264 - v5163)
  t150 = (v5280 + v5272)
  t151 = (v5294 ^ v5290)
  t152 = (v5296 * v5290)
  t153 = (v5307 >> 0x3c)
  t154 = (v5316 >> 0x20)
  t155 = (v5318 >> (zext<64>(extract<7:0>(v5309)) & 0x3f))
  t156 = (v4463 ^ v5332)
  t157 = (v5334 * v5332)
  t158 = (v5345 >> 0x3c)
  t159 = (v5354 >> 0x20)
  t160 = (v5356 >> (zext<64>(extract<7:0>(v5347)) & 0x3f))
  t161 = (v5325 ^ v5303)
  t162 = (v5370 * v5290)
  t163 = (v5363 ^ v5341)
  t164 = (v5381 * v5332)
  t165 = (v5377 ^ v5388)
  t166 = (v5399 ^ v5392)
  t167 = (v5410 ^ v5408)
  t168 = (v5412 * v5408)
  t169 = (v5423 >> 0x3c)
  t170 = (v5432 >> 0x20)
  t171 = (v5434 >> (zext<64>(extract<7:0>(v5425)) & 0x3f))
  t172 = (v5441 ^ v5419)
  t173 = (v5448 * v5408)
  t174 = (v5455 ^ v5388)
  t175 = (v5466 ^ v5459)
  t176 = (v5292 ^ v5475)
  t177 = (v5477 * v5475)
  t178 = (v5488 >> 0x3c)
  t179 = (v5497 >> 0x20)
  t180 = (v5499 >> (zext<64>(extract<7:0>(v5490)) & 0x3f))
  t181 = (v5468 | v5401)
  t182 = (v5506 ^ v5484)
  t183 = (v5520 * v5475)
  t184 = (v5527 ^ v5388)
  t185 = (v5538 ^ v5531)
  t186 = (v5282 * v5233)
  t187 = (v5163 + v5547)
  t188 = (v5562 + v4904)
  t189 = (v5572 - v5564)
  t190 = (v5540 | v5513)
  t191 = concat(0x0, ((v5604 == 1) ? 0x1 : 0x0))
  t192 = zext<?>(v5610)
  t193 = (v5689 - v4904)
  t194 = (v5696 - v5163)
  t195 = (v5704 - v5547)
  t196 = (v5728 + v5720)
  t197 = (v5564 + v2792)
  t198 = (v5754 + v5746)
  t199 = zext<?>(v5789)
  t200 = zext<?>(v5794)
  t201 = zext<?>(v5802)
  t202 = zext<?>(v5811)
  t203 = zext<?>(v5818)
  t204 = (v5827 >> 0x17)
  t205 = zext<?>(v5845)
  t206 = zext<?>(v5864)
  t207 = zext<?>(v5872)
  t208 = (v5880 >> 0x18)
  t209 = zext<?>(v5898)
  t210 = concat(0x0, (((~(v5917) & ~(v5921)) == 1) ? 0x1 : 0x0))
  t211 = concat(0x0, (((~(v5934) & ~(v5938)) == 1) ? 0x1 : 0x0))
  t212 = zext<?>(v5942)
  t213 = zext<?>(v5953)
  t214 = zext<?>(v5961)
  t215 = zext<?>(v5970)
  t216 = zext<?>(v5979)
  t217 = (v5971 << 0x18)
  t218 = (v5873 | v5987)
  t219 = (v6003 >> 0x2f)
  t220 = (v6030 >> 0x30)
  t221 = concat(0x0, (((~(v6072) & ~(v6076)) == 1) ? 0x1 : 0x0))
  t222 = zext<?>(v6080)
  t223 = concat(0x0, ((v6101 == 1) ? 0x1 : 0x0))
  t224 = zext<?>(v6105)
  t225 = zext<?>(v6113)
  t226 = concat(0x0, (((~(v6130) & ~(v6134)) == 1) ? 0x1 : 0x0))
  t227 = zext<?>(v6138)
  t228 = zext<?>(v6147)
  t229 = concat(0x0, ((v6168 == 1) ? 0x1 : 0x0))
  t230 = zext<?>(v6172)
  t231 = zext<?>(v6180)
  t232 = zext<?>(v6196)
  t233 = zext<?>(v6201)
  t234 = zext<?>(v6210)
  t235 = zext<?>(v6219)
  t236 = (v6228 & v5994)
  t237 = (v6220 << 0x30)
  t238 = (v6230 | v6237)
  t239 = (v6291 - v6244)
  t240 = (v6301 * v6273)
  t241 = (v6244 + v6305)
  t242 = (v6317 - v6309)
  t243 = (v6305 + v6327)
  t244 = (v6303 - v6331)
  t245 = (v6351 & v6347)
  t246 = (v6353 + v6353)
  t247 = (v6349 + v6347)
  t248 = (v6368 - v6360)
  t249 = (v6370 & v6380)
  t250 = (v6372 & v6380)
  t251 = (v6339 * v6400)
  t252 = (v6309 + v6327)
  t253 = (v6422 + v6418)
  t254 = (v6432 >> 0x25)
  t255 = (v6441 >> 0x24)
  t256 = zext<?>(v6450)
  t257 = concat(0x0, (((~(v6467) & ~(v6471)) == 1) ? 0x1 : 0x0))
  t258 = zext<?>(v6475)
  t259 = zext<?>(v6497)
  t260 = zext<?>(v6500)
  t261 = zext<?>(v6509)
  t262 = (v6389 - v6309)
  t263 = zext<?>(v6526)
  t264 = (v6527 << 0x25)
  t265 = (v6518 + v6535)
  t266 = (v6542 - v6327)
  t267 = (v6550 - v6418)
  t268 = (v6613 - v6620)
  t269 = (v6630 + v6622)
  t270 = (v6703 * v6688)
  t271 = (v6735 & v6733)
  t272 = (v6737 + v6737)
  t273 = (v6733 + v6349)
  t274 = (v6752 - v6744)
  t275 = (v6772 & v6770)
  t276 = (v6760 & v6770)
  t277 = (v6762 & v6770)
  t278 = (v6795 - v6495)
  t279 = (v6818 * v6797)
  t280 = (v6349 >> 0x26)
  t281 = zext<?>(v6831)
  t282 = concat(0x0, (((~(v6848) & ~(v6852)) == 1) ? 0x1 : 0x0))
  t283 = zext<?>(v6873)
  t284 = zext<?>(v6952)
  t285 = zext<?>(v6961)
  t286 = zext<?>(v6970)
  t287 = (v6971 << 0x26)
  t288 = (v6979 | v6788)
  t289 = (v6986 - v6816)
  t290 = (v6993 - v6820)
  t291 = (v7011 + v6820)
  t292 = (v7023 - v7015)
  t293 = (v7025 * v6400)
  t294 = (v6816 + v7015)
  t295 = (v7037 + v7033)
  t296 = (v7033 + v7015)
  t297 = -(v7053)
  t298 = (v7094 + v4812)
  t299 = (v7096 * v7104)
  t300 = (v7110 - v7106)
  t301 = (v7106 + v2792)
  t302 = (v7128 + v7120)
  t303 = (v7163 * v7165)
  t304 = (v7171 * v7165)
  t305 = (v7177 + v7173)
  t306 = (v7173 - v7187)
  t307 = (v7199 + v7191)
  t308 = (v7201 * v7104)
  t309 = (v7191 - v7209)
  t310 = (v7221 + v7213)
  t311 = (v7213 - v7231)
  t312 = (v7243 + v7235)
  t313 = (v7245 * v5226)
  t314 = (v7235 - v7253)
  t315 = (v7265 + v7257)
  t316 = (v7287 + v7279)
  t317 = (v7167 + v2955)
  t318 = (v7301 + v7187)
  t319 = (v7309 + v7209)
  t320 = (v7317 + v7231)
  t321 = (v7325 + v7253)
  t322 = (v7357 + v7349)
  t323 = (v7359 + v6891)
  t324 = (v7517 * v7515)
  t325 = (v7523 >> 0x20)
  t326 = (v7532 >> 0x3c)
  t327 = (v7525 >> (zext<64>(extract<7:0>(v7534)) & 0x3f))
  t328 = (v7541 ^ v7519)
  t329 = (v7548 * v7515)
  t330 = (v7555 ^ v7459)
  t331 = concat(extract<63:8>(v7453), 0x0)
  t332 = (v7570 * v7559)
  t333 = (v7576 ^ v7459)
  t334 = (v7578 ^ v7572)
  t335 = (v7592 * v7559)
  t336 = (v7598 - v7594)
  t337 = extract<63:56>(v2048)
  t338 = extract<55:48>(v2048)
  t339 = extract<47:40>(v2048)
  t340 = extract<39:32>(v2048)
  t341 = extract<31:24>(v2048)
  t342 = extract<23:16>(v2048)
  t343 = extract<15:8>(v2048)
  t344 = extract<63:56>(v2050)
  t345 = extract<55:48>(v2050)
  t346 = extract<47:40>(v2050)
  t347 = extract<39:32>(v2050)
  t348 = extract<31:24>(v2050)
  t349 = extract<23:16>(v2050)
  t350 = extract<15:8>(v2050)
  t351 = extract<63:56>(v2054)
  t352 = extract<55:48>(v2054)
  t353 = extract<47:40>(v2054)
  t354 = extract<39:32>(v2054)
  t355 = extract<31:24>(v2054)
  t356 = extract<23:16>(v2054)
  t357 = extract<15:8>(v2054)
  t358 = extract<63:56>(v2058)
  t359 = extract<55:48>(v2058)
  t360 = extract<47:40>(v2058)
  t361 = extract<39:32>(v2058)
  t362 = extract<31:24>(v2058)
  t363 = extract<23:16>(v2058)
  t364 = extract<15:8>(v2058)
  t365 = extract<63:56>(v2056)
  t366 = extract<55:48>(v2056)
  t367 = extract<47:40>(v2056)
  t368 = extract<39:32>(v2056)
  t369 = extract<31:24>(v2056)
  t370 = extract<23:16>(v2056)
  t371 = extract<15:8>(v2056)
  t372 = extract<63:56>(v2051)
  t373 = extract<55:48>(v2051)
  t374 = extract<47:40>(v2051)
  t375 = extract<39:32>(v2051)
  t376 = extract<31:24>(v2051)
  t377 = extract<23:16>(v2051)
  t378 = extract<15:8>(v2051)
  t379 = extract<63:56>(v2053)
  t380 = extract<55:48>(v2053)
  t381 = extract<47:40>(v2053)
  t382 = extract<39:32>(v2053)
  t383 = extract<31:24>(v2053)
  t384 = extract<23:16>(v2053)
  t385 = extract<15:8>(v2053)
  t386 = extract<63:56>(v2055)
  t387 = extract<55:48>(v2055)
  t388 = extract<47:40>(v2055)
  t389 = extract<39:32>(v2055)
  t390 = extract<31:24>(v2055)
  t391 = extract<23:16>(v2055)
  t392 = extract<15:8>(v2055)
  t393 = extract<63:56>(v2057)
  t394 = extract<55:48>(v2057)
  t395 = extract<47:40>(v2057)
  t396 = extract<39:32>(v2057)
  t397 = extract<31:24>(v2057)
  t398 = extract<23:16>(v2057)
  t399 = extract<15:8>(v2057)
  t400 = extract<63:56>(v2403)
  t401 = extract<55:48>(v2403)
  t402 = extract<47:40>(v2403)
  t403 = extract<39:32>(v2403)
  t404 = extract<31:24>(v2403)
  t405 = extract<23:16>(v2403)
  t406 = extract<15:8>(v2403)
  t407 = extract<63:56>(v2059)
  t408 = extract<55:48>(v2059)
  t409 = extract<47:40>(v2059)
  t410 = extract<39:32>(v2059)
  t411 = extract<31:24>(v2059)
  t412 = extract<23:16>(v2059)
  t413 = extract<15:8>(v2059)
  t414 = extract<63:56>(v2049)
  t415 = extract<55:48>(v2049)
  t416 = extract<47:40>(v2049)
  t417 = extract<39:32>(v2049)
  t418 = extract<31:24>(v2049)
  t419 = extract<23:16>(v2049)
  t420 = extract<15:8>(v2049)
  t421 = extract<63:56>(v2805)
  t422 = extract<55:48>(v2805)
  t423 = extract<47:40>(v2805)
  t424 = extract<39:32>(v2805)
  t425 = extract<31:24>(v2805)
  t426 = extract<23:16>(v2805)
  t427 = extract<15:8>(v2805)
  t428 = extract<63:56>(v2831)
  t429 = extract<55:48>(v2831)
  t430 = extract<47:40>(v2831)
  t431 = extract<39:32>(v2831)
  t432 = extract<31:24>(v2831)
  t433 = extract<23:16>(v2831)
  t434 = extract<15:8>(v2831)
  t435 = extract<63:56>(v2844)
  t436 = extract<55:48>(v2844)
  t437 = extract<47:40>(v2844)
  t438 = extract<39:32>(v2844)
  t439 = extract<31:24>(v2844)
  t440 = extract<23:16>(v2844)
  t441 = extract<15:8>(v2844)
  t442 = extract<63:56>(v2981)
  t443 = extract<55:48>(v2981)
  t444 = extract<47:40>(v2981)
  t445 = extract<39:32>(v2981)
  t446 = extract<31:24>(v2981)
  t447 = extract<23:16>(v2981)
  t448 = extract<15:8>(v2981)
  t449 = extract<63:56>(v2994)
  t450 = extract<55:48>(v2994)
  t451 = extract<47:40>(v2994)
  t452 = extract<39:32>(v2994)
  t453 = extract<31:24>(v2994)
  t454 = extract<23:16>(v2994)
  t455 = extract<15:8>(v2994)
  t456 = extract<63:56>(v3007)
  t457 = extract<55:48>(v3007)
  t458 = extract<47:40>(v3007)
  t459 = extract<39:32>(v3007)
  t460 = extract<31:24>(v3007)
  t461 = extract<23:16>(v3007)
  t462 = extract<15:8>(v3007)
  t463 = extract<63:56>(v3020)
  t464 = extract<55:48>(v3020)
  t465 = extract<47:40>(v3020)
  t466 = extract<39:32>(v3020)
  t467 = extract<31:24>(v3020)
  t468 = extract<23:16>(v3020)
  t469 = extract<15:8>(v3020)
  t470 = (v4375 - v4382)
  t471 = (extract<31:0>(v4394) & extract<31:0>(v4322))
  t472 = extract<63:56>(v4397)
  t473 = extract<55:48>(v4397)
  t474 = extract<47:40>(v4397)
  t475 = extract<39:32>(v4397)
  t476 = extract<31:24>(v4396)
  t477 = extract<23:16>(v4396)
  t478 = extract<15:8>(v4396)
  t479 = (v4715 - v4722)
  t480 = (0x1 & ((v4651 == 1) ? 0x1 : 0x0))
  t481 = zext<?>(v4736)
  t482 = (extract<31:0>(v4734) & v4737)
  t483 = extract<63:56>(v4741)
  t484 = extract<55:48>(v4741)
  t485 = extract<47:40>(v4741)
  t486 = extract<39:32>(v4741)
  t487 = extract<31:24>(v4740)
  t488 = extract<23:16>(v4740)
  t489 = extract<15:8>(v4740)
  t490 = extract<63:56>(v4812)
  t491 = extract<55:48>(v4812)
  t492 = extract<47:40>(v4812)
  t493 = extract<39:32>(v4812)
  t494 = extract<31:24>(v4812)
  t495 = extract<23:16>(v4812)
  t496 = extract<15:8>(v4812)
  t497 = (extract<31:0>(v5183) & 0x1)
  t498 = extract<63:56>(v5226)
  t499 = extract<55:48>(v5226)
  t500 = extract<47:40>(v5226)
  t501 = extract<39:32>(v5226)
  t502 = extract<31:24>(v5225)
  t503 = extract<23:16>(v5225)
  t504 = extract<15:8>(v5225)
  t505 = extract<31:0>(v5608)
  t506 = extract<63:56>(v5768)
  t507 = extract<55:48>(v5768)
  t508 = extract<47:40>(v5768)
  t509 = extract<39:32>(v5768)
  t510 = extract<31:24>(v5768)
  t511 = extract<23:16>(v5768)
  t512 = extract<15:8>(v5768)
  t513 = extract<31:0>(v5787)
  t514 = (v5789 & 0x400)
  t515 = (v5794 + v5794)
  t516 = extract<31:0>((v5787 + v5792))
  t517 = (v5811 - v5802)
  t518 = (extract<31:0>(v5829) & 0xc00000)
  t519 = (v5811 & 0xffffff)
  t520 = (v5818 & 0xffffff)
  t521 = extract<31:0>((v5882 + v5891))
  t522 = (0x400 - v5864)
  t523 = (v5872 - v5864)
  t524 = (v5898 + extract<31:0>(v5923))
  t525 = (v5942 & 0xffffff)
  t526 = (v5942 - v5845)
  t527 = (v5961 - extract<31:0>(v5940))
  t528 = (0xffffff & v5970)
  t529 = (0x600000 - v5953)
  t530 = (extract<31:0>(v5882) + extract<31:0>(v5923))
  t531 = (v6080 & 0xffffff)
  t532 = (extract<31:0>(v6103) & extract<31:0>(v5923))
  t533 = (v6105 | extract<31:0>(v6078))
  t534 = (v5979 - v5953)
  t535 = (v5845 + extract<31:0>(v5940))
  t536 = -(v6138)
  t537 = (v6147 & 0xffffff)
  t538 = (extract<31:0>(v6170) & extract<31:0>(v5940))
  t539 = (v6172 | extract<31:0>(v6136))
  t540 = (v6180 * 0x1e52b08b)
  t541 = extract<31:0>(v6032)
  t542 = (v6201 + v6113)
  t543 = (v6210 + v6196)
  t544 = extract<63:56>(v6273)
  t545 = extract<55:48>(v6273)
  t546 = extract<47:40>(v6273)
  t547 = extract<39:32>(v6273)
  t548 = extract<63:56>(v6400)
  t549 = extract<55:48>(v6400)
  t550 = extract<47:40>(v6400)
  t551 = extract<39:32>(v6400)
  t552 = (extract<31:0>(v6443) & 0x7cb39f2)
  t553 = (v6389 - v6382)
  t554 = (extract<31:0>(v6473) | v6450)
  t555 = (v6382 - v6347)
  t556 = extract<31:0>(v6434)
  t557 = (v6497 + zext<?>(v6485))
  t558 = (v6500 - v6475)
  t559 = (v6509 + 0x3e59cf9)
  t560 = extract<63:56>(v6714)
  t561 = extract<55:48>(v6714)
  t562 = extract<47:40>(v6714)
  t563 = extract<39:32>(v6714)
  t564 = extract<31:24>(v6714)
  t565 = extract<23:16>(v6714)
  t566 = extract<15:8>(v6714)
  t567 = extract<63:56>(v6797)
  t568 = extract<55:48>(v6797)
  t569 = extract<47:40>(v6797)
  t570 = extract<39:32>(v6797)
  t571 = extract<31:24>(v6797)
  t572 = extract<23:16>(v6797)
  t573 = extract<15:8>(v6797)
  t574 = (extract<31:0>(v6434) & 0x327f9e8)
  t575 = (v6788 - v6781)
  t576 = (extract<31:0>(v6854) | v6831)
  t577 = (v6781 - v6774)
  t578 = extract<63:56>(v6891)
  t579 = extract<55:48>(v6891)
  t580 = extract<47:40>(v6891)
  t581 = extract<39:32>(v6891)
  t582 = extract<31:24>(v6891)
  t583 = extract<23:16>(v6891)
  t584 = extract<15:8>(v6891)
  t585 = extract<63:56>(v6572)
  t586 = extract<55:48>(v6572)
  t587 = extract<47:40>(v6572)
  t588 = extract<39:32>(v6572)
  t589 = extract<31:24>(v6572)
  t590 = extract<23:16>(v6572)
  t591 = extract<15:8>(v6572)
  t592 = extract<63:56>(v6653)
  t593 = extract<55:48>(v6653)
  t594 = extract<47:40>(v6653)
  t595 = extract<39:32>(v6653)
  t596 = extract<31:24>(v6653)
  t597 = extract<23:16>(v6653)
  t598 = extract<15:8>(v6653)
  t599 = extract<63:56>(v6937)
  t600 = extract<55:48>(v6937)
  t601 = extract<47:40>(v6937)
  t602 = extract<39:32>(v6937)
  t603 = extract<31:24>(v6937)
  t604 = extract<23:16>(v6937)
  t605 = extract<15:8>(v6937)
  t606 = (extract<31:0>(v6950) + zext<?>(v6883))
  t607 = (v6952 - v6873)
  t608 = (v6961 + 0x193fcf4)
  t609 = extract<63:56>(v7075)
  t610 = extract<55:48>(v7075)
  t611 = extract<47:40>(v7075)
  t612 = extract<39:32>(v7075)
  t613 = extract<31:24>(v7075)
  t614 = extract<23:16>(v7075)
  t615 = extract<15:8>(v7075)
  t616 = extract<63:56>(v7144)
  t617 = extract<55:48>(v7144)
  t618 = extract<47:40>(v7144)
  t619 = extract<39:32>(v7144)
  t620 = extract<31:24>(v7144)
  t621 = extract<23:16>(v7144)
  t622 = extract<15:8>(v7144)
  t623 = extract<63:56>(v7423)
  t624 = extract<55:48>(v7423)
  t625 = extract<47:40>(v7423)
  t626 = extract<39:32>(v7423)
  t627 = extract<31:24>(v7423)
  t628 = extract<23:16>(v7423)
  t629 = extract<15:8>(v7423)
  t630 = extract<63:56>(v7453)
  t631 = extract<55:48>(v7453)
  t632 = extract<47:40>(v7453)
  t633 = extract<39:32>(v7453)
  t634 = extract<31:24>(v7453)
  t635 = extract<23:16>(v7453)
  t636 = extract<15:8>(v7453)
  t637 = extract<7:0>(v7594)
  t638 = (0x2 * extract<7:0>(v7594))
  t639 = (0x3 * extract<7:0>(v7594))
  t640 = (0x4 * extract<7:0>(v7594))
  t641 = (0x5 * extract<7:0>(v7594))
  t642 = (0x6 * extract<7:0>(v7594))
  t643 = (0x7 * extract<7:0>(v7594))
  t644 = (0x8 * extract<7:0>(v7594))
  t645 = (0x9 * extract<7:0>(v7594))
  t646 = (0xa * extract<7:0>(v7594))
  t647 = (0xb * extract<7:0>(v7594))
  t648 = (0xc * extract<7:0>(v7594))
  t649 = (0xd * extract<7:0>(v7594))
  t650 = (0xe * extract<7:0>(v7594))
  t651 = (0xf * extract<7:0>(v7594))
  t652 = (0x10 * extract<7:0>(v7594))
  t653 = (0x11 * extract<7:0>(v7594))
  t654 = (0x12 * extract<7:0>(v7594))
  t655 = (0x13 * extract<7:0>(v7594))
  t656 = (0x14 * extract<7:0>(v7594))
  t657 = (0x15 * extract<7:0>(v7594))
  t658 = (0x16 * extract<7:0>(v7594))
  t659 = (0x17 * extract<7:0>(v7594))
  t660 = (0x18 * extract<7:0>(v7594))
  t661 = (0x19 * extract<7:0>(v7594))
  t662 = (0x1a * extract<7:0>(v7594))
  t663 = (0x1b * extract<7:0>(v7594))
  t664 = (0x1c * extract<7:0>(v7594))
  t665 = (0x1d * extract<7:0>(v7594))
  t666 = (0x1e * extract<7:0>(v7594))
  t667 = (0x1f * extract<7:0>(v7594))
  t668 = (0x20 * extract<7:0>(v7594))
  t669 = (0x21 * extract<7:0>(v7594))
  t670 = (0x22 * extract<7:0>(v7594))
  t671 = (0x23 * extract<7:0>(v7594))
  t672 = (0x24 * extract<7:0>(v7594))
  t673 = (0x25 * extract<7:0>(v7594))
  t674 = (0x26 * extract<7:0>(v7594))
  t675 = (0x27 * extract<7:0>(v7594))
  t676 = (0x28 * extract<7:0>(v7594))
  t677 = (0x29 * extract<7:0>(v7594))
  t678 = (0x2a * extract<7:0>(v7594))
  t679 = (0x2b * extract<7:0>(v7594))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140f83bd6: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14083c9e8: mov rbp, rsp
    rbp = v2770;

    // 0x14083c9f2: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x14083c9fa: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x14083ca0f: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x14083ca18: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x14083ca24: mov r8, qword ptr [r12 + 0xa8]
    r8 = v2315;

    // 0x14083ca2c: mov rsi, qword ptr [r12 + 0x198]
    rsi = v2731;

    // 0x14083ca46: mov rdx, rcx
    rdx = v2878;

    // 0x14083ca5d: mov r13, r8
    r13 = v2857;

    // 0x14083ca77: mov rdi, rdx
    rdi = v2880;

    // 0x14083ca88: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x14083ca94: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2406;

    // 0x14083caa3: mov rdx, qword ptr [r12 + 0xf8]
    rdx = v2053;

    // 0x14083cab2: mov rdx, qword ptr [r12 + 0x100]
    rdx = v2055;

    // 0x14083cac1: mov rdx, qword ptr [r12 + 0x150]
    rdx = v2403;

    // 0x14083cacd: mov rdx, qword ptr [r12 + 0x170]
    rdx = v2049;

    // 0x14083cb5a: mov rdi, rdx
    rdi = v3161;

    // 0x14083cb86: mov rax, rsi
    rax = v2859;

    // 0x14083cb94: mov rsi, rdx
    rsi = v3236;

    // 0x14083cb97: or rsi, rdi
    rsi = v3163;

    // 0x14083cbb2: imul r10, rsi
    r10 = v3281;

    // 0x14083cbca: mov rdx, r8
    rdx = v2857;

    // 0x14083cbfa: mov r12, r8
    r12 = v3343;

    // 0x14083cc04: mov rcx, r12
    rcx = v3367;

    // 0x14083cc0b: mov rsi, r12
    rsi = v3367;

    // 0x14083cc1f: mov rdx, r8
    rdx = v3343;

    // 0x14083cc29: mov rcx, rdx
    rcx = v3407;

    // 0x14083cc30: mov rax, rdx
    rax = v3407;

    // 0x14083cc4b: mov r9, rsi
    r9 = v3443;

    // 0x14083cc69: mov rsi, r8
    rsi = v3343;

    // 0x14083cc73: mov rcx, rsi
    rcx = v3498;

    // 0x14083cc7a: mov rbx, rsi
    rbx = v3498;

    // 0x14083ccbb: mov rcx, r8
    rcx = v3590;

    // 0x14083ccc2: mov rsi, r8
    rsi = v3590;

    // 0x14083ccc9: shr rsi, cl
    rsi = v3605;

    // 0x14083ccf1: mov rsi, rax
    rsi = v3651;

    // 0x14083cd0b: add rdi, r14
    rdi = v3693;

    // 0x14083cd15: mov r8, qword ptr [rbp - 8]
    r8 = v2880;

    // 0x14083cd1d: add r11, rdi
    r11 = v3717;

    // 0x14083cd31: mov r12, qword ptr [rbp - 0x60]
    r12 = v2859;

    // 0x14083cd58: mov rbx, qword ptr [rbp - 0x28]
    rbx = v3193;

    // 0x14083cd5c: imul rcx, rbx
    rcx = v3771;

    // 0x14083cd91: mov r13, qword ptr [rbp - 0x20]
    r13 = v3161;

    // 0x14083cd95: imul rcx, r13
    rcx = v3820;

    // 0x14083cd99: mov rax, r9
    rax = v3675;

    // 0x14083cdad: add rax, rdx
    rax = v3890;

    // 0x14083cdb0: mov r10, rax
    r10 = v3902;

    // 0x14083cddd: imul rdx, r13
    rdx = v3940;

    // 0x14083ce15: mov r11, r8
    r11 = v3725;

    // 0x14083ce1c: add rcx, rsi
    rcx = v4005;

    // 0x14083ce30: mov r14, qword ptr [rbp - 0x30]
    r14 = v2831;

    // 0x14083ce34: mov rdi, r14
    rdi = v4040;

    // 0x14083ce37: xor rdi, rax
    rdi = t1;

    // 0x14083ce3a: imul rdi, rax
    rdi = t2;

    // 0x14083ce3e: mov rcx, rdi
    rcx = v4051;

    // 0x14083ce41: shr rcx, 0x3c
    rcx = t3;

    // 0x14083ce45: mov rsi, rdi
    rsi = v4051;

    // 0x14083ce48: shr rsi, 0x20
    rsi = t4;

    // 0x14083ce4c: shr rsi, cl
    rsi = t5;

    // 0x14083ce59: mov r9, r14
    r9 = v4040;

    // 0x14083ce5c: xor r9, r8
    r9 = t6;

    // 0x14083ce5f: imul r9, r8
    r9 = t7;

    // 0x14083ce63: mov rcx, r9
    rcx = v4091;

    // 0x14083ce66: shr rcx, 0x3c
    rcx = t8;

    // 0x14083ce6a: mov rdx, r9
    rdx = v4091;

    // 0x14083ce6d: shr rdx, 0x20
    rdx = t9;

    // 0x14083ce71: shr rdx, cl
    rdx = t10;

    // 0x14083ce74: xor rsi, rdi
    rsi = t11;

    // 0x14083ce77: imul rsi, rax
    rsi = t12;

    // 0x14083ce7b: xor rdx, r9
    rdx = t13;

    // 0x14083ce7e: imul rdx, r8
    rdx = t14;

    // 0x14083ce82: xor rsi, rdx
    rsi = t15;

    // 0x14083ce8f: add rax, rsi
    rax = t16;

    // 0x14083ce9c: mov rdi, r14
    rdi = v4040;

    // 0x14083ce9f: xor rdi, rsi
    rdi = t17;

    // 0x14083cea2: imul rdi, rsi
    rdi = t18;

    // 0x14083cea6: mov rcx, rdi
    rcx = v4170;

    // 0x14083cea9: shr rcx, 0x3c
    rcx = t19;

    // 0x14083cead: mov r8, rdi
    r8 = v4170;

    // 0x14083ceb0: shr r8, 0x20
    r8 = t20;

    // 0x14083ceb4: shr r8, cl
    r8 = t21;

    // 0x14083ceb7: xor r8, rdi
    r8 = t22;

    // 0x14083ceba: imul r8, rsi
    r8 = t23;

    // 0x14083cebe: xor r8, rdx
    r8 = t24;

    // 0x14083cecb: xor rdi, r8
    rdi = t25;

    // 0x14083ced8: mov r8, r14
    r8 = v4040;

    // 0x14083cedb: xor r8, rsi
    r8 = t26;

    // 0x14083cede: imul r8, rsi
    r8 = t27;

    // 0x14083cee2: mov rcx, r8
    rcx = v4237;

    // 0x14083cee5: shr rcx, 0x3c
    rcx = t28;

    // 0x14083cee9: mov r9, r8
    r9 = v4237;

    // 0x14083ceec: shr r9, 0x20
    r9 = t29;

    // 0x14083cef0: shr r9, cl
    r9 = t30;

    // 0x14083cef3: xor r9, r8
    r9 = t31;

    // 0x14083cef6: imul r9, rsi
    r9 = t32;

    // 0x14083cefa: xor r9, rdx
    r9 = t33;

    // 0x14083cf07: xor rcx, r9
    rcx = t34;

    // 0x14083cf17: or rcx, rdi
    rcx = t35;

    // 0x14083cf1a: sete sil
    rsi = t36;

    // 0x14083cf28: mov r9, r14
    r9 = v4040;

    // 0x14083cf2b: xor r9, rdi
    r9 = t37;

    // 0x14083cf2e: imul r9, rdi
    r9 = t38;

    // 0x14083cf32: mov rcx, r9
    rcx = v4335;

    // 0x14083cf35: shr rcx, 0x3c
    rcx = t39;

    // 0x14083cf39: mov r8, r9
    r8 = v4335;

    // 0x14083cf3c: shr r8, 0x20
    r8 = t40;

    // 0x14083cf40: shr r8, cl
    r8 = t41;

    // 0x14083cf43: xor r8, r9
    r8 = t42;

    // 0x14083cf46: imul r8, rdi
    r8 = t43;

    // 0x14083cf4a: xor r8, rdx
    r8 = t44;

    // 0x14083cf5f: sete cl
    rcx = t45;

    // 0x14083cf62: and ecx, esi
    rcx = t46;

    // 0x14083cf64: mov r11, rcx
    r11 = v4397;

    // 0x14083cf78: mov rsi, qword ptr [rbp - 0x68]
    rsi = v3007;

    // 0x14083cf7c: mov r8, rsi
    r8 = v4419;

    // 0x14083cf7f: xor r8, rdi
    r8 = t47;

    // 0x14083cf82: imul r8, rdi
    r8 = t48;

    // 0x14083cf86: mov rcx, r8
    rcx = v4430;

    // 0x14083cf89: shr rcx, 0x3c
    rcx = t49;

    // 0x14083cf8d: mov rdx, r8
    rdx = v4430;

    // 0x14083cf90: shr rdx, 0x20
    rdx = t50;

    // 0x14083cf94: shr rdx, cl
    rdx = t51;

    // 0x14083cfa1: mov r10, rsi
    r10 = v4419;

    // 0x14083cfa4: mov r14, rsi
    r14 = v4419;

    // 0x14083cfa7: xor r10, r9
    r10 = t52;

    // 0x14083cfaa: imul r10, r9
    r10 = t53;

    // 0x14083cfae: mov rcx, r10
    rcx = v4472;

    // 0x14083cfb1: shr rcx, 0x3c
    rcx = t54;

    // 0x14083cfb5: mov rsi, r10
    rsi = v4472;

    // 0x14083cfb8: shr rsi, 0x20
    rsi = t55;

    // 0x14083cfbc: shr rsi, cl
    rsi = t56;

    // 0x14083cfbf: xor rdx, r8
    rdx = t57;

    // 0x14083cfc2: imul rdx, rdi
    rdx = t58;

    // 0x14083cfc6: xor rsi, r10
    rsi = t59;

    // 0x14083cfc9: imul rsi, r9
    rsi = t60;

    // 0x14083cfcd: xor rdx, rsi
    rdx = t61;

    // 0x14083cfda: xor r8, rdx
    r8 = t62;

    // 0x14083cfe7: mov rdi, r14
    rdi = v4463;

    // 0x14083cfea: xor rdi, rdx
    rdi = t63;

    // 0x14083cfed: imul rdi, rdx
    rdi = t64;

    // 0x14083cff1: mov rcx, rdi
    rcx = v4550;

    // 0x14083cff4: shr rcx, 0x3c
    rcx = t65;

    // 0x14083cff8: mov r9, rdi
    r9 = v4550;

    // 0x14083cffb: shr r9, 0x20
    r9 = t66;

    // 0x14083cfff: shr r9, cl
    r9 = t67;

    // 0x14083d002: xor r9, rdi
    r9 = t68;

    // 0x14083d005: imul r9, rdx
    r9 = t69;

    // 0x14083d009: xor r9, rsi
    r9 = t70;

    // 0x14083d016: xor rcx, r9
    rcx = t71;

    // 0x14083d019: imul rax, r11
    rax = t72;

    // 0x14083d020: mov r11, rbx
    r11 = v3796;

    // 0x14083d037: sub rdi, rax
    rdi = t73;

    // 0x14083d03a: imul rdi, rdx
    rdi = v4634;

    // 0x14083d03e: or rcx, r8
    rcx = t74;

    // 0x14083d041: sete dl
    rdx = t75;

    // 0x14083d04e: mov r9, r14
    r9 = v4463;

    // 0x14083d051: xor r9, r8
    r9 = t76;

    // 0x14083d054: imul r9, r8
    r9 = t77;

    // 0x14083d058: mov rcx, r9
    rcx = v4666;

    // 0x14083d05b: shr rcx, 0x3c
    rcx = t78;

    // 0x14083d05f: mov r10, r9
    r10 = v4666;

    // 0x14083d062: shr r10, 0x20
    r10 = t79;

    // 0x14083d066: shr r10, cl
    r10 = t80;

    // 0x14083d069: xor r10, r9
    r10 = t81;

    // 0x14083d06c: imul r10, r8
    r10 = t82;

    // 0x14083d070: mov r8, rbx
    r8 = v3796;

    // 0x14083d073: and r8b, dl
    r8 = t83;

    // 0x14083d076: xor r10, rsi
    r10 = t84;

    // 0x14083d08b: sete dl
    rdx = t85;

    // 0x14083d08e: movzx ecx, r8b
    rcx = t86;

    // 0x14083d092: and edx, ecx
    rdx = t87;

    // 0x14083d094: mov r9, rdx
    r9 = v4741;

    // 0x14083d0a5: mov r8, r14
    r8 = v4463;

    // 0x14083d0a8: xor r8, rdx
    r8 = t88;

    // 0x14083d0ab: imul r8, rdx
    r8 = t89;

    // 0x14083d0af: mov rcx, r8
    rcx = v4772;

    // 0x14083d0b2: shr rcx, 0x3c
    rcx = t90;

    // 0x14083d0b6: mov r10, r8
    r10 = v4772;

    // 0x14083d0b9: shr r10, 0x20
    r10 = t91;

    // 0x14083d0bd: shr r10, cl
    r10 = t92;

    // 0x14083d0c0: xor r10, r8
    r10 = t93;

    // 0x14083d0c3: imul r10, rdx
    r10 = t94;

    // 0x14083d0c7: xor r10, rsi
    r10 = t95;

    // 0x14083d0d1: add rdi, rax
    rdi = t96;

    // 0x14083d0d4: mov rcx, r10
    rcx = v4812;

    // 0x14083d0d7: sub rcx, rdi
    rcx = t97;

    // 0x14083d0e4: add r15, rcx
    r15 = t98;

    // 0x14083d0e7: imul r15, r9
    r15 = t99;

    // 0x14083d0f5: mov r11, qword ptr [rbp - 0x70]
    r11 = v2844;

    // 0x14083d0f9: mov rsi, r11
    rsi = v4864;

    // 0x14083d0fc: xor rsi, rdx
    rsi = t100;

    // 0x14083d0ff: imul rsi, rdx
    rsi = t101;

    // 0x14083d103: mov rcx, rsi
    rcx = v4875;

    // 0x14083d106: shr rcx, 0x3c
    rcx = t102;

    // 0x14083d10a: mov r8, rsi
    r8 = v4875;

    // 0x14083d10d: shr r8, 0x20
    r8 = t103;

    // 0x14083d111: shr r8, cl
    r8 = t104;

    // 0x14083d114: add r15, rdi
    r15 = t105;

    // 0x14083d117: xor r8, rsi
    r8 = t106;

    // 0x14083d11a: imul r8, rdx
    r8 = t107;

    // 0x14083d128: mov rdi, r11
    rdi = v4864;

    // 0x14083d12b: xor rdi, rdx
    rdi = t108;

    // 0x14083d12e: imul rdi, rdx
    rdi = t109;

    // 0x14083d132: mov rcx, rdi
    rcx = v4934;

    // 0x14083d135: shr rcx, 0x3c
    rcx = t110;

    // 0x14083d139: mov rsi, rdi
    rsi = v4934;

    // 0x14083d13c: shr rsi, 0x20
    rsi = t111;

    // 0x14083d140: shr rsi, cl
    rsi = t112;

    // 0x14083d143: xor rsi, rdi
    rsi = t113;

    // 0x14083d146: imul rsi, rdx
    rsi = t114;

    // 0x14083d14a: xor r8, rsi
    r8 = t115;

    // 0x14083d157: xor rdx, r8
    rdx = t116;

    // 0x14083d164: mov r9, r11
    r9 = v4864;

    // 0x14083d167: xor r9, r8
    r9 = t117;

    // 0x14083d16a: imul r9, r8
    r9 = t118;

    // 0x14083d16e: mov rcx, r9
    rcx = v5001;

    // 0x14083d171: shr rcx, 0x3c
    rcx = t119;

    // 0x14083d175: mov rdi, r9
    rdi = v5001;

    // 0x14083d178: shr rdi, 0x20
    rdi = t120;

    // 0x14083d17c: shr rdi, cl
    rdi = t121;

    // 0x14083d17f: xor rdi, r9
    rdi = t122;

    // 0x14083d182: imul rdi, r8
    rdi = t123;

    // 0x14083d186: xor rdi, rsi
    rdi = t124;

    // 0x14083d193: mov r9, r11
    r9 = v4864;

    // 0x14083d196: xor r9, r8
    r9 = t125;

    // 0x14083d199: imul r9, r8
    r9 = t126;

    // 0x14083d19d: mov rcx, r9
    rcx = v5059;

    // 0x14083d1a0: shr rcx, 0x3c
    rcx = t127;

    // 0x14083d1a4: mov r10, r9
    r10 = v5059;

    // 0x14083d1a7: shr r10, 0x20
    r10 = t128;

    // 0x14083d1ab: shr r10, cl
    r10 = t129;

    // 0x14083d1b8: xor rcx, rdi
    rcx = t130;

    // 0x14083d1bb: or rcx, rdx
    rcx = t131;

    // 0x14083d1be: xor r10, r9
    r10 = t132;

    // 0x14083d1c1: imul r10, r8
    r10 = t133;

    // 0x14083d1c5: xor r10, rsi
    r10 = t134;

    // 0x14083d1d2: xor rdx, r10
    rdx = t135;

    // 0x14083d1e5: sub r8, r15
    r8 = t136;

    // 0x14083d1ef: imul r8, rdi
    r8 = v5142;

    // 0x14083d1f5: or rdx, rcx
    rdx = t137;

    // 0x14083d1f8: sete dil
    rdi = t138;

    // 0x14083d1fc: mov r10, rdi
    r10 = v5181;

    // 0x14083d209: mov rdi, r11
    rdi = v4864;

    // 0x14083d20c: xor rdi, rdx
    rdi = t139;

    // 0x14083d20f: imul rdi, rdx
    rdi = t140;

    // 0x14083d213: mov rcx, rdi
    rcx = v5196;

    // 0x14083d216: shr rcx, 0x3c
    rcx = t141;

    // 0x14083d21a: mov r9, rdi
    r9 = v5196;

    // 0x14083d21d: shr r9, 0x20
    r9 = t142;

    // 0x14083d221: shr r9, cl
    r9 = t143;

    // 0x14083d224: and r10d, r13d
    r10 = t144;

    // 0x14083d227: mov r13, r10
    r13 = v5226;

    // 0x14083d22e: xor r9, rdi
    r9 = t145;

    // 0x14083d231: imul r9, rdx
    r9 = t146;

    // 0x14083d235: xor r9, rsi
    r9 = t147;

    // 0x14083d238: sub r9, r15
    r9 = t148;

    // 0x14083d23b: sub r9, r8
    r9 = t149;

    // 0x14083d248: add rdi, r9
    rdi = t150;

    // 0x14083d255: mov rax, r14
    rax = v4463;

    // 0x14083d258: mov r10, r14
    r10 = v4463;

    // 0x14083d25b: xor r10, rdx
    r10 = t151;

    // 0x14083d25e: imul r10, rdx
    r10 = t152;

    // 0x14083d262: mov rcx, r10
    rcx = v5303;

    // 0x14083d265: shr rcx, 0x3c
    rcx = t153;

    // 0x14083d269: mov r9, r10
    r9 = v5303;

    // 0x14083d26c: shr r9, 0x20
    r9 = t154;

    // 0x14083d270: shr r9, cl
    r9 = t155;

    // 0x14083d27d: xor r14, rbx
    r14 = t156;

    // 0x14083d280: imul r14, rbx
    r14 = t157;

    // 0x14083d284: mov rcx, r14
    rcx = v5341;

    // 0x14083d287: shr rcx, 0x3c
    rcx = t158;

    // 0x14083d28b: mov rsi, r14
    rsi = v5341;

    // 0x14083d28e: shr rsi, 0x20
    rsi = t159;

    // 0x14083d292: shr rsi, cl
    rsi = t160;

    // 0x14083d295: xor r9, r10
    r9 = t161;

    // 0x14083d298: imul r9, rdx
    r9 = t162;

    // 0x14083d29c: xor rsi, r14
    rsi = t163;

    // 0x14083d29f: imul rsi, rbx
    rsi = t164;

    // 0x14083d2a3: xor r9, rsi
    r9 = t165;

    // 0x14083d2b0: xor rdx, r9
    rdx = t166;

    // 0x14083d2bd: mov r10, rax
    r10 = v5292;

    // 0x14083d2c0: xor r10, r9
    r10 = t167;

    // 0x14083d2c3: imul r10, r9
    r10 = t168;

    // 0x14083d2c7: mov rcx, r10
    rcx = v5419;

    // 0x14083d2ca: shr rcx, 0x3c
    rcx = t169;

    // 0x14083d2ce: mov rbx, r10
    rbx = v5419;

    // 0x14083d2d1: shr rbx, 0x20
    rbx = t170;

    // 0x14083d2d5: shr rbx, cl
    rbx = t171;

    // 0x14083d2d8: xor rbx, r10
    rbx = t172;

    // 0x14083d2db: imul rbx, r9
    rbx = t173;

    // 0x14083d2df: xor rbx, rsi
    rbx = t174;

    // 0x14083d2ec: xor r9, rbx
    r9 = t175;

    // 0x14083d2f9: xor rax, r10
    rax = t176;

    // 0x14083d2fc: imul rax, r10
    rax = t177;

    // 0x14083d300: mov rcx, rax
    rcx = v5484;

    // 0x14083d303: shr rcx, 0x3c
    rcx = t178;

    // 0x14083d307: mov r14, rax
    r14 = v5484;

    // 0x14083d30a: shr r14, 0x20
    r14 = t179;

    // 0x14083d30e: shr r14, cl
    r14 = t180;

    // 0x14083d311: or r9, rdx
    r9 = t181;

    // 0x14083d314: xor r14, rax
    r14 = t182;

    // 0x14083d317: imul r14, r10
    r14 = t183;

    // 0x14083d31b: xor r14, rsi
    r14 = t184;

    // 0x14083d328: xor rcx, r14
    rcx = t185;

    // 0x14083d32b: imul rdi, r13
    rdi = t186;

    // 0x14083d32f: mov r10, qword ptr [rbp - 8]
    r10 = v2880;

    // 0x14083d339: lea rsi, [r8 + rdi]
    rsi = t187;

    // 0x14083d33d: add rsi, r15
    rsi = t188;

    // 0x14083d34a: sub rdx, rsi
    rdx = t189;

    // 0x14083d358: or rcx, r9
    rcx = t190;

    // 0x14083d360: sete cl
    rcx = t191;

    // 0x14083d363: or ecx, dword ptr [rbp - 0x88]
    rcx = t192;

    // 0x14083d36c: mov r14, rcx
    r14 = v5618;

    // 0x14083d37d: mov rbx, qword ptr [rbp - 0x38]
    rbx = v3343;

    // 0x14083d388: mov rcx, rbx
    rcx = v5649;

    // 0x14083d38f: mov r10, rbx
    r10 = v5649;

    // 0x14083d3a7: sub r10, r15
    r10 = t193;

    // 0x14083d3aa: sub r10, r8
    r10 = t194;

    // 0x14083d3ad: sub r10, rdi
    r10 = t195;

    // 0x14083d3b0: sub r10, rdx
    r10 = v5712;

    // 0x14083d3bd: add rax, r10
    rax = t196;

    // 0x14083d3c0: add rsi, qword ptr [rbp - 0x80]
    rsi = t197;

    // 0x14083d3c4: add rsi, rdx
    rsi = v5738;

    // 0x14083d3d1: add rcx, rsi
    rcx = t198;

    // 0x14083d3d8: add rcx, rax
    rcx = v5756;

    // 0x14083d3df: mov rax, r11
    rax = v4864;

    // 0x14083d3e2: mov ecx, eax
    rcx = t199;

    // 0x14083d3e4: mov r11, qword ptr [rbp - 0xc0]
    r11 = v2818;

    // 0x14083d3eb: and ecx, r11d
    rcx = t200;

    // 0x14083d3ee: add ecx, ecx
    rcx = t201;

    // 0x14083d3f0: lea r8d, [rax + r11]
    r8 = t202;

    // 0x14083d3f4: mov r14, rax
    r14 = v5787;

    // 0x14083d3f7: mov eax, r8d
    rax = t202;

    // 0x14083d3fa: sub r8d, ecx
    r8 = t203;

    // 0x14083d3fd: mov rsi, r14
    rsi = v5814;

    // 0x14083d400: shr rsi, 0x17
    rsi = t204;

    // 0x14083d404: mov rcx, r11
    rcx = v5792;

    // 0x14083d40b: and esi, ecx
    rsi = t205;

    // 0x14083d417: and eax, edi
    rax = t206;

    // 0x14083d419: and r8d, edi
    r8 = t207;

    // 0x14083d41c: mov r15, r14
    r15 = v5814;

    // 0x14083d41f: shr r15, 0x18
    r15 = t208;

    // 0x14083d423: mov rcx, r11
    rcx = v5792;

    // 0x14083d42a: lea r9d, [r15 + rcx]
    r9 = t209;

    // 0x14083d435: seta r13b
    r13 = t210;

    // 0x14083d43f: seta r10b
    r10 = t211;

    // 0x14083d443: add r9d, r13d
    r9 = t212;

    // 0x14083d446: mov ebx, r9d
    rbx = t212;

    // 0x14083d449: and ebx, edi
    rbx = t213;

    // 0x14083d44b: sub r9d, esi
    r9 = t214;

    // 0x14083d44e: sub r9d, r10d
    r9 = t215;

    // 0x14083d451: and edi, r9d
    rdi = t216;

    // 0x14083d454: shl r9, 0x18
    r9 = t217;

    // 0x14083d458: or r8, r9
    r8 = t218;

    // 0x14083d45b: mov rdx, r14
    rdx = v5814;

    // 0x14083d45e: mov r9, r14
    r9 = v5814;

    // 0x14083d461: shr r9, 0x2f
    r9 = t219;

    // 0x14083d465: mov rax, r11
    rax = v5792;

    // 0x14083d468: mov r14, r11
    r14 = v5792;

    // 0x14083d472: mov r11, rdx
    r11 = v6001;

    // 0x14083d475: shr r11, 0x30
    r11 = t220;

    // 0x14083d48d: seta al
    rax = t221;

    // 0x14083d490: add r15d, r13d
    r15 = t222;

    // 0x14083d49c: sete cl
    rcx = t223;

    // 0x14083d49f: and ecx, r13d
    rcx = t224;

    // 0x14083d4a2: or ecx, eax
    rcx = t225;

    // 0x14083d4a8: seta al
    rax = t226;

    // 0x14083d4ab: add esi, r10d
    rsi = t227;

    // 0x14083d4ae: neg esi
    rsi = t228;

    // 0x14083d4b8: sete dil
    rdi = t229;

    // 0x14083d4bc: and edi, r10d
    rdi = t230;

    // 0x14083d4bf: or edi, eax
    rdi = t231;

    // 0x14083d4c1: add edi, r9d
    rdi = t231;

    // 0x14083d4c4: imul edi, edx
    rdi = t232;

    // 0x14083d4c7: add r14d, r11d
    r14 = t233;

    // 0x14083d4ca: add r14d, ecx
    r14 = t234;

    // 0x14083d4cd: add r14d, edi
    r14 = t235;

    // 0x14083d4da: and r15, r8
    r15 = t236;

    // 0x14083d4dd: shl r14, 0x30
    r14 = t237;

    // 0x14083d4e1: or r15, r14
    r15 = t238;

    // 0x14083d4f1: mov rcx, qword ptr [rbp - 0x48]
    rcx = v3236;

    // 0x14083d4f5: or rcx, r13
    rcx = v6257;

    // 0x14083d4f8: or rcx, qword ptr [rbp - 0x30]
    rcx = v4741;

    // 0x14083d500: mov rdx, qword ptr [rbp - 0x10]
    rdx = v2805;

    // 0x14083d504: sub rdx, r15
    rdx = t239;

    // 0x14083d507: mov rax, rdx
    rax = v6293;

    // 0x14083d50a: mov r11, rdx
    r11 = v6293;

    // 0x14083d50d: imul rax, rcx
    rax = t240;

    // 0x14083d511: add r15, rax
    r15 = t241;

    // 0x14083d514: mov r12, qword ptr [rbp - 0xd0]
    r12 = v2994;

    // 0x14083d51b: sub r12, r15
    r12 = t242;

    // 0x14083d51e: imul r12, qword ptr [rbp - 0x28]
    r12 = v6319;

    // 0x14083d523: add rax, r12
    rax = t243;

    // 0x14083d526: sub r11, rax
    r11 = t244;

    // 0x14083d533: mov r10, qword ptr [rbp - 0x70]
    r10 = v2844;

    // 0x14083d537: mov rax, r10
    rax = v6349;

    // 0x14083d53a: and rax, rcx
    rax = t245;

    // 0x14083d53d: add rax, rax
    rax = t246;

    // 0x14083d540: lea r8, [r10 + rcx]
    r8 = t247;

    // 0x14083d544: mov rdi, r8
    rdi = v6368;

    // 0x14083d547: sub r8, rax
    r8 = t248;

    // 0x14083d554: and rdi, rax
    rdi = t249;

    // 0x14083d557: and r8, rax
    r8 = t250;

    // 0x14083d55a: mov rax, qword ptr [rbp - 0x20]
    rax = v5226;

    // 0x14083d55e: mov rsi, qword ptr [rbp - 0x18]
    rsi = v5582;

    // 0x14083d562: or rax, rsi
    rax = v6396;

    // 0x14083d569: imul r11, rax
    r11 = t251;

    // 0x14083d56d: lea rdx, [r15 + r12]
    rdx = t252;

    // 0x14083d571: add rdx, r11
    rdx = t253;

    // 0x14083d574: mov r14, r10
    r14 = v6349;

    // 0x14083d577: shr r14, 0x25
    r14 = t254;

    // 0x14083d57b: mov r9, r10
    r9 = v6349;

    // 0x14083d57e: shr r9, 0x24
    r9 = t255;

    // 0x14083d582: and r9d, 0x7cb39f2
    r9 = t256;

    // 0x14083d58e: seta bl
    rbx = t257;

    // 0x14083d591: or ebx, r9d
    rbx = t258;

    // 0x14083d5a1: mov rax, qword ptr [rbp - 0xb8]
    rax = v3731;

    // 0x14083d5ac: mov ecx, r14d
    rcx = t259;

    // 0x14083d5af: adc ecx, 0
    rcx = t260;

    // 0x14083d5b2: sub ecx, ebx
    rcx = t261;

    // 0x14083d5b4: sub r8, r15
    r8 = t262;

    // 0x14083d5b7: add ecx, 0x3e59cf9
    rcx = t263;

    // 0x14083d5bd: shl rcx, 0x25
    rcx = t264;

    // 0x14083d5c1: add r8, rcx
    r8 = t265;

    // 0x14083d5c4: sub r8, r12
    r8 = t266;

    // 0x14083d5c7: sub r8, r11
    r8 = t267;

    // 0x14083d5ca: mov rbx, qword ptr [rbp - 8]
    rbx = v5618;

    // 0x14083d5d2: add r8, rdx
    r8 = v6424;

    // 0x14083d5df: mov rax, qword ptr [rbp - 0x60]
    rax = v2859;

    // 0x14083d5e6: mov r9, qword ptr [rbp - 0xd8]
    r9 = v2968;

    // 0x14083d5ed: sub rcx, r9
    rcx = v6584;

    // 0x14083d60a: mov r11, qword ptr [rbp - 0xe8]
    r11 = v2981;

    // 0x14083d611: sub rcx, r11
    rcx = t268;

    // 0x14083d61e: add rdx, rcx
    rdx = t269;

    // 0x14083d621: mov rax, rbx
    rax = v6566;

    // 0x14083d624: or rbx, rsi
    rbx = v6398;

    // 0x14083d62b: add rbx, r11
    rbx = v6620;

    // 0x14083d62e: mov rsi, qword ptr [rbp - 0x50]
    rsi = v3131;

    // 0x14083d632: or rsi, r13
    rsi = v6257;

    // 0x14083d639: mov rcx, r9
    rcx = v6591;

    // 0x14083d63c: add r15, r9
    r15 = v6591;

    // 0x14083d641: mov rdx, qword ptr [rbp - 0x68]
    rdx = v3007;

    // 0x14083d645: sub rdx, rcx
    rdx = v6686;

    // 0x14083d648: or rsi, qword ptr [rbp - 0x10]
    rsi = v6400;

    // 0x14083d64c: or rsi, rax
    rsi = v6696;

    // 0x14083d64f: imul rsi, rdx
    rsi = t270;

    // 0x14083d653: add rsi, rcx
    rsi = v6710;

    // 0x14083d664: mov rdx, r10
    rdx = v6349;

    // 0x14083d667: and rdx, rcx
    rdx = t271;

    // 0x14083d66a: add rdx, rdx
    rdx = t272;

    // 0x14083d66d: add rcx, r10
    rcx = t273;

    // 0x14083d670: mov rsi, rcx
    rsi = v6752;

    // 0x14083d673: sub rcx, rdx
    rcx = t274;

    // 0x14083d680: mov r9, r10
    r9 = v6349;

    // 0x14083d683: and r9, rdx
    r9 = t275;

    // 0x14083d686: and rsi, rdx
    rsi = t276;

    // 0x14083d689: and rcx, rdx
    rcx = t277;

    // 0x14083d68c: mov rax, qword ptr [rbp - 0x58]
    rax = v3020;

    // 0x14083d690: sub rax, rdi
    rax = t278;

    // 0x14083d697: mov r12, rdi
    r12 = v6495;

    // 0x14083d69a: mov rdi, qword ptr [rbp - 0x48]
    rdi = v6273;

    // 0x14083d69e: imul rdi, rax
    rdi = t279;

    // 0x14083d6a2: shr r10, 0x26
    r10 = t280;

    // 0x14083d6a6: and r14d, 0x327f9e8
    r14 = t281;

    // 0x14083d6b2: seta dl
    rdx = t282;

    // 0x14083d6b5: mov r11, qword ptr [rbp - 0x40]
    r11 = v3871;

    // 0x14083d6b9: mov rax, qword ptr [rbp - 0xc8]
    rax = v4019;

    // 0x14083d6c0: mov r13, qword ptr [rbp - 0xb0]
    r13 = v4293;

    // 0x14083d6cc: or edx, r14d
    rdx = t283;

    // 0x14083d6d2: mov r11, qword ptr [rbp - 0xe0]
    r11 = v2673;

    // 0x14083d6d9: mov r14, qword ptr [rbp - 0x38]
    r14 = v5768;

    // 0x14083d6f2: mov rax, qword ptr [rbp - 0x50]
    rax = v6714;

    // 0x14083d6fd: mov rsi, r10
    rsi = v6824;

    // 0x14083d700: adc esi, 0
    rsi = t284;

    // 0x14083d703: sub esi, edx
    rsi = t285;

    // 0x14083d705: add esi, 0x193fcf4
    rsi = t286;

    // 0x14083d70b: shl rsi, 0x26
    rsi = t287;

    // 0x14083d70f: or rsi, rcx
    rsi = t288;

    // 0x14083d712: sub rsi, r12
    rsi = t289;

    // 0x14083d715: sub rsi, rdi
    rsi = t290;

    // 0x14083d718: mov r8, qword ptr [rbp - 0x28]
    r8 = v5150;

    // 0x14083d71c: imul rsi, r8
    rsi = v7001;

    // 0x14083d720: add rsi, rdi
    rsi = t291;

    // 0x14083d723: mov rcx, qword ptr [rbp - 0x58]
    rcx = v6797;

    // 0x14083d727: sub rcx, rsi
    rcx = t292;

    // 0x14083d72a: imul rcx, qword ptr [rbp - 0x10]
    rcx = t293;

    // 0x14083d72f: add r12, rsi
    r12 = t294;

    // 0x14083d732: add r12, rcx
    r12 = t295;

    // 0x14083d735: add rcx, rsi
    rcx = t296;

    // 0x14083d738: neg rcx
    rcx = t297;

    // 0x14083d73b: mov rbx, qword ptr [rbp - 8]
    rbx = v5618;

    // 0x14083d743: add rcx, r12
    rcx = v7045;

    // 0x14083d757: add rax, qword ptr [rbp - 0x98]
    rax = t298;

    // 0x14083d75e: mov rdi, qword ptr [rbp - 0x30]
    rdi = v4741;

    // 0x14083d762: imul rax, rdi
    rax = t299;

    // 0x14083d770: sub rcx, rax
    rcx = t300;

    // 0x14083d773: add rax, qword ptr [rbp - 0x80]
    rax = t301;

    // 0x14083d781: add rdx, rax
    rdx = t302;

    // 0x14083d784: mov r10, qword ptr [rbp - 0x18]
    r10 = v5582;

    // 0x14083d78c: add rdx, rcx
    rdx = v7130;

    // 0x14083d7a0: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v4397;

    // 0x14083d7a7: imul rax, rcx
    rax = t303;

    // 0x14083d7b5: imul rdx, rcx
    rdx = t304;

    // 0x14083d7c3: add rcx, rdx
    rcx = t305;

    // 0x14083d7c6: imul rcx, qword ptr [rbp - 0xa8]
    rcx = v7179;

    // 0x14083d7ce: sub rdx, rcx
    rdx = t306;

    // 0x14083d7db: add rsi, rdx
    rsi = t307;

    // 0x14083d7de: imul rsi, rdi
    rsi = t308;

    // 0x14083d7e2: sub rdx, rsi
    rdx = t309;

    // 0x14083d7ef: add rdi, rdx
    rdi = t310;

    // 0x14083d7f2: imul rdi, r8
    rdi = v7223;

    // 0x14083d7f6: sub rdx, rdi
    rdx = t311;

    // 0x14083d803: add r8, rdx
    r8 = t312;

    // 0x14083d806: imul r8, qword ptr [rbp - 0x20]
    r8 = t313;

    // 0x14083d80b: sub rdx, r8
    rdx = t314;

    // 0x14083d818: add r9, rdx
    r9 = t315;

    // 0x14083d81f: sub rdx, r9
    rdx = v7257;

    // 0x14083d82c: add r10, rdx
    r10 = t316;

    // 0x14083d833: add rax, qword ptr [rbp - 0x78]
    rax = t317;

    // 0x14083d837: add rax, rcx
    rax = t318;

    // 0x14083d83a: add rax, rsi
    rax = t319;

    // 0x14083d83d: add rax, rdi
    rax = t320;

    // 0x14083d840: add rax, r8
    rax = t321;

    // 0x14083d843: add rax, r9
    rax = v7333;

    // 0x14083d846: add rax, r10
    rax = v7341;

    // 0x14083d853: add rcx, rax
    rcx = t322;

    // 0x14083d856: add rcx, r14
    rcx = t323;

    // 0x14083d859: mov r12, r11
    r12 = v6889;

    // 0x14083d863: pop rbp
    rbp = v2057;

    // 0x140476974: mov rsp, r12
    rsp = v7375;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6572;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v2050;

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
    r9 = v2051;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6676;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v6653;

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
    rbx = v6937;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7075;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140025768: mov rax, rcx
    rax = v7403;

    // 0x14002576b: movabs r8, 0xff51afd7ed558ccd
    r8 = 0xff51afd7ed558ccd;

    // 0x140025775: mov r9, rdx
    r9 = v7459;

    // 0x140025778: imul r9, r8
    r9 = t324;

    // 0x14002577c: mov r10, r9
    r10 = v7519;

    // 0x14002577f: shr r10, 0x20
    r10 = t325;

    // 0x140025783: mov rcx, r9
    rcx = v7519;

    // 0x140025786: shr rcx, 0x3c
    rcx = t326;

    // 0x14002578a: shr r10, cl
    r10 = t327;

    // 0x14002578d: xor r10, r9
    r10 = t328;

    // 0x140025790: imul r10, r8
    r10 = t329;

    // 0x140025794: xor r10, rdx
    r10 = t330;

    // 0x140025797: mov bl, byte ptr [rax + 8]
    rbx = t331;

    // 0x14002579a: mov rsi, qword ptr gs:[0x188]
    rsi = 0x0;

    // 0x1400257ad: imul rax, r10
    rax = t332;

    // 0x1400257bb: xor rcx, rdx
    rcx = t333;

    // 0x1400257be: xor rcx, rax
    rcx = t334;

    // 0x1400257cb: imul rax, r10
    rax = t335;

    // 0x1400257d6: sub rdx, rax
    rdx = t336;

    // 0x1400257d9: call rdx
    rsp = 0x7fff001fefb8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t337;
    *(uint8_t*)0x7fff001fee4e = t338;
    *(uint8_t*)0x7fff001fee4d = t339;
    *(uint8_t*)0x7fff001fee4c = t340;
    *(uint8_t*)0x7fff001fee4b = t341;
    *(uint8_t*)0x7fff001fee4a = t342;
    *(uint8_t*)0x7fff001fee49 = t343;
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
    *(uint8_t*)0x7fff001fee77 = t344;
    *(uint8_t*)0x7fff001fee76 = t345;
    *(uint8_t*)0x7fff001fee75 = t346;
    *(uint8_t*)0x7fff001fee74 = t347;
    *(uint8_t*)0x7fff001fee73 = t348;
    *(uint8_t*)0x7fff001fee72 = t349;
    *(uint8_t*)0x7fff001fee71 = t350;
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
    *(uint8_t*)0x7fff001fee97 = t351;
    *(uint8_t*)0x7fff001fee96 = t352;
    *(uint8_t*)0x7fff001fee95 = t353;
    *(uint8_t*)0x7fff001fee94 = t354;
    *(uint8_t*)0x7fff001fee93 = t355;
    *(uint8_t*)0x7fff001fee92 = t356;
    *(uint8_t*)0x7fff001fee91 = t357;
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
    *(uint8_t*)0x7fff001feecf = t358;
    *(uint8_t*)0x7fff001feece = t359;
    *(uint8_t*)0x7fff001feecd = t360;
    *(uint8_t*)0x7fff001feecc = t361;
    *(uint8_t*)0x7fff001feecb = t362;
    *(uint8_t*)0x7fff001feeca = t363;
    *(uint8_t*)0x7fff001feec9 = t364;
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
    *(uint8_t*)0x7fff001fee27 = t365;
    *(uint8_t*)0x7fff001fee26 = t366;
    *(uint8_t*)0x7fff001fee25 = t367;
    *(uint8_t*)0x7fff001fee24 = t368;
    *(uint8_t*)0x7fff001fee23 = t369;
    *(uint8_t*)0x7fff001fee22 = t370;
    *(uint8_t*)0x7fff001fee21 = t371;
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
    *(uint8_t*)0x7fff001fef2f = t372;
    *(uint8_t*)0x7fff001fef2e = t373;
    *(uint8_t*)0x7fff001fef2d = t374;
    *(uint8_t*)0x7fff001fef2c = t375;
    *(uint8_t*)0x7fff001fef2b = t376;
    *(uint8_t*)0x7fff001fef2a = t377;
    *(uint8_t*)0x7fff001fef29 = t378;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t379;
    *(uint8_t*)0x7fff001fef3e = t380;
    *(uint8_t*)0x7fff001fef3d = t381;
    *(uint8_t*)0x7fff001fef3c = t382;
    *(uint8_t*)0x7fff001fef3b = t383;
    *(uint8_t*)0x7fff001fef3a = t384;
    *(uint8_t*)0x7fff001fef39 = t385;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t386;
    *(uint8_t*)0x7fff001fef46 = t387;
    *(uint8_t*)0x7fff001fef45 = t388;
    *(uint8_t*)0x7fff001fef44 = t389;
    *(uint8_t*)0x7fff001fef43 = t390;
    *(uint8_t*)0x7fff001fef42 = t391;
    *(uint8_t*)0x7fff001fef41 = t392;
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
    *(uint8_t*)0x7fff001fef67 = t393;
    *(uint8_t*)0x7fff001fef66 = t394;
    *(uint8_t*)0x7fff001fef65 = t395;
    *(uint8_t*)0x7fff001fef64 = t396;
    *(uint8_t*)0x7fff001fef63 = t397;
    *(uint8_t*)0x7fff001fef62 = t398;
    *(uint8_t*)0x7fff001fef61 = t399;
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
    *(uint8_t*)0x7fff001fef97 = t400;
    *(uint8_t*)0x7fff001fef96 = t401;
    *(uint8_t*)0x7fff001fef95 = t402;
    *(uint8_t*)0x7fff001fef94 = t403;
    *(uint8_t*)0x7fff001fef93 = t404;
    *(uint8_t*)0x7fff001fef92 = t405;
    *(uint8_t*)0x7fff001fef91 = t406;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t407;
    *(uint8_t*)0x7fff001fef9e = t408;
    *(uint8_t*)0x7fff001fef9d = t409;
    *(uint8_t*)0x7fff001fef9c = t410;
    *(uint8_t*)0x7fff001fef9b = t411;
    *(uint8_t*)0x7fff001fef9a = t412;
    *(uint8_t*)0x7fff001fef99 = t413;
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
    *(uint8_t*)0x7fff001fefb7 = t414;
    *(uint8_t*)0x7fff001fefb6 = t415;
    *(uint8_t*)0x7fff001fefb5 = t416;
    *(uint8_t*)0x7fff001fefb4 = t417;
    *(uint8_t*)0x7fff001fefb3 = t418;
    *(uint8_t*)0x7fff001fefb2 = t419;
    *(uint8_t*)0x7fff001fefb1 = t420;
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

    // 0x14044ee1f: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140f83be7: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140f83bf8: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14083c9e7: push rbp
    *(uint8_t*)0x7fff001fee37 = t393;
    *(uint8_t*)0x7fff001fee36 = t394;
    *(uint8_t*)0x7fff001fee35 = t395;
    *(uint8_t*)0x7fff001fee34 = t396;
    *(uint8_t*)0x7fff001fee33 = t397;
    *(uint8_t*)0x7fff001fee32 = t398;
    *(uint8_t*)0x7fff001fee31 = t399;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14083c9f6: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0xd6;
    *(uint8_t*)0x7fff001fedb6 = 0xb5;
    *(uint8_t*)0x7fff001fedb5 = 0x50;
    *(uint8_t*)0x7fff001fedb4 = 0xc8;
    *(uint8_t*)0x7fff001fedb3 = 0x45;
    *(uint8_t*)0x7fff001fedb2 = 0x98;
    *(uint8_t*)0x7fff001fedb1 = 0xf3;
    *(uint64_t*)0x7fff001fedb0 = v2792;

    // 0x14083c9ff: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t421;
    *(uint8_t*)0x7fff001fee26 = t422;
    *(uint8_t*)0x7fff001fee25 = t423;
    *(uint8_t*)0x7fff001fee24 = t424;
    *(uint8_t*)0x7fff001fee23 = t425;
    *(uint8_t*)0x7fff001fee22 = t426;
    *(uint8_t*)0x7fff001fee21 = t427;
    *(uint64_t*)0x7fff001fee20 = v2805;

    // 0x14083ca08: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x60;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x4;
    *(uint64_t*)0x7fff001fed70 = v2818;

    // 0x14083ca14: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t428;
    *(uint8_t*)0x7fff001fee06 = t429;
    *(uint8_t*)0x7fff001fee05 = t430;
    *(uint8_t*)0x7fff001fee04 = t431;
    *(uint8_t*)0x7fff001fee03 = t432;
    *(uint8_t*)0x7fff001fee02 = t433;
    *(uint8_t*)0x7fff001fee01 = t434;
    *(uint64_t*)0x7fff001fee00 = v2831;

    // 0x14083ca20: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t435;
    *(uint8_t*)0x7fff001fedc6 = t436;
    *(uint8_t*)0x7fff001fedc5 = t437;
    *(uint8_t*)0x7fff001fedc4 = t438;
    *(uint8_t*)0x7fff001fedc3 = t439;
    *(uint8_t*)0x7fff001fedc2 = t440;
    *(uint8_t*)0x7fff001fedc1 = t441;
    *(uint64_t*)0x7fff001fedc0 = v2844;

    // 0x14083ca40: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xd0b685b14b427ac8;

    // 0x14083ca7a: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v2880;

    // 0x14083ca90: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x1;
    *(uint8_t*)0x7fff001fedbb = 0x40;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x3d;
    *(uint64_t*)0x7fff001fedb8 = v2955;

    // 0x14083ca9c: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v2968;

    // 0x14083caab: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = t442;
    *(uint8_t*)0x7fff001fed4e = t443;
    *(uint8_t*)0x7fff001fed4d = t444;
    *(uint8_t*)0x7fff001fed4c = t445;
    *(uint8_t*)0x7fff001fed4b = t446;
    *(uint8_t*)0x7fff001fed4a = t447;
    *(uint8_t*)0x7fff001fed49 = t448;
    *(uint64_t*)0x7fff001fed48 = v2981;

    // 0x14083caba: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = t449;
    *(uint8_t*)0x7fff001fed66 = t450;
    *(uint8_t*)0x7fff001fed65 = t451;
    *(uint8_t*)0x7fff001fed64 = t452;
    *(uint8_t*)0x7fff001fed63 = t453;
    *(uint8_t*)0x7fff001fed62 = t454;
    *(uint8_t*)0x7fff001fed61 = t455;
    *(uint64_t*)0x7fff001fed60 = v2994;

    // 0x14083cac9: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = t456;
    *(uint8_t*)0x7fff001fedce = t457;
    *(uint8_t*)0x7fff001fedcd = t458;
    *(uint8_t*)0x7fff001fedcc = t459;
    *(uint8_t*)0x7fff001fedcb = t460;
    *(uint8_t*)0x7fff001fedca = t461;
    *(uint8_t*)0x7fff001fedc9 = t462;
    *(uint64_t*)0x7fff001fedc8 = v3007;

    // 0x14083cad5: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = t463;
    *(uint8_t*)0x7fff001fedde = t464;
    *(uint8_t*)0x7fff001feddd = t465;
    *(uint8_t*)0x7fff001feddc = t466;
    *(uint8_t*)0x7fff001feddb = t467;
    *(uint8_t*)0x7fff001fedda = t468;
    *(uint8_t*)0x7fff001fedd9 = t469;
    *(uint64_t*)0x7fff001fedd8 = v3020;

    // 0x14083caff: mov word ptr [rdx + r15], ax
    *(uint8_t*)0x7fff001fed39 = 0x3f;
    *(uint8_t*)0x7fff001fed38 = 0x38;
    *(uint16_t*)0x7fff001fed38 = 0x3f38;

    // 0x14083cb3e: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x84b6258beea9ad1;

    // 0x14083cb44: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v3131;

    // 0x14083cb54: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x84b6258beea9ad2;

    // 0x14083cb5d: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v3161;

    // 0x14083cb6d: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x160ac2622f35ad70;

    // 0x14083cb73: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v3193;

    // 0x14083cb83: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x160ac2622f35ad6f;

    // 0x14083cb89: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = 0x86;
    *(uint8_t*)0x7fff001fedd6 = 0xcd;
    *(uint8_t*)0x7fff001fedd5 = 0xdc;
    *(uint8_t*)0x7fff001fedd4 = 0xd6;
    *(uint8_t*)0x7fff001fedd3 = 0x1e;
    *(uint8_t*)0x7fff001fedd2 = 0x52;
    *(uint8_t*)0x7fff001fedd1 = 0x8b;
    *(uint64_t*)0x7fff001fedd0 = v2859;

    // 0x14083cb90: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v3236;

    // 0x14083cba4: mov qword ptr [rbp - 0x40], r8
    *(uint64_t*)0x7fff001fedf0 = v2857;

    // 0x14083cbd0: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v3306;

    // 0x14083cbf3: mov qword ptr [rbp - 0xe0], r12
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x7f;
    *(uint8_t*)0x7fff001fed54 = 0xff;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x1f;
    *(uint8_t*)0x7fff001fed51 = 0xee;
    *(uint64_t*)0x7fff001fed50 = v2673;

    // 0x14083cc65: mov qword ptr [rbp - 0x38], r8
    *(uint64_t*)0x7fff001fedf8 = v3343;

    // 0x14083cc8e: mov qword ptr [rbp - 0x90], r9
    *(uint8_t*)0x7fff001feda7 = 0x21;
    *(uint8_t*)0x7fff001feda6 = 0xa0;
    *(uint8_t*)0x7fff001feda5 = 0xe5;
    *(uint8_t*)0x7fff001feda4 = 0xd3;
    *(uint8_t*)0x7fff001feda3 = 0xe0;
    *(uint8_t*)0x7fff001feda2 = 0xa8;
    *(uint8_t*)0x7fff001feda1 = 0x41;
    *(uint64_t*)0x7fff001feda0 = v3465;

    // 0x14083cce0: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xe673e0c7104b41c5;

    // 0x14083ccf4: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v3651;

    // 0x14083cd20: mov qword ptr [rbp - 0xb8], r11
    *(uint8_t*)0x7fff001fed7f = 0x31;
    *(uint8_t*)0x7fff001fed7e = 0xc5;
    *(uint8_t*)0x7fff001fed7d = 0xee;
    *(uint8_t*)0x7fff001fed7c = 0x8a;
    *(uint8_t*)0x7fff001fed7b = 0x56;
    *(uint8_t*)0x7fff001fed7a = 0x36;
    *(uint8_t*)0x7fff001fed79 = 0xc;
    *(uint64_t*)0x7fff001fed78 = v3731;

    // 0x14083cda2: mov qword ptr [rbp - 0x40], r15
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x7f;
    *(uint8_t*)0x7fff001fedf4 = 0xff;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x1f;
    *(uint8_t*)0x7fff001fedf1 = 0xf0;
    *(uint64_t*)0x7fff001fedf0 = v3871;

    // 0x14083ce1f: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x1;
    *(uint8_t*)0x7fff001fed6b = 0x40;
    *(uint8_t*)0x7fff001fed6a = 0x2;
    *(uint8_t*)0x7fff001fed69 = 0x57;
    *(uint64_t*)0x7fff001fed68 = v4019;

    // 0x14083cf0e: mov qword ptr [rbp - 0xb0], r10
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v4293;

    // 0x14083cf57: cmp r8, rcx
    *(bytes<0>*)<sym> = t470;

    // 0x14083cf62: and ecx, esi
    *(bytes<0>*)<sym> = t471;

    // 0x14083cf67: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t472;
    *(uint8_t*)0x7fff001fed96 = t473;
    *(uint8_t*)0x7fff001fed95 = t474;
    *(uint8_t*)0x7fff001fed94 = t475;
    *(uint8_t*)0x7fff001fed93 = t476;
    *(uint8_t*)0x7fff001fed92 = t477;
    *(uint8_t*)0x7fff001fed91 = t478;
    *(uint64_t*)0x7fff001fed90 = v4397;

    // 0x14083d026: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v4614;

    // 0x14083d083: cmp r10, rcx
    *(bytes<0>*)<sym> = t479;

    // 0x14083d08e: movzx ecx, r8b
    *(bytes<0>*)<sym> = t480;
    *(bytes<0>*)<sym> = t481;

    // 0x14083d092: and edx, ecx
    *(bytes<0>*)<sym> = t482;

    // 0x14083d097: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = t483;
    *(uint8_t*)0x7fff001fee06 = t484;
    *(uint8_t*)0x7fff001fee05 = t485;
    *(uint8_t*)0x7fff001fee04 = t486;
    *(uint8_t*)0x7fff001fee03 = t487;
    *(uint8_t*)0x7fff001fee02 = t488;
    *(uint8_t*)0x7fff001fee01 = t489;
    *(uint64_t*)0x7fff001fee00 = v4741;

    // 0x14083d0ca: mov qword ptr [rbp - 0x98], r10
    *(uint8_t*)0x7fff001fed9f = t490;
    *(uint8_t*)0x7fff001fed9e = t491;
    *(uint8_t*)0x7fff001fed9d = t492;
    *(uint8_t*)0x7fff001fed9c = t493;
    *(uint8_t*)0x7fff001fed9b = t494;
    *(uint8_t*)0x7fff001fed9a = t495;
    *(uint8_t*)0x7fff001fed99 = t496;
    *(uint64_t*)0x7fff001fed98 = v4812;

    // 0x14083d1eb: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5150;

    // 0x14083d224: and r10d, r13d
    *(bytes<0>*)<sym> = t497;

    // 0x14083d22a: mov qword ptr [rbp - 0x20], r10
    *(uint8_t*)0x7fff001fee17 = t498;
    *(uint8_t*)0x7fff001fee16 = t499;
    *(uint8_t*)0x7fff001fee15 = t500;
    *(uint8_t*)0x7fff001fee14 = t501;
    *(uint8_t*)0x7fff001fee13 = t502;
    *(uint8_t*)0x7fff001fee12 = t503;
    *(uint8_t*)0x7fff001fee11 = t504;
    *(uint64_t*)0x7fff001fee10 = v5226;

    // 0x14083d350: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5582;

    // 0x14083d363: or ecx, dword ptr [rbp - 0x88]
    *(bytes<0>*)<sym> = t505;

    // 0x14083d36f: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v5618;

    // 0x14083d3db: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t506;
    *(uint8_t*)0x7fff001fedfe = t507;
    *(uint8_t*)0x7fff001fedfd = t508;
    *(uint8_t*)0x7fff001fedfc = t509;
    *(uint8_t*)0x7fff001fedfb = t510;
    *(uint8_t*)0x7fff001fedfa = t511;
    *(uint8_t*)0x7fff001fedf9 = t512;
    *(uint64_t*)0x7fff001fedf8 = v5768;

    // 0x14083d3e2: mov ecx, eax
    *(bytes<0>*)<sym> = t513;

    // 0x14083d3eb: and ecx, r11d
    *(bytes<0>*)<sym> = t514;

    // 0x14083d3ee: add ecx, ecx
    *(bytes<0>*)<sym> = t515;

    // 0x14083d3f0: lea r8d, [rax + r11]
    *(bytes<0>*)<sym> = t516;

    // 0x14083d3fa: sub r8d, ecx
    *(bytes<0>*)<sym> = t517;

    // 0x14083d40b: and esi, ecx
    *(bytes<0>*)<sym> = t518;

    // 0x14083d417: and eax, edi
    *(bytes<0>*)<sym> = t519;

    // 0x14083d419: and r8d, edi
    *(bytes<0>*)<sym> = t520;

    // 0x14083d42a: lea r9d, [r15 + rcx]
    *(bytes<0>*)<sym> = t521;

    // 0x14083d433: cmp edx, eax
    *(bytes<0>*)<sym> = t522;

    // 0x14083d43c: cmp r8d, eax
    *(bytes<0>*)<sym> = t523;

    // 0x14083d443: add r9d, r13d
    *(bytes<0>*)<sym> = t524;

    // 0x14083d449: and ebx, edi
    *(bytes<0>*)<sym> = t525;

    // 0x14083d44b: sub r9d, esi
    *(bytes<0>*)<sym> = t526;

    // 0x14083d44e: sub r9d, r10d
    *(bytes<0>*)<sym> = t527;

    // 0x14083d451: and edi, r9d
    *(bytes<0>*)<sym> = t528;

    // 0x14083d48b: cmp ecx, ebx
    *(bytes<0>*)<sym> = t529;

    // 0x14083d490: add r15d, r13d
    *(bytes<0>*)<sym> = t530;

    // 0x14083d495: test r15d, 0xffffff
    *(bytes<0>*)<sym> = t531;

    // 0x14083d49f: and ecx, r13d
    *(bytes<0>*)<sym> = t532;

    // 0x14083d4a2: or ecx, eax
    *(bytes<0>*)<sym> = t533;

    // 0x14083d4a6: cmp edi, ebx
    *(bytes<0>*)<sym> = t534;

    // 0x14083d4ab: add esi, r10d
    *(bytes<0>*)<sym> = t535;

    // 0x14083d4ae: neg esi
    *(bytes<0>*)<sym> = t536;

    // 0x14083d4b2: test esi, 0xffffff
    *(bytes<0>*)<sym> = t537;

    // 0x14083d4bc: and edi, r10d
    *(bytes<0>*)<sym> = t538;

    // 0x14083d4bf: or edi, eax
    *(bytes<0>*)<sym> = t539;

    // 0x14083d4c4: imul edi, edx
    *(bytes<0>*)<sym> = t540;

    // 0x14083d4c7: add r14d, r11d
    *(bytes<0>*)<sym> = t541;

    // 0x14083d4ca: add r14d, ecx
    *(bytes<0>*)<sym> = t542;

    // 0x14083d4cd: add r14d, edi
    *(bytes<0>*)<sym> = t543;

    // 0x14083d4fc: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t544;
    *(uint8_t*)0x7fff001fedee = t545;
    *(uint8_t*)0x7fff001feded = t546;
    *(uint8_t*)0x7fff001fedec = t547;
    *(uint8_t*)0x7fff001fedeb = t487;
    *(uint8_t*)0x7fff001fedea = t488;
    *(uint8_t*)0x7fff001fede9 = t489;
    *(uint64_t*)0x7fff001fede8 = v6273;

    // 0x14083d565: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t548;
    *(uint8_t*)0x7fff001fee26 = t549;
    *(uint8_t*)0x7fff001fee25 = t550;
    *(uint8_t*)0x7fff001fee24 = t551;
    *(uint8_t*)0x7fff001fee23 = t502;
    *(uint8_t*)0x7fff001fee22 = t503;
    *(uint8_t*)0x7fff001fee21 = t504;
    *(uint64_t*)0x7fff001fee20 = v6400;

    // 0x14083d582: and r9d, 0x7cb39f2
    *(bytes<0>*)<sym> = t552;

    // 0x14083d58b: cmp r8, rdi
    *(bytes<0>*)<sym> = t553;

    // 0x14083d591: or ebx, r9d
    *(bytes<0>*)<sym> = t554;

    // 0x14083d594: cmp rdi, rcx
    *(bytes<0>*)<sym> = t555;

    // 0x14083d5ac: mov ecx, r14d
    *(bytes<0>*)<sym> = t556;

    // 0x14083d5af: adc ecx, 0
    *(bytes<0>*)<sym> = t557;

    // 0x14083d5b2: sub ecx, ebx
    *(bytes<0>*)<sym> = t558;

    // 0x14083d5b7: add ecx, 0x3e59cf9
    *(bytes<0>*)<sym> = t559;

    // 0x14083d656: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = t560;
    *(uint8_t*)0x7fff001fede6 = t561;
    *(uint8_t*)0x7fff001fede5 = t562;
    *(uint8_t*)0x7fff001fede4 = t563;
    *(uint8_t*)0x7fff001fede3 = t564;
    *(uint8_t*)0x7fff001fede2 = t565;
    *(uint8_t*)0x7fff001fede1 = t566;
    *(uint64_t*)0x7fff001fede0 = v6714;

    // 0x14083d693: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t567;
    *(uint8_t*)0x7fff001fedde = t568;
    *(uint8_t*)0x7fff001feddd = t569;
    *(uint8_t*)0x7fff001feddc = t570;
    *(uint8_t*)0x7fff001feddb = t571;
    *(uint8_t*)0x7fff001fedda = t572;
    *(uint8_t*)0x7fff001fedd9 = t573;
    *(uint64_t*)0x7fff001fedd8 = v6797;

    // 0x14083d6a6: and r14d, 0x327f9e8
    *(bytes<0>*)<sym> = t574;

    // 0x14083d6af: cmp rcx, rsi
    *(bytes<0>*)<sym> = t575;

    // 0x14083d6c7: mov qword ptr [r13 + r11], rax
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x2;
    *(uint8_t*)0x7fff001ff009 = 0x57;
    *(uint64_t*)0x7fff001ff008 = v6858;

    // 0x14083d6cc: or edx, r14d
    *(bytes<0>*)<sym> = t576;

    // 0x14083d6cf: cmp rsi, r9
    *(bytes<0>*)<sym> = t577;

    // 0x14083d6dd: mov qword ptr [r11], r14
    *(uint8_t*)0x7fff001fee47 = t578;
    *(uint8_t*)0x7fff001fee46 = t579;
    *(uint8_t*)0x7fff001fee45 = t580;
    *(uint8_t*)0x7fff001fee44 = t581;
    *(uint8_t*)0x7fff001fee43 = t582;
    *(uint8_t*)0x7fff001fee42 = t583;
    *(uint8_t*)0x7fff001fee41 = t584;
    *(uint64_t*)0x7fff001fee40 = v6891;

    // 0x14083d6e0: mov qword ptr [r11 + 8], r8
    *(uint8_t*)0x7fff001fee4f = t585;
    *(uint8_t*)0x7fff001fee4e = t586;
    *(uint8_t*)0x7fff001fee4d = t587;
    *(uint8_t*)0x7fff001fee4c = t588;
    *(uint8_t*)0x7fff001fee4b = t589;
    *(uint8_t*)0x7fff001fee4a = t590;
    *(uint8_t*)0x7fff001fee49 = t591;
    *(uint64_t*)0x7fff001fee48 = v6572;

    // 0x14083d6e4: mov qword ptr [r11 + 0xf0], r15
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v6676;

    // 0x14083d6eb: mov qword ptr [r11 + 0xf8], rbx
    *(uint8_t*)0x7fff001fef3f = t592;
    *(uint8_t*)0x7fff001fef3e = t593;
    *(uint8_t*)0x7fff001fef3d = t594;
    *(uint8_t*)0x7fff001fef3c = t595;
    *(uint8_t*)0x7fff001fef3b = t596;
    *(uint8_t*)0x7fff001fef3a = t597;
    *(uint8_t*)0x7fff001fef39 = t598;
    *(uint64_t*)0x7fff001fef38 = v6653;

    // 0x14083d6f6: mov qword ptr [r11 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t599;
    *(uint8_t*)0x7fff001fef96 = t600;
    *(uint8_t*)0x7fff001fef95 = t601;
    *(uint8_t*)0x7fff001fef94 = t602;
    *(uint8_t*)0x7fff001fef93 = t603;
    *(uint8_t*)0x7fff001fef92 = t604;
    *(uint8_t*)0x7fff001fef91 = t605;
    *(uint64_t*)0x7fff001fef90 = v6937;

    // 0x14083d700: adc esi, 0
    *(bytes<0>*)<sym> = t606;

    // 0x14083d703: sub esi, edx
    *(bytes<0>*)<sym> = t607;

    // 0x14083d705: add esi, 0x193fcf4
    *(bytes<0>*)<sym> = t608;

    // 0x14083d746: mov qword ptr [r11 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t609;
    *(uint8_t*)0x7fff001fefb6 = t610;
    *(uint8_t*)0x7fff001fefb5 = t611;
    *(uint8_t*)0x7fff001fefb4 = t612;
    *(uint8_t*)0x7fff001fefb3 = t613;
    *(uint8_t*)0x7fff001fefb2 = t614;
    *(uint8_t*)0x7fff001fefb1 = t615;
    *(uint64_t*)0x7fff001fefb0 = v7075;

    // 0x14083d78f: mov qword ptr [r11 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t616;
    *(uint8_t*)0x7fff001fefde = t617;
    *(uint8_t*)0x7fff001fefdd = t618;
    *(uint8_t*)0x7fff001fefdc = t619;
    *(uint8_t*)0x7fff001fefdb = t620;
    *(uint8_t*)0x7fff001fefda = t621;
    *(uint8_t*)0x7fff001fefd9 = t622;
    *(uint64_t*)0x7fff001fefd8 = v7144;

    // 0x140476977: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x47;
    *(uint8_t*)0x7fff001fee39 = 0x69;
    *(uint64_t*)0x7fff001fee38 = 0x14047697c;

    // 0x140476984: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x47;
    *(uint8_t*)0x7fff001feff9 = 0x69;
    *(uint64_t*)0x7fff001feff8 = 0x140476988;

    // 0x140025762: push rsi
    *(uint8_t*)0x7fff001feff7 = t623;
    *(uint8_t*)0x7fff001feff6 = t624;
    *(uint8_t*)0x7fff001feff5 = t625;
    *(uint8_t*)0x7fff001feff4 = t626;
    *(uint8_t*)0x7fff001feff3 = t627;
    *(uint8_t*)0x7fff001feff2 = t628;
    *(uint8_t*)0x7fff001feff1 = t629;
    *(uint64_t*)0x7fff001feff0 = v7423;

    // 0x140025763: push rbx
    *(uint8_t*)0x7fff001fefef = t630;
    *(uint8_t*)0x7fff001fefee = t631;
    *(uint8_t*)0x7fff001fefed = t632;
    *(uint8_t*)0x7fff001fefec = t633;
    *(uint8_t*)0x7fff001fefeb = t634;
    *(uint8_t*)0x7fff001fefea = t635;
    *(uint8_t*)0x7fff001fefe9 = t636;
    *(uint64_t*)0x7fff001fefe8 = v7453;

    // 0x1400257d9: call rdx
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x1;
    *(uint8_t*)0x7fff001fefbb = 0x40;
    *(uint8_t*)0x7fff001fefba = 0x2;
    *(uint8_t*)0x7fff001fefb9 = 0x57;
    *(uint64_t*)0x7fff001fefb8 = 0x1400257db;

    // 0x1a250b10d72ea150: add byte ptr [rax], al
    *(uint8_t*)0x9910d0a4264aca68 = t637;
    *(uint8_t*)0x9910d0a4264aca68 = t637;

    // 0x1a250b10d72ea152: add byte ptr [rax], al
    *(uint8_t*)0x9910d0a4264aca68 = t638;
    *(uint8_t*)0x9910d0a4264aca68 = t638;

    // 0x1a250b10d72ea154: add byte ptr [rax], al
    *(uint8_t*)0x9910d0a4264aca68 = t639;
    *(uint8_t*)0x9910d0a4264aca68 = t639;

    // 0x1a250b10d72ea156: add byte ptr [rax], al
    *(uint8_t*)0x9910d0a4264aca68 = t640;
    *(uint8_t*)0x9910d0a4264aca68 = t640;

    // 0x1a250b10d72ea158: add byte ptr [rax], al
    *(uint8_t*)0x9910d0a4264aca68 = t641;
    *(uint8_t*)0x9910d0a4264aca68 = t641;

    // 0x1a250b10d72ea15a: add byte ptr [rax], al
    *(uint8_t*)0x9910d0a4264aca68 = t642;
    *(uint8_t*)0x9910d0a4264aca68 = t642;

    // 0x1a250b10d72ea15c: add byte ptr [rax], al
    *(uint8_t*)0x9910d0a4264aca68 = t643;
    *(uint8_t*)0x9910d0a4264aca68 = t643;

    // 0x1a250b10d72ea15e: add byte ptr [rax], al
    *(uint8_t*)0x9910d0a4264aca68 = t644;
    *(uint8_t*)0x9910d0a4264aca68 = t644;

    // 0x1a250b10d72ea160: add byte ptr [rax], al
    *(uint8_t*)0x9910d0a4264aca68 = t645;
    *(uint8_t*)0x9910d0a4264aca68 = t645;

    // 0x1a250b10d72ea162: add byte ptr [rax], al
    *(uint8_t*)0x9910d0a4264aca68 = t646;
    *(uint8_t*)0x9910d0a4264aca68 = t646;

    // 0x1a250b10d72ea164: add byte ptr [rax], al
    *(uint8_t*)0x9910d0a4264aca68 = t647;
    *(uint8_t*)0x9910d0a4264aca68 = t647;

    // 0x1a250b10d72ea166: add byte ptr [rax], al
    *(uint8_t*)0x9910d0a4264aca68 = t648;
    *(uint8_t*)0x9910d0a4264aca68 = t648;

    // 0x1a250b10d72ea168: add byte ptr [rax], al
    *(uint8_t*)0x9910d0a4264aca68 = t649;
    *(uint8_t*)0x9910d0a4264aca68 = t649;

    // 0x1a250b10d72ea16a: add byte ptr [rax], al
    *(uint8_t*)0x9910d0a4264aca68 = t650;
    *(uint8_t*)0x9910d0a4264aca68 = t650;

    // 0x1a250b10d72ea16c: add byte ptr [rax], al
    *(uint8_t*)0x9910d0a4264aca68 = t651;
    *(uint8_t*)0x9910d0a4264aca68 = t651;

    // 0x1a250b10d72ea16e: add byte ptr [rax], al
    *(uint8_t*)0x9910d0a4264aca68 = t652;
    *(uint8_t*)0x9910d0a4264aca68 = t652;

    // 0x1a250b10d72ea170: add byte ptr [rax], al
    *(uint8_t*)0x9910d0a4264aca68 = t653;
    *(uint8_t*)0x9910d0a4264aca68 = t653;

    // 0x1a250b10d72ea172: add byte ptr [rax], al
    *(uint8_t*)0x9910d0a4264aca68 = t654;
    *(uint8_t*)0x9910d0a4264aca68 = t654;

    // 0x1a250b10d72ea174: add byte ptr [rax], al
    *(uint8_t*)0x9910d0a4264aca68 = t655;
    *(uint8_t*)0x9910d0a4264aca68 = t655;

    // 0x1a250b10d72ea176: add byte ptr [rax], al
    *(uint8_t*)0x9910d0a4264aca68 = t656;
    *(uint8_t*)0x9910d0a4264aca68 = t656;

    // 0x1a250b10d72ea178: add byte ptr [rax], al
    *(uint8_t*)0x9910d0a4264aca68 = t657;
    *(uint8_t*)0x9910d0a4264aca68 = t657;

    // 0x1a250b10d72ea17a: add byte ptr [rax], al
    *(uint8_t*)0x9910d0a4264aca68 = t658;
    *(uint8_t*)0x9910d0a4264aca68 = t658;

    // 0x1a250b10d72ea17c: add byte ptr [rax], al
    *(uint8_t*)0x9910d0a4264aca68 = t659;
    *(uint8_t*)0x9910d0a4264aca68 = t659;

    // 0x1a250b10d72ea17e: add byte ptr [rax], al
    *(uint8_t*)0x9910d0a4264aca68 = t660;
    *(uint8_t*)0x9910d0a4264aca68 = t660;

    // 0x1a250b10d72ea180: add byte ptr [rax], al
    *(uint8_t*)0x9910d0a4264aca68 = t661;
    *(uint8_t*)0x9910d0a4264aca68 = t661;

    // 0x1a250b10d72ea182: add byte ptr [rax], al
    *(uint8_t*)0x9910d0a4264aca68 = t662;
    *(uint8_t*)0x9910d0a4264aca68 = t662;

    // 0x1a250b10d72ea184: add byte ptr [rax], al
    *(uint8_t*)0x9910d0a4264aca68 = t663;
    *(uint8_t*)0x9910d0a4264aca68 = t663;

    // 0x1a250b10d72ea186: add byte ptr [rax], al
    *(uint8_t*)0x9910d0a4264aca68 = t664;
    *(uint8_t*)0x9910d0a4264aca68 = t664;

    // 0x1a250b10d72ea188: add byte ptr [rax], al
    *(uint8_t*)0x9910d0a4264aca68 = t665;
    *(uint8_t*)0x9910d0a4264aca68 = t665;

    // 0x1a250b10d72ea18a: add byte ptr [rax], al
    *(uint8_t*)0x9910d0a4264aca68 = t666;
    *(uint8_t*)0x9910d0a4264aca68 = t666;

    // 0x1a250b10d72ea18c: add byte ptr [rax], al
    *(uint8_t*)0x9910d0a4264aca68 = t667;
    *(uint8_t*)0x9910d0a4264aca68 = t667;

    // 0x1a250b10d72ea18e: add byte ptr [rax], al
    *(uint8_t*)0x9910d0a4264aca68 = t668;
    *(uint8_t*)0x9910d0a4264aca68 = t668;

    // 0x1a250b10d72ea190: add byte ptr [rax], al
    *(uint8_t*)0x9910d0a4264aca68 = t669;
    *(uint8_t*)0x9910d0a4264aca68 = t669;

    // 0x1a250b10d72ea192: add byte ptr [rax], al
    *(uint8_t*)0x9910d0a4264aca68 = t670;
    *(uint8_t*)0x9910d0a4264aca68 = t670;

    // 0x1a250b10d72ea194: add byte ptr [rax], al
    *(uint8_t*)0x9910d0a4264aca68 = t671;
    *(uint8_t*)0x9910d0a4264aca68 = t671;

    // 0x1a250b10d72ea196: add byte ptr [rax], al
    *(uint8_t*)0x9910d0a4264aca68 = t672;
    *(uint8_t*)0x9910d0a4264aca68 = t672;

    // 0x1a250b10d72ea198: add byte ptr [rax], al
    *(uint8_t*)0x9910d0a4264aca68 = t673;
    *(uint8_t*)0x9910d0a4264aca68 = t673;

    // 0x1a250b10d72ea19a: add byte ptr [rax], al
    *(uint8_t*)0x9910d0a4264aca68 = t674;
    *(uint8_t*)0x9910d0a4264aca68 = t674;

    // 0x1a250b10d72ea19c: add byte ptr [rax], al
    *(uint8_t*)0x9910d0a4264aca68 = t675;
    *(uint8_t*)0x9910d0a4264aca68 = t675;

    // 0x1a250b10d72ea19e: add byte ptr [rax], al
    *(uint8_t*)0x9910d0a4264aca68 = t676;
    *(uint8_t*)0x9910d0a4264aca68 = t676;

    // 0x1a250b10d72ea1a0: add byte ptr [rax], al
    *(uint8_t*)0x9910d0a4264aca68 = t677;
    *(uint8_t*)0x9910d0a4264aca68 = t677;

    // 0x1a250b10d72ea1a2: add byte ptr [rax], al
    *(uint8_t*)0x9910d0a4264aca68 = t678;
    *(uint8_t*)0x9910d0a4264aca68 = t678;

    // 0x1a250b10d72ea1a4: add byte ptr [rax], al
    *(uint8_t*)0x9910d0a4264aca68 = t679;
    *(uint8_t*)0x9910d0a4264aca68 = t679;
```
