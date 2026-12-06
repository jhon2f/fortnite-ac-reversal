# Devirtualized pseudocode — chain driver_1403f7085

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403f7085` |
| seed | `0x4b38acaf1b61f547` |
| insns_emulated | `3574` |
| expected_insns | `999` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x54111c656281835f` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 942 |
| raw mem_writes | 6178 |
| stmts after lifting | 2178 |
| constant-only writes before fold | 1263 |
| constant-only writes after fold  | 1263 |
| byte-stores coalesced | 107 |
| stmts killed by DCE | 619 |
| CSE duplicate RHS avoided | 84 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.45 |

## Final register state (meta.final_regs)

```
   rax = 0x54111c6562816fbd
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x54111c6562818361
```

## CSE common sub-expressions

```
    t1 = (v2848 - v2792)
    t2 = (v2870 + v2863)
    t3 = (v2878 - v2809)
    t4 = (v2894 + v2886)
    t5 = (v3432 & v3430)
    t6 = (v3430 >> 0x28)
    t7 = zext<?>(v3503)
    t8 = zext<?>(v3521)
    t9 = zext<?>(v3529)
   t10 = concat(0x0, (((~(v3564) & ~(v3568)) == 1) ? 0x1 : 0x0))
   t11 = zext<?>(v3572)
   t12 = zext<?>(v3589)
   t13 = (v3581 << 0x1c)
   t14 = (v3522 | v3597)
   t15 = concat(extract<63:8>(v3590), (((~(v3620) & ~(v3624)) == 1) ? 0x1 : 0x0))
   t16 = concat(extract<63:8>(v3573), ((v3633 == 1) ? 0x1 : 0x0))
   t17 = concat(0x0, ((((~(v3564) & ~(v3568)) == 1) ? 0x1 : 0x0) & ((v3633 == 1) ? 0x1 : 0x0)))
   t18 = concat(0x0, (((((~(v3564) & ~(v3568)) == 1) ? 0x1 : 0x0) & ((v3633 == 1) ? 0x1 : 0x0)) | (((~(v3620) & ~(v3624)) == 1) ? 0x1 : 0x0)))
   t19 = (v3659 & v3604)
   t20 = zext<?>(v3669)
   t21 = (v3670 << 0x38)
   t22 = (v3661 | v3672)
   t23 = (v3686 - v3421)
   t24 = (v3940 - v3897)
   t25 = (v4074 ^ v4072)
   t26 = (v4076 * v4072)
   t27 = (v4087 >> 0x3c)
   t28 = (v4096 >> 0x20)
   t29 = (v4098 >> (zext<64>(extract<7:0>(v4089)) & 0x3f))
   t30 = (v4105 ^ v4083)
   t31 = (v4112 * v4072)
   t32 = (v4125 ^ v4123)
   t33 = (v4127 * v4123)
   t34 = (v4138 >> 0x3c)
   t35 = (v4147 >> 0x20)
   t36 = (v4149 >> (zext<64>(extract<7:0>(v4140)) & 0x3f))
   t37 = (v4156 ^ v4134)
   t38 = (v4172 ^ v4170)
   t39 = (v4174 * v4170)
   t40 = (v4185 >> 0x3c)
   t41 = (v4194 >> 0x20)
   t42 = (v4196 >> (zext<64>(extract<7:0>(v4187)) & 0x3f))
   t43 = (v4163 * v4123)
   t44 = (v4203 ^ v4181)
   t45 = (v4214 * v4170)
   t46 = (v4221 ^ v4119)
   t47 = (v4234 ^ v4232)
   t48 = (v4236 * v4232)
   t49 = (v4247 >> 0x3c)
   t50 = (v4256 >> 0x20)
   t51 = (v4258 >> (zext<64>(extract<7:0>(v4249)) & 0x3f))
   t52 = (v4272 ^ v4225)
   t53 = (v4265 ^ v4243)
   t54 = (v4281 * v4232)
   t55 = (v4288 ^ v4119)
   t56 = (v4299 ^ v4292)
   t57 = (v4210 ^ v4119)
   t58 = (v4326 + v4308)
   t59 = (v4301 | v4274)
   t60 = concat(0x0, ((v4348 == 1) ? 0x1 : 0x0))
   t61 = (v4070 ^ v4352)
   t62 = (v4354 * v4352)
   t63 = (v4365 >> 0x3c)
   t64 = (v4374 >> 0x20)
   t65 = (v4376 >> (zext<64>(extract<7:0>(v4367)) & 0x3f))
   t66 = (v4383 ^ v4361)
   t67 = (v4390 * v4352)
   t68 = (v4397 ^ v4119)
   t69 = concat(0x0, ((v4423 == 1) ? 0x1 : 0x0))
   t70 = zext<?>(v4471)
   t71 = (v4328 * v4472)
   t72 = (v4578 - v4552)
   t73 = (v4855 - v4862)
   t74 = (v4878 + v4870)
   t75 = zext<?>(v4900)
   t76 = (v4905 ^ v4903)
   t77 = (v4907 * v4903)
   t78 = (v4918 >> 0x3c)
   t79 = (v4927 >> 0x20)
   t80 = (v4929 >> (zext<64>(extract<7:0>(v4920)) & 0x3f))
   t81 = (v4945 ^ v4943)
   t82 = (v4947 * v4943)
   t83 = (v4958 >> 0x3c)
   t84 = (v4967 >> 0x20)
   t85 = (v4969 >> (zext<64>(extract<7:0>(v4960)) & 0x3f))
   t86 = (v4936 ^ v4914)
   t87 = (v4983 * v4903)
   t88 = (v4976 ^ v4954)
   t89 = (v4994 * v4943)
   t90 = (v5016 - v4892)
   t91 = (v4990 ^ v5001)
   t92 = concat(0x0, ((v5067 == 1) ? 0x1 : 0x0))
   t93 = zext<?>(v5071)
   t94 = (v5083 ^ v5081)
   t95 = (v5085 * v5081)
   t96 = (v5096 >> 0x3c)
   t97 = (v5105 >> 0x20)
   t98 = (v5107 >> (zext<64>(extract<7:0>(v5098)) & 0x3f))
   t99 = (v5114 ^ v5092)
  t100 = (v5194 * v5081)
  t101 = (v5201 ^ v5001)
  t102 = concat(0x0, ((v5236 == 1) ? 0x1 : 0x0))
  t103 = (v5260 ^ v5247)
  t104 = (v5262 * v5247)
  t105 = (v5273 >> 0x3c)
  t106 = (v5282 >> 0x20)
  t107 = (v5284 >> (zext<64>(extract<7:0>(v5275)) & 0x3f))
  t108 = (v5291 ^ v5269)
  t109 = (v5298 * v5247)
  t110 = (v5305 ^ v5001)
  t111 = concat(0x0, ((v5324 == 1) ? 0x1 : 0x0))
  t112 = zext<?>(v5337)
  t113 = (v4901 ^ v5347)
  t114 = (v5349 * v5347)
  t115 = (v5360 >> 0x3c)
  t116 = (v5369 >> 0x20)
  t117 = (v5371 >> (zext<64>(extract<7:0>(v5362)) & 0x3f))
  t118 = (v5378 ^ v5356)
  t119 = (v5405 * v5347)
  t120 = (v5412 ^ v5001)
  t121 = (v5434 - v4892)
  t122 = (v5507 + v5457)
  t123 = (v5604 - v5596)
  t124 = (v5916 - v4892)
  t125 = (v5966 + v5958)
  t126 = (v5976 + v5123)
  t127 = (v6055 * v6057)
  t128 = (v6071 - v6063)
  t129 = (v6047 - v6087)
  t130 = (v6115 - v6063)
  t131 = (v6146 + v6138)
  t132 = (v6239 * v6250)
  t133 = (v6271 - v6258)
  t134 = (v6287 + v6279)
  t135 = (v6258 + v6248)
  t136 = (v6250 - v6258)
  t137 = (v6499 ^ v6495)
  t138 = (v6501 * v6495)
  t139 = (v6512 >> 0x3c)
  t140 = (v6521 >> 0x20)
  t141 = (v6523 >> (zext<64>(extract<7:0>(v6514)) & 0x3f))
  t142 = (v6530 ^ v6508)
  t143 = (v6545 * v6495)
  t144 = (v6558 ^ v6556)
  t145 = (v6560 * v6556)
  t146 = (v6571 >> 0x3c)
  t147 = (v6580 >> 0x20)
  t148 = (v6582 >> (zext<64>(extract<7:0>(v6573)) & 0x3f))
  t149 = (v6589 ^ v6567)
  t150 = (v6596 * v6556)
  t151 = (v6603 ^ v6552)
  t152 = (v6614 ^ v6607)
  t153 = (v6625 * v6623)
  t154 = extract<127:64>((zext<?>(v6625) * 0x80e667b2a494cf4f))
  t155 = (v6634 + v6628)
  t156 = (v6616 * v6644)
  t157 = (v6636 + v6646)
  t158 = (v6650 + zext<?>(v6678))
  t159 = (v6715 + v6676)
  t160 = ((v6725 + v6684) + zext<?>(v6719))
  t161 = (v6799 + v6801)
  t162 = (v6803 + 0x8e684)
  t163 = (v7062 + v4308)
  t164 = zext<?>(v7092)
  t165 = zext<?>(v7102)
  t166 = zext<?>(v7105)
  t167 = (v7129 + v5416)
  t168 = zext<?>(v7192)
  t169 = zext<?>(v7201)
  t170 = zext<?>(v7214)
  t171 = zext<?>(v7230)
  t172 = zext<?>(v7239)
  t173 = zext<?>(v7254)
  t174 = zext<?>(v7257)
  t175 = zext<?>(v7278)
  t176 = zext<?>(v7289)
  t177 = (v7403 + v7405)
  t178 = (v7407 + v7167)
  t179 = (v7070 >> 0x20)
  t180 = zext<?>(v7430)
  t181 = zext<?>(v7433)
  t182 = zext<?>(v7446)
  t183 = (v7455 + v7405)
  t184 = (v7457 + v7176)
  t185 = zext<?>(v7473)
  t186 = zext<?>(v7476)
  t187 = (v7137 >> 0x20)
  t188 = zext<?>(v7506)
  t189 = zext<?>(v7526)
  t190 = zext<?>(v7554)
  t191 = (v7415 >> 0x20)
  t192 = (v7465 >> 0x20)
  t193 = zext<?>(v7630)
  t194 = zext<?>(v7643)
  t195 = (v6799 * v7706)
  t196 = (v7712 * v7706)
  t197 = (v7718 + v7714)
  t198 = (v7740 + v7732)
  t199 = (v7762 + v7754)
  t200 = (v7776 + v7784)
  t201 = (v7800 + v7792)
  t202 = (v7814 + v7784)
  t203 = (v7708 + v7659)
  t204 = (v7890 + v7882)
  t205 = (v7892 + v6805)
  t206 = extract<63:56>(v2048)
  t207 = extract<55:48>(v2048)
  t208 = extract<47:40>(v2048)
  t209 = extract<39:32>(v2048)
  t210 = extract<31:24>(v2048)
  t211 = extract<23:16>(v2048)
  t212 = extract<15:8>(v2048)
  t213 = extract<63:56>(v2050)
  t214 = extract<55:48>(v2050)
  t215 = extract<47:40>(v2050)
  t216 = extract<39:32>(v2050)
  t217 = extract<31:24>(v2050)
  t218 = extract<23:16>(v2050)
  t219 = extract<15:8>(v2050)
  t220 = extract<63:56>(v2054)
  t221 = extract<55:48>(v2054)
  t222 = extract<47:40>(v2054)
  t223 = extract<39:32>(v2054)
  t224 = extract<31:24>(v2054)
  t225 = extract<23:16>(v2054)
  t226 = extract<15:8>(v2054)
  t227 = extract<63:56>(v2058)
  t228 = extract<55:48>(v2058)
  t229 = extract<47:40>(v2058)
  t230 = extract<39:32>(v2058)
  t231 = extract<31:24>(v2058)
  t232 = extract<23:16>(v2058)
  t233 = extract<15:8>(v2058)
  t234 = extract<63:56>(v2056)
  t235 = extract<55:48>(v2056)
  t236 = extract<47:40>(v2056)
  t237 = extract<39:32>(v2056)
  t238 = extract<31:24>(v2056)
  t239 = extract<23:16>(v2056)
  t240 = extract<15:8>(v2056)
  t241 = extract<63:56>(v2051)
  t242 = extract<55:48>(v2051)
  t243 = extract<47:40>(v2051)
  t244 = extract<39:32>(v2051)
  t245 = extract<31:24>(v2051)
  t246 = extract<23:16>(v2051)
  t247 = extract<15:8>(v2051)
  t248 = extract<63:56>(v2053)
  t249 = extract<55:48>(v2053)
  t250 = extract<47:40>(v2053)
  t251 = extract<39:32>(v2053)
  t252 = extract<31:24>(v2053)
  t253 = extract<23:16>(v2053)
  t254 = extract<15:8>(v2053)
  t255 = extract<63:56>(v2055)
  t256 = extract<55:48>(v2055)
  t257 = extract<47:40>(v2055)
  t258 = extract<39:32>(v2055)
  t259 = extract<31:24>(v2055)
  t260 = extract<23:16>(v2055)
  t261 = extract<15:8>(v2055)
  t262 = extract<63:56>(v2057)
  t263 = extract<55:48>(v2057)
  t264 = extract<47:40>(v2057)
  t265 = extract<39:32>(v2057)
  t266 = extract<31:24>(v2057)
  t267 = extract<23:16>(v2057)
  t268 = extract<15:8>(v2057)
  t269 = extract<63:56>(v2403)
  t270 = extract<55:48>(v2403)
  t271 = extract<47:40>(v2403)
  t272 = extract<39:32>(v2403)
  t273 = extract<31:24>(v2403)
  t274 = extract<23:16>(v2403)
  t275 = extract<15:8>(v2403)
  t276 = extract<63:56>(v2059)
  t277 = extract<55:48>(v2059)
  t278 = extract<47:40>(v2059)
  t279 = extract<39:32>(v2059)
  t280 = extract<31:24>(v2059)
  t281 = extract<23:16>(v2059)
  t282 = extract<15:8>(v2059)
  t283 = extract<63:56>(v2049)
  t284 = extract<55:48>(v2049)
  t285 = extract<47:40>(v2049)
  t286 = extract<39:32>(v2049)
  t287 = extract<31:24>(v2049)
  t288 = extract<23:16>(v2049)
  t289 = extract<15:8>(v2049)
  t290 = extract<63:56>(v2848)
  t291 = extract<55:48>(v2848)
  t292 = extract<47:40>(v2848)
  t293 = extract<39:32>(v2848)
  t294 = extract<31:24>(v2848)
  t295 = extract<23:16>(v2848)
  t296 = extract<15:8>(v2848)
  t297 = (0x63ed83b4 * extract<31:0>(v2403))
  t298 = (v3503 & 0xfffffff)
  t299 = (v3503 >> 0x1c)
  t300 = -(v3521)
  t301 = (v3529 + extract<31:0>(v3570))
  t302 = (0xfffffff & v3572)
  t303 = -(v3589)
  t304 = (((((~(v3564) & ~(v3568)) == 1) ? 0x1 : 0x0) & ((v3633 == 1) ? 0x1 : 0x0)) | (((~(v3620) & ~(v3624)) == 1) ? 0x1 : 0x0))
  t305 = zext<?>(v3668)
  t306 = extract<63:56>(v3679)
  t307 = extract<55:48>(v3679)
  t308 = extract<47:40>(v3679)
  t309 = extract<39:32>(v3679)
  t310 = extract<31:24>(v3679)
  t311 = extract<23:16>(v3679)
  t312 = extract<15:8>(v3679)
  t313 = extract<63:56>(v4308)
  t314 = extract<55:48>(v4308)
  t315 = extract<47:40>(v4308)
  t316 = extract<39:32>(v4308)
  t317 = extract<31:24>(v4308)
  t318 = extract<23:16>(v4308)
  t319 = extract<15:8>(v4308)
  t320 = (v4401 - v4408)
  t321 = (extract<31:0>(v4427) & extract<31:0>(v4350))
  t322 = extract<63:56>(v4472)
  t323 = extract<55:48>(v4472)
  t324 = extract<47:40>(v4472)
  t325 = extract<39:32>(v4472)
  t326 = extract<31:24>(v4471)
  t327 = extract<23:16>(v4471)
  t328 = extract<15:8>(v4471)
  t329 = extract<31:0>(v2057)
  t330 = (v5045 - v5052)
  t331 = extract<31:0>(v5069)
  t332 = ((v5067 == 1) ? 0x1 : 0x0)
  t333 = (v5214 - v5221)
  t334 = extract<31:0>(v5238)
  t335 = extract<63:56>(v4901)
  t336 = extract<55:48>(v4901)
  t337 = extract<47:40>(v4901)
  t338 = extract<39:32>(v4901)
  t339 = (v5309 - v5316)
  t340 = ((v5324 == 1) ? 0x1 : 0x0)
  t341 = extract<31:0>(v5328)
  t342 = (extract<31:0>(v5238) & extract<31:0>(v5328))
  t343 = extract<63:56>(v5416)
  t344 = extract<55:48>(v5416)
  t345 = extract<47:40>(v5416)
  t346 = extract<39:32>(v5416)
  t347 = extract<31:24>(v5416)
  t348 = extract<23:16>(v5416)
  t349 = extract<15:8>(v5416)
  t350 = extract<63:56>(v6011)
  t351 = extract<55:48>(v6011)
  t352 = extract<47:40>(v6011)
  t353 = extract<39:32>(v6011)
  t354 = extract<31:24>(v6011)
  t355 = extract<23:16>(v6011)
  t356 = extract<15:8>(v6011)
  t357 = extract<63:56>(v6333)
  t358 = extract<55:48>(v6333)
  t359 = extract<47:40>(v6333)
  t360 = extract<39:32>(v6333)
  t361 = extract<31:24>(v6333)
  t362 = extract<23:16>(v6333)
  t363 = extract<15:8>(v6333)
  t364 = extract<63:56>(v6805)
  t365 = extract<55:48>(v6805)
  t366 = extract<47:40>(v6805)
  t367 = extract<39:32>(v6805)
  t368 = extract<31:24>(v6805)
  t369 = extract<23:16>(v6805)
  t370 = extract<15:8>(v6805)
  t371 = extract<63:56>(v6222)
  t372 = extract<55:48>(v6222)
  t373 = extract<47:40>(v6222)
  t374 = extract<39:32>(v6222)
  t375 = extract<31:24>(v6222)
  t376 = extract<23:16>(v6222)
  t377 = extract<15:8>(v6222)
  t378 = extract<63:56>(v7023)
  t379 = extract<55:48>(v7023)
  t380 = extract<47:40>(v7023)
  t381 = extract<39:32>(v7023)
  t382 = extract<31:24>(v7023)
  t383 = extract<23:16>(v7023)
  t384 = extract<15:8>(v7023)
  t385 = (v7102 & extract<31:0>(v5069))
  t386 = (0x1eb98a00 - extract<31:0>(v7070))
  t387 = (v7192 + 0x5d68a95d)
  t388 = extract<31:0>(v7070)
  t389 = (0x5c3edb3f - v7214)
  t390 = (v7230 + 0x9fb6d76e)
  t391 = extract<31:0>(v7137)
  t392 = (v7254 - v7214)
  t393 = (0xc9c3a3dd - v7214)
  t394 = (0xbbd4045 - v7214)
  t395 = extract<31:24>(v7070)
  t396 = extract<23:16>(v7070)
  t397 = extract<15:8>(v7070)
  t398 = extract<31:0>(v7415)
  t399 = (v7430 - extract<31:0>(v7423))
  t400 = extract<31:0>(v7423)
  t401 = extract<31:0>(v7465)
  t402 = (v7473 - v7446)
  t403 = (extract<31:0>(v7499) - v7446)
  t404 = (0x6294c62c - v7446)
  t405 = (0x3c2b2b43 - v7446)
  t406 = extract<31:24>(v7423)
  t407 = extract<23:16>(v7423)
  t408 = extract<15:8>(v7423)
  t409 = extract<7:0>(v7423)
  t410 = (extract<31:0>(v7623) - extract<31:0>(v7616))
  t411 = extract<31:0>(v7616)
  t412 = extract<31:24>(v7616)
  t413 = extract<23:16>(v7616)
  t414 = extract<15:8>(v7616)
  t415 = extract<7:0>(v7616)
  t416 = extract<7:0>(v7966)
  t417 = (0x2 * extract<7:0>(v7966))
  t418 = (0x3 * extract<7:0>(v7966))
  t419 = (0x4 * extract<7:0>(v7966))
  t420 = (0x5 * extract<7:0>(v7966))
  t421 = (0x6 * extract<7:0>(v7966))
  t422 = (0x7 * extract<7:0>(v7966))
  t423 = (0x8 * extract<7:0>(v7966))
  t424 = (0x9 * extract<7:0>(v7966))
  t425 = (0xa * extract<7:0>(v7966))
  t426 = (0xb * extract<7:0>(v7966))
  t427 = (0xc * extract<7:0>(v7966))
  t428 = (0xd * extract<7:0>(v7966))
  t429 = (0xe * extract<7:0>(v7966))
  t430 = (0xf * extract<7:0>(v7966))
  t431 = (0x10 * extract<7:0>(v7966))
  t432 = (0x11 * extract<7:0>(v7966))
  t433 = (0x12 * extract<7:0>(v7966))
  t434 = (0x13 * extract<7:0>(v7966))
  t435 = (0x14 * extract<7:0>(v7966))
  t436 = (0x15 * extract<7:0>(v7966))
  t437 = (0x16 * extract<7:0>(v7966))
  t438 = (0x17 * extract<7:0>(v7966))
  t439 = (0x18 * extract<7:0>(v7966))
  t440 = (0x19 * extract<7:0>(v7966))
  t441 = (0x1a * extract<7:0>(v7966))
  t442 = (0x1b * extract<7:0>(v7966))
  t443 = (0x1c * extract<7:0>(v7966))
  t444 = (0x1d * extract<7:0>(v7966))
  t445 = (0x1e * extract<7:0>(v7966))
  t446 = (0x1f * extract<7:0>(v7966))
  t447 = (0x20 * extract<7:0>(v7966))
  t448 = (0x21 * extract<7:0>(v7966))
  t449 = (0x22 * extract<7:0>(v7966))
  t450 = (0x23 * extract<7:0>(v7966))
  t451 = (0x24 * extract<7:0>(v7966))
  t452 = (0x25 * extract<7:0>(v7966))
  t453 = (0x26 * extract<7:0>(v7966))
  t454 = (0x27 * extract<7:0>(v7966))
  t455 = (0x28 * extract<7:0>(v7966))
  t456 = (0x29 * extract<7:0>(v7966))
  t457 = (0x2a * extract<7:0>(v7966))
  t458 = (0x2b * extract<7:0>(v7966))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1420cdfba: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1401e00c4: mov rbp, rsp
    rbp = v2770;

    // 0x1401e00ce: mov rdi, qword ptr [r12 + 0xa8]
    rdi = v2315;

    // 0x1401e00d6: mov r8, qword ptr [r12 + 0x198]
    r8 = v2731;

    // 0x1401e0101: mov rax, rdx
    rax = v2833;

    // 0x1401e010b: mov rdx, qword ptr [r12 + 0x158]
    rdx = v2059;

    // 0x1401e0127: sub rdx, rdi
    rdx = t1;

    // 0x1401e012a: add rdx, rcx
    rdx = t2;

    // 0x1401e012d: sub rdx, r11
    rdx = t3;

    // 0x1401e013a: add rsi, rdx
    rsi = t4;

    // 0x1401e0166: mov rcx, r9
    rcx = v2939;

    // 0x1401e0177: mov r8, rdx
    r8 = v2956;

    // 0x1401e017d: sub r8, rsi
    r8 = v2966;

    // 0x1401e018d: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x1401e019c: add r11, rsi
    r11 = v2998;

    // 0x1401e019f: add r11, r9
    r11 = v3006;

    // 0x1401e01ab: mov rbx, rax
    rbx = v2992;

    // 0x1401e01b5: mov r12, rax
    r12 = v2992;

    // 0x1401e01c6: mov r11, r14
    r11 = v3071;

    // 0x1401e01d4: add r11, r10
    r11 = v3084;

    // 0x1401e01de: mov rsi, r15
    rsi = v3096;

    // 0x1401e01e5: add rsi, r11
    rsi = v3088;

    // 0x1401e0202: mov r13, rsi
    r13 = v3109;

    // 0x1401e0208: add r13, r13
    r13 = v3137;

    // 0x1401e020b: add rsi, rcx
    rsi = v3133;

    // 0x1401e020e: mov r9, rsi
    r9 = v3152;

    // 0x1401e0211: sub rsi, r13
    rsi = v3152;

    // 0x1401e0222: add rbx, r12
    rbx = v3170;

    // 0x1401e0229: add r15, rbx
    r15 = v3178;

    // 0x1401e0230: mov rbx, rax
    rbx = v2992;

    // 0x1401e023e: add rbx, r14
    rbx = v3201;

    // 0x1401e0241: add rbx, r15
    rbx = v3193;

    // 0x1401e0251: mov r15, r8
    r15 = v3126;

    // 0x1401e02a1: mov r12, r15
    r12 = v3248;

    // 0x1401e02b8: mov r13, qword ptr [rbp - 0x38]
    r13 = v2673;

    // 0x1401e02bc: mov rsi, qword ptr [r13 + 0x50]
    rsi = v2054;

    // 0x1401e02ca: and r8, rsi
    r8 = t5;

    // 0x1401e02d8: shr rsi, 0x28
    rsi = t6;

    // 0x1401e02e3: add rsi, r9
    rsi = v3454;

    // 0x1401e02e6: mov rcx, qword ptr [rbp - 0x30]
    rcx = v2794;

    // 0x1401e02fb: imul r9d, dword ptr [r13 + 0x150]
    r9 = t7;

    // 0x1401e030f: lea r8d, [r9 + rsi]
    r8 = t7;

    // 0x1401e0313: and r8d, r10d
    r8 = t8;

    // 0x1401e0316: shr r9d, 0x1c
    r9 = t9;

    // 0x1401e031a: mov r14, rsi
    r14 = v3476;

    // 0x1401e032c: seta bl
    rbx = t10;

    // 0x1401e032f: add r9d, ebx
    r9 = t11;

    // 0x1401e0332: add r14d, r9d
    r14 = t11;

    // 0x1401e0335: and r10d, r14d
    r10 = t12;

    // 0x1401e0338: shl r14, 0x1c
    r14 = t13;

    // 0x1401e033c: or r8, r14
    r8 = t14;

    // 0x1401e0346: seta r10b
    r10 = t15;

    // 0x1401e034d: sete r9b
    r9 = t16;

    // 0x1401e0351: and bl, r9b
    rbx = t17;

    // 0x1401e0354: or bl, r10b
    rbx = t18;

    // 0x1401e0357: add bl, sil
    rbx = t18;

    // 0x1401e0364: and rax, r8
    rax = t19;

    // 0x1401e0367: movzx esi, bl
    rsi = t20;

    // 0x1401e036a: shl rsi, 0x38
    rsi = t21;

    // 0x1401e036e: or rax, rsi
    rax = t22;

    // 0x1401e0371: mov rsi, rax
    rsi = v3679;

    // 0x1401e039f: sub rsi, r12
    rsi = t23;

    // 0x1401e03a2: mov r15, qword ptr [rbp - 0xb0]
    r15 = v2833;

    // 0x1401e03ad: add rsi, r12
    rsi = v3421;

    // 0x1401e03c4: mov rsi, rcx
    rsi = v3484;

    // 0x1401e03d4: imul rcx, r8
    rcx = v3718;

    // 0x1401e03ff: mov r11, rax
    r11 = v3844;

    // 0x1401e040f: mov rbx, rax
    rbx = v3867;

    // 0x1401e044c: mov rax, qword ptr [r13 + 0x100]
    rax = v2055;

    // 0x1401e0453: sub rax, r8
    rax = t24;

    // 0x1401e0456: sub rax, rdx
    rax = v3942;

    // 0x1401e049e: add rdx, r11
    rdx = v3852;

    // 0x1401e04b2: mov rdx, qword ptr [r13 + 0x88]
    rdx = v2058;

    // 0x1401e04c3: mov r9, rdx
    r9 = v4070;

    // 0x1401e04c6: xor r9, rax
    r9 = t25;

    // 0x1401e04c9: imul r9, rax
    r9 = t26;

    // 0x1401e04cd: mov rcx, r9
    rcx = v4083;

    // 0x1401e04d0: shr rcx, 0x3c
    rcx = t27;

    // 0x1401e04d4: mov r8, r9
    r8 = v4083;

    // 0x1401e04d7: shr r8, 0x20
    r8 = t28;

    // 0x1401e04db: shr r8, cl
    r8 = t29;

    // 0x1401e04de: xor r8, r9
    r8 = t30;

    // 0x1401e04e1: imul r8, rax
    r8 = t31;

    // 0x1401e04ef: mov r9, rdx
    r9 = v4070;

    // 0x1401e04f2: xor r9, rax
    r9 = t32;

    // 0x1401e04f5: imul r9, rax
    r9 = t33;

    // 0x1401e04f9: mov rcx, r9
    rcx = v4134;

    // 0x1401e04fc: shr rcx, 0x3c
    rcx = t34;

    // 0x1401e0500: mov rdi, r9
    rdi = v4134;

    // 0x1401e0503: shr rdi, 0x20
    rdi = t35;

    // 0x1401e0507: shr rdi, cl
    rdi = t36;

    // 0x1401e050a: xor rdi, r9
    rdi = t37;

    // 0x1401e0517: mov r11, rdx
    r11 = v4070;

    // 0x1401e051a: xor r11, r10
    r11 = t38;

    // 0x1401e051d: imul r11, r10
    r11 = t39;

    // 0x1401e0521: mov rcx, r11
    rcx = v4181;

    // 0x1401e0524: shr rcx, 0x3c
    rcx = t40;

    // 0x1401e0528: mov r9, r11
    r9 = v4181;

    // 0x1401e052b: shr r9, 0x20
    r9 = t41;

    // 0x1401e052f: shr r9, cl
    r9 = t42;

    // 0x1401e0532: imul rdi, rax
    rdi = t43;

    // 0x1401e0536: xor r9, r11
    r9 = t44;

    // 0x1401e0539: imul r9, r10
    r9 = t45;

    // 0x1401e053d: xor r9, r8
    r9 = t46;

    // 0x1401e054a: mov r10, rdx
    r10 = v4070;

    // 0x1401e054d: xor r10, rax
    r10 = t47;

    // 0x1401e0550: imul r10, rax
    r10 = t48;

    // 0x1401e0554: mov rcx, r10
    rcx = v4243;

    // 0x1401e0557: shr rcx, 0x3c
    rcx = t49;

    // 0x1401e055b: mov r11, r10
    r11 = v4243;

    // 0x1401e055e: shr r11, 0x20
    r11 = t50;

    // 0x1401e0562: shr r11, cl
    r11 = t51;

    // 0x1401e056f: xor rcx, r9
    rcx = t52;

    // 0x1401e0572: xor r11, r10
    r11 = t53;

    // 0x1401e0575: imul r11, rax
    r11 = t54;

    // 0x1401e0579: xor r11, r8
    r11 = t55;

    // 0x1401e0586: xor r9, r11
    r9 = t56;

    // 0x1401e0589: xor rdi, r8
    rdi = t57;

    // 0x1401e059d: add rax, rdi
    rax = t58;

    // 0x1401e05a2: or r9, rcx
    r9 = t59;

    // 0x1401e05a5: sete bl
    rbx = t60;

    // 0x1401e05b2: xor rdx, r9
    rdx = t61;

    // 0x1401e05b5: imul rdx, r9
    rdx = t62;

    // 0x1401e05b9: mov rcx, rdx
    rcx = v4361;

    // 0x1401e05bc: shr rcx, 0x3c
    rcx = t63;

    // 0x1401e05c0: mov r10, rdx
    r10 = v4361;

    // 0x1401e05c3: shr r10, 0x20
    r10 = t64;

    // 0x1401e05c7: shr r10, cl
    r10 = t65;

    // 0x1401e05ca: xor r10, rdx
    r10 = t66;

    // 0x1401e05cd: imul r10, r9
    r10 = t67;

    // 0x1401e05d1: xor r10, r8
    r10 = t68;

    // 0x1401e05e3: sete dl
    rdx = t69;

    // 0x1401e05e6: mov rdi, rdx
    rdi = v4425;

    // 0x1401e05f3: mov r12, qword ptr [rbp - 0x10]
    r12 = v2992;

    // 0x1401e05f7: mov r9, r12
    r9 = v4431;

    // 0x1401e05fa: xor r9, r8
    r9 = v4429;

    // 0x1401e0601: mov rcx, r9
    rcx = v4442;

    // 0x1401e0608: mov rdx, r9
    rdx = v4442;

    // 0x1401e0612: and edi, ebx
    rdi = t70;

    // 0x1401e062c: mov r9, r12
    r9 = v4431;

    // 0x1401e062f: xor r9, r8
    r9 = v4501;

    // 0x1401e0636: mov rcx, r9
    rcx = v4512;

    // 0x1401e063d: mov r10, r9
    r10 = v4512;

    // 0x1401e064e: imul rax, rdi
    rax = t71;

    // 0x1401e0654: mov rdi, r15
    rdi = v3745;

    // 0x1401e066a: sub r8, rax
    r8 = t72;

    // 0x1401e0690: mov r10, r12
    r10 = v4431;

    // 0x1401e0693: xor r10, r9
    r10 = v4618;

    // 0x1401e069a: mov rcx, r10
    rcx = v4629;

    // 0x1401e06a1: mov r11, r10
    r11 = v4629;

    // 0x1401e06d5: mov r11, r12
    r11 = v4431;

    // 0x1401e06d8: xor r11, r10
    r11 = v4702;

    // 0x1401e06df: mov rcx, r11
    rcx = v4713;

    // 0x1401e06e6: mov r14, r11
    r14 = v4713;

    // 0x1401e06ed: shr r14, cl
    r14 = v4728;

    // 0x1401e0717: mov r11, r12
    r11 = v4431;

    // 0x1401e071a: xor r11, r10
    r11 = v4779;

    // 0x1401e0721: mov rcx, r11
    rcx = v4790;

    // 0x1401e0728: mov r14, r11
    r14 = v4790;

    // 0x1401e0748: add r8, rax
    r8 = v4552;

    // 0x1401e074b: sub r14, r8
    r14 = t73;

    // 0x1401e0758: add r12, r14
    r12 = t74;

    // 0x1401e075f: add r12, r8
    r12 = v4862;

    // 0x1401e0762: mov r14d, dword ptr [r13 + 0x120]
    r14 = t75;

    // 0x1401e0773: mov r10, r14
    r10 = v4901;

    // 0x1401e0776: xor r10, r9
    r10 = t76;

    // 0x1401e0779: imul r10, r9
    r10 = t77;

    // 0x1401e077d: mov rcx, r10
    rcx = v4914;

    // 0x1401e0780: shr rcx, 0x3c
    rcx = t78;

    // 0x1401e0784: mov rax, r10
    rax = v4914;

    // 0x1401e0787: shr rax, 0x20
    rax = t79;

    // 0x1401e078b: shr rax, cl
    rax = t80;

    // 0x1401e0798: mov rbx, r14
    rbx = v4901;

    // 0x1401e079b: xor rbx, r11
    rbx = t81;

    // 0x1401e079e: imul rbx, r11
    rbx = t82;

    // 0x1401e07a2: mov rcx, rbx
    rcx = v4954;

    // 0x1401e07a5: shr rcx, 0x3c
    rcx = t83;

    // 0x1401e07a9: mov r8, rbx
    r8 = v4954;

    // 0x1401e07ac: shr r8, 0x20
    r8 = t84;

    // 0x1401e07b0: shr r8, cl
    r8 = t85;

    // 0x1401e07b3: xor rax, r10
    rax = t86;

    // 0x1401e07b6: imul rax, r9
    rax = t87;

    // 0x1401e07ba: xor r8, rbx
    r8 = t88;

    // 0x1401e07bd: imul r8, r11
    r8 = t89;

    // 0x1401e07c1: mov rdx, qword ptr [rbp - 0x40]
    rdx = v2939;

    // 0x1401e07d4: sub rsi, r12
    rsi = t90;

    // 0x1401e07e5: mov r11, rsi
    r11 = v5039;

    // 0x1401e07e8: xor rax, r8
    rax = t91;

    // 0x1401e07fa: sete dil
    rdi = t92;

    // 0x1401e07fe: mov r10d, edi
    r10 = t93;

    // 0x1401e080e: mov r9, r14
    r9 = v4901;

    // 0x1401e0811: xor r9, rax
    r9 = t94;

    // 0x1401e0814: imul r9, rax
    r9 = t95;

    // 0x1401e0818: mov rcx, r9
    rcx = v5092;

    // 0x1401e081b: shr rcx, 0x3c
    rcx = t96;

    // 0x1401e081f: mov rbx, r9
    rbx = v5092;

    // 0x1401e0822: shr rbx, 0x20
    rbx = t97;

    // 0x1401e0826: shr rbx, cl
    rbx = t98;

    // 0x1401e0829: mov rcx, r13
    rcx = v3428;

    // 0x1401e082c: mov rdi, qword ptr [r13]
    rdi = v2710;

    // 0x1401e0834: mov r13, qword ptr [r13 + 8]
    r13 = v2048;

    // 0x1401e0838: mov rdi, qword ptr [rcx + 0xc0]
    rdi = v2390;

    // 0x1401e0866: mov rdi, qword ptr [rbp - 0x20]
    rdi = v3014;

    // 0x1401e086a: mov rsi, qword ptr [rbp - 0x18]
    rsi = v3751;

    // 0x1401e0872: xor rbx, r9
    rbx = t99;

    // 0x1401e0875: imul rbx, rax
    rbx = t100;

    // 0x1401e0879: mov eax, r10d
    rax = t93;

    // 0x1401e087e: xor rbx, r8
    rbx = t101;

    // 0x1401e0890: sete dl
    rdx = t102;

    // 0x1401e08a7: mov rdi, r14
    rdi = v4901;

    // 0x1401e08aa: xor rdi, rsi
    rdi = t103;

    // 0x1401e08ad: imul rdi, rsi
    rdi = t104;

    // 0x1401e08b1: mov rcx, rdi
    rcx = v5269;

    // 0x1401e08b4: shr rcx, 0x3c
    rcx = t105;

    // 0x1401e08b8: mov r9, rdi
    r9 = v5269;

    // 0x1401e08bb: shr r9, 0x20
    r9 = t106;

    // 0x1401e08bf: shr r9, cl
    r9 = t107;

    // 0x1401e08c2: xor r9, rdi
    r9 = t108;

    // 0x1401e08c5: imul r9, rsi
    r9 = t109;

    // 0x1401e08c9: xor r9, r8
    r9 = t110;

    // 0x1401e08de: sete cl
    rcx = t111;

    // 0x1401e08e4: and edx, ecx
    rdx = t112;

    // 0x1401e08e6: mov r9, rdx
    r9 = v5338;

    // 0x1401e08f3: xor r14, rsi
    r14 = t113;

    // 0x1401e08f6: imul r14, rsi
    r14 = t114;

    // 0x1401e08fa: mov rcx, r14
    rcx = v5356;

    // 0x1401e08fd: shr rcx, 0x3c
    rcx = t115;

    // 0x1401e0901: mov rdx, r14
    rdx = v5356;

    // 0x1401e0904: shr rdx, 0x20
    rdx = t116;

    // 0x1401e0908: shr rdx, cl
    rdx = t117;

    // 0x1401e090e: mov rbx, r9
    rbx = v5385;

    // 0x1401e0915: xor rdx, r14
    rdx = t118;

    // 0x1401e0918: imul rdx, rsi
    rdx = t119;

    // 0x1401e091c: xor rdx, r8
    rdx = t120;

    // 0x1401e0926: mov rax, rdx
    rax = v5416;

    // 0x1401e0929: sub rax, r12
    rax = t121;

    // 0x1401e092c: mov r14, r11
    r14 = v5043;

    // 0x1401e0933: sub rax, r11
    rax = v5436;

    // 0x1401e0940: mov r10, qword ptr [rbp - 0x10]
    r10 = v2992;

    // 0x1401e0944: mov r9, r10
    r9 = v5467;

    // 0x1401e0947: xor r9, r8
    r9 = v5465;

    // 0x1401e094e: mov rcx, r9
    rcx = v5478;

    // 0x1401e0955: mov rdi, r9
    rdi = v5478;

    // 0x1401e0969: add r11, rax
    r11 = t122;

    // 0x1401e097d: mov r8, r10
    r8 = v5467;

    // 0x1401e0980: xor r8, rax
    r8 = v5528;

    // 0x1401e0987: mov rcx, r8
    rcx = v5539;

    // 0x1401e098e: mov r9, r8
    r9 = v5539;

    // 0x1401e09a3: mov rsi, qword ptr [rbp - 0x28]
    rsi = v3789;

    // 0x1401e09b0: add r15, r12
    r15 = v4892;

    // 0x1401e09bd: sub rdx, r15
    rdx = t123;

    // 0x1401e09e3: mov rbx, rax
    rbx = v5655;

    // 0x1401e09f4: mov rax, r10
    rax = v5467;

    // 0x1401e09f7: xor rax, r8
    rax = v5670;

    // 0x1401e09fe: mov rcx, rax
    rcx = v5681;

    // 0x1401e0a05: mov r9, rax
    r9 = v5681;

    // 0x1401e0a41: mov rax, r10
    rax = v5467;

    // 0x1401e0a44: xor rax, rsi
    rax = v5763;

    // 0x1401e0a4b: mov rcx, rax
    rcx = v5774;

    // 0x1401e0a52: mov r9, rax
    r9 = v5774;

    // 0x1401e0a88: xor r10, rbx
    r10 = v5849;

    // 0x1401e0a8f: mov rcx, r10
    rcx = v5858;

    // 0x1401e0a96: mov rax, r10
    rax = v5858;

    // 0x1401e0aa9: mov r8, rcx
    r8 = v5896;

    // 0x1401e0abd: sub rax, r12
    rax = t124;

    // 0x1401e0ac0: sub rax, qword ptr [rbp - 0x48]
    rax = v5934;

    // 0x1401e0ac4: sub rax, r11
    rax = v5942;

    // 0x1401e0ac7: sub rax, rdx
    rax = v5950;

    // 0x1401e0ad4: add rcx, rax
    rcx = t125;

    // 0x1401e0ad7: mov r14, r15
    r14 = v5596;

    // 0x1401e0ada: add r14, qword ptr [rbp - 0x60]
    r14 = t126;

    // 0x1401e0ade: add r14, rdx
    r14 = v5978;

    // 0x1401e0ae5: mov r15, r8
    r15 = v5903;

    // 0x1401e0aef: add r14, rcx
    r14 = v5986;

    // 0x1401e0af6: mov r10, qword ptr [rbp - 0x120]
    r10 = v3291;

    // 0x1401e0b01: add r10, qword ptr [rbp - 0x50]
    r10 = v3126;

    // 0x1401e0b05: sub r13, r10
    r13 = v5136;

    // 0x1401e0b08: mov rax, r13
    rax = v6047;

    // 0x1401e0b0b: mov r8, qword ptr [rbp - 0x90]
    r8 = v4472;

    // 0x1401e0b12: imul rax, r8
    rax = t127;

    // 0x1401e0b16: add r10, rax
    r10 = v6059;

    // 0x1401e0b19: mov r9, qword ptr [rbp - 0xd8]
    r9 = v3679;

    // 0x1401e0b20: sub r9, r10
    r9 = t128;

    // 0x1401e0b23: mov rdi, qword ptr [rbp - 0x98]
    rdi = v4560;

    // 0x1401e0b2e: add rax, r9
    rax = v6059;

    // 0x1401e0b31: sub r13, rax
    r13 = t129;

    // 0x1401e0b34: mov rax, r13
    rax = v6095;

    // 0x1401e0b37: mov r11, qword ptr [rbp - 0xa0]
    r11 = v4826;

    // 0x1401e0b4c: mov r14, qword ptr [rbp - 0x30]
    r14 = v2794;

    // 0x1401e0b53: sub rcx, r10
    rcx = t130;

    // 0x1401e0b56: sub rcx, rax
    rcx = v6122;

    // 0x1401e0b59: sub rcx, r9
    rcx = v6130;

    // 0x1401e0b66: add rdx, rcx
    rdx = t131;

    // 0x1401e0b69: add r9, r10
    r9 = v6063;

    // 0x1401e0b6c: sub r13, rax
    r13 = v6095;

    // 0x1401e0b6f: add r9, rax
    r9 = v6156;

    // 0x1401e0b72: mov r10, qword ptr [rbp - 0x88]
    r10 = v5026;

    // 0x1401e0b7d: sub r13, rdx
    r13 = v6164;

    // 0x1401e0b80: add r9, rdx
    r9 = v6172;

    // 0x1401e0b83: mov rax, r15
    rax = v5998;

    // 0x1401e0b86: or rax, qword ptr [rbp - 0xa8]
    rax = v5614;

    // 0x1401e0b8d: or rax, qword ptr [rbp - 0x58]
    rax = v5385;

    // 0x1401e0b95: add r9, r13
    r9 = v6194;

    // 0x1401e0b98: mov rcx, rdi
    rcx = v6081;

    // 0x1401e0b9b: or rcx, r8
    rcx = v6057;

    // 0x1401e0b9e: or rcx, r11
    rcx = v6232;

    // 0x1401e0ba1: mov rdi, qword ptr [rbp - 0x10]
    rdi = v2992;

    // 0x1401e0ba5: mov r8, qword ptr [rbp - 0xf8]
    r8 = v3421;

    // 0x1401e0baf: imul rcx, rdi
    rcx = t132;

    // 0x1401e0bc3: sub rdx, rcx
    rdx = t133;

    // 0x1401e0bd0: add rsi, rdx
    rsi = t134;

    // 0x1401e0bd3: lea rdx, [rcx + r8]
    rdx = t135;

    // 0x1401e0bd7: sub rdi, rcx
    rdi = t136;

    // 0x1401e0bde: add rdx, rsi
    rdx = v6297;

    // 0x1401e0be1: mov rcx, rdi
    rcx = v6299;

    // 0x1401e0be4: sub rcx, rsi
    rcx = v6319;

    // 0x1401e0beb: add rcx, rdx
    rcx = v6311;

    // 0x1401e0bf2: mov r8, qword ptr [rbp - 8]
    r8 = v3844;

    // 0x1401e0bfb: mov r13, qword ptr [rbp - 0xe0]
    r13 = v3867;

    // 0x1401e0c0b: mov rax, qword ptr [rbp - 0x80]
    rax = v5164;

    // 0x1401e0c0f: mov rsi, rax
    rsi = v6362;

    // 0x1401e0c1b: mov r10, qword ptr [rbp - 0x78]
    r10 = v5151;

    // 0x1401e0c1f: sbb r11, r10
    r11 = v6374;

    // 0x1401e0c22: sub r8, rax
    r8 = v6352;

    // 0x1401e0c25: mov rbx, rax
    rbx = v6362;

    // 0x1401e0c28: sbb r13, r10
    r13 = v6356;

    // 0x1401e0c35: mov rdi, qword ptr [rbp - 0x108]
    rdi = v3814;

    // 0x1401e0c5f: add r8, rbx
    r8 = v6394;

    // 0x1401e0c62: mov rdi, r13
    rdi = v6458;

    // 0x1401e0c72: mov r14, qword ptr [rbp - 0xc0]
    r14 = v4901;

    // 0x1401e0c79: mov r15, r14
    r15 = v6497;

    // 0x1401e0c7c: xor r15, rdx
    r15 = t137;

    // 0x1401e0c7f: imul r15, rdx
    r15 = t138;

    // 0x1401e0c83: mov rcx, r15
    rcx = v6508;

    // 0x1401e0c86: shr rcx, 0x3c
    rcx = t139;

    // 0x1401e0c8a: mov rax, r15
    rax = v6508;

    // 0x1401e0c8d: shr rax, 0x20
    rax = t140;

    // 0x1401e0c91: shr rax, cl
    rax = t141;

    // 0x1401e0c9b: mov r10, qword ptr [rbp - 0x100]
    r10 = v3925;

    // 0x1401e0ca2: lea rbx, [r10 + rcx]
    rbx = v6537;

    // 0x1401e0cae: xor rax, r15
    rax = t142;

    // 0x1401e0cb1: imul rax, rdx
    rax = t143;

    // 0x1401e0cbf: mov r10, r14
    r10 = v6497;

    // 0x1401e0cc2: xor r10, rdx
    r10 = t144;

    // 0x1401e0cc5: imul r10, rdx
    r10 = t145;

    // 0x1401e0cc9: mov rcx, r10
    rcx = v6567;

    // 0x1401e0ccc: shr rcx, 0x3c
    rcx = t146;

    // 0x1401e0cd0: mov r15, r10
    r15 = v6567;

    // 0x1401e0cd3: shr r15, 0x20
    r15 = t147;

    // 0x1401e0cd7: shr r15, cl
    r15 = t148;

    // 0x1401e0cda: xor r15, r10
    r15 = t149;

    // 0x1401e0cdd: imul r15, rdx
    r15 = t150;

    // 0x1401e0ce1: xor r15, rax
    r15 = t151;

    // 0x1401e0cee: xor rcx, r15
    rcx = t152;

    // 0x1401e0cfb: mov rax, rcx
    rax = v6616;

    // 0x1401e0cfe: mul rdx
    rax = t153;
    rdx = t154;

    // 0x1401e0d13: add r15, rdx
    r15 = t155;

    // 0x1401e0d20: imul rcx, r14
    rcx = t156;

    // 0x1401e0d24: add r15, rcx
    r15 = t157;

    // 0x1401e0d27: mov rdx, qword ptr [rbp - 8]
    rdx = v6462;

    // 0x1401e0d2b: sub rsi, rdx
    rsi = v6366;

    // 0x1401e0d2e: sbb r11, r13
    r11 = v6378;

    // 0x1401e0d31: add rsi, rax
    rsi = v6627;

    // 0x1401e0d34: adc r11, r15
    r11 = t158;

    // 0x1401e0d3a: mov rax, qword ptr [rbp - 0x128]
    rax = v3958;

    // 0x1401e0d4f: add rcx, rsi
    rcx = t159;

    // 0x1401e0d5c: adc rsi, r11
    rsi = t160;

    // 0x1401e0d5f: mov rax, qword ptr [rbp - 0x58]
    rax = v5385;

    // 0x1401e0d6b: add r8, rcx
    r8 = v6741;

    // 0x1401e0d71: mov rax, qword ptr [rbp - 0x28]
    rax = v3789;

    // 0x1401e0d82: mov r12, rax
    r12 = v6772;

    // 0x1401e0d85: add rcx, rdx
    rcx = v6658;

    // 0x1401e0d95: mov rax, qword ptr [rbp - 0x48]
    rax = v6011;

    // 0x1401e0d99: lea rdx, [r11 + rax]
    rdx = t161;

    // 0x1401e0d9d: add rdx, 0x8e684
    rdx = t162;

    // 0x1401e0da8: mov rax, qword ptr [rbp - 0x38]
    rax = v2673;

    // 0x1401e0daf: mov r13, rcx
    r13 = v6783;

    // 0x1401e0dbb: sbb r10, rsi
    r10 = v6847;

    // 0x1401e0dca: add r8, r13
    r8 = v6872;

    // 0x1401e0dd4: mov r12, rax
    r12 = v6824;

    // 0x1401e0dd7: mov r9, qword ptr [rbp - 0x18]
    r9 = v5655;

    // 0x1401e0de2: mov rax, qword ptr [rbp - 0x80]
    rax = v5164;

    // 0x1401e0df7: add rdx, r14
    rdx = v6923;

    // 0x1401e0dfa: mov r14, qword ptr [rbp - 0x78]
    r14 = v5151;

    // 0x1401e0e02: add r14, rdx
    r14 = v6934;

    // 0x1401e0e05: sub rax, rcx
    rax = v6929;

    // 0x1401e0e08: sbb r14, rsi
    r14 = v6948;

    // 0x1401e0e0b: sub rax, r13
    rax = v6956;

    // 0x1401e0e0e: sbb r14, r10
    r14 = v6964;

    // 0x1401e0e1d: add rax, r8
    rax = v6876;

    // 0x1401e0e23: mov rdx, qword ptr [rbp - 0x10]
    rdx = v6333;

    // 0x1401e0e49: mov r10, qword ptr [rbp - 0x60]
    r10 = v5123;

    // 0x1401e0e50: add rdx, qword ptr [rbp - 0x118]
    rdx = t163;

    // 0x1401e0e60: mov eax, dword ptr [rbp - 0x6c]
    rax = t164;

    // 0x1401e0e66: mov ecx, dword ptr [rbp - 0x20]
    rcx = t165;

    // 0x1401e0e69: and ecx, dword ptr [rbp - 0x70]
    rcx = t166;

    // 0x1401e0e7e: add rax, qword ptr [rbp - 0xd0]
    rax = t167;

    // 0x1401e0ea3: mov r14, qword ptr [rbp - 0x30]
    r14 = v2794;

    // 0x1401e0ec1: sub r14d, edx
    r14 = t168;

    // 0x1401e0ec4: add r14d, 0x5d68a95d
    r14 = t169;

    // 0x1401e0ecf: add r14d, edx
    r14 = t170;

    // 0x1401e0ed9: sub r8d, r14d
    r8 = t171;

    // 0x1401e0edc: add r8d, 0x9fb6d76e
    r8 = t172;

    // 0x1401e0ee3: mov r12, qword ptr [rbp - 0x50]
    r12 = v6440;

    // 0x1401e0eeb: mov r15d, eax
    r15 = t173;

    // 0x1401e0eee: sub r15d, r14d
    r15 = t174;

    // 0x1401e0f00: sub ebx, r14d
    rbx = t175;

    // 0x1401e0f06: sub r13d, r14d
    r13 = t176;

    // 0x1401e0f09: add r14d, r8d
    r14 = t170;

    // 0x1401e0f0c: sub r15d, r8d
    r15 = t174;

    // 0x1401e0f0f: sub ebx, r8d
    rbx = t175;

    // 0x1401e0f12: sub r13d, r8d
    r13 = t176;

    // 0x1401e0f1d: add r14d, r15d
    r14 = t170;

    // 0x1401e0f20: sub ebx, r15d
    rbx = t175;

    // 0x1401e0f23: sub r13d, r15d
    r13 = t176;

    // 0x1401e0f2a: add r14d, ebx
    r14 = t170;

    // 0x1401e0f2d: sub r13d, ebx
    r13 = t176;

    // 0x1401e0f30: mov rbx, qword ptr [rbp - 0x18]
    rbx = v6914;

    // 0x1401e0f38: add r13d, r14d
    r13 = t170;

    // 0x1401e0f3b: mov r8, qword ptr [rbp - 0x38]
    r8 = v2673;

    // 0x1401e0f50: mov r15, qword ptr [rbp - 0x130]
    r15 = v2848;

    // 0x1401e0f57: add r8, r15
    r8 = t177;

    // 0x1401e0f5a: add r8, rcx
    r8 = t178;

    // 0x1401e0f5d: shr rdx, 0x20
    rdx = t179;

    // 0x1401e0f61: mov r14d, r8d
    r14 = t180;

    // 0x1401e0f64: sub r14d, edx
    r14 = t181;

    // 0x1401e0f6c: add r14d, edx
    r14 = t182;

    // 0x1401e0f79: add rcx, r15
    rcx = t183;

    // 0x1401e0f7c: add rcx, r9
    rcx = t184;

    // 0x1401e0f7f: mov edx, ecx
    rdx = t185;

    // 0x1401e0f81: sub edx, r14d
    rdx = t186;

    // 0x1401e0f84: mov r9, r12
    r9 = v7248;

    // 0x1401e0f8b: add edx, r14d
    rdx = t182;

    // 0x1401e0f8e: shr rax, 0x20
    rax = t187;

    // 0x1401e0f92: sub eax, edx
    rax = t188;

    // 0x1401e0f9c: sub edi, edx
    rdi = t189;

    // 0x1401e0f9e: sub edi, eax
    rdi = t189;

    // 0x1401e0fa8: sub esi, edx
    rsi = t190;

    // 0x1401e0faa: add edx, eax
    rdx = t182;

    // 0x1401e0fac: sub esi, eax
    rsi = t190;

    // 0x1401e0fae: add edx, edi
    rdx = t182;

    // 0x1401e0fb0: sub esi, edi
    rsi = t190;

    // 0x1401e0fb5: add esi, edx
    rsi = t182;

    // 0x1401e0fb7: mov r12, qword ptr [rbp - 0x38]
    r12 = v2673;

    // 0x1401e0fc3: shr r8, 0x20
    r8 = t191;

    // 0x1401e0fc7: shr rcx, 0x20
    rcx = t192;

    // 0x1401e0fcb: sub ecx, r8d
    rcx = t193;

    // 0x1401e0fd2: add ecx, r8d
    rcx = t194;

    // 0x1401e0fdd: mov r10, qword ptr [rbp - 0xe8]
    r10 = v5138;

    // 0x1401e0fe4: mov rcx, qword ptr [rbp - 0x60]
    rcx = v5123;

    // 0x1401e0ff8: mov rdi, qword ptr [rbp - 0x88]
    rdi = v5026;

    // 0x1401e1006: add rax, rcx
    rax = v7673;

    // 0x1401e1011: mov rcx, qword ptr [rbp - 0x90]
    rcx = v4472;

    // 0x1401e1018: imul r11, rcx
    r11 = t195;

    // 0x1401e1026: imul rax, rcx
    rax = t196;

    // 0x1401e1034: add rcx, rax
    rcx = t197;

    // 0x1401e103f: sub rax, rcx
    rax = v7714;

    // 0x1401e104c: add rdx, rax
    rdx = t198;

    // 0x1401e1057: sub rax, rdx
    rax = v7732;

    // 0x1401e1064: add rsi, rax
    rsi = t199;

    // 0x1401e106b: sub rax, rsi
    rax = v7754;

    // 0x1401e1078: lea r8, [rax + rdi]
    r8 = t200;

    // 0x1401e1081: sub rax, r8
    rax = v7776;

    // 0x1401e108e: add r9, rax
    r9 = t201;

    // 0x1401e1099: sub rax, r9
    rax = v7792;

    // 0x1401e109c: add rax, rdi
    rax = t202;

    // 0x1401e10a7: add r11, r10
    r11 = t203;

    // 0x1401e10aa: add r11, rcx
    r11 = v7834;

    // 0x1401e10ad: add r11, rdx
    r11 = v7842;

    // 0x1401e10b0: add r11, rsi
    r11 = v7850;

    // 0x1401e10b3: add r11, r8
    r11 = v7858;

    // 0x1401e10b6: add r11, r9
    r11 = v7866;

    // 0x1401e10b9: add r11, rax
    r11 = v7874;

    // 0x1401e10c6: add rax, r11
    rax = t204;

    // 0x1401e10c9: add rax, qword ptr [rbp - 8]
    rax = t205;

    // 0x1401e10d4: pop rbp
    rbp = v2057;

    // 0x140420bea: mov rsp, r12
    rsp = v7607;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6222;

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
    rax = v7023;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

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
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v2049;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140420bfa: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t206;
    *(uint8_t*)0x7fff001fee4e = t207;
    *(uint8_t*)0x7fff001fee4d = t208;
    *(uint8_t*)0x7fff001fee4c = t209;
    *(uint8_t*)0x7fff001fee4b = t210;
    *(uint8_t*)0x7fff001fee4a = t211;
    *(uint8_t*)0x7fff001fee49 = t212;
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
    *(uint8_t*)0x7fff001fee77 = t213;
    *(uint8_t*)0x7fff001fee76 = t214;
    *(uint8_t*)0x7fff001fee75 = t215;
    *(uint8_t*)0x7fff001fee74 = t216;
    *(uint8_t*)0x7fff001fee73 = t217;
    *(uint8_t*)0x7fff001fee72 = t218;
    *(uint8_t*)0x7fff001fee71 = t219;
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
    *(uint8_t*)0x7fff001fee97 = t220;
    *(uint8_t*)0x7fff001fee96 = t221;
    *(uint8_t*)0x7fff001fee95 = t222;
    *(uint8_t*)0x7fff001fee94 = t223;
    *(uint8_t*)0x7fff001fee93 = t224;
    *(uint8_t*)0x7fff001fee92 = t225;
    *(uint8_t*)0x7fff001fee91 = t226;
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
    *(uint8_t*)0x7fff001feecf = t227;
    *(uint8_t*)0x7fff001feece = t228;
    *(uint8_t*)0x7fff001feecd = t229;
    *(uint8_t*)0x7fff001feecc = t230;
    *(uint8_t*)0x7fff001feecb = t231;
    *(uint8_t*)0x7fff001feeca = t232;
    *(uint8_t*)0x7fff001feec9 = t233;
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
    *(uint8_t*)0x7fff001fee27 = t234;
    *(uint8_t*)0x7fff001fee26 = t235;
    *(uint8_t*)0x7fff001fee25 = t236;
    *(uint8_t*)0x7fff001fee24 = t237;
    *(uint8_t*)0x7fff001fee23 = t238;
    *(uint8_t*)0x7fff001fee22 = t239;
    *(uint8_t*)0x7fff001fee21 = t240;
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
    *(uint8_t*)0x7fff001fef2f = t241;
    *(uint8_t*)0x7fff001fef2e = t242;
    *(uint8_t*)0x7fff001fef2d = t243;
    *(uint8_t*)0x7fff001fef2c = t244;
    *(uint8_t*)0x7fff001fef2b = t245;
    *(uint8_t*)0x7fff001fef2a = t246;
    *(uint8_t*)0x7fff001fef29 = t247;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t248;
    *(uint8_t*)0x7fff001fef3e = t249;
    *(uint8_t*)0x7fff001fef3d = t250;
    *(uint8_t*)0x7fff001fef3c = t251;
    *(uint8_t*)0x7fff001fef3b = t252;
    *(uint8_t*)0x7fff001fef3a = t253;
    *(uint8_t*)0x7fff001fef39 = t254;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t255;
    *(uint8_t*)0x7fff001fef46 = t256;
    *(uint8_t*)0x7fff001fef45 = t257;
    *(uint8_t*)0x7fff001fef44 = t258;
    *(uint8_t*)0x7fff001fef43 = t259;
    *(uint8_t*)0x7fff001fef42 = t260;
    *(uint8_t*)0x7fff001fef41 = t261;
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
    *(uint8_t*)0x7fff001fef67 = t262;
    *(uint8_t*)0x7fff001fef66 = t263;
    *(uint8_t*)0x7fff001fef65 = t264;
    *(uint8_t*)0x7fff001fef64 = t265;
    *(uint8_t*)0x7fff001fef63 = t266;
    *(uint8_t*)0x7fff001fef62 = t267;
    *(uint8_t*)0x7fff001fef61 = t268;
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
    *(uint8_t*)0x7fff001fef97 = t269;
    *(uint8_t*)0x7fff001fef96 = t270;
    *(uint8_t*)0x7fff001fef95 = t271;
    *(uint8_t*)0x7fff001fef94 = t272;
    *(uint8_t*)0x7fff001fef93 = t273;
    *(uint8_t*)0x7fff001fef92 = t274;
    *(uint8_t*)0x7fff001fef91 = t275;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t276;
    *(uint8_t*)0x7fff001fef9e = t277;
    *(uint8_t*)0x7fff001fef9d = t278;
    *(uint8_t*)0x7fff001fef9c = t279;
    *(uint8_t*)0x7fff001fef9b = t280;
    *(uint8_t*)0x7fff001fef9a = t281;
    *(uint8_t*)0x7fff001fef99 = t282;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t283;
    *(uint8_t*)0x7fff001fefb6 = t284;
    *(uint8_t*)0x7fff001fefb5 = t285;
    *(uint8_t*)0x7fff001fefb4 = t286;
    *(uint8_t*)0x7fff001fefb3 = t287;
    *(uint8_t*)0x7fff001fefb2 = t288;
    *(uint8_t*)0x7fff001fefb1 = t289;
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

    // 0x1403f709c: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1420cdfcb: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1420cdfdc: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1401e00c3: push rbp
    *(uint8_t*)0x7fff001fee37 = t262;
    *(uint8_t*)0x7fff001fee36 = t263;
    *(uint8_t*)0x7fff001fee35 = t264;
    *(uint8_t*)0x7fff001fee34 = t265;
    *(uint8_t*)0x7fff001fee33 = t266;
    *(uint8_t*)0x7fff001fee32 = t267;
    *(uint8_t*)0x7fff001fee31 = t268;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1401e00de: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = 0x10;
    *(uint8_t*)0x7fff001fee06 = 0x7d;
    *(uint8_t*)0x7fff001fee05 = 0x23;
    *(uint8_t*)0x7fff001fee04 = 0x82;
    *(uint8_t*)0x7fff001fee03 = 0xb9;
    *(uint8_t*)0x7fff001fee02 = 0x71;
    *(uint8_t*)0x7fff001fee01 = 0x5a;
    *(uint64_t*)0x7fff001fee00 = v2794;

    // 0x1401e00fb: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xcd2310c66bc46c0e;

    // 0x1401e0104: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v2833;

    // 0x1401e0113: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = t290;
    *(uint8_t*)0x7fff001fed06 = t291;
    *(uint8_t*)0x7fff001fed05 = t292;
    *(uint8_t*)0x7fff001fed04 = t293;
    *(uint8_t*)0x7fff001fed03 = t294;
    *(uint8_t*)0x7fff001fed02 = t295;
    *(uint8_t*)0x7fff001fed01 = t296;
    *(uint64_t*)0x7fff001fed00 = v2848;

    // 0x1401e014b: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x9dad1fe68d9fed4d;

    // 0x1401e015f: cmp r8, rdx
    *(bytes<0>*)<sym> = 0x9dad1fe68d9fed4e;

    // 0x1401e0169: mov qword ptr [rbp - 0x40], r9
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v2939;

    // 0x1401e01a2: mov qword ptr [rbp - 0x20], r11
    *(uint8_t*)0x7fff001fee17 = 0x6c;
    *(uint8_t*)0x7fff001fee16 = 0xeb;
    *(uint8_t*)0x7fff001fee15 = 0x28;
    *(uint8_t*)0x7fff001fee14 = 0xca;
    *(uint64_t*)0x7fff001fee10 = v3014;

    // 0x1401e01b1: mov qword ptr [rbp - 0x38], r12
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x7f;
    *(uint8_t*)0x7fff001fedfc = 0xff;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x1f;
    *(uint8_t*)0x7fff001fedf9 = 0xee;
    *(uint64_t*)0x7fff001fedf8 = v2673;

    // 0x1401e025b: cmp r10, r11
    *(bytes<0>*)<sym> = v3084;

    // 0x1401e0262: cmp r8, r11
    *(bytes<0>*)<sym> = v3126;

    // 0x1401e0265: mov qword ptr [rbp - 0x50], r8
    *(uint64_t*)0x7fff001fede0 = v3126;

    // 0x1401e0272: mov qword ptr [rbp - 0x120], r12
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v3291;

    // 0x1401e027f: cmp rsi, r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1401e029e: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1401e02cd: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v2992;

    // 0x1401e02fb: imul r9d, dword ptr [r13 + 0x150]
    *(bytes<0>*)<sym> = t297;

    // 0x1401e0313: and r8d, r10d
    *(bytes<0>*)<sym> = t298;

    // 0x1401e0316: shr r9d, 0x1c
    *(bytes<0>*)<sym> = t299;

    // 0x1401e0329: cmp r11d, r8d
    *(bytes<0>*)<sym> = t300;

    // 0x1401e032f: add r9d, ebx
    *(bytes<0>*)<sym> = t301;

    // 0x1401e0335: and r10d, r14d
    *(bytes<0>*)<sym> = t302;

    // 0x1401e0343: cmp r15d, r10d
    *(bytes<0>*)<sym> = t303;

    // 0x1401e034a: test r9d, r9d
    *(bytes<0>*)<sym> = v3572;

    // 0x1401e0367: movzx esi, bl
    *(bytes<0>*)<sym> = t304;
    *(bytes<0>*)<sym> = t305;

    // 0x1401e0374: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t306;
    *(uint8_t*)0x7fff001fed5e = t307;
    *(uint8_t*)0x7fff001fed5d = t308;
    *(uint8_t*)0x7fff001fed5c = t309;
    *(uint8_t*)0x7fff001fed5b = t310;
    *(uint8_t*)0x7fff001fed5a = t311;
    *(uint8_t*)0x7fff001fed59 = t312;
    *(uint64_t*)0x7fff001fed58 = v3679;

    // 0x1401e0398: mov qword ptr [rbp - 0xf8], r12
    *(uint8_t*)0x7fff001fed3f = 0x54;
    *(uint8_t*)0x7fff001fed3e = 0x11;
    *(uint8_t*)0x7fff001fed3d = 0x1c;
    *(uint8_t*)0x7fff001fed3c = 0x65;
    *(uint8_t*)0x7fff001fed3b = 0x62;
    *(uint8_t*)0x7fff001fed3a = 0x81;
    *(uint8_t*)0x7fff001fed39 = 0x6f;
    *(uint64_t*)0x7fff001fed38 = v3421;

    // 0x1401e03b0: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v3751;

    // 0x1401e03c1: cmp rcx, rdx
    *(bytes<0>*)<sym> = 0x6cc158840ee6601c;

    // 0x1401e03de: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0x38;
    *(uint8_t*)0x7fff001fed2e = 0x74;
    *(uint8_t*)0x7fff001fed2d = 0x12;
    *(uint8_t*)0x7fff001fed2c = 0xed;
    *(uint8_t*)0x7fff001fed2b = 0xf9;
    *(uint8_t*)0x7fff001fed2a = 0xb5;
    *(uint8_t*)0x7fff001fed29 = 0x70;
    *(uint64_t*)0x7fff001fed28 = v3814;

    // 0x1401e0402: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v3844;

    // 0x1401e0412: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v3867;

    // 0x1401e0445: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v3925;

    // 0x1401e045d: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v3958;

    // 0x1401e0492: mov qword ptr [rbp - 0x28], r10
    *(uint64_t*)0x7fff001fee08 = v3789;

    // 0x1401e04a1: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = 0x87;
    *(uint8_t*)0x7fff001fed26 = 0xa3;
    *(uint8_t*)0x7fff001fed25 = 0xd8;
    *(uint8_t*)0x7fff001fed24 = 0xb0;
    *(uint8_t*)0x7fff001fed23 = 0x1c;
    *(uint8_t*)0x7fff001fed22 = 0x75;
    *(uint8_t*)0x7fff001fed21 = 0x4d;
    *(uint64_t*)0x7fff001fed20 = v4032;

    // 0x1401e04ab: mov qword ptr [rbp - 0xf0], rdi
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v4051;

    // 0x1401e058c: mov qword ptr [rbp - 0x118], rdi
    *(uint8_t*)0x7fff001fed1f = t313;
    *(uint8_t*)0x7fff001fed1e = t314;
    *(uint8_t*)0x7fff001fed1d = t315;
    *(uint8_t*)0x7fff001fed1c = t316;
    *(uint8_t*)0x7fff001fed1b = t317;
    *(uint8_t*)0x7fff001fed1a = t318;
    *(uint8_t*)0x7fff001fed19 = t319;
    *(uint64_t*)0x7fff001fed18 = v4308;

    // 0x1401e05e0: cmp r10, rcx
    *(bytes<0>*)<sym> = t320;

    // 0x1401e0612: and edi, ebx
    *(bytes<0>*)<sym> = t321;

    // 0x1401e0614: mov qword ptr [rbp - 0x90], rdi
    *(uint8_t*)0x7fff001feda7 = t322;
    *(uint8_t*)0x7fff001feda6 = t323;
    *(uint8_t*)0x7fff001feda5 = t324;
    *(uint8_t*)0x7fff001feda4 = t325;
    *(uint8_t*)0x7fff001feda3 = t326;
    *(uint8_t*)0x7fff001feda2 = t327;
    *(uint8_t*)0x7fff001feda1 = t328;
    *(uint64_t*)0x7fff001feda0 = v4472;

    // 0x1401e0659: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v4560;

    // 0x1401e0680: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x5815d3681a5fc014;

    // 0x1401e06c4: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x2a2bd485d5ff4d3c;

    // 0x1401e0706: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x8d4829dfb028891f;

    // 0x1401e0737: mov qword ptr [rbp - 0xa0], rdi
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v4826;

    // 0x1401e0762: mov r14d, dword ptr [r13 + 0x120]
    *(bytes<0>*)<sym> = t329;

    // 0x1401e07da: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v5026;

    // 0x1401e07f7: cmp rax, rcx
    *(bytes<0>*)<sym> = t330;

    // 0x1401e07fe: mov r10d, edi
    *(bytes<0>*)<sym> = t331;

    // 0x1401e0801: mov dword ptr [rbp - 0x70], edi
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint8_t*)0x7fff001fedc0 = t332;
    *(uint32_t*)0x7fff001fedc0 = t331;

    // 0x1401e0830: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = 0x5;
    *(uint8_t*)0x7fff001fedd6 = 0xb9;
    *(uint8_t*)0x7fff001fedd5 = 0x97;
    *(uint8_t*)0x7fff001fedd4 = 0x81;
    *(uint8_t*)0x7fff001fedd3 = 0xb7;
    *(uint8_t*)0x7fff001fedd2 = 0xb1;
    *(uint8_t*)0x7fff001fedd1 = 0xfa;
    *(uint64_t*)0x7fff001fedd0 = v5123;

    // 0x1401e083f: mov qword ptr [rbp - 0xe8], rdi
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x1;
    *(uint8_t*)0x7fff001fed4b = 0x40;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x3d;
    *(uint64_t*)0x7fff001fed48 = v5138;

    // 0x1401e084d: mov qword ptr [rbp - 0x78], rdi
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v5151;

    // 0x1401e0858: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v5164;

    // 0x1401e086e: mov qword ptr [rcx + rdi], rsi
    *(uint8_t*)0x7fff001ff00f = 0x54;
    *(uint8_t*)0x7fff001ff00e = 0x11;
    *(uint8_t*)0x7fff001ff00d = 0x1c;
    *(uint8_t*)0x7fff001ff00c = 0x65;
    *(uint8_t*)0x7fff001ff00b = 0x62;
    *(uint8_t*)0x7fff001ff00a = 0x81;
    *(uint8_t*)0x7fff001ff009 = 0x6f;
    *(uint64_t*)0x7fff001ff008 = v5181;

    // 0x1401e088d: cmp rbx, rcx
    *(bytes<0>*)<sym> = t333;

    // 0x1401e0893: mov dword ptr [rbp - 0x20], edx
    *(uint32_t*)0x7fff001fee10 = t334;

    // 0x1401e08a0: mov qword ptr [rbp - 0xc0], r14
    *(uint8_t*)0x7fff001fed77 = t335;
    *(uint8_t*)0x7fff001fed76 = t336;
    *(uint8_t*)0x7fff001fed75 = t337;
    *(uint8_t*)0x7fff001fed74 = t338;
    *(uint8_t*)0x7fff001fed73 = t266;
    *(uint8_t*)0x7fff001fed72 = t267;
    *(uint8_t*)0x7fff001fed71 = t268;
    *(uint64_t*)0x7fff001fed70 = v4901;

    // 0x1401e08d6: cmp r9, rcx
    *(bytes<0>*)<sym> = t339;

    // 0x1401e08e1: mov dword ptr [rbp - 0x6c], ecx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = t340;
    *(uint32_t*)0x7fff001fedc4 = t341;

    // 0x1401e08e4: and edx, ecx
    *(bytes<0>*)<sym> = t342;

    // 0x1401e0911: mov qword ptr [rbp - 0x58], r9
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v5385;

    // 0x1401e091f: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = t343;
    *(uint8_t*)0x7fff001fed66 = t344;
    *(uint8_t*)0x7fff001fed65 = t345;
    *(uint8_t*)0x7fff001fed64 = t346;
    *(uint8_t*)0x7fff001fed63 = t347;
    *(uint8_t*)0x7fff001fed62 = t348;
    *(uint8_t*)0x7fff001fed61 = t349;
    *(uint64_t*)0x7fff001fed60 = v5416;

    // 0x1401e092f: mov qword ptr [rbp - 0x48], r11
    *(uint64_t*)0x7fff001fede8 = v5043;

    // 0x1401e09c3: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v5614;

    // 0x1401e09dd: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xc51ee7bb931f6476;

    // 0x1401e09e6: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v5655;

    // 0x1401e0a2c: cmp r9, rax
    *(bytes<0>*)<sym> = 0x3d52f26df08fd4b4;

    // 0x1401e0a33: mov dword ptr [rbp - 0x64], r14d
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint32_t*)0x7fff001fedcc = 0x0;

    // 0x1401e0a72: cmp r9, rax
    *(bytes<0>*)<sym> = 0xe181b80c0c80d3e;

    // 0x1401e0a7b: mov dword ptr [rbp - 0x68], ecx
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint8_t*)0x7fff001fedc8 = 0x0;
    *(uint32_t*)0x7fff001fedc8 = 0x0;

    // 0x1401e0ab6: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0xc7;
    *(uint8_t*)0x7fff001fed7e = 0xc1;
    *(uint8_t*)0x7fff001fed7d = 0x42;
    *(uint8_t*)0x7fff001fed7c = 0x67;
    *(uint8_t*)0x7fff001fed7b = 0xa4;
    *(uint8_t*)0x7fff001fed7a = 0xf8;
    *(uint8_t*)0x7fff001fed79 = 0xc3;
    *(uint64_t*)0x7fff001fed78 = v5916;

    // 0x1401e0ae8: mov qword ptr [rbp - 0xc8], r8
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v5903;

    // 0x1401e0af2: mov qword ptr [rbp - 0x48], r14
    *(uint8_t*)0x7fff001fedef = t350;
    *(uint8_t*)0x7fff001fedee = t351;
    *(uint8_t*)0x7fff001feded = t352;
    *(uint8_t*)0x7fff001fedec = t353;
    *(uint8_t*)0x7fff001fedeb = t354;
    *(uint8_t*)0x7fff001fedea = t355;
    *(uint8_t*)0x7fff001fede9 = t356;
    *(uint64_t*)0x7fff001fede8 = v6011;

    // 0x1401e0bee: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t357;
    *(uint8_t*)0x7fff001fee26 = t358;
    *(uint8_t*)0x7fff001fee25 = t359;
    *(uint8_t*)0x7fff001fee24 = t360;
    *(uint8_t*)0x7fff001fee23 = t361;
    *(uint8_t*)0x7fff001fee22 = t362;
    *(uint8_t*)0x7fff001fee21 = t363;
    *(uint64_t*)0x7fff001fee20 = v6333;

    // 0x1401e0c4f: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6440;

    // 0x1401e0c5b: mov qword ptr [rbp - 8], r8
    *(uint64_t*)0x7fff001fee28 = v6462;

    // 0x1401e0d41: movups xmmword ptr [rax + rbx], xmm1
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint8_t*)0x7fff001fecf8 = 0x0;
    *(uint8_t*)0x7fff001fecf7 = 0x87;
    *(uint8_t*)0x7fff001fecf6 = 0xa3;
    *(uint8_t*)0x7fff001fecf5 = 0xd8;
    *(uint8_t*)0x7fff001fecf4 = 0xb0;
    *(uint8_t*)0x7fff001fecf3 = 0x1c;
    *(uint8_t*)0x7fff001fecf2 = 0x75;
    *(uint8_t*)0x7fff001fecf1 = 0x4d;
    *(uint128_t*)0x7fff001fecf0 = 0x87a3d8b01c754dac;

    // 0x1401e0da4: mov qword ptr [rbp - 8], rdx
    *(uint8_t*)0x7fff001fee2f = t364;
    *(uint8_t*)0x7fff001fee2e = t365;
    *(uint8_t*)0x7fff001fee2d = t366;
    *(uint8_t*)0x7fff001fee2c = t367;
    *(uint8_t*)0x7fff001fee2b = t368;
    *(uint8_t*)0x7fff001fee2a = t369;
    *(uint8_t*)0x7fff001fee29 = t370;
    *(uint64_t*)0x7fff001fee28 = v6805;

    // 0x1401e0dac: mov qword ptr [rax], rdx
    *(uint8_t*)0x7fff001fee47 = t364;
    *(uint8_t*)0x7fff001fee46 = t365;
    *(uint8_t*)0x7fff001fee45 = t366;
    *(uint8_t*)0x7fff001fee44 = t367;
    *(uint8_t*)0x7fff001fee43 = t368;
    *(uint8_t*)0x7fff001fee42 = t369;
    *(uint8_t*)0x7fff001fee41 = t370;
    *(uint64_t*)0x7fff001fee40 = v6805;

    // 0x1401e0dbe: mov qword ptr [rbp - 0x28], r12
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6781;

    // 0x1401e0dd0: mov qword ptr [rax + 8], r9
    *(uint8_t*)0x7fff001fee4f = t371;
    *(uint8_t*)0x7fff001fee4e = t372;
    *(uint8_t*)0x7fff001fee4d = t373;
    *(uint8_t*)0x7fff001fee4c = t374;
    *(uint8_t*)0x7fff001fee4b = t375;
    *(uint8_t*)0x7fff001fee4a = t376;
    *(uint8_t*)0x7fff001fee49 = t377;
    *(uint64_t*)0x7fff001fee48 = v6222;

    // 0x1401e0e11: mov qword ptr [rbp - 0x18], r9
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6914;

    // 0x1401e0e27: mov qword ptr [r12 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = t378;
    *(uint8_t*)0x7fff001fef36 = t379;
    *(uint8_t*)0x7fff001fef35 = t380;
    *(uint8_t*)0x7fff001fef34 = t381;
    *(uint8_t*)0x7fff001fef33 = t382;
    *(uint8_t*)0x7fff001fef32 = t383;
    *(uint8_t*)0x7fff001fef31 = t384;
    *(uint64_t*)0x7fff001fef30 = v7023;

    // 0x1401e0e2f: mov qword ptr [r12 + 0x168], r14
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = v7015;

    // 0x1401e0e37: mov qword ptr [r12 + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v7007;

    // 0x1401e0e5d: mov dword ptr [rbp - 0x10], ebx
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint32_t*)0x7fff001fee20 = 0x0;

    // 0x1401e0e60: mov eax, dword ptr [rbp - 0x6c]
    *(bytes<0>*)<sym> = t341;

    // 0x1401e0e66: mov ecx, dword ptr [rbp - 0x20]
    *(bytes<0>*)<sym> = t334;

    // 0x1401e0e69: and ecx, dword ptr [rbp - 0x70]
    *(bytes<0>*)<sym> = t385;

    // 0x1401e0e6e: mov dword ptr [rbp - 0x20], ecx
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint32_t*)0x7fff001fee10 = 0x0;

    // 0x1401e0ec1: sub r14d, edx
    *(bytes<0>*)<sym> = t386;

    // 0x1401e0ec4: add r14d, 0x5d68a95d
    *(bytes<0>*)<sym> = t387;

    // 0x1401e0ecf: add r14d, edx
    *(bytes<0>*)<sym> = t388;

    // 0x1401e0ed9: sub r8d, r14d
    *(bytes<0>*)<sym> = t389;

    // 0x1401e0edc: add r8d, 0x9fb6d76e
    *(bytes<0>*)<sym> = t390;

    // 0x1401e0eeb: mov r15d, eax
    *(bytes<0>*)<sym> = t391;

    // 0x1401e0eee: sub r15d, r14d
    *(bytes<0>*)<sym> = t392;

    // 0x1401e0f00: sub ebx, r14d
    *(bytes<0>*)<sym> = t393;

    // 0x1401e0f06: sub r13d, r14d
    *(bytes<0>*)<sym> = t394;

    // 0x1401e0f3f: mov dword ptr [r8 + 0x198], r13d
    *(uint8_t*)0x7fff001fefdb = t395;
    *(uint8_t*)0x7fff001fefda = t396;
    *(uint8_t*)0x7fff001fefd9 = t397;
    *(uint32_t*)0x7fff001fefd8 = v7214;

    // 0x1401e0f61: mov r14d, r8d
    *(bytes<0>*)<sym> = t398;

    // 0x1401e0f64: sub r14d, edx
    *(bytes<0>*)<sym> = t399;

    // 0x1401e0f6c: add r14d, edx
    *(bytes<0>*)<sym> = t400;

    // 0x1401e0f7f: mov edx, ecx
    *(bytes<0>*)<sym> = t401;

    // 0x1401e0f81: sub edx, r14d
    *(bytes<0>*)<sym> = t402;

    // 0x1401e0f92: sub eax, edx
    *(bytes<0>*)<sym> = t403;

    // 0x1401e0f9c: sub edi, edx
    *(bytes<0>*)<sym> = t404;

    // 0x1401e0fa8: sub esi, edx
    *(bytes<0>*)<sym> = t405;

    // 0x1401e0fbb: mov dword ptr [r12 + 0x19c], esi
    *(uint8_t*)0x7fff001fefdf = t406;
    *(uint8_t*)0x7fff001fefde = t407;
    *(uint8_t*)0x7fff001fefdd = t408;
    *(uint8_t*)0x7fff001fefdc = t409;
    *(uint32_t*)0x7fff001fefdc = v7446;

    // 0x1401e0fcb: sub ecx, r8d
    *(bytes<0>*)<sym> = t410;

    // 0x1401e0fd2: add ecx, r8d
    *(bytes<0>*)<sym> = t411;

    // 0x1401e0fd5: mov dword ptr [r12 + 0x1a0], ecx
    *(uint8_t*)0x7fff001fefe3 = t412;
    *(uint8_t*)0x7fff001fefe2 = t413;
    *(uint8_t*)0x7fff001fefe1 = t414;
    *(uint8_t*)0x7fff001fefe0 = t415;
    *(uint32_t*)0x7fff001fefe0 = v7643;

    // 0x1401e1009: mov qword ptr [r12 + 0x1a4], rax
    *(uint8_t*)0x7fff001fefeb = 0x0;
    *(uint8_t*)0x7fff001fefea = 0x0;
    *(uint8_t*)0x7fff001fefe9 = 0x0;
    *(uint8_t*)0x7fff001fefe8 = 0x1;
    *(uint8_t*)0x7fff001fefe7 = 0x40;
    *(uint8_t*)0x7fff001fefe6 = 0x39;
    *(uint8_t*)0x7fff001fefe5 = 0x7c;
    *(uint64_t*)0x7fff001fefe4 = v7687;

    // 0x140420bed: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x42;
    *(uint8_t*)0x7fff001fee39 = 0xb;
    *(uint64_t*)0x7fff001fee38 = 0x140420bf2;

    // 0x140420bfa: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x42;
    *(uint8_t*)0x7fff001feff9 = 0xb;
    *(uint64_t*)0x7fff001feff8 = 0x140420bfe;

    // 0x54111c6562816fbd: add byte ptr [rax], al
    *(uint8_t*)0x54111c6562816fbd = t416;
    *(uint8_t*)0x54111c6562816fbd = t416;

    // 0x54111c6562816fbf: add byte ptr [rax], al
    *(uint8_t*)0x54111c6562816fbd = t417;
    *(uint8_t*)0x54111c6562816fbd = t417;

    // 0x54111c6562816fc1: add byte ptr [rax], al
    *(uint8_t*)0x54111c6562816fbd = t418;
    *(uint8_t*)0x54111c6562816fbd = t418;

    // 0x54111c6562816fc3: add byte ptr [rax], al
    *(uint8_t*)0x54111c6562816fbd = t419;
    *(uint8_t*)0x54111c6562816fbd = t419;

    // 0x54111c6562816fc5: add byte ptr [rax], al
    *(uint8_t*)0x54111c6562816fbd = t420;
    *(uint8_t*)0x54111c6562816fbd = t420;

    // 0x54111c6562816fc7: add byte ptr [rax], al
    *(uint8_t*)0x54111c6562816fbd = t421;
    *(uint8_t*)0x54111c6562816fbd = t421;

    // 0x54111c6562816fc9: add byte ptr [rax], al
    *(uint8_t*)0x54111c6562816fbd = t422;
    *(uint8_t*)0x54111c6562816fbd = t422;

    // 0x54111c6562816fcb: add byte ptr [rax], al
    *(uint8_t*)0x54111c6562816fbd = t423;
    *(uint8_t*)0x54111c6562816fbd = t423;

    // 0x54111c6562816fcd: add byte ptr [rax], al
    *(uint8_t*)0x54111c6562816fbd = t424;
    *(uint8_t*)0x54111c6562816fbd = t424;

    // 0x54111c6562816fcf: add byte ptr [rax], al
    *(uint8_t*)0x54111c6562816fbd = t425;
    *(uint8_t*)0x54111c6562816fbd = t425;

    // 0x54111c6562816fd1: add byte ptr [rax], al
    *(uint8_t*)0x54111c6562816fbd = t426;
    *(uint8_t*)0x54111c6562816fbd = t426;

    // 0x54111c6562816fd3: add byte ptr [rax], al
    *(uint8_t*)0x54111c6562816fbd = t427;
    *(uint8_t*)0x54111c6562816fbd = t427;

    // 0x54111c6562816fd5: add byte ptr [rax], al
    *(uint8_t*)0x54111c6562816fbd = t428;
    *(uint8_t*)0x54111c6562816fbd = t428;

    // 0x54111c6562816fd7: add byte ptr [rax], al
    *(uint8_t*)0x54111c6562816fbd = t429;
    *(uint8_t*)0x54111c6562816fbd = t429;

    // 0x54111c6562816fd9: add byte ptr [rax], al
    *(uint8_t*)0x54111c6562816fbd = t430;
    *(uint8_t*)0x54111c6562816fbd = t430;

    // 0x54111c6562816fdb: add byte ptr [rax], al
    *(uint8_t*)0x54111c6562816fbd = t431;
    *(uint8_t*)0x54111c6562816fbd = t431;

    // 0x54111c6562816fdd: add byte ptr [rax], al
    *(uint8_t*)0x54111c6562816fbd = t432;
    *(uint8_t*)0x54111c6562816fbd = t432;

    // 0x54111c6562816fdf: add byte ptr [rax], al
    *(uint8_t*)0x54111c6562816fbd = t433;
    *(uint8_t*)0x54111c6562816fbd = t433;

    // 0x54111c6562816fe1: add byte ptr [rax], al
    *(uint8_t*)0x54111c6562816fbd = t434;
    *(uint8_t*)0x54111c6562816fbd = t434;

    // 0x54111c6562816fe3: add byte ptr [rax], al
    *(uint8_t*)0x54111c6562816fbd = t435;
    *(uint8_t*)0x54111c6562816fbd = t435;

    // 0x54111c6562816fe5: add byte ptr [rax], al
    *(uint8_t*)0x54111c6562816fbd = t436;
    *(uint8_t*)0x54111c6562816fbd = t436;

    // 0x54111c6562816fe7: add byte ptr [rax], al
    *(uint8_t*)0x54111c6562816fbd = t437;
    *(uint8_t*)0x54111c6562816fbd = t437;

    // 0x54111c6562816fe9: add byte ptr [rax], al
    *(uint8_t*)0x54111c6562816fbd = t438;
    *(uint8_t*)0x54111c6562816fbd = t438;

    // 0x54111c6562816feb: add byte ptr [rax], al
    *(uint8_t*)0x54111c6562816fbd = t439;
    *(uint8_t*)0x54111c6562816fbd = t439;

    // 0x54111c6562816fed: add byte ptr [rax], al
    *(uint8_t*)0x54111c6562816fbd = t440;
    *(uint8_t*)0x54111c6562816fbd = t440;

    // 0x54111c6562816fef: add byte ptr [rax], al
    *(uint8_t*)0x54111c6562816fbd = t441;
    *(uint8_t*)0x54111c6562816fbd = t441;

    // 0x54111c6562816ff1: add byte ptr [rax], al
    *(uint8_t*)0x54111c6562816fbd = t442;
    *(uint8_t*)0x54111c6562816fbd = t442;

    // 0x54111c6562816ff3: add byte ptr [rax], al
    *(uint8_t*)0x54111c6562816fbd = t443;
    *(uint8_t*)0x54111c6562816fbd = t443;

    // 0x54111c6562816ff5: add byte ptr [rax], al
    *(uint8_t*)0x54111c6562816fbd = t444;
    *(uint8_t*)0x54111c6562816fbd = t444;

    // 0x54111c6562816ff7: add byte ptr [rax], al
    *(uint8_t*)0x54111c6562816fbd = t445;
    *(uint8_t*)0x54111c6562816fbd = t445;

    // 0x54111c6562816ff9: add byte ptr [rax], al
    *(uint8_t*)0x54111c6562816fbd = t446;
    *(uint8_t*)0x54111c6562816fbd = t446;

    // 0x54111c6562816ffb: add byte ptr [rax], al
    *(uint8_t*)0x54111c6562816fbd = t447;
    *(uint8_t*)0x54111c6562816fbd = t447;

    // 0x54111c6562816ffd: add byte ptr [rax], al
    *(uint8_t*)0x54111c6562816fbd = t448;
    *(uint8_t*)0x54111c6562816fbd = t448;

    // 0x54111c6562816fff: add byte ptr [rax], al
    *(uint8_t*)0x54111c6562816fbd = t449;
    *(uint8_t*)0x54111c6562816fbd = t449;

    // 0x54111c6562817001: add byte ptr [rax], al
    *(uint8_t*)0x54111c6562816fbd = t450;
    *(uint8_t*)0x54111c6562816fbd = t450;

    // 0x54111c6562817003: add byte ptr [rax], al
    *(uint8_t*)0x54111c6562816fbd = t451;
    *(uint8_t*)0x54111c6562816fbd = t451;

    // 0x54111c6562817005: add byte ptr [rax], al
    *(uint8_t*)0x54111c6562816fbd = t452;
    *(uint8_t*)0x54111c6562816fbd = t452;

    // 0x54111c6562817007: add byte ptr [rax], al
    *(uint8_t*)0x54111c6562816fbd = t453;
    *(uint8_t*)0x54111c6562816fbd = t453;

    // 0x54111c6562817009: add byte ptr [rax], al
    *(uint8_t*)0x54111c6562816fbd = t454;
    *(uint8_t*)0x54111c6562816fbd = t454;

    // 0x54111c656281700b: add byte ptr [rax], al
    *(uint8_t*)0x54111c6562816fbd = t455;
    *(uint8_t*)0x54111c6562816fbd = t455;

    // 0x54111c656281700d: add byte ptr [rax], al
    *(uint8_t*)0x54111c6562816fbd = t456;
    *(uint8_t*)0x54111c6562816fbd = t456;

    // 0x54111c656281700f: add byte ptr [rax], al
    *(uint8_t*)0x54111c6562816fbd = t457;
    *(uint8_t*)0x54111c6562816fbd = t457;

    // 0x54111c6562817011: add byte ptr [rax], al
    *(uint8_t*)0x54111c6562816fbd = t458;
    *(uint8_t*)0x54111c6562816fbd = t458;
```
