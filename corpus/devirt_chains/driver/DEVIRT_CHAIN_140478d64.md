# Devirtualized pseudocode — chain driver_140478d64

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140478d64` |
| seed | `0x33beb33138545213` |
| insns_emulated | `4000` |
| expected_insns | `1826` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xb3e9f2c4ce452c74` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1708 |
| raw mem_writes | 6055 |
| stmts after lifting | 3680 |
| constant-only writes before fold | 1803 |
| constant-only writes after fold  | 1803 |
| byte-stores coalesced | 181 |
| stmts killed by DCE | 1128 |
| CSE duplicate RHS avoided | 81 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 2.81 |

## Final register state (meta.final_regs)

```
   rax = 0xb3e9f2c4ce451c32
   rcx = 0xcc5fab593150a511
   rdx = 0x6a0c3347d702491d
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0xb3e9f2c4ce452c76
```

## CSE common sub-expressions

```
    t1 = (v3201 * v2987)
    t2 = zext<?>(v3218)
    t3 = zext<?>(v3221)
    t4 = zext<?>(v3238)
    t5 = zext<?>(v3243)
    t6 = (v3260 >> 0x1e)
    t7 = zext<?>(v3269)
    t8 = zext<?>(v3272)
    t9 = concat(0x0, (((~(v3298) & ~(v3302)) == 1) ? 0x1 : 0x0))
   t10 = zext<?>(v3306)
   t11 = zext<?>(v3315)
   t12 = (v3316 << 0x1e)
   t13 = (v3244 | v3320)
   t14 = zext<?>(v3334)
   t15 = (v3349 >> 0x3c)
   t16 = concat(0x0, extract<7:0>(v3351))
   t17 = concat(extract<63:8>(v3335), (((~(v3379) & ~(v3383)) == 1) ? 0x1 : 0x0))
   t18 = concat(extract<63:8>(v3307), ((v3392 == 1) ? 0x1 : 0x0))
   t19 = concat(0x0, ((((~(v3298) & ~(v3302)) == 1) ? 0x1 : 0x0) & ((v3392 == 1) ? 0x1 : 0x0)))
   t20 = concat(0x0, (((((~(v3298) & ~(v3302)) == 1) ? 0x1 : 0x0) & ((v3392 == 1) ? 0x1 : 0x0)) | (((~(v3379) & ~(v3383)) == 1) ? 0x1 : 0x0)))
   t21 = concat(0x0, ((((((~(v3298) & ~(v3302)) == 1) ? 0x1 : 0x0) & ((v3392 == 1) ? 0x1 : 0x0)) | (((~(v3379) & ~(v3383)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v3351)))
   t22 = zext<?>(v3419)
   t23 = (v3420 << 0x3c)
   t24 = (v3327 & v3429)
   t25 = (v3431 | v3422)
   t26 = (v3447 - v3438)
   t27 = zext<?>(v4114)
   t28 = zext<?>(v4119)
   t29 = concat(0x0, (((~(v4145) & ~(v4149)) == 1) ? 0x1 : 0x0))
   t30 = zext<?>(v4166)
   t31 = zext<?>(v4175)
   t32 = (v4176 << 0x1e)
   t33 = (v4120 | v4186)
   t34 = concat(0x0, v3366)
   t35 = zext<?>(v4215)
   t36 = concat(extract<63:8>(v4216), (((~(v4225) & ~(v4229)) == 1) ? 0x1 : 0x0))
   t37 = concat(0x7fff001fec, ((v4238 == 1) ? 0x1 : 0x0))
   t38 = concat(0x0, ((((~(v4145) & ~(v4149)) == 1) ? 0x1 : 0x0) & ((v4238 == 1) ? 0x1 : 0x0)))
   t39 = concat(0x0, (((((~(v4145) & ~(v4149)) == 1) ? 0x1 : 0x0) & ((v4238 == 1) ? 0x1 : 0x0)) | (((~(v4225) & ~(v4229)) == 1) ? 0x1 : 0x0)))
   t40 = concat(0x0, ((((((~(v4145) & ~(v4149)) == 1) ? 0x1 : 0x0) & ((v4238 == 1) ? 0x1 : 0x0)) | (((~(v4225) & ~(v4229)) == 1) ? 0x1 : 0x0)) + v3366))
   t41 = zext<?>(v4265)
   t42 = (v4266 << 0x3c)
   t43 = (v4193 & v4275)
   t44 = (v4277 | v4268)
   t45 = (v4291 - v4284)
   t46 = (v4327 - v4284)
   t47 = (v4335 - v4305)
   t48 = (v4351 + v4343)
   t49 = zext<?>(v4363)
   t50 = zext<?>(v4418)
   t51 = zext<?>(v4426)
   t52 = zext<?>(v4434)
   t53 = zext<?>(v4464)
   t54 = zext<?>(v4474)
   t55 = zext<?>(v4535)
   t56 = zext<?>(v4559)
   t57 = zext<?>(v4567)
   t58 = zext<?>(v4575)
   t59 = zext<?>(v4592)
   t60 = concat(extract<63:8>(v4475), 0x0)
   t61 = concat(extract<63:8>(v4536), 0x0)
   t62 = concat(extract<63:8>(v4593), extract<7:0>(v4592))
   t63 = zext<?>(v4730)
   t64 = zext<?>(v4733)
   t65 = zext<?>(v4741)
   t66 = zext<?>(v4749)
   t67 = zext<?>(v4766)
   t68 = zext<?>(v4775)
   t69 = (v4958 * v2987)
   t70 = (v4966 ^ v4964)
   t71 = (v4968 * v4964)
   t72 = (v4979 >> 0x3c)
   t73 = (v4988 >> 0x20)
   t74 = (v4990 >> (zext<64>(extract<7:0>(v4981)) & 0x3f))
   t75 = (v4997 ^ v4975)
   t76 = (v5015 ^ v5013)
   t77 = (v5017 * v5013)
   t78 = (v5028 >> 0x3c)
   t79 = (v5037 >> 0x20)
   t80 = (v5039 >> (zext<64>(extract<7:0>(v5030)) & 0x3f))
   t81 = (v5011 * v4964)
   t82 = (v5046 ^ v5024)
   t83 = (v5057 * v5013)
   t84 = (v5064 ^ v5053)
   t85 = (v5075 ^ v5068)
   t86 = concat(0x0, ((v5089 == 0) ? 0x1 : 0x0))
   t87 = (v5117 ^ v5104)
   t88 = (v5119 * v5104)
   t89 = (v5130 >> 0x3c)
   t90 = (v5139 >> 0x20)
   t91 = (v5141 >> (zext<64>(extract<7:0>(v5132)) & 0x3f))
   t92 = (v5155 + v4284)
   t93 = (v5148 ^ v5126)
   t94 = (v5174 * v5104)
   t95 = (v5181 ^ v5053)
   t96 = (v5203 ^ v5185)
   t97 = concat(0x0, ((v5217 == 0) ? 0x1 : 0x0))
   t98 = (v5212 | v5084)
   t99 = concat(0x0, ((v5244 == 1) ? 0x1 : 0x0))
  t100 = (v4960 ^ v5248)
  t101 = (v5250 * v5248)
  t102 = (v5261 >> 0x3c)
  t103 = (v5270 >> 0x20)
  t104 = (v5272 >> (zext<64>(extract<7:0>(v5263)) & 0x3f))
  t105 = (v5279 ^ v5257)
  t106 = (v5286 * v5248)
  t107 = (v5293 ^ v5053)
  t108 = concat(0x0, ((v5319 == 0) ? 0x1 : 0x0))
  t109 = concat(0x0, ((v5319 == 1) ? 0x1 : 0x0))
  t110 = zext<?>(v5363)
  t111 = (v4950 * v5364)
  t112 = (v5387 - v5371)
  t113 = (v5429 - v5371)
  t114 = (v5437 - v5412)
  t115 = (v5453 + v5445)
  t116 = (v5377 + v5371)
  t117 = (v5531 + v5412)
  t118 = (v5611 * v5364)
  t119 = (v5623 - v5619)
  t120 = (v5646 - v5619)
  t121 = (v5654 - v5633)
  t122 = (v5670 + v5662)
  t123 = (v5619 + v5747)
  t124 = (v5749 + v5633)
  t125 = (v5944 * v5364)
  t126 = (v5958 - v5952)
  t127 = (v5952 + v5747)
  t128 = (v6112 * v5364)
  t129 = (v6178 - v6174)
  t130 = (v6174 + v5934)
  t131 = (v6245 * v5364)
  t132 = (v6257 - v6253)
  t133 = (v6253 + v5934)
  t134 = (v6328 - v5934)
  t135 = (v6330 + v6321)
  t136 = (v6311 * v5364)
  t137 = (v6361 - v6346)
  t138 = (v6338 - v6346)
  t139 = (v6379 - v6375)
  t140 = (v6395 + v6387)
  t141 = (v6346 + v5934)
  t142 = (v6405 + v6375)
  t143 = (v6478 * v5364)
  t144 = (v5934 + v6505)
  t145 = (v6772 - v6505)
  t146 = (v6497 + v6774)
  t147 = (v6520 + v6792)
  t148 = (v6924 - v6505)
  t149 = (v6932 - v6792)
  t150 = (v6948 + v6940)
  t151 = (v6974 + v6774)
  t152 = (v6981 - v6792)
  t153 = (v7030 + v7022)
  t154 = (v7207 ^ v7205)
  t155 = (v7209 * v7205)
  t156 = (v7220 >> 0x3c)
  t157 = (v7229 >> 0x20)
  t158 = (v7231 >> (zext<64>(extract<7:0>(v7222)) & 0x3f))
  t159 = (v7238 ^ v7216)
  t160 = (v7264 * v7205)
  t161 = (v7271 ^ v5053)
  t162 = (v7286 ^ v7282)
  t163 = (v7288 * v7282)
  t164 = (v7299 >> 0x3c)
  t165 = (v7308 >> 0x20)
  t166 = (v7310 >> (zext<64>(extract<7:0>(v7301)) & 0x3f))
  t167 = (v7324 + v7275)
  t168 = (v7317 ^ v7295)
  t169 = (v7334 * v7282)
  t170 = (v7347 ^ v7345)
  t171 = (v7349 * v7345)
  t172 = (v7360 >> 0x3c)
  t173 = (v7369 >> 0x20)
  t174 = (v7371 >> (zext<64>(extract<7:0>(v7362)) & 0x3f))
  t175 = (v7378 ^ v7356)
  t176 = (v7385 * v7345)
  t177 = (v7341 ^ v7392)
  t178 = (v7405 ^ v7403)
  t179 = (v7409 * v7403)
  t180 = (v7420 >> 0x3c)
  t181 = (v7429 >> 0x20)
  t182 = (v7431 >> (zext<64>(extract<7:0>(v7422)) & 0x3f))
  t183 = (v7445 ^ v7396)
  t184 = (v7438 ^ v7416)
  t185 = (v7467 * v7403)
  t186 = (v7474 ^ v7392)
  t187 = (v7485 ^ v7478)
  t188 = (v7326 * v5364)
  t189 = (v7546 - v7522)
  t190 = (v7560 | v7494)
  t191 = concat(extract<63:8>(v7454), ((v7567 == 1) ? 0x1 : 0x0))
  t192 = (v7573 ^ v7571)
  t193 = (v7575 * v7571)
  t194 = (v7586 >> 0x3c)
  t195 = (v7595 >> 0x20)
  t196 = (v7597 >> (zext<64>(extract<7:0>(v7588)) & 0x3f))
  t197 = (v7604 ^ v7582)
  t198 = (v7611 * v7571)
  t199 = concat(0x0, (0x1 & ((v7567 == 1) ? 0x1 : 0x0)))
  t200 = (v7618 ^ v7392)
  t201 = (v7638 ^ v7631)
  t202 = concat(0x0, ((v7652 == 1) ? 0x1 : 0x0))
  t203 = zext<?>(v7668)
  t204 = (v7671 ^ v7673)
  t205 = (v7675 * v7673)
  t206 = (v7686 >> 0x3c)
  t207 = (v7695 >> 0x20)
  t208 = (v7697 >> (zext<64>(extract<7:0>(v7688)) & 0x3f))
  t209 = zext<?>(v7711)
  t210 = (v7704 ^ v7682)
  t211 = (v7730 * v7673)
  t212 = (v7737 ^ v7392)
  t213 = (v7556 + v7522)
  t214 = (v7767 - v7759)
  t215 = (v7819 + v7769)
  t216 = (v7821 * v7712)
  t217 = (v7969 + v7759)
  t218 = (v8225 - v8106)
  t219 = (v8239 - v8106)
  t220 = (v8257 + v8249)
  t221 = (v8271 ^ v8267)
  t222 = (v8273 * v8267)
  t223 = (v8284 >> 0x3c)
  t224 = (v8293 >> 0x20)
  t225 = (v8295 >> (zext<64>(extract<7:0>(v8286)) & 0x3f))
  t226 = (v8311 ^ v8309)
  t227 = (v8313 * v8309)
  t228 = (v8324 >> 0x3c)
  t229 = (v8333 >> 0x20)
  t230 = (v8335 >> (zext<64>(extract<7:0>(v8326)) & 0x3f))
  t231 = (v8302 ^ v8280)
  t232 = (v8349 * v8267)
  t233 = (v8342 ^ v8320)
  t234 = (v8360 * v8309)
  t235 = (v8367 ^ v8356)
  t236 = (v8378 ^ v8371)
  t237 = (v8389 ^ v8387)
  t238 = (v8391 * v8387)
  t239 = (v8402 >> 0x3c)
  t240 = (v8411 >> 0x20)
  t241 = (v8413 >> (zext<64>(extract<7:0>(v8404)) & 0x3f))
  t242 = (v8420 ^ v8398)
  t243 = (v8427 * v8387)
  t244 = (v8434 ^ v8356)
  t245 = (v8445 ^ v8438)
  t246 = (v8456 ^ v8454)
  t247 = (v8458 * v8454)
  t248 = (v8469 >> 0x3c)
  t249 = (v8478 >> 0x20)
  t250 = (v8480 >> (zext<64>(extract<7:0>(v8471)) & 0x3f))
  t251 = (v8447 | v8380)
  t252 = (v8487 ^ v8465)
  t253 = (v8501 * v8454)
  t254 = (v8508 ^ v8356)
  t255 = (v8519 ^ v8512)
  t256 = (v8553 - v8534)
  t257 = (v8534 + v2954)
  t258 = (v8521 | v8494)
  t259 = concat(0x0, ((v8608 == 1) ? 0x1 : 0x0))
  t260 = (v8614 ^ v8612)
  t261 = (v8616 * v8612)
  t262 = (v8627 >> 0x3c)
  t263 = (v8636 >> 0x20)
  t264 = (v8638 >> (zext<64>(extract<7:0>(v8629)) & 0x3f))
  t265 = (v8645 ^ v8623)
  t266 = (v8672 * v8612)
  t267 = (v8679 ^ v8356)
  t268 = (v8701 - v8106)
  t269 = (v8735 + v8727)
  t270 = (v8830 - v2987)
  t271 = (v8821 + v8832)
  t272 = (v8840 * v5364)
  t273 = (v8868 | v7528)
  t274 = (v9268 + v8832)
  t275 = (v9275 + v9259)
  t276 = (v9283 - v8848)
  t277 = (v9291 * v8870)
  t278 = (v8832 + v3093)
  t279 = (v9303 - v8848)
  t280 = (v9311 - v9299)
  t281 = (v8848 + v9299)
  t282 = (v8828 - v9333)
  t283 = (v8848 + v2987)
  t284 = (v9363 - v9355)
  t285 = (v9365 - v9299)
  t286 = (v9399 + v9397)
  t287 = (v9355 + v9299)
  t288 = (v9461 + v9453)
  t289 = zext<?>(v9498)
  t290 = zext<?>(v9501)
  t291 = zext<?>(v9509)
  t292 = zext<?>(v9520)
  t293 = zext<?>(v9525)
  t294 = zext<?>(v9533)
  t295 = zext<?>(v9542)
  t296 = zext<?>(v9551)
  t297 = zext<?>(v9560)
  t298 = (v9568 >> 0x1e)
  t299 = (v9577 >> 0x1d)
  t300 = zext<?>(v9586)
  t301 = concat(0x0, ((v9603 == 1) ? 0x1 : 0x0))
  t302 = concat(0x0, (((~(v9620) & ~(v9624)) == 1) ? 0x1 : 0x0))
  t303 = zext<?>(v9628)
  t304 = zext<?>(v9639)
  t305 = zext<?>(v9644)
  t306 = zext<?>(v9653)
  t307 = (v9654 << 0x1e)
  t308 = (v9561 | v9664)
  t309 = zext<?>(v9680)
  t310 = zext<?>(v9688)
  t311 = (v9698 >> 0x3c)
  t312 = concat(extract<63:8>(v9629), ((v9712 == 1) ? 0x1 : 0x0))
  t313 = concat(0x0, (((v9603 == 1) ? 0x1 : 0x0) & ((v9712 == 1) ? 0x1 : 0x0)))
  t314 = concat(extract<63:8>(v9629), ((v9725 == 1) ? 0x1 : 0x0))
  t315 = concat(extract<63:8>(v9629), (((v9725 == 1) ? 0x1 : 0x0) | (((v9603 == 1) ? 0x1 : 0x0) & ((v9712 == 1) ? 0x1 : 0x0))))
  t316 = zext<?>(v9740)
  t317 = zext<?>(v9749)
  t318 = concat(extract<63:8>(v9750), ((v9763 == 1) ? 0x1 : 0x0))
  t319 = concat(0x0, ((((~(v9620) & ~(v9624)) == 1) ? 0x1 : 0x0) & ((v9763 == 1) ? 0x1 : 0x0)))
  t320 = concat(extract<63:8>(v9750), (((~(v9776) & ~(v9780)) == 1) ? 0x1 : 0x0))
  t321 = concat(extract<63:8>(v9750), ((((~(v9776) & ~(v9780)) == 1) ? 0x1 : 0x0) | ((((~(v9620) & ~(v9624)) == 1) ? 0x1 : 0x0) & ((v9763 == 1) ? 0x1 : 0x0))))
  t322 = concat(extract<63:8>(v9629), ((((v9725 == 1) ? 0x1 : 0x0) | (((v9603 == 1) ? 0x1 : 0x0) & ((v9712 == 1) ? 0x1 : 0x0))) + extract<7:0>(v9700)))
  t323 = concat(extract<63:8>(v9629), (((((v9725 == 1) ? 0x1 : 0x0) | (((v9603 == 1) ? 0x1 : 0x0) & ((v9712 == 1) ? 0x1 : 0x0))) + extract<7:0>(v9700)) - (((((~(v9776) & ~(v9780)) == 1) ? 0x1 : 0x0) | ((((~(v9620) & ~(v9624)) == 1) ? 0x1 : 0x0) & ((v9763 == 1) ? 0x1 : 0x0))) + zext<?>(v9799))))
  t324 = concat(extract<63:8>(v9629), ((((((v9725 == 1) ? 0x1 : 0x0) | (((v9603 == 1) ? 0x1 : 0x0) & ((v9712 == 1) ? 0x1 : 0x0))) + extract<7:0>(v9700)) - (((((~(v9776) & ~(v9780)) == 1) ? 0x1 : 0x0) | ((((~(v9620) & ~(v9624)) == 1) ? 0x1 : 0x0) & ((v9763 == 1) ? 0x1 : 0x0))) + zext<?>(v9799))) + 0x8))
  t325 = zext<?>(v9818)
  t326 = (v9819 << 0x3c)
  t327 = (v9671 & v9828)
  t328 = (v9830 - v9837)
  t329 = (v9839 + v9821)
  t330 = (v9847 * v5364)
  t331 = (v9893 - v9837)
  t332 = (v9912 - v9855)
  t333 = (v9920 * v9928)
  t334 = (v9930 + v9855)
  t335 = (v9942 * v9837)
  t336 = (v9934 + v9837)
  t337 = (v9944 - v9934)
  t338 = -(v9994)
  t339 = (v10064 | v5219)
  t340 = (v10066 | v9928)
  t341 = (v10073 | v5346)
  t342 = (v10056 * v10103)
  t343 = (v10110 + v5767)
  t344 = (v10213 - v9496)
  t345 = (v10500 * v10502)
  t346 = (v10502 - v10493)
  t347 = (v10516 * v10080)
  t348 = (v10504 - v10493)
  t349 = (v10518 + v10493)
  t350 = (v10522 - v10518)
  t351 = (v10508 - v10518)
  t352 = (v10619 * v10080)
  t353 = (v10627 + v10604)
  t354 = -(v10631)
  t355 = (v10655 - v10631)
  t356 = (v10680 - v10670)
  t357 = (v10712 + v10704)
  t358 = (v10751 - v10755)
  t359 = (v10765 + v10757)
  t360 = (v10781 - v10755)
  t361 = (v10836 - v10749)
  t362 = (v10838 - v5560)
  t363 = (v10854 + v10846)
  t364 = (v10856 * v10103)
  t365 = (v10864 + v5590)
  t366 = (v11026 - v10749)
  t367 = (v11028 - v9863)
  t368 = (v11046 + v11044)
  t369 = (v11056 | v7487)
  t370 = (v11058 | v7447)
  t371 = concat(0x498f188e9dfb5a, ((v11109 == 0) ? 0x1 : 0x0))
  t372 = concat(0x498f188e9dfb5a, (((v11109 == 0) ? 0x1 : 0x0) & 0x26))
  t373 = zext<?>(v11128)
  t374 = (v11140 * v11048)
  t375 = (v11147 + v9893)
  t376 = (v11172 - v11170)
  t377 = (v11174 + v11161)
  t378 = (v11190 + v11182)
  t379 = (v11204 * v11170)
  t380 = zext<?>(v11271)
  t381 = zext<?>(v11291)
  t382 = zext<?>(v11320)
  t383 = zext<?>(v11328)
  t384 = zext<?>(v11355)
  t385 = zext<?>(v11363)
  t386 = zext<?>(v11371)
  t387 = (v11376 * v11372)
  t388 = (v11393 * v11372)
  t389 = (v11410 + v11395)
  t390 = (v11412 * v5364)
  t391 = (v11395 - v11431)
  t392 = zext<?>(v11456)
  t393 = zext<?>(v11461)
  t394 = zext<?>(v11469)
  t395 = zext<?>(v11472)
  t396 = zext<?>(v11480)
  t397 = zext<?>(v11489)
  t398 = zext<?>(v11492)
  t399 = zext<?>(v11500)
  t400 = zext<?>(v11509)
  t401 = zext<?>(v11512)
  t402 = zext<?>(v11521)
  t403 = (v11529 >> 0x1b)
  t404 = zext<?>(v11538)
  t405 = zext<?>(v11541)
  t406 = (v11549 >> 0x1a)
  t407 = zext<?>(v11558)
  t408 = concat(0x0, (((~(v11575) & ~(v11579)) == 1) ? 0x1 : 0x0))
  t409 = zext<?>(v11608)
  t410 = zext<?>(v11619)
  t411 = zext<?>(v11628)
  t412 = (v11629 << 0x1b)
  t413 = (v11522 | v11639)
  t414 = zext<?>(v11655)
  t415 = zext<?>(v11663)
  t416 = (v11671 >> 0x36)
  t417 = (v11454 >> 0x35)
  t418 = zext<?>(v11687)
  t419 = zext<?>(v11695)
  t420 = zext<?>(v11704)
  t421 = concat(0x0, ((v11725 == 1) ? 0x1 : 0x0))
  t422 = zext<?>(v11729)
  t423 = concat(0x0, (((~(v11746) & ~(v11750)) == 1) ? 0x1 : 0x0))
  t424 = zext<?>(v11754)
  t425 = zext<?>(v11762)
  t426 = concat(extract<63:16>(v11673), (extract<15:0>(v11673) + zext<?>(v11772)))
  t427 = zext<?>(v11966)
  t428 = (v11646 & v11975)
  t429 = zext<?>(v11984)
  t430 = (v11985 << 0x36)
  t431 = (v11977 + v11993)
  t432 = (v12000 + v11435)
  t433 = (v12008 * v8870)
  t434 = (v11431 + v12016)
  t435 = (v12022 - v12020)
  t436 = (v12032 - v12020)
  t437 = (v12034 + v11395)
  t438 = (v11431 + v11378)
  t439 = (v12068 + v12016)
  t440 = (v12111 + v7741)
  t441 = (v12113 * v12121)
  t442 = (v12127 - v12123)
  t443 = (v12137 + v12129)
  t444 = (v12161 - v12153)
  t445 = (v12177 - v12153)
  t446 = (v12197 + v12195)
  t447 = (v12153 + v2954)
  t448 = (v12223 + v12215)
  t449 = (v12258 * v12260)
  t450 = (v12266 * v12260)
  t451 = (v12272 + v12268)
  t452 = (v12268 - v12282)
  t453 = (v12294 + v12286)
  t454 = (v12296 * v12121)
  t455 = (v12286 - v12304)
  t456 = (v12316 + v12308)
  t457 = (v12338 + v12330)
  t458 = (v12360 + v12352)
  t459 = (v12382 + v12374)
  t460 = (v12262 + v3054)
  t461 = (v12396 + v12282)
  t462 = (v12404 + v12304)
  t463 = (v12452 + v12444)
  t464 = (v12454 + v11780)
  t465 = (v12638 * v12636)
  t466 = (v12644 >> 0x20)
  t467 = (v12653 >> 0x3c)
  t468 = (v12646 >> (zext<64>(extract<7:0>(v12655)) & 0x3f))
  t469 = (v12662 ^ v12640)
  t470 = (v12669 * v12636)
  t471 = (v12676 ^ v12552)
  t472 = (v12700 * v12680)
  t473 = (v12706 ^ v12552)
  t474 = (v12708 ^ v12702)
  t475 = (v12680 * v12634)
  t476 = (v12726 - v12722)
  t477 = extract<63:56>(v2048)
  t478 = extract<55:48>(v2048)
  t479 = extract<47:40>(v2048)
  t480 = extract<39:32>(v2048)
  t481 = extract<31:24>(v2048)
  t482 = extract<23:16>(v2048)
  t483 = extract<15:8>(v2048)
  t484 = extract<63:56>(v2050)
  t485 = extract<55:48>(v2050)
  t486 = extract<47:40>(v2050)
  t487 = extract<39:32>(v2050)
  t488 = extract<31:24>(v2050)
  t489 = extract<23:16>(v2050)
  t490 = extract<15:8>(v2050)
  t491 = extract<63:56>(v2054)
  t492 = extract<55:48>(v2054)
  t493 = extract<47:40>(v2054)
  t494 = extract<39:32>(v2054)
  t495 = extract<31:24>(v2054)
  t496 = extract<23:16>(v2054)
  t497 = extract<15:8>(v2054)
  t498 = extract<63:56>(v2058)
  t499 = extract<55:48>(v2058)
  t500 = extract<47:40>(v2058)
  t501 = extract<39:32>(v2058)
  t502 = extract<31:24>(v2058)
  t503 = extract<23:16>(v2058)
  t504 = extract<15:8>(v2058)
  t505 = extract<63:56>(v2056)
  t506 = extract<55:48>(v2056)
  t507 = extract<47:40>(v2056)
  t508 = extract<39:32>(v2056)
  t509 = extract<31:24>(v2056)
  t510 = extract<23:16>(v2056)
  t511 = extract<15:8>(v2056)
  t512 = extract<63:56>(v2051)
  t513 = extract<55:48>(v2051)
  t514 = extract<47:40>(v2051)
  t515 = extract<39:32>(v2051)
  t516 = extract<31:24>(v2051)
  t517 = extract<23:16>(v2051)
  t518 = extract<15:8>(v2051)
  t519 = extract<63:56>(v2053)
  t520 = extract<55:48>(v2053)
  t521 = extract<47:40>(v2053)
  t522 = extract<39:32>(v2053)
  t523 = extract<31:24>(v2053)
  t524 = extract<23:16>(v2053)
  t525 = extract<15:8>(v2053)
  t526 = extract<63:56>(v2055)
  t527 = extract<55:48>(v2055)
  t528 = extract<47:40>(v2055)
  t529 = extract<39:32>(v2055)
  t530 = extract<31:24>(v2055)
  t531 = extract<23:16>(v2055)
  t532 = extract<15:8>(v2055)
  t533 = extract<63:56>(v2057)
  t534 = extract<55:48>(v2057)
  t535 = extract<47:40>(v2057)
  t536 = extract<39:32>(v2057)
  t537 = extract<31:24>(v2057)
  t538 = extract<23:16>(v2057)
  t539 = extract<15:8>(v2057)
  t540 = extract<63:56>(v2403)
  t541 = extract<55:48>(v2403)
  t542 = extract<47:40>(v2403)
  t543 = extract<39:32>(v2403)
  t544 = extract<31:24>(v2403)
  t545 = extract<23:16>(v2403)
  t546 = extract<15:8>(v2403)
  t547 = extract<63:56>(v2059)
  t548 = extract<55:48>(v2059)
  t549 = extract<47:40>(v2059)
  t550 = extract<39:32>(v2059)
  t551 = extract<31:24>(v2059)
  t552 = extract<23:16>(v2059)
  t553 = extract<15:8>(v2059)
  t554 = extract<63:56>(v2049)
  t555 = extract<55:48>(v2049)
  t556 = extract<47:40>(v2049)
  t557 = extract<39:32>(v2049)
  t558 = extract<31:24>(v2049)
  t559 = extract<23:16>(v2049)
  t560 = extract<15:8>(v2049)
  t561 = extract<63:56>(v2987)
  t562 = extract<55:48>(v2987)
  t563 = extract<47:40>(v2987)
  t564 = extract<39:32>(v2987)
  t565 = extract<31:24>(v2987)
  t566 = extract<23:16>(v2987)
  t567 = extract<15:8>(v2987)
  t568 = extract<63:56>(v3002)
  t569 = extract<55:48>(v3002)
  t570 = extract<47:40>(v3002)
  t571 = extract<39:32>(v3002)
  t572 = extract<31:24>(v3002)
  t573 = extract<23:16>(v3002)
  t574 = extract<15:8>(v3002)
  t575 = extract<63:56>(v3028)
  t576 = extract<55:48>(v3028)
  t577 = extract<47:40>(v3028)
  t578 = extract<39:32>(v3028)
  t579 = extract<31:24>(v3028)
  t580 = extract<23:16>(v3028)
  t581 = extract<15:8>(v3028)
  t582 = extract<63:56>(v3041)
  t583 = extract<55:48>(v3041)
  t584 = extract<47:40>(v3041)
  t585 = extract<39:32>(v3041)
  t586 = extract<31:24>(v3041)
  t587 = extract<23:16>(v3041)
  t588 = extract<15:8>(v3041)
  t589 = extract<63:56>(v3067)
  t590 = extract<55:48>(v3067)
  t591 = extract<47:40>(v3067)
  t592 = extract<39:32>(v3067)
  t593 = extract<31:24>(v3067)
  t594 = extract<23:16>(v3067)
  t595 = extract<15:8>(v3067)
  t596 = extract<63:56>(v3093)
  t597 = extract<55:48>(v3093)
  t598 = extract<47:40>(v3093)
  t599 = extract<39:32>(v3093)
  t600 = extract<31:24>(v3093)
  t601 = extract<23:16>(v3093)
  t602 = extract<15:8>(v3093)
  t603 = extract<63:56>(v3106)
  t604 = extract<55:48>(v3106)
  t605 = extract<47:40>(v3106)
  t606 = extract<39:32>(v3106)
  t607 = extract<31:24>(v3106)
  t608 = extract<23:16>(v3106)
  t609 = extract<15:8>(v3106)
  t610 = extract<63:56>(v3132)
  t611 = extract<55:48>(v3132)
  t612 = extract<47:40>(v3132)
  t613 = extract<39:32>(v3132)
  t614 = extract<31:24>(v3132)
  t615 = extract<23:16>(v3132)
  t616 = extract<15:8>(v3132)
  t617 = extract<63:56>(v3158)
  t618 = extract<55:48>(v3158)
  t619 = extract<47:40>(v3158)
  t620 = extract<39:32>(v3158)
  t621 = extract<31:24>(v3158)
  t622 = extract<23:16>(v3158)
  t623 = extract<15:8>(v3158)
  t624 = extract<63:56>(v3171)
  t625 = extract<55:48>(v3171)
  t626 = extract<47:40>(v3171)
  t627 = extract<39:32>(v3171)
  t628 = extract<31:24>(v3171)
  t629 = extract<23:16>(v3171)
  t630 = extract<15:8>(v3171)
  t631 = extract<63:56>(v3184)
  t632 = extract<55:48>(v3184)
  t633 = extract<47:40>(v3184)
  t634 = extract<39:32>(v3184)
  t635 = extract<31:24>(v3184)
  t636 = extract<23:16>(v3184)
  t637 = extract<15:8>(v3184)
  t638 = extract<31:0>(v3203)
  t639 = (v3218 & 0x3ffffffc)
  t640 = extract<31:24>(v3221)
  t641 = extract<23:16>(v3221)
  t642 = extract<15:8>(v3221)
  t643 = (v3238 & 0x3fffffff)
  t644 = extract<31:0>(v3262)
  t645 = (v3269 & 0x3fffffff)
  t646 = extract<31:24>(v3272)
  t647 = extract<23:16>(v3272)
  t648 = extract<15:8>(v3272)
  t649 = (v3221 - v3243)
  t650 = extract<31:0>(v3304)
  t651 = extract<31:0>((v3307 + v3262))
  t652 = (v3315 & 0x3fffffff)
  t653 = extract<63:56>(v3351)
  t654 = extract<55:48>(v3351)
  t655 = extract<47:40>(v3351)
  t656 = extract<39:32>(v3351)
  t657 = extract<31:24>(v3351)
  t658 = extract<23:16>(v3351)
  t659 = extract<15:8>(v3351)
  t660 = (v3272 - v3334)
  t661 = (v3306 & 0x3fffffff)
  t662 = ((((((~(v3298) & ~(v3302)) == 1) ? 0x1 : 0x0) & ((v3392 == 1) ? 0x1 : 0x0)) | (((~(v3379) & ~(v3383)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v3351))
  t663 = zext<?>(v3418)
  t664 = extract<63:56>(v3581)
  t665 = extract<55:48>(v3581)
  t666 = extract<47:40>(v3581)
  t667 = extract<39:32>(v3581)
  t668 = extract<31:24>(v3581)
  t669 = extract<23:16>(v3581)
  t670 = extract<15:8>(v3581)
  t671 = extract<63:56>(v3627)
  t672 = extract<55:48>(v3627)
  t673 = extract<47:40>(v3627)
  t674 = extract<39:32>(v3627)
  t675 = extract<31:24>(v3627)
  t676 = extract<23:16>(v3627)
  t677 = extract<15:8>(v3627)
  t678 = extract<63:56>(v3671)
  t679 = extract<55:48>(v3671)
  t680 = extract<47:40>(v3671)
  t681 = extract<39:32>(v3671)
  t682 = extract<31:24>(v3671)
  t683 = extract<23:16>(v3671)
  t684 = extract<15:8>(v3671)
  t685 = extract<63:56>(v3770)
  t686 = extract<55:48>(v3770)
  t687 = extract<47:40>(v3770)
  t688 = extract<39:32>(v3770)
  t689 = extract<31:24>(v3770)
  t690 = extract<23:16>(v3770)
  t691 = extract<15:8>(v3770)
  t692 = extract<63:56>(v3814)
  t693 = extract<55:48>(v3814)
  t694 = extract<47:40>(v3814)
  t695 = extract<39:32>(v3814)
  t696 = extract<31:24>(v3814)
  t697 = extract<23:16>(v3814)
  t698 = extract<15:8>(v3814)
  t699 = extract<63:56>(v3858)
  t700 = extract<55:48>(v3858)
  t701 = extract<47:40>(v3858)
  t702 = extract<39:32>(v3858)
  t703 = extract<31:24>(v3858)
  t704 = extract<23:16>(v3858)
  t705 = extract<15:8>(v3858)
  t706 = extract<63:56>(v3902)
  t707 = extract<55:48>(v3902)
  t708 = extract<47:40>(v3902)
  t709 = extract<39:32>(v3902)
  t710 = extract<31:24>(v3902)
  t711 = extract<23:16>(v3902)
  t712 = extract<15:8>(v3902)
  t713 = (v4114 & 0x3fffffff)
  t714 = (v3221 - v4119)
  t715 = extract<31:0>(v4151)
  t716 = (extract<31:0>(v3262) + v4166)
  t717 = (v4175 & 0x3fffffff)
  t718 = (v3272 - v4215)
  t719 = (v4166 & 0x3fffffff)
  t720 = ((((((~(v4145) & ~(v4149)) == 1) ? 0x1 : 0x0) & ((v4238 == 1) ? 0x1 : 0x0)) | (((~(v4225) & ~(v4229)) == 1) ? 0x1 : 0x0)) + v3366)
  t721 = zext<?>(v4264)
  t722 = extract<63:56>(v4301)
  t723 = extract<55:48>(v4301)
  t724 = extract<47:40>(v4301)
  t725 = extract<39:32>(v4301)
  t726 = extract<31:24>(v4301)
  t727 = extract<23:16>(v4301)
  t728 = extract<15:8>(v4301)
  t729 = (extract<31:0>(v3184) * 0x67ec80a9)
  t730 = (v4363 & 0x3fff)
  t731 = extract<63:56>(v4364)
  t732 = extract<55:48>(v4364)
  t733 = extract<47:40>(v4364)
  t734 = extract<39:32>(v4364)
  t735 = extract<31:24>(v4363)
  t736 = extract<23:16>(v4363)
  t737 = extract<15:8>(v4363)
  t738 = (v4363 >> 0xe)
  t739 = (v4464 & 0x3fff)
  t740 = (0x3fff & v4464)
  t741 = (v4464 << 0xe)
  t742 = (v4567 | v4434)
  t743 = (v4363 >> 0x1c)
  t744 = extract<7:0>(v4592)
  t745 = zext<?>(v4729)
  t746 = (v4730 << 0x1c)
  t747 = (v4575 & 0xfffffff)
  t748 = (v4741 | v4733)
  t749 = (0xcc1b5f57 - v4749)
  t750 = (v4766 + 0x25a51fb3)
  t751 = extract<63:56>(v4960)
  t752 = extract<55:48>(v4960)
  t753 = extract<47:40>(v4960)
  t754 = extract<39:32>(v4960)
  t755 = extract<31:24>(v4960)
  t756 = extract<23:16>(v4960)
  t757 = extract<15:8>(v4960)
  t758 = extract<31:24>(v4749)
  t759 = extract<23:16>(v4749)
  t760 = extract<15:8>(v4749)
  t761 = extract<63:56>(v5053)
  t762 = extract<55:48>(v5053)
  t763 = extract<47:40>(v5053)
  t764 = extract<39:32>(v5053)
  t765 = extract<31:24>(v5053)
  t766 = extract<23:16>(v5053)
  t767 = extract<15:8>(v5053)
  t768 = (v5297 - v5304)
  t769 = (extract<31:0>(v5361) & extract<31:0>(v5246))
  t770 = extract<63:56>(v5364)
  t771 = extract<55:48>(v5364)
  t772 = extract<47:40>(v5364)
  t773 = extract<39:32>(v5364)
  t774 = extract<31:24>(v5363)
  t775 = extract<23:16>(v5363)
  t776 = extract<15:8>(v5363)
  t777 = extract<63:56>(v7003)
  t778 = extract<55:48>(v7003)
  t779 = extract<47:40>(v7003)
  t780 = extract<39:32>(v7003)
  t781 = extract<31:24>(v7003)
  t782 = extract<23:16>(v7003)
  t783 = extract<15:8>(v7003)
  t784 = extract<63:56>(v7447)
  t785 = extract<55:48>(v7447)
  t786 = extract<47:40>(v7447)
  t787 = extract<39:32>(v7447)
  t788 = extract<31:24>(v7447)
  t789 = extract<23:16>(v7447)
  t790 = extract<15:8>(v7447)
  t791 = extract<63:56>(v7487)
  t792 = extract<55:48>(v7487)
  t793 = extract<47:40>(v7487)
  t794 = extract<39:32>(v7487)
  t795 = extract<31:24>(v7487)
  t796 = extract<23:16>(v7487)
  t797 = extract<15:8>(v7487)
  t798 = extract<63:56>(v7647)
  t799 = extract<55:48>(v7647)
  t800 = extract<47:40>(v7647)
  t801 = extract<39:32>(v7647)
  t802 = extract<31:24>(v7647)
  t803 = extract<23:16>(v7647)
  t804 = extract<15:8>(v7647)
  t805 = (0x1 & ((v7567 == 1) ? 0x1 : 0x0))
  t806 = zext<?>(v7667)
  t807 = (extract<31:0>(v7665) & v7668)
  t808 = extract<63:56>(v7712)
  t809 = extract<55:48>(v7712)
  t810 = extract<47:40>(v7712)
  t811 = extract<39:32>(v7712)
  t812 = extract<31:24>(v7711)
  t813 = extract<23:16>(v7711)
  t814 = extract<15:8>(v7711)
  t815 = extract<63:56>(v7741)
  t816 = extract<55:48>(v7741)
  t817 = extract<47:40>(v7741)
  t818 = extract<39:32>(v7741)
  t819 = extract<31:24>(v7741)
  t820 = extract<23:16>(v7741)
  t821 = extract<15:8>(v7741)
  t822 = extract<63:56>(v8683)
  t823 = extract<55:48>(v8683)
  t824 = extract<47:40>(v8683)
  t825 = extract<39:32>(v8683)
  t826 = extract<31:24>(v8683)
  t827 = extract<23:16>(v8683)
  t828 = extract<15:8>(v8683)
  t829 = extract<63:56>(v8749)
  t830 = extract<55:48>(v8749)
  t831 = extract<47:40>(v8749)
  t832 = extract<39:32>(v8749)
  t833 = extract<31:24>(v8749)
  t834 = extract<23:16>(v8749)
  t835 = extract<15:8>(v8749)
  t836 = extract<63:56>(v8870)
  t837 = extract<55:48>(v8870)
  t838 = extract<47:40>(v8870)
  t839 = extract<39:32>(v8870)
  t840 = extract<31:24>(v8870)
  t841 = extract<23:16>(v8870)
  t842 = extract<15:8>(v8870)
  t843 = extract<63:56>(v9477)
  t844 = extract<55:48>(v9477)
  t845 = extract<47:40>(v9477)
  t846 = extract<39:32>(v9477)
  t847 = extract<31:24>(v9477)
  t848 = extract<23:16>(v9477)
  t849 = extract<15:8>(v9477)
  t850 = extract<31:0>(v9496)
  t851 = (v9498 & 0x1cd5876b)
  t852 = (v9501 + v9501)
  t853 = extract<31:0>((v9496 + v9518))
  t854 = (v9520 & 0x3fffffff)
  t855 = -(v9509)
  t856 = (v9533 + extract<31:0>(v9496))
  t857 = (v9542 + 0x3cd5876b)
  t858 = (v9551 & 0x3fffffff)
  t859 = (extract<31:0>(v9579) & 0x32a91127)
  t860 = (v9525 - 0x3cd5876b)
  t861 = (v9560 - v9525)
  t862 = (extract<31:0>(v9570) + extract<31:0>(v9609))
  t863 = extract<31:0>((v9629 + v9637))
  t864 = (v9639 - v9586)
  t865 = (v9644 - extract<31:0>(v9626))
  t866 = (v9639 & 0x3fffffff)
  t867 = (v9653 & 0x3fffffff)
  t868 = (v9628 & 0x3fffffff)
  t869 = (v9680 - 0x39548893)
  t870 = (v9586 + extract<31:0>(v9626))
  t871 = -(v9740)
  t872 = (v9749 & 0x3fffffff)
  t873 = (v9688 - v9680)
  t874 = ((((((v9725 == 1) ? 0x1 : 0x0) | (((v9603 == 1) ? 0x1 : 0x0) & ((v9712 == 1) ? 0x1 : 0x0))) + extract<7:0>(v9700)) - (((((~(v9776) & ~(v9780)) == 1) ? 0x1 : 0x0) | ((((~(v9620) & ~(v9624)) == 1) ? 0x1 : 0x0) & ((v9763 == 1) ? 0x1 : 0x0))) + zext<?>(v9799))) + 0x8)
  t875 = zext<?>(v9817)
  t876 = extract<63:56>(v10025)
  t877 = extract<55:48>(v10025)
  t878 = extract<47:40>(v10025)
  t879 = extract<39:32>(v10025)
  t880 = extract<31:24>(v10025)
  t881 = extract<23:16>(v10025)
  t882 = extract<15:8>(v10025)
  t883 = extract<63:56>(v10114)
  t884 = extract<55:48>(v10114)
  t885 = extract<47:40>(v10114)
  t886 = extract<39:32>(v10114)
  t887 = extract<31:24>(v10114)
  t888 = extract<23:16>(v10114)
  t889 = extract<15:8>(v10114)
  t890 = extract<63:56>(v10229)
  t891 = extract<55:48>(v10229)
  t892 = extract<47:40>(v10229)
  t893 = extract<39:32>(v10229)
  t894 = extract<31:24>(v10229)
  t895 = extract<23:16>(v10229)
  t896 = extract<15:8>(v10229)
  t897 = extract<63:56>(v10574)
  t898 = extract<55:48>(v10574)
  t899 = extract<47:40>(v10574)
  t900 = extract<39:32>(v10574)
  t901 = extract<31:24>(v10574)
  t902 = extract<23:16>(v10574)
  t903 = extract<15:8>(v10574)
  t904 = extract<63:56>(v10728)
  t905 = extract<55:48>(v10728)
  t906 = extract<47:40>(v10728)
  t907 = extract<39:32>(v10728)
  t908 = extract<31:24>(v10728)
  t909 = extract<23:16>(v10728)
  t910 = extract<15:8>(v10728)
  t911 = extract<63:56>(v10817)
  t912 = extract<55:48>(v10817)
  t913 = extract<47:40>(v10817)
  t914 = extract<39:32>(v10817)
  t915 = extract<31:24>(v10817)
  t916 = extract<23:16>(v10817)
  t917 = extract<15:8>(v10817)
  t918 = extract<63:56>(v10868)
  t919 = extract<55:48>(v10868)
  t920 = extract<47:40>(v10868)
  t921 = extract<39:32>(v10868)
  t922 = extract<31:24>(v10868)
  t923 = extract<23:16>(v10868)
  t924 = extract<15:8>(v10868)
  t925 = (((v11109 == 0) ? 0x1 : 0x0) & 0x26)
  t926 = zext<?>(v11127)
  t927 = (v4363 << 0x9)
  t928 = (v11271 ^ v4363)
  t929 = (v11291 >> 0xd)
  t930 = (v11320 ^ v11291)
  t931 = (v11328 << 0x9)
  t932 = (v11355 ^ v11328)
  t933 = extract<63:56>(v11378)
  t934 = extract<55:48>(v11378)
  t935 = extract<47:40>(v11378)
  t936 = extract<39:32>(v11378)
  t937 = extract<31:24>(v11378)
  t938 = extract<23:16>(v11378)
  t939 = extract<15:8>(v11378)
  t940 = extract<63:56>(v11395)
  t941 = extract<55:48>(v11395)
  t942 = extract<47:40>(v11395)
  t943 = extract<39:32>(v11395)
  t944 = extract<31:24>(v11395)
  t945 = extract<23:16>(v11395)
  t946 = extract<15:8>(v11395)
  t947 = extract<63:56>(v11412)
  t948 = extract<55:48>(v11412)
  t949 = extract<47:40>(v11412)
  t950 = extract<39:32>(v11412)
  t951 = extract<31:24>(v11412)
  t952 = extract<23:16>(v11412)
  t953 = extract<15:8>(v11412)
  t954 = extract<63:56>(v11435)
  t955 = extract<55:48>(v11435)
  t956 = extract<47:40>(v11435)
  t957 = extract<39:32>(v11435)
  t958 = extract<31:24>(v11435)
  t959 = extract<23:16>(v11435)
  t960 = extract<15:8>(v11435)
  t961 = extract<31:0>(v11454)
  t962 = (v11456 & 0x7ffffff)
  t963 = (v11469 & 0x302491d)
  t964 = (v11472 + v11472)
  t965 = extract<31:0>((0x702491d + v11454))
  t966 = (v11489 & 0x7ffffff)
  t967 = -(v11480)
  t968 = extract<31:0>((v11454 + v11501))
  t969 = (v11509 + 0x702491d)
  t970 = (v11512 & 0x7ffffff)
  t971 = extract<31:0>(v11531)
  t972 = (v11538 & 0x7ffffff)
  t973 = (extract<31:0>(v11551) & 0x30cd1f5)
  t974 = (v11521 - v11492)
  t975 = (v11492 - v11461)
  t976 = ((extract<31:0>(v11531) + 0x18668fa) + zext<?>(v11602))
  t977 = (v11608 - v11558)
  t978 = (v11619 - extract<31:0>(v11581))
  t979 = (v11628 & 0x7ffffff)
  t980 = (v11608 & 0x7ffffff)
  t981 = (extract<31:0>(v11680) & 0x350)
  t982 = (v11558 + extract<31:0>(v11581))
  t983 = -(v11695)
  t984 = (v11704 & 0x7ffffff)
  t985 = (extract<31:0>(v11727) & extract<31:0>(v11581))
  t986 = (v11655 - v11663)
  t987 = (extract<31:0>(v11752) | v11729)
  t988 = (v11754 | v11687)
  t989 = (v11663 - v11541)
  t990 = extract<63:56>(v11780)
  t991 = extract<55:48>(v11780)
  t992 = extract<47:40>(v11780)
  t993 = extract<39:32>(v11780)
  t994 = extract<31:24>(v11780)
  t995 = extract<23:16>(v11780)
  t996 = extract<15:8>(v11780)
  t997 = extract<63:56>(v11793)
  t998 = extract<55:48>(v11793)
  t999 = extract<47:40>(v11793)
  t1000 = extract<39:32>(v11793)
  t1001 = extract<31:24>(v11793)
  t1002 = extract<23:16>(v11793)
  t1003 = extract<15:8>(v11793)
  t1004 = extract<63:56>(v11806)
  t1005 = extract<55:48>(v11806)
  t1006 = extract<47:40>(v11806)
  t1007 = extract<39:32>(v11806)
  t1008 = extract<31:24>(v11806)
  t1009 = extract<23:16>(v11806)
  t1010 = extract<15:8>(v11806)
  t1011 = extract<63:56>(v11819)
  t1012 = extract<55:48>(v11819)
  t1013 = extract<47:40>(v11819)
  t1014 = extract<39:32>(v11819)
  t1015 = extract<31:24>(v11819)
  t1016 = extract<23:16>(v11819)
  t1017 = extract<15:8>(v11819)
  t1018 = extract<63:56>(v11832)
  t1019 = extract<55:48>(v11832)
  t1020 = extract<47:40>(v11832)
  t1021 = extract<39:32>(v11832)
  t1022 = extract<31:24>(v11832)
  t1023 = extract<23:16>(v11832)
  t1024 = extract<15:8>(v11832)
  t1025 = extract<63:56>(v11858)
  t1026 = extract<55:48>(v11858)
  t1027 = extract<47:40>(v11858)
  t1028 = extract<39:32>(v11858)
  t1029 = extract<31:24>(v11858)
  t1030 = extract<23:16>(v11858)
  t1031 = extract<15:8>(v11858)
  t1032 = extract<63:56>(v11871)
  t1033 = extract<55:48>(v11871)
  t1034 = extract<47:40>(v11871)
  t1035 = extract<39:32>(v11871)
  t1036 = extract<31:24>(v11871)
  t1037 = extract<23:16>(v11871)
  t1038 = extract<15:8>(v11871)
  t1039 = extract<63:56>(v11884)
  t1040 = extract<55:48>(v11884)
  t1041 = extract<47:40>(v11884)
  t1042 = extract<39:32>(v11884)
  t1043 = extract<31:24>(v11884)
  t1044 = extract<23:16>(v11884)
  t1045 = extract<15:8>(v11884)
  t1046 = extract<63:56>(v11897)
  t1047 = extract<55:48>(v11897)
  t1048 = extract<47:40>(v11897)
  t1049 = extract<39:32>(v11897)
  t1050 = extract<31:24>(v11897)
  t1051 = extract<23:16>(v11897)
  t1052 = extract<15:8>(v11897)
  t1053 = extract<63:56>(v11151)
  t1054 = extract<55:48>(v11151)
  t1055 = extract<47:40>(v11151)
  t1056 = extract<39:32>(v11151)
  t1057 = extract<31:24>(v11151)
  t1058 = extract<23:16>(v11151)
  t1059 = extract<15:8>(v11151)
  t1060 = extract<63:56>(v11283)
  t1061 = extract<55:48>(v11283)
  t1062 = extract<47:40>(v11283)
  t1063 = extract<39:32>(v11283)
  t1064 = extract<31:24>(v11283)
  t1065 = extract<23:16>(v11283)
  t1066 = extract<15:8>(v11283)
  t1067 = (extract<31:0>(v11947) - v11762)
  t1068 = (v11966 + 0x1a8)
  t1069 = extract<63:56>(v12092)
  t1070 = extract<55:48>(v12092)
  t1071 = extract<47:40>(v12092)
  t1072 = extract<39:32>(v12092)
  t1073 = extract<31:24>(v12092)
  t1074 = extract<23:16>(v12092)
  t1075 = extract<15:8>(v12092)
  t1076 = extract<63:56>(v12239)
  t1077 = extract<55:48>(v12239)
  t1078 = extract<47:40>(v12239)
  t1079 = extract<39:32>(v12239)
  t1080 = extract<31:24>(v12239)
  t1081 = extract<23:16>(v12239)
  t1082 = extract<15:8>(v12239)
  t1083 = extract<63:56>(v12508)
  t1084 = extract<55:48>(v12508)
  t1085 = extract<47:40>(v12508)
  t1086 = extract<39:32>(v12508)
  t1087 = extract<31:24>(v12508)
  t1088 = extract<23:16>(v12508)
  t1089 = extract<15:8>(v12508)
  t1090 = extract<63:56>(v12516)
  t1091 = extract<55:48>(v12516)
  t1092 = extract<47:40>(v12516)
  t1093 = extract<39:32>(v12516)
  t1094 = extract<31:24>(v12516)
  t1095 = extract<23:16>(v12516)
  t1096 = extract<15:8>(v12516)
  t1097 = extract<63:56>(v12548)
  t1098 = extract<55:48>(v12548)
  t1099 = extract<47:40>(v12548)
  t1100 = extract<39:32>(v12548)
  t1101 = extract<31:24>(v12548)
  t1102 = extract<23:16>(v12548)
  t1103 = extract<15:8>(v12548)
  t1104 = extract<63:56>(v12546)
  t1105 = extract<55:48>(v12546)
  t1106 = extract<47:40>(v12546)
  t1107 = extract<39:32>(v12546)
  t1108 = extract<31:24>(v12546)
  t1109 = extract<23:16>(v12546)
  t1110 = extract<15:8>(v12546)
  t1111 = extract<63:56>(v12632)
  t1112 = extract<55:48>(v12632)
  t1113 = extract<47:40>(v12632)
  t1114 = extract<39:32>(v12632)
  t1115 = extract<31:24>(v12632)
  t1116 = extract<23:16>(v12632)
  t1117 = extract<15:8>(v12632)
  t1118 = extract<7:0>(v12728)
  t1119 = (0x2 * extract<7:0>(v12728))
  t1120 = (0x3 * extract<7:0>(v12728))
  t1121 = (0x4 * extract<7:0>(v12728))
  t1122 = (0x5 * extract<7:0>(v12728))
  t1123 = (0x6 * extract<7:0>(v12728))
  t1124 = (0x7 * extract<7:0>(v12728))
  t1125 = (0x8 * extract<7:0>(v12728))
  t1126 = (0x9 * extract<7:0>(v12728))
  t1127 = (0xa * extract<7:0>(v12728))
  t1128 = (0xb * extract<7:0>(v12728))
  t1129 = (0xc * extract<7:0>(v12728))
  t1130 = (0xd * extract<7:0>(v12728))
  t1131 = (0xe * extract<7:0>(v12728))
  t1132 = (0xf * extract<7:0>(v12728))
  t1133 = (0x10 * extract<7:0>(v12728))
  t1134 = (0x11 * extract<7:0>(v12728))
  t1135 = (0x12 * extract<7:0>(v12728))
  t1136 = (0x13 * extract<7:0>(v12728))
  t1137 = (0x14 * extract<7:0>(v12728))
  t1138 = (0x15 * extract<7:0>(v12728))
  t1139 = (0x16 * extract<7:0>(v12728))
  t1140 = (0x17 * extract<7:0>(v12728))
  t1141 = (0x18 * extract<7:0>(v12728))
  t1142 = (0x19 * extract<7:0>(v12728))
  t1143 = (0x1a * extract<7:0>(v12728))
  t1144 = (0x1b * extract<7:0>(v12728))
  t1145 = (0x1c * extract<7:0>(v12728))
  t1146 = (0x1d * extract<7:0>(v12728))
  t1147 = (0x1e * extract<7:0>(v12728))
  t1148 = (0x1f * extract<7:0>(v12728))
  t1149 = (0x20 * extract<7:0>(v12728))
  t1150 = (0x21 * extract<7:0>(v12728))
  t1151 = (0x22 * extract<7:0>(v12728))
  t1152 = (0x23 * extract<7:0>(v12728))
  t1153 = (0x24 * extract<7:0>(v12728))
  t1154 = (0x25 * extract<7:0>(v12728))
  t1155 = (0x26 * extract<7:0>(v12728))
  t1156 = (0x27 * extract<7:0>(v12728))
  t1157 = (0x28 * extract<7:0>(v12728))
  t1158 = (0x29 * extract<7:0>(v12728))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14295969d: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14249856e: mov rbp, rsp
    rbp = v2770;

    // 0x142498578: mov rcx, qword ptr [r12 + 0x198]
    rcx = v2731;

    // 0x1424985eb: mov r13, qword ptr [r12 + 0xa8]
    r13 = v2315;

    // 0x14249860a: mov rcx, r9
    rcx = v2926;

    // 0x14249861d: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x142498628: imul rdx, r8
    rdx = v2946;

    // 0x142498632: mov rsi, qword ptr [r12 + 8]
    rsi = v2048;

    // 0x142498644: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2050;

    // 0x14249865c: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2054;

    // 0x142498665: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x142498674: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x142498683: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x142498692: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x14249869e: mov rcx, qword ptr [r12 + 0xf8]
    rcx = v2053;

    // 0x1424986ad: mov rcx, qword ptr [r12 + 0x100]
    rcx = v2055;

    // 0x1424986cb: mov rdx, qword ptr [r12 + 0x120]
    rdx = v2057;

    // 0x1424986e9: mov rdx, qword ptr [r12 + 0x150]
    rdx = v2403;

    // 0x1424986f8: mov rdx, qword ptr [r12 + 0x158]
    rdx = v2059;

    // 0x142498704: mov rdx, qword ptr [r12 + 0x170]
    rdx = v2049;

    // 0x14249872b: imul r14, rsi
    r14 = t1;

    // 0x142498736: mov eax, r14d
    rax = t2;

    // 0x142498739: and eax, 0x3ffffffc
    rax = t3;

    // 0x14249873e: mov r15d, eax
    r15 = t3;

    // 0x142498744: lea eax, [r10 + r14]
    rax = t4;

    // 0x14249874d: and eax, edx
    rax = t5;

    // 0x14249874f: mov rbx, r10
    rbx = v3199;

    // 0x142498756: mov rsi, r14
    rsi = v3203;

    // 0x142498759: shr rsi, 0x1e
    rsi = t6;

    // 0x14249875d: mov ecx, esi
    rcx = t7;

    // 0x14249875f: and ecx, edx
    rcx = t8;

    // 0x14249876f: seta dil
    rdi = t9;

    // 0x142498773: add ebx, edi
    rbx = t10;

    // 0x142498775: lea edx, [rbx + rsi]
    rdx = t11;

    // 0x142498778: mov r15d, edx
    r15 = t11;

    // 0x14249877b: shl rdx, 0x1e
    rdx = t12;

    // 0x14249877f: or rax, rdx
    rax = t13;

    // 0x142498782: and r15d, r12d
    r15 = t14;

    // 0x142498789: mov rdx, r14
    rdx = v3203;

    // 0x14249878c: shr rdx, 0x3c
    rdx = t15;

    // 0x142498794: add r10b, dl
    r10 = t16;

    // 0x14249879a: seta r15b
    r15 = t17;

    // 0x1424987a4: sete bl
    rbx = t18;

    // 0x1424987a7: and dil, bl
    rdi = t19;

    // 0x1424987aa: or dil, r15b
    rdi = t20;

    // 0x1424987ad: add dil, r10b
    rdi = t21;

    // 0x1424987b0: movzx edi, dil
    rdi = t22;

    // 0x1424987b4: shl rdi, 0x3c
    rdi = t23;

    // 0x1424987c2: and rax, rcx
    rax = t24;

    // 0x1424987c5: or rax, rdi
    rax = t25;

    // 0x1424987cf: mov rdi, rcx
    rdi = v3445;

    // 0x1424987d2: sub rdi, rax
    rdi = t26;

    // 0x1424987d9: imul rdi, r8
    rdi = v3449;

    // 0x1424987ee: mov r15, qword ptr [rbp - 0x60]
    r15 = v2792;

    // 0x142498805: imul rdi, r8
    rdi = v3506;

    // 0x142498809: mov r10, r13
    r10 = v2913;

    // 0x14249882d: mov rdx, r13
    rdx = v2913;

    // 0x142498847: mov rax, qword ptr [rbp - 0xb0]
    rax = v3106;

    // 0x142498852: mov rbx, rcx
    rbx = v3445;

    // 0x142498876: mov rax, qword ptr [rbp - 0x10]
    rax = v3028;

    // 0x14249889f: mov rax, qword ptr [rbp - 0x88]
    rax = v3093;

    // 0x1424988cf: mov rax, qword ptr [rbp - 0xa8]
    rax = v3015;

    // 0x1424988fb: mov rax, qword ptr [rbp - 0xe8]
    rax = v3041;

    // 0x142498927: mov rax, qword ptr [rbp - 0x78]
    rax = v3171;

    // 0x142498950: mov rax, qword ptr [rbp - 0x90]
    rax = v3132;

    // 0x14249897c: mov rax, qword ptr [rbp - 0xf8]
    rax = v3158;

    // 0x1424989ac: mov rdx, rbx
    rdx = v3594;

    // 0x1424989d0: mov r9, rcx
    r9 = v3997;

    // 0x1424989fe: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v3054;

    // 0x142498a1b: mov r12, r11
    r12 = v2892;

    // 0x142498a2e: lea r13d, [r8 + r14]
    r13 = t27;

    // 0x142498a37: and r13d, ebx
    r13 = t28;

    // 0x142498a3a: mov rdi, r8
    rdi = v3538;

    // 0x142498a47: seta al
    rax = t29;

    // 0x142498a4a: mov r11, rdx
    r11 = v3965;

    // 0x142498a51: add edi, eax
    rdi = t30;

    // 0x142498a53: add esi, edi
    rsi = t31;

    // 0x142498a55: mov ecx, esi
    rcx = t31;

    // 0x142498a57: shl rsi, 0x1e
    rsi = t32;

    // 0x142498a5b: or r13, rsi
    r13 = t33;

    // 0x142498a62: add r8b, byte ptr [rbp - 0x58]
    r8 = t34;

    // 0x142498a66: and ecx, ebx
    rcx = t35;

    // 0x142498a6b: seta cl
    rcx = t36;

    // 0x142498a74: sete dl
    rdx = t37;

    // 0x142498a77: and al, dl
    rax = t38;

    // 0x142498a79: or al, cl
    rax = t39;

    // 0x142498a7b: add al, r8b
    rax = t40;

    // 0x142498a7e: movzx eax, al
    rax = t41;

    // 0x142498a81: shl rax, 0x3c
    rax = t42;

    // 0x142498a8f: and r13, rcx
    r13 = t43;

    // 0x142498a92: or r13, rax
    r13 = t44;

    // 0x142498a95: mov rax, r11
    rax = v4153;

    // 0x142498a98: sub rax, r13
    rax = t45;

    // 0x142498a9b: imul rax, qword ptr [rbp - 0x20]
    rax = v4293;

    // 0x142498aa0: mov rcx, rax
    rcx = v4301;

    // 0x142498ab7: sub rax, r13
    rax = t46;

    // 0x142498aba: sub rax, rcx
    rax = t47;

    // 0x142498ac7: add rcx, rax
    rcx = t48;

    // 0x142498aca: mov rsi, rcx
    rsi = v4353;

    // 0x142498acd: imul r11d, dword ptr [rbp - 0x100], 0x67ec80a9
    r11 = t49;

    // 0x142498ad8: mov r14, qword ptr [rbp - 0x48]
    r14 = v3472;

    // 0x142498ae2: lea ecx, [r14 + r11]
    rcx = t49;

    // 0x142498ae6: mov ebx, ecx
    rbx = t49;

    // 0x142498ae8: sub ecx, r10d
    rcx = t49;

    // 0x142498aeb: sub ecx, r10d
    rcx = t49;

    // 0x142498aff: mov r12d, r11d
    r12 = t49;

    // 0x142498b02: and r12d, r8d
    r12 = t50;

    // 0x142498b05: and ebx, r8d
    rbx = t51;

    // 0x142498b08: and ecx, r8d
    rcx = t52;

    // 0x142498b11: mov esi, r11d
    rsi = t49;

    // 0x142498b1b: shr esi, 0xe
    rsi = t53;

    // 0x142498b1e: lea edx, [rdi + rsi]
    rdx = t53;

    // 0x142498b21: and esi, r8d
    rsi = t54;

    // 0x142498b3f: add edx, r9d
    rdx = t53;

    // 0x142498b42: mov ebx, edx
    rbx = t53;

    // 0x142498b44: and ebx, r8d
    rbx = t55;

    // 0x142498b47: sub edx, eax
    rdx = t53;

    // 0x142498b49: sub edx, r12d
    rdx = t53;

    // 0x142498b4c: and r8d, edx
    r8 = t56;

    // 0x142498b4f: shl edx, 0xe
    rdx = t57;

    // 0x142498b52: or edx, ecx
    rdx = t58;

    // 0x142498b58: mov ecx, r11d
    rcx = t49;

    // 0x142498b5b: shr ecx, 0x1c
    rcx = t59;

    // 0x142498b65: seta sil
    rsi = t60;

    // 0x142498b80: seta bl
    rbx = t61;

    // 0x142498b99: add cl, r14b
    rcx = t62;

    // 0x142498b9c: add cl, r9b
    rcx = t62;

    // 0x142498b9f: sub cl, r12b
    rcx = t62;

    // 0x142498ba2: movzx eax, cl
    rax = t63;

    // 0x142498ba5: shl eax, 0x1c
    rax = t64;

    // 0x142498ba8: and edx, 0xfffffff
    rdx = t65;

    // 0x142498bae: or edx, eax
    rdx = t66;

    // 0x142498bb8: sub eax, edx
    rax = t67;

    // 0x142498bba: add eax, 0x25a51fb3
    rax = t68;

    // 0x142498bbf: mov rdi, qword ptr [rbp - 0x28]
    rdi = v2892;

    // 0x142498bc6: add eax, edx
    rax = t66;

    // 0x142498bd2: mov rdx, r15
    rdx = v3487;

    // 0x142498bed: mov r15, qword ptr [rbp - 0x18]
    r15 = v3551;

    // 0x142498c05: mov rdi, rdx
    rdi = v4800;

    // 0x142498c23: mov rcx, qword ptr [rbp - 0x10]
    rcx = v3997;

    // 0x142498c27: mov rdx, qword ptr [rbp - 0x50]
    rdx = v4088;

    // 0x142498c36: mov rdx, qword ptr [rbp - 0x40]
    rdx = v2913;

    // 0x142498c68: imul rdx, qword ptr [rbp - 0x68]
    rdx = t69;

    // 0x142498c77: mov rbx, rdx
    rbx = v4960;

    // 0x142498c7a: xor rbx, rdi
    rbx = t70;

    // 0x142498c7d: imul rbx, rdi
    rbx = t71;

    // 0x142498c81: mov rcx, rbx
    rcx = v4975;

    // 0x142498c84: shr rcx, 0x3c
    rcx = t72;

    // 0x142498c88: mov r10, rbx
    r10 = v4975;

    // 0x142498c8b: shr r10, 0x20
    r10 = t73;

    // 0x142498c8f: shr r10, cl
    r10 = t74;

    // 0x142498c92: xor r10, rbx
    r10 = t75;

    // 0x142498c95: mov r11, r10
    r11 = v5004;

    // 0x142498ca2: mov r12, rdx
    r12 = v4960;

    // 0x142498ca5: xor r12, rbx
    r12 = t76;

    // 0x142498ca8: imul r12, rbx
    r12 = t77;

    // 0x142498cac: mov rcx, r12
    rcx = v5024;

    // 0x142498caf: shr rcx, 0x3c
    rcx = t78;

    // 0x142498cb3: mov r10, r12
    r10 = v5024;

    // 0x142498cb6: shr r10, 0x20
    r10 = t79;

    // 0x142498cba: shr r10, cl
    r10 = t80;

    // 0x142498cbd: imul r11, rdi
    r11 = t81;

    // 0x142498cc1: xor r10, r12
    r10 = t82;

    // 0x142498cc4: imul r10, rbx
    r10 = t83;

    // 0x142498cc8: xor r10, r11
    r10 = t84;

    // 0x142498cd7: xor rdi, r10
    rdi = t85;

    // 0x142498cda: setne cl
    rcx = t86;

    // 0x142498cf5: mov rbx, rdx
    rbx = v4960;

    // 0x142498cf8: xor rbx, r10
    rbx = t87;

    // 0x142498cfb: imul rbx, r10
    rbx = t88;

    // 0x142498cff: mov rcx, rbx
    rcx = v5126;

    // 0x142498d02: shr rcx, 0x3c
    rcx = t89;

    // 0x142498d06: mov r12, rbx
    r12 = v5126;

    // 0x142498d09: shr r12, 0x20
    r12 = t90;

    // 0x142498d0d: shr r12, cl
    r12 = t91;

    // 0x142498d10: mov rcx, qword ptr [rbp - 0x38]
    rcx = v4301;

    // 0x142498d14: add rcx, r13
    rcx = t92;

    // 0x142498d17: mov r13, qword ptr [rbp - 0xd8]
    r13 = v4399;

    // 0x142498d23: xor r12, rbx
    r12 = t93;

    // 0x142498d26: imul r12, r10
    r12 = t94;

    // 0x142498d2a: xor r12, r11
    r12 = t95;

    // 0x142498d40: xor rcx, r12
    rcx = t96;

    // 0x142498d43: setne al
    rax = t97;

    // 0x142498d4f: or rcx, rdi
    rcx = t98;

    // 0x142498d52: sete al
    rax = t99;

    // 0x142498d5f: xor rdx, rdi
    rdx = t100;

    // 0x142498d62: imul rdx, rdi
    rdx = t101;

    // 0x142498d66: mov rcx, rdx
    rcx = v5257;

    // 0x142498d69: shr rcx, 0x3c
    rcx = t102;

    // 0x142498d6d: mov rbx, rdx
    rbx = v5257;

    // 0x142498d70: shr rbx, 0x20
    rbx = t103;

    // 0x142498d74: shr rbx, cl
    rbx = t104;

    // 0x142498d77: xor rbx, rdx
    rbx = t105;

    // 0x142498d7a: imul rbx, rdi
    rbx = t106;

    // 0x142498d7e: xor rbx, r11
    rbx = t107;

    // 0x142498da4: setne dil
    rdi = t108;

    // 0x142498db5: sete r11b
    r11 = t109;

    // 0x142498db9: and r11d, eax
    r11 = t110;

    // 0x142498dbc: imul r8, r11
    r8 = t111;

    // 0x142498dc0: mov r15, r14
    r15 = v4891;

    // 0x142498dcd: mov rax, r15
    rax = v5379;

    // 0x142498dd0: mov r13, r15
    r13 = v5379;

    // 0x142498dd7: sub rax, r8
    rax = t112;

    // 0x142498dda: mov r14, qword ptr [rbp - 0x20]
    r14 = v2911;

    // 0x142498dde: imul rax, r14
    rax = v5402;

    // 0x142498dec: mov r15, qword ptr [rbp - 0x60]
    r15 = v2792;

    // 0x142498df3: mov r12, qword ptr [rbp - 0x10]
    r12 = v4912;

    // 0x142498dfa: sub rcx, r8
    rcx = t113;

    // 0x142498dfd: sub rcx, rax
    rcx = t114;

    // 0x142498e0a: add rsi, rcx
    rsi = t115;

    // 0x142498e2b: mov r9, qword ptr [rbp - 0x70]
    r9 = v3080;

    // 0x142498e40: add rdi, rcx
    rdi = v5493;

    // 0x142498e51: mov r9, qword ptr [rbp - 0x28]
    r9 = v2892;

    // 0x142498e59: add rdi, rcx
    rdi = v5511;

    // 0x142498e5c: mov r10, rdx
    r10 = v5377;

    // 0x142498e5f: add rdx, r8
    rdx = t116;

    // 0x142498e66: mov r8, r9
    r8 = v5515;

    // 0x142498e69: lea rcx, [rdx + rax]
    rcx = t117;

    // 0x142498e8f: mov rbx, qword ptr [rbp - 0x40]
    rbx = v2913;

    // 0x142498ea0: mov rsi, rcx
    rsi = v5590;

    // 0x142498ea6: imul rsi, r11
    rsi = t118;

    // 0x142498eaa: mov rcx, r13
    rcx = v5389;

    // 0x142498ead: sub rcx, rsi
    rcx = t119;

    // 0x142498eb0: imul rcx, r14
    rcx = v5625;

    // 0x142498ec4: sub r9, rsi
    r9 = t120;

    // 0x142498ec7: sub r9, rcx
    r9 = t121;

    // 0x142498ed4: add rdi, r9
    rdi = t122;

    // 0x142498f01: mov r13, qword ptr [rbp - 0xb8]
    r13 = v3054;

    // 0x142498f08: mov r9, r13
    r9 = v5716;

    // 0x142498f1f: add rsi, rbx
    rsi = t123;

    // 0x142498f3e: add r10, r9
    r10 = v5767;

    // 0x142498f41: lea r9, [rsi + rcx]
    r9 = t124;

    // 0x142498f49: mov rdi, qword ptr [rax + rdx]
    rdi = v5786;

    // 0x142498f57: mov rdx, rdi
    rdx = v5807;

    // 0x142498f5a: mov r10, rdi
    r10 = v5807;

    // 0x142498f73: mov r9, rdx
    r9 = v5859;

    // 0x142498f7d: mov r9, r10
    r9 = v5822;

    // 0x142498fa8: mov r8, rbx
    r8 = v5747;

    // 0x142498fb1: imul rax, r11
    rax = t125;

    // 0x142498fb5: mov r9, qword ptr [rbp - 0x18]
    r9 = v5379;

    // 0x142498fb9: mov rdx, r9
    rdx = v5956;

    // 0x142498fbc: sub rdx, rax
    rdx = t126;

    // 0x142498fbf: add rax, rbx
    rax = t127;

    // 0x142498fc2: mov r14, qword ptr [rbp - 0x20]
    r14 = v2911;

    // 0x142498fc6: imul rdx, r14
    rdx = v5960;

    // 0x142498fcd: mov rcx, qword ptr [rcx + rsi]
    rcx = v5786;

    // 0x142498fe5: mov rsi, rcx
    rsi = v5984;

    // 0x142499032: imul rax, r11
    rax = t128;

    // 0x142499036: mov rcx, r9
    rcx = v5956;

    // 0x142499039: sub rcx, rax
    rcx = t129;

    // 0x14249903c: add rax, r8
    rax = t130;

    // 0x14249903f: imul rcx, r14
    rcx = v6180;

    // 0x14249904c: mov rax, r13
    rax = v5716;

    // 0x14249906f: imul rdx, r11
    rdx = t131;

    // 0x142499073: mov rcx, r9
    rcx = v5956;

    // 0x142499076: sub rcx, rdx
    rcx = t132;

    // 0x142499079: add rdx, r8
    rdx = t133;

    // 0x14249907c: imul rcx, r14
    rcx = v6259;

    // 0x1424990b2: mov rdx, qword ptr [rbp - 0x90]
    rdx = v3132;

    // 0x1424990b9: sub rdx, r8
    rdx = t134;

    // 0x1424990bc: add rdx, rcx
    rdx = t135;

    // 0x1424990bf: imul rax, r11
    rax = t136;

    // 0x1424990c7: mov rsi, r9
    rsi = v5956;

    // 0x1424990ca: sub rsi, rax
    rsi = t137;

    // 0x1424990cd: mov rcx, rsi
    rcx = v6363;

    // 0x1424990d0: mov rdi, rsi
    rdi = v6363;

    // 0x1424990d3: imul rcx, r14
    rcx = v6371;

    // 0x1424990d7: sub rdx, rax
    rdx = t138;

    // 0x1424990da: sub rdx, rcx
    rdx = t139;

    // 0x1424990e7: add rsi, rdx
    rsi = t140;

    // 0x1424990ea: add rax, r8
    rax = t141;

    // 0x1424990ed: add rax, rcx
    rax = t142;

    // 0x1424990f0: mov rdx, rdi
    rdx = v6373;

    // 0x1424990fb: add rax, rsi
    rax = v6413;

    // 0x1424990fe: sub rdx, rsi
    rdx = v6423;

    // 0x142499117: mov rdi, qword ptr [rbp - 0x10]
    rdi = v4912;

    // 0x142499145: imul r13, r11
    r13 = t143;

    // 0x142499156: mov rcx, r8
    rcx = v5934;

    // 0x142499159: lea rbx, [r8 + r13]
    rbx = t144;

    // 0x14249917b: mov r8, r9
    r8 = v6455;

    // 0x142499185: mov rcx, r9
    rcx = v6559;

    // 0x14249918c: mov r15, r9
    r15 = v6559;

    // 0x1424991a3: mov r11, r8
    r11 = v6550;

    // 0x1424991ad: mov rcx, r11
    rcx = v6606;

    // 0x1424991b4: mov r9, r11
    r9 = v6606;

    // 0x1424991d6: mov r11, r8
    r11 = v6550;

    // 0x1424991dd: mov rdx, r8
    rdx = v6550;

    // 0x1424991e7: mov r8, rcx
    r8 = v6657;

    // 0x1424991ea: mov rcx, rdx
    rcx = v6681;

    // 0x1424991f1: mov r10, rdx
    r10 = v6681;

    // 0x142499208: mov r9, rcx
    r9 = v6714;

    // 0x142499230: mov rdx, rdi
    rdx = v6466;

    // 0x142499233: sub rdx, r13
    rdx = t145;

    // 0x142499236: add rsi, rdx
    rsi = t146;

    // 0x142499239: mov r12, qword ptr [rbp - 0x20]
    r12 = v2911;

    // 0x14249923d: imul rsi, r12
    rsi = v6782;

    // 0x142499241: add rbx, rsi
    rbx = t147;

    // 0x142499244: mov r8, rbx
    r8 = v6796;

    // 0x142499259: mov r10, r11
    r10 = v6659;

    // 0x142499263: mov rcx, r10
    rcx = v6833;

    // 0x14249926a: mov r11, r10
    r11 = v6833;

    // 0x14249929c: mov r9, rcx
    r9 = v6904;

    // 0x1424992a6: sub rax, r13
    rax = t148;

    // 0x1424992a9: sub rax, rsi
    rax = t149;

    // 0x1424992b6: add rcx, rax
    rcx = t150;

    // 0x1424992bd: add rcx, r14
    rcx = v6950;

    // 0x1424992ca: mov r13, qword ptr [rbp - 0x60]
    r13 = v2792;

    // 0x1424992d1: add rax, rdx
    rax = t151;

    // 0x1424992d4: sub rax, rsi
    rax = t152;

    // 0x1424992d7: mov r9, qword ptr [rbp - 0x30]
    r9 = v2862;

    // 0x1424992df: add r8, rcx
    r8 = v6804;

    // 0x1424992e9: sub rax, rcx
    rax = v6989;

    // 0x1424992f6: add rcx, rax
    rcx = t153;

    // 0x1424992f9: mov r11, rcx
    r11 = v7032;

    // 0x142499326: mov r8, r12
    r8 = v6790;

    // 0x142499329: imul rdx, r12
    rdx = v7070;

    // 0x14249934e: mov r10, qword ptr [rbp - 0x58]
    r10 = v4802;

    // 0x142499360: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v3054;

    // 0x142499367: sub r10, rdi
    r10 = v7131;

    // 0x14249937d: add rax, rdi
    rax = v7171;

    // 0x14249938d: mov rdi, rcx
    rdi = v7189;

    // 0x142499390: mov r12, qword ptr [rbp - 0x28]
    r12 = v2892;

    // 0x1424993a2: mov r9, qword ptr [rbp - 0xc8]
    r9 = v4960;

    // 0x1424993a9: xor r9, rax
    r9 = t154;

    // 0x1424993ac: imul r9, rax
    r9 = t155;

    // 0x1424993b0: mov rcx, r9
    rcx = v7216;

    // 0x1424993b3: shr rcx, 0x3c
    rcx = t156;

    // 0x1424993b7: mov rsi, r9
    rsi = v7216;

    // 0x1424993ba: shr rsi, 0x20
    rsi = t157;

    // 0x1424993be: shr rsi, cl
    rsi = t158;

    // 0x1424993c1: add rdi, rdx
    rdi = v7197;

    // 0x1424993cb: xor rsi, r9
    rsi = t159;

    // 0x1424993ce: imul rsi, rax
    rsi = t160;

    // 0x1424993d2: xor rsi, qword ptr [rbp - 0x98]
    rsi = t161;

    // 0x1424993e3: mov r10, qword ptr [rbp - 0x78]
    r10 = v3171;

    // 0x1424993e7: mov r9, r10
    r9 = v7284;

    // 0x1424993ea: xor r9, rdi
    r9 = t162;

    // 0x1424993ed: imul r9, rdi
    r9 = t163;

    // 0x1424993f1: mov rcx, r9
    rcx = v7295;

    // 0x1424993f4: shr rcx, 0x3c
    rcx = t164;

    // 0x1424993f8: mov rdx, r9
    rdx = v7295;

    // 0x1424993fb: shr rdx, 0x20
    rdx = t165;

    // 0x1424993ff: shr rdx, cl
    rdx = t166;

    // 0x14249940c: add rax, rsi
    rax = t167;

    // 0x14249940f: xor rdx, r9
    rdx = t168;

    // 0x142499412: imul rdx, rdi
    rdx = t169;

    // 0x142499420: mov r9, r10
    r9 = v7284;

    // 0x142499423: xor r9, rdi
    r9 = t170;

    // 0x142499426: imul r9, rdi
    r9 = t171;

    // 0x14249942a: mov rcx, r9
    rcx = v7356;

    // 0x14249942d: shr rcx, 0x3c
    rcx = t172;

    // 0x142499431: mov rsi, r9
    rsi = v7356;

    // 0x142499434: shr rsi, 0x20
    rsi = t173;

    // 0x142499438: shr rsi, cl
    rsi = t174;

    // 0x14249943b: xor rsi, r9
    rsi = t175;

    // 0x14249943e: imul rsi, rdi
    rsi = t176;

    // 0x142499442: xor rdx, rsi
    rdx = t177;

    // 0x14249944f: mov r9, r10
    r9 = v7284;

    // 0x142499452: mov r14, r10
    r14 = v7284;

    // 0x142499455: xor r9, rdi
    r9 = t178;

    // 0x142499458: imul r9, rdi
    r9 = t179;

    // 0x14249945c: mov rcx, r9
    rcx = v7416;

    // 0x14249945f: shr rcx, 0x3c
    rcx = t180;

    // 0x142499463: mov r10, r9
    r10 = v7416;

    // 0x142499466: shr r10, 0x20
    r10 = t181;

    // 0x14249946a: shr r10, cl
    r10 = t182;

    // 0x142499477: xor rcx, rdx
    rcx = t183;

    // 0x14249947a: mov rbx, rcx
    rbx = v7447;

    // 0x142499484: xor r10, r9
    r10 = t184;

    // 0x142499487: imul r10, rdi
    r10 = t185;

    // 0x14249948b: xor r10, rsi
    r10 = t186;

    // 0x142499498: xor rcx, r10
    rcx = t187;

    // 0x14249949b: mov rdi, rcx
    rdi = v7487;

    // 0x1424994b0: imul rax, qword ptr [rbp - 0x48]
    rax = t188;

    // 0x1424994c9: sub rdx, rax
    rdx = t189;

    // 0x1424994cc: imul rdx, rcx
    rdx = v7548;

    // 0x1424994d0: mov rcx, rbx
    rcx = v7454;

    // 0x1424994d3: or rcx, rdi
    rcx = t190;

    // 0x1424994d6: sete bl
    rbx = t191;

    // 0x1424994e3: mov r9, r14
    r9 = v7407;

    // 0x1424994e6: xor r9, rdi
    r9 = t192;

    // 0x1424994e9: imul r9, rdi
    r9 = t193;

    // 0x1424994ed: mov rcx, r9
    rcx = v7582;

    // 0x1424994f0: shr rcx, 0x3c
    rcx = t194;

    // 0x1424994f4: mov r10, r9
    r10 = v7582;

    // 0x1424994f7: shr r10, 0x20
    r10 = t195;

    // 0x1424994fb: shr r10, cl
    r10 = t196;

    // 0x1424994fe: xor r10, r9
    r10 = t197;

    // 0x142499501: imul r10, rdi
    r10 = t198;

    // 0x142499505: mov rdi, r8
    rdi = v7078;

    // 0x142499508: and dil, bl
    rdi = t199;

    // 0x14249950b: xor r10, rsi
    r10 = t200;

    // 0x14249951b: xor r9, r10
    r9 = t201;

    // 0x142499525: sete r8b
    r8 = t202;

    // 0x142499529: movzx edi, dil
    rdi = t203;

    // 0x14249952d: mov r9, r14
    r9 = v7407;

    // 0x14249953a: xor r9, rbx
    r9 = t204;

    // 0x14249953d: imul r9, rbx
    r9 = t205;

    // 0x142499541: mov rcx, r9
    rcx = v7682;

    // 0x142499544: shr rcx, 0x3c
    rcx = t206;

    // 0x142499548: mov r11, r9
    r11 = v7682;

    // 0x14249954b: shr r11, 0x20
    r11 = t207;

    // 0x14249954f: shr r11, cl
    r11 = t208;

    // 0x142499552: and r8d, edi
    r8 = t209;

    // 0x14249955c: xor r11, r9
    r11 = t210;

    // 0x14249955f: imul r11, rbx
    r11 = t211;

    // 0x142499563: xor r11, rsi
    r11 = t212;

    // 0x14249956d: add rdx, rax
    rdx = t213;

    // 0x142499570: mov rsi, r11
    rsi = v7741;

    // 0x142499573: sub rsi, rdx
    rsi = t214;

    // 0x142499580: mov r14, qword ptr [rbp - 0x38]
    r14 = v6550;

    // 0x142499584: mov r10, r14
    r10 = v7779;

    // 0x14249958e: mov rcx, r10
    rcx = v7790;

    // 0x142499595: mov rdi, r10
    rdi = v7790;

    // 0x1424995a9: add r12, rsi
    r12 = t215;

    // 0x1424995bd: mov r10, r14
    r10 = v7779;

    // 0x1424995c7: mov rcx, r10
    rcx = v7851;

    // 0x1424995ce: mov rsi, r10
    rsi = v7851;

    // 0x142499600: mov r9, r14
    r9 = v7779;

    // 0x14249960a: mov rcx, r9
    rcx = v7929;

    // 0x142499611: mov r10, r9
    r10 = v7929;

    // 0x142499618: shr r10, cl
    r10 = v7944;

    // 0x142499622: imul r12, r8
    r12 = t216;

    // 0x14249964b: mov r10, r14
    r10 = v7779;

    // 0x142499655: mov rcx, r10
    rcx = v8016;

    // 0x14249965c: mov r11, r10
    r11 = v8016;

    // 0x14249968f: add r12, rdx
    r12 = t217;

    // 0x142499692: mov rdi, qword ptr [rbp - 0x30]
    rdi = v2862;

    // 0x142499698: mov r9, rcx
    r9 = v8116;

    // 0x1424996a9: mov rsi, r14
    rsi = v7779;

    // 0x1424996b3: mov rcx, rsi
    rcx = v8147;

    // 0x1424996ba: mov r8, rsi
    r8 = v8147;

    // 0x1424996c4: mov rax, qword ptr [rbp - 0x18]
    rax = v6904;

    // 0x1424996e9: sub rsi, r12
    rsi = t218;

    // 0x1424996f0: mov rcx, r8
    rcx = v8207;

    // 0x1424996f3: sub rcx, r12
    rcx = t219;

    // 0x1424996f6: sub rcx, rsi
    rcx = v8241;

    // 0x142499703: add r14, rcx
    r14 = t220;

    // 0x142499710: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v3067;

    // 0x142499717: mov r9, rdx
    r9 = v8269;

    // 0x14249971a: xor r9, r8
    r9 = t221;

    // 0x14249971d: imul r9, r8
    r9 = t222;

    // 0x142499721: mov rcx, r9
    rcx = v8280;

    // 0x142499724: shr rcx, 0x3c
    rcx = t223;

    // 0x142499728: mov rdi, r9
    rdi = v8280;

    // 0x14249972b: shr rdi, 0x20
    rdi = t224;

    // 0x14249972f: shr rdi, cl
    rdi = t225;

    // 0x14249973c: mov r11, rdx
    r11 = v8269;

    // 0x14249973f: xor r11, r10
    r11 = t226;

    // 0x142499742: imul r11, r10
    r11 = t227;

    // 0x142499746: mov rcx, r11
    rcx = v8320;

    // 0x142499749: shr rcx, 0x3c
    rcx = t228;

    // 0x14249974d: mov rbx, r11
    rbx = v8320;

    // 0x142499750: shr rbx, 0x20
    rbx = t229;

    // 0x142499754: shr rbx, cl
    rbx = t230;

    // 0x142499757: xor rdi, r9
    rdi = t231;

    // 0x14249975a: imul rdi, r8
    rdi = t232;

    // 0x14249975e: xor rbx, r11
    rbx = t233;

    // 0x142499761: imul rbx, r10
    rbx = t234;

    // 0x142499765: xor rbx, rdi
    rbx = t235;

    // 0x142499772: xor r8, rbx
    r8 = t236;

    // 0x14249977f: mov r10, rdx
    r10 = v8269;

    // 0x142499782: xor r10, r9
    r10 = t237;

    // 0x142499785: imul r10, r9
    r10 = t238;

    // 0x142499789: mov rcx, r10
    rcx = v8398;

    // 0x14249978c: shr rcx, 0x3c
    rcx = t239;

    // 0x142499790: mov r11, r10
    r11 = v8398;

    // 0x142499793: shr r11, 0x20
    r11 = t240;

    // 0x142499797: shr r11, cl
    r11 = t241;

    // 0x14249979a: xor r11, r10
    r11 = t242;

    // 0x14249979d: imul r11, r9
    r11 = t243;

    // 0x1424997a1: xor r11, rdi
    r11 = t244;

    // 0x1424997ae: xor r10, r11
    r10 = t245;

    // 0x1424997bb: mov r11, rdx
    r11 = v8269;

    // 0x1424997be: xor r11, r9
    r11 = t246;

    // 0x1424997c1: imul r11, r9
    r11 = t247;

    // 0x1424997c5: mov rcx, r11
    rcx = v8465;

    // 0x1424997c8: shr rcx, 0x3c
    rcx = t248;

    // 0x1424997cc: mov rbx, r11
    rbx = v8465;

    // 0x1424997cf: shr rbx, 0x20
    rbx = t249;

    // 0x1424997d3: shr rbx, cl
    rbx = t250;

    // 0x1424997d6: or r10, r8
    r10 = t251;

    // 0x1424997d9: xor rbx, r11
    rbx = t252;

    // 0x1424997dc: imul rbx, r9
    rbx = t253;

    // 0x1424997e0: xor rbx, rdi
    rbx = t254;

    // 0x1424997ed: xor rcx, rbx
    rcx = t255;

    // 0x1424997f8: add r8, r12
    r8 = v8106;

    // 0x1424997fb: mov r15, qword ptr [rbp - 0x28]
    r15 = v2892;

    // 0x14249980f: sub r9, r8
    r9 = t256;

    // 0x142499812: add r8, qword ptr [rbp - 0x108]
    r8 = t257;

    // 0x142499824: add r8, r9
    r8 = v8563;

    // 0x142499829: or rcx, r10
    rcx = t258;

    // 0x14249982c: sete al
    rax = t259;

    // 0x142499839: mov r11, rdx
    r11 = v8269;

    // 0x14249983c: xor r11, r10
    r11 = t260;

    // 0x14249983f: imul r11, r10
    r11 = t261;

    // 0x142499843: mov rcx, r11
    rcx = v8623;

    // 0x142499846: shr rcx, 0x3c
    rcx = t262;

    // 0x14249984a: mov rbx, r11
    rbx = v8623;

    // 0x14249984d: shr rbx, 0x20
    rbx = t263;

    // 0x142499851: shr rbx, cl
    rbx = t264;

    // 0x142499857: mov rdx, rax
    rdx = v8652;

    // 0x14249985e: xor rbx, r11
    rbx = t265;

    // 0x142499861: imul rbx, r10
    rbx = t266;

    // 0x142499865: xor rbx, rdi
    rbx = t267;

    // 0x14249986f: mov rcx, rbx
    rcx = v8683;

    // 0x142499872: sub rcx, r12
    rcx = t268;

    // 0x142499875: sub rcx, rsi
    rcx = v8703;

    // 0x142499878: sub rcx, r14
    rcx = v8711;

    // 0x14249987b: sub rcx, r9
    rcx = v8719;

    // 0x142499888: add rax, rcx
    rax = t269;

    // 0x14249988f: add rax, r8
    rax = v8588;

    // 0x142499899: mov r8, qword ptr [rbp - 0x70]
    r8 = v3080;

    // 0x14249989d: mov rcx, r8
    rcx = v8768;

    // 0x1424998ae: mov rax, rcx
    rax = v8772;

    // 0x1424998b4: mov rdi, rax
    rdi = v8783;

    // 0x1424998c8: mov rsi, qword ptr [rbp - 0x50]
    rsi = v6279;

    // 0x1424998d9: mov r11, r14
    r11 = v8828;

    // 0x1424998dc: sub r11, qword ptr [rbp - 0x68]
    r11 = t270;

    // 0x1424998e0: add rsi, r11
    rsi = t271;

    // 0x1424998e3: imul rsi, qword ptr [rbp - 0x48]
    rsi = t272;

    // 0x142499902: mov rcx, qword ptr [rbp - 0x98]
    rcx = v7712;

    // 0x142499909: or rcx, qword ptr [rbp - 0x58]
    rcx = t273;

    // 0x142499911: add rax, rdi
    rax = v8788;

    // 0x142499941: mov r15, rax
    r15 = v8888;

    // 0x142499948: mov r8, rax
    r8 = v8888;

    // 0x142499987: mov r12, rax
    r12 = v8888;

    // 0x142499a04: add rdi, r11
    rdi = t274;

    // 0x142499a07: add rdi, rbx
    rdi = t275;

    // 0x142499a0a: sub rdi, rsi
    rdi = t276;

    // 0x142499a0d: imul rdi, qword ptr [rbp - 0x28]
    rdi = t277;

    // 0x142499a12: add r11, qword ptr [rbp - 0x88]
    r11 = t278;

    // 0x142499a19: sub r11, rsi
    r11 = t279;

    // 0x142499a1c: sub r11, rdi
    r11 = t280;

    // 0x142499a24: lea rax, [rsi + rdi]
    rax = t281;

    // 0x142499a28: add rax, r11
    rax = v9331;

    // 0x142499a2b: sub r14, rax
    r14 = t282;

    // 0x142499a2e: mov rax, r14
    rax = v9341;

    // 0x142499a36: add rsi, qword ptr [rbp - 0x68]
    rsi = t283;

    // 0x142499a3a: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v5465;

    // 0x142499a41: sub rcx, rsi
    rcx = t284;

    // 0x142499a44: sub rcx, rdi
    rcx = t285;

    // 0x142499a47: sub rcx, r11
    rcx = v9373;

    // 0x142499a4a: sub rcx, rax
    rcx = v9381;

    // 0x142499a4d: mov rdx, rcx
    rdx = v9389;

    // 0x142499a5a: add rcx, rdx
    rcx = t286;

    // 0x142499a5d: add rsi, rdi
    rsi = t287;

    // 0x142499a60: add rsi, r11
    rsi = v9409;

    // 0x142499a63: sub r14, rax
    r14 = v9341;

    // 0x142499a66: add rsi, rax
    rsi = v9417;

    // 0x142499a6e: sub r14, rcx
    r14 = v9425;

    // 0x142499a71: add rsi, rcx
    rsi = v9433;

    // 0x142499a7e: add rax, rsi
    rax = t288;

    // 0x142499a81: mov r11, qword ptr [rbp - 0x10]
    r11 = v8652;

    // 0x142499a89: add rax, r14
    rax = v9463;

    // 0x142499a93: mov r12, qword ptr [rbp - 0xe8]
    r12 = v3041;

    // 0x142499a9a: mov eax, r12d
    rax = t289;

    // 0x142499a9d: and eax, 0x1cd5876b
    rax = t290;

    // 0x142499aa2: add eax, eax
    rax = t291;

    // 0x142499aa9: lea ebx, [r12 + rdx]
    rbx = t292;

    // 0x142499ab2: and ebx, ecx
    rbx = t293;

    // 0x142499ab4: neg eax
    rax = t294;

    // 0x142499ab6: add eax, r12d
    rax = t295;

    // 0x142499ab9: add eax, 0x3cd5876b
    rax = t296;

    // 0x142499abe: and eax, ecx
    rax = t297;

    // 0x142499ac0: mov rdi, r12
    rdi = v9496;

    // 0x142499ac3: shr rdi, 0x1e
    rdi = t298;

    // 0x142499ac7: mov rcx, r12
    rcx = v9496;

    // 0x142499aca: shr rcx, 0x1d
    rcx = t299;

    // 0x142499ace: and ecx, 0x32a91127
    rcx = t300;

    // 0x142499ad8: setb sil
    rsi = t301;

    // 0x142499ae0: seta dl
    rdx = t302;

    // 0x142499ae3: add edi, esi
    rdi = t303;

    // 0x142499aeb: lea r10d, [rdi + r9]
    r10 = t304;

    // 0x142499aef: mov ebx, r10d
    rbx = t304;

    // 0x142499af2: sub r10d, ecx
    r10 = t305;

    // 0x142499af5: sub r10d, edx
    r10 = t306;

    // 0x142499af8: mov r8d, r10d
    r8 = t306;

    // 0x142499afb: shl r10, 0x1e
    r10 = t307;

    // 0x142499aff: or rax, r10
    rax = t308;

    // 0x142499b08: and ebx, r10d
    rbx = t309;

    // 0x142499b0b: and r8d, r10d
    r8 = t310;

    // 0x142499b14: mov r10, r12
    r10 = v9496;

    // 0x142499b17: shr r10, 0x3c
    r10 = t311;

    // 0x142499b21: sete dil
    rdi = t312;

    // 0x142499b25: and sil, dil
    rsi = t313;

    // 0x142499b2b: setb dil
    rdi = t314;

    // 0x142499b2f: or dil, sil
    rdi = t315;

    // 0x142499b32: add ecx, edx
    rcx = t316;

    // 0x142499b34: neg ecx
    rcx = t317;

    // 0x142499b3c: sete cl
    rcx = t318;

    // 0x142499b3f: and dl, cl
    rdx = t319;

    // 0x142499b44: seta cl
    rcx = t320;

    // 0x142499b47: or cl, dl
    rcx = t321;

    // 0x142499b49: add dil, r10b
    rdi = t322;

    // 0x142499b51: sbb dil, cl
    rdi = t323;

    // 0x142499b54: add dil, 8
    rdi = t324;

    // 0x142499b58: movzx ecx, dil
    rcx = t325;

    // 0x142499b5c: shl rcx, 0x3c
    rcx = t326;

    // 0x142499b6a: and rax, rdx
    rax = t327;

    // 0x142499b6d: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v3002;

    // 0x142499b74: sub rax, rdx
    rax = t328;

    // 0x142499b77: add rax, rcx
    rax = t329;

    // 0x142499b7a: imul rax, qword ptr [rbp - 0x48]
    rax = t330;

    // 0x142499b89: mov rbx, qword ptr [rbp - 0x60]
    rbx = v2792;

    // 0x142499ba1: mov r9, qword ptr [rbp - 0x40]
    r9 = v2913;

    // 0x142499bb2: sub rdi, rdx
    rdi = t331;

    // 0x142499bb5: sub rdi, rax
    rdi = t332;

    // 0x142499bb8: mov r15, qword ptr [rbp - 0x28]
    r15 = v8870;

    // 0x142499bbc: imul rdi, r15
    rdi = t333;

    // 0x142499bc0: add rdi, rax
    rdi = t334;

    // 0x142499bcd: imul rsi, rdx
    rsi = t335;

    // 0x142499bd1: lea rax, [rdi + rdx]
    rax = t336;

    // 0x142499bd5: mov r10, qword ptr [rbp - 0x20]
    r10 = v8116;

    // 0x142499bd9: mov rcx, r10
    rcx = v9950;

    // 0x142499bdc: mov r8, qword ptr [rbp - 0x18]
    r8 = v8178;

    // 0x142499be0: or rcx, r8
    rcx = v9954;

    // 0x142499bea: sub rsi, rdi
    rsi = t337;

    // 0x142499bf1: add rax, rsi
    rax = v9948;

    // 0x142499bf4: add rsi, rdi
    rsi = v9934;

    // 0x142499bf7: mov rdx, r11
    rdx = v9471;

    // 0x142499bfa: mov r14, qword ptr [rbp - 0x30]
    r14 = v8571;

    // 0x142499bfe: or rdx, r14
    rdx = v10004;

    // 0x142499c01: neg rsi
    rsi = t338;

    // 0x142499c08: add rsi, rax
    rsi = v9986;

    // 0x142499c12: mov rax, qword ptr [rbp - 0xa8]
    rax = v3015;

    // 0x142499c2d: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v5091;

    // 0x142499c34: or rsi, qword ptr [rbp - 0x1c0]
    rsi = t339;

    // 0x142499c3b: or rsi, r15
    rsi = t340;

    // 0x142499c3e: or rsi, qword ptr [rbp - 0x1b0]
    rsi = t341;

    // 0x142499c45: mov r15, rsi
    r15 = v10080;

    // 0x142499c48: or r15, rdx
    r15 = v10087;

    // 0x142499c4b: or r15, r8
    r15 = v10089;

    // 0x142499c4e: or r15, r10
    r15 = v10096;

    // 0x142499c51: imul rcx, r15
    rcx = t342;

    // 0x142499c55: add rcx, qword ptr [rbp - 0x1a0]
    rcx = t343;

    // 0x142499c8f: mov rcx, rbx
    rcx = v9861;

    // 0x142499c92: sub rdi, r8
    rdi = v10155;

    // 0x142499ca2: add r8, r9
    r8 = v9883;

    // 0x142499ca9: add rax, r8
    rax = v10182;

    // 0x142499cb3: mov rax, qword ptr [rbp - 0x68]
    rax = v2987;

    // 0x142499cb7: sub rax, r12
    rax = t344;

    // 0x142499cbe: mov r11, rdx
    r11 = v10006;

    // 0x142499cc1: add rax, r12
    rax = v9496;

    // 0x142499cc8: mov rax, qword ptr [rbp - 0x50]
    rax = v6279;

    // 0x142499cd2: mov r9, rax
    r9 = v10248;

    // 0x142499d6b: or rax, rdi
    rax = v10469;

    // 0x142499d78: mov r13, qword ptr [rbp - 0xa0]
    r13 = v3067;

    // 0x142499d7f: imul rdi, r13
    rdi = t345;

    // 0x142499d83: sub r13, rax
    r13 = t346;

    // 0x142499d86: mov r8, r13
    r8 = v10508;

    // 0x142499d89: imul r8, rsi
    r8 = t347;

    // 0x142499d8d: sub rdi, rax
    rdi = t348;

    // 0x142499d90: lea r9, [r8 + rax]
    r9 = t349;

    // 0x142499d94: sub rdi, r8
    rdi = t350;

    // 0x142499d97: sub r13, r8
    r13 = t351;

    // 0x142499d9a: mov rax, qword ptr [rbp - 0x118]
    rax = v9956;

    // 0x142499da5: add r9, rdi
    r9 = v10530;

    // 0x142499da8: sub r13, rdi
    r13 = v10540;

    // 0x142499daf: add r13, r9
    r13 = v10554;

    // 0x142499db9: mov r8, qword ptr [rbp - 0x1b8]
    r8 = v5807;

    // 0x142499dd8: mov r9, qword ptr [rbp - 0x70]
    r9 = v3080;

    // 0x142499de3: imul r9, rsi
    r9 = t352;

    // 0x142499de7: add r9, rdi
    r9 = t353;

    // 0x142499dea: sub r8, r9
    r8 = t354;

    // 0x142499dfb: mov rbx, rcx
    rbx = v10162;

    // 0x142499e01: sub rdx, r9
    rdx = t355;

    // 0x142499e04: lea rdi, [r9 + r8]
    rdi = v10631;

    // 0x142499e08: sub rdx, r8
    rdx = v10662;

    // 0x142499e15: sub r8, rdi
    r8 = t356;

    // 0x142499e18: mov rcx, qword ptr [rbp - 0x30]
    rcx = v8571;

    // 0x142499e20: add rdi, r8
    rdi = v10670;

    // 0x142499e23: sub rdx, r8
    rdx = v10672;

    // 0x142499e30: add rsi, rdx
    rsi = t357;

    // 0x142499e33: mov rax, qword ptr [rbp - 0x10]
    rax = v8652;

    // 0x142499e3b: add rsi, rdi
    rsi = v10696;

    // 0x142499e4c: mov r8, qword ptr [rbp - 0x40]
    r8 = v2913;

    // 0x142499e54: mov r9, qword ptr [rbp - 0x88]
    r9 = v3093;

    // 0x142499e5b: sub rdx, r9
    rdx = t358;

    // 0x142499e68: add rdi, rdx
    rdi = t359;

    // 0x142499e6f: mov rcx, qword ptr [rbp - 0x80]
    rcx = v4822;

    // 0x142499e76: sub rcx, r9
    rcx = t360;

    // 0x142499e79: sub rcx, rdi
    rcx = v10789;

    // 0x142499e80: add rcx, rdi
    rcx = v10775;

    // 0x142499e83: add rcx, r9
    rcx = v10755;

    // 0x142499e8a: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v3106;

    // 0x142499e91: sub rdx, r8
    rdx = t361;

    // 0x142499e94: sub rdx, qword ptr [rbp - 0x1c8]
    rdx = t362;

    // 0x142499ea5: add rax, rdx
    rax = t363;

    // 0x142499ea8: imul rax, r15
    rax = t364;

    // 0x142499eac: add rax, qword ptr [rbp - 0xd8]
    rax = t365;

    // 0x142499ebc: mov rcx, qword ptr [rbp - 0x130]
    rcx = v8065;

    // 0x142499ed5: mov rax, qword ptr [rbp - 0x178]
    rax = v6882;

    // 0x142499efc: or rax, r11
    rax = v10950;

    // 0x142499f09: imul rdx, rax
    rdx = v10964;

    // 0x142499f33: imul rdx, rax
    rdx = v10995;

    // 0x142499f50: mov rax, qword ptr [rbp - 0xf8]
    rax = v3158;

    // 0x142499f57: sub rax, r8
    rax = t366;

    // 0x142499f5a: sub rax, qword ptr [rbp - 0x120]
    rax = t367;

    // 0x142499f61: mov rdx, rax
    rdx = v11036;

    // 0x142499f6e: add rax, rdx
    rax = t368;

    // 0x142499f71: mov rdi, qword ptr [rbp - 0x150]
    rdi = v7647;

    // 0x142499f78: or rdi, qword ptr [rbp - 0x158]
    rdi = t369;

    // 0x142499f7f: mov rcx, rbx
    rcx = v10653;

    // 0x142499f86: mov r8, qword ptr [rbp - 0x18]
    r8 = v8178;

    // 0x142499f8a: mov rsi, r8
    rsi = v11071;

    // 0x142499f8d: or rsi, r11
    rsi = v10227;

    // 0x142499f90: mov r10, rsi
    r10 = v11075;

    // 0x142499f9e: or rdi, qword ptr [rbp - 0x160]
    rdi = t370;

    // 0x142499fa5: setne bl
    rbx = t371;

    // 0x142499fa8: or bl, sil
    rbx = t371;

    // 0x142499fab: and bl, dl
    rbx = t372;

    // 0x142499fad: movzx r14d, bl
    r14 = t373;

    // 0x142499fb1: mov rdi, qword ptr [rbp - 0x20]
    rdi = v8116;

    // 0x142499fb5: or r14d, edi
    r14 = t373;

    // 0x142499fb8: or r14, r10
    r14 = v11133;

    // 0x142499fbb: imul r14, rax
    r14 = t374;

    // 0x142499fbf: add r14, qword ptr [rbp - 0x128]
    r14 = t375;

    // 0x142499fd3: mov rsi, rcx
    rsi = v11065;

    // 0x142499fd6: mov rcx, qword ptr [rbp - 0x78]
    rcx = v3171;

    // 0x142499fda: mov rdx, qword ptr [rbp - 0x90]
    rdx = v3132;

    // 0x142499fe1: sub rdx, rcx
    rdx = t376;

    // 0x142499fe4: add rdx, rax
    rdx = t377;

    // 0x142499ff1: add rax, rdx
    rax = t378;

    // 0x14249a002: imul rdi, rcx
    rdi = t379;

    // 0x14249a006: sub rdi, rax
    rdi = v11206;

    // 0x14249a00d: add rdi, rax
    rdi = v11200;

    // 0x14249a010: add rcx, rdi
    rcx = v11170;

    // 0x14249a013: mov rdx, rcx
    rdx = v11230;

    // 0x14249a019: mov r8, rsi
    r8 = v11168;

    // 0x14249a025: mov rsi, qword ptr [rbp - 0x1d0]
    rsi = v4364;

    // 0x14249a02c: mov eax, esi
    rax = t49;

    // 0x14249a02e: shl eax, cl
    rax = t380;

    // 0x14249a034: add rdi, rdx
    rdi = v11238;

    // 0x14249a037: xor eax, esi
    rax = t381;

    // 0x14249a039: mov rsi, r8
    rsi = v11248;

    // 0x14249a044: mov edx, eax
    rdx = t381;

    // 0x14249a046: shr edx, cl
    rdx = t382;

    // 0x14249a048: xor edx, eax
    rdx = t383;

    // 0x14249a04a: mov rcx, r8
    rcx = v11248;

    // 0x14249a053: mov eax, edx
    rax = t383;

    // 0x14249a055: shl eax, cl
    rax = t384;

    // 0x14249a057: xor eax, edx
    rax = t385;

    // 0x14249a059: rol eax, 0x1d
    rax = t386;

    // 0x14249a066: imul rcx, rax
    rcx = t387;

    // 0x14249a078: imul rcx, rax
    rcx = t388;

    // 0x14249a083: mov r10, qword ptr [rbp - 0x38]
    r10 = v6550;

    // 0x14249a087: add r10, rcx
    r10 = t389;

    // 0x14249a08e: imul r10, qword ptr [rbp - 0x48]
    r10 = t390;

    // 0x14249a093: sub rcx, r10
    rcx = t391;

    // 0x14249a09a: mov r11, qword ptr [rbp - 0xe8]
    r11 = v3041;

    // 0x14249a0a1: mov ecx, r11d
    rcx = t392;

    // 0x14249a0a9: and ecx, edx
    rcx = t393;

    // 0x14249a0ab: mov eax, r11d
    rax = t394;

    // 0x14249a0ae: and eax, 0x302491d
    rax = t395;

    // 0x14249a0b3: add eax, eax
    rax = t396;

    // 0x14249a0b5: lea r8d, [r11 + 0x702491d]
    r8 = t397;

    // 0x14249a0bc: and r8d, edx
    r8 = t398;

    // 0x14249a0bf: neg eax
    rax = t399;

    // 0x14249a0c1: lea ebx, [r11 + rax]
    rbx = t400;

    // 0x14249a0c5: add ebx, 0x702491d
    rbx = t401;

    // 0x14249a0cb: and ebx, edx
    rbx = t402;

    // 0x14249a0cd: mov rsi, r11
    rsi = v11454;

    // 0x14249a0d0: shr rsi, 0x1b
    rsi = t403;

    // 0x14249a0d4: mov r15d, esi
    r15 = t404;

    // 0x14249a0d7: and r15d, edx
    r15 = t405;

    // 0x14249a0da: mov rdx, r11
    rdx = v11454;

    // 0x14249a0dd: shr rdx, 0x1a
    rdx = t406;

    // 0x14249a0e1: and edx, 0x30cd1f5
    rdx = t407;

    // 0x14249a0ed: seta r9b
    r9 = t408;

    // 0x14249a0f1: mov rax, qword ptr [rbp - 0x1a8]
    rax = v7003;

    // 0x14249a0f8: mov r13, qword ptr [rbp - 0xc8]
    r13 = v7245;

    // 0x14249a0ff: mov r12, qword ptr [rbp - 0x170]
    r12 = v7507;

    // 0x14249a10d: adc esi, 0x18668fa
    rsi = t409;

    // 0x14249a113: mov ecx, esi
    rcx = t409;

    // 0x14249a115: sub ecx, edx
    rcx = t410;

    // 0x14249a117: sub ecx, r9d
    rcx = t411;

    // 0x14249a11a: mov r8d, ecx
    r8 = t411;

    // 0x14249a11d: shl rcx, 0x1b
    rcx = t412;

    // 0x14249a121: or rbx, rcx
    rbx = t413;

    // 0x14249a129: and r8d, eax
    r8 = t414;

    // 0x14249a12c: and esi, eax
    rsi = t415;

    // 0x14249a12e: mov rcx, r11
    rcx = v11454;

    // 0x14249a131: shr rcx, 0x36
    rcx = t416;

    // 0x14249a135: shr r11, 0x35
    r11 = t417;

    // 0x14249a139: and r11d, 0x350
    r11 = t418;

    // 0x14249a140: add edx, r9d
    rdx = t419;

    // 0x14249a143: neg edx
    rdx = t420;

    // 0x14249a14d: sete al
    rax = t421;

    // 0x14249a150: and eax, r9d
    rax = t422;

    // 0x14249a158: seta dl
    rdx = t423;

    // 0x14249a15b: or edx, eax
    rdx = t424;

    // 0x14249a15d: or edx, r11d
    rdx = t425;

    // 0x14249a163: mov r12, qword ptr [rbp - 0x1e8]
    r12 = v2673;

    // 0x14249a16a: mov r15, qword ptr [rbp - 0x140]
    r15 = v8749;

    // 0x14249a175: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v9477;

    // 0x14249a181: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v10025;

    // 0x14249a18d: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v10114;

    // 0x14249a199: mov rsi, qword ptr [rbp - 0x68]
    rsi = v10229;

    // 0x14249a1a5: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v10194;

    // 0x14249a1b4: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v10574;

    // 0x14249a1c3: mov rsi, qword ptr [rbp - 0x70]
    rsi = v10728;

    // 0x14249a1cf: mov rsi, qword ptr [rbp - 0x80]
    rsi = v10817;

    // 0x14249a1db: mov rsi, qword ptr [rbp - 0x88]
    rsi = v10868;

    // 0x14249a1ea: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v10980;

    // 0x14249a1f9: mov rsi, qword ptr [rbp - 0x50]
    rsi = v11011;

    // 0x14249a20d: adc cx, 0
    rcx = t426;

    // 0x14249a219: sub ecx, edx
    rcx = t427;

    // 0x14249a225: and rbx, rax
    rbx = t428;

    // 0x14249a228: add ecx, 0x1a8
    rcx = t429;

    // 0x14249a22e: shl rcx, 0x36
    rcx = t430;

    // 0x14249a232: add rbx, rcx
    rbx = t431;

    // 0x14249a235: add rbx, qword ptr [rbp - 0x78]
    rbx = t432;

    // 0x14249a239: imul rbx, qword ptr [rbp - 0x28]
    rbx = t433;

    // 0x14249a23e: lea rax, [r10 + rbx]
    rax = t434;

    // 0x14249a242: mov rdx, qword ptr [rbp - 0x38]
    rdx = v11412;

    // 0x14249a246: sub rdx, rax
    rdx = t435;

    // 0x14249a249: mov rcx, qword ptr [rbp - 0x100]
    rcx = v3184;

    // 0x14249a250: sub rcx, rax
    rcx = t436;

    // 0x14249a253: add rcx, qword ptr [rbp - 0x90]
    rcx = t437;

    // 0x14249a25a: mov r8, qword ptr [rbp - 0x20]
    r8 = v8116;

    // 0x14249a262: sub rcx, rdx
    rcx = v12042;

    // 0x14249a26a: add r10, qword ptr [rbp - 0x60]
    r10 = t438;

    // 0x14249a26e: add r10, rbx
    r10 = t439;

    // 0x14249a271: add r10, rdx
    r10 = v12076;

    // 0x14249a274: add r10, rcx
    r10 = v12084;

    // 0x14249a289: add rax, qword ptr [rbp - 0x188]
    rax = t440;

    // 0x14249a290: mov rdi, qword ptr [rbp - 0x98]
    rdi = v7712;

    // 0x14249a297: imul rax, rdi
    rax = t441;

    // 0x14249a29b: mov rdx, qword ptr [rbp - 0x168]
    rdx = v8207;

    // 0x14249a2a2: sub rdx, rax
    rdx = t442;

    // 0x14249a2af: add rcx, rdx
    rcx = t443;

    // 0x14249a2b2: mov r9, qword ptr [rbp - 0x18]
    r9 = v8178;

    // 0x14249a2ba: add rcx, rax
    rcx = v12123;

    // 0x14249a2c7: sub rax, rcx
    rax = t444;

    // 0x14249a2ca: mov r10, qword ptr [rbp - 0x30]
    r10 = v8571;

    // 0x14249a2d2: mov rdx, qword ptr [rbp - 0x148]
    rdx = v8683;

    // 0x14249a2d9: sub rdx, rcx
    rdx = t445;

    // 0x14249a2dc: sub rdx, rax
    rdx = v12179;

    // 0x14249a2df: mov rsi, rdx
    rsi = v12187;

    // 0x14249a2ec: add rdx, rsi
    rdx = t446;

    // 0x14249a2ef: add rcx, qword ptr [rbp - 0x108]
    rcx = t447;

    // 0x14249a2f6: add rcx, rax
    rcx = v12207;

    // 0x14249a303: add rax, rcx
    rax = t448;

    // 0x14249a306: mov rbx, qword ptr [rbp - 0x10]
    rbx = v8652;

    // 0x14249a30e: add rax, rdx
    rax = v12225;

    // 0x14249a323: mov rcx, qword ptr [rbp - 0x48]
    rcx = v5364;

    // 0x14249a327: imul rax, rcx
    rax = t449;

    // 0x14249a335: imul rdx, rcx
    rdx = t450;

    // 0x14249a343: add rcx, rdx
    rcx = t451;

    // 0x14249a346: imul rcx, qword ptr [rbp - 0x58]
    rcx = v12274;

    // 0x14249a34b: sub rdx, rcx
    rdx = t452;

    // 0x14249a358: add rsi, rdx
    rsi = t453;

    // 0x14249a35b: imul rsi, rdi
    rsi = t454;

    // 0x14249a35f: sub rdx, rsi
    rdx = t455;

    // 0x14249a36c: add rdi, rdx
    rdi = t456;

    // 0x14249a373: sub rdx, rdi
    rdx = v12308;

    // 0x14249a380: add r8, rdx
    r8 = t457;

    // 0x14249a387: sub rdx, r8
    rdx = v12330;

    // 0x14249a394: add r9, rdx
    r9 = t458;

    // 0x14249a39b: sub rdx, r9
    rdx = v12352;

    // 0x14249a3a8: add r10, rdx
    r10 = t459;

    // 0x14249a3af: add rax, qword ptr [rbp - 0xb8]
    rax = t460;

    // 0x14249a3b6: add rax, rcx
    rax = t461;

    // 0x14249a3b9: add rax, rsi
    rax = t462;

    // 0x14249a3bc: add rax, rdi
    rax = v12412;

    // 0x14249a3bf: add rax, r8
    rax = v12420;

    // 0x14249a3c2: add rax, r9
    rax = v12428;

    // 0x14249a3c5: add rax, r10
    rax = v12436;

    // 0x14249a3d2: add rcx, rax
    rcx = t463;

    // 0x14249a3d5: add rcx, r15
    rcx = t464;

    // 0x14249a3df: pop rbp
    rbp = v2057;

    // 0x14048d4c6: mov rsp, r12
    rsp = v11778;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v11793;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v11806;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v11819;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v11832;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v11858;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v11871;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v11884;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v11897;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = v11910;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v11923;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v11151;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v11283;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v12092;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14010e4f9: mov rsi, r8
    rsi = v12502;

    // 0x14010e4fc: mov rax, rcx
    rax = v12496;

    // 0x14010e4ff: movabs r8, 0xa54ed725191fd339
    r8 = 0xa54ed725191fd339;

    // 0x14010e509: movabs r9, 0xff51afd7ed558ccd
    r9 = 0xff51afd7ed558ccd;

    // 0x14010e513: mov r10, rdx
    r10 = v12552;

    // 0x14010e516: imul r10, r9
    r10 = t465;

    // 0x14010e51a: mov rbx, r10
    rbx = v12640;

    // 0x14010e51d: shr rbx, 0x20
    rbx = t466;

    // 0x14010e521: mov rcx, r10
    rcx = v12640;

    // 0x14010e524: shr rcx, 0x3c
    rcx = t467;

    // 0x14010e528: shr rbx, cl
    rbx = t468;

    // 0x14010e52b: xor rbx, r10
    rbx = t469;

    // 0x14010e52e: imul rbx, r9
    rbx = t470;

    // 0x14010e532: xor rbx, rdx
    rbx = t471;

    // 0x14010e538: mov r14, qword ptr gs:[0x188]
    r14 = 0x0;

    // 0x14010e54b: imul rax, rbx
    rax = t472;

    // 0x14010e559: xor rdi, rdx
    rdi = t473;

    // 0x14010e55c: xor rdi, rax
    rdi = t474;

    // 0x14010e55f: imul rbx, r8
    rbx = t475;

    // 0x14010e56a: sub rax, rbx
    rax = t476;

    // 0x14010e56d: mov rcx, rdi
    rcx = v12715;

    // 0x14010e570: call rax
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t477;
    *(uint8_t*)0x7fff001fee4e = t478;
    *(uint8_t*)0x7fff001fee4d = t479;
    *(uint8_t*)0x7fff001fee4c = t480;
    *(uint8_t*)0x7fff001fee4b = t481;
    *(uint8_t*)0x7fff001fee4a = t482;
    *(uint8_t*)0x7fff001fee49 = t483;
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
    *(uint8_t*)0x7fff001fee77 = t484;
    *(uint8_t*)0x7fff001fee76 = t485;
    *(uint8_t*)0x7fff001fee75 = t486;
    *(uint8_t*)0x7fff001fee74 = t487;
    *(uint8_t*)0x7fff001fee73 = t488;
    *(uint8_t*)0x7fff001fee72 = t489;
    *(uint8_t*)0x7fff001fee71 = t490;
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
    *(uint8_t*)0x7fff001fee97 = t491;
    *(uint8_t*)0x7fff001fee96 = t492;
    *(uint8_t*)0x7fff001fee95 = t493;
    *(uint8_t*)0x7fff001fee94 = t494;
    *(uint8_t*)0x7fff001fee93 = t495;
    *(uint8_t*)0x7fff001fee92 = t496;
    *(uint8_t*)0x7fff001fee91 = t497;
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
    *(uint8_t*)0x7fff001feecf = t498;
    *(uint8_t*)0x7fff001feece = t499;
    *(uint8_t*)0x7fff001feecd = t500;
    *(uint8_t*)0x7fff001feecc = t501;
    *(uint8_t*)0x7fff001feecb = t502;
    *(uint8_t*)0x7fff001feeca = t503;
    *(uint8_t*)0x7fff001feec9 = t504;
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
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t505;
    *(uint8_t*)0x7fff001fee26 = t506;
    *(uint8_t*)0x7fff001fee25 = t507;
    *(uint8_t*)0x7fff001fee24 = t508;
    *(uint8_t*)0x7fff001fee23 = t509;
    *(uint8_t*)0x7fff001fee22 = t510;
    *(uint8_t*)0x7fff001fee21 = t511;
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
    *(uint8_t*)0x7fff001fef2f = t512;
    *(uint8_t*)0x7fff001fef2e = t513;
    *(uint8_t*)0x7fff001fef2d = t514;
    *(uint8_t*)0x7fff001fef2c = t515;
    *(uint8_t*)0x7fff001fef2b = t516;
    *(uint8_t*)0x7fff001fef2a = t517;
    *(uint8_t*)0x7fff001fef29 = t518;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t519;
    *(uint8_t*)0x7fff001fef3e = t520;
    *(uint8_t*)0x7fff001fef3d = t521;
    *(uint8_t*)0x7fff001fef3c = t522;
    *(uint8_t*)0x7fff001fef3b = t523;
    *(uint8_t*)0x7fff001fef3a = t524;
    *(uint8_t*)0x7fff001fef39 = t525;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t526;
    *(uint8_t*)0x7fff001fef46 = t527;
    *(uint8_t*)0x7fff001fef45 = t528;
    *(uint8_t*)0x7fff001fef44 = t529;
    *(uint8_t*)0x7fff001fef43 = t530;
    *(uint8_t*)0x7fff001fef42 = t531;
    *(uint8_t*)0x7fff001fef41 = t532;
    *(uint64_t*)0x7fff001fef40 = v2055;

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
    *(uint8_t*)0x7fff001fef67 = t533;
    *(uint8_t*)0x7fff001fef66 = t534;
    *(uint8_t*)0x7fff001fef65 = t535;
    *(uint8_t*)0x7fff001fef64 = t536;
    *(uint8_t*)0x7fff001fef63 = t537;
    *(uint8_t*)0x7fff001fef62 = t538;
    *(uint8_t*)0x7fff001fef61 = t539;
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
    *(uint8_t*)0x7fff001fef97 = t540;
    *(uint8_t*)0x7fff001fef96 = t541;
    *(uint8_t*)0x7fff001fef95 = t542;
    *(uint8_t*)0x7fff001fef94 = t543;
    *(uint8_t*)0x7fff001fef93 = t544;
    *(uint8_t*)0x7fff001fef92 = t545;
    *(uint8_t*)0x7fff001fef91 = t546;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t547;
    *(uint8_t*)0x7fff001fef9e = t548;
    *(uint8_t*)0x7fff001fef9d = t549;
    *(uint8_t*)0x7fff001fef9c = t550;
    *(uint8_t*)0x7fff001fef9b = t551;
    *(uint8_t*)0x7fff001fef9a = t552;
    *(uint8_t*)0x7fff001fef99 = t553;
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
    *(uint8_t*)0x7fff001fefb7 = t554;
    *(uint8_t*)0x7fff001fefb6 = t555;
    *(uint8_t*)0x7fff001fefb5 = t556;
    *(uint8_t*)0x7fff001fefb4 = t557;
    *(uint8_t*)0x7fff001fefb3 = t558;
    *(uint8_t*)0x7fff001fefb2 = t559;
    *(uint8_t*)0x7fff001fefb1 = t560;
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

    // 0x140478d7b: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1429596ae: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1429596bf: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14249856d: push rbp
    *(uint8_t*)0x7fff001fee37 = t533;
    *(uint8_t*)0x7fff001fee36 = t534;
    *(uint8_t*)0x7fff001fee35 = t535;
    *(uint8_t*)0x7fff001fee34 = t536;
    *(uint8_t*)0x7fff001fee33 = t537;
    *(uint8_t*)0x7fff001fee32 = t538;
    *(uint8_t*)0x7fff001fee31 = t539;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x142498580: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v2792;

    // 0x14249858e: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x414e97c5ccb4d79;

    // 0x142498591: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x1424985a1: cmp rcx, rax
    *(bytes<0>*)<sym> = 0xe1367be94ff5732b;

    // 0x1424985a7: mov dword ptr [rbp - 0xf0], edx
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint8_t*)0x7fff001fed40 = 0x1;
    *(uint32_t*)0x7fff001fed40 = 0x1;

    // 0x1424985b9: cmp rcx, rax
    *(bytes<0>*)<sym> = 0xe1367be94ff5732c;

    // 0x1424985bf: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v2862;

    // 0x1424985d0: cmp rcx, rax
    *(bytes<0>*)<sym> = 0xbc64710b315f9e2c;

    // 0x1424985e4: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x414e97c5ccb4d7a;

    // 0x142498621: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0x64;
    *(uint8_t*)0x7fff001fed2e = 0x6d;
    *(uint8_t*)0x7fff001fed2d = 0x81;
    *(uint8_t*)0x7fff001fed2c = 0x74;
    *(uint8_t*)0x7fff001fed2b = 0xeb;
    *(uint8_t*)0x7fff001fed2a = 0x34;
    *(uint8_t*)0x7fff001fed29 = 0xc;
    *(uint64_t*)0x7fff001fed28 = v2954;

    // 0x142498637: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = t561;
    *(uint8_t*)0x7fff001fedce = t562;
    *(uint8_t*)0x7fff001fedcd = t563;
    *(uint8_t*)0x7fff001fedcc = t564;
    *(uint8_t*)0x7fff001fedcb = t565;
    *(uint8_t*)0x7fff001fedca = t566;
    *(uint8_t*)0x7fff001fedc9 = t567;
    *(uint64_t*)0x7fff001fedc8 = v2987;

    // 0x142498649: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t568;
    *(uint8_t*)0x7fff001fed56 = t569;
    *(uint8_t*)0x7fff001fed55 = t570;
    *(uint8_t*)0x7fff001fed54 = t571;
    *(uint8_t*)0x7fff001fed53 = t572;
    *(uint8_t*)0x7fff001fed52 = t573;
    *(uint8_t*)0x7fff001fed51 = t574;
    *(uint64_t*)0x7fff001fed50 = v3002;

    // 0x142498655: mov qword ptr [rbp - 0xa8], rcx
    *(uint64_t*)0x7fff001fed88 = v3015;

    // 0x142498661: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t575;
    *(uint8_t*)0x7fff001fee26 = t576;
    *(uint8_t*)0x7fff001fee25 = t577;
    *(uint8_t*)0x7fff001fee24 = t578;
    *(uint8_t*)0x7fff001fee23 = t579;
    *(uint8_t*)0x7fff001fee22 = t580;
    *(uint8_t*)0x7fff001fee21 = t581;
    *(uint64_t*)0x7fff001fee20 = v3028;

    // 0x14249866d: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t582;
    *(uint8_t*)0x7fff001fed4e = t583;
    *(uint8_t*)0x7fff001fed4d = t584;
    *(uint8_t*)0x7fff001fed4c = t585;
    *(uint8_t*)0x7fff001fed4b = t586;
    *(uint8_t*)0x7fff001fed4a = t587;
    *(uint8_t*)0x7fff001fed49 = t588;
    *(uint64_t*)0x7fff001fed48 = v3041;

    // 0x14249867c: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x1;
    *(uint8_t*)0x7fff001fed7b = 0x40;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x3d;
    *(uint64_t*)0x7fff001fed78 = v3054;

    // 0x14249868b: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t589;
    *(uint8_t*)0x7fff001fed96 = t590;
    *(uint8_t*)0x7fff001fed95 = t591;
    *(uint8_t*)0x7fff001fed94 = t592;
    *(uint8_t*)0x7fff001fed93 = t593;
    *(uint8_t*)0x7fff001fed92 = t594;
    *(uint8_t*)0x7fff001fed91 = t595;
    *(uint64_t*)0x7fff001fed90 = v3067;

    // 0x14249869a: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v3080;

    // 0x1424986a6: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t596;
    *(uint8_t*)0x7fff001fedae = t597;
    *(uint8_t*)0x7fff001fedad = t598;
    *(uint8_t*)0x7fff001fedac = t599;
    *(uint8_t*)0x7fff001fedab = t600;
    *(uint8_t*)0x7fff001fedaa = t601;
    *(uint8_t*)0x7fff001feda9 = t602;
    *(uint64_t*)0x7fff001feda8 = v3093;

    // 0x1424986b5: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t603;
    *(uint8_t*)0x7fff001fed86 = t604;
    *(uint8_t*)0x7fff001fed85 = t605;
    *(uint8_t*)0x7fff001fed84 = t606;
    *(uint8_t*)0x7fff001fed83 = t607;
    *(uint8_t*)0x7fff001fed82 = t608;
    *(uint8_t*)0x7fff001fed81 = t609;
    *(uint64_t*)0x7fff001fed80 = v3106;

    // 0x1424986c4: mov qword ptr [rbp - 0x1d8], rdx
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x0;
    *(uint8_t*)0x7fff001fec5c = 0x0;
    *(uint8_t*)0x7fff001fec5b = 0x0;
    *(uint8_t*)0x7fff001fec5a = 0x0;
    *(uint8_t*)0x7fff001fec59 = 0x0;
    *(uint64_t*)0x7fff001fec58 = v3119;

    // 0x1424986d3: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = t610;
    *(uint8_t*)0x7fff001feda6 = t611;
    *(uint8_t*)0x7fff001feda5 = t612;
    *(uint8_t*)0x7fff001feda4 = t613;
    *(uint8_t*)0x7fff001feda3 = t614;
    *(uint8_t*)0x7fff001feda2 = t615;
    *(uint8_t*)0x7fff001feda1 = t616;
    *(uint64_t*)0x7fff001feda0 = v3132;

    // 0x1424986e2: mov qword ptr [rbp - 0x1e0], rdx
    *(uint8_t*)0x7fff001fec57 = 0x0;
    *(uint8_t*)0x7fff001fec56 = 0x0;
    *(uint8_t*)0x7fff001fec55 = 0x0;
    *(uint8_t*)0x7fff001fec54 = 0x0;
    *(uint8_t*)0x7fff001fec53 = 0x0;
    *(uint8_t*)0x7fff001fec52 = 0x0;
    *(uint8_t*)0x7fff001fec51 = 0x0;
    *(uint64_t*)0x7fff001fec50 = v3145;

    // 0x1424986f1: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = t617;
    *(uint8_t*)0x7fff001fed3e = t618;
    *(uint8_t*)0x7fff001fed3d = t619;
    *(uint8_t*)0x7fff001fed3c = t620;
    *(uint8_t*)0x7fff001fed3b = t621;
    *(uint8_t*)0x7fff001fed3a = t622;
    *(uint8_t*)0x7fff001fed39 = t623;
    *(uint64_t*)0x7fff001fed38 = v3158;

    // 0x142498700: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = t624;
    *(uint8_t*)0x7fff001fedbe = t625;
    *(uint8_t*)0x7fff001fedbd = t626;
    *(uint8_t*)0x7fff001fedbc = t627;
    *(uint8_t*)0x7fff001fedbb = t628;
    *(uint8_t*)0x7fff001fedba = t629;
    *(uint8_t*)0x7fff001fedb9 = t630;
    *(uint64_t*)0x7fff001fedb8 = v3171;

    // 0x14249870c: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = t631;
    *(uint8_t*)0x7fff001fed36 = t632;
    *(uint8_t*)0x7fff001fed35 = t633;
    *(uint8_t*)0x7fff001fed34 = t634;
    *(uint8_t*)0x7fff001fed33 = t635;
    *(uint8_t*)0x7fff001fed32 = t636;
    *(uint8_t*)0x7fff001fed31 = t637;
    *(uint64_t*)0x7fff001fed30 = v3184;

    // 0x14249872f: mov qword ptr [rbp - 0x1e8], r12
    *(uint8_t*)0x7fff001fec4f = 0x0;
    *(uint8_t*)0x7fff001fec4e = 0x0;
    *(uint8_t*)0x7fff001fec4d = 0x7f;
    *(uint8_t*)0x7fff001fec4c = 0xff;
    *(uint8_t*)0x7fff001fec4b = 0x0;
    *(uint8_t*)0x7fff001fec4a = 0x1f;
    *(uint8_t*)0x7fff001fec49 = 0xee;
    *(uint64_t*)0x7fff001fec48 = v2673;

    // 0x142498736: mov eax, r14d
    *(bytes<0>*)<sym> = t638;

    // 0x142498739: and eax, 0x3ffffffc
    *(bytes<0>*)<sym> = t639;

    // 0x142498741: mov dword ptr [rbp - 0x38], eax
    *(uint8_t*)0x7fff001fedfb = t640;
    *(uint8_t*)0x7fff001fedfa = t641;
    *(uint8_t*)0x7fff001fedf9 = t642;
    *(uint32_t*)0x7fff001fedf8 = v3221;

    // 0x142498744: lea eax, [r10 + r14]
    *(bytes<0>*)<sym> = t638;

    // 0x14249874d: and eax, edx
    *(bytes<0>*)<sym> = t643;

    // 0x14249875d: mov ecx, esi
    *(bytes<0>*)<sym> = t644;

    // 0x14249875f: and ecx, edx
    *(bytes<0>*)<sym> = t645;

    // 0x142498761: mov dword ptr [rbp - 0x80], ecx
    *(uint8_t*)0x7fff001fedb3 = t646;
    *(uint8_t*)0x7fff001fedb2 = t647;
    *(uint8_t*)0x7fff001fedb1 = t648;
    *(uint32_t*)0x7fff001fedb0 = v3272;

    // 0x14249876c: cmp r15d, eax
    *(bytes<0>*)<sym> = t649;

    // 0x142498773: add ebx, edi
    *(bytes<0>*)<sym> = t650;

    // 0x142498775: lea edx, [rbx + rsi]
    *(bytes<0>*)<sym> = t651;

    // 0x142498782: and r15d, r12d
    *(bytes<0>*)<sym> = t652;

    // 0x142498790: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = t653;
    *(uint8_t*)0x7fff001fedde = t654;
    *(uint8_t*)0x7fff001feddd = t655;
    *(uint8_t*)0x7fff001feddc = t656;
    *(uint8_t*)0x7fff001feddb = t657;
    *(uint8_t*)0x7fff001fedda = t658;
    *(uint8_t*)0x7fff001fedd9 = t659;
    *(uint64_t*)0x7fff001fedd8 = v3351;

    // 0x142498797: cmp ecx, r15d
    *(bytes<0>*)<sym> = t660;

    // 0x14249879e: test ebx, 0x3fffffff
    *(bytes<0>*)<sym> = t661;

    // 0x1424987b0: movzx edi, dil
    *(bytes<0>*)<sym> = t662;
    *(bytes<0>*)<sym> = t663;

    // 0x1424987d5: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v2911;

    // 0x1424987e0: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v3472;

    // 0x14249884e: mov qword ptr [rdi + rcx], rax
    *(uint8_t*)0x7fff001fec37 = t664;
    *(uint8_t*)0x7fff001fec36 = t665;
    *(uint8_t*)0x7fff001fec35 = t666;
    *(uint8_t*)0x7fff001fec34 = t667;
    *(uint8_t*)0x7fff001fec33 = t668;
    *(uint8_t*)0x7fff001fec32 = t669;
    *(uint8_t*)0x7fff001fec31 = t670;
    *(uint64_t*)0x7fff001fec30 = v3581;

    // 0x14249887a: mov qword ptr [rdi + rcx], rax
    *(uint8_t*)0x7fff001fec37 = t671;
    *(uint8_t*)0x7fff001fec36 = t672;
    *(uint8_t*)0x7fff001fec35 = t673;
    *(uint8_t*)0x7fff001fec34 = t674;
    *(uint8_t*)0x7fff001fec33 = t675;
    *(uint8_t*)0x7fff001fec32 = t676;
    *(uint8_t*)0x7fff001fec31 = t677;
    *(uint64_t*)0x7fff001fec30 = v3627;

    // 0x1424988a6: mov qword ptr [rcx + rbx], rax
    *(uint8_t*)0x7fff001fec37 = t678;
    *(uint8_t*)0x7fff001fec36 = t679;
    *(uint8_t*)0x7fff001fec35 = t680;
    *(uint8_t*)0x7fff001fec34 = t681;
    *(uint8_t*)0x7fff001fec33 = t682;
    *(uint8_t*)0x7fff001fec32 = t683;
    *(uint8_t*)0x7fff001fec31 = t684;
    *(uint64_t*)0x7fff001fec30 = v3671;

    // 0x1424988ba: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v3551;

    // 0x1424988d6: mov qword ptr [rcx + rbx], rax
    *(uint64_t*)0x7fff001fec30 = v3726;

    // 0x142498902: mov qword ptr [rcx + rbx], rax
    *(uint8_t*)0x7fff001fec37 = t685;
    *(uint8_t*)0x7fff001fec36 = t686;
    *(uint8_t*)0x7fff001fec35 = t687;
    *(uint8_t*)0x7fff001fec34 = t688;
    *(uint8_t*)0x7fff001fec33 = t689;
    *(uint8_t*)0x7fff001fec32 = t690;
    *(uint8_t*)0x7fff001fec31 = t691;
    *(uint64_t*)0x7fff001fec30 = v3770;

    // 0x14249892b: mov qword ptr [rcx + rbx], rax
    *(uint8_t*)0x7fff001fec37 = t692;
    *(uint8_t*)0x7fff001fec36 = t693;
    *(uint8_t*)0x7fff001fec35 = t694;
    *(uint8_t*)0x7fff001fec34 = t695;
    *(uint8_t*)0x7fff001fec33 = t696;
    *(uint8_t*)0x7fff001fec32 = t697;
    *(uint8_t*)0x7fff001fec31 = t698;
    *(uint64_t*)0x7fff001fec30 = v3814;

    // 0x142498957: mov qword ptr [rcx + rbx], rax
    *(uint8_t*)0x7fff001fec37 = t699;
    *(uint8_t*)0x7fff001fec36 = t700;
    *(uint8_t*)0x7fff001fec35 = t701;
    *(uint8_t*)0x7fff001fec34 = t702;
    *(uint8_t*)0x7fff001fec33 = t703;
    *(uint8_t*)0x7fff001fec32 = t704;
    *(uint8_t*)0x7fff001fec31 = t705;
    *(uint64_t*)0x7fff001fec30 = v3858;

    // 0x142498983: mov qword ptr [rcx + rbx], rax
    *(uint8_t*)0x7fff001fec37 = t706;
    *(uint8_t*)0x7fff001fec36 = t707;
    *(uint8_t*)0x7fff001fec35 = t708;
    *(uint8_t*)0x7fff001fec34 = t709;
    *(uint8_t*)0x7fff001fec33 = t710;
    *(uint8_t*)0x7fff001fec32 = t711;
    *(uint8_t*)0x7fff001fec31 = t712;
    *(uint64_t*)0x7fff001fec30 = v3902;

    // 0x1424989c9: mov qword ptr [rbp - 0x40], r13
    *(uint64_t*)0x7fff001fedf0 = v2913;

    // 0x1424989d3: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v3997;

    // 0x142498a26: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v4088;

    // 0x142498a2a: mov qword ptr [rbp - 0x28], r11
    *(uint64_t*)0x7fff001fee08 = v2892;

    // 0x142498a2e: lea r13d, [r8 + r14]
    *(bytes<0>*)<sym> = t638;

    // 0x142498a37: and r13d, ebx
    *(bytes<0>*)<sym> = t713;

    // 0x142498a43: cmp dword ptr [rbp - 0x38], r13d
    *(bytes<0>*)<sym> = t714;

    // 0x142498a4d: mov qword ptr [r9 + rdx], rcx
    *(uint64_t*)0x7fff001fec30 = v4029;

    // 0x142498a51: add edi, eax
    *(bytes<0>*)<sym> = t715;

    // 0x142498a53: add esi, edi
    *(bytes<0>*)<sym> = t716;

    // 0x142498a66: and ecx, ebx
    *(bytes<0>*)<sym> = t717;

    // 0x142498a68: cmp dword ptr [rbp - 0x80], ecx
    *(bytes<0>*)<sym> = t718;

    // 0x142498a6e: test edi, 0x3fffffff
    *(bytes<0>*)<sym> = t719;

    // 0x142498a7e: movzx eax, al
    *(bytes<0>*)<sym> = t720;
    *(bytes<0>*)<sym> = t721;

    // 0x142498aa3: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t722;
    *(uint8_t*)0x7fff001fedfe = t723;
    *(uint8_t*)0x7fff001fedfd = t724;
    *(uint8_t*)0x7fff001fedfc = t725;
    *(uint8_t*)0x7fff001fedfb = t726;
    *(uint8_t*)0x7fff001fedfa = t727;
    *(uint8_t*)0x7fff001fedf9 = t728;
    *(uint64_t*)0x7fff001fedf8 = v4301;

    // 0x142498acd: imul r11d, dword ptr [rbp - 0x100], 0x67ec80a9
    *(bytes<0>*)<sym> = t729;

    // 0x142498af2: mov qword ptr [rbp - 0xd8], rsi
    *(uint64_t*)0x7fff001fed58 = v4399;

    // 0x142498b02: and r12d, r8d
    *(bytes<0>*)<sym> = t730;

    // 0x142498b05: and ebx, r8d
    *(bytes<0>*)<sym> = t730;

    // 0x142498b08: and ecx, r8d
    *(bytes<0>*)<sym> = t730;

    // 0x142498b14: mov qword ptr [rbp - 0x1d0], r11
    *(uint8_t*)0x7fff001fec67 = t731;
    *(uint8_t*)0x7fff001fec66 = t732;
    *(uint8_t*)0x7fff001fec65 = t733;
    *(uint8_t*)0x7fff001fec64 = t734;
    *(uint8_t*)0x7fff001fec63 = t735;
    *(uint8_t*)0x7fff001fec62 = t736;
    *(uint8_t*)0x7fff001fec61 = t737;
    *(uint64_t*)0x7fff001fec60 = v4364;

    // 0x142498b1b: shr esi, 0xe
    *(bytes<0>*)<sym> = t738;

    // 0x142498b21: and esi, r8d
    *(bytes<0>*)<sym> = t739;

    // 0x142498b2d: cmp r12w, bx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142498b38: cmp cx, bx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142498b44: and ebx, r8d
    *(bytes<0>*)<sym> = t739;

    // 0x142498b4c: and r8d, edx
    *(bytes<0>*)<sym> = t740;

    // 0x142498b4f: shl edx, 0xe
    *(bytes<0>*)<sym> = t741;

    // 0x142498b52: or edx, ecx
    *(bytes<0>*)<sym> = t742;

    // 0x142498b5b: shr ecx, 0x1c
    *(bytes<0>*)<sym> = t743;

    // 0x142498b62: cmp si, bx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142498b6c: test edi, 0x3fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142498b7c: cmp r8w, bx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142498b88: test eax, 0x3fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142498ba2: movzx eax, cl
    *(bytes<0>*)<sym> = t744;
    *(bytes<0>*)<sym> = t745;

    // 0x142498ba5: shl eax, 0x1c
    *(bytes<0>*)<sym> = t746;

    // 0x142498ba8: and edx, 0xfffffff
    *(bytes<0>*)<sym> = t747;

    // 0x142498bae: or edx, eax
    *(bytes<0>*)<sym> = t748;

    // 0x142498bb8: sub eax, edx
    *(bytes<0>*)<sym> = t749;

    // 0x142498bba: add eax, 0x25a51fb3
    *(bytes<0>*)<sym> = t750;

    // 0x142498bd8: mov qword ptr [rbp - 0x58], rsi
    *(uint64_t*)0x7fff001fedd8 = v4802;

    // 0x142498be9: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v4822;

    // 0x142498c2b: mov qword ptr [rdx + r14], rcx
    *(uint64_t*)0x7fff001fec30 = v4893;

    // 0x142498c3d: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v4912;

    // 0x142498cdd: mov qword ptr [rbp - 0xd0], rcx
    *(uint64_t*)0x7fff001fed60 = v5091;

    // 0x142498cee: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = t751;
    *(uint8_t*)0x7fff001fed6e = t752;
    *(uint8_t*)0x7fff001fed6d = t753;
    *(uint8_t*)0x7fff001fed6c = t754;
    *(uint8_t*)0x7fff001fed6b = t755;
    *(uint8_t*)0x7fff001fed6a = t756;
    *(uint8_t*)0x7fff001fed69 = t757;
    *(uint64_t*)0x7fff001fed68 = v4960;

    // 0x142498d1e: mov dword ptr [r13 + rcx], eax
    *(uint8_t*)0x7fff001fec33 = t758;
    *(uint8_t*)0x7fff001fec32 = t759;
    *(uint8_t*)0x7fff001fec31 = t760;
    *(uint32_t*)0x7fff001fec30 = v4749;

    // 0x142498d2d: mov qword ptr [rbp - 0x98], r11
    *(uint8_t*)0x7fff001fed9f = t761;
    *(uint8_t*)0x7fff001fed9e = t762;
    *(uint8_t*)0x7fff001fed9d = t763;
    *(uint8_t*)0x7fff001fed9c = t764;
    *(uint8_t*)0x7fff001fed9b = t765;
    *(uint8_t*)0x7fff001fed9a = t766;
    *(uint8_t*)0x7fff001fed99 = t767;
    *(uint64_t*)0x7fff001fed98 = v5053;

    // 0x142498d46: mov qword ptr [rbp - 0x1c0], rax
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint64_t*)0x7fff001fec70 = v5219;

    // 0x142498d8d: cmp rbx, rcx
    *(bytes<0>*)<sym> = t768;

    // 0x142498d9e: movdqu xmmword ptr [r15 + r14], xmm0
    *(uint8_t*)0x7fff001fec3f = 0x0;
    *(uint8_t*)0x7fff001fec3e = 0x0;
    *(uint8_t*)0x7fff001fec3d = 0x0;
    *(uint8_t*)0x7fff001fec3c = 0x0;
    *(uint8_t*)0x7fff001fec3b = 0x0;
    *(uint8_t*)0x7fff001fec3a = 0x0;
    *(uint8_t*)0x7fff001fec39 = 0x0;
    *(uint8_t*)0x7fff001fec38 = 0x0;
    *(uint128_t*)0x7fff001fec30 = 0xa0e387f411bf96e8;

    // 0x142498da8: mov qword ptr [rbp - 0x1b0], rdi
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v5346;

    // 0x142498db9: and r11d, eax
    *(bytes<0>*)<sym> = t769;

    // 0x142498dd3: mov qword ptr [rbp - 0x18], r15
    *(uint64_t*)0x7fff001fee18 = v5379;

    // 0x142498e1a: mov qword ptr [rbp - 0xc0], r10
    *(uint64_t*)0x7fff001fed70 = v5465;

    // 0x142498e6d: mov qword ptr [rsi + rcx], rdi
    *(uint64_t*)0x7fff001fec30 = v5521;

    // 0x142498e7e: mov qword ptr [rbp - 0x1c8], rsi
    *(uint8_t*)0x7fff001fec6f = 0x85;
    *(uint8_t*)0x7fff001fec6e = 0x86;
    *(uint8_t*)0x7fff001fec6d = 0xe0;
    *(uint8_t*)0x7fff001fec6c = 0x86;
    *(uint8_t*)0x7fff001fec6b = 0x3c;
    *(uint8_t*)0x7fff001fec6a = 0xff;
    *(uint8_t*)0x7fff001fec69 = 0xc9;
    *(uint64_t*)0x7fff001fec68 = v5560;

    // 0x142498e99: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0xa3;
    *(uint8_t*)0x7fff001fed5e = 0xb7;
    *(uint8_t*)0x7fff001fed5d = 0x93;
    *(uint8_t*)0x7fff001fed5c = 0xb0;
    *(uint8_t*)0x7fff001fed5b = 0x6b;
    *(uint8_t*)0x7fff001fed5a = 0xd5;
    *(uint8_t*)0x7fff001fed59 = 0xec;
    *(uint64_t*)0x7fff001fed58 = v5590;

    // 0x142498f0e: mov qword ptr [rbp - 0x198], r14
    *(uint8_t*)0x7fff001fec9f = 0xf0;
    *(uint8_t*)0x7fff001fec9e = 0x6b;
    *(uint8_t*)0x7fff001fec9d = 0xda;
    *(uint8_t*)0x7fff001fec9c = 0x99;
    *(uint8_t*)0x7fff001fec9b = 0x28;
    *(uint8_t*)0x7fff001fec9a = 0x1a;
    *(uint8_t*)0x7fff001fec99 = 0xa0;
    *(uint64_t*)0x7fff001fec98 = v5708;

    // 0x142498f37: mov qword ptr [rbp - 0x1a0], r9
    *(uint8_t*)0x7fff001fec97 = 0x5c;
    *(uint8_t*)0x7fff001fec96 = 0x49;
    *(uint8_t*)0x7fff001fec95 = 0x63;
    *(uint8_t*)0x7fff001fec94 = 0xd0;
    *(uint8_t*)0x7fff001fec93 = 0x5d;
    *(uint8_t*)0x7fff001fec92 = 0xcd;
    *(uint8_t*)0x7fff001fec91 = 0xeb;
    *(uint64_t*)0x7fff001fec90 = v5767;

    // 0x142498f45: mov qword ptr [rdi + r9], r10
    *(uint8_t*)0x7fff001fec37 = 0x5c;
    *(uint8_t*)0x7fff001fec36 = 0x49;
    *(uint8_t*)0x7fff001fec35 = 0x63;
    *(uint8_t*)0x7fff001fec34 = 0xd0;
    *(uint8_t*)0x7fff001fec33 = 0x5d;
    *(uint8_t*)0x7fff001fec32 = 0xcd;
    *(uint8_t*)0x7fff001fec31 = 0xeb;
    *(uint64_t*)0x7fff001fec30 = v5786;

    // 0x142498f5d: mov qword ptr [rbp - 0x1b8], rdi
    *(uint8_t*)0x7fff001fec7f = 0x5c;
    *(uint8_t*)0x7fff001fec7e = 0x49;
    *(uint8_t*)0x7fff001fec7d = 0x63;
    *(uint8_t*)0x7fff001fec7c = 0xd0;
    *(uint8_t*)0x7fff001fec7b = 0x5d;
    *(uint8_t*)0x7fff001fec7a = 0xcd;
    *(uint8_t*)0x7fff001fec79 = 0xeb;
    *(uint64_t*)0x7fff001fec78 = v5807;

    // 0x142498f6a: cmp eax, 0x10
    *(bytes<0>*)<sym> = 0x1dcdebf4;

    // 0x142498f84: test edx, 0x3fffffff
    *(bytes<0>*)<sym> = 0x31258f41;

    // 0x142498ff1: cmp eax, edx
    *(bytes<0>*)<sym> = 0x10;

    // 0x142499006: cmp edx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x142499046: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = 0xd4;

    // 0x142499084: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v6279;

    // 0x1424990c3: mov qword ptr [rbp - 0x48], r11
    *(uint8_t*)0x7fff001fedef = t770;
    *(uint8_t*)0x7fff001fedee = t771;
    *(uint8_t*)0x7fff001feded = t772;
    *(uint8_t*)0x7fff001fedec = t773;
    *(uint8_t*)0x7fff001fedeb = t774;
    *(uint8_t*)0x7fff001fedea = t775;
    *(uint8_t*)0x7fff001fede9 = t776;
    *(uint64_t*)0x7fff001fede8 = v5364;

    // 0x1424991d9: mov qword ptr [rbp - 0x38], r8
    *(uint64_t*)0x7fff001fedf8 = v6550;

    // 0x14249920b: mov qword ptr [rbp - 0x180], rcx
    *(uint8_t*)0x7fff001fecb7 = 0xd4;
    *(uint8_t*)0x7fff001fecb6 = 0x93;
    *(uint8_t*)0x7fff001fecb5 = 0x37;
    *(uint8_t*)0x7fff001fecb4 = 0x53;
    *(uint8_t*)0x7fff001fecb3 = 0xeb;
    *(uint8_t*)0x7fff001fecb2 = 0x51;
    *(uint8_t*)0x7fff001fecb1 = 0xa4;
    *(uint64_t*)0x7fff001fecb0 = v6714;

    // 0x142499229: mov qword ptr [rbp - 0x190], rcx
    *(uint8_t*)0x7fff001feca7 = 0x21;
    *(uint8_t*)0x7fff001feca6 = 0x2b;
    *(uint8_t*)0x7fff001feca5 = 0xb5;
    *(uint8_t*)0x7fff001feca4 = 0xa5;
    *(uint8_t*)0x7fff001feca3 = 0x49;
    *(uint8_t*)0x7fff001feca2 = 0xbe;
    *(uint8_t*)0x7fff001feca1 = 0x89;
    *(uint64_t*)0x7fff001feca0 = v6754;

    // 0x14249928b: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = 0x87;
    *(uint8_t*)0x7fff001fecbe = 0xf8;
    *(uint8_t*)0x7fff001fecbd = 0xc2;
    *(uint8_t*)0x7fff001fecbc = 0x26;
    *(uint8_t*)0x7fff001fecbb = 0x9b;
    *(uint8_t*)0x7fff001fecba = 0xab;
    *(uint8_t*)0x7fff001fecb9 = 0x13;
    *(uint64_t*)0x7fff001fecb8 = v6882;

    // 0x14249929f: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v6904;

    // 0x1424992e2: mov qword ptr [rbp - 0x1a8], r8
    *(uint8_t*)0x7fff001fec8f = t777;
    *(uint8_t*)0x7fff001fec8e = t778;
    *(uint8_t*)0x7fff001fec8d = t779;
    *(uint8_t*)0x7fff001fec8c = t780;
    *(uint8_t*)0x7fff001fec8b = t781;
    *(uint8_t*)0x7fff001fec8a = t782;
    *(uint8_t*)0x7fff001fec89 = t783;
    *(uint64_t*)0x7fff001fec88 = v7003;

    // 0x1424993c4: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x1;
    *(uint8_t*)0x7fff001fed6b = 0x40;
    *(uint8_t*)0x7fff001fed6a = 0x10;
    *(uint8_t*)0x7fff001fed69 = 0xe4;
    *(uint64_t*)0x7fff001fed68 = v7245;

    // 0x14249947d: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = t784;
    *(uint8_t*)0x7fff001fecd6 = t785;
    *(uint8_t*)0x7fff001fecd5 = t786;
    *(uint8_t*)0x7fff001fecd4 = t787;
    *(uint8_t*)0x7fff001fecd3 = t788;
    *(uint8_t*)0x7fff001fecd2 = t789;
    *(uint8_t*)0x7fff001fecd1 = t790;
    *(uint64_t*)0x7fff001fecd0 = v7447;

    // 0x14249949e: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = t791;
    *(uint8_t*)0x7fff001fecde = t792;
    *(uint8_t*)0x7fff001fecdd = t793;
    *(uint8_t*)0x7fff001fecdc = t794;
    *(uint8_t*)0x7fff001fecdb = t795;
    *(uint8_t*)0x7fff001fecda = t796;
    *(uint8_t*)0x7fff001fecd9 = t797;
    *(uint64_t*)0x7fff001fecd8 = v7487;

    // 0x1424994a9: mov qword ptr [rbp - 0x170], r11
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v7507;

    // 0x1424994bb: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v7528;

    // 0x14249951e: mov qword ptr [rbp - 0x150], r9
    *(uint8_t*)0x7fff001fece7 = t798;
    *(uint8_t*)0x7fff001fece6 = t799;
    *(uint8_t*)0x7fff001fece5 = t800;
    *(uint8_t*)0x7fff001fece4 = t801;
    *(uint8_t*)0x7fff001fece3 = t802;
    *(uint8_t*)0x7fff001fece2 = t803;
    *(uint8_t*)0x7fff001fece1 = t804;
    *(uint64_t*)0x7fff001fece0 = v7647;

    // 0x142499529: movzx edi, dil
    *(bytes<0>*)<sym> = t805;
    *(bytes<0>*)<sym> = t806;

    // 0x142499552: and r8d, edi
    *(bytes<0>*)<sym> = t807;

    // 0x142499555: mov qword ptr [rbp - 0x98], r8
    *(uint8_t*)0x7fff001fed9f = t808;
    *(uint8_t*)0x7fff001fed9e = t809;
    *(uint8_t*)0x7fff001fed9d = t810;
    *(uint8_t*)0x7fff001fed9c = t811;
    *(uint8_t*)0x7fff001fed9b = t812;
    *(uint8_t*)0x7fff001fed9a = t813;
    *(uint8_t*)0x7fff001fed99 = t814;
    *(uint64_t*)0x7fff001fed98 = v7712;

    // 0x142499566: mov qword ptr [rbp - 0x188], r11
    *(uint8_t*)0x7fff001fecaf = t815;
    *(uint8_t*)0x7fff001fecae = t816;
    *(uint8_t*)0x7fff001fecad = t817;
    *(uint8_t*)0x7fff001fecac = t818;
    *(uint8_t*)0x7fff001fecab = t819;
    *(uint8_t*)0x7fff001fecaa = t820;
    *(uint8_t*)0x7fff001feca9 = t821;
    *(uint64_t*)0x7fff001feca8 = v7741;

    // 0x1424995ef: mov qword ptr [rbp - 0x138], rbx
    *(uint8_t*)0x7fff001fecff = 0x33;
    *(uint8_t*)0x7fff001fecfe = 0x9f;
    *(uint8_t*)0x7fff001fecfd = 0x39;
    *(uint8_t*)0x7fff001fecfc = 0x75;
    *(uint8_t*)0x7fff001fecfb = 0xb3;
    *(uint8_t*)0x7fff001fecfa = 0x3b;
    *(uint8_t*)0x7fff001fecf9 = 0x44;
    *(uint64_t*)0x7fff001fecf8 = v7900;

    // 0x14249963b: mov dword ptr [rbp - 0xec], ecx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint32_t*)0x7fff001fed44 = 0x0;

    // 0x14249967d: mov qword ptr [rbp - 0x130], rsi
    *(uint8_t*)0x7fff001fed07 = 0x2e;
    *(uint8_t*)0x7fff001fed06 = 0xf7;
    *(uint8_t*)0x7fff001fed05 = 0xa6;
    *(uint8_t*)0x7fff001fed04 = 0x16;
    *(uint8_t*)0x7fff001fed03 = 0xd0;
    *(uint8_t*)0x7fff001fed02 = 0xd0;
    *(uint8_t*)0x7fff001fed01 = 0xd;
    *(uint64_t*)0x7fff001fed00 = v8065;

    // 0x14249969b: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v8116;

    // 0x1424996ca: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v8178;

    // 0x1424996d8: mov qword ptr [rbp - 0x168], r8
    *(uint8_t*)0x7fff001feccf = 0x6;
    *(uint8_t*)0x7fff001fecce = 0xec;
    *(uint8_t*)0x7fff001feccd = 0xbc;
    *(uint8_t*)0x7fff001feccc = 0x3e;
    *(uint8_t*)0x7fff001feccb = 0x38;
    *(uint8_t*)0x7fff001fecca = 0x27;
    *(uint8_t*)0x7fff001fecc9 = 0x20;
    *(uint64_t*)0x7fff001fecc8 = v8207;

    // 0x14249981c: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v8571;

    // 0x14249985a: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v8652;

    // 0x142499868: mov qword ptr [rbp - 0x148], rbx
    *(uint8_t*)0x7fff001fecef = t822;
    *(uint8_t*)0x7fff001fecee = t823;
    *(uint8_t*)0x7fff001feced = t824;
    *(uint8_t*)0x7fff001fecec = t825;
    *(uint8_t*)0x7fff001feceb = t826;
    *(uint8_t*)0x7fff001fecea = t827;
    *(uint8_t*)0x7fff001fece9 = t828;
    *(uint64_t*)0x7fff001fece8 = v8683;

    // 0x142499892: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = t829;
    *(uint8_t*)0x7fff001fecf6 = t830;
    *(uint8_t*)0x7fff001fecf5 = t831;
    *(uint8_t*)0x7fff001fecf4 = t832;
    *(uint8_t*)0x7fff001fecf3 = t833;
    *(uint8_t*)0x7fff001fecf2 = t834;
    *(uint8_t*)0x7fff001fecf1 = t835;
    *(uint64_t*)0x7fff001fecf0 = v8749;

    // 0x14249990d: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t836;
    *(uint8_t*)0x7fff001fee0e = t837;
    *(uint8_t*)0x7fff001fee0d = t838;
    *(uint8_t*)0x7fff001fee0c = t839;
    *(uint8_t*)0x7fff001fee0b = t840;
    *(uint8_t*)0x7fff001fee0a = t841;
    *(uint8_t*)0x7fff001fee09 = t842;
    *(uint64_t*)0x7fff001fee08 = v8870;

    // 0x142499958: cmp r10d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x142499961: cmp r12d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1424999ac: test r15d, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1424999bc: cmp r10d, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1424999c8: cmp ecx, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1424999d7: test r8d, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142499a8c: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t843;
    *(uint8_t*)0x7fff001fed76 = t844;
    *(uint8_t*)0x7fff001fed75 = t845;
    *(uint8_t*)0x7fff001fed74 = t846;
    *(uint8_t*)0x7fff001fed73 = t847;
    *(uint8_t*)0x7fff001fed72 = t848;
    *(uint8_t*)0x7fff001fed71 = t849;
    *(uint64_t*)0x7fff001fed70 = v9477;

    // 0x142499a9a: mov eax, r12d
    *(bytes<0>*)<sym> = t850;

    // 0x142499a9d: and eax, 0x1cd5876b
    *(bytes<0>*)<sym> = t851;

    // 0x142499aa2: add eax, eax
    *(bytes<0>*)<sym> = t852;

    // 0x142499aa9: lea ebx, [r12 + rdx]
    *(bytes<0>*)<sym> = t853;

    // 0x142499ab2: and ebx, ecx
    *(bytes<0>*)<sym> = t854;

    // 0x142499ab4: neg eax
    *(bytes<0>*)<sym> = t855;

    // 0x142499ab6: add eax, r12d
    *(bytes<0>*)<sym> = t856;

    // 0x142499ab9: add eax, 0x3cd5876b
    *(bytes<0>*)<sym> = t857;

    // 0x142499abe: and eax, ecx
    *(bytes<0>*)<sym> = t858;

    // 0x142499ace: and ecx, 0x32a91127
    *(bytes<0>*)<sym> = t859;

    // 0x142499ad6: cmp ebx, edx
    *(bytes<0>*)<sym> = t860;

    // 0x142499ade: cmp eax, ebx
    *(bytes<0>*)<sym> = t861;

    // 0x142499ae3: add edi, esi
    *(bytes<0>*)<sym> = t862;

    // 0x142499aeb: lea r10d, [rdi + r9]
    *(bytes<0>*)<sym> = t863;

    // 0x142499af2: sub r10d, ecx
    *(bytes<0>*)<sym> = t864;

    // 0x142499af5: sub r10d, edx
    *(bytes<0>*)<sym> = t865;

    // 0x142499b08: and ebx, r10d
    *(bytes<0>*)<sym> = t866;

    // 0x142499b0b: and r8d, r10d
    *(bytes<0>*)<sym> = t867;

    // 0x142499b1b: test edi, 0x3fffffff
    *(bytes<0>*)<sym> = t868;

    // 0x142499b28: cmp ebx, r9d
    *(bytes<0>*)<sym> = t869;

    // 0x142499b32: add ecx, edx
    *(bytes<0>*)<sym> = t870;

    // 0x142499b34: neg ecx
    *(bytes<0>*)<sym> = t871;

    // 0x142499b36: test ecx, 0x3fffffff
    *(bytes<0>*)<sym> = t872;

    // 0x142499b41: cmp r8d, ebx
    *(bytes<0>*)<sym> = t873;

    // 0x142499b58: movzx ecx, dil
    *(bytes<0>*)<sym> = t874;
    *(bytes<0>*)<sym> = t875;

    // 0x142499b90: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = 0x1a;
    *(uint8_t*)0x7fff001fed16 = 0x1f;
    *(uint8_t*)0x7fff001fed15 = 0xcd;
    *(uint8_t*)0x7fff001fed14 = 0xdd;
    *(uint8_t*)0x7fff001fed13 = 0xb0;
    *(uint8_t*)0x7fff001fed12 = 0x70;
    *(uint8_t*)0x7fff001fed11 = 0xba;
    *(uint64_t*)0x7fff001fed10 = v9863;

    // 0x142499bab: mov qword ptr [rbp - 0x128], rdi
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x7f;
    *(uint8_t*)0x7fff001fed0c = 0xff;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x1f;
    *(uint8_t*)0x7fff001fed09 = 0xf0;
    *(uint64_t*)0x7fff001fed08 = v9893;

    // 0x142499be3: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v9956;

    // 0x142499c0b: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = t876;
    *(uint8_t*)0x7fff001fed56 = t877;
    *(uint8_t*)0x7fff001fed55 = t878;
    *(uint8_t*)0x7fff001fed54 = t879;
    *(uint8_t*)0x7fff001fed53 = t880;
    *(uint8_t*)0x7fff001fed52 = t881;
    *(uint8_t*)0x7fff001fed51 = t882;
    *(uint64_t*)0x7fff001fed50 = v10025;

    // 0x142499c5c: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t883;
    *(uint8_t*)0x7fff001fed8e = t884;
    *(uint8_t*)0x7fff001fed8d = t885;
    *(uint8_t*)0x7fff001fed8c = t886;
    *(uint8_t*)0x7fff001fed8b = t887;
    *(uint8_t*)0x7fff001fed8a = t888;
    *(uint8_t*)0x7fff001fed89 = t889;
    *(uint64_t*)0x7fff001fed88 = v10114;

    // 0x142499cac: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x7f;
    *(uint8_t*)0x7fff001fed64 = 0xff;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x1f;
    *(uint8_t*)0x7fff001fed61 = 0xf0;
    *(uint64_t*)0x7fff001fed60 = v10194;

    // 0x142499cc4: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t890;
    *(uint8_t*)0x7fff001fedce = t891;
    *(uint8_t*)0x7fff001fedcd = t892;
    *(uint8_t*)0x7fff001fedcc = t893;
    *(uint8_t*)0x7fff001fedcb = t894;
    *(uint8_t*)0x7fff001fedca = t895;
    *(uint8_t*)0x7fff001fedc9 = t896;
    *(uint64_t*)0x7fff001fedc8 = v10229;

    // 0x142499cef: cmp r12d, r13d
    *(bytes<0>*)<sym> = 0xddcdebd4;

    // 0x142499cf8: cmp r14d, r12d
    *(bytes<0>*)<sym> = 0x1;

    // 0x142499d20: test r9d, 0x3fffffff
    *(bytes<0>*)<sym> = 0x31258f42;

    // 0x142499d2e: cmp r14d, r8d
    *(bytes<0>*)<sym> = 0x31258f42;

    // 0x142499d3c: test edi, 0x3ffc0001
    *(bytes<0>*)<sym> = 0xed80000;

    // 0x142499d49: cmp r13d, r14d
    *(bytes<0>*)<sym> = 0xced80000;

    // 0x142499db2: mov qword ptr [rbp - 0xa0], r13
    *(uint8_t*)0x7fff001fed97 = t897;
    *(uint8_t*)0x7fff001fed96 = t898;
    *(uint8_t*)0x7fff001fed95 = t899;
    *(uint8_t*)0x7fff001fed94 = t900;
    *(uint8_t*)0x7fff001fed93 = t901;
    *(uint8_t*)0x7fff001fed92 = t902;
    *(uint8_t*)0x7fff001fed91 = t903;
    *(uint64_t*)0x7fff001fed90 = v10574;

    // 0x142499e3e: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = t904;
    *(uint8_t*)0x7fff001fedc6 = t905;
    *(uint8_t*)0x7fff001fedc5 = t906;
    *(uint8_t*)0x7fff001fedc4 = t907;
    *(uint8_t*)0x7fff001fedc3 = t908;
    *(uint8_t*)0x7fff001fedc2 = t909;
    *(uint8_t*)0x7fff001fedc1 = t910;
    *(uint64_t*)0x7fff001fedc0 = v10728;

    // 0x142499e86: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t911;
    *(uint8_t*)0x7fff001fedb6 = t912;
    *(uint8_t*)0x7fff001fedb5 = t913;
    *(uint8_t*)0x7fff001fedb4 = t914;
    *(uint8_t*)0x7fff001fedb3 = t915;
    *(uint8_t*)0x7fff001fedb2 = t916;
    *(uint8_t*)0x7fff001fedb1 = t917;
    *(uint64_t*)0x7fff001fedb0 = v10817;

    // 0x142499eb3: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t918;
    *(uint8_t*)0x7fff001fedae = t919;
    *(uint8_t*)0x7fff001fedad = t920;
    *(uint8_t*)0x7fff001fedac = t921;
    *(uint8_t*)0x7fff001fedab = t922;
    *(uint8_t*)0x7fff001fedaa = t923;
    *(uint8_t*)0x7fff001feda9 = t924;
    *(uint64_t*)0x7fff001feda8 = v10868;

    // 0x142499f22: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v10980;

    // 0x142499f4c: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v11011;

    // 0x142499f93: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v11075;

    // 0x142499fad: movzx r14d, bl
    *(bytes<0>*)<sym> = t925;
    *(bytes<0>*)<sym> = t926;

    // 0x14249a02e: shl eax, cl
    *(bytes<0>*)<sym> = t927;

    // 0x14249a037: xor eax, esi
    *(bytes<0>*)<sym> = t928;

    // 0x14249a046: shr edx, cl
    *(bytes<0>*)<sym> = t929;

    // 0x14249a048: xor edx, eax
    *(bytes<0>*)<sym> = t930;

    // 0x14249a055: shl eax, cl
    *(bytes<0>*)<sym> = t931;

    // 0x14249a057: xor eax, edx
    *(bytes<0>*)<sym> = t932;

    // 0x14249a06a: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t933;
    *(uint8_t*)0x7fff001fedd6 = t934;
    *(uint8_t*)0x7fff001fedd5 = t935;
    *(uint8_t*)0x7fff001fedd4 = t936;
    *(uint8_t*)0x7fff001fedd3 = t937;
    *(uint8_t*)0x7fff001fedd2 = t938;
    *(uint8_t*)0x7fff001fedd1 = t939;
    *(uint64_t*)0x7fff001fedd0 = v11378;

    // 0x14249a07c: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t940;
    *(uint8_t*)0x7fff001feda6 = t941;
    *(uint8_t*)0x7fff001feda5 = t942;
    *(uint8_t*)0x7fff001feda4 = t943;
    *(uint8_t*)0x7fff001feda3 = t944;
    *(uint8_t*)0x7fff001feda2 = t945;
    *(uint8_t*)0x7fff001feda1 = t946;
    *(uint64_t*)0x7fff001feda0 = v11395;

    // 0x14249a08a: mov qword ptr [rbp - 0x38], r10
    *(uint8_t*)0x7fff001fedff = t947;
    *(uint8_t*)0x7fff001fedfe = t948;
    *(uint8_t*)0x7fff001fedfd = t949;
    *(uint8_t*)0x7fff001fedfc = t950;
    *(uint8_t*)0x7fff001fedfb = t951;
    *(uint8_t*)0x7fff001fedfa = t952;
    *(uint8_t*)0x7fff001fedf9 = t953;
    *(uint64_t*)0x7fff001fedf8 = v11412;

    // 0x14249a096: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t954;
    *(uint8_t*)0x7fff001fedbe = t955;
    *(uint8_t*)0x7fff001fedbd = t956;
    *(uint8_t*)0x7fff001fedbc = t957;
    *(uint8_t*)0x7fff001fedbb = t958;
    *(uint8_t*)0x7fff001fedba = t959;
    *(uint8_t*)0x7fff001fedb9 = t960;
    *(uint64_t*)0x7fff001fedb8 = v11435;

    // 0x14249a0a1: mov ecx, r11d
    *(bytes<0>*)<sym> = t961;

    // 0x14249a0a9: and ecx, edx
    *(bytes<0>*)<sym> = t962;

    // 0x14249a0ab: mov eax, r11d
    *(bytes<0>*)<sym> = t961;

    // 0x14249a0ae: and eax, 0x302491d
    *(bytes<0>*)<sym> = t963;

    // 0x14249a0b3: add eax, eax
    *(bytes<0>*)<sym> = t964;

    // 0x14249a0b5: lea r8d, [r11 + 0x702491d]
    *(bytes<0>*)<sym> = t965;

    // 0x14249a0bc: and r8d, edx
    *(bytes<0>*)<sym> = t966;

    // 0x14249a0bf: neg eax
    *(bytes<0>*)<sym> = t967;

    // 0x14249a0c1: lea ebx, [r11 + rax]
    *(bytes<0>*)<sym> = t968;

    // 0x14249a0c5: add ebx, 0x702491d
    *(bytes<0>*)<sym> = t969;

    // 0x14249a0cb: and ebx, edx
    *(bytes<0>*)<sym> = t970;

    // 0x14249a0d4: mov r15d, esi
    *(bytes<0>*)<sym> = t971;

    // 0x14249a0d7: and r15d, edx
    *(bytes<0>*)<sym> = t972;

    // 0x14249a0e1: and edx, 0x30cd1f5
    *(bytes<0>*)<sym> = t973;

    // 0x14249a0ea: cmp ebx, r8d
    *(bytes<0>*)<sym> = t974;

    // 0x14249a106: mov qword ptr [r12 + rax], r13
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x10;
    *(uint8_t*)0x7fff001ff009 = 0xe4;
    *(uint64_t*)0x7fff001ff008 = v11585;

    // 0x14249a10a: cmp r8d, ecx
    *(bytes<0>*)<sym> = t975;

    // 0x14249a10d: adc esi, 0x18668fa
    *(bytes<0>*)<sym> = t976;

    // 0x14249a115: sub ecx, edx
    *(bytes<0>*)<sym> = t977;

    // 0x14249a117: sub ecx, r9d
    *(bytes<0>*)<sym> = t978;

    // 0x14249a129: and r8d, eax
    *(bytes<0>*)<sym> = t979;

    // 0x14249a12c: and esi, eax
    *(bytes<0>*)<sym> = t980;

    // 0x14249a139: and r11d, 0x350
    *(bytes<0>*)<sym> = t981;

    // 0x14249a140: add edx, r9d
    *(bytes<0>*)<sym> = t982;

    // 0x14249a143: neg edx
    *(bytes<0>*)<sym> = t983;

    // 0x14249a147: test edx, 0x7ffffff
    *(bytes<0>*)<sym> = t984;

    // 0x14249a150: and eax, r9d
    *(bytes<0>*)<sym> = t985;

    // 0x14249a155: cmp r8d, esi
    *(bytes<0>*)<sym> = t986;

    // 0x14249a15b: or edx, eax
    *(bytes<0>*)<sym> = t987;

    // 0x14249a15d: or edx, r11d
    *(bytes<0>*)<sym> = t988;

    // 0x14249a160: cmp esi, r15d
    *(bytes<0>*)<sym> = t989;

    // 0x14249a171: mov qword ptr [r12], r15
    *(uint8_t*)0x7fff001fee47 = t990;
    *(uint8_t*)0x7fff001fee46 = t991;
    *(uint8_t*)0x7fff001fee45 = t992;
    *(uint8_t*)0x7fff001fee44 = t993;
    *(uint8_t*)0x7fff001fee43 = t994;
    *(uint8_t*)0x7fff001fee42 = t995;
    *(uint8_t*)0x7fff001fee41 = t996;
    *(uint64_t*)0x7fff001fee40 = v11780;

    // 0x14249a17c: mov qword ptr [r12 + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t997;
    *(uint8_t*)0x7fff001fee4e = t998;
    *(uint8_t*)0x7fff001fee4d = t999;
    *(uint8_t*)0x7fff001fee4c = t1000;
    *(uint8_t*)0x7fff001fee4b = t1001;
    *(uint8_t*)0x7fff001fee4a = t1002;
    *(uint8_t*)0x7fff001fee49 = t1003;
    *(uint64_t*)0x7fff001fee48 = v11793;

    // 0x14249a188: mov qword ptr [r12 + 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = t1004;
    *(uint8_t*)0x7fff001fee76 = t1005;
    *(uint8_t*)0x7fff001fee75 = t1006;
    *(uint8_t*)0x7fff001fee74 = t1007;
    *(uint8_t*)0x7fff001fee73 = t1008;
    *(uint8_t*)0x7fff001fee72 = t1009;
    *(uint8_t*)0x7fff001fee71 = t1010;
    *(uint64_t*)0x7fff001fee70 = v11806;

    // 0x14249a194: mov qword ptr [r12 + 0x48], rsi
    *(uint8_t*)0x7fff001fee8f = t1011;
    *(uint8_t*)0x7fff001fee8e = t1012;
    *(uint8_t*)0x7fff001fee8d = t1013;
    *(uint8_t*)0x7fff001fee8c = t1014;
    *(uint8_t*)0x7fff001fee8b = t1015;
    *(uint8_t*)0x7fff001fee8a = t1016;
    *(uint8_t*)0x7fff001fee89 = t1017;
    *(uint64_t*)0x7fff001fee88 = v11819;

    // 0x14249a19d: mov qword ptr [r12 + 0x88], rsi
    *(uint8_t*)0x7fff001feecf = t1018;
    *(uint8_t*)0x7fff001feece = t1019;
    *(uint8_t*)0x7fff001feecd = t1020;
    *(uint8_t*)0x7fff001feecc = t1021;
    *(uint8_t*)0x7fff001feecb = t1022;
    *(uint8_t*)0x7fff001feeca = t1023;
    *(uint8_t*)0x7fff001feec9 = t1024;
    *(uint64_t*)0x7fff001feec8 = v11832;

    // 0x14249a1ac: mov qword ptr [r12 + 0xa8], rsi
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v11845;

    // 0x14249a1bb: mov qword ptr [r12 + 0xe8], rsi
    *(uint8_t*)0x7fff001fef2f = t1025;
    *(uint8_t*)0x7fff001fef2e = t1026;
    *(uint8_t*)0x7fff001fef2d = t1027;
    *(uint8_t*)0x7fff001fef2c = t1028;
    *(uint8_t*)0x7fff001fef2b = t1029;
    *(uint8_t*)0x7fff001fef2a = t1030;
    *(uint8_t*)0x7fff001fef29 = t1031;
    *(uint64_t*)0x7fff001fef28 = v11858;

    // 0x14249a1c7: mov qword ptr [r12 + 0xf0], rsi
    *(uint8_t*)0x7fff001fef37 = t1032;
    *(uint8_t*)0x7fff001fef36 = t1033;
    *(uint8_t*)0x7fff001fef35 = t1034;
    *(uint8_t*)0x7fff001fef34 = t1035;
    *(uint8_t*)0x7fff001fef33 = t1036;
    *(uint8_t*)0x7fff001fef32 = t1037;
    *(uint8_t*)0x7fff001fef31 = t1038;
    *(uint64_t*)0x7fff001fef30 = v11871;

    // 0x14249a1d3: mov qword ptr [r12 + 0xf8], rsi
    *(uint8_t*)0x7fff001fef3f = t1039;
    *(uint8_t*)0x7fff001fef3e = t1040;
    *(uint8_t*)0x7fff001fef3d = t1041;
    *(uint8_t*)0x7fff001fef3c = t1042;
    *(uint8_t*)0x7fff001fef3b = t1043;
    *(uint8_t*)0x7fff001fef3a = t1044;
    *(uint8_t*)0x7fff001fef39 = t1045;
    *(uint64_t*)0x7fff001fef38 = v11884;

    // 0x14249a1e2: mov qword ptr [r12 + 0x100], rsi
    *(uint8_t*)0x7fff001fef47 = t1046;
    *(uint8_t*)0x7fff001fef46 = t1047;
    *(uint8_t*)0x7fff001fef45 = t1048;
    *(uint8_t*)0x7fff001fef44 = t1049;
    *(uint8_t*)0x7fff001fef43 = t1050;
    *(uint8_t*)0x7fff001fef42 = t1051;
    *(uint8_t*)0x7fff001fef41 = t1052;
    *(uint64_t*)0x7fff001fef40 = v11897;

    // 0x14249a1f1: mov qword ptr [r12 + 0x108], rsi
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v11910;

    // 0x14249a1fd: mov qword ptr [r12 + 0x128], rsi
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v11923;

    // 0x14249a205: mov qword ptr [r12 + 0x150], r14
    *(uint8_t*)0x7fff001fef97 = t1053;
    *(uint8_t*)0x7fff001fef96 = t1054;
    *(uint8_t*)0x7fff001fef95 = t1055;
    *(uint8_t*)0x7fff001fef94 = t1056;
    *(uint8_t*)0x7fff001fef93 = t1057;
    *(uint8_t*)0x7fff001fef92 = t1058;
    *(uint8_t*)0x7fff001fef91 = t1059;
    *(uint64_t*)0x7fff001fef90 = v11151;

    // 0x14249a211: mov qword ptr [r12 + 0x158], rdi
    *(uint8_t*)0x7fff001fef9f = t1060;
    *(uint8_t*)0x7fff001fef9e = t1061;
    *(uint8_t*)0x7fff001fef9d = t1062;
    *(uint8_t*)0x7fff001fef9c = t1063;
    *(uint8_t*)0x7fff001fef9b = t1064;
    *(uint8_t*)0x7fff001fef9a = t1065;
    *(uint8_t*)0x7fff001fef99 = t1066;
    *(uint64_t*)0x7fff001fef98 = v11283;

    // 0x14249a219: sub ecx, edx
    *(bytes<0>*)<sym> = t1067;

    // 0x14249a228: add ecx, 0x1a8
    *(bytes<0>*)<sym> = t1068;

    // 0x14249a277: mov qword ptr [r12 + 0x170], r10
    *(uint8_t*)0x7fff001fefb7 = t1069;
    *(uint8_t*)0x7fff001fefb6 = t1070;
    *(uint8_t*)0x7fff001fefb5 = t1071;
    *(uint8_t*)0x7fff001fefb4 = t1072;
    *(uint8_t*)0x7fff001fefb3 = t1073;
    *(uint8_t*)0x7fff001fefb2 = t1074;
    *(uint8_t*)0x7fff001fefb1 = t1075;
    *(uint64_t*)0x7fff001fefb0 = v12092;

    // 0x14249a311: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t1076;
    *(uint8_t*)0x7fff001fefde = t1077;
    *(uint8_t*)0x7fff001fefdd = t1078;
    *(uint8_t*)0x7fff001fefdc = t1079;
    *(uint8_t*)0x7fff001fefdb = t1080;
    *(uint8_t*)0x7fff001fefda = t1081;
    *(uint8_t*)0x7fff001fefd9 = t1082;
    *(uint64_t*)0x7fff001fefd8 = v12239;

    // 0x14048d4c9: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x48;
    *(uint8_t*)0x7fff001fee39 = 0xd4;
    *(uint64_t*)0x7fff001fee38 = 0x14048d4ce;

    // 0x14048d4d6: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x48;
    *(uint8_t*)0x7fff001feff9 = 0xd4;
    *(uint64_t*)0x7fff001feff8 = 0x14048d4da;

    // 0x14010e4f0: push r14
    *(uint8_t*)0x7fff001feff7 = t1083;
    *(uint8_t*)0x7fff001feff6 = t1084;
    *(uint8_t*)0x7fff001feff5 = t1085;
    *(uint8_t*)0x7fff001feff4 = t1086;
    *(uint8_t*)0x7fff001feff3 = t1087;
    *(uint8_t*)0x7fff001feff2 = t1088;
    *(uint8_t*)0x7fff001feff1 = t1089;
    *(uint64_t*)0x7fff001feff0 = v12508;

    // 0x14010e4f2: push rsi
    *(uint8_t*)0x7fff001fefef = t1090;
    *(uint8_t*)0x7fff001fefee = t1091;
    *(uint8_t*)0x7fff001fefed = t1092;
    *(uint8_t*)0x7fff001fefec = t1093;
    *(uint8_t*)0x7fff001fefeb = t1094;
    *(uint8_t*)0x7fff001fefea = t1095;
    *(uint8_t*)0x7fff001fefe9 = t1096;
    *(uint64_t*)0x7fff001fefe8 = v12516;

    // 0x14010e4f3: push rdi
    *(uint8_t*)0x7fff001fefe7 = t1097;
    *(uint8_t*)0x7fff001fefe6 = t1098;
    *(uint8_t*)0x7fff001fefe5 = t1099;
    *(uint8_t*)0x7fff001fefe4 = t1100;
    *(uint8_t*)0x7fff001fefe3 = t1101;
    *(uint8_t*)0x7fff001fefe2 = t1102;
    *(uint8_t*)0x7fff001fefe1 = t1103;
    *(uint64_t*)0x7fff001fefe0 = v12548;

    // 0x14010e4f4: push rbx
    *(uint8_t*)0x7fff001fefdf = t1104;
    *(uint8_t*)0x7fff001fefde = t1105;
    *(uint8_t*)0x7fff001fefdd = t1106;
    *(uint8_t*)0x7fff001fefdc = t1107;
    *(uint8_t*)0x7fff001fefdb = t1108;
    *(uint8_t*)0x7fff001fefda = t1109;
    *(uint8_t*)0x7fff001fefd9 = t1110;
    *(uint64_t*)0x7fff001fefd8 = v12546;

    // 0x14010e535: mov qword ptr [rsi], rax
    *(uint8_t*)0x7fff001ff04f = t1111;
    *(uint8_t*)0x7fff001ff04e = t1112;
    *(uint8_t*)0x7fff001ff04d = t1113;
    *(uint8_t*)0x7fff001ff04c = t1114;
    *(uint8_t*)0x7fff001ff04b = t1115;
    *(uint8_t*)0x7fff001ff04a = t1116;
    *(uint8_t*)0x7fff001ff049 = t1117;
    *(uint64_t*)0x7fff001ff048 = v12632;

    // 0x14010e570: call rax
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x10;
    *(uint8_t*)0x7fff001fefa9 = 0xe5;
    *(uint64_t*)0x7fff001fefa8 = 0x14010e572;

    // 0xb3e9f2c4ce451c32: add byte ptr [rax], al
    *(uint8_t*)0xb3e9f2c4ce451c32 = t1118;
    *(uint8_t*)0xb3e9f2c4ce451c32 = t1118;

    // 0xb3e9f2c4ce451c34: add byte ptr [rax], al
    *(uint8_t*)0xb3e9f2c4ce451c32 = t1119;
    *(uint8_t*)0xb3e9f2c4ce451c32 = t1119;

    // 0xb3e9f2c4ce451c36: add byte ptr [rax], al
    *(uint8_t*)0xb3e9f2c4ce451c32 = t1120;
    *(uint8_t*)0xb3e9f2c4ce451c32 = t1120;

    // 0xb3e9f2c4ce451c38: add byte ptr [rax], al
    *(uint8_t*)0xb3e9f2c4ce451c32 = t1121;
    *(uint8_t*)0xb3e9f2c4ce451c32 = t1121;

    // 0xb3e9f2c4ce451c3a: add byte ptr [rax], al
    *(uint8_t*)0xb3e9f2c4ce451c32 = t1122;
    *(uint8_t*)0xb3e9f2c4ce451c32 = t1122;

    // 0xb3e9f2c4ce451c3c: add byte ptr [rax], al
    *(uint8_t*)0xb3e9f2c4ce451c32 = t1123;
    *(uint8_t*)0xb3e9f2c4ce451c32 = t1123;

    // 0xb3e9f2c4ce451c3e: add byte ptr [rax], al
    *(uint8_t*)0xb3e9f2c4ce451c32 = t1124;
    *(uint8_t*)0xb3e9f2c4ce451c32 = t1124;

    // 0xb3e9f2c4ce451c40: add byte ptr [rax], al
    *(uint8_t*)0xb3e9f2c4ce451c32 = t1125;
    *(uint8_t*)0xb3e9f2c4ce451c32 = t1125;

    // 0xb3e9f2c4ce451c42: add byte ptr [rax], al
    *(uint8_t*)0xb3e9f2c4ce451c32 = t1126;
    *(uint8_t*)0xb3e9f2c4ce451c32 = t1126;

    // 0xb3e9f2c4ce451c44: add byte ptr [rax], al
    *(uint8_t*)0xb3e9f2c4ce451c32 = t1127;
    *(uint8_t*)0xb3e9f2c4ce451c32 = t1127;

    // 0xb3e9f2c4ce451c46: add byte ptr [rax], al
    *(uint8_t*)0xb3e9f2c4ce451c32 = t1128;
    *(uint8_t*)0xb3e9f2c4ce451c32 = t1128;

    // 0xb3e9f2c4ce451c48: add byte ptr [rax], al
    *(uint8_t*)0xb3e9f2c4ce451c32 = t1129;
    *(uint8_t*)0xb3e9f2c4ce451c32 = t1129;

    // 0xb3e9f2c4ce451c4a: add byte ptr [rax], al
    *(uint8_t*)0xb3e9f2c4ce451c32 = t1130;
    *(uint8_t*)0xb3e9f2c4ce451c32 = t1130;

    // 0xb3e9f2c4ce451c4c: add byte ptr [rax], al
    *(uint8_t*)0xb3e9f2c4ce451c32 = t1131;
    *(uint8_t*)0xb3e9f2c4ce451c32 = t1131;

    // 0xb3e9f2c4ce451c4e: add byte ptr [rax], al
    *(uint8_t*)0xb3e9f2c4ce451c32 = t1132;
    *(uint8_t*)0xb3e9f2c4ce451c32 = t1132;

    // 0xb3e9f2c4ce451c50: add byte ptr [rax], al
    *(uint8_t*)0xb3e9f2c4ce451c32 = t1133;
    *(uint8_t*)0xb3e9f2c4ce451c32 = t1133;

    // 0xb3e9f2c4ce451c52: add byte ptr [rax], al
    *(uint8_t*)0xb3e9f2c4ce451c32 = t1134;
    *(uint8_t*)0xb3e9f2c4ce451c32 = t1134;

    // 0xb3e9f2c4ce451c54: add byte ptr [rax], al
    *(uint8_t*)0xb3e9f2c4ce451c32 = t1135;
    *(uint8_t*)0xb3e9f2c4ce451c32 = t1135;

    // 0xb3e9f2c4ce451c56: add byte ptr [rax], al
    *(uint8_t*)0xb3e9f2c4ce451c32 = t1136;
    *(uint8_t*)0xb3e9f2c4ce451c32 = t1136;

    // 0xb3e9f2c4ce451c58: add byte ptr [rax], al
    *(uint8_t*)0xb3e9f2c4ce451c32 = t1137;
    *(uint8_t*)0xb3e9f2c4ce451c32 = t1137;

    // 0xb3e9f2c4ce451c5a: add byte ptr [rax], al
    *(uint8_t*)0xb3e9f2c4ce451c32 = t1138;
    *(uint8_t*)0xb3e9f2c4ce451c32 = t1138;

    // 0xb3e9f2c4ce451c5c: add byte ptr [rax], al
    *(uint8_t*)0xb3e9f2c4ce451c32 = t1139;
    *(uint8_t*)0xb3e9f2c4ce451c32 = t1139;

    // 0xb3e9f2c4ce451c5e: add byte ptr [rax], al
    *(uint8_t*)0xb3e9f2c4ce451c32 = t1140;
    *(uint8_t*)0xb3e9f2c4ce451c32 = t1140;

    // 0xb3e9f2c4ce451c60: add byte ptr [rax], al
    *(uint8_t*)0xb3e9f2c4ce451c32 = t1141;
    *(uint8_t*)0xb3e9f2c4ce451c32 = t1141;

    // 0xb3e9f2c4ce451c62: add byte ptr [rax], al
    *(uint8_t*)0xb3e9f2c4ce451c32 = t1142;
    *(uint8_t*)0xb3e9f2c4ce451c32 = t1142;

    // 0xb3e9f2c4ce451c64: add byte ptr [rax], al
    *(uint8_t*)0xb3e9f2c4ce451c32 = t1143;
    *(uint8_t*)0xb3e9f2c4ce451c32 = t1143;

    // 0xb3e9f2c4ce451c66: add byte ptr [rax], al
    *(uint8_t*)0xb3e9f2c4ce451c32 = t1144;
    *(uint8_t*)0xb3e9f2c4ce451c32 = t1144;

    // 0xb3e9f2c4ce451c68: add byte ptr [rax], al
    *(uint8_t*)0xb3e9f2c4ce451c32 = t1145;
    *(uint8_t*)0xb3e9f2c4ce451c32 = t1145;

    // 0xb3e9f2c4ce451c6a: add byte ptr [rax], al
    *(uint8_t*)0xb3e9f2c4ce451c32 = t1146;
    *(uint8_t*)0xb3e9f2c4ce451c32 = t1146;

    // 0xb3e9f2c4ce451c6c: add byte ptr [rax], al
    *(uint8_t*)0xb3e9f2c4ce451c32 = t1147;
    *(uint8_t*)0xb3e9f2c4ce451c32 = t1147;

    // 0xb3e9f2c4ce451c6e: add byte ptr [rax], al
    *(uint8_t*)0xb3e9f2c4ce451c32 = t1148;
    *(uint8_t*)0xb3e9f2c4ce451c32 = t1148;

    // 0xb3e9f2c4ce451c70: add byte ptr [rax], al
    *(uint8_t*)0xb3e9f2c4ce451c32 = t1149;
    *(uint8_t*)0xb3e9f2c4ce451c32 = t1149;

    // 0xb3e9f2c4ce451c72: add byte ptr [rax], al
    *(uint8_t*)0xb3e9f2c4ce451c32 = t1150;
    *(uint8_t*)0xb3e9f2c4ce451c32 = t1150;

    // 0xb3e9f2c4ce451c74: add byte ptr [rax], al
    *(uint8_t*)0xb3e9f2c4ce451c32 = t1151;
    *(uint8_t*)0xb3e9f2c4ce451c32 = t1151;

    // 0xb3e9f2c4ce451c76: add byte ptr [rax], al
    *(uint8_t*)0xb3e9f2c4ce451c32 = t1152;
    *(uint8_t*)0xb3e9f2c4ce451c32 = t1152;

    // 0xb3e9f2c4ce451c78: add byte ptr [rax], al
    *(uint8_t*)0xb3e9f2c4ce451c32 = t1153;
    *(uint8_t*)0xb3e9f2c4ce451c32 = t1153;

    // 0xb3e9f2c4ce451c7a: add byte ptr [rax], al
    *(uint8_t*)0xb3e9f2c4ce451c32 = t1154;
    *(uint8_t*)0xb3e9f2c4ce451c32 = t1154;

    // 0xb3e9f2c4ce451c7c: add byte ptr [rax], al
    *(uint8_t*)0xb3e9f2c4ce451c32 = t1155;
    *(uint8_t*)0xb3e9f2c4ce451c32 = t1155;

    // 0xb3e9f2c4ce451c7e: add byte ptr [rax], al
    *(uint8_t*)0xb3e9f2c4ce451c32 = t1156;
    *(uint8_t*)0xb3e9f2c4ce451c32 = t1156;

    // 0xb3e9f2c4ce451c80: add byte ptr [rax], al
    *(uint8_t*)0xb3e9f2c4ce451c32 = t1157;
    *(uint8_t*)0xb3e9f2c4ce451c32 = t1157;

    // 0xb3e9f2c4ce451c82: add byte ptr [rax], al
    *(uint8_t*)0xb3e9f2c4ce451c32 = t1158;
    *(uint8_t*)0xb3e9f2c4ce451c32 = t1158;
```
