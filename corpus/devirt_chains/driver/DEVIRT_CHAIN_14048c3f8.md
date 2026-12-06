# Devirtualized pseudocode — chain driver_14048c3f8

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14048c3f8` |
| seed | `0x19f83bae714e500` |
| insns_emulated | `3468` |
| expected_insns | `917` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1c18dc8517cfb05d` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 877 |
| raw mem_writes | 6070 |
| stmts after lifting | 2053 |
| constant-only writes before fold | 1205 |
| constant-only writes after fold  | 1205 |
| byte-stores coalesced | 105 |
| stmts killed by DCE | 626 |
| CSE duplicate RHS avoided | 54 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.50 |

## Final register state (meta.final_regs)

```
   rax = 0x1c18dc8517cf9ceb
   rcx = 0x7fff001ff080
   rdx = 0x7fff001ff0b0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x1c18dc8517cfb05f
```

## CSE common sub-expressions

```
    t1 = (v2998 - v3368)
    t2 = (v3384 + v3376)
    t3 = (v4041 - v3948)
    t4 = (v4288 ^ v4284)
    t5 = (v4290 * v4284)
    t6 = (v4301 >> 0x3c)
    t7 = (v4310 >> 0x20)
    t8 = (v4312 >> (zext<64>(extract<7:0>(v4303)) & 0x3f))
    t9 = (v4328 ^ v4326)
   t10 = (v4332 * v4326)
   t11 = (v4343 >> 0x3c)
   t12 = (v4352 >> 0x20)
   t13 = (v4354 >> (zext<64>(extract<7:0>(v4345)) & 0x3f))
   t14 = (v4319 ^ v4297)
   t15 = (v4368 * v4284)
   t16 = (v4361 ^ v4339)
   t17 = (v4379 * v4326)
   t18 = (v4386 ^ v4375)
   t19 = (v4397 + v4390)
   t20 = (v4409 ^ v4407)
   t21 = (v4411 * v4407)
   t22 = (v4422 >> 0x3c)
   t23 = (v4431 >> 0x20)
   t24 = (v4433 >> (zext<64>(extract<7:0>(v4424)) & 0x3f))
   t25 = (v4440 ^ v4418)
   t26 = (v4447 * v4407)
   t27 = (v4454 ^ v4375)
   t28 = (v4465 ^ v4458)
   t29 = (v4476 ^ v4474)
   t30 = (v4478 * v4474)
   t31 = (v4489 >> 0x3c)
   t32 = (v4498 >> 0x20)
   t33 = (v4500 >> (zext<64>(extract<7:0>(v4491)) & 0x3f))
   t34 = (v4507 ^ v4485)
   t35 = (v4514 * v4474)
   t36 = (v4521 ^ v4375)
   t37 = (v4532 ^ v4525)
   t38 = (v4534 | v4467)
   t39 = concat(0x0, ((v4553 == 1) ? 0x1 : 0x0))
   t40 = (v4559 ^ v4557)
   t41 = (v4561 * v4557)
   t42 = (v4572 >> 0x3c)
   t43 = (v4581 >> 0x20)
   t44 = (v4583 >> (zext<64>(extract<7:0>(v4574)) & 0x3f))
   t45 = (v4590 ^ v4568)
   t46 = (v4597 * v4557)
   t47 = (v4604 ^ v4375)
   t48 = concat(0x0, ((v4630 == 1) ? 0x1 : 0x0))
   t49 = zext<?>(v4634)
   t50 = (v4635 * v4399)
   t51 = (v4650 ^ v4646)
   t52 = (v4652 * v4646)
   t53 = (v4663 >> 0x3c)
   t54 = (v4672 >> 0x20)
   t55 = (v4674 >> (zext<64>(extract<7:0>(v4665)) & 0x3f))
   t56 = (v4681 ^ v4659)
   t57 = (v4697 ^ v4695)
   t58 = (v4699 * v4695)
   t59 = (v4710 >> 0x3c)
   t60 = (v4719 >> 0x20)
   t61 = (v4721 >> (zext<64>(extract<7:0>(v4712)) & 0x3f))
   t62 = (v4688 * v4646)
   t63 = (v4728 ^ v4706)
   t64 = (v4739 * v4695)
   t65 = (v4746 ^ v4735)
   t66 = (v4759 ^ v4757)
   t67 = (v4761 * v4757)
   t68 = (v4772 >> 0x3c)
   t69 = (v4781 >> 0x20)
   t70 = (v4783 >> (zext<64>(extract<7:0>(v4774)) & 0x3f))
   t71 = (v4797 ^ v4750)
   t72 = (v4790 ^ v4768)
   t73 = (v4806 * v4757)
   t74 = (v4813 ^ v4735)
   t75 = (v4824 ^ v4817)
   t76 = (v4864 - v4642)
   t77 = (v4866 + 0xb103)
   t78 = (v4826 | v4799)
   t79 = concat(extract<63:8>(v4768), ((v4891 == 1) ? 0x1 : 0x0))
   t80 = (v4897 ^ v4895)
   t81 = (v4899 * v4895)
   t82 = (v4910 >> 0x3c)
   t83 = (v4919 >> 0x20)
   t84 = (v4921 >> (zext<64>(extract<7:0>(v4912)) & 0x3f))
   t85 = (v4928 ^ v4906)
   t86 = (v4948 * v4895)
   t87 = concat(0x0, (0x1 & ((v4891 == 1) ? 0x1 : 0x0)))
   t88 = (v4955 ^ v4735)
   t89 = concat(0x0, ((v4988 == 1) ? 0x1 : 0x0))
   t90 = (v4648 ^ v4994)
   t91 = (v4996 * v4994)
   t92 = (v5007 >> 0x3c)
   t93 = (v5016 >> 0x20)
   t94 = (v5018 >> (zext<64>(extract<7:0>(v5009)) & 0x3f))
   t95 = zext<?>(v5033)
   t96 = zext<?>(v5036)
   t97 = (v5025 ^ v5003)
   t98 = (v5055 * v4994)
   t99 = (v5062 ^ v4735)
  t100 = (v5073 + v4642)
  t101 = (v4642 + v4882)
  t102 = (v5066 - v5094)
  t103 = (v5110 + v5102)
  t104 = (v5112 * v5037)
  t105 = (v5094 + v5311)
  t106 = (v5345 - v5337)
  t107 = (v5547 - v5337)
  t108 = (v5565 + v5557)
  t109 = (v5600 - v5592)
  t110 = (v5958 + v5956)
  t111 = (v5960 + v5948)
  t112 = (v6074 - v5337)
  t113 = (v6113 + v6105)
  t114 = (v4882 + v5075)
  t115 = (v6123 + v5311)
  t116 = (v6155 + v6147)
  t117 = (v6323 * v6325)
  t118 = (v6331 - v6327)
  t119 = (v6341 + v6333)
  t120 = (v5996 - v6327)
  t121 = (v6373 + v6365)
  t122 = (v6017 - v6327)
  t123 = (v6405 + v6413)
  t124 = (v6325 - v6423)
  t125 = (v6439 + v6423)
  t126 = (v6491 + v6483)
  t127 = (v6621 * v6314)
  t128 = (v6601 - v6629)
  t129 = (v6676 + v6668)
  t130 = (v6711 + v6703)
  t131 = (v6743 * v6745)
  t132 = (v6745 - v6751)
  t133 = (v6761 * v6753)
  t134 = (v6751 + v6763)
  t135 = (v6747 - v6767)
  t136 = (v6783 - v6767)
  t137 = (v6801 + v6793)
  t138 = (v6753 - v6811)
  t139 = (v6884 - v6886)
  t140 = (v6896 + v6888)
  t141 = (v6646 * v6898)
  t142 = (v6912 - v6906)
  t143 = (v6932 + v6930)
  t144 = (v6898 - v6906)
  t145 = (v6906 + v6920)
  t146 = (v6980 + v6972)
  t147 = (v7025 * v6316)
  t148 = (v7033 - v7027)
  t149 = (v7051 + v7049)
  t150 = (v7015 + v7065)
  t151 = (v7081 - v7065)
  t152 = (v7017 - v7065)
  t153 = (v7164 * v7166)
  t154 = (v7166 + v7156)
  t155 = (v6316 * v7172)
  t156 = (v7168 + v7156)
  t157 = (v7184 - v7180)
  t158 = (v7156 + v2955)
  t159 = (v7204 - v7180)
  t160 = (v7172 - v7180)
  t161 = (v7212 + v7180)
  t162 = (v7288 + v7280)
  t163 = (v7362 + v5075)
  t164 = (v7399 + v7391)
  t165 = (v7421 + v7413)
  t166 = (v7435 + v6629)
  t167 = (v7483 + v7475)
  t168 = (v7485 + v6171)
  t169 = extract<63:56>(v2048)
  t170 = extract<55:48>(v2048)
  t171 = extract<47:40>(v2048)
  t172 = extract<39:32>(v2048)
  t173 = extract<31:24>(v2048)
  t174 = extract<23:16>(v2048)
  t175 = extract<15:8>(v2048)
  t176 = extract<63:56>(v2050)
  t177 = extract<55:48>(v2050)
  t178 = extract<47:40>(v2050)
  t179 = extract<39:32>(v2050)
  t180 = extract<31:24>(v2050)
  t181 = extract<23:16>(v2050)
  t182 = extract<15:8>(v2050)
  t183 = extract<63:56>(v2054)
  t184 = extract<55:48>(v2054)
  t185 = extract<47:40>(v2054)
  t186 = extract<39:32>(v2054)
  t187 = extract<31:24>(v2054)
  t188 = extract<23:16>(v2054)
  t189 = extract<15:8>(v2054)
  t190 = extract<63:56>(v2058)
  t191 = extract<55:48>(v2058)
  t192 = extract<47:40>(v2058)
  t193 = extract<39:32>(v2058)
  t194 = extract<31:24>(v2058)
  t195 = extract<23:16>(v2058)
  t196 = extract<15:8>(v2058)
  t197 = extract<63:56>(v2056)
  t198 = extract<55:48>(v2056)
  t199 = extract<47:40>(v2056)
  t200 = extract<39:32>(v2056)
  t201 = extract<31:24>(v2056)
  t202 = extract<23:16>(v2056)
  t203 = extract<15:8>(v2056)
  t204 = extract<63:56>(v2051)
  t205 = extract<55:48>(v2051)
  t206 = extract<47:40>(v2051)
  t207 = extract<39:32>(v2051)
  t208 = extract<31:24>(v2051)
  t209 = extract<23:16>(v2051)
  t210 = extract<15:8>(v2051)
  t211 = extract<63:56>(v2053)
  t212 = extract<55:48>(v2053)
  t213 = extract<47:40>(v2053)
  t214 = extract<39:32>(v2053)
  t215 = extract<31:24>(v2053)
  t216 = extract<23:16>(v2053)
  t217 = extract<15:8>(v2053)
  t218 = extract<63:56>(v2055)
  t219 = extract<55:48>(v2055)
  t220 = extract<47:40>(v2055)
  t221 = extract<39:32>(v2055)
  t222 = extract<31:24>(v2055)
  t223 = extract<23:16>(v2055)
  t224 = extract<15:8>(v2055)
  t225 = extract<63:56>(v2057)
  t226 = extract<55:48>(v2057)
  t227 = extract<47:40>(v2057)
  t228 = extract<39:32>(v2057)
  t229 = extract<31:24>(v2057)
  t230 = extract<23:16>(v2057)
  t231 = extract<15:8>(v2057)
  t232 = extract<63:56>(v2403)
  t233 = extract<55:48>(v2403)
  t234 = extract<47:40>(v2403)
  t235 = extract<39:32>(v2403)
  t236 = extract<31:24>(v2403)
  t237 = extract<23:16>(v2403)
  t238 = extract<15:8>(v2403)
  t239 = extract<63:56>(v2059)
  t240 = extract<55:48>(v2059)
  t241 = extract<47:40>(v2059)
  t242 = extract<39:32>(v2059)
  t243 = extract<31:24>(v2059)
  t244 = extract<23:16>(v2059)
  t245 = extract<15:8>(v2059)
  t246 = extract<63:56>(v2049)
  t247 = extract<55:48>(v2049)
  t248 = extract<47:40>(v2049)
  t249 = extract<39:32>(v2049)
  t250 = extract<31:24>(v2049)
  t251 = extract<23:16>(v2049)
  t252 = extract<15:8>(v2049)
  t253 = extract<63:56>(v2805)
  t254 = extract<55:48>(v2805)
  t255 = extract<47:40>(v2805)
  t256 = extract<39:32>(v2805)
  t257 = extract<31:24>(v2805)
  t258 = extract<23:16>(v2805)
  t259 = extract<15:8>(v2805)
  t260 = extract<63:56>(v2913)
  t261 = extract<55:48>(v2913)
  t262 = extract<47:40>(v2913)
  t263 = extract<39:32>(v2913)
  t264 = extract<31:24>(v2913)
  t265 = extract<23:16>(v2913)
  t266 = extract<15:8>(v2913)
  t267 = extract<63:56>(v2955)
  t268 = extract<55:48>(v2955)
  t269 = extract<47:40>(v2955)
  t270 = extract<39:32>(v2955)
  t271 = extract<31:24>(v2955)
  t272 = extract<23:16>(v2955)
  t273 = extract<15:8>(v2955)
  t274 = extract<63:56>(v2983)
  t275 = extract<55:48>(v2983)
  t276 = extract<47:40>(v2983)
  t277 = extract<39:32>(v2983)
  t278 = extract<31:24>(v2983)
  t279 = extract<23:16>(v2983)
  t280 = extract<15:8>(v2983)
  t281 = extract<63:56>(v3000)
  t282 = extract<55:48>(v3000)
  t283 = extract<47:40>(v3000)
  t284 = extract<39:32>(v3000)
  t285 = extract<31:24>(v3000)
  t286 = extract<23:16>(v3000)
  t287 = extract<15:8>(v3000)
  t288 = extract<63:56>(v3024)
  t289 = extract<55:48>(v3024)
  t290 = extract<47:40>(v3024)
  t291 = extract<39:32>(v3024)
  t292 = extract<31:24>(v3024)
  t293 = extract<23:16>(v3024)
  t294 = extract<15:8>(v3024)
  t295 = extract<31:24>(v2998)
  t296 = extract<23:16>(v2998)
  t297 = extract<15:8>(v2998)
  t298 = extract<31:0>(v2998)
  t299 = (v4608 - v4615)
  t300 = (extract<31:0>(v4632) & extract<31:0>(v4555))
  t301 = (v4966 - v4973)
  t302 = (0x1 & ((v4891 == 1) ? 0x1 : 0x0))
  t303 = zext<?>(v5032)
  t304 = (extract<31:0>(v4992) & v5033)
  t305 = extract<63:56>(v5037)
  t306 = extract<55:48>(v5037)
  t307 = extract<47:40>(v5037)
  t308 = extract<39:32>(v5037)
  t309 = extract<31:24>(v5036)
  t310 = extract<23:16>(v5036)
  t311 = extract<15:8>(v5036)
  t312 = extract<63:56>(v5075)
  t313 = extract<55:48>(v5075)
  t314 = extract<47:40>(v5075)
  t315 = extract<39:32>(v5075)
  t316 = extract<31:24>(v5075)
  t317 = extract<23:16>(v5075)
  t318 = extract<15:8>(v5075)
  t319 = extract<63:56>(v5311)
  t320 = extract<55:48>(v5311)
  t321 = extract<47:40>(v5311)
  t322 = extract<39:32>(v5311)
  t323 = extract<31:24>(v5311)
  t324 = extract<23:16>(v5311)
  t325 = extract<15:8>(v5311)
  t326 = extract<63:56>(v5968)
  t327 = extract<55:48>(v5968)
  t328 = extract<47:40>(v5968)
  t329 = extract<39:32>(v5968)
  t330 = extract<31:24>(v5968)
  t331 = extract<23:16>(v5968)
  t332 = extract<15:8>(v5968)
  t333 = extract<63:56>(v6171)
  t334 = extract<55:48>(v6171)
  t335 = extract<47:40>(v6171)
  t336 = extract<39:32>(v6171)
  t337 = extract<31:24>(v6171)
  t338 = extract<23:16>(v6171)
  t339 = extract<15:8>(v6171)
  t340 = extract<63:56>(v6515)
  t341 = extract<55:48>(v6515)
  t342 = extract<47:40>(v6515)
  t343 = extract<39:32>(v6515)
  t344 = extract<31:24>(v6515)
  t345 = extract<23:16>(v6515)
  t346 = extract<15:8>(v6515)
  t347 = extract<63:56>(v6505)
  t348 = extract<55:48>(v6505)
  t349 = extract<47:40>(v6505)
  t350 = extract<39:32>(v6505)
  t351 = extract<31:24>(v6505)
  t352 = extract<23:16>(v6505)
  t353 = extract<15:8>(v6505)
  t354 = extract<63:56>(v6629)
  t355 = extract<55:48>(v6629)
  t356 = extract<47:40>(v6629)
  t357 = extract<39:32>(v6629)
  t358 = extract<31:24>(v6629)
  t359 = extract<23:16>(v6629)
  t360 = extract<15:8>(v6629)
  t361 = extract<63:56>(v6863)
  t362 = extract<55:48>(v6863)
  t363 = extract<47:40>(v6863)
  t364 = extract<39:32>(v6863)
  t365 = extract<31:24>(v6863)
  t366 = extract<23:16>(v6863)
  t367 = extract<15:8>(v6863)
  t368 = extract<63:56>(v6994)
  t369 = extract<55:48>(v6994)
  t370 = extract<47:40>(v6994)
  t371 = extract<39:32>(v6994)
  t372 = extract<31:24>(v6994)
  t373 = extract<23:16>(v6994)
  t374 = extract<15:8>(v6994)
  t375 = extract<63:56>(v7123)
  t376 = extract<55:48>(v7123)
  t377 = extract<47:40>(v7123)
  t378 = extract<39:32>(v7123)
  t379 = extract<31:24>(v7123)
  t380 = extract<23:16>(v7123)
  t381 = extract<15:8>(v7123)
  t382 = extract<63:56>(v7302)
  t383 = extract<55:48>(v7302)
  t384 = extract<47:40>(v7302)
  t385 = extract<39:32>(v7302)
  t386 = extract<31:24>(v7302)
  t387 = extract<23:16>(v7302)
  t388 = extract<15:8>(v7302)
  t389 = extract<63:56>(v7370)
  t390 = extract<55:48>(v7370)
  t391 = extract<47:40>(v7370)
  t392 = extract<39:32>(v7370)
  t393 = extract<31:24>(v7370)
  t394 = extract<23:16>(v7370)
  t395 = extract<15:8>(v7370)
  t396 = extract<7:0>(v7561)
  t397 = (0x2 * extract<7:0>(v7561))
  t398 = (0x3 * extract<7:0>(v7561))
  t399 = (0x4 * extract<7:0>(v7561))
  t400 = (0x5 * extract<7:0>(v7561))
  t401 = (0x6 * extract<7:0>(v7561))
  t402 = (0x7 * extract<7:0>(v7561))
  t403 = (0x8 * extract<7:0>(v7561))
  t404 = (0x9 * extract<7:0>(v7561))
  t405 = (0xa * extract<7:0>(v7561))
  t406 = (0xb * extract<7:0>(v7561))
  t407 = (0xc * extract<7:0>(v7561))
  t408 = (0xd * extract<7:0>(v7561))
  t409 = (0xe * extract<7:0>(v7561))
  t410 = (0xf * extract<7:0>(v7561))
  t411 = (0x10 * extract<7:0>(v7561))
  t412 = (0x11 * extract<7:0>(v7561))
  t413 = (0x12 * extract<7:0>(v7561))
  t414 = (0x13 * extract<7:0>(v7561))
  t415 = (0x14 * extract<7:0>(v7561))
  t416 = (0x15 * extract<7:0>(v7561))
  t417 = (0x16 * extract<7:0>(v7561))
  t418 = (0x17 * extract<7:0>(v7561))
  t419 = (0x18 * extract<7:0>(v7561))
  t420 = (0x19 * extract<7:0>(v7561))
  t421 = (0x1a * extract<7:0>(v7561))
  t422 = (0x1b * extract<7:0>(v7561))
  t423 = (0x1c * extract<7:0>(v7561))
  t424 = (0x1d * extract<7:0>(v7561))
  t425 = (0x1e * extract<7:0>(v7561))
  t426 = (0x1f * extract<7:0>(v7561))
  t427 = (0x20 * extract<7:0>(v7561))
  t428 = (0x21 * extract<7:0>(v7561))
  t429 = (0x22 * extract<7:0>(v7561))
  t430 = (0x23 * extract<7:0>(v7561))
  t431 = (0x24 * extract<7:0>(v7561))
  t432 = (0x25 * extract<7:0>(v7561))
  t433 = (0x26 * extract<7:0>(v7561))
  t434 = (0x27 * extract<7:0>(v7561))
  t435 = (0x28 * extract<7:0>(v7561))
  t436 = (0x29 * extract<7:0>(v7561))
  t437 = (0x2a * extract<7:0>(v7561))
  t438 = (0x2b * extract<7:0>(v7561))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14152a66c: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1418ce2ec: mov rbp, rsp
    rbp = v2770;

    // 0x1418ce2f6: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1418ce2fe: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x1418ce307: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x1418ce330: mov r10, qword ptr [r12 + 0xa8]
    r10 = v2315;

    // 0x1418ce363: mov rdx, r11
    rdx = v2881;

    // 0x1418ce369: mov rsi, rdx
    rsi = v2885;

    // 0x1418ce37c: mov rsi, qword ptr [r12 + 0x30]
    rsi = v2050;

    // 0x1418ce38e: imul rdi, rsi
    rdi = v2905;

    // 0x1418ce398: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2054;

    // 0x1418ce3aa: mov rbx, qword ptr [r12 + 0xc0]
    rbx = v2390;

    // 0x1418ce3b9: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x1418ce3c8: mov r14, qword ptr [r12 + 0xf0]
    r14 = v2406;

    // 0x1418ce3d0: mov rcx, qword ptr [r12 + 0x100]
    rcx = v2055;

    // 0x1418ce3d8: mov rdi, qword ptr [r12 + 0x158]
    rdi = v2059;

    // 0x1418ce3e8: mov rdi, qword ptr [r12 + 0x170]
    rdi = v2049;

    // 0x1418ce412: mov rdi, rdx
    rdi = v2885;

    // 0x1418ce425: imul r8, rsi
    r8 = v3079;

    // 0x1418ce45a: imul rdi, rsi
    rdi = v3147;

    // 0x1418ce472: mov rax, r10
    rax = v2848;

    // 0x1418ce4f7: sub rsi, rdx
    rsi = v3333;

    // 0x1418ce517: sub rcx, rsi
    rcx = t1;

    // 0x1418ce524: add r8, rcx
    r8 = t2;

    // 0x1418ce538: add rcx, r8
    rcx = v3396;

    // 0x1418ce53b: add rdx, r11
    rdx = v2881;

    // 0x1418ce550: mov r12, r13
    r12 = v2818;

    // 0x1418ce5b3: imul rdx, r10
    rdx = v3543;

    // 0x1418ce5e7: mov rax, qword ptr [rcx + r11]
    rax = v3408;

    // 0x1418ce5fd: add r11, rdi
    r11 = v3620;

    // 0x1418ce600: sub rsi, rdi
    rsi = v3628;

    // 0x1418ce610: mov r8, rax
    r8 = v3669;

    // 0x1418ce613: mov rsi, r14
    rsi = v2996;

    // 0x1418ce624: mov rax, rsi
    rax = v3681;

    // 0x1418ce62a: mov rcx, rax
    rcx = v3692;

    // 0x1418ce666: add rax, rcx
    rax = v3697;

    // 0x1418ce675: lea rsi, [rax + rcx]
    rsi = v3794;

    // 0x1418ce67c: add rcx, rcx
    rcx = v3798;

    // 0x1418ce67f: mov rdi, rsi
    rdi = v3796;

    // 0x1418ce682: sub rsi, rcx
    rsi = v3796;

    // 0x1418ce688: mov r8, rax
    r8 = v3778;

    // 0x1418ce69c: mov rdx, rax
    rdx = v3778;

    // 0x1418ce6d3: mov r13, r8
    r13 = v3948;

    // 0x1418ce6d6: mov rdi, r14
    rdi = v2996;

    // 0x1418ce6e7: mov rax, rdi
    rax = v3959;

    // 0x1418ce6ed: mov rsi, rax
    rsi = v3970;

    // 0x1418ce712: mov rax, rcx
    rax = v4000;

    // 0x1418ce71a: mov rcx, qword ptr [rbp - 0x60]
    rcx = v2955;

    // 0x1418ce71e: sub rcx, r8
    rcx = t3;

    // 0x1418ce725: add rax, rsi
    rax = v3975;

    // 0x1418ce734: add rsi, rax
    rsi = v4071;

    // 0x1418ce744: add rdi, rdi
    rdi = v4083;

    // 0x1418ce747: mov r8, rsi
    r8 = v4073;

    // 0x1418ce74a: sub rsi, rdi
    rsi = v4073;

    // 0x1418ce750: mov rbx, rax
    rbx = v4055;

    // 0x1418ce763: mov rdi, rax
    rdi = v4055;

    // 0x1418ce7a1: mov rax, rbx
    rax = v4235;

    // 0x1418ce7a4: sub rax, rcx
    rax = v4254;

    // 0x1418ce7a7: add rcx, r13
    rcx = v3955;

    // 0x1418ce7ae: add rax, rcx
    rax = v4264;

    // 0x1418ce7bb: mov r14, qword ptr [rbp - 8]
    r14 = v2805;

    // 0x1418ce7bf: mov rdi, r14
    rdi = v4286;

    // 0x1418ce7c2: xor rdi, rsi
    rdi = t4;

    // 0x1418ce7c5: imul rdi, rsi
    rdi = t5;

    // 0x1418ce7c9: mov rcx, rdi
    rcx = v4297;

    // 0x1418ce7cc: shr rcx, 0x3c
    rcx = t6;

    // 0x1418ce7d0: mov rdx, rdi
    rdx = v4297;

    // 0x1418ce7d3: shr rdx, 0x20
    rdx = t7;

    // 0x1418ce7d7: shr rdx, cl
    rdx = t8;

    // 0x1418ce7e4: mov rbx, r14
    rbx = v4286;

    // 0x1418ce7e7: mov r9, r14
    r9 = v4286;

    // 0x1418ce7ea: xor rbx, r8
    rbx = t9;

    // 0x1418ce7ed: imul rbx, r8
    rbx = t10;

    // 0x1418ce7f1: mov rcx, rbx
    rcx = v4339;

    // 0x1418ce7f4: shr rcx, 0x3c
    rcx = t11;

    // 0x1418ce7f8: mov r14, rbx
    r14 = v4339;

    // 0x1418ce7fb: shr r14, 0x20
    r14 = t12;

    // 0x1418ce7ff: shr r14, cl
    r14 = t13;

    // 0x1418ce802: xor rdx, rdi
    rdx = t14;

    // 0x1418ce805: imul rdx, rsi
    rdx = t15;

    // 0x1418ce809: xor r14, rbx
    r14 = t16;

    // 0x1418ce80c: imul r14, r8
    r14 = t17;

    // 0x1418ce810: xor r14, rdx
    r14 = t18;

    // 0x1418ce81d: add rsi, r14
    rsi = t19;

    // 0x1418ce82a: mov r8, r9
    r8 = v4330;

    // 0x1418ce82d: xor r8, rdi
    r8 = t20;

    // 0x1418ce830: imul r8, rdi
    r8 = t21;

    // 0x1418ce834: mov rcx, r8
    rcx = v4418;

    // 0x1418ce837: shr rcx, 0x3c
    rcx = t22;

    // 0x1418ce83b: mov rbx, r8
    rbx = v4418;

    // 0x1418ce83e: shr rbx, 0x20
    rbx = t23;

    // 0x1418ce842: shr rbx, cl
    rbx = t24;

    // 0x1418ce845: xor rbx, r8
    rbx = t25;

    // 0x1418ce848: imul rbx, rdi
    rbx = t26;

    // 0x1418ce84c: xor rbx, rdx
    rbx = t27;

    // 0x1418ce859: xor r8, rbx
    r8 = t28;

    // 0x1418ce866: mov rbx, r9
    rbx = v4330;

    // 0x1418ce869: xor rbx, rdi
    rbx = t29;

    // 0x1418ce86c: imul rbx, rdi
    rbx = t30;

    // 0x1418ce870: mov rcx, rbx
    rcx = v4485;

    // 0x1418ce873: shr rcx, 0x3c
    rcx = t31;

    // 0x1418ce877: mov r14, rbx
    r14 = v4485;

    // 0x1418ce87a: shr r14, 0x20
    r14 = t32;

    // 0x1418ce87e: shr r14, cl
    r14 = t33;

    // 0x1418ce881: xor r14, rbx
    r14 = t34;

    // 0x1418ce884: imul r14, rdi
    r14 = t35;

    // 0x1418ce888: xor r14, rdx
    r14 = t36;

    // 0x1418ce895: xor rcx, r14
    rcx = t37;

    // 0x1418ce89a: or rcx, r8
    rcx = t38;

    // 0x1418ce89d: sete dil
    rdi = t39;

    // 0x1418ce8ab: mov rbx, r9
    rbx = v4330;

    // 0x1418ce8ae: xor rbx, r8
    rbx = t40;

    // 0x1418ce8b1: imul rbx, r8
    rbx = t41;

    // 0x1418ce8b5: mov rcx, rbx
    rcx = v4568;

    // 0x1418ce8b8: shr rcx, 0x3c
    rcx = t42;

    // 0x1418ce8bc: mov r14, rbx
    r14 = v4568;

    // 0x1418ce8bf: shr r14, 0x20
    r14 = t43;

    // 0x1418ce8c3: shr r14, cl
    r14 = t44;

    // 0x1418ce8c6: xor r14, rbx
    r14 = t45;

    // 0x1418ce8c9: imul r14, r8
    r14 = t46;

    // 0x1418ce8cd: xor r14, rdx
    r14 = t47;

    // 0x1418ce8e0: sete r15b
    r15 = t48;

    // 0x1418ce8e4: and r15d, edi
    r15 = t49;

    // 0x1418ce8e7: imul r15, rsi
    r15 = t50;

    // 0x1418ce8f5: mov r9, qword ptr [rbp - 0x28]
    r9 = v3000;

    // 0x1418ce8f9: mov rdi, r9
    rdi = v4648;

    // 0x1418ce8fc: xor rdi, rsi
    rdi = t51;

    // 0x1418ce8ff: imul rdi, rsi
    rdi = t52;

    // 0x1418ce903: mov rcx, rdi
    rcx = v4659;

    // 0x1418ce906: shr rcx, 0x3c
    rcx = t53;

    // 0x1418ce90a: mov rdx, rdi
    rdx = v4659;

    // 0x1418ce90d: shr rdx, 0x20
    rdx = t54;

    // 0x1418ce911: shr rdx, cl
    rdx = t55;

    // 0x1418ce914: xor rdx, rdi
    rdx = t56;

    // 0x1418ce921: mov r14, r9
    r14 = v4648;

    // 0x1418ce924: xor r14, rbx
    r14 = t57;

    // 0x1418ce927: imul r14, rbx
    r14 = t58;

    // 0x1418ce92b: mov rcx, r14
    rcx = v4706;

    // 0x1418ce92e: shr rcx, 0x3c
    rcx = t59;

    // 0x1418ce932: mov rdi, r14
    rdi = v4706;

    // 0x1418ce935: shr rdi, 0x20
    rdi = t60;

    // 0x1418ce939: shr rdi, cl
    rdi = t61;

    // 0x1418ce93c: imul rdx, rsi
    rdx = t62;

    // 0x1418ce940: xor rdi, r14
    rdi = t63;

    // 0x1418ce943: imul rdi, rbx
    rdi = t64;

    // 0x1418ce947: xor rdi, rdx
    rdi = t65;

    // 0x1418ce954: mov rbx, r9
    rbx = v4648;

    // 0x1418ce957: xor rbx, rsi
    rbx = t66;

    // 0x1418ce95a: imul rbx, rsi
    rbx = t67;

    // 0x1418ce95e: mov rcx, rbx
    rcx = v4768;

    // 0x1418ce961: shr rcx, 0x3c
    rcx = t68;

    // 0x1418ce965: mov r14, rbx
    r14 = v4768;

    // 0x1418ce968: shr r14, 0x20
    r14 = t69;

    // 0x1418ce96c: shr r14, cl
    r14 = t70;

    // 0x1418ce979: xor rcx, rdi
    rcx = t71;

    // 0x1418ce97c: xor r14, rbx
    r14 = t72;

    // 0x1418ce97f: imul r14, rsi
    r14 = t73;

    // 0x1418ce983: xor r14, rdx
    r14 = t74;

    // 0x1418ce990: xor rdi, r14
    rdi = t75;

    // 0x1418ce9ae: sub r8, r15
    r8 = t76;

    // 0x1418ce9b1: add r8, 0xb103
    r8 = t77;

    // 0x1418ce9b8: imul r8, rsi
    r8 = v4874;

    // 0x1418ce9bc: or rdi, rcx
    rdi = t78;

    // 0x1418ce9bf: sete bl
    rbx = t79;

    // 0x1418ce9cc: mov r14, r9
    r14 = v4648;

    // 0x1418ce9cf: xor r14, rdi
    r14 = t80;

    // 0x1418ce9d2: imul r14, rdi
    r14 = t81;

    // 0x1418ce9d6: mov rcx, r14
    rcx = v4906;

    // 0x1418ce9d9: shr rcx, 0x3c
    rcx = t82;

    // 0x1418ce9dd: mov r13, r14
    r13 = v4906;

    // 0x1418ce9e0: shr r13, 0x20
    r13 = t83;

    // 0x1418ce9e4: shr r13, cl
    r13 = t84;

    // 0x1418ce9e7: mov rcx, qword ptr [rbp - 0x48]
    rcx = v3752;

    // 0x1418ce9ef: xor r13, r14
    r13 = t85;

    // 0x1418ce9f2: imul r13, rdi
    r13 = t86;

    // 0x1418ce9f6: and r10b, bl
    r10 = t87;

    // 0x1418ce9f9: xor r13, rdx
    r13 = t88;

    // 0x1418cea0b: sete cl
    rcx = t89;

    // 0x1418cea0e: mov rsi, rcx
    rsi = v4990;

    // 0x1418cea1b: xor r9, rax
    r9 = t90;

    // 0x1418cea1e: imul r9, rax
    r9 = t91;

    // 0x1418cea22: mov rcx, r9
    rcx = v5003;

    // 0x1418cea25: shr rcx, 0x3c
    rcx = t92;

    // 0x1418cea29: mov rdi, r9
    rdi = v5003;

    // 0x1418cea2c: shr rdi, 0x20
    rdi = t93;

    // 0x1418cea30: shr rdi, cl
    rdi = t94;

    // 0x1418cea33: movzx ecx, r10b
    rcx = t95;

    // 0x1418cea37: and esi, ecx
    rsi = t96;

    // 0x1418cea3d: xor rdi, r9
    rdi = t97;

    // 0x1418cea40: imul rdi, rax
    rdi = t98;

    // 0x1418cea44: xor rdi, rdx
    rdi = t99;

    // 0x1418cea47: mov rax, qword ptr [rbp - 0x30]
    rax = v2792;

    // 0x1418cea4b: add rax, r15
    rax = t100;

    // 0x1418cea52: add r15, r8
    r15 = t101;

    // 0x1418cea55: sub rdi, r15
    rdi = t102;

    // 0x1418cea62: add r14, rdi
    r14 = t103;

    // 0x1418cea7e: mov r9, rax
    r9 = v5122;

    // 0x1418cea81: xor r9, rdi
    r9 = v5126;

    // 0x1418cea88: mov rcx, r9
    rcx = v5137;

    // 0x1418cea8f: mov rdx, r9
    rdx = v5137;

    // 0x1418ceaa3: mov r11, rax
    r11 = v5122;

    // 0x1418ceaa6: xor r11, r10
    r11 = v5166;

    // 0x1418ceaad: mov rcx, r11
    rcx = v5177;

    // 0x1418ceab4: mov rbx, r11
    rbx = v5177;

    // 0x1418ceae6: mov r10, rax
    r10 = v5122;

    // 0x1418ceae9: xor r10, r9
    r10 = v5244;

    // 0x1418ceaf0: mov rcx, r10
    rcx = v5255;

    // 0x1418ceaf7: mov r11, r10
    r11 = v5255;

    // 0x1418ceb18: imul r14, rsi
    r14 = t104;

    // 0x1418ceb23: mov rsi, qword ptr [rbp - 0x20]
    rsi = v2867;

    // 0x1418ceb2a: add r15, r14
    r15 = t105;

    // 0x1418ceb37: sub r12, r15
    r12 = t106;

    // 0x1418ceb5c: mov r9, rax
    r9 = v5122;

    // 0x1418ceb5f: xor r9, rdi
    r9 = v5388;

    // 0x1418ceb66: mov rcx, r9
    rcx = v5399;

    // 0x1418ceb6d: mov r10, r9
    r10 = v5399;

    // 0x1418cebad: xor rax, rdi
    rax = v5480;

    // 0x1418cebb4: mov rcx, rax
    rcx = v5489;

    // 0x1418cebbb: mov r9, rax
    r9 = v5489;

    // 0x1418cebd6: mov rax, r9
    rax = v5529;

    // 0x1418cebd9: sub rax, r15
    rax = t107;

    // 0x1418cebdc: sub rax, r12
    rax = v5549;

    // 0x1418cebe9: add rbx, rax
    rbx = t108;

    // 0x1418cebf8: add rax, r15
    rax = v5337;

    // 0x1418cec05: sub r11, rax
    r11 = t109;

    // 0x1418cec12: mov r9, qword ptr [rbp - 0x10]
    r9 = v3607;

    // 0x1418cec16: mov rdi, r9
    rdi = v5612;

    // 0x1418cec20: mov rcx, rdi
    rcx = v5623;

    // 0x1418cec27: mov rsi, rdi
    rsi = v5623;

    // 0x1418cec3b: mov rax, r9
    rax = v5612;

    // 0x1418cec45: mov rcx, rax
    rcx = v5663;

    // 0x1418cec4c: mov r13, rax
    r13 = v5663;

    // 0x1418cec7e: mov rdi, r9
    rdi = v5612;

    // 0x1418cec88: mov rcx, rdi
    rcx = v5741;

    // 0x1418cec8f: mov r14, rdi
    r14 = v5741;

    // 0x1418cecb0: mov r10, qword ptr [rbp - 0x88]
    r10 = v3441;

    // 0x1418cecba: mov rdi, qword ptr [rbp - 0x18]
    rdi = v2846;

    // 0x1418cecdf: mov rdi, r9
    rdi = v5612;

    // 0x1418cece9: mov rcx, rdi
    rcx = v5854;

    // 0x1418cecf0: mov r14, rdi
    r14 = v5854;

    // 0x1418ced2c: mov rdi, r10
    rdi = v5797;

    // 0x1418ced32: mov r13, qword ptr [rbp - 0x78]
    r13 = v3468;

    // 0x1418ced43: mov rdx, qword ptr [rbp - 8]
    rdx = v2805;

    // 0x1418ced47: add rdx, rcx
    rdx = t110;

    // 0x1418ced4a: add rdx, r13
    rdx = t111;

    // 0x1418ced68: mov rdx, qword ptr [rbp - 0x10]
    rdx = v3607;

    // 0x1418ced80: mov rcx, rdx
    rcx = v6034;

    // 0x1418ced87: mov rax, rdx
    rax = v6034;

    // 0x1418ced9b: sub rax, r15
    rax = t112;

    // 0x1418ced9e: sub rax, r12
    rax = v6081;

    // 0x1418ceda1: sub rax, rbx
    rax = v6089;

    // 0x1418ceda4: sub rax, r11
    rax = v6097;

    // 0x1418cedb1: add rcx, rax
    rcx = t113;

    // 0x1418cedb4: add r8, qword ptr [rbp - 0x28]
    r8 = t114;

    // 0x1418cedb8: add r8, qword ptr [rbp - 0x40]
    r8 = t115;

    // 0x1418cedbc: add r8, qword ptr [rbp - 0x38]
    r8 = v6131;

    // 0x1418cedc0: add r8, r11
    r8 = v6139;

    // 0x1418cedcd: add rax, r8
    rax = t116;

    // 0x1418cedd0: mov r14, qword ptr [rbp - 0x18]
    r14 = v5917;

    // 0x1418cedd8: add rax, rcx
    rax = v6157;

    // 0x1418cee36: mov rbx, rcx
    rbx = v6272;

    // 0x1418cee4f: mov r15, r12
    r15 = v6305;

    // 0x1418cee52: mov r11, qword ptr [rbp - 0x48]
    r11 = v5037;

    // 0x1418cee56: or r15, r11
    r15 = v6314;

    // 0x1418cee59: mov rax, r15
    rax = v6316;

    // 0x1418cee5c: mov rsi, qword ptr [rbp - 8]
    rsi = v5968;

    // 0x1418cee60: imul rax, rsi
    rax = t117;

    // 0x1418cee64: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v5948;

    // 0x1418cee6b: sub rdx, rax
    rdx = t118;

    // 0x1418cee78: add rcx, rdx
    rcx = t119;

    // 0x1418cee7b: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v5355;

    // 0x1418cee86: sub r10, rax
    r10 = t120;

    // 0x1418cee89: sub r10, rcx
    r10 = v6357;

    // 0x1418cee96: add rdx, r10
    rdx = t121;

    // 0x1418cee99: mov r8, qword ptr [rbp - 0xb0]
    r8 = v5462;

    // 0x1418ceea4: sub r13, rax
    r13 = t122;

    // 0x1418ceea7: sub r13, rcx
    r13 = v6389;

    // 0x1418ceeaa: sub r13, rdx
    r13 = v6397;

    // 0x1418ceeb7: add r13, r10
    r13 = t123;

    // 0x1418ceeba: add rcx, rax
    rcx = v6327;

    // 0x1418ceebd: sub rsi, rcx
    rsi = t124;

    // 0x1418ceec4: add r9, rcx
    r9 = t125;

    // 0x1418ceec7: sub rsi, rdx
    rsi = v6431;

    // 0x1418ceeca: add r9, rdx
    r9 = v6447;

    // 0x1418ceed2: sub rsi, r13
    rsi = v6455;

    // 0x1418ceed5: add r9, r13
    r9 = v6463;

    // 0x1418ceee2: add rax, r9
    rax = t126;

    // 0x1418ceee9: add rax, rsi
    rax = v6493;

    // 0x1418ceeec: mov rcx, qword ptr [rbp - 0x68]
    rcx = v2673;

    // 0x1418ceef0: mov rdx, qword ptr [rbp - 0x10]
    rdx = v6171;

    // 0x1418ceefb: mov rax, qword ptr [rbp - 0x30]
    rax = v2792;

    // 0x1418cef16: mov rcx, rdi
    rcx = v6351;

    // 0x1418cef1d: sub rax, r13
    rax = v6559;

    // 0x1418cef37: mov r14, qword ptr [rbp - 0x50]
    r14 = v4846;

    // 0x1418cef3b: imul rdi, r14
    rdi = v6591;

    // 0x1418cef49: imul r14, rax
    r14 = v6599;

    // 0x1418cef4d: or r12, rcx
    r12 = v6567;

    // 0x1418cef50: or r12, r11
    r12 = v6314;

    // 0x1418cef60: imul rsi, r11
    rsi = t127;

    // 0x1418cef68: mov rbx, r8
    rbx = v6383;

    // 0x1418cef6b: or r12, r8
    r12 = v6612;

    // 0x1418cef76: sub r14, rsi
    r14 = t128;

    // 0x1418cef83: add rdx, r14
    rdx = t129;

    // 0x1418cef86: mov rax, rcx
    rax = v6567;

    // 0x1418cef91: sub r14, rdx
    r14 = v6668;

    // 0x1418cef9e: add rcx, r14
    rcx = t130;

    // 0x1418cefa9: or rbx, rax
    rbx = v6686;

    // 0x1418cefb6: mov rax, qword ptr [rbp - 0xe0]
    rax = v2913;

    // 0x1418cefbd: imul r9, rax
    r9 = t131;

    // 0x1418cefc1: mov rcx, qword ptr [rbp - 0x60]
    rcx = v2955;

    // 0x1418cefc5: sub rax, rcx
    rax = t132;

    // 0x1418cefc8: mov r10, r15
    r10 = v6316;

    // 0x1418cefcb: imul r10, rax
    r10 = t133;

    // 0x1418cefcf: lea rsi, [rcx + r10]
    rsi = t134;

    // 0x1418cefd3: sub r9, rsi
    r9 = t135;

    // 0x1418cefda: mov r8, qword ptr [rbp - 0x40]
    r8 = v6192;

    // 0x1418cefde: mov rdx, r8
    rdx = v6781;

    // 0x1418cefe1: sub rdx, rsi
    rdx = t136;

    // 0x1418cefe4: sub rdx, r9
    rdx = v6785;

    // 0x1418ceff1: add rcx, rdx
    rcx = t137;

    // 0x1418ceff4: add r10, r9
    r10 = v6763;

    // 0x1418ceff7: sub rax, r10
    rax = t138;

    // 0x1418ceffa: add r9, rsi
    r9 = v6767;

    // 0x1418ceffd: mov rdx, qword ptr [rbp - 0x20]
    rdx = v5810;

    // 0x1418cf005: sub rax, rcx
    rax = v6819;

    // 0x1418cf008: add r9, rcx
    r9 = v6827;

    // 0x1418cf00b: mov r10, qword ptr [rbp - 0x18]
    r10 = v5917;

    // 0x1418cf013: add r9, rax
    r9 = v6849;

    // 0x1418cf016: mov r11, qword ptr [rbp - 0x68]
    r11 = v2673;

    // 0x1418cf01e: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v2983;

    // 0x1418cf025: mov rsi, qword ptr [rbp - 0x38]
    rsi = v6212;

    // 0x1418cf029: sub rcx, rsi
    rcx = t139;

    // 0x1418cf036: add rax, rcx
    rax = t140;

    // 0x1418cf039: imul r12, rax
    r12 = t141;

    // 0x1418cf03d: mov rcx, r8
    rcx = v6781;

    // 0x1418cf043: mov r8, rsi
    r8 = v6886;

    // 0x1418cf046: sub rcx, r12
    rcx = t142;

    // 0x1418cf049: mov rsi, rcx
    rsi = v6922;

    // 0x1418cf056: add rcx, rsi
    rcx = t143;

    // 0x1418cf059: sub rax, r12
    rax = t144;

    // 0x1418cf05c: add r12, r8
    r12 = t145;

    // 0x1418cf063: mov r9, rdx
    r9 = v6835;

    // 0x1418cf066: sub rax, rcx
    rax = v6942;

    // 0x1418cf069: add r12, rcx
    r12 = v6950;

    // 0x1418cf076: add rcx, r12
    rcx = t146;

    // 0x1418cf07d: add rcx, rax
    rcx = v6982;

    // 0x1418cf087: mov rdx, qword ptr [rbp - 0x70]
    rdx = v2996;

    // 0x1418cf08b: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v3955;

    // 0x1418cf095: mov rax, rdx
    rax = v7017;

    // 0x1418cf098: imul rax, r15
    rax = t147;

    // 0x1418cf09c: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v6232;

    // 0x1418cf0a6: sub rcx, rax
    rcx = t148;

    // 0x1418cf0a9: mov r8, rcx
    r8 = v7041;

    // 0x1418cf0b6: add rcx, r8
    rcx = t149;

    // 0x1418cf0bd: add rcx, rax
    rcx = v7027;

    // 0x1418cf0c0: add rsi, rcx
    rsi = t150;

    // 0x1418cf0c3: mov rax, qword ptr [rbp - 0xd0]
    rax = v4235;

    // 0x1418cf0ca: sub rax, rcx
    rax = t151;

    // 0x1418cf0cd: sub rdx, rcx
    rdx = t152;

    // 0x1418cf0d4: add rsi, rax
    rsi = v7073;

    // 0x1418cf0d7: sub rdx, rax
    rdx = v7091;

    // 0x1418cf0de: add rdx, rsi
    rdx = v7103;

    // 0x1418cf0e8: mov rcx, qword ptr [rbp - 0x78]
    rcx = v3468;

    // 0x1418cf0ec: mov rsi, qword ptr [rbp - 0x98]
    rsi = v6252;

    // 0x1418cf10d: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v3024;

    // 0x1418cf114: imul rcx, rdx
    rcx = t153;

    // 0x1418cf118: add rdx, rax
    rdx = t154;

    // 0x1418cf11b: imul r15, rdx
    r15 = t155;

    // 0x1418cf11f: add rcx, rax
    rcx = t156;

    // 0x1418cf122: sub rcx, r15
    rcx = t157;

    // 0x1418cf129: add rax, qword ptr [rbp - 0x60]
    rax = t158;

    // 0x1418cf131: sub rax, r15
    rax = t159;

    // 0x1418cf134: sub rdx, r15
    rdx = t160;

    // 0x1418cf137: add rsi, r15
    rsi = t161;

    // 0x1418cf13a: sub rax, rcx
    rax = v7220;

    // 0x1418cf13d: sub rdx, rcx
    rdx = v7228;

    // 0x1418cf140: add rsi, rcx
    rsi = v7236;

    // 0x1418cf147: sub rdx, rax
    rdx = v7252;

    // 0x1418cf14a: add rsi, rax
    rsi = v7260;

    // 0x1418cf157: add rax, rsi
    rax = t162;

    // 0x1418cf15e: add rax, rdx
    rax = v7290;

    // 0x1418cf168: add r13, qword ptr [rbp - 0x90]
    r13 = v6272;

    // 0x1418cf17c: add rax, qword ptr [rbp - 0x58]
    rax = v7331;

    // 0x1418cf191: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v2970;

    // 0x1418cf19b: add rax, qword ptr [rbp - 0x28]
    rax = t163;

    // 0x1418cf1a6: mov rsi, qword ptr [rbp - 0x50]
    rsi = v6721;

    // 0x1418cf1aa: sub r14, rsi
    r14 = v6703;

    // 0x1418cf1b7: add rax, r14
    rax = t164;

    // 0x1418cf1be: sub r14, rax
    r14 = v7391;

    // 0x1418cf1cb: add rcx, r14
    rcx = t165;

    // 0x1418cf1d5: add rdi, qword ptr [rbp - 8]
    rdi = t166;

    // 0x1418cf1d9: add rdi, qword ptr [rbp - 0x30]
    rdi = v7443;

    // 0x1418cf1dd: add rdi, rsi
    rdi = v7451;

    // 0x1418cf1e0: add rdi, rax
    rdi = v7459;

    // 0x1418cf1e3: add rdi, rcx
    rdi = v7467;

    // 0x1418cf1f0: add rax, rdi
    rax = t167;

    // 0x1418cf1f3: add rax, qword ptr [rbp - 0x10]
    rax = t168;

    // 0x1418cf1f7: mov r12, r11
    r12 = v6871;

    // 0x1418cf201: pop rbp
    rbp = v2057;

    // 0x140398620: mov rsp, r12
    rsp = v7501;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6505;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6863;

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
    r9 = v6994;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7123;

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
    rdx = v7302;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140398630: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t169;
    *(uint8_t*)0x7fff001fee4e = t170;
    *(uint8_t*)0x7fff001fee4d = t171;
    *(uint8_t*)0x7fff001fee4c = t172;
    *(uint8_t*)0x7fff001fee4b = t173;
    *(uint8_t*)0x7fff001fee4a = t174;
    *(uint8_t*)0x7fff001fee49 = t175;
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
    *(uint8_t*)0x7fff001fee77 = t176;
    *(uint8_t*)0x7fff001fee76 = t177;
    *(uint8_t*)0x7fff001fee75 = t178;
    *(uint8_t*)0x7fff001fee74 = t179;
    *(uint8_t*)0x7fff001fee73 = t180;
    *(uint8_t*)0x7fff001fee72 = t181;
    *(uint8_t*)0x7fff001fee71 = t182;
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
    *(uint8_t*)0x7fff001fee97 = t183;
    *(uint8_t*)0x7fff001fee96 = t184;
    *(uint8_t*)0x7fff001fee95 = t185;
    *(uint8_t*)0x7fff001fee94 = t186;
    *(uint8_t*)0x7fff001fee93 = t187;
    *(uint8_t*)0x7fff001fee92 = t188;
    *(uint8_t*)0x7fff001fee91 = t189;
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
    *(uint8_t*)0x7fff001feecf = t190;
    *(uint8_t*)0x7fff001feece = t191;
    *(uint8_t*)0x7fff001feecd = t192;
    *(uint8_t*)0x7fff001feecc = t193;
    *(uint8_t*)0x7fff001feecb = t194;
    *(uint8_t*)0x7fff001feeca = t195;
    *(uint8_t*)0x7fff001feec9 = t196;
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
    *(uint8_t*)0x7fff001fee27 = t197;
    *(uint8_t*)0x7fff001fee26 = t198;
    *(uint8_t*)0x7fff001fee25 = t199;
    *(uint8_t*)0x7fff001fee24 = t200;
    *(uint8_t*)0x7fff001fee23 = t201;
    *(uint8_t*)0x7fff001fee22 = t202;
    *(uint8_t*)0x7fff001fee21 = t203;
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
    *(uint8_t*)0x7fff001fef2f = t204;
    *(uint8_t*)0x7fff001fef2e = t205;
    *(uint8_t*)0x7fff001fef2d = t206;
    *(uint8_t*)0x7fff001fef2c = t207;
    *(uint8_t*)0x7fff001fef2b = t208;
    *(uint8_t*)0x7fff001fef2a = t209;
    *(uint8_t*)0x7fff001fef29 = t210;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t211;
    *(uint8_t*)0x7fff001fef3e = t212;
    *(uint8_t*)0x7fff001fef3d = t213;
    *(uint8_t*)0x7fff001fef3c = t214;
    *(uint8_t*)0x7fff001fef3b = t215;
    *(uint8_t*)0x7fff001fef3a = t216;
    *(uint8_t*)0x7fff001fef39 = t217;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t218;
    *(uint8_t*)0x7fff001fef46 = t219;
    *(uint8_t*)0x7fff001fef45 = t220;
    *(uint8_t*)0x7fff001fef44 = t221;
    *(uint8_t*)0x7fff001fef43 = t222;
    *(uint8_t*)0x7fff001fef42 = t223;
    *(uint8_t*)0x7fff001fef41 = t224;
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
    *(uint8_t*)0x7fff001fef67 = t225;
    *(uint8_t*)0x7fff001fef66 = t226;
    *(uint8_t*)0x7fff001fef65 = t227;
    *(uint8_t*)0x7fff001fef64 = t228;
    *(uint8_t*)0x7fff001fef63 = t229;
    *(uint8_t*)0x7fff001fef62 = t230;
    *(uint8_t*)0x7fff001fef61 = t231;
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
    *(uint8_t*)0x7fff001fef97 = t232;
    *(uint8_t*)0x7fff001fef96 = t233;
    *(uint8_t*)0x7fff001fef95 = t234;
    *(uint8_t*)0x7fff001fef94 = t235;
    *(uint8_t*)0x7fff001fef93 = t236;
    *(uint8_t*)0x7fff001fef92 = t237;
    *(uint8_t*)0x7fff001fef91 = t238;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t239;
    *(uint8_t*)0x7fff001fef9e = t240;
    *(uint8_t*)0x7fff001fef9d = t241;
    *(uint8_t*)0x7fff001fef9c = t242;
    *(uint8_t*)0x7fff001fef9b = t243;
    *(uint8_t*)0x7fff001fef9a = t244;
    *(uint8_t*)0x7fff001fef99 = t245;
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
    *(uint8_t*)0x7fff001fefb7 = t246;
    *(uint8_t*)0x7fff001fefb6 = t247;
    *(uint8_t*)0x7fff001fefb5 = t248;
    *(uint8_t*)0x7fff001fefb4 = t249;
    *(uint8_t*)0x7fff001fefb3 = t250;
    *(uint8_t*)0x7fff001fefb2 = t251;
    *(uint8_t*)0x7fff001fefb1 = t252;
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

    // 0x14048c40f: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14152a67d: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14152a68e: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1418ce2eb: push rbp
    *(uint8_t*)0x7fff001fee37 = t225;
    *(uint8_t*)0x7fff001fee36 = t226;
    *(uint8_t*)0x7fff001fee35 = t227;
    *(uint8_t*)0x7fff001fee34 = t228;
    *(uint8_t*)0x7fff001fee33 = t229;
    *(uint8_t*)0x7fff001fee32 = t230;
    *(uint8_t*)0x7fff001fee31 = t231;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1418ce2fa: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v2792;

    // 0x1418ce303: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = t253;
    *(uint8_t*)0x7fff001fee2e = t254;
    *(uint8_t*)0x7fff001fee2d = t255;
    *(uint8_t*)0x7fff001fee2c = t256;
    *(uint8_t*)0x7fff001fee2b = t257;
    *(uint8_t*)0x7fff001fee2a = t258;
    *(uint8_t*)0x7fff001fee29 = t259;
    *(uint64_t*)0x7fff001fee28 = v2805;

    // 0x1418ce329: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x90b5ec78d92a455e;

    // 0x1418ce345: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xeab33c118afaa4c6;

    // 0x1418ce356: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xeab33c118afaa4c5;

    // 0x1418ce381: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = t260;
    *(uint8_t*)0x7fff001fed56 = t261;
    *(uint8_t*)0x7fff001fed55 = t262;
    *(uint8_t*)0x7fff001fed54 = t263;
    *(uint8_t*)0x7fff001fed53 = t264;
    *(uint8_t*)0x7fff001fed52 = t265;
    *(uint8_t*)0x7fff001fed51 = t266;
    *(uint64_t*)0x7fff001fed50 = v2913;

    // 0x1418ce39d: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t267;
    *(uint8_t*)0x7fff001fedd6 = t268;
    *(uint8_t*)0x7fff001fedd5 = t269;
    *(uint8_t*)0x7fff001fedd4 = t270;
    *(uint8_t*)0x7fff001fedd3 = t271;
    *(uint8_t*)0x7fff001fedd2 = t272;
    *(uint8_t*)0x7fff001fedd1 = t273;
    *(uint64_t*)0x7fff001fedd0 = v2955;

    // 0x1418ce3b2: mov qword ptr [rbp - 0xd8], rbx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x1;
    *(uint8_t*)0x7fff001fed5b = 0x40;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x3d;
    *(uint64_t*)0x7fff001fed58 = v2970;

    // 0x1418ce3c1: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t274;
    *(uint8_t*)0x7fff001fed4e = t275;
    *(uint8_t*)0x7fff001fed4d = t276;
    *(uint8_t*)0x7fff001fed4c = t277;
    *(uint8_t*)0x7fff001fed4b = t278;
    *(uint8_t*)0x7fff001fed4a = t279;
    *(uint8_t*)0x7fff001fed49 = t280;
    *(uint64_t*)0x7fff001fed48 = v2983;

    // 0x1418ce3e0: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = t281;
    *(uint8_t*)0x7fff001fee0e = t282;
    *(uint8_t*)0x7fff001fee0d = t283;
    *(uint8_t*)0x7fff001fee0c = t284;
    *(uint8_t*)0x7fff001fee0b = t285;
    *(uint8_t*)0x7fff001fee0a = t286;
    *(uint8_t*)0x7fff001fee09 = t287;
    *(uint64_t*)0x7fff001fee08 = v3000;

    // 0x1418ce3e4: mov qword ptr [rbp - 0x68], r12
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x7f;
    *(uint8_t*)0x7fff001fedcc = 0xff;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x1f;
    *(uint8_t*)0x7fff001fedc9 = 0xee;
    *(uint64_t*)0x7fff001fedc8 = v2673;

    // 0x1418ce3f0: mov qword ptr [rbp - 0xf0], rdi
    *(uint8_t*)0x7fff001fed47 = t288;
    *(uint8_t*)0x7fff001fed46 = t289;
    *(uint8_t*)0x7fff001fed45 = t290;
    *(uint8_t*)0x7fff001fed44 = t291;
    *(uint8_t*)0x7fff001fed43 = t292;
    *(uint8_t*)0x7fff001fed42 = t293;
    *(uint8_t*)0x7fff001fed41 = t294;
    *(uint64_t*)0x7fff001fed40 = v3024;

    // 0x1418ce46e: movups xmmword ptr [rdx + rax], xmm0
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint8_t*)0x7fff001fed38 = 0x0;
    *(uint128_t*)0x7fff001fed30 = 0x0;

    // 0x1418ce475: mov qword ptr [rbp - 0x80], r10
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x7f;
    *(uint8_t*)0x7fff001fedb4 = 0xff;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x1f;
    *(uint8_t*)0x7fff001fedb1 = 0xf0;
    *(uint64_t*)0x7fff001fedb0 = v2848;

    // 0x1418ce49d: mov dword ptr [rsi + r11], ecx
    *(uint8_t*)0x7fff001fed33 = t295;
    *(uint8_t*)0x7fff001fed32 = t296;
    *(uint8_t*)0x7fff001fed31 = t297;
    *(uint32_t*)0x7fff001fed30 = t298;

    // 0x1418ce4c2: mov dword ptr [rsi + r11], ecx
    *(uint8_t*)0x7fff001fed33 = t295;
    *(uint8_t*)0x7fff001fed32 = t296;
    *(uint8_t*)0x7fff001fed31 = t297;
    *(uint32_t*)0x7fff001fed30 = t298;

    // 0x1418ce542: mov qword ptr [rdi + rdx], rcx
    *(uint8_t*)0x7fff001fed37 = 0x47;
    *(uint8_t*)0x7fff001fed36 = 0xda;
    *(uint8_t*)0x7fff001fed35 = 0xab;
    *(uint8_t*)0x7fff001fed34 = 0xe7;
    *(uint8_t*)0x7fff001fed33 = 0x41;
    *(uint8_t*)0x7fff001fed32 = 0x4;
    *(uint8_t*)0x7fff001fed31 = 0x9f;
    *(uint64_t*)0x7fff001fed30 = v3408;

    // 0x1418ce569: mov qword ptr [rbp - 0x78], r10
    *(uint8_t*)0x7fff001fedbf = 0xff;
    *(uint8_t*)0x7fff001fedbe = 0xff;
    *(uint8_t*)0x7fff001fedbd = 0x80;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0xff;
    *(uint8_t*)0x7fff001fedba = 0xe0;
    *(uint8_t*)0x7fff001fedb9 = 0x10;
    *(uint64_t*)0x7fff001fedb8 = v3468;

    // 0x1418ce57b: cmp r13, rdx
    *(bytes<0>*)<sym> = 0x1f62d51bb8745f1;

    // 0x1418ce58f: cmp r13, rdx
    *(bytes<0>*)<sym> = 0x1f62d51bb8745f2;

    // 0x1418ce5eb: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v3607;

    // 0x1418ce5f5: mov qword ptr [rbp - 0x20], r15
    *(uint64_t*)0x7fff001fee10 = v2867;

    // 0x1418ce65e: mov qword ptr [rbp - 0x48], r8
    *(uint64_t*)0x7fff001fede8 = v3752;

    // 0x1418ce662: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fee18 = v2846;

    // 0x1418ce6b3: cmp rsi, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1418ce6bb: cmp rdi, rdx
    *(bytes<0>*)<sym> = v3857;

    // 0x1418ce6f8: mov qword ptr [rbp - 0x70], r14
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v2996;

    // 0x1418ce775: cmp r8, rdi
    *(bytes<0>*)<sym> = v4142;

    // 0x1418ce77e: cmp r8, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1418ce790: mov qword ptr [rbp - 0xc8], r13
    *(uint8_t*)0x7fff001fed6f = 0x1c;
    *(uint8_t*)0x7fff001fed6e = 0x18;
    *(uint8_t*)0x7fff001fed6d = 0xdc;
    *(uint8_t*)0x7fff001fed6c = 0x85;
    *(uint8_t*)0x7fff001fed6b = 0x17;
    *(uint8_t*)0x7fff001fed6a = 0xcf;
    *(uint8_t*)0x7fff001fed69 = 0x9c;
    *(uint64_t*)0x7fff001fed68 = v3955;

    // 0x1418ce79a: mov qword ptr [rbp - 0xd0], rbx
    *(uint8_t*)0x7fff001fed67 = 0xbb;
    *(uint8_t*)0x7fff001fed66 = 0x4;
    *(uint8_t*)0x7fff001fed65 = 0xe1;
    *(uint8_t*)0x7fff001fed64 = 0x42;
    *(uint8_t*)0x7fff001fed63 = 0xae;
    *(uint8_t*)0x7fff001fed62 = 0x55;
    *(uint8_t*)0x7fff001fed61 = 0x2c;
    *(uint64_t*)0x7fff001fed60 = v4235;

    // 0x1418ce8dd: cmp r14, rcx
    *(bytes<0>*)<sym> = t299;

    // 0x1418ce8e4: and r15d, edi
    *(bytes<0>*)<sym> = t300;

    // 0x1418ce993: mov qword ptr [rbp - 0x88], r12
    *(uint8_t*)0x7fff001fedaf = 0x2e;
    *(uint8_t*)0x7fff001fedae = 0x19;
    *(uint8_t*)0x7fff001fedad = 0x6d;
    *(uint8_t*)0x7fff001fedac = 0x37;
    *(uint8_t*)0x7fff001fedab = 0xa8;
    *(uint8_t*)0x7fff001fedaa = 0x40;
    *(uint8_t*)0x7fff001feda9 = 0xb6;
    *(uint64_t*)0x7fff001feda8 = v3441;

    // 0x1418ce9a0: mov qword ptr [rbp - 0x50], rsi
    *(uint64_t*)0x7fff001fede0 = v4846;

    // 0x1418ce9eb: mov qword ptr [rcx + r11], rax
    *(uint8_t*)0x7fff001ff00f = 0x1c;
    *(uint8_t*)0x7fff001ff00e = 0x18;
    *(uint8_t*)0x7fff001ff00d = 0xdc;
    *(uint8_t*)0x7fff001ff00c = 0x85;
    *(uint8_t*)0x7fff001ff00b = 0x17;
    *(uint8_t*)0x7fff001ff00a = 0xcf;
    *(uint8_t*)0x7fff001ff009 = 0x9c;
    *(uint64_t*)0x7fff001ff008 = v4276;

    // 0x1418cea08: cmp r13, rax
    *(bytes<0>*)<sym> = t301;

    // 0x1418cea33: movzx ecx, r10b
    *(bytes<0>*)<sym> = t302;
    *(bytes<0>*)<sym> = t303;

    // 0x1418cea37: and esi, ecx
    *(bytes<0>*)<sym> = t304;

    // 0x1418cea39: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = t305;
    *(uint8_t*)0x7fff001fedee = t306;
    *(uint8_t*)0x7fff001feded = t307;
    *(uint8_t*)0x7fff001fedec = t308;
    *(uint8_t*)0x7fff001fedeb = t309;
    *(uint8_t*)0x7fff001fedea = t310;
    *(uint8_t*)0x7fff001fede9 = t311;
    *(uint64_t*)0x7fff001fede8 = v5037;

    // 0x1418cea4e: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t312;
    *(uint8_t*)0x7fff001fee0e = t313;
    *(uint8_t*)0x7fff001fee0d = t314;
    *(uint8_t*)0x7fff001fee0c = t315;
    *(uint8_t*)0x7fff001fee0b = t316;
    *(uint8_t*)0x7fff001fee0a = t317;
    *(uint8_t*)0x7fff001fee09 = t318;
    *(uint64_t*)0x7fff001fee08 = v5075;

    // 0x1418ceb1c: mov qword ptr [rbp - 0x40], r14
    *(uint8_t*)0x7fff001fedf7 = t319;
    *(uint8_t*)0x7fff001fedf6 = t320;
    *(uint8_t*)0x7fff001fedf5 = t321;
    *(uint8_t*)0x7fff001fedf4 = t322;
    *(uint8_t*)0x7fff001fedf3 = t323;
    *(uint8_t*)0x7fff001fedf2 = t324;
    *(uint8_t*)0x7fff001fedf1 = t325;
    *(uint64_t*)0x7fff001fedf0 = v5311;

    // 0x1418ceb3e: mov qword ptr [rbp - 0xc0], r9
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v5355;

    // 0x1418ceb8b: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x23b47b64d8914fb2;

    // 0x1418ceb9c: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v5462;

    // 0x1418cebcf: mov qword ptr [rbp - 0xb8], r9
    *(uint8_t*)0x7fff001fed7f = 0xf9;
    *(uint8_t*)0x7fff001fed7e = 0xa0;
    *(uint8_t*)0x7fff001fed7d = 0x88;
    *(uint8_t*)0x7fff001fed7c = 0x95;
    *(uint8_t*)0x7fff001fed7b = 0xe2;
    *(uint8_t*)0x7fff001fed7a = 0x20;
    *(uint8_t*)0x7fff001fed79 = 0xf7;
    *(uint64_t*)0x7fff001fed78 = v5529;

    // 0x1418cebf4: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v5579;

    // 0x1418cecc4: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5810;

    // 0x1418ced0e: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x26269593e33aac7e;

    // 0x1418ced1e: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5917;

    // 0x1418ced4d: mov qword ptr [rbp - 8], rdx
    *(uint8_t*)0x7fff001fee2f = t326;
    *(uint8_t*)0x7fff001fee2e = t327;
    *(uint8_t*)0x7fff001fee2d = t328;
    *(uint8_t*)0x7fff001fee2c = t329;
    *(uint8_t*)0x7fff001fee2b = t330;
    *(uint8_t*)0x7fff001fee2a = t331;
    *(uint8_t*)0x7fff001fee29 = t332;
    *(uint64_t*)0x7fff001fee28 = v5968;

    // 0x1418ced61: mov qword ptr [rbp - 0xa8], r13
    *(uint8_t*)0x7fff001fed8f = 0xf4;
    *(uint8_t*)0x7fff001fed8e = 0x9;
    *(uint8_t*)0x7fff001fed8d = 0x16;
    *(uint8_t*)0x7fff001fed8c = 0xbe;
    *(uint8_t*)0x7fff001fed8b = 0x57;
    *(uint8_t*)0x7fff001fed8a = 0xe0;
    *(uint8_t*)0x7fff001fed89 = 0x33;
    *(uint64_t*)0x7fff001fed88 = v5948;

    // 0x1418ceddb: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t333;
    *(uint8_t*)0x7fff001fee26 = t334;
    *(uint8_t*)0x7fff001fee25 = t335;
    *(uint8_t*)0x7fff001fee24 = t336;
    *(uint8_t*)0x7fff001fee23 = t337;
    *(uint8_t*)0x7fff001fee22 = t338;
    *(uint8_t*)0x7fff001fee21 = t339;
    *(uint64_t*)0x7fff001fee20 = v6171;

    // 0x1418cedec: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x78;
    *(uint8_t*)0x7fff001fedf6 = 0x7c;
    *(uint8_t*)0x7fff001fedf5 = 0xb8;
    *(uint8_t*)0x7fff001fedf4 = 0x20;
    *(uint8_t*)0x7fff001fedf3 = 0xbb;
    *(uint8_t*)0x7fff001fedf2 = 0x2e;
    *(uint8_t*)0x7fff001fedf1 = 0x84;
    *(uint64_t*)0x7fff001fedf0 = v6192;

    // 0x1418cedfd: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x18;
    *(uint8_t*)0x7fff001fedfe = 0xb;
    *(uint8_t*)0x7fff001fedfd = 0x37;
    *(uint8_t*)0x7fff001fedfc = 0x86;
    *(uint8_t*)0x7fff001fedfb = 0xd2;
    *(uint8_t*)0x7fff001fedfa = 0x54;
    *(uint8_t*)0x7fff001fedf9 = 0x42;
    *(uint64_t*)0x7fff001fedf8 = v6212;

    // 0x1418cee0e: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x5a;
    *(uint8_t*)0x7fff001fed96 = 0x33;
    *(uint8_t*)0x7fff001fed95 = 0x24;
    *(uint8_t*)0x7fff001fed94 = 0x14;
    *(uint8_t*)0x7fff001fed93 = 0x9b;
    *(uint8_t*)0x7fff001fed92 = 0xe3;
    *(uint8_t*)0x7fff001fed91 = 0xd3;
    *(uint64_t*)0x7fff001fed90 = v6232;

    // 0x1418cee22: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0xe4;
    *(uint8_t*)0x7fff001fed9e = 0xc5;
    *(uint8_t*)0x7fff001fed9d = 0x9f;
    *(uint8_t*)0x7fff001fed9c = 0xd3;
    *(uint8_t*)0x7fff001fed9b = 0x9c;
    *(uint8_t*)0x7fff001fed9a = 0x8c;
    *(uint8_t*)0x7fff001fed99 = 0x6f;
    *(uint64_t*)0x7fff001fed98 = v6252;

    // 0x1418cee39: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x1b;
    *(uint8_t*)0x7fff001feda6 = 0xb4;
    *(uint8_t*)0x7fff001feda5 = 0x9c;
    *(uint8_t*)0x7fff001feda4 = 0x59;
    *(uint8_t*)0x7fff001feda3 = 0x16;
    *(uint8_t*)0x7fff001feda2 = 0xf8;
    *(uint8_t*)0x7fff001feda1 = 0xd7;
    *(uint64_t*)0x7fff001feda0 = v6272;

    // 0x1418ceef4: mov qword ptr [rcx], rdx
    *(uint8_t*)0x7fff001fee47 = t340;
    *(uint8_t*)0x7fff001fee46 = t341;
    *(uint8_t*)0x7fff001fee45 = t342;
    *(uint8_t*)0x7fff001fee44 = t343;
    *(uint8_t*)0x7fff001fee43 = t344;
    *(uint8_t*)0x7fff001fee42 = t345;
    *(uint8_t*)0x7fff001fee41 = t346;
    *(uint64_t*)0x7fff001fee40 = v6515;

    // 0x1418ceef7: mov qword ptr [rcx + 8], rax
    *(uint8_t*)0x7fff001fee4f = t347;
    *(uint8_t*)0x7fff001fee4e = t348;
    *(uint8_t*)0x7fff001fee4d = t349;
    *(uint8_t*)0x7fff001fee4c = t350;
    *(uint8_t*)0x7fff001fee4b = t351;
    *(uint8_t*)0x7fff001fee4a = t352;
    *(uint8_t*)0x7fff001fee49 = t353;
    *(uint64_t*)0x7fff001fee48 = v6505;

    // 0x1418cef64: mov qword ptr [rbp - 8], rsi
    *(uint8_t*)0x7fff001fee2f = t354;
    *(uint8_t*)0x7fff001fee2e = t355;
    *(uint8_t*)0x7fff001fee2d = t356;
    *(uint8_t*)0x7fff001fee2c = t357;
    *(uint8_t*)0x7fff001fee2b = t358;
    *(uint8_t*)0x7fff001fee2a = t359;
    *(uint8_t*)0x7fff001fee29 = t360;
    *(uint64_t*)0x7fff001fee28 = v6629;

    // 0x1418cef72: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v6653;

    // 0x1418cef8d: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6688;

    // 0x1418cefa5: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6721;

    // 0x1418cf01a: mov qword ptr [r11 + 0x30], r9
    *(uint8_t*)0x7fff001fee77 = t361;
    *(uint8_t*)0x7fff001fee76 = t362;
    *(uint8_t*)0x7fff001fee75 = t363;
    *(uint8_t*)0x7fff001fee74 = t364;
    *(uint8_t*)0x7fff001fee73 = t365;
    *(uint8_t*)0x7fff001fee72 = t366;
    *(uint8_t*)0x7fff001fee71 = t367;
    *(uint64_t*)0x7fff001fee70 = v6863;

    // 0x1418cf080: mov qword ptr [r11 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t368;
    *(uint8_t*)0x7fff001fef2e = t369;
    *(uint8_t*)0x7fff001fef2d = t370;
    *(uint8_t*)0x7fff001fef2c = t371;
    *(uint8_t*)0x7fff001fef2b = t372;
    *(uint8_t*)0x7fff001fef2a = t373;
    *(uint8_t*)0x7fff001fef29 = t374;
    *(uint64_t*)0x7fff001fef28 = v6994;

    // 0x1418cf0e1: mov qword ptr [r11 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = t375;
    *(uint8_t*)0x7fff001fef36 = t376;
    *(uint8_t*)0x7fff001fef35 = t377;
    *(uint8_t*)0x7fff001fef34 = t378;
    *(uint8_t*)0x7fff001fef33 = t379;
    *(uint8_t*)0x7fff001fef32 = t380;
    *(uint8_t*)0x7fff001fef31 = t381;
    *(uint64_t*)0x7fff001fef30 = v7123;

    // 0x1418cf161: mov qword ptr [r11 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t382;
    *(uint8_t*)0x7fff001fefb6 = t383;
    *(uint8_t*)0x7fff001fefb5 = t384;
    *(uint8_t*)0x7fff001fefb4 = t385;
    *(uint8_t*)0x7fff001fefb3 = t386;
    *(uint8_t*)0x7fff001fefb2 = t387;
    *(uint8_t*)0x7fff001fefb1 = t388;
    *(uint64_t*)0x7fff001fefb0 = v7302;

    // 0x1418cf180: mov qword ptr [r11 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0x8;
    *(uint8_t*)0x7fff001fefde = 0x6e;
    *(uint8_t*)0x7fff001fefdd = 0xae;
    *(uint8_t*)0x7fff001fefdc = 0x81;
    *(uint8_t*)0x7fff001fefdb = 0x2e;
    *(uint8_t*)0x7fff001fefda = 0x28;
    *(uint8_t*)0x7fff001fefd9 = 0x92;
    *(uint64_t*)0x7fff001fefd8 = v7339;

    // 0x1418cf19f: mov qword ptr [r11 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t389;
    *(uint8_t*)0x7fff001fefe6 = t390;
    *(uint8_t*)0x7fff001fefe5 = t391;
    *(uint8_t*)0x7fff001fefe4 = t392;
    *(uint8_t*)0x7fff001fefe3 = t393;
    *(uint8_t*)0x7fff001fefe2 = t394;
    *(uint8_t*)0x7fff001fefe1 = t395;
    *(uint64_t*)0x7fff001fefe0 = v7370;

    // 0x140398623: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x39;
    *(uint8_t*)0x7fff001fee39 = 0x86;
    *(uint64_t*)0x7fff001fee38 = 0x140398628;

    // 0x140398630: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x39;
    *(uint8_t*)0x7fff001feff9 = 0x86;
    *(uint64_t*)0x7fff001feff8 = 0x140398634;

    // 0x1c18dc8517cf9ceb: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t396;
    *(uint8_t*)0x1c18dc8517cf9ceb = t396;

    // 0x1c18dc8517cf9ced: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t397;
    *(uint8_t*)0x1c18dc8517cf9ceb = t397;

    // 0x1c18dc8517cf9cef: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t398;
    *(uint8_t*)0x1c18dc8517cf9ceb = t398;

    // 0x1c18dc8517cf9cf1: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t399;
    *(uint8_t*)0x1c18dc8517cf9ceb = t399;

    // 0x1c18dc8517cf9cf3: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t400;
    *(uint8_t*)0x1c18dc8517cf9ceb = t400;

    // 0x1c18dc8517cf9cf5: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t401;
    *(uint8_t*)0x1c18dc8517cf9ceb = t401;

    // 0x1c18dc8517cf9cf7: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t402;
    *(uint8_t*)0x1c18dc8517cf9ceb = t402;

    // 0x1c18dc8517cf9cf9: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t403;
    *(uint8_t*)0x1c18dc8517cf9ceb = t403;

    // 0x1c18dc8517cf9cfb: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t404;
    *(uint8_t*)0x1c18dc8517cf9ceb = t404;

    // 0x1c18dc8517cf9cfd: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t405;
    *(uint8_t*)0x1c18dc8517cf9ceb = t405;

    // 0x1c18dc8517cf9cff: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t406;
    *(uint8_t*)0x1c18dc8517cf9ceb = t406;

    // 0x1c18dc8517cf9d01: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t407;
    *(uint8_t*)0x1c18dc8517cf9ceb = t407;

    // 0x1c18dc8517cf9d03: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t408;
    *(uint8_t*)0x1c18dc8517cf9ceb = t408;

    // 0x1c18dc8517cf9d05: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t409;
    *(uint8_t*)0x1c18dc8517cf9ceb = t409;

    // 0x1c18dc8517cf9d07: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t410;
    *(uint8_t*)0x1c18dc8517cf9ceb = t410;

    // 0x1c18dc8517cf9d09: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t411;
    *(uint8_t*)0x1c18dc8517cf9ceb = t411;

    // 0x1c18dc8517cf9d0b: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t412;
    *(uint8_t*)0x1c18dc8517cf9ceb = t412;

    // 0x1c18dc8517cf9d0d: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t413;
    *(uint8_t*)0x1c18dc8517cf9ceb = t413;

    // 0x1c18dc8517cf9d0f: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t414;
    *(uint8_t*)0x1c18dc8517cf9ceb = t414;

    // 0x1c18dc8517cf9d11: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t415;
    *(uint8_t*)0x1c18dc8517cf9ceb = t415;

    // 0x1c18dc8517cf9d13: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t416;
    *(uint8_t*)0x1c18dc8517cf9ceb = t416;

    // 0x1c18dc8517cf9d15: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t417;
    *(uint8_t*)0x1c18dc8517cf9ceb = t417;

    // 0x1c18dc8517cf9d17: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t418;
    *(uint8_t*)0x1c18dc8517cf9ceb = t418;

    // 0x1c18dc8517cf9d19: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t419;
    *(uint8_t*)0x1c18dc8517cf9ceb = t419;

    // 0x1c18dc8517cf9d1b: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t420;
    *(uint8_t*)0x1c18dc8517cf9ceb = t420;

    // 0x1c18dc8517cf9d1d: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t421;
    *(uint8_t*)0x1c18dc8517cf9ceb = t421;

    // 0x1c18dc8517cf9d1f: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t422;
    *(uint8_t*)0x1c18dc8517cf9ceb = t422;

    // 0x1c18dc8517cf9d21: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t423;
    *(uint8_t*)0x1c18dc8517cf9ceb = t423;

    // 0x1c18dc8517cf9d23: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t424;
    *(uint8_t*)0x1c18dc8517cf9ceb = t424;

    // 0x1c18dc8517cf9d25: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t425;
    *(uint8_t*)0x1c18dc8517cf9ceb = t425;

    // 0x1c18dc8517cf9d27: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t426;
    *(uint8_t*)0x1c18dc8517cf9ceb = t426;

    // 0x1c18dc8517cf9d29: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t427;
    *(uint8_t*)0x1c18dc8517cf9ceb = t427;

    // 0x1c18dc8517cf9d2b: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t428;
    *(uint8_t*)0x1c18dc8517cf9ceb = t428;

    // 0x1c18dc8517cf9d2d: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t429;
    *(uint8_t*)0x1c18dc8517cf9ceb = t429;

    // 0x1c18dc8517cf9d2f: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t430;
    *(uint8_t*)0x1c18dc8517cf9ceb = t430;

    // 0x1c18dc8517cf9d31: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t431;
    *(uint8_t*)0x1c18dc8517cf9ceb = t431;

    // 0x1c18dc8517cf9d33: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t432;
    *(uint8_t*)0x1c18dc8517cf9ceb = t432;

    // 0x1c18dc8517cf9d35: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t433;
    *(uint8_t*)0x1c18dc8517cf9ceb = t433;

    // 0x1c18dc8517cf9d37: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t434;
    *(uint8_t*)0x1c18dc8517cf9ceb = t434;

    // 0x1c18dc8517cf9d39: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t435;
    *(uint8_t*)0x1c18dc8517cf9ceb = t435;

    // 0x1c18dc8517cf9d3b: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t436;
    *(uint8_t*)0x1c18dc8517cf9ceb = t436;

    // 0x1c18dc8517cf9d3d: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t437;
    *(uint8_t*)0x1c18dc8517cf9ceb = t437;

    // 0x1c18dc8517cf9d3f: add byte ptr [rax], al
    *(uint8_t*)0x1c18dc8517cf9ceb = t438;
    *(uint8_t*)0x1c18dc8517cf9ceb = t438;
```
