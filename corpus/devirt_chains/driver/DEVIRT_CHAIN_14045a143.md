# Devirtualized pseudocode — chain driver_14045a143

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14045a143` |
| seed | `0x1be8868f84682c90` |
| insns_emulated | `4000` |
| expected_insns | `1424` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd2596c` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1362 |
| raw mem_writes | 6451 |
| stmts after lifting | 2939 |
| constant-only writes before fold | 1446 |
| constant-only writes after fold  | 1446 |
| byte-stores coalesced | 134 |
| stmts killed by DCE | 728 |
| CSE duplicate RHS avoided | 72 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.42 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd2596e
```

## CSE common sub-expressions

```
    t1 = (v4130 ^ v4126)
    t2 = (v4132 * v4126)
    t3 = (v4143 >> 0x3c)
    t4 = (v4152 >> 0x20)
    t5 = (v4154 >> (zext<64>(extract<7:0>(v4145)) & 0x3f))
    t6 = (v4161 ^ v4139)
    t7 = (v4177 ^ v4175)
    t8 = (v4179 * v4175)
    t9 = (v4190 >> 0x3c)
   t10 = (v4199 >> 0x20)
   t11 = (v4201 >> (zext<64>(extract<7:0>(v4192)) & 0x3f))
   t12 = (v4168 * v4126)
   t13 = (v4208 ^ v4186)
   t14 = (v4219 * v4175)
   t15 = (v4215 ^ v4226)
   t16 = (v4239 ^ v4237)
   t17 = (v4241 * v4237)
   t18 = (v4252 >> 0x3c)
   t19 = (v4261 >> 0x20)
   t20 = (v4263 >> (zext<64>(extract<7:0>(v4254)) & 0x3f))
   t21 = (v4277 ^ v4230)
   t22 = (v4270 ^ v4248)
   t23 = (v4286 * v4237)
   t24 = (v4293 ^ v4226)
   t25 = (v4304 ^ v4297)
   t26 = (v4306 | v4279)
   t27 = (v4322 ^ v4320)
   t28 = (v4324 * v4320)
   t29 = (v4335 >> 0x3c)
   t30 = (v4344 >> 0x20)
   t31 = (v4346 >> (zext<64>(extract<7:0>(v4337)) & 0x3f))
   t32 = (v4353 ^ v4331)
   t33 = (v4360 * v4320)
   t34 = (v4367 ^ v4226)
   t35 = (v4378 ^ v4371)
   t36 = (v4380 | v4313)
   t37 = concat(extract<63:8>(v4422), ((v4427 == 1) ? 0x1 : 0x0))
   t38 = zext<?>(v4446)
   t39 = zext<?>(v4454)
   t40 = zext<?>(v4461)
   t41 = zext<?>(v4492)
   t42 = zext<?>(v4502)
   t43 = zext<?>(v4518)
   t44 = zext<?>(v4526)
   t45 = zext<?>(v4534)
   t46 = zext<?>(v4544)
   t47 = zext<?>(v4552)
   t48 = zext<?>(v4588)
   t49 = (v4625 >> 0x1e)
   t50 = zext<?>(v4634)
   t51 = zext<?>(v4637)
   t52 = concat(0x0, (((~(v4654) & ~(v4658)) == 1) ? 0x1 : 0x0))
   t53 = concat(0x0, (((~(v4671) & ~(v4675)) == 1) ? 0x1 : 0x0))
   t54 = zext<?>(v4679)
   t55 = zext<?>(v4690)
   t56 = zext<?>(v4698)
   t57 = zext<?>(v4707)
   t58 = zext<?>(v4718)
   t59 = zext<?>(v4726)
   t60 = zext<?>(v4734)
   t61 = concat(0x0, (((~(v4751) & ~(v4755)) == 1) ? 0x1 : 0x0))
   t62 = zext<?>(v4772)
   t63 = zext<?>(v4782)
   t64 = zext<?>(v4790)
   t65 = zext<?>(v4798)
   t66 = zext<?>(v4817)
   t67 = zext<?>(v4839)
   t68 = (v4818 << 0x1e)
   t69 = zext<?>(v4863)
   t70 = concat(0x0, (((~(v4880) & ~(v4884)) == 1) ? 0x1 : 0x0))
   t71 = zext<?>(v4896)
   t72 = (v4925 >> 0x3c)
   t73 = concat(0x0, (0x2 | extract<7:0>(v4927)))
   t74 = concat(0x257719, (((~(v4945) & ~(v4949)) == 1) ? 0x1 : 0x0))
   t75 = zext<?>(v4953)
   t76 = concat(extract<63:8>(v4954), ((v4967 == 1) ? 0x1 : 0x0))
   t77 = concat(0x0, ((((~(v4654) & ~(v4658)) == 1) ? 0x1 : 0x0) & ((v4967 == 1) ? 0x1 : 0x0)))
   t78 = concat(0x0, (((((~(v4654) & ~(v4658)) == 1) ? 0x1 : 0x0) & ((v4967 == 1) ? 0x1 : 0x0)) | (((~(v4945) & ~(v4949)) == 1) ? 0x1 : 0x0)))
   t79 = concat(extract<63:8>(v4719), (((~(v4987) & ~(v4991)) == 1) ? 0x1 : 0x0))
   t80 = zext<?>(v4995)
   t81 = zext<?>(v5004)
   t82 = concat(extract<63:8>(v5005), ((v5018 == 1) ? 0x1 : 0x0))
   t83 = concat(0x0, (0x2 + extract<7:0>(v4927)))
   t84 = concat(0x0, ((0x2 + extract<7:0>(v4927)) + (((((~(v4654) & ~(v4658)) == 1) ? 0x1 : 0x0) & ((v4967 == 1) ? 0x1 : 0x0)) | (((~(v4945) & ~(v4949)) == 1) ? 0x1 : 0x0))))
   t85 = (v5038 + v4854)
   t86 = (v5048 & v5040)
   t87 = (v5057 << 0x3c)
   t88 = (v5050 | v5059)
   t89 = concat(0x0, ((((~(v4671) & ~(v4675)) == 1) ? 0x1 : 0x0) & ((v5018 == 1) ? 0x1 : 0x0)))
   t90 = concat(0x0, (((((~(v4671) & ~(v4675)) == 1) ? 0x1 : 0x0) & ((v5018 == 1) ? 0x1 : 0x0)) | (((~(v4987) & ~(v4991)) == 1) ? 0x1 : 0x0)))
   t91 = (v5089 ^ v5087)
   t92 = (v5091 * v5087)
   t93 = (v5102 >> 0x3c)
   t94 = (v5111 >> 0x20)
   t95 = (v5113 >> (zext<64>(extract<7:0>(v5104)) & 0x3f))
   t96 = concat(0x0, ((((((~(v4671) & ~(v4675)) == 1) ? 0x1 : 0x0) & ((v5018 == 1) ? 0x1 : 0x0)) | (((~(v4987) & ~(v4991)) == 1) ? 0x1 : 0x0)) + (0x2 | extract<7:0>(v4927))))
   t97 = concat(0x0, (((0x2 + extract<7:0>(v4927)) + (((((~(v4654) & ~(v4658)) == 1) ? 0x1 : 0x0) & ((v4967 == 1) ? 0x1 : 0x0)) | (((~(v4945) & ~(v4949)) == 1) ? 0x1 : 0x0))) - ((((((~(v4671) & ~(v4675)) == 1) ? 0x1 : 0x0) & ((v5018 == 1) ? 0x1 : 0x0)) | (((~(v4987) & ~(v4991)) == 1) ? 0x1 : 0x0)) + (0x2 | extract<7:0>(v4927)))))
   t98 = (v5120 ^ v5098)
   t99 = (v5143 * v5087)
  t100 = (v5156 ^ v5154)
  t101 = (v5158 * v5154)
  t102 = (v5169 >> 0x3c)
  t103 = (v5178 >> 0x20)
  t104 = (v5180 >> (zext<64>(extract<7:0>(v5171)) & 0x3f))
  t105 = (v5187 ^ v5165)
  t106 = (v5194 * v5154)
  t107 = (v5150 ^ v5201)
  t108 = (v5214 ^ v5212)
  t109 = (v5216 * v5212)
  t110 = (v5227 >> 0x3c)
  t111 = (v5236 >> 0x20)
  t112 = (v5238 >> (zext<64>(extract<7:0>(v5229)) & 0x3f))
  t113 = (v5252 ^ v5205)
  t114 = (v5245 ^ v5223)
  t115 = (v5261 * v5212)
  t116 = (v5268 ^ v5201)
  t117 = (v5066 ^ v5279)
  t118 = (v5281 * v5279)
  t119 = (v5292 >> 0x3c)
  t120 = (v5301 >> 0x20)
  t121 = (v5303 >> (zext<64>(extract<7:0>(v5294)) & 0x3f))
  t122 = (v5317 ^ v5272)
  t123 = (v5319 | v5254)
  t124 = (v5310 ^ v5288)
  t125 = (v5333 * v5279)
  t126 = (v5340 ^ v5201)
  t127 = (v5351 ^ v5344)
  t128 = (v5353 | v5326)
  t129 = concat(extract<63:8>(v5360), ((v5365 == 1) ? 0x1 : 0x0))
  t130 = zext<?>(v5371)
  t131 = concat(extract<63:8>(v5360), (((v5365 == 1) ? 0x1 : 0x0) | ((v4427 == 1) ? 0x1 : 0x0)))
  t132 = concat(extract<63:8>(v5383), (extract<7:0>((v5367 + v5369)) - (((v5365 == 1) ? 0x1 : 0x0) | ((v4427 == 1) ? 0x1 : 0x0))))
  t133 = concat(extract<63:8>(v5360), (((~(v5395) & ~(v5399)) == 1) ? 0x1 : 0x0))
  t134 = concat(extract<63:8>(v5360), ((((~(v5395) & ~(v5399)) == 1) ? 0x1 : 0x0) - zext<?>(v5405)))
  t135 = concat(extract<63:8>(v5360), (((((~(v5395) & ~(v5399)) == 1) ? 0x1 : 0x0) - zext<?>(v5405)) << 0x5))
  t136 = concat(extract<63:8>(v5383), ((extract<7:0>((v5367 + v5369)) - (((v5365 == 1) ? 0x1 : 0x0) | ((v4427 == 1) ? 0x1 : 0x0))) & 0x1f))
  t137 = concat(extract<63:8>(v5383), (((extract<7:0>((v5367 + v5369)) - (((v5365 == 1) ? 0x1 : 0x0) | ((v4427 == 1) ? 0x1 : 0x0))) & 0x1f) | (((((~(v5395) & ~(v5399)) == 1) ? 0x1 : 0x0) - zext<?>(v5405)) << 0x5)))
  t138 = zext<?>(v5441)
  t139 = (v5446 ^ v5444)
  t140 = (v5448 * v5444)
  t141 = (v5459 >> 0x3c)
  t142 = (v5468 >> 0x20)
  t143 = (v5470 >> (zext<64>(extract<7:0>(v5461)) & 0x3f))
  t144 = (v5477 ^ v5455)
  t145 = (v5484 * v5444)
  t146 = (v5497 ^ v5495)
  t147 = (v5499 * v5495)
  t148 = (v5510 >> 0x3c)
  t149 = (v5519 >> 0x20)
  t150 = (v5521 >> (zext<64>(extract<7:0>(v5512)) & 0x3f))
  t151 = (v5528 ^ v5506)
  t152 = (v5535 * v5495)
  t153 = (v5542 ^ v5491)
  t154 = (v5576 + v5568)
  t155 = (v4708 << 0x1e)
  t156 = (v5902 | v5895)
  t157 = zext<?>(v5912)
  t158 = (v5913 << 0x3c)
  t159 = (v5904 & v5922)
  t160 = (v5924 | v5915)
  t161 = (v5940 ^ v5938)
  t162 = (v5942 * v5938)
  t163 = (v5953 >> 0x3c)
  t164 = (v5962 >> 0x20)
  t165 = (v5964 >> (zext<64>(extract<7:0>(v5955)) & 0x3f))
  t166 = (v5971 ^ v5949)
  t167 = (v5987 * v5938)
  t168 = (v6000 ^ v5998)
  t169 = (v6002 * v5998)
  t170 = (v6013 >> 0x3c)
  t171 = (v6022 >> 0x20)
  t172 = (v6024 >> (zext<64>(extract<7:0>(v6015)) & 0x3f))
  t173 = (v6031 ^ v6009)
  t174 = (v6038 * v5998)
  t175 = (v6045 ^ v5994)
  t176 = (v6056 ^ v6049)
  t177 = (v6080 ^ v6078)
  t178 = (v6082 * v6078)
  t179 = (v6093 >> 0x3c)
  t180 = (v6102 >> 0x20)
  t181 = (v6104 >> (zext<64>(extract<7:0>(v6095)) & 0x3f))
  t182 = (v6111 ^ v6089)
  t183 = (v6118 * v6078)
  t184 = (v6125 ^ v5994)
  t185 = (v6136 ^ v6129)
  t186 = (v5931 ^ v6158)
  t187 = (v6160 * v6158)
  t188 = (v6171 >> 0x3c)
  t189 = (v6180 >> 0x20)
  t190 = (v6182 >> (zext<64>(extract<7:0>(v6173)) & 0x3f))
  t191 = (v6189 ^ v6167)
  t192 = (v6196 * v6158)
  t193 = (v6203 ^ v5994)
  t194 = (v6214 ^ v6207)
  t195 = concat(0x0, ((v6228 == 1) ? 0x1 : 0x0))
  t196 = (v6245 ^ v6243)
  t197 = (v6247 * v6243)
  t198 = (v6258 >> 0x3c)
  t199 = (v6267 >> 0x20)
  t200 = (v6269 >> (zext<64>(extract<7:0>(v6260)) & 0x3f))
  t201 = (v6276 ^ v6254)
  t202 = (v6283 * v6243)
  t203 = (v6290 ^ v5491)
  t204 = concat(0x0, ((v6323 == 1) ? 0x1 : 0x0))
  t205 = concat(0x0, ((v6323 == 0) ? 0x1 : 0x0))
  t206 = (v6338 ^ v6336)
  t207 = (v6340 * v6336)
  t208 = (v6351 >> 0x3c)
  t209 = (v6360 >> 0x20)
  t210 = (v6362 >> (zext<64>(extract<7:0>(v6353)) & 0x3f))
  t211 = (v6369 ^ v6347)
  t212 = (v6376 * v6336)
  t213 = (v6383 ^ v5491)
  t214 = (v6394 ^ v6387)
  t215 = concat(0x0, ((v6408 == 0) ? 0x1 : 0x0))
  t216 = (v5442 ^ v6423)
  t217 = (v6425 * v6423)
  t218 = (v6436 >> 0x3c)
  t219 = (v6445 >> 0x20)
  t220 = (v6447 >> (zext<64>(extract<7:0>(v6438)) & 0x3f))
  t221 = (v6454 ^ v6432)
  t222 = (v6467 * v6423)
  t223 = (v6474 ^ v5491)
  t224 = (v6485 ^ v6478)
  t225 = concat(0x0, ((v6499 == 0) ? 0x1 : 0x0))
  t226 = (v6562 | v6065)
  t227 = concat(0x0, ((v6569 == 1) ? 0x1 : 0x0))
  t228 = zext<?>(v6573)
  t229 = zext<?>(v6581)
  t230 = zext<?>(v6589)
  t231 = zext<?>(v6597)
  t232 = (v7160 * v3106)
  t233 = (v7168 ^ v7166)
  t234 = (v7170 * v7166)
  t235 = (v7181 >> 0x3c)
  t236 = (v7190 >> 0x20)
  t237 = (v7192 >> (zext<64>(extract<7:0>(v7183)) & 0x3f))
  t238 = (v7199 ^ v7177)
  t239 = (v7215 ^ v7213)
  t240 = (v7217 * v7213)
  t241 = (v7228 >> 0x3c)
  t242 = (v7237 >> 0x20)
  t243 = (v7239 >> (zext<64>(extract<7:0>(v7230)) & 0x3f))
  t244 = (v7206 * v7166)
  t245 = (v7246 ^ v7224)
  t246 = (v7257 * v7213)
  t247 = (v7264 ^ v7253)
  t248 = concat(0x0, ((v7318 == 1) ? 0x1 : 0x0))
  t249 = zext<?>(v7322)
  t250 = (v7334 ^ v7332)
  t251 = (v7336 * v7332)
  t252 = (v7347 >> 0x3c)
  t253 = (v7356 >> 0x20)
  t254 = (v7358 >> (zext<64>(extract<7:0>(v7349)) & 0x3f))
  t255 = (v7365 ^ v7343)
  t256 = (v7372 * v7332)
  t257 = (v7379 ^ v7253)
  t258 = concat(0x0, ((v7414 == 1) ? 0x1 : 0x0))
  t259 = (v7427 ^ v7425)
  t260 = (v7429 * v7425)
  t261 = (v7440 >> 0x3c)
  t262 = (v7449 >> 0x20)
  t263 = (v7451 >> (zext<64>(extract<7:0>(v7442)) & 0x3f))
  t264 = (v7458 ^ v7436)
  t265 = (v7465 * v7425)
  t266 = (v7472 ^ v7253)
  t267 = concat(0x0, ((v7491 == 1) ? 0x1 : 0x0))
  t268 = zext<?>(v7504)
  t269 = zext<?>(v7507)
  t270 = (v7162 ^ v7524)
  t271 = (v7526 * v7524)
  t272 = (v7537 >> 0x3c)
  t273 = (v7546 >> 0x20)
  t274 = (v7548 >> (zext<64>(extract<7:0>(v7539)) & 0x3f))
  t275 = (v7555 ^ v7533)
  t276 = (v7562 * v7524)
  t277 = (v7569 ^ v7253)
  t278 = (v7633 + v7625)
  t279 = (v7901 - v7899)
  t280 = (v7933 * v7899)
  t281 = (v8041 & v8039)
  t282 = (v8029 & v8039)
  t283 = (v8057 >> 0x25)
  t284 = zext<?>(v8079)
  t285 = zext<?>(v8095)
  t286 = zext<?>(v8119)
  t287 = (v8120 << 0x25)
  t288 = (v8142 - v8135)
  t289 = zext<?>(v8169)
  t290 = zext<?>(v8177)
  t291 = zext<?>(v8182)
  t292 = zext<?>(v8202)
  t293 = zext<?>(v8210)
  t294 = (v8059 >> 0x1b)
  t295 = zext<?>(v8243)
  t296 = zext<?>(v8246)
  t297 = concat(0x0, (((~(v8263) & ~(v8267)) == 1) ? 0x1 : 0x0))
  t298 = concat(0x0, (((~(v8280) & ~(v8284)) == 1) ? 0x1 : 0x0))
  t299 = zext<?>(v8288)
  t300 = zext<?>(v8299)
  t301 = zext<?>(v8307)
  t302 = zext<?>(v8316)
  t303 = zext<?>(v8325)
  t304 = (v8317 << 0x1b)
  t305 = (v8211 | v8333)
  t306 = (v8354 >> 0x36)
  t307 = zext<?>(v8376)
  t308 = concat(0x0, (((~(v8393) & ~(v8397)) == 1) ? 0x1 : 0x0))
  t309 = zext<?>(v8418)
  t310 = concat(0x0, ((v8439 == 1) ? 0x1 : 0x0))
  t311 = zext<?>(v8443)
  t312 = zext<?>(v8451)
  t313 = concat(0x0, (((~(v8468) & ~(v8472)) == 1) ? 0x1 : 0x0))
  t314 = zext<?>(v8476)
  t315 = zext<?>(v8485)
  t316 = concat(0x0, ((v8506 == 1) ? 0x1 : 0x0))
  t317 = zext<?>(v8510)
  t318 = zext<?>(v8518)
  t319 = zext<?>(v8526)
  t320 = zext<?>(v8535)
  t321 = zext<?>(v8544)
  t322 = zext<?>(v8553)
  t323 = (v8562 & v8340)
  t324 = (v8554 << 0x36)
  t325 = (v8564 - v8135)
  t326 = (v8578 + v8571)
  t327 = zext<?>(v8780)
  t328 = zext<?>(v8788)
  t329 = zext<?>(v8793)
  t330 = zext<?>(v8804)
  t331 = zext<?>(v8812)
  t332 = (v8822 >> 0x1e)
  t333 = concat(0x0, (((~(v8842) & ~(v8846)) == 1) ? 0x1 : 0x0))
  t334 = zext<?>(v8850)
  t335 = zext<?>(v8855)
  t336 = zext<?>(v8864)
  t337 = zext<?>(v8875)
  t338 = concat(0x0, (((~(v8892) & ~(v8896)) == 1) ? 0x1 : 0x0))
  t339 = zext<?>(v8902)
  t340 = zext<?>(v8910)
  t341 = zext<?>(v8919)
  t342 = zext<?>(v8928)
  t343 = (v8920 << 0x1e)
  t344 = (v8813 | v8936)
  t345 = (v8824 >> 0x3c)
  t346 = concat(extract<63:8>(v8851), ((v8962 == 1) ? 0x1 : 0x0))
  t347 = concat(0x0, ((((~(v8842) & ~(v8846)) == 1) ? 0x1 : 0x0) & ((v8962 == 1) ? 0x1 : 0x0)))
  t348 = concat(extract<63:8>(v8851), (((~(v8975) & ~(v8979)) == 1) ? 0x1 : 0x0))
  t349 = concat(extract<63:8>(v8851), ((((~(v8975) & ~(v8979)) == 1) ? 0x1 : 0x0) | ((((~(v8842) & ~(v8846)) == 1) ? 0x1 : 0x0) & ((v8962 == 1) ? 0x1 : 0x0))))
  t350 = concat(0x0, (((~(v8992) & ~(v8996)) == 1) ? 0x1 : 0x0))
  t351 = concat(extract<63:8>(v8876), ((v9005 == 1) ? 0x1 : 0x0))
  t352 = concat(0x0, ((((~(v8892) & ~(v8896)) == 1) ? 0x1 : 0x0) & ((v9005 == 1) ? 0x1 : 0x0)))
  t353 = concat(0x0, (((((~(v8892) & ~(v8896)) == 1) ? 0x1 : 0x0) & ((v9005 == 1) ? 0x1 : 0x0)) | (((~(v8992) & ~(v8996)) == 1) ? 0x1 : 0x0)))
  t354 = concat(extract<63:8>(v9025), (extract<7:0>(v4896) & extract<7:0>(v8950)))
  t355 = concat(extract<63:8>(v9025), ((extract<7:0>(v4896) & extract<7:0>(v8950)) + (((((~(v8892) & ~(v8896)) == 1) ? 0x1 : 0x0) & ((v9005 == 1) ? 0x1 : 0x0)) | (((~(v8992) & ~(v8996)) == 1) ? 0x1 : 0x0))))
  t356 = concat(extract<63:8>(v8950), (extract<7:0>(v8950) + extract<7:0>(v4896)))
  t357 = (v8943 & v9050)
  t358 = concat(extract<63:8>(v8950), ((extract<7:0>(v8950) + extract<7:0>(v4896)) + ((((~(v8975) & ~(v8979)) == 1) ? 0x1 : 0x0) | ((((~(v8842) & ~(v8846)) == 1) ? 0x1 : 0x0) & ((v8962 == 1) ? 0x1 : 0x0)))))
  t359 = concat(extract<63:8>(v8950), (((extract<7:0>(v8950) + extract<7:0>(v4896)) + ((((~(v8975) & ~(v8979)) == 1) ? 0x1 : 0x0) | ((((~(v8842) & ~(v8846)) == 1) ? 0x1 : 0x0) & ((v8962 == 1) ? 0x1 : 0x0)))) - ((extract<7:0>(v4896) & extract<7:0>(v8950)) + (((((~(v8892) & ~(v8896)) == 1) ? 0x1 : 0x0) & ((v9005 == 1) ? 0x1 : 0x0)) | (((~(v8992) & ~(v8996)) == 1) ? 0x1 : 0x0)))))
  t360 = zext<?>(v9076)
  t361 = (v9077 << 0x3c)
  t362 = (v9052 | v9079)
  t363 = (v9095 * v9086)
  t364 = (v9097 - v9101)
  t365 = (v9117 - v9101)
  t366 = (v9140 + v9132)
  t367 = (v9093 * v9101)
  t368 = (v9154 * v9101)
  t369 = -(v9322)
  t370 = (v9417 | v6058)
  t371 = (v9419 | v6138)
  t372 = concat(extract<63:8>(v9426), ((v9431 == 0) ? 0x1 : 0x0))
  t373 = (v9435 | v6403)
  t374 = concat(0x7fff001ff0, ((v9442 == 1) ? 0x1 : 0x0))
  t375 = concat(0x7fff001ff0, (((v9442 == 1) ? 0x1 : 0x0) & ((v9431 == 0) ? 0x1 : 0x0)))
  t376 = zext<?>(v9554)
  t377 = zext<?>(v9557)
  t378 = zext<?>(v9560)
  t379 = zext<?>(v9568)
  t380 = zext<?>(v9578)
  t381 = (v9586 * v9326)
  t382 = (v9593 + v9322)
  t383 = (v9638 + v5546)
  t384 = zext<?>(v9672)
  t385 = zext<?>(v9675)
  t386 = zext<?>(v9735)
  t387 = zext<?>(v9745)
  t388 = zext<?>(v9748)
  t389 = (v9646 >> 0x20)
  t390 = zext<?>(v9846)
  t391 = (v9975 + v7573)
  t392 = (v10374 * v10372)
  t393 = (v10380 >> 0x20)
  t394 = (v10389 >> 0x3c)
  t395 = (v10382 >> (zext<64>(extract<7:0>(v10391)) & 0x3f))
  t396 = (v10398 ^ v10376)
  t397 = (v10407 * v10372)
  t398 = (v10414 ^ v10368)
  t399 = (v10439 * v10418)
  t400 = -(v10441)
  t401 = (v10457 * v10418)
  t402 = (v10463 ^ v10368)
  t403 = (v10465 ^ v10459)
  t404 = (v10479 * v10418)
  t405 = (v10485 - v10481)
  t406 = extract<63:56>(v2048)
  t407 = extract<55:48>(v2048)
  t408 = extract<47:40>(v2048)
  t409 = extract<39:32>(v2048)
  t410 = extract<31:24>(v2048)
  t411 = extract<23:16>(v2048)
  t412 = extract<15:8>(v2048)
  t413 = extract<63:56>(v2050)
  t414 = extract<55:48>(v2050)
  t415 = extract<47:40>(v2050)
  t416 = extract<39:32>(v2050)
  t417 = extract<31:24>(v2050)
  t418 = extract<23:16>(v2050)
  t419 = extract<15:8>(v2050)
  t420 = extract<63:56>(v2054)
  t421 = extract<55:48>(v2054)
  t422 = extract<47:40>(v2054)
  t423 = extract<39:32>(v2054)
  t424 = extract<31:24>(v2054)
  t425 = extract<23:16>(v2054)
  t426 = extract<15:8>(v2054)
  t427 = extract<63:56>(v2058)
  t428 = extract<55:48>(v2058)
  t429 = extract<47:40>(v2058)
  t430 = extract<39:32>(v2058)
  t431 = extract<31:24>(v2058)
  t432 = extract<23:16>(v2058)
  t433 = extract<15:8>(v2058)
  t434 = extract<63:56>(v2056)
  t435 = extract<55:48>(v2056)
  t436 = extract<47:40>(v2056)
  t437 = extract<39:32>(v2056)
  t438 = extract<31:24>(v2056)
  t439 = extract<23:16>(v2056)
  t440 = extract<15:8>(v2056)
  t441 = extract<63:56>(v2051)
  t442 = extract<55:48>(v2051)
  t443 = extract<47:40>(v2051)
  t444 = extract<39:32>(v2051)
  t445 = extract<31:24>(v2051)
  t446 = extract<23:16>(v2051)
  t447 = extract<15:8>(v2051)
  t448 = extract<63:56>(v2053)
  t449 = extract<55:48>(v2053)
  t450 = extract<47:40>(v2053)
  t451 = extract<39:32>(v2053)
  t452 = extract<31:24>(v2053)
  t453 = extract<23:16>(v2053)
  t454 = extract<15:8>(v2053)
  t455 = extract<63:56>(v2055)
  t456 = extract<55:48>(v2055)
  t457 = extract<47:40>(v2055)
  t458 = extract<39:32>(v2055)
  t459 = extract<31:24>(v2055)
  t460 = extract<23:16>(v2055)
  t461 = extract<15:8>(v2055)
  t462 = extract<63:56>(v2057)
  t463 = extract<55:48>(v2057)
  t464 = extract<47:40>(v2057)
  t465 = extract<39:32>(v2057)
  t466 = extract<31:24>(v2057)
  t467 = extract<23:16>(v2057)
  t468 = extract<15:8>(v2057)
  t469 = extract<63:56>(v2403)
  t470 = extract<55:48>(v2403)
  t471 = extract<47:40>(v2403)
  t472 = extract<39:32>(v2403)
  t473 = extract<31:24>(v2403)
  t474 = extract<23:16>(v2403)
  t475 = extract<15:8>(v2403)
  t476 = extract<63:56>(v2059)
  t477 = extract<55:48>(v2059)
  t478 = extract<47:40>(v2059)
  t479 = extract<39:32>(v2059)
  t480 = extract<31:24>(v2059)
  t481 = extract<23:16>(v2059)
  t482 = extract<15:8>(v2059)
  t483 = extract<63:56>(v2049)
  t484 = extract<55:48>(v2049)
  t485 = extract<47:40>(v2049)
  t486 = extract<39:32>(v2049)
  t487 = extract<31:24>(v2049)
  t488 = extract<23:16>(v2049)
  t489 = extract<15:8>(v2049)
  t490 = extract<63:56>(v2972)
  t491 = extract<55:48>(v2972)
  t492 = extract<47:40>(v2972)
  t493 = extract<39:32>(v2972)
  t494 = extract<31:24>(v2972)
  t495 = extract<23:16>(v2972)
  t496 = extract<15:8>(v2972)
  t497 = extract<63:56>(v3001)
  t498 = extract<55:48>(v3001)
  t499 = extract<47:40>(v3001)
  t500 = extract<39:32>(v3001)
  t501 = extract<31:24>(v3001)
  t502 = extract<23:16>(v3001)
  t503 = extract<15:8>(v3001)
  t504 = extract<63:56>(v3039)
  t505 = extract<55:48>(v3039)
  t506 = extract<47:40>(v3039)
  t507 = extract<39:32>(v3039)
  t508 = extract<31:24>(v3039)
  t509 = extract<23:16>(v3039)
  t510 = extract<15:8>(v3039)
  t511 = extract<63:56>(v3052)
  t512 = extract<55:48>(v3052)
  t513 = extract<47:40>(v3052)
  t514 = extract<39:32>(v3052)
  t515 = extract<31:24>(v3052)
  t516 = extract<23:16>(v3052)
  t517 = extract<15:8>(v3052)
  t518 = extract<63:56>(v3067)
  t519 = extract<55:48>(v3067)
  t520 = extract<47:40>(v3067)
  t521 = extract<39:32>(v3067)
  t522 = extract<31:24>(v3067)
  t523 = extract<23:16>(v3067)
  t524 = extract<15:8>(v3067)
  t525 = extract<63:56>(v3093)
  t526 = extract<55:48>(v3093)
  t527 = extract<47:40>(v3093)
  t528 = extract<39:32>(v3093)
  t529 = extract<31:24>(v3093)
  t530 = extract<23:16>(v3093)
  t531 = extract<15:8>(v3093)
  t532 = extract<63:56>(v3106)
  t533 = extract<55:48>(v3106)
  t534 = extract<47:40>(v3106)
  t535 = extract<39:32>(v3106)
  t536 = extract<31:24>(v3106)
  t537 = extract<23:16>(v3106)
  t538 = extract<15:8>(v3106)
  t539 = extract<63:56>(v3119)
  t540 = extract<55:48>(v3119)
  t541 = extract<47:40>(v3119)
  t542 = extract<39:32>(v3119)
  t543 = extract<31:24>(v3119)
  t544 = extract<23:16>(v3119)
  t545 = extract<15:8>(v3119)
  t546 = extract<63:56>(v4422)
  t547 = extract<55:48>(v4422)
  t548 = extract<47:40>(v4422)
  t549 = extract<39:32>(v4422)
  t550 = extract<31:24>(v4422)
  t551 = extract<23:16>(v4422)
  t552 = extract<15:8>(v4422)
  t553 = (0x48b820ce | extract<31:0>(v4444))
  t554 = extract<31:0>((v4444 + v3132))
  t555 = (v4454 - v4446)
  t556 = (v4454 & 0x3fffffff)
  t557 = (v4461 & 0x3fffffff)
  t558 = (v4461 & 0x7fff)
  t559 = (v4518 << 0xc)
  t560 = (v4461 << 0xc)
  t561 = (v4534 & 0x38000000)
  t562 = (v4544 | v4526)
  t563 = extract<63:56>(v4553)
  t564 = extract<55:48>(v4553)
  t565 = extract<47:40>(v4553)
  t566 = extract<39:32>(v4553)
  t567 = extract<31:24>(v4552)
  t568 = extract<23:16>(v4552)
  t569 = extract<15:8>(v4552)
  t570 = extract<63:56>(v4510)
  t571 = extract<55:48>(v4510)
  t572 = extract<47:40>(v4510)
  t573 = extract<39:32>(v4510)
  t574 = extract<31:24>(v4502)
  t575 = extract<23:16>(v4502)
  t576 = extract<15:8>(v4502)
  t577 = (v4502 >> 0x12)
  t578 = extract<31:0>((v4598 + v4627))
  t579 = (0xa57719f1 | extract<31:0>(v4627))
  t580 = (0x8b820ce - v4492)
  t581 = (v4502 - v4492)
  t582 = (v4634 + extract<31:0>(v4660))
  t583 = (v4679 & 0x3fffffff)
  t584 = (v4679 - v4637)
  t585 = (v4698 - extract<31:0>(v4677))
  t586 = (v4707 & 0x3fffffff)
  t587 = (0x7fff & v4707)
  t588 = (v4726 << 0xc)
  t589 = (v4526 - v4552)
  t590 = (v4707 << 0xc)
  t591 = (v4772 & 0x38000000)
  t592 = (v4782 | v4734)
  t593 = (v4588 | v4790)
  t594 = extract<63:56>(v4799)
  t595 = extract<55:48>(v4799)
  t596 = extract<47:40>(v4799)
  t597 = extract<39:32>(v4799)
  t598 = extract<31:24>(v4798)
  t599 = extract<23:16>(v4798)
  t600 = extract<15:8>(v4798)
  t601 = (extract<31:0>(v4757) + v4798)
  t602 = extract<63:56>(v4818)
  t603 = extract<55:48>(v4818)
  t604 = extract<47:40>(v4818)
  t605 = extract<39:32>(v4818)
  t606 = extract<31:24>(v4817)
  t607 = extract<23:16>(v4817)
  t608 = extract<15:8>(v4817)
  t609 = (v4817 & 0x3fffffff)
  t610 = extract<31:24>(v4839)
  t611 = extract<23:16>(v4839)
  t612 = extract<15:8>(v4839)
  t613 = extract<7:0>(v4839)
  t614 = (v4718 >> 0x12)
  t615 = (v4734 - v4790)
  t616 = (v4839 - v4790)
  t617 = ((extract<31:0>(v4886) + v4863) + zext<?>(v4890))
  t618 = extract<63:56>(v4897)
  t619 = extract<55:48>(v4897)
  t620 = extract<47:40>(v4897)
  t621 = extract<39:32>(v4897)
  t622 = extract<31:24>(v4896)
  t623 = extract<23:16>(v4896)
  t624 = extract<15:8>(v4896)
  t625 = (0x257719f1 - v4690)
  t626 = (extract<31:0>(v4627) + extract<31:0>(v4660))
  t627 = (v4953 & 0x3fffffff)
  t628 = (v4718 - v4690)
  t629 = (v4637 + extract<31:0>(v4677))
  t630 = -(v4995)
  t631 = (v5004 & 0x3fffffff)
  t632 = extract<31:0>((v5367 + v5369))
  t633 = (((v4427 == 1) ? 0x1 : 0x0) - extract<7:0>((v5367 + v5369)))
  t634 = (extract<7:0>((v5367 + v5369)) - (extract<7:0>((v5367 + v5369)) - (((v5365 == 1) ? 0x1 : 0x0) | ((v4427 == 1) ? 0x1 : 0x0))))
  t635 = (((extract<7:0>((v5367 + v5369)) - (((v5365 == 1) ? 0x1 : 0x0) | ((v4427 == 1) ? 0x1 : 0x0))) & 0x1f) | (((((~(v5395) & ~(v5399)) == 1) ? 0x1 : 0x0) - zext<?>(v5405)) << 0x5))
  t636 = zext<?>(v5440)
  t637 = extract<63:56>(v5546)
  t638 = extract<55:48>(v5546)
  t639 = extract<47:40>(v5546)
  t640 = extract<39:32>(v5546)
  t641 = extract<31:24>(v5546)
  t642 = extract<23:16>(v5546)
  t643 = extract<15:8>(v5546)
  t644 = (((0x2 + extract<7:0>(v4927)) + (((((~(v4654) & ~(v4658)) == 1) ? 0x1 : 0x0) & ((v4967 == 1) ? 0x1 : 0x0)) | (((~(v4945) & ~(v4949)) == 1) ? 0x1 : 0x0))) - ((((((~(v4671) & ~(v4675)) == 1) ? 0x1 : 0x0) & ((v5018 == 1) ? 0x1 : 0x0)) | (((~(v4987) & ~(v4991)) == 1) ? 0x1 : 0x0)) + (0x2 | extract<7:0>(v4927))))
  t645 = zext<?>(v5911)
  t646 = extract<63:56>(v6058)
  t647 = extract<55:48>(v6058)
  t648 = extract<47:40>(v6058)
  t649 = extract<39:32>(v6058)
  t650 = extract<31:24>(v6058)
  t651 = extract<23:16>(v6058)
  t652 = extract<15:8>(v6058)
  t653 = extract<63:56>(v6138)
  t654 = extract<55:48>(v6138)
  t655 = extract<47:40>(v6138)
  t656 = extract<39:32>(v6138)
  t657 = extract<31:24>(v6138)
  t658 = extract<23:16>(v6138)
  t659 = extract<15:8>(v6138)
  t660 = extract<63:56>(v6223)
  t661 = extract<55:48>(v6223)
  t662 = extract<47:40>(v6223)
  t663 = extract<39:32>(v6223)
  t664 = extract<31:24>(v6223)
  t665 = extract<23:16>(v6223)
  t666 = extract<15:8>(v6223)
  t667 = (v6294 - v6301)
  t668 = ((v6323 == 1) ? 0x1 : 0x0)
  t669 = extract<31:0>(v6325)
  t670 = extract<63:56>(v6403)
  t671 = extract<55:48>(v6403)
  t672 = extract<47:40>(v6403)
  t673 = extract<39:32>(v6403)
  t674 = extract<31:24>(v6403)
  t675 = extract<23:16>(v6403)
  t676 = extract<15:8>(v6403)
  t677 = extract<63:56>(v6494)
  t678 = extract<55:48>(v6494)
  t679 = extract<47:40>(v6494)
  t680 = extract<39:32>(v6494)
  t681 = extract<31:24>(v6494)
  t682 = extract<23:16>(v6494)
  t683 = extract<15:8>(v6494)
  t684 = (extract<31:0>(v6241) & extract<31:0>(v6571))
  t685 = (extract<31:0>(v6334) | v6573)
  t686 = (extract<31:0>(v6512) | extract<31:0>(v6421))
  t687 = (v6589 | v6581)
  t688 = (v7296 - v7303)
  t689 = extract<31:0>(v7320)
  t690 = ((v7318 == 1) ? 0x1 : 0x0)
  t691 = (v7392 - v7399)
  t692 = ((v7414 == 1) ? 0x1 : 0x0)
  t693 = extract<31:0>(v7416)
  t694 = (v7476 - v7483)
  t695 = ((v7491 == 1) ? 0x1 : 0x0)
  t696 = extract<31:0>(v7495)
  t697 = (v7504 & extract<31:0>(v7495))
  t698 = extract<63:56>(v7573)
  t699 = extract<55:48>(v7573)
  t700 = extract<47:40>(v7573)
  t701 = extract<39:32>(v7573)
  t702 = extract<31:24>(v7573)
  t703 = extract<23:16>(v7573)
  t704 = extract<15:8>(v7573)
  t705 = extract<63:56>(v7935)
  t706 = extract<55:48>(v7935)
  t707 = extract<47:40>(v7935)
  t708 = extract<39:32>(v7935)
  t709 = extract<31:24>(v7935)
  t710 = extract<23:16>(v7935)
  t711 = extract<15:8>(v7935)
  t712 = extract<63:56>(v7972)
  t713 = extract<55:48>(v7972)
  t714 = extract<47:40>(v7972)
  t715 = extract<39:32>(v7972)
  t716 = extract<31:24>(v7972)
  t717 = extract<23:16>(v7972)
  t718 = extract<15:8>(v7972)
  t719 = extract<31:0>(v8061)
  t720 = (v8050 - v8043)
  t721 = (extract<31:0>(v8061) + zext<?>(v8089))
  t722 = (v8095 - (v8079 + zext<?>(v8113)))
  t723 = extract<31:0>(v8059)
  t724 = extract<31:0>(v8018)
  t725 = (v8177 - v8169)
  t726 = (v8177 & 0x7ffffff)
  t727 = (v8182 & 0x7ffffff)
  t728 = extract<31:0>(v8218)
  t729 = -(v8202)
  t730 = (v8210 - v8202)
  t731 = (v8243 + extract<31:0>(v8269))
  t732 = (v8288 & 0x7ffffff)
  t733 = (v8288 - v8246)
  t734 = (v8307 - extract<31:0>(v8286))
  t735 = (0x7ffffff & v8316)
  t736 = extract<63:56>(v8356)
  t737 = extract<55:48>(v8356)
  t738 = extract<47:40>(v8356)
  t739 = extract<39:32>(v8356)
  t740 = extract<31:24>(v8356)
  t741 = extract<23:16>(v8356)
  t742 = extract<15:8>(v8356)
  t743 = extract<31:0>(v8356)
  t744 = -(v8299)
  t745 = (extract<31:0>(v8218) + extract<31:0>(v8269))
  t746 = (v8418 & 0x7ffffff)
  t747 = (extract<31:0>(v8441) & extract<31:0>(v8269))
  t748 = (v8443 | extract<31:0>(v8399))
  t749 = (v8325 - v8299)
  t750 = (v8246 + extract<31:0>(v8286))
  t751 = -(v8476)
  t752 = (v8485 & 0x7ffffff)
  t753 = (extract<31:0>(v8508) & extract<31:0>(v8286))
  t754 = (v8510 | extract<31:0>(v8474))
  t755 = (v8518 + v8376)
  t756 = (v8535 + v8451)
  t757 = (v8544 - v8526)
  t758 = (v4552 & extract<31:0>(v8778))
  t759 = extract<31:0>((v8774 + v8778))
  t760 = (v8788 - v8780)
  t761 = (v8788 & 0x3fffffff)
  t762 = (v8793 & 0x3fffffff)
  t763 = (v4552 - v8804)
  t764 = extract<31:0>((v8826 + v8848))
  t765 = (extract<31:0>(v8853) + v8850)
  t766 = (v8855 + v4798)
  t767 = (v8864 & 0x3fffffff)
  t768 = (v8812 - v8804)
  t769 = (v4817 & extract<31:0>(v8826))
  t770 = (v8902 + extract<31:0>(v8898))
  t771 = (v8864 - v8910)
  t772 = (0x3fffffff & v8919)
  t773 = (v8850 & 0x3fffffff)
  t774 = (v4839 - v8875)
  t775 = (v8928 - v8875)
  t776 = (v8910 & 0x3fffffff)
  t777 = (((extract<7:0>(v8950) + extract<7:0>(v4896)) + ((((~(v8975) & ~(v8979)) == 1) ? 0x1 : 0x0) | ((((~(v8842) & ~(v8846)) == 1) ? 0x1 : 0x0) & ((v8962 == 1) ? 0x1 : 0x0)))) - ((extract<7:0>(v4896) & extract<7:0>(v8950)) + (((((~(v8892) & ~(v8896)) == 1) ? 0x1 : 0x0) & ((v9005 == 1) ? 0x1 : 0x0)) | (((~(v8992) & ~(v8996)) == 1) ? 0x1 : 0x0))))
  t778 = zext<?>(v9075)
  t779 = extract<63:56>(v9472)
  t780 = extract<55:48>(v9472)
  t781 = extract<47:40>(v9472)
  t782 = extract<39:32>(v9472)
  t783 = extract<31:24>(v9472)
  t784 = extract<23:16>(v9472)
  t785 = extract<15:8>(v9472)
  t786 = extract<63:56>(v8618)
  t787 = extract<55:48>(v8618)
  t788 = extract<47:40>(v8618)
  t789 = extract<39:32>(v8618)
  t790 = extract<31:24>(v8618)
  t791 = extract<23:16>(v8618)
  t792 = extract<15:8>(v8618)
  t793 = extract<63:56>(v9260)
  t794 = extract<55:48>(v9260)
  t795 = extract<47:40>(v9260)
  t796 = extract<39:32>(v9260)
  t797 = extract<31:24>(v9260)
  t798 = extract<23:16>(v9260)
  t799 = extract<15:8>(v9260)
  t800 = extract<63:56>(v9274)
  t801 = extract<55:48>(v9274)
  t802 = extract<47:40>(v9274)
  t803 = extract<39:32>(v9274)
  t804 = extract<31:24>(v9274)
  t805 = extract<23:16>(v9274)
  t806 = extract<15:8>(v9274)
  t807 = (((v9442 == 1) ? 0x1 : 0x0) & ((v9431 == 0) ? 0x1 : 0x0))
  t808 = zext<?>(v9553)
  t809 = (v9557 & v9554)
  t810 = (v9560 | 0x1)
  t811 = (0x1 & v9568)
  t812 = extract<63:56>(v9597)
  t813 = extract<55:48>(v9597)
  t814 = extract<47:40>(v9597)
  t815 = extract<39:32>(v9597)
  t816 = extract<31:24>(v9597)
  t817 = extract<23:16>(v9597)
  t818 = extract<15:8>(v9597)
  t819 = extract<31:0>(v9646)
  t820 = (v9672 - 0x6b313e07)
  t821 = (v9745 & extract<31:0>(v7416))
  t822 = (extract<31:0>(v9839) - 0x2d5fee0)
  t823 = extract<63:56>(v9983)
  t824 = extract<55:48>(v9983)
  t825 = extract<47:40>(v9983)
  t826 = extract<39:32>(v9983)
  t827 = extract<31:24>(v9983)
  t828 = extract<23:16>(v9983)
  t829 = extract<15:8>(v9983)
  t830 = extract<63:56>(v10246)
  t831 = extract<55:48>(v10246)
  t832 = extract<47:40>(v10246)
  t833 = extract<39:32>(v10246)
  t834 = extract<31:24>(v10246)
  t835 = extract<23:16>(v10246)
  t836 = extract<15:8>(v10246)
  t837 = extract<63:56>(v10254)
  t838 = extract<55:48>(v10254)
  t839 = extract<47:40>(v10254)
  t840 = extract<39:32>(v10254)
  t841 = extract<31:24>(v10254)
  t842 = extract<23:16>(v10254)
  t843 = extract<15:8>(v10254)
  t844 = extract<63:56>(v10286)
  t845 = extract<55:48>(v10286)
  t846 = extract<47:40>(v10286)
  t847 = extract<39:32>(v10286)
  t848 = extract<31:24>(v10286)
  t849 = extract<23:16>(v10286)
  t850 = extract<15:8>(v10286)
  t851 = extract<63:56>(v10284)
  t852 = extract<55:48>(v10284)
  t853 = extract<47:40>(v10284)
  t854 = extract<39:32>(v10284)
  t855 = extract<31:24>(v10284)
  t856 = extract<23:16>(v10284)
  t857 = extract<15:8>(v10284)
  t858 = extract<7:0>(v10432)
  t859 = (0x2 * extract<7:0>(v10432))
  t860 = (0x3 * extract<7:0>(v10432))
  t861 = (0x4 * extract<7:0>(v10432))
  t862 = (0x5 * extract<7:0>(v10432))
  t863 = (0x6 * extract<7:0>(v10432))
  t864 = (0x7 * extract<7:0>(v10432))
  t865 = (0x8 * extract<7:0>(v10432))
  t866 = (0x9 * extract<7:0>(v10432))
  t867 = (0xa * extract<7:0>(v10432))
  t868 = (0xb * extract<7:0>(v10432))
  t869 = (0xc * extract<7:0>(v10432))
  t870 = (0xd * extract<7:0>(v10432))
  t871 = (0xe * extract<7:0>(v10432))
  t872 = (0xf * extract<7:0>(v10432))
  t873 = (0x10 * extract<7:0>(v10432))
  t874 = (0x11 * extract<7:0>(v10432))
  t875 = (0x12 * extract<7:0>(v10432))
  t876 = (0x13 * extract<7:0>(v10432))
  t877 = (0x14 * extract<7:0>(v10432))
  t878 = (0x15 * extract<7:0>(v10432))
  t879 = (0x16 * extract<7:0>(v10432))
  t880 = (0x17 * extract<7:0>(v10432))
  t881 = (0x18 * extract<7:0>(v10432))
  t882 = (0x19 * extract<7:0>(v10432))
  t883 = (0x1a * extract<7:0>(v10432))
  t884 = (0x1b * extract<7:0>(v10432))
  t885 = (0x1c * extract<7:0>(v10432))
  t886 = (0x1d * extract<7:0>(v10432))
  t887 = (0x1e * extract<7:0>(v10432))
  t888 = (0x1f * extract<7:0>(v10432))
  t889 = (0x20 * extract<7:0>(v10432))
  t890 = (0x21 * extract<7:0>(v10432))
  t891 = (0x22 * extract<7:0>(v10432))
  t892 = (0x23 * extract<7:0>(v10432))
  t893 = (0x24 * extract<7:0>(v10432))
  t894 = (0x25 * extract<7:0>(v10432))
  t895 = (0x26 * extract<7:0>(v10432))
  t896 = (0x27 * extract<7:0>(v10432))
  t897 = (0x28 * extract<7:0>(v10432))
  t898 = (0x29 * extract<7:0>(v10432))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14153822b: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1411cb864: mov rbp, rsp
    rbp = v2783;

    // 0x1411cb86e: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1411cb879: mov r9, qword ptr [r12 + 0xc0]
    r9 = v2390;

    // 0x1411cb881: mov r10, qword ptr [r12 + 0x1a0]
    r10 = v2744;

    // 0x1411cb8c2: mov r8, rsi
    r8 = v2874;

    // 0x1411cb8cc: mov rdx, r14
    rdx = v2878;

    // 0x1411cb8d2: mov rsi, rdx
    rsi = v2882;

    // 0x1411cb8e9: mov rbx, r8
    rbx = v2876;

    // 0x1411cb900: mov r11, r8
    r11 = v2933;

    // 0x1411cb913: sub rsi, rdi
    rsi = v2946;

    // 0x1411cb923: mov rsi, qword ptr [r12 + 8]
    rsi = v2048;

    // 0x1411cb92f: add rcx, rdi
    rcx = v2985;

    // 0x1411cb932: mov rsi, qword ptr [r12 + 0x30]
    rsi = v2050;

    // 0x1411cb93f: add rcx, r8
    rcx = v2993;

    // 0x1411cb94b: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x1411cb957: mov rsi, qword ptr [r12 + 0x88]
    rsi = v2058;

    // 0x1411cb963: mov rdi, qword ptr [r12 + 0xa8]
    rdi = v2315;

    // 0x1411cb96b: mov rsi, qword ptr [r12 + 0xe8]
    rsi = v2051;

    // 0x1411cb977: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2406;

    // 0x1411cb986: mov rax, qword ptr [r12 + 0x100]
    rax = v2055;

    // 0x1411cb992: mov rsi, qword ptr [r12 + 0x158]
    rsi = v2059;

    // 0x1411cb99e: mov rsi, qword ptr [r12 + 0x170]
    rsi = v2049;

    // 0x1411cb9ad: mov r13, qword ptr [r12 + 0x198]
    r13 = v2729;

    // 0x1411cba09: add rax, rcx
    rax = v3140;

    // 0x1411cba26: mov rcx, rdi
    rcx = v3065;

    // 0x1411cba4d: sub rcx, rdx
    rcx = v3279;

    // 0x1411cba67: add rax, rdx
    rax = v3305;

    // 0x1411cba6e: add rax, rsi
    rax = v3324;

    // 0x1411cbaa3: add rsi, rcx
    rsi = v3357;

    // 0x1411cbae9: sub rdx, rcx
    rdx = v3474;

    // 0x1411cbafc: add rsi, rcx
    rsi = v3504;

    // 0x1411cbb0a: add rsi, rax
    rsi = v3512;

    // 0x1411cbb21: mov rax, r13
    rax = v3132;

    // 0x1411cbb3b: mov r14, rbx
    r14 = v2914;

    // 0x1411cbb52: mov rbx, r10
    rbx = v2820;

    // 0x1411cbb5c: sub rsi, rdx
    rsi = v3630;

    // 0x1411cbb6f: add rcx, rdx
    rcx = v3656;

    // 0x1411cbb7f: mov r9, rdx
    r9 = v3674;

    // 0x1411cbb8c: mov rsi, r15
    rsi = v3136;

    // 0x1411cbb8f: xor rsi, rdx
    rsi = v3684;

    // 0x1411cbb96: mov rcx, rsi
    rcx = v3695;

    // 0x1411cbb9d: mov rdi, rsi
    rdi = v3695;

    // 0x1411cbbab: add r9, rax
    r9 = v3682;

    // 0x1411cbbbc: mov r11, rdi
    r11 = v3754;

    // 0x1411cbbc9: mov rsi, r15
    rsi = v3136;

    // 0x1411cbbcc: xor rsi, r10
    rsi = v3760;

    // 0x1411cbbd3: mov rcx, rsi
    rcx = v3771;

    // 0x1411cbbda: mov rax, rsi
    rax = v3771;

    // 0x1411cbbee: mov r8, r15
    r8 = v3136;

    // 0x1411cbbf1: xor r8, rdi
    r8 = v3800;

    // 0x1411cbbf8: mov rcx, r8
    rcx = v3811;

    // 0x1411cbbff: mov r9, r8
    r9 = v3811;

    // 0x1411cbc27: mov rdi, rcx
    rdi = v3871;

    // 0x1411cbc42: mov rdx, r15
    rdx = v3136;

    // 0x1411cbc45: xor rdx, r9
    rdx = v3891;

    // 0x1411cbc4c: mov rcx, rdx
    rcx = v3913;

    // 0x1411cbc53: mov rsi, rdx
    rsi = v3913;

    // 0x1411cbc92: mov r11, rdx
    r11 = v4000;

    // 0x1411cbca7: xor r15, rsi
    r15 = v4026;

    // 0x1411cbcae: mov rcx, r15
    rcx = v4035;

    // 0x1411cbcb5: mov r8, r15
    r8 = v4035;

    // 0x1411cbce7: mov r9, rax
    r9 = v4106;

    // 0x1411cbcfb: mov r10, qword ptr [rbp - 0xd0]
    r10 = v3039;

    // 0x1411cbd02: mov rax, r10
    rax = v4128;

    // 0x1411cbd05: xor rax, rsi
    rax = t1;

    // 0x1411cbd08: imul rax, rsi
    rax = t2;

    // 0x1411cbd0c: mov rcx, rax
    rcx = v4139;

    // 0x1411cbd0f: shr rcx, 0x3c
    rcx = t3;

    // 0x1411cbd13: mov rdx, rax
    rdx = v4139;

    // 0x1411cbd16: shr rdx, 0x20
    rdx = t4;

    // 0x1411cbd1a: shr rdx, cl
    rdx = t5;

    // 0x1411cbd1d: xor rdx, rax
    rdx = t6;

    // 0x1411cbd2a: mov r8, r10
    r8 = v4128;

    // 0x1411cbd2d: xor r8, rdi
    r8 = t7;

    // 0x1411cbd30: imul r8, rdi
    r8 = t8;

    // 0x1411cbd34: mov rcx, r8
    rcx = v4186;

    // 0x1411cbd37: shr rcx, 0x3c
    rcx = t9;

    // 0x1411cbd3b: mov rax, r8
    rax = v4186;

    // 0x1411cbd3e: shr rax, 0x20
    rax = t10;

    // 0x1411cbd42: shr rax, cl
    rax = t11;

    // 0x1411cbd45: imul rdx, rsi
    rdx = t12;

    // 0x1411cbd49: xor rax, r8
    rax = t13;

    // 0x1411cbd4c: imul rax, rdi
    rax = t14;

    // 0x1411cbd50: xor rdx, rax
    rdx = t15;

    // 0x1411cbd5d: mov rdi, r10
    rdi = v4128;

    // 0x1411cbd60: xor rdi, rsi
    rdi = t16;

    // 0x1411cbd63: imul rdi, rsi
    rdi = t17;

    // 0x1411cbd67: mov rcx, rdi
    rcx = v4248;

    // 0x1411cbd6a: shr rcx, 0x3c
    rcx = t18;

    // 0x1411cbd6e: mov r8, rdi
    r8 = v4248;

    // 0x1411cbd71: shr r8, 0x20
    r8 = t19;

    // 0x1411cbd75: shr r8, cl
    r8 = t20;

    // 0x1411cbd82: xor rcx, rdx
    rcx = t21;

    // 0x1411cbd85: xor r8, rdi
    r8 = t22;

    // 0x1411cbd88: imul r8, rsi
    r8 = t23;

    // 0x1411cbd8c: xor r8, rax
    r8 = t24;

    // 0x1411cbd99: xor rdx, r8
    rdx = t25;

    // 0x1411cbd9c: or rdx, rcx
    rdx = t26;

    // 0x1411cbda9: mov rdi, r10
    rdi = v4128;

    // 0x1411cbdac: xor rdi, rsi
    rdi = t27;

    // 0x1411cbdaf: imul rdi, rsi
    rdi = t28;

    // 0x1411cbdb3: mov rcx, rdi
    rcx = v4331;

    // 0x1411cbdb6: shr rcx, 0x3c
    rcx = t29;

    // 0x1411cbdba: mov r8, rdi
    r8 = v4331;

    // 0x1411cbdbd: shr r8, 0x20
    r8 = t30;

    // 0x1411cbdc1: shr r8, cl
    r8 = t31;

    // 0x1411cbdc4: xor r8, rdi
    r8 = t32;

    // 0x1411cbdc7: imul r8, rsi
    r8 = t33;

    // 0x1411cbdcb: xor r8, rax
    r8 = t34;

    // 0x1411cbdd8: xor rax, r8
    rax = t35;

    // 0x1411cbdec: or rax, rdx
    rax = t36;

    // 0x1411cbdef: sete al
    rax = t37;

    // 0x1411cbdf9: mov r14, qword ptr [rbp - 0x58]
    r14 = v3093;

    // 0x1411cbdfd: or ecx, r14d
    rcx = t38;

    // 0x1411cbe00: lea r9d, [r14 + r13]
    r9 = t39;

    // 0x1411cbe04: mov rsi, r14
    rsi = v4444;

    // 0x1411cbe07: mov eax, r9d
    rax = t39;

    // 0x1411cbe0a: sub r9d, ecx
    r9 = t40;

    // 0x1411cbe1e: and eax, ecx
    rax = t41;

    // 0x1411cbe20: mov edi, r9d
    rdi = t40;

    // 0x1411cbe23: and edi, ecx
    rdi = t42;

    // 0x1411cbe25: mov rcx, rdi
    rcx = v4503;

    // 0x1411cbe34: mov edi, r9d
    rdi = t40;

    // 0x1411cbe37: and edi, r10d
    rdi = t43;

    // 0x1411cbe3a: shl edi, 0xc
    rdi = t44;

    // 0x1411cbe3d: shl r9d, 0xc
    r9 = t45;

    // 0x1411cbe46: and r9d, ebx
    r9 = t46;

    // 0x1411cbe49: or r9d, edi
    r9 = t47;

    // 0x1411cbe4c: mov r15, r9
    r15 = v4553;

    // 0x1411cbe56: mov r8d, ecx
    r8 = t42;

    // 0x1411cbe59: mov r11, rcx
    r11 = v4510;

    // 0x1411cbe60: shr r8d, 0x12
    r8 = t48;

    // 0x1411cbe64: mov rcx, r13
    rcx = v3132;

    // 0x1411cbe78: mov r12, rsi
    r12 = v4457;

    // 0x1411cbe7b: shr r12, 0x1e
    r12 = t49;

    // 0x1411cbe7f: lea ebx, [rcx + r12]
    rbx = t50;

    // 0x1411cbe83: or ecx, r12d
    rcx = t51;

    // 0x1411cbe8b: seta r9b
    r9 = t52;

    // 0x1411cbe94: seta sil
    rsi = t53;

    // 0x1411cbe98: add ebx, r9d
    rbx = t54;

    // 0x1411cbe9b: mov edx, ebx
    rdx = t54;

    // 0x1411cbe9d: and edx, r14d
    rdx = t55;

    // 0x1411cbea0: sub ebx, ecx
    rbx = t56;

    // 0x1411cbea2: sub ebx, esi
    rbx = t57;

    // 0x1411cbea4: mov eax, ebx
    rax = t57;

    // 0x1411cbea6: and eax, r14d
    rax = t58;

    // 0x1411cbea9: and r10d, ebx
    r10 = t59;

    // 0x1411cbeac: shl r10d, 0xc
    r10 = t60;

    // 0x1411cbeb6: seta r11b
    r11 = t61;

    // 0x1411cbec1: mov r15d, ebx
    r15 = t57;

    // 0x1411cbec4: shl r15d, 0xc
    r15 = t62;

    // 0x1411cbecd: and r15d, edi
    r15 = t63;

    // 0x1411cbed0: or r15d, r10d
    r15 = t64;

    // 0x1411cbed3: or r8d, r15d
    r8 = t65;

    // 0x1411cbedd: add r11d, r8d
    r11 = t66;

    // 0x1411cbee7: mov edi, r11d
    rdi = t66;

    // 0x1411cbeea: and edi, r14d
    rdi = t67;

    // 0x1411cbef3: shl r11, 0x1e
    r11 = t68;

    // 0x1411cbef7: mov r14d, eax
    r14 = t58;

    // 0x1411cbefa: shr r14d, 0x12
    r14 = t69;

    // 0x1411cbf04: seta r8b
    r8 = t70;

    // 0x1411cbf0b: adc r8d, r14d
    r8 = t71;

    // 0x1411cbf15: mov r14, qword ptr [rbp - 0xc0]
    r14 = v3132;

    // 0x1411cbf20: mov r15, qword ptr [rbp - 0x58]
    r15 = v3093;

    // 0x1411cbf24: shr r15, 0x3c
    r15 = t72;

    // 0x1411cbf2b: or r10b, r15b
    r10 = t73;

    // 0x1411cbf31: seta r13b
    r13 = t74;

    // 0x1411cbf35: add r12d, r9d
    r12 = t75;

    // 0x1411cbf3f: sete r12b
    r12 = t76;

    // 0x1411cbf43: and r9b, r12b
    r9 = t77;

    // 0x1411cbf46: or r9b, r13b
    r9 = t78;

    // 0x1411cbf4b: seta al
    rax = t79;

    // 0x1411cbf4e: add ecx, esi
    rcx = t80;

    // 0x1411cbf50: neg ecx
    rcx = t81;

    // 0x1411cbf58: sete cl
    rcx = t82;

    // 0x1411cbf5b: add r14b, r15b
    r14 = t83;

    // 0x1411cbf5e: add r14b, r9b
    r14 = t84;

    // 0x1411cbf61: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v4553;

    // 0x1411cbf68: add rdx, r11
    rdx = t85;

    // 0x1411cbf75: and r9, rdx
    r9 = t86;

    // 0x1411cbf78: mov rdx, r8
    rdx = v4897;

    // 0x1411cbf7b: shl rdx, 0x3c
    rdx = t87;

    // 0x1411cbf7f: or r9, rdx
    r9 = t88;

    // 0x1411cbf82: and sil, cl
    rsi = t89;

    // 0x1411cbf85: or sil, al
    rsi = t90;

    // 0x1411cbf92: mov rdi, r9
    rdi = v5066;

    // 0x1411cbf95: xor rdi, rax
    rdi = t91;

    // 0x1411cbf98: imul rdi, rax
    rdi = t92;

    // 0x1411cbf9c: mov rcx, rdi
    rcx = v5098;

    // 0x1411cbf9f: shr rcx, 0x3c
    rcx = t93;

    // 0x1411cbfa3: mov rdx, rdi
    rdx = v5098;

    // 0x1411cbfa6: shr rdx, 0x20
    rdx = t94;

    // 0x1411cbfaa: shr rdx, cl
    rdx = t95;

    // 0x1411cbfad: add sil, r10b
    rsi = t96;

    // 0x1411cbfb0: sub r14b, sil
    r14 = t97;

    // 0x1411cbfb3: xor rdx, rdi
    rdx = t98;

    // 0x1411cbfb6: imul rdx, rax
    rdx = t99;

    // 0x1411cbfc4: mov rdi, r9
    rdi = v5066;

    // 0x1411cbfc7: xor rdi, rsi
    rdi = t100;

    // 0x1411cbfca: imul rdi, rsi
    rdi = t101;

    // 0x1411cbfce: mov rcx, rdi
    rcx = v5165;

    // 0x1411cbfd1: shr rcx, 0x3c
    rcx = t102;

    // 0x1411cbfd5: mov rax, rdi
    rax = v5165;

    // 0x1411cbfd8: shr rax, 0x20
    rax = t103;

    // 0x1411cbfdc: shr rax, cl
    rax = t104;

    // 0x1411cbfdf: xor rax, rdi
    rax = t105;

    // 0x1411cbfe2: imul rax, rsi
    rax = t106;

    // 0x1411cbfe6: xor rdx, rax
    rdx = t107;

    // 0x1411cbff3: mov r10, r9
    r10 = v5066;

    // 0x1411cbff6: xor r10, rdi
    r10 = t108;

    // 0x1411cbff9: imul r10, rdi
    r10 = t109;

    // 0x1411cbffd: mov rcx, r10
    rcx = v5223;

    // 0x1411cc000: shr rcx, 0x3c
    rcx = t110;

    // 0x1411cc004: mov rsi, r10
    rsi = v5223;

    // 0x1411cc007: shr rsi, 0x20
    rsi = t111;

    // 0x1411cc00b: shr rsi, cl
    rsi = t112;

    // 0x1411cc018: xor r15, rdx
    r15 = t113;

    // 0x1411cc01b: xor rsi, r10
    rsi = t114;

    // 0x1411cc01e: imul rsi, rdi
    rsi = t115;

    // 0x1411cc022: xor rsi, rax
    rsi = t116;

    // 0x1411cc02f: xor r9, rdx
    r9 = t117;

    // 0x1411cc032: imul r9, rdx
    r9 = t118;

    // 0x1411cc036: mov rcx, r9
    rcx = v5288;

    // 0x1411cc039: shr rcx, 0x3c
    rcx = t119;

    // 0x1411cc03d: mov rdi, r9
    rdi = v5288;

    // 0x1411cc040: shr rdi, 0x20
    rdi = t120;

    // 0x1411cc044: shr rdi, cl
    rdi = t121;

    // 0x1411cc051: xor rcx, rsi
    rcx = t122;

    // 0x1411cc054: or rcx, r15
    rcx = t123;

    // 0x1411cc057: xor rdi, r9
    rdi = t124;

    // 0x1411cc05a: imul rdi, rdx
    rdi = t125;

    // 0x1411cc05e: xor rdi, rax
    rdi = t126;

    // 0x1411cc06b: xor rax, rdi
    rax = t127;

    // 0x1411cc06e: or rax, rcx
    rax = t128;

    // 0x1411cc071: sete al
    rax = t129;

    // 0x1411cc074: mov rdx, qword ptr [rbp - 0x38]
    rdx = v4429;

    // 0x1411cc078: lea ecx, [rax + rdx]
    rcx = t130;

    // 0x1411cc07b: or al, dl
    rax = t131;

    // 0x1411cc07d: mov rsi, rdx
    rsi = v5369;

    // 0x1411cc080: mov edx, ecx
    rdx = t130;

    // 0x1411cc082: sub dl, al
    rdx = t132;

    // 0x1411cc087: seta al
    rax = t133;

    // 0x1411cc08c: sbb al, 0
    rax = t134;

    // 0x1411cc08e: shl al, 5
    rax = t135;

    // 0x1411cc091: and dl, 0x1f
    rdx = t136;

    // 0x1411cc094: or dl, al
    rdx = t137;

    // 0x1411cc096: movzx r13d, dl
    r13 = t138;

    // 0x1411cc0a4: mov rsi, r13
    rsi = v5442;

    // 0x1411cc0a7: xor rsi, rdx
    rsi = t139;

    // 0x1411cc0aa: imul rsi, rdx
    rsi = t140;

    // 0x1411cc0ae: mov rcx, rsi
    rcx = v5455;

    // 0x1411cc0b1: shr rcx, 0x3c
    rcx = t141;

    // 0x1411cc0b5: mov rax, rsi
    rax = v5455;

    // 0x1411cc0b8: shr rax, 0x20
    rax = t142;

    // 0x1411cc0bc: shr rax, cl
    rax = t143;

    // 0x1411cc0bf: xor rax, rsi
    rax = t144;

    // 0x1411cc0c2: imul rax, rdx
    rax = t145;

    // 0x1411cc0d0: mov rsi, r13
    rsi = v5442;

    // 0x1411cc0d3: xor rsi, rdx
    rsi = t146;

    // 0x1411cc0d6: imul rsi, rdx
    rsi = t147;

    // 0x1411cc0da: mov rcx, rsi
    rcx = v5506;

    // 0x1411cc0dd: shr rcx, 0x3c
    rcx = t148;

    // 0x1411cc0e1: mov rdi, rsi
    rdi = v5506;

    // 0x1411cc0e4: shr rdi, 0x20
    rdi = t149;

    // 0x1411cc0e8: shr rdi, cl
    rdi = t150;

    // 0x1411cc0eb: xor rdi, rsi
    rdi = t151;

    // 0x1411cc0ee: imul rdi, rdx
    rdi = t152;

    // 0x1411cc0f2: xor rdi, rax
    rdi = t153;

    // 0x1411cc0fc: mov rcx, rdi
    rcx = v5546;

    // 0x1411cc0ff: mov r10, qword ptr [rbp - 0x10]
    r10 = v4387;

    // 0x1411cc103: sub rcx, r10
    rcx = v5564;

    // 0x1411cc110: add rdx, rcx
    rdx = t154;

    // 0x1411cc118: mov r9, rdx
    r9 = v5586;

    // 0x1411cc125: mov r8, qword ptr [rbp - 0x28]
    r8 = v3026;

    // 0x1411cc129: mov rdi, r8
    rdi = v5594;

    // 0x1411cc133: mov rcx, rdi
    rcx = v5605;

    // 0x1411cc13a: mov rsi, rdi
    rsi = v5605;

    // 0x1411cc144: add r9, r10
    r9 = v5566;

    // 0x1411cc15c: mov rdi, r8
    rdi = v5594;

    // 0x1411cc166: mov rcx, rdi
    rcx = v5675;

    // 0x1411cc16d: mov r15, rdi
    r15 = v5675;

    // 0x1411cc188: sub rcx, r9
    rcx = v5715;

    // 0x1411cc1b4: mov rdi, r8
    rdi = v5594;

    // 0x1411cc1be: mov rcx, rdi
    rcx = v5779;

    // 0x1411cc1c5: mov r15, rdi
    r15 = v5779;

    // 0x1411cc1e3: mov rdx, r8
    rdx = v5594;

    // 0x1411cc1ed: mov rcx, rdx
    rcx = v5837;

    // 0x1411cc1f0: mov r8, rdx
    r8 = v5837;

    // 0x1411cc1f7: mov rdi, rdx
    rdi = v5837;

    // 0x1411cc218: shl rbx, 0x1e
    rbx = t155;

    // 0x1411cc21c: mov r8, qword ptr [rbp - 0x20]
    r8 = v4510;

    // 0x1411cc220: or r8, rbx
    r8 = t156;

    // 0x1411cc223: movzx ecx, r14b
    rcx = t157;

    // 0x1411cc227: shl rcx, 0x3c
    rcx = t158;

    // 0x1411cc235: and r8, rsi
    r8 = t159;

    // 0x1411cc238: or r8, rcx
    r8 = t160;

    // 0x1411cc245: mov r14, r8
    r14 = v5931;

    // 0x1411cc248: xor r14, rbx
    r14 = t161;

    // 0x1411cc24b: imul r14, rbx
    r14 = t162;

    // 0x1411cc24f: mov rcx, r14
    rcx = v5949;

    // 0x1411cc252: shr rcx, 0x3c
    rcx = t163;

    // 0x1411cc256: mov rsi, r14
    rsi = v5949;

    // 0x1411cc259: shr rsi, 0x20
    rsi = t164;

    // 0x1411cc25d: shr rsi, cl
    rsi = t165;

    // 0x1411cc26d: xor rsi, r14
    rsi = t166;

    // 0x1411cc270: imul rsi, rbx
    rsi = t167;

    // 0x1411cc27e: mov rbx, r8
    rbx = v5931;

    // 0x1411cc281: xor rbx, rdi
    rbx = t168;

    // 0x1411cc284: imul rbx, rdi
    rbx = t169;

    // 0x1411cc288: mov rcx, rbx
    rcx = v6009;

    // 0x1411cc28b: shr rcx, 0x3c
    rcx = t170;

    // 0x1411cc28f: mov r14, rbx
    r14 = v6009;

    // 0x1411cc292: shr r14, 0x20
    r14 = t171;

    // 0x1411cc296: shr r14, cl
    r14 = t172;

    // 0x1411cc299: xor r14, rbx
    r14 = t173;

    // 0x1411cc29c: imul r14, rdi
    r14 = t174;

    // 0x1411cc2a0: xor r14, rsi
    r14 = t175;

    // 0x1411cc2ad: xor rcx, r14
    rcx = t176;

    // 0x1411cc2b0: mov r15, rcx
    r15 = v6058;

    // 0x1411cc2c4: mov rbx, r8
    rbx = v5931;

    // 0x1411cc2c7: xor rbx, rdi
    rbx = t177;

    // 0x1411cc2ca: imul rbx, rdi
    rbx = t178;

    // 0x1411cc2ce: mov rcx, rbx
    rcx = v6089;

    // 0x1411cc2d1: shr rcx, 0x3c
    rcx = t179;

    // 0x1411cc2d5: mov r14, rbx
    r14 = v6089;

    // 0x1411cc2d8: shr r14, 0x20
    r14 = t180;

    // 0x1411cc2dc: shr r14, cl
    r14 = t181;

    // 0x1411cc2df: xor r14, rbx
    r14 = t182;

    // 0x1411cc2e2: imul r14, rdi
    r14 = t183;

    // 0x1411cc2e6: xor r14, rsi
    r14 = t184;

    // 0x1411cc2f3: xor rcx, r14
    rcx = t185;

    // 0x1411cc2f6: mov r12, rcx
    r12 = v6138;

    // 0x1411cc30a: xor r8, rdi
    r8 = t186;

    // 0x1411cc30d: imul r8, rdi
    r8 = t187;

    // 0x1411cc311: mov rcx, r8
    rcx = v6167;

    // 0x1411cc314: shr rcx, 0x3c
    rcx = t188;

    // 0x1411cc318: mov rbx, r8
    rbx = v6167;

    // 0x1411cc31b: shr rbx, 0x20
    rbx = t189;

    // 0x1411cc31f: shr rbx, cl
    rbx = t190;

    // 0x1411cc322: xor rbx, r8
    rbx = t191;

    // 0x1411cc325: imul rbx, rdi
    rbx = t192;

    // 0x1411cc329: xor rbx, rsi
    rbx = t193;

    // 0x1411cc338: xor rcx, rbx
    rcx = t194;

    // 0x1411cc342: sete sil
    rsi = t195;

    // 0x1411cc350: mov r8, r13
    r8 = v5442;

    // 0x1411cc353: xor r8, rdi
    r8 = t196;

    // 0x1411cc356: imul r8, rdi
    r8 = t197;

    // 0x1411cc35a: mov rcx, r8
    rcx = v6254;

    // 0x1411cc35d: shr rcx, 0x3c
    rcx = t198;

    // 0x1411cc361: mov r14, r8
    r14 = v6254;

    // 0x1411cc364: shr r14, 0x20
    r14 = t199;

    // 0x1411cc368: shr r14, cl
    r14 = t200;

    // 0x1411cc36b: xor r14, r8
    r14 = t201;

    // 0x1411cc36e: imul r14, rdi
    r14 = t202;

    // 0x1411cc372: xor r14, rax
    r14 = t203;

    // 0x1411cc386: sete dil
    rdi = t204;

    // 0x1411cc390: setne bl
    rbx = t205;

    // 0x1411cc39d: mov r8, r13
    r8 = v5442;

    // 0x1411cc3a0: xor r8, rdi
    r8 = t206;

    // 0x1411cc3a3: imul r8, rdi
    r8 = t207;

    // 0x1411cc3a7: mov rcx, r8
    rcx = v6347;

    // 0x1411cc3aa: shr rcx, 0x3c
    rcx = t208;

    // 0x1411cc3ae: mov r14, r8
    r14 = v6347;

    // 0x1411cc3b1: shr r14, 0x20
    r14 = t209;

    // 0x1411cc3b5: shr r14, cl
    r14 = t210;

    // 0x1411cc3b8: xor r14, r8
    r14 = t211;

    // 0x1411cc3bb: imul r14, rdi
    r14 = t212;

    // 0x1411cc3bf: xor r14, rax
    r14 = t213;

    // 0x1411cc3cf: xor rcx, r14
    rcx = t214;

    // 0x1411cc3d9: setne r8b
    r8 = t215;

    // 0x1411cc3e7: xor r13, rdi
    r13 = t216;

    // 0x1411cc3ea: imul r13, rdi
    r13 = t217;

    // 0x1411cc3ee: mov rcx, r13
    rcx = v6432;

    // 0x1411cc3f1: shr rcx, 0x3c
    rcx = t218;

    // 0x1411cc3f5: mov r14, r13
    r14 = v6432;

    // 0x1411cc3f8: shr r14, 0x20
    r14 = t219;

    // 0x1411cc3fc: shr r14, cl
    r14 = t220;

    // 0x1411cc409: mov r10, qword ptr [rbp - 0x18]
    r10 = v3336;

    // 0x1411cc411: xor r14, r13
    r14 = t221;

    // 0x1411cc414: imul r14, rdi
    r14 = t222;

    // 0x1411cc418: xor r14, rax
    r14 = t223;

    // 0x1411cc427: xor rax, r14
    rax = t224;

    // 0x1411cc431: setne dil
    rdi = t225;

    // 0x1411cc44f: mov rdx, r12
    rdx = v6145;

    // 0x1411cc452: or rdx, r15
    rdx = t226;

    // 0x1411cc455: sete cl
    rcx = t227;

    // 0x1411cc458: and esi, ecx
    rsi = t228;

    // 0x1411cc45a: or ebx, esi
    rbx = t229;

    // 0x1411cc45c: or edi, r8d
    rdi = t230;

    // 0x1411cc45f: or edi, ebx
    rdi = t231;

    // 0x1411cc463: mov r8, rdi
    r8 = v6605;

    // 0x1411cc474: mov rsi, r10
    rsi = v6465;

    // 0x1411cc477: xor rsi, rdx
    rsi = v6625;

    // 0x1411cc47e: mov rcx, rsi
    rcx = v6636;

    // 0x1411cc485: mov rax, rsi
    rax = v6636;

    // 0x1411cc49c: mov rdi, r10
    rdi = v6465;

    // 0x1411cc49f: mov r14, r10
    r14 = v6465;

    // 0x1411cc4a2: xor rdi, rsi
    rdi = v6672;

    // 0x1411cc4a9: mov rcx, rdi
    rcx = v6685;

    // 0x1411cc4b0: mov r9, rdi
    r9 = v6685;

    // 0x1411cc4c5: mov rdx, qword ptr [rbp - 0x10]
    rdx = v5717;

    // 0x1411cc4cd: mov rbx, qword ptr [rbp - 0xb0]
    rbx = v3200;

    // 0x1411cc4d6: mov r10, qword ptr [rbp - 0x40]
    r10 = v2820;

    // 0x1411cc4dd: mov r15, qword ptr [rbp - 0x30]
    r15 = v5634;

    // 0x1411cc4e5: mov r12, rdx
    r12 = v6731;

    // 0x1411cc4f6: sub r8, r11
    r8 = v6765;

    // 0x1411cc52a: mov rdi, r14
    rdi = v6676;

    // 0x1411cc52d: xor rdi, rsi
    rdi = v6828;

    // 0x1411cc534: mov rcx, rdi
    rcx = v6839;

    // 0x1411cc53b: mov r9, rdi
    r9 = v6839;

    // 0x1411cc575: mov r9, r14
    r9 = v6676;

    // 0x1411cc57c: xor r9, rdi
    r9 = v6922;

    // 0x1411cc583: mov rcx, r9
    rcx = v6944;

    // 0x1411cc58a: mov rbx, r9
    rbx = v6944;

    // 0x1411cc5be: mov r9, rcx
    r9 = v7022;

    // 0x1411cc5cf: mov rsi, r14
    rsi = v6676;

    // 0x1411cc5d2: xor rsi, rdx
    rsi = v7042;

    // 0x1411cc5d9: mov rcx, rsi
    rcx = v7053;

    // 0x1411cc5e0: mov rdi, rsi
    rdi = v7053;

    // 0x1411cc5f4: sub rdi, r15
    rdi = v7093;

    // 0x1411cc5f7: sub rdi, r12
    rdi = v7100;

    // 0x1411cc5fa: sub rdi, r8
    rdi = v7108;

    // 0x1411cc61c: sub rsi, rbx
    rsi = v7140;

    // 0x1411cc61f: sub rsi, r11
    rsi = v7142;

    // 0x1411cc630: imul rdi, qword ptr [rbp - 0x70]
    rdi = t232;

    // 0x1411cc63f: mov r14, rdi
    r14 = v7162;

    // 0x1411cc642: xor r14, r9
    r14 = t233;

    // 0x1411cc645: imul r14, r9
    r14 = t234;

    // 0x1411cc649: mov rcx, r14
    rcx = v7177;

    // 0x1411cc64c: shr rcx, 0x3c
    rcx = t235;

    // 0x1411cc650: mov rax, r14
    rax = v7177;

    // 0x1411cc653: shr rax, 0x20
    rax = t236;

    // 0x1411cc657: shr rax, cl
    rax = t237;

    // 0x1411cc65a: xor rax, r14
    rax = t238;

    // 0x1411cc667: mov r15, rdi
    r15 = v7162;

    // 0x1411cc66a: xor r15, r14
    r15 = t239;

    // 0x1411cc66d: imul r15, r14
    r15 = t240;

    // 0x1411cc671: mov rcx, r15
    rcx = v7224;

    // 0x1411cc674: shr rcx, 0x3c
    rcx = t241;

    // 0x1411cc678: mov r12, r15
    r12 = v7224;

    // 0x1411cc67b: shr r12, 0x20
    r12 = t242;

    // 0x1411cc67f: shr r12, cl
    r12 = t243;

    // 0x1411cc682: imul rax, r9
    rax = t244;

    // 0x1411cc686: xor r12, r15
    r12 = t245;

    // 0x1411cc689: imul r12, r14
    r12 = t246;

    // 0x1411cc68d: mov r13, qword ptr [rbp - 0xb8]
    r13 = v2935;

    // 0x1411cc6a8: xor r12, rax
    r12 = t247;

    // 0x1411cc6bb: sete r9b
    r9 = t248;

    // 0x1411cc6bf: mov r10d, r9d
    r10 = t249;

    // 0x1411cc6d3: mov r14, rdi
    r14 = v7162;

    // 0x1411cc6d6: xor r14, r9
    r14 = t250;

    // 0x1411cc6d9: imul r14, r9
    r14 = t251;

    // 0x1411cc6dd: mov rcx, r14
    rcx = v7343;

    // 0x1411cc6e0: shr rcx, 0x3c
    rcx = t252;

    // 0x1411cc6e4: mov r15, r14
    r15 = v7343;

    // 0x1411cc6e7: shr r15, 0x20
    r15 = t253;

    // 0x1411cc6eb: shr r15, cl
    r15 = t254;

    // 0x1411cc6ee: xor r15, r14
    r15 = t255;

    // 0x1411cc6f1: imul r15, r9
    r15 = t256;

    // 0x1411cc6f5: mov r9d, r10d
    r9 = t249;

    // 0x1411cc6fb: xor r15, rax
    r15 = t257;

    // 0x1411cc70e: sete r10b
    r10 = t258;

    // 0x1411cc723: mov r15, rdi
    r15 = v7162;

    // 0x1411cc726: xor r15, r14
    r15 = t259;

    // 0x1411cc729: imul r15, r14
    r15 = t260;

    // 0x1411cc72d: mov rcx, r15
    rcx = v7436;

    // 0x1411cc730: shr rcx, 0x3c
    rcx = t261;

    // 0x1411cc734: mov r12, r15
    r12 = v7436;

    // 0x1411cc737: shr r12, 0x20
    r12 = t262;

    // 0x1411cc73b: shr r12, cl
    r12 = t263;

    // 0x1411cc73e: xor r12, r15
    r12 = t264;

    // 0x1411cc741: imul r12, r14
    r12 = t265;

    // 0x1411cc745: xor r12, rax
    r12 = t266;

    // 0x1411cc75b: sete r14b
    r14 = t267;

    // 0x1411cc766: mov ecx, r10d
    rcx = t268;

    // 0x1411cc769: and ecx, r14d
    rcx = t269;

    // 0x1411cc76f: mov r14, rcx
    r14 = v7515;

    // 0x1411cc77c: xor rdi, r9
    rdi = t270;

    // 0x1411cc77f: imul rdi, r9
    rdi = t271;

    // 0x1411cc783: mov rcx, rdi
    rcx = v7533;

    // 0x1411cc786: shr rcx, 0x3c
    rcx = t272;

    // 0x1411cc78a: mov r10, rdi
    r10 = v7533;

    // 0x1411cc78d: shr r10, 0x20
    r10 = t273;

    // 0x1411cc791: shr r10, cl
    r10 = t274;

    // 0x1411cc794: xor r10, rdi
    r10 = t275;

    // 0x1411cc797: imul r10, r9
    r10 = t276;

    // 0x1411cc79b: xor r10, rax
    r10 = t277;

    // 0x1411cc7a5: mov rax, r10
    rax = v7573;

    // 0x1411cc7a8: sub rax, qword ptr [rbp - 0x30]
    rax = v7591;

    // 0x1411cc7ac: sub rax, qword ptr [rbp - 0x10]
    rax = v7593;

    // 0x1411cc7b0: sub rax, r8
    rax = v7601;

    // 0x1411cc7b3: sub rax, rdx
    rax = v7609;

    // 0x1411cc7b6: sub rax, rsi
    rax = v7617;

    // 0x1411cc7c3: add rdx, rax
    rdx = t278;

    // 0x1411cc7c6: add r11, qword ptr [rbp - 0xe8]
    r11 = v2805;

    // 0x1411cc7cd: add r11, rbx
    r11 = v7643;

    // 0x1411cc7d0: add r11, rsi
    r11 = v7651;

    // 0x1411cc7e0: mov rdi, rax
    rdi = v7669;

    // 0x1411cc7e7: mov rsi, qword ptr [rbp - 0x40]
    rsi = v2820;

    // 0x1411cc7f3: mov r12, qword ptr [rbp - 0x158]
    r12 = v3136;

    // 0x1411cc7fa: mov rax, r12
    rax = v7702;

    // 0x1411cc800: add rdi, rdx
    rdi = v7677;

    // 0x1411cc807: mov r8, qword ptr [rbp - 0x68]
    r8 = v2972;

    // 0x1411cc80b: sub r8, rax
    r8 = v7732;

    // 0x1411cc80e: mov rdi, qword ptr [rbp - 0x48]
    rdi = v4404;

    // 0x1411cc812: or rdi, qword ptr [rbp - 0x20]
    rdi = v6775;

    // 0x1411cc816: or rdi, qword ptr [rbp - 0xe0]
    rdi = v4106;

    // 0x1411cc81d: or rdi, qword ptr [rbp - 0x18]
    rdi = v7022;

    // 0x1411cc821: or rdi, qword ptr [rbp - 0x28]
    rdi = v6605;

    // 0x1411cc833: mov rdx, r12
    rdx = v7702;

    // 0x1411cc839: mov rcx, rdi
    rcx = v7765;

    // 0x1411cc83c: mov rsi, r8
    rsi = v7734;

    // 0x1411cc843: sub rdx, rax
    rdx = v7794;

    // 0x1411cc846: add rax, rcx
    rax = v7805;

    // 0x1411cc849: sub rdx, rcx
    rdx = v7809;

    // 0x1411cc84c: sub rsi, rcx
    rsi = v7803;

    // 0x1411cc84f: mov rcx, rsi
    rcx = v7833;

    // 0x1411cc852: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v7279;

    // 0x1411cc85d: add rax, rdx
    rax = v7845;

    // 0x1411cc860: sub rcx, rdx
    rcx = v7841;

    // 0x1411cc86e: add rcx, rax
    rcx = v7849;

    // 0x1411cc875: mov rax, qword ptr [rbp - 0x70]
    rax = v3106;

    // 0x1411cc879: mov rcx, qword ptr [rbp - 0x50]
    rcx = v3001;

    // 0x1411cc87d: sub rcx, rax
    rcx = t279;

    // 0x1411cc884: or r14, rsi
    r14 = v7843;

    // 0x1411cc895: imul rdx, rax
    rdx = t280;

    // 0x1411cc8a0: mov rsi, rdx
    rsi = v7935;

    // 0x1411cc8a3: sub rsi, rcx
    rsi = v7950;

    // 0x1411cc8a6: add rcx, rax
    rcx = v7899;

    // 0x1411cc8ad: add rsi, rcx
    rsi = v7960;

    // 0x1411cc8b4: mov rax, qword ptr [rbp - 0x60]
    rax = v3431;

    // 0x1411cc8bc: add rax, qword ptr [rbp - 0x188]
    rax = v3065;

    // 0x1411cc8c7: mov rax, r12
    rax = v7702;

    // 0x1411cc8ca: mov r15, qword ptr [rbp - 0x78]
    r15 = v3052;

    // 0x1411cc8ce: or rax, r15
    rax = v8018;

    // 0x1411cc8d1: lea rcx, [r12 + r15]
    rcx = v8018;

    // 0x1411cc8d5: mov rdx, rcx
    rdx = v8027;

    // 0x1411cc8e5: mov r8, r15
    r8 = v8018;

    // 0x1411cc8e8: and r8, rax
    r8 = t281;

    // 0x1411cc8eb: and rdx, rax
    rdx = t282;

    // 0x1411cc8ee: mov r9, r15
    r9 = v8018;

    // 0x1411cc8f1: mov r11, r15
    r11 = v8018;

    // 0x1411cc8f4: shr r9, 0x25
    r9 = t283;

    // 0x1411cc8f8: mov rsi, r12
    rsi = v7702;

    // 0x1411cc901: or ebx, r9d
    rbx = t284;

    // 0x1411cc907: adc esi, r9d
    rsi = t285;

    // 0x1411cc910: sbb esi, ebx
    rsi = t286;

    // 0x1411cc912: shl rsi, 0x25
    rsi = t287;

    // 0x1411cc916: or rsi, rcx
    rsi = v8128;

    // 0x1411cc919: mov rax, qword ptr [rbp - 0x80]
    rax = v3067;

    // 0x1411cc91d: sub rax, rsi
    rax = t288;

    // 0x1411cc92b: or eax, r11d
    rax = t289;

    // 0x1411cc92e: lea r10d, [r12 + r15]
    r10 = t290;

    // 0x1411cc932: mov ecx, r10d
    rcx = t290;

    // 0x1411cc935: sub r10d, eax
    r10 = t291;

    // 0x1411cc942: and ecx, ebx
    rcx = t292;

    // 0x1411cc944: and r10d, ebx
    r10 = t293;

    // 0x1411cc947: shr r11, 0x1b
    r11 = t294;

    // 0x1411cc94b: mov r8, r12
    r8 = v7702;

    // 0x1411cc958: lea eax, [r8 + r11]
    rax = t295;

    // 0x1411cc95c: or r8d, r11d
    r8 = t296;

    // 0x1411cc963: seta dil
    rdi = t297;

    // 0x1411cc96c: seta dl
    rdx = t298;

    // 0x1411cc96f: add eax, edi
    rax = t299;

    // 0x1411cc971: mov ecx, eax
    rcx = t299;

    // 0x1411cc973: and ecx, ebx
    rcx = t300;

    // 0x1411cc975: sub eax, r8d
    rax = t301;

    // 0x1411cc978: sub eax, edx
    rax = t302;

    // 0x1411cc97a: and ebx, eax
    rbx = t303;

    // 0x1411cc97c: shl rax, 0x1b
    rax = t304;

    // 0x1411cc980: or r10, rax
    r10 = t305;

    // 0x1411cc987: mov rax, r15
    rax = v8018;

    // 0x1411cc98a: shr rax, 0x36
    rax = t306;

    // 0x1411cc995: or r14d, eax
    r14 = t307;

    // 0x1411cc99d: seta al
    rax = t308;

    // 0x1411cc9aa: mov r13, qword ptr [rbp - 0x198]
    r13 = v3535;

    // 0x1411cc9b1: mov r15, qword ptr [rbp - 0x190]
    r15 = v3728;

    // 0x1411cc9bc: add r11d, edi
    r11 = t309;

    // 0x1411cc9c9: sete r9b
    r9 = t310;

    // 0x1411cc9cd: and r9d, edi
    r9 = t311;

    // 0x1411cc9d0: or r9d, eax
    r9 = t312;

    // 0x1411cc9d7: seta al
    rax = t313;

    // 0x1411cc9da: add r8d, edx
    r8 = t314;

    // 0x1411cc9dd: neg r8d
    r8 = t315;

    // 0x1411cc9e9: sete cl
    rcx = t316;

    // 0x1411cc9ec: and ecx, edx
    rcx = t317;

    // 0x1411cc9ee: or ecx, eax
    rcx = t318;

    // 0x1411cc9f0: add ecx, r14d
    rcx = t319;

    // 0x1411cc9f3: add r12d, dword ptr [rbp - 0x78]
    r12 = t320;

    // 0x1411cc9f7: add r12d, r9d
    r12 = t321;

    // 0x1411cc9fa: sub r12d, ecx
    r12 = t322;

    // 0x1411cca07: and r11, r10
    r11 = t323;

    // 0x1411cca0a: shl r12, 0x36
    r12 = t324;

    // 0x1411cca0e: sub r11, rsi
    r11 = t325;

    // 0x1411cca11: add r11, r12
    r11 = t326;

    // 0x1411cca14: mov rcx, qword ptr [rbp - 0x80]
    rcx = v8152;

    // 0x1411cca18: sub r11, rcx
    r11 = v8586;

    // 0x1411cca1b: mov r9, qword ptr [rbp - 0x10]
    r9 = v7915;

    // 0x1411cca23: add r11, rcx
    r11 = v8594;

    // 0x1411cca26: add r11, rsi
    r11 = v8135;

    // 0x1411cca33: mov rax, qword ptr [rbp - 0xc0]
    rax = v3132;

    // 0x1411cca3e: mov r8, qword ptr [rbp - 0x1c0]
    r8 = v3080;

    // 0x1411cca45: sub rax, r8
    rax = v8628;

    // 0x1411cca48: mov r14, qword ptr [rbp - 0x48]
    r14 = v4404;

    // 0x1411cca54: sub rsi, rcx
    rsi = v8630;

    // 0x1411cca5c: add rax, rsi
    rax = v8660;

    // 0x1411cca62: mov rdx, rax
    rdx = v8672;

    // 0x1411cca65: sub rdx, r8
    rdx = v8680;

    // 0x1411cca76: add rsi, rcx
    rsi = v8650;

    // 0x1411cca79: add rdx, qword ptr [rbp - 0x38]
    rdx = v6676;

    // 0x1411cca7d: mov r13, qword ptr [rbp - 0x20]
    r13 = v6775;

    // 0x1411cca85: sub rax, rdx
    rax = v8672;

    // 0x1411cca88: add rsi, rdx
    rsi = v8714;

    // 0x1411cca8b: add rdi, rax
    rdi = v8718;

    // 0x1411cca93: sub rdi, rax
    rdi = v8734;

    // 0x1411cca96: add rsi, rax
    rsi = v8742;

    // 0x1411cca9d: add rsi, rdi
    rsi = v8762;

    // 0x1411ccaa0: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v4553;

    // 0x1411ccaa7: mov eax, edx
    rax = t47;

    // 0x1411ccaa9: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v3039;

    // 0x1411ccab0: and eax, ecx
    rax = t327;

    // 0x1411ccab2: lea edi, [rdx + rcx]
    rdi = t328;

    // 0x1411ccab5: mov r8d, edi
    r8 = t328;

    // 0x1411ccab8: sub edi, eax
    rdi = t329;

    // 0x1411ccabf: and r8d, eax
    r8 = t330;

    // 0x1411ccac2: and edi, eax
    rdi = t331;

    // 0x1411ccaca: mov r9, rcx
    r9 = v8778;

    // 0x1411ccacd: mov r10, rcx
    r10 = v8778;

    // 0x1411ccad0: shr r9, 0x1e
    r9 = t332;

    // 0x1411ccad9: seta al
    rax = t333;

    // 0x1411ccadc: lea edx, [r9 + rax]
    rdx = t334;

    // 0x1411ccae0: mov r12, qword ptr [rbp - 0x168]
    r12 = v4757;

    // 0x1411ccae7: add r12d, edx
    r12 = t335;

    // 0x1411ccaea: add r12d, dword ptr [rbp - 0x170]
    r12 = t336;

    // 0x1411ccaf1: mov ecx, r12d
    rcx = t336;

    // 0x1411ccaf4: and ecx, r15d
    rcx = t337;

    // 0x1411ccafc: seta bl
    rbx = t338;

    // 0x1411ccaff: mov r8, qword ptr [rbp - 0x180]
    r8 = v4818;

    // 0x1411ccb06: and r8d, r9d
    r8 = t339;

    // 0x1411ccb09: add r8d, ebx
    r8 = t340;

    // 0x1411ccb0c: sub r12d, r8d
    r12 = t341;

    // 0x1411ccb0f: and r15d, r12d
    r15 = t342;

    // 0x1411ccb12: shl r12, 0x1e
    r12 = t343;

    // 0x1411ccb16: or rdi, r12
    rdi = t344;

    // 0x1411ccb19: shr r10, 0x3c
    r10 = t345;

    // 0x1411ccb23: sete dl
    rdx = t346;

    // 0x1411ccb26: and al, dl
    rax = t347;

    // 0x1411ccb2e: seta dl
    rdx = t348;

    // 0x1411ccb31: or dl, al
    rdx = t349;

    // 0x1411ccb36: seta al
    rax = t350;

    // 0x1411ccb40: sete cl
    rcx = t351;

    // 0x1411ccb43: and bl, cl
    rbx = t352;

    // 0x1411ccb45: or bl, al
    rbx = t353;

    // 0x1411ccb47: mov rcx, qword ptr [rbp - 0x160]
    rcx = v4897;

    // 0x1411ccb4e: mov eax, ecx
    rax = t71;

    // 0x1411ccb50: and al, r10b
    rax = t354;

    // 0x1411ccb53: add al, bl
    rax = t355;

    // 0x1411ccb55: add r10b, cl
    r10 = t356;

    // 0x1411ccb62: and rdi, rcx
    rdi = t357;

    // 0x1411ccb65: add r10b, dl
    r10 = t358;

    // 0x1411ccb68: sub r10b, al
    r10 = t359;

    // 0x1411ccb6b: movzx eax, r10b
    rax = t360;

    // 0x1411ccb6f: shl rax, 0x3c
    rax = t361;

    // 0x1411ccb73: or rdi, rax
    rdi = t362;

    // 0x1411ccb84: imul r8, rdi
    r8 = t363;

    // 0x1411ccb88: mov rcx, qword ptr [rbp - 0x58]
    rcx = v3093;

    // 0x1411ccb8c: sub r8, rcx
    r8 = t364;

    // 0x1411ccba1: sub rax, rcx
    rax = t365;

    // 0x1411ccba4: sub rax, r8
    rax = v9124;

    // 0x1411ccbb1: add rdi, rax
    rdi = t366;

    // 0x1411ccbb4: imul r10, rcx
    r10 = t367;

    // 0x1411ccbc2: imul rax, rcx
    rax = t368;

    // 0x1411ccbc6: add rcx, r8
    rcx = v9101;

    // 0x1411ccbc9: mov r12, qword ptr [rbp - 0x28]
    r12 = v6605;

    // 0x1411ccbd1: add r8, rdi
    r8 = v9170;

    // 0x1411ccbd4: add rdi, rcx
    rdi = v9160;

    // 0x1411ccbd7: sub r10, r8
    r10 = v9150;

    // 0x1411ccbde: add r8, r10
    r8 = v9198;

    // 0x1411ccbe1: add rdi, r10
    rdi = v9182;

    // 0x1411ccbe4: sub rax, r8
    rax = v9156;

    // 0x1411ccbef: sub rax, r8
    rax = v9218;

    // 0x1411ccbf2: add rdi, r8
    rdi = v9210;

    // 0x1411ccbf5: mov r10, qword ptr [rbp - 0x10]
    r10 = v7915;

    // 0x1411ccbfd: add rdi, rax
    rdi = v9246;

    // 0x1411ccc00: mov r15, qword ptr [rbp - 0xf0]
    r15 = v7935;

    // 0x1411ccc0b: add r15, qword ptr [rbp - 0x70]
    r15 = v3106;

    // 0x1411ccc0f: mov rcx, qword ptr [rbp - 0x1a8]
    rcx = v4084;

    // 0x1411ccc22: mov r8, qword ptr [rbp - 0xf8]
    r8 = v7772;

    // 0x1411ccc38: mov rax, r8
    rax = v9313;

    // 0x1411ccc3b: mov r8, qword ptr [rbp - 0x1d0]
    r8 = v3119;

    // 0x1411ccc42: mov r9, qword ptr [rbp - 0x38]
    r9 = v6676;

    // 0x1411ccc46: sub r9, r8
    r9 = t369;

    // 0x1411ccc55: mov rax, qword ptr [rbp - 0x118]
    rax = v6902;

    // 0x1411ccc8a: mov rcx, qword ptr [rbp - 0x150]
    rcx = v6223;

    // 0x1411ccc91: or rcx, qword ptr [rbp - 0x130]
    rcx = t370;

    // 0x1411ccc98: or rcx, qword ptr [rbp - 0x138]
    rcx = t371;

    // 0x1411ccc9f: setne cl
    rcx = t372;

    // 0x1411ccca2: mov rdx, qword ptr [rbp - 0x140]
    rdx = v6494;

    // 0x1411ccca9: or rdx, qword ptr [rbp - 0x148]
    rdx = t373;

    // 0x1411cccb0: mov r14, qword ptr [rbp - 0x1a0]
    r14 = v2673;

    // 0x1411cccb7: mov r13, qword ptr [rbp - 0x30]
    r13 = v7713;

    // 0x1411cccbe: mov rdx, qword ptr [rbp - 0x68]
    rdx = v7880;

    // 0x1411cccc6: mov rdx, qword ptr [rbp - 0x50]
    rdx = v7972;

    // 0x1411cccce: mov rdx, qword ptr [rbp - 0x60]
    rdx = v7997;

    // 0x1411cccf5: mov r15, r14
    r15 = v9444;

    // 0x1411cccf8: sete dl
    rdx = t374;

    // 0x1411cccfb: and dl, cl
    rdx = t375;

    // 0x1411cccfd: movzx ecx, dl
    rcx = t376;

    // 0x1411ccd00: mov edx, dword ptr [rbp - 0x90]
    rdx = t377;

    // 0x1411ccd06: and edx, ecx
    rdx = t378;

    // 0x1411ccd08: or edx, ebx
    rdx = t379;

    // 0x1411ccd0d: and eax, edx
    rax = t380;

    // 0x1411ccd0f: or rax, r10
    rax = v9579;

    // 0x1411ccd12: imul rax, r9
    rax = t381;

    // 0x1411ccd16: add rax, r8
    rax = t382;

    // 0x1411ccd2a: mov r14, qword ptr [rbp - 0xe8]
    r14 = v2805;

    // 0x1411ccd48: add rdx, qword ptr [rbp - 0x178]
    rdx = t383;

    // 0x1411ccd4f: mov r10, qword ptr [rbp - 0x40]
    r10 = v2820;

    // 0x1411ccd57: mov r11, qword ptr [rbp - 0xd8]
    r11 = v2914;

    // 0x1411ccd61: mov esi, edx
    rsi = t384;

    // 0x1411ccd63: sub esi, ecx
    rsi = t385;

    // 0x1411ccd89: mov esi, dword ptr [rbp - 0x84]
    rsi = t386;

    // 0x1411ccd95: mov r9d, dword ptr [rbp - 0x8c]
    r9 = t387;

    // 0x1411ccd9c: and r9d, dword ptr [rbp - 0x88]
    r9 = t388;

    // 0x1411ccddd: shr rdx, 0x20
    rdx = t389;

    // 0x1411ccde1: sub edx, ecx
    rdx = t390;

    // 0x1411ccdef: mov r8, r12
    r8 = v9168;

    // 0x1411cce39: add rax, qword ptr [rbp - 0x108]
    rax = t391;

    // 0x1411cce51: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v4106;

    // 0x1411cce74: lea rdx, [rsi + rcx]
    rdx = v10016;

    // 0x1411cce7d: sub rsi, rdx
    rsi = v10012;

    // 0x1411cce8a: add rdi, rsi
    rdi = v10032;

    // 0x1411cce91: sub rsi, rdi
    rsi = v10024;

    // 0x1411cce94: add rcx, rsi
    rcx = v10016;

    // 0x1411cce9c: sub rsi, rcx
    rsi = v10046;

    // 0x1411ccea9: add r8, rsi
    r8 = v10074;

    // 0x1411cceb1: sub rsi, r8
    rsi = v10066;

    // 0x1411ccebe: add r9, rsi
    r9 = v10096;

    // 0x1411ccec9: sub rsi, r9
    rsi = v10088;

    // 0x1411cced6: add r10, rsi
    r10 = v10118;

    // 0x1411ccee1: add rax, qword ptr [rbp - 0x1d8]
    rax = v2818;

    // 0x1411ccee8: add rax, rdx
    rax = v10132;

    // 0x1411cceeb: add rax, rdi
    rax = v10140;

    // 0x1411cceee: add rax, rcx
    rax = v10148;

    // 0x1411ccef1: add rax, r8
    rax = v10156;

    // 0x1411ccef4: add rax, r9
    rax = v10164;

    // 0x1411ccef7: add rax, r10
    rax = v10172;

    // 0x1411ccf0a: mov r12, r15
    r12 = v9542;

    // 0x1411ccf14: pop rbp
    rbp = v2057;

    // 0x140490fb3: mov rsp, r12
    rsp = v10206;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v9459;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v9472;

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
    r9 = v8618;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8766;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v9260;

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
    rdi = v9274;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v9597;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v10240;

    // 0x14014ff7b: mov rax, rcx
    rax = v10234;

    // 0x14014ff88: mov r10, rsi
    r10 = v10368;

    // 0x14014ff8b: imul r10, r8
    r10 = t392;

    // 0x14014ff8f: mov rbx, r10
    rbx = v10376;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t393;

    // 0x14014ff96: mov rcx, r10
    rcx = v10376;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t394;

    // 0x14014ff9d: shr rbx, cl
    rbx = t395;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v10290;

    // 0x14014ffa3: xor rbx, r10
    rbx = t396;

    // 0x14014ffa6: imul rbx, r8
    rbx = t397;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t398;

    // 0x14014ffb1: or rax, r9
    rax = v10264;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t399;

    // 0x14014ffc9: neg rcx
    rcx = t400;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t401;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t402;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t403;

    // 0x14014fff8: imul rdx, rbx
    rdx = t404;

    // 0x140150003: sub r9, rdx
    r9 = t405;

    // 0x140150006: mov rdx, rax
    rdx = v10432;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t406;
    *(uint8_t*)0x7fff001fee4e = t407;
    *(uint8_t*)0x7fff001fee4d = t408;
    *(uint8_t*)0x7fff001fee4c = t409;
    *(uint8_t*)0x7fff001fee4b = t410;
    *(uint8_t*)0x7fff001fee4a = t411;
    *(uint8_t*)0x7fff001fee49 = t412;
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
    *(uint8_t*)0x7fff001fee77 = t413;
    *(uint8_t*)0x7fff001fee76 = t414;
    *(uint8_t*)0x7fff001fee75 = t415;
    *(uint8_t*)0x7fff001fee74 = t416;
    *(uint8_t*)0x7fff001fee73 = t417;
    *(uint8_t*)0x7fff001fee72 = t418;
    *(uint8_t*)0x7fff001fee71 = t419;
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
    *(uint8_t*)0x7fff001fee97 = t420;
    *(uint8_t*)0x7fff001fee96 = t421;
    *(uint8_t*)0x7fff001fee95 = t422;
    *(uint8_t*)0x7fff001fee94 = t423;
    *(uint8_t*)0x7fff001fee93 = t424;
    *(uint8_t*)0x7fff001fee92 = t425;
    *(uint8_t*)0x7fff001fee91 = t426;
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
    *(uint8_t*)0x7fff001feecf = t427;
    *(uint8_t*)0x7fff001feece = t428;
    *(uint8_t*)0x7fff001feecd = t429;
    *(uint8_t*)0x7fff001feecc = t430;
    *(uint8_t*)0x7fff001feecb = t431;
    *(uint8_t*)0x7fff001feeca = t432;
    *(uint8_t*)0x7fff001feec9 = t433;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t434;
    *(uint8_t*)0x7fff001fee26 = t435;
    *(uint8_t*)0x7fff001fee25 = t436;
    *(uint8_t*)0x7fff001fee24 = t437;
    *(uint8_t*)0x7fff001fee23 = t438;
    *(uint8_t*)0x7fff001fee22 = t439;
    *(uint8_t*)0x7fff001fee21 = t440;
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
    *(uint8_t*)0x7fff001fef2f = t441;
    *(uint8_t*)0x7fff001fef2e = t442;
    *(uint8_t*)0x7fff001fef2d = t443;
    *(uint8_t*)0x7fff001fef2c = t444;
    *(uint8_t*)0x7fff001fef2b = t445;
    *(uint8_t*)0x7fff001fef2a = t446;
    *(uint8_t*)0x7fff001fef29 = t447;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t448;
    *(uint8_t*)0x7fff001fef3e = t449;
    *(uint8_t*)0x7fff001fef3d = t450;
    *(uint8_t*)0x7fff001fef3c = t451;
    *(uint8_t*)0x7fff001fef3b = t452;
    *(uint8_t*)0x7fff001fef3a = t453;
    *(uint8_t*)0x7fff001fef39 = t454;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t455;
    *(uint8_t*)0x7fff001fef46 = t456;
    *(uint8_t*)0x7fff001fef45 = t457;
    *(uint8_t*)0x7fff001fef44 = t458;
    *(uint8_t*)0x7fff001fef43 = t459;
    *(uint8_t*)0x7fff001fef42 = t460;
    *(uint8_t*)0x7fff001fef41 = t461;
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
    *(uint8_t*)0x7fff001fef67 = t462;
    *(uint8_t*)0x7fff001fef66 = t463;
    *(uint8_t*)0x7fff001fef65 = t464;
    *(uint8_t*)0x7fff001fef64 = t465;
    *(uint8_t*)0x7fff001fef63 = t466;
    *(uint8_t*)0x7fff001fef62 = t467;
    *(uint8_t*)0x7fff001fef61 = t468;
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
    *(uint8_t*)0x7fff001fef97 = t469;
    *(uint8_t*)0x7fff001fef96 = t470;
    *(uint8_t*)0x7fff001fef95 = t471;
    *(uint8_t*)0x7fff001fef94 = t472;
    *(uint8_t*)0x7fff001fef93 = t473;
    *(uint8_t*)0x7fff001fef92 = t474;
    *(uint8_t*)0x7fff001fef91 = t475;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t476;
    *(uint8_t*)0x7fff001fef9e = t477;
    *(uint8_t*)0x7fff001fef9d = t478;
    *(uint8_t*)0x7fff001fef9c = t479;
    *(uint8_t*)0x7fff001fef9b = t480;
    *(uint8_t*)0x7fff001fef9a = t481;
    *(uint8_t*)0x7fff001fef99 = t482;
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
    *(uint8_t*)0x7fff001fefb7 = t483;
    *(uint8_t*)0x7fff001fefb6 = t484;
    *(uint8_t*)0x7fff001fefb5 = t485;
    *(uint8_t*)0x7fff001fefb4 = t486;
    *(uint8_t*)0x7fff001fefb3 = t487;
    *(uint8_t*)0x7fff001fefb2 = t488;
    *(uint8_t*)0x7fff001fefb1 = t489;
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

    // 0x14045a15a: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14153823c: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14153824a: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x14153825f: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x1411cb863: push rbp
    *(uint8_t*)0x7fff001fee37 = t462;
    *(uint8_t*)0x7fff001fee36 = t463;
    *(uint8_t*)0x7fff001fee35 = t464;
    *(uint8_t*)0x7fff001fee34 = t465;
    *(uint8_t*)0x7fff001fee33 = t466;
    *(uint8_t*)0x7fff001fee32 = t467;
    *(uint8_t*)0x7fff001fee31 = t468;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1411cb872: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x57;
    *(uint8_t*)0x7fff001fed4e = 0xe2;
    *(uint8_t*)0x7fff001fed4d = 0x34;
    *(uint8_t*)0x7fff001fed4c = 0x3;
    *(uint8_t*)0x7fff001fed4b = 0xac;
    *(uint8_t*)0x7fff001fed4a = 0xdc;
    *(uint8_t*)0x7fff001fed49 = 0x5b;
    *(uint64_t*)0x7fff001fed48 = v2805;

    // 0x1411cb8a2: cmp r10, rax
    *(bytes<0>*)<sym> = 0xfb362128dcd4d463;

    // 0x1411cb8a9: mov dword ptr [rbp - 0x9c], esi
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x1;
    *(uint32_t*)0x7fff001fed94 = 0x1;

    // 0x1411cb8bb: cmp r10, rax
    *(bytes<0>*)<sym> = 0xfb362128dcd4d464;

    // 0x1411cb8f9: cmp r10, rsi
    *(bytes<0>*)<sym> = 0x612b630df47df85a;

    // 0x1411cb928: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = t490;
    *(uint8_t*)0x7fff001fedce = t491;
    *(uint8_t*)0x7fff001fedcd = t492;
    *(uint8_t*)0x7fff001fedcc = t493;
    *(uint8_t*)0x7fff001fedcb = t494;
    *(uint8_t*)0x7fff001fedca = t495;
    *(uint8_t*)0x7fff001fedc9 = t496;
    *(uint64_t*)0x7fff001fedc8 = v2972;

    // 0x1411cb937: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = t497;
    *(uint8_t*)0x7fff001fede6 = t498;
    *(uint8_t*)0x7fff001fede5 = t499;
    *(uint8_t*)0x7fff001fede4 = t500;
    *(uint8_t*)0x7fff001fede3 = t501;
    *(uint8_t*)0x7fff001fede2 = t502;
    *(uint8_t*)0x7fff001fede1 = t503;
    *(uint64_t*)0x7fff001fede0 = v3001;

    // 0x1411cb947: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v3026;

    // 0x1411cb950: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t504;
    *(uint8_t*)0x7fff001fed66 = t505;
    *(uint8_t*)0x7fff001fed65 = t506;
    *(uint8_t*)0x7fff001fed64 = t507;
    *(uint8_t*)0x7fff001fed63 = t508;
    *(uint8_t*)0x7fff001fed62 = t509;
    *(uint8_t*)0x7fff001fed61 = t510;
    *(uint64_t*)0x7fff001fed60 = v3039;

    // 0x1411cb95f: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = t511;
    *(uint8_t*)0x7fff001fedbe = t512;
    *(uint8_t*)0x7fff001fedbd = t513;
    *(uint8_t*)0x7fff001fedbc = t514;
    *(uint8_t*)0x7fff001fedbb = t515;
    *(uint8_t*)0x7fff001fedba = t516;
    *(uint8_t*)0x7fff001fedb9 = t517;
    *(uint64_t*)0x7fff001fedb8 = v3052;

    // 0x1411cb973: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = t518;
    *(uint8_t*)0x7fff001fedb6 = t519;
    *(uint8_t*)0x7fff001fedb5 = t520;
    *(uint8_t*)0x7fff001fedb4 = t521;
    *(uint8_t*)0x7fff001fedb3 = t522;
    *(uint8_t*)0x7fff001fedb2 = t523;
    *(uint8_t*)0x7fff001fedb1 = t524;
    *(uint64_t*)0x7fff001fedb0 = v3067;

    // 0x1411cb97f: mov qword ptr [rbp - 0x1c0], rsi
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint64_t*)0x7fff001fec70 = v3080;

    // 0x1411cb98e: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t525;
    *(uint8_t*)0x7fff001fedde = t526;
    *(uint8_t*)0x7fff001feddd = t527;
    *(uint8_t*)0x7fff001feddc = t528;
    *(uint8_t*)0x7fff001feddb = t529;
    *(uint8_t*)0x7fff001fedda = t530;
    *(uint8_t*)0x7fff001fedd9 = t531;
    *(uint64_t*)0x7fff001fedd8 = v3093;

    // 0x1411cb99a: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = t532;
    *(uint8_t*)0x7fff001fedc6 = t533;
    *(uint8_t*)0x7fff001fedc5 = t534;
    *(uint8_t*)0x7fff001fedc4 = t535;
    *(uint8_t*)0x7fff001fedc3 = t536;
    *(uint8_t*)0x7fff001fedc2 = t537;
    *(uint8_t*)0x7fff001fedc1 = t538;
    *(uint64_t*)0x7fff001fedc0 = v3106;

    // 0x1411cb9a6: mov qword ptr [rbp - 0x1d0], rsi
    *(uint8_t*)0x7fff001fec67 = t539;
    *(uint8_t*)0x7fff001fec66 = t540;
    *(uint8_t*)0x7fff001fec65 = t541;
    *(uint8_t*)0x7fff001fec64 = t542;
    *(uint8_t*)0x7fff001fec63 = t543;
    *(uint8_t*)0x7fff001fec62 = t544;
    *(uint8_t*)0x7fff001fec61 = t545;
    *(uint64_t*)0x7fff001fec60 = v3119;

    // 0x1411cb9ee: cmp r10, rdx
    *(bytes<0>*)<sym> = 0xdc525667247a0eed;

    // 0x1411cb9f1: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x1411cba02: cmp r10, rdx
    *(bytes<0>*)<sym> = 0xdc525667247a0eee;

    // 0x1411cba36: mov qword ptr [rbp - 0xb0], r8
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v3200;

    // 0x1411cba60: mov qword ptr [rbp - 0x1d8], r9
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x0;
    *(uint8_t*)0x7fff001fec5c = 0x1;
    *(uint8_t*)0x7fff001fec5b = 0x40;
    *(uint8_t*)0x7fff001fec5a = 0x0;
    *(uint8_t*)0x7fff001fec59 = 0x3d;
    *(uint64_t*)0x7fff001fec58 = v2818;

    // 0x1411cba71: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v3336;

    // 0x1411cbac7: mov qword ptr [rbp - 0x60], rdx
    *(uint64_t*)0x7fff001fedd0 = v3431;

    // 0x1411cbacb: mov qword ptr [rbp - 0x188], rdi
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x7f;
    *(uint8_t*)0x7fff001fecac = 0xff;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x1f;
    *(uint8_t*)0x7fff001feca9 = 0xf0;
    *(uint64_t*)0x7fff001feca8 = v3065;

    // 0x1411cbb03: mov qword ptr [rbp - 0xb8], r11
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v2935;

    // 0x1411cbb0d: mov qword ptr [rbp - 0x198], rsi
    *(uint8_t*)0x7fff001fec9f = 0xef;
    *(uint8_t*)0x7fff001fec9e = 0x3c;
    *(uint8_t*)0x7fff001fec9d = 0xf1;
    *(uint8_t*)0x7fff001fec9c = 0x83;
    *(uint8_t*)0x7fff001fec9b = 0x44;
    *(uint8_t*)0x7fff001fec9a = 0x5c;
    *(uint8_t*)0x7fff001fec99 = 0x1d;
    *(uint64_t*)0x7fff001fec98 = v3535;

    // 0x1411cbb3e: mov qword ptr [rbp - 0xd8], rbx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v2914;

    // 0x1411cbb55: mov qword ptr [rbp - 0x40], r10
    *(uint8_t*)0x7fff001fedf7 = 0x2e;
    *(uint8_t*)0x7fff001fedf6 = 0x71;
    *(uint8_t*)0x7fff001fedf5 = 0x4f;
    *(uint8_t*)0x7fff001fedf4 = 0xcd;
    *(uint8_t*)0x7fff001fedf3 = 0x5f;
    *(uint8_t*)0x7fff001fedf2 = 0x4d;
    *(uint8_t*)0x7fff001fedf1 = 0x35;
    *(uint64_t*)0x7fff001fedf0 = v2820;

    // 0x1411cbbae: mov qword ptr [rbp - 0x190], r9
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x1;
    *(uint8_t*)0x7fff001feca3 = 0x40;
    *(uint8_t*)0x7fff001feca2 = 0x14;
    *(uint8_t*)0x7fff001feca1 = 0xff;
    *(uint64_t*)0x7fff001feca0 = v3728;

    // 0x1411cbc2a: mov qword ptr [rbp - 0x1b0], rcx
    *(uint8_t*)0x7fff001fec87 = 0xa9;
    *(uint8_t*)0x7fff001fec86 = 0x63;
    *(uint8_t*)0x7fff001fec85 = 0xc8;
    *(uint8_t*)0x7fff001fec84 = 0xdc;
    *(uint8_t*)0x7fff001fec83 = 0xbe;
    *(uint8_t*)0x7fff001fec82 = 0x2c;
    *(uint8_t*)0x7fff001fec81 = 0xae;
    *(uint64_t*)0x7fff001fec80 = v3871;

    // 0x1411cbc3b: mov qword ptr [rbp - 0x158], r15
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v3136;

    // 0x1411cbc74: mov qword ptr [rbp - 0x1b8], rcx
    *(uint8_t*)0x7fff001fec7f = 0xb9;
    *(uint8_t*)0x7fff001fec7e = 0xef;
    *(uint8_t*)0x7fff001fec7d = 0x47;
    *(uint8_t*)0x7fff001fec7c = 0xea;
    *(uint8_t*)0x7fff001fec7b = 0xdf;
    *(uint8_t*)0x7fff001fec7a = 0xa9;
    *(uint8_t*)0x7fff001fec79 = 0x94;
    *(uint64_t*)0x7fff001fec78 = v3962;

    // 0x1411cbc7e: mov qword ptr [rbp - 0x1c8], r11
    *(uint8_t*)0x7fff001fec6f = 0x8c;
    *(uint8_t*)0x7fff001fec6e = 0xe4;
    *(uint8_t*)0x7fff001fec6d = 0x10;
    *(uint8_t*)0x7fff001fec6c = 0xd1;
    *(uint8_t*)0x7fff001fec6b = 0xe;
    *(uint8_t*)0x7fff001fec6a = 0x97;
    *(uint8_t*)0x7fff001fec69 = 0x3d;
    *(uint64_t*)0x7fff001fec68 = v3980;

    // 0x1411cbcd6: mov qword ptr [rbp - 0x1a8], rax
    *(uint8_t*)0x7fff001fec8f = 0xda;
    *(uint8_t*)0x7fff001fec8e = 0x63;
    *(uint8_t*)0x7fff001fec8d = 0xce;
    *(uint8_t*)0x7fff001fec8c = 0xf7;
    *(uint8_t*)0x7fff001fec8b = 0xd9;
    *(uint8_t*)0x7fff001fec8a = 0x4f;
    *(uint8_t*)0x7fff001fec89 = 0x99;
    *(uint64_t*)0x7fff001fec88 = v4084;

    // 0x1411cbcea: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v4106;

    // 0x1411cbddf: mov qword ptr [rbp - 0x10], r11
    *(uint64_t*)0x7fff001fee20 = v4387;

    // 0x1411cbde8: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v4404;

    // 0x1411cbdf2: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t546;
    *(uint8_t*)0x7fff001fedfe = t547;
    *(uint8_t*)0x7fff001fedfd = t548;
    *(uint8_t*)0x7fff001fedfc = t549;
    *(uint8_t*)0x7fff001fedfb = t550;
    *(uint8_t*)0x7fff001fedfa = t551;
    *(uint8_t*)0x7fff001fedf9 = t552;
    *(uint64_t*)0x7fff001fedf8 = v4429;

    // 0x1411cbdfd: or ecx, r14d
    *(bytes<0>*)<sym> = t553;

    // 0x1411cbe00: lea r9d, [r14 + r13]
    *(bytes<0>*)<sym> = t554;

    // 0x1411cbe0a: sub r9d, ecx
    *(bytes<0>*)<sym> = t555;

    // 0x1411cbe10: mov qword ptr [rbp - 0xc0], r13
    *(uint8_t*)0x7fff001fed77 = 0x29;
    *(uint8_t*)0x7fff001fed76 = 0x5d;
    *(uint8_t*)0x7fff001fed75 = 0xc6;
    *(uint8_t*)0x7fff001fed74 = 0x7c;
    *(uint8_t*)0x7fff001fed73 = 0x48;
    *(uint8_t*)0x7fff001fed72 = 0xb8;
    *(uint8_t*)0x7fff001fed71 = 0x20;
    *(uint64_t*)0x7fff001fed70 = v3132;

    // 0x1411cbe1e: and eax, ecx
    *(bytes<0>*)<sym> = t556;

    // 0x1411cbe23: and edi, ecx
    *(bytes<0>*)<sym> = t557;

    // 0x1411cbe37: and edi, r10d
    *(bytes<0>*)<sym> = t558;

    // 0x1411cbe3a: shl edi, 0xc
    *(bytes<0>*)<sym> = t559;

    // 0x1411cbe3d: shl r9d, 0xc
    *(bytes<0>*)<sym> = t560;

    // 0x1411cbe46: and r9d, ebx
    *(bytes<0>*)<sym> = t561;

    // 0x1411cbe49: or r9d, edi
    *(bytes<0>*)<sym> = t562;

    // 0x1411cbe4f: mov qword ptr [rbp - 0xc8], r9
    *(uint8_t*)0x7fff001fed6f = t563;
    *(uint8_t*)0x7fff001fed6e = t564;
    *(uint8_t*)0x7fff001fed6d = t565;
    *(uint8_t*)0x7fff001fed6c = t566;
    *(uint8_t*)0x7fff001fed6b = t567;
    *(uint8_t*)0x7fff001fed6a = t568;
    *(uint8_t*)0x7fff001fed69 = t569;
    *(uint64_t*)0x7fff001fed68 = v4553;

    // 0x1411cbe5c: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t570;
    *(uint8_t*)0x7fff001fee16 = t571;
    *(uint8_t*)0x7fff001fee15 = t572;
    *(uint8_t*)0x7fff001fee14 = t573;
    *(uint8_t*)0x7fff001fee13 = t574;
    *(uint8_t*)0x7fff001fee12 = t575;
    *(uint8_t*)0x7fff001fee11 = t576;
    *(uint64_t*)0x7fff001fee10 = v4510;

    // 0x1411cbe60: shr r8d, 0x12
    *(bytes<0>*)<sym> = t577;

    // 0x1411cbe71: mov qword ptr [rbp - 0x1a0], r12
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x7f;
    *(uint8_t*)0x7fff001fec94 = 0xff;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x1f;
    *(uint8_t*)0x7fff001fec91 = 0xee;
    *(uint64_t*)0x7fff001fec90 = v2673;

    // 0x1411cbe7f: lea ebx, [rcx + r12]
    *(bytes<0>*)<sym> = t578;

    // 0x1411cbe83: or ecx, r12d
    *(bytes<0>*)<sym> = t579;

    // 0x1411cbe89: cmp edx, eax
    *(bytes<0>*)<sym> = t580;

    // 0x1411cbe91: cmp r11d, eax
    *(bytes<0>*)<sym> = t581;

    // 0x1411cbe98: add ebx, r9d
    *(bytes<0>*)<sym> = t582;

    // 0x1411cbe9d: and edx, r14d
    *(bytes<0>*)<sym> = t583;

    // 0x1411cbea0: sub ebx, ecx
    *(bytes<0>*)<sym> = t584;

    // 0x1411cbea2: sub ebx, esi
    *(bytes<0>*)<sym> = t585;

    // 0x1411cbea6: and eax, r14d
    *(bytes<0>*)<sym> = t586;

    // 0x1411cbea9: and r10d, ebx
    *(bytes<0>*)<sym> = t587;

    // 0x1411cbeac: shl r10d, 0xc
    *(bytes<0>*)<sym> = t588;

    // 0x1411cbeb3: cmp edi, r15d
    *(bytes<0>*)<sym> = t589;

    // 0x1411cbeba: mov qword ptr [rbp - 0x168], r11
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v4757;

    // 0x1411cbec4: shl r15d, 0xc
    *(bytes<0>*)<sym> = t590;

    // 0x1411cbecd: and r15d, edi
    *(bytes<0>*)<sym> = t591;

    // 0x1411cbed0: or r15d, r10d
    *(bytes<0>*)<sym> = t592;

    // 0x1411cbed3: or r8d, r15d
    *(bytes<0>*)<sym> = t593;

    // 0x1411cbed6: mov qword ptr [rbp - 0x170], r8
    *(uint8_t*)0x7fff001fecc7 = t594;
    *(uint8_t*)0x7fff001fecc6 = t595;
    *(uint8_t*)0x7fff001fecc5 = t596;
    *(uint8_t*)0x7fff001fecc4 = t597;
    *(uint8_t*)0x7fff001fecc3 = t598;
    *(uint8_t*)0x7fff001fecc2 = t599;
    *(uint8_t*)0x7fff001fecc1 = t600;
    *(uint64_t*)0x7fff001fecc0 = v4799;

    // 0x1411cbedd: add r11d, r8d
    *(bytes<0>*)<sym> = t601;

    // 0x1411cbee0: mov qword ptr [rbp - 0x180], r11
    *(uint8_t*)0x7fff001fecb7 = t602;
    *(uint8_t*)0x7fff001fecb6 = t603;
    *(uint8_t*)0x7fff001fecb5 = t604;
    *(uint8_t*)0x7fff001fecb4 = t605;
    *(uint8_t*)0x7fff001fecb3 = t606;
    *(uint8_t*)0x7fff001fecb2 = t607;
    *(uint8_t*)0x7fff001fecb1 = t608;
    *(uint64_t*)0x7fff001fecb0 = v4818;

    // 0x1411cbeea: and edi, r14d
    *(bytes<0>*)<sym> = t609;

    // 0x1411cbeed: mov dword ptr [rbp - 0x98], edi
    *(uint8_t*)0x7fff001fed9b = t610;
    *(uint8_t*)0x7fff001fed9a = t611;
    *(uint8_t*)0x7fff001fed99 = t612;
    *(uint8_t*)0x7fff001fed98 = t613;
    *(uint32_t*)0x7fff001fed98 = v4839;

    // 0x1411cbefa: shr r14d, 0x12
    *(bytes<0>*)<sym> = t614;

    // 0x1411cbf01: cmp r10d, r15d
    *(bytes<0>*)<sym> = t615;

    // 0x1411cbf08: cmp edi, r15d
    *(bytes<0>*)<sym> = t616;

    // 0x1411cbf0b: adc r8d, r14d
    *(bytes<0>*)<sym> = t617;

    // 0x1411cbf0e: mov qword ptr [rbp - 0x160], r8
    *(uint8_t*)0x7fff001fecd7 = t618;
    *(uint8_t*)0x7fff001fecd6 = t619;
    *(uint8_t*)0x7fff001fecd5 = t620;
    *(uint8_t*)0x7fff001fecd4 = t621;
    *(uint8_t*)0x7fff001fecd3 = t622;
    *(uint8_t*)0x7fff001fecd2 = t623;
    *(uint8_t*)0x7fff001fecd1 = t624;
    *(uint64_t*)0x7fff001fecd0 = v4897;

    // 0x1411cbf2e: cmp r13d, edx
    *(bytes<0>*)<sym> = t625;

    // 0x1411cbf35: add r12d, r9d
    *(bytes<0>*)<sym> = t626;

    // 0x1411cbf38: test r12d, 0x3fffffff
    *(bytes<0>*)<sym> = t627;

    // 0x1411cbf49: cmp eax, edx
    *(bytes<0>*)<sym> = t628;

    // 0x1411cbf4e: add ecx, esi
    *(bytes<0>*)<sym> = t629;

    // 0x1411cbf50: neg ecx
    *(bytes<0>*)<sym> = t630;

    // 0x1411cbf52: test ecx, 0x3fffffff
    *(bytes<0>*)<sym> = t631;

    // 0x1411cc078: lea ecx, [rax + rdx]
    *(bytes<0>*)<sym> = t632;

    // 0x1411cc084: cmp sil, cl
    *(bytes<0>*)<sym> = t633;

    // 0x1411cc08a: cmp cl, dl
    *(bytes<0>*)<sym> = t634;

    // 0x1411cc096: movzx r13d, dl
    *(bytes<0>*)<sym> = t635;
    *(bytes<0>*)<sym> = t636;

    // 0x1411cc0f5: mov qword ptr [rbp - 0x178], rdi
    *(uint8_t*)0x7fff001fecbf = t637;
    *(uint8_t*)0x7fff001fecbe = t638;
    *(uint8_t*)0x7fff001fecbd = t639;
    *(uint8_t*)0x7fff001fecbc = t640;
    *(uint8_t*)0x7fff001fecbb = t641;
    *(uint8_t*)0x7fff001fecba = t642;
    *(uint8_t*)0x7fff001fecb9 = t643;
    *(uint64_t*)0x7fff001fecb8 = v5546;

    // 0x1411cc147: mov qword ptr [rbp - 0x30], r9
    *(uint64_t*)0x7fff001fee00 = v5634;

    // 0x1411cc18b: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v5717;

    // 0x1411cc1a4: mov dword ptr [rbp - 0x94], ecx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint32_t*)0x7fff001fed9c = 0x0;

    // 0x1411cc223: movzx ecx, r14b
    *(bytes<0>*)<sym> = t644;
    *(bytes<0>*)<sym> = t645;

    // 0x1411cc2b3: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = t646;
    *(uint8_t*)0x7fff001fed06 = t647;
    *(uint8_t*)0x7fff001fed05 = t648;
    *(uint8_t*)0x7fff001fed04 = t649;
    *(uint8_t*)0x7fff001fed03 = t650;
    *(uint8_t*)0x7fff001fed02 = t651;
    *(uint8_t*)0x7fff001fed01 = t652;
    *(uint64_t*)0x7fff001fed00 = v6058;

    // 0x1411cc2f9: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = t653;
    *(uint8_t*)0x7fff001fecfe = t654;
    *(uint8_t*)0x7fff001fecfd = t655;
    *(uint8_t*)0x7fff001fecfc = t656;
    *(uint8_t*)0x7fff001fecfb = t657;
    *(uint8_t*)0x7fff001fecfa = t658;
    *(uint8_t*)0x7fff001fecf9 = t659;
    *(uint64_t*)0x7fff001fecf8 = v6138;

    // 0x1411cc33b: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = t660;
    *(uint8_t*)0x7fff001fece6 = t661;
    *(uint8_t*)0x7fff001fece5 = t662;
    *(uint8_t*)0x7fff001fece4 = t663;
    *(uint8_t*)0x7fff001fece3 = t664;
    *(uint8_t*)0x7fff001fece2 = t665;
    *(uint8_t*)0x7fff001fece1 = t666;
    *(uint64_t*)0x7fff001fece0 = v6223;

    // 0x1411cc383: cmp r14, rcx
    *(bytes<0>*)<sym> = t667;

    // 0x1411cc38a: mov dword ptr [rbp - 0x90], edi
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint8_t*)0x7fff001feda0 = t668;
    *(uint32_t*)0x7fff001feda0 = t669;

    // 0x1411cc3d2: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = t670;
    *(uint8_t*)0x7fff001fecee = t671;
    *(uint8_t*)0x7fff001feced = t672;
    *(uint8_t*)0x7fff001fecec = t673;
    *(uint8_t*)0x7fff001feceb = t674;
    *(uint8_t*)0x7fff001fecea = t675;
    *(uint8_t*)0x7fff001fece9 = t676;
    *(uint64_t*)0x7fff001fece8 = v6403;

    // 0x1411cc42a: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = t677;
    *(uint8_t*)0x7fff001fecf6 = t678;
    *(uint8_t*)0x7fff001fecf5 = t679;
    *(uint8_t*)0x7fff001fecf4 = t680;
    *(uint8_t*)0x7fff001fecf3 = t681;
    *(uint8_t*)0x7fff001fecf2 = t682;
    *(uint8_t*)0x7fff001fecf1 = t683;
    *(uint64_t*)0x7fff001fecf0 = v6494;

    // 0x1411cc438: mov qword ptr [rbp - 0x128], r11
    *(uint8_t*)0x7fff001fed0f = 0x8d;
    *(uint8_t*)0x7fff001fed0e = 0x3b;
    *(uint8_t*)0x7fff001fed0d = 0xe3;
    *(uint8_t*)0x7fff001fed0c = 0x7f;
    *(uint8_t*)0x7fff001fed0b = 0xfe;
    *(uint8_t*)0x7fff001fed0a = 0xec;
    *(uint8_t*)0x7fff001fed09 = 0xf7;
    *(uint64_t*)0x7fff001fed08 = v6514;

    // 0x1411cc458: and esi, ecx
    *(bytes<0>*)<sym> = t684;

    // 0x1411cc45a: or ebx, esi
    *(bytes<0>*)<sym> = t685;

    // 0x1411cc45c: or edi, r8d
    *(bytes<0>*)<sym> = t686;

    // 0x1411cc45f: or edi, ebx
    *(bytes<0>*)<sym> = t687;

    // 0x1411cc466: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6605;

    // 0x1411cc4e8: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v6731;

    // 0x1411cc4fc: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6775;

    // 0x1411cc516: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = 0xa0;
    *(uint8_t*)0x7fff001fed16 = 0xe6;
    *(uint8_t*)0x7fff001fed15 = 0xb9;
    *(uint8_t*)0x7fff001fed14 = 0xa3;
    *(uint8_t*)0x7fff001fed13 = 0x6d;
    *(uint8_t*)0x7fff001fed12 = 0x5a;
    *(uint8_t*)0x7fff001fed11 = 0x3e;
    *(uint64_t*)0x7fff001fed10 = v6808;

    // 0x1411cc560: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0xaa;
    *(uint8_t*)0x7fff001fed1e = 0x9f;
    *(uint8_t*)0x7fff001fed1d = 0x74;
    *(uint8_t*)0x7fff001fed1c = 0xa5;
    *(uint8_t*)0x7fff001fed1b = 0x16;
    *(uint8_t*)0x7fff001fed1a = 0xc4;
    *(uint8_t*)0x7fff001fed19 = 0x4e;
    *(uint64_t*)0x7fff001fed18 = v6902;

    // 0x1411cc578: mov qword ptr [rbp - 0x38], r14
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6676;

    // 0x1411cc5ab: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0xd5;
    *(uint8_t*)0x7fff001fed26 = 0x82;
    *(uint8_t*)0x7fff001fed25 = 0x38;
    *(uint8_t*)0x7fff001fed24 = 0x62;
    *(uint8_t*)0x7fff001fed23 = 0x9e;
    *(uint8_t*)0x7fff001fed22 = 0x79;
    *(uint8_t*)0x7fff001fed21 = 0x73;
    *(uint64_t*)0x7fff001fed20 = v6993;

    // 0x1411cc5c1: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v7022;

    // 0x1411cc69d: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v7279;

    // 0x1411cc6b8: cmp r12, rcx
    *(bytes<0>*)<sym> = t688;

    // 0x1411cc6bf: mov r10d, r9d
    *(bytes<0>*)<sym> = t689;

    // 0x1411cc6c2: mov dword ptr [rbp - 0x8c], r9d
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = t690;
    *(uint32_t*)0x7fff001feda4 = t689;

    // 0x1411cc70b: cmp r15, rcx
    *(bytes<0>*)<sym> = t691;

    // 0x1411cc712: mov dword ptr [rbp - 0x88], r10d
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint8_t*)0x7fff001feda8 = t692;
    *(uint32_t*)0x7fff001feda8 = t693;

    // 0x1411cc752: cmp r12, rcx
    *(bytes<0>*)<sym> = t694;

    // 0x1411cc75f: mov dword ptr [rbp - 0x84], r14d
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = t695;
    *(uint32_t*)0x7fff001fedac = t696;

    // 0x1411cc766: mov ecx, r10d
    *(bytes<0>*)<sym> = t693;

    // 0x1411cc769: and ecx, r14d
    *(bytes<0>*)<sym> = t697;

    // 0x1411cc79e: mov qword ptr [rbp - 0x108], r10
    *(uint8_t*)0x7fff001fed2f = t698;
    *(uint8_t*)0x7fff001fed2e = t699;
    *(uint8_t*)0x7fff001fed2d = t700;
    *(uint8_t*)0x7fff001fed2c = t701;
    *(uint8_t*)0x7fff001fed2b = t702;
    *(uint8_t*)0x7fff001fed2a = t703;
    *(uint8_t*)0x7fff001fed29 = t704;
    *(uint64_t*)0x7fff001fed28 = v7573;

    // 0x1411cc803: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = 0xe7;
    *(uint8_t*)0x7fff001fee06 = 0x53;
    *(uint8_t*)0x7fff001fee05 = 0x1e;
    *(uint8_t*)0x7fff001fee04 = 0xb3;
    *(uint8_t*)0x7fff001fee03 = 0xc3;
    *(uint8_t*)0x7fff001fee02 = 0xab;
    *(uint8_t*)0x7fff001fee01 = 0x49;
    *(uint64_t*)0x7fff001fee00 = v7713;

    // 0x1411cc829: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = 0x2e;
    *(uint8_t*)0x7fff001fed3e = 0x71;
    *(uint8_t*)0x7fff001fed3d = 0x4f;
    *(uint8_t*)0x7fff001fed3c = 0xcd;
    *(uint8_t*)0x7fff001fed3b = 0x5f;
    *(uint8_t*)0x7fff001fed3a = 0x4d;
    *(uint8_t*)0x7fff001fed39 = 0x35;
    *(uint64_t*)0x7fff001fed38 = v7772;

    // 0x1411cc863: mov qword ptr [rbp - 0x100], r14
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v7522;

    // 0x1411cc871: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v7880;

    // 0x1411cc887: mov qword ptr [rbp - 0x10], r14
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v7915;

    // 0x1411cc899: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = t705;
    *(uint8_t*)0x7fff001fed46 = t706;
    *(uint8_t*)0x7fff001fed45 = t707;
    *(uint8_t*)0x7fff001fed44 = t708;
    *(uint8_t*)0x7fff001fed43 = t709;
    *(uint8_t*)0x7fff001fed42 = t710;
    *(uint8_t*)0x7fff001fed41 = t711;
    *(uint64_t*)0x7fff001fed40 = v7935;

    // 0x1411cc8b0: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = t712;
    *(uint8_t*)0x7fff001fede6 = t713;
    *(uint8_t*)0x7fff001fede5 = t714;
    *(uint8_t*)0x7fff001fede4 = t715;
    *(uint8_t*)0x7fff001fede3 = t716;
    *(uint8_t*)0x7fff001fede2 = t717;
    *(uint8_t*)0x7fff001fede1 = t718;
    *(uint64_t*)0x7fff001fede0 = v7972;

    // 0x1411cc8c3: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x7f;
    *(uint8_t*)0x7fff001fedd4 = 0xff;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x1f;
    *(uint8_t*)0x7fff001fedd1 = 0xf0;
    *(uint64_t*)0x7fff001fedd0 = v7997;

    // 0x1411cc901: or ebx, r9d
    *(bytes<0>*)<sym> = t719;

    // 0x1411cc904: cmp rdx, r8
    *(bytes<0>*)<sym> = t720;

    // 0x1411cc907: adc esi, r9d
    *(bytes<0>*)<sym> = t721;

    // 0x1411cc90d: cmp rdx, rcx
    *(bytes<0>*)<sym> = v8050;

    // 0x1411cc910: sbb esi, ebx
    *(bytes<0>*)<sym> = t722;

    // 0x1411cc924: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v8152;

    // 0x1411cc92b: or eax, r11d
    *(bytes<0>*)<sym> = t723;

    // 0x1411cc92e: lea r10d, [r12 + r15]
    *(bytes<0>*)<sym> = t724;

    // 0x1411cc935: sub r10d, eax
    *(bytes<0>*)<sym> = t725;

    // 0x1411cc942: and ecx, ebx
    *(bytes<0>*)<sym> = t726;

    // 0x1411cc944: and r10d, ebx
    *(bytes<0>*)<sym> = t727;

    // 0x1411cc958: lea eax, [r8 + r11]
    *(bytes<0>*)<sym> = t728;

    // 0x1411cc95c: or r8d, r11d
    *(bytes<0>*)<sym> = t728;

    // 0x1411cc961: cmp edx, ecx
    *(bytes<0>*)<sym> = t729;

    // 0x1411cc969: cmp r10d, ecx
    *(bytes<0>*)<sym> = t730;

    // 0x1411cc96f: add eax, edi
    *(bytes<0>*)<sym> = t731;

    // 0x1411cc973: and ecx, ebx
    *(bytes<0>*)<sym> = t732;

    // 0x1411cc975: sub eax, r8d
    *(bytes<0>*)<sym> = t733;

    // 0x1411cc978: sub eax, edx
    *(bytes<0>*)<sym> = t734;

    // 0x1411cc97a: and ebx, eax
    *(bytes<0>*)<sym> = t735;

    // 0x1411cc98e: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t736;
    *(uint8_t*)0x7fff001fedbe = t737;
    *(uint8_t*)0x7fff001fedbd = t738;
    *(uint8_t*)0x7fff001fedbc = t739;
    *(uint8_t*)0x7fff001fedbb = t740;
    *(uint8_t*)0x7fff001fedba = t741;
    *(uint8_t*)0x7fff001fedb9 = t742;
    *(uint64_t*)0x7fff001fedb8 = v8356;

    // 0x1411cc995: or r14d, eax
    *(bytes<0>*)<sym> = t743;

    // 0x1411cc99a: cmp r9d, ecx
    *(bytes<0>*)<sym> = t744;

    // 0x1411cc9b8: mov qword ptr [r9 + r13], r15
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v8405;

    // 0x1411cc9bc: add r11d, edi
    *(bytes<0>*)<sym> = t745;

    // 0x1411cc9c2: test r11d, 0x7ffffff
    *(bytes<0>*)<sym> = t746;

    // 0x1411cc9cd: and r9d, edi
    *(bytes<0>*)<sym> = t747;

    // 0x1411cc9d0: or r9d, eax
    *(bytes<0>*)<sym> = t748;

    // 0x1411cc9d5: cmp ebx, ecx
    *(bytes<0>*)<sym> = t749;

    // 0x1411cc9da: add r8d, edx
    *(bytes<0>*)<sym> = t750;

    // 0x1411cc9dd: neg r8d
    *(bytes<0>*)<sym> = t751;

    // 0x1411cc9e2: test r8d, 0x7ffffff
    *(bytes<0>*)<sym> = t752;

    // 0x1411cc9ec: and ecx, edx
    *(bytes<0>*)<sym> = t753;

    // 0x1411cc9ee: or ecx, eax
    *(bytes<0>*)<sym> = t754;

    // 0x1411cc9f0: add ecx, r14d
    *(bytes<0>*)<sym> = t755;

    // 0x1411cc9f3: add r12d, dword ptr [rbp - 0x78]
    *(bytes<0>*)<sym> = t743;

    // 0x1411cc9f7: add r12d, r9d
    *(bytes<0>*)<sym> = t756;

    // 0x1411cc9fa: sub r12d, ecx
    *(bytes<0>*)<sym> = t757;

    // 0x1411ccab0: and eax, ecx
    *(bytes<0>*)<sym> = t758;

    // 0x1411ccab2: lea edi, [rdx + rcx]
    *(bytes<0>*)<sym> = t759;

    // 0x1411ccab8: sub edi, eax
    *(bytes<0>*)<sym> = t760;

    // 0x1411ccabf: and r8d, eax
    *(bytes<0>*)<sym> = t761;

    // 0x1411ccac2: and edi, eax
    *(bytes<0>*)<sym> = t762;

    // 0x1411ccad6: cmp edx, r8d
    *(bytes<0>*)<sym> = t763;

    // 0x1411ccadc: lea edx, [r9 + rax]
    *(bytes<0>*)<sym> = t764;

    // 0x1411ccae7: add r12d, edx
    *(bytes<0>*)<sym> = t765;

    // 0x1411ccaea: add r12d, dword ptr [rbp - 0x170]
    *(bytes<0>*)<sym> = t766;

    // 0x1411ccaf4: and ecx, r15d
    *(bytes<0>*)<sym> = t767;

    // 0x1411ccaf9: cmp edi, r8d
    *(bytes<0>*)<sym> = t768;

    // 0x1411ccb06: and r8d, r9d
    *(bytes<0>*)<sym> = t769;

    // 0x1411ccb09: add r8d, ebx
    *(bytes<0>*)<sym> = t770;

    // 0x1411ccb0c: sub r12d, r8d
    *(bytes<0>*)<sym> = t771;

    // 0x1411ccb0f: and r15d, r12d
    *(bytes<0>*)<sym> = t772;

    // 0x1411ccb1d: test edx, 0x3fffffff
    *(bytes<0>*)<sym> = t773;

    // 0x1411ccb28: cmp dword ptr [rbp - 0x98], ecx
    *(bytes<0>*)<sym> = t774;

    // 0x1411ccb33: cmp r15d, ecx
    *(bytes<0>*)<sym> = t775;

    // 0x1411ccb39: test r8d, 0x3fffffff
    *(bytes<0>*)<sym> = t776;

    // 0x1411ccb6b: movzx eax, r10b
    *(bytes<0>*)<sym> = t777;
    *(bytes<0>*)<sym> = t778;

    // 0x1411ccc73: cmp qword ptr [rbp - 0x128], 0
    *(bytes<0>*)<sym> = v6514;

    // 0x1411cccbb: mov qword ptr [r14], r13
    *(uint8_t*)0x7fff001fee47 = 0xe7;
    *(uint8_t*)0x7fff001fee46 = 0x53;
    *(uint8_t*)0x7fff001fee45 = 0x1e;
    *(uint8_t*)0x7fff001fee44 = 0xb3;
    *(uint8_t*)0x7fff001fee43 = 0xc3;
    *(uint8_t*)0x7fff001fee42 = 0xab;
    *(uint8_t*)0x7fff001fee41 = 0x49;
    *(uint64_t*)0x7fff001fee40 = v9446;

    // 0x1411cccc2: mov qword ptr [r14 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v9459;

    // 0x1411cccca: mov qword ptr [r14 + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t779;
    *(uint8_t*)0x7fff001fee76 = t780;
    *(uint8_t*)0x7fff001fee75 = t781;
    *(uint8_t*)0x7fff001fee74 = t782;
    *(uint8_t*)0x7fff001fee73 = t783;
    *(uint8_t*)0x7fff001fee72 = t784;
    *(uint8_t*)0x7fff001fee71 = t785;
    *(uint64_t*)0x7fff001fee70 = v9472;

    // 0x1411cccd2: mov qword ptr [r14 + 0xa8], rdx
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v9485;

    // 0x1411cccd9: mov qword ptr [r14 + 0xe8], r11
    *(uint8_t*)0x7fff001fef2f = t786;
    *(uint8_t*)0x7fff001fef2e = t787;
    *(uint8_t*)0x7fff001fef2d = t788;
    *(uint8_t*)0x7fff001fef2c = t789;
    *(uint8_t*)0x7fff001fef2b = t790;
    *(uint8_t*)0x7fff001fef2a = t791;
    *(uint8_t*)0x7fff001fef29 = t792;
    *(uint64_t*)0x7fff001fef28 = v8618;

    // 0x1411ccce0: mov qword ptr [r14 + 0xf0], rsi
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v8766;

    // 0x1411ccce7: mov qword ptr [r14 + 0x100], rdi
    *(uint8_t*)0x7fff001fef47 = t793;
    *(uint8_t*)0x7fff001fef46 = t794;
    *(uint8_t*)0x7fff001fef45 = t795;
    *(uint8_t*)0x7fff001fef44 = t796;
    *(uint8_t*)0x7fff001fef43 = t797;
    *(uint8_t*)0x7fff001fef42 = t798;
    *(uint8_t*)0x7fff001fef41 = t799;
    *(uint64_t*)0x7fff001fef40 = v9260;

    // 0x1411cccee: mov qword ptr [r14 + 0x158], r15
    *(uint8_t*)0x7fff001fef9f = t800;
    *(uint8_t*)0x7fff001fef9e = t801;
    *(uint8_t*)0x7fff001fef9d = t802;
    *(uint8_t*)0x7fff001fef9c = t803;
    *(uint8_t*)0x7fff001fef9b = t804;
    *(uint8_t*)0x7fff001fef9a = t805;
    *(uint8_t*)0x7fff001fef99 = t806;
    *(uint64_t*)0x7fff001fef98 = v9274;

    // 0x1411cccfd: movzx ecx, dl
    *(bytes<0>*)<sym> = t807;
    *(bytes<0>*)<sym> = t808;

    // 0x1411ccd00: mov edx, dword ptr [rbp - 0x90]
    *(bytes<0>*)<sym> = t669;

    // 0x1411ccd06: and edx, ecx
    *(bytes<0>*)<sym> = t809;

    // 0x1411ccd08: or edx, ebx
    *(bytes<0>*)<sym> = t810;

    // 0x1411ccd0d: and eax, edx
    *(bytes<0>*)<sym> = t811;

    // 0x1411ccd19: mov qword ptr [r14 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t812;
    *(uint8_t*)0x7fff001fefb6 = t813;
    *(uint8_t*)0x7fff001fefb5 = t814;
    *(uint8_t*)0x7fff001fefb4 = t815;
    *(uint8_t*)0x7fff001fefb3 = t816;
    *(uint8_t*)0x7fff001fefb2 = t817;
    *(uint8_t*)0x7fff001fefb1 = t818;
    *(uint64_t*)0x7fff001fefb0 = v9597;

    // 0x1411ccd61: mov esi, edx
    *(bytes<0>*)<sym> = t819;

    // 0x1411ccd63: sub esi, ecx
    *(bytes<0>*)<sym> = t820;

    // 0x1411ccd89: mov esi, dword ptr [rbp - 0x84]
    *(bytes<0>*)<sym> = t696;

    // 0x1411ccd95: mov r9d, dword ptr [rbp - 0x8c]
    *(bytes<0>*)<sym> = t689;

    // 0x1411ccd9c: and r9d, dword ptr [rbp - 0x88]
    *(bytes<0>*)<sym> = t821;

    // 0x1411ccdd2: mov dword ptr [r15 + 0x198], edi
    *(uint32_t*)0x7fff001fefd8 = 0x6b313e07;

    // 0x1411ccde1: sub edx, ecx
    *(bytes<0>*)<sym> = t822;

    // 0x1411cce14: mov dword ptr [r15 + 0x19c], eax
    *(uint32_t*)0x7fff001fefdc = 0x2d5fee0;

    // 0x1411cce25: mov qword ptr [r15 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v9960;

    // 0x1411cce40: mov qword ptr [r15 + 0x1a8], rax
    *(uint8_t*)0x7fff001fefef = t823;
    *(uint8_t*)0x7fff001fefee = t824;
    *(uint8_t*)0x7fff001fefed = t825;
    *(uint8_t*)0x7fff001fefec = t826;
    *(uint8_t*)0x7fff001fefeb = t827;
    *(uint8_t*)0x7fff001fefea = t828;
    *(uint8_t*)0x7fff001fefe9 = t829;
    *(uint64_t*)0x7fff001fefe8 = v9983;

    // 0x140490fb6: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x49;
    *(uint8_t*)0x7fff001fee39 = 0xf;
    *(uint64_t*)0x7fff001fee38 = 0x140490fbb;

    // 0x140490fc3: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x49;
    *(uint8_t*)0x7fff001feff9 = 0xf;
    *(uint64_t*)0x7fff001feff8 = 0x140490fc7;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t830;
    *(uint8_t*)0x7fff001feff6 = t831;
    *(uint8_t*)0x7fff001feff5 = t832;
    *(uint8_t*)0x7fff001feff4 = t833;
    *(uint8_t*)0x7fff001feff3 = t834;
    *(uint8_t*)0x7fff001feff2 = t835;
    *(uint8_t*)0x7fff001feff1 = t836;
    *(uint64_t*)0x7fff001feff0 = v10246;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t837;
    *(uint8_t*)0x7fff001fefee = t838;
    *(uint8_t*)0x7fff001fefed = t839;
    *(uint8_t*)0x7fff001fefec = t840;
    *(uint8_t*)0x7fff001fefeb = t841;
    *(uint8_t*)0x7fff001fefea = t842;
    *(uint8_t*)0x7fff001fefe9 = t843;
    *(uint64_t*)0x7fff001fefe8 = v10254;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t844;
    *(uint8_t*)0x7fff001fefe6 = t845;
    *(uint8_t*)0x7fff001fefe5 = t846;
    *(uint8_t*)0x7fff001fefe4 = t847;
    *(uint8_t*)0x7fff001fefe3 = t848;
    *(uint8_t*)0x7fff001fefe2 = t849;
    *(uint8_t*)0x7fff001fefe1 = t850;
    *(uint64_t*)0x7fff001fefe0 = v10286;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t851;
    *(uint8_t*)0x7fff001fefde = t852;
    *(uint8_t*)0x7fff001fefdd = t853;
    *(uint8_t*)0x7fff001fefdc = t854;
    *(uint8_t*)0x7fff001fefdb = t855;
    *(uint8_t*)0x7fff001fefda = t856;
    *(uint8_t*)0x7fff001fefd9 = t857;
    *(uint64_t*)0x7fff001fefd8 = v10284;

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
    *(uint8_t*)0x0 = t858;
    *(uint8_t*)0x0 = t858;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t859;
    *(uint8_t*)0x0 = t859;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t860;
    *(uint8_t*)0x0 = t860;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t861;
    *(uint8_t*)0x0 = t861;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t862;
    *(uint8_t*)0x0 = t862;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t863;
    *(uint8_t*)0x0 = t863;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t864;
    *(uint8_t*)0x0 = t864;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t865;
    *(uint8_t*)0x0 = t865;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t866;
    *(uint8_t*)0x0 = t866;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t867;
    *(uint8_t*)0x0 = t867;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t868;
    *(uint8_t*)0x0 = t868;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t869;
    *(uint8_t*)0x0 = t869;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t870;
    *(uint8_t*)0x0 = t870;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t871;
    *(uint8_t*)0x0 = t871;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t872;
    *(uint8_t*)0x0 = t872;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t873;
    *(uint8_t*)0x0 = t873;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t874;
    *(uint8_t*)0x0 = t874;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t875;
    *(uint8_t*)0x0 = t875;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t876;
    *(uint8_t*)0x0 = t876;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t877;
    *(uint8_t*)0x0 = t877;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t878;
    *(uint8_t*)0x0 = t878;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t879;
    *(uint8_t*)0x0 = t879;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t880;
    *(uint8_t*)0x0 = t880;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t881;
    *(uint8_t*)0x0 = t881;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t882;
    *(uint8_t*)0x0 = t882;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t883;
    *(uint8_t*)0x0 = t883;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t884;
    *(uint8_t*)0x0 = t884;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t885;
    *(uint8_t*)0x0 = t885;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t886;
    *(uint8_t*)0x0 = t886;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t887;
    *(uint8_t*)0x0 = t887;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t888;
    *(uint8_t*)0x0 = t888;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t889;
    *(uint8_t*)0x0 = t889;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t890;
    *(uint8_t*)0x0 = t890;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t891;
    *(uint8_t*)0x0 = t891;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t892;
    *(uint8_t*)0x0 = t892;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t893;
    *(uint8_t*)0x0 = t893;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t894;
    *(uint8_t*)0x0 = t894;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t895;
    *(uint8_t*)0x0 = t895;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t896;
    *(uint8_t*)0x0 = t896;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t897;
    *(uint8_t*)0x0 = t897;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t898;
    *(uint8_t*)0x0 = t898;
```
