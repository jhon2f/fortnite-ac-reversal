# Devirtualized pseudocode — chain bdll_1803d98fb

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803d98fb` |
| seed | `0x1e7ed870a22b1547` |
| insns_emulated | `1388` |
| expected_insns | `7282` |
| halt_reason | `cpu_fault=3 (disasm='cvtsi2ss xmm0, rax' va=0x1803d00c4)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1803d00c4` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1235 |
| raw mem_writes | 1336 |
| stmts after lifting | 2571 |
| constant-only writes before fold | 1406 |
| constant-only writes after fold  | 1406 |
| byte-stores coalesced | 123 |
| stmts killed by DCE | 735 |
| CSE duplicate RHS avoided | 21 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.08 |

## Final register state (meta.final_regs)

```
   rax = 0x1
   rcx = 0x0
   rdx = 0x0
   r12 = 0x7fff001fee40
   r13 = 0xc8113a5207a72e7b
   rsp = 0x7fff001fee38
   rip = 0x1803d00c4
```

## CSE common sub-expressions

```
    t1 = (v2863 + v2247)
    t2 = (v2911 - v2903)
    t3 = (v2921 + v2913)
    t4 = (v2954 * v2833)
    t5 = (v2956 - v2831)
    t6 = (v2971 + v2398)
    t7 = (v3090 + v2990)
    t8 = (v3097 - v3107)
    t9 = (v3122 + v3114)
   t10 = (v4289 * v2805)
   t11 = (v4297 ^ v4295)
   t12 = (v4299 * v4295)
   t13 = (v4310 >> 0x3c)
   t14 = (v4319 >> 0x20)
   t15 = (v4321 >> (zext<64>(extract<7:0>(v4312)) & 0x3f))
   t16 = (v4328 ^ v4306)
   t17 = (v4342 * v4295)
   t18 = (v4355 ^ v4353)
   t19 = (v4357 * v4353)
   t20 = (v4368 >> 0x3c)
   t21 = (v4377 >> 0x20)
   t22 = (v4379 >> (zext<64>(extract<7:0>(v4370)) & 0x3f))
   t23 = (v4386 ^ v4364)
   t24 = (v4393 * v4353)
   t25 = (v4349 ^ v4400)
   t26 = (v4411 ^ v4404)
   t27 = (v4433 ^ v4420)
   t28 = (v4435 * v4420)
   t29 = (v4446 >> 0x3c)
   t30 = (v4455 >> 0x20)
   t31 = (v4457 >> (zext<64>(extract<7:0>(v4448)) & 0x3f))
   t32 = (v4464 ^ v4442)
   t33 = (v4471 * v4420)
   t34 = (v4478 ^ v4400)
   t35 = (v4489 ^ v4482)
   t36 = (v4498 ^ v3882)
   t37 = (v4500 * v3882)
   t38 = (v4511 >> 0x3c)
   t39 = (v4520 >> 0x20)
   t40 = (v4522 >> (zext<64>(extract<7:0>(v4513)) & 0x3f))
   t41 = (v4491 | v4413)
   t42 = (v4529 ^ v4507)
   t43 = (v4543 * v3882)
   t44 = (v4550 ^ v4400)
   t45 = (v4561 ^ v4554)
   t46 = (v4563 | v4536)
   t47 = concat(0x0, ((v4774 == 1) ? 0x1 : 0x0))
   t48 = (v4291 ^ v4791)
   t49 = (v4793 * v4791)
   t50 = (v4804 >> 0x3c)
   t51 = (v4813 >> 0x20)
   t52 = (v4815 >> (zext<64>(extract<7:0>(v4806)) & 0x3f))
   t53 = (v4822 ^ v4800)
   t54 = (v4829 * v4791)
   t55 = (v4836 ^ v4400)
   t56 = (v4901 ^ v4897)
   t57 = (v4903 * v4897)
   t58 = (v4914 >> 0x3c)
   t59 = (v4923 >> 0x20)
   t60 = (v4925 >> (zext<64>(extract<7:0>(v4916)) & 0x3f))
   t61 = (v4939 + v4876)
   t62 = (v4932 ^ v4910)
   t63 = (v4951 * v4897)
   t64 = (v4964 ^ v4962)
   t65 = (v4968 * v4962)
   t66 = (v4979 >> 0x3c)
   t67 = (v4988 >> 0x20)
   t68 = (v4990 >> (zext<64>(extract<7:0>(v4981)) & 0x3f))
   t69 = (v4997 ^ v4975)
   t70 = (v5004 * v4962)
   t71 = zext<?>(v5015)
   t72 = (v5011 ^ v4958)
   t73 = concat(0x0, ((v5075 == 1) ? 0x1 : 0x0))
   t74 = (v5085 ^ v5083)
   t75 = (v5087 * v5083)
   t76 = (v5098 >> 0x3c)
   t77 = (v5107 >> 0x20)
   t78 = (v5109 >> (zext<64>(extract<7:0>(v5100)) & 0x3f))
   t79 = (v5116 ^ v5094)
   t80 = (v5123 * v5083)
   t81 = (v5130 ^ v4958)
   t82 = concat(0x0, ((v5156 == 1) ? 0x1 : 0x0))
   t83 = (v5166 ^ v5164)
   t84 = (v5168 * v5164)
   t85 = (v5179 >> 0x3c)
   t86 = (v5188 >> 0x20)
   t87 = (v5190 >> (zext<64>(extract<7:0>(v5181)) & 0x3f))
   t88 = (v5197 ^ v5175)
   t89 = (v5204 * v5164)
   t90 = (v5211 ^ v4958)
   t91 = concat(0x0, ((v5237 == 1) ? 0x1 : 0x0))
   t92 = zext<?>(v5245)
   t93 = (v5255 ^ v5253)
   t94 = (v5257 * v5253)
   t95 = (v5268 >> 0x3c)
   t96 = (v5277 >> 0x20)
   t97 = (v5279 >> (zext<64>(extract<7:0>(v5270)) & 0x3f))
   t98 = zext<?>(v5293)
   t99 = (v5286 ^ v5264)
  t100 = (v5301 * v5253)
  t101 = (v5308 ^ v4958)
  t102 = (v5351 + v5343)
  t103 = (v5396 >> 0x34)
  t104 = (v5405 >> 0x1a)
  t105 = zext<?>(v5414)
  t106 = zext<?>(v5419)
  t107 = zext<?>(v5427)
  t108 = zext<?>(v5430)
  t109 = zext<?>(v5438)
  t110 = zext<?>(v5451)
  t111 = zext<?>(v5488)
  t112 = zext<?>(v5499)
  t113 = zext<?>(v5554)
  t114 = zext<?>(v5573)
  t115 = zext<?>(v5581)
  t116 = (v5394 >> 0x3f)
  t117 = concat(0x0, extract<7:0>(v5589))
  t118 = zext<?>(v5605)
  t119 = concat(extract<63:8>(v5606), (extract<7:0>(v5589) ^ extract<7:0>(v5581)))
  t120 = concat(extract<63:8>(v5606), ((extract<7:0>(v5589) ^ extract<7:0>(v5581)) & extract<7:0>(v5589)))
  t121 = concat(extract<63:8>(v5606), (((extract<7:0>(v5589) ^ extract<7:0>(v5581)) & extract<7:0>(v5589)) ^ extract<7:0>(v5581)))
  t122 = (v5489 << 0x1a)
  t123 = (v5452 | v5629)
  t124 = (v5563 << 0x34)
  t125 = (v5636 & v5650)
  t126 = (v5652 | v5643)
  t127 = (v5668 ^ v5666)
  t128 = (v5670 * v5666)
  t129 = (v5681 >> 0x3c)
  t130 = (v5690 >> 0x20)
  t131 = (v5692 >> (zext<64>(extract<7:0>(v5683)) & 0x3f))
  t132 = (v5699 ^ v5677)
  t133 = (v5715 ^ v5713)
  t134 = (v5717 * v5713)
  t135 = (v5728 >> 0x3c)
  t136 = (v5737 >> 0x20)
  t137 = (v5739 >> (zext<64>(extract<7:0>(v5730)) & 0x3f))
  t138 = (v5706 * v5666)
  t139 = (v5746 ^ v5724)
  t140 = (v5757 * v5713)
  t141 = (v5764 ^ v5753)
  t142 = (v5777 ^ v5775)
  t143 = (v5779 * v5775)
  t144 = (v5790 >> 0x3c)
  t145 = (v5799 >> 0x20)
  t146 = (v5801 >> (zext<64>(extract<7:0>(v5792)) & 0x3f))
  t147 = (v5815 ^ v5768)
  t148 = (v5808 ^ v5786)
  t149 = (v5824 * v5775)
  t150 = (v5831 ^ v5753)
  t151 = (v5842 ^ v5835)
  t152 = (v5844 | v5817)
  t153 = (v5659 ^ v5858)
  t154 = (v5860 * v5858)
  t155 = (v5871 >> 0x3c)
  t156 = (v5880 >> 0x20)
  t157 = (v5882 >> (zext<64>(extract<7:0>(v5873)) & 0x3f))
  t158 = (v5889 ^ v5867)
  t159 = (v5896 * v5858)
  t160 = (v5903 ^ v5753)
  t161 = (v5914 ^ v5907)
  t162 = (v5916 | v5851)
  t163 = concat(extract<63:8>(v5606), ~((((extract<7:0>(v5589) ^ extract<7:0>(v5581)) & extract<7:0>(v5589)) ^ extract<7:0>(v5581))))
  t164 = concat(extract<63:8>(v5923), ((v5928 == 0) ? 0x1 : 0x0))
  t165 = concat(extract<63:8>(v5923), (((v5928 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v5589) ^ extract<7:0>(v5581)) & extract<7:0>(v5589)) ^ extract<7:0>(v5581)))))
  t166 = concat(extract<63:8>(v5589), (extract<7:0>(v5589) ^ (((v5928 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v5589) ^ extract<7:0>(v5581)) & extract<7:0>(v5589)) ^ extract<7:0>(v5581))))))
  t167 = concat(extract<63:8>(v5589), ((extract<7:0>(v5589) ^ (((v5928 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v5589) ^ extract<7:0>(v5581)) & extract<7:0>(v5589)) ^ extract<7:0>(v5581))))) & extract<7:0>(v5589)))
  t168 = concat(extract<63:8>(v5589), (((extract<7:0>(v5589) ^ (((v5928 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v5589) ^ extract<7:0>(v5581)) & extract<7:0>(v5589)) ^ extract<7:0>(v5581))))) & extract<7:0>(v5589)) ^ (((v5928 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v5589) ^ extract<7:0>(v5581)) & extract<7:0>(v5589)) ^ extract<7:0>(v5581))))))
  t169 = concat(0x0, (0x1 | v6006))
  t170 = zext<?>(v6852)
  t171 = (v6995 * v6993)
  t172 = (v7011 ^ v7007)
  t173 = (v7013 * v7007)
  t174 = (v7024 >> 0x3c)
  t175 = (v7033 >> 0x20)
  t176 = (v7035 >> (zext<64>(extract<7:0>(v7026)) & 0x3f))
  t177 = (v7009 ^ v7068)
  t178 = (v7070 * v7068)
  t179 = (v7081 >> 0x3c)
  t180 = (v7090 >> 0x20)
  t181 = (v7092 >> (zext<64>(extract<7:0>(v7083)) & 0x3f))
  t182 = (v7042 ^ v7020)
  t183 = (v7106 * v7007)
  t184 = (v7099 ^ v7077)
  t185 = (v7117 * v7068)
  t186 = (v7124 ^ v7113)
  t187 = (v7146 ^ v7128)
  t188 = (v7148 - v7155)
  t189 = (v7165 + v7157)
  t190 = (v7155 * v7187)
  t191 = zext<?>(v7384)
  t192 = zext<?>(v7387)
  t193 = zext<?>(v7395)
  t194 = zext<?>(v7404)
  t195 = zext<?>(v7409)
  t196 = zext<?>(v7417)
  t197 = zext<?>(v7426)
  t198 = zext<?>(v7429)
  t199 = zext<?>(v7438)
  t200 = (v7448 >> 0x1a)
  t201 = (v7470 >> 0x19)
  t202 = zext<?>(v7492)
  t203 = zext<?>(v7495)
  t204 = concat(0x0, ((v7512 == 1) ? 0x1 : 0x0))
  t205 = concat(0x0, (((~(v7529) & ~(v7533)) == 1) ? 0x1 : 0x0))
  t206 = zext<?>(v7537)
  t207 = zext<?>(v7542)
  t208 = zext<?>(v7547)
  t209 = zext<?>(v7556)
  t210 = (v7557 << 0x1a)
  t211 = (v7439 | v7567)
  t212 = zext<?>(v7581)
  t213 = zext<?>(v7589)
  t214 = (v7597 >> 0x34)
  t215 = (v7617 >> 0x33)
  t216 = zext<?>(v7637)
  t217 = concat(0x0, ((v7657 == 1) ? 0x1 : 0x0))
  t218 = zext<?>(v7661)
  t219 = concat(0x0, ((v7678 == 1) ? 0x1 : 0x0))
  t220 = zext<?>(v7686)
  t221 = zext<?>(v7694)
  t222 = zext<?>(v7702)
  t223 = concat(0x0, ((v7723 == 1) ? 0x1 : 0x0))
  t224 = zext<?>(v7727)
  t225 = concat(0x0, (((~(v7744) & ~(v7748)) == 1) ? 0x1 : 0x0))
  t226 = zext<?>(v7752)
  t227 = zext<?>(v7760)
  t228 = zext<?>(v7768)
  t229 = zext<?>(v7777)
  t230 = zext<?>(v7786)
  t231 = (v7787 << 0x34)
  t232 = (v7574 & v7802)
  t233 = (v7804 | v7795)
  t234 = (v7829 - v7357)
  t235 = (v7839 - v7841)
  t236 = (v7865 + v7857)
  t237 = (v7875 ^ v7128)
  t238 = (v7884 + v7877)
  t239 = zext<?>(v7894)
  t240 = zext<?>(v7899)
  t241 = zext<?>(v7907)
  t242 = zext<?>(v7916)
  t243 = zext<?>(v7921)
  t244 = (v7930 >> 0x19)
  t245 = zext<?>(v7939)
  t246 = zext<?>(v7997)
  t247 = zext<?>(v8002)
  t248 = zext<?>(v8010)
  t249 = zext<?>(v8018)
  t250 = (v8026 >> 0x1a)
  t251 = zext<?>(v8035)
  t252 = zext<?>(v8038)
  t253 = zext<?>(v8050)
  t254 = concat(0x0, (((~(v8068) & ~(v8072)) == 1) ? 0x1 : 0x0))
  t255 = concat(0x0, (((~(v8085) & ~(v8089)) == 1) ? 0x1 : 0x0))
  t256 = zext<?>(v8093)
  t257 = zext<?>(v8104)
  t258 = zext<?>(v8112)
  t259 = zext<?>(v8121)
  t260 = zext<?>(v8130)
  t261 = (v8122 << 0x1a)
  t262 = (v8019 | v8138)
  t263 = (v7886 >> 0x33)
  t264 = zext<?>(v8161)
  t265 = (v8152 >> 0x34)
  t266 = concat(0x0, (((~(v8185) & ~(v8189)) == 1) ? 0x1 : 0x0))
  t267 = zext<?>(v8193)
  t268 = concat(0x0, ((v8214 == 1) ? 0x1 : 0x0))
  t269 = zext<?>(v8218)
  t270 = zext<?>(v8226)
  t271 = concat(0x0, (((~(v8243) & ~(v8247)) == 1) ? 0x1 : 0x0))
  t272 = zext<?>(v8251)
  t273 = zext<?>(v8260)
  t274 = concat(0x0, ((v8281 == 1) ? 0x1 : 0x0))
  t275 = zext<?>(v8285)
  t276 = zext<?>(v8293)
  t277 = zext<?>(v8301)
  t278 = zext<?>(v8310)
  t279 = zext<?>(v8319)
  t280 = zext<?>(v8328)
  t281 = (v8145 & v8337)
  t282 = (v8346 - v7361)
  t283 = (v8329 << 0x34)
  t284 = (v8354 + v8362)
  t285 = (v8713 - v8685)
  t286 = (v8685 + v8725)
  t287 = (v8739 - v8729)
  t288 = (v8705 + v8741)
  t289 = (v8715 - v8765)
  t290 = (v8781 ^ v7128)
  t291 = (v8783 - v8729)
  t292 = (v8854 + v8846)
  t293 = concat(0x0, ((v5237 == 0) ? 0x1 : 0x0))
  t294 = concat(0x0, (((v5237 == 0) ? 0x1 : 0x0) | ((v5075 == 0) ? 0x1 : 0x0)))
  t295 = concat(0x0, ((((v5237 == 0) ? 0x1 : 0x0) | ((v5075 == 0) ? 0x1 : 0x0)) | ((v5156 == 0) ? 0x1 : 0x0)))
  t296 = concat(0x0, (0x3f | ((((v5237 == 0) ? 0x1 : 0x0) | ((v5075 == 0) ? 0x1 : 0x0)) | ((v5156 == 0) ? 0x1 : 0x0))))
  t297 = zext<?>(v8953)
  t298 = (v8963 - v8965)
  t299 = (v9227 * v9229)
  t300 = zext<?>(v9379)
  t301 = extract<63:56>(v2059)
  t302 = extract<55:48>(v2059)
  t303 = extract<47:40>(v2059)
  t304 = extract<39:32>(v2059)
  t305 = extract<31:24>(v2059)
  t306 = extract<23:16>(v2059)
  t307 = extract<15:8>(v2059)
  t308 = extract<63:56>(v2050)
  t309 = extract<55:48>(v2050)
  t310 = extract<47:40>(v2050)
  t311 = extract<39:32>(v2050)
  t312 = extract<31:24>(v2050)
  t313 = extract<23:16>(v2050)
  t314 = extract<15:8>(v2050)
  t315 = extract<63:56>(v2056)
  t316 = extract<55:48>(v2056)
  t317 = extract<47:40>(v2056)
  t318 = extract<39:32>(v2056)
  t319 = extract<31:24>(v2056)
  t320 = extract<23:16>(v2056)
  t321 = extract<15:8>(v2056)
  t322 = extract<63:56>(v2048)
  t323 = extract<55:48>(v2048)
  t324 = extract<47:40>(v2048)
  t325 = extract<39:32>(v2048)
  t326 = extract<31:24>(v2048)
  t327 = extract<23:16>(v2048)
  t328 = extract<15:8>(v2048)
  t329 = extract<63:56>(v2049)
  t330 = extract<55:48>(v2049)
  t331 = extract<47:40>(v2049)
  t332 = extract<39:32>(v2049)
  t333 = extract<31:24>(v2049)
  t334 = extract<23:16>(v2049)
  t335 = extract<15:8>(v2049)
  t336 = extract<63:56>(v2055)
  t337 = extract<55:48>(v2055)
  t338 = extract<47:40>(v2055)
  t339 = extract<39:32>(v2055)
  t340 = extract<31:24>(v2055)
  t341 = extract<23:16>(v2055)
  t342 = extract<15:8>(v2055)
  t343 = extract<63:56>(v2054)
  t344 = extract<55:48>(v2054)
  t345 = extract<47:40>(v2054)
  t346 = extract<39:32>(v2054)
  t347 = extract<31:24>(v2054)
  t348 = extract<23:16>(v2054)
  t349 = extract<15:8>(v2054)
  t350 = extract<63:56>(v2051)
  t351 = extract<55:48>(v2051)
  t352 = extract<47:40>(v2051)
  t353 = extract<39:32>(v2051)
  t354 = extract<31:24>(v2051)
  t355 = extract<23:16>(v2051)
  t356 = extract<15:8>(v2051)
  t357 = extract<63:56>(v2247)
  t358 = extract<55:48>(v2247)
  t359 = extract<47:40>(v2247)
  t360 = extract<39:32>(v2247)
  t361 = extract<31:24>(v2247)
  t362 = extract<23:16>(v2247)
  t363 = extract<15:8>(v2247)
  t364 = extract<63:56>(v2058)
  t365 = extract<55:48>(v2058)
  t366 = extract<47:40>(v2058)
  t367 = extract<39:32>(v2058)
  t368 = extract<31:24>(v2058)
  t369 = extract<23:16>(v2058)
  t370 = extract<15:8>(v2058)
  t371 = extract<63:56>(v2053)
  t372 = extract<55:48>(v2053)
  t373 = extract<47:40>(v2053)
  t374 = extract<39:32>(v2053)
  t375 = extract<31:24>(v2053)
  t376 = extract<23:16>(v2053)
  t377 = extract<15:8>(v2053)
  t378 = extract<63:56>(v2057)
  t379 = extract<55:48>(v2057)
  t380 = extract<47:40>(v2057)
  t381 = extract<39:32>(v2057)
  t382 = extract<31:24>(v2057)
  t383 = extract<23:16>(v2057)
  t384 = extract<15:8>(v2057)
  t385 = extract<63:56>(v2805)
  t386 = extract<55:48>(v2805)
  t387 = extract<47:40>(v2805)
  t388 = extract<39:32>(v2805)
  t389 = extract<31:24>(v2805)
  t390 = extract<23:16>(v2805)
  t391 = extract<15:8>(v2805)
  t392 = extract<63:56>(v2818)
  t393 = extract<55:48>(v2818)
  t394 = extract<47:40>(v2818)
  t395 = extract<39:32>(v2818)
  t396 = extract<31:24>(v2818)
  t397 = extract<23:16>(v2818)
  t398 = extract<15:8>(v2818)
  t399 = extract<63:56>(v2833)
  t400 = extract<55:48>(v2833)
  t401 = extract<47:40>(v2833)
  t402 = extract<39:32>(v2833)
  t403 = extract<31:24>(v2833)
  t404 = extract<23:16>(v2833)
  t405 = extract<15:8>(v2833)
  t406 = extract<63:56>(v2846)
  t407 = extract<55:48>(v2846)
  t408 = extract<47:40>(v2846)
  t409 = extract<39:32>(v2846)
  t410 = extract<31:24>(v2846)
  t411 = extract<23:16>(v2846)
  t412 = extract<15:8>(v2846)
  t413 = extract<63:56>(v2956)
  t414 = extract<55:48>(v2956)
  t415 = extract<47:40>(v2956)
  t416 = extract<39:32>(v2956)
  t417 = extract<31:24>(v2956)
  t418 = extract<23:16>(v2956)
  t419 = extract<15:8>(v2956)
  t420 = extract<63:56>(v3000)
  t421 = extract<55:48>(v3000)
  t422 = extract<47:40>(v3000)
  t423 = extract<39:32>(v3000)
  t424 = extract<31:24>(v3000)
  t425 = extract<23:16>(v3000)
  t426 = extract<15:8>(v3000)
  t427 = extract<63:56>(v3013)
  t428 = extract<55:48>(v3013)
  t429 = extract<47:40>(v3013)
  t430 = extract<39:32>(v3013)
  t431 = extract<31:24>(v3013)
  t432 = extract<23:16>(v3013)
  t433 = extract<15:8>(v3013)
  t434 = extract<63:56>(v3028)
  t435 = extract<55:48>(v3028)
  t436 = extract<47:40>(v3028)
  t437 = extract<39:32>(v3028)
  t438 = extract<31:24>(v3028)
  t439 = extract<23:16>(v3028)
  t440 = extract<15:8>(v3028)
  t441 = extract<31:0>(v4778)
  t442 = (v5053 - v5060)
  t443 = ((v5075 == 0) ? 0x1 : 0x0)
  t444 = (v5134 - v5141)
  t445 = ((v5156 == 0) ? 0x1 : 0x0)
  t446 = (v5215 - v5222)
  t447 = ((v5237 == 0) ? 0x1 : 0x0)
  t448 = (extract<31:0>(v5158) & extract<31:0>(v5077))
  t449 = (extract<31:0>(v5239) & v5245)
  t450 = extract<31:0>(v5407)
  t451 = (v5414 & 0x3ffffff)
  t452 = extract<31:0>(v5394)
  t453 = (v5427 & 0x3ffffff)
  t454 = (v5438 & 0x3ffffff)
  t455 = (v5488 & 0x3ffffff)
  t456 = extract<31:0>(v5398)
  t457 = (v5554 >> 0xb)
  t458 = (v5573 & 0x1)
  t459 = extract<31:0>(v5589)
  t460 = extract<63:56>(v5589)
  t461 = extract<55:48>(v5589)
  t462 = extract<47:40>(v5589)
  t463 = extract<39:32>(v5589)
  t464 = extract<31:24>(v5589)
  t465 = extract<23:16>(v5589)
  t466 = extract<15:8>(v5589)
  t467 = (0x1 | v6006)
  t468 = zext<?>(v6851)
  t469 = extract<63:56>(v7049)
  t470 = extract<55:48>(v7049)
  t471 = extract<47:40>(v7049)
  t472 = extract<39:32>(v7049)
  t473 = extract<31:24>(v7049)
  t474 = extract<23:16>(v7049)
  t475 = extract<15:8>(v7049)
  t476 = extract<63:56>(v7128)
  t477 = extract<55:48>(v7128)
  t478 = extract<47:40>(v7128)
  t479 = extract<39:32>(v7128)
  t480 = extract<31:24>(v7128)
  t481 = extract<23:16>(v7128)
  t482 = extract<15:8>(v7128)
  t483 = extract<63:56>(v7297)
  t484 = extract<55:48>(v7297)
  t485 = extract<47:40>(v7297)
  t486 = extract<39:32>(v7297)
  t487 = extract<31:24>(v7297)
  t488 = extract<23:16>(v7297)
  t489 = extract<15:8>(v7297)
  t490 = extract<63:56>(v7361)
  t491 = extract<55:48>(v7361)
  t492 = extract<47:40>(v7361)
  t493 = extract<39:32>(v7361)
  t494 = extract<31:24>(v7361)
  t495 = extract<23:16>(v7361)
  t496 = extract<15:8>(v7361)
  t497 = extract<31:0>(v7382)
  t498 = (v7384 & 0x2d30ee)
  t499 = (v7387 + v7387)
  t500 = extract<31:0>((v7382 + v7380))
  t501 = (v7404 & 0x3ffffff)
  t502 = -(v7395)
  t503 = extract<31:0>((v7382 + v7418))
  t504 = (v7426 + 0x2d30ee)
  t505 = (v7429 & 0x3ffffff)
  t506 = extract<63:56>(v7450)
  t507 = extract<55:48>(v7450)
  t508 = extract<47:40>(v7450)
  t509 = extract<39:32>(v7450)
  t510 = extract<31:24>(v7450)
  t511 = extract<23:16>(v7450)
  t512 = extract<15:8>(v7450)
  t513 = extract<63:56>(v7474)
  t514 = extract<55:48>(v7474)
  t515 = extract<47:40>(v7474)
  t516 = extract<39:32>(v7474)
  t517 = extract<31:24>(v7474)
  t518 = extract<23:16>(v7474)
  t519 = extract<15:8>(v7474)
  t520 = extract<31:0>(v7474)
  t521 = (v7492 & 0x25d60c4)
  t522 = (v7409 - 0x2d30ee)
  t523 = (v7438 - v7409)
  t524 = extract<31:0>((v7518 + v7457))
  t525 = extract<31:0>((v7538 + v7540))
  t526 = (v7542 - v7495)
  t527 = (v7547 - extract<31:0>(v7535))
  t528 = (v7542 & 0x3ffffff)
  t529 = (v7556 & 0x3ffffff)
  t530 = extract<63:56>(v7599)
  t531 = extract<55:48>(v7599)
  t532 = extract<47:40>(v7599)
  t533 = extract<39:32>(v7599)
  t534 = extract<31:24>(v7599)
  t535 = extract<23:16>(v7599)
  t536 = extract<15:8>(v7599)
  t537 = extract<63:56>(v7619)
  t538 = extract<55:48>(v7619)
  t539 = extract<47:40>(v7619)
  t540 = extract<39:32>(v7619)
  t541 = extract<31:24>(v7619)
  t542 = extract<23:16>(v7619)
  t543 = extract<15:8>(v7619)
  t544 = (extract<31:0>(v7619) & 0xc8e)
  t545 = (v7537 & 0x3ffffff)
  t546 = (extract<31:0>(v7659) & extract<31:0>(v7518))
  t547 = (v7581 - 0x12eb062)
  t548 = (extract<31:0>(v7684) | v7661)
  t549 = (v7495 | extract<31:0>(v7535))
  t550 = -(v7694)
  t551 = (v7702 & 0x3ffffff)
  t552 = (extract<31:0>(v7725) & extract<31:0>(v7535))
  t553 = (v7589 - v7581)
  t554 = (extract<31:0>(v7750) | v7727)
  t555 = (v7752 | v7637)
  t556 = (v7686 + extract<31:0>(v7599))
  t557 = (v7768 - v7760)
  t558 = (v7777 + 0x647)
  t559 = extract<63:56>(v7811)
  t560 = extract<55:48>(v7811)
  t561 = extract<47:40>(v7811)
  t562 = extract<39:32>(v7811)
  t563 = extract<31:24>(v7811)
  t564 = extract<23:16>(v7811)
  t565 = extract<15:8>(v7811)
  t566 = extract<31:0>(v7886)
  t567 = (v7894 & extract<31:0>(v7897))
  t568 = (v7899 + v7899)
  t569 = extract<31:0>((v7886 + v7897))
  t570 = (v7916 - v7907)
  t571 = (extract<31:0>(v7932) & extract<31:0>(v7474))
  t572 = extract<63:56>(v7951)
  t573 = extract<55:48>(v7951)
  t574 = extract<47:40>(v7951)
  t575 = extract<39:32>(v7951)
  t576 = extract<31:24>(v7951)
  t577 = extract<23:16>(v7951)
  t578 = extract<15:8>(v7951)
  t579 = (v7997 & 0x3ffffff)
  t580 = (v7916 & 0x3ffffff)
  t581 = (v7921 & 0x3ffffff)
  t582 = extract<31:0>(v8028)
  t583 = (v8035 & 0x3ffffff)
  t584 = (extract<31:0>(v8028) + extract<31:0>(v8048))
  t585 = (v8002 - v8010)
  t586 = (v8018 - v8010)
  t587 = (v8050 + extract<31:0>(v8074))
  t588 = (v8093 & 0x3ffffff)
  t589 = (v8093 - v7939)
  t590 = (v8112 - extract<31:0>(v8091))
  t591 = (0x3ffffff & v8121)
  t592 = (extract<31:0>(v8154) & extract<31:0>(v7619))
  t593 = (v8038 - v8104)
  t594 = (extract<31:0>(v8048) + extract<31:0>(v8074))
  t595 = (v8193 & 0x3ffffff)
  t596 = (extract<31:0>(v8216) & extract<31:0>(v8074))
  t597 = (v8218 | extract<31:0>(v8191))
  t598 = (v8130 - v8104)
  t599 = (v7939 + extract<31:0>(v8091))
  t600 = -(v8251)
  t601 = (v8260 & 0x3ffffff)
  t602 = (extract<31:0>(v8283) & extract<31:0>(v8091))
  t603 = (v8285 | extract<31:0>(v8249))
  t604 = (v8293 + v8161)
  t605 = (extract<31:0>(v8169) + extract<31:0>(v7599))
  t606 = (v8310 + v8226)
  t607 = (v8319 - v8301)
  t608 = extract<63:56>(v8585)
  t609 = extract<55:48>(v8585)
  t610 = extract<47:40>(v8585)
  t611 = extract<39:32>(v8585)
  t612 = extract<31:24>(v8585)
  t613 = extract<23:16>(v8585)
  t614 = extract<15:8>(v8585)
  t615 = extract<63:56>(v8598)
  t616 = extract<55:48>(v8598)
  t617 = extract<47:40>(v8598)
  t618 = extract<39:32>(v8598)
  t619 = extract<31:24>(v8598)
  t620 = extract<23:16>(v8598)
  t621 = extract<15:8>(v8598)
  t622 = extract<63:56>(v8437)
  t623 = extract<55:48>(v8437)
  t624 = extract<47:40>(v8437)
  t625 = extract<39:32>(v8437)
  t626 = extract<31:24>(v8437)
  t627 = extract<23:16>(v8437)
  t628 = extract<15:8>(v8437)
  t629 = extract<63:56>(v8908)
  t630 = extract<55:48>(v8908)
  t631 = extract<47:40>(v8908)
  t632 = extract<39:32>(v8908)
  t633 = extract<31:24>(v8908)
  t634 = extract<23:16>(v8908)
  t635 = extract<15:8>(v8908)
  t636 = (0x3f | ((((v5237 == 0) ? 0x1 : 0x0) | ((v5075 == 0) ? 0x1 : 0x0)) | ((v5156 == 0) ? 0x1 : 0x0)))
  t637 = zext<?>(v8952)
  t638 = extract<63:56>(v8988)
  t639 = extract<55:48>(v8988)
  t640 = extract<47:40>(v8988)
  t641 = extract<39:32>(v8988)
  t642 = extract<31:24>(v8988)
  t643 = extract<23:16>(v8988)
  t644 = extract<15:8>(v8988)
  t645 = (extract<31:0>(v9377) | 0x89033f)
  t646 = extract<63:56>(v9239)
  t647 = extract<55:48>(v9239)
  t648 = extract<47:40>(v9239)
  t649 = extract<39:32>(v9239)
  t650 = extract<31:24>(v9239)
  t651 = extract<23:16>(v9239)
  t652 = extract<15:8>(v9239)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x18012cc4a: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x18112f05e: mov rbp, rsp
    rbp = v2770;

    // 0x18112f068: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x18112f073: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x18112f07c: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x18112f088: mov rsi, qword ptr [r12 + 0x50]
    rsi = v2234;

    // 0x18112f08d: mov r8, qword ptr [r12 + 0x78]
    r8 = v2048;

    // 0x18112f099: mov rax, qword ptr [r12 + 0x80]
    rax = v2049;

    // 0x18112f0a8: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x18112f0e4: add rax, qword ptr [r12 + 0xf0]
    rax = t1;

    // 0x18112f0f3: sub rcx, rax
    rcx = t2;

    // 0x18112f100: add rdx, rcx
    rdx = t3;

    // 0x18112f10e: add rdx, rax
    rdx = v2903;

    // 0x18112f11b: imul rax, r8
    rax = t4;

    // 0x18112f123: sub rax, rsi
    rax = t5;

    // 0x18112f12d: add rax, qword ptr [r12 + 0xc0]
    rax = t6;

    // 0x18112f135: movups xmm0, xmmword ptr [r12 + 0x150]
    zmm0 = 0x0;

    // 0x18112f13e: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2058;

    // 0x18112f14d: mov rcx, qword ptr [r12 + 0x138]
    rcx = v2053;

    // 0x18112f159: mov r10, qword ptr [r12 + 0x170]
    r10 = v2411;

    // 0x18112f161: mov rcx, qword ptr [r12 + 0x178]
    rcx = v2057;

    // 0x18112f1a9: add rcx, rax
    rcx = t7;

    // 0x18112f1b9: sub rcx, rax
    rcx = t8;

    // 0x18112f1c6: add rdx, rcx
    rdx = t9;

    // 0x18112f1d0: add rax, rdx
    rax = v3136;

    // 0x18112f1e1: mov rdx, r15
    rdx = v3154;

    // 0x18112f20e: mov r11, rdx
    r11 = v3206;

    // 0x18112f222: mov rsi, r10
    rsi = v3026;

    // 0x18112f225: xor rsi, rdx
    rsi = v3227;

    // 0x18112f22c: mov rcx, rsi
    rcx = v3238;

    // 0x18112f233: mov rax, rsi
    rax = v3238;

    // 0x18112f24a: mov rdi, r10
    rdi = v3026;

    // 0x18112f24d: xor rdi, rsi
    rdi = v3274;

    // 0x18112f254: mov rcx, rdi
    rcx = v3285;

    // 0x18112f25b: mov r8, rdi
    r8 = v3285;

    // 0x18112f270: mov r9, r8
    r9 = v3325;

    // 0x18112f27d: mov rsi, r10
    rsi = v3026;

    // 0x18112f280: xor rsi, rdx
    rsi = v3331;

    // 0x18112f287: mov rcx, rsi
    rcx = v3342;

    // 0x18112f28e: mov rdi, rsi
    rdi = v3342;

    // 0x18112f2b9: mov rdi, r10
    rdi = v3026;

    // 0x18112f2c3: xor rdi, rsi
    rdi = v3398;

    // 0x18112f2ca: mov rcx, rdi
    rcx = v3420;

    // 0x18112f2d1: mov r8, rdi
    r8 = v3420;

    // 0x18112f31e: mov r8, rdi
    r8 = v3498;

    // 0x18112f357: add rsi, r8
    rsi = v3571;

    // 0x18112f35a: mov rbx, rsi
    rbx = v3579;

    // 0x18112f370: mov rdi, r10
    rdi = v3026;

    // 0x18112f373: xor rdi, rdx
    rdi = v3605;

    // 0x18112f37a: mov rcx, rdi
    rcx = v3616;

    // 0x18112f381: mov r9, rdi
    r9 = v3616;

    // 0x18112f3ac: mov r11, rax
    r11 = v3677;

    // 0x18112f3c0: mov rdi, r15
    rdi = v3154;

    // 0x18112f3c3: xor rdi, rdx
    rdi = v3697;

    // 0x18112f3ca: mov rcx, rdi
    rcx = v3708;

    // 0x18112f3d1: mov rsi, rdi
    rsi = v3708;

    // 0x18112f3e5: mov r10, r15
    r10 = v3154;

    // 0x18112f3e8: xor r10, r9
    r10 = v3737;

    // 0x18112f3ef: mov rcx, r10
    rcx = v3748;

    // 0x18112f3f6: mov rax, r10
    rax = v3748;

    // 0x18112f428: mov rdi, r15
    rdi = v3154;

    // 0x18112f42b: xor rdi, rsi
    rdi = v3815;

    // 0x18112f432: mov rcx, rdi
    rcx = v3826;

    // 0x18112f439: mov r9, rdi
    r9 = v3826;

    // 0x18112f464: mov r9, r15
    r9 = v3154;

    // 0x18112f467: xor r9, rdi
    r9 = v3882;

    // 0x18112f46e: mov rcx, r9
    rcx = v3893;

    // 0x18112f475: mov r10, r9
    r10 = v3893;

    // 0x18112f4a8: mov rax, r15
    rax = v3154;

    // 0x18112f4af: mov rsi, rax
    rsi = v3984;

    // 0x18112f4b6: mov rax, r15
    rax = v3154;

    // 0x18112f4bd: mov rdx, rax
    rdx = v4006;

    // 0x18112f53b: mov rcx, r15
    rcx = v3154;

    // 0x18112f54a: mov r11, r14
    r11 = v2859;

    // 0x18112f567: imul rdx, qword ptr [rbp - 0x30]
    rdx = t10;

    // 0x18112f576: mov r9, rdx
    r9 = v4291;

    // 0x18112f579: xor r9, rsi
    r9 = t11;

    // 0x18112f57c: imul r9, rsi
    r9 = t12;

    // 0x18112f580: mov rcx, r9
    rcx = v4306;

    // 0x18112f583: shr rcx, 0x3c
    rcx = t13;

    // 0x18112f587: mov rax, r9
    rax = v4306;

    // 0x18112f58a: shr rax, 0x20
    rax = t14;

    // 0x18112f58e: shr rax, cl
    rax = t15;

    // 0x18112f594: xor rax, r9
    rax = t16;

    // 0x18112f597: imul rax, rsi
    rax = t17;

    // 0x18112f5a5: mov r9, rdx
    r9 = v4291;

    // 0x18112f5a8: xor r9, rsi
    r9 = t18;

    // 0x18112f5ab: imul r9, rsi
    r9 = t19;

    // 0x18112f5af: mov rcx, r9
    rcx = v4364;

    // 0x18112f5b2: shr rcx, 0x3c
    rcx = t20;

    // 0x18112f5b6: mov r13, r9
    r13 = v4364;

    // 0x18112f5b9: shr r13, 0x20
    r13 = t21;

    // 0x18112f5bd: shr r13, cl
    r13 = t22;

    // 0x18112f5c0: xor r13, r9
    r13 = t23;

    // 0x18112f5c3: imul r13, rsi
    r13 = t24;

    // 0x18112f5c7: xor rax, r13
    rax = t25;

    // 0x18112f5d4: xor rsi, rax
    rsi = t26;

    // 0x18112f5e8: mov r12, rdx
    r12 = v4291;

    // 0x18112f5eb: xor r12, rax
    r12 = t27;

    // 0x18112f5ee: imul r12, rax
    r12 = t28;

    // 0x18112f5f2: mov rcx, r12
    rcx = v4442;

    // 0x18112f5f5: shr rcx, 0x3c
    rcx = t29;

    // 0x18112f5f9: mov r9, r12
    r9 = v4442;

    // 0x18112f5fc: shr r9, 0x20
    r9 = t30;

    // 0x18112f600: shr r9, cl
    r9 = t31;

    // 0x18112f603: xor r9, r12
    r9 = t32;

    // 0x18112f606: imul r9, rax
    r9 = t33;

    // 0x18112f60a: xor r9, r13
    r9 = t34;

    // 0x18112f617: xor rax, r9
    rax = t35;

    // 0x18112f61a: mov r9, rdx
    r9 = v4291;

    // 0x18112f61d: xor r9, rdi
    r9 = t36;

    // 0x18112f620: imul r9, rdi
    r9 = t37;

    // 0x18112f624: mov rcx, r9
    rcx = v4507;

    // 0x18112f627: shr rcx, 0x3c
    rcx = t38;

    // 0x18112f62b: mov r12, r9
    r12 = v4507;

    // 0x18112f62e: shr r12, 0x20
    r12 = t39;

    // 0x18112f632: shr r12, cl
    r12 = t40;

    // 0x18112f635: or rax, rsi
    rax = t41;

    // 0x18112f638: xor r12, r9
    r12 = t42;

    // 0x18112f63b: imul r12, rdi
    r12 = t43;

    // 0x18112f63f: xor r12, r13
    r12 = t44;

    // 0x18112f64c: xor rcx, r12
    rcx = t45;

    // 0x18112f66d: mov r11, qword ptr [rbp - 0xb8]
    r11 = v2901;

    // 0x18112f67b: sub r8, qword ptr [rbp - 0x28]
    r8 = v3565;

    // 0x18112f689: add r9, r8
    r9 = v4648;

    // 0x18112f690: mov rdi, r8
    rdi = v4640;

    // 0x18112f693: sub rdi, r9
    rdi = v4662;

    // 0x18112f69d: mov r10, r9
    r10 = v4658;

    // 0x18112f6aa: add r9, rdi
    r9 = v4685;

    // 0x18112f6ad: mov rdi, qword ptr [rbp - 0x40]
    rdi = v4006;

    // 0x18112f6e1: mov rdi, r9
    rdi = v4756;

    // 0x18112f6e6: or rcx, rax
    rcx = t46;

    // 0x18112f6e9: sete sil
    rsi = t47;

    // 0x18112f6ed: mov r9, rsi
    r9 = v4776;

    // 0x18112f701: xor rdx, rsi
    rdx = t48;

    // 0x18112f704: imul rdx, rsi
    rdx = t49;

    // 0x18112f708: mov rcx, rdx
    rcx = v4800;

    // 0x18112f70b: shr rcx, 0x3c
    rcx = t50;

    // 0x18112f70f: mov rax, rdx
    rax = v4800;

    // 0x18112f712: shr rax, 0x20
    rax = t51;

    // 0x18112f716: shr rax, cl
    rax = t52;

    // 0x18112f719: xor rax, rdx
    rax = t53;

    // 0x18112f71c: imul rax, rsi
    rax = t54;

    // 0x18112f720: xor rax, r13
    rax = t55;

    // 0x18112f723: add rax, r8
    rax = v4840;

    // 0x18112f726: sub rax, r10
    rax = v4847;

    // 0x18112f729: mov r15, r10
    r15 = v4683;

    // 0x18112f733: sub rax, rdi
    rax = v4855;

    // 0x18112f736: mov r13, rdi
    r13 = v4760;

    // 0x18112f747: mov r10, qword ptr [rbp - 0x48]
    r10 = v2956;

    // 0x18112f74b: mov rsi, r10
    rsi = v4899;

    // 0x18112f74e: xor rsi, rdx
    rsi = t56;

    // 0x18112f751: imul rsi, rdx
    rsi = t57;

    // 0x18112f755: mov rcx, rsi
    rcx = v4910;

    // 0x18112f758: shr rcx, 0x3c
    rcx = t58;

    // 0x18112f75c: mov rdi, rsi
    rdi = v4910;

    // 0x18112f75f: shr rdi, 0x20
    rdi = t59;

    // 0x18112f763: shr rdi, cl
    rdi = t60;

    // 0x18112f770: add rcx, rax
    rcx = t61;

    // 0x18112f773: mov r12, rcx
    r12 = v4941;

    // 0x18112f776: xor rdi, rsi
    rdi = t62;

    // 0x18112f779: imul rdi, rdx
    rdi = t63;

    // 0x18112f787: mov rdx, r10
    rdx = v4899;

    // 0x18112f78a: mov r14, r10
    r14 = v4899;

    // 0x18112f78d: xor rdx, rax
    rdx = t64;

    // 0x18112f790: imul rdx, rax
    rdx = t65;

    // 0x18112f794: mov rcx, rdx
    rcx = v4975;

    // 0x18112f797: shr rcx, 0x3c
    rcx = t66;

    // 0x18112f79b: mov rsi, rdx
    rsi = v4975;

    // 0x18112f79e: shr rsi, 0x20
    rsi = t67;

    // 0x18112f7a2: shr rsi, cl
    rsi = t68;

    // 0x18112f7a5: xor rsi, rdx
    rsi = t69;

    // 0x18112f7a8: imul rsi, rax
    rsi = t70;

    // 0x18112f7ac: mov eax, r9d
    rax = t71;

    // 0x18112f7ba: mov r11, r12
    r11 = v5036;

    // 0x18112f7c1: xor rsi, rdi
    rsi = t72;

    // 0x18112f7d4: sete r10b
    r10 = t73;

    // 0x18112f7e6: mov rdx, r14
    rdx = v4966;

    // 0x18112f7e9: xor rdx, rax
    rdx = t74;

    // 0x18112f7ec: imul rdx, rax
    rdx = t75;

    // 0x18112f7f0: mov rcx, rdx
    rcx = v5094;

    // 0x18112f7f3: shr rcx, 0x3c
    rcx = t76;

    // 0x18112f7f7: mov rsi, rdx
    rsi = v5094;

    // 0x18112f7fa: shr rsi, 0x20
    rsi = t77;

    // 0x18112f7fe: shr rsi, cl
    rsi = t78;

    // 0x18112f801: xor rsi, rdx
    rsi = t79;

    // 0x18112f804: imul rsi, rax
    rsi = t80;

    // 0x18112f808: xor rsi, rdi
    rsi = t81;

    // 0x18112f81b: sete r12b
    r12 = t82;

    // 0x18112f82d: mov rdx, r14
    rdx = v4966;

    // 0x18112f830: xor rdx, rax
    rdx = t83;

    // 0x18112f833: imul rdx, rax
    rdx = t84;

    // 0x18112f837: mov rcx, rdx
    rcx = v5175;

    // 0x18112f83a: shr rcx, 0x3c
    rcx = t85;

    // 0x18112f83e: mov rsi, rdx
    rsi = v5175;

    // 0x18112f841: shr rsi, 0x20
    rsi = t86;

    // 0x18112f845: shr rsi, cl
    rsi = t87;

    // 0x18112f848: xor rsi, rdx
    rsi = t88;

    // 0x18112f84b: imul rsi, rax
    rsi = t89;

    // 0x18112f84f: xor rsi, rdi
    rsi = t90;

    // 0x18112f862: sete r9b
    r9 = t91;

    // 0x18112f86a: and r12d, r10d
    r12 = t92;

    // 0x18112f877: mov rdx, r14
    rdx = v4966;

    // 0x18112f87a: xor rdx, rax
    rdx = t93;

    // 0x18112f87d: imul rdx, rax
    rdx = t94;

    // 0x18112f881: mov rcx, rdx
    rcx = v5264;

    // 0x18112f884: shr rcx, 0x3c
    rcx = t95;

    // 0x18112f888: mov rsi, rdx
    rsi = v5264;

    // 0x18112f88b: shr rsi, 0x20
    rsi = t96;

    // 0x18112f88f: shr rsi, cl
    rsi = t97;

    // 0x18112f892: and r9d, r12d
    r9 = t98;

    // 0x18112f895: xor rsi, rdx
    rsi = t99;

    // 0x18112f898: imul rsi, rax
    rsi = t100;

    // 0x18112f89c: xor rsi, rdi
    rsi = t101;

    // 0x18112f89f: add rsi, r8
    rsi = v5312;

    // 0x18112f8a2: sub rsi, r15
    rsi = v5319;

    // 0x18112f8a5: sub rsi, r13
    rsi = v5327;

    // 0x18112f8a8: sub rsi, r11
    rsi = v5335;

    // 0x18112f8b5: add rax, rsi
    rax = t102;

    // 0x18112f8cb: mov r14, qword ptr [rbp - 0x10]
    r14 = v3013;

    // 0x18112f8cf: mov rcx, r14
    rcx = v5394;

    // 0x18112f8d2: shr rcx, 0x34
    rcx = t103;

    // 0x18112f8d6: mov r10, r14
    r10 = v5394;

    // 0x18112f8d9: shr r10, 0x1a
    r10 = t104;

    // 0x18112f8dd: mov eax, r10d
    rax = t105;

    // 0x18112f8e5: and eax, esi
    rax = t106;

    // 0x18112f8e7: mov edx, r14d
    rdx = t107;

    // 0x18112f8ea: and edx, esi
    rdx = t108;

    // 0x18112f8ec: mov edi, r14d
    rdi = t109;

    // 0x18112f8ef: mov r15, qword ptr [rbp - 0x38]
    r15 = v3154;

    // 0x18112f8f3: sub edi, r15d
    rdi = t109;

    // 0x18112f8f6: and edi, esi
    rdi = t110;

    // 0x18112f90e: add r10d, edx
    r10 = t111;

    // 0x18112f911: mov r8d, r10d
    r8 = t111;

    // 0x18112f914: and r8d, r9d
    r8 = t112;

    // 0x18112f931: sub ecx, ebx
    rcx = t113;

    // 0x18112f933: add ecx, eax
    rcx = t113;

    // 0x18112f935: mov edx, ecx
    rdx = t113;

    // 0x18112f937: shr edx, 0xb
    rdx = t114;

    // 0x18112f93a: and edx, 1
    rdx = t115;

    // 0x18112f93d: shr r14, 0x3f
    r14 = t116;

    // 0x18112f941: mov r11, qword ptr [rbp - 0x58]
    r11 = v4244;

    // 0x18112f945: xor r11b, r14b
    r11 = t117;

    // 0x18112f948: mov eax, r14d
    rax = t118;

    // 0x18112f94b: xor al, dl
    rax = t119;

    // 0x18112f94d: and al, r11b
    rax = t120;

    // 0x18112f950: xor al, dl
    rax = t121;

    // 0x18112f952: shl r10, 0x1a
    r10 = t122;

    // 0x18112f956: or rdi, r10
    rdi = t123;

    // 0x18112f959: shl rcx, 0x34
    rcx = t124;

    // 0x18112f967: and rdi, rdx
    rdi = t125;

    // 0x18112f96a: or rdi, rcx
    rdi = t126;

    // 0x18112f977: mov rsi, rdi
    rsi = v5659;

    // 0x18112f97a: xor rsi, rdx
    rsi = t127;

    // 0x18112f97d: imul rsi, rdx
    rsi = t128;

    // 0x18112f981: mov rcx, rsi
    rcx = v5677;

    // 0x18112f984: shr rcx, 0x3c
    rcx = t129;

    // 0x18112f988: mov r10, rsi
    r10 = v5677;

    // 0x18112f98b: shr r10, 0x20
    r10 = t130;

    // 0x18112f98f: shr r10, cl
    r10 = t131;

    // 0x18112f992: xor r10, rsi
    r10 = t132;

    // 0x18112f99f: mov r9, rdi
    r9 = v5659;

    // 0x18112f9a2: xor r9, r8
    r9 = t133;

    // 0x18112f9a5: imul r9, r8
    r9 = t134;

    // 0x18112f9a9: mov rcx, r9
    rcx = v5724;

    // 0x18112f9ac: shr rcx, 0x3c
    rcx = t135;

    // 0x18112f9b0: mov rsi, r9
    rsi = v5724;

    // 0x18112f9b3: shr rsi, 0x20
    rsi = t136;

    // 0x18112f9b7: shr rsi, cl
    rsi = t137;

    // 0x18112f9ba: imul r10, rdx
    r10 = t138;

    // 0x18112f9be: xor rsi, r9
    rsi = t139;

    // 0x18112f9c1: imul rsi, r8
    rsi = t140;

    // 0x18112f9c5: xor rsi, r10
    rsi = t141;

    // 0x18112f9d2: mov r8, rdi
    r8 = v5659;

    // 0x18112f9d5: xor r8, rdx
    r8 = t142;

    // 0x18112f9d8: imul r8, rdx
    r8 = t143;

    // 0x18112f9dc: mov rcx, r8
    rcx = v5786;

    // 0x18112f9df: shr rcx, 0x3c
    rcx = t144;

    // 0x18112f9e3: mov r9, r8
    r9 = v5786;

    // 0x18112f9e6: shr r9, 0x20
    r9 = t145;

    // 0x18112f9ea: shr r9, cl
    r9 = t146;

    // 0x18112f9f7: xor rcx, rsi
    rcx = t147;

    // 0x18112f9fa: xor r9, r8
    r9 = t148;

    // 0x18112f9fd: imul r9, rdx
    r9 = t149;

    // 0x18112fa01: xor r9, r10
    r9 = t150;

    // 0x18112fa0e: xor rdx, r9
    rdx = t151;

    // 0x18112fa11: or rdx, rcx
    rdx = t152;

    // 0x18112fa1e: xor rdi, rsi
    rdi = t153;

    // 0x18112fa21: imul rdi, rsi
    rdi = t154;

    // 0x18112fa25: mov rcx, rdi
    rcx = v5867;

    // 0x18112fa28: shr rcx, 0x3c
    rcx = t155;

    // 0x18112fa2c: mov r8, rdi
    r8 = v5867;

    // 0x18112fa2f: shr r8, 0x20
    r8 = t156;

    // 0x18112fa33: shr r8, cl
    r8 = t157;

    // 0x18112fa36: xor r8, rdi
    r8 = t158;

    // 0x18112fa39: imul r8, rsi
    r8 = t159;

    // 0x18112fa3d: xor r8, r10
    r8 = t160;

    // 0x18112fa4a: xor rcx, r8
    rcx = t161;

    // 0x18112fa4d: or rcx, rdx
    rcx = t162;

    // 0x18112fa50: not al
    rax = t163;

    // 0x18112fa52: setne cl
    rcx = t164;

    // 0x18112fa55: and cl, al
    rcx = t165;

    // 0x18112fa57: xor r14b, cl
    r14 = t166;

    // 0x18112fa5a: and r14b, r11b
    r14 = t167;

    // 0x18112fa73: mov rax, rdx
    rax = v5957;

    // 0x18112fa7a: mov r9, qword ptr [rbp - 0x50]
    r9 = v3984;

    // 0x18112fa81: xor r14b, cl
    r14 = t168;

    // 0x18112fa88: mov rdi, rdx
    rdi = v5957;

    // 0x18112fac6: mov r14, qword ptr [rbp - 0x40]
    r14 = v4006;

    // 0x18112fb27: mov rax, qword ptr [rbp - 0x38]
    rax = v3154;

    // 0x18112fb3b: mov rdi, qword ptr [rbp - 0x58]
    rdi = v5957;

    // 0x18112fb57: mov r14, qword ptr [rbp - 0x50]
    r14 = v3984;

    // 0x18112fb7b: or rdx, r15
    rdx = v6408;

    // 0x18112fb92: or rdx, r9
    rdx = v6430;

    // 0x18112fb9f: mov r9, rdx
    r9 = v6446;

    // 0x18112fba2: xor r9, rax
    r9 = v6453;

    // 0x18112fba9: mov rcx, r9
    rcx = v6464;

    // 0x18112fbb0: mov r8, r9
    r8 = v6464;

    // 0x18112fbc4: mov r11, rdx
    r11 = v6446;

    // 0x18112fbc7: xor r11, r10
    r11 = v6493;

    // 0x18112fbce: mov rcx, r11
    rcx = v6504;

    // 0x18112fbd5: mov rbx, r11
    rbx = v6504;

    // 0x18112fc07: mov r10, rdx
    r10 = v6446;

    // 0x18112fc0a: xor r10, r9
    r10 = v6571;

    // 0x18112fc11: mov rcx, r10
    rcx = v6582;

    // 0x18112fc18: mov r11, r10
    r11 = v6582;

    // 0x18112fc46: xor rdx, rax
    rdx = v6645;

    // 0x18112fc4d: mov rcx, rdx
    rcx = v6654;

    // 0x18112fc54: mov r10, rdx
    r10 = v6654;

    // 0x18112fc93: or r14b, byte ptr [rbp - 0x10]
    r14 = t169;

    // 0x18112fc97: mov rcx, qword ptr [rbp - 0x20]
    rcx = v5036;

    // 0x18112fc9b: add rcx, qword ptr [rbp - 0x80]
    rcx = v4760;

    // 0x18112fc9f: mov rax, qword ptr [rbp - 0x98]
    rax = v4664;

    // 0x18112fca6: sub rax, rcx
    rax = v6775;

    // 0x18112fca9: mov rdi, rcx
    rdi = v6767;

    // 0x18112fcac: mov r8, qword ptr [rbp - 0x78]
    r8 = v5379;

    // 0x18112fcb0: sub rax, r8
    rax = v6777;

    // 0x18112fcbd: add rax, rcx
    rax = v6797;

    // 0x18112fcc0: mov rdx, rax
    rdx = v6799;

    // 0x18112fcc3: mov rax, qword ptr [rbp - 0x68]
    rax = v3520;

    // 0x18112fcc7: add rax, qword ptr [rbp - 0x120]
    rax = v2792;

    // 0x18112fcce: add rax, qword ptr [rbp - 0x28]
    rax = v6811;

    // 0x18112fcd2: add rax, qword ptr [rbp - 0x88]
    rax = v6819;

    // 0x18112fcd9: add rax, rdi
    rax = v6827;

    // 0x18112fcdc: add rax, r8
    rax = v6835;

    // 0x18112fcdf: movzx ecx, r14b
    rcx = t170;

    // 0x18112fced: mov rdi, rcx
    rdi = v6855;

    // 0x18112fcfd: add rax, rdx
    rax = v6870;

    // 0x18112fd14: mov rax, qword ptr [rbp - 0x60]
    rax = v4622;

    // 0x18112fd1d: mov rcx, rax
    rcx = v6931;

    // 0x18112fd20: mov r10, rax
    r10 = v6931;

    // 0x18112fd27: mov r9, qword ptr [rbp - 0xb0]
    r9 = v5361;

    // 0x18112fd2e: or rcx, r9
    rcx = v6953;

    // 0x18112fd31: or rcx, rdi
    rcx = v6866;

    // 0x18112fd34: mov r11, rdi
    r11 = v6866;

    // 0x18112fd3f: mov rdi, qword ptr [rbp - 0x30]
    rdi = v2805;

    // 0x18112fd4d: imul rax, rdi
    rax = t171;

    // 0x18112fd55: mov rbx, rax
    rbx = v7001;

    // 0x18112fd62: mov r8, qword ptr [rbp - 0x48]
    r8 = v2956;

    // 0x18112fd66: mov rsi, r8
    rsi = v7009;

    // 0x18112fd69: xor rsi, rax
    rsi = t172;

    // 0x18112fd6c: imul rsi, rax
    rsi = t173;

    // 0x18112fd70: mov rcx, rsi
    rcx = v7020;

    // 0x18112fd73: shr rcx, 0x3c
    rcx = t174;

    // 0x18112fd77: mov rdx, rsi
    rdx = v7020;

    // 0x18112fd7a: shr rdx, 0x20
    rdx = t175;

    // 0x18112fd7e: shr rdx, cl
    rdx = t176;

    // 0x18112fd81: add rbx, rdi
    rbx = v6993;

    // 0x18112fd95: xor r8, rdi
    r8 = t177;

    // 0x18112fd98: imul r8, rdi
    r8 = t178;

    // 0x18112fd9c: mov rcx, r8
    rcx = v7077;

    // 0x18112fd9f: shr rcx, 0x3c
    rcx = t179;

    // 0x18112fda3: mov rbx, r8
    rbx = v7077;

    // 0x18112fda6: shr rbx, 0x20
    rbx = t180;

    // 0x18112fdaa: shr rbx, cl
    rbx = t181;

    // 0x18112fdad: xor rdx, rsi
    rdx = t182;

    // 0x18112fdb0: imul rdx, rax
    rdx = t183;

    // 0x18112fdb4: xor rbx, r8
    rbx = t184;

    // 0x18112fdb7: imul rbx, rdi
    rbx = t185;

    // 0x18112fdbb: xor rbx, rdx
    rbx = t186;

    // 0x18112fdcc: xor rax, rbx
    rax = t187;

    // 0x18112fdcf: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v2818;

    // 0x18112fdd6: sub rax, rdi
    rax = t188;

    // 0x18112fde3: add rcx, rax
    rcx = t189;

    // 0x18112fde6: mov rax, r10
    rax = v6940;

    // 0x18112fe09: add rax, rdi
    rax = v7155;

    // 0x18112fe0c: imul rdi, rsi
    rdi = t190;

    // 0x18112fe10: add rcx, rdx
    rcx = v7167;

    // 0x18112fe13: add rdi, rdx
    rdi = v7201;

    // 0x18112fe1a: add rax, rcx
    rax = v7193;

    // 0x18112fe1d: sub rdi, rcx
    rdi = v7213;

    // 0x18112fe24: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v4262;

    // 0x18112fe31: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v3206;

    // 0x18112fe3c: add rdx, qword ptr [rbp - 0x100]
    rdx = v3180;

    // 0x18112fe4a: add rdi, rax
    rdi = v7225;

    // 0x18112fe54: mov r14, qword ptr [rbp - 0xa8]
    r14 = v2833;

    // 0x18112fe5b: sub r14, rdx
    r14 = v7316;

    // 0x18112fe5e: mov rax, qword ptr [rbp - 0x118]
    rax = v3498;

    // 0x18112fe6a: or rcx, qword ptr [rbp - 0xf8]
    rcx = v7335;

    // 0x18112fe78: mov r12, r14
    r12 = v7318;

    // 0x18112fe7b: imul r12, rcx
    r12 = v7355;

    // 0x18112fe7f: add rdx, r12
    rdx = v7357;

    // 0x18112fe8b: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v3000;

    // 0x18112fe92: mov ecx, edi
    rcx = t191;

    // 0x18112fe94: and ecx, edx
    rcx = t192;

    // 0x18112fe96: add ecx, ecx
    rcx = t193;

    // 0x18112fe98: lea esi, [rdi + rdx]
    rsi = t194;

    // 0x18112fea0: and esi, ebx
    rsi = t195;

    // 0x18112fea2: neg ecx
    rcx = t196;

    // 0x18112fea4: lea r15d, [rdi + rcx]
    r15 = t197;

    // 0x18112fea8: add r15d, 0x2d30ee
    r15 = t198;

    // 0x18112feaf: and r15d, ebx
    r15 = t199;

    // 0x18112feb8: mov rcx, rdi
    rcx = v7382;

    // 0x18112febb: shr rcx, 0x1a
    rcx = t200;

    // 0x18112febf: mov r8, rcx
    r8 = v7450;

    // 0x18112fec6: mov rax, rdi
    rax = v7382;

    // 0x18112fec9: mov r13, rdi
    r13 = v7382;

    // 0x18112fecc: shr rax, 0x19
    rax = t201;

    // 0x18112fed4: mov ecx, eax
    rcx = t202;

    // 0x18112fed6: and ecx, 0x25d60c4
    rcx = t203;

    // 0x18112fee0: setb dil
    rdi = t204;

    // 0x18112fee9: seta dl
    rdx = t205;

    // 0x18112feec: lea r10d, [rdi + r8]
    r10 = t206;

    // 0x18112fef6: lea r9d, [r10 + r8]
    r9 = t207;

    // 0x18112fefa: mov esi, r9d
    rsi = t207;

    // 0x18112fefd: sub r9d, ecx
    r9 = t208;

    // 0x18112ff00: sub r9d, edx
    r9 = t209;

    // 0x18112ff03: mov ebx, r9d
    rbx = t209;

    // 0x18112ff06: shl r9, 0x1a
    r9 = t210;

    // 0x18112ff0a: or r15, r9
    r15 = t211;

    // 0x18112ff0d: and esi, r11d
    rsi = t212;

    // 0x18112ff10: and ebx, r11d
    rbx = t213;

    // 0x18112ff13: mov rax, r13
    rax = v7472;

    // 0x18112ff16: shr rax, 0x34
    rax = t214;

    // 0x18112ff21: mov r9, r13
    r9 = v7472;

    // 0x18112ff24: shr r9, 0x33
    r9 = t215;

    // 0x18112ff2f: and r9d, 0xc8e
    r9 = t216;

    // 0x18112ff40: sete r11b
    r11 = t217;

    // 0x18112ff44: and r11d, edi
    r11 = t218;

    // 0x18112ff4c: setb dil
    rdi = t219;

    // 0x18112ff50: or edi, r11d
    rdi = t220;

    // 0x18112ff53: or ecx, edx
    rcx = t221;

    // 0x18112ff55: neg ecx
    rcx = t222;

    // 0x18112ff60: sete r8b
    r8 = t223;

    // 0x18112ff64: and r8d, edx
    r8 = t224;

    // 0x18112ff6b: seta cl
    rcx = t225;

    // 0x18112ff6e: or ecx, r8d
    rcx = t226;

    // 0x18112ff71: or ecx, r9d
    rcx = t227;

    // 0x18112ff74: add edi, eax
    rdi = t228;

    // 0x18112ff76: sub edi, ecx
    rdi = t229;

    // 0x18112ff78: add edi, 0x647
    rdi = t230;

    // 0x18112ff7e: shl rdi, 0x34
    rdi = t231;

    // 0x18112ff8c: and r15, rcx
    r15 = t232;

    // 0x18112ff8f: or r15, rdi
    r15 = t233;

    // 0x18112ff99: mov rcx, r14
    rcx = v7318;

    // 0x18112ff9c: sub rcx, r12
    rcx = t234;

    // 0x18112ff9f: mov r14, r15
    r14 = v7811;

    // 0x18112ffa2: mov rsi, qword ptr [rbp - 0x30]
    rsi = v7361;

    // 0x18112ffa6: sub r14, rsi
    r14 = t235;

    // 0x18112ffa9: mov r13, r14
    r13 = v7843;

    // 0x18112ffb1: sub rcx, r13
    rcx = v7831;

    // 0x18112ffbe: add r12, rcx
    r12 = t236;

    // 0x18112ffcb: xor rax, qword ptr [rbp - 0x10]
    rax = t237;

    // 0x18112ffd9: add r9, rax
    r9 = t238;

    // 0x18112ffdc: mov ecx, r9d
    rcx = t239;

    // 0x18112ffdf: mov rax, qword ptr [rbp - 0xc8]
    rax = v3000;

    // 0x18112ffe6: and ecx, eax
    rcx = t240;

    // 0x18112ffe8: add ecx, ecx
    rcx = t241;

    // 0x18112ffea: lea edi, [r9 + rax]
    rdi = t242;

    // 0x18112ffee: mov edx, edi
    rdx = t242;

    // 0x18112fff0: sub edi, ecx
    rdi = t243;

    // 0x18112fff2: mov rcx, r9
    rcx = v7886;

    // 0x18112fff5: shr rcx, 0x19
    rcx = t244;

    // 0x18112fff9: and ecx, dword ptr [rbp - 0x20]
    rcx = t245;

    // 0x181130001: lea rax, [rsi + r13]
    rax = v7841;

    // 0x181130009: add r13, r12
    r13 = v7947;

    // 0x18113000c: sub r14, r13
    r14 = v7843;

    // 0x18113000f: mov rax, r14
    rax = v7972;

    // 0x18113001b: mov r8d, r9d
    r8 = t246;

    // 0x181130023: and r8d, ebx
    r8 = t247;

    // 0x181130026: and edx, ebx
    rdx = t248;

    // 0x181130028: and edi, ebx
    rdi = t249;

    // 0x18113002a: mov rsi, r9
    rsi = v7886;

    // 0x18113002d: shr rsi, 0x1a
    rsi = t250;

    // 0x181130031: mov r10d, esi
    r10 = t251;

    // 0x181130034: and r10d, ebx
    r10 = t252;

    // 0x18113003d: mov rax, qword ptr [rbp - 0x80]
    rax = v7450;

    // 0x181130041: add esi, eax
    rsi = t253;

    // 0x181130048: seta bl
    rbx = t254;

    // 0x181130050: seta r11b
    r11 = t255;

    // 0x181130054: add esi, ebx
    rsi = t256;

    // 0x181130056: mov r8d, esi
    r8 = t256;

    // 0x181130059: and r8d, r15d
    r8 = t257;

    // 0x18113005c: sub esi, ecx
    rsi = t258;

    // 0x18113005e: sub esi, r11d
    rsi = t259;

    // 0x181130061: and r15d, esi
    r15 = t260;

    // 0x181130064: shl rsi, 0x1a
    rsi = t261;

    // 0x181130068: or rdi, rsi
    rdi = t262;

    // 0x18113006b: mov rdx, r9
    rdx = v7886;

    // 0x18113006e: shr r9, 0x33
    r9 = t263;

    // 0x181130072: and r9d, dword ptr [rbp - 0x88]
    r9 = t264;

    // 0x181130079: shr rdx, 0x34
    rdx = t265;

    // 0x181130082: seta sil
    rsi = t266;

    // 0x181130086: add eax, ebx
    rax = t267;

    // 0x181130090: sete r10b
    r10 = t268;

    // 0x181130094: and r10d, ebx
    r10 = t269;

    // 0x181130097: or r10d, esi
    r10 = t270;

    // 0x18113009f: seta sil
    rsi = t271;

    // 0x1811300a3: add ecx, r11d
    rcx = t272;

    // 0x1811300a6: neg ecx
    rcx = t273;

    // 0x1811300b0: sete bl
    rbx = t274;

    // 0x1811300b3: and ebx, r11d
    rbx = t275;

    // 0x1811300b6: or ebx, esi
    rbx = t276;

    // 0x1811300b8: add ebx, r9d
    rbx = t277;

    // 0x1811300bb: add edx, dword ptr [rbp - 0x90]
    rdx = t278;

    // 0x1811300c1: add edx, r10d
    rdx = t279;

    // 0x1811300c4: sub edx, ebx
    rdx = t280;

    // 0x1811300d0: and rdi, rcx
    rdi = t281;

    // 0x1811300d3: sub rdi, r13
    rdi = v8339;

    // 0x1811300d6: sub rdi, qword ptr [rbp - 0x30]
    rdi = t282;

    // 0x1811300da: shl rdx, 0x34
    rdx = t283;

    // 0x1811300de: add rdi, rdx
    rdi = t284;

    // 0x1811300e1: add r12, qword ptr [rbp - 0x20]
    r12 = v7951;

    // 0x1811300e5: mov rax, qword ptr [rbp - 0x78]
    rax = v7982;

    // 0x1811300e9: sub rdi, rax
    rdi = v8369;

    // 0x1811300ec: sub r14, rax
    r14 = v7972;

    // 0x1811300ef: add r12, rax
    r12 = v8377;

    // 0x1811300fa: sub r14, rdi
    r14 = v8395;

    // 0x1811300fd: add r12, rdi
    r12 = v8403;

    // 0x181130100: mov r11, qword ptr [rbp - 0x28]
    r11 = v6866;

    // 0x181130108: add r12, r14
    r12 = v8423;

    // 0x18113010b: mov rax, qword ptr [rbp - 0x100]
    rax = v3180;

    // 0x181130115: mov r8, qword ptr [rbp - 0xf0]
    r8 = v3206;

    // 0x181130120: or r8, rax
    r8 = v8447;

    // 0x181130129: mov rax, rdx
    rax = v8470;

    // 0x18113013a: mov rdi, r8
    rdi = v8463;

    // 0x18113013d: lea rcx, [rsi + r8]
    rcx = v8491;

    // 0x181130144: mov rax, r8
    rax = v8502;

    // 0x181130147: mov r8, rcx
    r8 = v8500;

    // 0x18113014a: sub rcx, rax
    rcx = v8500;

    // 0x181130170: mov r15, qword ptr [rbp - 0xe8]
    r15 = v2673;

    // 0x181130177: mov rdx, qword ptr [rbp - 0x68]
    rdx = v6878;

    // 0x18113017e: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v7049;

    // 0x181130189: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v7297;

    // 0x1811301b0: or rax, rcx
    rax = v8655;

    // 0x1811301bd: mov r10, qword ptr [rbp - 0xe0]
    r10 = v4262;

    // 0x1811301d4: mov r8, qword ptr [rbp - 0x138]
    r8 = v2846;

    // 0x1811301db: sub r8, rax
    r8 = t285;

    // 0x1811301de: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v7337;

    // 0x1811301e5: imul rdx, r8
    rdx = v8715;

    // 0x1811301e9: add rax, rdx
    rax = t286;

    // 0x1811301ec: mov rdi, rdx
    rdi = v8725;

    // 0x1811301ef: mov rdx, qword ptr [rbp - 0x110]
    rdx = v2831;

    // 0x1811301f6: sub rdx, rax
    rdx = t287;

    // 0x1811301f9: add rcx, rdx
    rcx = t288;

    // 0x1811301fc: mov rsi, rcx
    rsi = v8749;

    // 0x1811301ff: mov r13, qword ptr [rbp - 0x60]
    r13 = v4622;

    // 0x181130207: add rdi, rsi
    rdi = v8737;

    // 0x18113020a: sub r8, rdi
    r8 = t289;

    // 0x181130217: xor rdi, qword ptr [rbp - 0x10]
    rdi = t290;

    // 0x18113021b: mov r9, qword ptr [rbp - 0x18]
    r9 = v4738;

    // 0x181130227: sub rcx, rdx
    rcx = v8749;

    // 0x18113022a: add rdx, rax
    rdx = v8729;

    // 0x18113022d: sub rdi, rax
    rdi = t291;

    // 0x181130230: sub rdi, rsi
    rdi = v8814;

    // 0x181130233: sub rdi, r8
    rdi = v8822;

    // 0x181130236: mov rax, rcx
    rax = v8798;

    // 0x181130239: mov r12, qword ptr [rbp - 0x70]
    r12 = v5018;

    // 0x181130241: sub rdi, rax
    rdi = v8830;

    // 0x18113024e: add rsi, rdi
    rsi = t292;

    // 0x181130251: add rdx, rax
    rdx = v8806;

    // 0x181130254: sub rcx, rax
    rcx = v8798;

    // 0x181130257: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v5361;

    // 0x181130262: add rdx, rsi
    rdx = v8864;

    // 0x181130265: sub rcx, rsi
    rcx = v8872;

    // 0x181130268: mov rsi, r11
    rsi = v8431;

    // 0x18113026f: add rcx, rdx
    rcx = v8886;

    // 0x181130279: mov al, byte ptr [rbp - 1]
    rax = t293;

    // 0x18113027c: or al, byte ptr [rbp - 3]
    rax = t294;

    // 0x18113027f: or al, byte ptr [rbp - 2]
    rax = t295;

    // 0x181130285: or cl, al
    rcx = t296;

    // 0x181130287: movzx eax, cl
    rax = t297;

    // 0x18113028d: mov rcx, qword ptr [rbp - 0x98]
    rcx = v7811;

    // 0x181130294: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v3000;

    // 0x18113029b: sub rcx, rdx
    rcx = t298;

    // 0x1811302a0: mov rbx, r11
    rbx = v8431;

    // 0x1811302a7: add rax, rdx
    rax = v8965;

    // 0x1811302b1: mov rsi, qword ptr [rbp - 0x108]
    rsi = v3026;

    // 0x1811302b8: mov r11, qword ptr [rbp - 0x48]
    r11 = v7271;

    // 0x1811302bf: mov rcx, rsi
    rcx = v9011;

    // 0x1811302c2: mov r14, qword ptr [rbp - 0xf8]
    r14 = v3677;

    // 0x1811302cd: add r11, rcx
    r11 = v9009;

    // 0x1811302ed: mov rdx, rax
    rdx = v9054;

    // 0x1811302f4: add rcx, rdx
    rcx = v9064;

    // 0x1811302f7: sub rsi, rcx
    rsi = v9011;

    // 0x1811302fe: sub rax, rdx
    rax = v9054;

    // 0x181130301: sub rax, rsi
    rax = v9088;

    // 0x181130304: mov r8, qword ptr [rbp - 0x58]
    r8 = v5957;

    // 0x18113030b: add r11, rdx
    r11 = v9027;

    // 0x18113030e: sub r8, rdx
    r8 = v9106;

    // 0x181130311: mov rcx, rax
    rcx = v9096;

    // 0x181130318: sub r8, rcx
    r8 = v9122;

    // 0x18113031b: sub r8, rsi
    r8 = v9136;

    // 0x18113031e: mov rdx, r11
    rdx = v9114;

    // 0x181130321: add rdx, rsi
    rdx = v9152;

    // 0x181130324: sub rax, rcx
    rax = v9096;

    // 0x181130327: add rdx, rcx
    rdx = v9154;

    // 0x18113032e: mov r15, rdi
    r15 = v8880;

    // 0x181130331: sub rax, r8
    rax = v9162;

    // 0x181130334: add rdx, r8
    rdx = v9170;

    // 0x18113033b: mov r11, rbx
    r11 = v8982;

    // 0x18113033e: add rdx, rax
    rdx = v9192;

    // 0x181130341: mov r12, qword ptr [rbp - 0xe8]
    r12 = v2673;

    // 0x18113035a: mov rax, qword ptr [rbp - 0x148]
    rax = v3028;

    // 0x181130361: imul rsi, rax
    rsi = t299;

    // 0x18113036a: add rsi, rax
    rsi = v9229;

    // 0x181130377: mov rax, qword ptr [rbp - 0x150]
    rax = v3054;

    // 0x18113038c: mov rbx, rax
    rbx = v9249;

    // 0x181130392: mov rcx, rax
    rcx = v9259;

    // 0x181130395: add rdx, r8
    rdx = v9251;

    // 0x181130398: mov rax, qword ptr [rbp - 0x158]
    rax = v3041;

    // 0x1811303a3: add rdi, rdx
    rdi = v9266;

    // 0x1811303b0: mov r9, r10
    r9 = v8694;

    // 0x1811303c3: movabs r13, 0xc8113a5207a72e7b
    r13 = 0xc8113a5207a72e7b;

    // 0x1811303cd: mov r10, r13
    r10 = v9309;

    // 0x1811303d3: add rcx, rdx
    rcx = v9301;

    // 0x1811303e1: add rdx, rbx
    rdx = v9257;

    // 0x1811303e7: sub rdx, rcx
    rdx = v9345;

    // 0x1811303ea: sbb r10, rdi
    r10 = v9353;

    // 0x1811303ed: mov rax, qword ptr [rbp - 0x128]
    rax = v4776;

    // 0x1811303f4: or eax, r9d
    rax = t300;

    // 0x1811303fd: mov rbx, qword ptr [rbp - 0x18]
    rbx = v4738;

    // 0x181130410: add rdx, r10
    rdx = v9417;

    // 0x181130413: add rcx, r8
    rcx = v9292;

    // 0x181130416: adc rdi, r13
    rdi = v9309;

    // 0x181130419: add rcx, rax
    rcx = v9434;

    // 0x18113041c: adc rdi, rdx
    rdi = v9442;

    // 0x181130451: mov r8, qword ptr [rbp - 0x118]
    r8 = v3498;

    // 0x18113045f: mov r9, qword ptr [rbp - 0x110]
    r9 = v2831;

    // 0x181130469: mov rcx, rax
    rcx = v9527;

    // 0x18113046c: mov rdi, qword ptr [rbp - 0x120]
    rdi = v2792;

    // 0x181130487: sub rax, rdx
    rax = v9527;

    // 0x18113049e: add rax, rdi
    rax = v9537;

    // 0x1811304a4: add rax, rdx
    rax = v9591;

    // 0x1811304b8: add rdx, rcx
    rdx = v9609;

    // 0x18113050d: imul r11, r8
    r11 = 0x0;

    // 0x18113051f: add rax, r10
    rax = v9704;

    // 0x181130526: sub r10, rax
    r10 = v9700;

    // 0x181130533: lea rcx, [r10 + rsi]
    rcx = v9726;

    // 0x181130537: imul rcx, qword ptr [rbp - 0x60]
    rcx = 0x0;

    // 0x18113053c: sub r10, rcx
    r10 = v9718;

    // 0x181130549: add rdx, r10
    rdx = v9742;

    // 0x181130553: imul rdx, rbx
    rdx = 0x0;

    // 0x181130557: sub r10, rdx
    r10 = v9734;

    // 0x181130564: add rdi, r10
    rdi = v9772;

    // 0x181130567: imul rdi, qword ptr [rbp - 0x70]
    rdi = 0x0;

    // 0x18113056c: sub r10, rdi
    r10 = v9764;

    // 0x181130579: add r8, r10
    r8 = v9794;

    // 0x18113057c: imul r8, r15
    r8 = 0x0;

    // 0x181130580: sub r10, r8
    r10 = v9786;

    // 0x181130583: add r10, rsi
    r10 = v9726;

    // 0x181130586: imul r10, qword ptr [rbp - 0x28]
    r10 = 0x0;

    // 0x18113058b: mov rsi, r11
    rsi = v9696;

    // 0x18113058e: add rsi, r9
    rsi = v9525;

    // 0x181130591: add rsi, rax
    rsi = v9830;

    // 0x181130594: add rsi, rcx
    rsi = v9838;

    // 0x181130597: add rsi, rdx
    rsi = v9846;

    // 0x18113059a: add rsi, rdi
    rsi = v9854;

    // 0x18113059d: add rsi, r8
    rsi = v9862;

    // 0x1811305a0: add rsi, r10
    rsi = v9870;

    // 0x1811305a3: add rsi, qword ptr [rbp - 0x68]
    rsi = 0x8b0aa9d28f2e482b;

    // 0x1811305bb: pop rbp
    rbp = v2057;
    rsp = 0x7fff001fee38;

    // 0x1803d00b4: mov rbp, qword ptr [r12 + 0x198]
    rbp = v9621;

    // 0x1803d00bc: mov rax, qword ptr [r12 + 0x170]
    rax = v9206;

    // 0x1803d9903: call 0x180390136
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0x99;
    *(uint64_t*)0x7fff001fee38 = 0x1803d9908;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t301;
    *(uint8_t*)0x7fff001fee4e = t302;
    *(uint8_t*)0x7fff001fee4d = t303;
    *(uint8_t*)0x7fff001fee4c = t304;
    *(uint8_t*)0x7fff001fee4b = t305;
    *(uint8_t*)0x7fff001fee4a = t306;
    *(uint8_t*)0x7fff001fee49 = t307;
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
    *(uint8_t*)0x7fff001fee7f = t308;
    *(uint8_t*)0x7fff001fee7e = t309;
    *(uint8_t*)0x7fff001fee7d = t310;
    *(uint8_t*)0x7fff001fee7c = t311;
    *(uint8_t*)0x7fff001fee7b = t312;
    *(uint8_t*)0x7fff001fee7a = t313;
    *(uint8_t*)0x7fff001fee79 = t314;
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
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t315;
    *(uint8_t*)0x7fff001fee26 = t316;
    *(uint8_t*)0x7fff001fee25 = t317;
    *(uint8_t*)0x7fff001fee24 = t318;
    *(uint8_t*)0x7fff001fee23 = t319;
    *(uint8_t*)0x7fff001fee22 = t320;
    *(uint8_t*)0x7fff001fee21 = t321;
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
    *(uint8_t*)0x7fff001feebf = t322;
    *(uint8_t*)0x7fff001feebe = t323;
    *(uint8_t*)0x7fff001feebd = t324;
    *(uint8_t*)0x7fff001feebc = t325;
    *(uint8_t*)0x7fff001feebb = t326;
    *(uint8_t*)0x7fff001feeba = t327;
    *(uint8_t*)0x7fff001feeb9 = t328;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t329;
    *(uint8_t*)0x7fff001feec6 = t330;
    *(uint8_t*)0x7fff001feec5 = t331;
    *(uint8_t*)0x7fff001feec4 = t332;
    *(uint8_t*)0x7fff001feec3 = t333;
    *(uint8_t*)0x7fff001feec2 = t334;
    *(uint8_t*)0x7fff001feec1 = t335;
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
    *(uint8_t*)0x7fff001feee7 = t336;
    *(uint8_t*)0x7fff001feee6 = t337;
    *(uint8_t*)0x7fff001feee5 = t338;
    *(uint8_t*)0x7fff001feee4 = t339;
    *(uint8_t*)0x7fff001feee3 = t340;
    *(uint8_t*)0x7fff001feee2 = t341;
    *(uint8_t*)0x7fff001feee1 = t342;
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
    *(uint8_t*)0x7fff001feeff = t343;
    *(uint8_t*)0x7fff001feefe = t344;
    *(uint8_t*)0x7fff001feefd = t345;
    *(uint8_t*)0x7fff001feefc = t346;
    *(uint8_t*)0x7fff001feefb = t347;
    *(uint8_t*)0x7fff001feefa = t348;
    *(uint8_t*)0x7fff001feef9 = t349;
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
    *(uint8_t*)0x7fff001fef0f = t350;
    *(uint8_t*)0x7fff001fef0e = t351;
    *(uint8_t*)0x7fff001fef0d = t352;
    *(uint8_t*)0x7fff001fef0c = t353;
    *(uint8_t*)0x7fff001fef0b = t354;
    *(uint8_t*)0x7fff001fef0a = t355;
    *(uint8_t*)0x7fff001fef09 = t356;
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
    *(uint8_t*)0x7fff001fef37 = t357;
    *(uint8_t*)0x7fff001fef36 = t358;
    *(uint8_t*)0x7fff001fef35 = t359;
    *(uint8_t*)0x7fff001fef34 = t360;
    *(uint8_t*)0x7fff001fef33 = t361;
    *(uint8_t*)0x7fff001fef32 = t362;
    *(uint8_t*)0x7fff001fef31 = t363;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = 0x600000000400;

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
    *(uint8_t*)0x7fff001fef67 = t364;
    *(uint8_t*)0x7fff001fef66 = t365;
    *(uint8_t*)0x7fff001fef65 = t366;
    *(uint8_t*)0x7fff001fef64 = t367;
    *(uint8_t*)0x7fff001fef63 = t368;
    *(uint8_t*)0x7fff001fef62 = t369;
    *(uint8_t*)0x7fff001fef61 = t370;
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
    *(uint8_t*)0x7fff001fef7f = t371;
    *(uint8_t*)0x7fff001fef7e = t372;
    *(uint8_t*)0x7fff001fef7d = t373;
    *(uint8_t*)0x7fff001fef7c = t374;
    *(uint8_t*)0x7fff001fef7b = t375;
    *(uint8_t*)0x7fff001fef7a = t376;
    *(uint8_t*)0x7fff001fef79 = t377;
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

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t378;
    *(uint8_t*)0x7fff001fefbe = t379;
    *(uint8_t*)0x7fff001fefbd = t380;
    *(uint8_t*)0x7fff001fefbc = t381;
    *(uint8_t*)0x7fff001fefbb = t382;
    *(uint8_t*)0x7fff001fefba = t383;
    *(uint8_t*)0x7fff001fefb9 = t384;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x180390239: mov qword ptr [rsp + 0x198], r10
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint64_t*)0x7fff001fefd0 = 0x0;

    // 0x1803d9912: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x18012cc5b: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x18012cc6c: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x18112f05d: push rbp
    *(uint8_t*)0x7fff001fee37 = t378;
    *(uint8_t*)0x7fff001fee36 = t379;
    *(uint8_t*)0x7fff001fee35 = t380;
    *(uint8_t*)0x7fff001fee34 = t381;
    *(uint8_t*)0x7fff001fee33 = t382;
    *(uint8_t*)0x7fff001fee32 = t383;
    *(uint8_t*)0x7fff001fee31 = t384;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x18112f06c: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = 0x96;
    *(uint8_t*)0x7fff001fed16 = 0x19;
    *(uint8_t*)0x7fff001fed15 = 0x7b;
    *(uint8_t*)0x7fff001fed14 = 0xe5;
    *(uint8_t*)0x7fff001fed13 = 0x22;
    *(uint8_t*)0x7fff001fed12 = 0x68;
    *(uint8_t*)0x7fff001fed11 = 0xab;
    *(uint64_t*)0x7fff001fed10 = v2792;

    // 0x18112f078: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t385;
    *(uint8_t*)0x7fff001fee06 = t386;
    *(uint8_t*)0x7fff001fee05 = t387;
    *(uint8_t*)0x7fff001fee04 = t388;
    *(uint8_t*)0x7fff001fee03 = t389;
    *(uint8_t*)0x7fff001fee02 = t390;
    *(uint8_t*)0x7fff001fee01 = t391;
    *(uint64_t*)0x7fff001fee00 = v2805;

    // 0x18112f081: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t392;
    *(uint8_t*)0x7fff001fed76 = t393;
    *(uint8_t*)0x7fff001fed75 = t394;
    *(uint8_t*)0x7fff001fed74 = t395;
    *(uint8_t*)0x7fff001fed73 = t396;
    *(uint8_t*)0x7fff001fed72 = t397;
    *(uint8_t*)0x7fff001fed71 = t398;
    *(uint64_t*)0x7fff001fed70 = v2818;

    // 0x18112f092: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = t399;
    *(uint8_t*)0x7fff001fed8e = t400;
    *(uint8_t*)0x7fff001fed8d = t401;
    *(uint8_t*)0x7fff001fed8c = t402;
    *(uint8_t*)0x7fff001fed8b = t403;
    *(uint8_t*)0x7fff001fed8a = t404;
    *(uint8_t*)0x7fff001fed89 = t405;
    *(uint64_t*)0x7fff001fed88 = v2833;

    // 0x18112f0a1: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = t406;
    *(uint8_t*)0x7fff001fecfe = t407;
    *(uint8_t*)0x7fff001fecfd = t408;
    *(uint8_t*)0x7fff001fecfc = t409;
    *(uint8_t*)0x7fff001fecfb = t410;
    *(uint8_t*)0x7fff001fecfa = t411;
    *(uint8_t*)0x7fff001fecf9 = t412;
    *(uint64_t*)0x7fff001fecf8 = v2846;

    // 0x18112f0c7: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xd92f1e3b6d9b424f;

    // 0x18112f0dd: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xd92f1e3b6d9b4250;

    // 0x18112f107: mov qword ptr [rbp - 0xb8], rdi
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v2901;

    // 0x18112f11f: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t413;
    *(uint8_t*)0x7fff001fedee = t414;
    *(uint8_t*)0x7fff001feded = t415;
    *(uint8_t*)0x7fff001fedec = t416;
    *(uint8_t*)0x7fff001fedeb = t417;
    *(uint8_t*)0x7fff001fedea = t418;
    *(uint8_t*)0x7fff001fede9 = t419;
    *(uint64_t*)0x7fff001fede8 = v2956;

    // 0x18112f126: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x1;
    *(uint8_t*)0x7fff001fed23 = 0x7f;
    *(uint8_t*)0x7fff001fed22 = 0xff;
    *(uint8_t*)0x7fff001fed21 = 0xb6;
    *(uint64_t*)0x7fff001fed20 = v2831;

    // 0x18112f146: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t420;
    *(uint8_t*)0x7fff001fed6e = t421;
    *(uint8_t*)0x7fff001fed6d = t422;
    *(uint8_t*)0x7fff001fed6c = t423;
    *(uint8_t*)0x7fff001fed6b = t424;
    *(uint8_t*)0x7fff001fed6a = t425;
    *(uint8_t*)0x7fff001fed69 = t426;
    *(uint64_t*)0x7fff001fed68 = v3000;

    // 0x18112f155: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t427;
    *(uint8_t*)0x7fff001fee26 = t428;
    *(uint8_t*)0x7fff001fee25 = t429;
    *(uint8_t*)0x7fff001fee24 = t430;
    *(uint8_t*)0x7fff001fee23 = t431;
    *(uint8_t*)0x7fff001fee22 = t432;
    *(uint8_t*)0x7fff001fee21 = t433;
    *(uint64_t*)0x7fff001fee20 = v3013;

    // 0x18112f169: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = t434;
    *(uint8_t*)0x7fff001fecee = t435;
    *(uint8_t*)0x7fff001feced = t436;
    *(uint8_t*)0x7fff001fecec = t437;
    *(uint8_t*)0x7fff001feceb = t438;
    *(uint8_t*)0x7fff001fecea = t439;
    *(uint8_t*)0x7fff001fece9 = t440;
    *(uint64_t*)0x7fff001fece8 = v3028;

    // 0x18112f178: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v3041;

    // 0x18112f187: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v3054;

    // 0x18112f198: movups xmmword ptr [rcx + rdx], xmm0
    *(uint8_t*)0x57 = 0x0;
    *(uint8_t*)0x56 = 0x0;
    *(uint8_t*)0x55 = 0x0;
    *(uint8_t*)0x54 = 0x0;
    *(uint8_t*)0x53 = 0x0;
    *(uint8_t*)0x52 = 0x0;
    *(uint8_t*)0x51 = 0x0;
    *(uint8_t*)0x50 = 0x0;
    *(uint8_t*)0x4f = 0x0;
    *(uint8_t*)0x4e = 0x0;
    *(uint8_t*)0x4d = 0x0;
    *(uint8_t*)0x4c = 0x0;
    *(uint8_t*)0x4b = 0x0;
    *(uint8_t*)0x4a = 0x0;
    *(uint8_t*)0x49 = 0x0;
    *(uint128_t*)0x48 = 0x0;

    // 0x18112f1ec: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v3165;

    // 0x18112f200: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v3180;

    // 0x18112f207: cmp rcx, 1
    *(bytes<0>*)<sym> = 0x0;

    // 0x18112f211: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v3206;

    // 0x18112f2bc: mov qword ptr [rbp - 0x108], r10
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v3026;

    // 0x18112f302: mov dword ptr [rbp - 0xd8], esi
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint8_t*)0x7fff001fed58 = 0x0;
    *(uint32_t*)0x7fff001fed58 = 0x0;

    // 0x18112f30d: mov qword ptr [rbp - 0x118], rdi
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v3498;

    // 0x18112f325: mov qword ptr [rbp - 0x68], r8
    *(uint64_t*)0x7fff001fedc8 = v3520;

    // 0x18112f32c: mov qword ptr [rbp - 0x140], r9
    *(uint8_t*)0x7fff001fecf7 = 0x53;
    *(uint8_t*)0x7fff001fecf6 = 0x42;
    *(uint8_t*)0x7fff001fecf5 = 0x46;
    *(uint8_t*)0x7fff001fecf4 = 0x64;
    *(uint8_t*)0x7fff001fecf3 = 0x5b;
    *(uint8_t*)0x7fff001fecf2 = 0x70;
    *(uint8_t*)0x7fff001fecf1 = 0xe0;
    *(uint64_t*)0x7fff001fecf0 = v3535;

    // 0x18112f39f: cmp r9, rax
    *(bytes<0>*)<sym> = 0xb2946ad9f80e2abf;

    // 0x18112f3af: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v3677;

    // 0x18112f49d: mov qword ptr [rbp - 0x28], rbx
    *(uint64_t*)0x7fff001fee08 = v3956;

    // 0x18112f4b2: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v3984;

    // 0x18112f4c0: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v4006;

    // 0x18112f4cb: test eax, 0x3ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18112f4db: mov dword ptr [rbp - 0xd0], ebx
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint8_t*)0x7fff001fed60 = 0x0;
    *(uint32_t*)0x7fff001fed60 = 0x0;

    // 0x18112f4e7: test eax, 0x3ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18112f50a: cmp eax, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18112f519: test eax, 0x3ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18112f53e: mov qword ptr [rbp - 0x38], r15
    *(uint64_t*)0x7fff001fedf8 = v3154;

    // 0x18112f546: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v4244;

    // 0x18112f5e1: mov qword ptr [rbp - 0xe8], r12
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x7f;
    *(uint8_t*)0x7fff001fed4c = 0xff;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x1f;
    *(uint8_t*)0x7fff001fed49 = 0xee;
    *(uint64_t*)0x7fff001fed48 = v2673;

    // 0x18112f657: mov qword ptr [rbp - 0xe0], r11
    *(uint8_t*)0x7fff001fed57 = 0x59;
    *(uint8_t*)0x7fff001fed56 = 0x7b;
    *(uint8_t*)0x7fff001fed55 = 0x21;
    *(uint8_t*)0x7fff001fed54 = 0xe7;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x89;
    *(uint8_t*)0x7fff001fed51 = 0x3;
    *(uint64_t*)0x7fff001fed50 = v4262;

    // 0x18112f677: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v4622;

    // 0x18112f696: mov qword ptr [rbp - 0x98], rdi
    *(uint64_t*)0x7fff001fed98 = v4664;

    // 0x18112f6ba: mov dword ptr [rbp - 0xd4], edi
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint32_t*)0x7fff001fed5c = 0x0;

    // 0x18112f6c6: mov dword ptr [rbp - 0xcc], edi
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint32_t*)0x7fff001fed64 = 0x0;

    // 0x18112f6d0: mov dword ptr [rbp - 0x90], esi
    *(uint32_t*)0x7fff001feda0 = 0x3f;

    // 0x18112f6d9: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v4738;

    // 0x18112f6f0: mov qword ptr [rbp - 0x128], rsi
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v4776;

    // 0x18112f72c: mov qword ptr [rbp - 0x88], r10
    *(uint64_t*)0x7fff001feda8 = v4683;

    // 0x18112f739: mov qword ptr [rbp - 0x80], rdi
    *(uint64_t*)0x7fff001fedb0 = v4760;

    // 0x18112f7ac: mov eax, r9d
    *(bytes<0>*)<sym> = t441;

    // 0x18112f7b2: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v5018;

    // 0x18112f7bd: mov qword ptr [rbp - 0x20], r12
    *(uint64_t*)0x7fff001fee10 = v5036;

    // 0x18112f7d1: cmp rsi, rax
    *(bytes<0>*)<sym> = t442;

    // 0x18112f7d8: setne byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = t443;
    *(uint8_t*)0x7fff001fee2d = t443;

    // 0x18112f818: cmp rsi, rax
    *(bytes<0>*)<sym> = t444;

    // 0x18112f81f: setne byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = t445;
    *(uint8_t*)0x7fff001fee2e = t445;

    // 0x18112f85f: cmp rsi, rax
    *(bytes<0>*)<sym> = t446;

    // 0x18112f866: setne byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = t447;
    *(uint8_t*)0x7fff001fee2f = t447;

    // 0x18112f86a: and r12d, r10d
    *(bytes<0>*)<sym> = t448;

    // 0x18112f892: and r9d, r12d
    *(bytes<0>*)<sym> = t449;

    // 0x18112f8bc: mov qword ptr [rbp - 0xb0], r9
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v5361;

    // 0x18112f8c7: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v5379;

    // 0x18112f8dd: mov eax, r10d
    *(bytes<0>*)<sym> = t450;

    // 0x18112f8e5: and eax, esi
    *(bytes<0>*)<sym> = t451;

    // 0x18112f8e7: mov edx, r14d
    *(bytes<0>*)<sym> = t452;

    // 0x18112f8ea: and edx, esi
    *(bytes<0>*)<sym> = t453;

    // 0x18112f8ec: mov edi, r14d
    *(bytes<0>*)<sym> = t452;

    // 0x18112f8f6: and edi, esi
    *(bytes<0>*)<sym> = t454;

    // 0x18112f900: cmp edx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x18112f90e: add r10d, edx
    *(bytes<0>*)<sym> = t450;

    // 0x18112f914: and r8d, r9d
    *(bytes<0>*)<sym> = t455;

    // 0x18112f91a: cmp eax, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18112f923: test edx, 0x3ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18112f931: sub ecx, ebx
    *(bytes<0>*)<sym> = t456;

    // 0x18112f937: shr edx, 0xb
    *(bytes<0>*)<sym> = t457;

    // 0x18112f93a: and edx, 1
    *(bytes<0>*)<sym> = t458;

    // 0x18112f948: mov eax, r14d
    *(bytes<0>*)<sym> = t459;

    // 0x18112fa6f: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v5957;

    // 0x18112fa84: mov qword ptr [rbp - 0x10], r14
    *(uint8_t*)0x7fff001fee27 = t460;
    *(uint8_t*)0x7fff001fee26 = t461;
    *(uint8_t*)0x7fff001fee25 = t462;
    *(uint8_t*)0x7fff001fee24 = t463;
    *(uint8_t*)0x7fff001fee23 = t464;
    *(uint8_t*)0x7fff001fee22 = t465;
    *(uint8_t*)0x7fff001fee21 = t466;
    *(uint64_t*)0x7fff001fee20 = v5991;

    // 0x18112fa9b: test ecx, 0x3ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18112fab8: cmp r12d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18112fade: cmp eax, edx
    *(bytes<0>*)<sym> = 0x8;

    // 0x18112fae9: test ebx, 0x3ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18112fb03: cmp r11d, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18112fb11: test ebx, 0x3ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18112fb24: cmp esi, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18112fb4a: cmp ecx, r12d
    *(bytes<0>*)<sym> = 0x8;

    // 0x18112fb54: cmp r14d, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18112fcdf: movzx ecx, r14b
    *(bytes<0>*)<sym> = t467;
    *(bytes<0>*)<sym> = t468;

    // 0x18112fd00: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x8b;
    *(uint8_t*)0x7fff001fedce = 0xa;
    *(uint8_t*)0x7fff001fedcd = 0xa9;
    *(uint8_t*)0x7fff001fedcc = 0xd1;
    *(uint8_t*)0x7fff001fedcb = 0xf;
    *(uint8_t*)0x7fff001fedca = 0x2e;
    *(uint8_t*)0x7fff001fedc9 = 0x91;
    *(uint64_t*)0x7fff001fedc8 = v6878;

    // 0x18112fd11: mov dword ptr [rbp - 0x40], ecx
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint32_t*)0x7fff001fedf0 = 0x3f;

    // 0x18112fd23: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6931;

    // 0x18112fd37: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6866;

    // 0x18112fd3b: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6962;

    // 0x18112fd84: mov qword ptr [rbp - 0xa0], rbx
    *(uint8_t*)0x7fff001fed97 = t469;
    *(uint8_t*)0x7fff001fed96 = t470;
    *(uint8_t*)0x7fff001fed95 = t471;
    *(uint8_t*)0x7fff001fed94 = t472;
    *(uint8_t*)0x7fff001fed93 = t473;
    *(uint8_t*)0x7fff001fed92 = t474;
    *(uint8_t*)0x7fff001fed91 = t475;
    *(uint64_t*)0x7fff001fed90 = v7049;

    // 0x18112fdbe: mov qword ptr [rbp - 0x10], rbx
    *(uint8_t*)0x7fff001fee27 = t476;
    *(uint8_t*)0x7fff001fee26 = t477;
    *(uint8_t*)0x7fff001fee25 = t478;
    *(uint8_t*)0x7fff001fee24 = t479;
    *(uint8_t*)0x7fff001fee23 = t480;
    *(uint8_t*)0x7fff001fee22 = t481;
    *(uint8_t*)0x7fff001fee21 = t482;
    *(uint64_t*)0x7fff001fee20 = v7128;

    // 0x18112fe43: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v7271;

    // 0x18112fe4d: mov qword ptr [rbp - 0xc0], rdi
    *(uint8_t*)0x7fff001fed77 = t483;
    *(uint8_t*)0x7fff001fed76 = t484;
    *(uint8_t*)0x7fff001fed75 = t485;
    *(uint8_t*)0x7fff001fed74 = t486;
    *(uint8_t*)0x7fff001fed73 = t487;
    *(uint8_t*)0x7fff001fed72 = t488;
    *(uint8_t*)0x7fff001fed71 = t489;
    *(uint64_t*)0x7fff001fed70 = v7297;

    // 0x18112fe71: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v7337;

    // 0x18112fe82: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = t490;
    *(uint8_t*)0x7fff001fee06 = t491;
    *(uint8_t*)0x7fff001fee05 = t492;
    *(uint8_t*)0x7fff001fee04 = t493;
    *(uint8_t*)0x7fff001fee03 = t494;
    *(uint8_t*)0x7fff001fee02 = t495;
    *(uint8_t*)0x7fff001fee01 = t496;
    *(uint64_t*)0x7fff001fee00 = v7361;

    // 0x18112fe92: mov ecx, edi
    *(bytes<0>*)<sym> = t497;

    // 0x18112fe94: and ecx, edx
    *(bytes<0>*)<sym> = t498;

    // 0x18112fe96: add ecx, ecx
    *(bytes<0>*)<sym> = t499;

    // 0x18112fe98: lea esi, [rdi + rdx]
    *(bytes<0>*)<sym> = t500;

    // 0x18112fea0: and esi, ebx
    *(bytes<0>*)<sym> = t501;

    // 0x18112fea2: neg ecx
    *(bytes<0>*)<sym> = t502;

    // 0x18112fea4: lea r15d, [rdi + rcx]
    *(bytes<0>*)<sym> = t503;

    // 0x18112fea8: add r15d, 0x2d30ee
    *(bytes<0>*)<sym> = t504;

    // 0x18112feaf: and r15d, ebx
    *(bytes<0>*)<sym> = t505;

    // 0x18112fec2: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t506;
    *(uint8_t*)0x7fff001fedb6 = t507;
    *(uint8_t*)0x7fff001fedb5 = t508;
    *(uint8_t*)0x7fff001fedb4 = t509;
    *(uint8_t*)0x7fff001fedb3 = t510;
    *(uint8_t*)0x7fff001fedb2 = t511;
    *(uint8_t*)0x7fff001fedb1 = t512;
    *(uint64_t*)0x7fff001fedb0 = v7450;

    // 0x18112fed0: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t513;
    *(uint8_t*)0x7fff001fee16 = t514;
    *(uint8_t*)0x7fff001fee15 = t515;
    *(uint8_t*)0x7fff001fee14 = t516;
    *(uint8_t*)0x7fff001fee13 = t517;
    *(uint8_t*)0x7fff001fee12 = t518;
    *(uint8_t*)0x7fff001fee11 = t519;
    *(uint64_t*)0x7fff001fee10 = v7474;

    // 0x18112fed4: mov ecx, eax
    *(bytes<0>*)<sym> = t520;

    // 0x18112fed6: and ecx, 0x25d60c4
    *(bytes<0>*)<sym> = t521;

    // 0x18112fede: cmp esi, edx
    *(bytes<0>*)<sym> = t522;

    // 0x18112fee6: cmp r15d, esi
    *(bytes<0>*)<sym> = t523;

    // 0x18112feec: lea r10d, [rdi + r8]
    *(bytes<0>*)<sym> = t524;

    // 0x18112fef6: lea r9d, [r10 + r8]
    *(bytes<0>*)<sym> = t525;

    // 0x18112fefd: sub r9d, ecx
    *(bytes<0>*)<sym> = t526;

    // 0x18112ff00: sub r9d, edx
    *(bytes<0>*)<sym> = t527;

    // 0x18112ff0d: and esi, r11d
    *(bytes<0>*)<sym> = t528;

    // 0x18112ff10: and ebx, r11d
    *(bytes<0>*)<sym> = t529;

    // 0x18112ff1a: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t530;
    *(uint8_t*)0x7fff001feda6 = t531;
    *(uint8_t*)0x7fff001feda5 = t532;
    *(uint8_t*)0x7fff001feda4 = t533;
    *(uint8_t*)0x7fff001feda3 = t534;
    *(uint8_t*)0x7fff001feda2 = t535;
    *(uint8_t*)0x7fff001feda1 = t536;
    *(uint64_t*)0x7fff001feda0 = v7599;

    // 0x18112ff28: mov qword ptr [rbp - 0x88], r9
    *(uint8_t*)0x7fff001fedaf = t537;
    *(uint8_t*)0x7fff001fedae = t538;
    *(uint8_t*)0x7fff001fedad = t539;
    *(uint8_t*)0x7fff001fedac = t540;
    *(uint8_t*)0x7fff001fedab = t541;
    *(uint8_t*)0x7fff001fedaa = t542;
    *(uint8_t*)0x7fff001feda9 = t543;
    *(uint64_t*)0x7fff001feda8 = v7619;

    // 0x18112ff2f: and r9d, 0xc8e
    *(bytes<0>*)<sym> = t544;

    // 0x18112ff39: test r10d, 0x3ffffff
    *(bytes<0>*)<sym> = t545;

    // 0x18112ff44: and r11d, edi
    *(bytes<0>*)<sym> = t546;

    // 0x18112ff49: cmp esi, r8d
    *(bytes<0>*)<sym> = t547;

    // 0x18112ff50: or edi, r11d
    *(bytes<0>*)<sym> = t548;

    // 0x18112ff53: or ecx, edx
    *(bytes<0>*)<sym> = t549;

    // 0x18112ff55: neg ecx
    *(bytes<0>*)<sym> = t550;

    // 0x18112ff5a: test ecx, 0x3ffffff
    *(bytes<0>*)<sym> = t551;

    // 0x18112ff64: and r8d, edx
    *(bytes<0>*)<sym> = t552;

    // 0x18112ff69: cmp ebx, esi
    *(bytes<0>*)<sym> = t553;

    // 0x18112ff6e: or ecx, r8d
    *(bytes<0>*)<sym> = t554;

    // 0x18112ff71: or ecx, r9d
    *(bytes<0>*)<sym> = t555;

    // 0x18112ff74: add edi, eax
    *(bytes<0>*)<sym> = t556;

    // 0x18112ff76: sub edi, ecx
    *(bytes<0>*)<sym> = t557;

    // 0x18112ff78: add edi, 0x647
    *(bytes<0>*)<sym> = t558;

    // 0x18112ff92: mov qword ptr [rbp - 0x98], r15
    *(uint8_t*)0x7fff001fed9f = t559;
    *(uint8_t*)0x7fff001fed9e = t560;
    *(uint8_t*)0x7fff001fed9d = t561;
    *(uint8_t*)0x7fff001fed9c = t562;
    *(uint8_t*)0x7fff001fed9b = t563;
    *(uint8_t*)0x7fff001fed9a = t564;
    *(uint8_t*)0x7fff001fed99 = t565;
    *(uint64_t*)0x7fff001fed98 = v7811;

    // 0x18112ffdc: mov ecx, r9d
    *(bytes<0>*)<sym> = t566;

    // 0x18112ffe6: and ecx, eax
    *(bytes<0>*)<sym> = t567;

    // 0x18112ffe8: add ecx, ecx
    *(bytes<0>*)<sym> = t568;

    // 0x18112ffea: lea edi, [r9 + rax]
    *(bytes<0>*)<sym> = t569;

    // 0x18112fff0: sub edi, ecx
    *(bytes<0>*)<sym> = t570;

    // 0x18112fff9: and ecx, dword ptr [rbp - 0x20]
    *(bytes<0>*)<sym> = t571;

    // 0x181130005: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t572;
    *(uint8_t*)0x7fff001fee16 = t573;
    *(uint8_t*)0x7fff001fee15 = t574;
    *(uint8_t*)0x7fff001fee14 = t575;
    *(uint8_t*)0x7fff001fee13 = t576;
    *(uint8_t*)0x7fff001fee12 = t577;
    *(uint8_t*)0x7fff001fee11 = t578;
    *(uint64_t*)0x7fff001fee10 = v7951;

    // 0x181130017: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v7982;

    // 0x18113001b: mov r8d, r9d
    *(bytes<0>*)<sym> = t566;

    // 0x181130023: and r8d, ebx
    *(bytes<0>*)<sym> = t579;

    // 0x181130026: and edx, ebx
    *(bytes<0>*)<sym> = t580;

    // 0x181130028: and edi, ebx
    *(bytes<0>*)<sym> = t581;

    // 0x181130031: mov r10d, esi
    *(bytes<0>*)<sym> = t582;

    // 0x181130034: and r10d, ebx
    *(bytes<0>*)<sym> = t583;

    // 0x181130041: add esi, eax
    *(bytes<0>*)<sym> = t584;

    // 0x181130045: cmp r8d, edx
    *(bytes<0>*)<sym> = t585;

    // 0x18113004e: cmp edi, edx
    *(bytes<0>*)<sym> = t586;

    // 0x181130054: add esi, ebx
    *(bytes<0>*)<sym> = t587;

    // 0x181130059: and r8d, r15d
    *(bytes<0>*)<sym> = t588;

    // 0x18113005c: sub esi, ecx
    *(bytes<0>*)<sym> = t589;

    // 0x18113005e: sub esi, r11d
    *(bytes<0>*)<sym> = t590;

    // 0x181130061: and r15d, esi
    *(bytes<0>*)<sym> = t591;

    // 0x181130072: and r9d, dword ptr [rbp - 0x88]
    *(bytes<0>*)<sym> = t592;

    // 0x18113007f: cmp r10d, r8d
    *(bytes<0>*)<sym> = t593;

    // 0x181130086: add eax, ebx
    *(bytes<0>*)<sym> = t594;

    // 0x18113008b: test eax, 0x3ffffff
    *(bytes<0>*)<sym> = t595;

    // 0x181130094: and r10d, ebx
    *(bytes<0>*)<sym> = t596;

    // 0x181130097: or r10d, esi
    *(bytes<0>*)<sym> = t597;

    // 0x18113009c: cmp r15d, r8d
    *(bytes<0>*)<sym> = t598;

    // 0x1811300a3: add ecx, r11d
    *(bytes<0>*)<sym> = t599;

    // 0x1811300a6: neg ecx
    *(bytes<0>*)<sym> = t600;

    // 0x1811300aa: test ecx, 0x3ffffff
    *(bytes<0>*)<sym> = t601;

    // 0x1811300b3: and ebx, r11d
    *(bytes<0>*)<sym> = t602;

    // 0x1811300b6: or ebx, esi
    *(bytes<0>*)<sym> = t603;

    // 0x1811300b8: add ebx, r9d
    *(bytes<0>*)<sym> = t604;

    // 0x1811300bb: add edx, dword ptr [rbp - 0x90]
    *(bytes<0>*)<sym> = t605;

    // 0x1811300c1: add edx, r10d
    *(bytes<0>*)<sym> = t606;

    // 0x1811300c4: sub edx, ebx
    *(bytes<0>*)<sym> = t607;

    // 0x18113016d: cmp rdx, rsi
    *(bytes<0>*)<sym> = 0x1;

    // 0x18113017b: mov qword ptr [r15], rdx
    *(uint8_t*)0x7fff001fee47 = 0x8b;
    *(uint8_t*)0x7fff001fee46 = 0xa;
    *(uint8_t*)0x7fff001fee45 = 0xa9;
    *(uint8_t*)0x7fff001fee44 = 0xd1;
    *(uint8_t*)0x7fff001fee43 = 0xf;
    *(uint8_t*)0x7fff001fee42 = 0x2e;
    *(uint8_t*)0x7fff001fee41 = 0x91;
    *(uint64_t*)0x7fff001fee40 = v8572;

    // 0x181130185: mov qword ptr [r15 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t608;
    *(uint8_t*)0x7fff001fee4e = t609;
    *(uint8_t*)0x7fff001fee4d = t610;
    *(uint8_t*)0x7fff001fee4c = t611;
    *(uint8_t*)0x7fff001fee4b = t612;
    *(uint8_t*)0x7fff001fee4a = t613;
    *(uint8_t*)0x7fff001fee49 = t614;
    *(uint64_t*)0x7fff001fee48 = v8585;

    // 0x181130190: mov qword ptr [r15 + 0x38], rdx
    *(uint8_t*)0x7fff001fee7f = t615;
    *(uint8_t*)0x7fff001fee7e = t616;
    *(uint8_t*)0x7fff001fee7d = t617;
    *(uint8_t*)0x7fff001fee7c = t618;
    *(uint8_t*)0x7fff001fee7b = t619;
    *(uint8_t*)0x7fff001fee7a = t620;
    *(uint8_t*)0x7fff001fee79 = t621;
    *(uint64_t*)0x7fff001fee78 = v8598;

    // 0x181130194: mov qword ptr [r15 + 0x78], r12
    *(uint8_t*)0x7fff001feebf = t622;
    *(uint8_t*)0x7fff001feebe = t623;
    *(uint8_t*)0x7fff001feebd = t624;
    *(uint8_t*)0x7fff001feebc = t625;
    *(uint8_t*)0x7fff001feebb = t626;
    *(uint8_t*)0x7fff001feeba = t627;
    *(uint8_t*)0x7fff001feeb9 = t628;
    *(uint64_t*)0x7fff001feeb8 = v8437;

    // 0x18113019f: cmp r8, rdi
    *(bytes<0>*)<sym> = v8530;

    // 0x1811301a7: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x181130272: mov qword ptr [r15 + 0x80], rcx
    *(uint8_t*)0x7fff001feec7 = t629;
    *(uint8_t*)0x7fff001feec6 = t630;
    *(uint8_t*)0x7fff001feec5 = t631;
    *(uint8_t*)0x7fff001feec4 = t632;
    *(uint8_t*)0x7fff001feec3 = t633;
    *(uint8_t*)0x7fff001feec2 = t634;
    *(uint8_t*)0x7fff001feec1 = t635;
    *(uint64_t*)0x7fff001feec0 = v8908;

    // 0x181130287: movzx eax, cl
    *(bytes<0>*)<sym> = t636;
    *(bytes<0>*)<sym> = t637;

    // 0x1811302aa: mov qword ptr [r15 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t638;
    *(uint8_t*)0x7fff001fef66 = t639;
    *(uint8_t*)0x7fff001fef65 = t640;
    *(uint8_t*)0x7fff001fef64 = t641;
    *(uint8_t*)0x7fff001fef63 = t642;
    *(uint8_t*)0x7fff001fef62 = t643;
    *(uint8_t*)0x7fff001fef61 = t644;
    *(uint64_t*)0x7fff001fef60 = v8988;

    // 0x181130348: mov qword ptr [r12 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v9206;

    // 0x1811303f4: or eax, r9d
    *(bytes<0>*)<sym> = t645;

    // 0x18113041f: mov qword ptr [r12 + 0x178], rsi
    *(uint8_t*)0x7fff001fefbf = t646;
    *(uint8_t*)0x7fff001fefbe = t647;
    *(uint8_t*)0x7fff001fefbd = t648;
    *(uint8_t*)0x7fff001fefbc = t649;
    *(uint8_t*)0x7fff001fefbb = t650;
    *(uint8_t*)0x7fff001fefba = t651;
    *(uint8_t*)0x7fff001fefb9 = t652;
    *(uint64_t*)0x7fff001fefb8 = v9239;

    // 0x181130441: mov qword ptr [r12 + 0x180], rax
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v9479;

    // 0x181130449: mov qword ptr [r12 + 0x188], rcx
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint64_t*)0x7fff001fefc8 = v9489;

    // 0x1811304bb: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x0;
    *(uint8_t*)0x7fff001fefdc = 0x1;
    *(uint8_t*)0x7fff001fefdb = 0x80;
    *(uint8_t*)0x7fff001fefda = 0x3a;
    *(uint8_t*)0x7fff001fefd9 = 0xec;
    *(uint64_t*)0x7fff001fefd8 = v9621;

    // 0x1811304cd: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = 0xa3;
    *(uint8_t*)0x7fff001fefe6 = 0x5f;
    *(uint8_t*)0x7fff001fefe5 = 0xc5;
    *(uint8_t*)0x7fff001fefe4 = 0x3f;
    *(uint8_t*)0x7fff001fefe3 = 0xcd;
    *(uint8_t*)0x7fff001fefe2 = 0x32;
    *(uint8_t*)0x7fff001fefe1 = 0x5f;
    *(uint64_t*)0x7fff001fefe0 = v9640;

    // 0x1811304e9: mov qword ptr [r12 + 0x1a8], rax
    *(uint8_t*)0x7fff001fefef = 0x2e;
    *(uint8_t*)0x7fff001fefee = 0x78;
    *(uint8_t*)0x7fff001fefed = 0xd5;
    *(uint8_t*)0x7fff001fefec = 0xa8;
    *(uint8_t*)0x7fff001fefeb = 0xf2;
    *(uint8_t*)0x7fff001fefea = 0x8a;
    *(uint8_t*)0x7fff001fefe9 = 0x8a;
    *(uint64_t*)0x7fff001fefe8 = v9663;
```
