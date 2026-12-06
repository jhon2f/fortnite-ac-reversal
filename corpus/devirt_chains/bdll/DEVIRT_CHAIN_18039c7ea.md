# Devirtualized pseudocode — chain bdll_18039c7ea

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x18039c7ea` |
| seed | `0xfb243123dd969eb4` |
| insns_emulated | `3856` |
| expected_insns | `1508` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xc7f87bacdd266d1c` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1462 |
| raw mem_writes | 5999 |
| stmts after lifting | 3107 |
| constant-only writes before fold | 1498 |
| constant-only writes after fold  | 1498 |
| byte-stores coalesced | 151 |
| stmts killed by DCE | 845 |
| CSE duplicate RHS avoided | 65 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.27 |

## Final register state (meta.final_regs)

```
   rax = 0xa1294f0500c780ab
   rcx = 0xe52e0093538d1f83
   rdx = 0x6622949a20000000
   r12 = 0xbf671988a5268800
   r13 = 0xafa5d7ab4882f1cb
   rsp = 0x7fff001fef88
   rip = 0xc7f87bacdd266d1e
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v2247), 0x0)
    t2 = (v2892 - v2888)
    t3 = (v2904 - v2835)
    t4 = (v2914 + v2906)
    t5 = (v2835 + v2888)
    t6 = (v2941 + v2937)
    t7 = concat(extract<63:8>(v3104), 0x0)
    t8 = concat(extract<63:8>(v2247), 0x1)
    t9 = zext<?>(v3239)
   t10 = concat(0x0, 0x0, 0x0, 0x0, 0x0, 0x0, 0x0, v3120)
   t11 = (v2896 - v3734)
   t12 = (v3749 + v3741)
   t13 = (v3734 + v2888)
   t14 = (v2888 - v4048)
   t15 = (v4092 + v4082)
   t16 = (v4099 - v4078)
   t17 = (v4115 + v4107)
   t18 = (v4127 + v4078)
   t19 = (v4181 + v4082)
   t20 = (v4188 - v4196)
   t21 = (v4208 + v4200)
   t22 = (v4220 - v4048)
   t23 = (v4222 - v4196)
   t24 = (v4230 + v4240)
   t25 = zext<?>(v4264)
   t26 = (v4269 ^ v4267)
   t27 = (v4271 * v4267)
   t28 = (v4282 >> 0x3c)
   t29 = (v4291 >> 0x20)
   t30 = (v4293 >> (zext<64>(extract<7:0>(v4284)) & 0x3f))
   t31 = (v4232 - v4240)
   t32 = (v4300 ^ v4278)
   t33 = (v4315 * v4267)
   t34 = (v4330 ^ v4328)
   t35 = (v4332 * v4328)
   t36 = (v4343 >> 0x3c)
   t37 = (v4352 >> 0x20)
   t38 = (v4354 >> (zext<64>(extract<7:0>(v4345)) & 0x3f))
   t39 = (v4361 ^ v4339)
   t40 = (v4379 ^ v4375)
   t41 = (v4381 * v4375)
   t42 = (v4392 >> 0x3c)
   t43 = (v4401 >> 0x20)
   t44 = (v4403 >> (zext<64>(extract<7:0>(v4394)) & 0x3f))
   t45 = (v4368 * v4328)
   t46 = (v4410 ^ v4388)
   t47 = (v4421 * v4375)
   t48 = (v4434 ^ v4432)
   t49 = (v4436 * v4432)
   t50 = (v4447 >> 0x3c)
   t51 = (v4456 >> 0x20)
   t52 = (v4458 >> (zext<64>(extract<7:0>(v4449)) & 0x3f))
   t53 = (v4465 ^ v4443)
   t54 = (v4472 * v4432)
   t55 = (v4479 ^ v4428)
   t56 = (v4490 ^ v4483)
   t57 = (v4501 ^ v4499)
   t58 = (v4503 * v4499)
   t59 = (v4514 >> 0x3c)
   t60 = (v4523 >> 0x20)
   t61 = (v4525 >> (zext<64>(extract<7:0>(v4516)) & 0x3f))
   t62 = (v4532 ^ v4510)
   t63 = (v4539 * v4499)
   t64 = (v4546 ^ v4428)
   t65 = (v4557 ^ v4550)
   t66 = (v4131 + v2782)
   t67 = (v4566 + 0xfffffffffffffe20)
   t68 = -(v4131)
   t69 = (v4326 ^ v4417)
   t70 = (v4621 + v4603)
   t71 = (v4559 | v4492)
   t72 = concat(0x0, ((v4643 == 1) ? 0x1 : 0x0))
   t73 = (v4377 ^ v4647)
   t74 = (v4649 * v4647)
   t75 = (v4660 >> 0x3c)
   t76 = (v4680 >> 0x20)
   t77 = (v4682 >> (zext<64>(extract<7:0>(v4662)) & 0x3f))
   t78 = (v4689 ^ v4656)
   t79 = (v4696 * v4647)
   t80 = (v4703 ^ v4428)
   t81 = concat(0x0, ((v4729 == 1) ? 0x1 : 0x0))
   t82 = zext<?>(v4733)
   t83 = (v4743 ^ v4741)
   t84 = (v4745 * v4741)
   t85 = (v4756 >> 0x3c)
   t86 = (v4765 >> 0x20)
   t87 = (v4767 >> (zext<64>(extract<7:0>(v4758)) & 0x3f))
   t88 = (v4774 ^ v4752)
   t89 = (v4781 * v4741)
   t90 = (v4788 ^ v4417)
   t91 = (v4799 ^ v4792)
   t92 = (v4810 ^ v4808)
   t93 = (v4823 * v4808)
   t94 = (v4834 >> 0x3c)
   t95 = (v4843 >> 0x20)
   t96 = (v4845 >> (zext<64>(extract<7:0>(v4836)) & 0x3f))
   t97 = (v4852 ^ v4830)
   t98 = (v4859 * v4808)
   t99 = (v4866 ^ v4417)
  t100 = (v4877 ^ v4870)
  t101 = (v4879 | v4801)
  t102 = concat(0x0, ((v4898 == 1) ? 0x1 : 0x0))
  t103 = (v4265 ^ v4902)
  t104 = (v4904 * v4902)
  t105 = (v4915 >> 0x3c)
  t106 = (v4924 >> 0x20)
  t107 = (v4926 >> (zext<64>(extract<7:0>(v4917)) & 0x3f))
  t108 = (v4933 ^ v4911)
  t109 = (v4940 * v4902)
  t110 = (v4947 ^ v4417)
  t111 = concat(0x0, ((v4966 == 1) ? 0x1 : 0x0))
  t112 = zext<?>(v4972)
  t113 = (v4986 ^ v4982)
  t114 = (v4988 * v4982)
  t115 = (v4999 >> 0x3c)
  t116 = (v5008 >> 0x20)
  t117 = (v5010 >> (zext<64>(extract<7:0>(v5001)) & 0x3f))
  t118 = zext<?>(v5024)
  t119 = (v5017 ^ v4995)
  t120 = (v5043 * v4982)
  t121 = (v5056 ^ v5054)
  t122 = (v5058 * v5054)
  t123 = (v5069 >> 0x3c)
  t124 = (v5078 >> 0x20)
  t125 = (v5080 >> (zext<64>(extract<7:0>(v5071)) & 0x3f))
  t126 = (v5087 ^ v5065)
  t127 = (v5094 * v5054)
  t128 = (v4623 * v5025)
  t129 = (v5131 - v5105)
  t130 = (v5050 ^ v5101)
  t131 = (v5152 ^ v5145)
  t132 = (v5167 ^ v5165)
  t133 = (v5169 * v5165)
  t134 = (v5180 >> 0x3c)
  t135 = (v5189 >> 0x20)
  t136 = (v5191 >> (zext<64>(extract<7:0>(v5182)) & 0x3f))
  t137 = (v5198 ^ v5176)
  t138 = (v5205 * v5165)
  t139 = (v5212 ^ v5101)
  t140 = (v5223 ^ v5216)
  t141 = (v5225 | v5154)
  t142 = concat(0x64764493511bb7, ((v5241 == 1) ? 0x1 : 0x0))
  t143 = (v5247 ^ v5245)
  t144 = (v5251 * v5245)
  t145 = (v5262 >> 0x3c)
  t146 = (v5271 >> 0x20)
  t147 = (v5273 >> (zext<64>(extract<7:0>(v5264)) & 0x3f))
  t148 = (v5280 ^ v5258)
  t149 = (v5310 * v5245)
  t150 = concat(0x0, (0x1 & ((v5241 == 1) ? 0x1 : 0x0)))
  t151 = (v5317 ^ v5101)
  t152 = concat(0x0, ((v5352 == 1) ? 0x1 : 0x0))
  t153 = (v5370 ^ v5368)
  t154 = (v5372 * v5368)
  t155 = (v5383 >> 0x3c)
  t156 = (v5392 >> 0x20)
  t157 = (v5394 >> (zext<64>(extract<7:0>(v5385)) & 0x3f))
  t158 = zext<?>(v5409)
  t159 = zext<?>(v5412)
  t160 = (v5401 ^ v5379)
  t161 = (v5431 * v5368)
  t162 = (v5438 ^ v5101)
  t163 = (v5141 + v5105)
  t164 = (v5468 - v5460)
  t165 = (v5478 + v5470)
  t166 = (v5480 * v5413)
  t167 = (v5488 + v5460)
  t168 = -(v5492)
  t169 = (v6299 - v5577)
  t170 = (v6309 + v6301)
  t171 = (v6311 + v6292)
  t172 = (v6301 - v6347)
  t173 = (v6390 + v6371)
  t174 = (v7389 + v7381)
  t175 = (v7399 + v2792)
  t176 = (v7401 + v5573)
  t177 = (v7409 + v6347)
  t178 = (v7435 + v7433)
  t179 = concat(0x0, ((v5230 == 0) ? 0x1 : 0x0))
  t180 = concat(0x0, (((v5230 == 0) ? 0x1 : 0x0) | ((v5159 == 0) ? 0x1 : 0x0)))
  t181 = concat(extract<63:8>(v7494), ((v5352 == 0) ? 0x1 : 0x0))
  t182 = concat(0x0, ((((v5230 == 0) ? 0x1 : 0x0) | ((v5159 == 0) ? 0x1 : 0x0)) | ((v5352 == 0) ? 0x1 : 0x0)))
  t183 = concat(0x0, (0x4 & ((((v5230 == 0) ? 0x1 : 0x0) | ((v5159 == 0) ? 0x1 : 0x0)) | ((v5352 == 0) ? 0x1 : 0x0))))
  t184 = (v7556 - v7554)
  t185 = zext<?>(v7576)
  t186 = (v7577 | v5558)
  t187 = (v7590 | v7597)
  t188 = (v7679 * v7613)
  t189 = (v7681 + v7554)
  t190 = zext<?>(v7792)
  t191 = zext<?>(v7797)
  t192 = zext<?>(v7805)
  t193 = zext<?>(v7808)
  t194 = (v7816 >> 0x1c)
  t195 = zext<?>(v7827)
  t196 = zext<?>(v7830)
  t197 = concat(0x0, (((~(v7858) & ~(v7862)) == 1) ? 0x1 : 0x0))
  t198 = zext<?>(v7866)
  t199 = zext<?>(v7875)
  t200 = (v7876 << 0x1c)
  t201 = (v7809 | v7886)
  t202 = (v7900 >> 0x38)
  t203 = concat(0x0, extract<7:0>(v7904))
  t204 = zext<?>(v7926)
  t205 = concat(extract<63:8>(v7831), (((~(v7936) & ~(v7940)) == 1) ? 0x1 : 0x0))
  t206 = concat(extract<63:8>(v7867), ((v7949 == 1) ? 0x1 : 0x0))
  t207 = concat(0x0, ((((~(v7858) & ~(v7862)) == 1) ? 0x1 : 0x0) & ((v7949 == 1) ? 0x1 : 0x0)))
  t208 = concat(0x0, (((((~(v7858) & ~(v7862)) == 1) ? 0x1 : 0x0) & ((v7949 == 1) ? 0x1 : 0x0)) | (((~(v7936) & ~(v7940)) == 1) ? 0x1 : 0x0)))
  t209 = concat(0x0, ((((((~(v7858) & ~(v7862)) == 1) ? 0x1 : 0x0) & ((v7949 == 1) ? 0x1 : 0x0)) | (((~(v7936) & ~(v7940)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v7904)))
  t210 = zext<?>(v7976)
  t211 = (v7977 << 0x38)
  t212 = (v7893 & v7986)
  t213 = (v7988 | v7979)
  t214 = (v8013 - v8015)
  t215 = (v8029 * v8015)
  t216 = (v8015 + v8025)
  t217 = (v8031 - v8025)
  t218 = (v8272 - v8279)
  t219 = (v8301 - v8279)
  t220 = (v8303 - v8297)
  t221 = (v8279 + v8323)
  t222 = -(v8323)
  t223 = zext<?>(v8384)
  t224 = zext<?>(v8392)
  t225 = zext<?>(v8401)
  t226 = zext<?>(v8406)
  t227 = (v8415 >> 0x1b)
  t228 = zext<?>(v8433)
  t229 = zext<?>(v8450)
  t230 = zext<?>(v8458)
  t231 = (v8466 >> 0x1c)
  t232 = zext<?>(v8493)
  t233 = concat(0x0, (((~(v8511) & ~(v8515)) == 1) ? 0x1 : 0x0))
  t234 = concat(0x0, (((~(v8528) & ~(v8532)) == 1) ? 0x1 : 0x0))
  t235 = zext<?>(v8536)
  t236 = zext<?>(v8547)
  t237 = zext<?>(v8555)
  t238 = zext<?>(v8564)
  t239 = zext<?>(v8573)
  t240 = (v8565 << 0x1c)
  t241 = (v8459 | v8581)
  t242 = (v8595 >> 0x37)
  t243 = zext<?>(v8613)
  t244 = (v8621 >> 0x38)
  t245 = concat(0x3b851, (((~(v8639) & ~(v8643)) == 1) ? 0x1 : 0x0))
  t246 = zext<?>(v8647)
  t247 = concat(extract<63:8>(v8648), ((v8661 == 1) ? 0x1 : 0x0))
  t248 = concat(0x0, ((((~(v8511) & ~(v8515)) == 1) ? 0x1 : 0x0) & ((v8661 == 1) ? 0x1 : 0x0)))
  t249 = concat(0x0, (((((~(v8511) & ~(v8515)) == 1) ? 0x1 : 0x0) & ((v8661 == 1) ? 0x1 : 0x0)) | (((~(v8639) & ~(v8643)) == 1) ? 0x1 : 0x0)))
  t250 = concat(extract<63:8>(v8548), (((~(v8681) & ~(v8685)) == 1) ? 0x1 : 0x0))
  t251 = zext<?>(v8689)
  t252 = zext<?>(v8698)
  t253 = concat(extract<63:8>(v8699), ((v8712 == 1) ? 0x1 : 0x0))
  t254 = concat(0x0, ((((~(v8528) & ~(v8532)) == 1) ? 0x1 : 0x0) & ((v8712 == 1) ? 0x1 : 0x0)))
  t255 = concat(0x0, (((((~(v8528) & ~(v8532)) == 1) ? 0x1 : 0x0) & ((v8712 == 1) ? 0x1 : 0x0)) | (((~(v8681) & ~(v8685)) == 1) ? 0x1 : 0x0)))
  t256 = concat(0x0, ((((((~(v8528) & ~(v8532)) == 1) ? 0x1 : 0x0) & ((v8712 == 1) ? 0x1 : 0x0)) | (((~(v8681) & ~(v8685)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v8613)))
  t257 = concat(0x0, (0xf3 + extract<7:0>(v8623)))
  t258 = concat(0x0, ((0xf3 + extract<7:0>(v8623)) + (((((~(v8511) & ~(v8515)) == 1) ? 0x1 : 0x0) & ((v8661 == 1) ? 0x1 : 0x0)) | (((~(v8639) & ~(v8643)) == 1) ? 0x1 : 0x0))))
  t259 = concat(0x0, (((0xf3 + extract<7:0>(v8623)) + (((((~(v8511) & ~(v8515)) == 1) ? 0x1 : 0x0) & ((v8661 == 1) ? 0x1 : 0x0)) | (((~(v8639) & ~(v8643)) == 1) ? 0x1 : 0x0))) - ((((((~(v8528) & ~(v8532)) == 1) ? 0x1 : 0x0) & ((v8712 == 1) ? 0x1 : 0x0)) | (((~(v8681) & ~(v8685)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v8613))))
  t260 = (v8588 & v8762)
  t261 = zext<?>(v8772)
  t262 = (v8773 << 0x38)
  t263 = (v8764 - v8782)
  t264 = (v8784 + v8775)
  t265 = (v8832 ^ v8382)
  t266 = (v8382 - v8834)
  t267 = (v8878 + v8834)
  t268 = (v8834 - v8782)
  t269 = (v8896 - v8884)
  t270 = (v8782 + v8916)
  t271 = -(v8916)
  t272 = (v8965 * v8973)
  t273 = concat(extract<63:8>(v8944), 0x0)
  t274 = (v9148 - v9150)
  t275 = (v9152 * v8973)
  t276 = (v9160 + v9150)
  t277 = (v9183 - v9185)
  t278 = (v9187 * v8973)
  t279 = (v9195 + v9185)
  t280 = (v9218 - v9220)
  t281 = (v9222 * v8973)
  t282 = (v9230 + v9220)
  t283 = (v9255 - v9253)
  t284 = (v9265 | v5413)
  t285 = (v9257 * v9267)
  t286 = (v9253 + v9274)
  t287 = -(v9286)
  t288 = (v9306 - v9302)
  t289 = (v9274 + v9302)
  t290 = (v9326 + v9322)
  t291 = -(v9334)
  t292 = (v9302 + v9286)
  t293 = (v9354 + v9322)
  t294 = zext<?>(v9389)
  t295 = extract<63:0>(v3239)
  t296 = -(v9392)
  t297 = extract<63:0>(v9389)
  t298 = -((v9404 + zext<?>(v9398)))
  t299 = (v9450 | v9443)
  t300 = (v9463 | v9452)
  t301 = (v9477 * v9396)
  t302 = extract<127:64>((zext<?>(v9477) * zext<?>(v9396)))
  t303 = (v9408 * v9484)
  t304 = (v9487 + v9491)
  t305 = (v9486 + v9392)
  t306 = ((v9495 + v9404) + zext<?>(v9505))
  t307 = (v9534 ^ v9530)
  t308 = (v9536 * v9530)
  t309 = (v9547 >> 0x3c)
  t310 = (v9556 >> 0x20)
  t311 = (v9558 >> (zext<64>(extract<7:0>(v9549)) & 0x3f))
  t312 = (v9532 ^ v9583)
  t313 = (v9585 * v9583)
  t314 = (v9596 >> 0x3c)
  t315 = (v9605 >> 0x20)
  t316 = (v9607 >> (zext<64>(extract<7:0>(v9598)) & 0x3f))
  t317 = zext<?>(v9621)
  t318 = zext<?>(v9629)
  t319 = zext<?>(v9634)
  t320 = zext<?>(v9642)
  t321 = zext<?>(v9647)
  t322 = concat(extract<63:8>(v9648), (extract<7:0>(v9647) ^ 0x91))
  t323 = concat(extract<63:8>(v9648), ((extract<7:0>(v9647) ^ 0x91) + 0x8d))
  t324 = (v9672 & 0xffffffffffffff00)
  t325 = zext<?>(v9693)
  t326 = (v9694 | v9674)
  t327 = (v9703 * v9696)
  t328 = (v9709 + v4603)
  t329 = (v9705 - v9670)
  t330 = (v9729 * v9739)
  t331 = (v9711 * v9739)
  t332 = (v9749 * v9739)
  t333 = (v9755 * v9739)
  t334 = zext<?>(v9791)
  t335 = (v9802 * v9267)
  t336 = -(v9810)
  t337 = (v9859 + v8813)
  t338 = (v9814 + v9855)
  t339 = (v9867 - v9855)
  t340 = (v9881 - v9855)
  t341 = (v9741 + v3104)
  t342 = (v9970 - v9962)
  t343 = (v9972 * v9267)
  t344 = (v9980 + v9962)
  t345 = (v9992 * v2888)
  t346 = (v9994 - v9984)
  t347 = (v10006 + v9998)
  t348 = (v9984 + v10018)
  t349 = -(v9984)
  t350 = (v10024 - v10018)
  t351 = (v10068 + v9674)
  t352 = (v10078 + v10032)
  t353 = (v10088 * v10070)
  t354 = (v10070 + v10032)
  t355 = (v10090 + v10032)
  t356 = (v10022 + v10110)
  t357 = (v10094 - v10110)
  t358 = (v10102 - v10110)
  t359 = (v10187 + v9745)
  t360 = -(v10189)
  t361 = (v10201 + v10193)
  t362 = (v10203 * v9267)
  t363 = (v9745 + v10211)
  t364 = (v10223 - v10215)
  t365 = (v10211 + v10189)
  t366 = (v10233 + v10241)
  t367 = (v10253 - v10245)
  t368 = (v10263 + v10245)
  t369 = (v10351 + v5442)
  t370 = (v10353 * v5413)
  t371 = (v10379 + v10361)
  t372 = (v10406 + v9757)
  t373 = (v10408 * v9267)
  t374 = (v9757 - v10416)
  t375 = (v10420 - v10430)
  t376 = (v10444 + v10434)
  t377 = (v10434 - v10454)
  t378 = (v10466 + v10458)
  t379 = (v10488 + v10480)
  t380 = (v9751 + v10367)
  t381 = (v10502 + v10416)
  t382 = (v10510 + v10442)
  t383 = (v10518 + v10454)
  t384 = (v10542 + v7494)
  t385 = (v10558 + v10550)
  t386 = zext<?>(v10644)
  t387 = (v10610 * v10785)
  t388 = (v10791 >> 0x20)
  t389 = (v10800 >> 0x3c)
  t390 = (v10793 >> (zext<64>(extract<7:0>(v10802)) & 0x3f))
  t391 = (v10809 ^ v10787)
  t392 = (v10816 * v10785)
  t393 = (v10823 ^ v10781)
  t394 = zext<?>(v10848)
  t395 = concat(extract<63:8>(v10849), (extract<7:0>(v10848) ^ 0x8b))
  t396 = zext<?>(v10860)
  t397 = (v10878 * v10827)
  t398 = (v10884 ^ v10880)
  t399 = zext<?>(v10903)
  t400 = zext<?>(v10915)
  t401 = (v10933 * v10827)
  t402 = (v10939 ^ v10935)
  t403 = (((v10968 | v10972) == 1) ? v10925 : v10958)
  t404 = (((~(v10978) & ~(v10982)) == 1) ? v10941 : v10974)
  t405 = zext<?>(v10988)
  t406 = (v10986 << (zext<64>((extract<7:0>(v10848) ^ 0x8b)) & 0x3f))
  t407 = (v10998 * v10827)
  t408 = (v11004 ^ v10781)
  t409 = (v11017 ^ v11000)
  t410 = (v11031 * v10827)
  t411 = (v11037 - v11033)
  t412 = extract<63:56>(v2059)
  t413 = extract<55:48>(v2059)
  t414 = extract<47:40>(v2059)
  t415 = extract<39:32>(v2059)
  t416 = extract<31:24>(v2059)
  t417 = extract<23:16>(v2059)
  t418 = extract<15:8>(v2059)
  t419 = extract<63:56>(v2050)
  t420 = extract<55:48>(v2050)
  t421 = extract<47:40>(v2050)
  t422 = extract<39:32>(v2050)
  t423 = extract<31:24>(v2050)
  t424 = extract<23:16>(v2050)
  t425 = extract<15:8>(v2050)
  t426 = extract<63:56>(v2056)
  t427 = extract<55:48>(v2056)
  t428 = extract<47:40>(v2056)
  t429 = extract<39:32>(v2056)
  t430 = extract<31:24>(v2056)
  t431 = extract<23:16>(v2056)
  t432 = extract<15:8>(v2056)
  t433 = extract<63:56>(v2048)
  t434 = extract<55:48>(v2048)
  t435 = extract<47:40>(v2048)
  t436 = extract<39:32>(v2048)
  t437 = extract<31:24>(v2048)
  t438 = extract<23:16>(v2048)
  t439 = extract<15:8>(v2048)
  t440 = extract<63:56>(v2049)
  t441 = extract<55:48>(v2049)
  t442 = extract<47:40>(v2049)
  t443 = extract<39:32>(v2049)
  t444 = extract<31:24>(v2049)
  t445 = extract<23:16>(v2049)
  t446 = extract<15:8>(v2049)
  t447 = extract<63:56>(v2055)
  t448 = extract<55:48>(v2055)
  t449 = extract<47:40>(v2055)
  t450 = extract<39:32>(v2055)
  t451 = extract<31:24>(v2055)
  t452 = extract<23:16>(v2055)
  t453 = extract<15:8>(v2055)
  t454 = extract<63:56>(v2054)
  t455 = extract<55:48>(v2054)
  t456 = extract<47:40>(v2054)
  t457 = extract<39:32>(v2054)
  t458 = extract<31:24>(v2054)
  t459 = extract<23:16>(v2054)
  t460 = extract<15:8>(v2054)
  t461 = extract<63:56>(v2051)
  t462 = extract<55:48>(v2051)
  t463 = extract<47:40>(v2051)
  t464 = extract<39:32>(v2051)
  t465 = extract<31:24>(v2051)
  t466 = extract<23:16>(v2051)
  t467 = extract<15:8>(v2051)
  t468 = extract<63:56>(v2247)
  t469 = extract<55:48>(v2247)
  t470 = extract<47:40>(v2247)
  t471 = extract<39:32>(v2247)
  t472 = extract<31:24>(v2247)
  t473 = extract<23:16>(v2247)
  t474 = extract<15:8>(v2247)
  t475 = extract<63:56>(v2058)
  t476 = extract<55:48>(v2058)
  t477 = extract<47:40>(v2058)
  t478 = extract<39:32>(v2058)
  t479 = extract<31:24>(v2058)
  t480 = extract<23:16>(v2058)
  t481 = extract<15:8>(v2058)
  t482 = extract<63:56>(v2053)
  t483 = extract<55:48>(v2053)
  t484 = extract<47:40>(v2053)
  t485 = extract<39:32>(v2053)
  t486 = extract<31:24>(v2053)
  t487 = extract<23:16>(v2053)
  t488 = extract<15:8>(v2053)
  t489 = extract<63:56>(v2057)
  t490 = extract<55:48>(v2057)
  t491 = extract<47:40>(v2057)
  t492 = extract<39:32>(v2057)
  t493 = extract<31:24>(v2057)
  t494 = extract<23:16>(v2057)
  t495 = extract<15:8>(v2057)
  t496 = extract<63:56>(v2805)
  t497 = extract<55:48>(v2805)
  t498 = extract<47:40>(v2805)
  t499 = extract<39:32>(v2805)
  t500 = extract<31:24>(v2805)
  t501 = extract<23:16>(v2805)
  t502 = extract<15:8>(v2805)
  t503 = extract<63:56>(v2818)
  t504 = extract<55:48>(v2818)
  t505 = extract<47:40>(v2818)
  t506 = extract<39:32>(v2818)
  t507 = extract<31:24>(v2818)
  t508 = extract<23:16>(v2818)
  t509 = extract<15:8>(v2818)
  t510 = extract<63:56>(v2957)
  t511 = extract<55:48>(v2957)
  t512 = extract<47:40>(v2957)
  t513 = extract<39:32>(v2957)
  t514 = extract<31:24>(v2957)
  t515 = extract<23:16>(v2957)
  t516 = extract<15:8>(v2957)
  t517 = extract<63:56>(v2972)
  t518 = extract<55:48>(v2972)
  t519 = extract<47:40>(v2972)
  t520 = extract<39:32>(v2972)
  t521 = extract<31:24>(v2972)
  t522 = extract<23:16>(v2972)
  t523 = extract<15:8>(v2972)
  t524 = extract<63:56>(v2985)
  t525 = extract<55:48>(v2985)
  t526 = extract<47:40>(v2985)
  t527 = extract<39:32>(v2985)
  t528 = extract<31:24>(v2985)
  t529 = extract<23:16>(v2985)
  t530 = extract<15:8>(v2985)
  t531 = extract<63:56>(v3000)
  t532 = extract<55:48>(v3000)
  t533 = extract<47:40>(v3000)
  t534 = extract<39:32>(v3000)
  t535 = extract<31:24>(v3000)
  t536 = extract<23:16>(v3000)
  t537 = extract<15:8>(v3000)
  t538 = extract<63:56>(v3013)
  t539 = extract<55:48>(v3013)
  t540 = extract<47:40>(v3013)
  t541 = extract<39:32>(v3013)
  t542 = extract<31:24>(v3013)
  t543 = extract<23:16>(v3013)
  t544 = extract<15:8>(v3013)
  t545 = extract<63:56>(v3039)
  t546 = extract<55:48>(v3039)
  t547 = extract<47:40>(v3039)
  t548 = extract<39:32>(v3039)
  t549 = extract<31:24>(v3039)
  t550 = extract<23:16>(v3039)
  t551 = extract<15:8>(v3039)
  t552 = extract<63:56>(v3052)
  t553 = extract<55:48>(v3052)
  t554 = extract<47:40>(v3052)
  t555 = extract<39:32>(v3052)
  t556 = extract<31:24>(v3052)
  t557 = extract<23:16>(v3052)
  t558 = extract<15:8>(v3052)
  t559 = extract<63:56>(v3104)
  t560 = extract<55:48>(v3104)
  t561 = extract<47:40>(v3104)
  t562 = extract<39:32>(v3104)
  t563 = extract<31:24>(v3104)
  t564 = extract<23:16>(v3104)
  t565 = extract<15:8>(v3104)
  t566 = extract<7:0>(v3104)
  t567 = concat(0x0, 0x0, 0x0, 0x0, 0x0, 0x0, 0x0, 0x0, 0x0, 0x0, 0x0, 0x0, 0x0, 0x0, 0x0, v3120)
  t568 = extract<63:56>(v2888)
  t569 = extract<55:48>(v2888)
  t570 = extract<47:40>(v2888)
  t571 = extract<39:32>(v2888)
  t572 = extract<31:24>(v2888)
  t573 = extract<23:16>(v2888)
  t574 = extract<15:8>(v2888)
  t575 = extract<63:56>(v4244)
  t576 = extract<55:48>(v4244)
  t577 = extract<47:40>(v4244)
  t578 = extract<39:32>(v4244)
  t579 = extract<31:24>(v4244)
  t580 = extract<23:16>(v4244)
  t581 = extract<15:8>(v4244)
  t582 = extract<7:0>(v4218)
  t583 = zext<?>(v4263)
  t584 = extract<63:56>(v4603)
  t585 = extract<55:48>(v4603)
  t586 = extract<47:40>(v4603)
  t587 = extract<39:32>(v4603)
  t588 = extract<31:24>(v4603)
  t589 = extract<23:16>(v4603)
  t590 = extract<15:8>(v4603)
  t591 = (v4707 - v4714)
  t592 = (extract<31:0>(v4731) & extract<31:0>(v4645))
  t593 = extract<63:56>(v4265)
  t594 = extract<55:48>(v4265)
  t595 = extract<47:40>(v4265)
  t596 = extract<39:32>(v4265)
  t597 = extract<31:24>(v4264)
  t598 = extract<23:16>(v4264)
  t599 = extract<15:8>(v4264)
  t600 = (v4951 - v4958)
  t601 = (extract<31:0>(v4970) & extract<31:0>(v4900))
  t602 = (v4972 | v4733)
  t603 = extract<63:56>(v5025)
  t604 = extract<55:48>(v5025)
  t605 = extract<47:40>(v5025)
  t606 = extract<39:32>(v5025)
  t607 = extract<31:24>(v5024)
  t608 = extract<23:16>(v5024)
  t609 = extract<15:8>(v5024)
  t610 = (v5330 - v5337)
  t611 = ((v5352 == 0) ? 0x1 : 0x0)
  t612 = (0x1 & ((v5241 == 1) ? 0x1 : 0x0))
  t613 = zext<?>(v5408)
  t614 = (extract<31:0>(v5362) & v5409)
  t615 = extract<63:56>(v5413)
  t616 = extract<55:48>(v5413)
  t617 = extract<47:40>(v5413)
  t618 = extract<39:32>(v5413)
  t619 = extract<31:24>(v5412)
  t620 = extract<23:16>(v5412)
  t621 = extract<15:8>(v5412)
  t622 = extract<63:56>(v5442)
  t623 = extract<55:48>(v5442)
  t624 = extract<47:40>(v5442)
  t625 = extract<39:32>(v5442)
  t626 = extract<31:24>(v5442)
  t627 = extract<23:16>(v5442)
  t628 = extract<15:8>(v5442)
  t629 = extract<63:56>(v5492)
  t630 = extract<55:48>(v5492)
  t631 = extract<47:40>(v5492)
  t632 = extract<39:32>(v5492)
  t633 = extract<31:24>(v5492)
  t634 = extract<23:16>(v5492)
  t635 = extract<15:8>(v5492)
  t636 = extract<63:56>(v5539)
  t637 = extract<55:48>(v5539)
  t638 = extract<47:40>(v5539)
  t639 = extract<39:32>(v5539)
  t640 = extract<31:24>(v5539)
  t641 = extract<23:16>(v5539)
  t642 = extract<15:8>(v5539)
  t643 = extract<63:56>(v5573)
  t644 = extract<55:48>(v5573)
  t645 = extract<47:40>(v5573)
  t646 = extract<39:32>(v5573)
  t647 = extract<31:24>(v5573)
  t648 = extract<23:16>(v5573)
  t649 = extract<15:8>(v5573)
  t650 = extract<63:56>(v6347)
  t651 = extract<55:48>(v6347)
  t652 = extract<47:40>(v6347)
  t653 = extract<39:32>(v6347)
  t654 = extract<31:24>(v6347)
  t655 = extract<23:16>(v6347)
  t656 = extract<15:8>(v6347)
  t657 = extract<63:56>(v6371)
  t658 = extract<55:48>(v6371)
  t659 = extract<47:40>(v6371)
  t660 = extract<39:32>(v6371)
  t661 = extract<31:24>(v6371)
  t662 = extract<23:16>(v6371)
  t663 = extract<15:8>(v6371)
  t664 = extract<63:56>(v7494)
  t665 = extract<55:48>(v7494)
  t666 = extract<47:40>(v7494)
  t667 = extract<39:32>(v7494)
  t668 = extract<31:24>(v7494)
  t669 = extract<23:16>(v7494)
  t670 = extract<15:8>(v7494)
  t671 = (0x4 & ((((v5230 == 0) ? 0x1 : 0x0) | ((v5159 == 0) ? 0x1 : 0x0)) | ((v5352 == 0) ? 0x1 : 0x0)))
  t672 = zext<?>(v7575)
  t673 = extract<63:56>(v7577)
  t674 = extract<55:48>(v7577)
  t675 = extract<47:40>(v7577)
  t676 = extract<39:32>(v7577)
  t677 = extract<31:24>(v7576)
  t678 = extract<23:16>(v7576)
  t679 = extract<15:8>(v7576)
  t680 = extract<63:56>(v7606)
  t681 = extract<55:48>(v7606)
  t682 = extract<47:40>(v7606)
  t683 = extract<39:32>(v7606)
  t684 = extract<31:24>(v7606)
  t685 = extract<23:16>(v7606)
  t686 = extract<15:8>(v7606)
  t687 = extract<63:56>(v7685)
  t688 = extract<55:48>(v7685)
  t689 = extract<47:40>(v7685)
  t690 = extract<39:32>(v7685)
  t691 = extract<31:24>(v7685)
  t692 = extract<23:16>(v7685)
  t693 = extract<15:8>(v7685)
  t694 = extract<31:0>(v7790)
  t695 = (v7792 & 0xfffffff)
  t696 = extract<31:0>((v7782 + v7790))
  t697 = (v7805 & 0xfffffff)
  t698 = extract<31:0>(v7820)
  t699 = (v7827 & 0xfffffff)
  t700 = (v7797 - v7808)
  t701 = extract<31:0>(v7864)
  t702 = (extract<31:0>(v7820) + v7866)
  t703 = (v7875 & 0xfffffff)
  t704 = (v7830 - v7926)
  t705 = (v7866 & 0xfffffff)
  t706 = ((((((~(v7858) & ~(v7862)) == 1) ? 0x1 : 0x0) & ((v7949 == 1) ? 0x1 : 0x0)) | (((~(v7936) & ~(v7940)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v7904))
  t707 = zext<?>(v7975)
  t708 = extract<63:56>(v7995)
  t709 = extract<55:48>(v7995)
  t710 = extract<47:40>(v7995)
  t711 = extract<39:32>(v7995)
  t712 = extract<31:24>(v7995)
  t713 = extract<23:16>(v7995)
  t714 = extract<15:8>(v7995)
  t715 = extract<63:56>(v8055)
  t716 = extract<55:48>(v8055)
  t717 = extract<47:40>(v8055)
  t718 = extract<39:32>(v8055)
  t719 = extract<31:24>(v8055)
  t720 = extract<23:16>(v8055)
  t721 = extract<15:8>(v8055)
  t722 = (0xb8c7b48f & extract<31:0>(v8382))
  t723 = (v8384 + v8384)
  t724 = extract<31:0>((v8372 + v8382))
  t725 = (v8401 - v8392)
  t726 = (extract<31:0>(v8417) & 0x6770a2f7)
  t727 = (v8401 & 0xfffffff)
  t728 = (v8406 & 0xfffffff)
  t729 = (0x33b8517b + extract<31:0>(v8468))
  t730 = (0x8c7b48f - v8450)
  t731 = (v8458 - v8450)
  t732 = (v8493 + extract<31:0>(v8517))
  t733 = (v8536 & 0xfffffff)
  t734 = (v8536 - v8433)
  t735 = (v8555 - extract<31:0>(v8534))
  t736 = (0xfffffff & v8564)
  t737 = (extract<31:0>(v8597) & 0x1e6)
  t738 = (0x3b8517b - v8547)
  t739 = (extract<31:0>(v8468) + extract<31:0>(v8517))
  t740 = (v8647 & 0xfffffff)
  t741 = (v8573 - v8547)
  t742 = (v8433 + extract<31:0>(v8534))
  t743 = -(v8689)
  t744 = (v8698 & 0xfffffff)
  t745 = (((0xf3 + extract<7:0>(v8623)) + (((((~(v8511) & ~(v8515)) == 1) ? 0x1 : 0x0) & ((v8661 == 1) ? 0x1 : 0x0)) | (((~(v8639) & ~(v8643)) == 1) ? 0x1 : 0x0))) - ((((((~(v8528) & ~(v8532)) == 1) ? 0x1 : 0x0) & ((v8712 == 1) ? 0x1 : 0x0)) | (((~(v8681) & ~(v8685)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v8613)))
  t746 = zext<?>(v8771)
  t747 = extract<63:56>(v9015)
  t748 = extract<55:48>(v9015)
  t749 = extract<47:40>(v9015)
  t750 = extract<39:32>(v9015)
  t751 = extract<31:24>(v9015)
  t752 = extract<23:16>(v9015)
  t753 = extract<15:8>(v9015)
  t754 = extract<63:56>(v9028)
  t755 = extract<55:48>(v9028)
  t756 = extract<47:40>(v9028)
  t757 = extract<39:32>(v9028)
  t758 = extract<31:24>(v9028)
  t759 = extract<23:16>(v9028)
  t760 = extract<15:8>(v9028)
  t761 = extract<63:56>(v9041)
  t762 = extract<55:48>(v9041)
  t763 = extract<47:40>(v9041)
  t764 = extract<39:32>(v9041)
  t765 = extract<31:24>(v9041)
  t766 = extract<23:16>(v9041)
  t767 = extract<15:8>(v9041)
  t768 = extract<63:56>(v8353)
  t769 = extract<55:48>(v8353)
  t770 = extract<47:40>(v8353)
  t771 = extract<39:32>(v8353)
  t772 = extract<31:24>(v8353)
  t773 = extract<23:16>(v8353)
  t774 = extract<15:8>(v8353)
  t775 = extract<63:56>(v8944)
  t776 = extract<55:48>(v8944)
  t777 = extract<47:40>(v8944)
  t778 = extract<39:32>(v8944)
  t779 = extract<31:24>(v8944)
  t780 = extract<23:16>(v8944)
  t781 = extract<15:8>(v8944)
  t782 = extract<63:56>(v8888)
  t783 = extract<55:48>(v8888)
  t784 = extract<47:40>(v8888)
  t785 = extract<39:32>(v8888)
  t786 = extract<31:24>(v8888)
  t787 = extract<23:16>(v8888)
  t788 = extract<15:8>(v8888)
  t789 = extract<63:56>(v8979)
  t790 = extract<55:48>(v8979)
  t791 = extract<47:40>(v8979)
  t792 = extract<39:32>(v8979)
  t793 = extract<31:24>(v8979)
  t794 = extract<23:16>(v8979)
  t795 = extract<15:8>(v8979)
  t796 = extract<63:56>(v9164)
  t797 = extract<55:48>(v9164)
  t798 = extract<47:40>(v9164)
  t799 = extract<39:32>(v9164)
  t800 = extract<31:24>(v9164)
  t801 = extract<23:16>(v9164)
  t802 = extract<15:8>(v9164)
  t803 = extract<63:56>(v9199)
  t804 = extract<55:48>(v9199)
  t805 = extract<47:40>(v9199)
  t806 = extract<39:32>(v9199)
  t807 = extract<31:24>(v9199)
  t808 = extract<23:16>(v9199)
  t809 = extract<15:8>(v9199)
  t810 = extract<63:56>(v9234)
  t811 = extract<55:48>(v9234)
  t812 = extract<47:40>(v9234)
  t813 = extract<39:32>(v9234)
  t814 = extract<31:24>(v9234)
  t815 = extract<23:16>(v9234)
  t816 = extract<15:8>(v9234)
  t817 = extract<63:56>(v9370)
  t818 = extract<55:48>(v9370)
  t819 = extract<47:40>(v9370)
  t820 = extract<39:32>(v9370)
  t821 = extract<31:24>(v9370)
  t822 = extract<23:16>(v9370)
  t823 = extract<15:8>(v9370)
  t824 = concat(extract<31:0>((v3239 >> 0x60)), extract<31:0>((v3239 >> 0x40)), extract<31:0>((v3239 >> 0x60)), extract<31:0>((v3239 >> 0x40)))
  t825 = extract<63:56>(v9503)
  t826 = extract<55:48>(v9503)
  t827 = extract<47:40>(v9503)
  t828 = extract<39:32>(v9503)
  t829 = extract<31:24>(v9503)
  t830 = extract<23:16>(v9503)
  t831 = extract<15:8>(v9503)
  t832 = extract<63:56>(v9511)
  t833 = extract<55:48>(v9511)
  t834 = extract<47:40>(v9511)
  t835 = extract<39:32>(v9511)
  t836 = extract<31:24>(v9511)
  t837 = extract<23:16>(v9511)
  t838 = extract<15:8>(v9511)
  t839 = (extract<31:0>(v9543) ^ extract<31:0>(v9565))
  t840 = (0x51a8a393 * v9621)
  t841 = (extract<31:0>(v9592) ^ extract<31:0>(v9614))
  t842 = (0x69b96aa7 * v9634)
  t843 = (v9642 ^ v9629)
  t844 = extract<63:56>(v9674)
  t845 = extract<55:48>(v9674)
  t846 = extract<47:40>(v9674)
  t847 = extract<39:32>(v9674)
  t848 = extract<31:24>(v9674)
  t849 = extract<23:16>(v9674)
  t850 = extract<15:8>(v9674)
  t851 = ((extract<7:0>(v9647) ^ 0x91) + 0x8d)
  t852 = zext<?>(v9692)
  t853 = extract<31:0>(v9737)
  t854 = extract<63:56>(v9941)
  t855 = extract<55:48>(v9941)
  t856 = extract<47:40>(v9941)
  t857 = extract<39:32>(v9941)
  t858 = extract<31:24>(v9941)
  t859 = extract<23:16>(v9941)
  t860 = extract<15:8>(v9941)
  t861 = extract<63:56>(v10166)
  t862 = extract<55:48>(v10166)
  t863 = extract<47:40>(v10166)
  t864 = extract<39:32>(v10166)
  t865 = extract<31:24>(v10166)
  t866 = extract<23:16>(v10166)
  t867 = extract<15:8>(v10166)
  t868 = extract<63:56>(v10277)
  t869 = extract<55:48>(v10277)
  t870 = extract<47:40>(v10277)
  t871 = extract<39:32>(v10277)
  t872 = extract<31:24>(v10277)
  t873 = extract<23:16>(v10277)
  t874 = extract<15:8>(v10277)
  t875 = extract<63:56>(v10387)
  t876 = extract<55:48>(v10387)
  t877 = extract<47:40>(v10387)
  t878 = extract<39:32>(v10387)
  t879 = extract<31:24>(v10387)
  t880 = extract<23:16>(v10387)
  t881 = extract<15:8>(v10387)
  t882 = concat(v9573, v9574, v9575, v9576, v9577, v9578, v9579, v9580, v9520, v9521, v9522, v9523, v9524, v9525, v9526, v9527)
  t883 = extract<63:56>(v10616)
  t884 = extract<55:48>(v10616)
  t885 = extract<47:40>(v10616)
  t886 = extract<39:32>(v10616)
  t887 = extract<31:24>(v10616)
  t888 = extract<23:16>(v10616)
  t889 = extract<15:8>(v10616)
  t890 = extract<63:56>(v10620)
  t891 = extract<55:48>(v10620)
  t892 = extract<47:40>(v10620)
  t893 = extract<39:32>(v10620)
  t894 = extract<31:24>(v10620)
  t895 = extract<23:16>(v10620)
  t896 = extract<15:8>(v10620)
  t897 = extract<63:56>(v10640)
  t898 = extract<55:48>(v10640)
  t899 = extract<47:40>(v10640)
  t900 = extract<39:32>(v10640)
  t901 = extract<31:24>(v10640)
  t902 = extract<23:16>(v10640)
  t903 = extract<15:8>(v10640)
  t904 = extract<63:56>(v10630)
  t905 = extract<55:48>(v10630)
  t906 = extract<47:40>(v10630)
  t907 = extract<39:32>(v10630)
  t908 = extract<31:24>(v10630)
  t909 = extract<23:16>(v10630)
  t910 = extract<15:8>(v10630)
  t911 = extract<63:56>(v10636)
  t912 = extract<55:48>(v10636)
  t913 = extract<47:40>(v10636)
  t914 = extract<39:32>(v10636)
  t915 = extract<31:24>(v10636)
  t916 = extract<23:16>(v10636)
  t917 = extract<15:8>(v10636)
  t918 = extract<63:56>(v10594)
  t919 = extract<55:48>(v10594)
  t920 = extract<47:40>(v10594)
  t921 = extract<39:32>(v10594)
  t922 = extract<31:24>(v10594)
  t923 = extract<23:16>(v10594)
  t924 = extract<15:8>(v10594)
  t925 = extract<63:56>(v10651)
  t926 = extract<55:48>(v10651)
  t927 = extract<47:40>(v10651)
  t928 = extract<39:32>(v10651)
  t929 = extract<31:24>(v10651)
  t930 = extract<23:16>(v10651)
  t931 = extract<15:8>(v10651)
  t932 = extract<63:56>(v10628)
  t933 = extract<55:48>(v10628)
  t934 = extract<47:40>(v10628)
  t935 = extract<39:32>(v10628)
  t936 = extract<31:24>(v10628)
  t937 = extract<23:16>(v10628)
  t938 = extract<15:8>(v10628)
  t939 = (extract<31:0>(v10827) * 0xffffffeb)
  t940 = extract<31:0>(v10853)
  t941 = extract<31:0>(v10886)
  t942 = -(v10925)
  t943 = -(v10950)
  t944 = extract<63:56>(v10781)
  t945 = extract<55:48>(v10781)
  t946 = extract<47:40>(v10781)
  t947 = extract<39:32>(v10781)
  t948 = extract<31:24>(v10781)
  t949 = extract<23:16>(v10781)
  t950 = extract<15:8>(v10781)
  t951 = extract<7:0>(v11033)
  t952 = (0x2 * extract<7:0>(v11033))
  t953 = (0x3 * extract<7:0>(v11033))
  t954 = (0x4 * extract<7:0>(v11033))
  t955 = (0x5 * extract<7:0>(v11033))
  t956 = (0x6 * extract<7:0>(v11033))
  t957 = (0x7 * extract<7:0>(v11033))
  t958 = (0x8 * extract<7:0>(v11033))
  t959 = (0x9 * extract<7:0>(v11033))
  t960 = (0xa * extract<7:0>(v11033))
  t961 = (0xb * extract<7:0>(v11033))
  t962 = (0xc * extract<7:0>(v11033))
  t963 = (0xd * extract<7:0>(v11033))
  t964 = (0xe * extract<7:0>(v11033))
  t965 = (0xf * extract<7:0>(v11033))
  t966 = (0x10 * extract<7:0>(v11033))
  t967 = (0x11 * extract<7:0>(v11033))
  t968 = (0x12 * extract<7:0>(v11033))
  t969 = (0x13 * extract<7:0>(v11033))
  t970 = (0x14 * extract<7:0>(v11033))
  t971 = (0x15 * extract<7:0>(v11033))
  t972 = (0x16 * extract<7:0>(v11033))
  t973 = (0x17 * extract<7:0>(v11033))
  t974 = (0x18 * extract<7:0>(v11033))
  t975 = (0x19 * extract<7:0>(v11033))
  t976 = (0x1a * extract<7:0>(v11033))
  t977 = (0x1b * extract<7:0>(v11033))
  t978 = (0x1c * extract<7:0>(v11033))
  t979 = (0x1d * extract<7:0>(v11033))
  t980 = (0x1e * extract<7:0>(v11033))
  t981 = (0x1f * extract<7:0>(v11033))
  t982 = (0x20 * extract<7:0>(v11033))
  t983 = (0x21 * extract<7:0>(v11033))
  t984 = (0x22 * extract<7:0>(v11033))
  t985 = (0x23 * extract<7:0>(v11033))
  t986 = (0x24 * extract<7:0>(v11033))
  t987 = (0x25 * extract<7:0>(v11033))
  t988 = (0x26 * extract<7:0>(v11033))
  t989 = (0x27 * extract<7:0>(v11033))
  t990 = (0x28 * extract<7:0>(v11033))
  t991 = (0x29 * extract<7:0>(v11033))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180a3e332: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x181489ff2: mov rbp, rsp
    rbp = v2770;

    // 0x181489ffc: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x18148a007: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x18148a010: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x18148a019: mov r11, qword ptr [r12 + 0x198]
    r11 = v2731;

    // 0x18148a03b: setb bl
    rbx = t1;

    // 0x18148a057: mov r13, qword ptr [r12 + 0xb8]
    r13 = v2054;

    // 0x18148a066: mov rdx, rdi
    rdx = v2890;

    // 0x18148a069: mov r9, rdi
    r9 = v2890;

    // 0x18148a06c: sub rdx, r13
    rdx = t2;

    // 0x18148a06f: mov rdi, rdx
    rdi = v2896;

    // 0x18148a072: sub rdi, rsi
    rdi = t3;

    // 0x18148a07f: add r8, rdi
    r8 = t4;

    // 0x18148a082: mov rdi, qword ptr [r12 + 0x50]
    rdi = v2234;

    // 0x18148a08e: imul r8, rax
    r8 = v2916;

    // 0x18148a092: add rsi, r13
    rsi = t5;

    // 0x18148a095: add rsi, r8
    rsi = t6;

    // 0x18148a098: mov rax, qword ptr [r12 + 0x78]
    rax = v2048;

    // 0x18148a0aa: mov rax, qword ptr [r12 + 0x80]
    rax = v2049;

    // 0x18148a0b9: mov rax, qword ptr [r12 + 0xa0]
    rax = v2055;

    // 0x18148a0c8: mov rax, qword ptr [r12 + 0xc0]
    rax = v2398;

    // 0x18148a0d0: mov rdi, qword ptr [r12 + 0xc8]
    rdi = v2051;

    // 0x18148a0df: mov rdi, qword ptr [r12 + 0xf0]
    rdi = v2247;

    // 0x18148a0fd: mov rdi, qword ptr [r12 + 0x120]
    rdi = v2058;

    // 0x18148a10c: mov rdi, qword ptr [r12 + 0x138]
    rdi = v2053;

    // 0x18148a139: mov r14, qword ptr [r12 + 0x170]
    r14 = v2411;

    // 0x18148a148: mov rcx, qword ptr [r12 + 0x178]
    rcx = v2057;

    // 0x18148a171: mov rsi, r9
    rsi = v2894;

    // 0x18148a177: mov rdi, rsi
    rdi = v3134;

    // 0x18148a197: setb cl
    rcx = t7;

    // 0x18148a1b5: or bl, r10b
    rbx = t8;

    // 0x18148a1bb: imul r9, rdi
    r9 = v3154;

    // 0x18148a1cf: movdqu xmm0, xmmword ptr [r9 + r8]
    zmm0 = t9;

    // 0x18148a1e2: mov r9, rsi
    r9 = v3134;

    // 0x18148a1f5: imul r10, rdi
    r10 = v3263;

    // 0x18148a209: mov r8, qword ptr [r9 + r8]
    r8 = t10;

    // 0x18148a221: mov r9, rsi
    r9 = v3134;

    // 0x18148a234: imul r10, rdi
    r10 = v3327;

    // 0x18148a248: mov r8, qword ptr [r9 + r8]
    r8 = t10;

    // 0x18148a260: mov r9, rsi
    r9 = v3134;

    // 0x18148a273: imul r10, rdi
    r10 = v3391;

    // 0x18148a287: mov r8, qword ptr [r9 + r8]
    r8 = t10;

    // 0x18148a29f: mov r9, rsi
    r9 = v3134;

    // 0x18148a2b2: imul r10, rdi
    r10 = v3455;

    // 0x18148a2c6: mov r8, qword ptr [r9 + r8]
    r8 = t10;

    // 0x18148a2de: mov r9, rsi
    r9 = v3134;

    // 0x18148a2f1: imul r10, rdi
    r10 = v3519;

    // 0x18148a305: mov r8, qword ptr [r9 + r8]
    r8 = t10;

    // 0x18148a31d: mov r9, rsi
    r9 = v3134;

    // 0x18148a330: imul r10, rdi
    r10 = v3583;

    // 0x18148a344: mov rdi, qword ptr [rdi + r8]
    rdi = t10;

    // 0x18148a381: mov rdi, rsi
    rdi = v3134;

    // 0x18148a394: or cl, r15b
    rcx = t7;

    // 0x18148a3a1: add r8, r9
    r8 = v3701;

    // 0x18148a3c6: sub rdx, r8
    rdx = t11;

    // 0x18148a3d3: add r9, rdx
    r9 = t12;

    // 0x18148a3de: add r8, r13
    r8 = t13;

    // 0x18148a3e1: add r8, r9
    r8 = v3774;

    // 0x18148a3ff: mov r9, rsi
    r9 = v3134;

    // 0x18148a419: add r8, r10
    r8 = v3827;

    // 0x18148a437: mov r9, rsi
    r9 = v3134;

    // 0x18148a451: add r8, r10
    r8 = v3885;

    // 0x18148a46f: mov r8, rsi
    r8 = v3134;

    // 0x18148a489: add rdx, r9
    rdx = v3943;

    // 0x18148a4c5: add rcx, r8
    rcx = v4010;

    // 0x18148a4d9: mov r8, rax
    r8 = v2998;

    // 0x18148a4f6: mov rax, qword ptr [rbp - 0x18]
    rax = v2875;

    // 0x18148a4fa: imul r9, rax
    r9 = v4068;

    // 0x18148a4fe: sub r13, rbx
    r13 = t14;

    // 0x18148a50e: add r10, r13
    r10 = t15;

    // 0x18148a511: sub r10, r9
    r10 = t16;

    // 0x18148a51e: add rsi, r10
    rsi = t17;

    // 0x18148a521: mov rdx, qword ptr [rbp - 0x78]
    rdx = v3195;

    // 0x18148a525: imul rsi, rdx
    rsi = v4117;

    // 0x18148a529: add rsi, r9
    rsi = t18;

    // 0x18148a536: mov rcx, r11
    rcx = v2831;

    // 0x18148a55d: add r8, r13
    r8 = t19;

    // 0x18148a560: imul r11, rax
    r11 = v4171;

    // 0x18148a564: sub r8, r11
    r8 = t20;

    // 0x18148a571: add rdi, r8
    rdi = t21;

    // 0x18148a574: mov r14, qword ptr [rbp - 0x98]
    r14 = v3104;

    // 0x18148a57b: mov r8, r14
    r8 = v4218;

    // 0x18148a57e: sub r8, rbx
    r8 = t22;

    // 0x18148a585: sub r8, r11
    r8 = t23;

    // 0x18148a588: imul rdi, rdx
    rdi = v4210;

    // 0x18148a58c: add rax, rdi
    rax = t24;

    // 0x18148a593: movzx r10d, r14b
    r10 = t25;

    // 0x18148a5a1: mov r11, r10
    r11 = v4265;

    // 0x18148a5a4: xor r11, r9
    r11 = t26;

    // 0x18148a5a7: imul r11, r9
    r11 = t27;

    // 0x18148a5ab: mov rcx, r11
    rcx = v4278;

    // 0x18148a5ae: shr rcx, 0x3c
    rcx = t28;

    // 0x18148a5b2: mov rbx, r11
    rbx = v4278;

    // 0x18148a5b5: shr rbx, 0x20
    rbx = t29;

    // 0x18148a5b9: shr rbx, cl
    rbx = t30;

    // 0x18148a5bc: sub r8, rdi
    r8 = t31;

    // 0x18148a5bf: xor rbx, r11
    rbx = t32;

    // 0x18148a5c2: imul rbx, r9
    rbx = t33;

    // 0x18148a5c6: mov rax, rbx
    rax = v4322;

    // 0x18148a5d3: mov r9, r10
    r9 = v4265;

    // 0x18148a5d6: xor r9, rdi
    r9 = t34;

    // 0x18148a5d9: imul r9, rdi
    r9 = t35;

    // 0x18148a5dd: mov rcx, r9
    rcx = v4339;

    // 0x18148a5e0: shr rcx, 0x3c
    rcx = t36;

    // 0x18148a5e4: mov r13, r9
    r13 = v4339;

    // 0x18148a5e7: shr r13, 0x20
    r13 = t37;

    // 0x18148a5eb: shr r13, cl
    r13 = t38;

    // 0x18148a5ee: xor r13, r9
    r13 = t39;

    // 0x18148a5fb: mov rdx, qword ptr [rbp - 0x28]
    rdx = v2805;

    // 0x18148a5ff: mov rbx, rdx
    rbx = v4377;

    // 0x18148a602: xor rbx, r11
    rbx = t40;

    // 0x18148a605: imul rbx, r11
    rbx = t41;

    // 0x18148a609: mov rcx, rbx
    rcx = v4388;

    // 0x18148a60c: shr rcx, 0x3c
    rcx = t42;

    // 0x18148a610: mov r9, rbx
    r9 = v4388;

    // 0x18148a613: shr r9, 0x20
    r9 = t43;

    // 0x18148a617: shr r9, cl
    r9 = t44;

    // 0x18148a61a: imul r13, rdi
    r13 = t45;

    // 0x18148a61e: xor r9, rbx
    r9 = t46;

    // 0x18148a621: imul r9, r11
    r9 = t47;

    // 0x18148a62f: mov r11, rdx
    r11 = v4377;

    // 0x18148a632: xor r11, rdi
    r11 = t48;

    // 0x18148a635: imul r11, rdi
    r11 = t49;

    // 0x18148a639: mov rcx, r11
    rcx = v4443;

    // 0x18148a63c: shr rcx, 0x3c
    rcx = t50;

    // 0x18148a640: mov rbx, r11
    rbx = v4443;

    // 0x18148a643: shr rbx, 0x20
    rbx = t51;

    // 0x18148a647: shr rbx, cl
    rbx = t52;

    // 0x18148a64a: xor rbx, r11
    rbx = t53;

    // 0x18148a64d: imul rbx, rdi
    rbx = t54;

    // 0x18148a651: xor rbx, r9
    rbx = t55;

    // 0x18148a65e: xor r11, rbx
    r11 = t56;

    // 0x18148a66b: mov rbx, rdx
    rbx = v4377;

    // 0x18148a66e: xor rbx, rdi
    rbx = t57;

    // 0x18148a671: imul rbx, rdi
    rbx = t58;

    // 0x18148a675: mov rcx, rbx
    rcx = v4510;

    // 0x18148a678: shr rcx, 0x3c
    rcx = t59;

    // 0x18148a67c: mov r14, rbx
    r14 = v4510;

    // 0x18148a67f: shr r14, 0x20
    r14 = t60;

    // 0x18148a683: shr r14, cl
    r14 = t61;

    // 0x18148a686: xor r14, rbx
    r14 = t62;

    // 0x18148a689: imul r14, rdi
    r14 = t63;

    // 0x18148a68d: xor r14, r9
    r14 = t64;

    // 0x18148a69a: xor rcx, r14
    rcx = t65;

    // 0x18148a69d: lea rbx, [rsi + rbp]
    rbx = t66;

    // 0x18148a6a1: add rbx, -0x1e0
    rbx = t67;

    // 0x18148a6a8: neg rsi
    rsi = t68;

    // 0x18148a6ba: xor rax, r13
    rax = t69;

    // 0x18148a6ce: add rdi, rax
    rdi = t70;

    // 0x18148a6d4: or rcx, r11
    rcx = t71;

    // 0x18148a6d7: sete r14b
    r14 = t72;

    // 0x18148a6e5: xor rdx, r11
    rdx = t73;

    // 0x18148a6e8: imul rdx, r11
    rdx = t74;

    // 0x18148a6ec: mov rcx, rdx
    rcx = v4656;

    // 0x18148a6ef: shr rcx, 0x3c
    rcx = t75;

    // 0x18148a6fa: mov r12, rdx
    r12 = v4656;

    // 0x18148a6fd: shr r12, 0x20
    r12 = t76;

    // 0x18148a701: shr r12, cl
    r12 = t77;

    // 0x18148a704: xor r12, rdx
    r12 = t78;

    // 0x18148a707: imul r12, r11
    r12 = t79;

    // 0x18148a70b: xor r12, r9
    r12 = t80;

    // 0x18148a71e: sete r9b
    r9 = t81;

    // 0x18148a722: and r9d, r14d
    r9 = t82;

    // 0x18148a72f: mov r14, r10
    r14 = v4265;

    // 0x18148a732: xor r14, r11
    r14 = t83;

    // 0x18148a735: imul r14, r11
    r14 = t84;

    // 0x18148a739: mov rcx, r14
    rcx = v4752;

    // 0x18148a73c: shr rcx, 0x3c
    rcx = t85;

    // 0x18148a740: mov r15, r14
    r15 = v4752;

    // 0x18148a743: shr r15, 0x20
    r15 = t86;

    // 0x18148a747: shr r15, cl
    r15 = t87;

    // 0x18148a74a: xor r15, r14
    r15 = t88;

    // 0x18148a74d: imul r15, r11
    r15 = t89;

    // 0x18148a751: xor r15, r13
    r15 = t90;

    // 0x18148a75e: xor r14, r15
    r14 = t91;

    // 0x18148a76b: mov r15, r10
    r15 = v4265;

    // 0x18148a775: xor r15, r11
    r15 = t92;

    // 0x18148a778: imul r15, r11
    r15 = t93;

    // 0x18148a77c: mov rcx, r15
    rcx = v4830;

    // 0x18148a77f: shr rcx, 0x3c
    rcx = t94;

    // 0x18148a783: mov r12, r15
    r12 = v4830;

    // 0x18148a786: shr r12, 0x20
    r12 = t95;

    // 0x18148a78a: shr r12, cl
    r12 = t96;

    // 0x18148a78d: xor r12, r15
    r12 = t97;

    // 0x18148a790: imul r12, r11
    r12 = t98;

    // 0x18148a794: xor r12, r13
    r12 = t99;

    // 0x18148a7a1: xor rcx, r12
    rcx = t100;

    // 0x18148a7a7: or rcx, r14
    rcx = t101;

    // 0x18148a7aa: sete r11b
    r11 = t102;

    // 0x18148a7b8: xor r10, r14
    r10 = t103;

    // 0x18148a7bb: imul r10, r14
    r10 = t104;

    // 0x18148a7bf: mov rcx, r10
    rcx = v4911;

    // 0x18148a7c2: shr rcx, 0x3c
    rcx = t105;

    // 0x18148a7c6: mov r12, r10
    r12 = v4911;

    // 0x18148a7c9: shr r12, 0x20
    r12 = t106;

    // 0x18148a7cd: shr r12, cl
    r12 = t107;

    // 0x18148a7d0: xor r12, r10
    r12 = t108;

    // 0x18148a7d3: imul r12, r14
    r12 = t109;

    // 0x18148a7d7: xor r12, r13
    r12 = t110;

    // 0x18148a7ec: sete al
    rax = t111;

    // 0x18148a7ef: and eax, r11d
    rax = t112;

    // 0x18148a7f2: mov r10, rax
    r10 = v4973;

    // 0x18148a7ff: mov rax, qword ptr [rbp - 0xb0]
    rax = v3613;

    // 0x18148a806: mov r15, rax
    r15 = v4984;

    // 0x18148a809: xor r15, r11
    r15 = t113;

    // 0x18148a80c: imul r15, r11
    r15 = t114;

    // 0x18148a810: mov rcx, r15
    rcx = v4995;

    // 0x18148a813: shr rcx, 0x3c
    rcx = t115;

    // 0x18148a817: mov r14, r15
    r14 = v4995;

    // 0x18148a81a: shr r14, 0x20
    r14 = t116;

    // 0x18148a81e: shr r14, cl
    r14 = t117;

    // 0x18148a821: or r10d, r9d
    r10 = t118;

    // 0x18148a82b: xor r14, r15
    r14 = t119;

    // 0x18148a82e: imul r14, r11
    r14 = t120;

    // 0x18148a83c: mov r15, rax
    r15 = v4984;

    // 0x18148a83f: xor r15, r9
    r15 = t121;

    // 0x18148a842: imul r15, r9
    r15 = t122;

    // 0x18148a846: mov rcx, r15
    rcx = v5065;

    // 0x18148a849: shr rcx, 0x3c
    rcx = t123;

    // 0x18148a84d: mov r11, r15
    r11 = v5065;

    // 0x18148a850: shr r11, 0x20
    r11 = t124;

    // 0x18148a854: shr r11, cl
    r11 = t125;

    // 0x18148a857: xor r11, r15
    r11 = t126;

    // 0x18148a85a: imul r11, r9
    r11 = t127;

    // 0x18148a85e: imul rdi, r10
    rdi = t128;

    // 0x18148a862: mov rcx, qword ptr [rbp - 0x48]
    rcx = v2831;

    // 0x18148a866: mov rdx, qword ptr [rbp - 0x18]
    rdx = v2875;

    // 0x18148a87d: sub r9, rdi
    r9 = t129;

    // 0x18148a880: imul r9, rcx
    r9 = v5133;

    // 0x18148a884: xor r14, r11
    r14 = t130;

    // 0x18148a891: xor r15, r14
    r15 = t131;

    // 0x18148a8a2: mov r12, rax
    r12 = v4984;

    // 0x18148a8a5: xor r12, r14
    r12 = t132;

    // 0x18148a8a8: imul r12, r14
    r12 = t133;

    // 0x18148a8ac: mov rcx, r12
    rcx = v5176;

    // 0x18148a8af: shr rcx, 0x3c
    rcx = t134;

    // 0x18148a8b3: mov r13, r12
    r13 = v5176;

    // 0x18148a8b6: shr r13, 0x20
    r13 = t135;

    // 0x18148a8ba: shr r13, cl
    r13 = t136;

    // 0x18148a8bd: xor r13, r12
    r13 = t137;

    // 0x18148a8c0: imul r13, r14
    r13 = t138;

    // 0x18148a8c4: xor r13, r11
    r13 = t139;

    // 0x18148a8d1: xor rcx, r13
    rcx = t140;

    // 0x18148a8d8: or rcx, r15
    rcx = t141;

    // 0x18148a8db: sete r14b
    r14 = t142;

    // 0x18148a8e9: mov r12, rax
    r12 = v4984;

    // 0x18148a8ec: mov r10, rax
    r10 = v4984;

    // 0x18148a8ef: xor r12, r15
    r12 = t143;

    // 0x18148a8f2: imul r12, r15
    r12 = t144;

    // 0x18148a8f6: mov rcx, r12
    rcx = v5258;

    // 0x18148a8f9: shr rcx, 0x3c
    rcx = t145;

    // 0x18148a8fd: mov r13, r12
    r13 = v5258;

    // 0x18148a900: shr r13, 0x20
    r13 = t146;

    // 0x18148a904: shr r13, cl
    r13 = t147;

    // 0x18148a911: mov rax, qword ptr [rbp - 0x20]
    rax = v4018;

    // 0x18148a919: xor r13, r12
    r13 = t148;

    // 0x18148a91c: imul r13, r15
    r13 = t149;

    // 0x18148a920: mov r15, rdx
    r15 = v5111;

    // 0x18148a923: and r15b, r14b
    r15 = t150;

    // 0x18148a926: xor r13, r11
    r13 = t151;

    // 0x18148a93c: mov rcx, qword ptr [rbp - 0x38]
    rcx = v4244;

    // 0x18148a944: sete al
    rax = t152;

    // 0x18148a947: mov r8, rax
    r8 = v5360;

    // 0x18148a958: mov rsi, r10
    rsi = v5249;

    // 0x18148a95b: xor rsi, rdx
    rsi = t153;

    // 0x18148a95e: imul rsi, rdx
    rsi = t154;

    // 0x18148a962: mov rcx, rsi
    rcx = v5379;

    // 0x18148a965: shr rcx, 0x3c
    rcx = t155;

    // 0x18148a969: mov r10, rsi
    r10 = v5379;

    // 0x18148a96c: shr r10, 0x20
    r10 = t156;

    // 0x18148a970: shr r10, cl
    r10 = t157;

    // 0x18148a973: movzx eax, r15b
    rax = t158;

    // 0x18148a977: and r8d, eax
    r8 = t159;

    // 0x18148a981: xor r10, rsi
    r10 = t160;

    // 0x18148a984: imul r10, rdx
    r10 = t161;

    // 0x18148a988: xor r10, r11
    r10 = t162;

    // 0x18148a992: add r9, rdi
    r9 = t163;

    // 0x18148a995: mov rax, r10
    rax = v5442;

    // 0x18148a998: sub rax, r9
    rax = t164;

    // 0x18148a9a5: add rdx, rax
    rdx = t165;

    // 0x18148a9a8: imul rdx, r8
    rdx = t166;

    // 0x18148a9ac: add rdx, r9
    rdx = t167;

    // 0x18148a9b6: mov rcx, qword ptr [rbp - 0x48]
    rcx = v2831;

    // 0x18148a9c3: mov r15, rcx
    r15 = v5511;

    // 0x18148a9c6: mov r11, qword ptr [rbp - 0x78]
    r11 = v3195;

    // 0x18148a9cd: neg rdx
    rdx = t168;

    // 0x18148a9db: mov rcx, rdx
    rcx = v5539;

    // 0x18148a9de: imul rcx, rax
    rcx = v5571;

    // 0x18148a9e2: mov r12, rcx
    r12 = v5573;

    // 0x18148a9f2: mov rax, rbx
    rax = v5354;

    // 0x18148aa10: mov rdi, rax
    rdi = v5592;

    // 0x18148aa13: mov r9, rax
    r9 = v5592;

    // 0x18148aa26: mov rsi, r14
    rsi = v5358;

    // 0x18148aa4f: or r13, rdi
    r13 = v5740;

    // 0x18148aa57: mov rdi, r9
    rdi = v5641;

    // 0x18148aa5e: mov r9, r14
    r9 = v5358;

    // 0x18148aaa8: or r13, rax
    r13 = v5871;

    // 0x18148aab5: mov rax, r13
    rax = v5887;

    // 0x18148aab8: xor rax, rsi
    rax = v5894;

    // 0x18148aabf: mov rcx, rax
    rcx = v5905;

    // 0x18148aac6: mov rdx, rax
    rdx = v5905;

    // 0x18148aadd: mov r8, r13
    r8 = v5887;

    // 0x18148aae0: xor r8, rdi
    r8 = v5941;

    // 0x18148aae7: mov rcx, r8
    rcx = v5952;

    // 0x18148aaee: mov rax, r8
    rax = v5952;

    // 0x18148ab1f: mov r8, rcx
    r8 = v6030;

    // 0x18148ab33: mov rsi, r13
    rsi = v5887;

    // 0x18148ab36: xor rsi, rdx
    rsi = v6045;

    // 0x18148ab3d: mov rcx, rsi
    rcx = v6056;

    // 0x18148ab44: mov rdi, rsi
    rdi = v6056;

    // 0x18148ab7c: mov rsi, r13
    rsi = v5887;

    // 0x18148ab7f: xor rsi, rdx
    rsi = v6129;

    // 0x18148ab86: mov rcx, rsi
    rcx = v6140;

    // 0x18148ab8d: mov rdi, rsi
    rdi = v6140;

    // 0x18148abd4: mov rdi, r13
    rdi = v5887;

    // 0x18148abd7: xor rdi, rsi
    rdi = v6241;

    // 0x18148abde: mov rcx, rdi
    rcx = v6252;

    // 0x18148abe5: mov r8, rdi
    r8 = v6252;

    // 0x18148abf9: mov rcx, qword ptr [rbp - 0x10]
    rcx = v5539;

    // 0x18148abfd: sub rcx, r12
    rcx = t169;

    // 0x18148ac0a: add rsi, rcx
    rsi = t170;

    // 0x18148ac0d: add rsi, r8
    rsi = t171;

    // 0x18148ac19: imul rsi, rax
    rsi = v6319;

    // 0x18148ac2d: sub rcx, rsi
    rcx = t172;

    // 0x18148ac3e: add rdx, rcx
    rdx = t173;

    // 0x18148ac53: mov rax, r14
    rax = v5358;

    // 0x18148ac70: mov rax, r15
    rax = v6450;

    // 0x18148ac7b: mov r9, r15
    r9 = v6450;

    // 0x18148acd6: mov r8, r14
    r8 = v5358;

    // 0x18148ad25: mov r11, qword ptr [rbp - 0x30]
    r11 = v6430;

    // 0x18148ade3: or r14, r12
    r14 = v7074;

    // 0x18148adf7: or rsi, r11
    rsi = v7097;

    // 0x18148ae04: mov rax, rsi
    rax = v7104;

    // 0x18148ae07: xor rax, rdi
    rax = v7111;

    // 0x18148ae0e: mov rcx, rax
    rcx = v7122;

    // 0x18148ae15: mov rdx, rax
    rdx = v7122;

    // 0x18148ae2c: mov r9, rsi
    r9 = v7104;

    // 0x18148ae2f: xor r9, r8
    r9 = v7158;

    // 0x18148ae36: mov rcx, r9
    rcx = v7169;

    // 0x18148ae3d: mov rax, r9
    rax = v7169;

    // 0x18148ae5f: mov r8, rsi
    r8 = v7104;

    // 0x18148ae62: xor r8, rdi
    r8 = v7220;

    // 0x18148ae69: mov rcx, r8
    rcx = v7231;

    // 0x18148ae70: mov r9, r8
    r9 = v7231;

    // 0x18148aeab: xor rsi, rdi
    rsi = v7303;

    // 0x18148aeb2: mov rcx, rsi
    rcx = v7312;

    // 0x18148aeb9: mov r8, rsi
    r8 = v7312;

    // 0x18148aee0: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v6413;

    // 0x18148aee7: mov rdx, qword ptr [rbp - 0x10]
    rdx = v6371;

    // 0x18148aeeb: sub rdx, rsi
    rdx = v7379;

    // 0x18148aef8: add rcx, rdx
    rcx = t174;

    // 0x18148aefb: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v5492;

    // 0x18148af02: add rdx, qword ptr [rbp - 0xd0]
    rdx = t175;

    // 0x18148af09: add rdx, qword ptr [rbp - 0xe8]
    rdx = t176;

    // 0x18148af10: add rdx, qword ptr [rbp - 0xe0]
    rdx = t177;

    // 0x18148af17: add rdx, rsi
    rdx = v7417;

    // 0x18148af1a: mov rsi, rdx
    rsi = v7425;

    // 0x18148af27: add rdx, rsi
    rdx = t178;

    // 0x18148af42: mov rsi, rax
    rsi = v7470;

    // 0x18148af49: add rdx, rcx
    rdx = v7437;

    // 0x18148af50: mov cl, byte ptr [rbp - 0x50]
    rcx = t179;

    // 0x18148af53: or cl, byte ptr [rbp - 0x58]
    rcx = t180;

    // 0x18148af59: mov dl, byte ptr [rbp - 2]
    rdx = t181;

    // 0x18148af5c: or dl, al
    rdx = t181;

    // 0x18148af5e: or cl, dl
    rcx = t182;

    // 0x18148af63: and al, cl
    rax = t183;

    // 0x18148af65: mov rdi, qword ptr [rbp - 0x130]
    rdi = v3421;

    // 0x18148af6c: mov r8, qword ptr [rbp - 0x28]
    r8 = v2805;

    // 0x18148af70: sub r8, rdi
    r8 = t184;

    // 0x18148af73: mov rcx, rsi
    rcx = v7481;

    // 0x18148af76: or rcx, qword ptr [rbp - 0x18]
    rcx = v6400;

    // 0x18148af7a: movzx eax, al
    rax = t185;

    // 0x18148af81: or rax, qword ptr [rbp - 0x38]
    rax = t186;

    // 0x18148af85: mov r15, qword ptr [rbp - 0x20]
    r15 = v6329;

    // 0x18148af89: or rax, r15
    rax = t187;

    // 0x18148af8c: or rax, rcx
    rax = v7599;

    // 0x18148af8f: mov r9, rax
    r9 = v7606;

    // 0x18148af96: mov r14, rcx
    r14 = v7568;

    // 0x18148afa7: mov rsi, r13
    rsi = v5887;

    // 0x18148afaa: xor rsi, rdx
    rsi = v7639;

    // 0x18148afb1: mov rcx, rsi
    rcx = v7650;

    // 0x18148afb8: mov rax, rsi
    rax = v7650;

    // 0x18148afc2: mov rcx, r8
    rcx = v7558;

    // 0x18148afc5: imul rcx, r9
    rcx = t188;

    // 0x18148afc9: add rcx, rdi
    rcx = t189;

    // 0x18148afe1: xor r13, rdx
    r13 = v7715;

    // 0x18148afe8: mov rcx, r13
    rcx = v7724;

    // 0x18148afef: mov rdi, r13
    rdi = v7724;

    // 0x18148b01d: mov rcx, qword ptr [rbp - 0x80]
    rcx = v2888;

    // 0x18148b021: mov r8d, ecx
    r8 = t190;

    // 0x18148b029: and r8d, esi
    r8 = t191;

    // 0x18148b02c: lea r10d, [rax + rcx]
    r10 = t192;

    // 0x18148b030: and r10d, esi
    r10 = t193;

    // 0x18148b033: mov r9, rcx
    r9 = v7790;

    // 0x18148b036: mov r11, rcx
    r11 = v7790;

    // 0x18148b039: shr r9, 0x1c
    r9 = t194;

    // 0x18148b03d: mov edx, r9d
    rdx = t195;

    // 0x18148b040: and edx, esi
    rdx = t196;

    // 0x18148b047: mov rsi, rax
    rsi = v7782;

    // 0x18148b053: seta cl
    rcx = t197;

    // 0x18148b056: add esi, ecx
    rsi = t198;

    // 0x18148b058: add r9d, esi
    r9 = t199;

    // 0x18148b05b: mov r8d, r9d
    r8 = t199;

    // 0x18148b05e: shl r9, 0x1c
    r9 = t200;

    // 0x18148b062: or r10, r9
    r10 = t201;

    // 0x18148b065: mov r9, r11
    r9 = v7818;

    // 0x18148b068: mov r13, r11
    r13 = v7818;

    // 0x18148b06b: shr r9, 0x38
    r9 = t202;

    // 0x18148b073: add al, r9b
    rax = t203;

    // 0x18148b076: and r8d, ebx
    r8 = t204;

    // 0x18148b07c: seta dl
    rdx = t205;

    // 0x18148b085: sete sil
    rsi = t206;

    // 0x18148b089: and cl, sil
    rcx = t207;

    // 0x18148b08c: or cl, dl
    rcx = t208;

    // 0x18148b08e: add cl, al
    rcx = t209;

    // 0x18148b090: movzx eax, cl
    rax = t210;

    // 0x18148b093: shl rax, 0x38
    rax = t211;

    // 0x18148b0a1: and r10, r12
    r10 = t212;

    // 0x18148b0a4: or r10, rax
    r10 = t213;

    // 0x18148b0ab: mov rax, r10
    rax = v7995;

    // 0x18148b0ae: mov rcx, qword ptr [rbp - 0x68]
    rcx = v2818;

    // 0x18148b0b2: sub rax, rcx
    rax = t214;

    // 0x18148b0b5: imul rax, r15
    rax = v8017;

    // 0x18148b0c3: imul rdx, rcx
    rdx = t215;

    // 0x18148b0c7: add rcx, rax
    rcx = t216;

    // 0x18148b0ca: sub rdx, rax
    rdx = t217;

    // 0x18148b0d1: add rdx, rcx
    rdx = v8035;

    // 0x18148b0f2: mov rax, qword ptr [rbp - 0x128]
    rax = v2998;

    // 0x18148b10b: mov r11, rax
    r11 = v8093;

    // 0x18148b10e: mov r14, rax
    r14 = v8093;

    // 0x18148b11b: mov r8, rcx
    r8 = v8085;

    // 0x18148b16c: mov rcx, qword ptr [rbp - 0x70]
    rcx = v2957;

    // 0x18148b170: sub rdx, rcx
    rdx = t218;

    // 0x18148b173: add rdx, rax
    rdx = v8281;

    // 0x18148b176: imul rdx, r15
    rdx = v8289;

    // 0x18148b17a: mov rsi, r13
    rsi = v7902;

    // 0x18148b17d: sub rsi, rcx
    rsi = t219;

    // 0x18148b180: sub rsi, rdx
    rsi = t220;

    // 0x18148b188: add rsi, rdx
    rsi = v8297;

    // 0x18148b18b: add rcx, rsi
    rcx = t221;

    // 0x18148b18e: neg rsi
    rsi = t222;

    // 0x18148b191: mov r10, qword ptr [rbp - 0x10]
    r10 = v7470;

    // 0x18148b199: add rsi, rcx
    rsi = v8331;

    // 0x18148b1b8: mov r13, qword ptr [rbp - 0x150]
    r13 = v2985;

    // 0x18148b1bf: and ecx, r13d
    rcx = t223;

    // 0x18148b1c2: add ecx, ecx
    rcx = t224;

    // 0x18148b1c4: lea r11d, [rdx + r13]
    r11 = t225;

    // 0x18148b1c8: mov eax, r11d
    rax = t225;

    // 0x18148b1cb: sub r11d, ecx
    r11 = t226;

    // 0x18148b1ce: mov rdi, r13
    rdi = v8382;

    // 0x18148b1d1: shr rdi, 0x1b
    rdi = t227;

    // 0x18148b1d5: mov rcx, rdx
    rcx = v8372;

    // 0x18148b1dc: and edi, ecx
    rdi = t228;

    // 0x18148b1e2: and eax, ebx
    rax = t229;

    // 0x18148b1e4: and r11d, ebx
    r11 = t230;

    // 0x18148b1e7: mov r14, r13
    r14 = v8382;

    // 0x18148b1ea: shr r14, 0x1c
    r14 = t231;

    // 0x18148b1ee: mov r15, rdx
    r15 = v8372;

    // 0x18148b1fb: add r15d, r14d
    r15 = t232;

    // 0x18148b203: seta r8b
    r8 = t233;

    // 0x18148b20d: seta r9b
    r9 = t234;

    // 0x18148b211: add r15d, r8d
    r15 = t235;

    // 0x18148b214: mov ecx, r15d
    rcx = t235;

    // 0x18148b217: and ecx, ebx
    rcx = t236;

    // 0x18148b219: sub r15d, edi
    r15 = t237;

    // 0x18148b21c: sub r15d, r9d
    r15 = t238;

    // 0x18148b21f: and ebx, r15d
    rbx = t239;

    // 0x18148b222: shl r15, 0x1c
    r15 = t240;

    // 0x18148b226: or r11, r15
    r11 = t241;

    // 0x18148b229: mov rax, r13
    rax = v8382;

    // 0x18148b22c: shr rax, 0x37
    rax = t242;

    // 0x18148b230: mov r15, rdx
    r15 = v8372;

    // 0x18148b237: and eax, edx
    rax = t243;

    // 0x18148b239: mov rdx, r13
    rdx = v8382;

    // 0x18148b23c: shr rdx, 0x38
    rdx = t244;

    // 0x18148b247: seta r12b
    r12 = t245;

    // 0x18148b24b: add r14d, r8d
    r14 = t246;

    // 0x18148b255: sete r14b
    r14 = t247;

    // 0x18148b259: and r8b, r14b
    r8 = t248;

    // 0x18148b25c: or r8b, r12b
    r8 = t249;

    // 0x18148b261: seta cl
    rcx = t250;

    // 0x18148b264: add edi, r9d
    rdi = t251;

    // 0x18148b267: neg edi
    rdi = t252;

    // 0x18148b26f: sete dil
    rdi = t253;

    // 0x18148b273: and r9b, dil
    r9 = t254;

    // 0x18148b276: or r9b, cl
    r9 = t255;

    // 0x18148b279: add r9b, al
    r9 = t256;

    // 0x18148b27c: add r15b, dl
    r15 = t257;

    // 0x18148b27f: add r15b, r8b
    r15 = t258;

    // 0x18148b282: sub r15b, r9b
    r15 = t259;

    // 0x18148b28f: and r11, rax
    r11 = t260;

    // 0x18148b292: movzx eax, r15b
    rax = t261;

    // 0x18148b296: shl rax, 0x38
    rax = t262;

    // 0x18148b29a: mov rcx, qword ptr [rbp - 0x170]
    rcx = v2972;

    // 0x18148b2a1: sub r11, rcx
    r11 = t263;

    // 0x18148b2a4: add r11, rax
    r11 = t264;

    // 0x18148b2b1: mov r14, qword ptr [rbp - 0x48]
    r14 = v2831;

    // 0x18148b2c9: mov rax, rdx
    rax = v8813;

    // 0x18148b2cc: xor rax, r13
    rax = t265;

    // 0x18148b2cf: sub r13, rax
    r13 = t266;

    // 0x18148b2e2: mov r8, r10
    r8 = v8347;

    // 0x18148b2e5: or rdx, r10
    rdx = v8862;

    // 0x18148b2e8: imul rdx, r13
    rdx = v8841;

    // 0x18148b2ec: mov r10, qword ptr [rbp - 0x20]
    r10 = v6329;

    // 0x18148b2f0: imul r11, r10
    r11 = v8792;

    // 0x18148b2f4: add rdx, rax
    rdx = t267;

    // 0x18148b2f7: sub rax, rcx
    rax = t268;

    // 0x18148b2fa: sub rax, r11
    rax = t269;

    // 0x18148b302: add rax, r11
    rax = v8884;

    // 0x18148b305: add rcx, rax
    rcx = t270;

    // 0x18148b308: neg rax
    rax = t271;

    // 0x18148b30f: add rax, rcx
    rax = v8924;

    // 0x18148b312: mov rbx, qword ptr [rbp - 0xf8]
    rbx = v6212;

    // 0x18148b319: or rbx, qword ptr [rbp - 0x100]
    rbx = v6105;

    // 0x18148b320: mov rcx, qword ptr [rbp - 0x80]
    rcx = v2888;

    // 0x18148b324: mov r11, qword ptr [rbp - 0x118]
    r11 = v5592;

    // 0x18148b32b: sub rcx, r11
    rcx = v8961;

    // 0x18148b32e: mov rdi, qword ptr [rbp - 0x58]
    rdi = v7606;

    // 0x18148b332: imul rcx, rdi
    rcx = t272;

    // 0x18148b336: add rcx, r11
    rcx = v8975;

    // 0x18148b339: mov r8, qword ptr [rbp - 0x188]
    r8 = v3000;

    // 0x18148b340: sub r8, r11
    r8 = v8987;

    // 0x18148b34a: or rbx, qword ptr [rbp - 0x108]
    rbx = v6012;

    // 0x18148b351: mov r12, qword ptr [rbp - 0x88]
    r12 = v2673;

    // 0x18148b358: mov r13, qword ptr [rbp - 0x30]
    r13 = v7494;

    // 0x18148b360: mov rbx, qword ptr [rbp - 0x28]
    rbx = v7685;

    // 0x18148b369: mov rbx, qword ptr [rbp - 0x68]
    rbx = v8055;

    // 0x18148b38f: setne al
    rax = t273;

    // 0x18148b392: or al, r9b
    rax = t273;

    // 0x18148b395: and al, r15b
    rax = t273;

    // 0x18148b39b: mov r9, qword ptr [rbp - 0x50]
    r9 = v7568;

    // 0x18148b39f: or rax, r9
    rax = v9116;

    // 0x18148b3a6: add rax, r11
    rax = v8963;

    // 0x18148b3b1: mov rax, qword ptr [rbp - 0x190]
    rax = v3013;

    // 0x18148b3b8: mov rcx, qword ptr [rbp - 0x180]
    rcx = v3293;

    // 0x18148b3bf: sub rax, rcx
    rax = t274;

    // 0x18148b3c2: imul rax, rdi
    rax = t275;

    // 0x18148b3c6: add rax, rcx
    rax = t276;

    // 0x18148b3d1: mov rax, qword ptr [rbp - 0x198]
    rax = v3026;

    // 0x18148b3d8: mov rcx, qword ptr [rbp - 0x168]
    rcx = v3549;

    // 0x18148b3df: sub rax, rcx
    rax = t277;

    // 0x18148b3e2: imul rax, rdi
    rax = t278;

    // 0x18148b3e6: add rax, rcx
    rax = t279;

    // 0x18148b3f1: mov rax, qword ptr [rbp - 0x1a0]
    rax = v3039;

    // 0x18148b3f8: mov rcx, qword ptr [rbp - 0x178]
    rcx = v3485;

    // 0x18148b3ff: sub rax, rcx
    rax = t280;

    // 0x18148b402: imul rax, rdi
    rax = t281;

    // 0x18148b406: add rax, rcx
    rax = t282;

    // 0x18148b411: mov rcx, qword ptr [rbp - 0x1a8]
    rcx = v3052;

    // 0x18148b418: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v3613;

    // 0x18148b41f: sub rdx, rcx
    rdx = t283;

    // 0x18148b422: mov r13, qword ptr [rbp - 0x120]
    r13 = v5113;

    // 0x18148b429: or r13, qword ptr [rbp - 0xc0]
    r13 = t284;

    // 0x18148b430: imul rdx, r13
    rdx = t285;

    // 0x18148b43e: mov rsi, qword ptr [rbp - 0x158]
    rsi = v3719;

    // 0x18148b449: add rcx, rdx
    rcx = t286;

    // 0x18148b44c: sub rax, rcx
    rax = t287;

    // 0x18148b44f: imul rax, qword ptr [rbp - 0x38]
    rax = v9294;

    // 0x18148b454: sub rsi, rcx
    rsi = t287;

    // 0x18148b457: sub rsi, rax
    rsi = t288;

    // 0x18148b45a: imul rsi, r10
    rsi = v9314;

    // 0x18148b45e: add rdx, rax
    rdx = t289;

    // 0x18148b461: add rdx, rsi
    rdx = t290;

    // 0x18148b464: neg rdx
    rdx = t291;

    // 0x18148b46b: add rax, rcx
    rax = t292;

    // 0x18148b46e: add rax, rsi
    rax = t293;

    // 0x18148b471: add rax, rdx
    rax = v9362;

    // 0x18148b47c: pshufd xmm1, xmm0, 0xee
    zmm1 = t294;

    // 0x18148b481: movq rcx, xmm0
    rcx = t295;

    // 0x18148b486: mov rdx, qword ptr [rbp - 0x1b0]
    rdx = v3065;

    // 0x18148b48d: sub rdx, rcx
    rdx = t296;

    // 0x18148b490: movq rsi, xmm1
    rsi = t297;

    // 0x18148b495: mov r8, qword ptr [rbp - 0x1b8]
    r8 = v3078;

    // 0x18148b49c: sbb r8, rsi
    r8 = t298;

    // 0x18148b4a8: mov rax, qword ptr [rbp - 0x78]
    rax = v3195;

    // 0x18148b4ba: mov rdi, qword ptr [rbp - 0x60]
    rdi = v7577;

    // 0x18148b4be: or rdi, rax
    rdi = t299;

    // 0x18148b4c4: mov rax, qword ptr [rbp - 0x110]
    rax = v6030;

    // 0x18148b4cd: or rax, rdi
    rax = t300;

    // 0x18148b4d0: or rax, qword ptr [rbp - 0x10]
    rax = v9470;

    // 0x18148b4d4: mov r9, rax
    r9 = v9477;

    // 0x18148b4d7: mul rdx
    rax = t301;
    rdx = t302;

    // 0x18148b4da: imul r8, r9
    r8 = t303;

    // 0x18148b4de: add rdx, r8
    rdx = t304;

    // 0x18148b4e1: add rax, rcx
    rax = t305;

    // 0x18148b4e4: adc rdx, rsi
    rdx = t306;

    // 0x18148b4f9: mov r10, qword ptr [rbp - 0x138]
    r10 = v4265;

    // 0x18148b500: mov rsi, r10
    rsi = v9532;

    // 0x18148b503: xor rsi, rax
    rsi = t307;

    // 0x18148b506: imul rsi, rax
    rsi = t308;

    // 0x18148b50a: mov rcx, rsi
    rcx = v9543;

    // 0x18148b50d: shr rcx, 0x3c
    rcx = t309;

    // 0x18148b511: mov r8, rsi
    r8 = v9543;

    // 0x18148b514: shr r8, 0x20
    r8 = t310;

    // 0x18148b518: shr r8, cl
    r8 = t311;

    // 0x18148b52d: xor r10, rdx
    r10 = t312;

    // 0x18148b530: imul r10, rdx
    r10 = t313;

    // 0x18148b534: mov rcx, r10
    rcx = v9592;

    // 0x18148b537: shr rcx, 0x3c
    rcx = t314;

    // 0x18148b53b: mov r9, r10
    r9 = v9592;

    // 0x18148b53e: shr r9, 0x20
    r9 = t315;

    // 0x18148b542: shr r9, cl
    r9 = t316;

    // 0x18148b545: xor esi, r8d
    rsi = t317;

    // 0x18148b548: imul eax, esi
    rax = t318;

    // 0x18148b54b: xor r10d, r9d
    r10 = t319;

    // 0x18148b54e: imul edx, r10d
    rdx = t320;

    // 0x18148b552: xor edx, eax
    rdx = t321;

    // 0x18148b554: xor dl, 0x91
    rdx = t322;

    // 0x18148b557: add dl, 0x8d
    rdx = t323;

    // 0x18148b55a: mov r9, qword ptr [rbp - 0x98]
    r9 = v3104;

    // 0x18148b561: mov rax, r9
    rax = v9670;

    // 0x18148b564: and rax, 0xffffffffffffff00
    rax = t324;

    // 0x18148b56e: movzx edx, dl
    rdx = t325;

    // 0x18148b571: or rdx, rax
    rdx = t326;

    // 0x18148b57e: imul rcx, rdx
    rcx = t327;

    // 0x18148b58c: add r12, qword ptr [rbp - 0x160]
    r12 = t328;

    // 0x18148b5a1: mov r15, qword ptr [rbp - 0xc8]
    r15 = v3091;

    // 0x18148b5ac: sub rcx, r9
    rcx = t329;

    // 0x18148b5af: mov rax, r9
    rax = v9670;

    // 0x18148b5b2: mov rbx, qword ptr [rbp - 0x140]
    rbx = v5025;

    // 0x18148b5b9: imul rcx, rbx
    rcx = t330;

    // 0x18148b5bd: imul r12, rbx
    r12 = t331;

    // 0x18148b5cb: imul rdx, rbx
    rdx = t332;

    // 0x18148b5d9: imul r9, rbx
    r9 = t333;

    // 0x18148b5eb: mov r10, rbx
    r10 = v9761;

    // 0x18148b5f2: add r10, r11
    r10 = v9725;

    // 0x18148b601: mov r11d, eax
    r11 = t334;

    // 0x18148b604: add r11, r8
    r11 = v9792;

    // 0x18148b607: add r11, rbx
    r11 = v9794;

    // 0x18148b60a: imul r11, r13
    r11 = t335;

    // 0x18148b60e: add r10, r11
    r10 = v9810;

    // 0x18148b611: sub rbx, r11
    rbx = t336;

    // 0x18148b618: add r14, rbx
    r14 = v9822;

    // 0x18148b61b: mov rsi, qword ptr [rbp - 0x20]
    rsi = v6329;

    // 0x18148b61f: mov r11, rsi
    r11 = v9842;

    // 0x18148b622: mov rax, qword ptr [rbp - 0x38]
    rax = v5558;

    // 0x18148b629: imul r11, r14
    r11 = v9834;

    // 0x18148b62d: add r8, rbx
    r8 = v9822;

    // 0x18148b630: add r8, qword ptr [rbp - 0x70]
    r8 = t337;

    // 0x18148b642: add rdi, rbx
    rdi = v9822;

    // 0x18148b645: add r10, r11
    r10 = t338;

    // 0x18148b648: sub r8, r11
    r8 = t339;

    // 0x18148b64b: sub rdi, r11
    rdi = t340;

    // 0x18148b64e: mov r14, qword ptr [rbp - 0x18]
    r14 = v6400;

    // 0x18148b656: add r10, r8
    r10 = v9889;

    // 0x18148b659: sub rdi, r8
    rdi = v9905;

    // 0x18148b65c: mov r15, qword ptr [rbp - 0x10]
    r15 = v7470;

    // 0x18148b664: add rdi, r10
    rdi = v9919;

    // 0x18148b667: mov r8, qword ptr [rbp - 0x88]
    r8 = v2673;

    // 0x18148b675: add rcx, qword ptr [rbp - 0x98]
    rcx = t341;

    // 0x18148b67c: mov r10, qword ptr [rbp - 0x1c0]
    r10 = v3357;

    // 0x18148b683: sub r10, rcx
    r10 = t342;

    // 0x18148b686: imul r10, r13
    r10 = t343;

    // 0x18148b68a: add r10, rcx
    r10 = t344;

    // 0x18148b697: imul rcx, qword ptr [rbp - 0x80]
    rcx = t345;

    // 0x18148b69c: sub rcx, r10
    rcx = t346;

    // 0x18148b6a9: add rdi, rcx
    rdi = t347;

    // 0x18148b6ac: mov r11, rax
    r11 = v9846;

    // 0x18148b6af: imul rdi, rax
    rdi = v10008;

    // 0x18148b6b3: lea r8, [r10 + rdi]
    r8 = t348;

    // 0x18148b6b7: neg r10
    r10 = t349;

    // 0x18148b6ba: sub r10, rdi
    r10 = t350;

    // 0x18148b6c7: mov rax, qword ptr [rbp - 0x48]
    rax = v2831;

    // 0x18148b6d9: add rdi, qword ptr [rbp - 0x28]
    rdi = t351;

    // 0x18148b6dd: mov rbx, qword ptr [rbp - 0x40]
    rbx = v7995;

    // 0x18148b6e1: add rbx, r10
    rbx = t352;

    // 0x18148b6ee: imul rax, rdi
    rax = t353;

    // 0x18148b6f2: add rdi, r10
    rdi = t354;

    // 0x18148b6f5: add rax, r10
    rax = t355;

    // 0x18148b6f8: imul rbx, rsi
    rbx = v10080;

    // 0x18148b6fc: add r8, rbx
    r8 = t356;

    // 0x18148b6ff: sub rdi, rbx
    rdi = t357;

    // 0x18148b702: sub rax, rbx
    rax = t358;

    // 0x18148b709: mov rbx, r14
    rbx = v9913;

    // 0x18148b70c: add r8, rdi
    r8 = v10114;

    // 0x18148b70f: sub rax, rdi
    rax = v10130;

    // 0x18148b712: mov r14, r15
    r14 = v9935;

    // 0x18148b719: add rax, r8
    rax = v10144;

    // 0x18148b71c: mov r15, qword ptr [rbp - 0x88]
    r15 = v2673;

    // 0x18148b72a: mov r10, qword ptr [rbp - 0xd0]
    r10 = v2792;

    // 0x18148b731: lea rax, [r10 + r12]
    rax = t359;

    // 0x18148b735: mov r8, qword ptr [rbp - 0xb8]
    r8 = v5358;

    // 0x18148b73c: sub r8, rax
    r8 = t360;

    // 0x18148b749: add rdi, r8
    rdi = t361;

    // 0x18148b74c: imul rdi, r13
    rdi = t362;

    // 0x18148b750: add r12, rdi
    r12 = t363;

    // 0x18148b75d: sub r8, r12
    r8 = t364;

    // 0x18148b760: add rdi, rax
    rdi = t365;

    // 0x18148b763: imul r8, r11
    r8 = v10225;

    // 0x18148b767: add rdi, r8
    rdi = t366;

    // 0x18148b774: sub rax, rdi
    rax = t367;

    // 0x18148b781: add rsi, rdi
    rsi = t368;

    // 0x18148b788: add rsi, rax
    rsi = v10265;

    // 0x18148b78b: mov r12, r15
    r12 = v10174;

    // 0x18148b795: mov rax, r10
    rax = v10187;

    // 0x18148b7b9: add rax, rsi
    rax = v10320;

    // 0x18148b7cd: add rax, qword ptr [rbp - 0x148]
    rax = t369;

    // 0x18148b7d4: imul rax, qword ptr [rbp - 0xc0]
    rax = t370;

    // 0x18148b7dc: mov rsi, r10
    rsi = v10187;

    // 0x18148b7df: mov r8, qword ptr [rbp - 0x1c8]
    r8 = v2924;

    // 0x18148b7f6: add rcx, rax
    rcx = t371;

    // 0x18148b80a: add rax, r9
    rax = t372;

    // 0x18148b80d: imul rax, r13
    rax = t373;

    // 0x18148b811: sub r9, rax
    r9 = t374;

    // 0x18148b814: mov rcx, r11
    rcx = v10016;

    // 0x18148b817: imul rcx, r9
    rcx = v10420;

    // 0x18148b81b: sub r9, rcx
    r9 = t375;

    // 0x18148b81e: mov r10, rcx
    r10 = v10430;

    // 0x18148b82b: add rcx, r9
    rcx = t376;

    // 0x18148b82e: imul rcx, qword ptr [rbp - 0x20]
    rcx = v10446;

    // 0x18148b833: sub r9, rcx
    r9 = t377;

    // 0x18148b840: add rsi, r9
    rsi = t378;

    // 0x18148b847: sub r9, rsi
    r9 = v10458;

    // 0x18148b854: add rdi, r9
    rdi = t379;

    // 0x18148b85b: add rdx, r8
    rdx = t380;

    // 0x18148b85e: add rdx, rax
    rdx = t381;

    // 0x18148b861: add rdx, r10
    rdx = t382;

    // 0x18148b864: add rdx, rcx
    rdx = t383;

    // 0x18148b867: add rdx, rsi
    rdx = v10526;

    // 0x18148b86a: add rdx, rdi
    rdx = v10534;

    // 0x18148b86d: add rdx, qword ptr [rbp - 0x30]
    rdx = t384;

    // 0x18148b87b: add rax, rdx
    rax = t385;

    // 0x18148b885: pop rbp
    rbp = v2057;

    // 0x1804096b6: mov rsp, r12
    rsp = v10285;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v9028;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v9041;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v8353;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v8944;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v8888;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v8979;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v9129;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v9164;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v9199;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v9234;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v9370;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = t386;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v9941;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v10166;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18014b28e: mov rbx, r9
    rbx = v10622;

    // 0x18014b291: mov rsi, r8
    rsi = v10600;

    // 0x18014b294: mov r10, rdx
    r10 = v10610;

    // 0x18014b297: mov rdi, rcx
    rdi = v10608;

    // 0x18014b2a4: imul rdx, rax
    rdx = t387;

    // 0x18014b2a8: mov r13, rdx
    r13 = v10787;

    // 0x18014b2ab: shr r13, 0x20
    r13 = t388;

    // 0x18014b2af: mov rcx, rdx
    rcx = v10787;

    // 0x18014b2b2: shr rcx, 0x3c
    rcx = t389;

    // 0x18014b2b6: shr r13, cl
    r13 = t390;

    // 0x18014b2b9: xor r13, rdx
    r13 = t391;

    // 0x18014b2bc: imul r13, rax
    r13 = t392;

    // 0x18014b2c0: xor r13, r10
    r13 = t393;

    // 0x18014b2ca: mov r15, r9
    r15 = v10622;

    // 0x18014b2cd: sub r12, r8
    r12 = v10836;

    // 0x18014b2d0: imul eax, r13d, -0x15
    rax = t394;

    // 0x18014b2d4: xor al, 0x8b
    rax = t395;

    // 0x18014b2d6: mov ecx, eax
    rcx = t396;

    // 0x18014b2db: sub r15, r8
    r15 = v10838;

    // 0x18014b2e8: imul rcx, r13
    rcx = t397;

    // 0x18014b2f6: xor rdx, rcx
    rdx = t398;

    // 0x18014b2fd: sub r9, r8
    r9 = v10893;

    // 0x18014b300: mov ecx, eax
    rcx = t399;

    // 0x18014b302: sar r9, cl
    r9 = 0x0;

    // 0x18014b305: mov rbp, r9
    rbp = v10906;

    // 0x18014b308: mov ecx, edx
    rcx = t400;

    // 0x18014b30d: add r12, rdx
    r12 = v10886;

    // 0x18014b31a: imul rcx, r13
    rcx = t401;

    // 0x18014b328: xor rdx, rcx
    rdx = t402;

    // 0x18014b32b: mov rcx, rdx
    rcx = v10941;

    // 0x18014b32e: sub rcx, rbp
    rcx = v10948;

    // 0x18014b331: add rbp, r9
    rbp = v10906;

    // 0x18014b337: cmovbe rbp, r12
    rbp = t403;

    // 0x18014b33e: cmova rbp, rdx
    rbp = t404;

    // 0x18014b342: mov rdx, rbp
    rdx = v10984;

    // 0x18014b345: mov ecx, eax
    rcx = t405;

    // 0x18014b347: shl rdx, cl
    rdx = t406;

    // 0x18014b354: imul rax, r13
    rax = t407;

    // 0x18014b367: xor rcx, r10
    rcx = t408;

    // 0x18014b36a: xor rcx, rax
    rcx = t409;

    // 0x18014b377: imul rax, r13
    rax = t410;

    // 0x18014b382: sub r8, rax
    r8 = t411;

    // 0x18014b385: call r8
    rsp = 0x7fff001fef88;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t412;
    *(uint8_t*)0x7fff001fee4e = t413;
    *(uint8_t*)0x7fff001fee4d = t414;
    *(uint8_t*)0x7fff001fee4c = t415;
    *(uint8_t*)0x7fff001fee4b = t416;
    *(uint8_t*)0x7fff001fee4a = t417;
    *(uint8_t*)0x7fff001fee49 = t418;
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
    *(uint8_t*)0x7fff001fee7f = t419;
    *(uint8_t*)0x7fff001fee7e = t420;
    *(uint8_t*)0x7fff001fee7d = t421;
    *(uint8_t*)0x7fff001fee7c = t422;
    *(uint8_t*)0x7fff001fee7b = t423;
    *(uint8_t*)0x7fff001fee7a = t424;
    *(uint8_t*)0x7fff001fee79 = t425;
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
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t426;
    *(uint8_t*)0x7fff001fee26 = t427;
    *(uint8_t*)0x7fff001fee25 = t428;
    *(uint8_t*)0x7fff001fee24 = t429;
    *(uint8_t*)0x7fff001fee23 = t430;
    *(uint8_t*)0x7fff001fee22 = t431;
    *(uint8_t*)0x7fff001fee21 = t432;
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
    *(uint8_t*)0x7fff001feebf = t433;
    *(uint8_t*)0x7fff001feebe = t434;
    *(uint8_t*)0x7fff001feebd = t435;
    *(uint8_t*)0x7fff001feebc = t436;
    *(uint8_t*)0x7fff001feebb = t437;
    *(uint8_t*)0x7fff001feeba = t438;
    *(uint8_t*)0x7fff001feeb9 = t439;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t440;
    *(uint8_t*)0x7fff001feec6 = t441;
    *(uint8_t*)0x7fff001feec5 = t442;
    *(uint8_t*)0x7fff001feec4 = t443;
    *(uint8_t*)0x7fff001feec3 = t444;
    *(uint8_t*)0x7fff001feec2 = t445;
    *(uint8_t*)0x7fff001feec1 = t446;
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
    *(uint8_t*)0x7fff001feee7 = t447;
    *(uint8_t*)0x7fff001feee6 = t448;
    *(uint8_t*)0x7fff001feee5 = t449;
    *(uint8_t*)0x7fff001feee4 = t450;
    *(uint8_t*)0x7fff001feee3 = t451;
    *(uint8_t*)0x7fff001feee2 = t452;
    *(uint8_t*)0x7fff001feee1 = t453;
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
    *(uint8_t*)0x7fff001feeff = t454;
    *(uint8_t*)0x7fff001feefe = t455;
    *(uint8_t*)0x7fff001feefd = t456;
    *(uint8_t*)0x7fff001feefc = t457;
    *(uint8_t*)0x7fff001feefb = t458;
    *(uint8_t*)0x7fff001feefa = t459;
    *(uint8_t*)0x7fff001feef9 = t460;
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
    *(uint8_t*)0x7fff001fef0f = t461;
    *(uint8_t*)0x7fff001fef0e = t462;
    *(uint8_t*)0x7fff001fef0d = t463;
    *(uint8_t*)0x7fff001fef0c = t464;
    *(uint8_t*)0x7fff001fef0b = t465;
    *(uint8_t*)0x7fff001fef0a = t466;
    *(uint8_t*)0x7fff001fef09 = t467;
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
    *(uint8_t*)0x7fff001fef37 = t468;
    *(uint8_t*)0x7fff001fef36 = t469;
    *(uint8_t*)0x7fff001fef35 = t470;
    *(uint8_t*)0x7fff001fef34 = t471;
    *(uint8_t*)0x7fff001fef33 = t472;
    *(uint8_t*)0x7fff001fef32 = t473;
    *(uint8_t*)0x7fff001fef31 = t474;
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
    *(uint8_t*)0x7fff001fef67 = t475;
    *(uint8_t*)0x7fff001fef66 = t476;
    *(uint8_t*)0x7fff001fef65 = t477;
    *(uint8_t*)0x7fff001fef64 = t478;
    *(uint8_t*)0x7fff001fef63 = t479;
    *(uint8_t*)0x7fff001fef62 = t480;
    *(uint8_t*)0x7fff001fef61 = t481;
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
    *(uint8_t*)0x7fff001fef7f = t482;
    *(uint8_t*)0x7fff001fef7e = t483;
    *(uint8_t*)0x7fff001fef7d = t484;
    *(uint8_t*)0x7fff001fef7c = t485;
    *(uint8_t*)0x7fff001fef7b = t486;
    *(uint8_t*)0x7fff001fef7a = t487;
    *(uint8_t*)0x7fff001fef79 = t488;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x180390210: movups xmmword ptr [rsp + 0x158], xmm6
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
    *(uint8_t*)0x7fff001fefbf = t489;
    *(uint8_t*)0x7fff001fefbe = t490;
    *(uint8_t*)0x7fff001fefbd = t491;
    *(uint8_t*)0x7fff001fefbc = t492;
    *(uint8_t*)0x7fff001fefbb = t493;
    *(uint8_t*)0x7fff001fefba = t494;
    *(uint8_t*)0x7fff001fefb9 = t495;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x18039c801: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180a3e343: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180a3e354: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x181489ff1: push rbp
    *(uint8_t*)0x7fff001fee37 = t489;
    *(uint8_t*)0x7fff001fee36 = t490;
    *(uint8_t*)0x7fff001fee35 = t491;
    *(uint8_t*)0x7fff001fee34 = t492;
    *(uint8_t*)0x7fff001fee33 = t493;
    *(uint8_t*)0x7fff001fee32 = t494;
    *(uint8_t*)0x7fff001fee31 = t495;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x18148a000: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x6b;
    *(uint8_t*)0x7fff001fed66 = 0x6e;
    *(uint8_t*)0x7fff001fed65 = 0xac;
    *(uint8_t*)0x7fff001fed64 = 0xf9;
    *(uint8_t*)0x7fff001fed63 = 0x7b;
    *(uint8_t*)0x7fff001fed62 = 0x16;
    *(uint8_t*)0x7fff001fed61 = 0x57;
    *(uint64_t*)0x7fff001fed60 = v2792;

    // 0x18148a00c: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t496;
    *(uint8_t*)0x7fff001fee0e = t497;
    *(uint8_t*)0x7fff001fee0d = t498;
    *(uint8_t*)0x7fff001fee0c = t499;
    *(uint8_t*)0x7fff001fee0b = t500;
    *(uint8_t*)0x7fff001fee0a = t501;
    *(uint8_t*)0x7fff001fee09 = t502;
    *(uint64_t*)0x7fff001fee08 = v2805;

    // 0x18148a015: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t503;
    *(uint8_t*)0x7fff001fedce = t504;
    *(uint8_t*)0x7fff001fedcd = t505;
    *(uint8_t*)0x7fff001fedcc = t506;
    *(uint8_t*)0x7fff001fedcb = t507;
    *(uint8_t*)0x7fff001fedca = t508;
    *(uint8_t*)0x7fff001fedc9 = t509;
    *(uint64_t*)0x7fff001fedc8 = v2818;

    // 0x18148a038: cmp r11, rax
    *(bytes<0>*)<sym> = 0x34011131b81c1859;

    // 0x18148a04d: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x34011131b81c185a;

    // 0x18148a053: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v2875;

    // 0x18148a087: mov qword ptr [rbp - 0x1c8], rdi
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x1;
    *(uint8_t*)0x7fff001fec6b = 0x7f;
    *(uint8_t*)0x7fff001fec6a = 0xff;
    *(uint8_t*)0x7fff001fec69 = 0xb6;
    *(uint64_t*)0x7fff001fec68 = v2924;

    // 0x18148a09d: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t510;
    *(uint8_t*)0x7fff001fedc6 = t511;
    *(uint8_t*)0x7fff001fedc5 = t512;
    *(uint8_t*)0x7fff001fedc4 = t513;
    *(uint8_t*)0x7fff001fedc3 = t514;
    *(uint8_t*)0x7fff001fedc2 = t515;
    *(uint8_t*)0x7fff001fedc1 = t516;
    *(uint64_t*)0x7fff001fedc0 = v2957;

    // 0x18148a0b2: mov qword ptr [rbp - 0x170], rax
    *(uint8_t*)0x7fff001fecc7 = t517;
    *(uint8_t*)0x7fff001fecc6 = t518;
    *(uint8_t*)0x7fff001fecc5 = t519;
    *(uint8_t*)0x7fff001fecc4 = t520;
    *(uint8_t*)0x7fff001fecc3 = t521;
    *(uint8_t*)0x7fff001fecc2 = t522;
    *(uint8_t*)0x7fff001fecc1 = t523;
    *(uint64_t*)0x7fff001fecc0 = v2972;

    // 0x18148a0c1: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = t524;
    *(uint8_t*)0x7fff001fece6 = t525;
    *(uint8_t*)0x7fff001fece5 = t526;
    *(uint8_t*)0x7fff001fece4 = t527;
    *(uint8_t*)0x7fff001fece3 = t528;
    *(uint8_t*)0x7fff001fece2 = t529;
    *(uint8_t*)0x7fff001fece1 = t530;
    *(uint64_t*)0x7fff001fece0 = v2985;

    // 0x18148a0d8: mov qword ptr [rbp - 0x188], rdi
    *(uint8_t*)0x7fff001fecaf = t531;
    *(uint8_t*)0x7fff001fecae = t532;
    *(uint8_t*)0x7fff001fecad = t533;
    *(uint8_t*)0x7fff001fecac = t534;
    *(uint8_t*)0x7fff001fecab = t535;
    *(uint8_t*)0x7fff001fecaa = t536;
    *(uint8_t*)0x7fff001feca9 = t537;
    *(uint64_t*)0x7fff001feca8 = v3000;

    // 0x18148a0e7: mov qword ptr [rbp - 0x190], rdi
    *(uint8_t*)0x7fff001feca7 = t538;
    *(uint8_t*)0x7fff001feca6 = t539;
    *(uint8_t*)0x7fff001feca5 = t540;
    *(uint8_t*)0x7fff001feca4 = t541;
    *(uint8_t*)0x7fff001feca3 = t542;
    *(uint8_t*)0x7fff001feca2 = t543;
    *(uint8_t*)0x7fff001feca1 = t544;
    *(uint64_t*)0x7fff001feca0 = v3013;

    // 0x18148a0f6: mov qword ptr [rbp - 0x198], rdi
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x60;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x4;
    *(uint64_t*)0x7fff001fec98 = v3026;

    // 0x18148a105: mov qword ptr [rbp - 0x1a0], rdi
    *(uint8_t*)0x7fff001fec97 = t545;
    *(uint8_t*)0x7fff001fec96 = t546;
    *(uint8_t*)0x7fff001fec95 = t547;
    *(uint8_t*)0x7fff001fec94 = t548;
    *(uint8_t*)0x7fff001fec93 = t549;
    *(uint8_t*)0x7fff001fec92 = t550;
    *(uint8_t*)0x7fff001fec91 = t551;
    *(uint64_t*)0x7fff001fec90 = v3039;

    // 0x18148a114: mov qword ptr [rbp - 0x1a8], rdi
    *(uint8_t*)0x7fff001fec8f = t552;
    *(uint8_t*)0x7fff001fec8e = t553;
    *(uint8_t*)0x7fff001fec8d = t554;
    *(uint8_t*)0x7fff001fec8c = t555;
    *(uint8_t*)0x7fff001fec8b = t556;
    *(uint8_t*)0x7fff001fec8a = t557;
    *(uint8_t*)0x7fff001fec89 = t558;
    *(uint64_t*)0x7fff001fec88 = v3052;

    // 0x18148a123: mov qword ptr [rbp - 0x1b0], rdi
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v3065;

    // 0x18148a132: mov qword ptr [rbp - 0x1b8], rdi
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint64_t*)0x7fff001fec78 = v3078;

    // 0x18148a141: mov qword ptr [rbp - 0xc8], r14
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v3091;

    // 0x18148a150: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t559;
    *(uint8_t*)0x7fff001fed9e = t560;
    *(uint8_t*)0x7fff001fed9d = t561;
    *(uint8_t*)0x7fff001fed9c = t562;
    *(uint8_t*)0x7fff001fed9b = t563;
    *(uint8_t*)0x7fff001fed9a = t564;
    *(uint8_t*)0x7fff001fed99 = t565;
    *(uint64_t*)0x7fff001fed98 = v3104;

    // 0x18148a161: mov byte ptr [rdi + rsi], cl
    *(uint8_t*)0x7fff001fec50 = t566;
    *(uint8_t*)0x7fff001fec50 = t566;

    // 0x18148a194: cmp r11, rdi
    *(bytes<0>*)<sym> = 0x20f2108a2d55075f;

    // 0x18148a19a: mov byte ptr [rbp - 5], cl
    *(uint8_t*)0x7fff001fee2b = 0x0;

    // 0x18148a1aa: cmp r11, rdi
    *(bytes<0>*)<sym> = 0x20f2108a2d550760;

    // 0x18148a1b1: mov qword ptr [rbp - 0x78], r10
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v3195;

    // 0x18148a1cf: movdqu xmm0, xmmword ptr [r9 + r8]
    *(bytes<0>*)<sym> = t567;

    // 0x18148a20d: mov qword ptr [rbp - 0x180], r8
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v3293;

    // 0x18148a24c: mov qword ptr [rbp - 0x1c0], r8
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint64_t*)0x7fff001fec70 = v3357;

    // 0x18148a28b: mov qword ptr [rbp - 0x130], r8
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v3421;

    // 0x18148a2ca: mov qword ptr [rbp - 0x178], r8
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v3485;

    // 0x18148a309: mov qword ptr [rbp - 0x168], r8
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v3549;

    // 0x18148a348: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v3613;

    // 0x18148a366: cmp r11, rdi
    *(bytes<0>*)<sym> = 0xab35da709dbadf2f;

    // 0x18148a369: setb byte ptr [rbp - 4]
    *(uint8_t*)0x7fff001fee2c = 0x1;

    // 0x18148a37a: cmp r11, rdi
    *(bytes<0>*)<sym> = 0xab35da709dbadf30;

    // 0x18148a3b2: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v3719;

    // 0x18148a3da: mov qword ptr [rbp - 0x80], r13
    *(uint8_t*)0x7fff001fedb7 = t568;
    *(uint8_t*)0x7fff001fedb6 = t569;
    *(uint8_t*)0x7fff001fedb5 = t570;
    *(uint8_t*)0x7fff001fedb4 = t571;
    *(uint8_t*)0x7fff001fedb3 = t572;
    *(uint8_t*)0x7fff001fedb2 = t573;
    *(uint8_t*)0x7fff001fedb1 = t574;
    *(uint64_t*)0x7fff001fedb0 = v2888;

    // 0x18148a426: mov dword ptr [r9 + r8], r14d
    *(uint8_t*)0x7fff001ff053 = 0x0;
    *(uint8_t*)0x7fff001ff052 = 0x0;
    *(uint8_t*)0x7fff001ff051 = 0x0;
    *(uint8_t*)0x7fff001ff050 = 0x0;
    *(uint32_t*)0x7fff001ff050 = 0x0;

    // 0x18148a45e: mov dword ptr [r9 + r8], edx
    *(uint8_t*)0x7fff001ff057 = 0x0;
    *(uint8_t*)0x7fff001ff056 = 0x0;
    *(uint8_t*)0x7fff001ff055 = 0x0;
    *(uint8_t*)0x7fff001ff054 = 0x0;
    *(uint32_t*)0x7fff001ff054 = 0x0;

    // 0x18148a496: mov dword ptr [r8 + rdx], ecx
    *(uint8_t*)0x7fff001ff05b = 0x0;
    *(uint8_t*)0x7fff001ff05a = 0x0;
    *(uint8_t*)0x7fff001ff059 = 0x0;
    *(uint8_t*)0x7fff001ff058 = 0x0;
    *(uint32_t*)0x7fff001ff058 = 0x0;

    // 0x18148a4bb: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x7f;
    *(uint8_t*)0x7fff001fed0c = 0xff;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x1f;
    *(uint8_t*)0x7fff001fed09 = 0xf0;
    *(uint64_t*)0x7fff001fed08 = v2998;

    // 0x18148a4c8: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v4018;

    // 0x18148a539: mov qword ptr [rbp - 0x48], r11
    *(uint8_t*)0x7fff001fedef = 0x76;
    *(uint8_t*)0x7fff001fedee = 0x34;
    *(uint8_t*)0x7fff001feded = 0x8b;
    *(uint8_t*)0x7fff001fedec = 0x2e;
    *(uint8_t*)0x7fff001fedeb = 0xb5;
    *(uint8_t*)0x7fff001fedea = 0xdc;
    *(uint8_t*)0x7fff001fede9 = 0xc5;
    *(uint64_t*)0x7fff001fede8 = v2831;

    // 0x18148a58f: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t575;
    *(uint8_t*)0x7fff001fedfe = t576;
    *(uint8_t*)0x7fff001fedfd = t577;
    *(uint8_t*)0x7fff001fedfc = t578;
    *(uint8_t*)0x7fff001fedfb = t579;
    *(uint8_t*)0x7fff001fedfa = t580;
    *(uint8_t*)0x7fff001fedf9 = t581;
    *(uint64_t*)0x7fff001fedf8 = v4244;

    // 0x18148a593: movzx r10d, r14b
    *(bytes<0>*)<sym> = t582;
    *(bytes<0>*)<sym> = t583;

    // 0x18148a6ab: mov qword ptr [rbp - 0x90], r15
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v3666;

    // 0x18148a6bd: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = t584;
    *(uint8_t*)0x7fff001fecd6 = t585;
    *(uint8_t*)0x7fff001fecd5 = t586;
    *(uint8_t*)0x7fff001fecd4 = t587;
    *(uint8_t*)0x7fff001fecd3 = t588;
    *(uint8_t*)0x7fff001fecd2 = t589;
    *(uint8_t*)0x7fff001fecd1 = t590;
    *(uint64_t*)0x7fff001fecd0 = v4603;

    // 0x18148a6f3: mov qword ptr [rbp - 0x88], r12
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x7f;
    *(uint8_t*)0x7fff001fedac = 0xff;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x1f;
    *(uint8_t*)0x7fff001feda9 = 0xee;
    *(uint64_t*)0x7fff001feda8 = v2673;

    // 0x18148a71b: cmp r12, rcx
    *(bytes<0>*)<sym> = t591;

    // 0x18148a722: and r9d, r14d
    *(bytes<0>*)<sym> = t592;

    // 0x18148a76e: mov qword ptr [rbp - 0x138], r10
    *(uint8_t*)0x7fff001fecff = t593;
    *(uint8_t*)0x7fff001fecfe = t594;
    *(uint8_t*)0x7fff001fecfd = t595;
    *(uint8_t*)0x7fff001fecfc = t596;
    *(uint8_t*)0x7fff001fecfb = t597;
    *(uint8_t*)0x7fff001fecfa = t598;
    *(uint8_t*)0x7fff001fecf9 = t599;
    *(uint64_t*)0x7fff001fecf8 = v4265;

    // 0x18148a7e4: cmp r12, rcx
    *(bytes<0>*)<sym> = t600;

    // 0x18148a7ef: and eax, r11d
    *(bytes<0>*)<sym> = t601;

    // 0x18148a821: or r10d, r9d
    *(bytes<0>*)<sym> = t602;

    // 0x18148a824: mov qword ptr [rbp - 0x140], r10
    *(uint8_t*)0x7fff001fecf7 = t603;
    *(uint8_t*)0x7fff001fecf6 = t604;
    *(uint8_t*)0x7fff001fecf5 = t605;
    *(uint8_t*)0x7fff001fecf4 = t606;
    *(uint8_t*)0x7fff001fecf3 = t607;
    *(uint8_t*)0x7fff001fecf2 = t608;
    *(uint8_t*)0x7fff001fecf1 = t609;
    *(uint64_t*)0x7fff001fecf0 = v5025;

    // 0x18148a86c: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v5113;

    // 0x18148a915: movups xmmword ptr [rcx + rax], xmm1
    *(uint8_t*)0x7fff001ff06f = 0x0;
    *(uint8_t*)0x7fff001ff06e = 0x0;
    *(uint8_t*)0x7fff001ff06d = 0x0;
    *(uint8_t*)0x7fff001ff06c = 0x0;
    *(uint8_t*)0x7fff001ff06b = 0x0;
    *(uint8_t*)0x7fff001ff06a = 0x0;
    *(uint8_t*)0x7fff001ff069 = 0x0;
    *(uint8_t*)0x7fff001ff068 = 0x0;
    *(uint8_t*)0x7fff001ff067 = 0x0;
    *(uint8_t*)0x7fff001ff066 = 0x0;
    *(uint8_t*)0x7fff001ff065 = 0x0;
    *(uint8_t*)0x7fff001ff064 = 0x0;
    *(uint8_t*)0x7fff001ff063 = 0x0;
    *(uint8_t*)0x7fff001ff062 = 0x0;
    *(uint8_t*)0x7fff001ff061 = 0x0;
    *(uint128_t*)0x7fff001ff060 = 0x0;

    // 0x18148a935: cmp r13, rcx
    *(bytes<0>*)<sym> = t610;

    // 0x18148a94a: setne byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = t611;
    *(uint8_t*)0x7fff001fee2e = t611;

    // 0x18148a973: movzx eax, r15b
    *(bytes<0>*)<sym> = t612;
    *(bytes<0>*)<sym> = t613;

    // 0x18148a977: and r8d, eax
    *(bytes<0>*)<sym> = t614;

    // 0x18148a97a: mov qword ptr [rbp - 0xc0], r8
    *(uint8_t*)0x7fff001fed77 = t615;
    *(uint8_t*)0x7fff001fed76 = t616;
    *(uint8_t*)0x7fff001fed75 = t617;
    *(uint8_t*)0x7fff001fed74 = t618;
    *(uint8_t*)0x7fff001fed73 = t619;
    *(uint8_t*)0x7fff001fed72 = t620;
    *(uint8_t*)0x7fff001fed71 = t621;
    *(uint64_t*)0x7fff001fed70 = v5413;

    // 0x18148a98b: mov qword ptr [rbp - 0x148], r10
    *(uint8_t*)0x7fff001fecef = t622;
    *(uint8_t*)0x7fff001fecee = t623;
    *(uint8_t*)0x7fff001feced = t624;
    *(uint8_t*)0x7fff001fecec = t625;
    *(uint8_t*)0x7fff001feceb = t626;
    *(uint8_t*)0x7fff001fecea = t627;
    *(uint8_t*)0x7fff001fece9 = t628;
    *(uint64_t*)0x7fff001fece8 = v5442;

    // 0x18148a9af: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = t629;
    *(uint8_t*)0x7fff001fed46 = t630;
    *(uint8_t*)0x7fff001fed45 = t631;
    *(uint8_t*)0x7fff001fed44 = t632;
    *(uint8_t*)0x7fff001fed43 = t633;
    *(uint8_t*)0x7fff001fed42 = t634;
    *(uint8_t*)0x7fff001fed41 = t635;
    *(uint64_t*)0x7fff001fed40 = v5492;

    // 0x18148a9be: mov byte ptr [rbp - 1], al
    *(uint8_t*)0x7fff001fee2f = 0x4;

    // 0x18148a9d0: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t636;
    *(uint8_t*)0x7fff001fee26 = t637;
    *(uint8_t*)0x7fff001fee25 = t638;
    *(uint8_t*)0x7fff001fee24 = t639;
    *(uint8_t*)0x7fff001fee23 = t640;
    *(uint8_t*)0x7fff001fee22 = t641;
    *(uint8_t*)0x7fff001fee21 = t642;
    *(uint64_t*)0x7fff001fee20 = v5539;

    // 0x18148a9d7: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5558;

    // 0x18148a9e5: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t643;
    *(uint8_t*)0x7fff001fed4e = t644;
    *(uint8_t*)0x7fff001fed4d = t645;
    *(uint8_t*)0x7fff001fed4c = t646;
    *(uint8_t*)0x7fff001fed4b = t647;
    *(uint8_t*)0x7fff001fed4a = t648;
    *(uint8_t*)0x7fff001fed49 = t649;
    *(uint64_t*)0x7fff001fed48 = v5573;

    // 0x18148aa01: mov dword ptr [rbp - 0xa4], edx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint32_t*)0x7fff001fed8c = 0x0;

    // 0x18148aa16: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v5592;

    // 0x18148aa2f: cmp ecx, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18148aa37: test ebx, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18148aa65: test esi, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18148aa79: cmp edx, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18148aa7f: test ebx, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18148ab15: mov qword ptr [rbp - 0x108], rsi
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v6012;

    // 0x18148ab22: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v6030;

    // 0x18148ab65: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v6105;

    // 0x18148ab6f: mov byte ptr [rbp - 3], bl
    *(uint8_t*)0x7fff001fee2d = 0x1;

    // 0x18148abb8: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v6212;

    // 0x18148abc4: mov dword ptr [rbp - 0xa8], ecx
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint8_t*)0x7fff001fed88 = 0x1;
    *(uint32_t*)0x7fff001fed88 = 0x1;

    // 0x18148ac15: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6329;

    // 0x18148ac1d: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = t650;
    *(uint8_t*)0x7fff001fed56 = t651;
    *(uint8_t*)0x7fff001fed55 = t652;
    *(uint8_t*)0x7fff001fed54 = t653;
    *(uint8_t*)0x7fff001fed53 = t654;
    *(uint8_t*)0x7fff001fed52 = t655;
    *(uint8_t*)0x7fff001fed51 = t656;
    *(uint64_t*)0x7fff001fed50 = v6347;

    // 0x18148ac30: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t657;
    *(uint8_t*)0x7fff001fee26 = t658;
    *(uint8_t*)0x7fff001fee25 = t659;
    *(uint8_t*)0x7fff001fee24 = t660;
    *(uint8_t*)0x7fff001fee23 = t661;
    *(uint8_t*)0x7fff001fee22 = t662;
    *(uint8_t*)0x7fff001fee21 = t663;
    *(uint64_t*)0x7fff001fee20 = v6371;

    // 0x18148ac44: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6400;

    // 0x18148ac4c: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v6413;

    // 0x18148ac5a: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v6430;

    // 0x18148ac77: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v6456;

    // 0x18148ac8e: mov dword ptr [rbp - 0xa0], eax
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint8_t*)0x7fff001fed90 = 0x0;
    *(uint32_t*)0x7fff001fed90 = 0x0;

    // 0x18148ac9a: mov dword ptr [rbp - 0x9c], eax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint32_t*)0x7fff001fed94 = 0x0;

    // 0x18148aca7: test eax, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18148acbc: test edx, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18148accf: mov qword ptr [rbp - 0xb8], r14
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v5358;

    // 0x18148acf7: cmp edx, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18148ad0e: cmp r11d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18148ad16: test eax, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18148ad3b: cmp ecx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x18148ad46: test eax, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18148ad5b: test dword ptr [rbp - 0xa4], 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18148ad74: test esi, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18148ad91: cmp dword ptr [rbp - 0x9c], r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18148ada8: cmp dword ptr [rbp - 0xa0], r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18148adb6: test esi, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18148af45: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v7470;

    // 0x18148af4c: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = t664;
    *(uint8_t*)0x7fff001fee06 = t665;
    *(uint8_t*)0x7fff001fee05 = t666;
    *(uint8_t*)0x7fff001fee04 = t667;
    *(uint8_t*)0x7fff001fee03 = t668;
    *(uint8_t*)0x7fff001fee02 = t669;
    *(uint8_t*)0x7fff001fee01 = t670;
    *(uint64_t*)0x7fff001fee00 = v7494;

    // 0x18148af7a: movzx eax, al
    *(bytes<0>*)<sym> = t671;
    *(bytes<0>*)<sym> = t672;

    // 0x18148af7d: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t673;
    *(uint8_t*)0x7fff001fedd6 = t674;
    *(uint8_t*)0x7fff001fedd5 = t675;
    *(uint8_t*)0x7fff001fedd4 = t676;
    *(uint8_t*)0x7fff001fedd3 = t677;
    *(uint8_t*)0x7fff001fedd2 = t678;
    *(uint8_t*)0x7fff001fedd1 = t679;
    *(uint64_t*)0x7fff001fedd0 = v7577;

    // 0x18148af92: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t680;
    *(uint8_t*)0x7fff001fedde = t681;
    *(uint8_t*)0x7fff001feddd = t682;
    *(uint8_t*)0x7fff001feddc = t683;
    *(uint8_t*)0x7fff001feddb = t684;
    *(uint8_t*)0x7fff001fedda = t685;
    *(uint8_t*)0x7fff001fedd9 = t686;
    *(uint64_t*)0x7fff001fedd8 = v7606;

    // 0x18148af99: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v7568;

    // 0x18148afcc: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t687;
    *(uint8_t*)0x7fff001fee0e = t688;
    *(uint8_t*)0x7fff001fee0d = t689;
    *(uint8_t*)0x7fff001fee0c = t690;
    *(uint8_t*)0x7fff001fee0b = t691;
    *(uint8_t*)0x7fff001fee0a = t692;
    *(uint8_t*)0x7fff001fee09 = t693;
    *(uint64_t*)0x7fff001fee08 = v7685;

    // 0x18148b021: mov r8d, ecx
    *(bytes<0>*)<sym> = t694;

    // 0x18148b029: and r8d, esi
    *(bytes<0>*)<sym> = t695;

    // 0x18148b02c: lea r10d, [rax + rcx]
    *(bytes<0>*)<sym> = t696;

    // 0x18148b030: and r10d, esi
    *(bytes<0>*)<sym> = t697;

    // 0x18148b03d: mov edx, r9d
    *(bytes<0>*)<sym> = t698;

    // 0x18148b040: and edx, esi
    *(bytes<0>*)<sym> = t699;

    // 0x18148b050: cmp r8d, r10d
    *(bytes<0>*)<sym> = t700;

    // 0x18148b056: add esi, ecx
    *(bytes<0>*)<sym> = t701;

    // 0x18148b058: add r9d, esi
    *(bytes<0>*)<sym> = t702;

    // 0x18148b076: and r8d, ebx
    *(bytes<0>*)<sym> = t703;

    // 0x18148b079: cmp edx, r8d
    *(bytes<0>*)<sym> = t704;

    // 0x18148b07f: test esi, 0xfffffff
    *(bytes<0>*)<sym> = t705;

    // 0x18148b090: movzx eax, cl
    *(bytes<0>*)<sym> = t706;
    *(bytes<0>*)<sym> = t707;

    // 0x18148b0a7: mov qword ptr [rbp - 0x40], r10
    *(uint8_t*)0x7fff001fedf7 = t708;
    *(uint8_t*)0x7fff001fedf6 = t709;
    *(uint8_t*)0x7fff001fedf5 = t710;
    *(uint8_t*)0x7fff001fedf4 = t711;
    *(uint8_t*)0x7fff001fedf3 = t712;
    *(uint8_t*)0x7fff001fedf2 = t713;
    *(uint8_t*)0x7fff001fedf1 = t714;
    *(uint64_t*)0x7fff001fedf0 = v7995;

    // 0x18148b0d4: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = t715;
    *(uint8_t*)0x7fff001fedce = t716;
    *(uint8_t*)0x7fff001fedcd = t717;
    *(uint8_t*)0x7fff001fedcc = t718;
    *(uint8_t*)0x7fff001fedcb = t719;
    *(uint8_t*)0x7fff001fedca = t720;
    *(uint8_t*)0x7fff001fedc9 = t721;
    *(uint64_t*)0x7fff001fedc8 = v8055;

    // 0x18148b124: cmp r9d, edx
    *(bytes<0>*)<sym> = 0xffffffb0;

    // 0x18148b148: cmp esi, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18148b14f: test r8d, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18148b1bf: and ecx, r13d
    *(bytes<0>*)<sym> = t722;

    // 0x18148b1c2: add ecx, ecx
    *(bytes<0>*)<sym> = t723;

    // 0x18148b1c4: lea r11d, [rdx + r13]
    *(bytes<0>*)<sym> = t724;

    // 0x18148b1cb: sub r11d, ecx
    *(bytes<0>*)<sym> = t725;

    // 0x18148b1dc: and edi, ecx
    *(bytes<0>*)<sym> = t726;

    // 0x18148b1e2: and eax, ebx
    *(bytes<0>*)<sym> = t727;

    // 0x18148b1e4: and r11d, ebx
    *(bytes<0>*)<sym> = t728;

    // 0x18148b1fb: add r15d, r14d
    *(bytes<0>*)<sym> = t729;

    // 0x18148b201: cmp ecx, eax
    *(bytes<0>*)<sym> = t730;

    // 0x18148b20a: cmp r11d, eax
    *(bytes<0>*)<sym> = t731;

    // 0x18148b211: add r15d, r8d
    *(bytes<0>*)<sym> = t732;

    // 0x18148b217: and ecx, ebx
    *(bytes<0>*)<sym> = t733;

    // 0x18148b219: sub r15d, edi
    *(bytes<0>*)<sym> = t734;

    // 0x18148b21c: sub r15d, r9d
    *(bytes<0>*)<sym> = t735;

    // 0x18148b21f: and ebx, r15d
    *(bytes<0>*)<sym> = t736;

    // 0x18148b237: and eax, edx
    *(bytes<0>*)<sym> = t737;

    // 0x18148b244: cmp r12d, ecx
    *(bytes<0>*)<sym> = t738;

    // 0x18148b24b: add r14d, r8d
    *(bytes<0>*)<sym> = t739;

    // 0x18148b24e: test r14d, 0xfffffff
    *(bytes<0>*)<sym> = t740;

    // 0x18148b25f: cmp ebx, ecx
    *(bytes<0>*)<sym> = t741;

    // 0x18148b264: add edi, r9d
    *(bytes<0>*)<sym> = t742;

    // 0x18148b267: neg edi
    *(bytes<0>*)<sym> = t743;

    // 0x18148b269: test edi, 0xfffffff
    *(bytes<0>*)<sym> = t744;

    // 0x18148b292: movzx eax, r15b
    *(bytes<0>*)<sym> = t745;
    *(bytes<0>*)<sym> = t746;

    // 0x18148b2c5: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = 0x2f;
    *(uint8_t*)0x7fff001fedc6 = 0x62;
    *(uint8_t*)0x7fff001fedc5 = 0x85;
    *(uint8_t*)0x7fff001fedc4 = 0x5c;
    *(uint8_t*)0x7fff001fedc3 = 0xdc;
    *(uint8_t*)0x7fff001fedc2 = 0x26;
    *(uint8_t*)0x7fff001fedc1 = 0xb9;
    *(uint64_t*)0x7fff001fedc0 = v8813;

    // 0x18148b35c: mov qword ptr [r12], r13
    *(uint8_t*)0x7fff001fee47 = t747;
    *(uint8_t*)0x7fff001fee46 = t748;
    *(uint8_t*)0x7fff001fee45 = t749;
    *(uint8_t*)0x7fff001fee44 = t750;
    *(uint8_t*)0x7fff001fee43 = t751;
    *(uint8_t*)0x7fff001fee42 = t752;
    *(uint8_t*)0x7fff001fee41 = t753;
    *(uint64_t*)0x7fff001fee40 = v9015;

    // 0x18148b364: mov qword ptr [r12 + 8], rbx
    *(uint8_t*)0x7fff001fee4f = t754;
    *(uint8_t*)0x7fff001fee4e = t755;
    *(uint8_t*)0x7fff001fee4d = t756;
    *(uint8_t*)0x7fff001fee4c = t757;
    *(uint8_t*)0x7fff001fee4b = t758;
    *(uint8_t*)0x7fff001fee4a = t759;
    *(uint8_t*)0x7fff001fee49 = t760;
    *(uint64_t*)0x7fff001fee48 = v9028;

    // 0x18148b36d: mov qword ptr [r12 + 0x38], rbx
    *(uint8_t*)0x7fff001fee7f = t761;
    *(uint8_t*)0x7fff001fee7e = t762;
    *(uint8_t*)0x7fff001fee7d = t763;
    *(uint8_t*)0x7fff001fee7c = t764;
    *(uint8_t*)0x7fff001fee7b = t765;
    *(uint8_t*)0x7fff001fee7a = t766;
    *(uint8_t*)0x7fff001fee79 = t767;
    *(uint64_t*)0x7fff001fee78 = v9041;

    // 0x18148b372: mov qword ptr [r12 + 0x78], rsi
    *(uint8_t*)0x7fff001feebf = t768;
    *(uint8_t*)0x7fff001feebe = t769;
    *(uint8_t*)0x7fff001feebd = t770;
    *(uint8_t*)0x7fff001feebc = t771;
    *(uint8_t*)0x7fff001feebb = t772;
    *(uint8_t*)0x7fff001feeba = t773;
    *(uint8_t*)0x7fff001feeb9 = t774;
    *(uint64_t*)0x7fff001feeb8 = v8353;

    // 0x18148b377: mov qword ptr [r12 + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = t775;
    *(uint8_t*)0x7fff001feec6 = t776;
    *(uint8_t*)0x7fff001feec5 = t777;
    *(uint8_t*)0x7fff001feec4 = t778;
    *(uint8_t*)0x7fff001feec3 = t779;
    *(uint8_t*)0x7fff001feec2 = t780;
    *(uint8_t*)0x7fff001feec1 = t781;
    *(uint64_t*)0x7fff001feec0 = v8944;

    // 0x18148b37f: mov qword ptr [r12 + 0xa0], rdx
    *(uint8_t*)0x7fff001feee7 = t782;
    *(uint8_t*)0x7fff001feee6 = t783;
    *(uint8_t*)0x7fff001feee5 = t784;
    *(uint8_t*)0x7fff001feee4 = t785;
    *(uint8_t*)0x7fff001feee3 = t786;
    *(uint8_t*)0x7fff001feee2 = t787;
    *(uint8_t*)0x7fff001feee1 = t788;
    *(uint64_t*)0x7fff001feee0 = v8888;

    // 0x18148b387: mov qword ptr [r12 + 0xb8], rcx
    *(uint8_t*)0x7fff001feeff = t789;
    *(uint8_t*)0x7fff001feefe = t790;
    *(uint8_t*)0x7fff001feefd = t791;
    *(uint8_t*)0x7fff001feefc = t792;
    *(uint8_t*)0x7fff001feefb = t793;
    *(uint8_t*)0x7fff001feefa = t794;
    *(uint8_t*)0x7fff001feef9 = t795;
    *(uint64_t*)0x7fff001feef8 = v8979;

    // 0x18148b3a9: mov qword ptr [r12 + 0xc8], rax
    *(uint8_t*)0x7fff001fef0f = 0x0;
    *(uint8_t*)0x7fff001fef0e = 0x0;
    *(uint8_t*)0x7fff001fef0d = 0x0;
    *(uint8_t*)0x7fff001fef0c = 0x0;
    *(uint8_t*)0x7fff001fef0b = 0x0;
    *(uint8_t*)0x7fff001fef0a = 0x0;
    *(uint8_t*)0x7fff001fef09 = 0x0;
    *(uint64_t*)0x7fff001fef08 = v9129;

    // 0x18148b3c9: mov qword ptr [r12 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t796;
    *(uint8_t*)0x7fff001fef36 = t797;
    *(uint8_t*)0x7fff001fef35 = t798;
    *(uint8_t*)0x7fff001fef34 = t799;
    *(uint8_t*)0x7fff001fef33 = t800;
    *(uint8_t*)0x7fff001fef32 = t801;
    *(uint8_t*)0x7fff001fef31 = t802;
    *(uint64_t*)0x7fff001fef30 = v9164;

    // 0x18148b3e9: mov qword ptr [r12 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = t803;
    *(uint8_t*)0x7fff001fef3e = t804;
    *(uint8_t*)0x7fff001fef3d = t805;
    *(uint8_t*)0x7fff001fef3c = t806;
    *(uint8_t*)0x7fff001fef3b = t807;
    *(uint8_t*)0x7fff001fef3a = t808;
    *(uint8_t*)0x7fff001fef39 = t809;
    *(uint64_t*)0x7fff001fef38 = v9199;

    // 0x18148b409: mov qword ptr [r12 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t810;
    *(uint8_t*)0x7fff001fef66 = t811;
    *(uint8_t*)0x7fff001fef65 = t812;
    *(uint8_t*)0x7fff001fef64 = t813;
    *(uint8_t*)0x7fff001fef63 = t814;
    *(uint8_t*)0x7fff001fef62 = t815;
    *(uint8_t*)0x7fff001fef61 = t816;
    *(uint64_t*)0x7fff001fef60 = v9234;

    // 0x18148b474: mov qword ptr [r12 + 0x138], rax
    *(uint8_t*)0x7fff001fef7f = t817;
    *(uint8_t*)0x7fff001fef7e = t818;
    *(uint8_t*)0x7fff001fef7d = t819;
    *(uint8_t*)0x7fff001fef7c = t820;
    *(uint8_t*)0x7fff001fef7b = t821;
    *(uint8_t*)0x7fff001fef7a = t822;
    *(uint8_t*)0x7fff001fef79 = t823;
    *(uint64_t*)0x7fff001fef78 = v9370;

    // 0x18148b47c: pshufd xmm1, xmm0, 0xee
    *(bytes<0>*)<sym> = t824;

    // 0x18148b4e7: mov qword ptr [r12 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t825;
    *(uint8_t*)0x7fff001fef96 = t826;
    *(uint8_t*)0x7fff001fef95 = t827;
    *(uint8_t*)0x7fff001fef94 = t828;
    *(uint8_t*)0x7fff001fef93 = t829;
    *(uint8_t*)0x7fff001fef92 = t830;
    *(uint8_t*)0x7fff001fef91 = t831;
    *(uint64_t*)0x7fff001fef90 = v9503;

    // 0x18148b51b: mov qword ptr [r12 + 0x158], rdx
    *(uint8_t*)0x7fff001fef9f = t832;
    *(uint8_t*)0x7fff001fef9e = t833;
    *(uint8_t*)0x7fff001fef9d = t834;
    *(uint8_t*)0x7fff001fef9c = t835;
    *(uint8_t*)0x7fff001fef9b = t836;
    *(uint8_t*)0x7fff001fef9a = t837;
    *(uint8_t*)0x7fff001fef99 = t838;
    *(uint64_t*)0x7fff001fef98 = v9511;

    // 0x18148b545: xor esi, r8d
    *(bytes<0>*)<sym> = t839;

    // 0x18148b548: imul eax, esi
    *(bytes<0>*)<sym> = t840;

    // 0x18148b54b: xor r10d, r9d
    *(bytes<0>*)<sym> = t841;

    // 0x18148b54e: imul edx, r10d
    *(bytes<0>*)<sym> = t842;

    // 0x18148b552: xor edx, eax
    *(bytes<0>*)<sym> = t843;

    // 0x18148b56a: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t844;
    *(uint8_t*)0x7fff001fee0e = t845;
    *(uint8_t*)0x7fff001fee0d = t846;
    *(uint8_t*)0x7fff001fee0c = t847;
    *(uint8_t*)0x7fff001fee0b = t848;
    *(uint8_t*)0x7fff001fee0a = t849;
    *(uint8_t*)0x7fff001fee09 = t850;
    *(uint64_t*)0x7fff001fee08 = v9674;

    // 0x18148b56e: movzx edx, dl
    *(bytes<0>*)<sym> = t851;
    *(bytes<0>*)<sym> = t852;

    // 0x18148b601: mov r11d, eax
    *(bytes<0>*)<sym> = t853;

    // 0x18148b66e: mov qword ptr [r8 + 0x170], rdi
    *(uint8_t*)0x7fff001fefb7 = t854;
    *(uint8_t*)0x7fff001fefb6 = t855;
    *(uint8_t*)0x7fff001fefb5 = t856;
    *(uint8_t*)0x7fff001fefb4 = t857;
    *(uint8_t*)0x7fff001fefb3 = t858;
    *(uint8_t*)0x7fff001fefb2 = t859;
    *(uint8_t*)0x7fff001fefb1 = t860;
    *(uint64_t*)0x7fff001fefb0 = v9941;

    // 0x18148b723: mov qword ptr [r15 + 0x178], rax
    *(uint8_t*)0x7fff001fefbf = t861;
    *(uint8_t*)0x7fff001fefbe = t862;
    *(uint8_t*)0x7fff001fefbd = t863;
    *(uint8_t*)0x7fff001fefbc = t864;
    *(uint8_t*)0x7fff001fefbb = t865;
    *(uint8_t*)0x7fff001fefba = t866;
    *(uint8_t*)0x7fff001fefb9 = t867;
    *(uint64_t*)0x7fff001fefb8 = v10166;

    // 0x18148b78e: mov qword ptr [r15 + 0x198], rsi
    *(uint8_t*)0x7fff001fefdf = t868;
    *(uint8_t*)0x7fff001fefde = t869;
    *(uint8_t*)0x7fff001fefdd = t870;
    *(uint8_t*)0x7fff001fefdc = t871;
    *(uint8_t*)0x7fff001fefdb = t872;
    *(uint8_t*)0x7fff001fefda = t873;
    *(uint8_t*)0x7fff001fefd9 = t874;
    *(uint64_t*)0x7fff001fefd8 = v10277;

    // 0x18148b7bc: mov qword ptr [r15 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v10332;

    // 0x18148b7f9: mov qword ptr [r15 + 0x1a8], rcx
    *(uint8_t*)0x7fff001fefef = t875;
    *(uint8_t*)0x7fff001fefee = t876;
    *(uint8_t*)0x7fff001fefed = t877;
    *(uint8_t*)0x7fff001fefec = t878;
    *(uint8_t*)0x7fff001fefeb = t879;
    *(uint8_t*)0x7fff001fefea = t880;
    *(uint8_t*)0x7fff001fefe9 = t881;
    *(uint64_t*)0x7fff001fefe8 = v10387;

    // 0x1804096b9: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x40;
    *(uint8_t*)0x7fff001fee39 = 0x96;
    *(uint64_t*)0x7fff001fee38 = 0x1804096be;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    *(bytes<0>*)<sym> = t882;

    // 0x1804096c6: call 0x18014b27e
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x40;
    *(uint8_t*)0x7fff001feff9 = 0x96;
    *(uint64_t*)0x7fff001feff8 = 0x1804096cb;

    // 0x18014b27e: push r15
    *(uint8_t*)0x7fff001feff7 = t883;
    *(uint8_t*)0x7fff001feff6 = t884;
    *(uint8_t*)0x7fff001feff5 = t885;
    *(uint8_t*)0x7fff001feff4 = t886;
    *(uint8_t*)0x7fff001feff3 = t887;
    *(uint8_t*)0x7fff001feff2 = t888;
    *(uint8_t*)0x7fff001feff1 = t889;
    *(uint64_t*)0x7fff001feff0 = v10616;

    // 0x18014b280: push r14
    *(uint8_t*)0x7fff001fefef = t890;
    *(uint8_t*)0x7fff001fefee = t891;
    *(uint8_t*)0x7fff001fefed = t892;
    *(uint8_t*)0x7fff001fefec = t893;
    *(uint8_t*)0x7fff001fefeb = t894;
    *(uint8_t*)0x7fff001fefea = t895;
    *(uint8_t*)0x7fff001fefe9 = t896;
    *(uint64_t*)0x7fff001fefe8 = v10620;

    // 0x18014b282: push r13
    *(uint8_t*)0x7fff001fefe7 = t897;
    *(uint8_t*)0x7fff001fefe6 = t898;
    *(uint8_t*)0x7fff001fefe5 = t899;
    *(uint8_t*)0x7fff001fefe4 = t900;
    *(uint8_t*)0x7fff001fefe3 = t901;
    *(uint8_t*)0x7fff001fefe2 = t902;
    *(uint8_t*)0x7fff001fefe1 = t903;
    *(uint64_t*)0x7fff001fefe0 = v10640;

    // 0x18014b284: push r12
    *(uint8_t*)0x7fff001fefdf = t904;
    *(uint8_t*)0x7fff001fefde = t905;
    *(uint8_t*)0x7fff001fefdd = t906;
    *(uint8_t*)0x7fff001fefdc = t907;
    *(uint8_t*)0x7fff001fefdb = t908;
    *(uint8_t*)0x7fff001fefda = t909;
    *(uint8_t*)0x7fff001fefd9 = t910;
    *(uint64_t*)0x7fff001fefd8 = v10630;

    // 0x18014b286: push rsi
    *(uint8_t*)0x7fff001fefd7 = t911;
    *(uint8_t*)0x7fff001fefd6 = t912;
    *(uint8_t*)0x7fff001fefd5 = t913;
    *(uint8_t*)0x7fff001fefd4 = t914;
    *(uint8_t*)0x7fff001fefd3 = t915;
    *(uint8_t*)0x7fff001fefd2 = t916;
    *(uint8_t*)0x7fff001fefd1 = t917;
    *(uint64_t*)0x7fff001fefd0 = v10636;

    // 0x18014b287: push rdi
    *(uint8_t*)0x7fff001fefcf = t918;
    *(uint8_t*)0x7fff001fefce = t919;
    *(uint8_t*)0x7fff001fefcd = t920;
    *(uint8_t*)0x7fff001fefcc = t921;
    *(uint8_t*)0x7fff001fefcb = t922;
    *(uint8_t*)0x7fff001fefca = t923;
    *(uint8_t*)0x7fff001fefc9 = t924;
    *(uint64_t*)0x7fff001fefc8 = v10594;

    // 0x18014b288: push rbp
    *(uint8_t*)0x7fff001fefc7 = t925;
    *(uint8_t*)0x7fff001fefc6 = t926;
    *(uint8_t*)0x7fff001fefc5 = t927;
    *(uint8_t*)0x7fff001fefc4 = t928;
    *(uint8_t*)0x7fff001fefc3 = t929;
    *(uint8_t*)0x7fff001fefc2 = t930;
    *(uint8_t*)0x7fff001fefc1 = t931;
    *(uint64_t*)0x7fff001fefc0 = v10651;

    // 0x18014b289: push rbx
    *(uint8_t*)0x7fff001fefbf = t932;
    *(uint8_t*)0x7fff001fefbe = t933;
    *(uint8_t*)0x7fff001fefbd = t934;
    *(uint8_t*)0x7fff001fefbc = t935;
    *(uint8_t*)0x7fff001fefbb = t936;
    *(uint8_t*)0x7fff001fefba = t937;
    *(uint8_t*)0x7fff001fefb9 = t938;
    *(uint64_t*)0x7fff001fefb8 = v10628;

    // 0x18014b2d0: imul eax, r13d, -0x15
    *(bytes<0>*)<sym> = t939;

    // 0x18014b2d6: mov ecx, eax
    *(bytes<0>*)<sym> = t940;

    // 0x18014b300: mov ecx, eax
    *(bytes<0>*)<sym> = t940;

    // 0x18014b308: mov ecx, edx
    *(bytes<0>*)<sym> = t941;

    // 0x18014b334: cmp rbp, r12
    *(bytes<0>*)<sym> = t942;

    // 0x18014b33b: cmp r9, rcx
    *(bytes<0>*)<sym> = t943;

    // 0x18014b345: mov ecx, eax
    *(bytes<0>*)<sym> = t940;

    // 0x18014b362: mov qword ptr [rsp + 0x20], r10
    *(uint8_t*)0x7fff001fefb7 = t944;
    *(uint8_t*)0x7fff001fefb6 = t945;
    *(uint8_t*)0x7fff001fefb5 = t946;
    *(uint8_t*)0x7fff001fefb4 = t947;
    *(uint8_t*)0x7fff001fefb3 = t948;
    *(uint8_t*)0x7fff001fefb2 = t949;
    *(uint8_t*)0x7fff001fefb1 = t950;
    *(uint64_t*)0x7fff001fefb0 = v10781;

    // 0x18014b385: call r8
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x1;
    *(uint8_t*)0x7fff001fef8b = 0x80;
    *(uint8_t*)0x7fff001fef8a = 0x14;
    *(uint8_t*)0x7fff001fef89 = 0xb3;
    *(uint64_t*)0x7fff001fef88 = 0x18014b388;

    // 0xc7f87bacdd265bca: add byte ptr [rax], al
    *(uint8_t*)0xa1294f0500c780ab = t951;
    *(uint8_t*)0xa1294f0500c780ab = t951;

    // 0xc7f87bacdd265bcc: add byte ptr [rax], al
    *(uint8_t*)0xa1294f0500c780ab = t952;
    *(uint8_t*)0xa1294f0500c780ab = t952;

    // 0xc7f87bacdd265bce: add byte ptr [rax], al
    *(uint8_t*)0xa1294f0500c780ab = t953;
    *(uint8_t*)0xa1294f0500c780ab = t953;

    // 0xc7f87bacdd265bd0: add byte ptr [rax], al
    *(uint8_t*)0xa1294f0500c780ab = t954;
    *(uint8_t*)0xa1294f0500c780ab = t954;

    // 0xc7f87bacdd265bd2: add byte ptr [rax], al
    *(uint8_t*)0xa1294f0500c780ab = t955;
    *(uint8_t*)0xa1294f0500c780ab = t955;

    // 0xc7f87bacdd265bd4: add byte ptr [rax], al
    *(uint8_t*)0xa1294f0500c780ab = t956;
    *(uint8_t*)0xa1294f0500c780ab = t956;

    // 0xc7f87bacdd265bd6: add byte ptr [rax], al
    *(uint8_t*)0xa1294f0500c780ab = t957;
    *(uint8_t*)0xa1294f0500c780ab = t957;

    // 0xc7f87bacdd265bd8: add byte ptr [rax], al
    *(uint8_t*)0xa1294f0500c780ab = t958;
    *(uint8_t*)0xa1294f0500c780ab = t958;

    // 0xc7f87bacdd265bda: add byte ptr [rax], al
    *(uint8_t*)0xa1294f0500c780ab = t959;
    *(uint8_t*)0xa1294f0500c780ab = t959;

    // 0xc7f87bacdd265bdc: add byte ptr [rax], al
    *(uint8_t*)0xa1294f0500c780ab = t960;
    *(uint8_t*)0xa1294f0500c780ab = t960;

    // 0xc7f87bacdd265bde: add byte ptr [rax], al
    *(uint8_t*)0xa1294f0500c780ab = t961;
    *(uint8_t*)0xa1294f0500c780ab = t961;

    // 0xc7f87bacdd265be0: add byte ptr [rax], al
    *(uint8_t*)0xa1294f0500c780ab = t962;
    *(uint8_t*)0xa1294f0500c780ab = t962;

    // 0xc7f87bacdd265be2: add byte ptr [rax], al
    *(uint8_t*)0xa1294f0500c780ab = t963;
    *(uint8_t*)0xa1294f0500c780ab = t963;

    // 0xc7f87bacdd265be4: add byte ptr [rax], al
    *(uint8_t*)0xa1294f0500c780ab = t964;
    *(uint8_t*)0xa1294f0500c780ab = t964;

    // 0xc7f87bacdd265be6: add byte ptr [rax], al
    *(uint8_t*)0xa1294f0500c780ab = t965;
    *(uint8_t*)0xa1294f0500c780ab = t965;

    // 0xc7f87bacdd265be8: add byte ptr [rax], al
    *(uint8_t*)0xa1294f0500c780ab = t966;
    *(uint8_t*)0xa1294f0500c780ab = t966;

    // 0xc7f87bacdd265bea: add byte ptr [rax], al
    *(uint8_t*)0xa1294f0500c780ab = t967;
    *(uint8_t*)0xa1294f0500c780ab = t967;

    // 0xc7f87bacdd265bec: add byte ptr [rax], al
    *(uint8_t*)0xa1294f0500c780ab = t968;
    *(uint8_t*)0xa1294f0500c780ab = t968;

    // 0xc7f87bacdd265bee: add byte ptr [rax], al
    *(uint8_t*)0xa1294f0500c780ab = t969;
    *(uint8_t*)0xa1294f0500c780ab = t969;

    // 0xc7f87bacdd265bf0: add byte ptr [rax], al
    *(uint8_t*)0xa1294f0500c780ab = t970;
    *(uint8_t*)0xa1294f0500c780ab = t970;

    // 0xc7f87bacdd265bf2: add byte ptr [rax], al
    *(uint8_t*)0xa1294f0500c780ab = t971;
    *(uint8_t*)0xa1294f0500c780ab = t971;

    // 0xc7f87bacdd265bf4: add byte ptr [rax], al
    *(uint8_t*)0xa1294f0500c780ab = t972;
    *(uint8_t*)0xa1294f0500c780ab = t972;

    // 0xc7f87bacdd265bf6: add byte ptr [rax], al
    *(uint8_t*)0xa1294f0500c780ab = t973;
    *(uint8_t*)0xa1294f0500c780ab = t973;

    // 0xc7f87bacdd265bf8: add byte ptr [rax], al
    *(uint8_t*)0xa1294f0500c780ab = t974;
    *(uint8_t*)0xa1294f0500c780ab = t974;

    // 0xc7f87bacdd265bfa: add byte ptr [rax], al
    *(uint8_t*)0xa1294f0500c780ab = t975;
    *(uint8_t*)0xa1294f0500c780ab = t975;

    // 0xc7f87bacdd265bfc: add byte ptr [rax], al
    *(uint8_t*)0xa1294f0500c780ab = t976;
    *(uint8_t*)0xa1294f0500c780ab = t976;

    // 0xc7f87bacdd265bfe: add byte ptr [rax], al
    *(uint8_t*)0xa1294f0500c780ab = t977;
    *(uint8_t*)0xa1294f0500c780ab = t977;

    // 0xc7f87bacdd265c00: add byte ptr [rax], al
    *(uint8_t*)0xa1294f0500c780ab = t978;
    *(uint8_t*)0xa1294f0500c780ab = t978;

    // 0xc7f87bacdd265c02: add byte ptr [rax], al
    *(uint8_t*)0xa1294f0500c780ab = t979;
    *(uint8_t*)0xa1294f0500c780ab = t979;

    // 0xc7f87bacdd265c04: add byte ptr [rax], al
    *(uint8_t*)0xa1294f0500c780ab = t980;
    *(uint8_t*)0xa1294f0500c780ab = t980;

    // 0xc7f87bacdd265c06: add byte ptr [rax], al
    *(uint8_t*)0xa1294f0500c780ab = t981;
    *(uint8_t*)0xa1294f0500c780ab = t981;

    // 0xc7f87bacdd265c08: add byte ptr [rax], al
    *(uint8_t*)0xa1294f0500c780ab = t982;
    *(uint8_t*)0xa1294f0500c780ab = t982;

    // 0xc7f87bacdd265c0a: add byte ptr [rax], al
    *(uint8_t*)0xa1294f0500c780ab = t983;
    *(uint8_t*)0xa1294f0500c780ab = t983;

    // 0xc7f87bacdd265c0c: add byte ptr [rax], al
    *(uint8_t*)0xa1294f0500c780ab = t984;
    *(uint8_t*)0xa1294f0500c780ab = t984;

    // 0xc7f87bacdd265c0e: add byte ptr [rax], al
    *(uint8_t*)0xa1294f0500c780ab = t985;
    *(uint8_t*)0xa1294f0500c780ab = t985;

    // 0xc7f87bacdd265c10: add byte ptr [rax], al
    *(uint8_t*)0xa1294f0500c780ab = t986;
    *(uint8_t*)0xa1294f0500c780ab = t986;

    // 0xc7f87bacdd265c12: add byte ptr [rax], al
    *(uint8_t*)0xa1294f0500c780ab = t987;
    *(uint8_t*)0xa1294f0500c780ab = t987;

    // 0xc7f87bacdd265c14: add byte ptr [rax], al
    *(uint8_t*)0xa1294f0500c780ab = t988;
    *(uint8_t*)0xa1294f0500c780ab = t988;

    // 0xc7f87bacdd265c16: add byte ptr [rax], al
    *(uint8_t*)0xa1294f0500c780ab = t989;
    *(uint8_t*)0xa1294f0500c780ab = t989;

    // 0xc7f87bacdd265c18: add byte ptr [rax], al
    *(uint8_t*)0xa1294f0500c780ab = t990;
    *(uint8_t*)0xa1294f0500c780ab = t990;

    // 0xc7f87bacdd265c1a: add byte ptr [rax], al
    *(uint8_t*)0xa1294f0500c780ab = t991;
    *(uint8_t*)0xa1294f0500c780ab = t991;
```
