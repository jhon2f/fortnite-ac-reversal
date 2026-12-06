# Devirtualized pseudocode — chain driver_1403e5e63

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403e5e63` |
| seed | `0xce937710752da71c` |
| insns_emulated | `3637` |
| expected_insns | `1086` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1372` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1024 |
| raw mem_writes | 6146 |
| stmts after lifting | 2276 |
| constant-only writes before fold | 996 |
| constant-only writes after fold  | 996 |
| byte-stores coalesced | 108 |
| stmts killed by DCE | 529 |
| CSE duplicate RHS avoided | 73 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.92 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x600000000400
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x1374
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v2403), 0x0)
    t2 = concat(extract<63:8>(v2403), 0x1)
    t3 = (v3593 - v3595)
    t4 = (v3970 ^ v3966)
    t5 = (v3972 * v3966)
    t6 = (v3983 >> 0x3c)
    t7 = (v3992 >> 0x20)
    t8 = (v3994 >> (zext<64>(extract<7:0>(v3985)) & 0x3f))
    t9 = (v4010 ^ v4008)
   t10 = (v4012 * v4008)
   t11 = (v4023 >> 0x3c)
   t12 = (v4032 >> 0x20)
   t13 = (v4034 >> (zext<64>(extract<7:0>(v4025)) & 0x3f))
   t14 = (v4001 ^ v3979)
   t15 = (v4048 * v3966)
   t16 = (v4041 ^ v4019)
   t17 = (v4059 * v4008)
   t18 = (v4072 ^ v4070)
   t19 = (v4074 * v4070)
   t20 = (v4085 >> 0x3c)
   t21 = (v4094 >> 0x20)
   t22 = (v4096 >> (zext<64>(extract<7:0>(v4087)) & 0x3f))
   t23 = (v4103 ^ v4081)
   t24 = (v4110 * v4070)
   t25 = (v4117 ^ v4055)
   t26 = (v4130 ^ v4128)
   t27 = (v4132 * v4128)
   t28 = (v4143 >> 0x3c)
   t29 = (v4152 >> 0x20)
   t30 = (v4154 >> (zext<64>(extract<7:0>(v4145)) & 0x3f))
   t31 = (v4168 ^ v4121)
   t32 = (v4161 ^ v4139)
   t33 = (v4177 * v4128)
   t34 = (v4184 ^ v4055)
   t35 = (v4195 ^ v4188)
   t36 = (v4066 ^ v4055)
   t37 = (v4222 + v4204)
   t38 = (v4197 | v4170)
   t39 = concat(0x0, ((v4244 == 1) ? 0x1 : 0x0))
   t40 = (v4250 ^ v4248)
   t41 = (v4252 * v4248)
   t42 = (v4263 >> 0x3c)
   t43 = (v4272 >> 0x20)
   t44 = (v4274 >> (zext<64>(extract<7:0>(v4265)) & 0x3f))
   t45 = (v4281 ^ v4259)
   t46 = (v4288 * v4248)
   t47 = (v4295 ^ v4055)
   t48 = concat(0x0, ((v4314 == 1) ? 0x1 : 0x0))
   t49 = zext<?>(v4320)
   t50 = (v4343 ^ v4341)
   t51 = (v4345 * v4341)
   t52 = (v4356 >> 0x3c)
   t53 = (v4365 >> 0x20)
   t54 = (v4367 >> (zext<64>(extract<7:0>(v4358)) & 0x3f))
   t55 = (v4383 ^ v4381)
   t56 = (v4385 * v4381)
   t57 = (v4396 >> 0x3c)
   t58 = (v4405 >> 0x20)
   t59 = (v4407 >> (zext<64>(extract<7:0>(v4398)) & 0x3f))
   t60 = (v4374 ^ v4352)
   t61 = (v4421 * v4341)
   t62 = (v4414 ^ v4392)
   t63 = (v4432 * v4381)
   t64 = (v4428 ^ v4439)
   t65 = (v4450 ^ v4443)
   t66 = (v4461 ^ v4459)
   t67 = (v4463 * v4459)
   t68 = (v4474 >> 0x3c)
   t69 = (v4483 >> 0x20)
   t70 = (v4485 >> (zext<64>(extract<7:0>(v4476)) & 0x3f))
   t71 = (v4492 ^ v4470)
   t72 = (v4499 * v4459)
   t73 = (v4506 ^ v4439)
   t74 = (v4517 ^ v4510)
   t75 = (v4224 * v4328)
   t76 = (v4552 - v4526)
   t77 = (v4519 | v4452)
   t78 = concat(extract<63:8>(v4452), ((v4571 == 1) ? 0x1 : 0x0))
   t79 = (v4577 ^ v4575)
   t80 = (v4579 * v4575)
   t81 = (v4590 >> 0x3c)
   t82 = (v4599 >> 0x20)
   t83 = (v4601 >> (zext<64>(extract<7:0>(v4592)) & 0x3f))
   t84 = (v4608 ^ v4586)
   t85 = (v4615 * v4575)
   t86 = concat(0x0, (0x1 & ((v4571 == 1) ? 0x1 : 0x0)))
   t87 = (v4622 ^ v4439)
   t88 = concat(0x0, ((v4655 == 1) ? 0x1 : 0x0))
   t89 = (v3037 ^ v4659)
   t90 = (v4661 * v4659)
   t91 = (v4672 >> 0x3c)
   t92 = (v4681 >> 0x20)
   t93 = (v4683 >> (zext<64>(extract<7:0>(v4674)) & 0x3f))
   t94 = zext<?>(v4698)
   t95 = zext<?>(v4701)
   t96 = (v4690 ^ v4668)
   t97 = (v4720 * v4659)
   t98 = (v4727 ^ v4439)
   t99 = (v4562 + v4526)
  t100 = (v4731 - v4738)
  t101 = (v4754 + v4746)
  t102 = (v4756 * v4702)
  t103 = (v4764 + v4738)
  t104 = (v4780 ^ v4776)
  t105 = (v4782 * v4776)
  t106 = (v4793 >> 0x3c)
  t107 = (v4802 >> 0x20)
  t108 = (v4804 >> (zext<64>(extract<7:0>(v4795)) & 0x3f))
  t109 = (v4811 ^ v4789)
  t110 = (v4827 ^ v4825)
  t111 = (v4829 * v4825)
  t112 = (v4840 >> 0x3c)
  t113 = (v4849 >> 0x20)
  t114 = (v4851 >> (zext<64>(extract<7:0>(v4842)) & 0x3f))
  t115 = (v4818 * v4776)
  t116 = (v4858 ^ v4836)
  t117 = (v4869 * v4825)
  t118 = (v4876 ^ v4865)
  t119 = (v4889 ^ v4887)
  t120 = (v4891 * v4887)
  t121 = (v4902 >> 0x3c)
  t122 = (v4911 >> 0x20)
  t123 = (v4913 >> (zext<64>(extract<7:0>(v4904)) & 0x3f))
  t124 = (v4927 ^ v4880)
  t125 = (v4920 ^ v4898)
  t126 = (v4936 * v4887)
  t127 = (v4943 ^ v4865)
  t128 = (v4954 ^ v4947)
  t129 = (v4956 | v4929)
  t130 = (v4972 ^ v4970)
  t131 = (v4976 * v4970)
  t132 = (v4987 >> 0x3c)
  t133 = (v4996 >> 0x20)
  t134 = (v4998 >> (zext<64>(extract<7:0>(v4989)) & 0x3f))
  t135 = (v5005 ^ v4983)
  t136 = (v5012 * v4970)
  t137 = (v5019 ^ v4865)
  t138 = (v5030 ^ v5023)
  t139 = (v5052 - v4768)
  t140 = (v5032 | v4963)
  t141 = concat(0x0, ((v5084 == 1) ? 0x1 : 0x0))
  t142 = zext<?>(v5090)
  t143 = (v5100 ^ v5098)
  t144 = (v5102 * v5098)
  t145 = (v5113 >> 0x3c)
  t146 = (v5122 >> 0x20)
  t147 = (v5124 >> (zext<64>(extract<7:0>(v5115)) & 0x3f))
  t148 = (v5131 ^ v5109)
  t149 = (v5138 * v5098)
  t150 = (v5145 ^ v4865)
  t151 = (v5149 - v4768)
  t152 = (v5156 - v5075)
  t153 = (v5174 ^ v5172)
  t154 = (v5176 * v5172)
  t155 = (v5187 >> 0x3c)
  t156 = (v5196 >> 0x20)
  t157 = (v5198 >> (zext<64>(extract<7:0>(v5189)) & 0x3f))
  t158 = (v5212 + v5164)
  t159 = (v5205 ^ v5183)
  t160 = (v5222 * v5172)
  t161 = (v5235 ^ v5233)
  t162 = (v5237 * v5233)
  t163 = (v5248 >> 0x3c)
  t164 = (v5257 >> 0x20)
  t165 = (v5259 >> (zext<64>(extract<7:0>(v5250)) & 0x3f))
  t166 = (v5266 ^ v5244)
  t167 = (v5273 * v5233)
  t168 = (v5229 ^ v5280)
  t169 = (v5293 ^ v5291)
  t170 = (v5295 * v5291)
  t171 = (v5306 >> 0x3c)
  t172 = (v5315 >> 0x20)
  t173 = (v5317 >> (zext<64>(extract<7:0>(v5308)) & 0x3f))
  t174 = (v5331 ^ v5284)
  t175 = (v5324 ^ v5302)
  t176 = (v5340 * v5291)
  t177 = (v5347 ^ v5280)
  t178 = (v5358 ^ v5351)
  t179 = (v5360 | v5333)
  t180 = (v5376 ^ v5374)
  t181 = (v5378 * v5374)
  t182 = (v5389 >> 0x3c)
  t183 = (v5398 >> 0x20)
  t184 = (v5400 >> (zext<64>(extract<7:0>(v5391)) & 0x3f))
  t185 = (v5407 ^ v5385)
  t186 = (v5414 * v5374)
  t187 = (v5421 ^ v5280)
  t188 = (v5432 ^ v5425)
  t189 = (v5214 * v5091)
  t190 = (v5075 + v5452)
  t191 = (v5467 + v4768)
  t192 = (v5477 - v5469)
  t193 = (v5434 | v5367)
  t194 = concat(0x0, ((v5516 == 1) ? 0x1 : 0x0))
  t195 = (v3968 ^ v5522)
  t196 = (v5524 * v5522)
  t197 = (v5535 >> 0x3c)
  t198 = (v5544 >> 0x20)
  t199 = (v5546 >> (zext<64>(extract<7:0>(v5537)) & 0x3f))
  t200 = zext<?>(v5560)
  t201 = (v5553 ^ v5531)
  t202 = (v5568 * v5522)
  t203 = (v5575 ^ v5280)
  t204 = (v5597 - v4768)
  t205 = (v5599 - v5075)
  t206 = (v5607 - v5452)
  t207 = (v5615 - v5500)
  t208 = (v5631 + v5623)
  t209 = (v5469 + v2792)
  t210 = (v5641 + v5500)
  t211 = (v5657 + v5649)
  t212 = (v5633 * v5561)
  t213 = (v5659 + v5667)
  t214 = (v5961 | v4534)
  t215 = (v5970 - v5923)
  t216 = (v5980 * v5963)
  t217 = (v5923 + v5982)
  t218 = (v5091 | v5062)
  t219 = (v6001 - v5982)
  t220 = (v6035 * v6017)
  t221 = (v6047 - v6009)
  t222 = (v6009 + v6043)
  t223 = (v6049 - v6043)
  t224 = (v6043 + v5982)
  t225 = (v5972 - v6073)
  t226 = (v6057 + v6089)
  t227 = (v6081 - v6089)
  t228 = (v6101 * v5561)
  t229 = (v6109 + v6093)
  t230 = (v6151 + v6159)
  t231 = (v5986 * v6161)
  t232 = zext<?>(v6180)
  t233 = zext<?>(v6183)
  t234 = zext<?>(v6191)
  t235 = zext<?>(v6202)
  t236 = zext<?>(v6207)
  t237 = zext<?>(v6215)
  t238 = zext<?>(v6224)
  t239 = zext<?>(v6233)
  t240 = zext<?>(v6242)
  t241 = (v6250 >> 0x1f)
  t242 = (v6259 >> 0x1e)
  t243 = zext<?>(v6268)
  t244 = concat(0x0, ((v6285 == 1) ? 0x1 : 0x0))
  t245 = concat(0x0, (((~(v6302) & ~(v6306)) == 1) ? 0x1 : 0x0))
  t246 = zext<?>(v6310)
  t247 = zext<?>(v6321)
  t248 = zext<?>(v6326)
  t249 = zext<?>(v6335)
  t250 = (v6336 << 0x1f)
  t251 = (v6243 | v6346)
  t252 = zext<?>(v6362)
  t253 = zext<?>(v6370)
  t254 = (v6378 >> 0x3e)
  t255 = concat(extract<63:8>(v6311), ((v6392 == 1) ? 0x1 : 0x0))
  t256 = concat(0x0, (((v6285 == 1) ? 0x1 : 0x0) & ((v6392 == 1) ? 0x1 : 0x0)))
  t257 = concat(extract<63:8>(v6311), ((v6405 == 1) ? 0x1 : 0x0))
  t258 = concat(extract<63:8>(v6311), (((v6405 == 1) ? 0x1 : 0x0) | (((v6285 == 1) ? 0x1 : 0x0) & ((v6392 == 1) ? 0x1 : 0x0))))
  t259 = concat(extract<63:8>(v6363), (((~(v6422) & ~(v6426)) == 1) ? 0x1 : 0x0))
  t260 = zext<?>(v6430)
  t261 = zext<?>(v6439)
  t262 = concat(extract<63:8>(v6371), ((v6453 == 1) ? 0x1 : 0x0))
  t263 = concat(extract<63:8>(v6311), ((((v6405 == 1) ? 0x1 : 0x0) | (((v6285 == 1) ? 0x1 : 0x0) & ((v6392 == 1) ? 0x1 : 0x0))) + extract<7:0>(v6380)))
  t264 = concat(0x0, ((((~(v6302) & ~(v6306)) == 1) ? 0x1 : 0x0) & ((v6453 == 1) ? 0x1 : 0x0)))
  t265 = concat(0x0, (((((~(v6302) & ~(v6306)) == 1) ? 0x1 : 0x0) & ((v6453 == 1) ? 0x1 : 0x0)) | (((~(v6422) & ~(v6426)) == 1) ? 0x1 : 0x0)))
  t266 = concat(extract<63:8>(v6311), (((((v6405 == 1) ? 0x1 : 0x0) | (((v6285 == 1) ? 0x1 : 0x0) & ((v6392 == 1) ? 0x1 : 0x0))) + extract<7:0>(v6380)) - ((((((~(v6302) & ~(v6306)) == 1) ? 0x1 : 0x0) & ((v6453 == 1) ? 0x1 : 0x0)) | (((~(v6422) & ~(v6426)) == 1) ? 0x1 : 0x0)) + zext<?>(v6479))))
  t267 = zext<?>(v6509)
  t268 = (v6510 << 0x3e)
  t269 = (v6353 & v6519)
  t270 = (v6521 + v6151)
  t271 = (v6528 + v6512)
  t272 = (v6536 - v6554)
  t273 = (v6556 * v6564)
  t274 = (v6161 - v6554)
  t275 = (v6570 - v6566)
  t276 = (v6554 + v6546)
  t277 = (v6586 + v6566)
  t278 = (v6602 | v5487)
  t279 = (v6578 * v6604)
  t280 = (v6594 + v6611)
  t281 = (v6646 | v6653)
  t282 = (v6655 | v6604)
  t283 = (v6662 | v6669)
  t284 = (v6671 * v6634)
  t285 = (v6678 + v6546)
  t286 = (v6714 - v6712)
  t287 = (v6735 * v6716)
  t288 = (v5953 - v6712)
  t289 = (v6712 + v6742)
  t290 = (v6746 - v6742)
  t291 = (v6716 - v6742)
  t292 = (v6762 * v6564)
  t293 = (v6754 + v6778)
  t294 = (v6790 - v6778)
  t295 = (v6792 * v6604)
  t296 = (v6800 + v6782)
  t297 = (v6823 | v6653)
  t298 = (v6830 | v6604)
  t299 = (v6837 | v6669)
  t300 = (v6860 * v6878)
  t301 = (v6870 + v6885)
  t302 = (v6908 - v6910)
  t303 = (v6912 * v6878)
  t304 = (v6920 + v6910)
  t305 = zext<?>(v6947)
  t306 = zext<?>(v6952)
  t307 = (v6960 >> 0x1d)
  t308 = concat(0x0, ((v6978 == 1) ? 0x1 : 0x0))
  t309 = zext<?>(v6986)
  t310 = zext<?>(v6995)
  t311 = (v7004 << 0x1d)
  t312 = (v6953 | v7006)
  t313 = (v6945 >> 0x3a)
  t314 = concat(extract<63:8>(v7006), ((v7032 == 1) ? 0x1 : 0x0))
  t315 = concat(0x0, (((v6978 == 1) ? 0x1 : 0x0) & ((v7032 == 1) ? 0x1 : 0x0)))
  t316 = zext<?>(v7043)
  t317 = concat(extract<63:8>(v7044), ((v7051 == 0) ? 0x1 : 0x0))
  t318 = concat(extract<63:8>(v7044), (((v7051 == 0) ? 0x1 : 0x0) | (((v6978 == 1) ? 0x1 : 0x0) & ((v7032 == 1) ? 0x1 : 0x0))))
  t319 = concat(extract<63:8>(v7044), ((((v7051 == 0) ? 0x1 : 0x0) | (((v6978 == 1) ? 0x1 : 0x0) & ((v7032 == 1) ? 0x1 : 0x0))) + extract<7:0>(v7020)))
  t320 = (v7070 & v7013)
  t321 = concat(extract<63:8>(v7044), (((((v7051 == 0) ? 0x1 : 0x0) | (((v6978 == 1) ? 0x1 : 0x0) & ((v7032 == 1) ? 0x1 : 0x0))) + extract<7:0>(v7020)) - 0x1))
  t322 = zext<?>(v7087)
  t323 = (v7088 << 0x3a)
  t324 = (v7072 | v7090)
  t325 = (v7104 * v7097)
  t326 = (v7110 * v7097)
  t327 = (v7118 * v6878)
  t328 = (v7126 + v7106)
  t329 = (v7138 & v6481)
  t330 = (v7142 + v7142)
  t331 = (v7157 + v6481)
  t332 = (v7159 - v7149)
  t333 = (v7161 & v7171)
  t334 = (v7180 >> 0x2a)
  t335 = (v7140 >> 0x29)
  t336 = zext<?>(v7196)
  t337 = zext<?>(v7212)
  t338 = (v7163 & v7171)
  t339 = zext<?>(v7236)
  t340 = zext<?>(v7245)
  t341 = (v7246 << 0x2a)
  t342 = (v7254 | v7221)
  t343 = (v7295 - v7261)
  t344 = (v7316 * v7297)
  t345 = (v7261 + v7318)
  t346 = (v7920 - v7333)
  t347 = (v7952 + v7945)
  t348 = (v7960 * v6017)
  t349 = (v7972 - v7333)
  t350 = (v7333 + v7968)
  t351 = (v7974 - v7968)
  t352 = (v7968 + v7318)
  t353 = (v8006 - v7998)
  t354 = (v7982 + v8018)
  t355 = (v8008 - v8018)
  t356 = (v8030 * v8038)
  t357 = (v8040 + v8022)
  t358 = (v8065 + v8063)
  t359 = (v8075 - v8067)
  t360 = (v8087 + v8067)
  t361 = (v8099 - v8091)
  t362 = (v8109 + v8091)
  t363 = (v8101 * v8038)
  t364 = (v8111 + v8119)
  t365 = (v8142 + v5579)
  t366 = (v8144 * v8038)
  t367 = (v8158 + v8152)
  t368 = (v8185 * v8187)
  t369 = (v8193 * v8187)
  t370 = (v8195 + v8199)
  t371 = (v8195 - v8203)
  t372 = (v8215 + v8207)
  t373 = (v8217 * v4702)
  t374 = (v8207 - v8225)
  t375 = (v8237 + v8229)
  t376 = (v8229 - v8247)
  t377 = (v8259 + v8251)
  t378 = (v8261 * v5091)
  t379 = (v8251 - v8269)
  t380 = (v8281 + v8273)
  t381 = (v8273 - v8291)
  t382 = (v8295 + v8199)
  t383 = (v8303 * v8038)
  t384 = (v8189 + v3024)
  t385 = (v8315 + v8203)
  t386 = (v8323 + v8225)
  t387 = (v8331 + v8247)
  t388 = (v8339 + v8269)
  t389 = (v8347 + v8291)
  t390 = (v8355 + v8311)
  t391 = (v8371 + v8363)
  t392 = (v8373 + v7799)
  t393 = extract<63:56>(v2048)
  t394 = extract<55:48>(v2048)
  t395 = extract<47:40>(v2048)
  t396 = extract<39:32>(v2048)
  t397 = extract<31:24>(v2048)
  t398 = extract<23:16>(v2048)
  t399 = extract<15:8>(v2048)
  t400 = extract<63:56>(v2050)
  t401 = extract<55:48>(v2050)
  t402 = extract<47:40>(v2050)
  t403 = extract<39:32>(v2050)
  t404 = extract<31:24>(v2050)
  t405 = extract<23:16>(v2050)
  t406 = extract<15:8>(v2050)
  t407 = extract<63:56>(v2054)
  t408 = extract<55:48>(v2054)
  t409 = extract<47:40>(v2054)
  t410 = extract<39:32>(v2054)
  t411 = extract<31:24>(v2054)
  t412 = extract<23:16>(v2054)
  t413 = extract<15:8>(v2054)
  t414 = extract<63:56>(v2058)
  t415 = extract<55:48>(v2058)
  t416 = extract<47:40>(v2058)
  t417 = extract<39:32>(v2058)
  t418 = extract<31:24>(v2058)
  t419 = extract<23:16>(v2058)
  t420 = extract<15:8>(v2058)
  t421 = extract<63:56>(v2056)
  t422 = extract<55:48>(v2056)
  t423 = extract<47:40>(v2056)
  t424 = extract<39:32>(v2056)
  t425 = extract<31:24>(v2056)
  t426 = extract<23:16>(v2056)
  t427 = extract<15:8>(v2056)
  t428 = extract<63:56>(v2051)
  t429 = extract<55:48>(v2051)
  t430 = extract<47:40>(v2051)
  t431 = extract<39:32>(v2051)
  t432 = extract<31:24>(v2051)
  t433 = extract<23:16>(v2051)
  t434 = extract<15:8>(v2051)
  t435 = extract<63:56>(v2053)
  t436 = extract<55:48>(v2053)
  t437 = extract<47:40>(v2053)
  t438 = extract<39:32>(v2053)
  t439 = extract<31:24>(v2053)
  t440 = extract<23:16>(v2053)
  t441 = extract<15:8>(v2053)
  t442 = extract<63:56>(v2055)
  t443 = extract<55:48>(v2055)
  t444 = extract<47:40>(v2055)
  t445 = extract<39:32>(v2055)
  t446 = extract<31:24>(v2055)
  t447 = extract<23:16>(v2055)
  t448 = extract<15:8>(v2055)
  t449 = extract<63:56>(v2057)
  t450 = extract<55:48>(v2057)
  t451 = extract<47:40>(v2057)
  t452 = extract<39:32>(v2057)
  t453 = extract<31:24>(v2057)
  t454 = extract<23:16>(v2057)
  t455 = extract<15:8>(v2057)
  t456 = extract<63:56>(v2403)
  t457 = extract<55:48>(v2403)
  t458 = extract<47:40>(v2403)
  t459 = extract<39:32>(v2403)
  t460 = extract<31:24>(v2403)
  t461 = extract<23:16>(v2403)
  t462 = extract<15:8>(v2403)
  t463 = extract<63:56>(v2059)
  t464 = extract<55:48>(v2059)
  t465 = extract<47:40>(v2059)
  t466 = extract<39:32>(v2059)
  t467 = extract<31:24>(v2059)
  t468 = extract<23:16>(v2059)
  t469 = extract<15:8>(v2059)
  t470 = extract<63:56>(v2049)
  t471 = extract<55:48>(v2049)
  t472 = extract<47:40>(v2049)
  t473 = extract<39:32>(v2049)
  t474 = extract<31:24>(v2049)
  t475 = extract<23:16>(v2049)
  t476 = extract<15:8>(v2049)
  t477 = extract<63:56>(v2912)
  t478 = extract<55:48>(v2912)
  t479 = extract<47:40>(v2912)
  t480 = extract<39:32>(v2912)
  t481 = extract<31:24>(v2912)
  t482 = extract<23:16>(v2912)
  t483 = extract<15:8>(v2912)
  t484 = extract<63:56>(v2972)
  t485 = extract<55:48>(v2972)
  t486 = extract<47:40>(v2972)
  t487 = extract<39:32>(v2972)
  t488 = extract<31:24>(v2972)
  t489 = extract<23:16>(v2972)
  t490 = extract<15:8>(v2972)
  t491 = extract<63:56>(v2998)
  t492 = extract<55:48>(v2998)
  t493 = extract<47:40>(v2998)
  t494 = extract<39:32>(v2998)
  t495 = extract<31:24>(v2998)
  t496 = extract<23:16>(v2998)
  t497 = extract<15:8>(v2998)
  t498 = extract<63:56>(v3011)
  t499 = extract<55:48>(v3011)
  t500 = extract<47:40>(v3011)
  t501 = extract<39:32>(v3011)
  t502 = extract<31:24>(v3011)
  t503 = extract<23:16>(v3011)
  t504 = extract<15:8>(v3011)
  t505 = extract<63:56>(v3052)
  t506 = extract<55:48>(v3052)
  t507 = extract<47:40>(v3052)
  t508 = extract<39:32>(v3052)
  t509 = extract<31:24>(v3052)
  t510 = extract<23:16>(v3052)
  t511 = extract<15:8>(v3052)
  t512 = extract<63:56>(v3067)
  t513 = extract<55:48>(v3067)
  t514 = extract<47:40>(v3067)
  t515 = extract<39:32>(v3067)
  t516 = extract<31:24>(v3067)
  t517 = extract<23:16>(v3067)
  t518 = extract<15:8>(v3067)
  t519 = extract<63:56>(v3082)
  t520 = extract<55:48>(v3082)
  t521 = extract<47:40>(v3082)
  t522 = extract<39:32>(v3082)
  t523 = extract<31:24>(v3082)
  t524 = extract<23:16>(v3082)
  t525 = extract<15:8>(v3082)
  t526 = extract<63:56>(v3080)
  t527 = extract<55:48>(v3080)
  t528 = extract<47:40>(v3080)
  t529 = extract<39:32>(v3080)
  t530 = extract<31:24>(v3080)
  t531 = extract<23:16>(v3080)
  t532 = extract<15:8>(v3080)
  t533 = extract<63:56>(v3065)
  t534 = extract<55:48>(v3065)
  t535 = extract<47:40>(v3065)
  t536 = extract<39:32>(v3065)
  t537 = extract<31:24>(v3065)
  t538 = extract<23:16>(v3065)
  t539 = extract<15:8>(v3065)
  t540 = extract<63:56>(v3480)
  t541 = extract<55:48>(v3480)
  t542 = extract<47:40>(v3480)
  t543 = extract<39:32>(v3480)
  t544 = extract<31:24>(v3480)
  t545 = extract<23:16>(v3480)
  t546 = extract<15:8>(v3480)
  t547 = extract<63:56>(v4204)
  t548 = extract<55:48>(v4204)
  t549 = extract<47:40>(v4204)
  t550 = extract<39:32>(v4204)
  t551 = extract<31:24>(v4204)
  t552 = extract<23:16>(v4204)
  t553 = extract<15:8>(v4204)
  t554 = (v4299 - v4306)
  t555 = (extract<31:0>(v4318) & extract<31:0>(v4246))
  t556 = extract<63:56>(v4321)
  t557 = extract<55:48>(v4321)
  t558 = extract<47:40>(v4321)
  t559 = extract<39:32>(v4321)
  t560 = extract<31:24>(v4320)
  t561 = extract<23:16>(v4320)
  t562 = extract<15:8>(v4320)
  t563 = (v4633 - v4640)
  t564 = (0x1 & ((v4571 == 1) ? 0x1 : 0x0))
  t565 = zext<?>(v4697)
  t566 = (extract<31:0>(v4657) & v4698)
  t567 = extract<63:56>(v4702)
  t568 = extract<55:48>(v4702)
  t569 = extract<47:40>(v4702)
  t570 = extract<39:32>(v4702)
  t571 = extract<31:24>(v4701)
  t572 = extract<23:16>(v4701)
  t573 = extract<15:8>(v4701)
  t574 = (extract<31:0>(v5088) & 0x1)
  t575 = extract<63:56>(v5091)
  t576 = extract<55:48>(v5091)
  t577 = extract<47:40>(v5091)
  t578 = extract<39:32>(v5091)
  t579 = extract<31:24>(v5090)
  t580 = extract<23:16>(v5090)
  t581 = extract<15:8>(v5090)
  t582 = (extract<31:0>(v5520) & 0x1)
  t583 = extract<63:56>(v5579)
  t584 = extract<55:48>(v5579)
  t585 = extract<47:40>(v5579)
  t586 = extract<39:32>(v5579)
  t587 = extract<31:24>(v5579)
  t588 = extract<23:16>(v5579)
  t589 = extract<15:8>(v5579)
  t590 = extract<63:56>(v5561)
  t591 = extract<55:48>(v5561)
  t592 = extract<47:40>(v5561)
  t593 = extract<39:32>(v5561)
  t594 = extract<31:24>(v5560)
  t595 = extract<23:16>(v5560)
  t596 = extract<15:8>(v5560)
  t597 = extract<63:56>(v5682)
  t598 = extract<55:48>(v5682)
  t599 = extract<47:40>(v5682)
  t600 = extract<39:32>(v5682)
  t601 = extract<31:24>(v5682)
  t602 = extract<23:16>(v5682)
  t603 = extract<15:8>(v5682)
  t604 = extract<63:56>(v5963)
  t605 = extract<55:48>(v5963)
  t606 = extract<47:40>(v5963)
  t607 = extract<39:32>(v5963)
  t608 = extract<31:24>(v5963)
  t609 = extract<23:16>(v5963)
  t610 = extract<15:8>(v5963)
  t611 = extract<63:56>(v6017)
  t612 = extract<55:48>(v6017)
  t613 = extract<47:40>(v6017)
  t614 = extract<39:32>(v6017)
  t615 = extract<31:24>(v6017)
  t616 = extract<23:16>(v6017)
  t617 = extract<15:8>(v6017)
  t618 = extract<63:56>(v6113)
  t619 = extract<55:48>(v6113)
  t620 = extract<47:40>(v6113)
  t621 = extract<39:32>(v6113)
  t622 = extract<31:24>(v6113)
  t623 = extract<23:16>(v6113)
  t624 = extract<15:8>(v6113)
  t625 = extract<63:56>(v6163)
  t626 = extract<55:48>(v6163)
  t627 = extract<47:40>(v6163)
  t628 = extract<39:32>(v6163)
  t629 = extract<31:24>(v6163)
  t630 = extract<23:16>(v6163)
  t631 = extract<15:8>(v6163)
  t632 = extract<31:0>(v6178)
  t633 = (v6180 & 0xe69043d)
  t634 = (v6183 + v6183)
  t635 = extract<31:0>((v6178 + v6200))
  t636 = (v6202 & 0x7fffffff)
  t637 = -(v6191)
  t638 = (v6215 + extract<31:0>(v6178))
  t639 = (v6224 + 0x4e69043d)
  t640 = (v6233 & 0x7fffffff)
  t641 = (extract<31:0>(v6261) & 0x4eaab945)
  t642 = (v6207 - 0x4e69043d)
  t643 = (v6242 - v6207)
  t644 = (extract<31:0>(v6252) + extract<31:0>(v6291))
  t645 = extract<31:0>((v6311 + v6319))
  t646 = (v6321 - v6268)
  t647 = (v6326 - extract<31:0>(v6308))
  t648 = (v6321 & 0x7fffffff)
  t649 = (v6335 & 0x7fffffff)
  t650 = (v6310 & 0x7fffffff)
  t651 = (v6362 - 0x67555ca2)
  t652 = (v6370 - v6362)
  t653 = (v6268 + extract<31:0>(v6308))
  t654 = -(v6430)
  t655 = (v6439 & 0x7fffffff)
  t656 = (((((v6405 == 1) ? 0x1 : 0x0) | (((v6285 == 1) ? 0x1 : 0x0) & ((v6392 == 1) ? 0x1 : 0x0))) + extract<7:0>(v6380)) - ((((((~(v6302) & ~(v6306)) == 1) ? 0x1 : 0x0) & ((v6453 == 1) ? 0x1 : 0x0)) | (((~(v6422) & ~(v6426)) == 1) ? 0x1 : 0x0)) + zext<?>(v6479)))
  t657 = zext<?>(v6508)
  t658 = extract<63:56>(v6615)
  t659 = extract<55:48>(v6615)
  t660 = extract<47:40>(v6615)
  t661 = extract<39:32>(v6615)
  t662 = extract<31:24>(v6615)
  t663 = extract<23:16>(v6615)
  t664 = extract<15:8>(v6615)
  t665 = extract<63:56>(v6682)
  t666 = extract<55:48>(v6682)
  t667 = extract<47:40>(v6682)
  t668 = extract<39:32>(v6682)
  t669 = extract<31:24>(v6682)
  t670 = extract<23:16>(v6682)
  t671 = extract<15:8>(v6682)
  t672 = extract<63:56>(v6804)
  t673 = extract<55:48>(v6804)
  t674 = extract<47:40>(v6804)
  t675 = extract<39:32>(v6804)
  t676 = extract<31:24>(v6804)
  t677 = extract<23:16>(v6804)
  t678 = extract<15:8>(v6804)
  t679 = extract<63:56>(v6889)
  t680 = extract<55:48>(v6889)
  t681 = extract<47:40>(v6889)
  t682 = extract<39:32>(v6889)
  t683 = extract<31:24>(v6889)
  t684 = extract<23:16>(v6889)
  t685 = extract<15:8>(v6889)
  t686 = extract<63:56>(v6924)
  t687 = extract<55:48>(v6924)
  t688 = extract<47:40>(v6924)
  t689 = extract<39:32>(v6924)
  t690 = extract<31:24>(v6924)
  t691 = extract<23:16>(v6924)
  t692 = extract<15:8>(v6924)
  t693 = extract<31:0>((v6945 + v6943))
  t694 = (v6947 & 0x1fffffff)
  t695 = (v6952 - 0x1ffffffe)
  t696 = (extract<31:0>(v6962) + extract<31:0>(v6984))
  t697 = (0x1fffffff + v6986)
  t698 = (v6986 & 0x1fffffff)
  t699 = ~(v6995)
  t700 = (v7043 & 0x1fffffff)
  t701 = (((((v7051 == 0) ? 0x1 : 0x0) | (((v6978 == 1) ? 0x1 : 0x0) & ((v7032 == 1) ? 0x1 : 0x0))) + extract<7:0>(v7020)) - 0x1)
  t702 = zext<?>(v7086)
  t703 = (extract<31:0>(v7189) & 0x9e51b)
  t704 = (v7173 - v7157)
  t705 = (extract<31:0>(v7182) + zext<?>(v7206))
  t706 = (v7173 - v7221)
  t707 = (v7212 - (v7196 + zext<?>(v7230)))
  t708 = (v7236 + 0x4f28d)
  t709 = extract<63:56>(v7297)
  t710 = extract<55:48>(v7297)
  t711 = extract<47:40>(v7297)
  t712 = extract<39:32>(v7297)
  t713 = extract<31:24>(v7297)
  t714 = extract<23:16>(v7297)
  t715 = extract<15:8>(v7297)
  t716 = extract<63:56>(v7318)
  t717 = extract<55:48>(v7318)
  t718 = extract<47:40>(v7318)
  t719 = extract<39:32>(v7318)
  t720 = extract<31:24>(v7318)
  t721 = extract<23:16>(v7318)
  t722 = extract<15:8>(v7318)
  t723 = extract<63:56>(v7799)
  t724 = extract<55:48>(v7799)
  t725 = extract<47:40>(v7799)
  t726 = extract<39:32>(v7799)
  t727 = extract<31:24>(v7799)
  t728 = extract<23:16>(v7799)
  t729 = extract<15:8>(v7799)
  t730 = extract<63:56>(v7812)
  t731 = extract<55:48>(v7812)
  t732 = extract<47:40>(v7812)
  t733 = extract<39:32>(v7812)
  t734 = extract<31:24>(v7812)
  t735 = extract<23:16>(v7812)
  t736 = extract<15:8>(v7812)
  t737 = extract<63:56>(v7825)
  t738 = extract<55:48>(v7825)
  t739 = extract<47:40>(v7825)
  t740 = extract<39:32>(v7825)
  t741 = extract<31:24>(v7825)
  t742 = extract<23:16>(v7825)
  t743 = extract<15:8>(v7825)
  t744 = extract<63:56>(v7838)
  t745 = extract<55:48>(v7838)
  t746 = extract<47:40>(v7838)
  t747 = extract<39:32>(v7838)
  t748 = extract<31:24>(v7838)
  t749 = extract<23:16>(v7838)
  t750 = extract<15:8>(v7838)
  t751 = extract<63:56>(v7851)
  t752 = extract<55:48>(v7851)
  t753 = extract<47:40>(v7851)
  t754 = extract<39:32>(v7851)
  t755 = extract<31:24>(v7851)
  t756 = extract<23:16>(v7851)
  t757 = extract<15:8>(v7851)
  t758 = extract<63:56>(v7864)
  t759 = extract<55:48>(v7864)
  t760 = extract<47:40>(v7864)
  t761 = extract<39:32>(v7864)
  t762 = extract<31:24>(v7864)
  t763 = extract<23:16>(v7864)
  t764 = extract<15:8>(v7864)
  t765 = extract<63:56>(v7877)
  t766 = extract<55:48>(v7877)
  t767 = extract<47:40>(v7877)
  t768 = extract<39:32>(v7877)
  t769 = extract<31:24>(v7877)
  t770 = extract<23:16>(v7877)
  t771 = extract<15:8>(v7877)
  t772 = extract<63:56>(v7130)
  t773 = extract<55:48>(v7130)
  t774 = extract<47:40>(v7130)
  t775 = extract<39:32>(v7130)
  t776 = extract<31:24>(v7130)
  t777 = extract<23:16>(v7130)
  t778 = extract<15:8>(v7130)
  t779 = extract<63:56>(v8044)
  t780 = extract<55:48>(v8044)
  t781 = extract<47:40>(v8044)
  t782 = extract<39:32>(v8044)
  t783 = extract<31:24>(v8044)
  t784 = extract<23:16>(v8044)
  t785 = extract<15:8>(v8044)
  t786 = extract<63:56>(v8123)
  t787 = extract<55:48>(v8123)
  t788 = extract<47:40>(v8123)
  t789 = extract<39:32>(v8123)
  t790 = extract<31:24>(v8123)
  t791 = extract<23:16>(v8123)
  t792 = extract<15:8>(v8123)
  t793 = extract<63:56>(v8166)
  t794 = extract<55:48>(v8166)
  t795 = extract<47:40>(v8166)
  t796 = extract<39:32>(v8166)
  t797 = extract<31:24>(v8166)
  t798 = extract<23:16>(v8166)
  t799 = extract<15:8>(v8166)
  t800 = extract<7:0>(v8447)
  t801 = (0x2 * extract<7:0>(v8447))
  t802 = (0x3 * extract<7:0>(v8447))
  t803 = (0x4 * extract<7:0>(v8447))
  t804 = (0x5 * extract<7:0>(v8447))
  t805 = (0x6 * extract<7:0>(v8447))
  t806 = (0x7 * extract<7:0>(v8447))
  t807 = (0x8 * extract<7:0>(v8447))
  t808 = (0x9 * extract<7:0>(v8447))
  t809 = (0xa * extract<7:0>(v8447))
  t810 = (0xb * extract<7:0>(v8447))
  t811 = (0xc * extract<7:0>(v8447))
  t812 = (0xd * extract<7:0>(v8447))
  t813 = (0xe * extract<7:0>(v8447))
  t814 = (0xf * extract<7:0>(v8447))
  t815 = (0x10 * extract<7:0>(v8447))
  t816 = (0x11 * extract<7:0>(v8447))
  t817 = (0x12 * extract<7:0>(v8447))
  t818 = (0x13 * extract<7:0>(v8447))
  t819 = (0x14 * extract<7:0>(v8447))
  t820 = (0x15 * extract<7:0>(v8447))
  t821 = (0x16 * extract<7:0>(v8447))
  t822 = (0x17 * extract<7:0>(v8447))
  t823 = (0x18 * extract<7:0>(v8447))
  t824 = (0x19 * extract<7:0>(v8447))
  t825 = (0x1a * extract<7:0>(v8447))
  t826 = (0x1b * extract<7:0>(v8447))
  t827 = (0x1c * extract<7:0>(v8447))
  t828 = (0x1d * extract<7:0>(v8447))
  t829 = (0x1e * extract<7:0>(v8447))
  t830 = (0x1f * extract<7:0>(v8447))
  t831 = (0x20 * extract<7:0>(v8447))
  t832 = (0x21 * extract<7:0>(v8447))
  t833 = (0x22 * extract<7:0>(v8447))
  t834 = (0x23 * extract<7:0>(v8447))
  t835 = (0x24 * extract<7:0>(v8447))
  t836 = (0x25 * extract<7:0>(v8447))
  t837 = (0x26 * extract<7:0>(v8447))
  t838 = (0x27 * extract<7:0>(v8447))
  t839 = (0x28 * extract<7:0>(v8447))
  t840 = (0x29 * extract<7:0>(v8447))
  t841 = (0x2a * extract<7:0>(v8447))
  t842 = (0x2b * extract<7:0>(v8447))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1414239ec: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140a1084c: mov rbp, rsp
    rbp = v2770;

    // 0x140a10856: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x140a10861: mov r10, qword ptr [r12 + 0xa8]
    r10 = v2315;

    // 0x140a10869: mov rdi, qword ptr [r12 + 0x198]
    rdi = v2731;

    // 0x140a10888: mov rdx, rsi
    rdx = v2820;

    // 0x140a108a8: mov rdx, rdi
    rdx = v2807;

    // 0x140a108b2: mov rax, r9
    rax = v2867;

    // 0x140a108cf: mov rdi, qword ptr [r12 + 8]
    rdi = v2048;

    // 0x140a108e5: mov r9, rdx
    r9 = v2857;

    // 0x140a108e8: setb bl
    rbx = t1;

    // 0x140a108ee: or bl, al
    rbx = t2;

    // 0x140a108f3: imul r8, rdi
    r8 = v2840;

    // 0x140a108fd: mov rdx, qword ptr [r12 + 0x30]
    rdx = v2050;

    // 0x140a10912: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2054;

    // 0x140a1091b: mov r8, qword ptr [r12 + 0x88]
    r8 = v2058;

    // 0x140a10927: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x140a10936: mov r14, qword ptr [r12 + 0xe8]
    r14 = v2051;

    // 0x140a1093e: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x140a1094d: mov rax, qword ptr [r12 + 0x100]
    rax = v2055;

    // 0x140a10959: mov r11, qword ptr [r12 + 0x120]
    r11 = v2057;

    // 0x140a10961: mov rbx, qword ptr [r12 + 0x150]
    rbx = v2403;

    // 0x140a1096d: mov rbx, qword ptr [r12 + 0x158]
    rbx = v2059;

    // 0x140a10975: mov r13, qword ptr [r12 + 0x170]
    r13 = v2049;

    // 0x140a109a3: mov r12, rsi
    r12 = v2820;

    // 0x140a109b6: imul r13, rdi
    r13 = v3140;

    // 0x140a109db: mov r12, rsi
    r12 = v2820;

    // 0x140a109ee: imul r13, rdi
    r13 = v3202;

    // 0x140a10a13: mov r12, rsi
    r12 = v2820;

    // 0x140a10a26: imul r13, rdi
    r13 = v3264;

    // 0x140a10a4b: mov r12, rsi
    r12 = v2820;

    // 0x140a10a5e: imul r13, rdi
    r13 = v3326;

    // 0x140a10a83: mov r15, rsi
    r15 = v2820;

    // 0x140a10a96: imul r12, rdi
    r12 = v3388;

    // 0x140a10abb: mov rbx, rsi
    rbx = v2820;

    // 0x140a10ace: imul r15, rdi
    r15 = v3450;

    // 0x140a10ae2: mov rax, qword ptr [rbp - 0x30]
    rax = v3067;

    // 0x140a10b07: imul r11, rdi
    r11 = v3512;

    // 0x140a10b25: mov rax, r10
    rax = v2805;

    // 0x140a10b4e: mov rdi, qword ptr [rbp - 0x40]
    rdi = v2998;

    // 0x140a10b59: sub rdi, rsi
    rdi = t3;

    // 0x140a10b5c: imul rdi, rcx
    rdi = v3597;

    // 0x140a10b60: mov rdx, rcx
    rdx = v3578;

    // 0x140a10b74: mov r10, qword ptr [rbp - 0xa0]
    r10 = v3024;

    // 0x140a10b7b: mov r11, r10
    r11 = v3622;

    // 0x140a10b98: mov rsi, r9
    rsi = v2935;

    // 0x140a10bab: mov r12, qword ptr [rbp - 0x38]
    r12 = v2899;

    // 0x140a10baf: imul r15, r12
    r15 = v3674;

    // 0x140a10bd3: mov r9, qword ptr [rbp - 0x10]
    r9 = v2867;

    // 0x140a10bd7: imul r11, r9
    r11 = v3715;

    // 0x140a10c05: imul rbx, rdx
    rbx = v3756;

    // 0x140a10c34: imul rdi, r12
    rdi = v3835;

    // 0x140a10c38: mov r15, r12
    r15 = v3682;

    // 0x140a10c62: imul r11, r9
    r11 = v3887;

    // 0x140a10c86: imul r8, rdx
    r8 = v3925;

    // 0x140a10c9b: mov r10, qword ptr [rbp - 0x70]
    r10 = v3011;

    // 0x140a10c9f: mov r11, r10
    r11 = v3968;

    // 0x140a10ca2: xor r11, rdi
    r11 = t4;

    // 0x140a10ca5: imul r11, rdi
    r11 = t5;

    // 0x140a10ca9: mov rcx, r11
    rcx = v3979;

    // 0x140a10cac: shr rcx, 0x3c
    rcx = t6;

    // 0x140a10cb0: mov r8, r11
    r8 = v3979;

    // 0x140a10cb3: shr r8, 0x20
    r8 = t7;

    // 0x140a10cb7: shr r8, cl
    r8 = t8;

    // 0x140a10cc4: mov r12, r10
    r12 = v3968;

    // 0x140a10cc7: xor r12, rbx
    r12 = t9;

    // 0x140a10cca: imul r12, rbx
    r12 = t10;

    // 0x140a10cce: mov rcx, r12
    rcx = v4019;

    // 0x140a10cd1: shr rcx, 0x3c
    rcx = t11;

    // 0x140a10cd5: mov rax, r12
    rax = v4019;

    // 0x140a10cd8: shr rax, 0x20
    rax = t12;

    // 0x140a10cdc: shr rax, cl
    rax = t13;

    // 0x140a10cdf: xor r8, r11
    r8 = t14;

    // 0x140a10ce2: imul r8, rdi
    r8 = t15;

    // 0x140a10ce6: xor rax, r12
    rax = t16;

    // 0x140a10ce9: imul rax, rbx
    rax = t17;

    // 0x140a10cf7: mov rbx, r10
    rbx = v3968;

    // 0x140a10cfa: xor rbx, r11
    rbx = t18;

    // 0x140a10cfd: imul rbx, r11
    rbx = t19;

    // 0x140a10d01: mov rcx, rbx
    rcx = v4081;

    // 0x140a10d04: shr rcx, 0x3c
    rcx = t20;

    // 0x140a10d08: mov rdi, rbx
    rdi = v4081;

    // 0x140a10d0b: shr rdi, 0x20
    rdi = t21;

    // 0x140a10d0f: shr rdi, cl
    rdi = t22;

    // 0x140a10d12: xor rdi, rbx
    rdi = t23;

    // 0x140a10d15: imul rdi, r11
    rdi = t24;

    // 0x140a10d19: xor rdi, r8
    rdi = t25;

    // 0x140a10d26: mov rbx, r10
    rbx = v3968;

    // 0x140a10d29: xor rbx, r11
    rbx = t26;

    // 0x140a10d2c: imul rbx, r11
    rbx = t27;

    // 0x140a10d30: mov rcx, rbx
    rcx = v4139;

    // 0x140a10d33: shr rcx, 0x3c
    rcx = t28;

    // 0x140a10d37: mov r12, rbx
    r12 = v4139;

    // 0x140a10d3a: shr r12, 0x20
    r12 = t29;

    // 0x140a10d3e: shr r12, cl
    r12 = t30;

    // 0x140a10d4b: xor rcx, rdi
    rcx = t31;

    // 0x140a10d4e: xor r12, rbx
    r12 = t32;

    // 0x140a10d51: imul r12, r11
    r12 = t33;

    // 0x140a10d55: xor r12, r8
    r12 = t34;

    // 0x140a10d62: xor r11, r12
    r11 = t35;

    // 0x140a10d65: xor rax, r8
    rax = t36;

    // 0x140a10d79: add rdi, rax
    rdi = t37;

    // 0x140a10d7e: or r11, rcx
    r11 = t38;

    // 0x140a10d81: sete bl
    rbx = t39;

    // 0x140a10d8e: mov r12, r10
    r12 = v3968;

    // 0x140a10d91: xor r12, r11
    r12 = t40;

    // 0x140a10d94: imul r12, r11
    r12 = t41;

    // 0x140a10d98: mov rcx, r12
    rcx = v4259;

    // 0x140a10d9b: shr rcx, 0x3c
    rcx = t42;

    // 0x140a10d9f: mov r13, r12
    r13 = v4259;

    // 0x140a10da2: shr r13, 0x20
    r13 = t43;

    // 0x140a10da6: shr r13, cl
    r13 = t44;

    // 0x140a10da9: xor r13, r12
    r13 = t45;

    // 0x140a10dac: imul r13, r11
    r13 = t46;

    // 0x140a10db0: xor r13, r8
    r13 = t47;

    // 0x140a10dc5: sete al
    rax = t48;

    // 0x140a10dc8: and eax, ebx
    rax = t49;

    // 0x140a10dca: mov rdx, rax
    rdx = v4321;

    // 0x140a10dde: mov r12, r14
    r12 = v3037;

    // 0x140a10de1: xor r12, rbx
    r12 = t50;

    // 0x140a10de4: imul r12, rbx
    r12 = t51;

    // 0x140a10de8: mov rcx, r12
    rcx = v4352;

    // 0x140a10deb: shr rcx, 0x3c
    rcx = t52;

    // 0x140a10def: mov r11, r12
    r11 = v4352;

    // 0x140a10df2: shr r11, 0x20
    r11 = t53;

    // 0x140a10df6: shr r11, cl
    r11 = t54;

    // 0x140a10e03: mov r8, r14
    r8 = v3037;

    // 0x140a10e06: xor r8, r13
    r8 = t55;

    // 0x140a10e09: imul r8, r13
    r8 = t56;

    // 0x140a10e0d: mov rcx, r8
    rcx = v4392;

    // 0x140a10e10: shr rcx, 0x3c
    rcx = t57;

    // 0x140a10e14: mov rax, r8
    rax = v4392;

    // 0x140a10e17: shr rax, 0x20
    rax = t58;

    // 0x140a10e1b: shr rax, cl
    rax = t59;

    // 0x140a10e1e: xor r11, r12
    r11 = t60;

    // 0x140a10e21: imul r11, rbx
    r11 = t61;

    // 0x140a10e25: xor rax, r8
    rax = t62;

    // 0x140a10e28: imul rax, r13
    rax = t63;

    // 0x140a10e2c: xor r11, rax
    r11 = t64;

    // 0x140a10e39: xor rbx, r11
    rbx = t65;

    // 0x140a10e46: mov r11, r14
    r11 = v3037;

    // 0x140a10e49: xor r11, r8
    r11 = t66;

    // 0x140a10e4c: imul r11, r8
    r11 = t67;

    // 0x140a10e50: mov rcx, r11
    rcx = v4470;

    // 0x140a10e53: shr rcx, 0x3c
    rcx = t68;

    // 0x140a10e57: mov r12, r11
    r12 = v4470;

    // 0x140a10e5a: shr r12, 0x20
    r12 = t69;

    // 0x140a10e5e: shr r12, cl
    r12 = t70;

    // 0x140a10e61: xor r12, r11
    r12 = t71;

    // 0x140a10e64: imul r12, r8
    r12 = t72;

    // 0x140a10e68: xor r12, rax
    r12 = t73;

    // 0x140a10e75: xor rcx, r12
    rcx = t74;

    // 0x140a10e78: imul rdi, rdx
    rdi = t75;

    // 0x140a10e7e: mov rsi, r15
    rsi = v3847;

    // 0x140a10e91: sub r11, rdi
    r11 = t76;

    // 0x140a10e94: imul r11, rdx
    r11 = v4554;

    // 0x140a10e98: or rcx, rbx
    rcx = t77;

    // 0x140a10e9b: sete bl
    rbx = t78;

    // 0x140a10ea8: mov r12, r14
    r12 = v3037;

    // 0x140a10eab: xor r12, r8
    r12 = t79;

    // 0x140a10eae: imul r12, r8
    r12 = t80;

    // 0x140a10eb2: mov rcx, r12
    rcx = v4586;

    // 0x140a10eb5: shr rcx, 0x3c
    rcx = t81;

    // 0x140a10eb9: mov r13, r12
    r13 = v4586;

    // 0x140a10ebc: shr r13, 0x20
    r13 = t82;

    // 0x140a10ec0: shr r13, cl
    r13 = t83;

    // 0x140a10ec3: xor r13, r12
    r13 = t84;

    // 0x140a10ec6: imul r13, r8
    r13 = t85;

    // 0x140a10eca: and sil, bl
    rsi = t86;

    // 0x140a10ecd: xor r13, rax
    r13 = t87;

    // 0x140a10edf: sete dl
    rdx = t88;

    // 0x140a10eec: xor r14, r8
    r14 = t89;

    // 0x140a10eef: imul r14, r8
    r14 = t90;

    // 0x140a10ef3: mov rcx, r14
    rcx = v4668;

    // 0x140a10ef6: shr rcx, 0x3c
    rcx = t91;

    // 0x140a10efa: mov rbx, r14
    rbx = v4668;

    // 0x140a10efd: shr rbx, 0x20
    rbx = t92;

    // 0x140a10f01: shr rbx, cl
    rbx = t93;

    // 0x140a10f04: movzx ecx, sil
    rcx = t94;

    // 0x140a10f08: and edx, ecx
    rdx = t95;

    // 0x140a10f0e: xor rbx, r14
    rbx = t96;

    // 0x140a10f11: imul rbx, r8
    rbx = t97;

    // 0x140a10f15: xor rbx, rax
    rbx = t98;

    // 0x140a10f18: add r11, rdi
    r11 = t99;

    // 0x140a10f1b: sub rbx, r11
    rbx = t100;

    // 0x140a10f28: add r15, rbx
    r15 = t101;

    // 0x140a10f2b: imul r15, rdx
    r15 = t102;

    // 0x140a10f2f: add r15, r11
    r15 = t103;

    // 0x140a10f3c: mov rdx, qword ptr [rbp - 0x40]
    rdx = v2998;

    // 0x140a10f40: mov rax, rdx
    rax = v4778;

    // 0x140a10f43: xor rax, rdi
    rax = t104;

    // 0x140a10f46: imul rax, rdi
    rax = t105;

    // 0x140a10f4a: mov rcx, rax
    rcx = v4789;

    // 0x140a10f4d: shr rcx, 0x3c
    rcx = t106;

    // 0x140a10f51: mov r9, rax
    r9 = v4789;

    // 0x140a10f54: shr r9, 0x20
    r9 = t107;

    // 0x140a10f58: shr r9, cl
    r9 = t108;

    // 0x140a10f5b: xor r9, rax
    r9 = t109;

    // 0x140a10f68: mov r11, rdx
    r11 = v4778;

    // 0x140a10f6b: xor r11, rax
    r11 = t110;

    // 0x140a10f6e: imul r11, rax
    r11 = t111;

    // 0x140a10f72: mov rcx, r11
    rcx = v4836;

    // 0x140a10f75: shr rcx, 0x3c
    rcx = t112;

    // 0x140a10f79: mov r8, r11
    r8 = v4836;

    // 0x140a10f7c: shr r8, 0x20
    r8 = t113;

    // 0x140a10f80: shr r8, cl
    r8 = t114;

    // 0x140a10f83: imul r9, rdi
    r9 = t115;

    // 0x140a10f87: xor r8, r11
    r8 = t116;

    // 0x140a10f8a: imul r8, rax
    r8 = t117;

    // 0x140a10f8e: xor r8, r9
    r8 = t118;

    // 0x140a10f9b: mov rdi, rdx
    rdi = v4778;

    // 0x140a10f9e: xor rdi, rax
    rdi = t119;

    // 0x140a10fa1: imul rdi, rax
    rdi = t120;

    // 0x140a10fa5: mov rcx, rdi
    rcx = v4898;

    // 0x140a10fa8: shr rcx, 0x3c
    rcx = t121;

    // 0x140a10fac: mov r11, rdi
    r11 = v4898;

    // 0x140a10faf: shr r11, 0x20
    r11 = t122;

    // 0x140a10fb3: shr r11, cl
    r11 = t123;

    // 0x140a10fc0: xor rcx, r8
    rcx = t124;

    // 0x140a10fc3: xor r11, rdi
    r11 = t125;

    // 0x140a10fc6: imul r11, rax
    r11 = t126;

    // 0x140a10fca: xor r11, r9
    r11 = t127;

    // 0x140a10fd7: xor r8, r11
    r8 = t128;

    // 0x140a10fda: or r8, rcx
    r8 = t129;

    // 0x140a10fe7: mov rdi, rdx
    rdi = v4778;

    // 0x140a10fea: mov rsi, rdx
    rsi = v4778;

    // 0x140a10fed: xor rdi, rax
    rdi = t130;

    // 0x140a10ff0: imul rdi, rax
    rdi = t131;

    // 0x140a10ff4: mov rcx, rdi
    rcx = v4983;

    // 0x140a10ff7: shr rcx, 0x3c
    rcx = t132;

    // 0x140a10ffb: mov r11, rdi
    r11 = v4983;

    // 0x140a10ffe: shr r11, 0x20
    r11 = t133;

    // 0x140a11002: shr r11, cl
    r11 = t134;

    // 0x140a11005: xor r11, rdi
    r11 = t135;

    // 0x140a11008: imul r11, rax
    r11 = t136;

    // 0x140a1100c: xor r11, r9
    r11 = t137;

    // 0x140a11019: xor rax, r11
    rax = t138;

    // 0x140a1101c: mov r14, qword ptr [rbp - 0x18]
    r14 = v3662;

    // 0x140a11023: mov rdx, qword ptr [rbp - 0x10]
    rdx = v2867;

    // 0x140a11033: sub rdi, r15
    rdi = t139;

    // 0x140a1103d: imul rdi, rcx
    rdi = v5054;

    // 0x140a11041: or rax, r8
    rax = t140;

    // 0x140a1104a: sete r13b
    r13 = t141;

    // 0x140a1104e: and r13d, edx
    r13 = t142;

    // 0x140a1105b: mov rdx, rsi
    rdx = v4974;

    // 0x140a1105e: xor rdx, rax
    rdx = t143;

    // 0x140a11061: imul rdx, rax
    rdx = t144;

    // 0x140a11065: mov rcx, rdx
    rcx = v5109;

    // 0x140a11068: shr rcx, 0x3c
    rcx = t145;

    // 0x140a1106c: mov r8, rdx
    r8 = v5109;

    // 0x140a1106f: shr r8, 0x20
    r8 = t146;

    // 0x140a11073: shr r8, cl
    r8 = t147;

    // 0x140a11076: xor r8, rdx
    r8 = t148;

    // 0x140a11079: imul r8, rax
    r8 = t149;

    // 0x140a1107d: xor r8, r9
    r8 = t150;

    // 0x140a11080: sub r8, r15
    r8 = t151;

    // 0x140a11083: sub r8, rdi
    r8 = t152;

    // 0x140a11090: mov r11, r10
    r11 = v3968;

    // 0x140a11093: xor r11, rax
    r11 = t153;

    // 0x140a11096: imul r11, rax
    r11 = t154;

    // 0x140a1109a: mov rcx, r11
    rcx = v5183;

    // 0x140a1109d: shr rcx, 0x3c
    rcx = t155;

    // 0x140a110a1: mov r9, r11
    r9 = v5183;

    // 0x140a110a4: shr r9, 0x20
    r9 = t156;

    // 0x140a110a8: shr r9, cl
    r9 = t157;

    // 0x140a110b5: add rsi, r8
    rsi = t158;

    // 0x140a110b8: xor r9, r11
    r9 = t159;

    // 0x140a110bb: imul r9, rax
    r9 = t160;

    // 0x140a110c9: mov r11, r10
    r11 = v3968;

    // 0x140a110cc: xor r11, rax
    r11 = t161;

    // 0x140a110cf: imul r11, rax
    r11 = t162;

    // 0x140a110d3: mov rcx, r11
    rcx = v5244;

    // 0x140a110d6: shr rcx, 0x3c
    rcx = t163;

    // 0x140a110da: mov r8, r11
    r8 = v5244;

    // 0x140a110dd: shr r8, 0x20
    r8 = t164;

    // 0x140a110e1: shr r8, cl
    r8 = t165;

    // 0x140a110e4: xor r8, r11
    r8 = t166;

    // 0x140a110e7: imul r8, rax
    r8 = t167;

    // 0x140a110eb: xor r9, r8
    r9 = t168;

    // 0x140a110f8: mov r11, r10
    r11 = v3968;

    // 0x140a110fb: xor r11, rax
    r11 = t169;

    // 0x140a110fe: imul r11, rax
    r11 = t170;

    // 0x140a11102: mov rcx, r11
    rcx = v5302;

    // 0x140a11105: shr rcx, 0x3c
    rcx = t171;

    // 0x140a11109: mov r12, r11
    r12 = v5302;

    // 0x140a1110c: shr r12, 0x20
    r12 = t172;

    // 0x140a11110: shr r12, cl
    r12 = t173;

    // 0x140a1111d: xor rcx, r9
    rcx = t174;

    // 0x140a11120: xor r12, r11
    r12 = t175;

    // 0x140a11123: imul r12, rax
    r12 = t176;

    // 0x140a11127: xor r12, r8
    r12 = t177;

    // 0x140a11134: xor rbx, r12
    rbx = t178;

    // 0x140a11137: or rbx, rcx
    rbx = t179;

    // 0x140a11144: mov r9, r10
    r9 = v3968;

    // 0x140a11147: xor r9, rax
    r9 = t180;

    // 0x140a1114a: imul r9, rax
    r9 = t181;

    // 0x140a1114e: mov rcx, r9
    rcx = v5385;

    // 0x140a11151: shr rcx, 0x3c
    rcx = t182;

    // 0x140a11155: mov r11, r9
    r11 = v5385;

    // 0x140a11158: shr r11, 0x20
    r11 = t183;

    // 0x140a1115c: shr r11, cl
    r11 = t184;

    // 0x140a1115f: xor r11, r9
    r11 = t185;

    // 0x140a11162: imul r11, rax
    r11 = t186;

    // 0x140a11166: xor r11, r8
    r11 = t187;

    // 0x140a11173: xor rax, r11
    rax = t188;

    // 0x140a1117a: imul rsi, r13
    rsi = t189;

    // 0x140a1117e: mov rdx, qword ptr [rbp - 0x20]
    rdx = v3609;

    // 0x140a11187: lea r9, [rdi + rsi]
    r9 = t190;

    // 0x140a1118b: add r9, r15
    r9 = t191;

    // 0x140a11198: sub r11, r9
    r11 = t192;

    // 0x140a111a2: imul r11, rcx
    r11 = v5479;

    // 0x140a111a8: or rax, rbx
    rax = t193;

    // 0x140a111ab: sete cl
    rcx = t194;

    // 0x140a111ae: mov r12, rcx
    r12 = v5518;

    // 0x140a111bb: xor r10, rax
    r10 = t195;

    // 0x140a111be: imul r10, rax
    r10 = t196;

    // 0x140a111c2: mov rcx, r10
    rcx = v5531;

    // 0x140a111c5: shr rcx, 0x3c
    rcx = t197;

    // 0x140a111c9: mov r14, r10
    r14 = v5531;

    // 0x140a111cc: shr r14, 0x20
    r14 = t198;

    // 0x140a111d0: shr r14, cl
    r14 = t199;

    // 0x140a111d3: and r12d, edx
    r12 = t200;

    // 0x140a111d6: xor r14, r10
    r14 = t201;

    // 0x140a111d9: imul r14, rax
    r14 = t202;

    // 0x140a111dd: xor r14, r8
    r14 = t203;

    // 0x140a111e7: mov rax, r14
    rax = v5579;

    // 0x140a111ea: sub rax, r15
    rax = t204;

    // 0x140a111ed: sub rax, rdi
    rax = t205;

    // 0x140a111f0: sub rax, rsi
    rax = t206;

    // 0x140a111f3: sub rax, r11
    rax = t207;

    // 0x140a11200: add rcx, rax
    rcx = t208;

    // 0x140a11203: add r9, qword ptr [rbp - 0xb0]
    r9 = t209;

    // 0x140a1120a: add r9, r11
    r9 = t210;

    // 0x140a11217: add rax, r9
    rax = t211;

    // 0x140a1121a: imul rcx, r12
    rcx = t212;

    // 0x140a11225: add rax, rcx
    rax = t213;

    // 0x140a1122f: mov rdi, qword ptr [rbp - 0x98]
    rdi = v3039;

    // 0x140a11236: mov rsi, rdi
    rsi = v5701;

    // 0x140a11247: mov rax, rsi
    rax = v5705;

    // 0x140a1124d: mov rcx, rax
    rcx = v5716;

    // 0x140a11262: mov rdx, rdi
    rdx = v5701;

    // 0x140a1127c: add rax, rcx
    rax = v5721;

    // 0x140a1128e: add rsi, rsi
    rsi = v5794;

    // 0x140a1129b: lea rcx, [rax + rdi]
    rcx = v5809;

    // 0x140a1129f: mov r8, rcx
    r8 = v5811;

    // 0x140a112a2: sub rcx, rsi
    rcx = v5811;

    // 0x140a112a8: mov rsi, rax
    rsi = v5776;

    // 0x140a112ec: mov r10, qword ptr [rbp - 0x18]
    r10 = v3662;

    // 0x140a112fd: mov rcx, qword ptr [rbp - 0x90]
    rcx = v3543;

    // 0x140a1130a: mov rdx, qword ptr [rbp - 0x38]
    rdx = v4702;

    // 0x140a1130e: or rdx, qword ptr [rbp - 0x30]
    rdx = t214;

    // 0x140a11312: mov r9, qword ptr [rbp - 0x48]
    r9 = v2912;

    // 0x140a11316: sub r9, rsi
    r9 = t215;

    // 0x140a11319: mov rax, r9
    rax = v5972;

    // 0x140a1131c: imul rax, rdx
    rax = t216;

    // 0x140a11320: mov r15, rdx
    r15 = v5963;

    // 0x140a11327: mov rdx, rdi
    rdx = v5953;

    // 0x140a1132d: add rsi, rax
    rsi = t217;

    // 0x140a11330: or r13, qword ptr [rbp - 0x60]
    r13 = t218;

    // 0x140a11338: sub rdx, rax
    rdx = t219;

    // 0x140a1133b: imul rdx, r13
    rdx = t220;

    // 0x140a1133f: mov r8, qword ptr [rbp - 0x28]
    r8 = v3052;

    // 0x140a11343: sub r8, rsi
    r8 = t221;

    // 0x140a11346: add rsi, rdx
    rsi = t222;

    // 0x140a11349: sub r8, rdx
    r8 = t223;

    // 0x140a1134c: add rdx, rax
    rdx = t224;

    // 0x140a1134f: sub r9, rdx
    r9 = t225;

    // 0x140a11352: imul r8, qword ptr [rbp - 0x10]
    r8 = v6065;

    // 0x140a11357: add rsi, r8
    rsi = t226;

    // 0x140a1135a: sub r9, r8
    r9 = t227;

    // 0x140a1135d: imul r9, r12
    r9 = t228;

    // 0x140a11361: add r9, rsi
    r9 = t229;

    // 0x140a11388: mov rax, qword ptr [rbp - 0x50]
    rax = v2972;

    // 0x140a1138c: lea rsi, [r10 + rax]
    rsi = t230;

    // 0x140a11390: imul r15, rsi
    r15 = t231;

    // 0x140a11398: mov r15, qword ptr [rbp - 0x70]
    r15 = v3011;

    // 0x140a1139c: mov eax, r15d
    rax = t232;

    // 0x140a1139f: and eax, 0xe69043d
    rax = t233;

    // 0x140a113a4: add eax, eax
    rax = t234;

    // 0x140a113ac: lea r12d, [r15 + r8]
    r12 = t235;

    // 0x140a113b5: and r12d, edx
    r12 = t236;

    // 0x140a113b8: neg eax
    rax = t237;

    // 0x140a113ba: add eax, r15d
    rax = t238;

    // 0x140a113bd: add eax, 0x4e69043d
    rax = t239;

    // 0x140a113c2: and eax, edx
    rax = t240;

    // 0x140a113c4: mov r11, r15
    r11 = v6178;

    // 0x140a113c7: shr r11, 0x1f
    r11 = t241;

    // 0x140a113cb: mov r9, r15
    r9 = v6178;

    // 0x140a113ce: shr r9, 0x1e
    r9 = t242;

    // 0x140a113d2: and r9d, 0x4eaab945
    r9 = t243;

    // 0x140a113de: setb bl
    rbx = t244;

    // 0x140a113e7: seta r8b
    r8 = t245;

    // 0x140a113eb: add r11d, ebx
    r11 = t246;

    // 0x140a113f4: lea r13d, [r11 + r12]
    r13 = t247;

    // 0x140a113f8: mov ecx, r13d
    rcx = t247;

    // 0x140a113fb: sub r13d, r9d
    r13 = t248;

    // 0x140a113fe: sub r13d, r8d
    r13 = t249;

    // 0x140a11401: mov edx, r13d
    rdx = t249;

    // 0x140a11404: shl r13, 0x1f
    r13 = t250;

    // 0x140a11408: or rax, r13
    rax = t251;

    // 0x140a11411: and ecx, r13d
    rcx = t252;

    // 0x140a11414: and edx, r13d
    rdx = t253;

    // 0x140a11417: mov r13, r15
    r13 = v6178;

    // 0x140a1141a: shr r13, 0x3e
    r13 = t254;

    // 0x140a11425: sete r11b
    r11 = t255;

    // 0x140a11429: and bl, r11b
    rbx = t256;

    // 0x140a1142f: setb r11b
    r11 = t257;

    // 0x140a11433: or r11b, bl
    r11 = t258;

    // 0x140a11438: seta cl
    rcx = t259;

    // 0x140a1143b: add r9d, r8d
    r9 = t260;

    // 0x140a1143e: neg r9d
    r9 = t261;

    // 0x140a11448: sete dl
    rdx = t262;

    // 0x140a1144b: add r11b, r13b
    r11 = t263;

    // 0x140a1144e: and r8b, dl
    r8 = t264;

    // 0x140a11451: or r8b, cl
    r8 = t265;

    // 0x140a11459: mov r13, r15
    r13 = v6178;

    // 0x140a1145c: sbb r11b, r8b
    r11 = t266;

    // 0x140a11469: mov rdx, qword ptr [rbp - 0x58]
    rdx = v3947;

    // 0x140a1146d: mov r8, qword ptr [rbp - 0xc0]
    r8 = v3795;

    // 0x140a11478: movzx ecx, r11b
    rcx = t267;

    // 0x140a1147c: shl rcx, 0x3e
    rcx = t268;

    // 0x140a1148a: and rax, rdx
    rax = t269;

    // 0x140a1148d: add rax, r10
    rax = t270;

    // 0x140a11490: add rax, rcx
    rax = t271;

    // 0x140a114a0: mov r15, qword ptr [rbp - 0x28]
    r15 = v6163;

    // 0x140a114a4: sub rax, r15
    rax = t272;

    // 0x140a114a7: mov r12, qword ptr [rbp - 0x78]
    r12 = v6017;

    // 0x140a114ab: imul rax, r12
    rax = t273;

    // 0x140a114af: sub rsi, r15
    rsi = t274;

    // 0x140a114b2: sub rsi, rax
    rsi = t275;

    // 0x140a114b5: add r15, r9
    r15 = t276;

    // 0x140a114b8: add r15, rax
    r15 = t277;

    // 0x140a114bb: mov r8, qword ptr [rbp - 0x88]
    r8 = v5561;

    // 0x140a114c2: or r8, qword ptr [rbp - 0x10]
    r8 = t278;

    // 0x140a114c6: imul rsi, r8
    rsi = t279;

    // 0x140a114ca: add r15, rsi
    r15 = t280;

    // 0x140a114d8: mov rax, qword ptr [rbp - 0x30]
    rax = v4534;

    // 0x140a114dc: mov rbx, qword ptr [rbp - 0x60]
    rbx = v5062;

    // 0x140a114e0: or rax, rbx
    rax = v6642;

    // 0x140a114e3: mov r14, qword ptr [rbp - 0x80]
    r14 = v5091;

    // 0x140a114e7: or rax, r14
    rax = t281;

    // 0x140a114ea: or rax, r8
    rax = t282;

    // 0x140a114ed: mov r11, qword ptr [rbp - 0x38]
    r11 = v4702;

    // 0x140a114f1: or rax, r11
    rax = t283;

    // 0x140a114f4: imul rax, r10
    rax = t284;

    // 0x140a114f8: add rax, r9
    rax = t285;

    // 0x140a114ff: mov rax, qword ptr [rbp - 0x18]
    rax = v3662;

    // 0x140a11508: mov rdx, qword ptr [rbp - 0x48]
    rdx = v2912;

    // 0x140a1150c: mov rsi, qword ptr [rbp - 0x40]
    rsi = v2998;

    // 0x140a11510: sub rsi, rdx
    rsi = t286;

    // 0x140a11519: mov rcx, r11
    rcx = v6669;

    // 0x140a1151c: or rcx, rax
    rcx = v6733;

    // 0x140a1151f: imul rcx, rsi
    rcx = t287;

    // 0x140a11523: sub rdi, rdx
    rdi = t288;

    // 0x140a11526: add rdx, rcx
    rdx = t289;

    // 0x140a11529: sub rdi, rcx
    rdi = t290;

    // 0x140a1152c: sub rsi, rcx
    rsi = t291;

    // 0x140a1152f: imul rdi, r12
    rdi = t292;

    // 0x140a11533: add rdx, rdi
    rdx = t293;

    // 0x140a11536: mov rcx, rsi
    rcx = v6770;

    // 0x140a11539: sub rcx, rdi
    rcx = t294;

    // 0x140a1153c: imul rcx, r8
    rcx = t295;

    // 0x140a11540: add rcx, rdx
    rcx = t296;

    // 0x140a11547: or rax, rbx
    rax = v6644;

    // 0x140a1154a: or rax, r14
    rax = t297;

    // 0x140a1154d: or rax, r8
    rax = t298;

    // 0x140a1155a: mov rsi, qword ptr [rbp - 0x90]
    rsi = v3543;

    // 0x140a1158d: or rax, r11
    rax = t299;

    // 0x140a11590: imul rsi, rax
    rsi = t300;

    // 0x140a11594: add rdx, rsi
    rdx = t301;

    // 0x140a1159b: mov rcx, r13
    rcx = v6481;

    // 0x140a1159e: mov r8, qword ptr [rbp - 0x68]
    r8 = v3082;

    // 0x140a115a2: sub rcx, r8
    rcx = t302;

    // 0x140a115a5: imul rcx, rax
    rcx = t303;

    // 0x140a115a9: add rcx, r8
    rcx = t304;

    // 0x140a115b5: mov r9, qword ptr [rbp - 0x50]
    r9 = v2972;

    // 0x140a115b9: lea ecx, [r9 + rsi]
    rcx = t305;

    // 0x140a115c2: and ecx, edx
    rcx = t306;

    // 0x140a115c4: mov rdi, r9
    rdi = v6945;

    // 0x140a115c7: shr rdi, 0x1d
    rdi = t307;

    // 0x140a115cf: setb bl
    rbx = t308;

    // 0x140a115d2: add edi, ebx
    rdi = t309;

    // 0x140a115d4: add edx, edi
    rdx = t310;

    // 0x140a115d6: mov rsi, rdx
    rsi = v6996;

    // 0x140a115d9: shl rsi, 0x1d
    rsi = t311;

    // 0x140a115dd: or rcx, rsi
    rcx = t312;

    // 0x140a115e0: shr r9, 0x3a
    r9 = t313;

    // 0x140a115ea: sete sil
    rsi = t314;

    // 0x140a115ee: and bl, sil
    rbx = t315;

    // 0x140a115f1: not edx
    rdx = t316;

    // 0x140a115f9: setne dl
    rdx = t317;

    // 0x140a115fc: or dl, bl
    rdx = t318;

    // 0x140a115fe: add dl, r9b
    rdx = t319;

    // 0x140a1160b: and rsi, rcx
    rsi = t320;

    // 0x140a1160e: dec dl
    rdx = t321;

    // 0x140a11610: movzx ecx, dl
    rcx = t322;

    // 0x140a11613: shl rcx, 0x3a
    rcx = t323;

    // 0x140a11617: or rsi, rcx
    rsi = t324;

    // 0x140a11624: imul rcx, rsi
    rcx = t325;

    // 0x140a11632: imul r15, rsi
    r15 = t326;

    // 0x140a11636: mov r11, qword ptr [rbp - 0x98]
    r11 = v3039;

    // 0x140a1163d: add r15, r11
    r15 = v7112;

    // 0x140a11640: imul r15, rax
    r15 = t327;

    // 0x140a11644: add r15, rcx
    r15 = t328;

    // 0x140a11651: mov r9, r13
    r9 = v6481;

    // 0x140a11654: and rax, r13
    rax = t329;

    // 0x140a11657: add rax, rax
    rax = t330;

    // 0x140a11664: lea rsi, [rdx + r13]
    rsi = t331;

    // 0x140a11668: mov rdi, rsi
    rdi = v7159;

    // 0x140a1166b: sub rsi, rax
    rsi = t332;

    // 0x140a11678: and rdi, rax
    rdi = t333;

    // 0x140a1167b: mov rcx, r13
    rcx = v6481;

    // 0x140a1167e: shr rcx, 0x2a
    rcx = t334;

    // 0x140a11682: shr r9, 0x29
    r9 = t335;

    // 0x140a11686: and r9d, 0x9e51b
    r9 = t336;

    // 0x140a11690: adc ecx, 0
    rcx = t337;

    // 0x140a11693: and rsi, rax
    rsi = t338;

    // 0x140a11699: sbb ecx, r9d
    rcx = t339;

    // 0x140a1169c: add ecx, 0x4f28d
    rcx = t340;

    // 0x140a116a2: shl rcx, 0x2a
    rcx = t341;

    // 0x140a116a6: or rcx, rsi
    rcx = t342;

    // 0x140a116ae: mov rdi, r11
    rdi = v7116;

    // 0x140a116b4: mov rax, r11
    rax = v7116;

    // 0x140a116be: mov rdx, r8
    rdx = v6910;

    // 0x140a116c1: sub rdx, rcx
    rdx = t343;

    // 0x140a116c8: mov rsi, qword ptr [rbp - 0x20]
    rsi = v5963;

    // 0x140a116cc: imul rsi, rdx
    rsi = t344;

    // 0x140a116d4: add rcx, rsi
    rcx = t345;

    // 0x140a116de: mov r8, rdx
    r8 = v7341;

    // 0x140a116f0: add r8, rsi
    r8 = v7354;

    // 0x140a116fa: mov r10, r13
    r10 = v7377;

    // 0x140a11701: add r10, r8
    r10 = v7369;

    // 0x140a1177b: mov rdx, rsi
    rdx = v7407;

    // 0x140a11800: mov r12, qword ptr [rbp - 0xe8]
    r12 = v2673;

    // 0x140a11807: mov r13, qword ptr [rbp - 0xc8]
    r13 = v5682;

    // 0x140a11812: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v6113;

    // 0x140a1181e: mov rsi, qword ptr [rbp - 0x28]
    rsi = v6615;

    // 0x140a11827: mov rsi, qword ptr [rbp - 0x58]
    rsi = v6682;

    // 0x140a11830: mov rsi, qword ptr [rbp - 0x40]
    rsi = v6804;

    // 0x140a11839: mov rsi, qword ptr [rbp - 0x48]
    rsi = v6924;

    // 0x140a11845: mov rsi, qword ptr [rbp - 0x18]
    rsi = v6889;

    // 0x140a1187a: sub r14, rcx
    r14 = t346;

    // 0x140a1187d: add r14, rax
    r14 = t347;

    // 0x140a11880: imul r14, qword ptr [rbp - 0x78]
    r14 = t348;

    // 0x140a11885: mov rax, qword ptr [rbp - 0xa8]
    rax = v2985;

    // 0x140a1188c: sub rax, rcx
    rax = t349;

    // 0x140a1188f: add rcx, r14
    rcx = t350;

    // 0x140a11892: sub rax, r14
    rax = t351;

    // 0x140a11895: add r14, qword ptr [rbp - 0x20]
    r14 = t352;

    // 0x140a11899: mov rdx, qword ptr [rbp - 0x68]
    rdx = v7297;

    // 0x140a1189d: sub rdx, r14
    rdx = t353;

    // 0x140a118a0: mov rbx, qword ptr [rbp - 0x10]
    rbx = v5487;

    // 0x140a118a4: imul rax, rbx
    rax = v7990;

    // 0x140a118a8: add rcx, rax
    rcx = t354;

    // 0x140a118ab: sub rdx, rax
    rdx = t355;

    // 0x140a118ae: mov r11, qword ptr [rbp - 0x88]
    r11 = v5561;

    // 0x140a118b5: imul rdx, r11
    rdx = t356;

    // 0x140a118b9: add rdx, rcx
    rdx = t357;

    // 0x140a118c4: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v2792;

    // 0x140a118cb: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v4204;

    // 0x140a118d2: add rcx, rsi
    rcx = t358;

    // 0x140a118df: sub rax, rcx
    rax = t359;

    // 0x140a118e2: mov r8, qword ptr [rbp - 0x30]
    r8 = v4534;

    // 0x140a118e6: imul rax, r8
    rax = v8077;

    // 0x140a118ea: add rax, rcx
    rax = t360;

    // 0x140a118f7: sub rcx, rax
    rcx = t361;

    // 0x140a11904: add rdx, rax
    rdx = t362;

    // 0x140a11907: imul rcx, r11
    rcx = t363;

    // 0x140a1190b: add rdx, rcx
    rdx = t364;

    // 0x140a11920: add rax, qword ptr [rbp - 0xd0]
    rax = t365;

    // 0x140a11927: imul rax, r11
    rax = t366;

    // 0x140a11938: add rcx, rax
    rcx = t367;

    // 0x140a1194d: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v4321;

    // 0x140a11954: imul rax, rdx
    rax = t368;

    // 0x140a11962: imul rcx, rdx
    rcx = t369;

    // 0x140a11970: lea rdx, [rcx + rdi]
    rdx = t370;

    // 0x140a11974: imul rdx, r8
    rdx = v8201;

    // 0x140a11978: sub rcx, rdx
    rcx = t371;

    // 0x140a11985: add rsi, rcx
    rsi = t372;

    // 0x140a11988: imul rsi, qword ptr [rbp - 0x38]
    rsi = t373;

    // 0x140a1198d: sub rcx, rsi
    rcx = t374;

    // 0x140a1199a: add r8, rcx
    r8 = t375;

    // 0x140a1199d: imul r8, qword ptr [rbp - 0x60]
    r8 = v8239;

    // 0x140a119a2: sub rcx, r8
    rcx = t376;

    // 0x140a119af: add r9, rcx
    r9 = t377;

    // 0x140a119b2: imul r9, qword ptr [rbp - 0x80]
    r9 = t378;

    // 0x140a119b7: sub rcx, r9
    rcx = t379;

    // 0x140a119c4: add r10, rcx
    r10 = t380;

    // 0x140a119c7: imul r10, rbx
    r10 = v8283;

    // 0x140a119cb: sub rcx, r10
    rcx = t381;

    // 0x140a119ce: add rcx, rdi
    rcx = t382;

    // 0x140a119d1: imul rcx, r11
    rcx = t383;

    // 0x140a119d5: add rax, qword ptr [rbp - 0xa0]
    rax = t384;

    // 0x140a119dc: add rax, rdx
    rax = t385;

    // 0x140a119df: add rax, rsi
    rax = t386;

    // 0x140a119e2: add rax, r8
    rax = t387;

    // 0x140a119e5: add rax, r9
    rax = t388;

    // 0x140a119e8: add rax, r10
    rax = t389;

    // 0x140a119eb: add rax, rcx
    rax = t390;

    // 0x140a119f8: add rcx, rax
    rcx = t391;

    // 0x140a119fb: add rcx, r13
    rcx = t392;

    // 0x140a11a05: pop rbp
    rbp = v2057;

    // 0x1403fa8c4: mov rsp, r12
    rsp = v7797;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7812;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7825;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v7838;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7851;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v7864;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v2051;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7130;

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
    rdx = v8044;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403fa8d4: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t393;
    *(uint8_t*)0x7fff001fee4e = t394;
    *(uint8_t*)0x7fff001fee4d = t395;
    *(uint8_t*)0x7fff001fee4c = t396;
    *(uint8_t*)0x7fff001fee4b = t397;
    *(uint8_t*)0x7fff001fee4a = t398;
    *(uint8_t*)0x7fff001fee49 = t399;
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
    *(uint8_t*)0x7fff001fee77 = t400;
    *(uint8_t*)0x7fff001fee76 = t401;
    *(uint8_t*)0x7fff001fee75 = t402;
    *(uint8_t*)0x7fff001fee74 = t403;
    *(uint8_t*)0x7fff001fee73 = t404;
    *(uint8_t*)0x7fff001fee72 = t405;
    *(uint8_t*)0x7fff001fee71 = t406;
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
    *(uint8_t*)0x7fff001fee97 = t407;
    *(uint8_t*)0x7fff001fee96 = t408;
    *(uint8_t*)0x7fff001fee95 = t409;
    *(uint8_t*)0x7fff001fee94 = t410;
    *(uint8_t*)0x7fff001fee93 = t411;
    *(uint8_t*)0x7fff001fee92 = t412;
    *(uint8_t*)0x7fff001fee91 = t413;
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
    *(uint8_t*)0x7fff001feecf = t414;
    *(uint8_t*)0x7fff001feece = t415;
    *(uint8_t*)0x7fff001feecd = t416;
    *(uint8_t*)0x7fff001feecc = t417;
    *(uint8_t*)0x7fff001feecb = t418;
    *(uint8_t*)0x7fff001feeca = t419;
    *(uint8_t*)0x7fff001feec9 = t420;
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
    *(uint8_t*)0x7fff001fee27 = t421;
    *(uint8_t*)0x7fff001fee26 = t422;
    *(uint8_t*)0x7fff001fee25 = t423;
    *(uint8_t*)0x7fff001fee24 = t424;
    *(uint8_t*)0x7fff001fee23 = t425;
    *(uint8_t*)0x7fff001fee22 = t426;
    *(uint8_t*)0x7fff001fee21 = t427;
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
    *(uint8_t*)0x7fff001fef2f = t428;
    *(uint8_t*)0x7fff001fef2e = t429;
    *(uint8_t*)0x7fff001fef2d = t430;
    *(uint8_t*)0x7fff001fef2c = t431;
    *(uint8_t*)0x7fff001fef2b = t432;
    *(uint8_t*)0x7fff001fef2a = t433;
    *(uint8_t*)0x7fff001fef29 = t434;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t435;
    *(uint8_t*)0x7fff001fef3e = t436;
    *(uint8_t*)0x7fff001fef3d = t437;
    *(uint8_t*)0x7fff001fef3c = t438;
    *(uint8_t*)0x7fff001fef3b = t439;
    *(uint8_t*)0x7fff001fef3a = t440;
    *(uint8_t*)0x7fff001fef39 = t441;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t442;
    *(uint8_t*)0x7fff001fef46 = t443;
    *(uint8_t*)0x7fff001fef45 = t444;
    *(uint8_t*)0x7fff001fef44 = t445;
    *(uint8_t*)0x7fff001fef43 = t446;
    *(uint8_t*)0x7fff001fef42 = t447;
    *(uint8_t*)0x7fff001fef41 = t448;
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
    *(uint8_t*)0x7fff001fef67 = t449;
    *(uint8_t*)0x7fff001fef66 = t450;
    *(uint8_t*)0x7fff001fef65 = t451;
    *(uint8_t*)0x7fff001fef64 = t452;
    *(uint8_t*)0x7fff001fef63 = t453;
    *(uint8_t*)0x7fff001fef62 = t454;
    *(uint8_t*)0x7fff001fef61 = t455;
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
    *(uint8_t*)0x7fff001fef97 = t456;
    *(uint8_t*)0x7fff001fef96 = t457;
    *(uint8_t*)0x7fff001fef95 = t458;
    *(uint8_t*)0x7fff001fef94 = t459;
    *(uint8_t*)0x7fff001fef93 = t460;
    *(uint8_t*)0x7fff001fef92 = t461;
    *(uint8_t*)0x7fff001fef91 = t462;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t463;
    *(uint8_t*)0x7fff001fef9e = t464;
    *(uint8_t*)0x7fff001fef9d = t465;
    *(uint8_t*)0x7fff001fef9c = t466;
    *(uint8_t*)0x7fff001fef9b = t467;
    *(uint8_t*)0x7fff001fef9a = t468;
    *(uint8_t*)0x7fff001fef99 = t469;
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
    *(uint8_t*)0x7fff001fefb7 = t470;
    *(uint8_t*)0x7fff001fefb6 = t471;
    *(uint8_t*)0x7fff001fefb5 = t472;
    *(uint8_t*)0x7fff001fefb4 = t473;
    *(uint8_t*)0x7fff001fefb3 = t474;
    *(uint8_t*)0x7fff001fefb2 = t475;
    *(uint8_t*)0x7fff001fefb1 = t476;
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

    // 0x1403e5e7a: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1414239fd: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141423a0e: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140a1084b: push rbp
    *(uint8_t*)0x7fff001fee37 = t449;
    *(uint8_t*)0x7fff001fee36 = t450;
    *(uint8_t*)0x7fff001fee35 = t451;
    *(uint8_t*)0x7fff001fee34 = t452;
    *(uint8_t*)0x7fff001fee33 = t453;
    *(uint8_t*)0x7fff001fee32 = t454;
    *(uint8_t*)0x7fff001fee31 = t455;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140a1085a: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0xfc;
    *(uint8_t*)0x7fff001fed86 = 0x4f;
    *(uint8_t*)0x7fff001fed85 = 0x39;
    *(uint8_t*)0x7fff001fed84 = 0xaa;
    *(uint8_t*)0x7fff001fed83 = 0x2f;
    *(uint8_t*)0x7fff001fed82 = 0x93;
    *(uint8_t*)0x7fff001fed81 = 0xbc;
    *(uint64_t*)0x7fff001fed80 = v2792;

    // 0x140a108ab: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x2375f84cd009cef4;

    // 0x140a108b5: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fee20 = v2867;

    // 0x140a108c5: cmp rdx, rdi
    *(bytes<0>*)<sym> = 0x703663bcc76096e2;

    // 0x140a108cb: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v2899;

    // 0x140a108d4: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = t477;
    *(uint8_t*)0x7fff001fedee = t478;
    *(uint8_t*)0x7fff001feded = t479;
    *(uint8_t*)0x7fff001fedec = t480;
    *(uint8_t*)0x7fff001fedeb = t481;
    *(uint8_t*)0x7fff001fedea = t482;
    *(uint8_t*)0x7fff001fede9 = t483;
    *(uint64_t*)0x7fff001fede8 = v2912;

    // 0x140a108e2: cmp rdx, rdi
    *(bytes<0>*)<sym> = 0x703663bcc76096e1;

    // 0x140a108eb: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x140a10902: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = t484;
    *(uint8_t*)0x7fff001fede6 = t485;
    *(uint8_t*)0x7fff001fede5 = t486;
    *(uint8_t*)0x7fff001fede4 = t487;
    *(uint8_t*)0x7fff001fede3 = t488;
    *(uint8_t*)0x7fff001fede2 = t489;
    *(uint8_t*)0x7fff001fede1 = t490;
    *(uint64_t*)0x7fff001fede0 = v2972;

    // 0x140a1090b: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x60;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x4;
    *(uint64_t*)0x7fff001fed88 = v2985;

    // 0x140a10917: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t491;
    *(uint8_t*)0x7fff001fedf6 = t492;
    *(uint8_t*)0x7fff001fedf5 = t493;
    *(uint8_t*)0x7fff001fedf4 = t494;
    *(uint8_t*)0x7fff001fedf3 = t495;
    *(uint8_t*)0x7fff001fedf2 = t496;
    *(uint8_t*)0x7fff001fedf1 = t497;
    *(uint64_t*)0x7fff001fedf0 = v2998;

    // 0x140a10923: mov qword ptr [rbp - 0x70], r8
    *(uint8_t*)0x7fff001fedc7 = t498;
    *(uint8_t*)0x7fff001fedc6 = t499;
    *(uint8_t*)0x7fff001fedc5 = t500;
    *(uint8_t*)0x7fff001fedc4 = t501;
    *(uint8_t*)0x7fff001fedc3 = t502;
    *(uint8_t*)0x7fff001fedc2 = t503;
    *(uint8_t*)0x7fff001fedc1 = t504;
    *(uint64_t*)0x7fff001fedc0 = v3011;

    // 0x140a1092f: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x1;
    *(uint8_t*)0x7fff001fed93 = 0x40;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x3d;
    *(uint64_t*)0x7fff001fed90 = v3024;

    // 0x140a10946: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v3039;

    // 0x140a10955: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t505;
    *(uint8_t*)0x7fff001fee0e = t506;
    *(uint8_t*)0x7fff001fee0d = t507;
    *(uint8_t*)0x7fff001fee0c = t508;
    *(uint8_t*)0x7fff001fee0b = t509;
    *(uint8_t*)0x7fff001fee0a = t510;
    *(uint8_t*)0x7fff001fee09 = t511;
    *(uint64_t*)0x7fff001fee08 = v3052;

    // 0x140a10969: mov qword ptr [rbp - 0x30], rbx
    *(uint8_t*)0x7fff001fee07 = t512;
    *(uint8_t*)0x7fff001fee06 = t513;
    *(uint8_t*)0x7fff001fee05 = t514;
    *(uint8_t*)0x7fff001fee04 = t515;
    *(uint8_t*)0x7fff001fee03 = t516;
    *(uint8_t*)0x7fff001fee02 = t517;
    *(uint8_t*)0x7fff001fee01 = t518;
    *(uint64_t*)0x7fff001fee00 = v3067;

    // 0x140a1097d: mov qword ptr [rbp - 0x68], r13
    *(uint8_t*)0x7fff001fedcf = t519;
    *(uint8_t*)0x7fff001fedce = t520;
    *(uint8_t*)0x7fff001fedcd = t521;
    *(uint8_t*)0x7fff001fedcc = t522;
    *(uint8_t*)0x7fff001fedcb = t523;
    *(uint8_t*)0x7fff001fedca = t524;
    *(uint8_t*)0x7fff001fedc9 = t525;
    *(uint64_t*)0x7fff001fedc8 = v3082;

    // 0x140a10981: mov qword ptr [rbp - 0xe8], r12
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x7f;
    *(uint8_t*)0x7fff001fed4c = 0xff;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x1f;
    *(uint8_t*)0x7fff001fed49 = 0xee;
    *(uint64_t*)0x7fff001fed48 = v2673;

    // 0x140a10992: mov qword ptr [r12 + r15], rax
    *(uint8_t*)0x7fff001fed47 = t505;
    *(uint8_t*)0x7fff001fed46 = t506;
    *(uint8_t*)0x7fff001fed45 = t507;
    *(uint8_t*)0x7fff001fed44 = t508;
    *(uint8_t*)0x7fff001fed43 = t509;
    *(uint8_t*)0x7fff001fed42 = t510;
    *(uint8_t*)0x7fff001fed41 = t511;
    *(uint64_t*)0x7fff001fed40 = v3052;

    // 0x140a109ca: mov qword ptr [r12 + r15], rcx
    *(uint8_t*)0x7fff001fed47 = t491;
    *(uint8_t*)0x7fff001fed46 = t492;
    *(uint8_t*)0x7fff001fed45 = t493;
    *(uint8_t*)0x7fff001fed44 = t494;
    *(uint8_t*)0x7fff001fed43 = t495;
    *(uint8_t*)0x7fff001fed42 = t496;
    *(uint8_t*)0x7fff001fed41 = t497;
    *(uint64_t*)0x7fff001fed40 = v2998;

    // 0x140a10a02: mov qword ptr [r12 + r15], rdx
    *(uint64_t*)0x7fff001fed40 = v2985;

    // 0x140a10a3a: mov qword ptr [r12 + r15], r8
    *(uint8_t*)0x7fff001fed47 = t498;
    *(uint8_t*)0x7fff001fed46 = t499;
    *(uint8_t*)0x7fff001fed45 = t500;
    *(uint8_t*)0x7fff001fed44 = t501;
    *(uint8_t*)0x7fff001fed43 = t502;
    *(uint8_t*)0x7fff001fed42 = t503;
    *(uint8_t*)0x7fff001fed41 = t504;
    *(uint64_t*)0x7fff001fed40 = v3011;

    // 0x140a10a72: mov qword ptr [r12 + r15], rbx
    *(uint8_t*)0x7fff001fed47 = t526;
    *(uint8_t*)0x7fff001fed46 = t527;
    *(uint8_t*)0x7fff001fed45 = t528;
    *(uint8_t*)0x7fff001fed44 = t529;
    *(uint8_t*)0x7fff001fed43 = t530;
    *(uint8_t*)0x7fff001fed42 = t531;
    *(uint8_t*)0x7fff001fed41 = t532;
    *(uint64_t*)0x7fff001fed40 = v3080;

    // 0x140a10aaa: mov qword ptr [r15 + rbx], r11
    *(uint8_t*)0x7fff001fed47 = t533;
    *(uint8_t*)0x7fff001fed46 = t534;
    *(uint8_t*)0x7fff001fed45 = t535;
    *(uint8_t*)0x7fff001fed44 = t536;
    *(uint8_t*)0x7fff001fed43 = t537;
    *(uint8_t*)0x7fff001fed42 = t538;
    *(uint8_t*)0x7fff001fed41 = t539;
    *(uint64_t*)0x7fff001fed40 = v3065;

    // 0x140a10ae6: mov qword ptr [rbx + r11], rax
    *(uint8_t*)0x7fff001fed47 = t540;
    *(uint8_t*)0x7fff001fed46 = t541;
    *(uint8_t*)0x7fff001fed45 = t542;
    *(uint8_t*)0x7fff001fed44 = t543;
    *(uint8_t*)0x7fff001fed43 = t544;
    *(uint8_t*)0x7fff001fed42 = t545;
    *(uint8_t*)0x7fff001fed41 = t546;
    *(uint64_t*)0x7fff001fed40 = v3480;

    // 0x140a10b3a: cmp r9, rbx
    *(bytes<0>*)<sym> = 0xab2c2570a5cc968;

    // 0x140a10b4a: mov qword ptr [rbx + r11], rdi
    *(uint8_t*)0x7fff001fed47 = 0x4a;
    *(uint8_t*)0x7fff001fed46 = 0x10;
    *(uint8_t*)0x7fff001fed45 = 0x97;
    *(uint8_t*)0x7fff001fed44 = 0x1f;
    *(uint8_t*)0x7fff001fed43 = 0x67;
    *(uint8_t*)0x7fff001fed42 = 0xe7;
    *(uint8_t*)0x7fff001fed41 = 0x6b;
    *(uint64_t*)0x7fff001fed40 = v3535;

    // 0x140a10b81: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x7f;
    *(uint8_t*)0x7fff001feda4 = 0xff;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x1f;
    *(uint8_t*)0x7fff001feda1 = 0xf0;
    *(uint64_t*)0x7fff001feda0 = v3543;

    // 0x140a10c01: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v3609;

    // 0x140a10c0c: mov qword ptr [rbp - 0xc0], r15
    *(uint8_t*)0x7fff001fed77 = 0x97;
    *(uint8_t*)0x7fff001fed76 = 0x9a;
    *(uint8_t*)0x7fff001fed75 = 0x71;
    *(uint8_t*)0x7fff001fed74 = 0xc4;
    *(uint8_t*)0x7fff001fed73 = 0xe5;
    *(uint8_t*)0x7fff001fed72 = 0x3e;
    *(uint8_t*)0x7fff001fed71 = 0x58;
    *(uint64_t*)0x7fff001fed70 = v3795;

    // 0x140a10c48: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v3662;

    // 0x140a10c8d: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v3947;

    // 0x140a10d68: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t547;
    *(uint8_t*)0x7fff001fed56 = t548;
    *(uint8_t*)0x7fff001fed55 = t549;
    *(uint8_t*)0x7fff001fed54 = t550;
    *(uint8_t*)0x7fff001fed53 = t551;
    *(uint8_t*)0x7fff001fed52 = t552;
    *(uint8_t*)0x7fff001fed51 = t553;
    *(uint64_t*)0x7fff001fed50 = v4204;

    // 0x140a10dbd: cmp r13, rcx
    *(bytes<0>*)<sym> = t554;

    // 0x140a10dc8: and eax, ebx
    *(bytes<0>*)<sym> = t555;

    // 0x140a10dcd: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t556;
    *(uint8_t*)0x7fff001fed5e = t557;
    *(uint8_t*)0x7fff001fed5d = t558;
    *(uint8_t*)0x7fff001fed5c = t559;
    *(uint8_t*)0x7fff001fed5b = t560;
    *(uint8_t*)0x7fff001fed5a = t561;
    *(uint8_t*)0x7fff001fed59 = t562;
    *(uint64_t*)0x7fff001fed58 = v4321;

    // 0x140a10e83: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v4534;

    // 0x140a10edc: cmp r13, rcx
    *(bytes<0>*)<sym> = t563;

    // 0x140a10f04: movzx ecx, sil
    *(bytes<0>*)<sym> = t564;
    *(bytes<0>*)<sym> = t565;

    // 0x140a10f08: and edx, ecx
    *(bytes<0>*)<sym> = t566;

    // 0x140a10f0a: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = t567;
    *(uint8_t*)0x7fff001fedfe = t568;
    *(uint8_t*)0x7fff001fedfd = t569;
    *(uint8_t*)0x7fff001fedfc = t570;
    *(uint8_t*)0x7fff001fedfb = t571;
    *(uint8_t*)0x7fff001fedfa = t572;
    *(uint8_t*)0x7fff001fedf9 = t573;
    *(uint64_t*)0x7fff001fedf8 = v4702;

    // 0x140a11039: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v5062;

    // 0x140a1104e: and r13d, edx
    *(bytes<0>*)<sym> = t574;

    // 0x140a11176: mov qword ptr [rbp - 0x80], r13
    *(uint8_t*)0x7fff001fedb7 = t575;
    *(uint8_t*)0x7fff001fedb6 = t576;
    *(uint8_t*)0x7fff001fedb5 = t577;
    *(uint8_t*)0x7fff001fedb4 = t578;
    *(uint8_t*)0x7fff001fedb3 = t579;
    *(uint8_t*)0x7fff001fedb2 = t580;
    *(uint8_t*)0x7fff001fedb1 = t581;
    *(uint64_t*)0x7fff001fedb0 = v5091;

    // 0x140a1119e: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5487;

    // 0x140a111d3: and r12d, edx
    *(bytes<0>*)<sym> = t582;

    // 0x140a111e0: mov qword ptr [rbp - 0xd0], r14
    *(uint8_t*)0x7fff001fed67 = t583;
    *(uint8_t*)0x7fff001fed66 = t584;
    *(uint8_t*)0x7fff001fed65 = t585;
    *(uint8_t*)0x7fff001fed64 = t586;
    *(uint8_t*)0x7fff001fed63 = t587;
    *(uint8_t*)0x7fff001fed62 = t588;
    *(uint8_t*)0x7fff001fed61 = t589;
    *(uint64_t*)0x7fff001fed60 = v5579;

    // 0x140a1121e: mov qword ptr [rbp - 0x88], r12
    *(uint8_t*)0x7fff001fedaf = t590;
    *(uint8_t*)0x7fff001fedae = t591;
    *(uint8_t*)0x7fff001fedad = t592;
    *(uint8_t*)0x7fff001fedac = t593;
    *(uint8_t*)0x7fff001fedab = t594;
    *(uint8_t*)0x7fff001fedaa = t595;
    *(uint8_t*)0x7fff001feda9 = t596;
    *(uint64_t*)0x7fff001feda8 = v5561;

    // 0x140a11228: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t597;
    *(uint8_t*)0x7fff001fed6e = t598;
    *(uint8_t*)0x7fff001fed6d = t599;
    *(uint8_t*)0x7fff001fed6c = t600;
    *(uint8_t*)0x7fff001fed6b = t601;
    *(uint8_t*)0x7fff001fed6a = t602;
    *(uint8_t*)0x7fff001fed69 = t603;
    *(uint64_t*)0x7fff001fed68 = v5682;

    // 0x140a112c7: cmp r8, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a112d0: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a11323: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = t604;
    *(uint8_t*)0x7fff001fee16 = t605;
    *(uint8_t*)0x7fff001fee15 = t606;
    *(uint8_t*)0x7fff001fee14 = t607;
    *(uint8_t*)0x7fff001fee13 = t608;
    *(uint8_t*)0x7fff001fee12 = t609;
    *(uint8_t*)0x7fff001fee11 = t610;
    *(uint64_t*)0x7fff001fee10 = v5963;

    // 0x140a11334: mov qword ptr [rbp - 0x78], r13
    *(uint8_t*)0x7fff001fedbf = t611;
    *(uint8_t*)0x7fff001fedbe = t612;
    *(uint8_t*)0x7fff001fedbd = t613;
    *(uint8_t*)0x7fff001fedbc = t614;
    *(uint8_t*)0x7fff001fedbb = t615;
    *(uint8_t*)0x7fff001fedba = t616;
    *(uint8_t*)0x7fff001fedb9 = t617;
    *(uint64_t*)0x7fff001fedb8 = v6017;

    // 0x140a11364: mov qword ptr [rbp - 0xb8], r9
    *(uint8_t*)0x7fff001fed7f = t618;
    *(uint8_t*)0x7fff001fed7e = t619;
    *(uint8_t*)0x7fff001fed7d = t620;
    *(uint8_t*)0x7fff001fed7c = t621;
    *(uint8_t*)0x7fff001fed7b = t622;
    *(uint8_t*)0x7fff001fed7a = t623;
    *(uint8_t*)0x7fff001fed79 = t624;
    *(uint64_t*)0x7fff001fed78 = v6113;

    // 0x140a11394: mov qword ptr [rbp - 0x28], r15
    *(uint8_t*)0x7fff001fee0f = t625;
    *(uint8_t*)0x7fff001fee0e = t626;
    *(uint8_t*)0x7fff001fee0d = t627;
    *(uint8_t*)0x7fff001fee0c = t628;
    *(uint8_t*)0x7fff001fee0b = t629;
    *(uint8_t*)0x7fff001fee0a = t630;
    *(uint8_t*)0x7fff001fee09 = t631;
    *(uint64_t*)0x7fff001fee08 = v6163;

    // 0x140a1139c: mov eax, r15d
    *(bytes<0>*)<sym> = t632;

    // 0x140a1139f: and eax, 0xe69043d
    *(bytes<0>*)<sym> = t633;

    // 0x140a113a4: add eax, eax
    *(bytes<0>*)<sym> = t634;

    // 0x140a113ac: lea r12d, [r15 + r8]
    *(bytes<0>*)<sym> = t635;

    // 0x140a113b5: and r12d, edx
    *(bytes<0>*)<sym> = t636;

    // 0x140a113b8: neg eax
    *(bytes<0>*)<sym> = t637;

    // 0x140a113ba: add eax, r15d
    *(bytes<0>*)<sym> = t638;

    // 0x140a113bd: add eax, 0x4e69043d
    *(bytes<0>*)<sym> = t639;

    // 0x140a113c2: and eax, edx
    *(bytes<0>*)<sym> = t640;

    // 0x140a113d2: and r9d, 0x4eaab945
    *(bytes<0>*)<sym> = t641;

    // 0x140a113db: cmp r12d, r8d
    *(bytes<0>*)<sym> = t642;

    // 0x140a113e4: cmp eax, r12d
    *(bytes<0>*)<sym> = t643;

    // 0x140a113eb: add r11d, ebx
    *(bytes<0>*)<sym> = t644;

    // 0x140a113f4: lea r13d, [r11 + r12]
    *(bytes<0>*)<sym> = t645;

    // 0x140a113fb: sub r13d, r9d
    *(bytes<0>*)<sym> = t646;

    // 0x140a113fe: sub r13d, r8d
    *(bytes<0>*)<sym> = t647;

    // 0x140a11411: and ecx, r13d
    *(bytes<0>*)<sym> = t648;

    // 0x140a11414: and edx, r13d
    *(bytes<0>*)<sym> = t649;

    // 0x140a1141e: test r11d, 0x7fffffff
    *(bytes<0>*)<sym> = t650;

    // 0x140a1142c: cmp ecx, r12d
    *(bytes<0>*)<sym> = t651;

    // 0x140a11436: cmp edx, ecx
    *(bytes<0>*)<sym> = t652;

    // 0x140a1143b: add r9d, r8d
    *(bytes<0>*)<sym> = t653;

    // 0x140a1143e: neg r9d
    *(bytes<0>*)<sym> = t654;

    // 0x140a11441: test r9d, 0x7fffffff
    *(bytes<0>*)<sym> = t655;

    // 0x140a11474: mov qword ptr [rcx + r8], rdx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x0;
    *(uint8_t*)0x7fff001ff00b = 0x0;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0x0;
    *(uint64_t*)0x7fff001ff008 = v6493;

    // 0x140a11478: movzx ecx, r11b
    *(bytes<0>*)<sym> = t656;
    *(bytes<0>*)<sym> = t657;

    // 0x140a114cd: mov qword ptr [rbp - 0x28], r15
    *(uint8_t*)0x7fff001fee0f = t658;
    *(uint8_t*)0x7fff001fee0e = t659;
    *(uint8_t*)0x7fff001fee0d = t660;
    *(uint8_t*)0x7fff001fee0c = t661;
    *(uint8_t*)0x7fff001fee0b = t662;
    *(uint8_t*)0x7fff001fee0a = t663;
    *(uint8_t*)0x7fff001fee09 = t664;
    *(uint64_t*)0x7fff001fee08 = v6615;

    // 0x140a114fb: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t665;
    *(uint8_t*)0x7fff001fedde = t666;
    *(uint8_t*)0x7fff001feddd = t667;
    *(uint8_t*)0x7fff001feddc = t668;
    *(uint8_t*)0x7fff001feddb = t669;
    *(uint8_t*)0x7fff001fedda = t670;
    *(uint8_t*)0x7fff001fedd9 = t671;
    *(uint64_t*)0x7fff001fedd8 = v6682;

    // 0x140a11543: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t672;
    *(uint8_t*)0x7fff001fedf6 = t673;
    *(uint8_t*)0x7fff001fedf5 = t674;
    *(uint8_t*)0x7fff001fedf4 = t675;
    *(uint8_t*)0x7fff001fedf3 = t676;
    *(uint8_t*)0x7fff001fedf2 = t677;
    *(uint8_t*)0x7fff001fedf1 = t678;
    *(uint64_t*)0x7fff001fedf0 = v6804;

    // 0x140a11597: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = t679;
    *(uint8_t*)0x7fff001fee1e = t680;
    *(uint8_t*)0x7fff001fee1d = t681;
    *(uint8_t*)0x7fff001fee1c = t682;
    *(uint8_t*)0x7fff001fee1b = t683;
    *(uint8_t*)0x7fff001fee1a = t684;
    *(uint8_t*)0x7fff001fee19 = t685;
    *(uint64_t*)0x7fff001fee18 = v6889;

    // 0x140a115ac: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t686;
    *(uint8_t*)0x7fff001fedee = t687;
    *(uint8_t*)0x7fff001feded = t688;
    *(uint8_t*)0x7fff001fedec = t689;
    *(uint8_t*)0x7fff001fedeb = t690;
    *(uint8_t*)0x7fff001fedea = t691;
    *(uint8_t*)0x7fff001fede9 = t692;
    *(uint64_t*)0x7fff001fede8 = v6924;

    // 0x140a115b9: lea ecx, [r9 + rsi]
    *(bytes<0>*)<sym> = t693;

    // 0x140a115c2: and ecx, edx
    *(bytes<0>*)<sym> = t694;

    // 0x140a115cd: cmp ecx, esi
    *(bytes<0>*)<sym> = t695;

    // 0x140a115d2: add edi, ebx
    *(bytes<0>*)<sym> = t696;

    // 0x140a115d4: add edx, edi
    *(bytes<0>*)<sym> = t697;

    // 0x140a115e4: test edi, 0x1fffffff
    *(bytes<0>*)<sym> = t698;

    // 0x140a115f1: not edx
    *(bytes<0>*)<sym> = t699;

    // 0x140a115f3: test edx, 0x1fffffff
    *(bytes<0>*)<sym> = t700;

    // 0x140a11610: movzx ecx, dl
    *(bytes<0>*)<sym> = t701;
    *(bytes<0>*)<sym> = t702;

    // 0x140a11686: and r9d, 0x9e51b
    *(bytes<0>*)<sym> = t703;

    // 0x140a1168d: cmp rdi, rdx
    *(bytes<0>*)<sym> = t704;

    // 0x140a11690: adc ecx, 0
    *(bytes<0>*)<sym> = t705;

    // 0x140a11696: cmp rdi, rsi
    *(bytes<0>*)<sym> = t706;

    // 0x140a11699: sbb ecx, r9d
    *(bytes<0>*)<sym> = t707;

    // 0x140a1169c: add ecx, 0x4f28d
    *(bytes<0>*)<sym> = t708;

    // 0x140a116c4: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = t709;
    *(uint8_t*)0x7fff001fedce = t710;
    *(uint8_t*)0x7fff001fedcd = t711;
    *(uint8_t*)0x7fff001fedcc = t712;
    *(uint8_t*)0x7fff001fedcb = t713;
    *(uint8_t*)0x7fff001fedca = t714;
    *(uint8_t*)0x7fff001fedc9 = t715;
    *(uint64_t*)0x7fff001fedc8 = v7297;

    // 0x140a116d0: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = t716;
    *(uint8_t*)0x7fff001fee16 = t717;
    *(uint8_t*)0x7fff001fee15 = t718;
    *(uint8_t*)0x7fff001fee14 = t719;
    *(uint8_t*)0x7fff001fee13 = t720;
    *(uint8_t*)0x7fff001fee12 = t721;
    *(uint8_t*)0x7fff001fee11 = t722;
    *(uint64_t*)0x7fff001fee10 = v7318;

    // 0x140a116ec: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v7354;

    // 0x140a1174b: cmp ebx, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a11784: cmp qword ptr [rbp - 0x50], r8
    *(bytes<0>*)<sym> = v7354;

    // 0x140a1178b: cmp rsi, r8
    *(bytes<0>*)<sym> = v7407;

    // 0x140a1179e: cmp r14d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a117d7: test edx, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a117e3: cmp edi, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a117f1: test esi, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a117fd: cmp r12d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a1180e: mov qword ptr [r12], r13
    *(uint8_t*)0x7fff001fee47 = t723;
    *(uint8_t*)0x7fff001fee46 = t724;
    *(uint8_t*)0x7fff001fee45 = t725;
    *(uint8_t*)0x7fff001fee44 = t726;
    *(uint8_t*)0x7fff001fee43 = t727;
    *(uint8_t*)0x7fff001fee42 = t728;
    *(uint8_t*)0x7fff001fee41 = t729;
    *(uint64_t*)0x7fff001fee40 = v7799;

    // 0x140a11819: mov qword ptr [r12 + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t730;
    *(uint8_t*)0x7fff001fee4e = t731;
    *(uint8_t*)0x7fff001fee4d = t732;
    *(uint8_t*)0x7fff001fee4c = t733;
    *(uint8_t*)0x7fff001fee4b = t734;
    *(uint8_t*)0x7fff001fee4a = t735;
    *(uint8_t*)0x7fff001fee49 = t736;
    *(uint64_t*)0x7fff001fee48 = v7812;

    // 0x140a11822: mov qword ptr [r12 + 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = t737;
    *(uint8_t*)0x7fff001fee76 = t738;
    *(uint8_t*)0x7fff001fee75 = t739;
    *(uint8_t*)0x7fff001fee74 = t740;
    *(uint8_t*)0x7fff001fee73 = t741;
    *(uint8_t*)0x7fff001fee72 = t742;
    *(uint8_t*)0x7fff001fee71 = t743;
    *(uint64_t*)0x7fff001fee70 = v7825;

    // 0x140a1182b: mov qword ptr [r12 + 0x48], rsi
    *(uint8_t*)0x7fff001fee8f = t744;
    *(uint8_t*)0x7fff001fee8e = t745;
    *(uint8_t*)0x7fff001fee8d = t746;
    *(uint8_t*)0x7fff001fee8c = t747;
    *(uint8_t*)0x7fff001fee8b = t748;
    *(uint8_t*)0x7fff001fee8a = t749;
    *(uint8_t*)0x7fff001fee89 = t750;
    *(uint64_t*)0x7fff001fee88 = v7838;

    // 0x140a11834: mov qword ptr [r12 + 0x50], rsi
    *(uint8_t*)0x7fff001fee97 = t751;
    *(uint8_t*)0x7fff001fee96 = t752;
    *(uint8_t*)0x7fff001fee95 = t753;
    *(uint8_t*)0x7fff001fee94 = t754;
    *(uint8_t*)0x7fff001fee93 = t755;
    *(uint8_t*)0x7fff001fee92 = t756;
    *(uint8_t*)0x7fff001fee91 = t757;
    *(uint64_t*)0x7fff001fee90 = v7851;

    // 0x140a1183d: mov qword ptr [r12 + 0x88], rsi
    *(uint8_t*)0x7fff001feecf = t758;
    *(uint8_t*)0x7fff001feece = t759;
    *(uint8_t*)0x7fff001feecd = t760;
    *(uint8_t*)0x7fff001feecc = t761;
    *(uint8_t*)0x7fff001feecb = t762;
    *(uint8_t*)0x7fff001feeca = t763;
    *(uint8_t*)0x7fff001feec9 = t764;
    *(uint64_t*)0x7fff001feec8 = v7864;

    // 0x140a11849: mov qword ptr [r12 + 0xa8], rsi
    *(uint8_t*)0x7fff001feeef = t765;
    *(uint8_t*)0x7fff001feeee = t766;
    *(uint8_t*)0x7fff001feeed = t767;
    *(uint8_t*)0x7fff001feeec = t768;
    *(uint8_t*)0x7fff001feeeb = t769;
    *(uint8_t*)0x7fff001feeea = t770;
    *(uint8_t*)0x7fff001feee9 = t771;
    *(uint64_t*)0x7fff001feee8 = v7877;

    // 0x140a11851: mov qword ptr [r12 + 0xf0], r15
    *(uint8_t*)0x7fff001fef37 = t772;
    *(uint8_t*)0x7fff001fef36 = t773;
    *(uint8_t*)0x7fff001fef35 = t774;
    *(uint8_t*)0x7fff001fef34 = t775;
    *(uint8_t*)0x7fff001fef33 = t776;
    *(uint8_t*)0x7fff001fef32 = t777;
    *(uint8_t*)0x7fff001fef31 = t778;
    *(uint64_t*)0x7fff001fef30 = v7130;

    // 0x140a118bc: mov qword ptr [r12 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t779;
    *(uint8_t*)0x7fff001fefb6 = t780;
    *(uint8_t*)0x7fff001fefb5 = t781;
    *(uint8_t*)0x7fff001fefb4 = t782;
    *(uint8_t*)0x7fff001fefb3 = t783;
    *(uint8_t*)0x7fff001fefb2 = t784;
    *(uint8_t*)0x7fff001fefb1 = t785;
    *(uint64_t*)0x7fff001fefb0 = v8044;

    // 0x140a1190e: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t786;
    *(uint8_t*)0x7fff001fefde = t787;
    *(uint8_t*)0x7fff001fefdd = t788;
    *(uint8_t*)0x7fff001fefdc = t789;
    *(uint8_t*)0x7fff001fefdb = t790;
    *(uint8_t*)0x7fff001fefda = t791;
    *(uint8_t*)0x7fff001fefd9 = t792;
    *(uint64_t*)0x7fff001fefd8 = v8123;

    // 0x140a1193b: mov qword ptr [r12 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = t793;
    *(uint8_t*)0x7fff001fefe6 = t794;
    *(uint8_t*)0x7fff001fefe5 = t795;
    *(uint8_t*)0x7fff001fefe4 = t796;
    *(uint8_t*)0x7fff001fefe3 = t797;
    *(uint8_t*)0x7fff001fefe2 = t798;
    *(uint8_t*)0x7fff001fefe1 = t799;
    *(uint64_t*)0x7fff001fefe0 = v8166;

    // 0x1403fa8c7: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0xa8;
    *(uint64_t*)0x7fff001fee38 = 0x1403fa8cc;

    // 0x1403fa8d4: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3f;
    *(uint8_t*)0x7fff001feff9 = 0xa8;
    *(uint64_t*)0x7fff001feff8 = 0x1403fa8d8;

    // 0x0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t800;
    *(uint8_t*)0x0 = t800;

    // 0x2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t801;
    *(uint8_t*)0x0 = t801;

    // 0x4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t802;
    *(uint8_t*)0x0 = t802;

    // 0x6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t803;
    *(uint8_t*)0x0 = t803;

    // 0x8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t804;
    *(uint8_t*)0x0 = t804;

    // 0xa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t805;
    *(uint8_t*)0x0 = t805;

    // 0xc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t806;
    *(uint8_t*)0x0 = t806;

    // 0xe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t807;
    *(uint8_t*)0x0 = t807;

    // 0x10: add byte ptr [rax], al
    *(uint8_t*)0x0 = t808;
    *(uint8_t*)0x0 = t808;

    // 0x12: add byte ptr [rax], al
    *(uint8_t*)0x0 = t809;
    *(uint8_t*)0x0 = t809;

    // 0x14: add byte ptr [rax], al
    *(uint8_t*)0x0 = t810;
    *(uint8_t*)0x0 = t810;

    // 0x16: add byte ptr [rax], al
    *(uint8_t*)0x0 = t811;
    *(uint8_t*)0x0 = t811;

    // 0x18: add byte ptr [rax], al
    *(uint8_t*)0x0 = t812;
    *(uint8_t*)0x0 = t812;

    // 0x1a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t813;
    *(uint8_t*)0x0 = t813;

    // 0x1c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t814;
    *(uint8_t*)0x0 = t814;

    // 0x1e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t815;
    *(uint8_t*)0x0 = t815;

    // 0x20: add byte ptr [rax], al
    *(uint8_t*)0x0 = t816;
    *(uint8_t*)0x0 = t816;

    // 0x22: add byte ptr [rax], al
    *(uint8_t*)0x0 = t817;
    *(uint8_t*)0x0 = t817;

    // 0x24: add byte ptr [rax], al
    *(uint8_t*)0x0 = t818;
    *(uint8_t*)0x0 = t818;

    // 0x26: add byte ptr [rax], al
    *(uint8_t*)0x0 = t819;
    *(uint8_t*)0x0 = t819;

    // 0x28: add byte ptr [rax], al
    *(uint8_t*)0x0 = t820;
    *(uint8_t*)0x0 = t820;

    // 0x2a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t821;
    *(uint8_t*)0x0 = t821;

    // 0x2c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t822;
    *(uint8_t*)0x0 = t822;

    // 0x2e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t823;
    *(uint8_t*)0x0 = t823;

    // 0x30: add byte ptr [rax], al
    *(uint8_t*)0x0 = t824;
    *(uint8_t*)0x0 = t824;

    // 0x32: add byte ptr [rax], al
    *(uint8_t*)0x0 = t825;
    *(uint8_t*)0x0 = t825;

    // 0x34: add byte ptr [rax], al
    *(uint8_t*)0x0 = t826;
    *(uint8_t*)0x0 = t826;

    // 0x36: add byte ptr [rax], al
    *(uint8_t*)0x0 = t827;
    *(uint8_t*)0x0 = t827;

    // 0x38: add byte ptr [rax], al
    *(uint8_t*)0x0 = t828;
    *(uint8_t*)0x0 = t828;

    // 0x3a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t829;
    *(uint8_t*)0x0 = t829;

    // 0x3c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t830;
    *(uint8_t*)0x0 = t830;

    // 0x3e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t831;
    *(uint8_t*)0x0 = t831;

    // 0x40: add byte ptr [rax], al
    *(uint8_t*)0x0 = t832;
    *(uint8_t*)0x0 = t832;

    // 0x42: add byte ptr [rax], al
    *(uint8_t*)0x0 = t833;
    *(uint8_t*)0x0 = t833;

    // 0x44: add byte ptr [rax], al
    *(uint8_t*)0x0 = t834;
    *(uint8_t*)0x0 = t834;

    // 0x46: add byte ptr [rax], al
    *(uint8_t*)0x0 = t835;
    *(uint8_t*)0x0 = t835;

    // 0x48: add byte ptr [rax], al
    *(uint8_t*)0x0 = t836;
    *(uint8_t*)0x0 = t836;

    // 0x4a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t837;
    *(uint8_t*)0x0 = t837;

    // 0x4c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t838;
    *(uint8_t*)0x0 = t838;

    // 0x4e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t839;
    *(uint8_t*)0x0 = t839;

    // 0x50: add byte ptr [rax], al
    *(uint8_t*)0x0 = t840;
    *(uint8_t*)0x0 = t840;

    // 0x52: add byte ptr [rax], al
    *(uint8_t*)0x0 = t841;
    *(uint8_t*)0x0 = t841;

    // 0x54: add byte ptr [rax], al
    *(uint8_t*)0x0 = t842;
    *(uint8_t*)0x0 = t842;
```
