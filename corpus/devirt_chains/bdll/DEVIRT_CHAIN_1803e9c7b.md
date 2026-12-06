# Devirtualized pseudocode — chain bdll_1803e9c7b

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803e9c7b` |
| seed | `0xcd674098ddec1588` |
| insns_emulated | `3734` |
| expected_insns | `1033` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x256026c44e20e0fa` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1014 |
| raw mem_writes | 6506 |
| stmts after lifting | 2412 |
| constant-only writes before fold | 1147 |
| constant-only writes after fold  | 1147 |
| byte-stores coalesced | 128 |
| stmts killed by DCE | 628 |
| CSE duplicate RHS avoided | 101 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.58 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x256026c44e20e0fc
```

## CSE common sub-expressions

```
    t1 = (v3693 >> 0x24)
    t2 = (0x10 + v3043)
    t3 = (v3702 & v3704)
    t4 = zext<?>(v3721)
    t5 = zext<?>(v3724)
    t6 = (v3725 << 0x24)
    t7 = (v3706 - v3616)
    t8 = (v3740 + v3733)
    t9 = (v3982 ^ v3978)
   t10 = (v3984 * v3978)
   t11 = (v3995 >> 0x3c)
   t12 = (v4004 >> 0x20)
   t13 = (v4006 >> (zext<64>(extract<7:0>(v3997)) & 0x3f))
   t14 = (v4013 ^ v3991)
   t15 = (v4032 * v3978)
   t16 = (v4047 ^ v4045)
   t17 = (v4049 * v4045)
   t18 = (v4060 >> 0x3c)
   t19 = (v4069 >> 0x20)
   t20 = (v4071 >> (zext<64>(extract<7:0>(v4062)) & 0x3f))
   t21 = (v4078 ^ v4056)
   t22 = (v4094 ^ v4092)
   t23 = (v4096 * v4092)
   t24 = (v4107 >> 0x3c)
   t25 = (v4116 >> 0x20)
   t26 = (v4118 >> (zext<64>(extract<7:0>(v4109)) & 0x3f))
   t27 = (v4085 * v4045)
   t28 = (v4125 ^ v4103)
   t29 = (v4136 * v4092)
   t30 = (v4043 ^ v4132)
   t31 = (v4180 + v4162)
   t32 = (v4143 ^ v4132)
   t33 = (v4197 ^ v4190)
   t34 = concat(0x0, ((v4211 == 0) ? 0x1 : 0x0))
   t35 = (v4228 ^ v4226)
   t36 = (v4230 * v4226)
   t37 = (v4241 >> 0x3c)
   t38 = (v4250 >> 0x20)
   t39 = (v4252 >> (zext<64>(extract<7:0>(v4243)) & 0x3f))
   t40 = (v4259 ^ v4237)
   t41 = (v4266 * v4226)
   t42 = (v4273 ^ v4132)
   t43 = (v4284 ^ v4277)
   t44 = concat(0x0, ((v4298 == 0) ? 0x1 : 0x0))
   t45 = (v4293 | v4206)
   t46 = concat(0x0, ((v4325 == 1) ? 0x1 : 0x0))
   t47 = (v4331 ^ v4329)
   t48 = (v4333 * v4329)
   t49 = (v4344 >> 0x3c)
   t50 = (v4353 >> 0x20)
   t51 = (v4355 >> (zext<64>(extract<7:0>(v4346)) & 0x3f))
   t52 = (v4362 ^ v4340)
   t53 = (v4369 * v4329)
   t54 = (v4376 ^ v4132)
   t55 = concat(0x0, ((v4402 == 0) ? 0x1 : 0x0))
   t56 = concat(0x0, ((v4402 == 1) ? 0x1 : 0x0))
   t57 = zext<?>(v4421)
   t58 = (v4182 * v4429)
   t59 = (v4653 - v4629)
   t60 = (v4663 + v4629)
   t61 = (v4828 - v4835)
   t62 = (v4851 + v4843)
   t63 = (v4892 ^ v4888)
   t64 = (v4894 * v4888)
   t65 = (v4905 >> 0x3c)
   t66 = (v4914 >> 0x20)
   t67 = (v4916 >> (zext<64>(extract<7:0>(v4907)) & 0x3f))
   t68 = (v4923 ^ v4901)
   t69 = (v4938 * v4888)
   t70 = (v4951 ^ v4949)
   t71 = (v4953 * v4949)
   t72 = (v4964 >> 0x3c)
   t73 = (v4973 >> 0x20)
   t74 = (v4975 >> (zext<64>(extract<7:0>(v4966)) & 0x3f))
   t75 = (v4982 ^ v4960)
   t76 = (v4989 * v4949)
   t77 = (v4945 ^ v4996)
   t78 = (v5009 ^ v5007)
   t79 = (v5011 * v5007)
   t80 = (v5022 >> 0x3c)
   t81 = (v5031 >> 0x20)
   t82 = (v5033 >> (zext<64>(extract<7:0>(v5024)) & 0x3f))
   t83 = (v5047 ^ v5000)
   t84 = (v5040 ^ v5018)
   t85 = (v5056 * v5007)
   t86 = (v5063 ^ v4996)
   t87 = (v5074 ^ v5067)
   t88 = -(v5092)
   t89 = (v5102 - v4930)
   t90 = (v5076 | v5049)
   t91 = concat(0x4ba209, ((v5134 == 1) ? 0x1 : 0x0))
   t92 = (v5140 ^ v5138)
   t93 = (v5142 * v5138)
   t94 = (v5153 >> 0x3c)
   t95 = (v5162 >> 0x20)
   t96 = (v5164 >> (zext<64>(extract<7:0>(v5155)) & 0x3f))
   t97 = (v5171 ^ v5149)
   t98 = (v5193 * v5138)
   t99 = (v5200 ^ v4996)
  t100 = concat(0x0, ((v5226 == 1) ? 0x1 : 0x0))
  t101 = (v4890 ^ v5254)
  t102 = (v5256 * v5254)
  t103 = (v5267 >> 0x3c)
  t104 = (v5276 >> 0x20)
  t105 = (v5278 >> (zext<64>(extract<7:0>(v5269)) & 0x3f))
  t106 = (v5285 ^ v5263)
  t107 = (v5292 * v5254)
  t108 = (v5299 ^ v4996)
  t109 = (v5310 + v5303)
  t110 = (v5312 + v5322)
  t111 = (v5400 + v5350)
  t112 = (v5749 + v5322)
  t113 = (v5780 + v5772)
  t114 = (v4930 + v2794)
  t115 = (v5814 + v5806)
  t116 = (v5849 | v4404)
  t117 = (v5858 | v5851)
  t118 = (v5880 * v5882)
  t119 = (v5908 | v5860)
  t120 = (v5928 * v5882)
  t121 = (v5936 * v5934)
  t122 = (v5938 + v5884)
  t123 = (v5930 * v5878)
  t124 = zext<?>(v5958)
  t125 = zext<?>(v5961)
  t126 = zext<?>(v5969)
  t127 = zext<?>(v5974)
  t128 = zext<?>(v5982)
  t129 = zext<?>(v5991)
  t130 = zext<?>(v5994)
  t131 = zext<?>(v6005)
  t132 = (v6013 * v5882)
  t133 = concat(0x0, ((v6028 == 1) ? 0x1 : 0x0))
  t134 = concat(0x0, (((~(v6045) & ~(v6049)) == 1) ? 0x1 : 0x0))
  t135 = zext<?>(v6053)
  t136 = zext<?>(v6056)
  t137 = (v6065 << 0x16)
  t138 = (v6006 | v6067)
  t139 = zext<?>(v6081)
  t140 = zext<?>(v6084)
  t141 = zext<?>(v6099)
  t142 = zext<?>(v6102)
  t143 = concat(0x0, ((v6109 == 1) ? 0x1 : 0x0))
  t144 = zext<?>(v6113)
  t145 = concat(0x0, (((~(v6130) & ~(v6134)) == 1) ? 0x1 : 0x0))
  t146 = zext<?>(v6162)
  t147 = concat(0x0, ((v6169 == 1) ? 0x1 : 0x0))
  t148 = zext<?>(v6173)
  t149 = zext<?>(v6181)
  t150 = zext<?>(v6189)
  t151 = (v6198 & v6074)
  t152 = (v6190 << 0x2c)
  t153 = (v6200 + v6207)
  t154 = (v5882 * v5934)
  t155 = (v6015 + v5950)
  t156 = (v6214 + v6226)
  t157 = (v6248 + v6222)
  t158 = (v6264 + 0x18)
  t159 = (v6266 & v6274)
  t160 = zext<?>(v6321)
  t161 = (v6322 << 0x24)
  t162 = (v6330 + v6276)
  t163 = (v6337 + v6226)
  t164 = (v6397 & v6399)
  t165 = (v6401 + v6401)
  t166 = (v6416 + v6399)
  t167 = (v6418 - v6408)
  t168 = (v6438 & v6436)
  t169 = (v6426 & v6436)
  t170 = (v6454 >> 0x26)
  t171 = (v6463 >> 0x25)
  t172 = zext<?>(v6472)
  t173 = zext<?>(v6488)
  t174 = (v6428 & v6436)
  t175 = zext<?>(v6512)
  t176 = zext<?>(v6545)
  t177 = (v6546 << 0x26)
  t178 = (v6554 | v6497)
  t179 = (v6727 - v6399)
  t180 = (v6759 | v6766)
  t181 = (v6775 * v6729)
  t182 = (v6782 + v6399)
  t183 = (v6805 - v6561)
  t184 = (v6815 - v6725)
  t185 = (v6825 * v6748)
  t186 = (v6766 | v6831)
  t187 = (v6837 | v6831)
  t188 = (v6889 * v6831)
  t189 = (v6895 * v6831)
  t190 = (v6831 * v6807)
  t191 = (v6561 + v6901)
  t192 = (v6913 - v6905)
  t193 = (v6901 + v6923)
  t194 = (v6807 - v6927)
  t195 = (v6725 + v6827)
  t196 = (v6962 - v6943)
  t197 = (v6827 + v6972)
  t198 = (v6817 - v6976)
  t199 = (v7003 + v6897)
  t200 = (v6897 - v7013)
  t201 = (v7082 + v7074)
  t202 = (v7111 - v6905)
  t203 = (v7113 - v6923)
  t204 = (v6923 + v6905)
  t205 = (v7163 - v6905)
  t206 = (v7165 + v7177)
  t207 = (v7184 - v6923)
  t208 = (v7238 + v7230)
  t209 = (v7277 - v7284)
  t210 = (v7286 - v6972)
  t211 = (v7310 + v7302)
  t212 = (v7284 + v6972)
  t213 = (v7350 - v7328)
  t214 = (v7352 - v6972)
  t215 = (v7431 * v7433)
  t216 = (v7439 * v7433)
  t217 = (v7447 * v7445)
  t218 = (v7449 + v7435)
  t219 = (v7441 * v7429)
  t220 = (v7465 * v7433)
  t221 = (v7488 >> 0xb)
  t222 = (v7433 * v7445)
  t223 = (v7467 + v7490)
  t224 = (v7501 + v7461)
  t225 = (v7497 + v7461)
  t226 = (v5860 | v6837)
  t227 = (v7549 * v7556)
  t228 = (v7562 * v7558)
  t229 = (v7558 * v7574)
  t230 = (v7576 + v7570)
  t231 = (v7604 * v7594)
  t232 = (v7611 + v7592)
  t233 = (v7617 - v7611)
  t234 = (v7656 * v7658)
  t235 = (v7564 + v7720)
  t236 = (v7751 - v7753)
  t237 = (v7490 - v7753)
  t238 = (v7755 + v7771)
  t239 = (v7781 * v7773)
  t240 = (v7763 - v7783)
  t241 = (v7787 + v7771)
  t242 = (v7773 - v7783)
  t243 = (v7783 + v6653)
  t244 = (v7904 + v4162)
  t245 = (v7948 + v7940)
  t246 = (v7970 + v7962)
  t247 = (v7992 + v7984)
  t248 = (v6891 + v2833)
  t249 = (v8006 + v7013)
  t250 = (v8054 + v8046)
  t251 = (v8056 + v5828)
  t252 = (v8114 * v8248)
  t253 = (v8254 >> 0x20)
  t254 = (v8263 >> 0x3c)
  t255 = (v8256 >> (zext<64>(extract<7:0>(v8265)) & 0x3f))
  t256 = (v8272 ^ v8250)
  t257 = (v8279 * v8248)
  t258 = (v8286 ^ v8244)
  t259 = (v8297 * v8290)
  t260 = -(v8299)
  t261 = (v8315 * v8290)
  t262 = -(v8317)
  t263 = (v8333 * v8290)
  t264 = -(v8335)
  t265 = (v8351 * v8290)
  t266 = (v8357 ^ v8244)
  t267 = (v8359 ^ v8353)
  t268 = (v8373 * v8290)
  t269 = (v8379 - v8375)
  t270 = extract<63:56>(v2059)
  t271 = extract<55:48>(v2059)
  t272 = extract<47:40>(v2059)
  t273 = extract<39:32>(v2059)
  t274 = extract<31:24>(v2059)
  t275 = extract<23:16>(v2059)
  t276 = extract<15:8>(v2059)
  t277 = extract<63:56>(v2050)
  t278 = extract<55:48>(v2050)
  t279 = extract<47:40>(v2050)
  t280 = extract<39:32>(v2050)
  t281 = extract<31:24>(v2050)
  t282 = extract<23:16>(v2050)
  t283 = extract<15:8>(v2050)
  t284 = extract<63:56>(v2056)
  t285 = extract<55:48>(v2056)
  t286 = extract<47:40>(v2056)
  t287 = extract<39:32>(v2056)
  t288 = extract<31:24>(v2056)
  t289 = extract<23:16>(v2056)
  t290 = extract<15:8>(v2056)
  t291 = extract<63:56>(v2048)
  t292 = extract<55:48>(v2048)
  t293 = extract<47:40>(v2048)
  t294 = extract<39:32>(v2048)
  t295 = extract<31:24>(v2048)
  t296 = extract<23:16>(v2048)
  t297 = extract<15:8>(v2048)
  t298 = extract<63:56>(v2049)
  t299 = extract<55:48>(v2049)
  t300 = extract<47:40>(v2049)
  t301 = extract<39:32>(v2049)
  t302 = extract<31:24>(v2049)
  t303 = extract<23:16>(v2049)
  t304 = extract<15:8>(v2049)
  t305 = extract<63:56>(v2055)
  t306 = extract<55:48>(v2055)
  t307 = extract<47:40>(v2055)
  t308 = extract<39:32>(v2055)
  t309 = extract<31:24>(v2055)
  t310 = extract<23:16>(v2055)
  t311 = extract<15:8>(v2055)
  t312 = extract<63:56>(v2054)
  t313 = extract<55:48>(v2054)
  t314 = extract<47:40>(v2054)
  t315 = extract<39:32>(v2054)
  t316 = extract<31:24>(v2054)
  t317 = extract<23:16>(v2054)
  t318 = extract<15:8>(v2054)
  t319 = extract<63:56>(v2051)
  t320 = extract<55:48>(v2051)
  t321 = extract<47:40>(v2051)
  t322 = extract<39:32>(v2051)
  t323 = extract<31:24>(v2051)
  t324 = extract<23:16>(v2051)
  t325 = extract<15:8>(v2051)
  t326 = extract<63:56>(v2247)
  t327 = extract<55:48>(v2247)
  t328 = extract<47:40>(v2247)
  t329 = extract<39:32>(v2247)
  t330 = extract<31:24>(v2247)
  t331 = extract<23:16>(v2247)
  t332 = extract<15:8>(v2247)
  t333 = extract<63:56>(v2058)
  t334 = extract<55:48>(v2058)
  t335 = extract<47:40>(v2058)
  t336 = extract<39:32>(v2058)
  t337 = extract<31:24>(v2058)
  t338 = extract<23:16>(v2058)
  t339 = extract<15:8>(v2058)
  t340 = extract<63:56>(v2053)
  t341 = extract<55:48>(v2053)
  t342 = extract<47:40>(v2053)
  t343 = extract<39:32>(v2053)
  t344 = extract<31:24>(v2053)
  t345 = extract<23:16>(v2053)
  t346 = extract<15:8>(v2053)
  t347 = extract<63:56>(v2057)
  t348 = extract<55:48>(v2057)
  t349 = extract<47:40>(v2057)
  t350 = extract<39:32>(v2057)
  t351 = extract<31:24>(v2057)
  t352 = extract<23:16>(v2057)
  t353 = extract<15:8>(v2057)
  t354 = extract<63:56>(v2807)
  t355 = extract<55:48>(v2807)
  t356 = extract<47:40>(v2807)
  t357 = extract<39:32>(v2807)
  t358 = extract<31:24>(v2807)
  t359 = extract<23:16>(v2807)
  t360 = extract<15:8>(v2807)
  t361 = extract<63:56>(v2820)
  t362 = extract<55:48>(v2820)
  t363 = extract<47:40>(v2820)
  t364 = extract<39:32>(v2820)
  t365 = extract<31:24>(v2820)
  t366 = extract<23:16>(v2820)
  t367 = extract<15:8>(v2820)
  t368 = extract<63:56>(v2908)
  t369 = extract<55:48>(v2908)
  t370 = extract<47:40>(v2908)
  t371 = extract<39:32>(v2908)
  t372 = extract<31:24>(v2908)
  t373 = extract<23:16>(v2908)
  t374 = extract<15:8>(v2908)
  t375 = extract<63:56>(v2952)
  t376 = extract<55:48>(v2952)
  t377 = extract<47:40>(v2952)
  t378 = extract<39:32>(v2952)
  t379 = extract<31:24>(v2952)
  t380 = extract<23:16>(v2952)
  t381 = extract<15:8>(v2952)
  t382 = extract<63:56>(v2965)
  t383 = extract<55:48>(v2965)
  t384 = extract<47:40>(v2965)
  t385 = extract<39:32>(v2965)
  t386 = extract<31:24>(v2965)
  t387 = extract<23:16>(v2965)
  t388 = extract<15:8>(v2965)
  t389 = extract<63:56>(v2978)
  t390 = extract<55:48>(v2978)
  t391 = extract<47:40>(v2978)
  t392 = extract<39:32>(v2978)
  t393 = extract<31:24>(v2978)
  t394 = extract<23:16>(v2978)
  t395 = extract<15:8>(v2978)
  t396 = extract<63:56>(v2991)
  t397 = extract<55:48>(v2991)
  t398 = extract<47:40>(v2991)
  t399 = extract<39:32>(v2991)
  t400 = extract<31:24>(v2991)
  t401 = extract<23:16>(v2991)
  t402 = extract<15:8>(v2991)
  t403 = extract<63:56>(v3004)
  t404 = extract<55:48>(v3004)
  t405 = extract<47:40>(v3004)
  t406 = extract<39:32>(v3004)
  t407 = extract<31:24>(v3004)
  t408 = extract<23:16>(v3004)
  t409 = extract<15:8>(v3004)
  t410 = extract<63:56>(v3030)
  t411 = extract<55:48>(v3030)
  t412 = extract<47:40>(v3030)
  t413 = extract<39:32>(v3030)
  t414 = extract<31:24>(v3030)
  t415 = extract<23:16>(v3030)
  t416 = extract<15:8>(v3030)
  t417 = extract<63:56>(v3058)
  t418 = extract<55:48>(v3058)
  t419 = extract<47:40>(v3058)
  t420 = extract<39:32>(v3058)
  t421 = extract<31:24>(v3058)
  t422 = extract<23:16>(v3058)
  t423 = extract<15:8>(v3058)
  t424 = extract<63:56>(v3043)
  t425 = extract<55:48>(v3043)
  t426 = extract<47:40>(v3043)
  t427 = extract<39:32>(v3043)
  t428 = extract<31:24>(v3043)
  t429 = extract<23:16>(v3043)
  t430 = extract<15:8>(v3043)
  t431 = (v3706 - 0x10)
  t432 = extract<31:0>(v3695)
  t433 = (v3721 + zext<?>(v3715))
  t434 = extract<63:56>(v4162)
  t435 = extract<55:48>(v4162)
  t436 = extract<47:40>(v4162)
  t437 = extract<39:32>(v4162)
  t438 = extract<31:24>(v4162)
  t439 = extract<23:16>(v4162)
  t440 = extract<15:8>(v4162)
  t441 = (v4380 - v4387)
  t442 = (extract<31:0>(v4419) & extract<31:0>(v4327))
  t443 = extract<63:56>(v4422)
  t444 = extract<55:48>(v4422)
  t445 = extract<47:40>(v4422)
  t446 = extract<39:32>(v4422)
  t447 = extract<31:24>(v4421)
  t448 = extract<23:16>(v4421)
  t449 = extract<15:8>(v4421)
  t450 = (v5211 - v5218)
  t451 = extract<63:56>(v5828)
  t452 = extract<55:48>(v5828)
  t453 = extract<47:40>(v5828)
  t454 = extract<39:32>(v5828)
  t455 = extract<31:24>(v5828)
  t456 = extract<23:16>(v5828)
  t457 = extract<15:8>(v5828)
  t458 = extract<63:56>(v5860)
  t459 = extract<55:48>(v5860)
  t460 = extract<47:40>(v5860)
  t461 = extract<39:32>(v5860)
  t462 = extract<31:24>(v5860)
  t463 = extract<23:16>(v5860)
  t464 = extract<15:8>(v5860)
  t465 = extract<63:56>(v5910)
  t466 = extract<55:48>(v5910)
  t467 = extract<47:40>(v5910)
  t468 = extract<39:32>(v5910)
  t469 = extract<31:24>(v5910)
  t470 = extract<23:16>(v5910)
  t471 = extract<15:8>(v5910)
  t472 = extract<31:0>(v5956)
  t473 = (v5958 | 0x1ff)
  t474 = extract<31:0>((v5956 + v5954))
  t475 = (v5969 & 0x3fffff)
  t476 = -(v5961)
  t477 = extract<31:0>((v5956 + v5983))
  t478 = (v5991 + 0x1ff)
  t479 = (v5994 & 0x3fffff)
  t480 = (v5974 - 0x1ff)
  t481 = (v6005 - v5974)
  t482 = extract<31:0>(v6034)
  t483 = (v6053 - extract<31:0>(v6051))
  t484 = extract<31:0>(v6003)
  t485 = (v6081 >> 0x16)
  t486 = (v6099 + v6084)
  t487 = (extract<31:0>(v6111) & extract<31:0>(v6034))
  t488 = (v6056 - v6102)
  t489 = (v6084 + extract<31:0>(v6051))
  t490 = (extract<31:0>(v6171) & extract<31:0>(v6051))
  t491 = (v6173 | extract<31:0>(v6153))
  t492 = (v6113 - v6181)
  t493 = (v6276 - 0x18)
  t494 = (extract<31:0>(v3695) + zext<?>(v6315))
  t495 = (extract<31:0>(v6465) & 0x1ab5811)
  t496 = (v6447 - v6440)
  t497 = (extract<31:0>(v6456) + zext<?>(v6482))
  t498 = (v6447 - v6497)
  t499 = (v6488 - (v6472 + zext<?>(v6506)))
  t500 = extract<63:56>(v5836)
  t501 = extract<55:48>(v5836)
  t502 = extract<47:40>(v5836)
  t503 = extract<39:32>(v5836)
  t504 = extract<31:24>(v5836)
  t505 = extract<23:16>(v5836)
  t506 = extract<15:8>(v5836)
  t507 = extract<63:56>(v6389)
  t508 = extract<55:48>(v6389)
  t509 = extract<47:40>(v6389)
  t510 = extract<39:32>(v6389)
  t511 = extract<31:24>(v6389)
  t512 = extract<23:16>(v6389)
  t513 = extract<15:8>(v6389)
  t514 = (v6512 + 0x2d5ac08)
  t515 = extract<63:56>(v6786)
  t516 = extract<55:48>(v6786)
  t517 = extract<47:40>(v6786)
  t518 = extract<39:32>(v6786)
  t519 = extract<31:24>(v6786)
  t520 = extract<23:16>(v6786)
  t521 = extract<15:8>(v6786)
  t522 = extract<63:56>((v5860 | v6837))
  t523 = extract<55:48>((v5860 | v6837))
  t524 = extract<47:40>((v5860 | v6837))
  t525 = extract<39:32>((v5860 | v6837))
  t526 = extract<31:24>((v5860 | v6837))
  t527 = extract<23:16>((v5860 | v6837))
  t528 = extract<15:8>((v5860 | v6837))
  t529 = extract<63:56>(v6862)
  t530 = extract<55:48>(v6862)
  t531 = extract<47:40>(v6862)
  t532 = extract<39:32>(v6862)
  t533 = extract<31:24>(v6862)
  t534 = extract<23:16>(v6862)
  t535 = extract<15:8>(v6862)
  t536 = extract<63:56>(v6943)
  t537 = extract<55:48>(v6943)
  t538 = extract<47:40>(v6943)
  t539 = extract<39:32>(v6943)
  t540 = extract<31:24>(v6943)
  t541 = extract<23:16>(v6943)
  t542 = extract<15:8>(v6943)
  t543 = extract<63:56>(v6984)
  t544 = extract<55:48>(v6984)
  t545 = extract<47:40>(v6984)
  t546 = extract<39:32>(v6984)
  t547 = extract<31:24>(v6984)
  t548 = extract<23:16>(v6984)
  t549 = extract<15:8>(v6984)
  t550 = extract<63:56>(v7013)
  t551 = extract<55:48>(v7013)
  t552 = extract<47:40>(v7013)
  t553 = extract<39:32>(v7013)
  t554 = extract<31:24>(v7013)
  t555 = extract<23:16>(v7013)
  t556 = extract<15:8>(v7013)
  t557 = extract<63:56>(v7056)
  t558 = extract<55:48>(v7056)
  t559 = extract<47:40>(v7056)
  t560 = extract<39:32>(v7056)
  t561 = extract<31:24>(v7056)
  t562 = extract<23:16>(v7056)
  t563 = extract<15:8>(v7056)
  t564 = extract<63:56>(v7254)
  t565 = extract<55:48>(v7254)
  t566 = extract<47:40>(v7254)
  t567 = extract<39:32>(v7254)
  t568 = extract<31:24>(v7254)
  t569 = extract<23:16>(v7254)
  t570 = extract<15:8>(v7254)
  t571 = extract<63:56>(v7410)
  t572 = extract<55:48>(v7410)
  t573 = extract<47:40>(v7410)
  t574 = extract<39:32>(v7410)
  t575 = extract<31:24>(v7410)
  t576 = extract<23:16>(v7410)
  t577 = extract<15:8>(v7410)
  t578 = extract<63:56>(v7625)
  t579 = extract<55:48>(v7625)
  t580 = extract<47:40>(v7625)
  t581 = extract<39:32>(v7625)
  t582 = extract<31:24>(v7625)
  t583 = extract<23:16>(v7625)
  t584 = extract<15:8>(v7625)
  t585 = extract<63:56>(v7679)
  t586 = extract<55:48>(v7679)
  t587 = extract<47:40>(v7679)
  t588 = extract<39:32>(v7679)
  t589 = extract<31:24>(v7679)
  t590 = extract<23:16>(v7679)
  t591 = extract<15:8>(v7679)
  t592 = extract<63:56>(v7698)
  t593 = extract<55:48>(v7698)
  t594 = extract<47:40>(v7698)
  t595 = extract<39:32>(v7698)
  t596 = extract<31:24>(v7698)
  t597 = extract<23:16>(v7698)
  t598 = extract<15:8>(v7698)
  t599 = extract<63:56>(v7732)
  t600 = extract<55:48>(v7732)
  t601 = extract<47:40>(v7732)
  t602 = extract<39:32>(v7732)
  t603 = extract<31:24>(v7732)
  t604 = extract<23:16>(v7732)
  t605 = extract<15:8>(v7732)
  t606 = extract<63:56>(v7845)
  t607 = extract<55:48>(v7845)
  t608 = extract<47:40>(v7845)
  t609 = extract<39:32>(v7845)
  t610 = extract<31:24>(v7845)
  t611 = extract<23:16>(v7845)
  t612 = extract<15:8>(v7845)
  t613 = extract<63:56>(v7864)
  t614 = extract<55:48>(v7864)
  t615 = extract<47:40>(v7864)
  t616 = extract<39:32>(v7864)
  t617 = extract<31:24>(v7864)
  t618 = extract<23:16>(v7864)
  t619 = extract<15:8>(v7864)
  t620 = extract<63:56>(v7883)
  t621 = extract<55:48>(v7883)
  t622 = extract<47:40>(v7883)
  t623 = extract<39:32>(v7883)
  t624 = extract<31:24>(v7883)
  t625 = extract<23:16>(v7883)
  t626 = extract<15:8>(v7883)
  t627 = extract<63:56>(v7912)
  t628 = extract<55:48>(v7912)
  t629 = extract<47:40>(v7912)
  t630 = extract<39:32>(v7912)
  t631 = extract<31:24>(v7912)
  t632 = extract<23:16>(v7912)
  t633 = extract<15:8>(v7912)
  t634 = extract<63:56>(v8120)
  t635 = extract<55:48>(v8120)
  t636 = extract<47:40>(v8120)
  t637 = extract<39:32>(v8120)
  t638 = extract<31:24>(v8120)
  t639 = extract<23:16>(v8120)
  t640 = extract<15:8>(v8120)
  t641 = extract<63:56>(v8124)
  t642 = extract<55:48>(v8124)
  t643 = extract<47:40>(v8124)
  t644 = extract<39:32>(v8124)
  t645 = extract<31:24>(v8124)
  t646 = extract<23:16>(v8124)
  t647 = extract<15:8>(v8124)
  t648 = extract<63:56>(v8140)
  t649 = extract<55:48>(v8140)
  t650 = extract<47:40>(v8140)
  t651 = extract<39:32>(v8140)
  t652 = extract<31:24>(v8140)
  t653 = extract<23:16>(v8140)
  t654 = extract<15:8>(v8140)
  t655 = extract<63:56>(v8098)
  t656 = extract<55:48>(v8098)
  t657 = extract<47:40>(v8098)
  t658 = extract<39:32>(v8098)
  t659 = extract<31:24>(v8098)
  t660 = extract<23:16>(v8098)
  t661 = extract<15:8>(v8098)
  t662 = extract<63:56>(v8132)
  t663 = extract<55:48>(v8132)
  t664 = extract<47:40>(v8132)
  t665 = extract<39:32>(v8132)
  t666 = extract<31:24>(v8132)
  t667 = extract<23:16>(v8132)
  t668 = extract<15:8>(v8132)
  t669 = extract<7:0>(v8375)
  t670 = (0x2 * extract<7:0>(v8375))
  t671 = (0x3 * extract<7:0>(v8375))
  t672 = (0x4 * extract<7:0>(v8375))
  t673 = (0x5 * extract<7:0>(v8375))
  t674 = (0x6 * extract<7:0>(v8375))
  t675 = (0x7 * extract<7:0>(v8375))
  t676 = (0x8 * extract<7:0>(v8375))
  t677 = (0x9 * extract<7:0>(v8375))
  t678 = (0xa * extract<7:0>(v8375))
  t679 = (0xb * extract<7:0>(v8375))
  t680 = (0xc * extract<7:0>(v8375))
  t681 = (0xd * extract<7:0>(v8375))
  t682 = (0xe * extract<7:0>(v8375))
  t683 = (0xf * extract<7:0>(v8375))
  t684 = (0x10 * extract<7:0>(v8375))
  t685 = (0x11 * extract<7:0>(v8375))
  t686 = (0x12 * extract<7:0>(v8375))
  t687 = (0x13 * extract<7:0>(v8375))
  t688 = (0x14 * extract<7:0>(v8375))
  t689 = (0x15 * extract<7:0>(v8375))
  t690 = (0x16 * extract<7:0>(v8375))
  t691 = (0x17 * extract<7:0>(v8375))
  t692 = (0x18 * extract<7:0>(v8375))
  t693 = (0x19 * extract<7:0>(v8375))
  t694 = (0x1a * extract<7:0>(v8375))
  t695 = (0x1b * extract<7:0>(v8375))
  t696 = (0x1c * extract<7:0>(v8375))
  t697 = (0x1d * extract<7:0>(v8375))
  t698 = (0x1e * extract<7:0>(v8375))
  t699 = (0x1f * extract<7:0>(v8375))
  t700 = (0x20 * extract<7:0>(v8375))
  t701 = (0x21 * extract<7:0>(v8375))
  t702 = (0x22 * extract<7:0>(v8375))
  t703 = (0x23 * extract<7:0>(v8375))
  t704 = (0x24 * extract<7:0>(v8375))
  t705 = (0x25 * extract<7:0>(v8375))
  t706 = (0x26 * extract<7:0>(v8375))
  t707 = (0x27 * extract<7:0>(v8375))
  t708 = (0x28 * extract<7:0>(v8375))
  t709 = (0x29 * extract<7:0>(v8375))
  t710 = (0x2a * extract<7:0>(v8375))
  t711 = (0x2b * extract<7:0>(v8375))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1800e1959: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x18057fc33: mov rbp, rsp
    rbp = v2770;

    // 0x18057fc3d: mov r10, r12
    r10 = v2673;

    // 0x18057fc40: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x18057fc4b: mov rbx, qword ptr [r12 + 8]
    rbx = v2059;

    // 0x18057fc54: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x18057fc5d: mov rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x18057fc69: mov r14, qword ptr [r12 + 0xc0]
    r14 = v2398;

    // 0x18057fc71: mov r12, qword ptr [r12 + 0x198]
    r12 = v2731;

    // 0x18057fca4: mov rdx, rax
    rdx = v2880;

    // 0x18057fcb7: mov rdx, qword ptr [r10 + 0x78]
    rdx = v2048;

    // 0x18057fcbf: imul rsi, r8
    rsi = v2900;

    // 0x18057fcd0: mov rdx, qword ptr [r10 + 0x80]
    rdx = v2049;

    // 0x18057fcde: mov rsi, qword ptr [r10 + 0xa0]
    rsi = v2055;

    // 0x18057fce9: mov r15, qword ptr [r10 + 0xb8]
    r15 = v2054;

    // 0x18057fcf7: mov rdx, qword ptr [r10 + 0xc8]
    rdx = v2051;

    // 0x18057fd05: mov r13, qword ptr [r10 + 0xf0]
    r13 = v2247;

    // 0x18057fd1e: mov r9, qword ptr [r10 + 0x120]
    r9 = v2058;

    // 0x18057fd29: mov r11, qword ptr [r10 + 0x138]
    r11 = v2053;

    // 0x18057fd30: mov rdx, qword ptr [r10 + 0x170]
    rdx = v2411;

    // 0x18057fd3e: mov r10, qword ptr [r10 + 0x178]
    r10 = v2057;

    // 0x18057fd67: mov rdx, rax
    rdx = v2880;

    // 0x18057fd7a: imul rsi, r8
    rsi = v3105;

    // 0x18057fd9f: mov rdx, rax
    rdx = v2880;

    // 0x18057fdb2: imul rsi, r8
    rsi = v3167;

    // 0x18057fdd7: mov rdx, rax
    rdx = v2880;

    // 0x18057fdea: imul rsi, r8
    rsi = v3229;

    // 0x18057fe0f: mov rdx, rax
    rdx = v2880;

    // 0x18057fe22: imul rsi, r8
    rsi = v3291;

    // 0x18057fe47: mov rdx, rax
    rdx = v2880;

    // 0x18057fe5a: imul rsi, r8
    rsi = v3353;

    // 0x18057fe7f: mov rdx, rax
    rdx = v2880;

    // 0x18057fe92: imul rsi, r8
    rsi = v3415;

    // 0x18057feb7: mov rdx, rax
    rdx = v2880;

    // 0x18057feca: imul rsi, r8
    rsi = v3477;

    // 0x18057feef: mov rdx, rax
    rdx = v2880;

    // 0x18057ff2c: imul rsi, r8
    rsi = v3539;

    // 0x18057ff4f: mov rsi, r9
    rsi = v3616;

    // 0x18057ff62: imul rdi, r8
    rdi = v3630;

    // 0x18057ff8e: mov r13, r11
    r13 = v3043;

    // 0x18057ff91: shr r13, 0x24
    r13 = t1;

    // 0x18057ff95: lea rcx, [r11 + 0x10]
    rcx = t2;

    // 0x18057ffa3: and rcx, rdx
    rcx = t3;

    // 0x18057ffaa: mov edx, r13d
    rdx = t4;

    // 0x18057ffad: adc edx, 0
    rdx = t5;

    // 0x18057ffb0: shl rdx, 0x24
    rdx = t6;

    // 0x18057ffb4: sub rcx, r9
    rcx = t7;

    // 0x18057ffb7: add rcx, rdx
    rcx = t8;

    // 0x18057ffd7: imul rdx, r8
    rdx = v3775;

    // 0x18058000c: add r10, rsi
    r10 = v3841;

    // 0x180580013: mov rax, qword ptr [rcx + r9]
    rax = v3557;

    // 0x18058004c: mov r15, rdi
    r15 = v3680;

    // 0x180580053: add rax, rdx
    rax = v3907;

    // 0x180580067: mov rdx, r14
    rdx = v2846;

    // 0x18058007a: mov rax, qword ptr [rbp - 0xc8]
    rax = v2991;

    // 0x180580081: mov r9, rax
    r9 = v3980;

    // 0x180580084: xor r9, rsi
    r9 = t9;

    // 0x180580087: imul r9, rsi
    r9 = t10;

    // 0x18058008b: mov rcx, r9
    rcx = v3991;

    // 0x18058008e: shr rcx, 0x3c
    rcx = t11;

    // 0x180580092: mov r11, r9
    r11 = v3991;

    // 0x180580095: shr r11, 0x20
    r11 = t12;

    // 0x180580099: shr r11, cl
    r11 = t13;

    // 0x1805800a9: mov rdi, rcx
    rdi = v4022;

    // 0x1805800ac: xor r11, r9
    r11 = t14;

    // 0x1805800af: imul r11, rsi
    r11 = t15;

    // 0x1805800b3: mov r14, r11
    r14 = v4039;

    // 0x1805800c0: mov rsi, rax
    rsi = v3980;

    // 0x1805800c3: xor rsi, rdx
    rsi = t16;

    // 0x1805800c6: imul rsi, rdx
    rsi = t17;

    // 0x1805800ca: mov rcx, rsi
    rcx = v4056;

    // 0x1805800cd: shr rcx, 0x3c
    rcx = t18;

    // 0x1805800d1: mov r9, rsi
    r9 = v4056;

    // 0x1805800d4: shr r9, 0x20
    r9 = t19;

    // 0x1805800d8: shr r9, cl
    r9 = t20;

    // 0x1805800db: xor r9, rsi
    r9 = t21;

    // 0x1805800e8: mov r11, rax
    r11 = v3980;

    // 0x1805800eb: xor r11, rsi
    r11 = t22;

    // 0x1805800ee: imul r11, rsi
    r11 = t23;

    // 0x1805800f2: mov rcx, r11
    rcx = v4103;

    // 0x1805800f5: shr rcx, 0x3c
    rcx = t24;

    // 0x1805800f9: mov rbx, r11
    rbx = v4103;

    // 0x1805800fc: shr rbx, 0x20
    rbx = t25;

    // 0x180580100: shr rbx, cl
    rbx = t26;

    // 0x180580103: imul r9, rdx
    r9 = t27;

    // 0x180580107: xor rbx, r11
    rbx = t28;

    // 0x18058010a: imul rbx, rsi
    rbx = t29;

    // 0x180580116: xor r14, r9
    r14 = t30;

    // 0x18058012a: add rsi, r14
    rsi = t31;

    // 0x18058012d: xor rbx, r9
    rbx = t32;

    // 0x18058013c: xor r11, rbx
    r11 = t33;

    // 0x18058013f: setne cl
    rcx = t34;

    // 0x180580150: mov rbx, rax
    rbx = v3980;

    // 0x180580153: xor rbx, rdx
    rbx = t35;

    // 0x180580156: imul rbx, rdx
    rbx = t36;

    // 0x18058015a: mov rcx, rbx
    rcx = v4237;

    // 0x18058015d: shr rcx, 0x3c
    rcx = t37;

    // 0x180580161: mov r14, rbx
    r14 = v4237;

    // 0x180580164: shr r14, 0x20
    r14 = t38;

    // 0x180580168: shr r14, cl
    r14 = t39;

    // 0x18058016b: xor r14, rbx
    r14 = t40;

    // 0x18058016e: imul r14, rdx
    r14 = t41;

    // 0x180580172: xor r14, r9
    r14 = t42;

    // 0x180580181: xor rcx, r14
    rcx = t43;

    // 0x180580184: setne dl
    rdx = t44;

    // 0x18058018d: or rcx, r11
    rcx = t45;

    // 0x180580190: sete bl
    rbx = t46;

    // 0x18058019d: mov r14, rax
    r14 = v3980;

    // 0x1805801a0: xor r14, r11
    r14 = t47;

    // 0x1805801a3: imul r14, r11
    r14 = t48;

    // 0x1805801a7: mov rcx, r14
    rcx = v4340;

    // 0x1805801aa: shr rcx, 0x3c
    rcx = t49;

    // 0x1805801ae: mov r15, r14
    r15 = v4340;

    // 0x1805801b1: shr r15, 0x20
    r15 = t50;

    // 0x1805801b5: shr r15, cl
    r15 = t51;

    // 0x1805801b8: xor r15, r14
    r15 = t52;

    // 0x1805801bb: imul r15, r11
    r15 = t53;

    // 0x1805801bf: xor r15, r9
    r15 = t54;

    // 0x1805801d1: setne al
    rax = t55;

    // 0x1805801dd: sete al
    rax = t56;

    // 0x1805801e0: and eax, ebx
    rax = t57;

    // 0x1805801e2: mov rdi, rax
    rdi = v4422;

    // 0x1805801f3: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v3045;

    // 0x1805801fa: mov rbx, rdx
    rbx = v4444;

    // 0x1805801fd: xor rbx, r11
    rbx = v4442;

    // 0x180580204: mov rcx, rbx
    rcx = v4455;

    // 0x18058020b: mov r9, rbx
    r9 = v4455;

    // 0x18058021f: mov rax, rdx
    rax = v4444;

    // 0x180580222: xor rax, r14
    rax = v4484;

    // 0x180580229: mov rcx, rax
    rcx = v4495;

    // 0x180580230: mov r15, rax
    r15 = v4495;

    // 0x180580262: mov rbx, rdx
    rbx = v4444;

    // 0x180580265: xor rbx, rax
    rbx = v4562;

    // 0x18058026c: mov rcx, rbx
    rcx = v4573;

    // 0x180580273: mov r14, rbx
    r14 = v4573;

    // 0x180580294: imul rsi, rdi
    rsi = t58;

    // 0x1805802ac: sub r14, rsi
    r14 = t59;

    // 0x1805802af: imul r14, rcx
    r14 = v4655;

    // 0x1805802c3: mov rbx, rdx
    rbx = v4444;

    // 0x1805802c6: xor rbx, r11
    rbx = v4676;

    // 0x1805802cd: mov rcx, rbx
    rcx = v4687;

    // 0x1805802d4: mov r15, rbx
    r15 = v4687;

    // 0x180580306: mov rdi, rcx
    rdi = v4757;

    // 0x18058031a: mov r8, rdx
    r8 = v4444;

    // 0x18058031d: xor r8, rax
    r8 = v4777;

    // 0x180580324: mov rcx, r8
    rcx = v4788;

    // 0x18058032b: mov r11, r8
    r11 = v4788;

    // 0x18058033f: add r14, rsi
    r14 = t60;

    // 0x180580342: sub r11, r14
    r11 = t61;

    // 0x18058034f: add r8, r11
    r8 = t62;

    // 0x180580374: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v3058;

    // 0x18058037b: mov rsi, rdi
    rsi = v4890;

    // 0x18058037e: xor rsi, rax
    rsi = t63;

    // 0x180580381: imul rsi, rax
    rsi = t64;

    // 0x180580385: mov rcx, rsi
    rcx = v4901;

    // 0x180580388: shr rcx, 0x3c
    rcx = t65;

    // 0x18058038c: mov r9, rsi
    r9 = v4901;

    // 0x18058038f: shr r9, 0x20
    r9 = t66;

    // 0x180580393: shr r9, cl
    r9 = t67;

    // 0x180580396: add r8, r14
    r8 = v4835;

    // 0x180580399: xor r9, rsi
    r9 = t68;

    // 0x18058039c: imul r9, rax
    r9 = t69;

    // 0x1805803aa: mov r11, rdi
    r11 = v4890;

    // 0x1805803ad: xor r11, rax
    r11 = t70;

    // 0x1805803b0: imul r11, rax
    r11 = t71;

    // 0x1805803b4: mov rcx, r11
    rcx = v4960;

    // 0x1805803b7: shr rcx, 0x3c
    rcx = t72;

    // 0x1805803bb: mov rsi, r11
    rsi = v4960;

    // 0x1805803be: shr rsi, 0x20
    rsi = t73;

    // 0x1805803c2: shr rsi, cl
    rsi = t74;

    // 0x1805803c5: xor rsi, r11
    rsi = t75;

    // 0x1805803c8: imul rsi, rax
    rsi = t76;

    // 0x1805803cc: xor r9, rsi
    r9 = t77;

    // 0x1805803d9: mov r11, rdi
    r11 = v4890;

    // 0x1805803dc: xor r11, rax
    r11 = t78;

    // 0x1805803df: imul r11, rax
    r11 = t79;

    // 0x1805803e3: mov rcx, r11
    rcx = v5018;

    // 0x1805803e6: shr rcx, 0x3c
    rcx = t80;

    // 0x1805803ea: mov r14, r11
    r14 = v5018;

    // 0x1805803ed: shr r14, 0x20
    r14 = t81;

    // 0x1805803f1: shr r14, cl
    r14 = t82;

    // 0x1805803fe: xor rcx, r9
    rcx = t83;

    // 0x180580401: xor r14, r11
    r14 = t84;

    // 0x180580404: imul r14, rax
    r14 = t85;

    // 0x180580408: xor r14, rsi
    r14 = t86;

    // 0x180580415: xor rax, r14
    rax = t87;

    // 0x18058041e: mov r14, r8
    r14 = v4930;

    // 0x180580421: neg r14
    r14 = t88;

    // 0x18058042e: sub r9, r8
    r9 = t89;

    // 0x180580440: or rax, rcx
    rax = t90;

    // 0x180580443: sete r11b
    r11 = t91;

    // 0x180580451: mov rax, rdi
    rax = v4890;

    // 0x180580454: xor rax, rdx
    rax = t92;

    // 0x180580457: imul rax, rdx
    rax = t93;

    // 0x18058045b: mov rcx, rax
    rcx = v5149;

    // 0x18058045e: shr rcx, 0x3c
    rcx = t94;

    // 0x180580462: mov r15, rax
    r15 = v5149;

    // 0x180580465: shr r15, 0x20
    r15 = t95;

    // 0x180580469: shr r15, cl
    r15 = t96;

    // 0x180580476: mov r12, qword ptr [rbp - 0x20]
    r12 = v3932;

    // 0x18058047e: xor r15, rax
    r15 = t97;

    // 0x180580481: imul r15, rdx
    r15 = t98;

    // 0x180580488: xor r15, rsi
    r15 = t99;

    // 0x18058049d: sete cl
    rcx = t100;

    // 0x1805804a6: mov r11, rcx
    r11 = v5234;

    // 0x1805804b7: xor rdi, rax
    rdi = t101;

    // 0x1805804ba: imul rdi, rax
    rdi = t102;

    // 0x1805804be: mov rcx, rdi
    rcx = v5263;

    // 0x1805804c1: shr rcx, 0x3c
    rcx = t103;

    // 0x1805804c5: mov r10, rdi
    r10 = v5263;

    // 0x1805804c8: shr r10, 0x20
    r10 = t104;

    // 0x1805804cc: shr r10, cl
    r10 = t105;

    // 0x1805804cf: xor r10, rdi
    r10 = t106;

    // 0x1805804d2: imul r10, rax
    r10 = t107;

    // 0x1805804d6: xor r10, rsi
    r10 = t108;

    // 0x1805804e3: add rax, r10
    rax = t109;

    // 0x1805804e6: mov r12, r14
    r12 = v5094;

    // 0x1805804e9: sub r12, r9
    r12 = v5320;

    // 0x1805804ec: add rax, r12
    rax = t110;

    // 0x1805804f3: add r9, rax
    r9 = v5338;

    // 0x1805804f6: sub r14, r9
    r14 = v5094;

    // 0x180580503: mov r15, qword ptr [rbp - 0xa0]
    r15 = v3865;

    // 0x18058050a: mov r11, r15
    r11 = v5360;

    // 0x180580514: mov rcx, r11
    rcx = v5371;

    // 0x18058051b: mov rbx, r11
    rbx = v5371;

    // 0x18058052f: add r10, r14
    r10 = t111;

    // 0x180580543: mov r11, r15
    r11 = v5360;

    // 0x180580546: mov rdi, r15
    rdi = v5360;

    // 0x180580550: mov rcx, r11
    rcx = v5434;

    // 0x180580557: mov r14, r11
    r14 = v5434;

    // 0x180580582: mov r14, r15
    r14 = v5360;

    // 0x18058058c: mov rcx, r14
    rcx = v5501;

    // 0x180580593: mov r15, r14
    r15 = v5501;

    // 0x1805805b4: mov rdx, qword ptr [rbp - 0x78]
    rdx = v2848;

    // 0x1805805b8: mov rsi, qword ptr [rbp - 0x18]
    rsi = v3680;

    // 0x1805805e1: mov r15, rdi
    r15 = v5425;

    // 0x1805805eb: mov rcx, rdi
    rcx = v5612;

    // 0x1805805f2: mov r14, rdi
    r14 = v5612;

    // 0x180580623: mov rdi, r15
    rdi = v5603;

    // 0x18058062d: mov rcx, rdi
    rcx = v5689;

    // 0x180580634: mov r14, rdi
    r14 = v5689;

    // 0x180580652: add r14, r12
    r14 = t112;

    // 0x180580655: sub r14, rax
    r14 = v5756;

    // 0x180580658: sub r14, r10
    r14 = v5764;

    // 0x180580665: add rax, r14
    rax = t113;

    // 0x180580668: add r8, qword ptr [rbp - 0xe0]
    r8 = t114;

    // 0x18058066f: add r8, r9
    r8 = v5790;

    // 0x180580672: add r8, r10
    r8 = v5798;

    // 0x18058067f: add rcx, r8
    rcx = t115;

    // 0x180580686: add rcx, rax
    rcx = v5816;

    // 0x180580689: mov r12, rcx
    r12 = v5828;

    // 0x180580693: mov rcx, qword ptr [rbp - 0x10]
    rcx = v4300;

    // 0x180580697: or rcx, qword ptr [rbp - 0x38]
    rcx = t116;

    // 0x18058069b: mov rax, qword ptr [rbp - 8]
    rax = v4213;

    // 0x18058069f: or rax, rcx
    rax = t117;

    // 0x1805806b4: mov r14, qword ptr [rbp - 0x28]
    r14 = v2820;

    // 0x1805806b8: imul rsi, r14
    rsi = t118;

    // 0x1805806bc: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v4757;

    // 0x1805806c3: or rcx, qword ptr [rbp - 0x30]
    rcx = v4635;

    // 0x1805806cb: mov rdi, rcx
    rdi = v5890;

    // 0x1805806ce: or rdi, rax
    rdi = t119;

    // 0x1805806d5: mov rax, rdi
    rax = v5910;

    // 0x1805806d8: imul rax, r14
    rax = t120;

    // 0x1805806e6: mov rcx, rax
    rcx = v5930;

    // 0x1805806e9: imul rcx, rdi
    rcx = t121;

    // 0x1805806ed: add rcx, rsi
    rcx = t122;

    // 0x1805806f0: imul rax, rdx
    rax = t123;

    // 0x1805806f9: mov r10, qword ptr [rbp - 0x80]
    r10 = v3030;

    // 0x1805806fd: mov edx, r10d
    rdx = t124;

    // 0x180580700: or edx, esi
    rdx = t125;

    // 0x180580702: lea ebx, [r10 + rsi]
    rbx = t126;

    // 0x18058070c: and ebx, r9d
    rbx = t127;

    // 0x18058070f: neg edx
    rdx = t128;

    // 0x180580711: lea r8d, [r10 + rdx]
    r8 = t129;

    // 0x180580715: add r8d, 0x1ff
    r8 = t130;

    // 0x18058071c: mov r15, r10
    r15 = v5956;

    // 0x18058071f: and r8d, r9d
    r8 = t131;

    // 0x180580726: imul rdx, r14
    rdx = t132;

    // 0x18058072f: setb r10b
    r10 = t133;

    // 0x180580738: seta sil
    rsi = t134;

    // 0x18058073c: mov r11d, r10d
    r11 = t135;

    // 0x18058073f: sub r11d, esi
    r11 = t136;

    // 0x180580742: mov r9, r11
    r9 = v6057;

    // 0x180580745: shl r9, 0x16
    r9 = t137;

    // 0x180580749: or r8, r9
    r8 = t138;

    // 0x18058074c: mov ebx, r15d
    rbx = t139;

    // 0x18058074f: shr ebx, 0x16
    rbx = t140;

    // 0x180580755: mov r15d, r10d
    r15 = t141;

    // 0x180580758: add r15d, ebx
    r15 = t142;

    // 0x18058075b: sete r9b
    r9 = t143;

    // 0x18058075f: and r9d, r10d
    r9 = t144;

    // 0x18058076f: mov r15, qword ptr [rbp - 0x40]
    r15 = v4147;

    // 0x180580773: mov r11, qword ptr [r15 + r11]
    r11 = v5180;

    // 0x18058077b: seta r10b
    r10 = t145;

    // 0x180580782: add ebx, esi
    rbx = t146;

    // 0x180580784: sete r15b
    r15 = t147;

    // 0x180580788: and r15d, esi
    r15 = t148;

    // 0x18058078b: or r15d, r10d
    r15 = t149;

    // 0x18058078e: sub r9d, r15d
    r9 = t150;

    // 0x18058079b: and rsi, r8
    rsi = t151;

    // 0x18058079e: shl r9, 0x2c
    r9 = t152;

    // 0x1805807a2: add rsi, r9
    rsi = t153;

    // 0x1805807a5: imul r14, rdi
    r14 = t154;

    // 0x1805807a9: add rdx, rax
    rdx = t155;

    // 0x1805807ac: add rsi, rdx
    rsi = t156;

    // 0x1805807af: mov rbx, qword ptr [rbp - 0x98]
    rbx = v5112;

    // 0x1805807ba: sub rax, rsi
    rax = v5950;

    // 0x1805807bd: add rax, r14
    rax = t157;

    // 0x1805807c0: mov rdi, qword ptr [rbp - 0x50]
    rdi = v3043;

    // 0x1805807c4: add rdi, 0x18
    rdi = t158;

    // 0x1805807d2: and rdi, r8
    rdi = t159;

    // 0x1805807d5: mov r14, qword ptr [rbp - 0x20]
    r14 = v5234;

    // 0x1805807dd: mov r11, qword ptr [rbp - 0x18]
    r11 = v5720;

    // 0x1805807e1: mov r8, r11
    r8 = v6289;

    // 0x1805807e4: mov r10, qword ptr [rbp - 0x90]
    r10 = v5568;

    // 0x1805807eb: or r8, r10
    r8 = v6293;

    // 0x1805807f6: adc r13d, 0
    r13 = t160;

    // 0x1805807fa: shl r13, 0x24
    r13 = t161;

    // 0x1805807fe: add r13, rdi
    r13 = t162;

    // 0x180580801: add r13, rdx
    r13 = t163;

    // 0x180580804: sub r13, rax
    r13 = v6345;

    // 0x180580807: sub r13, rsi
    r13 = v6353;

    // 0x18058080a: add rsi, rcx
    rsi = v5942;

    // 0x18058080d: add rsi, rax
    rsi = v6369;

    // 0x180580814: add rsi, r13
    rsi = v6377;

    // 0x180580821: mov r9, qword ptr [rbp - 0x58]
    r9 = v2908;

    // 0x180580825: and rcx, r9
    rcx = t164;

    // 0x180580828: add rcx, rcx
    rcx = t165;

    // 0x180580835: add rax, r9
    rax = t166;

    // 0x180580838: mov rdx, rax
    rdx = v6418;

    // 0x18058083b: sub rax, rcx
    rax = t167;

    // 0x180580848: mov rdi, r9
    rdi = v6399;

    // 0x18058084b: and rdi, rcx
    rdi = t168;

    // 0x18058084e: and rdx, rcx
    rdx = t169;

    // 0x180580851: mov r13, r9
    r13 = v6399;

    // 0x180580854: shr r13, 0x26
    r13 = t170;

    // 0x180580858: mov r8, r9
    r8 = v6399;

    // 0x18058085b: shr r8, 0x25
    r8 = t171;

    // 0x18058085f: and r8d, 0x1ab5811
    r8 = t172;

    // 0x180580869: adc r13d, 0
    r13 = t173;

    // 0x18058086d: and rax, rcx
    rax = t174;

    // 0x180580873: sbb r13d, r8d
    r13 = t175;

    // 0x180580876: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v2792;

    // 0x180580884: add r13d, 0x2d5ac08
    r13 = t176;

    // 0x18058088b: shl r13, 0x26
    r13 = t177;

    // 0x18058088f: or r13, rax
    r13 = t178;

    // 0x18058089c: mov r12, qword ptr [rbp - 0x78]
    r12 = v2848;

    // 0x180580914: mov r12, rsi
    r12 = v6718;

    // 0x180580917: mov rax, qword ptr [rbp - 0x60]
    rax = v3004;

    // 0x18058091b: sub rax, r9
    rax = t179;

    // 0x18058091e: mov rdi, rbx
    rdi = v6242;

    // 0x180580921: mov rcx, rbx
    rcx = v6242;

    // 0x180580924: or rcx, r10
    rcx = v6293;

    // 0x180580927: mov rdx, qword ptr [rbp - 0x48]
    rdx = v4422;

    // 0x18058092b: or rcx, rdx
    rcx = v6748;

    // 0x18058092e: mov rsi, r14
    rsi = v6283;

    // 0x180580931: or rcx, r14
    rcx = v6750;

    // 0x180580934: mov r10, qword ptr [rbp - 0x10]
    r10 = v5890;

    // 0x180580938: or rcx, r10
    rcx = t180;

    // 0x18058093b: or rcx, r11
    rcx = v6768;

    // 0x18058093e: imul rcx, rax
    rcx = t181;

    // 0x180580942: add rcx, r9
    rcx = t182;

    // 0x180580949: mov rbx, r9
    rbx = v6399;

    // 0x18058094c: sub rbx, r13
    rbx = t183;

    // 0x18058094f: mov r8, qword ptr [rbp - 0x88]
    r8 = v2952;

    // 0x180580956: sub r8, r12
    r8 = t184;

    // 0x180580959: mov rcx, r8
    rcx = v6817;

    // 0x18058095c: imul rcx, rdx
    rcx = t185;

    // 0x180580960: mov r9, rdx
    r9 = v6748;

    // 0x180580963: mov rax, qword ptr [rbp - 0x30]
    rax = v4635;

    // 0x180580967: mov r11, rax
    r11 = v6833;

    // 0x18058096a: or r11, rdi
    r11 = v6835;

    // 0x18058096d: mov rdx, rdi
    rdx = v6737;

    // 0x180580974: or r10, r9
    r10 = t186;

    // 0x18058097b: or r11, r9
    r11 = t187;

    // 0x18058097e: mov r15, r11
    r15 = v6880;

    // 0x18058098b: imul r14, r9
    r14 = t188;

    // 0x180580999: imul r10, r9
    r10 = t189;

    // 0x18058099d: imul r9, rbx
    r9 = t190;

    // 0x1805809a1: add r13, r9
    r13 = t191;

    // 0x1805809a4: mov r11, qword ptr [rbp - 0x68]
    r11 = v2807;

    // 0x1805809a8: sub r11, r13
    r11 = t192;

    // 0x1805809ab: imul r11, rax
    r11 = v6915;

    // 0x1805809af: add r9, r11
    r9 = t193;

    // 0x1805809b2: sub rbx, r9
    rbx = t194;

    // 0x1805809b5: add r12, rcx
    r12 = t195;

    // 0x1805809bc: mov r9, qword ptr [rbp - 0x70]
    r9 = v2965;

    // 0x1805809c0: sub r9, r12
    r9 = t196;

    // 0x1805809c3: imul r9, rax
    r9 = v6964;

    // 0x1805809c7: add rcx, r9
    rcx = t197;

    // 0x1805809ca: sub r8, rcx
    r8 = t198;

    // 0x1805809de: add rcx, r10
    rcx = t199;

    // 0x1805809e1: imul rcx, rax
    rcx = v7005;

    // 0x1805809e9: mov rdi, r8
    rdi = v6984;

    // 0x1805809ec: mov rax, qword ptr [rbp - 0xb0]
    rax = v4757;

    // 0x1805809f7: mov r12, qword ptr [rbp - 0xc0]
    r12 = v2792;

    // 0x1805809fe: or rsi, rax
    rsi = v7030;

    // 0x180580a05: or r15, rax
    r15 = v6887;

    // 0x180580a0c: sub r10, rcx
    r10 = t200;

    // 0x180580a19: add rcx, r10
    rcx = t201;

    // 0x180580a28: mov rsi, qword ptr [rbp - 0x110]
    rsi = v2978;

    // 0x180580a2f: sub rsi, r13
    rsi = t202;

    // 0x180580a32: sub rsi, r11
    rsi = t203;

    // 0x180580a35: sub rsi, rax
    rsi = v7121;

    // 0x180580a3c: mov r15, rdx
    r15 = v6844;

    // 0x180580a3f: lea rcx, [r11 + r13]
    rcx = t204;

    // 0x180580a47: add rcx, rdx
    rcx = v7143;

    // 0x180580a4a: sub rbx, rdx
    rbx = v6935;

    // 0x180580a4d: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v2846;

    // 0x180580a54: sub rdx, r13
    rdx = t205;

    // 0x180580a61: mov r8, qword ptr [rbp - 0x78]
    r8 = v2848;

    // 0x180580a68: add rdx, r13
    rdx = t206;

    // 0x180580a6b: sub rdx, r11
    rdx = t207;

    // 0x180580a6e: sub rdx, rax
    rdx = v7192;

    // 0x180580a71: sub rdx, rsi
    rdx = v7200;

    // 0x180580a74: mov rsi, qword ptr [rbp - 0x20]
    rsi = v5234;

    // 0x180580a7c: add rcx, rbx
    rcx = v7147;

    // 0x180580a7f: sub rdx, rbx
    rdx = v7208;

    // 0x180580a8c: add rax, rdx
    rax = t208;

    // 0x180580a8f: mov r11, qword ptr [rbp - 0x28]
    r11 = v6295;

    // 0x180580a97: add rax, rcx
    rax = v7222;

    // 0x180580aa9: mov r13, r8
    r13 = v7175;

    // 0x180580aaf: mov rdx, qword ptr [rbp - 0x48]
    rdx = v6943;

    // 0x180580ab3: sub rax, rdx
    rax = t209;

    // 0x180580ab6: sub rax, r9
    rax = t210;

    // 0x180580ab9: sub rax, rdi
    rax = v7294;

    // 0x180580ac6: add rcx, rax
    rcx = t211;

    // 0x180580ac9: mov rbx, r15
    rbx = v7141;

    // 0x180580ad0: lea rax, [rdx + r9]
    rax = t212;

    // 0x180580ad4: mov r15, rdx
    r15 = v7284;

    // 0x180580adb: add rax, rdx
    rax = v7326;

    // 0x180580ade: mov r8, qword ptr [rbp - 0x88]
    r8 = v6984;

    // 0x180580ae5: sub r8, rdx
    r8 = v7340;

    // 0x180580ae8: mov rdx, qword ptr [rbp - 0x40]
    rdx = v6140;

    // 0x180580aec: sub rdx, r15
    rdx = t213;

    // 0x180580aef: sub rdx, r9
    rdx = t214;

    // 0x180580af2: sub rdx, rdi
    rdx = v7360;

    // 0x180580af5: sub rdx, rcx
    rdx = v7368;

    // 0x180580afc: mov r15, rsi
    r15 = v7216;

    // 0x180580aff: add rax, r8
    rax = v7332;

    // 0x180580b02: sub rdx, r8
    rdx = v7376;

    // 0x180580b09: add rdx, rax
    rdx = v7390;

    // 0x180580b22: mov r8, qword ptr [rbp - 0xc8]
    r8 = v2991;

    // 0x180580b29: imul rcx, r8
    rcx = t215;

    // 0x180580b2d: mov rsi, qword ptr [rbp - 0x38]
    rsi = v5910;

    // 0x180580b31: imul rsi, r8
    rsi = t216;

    // 0x180580b3f: mov rdx, rsi
    rdx = v7441;

    // 0x180580b42: imul rdx, rdi
    rdx = t217;

    // 0x180580b46: add rdx, rcx
    rdx = t218;

    // 0x180580b49: imul rsi, rax
    rsi = t219;

    // 0x180580b51: imul rax, r8
    rax = t220;

    // 0x180580b55: mov rcx, r13
    rcx = v7275;

    // 0x180580b5e: mov r11, qword ptr [rbp - 0x80]
    r11 = v3030;

    // 0x180580b62: shr r11, cl
    r11 = t221;

    // 0x180580b65: imul r8, rdi
    r8 = t222;

    // 0x180580b69: add rax, r11
    rax = t223;

    // 0x180580b6c: add rax, rsi
    rax = t224;

    // 0x180580b6f: add r8, rsi
    r8 = t225;

    // 0x180580b76: add rdx, rax
    rdx = v7453;

    // 0x180580b79: sub r8, rax
    r8 = v7517;

    // 0x180580b7c: mov r13, r8
    r13 = v7537;

    // 0x180580b7f: mov r9, qword ptr [rbp - 8]
    r9 = t226;

    // 0x180580b83: or r9, qword ptr [rbp - 0x58]
    r9 = v7547;

    // 0x180580b87: mov r8, qword ptr [rbp - 0x118]
    r8 = v3017;

    // 0x180580b8e: imul r9, r8
    r9 = t227;

    // 0x180580b9c: imul rsi, r9
    rsi = t228;

    // 0x180580bb8: imul r9, rax
    r9 = t229;

    // 0x180580bbc: add r9, rcx
    r9 = t230;

    // 0x180580bbf: mov rax, r9
    rax = v7580;

    // 0x180580bc2: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v3045;

    // 0x180580bc9: mov rdi, qword ptr [rbp - 0xf0]
    rdi = v6672;

    // 0x180580bd3: mov rbx, qword ptr [rbp - 0x68]
    rbx = v7056;

    // 0x180580bd7: or rbx, r15
    rbx = v7602;

    // 0x180580bda: imul rbx, rcx
    rbx = t231;

    // 0x180580bde: mov r9, qword ptr [rbp - 0xa0]
    r9 = v3865;

    // 0x180580be8: lea rcx, [rbx + rdi]
    rcx = t232;

    // 0x180580bf0: sub r9, rbx
    r9 = t233;

    // 0x180580bf3: mov rbx, qword ptr [rbp - 0x28]
    rbx = v6295;

    // 0x180580c09: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v3058;

    // 0x180580c10: imul rdi, rcx
    rdi = t234;

    // 0x180580c18: or rbx, r15
    rbx = v7388;

    // 0x180580c1f: add r13, rdx
    r13 = v7529;

    // 0x180580c2a: mov rdx, qword ptr [rbp - 0x60]
    rdx = v6786;

    // 0x180580c47: add rsi, rdx
    rsi = t235;

    // 0x180580c4a: add rax, rsi
    rax = v7724;

    // 0x180580c55: mov rdx, qword ptr [rbp - 0x80]
    rdx = v3030;

    // 0x180580c59: mov rax, qword ptr [rbp - 0xf8]
    rax = v6632;

    // 0x180580c60: sub rdx, rax
    rdx = t236;

    // 0x180580c63: sub r11, rax
    r11 = t237;

    // 0x180580c70: add rdx, rax
    rdx = t238;

    // 0x180580c73: mov rsi, qword ptr [rbp - 0x10]
    rsi = v6862;

    // 0x180580c77: imul rsi, rdx
    rsi = t239;

    // 0x180580c7b: sub r11, rsi
    r11 = t240;

    // 0x180580c7e: add r11, rax
    r11 = t241;

    // 0x180580c81: mov r8, qword ptr [rbp - 0x98]
    r8 = v5112;

    // 0x180580c8c: sub rdx, rsi
    rdx = t242;

    // 0x180580c8f: sub rdx, r11
    rdx = v7809;

    // 0x180580c96: add rsi, qword ptr [rbp - 0x50]
    rsi = t243;

    // 0x180580c9a: add rsi, r11
    rsi = v7829;

    // 0x180580c9d: add rsi, rdx
    rsi = v7837;

    // 0x180580ca8: add r9, qword ptr [rbp - 8]
    r9 = v7625;

    // 0x180580cb4: add rdi, rcx
    rdi = v7658;

    // 0x180580cd0: add rax, qword ptr [rbp - 0x108]
    rax = t244;

    // 0x180580cdf: or r15, r8
    r15 = v7803;

    // 0x180580ce2: mov rsi, qword ptr [rbp - 0x70]
    rsi = v7092;

    // 0x180580ce6: sub r10, rsi
    r10 = v7074;

    // 0x180580cf3: add rax, r10
    rax = t245;

    // 0x180580cfa: sub r10, rax
    r10 = v7940;

    // 0x180580d07: add rcx, r10
    rcx = t246;

    // 0x180580d12: sub r10, rcx
    r10 = v7962;

    // 0x180580d1f: add rdx, r10
    rdx = t247;

    // 0x180580d27: add r14, qword ptr [rbp - 0xd8]
    r14 = t248;

    // 0x180580d2e: add r14, qword ptr [rbp - 0x30]
    r14 = t249;

    // 0x180580d32: add r14, rsi
    r14 = v8014;

    // 0x180580d35: add r14, rax
    r14 = v8022;

    // 0x180580d38: add r14, rcx
    r14 = v8030;

    // 0x180580d3b: add r14, rdx
    r14 = v8038;

    // 0x180580d48: add rax, r14
    rax = t250;

    // 0x180580d4b: add rax, qword ptr [rbp - 0x100]
    rax = t251;

    // 0x180580d59: pop rbp
    rbp = v2057;

    // 0x180407307: mov rsp, r12
    rsp = v7036;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v6389;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v7254;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v7410;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v7679;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v7698;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v7732;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v7845;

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
    rax = v7864;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v7883;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x1800e6589: mov rdi, rdx
    rdi = v8114;

    // 0x1800e658c: mov rsi, rcx
    rsi = v8112;

    // 0x1800e6599: imul rdx, rax
    rdx = t252;

    // 0x1800e659d: mov r14, rdx
    r14 = v8250;

    // 0x1800e65a0: shr r14, 0x20
    r14 = t253;

    // 0x1800e65a4: mov rcx, rdx
    rcx = v8250;

    // 0x1800e65a7: shr rcx, 0x3c
    rcx = t254;

    // 0x1800e65ab: shr r14, cl
    r14 = t255;

    // 0x1800e65ae: xor r14, rdx
    r14 = t256;

    // 0x1800e65b1: imul r14, rax
    r14 = t257;

    // 0x1800e65b5: xor r14, rdi
    r14 = t258;

    // 0x1800e65c2: imul rax, r14
    rax = t259;

    // 0x1800e65cd: neg rax
    rax = t260;

    // 0x1800e65d0: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x1800e65de: imul rax, r14
    rax = t261;

    // 0x1800e65e9: neg rax
    rax = t262;

    // 0x1800e65ec: mov rbx, qword ptr [rdx + rax]
    rbx = 0x0;

    // 0x1800e65fa: imul rax, r14
    rax = t263;

    // 0x1800e6605: neg rax
    rax = t264;

    // 0x1800e6608: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x1800e6616: imul rax, r14
    rax = t265;

    // 0x1800e6624: xor r8, rdi
    r8 = t266;

    // 0x1800e6627: xor r8, rax
    r8 = t267;

    // 0x1800e6634: imul rax, r14
    rax = t268;

    // 0x1800e663f: sub r9, rax
    r9 = t269;

    // 0x1800e6642: call r9
    rsp = 0x7fff001fefa8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t270;
    *(uint8_t*)0x7fff001fee4e = t271;
    *(uint8_t*)0x7fff001fee4d = t272;
    *(uint8_t*)0x7fff001fee4c = t273;
    *(uint8_t*)0x7fff001fee4b = t274;
    *(uint8_t*)0x7fff001fee4a = t275;
    *(uint8_t*)0x7fff001fee49 = t276;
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
    *(uint8_t*)0x7fff001fee7f = t277;
    *(uint8_t*)0x7fff001fee7e = t278;
    *(uint8_t*)0x7fff001fee7d = t279;
    *(uint8_t*)0x7fff001fee7c = t280;
    *(uint8_t*)0x7fff001fee7b = t281;
    *(uint8_t*)0x7fff001fee7a = t282;
    *(uint8_t*)0x7fff001fee79 = t283;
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
    *(uint8_t*)0x7fff001fee27 = t284;
    *(uint8_t*)0x7fff001fee26 = t285;
    *(uint8_t*)0x7fff001fee25 = t286;
    *(uint8_t*)0x7fff001fee24 = t287;
    *(uint8_t*)0x7fff001fee23 = t288;
    *(uint8_t*)0x7fff001fee22 = t289;
    *(uint8_t*)0x7fff001fee21 = t290;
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
    *(uint8_t*)0x7fff001feebf = t291;
    *(uint8_t*)0x7fff001feebe = t292;
    *(uint8_t*)0x7fff001feebd = t293;
    *(uint8_t*)0x7fff001feebc = t294;
    *(uint8_t*)0x7fff001feebb = t295;
    *(uint8_t*)0x7fff001feeba = t296;
    *(uint8_t*)0x7fff001feeb9 = t297;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t298;
    *(uint8_t*)0x7fff001feec6 = t299;
    *(uint8_t*)0x7fff001feec5 = t300;
    *(uint8_t*)0x7fff001feec4 = t301;
    *(uint8_t*)0x7fff001feec3 = t302;
    *(uint8_t*)0x7fff001feec2 = t303;
    *(uint8_t*)0x7fff001feec1 = t304;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x180390179: mov qword ptr [rsp + 0x90], r11
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = 0x0;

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
    *(uint8_t*)0x7fff001feee7 = t305;
    *(uint8_t*)0x7fff001feee6 = t306;
    *(uint8_t*)0x7fff001feee5 = t307;
    *(uint8_t*)0x7fff001feee4 = t308;
    *(uint8_t*)0x7fff001feee3 = t309;
    *(uint8_t*)0x7fff001feee2 = t310;
    *(uint8_t*)0x7fff001feee1 = t311;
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
    *(uint8_t*)0x7fff001feeff = t312;
    *(uint8_t*)0x7fff001feefe = t313;
    *(uint8_t*)0x7fff001feefd = t314;
    *(uint8_t*)0x7fff001feefc = t315;
    *(uint8_t*)0x7fff001feefb = t316;
    *(uint8_t*)0x7fff001feefa = t317;
    *(uint8_t*)0x7fff001feef9 = t318;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t319;
    *(uint8_t*)0x7fff001fef0e = t320;
    *(uint8_t*)0x7fff001fef0d = t321;
    *(uint8_t*)0x7fff001fef0c = t322;
    *(uint8_t*)0x7fff001fef0b = t323;
    *(uint8_t*)0x7fff001fef0a = t324;
    *(uint8_t*)0x7fff001fef09 = t325;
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
    *(uint8_t*)0x7fff001fef37 = t326;
    *(uint8_t*)0x7fff001fef36 = t327;
    *(uint8_t*)0x7fff001fef35 = t328;
    *(uint8_t*)0x7fff001fef34 = t329;
    *(uint8_t*)0x7fff001fef33 = t330;
    *(uint8_t*)0x7fff001fef32 = t331;
    *(uint8_t*)0x7fff001fef31 = t332;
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
    *(uint8_t*)0x7fff001fef67 = t333;
    *(uint8_t*)0x7fff001fef66 = t334;
    *(uint8_t*)0x7fff001fef65 = t335;
    *(uint8_t*)0x7fff001fef64 = t336;
    *(uint8_t*)0x7fff001fef63 = t337;
    *(uint8_t*)0x7fff001fef62 = t338;
    *(uint8_t*)0x7fff001fef61 = t339;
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
    *(uint8_t*)0x7fff001fef7f = t340;
    *(uint8_t*)0x7fff001fef7e = t341;
    *(uint8_t*)0x7fff001fef7d = t342;
    *(uint8_t*)0x7fff001fef7c = t343;
    *(uint8_t*)0x7fff001fef7b = t344;
    *(uint8_t*)0x7fff001fef7a = t345;
    *(uint8_t*)0x7fff001fef79 = t346;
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
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint8_t*)0x7fff001fef98 = 0x0;
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x180390218: movups xmmword ptr [rsp + 0x168], xmm12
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
    *(uint8_t*)0x7fff001fefbf = t347;
    *(uint8_t*)0x7fff001fefbe = t348;
    *(uint8_t*)0x7fff001fefbd = t349;
    *(uint8_t*)0x7fff001fefbc = t350;
    *(uint8_t*)0x7fff001fefbb = t351;
    *(uint8_t*)0x7fff001fefba = t352;
    *(uint8_t*)0x7fff001fefb9 = t353;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint8_t*)0x7fff001fefc8 = 0x0;
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803e9c92: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1800e196a: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1800e197b: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x18057fc32: push rbp
    *(uint8_t*)0x7fff001fee37 = t347;
    *(uint8_t*)0x7fff001fee36 = t348;
    *(uint8_t*)0x7fff001fee35 = t349;
    *(uint8_t*)0x7fff001fee34 = t350;
    *(uint8_t*)0x7fff001fee33 = t351;
    *(uint8_t*)0x7fff001fee32 = t352;
    *(uint8_t*)0x7fff001fee31 = t353;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x18057fc44: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0xf0;
    *(uint8_t*)0x7fff001fed56 = 0x8a;
    *(uint8_t*)0x7fff001fed55 = 0xc3;
    *(uint8_t*)0x7fff001fed54 = 0x8e;
    *(uint8_t*)0x7fff001fed53 = 0x3d;
    *(uint8_t*)0x7fff001fed52 = 0x9c;
    *(uint8_t*)0x7fff001fed51 = 0xff;
    *(uint64_t*)0x7fff001fed50 = v2794;

    // 0x18057fc50: mov qword ptr [rbp - 0x68], rbx
    *(uint8_t*)0x7fff001fedcf = t354;
    *(uint8_t*)0x7fff001fedce = t355;
    *(uint8_t*)0x7fff001fedcd = t356;
    *(uint8_t*)0x7fff001fedcc = t357;
    *(uint8_t*)0x7fff001fedcb = t358;
    *(uint8_t*)0x7fff001fedca = t359;
    *(uint8_t*)0x7fff001fedc9 = t360;
    *(uint64_t*)0x7fff001fedc8 = v2807;

    // 0x18057fc59: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t361;
    *(uint8_t*)0x7fff001fee0e = t362;
    *(uint8_t*)0x7fff001fee0d = t363;
    *(uint8_t*)0x7fff001fee0c = t364;
    *(uint8_t*)0x7fff001fee0b = t365;
    *(uint8_t*)0x7fff001fee0a = t366;
    *(uint8_t*)0x7fff001fee09 = t367;
    *(uint64_t*)0x7fff001fee08 = v2820;

    // 0x18057fc62: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x1;
    *(uint8_t*)0x7fff001fed5b = 0x7f;
    *(uint8_t*)0x7fff001fed5a = 0xff;
    *(uint8_t*)0x7fff001fed59 = 0xb6;
    *(uint64_t*)0x7fff001fed58 = v2833;

    // 0x18057fc93: cmp r12, rax
    *(bytes<0>*)<sym> = 0x296f8a35f70ed44;

    // 0x18057fcbb: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = t368;
    *(uint8_t*)0x7fff001fedde = t369;
    *(uint8_t*)0x7fff001feddd = t370;
    *(uint8_t*)0x7fff001feddc = t371;
    *(uint8_t*)0x7fff001feddb = t372;
    *(uint8_t*)0x7fff001fedda = t373;
    *(uint8_t*)0x7fff001fedd9 = t374;
    *(uint64_t*)0x7fff001fedd8 = v2908;

    // 0x18057fcc9: mov qword ptr [rbp - 0xc0], r10
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x7f;
    *(uint8_t*)0x7fff001fed74 = 0xff;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x1f;
    *(uint8_t*)0x7fff001fed71 = 0xee;
    *(uint64_t*)0x7fff001fed70 = v2792;

    // 0x18057fcd7: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = t375;
    *(uint8_t*)0x7fff001fedae = t376;
    *(uint8_t*)0x7fff001fedad = t377;
    *(uint8_t*)0x7fff001fedac = t378;
    *(uint8_t*)0x7fff001fedab = t379;
    *(uint8_t*)0x7fff001fedaa = t380;
    *(uint8_t*)0x7fff001feda9 = t381;
    *(uint64_t*)0x7fff001feda8 = v2952;

    // 0x18057fce5: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = t382;
    *(uint8_t*)0x7fff001fedc6 = t383;
    *(uint8_t*)0x7fff001fedc5 = t384;
    *(uint8_t*)0x7fff001fedc4 = t385;
    *(uint8_t*)0x7fff001fedc3 = t386;
    *(uint8_t*)0x7fff001fedc2 = t387;
    *(uint8_t*)0x7fff001fedc1 = t388;
    *(uint64_t*)0x7fff001fedc0 = v2965;

    // 0x18057fcf0: mov qword ptr [rbp - 0x110], r15
    *(uint8_t*)0x7fff001fed27 = t389;
    *(uint8_t*)0x7fff001fed26 = t390;
    *(uint8_t*)0x7fff001fed25 = t391;
    *(uint8_t*)0x7fff001fed24 = t392;
    *(uint8_t*)0x7fff001fed23 = t393;
    *(uint8_t*)0x7fff001fed22 = t394;
    *(uint8_t*)0x7fff001fed21 = t395;
    *(uint64_t*)0x7fff001fed20 = v2978;

    // 0x18057fcfe: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = t396;
    *(uint8_t*)0x7fff001fed6e = t397;
    *(uint8_t*)0x7fff001fed6d = t398;
    *(uint8_t*)0x7fff001fed6c = t399;
    *(uint8_t*)0x7fff001fed6b = t400;
    *(uint8_t*)0x7fff001fed6a = t401;
    *(uint8_t*)0x7fff001fed69 = t402;
    *(uint64_t*)0x7fff001fed68 = v2991;

    // 0x18057fd0c: mov qword ptr [rbp - 0x60], r13
    *(uint8_t*)0x7fff001fedd7 = t403;
    *(uint8_t*)0x7fff001fedd6 = t404;
    *(uint8_t*)0x7fff001fedd5 = t405;
    *(uint8_t*)0x7fff001fedd4 = t406;
    *(uint8_t*)0x7fff001fedd3 = t407;
    *(uint8_t*)0x7fff001fedd2 = t408;
    *(uint8_t*)0x7fff001fedd1 = t409;
    *(uint64_t*)0x7fff001fedd0 = v3004;

    // 0x18057fd17: mov qword ptr [rbp - 0x118], rdi
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x60;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x4;
    *(uint64_t*)0x7fff001fed18 = v3017;

    // 0x18057fd25: mov qword ptr [rbp - 0x80], r9
    *(uint8_t*)0x7fff001fedb7 = t410;
    *(uint8_t*)0x7fff001fedb6 = t411;
    *(uint8_t*)0x7fff001fedb5 = t412;
    *(uint8_t*)0x7fff001fedb4 = t413;
    *(uint8_t*)0x7fff001fedb3 = t414;
    *(uint8_t*)0x7fff001fedb2 = t415;
    *(uint8_t*)0x7fff001fedb1 = t416;
    *(uint64_t*)0x7fff001fedb0 = v3030;

    // 0x18057fd37: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v3045;

    // 0x18057fd45: mov qword ptr [rbp - 0xa8], r10
    *(uint8_t*)0x7fff001fed8f = t417;
    *(uint8_t*)0x7fff001fed8e = t418;
    *(uint8_t*)0x7fff001fed8d = t419;
    *(uint8_t*)0x7fff001fed8c = t420;
    *(uint8_t*)0x7fff001fed8b = t421;
    *(uint8_t*)0x7fff001fed8a = t422;
    *(uint8_t*)0x7fff001fed89 = t423;
    *(uint64_t*)0x7fff001fed88 = v3058;

    // 0x18057fd56: mov qword ptr [rdx + rcx], rsi
    *(uint8_t*)0x7fff001fed4f = t382;
    *(uint8_t*)0x7fff001fed4e = t383;
    *(uint8_t*)0x7fff001fed4d = t384;
    *(uint8_t*)0x7fff001fed4c = t385;
    *(uint8_t*)0x7fff001fed4b = t386;
    *(uint8_t*)0x7fff001fed4a = t387;
    *(uint8_t*)0x7fff001fed49 = t388;
    *(uint64_t*)0x7fff001fed48 = v2965;

    // 0x18057fd8e: mov qword ptr [rdx + rcx], r15
    *(uint8_t*)0x7fff001fed4f = t389;
    *(uint8_t*)0x7fff001fed4e = t390;
    *(uint8_t*)0x7fff001fed4d = t391;
    *(uint8_t*)0x7fff001fed4c = t392;
    *(uint8_t*)0x7fff001fed4b = t393;
    *(uint8_t*)0x7fff001fed4a = t394;
    *(uint8_t*)0x7fff001fed49 = t395;
    *(uint64_t*)0x7fff001fed48 = v2978;

    // 0x18057fdc6: mov qword ptr [rdx + rcx], r11
    *(uint8_t*)0x7fff001fed4f = t424;
    *(uint8_t*)0x7fff001fed4e = t425;
    *(uint8_t*)0x7fff001fed4d = t426;
    *(uint8_t*)0x7fff001fed4c = t427;
    *(uint8_t*)0x7fff001fed4b = t428;
    *(uint8_t*)0x7fff001fed4a = t429;
    *(uint8_t*)0x7fff001fed49 = t430;
    *(uint64_t*)0x7fff001fed48 = v3043;

    // 0x18057fdfe: mov qword ptr [rdx + rcx], rdi
    *(uint64_t*)0x7fff001fed48 = v3017;

    // 0x18057fe36: mov qword ptr [rdx + rcx], r9
    *(uint8_t*)0x7fff001fed4f = t410;
    *(uint8_t*)0x7fff001fed4e = t411;
    *(uint8_t*)0x7fff001fed4d = t412;
    *(uint8_t*)0x7fff001fed4c = t413;
    *(uint8_t*)0x7fff001fed4b = t414;
    *(uint8_t*)0x7fff001fed4a = t415;
    *(uint8_t*)0x7fff001fed49 = t416;
    *(uint64_t*)0x7fff001fed48 = v3030;

    // 0x18057fe6e: mov qword ptr [rdx + rcx], rbx
    *(uint8_t*)0x7fff001fed4f = t354;
    *(uint8_t*)0x7fff001fed4e = t355;
    *(uint8_t*)0x7fff001fed4d = t356;
    *(uint8_t*)0x7fff001fed4c = t357;
    *(uint8_t*)0x7fff001fed4b = t358;
    *(uint8_t*)0x7fff001fed4a = t359;
    *(uint8_t*)0x7fff001fed49 = t360;
    *(uint64_t*)0x7fff001fed48 = v2807;

    // 0x18057fea6: mov qword ptr [rdx + rcx], r10
    *(uint8_t*)0x7fff001fed4f = t417;
    *(uint8_t*)0x7fff001fed4e = t418;
    *(uint8_t*)0x7fff001fed4d = t419;
    *(uint8_t*)0x7fff001fed4c = t420;
    *(uint8_t*)0x7fff001fed4b = t421;
    *(uint8_t*)0x7fff001fed4a = t422;
    *(uint8_t*)0x7fff001fed49 = t423;
    *(uint64_t*)0x7fff001fed48 = v3058;

    // 0x18057fede: mov qword ptr [rdx + rcx], r13
    *(uint8_t*)0x7fff001fed4f = t403;
    *(uint8_t*)0x7fff001fed4e = t404;
    *(uint8_t*)0x7fff001fed4d = t405;
    *(uint8_t*)0x7fff001fed4c = t406;
    *(uint8_t*)0x7fff001fed4b = t407;
    *(uint8_t*)0x7fff001fed4a = t408;
    *(uint8_t*)0x7fff001fed49 = t409;
    *(uint64_t*)0x7fff001fed48 = v3004;

    // 0x18057ff30: mov qword ptr [rsi + rdx], rdi
    *(uint64_t*)0x7fff001fed48 = v3576;

    // 0x18057ff73: mov qword ptr [rcx + rdi], rdx
    *(uint64_t*)0x7fff001fed48 = v3557;

    // 0x18057ff83: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xb9eebb9c04750dac;

    // 0x18057ff8a: mov qword ptr [rbp - 0x50], r11
    *(uint8_t*)0x7fff001fede7 = t424;
    *(uint8_t*)0x7fff001fede6 = t425;
    *(uint8_t*)0x7fff001fede5 = t426;
    *(uint8_t*)0x7fff001fede4 = t427;
    *(uint8_t*)0x7fff001fede3 = t428;
    *(uint8_t*)0x7fff001fede2 = t429;
    *(uint8_t*)0x7fff001fede1 = t430;
    *(uint64_t*)0x7fff001fede0 = v3043;

    // 0x18057ffa6: cmp rcx, 0x10
    *(bytes<0>*)<sym> = t431;

    // 0x18057ffaa: mov edx, r13d
    *(bytes<0>*)<sym> = t432;

    // 0x18057ffad: adc edx, 0
    *(bytes<0>*)<sym> = t433;

    // 0x18057fffb: mov qword ptr [rbp - 0xd0], r14
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x7f;
    *(uint8_t*)0x7fff001fed64 = 0xff;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x1f;
    *(uint8_t*)0x7fff001fed61 = 0xf0;
    *(uint64_t*)0x7fff001fed60 = v2846;

    // 0x180580017: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0xda;
    *(uint8_t*)0x7fff001fed96 = 0x64;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x67;
    *(uint8_t*)0x7fff001fed93 = 0xf1;
    *(uint8_t*)0x7fff001fed92 = 0x5;
    *(uint8_t*)0x7fff001fed91 = 0xc4;
    *(uint64_t*)0x7fff001fed90 = v3865;

    // 0x18058004f: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v3680;

    // 0x180580056: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v3932;

    // 0x180580112: mov qword ptr [rbp - 0x40], rdi
    *(uint64_t*)0x7fff001fedf0 = v4147;

    // 0x180580119: mov qword ptr [rbp - 0x108], r14
    *(uint8_t*)0x7fff001fed2f = t434;
    *(uint8_t*)0x7fff001fed2e = t435;
    *(uint8_t*)0x7fff001fed2d = t436;
    *(uint8_t*)0x7fff001fed2c = t437;
    *(uint8_t*)0x7fff001fed2b = t438;
    *(uint8_t*)0x7fff001fed2a = t439;
    *(uint8_t*)0x7fff001fed29 = t440;
    *(uint64_t*)0x7fff001fed28 = v4162;

    // 0x180580142: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v4213;

    // 0x180580187: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v4300;

    // 0x1805801ce: cmp r15, rcx
    *(bytes<0>*)<sym> = t441;

    // 0x1805801d4: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v4404;

    // 0x1805801e0: and eax, ebx
    *(bytes<0>*)<sym> = t442;

    // 0x1805801e5: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t443;
    *(uint8_t*)0x7fff001fedee = t444;
    *(uint8_t*)0x7fff001feded = t445;
    *(uint8_t*)0x7fff001fedec = t446;
    *(uint8_t*)0x7fff001fedeb = t447;
    *(uint8_t*)0x7fff001fedea = t448;
    *(uint8_t*)0x7fff001fede9 = t449;
    *(uint64_t*)0x7fff001fede8 = v4422;

    // 0x18058029e: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v4635;

    // 0x1805802f5: cmp r15, rax
    *(bytes<0>*)<sym> = 0xce05df1c680fe529;

    // 0x180580309: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v4757;

    // 0x180580360: mov qword ptr [rbp - 0x78], r12
    *(uint8_t*)0x7fff001fedbf = 0x6a;
    *(uint8_t*)0x7fff001fedbe = 0x4e;
    *(uint8_t*)0x7fff001fedbd = 0xfb;
    *(uint8_t*)0x7fff001fedbc = 0x26;
    *(uint8_t*)0x7fff001fedbb = 0x4b;
    *(uint8_t*)0x7fff001fedba = 0xa2;
    *(uint8_t*)0x7fff001fedb9 = 0x9;
    *(uint64_t*)0x7fff001fedb8 = v2848;

    // 0x180580364: cmp r12, rax
    *(bytes<0>*)<sym> = 0xdd77bb6ac485fc50;

    // 0x180580435: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v5112;

    // 0x18058047a: mov qword ptr [rcx + r10], r12
    *(uint8_t*)0x7fff001fed4f = 0xe6;
    *(uint8_t*)0x7fff001fed4e = 0xa4;
    *(uint8_t*)0x7fff001fed4d = 0x81;
    *(uint8_t*)0x7fff001fed4c = 0x68;
    *(uint8_t*)0x7fff001fed4b = 0xf0;
    *(uint8_t*)0x7fff001fed4a = 0xe5;
    *(uint8_t*)0x7fff001fed49 = 0xbc;
    *(uint64_t*)0x7fff001fed48 = v5180;

    // 0x180580495: cmp r15, rax
    *(bytes<0>*)<sym> = t450;

    // 0x1805804a9: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5234;

    // 0x1805805c2: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v5568;

    // 0x180580612: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x238829103a0a8cd6;

    // 0x180580644: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5720;

    // 0x18058068c: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t451;
    *(uint8_t*)0x7fff001fed36 = t452;
    *(uint8_t*)0x7fff001fed35 = t453;
    *(uint8_t*)0x7fff001fed34 = t454;
    *(uint8_t*)0x7fff001fed33 = t455;
    *(uint8_t*)0x7fff001fed32 = t456;
    *(uint8_t*)0x7fff001fed31 = t457;
    *(uint64_t*)0x7fff001fed30 = v5828;

    // 0x1805806a2: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = t458;
    *(uint8_t*)0x7fff001fee2e = t459;
    *(uint8_t*)0x7fff001fee2d = t460;
    *(uint8_t*)0x7fff001fee2c = t461;
    *(uint8_t*)0x7fff001fee2b = t462;
    *(uint8_t*)0x7fff001fee2a = t463;
    *(uint8_t*)0x7fff001fee29 = t464;
    *(uint64_t*)0x7fff001fee28 = v5860;

    // 0x1805806c7: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v5890;

    // 0x1805806d1: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001fedff = t465;
    *(uint8_t*)0x7fff001fedfe = t466;
    *(uint8_t*)0x7fff001fedfd = t467;
    *(uint8_t*)0x7fff001fedfc = t468;
    *(uint8_t*)0x7fff001fedfb = t469;
    *(uint8_t*)0x7fff001fedfa = t470;
    *(uint8_t*)0x7fff001fedf9 = t471;
    *(uint64_t*)0x7fff001fedf8 = v5910;

    // 0x1805806fd: mov edx, r10d
    *(bytes<0>*)<sym> = t472;

    // 0x180580700: or edx, esi
    *(bytes<0>*)<sym> = t473;

    // 0x180580702: lea ebx, [r10 + rsi]
    *(bytes<0>*)<sym> = t474;

    // 0x18058070c: and ebx, r9d
    *(bytes<0>*)<sym> = t475;

    // 0x18058070f: neg edx
    *(bytes<0>*)<sym> = t476;

    // 0x180580711: lea r8d, [r10 + rdx]
    *(bytes<0>*)<sym> = t477;

    // 0x180580715: add r8d, 0x1ff
    *(bytes<0>*)<sym> = t478;

    // 0x18058071f: and r8d, r9d
    *(bytes<0>*)<sym> = t479;

    // 0x18058072d: cmp ebx, esi
    *(bytes<0>*)<sym> = t480;

    // 0x180580735: cmp r8d, ebx
    *(bytes<0>*)<sym> = t481;

    // 0x18058073c: mov r11d, r10d
    *(bytes<0>*)<sym> = t482;

    // 0x18058073f: sub r11d, esi
    *(bytes<0>*)<sym> = t483;

    // 0x18058074c: mov ebx, r15d
    *(bytes<0>*)<sym> = t484;

    // 0x18058074f: shr ebx, 0x16
    *(bytes<0>*)<sym> = t485;

    // 0x180580755: mov r15d, r10d
    *(bytes<0>*)<sym> = t482;

    // 0x180580758: add r15d, ebx
    *(bytes<0>*)<sym> = t486;

    // 0x18058075f: and r9d, r10d
    *(bytes<0>*)<sym> = t487;

    // 0x180580765: cmp r11d, r15d
    *(bytes<0>*)<sym> = t488;

    // 0x180580777: mov qword ptr [rbp - 0x40], r11
    *(uint8_t*)0x7fff001fedf7 = 0xe6;
    *(uint8_t*)0x7fff001fedf6 = 0xa4;
    *(uint8_t*)0x7fff001fedf5 = 0x81;
    *(uint8_t*)0x7fff001fedf4 = 0x68;
    *(uint8_t*)0x7fff001fedf3 = 0xf0;
    *(uint8_t*)0x7fff001fedf2 = 0xe5;
    *(uint8_t*)0x7fff001fedf1 = 0xbc;
    *(uint64_t*)0x7fff001fedf0 = v6140;

    // 0x180580782: add ebx, esi
    *(bytes<0>*)<sym> = t489;

    // 0x180580788: and r15d, esi
    *(bytes<0>*)<sym> = t490;

    // 0x18058078b: or r15d, r10d
    *(bytes<0>*)<sym> = t491;

    // 0x18058078e: sub r9d, r15d
    *(bytes<0>*)<sym> = t492;

    // 0x1805807ee: mov qword ptr [rbp - 0x28], r8
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6295;

    // 0x1805807f2: cmp rdi, 0x18
    *(bytes<0>*)<sym> = t493;

    // 0x1805807f6: adc r13d, 0
    *(bytes<0>*)<sym> = t494;

    // 0x18058085f: and r8d, 0x1ab5811
    *(bytes<0>*)<sym> = t495;

    // 0x180580866: cmp rdx, rdi
    *(bytes<0>*)<sym> = t496;

    // 0x180580869: adc r13d, 0
    *(bytes<0>*)<sym> = t497;

    // 0x180580870: cmp rdx, rax
    *(bytes<0>*)<sym> = t498;

    // 0x180580873: sbb r13d, r8d
    *(bytes<0>*)<sym> = t499;

    // 0x18058087d: mov qword ptr [rcx], r12
    *(uint8_t*)0x7fff001fee47 = t500;
    *(uint8_t*)0x7fff001fee46 = t501;
    *(uint8_t*)0x7fff001fee45 = t502;
    *(uint8_t*)0x7fff001fee44 = t503;
    *(uint8_t*)0x7fff001fee43 = t504;
    *(uint8_t*)0x7fff001fee42 = t505;
    *(uint8_t*)0x7fff001fee41 = t506;
    *(uint64_t*)0x7fff001fee40 = v5836;

    // 0x180580880: mov qword ptr [rcx + 0x38], rsi
    *(uint8_t*)0x7fff001fee7f = t507;
    *(uint8_t*)0x7fff001fee7e = t508;
    *(uint8_t*)0x7fff001fee7d = t509;
    *(uint8_t*)0x7fff001fee7c = t510;
    *(uint8_t*)0x7fff001fee7b = t511;
    *(uint8_t*)0x7fff001fee7a = t512;
    *(uint8_t*)0x7fff001fee79 = t513;
    *(uint64_t*)0x7fff001fee78 = v6389;

    // 0x180580884: add r13d, 0x2d5ac08
    *(bytes<0>*)<sym> = t514;

    // 0x1805808dc: mov qword ptr [rbp - 0xf8], rdi
    *(uint8_t*)0x7fff001fed3f = 0xee;
    *(uint8_t*)0x7fff001fed3e = 0x4b;
    *(uint8_t*)0x7fff001fed3d = 0x62;
    *(uint8_t*)0x7fff001fed3c = 0xe1;
    *(uint8_t*)0x7fff001fed3b = 0x17;
    *(uint8_t*)0x7fff001fed3a = 0x61;
    *(uint8_t*)0x7fff001fed39 = 0xdd;
    *(uint64_t*)0x7fff001fed38 = v6632;

    // 0x1805808f0: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = 0x18;
    *(uint8_t*)0x7fff001fede6 = 0x5c;
    *(uint8_t*)0x7fff001fede5 = 0xff;
    *(uint8_t*)0x7fff001fede4 = 0x95;
    *(uint8_t*)0x7fff001fede3 = 0xef;
    *(uint8_t*)0x7fff001fede2 = 0xbb;
    *(uint8_t*)0x7fff001fede1 = 0xaa;
    *(uint64_t*)0x7fff001fede0 = v6653;

    // 0x1805808f6: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x3;
    *(uint8_t*)0x7fff001fed42 = 0xbe;
    *(uint8_t*)0x7fff001fed41 = 0xee;
    *(uint64_t*)0x7fff001fed40 = v6672;

    // 0x180580945: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t515;
    *(uint8_t*)0x7fff001fedd6 = t516;
    *(uint8_t*)0x7fff001fedd5 = t517;
    *(uint8_t*)0x7fff001fedd4 = t518;
    *(uint8_t*)0x7fff001fedd3 = t519;
    *(uint8_t*)0x7fff001fedd2 = t520;
    *(uint8_t*)0x7fff001fedd1 = t521;
    *(uint64_t*)0x7fff001fedd0 = v6786;

    // 0x180580970: or qword ptr [rbp - 8], r11
    *(uint8_t*)0x7fff001fee2f = t522;
    *(uint8_t*)0x7fff001fee2e = t523;
    *(uint8_t*)0x7fff001fee2d = t524;
    *(uint8_t*)0x7fff001fee2c = t525;
    *(uint8_t*)0x7fff001fee2b = t526;
    *(uint8_t*)0x7fff001fee2a = t527;
    *(uint8_t*)0x7fff001fee29 = t528;
    *(uint64_t*)0x7fff001fee28 = t226;

    // 0x180580977: mov qword ptr [rbp - 0x10], r10
    *(uint8_t*)0x7fff001fee27 = t529;
    *(uint8_t*)0x7fff001fee26 = t530;
    *(uint8_t*)0x7fff001fee25 = t531;
    *(uint8_t*)0x7fff001fee24 = t532;
    *(uint8_t*)0x7fff001fee23 = t533;
    *(uint8_t*)0x7fff001fee22 = t534;
    *(uint8_t*)0x7fff001fee21 = t535;
    *(uint64_t*)0x7fff001fee20 = v6862;

    // 0x1805809b8: mov qword ptr [rbp - 0x48], r12
    *(uint8_t*)0x7fff001fedef = t536;
    *(uint8_t*)0x7fff001fedee = t537;
    *(uint8_t*)0x7fff001feded = t538;
    *(uint8_t*)0x7fff001fedec = t539;
    *(uint8_t*)0x7fff001fedeb = t540;
    *(uint8_t*)0x7fff001fedea = t541;
    *(uint8_t*)0x7fff001fede9 = t542;
    *(uint64_t*)0x7fff001fede8 = v6943;

    // 0x1805809cd: mov qword ptr [rbp - 0x88], r8
    *(uint8_t*)0x7fff001fedaf = t543;
    *(uint8_t*)0x7fff001fedae = t544;
    *(uint8_t*)0x7fff001fedad = t545;
    *(uint8_t*)0x7fff001fedac = t546;
    *(uint8_t*)0x7fff001fedab = t547;
    *(uint8_t*)0x7fff001fedaa = t548;
    *(uint8_t*)0x7fff001feda9 = t549;
    *(uint64_t*)0x7fff001feda8 = v6984;

    // 0x1805809e5: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t550;
    *(uint8_t*)0x7fff001fee06 = t551;
    *(uint8_t*)0x7fff001fee05 = t552;
    *(uint8_t*)0x7fff001fee04 = t553;
    *(uint8_t*)0x7fff001fee03 = t554;
    *(uint8_t*)0x7fff001fee02 = t555;
    *(uint8_t*)0x7fff001fee01 = t556;
    *(uint64_t*)0x7fff001fee00 = v7013;

    // 0x180580a01: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v7038;

    // 0x180580a08: mov qword ptr [rbp - 0x68], r15
    *(uint8_t*)0x7fff001fedcf = t557;
    *(uint8_t*)0x7fff001fedce = t558;
    *(uint8_t*)0x7fff001fedcd = t559;
    *(uint8_t*)0x7fff001fedcc = t560;
    *(uint8_t*)0x7fff001fedcb = t561;
    *(uint8_t*)0x7fff001fedca = t562;
    *(uint8_t*)0x7fff001fedc9 = t563;
    *(uint64_t*)0x7fff001fedc8 = v7056;

    // 0x180580a20: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v7092;

    // 0x180580a9a: mov qword ptr [r12 + 0x78], rax
    *(uint8_t*)0x7fff001feebf = t564;
    *(uint8_t*)0x7fff001feebe = t565;
    *(uint8_t*)0x7fff001feebd = t566;
    *(uint8_t*)0x7fff001feebc = t567;
    *(uint8_t*)0x7fff001feebb = t568;
    *(uint8_t*)0x7fff001feeba = t569;
    *(uint8_t*)0x7fff001feeb9 = t570;
    *(uint64_t*)0x7fff001feeb8 = v7254;

    // 0x180580b0c: mov qword ptr [r12 + 0x80], rdx
    *(uint8_t*)0x7fff001feec7 = t571;
    *(uint8_t*)0x7fff001feec6 = t572;
    *(uint8_t*)0x7fff001feec5 = t573;
    *(uint8_t*)0x7fff001feec4 = t574;
    *(uint8_t*)0x7fff001feec3 = t575;
    *(uint8_t*)0x7fff001feec2 = t576;
    *(uint8_t*)0x7fff001feec1 = t577;
    *(uint64_t*)0x7fff001feec0 = v7410;

    // 0x180580bec: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = t578;
    *(uint8_t*)0x7fff001fee2e = t579;
    *(uint8_t*)0x7fff001fee2d = t580;
    *(uint8_t*)0x7fff001fee2c = t581;
    *(uint8_t*)0x7fff001fee2b = t582;
    *(uint8_t*)0x7fff001fee2a = t583;
    *(uint8_t*)0x7fff001fee29 = t584;
    *(uint64_t*)0x7fff001fee28 = v7625;

    // 0x180580c22: mov qword ptr [r12 + 0xc8], r13
    *(uint8_t*)0x7fff001fef0f = t585;
    *(uint8_t*)0x7fff001fef0e = t586;
    *(uint8_t*)0x7fff001fef0d = t587;
    *(uint8_t*)0x7fff001fef0c = t588;
    *(uint8_t*)0x7fff001fef0b = t589;
    *(uint8_t*)0x7fff001fef0a = t590;
    *(uint8_t*)0x7fff001fef09 = t591;
    *(uint64_t*)0x7fff001fef08 = v7679;

    // 0x180580c2e: mov qword ptr [r12 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = t592;
    *(uint8_t*)0x7fff001fef36 = t593;
    *(uint8_t*)0x7fff001fef35 = t594;
    *(uint8_t*)0x7fff001fef34 = t595;
    *(uint8_t*)0x7fff001fef33 = t596;
    *(uint8_t*)0x7fff001fef32 = t597;
    *(uint8_t*)0x7fff001fef31 = t598;
    *(uint64_t*)0x7fff001fef30 = v7698;

    // 0x180580c4d: mov qword ptr [r12 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = t599;
    *(uint8_t*)0x7fff001fef3e = t600;
    *(uint8_t*)0x7fff001fef3d = t601;
    *(uint8_t*)0x7fff001fef3c = t602;
    *(uint8_t*)0x7fff001fef3b = t603;
    *(uint8_t*)0x7fff001fef3a = t604;
    *(uint8_t*)0x7fff001fef39 = t605;
    *(uint64_t*)0x7fff001fef38 = v7732;

    // 0x180580ca0: mov qword ptr [r12 + 0x120], rsi
    *(uint8_t*)0x7fff001fef67 = t606;
    *(uint8_t*)0x7fff001fef66 = t607;
    *(uint8_t*)0x7fff001fef65 = t608;
    *(uint8_t*)0x7fff001fef64 = t609;
    *(uint8_t*)0x7fff001fef63 = t610;
    *(uint8_t*)0x7fff001fef62 = t611;
    *(uint8_t*)0x7fff001fef61 = t612;
    *(uint64_t*)0x7fff001fef60 = v7845;

    // 0x180580cac: mov qword ptr [r12 + 0x170], r9
    *(uint8_t*)0x7fff001fefb7 = t613;
    *(uint8_t*)0x7fff001fefb6 = t614;
    *(uint8_t*)0x7fff001fefb5 = t615;
    *(uint8_t*)0x7fff001fefb4 = t616;
    *(uint8_t*)0x7fff001fefb3 = t617;
    *(uint8_t*)0x7fff001fefb2 = t618;
    *(uint8_t*)0x7fff001fefb1 = t619;
    *(uint64_t*)0x7fff001fefb0 = v7864;

    // 0x180580cb7: mov qword ptr [r12 + 0x178], rdi
    *(uint8_t*)0x7fff001fefbf = t620;
    *(uint8_t*)0x7fff001fefbe = t621;
    *(uint8_t*)0x7fff001fefbd = t622;
    *(uint8_t*)0x7fff001fefbc = t623;
    *(uint8_t*)0x7fff001fefbb = t624;
    *(uint8_t*)0x7fff001fefba = t625;
    *(uint8_t*)0x7fff001fefb9 = t626;
    *(uint64_t*)0x7fff001fefb8 = v7883;

    // 0x180580cd7: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t627;
    *(uint8_t*)0x7fff001fefde = t628;
    *(uint8_t*)0x7fff001fefdd = t629;
    *(uint8_t*)0x7fff001fefdc = t630;
    *(uint8_t*)0x7fff001fefdb = t631;
    *(uint8_t*)0x7fff001fefda = t632;
    *(uint8_t*)0x7fff001fefd9 = t633;
    *(uint64_t*)0x7fff001fefd8 = v7912;

    // 0x18040730a: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x40;
    *(uint8_t*)0x7fff001fee39 = 0x73;
    *(uint64_t*)0x7fff001fee38 = 0x18040730f;

    // 0x180407317: call 0x1800e657e
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x40;
    *(uint8_t*)0x7fff001feff9 = 0x73;
    *(uint64_t*)0x7fff001feff8 = 0x18040731c;

    // 0x1800e657e: push r15
    *(uint8_t*)0x7fff001feff7 = t634;
    *(uint8_t*)0x7fff001feff6 = t635;
    *(uint8_t*)0x7fff001feff5 = t636;
    *(uint8_t*)0x7fff001feff4 = t637;
    *(uint8_t*)0x7fff001feff3 = t638;
    *(uint8_t*)0x7fff001feff2 = t639;
    *(uint8_t*)0x7fff001feff1 = t640;
    *(uint64_t*)0x7fff001feff0 = v8120;

    // 0x1800e6580: push r14
    *(uint8_t*)0x7fff001fefef = t641;
    *(uint8_t*)0x7fff001fefee = t642;
    *(uint8_t*)0x7fff001fefed = t643;
    *(uint8_t*)0x7fff001fefec = t644;
    *(uint8_t*)0x7fff001fefeb = t645;
    *(uint8_t*)0x7fff001fefea = t646;
    *(uint8_t*)0x7fff001fefe9 = t647;
    *(uint64_t*)0x7fff001fefe8 = v8124;

    // 0x1800e6582: push rsi
    *(uint8_t*)0x7fff001fefe7 = t648;
    *(uint8_t*)0x7fff001fefe6 = t649;
    *(uint8_t*)0x7fff001fefe5 = t650;
    *(uint8_t*)0x7fff001fefe4 = t651;
    *(uint8_t*)0x7fff001fefe3 = t652;
    *(uint8_t*)0x7fff001fefe2 = t653;
    *(uint8_t*)0x7fff001fefe1 = t654;
    *(uint64_t*)0x7fff001fefe0 = v8140;

    // 0x1800e6583: push rdi
    *(uint8_t*)0x7fff001fefdf = t655;
    *(uint8_t*)0x7fff001fefde = t656;
    *(uint8_t*)0x7fff001fefdd = t657;
    *(uint8_t*)0x7fff001fefdc = t658;
    *(uint8_t*)0x7fff001fefdb = t659;
    *(uint8_t*)0x7fff001fefda = t660;
    *(uint8_t*)0x7fff001fefd9 = t661;
    *(uint64_t*)0x7fff001fefd8 = v8098;

    // 0x1800e6584: push rbx
    *(uint8_t*)0x7fff001fefd7 = t662;
    *(uint8_t*)0x7fff001fefd6 = t663;
    *(uint8_t*)0x7fff001fefd5 = t664;
    *(uint8_t*)0x7fff001fefd4 = t665;
    *(uint8_t*)0x7fff001fefd3 = t666;
    *(uint8_t*)0x7fff001fefd2 = t667;
    *(uint8_t*)0x7fff001fefd1 = t668;
    *(uint64_t*)0x7fff001fefd0 = v8132;

    // 0x1800e6642: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x80;
    *(uint8_t*)0x7fff001fefaa = 0xe;
    *(uint8_t*)0x7fff001fefa9 = 0x66;
    *(uint64_t*)0x7fff001fefa8 = 0x1800e6645;

    // 0x256026c44e20ccb2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t669;
    *(uint8_t*)0x0 = t669;

    // 0x256026c44e20ccb4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t670;
    *(uint8_t*)0x0 = t670;

    // 0x256026c44e20ccb6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t671;
    *(uint8_t*)0x0 = t671;

    // 0x256026c44e20ccb8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t672;
    *(uint8_t*)0x0 = t672;

    // 0x256026c44e20ccba: add byte ptr [rax], al
    *(uint8_t*)0x0 = t673;
    *(uint8_t*)0x0 = t673;

    // 0x256026c44e20ccbc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t674;
    *(uint8_t*)0x0 = t674;

    // 0x256026c44e20ccbe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t675;
    *(uint8_t*)0x0 = t675;

    // 0x256026c44e20ccc0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t676;
    *(uint8_t*)0x0 = t676;

    // 0x256026c44e20ccc2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t677;
    *(uint8_t*)0x0 = t677;

    // 0x256026c44e20ccc4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t678;
    *(uint8_t*)0x0 = t678;

    // 0x256026c44e20ccc6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t679;
    *(uint8_t*)0x0 = t679;

    // 0x256026c44e20ccc8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t680;
    *(uint8_t*)0x0 = t680;

    // 0x256026c44e20ccca: add byte ptr [rax], al
    *(uint8_t*)0x0 = t681;
    *(uint8_t*)0x0 = t681;

    // 0x256026c44e20cccc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t682;
    *(uint8_t*)0x0 = t682;

    // 0x256026c44e20ccce: add byte ptr [rax], al
    *(uint8_t*)0x0 = t683;
    *(uint8_t*)0x0 = t683;

    // 0x256026c44e20ccd0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t684;
    *(uint8_t*)0x0 = t684;

    // 0x256026c44e20ccd2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t685;
    *(uint8_t*)0x0 = t685;

    // 0x256026c44e20ccd4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t686;
    *(uint8_t*)0x0 = t686;

    // 0x256026c44e20ccd6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t687;
    *(uint8_t*)0x0 = t687;

    // 0x256026c44e20ccd8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t688;
    *(uint8_t*)0x0 = t688;

    // 0x256026c44e20ccda: add byte ptr [rax], al
    *(uint8_t*)0x0 = t689;
    *(uint8_t*)0x0 = t689;

    // 0x256026c44e20ccdc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t690;
    *(uint8_t*)0x0 = t690;

    // 0x256026c44e20ccde: add byte ptr [rax], al
    *(uint8_t*)0x0 = t691;
    *(uint8_t*)0x0 = t691;

    // 0x256026c44e20cce0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t692;
    *(uint8_t*)0x0 = t692;

    // 0x256026c44e20cce2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t693;
    *(uint8_t*)0x0 = t693;

    // 0x256026c44e20cce4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t694;
    *(uint8_t*)0x0 = t694;

    // 0x256026c44e20cce6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t695;
    *(uint8_t*)0x0 = t695;

    // 0x256026c44e20cce8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t696;
    *(uint8_t*)0x0 = t696;

    // 0x256026c44e20ccea: add byte ptr [rax], al
    *(uint8_t*)0x0 = t697;
    *(uint8_t*)0x0 = t697;

    // 0x256026c44e20ccec: add byte ptr [rax], al
    *(uint8_t*)0x0 = t698;
    *(uint8_t*)0x0 = t698;

    // 0x256026c44e20ccee: add byte ptr [rax], al
    *(uint8_t*)0x0 = t699;
    *(uint8_t*)0x0 = t699;

    // 0x256026c44e20ccf0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t700;
    *(uint8_t*)0x0 = t700;

    // 0x256026c44e20ccf2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t701;
    *(uint8_t*)0x0 = t701;

    // 0x256026c44e20ccf4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t702;
    *(uint8_t*)0x0 = t702;

    // 0x256026c44e20ccf6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t703;
    *(uint8_t*)0x0 = t703;

    // 0x256026c44e20ccf8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t704;
    *(uint8_t*)0x0 = t704;

    // 0x256026c44e20ccfa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t705;
    *(uint8_t*)0x0 = t705;

    // 0x256026c44e20ccfc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t706;
    *(uint8_t*)0x0 = t706;

    // 0x256026c44e20ccfe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t707;
    *(uint8_t*)0x0 = t707;

    // 0x256026c44e20cd00: add byte ptr [rax], al
    *(uint8_t*)0x0 = t708;
    *(uint8_t*)0x0 = t708;

    // 0x256026c44e20cd02: add byte ptr [rax], al
    *(uint8_t*)0x0 = t709;
    *(uint8_t*)0x0 = t709;

    // 0x256026c44e20cd04: add byte ptr [rax], al
    *(uint8_t*)0x0 = t710;
    *(uint8_t*)0x0 = t710;

    // 0x256026c44e20cd06: add byte ptr [rax], al
    *(uint8_t*)0x0 = t711;
    *(uint8_t*)0x0 = t711;
```
