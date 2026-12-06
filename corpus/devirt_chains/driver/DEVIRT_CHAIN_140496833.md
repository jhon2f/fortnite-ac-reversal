# Devirtualized pseudocode — chain driver_140496833

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140496833` |
| seed | `0x231fa8b98f641307` |
| insns_emulated | `2461` |
| expected_insns | `2400` |
| halt_reason | `top_level_ret` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x14046e2da` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2165 |
| raw mem_writes | 2478 |
| stmts after lifting | 4643 |
| constant-only writes before fold | 3135 |
| constant-only writes after fold  | 3135 |
| byte-stores coalesced | 243 |
| stmts killed by DCE | 1894 |
| CSE duplicate RHS avoided | 13 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.09 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001ff240
   rip = 0x0
```

## CSE common sub-expressions

```
    t1 = (v4112 ^ v4108)
    t2 = (v4114 * v4108)
    t3 = (v4125 >> 0x3c)
    t4 = (v4134 >> 0x20)
    t5 = (v4136 >> (zext<64>(extract<7:0>(v4127)) & 0x3f))
    t6 = (v4143 ^ v4121)
    t7 = (v4178 * v4108)
    t8 = (v4191 ^ v4189)
    t9 = (v4193 * v4189)
   t10 = (v4204 >> 0x3c)
   t11 = (v4213 >> 0x20)
   t12 = (v4215 >> (zext<64>(extract<7:0>(v4206)) & 0x3f))
   t13 = (v4222 ^ v4200)
   t14 = (v4229 * v4189)
   t15 = (v4185 ^ v4236)
   t16 = (v4249 ^ v4247)
   t17 = (v4251 * v4247)
   t18 = (v4262 >> 0x3c)
   t19 = (v4271 >> 0x20)
   t20 = (v4273 >> (zext<64>(extract<7:0>(v4264)) & 0x3f))
   t21 = (v4287 ^ v4240)
   t22 = (v4280 ^ v4258)
   t23 = (v4309 * v4247)
   t24 = (v4316 ^ v4236)
   t25 = (v4329 ^ v4327)
   t26 = (v4331 * v4327)
   t27 = (v4342 >> 0x3c)
   t28 = (v4351 >> 0x20)
   t29 = (v4353 >> (zext<64>(extract<7:0>(v4344)) & 0x3f))
   t30 = (v4367 ^ v4320)
   t31 = (v4360 ^ v4338)
   t32 = (v4387 * v4327)
   t33 = (v4394 ^ v4236)
   t34 = (v4405 ^ v4398)
   t35 = (v4369 | v4296)
   t36 = (v4465 | v4407)
   t37 = concat(0x0, ((v4484 == 1) ? 0x1 : 0x0))
   t38 = (v4492 ^ v4490)
   t39 = (v4494 * v4490)
   t40 = (v4505 >> 0x3c)
   t41 = (v4514 >> 0x20)
   t42 = (v4516 >> (zext<64>(extract<7:0>(v4507)) & 0x3f))
   t43 = (v4523 ^ v4501)
   t44 = (v4548 * v4490)
   t45 = (v4555 ^ v4236)
   t46 = (v4582 + v4574)
   t47 = (v4596 ^ v4592)
   t48 = (v4598 * v4592)
   t49 = (v4609 >> 0x3c)
   t50 = (v4618 >> 0x20)
   t51 = (v4620 >> (zext<64>(extract<7:0>(v4611)) & 0x3f))
   t52 = (v4627 ^ v4605)
   t53 = (v4646 * v4592)
   t54 = (v4659 ^ v4657)
   t55 = (v4661 * v4657)
   t56 = (v4672 >> 0x3c)
   t57 = (v4681 >> 0x20)
   t58 = (v4683 >> (zext<64>(extract<7:0>(v4674)) & 0x3f))
   t59 = (v4690 ^ v4668)
   t60 = (v4697 * v4657)
   t61 = (v4704 ^ v4653)
   t62 = (v4717 ^ v4715)
   t63 = (v4721 * v4715)
   t64 = (v4732 >> 0x3c)
   t65 = (v4741 >> 0x20)
   t66 = (v4743 >> (zext<64>(extract<7:0>(v4734)) & 0x3f))
   t67 = (v4757 ^ v4708)
   t68 = (v4750 ^ v4728)
   t69 = (v4766 * v4715)
   t70 = (v4773 ^ v4653)
   t71 = (v4784 ^ v4777)
   t72 = (v4786 | v4759)
   t73 = concat(extract<63:8>(v4777), ((v4851 == 1) ? 0x1 : 0x0))
   t74 = (v4857 ^ v4855)
   t75 = (v4861 * v4855)
   t76 = (v4872 >> 0x3c)
   t77 = (v4881 >> 0x20)
   t78 = (v4883 >> (zext<64>(extract<7:0>(v4874)) & 0x3f))
   t79 = (v4890 ^ v4868)
   t80 = (v4897 * v4855)
   t81 = concat(extract<63:8>(v4777), 0x0)
   t82 = (v4904 ^ v4653)
   t83 = concat(0x0, ((v4937 == 1) ? 0x1 : 0x0))
   t84 = (v4943 ^ v4941)
   t85 = (v4945 * v4941)
   t86 = (v4956 >> 0x3c)
   t87 = (v4965 >> 0x20)
   t88 = (v4967 >> (zext<64>(extract<7:0>(v4958)) & 0x3f))
   t89 = (v4974 ^ v4952)
   t90 = (v4990 * v4941)
   t91 = (v4997 ^ v4653)
   t92 = (v5024 + v5016)
   t93 = (v5207 ^ v5281)
   t94 = (v5283 - v5318)
   t95 = (v4407 | v4289)
   t96 = (v5281 - v5509)
   t97 = concat(extract<63:8>(v5511), 0x1)
   t98 = (v5502 | v4369)
   t99 = concat(extract<63:8>(v5543), ((v5548 == 0) ? 0x1 : 0x0))
  t100 = concat(extract<63:8>(v5543), (((v5548 == 0) ? 0x1 : 0x0) | 0x1))
  t101 = concat(extract<63:8>(v5543), ((((v5548 == 0) ? 0x1 : 0x0) | 0x1) & 0xef))
  t102 = concat(0x0, ((((v5548 == 0) ? 0x1 : 0x0) | 0x1) & 0xef))
  t103 = zext<?>(v5653)
  t104 = (v5656 * v5654)
  t105 = (v5662 * v5654)
  t106 = (v5677 * v5511)
  t107 = (v5684 + v5509)
  t108 = (v5791 & v5793)
  t109 = (v5793 >> 0x24)
  t110 = zext<?>(v5811)
  t111 = zext<?>(v5819)
  t112 = zext<?>(v5822)
  t113 = zext<?>(v5830)
  t114 = (v5831 << 0x24)
  t115 = (v5795 - v5846)
  t116 = (v5848 + v5839)
  t117 = (v5938 + v5664)
  t118 = (v5960 + v5952)
  t119 = (v5974 + v2833)
  t120 = (v5992 + v5177)
  t121 = (v6010 + v6008)
  t122 = concat(extract<63:8>(v5658), 0x0)
  t123 = zext<?>(v6678)
  t124 = concat(extract<63:8>(v6679), 0x0)
  t125 = (v7646 - v7438)
  t126 = (v8742 ^ v8738)
  t127 = (v8744 * v8738)
  t128 = (v8755 >> 0x3c)
  t129 = (v8764 >> 0x20)
  t130 = (v8766 >> (zext<64>(extract<7:0>(v8757)) & 0x3f))
  t131 = (v8773 ^ v8751)
  t132 = (v8792 * v8738)
  t133 = (v8805 ^ v8803)
  t134 = (v8809 * v8803)
  t135 = (v8820 >> 0x3c)
  t136 = (v8829 >> 0x20)
  t137 = (v8831 >> (zext<64>(extract<7:0>(v8822)) & 0x3f))
  t138 = (v8838 ^ v8816)
  t139 = (v8845 * v8803)
  t140 = (v8852 ^ v8799)
  t141 = concat(0x5d7bfe92515913, ((v8911 == 1) ? 0x1 : 0x0))
  t142 = (v8921 ^ v8919)
  t143 = (v8923 * v8919)
  t144 = (v8934 >> 0x3c)
  t145 = (v8943 >> 0x20)
  t146 = (v8945 >> (zext<64>(extract<7:0>(v8936)) & 0x3f))
  t147 = (v8952 ^ v8930)
  t148 = (v8959 * v8919)
  t149 = (v8966 ^ v8799)
  t150 = concat(0x0, ((v8985 == 1) ? 0x1 : 0x0))
  t151 = (v8995 ^ v8993)
  t152 = (v8999 * v8993)
  t153 = (v9010 >> 0x3c)
  t154 = (v9019 >> 0x20)
  t155 = (v9021 >> (zext<64>(extract<7:0>(v9012)) & 0x3f))
  t156 = (v9028 ^ v9006)
  t157 = (v9058 * v8993)
  t158 = (v9065 ^ v8799)
  t159 = concat(extract<63:8>(v9069), ((v9084 == 1) ? 0x1 : 0x0))
  t160 = (v9094 ^ v9092)
  t161 = (v9096 * v9092)
  t162 = (v9107 >> 0x3c)
  t163 = (v9116 >> 0x20)
  t164 = (v9118 >> (zext<64>(extract<7:0>(v9109)) & 0x3f))
  t165 = (v9125 ^ v9103)
  t166 = (v9132 * v9092)
  t167 = (v9139 ^ v8799)
  t168 = (v9143 - v8784)
  t169 = (v9225 + v9158)
  t170 = zext<?>(v9297)
  t171 = concat(extract<63:8>(v9298), (((v8985 == 1) ? 0x1 : 0x0) & ((v8911 == 1) ? 0x1 : 0x0)))
  t172 = concat(extract<63:8>(v9298), ((((v8985 == 1) ? 0x1 : 0x0) & ((v8911 == 1) ? 0x1 : 0x0)) & ((v9084 == 1) ? 0x1 : 0x0)))
  t173 = zext<?>(v9315)
  t174 = -(v9827)
  t175 = (v9790 - v9827)
  t176 = concat(extract<63:8>(v9902), 0x1)
  t177 = concat(extract<63:8>(v9869), 0x1)
  t178 = (v10133 ^ v6571)
  t179 = (v10148 * v10141)
  t180 = concat(0x0, ((v9084 == 1) ? 0x1 : 0x0))
  t181 = concat(0x0, (((v9084 == 1) ? 0x1 : 0x0) & ((v8911 == 1) ? 0x1 : 0x0)))
  t182 = concat(0x0, ((((v9084 == 1) ? 0x1 : 0x0) & ((v8911 == 1) ? 0x1 : 0x0)) & ((v8985 == 1) ? 0x1 : 0x0)))
  t183 = zext<?>(v10335)
  t184 = (v10665 - v10658)
  t185 = (v10675 + v10667)
  t186 = (v10712 + v10706)
  t187 = zext<?>(v11319)
  t188 = zext<?>(v11530)
  t189 = zext<?>(v11591)
  t190 = zext<?>(v11922)
  t191 = zext<?>(v12013)
  t192 = (v14552 ^ v14626)
  t193 = (v14628 - v14663)
  t194 = concat(extract<63:8>(v14856), 0x0)
  t195 = extract<63:56>(v2048)
  t196 = extract<55:48>(v2048)
  t197 = extract<47:40>(v2048)
  t198 = extract<39:32>(v2048)
  t199 = extract<31:24>(v2048)
  t200 = extract<23:16>(v2048)
  t201 = extract<15:8>(v2048)
  t202 = extract<63:56>(v2050)
  t203 = extract<55:48>(v2050)
  t204 = extract<47:40>(v2050)
  t205 = extract<39:32>(v2050)
  t206 = extract<31:24>(v2050)
  t207 = extract<23:16>(v2050)
  t208 = extract<15:8>(v2050)
  t209 = extract<63:56>(v2054)
  t210 = extract<55:48>(v2054)
  t211 = extract<47:40>(v2054)
  t212 = extract<39:32>(v2054)
  t213 = extract<31:24>(v2054)
  t214 = extract<23:16>(v2054)
  t215 = extract<15:8>(v2054)
  t216 = extract<63:56>(v2058)
  t217 = extract<55:48>(v2058)
  t218 = extract<47:40>(v2058)
  t219 = extract<39:32>(v2058)
  t220 = extract<31:24>(v2058)
  t221 = extract<23:16>(v2058)
  t222 = extract<15:8>(v2058)
  t223 = extract<63:56>(v2056)
  t224 = extract<55:48>(v2056)
  t225 = extract<47:40>(v2056)
  t226 = extract<39:32>(v2056)
  t227 = extract<31:24>(v2056)
  t228 = extract<23:16>(v2056)
  t229 = extract<15:8>(v2056)
  t230 = extract<63:56>(v2051)
  t231 = extract<55:48>(v2051)
  t232 = extract<47:40>(v2051)
  t233 = extract<39:32>(v2051)
  t234 = extract<31:24>(v2051)
  t235 = extract<23:16>(v2051)
  t236 = extract<15:8>(v2051)
  t237 = extract<63:56>(v2053)
  t238 = extract<55:48>(v2053)
  t239 = extract<47:40>(v2053)
  t240 = extract<39:32>(v2053)
  t241 = extract<31:24>(v2053)
  t242 = extract<23:16>(v2053)
  t243 = extract<15:8>(v2053)
  t244 = extract<63:56>(v2055)
  t245 = extract<55:48>(v2055)
  t246 = extract<47:40>(v2055)
  t247 = extract<39:32>(v2055)
  t248 = extract<31:24>(v2055)
  t249 = extract<23:16>(v2055)
  t250 = extract<15:8>(v2055)
  t251 = extract<63:56>(v2057)
  t252 = extract<55:48>(v2057)
  t253 = extract<47:40>(v2057)
  t254 = extract<39:32>(v2057)
  t255 = extract<31:24>(v2057)
  t256 = extract<23:16>(v2057)
  t257 = extract<15:8>(v2057)
  t258 = extract<63:56>(v2403)
  t259 = extract<55:48>(v2403)
  t260 = extract<47:40>(v2403)
  t261 = extract<39:32>(v2403)
  t262 = extract<31:24>(v2403)
  t263 = extract<23:16>(v2403)
  t264 = extract<15:8>(v2403)
  t265 = extract<63:56>(v2059)
  t266 = extract<55:48>(v2059)
  t267 = extract<47:40>(v2059)
  t268 = extract<39:32>(v2059)
  t269 = extract<31:24>(v2059)
  t270 = extract<23:16>(v2059)
  t271 = extract<15:8>(v2059)
  t272 = extract<63:56>(v2049)
  t273 = extract<55:48>(v2049)
  t274 = extract<47:40>(v2049)
  t275 = extract<39:32>(v2049)
  t276 = extract<31:24>(v2049)
  t277 = extract<23:16>(v2049)
  t278 = extract<15:8>(v2049)
  t279 = extract<63:56>(v2818)
  t280 = extract<55:48>(v2818)
  t281 = extract<47:40>(v2818)
  t282 = extract<39:32>(v2818)
  t283 = extract<31:24>(v2818)
  t284 = extract<23:16>(v2818)
  t285 = extract<15:8>(v2818)
  t286 = extract<63:56>(v2966)
  t287 = extract<55:48>(v2966)
  t288 = extract<47:40>(v2966)
  t289 = extract<39:32>(v2966)
  t290 = extract<31:24>(v2966)
  t291 = extract<23:16>(v2966)
  t292 = extract<15:8>(v2966)
  t293 = extract<63:56>(v2996)
  t294 = extract<55:48>(v2996)
  t295 = extract<47:40>(v2996)
  t296 = extract<39:32>(v2996)
  t297 = extract<31:24>(v2996)
  t298 = extract<23:16>(v2996)
  t299 = extract<15:8>(v2996)
  t300 = extract<63:56>(v3022)
  t301 = extract<55:48>(v3022)
  t302 = extract<47:40>(v3022)
  t303 = extract<39:32>(v3022)
  t304 = extract<31:24>(v3022)
  t305 = extract<23:16>(v3022)
  t306 = extract<15:8>(v3022)
  t307 = extract<63:56>(v3035)
  t308 = extract<55:48>(v3035)
  t309 = extract<47:40>(v3035)
  t310 = extract<39:32>(v3035)
  t311 = extract<31:24>(v3035)
  t312 = extract<23:16>(v3035)
  t313 = extract<15:8>(v3035)
  t314 = extract<63:56>(v3980)
  t315 = extract<55:48>(v3980)
  t316 = extract<47:40>(v3980)
  t317 = extract<39:32>(v3980)
  t318 = extract<31:24>(v3980)
  t319 = extract<23:16>(v3980)
  t320 = extract<15:8>(v3980)
  t321 = extract<63:56>(v4021)
  t322 = extract<55:48>(v4021)
  t323 = extract<47:40>(v4021)
  t324 = extract<39:32>(v4021)
  t325 = extract<31:24>(v4021)
  t326 = extract<23:16>(v4021)
  t327 = extract<15:8>(v4021)
  t328 = extract<63:56>(v4093)
  t329 = extract<55:48>(v4093)
  t330 = extract<47:40>(v4093)
  t331 = extract<39:32>(v4093)
  t332 = extract<31:24>(v4093)
  t333 = extract<23:16>(v4093)
  t334 = extract<15:8>(v4093)
  t335 = extract<63:56>(v4154)
  t336 = extract<55:48>(v4154)
  t337 = extract<47:40>(v4154)
  t338 = extract<39:32>(v4154)
  t339 = extract<31:24>(v4154)
  t340 = extract<23:16>(v4154)
  t341 = extract<15:8>(v4154)
  t342 = extract<63:56>(v4289)
  t343 = extract<55:48>(v4289)
  t344 = extract<47:40>(v4289)
  t345 = extract<39:32>(v4289)
  t346 = extract<31:24>(v4289)
  t347 = extract<23:16>(v4289)
  t348 = extract<15:8>(v4289)
  t349 = extract<63:56>(v4369)
  t350 = extract<55:48>(v4369)
  t351 = extract<47:40>(v4369)
  t352 = extract<39:32>(v4369)
  t353 = extract<31:24>(v4369)
  t354 = extract<23:16>(v4369)
  t355 = extract<15:8>(v4369)
  t356 = (v4915 - v4922)
  t357 = extract<63:56>(v5511)
  t358 = extract<55:48>(v5511)
  t359 = extract<47:40>(v5511)
  t360 = extract<39:32>(v5511)
  t361 = extract<31:24>(v5511)
  t362 = extract<23:16>(v5511)
  t363 = extract<15:8>(v5511)
  t364 = extract<63:56>(v5343)
  t365 = extract<55:48>(v5343)
  t366 = extract<47:40>(v5343)
  t367 = extract<39:32>(v5343)
  t368 = extract<31:24>(v5343)
  t369 = extract<23:16>(v5343)
  t370 = extract<15:8>(v5343)
  t371 = ((((v5548 == 0) ? 0x1 : 0x0) | 0x1) & 0xef)
  t372 = zext<?>(v5652)
  t373 = extract<63:56>(v5688)
  t374 = extract<55:48>(v5688)
  t375 = extract<47:40>(v5688)
  t376 = extract<39:32>(v5688)
  t377 = extract<31:24>(v5688)
  t378 = extract<23:16>(v5688)
  t379 = extract<15:8>(v5688)
  t380 = (extract<31:0>(v5809) << 0x10)
  t381 = extract<31:0>((v5812 + v5802))
  t382 = (v5811 & extract<31:0>(v5802))
  t383 = (v5819 - v5822)
  t384 = extract<63:56>(v5868)
  t385 = extract<55:48>(v5868)
  t386 = extract<47:40>(v5868)
  t387 = extract<39:32>(v5868)
  t388 = extract<31:24>(v5868)
  t389 = extract<23:16>(v5868)
  t390 = extract<15:8>(v5868)
  t391 = extract<63:56>(v6030)
  t392 = extract<55:48>(v6030)
  t393 = extract<47:40>(v6030)
  t394 = extract<39:32>(v6030)
  t395 = extract<31:24>(v6030)
  t396 = extract<23:16>(v6030)
  t397 = extract<15:8>(v6030)
  t398 = extract<63:56>(v6480)
  t399 = extract<55:48>(v6480)
  t400 = extract<47:40>(v6480)
  t401 = extract<39:32>(v6480)
  t402 = extract<31:24>(v6480)
  t403 = extract<23:16>(v6480)
  t404 = extract<15:8>(v6480)
  t405 = extract<63:56>(v6506)
  t406 = extract<55:48>(v6506)
  t407 = extract<47:40>(v6506)
  t408 = extract<39:32>(v6506)
  t409 = extract<31:24>(v6506)
  t410 = extract<23:16>(v6506)
  t411 = extract<15:8>(v6506)
  t412 = extract<63:56>(v6558)
  t413 = extract<55:48>(v6558)
  t414 = extract<47:40>(v6558)
  t415 = extract<39:32>(v6558)
  t416 = extract<31:24>(v6558)
  t417 = extract<23:16>(v6558)
  t418 = extract<15:8>(v6558)
  t419 = extract<63:56>(v6571)
  t420 = extract<55:48>(v6571)
  t421 = extract<47:40>(v6571)
  t422 = extract<39:32>(v6571)
  t423 = extract<31:24>(v6571)
  t424 = extract<23:16>(v6571)
  t425 = extract<15:8>(v6571)
  t426 = extract<63:56>(v6584)
  t427 = extract<55:48>(v6584)
  t428 = extract<47:40>(v6584)
  t429 = extract<39:32>(v6584)
  t430 = extract<31:24>(v6584)
  t431 = extract<23:16>(v6584)
  t432 = extract<15:8>(v6584)
  t433 = extract<63:56>(v6610)
  t434 = extract<55:48>(v6610)
  t435 = extract<47:40>(v6610)
  t436 = extract<39:32>(v6610)
  t437 = extract<31:24>(v6610)
  t438 = extract<23:16>(v6610)
  t439 = extract<15:8>(v6610)
  t440 = extract<63:56>(v6623)
  t441 = extract<55:48>(v6623)
  t442 = extract<47:40>(v6623)
  t443 = extract<39:32>(v6623)
  t444 = extract<31:24>(v6623)
  t445 = extract<23:16>(v6623)
  t446 = extract<15:8>(v6623)
  t447 = extract<31:0>(v6080)
  t448 = (v8896 - v8903)
  t449 = ((v8911 == 1) ? 0x1 : 0x0)
  t450 = (v8970 - v8977)
  t451 = ((v8985 == 1) ? 0x1 : 0x0)
  t452 = (v9069 - v9076)
  t453 = ((v9084 == 1) ? 0x1 : 0x0)
  t454 = extract<31:0>(v8987)
  t455 = ((((v8985 == 1) ? 0x1 : 0x0) & ((v8911 == 1) ? 0x1 : 0x0)) & ((v9084 == 1) ? 0x1 : 0x0))
  t456 = zext<?>(v9314)
  t457 = extract<63:56>(v9902)
  t458 = extract<55:48>(v9902)
  t459 = extract<47:40>(v9902)
  t460 = extract<39:32>(v9902)
  t461 = extract<31:24>(v9902)
  t462 = extract<23:16>(v9902)
  t463 = extract<15:8>(v9902)
  t464 = ((((v9084 == 1) ? 0x1 : 0x0) & ((v8911 == 1) ? 0x1 : 0x0)) & ((v8985 == 1) ? 0x1 : 0x0))
  t465 = zext<?>(v10334)
  t466 = extract<63:56>(v10720)
  t467 = extract<55:48>(v10720)
  t468 = extract<47:40>(v10720)
  t469 = extract<39:32>(v10720)
  t470 = extract<31:24>(v10720)
  t471 = extract<23:16>(v10720)
  t472 = extract<15:8>(v10720)
  t473 = concat(v2644, v2645, v2646, v2647, v2648, v2649, v2650, v2651, v2625, v2626, v2627, v2628, v2629, v2630, v2631, v2632)
  t474 = concat(v2494, v2495, v2496, v2497, v2498, v2499, v2500, v2501, v10729, v10730, v10731, v10732, v10733, v10734, v10735, v10736)
  t475 = concat(v2450, v2451, v2452, v2453, v2454, v2455, v2456, v2457, v10447, v10448, v10449, v10450, v10451, v10452, v10453, v10454)
  t476 = concat(v2143, v2144, v2145, v2146, v2147, v2148, v2149, v2150, v2124, v2125, v2126, v2127, v2128, v2129, v2130, v2131)
  t477 = concat(v9922, v9923, v9924, v9925, v9926, v9927, v9928, v9929, v9911, v9912, v9913, v9914, v9915, v9916, v9917, v9918)
  t478 = extract<63:56>(v11229)
  t479 = extract<55:48>(v11229)
  t480 = extract<47:40>(v11229)
  t481 = extract<39:32>(v11229)
  t482 = extract<31:24>(v11229)
  t483 = extract<23:16>(v11229)
  t484 = extract<15:8>(v11229)
  t485 = extract<63:56>(v12163)
  t486 = extract<55:48>(v12163)
  t487 = extract<47:40>(v12163)
  t488 = extract<39:32>(v12163)
  t489 = extract<31:24>(v12163)
  t490 = extract<23:16>(v12163)
  t491 = extract<15:8>(v12163)
  t492 = extract<63:56>(v12341)
  t493 = extract<55:48>(v12341)
  t494 = extract<47:40>(v12341)
  t495 = extract<39:32>(v12341)
  t496 = extract<31:24>(v12341)
  t497 = extract<23:16>(v12341)
  t498 = extract<15:8>(v12341)
  t499 = extract<63:56>(v14856)
  t500 = extract<55:48>(v14856)
  t501 = extract<47:40>(v14856)
  t502 = extract<39:32>(v14856)
  t503 = extract<31:24>(v14856)
  t504 = extract<23:16>(v14856)
  t505 = extract<15:8>(v14856)
  t506 = extract<63:56>(v14688)
  t507 = extract<55:48>(v14688)
  t508 = extract<47:40>(v14688)
  t509 = extract<39:32>(v14688)
  t510 = extract<31:24>(v14688)
  t511 = extract<23:16>(v14688)
  t512 = extract<15:8>(v14688)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1427ad88d: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1426889c9: mov rbp, rsp
    rbp = v2783;

    // 0x1426889d3: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1426889db: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x1426889e7: mov rdx, qword ptr [r12 + 0xa8]
    rdx = v2315;

    // 0x1426889ef: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x1426889fb: mov r15, qword ptr [r12 + 0x1a0]
    r15 = v2744;

    // 0x142688a79: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x142688a89: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x142688a95: mov rcx, qword ptr [r12 + 0x100]
    rcx = v2055;

    // 0x142688ab0: mov rcx, qword ptr [r12 + 0x150]
    rcx = v2403;

    // 0x142688abc: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x142688ac8: mov rcx, qword ptr [r12 + 0x198]
    rcx = v2729;

    // 0x142688ae6: mov rdi, rcx
    rdi = v3061;

    // 0x142688ae9: mov r10, rcx
    r10 = v3061;

    // 0x142688aec: xor rdi, rsi
    rdi = v3063;

    // 0x142688af3: mov rcx, rdi
    rcx = v3076;

    // 0x142688afa: mov rbx, rdi
    rbx = v3076;

    // 0x142688b0e: mov r9, r10
    r9 = v3067;

    // 0x142688b11: mov r14, r10
    r14 = v3067;

    // 0x142688b14: xor r9, r8
    r9 = v3105;

    // 0x142688b1b: mov rcx, r9
    rcx = v3118;

    // 0x142688b22: mov r10, r9
    r10 = v3118;

    // 0x142688b5b: mov r8, r14
    r8 = v3109;

    // 0x142688b5e: xor r8, rsi
    r8 = v3185;

    // 0x142688b65: mov rcx, r8
    rcx = v3207;

    // 0x142688b6c: mov r9, r8
    r9 = v3207;

    // 0x142688baa: mov r8, r14
    r8 = v3109;

    // 0x142688bad: xor r8, rdi
    r8 = v3298;

    // 0x142688bb4: mov rcx, r8
    rcx = v3309;

    // 0x142688bbb: mov r9, r8
    r9 = v3309;

    // 0x142688c64: add r13, rax
    r13 = v3274;

    // 0x142688c6b: add r9, rax
    r9 = v3274;

    // 0x142688c72: add rbx, rax
    rbx = v3274;

    // 0x142688c79: add rsi, rax
    rsi = v3274;

    // 0x142688c84: add r14, rax
    r14 = v3274;

    // 0x142688cb6: mov r8, qword ptr [rbp - 0x28]
    r8 = v2983;

    // 0x142688cba: mov rax, r8
    rax = v3623;

    // 0x142688cbd: xor rax, r11
    rax = v3621;

    // 0x142688cc4: mov rcx, rax
    rcx = v3634;

    // 0x142688ccb: mov r15, rax
    r15 = v3634;

    // 0x142688ce2: mov r10, r8
    r10 = v3623;

    // 0x142688ce5: xor r10, rsi
    r10 = v3670;

    // 0x142688cec: mov rcx, r10
    rcx = v3681;

    // 0x142688cf3: mov rdx, r10
    rdx = v3681;

    // 0x142688d12: mov rsi, r8
    rsi = v3623;

    // 0x142688d15: xor rsi, rax
    rsi = v3725;

    // 0x142688d1c: mov rcx, rsi
    rcx = v3736;

    // 0x142688d23: mov r10, rsi
    r10 = v3736;

    // 0x142688d4e: mov rax, r8
    rax = v3623;

    // 0x142688d51: xor rax, r11
    rax = v3792;

    // 0x142688d58: mov rcx, rax
    rcx = v3803;

    // 0x142688d5f: mov r10, rax
    r10 = v3803;

    // 0x142688d80: mov rax, qword ptr [rbp - 0x18]
    rax = v2879;

    // 0x142688d90: mov rsi, qword ptr [rbp - 0x10]
    rsi = v3552;

    // 0x142688dca: mov rax, r8
    rax = v3623;

    // 0x142688dcd: xor rax, rdi
    rax = v3938;

    // 0x142688dd4: mov rcx, rax
    rcx = v3949;

    // 0x142688ddb: mov r11, rax
    r11 = v3949;

    // 0x142688dec: mov rcx, qword ptr [rbp - 0x20]
    rcx = v3022;

    // 0x142688e0c: mov rax, qword ptr [rbp - 0x60]
    rax = v3035;

    // 0x142688e30: mov r15, qword ptr [rbp - 0x70]
    r15 = v2846;

    // 0x142688e4a: mov rcx, qword ptr [rbx + r8]
    rcx = v4021;

    // 0x142688e62: mov r13, qword ptr [rbp - 0x50]
    r13 = v2966;

    // 0x142688e66: mov rdi, r13
    rdi = v4110;

    // 0x142688e69: xor rdi, rdx
    rdi = t1;

    // 0x142688e6c: imul rdi, rdx
    rdi = t2;

    // 0x142688e70: mov rcx, rdi
    rcx = v4121;

    // 0x142688e73: shr rcx, 0x3c
    rcx = t3;

    // 0x142688e77: mov rsi, rdi
    rsi = v4121;

    // 0x142688e7a: shr rsi, 0x20
    rsi = t4;

    // 0x142688e7e: shr rsi, cl
    rsi = t5;

    // 0x142688e81: mov rcx, r8
    rcx = v3978;

    // 0x142688e84: mov r8, qword ptr [rbp - 0x10]
    r8 = v3875;

    // 0x142688e88: mov r8, qword ptr [r8 + rcx]
    r8 = v4021;

    // 0x142688e94: xor rsi, rdi
    rsi = t6;

    // 0x142688e97: imul rsi, rdx
    rsi = t7;

    // 0x142688ea5: mov r8, r13
    r8 = v4110;

    // 0x142688ea8: xor r8, rdi
    r8 = t8;

    // 0x142688eab: imul r8, rdi
    r8 = t9;

    // 0x142688eaf: mov rcx, r8
    rcx = v4200;

    // 0x142688eb2: shr rcx, 0x3c
    rcx = t10;

    // 0x142688eb6: mov rdx, r8
    rdx = v4200;

    // 0x142688eb9: shr rdx, 0x20
    rdx = t11;

    // 0x142688ebd: shr rdx, cl
    rdx = t12;

    // 0x142688ec0: xor rdx, r8
    rdx = t13;

    // 0x142688ec3: imul rdx, rdi
    rdx = t14;

    // 0x142688ec7: xor rsi, rdx
    rsi = t15;

    // 0x142688ed4: mov r9, r13
    r9 = v4110;

    // 0x142688ed7: xor r9, r8
    r9 = t16;

    // 0x142688eda: imul r9, r8
    r9 = t17;

    // 0x142688ede: mov rcx, r9
    rcx = v4258;

    // 0x142688ee1: shr rcx, 0x3c
    rcx = t18;

    // 0x142688ee5: mov rdi, r9
    rdi = v4258;

    // 0x142688ee8: shr rdi, 0x20
    rdi = t19;

    // 0x142688eec: shr rdi, cl
    rdi = t20;

    // 0x142688ef9: xor rcx, rsi
    rcx = t21;

    // 0x142688efc: mov r11, rcx
    r11 = v4289;

    // 0x142688f06: xor rdi, r9
    rdi = t22;

    // 0x142688f09: imul rdi, r8
    rdi = t23;

    // 0x142688f0d: xor rdi, rdx
    rdi = t24;

    // 0x142688f1a: mov r8, r13
    r8 = v4110;

    // 0x142688f1d: xor r8, rsi
    r8 = t25;

    // 0x142688f20: imul r8, rsi
    r8 = t26;

    // 0x142688f24: mov rcx, r8
    rcx = v4338;

    // 0x142688f27: shr rcx, 0x3c
    rcx = t27;

    // 0x142688f2b: mov r9, r8
    r9 = v4338;

    // 0x142688f2e: shr r9, 0x20
    r9 = t28;

    // 0x142688f32: shr r9, cl
    r9 = t29;

    // 0x142688f3f: xor rcx, rdi
    rcx = t30;

    // 0x142688f49: xor r9, r8
    r9 = t31;

    // 0x142688f4c: imul r9, rsi
    r9 = t32;

    // 0x142688f50: xor r9, rdx
    r9 = t33;

    // 0x142688f5d: xor r8, r9
    r8 = t34;

    // 0x142688f72: sub rsi, r10
    rsi = v4430;

    // 0x142688f88: or rcx, r11
    rcx = t35;

    // 0x142688f8d: or rcx, r8
    rcx = t36;

    // 0x142688f90: sete dil
    rdi = t37;

    // 0x142688f94: mov rbx, rdi
    rbx = v4486;

    // 0x142688fa1: mov r9, r13
    r9 = v4110;

    // 0x142688fa4: xor r9, rdi
    r9 = t38;

    // 0x142688fa7: imul r9, rdi
    r9 = t39;

    // 0x142688fab: mov rcx, r9
    rcx = v4501;

    // 0x142688fae: shr rcx, 0x3c
    rcx = t40;

    // 0x142688fb2: mov r11, r9
    r11 = v4501;

    // 0x142688fb5: shr r11, 0x20
    r11 = t41;

    // 0x142688fb9: shr r11, cl
    r11 = t42;

    // 0x142688fc2: xor r11, r9
    r11 = t43;

    // 0x142688fc5: imul r11, rdi
    r11 = t44;

    // 0x142688fc9: xor r11, rdx
    r11 = t45;

    // 0x142688fcc: add rsi, r10
    rsi = v4056;

    // 0x142688fcf: sub r11, rsi
    r11 = v4559;

    // 0x142688fdc: add rax, r11
    rax = t46;

    // 0x142688fe9: mov r10, qword ptr [rbp - 0x10]
    r10 = v4154;

    // 0x142688fed: mov r9, r10
    r9 = v4594;

    // 0x142688ff0: xor r9, rdx
    r9 = t47;

    // 0x142688ff3: imul r9, rdx
    r9 = t48;

    // 0x142688ff7: mov rcx, r9
    rcx = v4605;

    // 0x142688ffa: shr rcx, 0x3c
    rcx = t49;

    // 0x142688ffe: mov rdi, r9
    rdi = v4605;

    // 0x142689001: shr rdi, 0x20
    rdi = t50;

    // 0x142689005: shr rdi, cl
    rdi = t51;

    // 0x14268900c: add rax, rsi
    rax = v4566;

    // 0x14268900f: xor rdi, r9
    rdi = t52;

    // 0x142689012: imul rdi, rdx
    rdi = t53;

    // 0x142689020: mov r9, r10
    r9 = v4594;

    // 0x142689023: xor r9, rsi
    r9 = t54;

    // 0x142689026: imul r9, rsi
    r9 = t55;

    // 0x14268902a: mov rcx, r9
    rcx = v4668;

    // 0x14268902d: shr rcx, 0x3c
    rcx = t56;

    // 0x142689031: mov rdx, r9
    rdx = v4668;

    // 0x142689034: shr rdx, 0x20
    rdx = t57;

    // 0x142689038: shr rdx, cl
    rdx = t58;

    // 0x14268903b: xor rdx, r9
    rdx = t59;

    // 0x14268903e: imul rdx, rsi
    rdx = t60;

    // 0x142689042: xor rdx, rdi
    rdx = t61;

    // 0x14268904f: mov r9, r10
    r9 = v4594;

    // 0x142689052: mov r11, r10
    r11 = v4594;

    // 0x142689055: xor r9, rsi
    r9 = t62;

    // 0x142689058: imul r9, rsi
    r9 = t63;

    // 0x14268905c: mov rcx, r9
    rcx = v4728;

    // 0x14268905f: shr rcx, 0x3c
    rcx = t64;

    // 0x142689063: mov r10, r9
    r10 = v4728;

    // 0x142689066: shr r10, 0x20
    r10 = t65;

    // 0x14268906a: shr r10, cl
    r10 = t66;

    // 0x142689077: xor rcx, rdx
    rcx = t67;

    // 0x14268907a: xor r10, r9
    r10 = t68;

    // 0x14268907d: imul r10, rsi
    r10 = t69;

    // 0x142689081: xor r10, rdi
    r10 = t70;

    // 0x14268908e: xor rdx, r10
    rdx = t71;

    // 0x14268909d: mov r12, r15
    r12 = v4062;

    // 0x1426890a0: mov r15, qword ptr [rbp - 0x18]
    r15 = v2879;

    // 0x1426890a7: mov r9, rax
    r9 = v4638;

    // 0x1426890b9: or rdx, rcx
    rdx = t72;

    // 0x1426890bc: sete r10b
    r10 = t73;

    // 0x1426890ca: mov rsi, r11
    rsi = v4719;

    // 0x1426890cd: mov r14, r11
    r14 = v4719;

    // 0x1426890d0: xor rsi, rdx
    rsi = t74;

    // 0x1426890d3: imul rsi, rdx
    rsi = t75;

    // 0x1426890d7: mov rcx, rsi
    rcx = v4868;

    // 0x1426890da: shr rcx, 0x3c
    rcx = t76;

    // 0x1426890de: mov r11, rsi
    r11 = v4868;

    // 0x1426890e1: shr r11, 0x20
    r11 = t77;

    // 0x1426890e5: shr r11, cl
    r11 = t78;

    // 0x1426890e8: xor r11, rsi
    r11 = t79;

    // 0x1426890eb: imul r11, rdx
    r11 = t80;

    // 0x1426890ef: and r10b, r15b
    r10 = t81;

    // 0x1426890f2: xor r11, rdi
    r11 = t82;

    // 0x142689104: sete bl
    rbx = t83;

    // 0x142689111: mov r11, r14
    r11 = v4859;

    // 0x142689114: xor r11, rsi
    r11 = t84;

    // 0x142689117: imul r11, rsi
    r11 = t85;

    // 0x14268911b: mov rcx, r11
    rcx = v4952;

    // 0x14268911e: shr rcx, 0x3c
    rcx = t86;

    // 0x142689122: mov r14, r11
    r14 = v4952;

    // 0x142689125: shr r14, 0x20
    r14 = t87;

    // 0x142689129: shr r14, cl
    r14 = t88;

    // 0x142689132: xor r14, r11
    r14 = t89;

    // 0x142689135: imul r14, rsi
    r14 = t90;

    // 0x142689139: xor r14, rdi
    r14 = t91;

    // 0x14268913c: sub r14, rax
    r14 = v5001;

    // 0x14268913f: sub r14, r9
    r14 = v5008;

    // 0x14268914c: add rdi, r14
    rdi = t92;

    // 0x142689159: mov rdx, qword ptr [rbp - 0x98]
    rdx = v3109;

    // 0x142689160: xor rdx, rsi
    rdx = v5034;

    // 0x142689167: mov rcx, rdx
    rcx = v5045;

    // 0x14268916e: mov r10, rdx
    r10 = v5045;

    // 0x142689178: mov r13, qword ptr [rbp - 0x30]
    r13 = v3375;

    // 0x142689191: sub r10, rax
    r10 = v5094;

    // 0x142689194: sub r10, r9
    r10 = v5105;

    // 0x142689197: sub r10, rdi
    r10 = v5113;

    // 0x1426891a7: add rax, qword ptr [rbp - 0x68]
    rax = v2805;

    // 0x1426891ab: add rax, r9
    rax = v5139;

    // 0x1426891ae: add rax, rdi
    rax = v5147;

    // 0x1426891c2: add rsi, rcx
    rsi = v5165;

    // 0x1426891e3: mov rax, qword ptr [rbp - 0x28]
    rax = v2983;

    // 0x1426891f1: mov rdi, qword ptr [rbp - 0x20]
    rdi = v4038;

    // 0x1426891f5: or rdi, rax
    rdi = v5219;

    // 0x1426891f8: mov r15, rdi
    r15 = v5239;

    // 0x14268921b: add rax, rcx
    rax = v5254;

    // 0x14268922b: mov rdx, qword ptr [rbp - 0x38]
    rdx = v2996;

    // 0x14268922f: xor r9, rdx
    r9 = t93;

    // 0x142689232: mov r12, qword ptr [rbp - 0x50]
    r12 = v2966;

    // 0x142689236: add r12, rax
    r12 = v5290;

    // 0x142689239: add rcx, rax
    rcx = v5274;

    // 0x14268923c: mov r11, rax
    r11 = v5264;

    // 0x14268923f: add rax, r9
    rax = v5283;

    // 0x142689242: mov r14, qword ptr [rbp - 0xc8]
    r14 = v2818;

    // 0x142689249: sub r9, r14
    r9 = t94;

    // 0x142689254: add r9, r14
    r9 = v5318;

    // 0x142689273: add r10, r14
    r10 = v5353;

    // 0x142689276: mov r14, qword ptr [rbp - 0x80]
    r14 = v4448;

    // 0x14268927a: or r14, qword ptr [rbp - 0x48]
    r14 = v4530;

    // 0x14268927e: mov r15, r12
    r15 = v5292;

    // 0x142689285: sub r11, r15
    r11 = v5308;

    // 0x142689292: add r14, r11
    r14 = v5394;

    // 0x142689295: mov r12, qword ptr [rbp - 0x78]
    r12 = v4829;

    // 0x14268929d: sub rcx, r15
    rcx = v5300;

    // 0x1426892a0: sub rcx, r14
    rcx = v5410;

    // 0x1426892b0: mov rcx, r15
    rcx = v5382;

    // 0x1426892b3: sub rax, r15
    rax = v5310;

    // 0x1426892b6: add rcx, r10
    rcx = v5363;

    // 0x1426892b9: sub rax, r14
    rax = v5438;

    // 0x1426892bc: add rcx, r14
    rcx = v5406;

    // 0x1426892c3: sub rax, r11
    rax = v5454;

    // 0x1426892c6: add rcx, r11
    rcx = v5470;

    // 0x1426892cd: add rcx, rax
    rcx = v5490;

    // 0x1426892d0: or r8, qword ptr [rbp - 0x88]
    r8 = t95;

    // 0x1426892d7: mov r14, qword ptr [rbp - 0xc0]
    r14 = v3048;

    // 0x1426892de: sub rdx, r14
    rdx = t96;

    // 0x1426892ec: mov dl, byte ptr [rbp - 2]
    rdx = t97;

    // 0x1426892f1: or r8, qword ptr [rbp - 0x90]
    r8 = t98;

    // 0x1426892f8: mov r15, qword ptr [rbp - 0xb8]
    r15 = v2673;

    // 0x14268930d: setne r8b
    r8 = t99;

    // 0x14268931b: mov rsi, qword ptr [rbp - 0x28]
    rsi = v5219;

    // 0x14268932d: add r10, r9
    r10 = v5595;

    // 0x14268933c: or r8b, dl
    r8 = t100;

    // 0x14268933f: and r8b, al
    r8 = t101;

    // 0x142689342: sub r9, r10
    r9 = v5591;

    // 0x14268934c: or al, r8b
    rax = t102;

    // 0x14268934f: movzx ecx, al
    rcx = t103;

    // 0x14268935c: imul r13, rcx
    r13 = t104;

    // 0x14268936a: imul rax, rcx
    rax = t105;

    // 0x14268936e: mov rdx, qword ptr [rbp - 0x30]
    rdx = v5076;

    // 0x142689372: or rcx, rdx
    rcx = v5654;

    // 0x142689375: or rcx, rbx
    rcx = v5670;

    // 0x142689378: imul rcx, qword ptr [rbp - 0x38]
    rcx = t106;

    // 0x14268937d: add rcx, r14
    rcx = t107;

    // 0x14268939a: or rcx, rdx
    rcx = v5668;

    // 0x14268939d: mov r11, rdx
    r11 = v5668;

    // 0x1426893a0: or rcx, rbx
    rcx = v4983;

    // 0x1426893bb: add rcx, rdi
    rcx = v5766;

    // 0x1426893d7: mov rdi, qword ptr [rbp - 0x10]
    rdi = v4154;

    // 0x1426893db: and rcx, rdi
    rcx = t108;

    // 0x1426893de: shr rdi, 0x24
    rdi = t109;

    // 0x1426893e2: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v4093;

    // 0x1426893e9: shl edx, 0x10
    rdx = t110;

    // 0x1426893ec: lea r8d, [rdx + rdi]
    r8 = t111;

    // 0x1426893f0: and edx, edi
    rdx = t112;

    // 0x1426893f2: sub r8d, edx
    r8 = t113;

    // 0x1426893f5: shl r8, 0x24
    r8 = t114;

    // 0x1426893f9: mov rdi, qword ptr [rbp - 0x60]
    rdi = v3035;

    // 0x1426893fd: sub rcx, rdi
    rcx = t115;

    // 0x142689400: add rcx, r8
    rcx = t116;

    // 0x142689407: add rcx, rdi
    rcx = v5846;

    // 0x14268941f: add rcx, qword ptr [rbp - 0x68]
    rcx = v2805;

    // 0x142689423: add rcx, r10
    rcx = v5893;

    // 0x142689433: add rdi, r9
    rdi = v5911;

    // 0x142689447: add rcx, rax
    rcx = t117;

    // 0x14268944e: sub rax, rcx
    rax = v5664;

    // 0x14268945b: add rdx, rax
    rdx = t118;

    // 0x142689462: mov rax, r13
    rax = v5658;

    // 0x142689465: add rax, qword ptr [rbp - 0x58]
    rax = t119;

    // 0x142689469: add rax, rcx
    rax = v5976;

    // 0x14268946c: add rax, rdx
    rax = v5984;

    // 0x14268946f: add rax, qword ptr [rbp - 0x18]
    rax = t120;

    // 0x142689473: mov rcx, rax
    rcx = v6000;

    // 0x142689480: add rax, rcx
    rax = t121;

    // 0x142689483: mov r12, r15
    r12 = v5550;

    // 0x14268948d: pop rbp
    rbp = v2057;

    // 0x14102f3a3: mov rbp, rsp
    rbp = v6035;

    // 0x14102f3ad: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x14102f3b5: mov r14, qword ptr [r12 + 0x198]
    r14 = v5919;

    // 0x14102f3d7: setb r13b
    r13 = t122;

    // 0x14102f40e: imul rsi, rax
    rsi = v6124;

    // 0x14102f469: mov rbx, r9
    rbx = v6194;

    // 0x14102f48a: mov rdi, rdx
    rdi = v6258;

    // 0x14102f490: sub rdi, r8
    rdi = v6268;

    // 0x14102f4a7: add rsi, r8
    rsi = v6298;

    // 0x14102f4aa: add rsi, r9
    rsi = v6306;

    // 0x14102f4c7: mov r11, qword ptr [r12 + 0xc0]
    r11 = v2390;

    // 0x14102f4e9: imul r9, rax
    r9 = v6371;

    // 0x14102f4ed: mov r8, qword ptr [r12 + 0xf0]
    r8 = v2406;

    // 0x14102f51c: mov r9, rbx
    r9 = v6235;

    // 0x14102f527: add rdi, r10
    rdi = v6453;

    // 0x14102f533: mov r8, qword ptr [r12]
    r8 = v5177;

    // 0x14102f53e: mov rax, qword ptr [r12 + 8]
    rax = v5343;

    // 0x14102f553: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x14102f55c: mov rax, qword ptr [r12 + 0x88]
    rax = v5494;

    // 0x14102f589: mov r8, qword ptr [r12 + 0xf8]
    r8 = v2053;

    // 0x14102f598: mov r8, qword ptr [r12 + 0x100]
    r8 = v5688;

    // 0x14102f5a7: mov r8, qword ptr [r12 + 0x120]
    r8 = v2057;

    // 0x14102f5b6: mov r8, qword ptr [r12 + 0x128]
    r8 = v5776;

    // 0x14102f5c5: mov r8, qword ptr [r12 + 0x150]
    r8 = v2403;

    // 0x14102f5d4: mov r8, qword ptr [r12 + 0x158]
    r8 = v5868;

    // 0x14102f5fe: mov rsi, rdx
    rsi = v6258;

    // 0x14102f611: mov ebx, r13d
    rbx = t123;

    // 0x14102f614: or bl, r9b
    rbx = t124;

    // 0x14102f621: add rdi, r8
    rdi = v6694;

    // 0x14102f641: mov r8, rdx
    r8 = v6258;

    // 0x14102f65b: add rdi, r9
    rdi = v6747;

    // 0x14102f680: mov r8, rdx
    r8 = v6258;

    // 0x14102f69a: add rdi, r9
    rdi = v6811;

    // 0x14102f6bf: mov r8, rdx
    r8 = v6258;

    // 0x14102f6d9: add rdi, r9
    rdi = v6875;

    // 0x14102f6fe: mov r8, rdx
    r8 = v6258;

    // 0x14102f718: add rdi, r9
    rdi = v6939;

    // 0x14102f73d: mov r8, rdx
    r8 = v6258;

    // 0x14102f757: add rdi, r9
    rdi = v7003;

    // 0x14102f779: mov r8, rdx
    r8 = v6258;

    // 0x14102f793: add rdi, r9
    rdi = v7067;

    // 0x14102f7b8: mov r8, rdx
    r8 = v6258;

    // 0x14102f7d2: add rdi, r9
    rdi = v7131;

    // 0x14102f7f7: mov r8, rdx
    r8 = v6258;

    // 0x14102f81b: mov r8, r11
    r8 = v6340;

    // 0x14102f827: sub r8, r9
    r8 = v7222;

    // 0x14102f83a: add rdi, r9
    rdi = v7248;

    // 0x14102f845: add rdi, rsi
    rdi = v7256;

    // 0x14102f863: mov rsi, rdx
    rsi = v6258;

    // 0x14102f876: mov rsi, qword ptr [rbp - 0x98]
    rsi = v6164;

    // 0x14102f87d: or rsi, r15
    rsi = v7320;

    // 0x14102f880: imul r8, rsi
    r8 = v7312;

    // 0x14102f8af: imul r8, rsi
    r8 = v7390;

    // 0x14102f8e9: mov r14, r9
    r14 = v7289;

    // 0x14102f8ef: mov r15, r9
    r15 = v7289;

    // 0x14102f907: mov r10, r11
    r10 = v7504;

    // 0x14102f915: add r10, rdx
    r10 = v7517;

    // 0x14102f91f: mov rcx, rbx
    rcx = v7529;

    // 0x14102f926: add rcx, r10
    rcx = v7521;

    // 0x14102f933: mov r13, rcx
    r13 = v7542;

    // 0x14102f939: add r13, r13
    r13 = v7554;

    // 0x14102f93c: mov r8, rcx
    r8 = v7542;

    // 0x14102f93f: sub r8, r13
    r8 = v7569;

    // 0x14102f95e: mov r14, r9
    r14 = v7289;

    // 0x14102f972: mov r9, qword ptr [rbp - 0xb0]
    r9 = v6623;

    // 0x14102f979: sub r9, rax
    r9 = t125;

    // 0x14102f97c: mov rax, qword ptr [rbp - 0x30]
    rax = v6254;

    // 0x14102f990: mov r15, r10
    r15 = v7521;

    // 0x14102f9ad: add r10, r8
    r10 = v7706;

    // 0x14102f9b0: add rcx, rdi
    rcx = v7550;

    // 0x14102f9c0: mov rax, r11
    rax = v7699;

    // 0x14102f9dd: add r8, rdi
    r8 = v7550;

    // 0x14102fa3a: mov rax, qword ptr [rbp - 0x80]
    rax = v6383;

    // 0x14102fa3e: mov r8, rax
    r8 = v7935;

    // 0x14102fa41: xor r8, rsi
    r8 = v7933;

    // 0x14102fa48: mov rcx, r8
    rcx = v7946;

    // 0x14102fa4f: mov rdx, r8
    rdx = v7946;

    // 0x14102fa63: mov r11, rax
    r11 = v7935;

    // 0x14102fa66: xor r11, r10
    r11 = v7975;

    // 0x14102fa6d: mov rcx, r11
    rcx = v7986;

    // 0x14102fa74: mov rbx, r11
    rbx = v7986;

    // 0x14102faa6: mov r10, rax
    r10 = v7935;

    // 0x14102faa9: xor r10, rsi
    r10 = v8054;

    // 0x14102fab0: mov rcx, r10
    rcx = v8065;

    // 0x14102fab7: mov r11, r10
    r11 = v8065;

    // 0x14102fae2: mov r11, rax
    r11 = v7935;

    // 0x14102fae5: xor r11, rsi
    r11 = v8121;

    // 0x14102faec: mov rcx, r11
    rcx = v8132;

    // 0x14102faf3: mov rbx, r11
    rbx = v8132;

    // 0x14102fb27: mov r11, rax
    r11 = v7935;

    // 0x14102fb2a: xor r11, r10
    r11 = v8204;

    // 0x14102fb31: mov rcx, r11
    rcx = v8215;

    // 0x14102fb38: mov rbx, r11
    rbx = v8215;

    // 0x14102fb68: mov rax, qword ptr [rbp - 0x68]
    rax = v7021;

    // 0x14102fb6c: mov rbx, rax
    rbx = v8283;

    // 0x14102fb6f: xor rbx, r10
    rbx = v8281;

    // 0x14102fb76: mov rcx, rbx
    rcx = v8294;

    // 0x14102fb7d: mov r11, rbx
    r11 = v8294;

    // 0x14102fb9e: mov r8, rax
    r8 = v8283;

    // 0x14102fba1: mov rdi, rax
    rdi = v8283;

    // 0x14102fba4: xor r8, rsi
    r8 = v8345;

    // 0x14102fbab: mov rcx, r8
    rcx = v8358;

    // 0x14102fbb2: mov r10, r8
    r10 = v8358;

    // 0x14102fbc3: mov r15, qword ptr [rbp - 0x58]
    r15 = v6059;

    // 0x14102fbca: mov rax, qword ptr [rbp - 0x18]
    rax = v6103;

    // 0x14102fbde: sub r8, rdx
    r8 = v8422;

    // 0x14102fbe1: imul r8, rcx
    r8 = v8424;

    // 0x14102fc03: mov rbx, rdi
    rbx = v8349;

    // 0x14102fc06: xor rbx, r10
    rbx = v8456;

    // 0x14102fc0d: mov rcx, rbx
    rcx = v8467;

    // 0x14102fc14: mov r14, rbx
    r14 = v8467;

    // 0x14102fc49: mov r10, rdi
    r10 = v8349;

    // 0x14102fc4c: xor r10, rsi
    r10 = v8536;

    // 0x14102fc53: mov rcx, r10
    rcx = v8547;

    // 0x14102fc5a: mov r14, r10
    r14 = v8547;

    // 0x14102fc8e: mov rbx, rcx
    rbx = v8621;

    // 0x14102fc9f: mov rsi, rdi
    rsi = v8349;

    // 0x14102fca2: xor rsi, rax
    rsi = v8641;

    // 0x14102fca9: mov rcx, rsi
    rcx = v8652;

    // 0x14102fcb0: mov rdi, rsi
    rdi = v8652;

    // 0x14102fccb: add r8, rdx
    r8 = v8432;

    // 0x14102fcce: mov rax, rdi
    rax = v8692;

    // 0x14102fceb: mov r9, qword ptr [rbp - 0x70]
    r9 = v6506;

    // 0x14102fcef: mov rsi, r9
    rsi = v8740;

    // 0x14102fcf2: xor rsi, rax
    rsi = t126;

    // 0x14102fcf5: imul rsi, rax
    rsi = t127;

    // 0x14102fcf9: mov rcx, rsi
    rcx = v8751;

    // 0x14102fcfc: shr rcx, 0x3c
    rcx = t128;

    // 0x14102fd00: mov rdx, rsi
    rdx = v8751;

    // 0x14102fd03: shr rdx, 0x20
    rdx = t129;

    // 0x14102fd07: shr rdx, cl
    rdx = t130;

    // 0x14102fd0e: add r10, r8
    r10 = v8710;

    // 0x14102fd11: xor rdx, rsi
    rdx = t131;

    // 0x14102fd14: imul rdx, rax
    rdx = t132;

    // 0x14102fd22: mov rsi, r9
    rsi = v8740;

    // 0x14102fd25: mov rdi, r9
    rdi = v8740;

    // 0x14102fd28: xor rsi, rax
    rsi = t133;

    // 0x14102fd2b: imul rsi, rax
    rsi = t134;

    // 0x14102fd2f: mov rcx, rsi
    rcx = v8816;

    // 0x14102fd32: shr rcx, 0x3c
    rcx = t135;

    // 0x14102fd36: mov r8, rsi
    r8 = v8816;

    // 0x14102fd39: shr r8, 0x20
    r8 = t136;

    // 0x14102fd3d: shr r8, cl
    r8 = t137;

    // 0x14102fd40: xor r8, rsi
    r8 = t138;

    // 0x14102fd43: imul r8, rax
    r8 = t139;

    // 0x14102fd4a: mov r9, qword ptr [rbp - 0x78]
    r9 = v6235;

    // 0x14102fd6c: mov rbx, rcx
    rbx = v8890;

    // 0x14102fd6f: xor r8, rdx
    r8 = t140;

    // 0x14102fd7f: sete r15b
    r15 = t141;

    // 0x14102fd91: mov rsi, rdi
    rsi = v8807;

    // 0x14102fd94: xor rsi, rax
    rsi = t142;

    // 0x14102fd97: imul rsi, rax
    rsi = t143;

    // 0x14102fd9b: mov rcx, rsi
    rcx = v8930;

    // 0x14102fd9e: shr rcx, 0x3c
    rcx = t144;

    // 0x14102fda2: mov r8, rsi
    r8 = v8930;

    // 0x14102fda5: shr r8, 0x20
    r8 = t145;

    // 0x14102fda9: shr r8, cl
    r8 = t146;

    // 0x14102fdac: xor r8, rsi
    r8 = t147;

    // 0x14102fdaf: imul r8, rax
    r8 = t148;

    // 0x14102fdb3: xor r8, rdx
    r8 = t149;

    // 0x14102fdc3: sete r13b
    r13 = t150;

    // 0x14102fdd5: mov rsi, rdi
    rsi = v8807;

    // 0x14102fdd8: mov r11, rdi
    r11 = v8807;

    // 0x14102fddb: xor rsi, rax
    rsi = t151;

    // 0x14102fdde: imul rsi, rax
    rsi = t152;

    // 0x14102fde2: mov rcx, rsi
    rcx = v9006;

    // 0x14102fde5: shr rcx, 0x3c
    rcx = t153;

    // 0x14102fde9: mov r8, rsi
    r8 = v9006;

    // 0x14102fdec: shr r8, 0x20
    r8 = t154;

    // 0x14102fdf0: shr r8, cl
    r8 = t155;

    // 0x14102fdfd: mov rdi, qword ptr [rbp - 0x10]
    rdi = v7341;

    // 0x14102fe05: xor r8, rsi
    r8 = t156;

    // 0x14102fe08: imul r8, rax
    r8 = t157;

    // 0x14102fe0c: xor r8, rdx
    r8 = t158;

    // 0x14102fe1c: sete r8b
    r8 = t159;

    // 0x14102fe2e: mov rdi, r11
    rdi = v8997;

    // 0x14102fe31: xor rdi, rsi
    rdi = t160;

    // 0x14102fe34: imul rdi, rsi
    rdi = t161;

    // 0x14102fe38: mov rcx, rdi
    rcx = v9103;

    // 0x14102fe3b: shr rcx, 0x3c
    rcx = t162;

    // 0x14102fe3f: mov rax, rdi
    rax = v9103;

    // 0x14102fe42: shr rax, 0x20
    rax = t163;

    // 0x14102fe46: shr rax, cl
    rax = t164;

    // 0x14102fe49: xor rax, rdi
    rax = t165;

    // 0x14102fe4c: imul rax, rsi
    rax = t166;

    // 0x14102fe50: xor rax, rdx
    rax = t167;

    // 0x14102fe53: sub rax, r10
    rax = t168;

    // 0x14102fe56: sub rax, rbx
    rax = v9150;

    // 0x14102fe80: mov rsi, rdx
    rsi = v9181;

    // 0x14102fe83: xor rsi, rdi
    rsi = v9185;

    // 0x14102fe8a: mov rcx, rsi
    rcx = v9196;

    // 0x14102fe91: mov r14, rsi
    r14 = v9196;

    // 0x14102fea5: add r11, rax
    r11 = t169;

    // 0x14102feb9: mov rsi, rdx
    rsi = v9181;

    // 0x14102febc: xor rsi, rdi
    rsi = v9246;

    // 0x14102fec3: mov rcx, rsi
    rcx = v9257;

    // 0x14102feca: mov rax, rsi
    rax = v9257;

    // 0x14102fedb: mov ecx, r13d
    rcx = t170;

    // 0x14102fede: and cl, r15b
    rcx = t171;

    // 0x14102fee1: and cl, r8b
    rcx = t172;

    // 0x14102fee4: movzx ecx, cl
    rcx = t173;

    // 0x14102fef2: mov rcx, qword ptr [rbp - 0x58]
    rcx = v6059;

    // 0x14102fefd: add rsi, r10
    rsi = v8784;

    // 0x14102ff36: mov r9, rdx
    r9 = v9181;

    // 0x14102ff39: xor r9, r14
    r9 = v9407;

    // 0x14102ff40: mov rcx, r9
    rcx = v9418;

    // 0x14102ff47: mov rdi, r9
    rdi = v9418;

    // 0x14102ff5b: mov r13, qword ptr [rbp - 0x20]
    r13 = v7410;

    // 0x14102ff89: mov r9, rdx
    r9 = v9181;

    // 0x14102ff8c: xor r9, rdi
    r9 = v9502;

    // 0x14102ff93: mov rcx, r9
    rcx = v9513;

    // 0x14102ff9a: mov r14, r9
    r14 = v9513;

    // 0x14102ffcb: xor rdx, r9
    rdx = v9576;

    // 0x14102ffd2: mov rcx, rdx
    rcx = v9585;

    // 0x14102ffd9: mov r14, rdx
    r14 = v9585;

    // 0x14102ffea: mov rcx, qword ptr [rbp - 0x38]
    rcx = v7658;

    // 0x14102fff1: mov r13, qword ptr [rbp - 0x90]
    r13 = v7915;

    // 0x14102fff8: mov r15, qword ptr [rbp - 0x40]
    r15 = v7673;

    // 0x141030011: mov rax, r14
    rax = v9646;

    // 0x141030017: sub rax, qword ptr [rbp - 0xb8]
    rax = v9666;

    // 0x14103001e: sub rax, r11
    rax = v9674;

    // 0x141030021: sub rax, r8
    rax = v9682;

    // 0x141030038: add rsi, r8
    rsi = v9708;

    // 0x14103005a: mov r8, rax
    r8 = v9752;

    // 0x14103005d: add rdi, rdx
    rdi = v9726;

    // 0x141030060: mov rsi, rdi
    rsi = v9765;

    // 0x141030067: mov rdi, qword ptr [rbp - 0x88]
    rdi = v6519;

    // 0x14103006e: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v6480;

    // 0x141030075: sub rdx, rdi
    rdx = v9788;

    // 0x141030078: mov r10, qword ptr [rbp - 0xc8]
    r10 = v8877;

    // 0x14103007f: mov rax, r10
    rax = v9798;

    // 0x141030082: or rax, qword ptr [rbp - 0x28]
    rax = v8404;

    // 0x141030086: mov r13, qword ptr [rbp - 0x60]
    r13 = v9318;

    // 0x14103008a: or rax, r13
    rax = v9802;

    // 0x14103008d: mov r9, qword ptr [rbp - 0x18]
    r9 = v8621;

    // 0x141030091: or rax, r9
    rax = v9811;

    // 0x141030094: imul rax, rdx
    rax = v9790;

    // 0x141030098: sub rcx, rdi
    rcx = v9618;

    // 0x14103009b: sub rcx, rax
    rcx = t174;

    // 0x14103009e: sub rdx, rax
    rdx = t175;

    // 0x1410300a1: add rax, rdi
    rax = v9827;

    // 0x1410300a4: mov r11, qword ptr [rbp - 0x10]
    r11 = v9369;

    // 0x1410300ac: add rax, rcx
    rax = v9855;

    // 0x1410300af: sub rdx, rcx
    rdx = v9847;

    // 0x1410300b6: mov rbx, r8
    rbx = v9763;

    // 0x1410300bd: add rdx, rax
    rdx = v9869;

    // 0x1410300c9: mov dl, byte ptr [rbp - 6]
    rdx = t176;

    // 0x1410300cc: or dl, byte ptr [rbp - 8]
    rdx = t176;

    // 0x1410300d2: mov al, byte ptr [rbp - 7]
    rax = t177;

    // 0x1410300d5: or al, cl
    rax = t177;

    // 0x1410300d7: or dl, al
    rdx = t176;

    // 0x1410300d9: mov rsi, qword ptr [rbp - 0x58]
    rsi = v6059;

    // 0x1410300eb: mov rcx, qword ptr [rbp - 0x50]
    rcx = v6493;

    // 0x1410300ef: mov rdx, qword ptr [rbp - 0x68]
    rdx = v7021;

    // 0x1410300f3: sub rcx, rdx
    rcx = v9988;

    // 0x1410300f6: or rbx, r11
    rbx = v9863;

    // 0x1410300f9: mov r15, r10
    r15 = v9798;

    // 0x1410300fc: mov r9, r10
    r9 = v9798;

    // 0x1410300ff: mov r10, r13
    r10 = v9809;

    // 0x141030102: or r15, r13
    r15 = v9809;

    // 0x141030105: or r15, rbx
    r15 = v10000;

    // 0x141030114: mov r14, r13
    r14 = v10049;

    // 0x141030117: or r14, r15
    r14 = v10020;

    // 0x14103011a: mov rax, rcx
    rax = v9992;

    // 0x141030121: add rax, rdx
    rax = v9990;

    // 0x141030129: mov rax, qword ptr [rbp - 0x70]
    rax = v6506;

    // 0x14103012d: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v7149;

    // 0x141030134: sub rax, rcx
    rax = v10085;

    // 0x14103013b: add rax, rcx
    rax = v10087;

    // 0x141030150: mov r15, rsi
    r15 = v9959;

    // 0x141030160: xor rsi, qword ptr [rbp - 0xa0]
    rsi = t178;

    // 0x141030171: imul rdx, rsi
    rdx = t179;

    // 0x141030175: mov r11, rdi
    r11 = v9786;

    // 0x141030178: mov rax, qword ptr [rbp - 0xe0]
    rax = v6957;

    // 0x14103017f: sub rax, rdi
    rax = v10156;

    // 0x141030182: mov rcx, qword ptr [rbp - 0x28]
    rcx = v8404;

    // 0x141030186: or rcx, qword ptr [rbp - 0x18]
    rcx = v10166;

    // 0x141030192: sub rdx, rdi
    rdx = v10150;

    // 0x141030195: sub rdx, rax
    rdx = v10190;

    // 0x14103019c: add rdx, rax
    rdx = v10186;

    // 0x1410301ad: sub rax, rdx
    rax = v10220;

    // 0x1410301bb: add rsi, rdx
    rsi = v10242;

    // 0x1410301be: sub rax, rdx
    rax = v10224;

    // 0x1410301c5: add rax, rsi
    rax = v10246;

    // 0x1410301d6: mov rsi, qword ptr [rbp - 0x100]
    rsi = v6532;

    // 0x1410301dd: sub rsi, rdi
    rsi = v10285;

    // 0x1410301e5: mov rcx, qword ptr [rbp - 0x108]
    rcx = v6545;

    // 0x1410301ec: sbb rcx, r10
    rcx = v10297;

    // 0x1410301f7: mov al, byte ptr [rbp - 3]
    rax = t180;

    // 0x1410301fa: and al, byte ptr [rbp - 4]
    rax = t181;

    // 0x1410301fd: and al, byte ptr [rbp - 5]
    rax = t182;

    // 0x141030200: movzx edx, al
    rdx = t183;

    // 0x141030203: mov rbx, qword ptr [rbp - 0x78]
    rbx = v6235;

    // 0x141030209: mov rax, qword ptr [rbp - 0x30]
    rax = v6254;

    // 0x141030227: or r13, rbx
    r13 = v10397;

    // 0x14103022e: mov rax, r13
    rax = v10404;

    // 0x141030234: add rdx, rcx
    rdx = v10411;

    // 0x141030237: add rax, rdi
    rax = v10283;

    // 0x141030254: mov rbx, qword ptr [rbp - 0x80]
    rbx = v6383;

    // 0x141030258: sub rdx, rbx
    rdx = v10468;

    // 0x14103025b: mov r13, qword ptr [rbp - 0x28]
    r13 = v10168;

    // 0x141030271: sub rax, rdx
    rax = v10490;

    // 0x141030274: mov r11, r9
    r11 = v10009;

    // 0x14103027b: add rax, rdx
    rax = v10484;

    // 0x141030285: mov rsi, rax
    rsi = v10518;

    // 0x141030288: mov rdi, qword ptr [rbp - 0x60]
    rdi = v9318;

    // 0x141030290: mov r10, rax
    r10 = v10518;

    // 0x141030293: sub r10, rbx
    r10 = v10534;

    // 0x141030296: sub r10, rsi
    r10 = v10536;

    // 0x141030299: add r10, qword ptr [rbp - 0x90]
    r10 = v7915;

    // 0x1410302a0: add rdx, rsi
    rdx = v10530;

    // 0x1410302a3: sub rax, rsi
    rax = v10518;

    // 0x1410302ab: add rdx, r10
    rdx = v10576;

    // 0x1410302ae: sub rax, r10
    rax = v10568;

    // 0x1410302b1: mov r10, qword ptr [rbp - 0x38]
    r10 = v9763;

    // 0x1410302b9: add rax, rdx
    rax = v10580;

    // 0x1410302c4: mov rax, qword ptr [rbp - 0x130]
    rax = v6558;

    // 0x1410302cb: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v7085;

    // 0x1410302d2: sub rax, rcx
    rax = v10621;

    // 0x1410302d9: add rax, rcx
    rax = v10623;

    // 0x1410302f1: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v6571;

    // 0x1410302f8: sub rsi, rax
    rsi = t184;

    // 0x141030305: add rdx, rsi
    rdx = t185;

    // 0x141030308: or r8, qword ptr [rbp - 0x98]
    r8 = v6164;

    // 0x14103030f: or r8, rdi
    r8 = v10685;

    // 0x141030312: or r8, qword ptr [rbp - 0x48]
    r8 = v10692;

    // 0x141030316: imul r8, rdx
    r8 = v10677;

    // 0x141030327: add rdx, r8
    rdx = t186;

    // 0x141030332: mov rax, qword ptr [rbp - 0x138]
    rax = v6584;

    // 0x141030339: mov rcx, qword ptr [rbp - 0x118]
    rcx = v6829;

    // 0x141030340: sub rax, rcx
    rax = v10739;

    // 0x141030347: add rax, rcx
    rax = v10741;

    // 0x14103036a: add rcx, rax
    rcx = v10780;

    // 0x14103037d: mov rdx, qword ptr [rbp - 0x128]
    rdx = v6765;

    // 0x141030384: sub rdx, rbx
    rdx = v10805;

    // 0x14103038b: mov rcx, qword ptr [rbp - 0x148]
    rcx = v6610;

    // 0x141030392: sub rcx, rbx
    rcx = v10819;

    // 0x141030395: sub rcx, rdx
    rcx = v10821;

    // 0x14103039d: add rcx, rdx
    rcx = v10815;

    // 0x1410303a0: add rcx, rbx
    rcx = v10472;

    // 0x1410303ab: mov rax, qword ptr [rbp - 0xb0]
    rax = v6623;

    // 0x1410303b2: mov rcx, qword ptr [rbp - 0x120]
    rcx = v6893;

    // 0x1410303b9: sub rax, rcx
    rax = v10868;

    // 0x1410303c0: add rax, rcx
    rax = v10870;

    // 0x1410303cb: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v6467;

    // 0x1410303d2: mov rax, rdx
    rax = v10903;

    // 0x1410303d5: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v7289;

    // 0x1410303dc: sub rax, rsi
    rax = v10905;

    // 0x1410303f7: add rsi, rcx
    rsi = v10935;

    // 0x1410303fa: sub rax, rcx
    rax = v10927;

    // 0x14103040e: add rcx, rsi
    rcx = v10939;

    // 0x141030451: mov r8, qword ptr [rbp - 0x110]
    r8 = v6340;

    // 0x141030468: add rcx, rax
    rcx = v11044;

    // 0x14103047d: imul rax, r13
    rax = v11071;

    // 0x141030492: imul r9, r13
    r9 = v11079;

    // 0x1410304a8: sub r9, rdx
    r9 = v11087;

    // 0x1410304bc: sub r9, rsi
    r9 = v11099;

    // 0x1410304d1: sub r9, rdi
    r9 = v11121;

    // 0x1410304de: add rax, rdx
    rax = v11163;

    // 0x1410304e1: add rax, rsi
    rax = v11171;

    // 0x1410304e4: add rax, rdi
    rax = v11179;

    // 0x1410304e7: add rax, r9
    rax = v11187;

    // 0x141030502: pop rbp
    rbp = v6030;

    // 0x14038d643: mov rax, qword ptr [r12 + 0x1a0]
    rax = v10999;

    // 0x14038d64b: mov rbx, qword ptr [r12 + 0x1a8]
    rbx = v11052;

    // 0x14038d65a: mov rsp, r12
    rsp = v6020;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    zmm0 = t187;
    zmm0 = t188;
    zmm0 = t189;
    zmm0 = t190;
    zmm0 = t191;

    // 0x14038d691: mov r12, rsp
    r12 = v12036;

    // 0x1426889c9: mov rbp, rsp
    rbp = v12128;

    // 0x1426889d3: mov rax, qword ptr [r12]
    rax = v12068;

    // 0x1426889db: mov rax, qword ptr [r12 + 8]
    rax = v9902;

    // 0x1426889fb: mov r15, qword ptr [r12 + 0x1a0]
    r15 = v12089;

    // 0x142688a95: mov rcx, qword ptr [r12 + 0x100]
    rcx = v10720;

    // 0x142688ae6: mov rdi, rcx
    rdi = v12406;

    // 0x142688ae9: mov r10, rcx
    r10 = v12406;

    // 0x142688aec: xor rdi, rsi
    rdi = v12408;

    // 0x142688af3: mov rcx, rdi
    rcx = v12421;

    // 0x142688afa: mov rbx, rdi
    rbx = v12421;

    // 0x142688b0e: mov r9, r10
    r9 = v12412;

    // 0x142688b11: mov r14, r10
    r14 = v12412;

    // 0x142688b14: xor r9, r8
    r9 = v12450;

    // 0x142688b1b: mov rcx, r9
    rcx = v12463;

    // 0x142688b22: mov r10, r9
    r10 = v12463;

    // 0x142688b5b: mov r8, r14
    r8 = v12454;

    // 0x142688b5e: xor r8, rsi
    r8 = v12530;

    // 0x142688b65: mov rcx, r8
    rcx = v12552;

    // 0x142688b6c: mov r9, r8
    r9 = v12552;

    // 0x142688baa: mov r8, r14
    r8 = v12454;

    // 0x142688bad: xor r8, rdi
    r8 = v12643;

    // 0x142688bb4: mov rcx, r8
    rcx = v12654;

    // 0x142688bbb: mov r9, r8
    r9 = v12654;

    // 0x142688c64: add r13, rax
    r13 = v12619;

    // 0x142688c6b: add r9, rax
    r9 = v12619;

    // 0x142688c72: add rbx, rax
    rbx = v12619;

    // 0x142688c79: add rsi, rax
    rsi = v12619;

    // 0x142688c84: add r14, rax
    r14 = v12619;

    // 0x142688cb6: mov r8, qword ptr [rbp - 0x28]
    r8 = v12328;

    // 0x142688cba: mov rax, r8
    rax = v12968;

    // 0x142688cbd: xor rax, r11
    rax = v12966;

    // 0x142688cc4: mov rcx, rax
    rcx = v12979;

    // 0x142688ccb: mov r15, rax
    r15 = v12979;

    // 0x142688ce2: mov r10, r8
    r10 = v12968;

    // 0x142688ce5: xor r10, rsi
    r10 = v13015;

    // 0x142688cec: mov rcx, r10
    rcx = v13026;

    // 0x142688cf3: mov rdx, r10
    rdx = v13026;

    // 0x142688d12: mov rsi, r8
    rsi = v12968;

    // 0x142688d15: xor rsi, rax
    rsi = v13070;

    // 0x142688d1c: mov rcx, rsi
    rcx = v13081;

    // 0x142688d23: mov r10, rsi
    r10 = v13081;

    // 0x142688d4e: mov rax, r8
    rax = v12968;

    // 0x142688d51: xor rax, r11
    rax = v13137;

    // 0x142688d58: mov rcx, rax
    rcx = v13148;

    // 0x142688d5f: mov r10, rax
    r10 = v13148;

    // 0x142688d80: mov rax, qword ptr [rbp - 0x18]
    rax = v12224;

    // 0x142688d90: mov rsi, qword ptr [rbp - 0x10]
    rsi = v12897;

    // 0x142688dca: mov rax, r8
    rax = v12968;

    // 0x142688dcd: xor rax, rdi
    rax = v13283;

    // 0x142688dd4: mov rcx, rax
    rcx = v13294;

    // 0x142688ddb: mov r11, rax
    r11 = v13294;

    // 0x142688dec: mov rcx, qword ptr [rbp - 0x20]
    rcx = v12367;

    // 0x142688e0c: mov rax, qword ptr [rbp - 0x60]
    rax = v12380;

    // 0x142688e30: mov r15, qword ptr [rbp - 0x70]
    r15 = v12191;

    // 0x142688e4a: mov rcx, qword ptr [rbx + r8]
    rcx = v13366;

    // 0x142688e62: mov r13, qword ptr [rbp - 0x50]
    r13 = v12311;

    // 0x142688e66: mov rdi, r13
    rdi = v13455;

    // 0x142688e69: xor rdi, rdx
    rdi = v13453;

    // 0x142688e70: mov rcx, rdi
    rcx = v13466;

    // 0x142688e77: mov rsi, rdi
    rsi = v13466;

    // 0x142688e7e: shr rsi, cl
    rsi = v13481;

    // 0x142688e81: mov rcx, r8
    rcx = v13323;

    // 0x142688e84: mov r8, qword ptr [rbp - 0x10]
    r8 = v13220;

    // 0x142688e88: mov r8, qword ptr [r8 + rcx]
    r8 = v13366;

    // 0x142688ea5: mov r8, r13
    r8 = v13455;

    // 0x142688ea8: xor r8, rdi
    r8 = v13534;

    // 0x142688eaf: mov rcx, r8
    rcx = v13545;

    // 0x142688eb6: mov rdx, r8
    rdx = v13545;

    // 0x142688ed4: mov r9, r13
    r9 = v13455;

    // 0x142688ed7: xor r9, r8
    r9 = v13592;

    // 0x142688ede: mov rcx, r9
    rcx = v13603;

    // 0x142688ee5: mov rdi, r9
    rdi = v13603;

    // 0x142688efc: mov r11, rcx
    r11 = v13634;

    // 0x142688f1a: mov r8, r13
    r8 = v13455;

    // 0x142688f1d: xor r8, rsi
    r8 = v13672;

    // 0x142688f24: mov rcx, r8
    rcx = v13683;

    // 0x142688f2b: mov r9, r8
    r9 = v13683;

    // 0x142688f72: sub rsi, r10
    rsi = v13775;

    // 0x142688f84: imul rsi, rdi
    rsi = v13785;

    // 0x142688f94: mov rbx, rdi
    rbx = v13831;

    // 0x142688fa1: mov r9, r13
    r9 = v13455;

    // 0x142688fa4: xor r9, rdi
    r9 = v13835;

    // 0x142688fab: mov rcx, r9
    rcx = v13846;

    // 0x142688fb2: mov r11, r9
    r11 = v13846;

    // 0x142688fcc: add rsi, r10
    rsi = v13806;

    // 0x142688fe9: mov r10, qword ptr [rbp - 0x10]
    r10 = v13499;

    // 0x142688fed: mov r9, r10
    r9 = v13939;

    // 0x142688ff0: xor r9, rdx
    r9 = v13937;

    // 0x142688ff7: mov rcx, r9
    rcx = v13950;

    // 0x142688ffe: mov rdi, r9
    rdi = v13950;

    // 0x14268900c: add rax, rsi
    rax = v13911;

    // 0x142689020: mov r9, r10
    r9 = v13939;

    // 0x142689023: xor r9, rsi
    r9 = v14002;

    // 0x14268902a: mov rcx, r9
    rcx = v14013;

    // 0x142689031: mov rdx, r9
    rdx = v14013;

    // 0x14268904f: mov r9, r10
    r9 = v13939;

    // 0x142689052: mov r11, r10
    r11 = v13939;

    // 0x142689055: xor r9, rsi
    r9 = v14060;

    // 0x14268905c: mov rcx, r9
    rcx = v14073;

    // 0x142689063: mov r10, r9
    r10 = v14073;

    // 0x14268906a: shr r10, cl
    r10 = v14088;

    // 0x14268909d: mov r12, r15
    r12 = v13407;

    // 0x1426890a0: mov r15, qword ptr [rbp - 0x18]
    r15 = v12224;

    // 0x1426890a7: mov r9, rax
    r9 = v13983;

    // 0x1426890ca: mov rsi, r11
    rsi = v14064;

    // 0x1426890cd: mov r14, r11
    r14 = v14064;

    // 0x1426890d0: xor rsi, rdx
    rsi = v14200;

    // 0x1426890d7: mov rcx, rsi
    rcx = v14213;

    // 0x1426890de: mov r11, rsi
    r11 = v14213;

    // 0x1426890e5: shr r11, cl
    r11 = v14228;

    // 0x142689111: mov r11, r14
    r11 = v14204;

    // 0x142689114: xor r11, rsi
    r11 = v14286;

    // 0x14268911b: mov rcx, r11
    rcx = v14297;

    // 0x142689122: mov r14, r11
    r14 = v14297;

    // 0x14268913f: sub r14, r9
    r14 = v14353;

    // 0x142689159: mov rdx, qword ptr [rbp - 0x98]
    rdx = v12454;

    // 0x142689160: xor rdx, rsi
    rdx = v14379;

    // 0x142689167: mov rcx, rdx
    rcx = v14390;

    // 0x14268916e: mov r10, rdx
    r10 = v14390;

    // 0x142689178: mov r13, qword ptr [rbp - 0x30]
    r13 = v12720;

    // 0x142689194: sub r10, r9
    r10 = v14450;

    // 0x142689197: sub r10, rdi
    r10 = v14458;

    // 0x1426891ab: add rax, r9
    rax = v14484;

    // 0x1426891ae: add rax, rdi
    rax = v14492;

    // 0x1426891c2: add rsi, rcx
    rsi = v14510;

    // 0x1426891e3: mov rax, qword ptr [rbp - 0x28]
    rax = v12328;

    // 0x1426891f1: mov rdi, qword ptr [rbp - 0x20]
    rdi = v13383;

    // 0x1426891f5: or rdi, rax
    rdi = v14564;

    // 0x1426891f8: mov r15, rdi
    r15 = v14584;

    // 0x14268921b: add rax, rcx
    rax = v14599;

    // 0x14268922b: mov rdx, qword ptr [rbp - 0x38]
    rdx = v12341;

    // 0x14268922f: xor r9, rdx
    r9 = t192;

    // 0x142689232: mov r12, qword ptr [rbp - 0x50]
    r12 = v12311;

    // 0x142689236: add r12, rax
    r12 = v14609;

    // 0x142689239: add rcx, rax
    rcx = v14619;

    // 0x14268923c: mov r11, rax
    r11 = v14609;

    // 0x14268923f: add rax, r9
    rax = v14628;

    // 0x142689242: mov r14, qword ptr [rbp - 0xc8]
    r14 = v12163;

    // 0x142689249: sub r9, r14
    r9 = t193;

    // 0x142689254: add r9, r14
    r9 = v14663;

    // 0x142689273: add r10, r14
    r10 = v14698;

    // 0x142689276: mov r14, qword ptr [rbp - 0x80]
    r14 = v13793;

    // 0x14268927a: or r14, qword ptr [rbp - 0x48]
    r14 = v14716;

    // 0x14268927e: mov r15, r12
    r15 = v14637;

    // 0x142689285: sub r11, r15
    r11 = v14653;

    // 0x142689292: add r14, r11
    r14 = v14739;

    // 0x142689295: mov r12, qword ptr [rbp - 0x78]
    r12 = v14174;

    // 0x14268929d: sub rcx, r15
    rcx = v14645;

    // 0x1426892a0: sub rcx, r14
    rcx = v14755;

    // 0x1426892b0: mov rcx, r15
    rcx = v14727;

    // 0x1426892b3: sub rax, r15
    rax = v14655;

    // 0x1426892b6: add rcx, r10
    rcx = v14708;

    // 0x1426892b9: sub rax, r14
    rax = v14783;

    // 0x1426892bc: add rcx, r14
    rcx = v14751;

    // 0x1426892c3: sub rax, r11
    rax = v14799;

    // 0x1426892c6: add rcx, r11
    rcx = v14815;

    // 0x1426892cd: add rcx, rax
    rcx = v14835;

    // 0x1426892d7: mov r14, qword ptr [rbp - 0xc0]
    r14 = v12393;

    // 0x1426892de: sub rdx, r14
    rdx = v14626;

    // 0x1426892ec: mov dl, byte ptr [rbp - 2]
    rdx = t194;

    // 0x1426892f8: mov r15, qword ptr [rbp - 0xb8]
    r15 = v12045;

    // 0x14268931b: mov rsi, qword ptr [rbp - 0x28]
    rsi = v14564;

    // 0x14268932d: add r10, r9
    r10 = v14940;

    // 0x142689342: sub r9, r10
    r9 = v14936;

    // 0x14268936e: mov rdx, qword ptr [rbp - 0x30]
    rdx = v14421;

    // 0x142689372: or rcx, rdx
    rcx = v15011;

    // 0x142689375: or rcx, rbx
    rcx = v14328;

    // 0x14268937d: add rcx, r14
    rcx = v14854;

    // 0x14268939a: or rcx, rdx
    rcx = v15080;

    // 0x14268939d: mov r11, rdx
    r11 = v15011;

    // 0x1426893a0: or rcx, rbx
    rcx = v15087;

    // 0x1426893ad: imul rdi, rcx
    rdi = v15103;

    // 0x1426893d7: mov rdi, qword ptr [rbp - 0x10]
    rdi = v13499;

    // 0x1426893e2: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v13438;

    // 0x1426893f9: mov rdi, qword ptr [rbp - 0x60]
    rdi = v12380;

    // 0x1426893fd: sub rcx, rdi
    rcx = v15138;

    // 0x142689400: add rcx, r8
    rcx = v15178;

    // 0x142689407: add rcx, rdi
    rcx = v15185;

    // 0x14268941f: add rcx, qword ptr [rbp - 0x68]
    rcx = v12150;

    // 0x142689423: add rcx, r10
    rcx = v15232;

    // 0x142689433: add rdi, r9
    rdi = v15250;

    // 0x142689447: add rcx, rax
    rcx = v15277;

    // 0x14268944e: sub rax, rcx
    rax = v15007;

    // 0x14268945b: add rdx, rax
    rdx = v15299;

    // 0x142689462: mov rax, r13
    rax = v15001;

    // 0x142689465: add rax, qword ptr [rbp - 0x58]
    rax = v12178;

    // 0x142689469: add rax, rcx
    rax = v15315;

    // 0x14268946c: add rax, rdx
    rax = v15323;

    // 0x142689473: mov rcx, rax
    rcx = v15339;

    // 0x142689483: mov r12, r15
    r12 = v14895;

    // 0x14268948d: pop rbp
    rbp = v11229;

    // 0x14046e2ca: mov rsp, r12
    rsp = v15359;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v14688;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v2050;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x0;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = 0x0;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v14839;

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
    rax = 0x0;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = 0x0;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v15031;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = 0x0;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v15119;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = 0x0;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v15207;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v2049;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14046e2da: ret
    rsp = 0x7fff001ff240;

    // 0x14049683b: call 0x14038d063
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x49;
    *(uint8_t*)0x7fff001fee39 = 0x68;
    *(uint64_t*)0x7fff001fee38 = 0x140496840;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t195;
    *(uint8_t*)0x7fff001fee4e = t196;
    *(uint8_t*)0x7fff001fee4d = t197;
    *(uint8_t*)0x7fff001fee4c = t198;
    *(uint8_t*)0x7fff001fee4b = t199;
    *(uint8_t*)0x7fff001fee4a = t200;
    *(uint8_t*)0x7fff001fee49 = t201;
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
    *(uint8_t*)0x7fff001fee77 = t202;
    *(uint8_t*)0x7fff001fee76 = t203;
    *(uint8_t*)0x7fff001fee75 = t204;
    *(uint8_t*)0x7fff001fee74 = t205;
    *(uint8_t*)0x7fff001fee73 = t206;
    *(uint8_t*)0x7fff001fee72 = t207;
    *(uint8_t*)0x7fff001fee71 = t208;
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
    *(uint8_t*)0x7fff001fee97 = t209;
    *(uint8_t*)0x7fff001fee96 = t210;
    *(uint8_t*)0x7fff001fee95 = t211;
    *(uint8_t*)0x7fff001fee94 = t212;
    *(uint8_t*)0x7fff001fee93 = t213;
    *(uint8_t*)0x7fff001fee92 = t214;
    *(uint8_t*)0x7fff001fee91 = t215;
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
    *(uint8_t*)0x7fff001feecf = t216;
    *(uint8_t*)0x7fff001feece = t217;
    *(uint8_t*)0x7fff001feecd = t218;
    *(uint8_t*)0x7fff001feecc = t219;
    *(uint8_t*)0x7fff001feecb = t220;
    *(uint8_t*)0x7fff001feeca = t221;
    *(uint8_t*)0x7fff001feec9 = t222;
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
    *(uint8_t*)0x7fff001fee27 = t223;
    *(uint8_t*)0x7fff001fee26 = t224;
    *(uint8_t*)0x7fff001fee25 = t225;
    *(uint8_t*)0x7fff001fee24 = t226;
    *(uint8_t*)0x7fff001fee23 = t227;
    *(uint8_t*)0x7fff001fee22 = t228;
    *(uint8_t*)0x7fff001fee21 = t229;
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
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t230;
    *(uint8_t*)0x7fff001fef2e = t231;
    *(uint8_t*)0x7fff001fef2d = t232;
    *(uint8_t*)0x7fff001fef2c = t233;
    *(uint8_t*)0x7fff001fef2b = t234;
    *(uint8_t*)0x7fff001fef2a = t235;
    *(uint8_t*)0x7fff001fef29 = t236;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t237;
    *(uint8_t*)0x7fff001fef3e = t238;
    *(uint8_t*)0x7fff001fef3d = t239;
    *(uint8_t*)0x7fff001fef3c = t240;
    *(uint8_t*)0x7fff001fef3b = t241;
    *(uint8_t*)0x7fff001fef3a = t242;
    *(uint8_t*)0x7fff001fef39 = t243;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t244;
    *(uint8_t*)0x7fff001fef46 = t245;
    *(uint8_t*)0x7fff001fef45 = t246;
    *(uint8_t*)0x7fff001fef44 = t247;
    *(uint8_t*)0x7fff001fef43 = t248;
    *(uint8_t*)0x7fff001fef42 = t249;
    *(uint8_t*)0x7fff001fef41 = t250;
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
    *(uint8_t*)0x7fff001fef67 = t251;
    *(uint8_t*)0x7fff001fef66 = t252;
    *(uint8_t*)0x7fff001fef65 = t253;
    *(uint8_t*)0x7fff001fef64 = t254;
    *(uint8_t*)0x7fff001fef63 = t255;
    *(uint8_t*)0x7fff001fef62 = t256;
    *(uint8_t*)0x7fff001fef61 = t257;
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
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t258;
    *(uint8_t*)0x7fff001fef96 = t259;
    *(uint8_t*)0x7fff001fef95 = t260;
    *(uint8_t*)0x7fff001fef94 = t261;
    *(uint8_t*)0x7fff001fef93 = t262;
    *(uint8_t*)0x7fff001fef92 = t263;
    *(uint8_t*)0x7fff001fef91 = t264;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t265;
    *(uint8_t*)0x7fff001fef9e = t266;
    *(uint8_t*)0x7fff001fef9d = t267;
    *(uint8_t*)0x7fff001fef9c = t268;
    *(uint8_t*)0x7fff001fef9b = t269;
    *(uint8_t*)0x7fff001fef9a = t270;
    *(uint8_t*)0x7fff001fef99 = t271;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t272;
    *(uint8_t*)0x7fff001fefb6 = t273;
    *(uint8_t*)0x7fff001fefb5 = t274;
    *(uint8_t*)0x7fff001fefb4 = t275;
    *(uint8_t*)0x7fff001fefb3 = t276;
    *(uint8_t*)0x7fff001fefb2 = t277;
    *(uint8_t*)0x7fff001fefb1 = t278;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x14049684a: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1427ad89e: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1427ad8ac: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x1427ad8c1: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x1426889c8: push rbp
    *(uint8_t*)0x7fff001fee37 = t251;
    *(uint8_t*)0x7fff001fee36 = t252;
    *(uint8_t*)0x7fff001fee35 = t253;
    *(uint8_t*)0x7fff001fee34 = t254;
    *(uint8_t*)0x7fff001fee33 = t255;
    *(uint8_t*)0x7fff001fee32 = t256;
    *(uint8_t*)0x7fff001fee31 = t257;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1426889d7: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v2805;

    // 0x1426889e0: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t279;
    *(uint8_t*)0x7fff001fed6e = t280;
    *(uint8_t*)0x7fff001fed6d = t281;
    *(uint8_t*)0x7fff001fed6c = t282;
    *(uint8_t*)0x7fff001fed6b = t283;
    *(uint8_t*)0x7fff001fed6a = t284;
    *(uint8_t*)0x7fff001fed69 = t285;
    *(uint64_t*)0x7fff001fed68 = v2818;

    // 0x1426889f7: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v2833;

    // 0x142688a0d: cmp r15, rax
    *(bytes<0>*)<sym> = 0x9ffb4d230652049d;

    // 0x142688a20: cmp r15, rax
    *(bytes<0>*)<sym> = 0x9ffb4d230652049e;

    // 0x142688a27: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v2879;

    // 0x142688a81: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t286;
    *(uint8_t*)0x7fff001fede6 = t287;
    *(uint8_t*)0x7fff001fede5 = t288;
    *(uint8_t*)0x7fff001fede4 = t289;
    *(uint8_t*)0x7fff001fede3 = t290;
    *(uint8_t*)0x7fff001fede2 = t291;
    *(uint8_t*)0x7fff001fede1 = t292;
    *(uint64_t*)0x7fff001fede0 = v2966;

    // 0x142688a91: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v2983;

    // 0x142688a9d: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t293;
    *(uint8_t*)0x7fff001fedfe = t294;
    *(uint8_t*)0x7fff001fedfd = t295;
    *(uint8_t*)0x7fff001fedfc = t296;
    *(uint8_t*)0x7fff001fedfb = t297;
    *(uint8_t*)0x7fff001fedfa = t298;
    *(uint8_t*)0x7fff001fedf9 = t299;
    *(uint64_t*)0x7fff001fedf8 = v2996;

    // 0x142688aa9: mov qword ptr [rbp - 0xd0], rcx
    *(uint64_t*)0x7fff001fed60 = v3009;

    // 0x142688ab8: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t300;
    *(uint8_t*)0x7fff001fee16 = t301;
    *(uint8_t*)0x7fff001fee15 = t302;
    *(uint8_t*)0x7fff001fee14 = t303;
    *(uint8_t*)0x7fff001fee13 = t304;
    *(uint8_t*)0x7fff001fee12 = t305;
    *(uint8_t*)0x7fff001fee11 = t306;
    *(uint64_t*)0x7fff001fee10 = v3022;

    // 0x142688ac4: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t307;
    *(uint8_t*)0x7fff001fedd6 = t308;
    *(uint8_t*)0x7fff001fedd5 = t309;
    *(uint8_t*)0x7fff001fedd4 = t310;
    *(uint8_t*)0x7fff001fedd3 = t311;
    *(uint8_t*)0x7fff001fedd2 = t312;
    *(uint8_t*)0x7fff001fedd1 = t313;
    *(uint64_t*)0x7fff001fedd0 = v3035;

    // 0x142688ad0: mov qword ptr [rbp - 0xc0], rcx
    *(uint64_t*)0x7fff001fed70 = v3048;

    // 0x142688b54: mov qword ptr [rbp - 0x98], r14
    *(uint64_t*)0x7fff001fed98 = v3109;

    // 0x142688b80: mov qword ptr [rbp - 0xa0], rbx
    *(uint64_t*)0x7fff001fed90 = v3154;

    // 0x142688bdb: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xaa8a4682895584f1;

    // 0x142688c48: mov qword ptr [rbp - 0x70], r15
    *(uint64_t*)0x7fff001fedc0 = v2846;

    // 0x142688c5c: mov qword ptr [rbp - 0x30], rdi
    *(uint64_t*)0x7fff001fee00 = v3375;

    // 0x142688c7c: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v3552;

    // 0x142688c94: mov qword ptr [rbp - 0xb8], r12
    *(uint64_t*)0x7fff001fed78 = v2673;

    // 0x142688d98: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v3875;

    // 0x142688da3: mov qword ptr [rbp - 0xa8], r15
    *(uint64_t*)0x7fff001fed88 = v3894;

    // 0x142688df0: mov qword ptr [r13 + r8], rcx
    *(uint8_t*)0x7fff001fed5f = t314;
    *(uint8_t*)0x7fff001fed5e = t315;
    *(uint8_t*)0x7fff001fed5d = t316;
    *(uint8_t*)0x7fff001fed5c = t317;
    *(uint8_t*)0x7fff001fed5b = t318;
    *(uint8_t*)0x7fff001fed5a = t319;
    *(uint8_t*)0x7fff001fed59 = t320;
    *(uint64_t*)0x7fff001fed58 = v3980;

    // 0x142688e09: cmp r11, rax
    *(bytes<0>*)<sym> = 0x70d3def644c718ce;

    // 0x142688e10: mov qword ptr [r9 + r8], rax
    *(uint8_t*)0x7fff001fed5f = t321;
    *(uint8_t*)0x7fff001fed5e = t322;
    *(uint8_t*)0x7fff001fed5d = t323;
    *(uint8_t*)0x7fff001fed5c = t324;
    *(uint8_t*)0x7fff001fed5b = t325;
    *(uint8_t*)0x7fff001fed5a = t326;
    *(uint8_t*)0x7fff001fed59 = t327;
    *(uint64_t*)0x7fff001fed58 = v4021;

    // 0x142688e1e: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v4038;

    // 0x142688e34: cmp r15, rax
    *(bytes<0>*)<sym> = 0xd3d5bf434adc4525;

    // 0x142688e47: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xd3d5bf434adc4526;

    // 0x142688e4e: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t328;
    *(uint8_t*)0x7fff001fed86 = t329;
    *(uint8_t*)0x7fff001fed85 = t330;
    *(uint8_t*)0x7fff001fed84 = t331;
    *(uint8_t*)0x7fff001fed83 = t332;
    *(uint8_t*)0x7fff001fed82 = t333;
    *(uint8_t*)0x7fff001fed81 = t334;
    *(uint64_t*)0x7fff001fed80 = v4093;

    // 0x142688e8c: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = t335;
    *(uint8_t*)0x7fff001fee26 = t336;
    *(uint8_t*)0x7fff001fee25 = t337;
    *(uint8_t*)0x7fff001fee24 = t338;
    *(uint8_t*)0x7fff001fee23 = t339;
    *(uint8_t*)0x7fff001fee22 = t340;
    *(uint8_t*)0x7fff001fee21 = t341;
    *(uint64_t*)0x7fff001fee20 = v4154;

    // 0x142688e90: mov qword ptr [r14 + rcx], r12
    *(uint64_t*)0x7fff001fed58 = v3613;

    // 0x142688eff: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t342;
    *(uint8_t*)0x7fff001fedae = t343;
    *(uint8_t*)0x7fff001fedad = t344;
    *(uint8_t*)0x7fff001fedac = t345;
    *(uint8_t*)0x7fff001fedab = t346;
    *(uint8_t*)0x7fff001fedaa = t347;
    *(uint8_t*)0x7fff001feda9 = t348;
    *(uint64_t*)0x7fff001feda8 = v4289;

    // 0x142688f42: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t349;
    *(uint8_t*)0x7fff001feda6 = t350;
    *(uint8_t*)0x7fff001feda5 = t351;
    *(uint8_t*)0x7fff001feda4 = t352;
    *(uint8_t*)0x7fff001feda3 = t353;
    *(uint8_t*)0x7fff001feda2 = t354;
    *(uint8_t*)0x7fff001feda1 = t355;
    *(uint64_t*)0x7fff001feda0 = v4369;

    // 0x142688f65: mov dword ptr [rbp - 0x3c], edi
    *(uint32_t*)0x7fff001fedf4 = 0x0;

    // 0x142688f80: mov qword ptr [rbp - 0x80], rdi
    *(uint64_t*)0x7fff001fedb0 = v4448;

    // 0x142688fbe: mov qword ptr [rbp - 0x48], rbx
    *(uint64_t*)0x7fff001fede8 = v4530;

    // 0x1426890b1: mov qword ptr [rbp - 0x78], rsi
    *(uint64_t*)0x7fff001fedb8 = v4829;

    // 0x142689101: cmp r11, rcx
    *(bytes<0>*)<sym> = t356;

    // 0x1426891c5: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v5177;

    // 0x1426891ed: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v5219;

    // 0x14268924c: mov qword ptr [rbp - 0x30], r13
    *(uint64_t*)0x7fff001fee00 = v5076;

    // 0x1426892e1: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = t357;
    *(uint8_t*)0x7fff001fedfe = t358;
    *(uint8_t*)0x7fff001fedfd = t359;
    *(uint8_t*)0x7fff001fedfc = t360;
    *(uint8_t*)0x7fff001fedfb = t361;
    *(uint8_t*)0x7fff001fedfa = t362;
    *(uint8_t*)0x7fff001fedf9 = t363;
    *(uint64_t*)0x7fff001fedf8 = v5511;

    // 0x1426892ff: mov qword ptr [r15], rsi
    *(uint64_t*)0x7fff001fee40 = v5177;

    // 0x142689302: mov qword ptr [r15 + 8], r9
    *(uint8_t*)0x7fff001fee4f = t364;
    *(uint8_t*)0x7fff001fee4e = t365;
    *(uint8_t*)0x7fff001fee4d = t366;
    *(uint8_t*)0x7fff001fee4c = t367;
    *(uint8_t*)0x7fff001fee4b = t368;
    *(uint8_t*)0x7fff001fee4a = t369;
    *(uint8_t*)0x7fff001fee49 = t370;
    *(uint64_t*)0x7fff001fee48 = v5343;

    // 0x142689306: mov qword ptr [r15 + 0x88], rcx
    *(uint64_t*)0x7fff001feec8 = v5494;

    // 0x14268934f: movzx ecx, al
    *(bytes<0>*)<sym> = t371;
    *(bytes<0>*)<sym> = t372;

    // 0x142689380: mov qword ptr [r15 + 0x100], rcx
    *(uint8_t*)0x7fff001fef47 = t373;
    *(uint8_t*)0x7fff001fef46 = t374;
    *(uint8_t*)0x7fff001fef45 = t375;
    *(uint8_t*)0x7fff001fef44 = t376;
    *(uint8_t*)0x7fff001fef43 = t377;
    *(uint8_t*)0x7fff001fef42 = t378;
    *(uint8_t*)0x7fff001fef41 = t379;
    *(uint64_t*)0x7fff001fef40 = v5688;

    // 0x1426893c6: mov qword ptr [r15 + 0x128], rcx
    *(uint64_t*)0x7fff001fef68 = v5776;

    // 0x1426893e9: shl edx, 0x10
    *(bytes<0>*)<sym> = t380;

    // 0x1426893ec: lea r8d, [rdx + rdi]
    *(bytes<0>*)<sym> = t381;

    // 0x1426893f0: and edx, edi
    *(bytes<0>*)<sym> = t382;

    // 0x1426893f2: sub r8d, edx
    *(bytes<0>*)<sym> = t383;

    // 0x14268940a: mov qword ptr [r15 + 0x158], rcx
    *(uint8_t*)0x7fff001fef9f = t384;
    *(uint8_t*)0x7fff001fef9e = t385;
    *(uint8_t*)0x7fff001fef9d = t386;
    *(uint8_t*)0x7fff001fef9c = t387;
    *(uint8_t*)0x7fff001fef9b = t388;
    *(uint8_t*)0x7fff001fef9a = t389;
    *(uint8_t*)0x7fff001fef99 = t390;
    *(uint64_t*)0x7fff001fef98 = v5868;

    // 0x142689436: mov qword ptr [r15 + 0x198], rdi
    *(uint64_t*)0x7fff001fefd8 = v5919;

    // 0x14102f3a2: push rbp
    *(uint8_t*)0x7fff001fee37 = t391;
    *(uint8_t*)0x7fff001fee36 = t392;
    *(uint8_t*)0x7fff001fee35 = t393;
    *(uint8_t*)0x7fff001fee34 = t394;
    *(uint8_t*)0x7fff001fee33 = t395;
    *(uint8_t*)0x7fff001fee32 = t396;
    *(uint8_t*)0x7fff001fee31 = t397;
    *(uint64_t*)0x7fff001fee30 = v6030;

    // 0x14102f3d4: cmp r14, rax
    *(bytes<0>*)<sym> = 0x3c3ac63706a9e5b;

    // 0x14102f3eb: cmp r14, rsi
    *(bytes<0>*)<sym> = 0x3c3ac63706a9e5c;

    // 0x14102f412: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v6103;

    // 0x14102f423: cmp r14, rdi
    *(bytes<0>*)<sym> = 0xe4e5b0120d7221a9;

    // 0x14102f42a: mov qword ptr [rbp - 0x98], r9
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v6164;

    // 0x14102f43e: cmp r14, rdi
    *(bytes<0>*)<sym> = 0xe4e5b0120d7221aa;

    // 0x14102f479: cmp r14, rdx
    *(bytes<0>*)<sym> = 0x8e46475a56b3c03e;

    // 0x14102f4d2: mov qword ptr [rbp - 0x110], r11
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x1;
    *(uint8_t*)0x7fff001fed23 = 0x40;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x3d;
    *(uint64_t*)0x7fff001fed20 = v6340;

    // 0x14102f4f5: mov qword ptr [rbp - 0x80], r8
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v6383;

    // 0x14102f51f: mov qword ptr [rbp - 0x78], rbx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v6235;

    // 0x14102f537: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = 0x39;
    *(uint8_t*)0x7fff001fed8e = 0xd7;
    *(uint8_t*)0x7fff001fed8d = 0x58;
    *(uint8_t*)0x7fff001fed8c = 0xe2;
    *(uint8_t*)0x7fff001fed8b = 0x4a;
    *(uint8_t*)0x7fff001fed8a = 0xcf;
    *(uint8_t*)0x7fff001fed89 = 0xc3;
    *(uint64_t*)0x7fff001fed88 = v6467;

    // 0x14102f543: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t398;
    *(uint8_t*)0x7fff001fed4e = t399;
    *(uint8_t*)0x7fff001fed4d = t400;
    *(uint8_t*)0x7fff001fed4c = t401;
    *(uint8_t*)0x7fff001fed4b = t402;
    *(uint8_t*)0x7fff001fed4a = t403;
    *(uint8_t*)0x7fff001fed49 = t404;
    *(uint64_t*)0x7fff001fed48 = v6480;

    // 0x14102f54f: mov qword ptr [rbp - 0x50], r8
    *(uint64_t*)0x7fff001fede0 = v6493;

    // 0x14102f558: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t405;
    *(uint8_t*)0x7fff001fedc6 = t406;
    *(uint8_t*)0x7fff001fedc5 = t407;
    *(uint8_t*)0x7fff001fedc4 = t408;
    *(uint8_t*)0x7fff001fedc3 = t409;
    *(uint8_t*)0x7fff001fedc2 = t410;
    *(uint8_t*)0x7fff001fedc1 = t411;
    *(uint64_t*)0x7fff001fedc0 = v6506;

    // 0x14102f564: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v6519;

    // 0x14102f573: mov qword ptr [rbp - 0x100], r8
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v6532;

    // 0x14102f582: mov qword ptr [rbp - 0x108], r8
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v6545;

    // 0x14102f591: mov qword ptr [rbp - 0x130], r8
    *(uint8_t*)0x7fff001fed07 = t412;
    *(uint8_t*)0x7fff001fed06 = t413;
    *(uint8_t*)0x7fff001fed05 = t414;
    *(uint8_t*)0x7fff001fed04 = t415;
    *(uint8_t*)0x7fff001fed03 = t416;
    *(uint8_t*)0x7fff001fed02 = t417;
    *(uint8_t*)0x7fff001fed01 = t418;
    *(uint64_t*)0x7fff001fed00 = v6558;

    // 0x14102f5a0: mov qword ptr [rbp - 0xa0], r8
    *(uint8_t*)0x7fff001fed97 = t419;
    *(uint8_t*)0x7fff001fed96 = t420;
    *(uint8_t*)0x7fff001fed95 = t421;
    *(uint8_t*)0x7fff001fed94 = t422;
    *(uint8_t*)0x7fff001fed93 = t423;
    *(uint8_t*)0x7fff001fed92 = t424;
    *(uint8_t*)0x7fff001fed91 = t425;
    *(uint64_t*)0x7fff001fed90 = v6571;

    // 0x14102f5af: mov qword ptr [rbp - 0x138], r8
    *(uint8_t*)0x7fff001fecff = t426;
    *(uint8_t*)0x7fff001fecfe = t427;
    *(uint8_t*)0x7fff001fecfd = t428;
    *(uint8_t*)0x7fff001fecfc = t429;
    *(uint8_t*)0x7fff001fecfb = t430;
    *(uint8_t*)0x7fff001fecfa = t431;
    *(uint8_t*)0x7fff001fecf9 = t432;
    *(uint64_t*)0x7fff001fecf8 = v6584;

    // 0x14102f5be: mov qword ptr [rbp - 0x140], r8
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v6597;

    // 0x14102f5cd: mov qword ptr [rbp - 0x148], r8
    *(uint8_t*)0x7fff001fecef = t433;
    *(uint8_t*)0x7fff001fecee = t434;
    *(uint8_t*)0x7fff001feced = t435;
    *(uint8_t*)0x7fff001fecec = t436;
    *(uint8_t*)0x7fff001feceb = t437;
    *(uint8_t*)0x7fff001fecea = t438;
    *(uint8_t*)0x7fff001fece9 = t439;
    *(uint64_t*)0x7fff001fece8 = v6610;

    // 0x14102f5dc: mov qword ptr [rbp - 0xb0], r8
    *(uint8_t*)0x7fff001fed87 = t440;
    *(uint8_t*)0x7fff001fed86 = t441;
    *(uint8_t*)0x7fff001fed85 = t442;
    *(uint8_t*)0x7fff001fed84 = t443;
    *(uint8_t*)0x7fff001fed83 = t444;
    *(uint8_t*)0x7fff001fed82 = t445;
    *(uint8_t*)0x7fff001fed81 = t446;
    *(uint64_t*)0x7fff001fed80 = v6623;

    // 0x14102f5ed: mov qword ptr [r8 + rsi], rdi
    *(uint64_t*)0x7fff001ff0e0 = v6457;

    // 0x14102f611: mov ebx, r13d
    *(bytes<0>*)<sym> = t447;

    // 0x14102f66c: mov qword ptr [rbp - 0x128], rdi
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v6765;

    // 0x14102f6ab: mov qword ptr [rbp - 0x118], rdi
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v6829;

    // 0x14102f6ea: mov qword ptr [rbp - 0x120], rdi
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v6893;

    // 0x14102f729: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v6957;

    // 0x14102f768: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v7021;

    // 0x14102f7a4: mov qword ptr [rbp - 0xf8], rdi
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v7085;

    // 0x14102f7e3: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v7149;

    // 0x14102f83d: mov qword ptr [rbp - 0x30], r15
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6254;

    // 0x14102f88a: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v7341;

    // 0x14102f89b: mov qword ptr [rbp - 0x58], r14
    *(uint8_t*)0x7fff001feddf = 0x5d;
    *(uint8_t*)0x7fff001fedde = 0x7b;
    *(uint8_t*)0x7fff001feddd = 0xfe;
    *(uint8_t*)0x7fff001feddc = 0x92;
    *(uint8_t*)0x7fff001feddb = 0x51;
    *(uint8_t*)0x7fff001fedda = 0x59;
    *(uint8_t*)0x7fff001fedd9 = 0x13;
    *(uint64_t*)0x7fff001fedd8 = v6059;

    // 0x14102f8b9: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x3b;
    *(uint8_t*)0x7fff001fee16 = 0x63;
    *(uint8_t*)0x7fff001fee15 = 0xf1;
    *(uint8_t*)0x7fff001fee14 = 0x73;
    *(uint8_t*)0x7fff001fee13 = 0xe0;
    *(uint8_t*)0x7fff001fee12 = 0x65;
    *(uint8_t*)0x7fff001fee11 = 0x61;
    *(uint64_t*)0x7fff001fee10 = v7410;

    // 0x14102f8f2: mov qword ptr [rbp - 0xf0], r9
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v7289;

    // 0x14102f984: mov qword ptr [rbp - 0x38], r9
    *(uint64_t*)0x7fff001fedf8 = v7658;

    // 0x14102f98c: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v7673;

    // 0x14102f9ca: cmp rdx, r15
    *(bytes<0>*)<sym> = v7517;

    // 0x14102f9d1: cmp r11, r15
    *(bytes<0>*)<sym> = v7699;

    // 0x14102f9e6: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14102fa02: cmp rcx, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14102fa15: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x172efc1e574;

    // 0x14102fa29: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x5e;
    *(uint8_t*)0x7fff001feda6 = 0x96;
    *(uint8_t*)0x7fff001feda5 = 0xee;
    *(uint8_t*)0x7fff001feda4 = 0xac;
    *(uint8_t*)0x7fff001feda3 = 0xb8;
    *(uint8_t*)0x7fff001feda2 = 0x9e;
    *(uint8_t*)0x7fff001feda1 = 0x4b;
    *(uint64_t*)0x7fff001feda0 = v7915;

    // 0x14102fb58: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xbac8925b431759fc;

    // 0x14102fbd0: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v8404;

    // 0x14102fc35: setne byte ptr [rbp - 7]
    *(uint8_t*)0x7fff001fee29 = 0x1;

    // 0x14102fc7a: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x4c3c14549a0e3792;

    // 0x14102fc88: setne byte ptr [rbp - 6]
    *(uint8_t*)0x7fff001fee2a = 0x1;

    // 0x14102fc91: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v8621;

    // 0x14102fcc4: mov qword ptr [rbp - 0xd0], rdi
    *(uint8_t*)0x7fff001fed67 = 0xd;
    *(uint8_t*)0x7fff001fed66 = 0xa5;
    *(uint8_t*)0x7fff001fed65 = 0xf7;
    *(uint8_t*)0x7fff001fed64 = 0x50;
    *(uint8_t*)0x7fff001fed63 = 0xa3;
    *(uint8_t*)0x7fff001fed62 = 0x25;
    *(uint8_t*)0x7fff001fed61 = 0x4f;
    *(uint64_t*)0x7fff001fed60 = v8692;

    // 0x14102fd61: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v8877;

    // 0x14102fd7c: cmp r8, rax
    *(bytes<0>*)<sym> = t448;

    // 0x14102fd83: mov byte ptr [rbp - 4], r15b
    *(uint8_t*)0x7fff001fee2c = t449;
    *(uint8_t*)0x7fff001fee2c = t449;

    // 0x14102fdc0: cmp r8, rax
    *(bytes<0>*)<sym> = t450;

    // 0x14102fdc7: mov byte ptr [rbp - 5], r13b
    *(uint8_t*)0x7fff001fee2b = t451;
    *(uint8_t*)0x7fff001fee2b = t451;

    // 0x14102fe19: cmp r8, rax
    *(bytes<0>*)<sym> = t452;

    // 0x14102fe20: mov byte ptr [rbp - 3], r8b
    *(uint8_t*)0x7fff001fee2d = t453;
    *(uint8_t*)0x7fff001fee2d = t453;

    // 0x14102fe59: mov qword ptr [rbp - 0xb8], rbx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v8894;

    // 0x14102fedb: mov ecx, r13d
    *(bytes<0>*)<sym> = t454;

    // 0x14102fee4: movzx ecx, cl
    *(bytes<0>*)<sym> = t455;
    *(bytes<0>*)<sym> = t456;

    // 0x14102feea: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v9318;

    // 0x14102ff10: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v9369;

    // 0x14102ff25: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xeb76cbcf68408ec6;

    // 0x14102ff28: sete byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x14102ff5f: movups xmmword ptr [rcx + r13], xmm1
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint8_t*)0x7fff001fecd8 = 0x0;
    *(uint128_t*)0x7fff001fecd0 = 0x0;

    // 0x14102ff78: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x4f568165690209b7;

    // 0x14102ffb8: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x63a848bff05d0f9b;

    // 0x14102ffbe: mov byte ptr [rbp - 2], bl
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x14102fffc: mov qword ptr [r15 + rdi], r13
    *(uint8_t*)0x7fff001fecd7 = 0x5e;
    *(uint8_t*)0x7fff001fecd6 = 0x96;
    *(uint8_t*)0x7fff001fecd5 = 0xee;
    *(uint8_t*)0x7fff001fecd4 = 0xac;
    *(uint8_t*)0x7fff001fecd3 = 0xb8;
    *(uint8_t*)0x7fff001fecd2 = 0x9e;
    *(uint8_t*)0x7fff001fecd1 = 0x4b;
    *(uint64_t*)0x7fff001fecd0 = v9620;

    // 0x14103000a: mov qword ptr [rbp - 0xc0], r14
    *(uint8_t*)0x7fff001fed77 = 0xd1;
    *(uint8_t*)0x7fff001fed76 = 0xee;
    *(uint8_t*)0x7fff001fed75 = 0x1d;
    *(uint8_t*)0x7fff001fed74 = 0x29;
    *(uint8_t*)0x7fff001fed73 = 0x61;
    *(uint8_t*)0x7fff001fed72 = 0xf7;
    *(uint8_t*)0x7fff001fed71 = 0xc7;
    *(uint64_t*)0x7fff001fed70 = v9646;

    // 0x141030063: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0xe5;
    *(uint8_t*)0x7fff001fedf5 = 0xc6;
    *(uint8_t*)0x7fff001fedf4 = 0x7b;
    *(uint8_t*)0x7fff001fedf3 = 0x14;
    *(uint8_t*)0x7fff001fedf2 = 0x6c;
    *(uint8_t*)0x7fff001fedf1 = 0x75;
    *(uint64_t*)0x7fff001fedf0 = v9765;

    // 0x1410300b9: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v9763;

    // 0x1410300c0: mov qword ptr [r12], rsi
    *(uint8_t*)0x7fff001fee47 = 0x0;
    *(uint8_t*)0x7fff001fee46 = 0xe5;
    *(uint8_t*)0x7fff001fee45 = 0xc6;
    *(uint8_t*)0x7fff001fee44 = 0x7b;
    *(uint8_t*)0x7fff001fee43 = 0x14;
    *(uint8_t*)0x7fff001fee42 = 0x6c;
    *(uint8_t*)0x7fff001fee41 = 0x75;
    *(uint64_t*)0x7fff001fee40 = v9773;

    // 0x1410300c4: mov qword ptr [r12 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t457;
    *(uint8_t*)0x7fff001fee4e = t458;
    *(uint8_t*)0x7fff001fee4d = t459;
    *(uint8_t*)0x7fff001fee4c = t460;
    *(uint8_t*)0x7fff001fee4b = t461;
    *(uint8_t*)0x7fff001fee4a = t462;
    *(uint8_t*)0x7fff001fee49 = t463;
    *(uint64_t*)0x7fff001fee48 = v9902;

    // 0x141030108: mov qword ptr [rbp - 0x50], r15
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v10020;

    // 0x14103010c: mov qword ptr [rbp - 0x48], rbx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v10000;

    // 0x141030124: mov qword ptr [r12 + 0x48], rax
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x0;
    *(uint64_t*)0x7fff001fee88 = v10066;

    // 0x14103013e: mov qword ptr [r12 + 0x50], rax
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x0;
    *(uint8_t*)0x7fff001fee93 = 0x0;
    *(uint8_t*)0x7fff001fee92 = 0x0;
    *(uint8_t*)0x7fff001fee91 = 0x0;
    *(uint64_t*)0x7fff001fee90 = v10101;

    // 0x14103018a: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v10168;

    // 0x1410301ef: mov qword ptr [r12 + 0x88], rax
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v10266;

    // 0x141030200: movzx edx, al
    *(bytes<0>*)<sym> = t464;
    *(bytes<0>*)<sym> = t465;

    // 0x14103023d: mov qword ptr [r12 + 0xe0], rdx
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint64_t*)0x7fff001fef20 = v10438;

    // 0x141030245: mov qword ptr [r12 + 0xd8], rax
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint64_t*)0x7fff001fef18 = v10430;

    // 0x1410302bc: mov qword ptr [r12 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v10602;

    // 0x1410302dc: mov qword ptr [r12 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x0;
    *(uint64_t*)0x7fff001fef38 = v10637;

    // 0x14103032a: mov qword ptr [r12 + 0x100], rdx
    *(uint8_t*)0x7fff001fef47 = t466;
    *(uint8_t*)0x7fff001fef46 = t467;
    *(uint8_t*)0x7fff001fef45 = t468;
    *(uint8_t*)0x7fff001fef44 = t469;
    *(uint8_t*)0x7fff001fef43 = t470;
    *(uint8_t*)0x7fff001fef42 = t471;
    *(uint8_t*)0x7fff001fef41 = t472;
    *(uint64_t*)0x7fff001fef40 = v10720;

    // 0x14103034a: mov qword ptr [r12 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint64_t*)0x7fff001fef60 = v10755;

    // 0x141030375: mov qword ptr [r12 + 0x128], rcx
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v10790;

    // 0x1410303a3: mov qword ptr [r12 + 0x150], rcx
    *(uint64_t*)0x7fff001fef90 = v10849;

    // 0x1410303c3: mov qword ptr [r12 + 0x158], rax
    *(uint64_t*)0x7fff001fef98 = v10884;

    // 0x141030411: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v10969;

    // 0x141030433: mov qword ptr [r12 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v10999;

    // 0x14103046b: mov qword ptr [r12 + 0x1a8], rcx
    *(uint64_t*)0x7fff001fefe8 = v11052;

    // 0x14038d661: test rax, rax
    *(bytes<0>*)<sym> = v11233;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff20f = 0x0;
    *(uint8_t*)0x7fff001ff20e = 0x0;
    *(uint8_t*)0x7fff001ff20d = 0x0;
    *(uint8_t*)0x7fff001ff20c = 0x0;
    *(uint8_t*)0x7fff001ff20b = 0x0;
    *(uint8_t*)0x7fff001ff20a = 0x0;
    *(uint8_t*)0x7fff001ff209 = 0x0;
    *(uint128_t*)0x7fff001ff208 = 0x0;
    *(uint8_t*)0x7fff001ff207 = 0x0;
    *(uint8_t*)0x7fff001ff206 = 0x0;
    *(uint8_t*)0x7fff001ff205 = 0x0;
    *(uint8_t*)0x7fff001ff204 = 0x0;
    *(uint8_t*)0x7fff001ff203 = 0x0;
    *(uint8_t*)0x7fff001ff202 = 0x0;
    *(uint8_t*)0x7fff001ff201 = 0x0;
    *(uint8_t*)0x7fff001ff200 = 0x0;
    *(uint8_t*)0x7fff001ff1ff = 0x0;
    *(uint8_t*)0x7fff001ff1fe = 0x0;
    *(uint8_t*)0x7fff001ff1fd = 0x0;
    *(uint8_t*)0x7fff001ff1fc = 0x0;
    *(uint8_t*)0x7fff001ff1fb = 0x0;
    *(uint8_t*)0x7fff001ff1fa = 0x0;
    *(uint8_t*)0x7fff001ff1f9 = 0x0;
    *(uint128_t*)0x7fff001ff1f8 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t473;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff1f7 = v2644;
    *(uint8_t*)0x7fff001ff1f6 = v2645;
    *(uint8_t*)0x7fff001ff1f5 = v2646;
    *(uint8_t*)0x7fff001ff1f4 = v2647;
    *(uint8_t*)0x7fff001ff1f3 = v2648;
    *(uint8_t*)0x7fff001ff1f2 = v2649;
    *(uint8_t*)0x7fff001ff1f1 = v2650;
    *(uint8_t*)0x7fff001ff1f0 = v2651;
    *(uint8_t*)0x7fff001ff1ef = v2625;
    *(uint8_t*)0x7fff001ff1ee = v2626;
    *(uint8_t*)0x7fff001ff1ed = v2627;
    *(uint8_t*)0x7fff001ff1ec = v2628;
    *(uint8_t*)0x7fff001ff1eb = v2629;
    *(uint8_t*)0x7fff001ff1ea = v2630;
    *(uint8_t*)0x7fff001ff1e9 = v2631;
    *(uint128_t*)0x7fff001ff1e8 = v11319;
    *(uint8_t*)0x7fff001ff1e7 = 0x0;
    *(uint8_t*)0x7fff001ff1e6 = 0x0;
    *(uint8_t*)0x7fff001ff1e5 = 0x0;
    *(uint8_t*)0x7fff001ff1e4 = 0x0;
    *(uint8_t*)0x7fff001ff1e3 = 0x0;
    *(uint8_t*)0x7fff001ff1e2 = 0x0;
    *(uint8_t*)0x7fff001ff1e1 = 0x0;
    *(uint8_t*)0x7fff001ff1e0 = 0x0;
    *(uint8_t*)0x7fff001ff1df = 0x0;
    *(uint8_t*)0x7fff001ff1de = 0x0;
    *(uint8_t*)0x7fff001ff1dd = 0x0;
    *(uint8_t*)0x7fff001ff1dc = 0x0;
    *(uint8_t*)0x7fff001ff1db = 0x0;
    *(uint8_t*)0x7fff001ff1da = 0x0;
    *(uint8_t*)0x7fff001ff1d9 = 0x0;
    *(uint128_t*)0x7fff001ff1d8 = 0x0;
    *(uint8_t*)0x7fff001ff1cf = 0x0;
    *(uint8_t*)0x7fff001ff1ce = 0x0;
    *(uint8_t*)0x7fff001ff1cd = 0x0;
    *(uint8_t*)0x7fff001ff1cc = 0x0;
    *(uint8_t*)0x7fff001ff1cb = 0x0;
    *(uint8_t*)0x7fff001ff1ca = 0x0;
    *(uint8_t*)0x7fff001ff1c9 = 0x0;
    *(uint128_t*)0x7fff001ff1c8 = 0x0;
    *(uint8_t*)0x7fff001ff1c7 = 0x0;
    *(uint8_t*)0x7fff001ff1c6 = 0x0;
    *(uint8_t*)0x7fff001ff1c5 = 0x0;
    *(uint8_t*)0x7fff001ff1c4 = 0x0;
    *(uint8_t*)0x7fff001ff1c3 = 0x0;
    *(uint8_t*)0x7fff001ff1c2 = 0x0;
    *(uint8_t*)0x7fff001ff1c1 = 0x0;
    *(uint8_t*)0x7fff001ff1c0 = 0x0;
    *(uint8_t*)0x7fff001ff1bf = 0x0;
    *(uint8_t*)0x7fff001ff1be = 0x0;
    *(uint8_t*)0x7fff001ff1bd = 0x0;
    *(uint8_t*)0x7fff001ff1bc = 0x0;
    *(uint8_t*)0x7fff001ff1bb = 0x0;
    *(uint8_t*)0x7fff001ff1ba = 0x0;
    *(uint8_t*)0x7fff001ff1b9 = 0x0;
    *(uint128_t*)0x7fff001ff1b8 = 0x0;
    *(uint8_t*)0x7fff001ff1b7 = 0x0;
    *(uint8_t*)0x7fff001ff1b6 = 0x0;
    *(uint8_t*)0x7fff001ff1b5 = 0x0;
    *(uint8_t*)0x7fff001ff1b4 = 0x0;
    *(uint8_t*)0x7fff001ff1b3 = 0x0;
    *(uint8_t*)0x7fff001ff1b2 = 0x0;
    *(uint8_t*)0x7fff001ff1b1 = 0x0;
    *(uint8_t*)0x7fff001ff1b0 = 0x0;
    *(uint8_t*)0x7fff001ff1af = 0x0;
    *(uint8_t*)0x7fff001ff1ae = 0x0;
    *(uint8_t*)0x7fff001ff1ad = 0x0;
    *(uint8_t*)0x7fff001ff1ac = 0x0;
    *(uint8_t*)0x7fff001ff1ab = 0x0;
    *(uint8_t*)0x7fff001ff1aa = 0x0;
    *(uint8_t*)0x7fff001ff1a9 = 0x0;
    *(uint128_t*)0x7fff001ff1a8 = 0x0;
    *(uint8_t*)0x7fff001ff19f = 0x0;
    *(uint8_t*)0x7fff001ff19e = 0x0;
    *(uint8_t*)0x7fff001ff19d = 0x0;
    *(uint8_t*)0x7fff001ff19c = 0x0;
    *(uint8_t*)0x7fff001ff19b = 0x0;
    *(uint8_t*)0x7fff001ff19a = 0x0;
    *(uint8_t*)0x7fff001ff199 = 0x0;
    *(uint128_t*)0x7fff001ff198 = 0x0;
    *(uint8_t*)0x7fff001ff197 = 0x0;
    *(uint8_t*)0x7fff001ff196 = 0x0;
    *(uint8_t*)0x7fff001ff195 = 0x0;
    *(uint8_t*)0x7fff001ff194 = 0x0;
    *(uint8_t*)0x7fff001ff193 = 0x0;
    *(uint8_t*)0x7fff001ff192 = 0x0;
    *(uint8_t*)0x7fff001ff191 = 0x0;
    *(uint8_t*)0x7fff001ff190 = 0x0;
    *(uint8_t*)0x7fff001ff18f = 0x0;
    *(uint8_t*)0x7fff001ff18e = 0x0;
    *(uint8_t*)0x7fff001ff18d = 0x0;
    *(uint8_t*)0x7fff001ff18c = 0x0;
    *(uint8_t*)0x7fff001ff18b = 0x0;
    *(uint8_t*)0x7fff001ff18a = 0x0;
    *(uint8_t*)0x7fff001ff189 = 0x0;
    *(uint128_t*)0x7fff001ff188 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t474;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff187 = v2494;
    *(uint8_t*)0x7fff001ff186 = v2495;
    *(uint8_t*)0x7fff001ff185 = v2496;
    *(uint8_t*)0x7fff001ff184 = v2497;
    *(uint8_t*)0x7fff001ff183 = v2498;
    *(uint8_t*)0x7fff001ff182 = v2499;
    *(uint8_t*)0x7fff001ff181 = v2500;
    *(uint8_t*)0x7fff001ff180 = v2501;
    *(uint8_t*)0x7fff001ff17f = v10729;
    *(uint8_t*)0x7fff001ff17e = v10730;
    *(uint8_t*)0x7fff001ff17d = v10731;
    *(uint8_t*)0x7fff001ff17c = v10732;
    *(uint8_t*)0x7fff001ff17b = v10733;
    *(uint8_t*)0x7fff001ff17a = v10734;
    *(uint8_t*)0x7fff001ff179 = v10735;
    *(uint128_t*)0x7fff001ff178 = v11530;
    *(uint8_t*)0x7fff001ff177 = 0x0;
    *(uint8_t*)0x7fff001ff176 = 0x0;
    *(uint8_t*)0x7fff001ff175 = 0x0;
    *(uint8_t*)0x7fff001ff174 = 0x0;
    *(uint8_t*)0x7fff001ff173 = 0x0;
    *(uint8_t*)0x7fff001ff172 = 0x0;
    *(uint8_t*)0x7fff001ff171 = 0x0;
    *(uint8_t*)0x7fff001ff170 = 0x0;
    *(uint8_t*)0x7fff001ff16f = 0x0;
    *(uint8_t*)0x7fff001ff16e = 0x0;
    *(uint8_t*)0x7fff001ff16d = 0x0;
    *(uint8_t*)0x7fff001ff16c = 0x0;
    *(uint8_t*)0x7fff001ff16b = 0x0;
    *(uint8_t*)0x7fff001ff16a = 0x0;
    *(uint8_t*)0x7fff001ff169 = 0x0;
    *(uint128_t*)0x7fff001ff168 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t475;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff167 = v2450;
    *(uint8_t*)0x7fff001ff166 = v2451;
    *(uint8_t*)0x7fff001ff165 = v2452;
    *(uint8_t*)0x7fff001ff164 = v2453;
    *(uint8_t*)0x7fff001ff163 = v2454;
    *(uint8_t*)0x7fff001ff162 = v2455;
    *(uint8_t*)0x7fff001ff161 = v2456;
    *(uint8_t*)0x7fff001ff160 = v2457;
    *(uint8_t*)0x7fff001ff15f = v10447;
    *(uint8_t*)0x7fff001ff15e = v10448;
    *(uint8_t*)0x7fff001ff15d = v10449;
    *(uint8_t*)0x7fff001ff15c = v10450;
    *(uint8_t*)0x7fff001ff15b = v10451;
    *(uint8_t*)0x7fff001ff15a = v10452;
    *(uint8_t*)0x7fff001ff159 = v10453;
    *(uint128_t*)0x7fff001ff158 = v11591;
    *(uint8_t*)0x7fff001ff157 = 0x0;
    *(uint8_t*)0x7fff001ff156 = 0x0;
    *(uint8_t*)0x7fff001ff155 = 0x0;
    *(uint8_t*)0x7fff001ff154 = 0x0;
    *(uint8_t*)0x7fff001ff153 = 0x0;
    *(uint8_t*)0x7fff001ff152 = 0x0;
    *(uint8_t*)0x7fff001ff151 = 0x0;
    *(uint8_t*)0x7fff001ff150 = 0x0;
    *(uint8_t*)0x7fff001ff14f = 0x0;
    *(uint8_t*)0x7fff001ff14e = 0x0;
    *(uint8_t*)0x7fff001ff14d = 0x0;
    *(uint8_t*)0x7fff001ff14c = 0x0;
    *(uint8_t*)0x7fff001ff14b = 0x0;
    *(uint8_t*)0x7fff001ff14a = 0x0;
    *(uint8_t*)0x7fff001ff149 = 0x0;
    *(uint128_t*)0x7fff001ff148 = 0x0;
    *(uint8_t*)0x7fff001ff147 = 0x0;
    *(uint8_t*)0x7fff001ff146 = 0x0;
    *(uint8_t*)0x7fff001ff145 = 0x0;
    *(uint8_t*)0x7fff001ff144 = 0x0;
    *(uint8_t*)0x7fff001ff143 = 0x0;
    *(uint8_t*)0x7fff001ff142 = 0x0;
    *(uint8_t*)0x7fff001ff141 = 0x0;
    *(uint8_t*)0x7fff001ff140 = 0x0;
    *(uint8_t*)0x7fff001ff13f = 0x0;
    *(uint8_t*)0x7fff001ff13e = 0x0;
    *(uint8_t*)0x7fff001ff13d = 0x0;
    *(uint8_t*)0x7fff001ff13c = 0x1;
    *(uint8_t*)0x7fff001ff13b = 0x40;
    *(uint8_t*)0x7fff001ff13a = 0x0;
    *(uint8_t*)0x7fff001ff139 = 0x3d;
    *(uint128_t*)0x7fff001ff138 = 0x140003dc3;
    *(uint8_t*)0x7fff001ff137 = 0x0;
    *(uint8_t*)0x7fff001ff136 = 0x0;
    *(uint8_t*)0x7fff001ff135 = 0x0;
    *(uint8_t*)0x7fff001ff134 = 0x0;
    *(uint8_t*)0x7fff001ff133 = 0x0;
    *(uint8_t*)0x7fff001ff132 = 0x0;
    *(uint8_t*)0x7fff001ff131 = 0x0;
    *(uint8_t*)0x7fff001ff130 = 0x0;
    *(uint8_t*)0x7fff001ff12f = 0x0;
    *(uint8_t*)0x7fff001ff12e = 0x0;
    *(uint8_t*)0x7fff001ff12d = 0x0;
    *(uint8_t*)0x7fff001ff12c = 0x0;
    *(uint8_t*)0x7fff001ff12b = 0x0;
    *(uint8_t*)0x7fff001ff12a = 0x0;
    *(uint8_t*)0x7fff001ff129 = 0x0;
    *(uint128_t*)0x7fff001ff128 = 0x0;
    *(uint8_t*)0x7fff001ff127 = 0x0;
    *(uint8_t*)0x7fff001ff126 = 0x0;
    *(uint8_t*)0x7fff001ff125 = 0x7f;
    *(uint8_t*)0x7fff001ff124 = 0xff;
    *(uint8_t*)0x7fff001ff123 = 0x0;
    *(uint8_t*)0x7fff001ff122 = 0x1f;
    *(uint8_t*)0x7fff001ff121 = 0xf0;
    *(uint8_t*)0x7fff001ff120 = 0x0;
    *(uint8_t*)0x7fff001ff11f = 0x0;
    *(uint8_t*)0x7fff001ff11e = 0x0;
    *(uint8_t*)0x7fff001ff11d = 0x0;
    *(uint8_t*)0x7fff001ff11c = 0x0;
    *(uint8_t*)0x7fff001ff11b = 0x0;
    *(uint8_t*)0x7fff001ff11a = 0x0;
    *(uint8_t*)0x7fff001ff119 = 0x0;
    *(uint128_t*)0x7fff001ff118 = 0x7fff001ff0000000000000000000;
    *(uint8_t*)0x7fff001ff117 = 0x0;
    *(uint8_t*)0x7fff001ff116 = 0x0;
    *(uint8_t*)0x7fff001ff115 = 0x0;
    *(uint8_t*)0x7fff001ff114 = 0x0;
    *(uint8_t*)0x7fff001ff113 = 0x0;
    *(uint8_t*)0x7fff001ff112 = 0x0;
    *(uint8_t*)0x7fff001ff111 = 0x0;
    *(uint8_t*)0x7fff001ff110 = 0x0;
    *(uint8_t*)0x7fff001ff10f = 0x0;
    *(uint8_t*)0x7fff001ff10e = 0x0;
    *(uint8_t*)0x7fff001ff10d = 0x0;
    *(uint8_t*)0x7fff001ff10c = 0x0;
    *(uint8_t*)0x7fff001ff10b = 0x0;
    *(uint8_t*)0x7fff001ff10a = 0x0;
    *(uint8_t*)0x7fff001ff109 = 0x0;
    *(uint128_t*)0x7fff001ff108 = 0x2;
    *(uint8_t*)0x7fff001ff0ff = 0x0;
    *(uint8_t*)0x7fff001ff0fe = 0x0;
    *(uint8_t*)0x7fff001ff0fd = 0x0;
    *(uint8_t*)0x7fff001ff0fc = 0x0;
    *(uint8_t*)0x7fff001ff0fb = 0x0;
    *(uint8_t*)0x7fff001ff0fa = 0x0;
    *(uint8_t*)0x7fff001ff0f9 = 0x0;
    *(uint128_t*)0x7fff001ff0f8 = 0x0;
    *(uint8_t*)0x7fff001ff0f7 = 0x0;
    *(uint8_t*)0x7fff001ff0f6 = 0x0;
    *(uint8_t*)0x7fff001ff0f5 = 0x0;
    *(uint8_t*)0x7fff001ff0f4 = 0x0;
    *(uint8_t*)0x7fff001ff0f3 = 0x0;
    *(uint8_t*)0x7fff001ff0f2 = 0x0;
    *(uint8_t*)0x7fff001ff0f1 = 0x0;
    *(uint8_t*)0x7fff001ff0f0 = 0x0;
    *(uint8_t*)0x7fff001ff0ef = 0x0;
    *(uint8_t*)0x7fff001ff0ee = 0x0;
    *(uint8_t*)0x7fff001ff0ed = 0x0;
    *(uint8_t*)0x7fff001ff0ec = 0x0;
    *(uint8_t*)0x7fff001ff0eb = 0x0;
    *(uint8_t*)0x7fff001ff0ea = 0x0;
    *(uint8_t*)0x7fff001ff0e9 = 0x0;
    *(uint128_t*)0x7fff001ff0e8 = 0x0;
    *(uint8_t*)0x7fff001ff0e7 = 0x0;
    *(uint8_t*)0x7fff001ff0e6 = 0x0;
    *(uint8_t*)0x7fff001ff0e5 = 0x0;
    *(uint8_t*)0x7fff001ff0e4 = 0x0;
    *(uint8_t*)0x7fff001ff0e3 = 0x0;
    *(uint8_t*)0x7fff001ff0e2 = 0x0;
    *(uint8_t*)0x7fff001ff0e1 = 0x0;
    *(uint8_t*)0x7fff001ff0df = 0x0;
    *(uint8_t*)0x7fff001ff0de = 0x0;
    *(uint8_t*)0x7fff001ff0dd = 0x0;
    *(uint8_t*)0x7fff001ff0dc = 0x0;
    *(uint8_t*)0x7fff001ff0db = 0x0;
    *(uint8_t*)0x7fff001ff0da = 0x0;
    *(uint8_t*)0x7fff001ff0d9 = 0x0;
    *(uint128_t*)0x7fff001ff0d8 = 0x0;
    *(uint8_t*)0x7fff001ff0d7 = 0x0;
    *(uint8_t*)0x7fff001ff0d6 = 0x0;
    *(uint8_t*)0x7fff001ff0d5 = 0x0;
    *(uint8_t*)0x7fff001ff0d4 = 0x0;
    *(uint8_t*)0x7fff001ff0d3 = 0x0;
    *(uint8_t*)0x7fff001ff0d2 = 0x0;
    *(uint8_t*)0x7fff001ff0d1 = 0x0;
    *(uint8_t*)0x7fff001ff0d0 = 0x0;
    *(uint8_t*)0x7fff001ff0cf = 0x0;
    *(uint8_t*)0x7fff001ff0ce = 0x0;
    *(uint8_t*)0x7fff001ff0cd = 0x0;
    *(uint8_t*)0x7fff001ff0cc = 0x0;
    *(uint8_t*)0x7fff001ff0cb = 0x0;
    *(uint8_t*)0x7fff001ff0ca = 0x0;
    *(uint8_t*)0x7fff001ff0c9 = 0x0;
    *(uint128_t*)0x7fff001ff0c8 = 0x0;
    *(uint8_t*)0x7fff001ff0c7 = 0x0;
    *(uint8_t*)0x7fff001ff0c6 = 0x0;
    *(uint8_t*)0x7fff001ff0c5 = 0x0;
    *(uint8_t*)0x7fff001ff0c4 = 0x0;
    *(uint8_t*)0x7fff001ff0c3 = 0x0;
    *(uint8_t*)0x7fff001ff0c2 = 0x0;
    *(uint8_t*)0x7fff001ff0c1 = 0x0;
    *(uint8_t*)0x7fff001ff0c0 = 0x0;
    *(uint8_t*)0x7fff001ff0bf = 0x0;
    *(uint8_t*)0x7fff001ff0be = 0x0;
    *(uint8_t*)0x7fff001ff0bd = 0x0;
    *(uint8_t*)0x7fff001ff0bc = 0x0;
    *(uint8_t*)0x7fff001ff0bb = 0x0;
    *(uint8_t*)0x7fff001ff0ba = 0x0;
    *(uint8_t*)0x7fff001ff0b9 = 0x0;
    *(uint128_t*)0x7fff001ff0b8 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t476;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff0b7 = v2143;
    *(uint8_t*)0x7fff001ff0b6 = v2144;
    *(uint8_t*)0x7fff001ff0b5 = v2145;
    *(uint8_t*)0x7fff001ff0b4 = v2146;
    *(uint8_t*)0x7fff001ff0b3 = v2147;
    *(uint8_t*)0x7fff001ff0b2 = v2148;
    *(uint8_t*)0x7fff001ff0b1 = v2149;
    *(uint8_t*)0x7fff001ff0b0 = v2150;
    *(uint8_t*)0x7fff001ff0af = v2124;
    *(uint8_t*)0x7fff001ff0ae = v2125;
    *(uint8_t*)0x7fff001ff0ad = v2126;
    *(uint8_t*)0x7fff001ff0ac = v2127;
    *(uint8_t*)0x7fff001ff0ab = v2128;
    *(uint8_t*)0x7fff001ff0aa = v2129;
    *(uint8_t*)0x7fff001ff0a9 = v2130;
    *(uint128_t*)0x7fff001ff0a8 = v11922;
    *(uint8_t*)0x7fff001ff0a7 = 0x0;
    *(uint8_t*)0x7fff001ff0a6 = 0x0;
    *(uint8_t*)0x7fff001ff0a5 = 0x0;
    *(uint8_t*)0x7fff001ff0a4 = 0x0;
    *(uint8_t*)0x7fff001ff0a3 = 0x0;
    *(uint8_t*)0x7fff001ff0a2 = 0x0;
    *(uint8_t*)0x7fff001ff0a1 = 0x0;
    *(uint8_t*)0x7fff001ff0a0 = 0x0;
    *(uint8_t*)0x7fff001ff09f = 0x0;
    *(uint8_t*)0x7fff001ff09e = 0x0;
    *(uint8_t*)0x7fff001ff09d = 0x0;
    *(uint8_t*)0x7fff001ff09c = 0x0;
    *(uint8_t*)0x7fff001ff09b = 0x0;
    *(uint8_t*)0x7fff001ff09a = 0x0;
    *(uint8_t*)0x7fff001ff099 = 0x0;
    *(uint128_t*)0x7fff001ff098 = 0x0;
    *(uint8_t*)0x7fff001ff097 = 0x0;
    *(uint8_t*)0x7fff001ff096 = 0x0;
    *(uint8_t*)0x7fff001ff095 = 0x0;
    *(uint8_t*)0x7fff001ff094 = 0x0;
    *(uint8_t*)0x7fff001ff093 = 0x0;
    *(uint8_t*)0x7fff001ff092 = 0x0;
    *(uint8_t*)0x7fff001ff091 = 0x0;
    *(uint8_t*)0x7fff001ff090 = 0x0;
    *(uint8_t*)0x7fff001ff08f = 0x0;
    *(uint8_t*)0x7fff001ff08e = 0x0;
    *(uint8_t*)0x7fff001ff08d = 0x0;
    *(uint8_t*)0x7fff001ff08c = 0x0;
    *(uint8_t*)0x7fff001ff08b = 0x0;
    *(uint8_t*)0x7fff001ff08a = 0x0;
    *(uint8_t*)0x7fff001ff089 = 0x0;
    *(uint128_t*)0x7fff001ff088 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t477;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff087 = v9922;
    *(uint8_t*)0x7fff001ff086 = v9923;
    *(uint8_t*)0x7fff001ff085 = v9924;
    *(uint8_t*)0x7fff001ff084 = v9925;
    *(uint8_t*)0x7fff001ff083 = v9926;
    *(uint8_t*)0x7fff001ff082 = v9927;
    *(uint8_t*)0x7fff001ff081 = v9928;
    *(uint8_t*)0x7fff001ff07f = v9911;
    *(uint8_t*)0x7fff001ff07e = v9912;
    *(uint8_t*)0x7fff001ff07d = v9913;
    *(uint8_t*)0x7fff001ff07c = v9914;
    *(uint8_t*)0x7fff001ff07b = v9915;
    *(uint8_t*)0x7fff001ff07a = v9916;
    *(uint8_t*)0x7fff001ff079 = v9917;
    *(uint128_t*)0x7fff001ff078 = v12013;

    // 0x14020ef18: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001ff078 = v12068;

    // 0x14020ef29: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001ff21f = 0x77;
    *(uint8_t*)0x7fff001ff21e = 0x2a;
    *(uint8_t*)0x7fff001ff21d = 0x37;
    *(uint8_t*)0x7fff001ff21c = 0x59;
    *(uint8_t*)0x7fff001ff21b = 0x7c;
    *(uint8_t*)0x7fff001ff21a = 0x60;
    *(uint8_t*)0x7fff001ff219 = 0x10;
    *(uint64_t*)0x7fff001ff218 = v12089;

    // 0x1426889c8: push rbp
    *(uint8_t*)0x7fff001ff067 = t478;
    *(uint8_t*)0x7fff001ff066 = t479;
    *(uint8_t*)0x7fff001ff065 = t480;
    *(uint8_t*)0x7fff001ff064 = t481;
    *(uint8_t*)0x7fff001ff063 = t482;
    *(uint8_t*)0x7fff001ff062 = t483;
    *(uint8_t*)0x7fff001ff061 = t484;
    *(uint64_t*)0x7fff001ff060 = v11229;

    // 0x1426889d7: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fefff = 0x1a;
    *(uint8_t*)0x7fff001feffe = 0x21;
    *(uint8_t*)0x7fff001feffd = 0xea;
    *(uint8_t*)0x7fff001feffc = 0x3;
    *(uint8_t*)0x7fff001feffb = 0xb9;
    *(uint8_t*)0x7fff001feffa = 0x8a;
    *(uint8_t*)0x7fff001feff9 = 0x44;
    *(uint64_t*)0x7fff001feff8 = v12150;

    // 0x1426889e0: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fef9f = t485;
    *(uint8_t*)0x7fff001fef9e = t486;
    *(uint8_t*)0x7fff001fef9d = t487;
    *(uint8_t*)0x7fff001fef9c = t488;
    *(uint8_t*)0x7fff001fef9b = t489;
    *(uint8_t*)0x7fff001fef9a = t490;
    *(uint8_t*)0x7fff001fef99 = t491;
    *(uint64_t*)0x7fff001fef98 = v12163;

    // 0x1426889f7: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0x3d;
    *(uint64_t*)0x7fff001ff008 = v12178;

    // 0x142688a0d: cmp r15, rax
    *(bytes<0>*)<sym> = 0xfd465358def2e2c1;

    // 0x142688a10: setb byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001ff05d = 0x1;

    // 0x142688a20: cmp r15, rax
    *(bytes<0>*)<sym> = 0xfd465358def2e2c2;

    // 0x142688a27: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001ff048 = v12224;

    // 0x142688a81: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001ff017 = 0x0;
    *(uint8_t*)0x7fff001ff016 = 0x0;
    *(uint8_t*)0x7fff001ff015 = 0x0;
    *(uint8_t*)0x7fff001ff014 = 0x0;
    *(uint8_t*)0x7fff001ff013 = 0x0;
    *(uint8_t*)0x7fff001ff012 = 0x0;
    *(uint8_t*)0x7fff001ff011 = 0x0;
    *(uint64_t*)0x7fff001ff010 = v12311;

    // 0x142688a91: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001ff038 = v12328;

    // 0x142688a9d: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001ff02f = t492;
    *(uint8_t*)0x7fff001ff02e = t493;
    *(uint8_t*)0x7fff001ff02d = t494;
    *(uint8_t*)0x7fff001ff02c = t495;
    *(uint8_t*)0x7fff001ff02b = t496;
    *(uint8_t*)0x7fff001ff02a = t497;
    *(uint8_t*)0x7fff001ff029 = t498;
    *(uint64_t*)0x7fff001ff028 = v12341;

    // 0x142688aa9: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint64_t*)0x7fff001fef90 = v12354;

    // 0x142688ab8: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001ff040 = v12367;

    // 0x142688ac4: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001ff007 = 0x0;
    *(uint8_t*)0x7fff001ff006 = 0x0;
    *(uint8_t*)0x7fff001ff005 = 0x0;
    *(uint8_t*)0x7fff001ff004 = 0x0;
    *(uint8_t*)0x7fff001ff003 = 0x0;
    *(uint8_t*)0x7fff001ff002 = 0x0;
    *(uint8_t*)0x7fff001ff001 = 0x0;
    *(uint64_t*)0x7fff001ff000 = v12380;

    // 0x142688ad0: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v12393;

    // 0x142688b54: mov qword ptr [rbp - 0x98], r14
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint64_t*)0x7fff001fefc8 = v12454;

    // 0x142688b80: mov qword ptr [rbp - 0xa0], rbx
    *(uint8_t*)0x7fff001fefc7 = 0xf7;
    *(uint8_t*)0x7fff001fefc6 = 0x24;
    *(uint8_t*)0x7fff001fefc5 = 0xaf;
    *(uint8_t*)0x7fff001fefc4 = 0x5f;
    *(uint8_t*)0x7fff001fefc3 = 0x9;
    *(uint8_t*)0x7fff001fefc2 = 0x9f;
    *(uint8_t*)0x7fff001fefc1 = 0x45;
    *(uint64_t*)0x7fff001fefc0 = v12499;

    // 0x142688bdb: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xaa8a4682895584f1;

    // 0x142688c48: mov qword ptr [rbp - 0x70], r15
    *(uint8_t*)0x7fff001feff7 = 0x77;
    *(uint8_t*)0x7fff001feff6 = 0x2a;
    *(uint8_t*)0x7fff001feff5 = 0x37;
    *(uint8_t*)0x7fff001feff4 = 0x59;
    *(uint8_t*)0x7fff001feff3 = 0x7c;
    *(uint8_t*)0x7fff001feff2 = 0x60;
    *(uint8_t*)0x7fff001feff1 = 0x10;
    *(uint64_t*)0x7fff001feff0 = v12191;

    // 0x142688c5c: mov qword ptr [rbp - 0x30], rdi
    *(uint64_t*)0x7fff001ff030 = v12720;

    // 0x142688c7c: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001ff050 = v12897;

    // 0x142688c94: mov qword ptr [rbp - 0xb8], r12
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x7f;
    *(uint8_t*)0x7fff001fefac = 0xff;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x1f;
    *(uint8_t*)0x7fff001fefa9 = 0xf0;
    *(uint64_t*)0x7fff001fefa8 = v12045;

    // 0x142688d98: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001ff050 = v13220;

    // 0x142688da3: mov qword ptr [rbp - 0xa8], r15
    *(uint8_t*)0x7fff001fefbf = 0xce;
    *(uint8_t*)0x7fff001fefbe = 0x7d;
    *(uint8_t*)0x7fff001fefbd = 0xd2;
    *(uint8_t*)0x7fff001fefbc = 0xc5;
    *(uint8_t*)0x7fff001fefbb = 0xd7;
    *(uint8_t*)0x7fff001fefba = 0xc1;
    *(uint8_t*)0x7fff001fefb9 = 0xde;
    *(uint64_t*)0x7fff001fefb8 = v13239;

    // 0x142688df0: mov qword ptr [r13 + r8], rcx
    *(uint64_t*)0x7fff001fef88 = v13325;

    // 0x142688e09: cmp r11, rax
    *(bytes<0>*)<sym> = 0x70d3def644c718ce;

    // 0x142688e10: mov qword ptr [r9 + r8], rax
    *(uint64_t*)0x7fff001fef88 = v13366;

    // 0x142688e1e: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001ff047 = 0x0;
    *(uint8_t*)0x7fff001ff046 = 0x0;
    *(uint8_t*)0x7fff001ff045 = 0x0;
    *(uint8_t*)0x7fff001ff044 = 0x0;
    *(uint8_t*)0x7fff001ff043 = 0x0;
    *(uint8_t*)0x7fff001ff042 = 0x0;
    *(uint8_t*)0x7fff001ff041 = 0x0;
    *(uint64_t*)0x7fff001ff040 = v13383;

    // 0x142688e34: cmp r15, rax
    *(bytes<0>*)<sym> = 0x3120c579237d2349;

    // 0x142688e37: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001ff05e = 0x0;

    // 0x142688e47: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x3120c579237d234a;

    // 0x142688e4e: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v13438;

    // 0x142688e8c: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001ff057 = 0x0;
    *(uint8_t*)0x7fff001ff056 = 0x0;
    *(uint8_t*)0x7fff001ff055 = 0x0;
    *(uint8_t*)0x7fff001ff054 = 0x0;
    *(uint8_t*)0x7fff001ff053 = 0x0;
    *(uint8_t*)0x7fff001ff052 = 0x0;
    *(uint8_t*)0x7fff001ff051 = 0x0;
    *(uint64_t*)0x7fff001ff050 = v13499;

    // 0x142688e90: mov qword ptr [r14 + rcx], r12
    *(uint8_t*)0x7fff001fef8f = 0x9f;
    *(uint8_t*)0x7fff001fef8e = 0x52;
    *(uint8_t*)0x7fff001fef8d = 0xc;
    *(uint8_t*)0x7fff001fef8c = 0x6a;
    *(uint8_t*)0x7fff001fef8b = 0xfa;
    *(uint8_t*)0x7fff001fef8a = 0x19;
    *(uint8_t*)0x7fff001fef89 = 0x7a;
    *(uint64_t*)0x7fff001fef88 = v12958;

    // 0x142688eff: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fefdf = 0xb4;
    *(uint8_t*)0x7fff001fefde = 0x36;
    *(uint8_t*)0x7fff001fefdd = 0x86;
    *(uint8_t*)0x7fff001fefdc = 0xcb;
    *(uint8_t*)0x7fff001fefdb = 0x4d;
    *(uint8_t*)0x7fff001fefda = 0xfc;
    *(uint8_t*)0x7fff001fefd9 = 0x1b;
    *(uint64_t*)0x7fff001fefd8 = v13634;

    // 0x142688f42: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001fefd7 = 0x3c;
    *(uint8_t*)0x7fff001fefd6 = 0xde;
    *(uint8_t*)0x7fff001fefd5 = 0x1f;
    *(uint8_t*)0x7fff001fefd4 = 0x6d;
    *(uint8_t*)0x7fff001fefd3 = 0x74;
    *(uint8_t*)0x7fff001fefd2 = 0x93;
    *(uint8_t*)0x7fff001fefd1 = 0x28;
    *(uint64_t*)0x7fff001fefd0 = v13714;

    // 0x142688f65: mov dword ptr [rbp - 0x3c], edi
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x0;
    *(uint8_t*)0x7fff001ff024 = 0x1;
    *(uint32_t*)0x7fff001ff024 = 0x1;

    // 0x142688f80: mov qword ptr [rbp - 0x80], rdi
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x0;
    *(uint8_t*)0x7fff001fefe4 = 0x0;
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x0;
    *(uint8_t*)0x7fff001fefe1 = 0x0;
    *(uint64_t*)0x7fff001fefe0 = v13793;

    // 0x142688fbe: mov qword ptr [rbp - 0x48], rbx
    *(uint8_t*)0x7fff001ff01f = 0x0;
    *(uint8_t*)0x7fff001ff01e = 0x0;
    *(uint8_t*)0x7fff001ff01d = 0x0;
    *(uint8_t*)0x7fff001ff01c = 0x0;
    *(uint8_t*)0x7fff001ff01b = 0x0;
    *(uint8_t*)0x7fff001ff01a = 0x0;
    *(uint8_t*)0x7fff001ff019 = 0x0;
    *(uint64_t*)0x7fff001ff018 = v13875;

    // 0x142689097: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001ff05f = 0x12;

    // 0x1426890b1: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x0;
    *(uint8_t*)0x7fff001fefeb = 0x0;
    *(uint8_t*)0x7fff001fefea = 0x0;
    *(uint8_t*)0x7fff001fefe9 = 0x0;
    *(uint64_t*)0x7fff001fefe8 = v14174;

    // 0x142689101: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x5db77d88b6383cd;

    // 0x1426891c5: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001ff04f = 0x9c;
    *(uint8_t*)0x7fff001ff04e = 0x3d;
    *(uint8_t*)0x7fff001ff04d = 0x6d;
    *(uint8_t*)0x7fff001ff04c = 0xf4;
    *(uint8_t*)0x7fff001ff04b = 0x17;
    *(uint8_t*)0x7fff001ff04a = 0x74;
    *(uint8_t*)0x7fff001ff049 = 0x17;
    *(uint64_t*)0x7fff001ff048 = v14522;

    // 0x1426891ed: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001ff03f = 0x0;
    *(uint8_t*)0x7fff001ff03e = 0x0;
    *(uint8_t*)0x7fff001ff03d = 0x0;
    *(uint8_t*)0x7fff001ff03c = 0x0;
    *(uint8_t*)0x7fff001ff03b = 0x0;
    *(uint8_t*)0x7fff001ff03a = 0x0;
    *(uint8_t*)0x7fff001ff039 = 0x0;
    *(uint64_t*)0x7fff001ff038 = v14564;

    // 0x14268924c: mov qword ptr [rbp - 0x30], r13
    *(uint8_t*)0x7fff001ff037 = 0x0;
    *(uint8_t*)0x7fff001ff036 = 0x0;
    *(uint8_t*)0x7fff001ff035 = 0x0;
    *(uint8_t*)0x7fff001ff034 = 0x0;
    *(uint8_t*)0x7fff001ff033 = 0x0;
    *(uint8_t*)0x7fff001ff032 = 0x0;
    *(uint8_t*)0x7fff001ff031 = 0x0;
    *(uint64_t*)0x7fff001ff030 = v14421;

    // 0x1426892e1: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001ff02f = t499;
    *(uint8_t*)0x7fff001ff02e = t500;
    *(uint8_t*)0x7fff001ff02d = t501;
    *(uint8_t*)0x7fff001ff02c = t502;
    *(uint8_t*)0x7fff001ff02b = t503;
    *(uint8_t*)0x7fff001ff02a = t504;
    *(uint8_t*)0x7fff001ff029 = t505;
    *(uint64_t*)0x7fff001ff028 = v14856;

    // 0x1426892ff: mov qword ptr [r15], rsi
    *(uint8_t*)0x7fff001ff07f = 0x9c;
    *(uint8_t*)0x7fff001ff07e = 0x3d;
    *(uint8_t*)0x7fff001ff07d = 0x6d;
    *(uint8_t*)0x7fff001ff07c = 0xf4;
    *(uint8_t*)0x7fff001ff07b = 0x17;
    *(uint8_t*)0x7fff001ff07a = 0x74;
    *(uint8_t*)0x7fff001ff079 = 0x17;
    *(uint64_t*)0x7fff001ff078 = v14522;

    // 0x142689302: mov qword ptr [r15 + 8], r9
    *(uint8_t*)0x7fff001ff087 = t506;
    *(uint8_t*)0x7fff001ff086 = t507;
    *(uint8_t*)0x7fff001ff085 = t508;
    *(uint8_t*)0x7fff001ff084 = t509;
    *(uint8_t*)0x7fff001ff083 = t510;
    *(uint8_t*)0x7fff001ff082 = t511;
    *(uint8_t*)0x7fff001ff081 = t512;
    *(uint64_t*)0x7fff001ff080 = v14688;

    // 0x142689306: mov qword ptr [r15 + 0x88], rcx
    *(uint8_t*)0x7fff001ff107 = 0x0;
    *(uint8_t*)0x7fff001ff106 = 0x0;
    *(uint8_t*)0x7fff001ff105 = 0x0;
    *(uint8_t*)0x7fff001ff104 = 0x0;
    *(uint8_t*)0x7fff001ff103 = 0x0;
    *(uint8_t*)0x7fff001ff102 = 0x0;
    *(uint8_t*)0x7fff001ff101 = 0x0;
    *(uint64_t*)0x7fff001ff100 = v14839;

    // 0x142689380: mov qword ptr [r15 + 0x100], rcx
    *(uint8_t*)0x7fff001ff17f = 0x0;
    *(uint8_t*)0x7fff001ff17e = 0x0;
    *(uint8_t*)0x7fff001ff17d = 0x0;
    *(uint8_t*)0x7fff001ff17c = 0x0;
    *(uint8_t*)0x7fff001ff17b = 0x0;
    *(uint8_t*)0x7fff001ff17a = 0x0;
    *(uint8_t*)0x7fff001ff179 = 0x0;
    *(uint64_t*)0x7fff001ff178 = v15031;

    // 0x1426893c6: mov qword ptr [r15 + 0x128], rcx
    *(uint8_t*)0x7fff001ff1a7 = 0x0;
    *(uint8_t*)0x7fff001ff1a6 = 0x0;
    *(uint8_t*)0x7fff001ff1a5 = 0x0;
    *(uint8_t*)0x7fff001ff1a4 = 0x0;
    *(uint8_t*)0x7fff001ff1a3 = 0x0;
    *(uint8_t*)0x7fff001ff1a2 = 0x0;
    *(uint8_t*)0x7fff001ff1a1 = 0x0;
    *(uint64_t*)0x7fff001ff1a0 = v15119;

    // 0x14268940a: mov qword ptr [r15 + 0x158], rcx
    *(uint8_t*)0x7fff001ff1d7 = 0x0;
    *(uint8_t*)0x7fff001ff1d6 = 0x0;
    *(uint8_t*)0x7fff001ff1d5 = 0x0;
    *(uint8_t*)0x7fff001ff1d4 = 0x0;
    *(uint8_t*)0x7fff001ff1d3 = 0x0;
    *(uint8_t*)0x7fff001ff1d2 = 0x0;
    *(uint8_t*)0x7fff001ff1d1 = 0x0;
    *(uint64_t*)0x7fff001ff1d0 = v15207;

    // 0x142689436: mov qword ptr [r15 + 0x198], rdi
    *(uint8_t*)0x7fff001ff217 = 0x5d;
    *(uint8_t*)0x7fff001ff216 = 0x7b;
    *(uint8_t*)0x7fff001ff215 = 0xfe;
    *(uint8_t*)0x7fff001ff214 = 0x92;
    *(uint8_t*)0x7fff001ff213 = 0x51;
    *(uint8_t*)0x7fff001ff212 = 0x59;
    *(uint8_t*)0x7fff001ff211 = 0x13;
    *(uint64_t*)0x7fff001ff210 = v15258;

    // 0x14046e2cd: call 0x14038d18e
    *(uint8_t*)0x7fff001ff077 = 0x0;
    *(uint8_t*)0x7fff001ff076 = 0x0;
    *(uint8_t*)0x7fff001ff075 = 0x0;
    *(uint8_t*)0x7fff001ff074 = 0x1;
    *(uint8_t*)0x7fff001ff073 = 0x40;
    *(uint8_t*)0x7fff001ff072 = 0x46;
    *(uint8_t*)0x7fff001ff071 = 0xe2;
    *(uint64_t*)0x7fff001ff070 = 0x14046e2d2;
```
