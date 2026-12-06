# Devirtualized pseudocode — chain driver_1403f1b5c

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403f1b5c` |
| seed | `0x8dea384fb5b24d09` |
| insns_emulated | `3841` |
| expected_insns | `1320` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd258fe` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1283 |
| raw mem_writes | 6162 |
| stmts after lifting | 2685 |
| constant-only writes before fold | 1193 |
| constant-only writes after fold  | 1193 |
| byte-stores coalesced | 121 |
| stmts killed by DCE | 629 |
| CSE duplicate RHS avoided | 65 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.61 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd25900
```

## CSE common sub-expressions

```
    t1 = (v2885 - v2792)
    t2 = (v2887 + v2878)
    t3 = (v2895 - v2811)
    t4 = (v2911 + v2903)
    t5 = (v3223 * v3104)
    t6 = zext<?>(v3231)
    t7 = zext<?>(v3234)
    t8 = zext<?>(v3242)
    t9 = zext<?>(v3245)
   t10 = (v3286 >> 0x1f)
   t11 = zext<?>(v3306)
   t12 = zext<?>(v3309)
   t13 = zext<?>(v3342)
   t14 = (v3343 << 0x1f)
   t15 = (v3246 | v3353)
   t16 = (v3225 >> 0x3e)
   t17 = zext<?>(v3389)
   t18 = concat(extract<63:8>(v3310), 0x1)
   t19 = concat(0x0, extract<7:0>(v3381))
   t20 = (v3360 & v3438)
   t21 = (v3470 + v3440)
   t22 = zext<?>(v3487)
   t23 = (v3488 << 0x3e)
   t24 = (v3478 + v3490)
   t25 = (v4251 >> 0x29)
   t26 = (v4293 & v4249)
   t27 = (v4350 >> 0x24)
   t28 = (v4369 & v4429)
   t29 = (v4402 >> 0x25)
   t30 = zext<?>(v4460)
   t31 = (v4371 & v4429)
   t32 = (v4484 << 0x25)
   t33 = (v4492 | v4469)
   t34 = (v4533 - v4525)
   t35 = (v4543 + v4535)
   t36 = (v4590 ^ v4586)
   t37 = (v4592 * v4586)
   t38 = (v4603 >> 0x3c)
   t39 = (v4612 >> 0x20)
   t40 = (v4614 >> (zext<64>(extract<7:0>(v4605)) & 0x3f))
   t41 = (v4630 ^ v4628)
   t42 = (v4634 * v4628)
   t43 = (v4645 >> 0x3c)
   t44 = (v4654 >> 0x20)
   t45 = (v4656 >> (zext<64>(extract<7:0>(v4647)) & 0x3f))
   t46 = (v4621 ^ v4599)
   t47 = (v4670 * v4586)
   t48 = (v4663 ^ v4641)
   t49 = (v4681 * v4628)
   t50 = (v4694 ^ v4692)
   t51 = (v4696 * v4692)
   t52 = (v4707 >> 0x3c)
   t53 = (v4716 >> 0x20)
   t54 = (v4718 >> (zext<64>(extract<7:0>(v4709)) & 0x3f))
   t55 = (v4725 ^ v4703)
   t56 = (v4732 * v4692)
   t57 = (v4739 ^ v4677)
   t58 = (v4752 ^ v4750)
   t59 = (v4754 * v4750)
   t60 = (v4765 >> 0x3c)
   t61 = (v4774 >> 0x20)
   t62 = (v4776 >> (zext<64>(extract<7:0>(v4767)) & 0x3f))
   t63 = (v4790 ^ v4743)
   t64 = (v4783 ^ v4761)
   t65 = (v4799 * v4750)
   t66 = (v4806 ^ v4677)
   t67 = (v4817 ^ v4810)
   t68 = (v4688 ^ v4677)
   t69 = (v4844 + v4826)
   t70 = (v4819 | v4792)
   t71 = concat(0x0, ((v4866 == 1) ? 0x1 : 0x0))
   t72 = (v4872 ^ v4870)
   t73 = (v4874 * v4870)
   t74 = (v4885 >> 0x3c)
   t75 = (v4894 >> 0x20)
   t76 = (v4896 >> (zext<64>(extract<7:0>(v4887)) & 0x3f))
   t77 = (v4903 ^ v4881)
   t78 = (v4910 * v4870)
   t79 = (v4917 ^ v4677)
   t80 = concat(0x0, ((v4943 == 1) ? 0x1 : 0x0))
   t81 = (v4953 ^ v4949)
   t82 = (v4955 * v4949)
   t83 = (v4966 >> 0x3c)
   t84 = (v4975 >> 0x20)
   t85 = (v4977 >> (zext<64>(extract<7:0>(v4968)) & 0x3f))
   t86 = zext<?>(v4991)
   t87 = (v4984 ^ v4962)
   t88 = (v5012 * v4949)
   t89 = (v5025 ^ v5023)
   t90 = (v5027 * v5023)
   t91 = (v5038 >> 0x3c)
   t92 = (v5047 >> 0x20)
   t93 = (v5049 >> (zext<64>(extract<7:0>(v5040)) & 0x3f))
   t94 = (v5056 ^ v5034)
   t95 = (v5063 * v5023)
   t96 = (v5019 ^ v5070)
   t97 = (v5083 ^ v5081)
   t98 = (v5085 * v5081)
   t99 = (v5096 >> 0x3c)
  t100 = (v5105 >> 0x20)
  t101 = (v5107 >> (zext<64>(extract<7:0>(v5098)) & 0x3f))
  t102 = (v5121 ^ v5074)
  t103 = (v5114 ^ v5092)
  t104 = (v5130 * v5081)
  t105 = (v5137 ^ v5070)
  t106 = (v5148 ^ v5141)
  t107 = (v5150 | v5123)
  t108 = (v5179 ^ v5177)
  t109 = (v5181 * v5177)
  t110 = (v5192 >> 0x3c)
  t111 = (v5201 >> 0x20)
  t112 = (v5203 >> (zext<64>(extract<7:0>(v5194)) & 0x3f))
  t113 = (v5210 ^ v5188)
  t114 = (v5217 * v5177)
  t115 = (v5224 ^ v5070)
  t116 = (v4846 * v4999)
  t117 = (v5239 ^ v5228)
  t118 = concat(0x0, ((v5253 == 1) ? 0x1 : 0x0))
  t119 = (v5248 | v5164)
  t120 = concat(0x0, ((v5269 == 0) ? 0x1 : 0x0))
  t121 = (v5386 - v5235)
  t122 = (v5408 - v5400)
  t123 = (v5418 + v5410)
  t124 = (v5653 - v5474)
  t125 = (v5830 - v5474)
  t126 = (v5893 + v5845)
  t127 = (v6148 ^ v6144)
  t128 = (v6150 * v6144)
  t129 = (v6161 >> 0x3c)
  t130 = (v6170 >> 0x20)
  t131 = (v6172 >> (zext<64>(extract<7:0>(v6163)) & 0x3f))
  t132 = (v6179 ^ v6157)
  t133 = (v6203 * v6144)
  t134 = (v6216 ^ v6214)
  t135 = (v6218 * v6214)
  t136 = (v6229 >> 0x3c)
  t137 = (v6238 >> 0x20)
  t138 = (v6240 >> (zext<64>(extract<7:0>(v6231)) & 0x3f))
  t139 = (v6247 ^ v6225)
  t140 = (v6254 * v6214)
  t141 = (v6261 ^ v6210)
  t142 = (v6274 ^ v6272)
  t143 = (v6276 * v6272)
  t144 = (v6287 >> 0x3c)
  t145 = (v6296 >> 0x20)
  t146 = (v6298 >> (zext<64>(extract<7:0>(v6289)) & 0x3f))
  t147 = (v6312 ^ v6265)
  t148 = (v6305 ^ v6283)
  t149 = (v6321 * v6272)
  t150 = (v6328 ^ v6210)
  t151 = (v6339 ^ v6332)
  t152 = (v6378 - v6370)
  t153 = (v6341 | v6314)
  t154 = concat(extract<63:8>(v6392), ((v6397 == 1) ? 0x1 : 0x0))
  t155 = concat(extract<63:8>(v6392), 0x0)
  t156 = (v6410 ^ v6408)
  t157 = (v6412 * v6408)
  t158 = (v6423 >> 0x3c)
  t159 = (v6432 >> 0x20)
  t160 = (v6434 >> (zext<64>(extract<7:0>(v6425)) & 0x3f))
  t161 = (v6441 ^ v6419)
  t162 = (v6448 * v6408)
  t163 = (v6455 ^ v6210)
  t164 = concat(0x0, ((v6474 == 1) ? 0x1 : 0x0))
  t165 = (v6146 ^ v6502)
  t166 = (v6504 * v6502)
  t167 = (v6515 >> 0x3c)
  t168 = (v6524 >> 0x20)
  t169 = (v6526 >> (zext<64>(extract<7:0>(v6517)) & 0x3f))
  t170 = (v6533 ^ v6511)
  t171 = (v6540 * v6502)
  t172 = (v6547 ^ v6210)
  t173 = (v6569 - v5474)
  t174 = (v6603 + v6595)
  t175 = (v6370 + v3025)
  t176 = zext<?>(v6658)
  t177 = zext<?>(v6666)
  t178 = (v6728 * v6709)
  t179 = zext<?>(v6764)
  t180 = (v6797 >> 0x1f)
  t181 = zext<?>(v6808)
  t182 = zext<?>(v6811)
  t183 = concat(0x0, (((~(v6828) & ~(v6832)) == 1) ? 0x1 : 0x0))
  t184 = concat(0x0, (((~(v6845) & ~(v6849)) == 1) ? 0x1 : 0x0))
  t185 = zext<?>(v6853)
  t186 = zext<?>(v6864)
  t187 = zext<?>(v6872)
  t188 = zext<?>(v6881)
  t189 = zext<?>(v6890)
  t190 = (v6882 << 0x1f)
  t191 = (v6921 >> 0x3e)
  t192 = concat(0x0, extract<7:0>(v6923))
  t193 = concat(extract<63:8>(v6898), (((~(v6941) & ~(v6945)) == 1) ? 0x1 : 0x0))
  t194 = zext<?>(v6949)
  t195 = concat(extract<63:8>(v6950), ((v6963 == 1) ? 0x1 : 0x0))
  t196 = concat(0x0, ((((~(v6828) & ~(v6832)) == 1) ? 0x1 : 0x0) & ((v6963 == 1) ? 0x1 : 0x0)))
  t197 = concat(0x0, (((((~(v6828) & ~(v6832)) == 1) ? 0x1 : 0x0) & ((v6963 == 1) ? 0x1 : 0x0)) | (((~(v6941) & ~(v6945)) == 1) ? 0x1 : 0x0)))
  t198 = concat(extract<63:8>(v6898), (((~(v6983) & ~(v6987)) == 1) ? 0x1 : 0x0))
  t199 = zext<?>(v6991)
  t200 = zext<?>(v7000)
  t201 = concat(extract<63:8>(v7001), ((v7014 == 1) ? 0x1 : 0x0))
  t202 = concat(0x0, (extract<7:0>(v6923) + (((((~(v6828) & ~(v6832)) == 1) ? 0x1 : 0x0) & ((v6963 == 1) ? 0x1 : 0x0)) | (((~(v6941) & ~(v6945)) == 1) ? 0x1 : 0x0))))
  t203 = concat(0x0, ((((~(v6845) & ~(v6849)) == 1) ? 0x1 : 0x0) & ((v7014 == 1) ? 0x1 : 0x0)))
  t204 = concat(0x0, (((((~(v6845) & ~(v6849)) == 1) ? 0x1 : 0x0) & ((v7014 == 1) ? 0x1 : 0x0)) | (((~(v6983) & ~(v6987)) == 1) ? 0x1 : 0x0)))
  t205 = concat(0x0, ((((((~(v6845) & ~(v6849)) == 1) ? 0x1 : 0x0) & ((v7014 == 1) ? 0x1 : 0x0)) | (((~(v6983) & ~(v6987)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v6923)))
  t206 = concat(0x0, ((extract<7:0>(v6923) + (((((~(v6828) & ~(v6832)) == 1) ? 0x1 : 0x0) & ((v6963 == 1) ? 0x1 : 0x0)) | (((~(v6941) & ~(v6945)) == 1) ? 0x1 : 0x0))) - ((((((~(v6845) & ~(v6849)) == 1) ? 0x1 : 0x0) & ((v7014 == 1) ? 0x1 : 0x0)) | (((~(v6983) & ~(v6987)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v6923))))
  t207 = (v6905 & v7064)
  t208 = zext<?>(v7074)
  t209 = (v7075 << 0x3e)
  t210 = (v7066 - v6745)
  t211 = (v7084 + v7077)
  t212 = (v7116 - v7108)
  t213 = (v7134 - v6745)
  t214 = (v7264 - v7266)
  t215 = (v7302 * v7268)
  t216 = (v7310 + v7304)
  t217 = -(v7312)
  t218 = (v7308 - v7332)
  t219 = concat(0x0, ((v7475 == 1) ? 0x1 : 0x0))
  t220 = zext<?>(v7479)
  t221 = zext<?>(v7482)
  t222 = zext<?>(v7501)
  t223 = zext<?>(v7527)
  t224 = (v7542 * v7546)
  t225 = (v7554 * v7548)
  t226 = (v7552 * v7546)
  t227 = zext<?>(v7577)
  t228 = zext<?>(v7580)
  t229 = zext<?>(v7588)
  t230 = zext<?>(v7591)
  t231 = (v7599 >> 0x1b)
  t232 = zext<?>(v7608)
  t233 = zext<?>(v7611)
  t234 = concat(0x0, (((~(v7628) & ~(v7632)) == 1) ? 0x1 : 0x0))
  t235 = zext<?>(v7653)
  t236 = zext<?>(v7656)
  t237 = (v7657 << 0x1b)
  t238 = (v7592 | v7667)
  t239 = zext<?>(v7681)
  t240 = (v7546 >> 0x36)
  t241 = concat(extract<63:8>(v7667), (((~(v7698) & ~(v7702)) == 1) ? 0x1 : 0x0))
  t242 = concat(0x0, ((((~(v7628) & ~(v7632)) == 1) ? 0x1 : 0x0) | (((~(v7698) & ~(v7702)) == 1) ? 0x1 : 0x0)))
  t243 = zext<?>(v7714)
  t244 = zext<?>(v7717)
  t245 = zext<?>(v7726)
  t246 = (v7727 << 0x36)
  t247 = (v7674 & v7741)
  t248 = (v7743 | v7734)
  t249 = (v7757 * v7750)
  t250 = (v7548 * v7763)
  t251 = (v7765 + v7571)
  t252 = (v7781 ^ v7777)
  t253 = (v7783 * v7777)
  t254 = (v7794 >> 0x3c)
  t255 = (v7803 >> 0x20)
  t256 = (v7805 >> (zext<64>(extract<7:0>(v7796)) & 0x3f))
  t257 = (v7812 ^ v7790)
  t258 = (v7779 ^ v7826)
  t259 = (v7828 * v7826)
  t260 = (v7839 >> 0x3c)
  t261 = (v7848 >> 0x20)
  t262 = (v7850 >> (zext<64>(extract<7:0>(v7841)) & 0x3f))
  t263 = (v7819 * v7777)
  t264 = (v7857 ^ v7835)
  t265 = (v7868 * v7826)
  t266 = (v7875 ^ v7864)
  t267 = (v7886 ^ v7879)
  t268 = (v7895 + v7888)
  t269 = (v7759 + v7769)
  t270 = zext<?>(v7927)
  t271 = zext<?>(v7936)
  t272 = (v7944 >> 0x1b)
  t273 = concat(0x0, (((~(v7962) & ~(v7966)) == 1) ? 0x1 : 0x0))
  t274 = zext<?>(v7970)
  t275 = zext<?>(v7979)
  t276 = (v7980 << 0x1b)
  t277 = (v7937 | v7990)
  t278 = (v7897 >> 0x36)
  t279 = zext<?>(v8011)
  t280 = zext<?>(v8020)
  t281 = concat(0x0, (((~(v8037) & ~(v8041)) == 1) ? 0x1 : 0x0))
  t282 = concat(0x0, ((v8057 == 1) ? 0x1 : 0x0))
  t283 = zext<?>(v8061)
  t284 = zext<?>(v8069)
  t285 = zext<?>(v8077)
  t286 = (v8078 << 0x36)
  t287 = (v7997 & v8093)
  t288 = (v8095 | v8086)
  t289 = (v8109 * v8102)
  t290 = (v8111 + v7917)
  t291 = (v8123 + v3225)
  t292 = (v8181 & v8191)
  t293 = (v8170 >> 0x28)
  t294 = zext<?>(v8229)
  t295 = zext<?>(v8245)
  t296 = zext<?>(v8269)
  t297 = (v8270 << 0x28)
  t298 = (v8326 - v8285)
  t299 = (v8338 * v8328)
  t300 = (v8345 + v8285)
  t301 = (v8468 * v8475)
  t302 = (v7544 * v8475)
  t303 = (v8509 * v8492)
  t304 = (v8507 * v8475)
  t305 = zext<?>(v8519)
  t306 = zext<?>(v8522)
  t307 = zext<?>(v8530)
  t308 = zext<?>(v8533)
  t309 = (v8541 >> 0x1b)
  t310 = zext<?>(v8552)
  t311 = zext<?>(v8555)
  t312 = concat(0x0, (((~(v8572) & ~(v8576)) == 1) ? 0x1 : 0x0))
  t313 = zext<?>(v8580)
  t314 = zext<?>(v8583)
  t315 = (v8584 << 0x1b)
  t316 = (v8534 | v8594)
  t317 = zext<?>(v8608)
  t318 = (v8616 >> 0x36)
  t319 = concat(extract<63:8>(v8556), (((~(v8627) & ~(v8631)) == 1) ? 0x1 : 0x0))
  t320 = concat(0x0, ((((~(v8572) & ~(v8576)) == 1) ? 0x1 : 0x0) | (((~(v8627) & ~(v8631)) == 1) ? 0x1 : 0x0)))
  t321 = zext<?>(v8643)
  t322 = zext<?>(v8646)
  t323 = zext<?>(v8655)
  t324 = (v8656 << 0x36)
  t325 = (v8601 & v8670)
  t326 = (v8672 | v8663)
  t327 = (v8686 * v8679)
  t328 = (v8692 * v8694)
  t329 = (v8696 + v8515)
  t330 = (v8708 ^ v7879)
  t331 = (v8717 + v8710)
  t332 = (v8688 + v8700)
  t333 = zext<?>(v8758)
  t334 = zext<?>(v8761)
  t335 = zext<?>(v8769)
  t336 = zext<?>(v8772)
  t337 = (v8780 >> 0x1b)
  t338 = zext<?>(v8789)
  t339 = zext<?>(v8792)
  t340 = concat(0x0, (((~(v8809) & ~(v8813)) == 1) ? 0x1 : 0x0))
  t341 = zext<?>(v8817)
  t342 = zext<?>(v8826)
  t343 = zext<?>(v8835)
  t344 = (v8827 << 0x1b)
  t345 = (v8773 | v8843)
  t346 = (v8719 >> 0x36)
  t347 = zext<?>(v8864)
  t348 = (0x844f4 + (v8888 + v8890))
  t349 = concat(0x0, (((~(v8882) & ~(v8886)) == 1) ? 0x1 : 0x0))
  t350 = concat(0x0, ((v8984 == 1) ? 0x1 : 0x0))
  t351 = zext<?>(v8988)
  t352 = zext<?>(v8996)
  t353 = zext<?>(v9004)
  t354 = (v8850 & v9013)
  t355 = (v9005 << 0x36)
  t356 = (v9015 | v9022)
  t357 = (v9036 * v9029)
  t358 = (v9038 + v8739)
  t359 = (v8511 + v8477)
  t360 = (v9103 * v9105)
  t361 = (v9111 * v9105)
  t362 = (v9105 * v9095)
  t363 = (v9123 - v9117)
  t364 = (v9095 - v9117)
  t365 = (v9215 - v9213)
  t366 = (v9225 + v9217)
  t367 = (v9249 - v9241)
  t368 = (v9265 - v9241)
  t369 = (v9285 + v9283)
  t370 = (v9241 + v3025)
  t371 = (v9311 + v9303)
  t372 = (v9344 + v9113)
  t373 = (v9358 + v8888)
  t374 = (v9380 + v9372)
  t375 = (v9402 + v9394)
  t376 = (v8888 + v9416)
  t377 = (v9444 + v9436)
  t378 = (v9107 + v2792)
  t379 = (v9514 + v9506)
  t380 = (v9516 + v8892)
  t381 = (v9700 * v9698)
  t382 = (v9706 >> 0x20)
  t383 = (v9715 >> 0x3c)
  t384 = (v9708 >> (zext<64>(extract<7:0>(v9717)) & 0x3f))
  t385 = (v9724 ^ v9702)
  t386 = (v9733 * v9698)
  t387 = (v9740 ^ v9694)
  t388 = (v9696 << 0x30)
  t389 = (v9751 | v9590)
  t390 = (v9765 * v9744)
  t391 = -(v9767)
  t392 = (v9783 * v9744)
  t393 = (v9789 ^ v9694)
  t394 = (v9791 ^ v9785)
  t395 = (v9805 * v9744)
  t396 = (v9811 - v9807)
  t397 = extract<63:56>(v2048)
  t398 = extract<55:48>(v2048)
  t399 = extract<47:40>(v2048)
  t400 = extract<39:32>(v2048)
  t401 = extract<31:24>(v2048)
  t402 = extract<23:16>(v2048)
  t403 = extract<15:8>(v2048)
  t404 = extract<63:56>(v2050)
  t405 = extract<55:48>(v2050)
  t406 = extract<47:40>(v2050)
  t407 = extract<39:32>(v2050)
  t408 = extract<31:24>(v2050)
  t409 = extract<23:16>(v2050)
  t410 = extract<15:8>(v2050)
  t411 = extract<63:56>(v2054)
  t412 = extract<55:48>(v2054)
  t413 = extract<47:40>(v2054)
  t414 = extract<39:32>(v2054)
  t415 = extract<31:24>(v2054)
  t416 = extract<23:16>(v2054)
  t417 = extract<15:8>(v2054)
  t418 = extract<63:56>(v2058)
  t419 = extract<55:48>(v2058)
  t420 = extract<47:40>(v2058)
  t421 = extract<39:32>(v2058)
  t422 = extract<31:24>(v2058)
  t423 = extract<23:16>(v2058)
  t424 = extract<15:8>(v2058)
  t425 = extract<63:56>(v2056)
  t426 = extract<55:48>(v2056)
  t427 = extract<47:40>(v2056)
  t428 = extract<39:32>(v2056)
  t429 = extract<31:24>(v2056)
  t430 = extract<23:16>(v2056)
  t431 = extract<15:8>(v2056)
  t432 = extract<63:56>(v2051)
  t433 = extract<55:48>(v2051)
  t434 = extract<47:40>(v2051)
  t435 = extract<39:32>(v2051)
  t436 = extract<31:24>(v2051)
  t437 = extract<23:16>(v2051)
  t438 = extract<15:8>(v2051)
  t439 = extract<63:56>(v2053)
  t440 = extract<55:48>(v2053)
  t441 = extract<47:40>(v2053)
  t442 = extract<39:32>(v2053)
  t443 = extract<31:24>(v2053)
  t444 = extract<23:16>(v2053)
  t445 = extract<15:8>(v2053)
  t446 = extract<63:56>(v2055)
  t447 = extract<55:48>(v2055)
  t448 = extract<47:40>(v2055)
  t449 = extract<39:32>(v2055)
  t450 = extract<31:24>(v2055)
  t451 = extract<23:16>(v2055)
  t452 = extract<15:8>(v2055)
  t453 = extract<63:56>(v2057)
  t454 = extract<55:48>(v2057)
  t455 = extract<47:40>(v2057)
  t456 = extract<39:32>(v2057)
  t457 = extract<31:24>(v2057)
  t458 = extract<23:16>(v2057)
  t459 = extract<15:8>(v2057)
  t460 = extract<63:56>(v2403)
  t461 = extract<55:48>(v2403)
  t462 = extract<47:40>(v2403)
  t463 = extract<39:32>(v2403)
  t464 = extract<31:24>(v2403)
  t465 = extract<23:16>(v2403)
  t466 = extract<15:8>(v2403)
  t467 = extract<63:56>(v2059)
  t468 = extract<55:48>(v2059)
  t469 = extract<47:40>(v2059)
  t470 = extract<39:32>(v2059)
  t471 = extract<31:24>(v2059)
  t472 = extract<23:16>(v2059)
  t473 = extract<15:8>(v2059)
  t474 = extract<63:56>(v2049)
  t475 = extract<55:48>(v2049)
  t476 = extract<47:40>(v2049)
  t477 = extract<39:32>(v2049)
  t478 = extract<31:24>(v2049)
  t479 = extract<23:16>(v2049)
  t480 = extract<15:8>(v2049)
  t481 = extract<63:56>(v2794)
  t482 = extract<55:48>(v2794)
  t483 = extract<47:40>(v2794)
  t484 = extract<39:32>(v2794)
  t485 = extract<31:24>(v2794)
  t486 = extract<23:16>(v2794)
  t487 = extract<15:8>(v2794)
  t488 = extract<63:56>(v3052)
  t489 = extract<55:48>(v3052)
  t490 = extract<47:40>(v3052)
  t491 = extract<39:32>(v3052)
  t492 = extract<31:24>(v3052)
  t493 = extract<23:16>(v3052)
  t494 = extract<15:8>(v3052)
  t495 = extract<63:56>(v3065)
  t496 = extract<55:48>(v3065)
  t497 = extract<47:40>(v3065)
  t498 = extract<39:32>(v3065)
  t499 = extract<31:24>(v3065)
  t500 = extract<23:16>(v3065)
  t501 = extract<15:8>(v3065)
  t502 = extract<63:56>(v3091)
  t503 = extract<55:48>(v3091)
  t504 = extract<47:40>(v3091)
  t505 = extract<39:32>(v3091)
  t506 = extract<31:24>(v3091)
  t507 = extract<23:16>(v3091)
  t508 = extract<15:8>(v3091)
  t509 = extract<63:56>(v3104)
  t510 = extract<55:48>(v3104)
  t511 = extract<47:40>(v3104)
  t512 = extract<39:32>(v3104)
  t513 = extract<31:24>(v3104)
  t514 = extract<23:16>(v3104)
  t515 = extract<15:8>(v3104)
  t516 = extract<63:56>(v3130)
  t517 = extract<55:48>(v3130)
  t518 = extract<47:40>(v3130)
  t519 = extract<39:32>(v3130)
  t520 = extract<31:24>(v3130)
  t521 = extract<23:16>(v3130)
  t522 = extract<15:8>(v3130)
  t523 = extract<63:56>(v3156)
  t524 = extract<55:48>(v3156)
  t525 = extract<47:40>(v3156)
  t526 = extract<39:32>(v3156)
  t527 = extract<31:24>(v3156)
  t528 = extract<23:16>(v3156)
  t529 = extract<15:8>(v3156)
  t530 = extract<63:56>(v3169)
  t531 = extract<55:48>(v3169)
  t532 = extract<47:40>(v3169)
  t533 = extract<39:32>(v3169)
  t534 = extract<31:24>(v3169)
  t535 = extract<23:16>(v3169)
  t536 = extract<15:8>(v3169)
  t537 = extract<63:56>(v3182)
  t538 = extract<55:48>(v3182)
  t539 = extract<47:40>(v3182)
  t540 = extract<39:32>(v3182)
  t541 = extract<31:24>(v3182)
  t542 = extract<23:16>(v3182)
  t543 = extract<15:8>(v3182)
  t544 = extract<63:56>(v3195)
  t545 = extract<55:48>(v3195)
  t546 = extract<47:40>(v3195)
  t547 = extract<39:32>(v3195)
  t548 = extract<31:24>(v3195)
  t549 = extract<23:16>(v3195)
  t550 = extract<15:8>(v3195)
  t551 = extract<31:0>(v3225)
  t552 = (v3231 & 0x7fffffff)
  t553 = (v3242 & 0x7fffffff)
  t554 = extract<63:56>(v3225)
  t555 = extract<55:48>(v3225)
  t556 = extract<47:40>(v3225)
  t557 = extract<39:32>(v3225)
  t558 = extract<31:24>(v3225)
  t559 = extract<23:16>(v3225)
  t560 = extract<15:8>(v3225)
  t561 = extract<31:0>(v3299)
  t562 = (v3306 & 0x7fffffff)
  t563 = (v3342 & 0x7fffffff)
  t564 = extract<7:0>(v3381)
  t565 = zext<?>(v3486)
  t566 = (extract<31:0>(v4445) + zext<?>(v4454))
  t567 = extract<63:56>(v4499)
  t568 = extract<55:48>(v4499)
  t569 = extract<47:40>(v4499)
  t570 = extract<39:32>(v4499)
  t571 = extract<31:24>(v4499)
  t572 = extract<23:16>(v4499)
  t573 = extract<15:8>(v4499)
  t574 = extract<63:56>(v4826)
  t575 = extract<55:48>(v4826)
  t576 = extract<47:40>(v4826)
  t577 = extract<39:32>(v4826)
  t578 = extract<31:24>(v4826)
  t579 = extract<23:16>(v4826)
  t580 = extract<15:8>(v4826)
  t581 = (v4921 - v4928)
  t582 = (extract<31:0>(v4947) & extract<31:0>(v4868))
  t583 = extract<63:56>(v4992)
  t584 = extract<55:48>(v4992)
  t585 = extract<47:40>(v4992)
  t586 = extract<39:32>(v4992)
  t587 = extract<31:24>(v4991)
  t588 = extract<23:16>(v4991)
  t589 = extract<15:8>(v4991)
  t590 = extract<63:56>(v5157)
  t591 = extract<55:48>(v5157)
  t592 = extract<47:40>(v5157)
  t593 = extract<39:32>(v5157)
  t594 = extract<31:24>(v5157)
  t595 = extract<23:16>(v5157)
  t596 = extract<15:8>(v5157)
  t597 = ((v5253 == 1) ? 0x1 : 0x0)
  t598 = extract<31:0>(v5255)
  t599 = extract<63:56>(v6188)
  t600 = extract<55:48>(v6188)
  t601 = extract<47:40>(v6188)
  t602 = extract<39:32>(v6188)
  t603 = extract<31:24>(v6188)
  t604 = extract<23:16>(v6188)
  t605 = extract<15:8>(v6188)
  t606 = (v6459 - v6466)
  t607 = extract<63:56>(v6551)
  t608 = extract<55:48>(v6551)
  t609 = extract<47:40>(v6551)
  t610 = extract<39:32>(v6551)
  t611 = extract<31:24>(v6551)
  t612 = extract<23:16>(v6551)
  t613 = extract<15:8>(v6551)
  t614 = extract<63:56>(v6633)
  t615 = extract<55:48>(v6633)
  t616 = extract<47:40>(v6633)
  t617 = extract<39:32>(v6633)
  t618 = extract<31:24>(v6633)
  t619 = extract<23:16>(v6633)
  t620 = extract<15:8>(v6633)
  t621 = extract<31:0>(v6656)
  t622 = extract<63:56>(v6709)
  t623 = extract<55:48>(v6709)
  t624 = extract<47:40>(v6709)
  t625 = extract<39:32>(v6709)
  t626 = extract<31:24>(v6709)
  t627 = extract<23:16>(v6709)
  t628 = extract<15:8>(v6709)
  t629 = extract<63:56>(v6730)
  t630 = extract<55:48>(v6730)
  t631 = extract<47:40>(v6730)
  t632 = extract<39:32>(v6730)
  t633 = extract<31:24>(v6730)
  t634 = extract<23:16>(v6730)
  t635 = extract<15:8>(v6730)
  t636 = (v6666 & 0x7fffffff)
  t637 = extract<31:0>(v6801)
  t638 = -(v6764)
  t639 = (v6808 + extract<31:0>(v6834))
  t640 = (v6853 & 0x7fffffff)
  t641 = (v6853 - v6811)
  t642 = (v6872 - extract<31:0>(v6851))
  t643 = (0x7fffffff & v6881)
  t644 = -(v6864)
  t645 = (extract<31:0>(v6801) + extract<31:0>(v6834))
  t646 = (v6949 & 0x7fffffff)
  t647 = (v6890 - v6864)
  t648 = (v6811 + extract<31:0>(v6851))
  t649 = -(v6991)
  t650 = (v7000 & 0x7fffffff)
  t651 = ((extract<7:0>(v6923) + (((((~(v6828) & ~(v6832)) == 1) ? 0x1 : 0x0) & ((v6963 == 1) ? 0x1 : 0x0)) | (((~(v6941) & ~(v6945)) == 1) ? 0x1 : 0x0))) - ((((((~(v6845) & ~(v6849)) == 1) ? 0x1 : 0x0) & ((v7014 == 1) ? 0x1 : 0x0)) | (((~(v6983) & ~(v6987)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v6923)))
  t652 = zext<?>(v7073)
  t653 = extract<63:56>(v7245)
  t654 = extract<55:48>(v7245)
  t655 = extract<47:40>(v7245)
  t656 = extract<39:32>(v7245)
  t657 = extract<31:24>(v7245)
  t658 = extract<23:16>(v7245)
  t659 = extract<15:8>(v7245)
  t660 = extract<63:56>(v7443)
  t661 = extract<55:48>(v7443)
  t662 = extract<47:40>(v7443)
  t663 = extract<39:32>(v7443)
  t664 = extract<31:24>(v7443)
  t665 = extract<23:16>(v7443)
  t666 = extract<15:8>(v7443)
  t667 = (v7479 & extract<31:0>(v7477))
  t668 = (v7482 | 0x1)
  t669 = (0x1 & v7501)
  t670 = extract<63:56>(v7556)
  t671 = extract<55:48>(v7556)
  t672 = extract<47:40>(v7556)
  t673 = extract<39:32>(v7556)
  t674 = extract<31:24>(v7556)
  t675 = extract<23:16>(v7556)
  t676 = extract<15:8>(v7556)
  t677 = extract<31:0>(v7546)
  t678 = (v7577 & 0x7ffffff)
  t679 = extract<31:0>((0x7ffffe8 + v7546))
  t680 = (v7588 & 0x7ffffff)
  t681 = extract<31:0>(v7601)
  t682 = (v7608 & 0x7ffffff)
  t683 = (v7580 - v7591)
  t684 = extract<31:0>((v7601 + v7575))
  t685 = (v7653 + extract<31:0>(v7634))
  t686 = (v7656 & 0x7ffffff)
  t687 = (v7611 - v7681)
  t688 = ((((~(v7628) & ~(v7632)) == 1) ? 0x1 : 0x0) | (((~(v7698) & ~(v7702)) == 1) ? 0x1 : 0x0))
  t689 = zext<?>(v7713)
  t690 = (v7714 + extract<31:0>(v7689))
  t691 = (v7717 - 0x1)
  t692 = (extract<31:0>(v7925) + extract<31:0>(v7897))
  t693 = (v7927 & 0x7ffffff)
  t694 = (v7580 - v7936)
  t695 = (extract<31:0>(v7946) + extract<31:0>(v7968))
  t696 = (extract<31:0>(v7601) + v7970)
  t697 = (extract<31:0>(v8004) + extract<31:0>(v7689))
  t698 = (v7979 & 0x7ffffff)
  t699 = (v7611 - v8020)
  t700 = (v7970 & 0x7ffffff)
  t701 = (extract<31:0>(v8059) & extract<31:0>(v7968))
  t702 = (v8061 | extract<31:0>(v8043))
  t703 = (v8069 + v8011)
  t704 = extract<63:56>(v8147)
  t705 = extract<55:48>(v8147)
  t706 = extract<47:40>(v8147)
  t707 = extract<39:32>(v8147)
  t708 = extract<31:24>(v8147)
  t709 = extract<23:16>(v8147)
  t710 = extract<15:8>(v8147)
  t711 = extract<31:0>(v8220)
  t712 = (extract<31:0>(v8220) + zext<?>(v8239))
  t713 = (v8245 - (v8229 + zext<?>(v8263)))
  t714 = extract<63:56>(v8477)
  t715 = extract<55:48>(v8477)
  t716 = extract<47:40>(v8477)
  t717 = extract<39:32>(v8477)
  t718 = extract<31:24>(v8477)
  t719 = extract<23:16>(v8477)
  t720 = extract<15:8>(v8477)
  t721 = extract<63:56>(v8492)
  t722 = extract<55:48>(v8492)
  t723 = extract<47:40>(v8492)
  t724 = extract<39:32>(v8492)
  t725 = extract<31:24>(v8492)
  t726 = extract<23:16>(v8492)
  t727 = extract<15:8>(v8492)
  t728 = extract<31:0>(v8475)
  t729 = (v8519 & 0x7ffffff)
  t730 = extract<31:0>((0xffffffffffffffff + v8475))
  t731 = (v8530 & 0x7ffffff)
  t732 = extract<31:0>(v8545)
  t733 = (v8552 & 0x7ffffff)
  t734 = (v8522 - v8533)
  t735 = extract<31:0>((v8545 + v7575))
  t736 = (v8580 + extract<31:0>(v8578))
  t737 = (v8583 & 0x7ffffff)
  t738 = (v8555 - v8608)
  t739 = ((((~(v8572) & ~(v8576)) == 1) ? 0x1 : 0x0) | (((~(v8627) & ~(v8631)) == 1) ? 0x1 : 0x0))
  t740 = zext<?>(v8642)
  t741 = (v8643 + extract<31:0>(v8618))
  t742 = (v8646 - 0x1)
  t743 = extract<63:56>(v8739)
  t744 = extract<55:48>(v8739)
  t745 = extract<47:40>(v8739)
  t746 = extract<39:32>(v8739)
  t747 = extract<31:24>(v8739)
  t748 = extract<23:16>(v8739)
  t749 = extract<15:8>(v8739)
  t750 = extract<31:0>(v8719)
  t751 = (v8758 & 0x7ffffff)
  t752 = extract<31:0>((v8719 + v8543))
  t753 = (v8769 & 0x7ffffff)
  t754 = extract<31:0>(v8782)
  t755 = (v8789 & 0x7ffffff)
  t756 = (v8761 - v8772)
  t757 = (extract<31:0>(v8545) + extract<31:0>(v8815))
  t758 = (extract<31:0>(v8782) + v8817)
  t759 = (0x7ffffff & v8826)
  t760 = (extract<31:0>(v8857) + extract<31:0>(v8618))
  t761 = (v8792 - v8835)
  t762 = extract<63:56>(v8892)
  t763 = extract<55:48>(v8892)
  t764 = extract<47:40>(v8892)
  t765 = extract<39:32>(v8892)
  t766 = extract<31:24>(v8892)
  t767 = extract<23:16>(v8892)
  t768 = extract<15:8>(v8892)
  t769 = extract<63:56>(v8907)
  t770 = extract<55:48>(v8907)
  t771 = extract<47:40>(v8907)
  t772 = extract<39:32>(v8907)
  t773 = extract<31:24>(v8907)
  t774 = extract<23:16>(v8907)
  t775 = extract<15:8>(v8907)
  t776 = extract<63:56>(v8920)
  t777 = extract<55:48>(v8920)
  t778 = extract<47:40>(v8920)
  t779 = extract<39:32>(v8920)
  t780 = extract<31:24>(v8920)
  t781 = extract<23:16>(v8920)
  t782 = extract<15:8>(v8920)
  t783 = extract<63:56>(v8933)
  t784 = extract<55:48>(v8933)
  t785 = extract<47:40>(v8933)
  t786 = extract<39:32>(v8933)
  t787 = extract<31:24>(v8933)
  t788 = extract<23:16>(v8933)
  t789 = extract<15:8>(v8933)
  t790 = extract<63:56>(v8349)
  t791 = extract<55:48>(v8349)
  t792 = extract<47:40>(v8349)
  t793 = extract<39:32>(v8349)
  t794 = extract<31:24>(v8349)
  t795 = extract<23:16>(v8349)
  t796 = extract<15:8>(v8349)
  t797 = (v8817 & 0x7ffffff)
  t798 = (extract<31:0>(v8986) & extract<31:0>(v8815))
  t799 = (v8988 | extract<31:0>(v8970))
  t800 = (v8996 + v8864)
  t801 = extract<63:56>(v9072)
  t802 = extract<55:48>(v9072)
  t803 = extract<47:40>(v9072)
  t804 = extract<39:32>(v9072)
  t805 = extract<31:24>(v9072)
  t806 = extract<23:16>(v9072)
  t807 = extract<15:8>(v9072)
  t808 = extract<63:56>(v9194)
  t809 = extract<55:48>(v9194)
  t810 = extract<47:40>(v9194)
  t811 = extract<39:32>(v9194)
  t812 = extract<31:24>(v9194)
  t813 = extract<23:16>(v9194)
  t814 = extract<15:8>(v9194)
  t815 = extract<63:56>(v9325)
  t816 = extract<55:48>(v9325)
  t817 = extract<47:40>(v9325)
  t818 = extract<39:32>(v9325)
  t819 = extract<31:24>(v9325)
  t820 = extract<23:16>(v9325)
  t821 = extract<15:8>(v9325)
  t822 = extract<63:56>(v9572)
  t823 = extract<55:48>(v9572)
  t824 = extract<47:40>(v9572)
  t825 = extract<39:32>(v9572)
  t826 = extract<31:24>(v9572)
  t827 = extract<23:16>(v9572)
  t828 = extract<15:8>(v9572)
  t829 = extract<63:56>(v9580)
  t830 = extract<55:48>(v9580)
  t831 = extract<47:40>(v9580)
  t832 = extract<39:32>(v9580)
  t833 = extract<31:24>(v9580)
  t834 = extract<23:16>(v9580)
  t835 = extract<15:8>(v9580)
  t836 = extract<63:56>(v9612)
  t837 = extract<55:48>(v9612)
  t838 = extract<47:40>(v9612)
  t839 = extract<39:32>(v9612)
  t840 = extract<31:24>(v9612)
  t841 = extract<23:16>(v9612)
  t842 = extract<15:8>(v9612)
  t843 = extract<63:56>(v9610)
  t844 = extract<55:48>(v9610)
  t845 = extract<47:40>(v9610)
  t846 = extract<39:32>(v9610)
  t847 = extract<31:24>(v9610)
  t848 = extract<23:16>(v9610)
  t849 = extract<15:8>(v9610)
  t850 = extract<7:0>(v9758)
  t851 = (0x2 * extract<7:0>(v9758))
  t852 = (0x3 * extract<7:0>(v9758))
  t853 = (0x4 * extract<7:0>(v9758))
  t854 = (0x5 * extract<7:0>(v9758))
  t855 = (0x6 * extract<7:0>(v9758))
  t856 = (0x7 * extract<7:0>(v9758))
  t857 = (0x8 * extract<7:0>(v9758))
  t858 = (0x9 * extract<7:0>(v9758))
  t859 = (0xa * extract<7:0>(v9758))
  t860 = (0xb * extract<7:0>(v9758))
  t861 = (0xc * extract<7:0>(v9758))
  t862 = (0xd * extract<7:0>(v9758))
  t863 = (0xe * extract<7:0>(v9758))
  t864 = (0xf * extract<7:0>(v9758))
  t865 = (0x10 * extract<7:0>(v9758))
  t866 = (0x11 * extract<7:0>(v9758))
  t867 = (0x12 * extract<7:0>(v9758))
  t868 = (0x13 * extract<7:0>(v9758))
  t869 = (0x14 * extract<7:0>(v9758))
  t870 = (0x15 * extract<7:0>(v9758))
  t871 = (0x16 * extract<7:0>(v9758))
  t872 = (0x17 * extract<7:0>(v9758))
  t873 = (0x18 * extract<7:0>(v9758))
  t874 = (0x19 * extract<7:0>(v9758))
  t875 = (0x1a * extract<7:0>(v9758))
  t876 = (0x1b * extract<7:0>(v9758))
  t877 = (0x1c * extract<7:0>(v9758))
  t878 = (0x1d * extract<7:0>(v9758))
  t879 = (0x1e * extract<7:0>(v9758))
  t880 = (0x1f * extract<7:0>(v9758))
  t881 = (0x20 * extract<7:0>(v9758))
  t882 = (0x21 * extract<7:0>(v9758))
  t883 = (0x22 * extract<7:0>(v9758))
  t884 = (0x23 * extract<7:0>(v9758))
  t885 = (0x24 * extract<7:0>(v9758))
  t886 = (0x25 * extract<7:0>(v9758))
  t887 = (0x26 * extract<7:0>(v9758))
  t888 = (0x27 * extract<7:0>(v9758))
  t889 = (0x28 * extract<7:0>(v9758))
  t890 = (0x29 * extract<7:0>(v9758))
  t891 = (0x2a * extract<7:0>(v9758))
  t892 = (0x2b * extract<7:0>(v9758))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1400a57dc: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140bb8340: mov rbp, rsp
    rbp = v2770;

    // 0x140bb834a: mov r13, qword ptr [r12 + 0xc0]
    r13 = v2390;

    // 0x140bb8352: mov rsi, qword ptr [r12 + 0xf8]
    rsi = v2053;

    // 0x140bb835e: mov r9, qword ptr [r12 + 0x198]
    r9 = v2731;

    // 0x140bb839d: mov r8, rcx
    r8 = v2861;

    // 0x140bb83b1: mov rcx, rsi
    rcx = v2794;

    // 0x140bb83b4: sub rcx, r13
    rcx = t1;

    // 0x140bb83b7: add rcx, rax
    rcx = t2;

    // 0x140bb83ba: sub rcx, r10
    rcx = t3;

    // 0x140bb83c7: add rdx, rcx
    rdx = t4;

    // 0x140bb83ee: mov rsi, r9
    rsi = v2807;

    // 0x140bb8402: mov r8, r9
    r8 = v2973;

    // 0x140bb8408: sub r8, rdx
    r8 = v2983;

    // 0x140bb841b: add r10, rdx
    r10 = v3009;

    // 0x140bb841e: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x140bb842d: mov r8, rcx
    r8 = v2969;

    // 0x140bb8430: add r10, r11
    r10 = v3017;

    // 0x140bb8433: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x140bb843c: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x140bb8451: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x140bb845d: mov rdx, qword ptr [r12 + 0x88]
    rdx = v2058;

    // 0x140bb8469: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x140bb8475: mov rax, qword ptr [r12 + 0xe8]
    rax = v2051;

    // 0x140bb8484: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x140bb8490: mov rax, qword ptr [r12 + 0x100]
    rax = v2055;

    // 0x140bb849f: mov rax, qword ptr [r12 + 0x150]
    rax = v2403;

    // 0x140bb84ab: mov rax, qword ptr [r12 + 0x158]
    rax = v2059;

    // 0x140bb84b7: mov rax, qword ptr [r12 + 0x170]
    rax = v2049;

    // 0x140bb84ef: imul rdi, rdx
    rdi = t5;

    // 0x140bb84f8: mov r15d, edi
    r15 = t6;

    // 0x140bb84fb: and r15d, ebx
    r15 = t7;

    // 0x140bb84fe: lea r11d, [rax + rdi]
    r11 = t8;

    // 0x140bb8502: and r11d, ebx
    r11 = t9;

    // 0x140bb850c: mov r12, rax
    r12 = v3210;

    // 0x140bb850f: mov rsi, rax
    rsi = v3210;

    // 0x140bb851d: mov rax, rdi
    rax = v3225;

    // 0x140bb8527: shr rax, 0x1f
    rax = t10;

    // 0x140bb852b: mov edx, eax
    rdx = t11;

    // 0x140bb852d: and edx, ebx
    rdx = t12;

    // 0x140bb853c: add eax, r12d
    rax = t13;

    // 0x140bb853f: mov r15d, eax
    r15 = t13;

    // 0x140bb8542: shl rax, 0x1f
    rax = t14;

    // 0x140bb8546: or r11, rax
    r11 = t15;

    // 0x140bb854d: shr rdi, 0x3e
    rdi = t16;

    // 0x140bb8551: add dil, sil
    rdi = v3374;

    // 0x140bb8554: and r15d, ebx
    r15 = t17;

    // 0x140bb8564: sete dl
    rdx = t18;

    // 0x140bb856d: add r14b, dil
    r14 = t19;

    // 0x140bb857a: and r11, rax
    r11 = t20;

    // 0x140bb858a: mov rcx, rax
    rcx = v3449;

    // 0x140bb8597: add rcx, r11
    rcx = t21;

    // 0x140bb859a: movzx edx, r14b
    rdx = t22;

    // 0x140bb859e: shl rdx, 0x3e
    rdx = t23;

    // 0x140bb85a2: add rcx, rdx
    rcx = t24;

    // 0x140bb85ad: sub rax, rcx
    rax = v3505;

    // 0x140bb85b3: add r10, rcx
    r10 = v3525;

    // 0x140bb85ba: add r10, rax
    r10 = v3533;

    // 0x140bb85c7: mov rsi, qword ptr [rbp - 0x38]
    rsi = v2807;

    // 0x140bb85e0: mov rdx, rcx
    rdx = v3581;

    // 0x140bb85fc: mov r13, qword ptr [rbp - 0x40]
    r13 = v3117;

    // 0x140bb8603: mov rax, rcx
    rax = v3604;

    // 0x140bb8606: mov r12, rcx
    r12 = v3604;

    // 0x140bb8621: imul rcx, rax
    rcx = v3626;

    // 0x140bb8653: mov rbx, rdi
    rbx = v3598;

    // 0x140bb8656: xor rbx, rdx
    rbx = v3703;

    // 0x140bb865d: mov rcx, rbx
    rcx = v3714;

    // 0x140bb8664: mov r14, rbx
    r14 = v3714;

    // 0x140bb868c: mov rdx, rdi
    rdx = v3598;

    // 0x140bb868f: xor rdx, rax
    rdx = v3764;

    // 0x140bb8696: mov rcx, rdx
    rcx = v3775;

    // 0x140bb869d: mov r15, rdx
    r15 = v3775;

    // 0x140bb86bb: mov rdx, rdi
    rdx = v3598;

    // 0x140bb86be: mov r9, rdi
    r9 = v3598;

    // 0x140bb86c8: xor rdx, rax
    rdx = v3822;

    // 0x140bb86cf: mov rcx, rdx
    rcx = v3846;

    // 0x140bb86d6: mov rbx, rdx
    rbx = v3846;

    // 0x140bb8722: or rax, rcx
    rax = v3877;

    // 0x140bb8733: mov rdx, r9
    rdx = v3826;

    // 0x140bb8736: xor rdx, rax
    rdx = v3958;

    // 0x140bb873d: mov rcx, rdx
    rcx = v3969;

    // 0x140bb8744: mov rbx, rdx
    rbx = v3969;

    // 0x140bb878b: imul r11, rax
    r11 = v3745;

    // 0x140bb8792: mov rbx, qword ptr [rbp - 8]
    rbx = v2861;

    // 0x140bb87a7: lea rdx, [rdi + rcx]
    rdx = v3935;

    // 0x140bb87be: mov r9, r8
    r9 = v3042;

    // 0x140bb87c9: sub r12, r10
    r12 = v4123;

    // 0x140bb87dc: add rdi, rcx
    rdi = v4166;

    // 0x140bb87df: add rdi, r10
    rdi = v4174;

    // 0x140bb87e7: add rdi, rax
    rdi = v4182;

    // 0x140bb881b: mov rsi, qword ptr [rbp - 0x10]
    rsi = v3104;

    // 0x140bb881f: mov rax, rsi
    rax = v4249;

    // 0x140bb8822: shr rax, 0x29
    rax = t25;

    // 0x140bb8826: mov rdx, qword ptr [rbp - 0x48]
    rdx = v3143;

    // 0x140bb882e: mov r11, rdx
    r11 = v4260;

    // 0x140bb8831: mov rdi, rdx
    rdi = v4260;

    // 0x140bb883c: add r11, rax
    r11 = v4262;

    // 0x140bb884d: mov rax, rdi
    rax = v4268;

    // 0x140bb8853: and rdx, rsi
    rdx = t26;

    // 0x140bb8859: mov r12, r11
    r12 = v4281;

    // 0x140bb8864: add r11, rax
    r11 = v4311;

    // 0x140bb886a: mov rsi, r11
    rsi = v4332;

    // 0x140bb886d: mov rdi, qword ptr [rbp - 0x30]
    rdi = v3169;

    // 0x140bb8874: add rsi, rsi
    rsi = v4352;

    // 0x140bb8877: lea rax, [r11 + rdi]
    rax = v4350;

    // 0x140bb887b: mov rdx, rax
    rdx = v4367;

    // 0x140bb887e: sub rax, rsi
    rax = v4367;

    // 0x140bb8885: mov r15, r11
    r15 = v4332;

    // 0x140bb888f: mov rsi, rdi
    rsi = v4350;

    // 0x140bb8892: shr rdi, 0x24
    rdi = t27;

    // 0x140bb8896: mov r8, rdi
    r8 = v4404;

    // 0x140bb8899: mov rdi, r11
    rdi = v4332;

    // 0x140bb88b0: and rdx, r8
    rdx = t28;

    // 0x140bb88b3: shr rsi, 0x25
    rsi = t29;

    // 0x140bb88ba: adc r15d, esi
    r15 = t30;

    // 0x140bb88bd: and rax, r8
    rax = t31;

    // 0x140bb88c3: sbb r15d, r11d
    r15 = t30;

    // 0x140bb88c6: shl r15, 0x25
    r15 = t32;

    // 0x140bb88ca: or r15, rax
    r15 = t33;

    // 0x140bb88db: add rcx, r10
    rcx = v4517;

    // 0x140bb88de: mov rax, r15
    rax = v4499;

    // 0x140bb88e1: sub rax, rcx
    rax = t34;

    // 0x140bb88ee: add rdx, rax
    rdx = t35;

    // 0x140bb8902: add rax, rdx
    rax = v4555;

    // 0x140bb8916: mov r10, qword ptr [rbp - 0x60]
    r10 = v3182;

    // 0x140bb891a: mov r8, r10
    r8 = v4588;

    // 0x140bb891d: xor r8, rdx
    r8 = t36;

    // 0x140bb8920: imul r8, rdx
    r8 = t37;

    // 0x140bb8924: mov rcx, r8
    rcx = v4599;

    // 0x140bb8927: shr rcx, 0x3c
    rcx = t38;

    // 0x140bb892b: mov rax, r8
    rax = v4599;

    // 0x140bb892e: shr rax, 0x20
    rax = t39;

    // 0x140bb8932: shr rax, cl
    rax = t40;

    // 0x140bb893f: mov rdi, r10
    rdi = v4588;

    // 0x140bb8942: mov r11, r10
    r11 = v4588;

    // 0x140bb8945: xor rdi, rsi
    rdi = t41;

    // 0x140bb8948: imul rdi, rsi
    rdi = t42;

    // 0x140bb894c: mov rcx, rdi
    rcx = v4641;

    // 0x140bb894f: shr rcx, 0x3c
    rcx = t43;

    // 0x140bb8953: mov r10, rdi
    r10 = v4641;

    // 0x140bb8956: shr r10, 0x20
    r10 = t44;

    // 0x140bb895a: shr r10, cl
    r10 = t45;

    // 0x140bb895d: xor rax, r8
    rax = t46;

    // 0x140bb8960: imul rax, rdx
    rax = t47;

    // 0x140bb8964: xor r10, rdi
    r10 = t48;

    // 0x140bb8967: imul r10, rsi
    r10 = t49;

    // 0x140bb8975: mov rdi, r11
    rdi = v4632;

    // 0x140bb8978: xor rdi, rsi
    rdi = t50;

    // 0x140bb897b: imul rdi, rsi
    rdi = t51;

    // 0x140bb897f: mov rcx, rdi
    rcx = v4703;

    // 0x140bb8982: shr rcx, 0x3c
    rcx = t52;

    // 0x140bb8986: mov rdx, rdi
    rdx = v4703;

    // 0x140bb8989: shr rdx, 0x20
    rdx = t53;

    // 0x140bb898d: shr rdx, cl
    rdx = t54;

    // 0x140bb8990: xor rdx, rdi
    rdx = t55;

    // 0x140bb8993: imul rdx, rsi
    rdx = t56;

    // 0x140bb8997: xor rdx, rax
    rdx = t57;

    // 0x140bb89a4: mov rdi, r11
    rdi = v4632;

    // 0x140bb89a7: xor rdi, rsi
    rdi = t58;

    // 0x140bb89aa: imul rdi, rsi
    rdi = t59;

    // 0x140bb89ae: mov rcx, rdi
    rcx = v4761;

    // 0x140bb89b1: shr rcx, 0x3c
    rcx = t60;

    // 0x140bb89b5: mov r8, rdi
    r8 = v4761;

    // 0x140bb89b8: shr r8, 0x20
    r8 = t61;

    // 0x140bb89bc: shr r8, cl
    r8 = t62;

    // 0x140bb89c9: xor rcx, rdx
    rcx = t63;

    // 0x140bb89cc: xor r8, rdi
    r8 = t64;

    // 0x140bb89cf: imul r8, rsi
    r8 = t65;

    // 0x140bb89d3: xor r8, rax
    r8 = t66;

    // 0x140bb89e0: xor rsi, r8
    rsi = t67;

    // 0x140bb89e3: xor r10, rax
    r10 = t68;

    // 0x140bb89f7: add rdx, r10
    rdx = t69;

    // 0x140bb89fd: or rsi, rcx
    rsi = t70;

    // 0x140bb8a00: sete r8b
    r8 = t71;

    // 0x140bb8a0e: mov rdi, r11
    rdi = v4632;

    // 0x140bb8a11: xor rdi, rsi
    rdi = t72;

    // 0x140bb8a14: imul rdi, rsi
    rdi = t73;

    // 0x140bb8a18: mov rcx, rdi
    rcx = v4881;

    // 0x140bb8a1b: shr rcx, 0x3c
    rcx = t74;

    // 0x140bb8a1f: mov r10, rdi
    r10 = v4881;

    // 0x140bb8a22: shr r10, 0x20
    r10 = t75;

    // 0x140bb8a26: shr r10, cl
    r10 = t76;

    // 0x140bb8a29: xor r10, rdi
    r10 = t77;

    // 0x140bb8a2c: imul r10, rsi
    r10 = t78;

    // 0x140bb8a30: xor r10, rax
    r10 = t79;

    // 0x140bb8a42: sete cl
    rcx = t80;

    // 0x140bb8a45: mov rdi, rcx
    rdi = v4945;

    // 0x140bb8a52: mov r15, qword ptr [rbp - 0x58]
    r15 = v3065;

    // 0x140bb8a56: mov rsi, r15
    rsi = v4951;

    // 0x140bb8a59: xor rsi, rax
    rsi = t81;

    // 0x140bb8a5c: imul rsi, rax
    rsi = t82;

    // 0x140bb8a60: mov rcx, rsi
    rcx = v4962;

    // 0x140bb8a63: shr rcx, 0x3c
    rcx = t83;

    // 0x140bb8a67: mov r10, rsi
    r10 = v4962;

    // 0x140bb8a6a: shr r10, 0x20
    r10 = t84;

    // 0x140bb8a6e: shr r10, cl
    r10 = t85;

    // 0x140bb8a71: and edi, r8d
    rdi = t86;

    // 0x140bb8a74: mov r11, rdi
    r11 = v4992;

    // 0x140bb8a7b: xor r10, rsi
    r10 = t87;

    // 0x140bb8a7e: imul r10, rax
    r10 = t88;

    // 0x140bb8a8c: mov rdi, r15
    rdi = v4951;

    // 0x140bb8a8f: xor rdi, rsi
    rdi = t89;

    // 0x140bb8a92: imul rdi, rsi
    rdi = t90;

    // 0x140bb8a96: mov rcx, rdi
    rcx = v5034;

    // 0x140bb8a99: shr rcx, 0x3c
    rcx = t91;

    // 0x140bb8a9d: mov rax, rdi
    rax = v5034;

    // 0x140bb8aa0: shr rax, 0x20
    rax = t92;

    // 0x140bb8aa4: shr rax, cl
    rax = t93;

    // 0x140bb8aa7: xor rax, rdi
    rax = t94;

    // 0x140bb8aaa: imul rax, rsi
    rax = t95;

    // 0x140bb8aae: xor r10, rax
    r10 = t96;

    // 0x140bb8abb: mov rdi, r15
    rdi = v4951;

    // 0x140bb8abe: xor rdi, rsi
    rdi = t97;

    // 0x140bb8ac1: imul rdi, rsi
    rdi = t98;

    // 0x140bb8ac5: mov rcx, rdi
    rcx = v5092;

    // 0x140bb8ac8: shr rcx, 0x3c
    rcx = t99;

    // 0x140bb8acc: mov r8, rdi
    r8 = v5092;

    // 0x140bb8acf: shr r8, 0x20
    r8 = t100;

    // 0x140bb8ad3: shr r8, cl
    r8 = t101;

    // 0x140bb8ae0: xor rcx, r10
    rcx = t102;

    // 0x140bb8ae3: xor r8, rdi
    r8 = t103;

    // 0x140bb8ae6: imul r8, rsi
    r8 = t104;

    // 0x140bb8aea: xor r8, rax
    r8 = t105;

    // 0x140bb8af7: xor rsi, r8
    rsi = t106;

    // 0x140bb8afa: or rsi, rcx
    rsi = t107;

    // 0x140bb8afd: mov r9, rsi
    r9 = v5157;

    // 0x140bb8b11: mov rdi, r15
    rdi = v4951;

    // 0x140bb8b14: xor rdi, rsi
    rdi = t108;

    // 0x140bb8b17: imul rdi, rsi
    rdi = t109;

    // 0x140bb8b1b: mov rcx, rdi
    rcx = v5188;

    // 0x140bb8b1e: shr rcx, 0x3c
    rcx = t110;

    // 0x140bb8b22: mov r8, rdi
    r8 = v5188;

    // 0x140bb8b25: shr r8, 0x20
    r8 = t111;

    // 0x140bb8b29: shr r8, cl
    r8 = t112;

    // 0x140bb8b2c: xor r8, rdi
    r8 = t113;

    // 0x140bb8b2f: imul r8, rsi
    r8 = t114;

    // 0x140bb8b33: xor r8, rax
    r8 = t115;

    // 0x140bb8b36: imul rdx, r11
    rdx = t116;

    // 0x140bb8b46: xor rax, r8
    rax = t117;

    // 0x140bb8b49: sete cl
    rcx = t118;

    // 0x140bb8b52: or rax, r9
    rax = t119;

    // 0x140bb8b5a: setne al
    rax = t120;

    // 0x140bb8b5f: mov r9, rax
    r9 = v5275;

    // 0x140bb8b66: mov r10, qword ptr [rbp - 0x20]
    r10 = v4040;

    // 0x140bb8b7b: mov r13, qword ptr [rbp - 0x98]
    r13 = v3598;

    // 0x140bb8b82: mov rsi, r13
    rsi = v5317;

    // 0x140bb8b85: xor rsi, rax
    rsi = v5315;

    // 0x140bb8b8c: mov rcx, rsi
    rcx = v5328;

    // 0x140bb8b93: mov r8, rsi
    r8 = v5328;

    // 0x140bb8bb8: sub rdi, rdx
    rdi = t121;

    // 0x140bb8bbf: add rdi, rdx
    rdi = v5235;

    // 0x140bb8bc2: mov rax, r8
    rax = v5368;

    // 0x140bb8bc5: sub rax, rdi
    rax = t122;

    // 0x140bb8bd2: add r11, rax
    r11 = t123;

    // 0x140bb8be3: mov r9, qword ptr [rbp - 0x48]
    r9 = v3143;

    // 0x140bb8be7: mov rsi, r9
    rsi = v5434;

    // 0x140bb8bea: xor rsi, rax
    rsi = v5432;

    // 0x140bb8bf1: mov rcx, rsi
    rcx = v5445;

    // 0x140bb8bf8: mov r8, rsi
    r8 = v5445;

    // 0x140bb8c02: add r11, rdi
    r11 = v5400;

    // 0x140bb8c16: mov rsi, r9
    rsi = v5434;

    // 0x140bb8c19: mov r10, r9
    r10 = v5434;

    // 0x140bb8c1c: xor rsi, rax
    rsi = v5493;

    // 0x140bb8c23: mov rcx, rsi
    rcx = v5506;

    // 0x140bb8c2a: mov rdi, rsi
    rdi = v5506;

    // 0x140bb8c55: mov r8, r9
    r8 = v5434;

    // 0x140bb8c58: xor r8, rsi
    r8 = v5562;

    // 0x140bb8c5f: mov rcx, r8
    rcx = v5573;

    // 0x140bb8c66: mov r9, r8
    r9 = v5573;

    // 0x140bb8c87: mov r12, qword ptr [rbp - 0x38]
    r12 = v2807;

    // 0x140bb8c8e: mov rbx, qword ptr [rbp - 0x50]
    rbx = v3042;

    // 0x140bb8ca2: sub r15, r11
    r15 = t124;

    // 0x140bb8cb9: mov r8, r10
    r8 = v5497;

    // 0x140bb8cbc: xor r8, rsi
    r8 = v5676;

    // 0x140bb8cc3: mov rcx, r8
    rcx = v5687;

    // 0x140bb8cca: mov r9, r8
    r9 = v5687;

    // 0x140bb8cdb: mov rsi, rbx
    rsi = v5633;

    // 0x140bb8cff: mov rdx, rcx
    rdx = v5759;

    // 0x140bb8d10: mov rsi, r10
    rsi = v5497;

    // 0x140bb8d13: xor rsi, rax
    rsi = v5779;

    // 0x140bb8d1a: mov rcx, rsi
    rcx = v5790;

    // 0x140bb8d21: mov r9, rsi
    r9 = v5790;

    // 0x140bb8d35: sub r9, r11
    r9 = t125;

    // 0x140bb8d38: sub r9, r15
    r9 = v5837;

    // 0x140bb8d45: mov rdi, r10
    rdi = v5497;

    // 0x140bb8d48: xor rdi, rax
    rdi = v5853;

    // 0x140bb8d4f: mov rcx, rdi
    rcx = v5864;

    // 0x140bb8d56: mov r8, rdi
    r8 = v5864;

    // 0x140bb8d6a: add rsi, r9
    rsi = t126;

    // 0x140bb8d7e: mov r9, r10
    r9 = v5497;

    // 0x140bb8d81: xor r9, rax
    r9 = v5914;

    // 0x140bb8d88: mov rcx, r9
    rcx = v5925;

    // 0x140bb8d8f: mov rdi, r9
    rdi = v5925;

    // 0x140bb8dad: mov r9, r10
    r9 = v5497;

    // 0x140bb8db0: mov rbx, r10
    rbx = v5497;

    // 0x140bb8db3: xor r9, rax
    r9 = v5972;

    // 0x140bb8dba: mov rcx, r9
    rcx = v5985;

    // 0x140bb8dc1: mov r10, r9
    r10 = v5985;

    // 0x140bb8dfc: mov r9, rbx
    r9 = v5976;

    // 0x140bb8dff: xor r9, r8
    r9 = v6057;

    // 0x140bb8e06: mov rcx, r9
    rcx = v6068;

    // 0x140bb8e0d: mov r10, r9
    r10 = v6068;

    // 0x140bb8e44: mov rdx, qword ptr [rbp - 0x88]
    rdx = v3156;

    // 0x140bb8e4b: mov r8, rdx
    r8 = v6146;

    // 0x140bb8e4e: xor r8, rax
    r8 = t127;

    // 0x140bb8e51: imul r8, rax
    r8 = t128;

    // 0x140bb8e55: mov rcx, r8
    rcx = v6157;

    // 0x140bb8e58: shr rcx, 0x3c
    rcx = t129;

    // 0x140bb8e5c: mov rdi, r8
    rdi = v6157;

    // 0x140bb8e5f: shr rdi, 0x20
    rdi = t130;

    // 0x140bb8e63: shr rdi, cl
    rdi = t131;

    // 0x140bb8e70: mov r9, qword ptr [rbp - 0x68]
    r9 = v2794;

    // 0x140bb8e74: mov r14, qword ptr [rbp - 0x78]
    r14 = v3657;

    // 0x140bb8e7c: xor rdi, r8
    rdi = t132;

    // 0x140bb8e7f: imul rdi, rax
    rdi = t133;

    // 0x140bb8e8d: mov r9, rdx
    r9 = v6146;

    // 0x140bb8e90: xor r9, r8
    r9 = t134;

    // 0x140bb8e93: imul r9, r8
    r9 = t135;

    // 0x140bb8e97: mov rcx, r9
    rcx = v6225;

    // 0x140bb8e9a: shr rcx, 0x3c
    rcx = t136;

    // 0x140bb8e9e: mov rax, r9
    rax = v6225;

    // 0x140bb8ea1: shr rax, 0x20
    rax = t137;

    // 0x140bb8ea5: shr rax, cl
    rax = t138;

    // 0x140bb8ea8: xor rax, r9
    rax = t139;

    // 0x140bb8eab: imul rax, r8
    rax = t140;

    // 0x140bb8eaf: xor rax, rdi
    rax = t141;

    // 0x140bb8ebc: mov r9, rdx
    r9 = v6146;

    // 0x140bb8ebf: xor r9, r8
    r9 = t142;

    // 0x140bb8ec2: imul r9, r8
    r9 = t143;

    // 0x140bb8ec6: mov rcx, r9
    rcx = v6283;

    // 0x140bb8ec9: shr rcx, 0x3c
    rcx = t144;

    // 0x140bb8ecd: mov r10, r9
    r10 = v6283;

    // 0x140bb8ed0: shr r10, 0x20
    r10 = t145;

    // 0x140bb8ed4: shr r10, cl
    r10 = t146;

    // 0x140bb8ee1: xor rcx, rax
    rcx = t147;

    // 0x140bb8ee4: xor r10, r9
    r10 = t148;

    // 0x140bb8ee7: imul r10, r8
    r10 = t149;

    // 0x140bb8eeb: xor r10, rdi
    r10 = t150;

    // 0x140bb8ef8: xor rax, r10
    rax = t151;

    // 0x140bb8efb: mov r9, qword ptr [rbp - 0x28]
    r9 = v3581;

    // 0x140bb8f0a: add r14, r11
    r14 = v5474;

    // 0x140bb8f17: sub r8, r14
    r8 = t152;

    // 0x140bb8f1e: or rax, rcx
    rax = t153;

    // 0x140bb8f21: sete al
    rax = t154;

    // 0x140bb8f24: and al, r9b
    rax = t155;

    // 0x140bb8f31: mov r10, rdx
    r10 = v6146;

    // 0x140bb8f34: xor r10, r9
    r10 = t156;

    // 0x140bb8f37: imul r10, r9
    r10 = t157;

    // 0x140bb8f3b: mov rcx, r10
    rcx = v6419;

    // 0x140bb8f3e: shr rcx, 0x3c
    rcx = t158;

    // 0x140bb8f42: mov rbx, r10
    rbx = v6419;

    // 0x140bb8f45: shr rbx, 0x20
    rbx = t159;

    // 0x140bb8f49: shr rbx, cl
    rbx = t160;

    // 0x140bb8f4c: xor rbx, r10
    rbx = t161;

    // 0x140bb8f4f: imul rbx, r9
    rbx = t162;

    // 0x140bb8f53: xor rbx, rdi
    rbx = t163;

    // 0x140bb8f68: sete cl
    rcx = t164;

    // 0x140bb8f70: mov rbx, rcx
    rbx = v6482;

    // 0x140bb8f81: xor rdx, rax
    rdx = t165;

    // 0x140bb8f84: imul rdx, rax
    rdx = t166;

    // 0x140bb8f88: mov rcx, rdx
    rcx = v6511;

    // 0x140bb8f8b: shr rcx, 0x3c
    rcx = t167;

    // 0x140bb8f8f: mov r10, rdx
    r10 = v6511;

    // 0x140bb8f92: shr r10, 0x20
    r10 = t168;

    // 0x140bb8f96: shr r10, cl
    r10 = t169;

    // 0x140bb8f99: xor r10, rdx
    r10 = t170;

    // 0x140bb8f9c: imul r10, rax
    r10 = t171;

    // 0x140bb8fa0: xor r10, rdi
    r10 = t172;

    // 0x140bb8fa7: mov rax, r10
    rax = v6551;

    // 0x140bb8faa: sub rax, r11
    rax = t173;

    // 0x140bb8fad: sub rax, r15
    rax = v6571;

    // 0x140bb8fb0: sub rax, rsi
    rax = v6579;

    // 0x140bb8fb3: sub rax, r8
    rax = v6587;

    // 0x140bb8fc0: add rcx, rax
    rcx = t174;

    // 0x140bb8fc3: add r14, qword ptr [rbp - 0xb8]
    r14 = t175;

    // 0x140bb8fca: add r14, r8
    r14 = v6613;

    // 0x140bb8fd1: add r14, rcx
    r14 = v6621;

    // 0x140bb8fdb: mov r15, r13
    r15 = v5317;

    // 0x140bb8fe1: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v3091;

    // 0x140bb8fe8: or eax, edx
    rax = t176;

    // 0x140bb8fea: lea r14d, [rdx + r13]
    r14 = t177;

    // 0x140bb8fee: mov r8, rdx
    r8 = v6656;

    // 0x140bb8ff1: mov r9d, r14d
    r9 = t177;

    // 0x140bb9000: mov r13, qword ptr [rbp - 0xa8]
    r13 = v3210;

    // 0x140bb900a: mov rcx, qword ptr [rbp - 0x18]
    rcx = v3052;

    // 0x140bb900e: sub rcx, r13
    rcx = v6707;

    // 0x140bb9015: mov rax, qword ptr [rbp - 0x30]
    rax = v4992;

    // 0x140bb9019: imul rax, rcx
    rax = t178;

    // 0x140bb9021: add r13, rax
    r13 = v6730;

    // 0x140bb902e: and r9d, ecx
    r9 = t179;

    // 0x140bb9034: mov rsi, r15
    rsi = v6652;

    // 0x140bb903f: mov r11, r8
    r11 = v6669;

    // 0x140bb9042: mov r12, r8
    r12 = v6669;

    // 0x140bb9045: shr r11, 0x1f
    r11 = t180;

    // 0x140bb9049: lea ebx, [rsi + r11]
    rbx = t181;

    // 0x140bb904d: or esi, r11d
    rsi = t182;

    // 0x140bb9055: seta dil
    rdi = t183;

    // 0x140bb905f: seta r8b
    r8 = t184;

    // 0x140bb9063: add ebx, edi
    rbx = t185;

    // 0x140bb9065: mov r10d, ebx
    r10 = t185;

    // 0x140bb9068: and r10d, ecx
    r10 = t186;

    // 0x140bb906b: sub ebx, esi
    rbx = t187;

    // 0x140bb906d: sub ebx, r8d
    rbx = t188;

    // 0x140bb9070: and ecx, ebx
    rcx = t189;

    // 0x140bb9072: shl rbx, 0x1f
    rbx = t190;

    // 0x140bb9076: or r14, rbx
    r14 = v6898;

    // 0x140bb9079: mov r9, r15
    r9 = v6652;

    // 0x140bb9080: mov rax, r12
    rax = v6799;

    // 0x140bb9083: shr rax, 0x3e
    rax = t191;

    // 0x140bb908a: or r12b, al
    r12 = t192;

    // 0x140bb9090: seta bl
    rbx = t193;

    // 0x140bb9093: add r11d, edi
    r11 = t194;

    // 0x140bb909d: sete r11b
    r11 = t195;

    // 0x140bb90a1: and dil, r11b
    rdi = t196;

    // 0x140bb90a4: or dil, bl
    rdi = t197;

    // 0x140bb90aa: seta bl
    rbx = t198;

    // 0x140bb90ad: add esi, r8d
    rsi = t199;

    // 0x140bb90b0: neg esi
    rsi = t200;

    // 0x140bb90b8: sete sil
    rsi = t201;

    // 0x140bb90bc: add r9b, al
    r9 = t192;

    // 0x140bb90bf: add r9b, dil
    r9 = t202;

    // 0x140bb90c2: and r8b, sil
    r8 = t203;

    // 0x140bb90c5: or r8b, bl
    r8 = t204;

    // 0x140bb90c8: add r8b, r12b
    r8 = t205;

    // 0x140bb90cb: sub r9b, r8b
    r9 = t206;

    // 0x140bb90d8: and r14, rax
    r14 = t207;

    // 0x140bb90db: movzx eax, r9b
    rax = t208;

    // 0x140bb90df: shl rax, 0x3e
    rax = t209;

    // 0x140bb90e3: sub r14, r13
    r14 = t210;

    // 0x140bb90e6: add r14, rax
    r14 = t211;

    // 0x140bb90e9: mov r10, qword ptr [rbp - 0x80]
    r10 = v5275;

    // 0x140bb90f1: mov rax, qword ptr [rbp - 0x70]
    rax = v6730;

    // 0x140bb90f5: add rax, r14
    rax = v7106;

    // 0x140bb90f8: mov rdi, qword ptr [rbp - 0x18]
    rdi = v6709;

    // 0x140bb90fc: sub rdi, rax
    rdi = t212;

    // 0x140bb90ff: mov r9, qword ptr [rbp - 0x20]
    r9 = v5297;

    // 0x140bb9103: mov rax, r9
    rax = v7126;

    // 0x140bb910a: mov rcx, qword ptr [rbp - 0x68]
    rcx = v2794;

    // 0x140bb910e: sub rcx, r13
    rcx = t213;

    // 0x140bb9111: sub rcx, rax
    rcx = v7136;

    // 0x140bb9114: sub rcx, r14
    rcx = v7144;

    // 0x140bb9117: mov rbx, qword ptr [rbp - 0x40]
    rbx = v5635;

    // 0x140bb911f: mov rsi, rcx
    rsi = v7162;

    // 0x140bb9122: mov r11, qword ptr [rbp - 8]
    r11 = v6350;

    // 0x140bb9126: mov rcx, r11
    rcx = v7168;

    // 0x140bb9129: mov r8, qword ptr [rbp - 0x50]
    r8 = v5759;

    // 0x140bb912d: or rcx, r8
    rcx = v7172;

    // 0x140bb9134: mov r12, qword ptr [rbp - 0x28]
    r12 = v6482;

    // 0x140bb9138: or rcx, r12
    rcx = v7192;

    // 0x140bb913b: sub rdi, rax
    rdi = v7118;

    // 0x140bb913e: sub rdi, rsi
    rdi = v7201;

    // 0x140bb9145: add r14, r13
    r14 = v6745;

    // 0x140bb9148: add r14, rax
    r14 = v7221;

    // 0x140bb914b: add r14, rsi
    r14 = v7229;

    // 0x140bb914e: add r14, rdi
    r14 = v7237;

    // 0x140bb9155: mov rdx, qword ptr [rbp - 0x58]
    rdx = v3065;

    // 0x140bb9159: mov rsi, qword ptr [rbp - 0x60]
    rsi = v3182;

    // 0x140bb915d: sub rdx, rsi
    rdx = t214;

    // 0x140bb9160: mov rcx, qword ptr [rbp - 0x38]
    rcx = v2807;

    // 0x140bb916a: mov rdi, r15
    rdi = v6652;

    // 0x140bb9170: mov rax, qword ptr [rbp - 0x30]
    rax = v4992;

    // 0x140bb9174: imul rax, rdx
    rax = t215;

    // 0x140bb9178: mov rcx, rdx
    rcx = v7268;

    // 0x140bb917b: mov rdx, rsi
    rdx = v7266;

    // 0x140bb917e: add rdx, rax
    rdx = t216;

    // 0x140bb9181: sub rdi, rdx
    rdi = t217;

    // 0x140bb9188: add rax, rdi
    rax = v7304;

    // 0x140bb918b: sub rcx, rax
    rcx = t218;

    // 0x140bb918e: sub r15, rdx
    r15 = t217;

    // 0x140bb9191: sub r15, rdi
    r15 = v7348;

    // 0x140bb9194: add rdi, rdx
    rdi = v7312;

    // 0x140bb919b: sub rcx, r15
    rcx = v7340;

    // 0x140bb919e: add rdi, r15
    rdi = v7364;

    // 0x140bb91a1: or r8, rbx
    r8 = v7160;

    // 0x140bb91a4: mov rdx, r12
    rdx = v7192;

    // 0x140bb91a7: or rdx, r11
    rdx = v7168;

    // 0x140bb91aa: or rdx, r8
    rdx = v7392;

    // 0x140bb91b5: mov rax, rcx
    rax = v7376;

    // 0x140bb91bc: add rdi, rax
    rdi = v7384;

    // 0x140bb91cd: sete al
    rax = t219;

    // 0x140bb91d0: mov edx, dword ptr [rbp - 0x8c]
    rdx = t220;

    // 0x140bb91d6: and edx, eax
    rdx = t221;

    // 0x140bb91d8: mov rax, qword ptr [rbp - 0xe0]
    rax = v4018;

    // 0x140bb91df: or rax, qword ptr [rbp - 0xe8]
    rax = v3877;

    // 0x140bb91ec: or edx, ecx
    rdx = t222;

    // 0x140bb91ee: or rax, qword ptr [rbp - 0xf0]
    rax = v3915;

    // 0x140bb91fd: and eax, edx
    rax = t223;

    // 0x140bb91ff: or rax, r8
    rax = v7528;

    // 0x140bb9202: mov rbx, rax
    rbx = v7535;

    // 0x140bb9205: mov r13, rax
    r13 = v7535;

    // 0x140bb9208: mov r11, qword ptr [rbp - 0x10]
    r11 = v3104;

    // 0x140bb920c: imul rbx, r11
    rbx = t224;

    // 0x140bb921e: imul rax, rbx
    rax = t225;

    // 0x140bb9226: imul rcx, r11
    rcx = t226;

    // 0x140bb9230: mov r14d, r11d
    r14 = t227;

    // 0x140bb9233: and r14d, r15d
    r14 = t228;

    // 0x140bb9236: lea eax, [r11 + 0x7ffffe8]
    rax = t229;

    // 0x140bb923d: and eax, r15d
    rax = t230;

    // 0x140bb9240: mov rdi, r11
    rdi = v7546;

    // 0x140bb9243: shr rdi, 0x1b
    rdi = t231;

    // 0x140bb9247: mov r12d, edi
    r12 = t232;

    // 0x140bb924a: and r12d, r15d
    r12 = t233;

    // 0x140bb9252: seta dl
    rdx = t234;

    // 0x140bb925f: mov r8, qword ptr [rbp - 0xd8]
    r8 = v4194;

    // 0x140bb9266: mov r9, qword ptr [rbp - 0xd0]
    r9 = v4567;

    // 0x140bb9271: lea esi, [rdi + r15]
    rsi = t235;

    // 0x140bb9275: add esi, edx
    rsi = t236;

    // 0x140bb9277: mov r8d, esi
    r8 = t236;

    // 0x140bb927a: shl rsi, 0x1b
    rsi = t237;

    // 0x140bb927e: or rax, rsi
    rax = t238;

    // 0x140bb9281: and r8d, r15d
    r8 = t239;

    // 0x140bb9284: shr r11, 0x36
    r11 = t240;

    // 0x140bb928b: seta sil
    rsi = t241;

    // 0x140bb928f: or dl, sil
    rdx = t242;

    // 0x140bb9292: movzx edx, dl
    rdx = t243;

    // 0x140bb9295: add edx, r11d
    rdx = t244;

    // 0x140bb9298: dec edx
    rdx = t245;

    // 0x140bb929a: shl rdx, 0x36
    rdx = t246;

    // 0x140bb92a8: and rax, rsi
    rax = t247;

    // 0x140bb92ab: or rax, rdx
    rax = t248;

    // 0x140bb92b8: imul r8, rax
    r8 = t249;

    // 0x140bb92c6: imul rbx, rax
    rbx = t250;

    // 0x140bb92ca: add rbx, rcx
    rbx = t251;

    // 0x140bb92d7: mov r9, qword ptr [rbp - 0x88]
    r9 = v3156;

    // 0x140bb92de: mov rsi, r9
    rsi = v7779;

    // 0x140bb92e1: xor rsi, rax
    rsi = t252;

    // 0x140bb92e4: imul rsi, rax
    rsi = t253;

    // 0x140bb92e8: mov rcx, rsi
    rcx = v7790;

    // 0x140bb92eb: shr rcx, 0x3c
    rcx = t254;

    // 0x140bb92ef: mov rdx, rsi
    rdx = v7790;

    // 0x140bb92f2: shr rdx, 0x20
    rdx = t255;

    // 0x140bb92f6: shr rdx, cl
    rdx = t256;

    // 0x140bb92f9: xor rdx, rsi
    rdx = t257;

    // 0x140bb9306: xor r9, rsi
    r9 = t258;

    // 0x140bb9309: imul r9, rsi
    r9 = t259;

    // 0x140bb930d: mov rcx, r9
    rcx = v7835;

    // 0x140bb9310: shr rcx, 0x3c
    rcx = t260;

    // 0x140bb9314: mov r10, r9
    r10 = v7835;

    // 0x140bb9317: shr r10, 0x20
    r10 = t261;

    // 0x140bb931b: shr r10, cl
    r10 = t262;

    // 0x140bb931e: imul rdx, rax
    rdx = t263;

    // 0x140bb9322: xor r10, r9
    r10 = t264;

    // 0x140bb9325: imul r10, rsi
    r10 = t265;

    // 0x140bb9329: xor r10, rdx
    r10 = t266;

    // 0x140bb9336: xor rcx, r10
    rcx = t267;

    // 0x140bb9343: add rax, rcx
    rax = t268;

    // 0x140bb9346: add r8, rbx
    r8 = t269;

    // 0x140bb934e: sub rbx, r8
    rbx = v7769;

    // 0x140bb9351: mov rcx, qword ptr [rbp - 0x10]
    rcx = v3104;

    // 0x140bb9355: add ecx, eax
    rcx = t270;

    // 0x140bb9357: and ecx, r15d
    rcx = t271;

    // 0x140bb935a: mov rdx, rax
    rdx = v7897;

    // 0x140bb935d: shr rdx, 0x1b
    rdx = t272;

    // 0x140bb9366: seta sil
    rsi = t273;

    // 0x140bb936a: add edx, esi
    rdx = t274;

    // 0x140bb936c: add edi, edx
    rdi = t275;

    // 0x140bb936e: mov r9d, edi
    r9 = t275;

    // 0x140bb9371: shl rdi, 0x1b
    rdi = t276;

    // 0x140bb9375: or rcx, rdi
    rcx = t277;

    // 0x140bb9378: shr rax, 0x36
    rax = t278;

    // 0x140bb937c: add eax, r11d
    rax = t279;

    // 0x140bb937f: and r9d, r15d
    r9 = t280;

    // 0x140bb9387: seta dil
    rdi = t281;

    // 0x140bb9394: sete r9b
    r9 = t282;

    // 0x140bb9398: and r9d, esi
    r9 = t283;

    // 0x140bb939b: or r9d, edi
    r9 = t284;

    // 0x140bb939e: add r9d, eax
    r9 = t285;

    // 0x140bb93a1: shl r9, 0x36
    r9 = t286;

    // 0x140bb93af: and rcx, rax
    rcx = t287;

    // 0x140bb93b2: or rcx, r9
    rcx = t288;

    // 0x140bb93bf: imul rax, rcx
    rax = t289;

    // 0x140bb93c3: add rax, rbx
    rax = t290;

    // 0x140bb93c6: mov rcx, qword ptr [rbp - 0x18]
    rcx = v7556;

    // 0x140bb93ca: add rcx, qword ptr [rbp - 0x110]
    rcx = t291;

    // 0x140bb93d1: add rcx, r8
    rcx = v8125;

    // 0x140bb93d4: mov r14, qword ptr [rbp - 0x28]
    r14 = v6482;

    // 0x140bb93dc: add rcx, rax
    rcx = v8133;

    // 0x140bb93e3: mov r8, qword ptr [rbp - 0xa8]
    r8 = v3210;

    // 0x140bb93ea: mov rax, r8
    rax = v8166;

    // 0x140bb93ed: mov r11, qword ptr [rbp - 0xa0]
    r11 = v3091;

    // 0x140bb93f4: or rax, r11
    rax = v8170;

    // 0x140bb93f7: lea rcx, [r8 + r11]
    rcx = v8170;

    // 0x140bb93fb: mov rdx, rcx
    rdx = v8179;

    // 0x140bb940b: mov rdi, r8
    rdi = v8166;

    // 0x140bb9411: and rdx, rsi
    rdx = t292;

    // 0x140bb9414: mov rax, r8
    rax = v8166;

    // 0x140bb9417: mov r9, r8
    r9 = v8166;

    // 0x140bb941e: shr r11, 0x28
    r11 = t293;

    // 0x140bb9424: or ebx, r11d
    rbx = t294;

    // 0x140bb942a: adc eax, r11d
    rax = t295;

    // 0x140bb9433: sbb eax, ebx
    rax = t296;

    // 0x140bb9435: shl rax, 0x28
    rax = t297;

    // 0x140bb9439: or rax, rcx
    rax = v8278;

    // 0x140bb943c: mov rsi, qword ptr [rbp - 0x80]
    rsi = v5275;

    // 0x140bb9440: mov rcx, rsi
    rcx = v8292;

    // 0x140bb9443: or rcx, qword ptr [rbp - 8]
    rcx = v6350;

    // 0x140bb9447: or rcx, qword ptr [rbp - 0x58]
    rcx = v7392;

    // 0x140bb944b: mov r8, r14
    r8 = v8141;

    // 0x140bb944e: or r8, qword ptr [rbp - 0x30]
    r8 = v4992;

    // 0x140bb9452: or r8, rcx
    r8 = v8312;

    // 0x140bb9455: mov rdx, qword ptr [rbp - 0x118]
    rdx = v3130;

    // 0x140bb945c: sub rdx, rax
    rdx = t298;

    // 0x140bb945f: mov rcx, qword ptr [rbp - 0x20]
    rcx = v5297;

    // 0x140bb9463: or r8, rcx
    r8 = v8319;

    // 0x140bb9466: imul r8, rdx
    r8 = t299;

    // 0x140bb946a: add r8, rax
    r8 = t300;

    // 0x140bb946d: mov rdx, qword ptr [rbp - 0x48]
    rdx = v3143;

    // 0x140bb9471: sub r9, rdx
    r9 = v8211;

    // 0x140bb9474: mov rax, rcx
    rax = v8336;

    // 0x140bb9477: or rax, rsi
    rax = v8292;

    // 0x140bb947e: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v4499;

    // 0x140bb9485: sub rcx, rdx
    rcx = v8380;

    // 0x140bb9488: sub rcx, rax
    rcx = v8382;

    // 0x140bb9490: add rcx, rax
    rcx = v8376;

    // 0x140bb94a5: sub rbx, rcx
    rbx = v8412;

    // 0x140bb94b0: add rax, rcx
    rax = v8434;

    // 0x140bb94b3: sub rbx, rcx
    rbx = v8418;

    // 0x140bb94ba: add rbx, rax
    rbx = v8438;

    // 0x140bb94ca: mov rdi, qword ptr [rbp - 0x88]
    rdi = v3156;

    // 0x140bb94d1: imul rax, rdi
    rax = t301;

    // 0x140bb94d9: imul r13, rdi
    r13 = t302;

    // 0x140bb94ef: imul r11, r13
    r11 = t303;

    // 0x140bb94f3: imul rcx, rdi
    rcx = t304;

    // 0x140bb94f7: mov edx, edi
    rdx = t305;

    // 0x140bb94f9: and edx, r15d
    rdx = t306;

    // 0x140bb94fc: lea esi, [rdi - 1]
    rsi = t307;

    // 0x140bb94ff: and esi, r15d
    rsi = t308;

    // 0x140bb9502: mov r14, rdi
    r14 = v8475;

    // 0x140bb9505: mov r13, rdi
    r13 = v8475;

    // 0x140bb9508: shr r14, 0x1b
    r14 = t309;

    // 0x140bb950c: mov edi, r14d
    rdi = t310;

    // 0x140bb950f: and edi, r15d
    rdi = t311;

    // 0x140bb9517: seta r9b
    r9 = t312;

    // 0x140bb951b: lea edx, [r14 + r15]
    rdx = t313;

    // 0x140bb951f: add edx, r9d
    rdx = t314;

    // 0x140bb9522: mov r12d, edx
    r12 = t314;

    // 0x140bb9525: shl rdx, 0x1b
    rdx = t315;

    // 0x140bb9529: or rsi, rdx
    rsi = t316;

    // 0x140bb952c: and r12d, r15d
    r12 = t317;

    // 0x140bb952f: mov rdx, r13
    rdx = v8543;

    // 0x140bb9532: shr rdx, 0x36
    rdx = t318;

    // 0x140bb9539: seta dil
    rdi = t319;

    // 0x140bb953d: or r9b, dil
    r9 = t320;

    // 0x140bb9540: movzx edi, r9b
    rdi = t321;

    // 0x140bb9544: add edi, edx
    rdi = t322;

    // 0x140bb9546: dec edi
    rdi = t323;

    // 0x140bb9548: shl rdi, 0x36
    rdi = t324;

    // 0x140bb9556: and rsi, r9
    rsi = t325;

    // 0x140bb9559: or rsi, rdi
    rsi = t326;

    // 0x140bb9566: imul r12, rsi
    r12 = t327;

    // 0x140bb956a: mov rsi, qword ptr [rbp - 0x10]
    rsi = v8492;

    // 0x140bb9578: imul rsi, rax
    rsi = t328;

    // 0x140bb957c: add rsi, rcx
    rsi = t329;

    // 0x140bb9589: xor rax, r10
    rax = t330;

    // 0x140bb9596: add rcx, rax
    rcx = t331;

    // 0x140bb9599: add r12, rsi
    r12 = t332;

    // 0x140bb95a1: sub rsi, r12
    rsi = v8700;

    // 0x140bb95a8: mov edi, ecx
    rdi = t333;

    // 0x140bb95aa: and edi, r15d
    rdi = t334;

    // 0x140bb95ad: lea esi, [rcx + r13]
    rsi = t335;

    // 0x140bb95b1: and esi, r15d
    rsi = t336;

    // 0x140bb95b4: mov r9, rcx
    r9 = v8719;

    // 0x140bb95b7: shr r9, 0x1b
    r9 = t337;

    // 0x140bb95bb: mov r10d, r9d
    r10 = t338;

    // 0x140bb95be: and r10d, r15d
    r10 = t339;

    // 0x140bb95c5: seta al
    rax = t340;

    // 0x140bb95c8: add r14d, eax
    r14 = t341;

    // 0x140bb95cb: add r9d, r14d
    r9 = t342;

    // 0x140bb95ce: and r15d, r9d
    r15 = t343;

    // 0x140bb95d1: shl r9, 0x1b
    r9 = t344;

    // 0x140bb95d5: or rsi, r9
    rsi = t345;

    // 0x140bb95d8: shr rcx, 0x36
    rcx = t346;

    // 0x140bb95dc: add ecx, edx
    rcx = t347;

    // 0x140bb95ed: mov r9, qword ptr [rbp - 0xc0]
    r9 = v6633;

    // 0x140bb95f4: lea r9, [rdi + r9 + 0x844f4]
    r9 = t348;

    // 0x140bb95fc: mov r10, qword ptr [rbp - 0x120]
    r10 = v2673;

    // 0x140bb9606: mov r15, qword ptr [rbp - 0x68]
    r15 = v7245;

    // 0x140bb960e: mov r15, qword ptr [rbp - 0x60]
    r15 = v7443;

    // 0x140bb9616: mov r15, qword ptr [rbp - 0x18]
    r15 = v8147;

    // 0x140bb962f: mov rbx, r10
    rbx = v8894;

    // 0x140bb9632: seta dl
    rdx = t349;

    // 0x140bb963f: sete r8b
    r8 = t350;

    // 0x140bb9643: and r8d, eax
    r8 = t351;

    // 0x140bb9646: or r8d, edx
    r8 = t352;

    // 0x140bb9649: add r8d, ecx
    r8 = t353;

    // 0x140bb9656: and rsi, rax
    rsi = t354;

    // 0x140bb9659: shl r8, 0x36
    r8 = t355;

    // 0x140bb965d: or rsi, r8
    rsi = t356;

    // 0x140bb966a: imul rax, rsi
    rax = t357;

    // 0x140bb966e: add rax, qword ptr [rbp - 0x10]
    rax = t358;

    // 0x140bb9672: add r11, qword ptr [rbp - 0x48]
    r11 = t359;

    // 0x140bb9676: add r11, r12
    r11 = v9050;

    // 0x140bb9679: mov r12, qword ptr [rbp - 0x28]
    r12 = v6482;

    // 0x140bb9681: add r11, rax
    r11 = v9058;

    // 0x140bb968b: mov r10, qword ptr [rbp - 0x128]
    r10 = v3195;

    // 0x140bb9692: mov rcx, qword ptr [rbp - 0x98]
    rcx = v3598;

    // 0x140bb9699: sub r10, rcx
    r10 = v9091;

    // 0x140bb96a6: mov rax, qword ptr [rbp - 0x30]
    rax = v4992;

    // 0x140bb96aa: imul rdx, rax
    rdx = t360;

    // 0x140bb96b8: imul rsi, rax
    rsi = t361;

    // 0x140bb96bc: imul rax, r10
    rax = t362;

    // 0x140bb96c0: mov r8, qword ptr [rbp - 0x130]
    r8 = v3078;

    // 0x140bb96c7: sub r8, rcx
    r8 = v9121;

    // 0x140bb96ca: add rcx, rax
    rcx = v9117;

    // 0x140bb96cd: sub r8, rax
    r8 = t363;

    // 0x140bb96d0: sub r10, rax
    r10 = t364;

    // 0x140bb96d3: mov r15, qword ptr [rbp - 0x80]
    r15 = v5275;

    // 0x140bb96db: add rcx, r8
    rcx = v9131;

    // 0x140bb96de: mov rax, r10
    rax = v9147;

    // 0x140bb96e1: sub rax, r8
    rax = v9169;

    // 0x140bb96e4: mov r8, qword ptr [rbp - 0x20]
    r8 = v5297;

    // 0x140bb96e8: mov r10, qword ptr [rbp - 0x38]
    r10 = v7408;

    // 0x140bb96ec: or r10, r8
    r10 = v9179;

    // 0x140bb96f3: add rax, rcx
    rax = v9161;

    // 0x140bb96fd: mov rcx, qword ptr [rbp - 0x108]
    rcx = v4826;

    // 0x140bb9704: mov r10, qword ptr [rbp - 0x100]
    r10 = v5368;

    // 0x140bb970b: sub r10, rcx
    r10 = t365;

    // 0x140bb9718: add rax, r10
    rax = t366;

    // 0x140bb971f: mov r10, r8
    r10 = v9179;

    // 0x140bb9722: add rax, rcx
    rax = v9213;

    // 0x140bb972f: sub rcx, rax
    rcx = t367;

    // 0x140bb9732: mov r11, qword ptr [rbp - 8]
    r11 = v6350;

    // 0x140bb973a: mov r8, qword ptr [rbp - 0x78]
    r8 = v6551;

    // 0x140bb973e: sub r8, rax
    r8 = t368;

    // 0x140bb9741: sub r8, rcx
    r8 = v9267;

    // 0x140bb9744: mov r14, r8
    r14 = v9275;

    // 0x140bb9751: add r8, r14
    r8 = t369;

    // 0x140bb9754: add rax, qword ptr [rbp - 0xb8]
    rax = t370;

    // 0x140bb975b: add rax, rcx
    rax = v9295;

    // 0x140bb9768: add rcx, rax
    rcx = t371;

    // 0x140bb976f: add rcx, r8
    rcx = v9313;

    // 0x140bb9783: add rax, rsi
    rax = t372;

    // 0x140bb978a: sub rsi, rax
    rsi = v9113;

    // 0x140bb978d: lea rcx, [rsi + rdi]
    rcx = t373;

    // 0x140bb9795: sub rsi, rcx
    rsi = v9358;

    // 0x140bb97a2: add r8, rsi
    r8 = t374;

    // 0x140bb97aa: sub rsi, r8
    rsi = v9372;

    // 0x140bb97b7: add r10, rsi
    r10 = t375;

    // 0x140bb97bf: sub rsi, r10
    rsi = v9394;

    // 0x140bb97c2: add rdi, rsi
    rdi = t376;

    // 0x140bb97c9: sub rsi, rdi
    rsi = v9416;

    // 0x140bb97d6: add r11, rsi
    r11 = t377;

    // 0x140bb97dd: add rdx, qword ptr [rbp - 0xb0]
    rdx = t378;

    // 0x140bb97e4: add rdx, rax
    rdx = v9458;

    // 0x140bb97e7: add rdx, rcx
    rdx = v9466;

    // 0x140bb97ea: add rdx, r8
    rdx = v9474;

    // 0x140bb97ed: add rdx, r10
    rdx = v9482;

    // 0x140bb97f0: add rdx, rdi
    rdx = v9490;

    // 0x140bb97f3: add rdx, r11
    rdx = v9498;

    // 0x140bb9800: add rax, rdx
    rax = t379;

    // 0x140bb9803: add rax, r9
    rax = t380;

    // 0x140bb9806: mov r12, rbx
    r12 = v8968;

    // 0x140bb9810: pop rbp
    rbp = v2057;

    // 0x140447d78: mov rsp, r12
    rsp = v9532;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8907;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8920;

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
    rsi = v8933;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v8349;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8458;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v9072;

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
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v9194;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v9566;

    // 0x14014ff7b: mov rax, rcx
    rax = v9560;

    // 0x14014ff88: mov r10, rsi
    r10 = v9694;

    // 0x14014ff8b: imul r10, r8
    r10 = t381;

    // 0x14014ff8f: mov rbx, r10
    rbx = v9702;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t382;

    // 0x14014ff96: mov rcx, r10
    rcx = v9702;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t383;

    // 0x14014ff9d: shr rbx, cl
    rbx = t384;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v9616;

    // 0x14014ffa3: xor rbx, r10
    rbx = t385;

    // 0x14014ffa6: imul rbx, r8
    rbx = t386;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t387;

    // 0x14014ffad: shl rax, 0x30
    rax = t388;

    // 0x14014ffb1: or rax, r9
    rax = t389;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t390;

    // 0x14014ffc9: neg rcx
    rcx = t391;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t392;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t393;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t394;

    // 0x14014fff8: imul rdx, rbx
    rdx = t395;

    // 0x140150003: sub r9, rdx
    r9 = t396;

    // 0x140150006: mov rdx, rax
    rdx = v9758;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t397;
    *(uint8_t*)0x7fff001fee4e = t398;
    *(uint8_t*)0x7fff001fee4d = t399;
    *(uint8_t*)0x7fff001fee4c = t400;
    *(uint8_t*)0x7fff001fee4b = t401;
    *(uint8_t*)0x7fff001fee4a = t402;
    *(uint8_t*)0x7fff001fee49 = t403;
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
    *(uint8_t*)0x7fff001fee77 = t404;
    *(uint8_t*)0x7fff001fee76 = t405;
    *(uint8_t*)0x7fff001fee75 = t406;
    *(uint8_t*)0x7fff001fee74 = t407;
    *(uint8_t*)0x7fff001fee73 = t408;
    *(uint8_t*)0x7fff001fee72 = t409;
    *(uint8_t*)0x7fff001fee71 = t410;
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
    *(uint8_t*)0x7fff001fee97 = t411;
    *(uint8_t*)0x7fff001fee96 = t412;
    *(uint8_t*)0x7fff001fee95 = t413;
    *(uint8_t*)0x7fff001fee94 = t414;
    *(uint8_t*)0x7fff001fee93 = t415;
    *(uint8_t*)0x7fff001fee92 = t416;
    *(uint8_t*)0x7fff001fee91 = t417;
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
    *(uint8_t*)0x7fff001feecf = t418;
    *(uint8_t*)0x7fff001feece = t419;
    *(uint8_t*)0x7fff001feecd = t420;
    *(uint8_t*)0x7fff001feecc = t421;
    *(uint8_t*)0x7fff001feecb = t422;
    *(uint8_t*)0x7fff001feeca = t423;
    *(uint8_t*)0x7fff001feec9 = t424;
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
    *(uint8_t*)0x7fff001fee27 = t425;
    *(uint8_t*)0x7fff001fee26 = t426;
    *(uint8_t*)0x7fff001fee25 = t427;
    *(uint8_t*)0x7fff001fee24 = t428;
    *(uint8_t*)0x7fff001fee23 = t429;
    *(uint8_t*)0x7fff001fee22 = t430;
    *(uint8_t*)0x7fff001fee21 = t431;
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
    *(uint8_t*)0x7fff001fef2f = t432;
    *(uint8_t*)0x7fff001fef2e = t433;
    *(uint8_t*)0x7fff001fef2d = t434;
    *(uint8_t*)0x7fff001fef2c = t435;
    *(uint8_t*)0x7fff001fef2b = t436;
    *(uint8_t*)0x7fff001fef2a = t437;
    *(uint8_t*)0x7fff001fef29 = t438;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t439;
    *(uint8_t*)0x7fff001fef3e = t440;
    *(uint8_t*)0x7fff001fef3d = t441;
    *(uint8_t*)0x7fff001fef3c = t442;
    *(uint8_t*)0x7fff001fef3b = t443;
    *(uint8_t*)0x7fff001fef3a = t444;
    *(uint8_t*)0x7fff001fef39 = t445;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t446;
    *(uint8_t*)0x7fff001fef46 = t447;
    *(uint8_t*)0x7fff001fef45 = t448;
    *(uint8_t*)0x7fff001fef44 = t449;
    *(uint8_t*)0x7fff001fef43 = t450;
    *(uint8_t*)0x7fff001fef42 = t451;
    *(uint8_t*)0x7fff001fef41 = t452;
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
    *(uint8_t*)0x7fff001fef67 = t453;
    *(uint8_t*)0x7fff001fef66 = t454;
    *(uint8_t*)0x7fff001fef65 = t455;
    *(uint8_t*)0x7fff001fef64 = t456;
    *(uint8_t*)0x7fff001fef63 = t457;
    *(uint8_t*)0x7fff001fef62 = t458;
    *(uint8_t*)0x7fff001fef61 = t459;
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
    *(uint8_t*)0x7fff001fef97 = t460;
    *(uint8_t*)0x7fff001fef96 = t461;
    *(uint8_t*)0x7fff001fef95 = t462;
    *(uint8_t*)0x7fff001fef94 = t463;
    *(uint8_t*)0x7fff001fef93 = t464;
    *(uint8_t*)0x7fff001fef92 = t465;
    *(uint8_t*)0x7fff001fef91 = t466;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t467;
    *(uint8_t*)0x7fff001fef9e = t468;
    *(uint8_t*)0x7fff001fef9d = t469;
    *(uint8_t*)0x7fff001fef9c = t470;
    *(uint8_t*)0x7fff001fef9b = t471;
    *(uint8_t*)0x7fff001fef9a = t472;
    *(uint8_t*)0x7fff001fef99 = t473;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t474;
    *(uint8_t*)0x7fff001fefb6 = t475;
    *(uint8_t*)0x7fff001fefb5 = t476;
    *(uint8_t*)0x7fff001fefb4 = t477;
    *(uint8_t*)0x7fff001fefb3 = t478;
    *(uint8_t*)0x7fff001fefb2 = t479;
    *(uint8_t*)0x7fff001fefb1 = t480;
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

    // 0x1403f1b73: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1400a57ed: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1400a57fe: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140bb833f: push rbp
    *(uint8_t*)0x7fff001fee37 = t453;
    *(uint8_t*)0x7fff001fee36 = t454;
    *(uint8_t*)0x7fff001fee35 = t455;
    *(uint8_t*)0x7fff001fee34 = t456;
    *(uint8_t*)0x7fff001fee33 = t457;
    *(uint8_t*)0x7fff001fee32 = t458;
    *(uint8_t*)0x7fff001fee31 = t459;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140bb835a: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = t481;
    *(uint8_t*)0x7fff001fedce = t482;
    *(uint8_t*)0x7fff001fedcd = t483;
    *(uint8_t*)0x7fff001fedcc = t484;
    *(uint8_t*)0x7fff001fedcb = t485;
    *(uint8_t*)0x7fff001fedca = t486;
    *(uint8_t*)0x7fff001fedc9 = t487;
    *(uint64_t*)0x7fff001fedc8 = v2794;

    // 0x140bb837f: cmp r9, rax
    *(bytes<0>*)<sym> = 0xfbea94274d2ebc01;

    // 0x140bb8385: mov dword ptr [rbp - 0x90], ecx
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint8_t*)0x7fff001feda0 = 0x1;
    *(uint32_t*)0x7fff001feda0 = 0x1;

    // 0x140bb8397: cmp r9, rax
    *(bytes<0>*)<sym> = 0xfbea94274d2ebc02;

    // 0x140bb83a0: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v2861;

    // 0x140bb83d8: cmp r9, rax
    *(bytes<0>*)<sym> = 0xb5b7c501790768d9;

    // 0x140bb83eb: cmp r9, rax
    *(bytes<0>*)<sym> = 0xb5b7c501790768da;

    // 0x140bb83f1: mov qword ptr [rbp - 0x38], r9
    *(uint64_t*)0x7fff001fedf8 = v2807;

    // 0x140bb8422: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0xff;
    *(uint8_t*)0x7fff001fed7e = 0xcc;
    *(uint8_t*)0x7fff001fed7d = 0x29;
    *(uint8_t*)0x7fff001fed7c = 0x16;
    *(uint8_t*)0x7fff001fed7b = 0xec;
    *(uint8_t*)0x7fff001fed7a = 0x25;
    *(uint8_t*)0x7fff001fed79 = 0x4e;
    *(uint64_t*)0x7fff001fed78 = v3025;

    // 0x140bb8438: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t488;
    *(uint8_t*)0x7fff001fee1e = t489;
    *(uint8_t*)0x7fff001fee1d = t490;
    *(uint8_t*)0x7fff001fee1c = t491;
    *(uint8_t*)0x7fff001fee1b = t492;
    *(uint8_t*)0x7fff001fee1a = t493;
    *(uint8_t*)0x7fff001fee19 = t494;
    *(uint64_t*)0x7fff001fee18 = v3052;

    // 0x140bb8441: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t495;
    *(uint8_t*)0x7fff001fedde = t496;
    *(uint8_t*)0x7fff001feddd = t497;
    *(uint8_t*)0x7fff001feddc = t498;
    *(uint8_t*)0x7fff001feddb = t499;
    *(uint8_t*)0x7fff001fedda = t500;
    *(uint8_t*)0x7fff001fedd9 = t501;
    *(uint64_t*)0x7fff001fedd8 = v3065;

    // 0x140bb844a: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x60;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x4;
    *(uint64_t*)0x7fff001fed00 = v3078;

    // 0x140bb8456: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t502;
    *(uint8_t*)0x7fff001fed96 = t503;
    *(uint8_t*)0x7fff001fed95 = t504;
    *(uint8_t*)0x7fff001fed94 = t505;
    *(uint8_t*)0x7fff001fed93 = t506;
    *(uint8_t*)0x7fff001fed92 = t507;
    *(uint8_t*)0x7fff001fed91 = t508;
    *(uint64_t*)0x7fff001fed90 = v3091;

    // 0x140bb8465: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t509;
    *(uint8_t*)0x7fff001fee26 = t510;
    *(uint8_t*)0x7fff001fee25 = t511;
    *(uint8_t*)0x7fff001fee24 = t512;
    *(uint8_t*)0x7fff001fee23 = t513;
    *(uint8_t*)0x7fff001fee22 = t514;
    *(uint8_t*)0x7fff001fee21 = t515;
    *(uint64_t*)0x7fff001fee20 = v3104;

    // 0x140bb8471: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v3117;

    // 0x140bb847d: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = t516;
    *(uint8_t*)0x7fff001fed1e = t517;
    *(uint8_t*)0x7fff001fed1d = t518;
    *(uint8_t*)0x7fff001fed1c = t519;
    *(uint8_t*)0x7fff001fed1b = t520;
    *(uint8_t*)0x7fff001fed1a = t521;
    *(uint8_t*)0x7fff001fed19 = t522;
    *(uint64_t*)0x7fff001fed18 = v3130;

    // 0x140bb848c: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v3143;

    // 0x140bb8498: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t523;
    *(uint8_t*)0x7fff001fedae = t524;
    *(uint8_t*)0x7fff001fedad = t525;
    *(uint8_t*)0x7fff001fedac = t526;
    *(uint8_t*)0x7fff001fedab = t527;
    *(uint8_t*)0x7fff001fedaa = t528;
    *(uint8_t*)0x7fff001feda9 = t529;
    *(uint64_t*)0x7fff001feda8 = v3156;

    // 0x140bb84a7: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t530;
    *(uint8_t*)0x7fff001fee06 = t531;
    *(uint8_t*)0x7fff001fee05 = t532;
    *(uint8_t*)0x7fff001fee04 = t533;
    *(uint8_t*)0x7fff001fee03 = t534;
    *(uint8_t*)0x7fff001fee02 = t535;
    *(uint8_t*)0x7fff001fee01 = t536;
    *(uint64_t*)0x7fff001fee00 = v3169;

    // 0x140bb84b3: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t537;
    *(uint8_t*)0x7fff001fedd6 = t538;
    *(uint8_t*)0x7fff001fedd5 = t539;
    *(uint8_t*)0x7fff001fedd4 = t540;
    *(uint8_t*)0x7fff001fedd3 = t541;
    *(uint8_t*)0x7fff001fedd2 = t542;
    *(uint8_t*)0x7fff001fedd1 = t543;
    *(uint64_t*)0x7fff001fedd0 = v3182;

    // 0x140bb84bf: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = t544;
    *(uint8_t*)0x7fff001fed0e = t545;
    *(uint8_t*)0x7fff001fed0d = t546;
    *(uint8_t*)0x7fff001fed0c = t547;
    *(uint8_t*)0x7fff001fed0b = t548;
    *(uint8_t*)0x7fff001fed0a = t549;
    *(uint8_t*)0x7fff001fed09 = t550;
    *(uint64_t*)0x7fff001fed08 = v3195;

    // 0x140bb84f8: mov r15d, edi
    *(bytes<0>*)<sym> = t551;

    // 0x140bb84fb: and r15d, ebx
    *(bytes<0>*)<sym> = t552;

    // 0x140bb84fe: lea r11d, [rax + rdi]
    *(bytes<0>*)<sym> = t551;

    // 0x140bb8502: and r11d, ebx
    *(bytes<0>*)<sym> = t553;

    // 0x140bb8505: mov qword ptr [rbp - 0x120], r12
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x7f;
    *(uint8_t*)0x7fff001fed14 = 0xff;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x1f;
    *(uint8_t*)0x7fff001fed11 = 0xee;
    *(uint64_t*)0x7fff001fed10 = v2673;

    // 0x140bb8512: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v3210;

    // 0x140bb8520: mov qword ptr [rbp - 0x110], rdi
    *(uint8_t*)0x7fff001fed27 = t554;
    *(uint8_t*)0x7fff001fed26 = t555;
    *(uint8_t*)0x7fff001fed25 = t556;
    *(uint8_t*)0x7fff001fed24 = t557;
    *(uint8_t*)0x7fff001fed23 = t558;
    *(uint8_t*)0x7fff001fed22 = t559;
    *(uint8_t*)0x7fff001fed21 = t560;
    *(uint64_t*)0x7fff001fed20 = v3225;

    // 0x140bb852b: mov edx, eax
    *(bytes<0>*)<sym> = t561;

    // 0x140bb852d: and edx, ebx
    *(bytes<0>*)<sym> = t562;

    // 0x140bb8532: cmp r15d, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140bb853c: add eax, r12d
    *(bytes<0>*)<sym> = t561;

    // 0x140bb8554: and r15d, ebx
    *(bytes<0>*)<sym> = t563;

    // 0x140bb8557: cmp edx, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140bb855d: test r12d, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140bb858d: mov qword ptr [rbp - 0xb0], r13
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x1;
    *(uint8_t*)0x7fff001fed83 = 0x40;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x3d;
    *(uint64_t*)0x7fff001fed80 = v2792;

    // 0x140bb859a: movzx edx, r14b
    *(bytes<0>*)<sym> = t564;
    *(bytes<0>*)<sym> = t565;

    // 0x140bb85da: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x7044ce2d63803da8;

    // 0x140bb85e3: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v3581;

    // 0x140bb862b: mov qword ptr [rbp - 0x78], r9
    *(uint64_t*)0x7fff001fedb8 = v3657;

    // 0x140bb86c1: mov qword ptr [rbp - 0x98], rdi
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v3598;

    // 0x140bb86ed: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v3877;

    // 0x140bb870b: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v3915;

    // 0x140bb8765: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v4018;

    // 0x140bb8777: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v4040;

    // 0x140bb87c1: mov qword ptr [rbp - 0x50], r8
    *(uint64_t*)0x7fff001fede0 = v3042;

    // 0x140bb87ea: mov qword ptr [rbp - 0xd8], rdi
    *(uint8_t*)0x7fff001fed5f = 0x1c;
    *(uint8_t*)0x7fff001fed5e = 0xcb;
    *(uint8_t*)0x7fff001fed5d = 0xb4;
    *(uint8_t*)0x7fff001fed5c = 0xd9;
    *(uint8_t*)0x7fff001fed5b = 0x50;
    *(uint8_t*)0x7fff001fed5a = 0xb0;
    *(uint8_t*)0x7fff001fed59 = 0x92;
    *(uint64_t*)0x7fff001fed58 = v4194;

    // 0x140bb88b7: cmp rdx, rdi
    *(bytes<0>*)<sym> = v4438;

    // 0x140bb88ba: adc r15d, esi
    *(bytes<0>*)<sym> = t566;

    // 0x140bb88c0: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140bb88cd: mov qword ptr [rbp - 0xf8], r15
    *(uint8_t*)0x7fff001fed3f = t567;
    *(uint8_t*)0x7fff001fed3e = t568;
    *(uint8_t*)0x7fff001fed3d = t569;
    *(uint8_t*)0x7fff001fed3c = t570;
    *(uint8_t*)0x7fff001fed3b = t571;
    *(uint8_t*)0x7fff001fed3a = t572;
    *(uint8_t*)0x7fff001fed39 = t573;
    *(uint64_t*)0x7fff001fed38 = v4499;

    // 0x140bb8905: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x1;
    *(uint8_t*)0x7fff001fed63 = 0x40;
    *(uint8_t*)0x7fff001fed62 = 0x14;
    *(uint8_t*)0x7fff001fed61 = 0xff;
    *(uint64_t*)0x7fff001fed60 = v4567;

    // 0x140bb89e6: mov qword ptr [rbp - 0x108], r10
    *(uint8_t*)0x7fff001fed2f = t574;
    *(uint8_t*)0x7fff001fed2e = t575;
    *(uint8_t*)0x7fff001fed2d = t576;
    *(uint8_t*)0x7fff001fed2c = t577;
    *(uint8_t*)0x7fff001fed2b = t578;
    *(uint8_t*)0x7fff001fed2a = t579;
    *(uint8_t*)0x7fff001fed29 = t580;
    *(uint64_t*)0x7fff001fed28 = v4826;

    // 0x140bb8a3f: cmp r10, rax
    *(bytes<0>*)<sym> = t581;

    // 0x140bb8a71: and edi, r8d
    *(bytes<0>*)<sym> = t582;

    // 0x140bb8a77: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = t583;
    *(uint8_t*)0x7fff001fee06 = t584;
    *(uint8_t*)0x7fff001fee05 = t585;
    *(uint8_t*)0x7fff001fee04 = t586;
    *(uint8_t*)0x7fff001fee03 = t587;
    *(uint8_t*)0x7fff001fee02 = t588;
    *(uint8_t*)0x7fff001fee01 = t589;
    *(uint64_t*)0x7fff001fee00 = v4992;

    // 0x140bb8b00: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = t590;
    *(uint8_t*)0x7fff001fed6e = t591;
    *(uint8_t*)0x7fff001fed6d = t592;
    *(uint8_t*)0x7fff001fed6c = t593;
    *(uint8_t*)0x7fff001fed6b = t594;
    *(uint8_t*)0x7fff001fed6a = t595;
    *(uint8_t*)0x7fff001fed69 = t596;
    *(uint64_t*)0x7fff001fed68 = v5157;

    // 0x140bb8b4c: mov dword ptr [rbp - 0x8c], ecx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = t597;
    *(uint32_t*)0x7fff001feda4 = t598;

    // 0x140bb8b62: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v5275;

    // 0x140bb8b6d: mov qword ptr [rbp - 0x20], r10
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5297;

    // 0x140bb8ba7: mov qword ptr [rbp - 0x100], r8
    *(uint8_t*)0x7fff001fed37 = 0x39;
    *(uint8_t*)0x7fff001fed36 = 0x43;
    *(uint8_t*)0x7fff001fed35 = 0x3c;
    *(uint8_t*)0x7fff001fed34 = 0x62;
    *(uint8_t*)0x7fff001fed33 = 0xa9;
    *(uint8_t*)0x7fff001fed32 = 0x7b;
    *(uint8_t*)0x7fff001fed31 = 0xbb;
    *(uint64_t*)0x7fff001fed30 = v5368;

    // 0x140bb8c94: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5635;

    // 0x140bb8cee: cmp r9, rax
    *(bytes<0>*)<sym> = 0x89b9292d23b24bac;

    // 0x140bb8d02: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v5759;

    // 0x140bb8e78: mov qword ptr [rcx + r14], r9
    *(uint8_t*)0x7fff001fecff = t599;
    *(uint8_t*)0x7fff001fecfe = t600;
    *(uint8_t*)0x7fff001fecfd = t601;
    *(uint8_t*)0x7fff001fecfc = t602;
    *(uint8_t*)0x7fff001fecfb = t603;
    *(uint8_t*)0x7fff001fecfa = t604;
    *(uint8_t*)0x7fff001fecf9 = t605;
    *(uint64_t*)0x7fff001fecf8 = v6188;

    // 0x140bb8f02: mov qword ptr [rbp - 8], rbx
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v6350;

    // 0x140bb8f60: cmp rbx, rcx
    *(bytes<0>*)<sym> = t606;

    // 0x140bb8f73: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6482;

    // 0x140bb8fa3: mov qword ptr [rbp - 0x78], r10
    *(uint8_t*)0x7fff001fedbf = t607;
    *(uint8_t*)0x7fff001fedbe = t608;
    *(uint8_t*)0x7fff001fedbd = t609;
    *(uint8_t*)0x7fff001fedbc = t610;
    *(uint8_t*)0x7fff001fedbb = t611;
    *(uint8_t*)0x7fff001fedba = t612;
    *(uint8_t*)0x7fff001fedb9 = t613;
    *(uint64_t*)0x7fff001fedb8 = v6551;

    // 0x140bb8fd4: mov qword ptr [rbp - 0xc0], r14
    *(uint8_t*)0x7fff001fed77 = t614;
    *(uint8_t*)0x7fff001fed76 = t615;
    *(uint8_t*)0x7fff001fed75 = t616;
    *(uint8_t*)0x7fff001fed74 = t617;
    *(uint8_t*)0x7fff001fed73 = t618;
    *(uint8_t*)0x7fff001fed72 = t619;
    *(uint8_t*)0x7fff001fed71 = t620;
    *(uint64_t*)0x7fff001fed70 = v6633;

    // 0x140bb8fe8: or eax, edx
    *(bytes<0>*)<sym> = t621;

    // 0x140bb8fea: lea r14d, [rdx + r13]
    *(bytes<0>*)<sym> = t621;

    // 0x140bb9011: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t622;
    *(uint8_t*)0x7fff001fee1e = t623;
    *(uint8_t*)0x7fff001fee1d = t624;
    *(uint8_t*)0x7fff001fee1c = t625;
    *(uint8_t*)0x7fff001fee1b = t626;
    *(uint8_t*)0x7fff001fee1a = t627;
    *(uint8_t*)0x7fff001fee19 = t628;
    *(uint64_t*)0x7fff001fee18 = v6709;

    // 0x140bb901d: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t629;
    *(uint8_t*)0x7fff001fedc6 = t630;
    *(uint8_t*)0x7fff001fedc5 = t631;
    *(uint8_t*)0x7fff001fedc4 = t632;
    *(uint8_t*)0x7fff001fedc3 = t633;
    *(uint8_t*)0x7fff001fedc2 = t634;
    *(uint8_t*)0x7fff001fedc1 = t635;
    *(uint64_t*)0x7fff001fedc0 = v6730;

    // 0x140bb902e: and r9d, ecx
    *(bytes<0>*)<sym> = t636;

    // 0x140bb9049: lea ebx, [rsi + r11]
    *(bytes<0>*)<sym> = t637;

    // 0x140bb904d: or esi, r11d
    *(bytes<0>*)<sym> = t637;

    // 0x140bb9052: cmp eax, r9d
    *(bytes<0>*)<sym> = t638;

    // 0x140bb905c: cmp r14d, r9d
    *(bytes<0>*)<sym> = t638;

    // 0x140bb9063: add ebx, edi
    *(bytes<0>*)<sym> = t639;

    // 0x140bb9068: and r10d, ecx
    *(bytes<0>*)<sym> = t640;

    // 0x140bb906b: sub ebx, esi
    *(bytes<0>*)<sym> = t641;

    // 0x140bb906d: sub ebx, r8d
    *(bytes<0>*)<sym> = t642;

    // 0x140bb9070: and ecx, ebx
    *(bytes<0>*)<sym> = t643;

    // 0x140bb908d: cmp edx, r10d
    *(bytes<0>*)<sym> = t644;

    // 0x140bb9093: add r11d, edi
    *(bytes<0>*)<sym> = t645;

    // 0x140bb9096: test r11d, 0x7fffffff
    *(bytes<0>*)<sym> = t646;

    // 0x140bb90a7: cmp ecx, r10d
    *(bytes<0>*)<sym> = t647;

    // 0x140bb90ad: add esi, r8d
    *(bytes<0>*)<sym> = t648;

    // 0x140bb90b0: neg esi
    *(bytes<0>*)<sym> = t649;

    // 0x140bb90b2: test esi, 0x7fffffff
    *(bytes<0>*)<sym> = t650;

    // 0x140bb90db: movzx eax, r9b
    *(bytes<0>*)<sym> = t651;
    *(bytes<0>*)<sym> = t652;

    // 0x140bb9130: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v7174;

    // 0x140bb9151: mov qword ptr [rbp - 0x68], r14
    *(uint8_t*)0x7fff001fedcf = t653;
    *(uint8_t*)0x7fff001fedce = t654;
    *(uint8_t*)0x7fff001fedcd = t655;
    *(uint8_t*)0x7fff001fedcc = t656;
    *(uint8_t*)0x7fff001fedcb = t657;
    *(uint8_t*)0x7fff001fedca = t658;
    *(uint8_t*)0x7fff001fedc9 = t659;
    *(uint64_t*)0x7fff001fedc8 = v7245;

    // 0x140bb91ad: mov qword ptr [rbp - 0x58], r8
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v7392;

    // 0x140bb91b1: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v7408;

    // 0x140bb91bf: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = t660;
    *(uint8_t*)0x7fff001fedd6 = t661;
    *(uint8_t*)0x7fff001fedd5 = t662;
    *(uint8_t*)0x7fff001fedd4 = t663;
    *(uint8_t*)0x7fff001fedd3 = t664;
    *(uint8_t*)0x7fff001fedd2 = t665;
    *(uint8_t*)0x7fff001fedd1 = t666;
    *(uint64_t*)0x7fff001fedd0 = v7443;

    // 0x140bb91c5: cmp qword ptr [rbp - 0xc8], 0
    *(bytes<0>*)<sym> = v5157;

    // 0x140bb91d0: mov edx, dword ptr [rbp - 0x8c]
    *(bytes<0>*)<sym> = t598;

    // 0x140bb91d6: and edx, eax
    *(bytes<0>*)<sym> = t667;

    // 0x140bb91ec: or edx, ecx
    *(bytes<0>*)<sym> = t668;

    // 0x140bb91fd: and eax, edx
    *(bytes<0>*)<sym> = t669;

    // 0x140bb9222: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t670;
    *(uint8_t*)0x7fff001fee1e = t671;
    *(uint8_t*)0x7fff001fee1d = t672;
    *(uint8_t*)0x7fff001fee1c = t673;
    *(uint8_t*)0x7fff001fee1b = t674;
    *(uint8_t*)0x7fff001fee1a = t675;
    *(uint8_t*)0x7fff001fee19 = t676;
    *(uint64_t*)0x7fff001fee18 = v7556;

    // 0x140bb9230: mov r14d, r11d
    *(bytes<0>*)<sym> = t677;

    // 0x140bb9233: and r14d, r15d
    *(bytes<0>*)<sym> = t678;

    // 0x140bb9236: lea eax, [r11 + 0x7ffffe8]
    *(bytes<0>*)<sym> = t679;

    // 0x140bb923d: and eax, r15d
    *(bytes<0>*)<sym> = t680;

    // 0x140bb9247: mov r12d, edi
    *(bytes<0>*)<sym> = t681;

    // 0x140bb924a: and r12d, r15d
    *(bytes<0>*)<sym> = t682;

    // 0x140bb924f: cmp r14d, eax
    *(bytes<0>*)<sym> = t683;

    // 0x140bb926d: mov qword ptr [rsi + r8], r9
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v7640;

    // 0x140bb9271: lea esi, [rdi + r15]
    *(bytes<0>*)<sym> = t684;

    // 0x140bb9275: add esi, edx
    *(bytes<0>*)<sym> = t685;

    // 0x140bb9281: and r8d, r15d
    *(bytes<0>*)<sym> = t686;

    // 0x140bb9288: cmp r12d, r8d
    *(bytes<0>*)<sym> = t687;

    // 0x140bb9292: movzx edx, dl
    *(bytes<0>*)<sym> = t688;
    *(bytes<0>*)<sym> = t689;

    // 0x140bb9295: add edx, r11d
    *(bytes<0>*)<sym> = t690;

    // 0x140bb9298: dec edx
    *(bytes<0>*)<sym> = t691;

    // 0x140bb9355: add ecx, eax
    *(bytes<0>*)<sym> = t692;

    // 0x140bb9357: and ecx, r15d
    *(bytes<0>*)<sym> = t693;

    // 0x140bb9363: cmp r14d, ecx
    *(bytes<0>*)<sym> = t694;

    // 0x140bb936a: add edx, esi
    *(bytes<0>*)<sym> = t695;

    // 0x140bb936c: add edi, edx
    *(bytes<0>*)<sym> = t696;

    // 0x140bb937c: add eax, r11d
    *(bytes<0>*)<sym> = t697;

    // 0x140bb937f: and r9d, r15d
    *(bytes<0>*)<sym> = t698;

    // 0x140bb9384: cmp r12d, r9d
    *(bytes<0>*)<sym> = t699;

    // 0x140bb938e: test edx, 0x7ffffff
    *(bytes<0>*)<sym> = t700;

    // 0x140bb9398: and r9d, esi
    *(bytes<0>*)<sym> = t701;

    // 0x140bb939b: or r9d, edi
    *(bytes<0>*)<sym> = t702;

    // 0x140bb939e: add r9d, eax
    *(bytes<0>*)<sym> = t703;

    // 0x140bb93df: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t704;
    *(uint8_t*)0x7fff001fee1e = t705;
    *(uint8_t*)0x7fff001fee1d = t706;
    *(uint8_t*)0x7fff001fee1c = t707;
    *(uint8_t*)0x7fff001fee1b = t708;
    *(uint8_t*)0x7fff001fee1a = t709;
    *(uint8_t*)0x7fff001fee19 = t710;
    *(uint64_t*)0x7fff001fee18 = v8147;

    // 0x140bb9424: or ebx, r11d
    *(bytes<0>*)<sym> = t711;

    // 0x140bb9427: cmp rdx, rdi
    *(bytes<0>*)<sym> = v8202;

    // 0x140bb942a: adc eax, r11d
    *(bytes<0>*)<sym> = t712;

    // 0x140bb9430: cmp rdx, rcx
    *(bytes<0>*)<sym> = v8202;

    // 0x140bb9433: sbb eax, ebx
    *(bytes<0>*)<sym> = t713;

    // 0x140bb94d5: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t714;
    *(uint8_t*)0x7fff001fedee = t715;
    *(uint8_t*)0x7fff001feded = t716;
    *(uint8_t*)0x7fff001fedec = t717;
    *(uint8_t*)0x7fff001fedeb = t718;
    *(uint8_t*)0x7fff001fedea = t719;
    *(uint8_t*)0x7fff001fede9 = t720;
    *(uint64_t*)0x7fff001fede8 = v8477;

    // 0x140bb94dd: mov qword ptr [rbp - 0x10], r13
    *(uint8_t*)0x7fff001fee27 = t721;
    *(uint8_t*)0x7fff001fee26 = t722;
    *(uint8_t*)0x7fff001fee25 = t723;
    *(uint8_t*)0x7fff001fee24 = t724;
    *(uint8_t*)0x7fff001fee23 = t725;
    *(uint8_t*)0x7fff001fee22 = t726;
    *(uint8_t*)0x7fff001fee21 = t727;
    *(uint64_t*)0x7fff001fee20 = v8492;

    // 0x140bb94f7: mov edx, edi
    *(bytes<0>*)<sym> = t728;

    // 0x140bb94f9: and edx, r15d
    *(bytes<0>*)<sym> = t729;

    // 0x140bb94fc: lea esi, [rdi - 1]
    *(bytes<0>*)<sym> = t730;

    // 0x140bb94ff: and esi, r15d
    *(bytes<0>*)<sym> = t731;

    // 0x140bb950c: mov edi, r14d
    *(bytes<0>*)<sym> = t732;

    // 0x140bb950f: and edi, r15d
    *(bytes<0>*)<sym> = t733;

    // 0x140bb9515: cmp edx, esi
    *(bytes<0>*)<sym> = t734;

    // 0x140bb951b: lea edx, [r14 + r15]
    *(bytes<0>*)<sym> = t735;

    // 0x140bb951f: add edx, r9d
    *(bytes<0>*)<sym> = t736;

    // 0x140bb952c: and r12d, r15d
    *(bytes<0>*)<sym> = t737;

    // 0x140bb9536: cmp edi, r12d
    *(bytes<0>*)<sym> = t738;

    // 0x140bb9540: movzx edi, r9b
    *(bytes<0>*)<sym> = t739;
    *(bytes<0>*)<sym> = t740;

    // 0x140bb9544: add edi, edx
    *(bytes<0>*)<sym> = t741;

    // 0x140bb9546: dec edi
    *(bytes<0>*)<sym> = t742;

    // 0x140bb95a4: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = t743;
    *(uint8_t*)0x7fff001fee26 = t744;
    *(uint8_t*)0x7fff001fee25 = t745;
    *(uint8_t*)0x7fff001fee24 = t746;
    *(uint8_t*)0x7fff001fee23 = t747;
    *(uint8_t*)0x7fff001fee22 = t748;
    *(uint8_t*)0x7fff001fee21 = t749;
    *(uint64_t*)0x7fff001fee20 = v8739;

    // 0x140bb95a8: mov edi, ecx
    *(bytes<0>*)<sym> = t750;

    // 0x140bb95aa: and edi, r15d
    *(bytes<0>*)<sym> = t751;

    // 0x140bb95ad: lea esi, [rcx + r13]
    *(bytes<0>*)<sym> = t752;

    // 0x140bb95b1: and esi, r15d
    *(bytes<0>*)<sym> = t753;

    // 0x140bb95bb: mov r10d, r9d
    *(bytes<0>*)<sym> = t754;

    // 0x140bb95be: and r10d, r15d
    *(bytes<0>*)<sym> = t755;

    // 0x140bb95c3: cmp edi, esi
    *(bytes<0>*)<sym> = t756;

    // 0x140bb95c8: add r14d, eax
    *(bytes<0>*)<sym> = t757;

    // 0x140bb95cb: add r9d, r14d
    *(bytes<0>*)<sym> = t758;

    // 0x140bb95ce: and r15d, r9d
    *(bytes<0>*)<sym> = t759;

    // 0x140bb95dc: add ecx, edx
    *(bytes<0>*)<sym> = t760;

    // 0x140bb95e0: cmp r10d, r15d
    *(bytes<0>*)<sym> = t761;

    // 0x140bb9603: mov qword ptr [r10], r9
    *(uint8_t*)0x7fff001fee47 = t762;
    *(uint8_t*)0x7fff001fee46 = t763;
    *(uint8_t*)0x7fff001fee45 = t764;
    *(uint8_t*)0x7fff001fee44 = t765;
    *(uint8_t*)0x7fff001fee43 = t766;
    *(uint8_t*)0x7fff001fee42 = t767;
    *(uint8_t*)0x7fff001fee41 = t768;
    *(uint64_t*)0x7fff001fee40 = v8892;

    // 0x140bb960a: mov qword ptr [r10 + 8], r15
    *(uint8_t*)0x7fff001fee4f = t769;
    *(uint8_t*)0x7fff001fee4e = t770;
    *(uint8_t*)0x7fff001fee4d = t771;
    *(uint8_t*)0x7fff001fee4c = t772;
    *(uint8_t*)0x7fff001fee4b = t773;
    *(uint8_t*)0x7fff001fee4a = t774;
    *(uint8_t*)0x7fff001fee49 = t775;
    *(uint64_t*)0x7fff001fee48 = v8907;

    // 0x140bb9612: mov qword ptr [r10 + 0x30], r15
    *(uint8_t*)0x7fff001fee77 = t776;
    *(uint8_t*)0x7fff001fee76 = t777;
    *(uint8_t*)0x7fff001fee75 = t778;
    *(uint8_t*)0x7fff001fee74 = t779;
    *(uint8_t*)0x7fff001fee73 = t780;
    *(uint8_t*)0x7fff001fee72 = t781;
    *(uint8_t*)0x7fff001fee71 = t782;
    *(uint64_t*)0x7fff001fee70 = v8920;

    // 0x140bb961a: mov qword ptr [r10 + 0x88], r15
    *(uint8_t*)0x7fff001feecf = t783;
    *(uint8_t*)0x7fff001feece = t784;
    *(uint8_t*)0x7fff001feecd = t785;
    *(uint8_t*)0x7fff001feecc = t786;
    *(uint8_t*)0x7fff001feecb = t787;
    *(uint8_t*)0x7fff001feeca = t788;
    *(uint8_t*)0x7fff001feec9 = t789;
    *(uint64_t*)0x7fff001feec8 = v8933;

    // 0x140bb9621: mov qword ptr [r10 + 0xe8], r8
    *(uint8_t*)0x7fff001fef2f = t790;
    *(uint8_t*)0x7fff001fef2e = t791;
    *(uint8_t*)0x7fff001fef2d = t792;
    *(uint8_t*)0x7fff001fef2c = t793;
    *(uint8_t*)0x7fff001fef2b = t794;
    *(uint8_t*)0x7fff001fef2a = t795;
    *(uint8_t*)0x7fff001fef29 = t796;
    *(uint64_t*)0x7fff001fef28 = v8349;

    // 0x140bb9628: mov qword ptr [r10 + 0xf0], rbx
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v8458;

    // 0x140bb9638: test r14d, 0x7ffffff
    *(bytes<0>*)<sym> = t797;

    // 0x140bb9643: and r8d, eax
    *(bytes<0>*)<sym> = t798;

    // 0x140bb9646: or r8d, edx
    *(bytes<0>*)<sym> = t799;

    // 0x140bb9649: add r8d, ecx
    *(bytes<0>*)<sym> = t800;

    // 0x140bb9684: mov qword ptr [r10 + 0x100], r11
    *(uint8_t*)0x7fff001fef47 = t801;
    *(uint8_t*)0x7fff001fef46 = t802;
    *(uint8_t*)0x7fff001fef45 = t803;
    *(uint8_t*)0x7fff001fef44 = t804;
    *(uint8_t*)0x7fff001fef43 = t805;
    *(uint8_t*)0x7fff001fef42 = t806;
    *(uint8_t*)0x7fff001fef41 = t807;
    *(uint64_t*)0x7fff001fef40 = v9072;

    // 0x140bb96f6: mov qword ptr [rbx + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t808;
    *(uint8_t*)0x7fff001fefb6 = t809;
    *(uint8_t*)0x7fff001fefb5 = t810;
    *(uint8_t*)0x7fff001fefb4 = t811;
    *(uint8_t*)0x7fff001fefb3 = t812;
    *(uint8_t*)0x7fff001fefb2 = t813;
    *(uint8_t*)0x7fff001fefb1 = t814;
    *(uint64_t*)0x7fff001fefb0 = v9194;

    // 0x140bb9772: mov qword ptr [rbx + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t815;
    *(uint8_t*)0x7fff001fefde = t816;
    *(uint8_t*)0x7fff001fefdd = t817;
    *(uint8_t*)0x7fff001fefdc = t818;
    *(uint8_t*)0x7fff001fefdb = t819;
    *(uint8_t*)0x7fff001fefda = t820;
    *(uint8_t*)0x7fff001fefd9 = t821;
    *(uint64_t*)0x7fff001fefd8 = v9325;

    // 0x140447d7b: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x44;
    *(uint8_t*)0x7fff001fee39 = 0x7d;
    *(uint64_t*)0x7fff001fee38 = 0x140447d80;

    // 0x140447d88: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x44;
    *(uint8_t*)0x7fff001feff9 = 0x7d;
    *(uint64_t*)0x7fff001feff8 = 0x140447d8c;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t822;
    *(uint8_t*)0x7fff001feff6 = t823;
    *(uint8_t*)0x7fff001feff5 = t824;
    *(uint8_t*)0x7fff001feff4 = t825;
    *(uint8_t*)0x7fff001feff3 = t826;
    *(uint8_t*)0x7fff001feff2 = t827;
    *(uint8_t*)0x7fff001feff1 = t828;
    *(uint64_t*)0x7fff001feff0 = v9572;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t829;
    *(uint8_t*)0x7fff001fefee = t830;
    *(uint8_t*)0x7fff001fefed = t831;
    *(uint8_t*)0x7fff001fefec = t832;
    *(uint8_t*)0x7fff001fefeb = t833;
    *(uint8_t*)0x7fff001fefea = t834;
    *(uint8_t*)0x7fff001fefe9 = t835;
    *(uint64_t*)0x7fff001fefe8 = v9580;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t836;
    *(uint8_t*)0x7fff001fefe6 = t837;
    *(uint8_t*)0x7fff001fefe5 = t838;
    *(uint8_t*)0x7fff001fefe4 = t839;
    *(uint8_t*)0x7fff001fefe3 = t840;
    *(uint8_t*)0x7fff001fefe2 = t841;
    *(uint8_t*)0x7fff001fefe1 = t842;
    *(uint64_t*)0x7fff001fefe0 = v9612;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t843;
    *(uint8_t*)0x7fff001fefde = t844;
    *(uint8_t*)0x7fff001fefdd = t845;
    *(uint8_t*)0x7fff001fefdc = t846;
    *(uint8_t*)0x7fff001fefdb = t847;
    *(uint8_t*)0x7fff001fefda = t848;
    *(uint8_t*)0x7fff001fefd9 = t849;
    *(uint64_t*)0x7fff001fefd8 = v9610;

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
    *(uint8_t*)0x0 = t850;
    *(uint8_t*)0x0 = t850;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t851;
    *(uint8_t*)0x0 = t851;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t852;
    *(uint8_t*)0x0 = t852;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t853;
    *(uint8_t*)0x0 = t853;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t854;
    *(uint8_t*)0x0 = t854;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t855;
    *(uint8_t*)0x0 = t855;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t856;
    *(uint8_t*)0x0 = t856;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t857;
    *(uint8_t*)0x0 = t857;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t858;
    *(uint8_t*)0x0 = t858;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t859;
    *(uint8_t*)0x0 = t859;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t860;
    *(uint8_t*)0x0 = t860;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t861;
    *(uint8_t*)0x0 = t861;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t862;
    *(uint8_t*)0x0 = t862;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t863;
    *(uint8_t*)0x0 = t863;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t864;
    *(uint8_t*)0x0 = t864;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t865;
    *(uint8_t*)0x0 = t865;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t866;
    *(uint8_t*)0x0 = t866;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t867;
    *(uint8_t*)0x0 = t867;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t868;
    *(uint8_t*)0x0 = t868;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t869;
    *(uint8_t*)0x0 = t869;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t870;
    *(uint8_t*)0x0 = t870;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t871;
    *(uint8_t*)0x0 = t871;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t872;
    *(uint8_t*)0x0 = t872;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t873;
    *(uint8_t*)0x0 = t873;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t874;
    *(uint8_t*)0x0 = t874;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t875;
    *(uint8_t*)0x0 = t875;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t876;
    *(uint8_t*)0x0 = t876;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t877;
    *(uint8_t*)0x0 = t877;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t878;
    *(uint8_t*)0x0 = t878;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t879;
    *(uint8_t*)0x0 = t879;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t880;
    *(uint8_t*)0x0 = t880;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t881;
    *(uint8_t*)0x0 = t881;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t882;
    *(uint8_t*)0x0 = t882;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t883;
    *(uint8_t*)0x0 = t883;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t884;
    *(uint8_t*)0x0 = t884;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t885;
    *(uint8_t*)0x0 = t885;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t886;
    *(uint8_t*)0x0 = t886;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t887;
    *(uint8_t*)0x0 = t887;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t888;
    *(uint8_t*)0x0 = t888;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t889;
    *(uint8_t*)0x0 = t889;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t890;
    *(uint8_t*)0x0 = t890;

    // 0x17d7a31d5cd24664: add byte ptr [rax], al
    *(uint8_t*)0x0 = t891;
    *(uint8_t*)0x0 = t891;

    // 0x17d7a31d5cd24666: add byte ptr [rax], al
    *(uint8_t*)0x0 = t892;
    *(uint8_t*)0x0 = t892;
```
