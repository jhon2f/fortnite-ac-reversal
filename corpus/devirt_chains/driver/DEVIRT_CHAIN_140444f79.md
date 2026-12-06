# Devirtualized pseudocode — chain driver_140444f79

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140444f79` |
| seed | `0x8b4c7b96a23dd94f` |
| insns_emulated | `4000` |
| expected_insns | `1687` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1196` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1544 |
| raw mem_writes | 6278 |
| stmts after lifting | 7822 |
| constant-only writes before fold | 6171 |
| constant-only writes after fold  | 6171 |
| byte-stores coalesced | 166 |
| stmts killed by DCE | 5415 |
| CSE duplicate RHS avoided | 76 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.20 |

## Final register state (meta.final_regs)

```
   rax = 0x7fff001ff060
   rcx = 0x600000000400
   rdx = 0xffffffffffffffff
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x1198
```

## CSE common sub-expressions

```
    t1 = (v4376 ^ v4361)
    t2 = (v4378 * v4361)
    t3 = (v4389 >> 0x3c)
    t4 = (v4398 >> 0x20)
    t5 = (v4400 >> (zext<64>(extract<7:0>(v4391)) & 0x3f))
    t6 = (v4407 ^ v4385)
    t7 = (v4424 * v4361)
    t8 = (v4437 ^ v4435)
    t9 = (v4439 * v4435)
   t10 = (v4450 >> 0x3c)
   t11 = (v4459 >> 0x20)
   t12 = (v4461 >> (zext<64>(extract<7:0>(v4452)) & 0x3f))
   t13 = (v4468 ^ v4446)
   t14 = (v4475 * v4435)
   t15 = (v4482 ^ v4431)
   t16 = (v4493 ^ v4486)
   t17 = (v4504 ^ v4502)
   t18 = (v4506 * v4502)
   t19 = (v4517 >> 0x3c)
   t20 = (v4526 >> 0x20)
   t21 = (v4528 >> (zext<64>(extract<7:0>(v4519)) & 0x3f))
   t22 = (v4535 ^ v4513)
   t23 = (v4542 * v4502)
   t24 = (v4549 ^ v4431)
   t25 = (v4571 ^ v4553)
   t26 = (v4573 | v4495)
   t27 = concat(0x0, ((v4592 == 1) ? 0x1 : 0x0))
   t28 = zext<?>(v4596)
   t29 = (v4608 ^ v4606)
   t30 = (v4610 * v4606)
   t31 = (v4621 >> 0x3c)
   t32 = (v4630 >> 0x20)
   t33 = (v4632 >> (zext<64>(extract<7:0>(v4623)) & 0x3f))
   t34 = (v4639 ^ v4617)
   t35 = (v4646 * v4606)
   t36 = (v4653 ^ v4431)
   t37 = concat(0x0, ((v4679 == 1) ? 0x1 : 0x0))
   t38 = zext<?>(v4710)
   t39 = (v4416 * v4711)
   t40 = (v4700 + v4718)
   t41 = (v4738 - v4753)
   t42 = (v4798 - v4753)
   t43 = (v4800 + v4771)
   t44 = (v4824 + v4816)
   t45 = (v4788 * v4722)
   t46 = (v4826 + v4834)
   t47 = (v4987 * v4838)
   t48 = (v4995 - v4971)
   t49 = (v5007 + v4999)
   t50 = (v5193 ^ v5189)
   t51 = (v5195 * v5189)
   t52 = (v5206 >> 0x3c)
   t53 = (v5215 >> 0x20)
   t54 = (v5217 >> (zext<64>(extract<7:0>(v5208)) & 0x3f))
   t55 = (v5224 ^ v5202)
   t56 = (v5254 * v5189)
   t57 = (v5269 ^ v5267)
   t58 = (v5273 * v5267)
   t59 = (v5284 >> 0x3c)
   t60 = (v5293 >> 0x20)
   t61 = (v5295 >> (zext<64>(extract<7:0>(v5286)) & 0x3f))
   t62 = (v5311 ^ v5309)
   t63 = (v5313 * v5309)
   t64 = (v5324 >> 0x3c)
   t65 = (v5333 >> 0x20)
   t66 = (v5335 >> (zext<64>(extract<7:0>(v5326)) & 0x3f))
   t67 = (v5302 ^ v5280)
   t68 = (v5349 * v5267)
   t69 = (v5342 ^ v5320)
   t70 = (v5360 * v5309)
   t71 = (v5265 ^ v5356)
   t72 = (v5389 + v5371)
   t73 = (v5367 ^ v5356)
   t74 = (v5406 ^ v5399)
   t75 = concat(0x0, ((v5420 == 0) ? 0x1 : 0x0))
   t76 = (v5437 ^ v5435)
   t77 = (v5439 * v5435)
   t78 = (v5450 >> 0x3c)
   t79 = (v5459 >> 0x20)
   t80 = (v5461 >> (zext<64>(extract<7:0>(v5452)) & 0x3f))
   t81 = (v5468 ^ v5446)
   t82 = (v5475 * v5435)
   t83 = (v5482 ^ v5356)
   t84 = (v5493 ^ v5486)
   t85 = concat(0x0, ((v5507 == 0) ? 0x1 : 0x0))
   t86 = (v5502 | v5415)
   t87 = concat(0x0, ((v5534 == 1) ? 0x1 : 0x0))
   t88 = (v5540 ^ v5538)
   t89 = (v5542 * v5538)
   t90 = (v5553 >> 0x3c)
   t91 = (v5562 >> 0x20)
   t92 = (v5564 >> (zext<64>(extract<7:0>(v5555)) & 0x3f))
   t93 = (v5571 ^ v5549)
   t94 = (v5578 * v5538)
   t95 = (v5585 ^ v5356)
   t96 = concat(0x0, ((v5611 == 0) ? 0x1 : 0x0))
   t97 = concat(0x0, ((v5611 == 1) ? 0x1 : 0x0))
   t98 = zext<?>(v5630)
   t99 = (v5391 * v5638)
  t100 = (v5981 - v5944)
  t101 = (v5991 + v5944)
  t102 = (v6112 - v6104)
  t103 = (v6122 + v6114)
  t104 = (v6259 - v6178)
  t105 = (v6530 - v6178)
  t106 = (v6552 ^ v6548)
  t107 = (v6554 * v6548)
  t108 = (v6565 >> 0x3c)
  t109 = (v6574 >> 0x20)
  t110 = (v6576 >> (zext<64>(extract<7:0>(v6567)) & 0x3f))
  t111 = (v6590 + v6540)
  t112 = (v6583 ^ v6561)
  t113 = (v6600 * v6548)
  t114 = (v6613 ^ v6611)
  t115 = (v6615 * v6611)
  t116 = (v6626 >> 0x3c)
  t117 = (v6635 >> 0x20)
  t118 = (v6637 >> (zext<64>(extract<7:0>(v6628)) & 0x3f))
  t119 = (v6644 ^ v6622)
  t120 = (v6651 * v6611)
  t121 = (v6723 - v6715)
  t122 = (v6607 ^ v6658)
  t123 = concat(0x0, ((v6765 == 1) ? 0x1 : 0x0))
  t124 = (v6550 ^ v6773)
  t125 = (v6777 * v6773)
  t126 = (v6788 >> 0x3c)
  t127 = (v6797 >> 0x20)
  t128 = (v6799 >> (zext<64>(extract<7:0>(v6790)) & 0x3f))
  t129 = (v6806 ^ v6784)
  t130 = (v6813 * v6773)
  t131 = (v6820 ^ v6658)
  t132 = concat(0xa2ddc89e8b78be, ((v6839 == 1) ? 0x1 : 0x0))
  t133 = (v6849 ^ v6847)
  t134 = (v6851 * v6847)
  t135 = (v6862 >> 0x3c)
  t136 = (v6871 >> 0x20)
  t137 = (v6873 >> (zext<64>(extract<7:0>(v6864)) & 0x3f))
  t138 = (v6880 ^ v6858)
  t139 = (v6887 * v6847)
  t140 = (v6894 ^ v6658)
  t141 = zext<?>(v6905)
  t142 = concat(extract<63:8>(v6906), (((v6839 == 1) ? 0x1 : 0x0) & ((v6765 == 1) ? 0x1 : 0x0)))
  t143 = concat(0x0, ((v6923 == 1) ? 0x1 : 0x0))
  t144 = concat(extract<63:8>(v6906), ((((v6839 == 1) ? 0x1 : 0x0) & ((v6765 == 1) ? 0x1 : 0x0)) & ((v6923 == 1) ? 0x1 : 0x0)))
  t145 = (v6940 ^ v6938)
  t146 = (v6942 * v6938)
  t147 = (v6953 >> 0x3c)
  t148 = (v6962 >> 0x20)
  t149 = (v6964 >> (zext<64>(extract<7:0>(v6955)) & 0x3f))
  t150 = zext<?>(v6979)
  t151 = zext<?>(v6982)
  t152 = (v6971 ^ v6949)
  t153 = (v6990 * v6938)
  t154 = (v6997 ^ v4431)
  t155 = (v7019 - v6178)
  t156 = (v7053 + v7045)
  t157 = (v6715 + v2792)
  t158 = (v7079 + v7071)
  t159 = (v7130 * v7132)
  t160 = (v7134 - v7138)
  t161 = (v7148 * v7140)
  t162 = (v7138 + v7150)
  t163 = (v7182 - v7154)
  t164 = zext<?>(v7200)
  t165 = zext<?>(v7203)
  t166 = zext<?>(v7211)
  t167 = zext<?>(v7214)
  t168 = zext<?>(v7222)
  t169 = zext<?>(v7231)
  t170 = zext<?>(v7234)
  t171 = zext<?>(v7242)
  t172 = zext<?>(v7251)
  t173 = zext<?>(v7260)
  t174 = zext<?>(v7269)
  t175 = (v7277 >> 0x1b)
  t176 = zext<?>(v7286)
  t177 = zext<?>(v7289)
  t178 = (v7297 >> 0x1a)
  t179 = zext<?>(v7308)
  t180 = concat(0x0, (((~(v7325) & ~(v7329)) == 1) ? 0x1 : 0x0))
  t181 = zext<?>(v7341)
  t182 = zext<?>(v7352)
  t183 = zext<?>(v7361)
  t184 = (v7362 << 0x1b)
  t185 = (v7270 | v7372)
  t186 = zext<?>(v7386)
  t187 = zext<?>(v7394)
  t188 = (v7404 >> 0x36)
  t189 = (v7402 >> 0x35)
  t190 = zext<?>(v7420)
  t191 = zext<?>(v7428)
  t192 = zext<?>(v7437)
  t193 = concat(0x0, ((v7458 == 1) ? 0x1 : 0x0))
  t194 = zext<?>(v7462)
  t195 = concat(0x0, (((~(v7479) & ~(v7483)) == 1) ? 0x1 : 0x0))
  t196 = zext<?>(v7487)
  t197 = zext<?>(v7495)
  t198 = concat(extract<63:16>(v7406), (extract<15:0>(v7406) + zext<?>(v7505)))
  t199 = zext<?>(v7519)
  t200 = (v7528 & v7379)
  t201 = zext<?>(v7537)
  t202 = (v7538 << 0x36)
  t203 = (v7530 - v7154)
  t204 = (v7553 + v7546)
  t205 = (v7154 + v7192)
  t206 = (v7561 - v7192)
  t207 = (v7621 - v7585)
  t208 = -(v7585)
  t209 = (v7647 + v7614)
  t210 = (v7192 + v7150)
  t211 = (v7140 - v7663)
  t212 = (v7781 + v7779)
  t213 = (v7783 + v7760)
  t214 = zext<?>(v7904)
  t215 = zext<?>(v7907)
  t216 = zext<?>(v7917)
  t217 = zext<?>(v7920)
  t218 = zext<?>(v7928)
  t219 = zext<?>(v7937)
  t220 = zext<?>(v7946)
  t221 = zext<?>(v7954)
  t222 = zext<?>(v7963)
  t223 = zext<?>(v7966)
  t224 = zext<?>(v7975)
  t225 = (v7983 >> 0x15)
  t226 = zext<?>(v7992)
  t227 = zext<?>(v7995)
  t228 = (v8003 >> 0x14)
  t229 = zext<?>(v8012)
  t230 = concat(0x0, (((~(v8029) & ~(v8033)) == 1) ? 0x1 : 0x0))
  t231 = zext<?>(v8045)
  t232 = zext<?>(v8056)
  t233 = zext<?>(v8065)
  t234 = (v8066 << 0x15)
  t235 = (v7976 | v8076)
  t236 = zext<?>(v8090)
  t237 = (v8098 >> 0x2a)
  t238 = zext<?>(v8107)
  t239 = zext<?>(v8110)
  t240 = (v8118 >> 0x29)
  t241 = zext<?>(v8127)
  t242 = zext<?>(v8135)
  t243 = concat(0x0, (((~(v8152) & ~(v8156)) == 1) ? 0x1 : 0x0))
  t244 = zext<?>(v8167)
  t245 = concat(0x0, ((v8173 == 1) ? 0x1 : 0x0))
  t246 = zext<?>(v8177)
  t247 = zext<?>(v8180)
  t248 = zext<?>(v8188)
  t249 = zext<?>(v8204)
  t250 = zext<?>(v8215)
  t251 = zext<?>(v8224)
  t252 = (v8225 << 0x2a)
  t253 = (v8083 & v8242)
  t254 = (v8244 | v8235)
  t255 = (v8258 >> 0x3f)
  t256 = zext<?>(v8267)
  t257 = (v8275 >> 0x3e)
  t258 = concat(extract<63:8>(v8277), (extract<7:0>(v8277) ^ extract<7:0>(v8267)))
  t259 = zext<?>(v8293)
  t260 = zext<?>(v8301)
  t261 = concat(0x1fff, (((~(v8311) & ~(v8315)) == 1) ? 0x1 : 0x0))
  t262 = concat(0x1fff, ((((~(v8311) & ~(v8315)) == 1) ? 0x1 : 0x0) ^ (extract<7:0>(v8277) ^ extract<7:0>(v8267))))
  t263 = concat(0x0, (((v8173 == 1) ? 0x1 : 0x0) & (((~(v8029) & ~(v8033)) == 1) ? 0x1 : 0x0)))
  t264 = concat(0x0, ((((~(v8152) & ~(v8156)) == 1) ? 0x1 : 0x0) | (((v8173 == 1) ? 0x1 : 0x0) & (((~(v8029) & ~(v8033)) == 1) ? 0x1 : 0x0))))
  t265 = zext<?>(v8340)
  t266 = zext<?>(v8348)
  t267 = concat(extract<63:8>(v8349), ((v8362 == 1) ? 0x1 : 0x0))
  t268 = concat(extract<63:8>(v8349), (((v8362 == 1) ? 0x1 : 0x0) & ((((~(v8152) & ~(v8156)) == 1) ? 0x1 : 0x0) | (((v8173 == 1) ? 0x1 : 0x0) & (((~(v8029) & ~(v8033)) == 1) ? 0x1 : 0x0)))))
  t269 = concat(0x0, (((~(v8375) & ~(v8379)) == 1) ? 0x1 : 0x0))
  t270 = concat(0x0, ((((~(v8375) & ~(v8379)) == 1) ? 0x1 : 0x0) | (((v8362 == 1) ? 0x1 : 0x0) & ((((~(v8152) & ~(v8156)) == 1) ? 0x1 : 0x0) | (((v8173 == 1) ? 0x1 : 0x0) & (((~(v8029) & ~(v8033)) == 1) ? 0x1 : 0x0))))))
  t271 = concat(0x0, (((((~(v8375) & ~(v8379)) == 1) ? 0x1 : 0x0) | (((v8362 == 1) ? 0x1 : 0x0) & ((((~(v8152) & ~(v8156)) == 1) ? 0x1 : 0x0) | (((v8173 == 1) ? 0x1 : 0x0) & (((~(v8029) & ~(v8033)) == 1) ? 0x1 : 0x0))))) ^ ((((~(v8311) & ~(v8315)) == 1) ? 0x1 : 0x0) ^ (extract<7:0>(v8277) ^ extract<7:0>(v8267)))))
  t272 = zext<?>(v8398)
  t273 = (v8399 << 0x3f)
  t274 = ((extract<0:0>((v8251 >> 0x3f)) == 0) ? v8251 : (v8251 & (v8251 - 0x8000000000000000)))
  t275 = (v8409 | v8401)
  t276 = (v8429 + v8411)
  t277 = (v8441 + v8449)
  t278 = (v8567 - v8569)
  t279 = (v8579 + v8569)
  t280 = (v8602 - v7781)
  t281 = (v8612 + v7781)
  t282 = (v8648 | v5613)
  t283 = (v8657 | v8650)
  t284 = (v8708 | v8690)
  t285 = (v8715 * v8467)
  t286 = (v8728 * v8722)
  t287 = (v8735 + v8670)
  t288 = (v8722 * v8666)
  t289 = (v8766 ^ v8762)
  t290 = (v8768 * v8762)
  t291 = (v8779 >> 0x3c)
  t292 = (v8788 >> 0x20)
  t293 = (v8790 >> (zext<64>(extract<7:0>(v8781)) & 0x3f))
  t294 = (v8797 ^ v8775)
  t295 = (v8813 ^ v8811)
  t296 = (v8815 * v8811)
  t297 = (v8826 >> 0x3c)
  t298 = (v8835 >> 0x20)
  t299 = (v8837 >> (zext<64>(extract<7:0>(v8828)) & 0x3f))
  t300 = (v8804 * v8762)
  t301 = (v8844 ^ v8822)
  t302 = (v8855 * v8811)
  t303 = (v8862 ^ v8851)
  t304 = (v8884 ^ v8866)
  t305 = (v8893 + v8886)
  t306 = (v8903 - v8764)
  t307 = (v8913 + v8764)
  t308 = zext<?>(v8936)
  t309 = zext<?>(v8941)
  t310 = zext<?>(v8949)
  t311 = zext<?>(v8952)
  t312 = (v8969 >> 0x15)
  t313 = zext<?>(v8978)
  t314 = zext<?>(v8981)
  t315 = concat(0x0, (((~(v9000) & ~(v9004)) == 1) ? 0x1 : 0x0))
  t316 = zext<?>(v9008)
  t317 = zext<?>(v9017)
  t318 = (v9018 << 0x15)
  t319 = (v8953 | v9028)
  t320 = zext<?>(v9042)
  t321 = (v9059 >> 0x2a)
  t322 = zext<?>(v9068)
  t323 = zext<?>(v9071)
  t324 = concat(0x0, (((~(v9088) & ~(v9092)) == 1) ? 0x1 : 0x0))
  t325 = concat(0x0, ((v9108 == 1) ? 0x1 : 0x0))
  t326 = zext<?>(v9112)
  t327 = zext<?>(v9115)
  t328 = zext<?>(v9123)
  t329 = zext<?>(v9131)
  t330 = zext<?>(v9140)
  t331 = (v9141 << 0x2a)
  t332 = (v9035 & v9158)
  t333 = (v9160 | v9151)
  t334 = (v8895 >> 0x3f)
  t335 = zext<?>(v9190)
  t336 = zext<?>(v9198)
  t337 = concat(extract<63:8>(v9183), (((~(v9208) & ~(v9212)) == 1) ? 0x1 : 0x0))
  t338 = concat(0x0, (((v9108 == 1) ? 0x1 : 0x0) & (((~(v9000) & ~(v9004)) == 1) ? 0x1 : 0x0)))
  t339 = concat(0x0, ((((~(v9088) & ~(v9092)) == 1) ? 0x1 : 0x0) | (((v9108 == 1) ? 0x1 : 0x0) & (((~(v9000) & ~(v9004)) == 1) ? 0x1 : 0x0))))
  t340 = concat(0x0, ((v9235 == 1) ? 0x1 : 0x0))
  t341 = concat(0x0, (((v9235 == 1) ? 0x1 : 0x0) & ((((~(v9088) & ~(v9092)) == 1) ? 0x1 : 0x0) | (((v9108 == 1) ? 0x1 : 0x0) & (((~(v9000) & ~(v9004)) == 1) ? 0x1 : 0x0)))))
  t342 = concat(0x0, ((((v9235 == 1) ? 0x1 : 0x0) & ((((~(v9088) & ~(v9092)) == 1) ? 0x1 : 0x0) | (((v9108 == 1) ? 0x1 : 0x0) & (((~(v9000) & ~(v9004)) == 1) ? 0x1 : 0x0)))) | (((~(v9208) & ~(v9212)) == 1) ? 0x1 : 0x0)))
  t343 = concat(0x0, (((((v9235 == 1) ? 0x1 : 0x0) & ((((~(v9088) & ~(v9092)) == 1) ? 0x1 : 0x0) | (((v9108 == 1) ? 0x1 : 0x0) & (((~(v9000) & ~(v9004)) == 1) ? 0x1 : 0x0)))) | (((~(v9208) & ~(v9212)) == 1) ? 0x1 : 0x0)) ^ extract<7:0>(v9183)))
  t344 = zext<?>(v9261)
  t345 = (v9262 << 0x3f)
  t346 = ((extract<0:0>((v9167 >> 0x3f)) == 0) ? v9167 : (v9167 & (v9167 - 0x8000000000000000)))
  t347 = (v9272 | v9264)
  t348 = (v9281 - v9274)
  t349 = (v9283 * v9291)
  t350 = (v9293 + v8747)
  t351 = (v9360 * v9362)
  t352 = (v9368 * v9364)
  t353 = (v9364 * v9374)
  t354 = (v9376 + v9362)
  t355 = (v9388 - v9362)
  t356 = (v9380 + v9406)
  t357 = (v9370 - v9406)
  t358 = (v9834 - v9836)
  t359 = (v9848 + v9832)
  t360 = (v9888 * v9890)
  t361 = (v9892 + v9418)
  t362 = (v10076 * v10078)
  t363 = (v10084 * v10080)
  t364 = (v10090 - v10078)
  t365 = (v10080 * v10108)
  t366 = (v10110 + v10078)
  t367 = (v10114 + v10122)
  t368 = (v10086 - v10122)
  t369 = (v10142 * v10078)
  t370 = (v10144 + v10134)
  t371 = (v10160 ^ v8866)
  t372 = (v10169 * v10162)
  t373 = (v10134 - v10078)
  t374 = (v10182 + v10176)
  t375 = (v10242 + v10234)
  t376 = (v10266 | v8690)
  t377 = (v10292 * v10284)
  t378 = (v10311 - v10313)
  t379 = (v10325 + v10313)
  t380 = (v10359 - v10352)
  t381 = (v10369 + v10361)
  t382 = (v10385 + v10379)
  t383 = zext<?>(v10506)
  t384 = concat(extract<63:8>(v10507), (((v4679 == 1) ? 0x1 : 0x0) & v4603))
  t385 = concat(0x0, (((v6765 == 1) ? 0x1 : 0x0) & ((v6923 == 1) ? 0x1 : 0x0)))
  t386 = concat(0x0, ((((v6765 == 1) ? 0x1 : 0x0) & ((v6923 == 1) ? 0x1 : 0x0)) & ((v6839 == 1) ? 0x1 : 0x0)))
  t387 = concat(0x0, (((((v6765 == 1) ? 0x1 : 0x0) & ((v6923 == 1) ? 0x1 : 0x0)) & ((v6839 == 1) ? 0x1 : 0x0)) | (((v4679 == 1) ? 0x1 : 0x0) & v4603)))
  t388 = zext<?>(v10540)
  t389 = zext<?>(v10612)
  t390 = zext<?>(v10615)
  t391 = zext<?>(v10625)
  t392 = zext<?>(v10628)
  t393 = zext<?>(v10636)
  t394 = zext<?>(v10645)
  t395 = zext<?>(v10654)
  t396 = zext<?>(v10662)
  t397 = zext<?>(v10671)
  t398 = zext<?>(v10680)
  t399 = zext<?>(v10689)
  t400 = (v10697 >> 0x18)
  t401 = zext<?>(v10706)
  t402 = zext<?>(v10709)
  t403 = (v10610 >> 0x17)
  t404 = zext<?>(v10724)
  t405 = concat(0x0, (((~(v10741) & ~(v10745)) == 1) ? 0x1 : 0x0))
  t406 = zext<?>(v10774)
  t407 = zext<?>(v10785)
  t408 = zext<?>(v10794)
  t409 = (v10795 << 0x18)
  t410 = (v10690 | v10805)
  t411 = zext<?>(v10819)
  t412 = zext<?>(v10827)
  t413 = (v10837 >> 0x30)
  t414 = (v10835 >> 0x2f)
  t415 = zext<?>(v10853)
  t416 = concat(0x0, (((~(v10870) & ~(v10874)) == 1) ? 0x1 : 0x0))
  t417 = zext<?>(v10878)
  t418 = zext<?>(v10886)
  t419 = concat(0x0, ((v10907 == 1) ? 0x1 : 0x0))
  t420 = zext<?>(v10911)
  t421 = zext<?>(v10919)
  t422 = zext<?>(v10927)
  t423 = concat(extract<63:16>(v10839), (extract<15:0>(v10839) + zext<?>(v10938)))
  t424 = zext<?>(v11143)
  t425 = (v11152 & v10812)
  t426 = zext<?>(v11161)
  t427 = (v11162 << 0x30)
  t428 = (v11154 | v11170)
  t429 = (v11193 - v11177)
  t430 = (v11203 * v11207)
  t431 = (v11177 + v11209)
  t432 = (v11186 - v11213)
  t433 = (v11229 + v11221)
  t434 = (v11213 + v11239)
  t435 = (v11239 + v11209)
  t436 = (v11259 - v11251)
  t437 = (v11269 - v11243)
  t438 = -(v11285)
  t439 = (v11501 - v11499)
  t440 = (v11511 + v11503)
  t441 = (v11499 + v11392)
  t442 = (v11535 + v11533)
  t443 = (v11564 * v11207)
  t444 = (v11570 + v11566)
  t445 = (v11566 - v11580)
  t446 = (v11584 + v11592)
  t447 = (v11608 + v11600)
  t448 = (v11592 + v11622)
  t449 = (v11650 + v11642)
  t450 = (v11666 * v11664)
  t451 = (v11672 + v11664)
  t452 = (v11668 + v2961)
  t453 = (v11692 + v11580)
  t454 = (v11748 + v11740)
  t455 = (v11750 + v10946)
  t456 = extract<63:56>(v2048)
  t457 = extract<55:48>(v2048)
  t458 = extract<47:40>(v2048)
  t459 = extract<39:32>(v2048)
  t460 = extract<31:24>(v2048)
  t461 = extract<23:16>(v2048)
  t462 = extract<15:8>(v2048)
  t463 = extract<63:56>(v2050)
  t464 = extract<55:48>(v2050)
  t465 = extract<47:40>(v2050)
  t466 = extract<39:32>(v2050)
  t467 = extract<31:24>(v2050)
  t468 = extract<23:16>(v2050)
  t469 = extract<15:8>(v2050)
  t470 = extract<63:56>(v2054)
  t471 = extract<55:48>(v2054)
  t472 = extract<47:40>(v2054)
  t473 = extract<39:32>(v2054)
  t474 = extract<31:24>(v2054)
  t475 = extract<23:16>(v2054)
  t476 = extract<15:8>(v2054)
  t477 = extract<63:56>(v2058)
  t478 = extract<55:48>(v2058)
  t479 = extract<47:40>(v2058)
  t480 = extract<39:32>(v2058)
  t481 = extract<31:24>(v2058)
  t482 = extract<23:16>(v2058)
  t483 = extract<15:8>(v2058)
  t484 = extract<63:56>(v2056)
  t485 = extract<55:48>(v2056)
  t486 = extract<47:40>(v2056)
  t487 = extract<39:32>(v2056)
  t488 = extract<31:24>(v2056)
  t489 = extract<23:16>(v2056)
  t490 = extract<15:8>(v2056)
  t491 = extract<63:56>(v2051)
  t492 = extract<55:48>(v2051)
  t493 = extract<47:40>(v2051)
  t494 = extract<39:32>(v2051)
  t495 = extract<31:24>(v2051)
  t496 = extract<23:16>(v2051)
  t497 = extract<15:8>(v2051)
  t498 = extract<63:56>(v2053)
  t499 = extract<55:48>(v2053)
  t500 = extract<47:40>(v2053)
  t501 = extract<39:32>(v2053)
  t502 = extract<31:24>(v2053)
  t503 = extract<23:16>(v2053)
  t504 = extract<15:8>(v2053)
  t505 = extract<63:56>(v2055)
  t506 = extract<55:48>(v2055)
  t507 = extract<47:40>(v2055)
  t508 = extract<39:32>(v2055)
  t509 = extract<31:24>(v2055)
  t510 = extract<23:16>(v2055)
  t511 = extract<15:8>(v2055)
  t512 = extract<63:56>(v2057)
  t513 = extract<55:48>(v2057)
  t514 = extract<47:40>(v2057)
  t515 = extract<39:32>(v2057)
  t516 = extract<31:24>(v2057)
  t517 = extract<23:16>(v2057)
  t518 = extract<15:8>(v2057)
  t519 = extract<63:56>(v2403)
  t520 = extract<55:48>(v2403)
  t521 = extract<47:40>(v2403)
  t522 = extract<39:32>(v2403)
  t523 = extract<31:24>(v2403)
  t524 = extract<23:16>(v2403)
  t525 = extract<15:8>(v2403)
  t526 = extract<63:56>(v2059)
  t527 = extract<55:48>(v2059)
  t528 = extract<47:40>(v2059)
  t529 = extract<39:32>(v2059)
  t530 = extract<31:24>(v2059)
  t531 = extract<23:16>(v2059)
  t532 = extract<15:8>(v2059)
  t533 = extract<63:56>(v2049)
  t534 = extract<55:48>(v2049)
  t535 = extract<47:40>(v2049)
  t536 = extract<39:32>(v2049)
  t537 = extract<31:24>(v2049)
  t538 = extract<23:16>(v2049)
  t539 = extract<15:8>(v2049)
  t540 = extract<63:56>(v2805)
  t541 = extract<55:48>(v2805)
  t542 = extract<47:40>(v2805)
  t543 = extract<39:32>(v2805)
  t544 = extract<31:24>(v2805)
  t545 = extract<23:16>(v2805)
  t546 = extract<15:8>(v2805)
  t547 = extract<63:56>(v2818)
  t548 = extract<55:48>(v2818)
  t549 = extract<47:40>(v2818)
  t550 = extract<39:32>(v2818)
  t551 = extract<31:24>(v2818)
  t552 = extract<23:16>(v2818)
  t553 = extract<15:8>(v2818)
  t554 = extract<63:56>(v2931)
  t555 = extract<55:48>(v2931)
  t556 = extract<47:40>(v2931)
  t557 = extract<39:32>(v2931)
  t558 = extract<31:24>(v2931)
  t559 = extract<23:16>(v2931)
  t560 = extract<15:8>(v2931)
  t561 = extract<63:56>(v2948)
  t562 = extract<55:48>(v2948)
  t563 = extract<47:40>(v2948)
  t564 = extract<39:32>(v2948)
  t565 = extract<31:24>(v2948)
  t566 = extract<23:16>(v2948)
  t567 = extract<15:8>(v2948)
  t568 = extract<63:56>(v2974)
  t569 = extract<55:48>(v2974)
  t570 = extract<47:40>(v2974)
  t571 = extract<39:32>(v2974)
  t572 = extract<31:24>(v2974)
  t573 = extract<23:16>(v2974)
  t574 = extract<15:8>(v2974)
  t575 = extract<63:56>(v3000)
  t576 = extract<55:48>(v3000)
  t577 = extract<47:40>(v3000)
  t578 = extract<39:32>(v3000)
  t579 = extract<31:24>(v3000)
  t580 = extract<23:16>(v3000)
  t581 = extract<15:8>(v3000)
  t582 = extract<63:56>(v3013)
  t583 = extract<55:48>(v3013)
  t584 = extract<47:40>(v3013)
  t585 = extract<39:32>(v3013)
  t586 = extract<31:24>(v3013)
  t587 = extract<23:16>(v3013)
  t588 = extract<15:8>(v3013)
  t589 = extract<63:56>(v3026)
  t590 = extract<55:48>(v3026)
  t591 = extract<47:40>(v3026)
  t592 = extract<39:32>(v3026)
  t593 = extract<31:24>(v3026)
  t594 = extract<23:16>(v3026)
  t595 = extract<15:8>(v3026)
  t596 = extract<63:56>(v3039)
  t597 = extract<55:48>(v3039)
  t598 = extract<47:40>(v3039)
  t599 = extract<39:32>(v3039)
  t600 = extract<31:24>(v3039)
  t601 = extract<23:16>(v3039)
  t602 = extract<15:8>(v3039)
  t603 = extract<63:56>(v3052)
  t604 = extract<55:48>(v3052)
  t605 = extract<47:40>(v3052)
  t606 = extract<39:32>(v3052)
  t607 = extract<31:24>(v3052)
  t608 = extract<23:16>(v3052)
  t609 = extract<15:8>(v3052)
  t610 = extract<63:56>(v3091)
  t611 = extract<55:48>(v3091)
  t612 = extract<47:40>(v3091)
  t613 = extract<39:32>(v3091)
  t614 = extract<31:24>(v3091)
  t615 = extract<23:16>(v3091)
  t616 = extract<15:8>(v3091)
  t617 = extract<63:56>(v4431)
  t618 = extract<55:48>(v4431)
  t619 = extract<47:40>(v4431)
  t620 = extract<39:32>(v4431)
  t621 = extract<31:24>(v4431)
  t622 = extract<23:16>(v4431)
  t623 = extract<15:8>(v4431)
  t624 = extract<31:0>(v4594)
  t625 = ((v4592 == 1) ? 0x1 : 0x0)
  t626 = (v4657 - v4664)
  t627 = ((v4679 == 1) ? 0x1 : 0x0)
  t628 = extract<31:0>(v4681)
  t629 = (v4596 & extract<31:0>(v4681))
  t630 = extract<63:56>(v4722)
  t631 = extract<55:48>(v4722)
  t632 = extract<47:40>(v4722)
  t633 = extract<39:32>(v4722)
  t634 = extract<31:24>(v4710)
  t635 = extract<23:16>(v4710)
  t636 = extract<15:8>(v4710)
  t637 = extract<63:56>(v5371)
  t638 = extract<55:48>(v5371)
  t639 = extract<47:40>(v5371)
  t640 = extract<39:32>(v5371)
  t641 = extract<31:24>(v5371)
  t642 = extract<23:16>(v5371)
  t643 = extract<15:8>(v5371)
  t644 = (v5589 - v5596)
  t645 = (extract<31:0>(v5628) & extract<31:0>(v5536))
  t646 = extract<63:56>(v5631)
  t647 = extract<55:48>(v5631)
  t648 = extract<47:40>(v5631)
  t649 = extract<39:32>(v5631)
  t650 = extract<31:24>(v5630)
  t651 = extract<23:16>(v5630)
  t652 = extract<15:8>(v5630)
  t653 = (v6750 - v6757)
  t654 = ((v6765 == 1) ? 0x1 : 0x0)
  t655 = (v6824 - v6831)
  t656 = ((v6839 == 1) ? 0x1 : 0x0)
  t657 = extract<31:0>(v6841)
  t658 = (v6898 - v6915)
  t659 = ((v6923 == 1) ? 0x1 : 0x0)
  t660 = ((((v6839 == 1) ? 0x1 : 0x0) & ((v6765 == 1) ? 0x1 : 0x0)) & ((v6923 == 1) ? 0x1 : 0x0))
  t661 = zext<?>(v6978)
  t662 = (v6979 | v4710)
  t663 = extract<63:56>(v7001)
  t664 = extract<55:48>(v7001)
  t665 = extract<47:40>(v7001)
  t666 = extract<39:32>(v7001)
  t667 = extract<31:24>(v7001)
  t668 = extract<23:16>(v7001)
  t669 = extract<15:8>(v7001)
  t670 = extract<63:56>(v7111)
  t671 = extract<55:48>(v7111)
  t672 = extract<47:40>(v7111)
  t673 = extract<39:32>(v7111)
  t674 = extract<31:24>(v7111)
  t675 = extract<23:16>(v7111)
  t676 = extract<15:8>(v7111)
  t677 = extract<31:0>(v7198)
  t678 = (v7200 & 0x7ffffff)
  t679 = (v7211 & 0x39cf6e0)
  t680 = (v7214 + v7214)
  t681 = extract<31:0>((0x79cf6e0 + v7198))
  t682 = (v7231 & 0x7ffffff)
  t683 = -(v7222)
  t684 = (v7242 + extract<31:0>(v7198))
  t685 = (v7251 + 0x79cf6e0)
  t686 = (v7260 & 0x7ffffff)
  t687 = extract<31:0>(v7279)
  t688 = (v7286 & 0x7ffffff)
  t689 = (extract<31:0>(v7301) & 0x6841e93)
  t690 = (v7269 - v7234)
  t691 = (v7234 - v7203)
  t692 = ((extract<31:0>(v7279) + 0x3420f49) + zext<?>(v7335))
  t693 = (v7341 - v7308)
  t694 = (v7352 - extract<31:0>(v7331))
  t695 = (v7361 & 0x7ffffff)
  t696 = (v7341 & 0x7ffffff)
  t697 = (extract<31:0>(v7413) & 0x3ea)
  t698 = (v7308 + extract<31:0>(v7331))
  t699 = -(v7428)
  t700 = (v7437 & 0x7ffffff)
  t701 = (extract<31:0>(v7460) & extract<31:0>(v7331))
  t702 = (v7386 - v7394)
  t703 = (extract<31:0>(v7485) | v7462)
  t704 = (v7487 | v7420)
  t705 = (v7394 - v7289)
  t706 = (extract<31:0>(v7511) - v7495)
  t707 = (v7519 + 0x3f5)
  t708 = extract<63:56>(v7719)
  t709 = extract<55:48>(v7719)
  t710 = extract<47:40>(v7719)
  t711 = extract<39:32>(v7719)
  t712 = extract<31:24>(v7719)
  t713 = extract<23:16>(v7719)
  t714 = extract<15:8>(v7719)
  t715 = extract<31:0>(v7781)
  t716 = (v7904 & 0x1fffff)
  t717 = (v7917 & 0x212da)
  t718 = (v7920 + v7920)
  t719 = (0x212da + extract<31:0>(v7781))
  t720 = (v7937 & 0x1fffff)
  t721 = -(v7928)
  t722 = extract<31:0>((v7781 + v7955))
  t723 = (v7963 + 0x212da)
  t724 = (v7966 & 0x1fffff)
  t725 = extract<31:0>(v7985)
  t726 = (v7992 & 0x1fffff)
  t727 = (extract<31:0>(v8005) & 0x58fc0)
  t728 = (v7975 - v7946)
  t729 = (v7946 - v7907)
  t730 = ((extract<31:0>(v7985) + 0x2c7e0) + zext<?>(v8039))
  t731 = (v8045 - v8012)
  t732 = (v8056 - extract<31:0>(v8035))
  t733 = (v8065 & 0x1fffff)
  t734 = extract<31:0>(v8100)
  t735 = (v8107 & 0x1fffff)
  t736 = (extract<31:0>(v8120) & 0x1c987a)
  t737 = (v8045 & 0x1fffff)
  t738 = (v8090 - v8135)
  t739 = (v8012 | extract<31:0>(v8035))
  t740 = extract<31:0>(v8175)
  t741 = (v8177 & extract<31:0>(v8035))
  t742 = (v8180 | extract<31:0>(v8158))
  t743 = (v8135 - v7995)
  t744 = ((extract<31:0>(v8100) + 0x1e4c3d) + zext<?>(v8198))
  t745 = (v8204 - v8127)
  t746 = (v8215 - v8188)
  t747 = (extract<31:0>(v8260) ^ 0xe4793b)
  t748 = (v8224 & 0x1fffff)
  t749 = (v8204 & 0x1fffff)
  t750 = (v8110 - v8301)
  t751 = (v8188 | v8127)
  t752 = -(v8340)
  t753 = (v8348 & 0x1fffff)
  t754 = (v8293 - v8301)
  t755 = (((((~(v8375) & ~(v8379)) == 1) ? 0x1 : 0x0) | (((v8362 == 1) ? 0x1 : 0x0) & ((((~(v8152) & ~(v8156)) == 1) ? 0x1 : 0x0) | (((v8173 == 1) ? 0x1 : 0x0) & (((~(v8029) & ~(v8033)) == 1) ? 0x1 : 0x0))))) ^ ((((~(v8311) & ~(v8315)) == 1) ? 0x1 : 0x0) ^ (extract<7:0>(v8277) ^ extract<7:0>(v8267))))
  t756 = zext<?>(v8397)
  t757 = extract<63:56>(v8411)
  t758 = extract<55:48>(v8411)
  t759 = extract<47:40>(v8411)
  t760 = extract<39:32>(v8411)
  t761 = extract<31:24>(v8411)
  t762 = extract<23:16>(v8411)
  t763 = extract<15:8>(v8411)
  t764 = extract<63:56>(v8583)
  t765 = extract<55:48>(v8583)
  t766 = extract<47:40>(v8583)
  t767 = extract<39:32>(v8583)
  t768 = extract<31:24>(v8583)
  t769 = extract<23:16>(v8583)
  t770 = extract<15:8>(v8583)
  t771 = extract<63:56>(v8629)
  t772 = extract<55:48>(v8629)
  t773 = extract<47:40>(v8629)
  t774 = extract<39:32>(v8629)
  t775 = extract<31:24>(v8629)
  t776 = extract<23:16>(v8629)
  t777 = extract<15:8>(v8629)
  t778 = extract<63:56>(v8747)
  t779 = extract<55:48>(v8747)
  t780 = extract<47:40>(v8747)
  t781 = extract<39:32>(v8747)
  t782 = extract<31:24>(v8747)
  t783 = extract<23:16>(v8747)
  t784 = extract<15:8>(v8747)
  t785 = extract<63:56>(v8866)
  t786 = extract<55:48>(v8866)
  t787 = extract<47:40>(v8866)
  t788 = extract<39:32>(v8866)
  t789 = extract<31:24>(v8866)
  t790 = extract<23:16>(v8866)
  t791 = extract<15:8>(v8866)
  t792 = extract<63:56>(v8917)
  t793 = extract<55:48>(v8917)
  t794 = extract<47:40>(v8917)
  t795 = extract<39:32>(v8917)
  t796 = extract<31:24>(v8917)
  t797 = extract<23:16>(v8917)
  t798 = extract<15:8>(v8917)
  t799 = extract<31:0>(v8895)
  t800 = (v8936 & 0x1fffff)
  t801 = extract<31:0>((v8467 + v8895))
  t802 = (v8949 & 0x1fffff)
  t803 = extract<31:0>(v8971)
  t804 = (v8978 & 0x1fffff)
  t805 = (v8941 - v8952)
  t806 = (0x3fff800 + extract<31:0>(v9006))
  t807 = (extract<31:0>(v8971) + v9008)
  t808 = (v9017 & 0x1fffff)
  t809 = extract<31:0>(v9061)
  t810 = (v9068 & 0x1fffff)
  t811 = (v8981 - v9042)
  t812 = (v9008 & 0x1fffff)
  t813 = extract<31:0>(v9110)
  t814 = (v9112 & extract<31:0>(v9006))
  t815 = (v9115 | extract<31:0>(v9094))
  t816 = (v9123 + 0x1f)
  t817 = (extract<31:0>(v9061) + v9131)
  t818 = extract<31:0>(v9183)
  t819 = (v9140 & 0x1fffff)
  t820 = (v9071 - v9198)
  t821 = (v9131 & 0x1fffff)
  t822 = (((((v9235 == 1) ? 0x1 : 0x0) & ((((~(v9088) & ~(v9092)) == 1) ? 0x1 : 0x0) | (((v9108 == 1) ? 0x1 : 0x0) & (((~(v9000) & ~(v9004)) == 1) ? 0x1 : 0x0)))) | (((~(v9208) & ~(v9212)) == 1) ? 0x1 : 0x0)) ^ extract<7:0>(v9183))
  t823 = zext<?>(v9260)
  t824 = extract<63:56>(v9309)
  t825 = extract<55:48>(v9309)
  t826 = extract<47:40>(v9309)
  t827 = extract<39:32>(v9309)
  t828 = extract<31:24>(v9309)
  t829 = extract<23:16>(v9309)
  t830 = extract<15:8>(v9309)
  t831 = extract<63:56>(v9940)
  t832 = extract<55:48>(v9940)
  t833 = extract<47:40>(v9940)
  t834 = extract<39:32>(v9940)
  t835 = extract<31:24>(v9940)
  t836 = extract<23:16>(v9940)
  t837 = extract<15:8>(v9940)
  t838 = extract<63:56>(v10329)
  t839 = extract<55:48>(v10329)
  t840 = extract<47:40>(v10329)
  t841 = extract<39:32>(v10329)
  t842 = extract<31:24>(v10329)
  t843 = extract<23:16>(v10329)
  t844 = extract<15:8>(v10329)
  t845 = extract<63:56>(v10393)
  t846 = extract<55:48>(v10393)
  t847 = extract<47:40>(v10393)
  t848 = extract<39:32>(v10393)
  t849 = extract<31:24>(v10393)
  t850 = extract<23:16>(v10393)
  t851 = extract<15:8>(v10393)
  t852 = (((((v6765 == 1) ? 0x1 : 0x0) & ((v6923 == 1) ? 0x1 : 0x0)) & ((v6839 == 1) ? 0x1 : 0x0)) | (((v4679 == 1) ? 0x1 : 0x0) & v4603))
  t853 = zext<?>(v10539)
  t854 = extract<31:0>(v10610)
  t855 = (v10612 & 0xffffff)
  t856 = (v10625 & 0x723264)
  t857 = (v10628 + v10628)
  t858 = (0x723264 + extract<31:0>(v10610))
  t859 = (v10645 & 0xffffff)
  t860 = -(v10636)
  t861 = (v10662 + extract<31:0>(v10610))
  t862 = (v10671 + 0x723264)
  t863 = (v10680 & 0xffffff)
  t864 = extract<31:0>(v10699)
  t865 = (v10706 & 0xffffff)
  t866 = (extract<31:0>(v10717) & 0x6486e0)
  t867 = (v10689 - v10654)
  t868 = (v10654 - v10615)
  t869 = ((extract<31:0>(v10699) + 0xffb24370) + zext<?>(v10768))
  t870 = (v10774 - v10724)
  t871 = (v10785 - extract<31:0>(v10747))
  t872 = (v10794 & 0xffffff)
  t873 = (v10774 & 0xffffff)
  t874 = (extract<31:0>(v10846) & 0x1ca2d)
  t875 = (v10819 - v10827)
  t876 = (v10724 | extract<31:0>(v10747))
  t877 = -(v10878)
  t878 = (v10886 & 0xffffff)
  t879 = (extract<31:0>(v10909) & extract<31:0>(v10747))
  t880 = (v10911 | extract<31:0>(v10876))
  t881 = (v10919 + v10853)
  t882 = (v10827 - v10709)
  t883 = extract<63:56>(v10946)
  t884 = extract<55:48>(v10946)
  t885 = extract<47:40>(v10946)
  t886 = extract<39:32>(v10946)
  t887 = extract<31:24>(v10946)
  t888 = extract<23:16>(v10946)
  t889 = extract<15:8>(v10946)
  t890 = extract<63:56>(v10959)
  t891 = extract<55:48>(v10959)
  t892 = extract<47:40>(v10959)
  t893 = extract<39:32>(v10959)
  t894 = extract<31:24>(v10959)
  t895 = extract<23:16>(v10959)
  t896 = extract<15:8>(v10959)
  t897 = extract<63:56>(v10985)
  t898 = extract<55:48>(v10985)
  t899 = extract<47:40>(v10985)
  t900 = extract<39:32>(v10985)
  t901 = extract<31:24>(v10985)
  t902 = extract<23:16>(v10985)
  t903 = extract<15:8>(v10985)
  t904 = extract<63:56>(v10998)
  t905 = extract<55:48>(v10998)
  t906 = extract<47:40>(v10998)
  t907 = extract<39:32>(v10998)
  t908 = extract<31:24>(v10998)
  t909 = extract<23:16>(v10998)
  t910 = extract<15:8>(v10998)
  t911 = extract<63:56>(v11011)
  t912 = extract<55:48>(v11011)
  t913 = extract<47:40>(v11011)
  t914 = extract<39:32>(v11011)
  t915 = extract<31:24>(v11011)
  t916 = extract<23:16>(v11011)
  t917 = extract<15:8>(v11011)
  t918 = extract<63:56>(v11024)
  t919 = extract<55:48>(v11024)
  t920 = extract<47:40>(v11024)
  t921 = extract<39:32>(v11024)
  t922 = extract<31:24>(v11024)
  t923 = extract<23:16>(v11024)
  t924 = extract<15:8>(v11024)
  t925 = extract<63:56>(v11037)
  t926 = extract<55:48>(v11037)
  t927 = extract<47:40>(v11037)
  t928 = extract<39:32>(v11037)
  t929 = extract<31:24>(v11037)
  t930 = extract<23:16>(v11037)
  t931 = extract<15:8>(v11037)
  t932 = extract<63:56>(v10256)
  t933 = extract<55:48>(v10256)
  t934 = extract<47:40>(v10256)
  t935 = extract<39:32>(v10256)
  t936 = extract<31:24>(v10256)
  t937 = extract<23:16>(v10256)
  t938 = extract<15:8>(v10256)
  t939 = extract<63:56>(v10303)
  t940 = extract<55:48>(v10303)
  t941 = extract<47:40>(v10303)
  t942 = extract<39:32>(v10303)
  t943 = extract<31:24>(v10303)
  t944 = extract<23:16>(v10303)
  t945 = extract<15:8>(v10303)
  t946 = extract<63:56>(v11085)
  t947 = extract<55:48>(v11085)
  t948 = extract<47:40>(v11085)
  t949 = extract<39:32>(v11085)
  t950 = extract<31:24>(v11085)
  t951 = extract<23:16>(v11085)
  t952 = extract<15:8>(v11085)
  t953 = extract<63:56>(v11098)
  t954 = extract<55:48>(v11098)
  t955 = extract<47:40>(v11098)
  t956 = extract<39:32>(v11098)
  t957 = extract<31:24>(v11098)
  t958 = extract<23:16>(v11098)
  t959 = extract<15:8>(v11098)
  t960 = (extract<31:0>(v11135) - v10927)
  t961 = (v11143 + 0xffffe516)
  t962 = extract<63:56>(v11371)
  t963 = extract<55:48>(v11371)
  t964 = extract<47:40>(v11371)
  t965 = extract<39:32>(v11371)
  t966 = extract<31:24>(v11371)
  t967 = extract<23:16>(v11371)
  t968 = extract<15:8>(v11371)
  t969 = extract<63:56>(v11545)
  t970 = extract<55:48>(v11545)
  t971 = extract<47:40>(v11545)
  t972 = extract<39:32>(v11545)
  t973 = extract<31:24>(v11545)
  t974 = extract<23:16>(v11545)
  t975 = extract<15:8>(v11545)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141f62fa4: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140f53e08: mov rbp, rsp
    rbp = v2770;

    // 0x140f53e12: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x140f53e1d: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x140f53e26: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x140f53e3b: mov rdx, qword ptr [r12 + 0x198]
    rdx = v2731;

    // 0x140f53e6a: mov r14, rsi
    r14 = v2877;

    // 0x140f53e6d: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x140f53ea3: mov r15, qword ptr [r12 + 0x50]
    r15 = v2054;

    // 0x140f53eb3: mov r11, qword ptr [r12 + 0x88]
    r11 = v2058;

    // 0x140f53ec2: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x140f53ed1: mov rax, qword ptr [r12 + 0xe8]
    rax = v2051;

    // 0x140f53ee0: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x140f53eef: mov rdi, qword ptr [r12 + 0xf8]
    rdi = v2053;

    // 0x140f53efb: mov r10, qword ptr [r12 + 0x100]
    r10 = v2055;

    // 0x140f53f0a: mov r9, qword ptr [r12 + 0x120]
    r9 = v2057;

    // 0x140f53f19: mov r13, qword ptr [r12 + 0x150]
    r13 = v2403;

    // 0x140f53f28: mov r8, qword ptr [r12 + 0x158]
    r8 = v2059;

    // 0x140f53f55: mov rax, qword ptr [r12 + 0x170]
    rax = v2049;

    // 0x140f53fd0: mov rax, qword ptr [rbp - 0x60]
    rax = v2831;

    // 0x140f540b3: mov r15, qword ptr [rbp - 0xf0]
    r15 = v2961;

    // 0x140f540ba: mov rax, r15
    rax = v3477;

    // 0x140f540e5: mov r13, qword ptr [rbp - 0x90]
    r13 = v2881;

    // 0x140f5414f: mov rdi, r9
    rdi = v3628;

    // 0x140f5416f: mov rax, rbx
    rax = v2894;

    // 0x140f54189: mov rcx, rax
    rcx = v3673;

    // 0x140f5418f: mov r8, rcx
    r8 = v3704;

    // 0x140f541bd: sub r8, r10
    r8 = v3754;

    // 0x140f541d0: mov rdi, r13
    rdi = v3531;

    // 0x140f541d3: add rsi, r10
    rsi = v3780;

    // 0x140f541de: add rsi, r11
    rsi = v3790;

    // 0x140f541fb: mov rbx, r13
    rbx = v3531;

    // 0x140f5421c: mov r11, r8
    r11 = v3863;

    // 0x140f54244: add r10, r8
    r10 = v3924;

    // 0x140f54262: mov r8, rcx
    r8 = v3704;

    // 0x140f5427c: add rsi, r10
    rsi = v3997;

    // 0x140f542e0: mov r8, rcx
    r8 = v3704;

    // 0x140f542fa: add rsi, r10
    rsi = v4140;

    // 0x140f54326: mov r8, rcx
    r8 = v3704;

    // 0x140f54340: add rsi, r10
    rsi = v4215;

    // 0x140f54383: add rsi, r8
    rsi = v4288;

    // 0x140f543b6: mov r8, r11
    r8 = v4339;

    // 0x140f543bc: mov r14, r8
    r14 = v4343;

    // 0x140f543d3: mov rax, qword ptr [rbp - 0x80]
    rax = v3091;

    // 0x140f543d7: mov r12, rax
    r12 = v4374;

    // 0x140f543da: xor r12, r15
    r12 = t1;

    // 0x140f543dd: imul r12, r15
    r12 = t2;

    // 0x140f543e1: mov rcx, r12
    rcx = v4385;

    // 0x140f543e4: shr rcx, 0x3c
    rcx = t3;

    // 0x140f543e8: mov rsi, r12
    rsi = v4385;

    // 0x140f543eb: shr rsi, 0x20
    rsi = t4;

    // 0x140f543ef: shr rsi, cl
    rsi = t5;

    // 0x140f543ff: xor rsi, r12
    rsi = t6;

    // 0x140f54402: imul rsi, r15
    rsi = t7;

    // 0x140f54410: mov r15, rax
    r15 = v4374;

    // 0x140f54413: xor r15, r14
    r15 = t8;

    // 0x140f54416: imul r15, r14
    r15 = t9;

    // 0x140f5441a: mov rcx, r15
    rcx = v4446;

    // 0x140f5441d: shr rcx, 0x3c
    rcx = t10;

    // 0x140f54421: mov r12, r15
    r12 = v4446;

    // 0x140f54424: shr r12, 0x20
    r12 = t11;

    // 0x140f54428: shr r12, cl
    r12 = t12;

    // 0x140f5442b: xor r12, r15
    r12 = t13;

    // 0x140f5442e: imul r12, r14
    r12 = t14;

    // 0x140f54432: xor r12, rsi
    r12 = t15;

    // 0x140f5443f: xor r14, r12
    r14 = t16;

    // 0x140f5444c: mov r12, rax
    r12 = v4374;

    // 0x140f5444f: xor r12, r15
    r12 = t17;

    // 0x140f54452: imul r12, r15
    r12 = t18;

    // 0x140f54456: mov rcx, r12
    rcx = v4513;

    // 0x140f54459: shr rcx, 0x3c
    rcx = t19;

    // 0x140f5445d: mov r13, r12
    r13 = v4513;

    // 0x140f54460: shr r13, 0x20
    r13 = t20;

    // 0x140f54464: shr r13, cl
    r13 = t21;

    // 0x140f54467: xor r13, r12
    r13 = t22;

    // 0x140f5446a: imul r13, r15
    r13 = t23;

    // 0x140f5446e: xor r13, rsi
    r13 = t24;

    // 0x140f5447f: xor rcx, r13
    rcx = t25;

    // 0x140f54485: or rcx, r14
    rcx = t26;

    // 0x140f54488: sete r15b
    r15 = t27;

    // 0x140f5448c: mov r13d, r15d
    r13 = t28;

    // 0x140f544a0: mov r15, rax
    r15 = v4374;

    // 0x140f544a3: xor r15, r14
    r15 = t29;

    // 0x140f544a6: imul r15, r14
    r15 = t30;

    // 0x140f544aa: mov rcx, r15
    rcx = v4617;

    // 0x140f544ad: shr rcx, 0x3c
    rcx = t31;

    // 0x140f544b1: mov r12, r15
    r12 = v4617;

    // 0x140f544b4: shr r12, 0x20
    r12 = t32;

    // 0x140f544b8: shr r12, cl
    r12 = t33;

    // 0x140f544bb: xor r12, r15
    r12 = t34;

    // 0x140f544be: imul r12, r14
    r12 = t35;

    // 0x140f544c2: xor r12, rsi
    r12 = t36;

    // 0x140f544d5: sete r14b
    r14 = t37;

    // 0x140f544f1: mov eax, r13d
    rax = t28;

    // 0x140f544f4: and eax, r14d
    rax = t38;

    // 0x140f544f7: imul r10, rax
    r10 = t39;

    // 0x140f544fb: mov rsi, rax
    rsi = v4711;

    // 0x140f544fe: add rcx, r10
    rcx = t40;

    // 0x140f54501: mov r14, qword ptr [rbp - 0x50]
    r14 = v2879;

    // 0x140f54510: mov rcx, qword ptr [rcx + r10]
    rcx = v3590;

    // 0x140f5451b: mov rax, qword ptr [rbp - 0x18]
    rax = v3000;

    // 0x140f5451f: sub r10, rax
    r10 = t41;

    // 0x140f54526: mov r12, r10
    r12 = v4763;

    // 0x140f54546: mov r10, qword ptr [rbp - 0xf0]
    r10 = v2961;

    // 0x140f5454d: mov r8, r10
    r8 = v4796;

    // 0x140f54550: sub r8, rax
    r8 = t42;

    // 0x140f54553: add r8, rcx
    r8 = t43;

    // 0x140f54556: sub r8, r12
    r8 = v4808;

    // 0x140f54563: add rcx, r8
    rcx = t44;

    // 0x140f54566: imul r9, rsi
    r9 = t45;

    // 0x140f5456a: mov r15, rsi
    r15 = v4722;

    // 0x140f54571: add rcx, r9
    rcx = t46;

    // 0x140f54574: add r12, rax
    r12 = v4753;

    // 0x140f54590: mov r8, rdx
    r8 = v2844;

    // 0x140f545a3: mov rsi, r8
    rsi = v4886;

    // 0x140f545b6: mov r12, qword ptr [rbp - 0x30]
    r12 = v3660;

    // 0x140f545ba: imul r8, r12
    r8 = v4916;

    // 0x140f545de: mov rbx, qword ptr [rbp - 0x110]
    rbx = v3628;

    // 0x140f545e9: add rdx, r8
    rdx = v4930;

    // 0x140f545f6: imul r11, r15
    r11 = t47;

    // 0x140f545fa: sub r11, rdx
    r11 = t48;

    // 0x140f54607: add rcx, r11
    rcx = t49;

    // 0x140f54611: add rdx, rcx
    rdx = v5021;

    // 0x140f5463c: imul rcx, r12
    rcx = v5069;

    // 0x140f54640: mov rdi, r12
    rdi = v4924;

    // 0x140f54670: mov r12, rsi
    r12 = v4904;

    // 0x140f5467a: mov r15, rbx
    r15 = v4965;

    // 0x140f5467d: sub r9, r10
    r9 = v5129;

    // 0x140f54690: add rcx, r10
    rcx = v5161;

    // 0x140f546a0: mov r11, rdx
    r11 = v5179;

    // 0x140f546ad: mov rbx, qword ptr [rbp - 0x88]
    rbx = v2931;

    // 0x140f546b4: mov r9, rbx
    r9 = v5191;

    // 0x140f546b7: xor r9, rdx
    r9 = t50;

    // 0x140f546ba: imul r9, rdx
    r9 = t51;

    // 0x140f546be: mov rcx, r9
    rcx = v5202;

    // 0x140f546c1: shr rcx, 0x3c
    rcx = t52;

    // 0x140f546c5: mov r10, r9
    r10 = v5202;

    // 0x140f546c8: shr r10, 0x20
    r10 = t53;

    // 0x140f546cc: shr r10, cl
    r10 = t54;

    // 0x140f546d3: add r11, r8
    r11 = v5231;

    // 0x140f546dd: xor r10, r9
    r10 = t55;

    // 0x140f546e0: imul r10, rdx
    r10 = t56;

    // 0x140f546e4: mov r14, r10
    r14 = v5261;

    // 0x140f546f1: mov r9, rbx
    r9 = v5191;

    // 0x140f546f4: mov rax, rbx
    rax = v5191;

    // 0x140f546f7: xor r9, r8
    r9 = t57;

    // 0x140f546fa: imul r9, r8
    r9 = t58;

    // 0x140f546fe: mov rcx, r9
    rcx = v5280;

    // 0x140f54701: shr rcx, 0x3c
    rcx = t59;

    // 0x140f54705: mov rdx, r9
    rdx = v5280;

    // 0x140f54708: shr rdx, 0x20
    rdx = t60;

    // 0x140f5470c: shr rdx, cl
    rdx = t61;

    // 0x140f54719: mov r11, rbx
    r11 = v5191;

    // 0x140f5471c: xor r11, r10
    r11 = t62;

    // 0x140f5471f: imul r11, r10
    r11 = t63;

    // 0x140f54723: mov rcx, r11
    rcx = v5320;

    // 0x140f54726: shr rcx, 0x3c
    rcx = t64;

    // 0x140f5472a: mov rbx, r11
    rbx = v5320;

    // 0x140f5472d: shr rbx, 0x20
    rbx = t65;

    // 0x140f54731: shr rbx, cl
    rbx = t66;

    // 0x140f54734: xor rdx, r9
    rdx = t67;

    // 0x140f54737: imul rdx, r8
    rdx = t68;

    // 0x140f5473b: xor rbx, r11
    rbx = t69;

    // 0x140f5473e: imul rbx, r10
    rbx = t70;

    // 0x140f54742: xor r14, rdx
    r14 = t71;

    // 0x140f54756: add r9, r14
    r9 = t72;

    // 0x140f54759: xor rbx, rdx
    rbx = t73;

    // 0x140f54768: xor r8, rbx
    r8 = t74;

    // 0x140f5476b: setne cl
    rcx = t75;

    // 0x140f5477c: mov r11, rax
    r11 = v5271;

    // 0x140f5477f: xor r11, r10
    r11 = t76;

    // 0x140f54782: imul r11, r10
    r11 = t77;

    // 0x140f54786: mov rcx, r11
    rcx = v5446;

    // 0x140f54789: shr rcx, 0x3c
    rcx = t78;

    // 0x140f5478d: mov rbx, r11
    rbx = v5446;

    // 0x140f54790: shr rbx, 0x20
    rbx = t79;

    // 0x140f54794: shr rbx, cl
    rbx = t80;

    // 0x140f54797: xor rbx, r11
    rbx = t81;

    // 0x140f5479a: imul rbx, r10
    rbx = t82;

    // 0x140f5479e: xor rbx, rdx
    rbx = t83;

    // 0x140f547ad: xor rcx, rbx
    rcx = t84;

    // 0x140f547b0: setne sil
    rsi = t85;

    // 0x140f547bd: or rcx, r8
    rcx = t86;

    // 0x140f547c0: sete bl
    rbx = t87;

    // 0x140f547cd: mov r10, rax
    r10 = v5271;

    // 0x140f547d0: xor r10, r8
    r10 = t88;

    // 0x140f547d3: imul r10, r8
    r10 = t89;

    // 0x140f547d7: mov rcx, r10
    rcx = v5549;

    // 0x140f547da: shr rcx, 0x3c
    rcx = t90;

    // 0x140f547de: mov r11, r10
    r11 = v5549;

    // 0x140f547e1: shr r11, 0x20
    r11 = t91;

    // 0x140f547e5: shr r11, cl
    r11 = t92;

    // 0x140f547e8: xor r11, r10
    r11 = t93;

    // 0x140f547eb: imul r11, r8
    r11 = t94;

    // 0x140f547ef: xor r11, rdx
    r11 = t95;

    // 0x140f54801: setne al
    rax = t96;

    // 0x140f54810: sete cl
    rcx = t97;

    // 0x140f54813: and ecx, ebx
    rcx = t98;

    // 0x140f54815: mov rax, rcx
    rax = v5631;

    // 0x140f54826: mov r14, qword ptr [rbp - 0x60]
    r14 = v2831;

    // 0x140f5482a: mov rdx, r14
    rdx = v5653;

    // 0x140f54834: mov rcx, rdx
    rcx = v5664;

    // 0x140f5483b: mov r8, rdx
    r8 = v5664;

    // 0x140f54852: mov rbx, r14
    rbx = v5653;

    // 0x140f5485c: mov rcx, rbx
    rcx = v5711;

    // 0x140f54863: mov rdx, rbx
    rdx = v5711;

    // 0x140f54885: mov r11, r14
    r11 = v5653;

    // 0x140f5488f: mov rcx, r11
    rcx = v5773;

    // 0x140f54896: mov rbx, r11
    rbx = v5773;

    // 0x140f548ad: mov r13, rcx
    r13 = v5804;

    // 0x140f548ce: mov rsi, rcx
    rsi = v5844;

    // 0x140f548e2: mov r10, r14
    r10 = v5653;

    // 0x140f548ec: mov rcx, r10
    rcx = v5875;

    // 0x140f548f3: mov r11, r10
    r11 = v5875;

    // 0x140f54914: mov r8, rcx
    r8 = v5924;

    // 0x140f5491b: imul r9, rax
    r9 = t99;

    // 0x140f54926: mov rax, rdi
    rax = v5081;

    // 0x140f5493c: sub r10, r9
    r10 = t100;

    // 0x140f5493f: imul r10, rcx
    r10 = v5983;

    // 0x140f54943: mov rcx, rsi
    rcx = v5851;

    // 0x140f54956: mov rsi, rcx
    rsi = v6015;

    // 0x140f54967: mov r11, r14
    r11 = v5653;

    // 0x140f54971: mov rcx, r11
    rcx = v6046;

    // 0x140f54978: mov rbx, r11
    rbx = v6046;

    // 0x140f54993: add r10, r9
    r10 = t101;

    // 0x140f54996: mov rcx, rbx
    rcx = v6086;

    // 0x140f54999: sub rcx, r10
    rcx = t102;

    // 0x140f549a6: add rdi, rcx
    rdi = t103;

    // 0x140f549b3: mov rbx, qword ptr [rbp - 0x108]
    rbx = v2987;

    // 0x140f549ba: mov r9, rbx
    r9 = v6134;

    // 0x140f549bd: xor r9, rdx
    r9 = v6132;

    // 0x140f549c4: mov rcx, r9
    rcx = v6145;

    // 0x140f549cb: mov r11, r9
    r11 = v6145;

    // 0x140f549d9: add rdi, r10
    rdi = v6104;

    // 0x140f549ed: mov r10, rbx
    r10 = v6134;

    // 0x140f549f0: xor r10, r9
    r10 = v6197;

    // 0x140f549f7: mov rcx, r10
    rcx = v6208;

    // 0x140f549fe: mov rdx, r10
    rdx = v6208;

    // 0x140f54a12: mov r12, r15
    r12 = v5141;

    // 0x140f54a22: sub r9, rdi
    r9 = t104;

    // 0x140f54a55: mov r11, rbx
    r11 = v6134;

    // 0x140f54a58: mov rax, rbx
    rax = v6134;

    // 0x140f54a5b: xor r11, r10
    r11 = v6309;

    // 0x140f54a62: mov rcx, r11
    rcx = v6322;

    // 0x140f54a69: mov rbx, r11
    rbx = v6322;

    // 0x140f54a70: shr rbx, cl
    rbx = v6337;

    // 0x140f54a9c: mov r11, rax
    r11 = v6313;

    // 0x140f54a9f: mov rsi, rax
    rsi = v6313;

    // 0x140f54aa2: xor r11, r10
    r11 = v6385;

    // 0x140f54aa9: mov rcx, r11
    rcx = v6398;

    // 0x140f54ab0: mov rbx, r11
    rbx = v6398;

    // 0x140f54ae1: mov r11, rsi
    r11 = v6389;

    // 0x140f54ae4: xor r11, r10
    r11 = v6461;

    // 0x140f54aeb: mov rcx, r11
    rcx = v6472;

    // 0x140f54af2: mov rsi, r11
    rsi = v6472;

    // 0x140f54b0d: mov r10, rsi
    r10 = v6512;

    // 0x140f54b10: sub r10, rdi
    r10 = t105;

    // 0x140f54b13: sub r10, r9
    r10 = v6532;

    // 0x140f54b20: mov r15, qword ptr [rbp - 0x80]
    r15 = v3091;

    // 0x140f54b24: mov rbx, r15
    rbx = v6550;

    // 0x140f54b27: xor rbx, r11
    rbx = t106;

    // 0x140f54b2a: imul rbx, r11
    rbx = t107;

    // 0x140f54b2e: mov rcx, rbx
    rcx = v6561;

    // 0x140f54b31: shr rcx, 0x3c
    rcx = t108;

    // 0x140f54b35: mov r14, rbx
    r14 = v6561;

    // 0x140f54b38: shr r14, 0x20
    r14 = t109;

    // 0x140f54b3c: shr r14, cl
    r14 = t110;

    // 0x140f54b49: add rdx, r10
    rdx = t111;

    // 0x140f54b4c: xor r14, rbx
    r14 = t112;

    // 0x140f54b4f: imul r14, r11
    r14 = t113;

    // 0x140f54b5d: mov r11, r15
    r11 = v6550;

    // 0x140f54b60: xor r11, r10
    r11 = t114;

    // 0x140f54b63: imul r11, r10
    r11 = t115;

    // 0x140f54b67: mov rcx, r11
    rcx = v6622;

    // 0x140f54b6a: shr rcx, 0x3c
    rcx = t116;

    // 0x140f54b6e: mov rbx, r11
    rbx = v6622;

    // 0x140f54b71: shr rbx, 0x20
    rbx = t117;

    // 0x140f54b75: shr rbx, cl
    rbx = t118;

    // 0x140f54b78: xor rbx, r11
    rbx = t119;

    // 0x140f54b7b: imul rbx, r10
    rbx = t120;

    // 0x140f54b97: mov rax, qword ptr [rbp - 0x38]
    rax = v5127;

    // 0x140f54b9d: mov rsi, qword ptr [rbp - 0x50]
    rsi = v2879;

    // 0x140f54ba8: add r11, rdi
    r11 = v6178;

    // 0x140f54bb5: sub r10, r11
    r10 = t121;

    // 0x140f54bc3: xor r14, rbx
    r14 = t122;

    // 0x140f54bd3: sete al
    rax = t123;

    // 0x140f54be3: mov r13, r15
    r13 = v6550;

    // 0x140f54be6: xor r15, r14
    r15 = t124;

    // 0x140f54be9: imul r15, r14
    r15 = t125;

    // 0x140f54bed: mov rcx, r15
    rcx = v6784;

    // 0x140f54bf0: shr rcx, 0x3c
    rcx = t126;

    // 0x140f54bf4: mov r12, r15
    r12 = v6784;

    // 0x140f54bf7: shr r12, 0x20
    r12 = t127;

    // 0x140f54bfb: shr r12, cl
    r12 = t128;

    // 0x140f54bfe: xor r12, r15
    r12 = t129;

    // 0x140f54c01: imul r12, r14
    r12 = t130;

    // 0x140f54c05: xor r12, rbx
    r12 = t131;

    // 0x140f54c15: sete r8b
    r8 = t132;

    // 0x140f54c27: mov r15, r13
    r15 = v6775;

    // 0x140f54c2a: xor r15, r14
    r15 = t133;

    // 0x140f54c2d: imul r15, r14
    r15 = t134;

    // 0x140f54c31: mov rcx, r15
    rcx = v6858;

    // 0x140f54c34: shr rcx, 0x3c
    rcx = t135;

    // 0x140f54c38: mov r12, r15
    r12 = v6858;

    // 0x140f54c3b: shr r12, 0x20
    r12 = t136;

    // 0x140f54c3f: shr r12, cl
    r12 = t137;

    // 0x140f54c42: xor r12, r15
    r12 = t138;

    // 0x140f54c45: imul r12, r14
    r12 = t139;

    // 0x140f54c49: xor r12, rbx
    r12 = t140;

    // 0x140f54c4c: mov ebx, r8d
    rbx = t141;

    // 0x140f54c4f: and bl, al
    rbx = t142;

    // 0x140f54c5e: sete al
    rax = t143;

    // 0x140f54c64: and bl, al
    rbx = t144;

    // 0x140f54c70: mov r15, r13
    r15 = v6775;

    // 0x140f54c73: xor r15, r14
    r15 = t145;

    // 0x140f54c76: imul r15, r14
    r15 = t146;

    // 0x140f54c7a: mov rcx, r15
    rcx = v6949;

    // 0x140f54c7d: shr rcx, 0x3c
    rcx = t147;

    // 0x140f54c81: mov r8, r15
    r8 = v6949;

    // 0x140f54c84: shr r8, 0x20
    r8 = t148;

    // 0x140f54c88: shr r8, cl
    r8 = t149;

    // 0x140f54c8b: movzx ebx, bl
    rbx = t150;

    // 0x140f54c8e: or ebx, dword ptr [rbp - 0x68]
    rbx = t151;

    // 0x140f54c91: xor r8, r15
    r8 = t152;

    // 0x140f54c94: imul r8, r14
    r8 = t153;

    // 0x140f54c98: xor r8, qword ptr [rbp - 0x20]
    r8 = t154;

    // 0x140f54ca3: mov rax, r8
    rax = v7001;

    // 0x140f54ca6: sub rax, rdi
    rax = t155;

    // 0x140f54ca9: sub rax, r9
    rax = v7021;

    // 0x140f54cac: sub rax, rdx
    rax = v7029;

    // 0x140f54caf: sub rax, r10
    rax = v7037;

    // 0x140f54cbc: add rcx, rax
    rcx = t156;

    // 0x140f54cbf: add r11, qword ptr [rbp - 0x120]
    r11 = t157;

    // 0x140f54cc6: add r11, r10
    r11 = v7063;

    // 0x140f54cd3: add rax, r11
    rax = t158;

    // 0x140f54ce0: add rax, rcx
    rax = v7081;

    // 0x140f54cf4: mov r12, qword ptr [rbp - 0x70]
    r12 = v2805;

    // 0x140f54cf8: imul r13, r12
    r13 = t159;

    // 0x140f54cfc: mov r8, qword ptr [rbp - 0x18]
    r8 = v3000;

    // 0x140f54d00: sub r13, r8
    r13 = t160;

    // 0x140f54d03: mov rax, qword ptr [rbp - 0x28]
    rax = v5631;

    // 0x140f54d07: imul rax, r13
    rax = t161;

    // 0x140f54d0b: add r8, rax
    r8 = t162;

    // 0x140f54d0e: mov rcx, qword ptr [rbp - 0x30]
    rcx = v6015;

    // 0x140f54d12: or rcx, qword ptr [rbp - 0xe8]
    rcx = v5963;

    // 0x140f54d1d: mov rdx, qword ptr [rbp - 0x60]
    rdx = v2831;

    // 0x140f54d21: sub rdx, r8
    rdx = t163;

    // 0x140f54d24: imul rdx, rcx
    rdx = v7184;

    // 0x140f54d2d: mov r10, qword ptr [rbp - 0x98]
    r10 = v2948;

    // 0x140f54d34: mov r11d, r10d
    r11 = t164;

    // 0x140f54d37: and r11d, ebx
    r11 = t165;

    // 0x140f54d3a: mov ecx, r10d
    rcx = t166;

    // 0x140f54d3d: and ecx, 0x39cf6e0
    rcx = t167;

    // 0x140f54d43: add ecx, ecx
    rcx = t168;

    // 0x140f54d45: lea r14d, [r10 + 0x79cf6e0]
    r14 = t169;

    // 0x140f54d4c: and r14d, ebx
    r14 = t170;

    // 0x140f54d4f: neg ecx
    rcx = t171;

    // 0x140f54d51: add ecx, r10d
    rcx = t172;

    // 0x140f54d54: add ecx, 0x79cf6e0
    rcx = t173;

    // 0x140f54d5a: and ecx, ebx
    rcx = t174;

    // 0x140f54d5c: mov rsi, r10
    rsi = v7198;

    // 0x140f54d5f: shr rsi, 0x1b
    rsi = t175;

    // 0x140f54d63: mov edi, esi
    rdi = t176;

    // 0x140f54d65: and edi, ebx
    rdi = t177;

    // 0x140f54d67: mov r9, r10
    r9 = v7198;

    // 0x140f54d6a: mov r15, r10
    r15 = v7198;

    // 0x140f54d6d: shr r9, 0x1a
    r9 = t178;

    // 0x140f54d71: and r9d, 0x6841e93
    r9 = t179;

    // 0x140f54d7e: seta r10b
    r10 = t180;

    // 0x140f54d85: adc esi, 0x3420f49
    rsi = t181;

    // 0x140f54d8b: mov r11d, esi
    r11 = t181;

    // 0x140f54d8e: sub r11d, r9d
    r11 = t182;

    // 0x140f54d91: sub r11d, r10d
    r11 = t183;

    // 0x140f54d94: mov r14d, r11d
    r14 = t183;

    // 0x140f54d97: shl r11, 0x1b
    r11 = t184;

    // 0x140f54d9b: or rcx, r11
    rcx = t185;

    // 0x140f54d9e: and r14d, ebx
    r14 = t186;

    // 0x140f54da1: and esi, ebx
    rsi = t187;

    // 0x140f54da3: mov rbx, r15
    rbx = v7299;

    // 0x140f54da6: mov r11, r15
    r11 = v7299;

    // 0x140f54da9: shr r11, 0x36
    r11 = t188;

    // 0x140f54dad: shr rbx, 0x35
    rbx = t189;

    // 0x140f54db1: and ebx, 0x3ea
    rbx = t190;

    // 0x140f54db7: add r9d, r10d
    r9 = t191;

    // 0x140f54dba: neg r9d
    r9 = t192;

    // 0x140f54dc7: sete r15b
    r15 = t193;

    // 0x140f54dcb: and r15d, r10d
    r15 = t194;

    // 0x140f54dd4: seta r9b
    r9 = t195;

    // 0x140f54dd8: or r9d, r15d
    r9 = t196;

    // 0x140f54ddb: or r9d, ebx
    r9 = t197;

    // 0x140f54de0: adc r11w, 0
    r11 = t198;

    // 0x140f54de5: sub r11d, r9d
    r11 = t199;

    // 0x140f54df2: and rsi, rcx
    rsi = t200;

    // 0x140f54df5: add r11d, 0x3f5
    r11 = t201;

    // 0x140f54dfc: shl r11, 0x36
    r11 = t202;

    // 0x140f54e00: sub rsi, r8
    rsi = t203;

    // 0x140f54e03: add rsi, r11
    rsi = t204;

    // 0x140f54e06: lea rdi, [r8 + rdx]
    rdi = t205;

    // 0x140f54e0a: sub rsi, rdx
    rsi = t206;

    // 0x140f54e0d: mov r11, qword ptr [rbp - 0xd8]
    r11 = v6269;

    // 0x140f54e18: add rdi, rsi
    rdi = v7569;

    // 0x140f54e1b: mov r14, qword ptr [rbp - 0x38]
    r14 = v5127;

    // 0x140f54e28: mov r9, qword ptr [rbp - 0x118]
    r9 = v4740;

    // 0x140f54e32: mov rcx, r12
    rcx = v7132;

    // 0x140f54e35: sub rcx, rdi
    rcx = t207;

    // 0x140f54e38: mov r8, qword ptr [rbp - 0xe0]
    r8 = v6678;

    // 0x140f54e43: lea r10, [rdi + rcx]
    r10 = v7585;

    // 0x140f54e47: neg rdi
    rdi = t208;

    // 0x140f54e4a: sub rdi, rcx
    rdi = v7639;

    // 0x140f54e4d: add rdi, r9
    rdi = t209;

    // 0x140f54e50: add rdx, rax
    rdx = t210;

    // 0x140f54e53: sub r13, rdx
    r13 = t211;

    // 0x140f54e56: sub r13, rsi
    r13 = v7671;

    // 0x140f54e59: sub r13, rcx
    r13 = v7679;

    // 0x140f54e61: add r10, rdi
    r10 = v7637;

    // 0x140f54e64: sub r13, rdi
    r13 = v7687;

    // 0x140f54e6c: add r13, r10
    r13 = v7699;

    // 0x140f54e76: mov rsi, qword ptr [rbp - 0x40]
    rsi = v5924;

    // 0x140f54e8b: mov rcx, r14
    rcx = v7593;

    // 0x140f54e91: mov rax, qword ptr [rbp - 0x58]
    rax = v3842;

    // 0x140f54ea6: mov r15, qword ptr [rbp - 0xc8]
    r15 = v2818;

    // 0x140f54ead: lea r9, [r15 + rdx]
    r9 = t212;

    // 0x140f54eb1: add r9, rax
    r9 = t213;

    // 0x140f54eb4: or r8, r11
    r8 = v7579;

    // 0x140f54edf: or rax, r8
    rax = v7793;

    // 0x140f54ef7: mov ecx, r15d
    rcx = t214;

    // 0x140f54efa: and ecx, r12d
    rcx = t215;

    // 0x140f54f02: mov eax, r15d
    rax = t216;

    // 0x140f54f05: and eax, esi
    rax = t217;

    // 0x140f54f07: add eax, eax
    rax = t218;

    // 0x140f54f09: add esi, r15d
    rsi = t219;

    // 0x140f54f0c: and esi, r12d
    rsi = t220;

    // 0x140f54f0f: neg eax
    rax = t221;

    // 0x140f54f11: lea edi, [r15 + rax]
    rdi = t222;

    // 0x140f54f15: add edi, 0x212da
    rdi = t223;

    // 0x140f54f1b: and edi, r12d
    rdi = t224;

    // 0x140f54f1e: mov r10, r15
    r10 = v7781;

    // 0x140f54f21: shr r10, 0x15
    r10 = t225;

    // 0x140f54f25: mov r13d, r10d
    r13 = t226;

    // 0x140f54f28: and r13d, r12d
    r13 = t227;

    // 0x140f54f2b: mov rax, r15
    rax = v7781;

    // 0x140f54f2e: shr rax, 0x14
    rax = t228;

    // 0x140f54f32: and eax, 0x58fc0
    rax = t229;

    // 0x140f54f3c: seta r8b
    r8 = t230;

    // 0x140f54f42: adc r10d, 0x2c7e0
    r10 = t231;

    // 0x140f54f49: mov ecx, r10d
    rcx = t231;

    // 0x140f54f4c: sub ecx, eax
    rcx = t232;

    // 0x140f54f4e: sub ecx, r8d
    rcx = t233;

    // 0x140f54f51: mov edx, ecx
    rdx = t233;

    // 0x140f54f53: shl rcx, 0x15
    rcx = t234;

    // 0x140f54f57: or rdi, rcx
    rdi = t235;

    // 0x140f54f5a: and edx, r12d
    rdx = t236;

    // 0x140f54f5d: mov r11, r15
    r11 = v7781;

    // 0x140f54f60: shr r11, 0x2a
    r11 = t237;

    // 0x140f54f64: mov r14d, r11d
    r14 = t238;

    // 0x140f54f67: and r14d, r12d
    r14 = t239;

    // 0x140f54f6a: mov rsi, r15
    rsi = v7781;

    // 0x140f54f6d: shr rsi, 0x29
    rsi = t240;

    // 0x140f54f71: and esi, 0x1c987a
    rsi = t241;

    // 0x140f54f77: and r10d, r12d
    r10 = t242;

    // 0x140f54f80: seta r12b
    r12 = t243;

    // 0x140f54f86: or eax, r8d
    rax = t244;

    // 0x140f54f89: sete cl
    rcx = t245;

    // 0x140f54f8c: mov eax, ecx
    rax = t246;

    // 0x140f54f8e: and eax, r8d
    rax = t247;

    // 0x140f54f91: or eax, r12d
    rax = t248;

    // 0x140f54f97: adc r11d, 0x1e4c3d
    r11 = t249;

    // 0x140f54f9e: mov edx, r11d
    rdx = t249;

    // 0x140f54fa1: sub edx, esi
    rdx = t250;

    // 0x140f54fa3: sub edx, eax
    rdx = t251;

    // 0x140f54fa5: mov r10d, edx
    r10 = t251;

    // 0x140f54fa8: shl rdx, 0x2a
    rdx = t252;

    // 0x140f54fb6: and rdi, r13
    rdi = t253;

    // 0x140f54fb9: or rdi, rdx
    rdi = t254;

    // 0x140f54fbc: mov rdx, r15
    rdx = v7781;

    // 0x140f54fbf: shr rdx, 0x3f
    rdx = t255;

    // 0x140f54fc3: xor edx, dword ptr [rbp - 0x38]
    rdx = t256;

    // 0x140f54fc6: mov r13, r15
    r13 = v7781;

    // 0x140f54fc9: shr r13, 0x3e
    r13 = t257;

    // 0x140f54fcd: xor r13b, dl
    r13 = t258;

    // 0x140f54fd5: and r10d, edx
    r10 = t259;

    // 0x140f54fd8: and r11d, edx
    r11 = t260;

    // 0x140f54fde: seta dl
    rdx = t261;

    // 0x140f54fe1: xor dl, r13b
    rdx = t262;

    // 0x140f54fe4: and cl, r8b
    rcx = t263;

    // 0x140f54fe7: or r12b, cl
    r12 = t264;

    // 0x140f54fea: or eax, esi
    rax = t265;

    // 0x140f54fec: neg eax
    rax = t266;

    // 0x140f54ff3: sete al
    rax = t267;

    // 0x140f54ff6: and al, r12b
    rax = t268;

    // 0x140f54ffc: seta cl
    rcx = t269;

    // 0x140f54fff: or cl, al
    rcx = t270;

    // 0x140f55001: xor cl, dl
    rcx = t271;

    // 0x140f55003: movzx eax, cl
    rax = t272;

    // 0x140f55006: shl rax, 0x3f
    rax = t273;

    // 0x140f5500a: btr rdi, 0x3f
    rdi = t274;

    // 0x140f5500f: or rdi, rax
    rdi = t275;

    // 0x140f55019: mov rax, qword ptr [rbp - 0x58]
    rax = v7760;

    // 0x140f5501d: add rax, rdi
    rax = t276;

    // 0x140f55020: mov rdx, qword ptr [rbp - 0x128]
    rdx = v7887;

    // 0x140f55027: sub rax, rdx
    rax = v8431;

    // 0x140f55034: add rax, rcx
    rax = t277;

    // 0x140f55037: sub r9, rdx
    r9 = v7785;

    // 0x140f5503a: mov r14, qword ptr [rbp - 0x90]
    r14 = v2881;

    // 0x140f55044: add rbx, rdx
    rbx = v8469;

    // 0x140f55047: mov rdi, qword ptr [rbp - 0x78]
    rdi = v6733;

    // 0x140f5504f: sub r9, rax
    r9 = v8459;

    // 0x140f55052: add rbx, rax
    rbx = v8477;

    // 0x140f55062: mov r13, qword ptr [rbp - 0x20]
    r13 = v7089;

    // 0x140f5506a: add rcx, r9
    rcx = v8509;

    // 0x140f55080: or rdx, r13
    rdx = v8553;

    // 0x140f55083: mov rax, qword ptr [rbp - 0x88]
    rax = v2931;

    // 0x140f5508a: mov rcx, qword ptr [rbp - 0x70]
    rcx = v2805;

    // 0x140f5508e: sub rax, rcx
    rax = t278;

    // 0x140f55091: imul rax, rdx
    rax = v8571;

    // 0x140f55095: add rax, rcx
    rax = t279;

    // 0x140f5509f: mov rax, qword ptr [rbp - 0x98]
    rax = v2948;

    // 0x140f550a6: sub rax, r15
    rax = t280;

    // 0x140f550a9: imul rax, rdx
    rax = v8604;

    // 0x140f550ad: mov r10, rdx
    r10 = v8560;

    // 0x140f550b4: add rax, r15
    rax = t281;

    // 0x140f550bb: mov rax, qword ptr [rbp - 0xc0]
    rax = v5509;

    // 0x140f550c2: or rax, qword ptr [rbp - 0xb8]
    rax = t282;

    // 0x140f550c9: mov r8, qword ptr [rbp - 0x10]
    r8 = v5422;

    // 0x140f550cd: or r8, rax
    r8 = t283;

    // 0x140f550e2: mov rax, qword ptr [rbp - 0xe8]
    rax = v5963;

    // 0x140f550e9: or rax, qword ptr [rbp - 0xd8]
    rax = v8674;

    // 0x140f550f0: or rax, rdi
    rax = v8676;

    // 0x140f550f3: or rax, qword ptr [rbp - 0xe0]
    rax = v8683;

    // 0x140f55101: or r8, qword ptr [rbp - 0x30]
    r8 = v8659;

    // 0x140f55105: or r8, rax
    r8 = t284;

    // 0x140f55108: imul r8, r14
    r8 = t285;

    // 0x140f55119: imul rax, r8
    rax = t286;

    // 0x140f5511d: add rax, rdx
    rax = t287;

    // 0x140f55120: imul r8, rcx
    r8 = t288;

    // 0x140f55132: mov r9, qword ptr [rbp - 0x80]
    r9 = v3091;

    // 0x140f55136: mov rdi, r9
    rdi = v8764;

    // 0x140f55139: xor rdi, rdx
    rdi = t289;

    // 0x140f5513c: imul rdi, rdx
    rdi = t290;

    // 0x140f55140: mov rcx, rdi
    rcx = v8775;

    // 0x140f55143: shr rcx, 0x3c
    rcx = t291;

    // 0x140f55147: mov rsi, rdi
    rsi = v8775;

    // 0x140f5514a: shr rsi, 0x20
    rsi = t292;

    // 0x140f5514e: shr rsi, cl
    rsi = t293;

    // 0x140f55151: xor rsi, rdi
    rsi = t294;

    // 0x140f5515e: mov r8, r9
    r8 = v8764;

    // 0x140f55161: xor r8, rdi
    r8 = t295;

    // 0x140f55164: imul r8, rdi
    r8 = t296;

    // 0x140f55168: mov rcx, r8
    rcx = v8822;

    // 0x140f5516b: shr rcx, 0x3c
    rcx = t297;

    // 0x140f5516f: mov r11, r8
    r11 = v8822;

    // 0x140f55172: shr r11, 0x20
    r11 = t298;

    // 0x140f55176: shr r11, cl
    r11 = t299;

    // 0x140f55179: imul rsi, rdx
    rsi = t300;

    // 0x140f5517d: xor r11, r8
    r11 = t301;

    // 0x140f55180: imul r11, rdi
    r11 = t302;

    // 0x140f55184: xor r11, rsi
    r11 = t303;

    // 0x140f55198: xor rcx, r11
    rcx = t304;

    // 0x140f551a5: add rdx, rcx
    rdx = t305;

    // 0x140f551a8: mov rsi, qword ptr [rbp - 0x60]
    rsi = v2831;

    // 0x140f551ac: sub rsi, r9
    rsi = t306;

    // 0x140f551af: imul rsi, r10
    rsi = v8905;

    // 0x140f551b3: add rsi, r9
    rsi = t307;

    // 0x140f551bd: mov edi, edx
    rdi = t308;

    // 0x140f551c4: and edi, esi
    rdi = t309;

    // 0x140f551c6: lea ecx, [r14 + rdx]
    rcx = t310;

    // 0x140f551ca: and ecx, esi
    rcx = t311;

    // 0x140f551cc: mov r8, r14
    r8 = v8467;

    // 0x140f551d3: mov r9, rdx
    r9 = v8895;

    // 0x140f551d6: shr r9, 0x15
    r9 = t312;

    // 0x140f551da: mov ebx, r9d
    rbx = t313;

    // 0x140f551dd: and ebx, esi
    rbx = t314;

    // 0x140f551e9: seta sil
    rsi = t315;

    // 0x140f551ed: add r8d, esi
    r8 = t316;

    // 0x140f551f0: add r9d, r8d
    r9 = t317;

    // 0x140f551f3: mov r11d, r9d
    r11 = t317;

    // 0x140f551f6: shl r9, 0x15
    r9 = t318;

    // 0x140f551fa: or rcx, r9
    rcx = t319;

    // 0x140f551fd: and r11d, r15d
    r11 = t320;

    // 0x140f55200: mov r12, r14
    r12 = v8467;

    // 0x140f55207: mov r10, rdx
    r10 = v8895;

    // 0x140f5520a: shr r10, 0x2a
    r10 = t321;

    // 0x140f5520e: mov r9d, r10d
    r9 = t322;

    // 0x140f55211: and r9d, r15d
    r9 = t323;

    // 0x140f55219: seta dil
    rdi = t324;

    // 0x140f55226: sete bl
    rbx = t325;

    // 0x140f55229: mov r8d, ebx
    r8 = t326;

    // 0x140f5522c: and r8d, esi
    r8 = t327;

    // 0x140f5522f: or r8d, edi
    r8 = t328;

    // 0x140f55232: add r8d, r12d
    r8 = t329;

    // 0x140f55235: add r10d, r8d
    r10 = t330;

    // 0x140f55238: mov r11d, r10d
    r11 = t330;

    // 0x140f5523b: shl r10, 0x2a
    r10 = t331;

    // 0x140f55249: and rcx, r12
    rcx = t332;

    // 0x140f5524c: or rcx, r10
    rcx = t333;

    // 0x140f5524f: mov r10, r14
    r10 = v8467;

    // 0x140f55256: shr rdx, 0x3f
    rdx = t334;

    // 0x140f5525a: xor r10d, edx
    r10 = t335;

    // 0x140f5525d: and r11d, r15d
    r11 = t336;

    // 0x140f55263: seta dl
    rdx = t337;

    // 0x140f55266: and bl, sil
    rbx = t338;

    // 0x140f55269: or dil, bl
    rdi = t339;

    // 0x140f55273: sete bl
    rbx = t340;

    // 0x140f55276: and bl, dil
    rbx = t341;

    // 0x140f55279: or bl, dl
    rbx = t342;

    // 0x140f5527b: xor bl, r10b
    rbx = t343;

    // 0x140f5527e: movzx edx, bl
    rdx = t344;

    // 0x140f55281: shl rdx, 0x3f
    rdx = t345;

    // 0x140f55285: btr rcx, 0x3f
    rcx = t346;

    // 0x140f5528a: or rcx, rdx
    rcx = t347;

    // 0x140f5528d: mov rdx, r14
    rdx = v8467;

    // 0x140f55290: sub rdx, rcx
    rdx = t348;

    // 0x140f5529d: imul rdx, rcx
    rdx = t349;

    // 0x140f552a1: add rdx, qword ptr [rbp - 0x10]
    rdx = t350;

    // 0x140f552a9: add rdx, rax
    rdx = v8739;

    // 0x140f552ce: mov rdx, rcx
    rdx = v9339;

    // 0x140f552d5: mov r15, qword ptr [rbp - 0x28]
    r15 = v5631;

    // 0x140f552d9: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v2974;

    // 0x140f552e0: imul r15, rcx
    r15 = t351;

    // 0x140f552ee: imul r12, r15
    r12 = t352;

    // 0x140f552fc: imul r15, rax
    r15 = t353;

    // 0x140f55300: add r15, rcx
    r15 = t354;

    // 0x140f55303: mov rax, r12
    rax = v9370;

    // 0x140f55306: sub rax, rcx
    rax = t355;

    // 0x140f55309: add rax, rdx
    rax = v9390;

    // 0x140f5530c: imul rax, qword ptr [rbp - 0x18]
    rax = v9398;

    // 0x140f55311: add r15, rax
    r15 = t356;

    // 0x140f55314: sub r12, rax
    r12 = t357;

    // 0x140f55317: mov rax, r12
    rax = v9418;

    // 0x140f55326: add r15, rax
    r15 = v9410;

    // 0x140f55329: mov rdi, qword ptr [rbp - 0x118]
    rdi = v4740;

    // 0x140f55339: mov r9, rdi
    r9 = v9451;

    // 0x140f55418: btr rcx, 0x3f
    rcx = v9728;

    // 0x140f5541d: mov rsi, r12
    rsi = v9418;

    // 0x140f55420: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v2974;

    // 0x140f55427: sub rsi, rdi
    rsi = t358;

    // 0x140f5542a: mov r8, qword ptr [rbp - 0xb8]
    r8 = v9428;

    // 0x140f55431: sub rsi, r8
    rsi = v9838;

    // 0x140f55434: add rsi, rcx
    rsi = t359;

    // 0x140f55440: add rsi, rax
    rsi = v9856;

    // 0x140f55443: mov rax, rdi
    rax = v9836;

    // 0x140f55450: imul rax, rcx
    rax = t360;

    // 0x140f55454: add rax, r12
    rax = t361;

    // 0x140f55457: sub rax, r8
    rax = v9896;

    // 0x140f5545a: mov rbx, qword ptr [rbp - 0x78]
    rbx = v6733;

    // 0x140f55462: add r15, rsi
    r15 = v9443;

    // 0x140f55465: sub rax, rsi
    rax = v9904;

    // 0x140f55468: mov r11, qword ptr [rbp - 0x20]
    r11 = v7089;

    // 0x140f55470: add rax, r15
    rax = v9918;

    // 0x140f55484: mov r10, qword ptr [rbp - 0x108]
    r10 = v2987;

    // 0x140f5548b: add rax, r10
    rax = v9959;

    // 0x140f55495: mov rcx, qword ptr [rbp - 0x198]
    rcx = v3432;

    // 0x140f554a3: mov rsi, qword ptr [rbp - 0x48]
    rsi = v7869;

    // 0x140f554ab: sub rcx, rsi
    rcx = v9981;

    // 0x140f554ae: mov rdx, rcx
    rdx = v9995;

    // 0x140f554be: sub rax, rsi
    rax = v9971;

    // 0x140f554c1: add rsi, qword ptr [rbp - 0x180]
    rsi = v3924;

    // 0x140f554cc: sub rax, rcx
    rax = v10015;

    // 0x140f554cf: add rsi, rcx
    rsi = v10023;

    // 0x140f554d6: add rsi, rax
    rsi = v10043;

    // 0x140f554dd: mov r9, qword ptr [rbp - 0x28]
    r9 = v5631;

    // 0x140f554e1: mov rcx, r9
    rcx = v10074;

    // 0x140f554e4: mov r8, qword ptr [rbp - 0x1b8]
    r8 = v3013;

    // 0x140f554eb: imul rcx, r8
    rcx = t362;

    // 0x140f554f9: imul rax, rcx
    rax = t363;

    // 0x140f554fd: mov rsi, rax
    rsi = v10086;

    // 0x140f55500: sub rsi, r8
    rsi = t364;

    // 0x140f55503: add rsi, qword ptr [rbp - 0x10]
    rsi = v10092;

    // 0x140f55511: imul rcx, rdx
    rcx = t365;

    // 0x140f55515: add rcx, r8
    rcx = t366;

    // 0x140f55518: imul rsi, qword ptr [rbp - 0x18]
    rsi = v10100;

    // 0x140f5551d: add rcx, rsi
    rcx = t367;

    // 0x140f55520: sub rax, rsi
    rax = t368;

    // 0x140f5552d: imul rsi, r8
    rsi = t369;

    // 0x140f55531: add rsi, rax
    rsi = t370;

    // 0x140f55543: xor rdi, qword ptr [rbp - 0xc0]
    rdi = t371;

    // 0x140f5554d: imul rdx, rdi
    rdx = t372;

    // 0x140f55551: mov rdi, rax
    rdi = v10134;

    // 0x140f55554: sub rax, r8
    rax = t373;

    // 0x140f55557: add rax, rdx
    rax = t374;

    // 0x140f5555a: add rcx, rsi
    rcx = v10126;

    // 0x140f5555d: sub rdi, rsi
    rdi = v10180;

    // 0x140f55560: sub rax, rsi
    rax = v10190;

    // 0x140f55567: add rcx, rdi
    rcx = v10198;

    // 0x140f5556a: sub rax, rdi
    rax = v10214;

    // 0x140f55577: add r15, rax
    r15 = t375;

    // 0x140f5557e: add r15, rcx
    r15 = v10226;

    // 0x140f55581: mov rcx, r9
    rcx = v10074;

    // 0x140f55584: or rcx, qword ptr [rbp - 0x30]
    rcx = v10264;

    // 0x140f55588: or rcx, qword ptr [rbp - 0xc8]
    rcx = t376;

    // 0x140f55592: mov rdx, qword ptr [rbp - 0x1c0]
    rdx = v3026;

    // 0x140f55599: sub rdx, rax
    rdx = v10282;

    // 0x140f5559c: or rcx, r11
    rcx = v10273;

    // 0x140f5559f: imul rcx, rdx
    rcx = t377;

    // 0x140f555a3: add rcx, rax
    rcx = v10299;

    // 0x140f555a6: mov rax, qword ptr [rbp - 0xf8]
    rax = v3039;

    // 0x140f555ad: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v8411;

    // 0x140f555b4: sub rax, rdx
    rax = t378;

    // 0x140f555b7: mov rdi, qword ptr [rbp - 0x40]
    rdi = v8560;

    // 0x140f555bb: imul rax, rdi
    rax = v10315;

    // 0x140f555bf: add rax, rdx
    rax = t379;

    // 0x140f555d3: mov r10, qword ptr [rbp - 0x38]
    r10 = v5127;

    // 0x140f555da: mov rsi, qword ptr [rbp - 0x1c8]
    rsi = v3052;

    // 0x140f555e1: sub rsi, rax
    rsi = t380;

    // 0x140f555ee: add rdx, rsi
    rdx = t381;

    // 0x140f555f1: imul rdx, rdi
    rdx = v10371;

    // 0x140f55602: add rsi, rdx
    rsi = t382;

    // 0x140f55609: mov rdi, qword ptr [rbp - 0x1d0]
    rdi = v3078;

    // 0x140f55621: mov r8, qword ptr [rbp - 0x1d8]
    r8 = v3065;

    // 0x140f55647: mov rdi, qword ptr [rbp - 0x110]
    rdi = v3628;

    // 0x140f55652: mov r9, qword ptr [rbp - 0x50]
    r9 = v2879;

    // 0x140f55661: mov edi, dword ptr [rbp - 0xfc]
    rdi = t383;

    // 0x140f55667: and dil, byte ptr [rbp - 0x100]
    rdi = t384;

    // 0x140f5566e: mov bl, byte ptr [rbp - 2]
    rbx = t123;

    // 0x140f55671: and bl, byte ptr [rbp - 1]
    rbx = t385;

    // 0x140f55674: and bl, byte ptr [rbp - 3]
    rbx = t386;

    // 0x140f55677: or bl, dil
    rbx = t387;

    // 0x140f5567a: movzx edi, bl
    rdi = t388;

    // 0x140f5568f: add rdx, r8
    rdx = v10564;

    // 0x140f55692: add rax, qword ptr [rbp - 0x1a0]
    rax = v4042;

    // 0x140f556aa: mov r10, qword ptr [rbp - 0x98]
    r10 = v2948;

    // 0x140f556b1: mov r14d, r10d
    r14 = t389;

    // 0x140f556b4: and r14d, r9d
    r14 = t390;

    // 0x140f556bd: mov edi, r10d
    rdi = t391;

    // 0x140f556c0: and edi, r12d
    rdi = t392;

    // 0x140f556c3: add edi, edi
    rdi = t393;

    // 0x140f556c5: add r12d, r10d
    r12 = t394;

    // 0x140f556c8: and r12d, r9d
    r12 = t395;

    // 0x140f556cb: neg edi
    rdi = t396;

    // 0x140f556cd: add edi, r10d
    rdi = t397;

    // 0x140f556d0: add edi, 0x723264
    rdi = t398;

    // 0x140f556d6: and edi, r9d
    rdi = t399;

    // 0x140f556d9: mov r8, r10
    r8 = v10610;

    // 0x140f556dc: shr r8, 0x18
    r8 = t400;

    // 0x140f556e0: mov ebx, r8d
    rbx = t401;

    // 0x140f556e3: and ebx, r9d
    rbx = t402;

    // 0x140f556e6: shr r10, 0x17
    r10 = t403;

    // 0x140f556ea: and r10d, 0x6486e0
    r10 = t404;

    // 0x140f556f7: seta r11b
    r11 = t405;

    // 0x140f55705: mov rsi, qword ptr [rbp - 0x160]
    rsi = v5029;

    // 0x140f5570c: mov rax, qword ptr [rbp - 0x158]
    rax = v5235;

    // 0x140f5571b: adc r8d, 0xffb24370
    r8 = t406;

    // 0x140f55722: mov r14d, r8d
    r14 = t406;

    // 0x140f55725: sub r14d, r10d
    r14 = t407;

    // 0x140f55728: sub r14d, r11d
    r14 = t408;

    // 0x140f5572b: mov r12d, r14d
    r12 = t408;

    // 0x140f5572e: shl r14, 0x18
    r14 = t409;

    // 0x140f55732: or rdi, r14
    rdi = t410;

    // 0x140f55735: and r12d, r9d
    r12 = t411;

    // 0x140f55738: and r8d, r9d
    r8 = t412;

    // 0x140f5573b: mov rax, qword ptr [rbp - 0x98]
    rax = v2948;

    // 0x140f55742: mov r9, rax
    r9 = v10835;

    // 0x140f55745: shr r9, 0x30
    r9 = t413;

    // 0x140f55749: shr rax, 0x2f
    rax = t414;

    // 0x140f5574d: and eax, 0x1ca2d
    rax = t415;

    // 0x140f55758: seta r13b
    r13 = t416;

    // 0x140f5575c: or r10d, r11d
    r10 = t417;

    // 0x140f5575f: neg r10d
    r10 = t418;

    // 0x140f5576c: sete r14b
    r14 = t419;

    // 0x140f55770: and r14d, r11d
    r14 = t420;

    // 0x140f55773: or r14d, r13d
    r14 = t421;

    // 0x140f55776: add r14d, eax
    r14 = t422;

    // 0x140f5577c: mov r12, qword ptr [rbp - 0x1b0]
    r12 = v2673;

    // 0x140f55783: mov r11, qword ptr [rbp - 0x138]
    r11 = v7111;

    // 0x140f5578e: mov rax, qword ptr [rbp - 0x130]
    rax = v7719;

    // 0x140f5579a: mov rax, qword ptr [rbp - 0x58]
    rax = v8523;

    // 0x140f557a3: mov rax, qword ptr [rbp - 0xd0]
    rax = v8917;

    // 0x140f557af: mov rax, qword ptr [rbp - 0x88]
    rax = v8583;

    // 0x140f557bb: mov rax, qword ptr [rbp - 0x70]
    rax = v8629;

    // 0x140f557c7: mov rax, qword ptr [rbp - 0x90]
    rax = v9309;

    // 0x140f557d6: mov rax, qword ptr [rbp - 0xa0]
    rax = v9940;

    // 0x140f557e5: mov rax, qword ptr [rbp - 0x48]
    rax = v10055;

    // 0x140f55801: mov rax, qword ptr [rbp - 0xf8]
    rax = v10329;

    // 0x140f55810: mov rax, qword ptr [rbp - 0x10]
    rax = v10393;

    // 0x140f55824: mov rax, qword ptr [rbp - 0x50]
    rax = v10581;

    // 0x140f55830: adc r9w, 0
    r9 = t423;

    // 0x140f55835: sub r9d, r14d
    r9 = t424;

    // 0x140f55842: and rax, rdi
    rax = t425;

    // 0x140f55845: add r9d, 0xffffe516
    r9 = t426;

    // 0x140f5584c: shl r9, 0x30
    r9 = t427;

    // 0x140f55850: or rax, r9
    rax = t428;

    // 0x140f55861: mov rsi, qword ptr [rbp - 0x80]
    rsi = v3091;

    // 0x140f55865: sub rsi, rax
    rsi = t429;

    // 0x140f55868: mov rdx, rsi
    rdx = v11195;

    // 0x140f5586b: mov rdi, rsi
    rdi = v11195;

    // 0x140f5586e: mov r14, qword ptr [rbp - 0x28]
    r14 = v5631;

    // 0x140f55872: imul rdx, r14
    rdx = t430;

    // 0x140f55876: add rax, rdx
    rax = t431;

    // 0x140f55879: sub rcx, rax
    rcx = t432;

    // 0x140f55886: add rsi, rcx
    rsi = t433;

    // 0x140f55889: imul rsi, qword ptr [rbp - 0x18]
    rsi = v11231;

    // 0x140f5588e: add rax, rsi
    rax = t434;

    // 0x140f55891: add rsi, rdx
    rsi = t435;

    // 0x140f55894: mov rdx, rdi
    rdx = v11205;

    // 0x140f55897: sub rdx, rsi
    rdx = t436;

    // 0x140f5589a: mov rcx, qword ptr [rbp - 0x60]
    rcx = v2831;

    // 0x140f5589e: sub rcx, rax
    rcx = t437;

    // 0x140f558a1: mov r9, qword ptr [rbp - 0xd8]
    r9 = v6269;

    // 0x140f558ac: add rax, rcx
    rax = v11243;

    // 0x140f558af: sub rdx, rcx
    rdx = v11261;

    // 0x140f558b2: mov rcx, rdx
    rcx = v11293;

    // 0x140f558b5: mov r8, qword ptr [rbp - 0xe0]
    r8 = v6678;

    // 0x140f558c0: mov rsi, qword ptr [rbp - 0x188]
    rsi = v4871;

    // 0x140f558c7: sub rsi, rax
    rsi = t438;

    // 0x140f558ca: add rax, rcx
    rax = v11285;

    // 0x140f558cd: sub rsi, rcx
    rsi = v11311;

    // 0x140f558d0: sub rdx, rcx
    rdx = v11293;

    // 0x140f558d3: mov r10, qword ptr [rbp - 0x78]
    r10 = v6733;

    // 0x140f558db: add rax, rsi
    rax = v11319;

    // 0x140f558de: sub rdx, rsi
    rdx = v11335;

    // 0x140f558e1: mov rbx, qword ptr [rbp - 0x20]
    rbx = v7089;

    // 0x140f558e9: add rdx, rax
    rdx = v11349;

    // 0x140f558fe: mov rdx, qword ptr [rbp - 0x120]
    rdx = v2792;

    // 0x140f5590f: mov rdi, qword ptr [rbp - 0x30]
    rdi = v6015;

    // 0x140f55917: mov rcx, qword ptr [rbp - 0x148]
    rcx = v6512;

    // 0x140f55921: sub rcx, rax
    rcx = v11418;

    // 0x140f55924: mov rsi, rcx
    rsi = v11426;

    // 0x140f55938: add rcx, rax
    rcx = v11412;

    // 0x140f55945: add rax, rcx
    rax = v11458;

    // 0x140f5594f: add rax, rcx
    rax = v11460;

    // 0x140f5595a: mov rcx, qword ptr [rbp - 0x168]
    rcx = v5371;

    // 0x140f55961: mov rsi, qword ptr [rbp - 0x140]
    rsi = v7001;

    // 0x140f55968: sub rsi, rcx
    rsi = t439;

    // 0x140f55975: add rax, rsi
    rax = t440;

    // 0x140f5597c: add rcx, rdx
    rcx = t441;

    // 0x140f5597f: mov rdx, rcx
    rdx = v11525;

    // 0x140f5598c: add rcx, rdx
    rcx = t442;

    // 0x140f5598f: add rcx, rax
    rcx = v11537;

    // 0x140f559a4: imul rax, r14
    rax = t443;

    // 0x140f559b2: add rcx, rax
    rcx = t444;

    // 0x140f559b5: imul rcx, qword ptr [rbp - 0xe8]
    rcx = v11572;

    // 0x140f559bd: sub rax, rcx
    rax = t445;

    // 0x140f559ca: lea rsi, [rax + rdx]
    rsi = t446;

    // 0x140f559d2: sub rax, rsi
    rax = v11584;

    // 0x140f559df: add rdi, rax
    rdi = t447;

    // 0x140f559e6: sub rax, rdi
    rax = v11600;

    // 0x140f559e9: add rdx, rax
    rdx = t448;

    // 0x140f559f0: sub rax, rdx
    rax = v11622;

    // 0x140f559fd: add r8, rax
    r8 = t449;

    // 0x140f55a0e: mov r10, r14
    r10 = v11207;

    // 0x140f55a11: imul r10, r9
    r10 = t450;

    // 0x140f55a15: sub rax, r8
    rax = v11642;

    // 0x140f55a18: add rax, r9
    rax = t451;

    // 0x140f55a1f: add r10, qword ptr [rbp - 0xf0]
    r10 = t452;

    // 0x140f55a26: add r10, rcx
    r10 = t453;

    // 0x140f55a29: add r10, rsi
    r10 = v11700;

    // 0x140f55a2c: add r10, rdi
    r10 = v11708;

    // 0x140f55a2f: add r10, rdx
    r10 = v11716;

    // 0x140f55a32: add r10, r8
    r10 = v11724;

    // 0x140f55a35: add r10, rax
    r10 = v11732;

    // 0x140f55a42: add rax, r10
    rax = t454;

    // 0x140f55a45: add rax, r11
    rax = t455;

    // 0x140f55a4f: pop rbp
    rbp = v2057;

    // 0x14038fe69: mov rsp, r12
    rsp = v10944;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v10959;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v10972;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v10985;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v10998;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v11011;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v11037;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v11050;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v10256;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v10303;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v11085;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v11098;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v11371;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14038fe79: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t456;
    *(uint8_t*)0x7fff001fee4e = t457;
    *(uint8_t*)0x7fff001fee4d = t458;
    *(uint8_t*)0x7fff001fee4c = t459;
    *(uint8_t*)0x7fff001fee4b = t460;
    *(uint8_t*)0x7fff001fee4a = t461;
    *(uint8_t*)0x7fff001fee49 = t462;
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
    *(uint8_t*)0x7fff001fee77 = t463;
    *(uint8_t*)0x7fff001fee76 = t464;
    *(uint8_t*)0x7fff001fee75 = t465;
    *(uint8_t*)0x7fff001fee74 = t466;
    *(uint8_t*)0x7fff001fee73 = t467;
    *(uint8_t*)0x7fff001fee72 = t468;
    *(uint8_t*)0x7fff001fee71 = t469;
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
    *(uint8_t*)0x7fff001fee97 = t470;
    *(uint8_t*)0x7fff001fee96 = t471;
    *(uint8_t*)0x7fff001fee95 = t472;
    *(uint8_t*)0x7fff001fee94 = t473;
    *(uint8_t*)0x7fff001fee93 = t474;
    *(uint8_t*)0x7fff001fee92 = t475;
    *(uint8_t*)0x7fff001fee91 = t476;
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
    *(uint8_t*)0x7fff001feecf = t477;
    *(uint8_t*)0x7fff001feece = t478;
    *(uint8_t*)0x7fff001feecd = t479;
    *(uint8_t*)0x7fff001feecc = t480;
    *(uint8_t*)0x7fff001feecb = t481;
    *(uint8_t*)0x7fff001feeca = t482;
    *(uint8_t*)0x7fff001feec9 = t483;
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
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t484;
    *(uint8_t*)0x7fff001fee26 = t485;
    *(uint8_t*)0x7fff001fee25 = t486;
    *(uint8_t*)0x7fff001fee24 = t487;
    *(uint8_t*)0x7fff001fee23 = t488;
    *(uint8_t*)0x7fff001fee22 = t489;
    *(uint8_t*)0x7fff001fee21 = t490;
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
    *(uint8_t*)0x7fff001fef2f = t491;
    *(uint8_t*)0x7fff001fef2e = t492;
    *(uint8_t*)0x7fff001fef2d = t493;
    *(uint8_t*)0x7fff001fef2c = t494;
    *(uint8_t*)0x7fff001fef2b = t495;
    *(uint8_t*)0x7fff001fef2a = t496;
    *(uint8_t*)0x7fff001fef29 = t497;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t498;
    *(uint8_t*)0x7fff001fef3e = t499;
    *(uint8_t*)0x7fff001fef3d = t500;
    *(uint8_t*)0x7fff001fef3c = t501;
    *(uint8_t*)0x7fff001fef3b = t502;
    *(uint8_t*)0x7fff001fef3a = t503;
    *(uint8_t*)0x7fff001fef39 = t504;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t505;
    *(uint8_t*)0x7fff001fef46 = t506;
    *(uint8_t*)0x7fff001fef45 = t507;
    *(uint8_t*)0x7fff001fef44 = t508;
    *(uint8_t*)0x7fff001fef43 = t509;
    *(uint8_t*)0x7fff001fef42 = t510;
    *(uint8_t*)0x7fff001fef41 = t511;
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
    *(uint8_t*)0x7fff001fef67 = t512;
    *(uint8_t*)0x7fff001fef66 = t513;
    *(uint8_t*)0x7fff001fef65 = t514;
    *(uint8_t*)0x7fff001fef64 = t515;
    *(uint8_t*)0x7fff001fef63 = t516;
    *(uint8_t*)0x7fff001fef62 = t517;
    *(uint8_t*)0x7fff001fef61 = t518;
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
    *(uint8_t*)0x7fff001fef97 = t519;
    *(uint8_t*)0x7fff001fef96 = t520;
    *(uint8_t*)0x7fff001fef95 = t521;
    *(uint8_t*)0x7fff001fef94 = t522;
    *(uint8_t*)0x7fff001fef93 = t523;
    *(uint8_t*)0x7fff001fef92 = t524;
    *(uint8_t*)0x7fff001fef91 = t525;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t526;
    *(uint8_t*)0x7fff001fef9e = t527;
    *(uint8_t*)0x7fff001fef9d = t528;
    *(uint8_t*)0x7fff001fef9c = t529;
    *(uint8_t*)0x7fff001fef9b = t530;
    *(uint8_t*)0x7fff001fef9a = t531;
    *(uint8_t*)0x7fff001fef99 = t532;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t533;
    *(uint8_t*)0x7fff001fefb6 = t534;
    *(uint8_t*)0x7fff001fefb5 = t535;
    *(uint8_t*)0x7fff001fefb4 = t536;
    *(uint8_t*)0x7fff001fefb3 = t537;
    *(uint8_t*)0x7fff001fefb2 = t538;
    *(uint8_t*)0x7fff001fefb1 = t539;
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

    // 0x140444f90: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141f62fb5: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141f62fc6: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140f53e07: push rbp
    *(uint8_t*)0x7fff001fee37 = t512;
    *(uint8_t*)0x7fff001fee36 = t513;
    *(uint8_t*)0x7fff001fee35 = t514;
    *(uint8_t*)0x7fff001fee34 = t515;
    *(uint8_t*)0x7fff001fee33 = t516;
    *(uint8_t*)0x7fff001fee32 = t517;
    *(uint8_t*)0x7fff001fee31 = t518;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140f53e16: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = 0xd2;
    *(uint8_t*)0x7fff001fed16 = 0x2d;
    *(uint8_t*)0x7fff001fed15 = 0x85;
    *(uint8_t*)0x7fff001fed14 = 0xdd;
    *(uint8_t*)0x7fff001fed13 = 0x6f;
    *(uint8_t*)0x7fff001fed12 = 0xcc;
    *(uint8_t*)0x7fff001fed11 = 0x7;
    *(uint64_t*)0x7fff001fed10 = v2792;

    // 0x140f53e22: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t540;
    *(uint8_t*)0x7fff001fedc6 = t541;
    *(uint8_t*)0x7fff001fedc5 = t542;
    *(uint8_t*)0x7fff001fedc4 = t543;
    *(uint8_t*)0x7fff001fedc3 = t544;
    *(uint8_t*)0x7fff001fedc2 = t545;
    *(uint8_t*)0x7fff001fedc1 = t546;
    *(uint64_t*)0x7fff001fedc0 = v2805;

    // 0x140f53e2b: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t547;
    *(uint8_t*)0x7fff001fed6e = t548;
    *(uint8_t*)0x7fff001fed6d = t549;
    *(uint8_t*)0x7fff001fed6c = t550;
    *(uint8_t*)0x7fff001fed6b = t551;
    *(uint8_t*)0x7fff001fed6a = t552;
    *(uint8_t*)0x7fff001fed69 = t553;
    *(uint64_t*)0x7fff001fed68 = v2818;

    // 0x140f53e37: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x60;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x4;
    *(uint64_t*)0x7fff001fedd0 = v2831;

    // 0x140f53e4d: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xc2993eb3e22c3c29;

    // 0x140f53e63: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xc2993eb3e22c3c2a;

    // 0x140f53e75: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001feda0 = v2881;

    // 0x140f53ea8: mov qword ptr [rbp - 0x88], r15
    *(uint8_t*)0x7fff001fedaf = t554;
    *(uint8_t*)0x7fff001fedae = t555;
    *(uint8_t*)0x7fff001fedad = t556;
    *(uint8_t*)0x7fff001fedac = t557;
    *(uint8_t*)0x7fff001fedab = t558;
    *(uint8_t*)0x7fff001fedaa = t559;
    *(uint8_t*)0x7fff001feda9 = t560;
    *(uint64_t*)0x7fff001feda8 = v2931;

    // 0x140f53ebb: mov qword ptr [rbp - 0x98], r11
    *(uint8_t*)0x7fff001fed9f = t561;
    *(uint8_t*)0x7fff001fed9e = t562;
    *(uint8_t*)0x7fff001fed9d = t563;
    *(uint8_t*)0x7fff001fed9c = t564;
    *(uint8_t*)0x7fff001fed9b = t565;
    *(uint8_t*)0x7fff001fed9a = t566;
    *(uint8_t*)0x7fff001fed99 = t567;
    *(uint64_t*)0x7fff001fed98 = v2948;

    // 0x140f53eca: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x1;
    *(uint8_t*)0x7fff001fed43 = 0x40;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x3d;
    *(uint64_t*)0x7fff001fed40 = v2961;

    // 0x140f53ed9: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t568;
    *(uint8_t*)0x7fff001fed96 = t569;
    *(uint8_t*)0x7fff001fed95 = t570;
    *(uint8_t*)0x7fff001fed94 = t571;
    *(uint8_t*)0x7fff001fed93 = t572;
    *(uint8_t*)0x7fff001fed92 = t573;
    *(uint8_t*)0x7fff001fed91 = t574;
    *(uint64_t*)0x7fff001fed90 = v2974;

    // 0x140f53ee8: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v2987;

    // 0x140f53ef7: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = t575;
    *(uint8_t*)0x7fff001fee1e = t576;
    *(uint8_t*)0x7fff001fee1d = t577;
    *(uint8_t*)0x7fff001fee1c = t578;
    *(uint8_t*)0x7fff001fee1b = t579;
    *(uint8_t*)0x7fff001fee1a = t580;
    *(uint8_t*)0x7fff001fee19 = t581;
    *(uint64_t*)0x7fff001fee18 = v3000;

    // 0x140f53f03: mov qword ptr [rbp - 0x1b8], r10
    *(uint8_t*)0x7fff001fec7f = t582;
    *(uint8_t*)0x7fff001fec7e = t583;
    *(uint8_t*)0x7fff001fec7d = t584;
    *(uint8_t*)0x7fff001fec7c = t585;
    *(uint8_t*)0x7fff001fec7b = t586;
    *(uint8_t*)0x7fff001fec7a = t587;
    *(uint8_t*)0x7fff001fec79 = t588;
    *(uint64_t*)0x7fff001fec78 = v3013;

    // 0x140f53f12: mov qword ptr [rbp - 0x1c0], r9
    *(uint8_t*)0x7fff001fec77 = t589;
    *(uint8_t*)0x7fff001fec76 = t590;
    *(uint8_t*)0x7fff001fec75 = t591;
    *(uint8_t*)0x7fff001fec74 = t592;
    *(uint8_t*)0x7fff001fec73 = t593;
    *(uint8_t*)0x7fff001fec72 = t594;
    *(uint8_t*)0x7fff001fec71 = t595;
    *(uint64_t*)0x7fff001fec70 = v3026;

    // 0x140f53f21: mov qword ptr [rbp - 0xf8], r13
    *(uint8_t*)0x7fff001fed3f = t596;
    *(uint8_t*)0x7fff001fed3e = t597;
    *(uint8_t*)0x7fff001fed3d = t598;
    *(uint8_t*)0x7fff001fed3c = t599;
    *(uint8_t*)0x7fff001fed3b = t600;
    *(uint8_t*)0x7fff001fed3a = t601;
    *(uint8_t*)0x7fff001fed39 = t602;
    *(uint64_t*)0x7fff001fed38 = v3039;

    // 0x140f53f30: mov qword ptr [rbp - 0x1c8], r8
    *(uint8_t*)0x7fff001fec6f = t603;
    *(uint8_t*)0x7fff001fec6e = t604;
    *(uint8_t*)0x7fff001fec6d = t605;
    *(uint8_t*)0x7fff001fec6c = t606;
    *(uint8_t*)0x7fff001fec6b = t607;
    *(uint8_t*)0x7fff001fec6a = t608;
    *(uint8_t*)0x7fff001fec69 = t609;
    *(uint64_t*)0x7fff001fec68 = v3052;

    // 0x140f53f3f: mov qword ptr [rbp - 0x1d8], rax
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x0;
    *(uint8_t*)0x7fff001fec5c = 0x0;
    *(uint8_t*)0x7fff001fec5b = 0x0;
    *(uint8_t*)0x7fff001fec5a = 0x0;
    *(uint8_t*)0x7fff001fec59 = 0x0;
    *(uint64_t*)0x7fff001fec58 = v3065;

    // 0x140f53f4e: mov qword ptr [rbp - 0x1d0], rax
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x0;
    *(uint8_t*)0x7fff001fec64 = 0x0;
    *(uint8_t*)0x7fff001fec63 = 0x0;
    *(uint8_t*)0x7fff001fec62 = 0x0;
    *(uint8_t*)0x7fff001fec61 = 0x0;
    *(uint64_t*)0x7fff001fec60 = v3078;

    // 0x140f53f5d: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t610;
    *(uint8_t*)0x7fff001fedb6 = t611;
    *(uint8_t*)0x7fff001fedb5 = t612;
    *(uint8_t*)0x7fff001fedb4 = t613;
    *(uint8_t*)0x7fff001fedb3 = t614;
    *(uint8_t*)0x7fff001fedb2 = t615;
    *(uint8_t*)0x7fff001fedb1 = t616;
    *(uint64_t*)0x7fff001fedb0 = v3091;

    // 0x140f53f61: mov qword ptr [rsi + rbx], r10
    *(uint8_t*)0x7fff001fec47 = t582;
    *(uint8_t*)0x7fff001fec46 = t583;
    *(uint8_t*)0x7fff001fec45 = t584;
    *(uint8_t*)0x7fff001fec44 = t585;
    *(uint8_t*)0x7fff001fec43 = t586;
    *(uint8_t*)0x7fff001fec42 = t587;
    *(uint8_t*)0x7fff001fec41 = t588;
    *(uint64_t*)0x7fff001fec40 = v3013;

    // 0x140f53f86: mov qword ptr [rsi + rbx], r15
    *(uint8_t*)0x7fff001fec47 = t554;
    *(uint8_t*)0x7fff001fec46 = t555;
    *(uint8_t*)0x7fff001fec45 = t556;
    *(uint8_t*)0x7fff001fec44 = t557;
    *(uint8_t*)0x7fff001fec43 = t558;
    *(uint8_t*)0x7fff001fec42 = t559;
    *(uint8_t*)0x7fff001fec41 = t560;
    *(uint64_t*)0x7fff001fec40 = v2931;

    // 0x140f53fab: mov qword ptr [rsi + rbx], rdi
    *(uint8_t*)0x7fff001fec47 = t575;
    *(uint8_t*)0x7fff001fec46 = t576;
    *(uint8_t*)0x7fff001fec45 = t577;
    *(uint8_t*)0x7fff001fec44 = t578;
    *(uint8_t*)0x7fff001fec43 = t579;
    *(uint8_t*)0x7fff001fec42 = t580;
    *(uint8_t*)0x7fff001fec41 = t581;
    *(uint64_t*)0x7fff001fec40 = v3000;

    // 0x140f53fd4: mov qword ptr [rsi + rbx], rax
    *(uint64_t*)0x7fff001fec40 = v3230;

    // 0x140f53ff9: mov qword ptr [rsi + rbx], r11
    *(uint8_t*)0x7fff001fec47 = t561;
    *(uint8_t*)0x7fff001fec46 = t562;
    *(uint8_t*)0x7fff001fec45 = t563;
    *(uint8_t*)0x7fff001fec44 = t564;
    *(uint8_t*)0x7fff001fec43 = t565;
    *(uint8_t*)0x7fff001fec42 = t566;
    *(uint8_t*)0x7fff001fec41 = t567;
    *(uint64_t*)0x7fff001fec40 = v2948;

    // 0x140f5401e: mov qword ptr [rsi + rbx], r8
    *(uint8_t*)0x7fff001fec47 = t603;
    *(uint8_t*)0x7fff001fec46 = t604;
    *(uint8_t*)0x7fff001fec45 = t605;
    *(uint8_t*)0x7fff001fec44 = t606;
    *(uint8_t*)0x7fff001fec43 = t607;
    *(uint8_t*)0x7fff001fec42 = t608;
    *(uint8_t*)0x7fff001fec41 = t609;
    *(uint64_t*)0x7fff001fec40 = v3052;

    // 0x140f54043: mov qword ptr [rsi + rbx], r9
    *(uint8_t*)0x7fff001fec47 = t589;
    *(uint8_t*)0x7fff001fec46 = t590;
    *(uint8_t*)0x7fff001fec45 = t591;
    *(uint8_t*)0x7fff001fec44 = t592;
    *(uint8_t*)0x7fff001fec43 = t593;
    *(uint8_t*)0x7fff001fec42 = t594;
    *(uint8_t*)0x7fff001fec41 = t595;
    *(uint64_t*)0x7fff001fec40 = v3026;

    // 0x140f54068: mov qword ptr [rsi + rbx], r13
    *(uint8_t*)0x7fff001fec47 = t596;
    *(uint8_t*)0x7fff001fec46 = t597;
    *(uint8_t*)0x7fff001fec45 = t598;
    *(uint8_t*)0x7fff001fec44 = t599;
    *(uint8_t*)0x7fff001fec43 = t600;
    *(uint8_t*)0x7fff001fec42 = t601;
    *(uint8_t*)0x7fff001fec41 = t602;
    *(uint64_t*)0x7fff001fec40 = v3039;

    // 0x140f54093: mov qword ptr [rbp - 0x198], rax
    *(uint8_t*)0x7fff001fec9f = 0x23;
    *(uint8_t*)0x7fff001fec9e = 0xc;
    *(uint8_t*)0x7fff001fec9d = 0x85;
    *(uint8_t*)0x7fff001fec9c = 0x33;
    *(uint8_t*)0x7fff001fec9b = 0x25;
    *(uint8_t*)0x7fff001fec9a = 0xc1;
    *(uint8_t*)0x7fff001fec99 = 0xf8;
    *(uint64_t*)0x7fff001fec98 = v3432;

    // 0x140f540af: mov qword ptr [rax + rbx], rsi
    *(uint64_t*)0x7fff001fec40 = v3422;

    // 0x140f540c0: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v3481;

    // 0x140f540ef: mov qword ptr [r8 + rbx], rdi
    *(uint64_t*)0x7fff001fec40 = v3533;

    // 0x140f54148: cmp rdx, rdi
    *(bytes<0>*)<sym> = 0xde8094ef31559e14;

    // 0x140f54152: mov qword ptr [rbp - 0x110], r9
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v3628;

    // 0x140f54165: cmp rdx, r9
    *(bytes<0>*)<sym> = 0x158d2d090409db72;

    // 0x140f5416b: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v3660;

    // 0x140f54172: mov qword ptr [rcx + rbx], r8
    *(uint8_t*)0x7fff001fec47 = 0xbe;
    *(uint8_t*)0x7fff001fec46 = 0x44;
    *(uint8_t*)0x7fff001fec45 = 0x18;
    *(uint8_t*)0x7fff001fec44 = 0xce;
    *(uint8_t*)0x7fff001fec43 = 0xed;
    *(uint8_t*)0x7fff001fec42 = 0xf9;
    *(uint8_t*)0x7fff001fec41 = 0x1d;
    *(uint64_t*)0x7fff001fec40 = v3590;

    // 0x140f54180: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x158d2d090409db71;

    // 0x140f541d6: mov qword ptr [rbp - 0x50], r14
    *(uint64_t*)0x7fff001fede0 = v2879;

    // 0x140f54201: mov qword ptr [rbp - 0x58], rbx
    *(uint64_t*)0x7fff001fedd8 = v3842;

    // 0x140f54215: mov qword ptr [rbp - 0x178], rbx
    *(uint8_t*)0x7fff001fecbf = 0x6c;
    *(uint8_t*)0x7fff001fecbe = 0x79;
    *(uint8_t*)0x7fff001fecbd = 0xee;
    *(uint8_t*)0x7fff001fecbc = 0x52;
    *(uint8_t*)0x7fff001fecbb = 0x97;
    *(uint8_t*)0x7fff001fecba = 0x52;
    *(uint8_t*)0x7fff001fecb9 = 0x62;
    *(uint64_t*)0x7fff001fecb8 = v3870;

    // 0x140f5421f: mov qword ptr [rbp - 0x170], r8
    *(uint8_t*)0x7fff001fecc7 = 0x93;
    *(uint8_t*)0x7fff001fecc6 = 0x85;
    *(uint8_t*)0x7fff001fecc5 = 0x91;
    *(uint8_t*)0x7fff001fecc4 = 0xae;
    *(uint8_t*)0x7fff001fecc3 = 0x68;
    *(uint8_t*)0x7fff001fecc2 = 0x8d;
    *(uint8_t*)0x7fff001fecc1 = 0xad;
    *(uint64_t*)0x7fff001fecc0 = v3863;

    // 0x140f5423d: mov qword ptr [rbp - 0x180], r8
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x7f;
    *(uint8_t*)0x7fff001fecb4 = 0xff;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x1f;
    *(uint8_t*)0x7fff001fecb1 = 0xf0;
    *(uint64_t*)0x7fff001fecb0 = v3924;

    // 0x140f54251: mov qword ptr [r8 + rsi], r10
    *(uint8_t*)0x7fff001ff037 = 0x0;
    *(uint8_t*)0x7fff001ff036 = 0x0;
    *(uint8_t*)0x7fff001ff035 = 0x7f;
    *(uint8_t*)0x7fff001ff034 = 0xff;
    *(uint8_t*)0x7fff001ff033 = 0x0;
    *(uint8_t*)0x7fff001ff032 = 0x1f;
    *(uint8_t*)0x7fff001ff031 = 0xf0;
    *(uint64_t*)0x7fff001ff030 = v3943;

    // 0x140f5428c: mov qword ptr [rbp - 0x190], r11
    *(uint8_t*)0x7fff001feca7 = 0xfd;
    *(uint8_t*)0x7fff001feca6 = 0x60;
    *(uint8_t*)0x7fff001feca5 = 0xc4;
    *(uint8_t*)0x7fff001feca4 = 0x5e;
    *(uint8_t*)0x7fff001feca3 = 0x69;
    *(uint8_t*)0x7fff001feca2 = 0x80;
    *(uint8_t*)0x7fff001feca1 = 0x2d;
    *(uint64_t*)0x7fff001feca0 = v4015;

    // 0x140f542a3: mov qword ptr [rbp - 0x1a0], r10
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v4042;

    // 0x140f542ae: mov qword ptr [rbp - 0x1a8], r8
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v4061;

    // 0x140f542cd: movdqu xmmword ptr [r8 + rsi], xmm0
    *(uint8_t*)0x7fff001ff02f = 0x0;
    *(uint8_t*)0x7fff001ff02e = 0x0;
    *(uint8_t*)0x7fff001ff02d = 0x0;
    *(uint8_t*)0x7fff001ff02c = 0x0;
    *(uint8_t*)0x7fff001ff02b = 0x0;
    *(uint8_t*)0x7fff001ff02a = 0x0;
    *(uint8_t*)0x7fff001ff029 = 0x0;
    *(uint8_t*)0x7fff001ff028 = 0x0;
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x0;
    *(uint8_t*)0x7fff001ff024 = 0x0;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x0;
    *(uint128_t*)0x7fff001ff020 = 0x0;

    // 0x140f54315: mov dword ptr [r8 + rsi], ebx
    *(uint8_t*)0x7fff001ff04b = 0x0;
    *(uint8_t*)0x7fff001ff04a = 0x0;
    *(uint8_t*)0x7fff001ff049 = 0x0;
    *(uint8_t*)0x7fff001ff048 = 0x2;
    *(uint32_t*)0x7fff001ff048 = 0x2;

    // 0x140f5435b: mov dword ptr [r8 + rsi], ebx
    *(uint8_t*)0x7fff001ff043 = 0x0;
    *(uint8_t*)0x7fff001ff042 = 0x0;
    *(uint8_t*)0x7fff001ff041 = 0x0;
    *(uint8_t*)0x7fff001ff040 = 0x0;
    *(uint32_t*)0x7fff001ff040 = 0x0;

    // 0x140f5439e: mov dword ptr [r8 + rsi], ecx
    *(uint8_t*)0x7fff001ff03b = 0x0;
    *(uint8_t*)0x7fff001ff03a = 0x0;
    *(uint8_t*)0x7fff001ff039 = 0x0;
    *(uint8_t*)0x7fff001ff038 = 0x1;
    *(uint32_t*)0x7fff001ff038 = 0x1;

    // 0x140f543cc: mov qword ptr [rbp - 0x1b0], r12
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x7f;
    *(uint8_t*)0x7fff001fec84 = 0xff;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x1f;
    *(uint8_t*)0x7fff001fec81 = 0xee;
    *(uint64_t*)0x7fff001fec80 = v2673;

    // 0x140f54471: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = t617;
    *(uint8_t*)0x7fff001fee16 = t618;
    *(uint8_t*)0x7fff001fee15 = t619;
    *(uint8_t*)0x7fff001fee14 = t620;
    *(uint8_t*)0x7fff001fee13 = t621;
    *(uint8_t*)0x7fff001fee12 = t622;
    *(uint8_t*)0x7fff001fee11 = t623;
    *(uint64_t*)0x7fff001fee10 = v4431;

    // 0x140f5448c: mov r13d, r15d
    *(bytes<0>*)<sym> = t624;

    // 0x140f5448f: mov dword ptr [rbp - 0x100], r15d
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint8_t*)0x7fff001fed30 = t625;
    *(uint32_t*)0x7fff001fed30 = t624;

    // 0x140f544d2: cmp r12, rcx
    *(bytes<0>*)<sym> = t626;

    // 0x140f544d9: mov dword ptr [rbp - 0xfc], r14d
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = t627;
    *(uint32_t*)0x7fff001fed34 = t628;

    // 0x140f544f4: and eax, r14d
    *(bytes<0>*)<sym> = t629;

    // 0x140f54514: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0xbe;
    *(uint8_t*)0x7fff001fed1e = 0x44;
    *(uint8_t*)0x7fff001fed1d = 0x18;
    *(uint8_t*)0x7fff001fed1c = 0xce;
    *(uint8_t*)0x7fff001fed1b = 0xed;
    *(uint8_t*)0x7fff001fed1a = 0xf9;
    *(uint8_t*)0x7fff001fed19 = 0x1d;
    *(uint64_t*)0x7fff001fed18 = v4740;

    // 0x140f5456d: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = t630;
    *(uint8_t*)0x7fff001fedce = t631;
    *(uint8_t*)0x7fff001fedcd = t632;
    *(uint8_t*)0x7fff001fedcc = t633;
    *(uint8_t*)0x7fff001fedcb = t634;
    *(uint8_t*)0x7fff001fedca = t635;
    *(uint8_t*)0x7fff001fedc9 = t636;
    *(uint64_t*)0x7fff001fedc8 = v4722;

    // 0x140f5457f: mov qword ptr [rbp - 0x188], r9
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v4871;

    // 0x140f54614: mov qword ptr [rbp - 0x160], rdx
    *(uint8_t*)0x7fff001fecd7 = 0xbf;
    *(uint8_t*)0x7fff001fecd6 = 0xaf;
    *(uint8_t*)0x7fff001fecd5 = 0x1b;
    *(uint8_t*)0x7fff001fecd4 = 0x44;
    *(uint8_t*)0x7fff001fecd3 = 0xa2;
    *(uint8_t*)0x7fff001fecd2 = 0xb3;
    *(uint8_t*)0x7fff001fecd1 = 0xbb;
    *(uint64_t*)0x7fff001fecd0 = v5029;

    // 0x140f546d6: mov qword ptr [rbp - 0x158], r11
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v5235;

    // 0x140f54745: mov qword ptr [rbp - 0x168], r14
    *(uint8_t*)0x7fff001feccf = t637;
    *(uint8_t*)0x7fff001fecce = t638;
    *(uint8_t*)0x7fff001feccd = t639;
    *(uint8_t*)0x7fff001feccc = t640;
    *(uint8_t*)0x7fff001feccb = t641;
    *(uint8_t*)0x7fff001fecca = t642;
    *(uint8_t*)0x7fff001fecc9 = t643;
    *(uint64_t*)0x7fff001fecc8 = v5371;

    // 0x140f5476e: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v5422;

    // 0x140f547b4: mov qword ptr [rbp - 0xc0], rsi
    *(uint64_t*)0x7fff001fed70 = v5509;

    // 0x140f547fe: cmp r11, rcx
    *(bytes<0>*)<sym> = t644;

    // 0x140f54804: mov qword ptr [rbp - 0xb8], rax
    *(uint64_t*)0x7fff001fed78 = v5613;

    // 0x140f54813: and ecx, ebx
    *(bytes<0>*)<sym> = t645;

    // 0x140f54818: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t646;
    *(uint8_t*)0x7fff001fee0e = t647;
    *(uint8_t*)0x7fff001fee0d = t648;
    *(uint8_t*)0x7fff001fee0c = t649;
    *(uint8_t*)0x7fff001fee0b = t650;
    *(uint8_t*)0x7fff001fee0a = t651;
    *(uint8_t*)0x7fff001fee09 = t652;
    *(uint64_t*)0x7fff001fee08 = v5631;

    // 0x140f548b0: mov qword ptr [rbp - 0xa8], rcx
    *(uint64_t*)0x7fff001fed88 = v5804;

    // 0x140f548d1: mov qword ptr [rbp - 0xb0], rcx
    *(uint64_t*)0x7fff001fed80 = v5844;

    // 0x140f54917: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v5924;

    // 0x140f5491f: mov qword ptr [rbp - 0x38], r12
    *(uint8_t*)0x7fff001fedff = 0xae;
    *(uint8_t*)0x7fff001fedfe = 0xa7;
    *(uint8_t*)0x7fff001fedfd = 0xca;
    *(uint8_t*)0x7fff001fedfc = 0x77;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0xe4;
    *(uint8_t*)0x7fff001fedf9 = 0x79;
    *(uint64_t*)0x7fff001fedf8 = v5127;

    // 0x140f5492b: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v5963;

    // 0x140f54959: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6015;

    // 0x140f5498c: mov qword ptr [rbp - 0x150], rbx
    *(uint8_t*)0x7fff001fece7 = 0x79;
    *(uint8_t*)0x7fff001fece6 = 0x6f;
    *(uint8_t*)0x7fff001fece5 = 0xf5;
    *(uint8_t*)0x7fff001fece4 = 0x6;
    *(uint8_t*)0x7fff001fece3 = 0x14;
    *(uint8_t*)0x7fff001fece2 = 0xa3;
    *(uint8_t*)0x7fff001fece1 = 0x30;
    *(uint64_t*)0x7fff001fece0 = v6086;

    // 0x140f54a28: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v6269;

    // 0x140f54a40: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x8f7411506f4e1fdb;

    // 0x140f54a47: mov byte ptr [rbp - 6], r13b
    *(uint8_t*)0x7fff001fee2a = 0x0;

    // 0x140f54a87: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x7331d06ad9a7a53a;

    // 0x140f54a8e: mov byte ptr [rbp - 5], r8b
    *(uint8_t*)0x7fff001fee2b = 0x0;

    // 0x140f54ace: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x64b924035da1c4cd;

    // 0x140f54ad4: mov byte ptr [rbp - 4], al
    *(uint8_t*)0x7fff001fee2c = 0x0;

    // 0x140f54b06: mov qword ptr [rbp - 0x148], rsi
    *(uint8_t*)0x7fff001fecef = 0xb3;
    *(uint8_t*)0x7fff001fecee = 0x98;
    *(uint8_t*)0x7fff001feced = 0xcc;
    *(uint8_t*)0x7fff001fecec = 0xb;
    *(uint8_t*)0x7fff001feceb = 0xcf;
    *(uint8_t*)0x7fff001fecea = 0xec;
    *(uint8_t*)0x7fff001fece9 = 0x9a;
    *(uint64_t*)0x7fff001fece8 = v6512;

    // 0x140f54b8c: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v6678;

    // 0x140f54bbb: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v6733;

    // 0x140f54bd0: cmp r14, rcx
    *(bytes<0>*)<sym> = t653;

    // 0x140f54bd6: mov byte ptr [rbp - 2], al
    *(uint8_t*)0x7fff001fee2e = t654;
    *(uint8_t*)0x7fff001fee2e = t654;

    // 0x140f54c12: cmp r12, rcx
    *(bytes<0>*)<sym> = t655;

    // 0x140f54c19: mov byte ptr [rbp - 3], r8b
    *(uint8_t*)0x7fff001fee2d = t656;
    *(uint8_t*)0x7fff001fee2d = t656;

    // 0x140f54c4c: mov ebx, r8d
    *(bytes<0>*)<sym> = t657;

    // 0x140f54c5b: cmp r12, rcx
    *(bytes<0>*)<sym> = t658;

    // 0x140f54c61: mov byte ptr [rbp - 1], al
    *(uint8_t*)0x7fff001fee2f = t659;
    *(uint8_t*)0x7fff001fee2f = t659;

    // 0x140f54c8b: movzx ebx, bl
    *(bytes<0>*)<sym> = t660;
    *(bytes<0>*)<sym> = t661;

    // 0x140f54c8e: or ebx, dword ptr [rbp - 0x68]
    *(bytes<0>*)<sym> = t662;

    // 0x140f54c9c: mov qword ptr [rbp - 0x140], r8
    *(uint8_t*)0x7fff001fecf7 = t663;
    *(uint8_t*)0x7fff001fecf6 = t664;
    *(uint8_t*)0x7fff001fecf5 = t665;
    *(uint8_t*)0x7fff001fecf4 = t666;
    *(uint8_t*)0x7fff001fecf3 = t667;
    *(uint8_t*)0x7fff001fecf2 = t668;
    *(uint8_t*)0x7fff001fecf1 = t669;
    *(uint64_t*)0x7fff001fecf0 = v7001;

    // 0x140f54cd8: mov qword ptr [rbp - 0x20], rbx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v7089;

    // 0x140f54ce3: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = t670;
    *(uint8_t*)0x7fff001fecfe = t671;
    *(uint8_t*)0x7fff001fecfd = t672;
    *(uint8_t*)0x7fff001fecfc = t673;
    *(uint8_t*)0x7fff001fecfb = t674;
    *(uint8_t*)0x7fff001fecfa = t675;
    *(uint8_t*)0x7fff001fecf9 = t676;
    *(uint64_t*)0x7fff001fecf8 = v7111;

    // 0x140f54d19: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v7164;

    // 0x140f54d34: mov r11d, r10d
    *(bytes<0>*)<sym> = t677;

    // 0x140f54d37: and r11d, ebx
    *(bytes<0>*)<sym> = t678;

    // 0x140f54d3a: mov ecx, r10d
    *(bytes<0>*)<sym> = t677;

    // 0x140f54d3d: and ecx, 0x39cf6e0
    *(bytes<0>*)<sym> = t679;

    // 0x140f54d43: add ecx, ecx
    *(bytes<0>*)<sym> = t680;

    // 0x140f54d45: lea r14d, [r10 + 0x79cf6e0]
    *(bytes<0>*)<sym> = t681;

    // 0x140f54d4c: and r14d, ebx
    *(bytes<0>*)<sym> = t682;

    // 0x140f54d4f: neg ecx
    *(bytes<0>*)<sym> = t683;

    // 0x140f54d51: add ecx, r10d
    *(bytes<0>*)<sym> = t684;

    // 0x140f54d54: add ecx, 0x79cf6e0
    *(bytes<0>*)<sym> = t685;

    // 0x140f54d5a: and ecx, ebx
    *(bytes<0>*)<sym> = t686;

    // 0x140f54d63: mov edi, esi
    *(bytes<0>*)<sym> = t687;

    // 0x140f54d65: and edi, ebx
    *(bytes<0>*)<sym> = t688;

    // 0x140f54d71: and r9d, 0x6841e93
    *(bytes<0>*)<sym> = t689;

    // 0x140f54d7b: cmp ecx, r14d
    *(bytes<0>*)<sym> = t690;

    // 0x140f54d82: cmp r14d, r11d
    *(bytes<0>*)<sym> = t691;

    // 0x140f54d85: adc esi, 0x3420f49
    *(bytes<0>*)<sym> = t692;

    // 0x140f54d8e: sub r11d, r9d
    *(bytes<0>*)<sym> = t693;

    // 0x140f54d91: sub r11d, r10d
    *(bytes<0>*)<sym> = t694;

    // 0x140f54d9e: and r14d, ebx
    *(bytes<0>*)<sym> = t695;

    // 0x140f54da1: and esi, ebx
    *(bytes<0>*)<sym> = t696;

    // 0x140f54db1: and ebx, 0x3ea
    *(bytes<0>*)<sym> = t697;

    // 0x140f54db7: add r9d, r10d
    *(bytes<0>*)<sym> = t698;

    // 0x140f54dba: neg r9d
    *(bytes<0>*)<sym> = t699;

    // 0x140f54dc0: test r9d, 0x7ffffff
    *(bytes<0>*)<sym> = t700;

    // 0x140f54dcb: and r15d, r10d
    *(bytes<0>*)<sym> = t701;

    // 0x140f54dd1: cmp r14d, esi
    *(bytes<0>*)<sym> = t702;

    // 0x140f54dd8: or r9d, r15d
    *(bytes<0>*)<sym> = t703;

    // 0x140f54ddb: or r9d, ebx
    *(bytes<0>*)<sym> = t704;

    // 0x140f54dde: cmp esi, edi
    *(bytes<0>*)<sym> = t705;

    // 0x140f54de5: sub r11d, r9d
    *(bytes<0>*)<sym> = t706;

    // 0x140f54df5: add r11d, 0x3f5
    *(bytes<0>*)<sym> = t707;

    // 0x140f54e6f: mov qword ptr [rbp - 0x130], r13
    *(uint8_t*)0x7fff001fed07 = t708;
    *(uint8_t*)0x7fff001fed06 = t709;
    *(uint8_t*)0x7fff001fed05 = t710;
    *(uint8_t*)0x7fff001fed04 = t711;
    *(uint8_t*)0x7fff001fed03 = t712;
    *(uint8_t*)0x7fff001fed02 = t713;
    *(uint8_t*)0x7fff001fed01 = t714;
    *(uint64_t*)0x7fff001fed00 = v7719;

    // 0x140f54e98: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v7760;

    // 0x140f54eb7: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v7793;

    // 0x140f54ed8: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v7856;

    // 0x140f54ee2: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v7869;

    // 0x140f54eea: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v7887;

    // 0x140f54ef7: mov ecx, r15d
    *(bytes<0>*)<sym> = t715;

    // 0x140f54efa: and ecx, r12d
    *(bytes<0>*)<sym> = t716;

    // 0x140f54f02: mov eax, r15d
    *(bytes<0>*)<sym> = t715;

    // 0x140f54f05: and eax, esi
    *(bytes<0>*)<sym> = t717;

    // 0x140f54f07: add eax, eax
    *(bytes<0>*)<sym> = t718;

    // 0x140f54f09: add esi, r15d
    *(bytes<0>*)<sym> = t719;

    // 0x140f54f0c: and esi, r12d
    *(bytes<0>*)<sym> = t720;

    // 0x140f54f0f: neg eax
    *(bytes<0>*)<sym> = t721;

    // 0x140f54f11: lea edi, [r15 + rax]
    *(bytes<0>*)<sym> = t722;

    // 0x140f54f15: add edi, 0x212da
    *(bytes<0>*)<sym> = t723;

    // 0x140f54f1b: and edi, r12d
    *(bytes<0>*)<sym> = t724;

    // 0x140f54f25: mov r13d, r10d
    *(bytes<0>*)<sym> = t725;

    // 0x140f54f28: and r13d, r12d
    *(bytes<0>*)<sym> = t726;

    // 0x140f54f32: and eax, 0x58fc0
    *(bytes<0>*)<sym> = t727;

    // 0x140f54f3a: cmp edi, esi
    *(bytes<0>*)<sym> = t728;

    // 0x140f54f40: cmp esi, ecx
    *(bytes<0>*)<sym> = t729;

    // 0x140f54f42: adc r10d, 0x2c7e0
    *(bytes<0>*)<sym> = t730;

    // 0x140f54f4c: sub ecx, eax
    *(bytes<0>*)<sym> = t731;

    // 0x140f54f4e: sub ecx, r8d
    *(bytes<0>*)<sym> = t732;

    // 0x140f54f5a: and edx, r12d
    *(bytes<0>*)<sym> = t733;

    // 0x140f54f64: mov r14d, r11d
    *(bytes<0>*)<sym> = t734;

    // 0x140f54f67: and r14d, r12d
    *(bytes<0>*)<sym> = t735;

    // 0x140f54f71: and esi, 0x1c987a
    *(bytes<0>*)<sym> = t736;

    // 0x140f54f77: and r10d, r12d
    *(bytes<0>*)<sym> = t737;

    // 0x140f54f7d: cmp edx, r10d
    *(bytes<0>*)<sym> = t738;

    // 0x140f54f86: or eax, r8d
    *(bytes<0>*)<sym> = t739;

    // 0x140f54f8c: mov eax, ecx
    *(bytes<0>*)<sym> = t740;

    // 0x140f54f8e: and eax, r8d
    *(bytes<0>*)<sym> = t741;

    // 0x140f54f91: or eax, r12d
    *(bytes<0>*)<sym> = t742;

    // 0x140f54f94: cmp r10d, r13d
    *(bytes<0>*)<sym> = t743;

    // 0x140f54f97: adc r11d, 0x1e4c3d
    *(bytes<0>*)<sym> = t744;

    // 0x140f54fa1: sub edx, esi
    *(bytes<0>*)<sym> = t745;

    // 0x140f54fa3: sub edx, eax
    *(bytes<0>*)<sym> = t746;

    // 0x140f54fc3: xor edx, dword ptr [rbp - 0x38]
    *(bytes<0>*)<sym> = t747;

    // 0x140f54fd5: and r10d, edx
    *(bytes<0>*)<sym> = t748;

    // 0x140f54fd8: and r11d, edx
    *(bytes<0>*)<sym> = t749;

    // 0x140f54fdb: cmp r14d, r11d
    *(bytes<0>*)<sym> = t750;

    // 0x140f54fea: or eax, esi
    *(bytes<0>*)<sym> = t751;

    // 0x140f54fec: neg eax
    *(bytes<0>*)<sym> = t752;

    // 0x140f54fee: test eax, 0x1fffff
    *(bytes<0>*)<sym> = t753;

    // 0x140f54ff9: cmp r10d, r11d
    *(bytes<0>*)<sym> = t754;

    // 0x140f55003: movzx eax, cl
    *(bytes<0>*)<sym> = t755;
    *(bytes<0>*)<sym> = t756;

    // 0x140f55012: mov qword ptr [rbp - 0xa8], rdi
    *(uint8_t*)0x7fff001fed8f = t757;
    *(uint8_t*)0x7fff001fed8e = t758;
    *(uint8_t*)0x7fff001fed8d = t759;
    *(uint8_t*)0x7fff001fed8c = t760;
    *(uint8_t*)0x7fff001fed8b = t761;
    *(uint8_t*)0x7fff001fed8a = t762;
    *(uint8_t*)0x7fff001fed89 = t763;
    *(uint64_t*)0x7fff001fed88 = v8411;

    // 0x140f5506d: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x7f;
    *(uint8_t*)0x7fff001feddc = 0xff;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x1f;
    *(uint8_t*)0x7fff001fedd9 = 0xf0;
    *(uint64_t*)0x7fff001fedd8 = v8523;

    // 0x140f55098: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t764;
    *(uint8_t*)0x7fff001fedae = t765;
    *(uint8_t*)0x7fff001fedad = t766;
    *(uint8_t*)0x7fff001fedac = t767;
    *(uint8_t*)0x7fff001fedab = t768;
    *(uint8_t*)0x7fff001fedaa = t769;
    *(uint8_t*)0x7fff001feda9 = t770;
    *(uint64_t*)0x7fff001feda8 = v8583;

    // 0x140f550b0: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v8560;

    // 0x140f550b7: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t771;
    *(uint8_t*)0x7fff001fedc6 = t772;
    *(uint8_t*)0x7fff001fedc5 = t773;
    *(uint8_t*)0x7fff001fedc4 = t774;
    *(uint8_t*)0x7fff001fedc3 = t775;
    *(uint8_t*)0x7fff001fedc2 = t776;
    *(uint8_t*)0x7fff001fedc1 = t777;
    *(uint64_t*)0x7fff001fedc0 = v8629;

    // 0x140f550fa: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v8690;

    // 0x140f55124: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = t778;
    *(uint8_t*)0x7fff001fee26 = t779;
    *(uint8_t*)0x7fff001fee25 = t780;
    *(uint8_t*)0x7fff001fee24 = t781;
    *(uint8_t*)0x7fff001fee23 = t782;
    *(uint8_t*)0x7fff001fee22 = t783;
    *(uint8_t*)0x7fff001fee21 = t784;
    *(uint64_t*)0x7fff001fee20 = v8747;

    // 0x140f55187: mov qword ptr [rbp - 0xc0], r11
    *(uint8_t*)0x7fff001fed77 = t785;
    *(uint8_t*)0x7fff001fed76 = t786;
    *(uint8_t*)0x7fff001fed75 = t787;
    *(uint8_t*)0x7fff001fed74 = t788;
    *(uint8_t*)0x7fff001fed73 = t789;
    *(uint8_t*)0x7fff001fed72 = t790;
    *(uint8_t*)0x7fff001fed71 = t791;
    *(uint64_t*)0x7fff001fed70 = v8866;

    // 0x140f551b6: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = t792;
    *(uint8_t*)0x7fff001fed66 = t793;
    *(uint8_t*)0x7fff001fed65 = t794;
    *(uint8_t*)0x7fff001fed64 = t795;
    *(uint8_t*)0x7fff001fed63 = t796;
    *(uint8_t*)0x7fff001fed62 = t797;
    *(uint8_t*)0x7fff001fed61 = t798;
    *(uint64_t*)0x7fff001fed60 = v8917;

    // 0x140f551bd: mov edi, edx
    *(bytes<0>*)<sym> = t799;

    // 0x140f551c4: and edi, esi
    *(bytes<0>*)<sym> = t800;

    // 0x140f551c6: lea ecx, [r14 + rdx]
    *(bytes<0>*)<sym> = t801;

    // 0x140f551ca: and ecx, esi
    *(bytes<0>*)<sym> = t802;

    // 0x140f551da: mov ebx, r9d
    *(bytes<0>*)<sym> = t803;

    // 0x140f551dd: and ebx, esi
    *(bytes<0>*)<sym> = t804;

    // 0x140f551e7: cmp edi, ecx
    *(bytes<0>*)<sym> = t805;

    // 0x140f551ed: add r8d, esi
    *(bytes<0>*)<sym> = t806;

    // 0x140f551f0: add r9d, r8d
    *(bytes<0>*)<sym> = t807;

    // 0x140f551fd: and r11d, r15d
    *(bytes<0>*)<sym> = t808;

    // 0x140f5520e: mov r9d, r10d
    *(bytes<0>*)<sym> = t809;

    // 0x140f55211: and r9d, r15d
    *(bytes<0>*)<sym> = t810;

    // 0x140f55216: cmp ebx, r11d
    *(bytes<0>*)<sym> = t811;

    // 0x140f5521f: test r8d, 0x1fffff
    *(bytes<0>*)<sym> = t812;

    // 0x140f55229: mov r8d, ebx
    *(bytes<0>*)<sym> = t813;

    // 0x140f5522c: and r8d, esi
    *(bytes<0>*)<sym> = t814;

    // 0x140f5522f: or r8d, edi
    *(bytes<0>*)<sym> = t815;

    // 0x140f55232: add r8d, r12d
    *(bytes<0>*)<sym> = t816;

    // 0x140f55235: add r10d, r8d
    *(bytes<0>*)<sym> = t817;

    // 0x140f5525a: xor r10d, edx
    *(bytes<0>*)<sym> = t818;

    // 0x140f5525d: and r11d, r15d
    *(bytes<0>*)<sym> = t819;

    // 0x140f55260: cmp r9d, r11d
    *(bytes<0>*)<sym> = t820;

    // 0x140f5526c: test r8d, 0x1fffff
    *(bytes<0>*)<sym> = t821;

    // 0x140f5527e: movzx edx, bl
    *(bytes<0>*)<sym> = t822;
    *(bytes<0>*)<sym> = t823;

    // 0x140f552ac: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = t824;
    *(uint8_t*)0x7fff001feda6 = t825;
    *(uint8_t*)0x7fff001feda5 = t826;
    *(uint8_t*)0x7fff001feda4 = t827;
    *(uint8_t*)0x7fff001feda3 = t828;
    *(uint8_t*)0x7fff001feda2 = t829;
    *(uint8_t*)0x7fff001feda1 = t830;
    *(uint64_t*)0x7fff001feda0 = v9309;

    // 0x140f552d1: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v9339;

    // 0x140f5531f: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v9428;

    // 0x140f55348: cmp edx, ecx
    *(bytes<0>*)<sym> = 0xfff91d85;

    // 0x140f55357: cmp eax, edx
    *(bytes<0>*)<sym> = 0x1;

    // 0x140f55387: test r8d, 0x1fffff
    *(bytes<0>*)<sym> = 0x67770;

    // 0x140f553a2: cmp eax, r11d
    *(bytes<0>*)<sym> = 0xffe67770;

    // 0x140f553ab: cmp r14d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140f553eb: test r8d, 0x1fffff
    *(bytes<0>*)<sym> = 0xf9107;

    // 0x140f553f7: cmp eax, 0x3f
    *(bytes<0>*)<sym> = 0xf9107;

    // 0x140f55403: test esi, 0x1fffc1
    *(bytes<0>*)<sym> = 0x106ec0;

    // 0x140f5540f: cmp r11d, eax
    *(bytes<0>*)<sym> = 0xfff06ec0;

    // 0x140f55473: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t831;
    *(uint8_t*)0x7fff001fed96 = t832;
    *(uint8_t*)0x7fff001fed95 = t833;
    *(uint8_t*)0x7fff001fed94 = t834;
    *(uint8_t*)0x7fff001fed93 = t835;
    *(uint8_t*)0x7fff001fed92 = t836;
    *(uint8_t*)0x7fff001fed91 = t837;
    *(uint64_t*)0x7fff001fed90 = v9940;

    // 0x140f554d9: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x7f;
    *(uint8_t*)0x7fff001fedec = 0xff;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x1f;
    *(uint8_t*)0x7fff001fede9 = 0xf0;
    *(uint64_t*)0x7fff001fede8 = v10055;

    // 0x140f555c2: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t838;
    *(uint8_t*)0x7fff001fed3e = t839;
    *(uint8_t*)0x7fff001fed3d = t840;
    *(uint8_t*)0x7fff001fed3c = t841;
    *(uint8_t*)0x7fff001fed3b = t842;
    *(uint8_t*)0x7fff001fed3a = t843;
    *(uint8_t*)0x7fff001fed39 = t844;
    *(uint64_t*)0x7fff001fed38 = v10329;

    // 0x140f55605: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = t845;
    *(uint8_t*)0x7fff001fee26 = t846;
    *(uint8_t*)0x7fff001fee25 = t847;
    *(uint8_t*)0x7fff001fee24 = t848;
    *(uint8_t*)0x7fff001fee23 = t849;
    *(uint8_t*)0x7fff001fee22 = t850;
    *(uint8_t*)0x7fff001fee21 = t851;
    *(uint64_t*)0x7fff001fee20 = v10393;

    // 0x140f55661: mov edi, dword ptr [rbp - 0xfc]
    *(bytes<0>*)<sym> = t628;

    // 0x140f5567a: movzx edi, bl
    *(bytes<0>*)<sym> = t852;
    *(bytes<0>*)<sym> = t853;

    // 0x140f55699: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v10581;

    // 0x140f556b1: mov r14d, r10d
    *(bytes<0>*)<sym> = t854;

    // 0x140f556b4: and r14d, r9d
    *(bytes<0>*)<sym> = t855;

    // 0x140f556bd: mov edi, r10d
    *(bytes<0>*)<sym> = t854;

    // 0x140f556c0: and edi, r12d
    *(bytes<0>*)<sym> = t856;

    // 0x140f556c3: add edi, edi
    *(bytes<0>*)<sym> = t857;

    // 0x140f556c5: add r12d, r10d
    *(bytes<0>*)<sym> = t858;

    // 0x140f556c8: and r12d, r9d
    *(bytes<0>*)<sym> = t859;

    // 0x140f556cb: neg edi
    *(bytes<0>*)<sym> = t860;

    // 0x140f556cd: add edi, r10d
    *(bytes<0>*)<sym> = t861;

    // 0x140f556d0: add edi, 0x723264
    *(bytes<0>*)<sym> = t862;

    // 0x140f556d6: and edi, r9d
    *(bytes<0>*)<sym> = t863;

    // 0x140f556e0: mov ebx, r8d
    *(bytes<0>*)<sym> = t864;

    // 0x140f556e3: and ebx, r9d
    *(bytes<0>*)<sym> = t865;

    // 0x140f556ea: and r10d, 0x6486e0
    *(bytes<0>*)<sym> = t866;

    // 0x140f556f4: cmp edi, r12d
    *(bytes<0>*)<sym> = t867;

    // 0x140f55713: mov qword ptr [r13 + rsi], rax
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x0;
    *(uint8_t*)0x7fff001ff00b = 0x0;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0x0;
    *(uint64_t*)0x7fff001ff008 = v10753;

    // 0x140f55718: cmp r12d, r14d
    *(bytes<0>*)<sym> = t868;

    // 0x140f5571b: adc r8d, 0xffb24370
    *(bytes<0>*)<sym> = t869;

    // 0x140f55725: sub r14d, r10d
    *(bytes<0>*)<sym> = t870;

    // 0x140f55728: sub r14d, r11d
    *(bytes<0>*)<sym> = t871;

    // 0x140f55735: and r12d, r9d
    *(bytes<0>*)<sym> = t872;

    // 0x140f55738: and r8d, r9d
    *(bytes<0>*)<sym> = t873;

    // 0x140f5574d: and eax, 0x1ca2d
    *(bytes<0>*)<sym> = t874;

    // 0x140f55755: cmp r12d, r8d
    *(bytes<0>*)<sym> = t875;

    // 0x140f5575c: or r10d, r11d
    *(bytes<0>*)<sym> = t876;

    // 0x140f5575f: neg r10d
    *(bytes<0>*)<sym> = t877;

    // 0x140f55765: test r10d, 0xffffff
    *(bytes<0>*)<sym> = t878;

    // 0x140f55770: and r14d, r11d
    *(bytes<0>*)<sym> = t879;

    // 0x140f55773: or r14d, r13d
    *(bytes<0>*)<sym> = t880;

    // 0x140f55776: add r14d, eax
    *(bytes<0>*)<sym> = t881;

    // 0x140f55779: cmp r8d, ebx
    *(bytes<0>*)<sym> = t882;

    // 0x140f5578a: mov qword ptr [r12], r11
    *(uint8_t*)0x7fff001fee47 = t883;
    *(uint8_t*)0x7fff001fee46 = t884;
    *(uint8_t*)0x7fff001fee45 = t885;
    *(uint8_t*)0x7fff001fee44 = t886;
    *(uint8_t*)0x7fff001fee43 = t887;
    *(uint8_t*)0x7fff001fee42 = t888;
    *(uint8_t*)0x7fff001fee41 = t889;
    *(uint64_t*)0x7fff001fee40 = v10946;

    // 0x140f55795: mov qword ptr [r12 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t890;
    *(uint8_t*)0x7fff001fee4e = t891;
    *(uint8_t*)0x7fff001fee4d = t892;
    *(uint8_t*)0x7fff001fee4c = t893;
    *(uint8_t*)0x7fff001fee4b = t894;
    *(uint8_t*)0x7fff001fee4a = t895;
    *(uint8_t*)0x7fff001fee49 = t896;
    *(uint64_t*)0x7fff001fee48 = v10959;

    // 0x140f5579e: mov qword ptr [r12 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x7f;
    *(uint8_t*)0x7fff001fee74 = 0xff;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x1f;
    *(uint8_t*)0x7fff001fee71 = 0xf0;
    *(uint64_t*)0x7fff001fee70 = v10972;

    // 0x140f557aa: mov qword ptr [r12 + 0x48], rax
    *(uint8_t*)0x7fff001fee8f = t897;
    *(uint8_t*)0x7fff001fee8e = t898;
    *(uint8_t*)0x7fff001fee8d = t899;
    *(uint8_t*)0x7fff001fee8c = t900;
    *(uint8_t*)0x7fff001fee8b = t901;
    *(uint8_t*)0x7fff001fee8a = t902;
    *(uint8_t*)0x7fff001fee89 = t903;
    *(uint64_t*)0x7fff001fee88 = v10985;

    // 0x140f557b6: mov qword ptr [r12 + 0x50], rax
    *(uint8_t*)0x7fff001fee97 = t904;
    *(uint8_t*)0x7fff001fee96 = t905;
    *(uint8_t*)0x7fff001fee95 = t906;
    *(uint8_t*)0x7fff001fee94 = t907;
    *(uint8_t*)0x7fff001fee93 = t908;
    *(uint8_t*)0x7fff001fee92 = t909;
    *(uint8_t*)0x7fff001fee91 = t910;
    *(uint64_t*)0x7fff001fee90 = v10998;

    // 0x140f557bf: mov qword ptr [r12 + 0x88], rax
    *(uint8_t*)0x7fff001feecf = t911;
    *(uint8_t*)0x7fff001feece = t912;
    *(uint8_t*)0x7fff001feecd = t913;
    *(uint8_t*)0x7fff001feecc = t914;
    *(uint8_t*)0x7fff001feecb = t915;
    *(uint8_t*)0x7fff001feeca = t916;
    *(uint8_t*)0x7fff001feec9 = t917;
    *(uint64_t*)0x7fff001feec8 = v11011;

    // 0x140f557ce: mov qword ptr [r12 + 0xa8], rax
    *(uint8_t*)0x7fff001feeef = t918;
    *(uint8_t*)0x7fff001feeee = t919;
    *(uint8_t*)0x7fff001feeed = t920;
    *(uint8_t*)0x7fff001feeec = t921;
    *(uint8_t*)0x7fff001feeeb = t922;
    *(uint8_t*)0x7fff001feeea = t923;
    *(uint8_t*)0x7fff001feee9 = t924;
    *(uint64_t*)0x7fff001feee8 = v11024;

    // 0x140f557dd: mov qword ptr [r12 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t925;
    *(uint8_t*)0x7fff001fef2e = t926;
    *(uint8_t*)0x7fff001fef2d = t927;
    *(uint8_t*)0x7fff001fef2c = t928;
    *(uint8_t*)0x7fff001fef2b = t929;
    *(uint8_t*)0x7fff001fef2a = t930;
    *(uint8_t*)0x7fff001fef29 = t931;
    *(uint64_t*)0x7fff001fef28 = v11037;

    // 0x140f557e9: mov qword ptr [r12 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x7f;
    *(uint8_t*)0x7fff001fef34 = 0xff;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x1f;
    *(uint8_t*)0x7fff001fef31 = 0xf0;
    *(uint64_t*)0x7fff001fef30 = v11050;

    // 0x140f557f1: mov qword ptr [r12 + 0x100], r15
    *(uint8_t*)0x7fff001fef47 = t932;
    *(uint8_t*)0x7fff001fef46 = t933;
    *(uint8_t*)0x7fff001fef45 = t934;
    *(uint8_t*)0x7fff001fef44 = t935;
    *(uint8_t*)0x7fff001fef43 = t936;
    *(uint8_t*)0x7fff001fef42 = t937;
    *(uint8_t*)0x7fff001fef41 = t938;
    *(uint64_t*)0x7fff001fef40 = v10256;

    // 0x140f557f9: mov qword ptr [r12 + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t939;
    *(uint8_t*)0x7fff001fef66 = t940;
    *(uint8_t*)0x7fff001fef65 = t941;
    *(uint8_t*)0x7fff001fef64 = t942;
    *(uint8_t*)0x7fff001fef63 = t943;
    *(uint8_t*)0x7fff001fef62 = t944;
    *(uint8_t*)0x7fff001fef61 = t945;
    *(uint64_t*)0x7fff001fef60 = v10303;

    // 0x140f55808: mov qword ptr [r12 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t946;
    *(uint8_t*)0x7fff001fef96 = t947;
    *(uint8_t*)0x7fff001fef95 = t948;
    *(uint8_t*)0x7fff001fef94 = t949;
    *(uint8_t*)0x7fff001fef93 = t950;
    *(uint8_t*)0x7fff001fef92 = t951;
    *(uint8_t*)0x7fff001fef91 = t952;
    *(uint64_t*)0x7fff001fef90 = v11085;

    // 0x140f55814: mov qword ptr [r12 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t953;
    *(uint8_t*)0x7fff001fef9e = t954;
    *(uint8_t*)0x7fff001fef9d = t955;
    *(uint8_t*)0x7fff001fef9c = t956;
    *(uint8_t*)0x7fff001fef9b = t957;
    *(uint8_t*)0x7fff001fef9a = t958;
    *(uint8_t*)0x7fff001fef99 = t959;
    *(uint64_t*)0x7fff001fef98 = v11098;

    // 0x140f5581c: mov qword ptr [r12 + 0x168], rdx
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = v10600;

    // 0x140f55828: mov qword ptr [r12 + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v11122;

    // 0x140f55835: sub r9d, r14d
    *(bytes<0>*)<sym> = t960;

    // 0x140f55845: add r9d, 0xffffe516
    *(bytes<0>*)<sym> = t961;

    // 0x140f558ec: mov qword ptr [r12 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t962;
    *(uint8_t*)0x7fff001fefb6 = t963;
    *(uint8_t*)0x7fff001fefb5 = t964;
    *(uint8_t*)0x7fff001fefb4 = t965;
    *(uint8_t*)0x7fff001fefb3 = t966;
    *(uint8_t*)0x7fff001fefb2 = t967;
    *(uint8_t*)0x7fff001fefb1 = t968;
    *(uint64_t*)0x7fff001fefb0 = v11371;

    // 0x140f55952: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0xd3;
    *(uint8_t*)0x7fff001fefde = 0x6;
    *(uint8_t*)0x7fff001fefdd = 0x67;
    *(uint8_t*)0x7fff001fefdc = 0xba;
    *(uint8_t*)0x7fff001fefdb = 0x1e;
    *(uint8_t*)0x7fff001fefda = 0xa5;
    *(uint8_t*)0x7fff001fefd9 = 0x5c;
    *(uint64_t*)0x7fff001fefd8 = v11480;

    // 0x140f55992: mov qword ptr [r12 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = t969;
    *(uint8_t*)0x7fff001fefe6 = t970;
    *(uint8_t*)0x7fff001fefe5 = t971;
    *(uint8_t*)0x7fff001fefe4 = t972;
    *(uint8_t*)0x7fff001fefe3 = t973;
    *(uint8_t*)0x7fff001fefe2 = t974;
    *(uint8_t*)0x7fff001fefe1 = t975;
    *(uint64_t*)0x7fff001fefe0 = v11545;

    // 0x14038fe6c: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x38;
    *(uint8_t*)0x7fff001fee39 = 0xfe;
    *(uint64_t*)0x7fff001fee38 = 0x14038fe71;

    // 0x14038fe79: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x38;
    *(uint8_t*)0x7fff001feff9 = 0xfe;
    *(uint64_t*)0x7fff001feff8 = 0x14038fe7d;

    // 0x1196: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff060 = 0x80;
```
