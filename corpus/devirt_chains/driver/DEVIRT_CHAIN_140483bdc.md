# Devirtualized pseudocode — chain driver_140483bdc

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140483bdc` |
| seed | `0xbe6d5d21dfdcb969` |
| insns_emulated | `4000` |
| expected_insns | `1092` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x7cce8ce8dd01005a` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1038 |
| raw mem_writes | 6833 |
| stmts after lifting | 7871 |
| constant-only writes before fold | 6906 |
| constant-only writes after fold  | 6906 |
| byte-stores coalesced | 105 |
| stmts killed by DCE | 6330 |
| CSE duplicate RHS avoided | 38 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.17 |

## Final register state (meta.final_regs)

```
   rax = 0x7cce8ce8dd00ea1e
   rcx = 0x600000000400
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x7cce8ce8dd01005c
```

## CSE common sub-expressions

```
    t1 = zext<?>(v3094)
    t2 = (v4354 & v4350)
    t3 = (v4379 >> 0x22)
    t4 = zext<?>(v4421)
    t5 = zext<?>(v4424)
    t6 = zext<?>(v4495)
    t7 = (v4508 >> 0x19)
    t8 = zext<?>(v4533)
    t9 = zext<?>(v4541)
   t10 = (v4419 >> 0x1a)
   t11 = zext<?>(v4565)
   t12 = zext<?>(v4568)
   t13 = zext<?>(v4631)
   t14 = zext<?>(v4655)
   t15 = (v4647 << 0x1a)
   t16 = (v4542 | v4663)
   t17 = (v4700 >> 0x33)
   t18 = (v4702 >> 0x34)
   t19 = concat(0x0, (((~(v4743) & ~(v4747)) == 1) ? 0x1 : 0x0))
   t20 = zext<?>(v4782)
   t21 = zext<?>(v4861)
   t22 = zext<?>(v4870)
   t23 = (v4887 & v4670)
   t24 = (v4879 << 0x34)
   t25 = (v4889 | v4896)
   t26 = (v4944 + v4910)
   t27 = (v5034 ^ v5030)
   t28 = (v5036 * v5030)
   t29 = (v5047 >> 0x3c)
   t30 = (v5056 >> 0x20)
   t31 = (v5058 >> (zext<64>(extract<7:0>(v5049)) & 0x3f))
   t32 = (v5065 ^ v5043)
   t33 = (v5083 ^ v5081)
   t34 = (v5085 * v5081)
   t35 = (v5096 >> 0x3c)
   t36 = (v5105 >> 0x20)
   t37 = (v5107 >> (zext<64>(extract<7:0>(v5098)) & 0x3f))
   t38 = (v5079 * v5030)
   t39 = (v5114 ^ v5092)
   t40 = (v5125 * v5081)
   t41 = (v5138 ^ v5136)
   t42 = (v5140 * v5136)
   t43 = (v5151 >> 0x3c)
   t44 = (v5160 >> 0x20)
   t45 = (v5162 >> (zext<64>(extract<7:0>(v5153)) & 0x3f))
   t46 = (v5169 ^ v5147)
   t47 = (v5176 * v5136)
   t48 = (v5183 ^ v5132)
   t49 = (v5194 ^ v5187)
   t50 = (v5205 ^ v5203)
   t51 = (v5207 * v5203)
   t52 = (v5218 >> 0x3c)
   t53 = (v5227 >> 0x20)
   t54 = (v5229 >> (zext<64>(extract<7:0>(v5220)) & 0x3f))
   t55 = (v5236 ^ v5214)
   t56 = (v5243 * v5203)
   t57 = (v5250 ^ v5132)
   t58 = (v5261 ^ v5254)
   t59 = (v5121 ^ v5132)
   t60 = (v5288 + v5270)
   t61 = (v5263 | v5196)
   t62 = concat(0x0, ((v5310 == 1) ? 0x1 : 0x0))
   t63 = (v5316 ^ v5314)
   t64 = (v5318 * v5314)
   t65 = (v5329 >> 0x3c)
   t66 = (v5338 >> 0x20)
   t67 = (v5340 >> (zext<64>(extract<7:0>(v5331)) & 0x3f))
   t68 = (v5347 ^ v5325)
   t69 = (v5354 * v5314)
   t70 = (v5361 ^ v5132)
   t71 = concat(0x0, ((v5380 == 1) ? 0x1 : 0x0))
   t72 = zext<?>(v5386)
   t73 = (v5290 * v5394)
   t74 = (v5622 - v5594)
   t75 = (v5632 + v5594)
   t76 = (v5830 - v5822)
   t77 = (v5840 + v5832)
   t78 = (v5866 ^ v5862)
   t79 = (v5868 * v5862)
   t80 = (v5879 >> 0x3c)
   t81 = (v5888 >> 0x20)
   t82 = (v5890 >> (zext<64>(extract<7:0>(v5881)) & 0x3f))
   t83 = (v5897 ^ v5875)
   t84 = (v5913 ^ v5911)
   t85 = (v5917 * v5911)
   t86 = (v5928 >> 0x3c)
   t87 = (v5937 >> 0x20)
   t88 = (v5939 >> (zext<64>(extract<7:0>(v5930)) & 0x3f))
   t89 = (v5904 * v5862)
   t90 = (v5946 ^ v5924)
   t91 = (v5957 * v5911)
   t92 = (v5964 ^ v5953)
   t93 = (v5977 ^ v5975)
   t94 = (v5979 * v5975)
   t95 = (v5990 >> 0x3c)
   t96 = (v5999 >> 0x20)
   t97 = (v6001 >> (zext<64>(extract<7:0>(v5992)) & 0x3f))
   t98 = (v6015 ^ v5968)
   t99 = (v6008 ^ v5986)
  t100 = (v6024 * v5975)
  t101 = (v6031 ^ v5953)
  t102 = (v6042 ^ v6035)
  t103 = (v6060 - v5854)
  t104 = (v6044 | v6017)
  t105 = concat(extract<63:8>(v6087), ((v6092 == 1) ? 0x1 : 0x0))
  t106 = (v6100 ^ v6096)
  t107 = (v6102 * v6096)
  t108 = (v6113 >> 0x3c)
  t109 = (v6122 >> 0x20)
  t110 = (v6124 >> (zext<64>(extract<7:0>(v6115)) & 0x3f))
  t111 = concat(extract<63:8>(v6087), 0x0)
  t112 = (v6131 ^ v6109)
  t113 = (v6160 * v6096)
  t114 = (v6167 ^ v5953)
  t115 = concat(0x0, ((v6186 == 1) ? 0x1 : 0x0))
  t116 = (v6216 ^ v6214)
  t117 = (v6218 * v6214)
  t118 = (v6229 >> 0x3c)
  t119 = (v6238 >> 0x20)
  t120 = (v6240 >> (zext<64>(extract<7:0>(v6231)) & 0x3f))
  t121 = (v6247 ^ v6225)
  t122 = (v6254 * v6214)
  t123 = (v6261 ^ v5953)
  t124 = (v6283 - v5854)
  t125 = (v6301 + v6293)
  t126 = (v6523 - v6515)
  t127 = (v6698 - v5854)
  t128 = (v6737 + v6729)
  t129 = (v6515 + v2792)
  t130 = (v6763 + v6755)
  t131 = (v6847 * v5387)
  t132 = (v6870 - v6853)
  t133 = (v6849 + v6880)
  t134 = (v6839 - v6897)
  t135 = (v6924 - v6853)
  t136 = (v6951 - v6853)
  t137 = (v6853 + v6880)
  t138 = (v6926 - v6880)
  t139 = (v6958 - v6880)
  t140 = zext<?>(v7185)
  t141 = zext<?>(v7193)
  t142 = zext<?>(v7198)
  t143 = (v7207 - v7183)
  t144 = zext<?>(v7229)
  t145 = zext<?>(v7234)
  t146 = zext<?>(v7242)
  t147 = zext<?>(v7250)
  t148 = (v7269 >> 0x17)
  t149 = zext<?>(v7278)
  t150 = zext<?>(v7281)
  t151 = zext<?>(v7289)
  t152 = zext<?>(v7292)
  t153 = concat(0x0, (((~(v7309) & ~(v7313)) == 1) ? 0x1 : 0x0))
  t154 = concat(0x0, (((~(v7326) & ~(v7330)) == 1) ? 0x1 : 0x0))
  t155 = zext<?>(v7334)
  t156 = zext<?>(v7345)
  t157 = zext<?>(v7353)
  t158 = zext<?>(v7362)
  t159 = zext<?>(v7371)
  t160 = (v7363 << 0x17)
  t161 = (v7251 | v7379)
  t162 = (v7183 >> 0x2e)
  t163 = zext<?>(v7409)
  t164 = concat(0x0, (((~(v7426) & ~(v7430)) == 1) ? 0x1 : 0x0))
  t165 = zext<?>(v7434)
  t166 = concat(0x0, ((v7455 == 1) ? 0x1 : 0x0))
  t167 = zext<?>(v7459)
  t168 = zext<?>(v7467)
  t169 = concat(0x0, (((~(v7484) & ~(v7488)) == 1) ? 0x1 : 0x0))
  t170 = zext<?>(v7531)
  t171 = zext<?>(v7540)
  t172 = concat(0x0, ((v7561 == 1) ? 0x1 : 0x0))
  t173 = zext<?>(v7565)
  t174 = zext<?>(v7573)
  t175 = zext<?>(v7581)
  t176 = zext<?>(v7590)
  t177 = zext<?>(v7599)
  t178 = zext<?>(v7608)
  t179 = (v7386 & v7617)
  t180 = (v7609 << 0x2e)
  t181 = (v7619 | v7626)
  t182 = (v7642 - v7633)
  t183 = (v7654 + v7633)
  t184 = (v7668 | v7640)
  t185 = (v7666 + v7640)
  t186 = (v7677 - v7670)
  t187 = (v7691 - v7658)
  t188 = (v7681 & v7707)
  t189 = (v7679 >> 0x2a)
  t190 = zext<?>(v7743)
  t191 = zext<?>(v7759)
  t192 = (v7683 & v7707)
  t193 = zext<?>(v7783)
  t194 = (v7784 << 0x2a)
  t195 = (v7768 - v7658)
  t196 = (v7812 + v7805)
  t197 = (v7895 * v7897)
  t198 = (v7897 - v7885)
  t199 = (v7899 - v7885)
  t200 = (v8002 - v7666)
  t201 = (v8012 + v7666)
  t202 = (v8024 - v8016)
  t203 = (v8038 - v8016)
  t204 = (v8089 - v8087)
  t205 = (v8099 + v8091)
  t206 = (v8115 - v8087)
  t207 = (v8135 + v8133)
  t208 = (v8087 + v2792)
  t209 = (v8161 + v8153)
  t210 = (v8196 * v8198)
  t211 = (v8204 * v8198)
  t212 = (v8210 + v8206)
  t213 = (v8206 - v8220)
  t214 = (v8232 + v8224)
  t215 = (v8254 + v8246)
  t216 = (v8276 + v8268)
  t217 = (v8298 + v8290)
  t218 = (v8320 + v8312)
  t219 = (v8200 + v3066)
  t220 = (v8334 + v8220)
  t221 = (v8390 + v8382)
  t222 = (v8392 + v6790)
  t223 = extract<63:56>(v2048)
  t224 = extract<55:48>(v2048)
  t225 = extract<47:40>(v2048)
  t226 = extract<39:32>(v2048)
  t227 = extract<31:24>(v2048)
  t228 = extract<23:16>(v2048)
  t229 = extract<15:8>(v2048)
  t230 = extract<63:56>(v2050)
  t231 = extract<55:48>(v2050)
  t232 = extract<47:40>(v2050)
  t233 = extract<39:32>(v2050)
  t234 = extract<31:24>(v2050)
  t235 = extract<23:16>(v2050)
  t236 = extract<15:8>(v2050)
  t237 = extract<63:56>(v2054)
  t238 = extract<55:48>(v2054)
  t239 = extract<47:40>(v2054)
  t240 = extract<39:32>(v2054)
  t241 = extract<31:24>(v2054)
  t242 = extract<23:16>(v2054)
  t243 = extract<15:8>(v2054)
  t244 = extract<63:56>(v2058)
  t245 = extract<55:48>(v2058)
  t246 = extract<47:40>(v2058)
  t247 = extract<39:32>(v2058)
  t248 = extract<31:24>(v2058)
  t249 = extract<23:16>(v2058)
  t250 = extract<15:8>(v2058)
  t251 = extract<63:56>(v2056)
  t252 = extract<55:48>(v2056)
  t253 = extract<47:40>(v2056)
  t254 = extract<39:32>(v2056)
  t255 = extract<31:24>(v2056)
  t256 = extract<23:16>(v2056)
  t257 = extract<15:8>(v2056)
  t258 = extract<63:56>(v2051)
  t259 = extract<55:48>(v2051)
  t260 = extract<47:40>(v2051)
  t261 = extract<39:32>(v2051)
  t262 = extract<31:24>(v2051)
  t263 = extract<23:16>(v2051)
  t264 = extract<15:8>(v2051)
  t265 = extract<63:56>(v2053)
  t266 = extract<55:48>(v2053)
  t267 = extract<47:40>(v2053)
  t268 = extract<39:32>(v2053)
  t269 = extract<31:24>(v2053)
  t270 = extract<23:16>(v2053)
  t271 = extract<15:8>(v2053)
  t272 = extract<63:56>(v2055)
  t273 = extract<55:48>(v2055)
  t274 = extract<47:40>(v2055)
  t275 = extract<39:32>(v2055)
  t276 = extract<31:24>(v2055)
  t277 = extract<23:16>(v2055)
  t278 = extract<15:8>(v2055)
  t279 = extract<63:56>(v2057)
  t280 = extract<55:48>(v2057)
  t281 = extract<47:40>(v2057)
  t282 = extract<39:32>(v2057)
  t283 = extract<31:24>(v2057)
  t284 = extract<23:16>(v2057)
  t285 = extract<15:8>(v2057)
  t286 = extract<63:56>(v2403)
  t287 = extract<55:48>(v2403)
  t288 = extract<47:40>(v2403)
  t289 = extract<39:32>(v2403)
  t290 = extract<31:24>(v2403)
  t291 = extract<23:16>(v2403)
  t292 = extract<15:8>(v2403)
  t293 = extract<63:56>(v2059)
  t294 = extract<55:48>(v2059)
  t295 = extract<47:40>(v2059)
  t296 = extract<39:32>(v2059)
  t297 = extract<31:24>(v2059)
  t298 = extract<23:16>(v2059)
  t299 = extract<15:8>(v2059)
  t300 = extract<63:56>(v2049)
  t301 = extract<55:48>(v2049)
  t302 = extract<47:40>(v2049)
  t303 = extract<39:32>(v2049)
  t304 = extract<31:24>(v2049)
  t305 = extract<23:16>(v2049)
  t306 = extract<15:8>(v2049)
  t307 = extract<63:56>(v2977)
  t308 = extract<55:48>(v2977)
  t309 = extract<47:40>(v2977)
  t310 = extract<39:32>(v2977)
  t311 = extract<31:24>(v2977)
  t312 = extract<23:16>(v2977)
  t313 = extract<15:8>(v2977)
  t314 = extract<63:56>(v3025)
  t315 = extract<55:48>(v3025)
  t316 = extract<47:40>(v3025)
  t317 = extract<39:32>(v3025)
  t318 = extract<31:24>(v3025)
  t319 = extract<23:16>(v3025)
  t320 = extract<15:8>(v3025)
  t321 = extract<63:56>(v3038)
  t322 = extract<55:48>(v3038)
  t323 = extract<47:40>(v3038)
  t324 = extract<39:32>(v3038)
  t325 = extract<31:24>(v3038)
  t326 = extract<23:16>(v3038)
  t327 = extract<15:8>(v3038)
  t328 = extract<63:56>(v3051)
  t329 = extract<55:48>(v3051)
  t330 = extract<47:40>(v3051)
  t331 = extract<39:32>(v3051)
  t332 = extract<31:24>(v3051)
  t333 = extract<23:16>(v3051)
  t334 = extract<15:8>(v3051)
  t335 = extract<63:56>(v3068)
  t336 = extract<55:48>(v3068)
  t337 = extract<47:40>(v3068)
  t338 = extract<39:32>(v3068)
  t339 = extract<31:24>(v3068)
  t340 = extract<23:16>(v3068)
  t341 = extract<15:8>(v3068)
  t342 = extract<31:0>(v2053)
  t343 = extract<63:56>(v3095)
  t344 = extract<55:48>(v3095)
  t345 = extract<47:40>(v3095)
  t346 = extract<39:32>(v3095)
  t347 = extract<63:56>(v3108)
  t348 = extract<55:48>(v3108)
  t349 = extract<47:40>(v3108)
  t350 = extract<39:32>(v3108)
  t351 = extract<31:24>(v3108)
  t352 = extract<23:16>(v3108)
  t353 = extract<15:8>(v3108)
  t354 = extract<63:56>(v3121)
  t355 = extract<55:48>(v3121)
  t356 = extract<47:40>(v3121)
  t357 = extract<39:32>(v3121)
  t358 = extract<31:24>(v3121)
  t359 = extract<23:16>(v3121)
  t360 = extract<15:8>(v3121)
  t361 = extract<63:56>(v3134)
  t362 = extract<55:48>(v3134)
  t363 = extract<47:40>(v3134)
  t364 = extract<39:32>(v3134)
  t365 = extract<31:24>(v3134)
  t366 = extract<23:16>(v3134)
  t367 = extract<15:8>(v3134)
  t368 = extract<63:56>(v3147)
  t369 = extract<55:48>(v3147)
  t370 = extract<47:40>(v3147)
  t371 = extract<39:32>(v3147)
  t372 = extract<31:24>(v3147)
  t373 = extract<23:16>(v3147)
  t374 = extract<15:8>(v3147)
  t375 = extract<63:56>(v3160)
  t376 = extract<55:48>(v3160)
  t377 = extract<47:40>(v3160)
  t378 = extract<39:32>(v3160)
  t379 = extract<31:24>(v3160)
  t380 = extract<23:16>(v3160)
  t381 = extract<15:8>(v3160)
  t382 = extract<31:0>(v4419)
  t383 = (v4421 & 0x3ffffff)
  t384 = (v4495 & 0x3ffffff)
  t385 = extract<31:0>(v4549)
  t386 = (extract<31:0>(v4549) & 0x3ffffff)
  t387 = (v4565 & 0x3ffffff)
  t388 = (0x3ffffff & v4565)
  t389 = (v4568 - v4631)
  t390 = extract<31:0>(v4749)
  t391 = extract<31:0>(v4727)
  t392 = (v4861 + v4782)
  t393 = extract<63:56>(v4903)
  t394 = extract<55:48>(v4903)
  t395 = extract<47:40>(v4903)
  t396 = extract<39:32>(v4903)
  t397 = extract<31:24>(v4903)
  t398 = extract<23:16>(v4903)
  t399 = extract<15:8>(v4903)
  t400 = extract<63:56>(v5270)
  t401 = extract<55:48>(v5270)
  t402 = extract<47:40>(v5270)
  t403 = extract<39:32>(v5270)
  t404 = extract<31:24>(v5270)
  t405 = extract<23:16>(v5270)
  t406 = extract<15:8>(v5270)
  t407 = (v5365 - v5372)
  t408 = (extract<31:0>(v5384) & extract<31:0>(v5312))
  t409 = extract<63:56>(v5387)
  t410 = extract<55:48>(v5387)
  t411 = extract<47:40>(v5387)
  t412 = extract<39:32>(v5387)
  t413 = extract<31:24>(v5386)
  t414 = extract<23:16>(v5386)
  t415 = extract<15:8>(v5386)
  t416 = (v6171 - v6178)
  t417 = extract<63:56>(v6265)
  t418 = extract<55:48>(v6265)
  t419 = extract<47:40>(v6265)
  t420 = extract<39:32>(v6265)
  t421 = extract<31:24>(v6265)
  t422 = extract<23:16>(v6265)
  t423 = extract<15:8>(v6265)
  t424 = extract<63:56>(v6790)
  t425 = extract<55:48>(v6790)
  t426 = extract<47:40>(v6790)
  t427 = extract<39:32>(v6790)
  t428 = extract<31:24>(v6790)
  t429 = extract<23:16>(v6790)
  t430 = extract<15:8>(v6790)
  t431 = (0xd01b | extract<31:0>(v7183))
  t432 = extract<31:0>((v6826 + v7183))
  t433 = (v7193 - v7185)
  t434 = extract<31:0>(v7183)
  t435 = (v7229 & 0x7fffff)
  t436 = (v7193 & 0x7fffff)
  t437 = (v7198 & 0x7fffff)
  t438 = extract<31:0>(v7271)
  t439 = (v7278 & 0x7fffff)
  t440 = (v7234 - v7242)
  t441 = (v7250 - v7242)
  t442 = (v7289 + extract<31:0>(v7315))
  t443 = (v7334 & 0x7fffff)
  t444 = (v7334 - v7292)
  t445 = (v7353 - extract<31:0>(v7332))
  t446 = (0x7fffff & v7362)
  t447 = extract<31:0>(v7393)
  t448 = (v7281 - v7345)
  t449 = extract<31:0>(v7315)
  t450 = (v7434 & 0x7fffff)
  t451 = (extract<31:0>(v7457) & extract<31:0>(v7315))
  t452 = (v7459 | extract<31:0>(v7432))
  t453 = (v7371 - v7345)
  t454 = extract<63:56>(v7492)
  t455 = extract<55:48>(v7492)
  t456 = extract<47:40>(v7492)
  t457 = extract<39:32>(v7492)
  t458 = extract<31:24>(v7492)
  t459 = extract<23:16>(v7492)
  t460 = extract<15:8>(v7492)
  t461 = extract<63:56>(v7049)
  t462 = extract<55:48>(v7049)
  t463 = extract<47:40>(v7049)
  t464 = extract<39:32>(v7049)
  t465 = extract<31:24>(v7049)
  t466 = extract<23:16>(v7049)
  t467 = extract<15:8>(v7049)
  t468 = (v7292 + extract<31:0>(v7332))
  t469 = -(v7531)
  t470 = (v7540 & 0x7fffff)
  t471 = (extract<31:0>(v7563) & extract<31:0>(v7332))
  t472 = (v7565 | extract<31:0>(v7529))
  t473 = (v7573 + v7409)
  t474 = (v7590 + v7467)
  t475 = (v7599 - v7581)
  t476 = (0x228cb3 | extract<31:0>(v7725))
  t477 = (v7718 - v7711)
  t478 = ((0x228cb3 + extract<31:0>(v7725)) + zext<?>(v7753))
  t479 = (v7718 - v7768)
  t480 = (v7759 - (v7743 + zext<?>(v7777)))
  t481 = extract<63:56>(v7221)
  t482 = extract<55:48>(v7221)
  t483 = extract<47:40>(v7221)
  t484 = extract<39:32>(v7221)
  t485 = extract<31:24>(v7221)
  t486 = extract<23:16>(v7221)
  t487 = extract<15:8>(v7221)
  t488 = extract<63:56>(v7850)
  t489 = extract<55:48>(v7850)
  t490 = extract<47:40>(v7850)
  t491 = extract<39:32>(v7850)
  t492 = extract<31:24>(v7850)
  t493 = extract<23:16>(v7850)
  t494 = extract<15:8>(v7850)
  t495 = extract<63:56>(v8068)
  t496 = extract<55:48>(v8068)
  t497 = extract<47:40>(v8068)
  t498 = extract<39:32>(v8068)
  t499 = extract<31:24>(v8068)
  t500 = extract<23:16>(v8068)
  t501 = extract<15:8>(v8068)
  t502 = extract<63:56>(v8177)
  t503 = extract<55:48>(v8177)
  t504 = extract<47:40>(v8177)
  t505 = extract<39:32>(v8177)
  t506 = extract<31:24>(v8177)
  t507 = extract<23:16>(v8177)
  t508 = extract<15:8>(v8177)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14102f2cd: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1419562b0: mov rbp, rsp
    rbp = v2770;

    // 0x1419562ba: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1419562ca: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x1419562dc: mov rax, rcx
    rax = v2805;

    // 0x1419562df: mov rdi, rcx
    rdi = v2805;

    // 0x1419562f4: mov rdx, rax
    rdx = v2859;

    // 0x1419562fe: mov rdx, rdi
    rdx = v2822;

    // 0x14195634c: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x14195635c: mov rdi, rcx
    rdi = v2990;

    // 0x141956362: imul rdi, r8
    rdi = v2994;

    // 0x141956366: mov r13, r8
    r13 = v2975;

    // 0x141956378: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x141956384: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x141956390: mov r15, qword ptr [r12 + 0x88]
    r15 = v2058;

    // 0x14195639f: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x1419563a7: mov r10, qword ptr [r12 + 0xc0]
    r10 = v2390;

    // 0x1419563af: mov r9, qword ptr [r12 + 0xe8]
    r9 = v2051;

    // 0x1419563be: mov r9, qword ptr [r12 + 0xf0]
    r9 = v2406;

    // 0x1419563ca: mov r9d, dword ptr [r12 + 0xf8]
    r9 = t1;

    // 0x1419563d9: mov r9, qword ptr [r12 + 0x100]
    r9 = v2055;

    // 0x1419563e5: mov r9, qword ptr [r12 + 0x120]
    r9 = v2057;

    // 0x1419563f4: mov r9, qword ptr [r12 + 0x150]
    r9 = v2403;

    // 0x141956400: mov r11, qword ptr [r12 + 0x158]
    r11 = v2059;

    // 0x14195640c: mov r9, qword ptr [r12 + 0x170]
    r9 = v2049;

    // 0x14195642c: mov rsi, rcx
    rsi = v2990;

    // 0x141956432: mov r8, rsi
    r8 = v3189;

    // 0x141956445: imul r9, r13
    r9 = v3209;

    // 0x14195647f: mov rbx, r8
    rbx = v3280;

    // 0x14195648f: mov r8, rax
    r8 = v3064;

    // 0x1419564e4: imul r8, r13
    r8 = v3374;

    // 0x141956512: add rdi, r9
    rdi = v3429;

    // 0x14195651f: mov rsi, qword ptr [rsi + rdi]
    rsi = v3332;

    // 0x14195653a: mov rdi, rcx
    rdi = v3473;

    // 0x14195655a: mov r9, r10
    r9 = v3066;

    // 0x141956563: imul r8, r13
    r8 = v3493;

    // 0x141956567: mov r10, r13
    r10 = v3006;

    // 0x14195658b: add rsi, rdi
    rsi = v3568;

    // 0x14195659b: mov r8, rcx
    r8 = v3473;

    // 0x1419565cc: mov rsi, qword ptr [r8 + rsi]
    rsi = v3332;

    // 0x1419565e5: add rdi, r9
    rdi = v3686;

    // 0x141956603: mov rdi, rcx
    rdi = v3473;

    // 0x14195661d: add rsi, r8
    rsi = v3748;

    // 0x141956652: add r15, rsi
    r15 = v3808;

    // 0x141956683: imul rdi, r10
    rdi = v3852;

    // 0x1419566bb: sub rcx, rdx
    rcx = v3923;

    // 0x1419566ce: add rdi, rdx
    rdi = v3949;

    // 0x1419566d5: add rdi, rsi
    rdi = v3957;

    // 0x1419566dc: mov r11, qword ptr [rbp - 0x70]
    r11 = v3081;

    // 0x1419566e0: mov rsi, r11
    rsi = v3988;

    // 0x1419566f1: mov rax, rsi
    rax = v3992;

    // 0x1419566f7: mov rdi, rax
    rdi = v4003;

    // 0x14195673d: mov r9, rsi
    r9 = v4075;

    // 0x141956744: add rax, rdi
    rax = v4008;

    // 0x141956756: add rcx, rax
    rcx = v4120;

    // 0x141956759: add rdi, rdi
    rdi = v4113;

    // 0x14195675c: mov rsi, rcx
    rsi = v4122;

    // 0x14195675f: sub rcx, rdi
    rcx = v4122;

    // 0x141956762: mov rdi, rax
    rdi = v4095;

    // 0x141956787: mov r8, rsi
    r8 = v4173;

    // 0x1419567b8: mov rax, qword ptr [rbp - 0x88]
    rax = v3066;

    // 0x1419567db: imul rax, r10
    rax = v4333;

    // 0x1419567ed: mov rsi, qword ptr [rbp - 0x40]
    rsi = v3108;

    // 0x1419567f1: mov rax, rsi
    rax = v4352;

    // 0x1419567f4: and rax, rcx
    rax = t2;

    // 0x1419567fd: mov rdi, rax
    rdi = v4370;

    // 0x141956800: mov rcx, rdx
    rcx = v4371;

    // 0x141956803: mov rax, rsi
    rax = v4352;

    // 0x141956806: shr rax, 0x22
    rax = t3;

    // 0x14195680d: mov r8, rax
    r8 = v4388;

    // 0x141956810: mov r10, rdx
    r10 = v4389;

    // 0x141956813: mov rdx, r11
    rdx = v3988;

    // 0x14195681a: mov rax, rsi
    rax = v4352;

    // 0x141956820: mov r9, rax
    r9 = v4408;

    // 0x141956823: mov rsi, rdx
    rsi = v4409;

    // 0x14195682c: mov r13, qword ptr [rbp - 8]
    r13 = v3147;

    // 0x141956830: mov r11d, r13d
    r11 = t4;

    // 0x141956833: and r11d, r14d
    r11 = t5;

    // 0x141956836: add r9, r8
    r9 = v4393;

    // 0x141956845: add r9, rdi
    r9 = v4375;

    // 0x141956853: lea r8d, [r9 + r13]
    r8 = t6;

    // 0x141956857: mov edi, r8d
    rdi = t6;

    // 0x14195685a: sub r8d, eax
    r8 = t6;

    // 0x14195685d: mov rax, r13
    rax = v4419;

    // 0x141956860: shr rax, 0x19
    rax = t7;

    // 0x141956864: mov rcx, r9
    rcx = v4462;

    // 0x14195686d: and edi, r14d
    rdi = t8;

    // 0x141956870: and r8d, r14d
    r8 = t9;

    // 0x141956873: shr r13, 0x1a
    r13 = t10;

    // 0x141956877: mov rdx, r9
    rdx = v4462;

    // 0x14195687e: lea eax, [rdx + r13]
    rax = t11;

    // 0x141956882: and r13d, r14d
    r13 = t12;

    // 0x1419568a9: add eax, ebx
    rax = t11;

    // 0x1419568ab: mov r15d, eax
    r15 = t11;

    // 0x1419568ae: and r15d, r14d
    r15 = t13;

    // 0x1419568b1: sub eax, ecx
    rax = t11;

    // 0x1419568b3: sub eax, r10d
    rax = t11;

    // 0x1419568b6: and r14d, eax
    r14 = t14;

    // 0x1419568b9: shl rax, 0x1a
    rax = t15;

    // 0x1419568bd: or r8, rax
    r8 = t16;

    // 0x1419568c3: mov r11, r9
    r11 = v4462;

    // 0x1419568cd: mov rax, qword ptr [rbp - 8]
    rax = v3147;

    // 0x1419568d1: mov rsi, rax
    rsi = v4700;

    // 0x1419568d4: shr rax, 0x33
    rax = t17;

    // 0x1419568df: mov r9, rax
    r9 = v4718;

    // 0x1419568e2: shr rsi, 0x34
    rsi = t18;

    // 0x1419568eb: seta dil
    rdi = t19;

    // 0x1419568fe: or eax, edi
    rax = t20;

    // 0x141956921: add r11d, esi
    r11 = t21;

    // 0x141956924: add r11d, eax
    r11 = t22;

    // 0x141956927: sub r11d, edi
    r11 = t22;

    // 0x141956934: and rax, r8
    rax = t23;

    // 0x141956937: shl r11, 0x34
    r11 = t24;

    // 0x14195693b: or rax, r11
    rax = t25;

    // 0x14195693e: mov rcx, rax
    rcx = v4903;

    // 0x14195694f: mov r14, qword ptr [rbp - 0xb0]
    r14 = v2807;

    // 0x14195695d: mov rdx, qword ptr [rbp - 0x50]
    rdx = v4335;

    // 0x141956964: add r12, rcx
    r12 = t26;

    // 0x141956967: mov r13, qword ptr [rbp - 0x18]
    r13 = v3645;

    // 0x141956972: sub rax, r12
    rax = v4966;

    // 0x141956986: add rdx, r12
    rdx = v4992;

    // 0x14195699b: add rax, rcx
    rax = v5010;

    // 0x1419569a8: mov r12, qword ptr [rbp - 0x30]
    r12 = v2977;

    // 0x1419569ac: mov rsi, r12
    rsi = v5032;

    // 0x1419569af: xor rsi, rdx
    rsi = t27;

    // 0x1419569b2: imul rsi, rdx
    rsi = t28;

    // 0x1419569b6: mov rcx, rsi
    rcx = v5043;

    // 0x1419569b9: shr rcx, 0x3c
    rcx = t29;

    // 0x1419569bd: mov rdi, rsi
    rdi = v5043;

    // 0x1419569c0: shr rdi, 0x20
    rdi = t30;

    // 0x1419569c4: shr rdi, cl
    rdi = t31;

    // 0x1419569c7: xor rdi, rsi
    rdi = t32;

    // 0x1419569ca: mov r10, rdi
    r10 = v5072;

    // 0x1419569d7: mov r8, r12
    r8 = v5032;

    // 0x1419569da: xor r8, rsi
    r8 = t33;

    // 0x1419569dd: imul r8, rsi
    r8 = t34;

    // 0x1419569e1: mov rcx, r8
    rcx = v5092;

    // 0x1419569e4: shr rcx, 0x3c
    rcx = t35;

    // 0x1419569e8: mov rdi, r8
    rdi = v5092;

    // 0x1419569eb: shr rdi, 0x20
    rdi = t36;

    // 0x1419569ef: shr rdi, cl
    rdi = t37;

    // 0x1419569f2: imul r10, rdx
    r10 = t38;

    // 0x1419569f6: xor rdi, r8
    rdi = t39;

    // 0x1419569f9: imul rdi, rsi
    rdi = t40;

    // 0x141956a07: mov rsi, r12
    rsi = v5032;

    // 0x141956a0a: xor rsi, rdx
    rsi = t41;

    // 0x141956a0d: imul rsi, rdx
    rsi = t42;

    // 0x141956a11: mov rcx, rsi
    rcx = v5147;

    // 0x141956a14: shr rcx, 0x3c
    rcx = t43;

    // 0x141956a18: mov r9, rsi
    r9 = v5147;

    // 0x141956a1b: shr r9, 0x20
    r9 = t44;

    // 0x141956a1f: shr r9, cl
    r9 = t45;

    // 0x141956a22: xor r9, rsi
    r9 = t46;

    // 0x141956a25: imul r9, rdx
    r9 = t47;

    // 0x141956a29: xor r9, rdi
    r9 = t48;

    // 0x141956a36: xor r8, r9
    r8 = t49;

    // 0x141956a43: mov rsi, r12
    rsi = v5032;

    // 0x141956a46: xor rsi, rdx
    rsi = t50;

    // 0x141956a49: imul rsi, rdx
    rsi = t51;

    // 0x141956a4d: mov rcx, rsi
    rcx = v5214;

    // 0x141956a50: shr rcx, 0x3c
    rcx = t52;

    // 0x141956a54: mov r9, rsi
    r9 = v5214;

    // 0x141956a57: shr r9, 0x20
    r9 = t53;

    // 0x141956a5b: shr r9, cl
    r9 = t54;

    // 0x141956a5e: xor r9, rsi
    r9 = t55;

    // 0x141956a61: imul r9, rdx
    r9 = t56;

    // 0x141956a65: xor r9, rdi
    r9 = t57;

    // 0x141956a72: xor rcx, r9
    rcx = t58;

    // 0x141956a75: xor r10, rdi
    r10 = t59;

    // 0x141956a86: add rsi, r10
    rsi = t60;

    // 0x141956a8b: or rcx, r8
    rcx = t61;

    // 0x141956a8e: sete dl
    rdx = t62;

    // 0x141956a9b: mov r9, r12
    r9 = v5032;

    // 0x141956a9e: xor r9, r8
    r9 = t63;

    // 0x141956aa1: imul r9, r8
    r9 = t64;

    // 0x141956aa5: mov rcx, r9
    rcx = v5325;

    // 0x141956aa8: shr rcx, 0x3c
    rcx = t65;

    // 0x141956aac: mov r10, r9
    r10 = v5325;

    // 0x141956aaf: shr r10, 0x20
    r10 = t66;

    // 0x141956ab3: shr r10, cl
    r10 = t67;

    // 0x141956ab6: xor r10, r9
    r10 = t68;

    // 0x141956ab9: imul r10, r8
    r10 = t69;

    // 0x141956abd: xor r10, rdi
    r10 = t70;

    // 0x141956ad2: sete cl
    rcx = t71;

    // 0x141956ad5: and ecx, edx
    rcx = t72;

    // 0x141956ad7: mov rbx, rcx
    rbx = v5387;

    // 0x141956ae8: mov r15, qword ptr [rbp - 0x70]
    r15 = v3081;

    // 0x141956aec: mov r8, r15
    r8 = v5409;

    // 0x141956aef: xor r8, rdx
    r8 = v5407;

    // 0x141956af6: mov rcx, r8
    rcx = v5420;

    // 0x141956afd: mov rdi, r8
    rdi = v5420;

    // 0x141956b14: mov r10, r15
    r10 = v5409;

    // 0x141956b17: xor r10, r9
    r10 = v5456;

    // 0x141956b1e: mov rcx, r10
    rcx = v5467;

    // 0x141956b25: mov r8, r10
    r8 = v5467;

    // 0x141956b47: mov r9, r15
    r9 = v5409;

    // 0x141956b4a: xor r9, rdx
    r9 = v5518;

    // 0x141956b51: mov rcx, r9
    rcx = v5529;

    // 0x141956b58: mov r10, r9
    r10 = v5529;

    // 0x141956b86: imul rsi, rbx
    rsi = t73;

    // 0x141956b8d: mov r12, r14
    r12 = v4925;

    // 0x141956b90: mov rbx, qword ptr [rbp - 0x38]
    rbx = v3532;

    // 0x141956ba5: sub r9, rsi
    r9 = t74;

    // 0x141956ba8: imul r9, r8
    r9 = v5624;

    // 0x141956bbc: mov r10, r15
    r10 = v5409;

    // 0x141956bbf: xor r10, r8
    r10 = v5645;

    // 0x141956bc6: mov rcx, r10
    rcx = v5656;

    // 0x141956bcd: mov r11, r10
    r11 = v5656;

    // 0x141956bde: mov r8, rbx
    r8 = v5602;

    // 0x141956bf9: mov r11, rdx
    r11 = v5729;

    // 0x141956c0a: mov r10, r15
    r10 = v5409;

    // 0x141956c0d: xor r10, r8
    r10 = v5735;

    // 0x141956c14: mov rcx, r10
    rcx = v5746;

    // 0x141956c1b: mov rbx, r10
    rbx = v5746;

    // 0x141956c3a: add r9, rsi
    r9 = t75;

    // 0x141956c3d: mov rcx, rbx
    rcx = v5804;

    // 0x141956c40: sub rcx, r9
    rcx = t76;

    // 0x141956c4d: add r8, rcx
    r8 = t77;

    // 0x141956c54: add r8, r9
    r8 = v5822;

    // 0x141956c61: mov r14, qword ptr [rbp - 0x48]
    r14 = v3134;

    // 0x141956c65: mov rsi, r14
    rsi = v5864;

    // 0x141956c68: xor rsi, rdx
    rsi = t78;

    // 0x141956c6b: imul rsi, rdx
    rsi = t79;

    // 0x141956c6f: mov rcx, rsi
    rcx = v5875;

    // 0x141956c72: shr rcx, 0x3c
    rcx = t80;

    // 0x141956c76: mov rdi, rsi
    rdi = v5875;

    // 0x141956c79: shr rdi, 0x20
    rdi = t81;

    // 0x141956c7d: shr rdi, cl
    rdi = t82;

    // 0x141956c80: xor rdi, rsi
    rdi = t83;

    // 0x141956c8d: mov r10, r14
    r10 = v5864;

    // 0x141956c90: mov r11, r14
    r11 = v5864;

    // 0x141956c93: xor r10, r9
    r10 = t84;

    // 0x141956c96: imul r10, r9
    r10 = t85;

    // 0x141956c9a: mov rcx, r10
    rcx = v5924;

    // 0x141956c9d: shr rcx, 0x3c
    rcx = t86;

    // 0x141956ca1: mov rsi, r10
    rsi = v5924;

    // 0x141956ca4: shr rsi, 0x20
    rsi = t87;

    // 0x141956ca8: shr rsi, cl
    rsi = t88;

    // 0x141956cab: imul rdi, rdx
    rdi = t89;

    // 0x141956caf: xor rsi, r10
    rsi = t90;

    // 0x141956cb2: imul rsi, r9
    rsi = t91;

    // 0x141956cb6: xor rsi, rdi
    rsi = t92;

    // 0x141956cc3: mov r9, r14
    r9 = v5864;

    // 0x141956cc6: xor r9, rdx
    r9 = t93;

    // 0x141956cc9: imul r9, rdx
    r9 = t94;

    // 0x141956ccd: mov rcx, r9
    rcx = v5986;

    // 0x141956cd0: shr rcx, 0x3c
    rcx = t95;

    // 0x141956cd4: mov r10, r9
    r10 = v5986;

    // 0x141956cd7: shr r10, 0x20
    r10 = t96;

    // 0x141956cdb: shr r10, cl
    r10 = t97;

    // 0x141956ce8: xor rcx, rsi
    rcx = t98;

    // 0x141956ceb: xor r10, r9
    r10 = t99;

    // 0x141956cee: imul r10, rdx
    r10 = t100;

    // 0x141956cf2: xor r10, rdi
    r10 = t101;

    // 0x141956cff: xor rdx, r10
    rdx = t102;

    // 0x141956d12: sub r14, r8
    r14 = t103;

    // 0x141956d20: or rdx, rcx
    rdx = t104;

    // 0x141956d23: sete dl
    rdx = t105;

    // 0x141956d30: mov rsi, r11
    rsi = v5915;

    // 0x141956d33: mov r10, r11
    r10 = v5915;

    // 0x141956d36: xor r10, r9
    r10 = t106;

    // 0x141956d39: imul r10, r9
    r10 = t107;

    // 0x141956d3d: mov rcx, r10
    rcx = v6109;

    // 0x141956d40: shr rcx, 0x3c
    rcx = t108;

    // 0x141956d44: mov r11, r10
    r11 = v6109;

    // 0x141956d47: shr r11, 0x20
    r11 = t109;

    // 0x141956d4b: shr r11, cl
    r11 = t110;

    // 0x141956d58: mov rbx, qword ptr [rbp - 0x28]
    rbx = v3969;

    // 0x141956d60: and dl, r13b
    rdx = t111;

    // 0x141956d63: xor r11, r10
    r11 = t112;

    // 0x141956d66: imul r11, r9
    r11 = t113;

    // 0x141956d6a: xor r11, rdi
    r11 = t114;

    // 0x141956d7f: sete cl
    rcx = t115;

    // 0x141956d87: mov r10, rcx
    r10 = v6194;

    // 0x141956d98: mov rdx, rsi
    rdx = v6098;

    // 0x141956d9b: xor rdx, rax
    rdx = t116;

    // 0x141956d9e: imul rdx, rax
    rdx = t117;

    // 0x141956da2: mov rcx, rdx
    rcx = v6225;

    // 0x141956da5: shr rcx, 0x3c
    rcx = t118;

    // 0x141956da9: mov r9, rdx
    r9 = v6225;

    // 0x141956dac: shr r9, 0x20
    r9 = t119;

    // 0x141956db0: shr r9, cl
    r9 = t120;

    // 0x141956db3: xor r9, rdx
    r9 = t121;

    // 0x141956db6: imul r9, rax
    r9 = t122;

    // 0x141956dba: xor r9, rdi
    r9 = t123;

    // 0x141956dc4: mov rax, r9
    rax = v6265;

    // 0x141956dc7: sub rax, r8
    rax = t124;

    // 0x141956dca: sub rax, r14
    rax = v6285;

    // 0x141956dd7: add r9, rax
    r9 = t125;

    // 0x141956de4: mov rsi, r15
    rsi = v5409;

    // 0x141956de7: mov rdi, r15
    rdi = v5409;

    // 0x141956dea: xor rdi, rdx
    rdi = v6311;

    // 0x141956df1: mov rcx, rdi
    rcx = v6324;

    // 0x141956df8: mov rax, rdi
    rax = v6324;

    // 0x141956e0f: mov r11, r15
    r11 = v5409;

    // 0x141956e12: xor r11, rdi
    r11 = v6360;

    // 0x141956e19: mov rcx, r11
    rcx = v6371;

    // 0x141956e20: mov rbx, r11
    rbx = v6371;

    // 0x141956e42: mov rdi, r15
    rdi = v5409;

    // 0x141956e45: xor rdi, rdx
    rdi = v6422;

    // 0x141956e4c: mov rcx, rdi
    rcx = v6433;

    // 0x141956e53: mov r11, rdi
    r11 = v6433;

    // 0x141956e88: mov rdi, qword ptr [rbp - 0x10]
    rdi = v3282;

    // 0x141956e93: add r15, r8
    r15 = v5854;

    // 0x141956ea0: sub r13, r15
    r13 = t126;

    // 0x141956ec1: mov rdi, rsi
    rdi = v6313;

    // 0x141956ec4: xor rdi, rdx
    rdi = v6566;

    // 0x141956ecb: mov rcx, rdi
    rcx = v6577;

    // 0x141956ed2: mov r11, rdi
    r11 = v6577;

    // 0x141956f00: mov r11, rcx
    r11 = v6640;

    // 0x141956f0d: xor rsi, rax
    rsi = v6649;

    // 0x141956f14: mov rcx, rsi
    rcx = v6658;

    // 0x141956f1b: mov rdi, rsi
    rdi = v6658;

    // 0x141956f22: shr rdi, cl
    rdi = v6673;

    // 0x141956f2f: sub rdi, r8
    rdi = t127;

    // 0x141956f32: sub rdi, r14
    rdi = v6705;

    // 0x141956f35: sub rdi, r9
    rdi = v6713;

    // 0x141956f38: sub rdi, r13
    rdi = v6721;

    // 0x141956f45: add rax, rdi
    rax = t128;

    // 0x141956f48: add r15, qword ptr [rbp - 0xa0]
    r15 = t129;

    // 0x141956f4f: add r15, r13
    r15 = v6747;

    // 0x141956f5c: add rcx, r15
    rcx = t130;

    // 0x141956f63: mov r9, r11
    r9 = v6647;

    // 0x141956f6d: add rcx, rax
    rcx = v6765;

    // 0x141956f7d: mov r11, qword ptr [rbp - 0xd8]
    r11 = v3250;

    // 0x141956f84: mov rsi, r11
    rsi = v6826;

    // 0x141956f8a: mov rdi, qword ptr [rbp - 0x30]
    rdi = v2977;

    // 0x141956f8e: sub rdi, rsi
    rdi = v6837;

    // 0x141956f91: mov rax, rdi
    rax = v6839;

    // 0x141956f94: imul rax, qword ptr [rbp - 0x40]
    rax = t131;

    // 0x141956f99: add rsi, rax
    rsi = v6849;

    // 0x141956f9c: mov rcx, qword ptr [rbp - 0x38]
    rcx = v5775;

    // 0x141956fa0: or rcx, qword ptr [rbp - 8]
    rcx = v5604;

    // 0x141956fa4: mov rdx, qword ptr [rbp - 0x68]
    rdx = v2805;

    // 0x141956fa8: sub rdx, rsi
    rdx = t132;

    // 0x141956fab: imul rdx, rcx
    rdx = v6872;

    // 0x141956faf: mov r10, rcx
    r10 = v6863;

    // 0x141956fb9: add rax, rdx
    rax = t133;

    // 0x141956fbc: sub rdi, rax
    rdi = t134;

    // 0x141956fcf: mov r8, qword ptr [rbp - 0xc8]
    r8 = v3051;

    // 0x141956fd6: sub r8, rsi
    r8 = t135;

    // 0x141956fdf: mov r15, qword ptr [rbp - 0x90]
    r15 = v3451;

    // 0x141956fe9: sub r15, rsi
    r15 = t136;

    // 0x141956fec: lea rcx, [rsi + rdx]
    rcx = t137;

    // 0x141956ff0: sub r8, rdx
    r8 = t138;

    // 0x141956ff3: sub r15, rdx
    r15 = t139;

    // 0x141956ff6: mov rsi, qword ptr [rbp - 0x20]
    rsi = v6070;

    // 0x141956ffe: add rcx, r8
    rcx = v6966;

    // 0x141957001: mov rdx, rdi
    rdx = v6905;

    // 0x141957004: sub rdx, r8
    rdx = v6998;

    // 0x141957007: sub r15, r8
    r15 = v6976;

    // 0x14195700a: mov rdi, qword ptr [rbp - 0x18]
    rdi = v6194;

    // 0x141957012: add rcx, rdx
    rcx = v6990;

    // 0x141957015: sub r15, rdx
    r15 = v7008;

    // 0x141957018: or r9, qword ptr [rbp - 0x28]
    r9 = v6533;

    // 0x141957020: add r15, rcx
    r15 = v7022;

    // 0x141957023: mov rdx, qword ptr [rbp - 0x80]
    rdx = v3649;

    // 0x141957037: imul rcx, r10
    rcx = v7069;

    // 0x14195703e: or rdi, rsi
    rdi = v6984;

    // 0x141957045: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v3025;

    // 0x14195704c: sub rdx, rcx
    rdx = v7107;

    // 0x141957053: mov rax, qword ptr [rbp - 0x48]
    rax = v3134;

    // 0x141957057: sub rax, rcx
    rax = v7121;

    // 0x14195705a: add rcx, rdx
    rcx = v7117;

    // 0x14195705d: sub rax, rdx
    rax = v7123;

    // 0x141957068: add rax, rcx
    rax = v7131;

    // 0x141957072: mov r10, qword ptr [rbp - 0xe8]
    r10 = v3038;

    // 0x141957079: or eax, r10d
    rax = t140;

    // 0x14195707c: lea r12d, [r11 + r10]
    r12 = t141;

    // 0x141957080: mov edx, r12d
    rdx = t141;

    // 0x141957083: sub r12d, eax
    r12 = t142;

    // 0x141957086: mov r14, qword ptr [rbp - 0x98]
    r14 = v3121;

    // 0x14195708d: sub r14, r10
    r14 = t143;

    // 0x141957094: add r14, r10
    r14 = v7183;

    // 0x141957097: mov esi, r10d
    rsi = t144;

    // 0x14195709f: and esi, eax
    rsi = t145;

    // 0x1419570a1: and edx, eax
    rdx = t146;

    // 0x1419570a3: and r12d, eax
    r12 = t147;

    // 0x1419570ac: mov rax, r11
    rax = v6826;

    // 0x1419570b3: mov r13, r10
    r13 = v7183;

    // 0x1419570b6: shr r13, 0x17
    r13 = t148;

    // 0x1419570ba: mov ebx, r13d
    rbx = t149;

    // 0x1419570bd: and ebx, r9d
    rbx = t150;

    // 0x1419570c0: lea edi, [rax + r13]
    rdi = t151;

    // 0x1419570c4: or r13d, eax
    r13 = t152;

    // 0x1419570cc: seta r8b
    r8 = t153;

    // 0x1419570d5: seta sil
    rsi = t154;

    // 0x1419570d9: add edi, r8d
    rdi = t155;

    // 0x1419570dc: mov edx, edi
    rdx = t155;

    // 0x1419570de: and edx, r9d
    rdx = t156;

    // 0x1419570e1: sub edi, r13d
    rdi = t157;

    // 0x1419570e4: sub edi, esi
    rdi = t158;

    // 0x1419570e6: and r9d, edi
    r9 = t159;

    // 0x1419570e9: shl rdi, 0x17
    rdi = t160;

    // 0x1419570ed: or r12, rdi
    r12 = t161;

    // 0x1419570f0: shr r10, 0x2e
    r10 = t162;

    // 0x1419570fb: or edi, r10d
    rdi = t163;

    // 0x141957102: seta cl
    rcx = t164;

    // 0x141957105: add eax, r8d
    rax = t165;

    // 0x14195710f: sete bl
    rbx = t166;

    // 0x141957112: and ebx, r8d
    rbx = t167;

    // 0x141957115: or ebx, ecx
    rbx = t168;

    // 0x14195711c: mov rcx, qword ptr [rbp - 0x78]
    rcx = v2673;

    // 0x141957120: mov rdx, qword ptr [rbp - 0x10]
    rdx = v6790;

    // 0x14195712b: mov rdx, qword ptr [rbp - 0x48]
    rdx = v7162;

    // 0x141957133: seta al
    rax = t169;

    // 0x141957136: add r13d, esi
    r13 = t170;

    // 0x141957139: neg r13d
    r13 = t171;

    // 0x141957145: sete cl
    rcx = t172;

    // 0x141957148: and ecx, esi
    rcx = t173;

    // 0x14195714a: or ecx, eax
    rcx = t174;

    // 0x14195714c: add ecx, edi
    rcx = t175;

    // 0x14195714e: add r11d, r10d
    r11 = t176;

    // 0x141957151: add r11d, ebx
    r11 = t177;

    // 0x141957154: sub r11d, ecx
    r11 = t178;

    // 0x141957161: and r12, rax
    r12 = t179;

    // 0x141957164: shl r11, 0x2e
    r11 = t180;

    // 0x141957168: or r12, r11
    r12 = t181;

    // 0x14195716b: mov rsi, qword ptr [rbp - 0x98]
    rsi = v3121;

    // 0x141957172: mov rax, rsi
    rax = v7640;

    // 0x141957175: sub rax, r12
    rax = t182;

    // 0x141957178: mov r10, qword ptr [rbp - 0xa8]
    r10 = v6863;

    // 0x14195717f: imul rax, r10
    rax = v7644;

    // 0x141957183: add rax, r12
    rax = t183;

    // 0x141957186: mov r9, qword ptr [rbp - 0x90]
    r9 = v3451;

    // 0x14195718d: mov rdx, r9
    rdx = v7666;

    // 0x141957190: or rdx, rsi
    rdx = t184;

    // 0x141957193: lea rcx, [r9 + rsi]
    rcx = t185;

    // 0x141957197: mov r12, rsi
    r12 = v7640;

    // 0x14195719a: mov rsi, rcx
    rsi = v7677;

    // 0x14195719d: sub rcx, rdx
    rcx = t186;

    // 0x1419571a0: mov r15, qword ptr [rbp - 0xf0]
    r15 = v3068;

    // 0x1419571a7: sub r15, rax
    r15 = t187;

    // 0x1419571aa: mov r13, qword ptr [rbp - 0x30]
    r13 = v7089;

    // 0x1419571bc: mov rdi, r9
    rdi = v7666;

    // 0x1419571c2: and rsi, rdx
    rsi = t188;

    // 0x1419571c5: shr r12, 0x2a
    r12 = t189;

    // 0x1419571c9: mov r8, r9
    r8 = v7666;

    // 0x1419571d3: or ebx, r12d
    rbx = t190;

    // 0x1419571d9: adc r8d, r12d
    r8 = t191;

    // 0x1419571dc: and rcx, rdx
    rcx = t192;

    // 0x1419571e2: sbb r8d, ebx
    r8 = t193;

    // 0x1419571e5: mov r12, qword ptr [rbp - 0x78]
    r12 = v2673;

    // 0x1419571ee: shl r8, 0x2a
    r8 = t194;

    // 0x1419571f2: sub rcx, rax
    rcx = t195;

    // 0x1419571f5: add rcx, r8
    rcx = t196;

    // 0x1419571f8: add rax, r15
    rax = v7658;

    // 0x1419571fb: sub rcx, r15
    rcx = v7820;

    // 0x1419571fe: mov rdi, qword ptr [rbp - 0x68]
    rdi = v7038;

    // 0x141957206: add rcx, rax
    rcx = v7828;

    // 0x141957211: mov rdx, qword ptr [rbp - 0x70]
    rdx = v3081;

    // 0x141957215: mov rax, qword ptr [rbp - 0xd0]
    rax = v4273;

    // 0x14195721c: sub rax, rdx
    rax = v7871;

    // 0x14195721f: imul rax, r10
    rax = v7873;

    // 0x141957223: add rdx, rax
    rdx = v7881;

    // 0x141957226: mov rsi, rax
    rsi = v7881;

    // 0x141957233: mov rcx, qword ptr [rbp - 0x60]
    rcx = v4903;

    // 0x141957237: imul rax, rcx
    rax = t197;

    // 0x14195723b: sub rcx, rdx
    rcx = t198;

    // 0x14195723e: mov r11, qword ptr [rbp - 0x20]
    r11 = v6070;

    // 0x141957246: sub rax, rdx
    rax = t199;

    // 0x141957249: add rdx, rcx
    rdx = v7885;

    // 0x14195724c: sub rax, rcx
    rax = v7917;

    // 0x14195724f: add rcx, rsi
    rcx = v7893;

    // 0x141957252: mov r8, qword ptr [rbp - 0x18]
    r8 = v6194;

    // 0x14195725a: add rdx, rax
    rdx = v7925;

    // 0x14195725d: add rcx, rax
    rcx = v7941;

    // 0x141957267: add rcx, rdx
    rcx = v7955;

    // 0x141957272: mov rax, qword ptr [rbp - 0xf8]
    rax = v3095;

    // 0x141957279: sub rax, r9
    rax = t200;

    // 0x14195727c: imul rax, r10
    rax = v8004;

    // 0x141957280: add rax, r9
    rax = t201;

    // 0x141957283: mov rcx, qword ptr [rbp - 0x100]
    rcx = v3160;

    // 0x14195728a: sub rcx, rax
    rcx = t202;

    // 0x141957291: mov rdx, qword ptr [rbp - 0x80]
    rdx = v3649;

    // 0x141957295: sub rdx, rax
    rdx = t203;

    // 0x141957298: add rax, rcx
    rax = v8016;

    // 0x14195729b: sub rdx, rcx
    rdx = v8040;

    // 0x1419572a2: add rdx, rax
    rdx = v8048;

    // 0x1419572ad: mov rdx, qword ptr [rbp - 0x58]
    rdx = v5270;

    // 0x1419572b1: mov rcx, qword ptr [rbp - 0x50]
    rcx = v5804;

    // 0x1419572b5: sub rcx, rdx
    rcx = t204;

    // 0x1419572c2: add rax, rcx
    rax = t205;

    // 0x1419572c5: mov rdi, qword ptr [rbp - 0x38]
    rdi = v5775;

    // 0x1419572cd: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v6265;

    // 0x1419572d4: sub rcx, rdx
    rcx = t206;

    // 0x1419572d7: sub rcx, rax
    rcx = v8117;

    // 0x1419572da: mov rsi, rcx
    rsi = v8125;

    // 0x1419572e7: add rcx, rsi
    rcx = t207;

    // 0x1419572ea: add rdx, qword ptr [rbp - 0xa0]
    rdx = t208;

    // 0x1419572f1: add rdx, rax
    rdx = v8145;

    // 0x1419572fe: add rax, rdx
    rax = t209;

    // 0x141957305: mov r9, r8
    r9 = v7949;

    // 0x141957308: add rax, rcx
    rax = v8163;

    // 0x14195731d: mov rcx, qword ptr [rbp - 0x40]
    rcx = v5387;

    // 0x141957321: imul rax, rcx
    rax = t210;

    // 0x14195732f: imul rdx, rcx
    rdx = t211;

    // 0x14195733d: add rcx, rdx
    rcx = t212;

    // 0x141957340: imul rcx, qword ptr [rbp - 8]
    rcx = v8212;

    // 0x141957345: sub rdx, rcx
    rdx = t213;

    // 0x141957352: add rsi, rdx
    rsi = t214;

    // 0x141957359: sub rdx, rsi
    rdx = v8224;

    // 0x141957366: add rdi, rdx
    rdi = t215;

    // 0x14195736d: sub rdx, rdi
    rdx = v8246;

    // 0x14195737a: add r8, rdx
    r8 = t216;

    // 0x141957381: sub rdx, r8
    rdx = v8268;

    // 0x14195738e: add r9, rdx
    r9 = t217;

    // 0x141957396: sub rdx, r9
    rdx = v8290;

    // 0x1419573a3: add r10, rdx
    r10 = t218;

    // 0x1419573ae: add rax, qword ptr [rbp - 0x88]
    rax = t219;

    // 0x1419573b5: add rax, rcx
    rax = t220;

    // 0x1419573b8: add rax, rsi
    rax = v8342;

    // 0x1419573bb: add rax, rdi
    rax = v8350;

    // 0x1419573be: add rax, r8
    rax = v8358;

    // 0x1419573c1: add rax, r9
    rax = v8366;

    // 0x1419573c4: add rax, r10
    rax = v8374;

    // 0x1419573d1: add rcx, rax
    rcx = t221;

    // 0x1419573d4: add rcx, qword ptr [rbp - 0x10]
    rcx = t222;

    // 0x1419573df: pop rbp
    rbp = v2057;

    // 0x14046c9c0: mov rsp, r12
    rsp = v7792;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7049;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7516;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7221;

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
    r9 = v7850;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7983;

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
    rdx = v8068;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14046c9d0: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t223;
    *(uint8_t*)0x7fff001fee4e = t224;
    *(uint8_t*)0x7fff001fee4d = t225;
    *(uint8_t*)0x7fff001fee4c = t226;
    *(uint8_t*)0x7fff001fee4b = t227;
    *(uint8_t*)0x7fff001fee4a = t228;
    *(uint8_t*)0x7fff001fee49 = t229;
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
    *(uint8_t*)0x7fff001fee77 = t230;
    *(uint8_t*)0x7fff001fee76 = t231;
    *(uint8_t*)0x7fff001fee75 = t232;
    *(uint8_t*)0x7fff001fee74 = t233;
    *(uint8_t*)0x7fff001fee73 = t234;
    *(uint8_t*)0x7fff001fee72 = t235;
    *(uint8_t*)0x7fff001fee71 = t236;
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
    *(uint8_t*)0x7fff001fee97 = t237;
    *(uint8_t*)0x7fff001fee96 = t238;
    *(uint8_t*)0x7fff001fee95 = t239;
    *(uint8_t*)0x7fff001fee94 = t240;
    *(uint8_t*)0x7fff001fee93 = t241;
    *(uint8_t*)0x7fff001fee92 = t242;
    *(uint8_t*)0x7fff001fee91 = t243;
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
    *(uint8_t*)0x7fff001feecf = t244;
    *(uint8_t*)0x7fff001feece = t245;
    *(uint8_t*)0x7fff001feecd = t246;
    *(uint8_t*)0x7fff001feecc = t247;
    *(uint8_t*)0x7fff001feecb = t248;
    *(uint8_t*)0x7fff001feeca = t249;
    *(uint8_t*)0x7fff001feec9 = t250;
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
    *(uint8_t*)0x7fff001fee27 = t251;
    *(uint8_t*)0x7fff001fee26 = t252;
    *(uint8_t*)0x7fff001fee25 = t253;
    *(uint8_t*)0x7fff001fee24 = t254;
    *(uint8_t*)0x7fff001fee23 = t255;
    *(uint8_t*)0x7fff001fee22 = t256;
    *(uint8_t*)0x7fff001fee21 = t257;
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
    *(uint8_t*)0x7fff001fef2f = t258;
    *(uint8_t*)0x7fff001fef2e = t259;
    *(uint8_t*)0x7fff001fef2d = t260;
    *(uint8_t*)0x7fff001fef2c = t261;
    *(uint8_t*)0x7fff001fef2b = t262;
    *(uint8_t*)0x7fff001fef2a = t263;
    *(uint8_t*)0x7fff001fef29 = t264;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t265;
    *(uint8_t*)0x7fff001fef3e = t266;
    *(uint8_t*)0x7fff001fef3d = t267;
    *(uint8_t*)0x7fff001fef3c = t268;
    *(uint8_t*)0x7fff001fef3b = t269;
    *(uint8_t*)0x7fff001fef3a = t270;
    *(uint8_t*)0x7fff001fef39 = t271;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t272;
    *(uint8_t*)0x7fff001fef46 = t273;
    *(uint8_t*)0x7fff001fef45 = t274;
    *(uint8_t*)0x7fff001fef44 = t275;
    *(uint8_t*)0x7fff001fef43 = t276;
    *(uint8_t*)0x7fff001fef42 = t277;
    *(uint8_t*)0x7fff001fef41 = t278;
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
    *(uint8_t*)0x7fff001fef67 = t279;
    *(uint8_t*)0x7fff001fef66 = t280;
    *(uint8_t*)0x7fff001fef65 = t281;
    *(uint8_t*)0x7fff001fef64 = t282;
    *(uint8_t*)0x7fff001fef63 = t283;
    *(uint8_t*)0x7fff001fef62 = t284;
    *(uint8_t*)0x7fff001fef61 = t285;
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
    *(uint8_t*)0x7fff001fef97 = t286;
    *(uint8_t*)0x7fff001fef96 = t287;
    *(uint8_t*)0x7fff001fef95 = t288;
    *(uint8_t*)0x7fff001fef94 = t289;
    *(uint8_t*)0x7fff001fef93 = t290;
    *(uint8_t*)0x7fff001fef92 = t291;
    *(uint8_t*)0x7fff001fef91 = t292;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t293;
    *(uint8_t*)0x7fff001fef9e = t294;
    *(uint8_t*)0x7fff001fef9d = t295;
    *(uint8_t*)0x7fff001fef9c = t296;
    *(uint8_t*)0x7fff001fef9b = t297;
    *(uint8_t*)0x7fff001fef9a = t298;
    *(uint8_t*)0x7fff001fef99 = t299;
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
    *(uint8_t*)0x7fff001fefb7 = t300;
    *(uint8_t*)0x7fff001fefb6 = t301;
    *(uint8_t*)0x7fff001fefb5 = t302;
    *(uint8_t*)0x7fff001fefb4 = t303;
    *(uint8_t*)0x7fff001fefb3 = t304;
    *(uint8_t*)0x7fff001fefb2 = t305;
    *(uint8_t*)0x7fff001fefb1 = t306;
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

    // 0x140483bf3: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14102f2de: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14102f2ef: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1419562af: push rbp
    *(uint8_t*)0x7fff001fee37 = t279;
    *(uint8_t*)0x7fff001fee36 = t280;
    *(uint8_t*)0x7fff001fee35 = t281;
    *(uint8_t*)0x7fff001fee34 = t282;
    *(uint8_t*)0x7fff001fee33 = t283;
    *(uint8_t*)0x7fff001fee32 = t284;
    *(uint8_t*)0x7fff001fee31 = t285;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1419562be: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x52;
    *(uint8_t*)0x7fff001fed96 = 0xce;
    *(uint8_t*)0x7fff001fed95 = 0xac;
    *(uint8_t*)0x7fff001fed94 = 0xae;
    *(uint8_t*)0x7fff001fed93 = 0xcc;
    *(uint8_t*)0x7fff001fed92 = 0x4c;
    *(uint8_t*)0x7fff001fed91 = 0xc3;
    *(uint64_t*)0x7fff001fed90 = v2792;

    // 0x1419562e2: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v2805;

    // 0x1419562ec: cmp esi, 0x58
    *(bytes<0>*)<sym> = 0x400;

    // 0x141956307: test eax, 0x7fffff
    *(bytes<0>*)<sym> = 0x400000;

    // 0x141956332: cmp r14, rax
    *(bytes<0>*)<sym> = 0x639b54e063fe5dd;

    // 0x141956345: cmp r14, rax
    *(bytes<0>*)<sym> = 0x639b54e063fe5de;

    // 0x141956351: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t307;
    *(uint8_t*)0x7fff001fee06 = t308;
    *(uint8_t*)0x7fff001fee05 = t309;
    *(uint8_t*)0x7fff001fee04 = t310;
    *(uint8_t*)0x7fff001fee03 = t311;
    *(uint8_t*)0x7fff001fee02 = t312;
    *(uint8_t*)0x7fff001fee01 = t313;
    *(uint64_t*)0x7fff001fee00 = v2977;

    // 0x14195637d: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t314;
    *(uint8_t*)0x7fff001fed56 = t315;
    *(uint8_t*)0x7fff001fed55 = t316;
    *(uint8_t*)0x7fff001fed54 = t317;
    *(uint8_t*)0x7fff001fed53 = t318;
    *(uint8_t*)0x7fff001fed52 = t319;
    *(uint8_t*)0x7fff001fed51 = t320;
    *(uint64_t*)0x7fff001fed50 = v3025;

    // 0x141956389: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t321;
    *(uint8_t*)0x7fff001fed4e = t322;
    *(uint8_t*)0x7fff001fed4d = t323;
    *(uint8_t*)0x7fff001fed4c = t324;
    *(uint8_t*)0x7fff001fed4b = t325;
    *(uint8_t*)0x7fff001fed4a = t326;
    *(uint8_t*)0x7fff001fed49 = t327;
    *(uint64_t*)0x7fff001fed48 = v3038;

    // 0x141956398: mov qword ptr [rbp - 0xc8], r15
    *(uint8_t*)0x7fff001fed6f = t328;
    *(uint8_t*)0x7fff001fed6e = t329;
    *(uint8_t*)0x7fff001fed6d = t330;
    *(uint8_t*)0x7fff001fed6c = t331;
    *(uint8_t*)0x7fff001fed6b = t332;
    *(uint8_t*)0x7fff001fed6a = t333;
    *(uint8_t*)0x7fff001fed69 = t334;
    *(uint64_t*)0x7fff001fed68 = v3051;

    // 0x1419563b7: mov qword ptr [rbp - 0xf0], r9
    *(uint8_t*)0x7fff001fed47 = t335;
    *(uint8_t*)0x7fff001fed46 = t336;
    *(uint8_t*)0x7fff001fed45 = t337;
    *(uint8_t*)0x7fff001fed44 = t338;
    *(uint8_t*)0x7fff001fed43 = t339;
    *(uint8_t*)0x7fff001fed42 = t340;
    *(uint8_t*)0x7fff001fed41 = t341;
    *(uint64_t*)0x7fff001fed40 = v3068;

    // 0x1419563c6: mov qword ptr [rbp - 0x70], r9
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v3081;

    // 0x1419563ca: mov r9d, dword ptr [r12 + 0xf8]
    *(bytes<0>*)<sym> = t342;

    // 0x1419563d2: mov qword ptr [rbp - 0xf8], r9
    *(uint8_t*)0x7fff001fed3f = t343;
    *(uint8_t*)0x7fff001fed3e = t344;
    *(uint8_t*)0x7fff001fed3d = t345;
    *(uint8_t*)0x7fff001fed3c = t346;
    *(uint8_t*)0x7fff001fed3b = t269;
    *(uint8_t*)0x7fff001fed3a = t270;
    *(uint8_t*)0x7fff001fed39 = t271;
    *(uint64_t*)0x7fff001fed38 = v3095;

    // 0x1419563e1: mov qword ptr [rbp - 0x40], r9
    *(uint8_t*)0x7fff001fedf7 = t347;
    *(uint8_t*)0x7fff001fedf6 = t348;
    *(uint8_t*)0x7fff001fedf5 = t349;
    *(uint8_t*)0x7fff001fedf4 = t350;
    *(uint8_t*)0x7fff001fedf3 = t351;
    *(uint8_t*)0x7fff001fedf2 = t352;
    *(uint8_t*)0x7fff001fedf1 = t353;
    *(uint64_t*)0x7fff001fedf0 = v3108;

    // 0x1419563ed: mov qword ptr [rbp - 0x98], r9
    *(uint8_t*)0x7fff001fed9f = t354;
    *(uint8_t*)0x7fff001fed9e = t355;
    *(uint8_t*)0x7fff001fed9d = t356;
    *(uint8_t*)0x7fff001fed9c = t357;
    *(uint8_t*)0x7fff001fed9b = t358;
    *(uint8_t*)0x7fff001fed9a = t359;
    *(uint8_t*)0x7fff001fed99 = t360;
    *(uint64_t*)0x7fff001fed98 = v3121;

    // 0x1419563fc: mov qword ptr [rbp - 0x48], r9
    *(uint8_t*)0x7fff001fedef = t361;
    *(uint8_t*)0x7fff001fedee = t362;
    *(uint8_t*)0x7fff001feded = t363;
    *(uint8_t*)0x7fff001fedec = t364;
    *(uint8_t*)0x7fff001fedeb = t365;
    *(uint8_t*)0x7fff001fedea = t366;
    *(uint8_t*)0x7fff001fede9 = t367;
    *(uint64_t*)0x7fff001fede8 = v3134;

    // 0x141956408: mov qword ptr [rbp - 8], r11
    *(uint8_t*)0x7fff001fee2f = t368;
    *(uint8_t*)0x7fff001fee2e = t369;
    *(uint8_t*)0x7fff001fee2d = t370;
    *(uint8_t*)0x7fff001fee2c = t371;
    *(uint8_t*)0x7fff001fee2b = t372;
    *(uint8_t*)0x7fff001fee2a = t373;
    *(uint8_t*)0x7fff001fee29 = t374;
    *(uint64_t*)0x7fff001fee28 = v3147;

    // 0x141956414: mov qword ptr [rbp - 0x100], r9
    *(uint8_t*)0x7fff001fed37 = t375;
    *(uint8_t*)0x7fff001fed36 = t376;
    *(uint8_t*)0x7fff001fed35 = t377;
    *(uint8_t*)0x7fff001fed34 = t378;
    *(uint8_t*)0x7fff001fed33 = t379;
    *(uint8_t*)0x7fff001fed32 = t380;
    *(uint8_t*)0x7fff001fed31 = t381;
    *(uint64_t*)0x7fff001fed30 = v3160;

    // 0x14195641b: mov word ptr [rdi + rsi], bx
    *(uint16_t*)0x7fff001fed28 = 0xd01b;

    // 0x14195644c: mov qword ptr [rbp - 0x88], r10
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x1;
    *(uint8_t*)0x7fff001fedab = 0x40;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x3d;
    *(uint64_t*)0x7fff001feda8 = v3066;

    // 0x141956464: mov qword ptr [rbp - 0xd8], rdi
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0xd0;
    *(uint64_t*)0x7fff001fed58 = v3250;

    // 0x141956478: cmp r14, rdi
    *(bytes<0>*)<sym> = 0x8289c2d9c603cb68;

    // 0x1419564c3: mov qword ptr [rdi + rcx], r9
    *(uint8_t*)0x7fff001fed2f = 0x8a;
    *(uint8_t*)0x7fff001fed2e = 0x32;
    *(uint8_t*)0x7fff001fed2d = 0xcf;
    *(uint8_t*)0x7fff001fed2c = 0xd9;
    *(uint8_t*)0x7fff001fed2b = 0x3d;
    *(uint8_t*)0x7fff001fed2a = 0xe3;
    *(uint8_t*)0x7fff001fed29 = 0xb6;
    *(uint64_t*)0x7fff001fed28 = v3332;

    // 0x141956523: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = 0x8a;
    *(uint8_t*)0x7fff001feda6 = 0x32;
    *(uint8_t*)0x7fff001feda5 = 0xcf;
    *(uint8_t*)0x7fff001feda4 = 0xd9;
    *(uint8_t*)0x7fff001feda3 = 0x3d;
    *(uint8_t*)0x7fff001feda2 = 0xe3;
    *(uint8_t*)0x7fff001feda1 = 0xb6;
    *(uint64_t*)0x7fff001feda0 = v3451;

    // 0x141956587: mov qword ptr [rbp - 0x10], rbx
    *(uint64_t*)0x7fff001fee20 = v3282;

    // 0x1419565bb: cmp r14, r8
    *(bytes<0>*)<sym> = 0xdc4a2c6c60b2719a;

    // 0x1419565d0: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = 0x8a;
    *(uint8_t*)0x7fff001fedb6 = 0x32;
    *(uint8_t*)0x7fff001fedb5 = 0xcf;
    *(uint8_t*)0x7fff001fedb4 = 0xd9;
    *(uint8_t*)0x7fff001fedb3 = 0x3d;
    *(uint8_t*)0x7fff001fedb2 = 0xe3;
    *(uint8_t*)0x7fff001fedb1 = 0xb6;
    *(uint64_t*)0x7fff001fedb0 = v3649;

    // 0x1419565d7: mov qword ptr [rbp - 0x18], r13
    *(uint64_t*)0x7fff001fee18 = v3645;

    // 0x1419565f2: mov qword ptr [rsi + rdi], r15
    *(uint8_t*)0x7fff001ff037 = t328;
    *(uint8_t*)0x7fff001ff036 = t329;
    *(uint8_t*)0x7fff001ff035 = t330;
    *(uint8_t*)0x7fff001ff034 = t331;
    *(uint8_t*)0x7fff001ff033 = t332;
    *(uint8_t*)0x7fff001ff032 = t333;
    *(uint8_t*)0x7fff001ff031 = t334;
    *(uint64_t*)0x7fff001ff030 = v3051;

    // 0x14195662a: mov qword ptr [rdi + rsi], r11
    *(uint8_t*)0x7fff001ff02f = t368;
    *(uint8_t*)0x7fff001ff02e = t369;
    *(uint8_t*)0x7fff001ff02d = t370;
    *(uint8_t*)0x7fff001ff02c = t371;
    *(uint8_t*)0x7fff001ff02b = t372;
    *(uint8_t*)0x7fff001ff02a = t373;
    *(uint8_t*)0x7fff001ff029 = t374;
    *(uint64_t*)0x7fff001ff028 = v3147;

    // 0x14195667f: mov qword ptr [rbp - 0x38], r10
    *(uint64_t*)0x7fff001fedf8 = v3532;

    // 0x1419566d8: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v3969;

    // 0x1419566ff: mov qword ptr [rbp - 0xb0], r14
    *(uint8_t*)0x7fff001fed87 = 0x26;
    *(uint8_t*)0x7fff001fed86 = 0xfb;
    *(uint8_t*)0x7fff001fed85 = 0x77;
    *(uint8_t*)0x7fff001fed84 = 0x37;
    *(uint8_t*)0x7fff001fed83 = 0xfa;
    *(uint8_t*)0x7fff001fed82 = 0x3e;
    *(uint8_t*)0x7fff001fed81 = 0xce;
    *(uint64_t*)0x7fff001fed80 = v2807;

    // 0x141956713: mov dword ptr [rbp - 0x60], eax
    *(uint32_t*)0x7fff001fedd0 = 0x0;

    // 0x141956740: mov qword ptr [rbp - 0x58], rsi
    *(uint64_t*)0x7fff001fedd8 = v4075;

    // 0x14195678f: cmp rcx, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141956798: cmp r8, 0x6e80750f
    *(bytes<0>*)<sym> = 0x0;

    // 0x1419567b1: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = 0x7c;
    *(uint8_t*)0x7fff001fed66 = 0xce;
    *(uint8_t*)0x7fff001fed65 = 0x8c;
    *(uint8_t*)0x7fff001fed64 = 0xe8;
    *(uint8_t*)0x7fff001fed63 = 0xdd;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0xea;
    *(uint64_t*)0x7fff001fed60 = v4273;

    // 0x1419567c2: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v4293;

    // 0x1419567c6: mov qword ptr [rbp - 0x78], r12
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x7f;
    *(uint8_t*)0x7fff001fedbc = 0xff;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x1f;
    *(uint8_t*)0x7fff001fedb9 = 0xee;
    *(uint64_t*)0x7fff001fedb8 = v2673;

    // 0x1419567df: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v4335;

    // 0x141956830: mov r11d, r13d
    *(bytes<0>*)<sym> = t382;

    // 0x141956833: and r11d, r14d
    *(bytes<0>*)<sym> = t383;

    // 0x141956853: lea r8d, [r9 + r13]
    *(bytes<0>*)<sym> = t382;

    // 0x14195686d: and edi, r14d
    *(bytes<0>*)<sym> = t384;

    // 0x141956870: and r8d, r14d
    *(bytes<0>*)<sym> = t384;

    // 0x14195687e: lea eax, [rdx + r13]
    *(bytes<0>*)<sym> = t385;

    // 0x141956882: and r13d, r14d
    *(bytes<0>*)<sym> = t386;

    // 0x141956887: cmp r11d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141956890: cmp r8d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1419568a5: mov dword ptr [rdi + r15], r11d
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x0;
    *(uint8_t*)0x7fff001ff020 = 0x0;
    *(uint32_t*)0x7fff001ff020 = 0x0;

    // 0x1419568ae: and r15d, r14d
    *(bytes<0>*)<sym> = t387;

    // 0x1419568b6: and r14d, eax
    *(bytes<0>*)<sym> = t388;

    // 0x1419568e8: cmp r13d, r15d
    *(bytes<0>*)<sym> = t389;

    // 0x1419568f3: test edx, 0x3ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1419568fe: or eax, edi
    *(bytes<0>*)<sym> = t390;

    // 0x141956902: cmp r14d, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14195690f: test ecx, 0x3ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141956921: add r11d, esi
    *(bytes<0>*)<sym> = t391;

    // 0x141956924: add r11d, eax
    *(bytes<0>*)<sym> = t392;

    // 0x141956941: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t393;
    *(uint8_t*)0x7fff001fedd6 = t394;
    *(uint8_t*)0x7fff001fedd5 = t395;
    *(uint8_t*)0x7fff001fedd4 = t396;
    *(uint8_t*)0x7fff001fedd3 = t397;
    *(uint8_t*)0x7fff001fedd2 = t398;
    *(uint8_t*)0x7fff001fedd1 = t399;
    *(uint64_t*)0x7fff001fedd0 = v4903;

    // 0x141956a78: mov qword ptr [rbp - 0x58], r10
    *(uint8_t*)0x7fff001feddf = t400;
    *(uint8_t*)0x7fff001fedde = t401;
    *(uint8_t*)0x7fff001feddd = t402;
    *(uint8_t*)0x7fff001feddc = t403;
    *(uint8_t*)0x7fff001feddb = t404;
    *(uint8_t*)0x7fff001fedda = t405;
    *(uint8_t*)0x7fff001fedd9 = t406;
    *(uint64_t*)0x7fff001fedd8 = v5270;

    // 0x141956aca: cmp r10, rcx
    *(bytes<0>*)<sym> = t407;

    // 0x141956ad5: and ecx, edx
    *(bytes<0>*)<sym> = t408;

    // 0x141956ada: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t409;
    *(uint8_t*)0x7fff001fedf6 = t410;
    *(uint8_t*)0x7fff001fedf5 = t411;
    *(uint8_t*)0x7fff001fedf4 = t412;
    *(uint8_t*)0x7fff001fedf3 = t413;
    *(uint8_t*)0x7fff001fedf2 = t414;
    *(uint8_t*)0x7fff001fedf1 = t415;
    *(uint64_t*)0x7fff001fedf0 = v5387;

    // 0x141956b97: mov qword ptr [rbp - 8], r8
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v5604;

    // 0x141956bf3: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x4dc259267671734b;

    // 0x141956c28: mov qword ptr [rbp - 0x38], r11
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5775;

    // 0x141956c36: mov qword ptr [rbp - 0x50], rbx
    *(uint8_t*)0x7fff001fede7 = 0x5a;
    *(uint8_t*)0x7fff001fede6 = 0x95;
    *(uint8_t*)0x7fff001fede5 = 0xd0;
    *(uint8_t*)0x7fff001fede4 = 0x23;
    *(uint8_t*)0x7fff001fede3 = 0xbb;
    *(uint8_t*)0x7fff001fede2 = 0x2e;
    *(uint8_t*)0x7fff001fede1 = 0x9;
    *(uint64_t*)0x7fff001fede0 = v5804;

    // 0x141956d18: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6070;

    // 0x141956d5c: mov qword ptr [rcx + rbx], rax
    *(uint8_t*)0x7fff001ff00f = 0x7c;
    *(uint8_t*)0x7fff001ff00e = 0xce;
    *(uint8_t*)0x7fff001ff00d = 0x8c;
    *(uint8_t*)0x7fff001ff00c = 0xe8;
    *(uint8_t*)0x7fff001ff00b = 0xdd;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0xea;
    *(uint64_t*)0x7fff001ff008 = v5022;

    // 0x141956d77: cmp r11, rax
    *(bytes<0>*)<sym> = t416;

    // 0x141956d8a: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6194;

    // 0x141956dbd: mov qword ptr [rbp - 0xc0], r9
    *(uint8_t*)0x7fff001fed77 = t417;
    *(uint8_t*)0x7fff001fed76 = t418;
    *(uint8_t*)0x7fff001fed75 = t419;
    *(uint8_t*)0x7fff001fed74 = t420;
    *(uint8_t*)0x7fff001fed73 = t421;
    *(uint8_t*)0x7fff001fed72 = t422;
    *(uint8_t*)0x7fff001fed71 = t423;
    *(uint64_t*)0x7fff001fed70 = v6265;

    // 0x141956ea6: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6533;

    // 0x141956ef0: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x84568c80ac5c5a4a;

    // 0x141956f66: mov qword ptr [rbp - 0xb8], r11
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v6647;

    // 0x141956f70: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t424;
    *(uint8_t*)0x7fff001fee26 = t425;
    *(uint8_t*)0x7fff001fee25 = t426;
    *(uint8_t*)0x7fff001fee24 = t427;
    *(uint8_t*)0x7fff001fee23 = t428;
    *(uint8_t*)0x7fff001fee22 = t429;
    *(uint8_t*)0x7fff001fee21 = t430;
    *(uint64_t*)0x7fff001fee20 = v6790;

    // 0x141956fb2: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v6863;

    // 0x141957041: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v7089;

    // 0x141957060: mov qword ptr [rbp - 0x68], r9
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v7038;

    // 0x14195706b: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v7162;

    // 0x141957079: or eax, r10d
    *(bytes<0>*)<sym> = t431;

    // 0x14195707c: lea r12d, [r11 + r10]
    *(bytes<0>*)<sym> = t432;

    // 0x141957083: sub r12d, eax
    *(bytes<0>*)<sym> = t433;

    // 0x141957097: mov esi, r10d
    *(bytes<0>*)<sym> = t434;

    // 0x14195709f: and esi, eax
    *(bytes<0>*)<sym> = t435;

    // 0x1419570a1: and edx, eax
    *(bytes<0>*)<sym> = t436;

    // 0x1419570a3: and r12d, eax
    *(bytes<0>*)<sym> = t437;

    // 0x1419570ba: mov ebx, r13d
    *(bytes<0>*)<sym> = t438;

    // 0x1419570bd: and ebx, r9d
    *(bytes<0>*)<sym> = t439;

    // 0x1419570c0: lea edi, [rax + r13]
    *(bytes<0>*)<sym> = t438;

    // 0x1419570c4: or r13d, eax
    *(bytes<0>*)<sym> = t438;

    // 0x1419570ca: cmp esi, edx
    *(bytes<0>*)<sym> = t440;

    // 0x1419570d2: cmp r12d, edx
    *(bytes<0>*)<sym> = t441;

    // 0x1419570d9: add edi, r8d
    *(bytes<0>*)<sym> = t442;

    // 0x1419570de: and edx, r9d
    *(bytes<0>*)<sym> = t443;

    // 0x1419570e1: sub edi, r13d
    *(bytes<0>*)<sym> = t444;

    // 0x1419570e4: sub edi, esi
    *(bytes<0>*)<sym> = t445;

    // 0x1419570e6: and r9d, edi
    *(bytes<0>*)<sym> = t446;

    // 0x1419570fb: or edi, r10d
    *(bytes<0>*)<sym> = t447;

    // 0x141957100: cmp ebx, edx
    *(bytes<0>*)<sym> = t448;

    // 0x141957105: add eax, r8d
    *(bytes<0>*)<sym> = t449;

    // 0x14195710a: test eax, 0x7fffff
    *(bytes<0>*)<sym> = t450;

    // 0x141957112: and ebx, r8d
    *(bytes<0>*)<sym> = t451;

    // 0x141957115: or ebx, ecx
    *(bytes<0>*)<sym> = t452;

    // 0x141957119: cmp r9d, edx
    *(bytes<0>*)<sym> = t453;

    // 0x141957124: mov qword ptr [rcx], rdx
    *(uint8_t*)0x7fff001fee47 = t454;
    *(uint8_t*)0x7fff001fee46 = t455;
    *(uint8_t*)0x7fff001fee45 = t456;
    *(uint8_t*)0x7fff001fee44 = t457;
    *(uint8_t*)0x7fff001fee43 = t458;
    *(uint8_t*)0x7fff001fee42 = t459;
    *(uint8_t*)0x7fff001fee41 = t460;
    *(uint64_t*)0x7fff001fee40 = v7492;

    // 0x141957127: mov qword ptr [rcx + 8], r15
    *(uint8_t*)0x7fff001fee4f = t461;
    *(uint8_t*)0x7fff001fee4e = t462;
    *(uint8_t*)0x7fff001fee4d = t463;
    *(uint8_t*)0x7fff001fee4c = t464;
    *(uint8_t*)0x7fff001fee4b = t465;
    *(uint8_t*)0x7fff001fee4a = t466;
    *(uint8_t*)0x7fff001fee49 = t467;
    *(uint64_t*)0x7fff001fee48 = v7049;

    // 0x14195712f: mov qword ptr [rcx + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint64_t*)0x7fff001fee70 = v7516;

    // 0x141957136: add r13d, esi
    *(bytes<0>*)<sym> = t468;

    // 0x141957139: neg r13d
    *(bytes<0>*)<sym> = t469;

    // 0x14195713e: test r13d, 0x7fffff
    *(bytes<0>*)<sym> = t470;

    // 0x141957148: and ecx, esi
    *(bytes<0>*)<sym> = t471;

    // 0x14195714a: or ecx, eax
    *(bytes<0>*)<sym> = t472;

    // 0x14195714c: add ecx, edi
    *(bytes<0>*)<sym> = t473;

    // 0x14195714e: add r11d, r10d
    *(bytes<0>*)<sym> = t447;

    // 0x141957151: add r11d, ebx
    *(bytes<0>*)<sym> = t474;

    // 0x141957154: sub r11d, ecx
    *(bytes<0>*)<sym> = t475;

    // 0x1419571d3: or ebx, r12d
    *(bytes<0>*)<sym> = t476;

    // 0x1419571d6: cmp rsi, rdi
    *(bytes<0>*)<sym> = t477;

    // 0x1419571d9: adc r8d, r12d
    *(bytes<0>*)<sym> = t478;

    // 0x1419571df: cmp rsi, rcx
    *(bytes<0>*)<sym> = t479;

    // 0x1419571e2: sbb r8d, ebx
    *(bytes<0>*)<sym> = t480;

    // 0x1419571e9: mov qword ptr [r12 + 0x50], r14
    *(uint8_t*)0x7fff001fee97 = t481;
    *(uint8_t*)0x7fff001fee96 = t482;
    *(uint8_t*)0x7fff001fee95 = t483;
    *(uint8_t*)0x7fff001fee94 = t484;
    *(uint8_t*)0x7fff001fee93 = t485;
    *(uint8_t*)0x7fff001fee92 = t486;
    *(uint8_t*)0x7fff001fee91 = t487;
    *(uint64_t*)0x7fff001fee90 = v7221;

    // 0x141957209: mov qword ptr [r12 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t488;
    *(uint8_t*)0x7fff001fef2e = t489;
    *(uint8_t*)0x7fff001fef2d = t490;
    *(uint8_t*)0x7fff001fef2c = t491;
    *(uint8_t*)0x7fff001fef2b = t492;
    *(uint8_t*)0x7fff001fef2a = t493;
    *(uint8_t*)0x7fff001fef29 = t494;
    *(uint64_t*)0x7fff001fef28 = v7850;

    // 0x14195726a: mov qword ptr [r12 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = 0x7c;
    *(uint8_t*)0x7fff001fef36 = 0xce;
    *(uint8_t*)0x7fff001fef35 = 0x8c;
    *(uint8_t*)0x7fff001fef34 = 0xe8;
    *(uint8_t*)0x7fff001fef33 = 0xdd;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0xea;
    *(uint64_t*)0x7fff001fef30 = v7983;

    // 0x1419572a5: mov qword ptr [r12 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t495;
    *(uint8_t*)0x7fff001fefb6 = t496;
    *(uint8_t*)0x7fff001fefb5 = t497;
    *(uint8_t*)0x7fff001fefb4 = t498;
    *(uint8_t*)0x7fff001fefb3 = t499;
    *(uint8_t*)0x7fff001fefb2 = t500;
    *(uint8_t*)0x7fff001fefb1 = t501;
    *(uint64_t*)0x7fff001fefb0 = v8068;

    // 0x14195730b: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t502;
    *(uint8_t*)0x7fff001fefde = t503;
    *(uint8_t*)0x7fff001fefdd = t504;
    *(uint8_t*)0x7fff001fefdc = t505;
    *(uint8_t*)0x7fff001fefdb = t506;
    *(uint8_t*)0x7fff001fefda = t507;
    *(uint8_t*)0x7fff001fefd9 = t508;
    *(uint64_t*)0x7fff001fefd8 = v8177;

    // 0x14046c9c3: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x46;
    *(uint8_t*)0x7fff001fee39 = 0xc9;
    *(uint64_t*)0x7fff001fee38 = 0x14046c9c8;

    // 0x14046c9d0: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x46;
    *(uint8_t*)0x7fff001feff9 = 0xc9;
    *(uint64_t*)0x7fff001feff8 = 0x14046c9d4;

    // 0x7cce8ce8dd01005a: add byte ptr [rax], al
    *(uint8_t*)0x7cce8ce8dd00ea1e = 0xa2;
```
