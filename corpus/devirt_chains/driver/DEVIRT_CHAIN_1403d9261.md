# Devirtualized pseudocode — chain driver_1403d9261

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403d9261` |
| seed | `0x6b5bcf552d215a2f` |
| insns_emulated | `3451` |
| expected_insns | `1028` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xb473ee7ac7c8cd05` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 951 |
| raw mem_writes | 6055 |
| stmts after lifting | 2368 |
| constant-only writes before fold | 1304 |
| constant-only writes after fold  | 1304 |
| byte-stores coalesced | 131 |
| stmts killed by DCE | 620 |
| CSE duplicate RHS avoided | 57 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 4.24 |

## Final register state (meta.final_regs)

```
   rax = 0xb473ee7ac7c8ba93
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xb473ee7ac7c8cd07
```

## CSE common sub-expressions

```
    t1 = zext<?>(v4101)
    t2 = zext<?>(v4104)
    t3 = zext<?>(v4114)
    t4 = zext<?>(v4117)
    t5 = zext<?>(v4125)
    t6 = zext<?>(v4134)
    t7 = zext<?>(v4143)
    t8 = zext<?>(v4151)
    t9 = zext<?>(v4160)
   t10 = zext<?>(v4169)
   t11 = zext<?>(v4178)
   t12 = (v4186 >> 0x1a)
   t13 = zext<?>(v4195)
   t14 = zext<?>(v4198)
   t15 = (v4206 >> 0x19)
   t16 = zext<?>(v4217)
   t17 = concat(0x0, (((~(v4234) & ~(v4238)) == 1) ? 0x1 : 0x0))
   t18 = zext<?>(v4250)
   t19 = zext<?>(v4261)
   t20 = zext<?>(v4270)
   t21 = (v4271 << 0x1a)
   t22 = (v4179 | v4281)
   t23 = zext<?>(v4295)
   t24 = zext<?>(v4303)
   t25 = (v4311 >> 0x34)
   t26 = (v4320 >> 0x33)
   t27 = zext<?>(v4331)
   t28 = zext<?>(v4339)
   t29 = zext<?>(v4347)
   t30 = concat(0x0, ((v4379 == 1) ? 0x1 : 0x0))
   t31 = zext<?>(v4383)
   t32 = concat(0x0, (((~(v4400) & ~(v4404)) == 1) ? 0x1 : 0x0))
   t33 = zext<?>(v4408)
   t34 = zext<?>(v4416)
   t35 = concat(extract<63:16>(v4313), (extract<15:0>(v4313) + zext<?>(v4426)))
   t36 = zext<?>(v4440)
   t37 = (v4449 & v4288)
   t38 = zext<?>(v4458)
   t39 = (v4459 << 0x34)
   t40 = (v4451 | v4467)
   t41 = (v5368 ^ v5364)
   t42 = (v5370 * v5364)
   t43 = (v5381 >> 0x3c)
   t44 = (v5390 >> 0x20)
   t45 = (v5392 >> (zext<64>(extract<7:0>(v5383)) & 0x3f))
   t46 = (v5399 ^ v5377)
   t47 = (v5415 ^ v5413)
   t48 = (v5417 * v5413)
   t49 = (v5428 >> 0x3c)
   t50 = (v5437 >> 0x20)
   t51 = (v5439 >> (zext<64>(extract<7:0>(v5430)) & 0x3f))
   t52 = (v5406 * v5364)
   t53 = (v5446 ^ v5424)
   t54 = (v5457 * v5413)
   t55 = (v5464 ^ v5453)
   t56 = concat(0x0, ((v5573 == 1) ? 0x1 : 0x0))
   t57 = (v5591 ^ v5587)
   t58 = (v5593 * v5587)
   t59 = (v5604 >> 0x3c)
   t60 = (v5613 >> 0x20)
   t61 = (v5615 >> (zext<64>(extract<7:0>(v5606)) & 0x3f))
   t62 = (v5622 ^ v5600)
   t63 = (v5652 * v5587)
   t64 = (v5659 ^ v5453)
   t65 = concat(extract<63:8>(v4332), ((v5678 == 1) ? 0x1 : 0x0))
   t66 = (v5688 ^ v5686)
   t67 = (v5690 * v5686)
   t68 = (v5701 >> 0x3c)
   t69 = (v5710 >> 0x20)
   t70 = (v5712 >> (zext<64>(extract<7:0>(v5703)) & 0x3f))
   t71 = (v5719 ^ v5697)
   t72 = (v5743 * v5686)
   t73 = (v5750 ^ v5453)
   t74 = concat(extract<63:8>(v5728), ((v5769 == 1) ? 0x1 : 0x0))
   t75 = (v5779 ^ v5777)
   t76 = (v5781 * v5777)
   t77 = (v5792 >> 0x3c)
   t78 = (v5801 >> 0x20)
   t79 = (v5803 >> (zext<64>(extract<7:0>(v5794)) & 0x3f))
   t80 = (v5810 ^ v5788)
   t81 = (v5817 * v5777)
   t82 = (v5824 ^ v5453)
   t83 = (v5846 - v5554)
   t84 = (v5896 + v5848)
   t85 = concat(extract<63:8>(v4332), (((v5678 == 1) ? 0x1 : 0x0) & ((v5573 == 1) ? 0x1 : 0x0)))
   t86 = concat(extract<63:8>(v4332), ((((v5678 == 1) ? 0x1 : 0x0) & ((v5573 == 1) ? 0x1 : 0x0)) & ((v5769 == 1) ? 0x1 : 0x0)))
   t87 = zext<?>(v5950)
   t88 = zext<?>(v5955)
   t89 = (v5898 * v5956)
   t90 = (v6004 - v5974)
   t91 = (v6020 + v6012)
   t92 = (v5991 + v5974)
   t93 = -(v6054)
   t94 = (v6067 - v6050)
   t95 = (v6083 + v6075)
   t96 = concat(extract<63:8>(v4332), 0x0)
   t97 = zext<?>(v6423)
   t98 = concat(extract<63:8>(v6424), 0x0)
   t99 = (v6539 - v5974)
  t100 = (v6547 - v6050)
  t101 = (v6555 - v6221)
  t102 = (v6571 + v6563)
  t103 = (v6591 + v6054)
  t104 = (v6599 + v6050)
  t105 = (v6607 + v6221)
  t106 = (v6625 + v6623)
  t107 = (v6688 & 0xffffffffffffff00)
  t108 = (v6701 + v6709)
  t109 = (v6711 - v6749)
  t110 = (v6763 + v6749)
  t111 = (v6719 - v6767)
  t112 = (v6797 - v6783)
  t113 = (v6815 | v5956)
  t114 = (v6824 * v6817)
  t115 = (v6807 + v6826)
  t116 = (v6799 - v6826)
  t117 = (v6775 - v6826)
  t118 = (v6830 + v6856)
  t119 = (v6846 - v6856)
  t120 = (v6912 - v3339)
  t121 = (v6914 + v6922)
  t122 = (v6938 - v6934)
  t123 = (v6924 - v6934)
  t124 = (v6954 - v6948)
  t125 = (v6934 + v3448)
  t126 = (v6970 + v6948)
  t127 = -(v7015)
  t128 = (v7006 * v7017)
  t129 = (v7031 - v7015)
  t130 = (v7033 - v7027)
  t131 = (v7080 | v6817)
  t132 = (v6817 | v7073)
  t133 = (v6962 * v7094)
  t134 = (v6978 + v7112)
  t135 = (v7139 - v7137)
  t136 = (v7025 | v7073)
  t137 = (v7149 * v7141)
  t138 = (v7156 + v7137)
  t139 = (v7027 + v7015)
  t140 = (v7017 - v7027)
  t141 = (v7179 + v7055)
  t142 = (v7181 - v7055)
  t143 = (v6789 * v7230)
  t144 = (v7249 + v3078)
  t145 = (v7230 | v7259)
  t146 = (v7261 * v7251)
  t147 = (v7268 + v3448)
  t148 = concat(0x0, (((v5573 == 1) ? 0x1 : 0x0) & ((v5769 == 1) ? 0x1 : 0x0)))
  t149 = concat(0x0, ((((v5573 == 1) ? 0x1 : 0x0) & ((v5769 == 1) ? 0x1 : 0x0)) & ((v5678 == 1) ? 0x1 : 0x0)))
  t150 = zext<?>(v7376)
  t151 = zext<?>(v7409)
  t152 = zext<?>(v7412)
  t153 = (v7441 | v7413)
  t154 = (v7455 | v7427)
  t155 = (v7469 | v7259)
  t156 = (v7476 * v7304)
  t157 = extract<127:64>((zext<?>(v7476) * 0xa08527b3b6bc36c0))
  t158 = (v7487 + v3515)
  t159 = ((v7492 + v3534) + zext<?>(v7502))
  t160 = (v7549 & v7551)
  t161 = (v7553 + v7553)
  t162 = (v7551 + v7568)
  t163 = (v7570 - v7560)
  t164 = (v7572 & v7582)
  t165 = (v7591 >> 0x2a)
  t166 = (v7551 >> 0x29)
  t167 = zext<?>(v7607)
  t168 = zext<?>(v7623)
  t169 = (v7574 & v7582)
  t170 = zext<?>(v7647)
  t171 = zext<?>(v7656)
  t172 = (v7657 << 0x2a)
  t173 = (v7665 | v7632)
  t174 = (v7679 - v7672)
  t175 = (v7695 - v7672)
  t176 = (v7672 + v7691)
  t177 = (v7697 - v7691)
  t178 = (v7681 - v7691)
  t179 = (v7705 + v7731)
  t180 = (v7721 - v7731)
  t181 = (v7743 * v7094)
  t182 = (v7751 + v7735)
  t183 = (v7802 + v7794)
  t184 = (v7804 * v7812)
  t185 = (v7818 + v7814)
  t186 = (v7836 - v7828)
  t187 = (v7846 + v7828)
  t188 = (v7848 + v7858)
  t189 = (v7994 * v7812)
  t190 = (v7984 - v8002)
  t191 = (v8014 + v8006)
  t192 = (v8006 - v8024)
  t193 = (v8038 + v8036)
  t194 = (v8068 + v8002)
  t195 = (v8076 + v8024)
  t196 = (v8084 + v8048)
  t197 = (v8100 + v8092)
  t198 = (v8102 + v6648)
  t199 = zext<?>(v8198)
  t200 = extract<63:56>(v2048)
  t201 = extract<55:48>(v2048)
  t202 = extract<47:40>(v2048)
  t203 = extract<39:32>(v2048)
  t204 = extract<31:24>(v2048)
  t205 = extract<23:16>(v2048)
  t206 = extract<15:8>(v2048)
  t207 = extract<63:56>(v2050)
  t208 = extract<55:48>(v2050)
  t209 = extract<47:40>(v2050)
  t210 = extract<39:32>(v2050)
  t211 = extract<31:24>(v2050)
  t212 = extract<23:16>(v2050)
  t213 = extract<15:8>(v2050)
  t214 = extract<63:56>(v2054)
  t215 = extract<55:48>(v2054)
  t216 = extract<47:40>(v2054)
  t217 = extract<39:32>(v2054)
  t218 = extract<31:24>(v2054)
  t219 = extract<23:16>(v2054)
  t220 = extract<15:8>(v2054)
  t221 = extract<63:56>(v2058)
  t222 = extract<55:48>(v2058)
  t223 = extract<47:40>(v2058)
  t224 = extract<39:32>(v2058)
  t225 = extract<31:24>(v2058)
  t226 = extract<23:16>(v2058)
  t227 = extract<15:8>(v2058)
  t228 = extract<63:56>(v2056)
  t229 = extract<55:48>(v2056)
  t230 = extract<47:40>(v2056)
  t231 = extract<39:32>(v2056)
  t232 = extract<31:24>(v2056)
  t233 = extract<23:16>(v2056)
  t234 = extract<15:8>(v2056)
  t235 = extract<63:56>(v2051)
  t236 = extract<55:48>(v2051)
  t237 = extract<47:40>(v2051)
  t238 = extract<39:32>(v2051)
  t239 = extract<31:24>(v2051)
  t240 = extract<23:16>(v2051)
  t241 = extract<15:8>(v2051)
  t242 = extract<63:56>(v2053)
  t243 = extract<55:48>(v2053)
  t244 = extract<47:40>(v2053)
  t245 = extract<39:32>(v2053)
  t246 = extract<31:24>(v2053)
  t247 = extract<23:16>(v2053)
  t248 = extract<15:8>(v2053)
  t249 = extract<63:56>(v2055)
  t250 = extract<55:48>(v2055)
  t251 = extract<47:40>(v2055)
  t252 = extract<39:32>(v2055)
  t253 = extract<31:24>(v2055)
  t254 = extract<23:16>(v2055)
  t255 = extract<15:8>(v2055)
  t256 = extract<63:56>(v2057)
  t257 = extract<55:48>(v2057)
  t258 = extract<47:40>(v2057)
  t259 = extract<39:32>(v2057)
  t260 = extract<31:24>(v2057)
  t261 = extract<23:16>(v2057)
  t262 = extract<15:8>(v2057)
  t263 = extract<63:56>(v2403)
  t264 = extract<55:48>(v2403)
  t265 = extract<47:40>(v2403)
  t266 = extract<39:32>(v2403)
  t267 = extract<31:24>(v2403)
  t268 = extract<23:16>(v2403)
  t269 = extract<15:8>(v2403)
  t270 = extract<63:56>(v2059)
  t271 = extract<55:48>(v2059)
  t272 = extract<47:40>(v2059)
  t273 = extract<39:32>(v2059)
  t274 = extract<31:24>(v2059)
  t275 = extract<23:16>(v2059)
  t276 = extract<15:8>(v2059)
  t277 = extract<63:56>(v2049)
  t278 = extract<55:48>(v2049)
  t279 = extract<47:40>(v2049)
  t280 = extract<39:32>(v2049)
  t281 = extract<31:24>(v2049)
  t282 = extract<23:16>(v2049)
  t283 = extract<15:8>(v2049)
  t284 = extract<63:56>(v2974)
  t285 = extract<55:48>(v2974)
  t286 = extract<47:40>(v2974)
  t287 = extract<39:32>(v2974)
  t288 = extract<31:24>(v2974)
  t289 = extract<23:16>(v2974)
  t290 = extract<15:8>(v2974)
  t291 = extract<63:56>(v2987)
  t292 = extract<55:48>(v2987)
  t293 = extract<47:40>(v2987)
  t294 = extract<39:32>(v2987)
  t295 = extract<31:24>(v2987)
  t296 = extract<23:16>(v2987)
  t297 = extract<15:8>(v2987)
  t298 = extract<63:56>(v3000)
  t299 = extract<55:48>(v3000)
  t300 = extract<47:40>(v3000)
  t301 = extract<39:32>(v3000)
  t302 = extract<31:24>(v3000)
  t303 = extract<23:16>(v3000)
  t304 = extract<15:8>(v3000)
  t305 = extract<63:56>(v3013)
  t306 = extract<55:48>(v3013)
  t307 = extract<47:40>(v3013)
  t308 = extract<39:32>(v3013)
  t309 = extract<31:24>(v3013)
  t310 = extract<23:16>(v3013)
  t311 = extract<15:8>(v3013)
  t312 = extract<63:56>(v3039)
  t313 = extract<55:48>(v3039)
  t314 = extract<47:40>(v3039)
  t315 = extract<39:32>(v3039)
  t316 = extract<31:24>(v3039)
  t317 = extract<23:16>(v3039)
  t318 = extract<15:8>(v3039)
  t319 = extract<63:56>(v3052)
  t320 = extract<55:48>(v3052)
  t321 = extract<47:40>(v3052)
  t322 = extract<39:32>(v3052)
  t323 = extract<31:24>(v3052)
  t324 = extract<23:16>(v3052)
  t325 = extract<15:8>(v3052)
  t326 = extract<63:56>(v3065)
  t327 = extract<55:48>(v3065)
  t328 = extract<47:40>(v3065)
  t329 = extract<39:32>(v3065)
  t330 = extract<31:24>(v3065)
  t331 = extract<23:16>(v3065)
  t332 = extract<15:8>(v3065)
  t333 = extract<63:56>(v3078)
  t334 = extract<55:48>(v3078)
  t335 = extract<47:40>(v3078)
  t336 = extract<39:32>(v3078)
  t337 = extract<31:24>(v3078)
  t338 = extract<23:16>(v3078)
  t339 = extract<15:8>(v3078)
  t340 = extract<63:56>(v3117)
  t341 = extract<55:48>(v3117)
  t342 = extract<47:40>(v3117)
  t343 = extract<39:32>(v3117)
  t344 = extract<31:24>(v3117)
  t345 = extract<23:16>(v3117)
  t346 = extract<15:8>(v3117)
  t347 = extract<31:0>(v4099)
  t348 = (v4101 & 0x3ffffff)
  t349 = (v4114 & 0x1a8a6c0)
  t350 = (v4117 + v4117)
  t351 = (0x1a8a6c0 + extract<31:0>(v4099))
  t352 = (v4134 & 0x3ffffff)
  t353 = -(v4125)
  t354 = (v4151 + extract<31:0>(v4099))
  t355 = (v4160 + 0x1a8a6c0)
  t356 = (v4169 & 0x3ffffff)
  t357 = extract<31:0>(v4188)
  t358 = (v4195 & 0x3ffffff)
  t359 = (extract<31:0>(v4210) & 0x2446c7c)
  t360 = (v4178 - v4143)
  t361 = (v4143 - v4104)
  t362 = ((extract<31:0>(v4188) + 0x122363e) + zext<?>(v4244))
  t363 = (v4250 - v4217)
  t364 = (v4261 - extract<31:0>(v4240))
  t365 = (v4270 & 0x3ffffff)
  t366 = (v4250 & 0x3ffffff)
  t367 = (extract<31:0>(v4324) & 0x6ec)
  t368 = (v4217 | extract<31:0>(v4240))
  t369 = -(v4339)
  t370 = (v4347 & 0x3ffffff)
  t371 = (extract<31:0>(v4381) & extract<31:0>(v4240))
  t372 = (v4295 - v4303)
  t373 = (extract<31:0>(v4406) | v4383)
  t374 = (v4408 | v4331)
  t375 = (v4303 - v4198)
  t376 = (extract<31:0>(v4432) - v4416)
  t377 = (v4440 + 0xb76)
  t378 = extract<63:56>(v4474)
  t379 = extract<55:48>(v4474)
  t380 = extract<47:40>(v4474)
  t381 = extract<39:32>(v4474)
  t382 = extract<31:24>(v4474)
  t383 = extract<23:16>(v4474)
  t384 = extract<15:8>(v4474)
  t385 = (v5558 - v5565)
  t386 = ((v5573 == 1) ? 0x1 : 0x0)
  t387 = (v5663 - v5670)
  t388 = ((v5678 == 1) ? 0x1 : 0x0)
  t389 = extract<63:56>(v5728)
  t390 = extract<55:48>(v5728)
  t391 = extract<47:40>(v5728)
  t392 = extract<39:32>(v5728)
  t393 = extract<31:24>(v5728)
  t394 = extract<23:16>(v5728)
  t395 = extract<15:8>(v5728)
  t396 = (v5754 - v5761)
  t397 = extract<63:56>(v5828)
  t398 = extract<55:48>(v5828)
  t399 = extract<47:40>(v5828)
  t400 = extract<39:32>(v5828)
  t401 = extract<31:24>(v5828)
  t402 = extract<23:16>(v5828)
  t403 = extract<15:8>(v5828)
  t404 = ((((v5678 == 1) ? 0x1 : 0x0) & ((v5573 == 1) ? 0x1 : 0x0)) & ((v5769 == 1) ? 0x1 : 0x0))
  t405 = zext<?>(v5949)
  t406 = (v5950 & 0x1)
  t407 = extract<63:56>(v5956)
  t408 = extract<55:48>(v5956)
  t409 = extract<47:40>(v5956)
  t410 = extract<39:32>(v5956)
  t411 = extract<31:24>(v5955)
  t412 = extract<23:16>(v5955)
  t413 = extract<15:8>(v5955)
  t414 = extract<63:56>(v6054)
  t415 = extract<55:48>(v6054)
  t416 = extract<47:40>(v6054)
  t417 = extract<39:32>(v6054)
  t418 = extract<31:24>(v6054)
  t419 = extract<23:16>(v6054)
  t420 = extract<15:8>(v6054)
  t421 = extract<63:56>(v6290)
  t422 = extract<55:48>(v6290)
  t423 = extract<47:40>(v6290)
  t424 = extract<39:32>(v6290)
  t425 = extract<31:24>(v6290)
  t426 = extract<23:16>(v6290)
  t427 = extract<15:8>(v6290)
  t428 = extract<31:0>(v6242)
  t429 = extract<63:56>(v6648)
  t430 = extract<55:48>(v6648)
  t431 = extract<47:40>(v6648)
  t432 = extract<39:32>(v6648)
  t433 = extract<31:24>(v6648)
  t434 = extract<23:16>(v6648)
  t435 = extract<15:8>(v6648)
  t436 = extract<63:56>(v6656)
  t437 = extract<55:48>(v6656)
  t438 = extract<47:40>(v6656)
  t439 = extract<39:32>(v6656)
  t440 = extract<31:24>(v6656)
  t441 = extract<23:16>(v6656)
  t442 = extract<15:8>(v6656)
  t443 = extract<63:56>(v6880)
  t444 = extract<55:48>(v6880)
  t445 = extract<47:40>(v6880)
  t446 = extract<39:32>(v6880)
  t447 = extract<31:24>(v6880)
  t448 = extract<23:16>(v6880)
  t449 = extract<15:8>(v6880)
  t450 = extract<63:56>(v7094)
  t451 = extract<55:48>(v7094)
  t452 = extract<47:40>(v7094)
  t453 = extract<39:32>(v7094)
  t454 = extract<31:24>(v7094)
  t455 = extract<23:16>(v7094)
  t456 = extract<15:8>(v7094)
  t457 = extract<63:56>(v7116)
  t458 = extract<55:48>(v7116)
  t459 = extract<47:40>(v7116)
  t460 = extract<39:32>(v7116)
  t461 = extract<31:24>(v7116)
  t462 = extract<23:16>(v7116)
  t463 = extract<15:8>(v7116)
  t464 = extract<63:56>(v7160)
  t465 = extract<55:48>(v7160)
  t466 = extract<47:40>(v7160)
  t467 = extract<39:32>(v7160)
  t468 = extract<31:24>(v7160)
  t469 = extract<23:16>(v7160)
  t470 = extract<15:8>(v7160)
  t471 = extract<63:56>(v7209)
  t472 = extract<55:48>(v7209)
  t473 = extract<47:40>(v7209)
  t474 = extract<39:32>(v7209)
  t475 = extract<31:24>(v7209)
  t476 = extract<23:16>(v7209)
  t477 = extract<15:8>(v7209)
  t478 = extract<63:56>(v7241)
  t479 = extract<55:48>(v7241)
  t480 = extract<47:40>(v7241)
  t481 = extract<39:32>(v7241)
  t482 = extract<31:24>(v7241)
  t483 = extract<23:16>(v7241)
  t484 = extract<15:8>(v7241)
  t485 = extract<31:0>(v7369)
  t486 = ((((v5573 == 1) ? 0x1 : 0x0) & ((v5769 == 1) ? 0x1 : 0x0)) & ((v5678 == 1) ? 0x1 : 0x0))
  t487 = zext<?>(v7408)
  t488 = (v7409 & 0x1)
  t489 = extract<63:56>(v7272)
  t490 = extract<55:48>(v7272)
  t491 = extract<47:40>(v7272)
  t492 = extract<39:32>(v7272)
  t493 = extract<31:24>(v7272)
  t494 = extract<23:16>(v7272)
  t495 = extract<15:8>(v7272)
  t496 = extract<63:56>(v7508)
  t497 = extract<55:48>(v7508)
  t498 = extract<47:40>(v7508)
  t499 = extract<39:32>(v7508)
  t500 = extract<31:24>(v7508)
  t501 = extract<23:16>(v7508)
  t502 = extract<15:8>(v7508)
  t503 = extract<63:56>(v7500)
  t504 = extract<55:48>(v7500)
  t505 = extract<47:40>(v7500)
  t506 = extract<39:32>(v7500)
  t507 = extract<31:24>(v7500)
  t508 = extract<23:16>(v7500)
  t509 = extract<15:8>(v7500)
  t510 = (extract<31:0>(v7600) & 0x18d05)
  t511 = (v7584 - v7568)
  t512 = (extract<31:0>(v7593) + zext<?>(v7617))
  t513 = (v7584 - v7632)
  t514 = (v7623 - (v7607 + zext<?>(v7641)))
  t515 = (v7647 + 0xc682)
  t516 = extract<63:56>(v7755)
  t517 = extract<55:48>(v7755)
  t518 = extract<47:40>(v7755)
  t519 = extract<39:32>(v7755)
  t520 = extract<31:24>(v7755)
  t521 = extract<23:16>(v7755)
  t522 = extract<15:8>(v7755)
  t523 = extract<63:56>(v7862)
  t524 = extract<55:48>(v7862)
  t525 = extract<47:40>(v7862)
  t526 = extract<39:32>(v7862)
  t527 = extract<31:24>(v7862)
  t528 = extract<23:16>(v7862)
  t529 = extract<15:8>(v7862)
  t530 = concat(v7528, v7529, v7530, v7531, v7532, v7533, v7534, v7535, v7539, v7540, v7541, v7542, v7543, v7544, v7545, v7546)
  t531 = extract<7:0>(v8176)
  t532 = (0x2 * extract<7:0>(v8176))
  t533 = (0x3 * extract<7:0>(v8176))
  t534 = (0x4 * extract<7:0>(v8176))
  t535 = (0x5 * extract<7:0>(v8176))
  t536 = (0x6 * extract<7:0>(v8176))
  t537 = (0x7 * extract<7:0>(v8176))
  t538 = (0x8 * extract<7:0>(v8176))
  t539 = (0x9 * extract<7:0>(v8176))
  t540 = (0xa * extract<7:0>(v8176))
  t541 = (0xb * extract<7:0>(v8176))
  t542 = (0xc * extract<7:0>(v8176))
  t543 = (0xd * extract<7:0>(v8176))
  t544 = (0xe * extract<7:0>(v8176))
  t545 = (0xf * extract<7:0>(v8176))
  t546 = (0x10 * extract<7:0>(v8176))
  t547 = (0x11 * extract<7:0>(v8176))
  t548 = (0x12 * extract<7:0>(v8176))
  t549 = (0x13 * extract<7:0>(v8176))
  t550 = (0x14 * extract<7:0>(v8176))
  t551 = (0x15 * extract<7:0>(v8176))
  t552 = (0x16 * extract<7:0>(v8176))
  t553 = (0x17 * extract<7:0>(v8176))
  t554 = (0x18 * extract<7:0>(v8176))
  t555 = (0x19 * extract<7:0>(v8176))
  t556 = (0x1a * extract<7:0>(v8176))
  t557 = (0x1b * extract<7:0>(v8176))
  t558 = (0x1c * extract<7:0>(v8176))
  t559 = (0x1d * extract<7:0>(v8176))
  t560 = (0x1e * extract<7:0>(v8176))
  t561 = (0x1f * extract<7:0>(v8176))
  t562 = (0x20 * extract<7:0>(v8176))
  t563 = (0x21 * extract<7:0>(v8176))
  t564 = (0x22 * extract<7:0>(v8176))
  t565 = (0x23 * extract<7:0>(v8176))
  t566 = (0x24 * extract<7:0>(v8176))
  t567 = (0x25 * extract<7:0>(v8176))
  t568 = (0x26 * extract<7:0>(v8176))
  t569 = (0x27 * extract<7:0>(v8176))
  t570 = (0x28 * extract<7:0>(v8176))
  t571 = (0x29 * extract<7:0>(v8176))
  t572 = (0x2a * extract<7:0>(v8176))
  t573 = (0x2b * extract<7:0>(v8176))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1401afc87: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1426cd03b: mov rbp, rsp
    rbp = v2770;

    // 0x1426cd045: mov rdx, qword ptr [r12 + 0xa8]
    rdx = v2315;

    // 0x1426cd04d: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x1426cd059: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x1426cd071: mov rsi, rcx
    rsi = v2818;

    // 0x1426cd07b: mov rbx, rcx
    rbx = v2827;

    // 0x1426cd09a: mov r11, rsi
    r11 = v2825;

    // 0x1426cd0c1: mov r13, rdi
    r13 = v2899;

    // 0x1426cd0cb: mov r15, rdi
    r15 = v2903;

    // 0x1426cd0d4: sub r9, r10
    r9 = v2915;

    // 0x1426cd0da: mov rsi, rdx
    rsi = v2792;

    // 0x1426cd0dd: add r8, r10
    r8 = v2931;

    // 0x1426cd0e0: imul r9, r13
    r9 = v2923;

    // 0x1426cd0e7: mov r9, qword ptr [r12]
    r9 = v2710;

    // 0x1426cd0f2: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x1426cd0fe: mov r9, qword ptr [r12 + 0x30]
    r9 = v2050;

    // 0x1426cd10a: mov r9, qword ptr [r12 + 0x50]
    r9 = v2054;

    // 0x1426cd116: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x1426cd125: mov r9, qword ptr [r12 + 0xc0]
    r9 = v2390;

    // 0x1426cd134: mov r9, qword ptr [r12 + 0xe8]
    r9 = v2051;

    // 0x1426cd143: mov rax, qword ptr [r12 + 0xf8]
    rax = v2053;

    // 0x1426cd152: mov r9, qword ptr [r12 + 0x100]
    r9 = v2055;

    // 0x1426cd161: mov r9, qword ptr [r12 + 0x120]
    r9 = v2057;

    // 0x1426cd18e: mov r9, qword ptr [r12 + 0x170]
    r9 = v2049;

    // 0x1426cd1ca: mov rax, r8
    rax = v3138;

    // 0x1426cd1cd: mov r8, rdx
    r8 = v3147;

    // 0x1426cd1ef: mov r8, r9
    r8 = v3134;

    // 0x1426cd213: or r8, r9
    r8 = v3238;

    // 0x1426cd227: add r8, rcx
    r8 = v3268;

    // 0x1426cd22a: sub rdi, rcx
    rdi = v3298;

    // 0x1426cd231: imul rdi, r13
    rdi = v3314;

    // 0x1426cd257: or rcx, r11
    rcx = v3373;

    // 0x1426cd262: imul rdi, rcx
    rdi = v3409;

    // 0x1426cd26c: imul rdx, r13
    rdx = v3423;

    // 0x1426cd2d2: mov r10, rax
    r10 = v3553;

    // 0x1426cd2d5: xor r10, r9
    r10 = v3555;

    // 0x1426cd2dc: mov rcx, r10
    rcx = v3566;

    // 0x1426cd2e3: mov rdi, r10
    rdi = v3566;

    // 0x1426cd2fe: mov r10, rax
    r10 = v3553;

    // 0x1426cd301: xor r10, r9
    r10 = v3606;

    // 0x1426cd308: mov rcx, r10
    rcx = v3617;

    // 0x1426cd30f: mov rdx, r10
    rdx = v3617;

    // 0x1426cd323: mov r8, rdx
    r8 = v3653;

    // 0x1426cd33d: mov r10, rax
    r10 = v3553;

    // 0x1426cd340: mov rdx, rax
    rdx = v3553;

    // 0x1426cd347: xor r10, rdi
    r10 = v3675;

    // 0x1426cd34e: mov rcx, r10
    rcx = v3699;

    // 0x1426cd355: mov r11, r10
    r11 = v3699;

    // 0x1426cd369: mov rbx, r8
    rbx = v3664;

    // 0x1426cd399: or rcx, r9
    rcx = v3668;

    // 0x1426cd3af: mov r10, rdx
    r10 = v3679;

    // 0x1426cd3b2: xor r10, r9
    r10 = v3810;

    // 0x1426cd3b9: mov rcx, r10
    rcx = v3821;

    // 0x1426cd3c0: mov r11, r10
    r11 = v3821;

    // 0x1426cd3f1: mov r10, qword ptr [rbp - 0x20]
    r10 = v2831;

    // 0x1426cd3f9: imul rcx, rax
    rcx = v3898;

    // 0x1426cd3fd: mov rdx, rax
    rdx = v3889;

    // 0x1426cd41f: mov r11, qword ptr [rbp - 0x18]
    r11 = v2939;

    // 0x1426cd431: imul rdi, rcx
    rdi = v3944;

    // 0x1426cd45a: mov r8, r10
    r8 = v3896;

    // 0x1426cd460: imul r9, rdx
    r9 = v4023;

    // 0x1426cd46b: imul rdi, rcx
    rdi = v4050;

    // 0x1426cd481: mov r10, qword ptr [rbp - 0xa8]
    r10 = v3013;

    // 0x1426cd488: mov r11d, r10d
    r11 = t1;

    // 0x1426cd48b: and r11d, ebx
    r11 = t2;

    // 0x1426cd494: mov ecx, r10d
    rcx = t3;

    // 0x1426cd497: and ecx, r15d
    rcx = t4;

    // 0x1426cd49a: add ecx, ecx
    rcx = t5;

    // 0x1426cd49c: add r15d, r10d
    r15 = t6;

    // 0x1426cd49f: and r15d, ebx
    r15 = t7;

    // 0x1426cd4a2: neg ecx
    rcx = t8;

    // 0x1426cd4a4: add ecx, r10d
    rcx = t9;

    // 0x1426cd4a7: add ecx, 0x1a8a6c0
    rcx = t10;

    // 0x1426cd4ad: and ecx, ebx
    rcx = t11;

    // 0x1426cd4af: mov rsi, r10
    rsi = v4099;

    // 0x1426cd4b2: shr rsi, 0x1a
    rsi = t12;

    // 0x1426cd4b6: mov edi, esi
    rdi = t13;

    // 0x1426cd4b8: and edi, ebx
    rdi = t14;

    // 0x1426cd4ba: mov r9, r10
    r9 = v4099;

    // 0x1426cd4bd: mov rax, r10
    rax = v4099;

    // 0x1426cd4c0: shr r9, 0x19
    r9 = t15;

    // 0x1426cd4c4: and r9d, 0x2446c7c
    r9 = t16;

    // 0x1426cd4d1: seta r10b
    r10 = t17;

    // 0x1426cd4d8: adc esi, 0x122363e
    rsi = t18;

    // 0x1426cd4de: mov r11d, esi
    r11 = t18;

    // 0x1426cd4e1: sub r11d, r9d
    r11 = t19;

    // 0x1426cd4e4: sub r11d, r10d
    r11 = t20;

    // 0x1426cd4e7: mov r15d, r11d
    r15 = t20;

    // 0x1426cd4ea: shl r11, 0x1a
    r11 = t21;

    // 0x1426cd4ee: or rcx, r11
    rcx = t22;

    // 0x1426cd4f1: and r15d, ebx
    r15 = t23;

    // 0x1426cd4f4: and esi, ebx
    rsi = t24;

    // 0x1426cd4f6: mov r11, rax
    r11 = v4208;

    // 0x1426cd4f9: shr r11, 0x34
    r11 = t25;

    // 0x1426cd4fd: mov rbx, rax
    rbx = v4208;

    // 0x1426cd500: mov r13, rax
    r13 = v4208;

    // 0x1426cd503: shr rbx, 0x33
    rbx = t26;

    // 0x1426cd507: and ebx, 0x6ec
    rbx = t27;

    // 0x1426cd50d: or r9d, r10d
    r9 = t28;

    // 0x1426cd510: neg r9d
    r9 = t29;

    // 0x1426cd524: sete r12b
    r12 = t30;

    // 0x1426cd528: and r12d, r10d
    r12 = t31;

    // 0x1426cd531: seta r9b
    r9 = t32;

    // 0x1426cd535: or r9d, r12d
    r9 = t33;

    // 0x1426cd538: or r9d, ebx
    r9 = t34;

    // 0x1426cd53d: adc r11w, 0
    r11 = t35;

    // 0x1426cd542: sub r11d, r9d
    r11 = t36;

    // 0x1426cd54f: and rax, rcx
    rax = t37;

    // 0x1426cd552: add r11d, 0xb76
    r11 = t38;

    // 0x1426cd559: shl r11, 0x34
    r11 = t39;

    // 0x1426cd55d: or rax, r11
    rax = t40;

    // 0x1426cd574: mov rdi, r8
    rdi = v4025;

    // 0x1426cd577: mov rsi, r8
    rsi = v4025;

    // 0x1426cd59a: mov r9, rdi
    r9 = v4532;

    // 0x1426cd5aa: imul rax, qword ptr [rbp - 0x40]
    rax = v4515;

    // 0x1426cd5b2: imul rdi, rdx
    rdi = v4544;

    // 0x1426cd5c9: mov r8, qword ptr [rbp - 0x30]
    r8 = v2901;

    // 0x1426cd5e1: sub rdx, rcx
    rdx = v4609;

    // 0x1426cd5f5: add rax, rcx
    rax = v4635;

    // 0x1426cd5f8: mov r15, qword ptr [rbp - 0x88]
    r15 = v3923;

    // 0x1426cd5ff: imul rsi, r15
    rsi = v4627;

    // 0x1426cd624: mov r10, r14
    r10 = v2807;

    // 0x1426cd637: mov rdi, qword ptr [rbp - 0x10]
    rdi = v2794;

    // 0x1426cd63b: mov rcx, rdi
    rcx = v4714;

    // 0x1426cd64c: mov rax, rcx
    rax = v4718;

    // 0x1426cd652: mov rsi, rax
    rsi = v4729;

    // 0x1426cd677: imul r11, r8
    r11 = v4706;

    // 0x1426cd67b: add rax, rsi
    rax = v4734;

    // 0x1426cd68d: add r8, r8
    r8 = v4786;

    // 0x1426cd69a: lea rcx, [rax + rsi]
    rcx = v4801;

    // 0x1426cd69e: mov rdi, rcx
    rdi = v4803;

    // 0x1426cd6a1: sub rcx, r8
    rcx = v4803;

    // 0x1426cd6a4: mov r8, rax
    r8 = v4768;

    // 0x1426cd6f3: mov rcx, rdx
    rcx = v4915;

    // 0x1426cd713: mov r11, rcx
    r11 = v4971;

    // 0x1426cd716: imul rax, r15
    rax = v4961;

    // 0x1426cd724: mov r9, qword ptr [rbp - 0x90]
    r9 = v3134;

    // 0x1426cd72b: mov rdi, r9
    rdi = v4987;

    // 0x1426cd72e: xor rdi, rdx
    rdi = v4985;

    // 0x1426cd735: mov rcx, rdi
    rcx = v4998;

    // 0x1426cd73c: mov rsi, rdi
    rsi = v4998;

    // 0x1426cd761: mov rdi, r9
    rdi = v4987;

    // 0x1426cd764: xor rdi, rdx
    rdi = v5057;

    // 0x1426cd76b: mov rcx, rdi
    rcx = v5068;

    // 0x1426cd772: mov rax, rdi
    rax = v5068;

    // 0x1426cd79d: mov rdi, r9
    rdi = v4987;

    // 0x1426cd7a0: mov r11, r9
    r11 = v4987;

    // 0x1426cd7a3: xor rdi, rsi
    rdi = v5124;

    // 0x1426cd7aa: mov rcx, rdi
    rcx = v5137;

    // 0x1426cd7b1: mov r9, rdi
    r9 = v5137;

    // 0x1426cd818: add r15, r8
    r15 = v5246;

    // 0x1426cd82e: mov rdi, r11
    rdi = v5128;

    // 0x1426cd831: xor rdi, rdx
    rdi = v5272;

    // 0x1426cd838: mov rcx, rdi
    rcx = v5283;

    // 0x1426cd83f: mov r9, rdi
    r9 = v5283;

    // 0x1426cd86a: mov r14, rax
    r14 = v5344;

    // 0x1426cd87b: mov r9, r13
    r9 = v4322;

    // 0x1426cd87e: mov rsi, r13
    rsi = v4322;

    // 0x1426cd881: xor rsi, rdx
    rsi = t41;

    // 0x1426cd884: imul rsi, rdx
    rsi = t42;

    // 0x1426cd888: mov rcx, rsi
    rcx = v5377;

    // 0x1426cd88b: shr rcx, 0x3c
    rcx = t43;

    // 0x1426cd88f: mov rax, rsi
    rax = v5377;

    // 0x1426cd892: shr rax, 0x20
    rax = t44;

    // 0x1426cd896: shr rax, cl
    rax = t45;

    // 0x1426cd899: xor rax, rsi
    rax = t46;

    // 0x1426cd8a6: mov rdi, r13
    rdi = v4322;

    // 0x1426cd8a9: xor rdi, rsi
    rdi = t47;

    // 0x1426cd8ac: imul rdi, rsi
    rdi = t48;

    // 0x1426cd8b0: mov rcx, rdi
    rcx = v5424;

    // 0x1426cd8b3: shr rcx, 0x3c
    rcx = t49;

    // 0x1426cd8b7: mov r11, rdi
    r11 = v5424;

    // 0x1426cd8ba: shr r11, 0x20
    r11 = t50;

    // 0x1426cd8be: shr r11, cl
    r11 = t51;

    // 0x1426cd8c1: imul rax, rdx
    rax = t52;

    // 0x1426cd8c5: xor r11, rdi
    r11 = t53;

    // 0x1426cd8c8: imul r11, rsi
    r11 = t54;

    // 0x1426cd8cc: mov rcx, r14
    rcx = v5351;

    // 0x1426cd8cf: or rcx, qword ptr [rbp - 0x98]
    rcx = v2866;

    // 0x1426cd8e8: mov rcx, qword ptr [rbp - 0x30]
    rcx = v2901;

    // 0x1426cd8f3: sub r8, r15
    r8 = v5242;

    // 0x1426cd900: add r13, r8
    r13 = v5531;

    // 0x1426cd90a: imul r13, rcx
    r13 = v5533;

    // 0x1426cd90e: xor r11, rax
    r11 = t55;

    // 0x1426cd931: sete r15b
    r15 = t56;

    // 0x1426cd943: mov r11, r9
    r11 = v5366;

    // 0x1426cd946: mov rsi, r9
    rsi = v5366;

    // 0x1426cd949: xor rsi, rdx
    rsi = t57;

    // 0x1426cd94c: imul rsi, rdx
    rsi = t58;

    // 0x1426cd950: mov rcx, rsi
    rcx = v5600;

    // 0x1426cd953: shr rcx, 0x3c
    rcx = t59;

    // 0x1426cd957: mov rdi, rsi
    rdi = v5600;

    // 0x1426cd95a: shr rdi, 0x20
    rdi = t60;

    // 0x1426cd95e: shr rdi, cl
    rdi = t61;

    // 0x1426cd961: mov rcx, qword ptr [rbp - 0x78]
    rcx = v3431;

    // 0x1426cd965: mov r9, qword ptr [rbp - 0x68]
    r9 = v3467;

    // 0x1426cd96e: xor rdi, rsi
    rdi = t62;

    // 0x1426cd971: imul rdi, rdx
    rdi = t63;

    // 0x1426cd975: xor rdi, rax
    rdi = t64;

    // 0x1426cd985: sete bl
    rbx = t65;

    // 0x1426cd995: mov rsi, r11
    rsi = v5589;

    // 0x1426cd998: xor rsi, rdx
    rsi = t66;

    // 0x1426cd99b: imul rsi, rdx
    rsi = t67;

    // 0x1426cd99f: mov rcx, rsi
    rcx = v5697;

    // 0x1426cd9a2: shr rcx, 0x3c
    rcx = t68;

    // 0x1426cd9a6: mov rdi, rsi
    rdi = v5697;

    // 0x1426cd9a9: shr rdi, 0x20
    rdi = t69;

    // 0x1426cd9ad: shr rdi, cl
    rdi = t70;

    // 0x1426cd9ba: mov r9, qword ptr [rbp - 0xd8]
    r9 = v3078;

    // 0x1426cd9c1: mov r10, qword ptr [rbp - 0x50]
    r10 = v3985;

    // 0x1426cd9c9: xor rdi, rsi
    rdi = t71;

    // 0x1426cd9cc: imul rdi, rdx
    rdi = t72;

    // 0x1426cd9d0: xor rdi, rax
    rdi = t73;

    // 0x1426cd9e0: sete r9b
    r9 = t74;

    // 0x1426cd9f2: mov rsi, r11
    rsi = v5589;

    // 0x1426cd9f5: xor rsi, rdx
    rsi = t75;

    // 0x1426cd9f8: imul rsi, rdx
    rsi = t76;

    // 0x1426cd9fc: mov rcx, rsi
    rcx = v5788;

    // 0x1426cd9ff: shr rcx, 0x3c
    rcx = t77;

    // 0x1426cda03: mov rdi, rsi
    rdi = v5788;

    // 0x1426cda06: shr rdi, 0x20
    rdi = t78;

    // 0x1426cda0a: shr rdi, cl
    rdi = t79;

    // 0x1426cda0d: xor rdi, rsi
    rdi = t80;

    // 0x1426cda10: imul rdi, rdx
    rdi = t81;

    // 0x1426cda14: xor rdi, rax
    rdi = t82;

    // 0x1426cda1b: lea rax, [r8 + rdi]
    rax = v5828;

    // 0x1426cda1f: sub rax, r13
    rax = t83;

    // 0x1426cda2c: mov rsi, qword ptr [rbp - 0x60]
    rsi = v3553;

    // 0x1426cda30: xor rsi, rdx
    rsi = v5856;

    // 0x1426cda37: mov rcx, rsi
    rcx = v5867;

    // 0x1426cda3e: mov rdi, rsi
    rdi = v5867;

    // 0x1426cda52: add r14, rax
    r14 = t84;

    // 0x1426cda64: and bl, r15b
    rbx = t85;

    // 0x1426cda67: and bl, r9b
    rbx = t86;

    // 0x1426cda6a: movzx eax, bl
    rax = t87;

    // 0x1426cda6d: mov rcx, qword ptr [rbp - 0x30]
    rcx = v2901;

    // 0x1426cda71: and eax, ecx
    rax = t88;

    // 0x1426cda77: imul r14, rax
    r14 = t89;

    // 0x1426cda82: lea rax, [r8 + rdi]
    rax = v5917;

    // 0x1426cda86: mov rdx, r13
    rdx = v5554;

    // 0x1426cda93: sub rax, r14
    rax = t90;

    // 0x1426cdaa0: add r13, rax
    r13 = t91;

    // 0x1426cdaa3: mov rax, qword ptr [rbp - 0x38]
    rax = v3904;

    // 0x1426cdaad: imul r13, rax
    r13 = v6022;

    // 0x1426cdab1: lea rcx, [rdx + r14]
    rcx = t92;

    // 0x1426cdabc: sub r8, rcx
    r8 = t93;

    // 0x1426cdabf: sub r8, r13
    r8 = t94;

    // 0x1426cdacc: add r12, r8
    r12 = t95;

    // 0x1426cdad9: mov r8, qword ptr [rbp - 0x10]
    r8 = v2794;

    // 0x1426cdadd: mov rax, r8
    rax = v6095;

    // 0x1426cdae0: xor rax, r9
    rax = v6093;

    // 0x1426cdae7: mov rcx, rax
    rcx = v6106;

    // 0x1426cdaee: mov rdx, rax
    rdx = v6106;

    // 0x1426cdb05: mov rax, r8
    rax = v6095;

    // 0x1426cdb08: xor rax, rdi
    rax = v6142;

    // 0x1426cdb0f: mov rcx, rax
    rcx = v6153;

    // 0x1426cdb16: mov rsi, rax
    rsi = v6153;

    // 0x1426cdb2b: mov rax, qword ptr [rbp - 0x80]
    rax = v4694;

    // 0x1426cdb2f: mov r9, qword ptr [rbp - 0x88]
    r9 = v3923;

    // 0x1426cdb43: imul r12, rax
    r12 = v6085;

    // 0x1426cdb57: sete bl
    rbx = t96;

    // 0x1426cdb67: mov rdx, r8
    rdx = v6095;

    // 0x1426cdb6a: xor rdx, rax
    rdx = v6248;

    // 0x1426cdb71: mov rcx, rdx
    rcx = v6259;

    // 0x1426cdb78: mov rdi, rdx
    rdi = v6259;

    // 0x1426cdb8c: mov r11, qword ptr [rbp - 0xb8]
    r11 = v4474;

    // 0x1426cdb93: mov r15, qword ptr [rbp - 0x70]
    r15 = v4078;

    // 0x1426cdbb7: mov rax, rcx
    rax = v6340;

    // 0x1426cdbc8: mov rdx, r8
    rdx = v6095;

    // 0x1426cdbcb: xor rdx, r10
    rdx = v6355;

    // 0x1426cdbd2: mov rcx, rdx
    rcx = v6366;

    // 0x1426cdbd9: mov rdi, rdx
    rdi = v6366;

    // 0x1426cdbed: mov r11, qword ptr [rbp - 0x58]
    r11 = v4657;

    // 0x1426cdbf1: mov r15, qword ptr [rbp - 0x128]
    r15 = v5027;

    // 0x1426cdc03: mov edx, ebx
    rdx = t97;

    // 0x1426cdc05: and dl, al
    rdx = t98;

    // 0x1426cdc07: and dl, r9b
    rdx = t98;

    // 0x1426cdc2e: xor r8, rax
    r8 = v6475;

    // 0x1426cdc35: mov rcx, r8
    rcx = v6484;

    // 0x1426cdc3c: mov r9, r8
    r9 = v6484;

    // 0x1426cdc50: add r9, qword ptr [rbp - 0xf0]
    r9 = v6524;

    // 0x1426cdc5e: sub r9, r14
    r9 = t99;

    // 0x1426cdc61: sub r9, r13
    r9 = t100;

    // 0x1426cdc64: sub r9, r12
    r9 = t101;

    // 0x1426cdc71: add rsi, r9
    rsi = t102;

    // 0x1426cdc74: mov rax, qword ptr [rbp - 0x120]
    rax = v5225;

    // 0x1426cdc7b: add rax, qword ptr [rbp - 0xe0]
    rax = v2961;

    // 0x1426cdc82: add rax, qword ptr [rbp - 0x118]
    rax = v6583;

    // 0x1426cdc89: add rax, qword ptr [rbp - 0x100]
    rax = t103;

    // 0x1426cdc90: add rax, r13
    rax = t104;

    // 0x1426cdc93: add rax, r12
    rax = t105;

    // 0x1426cdc96: mov rcx, rax
    rcx = v6615;

    // 0x1426cdca3: add rax, rcx
    rax = t106;

    // 0x1426cdcaf: add rax, rsi
    rax = v6627;

    // 0x1426cdcb2: mov r10, rax
    r10 = v6648;

    // 0x1426cdcb9: mov r14, qword ptr [rbp - 0x80]
    r14 = v4694;

    // 0x1426cdcc6: mov rax, qword ptr [rbp - 0x148]
    rax = v2974;

    // 0x1426cdccd: mov rdx, rax
    rdx = v6688;

    // 0x1426cdcd0: and rax, 0xffffffffffffff00
    rax = t107;

    // 0x1426cdcd6: mov rdi, qword ptr [rbp - 0x90]
    rdi = v3134;

    // 0x1426cdcdd: sub rax, rdi
    rax = v6692;

    // 0x1426cdce3: add rax, rsi
    rax = t108;

    // 0x1426cdce6: sub rdx, rdi
    rdx = v6690;

    // 0x1426cdce9: mov r13, qword ptr [rbp - 0x40]
    r13 = v3391;

    // 0x1426cdced: or r13, qword ptr [rbp - 0x28]
    r13 = v6727;

    // 0x1426cdcf1: mov rsi, r13
    rsi = v6729;

    // 0x1426cdcf8: imul rsi, rdx
    rsi = v6719;

    // 0x1426cdcfc: sub rax, rsi
    rax = t109;

    // 0x1426cdcff: mov rbx, qword ptr [rbp - 0x20]
    rbx = v5541;

    // 0x1426cdd03: imul rax, rbx
    rax = v6753;

    // 0x1426cdd07: add rax, rsi
    rax = t110;

    // 0x1426cdd0a: sub rdx, rax
    rdx = t111;

    // 0x1426cdd0d: mov r8, rax
    r8 = v6767;

    // 0x1426cdd10: mov r11, qword ptr [rbp - 0x150]
    r11 = v3052;

    // 0x1426cdd17: mov rax, rdi
    rax = v6699;

    // 0x1426cdd1a: sub r11, rdi
    r11 = v6785;

    // 0x1426cdd1d: mov rdi, r11
    rdi = v6789;

    // 0x1426cdd20: sub rdi, r8
    rdi = t112;

    // 0x1426cdd23: add r8, rax
    r8 = v6783;

    // 0x1426cdd26: mov rsi, qword ptr [rbp - 0x38]
    rsi = v6032;

    // 0x1426cdd2a: or rsi, qword ptr [rbp - 0x18]
    rsi = t113;

    // 0x1426cdd2e: mov r9, rdx
    r9 = v6775;

    // 0x1426cdd31: imul r9, rsi
    r9 = t114;

    // 0x1426cdd35: add r8, r9
    r8 = t115;

    // 0x1426cdd38: sub rdi, r9
    rdi = t116;

    // 0x1426cdd3b: sub rdx, r9
    rdx = t117;

    // 0x1426cdd3e: mov r15, qword ptr [rbp - 0x108]
    r15 = v6208;

    // 0x1426cdd45: imul rdi, r15
    rdi = v6838;

    // 0x1426cdd49: add r8, rdi
    r8 = t118;

    // 0x1426cdd4c: sub rdx, rdi
    rdx = t119;

    // 0x1426cdd53: add rdx, r8
    rdx = v6860;

    // 0x1426cdd56: mov rax, qword ptr [rbp - 0xb0]
    rax = v2673;

    // 0x1426cdd64: mov rax, qword ptr [rbp - 0x160]
    rax = v2987;

    // 0x1426cdd6b: sub rax, qword ptr [rbp - 0x140]
    rax = t120;

    // 0x1426cdd7c: add rax, rdx
    rax = t121;

    // 0x1426cdd7f: mov rdx, r13
    rdx = v6729;

    // 0x1426cdd82: imul rdx, rax
    rdx = v6924;

    // 0x1426cdd86: mov rdi, qword ptr [rbp - 0x158]
    rdi = v3189;

    // 0x1426cdd8d: sub rdi, rdx
    rdi = t122;

    // 0x1426cdd90: imul rdi, rbx
    rdi = v6940;

    // 0x1426cdd94: mov r9, rbx
    r9 = v6761;

    // 0x1426cdd97: sub rax, rdx
    rax = t123;

    // 0x1426cdd9a: sub rax, rdi
    rax = t124;

    // 0x1426cdd9d: add rdx, qword ptr [rbp - 0xc0]
    rdx = t125;

    // 0x1426cdda4: add rdx, rdi
    rdx = t126;

    // 0x1426cddb5: or rbx, rsi
    rbx = v6817;

    // 0x1426cddb8: mov r10, qword ptr [rbp - 0x10]
    r10 = v2794;

    // 0x1426cddbc: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v4474;

    // 0x1426cddc3: sub r10, rdi
    r10 = t127;

    // 0x1426cddc6: mov r14, rbx
    r14 = v7006;

    // 0x1426cddc9: imul rbx, r10
    rbx = t128;

    // 0x1426cddcd: mov r12, qword ptr [rbp - 0x110]
    r12 = v4915;

    // 0x1426cddd4: sub r12, rdi
    r12 = t129;

    // 0x1426cddd7: sub r12, rbx
    r12 = t130;

    // 0x1426cddda: mov r13, r15
    r13 = v6854;

    // 0x1426cdddd: imul r12, r15
    r12 = v7041;

    // 0x1426cdde1: mov r15, r12
    r15 = v7051;

    // 0x1426cdde4: mov r8, r9
    r8 = v6952;

    // 0x1426cdde7: or r8, qword ptr [rbp - 0x98]
    r8 = v7057;

    // 0x1426cddf1: or r13, rcx
    r13 = v7049;

    // 0x1426cddf4: or r8, rcx
    r8 = v7066;

    // 0x1426cddf7: or r8, rsi
    r8 = t131;

    // 0x1426cddfa: or rsi, r13
    rsi = t132;

    // 0x1426cde01: imul rax, rsi
    rax = t133;

    // 0x1426cde05: add rdx, rax
    rdx = t134;

    // 0x1426cde08: mov r12, qword ptr [rbp - 0xb0]
    r12 = v2673;

    // 0x1426cde14: mov rdx, qword ptr [rbp - 0x188]
    rdx = v3000;

    // 0x1426cde1b: mov rax, qword ptr [rbp - 0x180]
    rax = v3039;

    // 0x1426cde22: sub rax, rdx
    rax = t135;

    // 0x1426cde25: or r14, r13
    r14 = t136;

    // 0x1426cde28: imul r14, rax
    r14 = t137;

    // 0x1426cde2c: add r14, rdx
    r14 = t138;

    // 0x1426cde37: lea rdx, [rbx + rdi]
    rdx = t139;

    // 0x1426cde3b: sub r10, rbx
    r10 = t140;

    // 0x1426cde3e: add rdx, r15
    rdx = t141;

    // 0x1426cde41: sub r10, r15
    r10 = t142;

    // 0x1426cde48: add r10, rdx
    r10 = v7189;

    // 0x1426cde53: mov r9, qword ptr [rbp - 0x28]
    r9 = v5344;

    // 0x1426cde57: or r8, r9
    r8 = v7087;

    // 0x1426cde5a: imul r11, r8
    r11 = t143;

    // 0x1426cde5e: add r11, qword ptr [rbp - 0x90]
    r11 = v7237;

    // 0x1426cde65: mov rax, qword ptr [rbp - 0x178]
    rax = v3159;

    // 0x1426cde6c: add rax, qword ptr [rbp - 0xd8]
    rax = t144;

    // 0x1426cde73: mov rsi, qword ptr [rbp - 0x170]
    rsi = v3373;

    // 0x1426cde7a: or r8, rsi
    r8 = t145;

    // 0x1426cde7d: imul r8, rax
    r8 = t146;

    // 0x1426cde81: add r8, qword ptr [rbp - 0xc0]
    r8 = t147;

    // 0x1426cde88: mov rdi, qword ptr [rbp - 0x190]
    rdi = v3104;

    // 0x1426cdea0: mov r14, qword ptr [rbp - 0x198]
    r14 = v3091;

    // 0x1426cdec8: mov rcx, qword ptr [rbp - 0x88]
    rcx = v3923;

    // 0x1426cded4: mov r15, qword ptr [rbp - 0x60]
    r15 = v6340;

    // 0x1426cdedb: mov al, byte ptr [rbp - 2]
    rax = t56;

    // 0x1426cdede: and al, byte ptr [rbp - 0x50]
    rax = t148;

    // 0x1426cdee1: and al, byte ptr [rbp - 3]
    rax = t149;

    // 0x1426cdee4: mov r11d, eax
    r11 = t150;

    // 0x1426cdee7: mov rdi, qword ptr [rbp - 0x80]
    rdi = v4694;

    // 0x1426cdef2: mov rbx, qword ptr [rbp - 0x30]
    rbx = v2901;

    // 0x1426cdef8: mov r10, rdi
    r10 = v7399;

    // 0x1426cdefb: movzx edi, r11b
    rdi = t151;

    // 0x1426cdeff: and edi, ebx
    rdi = t152;

    // 0x1426cdf16: or rax, rdi
    rax = t153;

    // 0x1426cdf19: or rax, r15
    rax = v7448;

    // 0x1426cdf1c: or rax, rbx
    rax = t154;

    // 0x1426cdf1f: or rax, r9
    rax = v7462;

    // 0x1426cdf22: or rax, rsi
    rax = t155;

    // 0x1426cdf29: mul rdx
    rax = t156;
    rdx = t157;

    // 0x1426cdf2c: add rdx, r14
    rdx = v7488;

    // 0x1426cdf2f: add rax, qword ptr [rbp - 0xd0]
    rax = t158;

    // 0x1426cdf36: adc rdx, qword ptr [rbp - 0xc8]
    rdx = t159;

    // 0x1426cdf5f: mov r10, qword ptr [rbp - 0xa8]
    r10 = v3013;

    // 0x1426cdf66: and rax, r10
    rax = t160;

    // 0x1426cdf69: add rax, rax
    rax = t161;

    // 0x1426cdf76: lea rdi, [r10 + rdx]
    rdi = t162;

    // 0x1426cdf7a: mov r8, rdi
    r8 = v7570;

    // 0x1426cdf7d: sub rdi, rax
    rdi = t163;

    // 0x1426cdf8a: and r8, rbx
    r8 = t164;

    // 0x1426cdf8d: mov rax, r10
    rax = v7551;

    // 0x1426cdf90: shr rax, 0x2a
    rax = t165;

    // 0x1426cdf94: shr r10, 0x29
    r10 = t166;

    // 0x1426cdf98: and r10d, 0x18d05
    r10 = t167;

    // 0x1426cdfa2: adc eax, 0
    rax = t168;

    // 0x1426cdfa5: and rdi, rbx
    rdi = t169;

    // 0x1426cdfab: sbb eax, r10d
    rax = t170;

    // 0x1426cdfae: add eax, 0xc682
    rax = t171;

    // 0x1426cdfb3: shl rax, 0x2a
    rax = t172;

    // 0x1426cdfb7: or rax, rdi
    rax = t173;

    // 0x1426cdfba: mov rdx, qword ptr [rbp - 0x1a0]
    rdx = v3117;

    // 0x1426cdfc1: sub rdx, rax
    rdx = t174;

    // 0x1426cdfc4: mov r8, qword ptr [rbp - 0x40]
    r8 = v6729;

    // 0x1426cdfc8: imul r8, rdx
    r8 = v7681;

    // 0x1426cdfcc: mov rdi, qword ptr [rbp - 0x1a8]
    rdi = v3065;

    // 0x1426cdfd3: sub rdi, rax
    rdi = t175;

    // 0x1426cdfd6: add rax, r8
    rax = t176;

    // 0x1426cdfd9: sub rdi, r8
    rdi = t177;

    // 0x1426cdfdc: sub rdx, r8
    rdx = t178;

    // 0x1426cdfdf: mov r14, qword ptr [rbp - 0x20]
    r14 = v5541;

    // 0x1426cdfe3: imul rdi, r14
    rdi = v7713;

    // 0x1426cdfe7: add rax, rdi
    rax = t179;

    // 0x1426cdfea: sub rdx, rdi
    rdx = t180;

    // 0x1426cdfed: imul rdx, qword ptr [rbp - 0x10]
    rdx = t181;

    // 0x1426cdff2: add rdx, rax
    rdx = t182;

    // 0x1426ce007: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v2961;

    // 0x1426ce011: mov r10, qword ptr [rbp - 0x130]
    r10 = v5470;

    // 0x1426ce01c: mov rdi, qword ptr [rbp - 0x78]
    rdi = v5828;

    // 0x1426ce020: sub rdi, rax
    rdi = v7792;

    // 0x1426ce02d: add rdx, rdi
    rdx = t183;

    // 0x1426ce030: mov r11, qword ptr [rbp - 0x18]
    r11 = v5956;

    // 0x1426ce034: imul rdx, r11
    rdx = t184;

    // 0x1426ce038: add rax, rsi
    rax = v7776;

    // 0x1426ce03b: mov rdi, rsi
    rdi = v7776;

    // 0x1426ce03e: add rax, rdx
    rax = t185;

    // 0x1426ce04b: sub rdx, rax
    rdx = t186;

    // 0x1426ce058: add rsi, rax
    rsi = t187;

    // 0x1426ce05b: mov rbx, qword ptr [rbp - 0x38]
    rbx = v6032;

    // 0x1426ce05f: imul rdx, rbx
    rdx = v7838;

    // 0x1426ce063: add rsi, rdx
    rsi = t188;

    // 0x1426ce089: imul rax, rbx
    rax = v7883;

    // 0x1426ce0aa: mov r8, qword ptr [rbp - 0x138]
    r8 = v5195;

    // 0x1426ce0cd: add rax, r8
    rax = v7948;

    // 0x1426ce0d4: sub r8, rax
    r8 = v7944;

    // 0x1426ce0e1: add rdx, r8
    rdx = v7970;

    // 0x1426ce0e4: imul rdx, r14
    rdx = v7972;

    // 0x1426ce0f8: imul rsi, r11
    rsi = t189;

    // 0x1426ce0fc: sub r8, rsi
    r8 = t190;

    // 0x1426ce109: add rdi, r8
    rdi = t191;

    // 0x1426ce10c: imul rdi, rbx
    rdi = v8016;

    // 0x1426ce110: sub r8, rdi
    r8 = t192;

    // 0x1426ce113: mov r10, r8
    r10 = v8028;

    // 0x1426ce120: add r8, r10
    r8 = t193;

    // 0x1426ce123: imul r8, r13
    r8 = v8040;

    // 0x1426ce127: add r9, qword ptr [rbp - 0xe8]
    r9 = v3026;

    // 0x1426ce12e: add r9, rax
    r9 = v8052;

    // 0x1426ce134: add r9, rsi
    r9 = t194;

    // 0x1426ce137: add r9, rdi
    r9 = t195;

    // 0x1426ce13a: add r9, r8
    r9 = t196;

    // 0x1426ce147: add rax, r9
    rax = t197;

    // 0x1426ce14a: add rax, qword ptr [rbp - 0x70]
    rax = t198;

    // 0x1426ce155: pop rbp
    rbp = v2057;

    // 0x14049d0fa: mov rsp, r12
    rsp = v7124;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6880;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7116;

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
    r9 = v7160;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7209;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v7241;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v7272;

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
    zmm0 = t199;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7755;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14049d10a: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t200;
    *(uint8_t*)0x7fff001fee4e = t201;
    *(uint8_t*)0x7fff001fee4d = t202;
    *(uint8_t*)0x7fff001fee4c = t203;
    *(uint8_t*)0x7fff001fee4b = t204;
    *(uint8_t*)0x7fff001fee4a = t205;
    *(uint8_t*)0x7fff001fee49 = t206;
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
    *(uint8_t*)0x7fff001fee77 = t207;
    *(uint8_t*)0x7fff001fee76 = t208;
    *(uint8_t*)0x7fff001fee75 = t209;
    *(uint8_t*)0x7fff001fee74 = t210;
    *(uint8_t*)0x7fff001fee73 = t211;
    *(uint8_t*)0x7fff001fee72 = t212;
    *(uint8_t*)0x7fff001fee71 = t213;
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
    *(uint8_t*)0x7fff001fee97 = t214;
    *(uint8_t*)0x7fff001fee96 = t215;
    *(uint8_t*)0x7fff001fee95 = t216;
    *(uint8_t*)0x7fff001fee94 = t217;
    *(uint8_t*)0x7fff001fee93 = t218;
    *(uint8_t*)0x7fff001fee92 = t219;
    *(uint8_t*)0x7fff001fee91 = t220;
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
    *(uint8_t*)0x7fff001feecf = t221;
    *(uint8_t*)0x7fff001feece = t222;
    *(uint8_t*)0x7fff001feecd = t223;
    *(uint8_t*)0x7fff001feecc = t224;
    *(uint8_t*)0x7fff001feecb = t225;
    *(uint8_t*)0x7fff001feeca = t226;
    *(uint8_t*)0x7fff001feec9 = t227;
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
    *(uint8_t*)0x7fff001fee27 = t228;
    *(uint8_t*)0x7fff001fee26 = t229;
    *(uint8_t*)0x7fff001fee25 = t230;
    *(uint8_t*)0x7fff001fee24 = t231;
    *(uint8_t*)0x7fff001fee23 = t232;
    *(uint8_t*)0x7fff001fee22 = t233;
    *(uint8_t*)0x7fff001fee21 = t234;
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
    *(uint8_t*)0x7fff001fef2f = t235;
    *(uint8_t*)0x7fff001fef2e = t236;
    *(uint8_t*)0x7fff001fef2d = t237;
    *(uint8_t*)0x7fff001fef2c = t238;
    *(uint8_t*)0x7fff001fef2b = t239;
    *(uint8_t*)0x7fff001fef2a = t240;
    *(uint8_t*)0x7fff001fef29 = t241;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t242;
    *(uint8_t*)0x7fff001fef3e = t243;
    *(uint8_t*)0x7fff001fef3d = t244;
    *(uint8_t*)0x7fff001fef3c = t245;
    *(uint8_t*)0x7fff001fef3b = t246;
    *(uint8_t*)0x7fff001fef3a = t247;
    *(uint8_t*)0x7fff001fef39 = t248;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t249;
    *(uint8_t*)0x7fff001fef46 = t250;
    *(uint8_t*)0x7fff001fef45 = t251;
    *(uint8_t*)0x7fff001fef44 = t252;
    *(uint8_t*)0x7fff001fef43 = t253;
    *(uint8_t*)0x7fff001fef42 = t254;
    *(uint8_t*)0x7fff001fef41 = t255;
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
    *(uint8_t*)0x7fff001fef67 = t256;
    *(uint8_t*)0x7fff001fef66 = t257;
    *(uint8_t*)0x7fff001fef65 = t258;
    *(uint8_t*)0x7fff001fef64 = t259;
    *(uint8_t*)0x7fff001fef63 = t260;
    *(uint8_t*)0x7fff001fef62 = t261;
    *(uint8_t*)0x7fff001fef61 = t262;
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
    *(uint8_t*)0x7fff001fef97 = t263;
    *(uint8_t*)0x7fff001fef96 = t264;
    *(uint8_t*)0x7fff001fef95 = t265;
    *(uint8_t*)0x7fff001fef94 = t266;
    *(uint8_t*)0x7fff001fef93 = t267;
    *(uint8_t*)0x7fff001fef92 = t268;
    *(uint8_t*)0x7fff001fef91 = t269;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t270;
    *(uint8_t*)0x7fff001fef9e = t271;
    *(uint8_t*)0x7fff001fef9d = t272;
    *(uint8_t*)0x7fff001fef9c = t273;
    *(uint8_t*)0x7fff001fef9b = t274;
    *(uint8_t*)0x7fff001fef9a = t275;
    *(uint8_t*)0x7fff001fef99 = t276;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t277;
    *(uint8_t*)0x7fff001fefb6 = t278;
    *(uint8_t*)0x7fff001fefb5 = t279;
    *(uint8_t*)0x7fff001fefb4 = t280;
    *(uint8_t*)0x7fff001fefb3 = t281;
    *(uint8_t*)0x7fff001fefb2 = t282;
    *(uint8_t*)0x7fff001fefb1 = t283;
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

    // 0x1403d9278: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1401afc98: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1401afca9: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1426cd03a: push rbp
    *(uint8_t*)0x7fff001fee37 = t256;
    *(uint8_t*)0x7fff001fee36 = t257;
    *(uint8_t*)0x7fff001fee35 = t258;
    *(uint8_t*)0x7fff001fee34 = t259;
    *(uint8_t*)0x7fff001fee33 = t260;
    *(uint8_t*)0x7fff001fee32 = t261;
    *(uint8_t*)0x7fff001fee31 = t262;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1426cd055: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v2794;

    // 0x1426cd092: mov qword ptr [rbp - 0x20], rbx
    *(uint64_t*)0x7fff001fee10 = v2831;

    // 0x1426cd0a7: cmp r14, rsi
    *(bytes<0>*)<sym> = 0x7fdb21135b15579f;

    // 0x1426cd0aa: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x1426cd0ba: cmp r14, rsi
    *(bytes<0>*)<sym> = 0x7fdb21135b1557a0;

    // 0x1426cd0eb: mov qword ptr [rbp - 0xe0], r9
    *(uint8_t*)0x7fff001fed57 = 0x6c;
    *(uint8_t*)0x7fff001fed56 = 0xde;
    *(uint8_t*)0x7fff001fed55 = 0xc;
    *(uint8_t*)0x7fff001fed54 = 0x6c;
    *(uint8_t*)0x7fff001fed53 = 0x69;
    *(uint8_t*)0x7fff001fed52 = 0xde;
    *(uint8_t*)0x7fff001fed51 = 0x5;
    *(uint64_t*)0x7fff001fed50 = v2961;

    // 0x1426cd0f7: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = t284;
    *(uint8_t*)0x7fff001fecee = t285;
    *(uint8_t*)0x7fff001feced = t286;
    *(uint8_t*)0x7fff001fecec = t287;
    *(uint8_t*)0x7fff001feceb = t288;
    *(uint8_t*)0x7fff001fecea = t289;
    *(uint8_t*)0x7fff001fece9 = t290;
    *(uint64_t*)0x7fff001fece8 = v2974;

    // 0x1426cd103: mov qword ptr [rbp - 0x160], r9
    *(uint8_t*)0x7fff001fecd7 = t291;
    *(uint8_t*)0x7fff001fecd6 = t292;
    *(uint8_t*)0x7fff001fecd5 = t293;
    *(uint8_t*)0x7fff001fecd4 = t294;
    *(uint8_t*)0x7fff001fecd3 = t295;
    *(uint8_t*)0x7fff001fecd2 = t296;
    *(uint8_t*)0x7fff001fecd1 = t297;
    *(uint64_t*)0x7fff001fecd0 = v2987;

    // 0x1426cd10f: mov qword ptr [rbp - 0x188], r9
    *(uint8_t*)0x7fff001fecaf = t298;
    *(uint8_t*)0x7fff001fecae = t299;
    *(uint8_t*)0x7fff001fecad = t300;
    *(uint8_t*)0x7fff001fecac = t301;
    *(uint8_t*)0x7fff001fecab = t302;
    *(uint8_t*)0x7fff001fecaa = t303;
    *(uint8_t*)0x7fff001feca9 = t304;
    *(uint64_t*)0x7fff001feca8 = v3000;

    // 0x1426cd11e: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t305;
    *(uint8_t*)0x7fff001fed8e = t306;
    *(uint8_t*)0x7fff001fed8d = t307;
    *(uint8_t*)0x7fff001fed8c = t308;
    *(uint8_t*)0x7fff001fed8b = t309;
    *(uint8_t*)0x7fff001fed8a = t310;
    *(uint8_t*)0x7fff001fed89 = t311;
    *(uint64_t*)0x7fff001fed88 = v3013;

    // 0x1426cd12d: mov qword ptr [rbp - 0xe8], r9
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x1;
    *(uint8_t*)0x7fff001fed4b = 0x40;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x3d;
    *(uint64_t*)0x7fff001fed48 = v3026;

    // 0x1426cd13c: mov qword ptr [rbp - 0x180], r9
    *(uint8_t*)0x7fff001fecb7 = t312;
    *(uint8_t*)0x7fff001fecb6 = t313;
    *(uint8_t*)0x7fff001fecb5 = t314;
    *(uint8_t*)0x7fff001fecb4 = t315;
    *(uint8_t*)0x7fff001fecb3 = t316;
    *(uint8_t*)0x7fff001fecb2 = t317;
    *(uint8_t*)0x7fff001fecb1 = t318;
    *(uint64_t*)0x7fff001fecb0 = v3039;

    // 0x1426cd14b: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = t319;
    *(uint8_t*)0x7fff001fece6 = t320;
    *(uint8_t*)0x7fff001fece5 = t321;
    *(uint8_t*)0x7fff001fece4 = t322;
    *(uint8_t*)0x7fff001fece3 = t323;
    *(uint8_t*)0x7fff001fece2 = t324;
    *(uint8_t*)0x7fff001fece1 = t325;
    *(uint64_t*)0x7fff001fece0 = v3052;

    // 0x1426cd15a: mov qword ptr [rbp - 0x1a8], r9
    *(uint8_t*)0x7fff001fec8f = t326;
    *(uint8_t*)0x7fff001fec8e = t327;
    *(uint8_t*)0x7fff001fec8d = t328;
    *(uint8_t*)0x7fff001fec8c = t329;
    *(uint8_t*)0x7fff001fec8b = t330;
    *(uint8_t*)0x7fff001fec8a = t331;
    *(uint8_t*)0x7fff001fec89 = t332;
    *(uint64_t*)0x7fff001fec88 = v3065;

    // 0x1426cd169: mov qword ptr [rbp - 0xd8], r9
    *(uint8_t*)0x7fff001fed5f = t333;
    *(uint8_t*)0x7fff001fed5e = t334;
    *(uint8_t*)0x7fff001fed5d = t335;
    *(uint8_t*)0x7fff001fed5c = t336;
    *(uint8_t*)0x7fff001fed5b = t337;
    *(uint8_t*)0x7fff001fed5a = t338;
    *(uint8_t*)0x7fff001fed59 = t339;
    *(uint64_t*)0x7fff001fed58 = v3078;

    // 0x1426cd178: mov qword ptr [rbp - 0x198], r9
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v3091;

    // 0x1426cd187: mov qword ptr [rbp - 0x190], r9
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v3104;

    // 0x1426cd196: mov qword ptr [rbp - 0x1a0], r9
    *(uint8_t*)0x7fff001fec97 = t340;
    *(uint8_t*)0x7fff001fec96 = t341;
    *(uint8_t*)0x7fff001fec95 = t342;
    *(uint8_t*)0x7fff001fec94 = t343;
    *(uint8_t*)0x7fff001fec93 = t344;
    *(uint8_t*)0x7fff001fec92 = t345;
    *(uint8_t*)0x7fff001fec91 = t346;
    *(uint64_t*)0x7fff001fec90 = v3117;

    // 0x1426cd1d3: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v2939;

    // 0x1426cd1d7: mov qword ptr [rbp - 0x178], r8
    *(uint8_t*)0x7fff001fecbf = 0xa3;
    *(uint8_t*)0x7fff001fecbe = 0x84;
    *(uint8_t*)0x7fff001fecbd = 0xa7;
    *(uint8_t*)0x7fff001fecbc = 0xb4;
    *(uint8_t*)0x7fff001fecbb = 0xc8;
    *(uint8_t*)0x7fff001fecba = 0xa4;
    *(uint8_t*)0x7fff001fecb9 = 0x7a;
    *(uint64_t*)0x7fff001fecb8 = v3159;

    // 0x1426cd1e1: mov qword ptr [rbp - 0x158], r10
    *(uint8_t*)0x7fff001fecdf = 0xa3;
    *(uint8_t*)0x7fff001fecde = 0x85;
    *(uint8_t*)0x7fff001fecdd = 0x7;
    *(uint8_t*)0x7fff001fecdc = 0xb4;
    *(uint8_t*)0x7fff001fecdb = 0xc8;
    *(uint8_t*)0x7fff001fecda = 0xa4;
    *(uint8_t*)0x7fff001fecd9 = 0x7e;
    *(uint64_t*)0x7fff001fecd8 = v3189;

    // 0x1426cd1e8: mov qword ptr [rbp - 0x90], r9
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v3134;

    // 0x1426cd207: cmp r9, 0x50
    *(bytes<0>*)<sym> = 0x0;

    // 0x1426cd219: mov qword ptr [rbp - 0x98], r11
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v2866;

    // 0x1426cd22d: mov qword ptr [rbp - 0x30], r13
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v2901;

    // 0x1426cd23c: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = 0x3c;
    *(uint8_t*)0x7fff001fecf6 = 0x20;
    *(uint8_t*)0x7fff001fecf5 = 0xae;
    *(uint8_t*)0x7fff001fecf4 = 0xed;
    *(uint8_t*)0x7fff001fecf3 = 0xe5;
    *(uint8_t*)0x7fff001fecf2 = 0xa;
    *(uint8_t*)0x7fff001fecf1 = 0x3a;
    *(uint64_t*)0x7fff001fecf0 = v3339;

    // 0x1426cd250: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v3373;

    // 0x1426cd25a: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v3391;

    // 0x1426cd270: mov qword ptr [rbp - 0x78], rdx
    *(uint64_t*)0x7fff001fedb8 = v3431;

    // 0x1426cd281: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x5c;
    *(uint8_t*)0x7fff001fed76 = 0x7b;
    *(uint8_t*)0x7fff001fed75 = 0x58;
    *(uint8_t*)0x7fff001fed74 = 0x4b;
    *(uint8_t*)0x7fff001fed73 = 0x37;
    *(uint8_t*)0x7fff001fed72 = 0x5b;
    *(uint8_t*)0x7fff001fed71 = 0x85;
    *(uint64_t*)0x7fff001fed70 = v3448;

    // 0x1426cd28b: mov qword ptr [rbp - 0x68], rdi
    *(uint64_t*)0x7fff001fedc8 = v3467;

    // 0x1426cd29c: mov qword ptr [rbp - 0x168], r8
    *(uint8_t*)0x7fff001feccf = 0x31;
    *(uint8_t*)0x7fff001fecce = 0xda;
    *(uint8_t*)0x7fff001feccd = 0x2b;
    *(uint8_t*)0x7fff001feccc = 0x4f;
    *(uint8_t*)0x7fff001feccb = 0x6d;
    *(uint8_t*)0x7fff001fecca = 0xf4;
    *(uint8_t*)0x7fff001fecc9 = 0x64;
    *(uint64_t*)0x7fff001fecc8 = v3488;

    // 0x1426cd2b2: mov qword ptr [rbp - 0xd0], rdi
    *(uint8_t*)0x7fff001fed67 = 0x5f;
    *(uint8_t*)0x7fff001fed66 = 0x7a;
    *(uint8_t*)0x7fff001fed65 = 0xd8;
    *(uint8_t*)0x7fff001fed64 = 0x4c;
    *(uint8_t*)0x7fff001fed63 = 0x49;
    *(uint8_t*)0x7fff001fed62 = 0x43;
    *(uint8_t*)0x7fff001fed61 = 0xc9;
    *(uint64_t*)0x7fff001fed60 = v3515;

    // 0x1426cd2bd: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0xff;
    *(uint8_t*)0x7fff001fed6e = 0xff;
    *(uint8_t*)0x7fff001fed6d = 0xff;
    *(uint8_t*)0x7fff001fed6c = 0xff;
    *(uint8_t*)0x7fff001fed6b = 0xff;
    *(uint8_t*)0x7fff001fed6a = 0xff;
    *(uint8_t*)0x7fff001fed69 = 0xff;
    *(uint64_t*)0x7fff001fed68 = v3534;

    // 0x1426cd343: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v3553;

    // 0x1426cd36c: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fedef = 0xd2;
    *(uint8_t*)0x7fff001fedee = 0x7;
    *(uint8_t*)0x7fff001feded = 0x56;
    *(uint8_t*)0x7fff001fedec = 0x8d;
    *(uint8_t*)0x7fff001fedeb = 0x5e;
    *(uint8_t*)0x7fff001fedea = 0x42;
    *(uint8_t*)0x7fff001fede9 = 0xb9;
    *(uint64_t*)0x7fff001fede8 = v3664;

    // 0x1426cd39f: mov dword ptr [rbp - 0xa0], eax
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint8_t*)0x7fff001fed90 = 0x1;
    *(uint32_t*)0x7fff001fed90 = 0x1;

    // 0x1426cd3de: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1426cd3e9: mov dword ptr [rbp - 0x9c], ecx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x1;
    *(uint32_t*)0x7fff001fed94 = 0x1;

    // 0x1426cd40c: cmp r14, r9
    *(bytes<0>*)<sym> = 0x5a4e1265ecf959b0;

    // 0x1426cd412: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v3923;

    // 0x1426cd438: mov qword ptr [rbp - 0x50], r8
    *(uint8_t*)0x7fff001fede7 = 0x50;
    *(uint8_t*)0x7fff001fede6 = 0x30;
    *(uint8_t*)0x7fff001fede5 = 0x84;
    *(uint8_t*)0x7fff001fede4 = 0x41;
    *(uint8_t*)0x7fff001fede3 = 0x21;
    *(uint8_t*)0x7fff001fede2 = 0xd0;
    *(uint8_t*)0x7fff001fede1 = 0x78;
    *(uint64_t*)0x7fff001fede0 = v3985;

    // 0x1426cd464: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v3904;

    // 0x1426cd478: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v4078;

    // 0x1426cd488: mov r11d, r10d
    *(bytes<0>*)<sym> = t347;

    // 0x1426cd48b: and r11d, ebx
    *(bytes<0>*)<sym> = t348;

    // 0x1426cd494: mov ecx, r10d
    *(bytes<0>*)<sym> = t347;

    // 0x1426cd497: and ecx, r15d
    *(bytes<0>*)<sym> = t349;

    // 0x1426cd49a: add ecx, ecx
    *(bytes<0>*)<sym> = t350;

    // 0x1426cd49c: add r15d, r10d
    *(bytes<0>*)<sym> = t351;

    // 0x1426cd49f: and r15d, ebx
    *(bytes<0>*)<sym> = t352;

    // 0x1426cd4a2: neg ecx
    *(bytes<0>*)<sym> = t353;

    // 0x1426cd4a4: add ecx, r10d
    *(bytes<0>*)<sym> = t354;

    // 0x1426cd4a7: add ecx, 0x1a8a6c0
    *(bytes<0>*)<sym> = t355;

    // 0x1426cd4ad: and ecx, ebx
    *(bytes<0>*)<sym> = t356;

    // 0x1426cd4b6: mov edi, esi
    *(bytes<0>*)<sym> = t357;

    // 0x1426cd4b8: and edi, ebx
    *(bytes<0>*)<sym> = t358;

    // 0x1426cd4c4: and r9d, 0x2446c7c
    *(bytes<0>*)<sym> = t359;

    // 0x1426cd4ce: cmp ecx, r15d
    *(bytes<0>*)<sym> = t360;

    // 0x1426cd4d5: cmp r15d, r11d
    *(bytes<0>*)<sym> = t361;

    // 0x1426cd4d8: adc esi, 0x122363e
    *(bytes<0>*)<sym> = t362;

    // 0x1426cd4e1: sub r11d, r9d
    *(bytes<0>*)<sym> = t363;

    // 0x1426cd4e4: sub r11d, r10d
    *(bytes<0>*)<sym> = t364;

    // 0x1426cd4f1: and r15d, ebx
    *(bytes<0>*)<sym> = t365;

    // 0x1426cd4f4: and esi, ebx
    *(bytes<0>*)<sym> = t366;

    // 0x1426cd507: and ebx, 0x6ec
    *(bytes<0>*)<sym> = t367;

    // 0x1426cd50d: or r9d, r10d
    *(bytes<0>*)<sym> = t368;

    // 0x1426cd510: neg r9d
    *(bytes<0>*)<sym> = t369;

    // 0x1426cd513: mov qword ptr [rbp - 0xb0], r12
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x7f;
    *(uint8_t*)0x7fff001fed84 = 0xff;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x1f;
    *(uint8_t*)0x7fff001fed81 = 0xee;
    *(uint64_t*)0x7fff001fed80 = v2673;

    // 0x1426cd51d: test r9d, 0x3ffffff
    *(bytes<0>*)<sym> = t370;

    // 0x1426cd528: and r12d, r10d
    *(bytes<0>*)<sym> = t371;

    // 0x1426cd52e: cmp r15d, esi
    *(bytes<0>*)<sym> = t372;

    // 0x1426cd535: or r9d, r12d
    *(bytes<0>*)<sym> = t373;

    // 0x1426cd538: or r9d, ebx
    *(bytes<0>*)<sym> = t374;

    // 0x1426cd53b: cmp esi, edi
    *(bytes<0>*)<sym> = t375;

    // 0x1426cd542: sub r11d, r9d
    *(bytes<0>*)<sym> = t376;

    // 0x1426cd552: add r11d, 0xb76
    *(bytes<0>*)<sym> = t377;

    // 0x1426cd560: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t378;
    *(uint8_t*)0x7fff001fed7e = t379;
    *(uint8_t*)0x7fff001fed7d = t380;
    *(uint8_t*)0x7fff001fed7c = t381;
    *(uint8_t*)0x7fff001fed7b = t382;
    *(uint8_t*)0x7fff001fed7a = t383;
    *(uint8_t*)0x7fff001fed79 = t384;
    *(uint64_t*)0x7fff001fed78 = v4474;

    // 0x1426cd606: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0xfe;
    *(uint8_t*)0x7fff001fedde = 0x79;
    *(uint8_t*)0x7fff001feddd = 0xe;
    *(uint8_t*)0x7fff001feddc = 0xf2;
    *(uint64_t*)0x7fff001fedd8 = v4657;

    // 0x1426cd6c7: cmp rdi, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1426cd6d0: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1426cd6e2: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = 0xb4;
    *(uint8_t*)0x7fff001fed26 = 0x73;
    *(uint8_t*)0x7fff001fed25 = 0xee;
    *(uint8_t*)0x7fff001fed24 = 0x7a;
    *(uint8_t*)0x7fff001fed23 = 0xc7;
    *(uint8_t*)0x7fff001fed22 = 0xc8;
    *(uint8_t*)0x7fff001fed21 = 0xba;
    *(uint64_t*)0x7fff001fed20 = v4915;

    // 0x1426cd749: mov qword ptr [rbp - 0x128], r11
    *(uint8_t*)0x7fff001fed0f = 0xb4;
    *(uint8_t*)0x7fff001fed0e = 0x73;
    *(uint8_t*)0x7fff001fed0d = 0xee;
    *(uint8_t*)0x7fff001fed0c = 0x7a;
    *(uint8_t*)0x7fff001fed0b = 0xc7;
    *(uint8_t*)0x7fff001fed0a = 0xc8;
    *(uint8_t*)0x7fff001fed09 = 0xba;
    *(uint64_t*)0x7fff001fed08 = v5027;

    // 0x1426cd7db: mov qword ptr [rbp - 0x138], r8
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v5195;

    // 0x1426cd7f9: mov qword ptr [rbp - 0x120], rdi
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v5225;

    // 0x1426cd85d: cmp r9, rax
    *(bytes<0>*)<sym> = 0xa4cb20d90a82b170;

    // 0x1426cd86d: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5344;

    // 0x1426cd8d6: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v5470;

    // 0x1426cd8e1: mov qword ptr [rbp - 0x118], r15
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v5488;

    // 0x1426cd8ec: mov qword ptr [rbp - 0x80], r10
    *(uint8_t*)0x7fff001fedb7 = 0xda;
    *(uint8_t*)0x7fff001fedb6 = 0xb7;
    *(uint8_t*)0x7fff001fedb5 = 0x8d;
    *(uint8_t*)0x7fff001fedb4 = 0xb9;
    *(uint8_t*)0x7fff001fedb3 = 0x2b;
    *(uint8_t*)0x7fff001fedb2 = 0x8f;
    *(uint8_t*)0x7fff001fedb1 = 0x49;
    *(uint64_t*)0x7fff001fedb0 = v4694;

    // 0x1426cd906: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5541;

    // 0x1426cd91b: cmp r11, rcx
    *(bytes<0>*)<sym> = t385;

    // 0x1426cd935: mov byte ptr [rbp - 2], r15b
    *(uint8_t*)0x7fff001fee2e = t386;
    *(uint8_t*)0x7fff001fee2e = t386;

    // 0x1426cd969: movups xmmword ptr [rcx + r9], xmm0
    *(uint8_t*)0x7fff001fec6f = 0xff;
    *(uint8_t*)0x7fff001fec6e = 0xff;
    *(uint8_t*)0x7fff001fec6d = 0xff;
    *(uint8_t*)0x7fff001fec6c = 0xff;
    *(uint8_t*)0x7fff001fec6b = 0xff;
    *(uint8_t*)0x7fff001fec6a = 0xff;
    *(uint8_t*)0x7fff001fec69 = 0xff;
    *(uint8_t*)0x7fff001fec68 = 0xff;
    *(uint128_t*)0x7fff001fec60 = 0xffffffffffffffff5f7ad84c4943c940;

    // 0x1426cd982: cmp rdi, rcx
    *(bytes<0>*)<sym> = t387;

    // 0x1426cd988: mov byte ptr [rbp - 3], bl
    *(uint8_t*)0x7fff001fee2d = t388;
    *(uint8_t*)0x7fff001fee2d = t388;

    // 0x1426cd9c5: mov qword ptr [rcx + r10], r9
    *(uint8_t*)0x7fff001fec67 = t389;
    *(uint8_t*)0x7fff001fec66 = t390;
    *(uint8_t*)0x7fff001fec65 = t391;
    *(uint8_t*)0x7fff001fec64 = t392;
    *(uint8_t*)0x7fff001fec63 = t393;
    *(uint8_t*)0x7fff001fec62 = t394;
    *(uint8_t*)0x7fff001fec61 = t395;
    *(uint64_t*)0x7fff001fec60 = v5728;

    // 0x1426cd9dd: cmp rdi, rcx
    *(bytes<0>*)<sym> = t396;

    // 0x1426cda17: mov qword ptr [rbp - 0x78], rdi
    *(uint8_t*)0x7fff001fedbf = t397;
    *(uint8_t*)0x7fff001fedbe = t398;
    *(uint8_t*)0x7fff001fedbd = t399;
    *(uint8_t*)0x7fff001fedbc = t400;
    *(uint8_t*)0x7fff001fedbb = t401;
    *(uint8_t*)0x7fff001fedba = t402;
    *(uint8_t*)0x7fff001fedb9 = t403;
    *(uint64_t*)0x7fff001fedb8 = v5828;

    // 0x1426cda60: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = 0x97;
    *(uint8_t*)0x7fff001fedce = 0x68;
    *(uint8_t*)0x7fff001fedcd = 0xc0;
    *(uint8_t*)0x7fff001fedcc = 0x1b;
    *(uint8_t*)0x7fff001fedcb = 0xf3;
    *(uint8_t*)0x7fff001fedca = 0xb0;
    *(uint8_t*)0x7fff001fedc9 = 0xc3;
    *(uint64_t*)0x7fff001fedc8 = v5917;

    // 0x1426cda6a: movzx eax, bl
    *(bytes<0>*)<sym> = t404;
    *(bytes<0>*)<sym> = t405;

    // 0x1426cda71: and eax, ecx
    *(bytes<0>*)<sym> = t406;

    // 0x1426cda73: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t407;
    *(uint8_t*)0x7fff001fee1e = t408;
    *(uint8_t*)0x7fff001fee1d = t409;
    *(uint8_t*)0x7fff001fee1c = t410;
    *(uint8_t*)0x7fff001fee1b = t411;
    *(uint8_t*)0x7fff001fee1a = t412;
    *(uint8_t*)0x7fff001fee19 = t413;
    *(uint64_t*)0x7fff001fee18 = v5956;

    // 0x1426cda7b: mov qword ptr [rbp - 0xf0], r8
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v5523;

    // 0x1426cda89: mov qword ptr [rbp - 0xf8], r13
    *(uint8_t*)0x7fff001fed3f = 0xda;
    *(uint8_t*)0x7fff001fed3e = 0x2f;
    *(uint8_t*)0x7fff001fed3d = 0x45;
    *(uint8_t*)0x7fff001fed3c = 0x76;
    *(uint8_t*)0x7fff001fed3b = 0x3c;
    *(uint8_t*)0x7fff001fed3a = 0xa7;
    *(uint8_t*)0x7fff001fed39 = 0xe4;
    *(uint64_t*)0x7fff001fed38 = v5554;

    // 0x1426cdaa9: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6032;

    // 0x1426cdab5: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t414;
    *(uint8_t*)0x7fff001fed36 = t415;
    *(uint8_t*)0x7fff001fed35 = t416;
    *(uint8_t*)0x7fff001fed34 = t417;
    *(uint8_t*)0x7fff001fed33 = t418;
    *(uint8_t*)0x7fff001fed32 = t419;
    *(uint8_t*)0x7fff001fed31 = t420;
    *(uint64_t*)0x7fff001fed30 = v6054;

    // 0x1426cdb3c: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v6208;

    // 0x1426cdb54: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xaa7e2bf8f5768c14;

    // 0x1426cdb97: mov qword ptr [rcx + r15], r11
    *(uint8_t*)0x7fff001fec67 = t421;
    *(uint8_t*)0x7fff001fec66 = t422;
    *(uint8_t*)0x7fff001fec65 = t423;
    *(uint8_t*)0x7fff001fec64 = t424;
    *(uint8_t*)0x7fff001fec63 = t425;
    *(uint8_t*)0x7fff001fec62 = t426;
    *(uint8_t*)0x7fff001fec61 = t427;
    *(uint64_t*)0x7fff001fec60 = v6290;

    // 0x1426cdbb1: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xfe5241829529cd22;

    // 0x1426cdbba: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v6340;

    // 0x1426cdbf8: mov qword ptr [rcx + r11], r15
    *(uint8_t*)0x7fff001ff00f = 0xb4;
    *(uint8_t*)0x7fff001ff00e = 0x73;
    *(uint8_t*)0x7fff001ff00d = 0xee;
    *(uint8_t*)0x7fff001ff00c = 0x7a;
    *(uint8_t*)0x7fff001ff00b = 0xc7;
    *(uint8_t*)0x7fff001ff00a = 0xc8;
    *(uint8_t*)0x7fff001ff009 = 0xba;
    *(uint64_t*)0x7fff001ff008 = v6399;

    // 0x1426cdc03: mov edx, ebx
    *(bytes<0>*)<sym> = t428;

    // 0x1426cdc19: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x4ac4cfa753823ea9;

    // 0x1426cdc21: mov dword ptr [rbp - 0x58], ecx
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint32_t*)0x7fff001fedd8 = 0x0;

    // 0x1426cdcb5: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t429;
    *(uint8_t*)0x7fff001fedc6 = t430;
    *(uint8_t*)0x7fff001fedc5 = t431;
    *(uint8_t*)0x7fff001fedc4 = t432;
    *(uint8_t*)0x7fff001fedc3 = t433;
    *(uint8_t*)0x7fff001fedc2 = t434;
    *(uint8_t*)0x7fff001fedc1 = t435;
    *(uint64_t*)0x7fff001fedc0 = v6648;

    // 0x1426cdcf4: mov qword ptr [rbp - 0x40], r13
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6729;

    // 0x1426cdd5d: mov qword ptr [rax], r10
    *(uint8_t*)0x7fff001fee47 = t436;
    *(uint8_t*)0x7fff001fee46 = t437;
    *(uint8_t*)0x7fff001fee45 = t438;
    *(uint8_t*)0x7fff001fee44 = t439;
    *(uint8_t*)0x7fff001fee43 = t440;
    *(uint8_t*)0x7fff001fee42 = t441;
    *(uint8_t*)0x7fff001fee41 = t442;
    *(uint64_t*)0x7fff001fee40 = v6656;

    // 0x1426cdd60: mov qword ptr [rax + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t443;
    *(uint8_t*)0x7fff001fee4e = t444;
    *(uint8_t*)0x7fff001fee4d = t445;
    *(uint8_t*)0x7fff001fee4c = t446;
    *(uint8_t*)0x7fff001fee4b = t447;
    *(uint8_t*)0x7fff001fee4a = t448;
    *(uint8_t*)0x7fff001fee49 = t449;
    *(uint64_t*)0x7fff001fee48 = v6880;

    // 0x1426cddfd: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = t450;
    *(uint8_t*)0x7fff001fee26 = t451;
    *(uint8_t*)0x7fff001fee25 = t452;
    *(uint8_t*)0x7fff001fee24 = t453;
    *(uint8_t*)0x7fff001fee23 = t454;
    *(uint8_t*)0x7fff001fee22 = t455;
    *(uint8_t*)0x7fff001fee21 = t456;
    *(uint64_t*)0x7fff001fee20 = v7094;

    // 0x1426cde0f: mov qword ptr [r12 + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t457;
    *(uint8_t*)0x7fff001fee76 = t458;
    *(uint8_t*)0x7fff001fee75 = t459;
    *(uint8_t*)0x7fff001fee74 = t460;
    *(uint8_t*)0x7fff001fee73 = t461;
    *(uint8_t*)0x7fff001fee72 = t462;
    *(uint8_t*)0x7fff001fee71 = t463;
    *(uint64_t*)0x7fff001fee70 = v7116;

    // 0x1426cde2f: mov qword ptr [r12 + 0xe8], r14
    *(uint8_t*)0x7fff001fef2f = t464;
    *(uint8_t*)0x7fff001fef2e = t465;
    *(uint8_t*)0x7fff001fef2d = t466;
    *(uint8_t*)0x7fff001fef2c = t467;
    *(uint8_t*)0x7fff001fef2b = t468;
    *(uint8_t*)0x7fff001fef2a = t469;
    *(uint8_t*)0x7fff001fef29 = t470;
    *(uint64_t*)0x7fff001fef28 = v7160;

    // 0x1426cde4b: mov qword ptr [r12 + 0xf0], r10
    *(uint8_t*)0x7fff001fef37 = t471;
    *(uint8_t*)0x7fff001fef36 = t472;
    *(uint8_t*)0x7fff001fef35 = t473;
    *(uint8_t*)0x7fff001fef34 = t474;
    *(uint8_t*)0x7fff001fef33 = t475;
    *(uint8_t*)0x7fff001fef32 = t476;
    *(uint8_t*)0x7fff001fef31 = t477;
    *(uint64_t*)0x7fff001fef30 = v7209;

    // 0x1426cdeba: mov qword ptr [r12 + 0xf8], r11
    *(uint8_t*)0x7fff001fef3f = t478;
    *(uint8_t*)0x7fff001fef3e = t479;
    *(uint8_t*)0x7fff001fef3d = t480;
    *(uint8_t*)0x7fff001fef3c = t481;
    *(uint8_t*)0x7fff001fef3b = t482;
    *(uint8_t*)0x7fff001fef3a = t483;
    *(uint8_t*)0x7fff001fef39 = t484;
    *(uint64_t*)0x7fff001fef38 = v7241;

    // 0x1426cdee4: mov r11d, eax
    *(bytes<0>*)<sym> = t485;

    // 0x1426cdefb: movzx edi, r11b
    *(bytes<0>*)<sym> = t486;
    *(bytes<0>*)<sym> = t487;

    // 0x1426cdeff: and edi, ebx
    *(bytes<0>*)<sym> = t488;

    // 0x1426cdf3d: mov qword ptr [r12 + 0x120], r8
    *(uint8_t*)0x7fff001fef67 = t489;
    *(uint8_t*)0x7fff001fef66 = t490;
    *(uint8_t*)0x7fff001fef65 = t491;
    *(uint8_t*)0x7fff001fef64 = t492;
    *(uint8_t*)0x7fff001fef63 = t493;
    *(uint8_t*)0x7fff001fef62 = t494;
    *(uint8_t*)0x7fff001fef61 = t495;
    *(uint64_t*)0x7fff001fef60 = v7272;

    // 0x1426cdf45: mov qword ptr [r12 + 0x168], rdx
    *(uint8_t*)0x7fff001fefaf = t496;
    *(uint8_t*)0x7fff001fefae = t497;
    *(uint8_t*)0x7fff001fefad = t498;
    *(uint8_t*)0x7fff001fefac = t499;
    *(uint8_t*)0x7fff001fefab = t500;
    *(uint8_t*)0x7fff001fefaa = t501;
    *(uint8_t*)0x7fff001fefa9 = t502;
    *(uint64_t*)0x7fff001fefa8 = v7508;

    // 0x1426cdf4d: mov qword ptr [r12 + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = t503;
    *(uint8_t*)0x7fff001fefa6 = t504;
    *(uint8_t*)0x7fff001fefa5 = t505;
    *(uint8_t*)0x7fff001fefa4 = t506;
    *(uint8_t*)0x7fff001fefa3 = t507;
    *(uint8_t*)0x7fff001fefa2 = t508;
    *(uint8_t*)0x7fff001fefa1 = t509;
    *(uint64_t*)0x7fff001fefa0 = v7500;

    // 0x1426cdf98: and r10d, 0x18d05
    *(bytes<0>*)<sym> = t510;

    // 0x1426cdf9f: cmp r8, rdx
    *(bytes<0>*)<sym> = t511;

    // 0x1426cdfa2: adc eax, 0
    *(bytes<0>*)<sym> = t512;

    // 0x1426cdfa8: cmp r8, rdi
    *(bytes<0>*)<sym> = t513;

    // 0x1426cdfab: sbb eax, r10d
    *(bytes<0>*)<sym> = t514;

    // 0x1426cdfae: add eax, 0xc682
    *(bytes<0>*)<sym> = t515;

    // 0x1426cdff5: mov qword ptr [r12 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t516;
    *(uint8_t*)0x7fff001fefb6 = t517;
    *(uint8_t*)0x7fff001fefb5 = t518;
    *(uint8_t*)0x7fff001fefb4 = t519;
    *(uint8_t*)0x7fff001fefb3 = t520;
    *(uint8_t*)0x7fff001fefb2 = t521;
    *(uint8_t*)0x7fff001fefb1 = t522;
    *(uint64_t*)0x7fff001fefb0 = v7755;

    // 0x1426ce066: mov qword ptr [r12 + 0x198], rsi
    *(uint8_t*)0x7fff001fefdf = t523;
    *(uint8_t*)0x7fff001fefde = t524;
    *(uint8_t*)0x7fff001fefdd = t525;
    *(uint8_t*)0x7fff001fefdc = t526;
    *(uint8_t*)0x7fff001fefdb = t527;
    *(uint8_t*)0x7fff001fefda = t528;
    *(uint8_t*)0x7fff001fefd9 = t529;
    *(uint64_t*)0x7fff001fefd8 = v7862;

    // 0x1426ce090: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = 0xae;
    *(uint8_t*)0x7fff001fefe6 = 0x66;
    *(uint8_t*)0x7fff001fefe5 = 0x77;
    *(uint8_t*)0x7fff001fefe4 = 0xd5;
    *(uint8_t*)0x7fff001fefe3 = 0x48;
    *(uint8_t*)0x7fff001fefe2 = 0x22;
    *(uint8_t*)0x7fff001fefe1 = 0xe0;
    *(uint64_t*)0x7fff001fefe0 = v7905;

    // 0x14049d0fd: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x49;
    *(uint8_t*)0x7fff001fee39 = 0xd1;
    *(uint64_t*)0x7fff001fee38 = 0x14049d102;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    *(bytes<0>*)<sym> = t530;

    // 0x14049d10a: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x49;
    *(uint8_t*)0x7fff001feff9 = 0xd1;
    *(uint64_t*)0x7fff001feff8 = 0x14049d10e;

    // 0xb473ee7ac7c8ba93: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t531;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t531;

    // 0xb473ee7ac7c8ba95: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t532;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t532;

    // 0xb473ee7ac7c8ba97: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t533;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t533;

    // 0xb473ee7ac7c8ba99: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t534;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t534;

    // 0xb473ee7ac7c8ba9b: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t535;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t535;

    // 0xb473ee7ac7c8ba9d: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t536;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t536;

    // 0xb473ee7ac7c8ba9f: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t537;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t537;

    // 0xb473ee7ac7c8baa1: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t538;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t538;

    // 0xb473ee7ac7c8baa3: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t539;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t539;

    // 0xb473ee7ac7c8baa5: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t540;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t540;

    // 0xb473ee7ac7c8baa7: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t541;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t541;

    // 0xb473ee7ac7c8baa9: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t542;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t542;

    // 0xb473ee7ac7c8baab: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t543;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t543;

    // 0xb473ee7ac7c8baad: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t544;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t544;

    // 0xb473ee7ac7c8baaf: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t545;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t545;

    // 0xb473ee7ac7c8bab1: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t546;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t546;

    // 0xb473ee7ac7c8bab3: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t547;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t547;

    // 0xb473ee7ac7c8bab5: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t548;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t548;

    // 0xb473ee7ac7c8bab7: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t549;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t549;

    // 0xb473ee7ac7c8bab9: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t550;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t550;

    // 0xb473ee7ac7c8babb: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t551;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t551;

    // 0xb473ee7ac7c8babd: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t552;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t552;

    // 0xb473ee7ac7c8babf: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t553;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t553;

    // 0xb473ee7ac7c8bac1: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t554;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t554;

    // 0xb473ee7ac7c8bac3: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t555;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t555;

    // 0xb473ee7ac7c8bac5: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t556;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t556;

    // 0xb473ee7ac7c8bac7: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t557;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t557;

    // 0xb473ee7ac7c8bac9: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t558;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t558;

    // 0xb473ee7ac7c8bacb: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t559;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t559;

    // 0xb473ee7ac7c8bacd: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t560;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t560;

    // 0xb473ee7ac7c8bacf: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t561;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t561;

    // 0xb473ee7ac7c8bad1: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t562;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t562;

    // 0xb473ee7ac7c8bad3: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t563;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t563;

    // 0xb473ee7ac7c8bad5: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t564;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t564;

    // 0xb473ee7ac7c8bad7: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t565;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t565;

    // 0xb473ee7ac7c8bad9: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t566;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t566;

    // 0xb473ee7ac7c8badb: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t567;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t567;

    // 0xb473ee7ac7c8badd: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t568;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t568;

    // 0xb473ee7ac7c8badf: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t569;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t569;

    // 0xb473ee7ac7c8bae1: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t570;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t570;

    // 0xb473ee7ac7c8bae3: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t571;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t571;

    // 0xb473ee7ac7c8bae5: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t572;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t572;

    // 0xb473ee7ac7c8bae7: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t573;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t573;
```
