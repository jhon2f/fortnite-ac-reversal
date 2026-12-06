# Devirtualized pseudocode — chain bdll_1803e13df

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803e13df` |
| seed | `0x967b4e8a79b677aa` |
| insns_emulated | `3841` |
| expected_insns | `1133` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x9f3f3d07c3ad9f42` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1110 |
| raw mem_writes | 6469 |
| stmts after lifting | 2459 |
| constant-only writes before fold | 1227 |
| constant-only writes after fold  | 1227 |
| byte-stores coalesced | 125 |
| stmts killed by DCE | 664 |
| CSE duplicate RHS avoided | 66 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.52 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x9f3f3d07c3ad9f44
```

## CSE common sub-expressions

```
    t1 = zext<?>(v2961)
    t2 = zext<?>(v3643)
    t3 = zext<?>(v3671)
    t4 = concat(0x0, (((~(v3688) & ~(v3692)) == 1) ? 0x1 : 0x0))
    t5 = zext<?>(v3696)
    t6 = zext<?>(v3715)
    t7 = zext<?>(v3723)
    t8 = zext<?>(v3731)
    t9 = zext<?>(v3759)
   t10 = concat(0x0, (((~(v3776) & ~(v3780)) == 1) ? 0x1 : 0x0))
   t11 = concat(0x0, ((v3796 == 1) ? 0x1 : 0x0))
   t12 = zext<?>(v3800)
   t13 = zext<?>(v3803)
   t14 = zext<?>(v3811)
   t15 = zext<?>(v3819)
   t16 = zext<?>(v3836)
   t17 = zext<?>(v3844)
   t18 = zext<?>(v3852)
   t19 = zext<?>(v3860)
   t20 = zext<?>(v3875)
   t21 = concat(extract<63:8>(v3876), extract<7:0>(v3875))
   t22 = concat(0x7fff001fed, (((~(v3893) & ~(v3897)) == 1) ? 0x1 : 0x0))
   t23 = concat(0x0, (((v3796 == 1) ? 0x1 : 0x0) & (((~(v3688) & ~(v3692)) == 1) ? 0x1 : 0x0)))
   t24 = concat(0x0, ((((~(v3776) & ~(v3780)) == 1) ? 0x1 : 0x0) | (((v3796 == 1) ? 0x1 : 0x0) & (((~(v3688) & ~(v3692)) == 1) ? 0x1 : 0x0))))
   t25 = concat(0x0, ((v3938 == 1) ? 0x1 : 0x0))
   t26 = concat(0x0, (((v3938 == 1) ? 0x1 : 0x0) & ((((~(v3776) & ~(v3780)) == 1) ? 0x1 : 0x0) | (((v3796 == 1) ? 0x1 : 0x0) & (((~(v3688) & ~(v3692)) == 1) ? 0x1 : 0x0)))))
   t27 = concat(0x0, ((((v3938 == 1) ? 0x1 : 0x0) & ((((~(v3776) & ~(v3780)) == 1) ? 0x1 : 0x0) | (((v3796 == 1) ? 0x1 : 0x0) & (((~(v3688) & ~(v3692)) == 1) ? 0x1 : 0x0)))) | (((~(v3893) & ~(v3897)) == 1) ? 0x1 : 0x0)))
   t28 = concat(0x0, (((((v3938 == 1) ? 0x1 : 0x0) & ((((~(v3776) & ~(v3780)) == 1) ? 0x1 : 0x0) | (((v3796 == 1) ? 0x1 : 0x0) & (((~(v3688) & ~(v3692)) == 1) ? 0x1 : 0x0)))) | (((~(v3893) & ~(v3897)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v3875)))
   t29 = zext<?>(v3965)
   t30 = zext<?>(v3968)
   t31 = zext<?>(v3976)
   t32 = zext<?>(v3984)
   t33 = concat(0x0, 0x0, 0x0, 0x0, v3995, v3996, v3997, v3998)
   t34 = (v4111 ^ v4109)
   t35 = (v4115 * v4109)
   t36 = (v4126 >> 0x3c)
   t37 = (v4135 >> 0x20)
   t38 = (v4137 >> (zext<64>(extract<7:0>(v4128)) & 0x3f))
   t39 = (v4144 ^ v4122)
   t40 = (v4151 * v4109)
   t41 = (v4164 ^ v4162)
   t42 = (v4168 * v4162)
   t43 = (v4179 >> 0x3c)
   t44 = (v4188 >> 0x20)
   t45 = (v4190 >> (zext<64>(extract<7:0>(v4181)) & 0x3f))
   t46 = (v4197 ^ v4175)
   t47 = (v4204 * v4162)
   t48 = (v4158 ^ v4211)
   t49 = (v4222 ^ v4215)
   t50 = (v4246 ^ v4244)
   t51 = (v4248 * v4244)
   t52 = (v4259 >> 0x3c)
   t53 = (v4268 >> 0x20)
   t54 = (v4270 >> (zext<64>(extract<7:0>(v4261)) & 0x3f))
   t55 = (v4277 ^ v4255)
   t56 = (v4284 * v4244)
   t57 = (v4291 ^ v4211)
   t58 = (v4302 ^ v4295)
   t59 = (v4304 | v4231)
   t60 = concat(0x0, ((v4373 == 1) ? 0x1 : 0x0))
   t61 = (v4166 ^ v4377)
   t62 = (v4392 * v4377)
   t63 = (v4403 >> 0x3c)
   t64 = (v4412 >> 0x20)
   t65 = (v4414 >> (zext<64>(extract<7:0>(v4405)) & 0x3f))
   t66 = (v4421 ^ v4399)
   t67 = (v4428 * v4377)
   t68 = (v4435 ^ v4211)
   t69 = (v4446 ^ v4439)
   t70 = concat(0x0, ((v4453 == 1) ? 0x1 : 0x0))
   t71 = zext<?>(v4470)
   t72 = (v4351 * v4471)
   t73 = (v4478 - v4486)
   t74 = (v4504 + v4486)
   t75 = (v4512 + v4500)
   t76 = (v4895 ^ v4891)
   t77 = (v4897 * v4891)
   t78 = (v4908 >> 0x3c)
   t79 = (v4917 >> 0x20)
   t80 = (v4919 >> (zext<64>(extract<7:0>(v4910)) & 0x3f))
   t81 = (v4926 ^ v4904)
   t82 = (v4953 * v4891)
   t83 = (v4966 ^ v4964)
   t84 = (v4968 * v4964)
   t85 = (v4979 >> 0x3c)
   t86 = (v4988 >> 0x20)
   t87 = (v4990 >> (zext<64>(extract<7:0>(v4981)) & 0x3f))
   t88 = (v4997 ^ v4975)
   t89 = (v5004 * v4964)
   t90 = (v4960 ^ v5011)
   t91 = (v5024 ^ v5022)
   t92 = (v5026 * v5022)
   t93 = (v5037 >> 0x3c)
   t94 = (v5046 >> 0x20)
   t95 = (v5048 >> (zext<64>(extract<7:0>(v5039)) & 0x3f))
   t96 = (v5062 ^ v5015)
   t97 = (v5055 ^ v5033)
   t98 = (v5084 * v5022)
   t99 = (v5091 ^ v5011)
  t100 = (v5106 ^ v5099)
  t101 = concat(0x0, ((v5120 == 1) ? 0x1 : 0x0))
  t102 = (v4893 ^ v5131)
  t103 = (v5133 * v5131)
  t104 = (v5144 >> 0x3c)
  t105 = (v5153 >> 0x20)
  t106 = (v5155 >> (zext<64>(extract<7:0>(v5146)) & 0x3f))
  t107 = (v5162 ^ v5140)
  t108 = (v5169 * v5131)
  t109 = (v5176 ^ v5011)
  t110 = (v5187 ^ v5180)
  t111 = (v5115 | v5071)
  t112 = (v5207 | v5189)
  t113 = concat(0x0, ((v5219 == 0) ? 0x1 : 0x0))
  t114 = zext<?>(v5225)
  t115 = zext<?>(v5246)
  t116 = (v5267 ^ v5265)
  t117 = (v5269 * v5265)
  t118 = (v5280 >> 0x3c)
  t119 = (v5289 >> 0x20)
  t120 = (v5291 >> (zext<64>(extract<7:0>(v5282)) & 0x3f))
  t121 = (v5298 ^ v5276)
  t122 = (v5305 * v5265)
  t123 = (v5312 ^ v4211)
  t124 = (v5346 * v5233)
  t125 = (v5323 - v5358)
  t126 = (v5374 + v5366)
  t127 = (v5376 * v5247)
  t128 = (v5426 + v5358)
  t129 = (v5631 - v5430)
  t130 = (v5807 - v5430)
  t131 = (v5814 - v5641)
  t132 = (v5830 + v5822)
  t133 = (v5862 ^ v5858)
  t134 = (v5864 * v5858)
  t135 = (v5875 >> 0x3c)
  t136 = (v5884 >> 0x20)
  t137 = (v5886 >> (zext<64>(extract<7:0>(v5877)) & 0x3f))
  t138 = (v5893 ^ v5871)
  t139 = (v5900 * v5858)
  t140 = (v5913 ^ v5911)
  t141 = (v5915 * v5911)
  t142 = (v5926 >> 0x3c)
  t143 = (v5935 >> 0x20)
  t144 = (v5937 >> (zext<64>(extract<7:0>(v5928)) & 0x3f))
  t145 = (v5944 ^ v5922)
  t146 = (v5951 * v5911)
  t147 = (v5907 ^ v5958)
  t148 = (v5971 ^ v5969)
  t149 = (v5973 * v5969)
  t150 = (v5984 >> 0x3c)
  t151 = (v5993 >> 0x20)
  t152 = (v5995 >> (zext<64>(extract<7:0>(v5986)) & 0x3f))
  t153 = (v6009 ^ v5962)
  t154 = (v6002 ^ v5980)
  t155 = (v6018 * v5969)
  t156 = (v6025 ^ v5958)
  t157 = (v6036 ^ v6029)
  t158 = (v6054 + v5430)
  t159 = (v6064 - v6056)
  t160 = (v6038 | v6011)
  t161 = concat(extract<63:8>(v6091), ((v6096 == 1) ? 0x1 : 0x0))
  t162 = (v6102 ^ v6100)
  t163 = (v6104 * v6100)
  t164 = (v6115 >> 0x3c)
  t165 = (v6124 >> 0x20)
  t166 = (v6126 >> (zext<64>(extract<7:0>(v6117)) & 0x3f))
  t167 = (v6133 ^ v6111)
  t168 = (v6140 * v6100)
  t169 = concat(extract<63:8>(v6091), 0x0)
  t170 = (v6147 ^ v5958)
  t171 = concat(0x0, ((v6173 == 1) ? 0x1 : 0x0))
  t172 = (v5860 ^ v6190)
  t173 = (v6192 * v6190)
  t174 = (v6203 >> 0x3c)
  t175 = (v6212 >> 0x20)
  t176 = (v6214 >> (zext<64>(extract<7:0>(v6205)) & 0x3f))
  t177 = (v6221 ^ v6199)
  t178 = (v6228 * v6190)
  t179 = (v6235 ^ v5958)
  t180 = (v6257 - v5430)
  t181 = (v6259 - v5641)
  t182 = (v6291 + v6283)
  t183 = (v6056 + v3317)
  t184 = (v6317 + v6309)
  t185 = (v6369 - v6361)
  t186 = (v6379 + v6371)
  t187 = concat(extract<63:8>(v6199), 0x1)
  t188 = concat(extract<63:8>(v6199), 0x0)
  t189 = (v6498 * v6455)
  t190 = (v6504 * v6506)
  t191 = (v6506 - v6512)
  t192 = (v6500 - v6528)
  t193 = (v6536 * v5226)
  t194 = (v6514 - v6548)
  t195 = (v6508 - v6528)
  t196 = (v6564 - v6544)
  t197 = (v6544 + v6528)
  t198 = (v6572 * v5247)
  t199 = (v6556 - v6588)
  t200 = (v6580 + v6588)
  t201 = (v6600 + v6657)
  t202 = (v7024 | v5247)
  t203 = (v7059 * v7042)
  t204 = (v7069 - v7063)
  t205 = (v7087 - v7063)
  t206 = (v7077 + v7097)
  t207 = (v7089 - v7097)
  t208 = (v7177 * v7179)
  t209 = (v7042 * v7185)
  t210 = (v7197 - v7193)
  t211 = (v7193 + v7221)
  t212 = (v7185 - v7225)
  t213 = (v7181 - v7205)
  t214 = (v7205 + v7221)
  t215 = (v7241 - v7221)
  t216 = concat(extract<63:8>(v7271), 0x0)
  t217 = (v7395 * v7397)
  t218 = (v7403 * v7399)
  t219 = (v7409 * v7399)
  t220 = (v7405 + v7397)
  t221 = (v7423 * v7397)
  t222 = (v7425 + v7411)
  t223 = (v7429 * v7351)
  t224 = (v7415 + v7437)
  t225 = (v7411 - v7437)
  t226 = (v7457 * v7397)
  t227 = (v7441 + v7463)
  t228 = (v7459 + v7449)
  t229 = (v7475 - v7463)
  t230 = (v7449 - v7463)
  t231 = (v7533 * v7535)
  t232 = (v7541 * v7537)
  t233 = (v7543 + v7535)
  t234 = (v7561 * v7537)
  t235 = (v7557 + v7563)
  t236 = (v7567 * v7351)
  t237 = (v7547 + v7575)
  t238 = (v7563 - v7575)
  t239 = (v7597 + v7579)
  t240 = (v7609 * v7611)
  t241 = (v7635 * v7619)
  t242 = (v7627 - v7637)
  t243 = (v7619 - v7637)
  t244 = (v7649 * v7351)
  t245 = (v7641 + v7665)
  t246 = (v7657 - v7665)
  t247 = (v7685 + v7669)
  t248 = (v7144 - v7697)
  t249 = (v7707 + v7699)
  t250 = (v7709 * v7329)
  t251 = (v7721 * v7697)
  t252 = (v7723 - v7717)
  t253 = (v7727 * v7351)
  t254 = (v7735 + v7717)
  t255 = (v7697 + v7739)
  t256 = -(v7739)
  t257 = (v7763 + v7747)
  t258 = (v7782 | v5064)
  t259 = concat(0x0, ((v7789 == 1) ? 0x1 : 0x0))
  t260 = zext<?>(v7793)
  t261 = zext<?>(v7796)
  t262 = (v7804 | v4304)
  t263 = (v7806 | v4224)
  t264 = concat(0x0, ((v7827 == 0) ? 0x1 : 0x0))
  t265 = zext<?>(v7959)
  t266 = zext<?>(v7962)
  t267 = (v7963 | v7970)
  t268 = (v8178 + v5316)
  t269 = (v8180 * v7351)
  t270 = (v8192 - v8188)
  t271 = (v8208 - v8188)
  t272 = (v8228 + v8226)
  t273 = (v8188 + v3317)
  t274 = (v8254 + v8246)
  t275 = (v8287 * v7329)
  t276 = (v7329 * v8293)
  t277 = (v8295 + v8299)
  t278 = (v8301 * v7351)
  t279 = (v8295 - v8303)
  t280 = (v8315 + v8307)
  t281 = (v8307 - v8325)
  t282 = (v8299 + v8343)
  t283 = (v8373 + v8365)
  t284 = (v8289 + v3356)
  t285 = (v8387 + v8303)
  t286 = (v8395 + v8325)
  t287 = (v8435 + v8427)
  t288 = (v8437 + v6331)
  t289 = (v8629 * v8627)
  t290 = (v8635 >> 0x20)
  t291 = (v8644 >> 0x3c)
  t292 = (v8637 >> (zext<64>(extract<7:0>(v8646)) & 0x3f))
  t293 = (v8653 ^ v8631)
  t294 = (v8662 * v8627)
  t295 = (v8669 ^ v8625)
  t296 = (v8680 * v8673)
  t297 = -(v8682)
  t298 = (v8698 * v8673)
  t299 = -(v8700)
  t300 = (v8716 * v8673)
  t301 = -(v8718)
  t302 = (v8734 * v8673)
  t303 = (v8740 ^ v8625)
  t304 = (v8742 ^ v8736)
  t305 = (v8756 * v8673)
  t306 = (v8762 - v8758)
  t307 = extract<63:56>(v2059)
  t308 = extract<55:48>(v2059)
  t309 = extract<47:40>(v2059)
  t310 = extract<39:32>(v2059)
  t311 = extract<31:24>(v2059)
  t312 = extract<23:16>(v2059)
  t313 = extract<15:8>(v2059)
  t314 = extract<63:56>(v2050)
  t315 = extract<55:48>(v2050)
  t316 = extract<47:40>(v2050)
  t317 = extract<39:32>(v2050)
  t318 = extract<31:24>(v2050)
  t319 = extract<23:16>(v2050)
  t320 = extract<15:8>(v2050)
  t321 = extract<63:56>(v2056)
  t322 = extract<55:48>(v2056)
  t323 = extract<47:40>(v2056)
  t324 = extract<39:32>(v2056)
  t325 = extract<31:24>(v2056)
  t326 = extract<23:16>(v2056)
  t327 = extract<15:8>(v2056)
  t328 = extract<63:56>(v2048)
  t329 = extract<55:48>(v2048)
  t330 = extract<47:40>(v2048)
  t331 = extract<39:32>(v2048)
  t332 = extract<31:24>(v2048)
  t333 = extract<23:16>(v2048)
  t334 = extract<15:8>(v2048)
  t335 = extract<63:56>(v2049)
  t336 = extract<55:48>(v2049)
  t337 = extract<47:40>(v2049)
  t338 = extract<39:32>(v2049)
  t339 = extract<31:24>(v2049)
  t340 = extract<23:16>(v2049)
  t341 = extract<15:8>(v2049)
  t342 = extract<63:56>(v2055)
  t343 = extract<55:48>(v2055)
  t344 = extract<47:40>(v2055)
  t345 = extract<39:32>(v2055)
  t346 = extract<31:24>(v2055)
  t347 = extract<23:16>(v2055)
  t348 = extract<15:8>(v2055)
  t349 = extract<63:56>(v2054)
  t350 = extract<55:48>(v2054)
  t351 = extract<47:40>(v2054)
  t352 = extract<39:32>(v2054)
  t353 = extract<31:24>(v2054)
  t354 = extract<23:16>(v2054)
  t355 = extract<15:8>(v2054)
  t356 = extract<63:56>(v2051)
  t357 = extract<55:48>(v2051)
  t358 = extract<47:40>(v2051)
  t359 = extract<39:32>(v2051)
  t360 = extract<31:24>(v2051)
  t361 = extract<23:16>(v2051)
  t362 = extract<15:8>(v2051)
  t363 = extract<63:56>(v2247)
  t364 = extract<55:48>(v2247)
  t365 = extract<47:40>(v2247)
  t366 = extract<39:32>(v2247)
  t367 = extract<31:24>(v2247)
  t368 = extract<23:16>(v2247)
  t369 = extract<15:8>(v2247)
  t370 = extract<63:56>(v2058)
  t371 = extract<55:48>(v2058)
  t372 = extract<47:40>(v2058)
  t373 = extract<39:32>(v2058)
  t374 = extract<31:24>(v2058)
  t375 = extract<23:16>(v2058)
  t376 = extract<15:8>(v2058)
  t377 = extract<63:56>(v2053)
  t378 = extract<55:48>(v2053)
  t379 = extract<47:40>(v2053)
  t380 = extract<39:32>(v2053)
  t381 = extract<31:24>(v2053)
  t382 = extract<23:16>(v2053)
  t383 = extract<15:8>(v2053)
  t384 = extract<63:56>(v2057)
  t385 = extract<55:48>(v2057)
  t386 = extract<47:40>(v2057)
  t387 = extract<39:32>(v2057)
  t388 = extract<31:24>(v2057)
  t389 = extract<23:16>(v2057)
  t390 = extract<15:8>(v2057)
  t391 = (0x2135cd9 * extract<31:0>(v2247))
  t392 = extract<63:56>(v3330)
  t393 = extract<55:48>(v3330)
  t394 = extract<47:40>(v3330)
  t395 = extract<39:32>(v3330)
  t396 = extract<31:24>(v3330)
  t397 = extract<23:16>(v3330)
  t398 = extract<15:8>(v3330)
  t399 = extract<63:56>(v3343)
  t400 = extract<55:48>(v3343)
  t401 = extract<47:40>(v3343)
  t402 = extract<39:32>(v3343)
  t403 = extract<31:24>(v3343)
  t404 = extract<23:16>(v3343)
  t405 = extract<15:8>(v3343)
  t406 = extract<63:56>(v3369)
  t407 = extract<55:48>(v3369)
  t408 = extract<47:40>(v3369)
  t409 = extract<39:32>(v3369)
  t410 = extract<31:24>(v3369)
  t411 = extract<23:16>(v3369)
  t412 = extract<15:8>(v3369)
  t413 = extract<63:56>(v3382)
  t414 = extract<55:48>(v3382)
  t415 = extract<47:40>(v3382)
  t416 = extract<39:32>(v3382)
  t417 = extract<31:24>(v3382)
  t418 = extract<23:16>(v3382)
  t419 = extract<15:8>(v3382)
  t420 = extract<63:56>(v3408)
  t421 = extract<55:48>(v3408)
  t422 = extract<47:40>(v3408)
  t423 = extract<39:32>(v3408)
  t424 = extract<31:24>(v3408)
  t425 = extract<23:16>(v3408)
  t426 = extract<15:8>(v3408)
  t427 = extract<63:56>(v3421)
  t428 = extract<55:48>(v3421)
  t429 = extract<47:40>(v3421)
  t430 = extract<39:32>(v3421)
  t431 = extract<31:24>(v3421)
  t432 = extract<23:16>(v3421)
  t433 = extract<15:8>(v3421)
  t434 = extract<63:56>(v3447)
  t435 = extract<55:48>(v3447)
  t436 = extract<47:40>(v3447)
  t437 = extract<39:32>(v3447)
  t438 = extract<31:24>(v3447)
  t439 = extract<23:16>(v3447)
  t440 = extract<15:8>(v3447)
  t441 = extract<63:56>(v3460)
  t442 = extract<55:48>(v3460)
  t443 = extract<47:40>(v3460)
  t444 = extract<39:32>(v3460)
  t445 = extract<31:24>(v3460)
  t446 = extract<23:16>(v3460)
  t447 = extract<15:8>(v3460)
  t448 = extract<63:56>(v3473)
  t449 = extract<55:48>(v3473)
  t450 = extract<47:40>(v3473)
  t451 = extract<39:32>(v3473)
  t452 = extract<31:24>(v3473)
  t453 = extract<23:16>(v3473)
  t454 = extract<15:8>(v3473)
  t455 = (v2961 & 0x3ff)
  t456 = (v2961 >> 0xa)
  t457 = -(extract<15:0>(v3643))
  t458 = (v3671 + extract<31:0>(v3694))
  t459 = (v3696 << 0xa)
  t460 = (v3715 | v3643)
  t461 = (v3696 & 0x3ff)
  t462 = (v2961 >> 0x14)
  t463 = -(extract<15:0>(v3731))
  t464 = extract<31:0>(v3798)
  t465 = (v3800 & extract<31:0>(v3694))
  t466 = (v3803 | extract<31:0>(v3782))
  t467 = (v3811 + v3759)
  t468 = (0x3ff & v3819)
  t469 = (v3819 << 0x14)
  t470 = (v3723 & 0xfffff)
  t471 = (v3852 | v3844)
  t472 = (v2961 >> 0x1e)
  t473 = -(extract<15:0>(v3836))
  t474 = (v3819 & 0x3ff)
  t475 = (((((v3938 == 1) ? 0x1 : 0x0) & ((((~(v3776) & ~(v3780)) == 1) ? 0x1 : 0x0) | (((v3796 == 1) ? 0x1 : 0x0) & (((~(v3688) & ~(v3692)) == 1) ? 0x1 : 0x0)))) | (((~(v3893) & ~(v3897)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v3875))
  t476 = zext<?>(v3964)
  t477 = (v3965 << 0x1e)
  t478 = (v3860 & 0x3fffffff)
  t479 = (v3976 | v3968)
  t480 = extract<31:24>(v3984)
  t481 = extract<23:16>(v3984)
  t482 = extract<15:8>(v3984)
  t483 = extract<7:0>(v3984)
  t484 = extract<63:56>(v4224)
  t485 = extract<55:48>(v4224)
  t486 = extract<47:40>(v4224)
  t487 = extract<39:32>(v4224)
  t488 = extract<31:24>(v4224)
  t489 = extract<23:16>(v4224)
  t490 = extract<15:8>(v4224)
  t491 = extract<63:56>(v4304)
  t492 = extract<55:48>(v4304)
  t493 = extract<47:40>(v4304)
  t494 = extract<39:32>(v4304)
  t495 = extract<31:24>(v4304)
  t496 = extract<23:16>(v4304)
  t497 = extract<15:8>(v4304)
  t498 = extract<63:56>(v4448)
  t499 = extract<55:48>(v4448)
  t500 = extract<47:40>(v4448)
  t501 = extract<39:32>(v4448)
  t502 = extract<31:24>(v4448)
  t503 = extract<23:16>(v4448)
  t504 = extract<15:8>(v4448)
  t505 = (extract<31:0>(v4468) & extract<31:0>(v4375))
  t506 = extract<63:56>(v4520)
  t507 = extract<55:48>(v4520)
  t508 = extract<47:40>(v4520)
  t509 = extract<39:32>(v4520)
  t510 = extract<31:24>(v4520)
  t511 = extract<23:16>(v4520)
  t512 = extract<15:8>(v4520)
  t513 = extract<63:56>(v5064)
  t514 = extract<55:48>(v5064)
  t515 = extract<47:40>(v5064)
  t516 = extract<39:32>(v5064)
  t517 = extract<31:24>(v5064)
  t518 = extract<23:16>(v5064)
  t519 = extract<15:8>(v5064)
  t520 = ((v5120 == 1) ? 0x1 : 0x0)
  t521 = extract<31:0>(v5122)
  t522 = extract<63:56>(v5189)
  t523 = extract<55:48>(v5189)
  t524 = extract<47:40>(v5189)
  t525 = extract<39:32>(v5189)
  t526 = extract<31:24>(v5189)
  t527 = extract<23:16>(v5189)
  t528 = extract<15:8>(v5189)
  t529 = (extract<31:0>(v5223) & 0x1)
  t530 = extract<63:56>(v5226)
  t531 = extract<55:48>(v5226)
  t532 = extract<47:40>(v5226)
  t533 = extract<39:32>(v5226)
  t534 = extract<31:24>(v5225)
  t535 = extract<23:16>(v5225)
  t536 = extract<15:8>(v5225)
  t537 = (v4470 & 0x1)
  t538 = extract<63:56>(v5247)
  t539 = extract<55:48>(v5247)
  t540 = extract<47:40>(v5247)
  t541 = extract<39:32>(v5247)
  t542 = extract<31:24>(v5246)
  t543 = extract<23:16>(v5246)
  t544 = extract<15:8>(v5246)
  t545 = extract<63:56>(v5316)
  t546 = extract<55:48>(v5316)
  t547 = extract<47:40>(v5316)
  t548 = extract<39:32>(v5316)
  t549 = extract<31:24>(v5316)
  t550 = extract<23:16>(v5316)
  t551 = extract<15:8>(v5316)
  t552 = (v6158 - v6165)
  t553 = extract<63:56>(v6239)
  t554 = extract<55:48>(v6239)
  t555 = extract<47:40>(v6239)
  t556 = extract<39:32>(v6239)
  t557 = extract<31:24>(v6239)
  t558 = extract<23:16>(v6239)
  t559 = extract<15:8>(v6239)
  t560 = extract<63:56>(v6331)
  t561 = extract<55:48>(v6331)
  t562 = extract<47:40>(v6331)
  t563 = extract<39:32>(v6331)
  t564 = extract<31:24>(v6331)
  t565 = extract<23:16>(v6331)
  t566 = extract<15:8>(v6331)
  t567 = extract<63:56>(v7024)
  t568 = extract<55:48>(v7024)
  t569 = extract<47:40>(v7024)
  t570 = extract<39:32>(v7024)
  t571 = extract<63:56>(v7121)
  t572 = extract<55:48>(v7121)
  t573 = extract<47:40>(v7121)
  t574 = extract<39:32>(v7121)
  t575 = extract<31:24>(v7121)
  t576 = extract<23:16>(v7121)
  t577 = extract<15:8>(v7121)
  t578 = (v7793 & extract<31:0>(v7791))
  t579 = extract<63:56>(v7831)
  t580 = extract<55:48>(v7831)
  t581 = extract<47:40>(v7831)
  t582 = extract<39:32>(v7831)
  t583 = extract<31:24>(v7831)
  t584 = extract<23:16>(v7831)
  t585 = extract<15:8>(v7831)
  t586 = extract<63:56>(v6661)
  t587 = extract<55:48>(v6661)
  t588 = extract<47:40>(v6661)
  t589 = extract<39:32>(v6661)
  t590 = extract<31:24>(v6661)
  t591 = extract<23:16>(v6661)
  t592 = extract<15:8>(v6661)
  t593 = extract<63:56>(v7868)
  t594 = extract<55:48>(v7868)
  t595 = extract<47:40>(v7868)
  t596 = extract<39:32>(v7868)
  t597 = extract<31:24>(v7868)
  t598 = extract<23:16>(v7868)
  t599 = extract<15:8>(v7868)
  t600 = extract<63:56>(v7293)
  t601 = extract<55:48>(v7293)
  t602 = extract<47:40>(v7293)
  t603 = extract<39:32>(v7293)
  t604 = extract<31:24>(v7293)
  t605 = extract<23:16>(v7293)
  t606 = extract<15:8>(v7293)
  t607 = extract<63:56>(v7525)
  t608 = extract<55:48>(v7525)
  t609 = extract<47:40>(v7525)
  t610 = extract<39:32>(v7525)
  t611 = extract<31:24>(v7525)
  t612 = extract<23:16>(v7525)
  t613 = extract<15:8>(v7525)
  t614 = extract<63:56>(v7601)
  t615 = extract<55:48>(v7601)
  t616 = extract<47:40>(v7601)
  t617 = extract<39:32>(v7601)
  t618 = extract<31:24>(v7601)
  t619 = extract<23:16>(v7601)
  t620 = extract<15:8>(v7601)
  t621 = extract<63:56>(v7689)
  t622 = extract<55:48>(v7689)
  t623 = extract<47:40>(v7689)
  t624 = extract<39:32>(v7689)
  t625 = extract<31:24>(v7689)
  t626 = extract<23:16>(v7689)
  t627 = extract<15:8>(v7689)
  t628 = extract<63:56>(v7767)
  t629 = extract<55:48>(v7767)
  t630 = extract<47:40>(v7767)
  t631 = extract<39:32>(v7767)
  t632 = extract<31:24>(v7767)
  t633 = extract<23:16>(v7767)
  t634 = extract<15:8>(v7767)
  t635 = ((v7827 == 0) ? 0x1 : 0x0)
  t636 = zext<?>(v7958)
  t637 = (v7959 & v7796)
  t638 = extract<63:56>(v8268)
  t639 = extract<55:48>(v8268)
  t640 = extract<47:40>(v8268)
  t641 = extract<39:32>(v8268)
  t642 = extract<31:24>(v8268)
  t643 = extract<23:16>(v8268)
  t644 = extract<15:8>(v8268)
  t645 = extract<63:56>(v8501)
  t646 = extract<55:48>(v8501)
  t647 = extract<47:40>(v8501)
  t648 = extract<39:32>(v8501)
  t649 = extract<31:24>(v8501)
  t650 = extract<23:16>(v8501)
  t651 = extract<15:8>(v8501)
  t652 = extract<63:56>(v8505)
  t653 = extract<55:48>(v8505)
  t654 = extract<47:40>(v8505)
  t655 = extract<39:32>(v8505)
  t656 = extract<31:24>(v8505)
  t657 = extract<23:16>(v8505)
  t658 = extract<15:8>(v8505)
  t659 = extract<63:56>(v8521)
  t660 = extract<55:48>(v8521)
  t661 = extract<47:40>(v8521)
  t662 = extract<39:32>(v8521)
  t663 = extract<31:24>(v8521)
  t664 = extract<23:16>(v8521)
  t665 = extract<15:8>(v8521)
  t666 = extract<63:56>(v8513)
  t667 = extract<55:48>(v8513)
  t668 = extract<47:40>(v8513)
  t669 = extract<39:32>(v8513)
  t670 = extract<31:24>(v8513)
  t671 = extract<23:16>(v8513)
  t672 = extract<15:8>(v8513)
  t673 = extract<7:0>(v8758)
  t674 = (0x2 * extract<7:0>(v8758))
  t675 = (0x3 * extract<7:0>(v8758))
  t676 = (0x4 * extract<7:0>(v8758))
  t677 = (0x5 * extract<7:0>(v8758))
  t678 = (0x6 * extract<7:0>(v8758))
  t679 = (0x7 * extract<7:0>(v8758))
  t680 = (0x8 * extract<7:0>(v8758))
  t681 = (0x9 * extract<7:0>(v8758))
  t682 = (0xa * extract<7:0>(v8758))
  t683 = (0xb * extract<7:0>(v8758))
  t684 = (0xc * extract<7:0>(v8758))
  t685 = (0xd * extract<7:0>(v8758))
  t686 = (0xe * extract<7:0>(v8758))
  t687 = (0xf * extract<7:0>(v8758))
  t688 = (0x10 * extract<7:0>(v8758))
  t689 = (0x11 * extract<7:0>(v8758))
  t690 = (0x12 * extract<7:0>(v8758))
  t691 = (0x13 * extract<7:0>(v8758))
  t692 = (0x14 * extract<7:0>(v8758))
  t693 = (0x15 * extract<7:0>(v8758))
  t694 = (0x16 * extract<7:0>(v8758))
  t695 = (0x17 * extract<7:0>(v8758))
  t696 = (0x18 * extract<7:0>(v8758))
  t697 = (0x19 * extract<7:0>(v8758))
  t698 = (0x1a * extract<7:0>(v8758))
  t699 = (0x1b * extract<7:0>(v8758))
  t700 = (0x1c * extract<7:0>(v8758))
  t701 = (0x1d * extract<7:0>(v8758))
  t702 = (0x1e * extract<7:0>(v8758))
  t703 = (0x1f * extract<7:0>(v8758))
  t704 = (0x20 * extract<7:0>(v8758))
  t705 = (0x21 * extract<7:0>(v8758))
  t706 = (0x22 * extract<7:0>(v8758))
  t707 = (0x23 * extract<7:0>(v8758))
  t708 = (0x24 * extract<7:0>(v8758))
  t709 = (0x25 * extract<7:0>(v8758))
  t710 = (0x26 * extract<7:0>(v8758))
  t711 = (0x27 * extract<7:0>(v8758))
  t712 = (0x28 * extract<7:0>(v8758))
  t713 = (0x29 * extract<7:0>(v8758))
  t714 = (0x2a * extract<7:0>(v8758))
  t715 = (0x2b * extract<7:0>(v8758))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180e99e00: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x181750a6f: mov rbp, rsp
    rbp = v2770;

    // 0x181750a79: mov r8, qword ptr [r12 + 0xc0]
    r8 = v2398;

    // 0x181750a85: mov r15, qword ptr [r12 + 0x170]
    r15 = v2411;

    // 0x181750a8d: mov r9, qword ptr [r12 + 0x198]
    r9 = v2731;

    // 0x181750ace: mov rdi, rcx
    rdi = v2863;

    // 0x181750adc: mov rax, rcx
    rax = v2878;

    // 0x181750adf: mov r11, rcx
    r11 = v2878;

    // 0x181750af9: imul rcx, rdi
    rcx = v2913;

    // 0x181750b15: imul r13d, dword ptr [r12 + 0xf0]
    r13 = t1;

    // 0x181750b48: add r15, r11
    r15 = v2882;

    // 0x181750b79: imul r15, rbx
    r15 = v2999;

    // 0x181750b82: mov r9, r12
    r9 = v2673;

    // 0x181750b85: mov rax, rdi
    rax = v2989;

    // 0x181750b95: mov rdx, rdi
    rdx = v2989;

    // 0x181750b98: mov r8, rdi
    r8 = v2989;

    // 0x181750bb1: or r14, rax
    r14 = v3083;

    // 0x181750bb6: mov rax, r8
    rax = v3092;

    // 0x181750bb9: mov r11, r8
    r11 = v3092;

    // 0x181750bda: or r14, r8
    r14 = v3189;

    // 0x181750beb: imul r8, rbx
    r8 = v3216;

    // 0x181750bf7: mov r8, r11
    r8 = v3153;

    // 0x181750c10: or r14, rdx
    r14 = v3254;

    // 0x181750c1c: mov rcx, qword ptr [r9]
    rcx = v2710;

    // 0x181750c26: mov rcx, qword ptr [r9 + 8]
    rcx = v2059;

    // 0x181750c2e: mov rcx, qword ptr [r9 + 0x38]
    rcx = v2050;

    // 0x181750c36: mov rcx, qword ptr [r9 + 0x50]
    rcx = v2234;

    // 0x181750c41: mov rcx, qword ptr [r9 + 0x78]
    rcx = v2048;

    // 0x181750c4c: mov rcx, qword ptr [r9 + 0x80]
    rcx = v2049;

    // 0x181750c68: mov rcx, qword ptr [r9 + 0xb8]
    rcx = v2054;

    // 0x181750c76: mov rcx, qword ptr [r9 + 0xc8]
    rcx = v2051;

    // 0x181750c8f: mov rcx, qword ptr [r9 + 0x120]
    rcx = v2058;

    // 0x181750c9d: mov rcx, qword ptr [r9 + 0x138]
    rcx = v2053;

    // 0x181750cab: mov rcx, qword ptr [r9 + 0x178]
    rcx = v2057;

    // 0x181750ce0: or r14, rax
    r14 = v3522;

    // 0x181750cf1: mov rax, qword ptr [rbp - 0x18]
    rax = v2884;

    // 0x181750d09: imul rcx, rbx
    rcx = v3564;

    // 0x181750d22: imul rax, rbx
    rax = v3607;

    // 0x181750d34: lea ebx, [r8 + r13]
    rbx = t1;

    // 0x181750d38: and ebx, esi
    rbx = t2;

    // 0x181750d47: mov ecx, r13d
    rcx = t1;

    // 0x181750d4a: shr ecx, 0xa
    rcx = t3;

    // 0x181750d53: seta r12b
    r12 = t4;

    // 0x181750d57: add ecx, r12d
    rcx = t5;

    // 0x181750d5a: add r15d, ecx
    r15 = t5;

    // 0x181750d5d: mov eax, r15d
    rax = t5;

    // 0x181750d60: shl r15d, 0xa
    r15 = t6;

    // 0x181750d64: or r15d, ebx
    r15 = t7;

    // 0x181750d67: and eax, esi
    rax = t8;

    // 0x181750d75: mov edx, r13d
    rdx = t1;

    // 0x181750d78: shr edx, 0x14
    rdx = t9;

    // 0x181750d81: seta dil
    rdi = t10;

    // 0x181750d8d: sete al
    rax = t11;

    // 0x181750d90: mov ecx, eax
    rcx = t12;

    // 0x181750d92: and ecx, r12d
    rcx = t13;

    // 0x181750d95: or ecx, edi
    rcx = t14;

    // 0x181750d97: add ecx, edx
    rcx = t15;

    // 0x181750d99: add ebx, ecx
    rbx = t15;

    // 0x181750d9b: and esi, ebx
    rsi = t16;

    // 0x181750d9d: shl ebx, 0x14
    rbx = t17;

    // 0x181750da0: and r15d, 0xfffff
    r15 = t18;

    // 0x181750da7: or r15d, ebx
    r15 = t19;

    // 0x181750dae: shr r13d, 0x1e
    r13 = t20;

    // 0x181750db2: add r13b, r8b
    r13 = t21;

    // 0x181750db9: mov rdx, qword ptr [rbp - 0x80]
    rdx = v3196;

    // 0x181750dbd: mov rsi, qword ptr [rbp - 0x78]
    rsi = v3224;

    // 0x181750dc7: mov rdx, qword ptr [rbp - 0x70]
    rdx = v3615;

    // 0x181750dd2: seta dl
    rdx = t22;

    // 0x181750dd5: and al, r12b
    rax = t23;

    // 0x181750dd8: or dil, al
    rdi = t24;

    // 0x181750de1: sete al
    rax = t25;

    // 0x181750de4: and al, dil
    rax = t26;

    // 0x181750de7: or al, dl
    rax = t27;

    // 0x181750de9: add al, r13b
    rax = t28;

    // 0x181750dec: movzx eax, al
    rax = t29;

    // 0x181750def: shl eax, 0x1e
    rax = t30;

    // 0x181750df2: and r15d, 0x3fffffff
    r15 = t31;

    // 0x181750df9: or r15d, eax
    r15 = t32;

    // 0x181750e14: mov r11, qword ptr [rbp - 0x20]
    r11 = v2807;

    // 0x181750e38: mov r15, qword ptr [rbp - 0x38]
    r15 = v2863;

    // 0x181750e3c: imul rdx, r15
    rdx = v4031;

    // 0x181750e40: mov r14, qword ptr [rbp - 0x18]
    r14 = v2884;

    // 0x181750e44: mov rcx, r14
    rcx = v4045;

    // 0x181750e5a: mov r12, qword ptr [rbp - 8]
    r12 = v2792;

    // 0x181750e64: imul rsi, qword ptr [rbp - 0x10]
    rsi = v4067;

    // 0x181750e76: mov rax, qword ptr [rcx + rax]
    rax = t33;

    // 0x181750e84: mov rsi, rax
    rsi = v4107;

    // 0x181750e87: mov rdi, rax
    rdi = v4107;

    // 0x181750e8a: xor rsi, rdx
    rsi = t34;

    // 0x181750e8d: imul rsi, rdx
    rsi = t35;

    // 0x181750e91: mov rcx, rsi
    rcx = v4122;

    // 0x181750e94: shr rcx, 0x3c
    rcx = t36;

    // 0x181750e98: mov rax, rsi
    rax = v4122;

    // 0x181750e9b: shr rax, 0x20
    rax = t37;

    // 0x181750e9f: shr rax, cl
    rax = t38;

    // 0x181750ea2: xor rax, rsi
    rax = t39;

    // 0x181750ea5: imul rax, rdx
    rax = t40;

    // 0x181750eb3: mov rsi, rdi
    rsi = v4113;

    // 0x181750eb6: mov r8, rdi
    r8 = v4113;

    // 0x181750eb9: xor rsi, rdx
    rsi = t41;

    // 0x181750ebc: imul rsi, rdx
    rsi = t42;

    // 0x181750ec0: mov rcx, rsi
    rcx = v4175;

    // 0x181750ec3: shr rcx, 0x3c
    rcx = t43;

    // 0x181750ec7: mov r9, rsi
    r9 = v4175;

    // 0x181750eca: shr r9, 0x20
    r9 = t44;

    // 0x181750ece: shr r9, cl
    r9 = t45;

    // 0x181750ed1: xor r9, rsi
    r9 = t46;

    // 0x181750ed4: imul r9, rdx
    r9 = t47;

    // 0x181750ed8: xor rax, r9
    rax = t48;

    // 0x181750ee5: xor rcx, rax
    rcx = t49;

    // 0x181750ee8: mov rdi, rcx
    rdi = v4224;

    // 0x181750ef9: mov rdx, r8
    rdx = v4166;

    // 0x181750efc: xor rdx, rax
    rdx = t50;

    // 0x181750eff: imul rdx, rax
    rdx = t51;

    // 0x181750f03: mov rcx, rdx
    rcx = v4255;

    // 0x181750f06: shr rcx, 0x3c
    rcx = t52;

    // 0x181750f0a: mov rsi, rdx
    rsi = v4255;

    // 0x181750f0d: shr rsi, 0x20
    rsi = t53;

    // 0x181750f11: shr rsi, cl
    rsi = t54;

    // 0x181750f14: xor rsi, rdx
    rsi = t55;

    // 0x181750f17: imul rsi, rax
    rsi = t56;

    // 0x181750f1b: xor rsi, r9
    rsi = t57;

    // 0x181750f28: xor rcx, rsi
    rcx = t58;

    // 0x181750f59: mov r11, r12
    r11 = v4075;

    // 0x181750f5e: or rcx, rdi
    rcx = t59;

    // 0x181750f61: sete sil
    rsi = t60;

    // 0x181750f6f: mov r12, r8
    r12 = v4166;

    // 0x181750f79: xor r8, rdi
    r8 = t61;

    // 0x181750f7c: imul r8, rdi
    r8 = t62;

    // 0x181750f80: mov rcx, r8
    rcx = v4399;

    // 0x181750f83: shr rcx, 0x3c
    rcx = t63;

    // 0x181750f87: mov r10, r8
    r10 = v4399;

    // 0x181750f8a: shr r10, 0x20
    r10 = t64;

    // 0x181750f8e: shr r10, cl
    r10 = t65;

    // 0x181750f91: xor r10, r8
    r10 = t66;

    // 0x181750f94: imul r10, rdi
    r10 = t67;

    // 0x181750f98: xor r10, r9
    r10 = t68;

    // 0x181750fa5: xor rcx, r10
    rcx = t69;

    // 0x181750fb4: sete cl
    rcx = t70;

    // 0x181750fb7: and ecx, esi
    rcx = t71;

    // 0x181750fbc: imul rdx, rcx
    rdx = t72;

    // 0x181750fc0: mov r14, rcx
    r14 = v4471;

    // 0x181750fc3: sub rax, rdx
    rax = t73;

    // 0x181750fc6: imul rax, qword ptr [rbp - 0x28]
    rax = v4492;

    // 0x181750fce: add rbx, rdx
    rbx = t74;

    // 0x181750fd1: add rbx, rax
    rbx = t75;

    // 0x181750fe5: mov rsi, qword ptr [rbp - 0x48]
    rsi = v3501;

    // 0x181750fe9: mov rdi, rsi
    rdi = v4541;

    // 0x181750fec: xor rdi, rdx
    rdi = v4539;

    // 0x181750ff3: mov rcx, rdi
    rcx = v4552;

    // 0x181750ffa: mov rax, rdi
    rax = v4552;

    // 0x18175100e: mov r10, rsi
    r10 = v4541;

    // 0x181751011: mov rbx, rsi
    rbx = v4541;

    // 0x181751014: xor r10, r8
    r10 = v4581;

    // 0x18175101b: mov rcx, r10
    rcx = v4594;

    // 0x181751022: mov rsi, r10
    rsi = v4594;

    // 0x181751054: mov rdi, rbx
    rdi = v4585;

    // 0x181751057: xor rdi, rax
    rdi = v4662;

    // 0x18175105e: mov rcx, rdi
    rcx = v4673;

    // 0x181751065: mov r8, rdi
    r8 = v4673;

    // 0x181751090: mov r8, rbx
    r8 = v4585;

    // 0x181751093: xor r8, rax
    r8 = v4729;

    // 0x18175109a: mov rcx, r8
    rcx = v4740;

    // 0x1817510a1: mov r10, r8
    r10 = v4740;

    // 0x1817510d4: mov r8, rbx
    r8 = v4585;

    // 0x1817510d7: xor r8, rdi
    r8 = v4812;

    // 0x1817510de: mov rcx, r8
    rcx = v4823;

    // 0x1817510e5: mov r10, r8
    r10 = v4823;

    // 0x18175110c: mov r10, rsi
    r10 = v4887;

    // 0x181751119: mov rdx, qword ptr [rbp - 0x40]
    rdx = v3421;

    // 0x18175111d: mov r8, rdx
    r8 = v4893;

    // 0x181751120: xor r8, rdi
    r8 = t76;

    // 0x181751123: imul r8, rdi
    r8 = t77;

    // 0x181751127: mov rcx, r8
    rcx = v4904;

    // 0x18175112a: shr rcx, 0x3c
    rcx = t78;

    // 0x18175112e: mov rsi, r8
    rsi = v4904;

    // 0x181751131: shr rsi, 0x20
    rsi = t79;

    // 0x181751135: shr rsi, cl
    rsi = t80;

    // 0x18175113b: mov r13, r10
    r13 = v4933;

    // 0x181751142: xor rsi, r8
    rsi = t81;

    // 0x181751145: imul rsi, rdi
    rsi = t82;

    // 0x181751153: mov r8, rdx
    r8 = v4893;

    // 0x181751156: xor r8, rdi
    r8 = t83;

    // 0x181751159: imul r8, rdi
    r8 = t84;

    // 0x18175115d: mov rcx, r8
    rcx = v4975;

    // 0x181751160: shr rcx, 0x3c
    rcx = t85;

    // 0x181751164: mov rax, r8
    rax = v4975;

    // 0x181751167: shr rax, 0x20
    rax = t86;

    // 0x18175116b: shr rax, cl
    rax = t87;

    // 0x18175116e: xor rax, r8
    rax = t88;

    // 0x181751171: imul rax, rdi
    rax = t89;

    // 0x181751175: xor rsi, rax
    rsi = t90;

    // 0x181751182: mov r8, rdx
    r8 = v4893;

    // 0x181751185: xor r8, rdi
    r8 = t91;

    // 0x181751188: imul r8, rdi
    r8 = t92;

    // 0x18175118c: mov rcx, r8
    rcx = v5033;

    // 0x18175118f: shr rcx, 0x3c
    rcx = t93;

    // 0x181751193: mov r10, r8
    r10 = v5033;

    // 0x181751196: shr r10, 0x20
    r10 = t94;

    // 0x18175119a: shr r10, cl
    r10 = t95;

    // 0x1817511a7: xor rcx, rsi
    rcx = t96;

    // 0x1817511aa: mov rbx, rcx
    rbx = v5064;

    // 0x1817511b4: xor r10, r8
    r10 = t97;

    // 0x1817511b7: imul r10, rdi
    r10 = t98;

    // 0x1817511bf: xor r10, rax
    r10 = t99;

    // 0x1817511ce: xor rsi, r10
    rsi = t100;

    // 0x1817511d1: sete cl
    rcx = t101;

    // 0x1817511e4: xor rdx, rdi
    rdx = t102;

    // 0x1817511e7: imul rdx, rdi
    rdx = t103;

    // 0x1817511eb: mov rcx, rdx
    rcx = v5140;

    // 0x1817511ee: shr rcx, 0x3c
    rcx = t104;

    // 0x1817511f2: mov r8, rdx
    r8 = v5140;

    // 0x1817511f5: shr r8, 0x20
    r8 = t105;

    // 0x1817511f9: shr r8, cl
    r8 = t106;

    // 0x1817511fc: xor r8, rdx
    r8 = t107;

    // 0x1817511ff: imul r8, rdi
    r8 = t108;

    // 0x181751203: xor r8, rax
    r8 = t109;

    // 0x181751210: xor rax, r8
    rax = t110;

    // 0x18175121a: or rsi, rbx
    rsi = t111;

    // 0x18175121d: or rsi, rax
    rsi = t112;

    // 0x181751225: setne al
    rax = t113;

    // 0x181751228: and eax, r15d
    rax = t114;

    // 0x18175122b: mov r8, rax
    r8 = v5226;

    // 0x181751232: and r14d, r15d
    r14 = t115;

    // 0x181751243: mov rsi, r12
    rsi = v4379;

    // 0x181751246: xor rsi, rax
    rsi = t116;

    // 0x181751249: imul rsi, rax
    rsi = t117;

    // 0x18175124d: mov rcx, rsi
    rcx = v5276;

    // 0x181751250: shr rcx, 0x3c
    rcx = t118;

    // 0x181751254: mov rdi, rsi
    rdi = v5276;

    // 0x181751257: shr rdi, 0x20
    rdi = t119;

    // 0x18175125b: shr rdi, cl
    rdi = t120;

    // 0x18175125e: xor rdi, rsi
    rdi = t121;

    // 0x181751261: imul rdi, rax
    rdi = t122;

    // 0x181751265: xor rdi, r9
    rdi = t123;

    // 0x181751268: mov rcx, rdi
    rcx = v5316;

    // 0x18175127c: sub rax, r11
    rax = v5336;

    // 0x181751285: imul rax, r8
    rax = t124;

    // 0x181751289: add rax, r11
    rax = v5354;

    // 0x18175128c: sub rcx, rax
    rcx = t125;

    // 0x181751299: add r10, rcx
    r10 = t126;

    // 0x1817512a6: mov r8, qword ptr [rbp - 0x98]
    r8 = v2805;

    // 0x1817512ad: mov rdi, r8
    rdi = v5386;

    // 0x1817512b0: xor rdi, rsi
    rdi = v5384;

    // 0x1817512b7: mov rcx, rdi
    rcx = v5397;

    // 0x1817512be: mov rdx, rdi
    rdx = v5397;

    // 0x1817512c8: imul r10, r14
    r10 = t127;

    // 0x1817512cc: add r10, rax
    r10 = t128;

    // 0x1817512e0: mov rdi, r8
    rdi = v5386;

    // 0x1817512e3: xor rdi, rsi
    rdi = v5449;

    // 0x1817512ea: mov rcx, rdi
    rcx = v5460;

    // 0x1817512f1: mov rax, rdi
    rax = v5460;

    // 0x1817512f8: shr rax, cl
    rax = v5475;

    // 0x18175130f: mov rdi, r8
    rdi = v5386;

    // 0x181751312: xor rdi, rsi
    rdi = v5507;

    // 0x181751319: mov rcx, rdi
    rcx = v5518;

    // 0x181751320: mov r9, rdi
    r9 = v5518;

    // 0x181751337: mov rdx, rcx
    rdx = v5549;

    // 0x18175135c: mov rsi, qword ptr [rbp - 0x10]
    rsi = v3038;

    // 0x181751362: mov r14, qword ptr [rbp - 0x20]
    r14 = v2807;

    // 0x181751377: sub r9, r10
    r9 = t129;

    // 0x18175137a: imul r9, rcx
    r9 = v5633;

    // 0x18175137e: mov rcx, rdx
    rcx = v5556;

    // 0x181751394: mov rdi, r8
    rdi = v5386;

    // 0x181751397: xor rdi, rsi
    rdi = v5663;

    // 0x18175139e: mov rcx, rdi
    rcx = v5674;

    // 0x1817513a5: mov rbx, rdi
    rbx = v5674;

    // 0x1817513d4: mov rdi, rsi
    rdi = v5736;

    // 0x1817513e5: mov rsi, r8
    rsi = v5386;

    // 0x1817513e8: xor rsi, rdx
    rsi = v5756;

    // 0x1817513ef: mov rcx, rsi
    rcx = v5767;

    // 0x1817513f6: mov rbx, rsi
    rbx = v5767;

    // 0x18175140a: sub rbx, r10
    rbx = t130;

    // 0x18175140d: sub rbx, r9
    rbx = t131;

    // 0x18175141a: add r8, rbx
    r8 = t132;

    // 0x18175142b: mov rdi, r14
    rdi = v5611;

    // 0x18175143f: mov rbx, qword ptr [rbp - 0x30]
    rbx = v3473;

    // 0x181751443: mov rsi, rbx
    rsi = v5860;

    // 0x181751446: xor rsi, rax
    rsi = t133;

    // 0x181751449: imul rsi, rax
    rsi = t134;

    // 0x18175144d: mov rcx, rsi
    rcx = v5871;

    // 0x181751450: shr rcx, 0x3c
    rcx = t135;

    // 0x181751454: mov rdx, rsi
    rdx = v5871;

    // 0x181751457: shr rdx, 0x20
    rdx = t136;

    // 0x18175145b: shr rdx, cl
    rdx = t137;

    // 0x18175145e: xor rdx, rsi
    rdx = t138;

    // 0x181751461: imul rdx, rax
    rdx = t139;

    // 0x18175146f: mov r15, rbx
    r15 = v5860;

    // 0x181751472: xor r15, rax
    r15 = t140;

    // 0x181751475: imul r15, rax
    r15 = t141;

    // 0x181751479: mov rcx, r15
    rcx = v5922;

    // 0x18175147c: shr rcx, 0x3c
    rcx = t142;

    // 0x181751480: mov rsi, r15
    rsi = v5922;

    // 0x181751483: shr rsi, 0x20
    rsi = t143;

    // 0x181751487: shr rsi, cl
    rsi = t144;

    // 0x18175148a: xor rsi, r15
    rsi = t145;

    // 0x18175148d: imul rsi, rax
    rsi = t146;

    // 0x181751491: xor rdx, rsi
    rdx = t147;

    // 0x18175149e: mov r15, rbx
    r15 = v5860;

    // 0x1817514a1: xor r15, rax
    r15 = t148;

    // 0x1817514a4: imul r15, rax
    r15 = t149;

    // 0x1817514a8: mov rcx, r15
    rcx = v5980;

    // 0x1817514ab: shr rcx, 0x3c
    rcx = t150;

    // 0x1817514af: mov r12, r15
    r12 = v5980;

    // 0x1817514b2: shr r12, 0x20
    r12 = t151;

    // 0x1817514b6: shr r12, cl
    r12 = t152;

    // 0x1817514c3: xor rcx, rdx
    rcx = t153;

    // 0x1817514c6: xor r12, r15
    r12 = t154;

    // 0x1817514c9: imul r12, rax
    r12 = t155;

    // 0x1817514cd: xor r12, rsi
    r12 = t156;

    // 0x1817514da: xor r15, r12
    r15 = t157;

    // 0x1817514e3: lea rdx, [r9 + r8]
    rdx = v5641;

    // 0x1817514e7: add rdx, r10
    rdx = t158;

    // 0x1817514f4: sub rdi, rdx
    rdi = t159;

    // 0x181751503: or r15, rcx
    r15 = t160;

    // 0x181751506: sete r15b
    r15 = t161;

    // 0x181751514: mov rax, rbx
    rax = v5860;

    // 0x181751517: xor rax, r12
    rax = t162;

    // 0x18175151a: imul rax, r12
    rax = t163;

    // 0x18175151e: mov rcx, rax
    rcx = v6111;

    // 0x181751521: shr rcx, 0x3c
    rcx = t164;

    // 0x181751525: mov r13, rax
    r13 = v6111;

    // 0x181751528: shr r13, 0x20
    r13 = t165;

    // 0x18175152c: shr r13, cl
    r13 = t166;

    // 0x18175152f: xor r13, rax
    r13 = t167;

    // 0x181751532: imul r13, r12
    r13 = t168;

    // 0x181751536: and r15b, r14b
    r15 = t169;

    // 0x181751539: xor r13, rsi
    r13 = t170;

    // 0x18175154e: sete cl
    rcx = t171;

    // 0x181751557: mov r14, rcx
    r14 = v6181;

    // 0x181751564: xor rbx, rax
    rbx = t172;

    // 0x181751567: imul rbx, rax
    rbx = t173;

    // 0x18175156b: mov rcx, rbx
    rcx = v6199;

    // 0x18175156e: shr rcx, 0x3c
    rcx = t174;

    // 0x181751572: mov r15, rbx
    r15 = v6199;

    // 0x181751575: shr r15, 0x20
    r15 = t175;

    // 0x181751579: shr r15, cl
    r15 = t176;

    // 0x18175157c: xor r15, rbx
    r15 = t177;

    // 0x18175157f: imul r15, rax
    r15 = t178;

    // 0x181751583: xor r15, rsi
    r15 = t179;

    // 0x18175158d: mov rax, r15
    rax = v6239;

    // 0x181751590: sub rax, r10
    rax = t180;

    // 0x181751593: sub rax, r9
    rax = t181;

    // 0x181751596: sub rax, r8
    rax = v6267;

    // 0x181751599: sub rax, rdi
    rax = v6275;

    // 0x1817515a6: add rcx, rax
    rcx = t182;

    // 0x1817515a9: add rdx, qword ptr [rbp - 0xa8]
    rdx = t183;

    // 0x1817515b0: add rdx, rdi
    rdx = v6301;

    // 0x1817515bd: add rax, rdx
    rax = t184;

    // 0x1817515c4: add rax, rcx
    rax = v6319;

    // 0x1817515d5: mov rsi, qword ptr [rbp - 0x20]
    rsi = v2807;

    // 0x1817515e3: mov rdx, qword ptr [rbp - 0x58]
    rdx = v3330;

    // 0x1817515e7: sub rdx, rax
    rdx = t185;

    // 0x1817515f4: add rcx, rdx
    rcx = t186;

    // 0x1817515ff: mov rsi, r14
    rsi = v6188;

    // 0x181751609: mov r9, qword ptr [rbp - 0x10]
    r9 = v6074;

    // 0x18175160d: or rsi, r9
    rsi = v6413;

    // 0x181751610: mov r10, rsi
    r10 = v6415;

    // 0x18175162f: mov r8, qword ptr [rbp - 0xd8]
    r8 = v4520;

    // 0x181751636: mov esi, dword ptr [rsi + r8]
    rsi = t32;

    // 0x18175163a: setne bl
    rbx = t187;

    // 0x18175163d: or bl, dil
    rbx = t187;

    // 0x181751640: and bl, dl
    rbx = t188;

    // 0x181751645: or rdx, r10
    rdx = v6422;

    // 0x18175164c: mov rdi, rdx
    rdi = v6482;

    // 0x181751666: imul r15, rsi
    r15 = t189;

    // 0x181751674: mov rax, qword ptr [rbp - 0x60]
    rax = v3343;

    // 0x181751678: imul rcx, rax
    rcx = t190;

    // 0x18175167c: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v4166;

    // 0x181751683: sub rax, rsi
    rax = t191;

    // 0x181751686: mov rdx, qword ptr [rbp - 8]
    rdx = v4933;

    // 0x18175168e: add rsi, rdx
    rsi = v6512;

    // 0x181751691: sub r15, rsi
    r15 = t192;

    // 0x181751694: imul r15, qword ptr [rbp - 0x28]
    r15 = t193;

    // 0x181751699: add rdx, r15
    rdx = v6544;

    // 0x18175169c: sub rax, rdx
    rax = t194;

    // 0x18175169f: sub rcx, rsi
    rcx = t195;

    // 0x1817516a2: sub rcx, r15
    rcx = t196;

    // 0x1817516a5: add r15, rsi
    r15 = t197;

    // 0x1817516a8: imul rcx, qword ptr [rbp - 0x18]
    rcx = t198;

    // 0x1817516ad: sub rax, rcx
    rax = t199;

    // 0x1817516b0: add r15, rcx
    r15 = t200;

    // 0x1817516b3: mov r13, qword ptr [rbp - 0x38]
    r13 = v5736;

    // 0x1817516b7: or r13, qword ptr [rbp - 0x40]
    r13 = v5613;

    // 0x1817516bb: mov rcx, r13
    rcx = v6610;

    // 0x1817516be: or rcx, r9
    rcx = v6617;

    // 0x1817516c5: mov rdx, r14
    rdx = v6188;

    // 0x1817516c8: or rdx, rcx
    rdx = v6619;

    // 0x1817516cf: imul rax, rdx
    rax = v6592;

    // 0x1817516d3: add r15, rax
    r15 = t201;

    // 0x1817516d6: mov rsi, qword ptr [rbp - 0x48]
    rsi = v3501;

    // 0x1817516f9: add rdi, r11
    rdi = v6490;

    // 0x181751716: mov rax, rdx
    rax = v6771;

    // 0x18175171d: or r10, rax
    r10 = v6781;

    // 0x181751738: setbe bl
    rbx = t187;

    // 0x181751761: mov r10, rdi
    r10 = v6884;

    // 0x181751768: or r12, r10
    r12 = v6903;

    // 0x181751798: btr r12, 0x3f
    r12 = v6910;

    // 0x18175179d: or r12, rax
    r12 = v7003;

    // 0x1817517a0: mov r8, qword ptr [rbp - 8]
    r8 = v4933;

    // 0x1817517a4: mov r10, qword ptr [rbp - 0x28]
    r10 = v5226;

    // 0x1817517a8: or r8, r10
    r8 = v7022;

    // 0x1817517af: or r8, qword ptr [rbp - 0x18]
    r8 = t202;

    // 0x1817517b3: mov rcx, qword ptr [rbp - 0x88]
    rcx = v3369;

    // 0x1817517ba: sub rcx, r12
    rcx = v7049;

    // 0x1817517bd: mov rax, rcx
    rax = v7051;

    // 0x1817517c0: mov rbx, rcx
    rbx = v7051;

    // 0x1817517c3: imul rax, r8
    rax = t203;

    // 0x1817517c7: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v3460;

    // 0x1817517ce: sub rcx, r12
    rcx = v7067;

    // 0x1817517d1: lea rdx, [rax + r12]
    rdx = v7063;

    // 0x1817517d5: sub rcx, rax
    rcx = t204;

    // 0x1817517d8: mov rsi, rbx
    rsi = v7061;

    // 0x1817517db: sub rsi, rax
    rsi = t205;

    // 0x1817517de: imul rcx, r13
    rcx = v7079;

    // 0x1817517e2: add rdx, rcx
    rdx = t206;

    // 0x1817517e5: sub rsi, rcx
    rsi = t207;

    // 0x1817517ed: add rsi, rdx
    rsi = v7101;

    // 0x181751801: mov rax, qword ptr [rbp - 0x20]
    rax = v2807;

    // 0x181751810: mov rax, qword ptr [rbp - 0x48]
    rax = v3501;

    // 0x181751821: mov rdx, qword ptr [rbp - 0x110]
    rdx = v3382;

    // 0x181751828: imul rcx, rdx
    rcx = t208;

    // 0x18175182c: sub rdx, rax
    rdx = v7179;

    // 0x18175182f: imul r8, rdx
    r8 = t209;

    // 0x181751833: sub r11, rax
    r11 = v6490;

    // 0x181751836: add rax, r8
    rax = v7193;

    // 0x181751839: sub r11, r8
    r11 = t210;

    // 0x18175183c: imul r11, r13
    r11 = v7213;

    // 0x181751840: add r8, r11
    r8 = t211;

    // 0x181751843: sub rdx, r8
    rdx = t212;

    // 0x181751846: sub rcx, rax
    rcx = t213;

    // 0x181751849: add rax, r11
    rax = t214;

    // 0x18175184c: sub rcx, r11
    rcx = t215;

    // 0x18175184f: mov r9, qword ptr [rbp - 0x10]
    r9 = v6074;

    // 0x181751857: add rax, rdx
    rax = v7249;

    // 0x18175185a: sub rcx, rdx
    rcx = v7257;

    // 0x18175185d: mov r12, qword ptr [rbp - 0xc8]
    r12 = v6188;

    // 0x181751868: add rcx, rax
    rcx = v7271;

    // 0x18175186b: mov rdi, qword ptr [rbp - 0x118]
    rdi = v3395;

    // 0x181751872: mov rdx, rdi
    rdx = v7301;

    // 0x181751875: mov al, byte ptr [rbp - 0x78]
    rax = t216;

    // 0x181751896: sub rsi, rdi
    rsi = v7311;

    // 0x181751899: mov rbx, r10
    rbx = v7022;

    // 0x1817518a0: sub rax, rdi
    rax = v7317;

    // 0x1817518a3: sub rax, rsi
    rax = v7335;

    // 0x1817518a6: mov r11, qword ptr [rbp - 0x18]
    r11 = v5247;

    // 0x1817518ae: add rax, rsi
    rax = v7331;

    // 0x1817518b1: add rdi, rax
    rdi = v7357;

    // 0x1817518b7: mov r10, qword ptr [rbp - 0x58]
    r10 = v6639;

    // 0x1817518bf: add rax, rdi
    rax = v7365;

    // 0x1817518c2: mov rdx, rbx
    rdx = v7329;

    // 0x1817518c5: mov rdi, qword ptr [rbp - 0x120]
    rdi = v3408;

    // 0x1817518cc: imul rdx, rdi
    rdx = t217;

    // 0x1817518da: imul rsi, rdx
    rsi = t218;

    // 0x1817518e8: imul r8, rdx
    r8 = t219;

    // 0x1817518ec: add rsi, rdi
    rsi = t220;

    // 0x1817518f9: imul rdx, rdi
    rdx = t221;

    // 0x1817518fd: add rdx, r8
    rdx = t222;

    // 0x181751900: imul rdx, r11
    rdx = t223;

    // 0x181751904: add rsi, rdx
    rsi = t224;

    // 0x181751907: sub r8, rdx
    r8 = t225;

    // 0x181751914: imul rdx, rdi
    rdx = t226;

    // 0x181751918: imul r13, r8
    r13 = v7449;

    // 0x18175191c: add rsi, r13
    rsi = t227;

    // 0x18175191f: add rdx, r8
    rdx = t228;

    // 0x181751922: sub rdx, r13
    rdx = t229;

    // 0x181751925: sub r8, r13
    r8 = t230;

    // 0x18175192c: add rsi, rdx
    rsi = v7467;

    // 0x18175192f: sub r8, rdx
    r8 = v7491;

    // 0x181751936: mov r13, r12
    r13 = v7287;

    // 0x181751939: add r8, rsi
    r8 = v7503;

    // 0x18175193c: mov rdx, rbx
    rdx = v7329;

    // 0x18175193f: mov r9, qword ptr [rbp - 0x128]
    r9 = v3434;

    // 0x181751946: imul rdx, r9
    rdx = t231;

    // 0x181751954: imul rsi, rdx
    rsi = t232;

    // 0x181751958: add rsi, r9
    rsi = t233;

    // 0x181751973: imul r9, rdx
    r9 = t234;

    // 0x181751977: add rdi, r9
    rdi = t235;

    // 0x18175197a: imul rdi, r11
    rdi = t236;

    // 0x18175197e: add rsi, rdi
    rsi = t237;

    // 0x181751981: sub r9, rdi
    r9 = t238;

    // 0x181751984: mov r12, r10
    r12 = v7381;

    // 0x181751987: imul r9, r10
    r9 = v7587;

    // 0x18175198b: add r9, rsi
    r9 = t239;

    // 0x181751998: mov r10, qword ptr [rbp - 0x130]
    r10 = v3447;

    // 0x18175199f: imul rdx, r10
    rdx = t240;

    // 0x1817519a3: mov rsi, qword ptr [rbp - 0x48]
    rsi = v3501;

    // 0x1817519a7: sub r10, rsi
    r10 = v7611;

    // 0x1817519aa: sub rdx, rsi
    rdx = v7613;

    // 0x1817519ad: mov rdi, qword ptr [rbp - 8]
    rdi = v7024;

    // 0x1817519b1: imul rdi, r10
    rdi = t241;

    // 0x1817519b5: add rsi, rdi
    rsi = v7637;

    // 0x1817519b8: sub rdx, rdi
    rdx = t242;

    // 0x1817519bb: sub r10, rdi
    r10 = t243;

    // 0x1817519be: imul rdx, r11
    rdx = t244;

    // 0x1817519c2: add rsi, rdx
    rsi = t245;

    // 0x1817519c5: sub r10, rdx
    r10 = t246;

    // 0x1817519c8: imul r10, r12
    r10 = v7677;

    // 0x1817519cc: add r10, rsi
    r10 = t247;

    // 0x1817519cf: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v3460;

    // 0x1817519d6: sub r14, rdi
    r14 = t248;

    // 0x1817519e3: add rsi, r14
    rsi = t249;

    // 0x1817519e6: imul rsi, rbx
    rsi = t250;

    // 0x1817519f4: imul rdx, rdi
    rdx = t251;

    // 0x1817519f8: sub rdx, rsi
    rdx = t252;

    // 0x1817519fb: imul rdx, r11
    rdx = t253;

    // 0x1817519ff: add rdx, rsi
    rdx = t254;

    // 0x181751a02: add rdi, rdx
    rdi = t255;

    // 0x181751a05: neg rdx
    rdx = t256;

    // 0x181751a08: imul rdx, r12
    rdx = v7755;

    // 0x181751a0c: add rdx, rdi
    rdx = t257;

    // 0x181751a11: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v5189;

    // 0x181751a18: or rdi, qword ptr [rbp - 0xf0]
    rdi = t258;

    // 0x181751a1f: sete sil
    rsi = t259;

    // 0x181751a23: mov r14d, dword ptr [rbp - 0x8c]
    r14 = t260;

    // 0x181751a2a: and r14d, esi
    r14 = t261;

    // 0x181751a2d: mov rdi, qword ptr [rbp - 0x100]
    rdi = v4448;

    // 0x181751a34: or rdi, qword ptr [rbp - 0x108]
    rdi = t262;

    // 0x181751a41: or r14d, esi
    r14 = t261;

    // 0x181751a44: or rdi, qword ptr [rbp - 0x70]
    rdi = t263;

    // 0x181751a48: mov r12, qword ptr [rbp - 0x140]
    r12 = v3068;

    // 0x181751a4f: mov rdi, qword ptr [rbp - 0x30]
    rdi = v6331;

    // 0x181751a57: mov rdi, qword ptr [rbp - 0x60]
    rdi = v6717;

    // 0x181751a65: mov rdi, qword ptr [rbp - 0x88]
    rdi = v7121;

    // 0x181751aa1: setne al
    rax = t264;

    // 0x181751aa6: or cl, al
    rcx = t264;

    // 0x181751aa8: movzx eax, cl
    rax = t265;

    // 0x181751aab: and eax, r14d
    rax = t266;

    // 0x181751aae: mov rdi, qword ptr [rbp - 0x68]
    rdi = v6619;

    // 0x181751ab2: or rax, rdi
    rax = t267;

    // 0x181751ab5: mov rsi, qword ptr [rbp - 0x98]
    rsi = v2805;

    // 0x181751ad1: add rcx, qword ptr [rbp - 0x138]
    rcx = v3153;

    // 0x181751ad8: mov rdx, rcx
    rdx = v7998;

    // 0x181751af7: add rax, rcx
    rax = v8010;

    // 0x181751afe: add rax, rdx
    rax = v8006;

    // 0x181751b09: mov rsi, qword ptr [rbp - 0x148]
    rsi = v3486;

    // 0x181751b10: mov rax, rsi
    rax = v8051;

    // 0x181751b34: sub rcx, rsi
    rcx = v8061;

    // 0x181751b3b: sub rdx, rsi
    rdx = v8067;

    // 0x181751b3e: sub rdx, rcx
    rdx = v8083;

    // 0x181751b45: add rdx, rcx
    rdx = v8079;

    // 0x181751b5a: sub rax, rdx
    rax = v8113;

    // 0x181751b64: add rcx, rdx
    rcx = v8135;

    // 0x181751b67: sub rax, rdx
    rax = v8119;

    // 0x181751b6e: add rax, rcx
    rax = v8139;

    // 0x181751b83: add rax, qword ptr [rbp - 0xf8]
    rax = t268;

    // 0x181751b8a: imul rax, r11
    rax = t269;

    // 0x181751b98: sub rcx, rax
    rcx = t270;

    // 0x181751b9b: mov r14, qword ptr [rbp - 0x10]
    r14 = v6074;

    // 0x181751ba3: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v6239;

    // 0x181751baa: sub rdx, rax
    rdx = t271;

    // 0x181751bad: sub rdx, rcx
    rdx = v8210;

    // 0x181751bb0: mov rsi, rdx
    rsi = v8218;

    // 0x181751bbd: add rdx, rsi
    rdx = t272;

    // 0x181751bc0: add rax, qword ptr [rbp - 0xa8]
    rax = t273;

    // 0x181751bc7: add rax, rcx
    rax = v8238;

    // 0x181751bd4: add rcx, rax
    rcx = t274;

    // 0x181751bdb: add rcx, rdx
    rcx = v8256;

    // 0x181751bf0: imul rax, rbx
    rax = t275;

    // 0x181751bfe: imul rbx, rcx
    rbx = t276;

    // 0x181751c0c: lea rdx, [rbx + rcx]
    rdx = t277;

    // 0x181751c10: imul rdx, r11
    rdx = t278;

    // 0x181751c14: sub rbx, rdx
    rbx = t279;

    // 0x181751c21: add rsi, rbx
    rsi = t280;

    // 0x181751c24: imul rsi, qword ptr [rbp - 0x40]
    rsi = v8317;

    // 0x181751c29: sub rbx, rsi
    rbx = t281;

    // 0x181751c2c: mov rdi, qword ptr [rbp - 0x38]
    rdi = v5736;

    // 0x181751c34: sub rbx, rdi
    rbx = v8329;

    // 0x181751c37: mov r9, rdi
    r9 = v8339;

    // 0x181751c3a: add rcx, rbx
    rcx = t282;

    // 0x181751c41: sub rbx, rcx
    rbx = v8343;

    // 0x181751c4e: add rdi, rbx
    rdi = t283;

    // 0x181751c55: add rax, qword ptr [rbp - 0xb0]
    rax = t284;

    // 0x181751c5c: add rax, rdx
    rax = t285;

    // 0x181751c5f: add rax, rsi
    rax = t286;

    // 0x181751c62: add rax, r9
    rax = v8403;

    // 0x181751c65: add rax, rcx
    rax = v8411;

    // 0x181751c68: add rax, rdi
    rax = v8419;

    // 0x181751c75: add rcx, rax
    rcx = t287;

    // 0x181751c78: add rcx, qword ptr [rbp - 0x30]
    rcx = t288;

    // 0x181751c83: pop rbp
    rbp = v2057;

    // 0x1803b6a7a: mov rsp, r12
    rsp = v7829;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v7844;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v6661;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v7868;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v7293;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = v7387;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v7525;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v2051;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v7601;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v7689;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v7767;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v8032;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v8159;

    // 0x1800e6425: mov rdi, rcx
    rdi = v8493;

    // 0x1800e6432: mov r8, rcx
    r8 = v8493;

    // 0x1800e6435: imul r8, rax
    r8 = t289;

    // 0x1800e6439: mov r14, r8
    r14 = v8631;

    // 0x1800e643c: shr r14, 0x20
    r14 = t290;

    // 0x1800e6440: mov rcx, r8
    rcx = v8631;

    // 0x1800e6443: shr rcx, 0x3c
    rcx = t291;

    // 0x1800e6447: shr r14, cl
    r14 = t292;

    // 0x1800e644a: mov rsi, rdx
    rsi = v8495;

    // 0x1800e644d: xor r14, r8
    r14 = t293;

    // 0x1800e6450: imul r14, rax
    r14 = t294;

    // 0x1800e6454: xor r14, rdi
    r14 = t295;

    // 0x1800e6461: imul rax, r14
    rax = t296;

    // 0x1800e646c: neg rax
    rax = t297;

    // 0x1800e646f: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x1800e647d: imul rax, r14
    rax = t298;

    // 0x1800e6488: neg rax
    rax = t299;

    // 0x1800e648b: mov rbx, qword ptr [rdx + rax]
    rbx = 0x0;

    // 0x1800e6499: imul rax, r14
    rax = t300;

    // 0x1800e64a4: neg rax
    rax = t301;

    // 0x1800e64a7: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x1800e64b5: imul rax, r14
    rax = t302;

    // 0x1800e64c3: xor r8, rdi
    r8 = t303;

    // 0x1800e64c6: xor r8, rax
    r8 = t304;

    // 0x1800e64d3: imul rax, r14
    rax = t305;

    // 0x1800e64de: sub r9, rax
    r9 = t306;

    // 0x1800e64e1: call r9
    rsp = 0x7fff001fefa8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t307;
    *(uint8_t*)0x7fff001fee4e = t308;
    *(uint8_t*)0x7fff001fee4d = t309;
    *(uint8_t*)0x7fff001fee4c = t310;
    *(uint8_t*)0x7fff001fee4b = t311;
    *(uint8_t*)0x7fff001fee4a = t312;
    *(uint8_t*)0x7fff001fee49 = t313;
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
    *(uint8_t*)0x7fff001fee7f = t314;
    *(uint8_t*)0x7fff001fee7e = t315;
    *(uint8_t*)0x7fff001fee7d = t316;
    *(uint8_t*)0x7fff001fee7c = t317;
    *(uint8_t*)0x7fff001fee7b = t318;
    *(uint8_t*)0x7fff001fee7a = t319;
    *(uint8_t*)0x7fff001fee79 = t320;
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
    *(uint8_t*)0x7fff001fee27 = t321;
    *(uint8_t*)0x7fff001fee26 = t322;
    *(uint8_t*)0x7fff001fee25 = t323;
    *(uint8_t*)0x7fff001fee24 = t324;
    *(uint8_t*)0x7fff001fee23 = t325;
    *(uint8_t*)0x7fff001fee22 = t326;
    *(uint8_t*)0x7fff001fee21 = t327;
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
    *(uint8_t*)0x7fff001feebf = t328;
    *(uint8_t*)0x7fff001feebe = t329;
    *(uint8_t*)0x7fff001feebd = t330;
    *(uint8_t*)0x7fff001feebc = t331;
    *(uint8_t*)0x7fff001feebb = t332;
    *(uint8_t*)0x7fff001feeba = t333;
    *(uint8_t*)0x7fff001feeb9 = t334;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t335;
    *(uint8_t*)0x7fff001feec6 = t336;
    *(uint8_t*)0x7fff001feec5 = t337;
    *(uint8_t*)0x7fff001feec4 = t338;
    *(uint8_t*)0x7fff001feec3 = t339;
    *(uint8_t*)0x7fff001feec2 = t340;
    *(uint8_t*)0x7fff001feec1 = t341;
    *(uint64_t*)0x7fff001feec0 = v2049;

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
    *(uint8_t*)0x7fff001feee7 = t342;
    *(uint8_t*)0x7fff001feee6 = t343;
    *(uint8_t*)0x7fff001feee5 = t344;
    *(uint8_t*)0x7fff001feee4 = t345;
    *(uint8_t*)0x7fff001feee3 = t346;
    *(uint8_t*)0x7fff001feee2 = t347;
    *(uint8_t*)0x7fff001feee1 = t348;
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
    *(uint8_t*)0x7fff001feeff = t349;
    *(uint8_t*)0x7fff001feefe = t350;
    *(uint8_t*)0x7fff001feefd = t351;
    *(uint8_t*)0x7fff001feefc = t352;
    *(uint8_t*)0x7fff001feefb = t353;
    *(uint8_t*)0x7fff001feefa = t354;
    *(uint8_t*)0x7fff001feef9 = t355;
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
    *(uint8_t*)0x7fff001fef0f = t356;
    *(uint8_t*)0x7fff001fef0e = t357;
    *(uint8_t*)0x7fff001fef0d = t358;
    *(uint8_t*)0x7fff001fef0c = t359;
    *(uint8_t*)0x7fff001fef0b = t360;
    *(uint8_t*)0x7fff001fef0a = t361;
    *(uint8_t*)0x7fff001fef09 = t362;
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
    *(uint8_t*)0x7fff001fef37 = t363;
    *(uint8_t*)0x7fff001fef36 = t364;
    *(uint8_t*)0x7fff001fef35 = t365;
    *(uint8_t*)0x7fff001fef34 = t366;
    *(uint8_t*)0x7fff001fef33 = t367;
    *(uint8_t*)0x7fff001fef32 = t368;
    *(uint8_t*)0x7fff001fef31 = t369;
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
    *(uint8_t*)0x7fff001fef67 = t370;
    *(uint8_t*)0x7fff001fef66 = t371;
    *(uint8_t*)0x7fff001fef65 = t372;
    *(uint8_t*)0x7fff001fef64 = t373;
    *(uint8_t*)0x7fff001fef63 = t374;
    *(uint8_t*)0x7fff001fef62 = t375;
    *(uint8_t*)0x7fff001fef61 = t376;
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
    *(uint8_t*)0x7fff001fef7f = t377;
    *(uint8_t*)0x7fff001fef7e = t378;
    *(uint8_t*)0x7fff001fef7d = t379;
    *(uint8_t*)0x7fff001fef7c = t380;
    *(uint8_t*)0x7fff001fef7b = t381;
    *(uint8_t*)0x7fff001fef7a = t382;
    *(uint8_t*)0x7fff001fef79 = t383;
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
    *(uint8_t*)0x7fff001fefbf = t384;
    *(uint8_t*)0x7fff001fefbe = t385;
    *(uint8_t*)0x7fff001fefbd = t386;
    *(uint8_t*)0x7fff001fefbc = t387;
    *(uint8_t*)0x7fff001fefbb = t388;
    *(uint8_t*)0x7fff001fefba = t389;
    *(uint8_t*)0x7fff001fefb9 = t390;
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

    // 0x1803e13f6: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180e99e11: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180e99e22: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x181750a6e: push rbp
    *(uint8_t*)0x7fff001fee37 = t384;
    *(uint8_t*)0x7fff001fee36 = t385;
    *(uint8_t*)0x7fff001fee35 = t386;
    *(uint8_t*)0x7fff001fee34 = t387;
    *(uint8_t*)0x7fff001fee33 = t388;
    *(uint8_t*)0x7fff001fee32 = t389;
    *(uint8_t*)0x7fff001fee31 = t390;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x181750a81: mov qword ptr [rbp - 8], r8
    *(uint64_t*)0x7fff001fee28 = v2792;

    // 0x181750aae: cmp r9, rax
    *(bytes<0>*)<sym> = 0x44198dffa7c8898f;

    // 0x181750ab6: mov dword ptr [rbp - 0x90], ecx
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint8_t*)0x7fff001feda0 = 0x0;
    *(uint32_t*)0x7fff001feda0 = 0x0;

    // 0x181750ac8: cmp r9, rax
    *(bytes<0>*)<sym> = 0x44198dffa7c88990;

    // 0x181750ad1: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v2863;

    // 0x181750ae5: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v2884;

    // 0x181750b00: mov qword ptr [rbp - 0x20], r9
    *(uint8_t*)0x7fff001fee17 = 0xa7;
    *(uint8_t*)0x7fff001fee16 = 0x22;
    *(uint8_t*)0x7fff001fee15 = 0x76;
    *(uint8_t*)0x7fff001fee14 = 0x20;
    *(uint8_t*)0x7fff001fee13 = 0x5d;
    *(uint8_t*)0x7fff001fee12 = 0xbe;
    *(uint8_t*)0x7fff001fee11 = 0x57;
    *(uint64_t*)0x7fff001fee10 = v2807;

    // 0x181750b15: imul r13d, dword ptr [r12 + 0xf0]
    *(bytes<0>*)<sym> = t391;

    // 0x181750b2f: mov qword ptr [rbp - 0x98], r15
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v2805;

    // 0x181750b55: cmp r9, rax
    *(bytes<0>*)<sym> = 0x205258b7d1aada01;

    // 0x181750b68: cmp r9, rax
    *(bytes<0>*)<sym> = 0x205258b7d1aada02;

    // 0x181750b6e: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v3038;

    // 0x181750ba3: cmp r14d, r12d
    *(bytes<0>*)<sym> = 0x8;

    // 0x181750bc0: cmp edi, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x181750bdd: mov qword ptr [rbp - 0x80], r14
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v3196;

    // 0x181750bef: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x7f;
    *(uint8_t*)0x7fff001fedbc = 0xff;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x1f;
    *(uint8_t*)0x7fff001fedb9 = 0xed;
    *(uint64_t*)0x7fff001fedb8 = v3224;

    // 0x181750bfa: mov qword ptr [rbp - 0x138], r11
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v3153;

    // 0x181750c04: cmp r14d, r12d
    *(bytes<0>*)<sym> = 0x9;

    // 0x181750c13: cmp ecx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x181750c15: mov qword ptr [rbp - 0x140], r9
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x7f;
    *(uint8_t*)0x7fff001fecf4 = 0xff;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x1f;
    *(uint8_t*)0x7fff001fecf1 = 0xee;
    *(uint64_t*)0x7fff001fecf0 = v3068;

    // 0x181750c1f: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x3a;
    *(uint8_t*)0x7fff001fed8e = 0x98;
    *(uint8_t*)0x7fff001fed8d = 0xa3;
    *(uint8_t*)0x7fff001fed8c = 0xa9;
    *(uint8_t*)0x7fff001fed8b = 0x12;
    *(uint8_t*)0x7fff001fed8a = 0xde;
    *(uint8_t*)0x7fff001fed89 = 0xff;
    *(uint64_t*)0x7fff001fed88 = v3317;

    // 0x181750c2a: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t392;
    *(uint8_t*)0x7fff001fedde = t393;
    *(uint8_t*)0x7fff001feddd = t394;
    *(uint8_t*)0x7fff001feddc = t395;
    *(uint8_t*)0x7fff001feddb = t396;
    *(uint8_t*)0x7fff001fedda = t397;
    *(uint8_t*)0x7fff001fedd9 = t398;
    *(uint64_t*)0x7fff001fedd8 = v3330;

    // 0x181750c32: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t399;
    *(uint8_t*)0x7fff001fedd6 = t400;
    *(uint8_t*)0x7fff001fedd5 = t401;
    *(uint8_t*)0x7fff001fedd4 = t402;
    *(uint8_t*)0x7fff001fedd3 = t403;
    *(uint8_t*)0x7fff001fedd2 = t404;
    *(uint8_t*)0x7fff001fedd1 = t405;
    *(uint64_t*)0x7fff001fedd0 = v3343;

    // 0x181750c3a: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x1;
    *(uint8_t*)0x7fff001fed83 = 0x7f;
    *(uint8_t*)0x7fff001fed82 = 0xff;
    *(uint8_t*)0x7fff001fed81 = 0xb6;
    *(uint64_t*)0x7fff001fed80 = v3356;

    // 0x181750c45: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t406;
    *(uint8_t*)0x7fff001fedae = t407;
    *(uint8_t*)0x7fff001fedad = t408;
    *(uint8_t*)0x7fff001fedac = t409;
    *(uint8_t*)0x7fff001fedab = t410;
    *(uint8_t*)0x7fff001fedaa = t411;
    *(uint8_t*)0x7fff001feda9 = t412;
    *(uint64_t*)0x7fff001feda8 = v3369;

    // 0x181750c53: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t413;
    *(uint8_t*)0x7fff001fed26 = t414;
    *(uint8_t*)0x7fff001fed25 = t415;
    *(uint8_t*)0x7fff001fed24 = t416;
    *(uint8_t*)0x7fff001fed23 = t417;
    *(uint8_t*)0x7fff001fed22 = t418;
    *(uint8_t*)0x7fff001fed21 = t419;
    *(uint64_t*)0x7fff001fed20 = v3382;

    // 0x181750c61: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v3395;

    // 0x181750c6f: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = t420;
    *(uint8_t*)0x7fff001fed16 = t421;
    *(uint8_t*)0x7fff001fed15 = t422;
    *(uint8_t*)0x7fff001fed14 = t423;
    *(uint8_t*)0x7fff001fed13 = t424;
    *(uint8_t*)0x7fff001fed12 = t425;
    *(uint8_t*)0x7fff001fed11 = t426;
    *(uint64_t*)0x7fff001fed10 = v3408;

    // 0x181750c7d: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t427;
    *(uint8_t*)0x7fff001fedf6 = t428;
    *(uint8_t*)0x7fff001fedf5 = t429;
    *(uint8_t*)0x7fff001fedf4 = t430;
    *(uint8_t*)0x7fff001fedf3 = t431;
    *(uint8_t*)0x7fff001fedf2 = t432;
    *(uint8_t*)0x7fff001fedf1 = t433;
    *(uint64_t*)0x7fff001fedf0 = v3421;

    // 0x181750c88: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x60;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x4;
    *(uint64_t*)0x7fff001fed08 = v3434;

    // 0x181750c96: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = t434;
    *(uint8_t*)0x7fff001fed06 = t435;
    *(uint8_t*)0x7fff001fed05 = t436;
    *(uint8_t*)0x7fff001fed04 = t437;
    *(uint8_t*)0x7fff001fed03 = t438;
    *(uint8_t*)0x7fff001fed02 = t439;
    *(uint8_t*)0x7fff001fed01 = t440;
    *(uint64_t*)0x7fff001fed00 = v3447;

    // 0x181750ca4: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t441;
    *(uint8_t*)0x7fff001fed96 = t442;
    *(uint8_t*)0x7fff001fed95 = t443;
    *(uint8_t*)0x7fff001fed94 = t444;
    *(uint8_t*)0x7fff001fed93 = t445;
    *(uint8_t*)0x7fff001fed92 = t446;
    *(uint8_t*)0x7fff001fed91 = t447;
    *(uint64_t*)0x7fff001fed90 = v3460;

    // 0x181750cb2: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t448;
    *(uint8_t*)0x7fff001fee06 = t449;
    *(uint8_t*)0x7fff001fee05 = t450;
    *(uint8_t*)0x7fff001fee04 = t451;
    *(uint8_t*)0x7fff001fee03 = t452;
    *(uint8_t*)0x7fff001fee02 = t453;
    *(uint8_t*)0x7fff001fee01 = t454;
    *(uint64_t*)0x7fff001fee00 = v3473;

    // 0x181750cbd: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v3486;

    // 0x181750cd2: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v3501;

    // 0x181750d05: mov qword ptr [rbp - 0x28], rbx
    *(uint64_t*)0x7fff001fee08 = v3060;

    // 0x181750d26: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v3615;

    // 0x181750d38: and ebx, esi
    *(bytes<0>*)<sym> = t455;

    // 0x181750d4a: shr ecx, 0xa
    *(bytes<0>*)<sym> = t456;

    // 0x181750d50: cmp di, bx
    *(bytes<0>*)<sym> = t457;

    // 0x181750d57: add ecx, r12d
    *(bytes<0>*)<sym> = t458;

    // 0x181750d60: shl r15d, 0xa
    *(bytes<0>*)<sym> = t459;

    // 0x181750d64: or r15d, ebx
    *(bytes<0>*)<sym> = t460;

    // 0x181750d67: and eax, esi
    *(bytes<0>*)<sym> = t461;

    // 0x181750d78: shr edx, 0x14
    *(bytes<0>*)<sym> = t462;

    // 0x181750d7d: cmp r9w, ax
    *(bytes<0>*)<sym> = t463;

    // 0x181750d87: test ecx, 0x3ff
    *(bytes<0>*)<sym> = t461;

    // 0x181750d90: mov ecx, eax
    *(bytes<0>*)<sym> = t464;

    // 0x181750d92: and ecx, r12d
    *(bytes<0>*)<sym> = t465;

    // 0x181750d95: or ecx, edi
    *(bytes<0>*)<sym> = t466;

    // 0x181750d97: add ecx, edx
    *(bytes<0>*)<sym> = t467;

    // 0x181750d9b: and esi, ebx
    *(bytes<0>*)<sym> = t468;

    // 0x181750d9d: shl ebx, 0x14
    *(bytes<0>*)<sym> = t469;

    // 0x181750da0: and r15d, 0xfffff
    *(bytes<0>*)<sym> = t470;

    // 0x181750da7: or r15d, ebx
    *(bytes<0>*)<sym> = t471;

    // 0x181750dae: shr r13d, 0x1e
    *(bytes<0>*)<sym> = t472;

    // 0x181750db5: cmp r10w, si
    *(bytes<0>*)<sym> = t473;

    // 0x181750ddb: test ecx, 0x3ff
    *(bytes<0>*)<sym> = t474;

    // 0x181750dec: movzx eax, al
    *(bytes<0>*)<sym> = t475;
    *(bytes<0>*)<sym> = t476;

    // 0x181750def: shl eax, 0x1e
    *(bytes<0>*)<sym> = t477;

    // 0x181750df2: and r15d, 0x3fffffff
    *(bytes<0>*)<sym> = t478;

    // 0x181750df9: or r15d, eax
    *(bytes<0>*)<sym> = t479;

    // 0x181750e06: mov dword ptr [rax + r11], r15d
    *(uint8_t*)0x7fff001fed7b = t480;
    *(uint8_t*)0x7fff001fed7a = t481;
    *(uint8_t*)0x7fff001fed79 = t482;
    *(uint8_t*)0x7fff001fed78 = t483;
    *(uint32_t*)0x7fff001fed78 = v3984;

    // 0x181750eeb: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t484;
    *(uint8_t*)0x7fff001fedc6 = t485;
    *(uint8_t*)0x7fff001fedc5 = t486;
    *(uint8_t*)0x7fff001fedc4 = t487;
    *(uint8_t*)0x7fff001fedc3 = t488;
    *(uint8_t*)0x7fff001fedc2 = t489;
    *(uint8_t*)0x7fff001fedc1 = t490;
    *(uint64_t*)0x7fff001fedc0 = v4224;

    // 0x181750f2b: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t491;
    *(uint8_t*)0x7fff001fed2e = t492;
    *(uint8_t*)0x7fff001fed2d = t493;
    *(uint8_t*)0x7fff001fed2c = t494;
    *(uint8_t*)0x7fff001fed2b = t495;
    *(uint8_t*)0x7fff001fed2a = t496;
    *(uint8_t*)0x7fff001fed29 = t497;
    *(uint64_t*)0x7fff001fed28 = v4304;

    // 0x181750f72: mov qword ptr [rbp - 0xd0], r8
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = v3995;
    *(uint8_t*)0x7fff001fed62 = v3996;
    *(uint8_t*)0x7fff001fed61 = v3997;
    *(uint64_t*)0x7fff001fed60 = v4166;

    // 0x181750fa8: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t498;
    *(uint8_t*)0x7fff001fed36 = t499;
    *(uint8_t*)0x7fff001fed35 = t500;
    *(uint8_t*)0x7fff001fed34 = t501;
    *(uint8_t*)0x7fff001fed33 = t502;
    *(uint8_t*)0x7fff001fed32 = t503;
    *(uint8_t*)0x7fff001fed31 = t504;
    *(uint64_t*)0x7fff001fed30 = v4448;

    // 0x181750fb7: and ecx, esi
    *(bytes<0>*)<sym> = t505;

    // 0x181750fd4: mov qword ptr [rbp - 0xd8], rbx
    *(uint8_t*)0x7fff001fed5f = t506;
    *(uint8_t*)0x7fff001fed5e = t507;
    *(uint8_t*)0x7fff001fed5d = t508;
    *(uint8_t*)0x7fff001fed5c = t509;
    *(uint8_t*)0x7fff001fed5b = t510;
    *(uint8_t*)0x7fff001fed5a = t511;
    *(uint8_t*)0x7fff001fed59 = t512;
    *(uint64_t*)0x7fff001fed58 = v4520;

    // 0x181751105: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x7c222bf7186f2320;

    // 0x18175113e: mov qword ptr [rbp - 8], r10
    *(uint64_t*)0x7fff001fee28 = v4933;

    // 0x1817511ad: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t513;
    *(uint8_t*)0x7fff001fed46 = t514;
    *(uint8_t*)0x7fff001fed45 = t515;
    *(uint8_t*)0x7fff001fed44 = t516;
    *(uint8_t*)0x7fff001fed43 = t517;
    *(uint8_t*)0x7fff001fed42 = t518;
    *(uint8_t*)0x7fff001fed41 = t519;
    *(uint64_t*)0x7fff001fed40 = v5064;

    // 0x1817511d4: mov dword ptr [rbp - 0x8c], ecx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = t520;
    *(uint32_t*)0x7fff001feda4 = t521;

    // 0x181751213: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t522;
    *(uint8_t*)0x7fff001fed4e = t523;
    *(uint8_t*)0x7fff001fed4d = t524;
    *(uint8_t*)0x7fff001fed4c = t525;
    *(uint8_t*)0x7fff001fed4b = t526;
    *(uint8_t*)0x7fff001fed4a = t527;
    *(uint8_t*)0x7fff001fed49 = t528;
    *(uint64_t*)0x7fff001fed48 = v5189;

    // 0x181751228: and eax, r15d
    *(bytes<0>*)<sym> = t529;

    // 0x18175122e: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t530;
    *(uint8_t*)0x7fff001fee0e = t531;
    *(uint8_t*)0x7fff001fee0d = t532;
    *(uint8_t*)0x7fff001fee0c = t533;
    *(uint8_t*)0x7fff001fee0b = t534;
    *(uint8_t*)0x7fff001fee0a = t535;
    *(uint8_t*)0x7fff001fee09 = t536;
    *(uint64_t*)0x7fff001fee08 = v5226;

    // 0x181751232: and r14d, r15d
    *(bytes<0>*)<sym> = t537;

    // 0x181751235: mov qword ptr [rbp - 0x18], r14
    *(uint8_t*)0x7fff001fee1f = t538;
    *(uint8_t*)0x7fff001fee1e = t539;
    *(uint8_t*)0x7fff001fee1d = t540;
    *(uint8_t*)0x7fff001fee1c = t541;
    *(uint8_t*)0x7fff001fee1b = t542;
    *(uint8_t*)0x7fff001fee1a = t543;
    *(uint8_t*)0x7fff001fee19 = t544;
    *(uint64_t*)0x7fff001fee18 = v5247;

    // 0x18175126b: mov qword ptr [rbp - 0xf8], rdi
    *(uint8_t*)0x7fff001fed3f = t545;
    *(uint8_t*)0x7fff001fed3e = t546;
    *(uint8_t*)0x7fff001fed3d = t547;
    *(uint8_t*)0x7fff001fed3c = t548;
    *(uint8_t*)0x7fff001fed3b = t549;
    *(uint8_t*)0x7fff001fed3a = t550;
    *(uint8_t*)0x7fff001fed39 = t551;
    *(uint64_t*)0x7fff001fed38 = v5316;

    // 0x18175133a: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x88;
    *(uint8_t*)0x7fff001fed76 = 0x8f;
    *(uint8_t*)0x7fff001fed75 = 0xaa;
    *(uint8_t*)0x7fff001fed74 = 0x46;
    *(uint8_t*)0x7fff001fed73 = 0x13;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0xf0;
    *(uint64_t*)0x7fff001fed70 = v5549;

    // 0x181751358: mov qword ptr [rbp - 0x50], rdi
    *(uint64_t*)0x7fff001fede0 = v5589;

    // 0x181751369: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5613;

    // 0x1817513d7: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5736;

    // 0x18175142e: cmp r14, rax
    *(bytes<0>*)<sym> = 0xd351888fb60cd6ee;

    // 0x1817514fb: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6074;

    // 0x181751546: cmp r13, rax
    *(bytes<0>*)<sym> = t552;

    // 0x181751586: mov qword ptr [rbp - 0xe0], r15
    *(uint8_t*)0x7fff001fed57 = t553;
    *(uint8_t*)0x7fff001fed56 = t554;
    *(uint8_t*)0x7fff001fed55 = t555;
    *(uint8_t*)0x7fff001fed54 = t556;
    *(uint8_t*)0x7fff001fed53 = t557;
    *(uint8_t*)0x7fff001fed52 = t558;
    *(uint8_t*)0x7fff001fed51 = t559;
    *(uint64_t*)0x7fff001fed50 = v6239;

    // 0x1817515c7: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t560;
    *(uint8_t*)0x7fff001fee06 = t561;
    *(uint8_t*)0x7fff001fee05 = t562;
    *(uint8_t*)0x7fff001fee04 = t563;
    *(uint8_t*)0x7fff001fee03 = t564;
    *(uint8_t*)0x7fff001fee02 = t565;
    *(uint8_t*)0x7fff001fee01 = t566;
    *(uint64_t*)0x7fff001fee00 = v6331;

    // 0x181751602: mov qword ptr [rbp - 0xc8], r14
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v6188;

    // 0x181751613: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6415;

    // 0x1817516c1: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v6619;

    // 0x1817516cb: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v6639;

    // 0x1817516fc: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x1;
    *(uint8_t*)0x7fff001fedd3 = 0x80;
    *(uint8_t*)0x7fff001fedd2 = 0x31;
    *(uint8_t*)0x7fff001fedd1 = 0xfe;
    *(uint64_t*)0x7fff001fedd0 = v6717;

    // 0x181751702: test edx, edx
    *(bytes<0>*)<sym> = 0x1;

    // 0x18175170a: cmp r10d, edx
    *(bytes<0>*)<sym> = 0xffffffff;

    // 0x181751733: cmp edx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x181751771: test eax, 0x1fffff
    *(bytes<0>*)<sym> = 0x1;

    // 0x181751780: test esi, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x181751787: cmp edi, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1817517ab: mov qword ptr [rbp - 8], r8
    *(uint8_t*)0x7fff001fee2f = t567;
    *(uint8_t*)0x7fff001fee2e = t568;
    *(uint8_t*)0x7fff001fee2d = t569;
    *(uint8_t*)0x7fff001fee2c = t570;
    *(uint8_t*)0x7fff001fee2b = t534;
    *(uint8_t*)0x7fff001fee2a = t535;
    *(uint8_t*)0x7fff001fee29 = t536;
    *(uint64_t*)0x7fff001fee28 = v7024;

    // 0x1817517f0: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = t571;
    *(uint8_t*)0x7fff001fedae = t572;
    *(uint8_t*)0x7fff001fedad = t573;
    *(uint8_t*)0x7fff001fedac = t574;
    *(uint8_t*)0x7fff001fedab = t575;
    *(uint8_t*)0x7fff001fedaa = t576;
    *(uint8_t*)0x7fff001feda9 = t577;
    *(uint64_t*)0x7fff001feda8 = v7121;

    // 0x181751a23: mov r14d, dword ptr [rbp - 0x8c]
    *(bytes<0>*)<sym> = t521;

    // 0x181751a2a: and r14d, esi
    *(bytes<0>*)<sym> = t578;

    // 0x181751a53: mov qword ptr [r12], rdi
    *(uint8_t*)0x7fff001fee47 = t579;
    *(uint8_t*)0x7fff001fee46 = t580;
    *(uint8_t*)0x7fff001fee45 = t581;
    *(uint8_t*)0x7fff001fee44 = t582;
    *(uint8_t*)0x7fff001fee43 = t583;
    *(uint8_t*)0x7fff001fee42 = t584;
    *(uint8_t*)0x7fff001fee41 = t585;
    *(uint64_t*)0x7fff001fee40 = v7831;

    // 0x181751a5b: mov qword ptr [r12 + 8], rdi
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x1;
    *(uint8_t*)0x7fff001fee4b = 0x80;
    *(uint8_t*)0x7fff001fee4a = 0x31;
    *(uint8_t*)0x7fff001fee49 = 0xfe;
    *(uint64_t*)0x7fff001fee48 = v7844;

    // 0x181751a60: mov qword ptr [r12 + 0x38], r15
    *(uint8_t*)0x7fff001fee7f = t586;
    *(uint8_t*)0x7fff001fee7e = t587;
    *(uint8_t*)0x7fff001fee7d = t588;
    *(uint8_t*)0x7fff001fee7c = t589;
    *(uint8_t*)0x7fff001fee7b = t590;
    *(uint8_t*)0x7fff001fee7a = t591;
    *(uint8_t*)0x7fff001fee79 = t592;
    *(uint64_t*)0x7fff001fee78 = v6661;

    // 0x181751a6c: mov qword ptr [r12 + 0x78], rdi
    *(uint8_t*)0x7fff001feebf = t593;
    *(uint8_t*)0x7fff001feebe = t594;
    *(uint8_t*)0x7fff001feebd = t595;
    *(uint8_t*)0x7fff001feebc = t596;
    *(uint8_t*)0x7fff001feebb = t597;
    *(uint8_t*)0x7fff001feeba = t598;
    *(uint8_t*)0x7fff001feeb9 = t599;
    *(uint64_t*)0x7fff001feeb8 = v7868;

    // 0x181751a71: mov qword ptr [r12 + 0x80], rcx
    *(uint8_t*)0x7fff001feec7 = t600;
    *(uint8_t*)0x7fff001feec6 = t601;
    *(uint8_t*)0x7fff001feec5 = t602;
    *(uint8_t*)0x7fff001feec4 = t603;
    *(uint8_t*)0x7fff001feec3 = t604;
    *(uint8_t*)0x7fff001feec2 = t605;
    *(uint8_t*)0x7fff001feec1 = t606;
    *(uint64_t*)0x7fff001feec0 = v7293;

    // 0x181751a79: mov qword ptr [r12 + 0x88], rax
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v7387;

    // 0x181751a81: mov qword ptr [r12 + 0xb8], r8
    *(uint8_t*)0x7fff001feeff = t607;
    *(uint8_t*)0x7fff001feefe = t608;
    *(uint8_t*)0x7fff001feefd = t609;
    *(uint8_t*)0x7fff001feefc = t610;
    *(uint8_t*)0x7fff001feefb = t611;
    *(uint8_t*)0x7fff001feefa = t612;
    *(uint8_t*)0x7fff001feef9 = t613;
    *(uint64_t*)0x7fff001feef8 = v7525;

    // 0x181751a89: mov qword ptr [r12 + 0xf8], r9
    *(uint8_t*)0x7fff001fef3f = t614;
    *(uint8_t*)0x7fff001fef3e = t615;
    *(uint8_t*)0x7fff001fef3d = t616;
    *(uint8_t*)0x7fff001fef3c = t617;
    *(uint8_t*)0x7fff001fef3b = t618;
    *(uint8_t*)0x7fff001fef3a = t619;
    *(uint8_t*)0x7fff001fef39 = t620;
    *(uint64_t*)0x7fff001fef38 = v7601;

    // 0x181751a91: mov qword ptr [r12 + 0x120], r10
    *(uint8_t*)0x7fff001fef67 = t621;
    *(uint8_t*)0x7fff001fef66 = t622;
    *(uint8_t*)0x7fff001fef65 = t623;
    *(uint8_t*)0x7fff001fef64 = t624;
    *(uint8_t*)0x7fff001fef63 = t625;
    *(uint8_t*)0x7fff001fef62 = t626;
    *(uint8_t*)0x7fff001fef61 = t627;
    *(uint64_t*)0x7fff001fef60 = v7689;

    // 0x181751a99: mov qword ptr [r12 + 0x138], rdx
    *(uint8_t*)0x7fff001fef7f = t628;
    *(uint8_t*)0x7fff001fef7e = t629;
    *(uint8_t*)0x7fff001fef7d = t630;
    *(uint8_t*)0x7fff001fef7c = t631;
    *(uint8_t*)0x7fff001fef7b = t632;
    *(uint8_t*)0x7fff001fef7a = t633;
    *(uint8_t*)0x7fff001fef79 = t634;
    *(uint64_t*)0x7fff001fef78 = v7767;

    // 0x181751aa8: movzx eax, cl
    *(bytes<0>*)<sym> = t635;
    *(bytes<0>*)<sym> = t636;

    // 0x181751aab: and eax, r14d
    *(bytes<0>*)<sym> = t637;

    // 0x181751b01: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v8032;

    // 0x181751b71: mov qword ptr [r12 + 0x190], rax
    *(uint64_t*)0x7fff001fefd0 = v8159;

    // 0x181751bde: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t638;
    *(uint8_t*)0x7fff001fefde = t639;
    *(uint8_t*)0x7fff001fefdd = t640;
    *(uint8_t*)0x7fff001fefdc = t641;
    *(uint8_t*)0x7fff001fefdb = t642;
    *(uint8_t*)0x7fff001fefda = t643;
    *(uint8_t*)0x7fff001fefd9 = t644;
    *(uint64_t*)0x7fff001fefd8 = v8268;

    // 0x1803b6a7d: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0x6a;
    *(uint64_t*)0x7fff001fee38 = 0x1803b6a82;

    // 0x1803b6a8a: call 0x1800e641a
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3b;
    *(uint8_t*)0x7fff001feff9 = 0x6a;
    *(uint64_t*)0x7fff001feff8 = 0x1803b6a8f;

    // 0x1800e641a: push r15
    *(uint8_t*)0x7fff001feff7 = t645;
    *(uint8_t*)0x7fff001feff6 = t646;
    *(uint8_t*)0x7fff001feff5 = t647;
    *(uint8_t*)0x7fff001feff4 = t648;
    *(uint8_t*)0x7fff001feff3 = t649;
    *(uint8_t*)0x7fff001feff2 = t650;
    *(uint8_t*)0x7fff001feff1 = t651;
    *(uint64_t*)0x7fff001feff0 = v8501;

    // 0x1800e641c: push r14
    *(uint8_t*)0x7fff001fefef = t652;
    *(uint8_t*)0x7fff001fefee = t653;
    *(uint8_t*)0x7fff001fefed = t654;
    *(uint8_t*)0x7fff001fefec = t655;
    *(uint8_t*)0x7fff001fefeb = t656;
    *(uint8_t*)0x7fff001fefea = t657;
    *(uint8_t*)0x7fff001fefe9 = t658;
    *(uint64_t*)0x7fff001fefe8 = v8505;

    // 0x1800e641e: push rsi
    *(uint8_t*)0x7fff001fefe7 = t659;
    *(uint8_t*)0x7fff001fefe6 = t660;
    *(uint8_t*)0x7fff001fefe5 = t661;
    *(uint8_t*)0x7fff001fefe4 = t662;
    *(uint8_t*)0x7fff001fefe3 = t663;
    *(uint8_t*)0x7fff001fefe2 = t664;
    *(uint8_t*)0x7fff001fefe1 = t665;
    *(uint64_t*)0x7fff001fefe0 = v8521;

    // 0x1800e641f: push rdi
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x0;
    *(uint8_t*)0x7fff001fefdc = 0x1;
    *(uint8_t*)0x7fff001fefdb = 0x80;
    *(uint8_t*)0x7fff001fefda = 0x31;
    *(uint8_t*)0x7fff001fefd9 = 0xfe;
    *(uint64_t*)0x7fff001fefd8 = v8479;

    // 0x1800e6420: push rbx
    *(uint8_t*)0x7fff001fefd7 = t666;
    *(uint8_t*)0x7fff001fefd6 = t667;
    *(uint8_t*)0x7fff001fefd5 = t668;
    *(uint8_t*)0x7fff001fefd4 = t669;
    *(uint8_t*)0x7fff001fefd3 = t670;
    *(uint8_t*)0x7fff001fefd2 = t671;
    *(uint8_t*)0x7fff001fefd1 = t672;
    *(uint64_t*)0x7fff001fefd0 = v8513;

    // 0x1800e64e1: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x80;
    *(uint8_t*)0x7fff001fefaa = 0xe;
    *(uint8_t*)0x7fff001fefa9 = 0x64;
    *(uint64_t*)0x7fff001fefa8 = 0x1800e64e4;

    // 0x9f3f3d07c3ad8aee: add byte ptr [rax], al
    *(uint8_t*)0x0 = t673;
    *(uint8_t*)0x0 = t673;

    // 0x9f3f3d07c3ad8af0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t674;
    *(uint8_t*)0x0 = t674;

    // 0x9f3f3d07c3ad8af2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t675;
    *(uint8_t*)0x0 = t675;

    // 0x9f3f3d07c3ad8af4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t676;
    *(uint8_t*)0x0 = t676;

    // 0x9f3f3d07c3ad8af6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t677;
    *(uint8_t*)0x0 = t677;

    // 0x9f3f3d07c3ad8af8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t678;
    *(uint8_t*)0x0 = t678;

    // 0x9f3f3d07c3ad8afa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t679;
    *(uint8_t*)0x0 = t679;

    // 0x9f3f3d07c3ad8afc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t680;
    *(uint8_t*)0x0 = t680;

    // 0x9f3f3d07c3ad8afe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t681;
    *(uint8_t*)0x0 = t681;

    // 0x9f3f3d07c3ad8b00: add byte ptr [rax], al
    *(uint8_t*)0x0 = t682;
    *(uint8_t*)0x0 = t682;

    // 0x9f3f3d07c3ad8b02: add byte ptr [rax], al
    *(uint8_t*)0x0 = t683;
    *(uint8_t*)0x0 = t683;

    // 0x9f3f3d07c3ad8b04: add byte ptr [rax], al
    *(uint8_t*)0x0 = t684;
    *(uint8_t*)0x0 = t684;

    // 0x9f3f3d07c3ad8b06: add byte ptr [rax], al
    *(uint8_t*)0x0 = t685;
    *(uint8_t*)0x0 = t685;

    // 0x9f3f3d07c3ad8b08: add byte ptr [rax], al
    *(uint8_t*)0x0 = t686;
    *(uint8_t*)0x0 = t686;

    // 0x9f3f3d07c3ad8b0a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t687;
    *(uint8_t*)0x0 = t687;

    // 0x9f3f3d07c3ad8b0c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t688;
    *(uint8_t*)0x0 = t688;

    // 0x9f3f3d07c3ad8b0e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t689;
    *(uint8_t*)0x0 = t689;

    // 0x9f3f3d07c3ad8b10: add byte ptr [rax], al
    *(uint8_t*)0x0 = t690;
    *(uint8_t*)0x0 = t690;

    // 0x9f3f3d07c3ad8b12: add byte ptr [rax], al
    *(uint8_t*)0x0 = t691;
    *(uint8_t*)0x0 = t691;

    // 0x9f3f3d07c3ad8b14: add byte ptr [rax], al
    *(uint8_t*)0x0 = t692;
    *(uint8_t*)0x0 = t692;

    // 0x9f3f3d07c3ad8b16: add byte ptr [rax], al
    *(uint8_t*)0x0 = t693;
    *(uint8_t*)0x0 = t693;

    // 0x9f3f3d07c3ad8b18: add byte ptr [rax], al
    *(uint8_t*)0x0 = t694;
    *(uint8_t*)0x0 = t694;

    // 0x9f3f3d07c3ad8b1a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t695;
    *(uint8_t*)0x0 = t695;

    // 0x9f3f3d07c3ad8b1c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t696;
    *(uint8_t*)0x0 = t696;

    // 0x9f3f3d07c3ad8b1e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t697;
    *(uint8_t*)0x0 = t697;

    // 0x9f3f3d07c3ad8b20: add byte ptr [rax], al
    *(uint8_t*)0x0 = t698;
    *(uint8_t*)0x0 = t698;

    // 0x9f3f3d07c3ad8b22: add byte ptr [rax], al
    *(uint8_t*)0x0 = t699;
    *(uint8_t*)0x0 = t699;

    // 0x9f3f3d07c3ad8b24: add byte ptr [rax], al
    *(uint8_t*)0x0 = t700;
    *(uint8_t*)0x0 = t700;

    // 0x9f3f3d07c3ad8b26: add byte ptr [rax], al
    *(uint8_t*)0x0 = t701;
    *(uint8_t*)0x0 = t701;

    // 0x9f3f3d07c3ad8b28: add byte ptr [rax], al
    *(uint8_t*)0x0 = t702;
    *(uint8_t*)0x0 = t702;

    // 0x9f3f3d07c3ad8b2a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t703;
    *(uint8_t*)0x0 = t703;

    // 0x9f3f3d07c3ad8b2c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t704;
    *(uint8_t*)0x0 = t704;

    // 0x9f3f3d07c3ad8b2e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t705;
    *(uint8_t*)0x0 = t705;

    // 0x9f3f3d07c3ad8b30: add byte ptr [rax], al
    *(uint8_t*)0x0 = t706;
    *(uint8_t*)0x0 = t706;

    // 0x9f3f3d07c3ad8b32: add byte ptr [rax], al
    *(uint8_t*)0x0 = t707;
    *(uint8_t*)0x0 = t707;

    // 0x9f3f3d07c3ad8b34: add byte ptr [rax], al
    *(uint8_t*)0x0 = t708;
    *(uint8_t*)0x0 = t708;

    // 0x9f3f3d07c3ad8b36: add byte ptr [rax], al
    *(uint8_t*)0x0 = t709;
    *(uint8_t*)0x0 = t709;

    // 0x9f3f3d07c3ad8b38: add byte ptr [rax], al
    *(uint8_t*)0x0 = t710;
    *(uint8_t*)0x0 = t710;

    // 0x9f3f3d07c3ad8b3a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t711;
    *(uint8_t*)0x0 = t711;

    // 0x9f3f3d07c3ad8b3c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t712;
    *(uint8_t*)0x0 = t712;

    // 0x9f3f3d07c3ad8b3e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t713;
    *(uint8_t*)0x0 = t713;

    // 0x9f3f3d07c3ad8b40: add byte ptr [rax], al
    *(uint8_t*)0x0 = t714;
    *(uint8_t*)0x0 = t714;

    // 0x9f3f3d07c3ad8b42: add byte ptr [rax], al
    *(uint8_t*)0x0 = t715;
    *(uint8_t*)0x0 = t715;
```
