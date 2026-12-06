# Devirtualized pseudocode — chain driver_1403cbbe6

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403cbbe6` |
| seed | `0x3ecce9ec3ca0028d` |
| insns_emulated | `3601` |
| expected_insns | `1058` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd2592a` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1009 |
| raw mem_writes | 6280 |
| stmts after lifting | 2485 |
| constant-only writes before fold | 1250 |
| constant-only writes after fold  | 1250 |
| byte-stores coalesced | 139 |
| stmts killed by DCE | 690 |
| CSE duplicate RHS avoided | 60 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.73 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd2592c
```

## CSE common sub-expressions

```
    t1 = (v3314 ^ v3312)
    t2 = (v3318 * v3312)
    t3 = (v3329 >> 0x3c)
    t4 = (v3338 >> 0x20)
    t5 = (v3340 >> (zext<64>(extract<7:0>(v3331)) & 0x3f))
    t6 = (v3356 ^ v3354)
    t7 = (v3360 * v3354)
    t8 = (v3371 >> 0x3c)
    t9 = (v3380 >> 0x20)
   t10 = (v3382 >> (zext<64>(extract<7:0>(v3373)) & 0x3f))
   t11 = (v3347 ^ v3325)
   t12 = (v3396 * v3312)
   t13 = (v3389 ^ v3367)
   t14 = (v3407 * v3354)
   t15 = (v3414 ^ v3403)
   t16 = (v3425 ^ v3418)
   t17 = (v3447 ^ v3434)
   t18 = (v3449 * v3434)
   t19 = (v3460 >> 0x3c)
   t20 = (v3469 >> 0x20)
   t21 = (v3471 >> (zext<64>(extract<7:0>(v3462)) & 0x3f))
   t22 = (v3478 ^ v3456)
   t23 = (v3485 * v3434)
   t24 = (v3492 ^ v3403)
   t25 = (v3514 ^ v3496)
   t26 = (v3516 | v3427)
   t27 = concat(0x0, ((v3580 == 1) ? 0x1 : 0x0))
   t28 = (v3586 ^ v3584)
   t29 = (v3588 * v3584)
   t30 = (v3599 >> 0x3c)
   t31 = (v3608 >> 0x20)
   t32 = (v3610 >> (zext<64>(extract<7:0>(v3601)) & 0x3f))
   t33 = (v3617 ^ v3595)
   t34 = (v3624 * v3584)
   t35 = (v3631 ^ v3403)
   t36 = concat(0x0, ((v3650 == 1) ? 0x1 : 0x0))
   t37 = zext<?>(v3656)
   t38 = (v4287 ^ v4285)
   t39 = (v4291 * v4285)
   t40 = (v4302 >> 0x3c)
   t41 = (v4311 >> 0x20)
   t42 = (v4313 >> (zext<64>(extract<7:0>(v4304)) & 0x3f))
   t43 = (v4320 ^ v4298)
   t44 = (v4327 * v4285)
   t45 = (v4340 ^ v4338)
   t46 = (v4342 * v4338)
   t47 = (v4353 >> 0x3c)
   t48 = (v4362 >> 0x20)
   t49 = (v4364 >> (zext<64>(extract<7:0>(v4355)) & 0x3f))
   t50 = (v4371 ^ v4349)
   t51 = (v4378 * v4338)
   t52 = (v4334 ^ v4385)
   t53 = (v4398 ^ v4396)
   t54 = (v4411 * v4396)
   t55 = (v4422 >> 0x3c)
   t56 = (v4431 >> 0x20)
   t57 = (v4433 >> (zext<64>(extract<7:0>(v4424)) & 0x3f))
   t58 = (v4447 ^ v4389)
   t59 = (v4440 ^ v4418)
   t60 = (v4456 * v4396)
   t61 = (v4463 ^ v4385)
   t62 = (v4485 ^ v4467)
   t63 = (v4487 | v4449)
   t64 = (v4503 ^ v4501)
   t65 = (v4505 * v4501)
   t66 = (v4516 >> 0x3c)
   t67 = (v4525 >> 0x20)
   t68 = (v4527 >> (zext<64>(extract<7:0>(v4518)) & 0x3f))
   t69 = (v4534 ^ v4512)
   t70 = (v4541 * v4501)
   t71 = (v4548 ^ v4385)
   t72 = (v4559 ^ v4552)
   t73 = (v4561 | v4494)
   t74 = concat(0x0, ((v4582 == 1) ? 0x1 : 0x0))
   t75 = zext<?>(v4588)
   t76 = (v4613 ^ v4611)
   t77 = (v4615 * v4611)
   t78 = (v4626 >> 0x3c)
   t79 = (v4635 >> 0x20)
   t80 = (v4637 >> (zext<64>(extract<7:0>(v4628)) & 0x3f))
   t81 = (v4644 ^ v4622)
   t82 = (v4660 ^ v4658)
   t83 = (v4662 * v4658)
   t84 = (v4673 >> 0x3c)
   t85 = (v4682 >> 0x20)
   t86 = (v4684 >> (zext<64>(extract<7:0>(v4675)) & 0x3f))
   t87 = (v4651 * v4611)
   t88 = (v4691 ^ v4669)
   t89 = (v4702 * v4658)
   t90 = (v4709 ^ v4698)
   t91 = concat(0x0, ((v4759 == 1) ? 0x1 : 0x0))
   t92 = (v4776 ^ v4763)
   t93 = (v4778 * v4763)
   t94 = (v4789 >> 0x3c)
   t95 = (v4798 >> 0x20)
   t96 = (v4800 >> (zext<64>(extract<7:0>(v4791)) & 0x3f))
   t97 = (v4807 ^ v4785)
   t98 = (v4814 * v4763)
   t99 = (v4821 ^ v4698)
  t100 = concat(0x0, ((v4858 == 1) ? 0x1 : 0x0))
  t101 = (v4607 ^ v4862)
  t102 = (v4864 * v4862)
  t103 = (v4875 >> 0x3c)
  t104 = (v4884 >> 0x20)
  t105 = (v4886 >> (zext<64>(extract<7:0>(v4877)) & 0x3f))
  t106 = (v4893 ^ v4871)
  t107 = (v4900 * v4862)
  t108 = zext<?>(v4911)
  t109 = concat(extract<63:8>(v4912), (((v4759 == 1) ? 0x1 : 0x0) & ((v4858 == 1) ? 0x1 : 0x0)))
  t110 = concat(extract<63:8>(v4912), ((((v4759 == 1) ? 0x1 : 0x0) & ((v4858 == 1) ? 0x1 : 0x0)) & 0x1))
  t111 = (v4907 ^ v4698)
  t112 = concat(0x0, ((v4950 == 1) ? 0x1 : 0x0))
  t113 = zext<?>(v4968)
  t114 = zext<?>(v4971)
  t115 = (v5046 + v5027)
  t116 = (v5067 | v4952)
  t117 = (v5087 | v4979)
  t118 = (v5100 | v5069)
  t119 = (v5261 * v5221)
  t120 = (v5288 * v5286)
  t121 = (v5290 + v5282)
  t122 = (v5302 | v5001)
  t123 = (v5335 * v5304)
  t124 = (v5341 + v5337)
  t125 = zext<?>(v5353)
  t126 = zext<?>(v5363)
  t127 = zext<?>(v5371)
  t128 = (v5426 | v5401)
  t129 = (v5440 * v5433)
  t130 = (v5448 * v5446)
  t131 = (v5469 + v2055)
  t132 = (v5351 * v2057)
  t133 = (v5534 + v5294)
  t134 = (v5555 + v5027)
  t135 = (v5576 + v5450)
  t136 = ((v5597 + v5442) + zext<?>(v5580))
  t137 = (v5882 | v5322)
  t138 = (v5909 * v5902)
  t139 = (v5917 ^ v5915)
  t140 = (v5919 * v5915)
  t141 = (v5930 >> 0x3c)
  t142 = (v5939 >> 0x20)
  t143 = (v5941 >> (zext<64>(extract<7:0>(v5932)) & 0x3f))
  t144 = (v5955 + v5911)
  t145 = (v5957 * v5645)
  t146 = (v5948 ^ v5926)
  t147 = (v5969 * v5915)
  t148 = (v5976 ^ v3403)
  t149 = (v5987 + v5980)
  t150 = (v5989 * v5241)
  t151 = (v6001 - v5997)
  t152 = (v6025 ^ v6023)
  t153 = (v6027 * v6023)
  t154 = (v6038 >> 0x3c)
  t155 = (v6047 >> 0x20)
  t156 = (v6049 >> (zext<64>(extract<7:0>(v6040)) & 0x3f))
  t157 = (v6056 ^ v6034)
  t158 = (v6063 * v6023)
  t159 = (v6070 ^ v4385)
  t160 = (v6092 - v6015)
  t161 = (v6074 - v6015)
  t162 = (v6106 - v6102)
  t163 = (v6124 ^ v6122)
  t164 = (v6126 * v6122)
  t165 = (v6137 >> 0x3c)
  t166 = (v6146 >> 0x20)
  t167 = (v6148 >> (zext<64>(extract<7:0>(v6139)) & 0x3f))
  t168 = (v6162 + v6114)
  t169 = (v6155 ^ v6133)
  t170 = (v6172 * v6122)
  t171 = (v6179 ^ v4698)
  t172 = (v6164 * v4589)
  t173 = (v6102 + v6190)
  t174 = (v6194 + v6015)
  t175 = (v6204 - v6196)
  t176 = (v6218 - v6015)
  t177 = (v6220 - v6102)
  t178 = (v6228 - v6190)
  t179 = (v6236 - v6214)
  t180 = (v6292 + v6244)
  t181 = (v6313 - v6015)
  t182 = (v6320 - v6102)
  t183 = (v6328 - v6190)
  t184 = (v6294 * v4972)
  t185 = (v6336 - v6214)
  t186 = (v6348 - v6344)
  t187 = (v6364 + v6356)
  t188 = (v6196 + v5760)
  t189 = (v6374 + v6214)
  t190 = (v6382 + v6344)
  t191 = (v6390 + v6404)
  t192 = (v6406 + v6400)
  t193 = (v6537 | v6539)
  t194 = (v6559 * v6541)
  t195 = (v6497 - v6561)
  t196 = (v6561 + v6507)
  t197 = (v6577 + v6573)
  t198 = (v6634 * v5263)
  t199 = (v6641 + v6630)
  t200 = (v6653 * v6539)
  t201 = (v6645 + v6655)
  t202 = (v5294 + v6669)
  t203 = (v6671 - v6655)
  t204 = (v6687 + v6661)
  t205 = (v6738 * v6742)
  t206 = (v6744 + v6714)
  t207 = (v6669 - v6769)
  t208 = (v6784 + v6776)
  t209 = (v6535 | v6742)
  t210 = (v6786 * v6804)
  t211 = (v6796 + v6822)
  t212 = (v6956 + v6944)
  t213 = (v6958 + v6938)
  t214 = (v6974 * v6659)
  t215 = -(v6982)
  t216 = (v7153 + v6982)
  t217 = (v7177 + v7169)
  t218 = (v7179 + v7189)
  t219 = (v7356 + v5980)
  t220 = (v7358 * v7387)
  t221 = (v7393 + v7389)
  t222 = (v7397 - v7395)
  t223 = (v7379 + v7399)
  t224 = (v7421 * v7387)
  t225 = (v7427 + v7423)
  t226 = (v7443 * v5473)
  t227 = (v7450 + v6714)
  t228 = (v7558 * v5557)
  t229 = (v7560 + v7564)
  t230 = (v7638 * (v5812 + v6433))
  t231 = (v7644 - v7640)
  t232 = (v7640 + v7564)
  t233 = (v7654 + v7662)
  t234 = (v7687 - v7694)
  t235 = (v7710 + v7702)
  t236 = (v6183 - v7720)
  t237 = (v7712 * v7736)
  t238 = (v7694 + v7738)
  t239 = (v7728 - v7738)
  t240 = (v7758 - v7742)
  t241 = (v7750 - v7770)
  t242 = (v7782 + v7774)
  t243 = (v7770 + v7742)
  t244 = (v7800 + v7792)
  t245 = (v7784 * v7810)
  t246 = (v7802 + v7812)
  t247 = (v7843 + v6074)
  t248 = (v7851 * v4589)
  t249 = (v7865 - v7859)
  t250 = (v7875 - v7873)
  t251 = (v7891 + v7883)
  t252 = (v7901 * v3657)
  t253 = (v7903 + v7873)
  t254 = (v7927 + v7859)
  t255 = (v7943 + v7935)
  t256 = (v7945 + v7953)
  t257 = (v8018 + v8010)
  t258 = (v8020 * v7736)
  t259 = (v8010 - v8028)
  t260 = (v8040 + v8032)
  t261 = (v8032 - v8050)
  t262 = (v8062 + v8054)
  t263 = (v8064 + 0x5c36d)
  t264 = (v8072 * v7810)
  t265 = (v8054 - v8080)
  t266 = (v8092 + v8084)
  t267 = (v8106 + v8028)
  t268 = (v8114 + v8050)
  t269 = (v8122 + v8080)
  t270 = (v8130 + v8102)
  t271 = (v8146 + v8138)
  t272 = (v8148 + v6414)
  t273 = (v8330 * v8328)
  t274 = (v8336 >> 0x20)
  t275 = (v8345 >> 0x3c)
  t276 = (v8338 >> (zext<64>(extract<7:0>(v8347)) & 0x3f))
  t277 = (v8354 ^ v8332)
  t278 = (v8363 * v8328)
  t279 = (v8370 ^ v8324)
  t280 = (v8326 << 0x30)
  t281 = (v8381 | v8220)
  t282 = (v8395 * v8374)
  t283 = -(v8397)
  t284 = (v8413 * v8374)
  t285 = (v8419 ^ v8324)
  t286 = (v8421 ^ v8415)
  t287 = (v8435 * v8374)
  t288 = (v8441 - v8437)
  t289 = extract<63:56>(v2048)
  t290 = extract<55:48>(v2048)
  t291 = extract<47:40>(v2048)
  t292 = extract<39:32>(v2048)
  t293 = extract<31:24>(v2048)
  t294 = extract<23:16>(v2048)
  t295 = extract<15:8>(v2048)
  t296 = extract<63:56>(v2050)
  t297 = extract<55:48>(v2050)
  t298 = extract<47:40>(v2050)
  t299 = extract<39:32>(v2050)
  t300 = extract<31:24>(v2050)
  t301 = extract<23:16>(v2050)
  t302 = extract<15:8>(v2050)
  t303 = extract<63:56>(v2054)
  t304 = extract<55:48>(v2054)
  t305 = extract<47:40>(v2054)
  t306 = extract<39:32>(v2054)
  t307 = extract<31:24>(v2054)
  t308 = extract<23:16>(v2054)
  t309 = extract<15:8>(v2054)
  t310 = extract<63:56>(v2058)
  t311 = extract<55:48>(v2058)
  t312 = extract<47:40>(v2058)
  t313 = extract<39:32>(v2058)
  t314 = extract<31:24>(v2058)
  t315 = extract<23:16>(v2058)
  t316 = extract<15:8>(v2058)
  t317 = extract<63:56>(v2056)
  t318 = extract<55:48>(v2056)
  t319 = extract<47:40>(v2056)
  t320 = extract<39:32>(v2056)
  t321 = extract<31:24>(v2056)
  t322 = extract<23:16>(v2056)
  t323 = extract<15:8>(v2056)
  t324 = extract<63:56>(v2051)
  t325 = extract<55:48>(v2051)
  t326 = extract<47:40>(v2051)
  t327 = extract<39:32>(v2051)
  t328 = extract<31:24>(v2051)
  t329 = extract<23:16>(v2051)
  t330 = extract<15:8>(v2051)
  t331 = extract<63:56>(v2053)
  t332 = extract<55:48>(v2053)
  t333 = extract<47:40>(v2053)
  t334 = extract<39:32>(v2053)
  t335 = extract<31:24>(v2053)
  t336 = extract<23:16>(v2053)
  t337 = extract<15:8>(v2053)
  t338 = extract<63:56>(v2055)
  t339 = extract<55:48>(v2055)
  t340 = extract<47:40>(v2055)
  t341 = extract<39:32>(v2055)
  t342 = extract<31:24>(v2055)
  t343 = extract<23:16>(v2055)
  t344 = extract<15:8>(v2055)
  t345 = extract<63:56>(v2057)
  t346 = extract<55:48>(v2057)
  t347 = extract<47:40>(v2057)
  t348 = extract<39:32>(v2057)
  t349 = extract<31:24>(v2057)
  t350 = extract<23:16>(v2057)
  t351 = extract<15:8>(v2057)
  t352 = extract<63:56>(v2403)
  t353 = extract<55:48>(v2403)
  t354 = extract<47:40>(v2403)
  t355 = extract<39:32>(v2403)
  t356 = extract<31:24>(v2403)
  t357 = extract<23:16>(v2403)
  t358 = extract<15:8>(v2403)
  t359 = extract<63:56>(v2059)
  t360 = extract<55:48>(v2059)
  t361 = extract<47:40>(v2059)
  t362 = extract<39:32>(v2059)
  t363 = extract<31:24>(v2059)
  t364 = extract<23:16>(v2059)
  t365 = extract<15:8>(v2059)
  t366 = extract<63:56>(v2049)
  t367 = extract<55:48>(v2049)
  t368 = extract<47:40>(v2049)
  t369 = extract<39:32>(v2049)
  t370 = extract<31:24>(v2049)
  t371 = extract<23:16>(v2049)
  t372 = extract<15:8>(v2049)
  t373 = extract<63:56>(v3358)
  t374 = extract<55:48>(v3358)
  t375 = extract<47:40>(v3358)
  t376 = extract<39:32>(v3358)
  t377 = extract<31:24>(v3358)
  t378 = extract<23:16>(v3358)
  t379 = extract<15:8>(v3358)
  t380 = extract<63:56>(v3403)
  t381 = extract<55:48>(v3403)
  t382 = extract<47:40>(v3403)
  t383 = extract<39:32>(v3403)
  t384 = extract<31:24>(v3403)
  t385 = extract<23:16>(v3403)
  t386 = extract<15:8>(v3403)
  t387 = (v3635 - v3642)
  t388 = (extract<31:0>(v3654) & extract<31:0>(v3582))
  t389 = extract<63:56>(v3657)
  t390 = extract<55:48>(v3657)
  t391 = extract<47:40>(v3657)
  t392 = extract<39:32>(v3657)
  t393 = extract<31:24>(v3656)
  t394 = extract<23:16>(v3656)
  t395 = extract<15:8>(v3656)
  t396 = extract<63:56>(v4289)
  t397 = extract<55:48>(v4289)
  t398 = extract<47:40>(v4289)
  t399 = extract<39:32>(v4289)
  t400 = extract<31:24>(v4289)
  t401 = extract<23:16>(v4289)
  t402 = extract<15:8>(v4289)
  t403 = extract<63:56>(v4385)
  t404 = extract<55:48>(v4385)
  t405 = extract<47:40>(v4385)
  t406 = extract<39:32>(v4385)
  t407 = extract<31:24>(v4385)
  t408 = extract<23:16>(v4385)
  t409 = extract<15:8>(v4385)
  t410 = (extract<31:0>(v4586) & 0x1)
  t411 = extract<63:56>(v4589)
  t412 = extract<55:48>(v4589)
  t413 = extract<47:40>(v4589)
  t414 = extract<39:32>(v4589)
  t415 = extract<31:24>(v4588)
  t416 = extract<23:16>(v4588)
  t417 = extract<15:8>(v4588)
  t418 = (v4737 - v4744)
  t419 = extract<63:56>(v4607)
  t420 = extract<55:48>(v4607)
  t421 = extract<47:40>(v4607)
  t422 = extract<39:32>(v4607)
  t423 = extract<31:24>(v4607)
  t424 = extract<23:16>(v4607)
  t425 = extract<15:8>(v4607)
  t426 = extract<63:56>(v4698)
  t427 = extract<55:48>(v4698)
  t428 = extract<47:40>(v4698)
  t429 = extract<39:32>(v4698)
  t430 = extract<31:24>(v4698)
  t431 = extract<23:16>(v4698)
  t432 = extract<15:8>(v4698)
  t433 = (v4825 - v4843)
  t434 = extract<31:0>(v4761)
  t435 = (v4928 - v4935)
  t436 = ((((v4759 == 1) ? 0x1 : 0x0) & ((v4858 == 1) ? 0x1 : 0x0)) & 0x1)
  t437 = zext<?>(v4967)
  t438 = (v4968 & extract<31:0>(v4965))
  t439 = extract<63:56>(v4972)
  t440 = extract<55:48>(v4972)
  t441 = extract<47:40>(v4972)
  t442 = extract<39:32>(v4972)
  t443 = extract<31:24>(v4971)
  t444 = extract<23:16>(v4971)
  t445 = extract<15:8>(v4971)
  t446 = extract<63:56>(v5048)
  t447 = extract<55:48>(v5048)
  t448 = extract<47:40>(v5048)
  t449 = extract<39:32>(v5048)
  t450 = extract<31:24>(v5048)
  t451 = extract<23:16>(v5048)
  t452 = extract<15:8>(v5048)
  t453 = extract<63:56>(v5069)
  t454 = extract<55:48>(v5069)
  t455 = extract<47:40>(v5069)
  t456 = extract<39:32>(v5069)
  t457 = extract<31:24>(v5069)
  t458 = extract<23:16>(v5069)
  t459 = extract<15:8>(v5069)
  t460 = extract<63:56>(v5107)
  t461 = extract<55:48>(v5107)
  t462 = extract<47:40>(v5107)
  t463 = extract<39:32>(v5107)
  t464 = extract<31:24>(v5107)
  t465 = extract<23:16>(v5107)
  t466 = extract<15:8>(v5107)
  t467 = extract<63:56>(v5243)
  t468 = extract<55:48>(v5243)
  t469 = extract<47:40>(v5243)
  t470 = extract<39:32>(v5243)
  t471 = extract<63:56>(v5263)
  t472 = extract<55:48>(v5263)
  t473 = extract<47:40>(v5263)
  t474 = extract<39:32>(v5263)
  t475 = extract<31:24>(v5263)
  t476 = extract<23:16>(v5263)
  t477 = extract<15:8>(v5263)
  t478 = extract<63:56>(v5304)
  t479 = extract<55:48>(v5304)
  t480 = extract<47:40>(v5304)
  t481 = extract<39:32>(v5304)
  t482 = extract<31:24>(v5304)
  t483 = extract<23:16>(v5304)
  t484 = extract<15:8>(v5304)
  t485 = (extract<31:0>(v4860) & extract<31:0>(v4761))
  t486 = (extract<31:0>(v4965) & 0x1)
  t487 = (v5353 & v5363)
  t488 = extract<63:56>(v5473)
  t489 = extract<55:48>(v5473)
  t490 = extract<47:40>(v5473)
  t491 = extract<39:32>(v5473)
  t492 = extract<31:24>(v5473)
  t493 = extract<23:16>(v5473)
  t494 = extract<15:8>(v5473)
  t495 = extract<63:56>(v5492)
  t496 = extract<55:48>(v5492)
  t497 = extract<47:40>(v5492)
  t498 = extract<39:32>(v5492)
  t499 = extract<31:24>(v5492)
  t500 = extract<23:16>(v5492)
  t501 = extract<15:8>(v5492)
  t502 = extract<63:56>(v5536)
  t503 = extract<55:48>(v5536)
  t504 = extract<47:40>(v5536)
  t505 = extract<39:32>(v5536)
  t506 = extract<31:24>(v5536)
  t507 = extract<23:16>(v5536)
  t508 = extract<15:8>(v5536)
  t509 = extract<63:56>(v5557)
  t510 = extract<55:48>(v5557)
  t511 = extract<47:40>(v5557)
  t512 = extract<39:32>(v5557)
  t513 = extract<31:24>(v5557)
  t514 = extract<23:16>(v5557)
  t515 = extract<15:8>(v5557)
  t516 = extract<63:56>(v5578)
  t517 = extract<55:48>(v5578)
  t518 = extract<47:40>(v5578)
  t519 = extract<39:32>(v5578)
  t520 = extract<31:24>(v5578)
  t521 = extract<23:16>(v5578)
  t522 = extract<15:8>(v5578)
  t523 = extract<63:56>(v5599)
  t524 = extract<55:48>(v5599)
  t525 = extract<47:40>(v5599)
  t526 = extract<39:32>(v5599)
  t527 = extract<31:24>(v5599)
  t528 = extract<23:16>(v5599)
  t529 = extract<15:8>(v5599)
  t530 = extract<63:56>(v5773)
  t531 = extract<55:48>(v5773)
  t532 = extract<47:40>(v5773)
  t533 = extract<39:32>(v5773)
  t534 = extract<31:24>(v5773)
  t535 = extract<23:16>(v5773)
  t536 = extract<15:8>(v5773)
  t537 = extract<63:56>(v5812)
  t538 = extract<55:48>(v5812)
  t539 = extract<47:40>(v5812)
  t540 = extract<39:32>(v5812)
  t541 = extract<31:24>(v5812)
  t542 = extract<23:16>(v5812)
  t543 = extract<15:8>(v5812)
  t544 = extract<63:56>(v5884)
  t545 = extract<55:48>(v5884)
  t546 = extract<47:40>(v5884)
  t547 = extract<39:32>(v5884)
  t548 = extract<31:24>(v5884)
  t549 = extract<23:16>(v5884)
  t550 = extract<15:8>(v5884)
  t551 = extract<63:56>(v6074)
  t552 = extract<55:48>(v6074)
  t553 = extract<47:40>(v6074)
  t554 = extract<39:32>(v6074)
  t555 = extract<31:24>(v6074)
  t556 = extract<23:16>(v6074)
  t557 = extract<15:8>(v6074)
  t558 = extract<63:56>(v6414)
  t559 = extract<55:48>(v6414)
  t560 = extract<47:40>(v6414)
  t561 = extract<39:32>(v6414)
  t562 = extract<31:24>(v6414)
  t563 = extract<23:16>(v6414)
  t564 = extract<15:8>(v6414)
  t565 = extract<63:56>((v5812 + v6433))
  t566 = extract<55:48>((v5812 + v6433))
  t567 = extract<47:40>((v5812 + v6433))
  t568 = extract<39:32>((v5812 + v6433))
  t569 = extract<31:24>((v5812 + v6433))
  t570 = extract<23:16>((v5812 + v6433))
  t571 = extract<15:8>((v5812 + v6433))
  t572 = (v5812 + v6433)
  t573 = extract<63:56>(v6541)
  t574 = extract<55:48>(v6541)
  t575 = extract<47:40>(v6541)
  t576 = extract<39:32>(v6541)
  t577 = extract<31:24>(v6541)
  t578 = extract<23:16>(v6541)
  t579 = extract<15:8>(v6541)
  t580 = extract<63:56>(v6585)
  t581 = extract<55:48>(v6585)
  t582 = extract<47:40>(v6585)
  t583 = extract<39:32>(v6585)
  t584 = extract<31:24>(v6585)
  t585 = extract<23:16>(v6585)
  t586 = extract<15:8>(v6585)
  t587 = extract<63:56>(v6691)
  t588 = extract<55:48>(v6691)
  t589 = extract<47:40>(v6691)
  t590 = extract<39:32>(v6691)
  t591 = extract<31:24>(v6691)
  t592 = extract<23:16>(v6691)
  t593 = extract<15:8>(v6691)
  t594 = extract<63:56>(v6748)
  t595 = extract<55:48>(v6748)
  t596 = extract<47:40>(v6748)
  t597 = extract<39:32>(v6748)
  t598 = extract<31:24>(v6748)
  t599 = extract<23:16>(v6748)
  t600 = extract<15:8>(v6748)
  t601 = extract<63:56>(v6804)
  t602 = extract<55:48>(v6804)
  t603 = extract<47:40>(v6804)
  t604 = extract<39:32>(v6804)
  t605 = extract<31:24>(v6804)
  t606 = extract<23:16>(v6804)
  t607 = extract<15:8>(v6804)
  t608 = extract<63:56>(v6826)
  t609 = extract<55:48>(v6826)
  t610 = extract<47:40>(v6826)
  t611 = extract<39:32>(v6826)
  t612 = extract<31:24>(v6826)
  t613 = extract<23:16>(v6826)
  t614 = extract<15:8>(v6826)
  t615 = extract<63:56>(v5965)
  t616 = extract<55:48>(v5965)
  t617 = extract<47:40>(v5965)
  t618 = extract<39:32>(v5965)
  t619 = extract<31:24>(v5965)
  t620 = extract<23:16>(v5965)
  t621 = extract<15:8>(v5965)
  t622 = extract<63:56>(v7193)
  t623 = extract<55:48>(v7193)
  t624 = extract<47:40>(v7193)
  t625 = extract<39:32>(v7193)
  t626 = extract<31:24>(v7193)
  t627 = extract<23:16>(v7193)
  t628 = extract<15:8>(v7193)
  t629 = extract<63:56>(v7454)
  t630 = extract<55:48>(v7454)
  t631 = extract<47:40>(v7454)
  t632 = extract<39:32>(v7454)
  t633 = extract<31:24>(v7454)
  t634 = extract<23:16>(v7454)
  t635 = extract<15:8>(v7454)
  t636 = extract<63:56>(v7473)
  t637 = extract<55:48>(v7473)
  t638 = extract<47:40>(v7473)
  t639 = extract<39:32>(v7473)
  t640 = extract<31:24>(v7473)
  t641 = extract<23:16>(v7473)
  t642 = extract<15:8>(v7473)
  t643 = extract<63:56>(v7566)
  t644 = extract<55:48>(v7566)
  t645 = extract<47:40>(v7566)
  t646 = extract<39:32>(v7566)
  t647 = extract<31:24>(v7566)
  t648 = extract<23:16>(v7566)
  t649 = extract<15:8>(v7566)
  t650 = extract<63:56>(v7666)
  t651 = extract<55:48>(v7666)
  t652 = extract<47:40>(v7666)
  t653 = extract<39:32>(v7666)
  t654 = extract<31:24>(v7666)
  t655 = extract<23:16>(v7666)
  t656 = extract<15:8>(v7666)
  t657 = extract<63:56>(v7816)
  t658 = extract<55:48>(v7816)
  t659 = extract<47:40>(v7816)
  t660 = extract<39:32>(v7816)
  t661 = extract<31:24>(v7816)
  t662 = extract<23:16>(v7816)
  t663 = extract<15:8>(v7816)
  t664 = extract<63:56>(v7957)
  t665 = extract<55:48>(v7957)
  t666 = extract<47:40>(v7957)
  t667 = extract<39:32>(v7957)
  t668 = extract<31:24>(v7957)
  t669 = extract<23:16>(v7957)
  t670 = extract<15:8>(v7957)
  t671 = extract<63:56>(v8202)
  t672 = extract<55:48>(v8202)
  t673 = extract<47:40>(v8202)
  t674 = extract<39:32>(v8202)
  t675 = extract<31:24>(v8202)
  t676 = extract<23:16>(v8202)
  t677 = extract<15:8>(v8202)
  t678 = extract<63:56>(v8210)
  t679 = extract<55:48>(v8210)
  t680 = extract<47:40>(v8210)
  t681 = extract<39:32>(v8210)
  t682 = extract<31:24>(v8210)
  t683 = extract<23:16>(v8210)
  t684 = extract<15:8>(v8210)
  t685 = extract<63:56>(v8242)
  t686 = extract<55:48>(v8242)
  t687 = extract<47:40>(v8242)
  t688 = extract<39:32>(v8242)
  t689 = extract<31:24>(v8242)
  t690 = extract<23:16>(v8242)
  t691 = extract<15:8>(v8242)
  t692 = extract<63:56>(v8240)
  t693 = extract<55:48>(v8240)
  t694 = extract<47:40>(v8240)
  t695 = extract<39:32>(v8240)
  t696 = extract<31:24>(v8240)
  t697 = extract<23:16>(v8240)
  t698 = extract<15:8>(v8240)
  t699 = extract<7:0>(v8388)
  t700 = (0x2 * extract<7:0>(v8388))
  t701 = (0x3 * extract<7:0>(v8388))
  t702 = (0x4 * extract<7:0>(v8388))
  t703 = (0x5 * extract<7:0>(v8388))
  t704 = (0x6 * extract<7:0>(v8388))
  t705 = (0x7 * extract<7:0>(v8388))
  t706 = (0x8 * extract<7:0>(v8388))
  t707 = (0x9 * extract<7:0>(v8388))
  t708 = (0xa * extract<7:0>(v8388))
  t709 = (0xb * extract<7:0>(v8388))
  t710 = (0xc * extract<7:0>(v8388))
  t711 = (0xd * extract<7:0>(v8388))
  t712 = (0xe * extract<7:0>(v8388))
  t713 = (0xf * extract<7:0>(v8388))
  t714 = (0x10 * extract<7:0>(v8388))
  t715 = (0x11 * extract<7:0>(v8388))
  t716 = (0x12 * extract<7:0>(v8388))
  t717 = (0x13 * extract<7:0>(v8388))
  t718 = (0x14 * extract<7:0>(v8388))
  t719 = (0x15 * extract<7:0>(v8388))
  t720 = (0x16 * extract<7:0>(v8388))
  t721 = (0x17 * extract<7:0>(v8388))
  t722 = (0x18 * extract<7:0>(v8388))
  t723 = (0x19 * extract<7:0>(v8388))
  t724 = (0x1a * extract<7:0>(v8388))
  t725 = (0x1b * extract<7:0>(v8388))
  t726 = (0x1c * extract<7:0>(v8388))
  t727 = (0x1d * extract<7:0>(v8388))
  t728 = (0x1e * extract<7:0>(v8388))
  t729 = (0x1f * extract<7:0>(v8388))
  t730 = (0x20 * extract<7:0>(v8388))
  t731 = (0x21 * extract<7:0>(v8388))
  t732 = (0x22 * extract<7:0>(v8388))
  t733 = (0x23 * extract<7:0>(v8388))
  t734 = (0x24 * extract<7:0>(v8388))
  t735 = (0x25 * extract<7:0>(v8388))
  t736 = (0x26 * extract<7:0>(v8388))
  t737 = (0x27 * extract<7:0>(v8388))
  t738 = (0x28 * extract<7:0>(v8388))
  t739 = (0x29 * extract<7:0>(v8388))
  t740 = (0x2a * extract<7:0>(v8388))
  t741 = (0x2b * extract<7:0>(v8388))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1401b8020: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14173a9b1: mov rbp, rsp
    rbp = v2770;

    // 0x14173a9bb: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x14173a9ca: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2406;

    // 0x14173a9d9: mov rdi, qword ptr [r12 + 0x198]
    rdi = v2731;

    // 0x14173aa4f: mov rsi, rax
    rsi = v2939;

    // 0x14173aa52: mov r9, rax
    r9 = v2939;

    // 0x14173aa55: xor rsi, rdx
    rsi = v2941;

    // 0x14173aa5c: mov rcx, rsi
    rcx = v2954;

    // 0x14173aa63: mov rax, rsi
    rax = v2954;

    // 0x14173aa77: mov r8, r9
    r8 = v2945;

    // 0x14173aa7a: mov r11, r9
    r11 = v2945;

    // 0x14173aa7d: xor r8, rdi
    r8 = v2983;

    // 0x14173aa84: mov rcx, r8
    rcx = v2996;

    // 0x14173aa8b: mov r9, r8
    r9 = v2996;

    // 0x14173aaaa: mov rdx, rbx
    rdx = v2891;

    // 0x14173aab0: mov r13, rdx
    r13 = v3051;

    // 0x14173aae2: mov rdx, r11
    rdx = v2987;

    // 0x14173aae5: xor rdx, rax
    rdx = v3107;

    // 0x14173aaec: mov rcx, rdx
    rcx = v3129;

    // 0x14173aaf3: mov rsi, rdx
    rsi = v3129;

    // 0x14173ab2c: mov rdx, r11
    rdx = v2987;

    // 0x14173ab2f: xor rdx, rax
    rdx = v3215;

    // 0x14173ab36: mov rcx, rdx
    rcx = v3226;

    // 0x14173ab3d: mov rdi, rdx
    rdi = v3226;

    // 0x14173ab6b: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2054;

    // 0x14173ab7a: mov rdx, rcx
    rdx = v3310;

    // 0x14173ab7d: mov r9, rcx
    r9 = v3310;

    // 0x14173ab80: xor rdx, rax
    rdx = t1;

    // 0x14173ab83: imul rdx, rax
    rdx = t2;

    // 0x14173ab87: mov rcx, rdx
    rcx = v3325;

    // 0x14173ab8a: shr rcx, 0x3c
    rcx = t3;

    // 0x14173ab8e: mov r11, rdx
    r11 = v3325;

    // 0x14173ab91: shr r11, 0x20
    r11 = t4;

    // 0x14173ab95: shr r11, cl
    r11 = t5;

    // 0x14173aba2: mov r8, r9
    r8 = v3316;

    // 0x14173aba5: mov rbx, r9
    rbx = v3316;

    // 0x14173aba8: xor r8, rdi
    r8 = t6;

    // 0x14173abab: imul r8, rdi
    r8 = t7;

    // 0x14173abaf: mov rcx, r8
    rcx = v3367;

    // 0x14173abb2: shr rcx, 0x3c
    rcx = t8;

    // 0x14173abb6: mov r9, r8
    r9 = v3367;

    // 0x14173abb9: shr r9, 0x20
    r9 = t9;

    // 0x14173abbd: shr r9, cl
    r9 = t10;

    // 0x14173abc0: xor r11, rdx
    r11 = t11;

    // 0x14173abc3: imul r11, rax
    r11 = t12;

    // 0x14173abc7: xor r9, r8
    r9 = t13;

    // 0x14173abca: imul r9, rdi
    r9 = t14;

    // 0x14173abce: xor r9, r11
    r9 = t15;

    // 0x14173abdb: xor rdx, r9
    rdx = t16;

    // 0x14173abec: mov rdi, rbx
    rdi = v3358;

    // 0x14173abef: xor rdi, rax
    rdi = t17;

    // 0x14173abf2: imul rdi, rax
    rdi = t18;

    // 0x14173abf6: mov rcx, rdi
    rcx = v3456;

    // 0x14173abf9: shr rcx, 0x3c
    rcx = t19;

    // 0x14173abfd: mov r8, rdi
    r8 = v3456;

    // 0x14173ac00: shr r8, 0x20
    r8 = t20;

    // 0x14173ac04: shr r8, cl
    r8 = t21;

    // 0x14173ac07: xor r8, rdi
    r8 = t22;

    // 0x14173ac0a: imul r8, rax
    r8 = t23;

    // 0x14173ac0e: xor r8, r11
    r8 = t24;

    // 0x14173ac1f: xor rcx, r8
    rcx = t25;

    // 0x14173ac29: imul r14, rsi
    r14 = v2931;

    // 0x14173ac30: imul r14, r15
    r14 = v3545;

    // 0x14173ac3a: or rcx, rdx
    rcx = t26;

    // 0x14173ac3d: sete al
    rax = t27;

    // 0x14173ac4a: mov rdi, rbx
    rdi = v3358;

    // 0x14173ac4d: xor rdi, rdx
    rdi = t28;

    // 0x14173ac50: imul rdi, rdx
    rdi = t29;

    // 0x14173ac54: mov rcx, rdi
    rcx = v3595;

    // 0x14173ac57: shr rcx, 0x3c
    rcx = t30;

    // 0x14173ac5b: mov r8, rdi
    r8 = v3595;

    // 0x14173ac5e: shr r8, 0x20
    r8 = t31;

    // 0x14173ac62: shr r8, cl
    r8 = t32;

    // 0x14173ac65: xor r8, rdi
    r8 = t33;

    // 0x14173ac68: imul r8, rdx
    r8 = t34;

    // 0x14173ac6c: xor r8, r11
    r8 = t35;

    // 0x14173ac81: sete cl
    rcx = t36;

    // 0x14173ac84: and ecx, eax
    rcx = t37;

    // 0x14173acb3: add rdx, r10
    rdx = v3694;

    // 0x14173acbb: sub rax, r10
    rax = v3704;

    // 0x14173acee: mov r9, r10
    r9 = v3692;

    // 0x14173acf1: mov rbx, r10
    rbx = v3692;

    // 0x14173acf4: xor r9, r8
    r9 = v3775;

    // 0x14173acfb: mov rcx, r9
    rcx = v3788;

    // 0x14173ad02: mov rdi, r9
    rdi = v3788;

    // 0x14173ad16: mov r11, rbx
    r11 = v3779;

    // 0x14173ad19: xor r11, r10
    r11 = v3817;

    // 0x14173ad20: mov rcx, r11
    rcx = v3828;

    // 0x14173ad27: mov rax, r11
    rax = v3828;

    // 0x14173ad68: mov r8, rbx
    r8 = v3779;

    // 0x14173ad6b: xor r8, rdi
    r8 = v3902;

    // 0x14173ad72: mov rcx, r8
    rcx = v3924;

    // 0x14173ad79: mov r9, r8
    r9 = v3924;

    // 0x14173adac: mov r8, rbx
    r8 = v3779;

    // 0x14173adaf: xor r8, rdi
    r8 = v3987;

    // 0x14173adb6: mov rcx, r8
    rcx = v3998;

    // 0x14173adbd: mov r9, r8
    r9 = v3998;

    // 0x14173adf2: imul rsi, rdx
    rsi = v3696;

    // 0x14173ae65: mov r13, qword ptr [rbp - 0x98]
    r13 = v2818;

    // 0x14173ae72: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x14173ae84: mov r9, rcx
    r9 = v4283;

    // 0x14173ae87: mov r10, rcx
    r10 = v4283;

    // 0x14173ae8a: xor r9, r8
    r9 = t38;

    // 0x14173ae8d: imul r9, r8
    r9 = t39;

    // 0x14173ae91: mov rcx, r9
    rcx = v4298;

    // 0x14173ae94: shr rcx, 0x3c
    rcx = t40;

    // 0x14173ae98: mov rdi, r9
    rdi = v4298;

    // 0x14173ae9b: shr rdi, 0x20
    rdi = t41;

    // 0x14173ae9f: shr rdi, cl
    rdi = t42;

    // 0x14173aea2: xor rdi, r9
    rdi = t43;

    // 0x14173aea5: imul rdi, r8
    rdi = t44;

    // 0x14173aeb3: mov r9, r10
    r9 = v4289;

    // 0x14173aeb6: xor r9, r8
    r9 = t45;

    // 0x14173aeb9: imul r9, r8
    r9 = t46;

    // 0x14173aebd: mov rcx, r9
    rcx = v4349;

    // 0x14173aec0: shr rcx, 0x3c
    rcx = t47;

    // 0x14173aec4: mov rax, r9
    rax = v4349;

    // 0x14173aec7: shr rax, 0x20
    rax = t48;

    // 0x14173aecb: shr rax, cl
    rax = t49;

    // 0x14173aece: xor rax, r9
    rax = t50;

    // 0x14173aed1: imul rax, r8
    rax = t51;

    // 0x14173aed5: xor rdi, rax
    rdi = t52;

    // 0x14173aee2: mov r9, r10
    r9 = v4289;

    // 0x14173aeec: xor r9, r8
    r9 = t53;

    // 0x14173aeef: imul r9, r8
    r9 = t54;

    // 0x14173aef3: mov rcx, r9
    rcx = v4418;

    // 0x14173aef6: shr rcx, 0x3c
    rcx = t55;

    // 0x14173aefa: mov r11, r9
    r11 = v4418;

    // 0x14173aefd: shr r11, 0x20
    r11 = t56;

    // 0x14173af01: shr r11, cl
    r11 = t57;

    // 0x14173af0e: xor rcx, rdi
    rcx = t58;

    // 0x14173af11: xor r11, r9
    r11 = t59;

    // 0x14173af14: imul r11, r8
    r11 = t60;

    // 0x14173af18: xor r11, rax
    r11 = t61;

    // 0x14173af2c: xor r8, r11
    r8 = t62;

    // 0x14173af2f: or r8, rcx
    r8 = t63;

    // 0x14173af3c: mov r9, r10
    r9 = v4289;

    // 0x14173af3f: xor r9, rdi
    r9 = t64;

    // 0x14173af42: imul r9, rdi
    r9 = t65;

    // 0x14173af46: mov rcx, r9
    rcx = v4512;

    // 0x14173af49: shr rcx, 0x3c
    rcx = t66;

    // 0x14173af4d: mov r11, r9
    r11 = v4512;

    // 0x14173af50: shr r11, 0x20
    r11 = t67;

    // 0x14173af54: shr r11, cl
    r11 = t68;

    // 0x14173af57: xor r11, r9
    r11 = t69;

    // 0x14173af5a: imul r11, rdi
    r11 = t70;

    // 0x14173af5e: xor r11, rax
    r11 = t71;

    // 0x14173af6b: xor rcx, r11
    rcx = t72;

    // 0x14173af73: or rcx, r8
    rcx = t73;

    // 0x14173af7b: sete al
    rax = t74;

    // 0x14173af7e: and eax, edx
    rax = t75;

    // 0x14173af87: mov rax, qword ptr [r12 + 0x158]
    rax = v2059;

    // 0x14173af8f: mov r8, r12
    r8 = v2673;

    // 0x14173af9c: mov r9, rax
    r9 = v4607;

    // 0x14173af9f: xor r9, rdx
    r9 = t76;

    // 0x14173afa2: imul r9, rdx
    r9 = t77;

    // 0x14173afa6: mov rcx, r9
    rcx = v4622;

    // 0x14173afa9: shr rcx, 0x3c
    rcx = t78;

    // 0x14173afad: mov r15, r9
    r15 = v4622;

    // 0x14173afb0: shr r15, 0x20
    r15 = t79;

    // 0x14173afb4: shr r15, cl
    r15 = t80;

    // 0x14173afb7: xor r15, r9
    r15 = t81;

    // 0x14173afc4: mov r11, rax
    r11 = v4607;

    // 0x14173afc7: xor r11, r9
    r11 = t82;

    // 0x14173afca: imul r11, r9
    r11 = t83;

    // 0x14173afce: mov rcx, r11
    rcx = v4669;

    // 0x14173afd1: shr rcx, 0x3c
    rcx = t84;

    // 0x14173afd5: mov r14, r11
    r14 = v4669;

    // 0x14173afd8: shr r14, 0x20
    r14 = t85;

    // 0x14173afdc: shr r14, cl
    r14 = t86;

    // 0x14173afdf: imul r15, rdx
    r15 = t87;

    // 0x14173afe3: xor r14, r11
    r14 = t88;

    // 0x14173afe6: imul r14, r9
    r14 = t89;

    // 0x14173aff6: mov rdx, qword ptr [rbp - 0x10]
    rdx = v2878;

    // 0x14173affc: xor r14, r15
    r14 = t90;

    // 0x14173b00f: sete r10b
    r10 = t91;

    // 0x14173b024: mov r11, rax
    r11 = v4607;

    // 0x14173b027: xor r11, r9
    r11 = t92;

    // 0x14173b02a: imul r11, r9
    r11 = t93;

    // 0x14173b02e: mov rcx, r11
    rcx = v4785;

    // 0x14173b031: shr rcx, 0x3c
    rcx = t94;

    // 0x14173b035: mov r14, r11
    r14 = v4785;

    // 0x14173b038: shr r14, 0x20
    r14 = t95;

    // 0x14173b03c: shr r14, cl
    r14 = t96;

    // 0x14173b03f: xor r14, r11
    r14 = t97;

    // 0x14173b042: imul r14, r9
    r14 = t98;

    // 0x14173b046: xor r14, r15
    r14 = t99;

    // 0x14173b060: sete r9b
    r9 = t100;

    // 0x14173b06e: xor rax, r11
    rax = t101;

    // 0x14173b071: imul rax, r11
    rax = t102;

    // 0x14173b075: mov rcx, rax
    rcx = v4871;

    // 0x14173b078: shr rcx, 0x3c
    rcx = t103;

    // 0x14173b07c: mov r12, rax
    r12 = v4871;

    // 0x14173b07f: shr r12, 0x20
    r12 = t104;

    // 0x14173b083: shr r12, cl
    r12 = t105;

    // 0x14173b086: xor r12, rax
    r12 = t106;

    // 0x14173b089: imul r12, r11
    r12 = t107;

    // 0x14173b08d: mov r11d, r10d
    r11 = t108;

    // 0x14173b090: and r11b, r9b
    r11 = t109;

    // 0x14173b093: and r11b, dl
    r11 = t110;

    // 0x14173b096: xor r12, r15
    r12 = t111;

    // 0x14173b0b3: sete cl
    rcx = t112;

    // 0x14173b0b6: movzx edi, r11b
    rdi = t113;

    // 0x14173b0ba: and edi, ecx
    rdi = t114;

    // 0x14173b0bc: mov r11, rdi
    r11 = v4972;

    // 0x14173b0c6: mov rdi, qword ptr [rbp - 0x18]
    rdi = v3523;

    // 0x14173b0cc: mov r12, rdi
    r12 = v4994;

    // 0x14173b0dc: mov r15, r13
    r15 = v4271;

    // 0x14173b0f7: mov rax, qword ptr [r8 + 8]
    rax = v2048;

    // 0x14173b0fb: add rax, rdx
    rax = t115;

    // 0x14173b105: mov r13, qword ptr [rbp - 0xb8]
    r13 = v4589;

    // 0x14173b10c: or r13, r14
    r13 = t116;

    // 0x14173b120: or rdi, r11
    rdi = t117;

    // 0x14173b123: or rdi, r13
    rdi = t118;

    // 0x14173b126: mov rdx, rdi
    rdx = v5107;

    // 0x14173b137: mov r11, rax
    r11 = v5127;

    // 0x14173b16b: or rsi, rbx
    rsi = v5207;

    // 0x14173b175: mov rax, qword ptr [rbp - 0x48]
    rax = v4244;

    // 0x14173b179: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v3657;

    // 0x14173b180: or rax, rdi
    rax = v5241;

    // 0x14173b18a: mov r11, rax
    r11 = v5243;

    // 0x14173b18d: imul r11, rsi
    r11 = t119;

    // 0x14173b1a2: mov rax, rsi
    rax = v5221;

    // 0x14173b1b3: mov rbx, r11
    rbx = v5263;

    // 0x14173b1b6: imul rbx, rsi
    rbx = t120;

    // 0x14173b1ba: add rbx, rax
    rbx = t121;

    // 0x14173b1bd: mov rsi, rdx
    rsi = v5114;

    // 0x14173b1c0: or rsi, r12
    rsi = t122;

    // 0x14173b1ca: mov r14, r12
    r14 = v5001;

    // 0x14173b1de: imul rax, rsi
    rax = t123;

    // 0x14173b1ec: add r11, rax
    r11 = t124;

    // 0x14173b1ef: mov r12, r11
    r12 = v5343;

    // 0x14173b1f2: and r9d, r10d
    r9 = t125;

    // 0x14173b1f5: mov r13, qword ptr [rbp - 0x10]
    r13 = v2878;

    // 0x14173b1f9: and ecx, r13d
    rcx = t126;

    // 0x14173b1fc: and r9d, ecx
    r9 = t127;

    // 0x14173b206: mov r11, qword ptr [rbp - 0x58]
    r11 = v2837;

    // 0x14173b213: or r9, rax
    r9 = v5372;

    // 0x14173b216: mov rcx, qword ptr [rbp - 0x68]
    rcx = v3297;

    // 0x14173b225: or rcx, r9
    rcx = t128;

    // 0x14173b232: imul rax, rcx
    rax = t129;

    // 0x14173b236: mov rdx, rcx
    rdx = v5433;

    // 0x14173b243: imul rcx, rdx
    rcx = t130;

    // 0x14173b260: add rdx, qword ptr [r8 + 0x100]
    rdx = t131;

    // 0x14173b26e: imul r12, qword ptr [r8 + 0x120]
    r12 = t132;

    // 0x14173b287: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v3779;

    // 0x14173b29d: mov rdx, qword ptr [r8 + 0x30]
    rdx = v2050;

    // 0x14173b2a1: add rdx, rbx
    rdx = t133;

    // 0x14173b2ab: mov rdx, qword ptr [r8 + 0x150]
    rdx = v2403;

    // 0x14173b2b2: add rdx, qword ptr [rbp - 0x20]
    rdx = t134;

    // 0x14173b2c7: add rdx, rcx
    rdx = t135;

    // 0x14173b2d8: adc rcx, rax
    rcx = t136;

    // 0x14173b300: mov r9, qword ptr [r8 + 0xa8]
    r9 = v2315;

    // 0x14173b307: mov rdx, r9
    rdx = v5645;

    // 0x14173b331: mov rdx, qword ptr [rbp - 0x18]
    rdx = v3523;

    // 0x14173b335: imul rax, rdx
    rax = v5637;

    // 0x14173b339: imul rcx, rdx
    rcx = v5678;

    // 0x14173b33d: mov rdx, qword ptr [rbp - 0x60]
    rdx = v3051;

    // 0x14173b347: imul rax, r13
    rax = v5698;

    // 0x14173b34b: imul rcx, r13
    rcx = v5706;

    // 0x14173b377: mov rdx, qword ptr [r8]
    rdx = v2710;

    // 0x14173b37e: mov rdx, qword ptr [r8 + 0x88]
    rdx = v2058;

    // 0x14173b3a2: mov rdx, qword ptr [r8 + 0x170]
    rdx = v2049;

    // 0x14173b3b4: mov r15, qword ptr [rbp - 0x30]
    r15 = v3553;

    // 0x14173b3d3: or rax, r11
    rax = v5383;

    // 0x14173b3d6: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v4972;

    // 0x14173b3dd: or rcx, r14
    rcx = t137;

    // 0x14173b3e4: or rax, rcx
    rax = v5884;

    // 0x14173b3f1: imul r14, rax
    r14 = t138;

    // 0x14173b3ff: mov rdx, qword ptr [rbp - 0x78]
    rdx = v3358;

    // 0x14173b403: xor rdx, rax
    rdx = t139;

    // 0x14173b406: imul rdx, rax
    rdx = t140;

    // 0x14173b40a: mov rcx, rdx
    rcx = v5926;

    // 0x14173b40d: shr rcx, 0x3c
    rcx = t141;

    // 0x14173b411: mov r13, rdx
    r13 = v5926;

    // 0x14173b414: shr r13, 0x20
    r13 = t142;

    // 0x14173b418: shr r13, cl
    r13 = t143;

    // 0x14173b425: add r11, r14
    r11 = t144;

    // 0x14173b428: imul r11, r9
    r11 = t145;

    // 0x14173b42c: xor r13, rdx
    r13 = t146;

    // 0x14173b42f: imul r13, rax
    r13 = t147;

    // 0x14173b433: xor r13, qword ptr [rbp - 0x70]
    r13 = t148;

    // 0x14173b441: add rax, r13
    rax = t149;

    // 0x14173b444: imul rax, rdi
    rax = t150;

    // 0x14173b452: sub r9, rax
    r9 = t151;

    // 0x14173b45a: add r9, rax
    r9 = v5997;

    // 0x14173b467: mov r14, qword ptr [rbp - 0xe8]
    r14 = v4289;

    // 0x14173b46e: xor r14, rax
    r14 = t152;

    // 0x14173b471: imul r14, rax
    r14 = t153;

    // 0x14173b475: mov rcx, r14
    rcx = v6034;

    // 0x14173b478: shr rcx, 0x3c
    rcx = t154;

    // 0x14173b47c: mov r12, r14
    r12 = v6034;

    // 0x14173b47f: shr r12, 0x20
    r12 = t155;

    // 0x14173b483: shr r12, cl
    r12 = t156;

    // 0x14173b486: xor r12, r14
    r12 = t157;

    // 0x14173b489: imul r12, rax
    r12 = t158;

    // 0x14173b48d: xor r12, qword ptr [rbp - 0x160]
    r12 = t159;

    // 0x14173b4a2: sub rsi, r9
    rsi = t160;

    // 0x14173b4a5: imul rsi, qword ptr [rbp - 0x100]
    rsi = v6094;

    // 0x14173b4ad: sub r12, r9
    r12 = t161;

    // 0x14173b4b0: sub r12, rsi
    r12 = t162;

    // 0x14173b4bd: mov rax, qword ptr [rbp - 0x148]
    rax = v4607;

    // 0x14173b4c4: xor rax, rdx
    rax = t163;

    // 0x14173b4c7: imul rax, rdx
    rax = t164;

    // 0x14173b4cb: mov rcx, rax
    rcx = v6133;

    // 0x14173b4ce: shr rcx, 0x3c
    rcx = t165;

    // 0x14173b4d2: mov r15, rax
    r15 = v6133;

    // 0x14173b4d5: shr r15, 0x20
    r15 = t166;

    // 0x14173b4d9: shr r15, cl
    r15 = t167;

    // 0x14173b4e6: add r14, r12
    r14 = t168;

    // 0x14173b4e9: xor r15, rax
    r15 = t169;

    // 0x14173b4ec: imul r15, rdx
    r15 = t170;

    // 0x14173b4f0: xor r15, qword ptr [rbp - 0x110]
    r15 = t171;

    // 0x14173b4f7: imul r14, qword ptr [rbp - 0xb8]
    r14 = t172;

    // 0x14173b4ff: lea r12, [rsi + r14]
    r12 = t173;

    // 0x14173b503: add r12, r9
    r12 = t174;

    // 0x14173b510: sub r8, r12
    r8 = t175;

    // 0x14173b513: imul r8, qword ptr [rbp - 0xb0]
    r8 = v6206;

    // 0x14173b51b: mov rdx, r15
    rdx = v6183;

    // 0x14173b51e: sub rdx, r9
    rdx = t176;

    // 0x14173b521: sub rdx, rsi
    rdx = t177;

    // 0x14173b524: sub rdx, r14
    rdx = t178;

    // 0x14173b527: sub rdx, r8
    rdx = t179;

    // 0x14173b534: mov rdi, qword ptr [rbp - 0x88]
    rdi = v2987;

    // 0x14173b53b: xor rdi, r10
    rdi = v6252;

    // 0x14173b542: mov rcx, rdi
    rcx = v6263;

    // 0x14173b549: mov rax, rdi
    rax = v6263;

    // 0x14173b55d: add rcx, rdx
    rcx = t180;

    // 0x14173b56b: sub rax, r9
    rax = t181;

    // 0x14173b56e: sub rax, rsi
    rax = t182;

    // 0x14173b571: sub rax, r14
    rax = t183;

    // 0x14173b574: imul rcx, qword ptr [rbp - 0xa8]
    rcx = t184;

    // 0x14173b57c: sub rax, r8
    rax = t185;

    // 0x14173b57f: sub rax, rcx
    rax = t186;

    // 0x14173b58c: add rdx, rax
    rdx = t187;

    // 0x14173b58f: add r12, qword ptr [rbp - 0x10]
    r12 = t188;

    // 0x14173b593: add r12, r8
    r12 = t189;

    // 0x14173b596: add r12, rcx
    r12 = t190;

    // 0x14173b599: mov rsi, qword ptr [rbp - 0x90]
    rsi = v5001;

    // 0x14173b5a0: imul rdx, rsi
    rdx = v6366;

    // 0x14173b5ae: add r12, rax
    r12 = t191;

    // 0x14173b5b1: add r12, rdx
    r12 = t192;

    // 0x14173b5bb: mov rdx, qword ptr [rbp - 0x20]
    rdx = v5027;

    // 0x14173b5c3: mov rdi, qword ptr [rbp - 0x98]
    rdi = v2818;

    // 0x14173b5d2: mov rax, qword ptr [rbp - 0x28]
    rax = v5829;

    // 0x14173b5dd: add rax, rdx
    rax = v6433;

    // 0x14173b5f5: mov rcx, qword ptr [rbp - 0x48]
    rcx = v4244;

    // 0x14173b600: mov rcx, r10
    rcx = v6535;

    // 0x14173b603: mov r14, qword ptr [rbp - 0x130]
    r14 = v5107;

    // 0x14173b60a: or rcx, r14
    rcx = t193;

    // 0x14173b611: mov rdx, qword ptr [rbp - 0x158]
    rdx = v5048;

    // 0x14173b618: imul rdx, rcx
    rdx = t194;

    // 0x14173b61c: sub rax, rdx
    rax = t195;

    // 0x14173b61f: imul rax, rsi
    rax = v6565;

    // 0x14173b623: add rdx, r9
    rdx = t196;

    // 0x14173b626: add rdx, rax
    rdx = t197;

    // 0x14173b629: mov r9, qword ptr [rbp - 0xd8]
    r9 = v4609;

    // 0x14173b64c: mov rdx, rax
    rdx = v6626;

    // 0x14173b65c: imul rax, qword ptr [rbp - 0x138]
    rax = t198;

    // 0x14173b664: add rax, rdx
    rax = t199;

    // 0x14173b667: mov rdx, qword ptr [rbp - 0x120]
    rdx = v5536;

    // 0x14173b66e: imul rdx, r14
    rdx = t200;

    // 0x14173b672: mov r12, r14
    r12 = v6539;

    // 0x14173b675: add rax, rdx
    rax = t201;

    // 0x14173b678: mov r8, qword ptr [rbp - 0x118]
    r8 = v5773;

    // 0x14173b67f: add rbx, r8
    rbx = t202;

    // 0x14173b682: sub rbx, rdx
    rbx = t203;

    // 0x14173b685: imul rbx, rsi
    rbx = v6679;

    // 0x14173b689: add rbx, rax
    rbx = t204;

    // 0x14173b69a: mov r14, qword ptr [rbp - 0x128]
    r14 = v5454;

    // 0x14173b6ba: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v5304;

    // 0x14173b6c1: imul rax, rsi
    rax = t205;

    // 0x14173b6c5: add rax, rcx
    rax = t206;

    // 0x14173b6d9: sub r8, rax
    r8 = t207;

    // 0x14173b6e6: add rcx, r8
    rcx = t208;

    // 0x14173b6f6: or r10, rsi
    r10 = t209;

    // 0x14173b6fd: imul rcx, r10
    rcx = t210;

    // 0x14173b701: add rdx, rcx
    rdx = t211;

    // 0x14173b71f: mov rax, qword ptr [rbp - 0xc0]
    rax = v3779;

    // 0x14173b748: imul rsi, rcx
    rsi = v6877;

    // 0x14173b78c: mov r8, qword ptr [rbp - 0xe8]
    r8 = v4289;

    // 0x14173b793: add r8, r11
    r8 = t212;

    // 0x14173b796: add r8, rbx
    r8 = t213;

    // 0x14173b799: sub r8, r9
    r8 = v6966;

    // 0x14173b79c: imul r8, r12
    r8 = t214;

    // 0x14173b7a0: mov r12, qword ptr [rbp - 0x28]
    r12 = v5829;

    // 0x14173b7a4: mov rsi, r12
    rsi = v6986;

    // 0x14173b7a7: or rsi, r14
    rsi = v6712;

    // 0x14173b7aa: lea rdx, [r12 + r14]
    rdx = v6712;

    // 0x14173b7ae: mov rcx, r14
    rcx = v6712;

    // 0x14173b7b1: mov rdi, rdx
    rdi = v6997;

    // 0x14173b7b7: mov rax, qword ptr [rbp - 0x18]
    rax = v5799;

    // 0x14173b7ce: mov r14, r12
    r14 = v6986;

    // 0x14173b7f6: add r11, rdx
    r11 = v7085;

    // 0x14173b7fd: add r11, r12
    r11 = v7124;

    // 0x14173b80e: sub r11, r9
    r11 = v7131;

    // 0x14173b811: add rax, r9
    rax = v7141;

    // 0x14173b814: sub r11, r8
    r11 = t215;

    // 0x14173b817: add rax, r8
    rax = t216;

    // 0x14173b824: add rcx, rax
    rcx = t217;

    // 0x14173b827: mov r10, qword ptr [rbp - 0x90]
    r10 = v5001;

    // 0x14173b82e: imul r11, r10
    r11 = v7161;

    // 0x14173b832: add rcx, r11
    rcx = t218;

    // 0x14173b835: mov r12, qword ptr [rbp - 0xd8]
    r12 = v4609;

    // 0x14173b84e: mov rdx, qword ptr [rbp - 0x108]
    rdx = v2805;

    // 0x14173b855: mov rcx, rdx
    rcx = v7216;

    // 0x14173b863: mov rsi, rdx
    rsi = v7216;

    // 0x14173b874: add rcx, qword ptr [rbp - 0x20]
    rcx = v6507;

    // 0x14173b878: mov rdi, qword ptr [rbp - 0x48]
    rdi = v4244;

    // 0x14173b880: mov rsi, qword ptr [rbp - 0x188]
    rsi = v3677;

    // 0x14173b887: add rsi, rcx
    rsi = v7253;

    // 0x14173b88a: sub rax, rcx
    rax = v7231;

    // 0x14173b88d: sub rdx, rcx
    rdx = v7239;

    // 0x14173b890: mov rcx, rax
    rcx = v7267;

    // 0x14173b89b: add rsi, rcx
    rsi = v7285;

    // 0x14173b89e: sub rdx, rcx
    rdx = v7275;

    // 0x14173b8a1: sub rax, rcx
    rax = v7267;

    // 0x14173b8ac: add rsi, rdx
    rsi = v7313;

    // 0x14173b8af: sub rax, rdx
    rax = v7305;

    // 0x14173b8b7: add rax, rsi
    rax = v7317;

    // 0x14173b8cc: add r8, r13
    r8 = t219;

    // 0x14173b8d9: mov r13, qword ptr [rbp - 0x98]
    r13 = v2818;

    // 0x14173b8f0: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v3657;

    // 0x14173b8f7: imul r8, rdx
    r8 = t220;

    // 0x14173b8fb: mov rax, qword ptr [rbp - 0x10]
    rax = v5760;

    // 0x14173b8ff: lea rbx, [rax + r8]
    rbx = t221;

    // 0x14173b903: mov rax, qword ptr [rbp - 0xc8]
    rax = v2792;

    // 0x14173b90a: sub rax, rbx
    rax = t222;

    // 0x14173b90d: add r14, rax
    r14 = t223;

    // 0x14173b914: mov rax, rdi
    rax = v7251;

    // 0x14173b921: imul rcx, rdx
    rcx = t224;

    // 0x14173b92f: add r11, rcx
    r11 = t225;

    // 0x14173b936: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v5304;

    // 0x14173b93d: or rax, rsi
    rax = v7441;

    // 0x14173b940: imul rax, qword ptr [rbp - 0x168]
    rax = t226;

    // 0x14173b948: add rax, qword ptr [rbp - 0x58]
    rax = t227;

    // 0x14173b954: mov rax, qword ptr [rbp - 0x170]
    rax = v5492;

    // 0x14173b971: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v3779;

    // 0x14173b97c: mov r9, qword ptr [rbp - 0xf0]
    r9 = v5243;

    // 0x14173b998: add rdi, rdx
    rdi = v7492;

    // 0x14173b99f: add r9, qword ptr [rbp - 0x68]
    r9 = v5515;

    // 0x14173b9a7: add r9, rdi
    r9 = v7515;

    // 0x14173b9b2: mov rax, qword ptr [rbp - 0x70]
    rax = v6804;

    // 0x14173b9b6: imul rax, qword ptr [rbp - 0x180]
    rax = t228;

    // 0x14173b9be: mov r9, qword ptr [rbp - 0x20]
    r9 = v6507;

    // 0x14173b9c2: add rax, r9
    rax = t229;

    // 0x14173b9cd: mov rdi, qword ptr [rbp - 0x178]
    rdi = v5599;

    // 0x14173b9d4: mov rdx, qword ptr [rbp - 0x60]
    rdx = v5786;

    // 0x14173b9dc: mov rax, qword ptr [rbp - 0x40]
    rax = v5578;

    // 0x14173b9e3: add rdx, rdi
    rdx = v7589;

    // 0x14173b9e6: add rdx, qword ptr [rbp - 0x18]
    rdx = v7013;

    // 0x14173b9fa: mov rdx, qword ptr [rbp - 0x80]
    rdx = v6541;

    // 0x14173b9fe: imul rdx, qword ptr [rbp - 0x38]
    rdx = t230;

    // 0x14173ba03: mov rax, qword ptr [rbp - 0x30]
    rax = v6433;

    // 0x14173ba07: sub rax, rdx
    rax = t231;

    // 0x14173ba0a: add rdx, r9
    rdx = t232;

    // 0x14173ba0d: imul rax, r10
    rax = v7646;

    // 0x14173ba11: add rdx, rax
    rdx = t233;

    // 0x14173ba29: add rbx, r14
    rbx = v7395;

    // 0x14173ba2c: sub rax, rbx
    rax = t234;

    // 0x14173ba39: add rdx, rax
    rdx = t235;

    // 0x14173ba3c: add r14, r8
    r14 = v7389;

    // 0x14173ba3f: sub r15, r14
    r15 = t236;

    // 0x14173ba42: mov r14, qword ptr [rbp - 0xf8]
    r14 = v5069;

    // 0x14173ba49: imul rdx, r14
    rdx = t237;

    // 0x14173ba4d: add rbx, rdx
    rbx = t238;

    // 0x14173ba50: sub r15, rdx
    r15 = t239;

    // 0x14173ba5d: sub rax, rbx
    rax = t240;

    // 0x14173ba60: mov r13, qword ptr [rbp - 0xb0]
    r13 = v5087;

    // 0x14173ba67: imul rax, r13
    rax = v7760;

    // 0x14173ba6b: sub r15, rax
    r15 = t241;

    // 0x14173ba78: add rdx, r15
    rdx = t242;

    // 0x14173ba7b: add rax, rbx
    rax = t243;

    // 0x14173ba88: add rdi, rax
    rdi = t244;

    // 0x14173ba8b: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v4972;

    // 0x14173ba92: imul rdx, rsi
    rdx = t245;

    // 0x14173ba96: add rdi, rdx
    rdi = t246;

    // 0x14173baa1: mov r9, qword ptr [rbp - 0x100]
    r9 = v4952;

    // 0x14173babc: add rdx, qword ptr [rbp - 0x78]
    rdx = t247;

    // 0x14173bac0: imul rdx, qword ptr [rbp - 0xb8]
    rdx = t248;

    // 0x14173bac8: mov rbx, qword ptr [rbp - 0x10]
    rbx = v5760;

    // 0x14173bacf: mov r8, qword ptr [rbp - 0xc8]
    r8 = v2792;

    // 0x14173bad6: sub rax, rdx
    rax = t249;

    // 0x14173bad9: sub rax, r8
    rax = t250;

    // 0x14173bae6: add rdi, rax
    rdi = t251;

    // 0x14173baf3: imul rax, qword ptr [rbp - 0xa0]
    rax = t252;

    // 0x14173bafb: add rax, r8
    rax = t253;

    // 0x14173bb0b: add r9, rdx
    r9 = t254;

    // 0x14173bb18: add rdx, r9
    rdx = t255;

    // 0x14173bb1b: imul rdi, r13
    rdi = v7893;

    // 0x14173bb1f: add rdx, rdi
    rdx = t256;

    // 0x14173bb51: sub rcx, r11
    rcx = v7423;

    // 0x14173bb5e: add rdx, rcx
    rdx = t257;

    // 0x14173bb61: imul rdx, r14
    rdx = t258;

    // 0x14173bb65: sub rcx, rdx
    rcx = t259;

    // 0x14173bb72: add rdi, rcx
    rdi = t260;

    // 0x14173bb75: imul rdi, r13
    rdi = v8042;

    // 0x14173bb79: sub rcx, rdi
    rcx = t261;

    // 0x14173bb86: add r8, rcx
    r8 = t262;

    // 0x14173bb89: add r8, 0x5c36d
    r8 = t263;

    // 0x14173bb90: imul r8, rsi
    r8 = t264;

    // 0x14173bb94: sub rcx, r8
    rcx = t265;

    // 0x14173bba1: add r9, rcx
    r9 = t266;

    // 0x14173bba4: imul r9, qword ptr [rbp - 0x90]
    r9 = v8094;

    // 0x14173bbac: add rax, r11
    rax = v7907;

    // 0x14173bbaf: add rax, rdx
    rax = t267;

    // 0x14173bbb2: add rax, rdi
    rax = t268;

    // 0x14173bbb5: add rax, r8
    rax = t269;

    // 0x14173bbb8: add rax, r9
    rax = t270;

    // 0x14173bbc5: add rcx, rax
    rcx = t271;

    // 0x14173bbc8: add rcx, qword ptr [rbp - 0x88]
    rcx = t272;

    // 0x14173bbd6: pop rbp
    rbp = v2057;

    // 0x140390f20: mov rsp, r12
    rsp = v7201;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6585;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6691;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v6748;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v6826;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v7193;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7337;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7454;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v7473;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v7539;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v7566;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7666;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v8196;

    // 0x14014ff7b: mov rax, rcx
    rax = v8190;

    // 0x14014ff88: mov r10, rsi
    r10 = v8324;

    // 0x14014ff8b: imul r10, r8
    r10 = t273;

    // 0x14014ff8f: mov rbx, r10
    rbx = v8332;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t274;

    // 0x14014ff96: mov rcx, r10
    rcx = v8332;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t275;

    // 0x14014ff9d: shr rbx, cl
    rbx = t276;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v8246;

    // 0x14014ffa3: xor rbx, r10
    rbx = t277;

    // 0x14014ffa6: imul rbx, r8
    rbx = t278;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t279;

    // 0x14014ffad: shl rax, 0x30
    rax = t280;

    // 0x14014ffb1: or rax, r9
    rax = t281;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t282;

    // 0x14014ffc9: neg rcx
    rcx = t283;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t284;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t285;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t286;

    // 0x14014fff8: imul rdx, rbx
    rdx = t287;

    // 0x140150003: sub r9, rdx
    r9 = t288;

    // 0x140150006: mov rdx, rax
    rdx = v8388;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t289;
    *(uint8_t*)0x7fff001fee4e = t290;
    *(uint8_t*)0x7fff001fee4d = t291;
    *(uint8_t*)0x7fff001fee4c = t292;
    *(uint8_t*)0x7fff001fee4b = t293;
    *(uint8_t*)0x7fff001fee4a = t294;
    *(uint8_t*)0x7fff001fee49 = t295;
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
    *(uint8_t*)0x7fff001fee77 = t296;
    *(uint8_t*)0x7fff001fee76 = t297;
    *(uint8_t*)0x7fff001fee75 = t298;
    *(uint8_t*)0x7fff001fee74 = t299;
    *(uint8_t*)0x7fff001fee73 = t300;
    *(uint8_t*)0x7fff001fee72 = t301;
    *(uint8_t*)0x7fff001fee71 = t302;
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
    *(uint8_t*)0x7fff001fee97 = t303;
    *(uint8_t*)0x7fff001fee96 = t304;
    *(uint8_t*)0x7fff001fee95 = t305;
    *(uint8_t*)0x7fff001fee94 = t306;
    *(uint8_t*)0x7fff001fee93 = t307;
    *(uint8_t*)0x7fff001fee92 = t308;
    *(uint8_t*)0x7fff001fee91 = t309;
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
    *(uint8_t*)0x7fff001feecf = t310;
    *(uint8_t*)0x7fff001feece = t311;
    *(uint8_t*)0x7fff001feecd = t312;
    *(uint8_t*)0x7fff001feecc = t313;
    *(uint8_t*)0x7fff001feecb = t314;
    *(uint8_t*)0x7fff001feeca = t315;
    *(uint8_t*)0x7fff001feec9 = t316;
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
    *(uint8_t*)0x7fff001fee27 = t317;
    *(uint8_t*)0x7fff001fee26 = t318;
    *(uint8_t*)0x7fff001fee25 = t319;
    *(uint8_t*)0x7fff001fee24 = t320;
    *(uint8_t*)0x7fff001fee23 = t321;
    *(uint8_t*)0x7fff001fee22 = t322;
    *(uint8_t*)0x7fff001fee21 = t323;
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
    *(uint8_t*)0x7fff001fef2f = t324;
    *(uint8_t*)0x7fff001fef2e = t325;
    *(uint8_t*)0x7fff001fef2d = t326;
    *(uint8_t*)0x7fff001fef2c = t327;
    *(uint8_t*)0x7fff001fef2b = t328;
    *(uint8_t*)0x7fff001fef2a = t329;
    *(uint8_t*)0x7fff001fef29 = t330;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t331;
    *(uint8_t*)0x7fff001fef3e = t332;
    *(uint8_t*)0x7fff001fef3d = t333;
    *(uint8_t*)0x7fff001fef3c = t334;
    *(uint8_t*)0x7fff001fef3b = t335;
    *(uint8_t*)0x7fff001fef3a = t336;
    *(uint8_t*)0x7fff001fef39 = t337;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t338;
    *(uint8_t*)0x7fff001fef46 = t339;
    *(uint8_t*)0x7fff001fef45 = t340;
    *(uint8_t*)0x7fff001fef44 = t341;
    *(uint8_t*)0x7fff001fef43 = t342;
    *(uint8_t*)0x7fff001fef42 = t343;
    *(uint8_t*)0x7fff001fef41 = t344;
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
    *(uint8_t*)0x7fff001fef67 = t345;
    *(uint8_t*)0x7fff001fef66 = t346;
    *(uint8_t*)0x7fff001fef65 = t347;
    *(uint8_t*)0x7fff001fef64 = t348;
    *(uint8_t*)0x7fff001fef63 = t349;
    *(uint8_t*)0x7fff001fef62 = t350;
    *(uint8_t*)0x7fff001fef61 = t351;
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
    *(uint8_t*)0x7fff001fef97 = t352;
    *(uint8_t*)0x7fff001fef96 = t353;
    *(uint8_t*)0x7fff001fef95 = t354;
    *(uint8_t*)0x7fff001fef94 = t355;
    *(uint8_t*)0x7fff001fef93 = t356;
    *(uint8_t*)0x7fff001fef92 = t357;
    *(uint8_t*)0x7fff001fef91 = t358;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t359;
    *(uint8_t*)0x7fff001fef9e = t360;
    *(uint8_t*)0x7fff001fef9d = t361;
    *(uint8_t*)0x7fff001fef9c = t362;
    *(uint8_t*)0x7fff001fef9b = t363;
    *(uint8_t*)0x7fff001fef9a = t364;
    *(uint8_t*)0x7fff001fef99 = t365;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t366;
    *(uint8_t*)0x7fff001fefb6 = t367;
    *(uint8_t*)0x7fff001fefb5 = t368;
    *(uint8_t*)0x7fff001fefb4 = t369;
    *(uint8_t*)0x7fff001fefb3 = t370;
    *(uint8_t*)0x7fff001fefb2 = t371;
    *(uint8_t*)0x7fff001fefb1 = t372;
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

    // 0x1403cbbfd: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1401b8031: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1401b8042: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14173a9b0: push rbp
    *(uint8_t*)0x7fff001fee37 = t345;
    *(uint8_t*)0x7fff001fee36 = t346;
    *(uint8_t*)0x7fff001fee35 = t347;
    *(uint8_t*)0x7fff001fee34 = t348;
    *(uint8_t*)0x7fff001fee33 = t349;
    *(uint8_t*)0x7fff001fee32 = t350;
    *(uint8_t*)0x7fff001fee31 = t351;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14173a9c3: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x1;
    *(uint8_t*)0x7fff001fed6b = 0x40;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x3d;
    *(uint64_t*)0x7fff001fed68 = v2792;

    // 0x14173a9d2: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v2805;

    // 0x14173a9ed: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x136e2da201f8e57b;

    // 0x14173a9f4: mov qword ptr [rbp - 0x58], rsi
    *(uint64_t*)0x7fff001fedd8 = v2837;

    // 0x14173aa05: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x136e2da201f8e57c;

    // 0x14173aa08: mov qword ptr [rbp - 0x98], rdi
    *(uint8_t*)0x7fff001fed9f = 0xda;
    *(uint8_t*)0x7fff001fed9e = 0xa7;
    *(uint8_t*)0x7fff001fed9d = 0x33;
    *(uint8_t*)0x7fff001fed9c = 0xe6;
    *(uint8_t*)0x7fff001fed9b = 0x50;
    *(uint8_t*)0x7fff001fed9a = 0x30;
    *(uint8_t*)0x7fff001fed99 = 0xe8;
    *(uint64_t*)0x7fff001fed98 = v2818;

    // 0x14173aa13: mov qword ptr [rbp - 0x10], r15
    *(uint64_t*)0x7fff001fee20 = v2878;

    // 0x14173aa21: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v2893;

    // 0x14173aab3: mov qword ptr [rbp - 0x60], rdx
    *(uint64_t*)0x7fff001fedd0 = v3051;

    // 0x14173aac6: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14173aace: mov dword ptr [rbp - 0x28], edx
    *(uint32_t*)0x7fff001fee08 = 0x1;

    // 0x14173aadb: mov qword ptr [rbp - 0x88], r11
    *(uint64_t*)0x7fff001feda8 = v2987;

    // 0x14173ab07: mov qword ptr [rbp - 0x80], r9
    *(uint64_t*)0x7fff001fedb0 = v3043;

    // 0x14173ab17: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14173ab1f: mov dword ptr [rbp - 0x40], ecx
    *(uint32_t*)0x7fff001fedf0 = 0x1;

    // 0x14173ab60: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14173ab67: mov qword ptr [rbp - 0x68], r10
    *(uint64_t*)0x7fff001fedc8 = v3297;

    // 0x14173abe8: mov qword ptr [rbp - 0x78], rbx
    *(uint8_t*)0x7fff001fedbf = t373;
    *(uint8_t*)0x7fff001fedbe = t374;
    *(uint8_t*)0x7fff001fedbd = t375;
    *(uint8_t*)0x7fff001fedbc = t376;
    *(uint8_t*)0x7fff001fedbb = t377;
    *(uint8_t*)0x7fff001fedba = t378;
    *(uint8_t*)0x7fff001fedb9 = t379;
    *(uint64_t*)0x7fff001fedb8 = v3358;

    // 0x14173ac11: mov qword ptr [rbp - 0x70], r11
    *(uint8_t*)0x7fff001fedc7 = t380;
    *(uint8_t*)0x7fff001fedc6 = t381;
    *(uint8_t*)0x7fff001fedc5 = t382;
    *(uint8_t*)0x7fff001fedc4 = t383;
    *(uint8_t*)0x7fff001fedc3 = t384;
    *(uint8_t*)0x7fff001fedc2 = t385;
    *(uint8_t*)0x7fff001fedc1 = t386;
    *(uint64_t*)0x7fff001fedc0 = v3403;

    // 0x14173ac25: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v3523;

    // 0x14173ac34: mov qword ptr [rbp - 0x30], r14
    *(uint64_t*)0x7fff001fee00 = v3553;

    // 0x14173ac79: cmp r8, rcx
    *(bytes<0>*)<sym> = t387;

    // 0x14173ac84: and ecx, eax
    *(bytes<0>*)<sym> = t388;

    // 0x14173ac86: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t389;
    *(uint8_t*)0x7fff001fed96 = t390;
    *(uint8_t*)0x7fff001fed95 = t391;
    *(uint8_t*)0x7fff001fed94 = t392;
    *(uint8_t*)0x7fff001fed93 = t393;
    *(uint8_t*)0x7fff001fed92 = t394;
    *(uint8_t*)0x7fff001fed91 = t395;
    *(uint64_t*)0x7fff001fed90 = v3657;

    // 0x14173ac9f: mov qword ptr [rbp - 0x188], rax
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v3677;

    // 0x14173acc5: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14173acce: test r10, r10
    *(bytes<0>*)<sym> = 0x0;

    // 0x14173acd6: cmp edi, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14173acde: mov dword ptr [rbp - 0xcc], ecx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x1;
    *(uint32_t*)0x7fff001fed64 = 0x1;

    // 0x14173ad4c: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x6da093928fb9288c;

    // 0x14173ad53: mov byte ptr [rbp - 2], r10b
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x14173ad61: mov qword ptr [rbp - 0xc0], rbx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v3779;

    // 0x14173ad97: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x165d2e22796c99d8;

    // 0x14173ad9e: mov byte ptr [rbp - 3], r11b
    *(uint8_t*)0x7fff001fee2d = 0x1;

    // 0x14173ade1: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xc1dd2797d76cf536;

    // 0x14173ade7: mov byte ptr [rbp - 1], cl
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x14173ae32: cmp edx, ebx
    *(bytes<0>*)<sym> = 0xffff001d;

    // 0x14173ae3a: test r8d, r8d
    *(bytes<0>*)<sym> = 0x3ffc0;

    // 0x14173ae40: cmp ebx, ecx
    *(bytes<0>*)<sym> = 0x63;

    // 0x14173ae46: cmp r9d, r8d
    *(bytes<0>*)<sym> = 0xfffc0101;

    // 0x14173ae55: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v4244;

    // 0x14173ae6c: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x39f6bb3fba887ca8;

    // 0x14173aee5: mov qword ptr [rbp - 0xe8], r10
    *(uint8_t*)0x7fff001fed4f = t396;
    *(uint8_t*)0x7fff001fed4e = t397;
    *(uint8_t*)0x7fff001fed4d = t398;
    *(uint8_t*)0x7fff001fed4c = t399;
    *(uint8_t*)0x7fff001fed4b = t400;
    *(uint8_t*)0x7fff001fed4a = t401;
    *(uint8_t*)0x7fff001fed49 = t402;
    *(uint64_t*)0x7fff001fed48 = v4289;

    // 0x14173af1b: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = t403;
    *(uint8_t*)0x7fff001fecd6 = t404;
    *(uint8_t*)0x7fff001fecd5 = t405;
    *(uint8_t*)0x7fff001fecd4 = t406;
    *(uint8_t*)0x7fff001fecd3 = t407;
    *(uint8_t*)0x7fff001fecd2 = t408;
    *(uint8_t*)0x7fff001fecd1 = t409;
    *(uint64_t*)0x7fff001fecd0 = v4385;

    // 0x14173af7e: and eax, edx
    *(bytes<0>*)<sym> = t410;

    // 0x14173af80: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t411;
    *(uint8_t*)0x7fff001fed7e = t412;
    *(uint8_t*)0x7fff001fed7d = t413;
    *(uint8_t*)0x7fff001fed7c = t414;
    *(uint8_t*)0x7fff001fed7b = t415;
    *(uint8_t*)0x7fff001fed7a = t416;
    *(uint8_t*)0x7fff001fed79 = t417;
    *(uint64_t*)0x7fff001fed78 = v4589;

    // 0x14173b00c: cmp r14, rcx
    *(bytes<0>*)<sym> = t418;

    // 0x14173b01d: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = t419;
    *(uint8_t*)0x7fff001fecee = t420;
    *(uint8_t*)0x7fff001feced = t421;
    *(uint8_t*)0x7fff001fecec = t422;
    *(uint8_t*)0x7fff001feceb = t423;
    *(uint8_t*)0x7fff001fecea = t424;
    *(uint8_t*)0x7fff001fece9 = t425;
    *(uint64_t*)0x7fff001fece8 = v4607;

    // 0x14173b049: mov qword ptr [rbp - 0x110], r15
    *(uint8_t*)0x7fff001fed27 = t426;
    *(uint8_t*)0x7fff001fed26 = t427;
    *(uint8_t*)0x7fff001fed25 = t428;
    *(uint8_t*)0x7fff001fed24 = t429;
    *(uint8_t*)0x7fff001fed23 = t430;
    *(uint8_t*)0x7fff001fed22 = t431;
    *(uint8_t*)0x7fff001fed21 = t432;
    *(uint64_t*)0x7fff001fed20 = v4698;

    // 0x14173b05d: cmp r14, rcx
    *(bytes<0>*)<sym> = t433;

    // 0x14173b08d: mov r11d, r10d
    *(bytes<0>*)<sym> = t434;

    // 0x14173b0a5: cmp r12, r14
    *(bytes<0>*)<sym> = t435;

    // 0x14173b0ac: mov qword ptr [rbp - 0x100], r14
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v4952;

    // 0x14173b0b6: movzx edi, r11b
    *(bytes<0>*)<sym> = t436;
    *(bytes<0>*)<sym> = t437;

    // 0x14173b0ba: and edi, ecx
    *(bytes<0>*)<sym> = t438;

    // 0x14173b0bf: mov qword ptr [rbp - 0xa8], rdi
    *(uint8_t*)0x7fff001fed8f = t439;
    *(uint8_t*)0x7fff001fed8e = t440;
    *(uint8_t*)0x7fff001fed8d = t441;
    *(uint8_t*)0x7fff001fed8c = t442;
    *(uint8_t*)0x7fff001fed8b = t443;
    *(uint8_t*)0x7fff001fed8a = t444;
    *(uint8_t*)0x7fff001fed89 = t445;
    *(uint64_t*)0x7fff001fed88 = v4972;

    // 0x14173b0df: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = 0x98;
    *(uint8_t*)0x7fff001fece6 = 0x3b;
    *(uint8_t*)0x7fff001fece5 = 0xc6;
    *(uint8_t*)0x7fff001fece4 = 0x14;
    *(uint8_t*)0x7fff001fece3 = 0x5a;
    *(uint8_t*)0x7fff001fece2 = 0xd;
    *(uint8_t*)0x7fff001fece1 = 0x5b;
    *(uint64_t*)0x7fff001fece0 = v5005;

    // 0x14173b0f3: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v5027;

    // 0x14173b0fe: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = t446;
    *(uint8_t*)0x7fff001fecde = t447;
    *(uint8_t*)0x7fff001fecdd = t448;
    *(uint8_t*)0x7fff001fecdc = t449;
    *(uint8_t*)0x7fff001fecdb = t450;
    *(uint8_t*)0x7fff001fecda = t451;
    *(uint8_t*)0x7fff001fecd9 = t452;
    *(uint64_t*)0x7fff001fecd8 = v5048;

    // 0x14173b10f: mov qword ptr [rbp - 0xf8], r13
    *(uint8_t*)0x7fff001fed3f = t453;
    *(uint8_t*)0x7fff001fed3e = t454;
    *(uint8_t*)0x7fff001fed3d = t455;
    *(uint8_t*)0x7fff001fed3c = t456;
    *(uint8_t*)0x7fff001fed3b = t457;
    *(uint8_t*)0x7fff001fed3a = t458;
    *(uint8_t*)0x7fff001fed39 = t459;
    *(uint64_t*)0x7fff001fed38 = v5069;

    // 0x14173b119: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v5087;

    // 0x14173b129: mov qword ptr [rbp - 0x130], rdi
    *(uint8_t*)0x7fff001fed07 = t460;
    *(uint8_t*)0x7fff001fed06 = t461;
    *(uint8_t*)0x7fff001fed05 = t462;
    *(uint8_t*)0x7fff001fed04 = t463;
    *(uint8_t*)0x7fff001fed03 = t464;
    *(uint8_t*)0x7fff001fed02 = t465;
    *(uint8_t*)0x7fff001fed01 = t466;
    *(uint64_t*)0x7fff001fed00 = v5107;

    // 0x14173b145: cmp rax, rdi
    *(bytes<0>*)<sym> = 0xffffffffffff0040;

    // 0x14173b154: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xffe3;

    // 0x14173b16e: mov qword ptr [rbp - 0x140], rsi
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v5221;

    // 0x14173b183: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t467;
    *(uint8_t*)0x7fff001fed46 = t468;
    *(uint8_t*)0x7fff001fed45 = t469;
    *(uint8_t*)0x7fff001fed44 = t470;
    *(uint8_t*)0x7fff001fed43 = t393;
    *(uint8_t*)0x7fff001fed42 = t394;
    *(uint8_t*)0x7fff001fed41 = t395;
    *(uint64_t*)0x7fff001fed40 = v5243;

    // 0x14173b191: mov qword ptr [rbp - 0x138], r11
    *(uint8_t*)0x7fff001fecff = t471;
    *(uint8_t*)0x7fff001fecfe = t472;
    *(uint8_t*)0x7fff001fecfd = t473;
    *(uint8_t*)0x7fff001fecfc = t474;
    *(uint8_t*)0x7fff001fecfb = t475;
    *(uint8_t*)0x7fff001fecfa = t476;
    *(uint8_t*)0x7fff001fecf9 = t477;
    *(uint64_t*)0x7fff001fecf8 = v5263;

    // 0x14173b1c3: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = t478;
    *(uint8_t*)0x7fff001fed56 = t479;
    *(uint8_t*)0x7fff001fed55 = t480;
    *(uint8_t*)0x7fff001fed54 = t481;
    *(uint8_t*)0x7fff001fed53 = t482;
    *(uint8_t*)0x7fff001fed52 = t483;
    *(uint8_t*)0x7fff001fed51 = t484;
    *(uint64_t*)0x7fff001fed50 = v5304;

    // 0x14173b1cd: mov qword ptr [rbp - 0x90], r12
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v5001;

    // 0x14173b1f2: and r9d, r10d
    *(bytes<0>*)<sym> = t485;

    // 0x14173b1f9: and ecx, r13d
    *(bytes<0>*)<sym> = t486;

    // 0x14173b1fc: and r9d, ecx
    *(bytes<0>*)<sym> = t487;

    // 0x14173b24b: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x60;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x4;
    *(uint64_t*)0x7fff001fed08 = v5454;

    // 0x14173b267: mov qword ptr [rbp - 0x168], rdx
    *(uint8_t*)0x7fff001feccf = t488;
    *(uint8_t*)0x7fff001fecce = t489;
    *(uint8_t*)0x7fff001feccd = t490;
    *(uint8_t*)0x7fff001feccc = t491;
    *(uint8_t*)0x7fff001feccb = t492;
    *(uint8_t*)0x7fff001fecca = t493;
    *(uint8_t*)0x7fff001fecc9 = t494;
    *(uint64_t*)0x7fff001fecc8 = v5473;

    // 0x14173b276: mov qword ptr [rbp - 0x170], r12
    *(uint8_t*)0x7fff001fecc7 = t495;
    *(uint8_t*)0x7fff001fecc6 = t496;
    *(uint8_t*)0x7fff001fecc5 = t497;
    *(uint8_t*)0x7fff001fecc4 = t498;
    *(uint8_t*)0x7fff001fecc3 = t499;
    *(uint8_t*)0x7fff001fecc2 = t500;
    *(uint8_t*)0x7fff001fecc1 = t501;
    *(uint64_t*)0x7fff001fecc0 = v5492;

    // 0x14173b299: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v5515;

    // 0x14173b2a4: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = t502;
    *(uint8_t*)0x7fff001fed16 = t503;
    *(uint8_t*)0x7fff001fed15 = t504;
    *(uint8_t*)0x7fff001fed14 = t505;
    *(uint8_t*)0x7fff001fed13 = t506;
    *(uint8_t*)0x7fff001fed12 = t507;
    *(uint8_t*)0x7fff001fed11 = t508;
    *(uint64_t*)0x7fff001fed10 = v5536;

    // 0x14173b2b6: mov qword ptr [rbp - 0x180], rdx
    *(uint8_t*)0x7fff001fecb7 = t509;
    *(uint8_t*)0x7fff001fecb6 = t510;
    *(uint8_t*)0x7fff001fecb5 = t511;
    *(uint8_t*)0x7fff001fecb4 = t512;
    *(uint8_t*)0x7fff001fecb3 = t513;
    *(uint8_t*)0x7fff001fecb2 = t514;
    *(uint8_t*)0x7fff001fecb1 = t515;
    *(uint64_t*)0x7fff001fecb0 = v5557;

    // 0x14173b2ca: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = t516;
    *(uint8_t*)0x7fff001fedf6 = t517;
    *(uint8_t*)0x7fff001fedf5 = t518;
    *(uint8_t*)0x7fff001fedf4 = t519;
    *(uint8_t*)0x7fff001fedf3 = t520;
    *(uint8_t*)0x7fff001fedf2 = t521;
    *(uint8_t*)0x7fff001fedf1 = t522;
    *(uint64_t*)0x7fff001fedf0 = v5578;

    // 0x14173b2db: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = t523;
    *(uint8_t*)0x7fff001fecbe = t524;
    *(uint8_t*)0x7fff001fecbd = t525;
    *(uint8_t*)0x7fff001fecbc = t526;
    *(uint8_t*)0x7fff001fecbb = t527;
    *(uint8_t*)0x7fff001fecba = t528;
    *(uint8_t*)0x7fff001fecb9 = t529;
    *(uint64_t*)0x7fff001fecb8 = v5599;

    // 0x14173b370: mov qword ptr [rbp - 0xd8], r8
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x7f;
    *(uint8_t*)0x7fff001fed5c = 0xff;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x1f;
    *(uint8_t*)0x7fff001fed59 = 0xee;
    *(uint64_t*)0x7fff001fed58 = v4609;

    // 0x14173b37a: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = 0x7d;
    *(uint8_t*)0x7fff001fee26 = 0xf3;
    *(uint8_t*)0x7fff001fee25 = 0x5c;
    *(uint8_t*)0x7fff001fee24 = 0xa3;
    *(uint8_t*)0x7fff001fee23 = 0xd7;
    *(uint8_t*)0x7fff001fee22 = 0xe9;
    *(uint8_t*)0x7fff001fee21 = 0x4a;
    *(uint64_t*)0x7fff001fee20 = v5760;

    // 0x14173b385: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = t530;
    *(uint8_t*)0x7fff001fed1e = t531;
    *(uint8_t*)0x7fff001fed1d = t532;
    *(uint8_t*)0x7fff001fed1c = t533;
    *(uint8_t*)0x7fff001fed1b = t534;
    *(uint8_t*)0x7fff001fed1a = t535;
    *(uint8_t*)0x7fff001fed19 = t536;
    *(uint64_t*)0x7fff001fed18 = v5773;

    // 0x14173b393: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v5786;

    // 0x14173b39e: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v5799;

    // 0x14173b3a9: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = t537;
    *(uint8_t*)0x7fff001fedfe = t538;
    *(uint8_t*)0x7fff001fedfd = t539;
    *(uint8_t*)0x7fff001fedfc = t540;
    *(uint8_t*)0x7fff001fedfb = t541;
    *(uint8_t*)0x7fff001fedfa = t542;
    *(uint8_t*)0x7fff001fedf9 = t543;
    *(uint64_t*)0x7fff001fedf8 = v5812;

    // 0x14173b3bc: mov qword ptr [rbp - 0x28], r15
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5829;

    // 0x14173b3c4: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v5842;

    // 0x14173b3c8: mov qword ptr [rcx + rdx], rsi
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v5741;

    // 0x14173b3e0: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t544;
    *(uint8_t*)0x7fff001fede6 = t545;
    *(uint8_t*)0x7fff001fede5 = t546;
    *(uint8_t*)0x7fff001fede4 = t547;
    *(uint8_t*)0x7fff001fede3 = t548;
    *(uint8_t*)0x7fff001fede2 = t549;
    *(uint8_t*)0x7fff001fede1 = t550;
    *(uint64_t*)0x7fff001fede0 = v5884;

    // 0x14173b494: mov qword ptr [rbp - 0x78], r12
    *(uint8_t*)0x7fff001fedbf = t551;
    *(uint8_t*)0x7fff001fedbe = t552;
    *(uint8_t*)0x7fff001fedbd = t553;
    *(uint8_t*)0x7fff001fedbc = t554;
    *(uint8_t*)0x7fff001fedbb = t555;
    *(uint8_t*)0x7fff001fedba = t556;
    *(uint8_t*)0x7fff001fedb9 = t557;
    *(uint64_t*)0x7fff001fedb8 = v6074;

    // 0x14173b5b4: mov qword ptr [rbp - 0x88], r12
    *(uint8_t*)0x7fff001fedaf = t558;
    *(uint8_t*)0x7fff001fedae = t559;
    *(uint8_t*)0x7fff001fedad = t560;
    *(uint8_t*)0x7fff001fedac = t561;
    *(uint8_t*)0x7fff001fedab = t562;
    *(uint8_t*)0x7fff001fedaa = t563;
    *(uint8_t*)0x7fff001feda9 = t564;
    *(uint64_t*)0x7fff001feda8 = v6414;

    // 0x14173b5bf: add qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = t565;
    *(uint8_t*)0x7fff001fedfe = t566;
    *(uint8_t*)0x7fff001fedfd = t567;
    *(uint8_t*)0x7fff001fedfc = t568;
    *(uint8_t*)0x7fff001fedfb = t569;
    *(uint8_t*)0x7fff001fedfa = t570;
    *(uint8_t*)0x7fff001fedf9 = t571;
    *(uint64_t*)0x7fff001fedf8 = t572;

    // 0x14173b5d9: add qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = 0x31;
    *(uint8_t*)0x7fff001fee06 = 0xc2;
    *(uint8_t*)0x7fff001fee05 = 0x5d;
    *(uint8_t*)0x7fff001fee04 = 0x5a;
    *(uint8_t*)0x7fff001fee03 = 0xb8;
    *(uint8_t*)0x7fff001fee02 = 0x49;
    *(uint8_t*)0x7fff001fee01 = 0xc4;
    *(uint64_t*)0x7fff001fee00 = v6433;

    // 0x14173b5f1: mov qword ptr [rbp - 0x20], r9
    *(uint8_t*)0x7fff001fee17 = 0xce;
    *(uint8_t*)0x7fff001fee16 = 0x3d;
    *(uint8_t*)0x7fff001fee15 = 0xa2;
    *(uint8_t*)0x7fff001fee14 = 0xa5;
    *(uint8_t*)0x7fff001fee13 = 0x47;
    *(uint8_t*)0x7fff001fee12 = 0xb6;
    *(uint8_t*)0x7fff001fee11 = 0x3b;
    *(uint64_t*)0x7fff001fee10 = v6507;

    // 0x14173b60d: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t573;
    *(uint8_t*)0x7fff001fedb6 = t574;
    *(uint8_t*)0x7fff001fedb5 = t575;
    *(uint8_t*)0x7fff001fedb4 = t576;
    *(uint8_t*)0x7fff001fedb3 = t577;
    *(uint8_t*)0x7fff001fedb2 = t578;
    *(uint8_t*)0x7fff001fedb1 = t579;
    *(uint64_t*)0x7fff001fedb0 = v6541;

    // 0x14173b630: mov qword ptr [r9], r12
    *(uint8_t*)0x7fff001fee47 = t558;
    *(uint8_t*)0x7fff001fee46 = t559;
    *(uint8_t*)0x7fff001fee45 = t560;
    *(uint8_t*)0x7fff001fee44 = t561;
    *(uint8_t*)0x7fff001fee43 = t562;
    *(uint8_t*)0x7fff001fee42 = t563;
    *(uint8_t*)0x7fff001fee41 = t564;
    *(uint64_t*)0x7fff001fee40 = v6414;

    // 0x14173b633: mov qword ptr [r9 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t580;
    *(uint8_t*)0x7fff001fee4e = t581;
    *(uint8_t*)0x7fff001fee4d = t582;
    *(uint8_t*)0x7fff001fee4c = t583;
    *(uint8_t*)0x7fff001fee4b = t584;
    *(uint8_t*)0x7fff001fee4a = t585;
    *(uint8_t*)0x7fff001fee49 = t586;
    *(uint64_t*)0x7fff001fee48 = v6585;

    // 0x14173b68c: mov qword ptr [r9 + 0x30], rbx
    *(uint8_t*)0x7fff001fee77 = t587;
    *(uint8_t*)0x7fff001fee76 = t588;
    *(uint8_t*)0x7fff001fee75 = t589;
    *(uint8_t*)0x7fff001fee74 = t590;
    *(uint8_t*)0x7fff001fee73 = t591;
    *(uint8_t*)0x7fff001fee72 = t592;
    *(uint8_t*)0x7fff001fee71 = t593;
    *(uint64_t*)0x7fff001fee70 = v6691;

    // 0x14173b6a5: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0xfa;
    *(uint8_t*)0x7fff001fedde = 0xa4;
    *(uint8_t*)0x7fff001feddd = 0x6b;
    *(uint8_t*)0x7fff001feddc = 0xd7;
    *(uint8_t*)0x7fff001feddb = 0x3a;
    *(uint8_t*)0x7fff001fedda = 0x32;
    *(uint8_t*)0x7fff001fedd9 = 0x4;
    *(uint64_t*)0x7fff001fedd8 = v6714;

    // 0x14173b6c8: mov qword ptr [r9 + 0x48], rax
    *(uint8_t*)0x7fff001fee8f = t594;
    *(uint8_t*)0x7fff001fee8e = t595;
    *(uint8_t*)0x7fff001fee8d = t596;
    *(uint8_t*)0x7fff001fee8c = t597;
    *(uint8_t*)0x7fff001fee8b = t598;
    *(uint8_t*)0x7fff001fee8a = t599;
    *(uint8_t*)0x7fff001fee89 = t600;
    *(uint64_t*)0x7fff001fee88 = v6748;

    // 0x14173b6f9: mov qword ptr [rbp - 0x70], r10
    *(uint8_t*)0x7fff001fedc7 = t601;
    *(uint8_t*)0x7fff001fedc6 = t602;
    *(uint8_t*)0x7fff001fedc5 = t603;
    *(uint8_t*)0x7fff001fedc4 = t604;
    *(uint8_t*)0x7fff001fedc3 = t605;
    *(uint8_t*)0x7fff001fedc2 = t606;
    *(uint8_t*)0x7fff001fedc1 = t607;
    *(uint64_t*)0x7fff001fedc0 = v6804;

    // 0x14173b704: mov qword ptr [r9 + 0x88], rdx
    *(uint8_t*)0x7fff001feecf = t608;
    *(uint8_t*)0x7fff001feece = t609;
    *(uint8_t*)0x7fff001feecd = t610;
    *(uint8_t*)0x7fff001feecc = t611;
    *(uint8_t*)0x7fff001feecb = t612;
    *(uint8_t*)0x7fff001feeca = t613;
    *(uint8_t*)0x7fff001feec9 = t614;
    *(uint64_t*)0x7fff001feec8 = v6826;

    // 0x14173b70b: mov qword ptr [r9 + 0xa8], r11
    *(uint8_t*)0x7fff001feeef = t615;
    *(uint8_t*)0x7fff001feeee = t616;
    *(uint8_t*)0x7fff001feeed = t617;
    *(uint8_t*)0x7fff001feeec = t618;
    *(uint8_t*)0x7fff001feeeb = t619;
    *(uint8_t*)0x7fff001feeea = t620;
    *(uint8_t*)0x7fff001feee9 = t621;
    *(uint64_t*)0x7fff001feee8 = v5965;

    // 0x14173b7c0: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v7013;

    // 0x14173b7e4: cmp rdi, r14
    *(bytes<0>*)<sym> = v7039;

    // 0x14173b7ed: cmp rdi, rdx
    *(bytes<0>*)<sym> = v7039;

    // 0x14173b83c: mov qword ptr [r12 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t622;
    *(uint8_t*)0x7fff001fef2e = t623;
    *(uint8_t*)0x7fff001fef2d = t624;
    *(uint8_t*)0x7fff001fef2c = t625;
    *(uint8_t*)0x7fff001fef2b = t626;
    *(uint8_t*)0x7fff001fef2a = t627;
    *(uint8_t*)0x7fff001fef29 = t628;
    *(uint64_t*)0x7fff001fef28 = v7193;

    // 0x14173b8ba: mov qword ptr [r12 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v7337;

    // 0x14173b94c: mov qword ptr [r12 + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = t629;
    *(uint8_t*)0x7fff001fef46 = t630;
    *(uint8_t*)0x7fff001fef45 = t631;
    *(uint8_t*)0x7fff001fef44 = t632;
    *(uint8_t*)0x7fff001fef43 = t633;
    *(uint8_t*)0x7fff001fef42 = t634;
    *(uint8_t*)0x7fff001fef41 = t635;
    *(uint64_t*)0x7fff001fef40 = v7454;

    // 0x14173b95b: mov qword ptr [r12 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t636;
    *(uint8_t*)0x7fff001fef66 = t637;
    *(uint8_t*)0x7fff001fef65 = t638;
    *(uint8_t*)0x7fff001fef64 = t639;
    *(uint8_t*)0x7fff001fef63 = t640;
    *(uint8_t*)0x7fff001fef62 = t641;
    *(uint8_t*)0x7fff001fef61 = t642;
    *(uint64_t*)0x7fff001fef60 = v7473;

    // 0x14173b9aa: mov qword ptr [r12 + 0x128], r9
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v7539;

    // 0x14173b9c5: mov qword ptr [r12 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t643;
    *(uint8_t*)0x7fff001fef96 = t644;
    *(uint8_t*)0x7fff001fef95 = t645;
    *(uint8_t*)0x7fff001fef94 = t646;
    *(uint8_t*)0x7fff001fef93 = t647;
    *(uint8_t*)0x7fff001fef92 = t648;
    *(uint8_t*)0x7fff001fef91 = t649;
    *(uint64_t*)0x7fff001fef90 = v7566;

    // 0x14173b9ea: mov qword ptr [r12 + 0x168], rdx
    *(uint64_t*)0x7fff001fefa8 = v7608;

    // 0x14173b9f2: mov qword ptr [r12 + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v7595;

    // 0x14173ba14: mov qword ptr [r12 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t650;
    *(uint8_t*)0x7fff001fefb6 = t651;
    *(uint8_t*)0x7fff001fefb5 = t652;
    *(uint8_t*)0x7fff001fefb4 = t653;
    *(uint8_t*)0x7fff001fefb3 = t654;
    *(uint8_t*)0x7fff001fefb2 = t655;
    *(uint8_t*)0x7fff001fefb1 = t656;
    *(uint64_t*)0x7fff001fefb0 = v7666;

    // 0x14173ba99: mov qword ptr [r12 + 0x198], rdi
    *(uint8_t*)0x7fff001fefdf = t657;
    *(uint8_t*)0x7fff001fefde = t658;
    *(uint8_t*)0x7fff001fefdd = t659;
    *(uint8_t*)0x7fff001fefdc = t660;
    *(uint8_t*)0x7fff001fefdb = t661;
    *(uint8_t*)0x7fff001fefda = t662;
    *(uint8_t*)0x7fff001fefd9 = t663;
    *(uint64_t*)0x7fff001fefd8 = v7816;

    // 0x14173bb22: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = t664;
    *(uint8_t*)0x7fff001fefe6 = t665;
    *(uint8_t*)0x7fff001fefe5 = t666;
    *(uint8_t*)0x7fff001fefe4 = t667;
    *(uint8_t*)0x7fff001fefe3 = t668;
    *(uint8_t*)0x7fff001fefe2 = t669;
    *(uint8_t*)0x7fff001fefe1 = t670;
    *(uint64_t*)0x7fff001fefe0 = v7957;

    // 0x14173bb34: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v7976;

    // 0x14173bb49: mov qword ptr [r12 + 0x1b0], rdx
    *(uint64_t*)0x7fff001feff0 = v7991;

    // 0x140390f23: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x39;
    *(uint8_t*)0x7fff001fee39 = 0xf;
    *(uint64_t*)0x7fff001fee38 = 0x140390f28;

    // 0x140390f30: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x39;
    *(uint8_t*)0x7fff001feff9 = 0xf;
    *(uint64_t*)0x7fff001feff8 = 0x140390f34;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t671;
    *(uint8_t*)0x7fff001feff6 = t672;
    *(uint8_t*)0x7fff001feff5 = t673;
    *(uint8_t*)0x7fff001feff4 = t674;
    *(uint8_t*)0x7fff001feff3 = t675;
    *(uint8_t*)0x7fff001feff2 = t676;
    *(uint8_t*)0x7fff001feff1 = t677;
    *(uint64_t*)0x7fff001feff0 = v8202;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t678;
    *(uint8_t*)0x7fff001fefee = t679;
    *(uint8_t*)0x7fff001fefed = t680;
    *(uint8_t*)0x7fff001fefec = t681;
    *(uint8_t*)0x7fff001fefeb = t682;
    *(uint8_t*)0x7fff001fefea = t683;
    *(uint8_t*)0x7fff001fefe9 = t684;
    *(uint64_t*)0x7fff001fefe8 = v8210;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t685;
    *(uint8_t*)0x7fff001fefe6 = t686;
    *(uint8_t*)0x7fff001fefe5 = t687;
    *(uint8_t*)0x7fff001fefe4 = t688;
    *(uint8_t*)0x7fff001fefe3 = t689;
    *(uint8_t*)0x7fff001fefe2 = t690;
    *(uint8_t*)0x7fff001fefe1 = t691;
    *(uint64_t*)0x7fff001fefe0 = v8242;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t692;
    *(uint8_t*)0x7fff001fefde = t693;
    *(uint8_t*)0x7fff001fefdd = t694;
    *(uint8_t*)0x7fff001fefdc = t695;
    *(uint8_t*)0x7fff001fefdb = t696;
    *(uint8_t*)0x7fff001fefda = t697;
    *(uint8_t*)0x7fff001fefd9 = t698;
    *(uint64_t*)0x7fff001fefd8 = v8240;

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
    *(uint8_t*)0x0 = t699;
    *(uint8_t*)0x0 = t699;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t700;
    *(uint8_t*)0x0 = t700;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t701;
    *(uint8_t*)0x0 = t701;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t702;
    *(uint8_t*)0x0 = t702;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t703;
    *(uint8_t*)0x0 = t703;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t704;
    *(uint8_t*)0x0 = t704;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t705;
    *(uint8_t*)0x0 = t705;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t706;
    *(uint8_t*)0x0 = t706;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t707;
    *(uint8_t*)0x0 = t707;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t708;
    *(uint8_t*)0x0 = t708;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t709;
    *(uint8_t*)0x0 = t709;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t710;
    *(uint8_t*)0x0 = t710;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t711;
    *(uint8_t*)0x0 = t711;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t712;
    *(uint8_t*)0x0 = t712;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t713;
    *(uint8_t*)0x0 = t713;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t714;
    *(uint8_t*)0x0 = t714;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t715;
    *(uint8_t*)0x0 = t715;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t716;
    *(uint8_t*)0x0 = t716;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t717;
    *(uint8_t*)0x0 = t717;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t718;
    *(uint8_t*)0x0 = t718;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t719;
    *(uint8_t*)0x0 = t719;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t720;
    *(uint8_t*)0x0 = t720;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t721;
    *(uint8_t*)0x0 = t721;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t722;
    *(uint8_t*)0x0 = t722;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t723;
    *(uint8_t*)0x0 = t723;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t724;
    *(uint8_t*)0x0 = t724;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t725;
    *(uint8_t*)0x0 = t725;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t726;
    *(uint8_t*)0x0 = t726;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t727;
    *(uint8_t*)0x0 = t727;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t728;
    *(uint8_t*)0x0 = t728;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t729;
    *(uint8_t*)0x0 = t729;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t730;
    *(uint8_t*)0x0 = t730;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t731;
    *(uint8_t*)0x0 = t731;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t732;
    *(uint8_t*)0x0 = t732;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t733;
    *(uint8_t*)0x0 = t733;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t734;
    *(uint8_t*)0x0 = t734;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t735;
    *(uint8_t*)0x0 = t735;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t736;
    *(uint8_t*)0x0 = t736;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t737;
    *(uint8_t*)0x0 = t737;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t738;
    *(uint8_t*)0x0 = t738;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t739;
    *(uint8_t*)0x0 = t739;

    // 0x17d7a31d5cd24664: add byte ptr [rax], al
    *(uint8_t*)0x0 = t740;
    *(uint8_t*)0x0 = t740;

    // 0x17d7a31d5cd24666: add byte ptr [rax], al
    *(uint8_t*)0x0 = t741;
    *(uint8_t*)0x0 = t741;
```
