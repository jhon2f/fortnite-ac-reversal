# Devirtualized pseudocode — chain driver_14038fe7d

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14038fe7d` |
| seed | `0x56d8ee9311a1b9fe` |
| insns_emulated | `4154` |
| expected_insns | `1687` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xaa0b04e153f5631c` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1571 |
| raw mem_writes | 6559 |
| stmts after lifting | 3454 |
| constant-only writes before fold | 1666 |
| constant-only writes after fold  | 1666 |
| byte-stores coalesced | 172 |
| stmts killed by DCE | 963 |
| CSE duplicate RHS avoided | 117 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.76 |

## Final register state (meta.final_regs)

```
   rax = 0x92ad6d3a9841b30
   rcx = 0x541e3ac05b34ba6e
   rdx = 0xaa0b04e153f55088
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefb8
   rip = 0xaa0b04e153f5631e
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
   t44 = (v4808 - v4767)
   t45 = (v4824 + v4816)
   t46 = (v4788 * v4722)
   t47 = (v4826 + v4834)
   t48 = (v4767 + v4753)
   t49 = (v4987 * v4838)
   t50 = (v4995 - v4971)
   t51 = (v5007 + v4999)
   t52 = (v5193 ^ v5189)
   t53 = (v5195 * v5189)
   t54 = (v5206 >> 0x3c)
   t55 = (v5215 >> 0x20)
   t56 = (v5217 >> (zext<64>(extract<7:0>(v5208)) & 0x3f))
   t57 = (v5224 ^ v5202)
   t58 = (v5254 * v5189)
   t59 = (v5269 ^ v5267)
   t60 = (v5273 * v5267)
   t61 = (v5284 >> 0x3c)
   t62 = (v5293 >> 0x20)
   t63 = (v5295 >> (zext<64>(extract<7:0>(v5286)) & 0x3f))
   t64 = (v5311 ^ v5309)
   t65 = (v5313 * v5309)
   t66 = (v5324 >> 0x3c)
   t67 = (v5333 >> 0x20)
   t68 = (v5335 >> (zext<64>(extract<7:0>(v5326)) & 0x3f))
   t69 = (v5302 ^ v5280)
   t70 = (v5349 * v5267)
   t71 = (v5342 ^ v5320)
   t72 = (v5360 * v5309)
   t73 = (v5265 ^ v5356)
   t74 = (v5389 + v5371)
   t75 = (v5367 ^ v5356)
   t76 = (v5406 ^ v5399)
   t77 = concat(0x0, ((v5420 == 0) ? 0x1 : 0x0))
   t78 = (v5437 ^ v5435)
   t79 = (v5439 * v5435)
   t80 = (v5450 >> 0x3c)
   t81 = (v5459 >> 0x20)
   t82 = (v5461 >> (zext<64>(extract<7:0>(v5452)) & 0x3f))
   t83 = (v5468 ^ v5446)
   t84 = (v5475 * v5435)
   t85 = (v5482 ^ v5356)
   t86 = (v5493 ^ v5486)
   t87 = concat(0x0, ((v5507 == 0) ? 0x1 : 0x0))
   t88 = (v5502 | v5415)
   t89 = concat(0x0, ((v5534 == 1) ? 0x1 : 0x0))
   t90 = (v5540 ^ v5538)
   t91 = (v5542 * v5538)
   t92 = (v5553 >> 0x3c)
   t93 = (v5562 >> 0x20)
   t94 = (v5564 >> (zext<64>(extract<7:0>(v5555)) & 0x3f))
   t95 = (v5571 ^ v5549)
   t96 = (v5578 * v5538)
   t97 = (v5585 ^ v5356)
   t98 = concat(0x0, ((v5611 == 0) ? 0x1 : 0x0))
   t99 = concat(0x0, ((v5611 == 1) ? 0x1 : 0x0))
  t100 = zext<?>(v5630)
  t101 = (v5391 * v5638)
  t102 = (v5981 - v5944)
  t103 = (v6112 - v6104)
  t104 = (v6122 + v6114)
  t105 = (v6259 - v6178)
  t106 = (v6530 - v6178)
  t107 = (v6552 ^ v6548)
  t108 = (v6554 * v6548)
  t109 = (v6565 >> 0x3c)
  t110 = (v6574 >> 0x20)
  t111 = (v6576 >> (zext<64>(extract<7:0>(v6567)) & 0x3f))
  t112 = (v6590 + v6540)
  t113 = (v6583 ^ v6561)
  t114 = (v6600 * v6548)
  t115 = (v6613 ^ v6611)
  t116 = (v6615 * v6611)
  t117 = (v6626 >> 0x3c)
  t118 = (v6635 >> 0x20)
  t119 = (v6637 >> (zext<64>(extract<7:0>(v6628)) & 0x3f))
  t120 = (v6644 ^ v6622)
  t121 = (v6651 * v6611)
  t122 = (v6723 - v6715)
  t123 = (v6607 ^ v6658)
  t124 = concat(0x0, ((v6765 == 1) ? 0x1 : 0x0))
  t125 = (v6550 ^ v6773)
  t126 = (v6777 * v6773)
  t127 = (v6788 >> 0x3c)
  t128 = (v6797 >> 0x20)
  t129 = (v6799 >> (zext<64>(extract<7:0>(v6790)) & 0x3f))
  t130 = (v6806 ^ v6784)
  t131 = (v6813 * v6773)
  t132 = (v6820 ^ v6658)
  t133 = concat(0xa2ddc89e8b78be, ((v6839 == 1) ? 0x1 : 0x0))
  t134 = (v6849 ^ v6847)
  t135 = (v6851 * v6847)
  t136 = (v6862 >> 0x3c)
  t137 = (v6871 >> 0x20)
  t138 = (v6873 >> (zext<64>(extract<7:0>(v6864)) & 0x3f))
  t139 = (v6880 ^ v6858)
  t140 = (v6887 * v6847)
  t141 = (v6894 ^ v6658)
  t142 = zext<?>(v6905)
  t143 = concat(extract<63:8>(v6906), (((v6839 == 1) ? 0x1 : 0x0) & ((v6765 == 1) ? 0x1 : 0x0)))
  t144 = concat(0x0, ((v6923 == 1) ? 0x1 : 0x0))
  t145 = concat(extract<63:8>(v6906), ((((v6839 == 1) ? 0x1 : 0x0) & ((v6765 == 1) ? 0x1 : 0x0)) & ((v6923 == 1) ? 0x1 : 0x0)))
  t146 = (v6940 ^ v6938)
  t147 = (v6942 * v6938)
  t148 = (v6953 >> 0x3c)
  t149 = (v6962 >> 0x20)
  t150 = (v6964 >> (zext<64>(extract<7:0>(v6955)) & 0x3f))
  t151 = zext<?>(v6979)
  t152 = zext<?>(v6982)
  t153 = (v6971 ^ v6949)
  t154 = (v6990 * v6938)
  t155 = (v6997 ^ v4431)
  t156 = (v7019 - v6178)
  t157 = (v7053 + v7045)
  t158 = (v6715 + v2792)
  t159 = (v7079 + v7071)
  t160 = (v7130 * v7132)
  t161 = (v7134 - v7138)
  t162 = (v7148 * v7140)
  t163 = (v7138 + v7150)
  t164 = (v7182 - v7154)
  t165 = zext<?>(v7200)
  t166 = zext<?>(v7203)
  t167 = zext<?>(v7211)
  t168 = zext<?>(v7214)
  t169 = zext<?>(v7222)
  t170 = zext<?>(v7231)
  t171 = zext<?>(v7234)
  t172 = zext<?>(v7242)
  t173 = zext<?>(v7251)
  t174 = zext<?>(v7260)
  t175 = zext<?>(v7269)
  t176 = (v7277 >> 0x1b)
  t177 = zext<?>(v7286)
  t178 = zext<?>(v7289)
  t179 = (v7297 >> 0x1a)
  t180 = zext<?>(v7308)
  t181 = concat(0x0, (((~(v7325) & ~(v7329)) == 1) ? 0x1 : 0x0))
  t182 = zext<?>(v7341)
  t183 = zext<?>(v7352)
  t184 = zext<?>(v7361)
  t185 = (v7362 << 0x1b)
  t186 = (v7270 | v7372)
  t187 = zext<?>(v7386)
  t188 = zext<?>(v7394)
  t189 = (v7404 >> 0x36)
  t190 = (v7402 >> 0x35)
  t191 = zext<?>(v7420)
  t192 = zext<?>(v7428)
  t193 = zext<?>(v7437)
  t194 = concat(0x0, ((v7458 == 1) ? 0x1 : 0x0))
  t195 = zext<?>(v7462)
  t196 = concat(0x0, (((~(v7479) & ~(v7483)) == 1) ? 0x1 : 0x0))
  t197 = zext<?>(v7487)
  t198 = zext<?>(v7495)
  t199 = concat(extract<63:16>(v7406), (extract<15:0>(v7406) + zext<?>(v7505)))
  t200 = zext<?>(v7519)
  t201 = (v7528 & v7379)
  t202 = zext<?>(v7537)
  t203 = (v7538 << 0x36)
  t204 = (v7530 - v7154)
  t205 = (v7553 + v7546)
  t206 = (v7621 - v7585)
  t207 = -(v7585)
  t208 = (v7647 + v7614)
  t209 = (v7140 - v7663)
  t210 = (v7781 + v7779)
  t211 = (v7783 + v7760)
  t212 = zext<?>(v7904)
  t213 = zext<?>(v7907)
  t214 = zext<?>(v7917)
  t215 = zext<?>(v7920)
  t216 = zext<?>(v7928)
  t217 = zext<?>(v7937)
  t218 = zext<?>(v7946)
  t219 = zext<?>(v7954)
  t220 = zext<?>(v7963)
  t221 = zext<?>(v7966)
  t222 = zext<?>(v7975)
  t223 = (v7983 >> 0x15)
  t224 = zext<?>(v7992)
  t225 = zext<?>(v7995)
  t226 = (v8003 >> 0x14)
  t227 = zext<?>(v8012)
  t228 = concat(0x0, (((~(v8029) & ~(v8033)) == 1) ? 0x1 : 0x0))
  t229 = zext<?>(v8045)
  t230 = zext<?>(v8056)
  t231 = zext<?>(v8065)
  t232 = (v8066 << 0x15)
  t233 = (v7976 | v8076)
  t234 = zext<?>(v8090)
  t235 = (v8098 >> 0x2a)
  t236 = zext<?>(v8107)
  t237 = zext<?>(v8110)
  t238 = (v8118 >> 0x29)
  t239 = zext<?>(v8127)
  t240 = zext<?>(v8135)
  t241 = concat(0x0, (((~(v8152) & ~(v8156)) == 1) ? 0x1 : 0x0))
  t242 = zext<?>(v8167)
  t243 = concat(0x0, ((v8173 == 1) ? 0x1 : 0x0))
  t244 = zext<?>(v8177)
  t245 = zext<?>(v8180)
  t246 = zext<?>(v8188)
  t247 = zext<?>(v8204)
  t248 = zext<?>(v8215)
  t249 = zext<?>(v8224)
  t250 = (v8225 << 0x2a)
  t251 = (v8083 & v8242)
  t252 = (v8244 | v8235)
  t253 = (v8258 >> 0x3f)
  t254 = zext<?>(v8267)
  t255 = (v8275 >> 0x3e)
  t256 = concat(extract<63:8>(v8277), (extract<7:0>(v8277) ^ extract<7:0>(v8267)))
  t257 = zext<?>(v8293)
  t258 = zext<?>(v8301)
  t259 = concat(0x1fff, (((~(v8311) & ~(v8315)) == 1) ? 0x1 : 0x0))
  t260 = concat(0x1fff, ((((~(v8311) & ~(v8315)) == 1) ? 0x1 : 0x0) ^ (extract<7:0>(v8277) ^ extract<7:0>(v8267))))
  t261 = concat(0x0, (((v8173 == 1) ? 0x1 : 0x0) & (((~(v8029) & ~(v8033)) == 1) ? 0x1 : 0x0)))
  t262 = concat(0x0, ((((~(v8152) & ~(v8156)) == 1) ? 0x1 : 0x0) | (((v8173 == 1) ? 0x1 : 0x0) & (((~(v8029) & ~(v8033)) == 1) ? 0x1 : 0x0))))
  t263 = zext<?>(v8340)
  t264 = zext<?>(v8348)
  t265 = concat(extract<63:8>(v8349), ((v8362 == 1) ? 0x1 : 0x0))
  t266 = concat(extract<63:8>(v8349), (((v8362 == 1) ? 0x1 : 0x0) & ((((~(v8152) & ~(v8156)) == 1) ? 0x1 : 0x0) | (((v8173 == 1) ? 0x1 : 0x0) & (((~(v8029) & ~(v8033)) == 1) ? 0x1 : 0x0)))))
  t267 = concat(0x0, (((~(v8375) & ~(v8379)) == 1) ? 0x1 : 0x0))
  t268 = concat(0x0, ((((~(v8375) & ~(v8379)) == 1) ? 0x1 : 0x0) | (((v8362 == 1) ? 0x1 : 0x0) & ((((~(v8152) & ~(v8156)) == 1) ? 0x1 : 0x0) | (((v8173 == 1) ? 0x1 : 0x0) & (((~(v8029) & ~(v8033)) == 1) ? 0x1 : 0x0))))))
  t269 = concat(0x0, (((((~(v8375) & ~(v8379)) == 1) ? 0x1 : 0x0) | (((v8362 == 1) ? 0x1 : 0x0) & ((((~(v8152) & ~(v8156)) == 1) ? 0x1 : 0x0) | (((v8173 == 1) ? 0x1 : 0x0) & (((~(v8029) & ~(v8033)) == 1) ? 0x1 : 0x0))))) ^ ((((~(v8311) & ~(v8315)) == 1) ? 0x1 : 0x0) ^ (extract<7:0>(v8277) ^ extract<7:0>(v8267)))))
  t270 = zext<?>(v8398)
  t271 = (v8399 << 0x3f)
  t272 = ((extract<0:0>((v8251 >> 0x3f)) == 0) ? v8251 : (v8251 & (v8251 - 0x8000000000000000)))
  t273 = (v8409 | v8401)
  t274 = (v8429 + v8411)
  t275 = (v8431 - v8439)
  t276 = (v8441 + v8449)
  t277 = (v7785 - v8439)
  t278 = (v8469 + v8439)
  t279 = (v8507 + v8499)
  t280 = concat(extract<63:8>(v8523), 0x26)
  t281 = concat(extract<63:8>(v8523), 0x27)
  t282 = (v8567 - v8569)
  t283 = (v8579 + v8569)
  t284 = (v8602 - v7781)
  t285 = (v8612 + v7781)
  t286 = (v8648 | v5613)
  t287 = (v8657 | v8650)
  t288 = (v8715 * v8467)
  t289 = (v8728 * v8722)
  t290 = (v8735 + v8670)
  t291 = (v8722 * v8666)
  t292 = (v8766 ^ v8762)
  t293 = (v8768 * v8762)
  t294 = (v8779 >> 0x3c)
  t295 = (v8788 >> 0x20)
  t296 = (v8790 >> (zext<64>(extract<7:0>(v8781)) & 0x3f))
  t297 = (v8797 ^ v8775)
  t298 = (v8813 ^ v8811)
  t299 = (v8815 * v8811)
  t300 = (v8826 >> 0x3c)
  t301 = (v8835 >> 0x20)
  t302 = (v8837 >> (zext<64>(extract<7:0>(v8828)) & 0x3f))
  t303 = (v8804 * v8762)
  t304 = (v8844 ^ v8822)
  t305 = (v8855 * v8811)
  t306 = (v8862 ^ v8851)
  t307 = (v8884 ^ v8866)
  t308 = (v8893 + v8886)
  t309 = (v8903 - v8764)
  t310 = (v8913 + v8764)
  t311 = zext<?>(v8936)
  t312 = zext<?>(v8941)
  t313 = zext<?>(v8949)
  t314 = zext<?>(v8952)
  t315 = (v8969 >> 0x15)
  t316 = zext<?>(v8978)
  t317 = zext<?>(v8981)
  t318 = concat(0x0, (((~(v9000) & ~(v9004)) == 1) ? 0x1 : 0x0))
  t319 = zext<?>(v9008)
  t320 = zext<?>(v9017)
  t321 = (v9018 << 0x15)
  t322 = (v8953 | v9028)
  t323 = zext<?>(v9042)
  t324 = (v9059 >> 0x2a)
  t325 = zext<?>(v9068)
  t326 = zext<?>(v9071)
  t327 = concat(0x0, (((~(v9088) & ~(v9092)) == 1) ? 0x1 : 0x0))
  t328 = concat(0x0, ((v9108 == 1) ? 0x1 : 0x0))
  t329 = zext<?>(v9112)
  t330 = zext<?>(v9115)
  t331 = zext<?>(v9123)
  t332 = zext<?>(v9131)
  t333 = zext<?>(v9140)
  t334 = (v9141 << 0x2a)
  t335 = (v9035 & v9158)
  t336 = (v9160 | v9151)
  t337 = (v8895 >> 0x3f)
  t338 = zext<?>(v9190)
  t339 = zext<?>(v9198)
  t340 = concat(extract<63:8>(v9183), (((~(v9208) & ~(v9212)) == 1) ? 0x1 : 0x0))
  t341 = concat(0x0, (((v9108 == 1) ? 0x1 : 0x0) & (((~(v9000) & ~(v9004)) == 1) ? 0x1 : 0x0)))
  t342 = concat(0x0, ((((~(v9088) & ~(v9092)) == 1) ? 0x1 : 0x0) | (((v9108 == 1) ? 0x1 : 0x0) & (((~(v9000) & ~(v9004)) == 1) ? 0x1 : 0x0))))
  t343 = concat(0x0, ((v9235 == 1) ? 0x1 : 0x0))
  t344 = concat(0x0, (((v9235 == 1) ? 0x1 : 0x0) & ((((~(v9088) & ~(v9092)) == 1) ? 0x1 : 0x0) | (((v9108 == 1) ? 0x1 : 0x0) & (((~(v9000) & ~(v9004)) == 1) ? 0x1 : 0x0)))))
  t345 = concat(0x0, ((((v9235 == 1) ? 0x1 : 0x0) & ((((~(v9088) & ~(v9092)) == 1) ? 0x1 : 0x0) | (((v9108 == 1) ? 0x1 : 0x0) & (((~(v9000) & ~(v9004)) == 1) ? 0x1 : 0x0)))) | (((~(v9208) & ~(v9212)) == 1) ? 0x1 : 0x0)))
  t346 = concat(0x0, (((((v9235 == 1) ? 0x1 : 0x0) & ((((~(v9088) & ~(v9092)) == 1) ? 0x1 : 0x0) | (((v9108 == 1) ? 0x1 : 0x0) & (((~(v9000) & ~(v9004)) == 1) ? 0x1 : 0x0)))) | (((~(v9208) & ~(v9212)) == 1) ? 0x1 : 0x0)) ^ extract<7:0>(v9183)))
  t347 = zext<?>(v9261)
  t348 = (v9262 << 0x3f)
  t349 = ((extract<0:0>((v9167 >> 0x3f)) == 0) ? v9167 : (v9167 & (v9167 - 0x8000000000000000)))
  t350 = (v9272 | v9264)
  t351 = (v9281 - v9274)
  t352 = (v9283 * v9291)
  t353 = (v9293 + v8747)
  t354 = (v9360 * v9362)
  t355 = (v9368 * v9364)
  t356 = (v9364 * v9374)
  t357 = (v9376 + v9362)
  t358 = (v9388 - v9362)
  t359 = (v9390 + v9347)
  t360 = (v9834 - v9836)
  t361 = (v9848 + v9832)
  t362 = (v9888 * v9890)
  t363 = (v9892 + v9418)
  t364 = (v10076 * v10078)
  t365 = (v10084 * v10080)
  t366 = (v10090 - v10078)
  t367 = (v10092 + v9339)
  t368 = (v10080 * v10108)
  t369 = (v10110 + v10078)
  t370 = (v10142 * v10078)
  t371 = (v10144 + v10134)
  t372 = (v10160 ^ v8866)
  t373 = (v10169 * v10162)
  t374 = (v10134 - v10078)
  t375 = (v10182 + v10176)
  t376 = (v10242 + v10234)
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
  t434 = (v11259 - v11251)
  t435 = (v11269 - v11243)
  t436 = (v11309 - v11285)
  t437 = (v11501 - v11499)
  t438 = (v11511 + v11503)
  t439 = (v11499 + v11392)
  t440 = (v11535 + v11533)
  t441 = (v11564 * v11207)
  t442 = (v11570 + v11566)
  t443 = (v11584 + v11592)
  t444 = (v11608 + v11600)
  t445 = (v11592 + v11622)
  t446 = (v11650 + v11642)
  t447 = (v11666 * v11664)
  t448 = (v11672 + v11664)
  t449 = (v11668 + v2961)
  t450 = (v11748 + v11740)
  t451 = (v11750 + v10946)
  t452 = (v11906 * v11904)
  t453 = (v11912 >> 0x20)
  t454 = (v11921 >> 0x3c)
  t455 = (v11914 >> (zext<64>(extract<7:0>(v11923)) & 0x3f))
  t456 = (v11930 ^ v11908)
  t457 = (v11937 * v11904)
  t458 = (v11944 ^ v11848)
  t459 = concat(extract<63:8>(v11842), 0x0)
  t460 = (v11959 * v11948)
  t461 = (v11965 ^ v11848)
  t462 = (v11967 ^ v11961)
  t463 = (v11981 * v11948)
  t464 = (v11987 - v11983)
  t465 = extract<63:56>(v2048)
  t466 = extract<55:48>(v2048)
  t467 = extract<47:40>(v2048)
  t468 = extract<39:32>(v2048)
  t469 = extract<31:24>(v2048)
  t470 = extract<23:16>(v2048)
  t471 = extract<15:8>(v2048)
  t472 = extract<63:56>(v2050)
  t473 = extract<55:48>(v2050)
  t474 = extract<47:40>(v2050)
  t475 = extract<39:32>(v2050)
  t476 = extract<31:24>(v2050)
  t477 = extract<23:16>(v2050)
  t478 = extract<15:8>(v2050)
  t479 = extract<63:56>(v2054)
  t480 = extract<55:48>(v2054)
  t481 = extract<47:40>(v2054)
  t482 = extract<39:32>(v2054)
  t483 = extract<31:24>(v2054)
  t484 = extract<23:16>(v2054)
  t485 = extract<15:8>(v2054)
  t486 = extract<63:56>(v2058)
  t487 = extract<55:48>(v2058)
  t488 = extract<47:40>(v2058)
  t489 = extract<39:32>(v2058)
  t490 = extract<31:24>(v2058)
  t491 = extract<23:16>(v2058)
  t492 = extract<15:8>(v2058)
  t493 = extract<63:56>(v2056)
  t494 = extract<55:48>(v2056)
  t495 = extract<47:40>(v2056)
  t496 = extract<39:32>(v2056)
  t497 = extract<31:24>(v2056)
  t498 = extract<23:16>(v2056)
  t499 = extract<15:8>(v2056)
  t500 = extract<63:56>(v2051)
  t501 = extract<55:48>(v2051)
  t502 = extract<47:40>(v2051)
  t503 = extract<39:32>(v2051)
  t504 = extract<31:24>(v2051)
  t505 = extract<23:16>(v2051)
  t506 = extract<15:8>(v2051)
  t507 = extract<63:56>(v2053)
  t508 = extract<55:48>(v2053)
  t509 = extract<47:40>(v2053)
  t510 = extract<39:32>(v2053)
  t511 = extract<31:24>(v2053)
  t512 = extract<23:16>(v2053)
  t513 = extract<15:8>(v2053)
  t514 = extract<63:56>(v2055)
  t515 = extract<55:48>(v2055)
  t516 = extract<47:40>(v2055)
  t517 = extract<39:32>(v2055)
  t518 = extract<31:24>(v2055)
  t519 = extract<23:16>(v2055)
  t520 = extract<15:8>(v2055)
  t521 = extract<63:56>(v2057)
  t522 = extract<55:48>(v2057)
  t523 = extract<47:40>(v2057)
  t524 = extract<39:32>(v2057)
  t525 = extract<31:24>(v2057)
  t526 = extract<23:16>(v2057)
  t527 = extract<15:8>(v2057)
  t528 = extract<63:56>(v2403)
  t529 = extract<55:48>(v2403)
  t530 = extract<47:40>(v2403)
  t531 = extract<39:32>(v2403)
  t532 = extract<31:24>(v2403)
  t533 = extract<23:16>(v2403)
  t534 = extract<15:8>(v2403)
  t535 = extract<63:56>(v2059)
  t536 = extract<55:48>(v2059)
  t537 = extract<47:40>(v2059)
  t538 = extract<39:32>(v2059)
  t539 = extract<31:24>(v2059)
  t540 = extract<23:16>(v2059)
  t541 = extract<15:8>(v2059)
  t542 = extract<63:56>(v2049)
  t543 = extract<55:48>(v2049)
  t544 = extract<47:40>(v2049)
  t545 = extract<39:32>(v2049)
  t546 = extract<31:24>(v2049)
  t547 = extract<23:16>(v2049)
  t548 = extract<15:8>(v2049)
  t549 = extract<63:56>(v2805)
  t550 = extract<55:48>(v2805)
  t551 = extract<47:40>(v2805)
  t552 = extract<39:32>(v2805)
  t553 = extract<31:24>(v2805)
  t554 = extract<23:16>(v2805)
  t555 = extract<15:8>(v2805)
  t556 = extract<63:56>(v2818)
  t557 = extract<55:48>(v2818)
  t558 = extract<47:40>(v2818)
  t559 = extract<39:32>(v2818)
  t560 = extract<31:24>(v2818)
  t561 = extract<23:16>(v2818)
  t562 = extract<15:8>(v2818)
  t563 = extract<63:56>(v2931)
  t564 = extract<55:48>(v2931)
  t565 = extract<47:40>(v2931)
  t566 = extract<39:32>(v2931)
  t567 = extract<31:24>(v2931)
  t568 = extract<23:16>(v2931)
  t569 = extract<15:8>(v2931)
  t570 = extract<63:56>(v2948)
  t571 = extract<55:48>(v2948)
  t572 = extract<47:40>(v2948)
  t573 = extract<39:32>(v2948)
  t574 = extract<31:24>(v2948)
  t575 = extract<23:16>(v2948)
  t576 = extract<15:8>(v2948)
  t577 = extract<63:56>(v2974)
  t578 = extract<55:48>(v2974)
  t579 = extract<47:40>(v2974)
  t580 = extract<39:32>(v2974)
  t581 = extract<31:24>(v2974)
  t582 = extract<23:16>(v2974)
  t583 = extract<15:8>(v2974)
  t584 = extract<63:56>(v3000)
  t585 = extract<55:48>(v3000)
  t586 = extract<47:40>(v3000)
  t587 = extract<39:32>(v3000)
  t588 = extract<31:24>(v3000)
  t589 = extract<23:16>(v3000)
  t590 = extract<15:8>(v3000)
  t591 = extract<63:56>(v3013)
  t592 = extract<55:48>(v3013)
  t593 = extract<47:40>(v3013)
  t594 = extract<39:32>(v3013)
  t595 = extract<31:24>(v3013)
  t596 = extract<23:16>(v3013)
  t597 = extract<15:8>(v3013)
  t598 = extract<63:56>(v3026)
  t599 = extract<55:48>(v3026)
  t600 = extract<47:40>(v3026)
  t601 = extract<39:32>(v3026)
  t602 = extract<31:24>(v3026)
  t603 = extract<23:16>(v3026)
  t604 = extract<15:8>(v3026)
  t605 = extract<63:56>(v3039)
  t606 = extract<55:48>(v3039)
  t607 = extract<47:40>(v3039)
  t608 = extract<39:32>(v3039)
  t609 = extract<31:24>(v3039)
  t610 = extract<23:16>(v3039)
  t611 = extract<15:8>(v3039)
  t612 = extract<63:56>(v3052)
  t613 = extract<55:48>(v3052)
  t614 = extract<47:40>(v3052)
  t615 = extract<39:32>(v3052)
  t616 = extract<31:24>(v3052)
  t617 = extract<23:16>(v3052)
  t618 = extract<15:8>(v3052)
  t619 = extract<63:56>(v3091)
  t620 = extract<55:48>(v3091)
  t621 = extract<47:40>(v3091)
  t622 = extract<39:32>(v3091)
  t623 = extract<31:24>(v3091)
  t624 = extract<23:16>(v3091)
  t625 = extract<15:8>(v3091)
  t626 = extract<63:56>(v4431)
  t627 = extract<55:48>(v4431)
  t628 = extract<47:40>(v4431)
  t629 = extract<39:32>(v4431)
  t630 = extract<31:24>(v4431)
  t631 = extract<23:16>(v4431)
  t632 = extract<15:8>(v4431)
  t633 = extract<31:0>(v4594)
  t634 = ((v4592 == 1) ? 0x1 : 0x0)
  t635 = (v4657 - v4664)
  t636 = ((v4679 == 1) ? 0x1 : 0x0)
  t637 = extract<31:0>(v4681)
  t638 = (v4596 & extract<31:0>(v4681))
  t639 = extract<63:56>(v4722)
  t640 = extract<55:48>(v4722)
  t641 = extract<47:40>(v4722)
  t642 = extract<39:32>(v4722)
  t643 = extract<31:24>(v4710)
  t644 = extract<23:16>(v4710)
  t645 = extract<15:8>(v4710)
  t646 = extract<63:56>(v5371)
  t647 = extract<55:48>(v5371)
  t648 = extract<47:40>(v5371)
  t649 = extract<39:32>(v5371)
  t650 = extract<31:24>(v5371)
  t651 = extract<23:16>(v5371)
  t652 = extract<15:8>(v5371)
  t653 = (v5589 - v5596)
  t654 = (extract<31:0>(v5628) & extract<31:0>(v5536))
  t655 = extract<63:56>(v5631)
  t656 = extract<55:48>(v5631)
  t657 = extract<47:40>(v5631)
  t658 = extract<39:32>(v5631)
  t659 = extract<31:24>(v5630)
  t660 = extract<23:16>(v5630)
  t661 = extract<15:8>(v5630)
  t662 = (v6750 - v6757)
  t663 = ((v6765 == 1) ? 0x1 : 0x0)
  t664 = (v6824 - v6831)
  t665 = ((v6839 == 1) ? 0x1 : 0x0)
  t666 = extract<31:0>(v6841)
  t667 = (v6898 - v6915)
  t668 = ((v6923 == 1) ? 0x1 : 0x0)
  t669 = ((((v6839 == 1) ? 0x1 : 0x0) & ((v6765 == 1) ? 0x1 : 0x0)) & ((v6923 == 1) ? 0x1 : 0x0))
  t670 = zext<?>(v6978)
  t671 = (v6979 | v4710)
  t672 = extract<63:56>(v7001)
  t673 = extract<55:48>(v7001)
  t674 = extract<47:40>(v7001)
  t675 = extract<39:32>(v7001)
  t676 = extract<31:24>(v7001)
  t677 = extract<23:16>(v7001)
  t678 = extract<15:8>(v7001)
  t679 = extract<63:56>(v7111)
  t680 = extract<55:48>(v7111)
  t681 = extract<47:40>(v7111)
  t682 = extract<39:32>(v7111)
  t683 = extract<31:24>(v7111)
  t684 = extract<23:16>(v7111)
  t685 = extract<15:8>(v7111)
  t686 = extract<31:0>(v7198)
  t687 = (v7200 & 0x7ffffff)
  t688 = (v7211 & 0x39cf6e0)
  t689 = (v7214 + v7214)
  t690 = extract<31:0>((0x79cf6e0 + v7198))
  t691 = (v7231 & 0x7ffffff)
  t692 = -(v7222)
  t693 = (v7242 + extract<31:0>(v7198))
  t694 = (v7251 + 0x79cf6e0)
  t695 = (v7260 & 0x7ffffff)
  t696 = extract<31:0>(v7279)
  t697 = (v7286 & 0x7ffffff)
  t698 = (extract<31:0>(v7301) & 0x6841e93)
  t699 = (v7269 - v7234)
  t700 = (v7234 - v7203)
  t701 = ((extract<31:0>(v7279) + 0x3420f49) + zext<?>(v7335))
  t702 = (v7341 - v7308)
  t703 = (v7352 - extract<31:0>(v7331))
  t704 = (v7361 & 0x7ffffff)
  t705 = (v7341 & 0x7ffffff)
  t706 = (extract<31:0>(v7413) & 0x3ea)
  t707 = (v7308 + extract<31:0>(v7331))
  t708 = -(v7428)
  t709 = (v7437 & 0x7ffffff)
  t710 = (extract<31:0>(v7460) & extract<31:0>(v7331))
  t711 = (v7386 - v7394)
  t712 = (extract<31:0>(v7485) | v7462)
  t713 = (v7487 | v7420)
  t714 = (v7394 - v7289)
  t715 = (extract<31:0>(v7511) - v7495)
  t716 = (v7519 + 0x3f5)
  t717 = extract<63:56>(v7719)
  t718 = extract<55:48>(v7719)
  t719 = extract<47:40>(v7719)
  t720 = extract<39:32>(v7719)
  t721 = extract<31:24>(v7719)
  t722 = extract<23:16>(v7719)
  t723 = extract<15:8>(v7719)
  t724 = extract<63:56>(v7887)
  t725 = extract<55:48>(v7887)
  t726 = extract<47:40>(v7887)
  t727 = extract<39:32>(v7887)
  t728 = extract<31:24>(v7887)
  t729 = extract<23:16>(v7887)
  t730 = extract<15:8>(v7887)
  t731 = extract<31:0>(v7781)
  t732 = (v7904 & 0x1fffff)
  t733 = (v7917 & 0x212da)
  t734 = (v7920 + v7920)
  t735 = (0x212da + extract<31:0>(v7781))
  t736 = (v7937 & 0x1fffff)
  t737 = -(v7928)
  t738 = extract<31:0>((v7781 + v7955))
  t739 = (v7963 + 0x212da)
  t740 = (v7966 & 0x1fffff)
  t741 = extract<31:0>(v7985)
  t742 = (v7992 & 0x1fffff)
  t743 = (extract<31:0>(v8005) & 0x58fc0)
  t744 = (v7975 - v7946)
  t745 = (v7946 - v7907)
  t746 = ((extract<31:0>(v7985) + 0x2c7e0) + zext<?>(v8039))
  t747 = (v8045 - v8012)
  t748 = (v8056 - extract<31:0>(v8035))
  t749 = (v8065 & 0x1fffff)
  t750 = extract<31:0>(v8100)
  t751 = (v8107 & 0x1fffff)
  t752 = (extract<31:0>(v8120) & 0x1c987a)
  t753 = (v8045 & 0x1fffff)
  t754 = (v8090 - v8135)
  t755 = (v8012 | extract<31:0>(v8035))
  t756 = extract<31:0>(v8175)
  t757 = (v8177 & extract<31:0>(v8035))
  t758 = (v8180 | extract<31:0>(v8158))
  t759 = (v8135 - v7995)
  t760 = ((extract<31:0>(v8100) + 0x1e4c3d) + zext<?>(v8198))
  t761 = (v8204 - v8127)
  t762 = (v8215 - v8188)
  t763 = (extract<31:0>(v8260) ^ 0xbb9e7c27)
  t764 = (v8224 & 0x1fffff)
  t765 = (v8204 & 0x1fffff)
  t766 = (v8110 - v8301)
  t767 = (v8188 | v8127)
  t768 = -(v8340)
  t769 = (v8348 & 0x1fffff)
  t770 = (v8293 - v8301)
  t771 = (((((~(v8375) & ~(v8379)) == 1) ? 0x1 : 0x0) | (((v8362 == 1) ? 0x1 : 0x0) & ((((~(v8152) & ~(v8156)) == 1) ? 0x1 : 0x0) | (((v8173 == 1) ? 0x1 : 0x0) & (((~(v8029) & ~(v8033)) == 1) ? 0x1 : 0x0))))) ^ ((((~(v8311) & ~(v8315)) == 1) ? 0x1 : 0x0) ^ (extract<7:0>(v8277) ^ extract<7:0>(v8267))))
  t772 = zext<?>(v8397)
  t773 = extract<63:56>(v8411)
  t774 = extract<55:48>(v8411)
  t775 = extract<47:40>(v8411)
  t776 = extract<39:32>(v8411)
  t777 = extract<31:24>(v8411)
  t778 = extract<23:16>(v8411)
  t779 = extract<15:8>(v8411)
  t780 = extract<63:56>(v8523)
  t781 = extract<55:48>(v8523)
  t782 = extract<47:40>(v8523)
  t783 = extract<39:32>(v8523)
  t784 = extract<31:24>(v8523)
  t785 = extract<23:16>(v8523)
  t786 = extract<15:8>(v8523)
  t787 = extract<63:56>(v8583)
  t788 = extract<55:48>(v8583)
  t789 = extract<47:40>(v8583)
  t790 = extract<39:32>(v8583)
  t791 = extract<31:24>(v8583)
  t792 = extract<23:16>(v8583)
  t793 = extract<15:8>(v8583)
  t794 = extract<63:56>(v8629)
  t795 = extract<55:48>(v8629)
  t796 = extract<47:40>(v8629)
  t797 = extract<39:32>(v8629)
  t798 = extract<31:24>(v8629)
  t799 = extract<23:16>(v8629)
  t800 = extract<15:8>(v8629)
  t801 = extract<63:56>(v8747)
  t802 = extract<55:48>(v8747)
  t803 = extract<47:40>(v8747)
  t804 = extract<39:32>(v8747)
  t805 = extract<31:24>(v8747)
  t806 = extract<23:16>(v8747)
  t807 = extract<15:8>(v8747)
  t808 = extract<63:56>(v8866)
  t809 = extract<55:48>(v8866)
  t810 = extract<47:40>(v8866)
  t811 = extract<39:32>(v8866)
  t812 = extract<31:24>(v8866)
  t813 = extract<23:16>(v8866)
  t814 = extract<15:8>(v8866)
  t815 = extract<63:56>(v8917)
  t816 = extract<55:48>(v8917)
  t817 = extract<47:40>(v8917)
  t818 = extract<39:32>(v8917)
  t819 = extract<31:24>(v8917)
  t820 = extract<23:16>(v8917)
  t821 = extract<15:8>(v8917)
  t822 = extract<31:0>(v8895)
  t823 = (v8936 & 0x1fffff)
  t824 = extract<31:0>((v8467 + v8895))
  t825 = (v8949 & 0x1fffff)
  t826 = extract<31:0>(v8971)
  t827 = (v8978 & 0x1fffff)
  t828 = (v8941 - v8952)
  t829 = (0x3fff800 + extract<31:0>(v9006))
  t830 = (extract<31:0>(v8971) + v9008)
  t831 = (v9017 & 0x1fffff)
  t832 = extract<31:0>(v9061)
  t833 = (v9068 & 0x1fffff)
  t834 = (v8981 - v9042)
  t835 = (v9008 & 0x1fffff)
  t836 = extract<31:0>(v9110)
  t837 = (v9112 & extract<31:0>(v9006))
  t838 = (v9115 | extract<31:0>(v9094))
  t839 = (v9123 + 0x1f)
  t840 = (extract<31:0>(v9061) + v9131)
  t841 = extract<31:0>(v9183)
  t842 = (v9140 & 0x1fffff)
  t843 = (v9071 - v9198)
  t844 = (v9131 & 0x1fffff)
  t845 = (((((v9235 == 1) ? 0x1 : 0x0) & ((((~(v9088) & ~(v9092)) == 1) ? 0x1 : 0x0) | (((v9108 == 1) ? 0x1 : 0x0) & (((~(v9000) & ~(v9004)) == 1) ? 0x1 : 0x0)))) | (((~(v9208) & ~(v9212)) == 1) ? 0x1 : 0x0)) ^ extract<7:0>(v9183))
  t846 = zext<?>(v9260)
  t847 = extract<63:56>(v9309)
  t848 = extract<55:48>(v9309)
  t849 = extract<47:40>(v9309)
  t850 = extract<39:32>(v9309)
  t851 = extract<31:24>(v9309)
  t852 = extract<23:16>(v9309)
  t853 = extract<15:8>(v9309)
  t854 = extract<63:56>(v9940)
  t855 = extract<55:48>(v9940)
  t856 = extract<47:40>(v9940)
  t857 = extract<39:32>(v9940)
  t858 = extract<31:24>(v9940)
  t859 = extract<23:16>(v9940)
  t860 = extract<15:8>(v9940)
  t861 = extract<63:56>(v10329)
  t862 = extract<55:48>(v10329)
  t863 = extract<47:40>(v10329)
  t864 = extract<39:32>(v10329)
  t865 = extract<31:24>(v10329)
  t866 = extract<23:16>(v10329)
  t867 = extract<15:8>(v10329)
  t868 = extract<63:56>(v10393)
  t869 = extract<55:48>(v10393)
  t870 = extract<47:40>(v10393)
  t871 = extract<39:32>(v10393)
  t872 = extract<31:24>(v10393)
  t873 = extract<23:16>(v10393)
  t874 = extract<15:8>(v10393)
  t875 = (((((v6765 == 1) ? 0x1 : 0x0) & ((v6923 == 1) ? 0x1 : 0x0)) & ((v6839 == 1) ? 0x1 : 0x0)) | (((v4679 == 1) ? 0x1 : 0x0) & v4603))
  t876 = zext<?>(v10539)
  t877 = extract<31:0>(v10610)
  t878 = (v10612 & 0xffffff)
  t879 = (v10625 & 0x723264)
  t880 = (v10628 + v10628)
  t881 = (0x723264 + extract<31:0>(v10610))
  t882 = (v10645 & 0xffffff)
  t883 = -(v10636)
  t884 = (v10662 + extract<31:0>(v10610))
  t885 = (v10671 + 0x723264)
  t886 = (v10680 & 0xffffff)
  t887 = extract<31:0>(v10699)
  t888 = (v10706 & 0xffffff)
  t889 = (extract<31:0>(v10717) & 0x6486e0)
  t890 = (v10689 - v10654)
  t891 = (v10654 - v10615)
  t892 = ((extract<31:0>(v10699) + 0xffb24370) + zext<?>(v10768))
  t893 = (v10774 - v10724)
  t894 = (v10785 - extract<31:0>(v10747))
  t895 = (v10794 & 0xffffff)
  t896 = (v10774 & 0xffffff)
  t897 = (extract<31:0>(v10846) & 0x1ca2d)
  t898 = (v10819 - v10827)
  t899 = (v10724 | extract<31:0>(v10747))
  t900 = -(v10878)
  t901 = (v10886 & 0xffffff)
  t902 = (extract<31:0>(v10909) & extract<31:0>(v10747))
  t903 = (v10911 | extract<31:0>(v10876))
  t904 = (v10919 + v10853)
  t905 = (v10827 - v10709)
  t906 = extract<63:56>(v10946)
  t907 = extract<55:48>(v10946)
  t908 = extract<47:40>(v10946)
  t909 = extract<39:32>(v10946)
  t910 = extract<31:24>(v10946)
  t911 = extract<23:16>(v10946)
  t912 = extract<15:8>(v10946)
  t913 = extract<63:56>(v10959)
  t914 = extract<55:48>(v10959)
  t915 = extract<47:40>(v10959)
  t916 = extract<39:32>(v10959)
  t917 = extract<31:24>(v10959)
  t918 = extract<23:16>(v10959)
  t919 = extract<15:8>(v10959)
  t920 = extract<63:56>(v10972)
  t921 = extract<55:48>(v10972)
  t922 = extract<47:40>(v10972)
  t923 = extract<39:32>(v10972)
  t924 = extract<31:24>(v10972)
  t925 = extract<23:16>(v10972)
  t926 = extract<15:8>(v10972)
  t927 = extract<63:56>(v10985)
  t928 = extract<55:48>(v10985)
  t929 = extract<47:40>(v10985)
  t930 = extract<39:32>(v10985)
  t931 = extract<31:24>(v10985)
  t932 = extract<23:16>(v10985)
  t933 = extract<15:8>(v10985)
  t934 = extract<63:56>(v10998)
  t935 = extract<55:48>(v10998)
  t936 = extract<47:40>(v10998)
  t937 = extract<39:32>(v10998)
  t938 = extract<31:24>(v10998)
  t939 = extract<23:16>(v10998)
  t940 = extract<15:8>(v10998)
  t941 = extract<63:56>(v11011)
  t942 = extract<55:48>(v11011)
  t943 = extract<47:40>(v11011)
  t944 = extract<39:32>(v11011)
  t945 = extract<31:24>(v11011)
  t946 = extract<23:16>(v11011)
  t947 = extract<15:8>(v11011)
  t948 = extract<63:56>(v11024)
  t949 = extract<55:48>(v11024)
  t950 = extract<47:40>(v11024)
  t951 = extract<39:32>(v11024)
  t952 = extract<31:24>(v11024)
  t953 = extract<23:16>(v11024)
  t954 = extract<15:8>(v11024)
  t955 = extract<63:56>(v11037)
  t956 = extract<55:48>(v11037)
  t957 = extract<47:40>(v11037)
  t958 = extract<39:32>(v11037)
  t959 = extract<31:24>(v11037)
  t960 = extract<23:16>(v11037)
  t961 = extract<15:8>(v11037)
  t962 = extract<63:56>(v10256)
  t963 = extract<55:48>(v10256)
  t964 = extract<47:40>(v10256)
  t965 = extract<39:32>(v10256)
  t966 = extract<31:24>(v10256)
  t967 = extract<23:16>(v10256)
  t968 = extract<15:8>(v10256)
  t969 = extract<63:56>(v10303)
  t970 = extract<55:48>(v10303)
  t971 = extract<47:40>(v10303)
  t972 = extract<39:32>(v10303)
  t973 = extract<31:24>(v10303)
  t974 = extract<23:16>(v10303)
  t975 = extract<15:8>(v10303)
  t976 = extract<63:56>(v11085)
  t977 = extract<55:48>(v11085)
  t978 = extract<47:40>(v11085)
  t979 = extract<39:32>(v11085)
  t980 = extract<31:24>(v11085)
  t981 = extract<23:16>(v11085)
  t982 = extract<15:8>(v11085)
  t983 = extract<63:56>(v11098)
  t984 = extract<55:48>(v11098)
  t985 = extract<47:40>(v11098)
  t986 = extract<39:32>(v11098)
  t987 = extract<31:24>(v11098)
  t988 = extract<23:16>(v11098)
  t989 = extract<15:8>(v11098)
  t990 = (extract<31:0>(v11135) - v10927)
  t991 = (v11143 + 0xffffe516)
  t992 = extract<63:56>(v11371)
  t993 = extract<55:48>(v11371)
  t994 = extract<47:40>(v11371)
  t995 = extract<39:32>(v11371)
  t996 = extract<31:24>(v11371)
  t997 = extract<23:16>(v11371)
  t998 = extract<15:8>(v11371)
  t999 = extract<63:56>(v11545)
  t1000 = extract<55:48>(v11545)
  t1001 = extract<47:40>(v11545)
  t1002 = extract<39:32>(v11545)
  t1003 = extract<31:24>(v11545)
  t1004 = extract<23:16>(v11545)
  t1005 = extract<15:8>(v11545)
  t1006 = extract<63:56>(v11812)
  t1007 = extract<55:48>(v11812)
  t1008 = extract<47:40>(v11812)
  t1009 = extract<39:32>(v11812)
  t1010 = extract<31:24>(v11812)
  t1011 = extract<23:16>(v11812)
  t1012 = extract<15:8>(v11812)
  t1013 = extract<63:56>(v11842)
  t1014 = extract<55:48>(v11842)
  t1015 = extract<47:40>(v11842)
  t1016 = extract<39:32>(v11842)
  t1017 = extract<31:24>(v11842)
  t1018 = extract<23:16>(v11842)
  t1019 = extract<15:8>(v11842)
  t1020 = extract<7:0>(v11983)
  t1021 = (0x2 * extract<7:0>(v11983))
  t1022 = (0x3 * extract<7:0>(v11983))
  t1023 = (0x4 * extract<7:0>(v11983))
  t1024 = (0x5 * extract<7:0>(v11983))
  t1025 = (0x6 * extract<7:0>(v11983))
  t1026 = (0x7 * extract<7:0>(v11983))
  t1027 = (0x8 * extract<7:0>(v11983))
  t1028 = (0x9 * extract<7:0>(v11983))
  t1029 = (0xa * extract<7:0>(v11983))
  t1030 = (0xb * extract<7:0>(v11983))
  t1031 = (0xc * extract<7:0>(v11983))
  t1032 = (0xd * extract<7:0>(v11983))
  t1033 = (0xe * extract<7:0>(v11983))
  t1034 = (0xf * extract<7:0>(v11983))
  t1035 = (0x10 * extract<7:0>(v11983))
  t1036 = (0x11 * extract<7:0>(v11983))
  t1037 = (0x12 * extract<7:0>(v11983))
  t1038 = (0x13 * extract<7:0>(v11983))
  t1039 = (0x14 * extract<7:0>(v11983))
  t1040 = (0x15 * extract<7:0>(v11983))
  t1041 = (0x16 * extract<7:0>(v11983))
  t1042 = (0x17 * extract<7:0>(v11983))
  t1043 = (0x18 * extract<7:0>(v11983))
  t1044 = (0x19 * extract<7:0>(v11983))
  t1045 = (0x1a * extract<7:0>(v11983))
  t1046 = (0x1b * extract<7:0>(v11983))
  t1047 = (0x1c * extract<7:0>(v11983))
  t1048 = (0x1d * extract<7:0>(v11983))
  t1049 = (0x1e * extract<7:0>(v11983))
  t1050 = (0x1f * extract<7:0>(v11983))
  t1051 = (0x20 * extract<7:0>(v11983))
  t1052 = (0x21 * extract<7:0>(v11983))
  t1053 = (0x22 * extract<7:0>(v11983))
  t1054 = (0x23 * extract<7:0>(v11983))
  t1055 = (0x24 * extract<7:0>(v11983))
  t1056 = (0x25 * extract<7:0>(v11983))
  t1057 = (0x26 * extract<7:0>(v11983))
  t1058 = (0x27 * extract<7:0>(v11983))
  t1059 = (0x28 * extract<7:0>(v11983))
  t1060 = (0x29 * extract<7:0>(v11983))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141b6dfcc: mov rax, qword ptr [r12]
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

    // 0x140f541a9: imul r10, r9
    r10 = v3724;

    // 0x140f541d0: mov rdi, r13
    rdi = v3531;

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

    // 0x140f54275: imul r10, r9
    r10 = v3985;

    // 0x140f542e0: mov r8, rcx
    r8 = v3704;

    // 0x140f542f3: imul r10, r9
    r10 = v4128;

    // 0x140f54326: mov r8, rcx
    r8 = v3704;

    // 0x140f54339: imul r10, r9
    r10 = v4203;

    // 0x140f5437c: imul r8, r9
    r8 = v4276;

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

    // 0x140f5451b: mov rax, qword ptr [rbp - 0x18]
    rax = v3000;

    // 0x140f5451f: sub r10, rax
    r10 = t41;

    // 0x140f54522: imul r10, r9
    r10 = v4755;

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
    r8 = t44;

    // 0x140f54563: add rcx, r8
    rcx = t45;

    // 0x140f54566: imul r9, rsi
    r9 = t46;

    // 0x140f5456a: mov r15, rsi
    r15 = v4722;

    // 0x140f54571: add rcx, r9
    rcx = t47;

    // 0x140f54574: add r12, rax
    r12 = t48;

    // 0x140f54590: mov r8, rdx
    r8 = v2844;

    // 0x140f545a3: mov rsi, r8
    rsi = v4886;

    // 0x140f545b6: mov r12, qword ptr [rbp - 0x30]
    r12 = v3660;

    // 0x140f545be: add r8, rcx
    r8 = v4888;

    // 0x140f545de: mov rbx, qword ptr [rbp - 0x110]
    rbx = v3628;

    // 0x140f545e9: add rdx, r8
    rdx = v4930;

    // 0x140f545f6: imul r11, r15
    r11 = t49;

    // 0x140f545fa: sub r11, rdx
    r11 = t50;

    // 0x140f54607: add rcx, r11
    rcx = t51;

    // 0x140f54611: add rdx, rcx
    rdx = v5021;

    // 0x140f54640: mov rdi, r12
    rdi = v4924;

    // 0x140f54650: add r8, rcx
    r8 = v5050;

    // 0x140f54670: mov r12, rsi
    r12 = v4904;

    // 0x140f5467a: mov r15, rbx
    r15 = v4965;

    // 0x140f5467d: sub r9, r10
    r9 = v5129;

    // 0x140f5468d: add rcx, rdx
    rcx = v5057;

    // 0x140f54690: add rcx, r10
    rcx = v5161;

    // 0x140f546a0: mov r11, rdx
    r11 = v5179;

    // 0x140f546ad: mov rbx, qword ptr [rbp - 0x88]
    rbx = v2931;

    // 0x140f546b4: mov r9, rbx
    r9 = v5191;

    // 0x140f546b7: xor r9, rdx
    r9 = t52;

    // 0x140f546ba: imul r9, rdx
    r9 = t53;

    // 0x140f546be: mov rcx, r9
    rcx = v5202;

    // 0x140f546c1: shr rcx, 0x3c
    rcx = t54;

    // 0x140f546c5: mov r10, r9
    r10 = v5202;

    // 0x140f546c8: shr r10, 0x20
    r10 = t55;

    // 0x140f546cc: shr r10, cl
    r10 = t56;

    // 0x140f546d3: add r11, r8
    r11 = v5187;

    // 0x140f546dd: xor r10, r9
    r10 = t57;

    // 0x140f546e0: imul r10, rdx
    r10 = t58;

    // 0x140f546e4: mov r14, r10
    r14 = v5261;

    // 0x140f546f1: mov r9, rbx
    r9 = v5191;

    // 0x140f546f4: mov rax, rbx
    rax = v5191;

    // 0x140f546f7: xor r9, r8
    r9 = t59;

    // 0x140f546fa: imul r9, r8
    r9 = t60;

    // 0x140f546fe: mov rcx, r9
    rcx = v5280;

    // 0x140f54701: shr rcx, 0x3c
    rcx = t61;

    // 0x140f54705: mov rdx, r9
    rdx = v5280;

    // 0x140f54708: shr rdx, 0x20
    rdx = t62;

    // 0x140f5470c: shr rdx, cl
    rdx = t63;

    // 0x140f54719: mov r11, rbx
    r11 = v5191;

    // 0x140f5471c: xor r11, r10
    r11 = t64;

    // 0x140f5471f: imul r11, r10
    r11 = t65;

    // 0x140f54723: mov rcx, r11
    rcx = v5320;

    // 0x140f54726: shr rcx, 0x3c
    rcx = t66;

    // 0x140f5472a: mov rbx, r11
    rbx = v5320;

    // 0x140f5472d: shr rbx, 0x20
    rbx = t67;

    // 0x140f54731: shr rbx, cl
    rbx = t68;

    // 0x140f54734: xor rdx, r9
    rdx = t69;

    // 0x140f54737: imul rdx, r8
    rdx = t70;

    // 0x140f5473b: xor rbx, r11
    rbx = t71;

    // 0x140f5473e: imul rbx, r10
    rbx = t72;

    // 0x140f54742: xor r14, rdx
    r14 = t73;

    // 0x140f54756: add r9, r14
    r9 = t74;

    // 0x140f54759: xor rbx, rdx
    rbx = t75;

    // 0x140f54768: xor r8, rbx
    r8 = t76;

    // 0x140f5476b: setne cl
    rcx = t77;

    // 0x140f5477c: mov r11, rax
    r11 = v5271;

    // 0x140f5477f: xor r11, r10
    r11 = t78;

    // 0x140f54782: imul r11, r10
    r11 = t79;

    // 0x140f54786: mov rcx, r11
    rcx = v5446;

    // 0x140f54789: shr rcx, 0x3c
    rcx = t80;

    // 0x140f5478d: mov rbx, r11
    rbx = v5446;

    // 0x140f54790: shr rbx, 0x20
    rbx = t81;

    // 0x140f54794: shr rbx, cl
    rbx = t82;

    // 0x140f54797: xor rbx, r11
    rbx = t83;

    // 0x140f5479a: imul rbx, r10
    rbx = t84;

    // 0x140f5479e: xor rbx, rdx
    rbx = t85;

    // 0x140f547ad: xor rcx, rbx
    rcx = t86;

    // 0x140f547b0: setne sil
    rsi = t87;

    // 0x140f547bd: or rcx, r8
    rcx = t88;

    // 0x140f547c0: sete bl
    rbx = t89;

    // 0x140f547cd: mov r10, rax
    r10 = v5271;

    // 0x140f547d0: xor r10, r8
    r10 = t90;

    // 0x140f547d3: imul r10, r8
    r10 = t91;

    // 0x140f547d7: mov rcx, r10
    rcx = v5549;

    // 0x140f547da: shr rcx, 0x3c
    rcx = t92;

    // 0x140f547de: mov r11, r10
    r11 = v5549;

    // 0x140f547e1: shr r11, 0x20
    r11 = t93;

    // 0x140f547e5: shr r11, cl
    r11 = t94;

    // 0x140f547e8: xor r11, r10
    r11 = t95;

    // 0x140f547eb: imul r11, r8
    r11 = t96;

    // 0x140f547ef: xor r11, rdx
    r11 = t97;

    // 0x140f54801: setne al
    rax = t98;

    // 0x140f54810: sete cl
    rcx = t99;

    // 0x140f54813: and ecx, ebx
    rcx = t100;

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
    r9 = t101;

    // 0x140f54926: mov rax, rdi
    rax = v5081;

    // 0x140f5493c: sub r10, r9
    r10 = t102;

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
    r10 = v5944;

    // 0x140f54996: mov rcx, rbx
    rcx = v6086;

    // 0x140f54999: sub rcx, r10
    rcx = t103;

    // 0x140f549a6: add rdi, rcx
    rdi = t104;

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
    r9 = t105;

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
    r10 = t106;

    // 0x140f54b13: sub r10, r9
    r10 = v6532;

    // 0x140f54b20: mov r15, qword ptr [rbp - 0x80]
    r15 = v3091;

    // 0x140f54b24: mov rbx, r15
    rbx = v6550;

    // 0x140f54b27: xor rbx, r11
    rbx = t107;

    // 0x140f54b2a: imul rbx, r11
    rbx = t108;

    // 0x140f54b2e: mov rcx, rbx
    rcx = v6561;

    // 0x140f54b31: shr rcx, 0x3c
    rcx = t109;

    // 0x140f54b35: mov r14, rbx
    r14 = v6561;

    // 0x140f54b38: shr r14, 0x20
    r14 = t110;

    // 0x140f54b3c: shr r14, cl
    r14 = t111;

    // 0x140f54b49: add rdx, r10
    rdx = t112;

    // 0x140f54b4c: xor r14, rbx
    r14 = t113;

    // 0x140f54b4f: imul r14, r11
    r14 = t114;

    // 0x140f54b5d: mov r11, r15
    r11 = v6550;

    // 0x140f54b60: xor r11, r10
    r11 = t115;

    // 0x140f54b63: imul r11, r10
    r11 = t116;

    // 0x140f54b67: mov rcx, r11
    rcx = v6622;

    // 0x140f54b6a: shr rcx, 0x3c
    rcx = t117;

    // 0x140f54b6e: mov rbx, r11
    rbx = v6622;

    // 0x140f54b71: shr rbx, 0x20
    rbx = t118;

    // 0x140f54b75: shr rbx, cl
    rbx = t119;

    // 0x140f54b78: xor rbx, r11
    rbx = t120;

    // 0x140f54b7b: imul rbx, r10
    rbx = t121;

    // 0x140f54b97: mov rax, qword ptr [rbp - 0x38]
    rax = v5127;

    // 0x140f54b9d: mov rsi, qword ptr [rbp - 0x50]
    rsi = v2879;

    // 0x140f54ba8: add r11, rdi
    r11 = v6178;

    // 0x140f54bb5: sub r10, r11
    r10 = t122;

    // 0x140f54bc3: xor r14, rbx
    r14 = t123;

    // 0x140f54bd3: sete al
    rax = t124;

    // 0x140f54be3: mov r13, r15
    r13 = v6550;

    // 0x140f54be6: xor r15, r14
    r15 = t125;

    // 0x140f54be9: imul r15, r14
    r15 = t126;

    // 0x140f54bed: mov rcx, r15
    rcx = v6784;

    // 0x140f54bf0: shr rcx, 0x3c
    rcx = t127;

    // 0x140f54bf4: mov r12, r15
    r12 = v6784;

    // 0x140f54bf7: shr r12, 0x20
    r12 = t128;

    // 0x140f54bfb: shr r12, cl
    r12 = t129;

    // 0x140f54bfe: xor r12, r15
    r12 = t130;

    // 0x140f54c01: imul r12, r14
    r12 = t131;

    // 0x140f54c05: xor r12, rbx
    r12 = t132;

    // 0x140f54c15: sete r8b
    r8 = t133;

    // 0x140f54c27: mov r15, r13
    r15 = v6775;

    // 0x140f54c2a: xor r15, r14
    r15 = t134;

    // 0x140f54c2d: imul r15, r14
    r15 = t135;

    // 0x140f54c31: mov rcx, r15
    rcx = v6858;

    // 0x140f54c34: shr rcx, 0x3c
    rcx = t136;

    // 0x140f54c38: mov r12, r15
    r12 = v6858;

    // 0x140f54c3b: shr r12, 0x20
    r12 = t137;

    // 0x140f54c3f: shr r12, cl
    r12 = t138;

    // 0x140f54c42: xor r12, r15
    r12 = t139;

    // 0x140f54c45: imul r12, r14
    r12 = t140;

    // 0x140f54c49: xor r12, rbx
    r12 = t141;

    // 0x140f54c4c: mov ebx, r8d
    rbx = t142;

    // 0x140f54c4f: and bl, al
    rbx = t143;

    // 0x140f54c5e: sete al
    rax = t144;

    // 0x140f54c64: and bl, al
    rbx = t145;

    // 0x140f54c70: mov r15, r13
    r15 = v6775;

    // 0x140f54c73: xor r15, r14
    r15 = t146;

    // 0x140f54c76: imul r15, r14
    r15 = t147;

    // 0x140f54c7a: mov rcx, r15
    rcx = v6949;

    // 0x140f54c7d: shr rcx, 0x3c
    rcx = t148;

    // 0x140f54c81: mov r8, r15
    r8 = v6949;

    // 0x140f54c84: shr r8, 0x20
    r8 = t149;

    // 0x140f54c88: shr r8, cl
    r8 = t150;

    // 0x140f54c8b: movzx ebx, bl
    rbx = t151;

    // 0x140f54c8e: or ebx, dword ptr [rbp - 0x68]
    rbx = t152;

    // 0x140f54c91: xor r8, r15
    r8 = t153;

    // 0x140f54c94: imul r8, r14
    r8 = t154;

    // 0x140f54c98: xor r8, qword ptr [rbp - 0x20]
    r8 = t155;

    // 0x140f54ca3: mov rax, r8
    rax = v7001;

    // 0x140f54ca6: sub rax, rdi
    rax = t156;

    // 0x140f54ca9: sub rax, r9
    rax = v7021;

    // 0x140f54cac: sub rax, rdx
    rax = v7029;

    // 0x140f54caf: sub rax, r10
    rax = v7037;

    // 0x140f54cbc: add rcx, rax
    rcx = t157;

    // 0x140f54cbf: add r11, qword ptr [rbp - 0x120]
    r11 = t158;

    // 0x140f54cc6: add r11, r10
    r11 = v7063;

    // 0x140f54cd3: add rax, r11
    rax = t159;

    // 0x140f54ce0: add rax, rcx
    rax = v7081;

    // 0x140f54cf4: mov r12, qword ptr [rbp - 0x70]
    r12 = v2805;

    // 0x140f54cf8: imul r13, r12
    r13 = t160;

    // 0x140f54cfc: mov r8, qword ptr [rbp - 0x18]
    r8 = v3000;

    // 0x140f54d00: sub r13, r8
    r13 = t161;

    // 0x140f54d03: mov rax, qword ptr [rbp - 0x28]
    rax = v5631;

    // 0x140f54d07: imul rax, r13
    rax = t162;

    // 0x140f54d0b: add r8, rax
    r8 = t163;

    // 0x140f54d0e: mov rcx, qword ptr [rbp - 0x30]
    rcx = v6015;

    // 0x140f54d12: or rcx, qword ptr [rbp - 0xe8]
    rcx = v5963;

    // 0x140f54d1d: mov rdx, qword ptr [rbp - 0x60]
    rdx = v2831;

    // 0x140f54d21: sub rdx, r8
    rdx = t164;

    // 0x140f54d2d: mov r10, qword ptr [rbp - 0x98]
    r10 = v2948;

    // 0x140f54d34: mov r11d, r10d
    r11 = t165;

    // 0x140f54d37: and r11d, ebx
    r11 = t166;

    // 0x140f54d3a: mov ecx, r10d
    rcx = t167;

    // 0x140f54d3d: and ecx, 0x39cf6e0
    rcx = t168;

    // 0x140f54d43: add ecx, ecx
    rcx = t169;

    // 0x140f54d45: lea r14d, [r10 + 0x79cf6e0]
    r14 = t170;

    // 0x140f54d4c: and r14d, ebx
    r14 = t171;

    // 0x140f54d4f: neg ecx
    rcx = t172;

    // 0x140f54d51: add ecx, r10d
    rcx = t173;

    // 0x140f54d54: add ecx, 0x79cf6e0
    rcx = t174;

    // 0x140f54d5a: and ecx, ebx
    rcx = t175;

    // 0x140f54d5c: mov rsi, r10
    rsi = v7198;

    // 0x140f54d5f: shr rsi, 0x1b
    rsi = t176;

    // 0x140f54d63: mov edi, esi
    rdi = t177;

    // 0x140f54d65: and edi, ebx
    rdi = t178;

    // 0x140f54d67: mov r9, r10
    r9 = v7198;

    // 0x140f54d6a: mov r15, r10
    r15 = v7198;

    // 0x140f54d6d: shr r9, 0x1a
    r9 = t179;

    // 0x140f54d71: and r9d, 0x6841e93
    r9 = t180;

    // 0x140f54d7e: seta r10b
    r10 = t181;

    // 0x140f54d85: adc esi, 0x3420f49
    rsi = t182;

    // 0x140f54d8b: mov r11d, esi
    r11 = t182;

    // 0x140f54d8e: sub r11d, r9d
    r11 = t183;

    // 0x140f54d91: sub r11d, r10d
    r11 = t184;

    // 0x140f54d94: mov r14d, r11d
    r14 = t184;

    // 0x140f54d97: shl r11, 0x1b
    r11 = t185;

    // 0x140f54d9b: or rcx, r11
    rcx = t186;

    // 0x140f54d9e: and r14d, ebx
    r14 = t187;

    // 0x140f54da1: and esi, ebx
    rsi = t188;

    // 0x140f54da3: mov rbx, r15
    rbx = v7299;

    // 0x140f54da6: mov r11, r15
    r11 = v7299;

    // 0x140f54da9: shr r11, 0x36
    r11 = t189;

    // 0x140f54dad: shr rbx, 0x35
    rbx = t190;

    // 0x140f54db1: and ebx, 0x3ea
    rbx = t191;

    // 0x140f54db7: add r9d, r10d
    r9 = t192;

    // 0x140f54dba: neg r9d
    r9 = t193;

    // 0x140f54dc7: sete r15b
    r15 = t194;

    // 0x140f54dcb: and r15d, r10d
    r15 = t195;

    // 0x140f54dd4: seta r9b
    r9 = t196;

    // 0x140f54dd8: or r9d, r15d
    r9 = t197;

    // 0x140f54ddb: or r9d, ebx
    r9 = t198;

    // 0x140f54de0: adc r11w, 0
    r11 = t199;

    // 0x140f54de5: sub r11d, r9d
    r11 = t200;

    // 0x140f54df2: and rsi, rcx
    rsi = t201;

    // 0x140f54df5: add r11d, 0x3f5
    r11 = t202;

    // 0x140f54dfc: shl r11, 0x36
    r11 = t203;

    // 0x140f54e00: sub rsi, r8
    rsi = t204;

    // 0x140f54e03: add rsi, r11
    rsi = t205;

    // 0x140f54e06: lea rdi, [r8 + rdx]
    rdi = v7154;

    // 0x140f54e0a: sub rsi, rdx
    rsi = v7561;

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
    rcx = t206;

    // 0x140f54e38: mov r8, qword ptr [rbp - 0xe0]
    r8 = v6678;

    // 0x140f54e43: lea r10, [rdi + rcx]
    r10 = v7585;

    // 0x140f54e47: neg rdi
    rdi = t207;

    // 0x140f54e4a: sub rdi, rcx
    rdi = v7639;

    // 0x140f54e4d: add rdi, r9
    rdi = t208;

    // 0x140f54e50: add rdx, rax
    rdx = v7150;

    // 0x140f54e53: sub r13, rdx
    r13 = t209;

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
    r9 = t210;

    // 0x140f54eb1: add r9, rax
    r9 = t211;

    // 0x140f54eb4: or r8, r11
    r8 = v7579;

    // 0x140f54edf: or rax, r8
    rax = v7856;

    // 0x140f54ee6: imul rax, r9
    rax = v7785;

    // 0x140f54ef7: mov ecx, r15d
    rcx = t212;

    // 0x140f54efa: and ecx, r12d
    rcx = t213;

    // 0x140f54f02: mov eax, r15d
    rax = t214;

    // 0x140f54f05: and eax, esi
    rax = t215;

    // 0x140f54f07: add eax, eax
    rax = t216;

    // 0x140f54f09: add esi, r15d
    rsi = t217;

    // 0x140f54f0c: and esi, r12d
    rsi = t218;

    // 0x140f54f0f: neg eax
    rax = t219;

    // 0x140f54f11: lea edi, [r15 + rax]
    rdi = t220;

    // 0x140f54f15: add edi, 0x212da
    rdi = t221;

    // 0x140f54f1b: and edi, r12d
    rdi = t222;

    // 0x140f54f1e: mov r10, r15
    r10 = v7781;

    // 0x140f54f21: shr r10, 0x15
    r10 = t223;

    // 0x140f54f25: mov r13d, r10d
    r13 = t224;

    // 0x140f54f28: and r13d, r12d
    r13 = t225;

    // 0x140f54f2b: mov rax, r15
    rax = v7781;

    // 0x140f54f2e: shr rax, 0x14
    rax = t226;

    // 0x140f54f32: and eax, 0x58fc0
    rax = t227;

    // 0x140f54f3c: seta r8b
    r8 = t228;

    // 0x140f54f42: adc r10d, 0x2c7e0
    r10 = t229;

    // 0x140f54f49: mov ecx, r10d
    rcx = t229;

    // 0x140f54f4c: sub ecx, eax
    rcx = t230;

    // 0x140f54f4e: sub ecx, r8d
    rcx = t231;

    // 0x140f54f51: mov edx, ecx
    rdx = t231;

    // 0x140f54f53: shl rcx, 0x15
    rcx = t232;

    // 0x140f54f57: or rdi, rcx
    rdi = t233;

    // 0x140f54f5a: and edx, r12d
    rdx = t234;

    // 0x140f54f5d: mov r11, r15
    r11 = v7781;

    // 0x140f54f60: shr r11, 0x2a
    r11 = t235;

    // 0x140f54f64: mov r14d, r11d
    r14 = t236;

    // 0x140f54f67: and r14d, r12d
    r14 = t237;

    // 0x140f54f6a: mov rsi, r15
    rsi = v7781;

    // 0x140f54f6d: shr rsi, 0x29
    rsi = t238;

    // 0x140f54f71: and esi, 0x1c987a
    rsi = t239;

    // 0x140f54f77: and r10d, r12d
    r10 = t240;

    // 0x140f54f80: seta r12b
    r12 = t241;

    // 0x140f54f86: or eax, r8d
    rax = t242;

    // 0x140f54f89: sete cl
    rcx = t243;

    // 0x140f54f8c: mov eax, ecx
    rax = t244;

    // 0x140f54f8e: and eax, r8d
    rax = t245;

    // 0x140f54f91: or eax, r12d
    rax = t246;

    // 0x140f54f97: adc r11d, 0x1e4c3d
    r11 = t247;

    // 0x140f54f9e: mov edx, r11d
    rdx = t247;

    // 0x140f54fa1: sub edx, esi
    rdx = t248;

    // 0x140f54fa3: sub edx, eax
    rdx = t249;

    // 0x140f54fa5: mov r10d, edx
    r10 = t249;

    // 0x140f54fa8: shl rdx, 0x2a
    rdx = t250;

    // 0x140f54fb6: and rdi, r13
    rdi = t251;

    // 0x140f54fb9: or rdi, rdx
    rdi = t252;

    // 0x140f54fbc: mov rdx, r15
    rdx = v7781;

    // 0x140f54fbf: shr rdx, 0x3f
    rdx = t253;

    // 0x140f54fc3: xor edx, dword ptr [rbp - 0x38]
    rdx = t254;

    // 0x140f54fc6: mov r13, r15
    r13 = v7781;

    // 0x140f54fc9: shr r13, 0x3e
    r13 = t255;

    // 0x140f54fcd: xor r13b, dl
    r13 = t256;

    // 0x140f54fd5: and r10d, edx
    r10 = t257;

    // 0x140f54fd8: and r11d, edx
    r11 = t258;

    // 0x140f54fde: seta dl
    rdx = t259;

    // 0x140f54fe1: xor dl, r13b
    rdx = t260;

    // 0x140f54fe4: and cl, r8b
    rcx = t261;

    // 0x140f54fe7: or r12b, cl
    r12 = t262;

    // 0x140f54fea: or eax, esi
    rax = t263;

    // 0x140f54fec: neg eax
    rax = t264;

    // 0x140f54ff3: sete al
    rax = t265;

    // 0x140f54ff6: and al, r12b
    rax = t266;

    // 0x140f54ffc: seta cl
    rcx = t267;

    // 0x140f54fff: or cl, al
    rcx = t268;

    // 0x140f55001: xor cl, dl
    rcx = t269;

    // 0x140f55003: movzx eax, cl
    rax = t270;

    // 0x140f55006: shl rax, 0x3f
    rax = t271;

    // 0x140f5500a: btr rdi, 0x3f
    rdi = t272;

    // 0x140f5500f: or rdi, rax
    rdi = t273;

    // 0x140f55019: mov rax, qword ptr [rbp - 0x58]
    rax = v7760;

    // 0x140f5501d: add rax, rdi
    rax = t274;

    // 0x140f55020: mov rdx, qword ptr [rbp - 0x128]
    rdx = v7887;

    // 0x140f55027: sub rax, rdx
    rax = t275;

    // 0x140f55034: add rax, rcx
    rax = t276;

    // 0x140f55037: sub r9, rdx
    r9 = t277;

    // 0x140f5503a: mov r14, qword ptr [rbp - 0x90]
    r14 = v2881;

    // 0x140f55044: add rbx, rdx
    rbx = t278;

    // 0x140f55047: mov rdi, qword ptr [rbp - 0x78]
    rdi = v6733;

    // 0x140f5504f: sub r9, rax
    r9 = v8459;

    // 0x140f55052: add rbx, rax
    rbx = v8477;

    // 0x140f5505f: add rcx, rbx
    rcx = t279;

    // 0x140f55062: mov r13, qword ptr [rbp - 0x20]
    r13 = v7089;

    // 0x140f5506a: add rcx, r9
    rcx = v8509;

    // 0x140f55071: mov cl, byte ptr [rbp - 0x40]
    rcx = t280;

    // 0x140f55074: or cl, byte ptr [rbp - 0xd0]
    rcx = t281;

    // 0x140f55080: or rdx, r13
    rdx = v8553;

    // 0x140f55083: mov rax, qword ptr [rbp - 0x88]
    rax = v2931;

    // 0x140f5508a: mov rcx, qword ptr [rbp - 0x70]
    rcx = v2805;

    // 0x140f5508e: sub rax, rcx
    rax = t282;

    // 0x140f55091: imul rax, rdx
    rax = v8571;

    // 0x140f55095: add rax, rcx
    rax = t283;

    // 0x140f5509f: mov rax, qword ptr [rbp - 0x98]
    rax = v2948;

    // 0x140f550a6: sub rax, r15
    rax = t284;

    // 0x140f550a9: imul rax, rdx
    rax = v8604;

    // 0x140f550ad: mov r10, rdx
    r10 = v8560;

    // 0x140f550b4: add rax, r15
    rax = t285;

    // 0x140f550bb: mov rax, qword ptr [rbp - 0xc0]
    rax = v5509;

    // 0x140f550c2: or rax, qword ptr [rbp - 0xb8]
    rax = t286;

    // 0x140f550c9: mov r8, qword ptr [rbp - 0x10]
    r8 = v5422;

    // 0x140f550cd: or r8, rax
    r8 = t287;

    // 0x140f550e2: mov rax, qword ptr [rbp - 0xe8]
    rax = v5963;

    // 0x140f550e9: or rax, qword ptr [rbp - 0xd8]
    rax = v6269;

    // 0x140f550f0: or rax, rdi
    rax = v8485;

    // 0x140f550f3: or rax, qword ptr [rbp - 0xe0]
    rax = v6678;

    // 0x140f55101: or r8, qword ptr [rbp - 0x30]
    r8 = v8659;

    // 0x140f55105: or r8, rax
    r8 = v8708;

    // 0x140f55108: imul r8, r14
    r8 = t288;

    // 0x140f55119: imul rax, r8
    rax = t289;

    // 0x140f5511d: add rax, rdx
    rax = t290;

    // 0x140f55120: imul r8, rcx
    r8 = t291;

    // 0x140f55132: mov r9, qword ptr [rbp - 0x80]
    r9 = v3091;

    // 0x140f55136: mov rdi, r9
    rdi = v8764;

    // 0x140f55139: xor rdi, rdx
    rdi = t292;

    // 0x140f5513c: imul rdi, rdx
    rdi = t293;

    // 0x140f55140: mov rcx, rdi
    rcx = v8775;

    // 0x140f55143: shr rcx, 0x3c
    rcx = t294;

    // 0x140f55147: mov rsi, rdi
    rsi = v8775;

    // 0x140f5514a: shr rsi, 0x20
    rsi = t295;

    // 0x140f5514e: shr rsi, cl
    rsi = t296;

    // 0x140f55151: xor rsi, rdi
    rsi = t297;

    // 0x140f5515e: mov r8, r9
    r8 = v8764;

    // 0x140f55161: xor r8, rdi
    r8 = t298;

    // 0x140f55164: imul r8, rdi
    r8 = t299;

    // 0x140f55168: mov rcx, r8
    rcx = v8822;

    // 0x140f5516b: shr rcx, 0x3c
    rcx = t300;

    // 0x140f5516f: mov r11, r8
    r11 = v8822;

    // 0x140f55172: shr r11, 0x20
    r11 = t301;

    // 0x140f55176: shr r11, cl
    r11 = t302;

    // 0x140f55179: imul rsi, rdx
    rsi = t303;

    // 0x140f5517d: xor r11, r8
    r11 = t304;

    // 0x140f55180: imul r11, rdi
    r11 = t305;

    // 0x140f55184: xor r11, rsi
    r11 = t306;

    // 0x140f55198: xor rcx, r11
    rcx = t307;

    // 0x140f551a5: add rdx, rcx
    rdx = t308;

    // 0x140f551a8: mov rsi, qword ptr [rbp - 0x60]
    rsi = v2831;

    // 0x140f551ac: sub rsi, r9
    rsi = t309;

    // 0x140f551af: imul rsi, r10
    rsi = v8905;

    // 0x140f551b3: add rsi, r9
    rsi = t310;

    // 0x140f551bd: mov edi, edx
    rdi = t311;

    // 0x140f551c4: and edi, esi
    rdi = t312;

    // 0x140f551c6: lea ecx, [r14 + rdx]
    rcx = t313;

    // 0x140f551ca: and ecx, esi
    rcx = t314;

    // 0x140f551cc: mov r8, r14
    r8 = v8467;

    // 0x140f551d3: mov r9, rdx
    r9 = v8895;

    // 0x140f551d6: shr r9, 0x15
    r9 = t315;

    // 0x140f551da: mov ebx, r9d
    rbx = t316;

    // 0x140f551dd: and ebx, esi
    rbx = t317;

    // 0x140f551e9: seta sil
    rsi = t318;

    // 0x140f551ed: add r8d, esi
    r8 = t319;

    // 0x140f551f0: add r9d, r8d
    r9 = t320;

    // 0x140f551f3: mov r11d, r9d
    r11 = t320;

    // 0x140f551f6: shl r9, 0x15
    r9 = t321;

    // 0x140f551fa: or rcx, r9
    rcx = t322;

    // 0x140f551fd: and r11d, r15d
    r11 = t323;

    // 0x140f55200: mov r12, r14
    r12 = v8467;

    // 0x140f55207: mov r10, rdx
    r10 = v8895;

    // 0x140f5520a: shr r10, 0x2a
    r10 = t324;

    // 0x140f5520e: mov r9d, r10d
    r9 = t325;

    // 0x140f55211: and r9d, r15d
    r9 = t326;

    // 0x140f55219: seta dil
    rdi = t327;

    // 0x140f55226: sete bl
    rbx = t328;

    // 0x140f55229: mov r8d, ebx
    r8 = t329;

    // 0x140f5522c: and r8d, esi
    r8 = t330;

    // 0x140f5522f: or r8d, edi
    r8 = t331;

    // 0x140f55232: add r8d, r12d
    r8 = t332;

    // 0x140f55235: add r10d, r8d
    r10 = t333;

    // 0x140f55238: mov r11d, r10d
    r11 = t333;

    // 0x140f5523b: shl r10, 0x2a
    r10 = t334;

    // 0x140f55249: and rcx, r12
    rcx = t335;

    // 0x140f5524c: or rcx, r10
    rcx = t336;

    // 0x140f5524f: mov r10, r14
    r10 = v8467;

    // 0x140f55256: shr rdx, 0x3f
    rdx = t337;

    // 0x140f5525a: xor r10d, edx
    r10 = t338;

    // 0x140f5525d: and r11d, r15d
    r11 = t339;

    // 0x140f55263: seta dl
    rdx = t340;

    // 0x140f55266: and bl, sil
    rbx = t341;

    // 0x140f55269: or dil, bl
    rdi = t342;

    // 0x140f55273: sete bl
    rbx = t343;

    // 0x140f55276: and bl, dil
    rbx = t344;

    // 0x140f55279: or bl, dl
    rbx = t345;

    // 0x140f5527b: xor bl, r10b
    rbx = t346;

    // 0x140f5527e: movzx edx, bl
    rdx = t347;

    // 0x140f55281: shl rdx, 0x3f
    rdx = t348;

    // 0x140f55285: btr rcx, 0x3f
    rcx = t349;

    // 0x140f5528a: or rcx, rdx
    rcx = t350;

    // 0x140f5528d: mov rdx, r14
    rdx = v8467;

    // 0x140f55290: sub rdx, rcx
    rdx = t351;

    // 0x140f5529d: imul rdx, rcx
    rdx = t352;

    // 0x140f552a1: add rdx, qword ptr [rbp - 0x10]
    rdx = t353;

    // 0x140f552a9: add rdx, rax
    rdx = v8739;

    // 0x140f552ce: mov rdx, rcx
    rdx = v9339;

    // 0x140f552d5: mov r15, qword ptr [rbp - 0x28]
    r15 = v5631;

    // 0x140f552d9: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v2974;

    // 0x140f552e0: imul r15, rcx
    r15 = t354;

    // 0x140f552ee: imul r12, r15
    r12 = t355;

    // 0x140f552fc: imul r15, rax
    r15 = t356;

    // 0x140f55300: add r15, rcx
    r15 = t357;

    // 0x140f55303: mov rax, r12
    rax = v9370;

    // 0x140f55306: sub rax, rcx
    rax = t358;

    // 0x140f55309: add rax, rdx
    rax = t359;

    // 0x140f55311: add r15, rax
    r15 = v9380;

    // 0x140f55314: sub r12, rax
    r12 = v9370;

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
    rsi = t360;

    // 0x140f5542a: mov r8, qword ptr [rbp - 0xb8]
    r8 = v9428;

    // 0x140f55431: sub rsi, r8
    rsi = v9838;

    // 0x140f55434: add rsi, rcx
    rsi = t361;

    // 0x140f55440: add rsi, rax
    rsi = v9856;

    // 0x140f55443: mov rax, rdi
    rax = v9836;

    // 0x140f55450: imul rax, rcx
    rax = t362;

    // 0x140f55454: add rax, r12
    rax = t363;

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

    // 0x140f554a7: imul rsi, rax
    rsi = v9971;

    // 0x140f554ae: mov rdx, rcx
    rdx = v9995;

    // 0x140f554cc: sub rax, rcx
    rax = v10015;

    // 0x140f554cf: add rsi, rcx
    rsi = v10031;

    // 0x140f554d6: add rsi, rax
    rsi = v10051;

    // 0x140f554dd: mov r9, qword ptr [rbp - 0x28]
    r9 = v5631;

    // 0x140f554e1: mov rcx, r9
    rcx = v10074;

    // 0x140f554e4: mov r8, qword ptr [rbp - 0x1b8]
    r8 = v3013;

    // 0x140f554eb: imul rcx, r8
    rcx = t364;

    // 0x140f554f9: imul rax, rcx
    rax = t365;

    // 0x140f554fd: mov rsi, rax
    rsi = v10086;

    // 0x140f55500: sub rsi, r8
    rsi = t366;

    // 0x140f55503: add rsi, qword ptr [rbp - 0x10]
    rsi = t367;

    // 0x140f55511: imul rcx, rdx
    rcx = t368;

    // 0x140f55515: add rcx, r8
    rcx = t369;

    // 0x140f5551d: add rcx, rsi
    rcx = v10114;

    // 0x140f55520: sub rax, rsi
    rax = v10086;

    // 0x140f5552d: imul rsi, r8
    rsi = t370;

    // 0x140f55531: add rsi, rax
    rsi = t371;

    // 0x140f55543: xor rdi, qword ptr [rbp - 0xc0]
    rdi = t372;

    // 0x140f5554d: imul rdx, rdi
    rdx = t373;

    // 0x140f55551: mov rdi, rax
    rdi = v10134;

    // 0x140f55554: sub rax, r8
    rax = t374;

    // 0x140f55557: add rax, rdx
    rax = t375;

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
    r15 = t376;

    // 0x140f5557e: add r15, rcx
    r15 = v10226;

    // 0x140f55581: mov rcx, r9
    rcx = v10074;

    // 0x140f55584: or rcx, qword ptr [rbp - 0x30]
    rcx = v10264;

    // 0x140f55588: or rcx, qword ptr [rbp - 0xc8]
    rcx = v10266;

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
    rbx = t124;

    // 0x140f55671: and bl, byte ptr [rbp - 1]
    rbx = t385;

    // 0x140f55674: and bl, byte ptr [rbp - 3]
    rbx = t386;

    // 0x140f55677: or bl, dil
    rbx = t387;

    // 0x140f5567a: movzx edi, bl
    rdi = t388;

    // 0x140f5568c: mul rdx
    rax = v10436;

    // 0x140f5568f: add rdx, r8
    rdx = v10564;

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

    // 0x140f5588e: add rax, rsi
    rax = v11213;

    // 0x140f55891: add rsi, rdx
    rsi = v11209;

    // 0x140f55894: mov rdx, rdi
    rdx = v11205;

    // 0x140f55897: sub rdx, rsi
    rdx = t434;

    // 0x140f5589a: mov rcx, qword ptr [rbp - 0x60]
    rcx = v2831;

    // 0x140f5589e: sub rcx, rax
    rcx = t435;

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
    rsi = t436;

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
    rsi = t437;

    // 0x140f55975: add rax, rsi
    rax = t438;

    // 0x140f5597c: add rcx, rdx
    rcx = t439;

    // 0x140f5597f: mov rdx, rcx
    rdx = v11525;

    // 0x140f5598c: add rcx, rdx
    rcx = t440;

    // 0x140f5598f: add rcx, rax
    rcx = v11537;

    // 0x140f559a4: imul rax, r14
    rax = t441;

    // 0x140f559b2: add rcx, rax
    rcx = t442;

    // 0x140f559bd: sub rax, rcx
    rax = v11566;

    // 0x140f559ca: lea rsi, [rax + rdx]
    rsi = t443;

    // 0x140f559d2: sub rax, rsi
    rax = v11584;

    // 0x140f559df: add rdi, rax
    rdi = t444;

    // 0x140f559e6: sub rax, rdi
    rax = v11600;

    // 0x140f559e9: add rdx, rax
    rdx = t445;

    // 0x140f559f0: sub rax, rdx
    rax = v11622;

    // 0x140f559fd: add r8, rax
    r8 = t446;

    // 0x140f55a0e: mov r10, r14
    r10 = v11207;

    // 0x140f55a11: imul r10, r9
    r10 = t447;

    // 0x140f55a15: sub rax, r8
    rax = v11642;

    // 0x140f55a18: add rax, r9
    rax = t448;

    // 0x140f55a1f: add r10, qword ptr [rbp - 0xf0]
    r10 = t449;

    // 0x140f55a26: add r10, rcx
    r10 = v11692;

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
    rax = t450;

    // 0x140f55a45: add rax, r11
    rax = t451;

    // 0x140f55a4f: pop rbp
    rbp = v2057;

    // 0x140432034: mov rsp, r12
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

    // 0x140025768: mov rax, rcx
    rax = v11792;

    // 0x14002576b: movabs r8, 0xff51afd7ed558ccd
    r8 = 0xff51afd7ed558ccd;

    // 0x140025775: mov r9, rdx
    r9 = v11848;

    // 0x140025778: imul r9, r8
    r9 = t452;

    // 0x14002577c: mov r10, r9
    r10 = v11908;

    // 0x14002577f: shr r10, 0x20
    r10 = t453;

    // 0x140025783: mov rcx, r9
    rcx = v11908;

    // 0x140025786: shr rcx, 0x3c
    rcx = t454;

    // 0x14002578a: shr r10, cl
    r10 = t455;

    // 0x14002578d: xor r10, r9
    r10 = t456;

    // 0x140025790: imul r10, r8
    r10 = t457;

    // 0x140025794: xor r10, rdx
    r10 = t458;

    // 0x140025797: mov bl, byte ptr [rax + 8]
    rbx = t459;

    // 0x14002579a: mov rsi, qword ptr gs:[0x188]
    rsi = 0x0;

    // 0x1400257ad: imul rax, r10
    rax = t460;

    // 0x1400257bb: xor rcx, rdx
    rcx = t461;

    // 0x1400257be: xor rcx, rax
    rcx = t462;

    // 0x1400257cb: imul rax, r10
    rax = t463;

    // 0x1400257d6: sub rdx, rax
    rdx = t464;

    // 0x1400257d9: call rdx
    rsp = 0x7fff001fefb8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t465;
    *(uint8_t*)0x7fff001fee4e = t466;
    *(uint8_t*)0x7fff001fee4d = t467;
    *(uint8_t*)0x7fff001fee4c = t468;
    *(uint8_t*)0x7fff001fee4b = t469;
    *(uint8_t*)0x7fff001fee4a = t470;
    *(uint8_t*)0x7fff001fee49 = t471;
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
    *(uint8_t*)0x7fff001fee77 = t472;
    *(uint8_t*)0x7fff001fee76 = t473;
    *(uint8_t*)0x7fff001fee75 = t474;
    *(uint8_t*)0x7fff001fee74 = t475;
    *(uint8_t*)0x7fff001fee73 = t476;
    *(uint8_t*)0x7fff001fee72 = t477;
    *(uint8_t*)0x7fff001fee71 = t478;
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
    *(uint8_t*)0x7fff001fee97 = t479;
    *(uint8_t*)0x7fff001fee96 = t480;
    *(uint8_t*)0x7fff001fee95 = t481;
    *(uint8_t*)0x7fff001fee94 = t482;
    *(uint8_t*)0x7fff001fee93 = t483;
    *(uint8_t*)0x7fff001fee92 = t484;
    *(uint8_t*)0x7fff001fee91 = t485;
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
    *(uint8_t*)0x7fff001feecf = t486;
    *(uint8_t*)0x7fff001feece = t487;
    *(uint8_t*)0x7fff001feecd = t488;
    *(uint8_t*)0x7fff001feecc = t489;
    *(uint8_t*)0x7fff001feecb = t490;
    *(uint8_t*)0x7fff001feeca = t491;
    *(uint8_t*)0x7fff001feec9 = t492;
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
    *(uint8_t*)0x7fff001fee27 = t493;
    *(uint8_t*)0x7fff001fee26 = t494;
    *(uint8_t*)0x7fff001fee25 = t495;
    *(uint8_t*)0x7fff001fee24 = t496;
    *(uint8_t*)0x7fff001fee23 = t497;
    *(uint8_t*)0x7fff001fee22 = t498;
    *(uint8_t*)0x7fff001fee21 = t499;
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
    *(uint8_t*)0x7fff001fef2f = t500;
    *(uint8_t*)0x7fff001fef2e = t501;
    *(uint8_t*)0x7fff001fef2d = t502;
    *(uint8_t*)0x7fff001fef2c = t503;
    *(uint8_t*)0x7fff001fef2b = t504;
    *(uint8_t*)0x7fff001fef2a = t505;
    *(uint8_t*)0x7fff001fef29 = t506;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t507;
    *(uint8_t*)0x7fff001fef3e = t508;
    *(uint8_t*)0x7fff001fef3d = t509;
    *(uint8_t*)0x7fff001fef3c = t510;
    *(uint8_t*)0x7fff001fef3b = t511;
    *(uint8_t*)0x7fff001fef3a = t512;
    *(uint8_t*)0x7fff001fef39 = t513;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t514;
    *(uint8_t*)0x7fff001fef46 = t515;
    *(uint8_t*)0x7fff001fef45 = t516;
    *(uint8_t*)0x7fff001fef44 = t517;
    *(uint8_t*)0x7fff001fef43 = t518;
    *(uint8_t*)0x7fff001fef42 = t519;
    *(uint8_t*)0x7fff001fef41 = t520;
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
    *(uint8_t*)0x7fff001fef67 = t521;
    *(uint8_t*)0x7fff001fef66 = t522;
    *(uint8_t*)0x7fff001fef65 = t523;
    *(uint8_t*)0x7fff001fef64 = t524;
    *(uint8_t*)0x7fff001fef63 = t525;
    *(uint8_t*)0x7fff001fef62 = t526;
    *(uint8_t*)0x7fff001fef61 = t527;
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
    *(uint8_t*)0x7fff001fef97 = t528;
    *(uint8_t*)0x7fff001fef96 = t529;
    *(uint8_t*)0x7fff001fef95 = t530;
    *(uint8_t*)0x7fff001fef94 = t531;
    *(uint8_t*)0x7fff001fef93 = t532;
    *(uint8_t*)0x7fff001fef92 = t533;
    *(uint8_t*)0x7fff001fef91 = t534;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t535;
    *(uint8_t*)0x7fff001fef9e = t536;
    *(uint8_t*)0x7fff001fef9d = t537;
    *(uint8_t*)0x7fff001fef9c = t538;
    *(uint8_t*)0x7fff001fef9b = t539;
    *(uint8_t*)0x7fff001fef9a = t540;
    *(uint8_t*)0x7fff001fef99 = t541;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t542;
    *(uint8_t*)0x7fff001fefb6 = t543;
    *(uint8_t*)0x7fff001fefb5 = t544;
    *(uint8_t*)0x7fff001fefb4 = t545;
    *(uint8_t*)0x7fff001fefb3 = t546;
    *(uint8_t*)0x7fff001fefb2 = t547;
    *(uint8_t*)0x7fff001fefb1 = t548;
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

    // 0x14038fe94: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141b6dfdd: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141b6dfee: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140f53e07: push rbp
    *(uint8_t*)0x7fff001fee37 = t521;
    *(uint8_t*)0x7fff001fee36 = t522;
    *(uint8_t*)0x7fff001fee35 = t523;
    *(uint8_t*)0x7fff001fee34 = t524;
    *(uint8_t*)0x7fff001fee33 = t525;
    *(uint8_t*)0x7fff001fee32 = t526;
    *(uint8_t*)0x7fff001fee31 = t527;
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
    *(uint8_t*)0x7fff001fedc7 = t549;
    *(uint8_t*)0x7fff001fedc6 = t550;
    *(uint8_t*)0x7fff001fedc5 = t551;
    *(uint8_t*)0x7fff001fedc4 = t552;
    *(uint8_t*)0x7fff001fedc3 = t553;
    *(uint8_t*)0x7fff001fedc2 = t554;
    *(uint8_t*)0x7fff001fedc1 = t555;
    *(uint64_t*)0x7fff001fedc0 = v2805;

    // 0x140f53e2b: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t556;
    *(uint8_t*)0x7fff001fed6e = t557;
    *(uint8_t*)0x7fff001fed6d = t558;
    *(uint8_t*)0x7fff001fed6c = t559;
    *(uint8_t*)0x7fff001fed6b = t560;
    *(uint8_t*)0x7fff001fed6a = t561;
    *(uint8_t*)0x7fff001fed69 = t562;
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
    *(bytes<0>*)<sym> = 0xa5bffef89ce63f15;

    // 0x140f53e63: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xa5bffef89ce63f16;

    // 0x140f53e75: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001feda0 = v2881;

    // 0x140f53ea8: mov qword ptr [rbp - 0x88], r15
    *(uint8_t*)0x7fff001fedaf = t563;
    *(uint8_t*)0x7fff001fedae = t564;
    *(uint8_t*)0x7fff001fedad = t565;
    *(uint8_t*)0x7fff001fedac = t566;
    *(uint8_t*)0x7fff001fedab = t567;
    *(uint8_t*)0x7fff001fedaa = t568;
    *(uint8_t*)0x7fff001feda9 = t569;
    *(uint64_t*)0x7fff001feda8 = v2931;

    // 0x140f53ebb: mov qword ptr [rbp - 0x98], r11
    *(uint8_t*)0x7fff001fed9f = t570;
    *(uint8_t*)0x7fff001fed9e = t571;
    *(uint8_t*)0x7fff001fed9d = t572;
    *(uint8_t*)0x7fff001fed9c = t573;
    *(uint8_t*)0x7fff001fed9b = t574;
    *(uint8_t*)0x7fff001fed9a = t575;
    *(uint8_t*)0x7fff001fed99 = t576;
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
    *(uint8_t*)0x7fff001fed97 = t577;
    *(uint8_t*)0x7fff001fed96 = t578;
    *(uint8_t*)0x7fff001fed95 = t579;
    *(uint8_t*)0x7fff001fed94 = t580;
    *(uint8_t*)0x7fff001fed93 = t581;
    *(uint8_t*)0x7fff001fed92 = t582;
    *(uint8_t*)0x7fff001fed91 = t583;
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
    *(uint8_t*)0x7fff001fee1f = t584;
    *(uint8_t*)0x7fff001fee1e = t585;
    *(uint8_t*)0x7fff001fee1d = t586;
    *(uint8_t*)0x7fff001fee1c = t587;
    *(uint8_t*)0x7fff001fee1b = t588;
    *(uint8_t*)0x7fff001fee1a = t589;
    *(uint8_t*)0x7fff001fee19 = t590;
    *(uint64_t*)0x7fff001fee18 = v3000;

    // 0x140f53f03: mov qword ptr [rbp - 0x1b8], r10
    *(uint8_t*)0x7fff001fec7f = t591;
    *(uint8_t*)0x7fff001fec7e = t592;
    *(uint8_t*)0x7fff001fec7d = t593;
    *(uint8_t*)0x7fff001fec7c = t594;
    *(uint8_t*)0x7fff001fec7b = t595;
    *(uint8_t*)0x7fff001fec7a = t596;
    *(uint8_t*)0x7fff001fec79 = t597;
    *(uint64_t*)0x7fff001fec78 = v3013;

    // 0x140f53f12: mov qword ptr [rbp - 0x1c0], r9
    *(uint8_t*)0x7fff001fec77 = t598;
    *(uint8_t*)0x7fff001fec76 = t599;
    *(uint8_t*)0x7fff001fec75 = t600;
    *(uint8_t*)0x7fff001fec74 = t601;
    *(uint8_t*)0x7fff001fec73 = t602;
    *(uint8_t*)0x7fff001fec72 = t603;
    *(uint8_t*)0x7fff001fec71 = t604;
    *(uint64_t*)0x7fff001fec70 = v3026;

    // 0x140f53f21: mov qword ptr [rbp - 0xf8], r13
    *(uint8_t*)0x7fff001fed3f = t605;
    *(uint8_t*)0x7fff001fed3e = t606;
    *(uint8_t*)0x7fff001fed3d = t607;
    *(uint8_t*)0x7fff001fed3c = t608;
    *(uint8_t*)0x7fff001fed3b = t609;
    *(uint8_t*)0x7fff001fed3a = t610;
    *(uint8_t*)0x7fff001fed39 = t611;
    *(uint64_t*)0x7fff001fed38 = v3039;

    // 0x140f53f30: mov qword ptr [rbp - 0x1c8], r8
    *(uint8_t*)0x7fff001fec6f = t612;
    *(uint8_t*)0x7fff001fec6e = t613;
    *(uint8_t*)0x7fff001fec6d = t614;
    *(uint8_t*)0x7fff001fec6c = t615;
    *(uint8_t*)0x7fff001fec6b = t616;
    *(uint8_t*)0x7fff001fec6a = t617;
    *(uint8_t*)0x7fff001fec69 = t618;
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
    *(uint8_t*)0x7fff001fedb7 = t619;
    *(uint8_t*)0x7fff001fedb6 = t620;
    *(uint8_t*)0x7fff001fedb5 = t621;
    *(uint8_t*)0x7fff001fedb4 = t622;
    *(uint8_t*)0x7fff001fedb3 = t623;
    *(uint8_t*)0x7fff001fedb2 = t624;
    *(uint8_t*)0x7fff001fedb1 = t625;
    *(uint64_t*)0x7fff001fedb0 = v3091;

    // 0x140f53f61: mov qword ptr [rsi + rbx], r10
    *(uint8_t*)0x7fff001fec47 = t591;
    *(uint8_t*)0x7fff001fec46 = t592;
    *(uint8_t*)0x7fff001fec45 = t593;
    *(uint8_t*)0x7fff001fec44 = t594;
    *(uint8_t*)0x7fff001fec43 = t595;
    *(uint8_t*)0x7fff001fec42 = t596;
    *(uint8_t*)0x7fff001fec41 = t597;
    *(uint64_t*)0x7fff001fec40 = v3013;

    // 0x140f53f86: mov qword ptr [rsi + rbx], r15
    *(uint8_t*)0x7fff001fec47 = t563;
    *(uint8_t*)0x7fff001fec46 = t564;
    *(uint8_t*)0x7fff001fec45 = t565;
    *(uint8_t*)0x7fff001fec44 = t566;
    *(uint8_t*)0x7fff001fec43 = t567;
    *(uint8_t*)0x7fff001fec42 = t568;
    *(uint8_t*)0x7fff001fec41 = t569;
    *(uint64_t*)0x7fff001fec40 = v2931;

    // 0x140f53fab: mov qword ptr [rsi + rbx], rdi
    *(uint8_t*)0x7fff001fec47 = t584;
    *(uint8_t*)0x7fff001fec46 = t585;
    *(uint8_t*)0x7fff001fec45 = t586;
    *(uint8_t*)0x7fff001fec44 = t587;
    *(uint8_t*)0x7fff001fec43 = t588;
    *(uint8_t*)0x7fff001fec42 = t589;
    *(uint8_t*)0x7fff001fec41 = t590;
    *(uint64_t*)0x7fff001fec40 = v3000;

    // 0x140f53fd4: mov qword ptr [rsi + rbx], rax
    *(uint64_t*)0x7fff001fec40 = v3230;

    // 0x140f53ff9: mov qword ptr [rsi + rbx], r11
    *(uint8_t*)0x7fff001fec47 = t570;
    *(uint8_t*)0x7fff001fec46 = t571;
    *(uint8_t*)0x7fff001fec45 = t572;
    *(uint8_t*)0x7fff001fec44 = t573;
    *(uint8_t*)0x7fff001fec43 = t574;
    *(uint8_t*)0x7fff001fec42 = t575;
    *(uint8_t*)0x7fff001fec41 = t576;
    *(uint64_t*)0x7fff001fec40 = v2948;

    // 0x140f5401e: mov qword ptr [rsi + rbx], r8
    *(uint8_t*)0x7fff001fec47 = t612;
    *(uint8_t*)0x7fff001fec46 = t613;
    *(uint8_t*)0x7fff001fec45 = t614;
    *(uint8_t*)0x7fff001fec44 = t615;
    *(uint8_t*)0x7fff001fec43 = t616;
    *(uint8_t*)0x7fff001fec42 = t617;
    *(uint8_t*)0x7fff001fec41 = t618;
    *(uint64_t*)0x7fff001fec40 = v3052;

    // 0x140f54043: mov qword ptr [rsi + rbx], r9
    *(uint8_t*)0x7fff001fec47 = t598;
    *(uint8_t*)0x7fff001fec46 = t599;
    *(uint8_t*)0x7fff001fec45 = t600;
    *(uint8_t*)0x7fff001fec44 = t601;
    *(uint8_t*)0x7fff001fec43 = t602;
    *(uint8_t*)0x7fff001fec42 = t603;
    *(uint8_t*)0x7fff001fec41 = t604;
    *(uint64_t*)0x7fff001fec40 = v3026;

    // 0x140f54068: mov qword ptr [rsi + rbx], r13
    *(uint8_t*)0x7fff001fec47 = t605;
    *(uint8_t*)0x7fff001fec46 = t606;
    *(uint8_t*)0x7fff001fec45 = t607;
    *(uint8_t*)0x7fff001fec44 = t608;
    *(uint8_t*)0x7fff001fec43 = t609;
    *(uint8_t*)0x7fff001fec42 = t610;
    *(uint8_t*)0x7fff001fec41 = t611;
    *(uint64_t*)0x7fff001fec40 = v3039;

    // 0x140f54093: mov qword ptr [rbp - 0x198], rax
    *(uint8_t*)0x7fff001fec9f = 0x1c;
    *(uint8_t*)0x7fff001fec9e = 0x65;
    *(uint8_t*)0x7fff001fec9d = 0xc5;
    *(uint8_t*)0x7fff001fec9c = 0xff;
    *(uint8_t*)0x7fff001fec9b = 0x9e;
    *(uint8_t*)0x7fff001fec9a = 0xbb;
    *(uint8_t*)0x7fff001fec99 = 0xfd;
    *(uint64_t*)0x7fff001fec98 = v3432;

    // 0x140f540af: mov qword ptr [rax + rbx], rsi
    *(uint64_t*)0x7fff001fec40 = v3422;

    // 0x140f540c0: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v3481;

    // 0x140f540ef: mov qword ptr [r8 + rbx], rdi
    *(uint64_t*)0x7fff001fec40 = v3533;

    // 0x140f54148: cmp rdx, rdi
    *(bytes<0>*)<sym> = 0xc1a75533ec0fa100;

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
    *(bytes<0>*)<sym> = 0xf8b3ed4dbec3de5e;

    // 0x140f5416b: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v3660;

    // 0x140f54172: mov qword ptr [rcx + rbx], r8
    *(uint64_t*)0x7fff001fec40 = v3590;

    // 0x140f54180: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0xf8b3ed4dbec3de5d;

    // 0x140f541d6: mov qword ptr [rbp - 0x50], r14
    *(uint64_t*)0x7fff001fede0 = v2879;

    // 0x140f54201: mov qword ptr [rbp - 0x58], rbx
    *(uint64_t*)0x7fff001fedd8 = v3842;

    // 0x140f54215: mov qword ptr [rbp - 0x178], rbx
    *(uint8_t*)0x7fff001fecbf = 0x53;
    *(uint8_t*)0x7fff001fecbe = 0x12;
    *(uint8_t*)0x7fff001fecbd = 0xae;
    *(uint8_t*)0x7fff001fecbc = 0x9e;
    *(uint8_t*)0x7fff001fecbb = 0x2b;
    *(uint8_t*)0x7fff001fecba = 0xe8;
    *(uint8_t*)0x7fff001fecb9 = 0x67;
    *(uint64_t*)0x7fff001fecb8 = v3870;

    // 0x140f5421f: mov qword ptr [rbp - 0x170], r8
    *(uint8_t*)0x7fff001fecc7 = 0xac;
    *(uint8_t*)0x7fff001fecc6 = 0xec;
    *(uint8_t*)0x7fff001fecc5 = 0xd1;
    *(uint8_t*)0x7fff001fecc4 = 0x62;
    *(uint8_t*)0x7fff001fecc3 = 0xd3;
    *(uint8_t*)0x7fff001fecc2 = 0xf7;
    *(uint8_t*)0x7fff001fecc1 = 0xa8;
    *(uint64_t*)0x7fff001fecc0 = v3863;

    // 0x140f5423d: mov qword ptr [rbp - 0x180], r8
    *(uint8_t*)0x7fff001fecb7 = 0x19;
    *(uint8_t*)0x7fff001fecb6 = 0x67;
    *(uint8_t*)0x7fff001fecb5 = 0xbf;
    *(uint8_t*)0x7fff001fecb4 = 0xb3;
    *(uint8_t*)0x7fff001fecb3 = 0x6b;
    *(uint8_t*)0x7fff001fecb2 = 0x89;
    *(uint8_t*)0x7fff001fecb1 = 0xeb;
    *(uint64_t*)0x7fff001fecb0 = v3924;

    // 0x140f54251: mov qword ptr [r8 + rsi], r10
    *(uint64_t*)0x7fff001fec40 = v3943;

    // 0x140f5428c: mov qword ptr [rbp - 0x190], r11
    *(uint8_t*)0x7fff001feca7 = 0xc2;
    *(uint8_t*)0x7fff001feca6 = 0x9;
    *(uint8_t*)0x7fff001feca5 = 0x84;
    *(uint8_t*)0x7fff001feca4 = 0x92;
    *(uint8_t*)0x7fff001feca3 = 0xd2;
    *(uint8_t*)0x7fff001feca2 = 0xfa;
    *(uint8_t*)0x7fff001feca1 = 0x28;
    *(uint64_t*)0x7fff001feca0 = v4015;

    // 0x140f542a3: mov qword ptr [rbp - 0x1a0], r10
    *(uint8_t*)0x7fff001fec97 = 0xc4;
    *(uint8_t*)0x7fff001fec96 = 0xa8;
    *(uint8_t*)0x7fff001fec95 = 0xc0;
    *(uint8_t*)0x7fff001fec94 = 0x34;
    *(uint8_t*)0x7fff001fec93 = 0x69;
    *(uint8_t*)0x7fff001fec92 = 0x79;
    *(uint8_t*)0x7fff001fec91 = 0xfb;
    *(uint64_t*)0x7fff001fec90 = v4042;

    // 0x140f542ae: mov qword ptr [rbp - 0x1a8], r8
    *(uint8_t*)0x7fff001fec8f = 0xff;
    *(uint8_t*)0x7fff001fec8e = 0xff;
    *(uint8_t*)0x7fff001fec8d = 0xff;
    *(uint8_t*)0x7fff001fec8c = 0xff;
    *(uint8_t*)0x7fff001fec8b = 0xff;
    *(uint8_t*)0x7fff001fec8a = 0xff;
    *(uint8_t*)0x7fff001fec89 = 0xff;
    *(uint64_t*)0x7fff001fec88 = v4061;

    // 0x140f542cd: movdqu xmmword ptr [r8 + rsi], xmm0
    *(uint8_t*)0x7fff001fec4f = 0xff;
    *(uint8_t*)0x7fff001fec4e = 0xff;
    *(uint8_t*)0x7fff001fec4d = 0xff;
    *(uint8_t*)0x7fff001fec4c = 0xff;
    *(uint8_t*)0x7fff001fec4b = 0xff;
    *(uint8_t*)0x7fff001fec4a = 0xff;
    *(uint8_t*)0x7fff001fec49 = 0xff;
    *(uint8_t*)0x7fff001fec48 = 0xff;
    *(uint8_t*)0x7fff001fec47 = 0xc4;
    *(uint8_t*)0x7fff001fec46 = 0xa8;
    *(uint8_t*)0x7fff001fec45 = 0xc0;
    *(uint8_t*)0x7fff001fec44 = 0x34;
    *(uint128_t*)0x7fff001fec40 = 0xffffffffffffffffc4a8c0346979fb14;

    // 0x140f5439e: mov dword ptr [r8 + rsi], ecx
    *(uint8_t*)0x7fff001fec43 = 0xba;
    *(uint8_t*)0x7fff001fec42 = 0xe6;
    *(uint8_t*)0x7fff001fec41 = 0x5;
    *(uint32_t*)0x7fff001fec40 = 0xbae6051d;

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
    *(uint8_t*)0x7fff001fee17 = t626;
    *(uint8_t*)0x7fff001fee16 = t627;
    *(uint8_t*)0x7fff001fee15 = t628;
    *(uint8_t*)0x7fff001fee14 = t629;
    *(uint8_t*)0x7fff001fee13 = t630;
    *(uint8_t*)0x7fff001fee12 = t631;
    *(uint8_t*)0x7fff001fee11 = t632;
    *(uint64_t*)0x7fff001fee10 = v4431;

    // 0x140f5448c: mov r13d, r15d
    *(bytes<0>*)<sym> = t633;

    // 0x140f5448f: mov dword ptr [rbp - 0x100], r15d
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint8_t*)0x7fff001fed30 = t634;
    *(uint32_t*)0x7fff001fed30 = t633;

    // 0x140f544d2: cmp r12, rcx
    *(bytes<0>*)<sym> = t635;

    // 0x140f544d9: mov dword ptr [rbp - 0xfc], r14d
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = t636;
    *(uint32_t*)0x7fff001fed34 = t637;

    // 0x140f544f4: and eax, r14d
    *(bytes<0>*)<sym> = t638;

    // 0x140f54514: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0xc4;
    *(uint8_t*)0x7fff001fed1e = 0xa8;
    *(uint8_t*)0x7fff001fed1d = 0xc0;
    *(uint8_t*)0x7fff001fed1c = 0x34;
    *(uint8_t*)0x7fff001fed1b = 0xba;
    *(uint8_t*)0x7fff001fed1a = 0xe6;
    *(uint8_t*)0x7fff001fed19 = 0x5;
    *(uint64_t*)0x7fff001fed18 = v4740;

    // 0x140f5456d: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = t639;
    *(uint8_t*)0x7fff001fedce = t640;
    *(uint8_t*)0x7fff001fedcd = t641;
    *(uint8_t*)0x7fff001fedcc = t642;
    *(uint8_t*)0x7fff001fedcb = t643;
    *(uint8_t*)0x7fff001fedca = t644;
    *(uint8_t*)0x7fff001fedc9 = t645;
    *(uint64_t*)0x7fff001fedc8 = v4722;

    // 0x140f5457f: mov qword ptr [rbp - 0x188], r9
    *(uint8_t*)0x7fff001fecaf = 0xc4;
    *(uint8_t*)0x7fff001fecae = 0xa8;
    *(uint8_t*)0x7fff001fecad = 0xc0;
    *(uint8_t*)0x7fff001fecac = 0x34;
    *(uint8_t*)0x7fff001fecab = 0xba;
    *(uint8_t*)0x7fff001fecaa = 0xe6;
    *(uint8_t*)0x7fff001feca9 = 0x5;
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
    *(uint8_t*)0x7fff001fecdc = 0x1;
    *(uint8_t*)0x7fff001fecdb = 0x40;
    *(uint8_t*)0x7fff001fecda = 0x2;
    *(uint8_t*)0x7fff001fecd9 = 0x57;
    *(uint64_t*)0x7fff001fecd8 = v5235;

    // 0x140f54745: mov qword ptr [rbp - 0x168], r14
    *(uint8_t*)0x7fff001feccf = t646;
    *(uint8_t*)0x7fff001fecce = t647;
    *(uint8_t*)0x7fff001feccd = t648;
    *(uint8_t*)0x7fff001feccc = t649;
    *(uint8_t*)0x7fff001feccb = t650;
    *(uint8_t*)0x7fff001fecca = t651;
    *(uint8_t*)0x7fff001fecc9 = t652;
    *(uint64_t*)0x7fff001fecc8 = v5371;

    // 0x140f5476e: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v5422;

    // 0x140f547b4: mov qword ptr [rbp - 0xc0], rsi
    *(uint64_t*)0x7fff001fed70 = v5509;

    // 0x140f547fe: cmp r11, rcx
    *(bytes<0>*)<sym> = t653;

    // 0x140f54804: mov qword ptr [rbp - 0xb8], rax
    *(uint64_t*)0x7fff001fed78 = v5613;

    // 0x140f54813: and ecx, ebx
    *(bytes<0>*)<sym> = t654;

    // 0x140f54818: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t655;
    *(uint8_t*)0x7fff001fee0e = t656;
    *(uint8_t*)0x7fff001fee0d = t657;
    *(uint8_t*)0x7fff001fee0c = t658;
    *(uint8_t*)0x7fff001fee0b = t659;
    *(uint8_t*)0x7fff001fee0a = t660;
    *(uint8_t*)0x7fff001fee09 = t661;
    *(uint64_t*)0x7fff001fee08 = v5631;

    // 0x140f548b0: mov qword ptr [rbp - 0xa8], rcx
    *(uint64_t*)0x7fff001fed88 = v5804;

    // 0x140f548d1: mov qword ptr [rbp - 0xb0], rcx
    *(uint64_t*)0x7fff001fed80 = v5844;

    // 0x140f54917: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v5924;

    // 0x140f5491f: mov qword ptr [rbp - 0x38], r12
    *(uint8_t*)0x7fff001fedff = 0x91;
    *(uint8_t*)0x7fff001fedfe = 0xce;
    *(uint8_t*)0x7fff001fedfd = 0x8a;
    *(uint8_t*)0x7fff001fedfc = 0xbb;
    *(uint8_t*)0x7fff001fedfb = 0xbb;
    *(uint8_t*)0x7fff001fedfa = 0x9e;
    *(uint8_t*)0x7fff001fedf9 = 0x7c;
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
    *(bytes<0>*)<sym> = t662;

    // 0x140f54bd6: mov byte ptr [rbp - 2], al
    *(uint8_t*)0x7fff001fee2e = t663;
    *(uint8_t*)0x7fff001fee2e = t663;

    // 0x140f54c12: cmp r12, rcx
    *(bytes<0>*)<sym> = t664;

    // 0x140f54c19: mov byte ptr [rbp - 3], r8b
    *(uint8_t*)0x7fff001fee2d = t665;
    *(uint8_t*)0x7fff001fee2d = t665;

    // 0x140f54c4c: mov ebx, r8d
    *(bytes<0>*)<sym> = t666;

    // 0x140f54c5b: cmp r12, rcx
    *(bytes<0>*)<sym> = t667;

    // 0x140f54c61: mov byte ptr [rbp - 1], al
    *(uint8_t*)0x7fff001fee2f = t668;
    *(uint8_t*)0x7fff001fee2f = t668;

    // 0x140f54c8b: movzx ebx, bl
    *(bytes<0>*)<sym> = t669;
    *(bytes<0>*)<sym> = t670;

    // 0x140f54c8e: or ebx, dword ptr [rbp - 0x68]
    *(bytes<0>*)<sym> = t671;

    // 0x140f54c9c: mov qword ptr [rbp - 0x140], r8
    *(uint8_t*)0x7fff001fecf7 = t672;
    *(uint8_t*)0x7fff001fecf6 = t673;
    *(uint8_t*)0x7fff001fecf5 = t674;
    *(uint8_t*)0x7fff001fecf4 = t675;
    *(uint8_t*)0x7fff001fecf3 = t676;
    *(uint8_t*)0x7fff001fecf2 = t677;
    *(uint8_t*)0x7fff001fecf1 = t678;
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
    *(uint8_t*)0x7fff001fecff = t679;
    *(uint8_t*)0x7fff001fecfe = t680;
    *(uint8_t*)0x7fff001fecfd = t681;
    *(uint8_t*)0x7fff001fecfc = t682;
    *(uint8_t*)0x7fff001fecfb = t683;
    *(uint8_t*)0x7fff001fecfa = t684;
    *(uint8_t*)0x7fff001fecf9 = t685;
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
    *(bytes<0>*)<sym> = t686;

    // 0x140f54d37: and r11d, ebx
    *(bytes<0>*)<sym> = t687;

    // 0x140f54d3a: mov ecx, r10d
    *(bytes<0>*)<sym> = t686;

    // 0x140f54d3d: and ecx, 0x39cf6e0
    *(bytes<0>*)<sym> = t688;

    // 0x140f54d43: add ecx, ecx
    *(bytes<0>*)<sym> = t689;

    // 0x140f54d45: lea r14d, [r10 + 0x79cf6e0]
    *(bytes<0>*)<sym> = t690;

    // 0x140f54d4c: and r14d, ebx
    *(bytes<0>*)<sym> = t691;

    // 0x140f54d4f: neg ecx
    *(bytes<0>*)<sym> = t692;

    // 0x140f54d51: add ecx, r10d
    *(bytes<0>*)<sym> = t693;

    // 0x140f54d54: add ecx, 0x79cf6e0
    *(bytes<0>*)<sym> = t694;

    // 0x140f54d5a: and ecx, ebx
    *(bytes<0>*)<sym> = t695;

    // 0x140f54d63: mov edi, esi
    *(bytes<0>*)<sym> = t696;

    // 0x140f54d65: and edi, ebx
    *(bytes<0>*)<sym> = t697;

    // 0x140f54d71: and r9d, 0x6841e93
    *(bytes<0>*)<sym> = t698;

    // 0x140f54d7b: cmp ecx, r14d
    *(bytes<0>*)<sym> = t699;

    // 0x140f54d82: cmp r14d, r11d
    *(bytes<0>*)<sym> = t700;

    // 0x140f54d85: adc esi, 0x3420f49
    *(bytes<0>*)<sym> = t701;

    // 0x140f54d8e: sub r11d, r9d
    *(bytes<0>*)<sym> = t702;

    // 0x140f54d91: sub r11d, r10d
    *(bytes<0>*)<sym> = t703;

    // 0x140f54d9e: and r14d, ebx
    *(bytes<0>*)<sym> = t704;

    // 0x140f54da1: and esi, ebx
    *(bytes<0>*)<sym> = t705;

    // 0x140f54db1: and ebx, 0x3ea
    *(bytes<0>*)<sym> = t706;

    // 0x140f54db7: add r9d, r10d
    *(bytes<0>*)<sym> = t707;

    // 0x140f54dba: neg r9d
    *(bytes<0>*)<sym> = t708;

    // 0x140f54dc0: test r9d, 0x7ffffff
    *(bytes<0>*)<sym> = t709;

    // 0x140f54dcb: and r15d, r10d
    *(bytes<0>*)<sym> = t710;

    // 0x140f54dd1: cmp r14d, esi
    *(bytes<0>*)<sym> = t711;

    // 0x140f54dd8: or r9d, r15d
    *(bytes<0>*)<sym> = t712;

    // 0x140f54ddb: or r9d, ebx
    *(bytes<0>*)<sym> = t713;

    // 0x140f54dde: cmp esi, edi
    *(bytes<0>*)<sym> = t714;

    // 0x140f54de5: sub r11d, r9d
    *(bytes<0>*)<sym> = t715;

    // 0x140f54df5: add r11d, 0x3f5
    *(bytes<0>*)<sym> = t716;

    // 0x140f54e6f: mov qword ptr [rbp - 0x130], r13
    *(uint8_t*)0x7fff001fed07 = t717;
    *(uint8_t*)0x7fff001fed06 = t718;
    *(uint8_t*)0x7fff001fed05 = t719;
    *(uint8_t*)0x7fff001fed04 = t720;
    *(uint8_t*)0x7fff001fed03 = t721;
    *(uint8_t*)0x7fff001fed02 = t722;
    *(uint8_t*)0x7fff001fed01 = t723;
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
    *(uint8_t*)0x7fff001fed0f = t724;
    *(uint8_t*)0x7fff001fed0e = t725;
    *(uint8_t*)0x7fff001fed0d = t726;
    *(uint8_t*)0x7fff001fed0c = t727;
    *(uint8_t*)0x7fff001fed0b = t728;
    *(uint8_t*)0x7fff001fed0a = t729;
    *(uint8_t*)0x7fff001fed09 = t730;
    *(uint64_t*)0x7fff001fed08 = v7887;

    // 0x140f54ef7: mov ecx, r15d
    *(bytes<0>*)<sym> = t731;

    // 0x140f54efa: and ecx, r12d
    *(bytes<0>*)<sym> = t732;

    // 0x140f54f02: mov eax, r15d
    *(bytes<0>*)<sym> = t731;

    // 0x140f54f05: and eax, esi
    *(bytes<0>*)<sym> = t733;

    // 0x140f54f07: add eax, eax
    *(bytes<0>*)<sym> = t734;

    // 0x140f54f09: add esi, r15d
    *(bytes<0>*)<sym> = t735;

    // 0x140f54f0c: and esi, r12d
    *(bytes<0>*)<sym> = t736;

    // 0x140f54f0f: neg eax
    *(bytes<0>*)<sym> = t737;

    // 0x140f54f11: lea edi, [r15 + rax]
    *(bytes<0>*)<sym> = t738;

    // 0x140f54f15: add edi, 0x212da
    *(bytes<0>*)<sym> = t739;

    // 0x140f54f1b: and edi, r12d
    *(bytes<0>*)<sym> = t740;

    // 0x140f54f25: mov r13d, r10d
    *(bytes<0>*)<sym> = t741;

    // 0x140f54f28: and r13d, r12d
    *(bytes<0>*)<sym> = t742;

    // 0x140f54f32: and eax, 0x58fc0
    *(bytes<0>*)<sym> = t743;

    // 0x140f54f3a: cmp edi, esi
    *(bytes<0>*)<sym> = t744;

    // 0x140f54f40: cmp esi, ecx
    *(bytes<0>*)<sym> = t745;

    // 0x140f54f42: adc r10d, 0x2c7e0
    *(bytes<0>*)<sym> = t746;

    // 0x140f54f4c: sub ecx, eax
    *(bytes<0>*)<sym> = t747;

    // 0x140f54f4e: sub ecx, r8d
    *(bytes<0>*)<sym> = t748;

    // 0x140f54f5a: and edx, r12d
    *(bytes<0>*)<sym> = t749;

    // 0x140f54f64: mov r14d, r11d
    *(bytes<0>*)<sym> = t750;

    // 0x140f54f67: and r14d, r12d
    *(bytes<0>*)<sym> = t751;

    // 0x140f54f71: and esi, 0x1c987a
    *(bytes<0>*)<sym> = t752;

    // 0x140f54f77: and r10d, r12d
    *(bytes<0>*)<sym> = t753;

    // 0x140f54f7d: cmp edx, r10d
    *(bytes<0>*)<sym> = t754;

    // 0x140f54f86: or eax, r8d
    *(bytes<0>*)<sym> = t755;

    // 0x140f54f8c: mov eax, ecx
    *(bytes<0>*)<sym> = t756;

    // 0x140f54f8e: and eax, r8d
    *(bytes<0>*)<sym> = t757;

    // 0x140f54f91: or eax, r12d
    *(bytes<0>*)<sym> = t758;

    // 0x140f54f94: cmp r10d, r13d
    *(bytes<0>*)<sym> = t759;

    // 0x140f54f97: adc r11d, 0x1e4c3d
    *(bytes<0>*)<sym> = t760;

    // 0x140f54fa1: sub edx, esi
    *(bytes<0>*)<sym> = t761;

    // 0x140f54fa3: sub edx, eax
    *(bytes<0>*)<sym> = t762;

    // 0x140f54fc3: xor edx, dword ptr [rbp - 0x38]
    *(bytes<0>*)<sym> = t763;

    // 0x140f54fd5: and r10d, edx
    *(bytes<0>*)<sym> = t764;

    // 0x140f54fd8: and r11d, edx
    *(bytes<0>*)<sym> = t765;

    // 0x140f54fdb: cmp r14d, r11d
    *(bytes<0>*)<sym> = t766;

    // 0x140f54fea: or eax, esi
    *(bytes<0>*)<sym> = t767;

    // 0x140f54fec: neg eax
    *(bytes<0>*)<sym> = t768;

    // 0x140f54fee: test eax, 0x1fffff
    *(bytes<0>*)<sym> = t769;

    // 0x140f54ff9: cmp r10d, r11d
    *(bytes<0>*)<sym> = t770;

    // 0x140f55003: movzx eax, cl
    *(bytes<0>*)<sym> = t771;
    *(bytes<0>*)<sym> = t772;

    // 0x140f55012: mov qword ptr [rbp - 0xa8], rdi
    *(uint8_t*)0x7fff001fed8f = t773;
    *(uint8_t*)0x7fff001fed8e = t774;
    *(uint8_t*)0x7fff001fed8d = t775;
    *(uint8_t*)0x7fff001fed8c = t776;
    *(uint8_t*)0x7fff001fed8b = t777;
    *(uint8_t*)0x7fff001fed8a = t778;
    *(uint8_t*)0x7fff001fed89 = t779;
    *(uint64_t*)0x7fff001fed88 = v8411;

    // 0x140f5506d: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t780;
    *(uint8_t*)0x7fff001fedde = t781;
    *(uint8_t*)0x7fff001feddd = t782;
    *(uint8_t*)0x7fff001feddc = t783;
    *(uint8_t*)0x7fff001feddb = t784;
    *(uint8_t*)0x7fff001fedda = t785;
    *(uint8_t*)0x7fff001fedd9 = t786;
    *(uint64_t*)0x7fff001fedd8 = v8523;

    // 0x140f55098: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t787;
    *(uint8_t*)0x7fff001fedae = t788;
    *(uint8_t*)0x7fff001fedad = t789;
    *(uint8_t*)0x7fff001fedac = t790;
    *(uint8_t*)0x7fff001fedab = t791;
    *(uint8_t*)0x7fff001fedaa = t792;
    *(uint8_t*)0x7fff001feda9 = t793;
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
    *(uint8_t*)0x7fff001fedc7 = t794;
    *(uint8_t*)0x7fff001fedc6 = t795;
    *(uint8_t*)0x7fff001fedc5 = t796;
    *(uint8_t*)0x7fff001fedc4 = t797;
    *(uint8_t*)0x7fff001fedc3 = t798;
    *(uint8_t*)0x7fff001fedc2 = t799;
    *(uint8_t*)0x7fff001fedc1 = t800;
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
    *(uint8_t*)0x7fff001fee27 = t801;
    *(uint8_t*)0x7fff001fee26 = t802;
    *(uint8_t*)0x7fff001fee25 = t803;
    *(uint8_t*)0x7fff001fee24 = t804;
    *(uint8_t*)0x7fff001fee23 = t805;
    *(uint8_t*)0x7fff001fee22 = t806;
    *(uint8_t*)0x7fff001fee21 = t807;
    *(uint64_t*)0x7fff001fee20 = v8747;

    // 0x140f55187: mov qword ptr [rbp - 0xc0], r11
    *(uint8_t*)0x7fff001fed77 = t808;
    *(uint8_t*)0x7fff001fed76 = t809;
    *(uint8_t*)0x7fff001fed75 = t810;
    *(uint8_t*)0x7fff001fed74 = t811;
    *(uint8_t*)0x7fff001fed73 = t812;
    *(uint8_t*)0x7fff001fed72 = t813;
    *(uint8_t*)0x7fff001fed71 = t814;
    *(uint64_t*)0x7fff001fed70 = v8866;

    // 0x140f551b6: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = t815;
    *(uint8_t*)0x7fff001fed66 = t816;
    *(uint8_t*)0x7fff001fed65 = t817;
    *(uint8_t*)0x7fff001fed64 = t818;
    *(uint8_t*)0x7fff001fed63 = t819;
    *(uint8_t*)0x7fff001fed62 = t820;
    *(uint8_t*)0x7fff001fed61 = t821;
    *(uint64_t*)0x7fff001fed60 = v8917;

    // 0x140f551bd: mov edi, edx
    *(bytes<0>*)<sym> = t822;

    // 0x140f551c4: and edi, esi
    *(bytes<0>*)<sym> = t823;

    // 0x140f551c6: lea ecx, [r14 + rdx]
    *(bytes<0>*)<sym> = t824;

    // 0x140f551ca: and ecx, esi
    *(bytes<0>*)<sym> = t825;

    // 0x140f551da: mov ebx, r9d
    *(bytes<0>*)<sym> = t826;

    // 0x140f551dd: and ebx, esi
    *(bytes<0>*)<sym> = t827;

    // 0x140f551e7: cmp edi, ecx
    *(bytes<0>*)<sym> = t828;

    // 0x140f551ed: add r8d, esi
    *(bytes<0>*)<sym> = t829;

    // 0x140f551f0: add r9d, r8d
    *(bytes<0>*)<sym> = t830;

    // 0x140f551fd: and r11d, r15d
    *(bytes<0>*)<sym> = t831;

    // 0x140f5520e: mov r9d, r10d
    *(bytes<0>*)<sym> = t832;

    // 0x140f55211: and r9d, r15d
    *(bytes<0>*)<sym> = t833;

    // 0x140f55216: cmp ebx, r11d
    *(bytes<0>*)<sym> = t834;

    // 0x140f5521f: test r8d, 0x1fffff
    *(bytes<0>*)<sym> = t835;

    // 0x140f55229: mov r8d, ebx
    *(bytes<0>*)<sym> = t836;

    // 0x140f5522c: and r8d, esi
    *(bytes<0>*)<sym> = t837;

    // 0x140f5522f: or r8d, edi
    *(bytes<0>*)<sym> = t838;

    // 0x140f55232: add r8d, r12d
    *(bytes<0>*)<sym> = t839;

    // 0x140f55235: add r10d, r8d
    *(bytes<0>*)<sym> = t840;

    // 0x140f5525a: xor r10d, edx
    *(bytes<0>*)<sym> = t841;

    // 0x140f5525d: and r11d, r15d
    *(bytes<0>*)<sym> = t842;

    // 0x140f55260: cmp r9d, r11d
    *(bytes<0>*)<sym> = t843;

    // 0x140f5526c: test r8d, 0x1fffff
    *(bytes<0>*)<sym> = t844;

    // 0x140f5527e: movzx edx, bl
    *(bytes<0>*)<sym> = t845;
    *(bytes<0>*)<sym> = t846;

    // 0x140f552ac: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = t847;
    *(uint8_t*)0x7fff001feda6 = t848;
    *(uint8_t*)0x7fff001feda5 = t849;
    *(uint8_t*)0x7fff001feda4 = t850;
    *(uint8_t*)0x7fff001feda3 = t851;
    *(uint8_t*)0x7fff001feda2 = t852;
    *(uint8_t*)0x7fff001feda1 = t853;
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
    *(bytes<0>*)<sym> = 0xffe6051d;

    // 0x140f55357: cmp eax, edx
    *(bytes<0>*)<sym> = 0x1;

    // 0x140f55387: test r8d, 0x1fffff
    *(bytes<0>*)<sym> = 0x1a5d8;

    // 0x140f553a2: cmp eax, r11d
    *(bytes<0>*)<sym> = 0xffe1a5d8;

    // 0x140f553ab: cmp r14d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140f553eb: test r8d, 0x1fffff
    *(bytes<0>*)<sym> = 0x112a31;

    // 0x140f553f7: cmp eax, 0x3f
    *(bytes<0>*)<sym> = 0x112a31;

    // 0x140f55403: test esi, 0x1fffc1
    *(bytes<0>*)<sym> = 0xed5c0;

    // 0x140f5540f: cmp r11d, eax
    *(bytes<0>*)<sym> = 0xffeed5c0;

    // 0x140f55473: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t854;
    *(uint8_t*)0x7fff001fed96 = t855;
    *(uint8_t*)0x7fff001fed95 = t856;
    *(uint8_t*)0x7fff001fed94 = t857;
    *(uint8_t*)0x7fff001fed93 = t858;
    *(uint8_t*)0x7fff001fed92 = t859;
    *(uint8_t*)0x7fff001fed91 = t860;
    *(uint64_t*)0x7fff001fed90 = v9940;

    // 0x140f554d9: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v10055;

    // 0x140f555c2: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t861;
    *(uint8_t*)0x7fff001fed3e = t862;
    *(uint8_t*)0x7fff001fed3d = t863;
    *(uint8_t*)0x7fff001fed3c = t864;
    *(uint8_t*)0x7fff001fed3b = t865;
    *(uint8_t*)0x7fff001fed3a = t866;
    *(uint8_t*)0x7fff001fed39 = t867;
    *(uint64_t*)0x7fff001fed38 = v10329;

    // 0x140f55605: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = t868;
    *(uint8_t*)0x7fff001fee26 = t869;
    *(uint8_t*)0x7fff001fee25 = t870;
    *(uint8_t*)0x7fff001fee24 = t871;
    *(uint8_t*)0x7fff001fee23 = t872;
    *(uint8_t*)0x7fff001fee22 = t873;
    *(uint8_t*)0x7fff001fee21 = t874;
    *(uint64_t*)0x7fff001fee20 = v10393;

    // 0x140f55661: mov edi, dword ptr [rbp - 0xfc]
    *(bytes<0>*)<sym> = t637;

    // 0x140f5567a: movzx edi, bl
    *(bytes<0>*)<sym> = t875;
    *(bytes<0>*)<sym> = t876;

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
    *(bytes<0>*)<sym> = t877;

    // 0x140f556b4: and r14d, r9d
    *(bytes<0>*)<sym> = t878;

    // 0x140f556bd: mov edi, r10d
    *(bytes<0>*)<sym> = t877;

    // 0x140f556c0: and edi, r12d
    *(bytes<0>*)<sym> = t879;

    // 0x140f556c3: add edi, edi
    *(bytes<0>*)<sym> = t880;

    // 0x140f556c5: add r12d, r10d
    *(bytes<0>*)<sym> = t881;

    // 0x140f556c8: and r12d, r9d
    *(bytes<0>*)<sym> = t882;

    // 0x140f556cb: neg edi
    *(bytes<0>*)<sym> = t883;

    // 0x140f556cd: add edi, r10d
    *(bytes<0>*)<sym> = t884;

    // 0x140f556d0: add edi, 0x723264
    *(bytes<0>*)<sym> = t885;

    // 0x140f556d6: and edi, r9d
    *(bytes<0>*)<sym> = t886;

    // 0x140f556e0: mov ebx, r8d
    *(bytes<0>*)<sym> = t887;

    // 0x140f556e3: and ebx, r9d
    *(bytes<0>*)<sym> = t888;

    // 0x140f556ea: and r10d, 0x6486e0
    *(bytes<0>*)<sym> = t889;

    // 0x140f556f4: cmp edi, r12d
    *(bytes<0>*)<sym> = t890;

    // 0x140f55713: mov qword ptr [r13 + rsi], rax
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x2;
    *(uint8_t*)0x7fff001ff009 = 0x57;
    *(uint64_t*)0x7fff001ff008 = v10753;

    // 0x140f55718: cmp r12d, r14d
    *(bytes<0>*)<sym> = t891;

    // 0x140f5571b: adc r8d, 0xffb24370
    *(bytes<0>*)<sym> = t892;

    // 0x140f55725: sub r14d, r10d
    *(bytes<0>*)<sym> = t893;

    // 0x140f55728: sub r14d, r11d
    *(bytes<0>*)<sym> = t894;

    // 0x140f55735: and r12d, r9d
    *(bytes<0>*)<sym> = t895;

    // 0x140f55738: and r8d, r9d
    *(bytes<0>*)<sym> = t896;

    // 0x140f5574d: and eax, 0x1ca2d
    *(bytes<0>*)<sym> = t897;

    // 0x140f55755: cmp r12d, r8d
    *(bytes<0>*)<sym> = t898;

    // 0x140f5575c: or r10d, r11d
    *(bytes<0>*)<sym> = t899;

    // 0x140f5575f: neg r10d
    *(bytes<0>*)<sym> = t900;

    // 0x140f55765: test r10d, 0xffffff
    *(bytes<0>*)<sym> = t901;

    // 0x140f55770: and r14d, r11d
    *(bytes<0>*)<sym> = t902;

    // 0x140f55773: or r14d, r13d
    *(bytes<0>*)<sym> = t903;

    // 0x140f55776: add r14d, eax
    *(bytes<0>*)<sym> = t904;

    // 0x140f55779: cmp r8d, ebx
    *(bytes<0>*)<sym> = t905;

    // 0x140f5578a: mov qword ptr [r12], r11
    *(uint8_t*)0x7fff001fee47 = t906;
    *(uint8_t*)0x7fff001fee46 = t907;
    *(uint8_t*)0x7fff001fee45 = t908;
    *(uint8_t*)0x7fff001fee44 = t909;
    *(uint8_t*)0x7fff001fee43 = t910;
    *(uint8_t*)0x7fff001fee42 = t911;
    *(uint8_t*)0x7fff001fee41 = t912;
    *(uint64_t*)0x7fff001fee40 = v10946;

    // 0x140f55795: mov qword ptr [r12 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t913;
    *(uint8_t*)0x7fff001fee4e = t914;
    *(uint8_t*)0x7fff001fee4d = t915;
    *(uint8_t*)0x7fff001fee4c = t916;
    *(uint8_t*)0x7fff001fee4b = t917;
    *(uint8_t*)0x7fff001fee4a = t918;
    *(uint8_t*)0x7fff001fee49 = t919;
    *(uint64_t*)0x7fff001fee48 = v10959;

    // 0x140f5579e: mov qword ptr [r12 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t920;
    *(uint8_t*)0x7fff001fee76 = t921;
    *(uint8_t*)0x7fff001fee75 = t922;
    *(uint8_t*)0x7fff001fee74 = t923;
    *(uint8_t*)0x7fff001fee73 = t924;
    *(uint8_t*)0x7fff001fee72 = t925;
    *(uint8_t*)0x7fff001fee71 = t926;
    *(uint64_t*)0x7fff001fee70 = v10972;

    // 0x140f557aa: mov qword ptr [r12 + 0x48], rax
    *(uint8_t*)0x7fff001fee8f = t927;
    *(uint8_t*)0x7fff001fee8e = t928;
    *(uint8_t*)0x7fff001fee8d = t929;
    *(uint8_t*)0x7fff001fee8c = t930;
    *(uint8_t*)0x7fff001fee8b = t931;
    *(uint8_t*)0x7fff001fee8a = t932;
    *(uint8_t*)0x7fff001fee89 = t933;
    *(uint64_t*)0x7fff001fee88 = v10985;

    // 0x140f557b6: mov qword ptr [r12 + 0x50], rax
    *(uint8_t*)0x7fff001fee97 = t934;
    *(uint8_t*)0x7fff001fee96 = t935;
    *(uint8_t*)0x7fff001fee95 = t936;
    *(uint8_t*)0x7fff001fee94 = t937;
    *(uint8_t*)0x7fff001fee93 = t938;
    *(uint8_t*)0x7fff001fee92 = t939;
    *(uint8_t*)0x7fff001fee91 = t940;
    *(uint64_t*)0x7fff001fee90 = v10998;

    // 0x140f557bf: mov qword ptr [r12 + 0x88], rax
    *(uint8_t*)0x7fff001feecf = t941;
    *(uint8_t*)0x7fff001feece = t942;
    *(uint8_t*)0x7fff001feecd = t943;
    *(uint8_t*)0x7fff001feecc = t944;
    *(uint8_t*)0x7fff001feecb = t945;
    *(uint8_t*)0x7fff001feeca = t946;
    *(uint8_t*)0x7fff001feec9 = t947;
    *(uint64_t*)0x7fff001feec8 = v11011;

    // 0x140f557ce: mov qword ptr [r12 + 0xa8], rax
    *(uint8_t*)0x7fff001feeef = t948;
    *(uint8_t*)0x7fff001feeee = t949;
    *(uint8_t*)0x7fff001feeed = t950;
    *(uint8_t*)0x7fff001feeec = t951;
    *(uint8_t*)0x7fff001feeeb = t952;
    *(uint8_t*)0x7fff001feeea = t953;
    *(uint8_t*)0x7fff001feee9 = t954;
    *(uint64_t*)0x7fff001feee8 = v11024;

    // 0x140f557dd: mov qword ptr [r12 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t955;
    *(uint8_t*)0x7fff001fef2e = t956;
    *(uint8_t*)0x7fff001fef2d = t957;
    *(uint8_t*)0x7fff001fef2c = t958;
    *(uint8_t*)0x7fff001fef2b = t959;
    *(uint8_t*)0x7fff001fef2a = t960;
    *(uint8_t*)0x7fff001fef29 = t961;
    *(uint64_t*)0x7fff001fef28 = v11037;

    // 0x140f557e9: mov qword ptr [r12 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v11050;

    // 0x140f557f1: mov qword ptr [r12 + 0x100], r15
    *(uint8_t*)0x7fff001fef47 = t962;
    *(uint8_t*)0x7fff001fef46 = t963;
    *(uint8_t*)0x7fff001fef45 = t964;
    *(uint8_t*)0x7fff001fef44 = t965;
    *(uint8_t*)0x7fff001fef43 = t966;
    *(uint8_t*)0x7fff001fef42 = t967;
    *(uint8_t*)0x7fff001fef41 = t968;
    *(uint64_t*)0x7fff001fef40 = v10256;

    // 0x140f557f9: mov qword ptr [r12 + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t969;
    *(uint8_t*)0x7fff001fef66 = t970;
    *(uint8_t*)0x7fff001fef65 = t971;
    *(uint8_t*)0x7fff001fef64 = t972;
    *(uint8_t*)0x7fff001fef63 = t973;
    *(uint8_t*)0x7fff001fef62 = t974;
    *(uint8_t*)0x7fff001fef61 = t975;
    *(uint64_t*)0x7fff001fef60 = v10303;

    // 0x140f55808: mov qword ptr [r12 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t976;
    *(uint8_t*)0x7fff001fef96 = t977;
    *(uint8_t*)0x7fff001fef95 = t978;
    *(uint8_t*)0x7fff001fef94 = t979;
    *(uint8_t*)0x7fff001fef93 = t980;
    *(uint8_t*)0x7fff001fef92 = t981;
    *(uint8_t*)0x7fff001fef91 = t982;
    *(uint64_t*)0x7fff001fef90 = v11085;

    // 0x140f55814: mov qword ptr [r12 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t983;
    *(uint8_t*)0x7fff001fef9e = t984;
    *(uint8_t*)0x7fff001fef9d = t985;
    *(uint8_t*)0x7fff001fef9c = t986;
    *(uint8_t*)0x7fff001fef9b = t987;
    *(uint8_t*)0x7fff001fef9a = t988;
    *(uint8_t*)0x7fff001fef99 = t989;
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
    *(bytes<0>*)<sym> = t990;

    // 0x140f55845: add r9d, 0xffffe516
    *(bytes<0>*)<sym> = t991;

    // 0x140f558ec: mov qword ptr [r12 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t992;
    *(uint8_t*)0x7fff001fefb6 = t993;
    *(uint8_t*)0x7fff001fefb5 = t994;
    *(uint8_t*)0x7fff001fefb4 = t995;
    *(uint8_t*)0x7fff001fefb3 = t996;
    *(uint8_t*)0x7fff001fefb2 = t997;
    *(uint8_t*)0x7fff001fefb1 = t998;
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
    *(uint8_t*)0x7fff001fefe7 = t999;
    *(uint8_t*)0x7fff001fefe6 = t1000;
    *(uint8_t*)0x7fff001fefe5 = t1001;
    *(uint8_t*)0x7fff001fefe4 = t1002;
    *(uint8_t*)0x7fff001fefe3 = t1003;
    *(uint8_t*)0x7fff001fefe2 = t1004;
    *(uint8_t*)0x7fff001fefe1 = t1005;
    *(uint64_t*)0x7fff001fefe0 = v11545;

    // 0x140432037: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x43;
    *(uint8_t*)0x7fff001fee39 = 0x20;
    *(uint64_t*)0x7fff001fee38 = 0x14043203c;

    // 0x140432044: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x43;
    *(uint8_t*)0x7fff001feff9 = 0x20;
    *(uint64_t*)0x7fff001feff8 = 0x140432048;

    // 0x140025762: push rsi
    *(uint8_t*)0x7fff001feff7 = t1006;
    *(uint8_t*)0x7fff001feff6 = t1007;
    *(uint8_t*)0x7fff001feff5 = t1008;
    *(uint8_t*)0x7fff001feff4 = t1009;
    *(uint8_t*)0x7fff001feff3 = t1010;
    *(uint8_t*)0x7fff001feff2 = t1011;
    *(uint8_t*)0x7fff001feff1 = t1012;
    *(uint64_t*)0x7fff001feff0 = v11812;

    // 0x140025763: push rbx
    *(uint8_t*)0x7fff001fefef = t1013;
    *(uint8_t*)0x7fff001fefee = t1014;
    *(uint8_t*)0x7fff001fefed = t1015;
    *(uint8_t*)0x7fff001fefec = t1016;
    *(uint8_t*)0x7fff001fefeb = t1017;
    *(uint8_t*)0x7fff001fefea = t1018;
    *(uint8_t*)0x7fff001fefe9 = t1019;
    *(uint64_t*)0x7fff001fefe8 = v11842;

    // 0x1400257d9: call rdx
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x1;
    *(uint8_t*)0x7fff001fefbb = 0x40;
    *(uint8_t*)0x7fff001fefba = 0x2;
    *(uint8_t*)0x7fff001fefb9 = 0x57;
    *(uint64_t*)0x7fff001fefb8 = 0x1400257db;

    // 0xaa0b04e153f55088: add byte ptr [rax], al
    *(uint8_t*)0x92ad6d3a9841b30 = t1020;
    *(uint8_t*)0x92ad6d3a9841b30 = t1020;

    // 0xaa0b04e153f5508a: add byte ptr [rax], al
    *(uint8_t*)0x92ad6d3a9841b30 = t1021;
    *(uint8_t*)0x92ad6d3a9841b30 = t1021;

    // 0xaa0b04e153f5508c: add byte ptr [rax], al
    *(uint8_t*)0x92ad6d3a9841b30 = t1022;
    *(uint8_t*)0x92ad6d3a9841b30 = t1022;

    // 0xaa0b04e153f5508e: add byte ptr [rax], al
    *(uint8_t*)0x92ad6d3a9841b30 = t1023;
    *(uint8_t*)0x92ad6d3a9841b30 = t1023;

    // 0xaa0b04e153f55090: add byte ptr [rax], al
    *(uint8_t*)0x92ad6d3a9841b30 = t1024;
    *(uint8_t*)0x92ad6d3a9841b30 = t1024;

    // 0xaa0b04e153f55092: add byte ptr [rax], al
    *(uint8_t*)0x92ad6d3a9841b30 = t1025;
    *(uint8_t*)0x92ad6d3a9841b30 = t1025;

    // 0xaa0b04e153f55094: add byte ptr [rax], al
    *(uint8_t*)0x92ad6d3a9841b30 = t1026;
    *(uint8_t*)0x92ad6d3a9841b30 = t1026;

    // 0xaa0b04e153f55096: add byte ptr [rax], al
    *(uint8_t*)0x92ad6d3a9841b30 = t1027;
    *(uint8_t*)0x92ad6d3a9841b30 = t1027;

    // 0xaa0b04e153f55098: add byte ptr [rax], al
    *(uint8_t*)0x92ad6d3a9841b30 = t1028;
    *(uint8_t*)0x92ad6d3a9841b30 = t1028;

    // 0xaa0b04e153f5509a: add byte ptr [rax], al
    *(uint8_t*)0x92ad6d3a9841b30 = t1029;
    *(uint8_t*)0x92ad6d3a9841b30 = t1029;

    // 0xaa0b04e153f5509c: add byte ptr [rax], al
    *(uint8_t*)0x92ad6d3a9841b30 = t1030;
    *(uint8_t*)0x92ad6d3a9841b30 = t1030;

    // 0xaa0b04e153f5509e: add byte ptr [rax], al
    *(uint8_t*)0x92ad6d3a9841b30 = t1031;
    *(uint8_t*)0x92ad6d3a9841b30 = t1031;

    // 0xaa0b04e153f550a0: add byte ptr [rax], al
    *(uint8_t*)0x92ad6d3a9841b30 = t1032;
    *(uint8_t*)0x92ad6d3a9841b30 = t1032;

    // 0xaa0b04e153f550a2: add byte ptr [rax], al
    *(uint8_t*)0x92ad6d3a9841b30 = t1033;
    *(uint8_t*)0x92ad6d3a9841b30 = t1033;

    // 0xaa0b04e153f550a4: add byte ptr [rax], al
    *(uint8_t*)0x92ad6d3a9841b30 = t1034;
    *(uint8_t*)0x92ad6d3a9841b30 = t1034;

    // 0xaa0b04e153f550a6: add byte ptr [rax], al
    *(uint8_t*)0x92ad6d3a9841b30 = t1035;
    *(uint8_t*)0x92ad6d3a9841b30 = t1035;

    // 0xaa0b04e153f550a8: add byte ptr [rax], al
    *(uint8_t*)0x92ad6d3a9841b30 = t1036;
    *(uint8_t*)0x92ad6d3a9841b30 = t1036;

    // 0xaa0b04e153f550aa: add byte ptr [rax], al
    *(uint8_t*)0x92ad6d3a9841b30 = t1037;
    *(uint8_t*)0x92ad6d3a9841b30 = t1037;

    // 0xaa0b04e153f550ac: add byte ptr [rax], al
    *(uint8_t*)0x92ad6d3a9841b30 = t1038;
    *(uint8_t*)0x92ad6d3a9841b30 = t1038;

    // 0xaa0b04e153f550ae: add byte ptr [rax], al
    *(uint8_t*)0x92ad6d3a9841b30 = t1039;
    *(uint8_t*)0x92ad6d3a9841b30 = t1039;

    // 0xaa0b04e153f550b0: add byte ptr [rax], al
    *(uint8_t*)0x92ad6d3a9841b30 = t1040;
    *(uint8_t*)0x92ad6d3a9841b30 = t1040;

    // 0xaa0b04e153f550b2: add byte ptr [rax], al
    *(uint8_t*)0x92ad6d3a9841b30 = t1041;
    *(uint8_t*)0x92ad6d3a9841b30 = t1041;

    // 0xaa0b04e153f550b4: add byte ptr [rax], al
    *(uint8_t*)0x92ad6d3a9841b30 = t1042;
    *(uint8_t*)0x92ad6d3a9841b30 = t1042;

    // 0xaa0b04e153f550b6: add byte ptr [rax], al
    *(uint8_t*)0x92ad6d3a9841b30 = t1043;
    *(uint8_t*)0x92ad6d3a9841b30 = t1043;

    // 0xaa0b04e153f550b8: add byte ptr [rax], al
    *(uint8_t*)0x92ad6d3a9841b30 = t1044;
    *(uint8_t*)0x92ad6d3a9841b30 = t1044;

    // 0xaa0b04e153f550ba: add byte ptr [rax], al
    *(uint8_t*)0x92ad6d3a9841b30 = t1045;
    *(uint8_t*)0x92ad6d3a9841b30 = t1045;

    // 0xaa0b04e153f550bc: add byte ptr [rax], al
    *(uint8_t*)0x92ad6d3a9841b30 = t1046;
    *(uint8_t*)0x92ad6d3a9841b30 = t1046;

    // 0xaa0b04e153f550be: add byte ptr [rax], al
    *(uint8_t*)0x92ad6d3a9841b30 = t1047;
    *(uint8_t*)0x92ad6d3a9841b30 = t1047;

    // 0xaa0b04e153f550c0: add byte ptr [rax], al
    *(uint8_t*)0x92ad6d3a9841b30 = t1048;
    *(uint8_t*)0x92ad6d3a9841b30 = t1048;

    // 0xaa0b04e153f550c2: add byte ptr [rax], al
    *(uint8_t*)0x92ad6d3a9841b30 = t1049;
    *(uint8_t*)0x92ad6d3a9841b30 = t1049;

    // 0xaa0b04e153f550c4: add byte ptr [rax], al
    *(uint8_t*)0x92ad6d3a9841b30 = t1050;
    *(uint8_t*)0x92ad6d3a9841b30 = t1050;

    // 0xaa0b04e153f550c6: add byte ptr [rax], al
    *(uint8_t*)0x92ad6d3a9841b30 = t1051;
    *(uint8_t*)0x92ad6d3a9841b30 = t1051;

    // 0xaa0b04e153f550c8: add byte ptr [rax], al
    *(uint8_t*)0x92ad6d3a9841b30 = t1052;
    *(uint8_t*)0x92ad6d3a9841b30 = t1052;

    // 0xaa0b04e153f550ca: add byte ptr [rax], al
    *(uint8_t*)0x92ad6d3a9841b30 = t1053;
    *(uint8_t*)0x92ad6d3a9841b30 = t1053;

    // 0xaa0b04e153f550cc: add byte ptr [rax], al
    *(uint8_t*)0x92ad6d3a9841b30 = t1054;
    *(uint8_t*)0x92ad6d3a9841b30 = t1054;

    // 0xaa0b04e153f550ce: add byte ptr [rax], al
    *(uint8_t*)0x92ad6d3a9841b30 = t1055;
    *(uint8_t*)0x92ad6d3a9841b30 = t1055;

    // 0xaa0b04e153f550d0: add byte ptr [rax], al
    *(uint8_t*)0x92ad6d3a9841b30 = t1056;
    *(uint8_t*)0x92ad6d3a9841b30 = t1056;

    // 0xaa0b04e153f550d2: add byte ptr [rax], al
    *(uint8_t*)0x92ad6d3a9841b30 = t1057;
    *(uint8_t*)0x92ad6d3a9841b30 = t1057;

    // 0xaa0b04e153f550d4: add byte ptr [rax], al
    *(uint8_t*)0x92ad6d3a9841b30 = t1058;
    *(uint8_t*)0x92ad6d3a9841b30 = t1058;

    // 0xaa0b04e153f550d6: add byte ptr [rax], al
    *(uint8_t*)0x92ad6d3a9841b30 = t1059;
    *(uint8_t*)0x92ad6d3a9841b30 = t1059;

    // 0xaa0b04e153f550d8: add byte ptr [rax], al
    *(uint8_t*)0x92ad6d3a9841b30 = t1060;
    *(uint8_t*)0x92ad6d3a9841b30 = t1060;
```
