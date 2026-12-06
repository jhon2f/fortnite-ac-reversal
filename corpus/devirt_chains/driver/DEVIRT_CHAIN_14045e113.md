# Devirtualized pseudocode — chain driver_14045e113

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14045e113` |
| seed | `0xe0ec5fb801d15707` |
| insns_emulated | `4000` |
| expected_insns | `1506` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x7ef24d32e412f2ae` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1762 |
| raw mem_writes | 7558 |
| stmts after lifting | 5810 |
| constant-only writes before fold | 3833 |
| constant-only writes after fold  | 3833 |
| byte-stores coalesced | 415 |
| stmts killed by DCE | 2853 |
| CSE duplicate RHS avoided | 67 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 2.45 |

## Final register state (meta.final_regs)

```
   rax = 0x107df725c1f9f68a
   rcx = 0xcfa930bc9245252e
   rdx = 0x0
   r12 = 0x7fff001feec4
   r13 = 0x2000000
   rsp = 0x7fff001fedf8
   rip = 0x7ef24d32e412f2b0
```

## CSE common sub-expressions

```
    t1 = zext<?>(v3056)
    t2 = zext<?>(v3068)
    t3 = (v3087 >> 0x18)
    t4 = concat(0x0, (((~(v3123) & ~(v3127)) == 1) ? 0x1 : 0x0))
    t5 = zext<?>(v3131)
    t6 = (v3140 << 0x18)
    t7 = (v3069 | v3150)
    t8 = zext<?>(v3164)
    t9 = (v3054 >> 0x30)
   t10 = concat(0x0, (((~(v3188) & ~(v3192)) == 1) ? 0x1 : 0x0))
   t11 = zext<?>(v3205)
   t12 = zext<?>(v3214)
   t13 = concat(0x0, ((v3235 == 1) ? 0x1 : 0x0))
   t14 = zext<?>(v3239)
   t15 = zext<?>(v3247)
   t16 = zext<?>(v3364)
   t17 = zext<?>(v3388)
   t18 = (v3389 << 0x30)
   t19 = (v3157 & v3404)
   t20 = (v3406 | v3397)
   t21 = (v3789 - v3478)
   t22 = (v3799 - v3780)
   t23 = (v3809 + v3801)
   t24 = (v3780 + v3478)
   t25 = (v3922 - v3915)
   t26 = (v3932 + v3924)
   t27 = (v3915 + v3478)
   t28 = (v3791 - v4036)
   t29 = (v4051 + v4043)
   t30 = (v4036 + v3478)
   t31 = (v4102 - v3476)
   t32 = (v4104 + v4151)
   t33 = (v4161 + v3476)
   t34 = (v4307 * v3437)
   t35 = zext<?>(v4313)
   t36 = zext<?>(v4318)
   t37 = zext<?>(v4333)
   t38 = zext<?>(v4336)
   t39 = (v4344 >> 0x18)
   t40 = zext<?>(v4366)
   t41 = zext<?>(v4369)
   t42 = concat(0x0, ((v4395 == 1) ? 0x1 : 0x0))
   t43 = zext<?>(v4403)
   t44 = (v4419 << 0x18)
   t45 = (v4337 | v4421)
   t46 = (v4435 >> 0x30)
   t47 = zext<?>(v4457)
   t48 = concat(0x0, ((v4472 == 0) ? 0x1 : 0x0))
   t49 = zext<?>(v4483)
   t50 = zext<?>(v4486)
   t51 = zext<?>(v4495)
   t52 = concat(0x0, ((v4518 == 1) ? 0x1 : 0x0))
   t53 = zext<?>(v4522)
   t54 = zext<?>(v4530)
   t55 = zext<?>(v4538)
   t56 = zext<?>(v4541)
   t57 = (v4542 << 0x30)
   t58 = (v4428 & v4556)
   t59 = (v4558 - v4286)
   t60 = (v4565 + v4549)
   t61 = (v4594 >> 0x30)
   t62 = (v4614 >> 0x30)
   t63 = zext<?>(v4634)
   t64 = zext<?>(v4639)
   t65 = zext<?>(v4654)
   t66 = zext<?>(v4657)
   t67 = zext<?>(v4666)
   t68 = zext<?>(v4674)
   t69 = zext<?>(v4677)
   t70 = zext<?>(v4688)
   t71 = concat(0x0, (((~(v4705) & ~(v4709)) == 1) ? 0x1 : 0x0))
   t72 = (v4720 >> 0x18)
   t73 = zext<?>(v4729)
   t74 = zext<?>(v4732)
   t75 = zext<?>(v4747)
   t76 = zext<?>(v4752)
   t77 = zext<?>(v4761)
   t78 = concat(0x0, ((v4786 == 1) ? 0x1 : 0x0))
   t79 = zext<?>(v4790)
   t80 = (v4798 >> 0x18)
   t81 = concat(0x0, (((~(v4855) & ~(v4859)) == 1) ? 0x1 : 0x0))
   t82 = zext<?>(v4863)
   t83 = zext<?>(v4872)
   t84 = zext<?>(v4875)
   t85 = zext<?>(v4884)
   t86 = zext<?>(v4906)
   t87 = zext<?>(v4915)
   t88 = zext<?>(v4932)
   t89 = concat(0x0, (((~(v4949) & ~(v4953)) == 1) ? 0x1 : 0x0))
   t90 = zext<?>(v4957)
   t91 = concat(0x0, (((~(v4974) & ~(v4978)) == 1) ? 0x1 : 0x0))
   t92 = zext<?>(v4982)
   t93 = zext<?>(v4985)
   t94 = zext<?>(v4994)
   t95 = concat(0x0, ((v5017 == 1) ? 0x1 : 0x0))
   t96 = zext<?>(v5021)
   t97 = zext<?>(v5029)
   t98 = zext<?>(v5039)
   t99 = zext<?>(v5050)
  t100 = zext<?>(v5059)
  t101 = zext<?>(v5072)
  t102 = zext<?>(v5080)
  t103 = (v4800 >> 0x3f)
  t104 = (v4592 >> 0x3f)
  t105 = zext<?>(v5113)
  t106 = concat(extract<63:8>(v5114), (extract<7:0>(v5088) ^ extract<7:0>(v5106)))
  t107 = zext<?>(v5123)
  t108 = concat(extract<63:8>(v5124), (extract<7:0>(v5106) ^ extract<7:0>(v5080)))
  t109 = concat(extract<63:8>(v5124), ((extract<7:0>(v5106) ^ extract<7:0>(v5080)) & (extract<7:0>(v5088) ^ extract<7:0>(v5106))))
  t110 = concat(extract<63:8>(v5124), (((extract<7:0>(v5106) ^ extract<7:0>(v5080)) & (extract<7:0>(v5088) ^ extract<7:0>(v5106))) ^ extract<7:0>(v5080)))
  t111 = (v4885 << 0x18)
  t112 = (v4689 | v5147)
  t113 = (v5060 << 0x30)
  t114 = (v5154 & v5168)
  t115 = (v5170 | v5161)
  t116 = (v5186 ^ v5184)
  t117 = (v5188 * v5184)
  t118 = (v5199 >> 0x3c)
  t119 = (v5208 >> 0x20)
  t120 = (v5210 >> (zext<64>(extract<7:0>(v5201)) & 0x3f))
  t121 = (v5217 ^ v5195)
  t122 = (v5233 ^ v5231)
  t123 = (v5235 * v5231)
  t124 = (v5246 >> 0x3c)
  t125 = (v5255 >> 0x20)
  t126 = (v5257 >> (zext<64>(extract<7:0>(v5248)) & 0x3f))
  t127 = (v5224 * v5184)
  t128 = (v5264 ^ v5242)
  t129 = (v5275 * v5231)
  t130 = (v5282 ^ v5271)
  t131 = (v5295 ^ v5293)
  t132 = (v5297 * v5293)
  t133 = (v5308 >> 0x3c)
  t134 = (v5317 >> 0x20)
  t135 = (v5319 >> (zext<64>(extract<7:0>(v5310)) & 0x3f))
  t136 = (v5333 ^ v5286)
  t137 = (v5326 ^ v5304)
  t138 = (v5342 * v5293)
  t139 = (v5349 ^ v5271)
  t140 = (v5360 ^ v5353)
  t141 = (v5362 | v5335)
  t142 = (v5177 ^ v5376)
  t143 = (v5378 * v5376)
  t144 = (v5389 >> 0x3c)
  t145 = (v5398 >> 0x20)
  t146 = (v5400 >> (zext<64>(extract<7:0>(v5391)) & 0x3f))
  t147 = (v5407 ^ v5385)
  t148 = (v5414 * v5376)
  t149 = (v5421 ^ v5271)
  t150 = (v5432 ^ v5425)
  t151 = (v5434 | v5369)
  t152 = concat(extract<63:8>(v5369), ((v5446 == 0) ? 0x1 : 0x0))
  t153 = (v5452 >> 0x30)
  t154 = zext<?>(v5461)
  t155 = concat(extract<63:8>(v5124), ~((((extract<7:0>(v5106) ^ extract<7:0>(v5080)) & (extract<7:0>(v5088) ^ extract<7:0>(v5106))) ^ extract<7:0>(v5080))))
  t156 = concat(extract<63:8>(v5369), (((v5446 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v5106) ^ extract<7:0>(v5080)) & (extract<7:0>(v5088) ^ extract<7:0>(v5106))) ^ extract<7:0>(v5080)))))
  t157 = concat(extract<63:8>(v5106), (extract<7:0>(v5106) ^ (((v5446 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v5106) ^ extract<7:0>(v5080)) & (extract<7:0>(v5088) ^ extract<7:0>(v5106))) ^ extract<7:0>(v5080))))))
  t158 = concat(extract<63:8>(v5106), ((extract<7:0>(v5106) ^ (((v5446 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v5106) ^ extract<7:0>(v5080)) & (extract<7:0>(v5088) ^ extract<7:0>(v5106))) ^ extract<7:0>(v5080))))) & (extract<7:0>(v5088) ^ extract<7:0>(v5106))))
  t159 = concat(extract<63:8>(v5106), (((extract<7:0>(v5106) ^ (((v5446 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v5106) ^ extract<7:0>(v5080)) & (extract<7:0>(v5088) ^ extract<7:0>(v5106))) ^ extract<7:0>(v5080))))) & (extract<7:0>(v5088) ^ extract<7:0>(v5106))) ^ (((v5446 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v5106) ^ extract<7:0>(v5080)) & (extract<7:0>(v5088) ^ extract<7:0>(v5106))) ^ extract<7:0>(v5080))))))
  t160 = (v5500 >> 0x18)
  t161 = zext<?>(v5509)
  t162 = zext<?>(v5520)
  t163 = zext<?>(v5533)
  t164 = concat(0x0, (((~(v5561) & ~(v5565)) == 1) ? 0x1 : 0x0))
  t165 = zext<?>(v5569)
  t166 = zext<?>(v5587)
  t167 = concat(0x0, (((~(v5606) & ~(v5610)) == 1) ? 0x1 : 0x0))
  t168 = zext<?>(v5614)
  t169 = zext<?>(v5619)
  t170 = zext<?>(v5628)
  t171 = zext<?>(v5637)
  t172 = concat(0x0, ((v5653 == 1) ? 0x1 : 0x0))
  t173 = zext<?>(v5659)
  t174 = zext<?>(v5667)
  t175 = zext<?>(v5677)
  t176 = zext<?>(v5686)
  t177 = concat(0x0, (((~(v5703) & ~(v5707)) == 1) ? 0x1 : 0x0))
  t178 = zext<?>(v5713)
  t179 = zext<?>(v5722)
  t180 = zext<?>(v5731)
  t181 = concat(0x0, ((v5754 == 1) ? 0x1 : 0x0))
  t182 = zext<?>(v5758)
  t183 = zext<?>(v5767)
  t184 = zext<?>(v5775)
  t185 = zext<?>(v5784)
  t186 = zext<?>(v5795)
  t187 = concat(0x0, (((~(v5812) & ~(v5816)) == 1) ? 0x1 : 0x0))
  t188 = zext<?>(v5820)
  t189 = zext<?>(v5828)
  t190 = zext<?>(v5850)
  t191 = zext<?>(v5859)
  t192 = zext<?>(v5868)
  t193 = zext<?>(v5877)
  t194 = zext<?>(v5885)
  t195 = zext<?>(v5893)
  t196 = zext<?>(v5901)
  t197 = concat(extract<63:8>(v5909), (extract<7:0>(v5909) ^ extract<7:0>(v5901)))
  t198 = concat(extract<63:8>(v5918), (extract<7:0>(v5901) ^ extract<7:0>(v5893)))
  t199 = concat(extract<63:8>(v5918), ((extract<7:0>(v5901) ^ extract<7:0>(v5893)) & (extract<7:0>(v5909) ^ extract<7:0>(v5901))))
  t200 = concat(extract<63:8>(v5918), (((extract<7:0>(v5901) ^ extract<7:0>(v5893)) & (extract<7:0>(v5909) ^ extract<7:0>(v5901))) ^ extract<7:0>(v5893)))
  t201 = (v5785 << 0x18)
  t202 = (v5687 | v5941)
  t203 = (v5869 << 0x30)
  t204 = (v5948 & v5962)
  t205 = (v5964 | v5955)
  t206 = (v5980 ^ v5978)
  t207 = (v5982 * v5978)
  t208 = (v5993 >> 0x3c)
  t209 = (v6002 >> 0x20)
  t210 = (v6004 >> (zext<64>(extract<7:0>(v5995)) & 0x3f))
  t211 = (v6020 ^ v6018)
  t212 = (v6022 * v6018)
  t213 = (v6033 >> 0x3c)
  t214 = (v6042 >> 0x20)
  t215 = (v6044 >> (zext<64>(extract<7:0>(v6035)) & 0x3f))
  t216 = (v6011 ^ v5989)
  t217 = (v6058 * v5978)
  t218 = (v6051 ^ v6029)
  t219 = (v6069 * v6018)
  t220 = (v6076 ^ v6065)
  t221 = (v6087 ^ v6080)
  t222 = (v6098 ^ v6096)
  t223 = (v6100 * v6096)
  t224 = (v6111 >> 0x3c)
  t225 = (v6120 >> 0x20)
  t226 = (v6122 >> (zext<64>(extract<7:0>(v6113)) & 0x3f))
  t227 = (v6129 ^ v6107)
  t228 = (v6136 * v6096)
  t229 = (v6143 ^ v6065)
  t230 = (v6154 ^ v6147)
  t231 = (v6156 | v6089)
  t232 = (v5971 ^ v6170)
  t233 = (v6172 * v6170)
  t234 = (v6183 >> 0x3c)
  t235 = (v6192 >> 0x20)
  t236 = (v6194 >> (zext<64>(extract<7:0>(v6185)) & 0x3f))
  t237 = (v6201 ^ v6179)
  t238 = (v6208 * v6170)
  t239 = (v6215 ^ v6065)
  t240 = (v6226 ^ v6219)
  t241 = (v6228 | v6163)
  t242 = concat(extract<63:8>(v5918), ~((((extract<7:0>(v5901) ^ extract<7:0>(v5893)) & (extract<7:0>(v5909) ^ extract<7:0>(v5901))) ^ extract<7:0>(v5893))))
  t243 = concat(extract<63:8>(v6235), ((v6240 == 0) ? 0x1 : 0x0))
  t244 = concat(extract<63:8>(v6235), (((v6240 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v5901) ^ extract<7:0>(v5893)) & (extract<7:0>(v5909) ^ extract<7:0>(v5901))) ^ extract<7:0>(v5893)))))
  t245 = concat(extract<63:8>(v5902), (extract<7:0>(v5901) ^ (((v6240 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v5901) ^ extract<7:0>(v5893)) & (extract<7:0>(v5909) ^ extract<7:0>(v5901))) ^ extract<7:0>(v5893))))))
  t246 = concat(extract<63:8>(v5902), ((extract<7:0>(v5901) ^ (((v6240 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v5901) ^ extract<7:0>(v5893)) & (extract<7:0>(v5909) ^ extract<7:0>(v5901))) ^ extract<7:0>(v5893))))) & (extract<7:0>(v5909) ^ extract<7:0>(v5901))))
  t247 = concat(extract<63:8>(v5902), (((extract<7:0>(v5901) ^ (((v6240 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v5901) ^ extract<7:0>(v5893)) & (extract<7:0>(v5909) ^ extract<7:0>(v5901))) ^ extract<7:0>(v5893))))) & (extract<7:0>(v5909) ^ extract<7:0>(v5901))) ^ (((v6240 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v5901) ^ extract<7:0>(v5893)) & (extract<7:0>(v5909) ^ extract<7:0>(v5901))) ^ extract<7:0>(v5893))))))
  t248 = zext<?>(v6275)
  t249 = zext<?>(v6278)
  t250 = concat(extract<63:8>(v6279), ~((((extract<7:0>(v5901) ^ (((v6240 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v5901) ^ extract<7:0>(v5893)) & (extract<7:0>(v5909) ^ extract<7:0>(v5901))) ^ extract<7:0>(v5893))))) & (extract<7:0>(v5909) ^ extract<7:0>(v5901))) ^ (((v6240 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v5901) ^ extract<7:0>(v5893)) & (extract<7:0>(v5909) ^ extract<7:0>(v5901))) ^ extract<7:0>(v5893)))))))
  t251 = concat(extract<63:8>(v6279), (~((((extract<7:0>(v5901) ^ (((v6240 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v5901) ^ extract<7:0>(v5893)) & (extract<7:0>(v5909) ^ extract<7:0>(v5901))) ^ extract<7:0>(v5893))))) & (extract<7:0>(v5909) ^ extract<7:0>(v5901))) ^ (((v6240 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v5901) ^ extract<7:0>(v5893)) & (extract<7:0>(v5909) ^ extract<7:0>(v5901))) ^ extract<7:0>(v5893)))))) | v6274))
  t252 = zext<?>(v6304)
  t253 = zext<?>(v6307)
  t254 = (v6308 * v4573)
  t255 = (v6315 + v4288)
  t256 = (v6337 * v3437)
  t257 = (v6339 + v6385)
  t258 = (v6457 - v6333)
  t259 = zext<?>(v6679)
  t260 = (v6722 | v6704)
  t261 = (v6724 * v6387)
  t262 = (v6459 + v6731)
  t263 = (v6743 - v6731)
  t264 = (v6747 * v6290)
  t265 = (v6797 + v6735)
  t266 = concat(extract<63:8>(v8255), 0x0)
  t267 = concat(extract<63:8>(v8383), 0x0)
  t268 = (v8554 + v8541)
  t269 = zext<?>(v8570)
  t270 = zext<?>(v8575)
  t271 = zext<?>(v8593)
  t272 = zext<?>(v8602)
  t273 = (v8594 << 0x18)
  t274 = (v8576 | v8610)
  t275 = concat(extract<63:16>(v8632), (extract<15:0>(v8632) + zext<?>(v8626)))
  t276 = zext<?>(v8643)
  t277 = (v8644 << 0x30)
  t278 = (v8617 & v8653)
  t279 = (v8655 | v8646)
  t280 = (v8669 * v8662)
  t281 = (v8671 + v8531)
  t282 = (v8531 + v8568)
  t283 = (v8691 + v8539)
  t284 = (v8723 + v8539)
  t285 = (v8928 + v8920)
  t286 = (v8930 + v8938)
  t287 = (v8986 + v8994)
  t288 = (v9191 + v3476)
  t289 = (v9233 - v9226)
  t290 = (v9243 + v9235)
  t291 = (v9275 << 0x18)
  t292 = (v9284 | v9277)
  t293 = (v9286 & v9293)
  t294 = (v9302 << 0x30)
  t295 = (v9295 | v9304)
  t296 = (v9318 * v9311)
  t297 = (v9324 * v9311)
  t298 = zext<?>(v9647)
  t299 = (v9648 | v9637)
  t300 = (v9659 * v9650)
  t301 = (v9661 - v9645)
  t302 = (v9657 * v9645)
  t303 = (v10022 - v9645)
  t304 = -(v10050)
  t305 = zext<?>(v12037)
  t306 = zext<?>(v12076)
  t307 = zext<?>(v12153)
  t308 = zext<?>(v12268)
  t309 = zext<?>(v12307)
  t310 = zext<?>(v12346)
  t311 = (v12701 ^ v12687)
  t312 = zext<?>(v14186)
  t313 = zext<?>(v14225)
  t314 = zext<?>(v14416)
  t315 = zext<?>(v14493)
  t316 = (v14803 ^ v14651)
  t317 = (v14869 ^ v14651)
  t318 = (v14908 ^ v14651)
  t319 = (v15132 * v15130)
  t320 = (v15138 >> 0x20)
  t321 = (v15147 >> 0x3c)
  t322 = (v15140 >> (zext<64>(extract<7:0>(v15149)) & 0x3f))
  t323 = (v15156 ^ v15134)
  t324 = (v15163 * v15130)
  t325 = (v15170 ^ v15128)
  t326 = (v15181 * v15174)
  t327 = (v15187 ^ v15128)
  t328 = (v15189 ^ v15183)
  t329 = (v15203 * v15174)
  t330 = (v15209 ^ v15205)
  t331 = (v15218 * v15174)
  t332 = (v15224 - v15220)
  t333 = extract<63:56>(v2048)
  t334 = extract<55:48>(v2048)
  t335 = extract<47:40>(v2048)
  t336 = extract<39:32>(v2048)
  t337 = extract<31:24>(v2048)
  t338 = extract<23:16>(v2048)
  t339 = extract<15:8>(v2048)
  t340 = extract<63:56>(v2050)
  t341 = extract<55:48>(v2050)
  t342 = extract<47:40>(v2050)
  t343 = extract<39:32>(v2050)
  t344 = extract<31:24>(v2050)
  t345 = extract<23:16>(v2050)
  t346 = extract<15:8>(v2050)
  t347 = extract<63:56>(v2054)
  t348 = extract<55:48>(v2054)
  t349 = extract<47:40>(v2054)
  t350 = extract<39:32>(v2054)
  t351 = extract<31:24>(v2054)
  t352 = extract<23:16>(v2054)
  t353 = extract<15:8>(v2054)
  t354 = extract<63:56>(v2058)
  t355 = extract<55:48>(v2058)
  t356 = extract<47:40>(v2058)
  t357 = extract<39:32>(v2058)
  t358 = extract<31:24>(v2058)
  t359 = extract<23:16>(v2058)
  t360 = extract<15:8>(v2058)
  t361 = extract<63:56>(v2056)
  t362 = extract<55:48>(v2056)
  t363 = extract<47:40>(v2056)
  t364 = extract<39:32>(v2056)
  t365 = extract<31:24>(v2056)
  t366 = extract<23:16>(v2056)
  t367 = extract<15:8>(v2056)
  t368 = extract<63:56>(v2051)
  t369 = extract<55:48>(v2051)
  t370 = extract<47:40>(v2051)
  t371 = extract<39:32>(v2051)
  t372 = extract<31:24>(v2051)
  t373 = extract<23:16>(v2051)
  t374 = extract<15:8>(v2051)
  t375 = extract<63:56>(v2053)
  t376 = extract<55:48>(v2053)
  t377 = extract<47:40>(v2053)
  t378 = extract<39:32>(v2053)
  t379 = extract<31:24>(v2053)
  t380 = extract<23:16>(v2053)
  t381 = extract<15:8>(v2053)
  t382 = extract<63:56>(v2055)
  t383 = extract<55:48>(v2055)
  t384 = extract<47:40>(v2055)
  t385 = extract<39:32>(v2055)
  t386 = extract<31:24>(v2055)
  t387 = extract<23:16>(v2055)
  t388 = extract<15:8>(v2055)
  t389 = extract<63:56>(v2057)
  t390 = extract<55:48>(v2057)
  t391 = extract<47:40>(v2057)
  t392 = extract<39:32>(v2057)
  t393 = extract<31:24>(v2057)
  t394 = extract<23:16>(v2057)
  t395 = extract<15:8>(v2057)
  t396 = extract<63:56>(v2403)
  t397 = extract<55:48>(v2403)
  t398 = extract<47:40>(v2403)
  t399 = extract<39:32>(v2403)
  t400 = extract<31:24>(v2403)
  t401 = extract<23:16>(v2403)
  t402 = extract<15:8>(v2403)
  t403 = extract<63:56>(v2059)
  t404 = extract<55:48>(v2059)
  t405 = extract<47:40>(v2059)
  t406 = extract<39:32>(v2059)
  t407 = extract<31:24>(v2059)
  t408 = extract<23:16>(v2059)
  t409 = extract<15:8>(v2059)
  t410 = extract<63:56>(v2049)
  t411 = extract<55:48>(v2049)
  t412 = extract<47:40>(v2049)
  t413 = extract<39:32>(v2049)
  t414 = extract<31:24>(v2049)
  t415 = extract<23:16>(v2049)
  t416 = extract<15:8>(v2049)
  t417 = extract<31:0>(v3054)
  t418 = (v3056 & 0xffffff)
  t419 = -(v3068)
  t420 = (extract<31:0>(v3089) + extract<31:0>(v3129))
  t421 = (v3131 & 0xffffff)
  t422 = -(v3164)
  t423 = (v3131 - 0xdf6fd54b)
  t424 = (v3205 & 0xffffff)
  t425 = (v3214 - 0x902ab5)
  t426 = (extract<31:0>(v3237) & extract<31:0>(v3129))
  t427 = (v3239 | extract<31:0>(v3194))
  t428 = extract<31:0>(v3172)
  t429 = (v3364 + v3247)
  t430 = extract<63:56>(v3437)
  t431 = extract<55:48>(v3437)
  t432 = extract<47:40>(v3437)
  t433 = extract<39:32>(v3437)
  t434 = extract<31:24>(v3437)
  t435 = extract<23:16>(v3437)
  t436 = extract<15:8>(v3437)
  t437 = extract<63:56>(v3450)
  t438 = extract<55:48>(v3450)
  t439 = extract<47:40>(v3450)
  t440 = extract<39:32>(v3450)
  t441 = extract<31:24>(v3450)
  t442 = extract<23:16>(v3450)
  t443 = extract<15:8>(v3450)
  t444 = extract<63:56>(v3482)
  t445 = extract<55:48>(v3482)
  t446 = extract<47:40>(v3482)
  t447 = extract<39:32>(v3482)
  t448 = extract<31:24>(v3482)
  t449 = extract<23:16>(v3482)
  t450 = extract<15:8>(v3482)
  t451 = extract<63:56>(v3523)
  t452 = extract<55:48>(v3523)
  t453 = extract<47:40>(v3523)
  t454 = extract<39:32>(v3523)
  t455 = extract<31:24>(v3523)
  t456 = extract<23:16>(v3523)
  t457 = extract<15:8>(v3523)
  t458 = extract<63:56>(v3413)
  t459 = extract<55:48>(v3413)
  t460 = extract<47:40>(v3413)
  t461 = extract<39:32>(v3413)
  t462 = extract<31:24>(v3413)
  t463 = extract<23:16>(v3413)
  t464 = extract<15:8>(v3413)
  t465 = extract<63:56>(v3495)
  t466 = extract<55:48>(v3495)
  t467 = extract<47:40>(v3495)
  t468 = extract<39:32>(v3495)
  t469 = extract<31:24>(v3495)
  t470 = extract<23:16>(v3495)
  t471 = extract<15:8>(v3495)
  t472 = extract<63:56>(v3476)
  t473 = extract<55:48>(v3476)
  t474 = extract<47:40>(v3476)
  t475 = extract<39:32>(v3476)
  t476 = extract<31:24>(v3476)
  t477 = extract<23:16>(v3476)
  t478 = extract<15:8>(v3476)
  t479 = extract<63:56>(v3478)
  t480 = extract<55:48>(v3478)
  t481 = extract<47:40>(v3478)
  t482 = extract<39:32>(v3478)
  t483 = extract<31:24>(v3478)
  t484 = extract<23:16>(v3478)
  t485 = extract<15:8>(v3478)
  t486 = extract<31:0>(v4309)
  t487 = (v4313 & 0xffffff)
  t488 = extract<31:24>(v4318)
  t489 = extract<23:16>(v4318)
  t490 = extract<15:8>(v4318)
  t491 = extract<7:0>(v4318)
  t492 = extract<31:0>((0xfffffffffffffff8 + v4309))
  t493 = (v4333 & 0xffffff)
  t494 = extract<63:56>(v4309)
  t495 = extract<55:48>(v4309)
  t496 = extract<47:40>(v4309)
  t497 = extract<39:32>(v4309)
  t498 = extract<31:24>(v4309)
  t499 = extract<23:16>(v4309)
  t500 = extract<15:8>(v4309)
  t501 = extract<31:0>(v4359)
  t502 = (v4366 & 0xffffff)
  t503 = extract<31:24>(v4369)
  t504 = extract<23:16>(v4369)
  t505 = extract<15:8>(v4369)
  t506 = (v4336 - 0xfffff8)
  t507 = extract<31:0>((0xffffffffffffffff + (v4401 + v4359)))
  t508 = extract<63:56>(v4359)
  t509 = extract<55:48>(v4359)
  t510 = extract<47:40>(v4359)
  t511 = extract<39:32>(v4359)
  t512 = extract<31:24>(v4359)
  t513 = extract<23:16>(v4359)
  t514 = extract<15:8>(v4359)
  t515 = extract<63:56>(v4437)
  t516 = extract<55:48>(v4437)
  t517 = extract<47:40>(v4437)
  t518 = extract<39:32>(v4437)
  t519 = extract<31:24>(v4437)
  t520 = extract<23:16>(v4437)
  t521 = extract<15:8>(v4437)
  t522 = ~(v4403)
  t523 = (v4457 & 0xffffff)
  t524 = extract<31:0>((v4401 + v4406))
  t525 = (v4483 - 0x202a25d1)
  t526 = (v4486 & 0xffffff)
  t527 = (v4495 - 0x34c88b)
  t528 = (extract<31:0>(v4520) & extract<31:0>(v4401))
  t529 = (v4522 | extract<31:0>(v4474))
  t530 = extract<31:0>((v4444 + v4531))
  t531 = (v4538 - 0x1)
  t532 = extract<63:56>(v4573)
  t533 = extract<55:48>(v4573)
  t534 = extract<47:40>(v4573)
  t535 = extract<39:32>(v4573)
  t536 = extract<31:24>(v4573)
  t537 = extract<23:16>(v4573)
  t538 = extract<15:8>(v4573)
  t539 = extract<63:56>(v4596)
  t540 = extract<55:48>(v4596)
  t541 = extract<47:40>(v4596)
  t542 = extract<39:32>(v4596)
  t543 = extract<31:24>(v4596)
  t544 = extract<23:16>(v4596)
  t545 = extract<15:8>(v4596)
  t546 = extract<63:56>(v4616)
  t547 = extract<55:48>(v4616)
  t548 = extract<47:40>(v4616)
  t549 = extract<39:32>(v4616)
  t550 = extract<31:24>(v4616)
  t551 = extract<23:16>(v4616)
  t552 = extract<15:8>(v4616)
  t553 = extract<31:0>(v4592)
  t554 = (v4634 & 0xffffff)
  t555 = extract<31:24>(v4639)
  t556 = extract<23:16>(v4639)
  t557 = extract<15:8>(v4639)
  t558 = extract<31:0>(v3478)
  t559 = -(v4654)
  t560 = (v4657 & 0xffffff)
  t561 = (v4674 - extract<31:0>(v3478))
  t562 = (v4677 & 0xffffff)
  t563 = (v4666 - v4688)
  t564 = extract<31:24>(v4666)
  t565 = extract<23:16>(v4666)
  t566 = extract<15:8>(v4666)
  t567 = extract<31:0>(v4722)
  t568 = (v4729 & 0xffffff)
  t569 = extract<31:24>(v4732)
  t570 = extract<23:16>(v4732)
  t571 = extract<15:8>(v4732)
  t572 = extract<31:0>((v4718 + v4722))
  t573 = (v4747 - 0x202a25d1)
  t574 = (v4752 & 0xffffff)
  t575 = (v4761 - 0x34c88b)
  t576 = (extract<31:0>(v4788) & extract<31:0>(v4718))
  t577 = extract<63:56>(v4686)
  t578 = extract<55:48>(v4686)
  t579 = extract<47:40>(v4686)
  t580 = extract<39:32>(v4686)
  t581 = extract<31:24>(v4686)
  t582 = extract<23:16>(v4686)
  t583 = extract<15:8>(v4686)
  t584 = (v4666 - 0x5eee5c)
  t585 = (extract<31:0>(v4813) + extract<31:0>(v4861))
  t586 = (v4872 - v4863)
  t587 = (v4875 + extract<31:0>(v4718))
  t588 = extract<63:56>(v4864)
  t589 = extract<55:48>(v4864)
  t590 = extract<47:40>(v4864)
  t591 = extract<39:32>(v4864)
  t592 = extract<31:24>(v4863)
  t593 = extract<23:16>(v4863)
  t594 = extract<15:8>(v4863)
  t595 = -(v4863)
  t596 = (v4906 & 0xffffff)
  t597 = extract<31:24>(v4915)
  t598 = extract<23:16>(v4915)
  t599 = extract<15:8>(v4915)
  t600 = (v4884 & 0xffffff)
  t601 = (v4915 - v4932)
  t602 = (extract<31:0>(v4955) | v4790)
  t603 = (v4915 - 0x5eee5c)
  t604 = extract<31:0>((v4750 + v4864))
  t605 = -(v4982)
  t606 = (v4985 & 0xffffff)
  t607 = (v4994 - 0x34c88b)
  t608 = (extract<31:0>(v5019) & extract<31:0>(v4861))
  t609 = (v5021 | extract<31:0>(v4980))
  t610 = (extract<31:0>(v5037) + v5029)
  t611 = (extract<31:0>(v5048) - v5039)
  t612 = (v5050 + v4957)
  t613 = (v5059 & 0xffff)
  t614 = (v5072 >> 0xf)
  t615 = extract<63:56>(v5088)
  t616 = extract<55:48>(v5088)
  t617 = extract<47:40>(v5088)
  t618 = extract<39:32>(v5088)
  t619 = extract<31:24>(v5088)
  t620 = extract<23:16>(v5088)
  t621 = extract<15:8>(v5088)
  t622 = extract<31:0>(v5088)
  t623 = extract<31:0>(v5106)
  t624 = (extract<31:0>(v5454) + extract<31:0>(v4596))
  t625 = (extract<31:0>(v4722) + extract<31:0>(v5502))
  t626 = (extract<31:0>(v5518) + extract<31:0>(v5450))
  t627 = (v5520 & 0xffffff)
  t628 = extract<63:56>(v5534)
  t629 = extract<55:48>(v5534)
  t630 = extract<47:40>(v5534)
  t631 = extract<39:32>(v5534)
  t632 = extract<31:24>(v5533)
  t633 = extract<23:16>(v5533)
  t634 = extract<15:8>(v5533)
  t635 = (v4639 - v5533)
  t636 = extract<31:0>((v5567 + v5510))
  t637 = extract<63:56>(v5570)
  t638 = extract<55:48>(v5570)
  t639 = extract<47:40>(v5570)
  t640 = extract<39:32>(v5570)
  t641 = extract<31:24>((v5567 + v5510))
  t642 = extract<23:16>((v5567 + v5510))
  t643 = extract<15:8>((v5567 + v5510))
  t644 = (v5569 & 0xffffff)
  t645 = (v4732 - v5587)
  t646 = extract<31:0>(v5567)
  t647 = (v5614 - 0x202a25d1)
  t648 = (v5619 + extract<31:0>(v5502))
  t649 = (v5628 & 0xffffff)
  t650 = (v5637 - 0x34c88b)
  t651 = (extract<31:0>(v5657) & extract<31:0>(v5567))
  t652 = (v5659 | extract<31:0>(v5612))
  t653 = (v5520 - extract<31:0>(v4686))
  t654 = (v5677 & 0xffffff)
  t655 = (v4666 - v5686)
  t656 = (v5569 - 0x202a25d1)
  t657 = (v5713 + extract<31:0>(v5709))
  t658 = (v5722 & 0xffffff)
  t659 = (v5731 - 0x34c88b)
  t660 = (v5509 - v4863)
  t661 = (extract<31:0>(v5756) & extract<31:0>(v5709))
  t662 = (extract<31:0>(v5567) + extract<31:0>(v5709))
  t663 = (v5775 + v5758)
  t664 = (v5784 & 0xffffff)
  t665 = (v4915 - v5795)
  t666 = (extract<31:0>(v5818) | v5767)
  t667 = (v5667 + v5461)
  t668 = extract<63:56>(v5829)
  t669 = extract<55:48>(v5829)
  t670 = extract<47:40>(v5829)
  t671 = extract<39:32>(v5829)
  t672 = extract<31:24>(v5828)
  t673 = extract<23:16>(v5828)
  t674 = extract<15:8>(v5828)
  t675 = (v5828 - extract<31:0>(v4616))
  t676 = (v5850 + v5820)
  t677 = (v5859 - v5029)
  t678 = (v5828 & 0xffff)
  t679 = (0xffff & v5868)
  t680 = (v5885 >> 0xf)
  t681 = (v5877 >> 0xf)
  t682 = (((extract<7:0>(v5106) ^ (((v5446 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v5106) ^ extract<7:0>(v5080)) & (extract<7:0>(v5088) ^ extract<7:0>(v5106))) ^ extract<7:0>(v5080))))) & (extract<7:0>(v5088) ^ extract<7:0>(v5106))) ^ (((v5446 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v5106) ^ extract<7:0>(v5080)) & (extract<7:0>(v5088) ^ extract<7:0>(v5106))) ^ extract<7:0>(v5080)))))
  t683 = zext<?>(v6274)
  t684 = extract<31:0>(v6267)
  t685 = extract<63:56>(v6276)
  t686 = extract<55:48>(v6276)
  t687 = extract<47:40>(v6276)
  t688 = extract<39:32>(v6276)
  t689 = extract<31:24>(v6275)
  t690 = extract<23:16>(v6275)
  t691 = extract<15:8>(v6275)
  t692 = (~((((extract<7:0>(v5901) ^ (((v6240 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v5901) ^ extract<7:0>(v5893)) & (extract<7:0>(v5909) ^ extract<7:0>(v5901))) ^ extract<7:0>(v5893))))) & (extract<7:0>(v5909) ^ extract<7:0>(v5901))) ^ (((v6240 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v5901) ^ extract<7:0>(v5893)) & (extract<7:0>(v5909) ^ extract<7:0>(v5901))) ^ extract<7:0>(v5893)))))) | v6274)
  t693 = zext<?>(v6303)
  t694 = (v6304 & 0x1)
  t695 = (((extract<7:0>(v5901) ^ (((v6240 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v5901) ^ extract<7:0>(v5893)) & (extract<7:0>(v5909) ^ extract<7:0>(v5901))) ^ extract<7:0>(v5893))))) & (extract<7:0>(v5909) ^ extract<7:0>(v5901))) ^ (((v6240 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v5901) ^ extract<7:0>(v5893)) & (extract<7:0>(v5909) ^ extract<7:0>(v5901))) ^ extract<7:0>(v5893)))))
  t696 = zext<?>(v6678)
  t697 = extract<63:56>(v6680)
  t698 = extract<55:48>(v6680)
  t699 = extract<47:40>(v6680)
  t700 = extract<39:32>(v6680)
  t701 = extract<31:24>(v6679)
  t702 = extract<23:16>(v6679)
  t703 = extract<15:8>(v6679)
  t704 = extract<31:0>((0x10 + v8568))
  t705 = (v8570 & 0xffffff)
  t706 = (v8575 - v4318)
  t707 = (extract<31:0>(v8591) + zext<?>(v8585))
  t708 = (0xffffff & v8593)
  t709 = (v8602 - v4369)
  t710 = (extract<15:0>(v8632) + zext<?>(v8626))
  t711 = zext<?>(v8642)
  t712 = extract<31:0>(v9645)
  t713 = extract<63:56>(v9784)
  t714 = extract<55:48>(v9784)
  t715 = extract<47:40>(v9784)
  t716 = extract<39:32>(v9784)
  t717 = extract<31:24>(v9784)
  t718 = extract<23:16>(v9784)
  t719 = extract<15:8>(v9784)
  t720 = extract<63:56>(v10194)
  t721 = extract<55:48>(v10194)
  t722 = extract<47:40>(v10194)
  t723 = extract<39:32>(v10194)
  t724 = extract<31:24>(v10194)
  t725 = extract<23:16>(v10194)
  t726 = extract<15:8>(v10194)
  t727 = extract<63:56>(v10775)
  t728 = extract<55:48>(v10775)
  t729 = extract<47:40>(v10775)
  t730 = extract<39:32>(v10775)
  t731 = extract<31:24>(v10775)
  t732 = extract<23:16>(v10775)
  t733 = extract<15:8>(v10775)
  t734 = extract<63:56>(v10755)
  t735 = extract<55:48>(v10755)
  t736 = extract<47:40>(v10755)
  t737 = extract<39:32>(v10755)
  t738 = extract<31:24>(v10755)
  t739 = extract<23:16>(v10755)
  t740 = extract<15:8>(v10755)
  t741 = extract<63:56>(v10759)
  t742 = extract<55:48>(v10759)
  t743 = extract<47:40>(v10759)
  t744 = extract<39:32>(v10759)
  t745 = extract<31:24>(v10759)
  t746 = extract<23:16>(v10759)
  t747 = extract<15:8>(v10759)
  t748 = extract<63:56>(v10761)
  t749 = extract<55:48>(v10761)
  t750 = extract<47:40>(v10761)
  t751 = extract<39:32>(v10761)
  t752 = extract<31:24>(v10761)
  t753 = extract<23:16>(v10761)
  t754 = extract<15:8>(v10761)
  t755 = extract<63:56>(v10767)
  t756 = extract<55:48>(v10767)
  t757 = extract<47:40>(v10767)
  t758 = extract<39:32>(v10767)
  t759 = extract<31:24>(v10767)
  t760 = extract<23:16>(v10767)
  t761 = extract<15:8>(v10767)
  t762 = extract<63:56>(v11147)
  t763 = extract<55:48>(v11147)
  t764 = extract<47:40>(v11147)
  t765 = extract<39:32>(v11147)
  t766 = extract<31:24>(v11147)
  t767 = extract<23:16>(v11147)
  t768 = extract<15:8>(v11147)
  t769 = extract<63:56>(v10777)
  t770 = extract<55:48>(v10777)
  t771 = extract<47:40>(v10777)
  t772 = extract<39:32>(v10777)
  t773 = extract<31:24>(v10777)
  t774 = extract<23:16>(v10777)
  t775 = extract<15:8>(v10777)
  t776 = extract<63:56>(v10781)
  t777 = extract<55:48>(v10781)
  t778 = extract<47:40>(v10781)
  t779 = extract<39:32>(v10781)
  t780 = extract<31:24>(v10781)
  t781 = extract<23:16>(v10781)
  t782 = extract<15:8>(v10781)
  t783 = concat(v11205, v11206, v11207, v11208, v11209, v11210, v11211, v11212, v11194, v11195, v11196, v11197, v11198, v11199, v11200, v11201)
  t784 = concat(v11227, v11228, v11229, v11230, v11231, v11232, v11233, v11234, v11216, v11217, v11218, v11219, v11220, v11221, v11222, v11223)
  t785 = concat(v11268, v11269, v11270, v11271, v11272, v11273, v11274, v11275, v11249, v11250, v11251, v11252, v11253, v11254, v11255, v11256)
  t786 = concat(v11328, v11329, v11330, v11331, v11332, v11333, v11334, v11335, v11309, v11310, v11311, v11312, v11313, v11314, v11315, v11316)
  t787 = concat(v11358, v11359, v11360, v11361, v11362, v11363, v11364, v11365, v11339, v11340, v11341, v11342, v11343, v11344, v11345, v11346)
  t788 = concat(v11369, v11370, v11371, v11372, v11373, v11374, v11375, v11376, v11350, v11351, v11352, v11353, v11354, v11355, v11356, v11357)
  t789 = extract<63:56>(v12490)
  t790 = extract<55:48>(v12490)
  t791 = extract<47:40>(v12490)
  t792 = extract<39:32>(v12490)
  t793 = extract<31:24>(v12490)
  t794 = extract<23:16>(v12490)
  t795 = extract<15:8>(v12490)
  t796 = extract<63:56>(v12494)
  t797 = extract<55:48>(v12494)
  t798 = extract<47:40>(v12494)
  t799 = extract<39:32>(v12494)
  t800 = extract<31:24>(v12494)
  t801 = extract<23:16>(v12494)
  t802 = extract<15:8>(v12494)
  t803 = extract<63:56>(v12492)
  t804 = extract<55:48>(v12492)
  t805 = extract<47:40>(v12492)
  t806 = extract<39:32>(v12492)
  t807 = extract<31:24>(v12492)
  t808 = extract<23:16>(v12492)
  t809 = extract<15:8>(v12492)
  t810 = extract<63:56>(v12750)
  t811 = extract<55:48>(v12750)
  t812 = extract<47:40>(v12750)
  t813 = extract<39:32>(v12750)
  t814 = extract<31:24>(v12750)
  t815 = extract<23:16>(v12750)
  t816 = extract<15:8>(v12750)
  t817 = extract<63:56>(v12833)
  t818 = extract<55:48>(v12833)
  t819 = extract<47:40>(v12833)
  t820 = extract<39:32>(v12833)
  t821 = extract<31:24>(v12833)
  t822 = extract<23:16>(v12833)
  t823 = extract<15:8>(v12833)
  t824 = extract<63:56>(v12924)
  t825 = extract<55:48>(v12924)
  t826 = extract<47:40>(v12924)
  t827 = extract<39:32>(v12924)
  t828 = extract<31:24>(v12924)
  t829 = extract<23:16>(v12924)
  t830 = extract<15:8>(v12924)
  t831 = extract<63:56>(v12904)
  t832 = extract<55:48>(v12904)
  t833 = extract<47:40>(v12904)
  t834 = extract<39:32>(v12904)
  t835 = extract<31:24>(v12904)
  t836 = extract<23:16>(v12904)
  t837 = extract<15:8>(v12904)
  t838 = extract<63:56>(v12908)
  t839 = extract<55:48>(v12908)
  t840 = extract<47:40>(v12908)
  t841 = extract<39:32>(v12908)
  t842 = extract<31:24>(v12908)
  t843 = extract<23:16>(v12908)
  t844 = extract<15:8>(v12908)
  t845 = extract<63:56>(v12910)
  t846 = extract<55:48>(v12910)
  t847 = extract<47:40>(v12910)
  t848 = extract<39:32>(v12910)
  t849 = extract<31:24>(v12910)
  t850 = extract<23:16>(v12910)
  t851 = extract<15:8>(v12910)
  t852 = extract<63:56>(v13296)
  t853 = extract<55:48>(v13296)
  t854 = extract<47:40>(v13296)
  t855 = extract<39:32>(v13296)
  t856 = extract<31:24>(v13296)
  t857 = extract<23:16>(v13296)
  t858 = extract<15:8>(v13296)
  t859 = extract<63:56>(v12930)
  t860 = extract<55:48>(v12930)
  t861 = extract<47:40>(v12930)
  t862 = extract<39:32>(v12930)
  t863 = extract<31:24>(v12930)
  t864 = extract<23:16>(v12930)
  t865 = extract<15:8>(v12930)
  t866 = concat(v13354, v13355, v13356, v13357, v13358, v13359, v13360, v13361, v13343, v13344, v13345, v13346, v13347, v13348, v13349, v13350)
  t867 = concat(v13376, v13377, v13378, v13379, v13380, v13381, v13382, v13383, v13365, v13366, v13367, v13368, v13369, v13370, v13371, v13372)
  t868 = concat(v13477, v13478, v13479, v13480, v13481, v13482, v13483, v13484, v13458, v13459, v13460, v13461, v13462, v13463, v13464, v13465)
  t869 = concat(v13518, v13519, v13520, v13521, v13522, v13523, v13524, v13525, v13499, v13500, v13501, v13502, v13503, v13504, v13505, v13506)
  t870 = extract<63:56>(v14643)
  t871 = extract<55:48>(v14643)
  t872 = extract<47:40>(v14643)
  t873 = extract<39:32>(v14643)
  t874 = extract<31:24>(v14643)
  t875 = extract<23:16>(v14643)
  t876 = extract<15:8>(v14643)
  t877 = extract<63:56>(v14641)
  t878 = extract<55:48>(v14641)
  t879 = extract<47:40>(v14641)
  t880 = extract<39:32>(v14641)
  t881 = extract<31:24>(v14641)
  t882 = extract<23:16>(v14641)
  t883 = extract<15:8>(v14641)
  t884 = extract<63:56>(v14647)
  t885 = extract<55:48>(v14647)
  t886 = extract<47:40>(v14647)
  t887 = extract<39:32>(v14647)
  t888 = extract<31:24>(v14647)
  t889 = extract<23:16>(v14647)
  t890 = extract<15:8>(v14647)
  t891 = extract<63:56>(v14805)
  t892 = extract<55:48>(v14805)
  t893 = extract<47:40>(v14805)
  t894 = extract<39:32>(v14805)
  t895 = extract<31:24>(v14805)
  t896 = extract<23:16>(v14805)
  t897 = extract<15:8>(v14805)
  t898 = extract<63:56>(v14871)
  t899 = extract<55:48>(v14871)
  t900 = extract<47:40>(v14871)
  t901 = extract<39:32>(v14871)
  t902 = extract<31:24>(v14871)
  t903 = extract<23:16>(v14871)
  t904 = extract<15:8>(v14871)
  t905 = extract<63:56>(v14910)
  t906 = extract<55:48>(v14910)
  t907 = extract<47:40>(v14910)
  t908 = extract<39:32>(v14910)
  t909 = extract<31:24>(v14910)
  t910 = extract<23:16>(v14910)
  t911 = extract<15:8>(v14910)
  t912 = extract<63:56>(v14944)
  t913 = extract<55:48>(v14944)
  t914 = extract<47:40>(v14944)
  t915 = extract<39:32>(v14944)
  t916 = extract<31:24>(v14944)
  t917 = extract<23:16>(v14944)
  t918 = extract<15:8>(v14944)
  t919 = extract<63:56>(v15054)
  t920 = extract<55:48>(v15054)
  t921 = extract<47:40>(v15054)
  t922 = extract<39:32>(v15054)
  t923 = extract<31:24>(v15054)
  t924 = extract<23:16>(v15054)
  t925 = extract<15:8>(v15054)
  t926 = extract<7:0>(v15220)
  t927 = (0x2 * extract<7:0>(v15220))
  t928 = (0x3 * extract<7:0>(v15220))
  t929 = (0x4 * extract<7:0>(v15220))
  t930 = (0x5 * extract<7:0>(v15220))
  t931 = (0x6 * extract<7:0>(v15220))
  t932 = (0x7 * extract<7:0>(v15220))
  t933 = (0x8 * extract<7:0>(v15220))
  t934 = (0x9 * extract<7:0>(v15220))
  t935 = (0xa * extract<7:0>(v15220))
  t936 = (0xb * extract<7:0>(v15220))
  t937 = (0xc * extract<7:0>(v15220))
  t938 = (0xd * extract<7:0>(v15220))
  t939 = (0xe * extract<7:0>(v15220))
  t940 = (0xf * extract<7:0>(v15220))
  t941 = (0x10 * extract<7:0>(v15220))
  t942 = (0x11 * extract<7:0>(v15220))
  t943 = (0x12 * extract<7:0>(v15220))
  t944 = (0x13 * extract<7:0>(v15220))
  t945 = (0x14 * extract<7:0>(v15220))
  t946 = (0x15 * extract<7:0>(v15220))
  t947 = (0x16 * extract<7:0>(v15220))
  t948 = (0x17 * extract<7:0>(v15220))
  t949 = (0x18 * extract<7:0>(v15220))
  t950 = (0x19 * extract<7:0>(v15220))
  t951 = (0x1a * extract<7:0>(v15220))
  t952 = (0x1b * extract<7:0>(v15220))
  t953 = (0x1c * extract<7:0>(v15220))
  t954 = (0x1d * extract<7:0>(v15220))
  t955 = (0x1e * extract<7:0>(v15220))
  t956 = (0x1f * extract<7:0>(v15220))
  t957 = (0x20 * extract<7:0>(v15220))
  t958 = (0x21 * extract<7:0>(v15220))
  t959 = (0x22 * extract<7:0>(v15220))
  t960 = (0x23 * extract<7:0>(v15220))
  t961 = (0x24 * extract<7:0>(v15220))
  t962 = (0x25 * extract<7:0>(v15220))
  t963 = (0x26 * extract<7:0>(v15220))
  t964 = (0x27 * extract<7:0>(v15220))
  t965 = (0x28 * extract<7:0>(v15220))
  t966 = (0x29 * extract<7:0>(v15220))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1400c1a8e: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1404fadb8: mov rbp, rsp
    rbp = v2770;

    // 0x1404fadc2: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x1404fadca: mov rbx, qword ptr [r12 + 0xf0]
    rbx = v2406;

    // 0x1404fadd2: mov rsi, qword ptr [r12 + 0x198]
    rsi = v2731;

    // 0x1404fae0e: mov rdi, rdx
    rdi = v2849;

    // 0x1404fae44: add r9, rsi
    r9 = v2918;

    // 0x1404fae54: mov r11, rbx
    r11 = v2794;

    // 0x1404fae68: mov r9, rdx
    r9 = v2981;

    // 0x1404fae7a: add r9, rax
    r9 = v2994;

    // 0x1404fae84: mov r15, r14
    r15 = v3017;

    // 0x1404fae8b: add r15, r9
    r15 = v3009;

    // 0x1404fae9e: mov r8, qword ptr [r12 + 0x158]
    r8 = v2059;

    // 0x1404faea6: lea esi, [r8 + r15]
    rsi = t1;

    // 0x1404faeb2: and esi, edi
    rsi = t2;

    // 0x1404faebb: mov r12, r8
    r12 = v3054;

    // 0x1404faebe: shr r12, 0x18
    r12 = t3;

    // 0x1404faec2: mov r10, rcx
    r10 = v3047;

    // 0x1404faed4: seta r13b
    r13 = t4;

    // 0x1404faed8: add r12d, r13d
    r12 = t5;

    // 0x1404faedb: add r10d, r12d
    r10 = t5;

    // 0x1404faede: mov r15d, r10d
    r15 = t5;

    // 0x1404faee1: shl r10, 0x18
    r10 = t6;

    // 0x1404faee5: or rsi, r10
    rsi = t7;

    // 0x1404faee8: and r15d, edi
    r15 = t8;

    // 0x1404faeeb: shr r8, 0x30
    r8 = t9;

    // 0x1404faef5: seta r10b
    r10 = t10;

    // 0x1404faef9: mov rax, qword ptr [rbp - 0x40]
    rax = v2796;

    // 0x1404faf02: sub r12d, eax
    r12 = t11;

    // 0x1404faf05: and r12d, edi
    r12 = t12;

    // 0x1404faf12: sete r15b
    r15 = t13;

    // 0x1404faf16: and r15d, r13d
    r15 = t14;

    // 0x1404faf19: or r15d, r10d
    r15 = t15;

    // 0x1404faf2f: mov rax, qword ptr [rbp - 0x38]
    rax = v2794;

    // 0x1404faf48: mov rax, rcx
    rax = v3047;

    // 0x1404faf5d: add eax, r8d
    rax = t16;

    // 0x1404faf63: add eax, ebx
    rax = t16;

    // 0x1404faf65: add eax, r15d
    rax = t17;

    // 0x1404faf68: shl rax, 0x30
    rax = t18;

    // 0x1404faf76: and rsi, rcx
    rsi = t19;

    // 0x1404faf79: or rsi, rax
    rsi = t20;

    // 0x1404faf7c: mov rax, qword ptr [rbp - 0xd8]
    rax = v2673;

    // 0x1404faf83: mov rcx, qword ptr [rax]
    rcx = v2710;

    // 0x1404faf94: mov rcx, qword ptr [rax + 8]
    rcx = v2048;

    // 0x1404faf9c: mov rcx, qword ptr [rax + 0x30]
    rcx = v2050;

    // 0x1404fafb2: mov r12, qword ptr [rax + 0x50]
    r12 = v2054;

    // 0x1404fafb6: mov r15, qword ptr [rax + 0x88]
    r15 = v2058;

    // 0x1404fafbd: mov r13, qword ptr [rax + 0xa8]
    r13 = v2315;

    // 0x1404fafc4: mov rcx, qword ptr [rax + 0x100]
    rcx = v2055;

    // 0x1404fafd2: mov rdx, qword ptr [rax + 0x150]
    rdx = v2403;

    // 0x1404faff5: mov rax, qword ptr [rax + 0x170]
    rax = v2049;

    // 0x1404fb00d: mov rcx, qword ptr [rbp - 0x18]
    rcx = v2926;

    // 0x1404fb01f: mov rcx, qword ptr [rbp - 0x40]
    rcx = v2796;

    // 0x1404fb02d: mov r10, r14
    r10 = v3562;

    // 0x1404fb033: mov rax, r10
    rax = v3566;

    // 0x1404fb039: mov rdi, rsi
    rdi = v3555;

    // 0x1404fb050: mov r11, qword ptr [rbp - 0x90]
    r11 = v2849;

    // 0x1404fb083: mov rsi, r10
    rsi = v3566;

    // 0x1404fb09d: add rax, rdi
    rax = v3694;

    // 0x1404fb0b8: mov r8, rcx
    r8 = v3553;

    // 0x1404fb0be: mov rcx, qword ptr [rbp - 0x10]
    rcx = v2877;

    // 0x1404fb0c2: mov rsi, rcx
    rsi = v3730;

    // 0x1404fb0d9: mov r9, qword ptr [rbp - 0xe0]
    r9 = v2792;

    // 0x1404fb0e3: add rax, rdi
    rax = v3758;

    // 0x1404fb101: mov rbx, r8
    rbx = v3721;

    // 0x1404fb104: mov rsi, r14
    rsi = v3562;

    // 0x1404fb107: sub rsi, r15
    rsi = t21;

    // 0x1404fb10a: mov rdi, rsi
    rdi = v3791;

    // 0x1404fb10d: sub rdi, rax
    rdi = t22;

    // 0x1404fb11a: add r8, rdi
    r8 = t23;

    // 0x1404fb121: add rax, r15
    rax = t24;

    // 0x1404fb124: add rax, r8
    rax = v3823;

    // 0x1404fb142: mov rdi, rcx
    rdi = v3730;

    // 0x1404fb15c: add rax, r8
    rax = v3893;

    // 0x1404fb17a: mov rdi, rsi
    rdi = v3791;

    // 0x1404fb17d: sub rdi, rax
    rdi = t25;

    // 0x1404fb18a: add r8, rdi
    r8 = t26;

    // 0x1404fb191: add rax, r15
    rax = t27;

    // 0x1404fb194: add rax, r8
    rax = v3946;

    // 0x1404fb1c9: add rax, rdi
    rax = v4014;

    // 0x1404fb1e8: sub rsi, rax
    rsi = t28;

    // 0x1404fb1f5: add rdi, rsi
    rdi = t29;

    // 0x1404fb1fc: add rax, r15
    rax = t30;

    // 0x1404fb1ff: add rax, rdi
    rax = v4065;

    // 0x1404fb211: mov rsi, r14
    rsi = v3562;

    // 0x1404fb214: sub rsi, r12
    rsi = t31;

    // 0x1404fb217: mov rax, r11
    rax = v3607;

    // 0x1404fb250: add rsi, rax
    rsi = t32;

    // 0x1404fb257: lea rdx, [rdi + r12]
    rdx = t33;

    // 0x1404fb2a2: mov rcx, rax
    rcx = v4282;

    // 0x1404fb2a5: mov r11, rax
    r11 = v4282;

    // 0x1404fb2b9: imul rcx, qword ptr [rbp - 0x28]
    rcx = t34;

    // 0x1404fb2be: mov edx, ecx
    rdx = t35;

    // 0x1404fb2c5: and edx, eax
    rdx = t36;

    // 0x1404fb2cd: lea r10d, [rcx - 8]
    r10 = t37;

    // 0x1404fb2d1: and r10d, eax
    r10 = t38;

    // 0x1404fb2d4: mov rdx, rcx
    rdx = v4309;

    // 0x1404fb2d7: mov rsi, rcx
    rsi = v4309;

    // 0x1404fb2de: shr rdx, 0x18
    rdx = t39;

    // 0x1404fb2e2: mov ecx, edx
    rcx = t40;

    // 0x1404fb2e4: and ecx, eax
    rcx = t41;

    // 0x1404fb2fa: setb al
    rax = t42;

    // 0x1404fb2fd: lea ecx, [rax + rdx - 1]
    rcx = t43;

    // 0x1404fb301: mov r9, rdx
    r9 = v4359;

    // 0x1404fb30b: mov rdx, rcx
    rdx = v4404;

    // 0x1404fb30e: shl rdx, 0x18
    rdx = t44;

    // 0x1404fb312: or r10, rdx
    r10 = t45;

    // 0x1404fb315: mov rdx, rsi
    rdx = v4346;

    // 0x1404fb318: shr rdx, 0x30
    rdx = t46;

    // 0x1404fb31c: mov r8, rdx
    r8 = v4437;

    // 0x1404fb326: not ecx
    rcx = t47;

    // 0x1404fb330: setne dl
    rdx = t48;

    // 0x1404fb339: lea ecx, [rax + r9]
    rcx = t49;

    // 0x1404fb33d: sub ecx, ebx
    rcx = t50;

    // 0x1404fb33f: and ecx, edi
    rcx = t51;

    // 0x1404fb34a: sete sil
    rsi = t52;

    // 0x1404fb34e: and esi, eax
    rsi = t53;

    // 0x1404fb350: or esi, edx
    rsi = t54;

    // 0x1404fb352: lea eax, [r8 + rsi]
    rax = t55;

    // 0x1404fb356: dec eax
    rax = t56;

    // 0x1404fb358: shl rax, 0x30
    rax = t57;

    // 0x1404fb366: and r10, rcx
    r10 = t58;

    // 0x1404fb369: sub r10, r11
    r10 = t59;

    // 0x1404fb36c: add r10, rax
    r10 = t60;

    // 0x1404fb373: mov r13, qword ptr [rbp - 0x98]
    r13 = v3523;

    // 0x1404fb37a: mov rax, r13
    rax = v4592;

    // 0x1404fb37d: shr rax, 0x30
    rax = t61;

    // 0x1404fb385: mov rax, r15
    rax = v3478;

    // 0x1404fb388: shr rax, 0x30
    rax = t62;

    // 0x1404fb390: mov ecx, r13d
    rcx = t63;

    // 0x1404fb398: and ecx, eax
    rcx = t64;

    // 0x1404fb39d: mov edi, r15d
    rdi = t65;

    // 0x1404fb3a0: neg edi
    rdi = t66;

    // 0x1404fb3a2: and edi, eax
    rdi = t67;

    // 0x1404fb3a4: mov r9d, r13d
    r9 = t68;

    // 0x1404fb3a7: sub r9d, r15d
    r9 = t69;

    // 0x1404fb3aa: mov rsi, r15
    rsi = v3478;

    // 0x1404fb3ad: and r9d, eax
    r9 = t70;

    // 0x1404fb3b8: seta dl
    rdx = t71;

    // 0x1404fb3bb: mov r15, r13
    r15 = v4592;

    // 0x1404fb3be: shr r15, 0x18
    r15 = t72;

    // 0x1404fb3c2: mov ecx, r15d
    rcx = t73;

    // 0x1404fb3c5: and ecx, eax
    rcx = t74;

    // 0x1404fb3ca: lea ecx, [rdx + r15]
    rcx = t75;

    // 0x1404fb3ce: mov r11, rbx
    r11 = v4476;

    // 0x1404fb3d1: sub ecx, r11d
    rcx = t76;

    // 0x1404fb3d4: and ecx, eax
    rcx = t77;

    // 0x1404fb3e7: sete al
    rax = t78;

    // 0x1404fb3ea: and eax, edx
    rax = t79;

    // 0x1404fb3ec: mov r12, rsi
    r12 = v4686;

    // 0x1404fb3ef: mov r10, rsi
    r10 = v4686;

    // 0x1404fb3f9: shr r12, 0x18
    r12 = t80;

    // 0x1404fb40b: seta sil
    rsi = t81;

    // 0x1404fb40f: add r12d, esi
    r12 = t82;

    // 0x1404fb412: mov ecx, r15d
    rcx = t83;

    // 0x1404fb415: sub ecx, r12d
    rcx = t84;

    // 0x1404fb418: add ecx, edx
    rcx = t85;

    // 0x1404fb41a: mov edi, r12d
    rdi = t82;

    // 0x1404fb421: neg edi
    rdi = t86;

    // 0x1404fb423: and edi, r14d
    rdi = t87;

    // 0x1404fb429: mov r8d, ecx
    r8 = t85;

    // 0x1404fb42c: and r8d, r14d
    r8 = t88;

    // 0x1404fb434: seta dl
    rdx = t89;

    // 0x1404fb437: or edx, eax
    rdx = t90;

    // 0x1404fb43d: seta al
    rax = t91;

    // 0x1404fb440: lea ebx, [r11 + r12]
    rbx = t92;

    // 0x1404fb444: neg ebx
    rbx = t93;

    // 0x1404fb446: and ebx, r14d
    rbx = t94;

    // 0x1404fb453: sete r12b
    r12 = t95;

    // 0x1404fb457: and r12d, esi
    r12 = t96;

    // 0x1404fb45a: or r12d, eax
    r12 = t97;

    // 0x1404fb45d: mov rax, qword ptr [rbp - 0x10]
    rax = v4616;

    // 0x1404fb461: add eax, r12d
    rax = t98;

    // 0x1404fb464: mov rsi, qword ptr [rbp - 0x18]
    rsi = v4596;

    // 0x1404fb468: sub esi, eax
    rsi = t99;

    // 0x1404fb46a: add esi, edx
    rsi = t100;

    // 0x1404fb471: mov eax, esi
    rax = t100;

    // 0x1404fb473: and eax, ebx
    rax = t101;

    // 0x1404fb475: shr eax, 0xf
    rax = t102;

    // 0x1404fb478: shr r10, 0x3f
    r10 = t103;

    // 0x1404fb480: shr r13, 0x3f
    r13 = t104;

    // 0x1404fb484: mov r14d, r10d
    r14 = t105;

    // 0x1404fb487: xor r14b, r13b
    r14 = t106;

    // 0x1404fb48a: mov edx, r13d
    rdx = t107;

    // 0x1404fb48d: xor dl, al
    rdx = t108;

    // 0x1404fb48f: and dl, r14b
    rdx = t109;

    // 0x1404fb492: xor dl, al
    rdx = t110;

    // 0x1404fb494: shl rcx, 0x18
    rcx = t111;

    // 0x1404fb498: or r9, rcx
    r9 = t112;

    // 0x1404fb49b: shl rsi, 0x30
    rsi = t113;

    // 0x1404fb4a9: and r9, rax
    r9 = t114;

    // 0x1404fb4ac: or r9, rsi
    r9 = t115;

    // 0x1404fb4b9: mov rax, r9
    rax = v5177;

    // 0x1404fb4bc: xor rax, r10
    rax = t116;

    // 0x1404fb4bf: imul rax, r10
    rax = t117;

    // 0x1404fb4c3: mov rcx, rax
    rcx = v5195;

    // 0x1404fb4c6: shr rcx, 0x3c
    rcx = t118;

    // 0x1404fb4ca: mov rsi, rax
    rsi = v5195;

    // 0x1404fb4cd: shr rsi, 0x20
    rsi = t119;

    // 0x1404fb4d1: shr rsi, cl
    rsi = t120;

    // 0x1404fb4d4: xor rsi, rax
    rsi = t121;

    // 0x1404fb4e1: mov rdi, r9
    rdi = v5177;

    // 0x1404fb4e4: xor rdi, r8
    rdi = t122;

    // 0x1404fb4e7: imul rdi, r8
    rdi = t123;

    // 0x1404fb4eb: mov rcx, rdi
    rcx = v5242;

    // 0x1404fb4ee: shr rcx, 0x3c
    rcx = t124;

    // 0x1404fb4f2: mov rax, rdi
    rax = v5242;

    // 0x1404fb4f5: shr rax, 0x20
    rax = t125;

    // 0x1404fb4f9: shr rax, cl
    rax = t126;

    // 0x1404fb4fc: imul rsi, r10
    rsi = t127;

    // 0x1404fb500: xor rax, rdi
    rax = t128;

    // 0x1404fb503: imul rax, r8
    rax = t129;

    // 0x1404fb507: xor rax, rsi
    rax = t130;

    // 0x1404fb514: mov r8, r9
    r8 = v5177;

    // 0x1404fb517: xor r8, rdi
    r8 = t131;

    // 0x1404fb51a: imul r8, rdi
    r8 = t132;

    // 0x1404fb51e: mov rcx, r8
    rcx = v5304;

    // 0x1404fb521: shr rcx, 0x3c
    rcx = t133;

    // 0x1404fb525: mov r10, r8
    r10 = v5304;

    // 0x1404fb528: shr r10, 0x20
    r10 = t134;

    // 0x1404fb52c: shr r10, cl
    r10 = t135;

    // 0x1404fb539: xor rcx, rax
    rcx = t136;

    // 0x1404fb53c: xor r10, r8
    r10 = t137;

    // 0x1404fb53f: imul r10, rdi
    r10 = t138;

    // 0x1404fb543: xor r10, rsi
    r10 = t139;

    // 0x1404fb550: xor rax, r10
    rax = t140;

    // 0x1404fb553: or rax, rcx
    rax = t141;

    // 0x1404fb560: xor r9, rdi
    r9 = t142;

    // 0x1404fb563: imul r9, rdi
    r9 = t143;

    // 0x1404fb567: mov rcx, r9
    rcx = v5385;

    // 0x1404fb56a: shr rcx, 0x3c
    rcx = t144;

    // 0x1404fb56e: mov r8, r9
    r8 = v5385;

    // 0x1404fb571: shr r8, 0x20
    r8 = t145;

    // 0x1404fb575: shr r8, cl
    r8 = t146;

    // 0x1404fb578: xor r8, r9
    r8 = t147;

    // 0x1404fb57b: imul r8, rdi
    r8 = t148;

    // 0x1404fb57f: xor r8, rsi
    r8 = t149;

    // 0x1404fb58c: xor rcx, r8
    rcx = t150;

    // 0x1404fb58f: or rcx, rax
    rcx = t151;

    // 0x1404fb592: setne al
    rax = t152;

    // 0x1404fb595: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v3450;

    // 0x1404fb59c: mov r11, rcx
    r11 = v5450;

    // 0x1404fb59f: shr r11, 0x30
    r11 = t153;

    // 0x1404fb5a3: add r11d, dword ptr [rbp - 0x18]
    r11 = t154;

    // 0x1404fb5a7: not dl
    rdx = t155;

    // 0x1404fb5a9: and al, dl
    rax = t156;

    // 0x1404fb5ab: xor r13b, al
    r13 = t157;

    // 0x1404fb5ae: and r13b, r14b
    r13 = t158;

    // 0x1404fb5b1: xor r13b, al
    r13 = t159;

    // 0x1404fb5b4: mov rdx, rcx
    rdx = v5450;

    // 0x1404fb5b7: shr rdx, 0x18
    rdx = t160;

    // 0x1404fb5bb: add r15d, edx
    r15 = t161;

    // 0x1404fb5be: mov rax, qword ptr [rbp - 0x98]
    rax = v3523;

    // 0x1404fb5c5: add eax, ecx
    rax = t162;

    // 0x1404fb5c7: mov edi, eax
    rdi = t162;

    // 0x1404fb5cf: and edi, r10d
    rdi = t163;

    // 0x1404fb5de: seta cl
    rcx = t164;

    // 0x1404fb5e1: lea r8d, [rcx + r15]
    r8 = t165;

    // 0x1404fb5e5: mov edi, r8d
    rdi = t165;

    // 0x1404fb5e8: mov r9, r8
    r9 = v5570;

    // 0x1404fb5f2: and edi, r10d
    rdi = t166;

    // 0x1404fb601: seta r8b
    r8 = t167;

    // 0x1404fb605: mov edi, ecx
    rdi = t168;

    // 0x1404fb607: mov rsi, qword ptr [rbp - 0x78]
    rsi = v4750;

    // 0x1404fb60b: sub edi, esi
    rdi = t169;

    // 0x1404fb60d: add edi, edx
    rdi = t170;

    // 0x1404fb60f: and edi, r14d
    rdi = t171;

    // 0x1404fb61e: sete dl
    rdx = t172;

    // 0x1404fb621: and edx, ecx
    rdx = t173;

    // 0x1404fb623: or edx, r8d
    rdx = t174;

    // 0x1404fb626: mov r10, rdx
    r10 = v5668;

    // 0x1404fb629: sub eax, dword ptr [rbp - 0xd0]
    rax = t175;

    // 0x1404fb62f: and eax, r14d
    rax = t176;

    // 0x1404fb637: seta dl
    rdx = t177;

    // 0x1404fb63a: mov edi, r9d
    rdi = t165;

    // 0x1404fb63d: sub edi, esi
    rdi = t178;

    // 0x1404fb63f: add edi, edx
    rdi = t179;

    // 0x1404fb641: and edi, r14d
    rdi = t180;

    // 0x1404fb64e: sete r8b
    r8 = t181;

    // 0x1404fb652: sub r15d, dword ptr [rbp - 0x80]
    r15 = t182;

    // 0x1404fb656: and r8d, edx
    r8 = t183;

    // 0x1404fb659: add ecx, edx
    rcx = t184;

    // 0x1404fb65b: add ecx, r15d
    rcx = t185;

    // 0x1404fb65e: mov edx, ecx
    rdx = t185;

    // 0x1404fb660: and edx, r14d
    rdx = t186;

    // 0x1404fb668: seta dil
    rdi = t187;

    // 0x1404fb66c: or edi, r8d
    rdi = t188;

    // 0x1404fb66f: add r10d, r11d
    r10 = t189;

    // 0x1404fb679: mov esi, r10d
    rsi = t189;

    // 0x1404fb67c: sub esi, dword ptr [rbp - 0x10]
    rsi = t190;

    // 0x1404fb67f: add esi, edi
    rsi = t191;

    // 0x1404fb681: sub esi, r12d
    rsi = t192;

    // 0x1404fb684: and r10d, ebx
    r10 = t193;

    // 0x1404fb687: and ebx, esi
    rbx = t194;

    // 0x1404fb689: shr ebx, 0xf
    rbx = t195;

    // 0x1404fb68c: shr r10d, 0xf
    r10 = t196;

    // 0x1404fb690: mov r14, qword ptr [rbp - 0x50]
    r14 = v5088;

    // 0x1404fb694: xor r14b, r10b
    r14 = t197;

    // 0x1404fb697: mov edx, r10d
    rdx = t196;

    // 0x1404fb69a: xor dl, bl
    rdx = t198;

    // 0x1404fb69c: and dl, r14b
    rdx = t199;

    // 0x1404fb69f: xor dl, bl
    rdx = t200;

    // 0x1404fb6a1: shl rcx, 0x18
    rcx = t201;

    // 0x1404fb6a5: or rax, rcx
    rax = t202;

    // 0x1404fb6a8: shl rsi, 0x30
    rsi = t203;

    // 0x1404fb6b6: and rax, rcx
    rax = t204;

    // 0x1404fb6b9: or rax, rsi
    rax = t205;

    // 0x1404fb6c6: mov r8, rax
    r8 = v5971;

    // 0x1404fb6c9: xor r8, rdi
    r8 = t206;

    // 0x1404fb6cc: imul r8, rdi
    r8 = t207;

    // 0x1404fb6d0: mov rcx, r8
    rcx = v5989;

    // 0x1404fb6d3: shr rcx, 0x3c
    rcx = t208;

    // 0x1404fb6d7: mov rsi, r8
    rsi = v5989;

    // 0x1404fb6da: shr rsi, 0x20
    rsi = t209;

    // 0x1404fb6de: shr rsi, cl
    rsi = t210;

    // 0x1404fb6eb: mov r11, rax
    r11 = v5971;

    // 0x1404fb6ee: xor r11, r9
    r11 = t211;

    // 0x1404fb6f1: imul r11, r9
    r11 = t212;

    // 0x1404fb6f5: mov rcx, r11
    rcx = v6029;

    // 0x1404fb6f8: shr rcx, 0x3c
    rcx = t213;

    // 0x1404fb6fc: mov rbx, r11
    rbx = v6029;

    // 0x1404fb6ff: shr rbx, 0x20
    rbx = t214;

    // 0x1404fb703: shr rbx, cl
    rbx = t215;

    // 0x1404fb706: xor rsi, r8
    rsi = t216;

    // 0x1404fb709: imul rsi, rdi
    rsi = t217;

    // 0x1404fb70d: xor rbx, r11
    rbx = t218;

    // 0x1404fb710: imul rbx, r9
    rbx = t219;

    // 0x1404fb714: xor rbx, rsi
    rbx = t220;

    // 0x1404fb721: xor rdi, rbx
    rdi = t221;

    // 0x1404fb72e: mov r9, rax
    r9 = v5971;

    // 0x1404fb731: xor r9, r8
    r9 = t222;

    // 0x1404fb734: imul r9, r8
    r9 = t223;

    // 0x1404fb738: mov rcx, r9
    rcx = v6107;

    // 0x1404fb73b: shr rcx, 0x3c
    rcx = t224;

    // 0x1404fb73f: mov r11, r9
    r11 = v6107;

    // 0x1404fb742: shr r11, 0x20
    r11 = t225;

    // 0x1404fb746: shr r11, cl
    r11 = t226;

    // 0x1404fb749: xor r11, r9
    r11 = t227;

    // 0x1404fb74c: imul r11, r8
    r11 = t228;

    // 0x1404fb750: xor r11, rsi
    r11 = t229;

    // 0x1404fb75d: xor r8, r11
    r8 = t230;

    // 0x1404fb760: or r8, rdi
    r8 = t231;

    // 0x1404fb76d: xor rax, rdi
    rax = t232;

    // 0x1404fb770: imul rax, rdi
    rax = t233;

    // 0x1404fb774: mov rcx, rax
    rcx = v6179;

    // 0x1404fb777: shr rcx, 0x3c
    rcx = t234;

    // 0x1404fb77b: mov r9, rax
    r9 = v6179;

    // 0x1404fb77e: shr r9, 0x20
    r9 = t235;

    // 0x1404fb782: shr r9, cl
    r9 = t236;

    // 0x1404fb785: xor r9, rax
    r9 = t237;

    // 0x1404fb788: imul r9, rdi
    r9 = t238;

    // 0x1404fb78c: xor r9, rsi
    r9 = t239;

    // 0x1404fb799: xor rax, r9
    rax = t240;

    // 0x1404fb79c: or rax, r8
    rax = t241;

    // 0x1404fb79f: not dl
    rdx = t242;

    // 0x1404fb7a1: setne al
    rax = t243;

    // 0x1404fb7a4: and al, dl
    rax = t244;

    // 0x1404fb7a6: xor r10b, al
    r10 = t245;

    // 0x1404fb7a9: and r10b, r14b
    r10 = t246;

    // 0x1404fb7ac: xor r10b, al
    r10 = t247;

    // 0x1404fb7af: movzx ecx, r13b
    rcx = t248;

    // 0x1404fb7b3: mov eax, r10d
    rax = t249;

    // 0x1404fb7b6: not al
    rax = t250;

    // 0x1404fb7b8: or al, cl
    rax = t251;

    // 0x1404fb7ba: mov r13, rcx
    r13 = v6276;

    // 0x1404fb7c4: movzx eax, al
    rax = t252;

    // 0x1404fb7c7: and eax, 1
    rax = t253;

    // 0x1404fb7ca: imul rax, qword ptr [rbp - 0x30]
    rax = t254;

    // 0x1404fb7cf: add rax, qword ptr [rbp - 0x20]
    rax = t255;

    // 0x1404fb7d3: mov r12, qword ptr [rbp - 0x90]
    r12 = v2849;

    // 0x1404fb7f3: imul rdx, qword ptr [rbp - 0x28]
    rdx = t256;

    // 0x1404fb802: mov rdi, rcx
    rdi = v6335;

    // 0x1404fb805: mov r8, rcx
    r8 = v6335;

    // 0x1404fb808: xor rdi, rax
    rdi = v6343;

    // 0x1404fb80f: mov rcx, rdi
    rcx = v6356;

    // 0x1404fb816: mov rsi, rdi
    rsi = v6356;

    // 0x1404fb827: add rdx, rcx
    rdx = t257;

    // 0x1404fb83b: mov rdi, r8
    rdi = v6347;

    // 0x1404fb83e: xor rdi, rax
    rdi = v6406;

    // 0x1404fb845: mov rcx, rdi
    rcx = v6417;

    // 0x1404fb84c: mov rbx, rdi
    rbx = v6417;

    // 0x1404fb85d: mov rax, qword ptr [rbp - 0x48]
    rax = v4309;

    // 0x1404fb861: sub rax, r11
    rax = t258;

    // 0x1404fb88d: mov rdi, r8
    rdi = v6347;

    // 0x1404fb890: mov r9, r8
    r9 = v6347;

    // 0x1404fb897: xor rdi, rsi
    rdi = v6502;

    // 0x1404fb89e: mov rcx, rdi
    rcx = v6526;

    // 0x1404fb8a5: mov r8, rdi
    r8 = v6526;

    // 0x1404fb8ac: shr r8, cl
    r8 = v6541;

    // 0x1404fb8df: mov rdi, r9
    rdi = v6506;

    // 0x1404fb8e2: xor rdi, rsi
    rdi = v6601;

    // 0x1404fb8e9: mov rcx, rdi
    rcx = v6612;

    // 0x1404fb8f0: mov r8, rdi
    r8 = v6612;

    // 0x1404fb917: movzx edi, r10b
    rdi = t259;

    // 0x1404fb933: mov rcx, rdi
    rcx = v6680;

    // 0x1404fb936: or rcx, rsi
    rcx = t260;

    // 0x1404fb939: imul rcx, rdx
    rcx = t261;

    // 0x1404fb93d: add rax, rcx
    rax = t262;

    // 0x1404fb940: imul rdx, rsi
    rdx = v6387;

    // 0x1404fb944: sub rdx, rcx
    rdx = t263;

    // 0x1404fb951: mov r8, qword ptr [rbp - 0x38]
    r8 = v2794;

    // 0x1404fb955: mov rdi, r8
    rdi = v6757;

    // 0x1404fb958: xor rdi, rsi
    rdi = v6755;

    // 0x1404fb95f: mov rcx, rdi
    rcx = v6768;

    // 0x1404fb966: mov r9, rdi
    r9 = v6768;

    // 0x1404fb970: imul rdx, r13
    rdx = t264;

    // 0x1404fb974: add rdx, rax
    rdx = t265;

    // 0x1404fb97e: mov r14, r9
    r14 = v6816;

    // 0x1404fb98b: mov rdi, r8
    rdi = v6757;

    // 0x1404fb98e: mov r10, r8
    r10 = v6757;

    // 0x1404fb991: xor rdi, rsi
    rdi = v6822;

    // 0x1404fb998: mov rcx, rdi
    rcx = v6835;

    // 0x1404fb99f: mov rax, rdi
    rax = v6835;

    // 0x1404fb9b3: mov r9, r10
    r9 = v6826;

    // 0x1404fb9b6: mov r15, r10
    r15 = v6826;

    // 0x1404fb9b9: xor r9, r8
    r9 = v6864;

    // 0x1404fb9c0: mov rcx, r9
    rcx = v6877;

    // 0x1404fb9c7: mov r10, r9
    r10 = v6877;

    // 0x1404fb9df: mov r9, r12
    r9 = v6327;

    // 0x1404fba1f: mov rdi, r15
    rdi = v6868;

    // 0x1404fba22: mov r12, r15
    r12 = v6868;

    // 0x1404fba25: xor rdi, rsi
    rdi = v6985;

    // 0x1404fba2c: mov rcx, rdi
    rcx = v6998;

    // 0x1404fba33: mov r10, rdi
    r10 = v6998;

    // 0x1404fba5a: mov r15, rsi
    r15 = v7062;

    // 0x1404fba6e: mov rdi, r12
    rdi = v6989;

    // 0x1404fba71: xor rdi, rsi
    rdi = v7077;

    // 0x1404fba78: mov rcx, rdi
    rcx = v7088;

    // 0x1404fba7f: mov r10, rdi
    r10 = v7088;

    // 0x1404fbac3: mov rdi, rcx
    rdi = v7161;

    // 0x1404fbac6: mov r10, rcx
    r10 = v7161;

    // 0x1404fbac9: xor rdi, rsi
    rdi = v7174;

    // 0x1404fbad0: mov rcx, rdi
    rcx = v7187;

    // 0x1404fbad7: mov rdx, rdi
    rdx = v7187;

    // 0x1404fbaf2: mov rdi, r10
    rdi = v7178;

    // 0x1404fbaf5: mov r14, r10
    r14 = v7178;

    // 0x1404fbaf8: xor rdi, rsi
    rdi = v7227;

    // 0x1404fbaff: mov rcx, rdi
    rcx = v7240;

    // 0x1404fbb06: mov r10, rdi
    r10 = v7240;

    // 0x1404fbb25: mov rax, qword ptr [rbp - 0x40]
    rax = v2796;

    // 0x1404fbb3a: sub r12, r8
    r12 = v7324;

    // 0x1404fbb61: mov rsi, r14
    rsi = v7231;

    // 0x1404fbb64: xor rsi, rax
    rsi = v7364;

    // 0x1404fbb6b: mov rcx, rsi
    rcx = v7375;

    // 0x1404fbb72: mov r10, rsi
    r10 = v7375;

    // 0x1404fbba2: mov r10, r14
    r10 = v7231;

    // 0x1404fbba5: mov r15, r14
    r15 = v7231;

    // 0x1404fbbaf: xor r10, rsi
    r10 = v7441;

    // 0x1404fbbb6: mov rcx, r10
    rcx = v7465;

    // 0x1404fbbbd: mov r11, r10
    r11 = v7465;

    // 0x1404fbbf2: mov r10, r15
    r10 = v7445;

    // 0x1404fbbf5: xor r10, rsi
    r10 = v7538;

    // 0x1404fbbfc: mov rcx, r10
    rcx = v7549;

    // 0x1404fbc03: mov r11, r10
    r11 = v7549;

    // 0x1404fbc13: mov r15, r14
    r15 = v7585;

    // 0x1404fbc2b: add r12, r8
    r12 = v7300;

    // 0x1404fbc2e: mov rax, r11
    rax = v7616;

    // 0x1404fbc31: sub rax, r12
    rax = v7642;

    // 0x1404fbc51: mov rdi, r8
    rdi = v7656;

    // 0x1404fbc54: xor rdi, rsi
    rdi = v7660;

    // 0x1404fbc5b: mov rcx, rdi
    rcx = v7671;

    // 0x1404fbc62: mov r14, rdi
    r14 = v7671;

    // 0x1404fbc8a: mov rsi, r8
    rsi = v7656;

    // 0x1404fbc8d: xor rsi, rax
    rsi = v7721;

    // 0x1404fbc94: mov rcx, rsi
    rcx = v7732;

    // 0x1404fbc9b: mov r10, rsi
    r10 = v7732;

    // 0x1404fbcd7: mov rsi, r8
    rsi = v7656;

    // 0x1404fbcda: xor rsi, rax
    rsi = v7812;

    // 0x1404fbce1: mov rcx, rsi
    rcx = v7823;

    // 0x1404fbce8: mov r10, rsi
    r10 = v7823;

    // 0x1404fbd1f: mov r10, r8
    r10 = v7656;

    // 0x1404fbd22: xor r10, rsi
    r10 = v7899;

    // 0x1404fbd29: mov rcx, r10
    rcx = v7910;

    // 0x1404fbd30: mov r13, r10
    r13 = v7910;

    // 0x1404fbd37: shr r13, cl
    r13 = v7925;

    // 0x1404fbd69: xor r8, rsi
    r8 = v7986;

    // 0x1404fbd70: mov rcx, r8
    rcx = v7995;

    // 0x1404fbd77: mov r11, r8
    r11 = v7995;

    // 0x1404fbd96: mov rcx, r11
    rcx = v8035;

    // 0x1404fbd99: sub rcx, r14
    rcx = v8055;

    // 0x1404fbdc0: mov rsi, qword ptr [rbp - 0x80]
    rsi = v6347;

    // 0x1404fbdc4: xor rsi, rax
    rsi = v8107;

    // 0x1404fbdcb: mov rcx, rsi
    rcx = v8118;

    // 0x1404fbdd2: mov rdi, rsi
    rdi = v8118;

    // 0x1404fbde6: mov rax, rdi
    rax = v8158;

    // 0x1404fbdf4: mov rsi, r9
    rsi = v6928;

    // 0x1404fbdf7: mov rdi, qword ptr [rbp - 0x18]
    rdi = v6704;

    // 0x1404fbe00: sub r14, r13
    r14 = v8193;

    // 0x1404fbe10: add rcx, r14
    rcx = v8211;

    // 0x1404fbe13: mov rax, rcx
    rax = v8219;

    // 0x1404fbe1a: mov r9, rdi
    r9 = v8186;

    // 0x1404fbe1d: sub r14, rax
    r14 = v8201;

    // 0x1404fbe2a: add rdi, r14
    rdi = v8243;

    // 0x1404fbe2d: mov r8, qword ptr [rbp - 0x78]
    r8 = v6680;

    // 0x1404fbe31: mov ebx, r8d
    rbx = t259;

    // 0x1404fbe34: and bl, sil
    rbx = t266;

    // 0x1404fbe37: mov r8, rsi
    r8 = v8182;

    // 0x1404fbe45: sub r14, rdi
    r14 = v8235;

    // 0x1404fbe52: add r14, rsi
    r14 = v8291;

    // 0x1404fbe55: add r13, r15
    r13 = v7772;

    // 0x1404fbe58: sub rdx, r13
    rdx = v7702;

    // 0x1404fbe5b: add r12, qword ptr [rbp - 0xe8]
    r12 = v3422;

    // 0x1404fbe62: add r12, r13
    r12 = v8317;

    // 0x1404fbe65: sub rdx, rax
    rdx = v8309;

    // 0x1404fbe68: sub rcx, rax
    rcx = v8219;

    // 0x1404fbe6b: add r12, rax
    r12 = v8325;

    // 0x1404fbe6e: sub rdx, rdi
    rdx = v8333;

    // 0x1404fbe71: sub rcx, rdi
    rcx = v8341;

    // 0x1404fbe74: add r12, rdi
    r12 = v8349;

    // 0x1404fbe77: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v6276;

    // 0x1404fbe7e: mov eax, esi
    rax = t248;

    // 0x1404fbe80: and al, r8b
    rax = t267;

    // 0x1404fbe8e: sub rdx, r14
    rdx = v8357;

    // 0x1404fbe91: sub rcx, r14
    rcx = v8365;

    // 0x1404fbe94: add r12, r14
    r12 = v8373;

    // 0x1404fbe97: mov eax, esi
    rax = t248;

    // 0x1404fbea4: sub rcx, rdx
    rcx = v8417;

    // 0x1404fbea7: add r12, rdx
    r12 = v8425;

    // 0x1404fbeaa: mov eax, esi
    rax = t248;

    // 0x1404fbeac: mov r8, r9
    r8 = v8233;

    // 0x1404fbec1: add r12, rcx
    r12 = v8465;

    // 0x1404fbed2: mov r9, qword ptr [rbp - 0x160]
    r9 = v4263;

    // 0x1404fbed9: mov rax, r9
    rax = v8527;

    // 0x1404fbef1: mov r15, qword ptr [rbp - 0x28]
    r15 = v3437;

    // 0x1404fbef5: add r15, rdx
    r15 = t268;

    // 0x1404fbefd: mov r11, qword ptr [rbp - 0x48]
    r11 = v4309;

    // 0x1404fbf01: lea edi, [r11 + 0x10]
    rdi = t269;

    // 0x1404fbf0a: and edi, ebx
    rdi = t270;

    // 0x1404fbf12: mov rdx, qword ptr [rbp - 0x158]
    rdx = v4359;

    // 0x1404fbf19: adc edx, 0
    rdx = t271;

    // 0x1404fbf1c: and ebx, edx
    rbx = t272;

    // 0x1404fbf1e: shl rdx, 0x18
    rdx = t273;

    // 0x1404fbf22: or rdi, rdx
    rdi = t274;

    // 0x1404fbf2b: mov rdx, qword ptr [rbp - 0x150]
    rdx = v4437;

    // 0x1404fbf32: adc dx, 0
    rdx = t275;

    // 0x1404fbf36: movzx edx, dx
    rdx = t276;

    // 0x1404fbf39: shl rdx, 0x30
    rdx = t277;

    // 0x1404fbf47: and rdi, rbx
    rdi = t278;

    // 0x1404fbf4a: or rdi, rdx
    rdi = t279;

    // 0x1404fbf57: imul rdx, rdi
    rdx = t280;

    // 0x1404fbf5b: add rdx, rax
    rdx = t281;

    // 0x1404fbf5e: add rax, r11
    rax = t282;

    // 0x1404fbf61: sub rdx, r15
    rdx = v8675;

    // 0x1404fbf64: add rdx, rsi
    rdx = t283;

    // 0x1404fbf67: mov rdi, rdx
    rdi = v8699;

    // 0x1404fbf6a: mov r11, qword ptr [rbp - 0x30]
    r11 = v7306;

    // 0x1404fbf72: sub rax, r15
    rax = v8683;

    // 0x1404fbf75: sub rax, rdi
    rax = v8715;

    // 0x1404fbf78: add rax, rsi
    rax = t284;

    // 0x1404fbf8f: sub rdx, rdi
    rdx = v8699;

    // 0x1404fbf92: add r15, r14
    r15 = v8749;

    // 0x1404fbf95: add r15, rdi
    r15 = v8765;

    // 0x1404fbf98: mov rcx, qword ptr [rbp - 0x70]
    rcx = v8266;

    // 0x1404fbf9c: or rcx, r8
    rcx = v8475;

    // 0x1404fbfa3: mov r8, rcx
    r8 = v8783;

    // 0x1404fbfa6: mov r13, qword ptr [rbp - 0x20]
    r13 = v8089;

    // 0x1404fbfaa: or r8, r13
    r8 = v8803;

    // 0x1404fbfad: mov rcx, qword ptr [rbp - 0x10]
    rcx = v7585;

    // 0x1404fbfb1: or r8, rcx
    r8 = v8812;

    // 0x1404fbfb4: mov rcx, r8
    rcx = v8814;

    // 0x1404fbfc2: sub rdx, rcx
    rdx = v8757;

    // 0x1404fbfc5: sub rax, rcx
    rax = v8731;

    // 0x1404fbfc8: add r15, rcx
    r15 = v8773;

    // 0x1404fbfcb: mov r10, qword ptr [rbp - 0x58]
    r10 = v8392;

    // 0x1404fbfd3: sub rax, rdx
    rax = v8846;

    // 0x1404fbfd6: add r15, rdx
    r15 = v8854;

    // 0x1404fbfd9: mov rbx, qword ptr [rbp - 0x68]
    rbx = v8435;

    // 0x1404fbfdd: mov rdx, rbx
    rdx = v8884;

    // 0x1404fbfe0: or rdx, qword ptr [rbp - 0xc0]
    rdx = v8488;

    // 0x1404fbfef: add r15, rax
    r15 = v8876;

    // 0x1404fbff2: mov rsi, r9
    rsi = v8527;

    // 0x1404fbffc: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v3450;

    // 0x1404fc003: add rcx, rsi
    rcx = t285;

    // 0x1404fc010: lea rdi, [rcx + rax]
    rdi = t286;

    // 0x1404fc014: mov r9, qword ptr [rbp - 0x60]
    r9 = v7282;

    // 0x1404fc01c: sub rsi, rdi
    rsi = v8920;

    // 0x1404fc022: add rsi, qword ptr [rbp - 0xf0]
    rsi = v8956;

    // 0x1404fc029: mov rax, rsi
    rax = v8964;

    // 0x1404fc030: sub rcx, rdi
    rcx = v8930;

    // 0x1404fc033: sub rcx, rax
    rcx = v8978;

    // 0x1404fc040: add rcx, r11
    rcx = t287;

    // 0x1404fc043: add rdi, qword ptr [rbp - 0x178]
    rdi = v3623;

    // 0x1404fc04a: sub rsi, rax
    rsi = v8964;

    // 0x1404fc04d: add rdi, rax
    rdi = v9004;

    // 0x1404fc054: sub rsi, r8
    rsi = v9012;

    // 0x1404fc057: sub rcx, r8
    rcx = v8996;

    // 0x1404fc05a: add rdi, r8
    rdi = v9020;

    // 0x1404fc061: mov r8, r10
    r8 = v8862;

    // 0x1404fc064: sub rcx, rsi
    rcx = v9040;

    // 0x1404fc067: add rdi, rsi
    rdi = v9048;

    // 0x1404fc06e: add rdi, rcx
    rdi = v9070;

    // 0x1404fc07b: mov rsi, qword ptr [rbp - 0x40]
    rsi = v2796;

    // 0x1404fc082: mov rdx, qword ptr [rbp - 0x180]
    rdx = v3463;

    // 0x1404fc0a6: mov r10, qword ptr [rbp - 0x30]
    r10 = v7306;

    // 0x1404fc0aa: mov rcx, r10
    rcx = v9131;

    // 0x1404fc0ad: or rcx, r9
    rcx = v8942;

    // 0x1404fc0b0: or rcx, r13
    rcx = v8803;

    // 0x1404fc0b3: mov r13, qword ptr [rbp - 0x28]
    r13 = v8783;

    // 0x1404fc0b7: or rcx, r13
    rcx = v9149;

    // 0x1404fc0ba: or rcx, r8
    rcx = v9060;

    // 0x1404fc0bd: or rcx, qword ptr [rbp - 0x10]
    rcx = v7585;

    // 0x1404fc0c1: or rcx, rbx
    rcx = v8884;

    // 0x1404fc0c8: add r11, rax
    r11 = v9123;

    // 0x1404fc0cb: mov rax, qword ptr [rbp - 0x50]
    rax = v8541;

    // 0x1404fc0cf: add rax, qword ptr [rbp - 0x168]
    rax = t288;

    // 0x1404fc0da: add rax, r14
    rax = v8749;

    // 0x1404fc0ee: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v4686;

    // 0x1404fc0f5: sub rdx, rax
    rdx = t289;

    // 0x1404fc102: add r8, rdx
    r8 = t290;

    // 0x1404fc116: add r9, r8
    r9 = v9259;

    // 0x1404fc119: mov rcx, qword ptr [rbp - 0x138]
    rcx = v5570;

    // 0x1404fc120: shl rcx, 0x18
    rcx = t291;

    // 0x1404fc124: mov rax, qword ptr [rbp - 0x148]
    rax = v5534;

    // 0x1404fc12b: or rax, rcx
    rax = t292;

    // 0x1404fc138: and rax, rcx
    rax = t293;

    // 0x1404fc13b: mov rcx, qword ptr [rbp - 0x130]
    rcx = v5829;

    // 0x1404fc142: shl rcx, 0x30
    rcx = t294;

    // 0x1404fc146: or rax, rcx
    rax = t295;

    // 0x1404fc153: imul r14, rax
    r14 = t296;

    // 0x1404fc161: imul rcx, rax
    rcx = t297;

    // 0x1404fc165: mov rax, qword ptr [rbp - 0x38]
    rax = v2794;

    // 0x1404fc169: sub r14, rax
    r14 = v9320;

    // 0x1404fc16c: mov rdx, r14
    rdx = v9332;

    // 0x1404fc173: sub rcx, rax
    rcx = v9326;

    // 0x1404fc188: sub rcx, rdx
    rcx = v9346;

    // 0x1404fc18b: mov r10, qword ptr [rbp - 0x10]
    r10 = v7585;

    // 0x1404fc18f: mov rsi, r10
    rsi = v9370;

    // 0x1404fc196: add rdx, rsi
    rdx = v9374;

    // 0x1404fc199: sub rax, rdx
    rax = v9358;

    // 0x1404fc1a1: sub rcx, rsi
    rcx = v9362;

    // 0x1404fc1a4: sub rcx, rax
    rcx = v9398;

    // 0x1404fc1a7: sub r14, rdx
    r14 = v9332;

    // 0x1404fc1aa: add rsi, r8
    rsi = v9354;

    // 0x1404fc1ad: sub r14, rax
    r14 = v9414;

    // 0x1404fc1b0: add rsi, rax
    rsi = v9394;

    // 0x1404fc1b7: sub r14, r13
    r14 = v9430;

    // 0x1404fc1ba: sub rcx, r13
    rcx = v9406;

    // 0x1404fc1bd: add rsi, r13
    rsi = v9446;

    // 0x1404fc1c0: mov rbx, qword ptr [rbp - 0x58]
    rbx = v8392;

    // 0x1404fc1c8: sub rcx, r14
    rcx = v9458;

    // 0x1404fc1cb: add rsi, r14
    rsi = v9476;

    // 0x1404fc1ce: mov r13, qword ptr [rbp - 0x48]
    r13 = v8888;

    // 0x1404fc1d6: add rsi, rcx
    rsi = v9498;

    // 0x1404fc1d9: mov rax, qword ptr [rbp - 0x100]
    rax = v7879;

    // 0x1404fc204: mov r12, qword ptr [rbp - 0xd8]
    r12 = v2673;

    // 0x1404fc21e: mov rax, qword ptr [rbp - 0x50]
    rax = v9205;

    // 0x1404fc237: mov rdi, r12
    rdi = v9541;

    // 0x1404fc258: mov r14, qword ptr [rbp - 0x188]
    r14 = v3482;

    // 0x1404fc25f: mov esi, r14d
    rsi = t298;

    // 0x1404fc262: or rsi, rdx
    rsi = t299;

    // 0x1404fc273: imul rdx, rsi
    rdx = t300;

    // 0x1404fc280: mov r12, r10
    r12 = v9370;

    // 0x1404fc29c: add rcx, r14
    rcx = v9645;

    // 0x1404fc29f: sub rdx, r14
    rdx = t301;

    // 0x1404fc2a2: add rdx, rsi
    rdx = v9712;

    // 0x1404fc2aa: add rcx, rdx
    rcx = v9704;

    // 0x1404fc2ad: sub rsi, rdx
    rsi = v9696;

    // 0x1404fc2b0: imul rax, r14
    rax = t302;

    // 0x1404fc2b4: add rax, rsi
    rax = v9748;

    // 0x1404fc2bb: add rcx, rsi
    rcx = v9732;

    // 0x1404fc2be: sub rax, rsi
    rax = v9752;

    // 0x1404fc2c5: add rax, rcx
    rax = v9764;

    // 0x1404fc2cf: mov r13, rdi
    r13 = v9622;

    // 0x1404fc2dc: mov r9, qword ptr [rbp - 0x190]
    r9 = v3510;

    // 0x1404fc2eb: mov rdi, qword ptr [rbp - 0x198]
    rdi = v3497;

    // 0x1404fc301: mov rcx, qword ptr [rbp - 0x120]
    rcx = v7062;

    // 0x1404fc316: mov rax, qword ptr [rbp - 0x90]
    rax = v2849;

    // 0x1404fc327: mov r11, qword ptr [rbp - 0x78]
    r11 = v6680;

    // 0x1404fc32e: mov rdx, rax
    rdx = v9860;

    // 0x1404fc331: mov r10, qword ptr [rbp - 0xb8]
    r10 = v6276;

    // 0x1404fc338: mov r15d, r10d
    r15 = t248;

    // 0x1404fc35c: mov rax, rcx
    rax = v9956;

    // 0x1404fc362: add rdx, rdi
    rdx = v9963;

    // 0x1404fc365: add rax, r8
    rax = v9807;

    // 0x1404fc368: adc rdx, rsi
    rdx = v9819;

    // 0x1404fc379: mov r12, r13
    r12 = v9803;

    // 0x1404fc37c: mov r9, qword ptr [rbp - 0x98]
    r9 = v3523;

    // 0x1404fc383: sub r9, r14
    r9 = t303;

    // 0x1404fc390: mov rdx, qword ptr [rbp - 0x60]
    rdx = v7282;

    // 0x1404fc3aa: add r14, rdx
    r14 = v9645;

    // 0x1404fc3ad: sub r9, rdx
    r9 = v10024;

    // 0x1404fc3b0: mov r10, qword ptr [rbp - 0x80]
    r10 = v6347;

    // 0x1404fc3b4: sub r10, r14
    r10 = t304;

    // 0x1404fc3b7: mov rdx, r10
    rdx = v10068;

    // 0x1404fc3ba: mov rbx, qword ptr [rbp - 0x30]
    rbx = v7306;

    // 0x1404fc3c2: add r14, rdx
    r14 = v10050;

    // 0x1404fc3c5: sub r9, rdx
    r9 = v10058;

    // 0x1404fc3c8: sub r10, rdx
    r10 = v10068;

    // 0x1404fc3d5: lea rdi, [rcx + rdx]
    rdi = v10108;

    // 0x1404fc3dd: sub rcx, rdi
    rcx = v10042;

    // 0x1404fc3ea: lea rsi, [rcx + rdx]
    rsi = v10124;

    // 0x1404fc3ee: mov r15, qword ptr [rbp - 0x88]
    r15 = v8814;

    // 0x1404fc3fd: mov rdx, r14
    rdx = v10084;

    // 0x1404fc400: add rdx, r15
    rdx = v10138;

    // 0x1404fc403: sub r10, r15
    r10 = v10100;

    // 0x1404fc406: sub r9, r15
    r9 = v10092;

    // 0x1404fc409: mov r14, qword ptr [rbp - 0x58]
    r14 = v8392;

    // 0x1404fc411: add rdx, r10
    rdx = v10140;

    // 0x1404fc414: mov r8, r9
    r8 = v10156;

    // 0x1404fc417: sub r8, r10
    r8 = v10178;

    // 0x1404fc41a: mov r13, qword ptr [rbp - 0x48]
    r13 = v8888;

    // 0x1404fc422: add r8, rdx
    r8 = v10170;

    // 0x1404fc437: mov r11, qword ptr [rbp - 0x140]
    r11 = v6934;

    // 0x1404fc441: mov r9, r8
    r9 = v10217;

    // 0x1404fc448: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v3422;

    // 0x1404fc452: add r11, r9
    r11 = v10233;

    // 0x1404fc45f: mov rbx, r10
    rbx = v10249;

    // 0x1404fc46a: sub r8, r9
    r8 = v10217;

    // 0x1404fc46d: add r11, rbx
    r11 = v10241;

    // 0x1404fc470: sub r8, rbx
    r8 = v10265;

    // 0x1404fc480: mov rbx, qword ptr [rbp - 0x20]
    rbx = v8089;

    // 0x1404fc488: add r11, r9
    r11 = v10273;

    // 0x1404fc48b: sub r8, r9
    r8 = v10281;

    // 0x1404fc491: mov r9, qword ptr [rbp - 0x28]
    r9 = v8783;

    // 0x1404fc499: sub r8, r9
    r8 = v10313;

    // 0x1404fc49c: sub r10, r9
    r10 = v10321;

    // 0x1404fc49f: add r9, r11
    r9 = v10305;

    // 0x1404fc4a6: sub r10, r8
    r10 = v10343;

    // 0x1404fc4a9: add r9, r8
    r9 = v10351;

    // 0x1404fc4bd: add r8, r10
    r8 = v10381;

    // 0x1404fc4c8: mov r11, qword ptr [rbp - 0x128]
    r11 = v7616;

    // 0x1404fc4cf: mov r9, qword ptr [rbp - 0x118]
    r9 = v8035;

    // 0x1404fc4ea: lea r9, [r11 + r8]
    r9 = v10412;

    // 0x1404fc4ee: mov rbx, qword ptr [rbp - 0x110]
    rbx = v8158;

    // 0x1404fc505: mov rbx, r10
    rbx = v10452;

    // 0x1404fc50d: add r9, rbx
    r9 = v10438;

    // 0x1404fc525: add r8, rbx
    r8 = v10462;

    // 0x1404fc528: add r8, r15
    r8 = v10484;

    // 0x1404fc52b: add r11, r8
    r11 = v10488;

    // 0x1404fc536: sub r10, rbx
    r10 = v10452;

    // 0x1404fc539: sub r10, r15
    r10 = v10532;

    // 0x1404fc53c: sub r10, r8
    r10 = v10540;

    // 0x1404fc547: add r11, r8
    r11 = v10512;

    // 0x1404fc557: add r8, r10
    r8 = v10570;

    // 0x1404fc562: sub rcx, rsi
    rcx = v10116;

    // 0x1404fc56f: add rdx, rcx
    rdx = v10605;

    // 0x1404fc576: sub rcx, rdx
    rcx = v10597;

    // 0x1404fc583: add rcx, r8
    rcx = v10627;

    // 0x1404fc58a: add rax, qword ptr [rbp - 0xe0]
    rax = v2792;

    // 0x1404fc591: add rax, rdi
    rax = v10641;

    // 0x1404fc594: add rax, rsi
    rax = v10649;

    // 0x1404fc597: add rax, rdx
    rax = v10657;

    // 0x1404fc59a: add rax, rcx
    rax = v10665;

    // 0x1404fc5b5: pop rbp
    rbp = v2057;

    // 0x14043c28a: mov rsp, r12
    rsp = v10020;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8910;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v9082;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v9183;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v9587;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v9267;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v2051;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v9502;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v9784;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v10194;

    // 0x14038d2f8: pop rax
    rax = v10757;

    // 0x14038d313: pop rax
    rax = v11025;

    // 0x14038d3d5: pop rbx
    rbx = v10775;

    // 0x14038d3d6: pop rax
    rax = v11072;

    // 0x14021fee5: mov rax, qword ptr [r12 + 0xb8]
    rax = v11134;

    // 0x14038efbe: mov rbx, qword ptr [r12 + 0x198]
    rbx = v11450;

    // 0x14038efcd: mov rsp, r12
    rsp = v11417;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    zmm0 = t305;
    zmm0 = t306;
    zmm0 = t307;
    zmm0 = t308;
    zmm0 = t309;
    zmm0 = t310;

    // 0x14038f004: mov r12, rsp
    r12 = v11490;

    // 0x140ed4efe: mov r8, qword ptr [r12 + 0x118]
    r8 = v10767;

    // 0x140ed4f06: mov r9, qword ptr [r12 + 0x148]
    r9 = v11147;

    // 0x140ed4f0e: mov r10, qword ptr [r12 + 0x150]
    r10 = v10777;

    // 0x14042d442: mov rbp, qword ptr [r12 + 0x190]
    rbp = v12618;

    // 0x140080a06: mov rbp, rsp
    rbp = v12657;

    // 0x140080a0a: mov r8, qword ptr [r12 + 0xa0]
    r8 = v12588;

    // 0x140080a1a: mov rcx, qword ptr [r12 + 0x168]
    rcx = v10781;

    // 0x140080a22: mov rdx, qword ptr [r12 + 0x190]
    rdx = v12642;

    // 0x140080a3f: xor rsi, rcx
    rsi = t311;

    // 0x140080a59: cmove r11, r8
    r11 = v12691;

    // 0x140080a5d: cmovne r10, qword ptr [r12]
    r10 = v12720;

    // 0x140080a6f: cmove rbx, r8
    rbx = v12740;

    // 0x140080a73: cmovne rdx, qword ptr [r12 + 0xe8]
    rdx = v12689;

    // 0x140080a7c: mov r14, qword ptr [r12 + 0x148]
    r14 = v11147;

    // 0x140080a84: cmove r14, rcx
    r14 = v12687;

    // 0x140080a91: cmovne r9, r8
    r9 = v12763;

    // 0x140080ac2: cmovne rsi, rcx
    rsi = v12703;

    // 0x140080ace: cmovne rax, rdi
    rax = v12712;

    // 0x140080ad6: pop rbp
    rbp = v12640;

    // 0x1403fe230: mov rsp, r12
    rsp = v12461;

    // 0x14038d3d8: mov rcx, qword ptr [rsp + 8]
    rcx = v12738;

    // 0x14038d3e8: mov r8, qword ptr [rsp + 0x30]
    r8 = v12765;

    // 0x14038d40d: mov rsi, qword ptr [rsp + 0x88]
    rsi = v12744;

    // 0x14038d437: mov r9, qword ptr [rsp + 0xe8]
    r9 = v10755;

    // 0x14038d43f: mov rax, qword ptr [rsp + 0xf0]
    rax = v12746;

    // 0x14038d447: mov r13, qword ptr [rsp + 0xf8]
    r13 = v10759;

    // 0x14038d44f: mov r15, qword ptr [rsp + 0x100]
    r15 = v10761;

    // 0x14038d468: mov rbp, qword ptr [rsp + 0x120]
    rbp = v12551;

    // 0x14038d489: mov rbx, qword ptr [rsp + 0x150]
    rbx = v12750;

    // 0x14038d4a1: mov rdx, qword ptr [rsp + 0x170]
    rdx = v12833;

    // 0x14038d2f8: pop rax
    rax = v12906;

    // 0x14038d313: pop rax
    rax = v13174;

    // 0x14038d3d5: pop rbx
    rbx = v12924;

    // 0x14038d3d6: pop rax
    rax = v13221;

    // 0x14189ddb2: mov rax, qword ptr [r12 + 0xb8]
    rax = v13283;

    // 0x14038efbe: mov rbx, qword ptr [r12 + 0x198]
    rbx = v13599;

    // 0x14038efcd: mov rsp, r12
    rsp = v13566;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    zmm0 = t312;
    zmm0 = t313;
    zmm0 = t314;
    zmm0 = t315;

    // 0x14038f004: mov r12, rsp
    r12 = v13639;

    // 0x141d0f87a: mov r11, qword ptr [r12 + 0xf0]
    r11 = v12908;

    // 0x141d0f882: mov rbx, qword ptr [r12 + 0xf8]
    rbx = v12910;

    // 0x141d0f892: mov r15, qword ptr [r12 + 0x148]
    r15 = v13296;

    // 0x141d0f8a2: mov rdx, qword ptr [r12 + 0x168]
    rdx = v12930;

    // 0x141d0f8fe: xor rsi, rdx
    rsi = t316;

    // 0x141d0f943: xor rsi, rdx
    rsi = t317;

    // 0x141d0f964: xor rcx, rdx
    rcx = t318;

    // 0x14130e962: mov rax, qword ptr [r12 + 0xa0]
    rax = v14834;

    // 0x14130e97a: mov rsi, qword ptr [r12 + 0x148]
    rsi = v14910;

    // 0x14045d391: mov rsp, r12
    rsp = v14608;

    // 0x14038d3d8: mov rcx, qword ptr [rsp + 8]
    rcx = v14944;

    // 0x14038d3dd: movups xmm2, xmmword ptr [rsp + 0x10]
    zmm2 = 0x0;

    // 0x14038d3e2: movups xmm12, xmmword ptr [rsp + 0x20]
    zmm12 = 0x0;

    // 0x14038d3ed: movups xmm9, xmmword ptr [rsp + 0x38]
    zmm9 = 0x0;

    // 0x14038d3f3: mov r12, qword ptr [rsp + 0x48]
    r12 = v14790;

    // 0x14038d3f8: mov r14, qword ptr [rsp + 0x50]
    r14 = v14805;

    // 0x14038d3fd: movups xmm3, xmmword ptr [rsp + 0x58]
    zmm3 = 0x0;

    // 0x14038d402: movups xmm8, xmmword ptr [rsp + 0x68]
    zmm8 = 0x0;

    // 0x14038d408: movups xmm5, xmmword ptr [rsp + 0x78]
    zmm5 = 0x0;

    // 0x14038d415: movups xmm15, xmmword ptr [rsp + 0x98]
    zmm15 = 0x0;

    // 0x14038d41e: movups xmm7, xmmword ptr [rsp + 0xb0]
    zmm7 = 0x0;

    // 0x14038d426: movups xmm14, xmmword ptr [rsp + 0xc8]
    zmm14 = 0x0;

    // 0x14038d42f: movups xmm6, xmmword ptr [rsp + 0xd8]
    zmm6 = 0x0;

    // 0x14038d437: mov r9, qword ptr [rsp + 0xe8]
    r9 = v12904;

    // 0x14038d447: mov r13, qword ptr [rsp + 0xf8]
    r13 = 0x2000000;

    // 0x14038d44f: mov r15, qword ptr [rsp + 0x100]
    r15 = v14871;

    // 0x14038d457: mov r11, qword ptr [rsp + 0x108]
    r11 = 0x0;

    // 0x14038d45f: movups xmm11, xmmword ptr [rsp + 0x110]
    zmm11 = 0x0;

    // 0x14038d468: mov rbp, qword ptr [rsp + 0x120]
    rbp = v14889;

    // 0x14038d470: mov r10, qword ptr [rsp + 0x128]
    r10 = 0x0;

    // 0x14038d478: movups xmm4, xmmword ptr [rsp + 0x130]
    zmm4 = 0x0;

    // 0x14038d480: movups xmm10, xmmword ptr [rsp + 0x140]
    zmm10 = 0x0;

    // 0x14038d489: mov rbx, qword ptr [rsp + 0x150]
    rbx = v14910;

    // 0x14038d499: movups xmm0, xmmword ptr [rsp + 0x160]
    zmm0 = 0x454741500000000000000001;

    // 0x14038d4a1: mov rdx, qword ptr [rsp + 0x170]
    rdx = v14942;

    // 0x14038d4a9: movups xmm1, xmmword ptr [rsp + 0x178]
    zmm1 = 0x0;

    // 0x14038d4b1: movups xmm13, xmmword ptr [rsp + 0x188]
    zmm13 = 0x0;

    // 0x1401b0885: mov rsi, rdx
    rsi = v15060;

    // 0x1401b0888: mov rdi, rcx
    rdi = v15004;

    // 0x1401b0895: mov rdx, rcx
    rdx = v15004;

    // 0x1401b0898: imul rdx, rax
    rdx = t319;

    // 0x1401b089c: mov rbx, rdx
    rbx = v15134;

    // 0x1401b089f: shr rbx, 0x20
    rbx = t320;

    // 0x1401b08a3: mov rcx, rdx
    rcx = v15134;

    // 0x1401b08a6: shr rcx, 0x3c
    rcx = t321;

    // 0x1401b08aa: shr rbx, cl
    rbx = t322;

    // 0x1401b08ad: xor rbx, rdx
    rbx = t323;

    // 0x1401b08b0: imul rbx, rax
    rbx = t324;

    // 0x1401b08b4: xor rbx, rdi
    rbx = t325;

    // 0x1401b08c1: imul rax, rbx
    rax = t326;

    // 0x1401b08cf: xor rcx, rdi
    rcx = t327;

    // 0x1401b08d2: xor rcx, rax
    rcx = t328;

    // 0x1401b08df: imul rax, rbx
    rax = t329;

    // 0x1401b08ed: xor r8, rax
    r8 = t330;

    // 0x1401b08fa: imul rax, rbx
    rax = t331;

    // 0x1401b0905: sub r9, rax
    r9 = t332;

    // 0x1401b0908: xor edx, edx
    rdx = 0x0;

    // 0x1401b090a: call r9
    rsp = 0x7fff001fedf8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t333;
    *(uint8_t*)0x7fff001fee4e = t334;
    *(uint8_t*)0x7fff001fee4d = t335;
    *(uint8_t*)0x7fff001fee4c = t336;
    *(uint8_t*)0x7fff001fee4b = t337;
    *(uint8_t*)0x7fff001fee4a = t338;
    *(uint8_t*)0x7fff001fee49 = t339;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t340;
    *(uint8_t*)0x7fff001fee76 = t341;
    *(uint8_t*)0x7fff001fee75 = t342;
    *(uint8_t*)0x7fff001fee74 = t343;
    *(uint8_t*)0x7fff001fee73 = t344;
    *(uint8_t*)0x7fff001fee72 = t345;
    *(uint8_t*)0x7fff001fee71 = t346;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
    *(uint128_t*)0x7fff001fee78 = 0x0;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t347;
    *(uint8_t*)0x7fff001fee96 = t348;
    *(uint8_t*)0x7fff001fee95 = t349;
    *(uint8_t*)0x7fff001fee94 = t350;
    *(uint8_t*)0x7fff001fee93 = t351;
    *(uint8_t*)0x7fff001fee92 = t352;
    *(uint8_t*)0x7fff001fee91 = t353;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t354;
    *(uint8_t*)0x7fff001feece = t355;
    *(uint8_t*)0x7fff001feecd = t356;
    *(uint8_t*)0x7fff001feecc = t357;
    *(uint8_t*)0x7fff001feecb = t358;
    *(uint8_t*)0x7fff001feeca = t359;
    *(uint8_t*)0x7fff001feec9 = t360;
    *(uint64_t*)0x7fff001feec8 = v2058;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint64_t*)0x7fff001feed0 = v2267;

    // 0x14038d0af: movups xmmword ptr [rsp + 0xa0], xmm15
    *(uint128_t*)0x7fff001feed8 = 0x0;

    // 0x14038d0b8: push rax
    *(uint64_t*)0x7fff001fee30 = v2281;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint64_t*)0x7fff001feee8 = v2315;

    // 0x14038d0ca: movups xmmword ptr [rsp + 0xb8], xmm7
    *(uint128_t*)0x7fff001feef0 = 0x0;

    // 0x14038d171: push rax
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t361;
    *(uint8_t*)0x7fff001fee26 = t362;
    *(uint8_t*)0x7fff001fee25 = t363;
    *(uint8_t*)0x7fff001fee24 = t364;
    *(uint8_t*)0x7fff001fee23 = t365;
    *(uint8_t*)0x7fff001fee22 = t366;
    *(uint8_t*)0x7fff001fee21 = t367;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0e0: movups xmmword ptr [rsp + 0xe0], xmm6
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t368;
    *(uint8_t*)0x7fff001fef2e = t369;
    *(uint8_t*)0x7fff001fef2d = t370;
    *(uint8_t*)0x7fff001fef2c = t371;
    *(uint8_t*)0x7fff001fef2b = t372;
    *(uint8_t*)0x7fff001fef2a = t373;
    *(uint8_t*)0x7fff001fef29 = t374;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t375;
    *(uint8_t*)0x7fff001fef3e = t376;
    *(uint8_t*)0x7fff001fef3d = t377;
    *(uint8_t*)0x7fff001fef3c = t378;
    *(uint8_t*)0x7fff001fef3b = t379;
    *(uint8_t*)0x7fff001fef3a = t380;
    *(uint8_t*)0x7fff001fef39 = t381;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t382;
    *(uint8_t*)0x7fff001fef46 = t383;
    *(uint8_t*)0x7fff001fef45 = t384;
    *(uint8_t*)0x7fff001fef44 = t385;
    *(uint8_t*)0x7fff001fef43 = t386;
    *(uint8_t*)0x7fff001fef42 = t387;
    *(uint8_t*)0x7fff001fef41 = t388;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d108: mov qword ptr [rsp + 0x110], r11
    *(uint64_t*)0x7fff001fef48 = 0x0;

    // 0x14038d110: movups xmmword ptr [rsp + 0x118], xmm11
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t389;
    *(uint8_t*)0x7fff001fef66 = t390;
    *(uint8_t*)0x7fff001fef65 = t391;
    *(uint8_t*)0x7fff001fef64 = t392;
    *(uint8_t*)0x7fff001fef63 = t393;
    *(uint8_t*)0x7fff001fef62 = t394;
    *(uint8_t*)0x7fff001fef61 = t395;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d121: mov qword ptr [rsp + 0x130], r10
    *(uint64_t*)0x7fff001fef68 = 0x0;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t396;
    *(uint8_t*)0x7fff001fef96 = t397;
    *(uint8_t*)0x7fff001fef95 = t398;
    *(uint8_t*)0x7fff001fef94 = t399;
    *(uint8_t*)0x7fff001fef93 = t400;
    *(uint8_t*)0x7fff001fef92 = t401;
    *(uint8_t*)0x7fff001fef91 = t402;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t403;
    *(uint8_t*)0x7fff001fef9e = t404;
    *(uint8_t*)0x7fff001fef9d = t405;
    *(uint8_t*)0x7fff001fef9c = t406;
    *(uint8_t*)0x7fff001fef9b = t407;
    *(uint8_t*)0x7fff001fef9a = t408;
    *(uint8_t*)0x7fff001fef99 = t409;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t410;
    *(uint8_t*)0x7fff001fefb6 = t411;
    *(uint8_t*)0x7fff001fefb5 = t412;
    *(uint8_t*)0x7fff001fefb4 = t413;
    *(uint8_t*)0x7fff001fefb3 = t414;
    *(uint8_t*)0x7fff001fefb2 = t415;
    *(uint8_t*)0x7fff001fefb1 = t416;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x14045e12a: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1400c1a9f: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1400c1ab0: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1404fadb7: push rbp
    *(uint8_t*)0x7fff001fee37 = t389;
    *(uint8_t*)0x7fff001fee36 = t390;
    *(uint8_t*)0x7fff001fee35 = t391;
    *(uint8_t*)0x7fff001fee34 = t392;
    *(uint8_t*)0x7fff001fee33 = t393;
    *(uint8_t*)0x7fff001fee32 = t394;
    *(uint8_t*)0x7fff001fee31 = t395;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1404fadda: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v2796;

    // 0x1404fadf5: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xc02fe2c34b496b7b;

    // 0x1404fae08: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xc02fe2c34b496b7c;

    // 0x1404fae11: mov qword ptr [rbp - 0x90], rdx
    *(uint64_t*)0x7fff001feda0 = v2849;

    // 0x1404fae1f: mov qword ptr [rbp - 0xe0], rcx
    *(uint64_t*)0x7fff001fed50 = v2792;

    // 0x1404fae29: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v2877;

    // 0x1404fae47: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fee18 = v2926;

    // 0x1404fae50: mov qword ptr [rbp - 0x38], rbx
    *(uint64_t*)0x7fff001fedf8 = v2794;

    // 0x1404fae76: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v2994;

    // 0x1404faea6: lea esi, [r8 + r15]
    *(bytes<0>*)<sym> = t417;

    // 0x1404faeb2: and esi, edi
    *(bytes<0>*)<sym> = t418;

    // 0x1404faeb4: mov qword ptr [rbp - 0xd8], r12
    *(uint64_t*)0x7fff001fed58 = v2673;

    // 0x1404faed1: cmp r15d, esi
    *(bytes<0>*)<sym> = t419;

    // 0x1404faed8: add r12d, r13d
    *(bytes<0>*)<sym> = t420;

    // 0x1404faee8: and r15d, edi
    *(bytes<0>*)<sym> = t421;

    // 0x1404faef2: cmp eax, r15d
    *(bytes<0>*)<sym> = t422;

    // 0x1404faf02: sub r12d, eax
    *(bytes<0>*)<sym> = t423;

    // 0x1404faf05: and r12d, edi
    *(bytes<0>*)<sym> = t424;

    // 0x1404faf0b: cmp r12d, 0x902ab5
    *(bytes<0>*)<sym> = t425;

    // 0x1404faf16: and r15d, r13d
    *(bytes<0>*)<sym> = t426;

    // 0x1404faf19: or r15d, r10d
    *(bytes<0>*)<sym> = t427;

    // 0x1404faf51: cmp qword ptr [rbp - 0x20], r9
    *(bytes<0>*)<sym> = v2994;

    // 0x1404faf58: cmp rcx, r9
    *(bytes<0>*)<sym> = v3047;

    // 0x1404faf5d: add eax, r8d
    *(bytes<0>*)<sym> = t428;

    // 0x1404faf65: add eax, r15d
    *(bytes<0>*)<sym> = t429;

    // 0x1404faf86: mov qword ptr [rbp - 0xe8], rcx
    *(uint64_t*)0x7fff001fed48 = v3422;

    // 0x1404faf98: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t430;
    *(uint8_t*)0x7fff001fee0e = t431;
    *(uint8_t*)0x7fff001fee0d = t432;
    *(uint8_t*)0x7fff001fee0c = t433;
    *(uint8_t*)0x7fff001fee0b = t434;
    *(uint8_t*)0x7fff001fee0a = t435;
    *(uint8_t*)0x7fff001fee09 = t436;
    *(uint64_t*)0x7fff001fee08 = v3437;

    // 0x1404fafa0: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t437;
    *(uint8_t*)0x7fff001fed6e = t438;
    *(uint8_t*)0x7fff001fed6d = t439;
    *(uint8_t*)0x7fff001fed6c = t440;
    *(uint8_t*)0x7fff001fed6b = t441;
    *(uint8_t*)0x7fff001fed6a = t442;
    *(uint8_t*)0x7fff001fed69 = t443;
    *(uint64_t*)0x7fff001fed68 = v3450;

    // 0x1404fafab: mov qword ptr [rbp - 0x180], r9
    *(uint64_t*)0x7fff001fecb0 = v3463;

    // 0x1404fafcb: mov qword ptr [rbp - 0x188], rcx
    *(uint8_t*)0x7fff001fecaf = t444;
    *(uint8_t*)0x7fff001fecae = t445;
    *(uint8_t*)0x7fff001fecad = t446;
    *(uint8_t*)0x7fff001fecac = t447;
    *(uint8_t*)0x7fff001fecab = t448;
    *(uint8_t*)0x7fff001fecaa = t449;
    *(uint8_t*)0x7fff001feca9 = t450;
    *(uint64_t*)0x7fff001feca8 = v3482;

    // 0x1404fafe0: mov qword ptr [rbp - 0x198], rcx
    *(uint64_t*)0x7fff001fec98 = v3497;

    // 0x1404fafee: mov qword ptr [rbp - 0x190], rcx
    *(uint64_t*)0x7fff001feca0 = v3510;

    // 0x1404faffc: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t451;
    *(uint8_t*)0x7fff001fed9e = t452;
    *(uint8_t*)0x7fff001fed9d = t453;
    *(uint8_t*)0x7fff001fed9c = t454;
    *(uint8_t*)0x7fff001fed9b = t455;
    *(uint8_t*)0x7fff001fed9a = t456;
    *(uint8_t*)0x7fff001fed99 = t457;
    *(uint64_t*)0x7fff001fed98 = v3523;

    // 0x1404fb011: mov qword ptr [rax + rcx], rsi
    *(uint8_t*)0x140333ff7 = t458;
    *(uint8_t*)0x140333ff6 = t459;
    *(uint8_t*)0x140333ff5 = t460;
    *(uint8_t*)0x140333ff4 = t461;
    *(uint8_t*)0x140333ff3 = t462;
    *(uint8_t*)0x140333ff2 = t463;
    *(uint8_t*)0x140333ff1 = t464;
    *(uint64_t*)0x140333ff0 = v3413;

    // 0x1404fb03c: mov qword ptr [rbp - 0x170], rsi
    *(uint64_t*)0x7fff001fecc0 = v3555;

    // 0x1404fb06b: mov qword ptr [rbp - 0x178], rsi
    *(uint64_t*)0x7fff001fecb8 = v3623;

    // 0x1404fb072: movups xmmword ptr [rax + rsi], xmm0
    *(uint8_t*)0x7fff001ff05f = 0x0;
    *(uint8_t*)0x7fff001ff05e = 0x0;
    *(uint8_t*)0x7fff001ff05d = 0x0;
    *(uint8_t*)0x7fff001ff05c = 0x0;
    *(uint8_t*)0x7fff001ff05b = 0x0;
    *(uint8_t*)0x7fff001ff05a = 0x0;
    *(uint8_t*)0x7fff001ff059 = 0x0;
    *(uint8_t*)0x7fff001ff058 = 0x0;
    *(uint8_t*)0x7fff001ff057 = 0x0;
    *(uint8_t*)0x7fff001ff056 = 0x0;
    *(uint8_t*)0x7fff001ff055 = 0x0;
    *(uint8_t*)0x7fff001ff054 = 0x0;
    *(uint8_t*)0x7fff001ff053 = 0x0;
    *(uint8_t*)0x7fff001ff052 = 0x0;
    *(uint8_t*)0x7fff001ff051 = 0x0;
    *(uint128_t*)0x7fff001ff050 = 0x0;

    // 0x1404fb0aa: mov dword ptr [rsi + rax], r9d
    *(uint8_t*)0x7fff001ff063 = 0x0;
    *(uint8_t*)0x7fff001ff062 = 0x0;
    *(uint8_t*)0x7fff001ff061 = 0x4;
    *(uint8_t*)0x7fff001ff060 = 0x0;
    *(uint32_t*)0x7fff001ff060 = 0x400;

    // 0x1404fb131: movups xmmword ptr [rdi + rax], xmm0
    *(uint8_t*)0xffffffffffffffff = 0x0;
    *(uint8_t*)0xfffffffffffffffe = 0x0;
    *(uint8_t*)0xfffffffffffffffd = 0x0;
    *(uint8_t*)0xfffffffffffffffc = 0x0;
    *(uint8_t*)0xfffffffffffffffb = 0x0;
    *(uint8_t*)0xfffffffffffffffa = 0x0;
    *(uint8_t*)0xfffffffffffffff9 = 0xff;
    *(uint8_t*)0xfffffffffffffff8 = 0xff;
    *(uint8_t*)0xfffffffffffffff7 = 0x0;
    *(uint8_t*)0xfffffffffffffff6 = 0x0;
    *(uint8_t*)0xfffffffffffffff5 = 0x0;
    *(uint8_t*)0xfffffffffffffff4 = 0x0;
    *(uint8_t*)0xfffffffffffffff3 = 0xff;
    *(uint8_t*)0xfffffffffffffff2 = 0xff;
    *(uint8_t*)0xfffffffffffffff1 = 0xff;
    *(uint128_t*)0xfffffffffffffff0 = 0xffff00000000ffffff89;

    // 0x1404fb1a1: movups xmmword ptr [rdi + rax], xmm0
    *(uint8_t*)0xffffffffffffffef = 0x48;
    *(uint8_t*)0xffffffffffffffee = 0x0;
    *(uint8_t*)0xffffffffffffffed = 0x0;
    *(uint8_t*)0xffffffffffffffec = 0x0;
    *(uint8_t*)0xffffffffffffffeb = 0x0;
    *(uint8_t*)0xffffffffffffffea = 0xd;
    *(uint8_t*)0xffffffffffffffe9 = 0x88;
    *(uint8_t*)0xffffffffffffffe8 = 0x44;
    *(uint8_t*)0xffffffffffffffe7 = 0x80;
    *(uint8_t*)0xffffffffffffffe6 = 0x0;
    *(uint8_t*)0xffffffffffffffe5 = 0x0;
    *(uint8_t*)0xffffffffffffffe4 = 0x0;
    *(uint8_t*)0xffffffffffffffe3 = 0x0;
    *(uint8_t*)0xffffffffffffffe2 = 0x0;
    *(uint8_t*)0xffffffffffffffe1 = 0x0;
    *(uint128_t*)0xffffffffffffffe0 = 0x48000000000d88448000000000000009;

    // 0x1404fb20c: movdqu xmmword ptr [rsi + rax], xmm0
    *(uint8_t*)0xffffffffffffffdf = 0x0;
    *(uint8_t*)0xffffffffffffffde = 0x0;
    *(uint8_t*)0xffffffffffffffdd = 0x0;
    *(uint8_t*)0xffffffffffffffdc = 0x0;
    *(uint8_t*)0xffffffffffffffdb = 0x45;
    *(uint8_t*)0xffffffffffffffda = 0x47;
    *(uint8_t*)0xffffffffffffffd9 = 0x41;
    *(uint8_t*)0xffffffffffffffd8 = 0x50;
    *(uint8_t*)0xffffffffffffffd7 = 0x0;
    *(uint8_t*)0xffffffffffffffd6 = 0x0;
    *(uint8_t*)0xffffffffffffffd5 = 0x0;
    *(uint8_t*)0xffffffffffffffd4 = 0x0;
    *(uint8_t*)0xffffffffffffffd3 = 0x0;
    *(uint8_t*)0xffffffffffffffd2 = 0x0;
    *(uint8_t*)0xffffffffffffffd1 = 0x0;
    *(uint128_t*)0xffffffffffffffd0 = 0x454741500000000000000001;

    // 0x1404fb21e: mov qword ptr [rax + r12], rdx
    *(uint8_t*)0x7 = t465;
    *(uint8_t*)0x6 = t466;
    *(uint8_t*)0x5 = t467;
    *(uint8_t*)0x4 = t468;
    *(uint8_t*)0x3 = t469;
    *(uint8_t*)0x2 = t470;
    *(uint8_t*)0x1 = t471;
    *(uint64_t*)0x0 = v3495;

    // 0x1404fb222: mov qword ptr [rbp - 0x168], r12
    *(uint8_t*)0x7fff001feccf = t472;
    *(uint8_t*)0x7fff001fecce = t473;
    *(uint8_t*)0x7fff001feccd = t474;
    *(uint8_t*)0x7fff001feccc = t475;
    *(uint8_t*)0x7fff001feccb = t476;
    *(uint8_t*)0x7fff001fecca = t477;
    *(uint8_t*)0x7fff001fecc9 = t478;
    *(uint64_t*)0x7fff001fecc8 = v3476;

    // 0x1404fb25b: mov qword ptr [rsi + rdx], r15
    *(uint8_t*)0xf = t479;
    *(uint8_t*)0xe = t480;
    *(uint8_t*)0xd = t481;
    *(uint8_t*)0xc = t482;
    *(uint8_t*)0xb = t483;
    *(uint8_t*)0xa = t484;
    *(uint8_t*)0x9 = t485;
    *(uint64_t*)0x8 = v3478;

    // 0x1404fb283: mov qword ptr [rbp - 0x88], r13
    *(uint64_t*)0x7fff001feda8 = v3480;

    // 0x1404fb28d: mov qword ptr [rax + rdi], rdx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x22;
    *(uint8_t*)0x7fff001ff009 = 0x94;
    *(uint64_t*)0x7fff001ff008 = v4221;

    // 0x1404fb294: mov qword ptr [rbp - 0x160], r13
    *(uint64_t*)0x7fff001fecd0 = v4263;

    // 0x1404fb2ab: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v4288;

    // 0x1404fb2be: mov edx, ecx
    *(bytes<0>*)<sym> = t486;

    // 0x1404fb2c5: and edx, eax
    *(bytes<0>*)<sym> = t487;

    // 0x1404fb2c7: mov dword ptr [rbp - 0xac], edx
    *(uint8_t*)0x7fff001fed87 = t488;
    *(uint8_t*)0x7fff001fed86 = t489;
    *(uint8_t*)0x7fff001fed85 = t490;
    *(uint8_t*)0x7fff001fed84 = t491;
    *(uint32_t*)0x7fff001fed84 = v4318;

    // 0x1404fb2cd: lea r10d, [rcx - 8]
    *(bytes<0>*)<sym> = t492;

    // 0x1404fb2d1: and r10d, eax
    *(bytes<0>*)<sym> = t493;

    // 0x1404fb2da: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t494;
    *(uint8_t*)0x7fff001fedee = t495;
    *(uint8_t*)0x7fff001feded = t496;
    *(uint8_t*)0x7fff001fedec = t497;
    *(uint8_t*)0x7fff001fedeb = t498;
    *(uint8_t*)0x7fff001fedea = t499;
    *(uint8_t*)0x7fff001fede9 = t500;
    *(uint64_t*)0x7fff001fede8 = v4309;

    // 0x1404fb2e2: mov ecx, edx
    *(bytes<0>*)<sym> = t501;

    // 0x1404fb2e4: and ecx, eax
    *(bytes<0>*)<sym> = t502;

    // 0x1404fb2e6: mov dword ptr [rbp - 0xb0], ecx
    *(uint8_t*)0x7fff001fed83 = t503;
    *(uint8_t*)0x7fff001fed82 = t504;
    *(uint8_t*)0x7fff001fed81 = t505;
    *(uint32_t*)0x7fff001fed80 = v4369;

    // 0x1404fb2f3: cmp r10d, 0xfffff8
    *(bytes<0>*)<sym> = t506;

    // 0x1404fb2fd: lea ecx, [rax + rdx - 1]
    *(bytes<0>*)<sym> = t507;

    // 0x1404fb304: mov qword ptr [rbp - 0x158], rdx
    *(uint8_t*)0x7fff001fecdf = t508;
    *(uint8_t*)0x7fff001fecde = t509;
    *(uint8_t*)0x7fff001fecdd = t510;
    *(uint8_t*)0x7fff001fecdc = t511;
    *(uint8_t*)0x7fff001fecdb = t512;
    *(uint8_t*)0x7fff001fecda = t513;
    *(uint8_t*)0x7fff001fecd9 = t514;
    *(uint64_t*)0x7fff001fecd8 = v4359;

    // 0x1404fb31f: mov qword ptr [rbp - 0x150], rdx
    *(uint8_t*)0x7fff001fece7 = t515;
    *(uint8_t*)0x7fff001fece6 = t516;
    *(uint8_t*)0x7fff001fece5 = t517;
    *(uint8_t*)0x7fff001fece4 = t518;
    *(uint8_t*)0x7fff001fece3 = t519;
    *(uint8_t*)0x7fff001fece2 = t520;
    *(uint8_t*)0x7fff001fece1 = t521;
    *(uint64_t*)0x7fff001fece0 = v4437;

    // 0x1404fb326: not ecx
    *(bytes<0>*)<sym> = t522;

    // 0x1404fb32a: test ecx, 0xffffff
    *(bytes<0>*)<sym> = t523;

    // 0x1404fb339: lea ecx, [rax + r9]
    *(bytes<0>*)<sym> = t524;

    // 0x1404fb33d: sub ecx, ebx
    *(bytes<0>*)<sym> = t525;

    // 0x1404fb33f: and ecx, edi
    *(bytes<0>*)<sym> = t526;

    // 0x1404fb348: cmp ecx, edi
    *(bytes<0>*)<sym> = t527;

    // 0x1404fb34e: and esi, eax
    *(bytes<0>*)<sym> = t528;

    // 0x1404fb350: or esi, edx
    *(bytes<0>*)<sym> = t529;

    // 0x1404fb352: lea eax, [r8 + rsi]
    *(bytes<0>*)<sym> = t530;

    // 0x1404fb356: dec eax
    *(bytes<0>*)<sym> = t531;

    // 0x1404fb36f: mov qword ptr [rbp - 0x30], r10
    *(uint8_t*)0x7fff001fee07 = t532;
    *(uint8_t*)0x7fff001fee06 = t533;
    *(uint8_t*)0x7fff001fee05 = t534;
    *(uint8_t*)0x7fff001fee04 = t535;
    *(uint8_t*)0x7fff001fee03 = t536;
    *(uint8_t*)0x7fff001fee02 = t537;
    *(uint8_t*)0x7fff001fee01 = t538;
    *(uint64_t*)0x7fff001fee00 = v4573;

    // 0x1404fb381: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t539;
    *(uint8_t*)0x7fff001fee1e = t540;
    *(uint8_t*)0x7fff001fee1d = t541;
    *(uint8_t*)0x7fff001fee1c = t542;
    *(uint8_t*)0x7fff001fee1b = t543;
    *(uint8_t*)0x7fff001fee1a = t544;
    *(uint8_t*)0x7fff001fee19 = t545;
    *(uint64_t*)0x7fff001fee18 = v4596;

    // 0x1404fb38c: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t546;
    *(uint8_t*)0x7fff001fee26 = t547;
    *(uint8_t*)0x7fff001fee25 = t548;
    *(uint8_t*)0x7fff001fee24 = t549;
    *(uint8_t*)0x7fff001fee23 = t550;
    *(uint8_t*)0x7fff001fee22 = t551;
    *(uint8_t*)0x7fff001fee21 = t552;
    *(uint64_t*)0x7fff001fee20 = v4616;

    // 0x1404fb390: mov ecx, r13d
    *(bytes<0>*)<sym> = t553;

    // 0x1404fb398: and ecx, eax
    *(bytes<0>*)<sym> = t554;

    // 0x1404fb39a: mov dword ptr [rbp - 0x70], ecx
    *(uint8_t*)0x7fff001fedc3 = t555;
    *(uint8_t*)0x7fff001fedc2 = t556;
    *(uint8_t*)0x7fff001fedc1 = t557;
    *(uint32_t*)0x7fff001fedc0 = v4639;

    // 0x1404fb39d: mov edi, r15d
    *(bytes<0>*)<sym> = t558;

    // 0x1404fb3a0: neg edi
    *(bytes<0>*)<sym> = t559;

    // 0x1404fb3a2: and edi, eax
    *(bytes<0>*)<sym> = t560;

    // 0x1404fb3a4: mov r9d, r13d
    *(bytes<0>*)<sym> = t553;

    // 0x1404fb3a7: sub r9d, r15d
    *(bytes<0>*)<sym> = t561;

    // 0x1404fb3ad: and r9d, eax
    *(bytes<0>*)<sym> = t562;

    // 0x1404fb3b2: cmp edi, r9d
    *(bytes<0>*)<sym> = t563;

    // 0x1404fb3b5: mov dword ptr [rbp - 0x60], edi
    *(uint8_t*)0x7fff001fedd3 = t564;
    *(uint8_t*)0x7fff001fedd2 = t565;
    *(uint8_t*)0x7fff001fedd1 = t566;
    *(uint32_t*)0x7fff001fedd0 = v4666;

    // 0x1404fb3c2: mov ecx, r15d
    *(bytes<0>*)<sym> = t567;

    // 0x1404fb3c5: and ecx, eax
    *(bytes<0>*)<sym> = t568;

    // 0x1404fb3c7: mov dword ptr [rbp - 0x68], ecx
    *(uint8_t*)0x7fff001fedcb = t569;
    *(uint8_t*)0x7fff001fedca = t570;
    *(uint8_t*)0x7fff001fedc9 = t571;
    *(uint32_t*)0x7fff001fedc8 = v4732;

    // 0x1404fb3ca: lea ecx, [rdx + r15]
    *(bytes<0>*)<sym> = t572;

    // 0x1404fb3d1: sub ecx, r11d
    *(bytes<0>*)<sym> = t573;

    // 0x1404fb3d4: and ecx, eax
    *(bytes<0>*)<sym> = t574;

    // 0x1404fb3e4: cmp ecx, r8d
    *(bytes<0>*)<sym> = t575;

    // 0x1404fb3ea: and eax, edx
    *(bytes<0>*)<sym> = t576;

    // 0x1404fb3f2: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = t577;
    *(uint8_t*)0x7fff001fed66 = t578;
    *(uint8_t*)0x7fff001fed65 = t579;
    *(uint8_t*)0x7fff001fed64 = t580;
    *(uint8_t*)0x7fff001fed63 = t581;
    *(uint8_t*)0x7fff001fed62 = t582;
    *(uint8_t*)0x7fff001fed61 = t583;
    *(uint64_t*)0x7fff001fed60 = v4686;

    // 0x1404fb400: mov qword ptr [rbp - 0x78], r11
    *(uint64_t*)0x7fff001fedb8 = v4750;

    // 0x1404fb409: cmp edi, ebx
    *(bytes<0>*)<sym> = t584;

    // 0x1404fb40f: add r12d, esi
    *(bytes<0>*)<sym> = t585;

    // 0x1404fb412: mov ecx, r15d
    *(bytes<0>*)<sym> = t567;

    // 0x1404fb415: sub ecx, r12d
    *(bytes<0>*)<sym> = t586;

    // 0x1404fb418: add ecx, edx
    *(bytes<0>*)<sym> = t587;

    // 0x1404fb41d: mov qword ptr [rbp - 0x80], r12
    *(uint8_t*)0x7fff001fedb7 = t588;
    *(uint8_t*)0x7fff001fedb6 = t589;
    *(uint8_t*)0x7fff001fedb5 = t590;
    *(uint8_t*)0x7fff001fedb4 = t591;
    *(uint8_t*)0x7fff001fedb3 = t592;
    *(uint8_t*)0x7fff001fedb2 = t593;
    *(uint8_t*)0x7fff001fedb1 = t594;
    *(uint64_t*)0x7fff001fedb0 = v4864;

    // 0x1404fb421: neg edi
    *(bytes<0>*)<sym> = t595;

    // 0x1404fb423: and edi, r14d
    *(bytes<0>*)<sym> = t596;

    // 0x1404fb426: mov dword ptr [rbp - 0x58], edi
    *(uint8_t*)0x7fff001feddb = t597;
    *(uint8_t*)0x7fff001fedda = t598;
    *(uint8_t*)0x7fff001fedd9 = t599;
    *(uint32_t*)0x7fff001fedd8 = v4915;

    // 0x1404fb42c: and r8d, r14d
    *(bytes<0>*)<sym> = t600;

    // 0x1404fb431: cmp edi, r8d
    *(bytes<0>*)<sym> = t601;

    // 0x1404fb437: or edx, eax
    *(bytes<0>*)<sym> = t602;

    // 0x1404fb43b: cmp edi, ebx
    *(bytes<0>*)<sym> = t603;

    // 0x1404fb440: lea ebx, [r11 + r12]
    *(bytes<0>*)<sym> = t604;

    // 0x1404fb444: neg ebx
    *(bytes<0>*)<sym> = t605;

    // 0x1404fb446: and ebx, r14d
    *(bytes<0>*)<sym> = t606;

    // 0x1404fb451: cmp ebx, edi
    *(bytes<0>*)<sym> = t607;

    // 0x1404fb457: and r12d, esi
    *(bytes<0>*)<sym> = t608;

    // 0x1404fb45a: or r12d, eax
    *(bytes<0>*)<sym> = t609;

    // 0x1404fb461: add eax, r12d
    *(bytes<0>*)<sym> = t610;

    // 0x1404fb468: sub esi, eax
    *(bytes<0>*)<sym> = t611;

    // 0x1404fb46a: add esi, edx
    *(bytes<0>*)<sym> = t612;

    // 0x1404fb473: and eax, ebx
    *(bytes<0>*)<sym> = t613;

    // 0x1404fb475: shr eax, 0xf
    *(bytes<0>*)<sym> = t614;

    // 0x1404fb47c: mov qword ptr [rbp - 0x50], r10
    *(uint8_t*)0x7fff001fede7 = t615;
    *(uint8_t*)0x7fff001fede6 = t616;
    *(uint8_t*)0x7fff001fede5 = t617;
    *(uint8_t*)0x7fff001fede4 = t618;
    *(uint8_t*)0x7fff001fede3 = t619;
    *(uint8_t*)0x7fff001fede2 = t620;
    *(uint8_t*)0x7fff001fede1 = t621;
    *(uint64_t*)0x7fff001fede0 = v5088;

    // 0x1404fb484: mov r14d, r10d
    *(bytes<0>*)<sym> = t622;

    // 0x1404fb48a: mov edx, r13d
    *(bytes<0>*)<sym> = t623;

    // 0x1404fb5a3: add r11d, dword ptr [rbp - 0x18]
    *(bytes<0>*)<sym> = t624;

    // 0x1404fb5bb: add r15d, edx
    *(bytes<0>*)<sym> = t625;

    // 0x1404fb5c5: add eax, ecx
    *(bytes<0>*)<sym> = t626;

    // 0x1404fb5cf: and edi, r10d
    *(bytes<0>*)<sym> = t627;

    // 0x1404fb5d2: mov qword ptr [rbp - 0x148], rdi
    *(uint8_t*)0x7fff001fecef = t628;
    *(uint8_t*)0x7fff001fecee = t629;
    *(uint8_t*)0x7fff001feced = t630;
    *(uint8_t*)0x7fff001fecec = t631;
    *(uint8_t*)0x7fff001feceb = t632;
    *(uint8_t*)0x7fff001fecea = t633;
    *(uint8_t*)0x7fff001fece9 = t634;
    *(uint64_t*)0x7fff001fece8 = v5534;

    // 0x1404fb5db: cmp dword ptr [rbp - 0x70], edi
    *(bytes<0>*)<sym> = t635;

    // 0x1404fb5e1: lea r8d, [rcx + r15]
    *(bytes<0>*)<sym> = t636;

    // 0x1404fb5eb: mov qword ptr [rbp - 0x138], r8
    *(uint8_t*)0x7fff001fecff = t637;
    *(uint8_t*)0x7fff001fecfe = t638;
    *(uint8_t*)0x7fff001fecfd = t639;
    *(uint8_t*)0x7fff001fecfc = t640;
    *(uint8_t*)0x7fff001fecfb = t641;
    *(uint8_t*)0x7fff001fecfa = t642;
    *(uint8_t*)0x7fff001fecf9 = t643;
    *(uint64_t*)0x7fff001fecf8 = v5570;

    // 0x1404fb5f2: and edi, r10d
    *(bytes<0>*)<sym> = t644;

    // 0x1404fb5fe: cmp dword ptr [rbp - 0x68], edi
    *(bytes<0>*)<sym> = t645;

    // 0x1404fb605: mov edi, ecx
    *(bytes<0>*)<sym> = t646;

    // 0x1404fb60b: sub edi, esi
    *(bytes<0>*)<sym> = t647;

    // 0x1404fb60d: add edi, edx
    *(bytes<0>*)<sym> = t648;

    // 0x1404fb60f: and edi, r14d
    *(bytes<0>*)<sym> = t649;

    // 0x1404fb617: cmp edi, edx
    *(bytes<0>*)<sym> = t650;

    // 0x1404fb621: and edx, ecx
    *(bytes<0>*)<sym> = t651;

    // 0x1404fb623: or edx, r8d
    *(bytes<0>*)<sym> = t652;

    // 0x1404fb629: sub eax, dword ptr [rbp - 0xd0]
    *(bytes<0>*)<sym> = t653;

    // 0x1404fb62f: and eax, r14d
    *(bytes<0>*)<sym> = t654;

    // 0x1404fb634: cmp dword ptr [rbp - 0x60], eax
    *(bytes<0>*)<sym> = t655;

    // 0x1404fb63d: sub edi, esi
    *(bytes<0>*)<sym> = t656;

    // 0x1404fb63f: add edi, edx
    *(bytes<0>*)<sym> = t657;

    // 0x1404fb641: and edi, r14d
    *(bytes<0>*)<sym> = t658;

    // 0x1404fb64c: cmp edi, esi
    *(bytes<0>*)<sym> = t659;

    // 0x1404fb652: sub r15d, dword ptr [rbp - 0x80]
    *(bytes<0>*)<sym> = t660;

    // 0x1404fb656: and r8d, edx
    *(bytes<0>*)<sym> = t661;

    // 0x1404fb659: add ecx, edx
    *(bytes<0>*)<sym> = t662;

    // 0x1404fb65b: add ecx, r15d
    *(bytes<0>*)<sym> = t663;

    // 0x1404fb660: and edx, r14d
    *(bytes<0>*)<sym> = t664;

    // 0x1404fb665: cmp dword ptr [rbp - 0x58], edx
    *(bytes<0>*)<sym> = t665;

    // 0x1404fb66c: or edi, r8d
    *(bytes<0>*)<sym> = t666;

    // 0x1404fb66f: add r10d, r11d
    *(bytes<0>*)<sym> = t667;

    // 0x1404fb672: mov qword ptr [rbp - 0x130], r10
    *(uint8_t*)0x7fff001fed07 = t668;
    *(uint8_t*)0x7fff001fed06 = t669;
    *(uint8_t*)0x7fff001fed05 = t670;
    *(uint8_t*)0x7fff001fed04 = t671;
    *(uint8_t*)0x7fff001fed03 = t672;
    *(uint8_t*)0x7fff001fed02 = t673;
    *(uint8_t*)0x7fff001fed01 = t674;
    *(uint64_t*)0x7fff001fed00 = v5829;

    // 0x1404fb67c: sub esi, dword ptr [rbp - 0x10]
    *(bytes<0>*)<sym> = t675;

    // 0x1404fb67f: add esi, edi
    *(bytes<0>*)<sym> = t676;

    // 0x1404fb681: sub esi, r12d
    *(bytes<0>*)<sym> = t677;

    // 0x1404fb684: and r10d, ebx
    *(bytes<0>*)<sym> = t678;

    // 0x1404fb687: and ebx, esi
    *(bytes<0>*)<sym> = t679;

    // 0x1404fb689: shr ebx, 0xf
    *(bytes<0>*)<sym> = t680;

    // 0x1404fb68c: shr r10d, 0xf
    *(bytes<0>*)<sym> = t681;

    // 0x1404fb7af: movzx ecx, r13b
    *(bytes<0>*)<sym> = t682;
    *(bytes<0>*)<sym> = t683;

    // 0x1404fb7b3: mov eax, r10d
    *(bytes<0>*)<sym> = t684;

    // 0x1404fb7bd: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t685;
    *(uint8_t*)0x7fff001fed7e = t686;
    *(uint8_t*)0x7fff001fed7d = t687;
    *(uint8_t*)0x7fff001fed7c = t688;
    *(uint8_t*)0x7fff001fed7b = t689;
    *(uint8_t*)0x7fff001fed7a = t690;
    *(uint8_t*)0x7fff001fed79 = t691;
    *(uint64_t*)0x7fff001fed78 = v6276;

    // 0x1404fb7c4: movzx eax, al
    *(bytes<0>*)<sym> = t692;
    *(bytes<0>*)<sym> = t693;

    // 0x1404fb7c7: and eax, 1
    *(bytes<0>*)<sym> = t694;

    // 0x1404fb873: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404fb87d: mov dword ptr [rbp - 0xa8], edi
    *(uint32_t*)0x7fff001fed88 = 0x1;

    // 0x1404fb893: mov qword ptr [rbp - 0x80], r8
    *(uint64_t*)0x7fff001fedb0 = v6347;

    // 0x1404fb8c5: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404fb8cf: mov dword ptr [rbp - 0xa4], esi
    *(uint32_t*)0x7fff001fed8c = 0x1;

    // 0x1404fb914: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404fb917: movzx edi, r10b
    *(bytes<0>*)<sym> = t695;
    *(bytes<0>*)<sym> = t696;

    // 0x1404fb91b: mov qword ptr [rbp - 0x78], rdi
    *(uint8_t*)0x7fff001fedbf = t697;
    *(uint8_t*)0x7fff001fedbe = t698;
    *(uint8_t*)0x7fff001fedbd = t699;
    *(uint8_t*)0x7fff001fedbc = t700;
    *(uint8_t*)0x7fff001fedbb = t701;
    *(uint8_t*)0x7fff001fedba = t702;
    *(uint8_t*)0x7fff001fedb9 = t703;
    *(uint64_t*)0x7fff001fedb8 = v6680;

    // 0x1404fb927: mov dword ptr [rbp - 0xa0], ecx
    *(uint32_t*)0x7fff001fed90 = 0x1;

    // 0x1404fb92f: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v6704;

    // 0x1404fb9e9: mov qword ptr [rbp - 0x140], r14
    *(uint64_t*)0x7fff001fecf0 = v6934;

    // 0x1404fba0a: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xadcf499340477fa3;

    // 0x1404fba53: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x76ccbdccf7432c7d;

    // 0x1404fba5d: mov qword ptr [rbp - 0x120], rsi
    *(uint64_t*)0x7fff001fed10 = v7062;

    // 0x1404fbaa5: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xd87dc054cac1b822;

    // 0x1404fbab3: mov dword ptr [rbp - 0x9c], esi
    *(uint32_t*)0x7fff001fed94 = 0x0;

    // 0x1404fbb1d: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v7282;

    // 0x1404fbb2c: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v7306;

    // 0x1404fbb50: cmp r10, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404fbb92: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404fbba8: mov qword ptr [rbp - 0xf0], r14
    *(uint64_t*)0x7fff001fed40 = v7231;

    // 0x1404fbbe1: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404fbc16: mov qword ptr [rbp - 0x10], r14
    *(uint64_t*)0x7fff001fee20 = v7585;

    // 0x1404fbc24: mov qword ptr [rbp - 0x128], r11
    *(uint64_t*)0x7fff001fed08 = v7616;

    // 0x1404fbcc2: mov qword ptr [rbp - 0x108], rax
    *(uint64_t*)0x7fff001fed28 = v7792;

    // 0x1404fbd0b: mov qword ptr [rbp - 0x100], rcx
    *(uint64_t*)0x7fff001fed30 = v7879;

    // 0x1404fbd54: mov qword ptr [rbp - 0xf8], rcx
    *(uint64_t*)0x7fff001fed38 = v7966;

    // 0x1404fbd8b: mov qword ptr [rbp - 0x118], r11
    *(uint64_t*)0x7fff001fed18 = v8035;

    // 0x1404fbdb2: mov qword ptr [rbp - 0x20], r10
    *(uint64_t*)0x7fff001fee10 = v8089;

    // 0x1404fbde9: mov qword ptr [rbp - 0x110], rdi
    *(uint64_t*)0x7fff001fed20 = v8158;

    // 0x1404fbe3d: mov qword ptr [rbp - 0x70], rsi
    *(uint64_t*)0x7fff001fedc0 = v8266;

    // 0x1404fbe86: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v8392;

    // 0x1404fbe9c: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v8435;

    // 0x1404fbeaf: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fee18 = v8233;

    // 0x1404fbeb6: mov qword ptr [rbp - 0xc0], rax
    *(uint64_t*)0x7fff001fed70 = v8488;

    // 0x1404fbeed: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v8541;

    // 0x1404fbf01: lea edi, [r11 + 0x10]
    *(bytes<0>*)<sym> = t704;

    // 0x1404fbf0a: and edi, ebx
    *(bytes<0>*)<sym> = t705;

    // 0x1404fbf0c: cmp edi, dword ptr [rbp - 0xac]
    *(bytes<0>*)<sym> = t706;

    // 0x1404fbf19: adc edx, 0
    *(bytes<0>*)<sym> = t707;

    // 0x1404fbf1c: and ebx, edx
    *(bytes<0>*)<sym> = t708;

    // 0x1404fbf25: cmp ebx, dword ptr [rbp - 0xb0]
    *(bytes<0>*)<sym> = t709;

    // 0x1404fbf36: movzx edx, dx
    *(bytes<0>*)<sym> = t710;
    *(bytes<0>*)<sym> = t711;

    // 0x1404fbf9f: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v8783;

    // 0x1404fbfb7: mov qword ptr [rbp - 0x88], r8
    *(uint64_t*)0x7fff001feda8 = v8814;

    // 0x1404fbfeb: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v8888;

    // 0x1404fc0dd: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v9205;

    // 0x1404fc200: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v9528;

    // 0x1404fc20b: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v9528;

    // 0x1404fc20f: mov qword ptr [r12 + 8], r15
    *(uint64_t*)0x7fff001fee48 = v8910;

    // 0x1404fc214: mov qword ptr [r12 + 0x30], rdi
    *(uint64_t*)0x7fff001fee70 = v9082;

    // 0x1404fc219: mov qword ptr [r12 + 0x48], r11
    *(uint64_t*)0x7fff001fee88 = v9183;

    // 0x1404fc222: mov qword ptr [r12 + 0x50], rax
    *(uint64_t*)0x7fff001fee90 = v9587;

    // 0x1404fc227: mov qword ptr [r12 + 0x88], r9
    *(uint64_t*)0x7fff001feec8 = v9267;

    // 0x1404fc22f: mov qword ptr [r12 + 0xf0], rsi
    *(uint64_t*)0x7fff001fef30 = v9502;

    // 0x1404fc25f: mov esi, r14d
    *(bytes<0>*)<sym> = t712;

    // 0x1404fc2c8: mov qword ptr [rdi + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = t713;
    *(uint8_t*)0x7fff001fef46 = t714;
    *(uint8_t*)0x7fff001fef45 = t715;
    *(uint8_t*)0x7fff001fef44 = t716;
    *(uint8_t*)0x7fff001fef43 = t717;
    *(uint8_t*)0x7fff001fef42 = t718;
    *(uint8_t*)0x7fff001fef41 = t719;
    *(uint64_t*)0x7fff001fef40 = v9784;

    // 0x1404fc36b: mov qword ptr [r13 + 0x160], rax
    *(uint64_t*)0x7fff001fefa0 = v9982;

    // 0x1404fc372: mov qword ptr [r13 + 0x168], rdx
    *(uint64_t*)0x7fff001fefa8 = v9990;

    // 0x1404fc425: mov qword ptr [r12 + 0x170], r8
    *(uint8_t*)0x7fff001fefb7 = t720;
    *(uint8_t*)0x7fff001fefb6 = t721;
    *(uint8_t*)0x7fff001fefb5 = t722;
    *(uint8_t*)0x7fff001fefb4 = t723;
    *(uint8_t*)0x7fff001fefb3 = t724;
    *(uint8_t*)0x7fff001fefb2 = t725;
    *(uint8_t*)0x7fff001fefb1 = t726;
    *(uint64_t*)0x7fff001fefb0 = v10194;

    // 0x1404fc4c0: mov qword ptr [r12 + 0x198], r8
    *(uint64_t*)0x7fff001fefd8 = v10393;

    // 0x1404fc55a: mov qword ptr [r12 + 0x1a0], r8
    *(uint64_t*)0x7fff001fefe0 = v10578;

    // 0x14043c29a: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x43;
    *(uint8_t*)0x7fff001feff9 = 0xc2;
    *(uint64_t*)0x7fff001feff8 = 0x14043c29e;

    // 0x14038d2b0: mov qword ptr [rsp + 8], rcx
    *(uint64_t*)0x7fff001fee38 = v10725;

    // 0x14038d2c0: mov qword ptr [rsp + 0x30], r8
    *(uint64_t*)0x7fff001fee60 = v10731;

    // 0x14038d2c5: movups xmmword ptr [rsp + 0x38], xmm9
    *(uint128_t*)0x7fff001fee68 = 0x0;

    // 0x14038d2cb: mov qword ptr [rsp + 0x48], r12
    *(uint64_t*)0x7fff001fee78 = v10735;

    // 0x14038d2d0: mov qword ptr [rsp + 0x50], r14
    *(uint64_t*)0x7fff001fee80 = v10737;

    // 0x14038d2d5: movups xmmword ptr [rsp + 0x58], xmm3
    *(uint128_t*)0x7fff001fee88 = 0x0;

    // 0x14038d2da: movups xmmword ptr [rsp + 0x68], xmm8
    *(uint128_t*)0x7fff001fee98 = 0x0;

    // 0x14038d2e0: movups xmmword ptr [rsp + 0x78], xmm5
    *(uint128_t*)0x7fff001feea8 = 0x0;

    // 0x14038d2e5: mov qword ptr [rsp + 0x88], rsi
    *(uint64_t*)0x7fff001feeb8 = v10745;

    // 0x14038d2ed: push rax
    *(uint64_t*)0x7fff001fee28 = v10757;

    // 0x14038d2f0: mov qword ptr [rsp + 0x98], rax
    *(uint64_t*)0x7fff001feec0 = v11011;

    // 0x14038d302: push rax
    *(uint64_t*)0x7fff001fee28 = v11025;

    // 0x14038d30b: mov qword ptr [rsp + 0xb0], rax
    *(uint64_t*)0x7fff001feed8 = v11059;

    // 0x14038d314: movups xmmword ptr [rsp + 0xb0], xmm7
    *(uint128_t*)0x7fff001feee0 = 0x0;

    // 0x14038d3bb: push rax
    *(uint64_t*)0x7fff001fee20 = v11072;

    // 0x14038d3bc: push rbx
    *(uint8_t*)0x7fff001fee1f = t727;
    *(uint8_t*)0x7fff001fee1e = t728;
    *(uint8_t*)0x7fff001fee1d = t729;
    *(uint8_t*)0x7fff001fee1c = t730;
    *(uint8_t*)0x7fff001fee1b = t731;
    *(uint8_t*)0x7fff001fee1a = t732;
    *(uint8_t*)0x7fff001fee19 = t733;
    *(uint64_t*)0x7fff001fee18 = v10775;

    // 0x14038d3cd: mov qword ptr [rsp + 0xd8], rbx
    *(uint64_t*)0x7fff001feef0 = v11134;

    // 0x14038d321: movups xmmword ptr [rsp + 0xc8], xmm14
    *(uint128_t*)0x7fff001feef8 = 0x0;

    // 0x14038d32a: movups xmmword ptr [rsp + 0xd8], xmm6
    *(uint8_t*)0x7fff001fef17 = 0x0;
    *(uint8_t*)0x7fff001fef16 = 0x0;
    *(uint8_t*)0x7fff001fef15 = 0x0;
    *(uint8_t*)0x7fff001fef14 = 0x0;
    *(uint8_t*)0x7fff001fef13 = 0x0;
    *(uint8_t*)0x7fff001fef12 = 0x0;
    *(uint8_t*)0x7fff001fef11 = 0x0;
    *(uint8_t*)0x7fff001fef10 = 0x0;
    *(uint128_t*)0x7fff001fef08 = 0x0;

    // 0x14038d332: mov qword ptr [rsp + 0xe8], r9
    *(uint8_t*)0x7fff001fef1f = t734;
    *(uint8_t*)0x7fff001fef1e = t735;
    *(uint8_t*)0x7fff001fef1d = t736;
    *(uint8_t*)0x7fff001fef1c = t737;
    *(uint8_t*)0x7fff001fef1b = t738;
    *(uint8_t*)0x7fff001fef1a = t739;
    *(uint8_t*)0x7fff001fef19 = t740;
    *(uint64_t*)0x7fff001fef18 = v10755;

    // 0x14038d33a: mov qword ptr [rsp + 0xf0], rax
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint64_t*)0x7fff001fef20 = v11150;

    // 0x14038d342: mov qword ptr [rsp + 0xf8], r13
    *(uint8_t*)0x7fff001fef2f = t741;
    *(uint8_t*)0x7fff001fef2e = t742;
    *(uint8_t*)0x7fff001fef2d = t743;
    *(uint8_t*)0x7fff001fef2c = t744;
    *(uint8_t*)0x7fff001fef2b = t745;
    *(uint8_t*)0x7fff001fef2a = t746;
    *(uint8_t*)0x7fff001fef29 = t747;
    *(uint64_t*)0x7fff001fef28 = v10759;

    // 0x14038d34a: mov qword ptr [rsp + 0x100], r15
    *(uint8_t*)0x7fff001fef37 = t748;
    *(uint8_t*)0x7fff001fef36 = t749;
    *(uint8_t*)0x7fff001fef35 = t750;
    *(uint8_t*)0x7fff001fef34 = t751;
    *(uint8_t*)0x7fff001fef33 = t752;
    *(uint8_t*)0x7fff001fef32 = t753;
    *(uint8_t*)0x7fff001fef31 = t754;
    *(uint64_t*)0x7fff001fef30 = v10761;

    // 0x14038d352: mov qword ptr [rsp + 0x108], r11
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x0;
    *(uint64_t*)0x7fff001fef38 = v10763;

    // 0x14038d35a: movups xmmword ptr [rsp + 0x110], xmm11
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x0;
    *(uint8_t*)0x7fff001fef44 = 0x0;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x0;
    *(uint8_t*)0x7fff001fef41 = 0x0;
    *(uint128_t*)0x7fff001fef40 = 0x0;

    // 0x14038d363: mov qword ptr [rsp + 0x120], rbp
    *(uint8_t*)0x7fff001fef57 = t755;
    *(uint8_t*)0x7fff001fef56 = t756;
    *(uint8_t*)0x7fff001fef55 = t757;
    *(uint8_t*)0x7fff001fef54 = t758;
    *(uint8_t*)0x7fff001fef53 = t759;
    *(uint8_t*)0x7fff001fef52 = t760;
    *(uint8_t*)0x7fff001fef51 = t761;
    *(uint64_t*)0x7fff001fef50 = v10767;

    // 0x14038d36b: mov qword ptr [rsp + 0x128], r10
    *(uint8_t*)0x7fff001fef5f = 0x0;
    *(uint8_t*)0x7fff001fef5e = 0x0;
    *(uint8_t*)0x7fff001fef5d = 0x0;
    *(uint8_t*)0x7fff001fef5c = 0x0;
    *(uint8_t*)0x7fff001fef5b = 0x0;
    *(uint8_t*)0x7fff001fef5a = 0x0;
    *(uint8_t*)0x7fff001fef59 = 0x0;
    *(uint64_t*)0x7fff001fef58 = v10769;

    // 0x14038d373: movups xmmword ptr [rsp + 0x130], xmm4
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint128_t*)0x7fff001fef60 = 0x0;

    // 0x14038d37b: movups xmmword ptr [rsp + 0x140], xmm10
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

    // 0x14038d384: mov qword ptr [rsp + 0x150], rbx
    *(uint8_t*)0x7fff001fef87 = t762;
    *(uint8_t*)0x7fff001fef86 = t763;
    *(uint8_t*)0x7fff001fef85 = t764;
    *(uint8_t*)0x7fff001fef84 = t765;
    *(uint8_t*)0x7fff001fef83 = t766;
    *(uint8_t*)0x7fff001fef82 = t767;
    *(uint8_t*)0x7fff001fef81 = t768;
    *(uint64_t*)0x7fff001fef80 = v11147;

    // 0x14038d38c: mov qword ptr [rsp + 0x158], rdi
    *(uint8_t*)0x7fff001fef8f = t769;
    *(uint8_t*)0x7fff001fef8e = t770;
    *(uint8_t*)0x7fff001fef8d = t771;
    *(uint8_t*)0x7fff001fef8c = t772;
    *(uint8_t*)0x7fff001fef8b = t773;
    *(uint8_t*)0x7fff001fef8a = t774;
    *(uint8_t*)0x7fff001fef89 = t775;
    *(uint64_t*)0x7fff001fef88 = v10777;

    // 0x14038d394: movups xmmword ptr [rsp + 0x160], xmm0
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x45;
    *(uint8_t*)0x7fff001fef9a = 0x47;
    *(uint8_t*)0x7fff001fef99 = 0x41;
    *(uint128_t*)0x7fff001fef90 = 0x454741500000000000000001;

    // 0x14038d39c: mov qword ptr [rsp + 0x170], rdx
    *(uint8_t*)0x7fff001fefa7 = t776;
    *(uint8_t*)0x7fff001fefa6 = t777;
    *(uint8_t*)0x7fff001fefa5 = t778;
    *(uint8_t*)0x7fff001fefa4 = t779;
    *(uint8_t*)0x7fff001fefa3 = t780;
    *(uint8_t*)0x7fff001fefa2 = t781;
    *(uint8_t*)0x7fff001fefa1 = t782;
    *(uint64_t*)0x7fff001fefa0 = v10781;

    // 0x14038d3a4: movups xmmword ptr [rsp + 0x178], xmm1
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint128_t*)0x7fff001fefa8 = 0x0;

    // 0x14038d3ac: movups xmmword ptr [rsp + 0x188], xmm13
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

    // 0x14021feed: mov qword ptr [r12 + 0x190], 0xffffffffffffff18
    *(uint8_t*)0x7fff001fefcf = 0xff;
    *(uint8_t*)0x7fff001fefce = 0xff;
    *(uint8_t*)0x7fff001fefcd = 0xff;
    *(uint8_t*)0x7fff001fefcc = 0xff;
    *(uint8_t*)0x7fff001fefcb = 0xff;
    *(uint8_t*)0x7fff001fefca = 0xff;
    *(uint8_t*)0x7fff001fefc9 = 0xff;
    *(uint64_t*)0x7fff001fefc8 = 0xffffffffffffff18;

    // 0x14021ff00: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd0 = v11450;

    // 0x14038efd4: test rax, rax
    *(bytes<0>*)<sym> = v11472;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe80;
    *(bytes<0>*)<sym> = 0xfffffffffffffe90;
    *(bytes<0>*)<sym> = 0xfffffffffffffea0;
    *(bytes<0>*)<sym> = 0xfffffffffffffeb0;
    *(bytes<0>*)<sym> = 0xfffffffffffffec0;
    *(bytes<0>*)<sym> = 0xfffffffffffffed0;
    *(bytes<0>*)<sym> = 0xfffffffffffffee0;
    *(bytes<0>*)<sym> = 0xfffffffffffffef0;
    *(bytes<0>*)<sym> = 0xffffffffffffff00;
    *(bytes<0>*)<sym> = 0xffffffffffffff10;
    *(bytes<0>*)<sym> = 0xffffffffffffff20;
    *(bytes<0>*)<sym> = 0xffffffffffffff30;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001fee10 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff40;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001fee20 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff50;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t783;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee3f = v11205;
    *(uint8_t*)0x7fff001fee3e = v11206;
    *(uint8_t*)0x7fff001fee3d = v11207;
    *(uint8_t*)0x7fff001fee3c = v11208;
    *(uint8_t*)0x7fff001fee3b = v11209;
    *(uint8_t*)0x7fff001fee3a = v11210;
    *(uint8_t*)0x7fff001fee39 = v11211;
    *(uint8_t*)0x7fff001fee37 = v11194;
    *(uint8_t*)0x7fff001fee36 = v11195;
    *(uint8_t*)0x7fff001fee35 = v11196;
    *(uint8_t*)0x7fff001fee34 = v11197;
    *(uint8_t*)0x7fff001fee33 = v11198;
    *(uint8_t*)0x7fff001fee32 = v11199;
    *(uint8_t*)0x7fff001fee31 = v11200;
    *(uint128_t*)0x7fff001fee30 = v12037;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff60;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t784;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee4f = v11227;
    *(uint8_t*)0x7fff001fee4e = v11228;
    *(uint8_t*)0x7fff001fee4d = v11229;
    *(uint8_t*)0x7fff001fee4c = v11230;
    *(uint8_t*)0x7fff001fee4b = v11231;
    *(uint8_t*)0x7fff001fee4a = v11232;
    *(uint8_t*)0x7fff001fee49 = v11233;
    *(uint8_t*)0x7fff001fee47 = v11216;
    *(uint8_t*)0x7fff001fee46 = v11217;
    *(uint8_t*)0x7fff001fee45 = v11218;
    *(uint8_t*)0x7fff001fee44 = v11219;
    *(uint8_t*)0x7fff001fee43 = v11220;
    *(uint8_t*)0x7fff001fee42 = v11221;
    *(uint8_t*)0x7fff001fee41 = v11222;
    *(uint128_t*)0x7fff001fee40 = v12076;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff70;
    *(bytes<0>*)<sym> = 0xffffffffffffff80;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t785;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee6f = v11268;
    *(uint8_t*)0x7fff001fee6e = v11269;
    *(uint8_t*)0x7fff001fee6d = v11270;
    *(uint8_t*)0x7fff001fee6c = v11271;
    *(uint8_t*)0x7fff001fee6b = v11272;
    *(uint8_t*)0x7fff001fee6a = v11273;
    *(uint8_t*)0x7fff001fee69 = v11274;
    *(uint8_t*)0x7fff001fee67 = v11249;
    *(uint8_t*)0x7fff001fee66 = v11250;
    *(uint8_t*)0x7fff001fee65 = v11251;
    *(uint8_t*)0x7fff001fee64 = v11252;
    *(uint8_t*)0x7fff001fee63 = v11253;
    *(uint8_t*)0x7fff001fee62 = v11254;
    *(uint8_t*)0x7fff001fee61 = v11255;
    *(uint128_t*)0x7fff001fee60 = v12153;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff90;
    *(bytes<0>*)<sym> = 0xffffffffffffffa0;
    *(bytes<0>*)<sym> = 0xffffffffffffffb0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t786;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee9f = v11328;
    *(uint8_t*)0x7fff001fee9e = v11329;
    *(uint8_t*)0x7fff001fee9d = v11330;
    *(uint8_t*)0x7fff001fee9c = v11331;
    *(uint8_t*)0x7fff001fee9b = v11332;
    *(uint8_t*)0x7fff001fee9a = v11333;
    *(uint8_t*)0x7fff001fee99 = v11334;
    *(uint8_t*)0x7fff001fee97 = v11309;
    *(uint8_t*)0x7fff001fee96 = v11310;
    *(uint8_t*)0x7fff001fee95 = v11311;
    *(uint8_t*)0x7fff001fee94 = v11312;
    *(uint8_t*)0x7fff001fee93 = v11313;
    *(uint8_t*)0x7fff001fee92 = v11314;
    *(uint8_t*)0x7fff001fee91 = v11315;
    *(uint128_t*)0x7fff001fee90 = v12268;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffc0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t787;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feeaf = v11358;
    *(uint8_t*)0x7fff001feeae = v11359;
    *(uint8_t*)0x7fff001feead = v11360;
    *(uint8_t*)0x7fff001feeac = v11361;
    *(uint8_t*)0x7fff001feeab = v11362;
    *(uint8_t*)0x7fff001feeaa = v11363;
    *(uint8_t*)0x7fff001feea9 = v11364;
    *(uint8_t*)0x7fff001feea7 = v11339;
    *(uint8_t*)0x7fff001feea6 = v11340;
    *(uint8_t*)0x7fff001feea5 = v11341;
    *(uint8_t*)0x7fff001feea4 = v11342;
    *(uint8_t*)0x7fff001feea3 = v11343;
    *(uint8_t*)0x7fff001feea2 = v11344;
    *(uint8_t*)0x7fff001feea1 = v11345;
    *(uint128_t*)0x7fff001feea0 = v12307;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffd0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t788;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feebf = v11369;
    *(uint8_t*)0x7fff001feebe = v11370;
    *(uint8_t*)0x7fff001feebd = v11371;
    *(uint8_t*)0x7fff001feebc = v11372;
    *(uint8_t*)0x7fff001feebb = v11373;
    *(uint8_t*)0x7fff001feeba = v11374;
    *(uint8_t*)0x7fff001feeb9 = v11375;
    *(uint8_t*)0x7fff001feeb7 = v11350;
    *(uint8_t*)0x7fff001feeb6 = v11351;
    *(uint8_t*)0x7fff001feeb5 = v11352;
    *(uint8_t*)0x7fff001feeb4 = v11353;
    *(uint8_t*)0x7fff001feeb3 = v11354;
    *(uint8_t*)0x7fff001feeb2 = v11355;
    *(uint8_t*)0x7fff001feeb1 = v11356;
    *(uint128_t*)0x7fff001feeb0 = v12346;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffe0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001feec0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffff0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001feed0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ed4f16: mov qword ptr [rdi - 8], r8
    *(uint8_t*)0x7fff001feff7 = t789;
    *(uint8_t*)0x7fff001feff6 = t790;
    *(uint8_t*)0x7fff001feff5 = t791;
    *(uint8_t*)0x7fff001feff4 = t792;
    *(uint8_t*)0x7fff001feff3 = t793;
    *(uint8_t*)0x7fff001feff2 = t794;
    *(uint8_t*)0x7fff001feff1 = t795;
    *(uint64_t*)0x7fff001feff0 = v12490;

    // 0x140ed4f1a: mov qword ptr [rdi - 0x10], rdx
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x7f;
    *(uint8_t*)0x7fff001fefec = 0xff;
    *(uint8_t*)0x7fff001fefeb = 0x0;
    *(uint8_t*)0x7fff001fefea = 0x1f;
    *(uint8_t*)0x7fff001fefe9 = 0xf0;
    *(uint64_t*)0x7fff001fefe8 = v12482;

    // 0x140ed4f1e: mov qword ptr [rdi - 0x18], rsi
    *(uint8_t*)0x7fff001fefe7 = 0x34;
    *(uint8_t*)0x7fff001fefe6 = 0x18;
    *(uint8_t*)0x7fff001fefe5 = 0xe6;
    *(uint8_t*)0x7fff001fefe4 = 0x3e;
    *(uint8_t*)0x7fff001fefe3 = 0xa4;
    *(uint8_t*)0x7fff001fefe2 = 0xc1;
    *(uint8_t*)0x7fff001fefe1 = 0x14;
    *(uint64_t*)0x7fff001fefe0 = v12484;

    // 0x140ed4f22: mov qword ptr [rdi - 0x20], r10
    *(uint8_t*)0x7fff001fefdf = t796;
    *(uint8_t*)0x7fff001fefde = t797;
    *(uint8_t*)0x7fff001fefdd = t798;
    *(uint8_t*)0x7fff001fefdc = t799;
    *(uint8_t*)0x7fff001fefdb = t800;
    *(uint8_t*)0x7fff001fefda = t801;
    *(uint8_t*)0x7fff001fefd9 = t802;
    *(uint64_t*)0x7fff001fefd8 = v12494;

    // 0x140ed4f26: mov qword ptr [rdi - 0x28], r9
    *(uint8_t*)0x7fff001fefd7 = t803;
    *(uint8_t*)0x7fff001fefd6 = t804;
    *(uint8_t*)0x7fff001fefd5 = t805;
    *(uint8_t*)0x7fff001fefd4 = t806;
    *(uint8_t*)0x7fff001fefd3 = t807;
    *(uint8_t*)0x7fff001fefd2 = t808;
    *(uint8_t*)0x7fff001fefd1 = t809;
    *(uint64_t*)0x7fff001fefd0 = v12492;

    // 0x140ed4f2e: mov qword ptr [rdi - 0x68], rcx
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x7f;
    *(uint8_t*)0x7fff001fef94 = 0xff;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x1f;
    *(uint8_t*)0x7fff001fef91 = 0xf0;
    *(uint64_t*)0x7fff001fef90 = v12480;

    // 0x140ed4f36: mov qword ptr [rdi - 0x70], 0xeacc227
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x0;
    *(uint8_t*)0x7fff001fef8b = 0xe;
    *(uint8_t*)0x7fff001fef8a = 0xac;
    *(uint8_t*)0x7fff001fef89 = 0xc2;
    *(uint64_t*)0x7fff001fef88 = 0xeacc227;

    // 0x140ed4f3e: mov qword ptr [rax + 0x373f55], rcx
    *(uint64_t*)0x140377d18 = v12564;

    // 0x140ed4f4c: mov qword ptr [r12 + 0xa0], rdi
    *(uint64_t*)0x7fff001fedf0 = v12588;

    // 0x140ed4f54: mov qword ptr [r12 + 0x118], rdx
    *(uint64_t*)0x7fff001fee68 = v12551;

    // 0x140ed4f63: mov qword ptr [r12 + 0x190], rcx
    *(uint64_t*)0x7fff001feee0 = v12618;

    // 0x14042d44e: mov qword ptr [r12 + 0x190], rax
    *(uint64_t*)0x7fff001feee0 = v12642;

    // 0x140080a05: push rbp
    *(uint64_t*)0x7fff001fed40 = v12640;

    // 0x140080a09: push rax
    *(uint64_t*)0x7fff001fed38 = v12642;

    // 0x140080a52: test dl, 0xfe
    *(bytes<0>*)<sym> = 0x0;

    // 0x140080a88: mov qword ptr [r11], r9
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x1;
    *(uint8_t*)0x7fff001fef1b = 0x40;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0xf7;
    *(uint64_t*)0x7fff001fef18 = v12699;

    // 0x140080a95: mov qword ptr [r12], r10
    *(uint64_t*)0x7fff001fed50 = v12738;

    // 0x140080a99: mov qword ptr [r12 + 0x28], r9
    *(uint64_t*)0x7fff001fed78 = v12765;

    // 0x140080a9e: mov qword ptr [r12 + 0x80], rbx
    *(uint64_t*)0x7fff001fedd0 = v12744;

    // 0x140080aa6: mov qword ptr [r12 + 0xe8], rdx
    *(uint64_t*)0x7fff001fee38 = v12746;

    // 0x140080aae: mov qword ptr [r12 + 0x148], r14
    *(uint8_t*)0x7fff001fee9f = t810;
    *(uint8_t*)0x7fff001fee9e = t811;
    *(uint8_t*)0x7fff001fee9d = t812;
    *(uint8_t*)0x7fff001fee9c = t813;
    *(uint8_t*)0x7fff001fee9b = t814;
    *(uint8_t*)0x7fff001fee9a = t815;
    *(uint8_t*)0x7fff001fee99 = t816;
    *(uint64_t*)0x7fff001fee98 = v12750;

    // 0x140080ac6: mov qword ptr [r12 + 0x168], rsi
    *(uint8_t*)0x7fff001feebf = t817;
    *(uint8_t*)0x7fff001feebe = t818;
    *(uint8_t*)0x7fff001feebd = t819;
    *(uint8_t*)0x7fff001feebc = t820;
    *(uint8_t*)0x7fff001feebb = t821;
    *(uint8_t*)0x7fff001feeba = t822;
    *(uint8_t*)0x7fff001feeb9 = t823;
    *(uint64_t*)0x7fff001feeb8 = v12833;

    // 0x1403fe240: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fef0f = 0x0;
    *(uint8_t*)0x7fff001fef0e = 0x0;
    *(uint8_t*)0x7fff001fef0d = 0x0;
    *(uint8_t*)0x7fff001fef0c = 0x1;
    *(uint8_t*)0x7fff001fef0b = 0x40;
    *(uint8_t*)0x7fff001fef0a = 0x3f;
    *(uint8_t*)0x7fff001fef09 = 0xe2;
    *(uint64_t*)0x7fff001fef08 = 0x1403fe244;

    // 0x14042044d: call 0x14038d2b0
    *(uint64_t*)0x7fff001fed40 = 0x140420452;

    // 0x14038d2b0: mov qword ptr [rsp + 8], rcx
    *(uint64_t*)0x7fff001fed48 = v12874;

    // 0x14038d2c0: mov qword ptr [rsp + 0x30], r8
    *(uint64_t*)0x7fff001fed70 = v12880;

    // 0x14038d2c5: movups xmmword ptr [rsp + 0x38], xmm9
    *(uint128_t*)0x7fff001fed78 = 0x0;

    // 0x14038d2cb: mov qword ptr [rsp + 0x48], r12
    *(uint64_t*)0x7fff001fed88 = v12884;

    // 0x14038d2d0: mov qword ptr [rsp + 0x50], r14
    *(uint64_t*)0x7fff001fed90 = v12886;

    // 0x14038d2d5: movups xmmword ptr [rsp + 0x58], xmm3
    *(uint128_t*)0x7fff001fed98 = 0x0;

    // 0x14038d2da: movups xmmword ptr [rsp + 0x68], xmm8
    *(uint128_t*)0x7fff001feda8 = 0x0;

    // 0x14038d2e0: movups xmmword ptr [rsp + 0x78], xmm5
    *(uint128_t*)0x7fff001fedb8 = 0x0;

    // 0x14038d2e5: mov qword ptr [rsp + 0x88], rsi
    *(uint64_t*)0x7fff001fedc8 = v12894;

    // 0x14038d2ed: push rax
    *(uint64_t*)0x7fff001fed38 = v12906;

    // 0x14038d2f0: mov qword ptr [rsp + 0x98], rax
    *(uint64_t*)0x7fff001fedd0 = v13160;

    // 0x14038d2f9: movups xmmword ptr [rsp + 0x98], xmm15
    *(uint128_t*)0x7fff001fedd8 = 0x0;

    // 0x14038d302: push rax
    *(uint64_t*)0x7fff001fed38 = v13174;

    // 0x14038d30b: mov qword ptr [rsp + 0xb0], rax
    *(uint64_t*)0x7fff001fede8 = v13208;

    // 0x14038d31c: call 0x14038d3bb
    *(uint64_t*)0x7fff001fed38 = 0x14038d321;

    // 0x14038d3bb: push rax
    *(uint64_t*)0x7fff001fed30 = v13221;

    // 0x14038d3bc: push rbx
    *(uint8_t*)0x7fff001fed2f = t824;
    *(uint8_t*)0x7fff001fed2e = t825;
    *(uint8_t*)0x7fff001fed2d = t826;
    *(uint8_t*)0x7fff001fed2c = t827;
    *(uint8_t*)0x7fff001fed2b = t828;
    *(uint8_t*)0x7fff001fed2a = t829;
    *(uint8_t*)0x7fff001fed29 = t830;
    *(uint64_t*)0x7fff001fed28 = v12924;

    // 0x14038d3cd: mov qword ptr [rsp + 0xd8], rbx
    *(uint64_t*)0x7fff001fee00 = v13283;

    // 0x14038d321: movups xmmword ptr [rsp + 0xc8], xmm14
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint128_t*)0x7fff001fee08 = 0x0;

    // 0x14038d32a: movups xmmword ptr [rsp + 0xd8], xmm6
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint128_t*)0x7fff001fee18 = 0x0;

    // 0x14038d332: mov qword ptr [rsp + 0xe8], r9
    *(uint8_t*)0x7fff001fee2f = t831;
    *(uint8_t*)0x7fff001fee2e = t832;
    *(uint8_t*)0x7fff001fee2d = t833;
    *(uint8_t*)0x7fff001fee2c = t834;
    *(uint8_t*)0x7fff001fee2b = t835;
    *(uint8_t*)0x7fff001fee2a = t836;
    *(uint8_t*)0x7fff001fee29 = t837;
    *(uint64_t*)0x7fff001fee28 = v12904;

    // 0x14038d33a: mov qword ptr [rsp + 0xf0], rax
    *(uint64_t*)0x7fff001fee30 = v13299;

    // 0x14038d342: mov qword ptr [rsp + 0xf8], r13
    *(uint8_t*)0x7fff001fee3f = t838;
    *(uint8_t*)0x7fff001fee3e = t839;
    *(uint8_t*)0x7fff001fee3d = t840;
    *(uint8_t*)0x7fff001fee3c = t841;
    *(uint8_t*)0x7fff001fee3b = t842;
    *(uint8_t*)0x7fff001fee3a = t843;
    *(uint8_t*)0x7fff001fee39 = t844;
    *(uint64_t*)0x7fff001fee38 = v12908;

    // 0x14038d34a: mov qword ptr [rsp + 0x100], r15
    *(uint8_t*)0x7fff001fee47 = t845;
    *(uint8_t*)0x7fff001fee46 = t846;
    *(uint8_t*)0x7fff001fee45 = t847;
    *(uint8_t*)0x7fff001fee44 = t848;
    *(uint8_t*)0x7fff001fee43 = t849;
    *(uint8_t*)0x7fff001fee42 = t850;
    *(uint8_t*)0x7fff001fee41 = t851;
    *(uint64_t*)0x7fff001fee40 = v12910;

    // 0x14038d352: mov qword ptr [rsp + 0x108], r11
    *(uint64_t*)0x7fff001fee48 = v12912;

    // 0x14038d35a: movups xmmword ptr [rsp + 0x110], xmm11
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

    // 0x14038d363: mov qword ptr [rsp + 0x120], rbp
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x7f;
    *(uint8_t*)0x7fff001fee64 = 0xff;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x1f;
    *(uint8_t*)0x7fff001fee61 = 0xef;
    *(uint64_t*)0x7fff001fee60 = v12916;

    // 0x14038d36b: mov qword ptr [rsp + 0x128], r10
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x0;
    *(uint8_t*)0x7fff001fee6c = 0x0;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x0;
    *(uint8_t*)0x7fff001fee69 = 0x0;
    *(uint64_t*)0x7fff001fee68 = v12918;

    // 0x14038d373: movups xmmword ptr [rsp + 0x130], xmm4
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x0;
    *(uint8_t*)0x7fff001fee7b = 0x0;
    *(uint8_t*)0x7fff001fee7a = 0x0;
    *(uint8_t*)0x7fff001fee79 = 0x0;
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint128_t*)0x7fff001fee70 = 0x0;

    // 0x14038d37b: movups xmmword ptr [rsp + 0x140], xmm10
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x0;
    *(uint8_t*)0x7fff001fee87 = 0x0;
    *(uint8_t*)0x7fff001fee86 = 0x0;
    *(uint8_t*)0x7fff001fee85 = 0x0;
    *(uint8_t*)0x7fff001fee84 = 0x0;
    *(uint8_t*)0x7fff001fee83 = 0x0;
    *(uint8_t*)0x7fff001fee82 = 0x0;
    *(uint8_t*)0x7fff001fee81 = 0x0;
    *(uint128_t*)0x7fff001fee80 = 0x0;

    // 0x14038d384: mov qword ptr [rsp + 0x150], rbx
    *(uint8_t*)0x7fff001fee97 = t852;
    *(uint8_t*)0x7fff001fee96 = t853;
    *(uint8_t*)0x7fff001fee95 = t854;
    *(uint8_t*)0x7fff001fee94 = t855;
    *(uint8_t*)0x7fff001fee93 = t856;
    *(uint8_t*)0x7fff001fee92 = t857;
    *(uint8_t*)0x7fff001fee91 = t858;
    *(uint64_t*)0x7fff001fee90 = v13296;

    // 0x14038d38c: mov qword ptr [rsp + 0x158], rdi
    *(uint64_t*)0x7fff001fee98 = v12926;

    // 0x14038d394: movups xmmword ptr [rsp + 0x160], xmm0
    *(uint8_t*)0x7fff001feeaf = 0x0;
    *(uint8_t*)0x7fff001feeae = 0x0;
    *(uint8_t*)0x7fff001feead = 0x0;
    *(uint8_t*)0x7fff001feeac = 0x0;
    *(uint128_t*)0x7fff001feea0 = 0x454741500000000000000001;

    // 0x14038d39c: mov qword ptr [rsp + 0x170], rdx
    *(uint8_t*)0x7fff001feeb7 = t859;
    *(uint8_t*)0x7fff001feeb6 = t860;
    *(uint8_t*)0x7fff001feeb5 = t861;
    *(uint8_t*)0x7fff001feeb4 = t862;
    *(uint8_t*)0x7fff001feeb3 = t863;
    *(uint8_t*)0x7fff001feeb2 = t864;
    *(uint8_t*)0x7fff001feeb1 = t865;
    *(uint64_t*)0x7fff001feeb0 = v12930;

    // 0x14038d3a4: movups xmmword ptr [rsp + 0x178], xmm1
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint128_t*)0x7fff001feeb8 = 0x0;

    // 0x14038d3ac: movups xmmword ptr [rsp + 0x188], xmm13
    *(uint128_t*)0x7fff001feec8 = 0x0;

    // 0x14189ddcd: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001feee0 = v13599;

    // 0x14038efd4: test rax, rax
    *(bytes<0>*)<sym> = v13621;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint8_t*)0x7fff001fec88 = 0x0;
    *(uint128_t*)0x7fff001fec80 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe80;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint128_t*)0x7fff001fec90 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe90;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint128_t*)0x7fff001feca0 = 0xb0000000000000000;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffea0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint128_t*)0x7fff001fecb0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffeb0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001fecc0 = 0x7fff001ff0403fefc0e6b39b7f0a;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffec0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint128_t*)0x7fff001fecd0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffed0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint128_t*)0x7fff001fece0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffee0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint128_t*)0x7fff001fecf0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffef0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint128_t*)0x7fff001fed00 = 0x1200007fff001ff050;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff00;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint128_t*)0x7fff001fed10 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff10;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint128_t*)0x7fff001fed20 = 0x7fff001fef08;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff20;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x1;
    *(uint8_t*)0x7fff001fed3b = 0x40;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x3d;
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint128_t*)0x7fff001fed30 = 0x140003dc30000000000000000;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff30;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint128_t*)0x7fff001fed40 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff40;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint128_t*)0x7fff001fed50 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff50;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t866;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed6f = v13354;
    *(uint8_t*)0x7fff001fed6e = v13355;
    *(uint8_t*)0x7fff001fed6d = v13356;
    *(uint8_t*)0x7fff001fed6c = v13357;
    *(uint8_t*)0x7fff001fed6b = v13358;
    *(uint8_t*)0x7fff001fed6a = v13359;
    *(uint8_t*)0x7fff001fed69 = v13360;
    *(uint8_t*)0x7fff001fed67 = v13343;
    *(uint8_t*)0x7fff001fed66 = v13344;
    *(uint8_t*)0x7fff001fed65 = v13345;
    *(uint8_t*)0x7fff001fed64 = v13346;
    *(uint8_t*)0x7fff001fed63 = v13347;
    *(uint8_t*)0x7fff001fed62 = v13348;
    *(uint8_t*)0x7fff001fed61 = v13349;
    *(uint128_t*)0x7fff001fed60 = v14186;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff60;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t867;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed7f = v13376;
    *(uint8_t*)0x7fff001fed7e = v13377;
    *(uint8_t*)0x7fff001fed7d = v13378;
    *(uint8_t*)0x7fff001fed7c = v13379;
    *(uint8_t*)0x7fff001fed7b = v13380;
    *(uint8_t*)0x7fff001fed7a = v13381;
    *(uint8_t*)0x7fff001fed79 = v13382;
    *(uint8_t*)0x7fff001fed77 = v13365;
    *(uint8_t*)0x7fff001fed76 = v13366;
    *(uint8_t*)0x7fff001fed75 = v13367;
    *(uint8_t*)0x7fff001fed74 = v13368;
    *(uint8_t*)0x7fff001fed73 = v13369;
    *(uint8_t*)0x7fff001fed72 = v13370;
    *(uint8_t*)0x7fff001fed71 = v13371;
    *(uint128_t*)0x7fff001fed70 = v14225;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff70;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint128_t*)0x7fff001fed80 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff80;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint128_t*)0x7fff001fed90 = 0x7fff001fef900000000000000000;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff90;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint128_t*)0x7fff001feda0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffa0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint128_t*)0x7fff001fedb0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffb0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t868;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedcf = v13477;
    *(uint8_t*)0x7fff001fedce = v13478;
    *(uint8_t*)0x7fff001fedcd = v13479;
    *(uint8_t*)0x7fff001fedcc = v13480;
    *(uint8_t*)0x7fff001fedcb = v13481;
    *(uint8_t*)0x7fff001fedca = v13482;
    *(uint8_t*)0x7fff001fedc9 = v13483;
    *(uint8_t*)0x7fff001fedc7 = v13458;
    *(uint8_t*)0x7fff001fedc6 = v13459;
    *(uint8_t*)0x7fff001fedc5 = v13460;
    *(uint8_t*)0x7fff001fedc4 = v13461;
    *(uint8_t*)0x7fff001fedc3 = v13462;
    *(uint8_t*)0x7fff001fedc2 = v13463;
    *(uint8_t*)0x7fff001fedc1 = v13464;
    *(uint128_t*)0x7fff001fedc0 = v14416;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffc0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint128_t*)0x7fff001fedd0 = 0x10000000000000000;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffd0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t869;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedef = v13518;
    *(uint8_t*)0x7fff001fedee = v13519;
    *(uint8_t*)0x7fff001feded = v13520;
    *(uint8_t*)0x7fff001fedec = v13521;
    *(uint8_t*)0x7fff001fedeb = v13522;
    *(uint8_t*)0x7fff001fedea = v13523;
    *(uint8_t*)0x7fff001fede9 = v13524;
    *(uint8_t*)0x7fff001fede7 = v13499;
    *(uint8_t*)0x7fff001fede6 = v13500;
    *(uint8_t*)0x7fff001fede5 = v13501;
    *(uint8_t*)0x7fff001fede4 = v13502;
    *(uint8_t*)0x7fff001fede3 = v13503;
    *(uint8_t*)0x7fff001fede2 = v13504;
    *(uint8_t*)0x7fff001fede1 = v13505;
    *(uint128_t*)0x7fff001fede0 = v14493;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffe0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint128_t*)0x7fff001fedf0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffff0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint128_t*)0x7fff001fee00 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d0f8aa: mov qword ptr [rcx - 8], r14
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xef;
    *(uint64_t*)0x7fff001fef00 = v14645;

    // 0x141d0f8ae: mov qword ptr [rcx - 0x10], rbx
    *(uint8_t*)0x7fff001feeff = t870;
    *(uint8_t*)0x7fff001feefe = t871;
    *(uint8_t*)0x7fff001feefd = t872;
    *(uint8_t*)0x7fff001feefc = t873;
    *(uint8_t*)0x7fff001feefb = t874;
    *(uint8_t*)0x7fff001feefa = t875;
    *(uint8_t*)0x7fff001feef9 = t876;
    *(uint64_t*)0x7fff001feef8 = v14643;

    // 0x141d0f8b2: mov qword ptr [rcx - 0x18], r9
    *(uint8_t*)0x7fff001feef7 = 0x0;
    *(uint8_t*)0x7fff001feef6 = 0x0;
    *(uint8_t*)0x7fff001feef5 = 0x7f;
    *(uint8_t*)0x7fff001feef4 = 0xff;
    *(uint8_t*)0x7fff001feef3 = 0x0;
    *(uint8_t*)0x7fff001feef2 = 0x1f;
    *(uint8_t*)0x7fff001feef1 = 0xf0;
    *(uint64_t*)0x7fff001feef0 = v14633;

    // 0x141d0f8b6: mov qword ptr [rcx - 0x20], r11
    *(uint8_t*)0x7fff001feeef = t877;
    *(uint8_t*)0x7fff001feeee = t878;
    *(uint8_t*)0x7fff001feeed = t879;
    *(uint8_t*)0x7fff001feeec = t880;
    *(uint8_t*)0x7fff001feeeb = t881;
    *(uint8_t*)0x7fff001feeea = t882;
    *(uint8_t*)0x7fff001feee9 = t883;
    *(uint64_t*)0x7fff001feee8 = v14641;

    // 0x141d0f8ba: mov qword ptr [rcx - 0x28], r8
    *(uint8_t*)0x7fff001feee7 = 0x3f;
    *(uint8_t*)0x7fff001feee6 = 0xef;
    *(uint8_t*)0x7fff001feee5 = 0xc0;
    *(uint8_t*)0x7fff001feee4 = 0xe6;
    *(uint8_t*)0x7fff001feee3 = 0xb3;
    *(uint8_t*)0x7fff001feee2 = 0x9b;
    *(uint8_t*)0x7fff001feee1 = 0x7f;
    *(uint64_t*)0x7fff001feee0 = v14631;

    // 0x141d0f8be: mov qword ptr [rcx - 0x30], r10
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x7f;
    *(uint8_t*)0x7fff001feedc = 0xff;
    *(uint8_t*)0x7fff001feedb = 0x0;
    *(uint8_t*)0x7fff001feeda = 0x1f;
    *(uint8_t*)0x7fff001feed9 = 0xf0;
    *(uint64_t*)0x7fff001feed8 = v14635;

    // 0x141d0f8c2: mov qword ptr [rcx - 0x38], r13
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint64_t*)0x7fff001feed0 = v14649;

    // 0x141d0f8c6: mov qword ptr [rcx - 0x40], r15
    *(uint8_t*)0x7fff001feecf = t884;
    *(uint8_t*)0x7fff001feece = t885;
    *(uint8_t*)0x7fff001feecd = t886;
    *(uint8_t*)0x7fff001feecc = t887;
    *(uint8_t*)0x7fff001feecb = t888;
    *(uint8_t*)0x7fff001feeca = t889;
    *(uint8_t*)0x7fff001feec9 = t890;
    *(uint64_t*)0x7fff001feec8 = v14647;

    // 0x141d0f8ca: mov qword ptr [rcx - 0x68], rsi
    *(uint8_t*)0x7fff001feea7 = 0x0;
    *(uint8_t*)0x7fff001feea6 = 0x0;
    *(uint8_t*)0x7fff001feea5 = 0x0;
    *(uint8_t*)0x7fff001feea4 = 0x0;
    *(uint8_t*)0x7fff001feea3 = 0x0;
    *(uint8_t*)0x7fff001feea2 = 0x0;
    *(uint8_t*)0x7fff001feea1 = 0x0;
    *(uint64_t*)0x7fff001feea0 = v14627;

    // 0x141d0f8ce: mov dword ptr [rcx - 0x60], edi
    *(uint8_t*)0x7fff001feeab = 0x0;
    *(uint8_t*)0x7fff001feeaa = 0x0;
    *(uint8_t*)0x7fff001feea9 = 0x0;
    *(uint32_t*)0x7fff001feea8 = 0xb;

    // 0x141d0f8d5: mov qword ptr [rcx - 0x70], 0xeacde35
    *(uint8_t*)0x7fff001fee9f = 0x0;
    *(uint8_t*)0x7fff001fee9e = 0x0;
    *(uint8_t*)0x7fff001fee9d = 0x0;
    *(uint8_t*)0x7fff001fee9c = 0x0;
    *(uint8_t*)0x7fff001fee9b = 0xe;
    *(uint8_t*)0x7fff001fee9a = 0xac;
    *(uint8_t*)0x7fff001fee99 = 0xde;
    *(uint64_t*)0x7fff001fee98 = 0xeacde35;

    // 0x141d0f8dd: mov qword ptr [rax + 0x373f55], rsi
    *(uint8_t*)0x140377d1f = 0x0;
    *(uint8_t*)0x140377d1e = 0x0;
    *(uint8_t*)0x140377d1d = 0x7f;
    *(uint8_t*)0x140377d1c = 0xff;
    *(uint8_t*)0x140377d1b = 0x0;
    *(uint8_t*)0x140377d1a = 0x1f;
    *(uint8_t*)0x140377d19 = 0xee;
    *(uint64_t*)0x140377d18 = v14759;

    // 0x141d0f8e4: mov dword ptr [rcx - 0x4c], 0x1000
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x10;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint32_t*)0x7fff001feebc = 0x1000;

    // 0x141d0f8ef: mov qword ptr [r12 + 0x40], rsi
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x7f;
    *(uint8_t*)0x7fff001fecc4 = 0xff;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x1f;
    *(uint8_t*)0x7fff001fecc1 = 0xee;
    *(uint64_t*)0x7fff001fecc0 = v14790;

    // 0x141d0f901: mov qword ptr [r12 + 0x48], rsi
    *(uint8_t*)0x7fff001feccf = t891;
    *(uint8_t*)0x7fff001fecce = t892;
    *(uint8_t*)0x7fff001feccd = t893;
    *(uint8_t*)0x7fff001feccc = t894;
    *(uint8_t*)0x7fff001feccb = t895;
    *(uint8_t*)0x7fff001fecca = t896;
    *(uint8_t*)0x7fff001fecc9 = t897;
    *(uint64_t*)0x7fff001fecc8 = v14805;

    // 0x141d0f906: mov qword ptr [r12 + 0x80], 0
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = 0x0;

    // 0x141d0f919: mov qword ptr [r12 + 0xa0], rsi
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x7f;
    *(uint8_t*)0x7fff001fed24 = 0xff;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x1f;
    *(uint8_t*)0x7fff001fed21 = 0xee;
    *(uint64_t*)0x7fff001fed20 = v14834;

    // 0x141d0f921: mov qword ptr [r12 + 0xe8], 0x1000
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x10;
    *(uint64_t*)0x7fff001fed68 = 0x1000;

    // 0x141d0f92d: mov qword ptr [r12 + 0xf0], 0x2000000
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x2;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = 0x2000000;

    // 0x141d0f946: mov qword ptr [r12 + 0xf8], rsi
    *(uint8_t*)0x7fff001fed7f = t898;
    *(uint8_t*)0x7fff001fed7e = t899;
    *(uint8_t*)0x7fff001fed7d = t900;
    *(uint8_t*)0x7fff001fed7c = t901;
    *(uint8_t*)0x7fff001fed7b = t902;
    *(uint8_t*)0x7fff001fed7a = t903;
    *(uint8_t*)0x7fff001fed79 = t904;
    *(uint64_t*)0x7fff001fed78 = v14871;

    // 0x141d0f952: mov qword ptr [r12 + 0x118], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x7f;
    *(uint8_t*)0x7fff001fed9c = 0xff;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x1f;
    *(uint8_t*)0x7fff001fed99 = 0xee;
    *(uint64_t*)0x7fff001fed98 = v14889;

    // 0x141d0f967: mov qword ptr [r12 + 0x148], rcx
    *(uint8_t*)0x7fff001fedcf = t905;
    *(uint8_t*)0x7fff001fedce = t906;
    *(uint8_t*)0x7fff001fedcd = t907;
    *(uint8_t*)0x7fff001fedcc = t908;
    *(uint8_t*)0x7fff001fedcb = t909;
    *(uint8_t*)0x7fff001fedca = t910;
    *(uint8_t*)0x7fff001fedc9 = t911;
    *(uint64_t*)0x7fff001fedc8 = v14910;

    // 0x14130e989: mov qword ptr [rax + 8], rdi
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x1;
    *(uint8_t*)0x7fff001fee4b = 0x40;
    *(uint8_t*)0x7fff001fee4a = 0x1b;
    *(uint8_t*)0x7fff001fee49 = 0x8;
    *(uint64_t*)0x7fff001fee48 = v14946;

    // 0x14130e98d: mov qword ptr [r12], rsi
    *(uint8_t*)0x7fff001fec87 = t912;
    *(uint8_t*)0x7fff001fec86 = t913;
    *(uint8_t*)0x7fff001fec85 = t914;
    *(uint8_t*)0x7fff001fec84 = t915;
    *(uint8_t*)0x7fff001fec83 = t916;
    *(uint8_t*)0x7fff001fec82 = t917;
    *(uint8_t*)0x7fff001fec81 = t918;
    *(uint64_t*)0x7fff001fec80 = v14944;

    // 0x14130e991: mov qword ptr [r12 + 0x168], rdx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x10;
    *(uint64_t*)0x7fff001fede8 = v14942;

    // 0x14045d394: call 0x14038d3d8
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x1;
    *(uint8_t*)0x7fff001fec7b = 0x40;
    *(uint8_t*)0x7fff001fec7a = 0x45;
    *(uint8_t*)0x7fff001fec79 = 0xd3;
    *(uint64_t*)0x7fff001fec78 = 0x14045d399;

    // 0x14045d3a1: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x45;
    *(uint8_t*)0x7fff001fee39 = 0xd3;
    *(uint64_t*)0x7fff001fee38 = 0x14045d3a5;

    // 0x1401b087e: push rsi
    *(uint8_t*)0x7fff001fee37 = 0x0;
    *(uint8_t*)0x7fff001fee36 = 0x0;
    *(uint8_t*)0x7fff001fee35 = 0x0;
    *(uint8_t*)0x7fff001fee34 = 0x0;
    *(uint8_t*)0x7fff001fee33 = 0x0;
    *(uint8_t*)0x7fff001fee32 = 0x0;
    *(uint8_t*)0x7fff001fee31 = 0x0;
    *(uint64_t*)0x7fff001fee30 = v15024;

    // 0x1401b087f: push rdi
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v15056;

    // 0x1401b0880: push rbx
    *(uint8_t*)0x7fff001fee27 = t919;
    *(uint8_t*)0x7fff001fee26 = t920;
    *(uint8_t*)0x7fff001fee25 = t921;
    *(uint8_t*)0x7fff001fee24 = t922;
    *(uint8_t*)0x7fff001fee23 = t923;
    *(uint8_t*)0x7fff001fee22 = t924;
    *(uint8_t*)0x7fff001fee21 = t925;
    *(uint64_t*)0x7fff001fee20 = v15054;

    // 0x1401b090a: call r9
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x1;
    *(uint8_t*)0x7fff001fedfb = 0x40;
    *(uint8_t*)0x7fff001fedfa = 0x1b;
    *(uint8_t*)0x7fff001fedf9 = 0x9;
    *(uint64_t*)0x7fff001fedf8 = 0x1401b090d;

    // 0x7ef24d32e412e4a8: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t926;
    *(uint8_t*)0x107df725c1f9f68a = t926;

    // 0x7ef24d32e412e4aa: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t927;
    *(uint8_t*)0x107df725c1f9f68a = t927;

    // 0x7ef24d32e412e4ac: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t928;
    *(uint8_t*)0x107df725c1f9f68a = t928;

    // 0x7ef24d32e412e4ae: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t929;
    *(uint8_t*)0x107df725c1f9f68a = t929;

    // 0x7ef24d32e412e4b0: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t930;
    *(uint8_t*)0x107df725c1f9f68a = t930;

    // 0x7ef24d32e412e4b2: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t931;
    *(uint8_t*)0x107df725c1f9f68a = t931;

    // 0x7ef24d32e412e4b4: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t932;
    *(uint8_t*)0x107df725c1f9f68a = t932;

    // 0x7ef24d32e412e4b6: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t933;
    *(uint8_t*)0x107df725c1f9f68a = t933;

    // 0x7ef24d32e412e4b8: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t934;
    *(uint8_t*)0x107df725c1f9f68a = t934;

    // 0x7ef24d32e412e4ba: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t935;
    *(uint8_t*)0x107df725c1f9f68a = t935;

    // 0x7ef24d32e412e4bc: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t936;
    *(uint8_t*)0x107df725c1f9f68a = t936;

    // 0x7ef24d32e412e4be: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t937;
    *(uint8_t*)0x107df725c1f9f68a = t937;

    // 0x7ef24d32e412e4c0: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t938;
    *(uint8_t*)0x107df725c1f9f68a = t938;

    // 0x7ef24d32e412e4c2: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t939;
    *(uint8_t*)0x107df725c1f9f68a = t939;

    // 0x7ef24d32e412e4c4: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t940;
    *(uint8_t*)0x107df725c1f9f68a = t940;

    // 0x7ef24d32e412e4c6: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t941;
    *(uint8_t*)0x107df725c1f9f68a = t941;

    // 0x7ef24d32e412e4c8: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t942;
    *(uint8_t*)0x107df725c1f9f68a = t942;

    // 0x7ef24d32e412e4ca: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t943;
    *(uint8_t*)0x107df725c1f9f68a = t943;

    // 0x7ef24d32e412e4cc: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t944;
    *(uint8_t*)0x107df725c1f9f68a = t944;

    // 0x7ef24d32e412e4ce: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t945;
    *(uint8_t*)0x107df725c1f9f68a = t945;

    // 0x7ef24d32e412e4d0: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t946;
    *(uint8_t*)0x107df725c1f9f68a = t946;

    // 0x7ef24d32e412e4d2: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t947;
    *(uint8_t*)0x107df725c1f9f68a = t947;

    // 0x7ef24d32e412e4d4: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t948;
    *(uint8_t*)0x107df725c1f9f68a = t948;

    // 0x7ef24d32e412e4d6: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t949;
    *(uint8_t*)0x107df725c1f9f68a = t949;

    // 0x7ef24d32e412e4d8: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t950;
    *(uint8_t*)0x107df725c1f9f68a = t950;

    // 0x7ef24d32e412e4da: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t951;
    *(uint8_t*)0x107df725c1f9f68a = t951;

    // 0x7ef24d32e412e4dc: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t952;
    *(uint8_t*)0x107df725c1f9f68a = t952;

    // 0x7ef24d32e412e4de: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t953;
    *(uint8_t*)0x107df725c1f9f68a = t953;

    // 0x7ef24d32e412e4e0: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t954;
    *(uint8_t*)0x107df725c1f9f68a = t954;

    // 0x7ef24d32e412e4e2: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t955;
    *(uint8_t*)0x107df725c1f9f68a = t955;

    // 0x7ef24d32e412e4e4: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t956;
    *(uint8_t*)0x107df725c1f9f68a = t956;

    // 0x7ef24d32e412e4e6: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t957;
    *(uint8_t*)0x107df725c1f9f68a = t957;

    // 0x7ef24d32e412e4e8: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t958;
    *(uint8_t*)0x107df725c1f9f68a = t958;

    // 0x7ef24d32e412e4ea: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t959;
    *(uint8_t*)0x107df725c1f9f68a = t959;

    // 0x7ef24d32e412e4ec: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t960;
    *(uint8_t*)0x107df725c1f9f68a = t960;

    // 0x7ef24d32e412e4ee: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t961;
    *(uint8_t*)0x107df725c1f9f68a = t961;

    // 0x7ef24d32e412e4f0: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t962;
    *(uint8_t*)0x107df725c1f9f68a = t962;

    // 0x7ef24d32e412e4f2: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t963;
    *(uint8_t*)0x107df725c1f9f68a = t963;

    // 0x7ef24d32e412e4f4: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t964;
    *(uint8_t*)0x107df725c1f9f68a = t964;

    // 0x7ef24d32e412e4f6: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t965;
    *(uint8_t*)0x107df725c1f9f68a = t965;

    // 0x7ef24d32e412e4f8: add byte ptr [rax], al
    *(uint8_t*)0x107df725c1f9f68a = t966;
    *(uint8_t*)0x107df725c1f9f68a = t966;
```
