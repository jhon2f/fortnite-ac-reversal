# Devirtualized pseudocode — chain driver_1404145c5

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1404145c5` |
| seed | `0x915e82e500e1a7bc` |
| insns_emulated | `1315` |
| expected_insns | `1254` |
| halt_reason | `top_level_ret` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x14047ca06` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1147 |
| raw mem_writes | 1581 |
| stmts after lifting | 2728 |
| constant-only writes before fold | 1183 |
| constant-only writes after fold  | 1183 |
| byte-stores coalesced | 156 |
| stmts killed by DCE | 838 |
| CSE duplicate RHS avoided | 22 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.08 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001ff040
   rip = 0x0
```

## CSE common sub-expressions

```
    t1 = (v3088 ^ v3086)
    t2 = (v3090 * v3086)
    t3 = (v3101 >> 0x3c)
    t4 = (v3110 >> 0x20)
    t5 = (v3112 >> (zext<64>(extract<7:0>(v3103)) & 0x3f))
    t6 = (v3128 ^ v3126)
    t7 = (v3130 * v3126)
    t8 = (v3141 >> 0x3c)
    t9 = (v3150 >> 0x20)
   t10 = (v3152 >> (zext<64>(extract<7:0>(v3143)) & 0x3f))
   t11 = (v3119 ^ v3097)
   t12 = (v3166 * v3086)
   t13 = (v3159 ^ v3137)
   t14 = (v3177 * v3126)
   t15 = (v3190 ^ v3188)
   t16 = (v3192 * v3188)
   t17 = (v3203 >> 0x3c)
   t18 = (v3212 >> 0x20)
   t19 = (v3214 >> (zext<64>(extract<7:0>(v3205)) & 0x3f))
   t20 = (v3221 ^ v3199)
   t21 = (v3228 * v3188)
   t22 = (v3235 ^ v3173)
   t23 = (v3248 ^ v3246)
   t24 = (v3250 * v3246)
   t25 = (v3261 >> 0x3c)
   t26 = (v3270 >> 0x20)
   t27 = (v3272 >> (zext<64>(extract<7:0>(v3263)) & 0x3f))
   t28 = (v3286 ^ v3239)
   t29 = (v3279 ^ v3257)
   t30 = (v3295 * v3246)
   t31 = (v3302 ^ v3173)
   t32 = (v3313 ^ v3306)
   t33 = (v3184 ^ v3173)
   t34 = (v3340 + v3322)
   t35 = (v3315 | v3288)
   t36 = concat(0x0, ((v3362 == 1) ? 0x1 : 0x0))
   t37 = (v2792 ^ v3366)
   t38 = (v3368 * v3366)
   t39 = (v3379 >> 0x3c)
   t40 = (v3388 >> 0x20)
   t41 = (v3390 >> (zext<64>(extract<7:0>(v3381)) & 0x3f))
   t42 = (v3397 ^ v3375)
   t43 = (v3404 * v3366)
   t44 = (v3411 ^ v3173)
   t45 = concat(0x0, ((v3430 == 1) ? 0x1 : 0x0))
   t46 = zext<?>(v3436)
   t47 = (v3342 * v3444)
   t48 = (v3670 - v3646)
   t49 = (v3680 + v3646)
   t50 = (v3901 - v3908)
   t51 = (v3924 + v3916)
   t52 = (v3966 ^ v3964)
   t53 = (v3968 * v3964)
   t54 = (v3979 >> 0x3c)
   t55 = (v3988 >> 0x20)
   t56 = (v3990 >> (zext<64>(extract<7:0>(v3981)) & 0x3f))
   t57 = (v4006 ^ v4004)
   t58 = (v4008 * v4004)
   t59 = (v4019 >> 0x3c)
   t60 = (v4028 >> 0x20)
   t61 = (v4030 >> (zext<64>(extract<7:0>(v4021)) & 0x3f))
   t62 = (v3997 ^ v3975)
   t63 = (v4044 * v3964)
   t64 = (v4037 ^ v4015)
   t65 = (v4055 * v4004)
   t66 = (v4051 ^ v4062)
   t67 = (v4073 ^ v4066)
   t68 = (v4084 ^ v4082)
   t69 = (v4086 * v4082)
   t70 = (v4097 >> 0x3c)
   t71 = (v4106 >> 0x20)
   t72 = (v4108 >> (zext<64>(extract<7:0>(v4099)) & 0x3f))
   t73 = (v4115 ^ v4093)
   t74 = (v4122 * v4082)
   t75 = (v4129 ^ v4062)
   t76 = (v4140 ^ v4133)
   t77 = (v4158 - v3962)
   t78 = (v4142 | v4075)
   t79 = concat(0x0, ((v4203 == 1) ? 0x1 : 0x0))
   t80 = (v4209 ^ v4207)
   t81 = (v4211 * v4207)
   t82 = (v4222 >> 0x3c)
   t83 = (v4231 >> 0x20)
   t84 = (v4233 >> (zext<64>(extract<7:0>(v4224)) & 0x3f))
   t85 = (v4240 ^ v4218)
   t86 = (v4247 * v4207)
   t87 = concat(0x0, (((v4203 == 1) ? 0x1 : 0x0) & 0x1))
   t88 = (v4254 ^ v4062)
   t89 = concat(0x0, ((v4287 == 1) ? 0x1 : 0x0))
   t90 = (v4295 ^ v4293)
   t91 = (v4308 * v4293)
   t92 = (v4319 >> 0x3c)
   t93 = (v4328 >> 0x20)
   t94 = (v4330 >> (zext<64>(extract<7:0>(v4321)) & 0x3f))
   t95 = zext<?>(v4345)
   t96 = zext<?>(v4348)
   t97 = (v4337 ^ v4315)
   t98 = (v4367 * v4293)
   t99 = (v4374 ^ v4062)
  t100 = (v4385 - v3962)
  t101 = (v4387 - v4196)
  t102 = (v4414 + v4395)
  t103 = (v4416 * v4349)
  t104 = (v4196 + v4424)
  t105 = (v4653 + v3962)
  t106 = (v4663 - v4655)
  t107 = (v4867 - v3962)
  t108 = (v4869 - v4196)
  t109 = (v4877 - v4424)
  t110 = (v4885 - v4686)
  t111 = (v4901 + v4893)
  t112 = (v4655 + v4911)
  t113 = (v4913 + v4686)
  t114 = (v4921 + v4933)
  t115 = (v4966 - v4964)
  t116 = (v4976 | v4978)
  t117 = (v5002 | v3437)
  t118 = (v5016 | v4980)
  t119 = (v5037 * v5030)
  t120 = (v5039 + v4964)
  t121 = -(v4964)
  t122 = (v5062 * v5030)
  t123 = (v5070 + v4964)
  t124 = (v4964 - v5097)
  t125 = (v5114 + v5112)
  t126 = (v5116 * v5030)
  t127 = (v5130 + v5124)
  t128 = (v5166 + v4911)
  t129 = (v5159 - v5168)
  t130 = (v5184 + v5176)
  t131 = (v5194 + v4378)
  t132 = (v5196 * v4978)
  t133 = (v5208 - v5204)
  t134 = (v4860 - v5204)
  t135 = (v5222 - v5218)
  t136 = (v5238 + v5230)
  t137 = (v5186 * v5268)
  t138 = (v5261 - v5168)
  t139 = (v5274 - v5270)
  t140 = (v5290 + v5282)
  t141 = (v5270 + v5168)
  t142 = (v5308 + v5300)
  t143 = (v5310 + v5318)
  t144 = (v5345 + v5204)
  t145 = (v5353 + v5218)
  t146 = (v5371 + v5369)
  t147 = (v5400 * v5408)
  t148 = (v5423 * v5408)
  t149 = (v5429 + v5425)
  t150 = (v5425 - v5439)
  t151 = (v5451 + v5443)
  t152 = (v5453 * v5268)
  t153 = (v5443 - v5461)
  t154 = (v5473 + v5465)
  t155 = (v5410 + v5341)
  t156 = (v5487 + v5439)
  t157 = (v5495 + v5461)
  t158 = (v5503 + v5483)
  t159 = (v5519 + v5511)
  t160 = (v5521 + v4943)
  t161 = (v4951 + v5549)
  t162 = zext<?>(v5575)
  t163 = zext<?>(v5636)
  t164 = zext<?>(v5697)
  t165 = zext<?>(v5788)
  t166 = zext<?>(v5849)
  t167 = zext<?>(v5880)
  t168 = zext<?>(v5911)
  t169 = zext<?>(v6092)
  t170 = zext<?>(v6183)
  t171 = zext<?>(v6244)
  t172 = zext<?>(v6335)
  t173 = (v5555 + v5549)
  t174 = (v6358 & 0xfffffffffffffff0)
  t175 = (v6369 - 0x8)
  t176 = (v6388 + v6386)
  t177 = (v6409 + v6386)
  t178 = (v6390 + 0x140003dc3)
  t179 = (v6438 + v6430)
  t180 = (v6376 - 0x8)
  t181 = (v6450 - 0x90)
  t182 = (v6478 ^ v6476)
  t183 = concat(0x0, (((~(v6498) & ~(v6502)) == 1) ? 0x1 : 0x0))
  t184 = (0xffffffffffffff70 + v6462)
  t185 = (v6519 - v6474)
  t186 = (v6529 - v6480)
  t187 = (v6539 + v6531)
  t188 = (v6541 * v6504)
  t189 = (v6480 + v6474)
  t190 = (v6553 + v6549)
  t191 = (v6569 ^ v6476)
  t192 = (v6578 + v6571)
  t193 = (v6599 ^ v6476)
  t194 = (v6608 - v6601)
  t195 = (v6618 + v6610)
  t196 = (v6620 * v6504)
  t197 = (v6601 + v6474)
  t198 = (v6632 + v6628)
  t199 = (v6659 ^ v6476)
  t200 = (v6521 - v6672)
  t201 = (v6687 + v6679)
  t202 = (v6689 * v6504)
  t203 = (v6672 + v6474)
  t204 = (v6701 + v6697)
  t205 = (v6728 ^ v6476)
  t206 = (v6739 + v6730)
  t207 = (v6768 ^ v6766)
  t208 = (v6770 * v6766)
  t209 = (v6781 >> 0x3c)
  t210 = (v6790 >> 0x20)
  t211 = (v6792 >> (zext<64>(extract<7:0>(v6783)) & 0x3f))
  t212 = (v6808 ^ v6806)
  t213 = (v6810 * v6806)
  t214 = (v6821 >> 0x3c)
  t215 = (v6830 >> 0x20)
  t216 = (v6832 >> (zext<64>(extract<7:0>(v6823)) & 0x3f))
  t217 = (v6799 ^ v6777)
  t218 = (v6846 * v6766)
  t219 = (v6839 ^ v6817)
  t220 = (v6857 * v6806)
  t221 = (v6870 ^ v6868)
  t222 = (v6872 * v6868)
  t223 = (v6883 >> 0x3c)
  t224 = (v6892 >> 0x20)
  t225 = (v6894 >> (zext<64>(extract<7:0>(v6885)) & 0x3f))
  t226 = (v6901 ^ v6879)
  t227 = (v6908 * v6868)
  t228 = (v6915 ^ v6853)
  t229 = (v6928 ^ v6926)
  t230 = (v6930 * v6926)
  t231 = (v6941 >> 0x3c)
  t232 = (v6950 >> 0x20)
  t233 = (v6952 >> (zext<64>(extract<7:0>(v6943)) & 0x3f))
  t234 = (v6966 ^ v6919)
  t235 = (v6959 ^ v6937)
  t236 = (v6975 * v6926)
  t237 = (v6982 ^ v6853)
  t238 = (v6993 ^ v6986)
  t239 = (v6864 ^ v6853)
  t240 = (v7020 + v7002)
  t241 = (v6995 | v6968)
  t242 = concat(0x0, ((v7042 == 1) ? 0x1 : 0x0))
  t243 = (v6472 ^ v7046)
  t244 = (v7048 * v7046)
  t245 = (v7059 >> 0x3c)
  t246 = (v7068 >> 0x20)
  t247 = (v7070 >> (zext<64>(extract<7:0>(v7061)) & 0x3f))
  t248 = (v7077 ^ v7055)
  t249 = (v7084 * v7046)
  t250 = (v7091 ^ v6853)
  t251 = concat(0x0, ((v7110 == 1) ? 0x1 : 0x0))
  t252 = zext<?>(v7116)
  t253 = (v7141 ^ v7139)
  t254 = (v7143 * v7139)
  t255 = (v7154 >> 0x3c)
  t256 = (v7163 >> 0x20)
  t257 = (v7165 >> (zext<64>(extract<7:0>(v7156)) & 0x3f))
  t258 = (v7183 ^ v7179)
  t259 = (v7185 * v7179)
  t260 = (v7196 >> 0x3c)
  t261 = (v7205 >> 0x20)
  t262 = (v7207 >> (zext<64>(extract<7:0>(v7198)) & 0x3f))
  t263 = (v7172 ^ v7150)
  t264 = (v7221 * v7139)
  t265 = (v7214 ^ v7192)
  t266 = (v7232 * v7179)
  t267 = (v7228 ^ v7239)
  t268 = (v7250 ^ v7243)
  t269 = (v7261 ^ v7259)
  t270 = (v7263 * v7259)
  t271 = (v7274 >> 0x3c)
  t272 = (v7283 >> 0x20)
  t273 = (v7285 >> (zext<64>(extract<7:0>(v7276)) & 0x3f))
  t274 = (v7292 ^ v7270)
  t275 = (v7299 * v7259)
  t276 = (v7306 ^ v7239)
  t277 = (v7317 ^ v7310)
  t278 = (v7022 * v7124)
  t279 = zext<?>(v7332)
  t280 = (v7351 - v7326)
  t281 = (v7353 * v7333)
  t282 = (v7319 | v7252)
  t283 = concat(extract<63:8>(v7252), ((v7370 == 1) ? 0x1 : 0x0))
  t284 = (v7376 ^ v7374)
  t285 = (v7378 * v7374)
  t286 = (v7389 >> 0x3c)
  t287 = (v7398 >> 0x20)
  t288 = (v7400 >> (zext<64>(extract<7:0>(v7391)) & 0x3f))
  t289 = (v7407 ^ v7385)
  t290 = (v7468 * v7374)
  t291 = concat(0x0, ((((~(v6498) & ~(v6502)) == 1) ? 0x1 : 0x0) & ((v7370 == 1) ? 0x1 : 0x0)))
  t292 = (v7475 ^ v7239)
  t293 = concat(0x0, ((v7501 == 1) ? 0x1 : 0x0))
  t294 = zext<?>(v7508)
  t295 = zext<?>(v7511)
  t296 = (v7534 ^ v7532)
  t297 = (v7538 * v7532)
  t298 = (v7549 >> 0x3c)
  t299 = (v7558 >> 0x20)
  t300 = (v7560 >> (zext<64>(extract<7:0>(v7551)) & 0x3f))
  t301 = (v7567 ^ v7545)
  t302 = (v7574 * v7532)
  t303 = (v7581 ^ v7239)
  t304 = (v7361 + v7326)
  t305 = (v7585 - v7592)
  t306 = (v7608 + v7600)
  t307 = (v7610 * v7519)
  t308 = concat(0x652a26fad64b9f, (((~(v7630) & ~(v7634)) == 1) ? 0x1 : 0x0))
  t309 = (v7622 + v7592)
  t310 = (v7650 ^ v7648)
  t311 = (v7652 * v7648)
  t312 = (v7663 >> 0x3c)
  t313 = (v7672 >> 0x20)
  t314 = (v7674 >> (zext<64>(extract<7:0>(v7665)) & 0x3f))
  t315 = (v7690 ^ v7688)
  t316 = (v7692 * v7688)
  t317 = (v7703 >> 0x3c)
  t318 = (v7712 >> 0x20)
  t319 = (v7714 >> (zext<64>(extract<7:0>(v7705)) & 0x3f))
  t320 = (v7681 ^ v7659)
  t321 = (v7728 * v7648)
  t322 = (v7721 ^ v7699)
  t323 = (v7739 * v7688)
  t324 = (v7735 ^ v7746)
  t325 = (v7757 ^ v7750)
  t326 = (v7768 ^ v7766)
  t327 = (v7770 * v7766)
  t328 = (v7781 >> 0x3c)
  t329 = (v7790 >> 0x20)
  t330 = (v7792 >> (zext<64>(extract<7:0>(v7783)) & 0x3f))
  t331 = (v7799 ^ v7777)
  t332 = (v7806 * v7766)
  t333 = (v7813 ^ v7746)
  t334 = (v7824 ^ v7817)
  t335 = zext<?>(v7833)
  t336 = concat(extract<63:8>(v7834), (extract<7:0>(v7626) & (((~(v7630) & ~(v7634)) == 1) ? 0x1 : 0x0)))
  t337 = (v7843 - v7646)
  t338 = zext<?>(v7865)
  t339 = (v7845 * v7866)
  t340 = (v7826 | v7759)
  t341 = concat(extract<63:8>(v7866), ((v7890 == 1) ? 0x1 : 0x0))
  t342 = (v7896 ^ v7894)
  t343 = (v7898 * v7894)
  t344 = (v7909 >> 0x3c)
  t345 = (v7918 >> 0x20)
  t346 = (v7920 >> (zext<64>(extract<7:0>(v7911)) & 0x3f))
  t347 = (v7927 ^ v7905)
  t348 = (v7934 * v7894)
  t349 = concat(extract<63:8>(v7866), (((v7890 == 1) ? 0x1 : 0x0) & (((~(v7630) & ~(v7634)) == 1) ? 0x1 : 0x0)))
  t350 = (v7941 ^ v7746)
  t351 = concat(0x0, ((v7974 == 1) ? 0x1 : 0x0))
  t352 = (v7982 ^ v7980)
  t353 = (v7995 * v7980)
  t354 = (v8006 >> 0x3c)
  t355 = (v8015 >> 0x20)
  t356 = (v8017 >> (zext<64>(extract<7:0>(v8008)) & 0x3f))
  t357 = zext<?>(v8032)
  t358 = zext<?>(v8035)
  t359 = (v8024 ^ v8002)
  t360 = (v8054 * v7980)
  t361 = (v8061 ^ v7746)
  t362 = (v8072 - v7646)
  t363 = (v8074 - v7883)
  t364 = (v8101 + v8082)
  t365 = (v8103 * v8036)
  t366 = concat(extract<63:8>(v7486), (((~(v8119) & ~(v8123)) == 1) ? 0x1 : 0x0))
  t367 = (v8131 ^ v8127)
  t368 = (v8133 * v8127)
  t369 = (v8144 >> 0x3c)
  t370 = (v8153 >> 0x20)
  t371 = (v8155 >> (zext<64>(extract<7:0>(v8146)) & 0x3f))
  t372 = (v8162 ^ v8140)
  t373 = (v8184 * v8127)
  t374 = (v8197 ^ v8195)
  t375 = (v8199 * v8195)
  t376 = (v8210 >> 0x3c)
  t377 = (v8219 >> 0x20)
  t378 = (v8221 >> (zext<64>(extract<7:0>(v8212)) & 0x3f))
  t379 = (v8228 ^ v8206)
  t380 = (v8235 * v8195)
  t381 = (v8242 ^ v8191)
  t382 = (v8253 ^ v8246)
  t383 = (v8264 ^ v8262)
  t384 = (v8266 * v8262)
  t385 = (v8277 >> 0x3c)
  t386 = (v8286 >> 0x20)
  t387 = (v8288 >> (zext<64>(extract<7:0>(v8279)) & 0x3f))
  t388 = (v8295 ^ v8273)
  t389 = (v8302 * v8262)
  t390 = (v8309 ^ v8191)
  t391 = (v8320 ^ v8313)
  t392 = zext<?>(v8329)
  t393 = concat(extract<63:8>(v8330), (extract<7:0>(v7626) & (((~(v8119) & ~(v8123)) == 1) ? 0x1 : 0x0)))
  t394 = zext<?>(v8339)
  t395 = (v7883 + v8111)
  t396 = (v8342 + v7646)
  t397 = (v8352 - v8344)
  t398 = zext<?>(v8363)
  t399 = (v8354 * v8364)
  t400 = (v8322 | v8255)
  t401 = concat(extract<63:8>(v8381), ((v8386 == 1) ? 0x1 : 0x0))
  t402 = (v8392 ^ v8390)
  t403 = (v8394 * v8390)
  t404 = (v8405 >> 0x3c)
  t405 = (v8414 >> 0x20)
  t406 = (v8416 >> (zext<64>(extract<7:0>(v8407)) & 0x3f))
  t407 = (v8423 ^ v8401)
  t408 = (v8447 * v8390)
  t409 = concat(extract<63:8>(v8381), (((v8386 == 1) ? 0x1 : 0x0) & (((~(v8119) & ~(v8123)) == 1) ? 0x1 : 0x0)))
  t410 = (v8454 ^ v8191)
  t411 = concat(0x0, ((v8487 == 1) ? 0x1 : 0x0))
  t412 = zext<?>(v8492)
  t413 = zext<?>(v8495)
  t414 = (v8505 ^ v8503)
  t415 = (v8507 * v8503)
  t416 = (v8518 >> 0x3c)
  t417 = (v8527 >> 0x20)
  t418 = (v8529 >> (zext<64>(extract<7:0>(v8520)) & 0x3f))
  t419 = (v8536 ^ v8514)
  t420 = (v8543 * v8503)
  t421 = (v8550 ^ v8191)
  t422 = (v8561 - v7646)
  t423 = (v8563 - v7883)
  t424 = (v8571 - v8111)
  t425 = (v8579 - v8377)
  t426 = (v8595 + v8587)
  t427 = (v8344 + v8605)
  t428 = (v8607 + v8377)
  t429 = (v8597 * v8496)
  t430 = (v8615 + v8627)
  t431 = (v8629 + v8623)
  t432 = (v8660 - v8658)
  t433 = (v8670 | v8672)
  t434 = (v8692 | v8694)
  t435 = (v8696 | v7117)
  t436 = (v8703 | v8496)
  t437 = (v8710 | v8674)
  t438 = (v8717 | v7512)
  t439 = (v8731 * v8724)
  t440 = (v8733 + v8658)
  t441 = (v8129 - v8658)
  t442 = (v8756 * v8724)
  t443 = (v8764 + v8658)
  t444 = (v8787 ^ v8789)
  t445 = (v8658 - v8791)
  t446 = (v8808 + v8806)
  t447 = (v8810 * v8724)
  t448 = (v8822 + v8791)
  t449 = (v8824 + v8818)
  t450 = (v8851 ^ v8789)
  t451 = (v8860 + v8605)
  t452 = (v8853 - v8862)
  t453 = (v8878 + v8870)
  t454 = (v8888 + v8065)
  t455 = (v8890 * v8672)
  t456 = (v8902 - v8898)
  t457 = (v8904 * v8694)
  t458 = (v8554 - v8898)
  t459 = (v8916 - v8912)
  t460 = (v8932 + v8924)
  t461 = (v8934 * v8496)
  t462 = (v8496 | v8694)
  t463 = (v8953 ^ v8789)
  t464 = (v8880 * v8962)
  t465 = (v8955 - v8862)
  t466 = (v8968 - v8964)
  t467 = (v8984 + v8976)
  t468 = (v8964 + v8862)
  t469 = (v9002 + v8994)
  t470 = (v8986 * v8946)
  t471 = (v9004 + v9012)
  t472 = (v9037 + v9035)
  t473 = (v9039 + v8898)
  t474 = (v9047 + v8912)
  t475 = (v9065 + v9063)
  t476 = (v9067 + v8942)
  t477 = (v9094 * v9102)
  t478 = (v9108 | v7333)
  t479 = (v9117 * v9102)
  t480 = (v9123 + v9119)
  t481 = (v9125 * v9110)
  t482 = (v9119 - v9133)
  t483 = (v9145 + v9137)
  t484 = (v9147 * v8962)
  t485 = (v9137 - v9155)
  t486 = (v9167 + v9159)
  t487 = (v9169 * v8946)
  t488 = (v9104 + v9035)
  t489 = (v9181 + v9133)
  t490 = (v9189 + v9155)
  t491 = (v9197 + v9177)
  t492 = (v9213 + v9205)
  t493 = (v9215 + v8637)
  t494 = (v6464 + 0x90)
  t495 = (v9231 + 0x8)
  t496 = (v9243 - 0x8)
  t497 = (v9245 + 0x8)
  t498 = (0x1c0 + v9320)
  t499 = (v9321 + 0x8)
  t500 = extract<63:56>(v2048)
  t501 = extract<55:48>(v2048)
  t502 = extract<47:40>(v2048)
  t503 = extract<39:32>(v2048)
  t504 = extract<31:24>(v2048)
  t505 = extract<23:16>(v2048)
  t506 = extract<15:8>(v2048)
  t507 = extract<63:56>(v2050)
  t508 = extract<55:48>(v2050)
  t509 = extract<47:40>(v2050)
  t510 = extract<39:32>(v2050)
  t511 = extract<31:24>(v2050)
  t512 = extract<23:16>(v2050)
  t513 = extract<15:8>(v2050)
  t514 = extract<63:56>(v2054)
  t515 = extract<55:48>(v2054)
  t516 = extract<47:40>(v2054)
  t517 = extract<39:32>(v2054)
  t518 = extract<31:24>(v2054)
  t519 = extract<23:16>(v2054)
  t520 = extract<15:8>(v2054)
  t521 = extract<63:56>(v2058)
  t522 = extract<55:48>(v2058)
  t523 = extract<47:40>(v2058)
  t524 = extract<39:32>(v2058)
  t525 = extract<31:24>(v2058)
  t526 = extract<23:16>(v2058)
  t527 = extract<15:8>(v2058)
  t528 = extract<63:56>(v2056)
  t529 = extract<55:48>(v2056)
  t530 = extract<47:40>(v2056)
  t531 = extract<39:32>(v2056)
  t532 = extract<31:24>(v2056)
  t533 = extract<23:16>(v2056)
  t534 = extract<15:8>(v2056)
  t535 = extract<63:56>(v2051)
  t536 = extract<55:48>(v2051)
  t537 = extract<47:40>(v2051)
  t538 = extract<39:32>(v2051)
  t539 = extract<31:24>(v2051)
  t540 = extract<23:16>(v2051)
  t541 = extract<15:8>(v2051)
  t542 = extract<63:56>(v2053)
  t543 = extract<55:48>(v2053)
  t544 = extract<47:40>(v2053)
  t545 = extract<39:32>(v2053)
  t546 = extract<31:24>(v2053)
  t547 = extract<23:16>(v2053)
  t548 = extract<15:8>(v2053)
  t549 = extract<63:56>(v2055)
  t550 = extract<55:48>(v2055)
  t551 = extract<47:40>(v2055)
  t552 = extract<39:32>(v2055)
  t553 = extract<31:24>(v2055)
  t554 = extract<23:16>(v2055)
  t555 = extract<15:8>(v2055)
  t556 = extract<63:56>(v2057)
  t557 = extract<55:48>(v2057)
  t558 = extract<47:40>(v2057)
  t559 = extract<39:32>(v2057)
  t560 = extract<31:24>(v2057)
  t561 = extract<23:16>(v2057)
  t562 = extract<15:8>(v2057)
  t563 = extract<63:56>(v2403)
  t564 = extract<55:48>(v2403)
  t565 = extract<47:40>(v2403)
  t566 = extract<39:32>(v2403)
  t567 = extract<31:24>(v2403)
  t568 = extract<23:16>(v2403)
  t569 = extract<15:8>(v2403)
  t570 = extract<63:56>(v2059)
  t571 = extract<55:48>(v2059)
  t572 = extract<47:40>(v2059)
  t573 = extract<39:32>(v2059)
  t574 = extract<31:24>(v2059)
  t575 = extract<23:16>(v2059)
  t576 = extract<15:8>(v2059)
  t577 = extract<63:56>(v2049)
  t578 = extract<55:48>(v2049)
  t579 = extract<47:40>(v2049)
  t580 = extract<39:32>(v2049)
  t581 = extract<31:24>(v2049)
  t582 = extract<23:16>(v2049)
  t583 = extract<15:8>(v2049)
  t584 = extract<63:56>(v3322)
  t585 = extract<55:48>(v3322)
  t586 = extract<47:40>(v3322)
  t587 = extract<39:32>(v3322)
  t588 = extract<31:24>(v3322)
  t589 = extract<23:16>(v3322)
  t590 = extract<15:8>(v3322)
  t591 = (v3415 - v3422)
  t592 = (extract<31:0>(v3434) & extract<31:0>(v3364))
  t593 = extract<63:56>(v3437)
  t594 = extract<55:48>(v3437)
  t595 = extract<47:40>(v3437)
  t596 = extract<39:32>(v3437)
  t597 = extract<31:24>(v3436)
  t598 = extract<23:16>(v3436)
  t599 = extract<15:8>(v3436)
  t600 = extract<63:56>(v3759)
  t601 = extract<55:48>(v3759)
  t602 = extract<47:40>(v3759)
  t603 = extract<39:32>(v3759)
  t604 = extract<31:24>(v3759)
  t605 = extract<23:16>(v3759)
  t606 = extract<15:8>(v3759)
  t607 = extract<63:56>(v3962)
  t608 = extract<55:48>(v3962)
  t609 = extract<47:40>(v3962)
  t610 = extract<39:32>(v3962)
  t611 = extract<31:24>(v3962)
  t612 = extract<23:16>(v3962)
  t613 = extract<15:8>(v3962)
  t614 = (v4265 - v4272)
  t615 = extract<63:56>(v3757)
  t616 = extract<55:48>(v3757)
  t617 = extract<47:40>(v3757)
  t618 = extract<39:32>(v3757)
  t619 = extract<31:24>(v3757)
  t620 = extract<23:16>(v3757)
  t621 = extract<15:8>(v3757)
  t622 = (((v4203 == 1) ? 0x1 : 0x0) & 0x1)
  t623 = zext<?>(v4344)
  t624 = (extract<31:0>(v4291) & v4345)
  t625 = extract<63:56>(v4349)
  t626 = extract<55:48>(v4349)
  t627 = extract<47:40>(v4349)
  t628 = extract<39:32>(v4349)
  t629 = extract<31:24>(v4348)
  t630 = extract<23:16>(v4348)
  t631 = extract<15:8>(v4348)
  t632 = extract<63:56>(v4196)
  t633 = extract<55:48>(v4196)
  t634 = extract<47:40>(v4196)
  t635 = extract<39:32>(v4196)
  t636 = extract<31:24>(v4196)
  t637 = extract<23:16>(v4196)
  t638 = extract<15:8>(v4196)
  t639 = extract<63:56>(v4943)
  t640 = extract<55:48>(v4943)
  t641 = extract<47:40>(v4943)
  t642 = extract<39:32>(v4943)
  t643 = extract<31:24>(v4943)
  t644 = extract<23:16>(v4943)
  t645 = extract<15:8>(v4943)
  t646 = extract<63:56>(v4980)
  t647 = extract<55:48>(v4980)
  t648 = extract<47:40>(v4980)
  t649 = extract<39:32>(v4980)
  t650 = extract<31:24>(v4980)
  t651 = extract<23:16>(v4980)
  t652 = extract<15:8>(v4980)
  t653 = extract<63:56>(v5043)
  t654 = extract<55:48>(v5043)
  t655 = extract<47:40>(v5043)
  t656 = extract<39:32>(v5043)
  t657 = extract<31:24>(v5043)
  t658 = extract<23:16>(v5043)
  t659 = extract<15:8>(v5043)
  t660 = extract<63:56>(v5074)
  t661 = extract<55:48>(v5074)
  t662 = extract<47:40>(v5074)
  t663 = extract<39:32>(v5074)
  t664 = extract<31:24>(v5074)
  t665 = extract<23:16>(v5074)
  t666 = extract<15:8>(v5074)
  t667 = extract<63:56>(v5138)
  t668 = extract<55:48>(v5138)
  t669 = extract<47:40>(v5138)
  t670 = extract<39:32>(v5138)
  t671 = extract<31:24>(v5138)
  t672 = extract<23:16>(v5138)
  t673 = extract<15:8>(v5138)
  t674 = extract<63:56>(v5322)
  t675 = extract<55:48>(v5322)
  t676 = extract<47:40>(v5322)
  t677 = extract<39:32>(v5322)
  t678 = extract<31:24>(v5322)
  t679 = extract<23:16>(v5322)
  t680 = extract<15:8>(v5322)
  t681 = extract<63:56>(v5381)
  t682 = extract<55:48>(v5381)
  t683 = extract<47:40>(v5381)
  t684 = extract<39:32>(v5381)
  t685 = extract<31:24>(v5381)
  t686 = extract<23:16>(v5381)
  t687 = extract<15:8>(v5381)
  t688 = concat(v5331, v5332, v5333, v5334, v5335, v5336, v5337, v5338, v2655, v2656, v2657, v2658, v2659, v2660, v2661, v2662)
  t689 = concat(v2644, v2645, v2646, v2647, v2648, v2649, v2650, v2651, v5147, v5148, v5149, v5150, v5151, v5152, v5153, v5154)
  t690 = concat(v2595, v2596, v2597, v2598, v2599, v2600, v2601, v2602, v2584, v2585, v2586, v2587, v2588, v2589, v2590, v2591)
  t691 = concat(v2535, v2536, v2537, v2538, v2539, v2540, v2541, v2542, v2524, v2525, v2526, v2527, v2528, v2529, v2530, v2531)
  t692 = concat(v2494, v2495, v2496, v2497, v2498, v2499, v2500, v2501, v2483, v2484, v2485, v2486, v2487, v2488, v2489, v2490)
  t693 = concat(v2472, v2473, v2474, v2475, v2476, v2477, v2478, v2479, v5083, v5084, v5085, v5086, v5087, v5088, v5089, v5090)
  t694 = concat(v2450, v2451, v2452, v2453, v2454, v2455, v2456, v2457, v2431, v2432, v2433, v2434, v2435, v2436, v2437, v2438)
  t695 = concat(v2233, v2234, v2235, v2236, v2237, v2238, v2239, v2240, v2214, v2215, v2216, v2217, v2218, v2219, v2220, v2221)
  t696 = concat(v2184, v2185, v2186, v2187, v2188, v2189, v2190, v2191, v2165, v2166, v2167, v2168, v2169, v2170, v2171, v2172)
  t697 = concat(v2143, v2144, v2145, v2146, v2147, v2148, v2149, v2150, v2124, v2125, v2126, v2127, v2128, v2129, v2130, v2131)
  t698 = concat(v5052, v5053, v5054, v5055, v5056, v5057, v5058, v5059, v4954, v4955, v4956, v4957, v4958, v4959, v4960, v4961)
  t699 = extract<63:56>(v6390)
  t700 = extract<55:48>(v6390)
  t701 = extract<47:40>(v6390)
  t702 = extract<39:32>(v6390)
  t703 = extract<31:24>(v6390)
  t704 = extract<23:16>(v6390)
  t705 = extract<15:8>(v6390)
  t706 = extract<63:56>(v6411)
  t707 = extract<55:48>(v6411)
  t708 = extract<47:40>(v6411)
  t709 = extract<39:32>(v6411)
  t710 = extract<31:24>(v6411)
  t711 = extract<23:16>(v6411)
  t712 = extract<15:8>(v6411)
  t713 = extract<63:56>(v5545)
  t714 = extract<55:48>(v5545)
  t715 = extract<47:40>(v5545)
  t716 = extract<39:32>(v5545)
  t717 = extract<31:24>(v5545)
  t718 = extract<23:16>(v5545)
  t719 = extract<15:8>(v5545)
  t720 = (v6476 - v6487)
  t721 = extract<63:56>(v6580)
  t722 = extract<55:48>(v6580)
  t723 = extract<47:40>(v6580)
  t724 = extract<39:32>(v6580)
  t725 = extract<31:24>(v6580)
  t726 = extract<23:16>(v6580)
  t727 = extract<15:8>(v6580)
  t728 = extract<63:56>(v6640)
  t729 = extract<55:48>(v6640)
  t730 = extract<47:40>(v6640)
  t731 = extract<39:32>(v6640)
  t732 = extract<31:24>(v6640)
  t733 = extract<23:16>(v6640)
  t734 = extract<15:8>(v6640)
  t735 = extract<63:56>(v6476)
  t736 = extract<55:48>(v6476)
  t737 = extract<47:40>(v6476)
  t738 = extract<39:32>(v6476)
  t739 = extract<31:24>(v6476)
  t740 = extract<23:16>(v6476)
  t741 = extract<15:8>(v6476)
  t742 = extract<63:56>(v6709)
  t743 = extract<55:48>(v6709)
  t744 = extract<47:40>(v6709)
  t745 = extract<39:32>(v6709)
  t746 = extract<31:24>(v6709)
  t747 = extract<23:16>(v6709)
  t748 = extract<15:8>(v6709)
  t749 = extract<63:56>(v6747)
  t750 = extract<55:48>(v6747)
  t751 = extract<47:40>(v6747)
  t752 = extract<39:32>(v6747)
  t753 = extract<31:24>(v6747)
  t754 = extract<23:16>(v6747)
  t755 = extract<15:8>(v6747)
  t756 = extract<63:56>(v7002)
  t757 = extract<55:48>(v7002)
  t758 = extract<47:40>(v7002)
  t759 = extract<39:32>(v7002)
  t760 = extract<31:24>(v7002)
  t761 = extract<23:16>(v7002)
  t762 = extract<15:8>(v7002)
  t763 = (v7095 - v7102)
  t764 = (extract<31:0>(v7114) & extract<31:0>(v7044))
  t765 = extract<63:56>(v7117)
  t766 = extract<55:48>(v7117)
  t767 = extract<47:40>(v7117)
  t768 = extract<39:32>(v7117)
  t769 = extract<31:24>(v7116)
  t770 = extract<23:16>(v7116)
  t771 = extract<15:8>(v7116)
  t772 = (extract<31:0>(v7330) & extract<31:0>(v6504))
  t773 = extract<63:56>(v7333)
  t774 = extract<55:48>(v7333)
  t775 = extract<47:40>(v7333)
  t776 = extract<39:32>(v7333)
  t777 = extract<31:24>(v7332)
  t778 = extract<23:16>(v7332)
  t779 = extract<15:8>(v7332)
  t780 = extract<63:56>(v7181)
  t781 = extract<55:48>(v7181)
  t782 = extract<47:40>(v7181)
  t783 = extract<39:32>(v7181)
  t784 = extract<31:24>(v7181)
  t785 = extract<23:16>(v7181)
  t786 = extract<15:8>(v7181)
  t787 = extract<63:56>(v7425)
  t788 = extract<55:48>(v7425)
  t789 = extract<47:40>(v7425)
  t790 = extract<39:32>(v7425)
  t791 = extract<31:24>(v7425)
  t792 = extract<23:16>(v7425)
  t793 = extract<15:8>(v7425)
  t794 = extract<63:56>(v7440)
  t795 = extract<55:48>(v7440)
  t796 = extract<47:40>(v7440)
  t797 = extract<39:32>(v7440)
  t798 = extract<31:24>(v7440)
  t799 = extract<23:16>(v7440)
  t800 = extract<15:8>(v7440)
  t801 = extract<63:56>(v7455)
  t802 = extract<55:48>(v7455)
  t803 = extract<47:40>(v7455)
  t804 = extract<39:32>(v7455)
  t805 = extract<31:24>(v7455)
  t806 = extract<23:16>(v7455)
  t807 = extract<15:8>(v7455)
  t808 = (v7486 - v7493)
  t809 = ((((~(v6498) & ~(v6502)) == 1) ? 0x1 : 0x0) & ((v7370 == 1) ? 0x1 : 0x0))
  t810 = zext<?>(v7507)
  t811 = (extract<31:0>(v7505) & v7508)
  t812 = extract<63:56>(v7512)
  t813 = extract<55:48>(v7512)
  t814 = extract<47:40>(v7512)
  t815 = extract<39:32>(v7512)
  t816 = extract<31:24>(v7511)
  t817 = extract<23:16>(v7511)
  t818 = extract<15:8>(v7511)
  t819 = (v7626 - v7624)
  t820 = extract<31:0>(v7626)
  t821 = extract<63:56>(v7646)
  t822 = extract<55:48>(v7646)
  t823 = extract<47:40>(v7646)
  t824 = extract<39:32>(v7646)
  t825 = extract<31:24>(v7646)
  t826 = extract<23:16>(v7646)
  t827 = extract<15:8>(v7646)
  t828 = (extract<7:0>(v7626) & (((~(v7630) & ~(v7634)) == 1) ? 0x1 : 0x0))
  t829 = zext<?>(v7864)
  t830 = extract<63:56>(v7866)
  t831 = extract<55:48>(v7866)
  t832 = extract<47:40>(v7866)
  t833 = extract<39:32>(v7866)
  t834 = extract<31:24>(v7865)
  t835 = extract<23:16>(v7865)
  t836 = extract<15:8>(v7865)
  t837 = (v7952 - v7959)
  t838 = extract<63:56>(v7438)
  t839 = extract<55:48>(v7438)
  t840 = extract<47:40>(v7438)
  t841 = extract<39:32>(v7438)
  t842 = extract<31:24>(v7438)
  t843 = extract<23:16>(v7438)
  t844 = extract<15:8>(v7438)
  t845 = (((v7890 == 1) ? 0x1 : 0x0) & (((~(v7630) & ~(v7634)) == 1) ? 0x1 : 0x0))
  t846 = zext<?>(v8031)
  t847 = (extract<31:0>(v7978) & v8032)
  t848 = extract<63:56>(v8036)
  t849 = extract<55:48>(v8036)
  t850 = extract<47:40>(v8036)
  t851 = extract<39:32>(v8036)
  t852 = extract<31:24>(v8035)
  t853 = extract<23:16>(v8035)
  t854 = extract<15:8>(v8035)
  t855 = extract<63:56>(v7883)
  t856 = extract<55:48>(v7883)
  t857 = extract<47:40>(v7883)
  t858 = extract<39:32>(v7883)
  t859 = extract<31:24>(v7883)
  t860 = extract<23:16>(v7883)
  t861 = extract<15:8>(v7883)
  t862 = (v7626 - v8115)
  t863 = extract<31:0>(v8125)
  t864 = (extract<7:0>(v7626) & (((~(v8119) & ~(v8123)) == 1) ? 0x1 : 0x0))
  t865 = zext<?>(v8362)
  t866 = extract<63:56>(v8364)
  t867 = extract<55:48>(v8364)
  t868 = extract<47:40>(v8364)
  t869 = extract<39:32>(v8364)
  t870 = extract<31:24>(v8363)
  t871 = extract<23:16>(v8363)
  t872 = extract<15:8>(v8363)
  t873 = extract<63:56>(v8434)
  t874 = extract<55:48>(v8434)
  t875 = extract<47:40>(v8434)
  t876 = extract<39:32>(v8434)
  t877 = extract<31:24>(v8434)
  t878 = extract<23:16>(v8434)
  t879 = extract<15:8>(v8434)
  t880 = (v8465 - v8472)
  t881 = (((v8386 == 1) ? 0x1 : 0x0) & (((~(v8119) & ~(v8123)) == 1) ? 0x1 : 0x0))
  t882 = zext<?>(v8491)
  t883 = (extract<31:0>(v8489) & v8492)
  t884 = extract<63:56>(v8637)
  t885 = extract<55:48>(v8637)
  t886 = extract<47:40>(v8637)
  t887 = extract<39:32>(v8637)
  t888 = extract<31:24>(v8637)
  t889 = extract<23:16>(v8637)
  t890 = extract<15:8>(v8637)
  t891 = extract<63:56>(v8674)
  t892 = extract<55:48>(v8674)
  t893 = extract<47:40>(v8674)
  t894 = extract<39:32>(v8674)
  t895 = extract<31:24>(v8674)
  t896 = extract<23:16>(v8674)
  t897 = extract<15:8>(v8674)
  t898 = extract<63:56>(v8737)
  t899 = extract<55:48>(v8737)
  t900 = extract<47:40>(v8737)
  t901 = extract<39:32>(v8737)
  t902 = extract<31:24>(v8737)
  t903 = extract<23:16>(v8737)
  t904 = extract<15:8>(v8737)
  t905 = extract<63:56>(v8768)
  t906 = extract<55:48>(v8768)
  t907 = extract<47:40>(v8768)
  t908 = extract<39:32>(v8768)
  t909 = extract<31:24>(v8768)
  t910 = extract<23:16>(v8768)
  t911 = extract<15:8>(v8768)
  t912 = extract<63:56>(v8832)
  t913 = extract<55:48>(v8832)
  t914 = extract<47:40>(v8832)
  t915 = extract<39:32>(v8832)
  t916 = extract<31:24>(v8832)
  t917 = extract<23:16>(v8832)
  t918 = extract<15:8>(v8832)
  t919 = extract<63:56>(v9016)
  t920 = extract<55:48>(v9016)
  t921 = extract<47:40>(v9016)
  t922 = extract<39:32>(v9016)
  t923 = extract<31:24>(v9016)
  t924 = extract<23:16>(v9016)
  t925 = extract<15:8>(v9016)
  t926 = extract<63:56>(v9075)
  t927 = extract<55:48>(v9075)
  t928 = extract<47:40>(v9075)
  t929 = extract<39:32>(v9075)
  t930 = extract<31:24>(v9075)
  t931 = extract<23:16>(v9075)
  t932 = extract<15:8>(v9075)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1421c0b28: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141a4257d: mov rbp, rsp
    rbp = v2770;

    // 0x141a42587: mov rdx, qword ptr [r12 + 0x30]
    rdx = v2050;

    // 0x141a4258c: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x141a42594: mov rbx, qword ptr [r12 + 0x198]
    rbx = v2731;

    // 0x141a425bc: mov r10, qword ptr [r12 + 0xc0]
    r10 = v2390;

    // 0x141a425d5: mov rax, rdi
    rax = v2841;

    // 0x141a425e8: imul r8, rsi
    r8 = v2861;

    // 0x141a4261d: mov r8, rdi
    r8 = v2841;

    // 0x141a42630: imul r9, rsi
    r9 = v2940;

    // 0x141a4265f: imul r8, rsi
    r8 = v3009;

    // 0x141a42698: mov r9, rdx
    r9 = v2792;

    // 0x141a4269b: xor r9, rdi
    r9 = t1;

    // 0x141a4269e: imul r9, rdi
    r9 = t2;

    // 0x141a426a2: mov rcx, r9
    rcx = v3097;

    // 0x141a426a5: shr rcx, 0x3c
    rcx = t3;

    // 0x141a426a9: mov r8, r9
    r8 = v3097;

    // 0x141a426ac: shr r8, 0x20
    r8 = t4;

    // 0x141a426b0: shr r8, cl
    r8 = t5;

    // 0x141a426bd: mov rbx, rdx
    rbx = v2792;

    // 0x141a426c0: xor rbx, r10
    rbx = t6;

    // 0x141a426c3: imul rbx, r10
    rbx = t7;

    // 0x141a426c7: mov rcx, rbx
    rcx = v3137;

    // 0x141a426ca: shr rcx, 0x3c
    rcx = t8;

    // 0x141a426ce: mov r14, rbx
    r14 = v3137;

    // 0x141a426d1: shr r14, 0x20
    r14 = t9;

    // 0x141a426d5: shr r14, cl
    r14 = t10;

    // 0x141a426d8: xor r8, r9
    r8 = t11;

    // 0x141a426db: imul r8, rdi
    r8 = t12;

    // 0x141a426df: xor r14, rbx
    r14 = t13;

    // 0x141a426e2: imul r14, r10
    r14 = t14;

    // 0x141a426f0: mov r10, rdx
    r10 = v2792;

    // 0x141a426f3: xor r10, r9
    r10 = t15;

    // 0x141a426f6: imul r10, r9
    r10 = t16;

    // 0x141a426fa: mov rcx, r10
    rcx = v3199;

    // 0x141a426fd: shr rcx, 0x3c
    rcx = t17;

    // 0x141a42701: mov rdi, r10
    rdi = v3199;

    // 0x141a42704: shr rdi, 0x20
    rdi = t18;

    // 0x141a42708: shr rdi, cl
    rdi = t19;

    // 0x141a4270b: xor rdi, r10
    rdi = t20;

    // 0x141a4270e: imul rdi, r9
    rdi = t21;

    // 0x141a42712: xor rdi, r8
    rdi = t22;

    // 0x141a4271f: mov r10, rdx
    r10 = v2792;

    // 0x141a42722: xor r10, r9
    r10 = t23;

    // 0x141a42725: imul r10, r9
    r10 = t24;

    // 0x141a42729: mov rcx, r10
    rcx = v3257;

    // 0x141a4272c: shr rcx, 0x3c
    rcx = t25;

    // 0x141a42730: mov rbx, r10
    rbx = v3257;

    // 0x141a42733: shr rbx, 0x20
    rbx = t26;

    // 0x141a42737: shr rbx, cl
    rbx = t27;

    // 0x141a42744: xor rcx, rdi
    rcx = t28;

    // 0x141a42747: xor rbx, r10
    rbx = t29;

    // 0x141a4274a: imul rbx, r9
    rbx = t30;

    // 0x141a4274e: xor rbx, r8
    rbx = t31;

    // 0x141a4275b: xor r9, rbx
    r9 = t32;

    // 0x141a4275e: xor r14, r8
    r14 = t33;

    // 0x141a4276f: add r13, r14
    r13 = t34;

    // 0x141a42774: or r9, rcx
    r9 = t35;

    // 0x141a42777: sete bl
    rbx = t36;

    // 0x141a42784: xor rdx, r9
    rdx = t37;

    // 0x141a42787: imul rdx, r9
    rdx = t38;

    // 0x141a4278b: mov rcx, rdx
    rcx = v3375;

    // 0x141a4278e: shr rcx, 0x3c
    rcx = t39;

    // 0x141a42792: mov r10, rdx
    r10 = v3375;

    // 0x141a42795: shr r10, 0x20
    r10 = t40;

    // 0x141a42799: shr r10, cl
    r10 = t41;

    // 0x141a4279c: xor r10, rdx
    r10 = t42;

    // 0x141a4279f: imul r10, r9
    r10 = t43;

    // 0x141a427a3: xor r10, r8
    r10 = t44;

    // 0x141a427b8: sete cl
    rcx = t45;

    // 0x141a427bb: and ecx, ebx
    rcx = t46;

    // 0x141a427bd: mov rbx, rcx
    rbx = v3437;

    // 0x141a427c4: mov rdi, qword ptr [r12 + 0xf0]
    rdi = v2406;

    // 0x141a427d6: mov r10, rdi
    r10 = v3457;

    // 0x141a427d9: xor r10, r9
    r10 = v3459;

    // 0x141a427e0: mov rcx, r10
    rcx = v3470;

    // 0x141a427e7: mov r8, r10
    r8 = v3470;

    // 0x141a427fb: mov r14, r12
    r14 = v2673;

    // 0x141a427fe: mov r12, rdi
    r12 = v3457;

    // 0x141a42801: xor r12, r15
    r12 = v3499;

    // 0x141a42808: mov rcx, r12
    rcx = v3512;

    // 0x141a4280f: mov rdx, r12
    rdx = v3512;

    // 0x141a42816: shr rdx, cl
    rdx = v3527;

    // 0x141a42841: mov r10, rdi
    r10 = v3457;

    // 0x141a42844: xor r10, r8
    r10 = v3579;

    // 0x141a4284b: mov rcx, r10
    rcx = v3590;

    // 0x141a42852: mov r15, r10
    r15 = v3590;

    // 0x141a42873: imul r13, rbx
    r13 = t47;

    // 0x141a42877: mov r10, qword ptr [rbp - 0x18]
    r10 = v2796;

    // 0x141a4288c: sub r8, r13
    r8 = t48;

    // 0x141a4288f: imul r8, r10
    r8 = v3672;

    // 0x141a428a4: mov rbx, rdi
    rbx = v3457;

    // 0x141a428a7: xor rbx, r15
    rbx = v3693;

    // 0x141a428ae: mov rcx, rbx
    rcx = v3704;

    // 0x141a428b5: mov r12, rbx
    r12 = v3704;

    // 0x141a428c3: mov rcx, qword ptr [r14]
    rcx = v2710;

    // 0x141a428ca: mov r10, qword ptr [r14 + 8]
    r10 = v2048;

    // 0x141a428ce: mov rcx, qword ptr [r14 + 0x170]
    rcx = v2049;

    // 0x141a428e3: mov rax, qword ptr [rbp - 8]
    rax = v2900;

    // 0x141a42913: mov r11, rcx
    r11 = v3828;

    // 0x141a42924: mov rsi, rdi
    rsi = v3457;

    // 0x141a42927: mov r14, rdi
    r14 = v3457;

    // 0x141a4292a: xor rsi, rax
    rsi = v3848;

    // 0x141a42931: mov rcx, rsi
    rcx = v3861;

    // 0x141a42938: mov r9, rsi
    r9 = v3861;

    // 0x141a4294c: add r8, r13
    r8 = t49;

    // 0x141a4294f: sub r9, r8
    r9 = t50;

    // 0x141a4295c: add rax, r9
    rax = t51;

    // 0x141a42963: mov rcx, rax
    rcx = v3934;

    // 0x141a42970: mov r13, qword ptr [rbp - 0x18]
    r13 = v2796;

    // 0x141a4297a: add rcx, r8
    rcx = v3908;

    // 0x141a4297d: mov rbx, rcx
    rbx = v3954;

    // 0x141a4298a: mov r8, r10
    r8 = v3757;

    // 0x141a4298d: xor r8, rdi
    r8 = t52;

    // 0x141a42990: imul r8, rdi
    r8 = t53;

    // 0x141a42994: mov rcx, r8
    rcx = v3975;

    // 0x141a42997: shr rcx, 0x3c
    rcx = t54;

    // 0x141a4299b: mov rsi, r8
    rsi = v3975;

    // 0x141a4299e: shr rsi, 0x20
    rsi = t55;

    // 0x141a429a2: shr rsi, cl
    rsi = t56;

    // 0x141a429af: mov r11, r10
    r11 = v3757;

    // 0x141a429b2: xor r11, r9
    r11 = t57;

    // 0x141a429b5: imul r11, r9
    r11 = t58;

    // 0x141a429b9: mov rcx, r11
    rcx = v4015;

    // 0x141a429bc: shr rcx, 0x3c
    rcx = t59;

    // 0x141a429c0: mov rdx, r11
    rdx = v4015;

    // 0x141a429c3: shr rdx, 0x20
    rdx = t60;

    // 0x141a429c7: shr rdx, cl
    rdx = t61;

    // 0x141a429ca: xor rsi, r8
    rsi = t62;

    // 0x141a429cd: imul rsi, rdi
    rsi = t63;

    // 0x141a429d1: xor rdx, r11
    rdx = t64;

    // 0x141a429d4: imul rdx, r9
    rdx = t65;

    // 0x141a429d8: xor rsi, rdx
    rsi = t66;

    // 0x141a429e5: xor rdi, rsi
    rdi = t67;

    // 0x141a429f2: mov r8, r10
    r8 = v3757;

    // 0x141a429f5: xor r8, rsi
    r8 = t68;

    // 0x141a429f8: imul r8, rsi
    r8 = t69;

    // 0x141a429fc: mov rcx, r8
    rcx = v4093;

    // 0x141a429ff: shr rcx, 0x3c
    rcx = t70;

    // 0x141a42a03: mov r9, r8
    r9 = v4093;

    // 0x141a42a06: shr r9, 0x20
    r9 = t71;

    // 0x141a42a0a: shr r9, cl
    r9 = t72;

    // 0x141a42a0d: xor r9, r8
    r9 = t73;

    // 0x141a42a10: imul r9, rsi
    r9 = t74;

    // 0x141a42a14: xor r9, rdx
    r9 = t75;

    // 0x141a42a21: xor rcx, r9
    rcx = t76;

    // 0x141a42a34: sub r8, rbx
    r8 = t77;

    // 0x141a42a43: imul r8, rsi
    r8 = v4160;

    // 0x141a42a47: mov r15, r8
    r15 = v4192;

    // 0x141a42a4a: or rcx, rdi
    rcx = t78;

    // 0x141a42a4d: sete sil
    rsi = t79;

    // 0x141a42a5b: mov r8, r10
    r8 = v3757;

    // 0x141a42a5e: xor r8, rdi
    r8 = t80;

    // 0x141a42a61: imul r8, rdi
    r8 = t81;

    // 0x141a42a65: mov rcx, r8
    rcx = v4218;

    // 0x141a42a68: shr rcx, 0x3c
    rcx = t82;

    // 0x141a42a6c: mov r9, r8
    r9 = v4218;

    // 0x141a42a6f: shr r9, 0x20
    r9 = t83;

    // 0x141a42a73: shr r9, cl
    r9 = t84;

    // 0x141a42a76: xor r9, r8
    r9 = t85;

    // 0x141a42a79: imul r9, rdi
    r9 = t86;

    // 0x141a42a7d: and sil, al
    rsi = t87;

    // 0x141a42a80: xor r9, rdx
    r9 = t88;

    // 0x141a42a92: sete cl
    rcx = t89;

    // 0x141a42a95: mov r11, rcx
    r11 = v4289;

    // 0x141a42aa2: mov rdi, r10
    rdi = v3757;

    // 0x141a42aa9: xor rdi, rax
    rdi = t90;

    // 0x141a42aac: imul rdi, rax
    rdi = t91;

    // 0x141a42ab0: mov rcx, rdi
    rcx = v4315;

    // 0x141a42ab3: shr rcx, 0x3c
    rcx = t92;

    // 0x141a42ab7: mov r8, rdi
    r8 = v4315;

    // 0x141a42aba: shr r8, 0x20
    r8 = t93;

    // 0x141a42abe: shr r8, cl
    r8 = t94;

    // 0x141a42ac1: movzx ecx, sil
    rcx = t95;

    // 0x141a42ac5: and r11d, ecx
    r11 = t96;

    // 0x141a42acc: xor r8, rdi
    r8 = t97;

    // 0x141a42acf: imul r8, rax
    r8 = t98;

    // 0x141a42ad3: xor r8, rdx
    r8 = t99;

    // 0x141a42ad6: mov rax, r8
    rax = v4378;

    // 0x141a42ad9: sub rax, rbx
    rax = t100;

    // 0x141a42adc: sub rax, r15
    rax = t101;

    // 0x141a42aed: add r9, rax
    r9 = t102;

    // 0x141a42af0: imul r9, r11
    r9 = t103;

    // 0x141a42b0f: mov rbx, r14
    rbx = v3852;

    // 0x141a42b12: mov rsi, r14
    rsi = v3852;

    // 0x141a42b15: xor rsi, rax
    rsi = v4440;

    // 0x141a42b1c: mov rcx, rsi
    rcx = v4453;

    // 0x141a42b23: mov rdx, rsi
    rdx = v4453;

    // 0x141a42b37: mov r11, qword ptr [rbp - 0x10]
    r11 = v2960;

    // 0x141a42b50: mov rsi, r14
    rsi = v3852;

    // 0x141a42b53: xor rsi, rax
    rsi = v4508;

    // 0x141a42b5a: mov rcx, rsi
    rcx = v4519;

    // 0x141a42b61: mov r11, rsi
    r11 = v4519;

    // 0x141a42b8c: mov rsi, r14
    rsi = v3852;

    // 0x141a42b8f: xor rsi, rax
    rsi = v4575;

    // 0x141a42b96: mov rcx, rsi
    rcx = v4586;

    // 0x141a42b9d: mov r11, rsi
    r11 = v4586;

    // 0x141a42bc7: lea r11, [r15 + r9]
    r11 = t104;

    // 0x141a42bcb: add r11, qword ptr [rbp - 0x20]
    r11 = t105;

    // 0x141a42bd9: sub rsi, r11
    rsi = t106;

    // 0x141a42be3: imul rsi, rcx
    rsi = v4665;

    // 0x141a42bf7: mov r13, r14
    r13 = v3852;

    // 0x141a42bfa: xor r13, rdi
    r13 = v4699;

    // 0x141a42c01: mov rcx, r13
    rcx = v4710;

    // 0x141a42c08: mov r14, r13
    r14 = v4710;

    // 0x141a42c1c: mov r12, qword ptr [rbp - 0x78]
    r12 = v3029;

    // 0x141a42c20: mov r15, qword ptr [rbp - 0x70]
    r15 = v3067;

    // 0x141a42c57: mov r13, rbx
    r13 = v4442;

    // 0x141a42c5a: xor r13, r14
    r13 = v4809;

    // 0x141a42c61: mov rcx, r13
    rcx = v4820;

    // 0x141a42c68: mov rax, r13
    rax = v4820;

    // 0x141a42c7c: mov rcx, rax
    rcx = v4860;

    // 0x141a42c7f: sub rcx, qword ptr [rbp - 0x20]
    rcx = t107;

    // 0x141a42c83: sub rcx, qword ptr [rbp - 0x40]
    rcx = t108;

    // 0x141a42c87: sub rcx, r9
    rcx = t109;

    // 0x141a42c8a: sub rcx, rsi
    rcx = t110;

    // 0x141a42c97: add rdx, rcx
    rdx = t111;

    // 0x141a42c9a: mov r13, qword ptr [rbp - 0x58]
    r13 = v3744;

    // 0x141a42c9e: add r11, r13
    r11 = t112;

    // 0x141a42ca1: add r11, rsi
    r11 = t113;

    // 0x141a42cb2: add r11, rcx
    r11 = t114;

    // 0x141a42cb5: add r11, rdx
    r11 = v4935;

    // 0x141a42cb8: mov r12, qword ptr [rbp - 0x60]
    r12 = v3501;

    // 0x141a42cc0: mov r9, qword ptr [rbp - 0x68]
    r9 = v3759;

    // 0x141a42cc4: mov r10, qword ptr [rbp - 0x48]
    r10 = v3757;

    // 0x141a42cc8: sub r10, r9
    r10 = t115;

    // 0x141a42ccb: mov rsi, qword ptr [rbp - 8]
    rsi = v4179;

    // 0x141a42ccf: mov r14, qword ptr [rbp - 0x50]
    r14 = v4349;

    // 0x141a42cd3: or rsi, r14
    rsi = t116;

    // 0x141a42cda: mov rdx, qword ptr [rbp - 0x38]
    rdx = v3652;

    // 0x141a42cde: mov r15, qword ptr [rbp - 0x10]
    r15 = v4673;

    // 0x141a42ce2: or rdx, r15
    rdx = v4998;

    // 0x141a42ce5: or rdx, qword ptr [rbp - 0x30]
    rdx = t117;

    // 0x141a42ce9: or rdx, rdi
    rdx = v5009;

    // 0x141a42cec: or rdx, rsi
    rdx = t118;

    // 0x141a42cef: or rdx, qword ptr [rbp - 0x28]
    rdx = v5023;

    // 0x141a42cf3: mov rsi, r10
    rsi = v4968;

    // 0x141a42cf6: imul rsi, rdx
    rsi = t119;

    // 0x141a42cfa: add rsi, r9
    rsi = t120;

    // 0x141a42d02: sub rbx, r9
    rbx = t121;

    // 0x141a42d05: imul rbx, rdx
    rbx = t122;

    // 0x141a42d09: add rbx, r9
    rbx = t123;

    // 0x141a42d1e: mov r10, qword ptr [rbp - 0x18]
    r10 = v2796;

    // 0x141a42d25: sub r9, rsi
    r9 = t124;

    // 0x141a42d28: mov rbx, r9
    rbx = v5104;

    // 0x141a42d35: add r9, rbx
    r9 = t125;

    // 0x141a42d38: imul r9, rdx
    r9 = t126;

    // 0x141a42d49: add rdx, r9
    rdx = t127;

    // 0x141a42d61: mov rbx, qword ptr [rbp - 0x80]
    rbx = v3322;

    // 0x141a42d65: add rbx, r13
    rbx = t128;

    // 0x141a42d68: sub rsi, rbx
    rsi = t129;

    // 0x141a42d75: add rdx, rsi
    rdx = t130;

    // 0x141a42d82: add rsi, r8
    rsi = t131;

    // 0x141a42d85: imul rsi, r14
    rsi = t132;

    // 0x141a42d90: sub r8, rsi
    r8 = t133;

    // 0x141a42d93: imul r8, r15
    r8 = v5210;

    // 0x141a42d97: sub rax, rsi
    rax = t134;

    // 0x141a42d9a: sub rax, r8
    rax = t135;

    // 0x141a42da7: add r9, rax
    r9 = t136;

    // 0x141a42dae: or rdi, r15
    rdi = v5000;

    // 0x141a42dbe: mov r14, qword ptr [rbp - 8]
    r14 = v4980;

    // 0x141a42dc2: imul rdx, r14
    rdx = t137;

    // 0x141a42dc6: sub rax, rbx
    rax = t138;

    // 0x141a42dc9: sub rax, rdx
    rax = t139;

    // 0x141a42dd6: add r10, rax
    r10 = t140;

    // 0x141a42dd9: add rdx, rbx
    rdx = t141;

    // 0x141a42de6: add rax, rdx
    rax = t142;

    // 0x141a42de9: imul r10, rdi
    r10 = v5292;

    // 0x141a42ded: add rax, r10
    rax = t143;

    // 0x141a42df8: mov r10, qword ptr [rbp - 0x88]
    r10 = v2826;

    // 0x141a42dff: mov rax, r13
    rax = v4911;

    // 0x141a42e05: add rax, rsi
    rax = t144;

    // 0x141a42e08: add rax, r8
    rax = t145;

    // 0x141a42e0b: mov rdx, rax
    rdx = v5361;

    // 0x141a42e18: add rax, rdx
    rax = t146;

    // 0x141a42e1b: add rax, r9
    rax = v5373;

    // 0x141a42e2d: mov rdx, qword ptr [rbp - 0x30]
    rdx = v3437;

    // 0x141a42e31: imul rcx, rdx
    rcx = t147;

    // 0x141a42e35: mov rsi, qword ptr [rbp - 0x28]
    rsi = v3828;

    // 0x141a42e39: or rsi, qword ptr [rbp - 0x38]
    rsi = v3652;

    // 0x141a42e47: imul rax, rdx
    rax = t148;

    // 0x141a42e55: add rdx, rax
    rdx = t149;

    // 0x141a42e58: imul rdx, rsi
    rdx = v5431;

    // 0x141a42e5c: sub rax, rdx
    rax = t150;

    // 0x141a42e69: add rsi, rax
    rsi = t151;

    // 0x141a42e6c: imul rsi, r14
    rsi = t152;

    // 0x141a42e70: sub rax, rsi
    rax = t153;

    // 0x141a42e7d: add r8, rax
    r8 = t154;

    // 0x141a42e80: imul r8, rdi
    r8 = v5475;

    // 0x141a42e84: add rcx, r10
    rcx = t155;

    // 0x141a42e87: add rcx, rdx
    rcx = t156;

    // 0x141a42e8a: add rcx, rsi
    rcx = t157;

    // 0x141a42e8d: add rcx, r8
    rcx = t158;

    // 0x141a42e9a: add rax, rcx
    rax = t159;

    // 0x141a42e9d: add rax, r11
    rax = t160;

    // 0x141a42ea7: pop rbp
    rbp = v2057;

    // 0x14038d51d: mov rax, qword ptr [r12 + 0x198]
    rax = v5322;

    // 0x14038d525: mov rbx, qword ptr [r12 + 0x1a0]
    rbx = v5381;

    // 0x14038d534: mov rsp, r12
    rsp = v4951;

    // 0x14038d537: lea rdx, [r12 + rax]
    rdx = t161;

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    zmm0 = t162;
    zmm0 = t163;
    zmm0 = t164;
    zmm0 = t165;
    zmm0 = t166;
    zmm0 = t167;
    zmm0 = t168;
    zmm0 = t169;
    zmm0 = t170;
    zmm0 = t171;
    zmm0 = t172;

    // 0x14038d54f: add rsp, rax
    rsp = t173;

    // 0x14038d56b: mov r12, rsp
    r12 = v6358;

    // 0x14038d56e: and rsp, 0xfffffffffffffff0
    rsp = t174;

    // 0x14038d572: sub rsp, 8
    rsp = t175;

    // 0x140109ed8: mov rax, qword ptr [r12]
    rax = v4943;

    // 0x140109ee6: add rcx, rax
    rcx = t176;

    // 0x140109ef7: add rdx, rax
    rdx = t177;

    // 0x140109f02: add rcx, qword ptr [r12 + 0xc0]
    rcx = t178;

    // 0x140109f14: add rax, rcx
    rax = t179;

    // 0x141a4257c: push rbp
    rsp = t180;

    // 0x141a4257d: mov rbp, rsp
    rbp = v6450;

    // 0x141a42580: sub rsp, 0x90
    rsp = t181;

    // 0x141a42587: mov rdx, qword ptr [r12 + 0x30]
    rdx = v2050;

    // 0x141a42594: mov rbx, qword ptr [r12 + 0x198]
    rbx = v6411;

    // 0x141a425a6: xor r11, rbx
    r11 = t182;

    // 0x141a425b8: seta sil
    rsi = t183;

    // 0x141a425cb: lea rdi, [rbp - 0x90]
    rdi = t184;

    // 0x141a425d2: sub rdi, rcx
    rdi = t185;

    // 0x141a425d5: mov rax, rdi
    rax = v6521;

    // 0x141a425d8: sub rax, r11
    rax = t186;

    // 0x141a425e5: add r8, rax
    r8 = t187;

    // 0x141a425e8: imul r8, rsi
    r8 = t188;

    // 0x141a425ec: add r11, rcx
    r11 = t189;

    // 0x141a425ef: add r11, r8
    r11 = t190;

    // 0x141a425fc: xor r8, rbx
    r8 = t191;

    // 0x141a42609: add rax, r8
    rax = t192;

    // 0x141a4261a: xor r14, rbx
    r14 = t193;

    // 0x141a4261d: mov r8, rdi
    r8 = v6521;

    // 0x141a42620: sub r8, r14
    r8 = t194;

    // 0x141a4262d: add r9, r8
    r9 = t195;

    // 0x141a42630: imul r9, rsi
    r9 = t196;

    // 0x141a42634: add r14, rcx
    r14 = t197;

    // 0x141a42637: add r14, r9
    r14 = t198;

    // 0x141a4264c: xor r9, rbx
    r9 = t199;

    // 0x141a4264f: sub rdi, r9
    rdi = t200;

    // 0x141a4265c: add r8, rdi
    r8 = t201;

    // 0x141a4265f: imul r8, rsi
    r8 = t202;

    // 0x141a42663: add r9, rcx
    r9 = t203;

    // 0x141a42666: add r9, r8
    r9 = t204;

    // 0x141a42677: xor rcx, rbx
    rcx = t205;

    // 0x141a42687: add rdi, rcx
    rdi = t206;

    // 0x141a42698: mov r9, rdx
    r9 = v6472;

    // 0x141a4269b: xor r9, rdi
    r9 = t207;

    // 0x141a4269e: imul r9, rdi
    r9 = t208;

    // 0x141a426a2: mov rcx, r9
    rcx = v6777;

    // 0x141a426a5: shr rcx, 0x3c
    rcx = t209;

    // 0x141a426a9: mov r8, r9
    r8 = v6777;

    // 0x141a426ac: shr r8, 0x20
    r8 = t210;

    // 0x141a426b0: shr r8, cl
    r8 = t211;

    // 0x141a426bd: mov rbx, rdx
    rbx = v6472;

    // 0x141a426c0: xor rbx, r10
    rbx = t212;

    // 0x141a426c3: imul rbx, r10
    rbx = t213;

    // 0x141a426c7: mov rcx, rbx
    rcx = v6817;

    // 0x141a426ca: shr rcx, 0x3c
    rcx = t214;

    // 0x141a426ce: mov r14, rbx
    r14 = v6817;

    // 0x141a426d1: shr r14, 0x20
    r14 = t215;

    // 0x141a426d5: shr r14, cl
    r14 = t216;

    // 0x141a426d8: xor r8, r9
    r8 = t217;

    // 0x141a426db: imul r8, rdi
    r8 = t218;

    // 0x141a426df: xor r14, rbx
    r14 = t219;

    // 0x141a426e2: imul r14, r10
    r14 = t220;

    // 0x141a426f0: mov r10, rdx
    r10 = v6472;

    // 0x141a426f3: xor r10, r9
    r10 = t221;

    // 0x141a426f6: imul r10, r9
    r10 = t222;

    // 0x141a426fa: mov rcx, r10
    rcx = v6879;

    // 0x141a426fd: shr rcx, 0x3c
    rcx = t223;

    // 0x141a42701: mov rdi, r10
    rdi = v6879;

    // 0x141a42704: shr rdi, 0x20
    rdi = t224;

    // 0x141a42708: shr rdi, cl
    rdi = t225;

    // 0x141a4270b: xor rdi, r10
    rdi = t226;

    // 0x141a4270e: imul rdi, r9
    rdi = t227;

    // 0x141a42712: xor rdi, r8
    rdi = t228;

    // 0x141a4271f: mov r10, rdx
    r10 = v6472;

    // 0x141a42722: xor r10, r9
    r10 = t229;

    // 0x141a42725: imul r10, r9
    r10 = t230;

    // 0x141a42729: mov rcx, r10
    rcx = v6937;

    // 0x141a4272c: shr rcx, 0x3c
    rcx = t231;

    // 0x141a42730: mov rbx, r10
    rbx = v6937;

    // 0x141a42733: shr rbx, 0x20
    rbx = t232;

    // 0x141a42737: shr rbx, cl
    rbx = t233;

    // 0x141a42744: xor rcx, rdi
    rcx = t234;

    // 0x141a42747: xor rbx, r10
    rbx = t235;

    // 0x141a4274a: imul rbx, r9
    rbx = t236;

    // 0x141a4274e: xor rbx, r8
    rbx = t237;

    // 0x141a4275b: xor r9, rbx
    r9 = t238;

    // 0x141a4275e: xor r14, r8
    r14 = t239;

    // 0x141a4276f: add r13, r14
    r13 = t240;

    // 0x141a42774: or r9, rcx
    r9 = t241;

    // 0x141a42777: sete bl
    rbx = t242;

    // 0x141a42784: xor rdx, r9
    rdx = t243;

    // 0x141a42787: imul rdx, r9
    rdx = t244;

    // 0x141a4278b: mov rcx, rdx
    rcx = v7055;

    // 0x141a4278e: shr rcx, 0x3c
    rcx = t245;

    // 0x141a42792: mov r10, rdx
    r10 = v7055;

    // 0x141a42795: shr r10, 0x20
    r10 = t246;

    // 0x141a42799: shr r10, cl
    r10 = t247;

    // 0x141a4279c: xor r10, rdx
    r10 = t248;

    // 0x141a4279f: imul r10, r9
    r10 = t249;

    // 0x141a427a3: xor r10, r8
    r10 = t250;

    // 0x141a427b8: sete cl
    rcx = t251;

    // 0x141a427bb: and ecx, ebx
    rcx = t252;

    // 0x141a427bd: mov rbx, rcx
    rbx = v7117;

    // 0x141a427c4: mov rdi, qword ptr [r12 + 0xf0]
    rdi = v5074;

    // 0x141a427d6: mov r10, rdi
    r10 = v7137;

    // 0x141a427d9: xor r10, r9
    r10 = t253;

    // 0x141a427dc: imul r10, r9
    r10 = t254;

    // 0x141a427e0: mov rcx, r10
    rcx = v7150;

    // 0x141a427e3: shr rcx, 0x3c
    rcx = t255;

    // 0x141a427e7: mov r8, r10
    r8 = v7150;

    // 0x141a427ea: shr r8, 0x20
    r8 = t256;

    // 0x141a427ee: shr r8, cl
    r8 = t257;

    // 0x141a427fb: mov r14, r12
    r14 = v6367;

    // 0x141a427fe: mov r12, rdi
    r12 = v7137;

    // 0x141a42801: xor r12, r15
    r12 = t258;

    // 0x141a42804: imul r12, r15
    r12 = t259;

    // 0x141a42808: mov rcx, r12
    rcx = v7192;

    // 0x141a4280b: shr rcx, 0x3c
    rcx = t260;

    // 0x141a4280f: mov rdx, r12
    rdx = v7192;

    // 0x141a42812: shr rdx, 0x20
    rdx = t261;

    // 0x141a42816: shr rdx, cl
    rdx = t262;

    // 0x141a42819: xor r8, r10
    r8 = t263;

    // 0x141a4281c: imul r8, r9
    r8 = t264;

    // 0x141a42820: xor rdx, r12
    rdx = t265;

    // 0x141a42823: imul rdx, r15
    rdx = t266;

    // 0x141a42827: xor r8, rdx
    r8 = t267;

    // 0x141a42834: xor r9, r8
    r9 = t268;

    // 0x141a42841: mov r10, rdi
    r10 = v7137;

    // 0x141a42844: xor r10, r8
    r10 = t269;

    // 0x141a42847: imul r10, r8
    r10 = t270;

    // 0x141a4284b: mov rcx, r10
    rcx = v7270;

    // 0x141a4284e: shr rcx, 0x3c
    rcx = t271;

    // 0x141a42852: mov r15, r10
    r15 = v7270;

    // 0x141a42855: shr r15, 0x20
    r15 = t272;

    // 0x141a42859: shr r15, cl
    r15 = t273;

    // 0x141a4285c: xor r15, r10
    r15 = t274;

    // 0x141a4285f: imul r15, r8
    r15 = t275;

    // 0x141a42863: xor r15, rdx
    r15 = t276;

    // 0x141a42870: xor rcx, r15
    rcx = t277;

    // 0x141a42873: imul r13, rbx
    r13 = t278;

    // 0x141a42877: mov r10, qword ptr [rbp - 0x18]
    r10 = v6476;

    // 0x141a4287b: and r10d, esi
    r10 = t279;

    // 0x141a4288c: sub r8, r13
    r8 = t280;

    // 0x141a4288f: imul r8, r10
    r8 = t281;

    // 0x141a42893: or rcx, r9
    rcx = t282;

    // 0x141a42896: sete r9b
    r9 = t283;

    // 0x141a428a4: mov rbx, rdi
    rbx = v7137;

    // 0x141a428a7: xor rbx, r15
    rbx = t284;

    // 0x141a428aa: imul rbx, r15
    rbx = t285;

    // 0x141a428ae: mov rcx, rbx
    rcx = v7385;

    // 0x141a428b1: shr rcx, 0x3c
    rcx = t286;

    // 0x141a428b5: mov r12, rbx
    r12 = v7385;

    // 0x141a428b8: shr r12, 0x20
    r12 = t287;

    // 0x141a428bc: shr r12, cl
    r12 = t288;

    // 0x141a428c3: mov rcx, qword ptr [r14]
    rcx = v6390;

    // 0x141a428ca: mov r10, qword ptr [r14 + 8]
    r10 = v5043;

    // 0x141a428ce: mov rcx, qword ptr [r14 + 0x170]
    rcx = v5138;

    // 0x141a428e3: mov rax, qword ptr [rbp - 8]
    rax = v6580;

    // 0x141a428eb: xor r12, rbx
    r12 = t289;

    // 0x141a428ee: imul r12, r15
    r12 = t290;

    // 0x141a428f2: and sil, r9b
    rsi = t291;

    // 0x141a428f5: xor r12, rdx
    r12 = t292;

    // 0x141a4290a: sete cl
    rcx = t293;

    // 0x141a4290d: movzx eax, sil
    rax = t294;

    // 0x141a42911: and ecx, eax
    rcx = t295;

    // 0x141a42913: mov r11, rcx
    r11 = v7512;

    // 0x141a42924: mov rsi, rdi
    rsi = v7137;

    // 0x141a42927: mov r14, rdi
    r14 = v7137;

    // 0x141a4292a: xor rsi, rax
    rsi = t296;

    // 0x141a4292d: imul rsi, rax
    rsi = t297;

    // 0x141a42931: mov rcx, rsi
    rcx = v7545;

    // 0x141a42934: shr rcx, 0x3c
    rcx = t298;

    // 0x141a42938: mov r9, rsi
    r9 = v7545;

    // 0x141a4293b: shr r9, 0x20
    r9 = t299;

    // 0x141a4293f: shr r9, cl
    r9 = t300;

    // 0x141a42942: xor r9, rsi
    r9 = t301;

    // 0x141a42945: imul r9, rax
    r9 = t302;

    // 0x141a42949: xor r9, rdx
    r9 = t303;

    // 0x141a4294c: add r8, r13
    r8 = t304;

    // 0x141a4294f: sub r9, r8
    r9 = t305;

    // 0x141a4295c: add rax, r9
    rax = t306;

    // 0x141a4295f: imul rax, r11
    rax = t307;

    // 0x141a42963: mov rcx, rax
    rcx = v7618;

    // 0x141a42970: mov r13, qword ptr [rbp - 0x18]
    r13 = v6476;

    // 0x141a42977: seta al
    rax = t308;

    // 0x141a4297a: add rcx, r8
    rcx = t309;

    // 0x141a4297d: mov rbx, rcx
    rbx = v7638;

    // 0x141a4298a: mov r8, r10
    r8 = v7438;

    // 0x141a4298d: xor r8, rdi
    r8 = t310;

    // 0x141a42990: imul r8, rdi
    r8 = t311;

    // 0x141a42994: mov rcx, r8
    rcx = v7659;

    // 0x141a42997: shr rcx, 0x3c
    rcx = t312;

    // 0x141a4299b: mov rsi, r8
    rsi = v7659;

    // 0x141a4299e: shr rsi, 0x20
    rsi = t313;

    // 0x141a429a2: shr rsi, cl
    rsi = t314;

    // 0x141a429af: mov r11, r10
    r11 = v7438;

    // 0x141a429b2: xor r11, r9
    r11 = t315;

    // 0x141a429b5: imul r11, r9
    r11 = t316;

    // 0x141a429b9: mov rcx, r11
    rcx = v7699;

    // 0x141a429bc: shr rcx, 0x3c
    rcx = t317;

    // 0x141a429c0: mov rdx, r11
    rdx = v7699;

    // 0x141a429c3: shr rdx, 0x20
    rdx = t318;

    // 0x141a429c7: shr rdx, cl
    rdx = t319;

    // 0x141a429ca: xor rsi, r8
    rsi = t320;

    // 0x141a429cd: imul rsi, rdi
    rsi = t321;

    // 0x141a429d1: xor rdx, r11
    rdx = t322;

    // 0x141a429d4: imul rdx, r9
    rdx = t323;

    // 0x141a429d8: xor rsi, rdx
    rsi = t324;

    // 0x141a429e5: xor rdi, rsi
    rdi = t325;

    // 0x141a429f2: mov r8, r10
    r8 = v7438;

    // 0x141a429f5: xor r8, rsi
    r8 = t326;

    // 0x141a429f8: imul r8, rsi
    r8 = t327;

    // 0x141a429fc: mov rcx, r8
    rcx = v7777;

    // 0x141a429ff: shr rcx, 0x3c
    rcx = t328;

    // 0x141a42a03: mov r9, r8
    r9 = v7777;

    // 0x141a42a06: shr r9, 0x20
    r9 = t329;

    // 0x141a42a0a: shr r9, cl
    r9 = t330;

    // 0x141a42a0d: xor r9, r8
    r9 = t331;

    // 0x141a42a10: imul r9, rsi
    r9 = t332;

    // 0x141a42a14: xor r9, rdx
    r9 = t333;

    // 0x141a42a21: xor rcx, r9
    rcx = t334;

    // 0x141a42a24: mov esi, r13d
    rsi = t335;

    // 0x141a42a27: and sil, al
    rsi = t336;

    // 0x141a42a34: sub r8, rbx
    r8 = t337;

    // 0x141a42a3b: movzx esi, sil
    rsi = t338;

    // 0x141a42a43: imul r8, rsi
    r8 = t339;

    // 0x141a42a47: mov r15, r8
    r15 = v7879;

    // 0x141a42a4a: or rcx, rdi
    rcx = t340;

    // 0x141a42a4d: sete sil
    rsi = t341;

    // 0x141a42a5b: mov r8, r10
    r8 = v7438;

    // 0x141a42a5e: xor r8, rdi
    r8 = t342;

    // 0x141a42a61: imul r8, rdi
    r8 = t343;

    // 0x141a42a65: mov rcx, r8
    rcx = v7905;

    // 0x141a42a68: shr rcx, 0x3c
    rcx = t344;

    // 0x141a42a6c: mov r9, r8
    r9 = v7905;

    // 0x141a42a6f: shr r9, 0x20
    r9 = t345;

    // 0x141a42a73: shr r9, cl
    r9 = t346;

    // 0x141a42a76: xor r9, r8
    r9 = t347;

    // 0x141a42a79: imul r9, rdi
    r9 = t348;

    // 0x141a42a7d: and sil, al
    rsi = t349;

    // 0x141a42a80: xor r9, rdx
    r9 = t350;

    // 0x141a42a92: sete cl
    rcx = t351;

    // 0x141a42a95: mov r11, rcx
    r11 = v7976;

    // 0x141a42aa2: mov rdi, r10
    rdi = v7438;

    // 0x141a42aa9: xor rdi, rax
    rdi = t352;

    // 0x141a42aac: imul rdi, rax
    rdi = t353;

    // 0x141a42ab0: mov rcx, rdi
    rcx = v8002;

    // 0x141a42ab3: shr rcx, 0x3c
    rcx = t354;

    // 0x141a42ab7: mov r8, rdi
    r8 = v8002;

    // 0x141a42aba: shr r8, 0x20
    r8 = t355;

    // 0x141a42abe: shr r8, cl
    r8 = t356;

    // 0x141a42ac1: movzx ecx, sil
    rcx = t357;

    // 0x141a42ac5: and r11d, ecx
    r11 = t358;

    // 0x141a42acc: xor r8, rdi
    r8 = t359;

    // 0x141a42acf: imul r8, rax
    r8 = t360;

    // 0x141a42ad3: xor r8, rdx
    r8 = t361;

    // 0x141a42ad6: mov rax, r8
    rax = v8065;

    // 0x141a42ad9: sub rax, rbx
    rax = t362;

    // 0x141a42adc: sub rax, r15
    rax = t363;

    // 0x141a42aed: add r9, rax
    r9 = t364;

    // 0x141a42af0: imul r9, r11
    r9 = t365;

    // 0x141a42b01: seta r12b
    r12 = t366;

    // 0x141a42b0f: mov rbx, r14
    rbx = v7536;

    // 0x141a42b12: mov rsi, r14
    rsi = v7536;

    // 0x141a42b15: xor rsi, rax
    rsi = t367;

    // 0x141a42b18: imul rsi, rax
    rsi = t368;

    // 0x141a42b1c: mov rcx, rsi
    rcx = v8140;

    // 0x141a42b1f: shr rcx, 0x3c
    rcx = t369;

    // 0x141a42b23: mov rdx, rsi
    rdx = v8140;

    // 0x141a42b26: shr rdx, 0x20
    rdx = t370;

    // 0x141a42b2a: shr rdx, cl
    rdx = t371;

    // 0x141a42b37: mov r11, qword ptr [rbp - 0x10]
    r11 = v6640;

    // 0x141a42b3f: xor rdx, rsi
    rdx = t372;

    // 0x141a42b42: imul rdx, rax
    rdx = t373;

    // 0x141a42b50: mov rsi, r14
    rsi = v7536;

    // 0x141a42b53: xor rsi, rax
    rsi = t374;

    // 0x141a42b56: imul rsi, rax
    rsi = t375;

    // 0x141a42b5a: mov rcx, rsi
    rcx = v8206;

    // 0x141a42b5d: shr rcx, 0x3c
    rcx = t376;

    // 0x141a42b61: mov r11, rsi
    r11 = v8206;

    // 0x141a42b64: shr r11, 0x20
    r11 = t377;

    // 0x141a42b68: shr r11, cl
    r11 = t378;

    // 0x141a42b6b: xor r11, rsi
    r11 = t379;

    // 0x141a42b6e: imul r11, rax
    r11 = t380;

    // 0x141a42b72: xor r11, rdx
    r11 = t381;

    // 0x141a42b7f: xor rdi, r11
    rdi = t382;

    // 0x141a42b8c: mov rsi, r14
    rsi = v7536;

    // 0x141a42b8f: xor rsi, rax
    rsi = t383;

    // 0x141a42b92: imul rsi, rax
    rsi = t384;

    // 0x141a42b96: mov rcx, rsi
    rcx = v8273;

    // 0x141a42b99: shr rcx, 0x3c
    rcx = t385;

    // 0x141a42b9d: mov r11, rsi
    r11 = v8273;

    // 0x141a42ba0: shr r11, 0x20
    r11 = t386;

    // 0x141a42ba4: shr r11, cl
    r11 = t387;

    // 0x141a42ba7: xor r11, rsi
    r11 = t388;

    // 0x141a42baa: imul r11, rax
    r11 = t389;

    // 0x141a42bae: xor r11, rdx
    r11 = t390;

    // 0x141a42bbb: xor rax, r11
    rax = t391;

    // 0x141a42bbe: mov ecx, r13d
    rcx = t392;

    // 0x141a42bc1: and cl, r12b
    rcx = t393;

    // 0x141a42bc4: mov r10d, r12d
    r10 = t394;

    // 0x141a42bc7: lea r11, [r15 + r9]
    r11 = t395;

    // 0x141a42bcb: add r11, qword ptr [rbp - 0x20]
    r11 = t396;

    // 0x141a42bd9: sub rsi, r11
    rsi = t397;

    // 0x141a42bdc: movzx ecx, cl
    rcx = t398;

    // 0x141a42be3: imul rsi, rcx
    rsi = t399;

    // 0x141a42be7: or rax, rdi
    rax = t400;

    // 0x141a42bea: sete al
    rax = t401;

    // 0x141a42bf7: mov r13, r14
    r13 = v7536;

    // 0x141a42bfa: xor r13, rdi
    r13 = t402;

    // 0x141a42bfd: imul r13, rdi
    r13 = t403;

    // 0x141a42c01: mov rcx, r13
    rcx = v8401;

    // 0x141a42c04: shr rcx, 0x3c
    rcx = t404;

    // 0x141a42c08: mov r14, r13
    r14 = v8401;

    // 0x141a42c0b: shr r14, 0x20
    r14 = t405;

    // 0x141a42c0f: shr r14, cl
    r14 = t406;

    // 0x141a42c1c: mov r12, qword ptr [rbp - 0x78]
    r12 = v6709;

    // 0x141a42c20: mov r15, qword ptr [rbp - 0x70]
    r15 = v6747;

    // 0x141a42c28: xor r14, r13
    r14 = t407;

    // 0x141a42c2b: imul r14, rdi
    r14 = t408;

    // 0x141a42c2f: and al, r10b
    rax = t409;

    // 0x141a42c32: xor r14, rdx
    r14 = t410;

    // 0x141a42c44: sete dil
    rdi = t411;

    // 0x141a42c48: movzx eax, al
    rax = t412;

    // 0x141a42c4b: and edi, eax
    rdi = t413;

    // 0x141a42c57: mov r13, rbx
    r13 = v8129;

    // 0x141a42c5a: xor r13, r14
    r13 = t414;

    // 0x141a42c5d: imul r13, r14
    r13 = t415;

    // 0x141a42c61: mov rcx, r13
    rcx = v8514;

    // 0x141a42c64: shr rcx, 0x3c
    rcx = t416;

    // 0x141a42c68: mov rax, r13
    rax = v8514;

    // 0x141a42c6b: shr rax, 0x20
    rax = t417;

    // 0x141a42c6f: shr rax, cl
    rax = t418;

    // 0x141a42c72: xor rax, r13
    rax = t419;

    // 0x141a42c75: imul rax, r14
    rax = t420;

    // 0x141a42c79: xor rax, rdx
    rax = t421;

    // 0x141a42c7c: mov rcx, rax
    rcx = v8554;

    // 0x141a42c7f: sub rcx, qword ptr [rbp - 0x20]
    rcx = t422;

    // 0x141a42c83: sub rcx, qword ptr [rbp - 0x40]
    rcx = t423;

    // 0x141a42c87: sub rcx, r9
    rcx = t424;

    // 0x141a42c8a: sub rcx, rsi
    rcx = t425;

    // 0x141a42c97: add rdx, rcx
    rdx = t426;

    // 0x141a42c9a: mov r13, qword ptr [rbp - 0x58]
    r13 = v7425;

    // 0x141a42c9e: add r11, r13
    r11 = t427;

    // 0x141a42ca1: add r11, rsi
    r11 = t428;

    // 0x141a42ca4: imul rdx, rdi
    rdx = t429;

    // 0x141a42cb2: add r11, rcx
    r11 = t430;

    // 0x141a42cb5: add r11, rdx
    r11 = t431;

    // 0x141a42cb8: mov r12, qword ptr [rbp - 0x60]
    r12 = v7181;

    // 0x141a42cc0: mov r9, qword ptr [rbp - 0x68]
    r9 = v7440;

    // 0x141a42cc4: mov r10, qword ptr [rbp - 0x48]
    r10 = v7438;

    // 0x141a42cc8: sub r10, r9
    r10 = t432;

    // 0x141a42ccb: mov rsi, qword ptr [rbp - 8]
    rsi = v7866;

    // 0x141a42ccf: mov r14, qword ptr [rbp - 0x50]
    r14 = v8036;

    // 0x141a42cd3: or rsi, r14
    rsi = t433;

    // 0x141a42cda: mov rdx, qword ptr [rbp - 0x38]
    rdx = v7333;

    // 0x141a42cde: mov r15, qword ptr [rbp - 0x10]
    r15 = v8364;

    // 0x141a42ce2: or rdx, r15
    rdx = t434;

    // 0x141a42ce5: or rdx, qword ptr [rbp - 0x30]
    rdx = t435;

    // 0x141a42ce9: or rdx, rdi
    rdx = t436;

    // 0x141a42cec: or rdx, rsi
    rdx = t437;

    // 0x141a42cef: or rdx, qword ptr [rbp - 0x28]
    rdx = t438;

    // 0x141a42cf3: mov rsi, r10
    rsi = v8662;

    // 0x141a42cf6: imul rsi, rdx
    rsi = t439;

    // 0x141a42cfa: add rsi, r9
    rsi = t440;

    // 0x141a42d02: sub rbx, r9
    rbx = t441;

    // 0x141a42d05: imul rbx, rdx
    rbx = t442;

    // 0x141a42d09: add rbx, r9
    rbx = t443;

    // 0x141a42d1e: mov r10, qword ptr [rbp - 0x18]
    r10 = v6476;

    // 0x141a42d22: xor rsi, r10
    rsi = t444;

    // 0x141a42d25: sub r9, rsi
    r9 = t445;

    // 0x141a42d28: mov rbx, r9
    rbx = v8798;

    // 0x141a42d35: add r9, rbx
    r9 = t446;

    // 0x141a42d38: imul r9, rdx
    r9 = t447;

    // 0x141a42d46: add rdx, rsi
    rdx = t448;

    // 0x141a42d49: add rdx, r9
    rdx = t449;

    // 0x141a42d5e: xor rsi, r10
    rsi = t450;

    // 0x141a42d61: mov rbx, qword ptr [rbp - 0x80]
    rbx = v7002;

    // 0x141a42d65: add rbx, r13
    rbx = t451;

    // 0x141a42d68: sub rsi, rbx
    rsi = t452;

    // 0x141a42d75: add rdx, rsi
    rdx = t453;

    // 0x141a42d82: add rsi, r8
    rsi = t454;

    // 0x141a42d85: imul rsi, r14
    rsi = t455;

    // 0x141a42d90: sub r8, rsi
    r8 = t456;

    // 0x141a42d93: imul r8, r15
    r8 = t457;

    // 0x141a42d97: sub rax, rsi
    rax = t458;

    // 0x141a42d9a: sub rax, r8
    rax = t459;

    // 0x141a42da7: add r9, rax
    r9 = t460;

    // 0x141a42daa: imul r9, rdi
    r9 = t461;

    // 0x141a42dae: or rdi, r15
    rdi = t462;

    // 0x141a42dbb: xor rax, r10
    rax = t463;

    // 0x141a42dbe: mov r14, qword ptr [rbp - 8]
    r14 = v8674;

    // 0x141a42dc2: imul rdx, r14
    rdx = t464;

    // 0x141a42dc6: sub rax, rbx
    rax = t465;

    // 0x141a42dc9: sub rax, rdx
    rax = t466;

    // 0x141a42dd6: add r10, rax
    r10 = t467;

    // 0x141a42dd9: add rdx, rbx
    rdx = t468;

    // 0x141a42de6: add rax, rdx
    rax = t469;

    // 0x141a42de9: imul r10, rdi
    r10 = t470;

    // 0x141a42ded: add rax, r10
    rax = t471;

    // 0x141a42df8: mov r10, qword ptr [rbp - 0x88]
    r10 = v6506;

    // 0x141a42dff: mov rax, r13
    rax = v8605;

    // 0x141a42e02: add rax, r10
    rax = t472;

    // 0x141a42e05: add rax, rsi
    rax = t473;

    // 0x141a42e08: add rax, r8
    rax = t474;

    // 0x141a42e0b: mov rdx, rax
    rdx = v9055;

    // 0x141a42e18: add rax, rdx
    rax = t475;

    // 0x141a42e1b: add rax, r9
    rax = t476;

    // 0x141a42e2d: mov rdx, qword ptr [rbp - 0x30]
    rdx = v7117;

    // 0x141a42e31: imul rcx, rdx
    rcx = t477;

    // 0x141a42e35: mov rsi, qword ptr [rbp - 0x28]
    rsi = v7512;

    // 0x141a42e39: or rsi, qword ptr [rbp - 0x38]
    rsi = t478;

    // 0x141a42e47: imul rax, rdx
    rax = t479;

    // 0x141a42e55: add rdx, rax
    rdx = t480;

    // 0x141a42e58: imul rdx, rsi
    rdx = t481;

    // 0x141a42e5c: sub rax, rdx
    rax = t482;

    // 0x141a42e69: add rsi, rax
    rsi = t483;

    // 0x141a42e6c: imul rsi, r14
    rsi = t484;

    // 0x141a42e70: sub rax, rsi
    rax = t485;

    // 0x141a42e7d: add r8, rax
    r8 = t486;

    // 0x141a42e80: imul r8, rdi
    r8 = t487;

    // 0x141a42e84: add rcx, r10
    rcx = t488;

    // 0x141a42e87: add rcx, rdx
    rcx = t489;

    // 0x141a42e8a: add rcx, rsi
    rcx = t490;

    // 0x141a42e8d: add rcx, r8
    rcx = t491;

    // 0x141a42e9a: add rax, rcx
    rax = t492;

    // 0x141a42e9d: add rax, r11
    rax = t493;

    // 0x141a42ea0: add rsp, 0x90
    rsp = t494;

    // 0x141a42ea7: pop rbp
    rbp = v5545;
    rsp = t495;

    // 0x14047c9f6: mov rsp, r12
    rsp = v8645;

    // 0x14047c9f9: call 0x14038d18e
    rsp = t496;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8737;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v2050;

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
    r9 = v2051;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8768;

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
    rdx = v8832;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14038d273: ret
    rsp = t497;

    // 0x14047c9fe: lea rsp, [rsp + 0x1c0]
    rsp = t498;

    // 0x14047ca06: ret
    rsp = t499;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t500;
    *(uint8_t*)0x7fff001fee4e = t501;
    *(uint8_t*)0x7fff001fee4d = t502;
    *(uint8_t*)0x7fff001fee4c = t503;
    *(uint8_t*)0x7fff001fee4b = t504;
    *(uint8_t*)0x7fff001fee4a = t505;
    *(uint8_t*)0x7fff001fee49 = t506;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d068: movups xmmword ptr [rsp + 0x18], xmm2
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
    *(uint128_t*)0x7fff001fee60 = 0x0;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t507;
    *(uint8_t*)0x7fff001fee76 = t508;
    *(uint8_t*)0x7fff001fee75 = t509;
    *(uint8_t*)0x7fff001fee74 = t510;
    *(uint8_t*)0x7fff001fee73 = t511;
    *(uint8_t*)0x7fff001fee72 = t512;
    *(uint8_t*)0x7fff001fee71 = t513;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d07e: mov qword ptr [rsp + 0x50], r12
    *(uint64_t*)0x7fff001fee88 = 0x600000000400;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t514;
    *(uint8_t*)0x7fff001fee96 = t515;
    *(uint8_t*)0x7fff001fee95 = t516;
    *(uint8_t*)0x7fff001fee94 = t517;
    *(uint8_t*)0x7fff001fee93 = t518;
    *(uint8_t*)0x7fff001fee92 = t519;
    *(uint8_t*)0x7fff001fee91 = t520;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t521;
    *(uint8_t*)0x7fff001feece = t522;
    *(uint8_t*)0x7fff001feecd = t523;
    *(uint8_t*)0x7fff001feecc = t524;
    *(uint8_t*)0x7fff001feecb = t525;
    *(uint8_t*)0x7fff001feeca = t526;
    *(uint8_t*)0x7fff001feec9 = t527;
    *(uint64_t*)0x7fff001feec8 = v2058;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint64_t*)0x7fff001feed0 = v2267;

    // 0x14038d0b8: push rax
    *(uint64_t*)0x7fff001fee30 = v2281;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint64_t*)0x7fff001feee8 = v2315;

    // 0x14038d0ca: movups xmmword ptr [rsp + 0xb8], xmm7
    *(uint128_t*)0x7fff001feef0 = 0x0;

    // 0x14038d171: push rax
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t528;
    *(uint8_t*)0x7fff001fee26 = t529;
    *(uint8_t*)0x7fff001fee25 = t530;
    *(uint8_t*)0x7fff001fee24 = t531;
    *(uint8_t*)0x7fff001fee23 = t532;
    *(uint8_t*)0x7fff001fee22 = t533;
    *(uint8_t*)0x7fff001fee21 = t534;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t535;
    *(uint8_t*)0x7fff001fef2e = t536;
    *(uint8_t*)0x7fff001fef2d = t537;
    *(uint8_t*)0x7fff001fef2c = t538;
    *(uint8_t*)0x7fff001fef2b = t539;
    *(uint8_t*)0x7fff001fef2a = t540;
    *(uint8_t*)0x7fff001fef29 = t541;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t542;
    *(uint8_t*)0x7fff001fef3e = t543;
    *(uint8_t*)0x7fff001fef3d = t544;
    *(uint8_t*)0x7fff001fef3c = t545;
    *(uint8_t*)0x7fff001fef3b = t546;
    *(uint8_t*)0x7fff001fef3a = t547;
    *(uint8_t*)0x7fff001fef39 = t548;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t549;
    *(uint8_t*)0x7fff001fef46 = t550;
    *(uint8_t*)0x7fff001fef45 = t551;
    *(uint8_t*)0x7fff001fef44 = t552;
    *(uint8_t*)0x7fff001fef43 = t553;
    *(uint8_t*)0x7fff001fef42 = t554;
    *(uint8_t*)0x7fff001fef41 = t555;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d108: mov qword ptr [rsp + 0x110], r11
    *(uint64_t*)0x7fff001fef48 = 0x0;

    // 0x14038d110: movups xmmword ptr [rsp + 0x118], xmm11
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t556;
    *(uint8_t*)0x7fff001fef66 = t557;
    *(uint8_t*)0x7fff001fef65 = t558;
    *(uint8_t*)0x7fff001fef64 = t559;
    *(uint8_t*)0x7fff001fef63 = t560;
    *(uint8_t*)0x7fff001fef62 = t561;
    *(uint8_t*)0x7fff001fef61 = t562;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d129: movups xmmword ptr [rsp + 0x138], xmm4
    *(uint128_t*)0x7fff001fef70 = 0x0;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t563;
    *(uint8_t*)0x7fff001fef96 = t564;
    *(uint8_t*)0x7fff001fef95 = t565;
    *(uint8_t*)0x7fff001fef94 = t566;
    *(uint8_t*)0x7fff001fef93 = t567;
    *(uint8_t*)0x7fff001fef92 = t568;
    *(uint8_t*)0x7fff001fef91 = t569;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t570;
    *(uint8_t*)0x7fff001fef9e = t571;
    *(uint8_t*)0x7fff001fef9d = t572;
    *(uint8_t*)0x7fff001fef9c = t573;
    *(uint8_t*)0x7fff001fef9b = t574;
    *(uint8_t*)0x7fff001fef9a = t575;
    *(uint8_t*)0x7fff001fef99 = t576;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t577;
    *(uint8_t*)0x7fff001fefb6 = t578;
    *(uint8_t*)0x7fff001fefb5 = t579;
    *(uint8_t*)0x7fff001fefb4 = t580;
    *(uint8_t*)0x7fff001fefb3 = t581;
    *(uint8_t*)0x7fff001fefb2 = t582;
    *(uint8_t*)0x7fff001fefb1 = t583;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x1404145dc: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1421c0b39: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1421c0b4a: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141a4257c: push rbp
    *(uint8_t*)0x7fff001fee37 = t556;
    *(uint8_t*)0x7fff001fee36 = t557;
    *(uint8_t*)0x7fff001fee35 = t558;
    *(uint8_t*)0x7fff001fee34 = t559;
    *(uint8_t*)0x7fff001fee33 = t560;
    *(uint8_t*)0x7fff001fee32 = t561;
    *(uint8_t*)0x7fff001fee31 = t562;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141a425b5: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xbe28bcaa32f28580;

    // 0x141a425c4: mov qword ptr [rbp - 0x88], r10
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x1;
    *(uint8_t*)0x7fff001fedab = 0x40;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x3d;
    *(uint64_t*)0x7fff001feda8 = v2826;

    // 0x141a4260c: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v2900;

    // 0x141a4263a: mov qword ptr [rbp - 0x10], r14
    *(uint64_t*)0x7fff001fee20 = v2960;

    // 0x141a42648: mov qword ptr [rbp - 0x18], rbx
    *(uint64_t*)0x7fff001fee18 = v2796;

    // 0x141a42669: mov qword ptr [rbp - 0x78], r9
    *(uint8_t*)0x7fff001fedbf = 0x5d;
    *(uint8_t*)0x7fff001fedbe = 0x25;
    *(uint8_t*)0x7fff001fedbd = 0x78;
    *(uint8_t*)0x7fff001fedbc = 0x86;
    *(uint8_t*)0x7fff001fedbb = 0xc2;
    *(uint8_t*)0x7fff001fedba = 0xb7;
    *(uint8_t*)0x7fff001fedb9 = 0x2a;
    *(uint64_t*)0x7fff001fedb8 = v3029;

    // 0x141a4268a: mov qword ptr [rbp - 0x70], rdi
    *(uint8_t*)0x7fff001fedc7 = 0x6e;
    *(uint8_t*)0x7fff001fedc6 = 0xe8;
    *(uint8_t*)0x7fff001fedc5 = 0x64;
    *(uint8_t*)0x7fff001fedc4 = 0x48;
    *(uint8_t*)0x7fff001fedc3 = 0xac;
    *(uint8_t*)0x7fff001fedc2 = 0x40;
    *(uint8_t*)0x7fff001fedc1 = 0xf7;
    *(uint64_t*)0x7fff001fedc0 = v3067;

    // 0x141a42761: mov qword ptr [rbp - 0x80], r14
    *(uint8_t*)0x7fff001fedb7 = t584;
    *(uint8_t*)0x7fff001fedb6 = t585;
    *(uint8_t*)0x7fff001fedb5 = t586;
    *(uint8_t*)0x7fff001fedb4 = t587;
    *(uint8_t*)0x7fff001fedb3 = t588;
    *(uint8_t*)0x7fff001fedb2 = t589;
    *(uint8_t*)0x7fff001fedb1 = t590;
    *(uint64_t*)0x7fff001fedb0 = v3322;

    // 0x141a427b0: cmp r10, rcx
    *(bytes<0>*)<sym> = t591;

    // 0x141a427bb: and ecx, ebx
    *(bytes<0>*)<sym> = t592;

    // 0x141a427c0: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t593;
    *(uint8_t*)0x7fff001fee06 = t594;
    *(uint8_t*)0x7fff001fee05 = t595;
    *(uint8_t*)0x7fff001fee04 = t596;
    *(uint8_t*)0x7fff001fee03 = t597;
    *(uint8_t*)0x7fff001fee02 = t598;
    *(uint8_t*)0x7fff001fee01 = t599;
    *(uint64_t*)0x7fff001fee00 = v3437;

    // 0x141a4287e: mov qword ptr [rbp - 0x38], r10
    *(uint64_t*)0x7fff001fedf8 = v3652;

    // 0x141a428bf: mov qword ptr [rbp - 0x60], r14
    *(uint64_t*)0x7fff001fedd0 = v3501;

    // 0x141a428c6: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v3744;

    // 0x141a428d5: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t600;
    *(uint8_t*)0x7fff001fedce = t601;
    *(uint8_t*)0x7fff001fedcd = t602;
    *(uint8_t*)0x7fff001fedcc = t603;
    *(uint8_t*)0x7fff001fedcb = t604;
    *(uint8_t*)0x7fff001fedca = t605;
    *(uint8_t*)0x7fff001fedc9 = t606;
    *(uint64_t*)0x7fff001fedc8 = v3759;

    // 0x141a428e7: mov qword ptr [rcx + r11], rax
    *(uint64_t*)0x7fff001feda0 = v3774;

    // 0x141a42902: cmp r12, rax
    *(bytes<0>*)<sym> = 0xe96e33e71b1925a2;

    // 0x141a42916: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v3828;

    // 0x141a42974: cmp r13, rax
    *(bytes<0>*)<sym> = 0x7e29f48bdbf30124;

    // 0x141a42a37: mov qword ptr [rbp - 0x20], rbx
    *(uint8_t*)0x7fff001fee17 = t607;
    *(uint8_t*)0x7fff001fee16 = t608;
    *(uint8_t*)0x7fff001fee15 = t609;
    *(uint8_t*)0x7fff001fee14 = t610;
    *(uint8_t*)0x7fff001fee13 = t611;
    *(uint8_t*)0x7fff001fee12 = t612;
    *(uint8_t*)0x7fff001fee11 = t613;
    *(uint64_t*)0x7fff001fee10 = v3962;

    // 0x141a42a3f: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fee28 = v4179;

    // 0x141a42a8f: cmp r9, rax
    *(bytes<0>*)<sym> = t614;

    // 0x141a42aa5: mov qword ptr [rbp - 0x48], r10
    *(uint8_t*)0x7fff001fedef = t615;
    *(uint8_t*)0x7fff001fedee = t616;
    *(uint8_t*)0x7fff001feded = t617;
    *(uint8_t*)0x7fff001fedec = t618;
    *(uint8_t*)0x7fff001fedeb = t619;
    *(uint8_t*)0x7fff001fedea = t620;
    *(uint8_t*)0x7fff001fede9 = t621;
    *(uint64_t*)0x7fff001fede8 = v3757;

    // 0x141a42ac1: movzx ecx, sil
    *(bytes<0>*)<sym> = t622;
    *(bytes<0>*)<sym> = t623;

    // 0x141a42ac5: and r11d, ecx
    *(bytes<0>*)<sym> = t624;

    // 0x141a42ac8: mov qword ptr [rbp - 0x50], r11
    *(uint8_t*)0x7fff001fede7 = t625;
    *(uint8_t*)0x7fff001fede6 = t626;
    *(uint8_t*)0x7fff001fede5 = t627;
    *(uint8_t*)0x7fff001fede4 = t628;
    *(uint8_t*)0x7fff001fede3 = t629;
    *(uint8_t*)0x7fff001fede2 = t630;
    *(uint8_t*)0x7fff001fede1 = t631;
    *(uint64_t*)0x7fff001fede0 = v4349;

    // 0x141a42adf: mov qword ptr [rbp - 0x40], r15
    *(uint8_t*)0x7fff001fedf7 = t632;
    *(uint8_t*)0x7fff001fedf6 = t633;
    *(uint8_t*)0x7fff001fedf5 = t634;
    *(uint8_t*)0x7fff001fedf4 = t635;
    *(uint8_t*)0x7fff001fedf3 = t636;
    *(uint8_t*)0x7fff001fedf2 = t637;
    *(uint8_t*)0x7fff001fedf1 = t638;
    *(uint64_t*)0x7fff001fedf0 = v4196;

    // 0x141a42afe: cmp r13, rax
    *(bytes<0>*)<sym> = 0xf7ae0d724cb038a;

    // 0x141a42b3b: mov qword ptr [rcx + r11], r10
    *(uint8_t*)0x7fff001feda7 = t615;
    *(uint8_t*)0x7fff001feda6 = t616;
    *(uint8_t*)0x7fff001feda5 = t617;
    *(uint8_t*)0x7fff001feda4 = t618;
    *(uint8_t*)0x7fff001feda3 = t619;
    *(uint8_t*)0x7fff001feda2 = t620;
    *(uint8_t*)0x7fff001feda1 = t621;
    *(uint64_t*)0x7fff001feda0 = v3757;

    // 0x141a42bdf: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v4673;

    // 0x141a42c24: mov qword ptr [rcx + r12], r15
    *(uint8_t*)0x7fff001feda7 = 0x6e;
    *(uint8_t*)0x7fff001feda6 = 0xe8;
    *(uint8_t*)0x7fff001feda5 = 0x64;
    *(uint8_t*)0x7fff001feda4 = 0x48;
    *(uint8_t*)0x7fff001feda3 = 0xac;
    *(uint8_t*)0x7fff001feda2 = 0x40;
    *(uint8_t*)0x7fff001feda1 = 0xf7;
    *(uint64_t*)0x7fff001feda0 = v4743;

    // 0x141a42c41: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x7af067017873221;

    // 0x141a42cbc: mov qword ptr [r12], r11
    *(uint8_t*)0x7fff001fee47 = t639;
    *(uint8_t*)0x7fff001fee46 = t640;
    *(uint8_t*)0x7fff001fee45 = t641;
    *(uint8_t*)0x7fff001fee44 = t642;
    *(uint8_t*)0x7fff001fee43 = t643;
    *(uint8_t*)0x7fff001fee42 = t644;
    *(uint8_t*)0x7fff001fee41 = t645;
    *(uint64_t*)0x7fff001fee40 = v4943;

    // 0x141a42cd6: mov qword ptr [rbp - 8], rsi
    *(uint8_t*)0x7fff001fee2f = t646;
    *(uint8_t*)0x7fff001fee2e = t647;
    *(uint8_t*)0x7fff001fee2d = t648;
    *(uint8_t*)0x7fff001fee2c = t649;
    *(uint8_t*)0x7fff001fee2b = t650;
    *(uint8_t*)0x7fff001fee2a = t651;
    *(uint8_t*)0x7fff001fee29 = t652;
    *(uint64_t*)0x7fff001fee28 = v4980;

    // 0x141a42cfd: mov qword ptr [r12 + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t653;
    *(uint8_t*)0x7fff001fee4e = t654;
    *(uint8_t*)0x7fff001fee4d = t655;
    *(uint8_t*)0x7fff001fee4c = t656;
    *(uint8_t*)0x7fff001fee4b = t657;
    *(uint8_t*)0x7fff001fee4a = t658;
    *(uint8_t*)0x7fff001fee49 = t659;
    *(uint64_t*)0x7fff001fee48 = v5043;

    // 0x141a42d0c: mov qword ptr [r12 + 0xf0], rbx
    *(uint8_t*)0x7fff001fef37 = t660;
    *(uint8_t*)0x7fff001fef36 = t661;
    *(uint8_t*)0x7fff001fef35 = t662;
    *(uint8_t*)0x7fff001fef34 = t663;
    *(uint8_t*)0x7fff001fef33 = t664;
    *(uint8_t*)0x7fff001fef32 = t665;
    *(uint8_t*)0x7fff001fef31 = t666;
    *(uint64_t*)0x7fff001fef30 = v5074;

    // 0x141a42d4c: mov qword ptr [r12 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t667;
    *(uint8_t*)0x7fff001fefb6 = t668;
    *(uint8_t*)0x7fff001fefb5 = t669;
    *(uint8_t*)0x7fff001fefb4 = t670;
    *(uint8_t*)0x7fff001fefb3 = t671;
    *(uint8_t*)0x7fff001fefb2 = t672;
    *(uint8_t*)0x7fff001fefb1 = t673;
    *(uint64_t*)0x7fff001fefb0 = v5138;

    // 0x141a42df0: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t674;
    *(uint8_t*)0x7fff001fefde = t675;
    *(uint8_t*)0x7fff001fefdd = t676;
    *(uint8_t*)0x7fff001fefdc = t677;
    *(uint8_t*)0x7fff001fefdb = t678;
    *(uint8_t*)0x7fff001fefda = t679;
    *(uint8_t*)0x7fff001fefd9 = t680;
    *(uint64_t*)0x7fff001fefd8 = v5322;

    // 0x141a42e1e: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t681;
    *(uint8_t*)0x7fff001fefe6 = t682;
    *(uint8_t*)0x7fff001fefe5 = t683;
    *(uint8_t*)0x7fff001fefe4 = t684;
    *(uint8_t*)0x7fff001fefe3 = t685;
    *(uint8_t*)0x7fff001fefe2 = t686;
    *(uint8_t*)0x7fff001fefe1 = t687;
    *(uint64_t*)0x7fff001fefe0 = v5381;

    // 0x14038d53b: test rax, rax
    *(bytes<0>*)<sym> = v5549;

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t688;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff017 = v5331;
    *(uint8_t*)0x7fff001ff016 = v5332;
    *(uint8_t*)0x7fff001ff015 = v5333;
    *(uint8_t*)0x7fff001ff014 = v5334;
    *(uint8_t*)0x7fff001ff013 = v5335;
    *(uint8_t*)0x7fff001ff012 = v5336;
    *(uint8_t*)0x7fff001ff011 = v5337;
    *(uint8_t*)0x7fff001ff00f = v2655;
    *(uint8_t*)0x7fff001ff00e = v2656;
    *(uint8_t*)0x7fff001ff00d = v2657;
    *(uint8_t*)0x7fff001ff00c = v2658;
    *(uint8_t*)0x7fff001ff00b = v2659;
    *(uint8_t*)0x7fff001ff00a = v2660;
    *(uint8_t*)0x7fff001ff009 = v2661;
    *(uint128_t*)0x7fff001ff008 = v5575;
    *(uint8_t*)0x7fff001ff007 = 0x0;
    *(uint8_t*)0x7fff001ff006 = 0x0;
    *(uint8_t*)0x7fff001ff005 = 0x0;
    *(uint8_t*)0x7fff001ff004 = 0x0;
    *(uint8_t*)0x7fff001ff003 = 0x0;
    *(uint8_t*)0x7fff001ff002 = 0x0;
    *(uint8_t*)0x7fff001ff001 = 0x0;
    *(uint8_t*)0x7fff001ff000 = 0x0;
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x0;
    *(uint8_t*)0x7fff001feffb = 0x0;
    *(uint8_t*)0x7fff001feffa = 0x0;
    *(uint8_t*)0x7fff001feff9 = 0x0;
    *(uint128_t*)0x7fff001feff8 = 0x0;

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t689;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feff7 = v2644;
    *(uint8_t*)0x7fff001feff6 = v2645;
    *(uint8_t*)0x7fff001feff5 = v2646;
    *(uint8_t*)0x7fff001feff4 = v2647;
    *(uint8_t*)0x7fff001feff3 = v2648;
    *(uint8_t*)0x7fff001feff2 = v2649;
    *(uint8_t*)0x7fff001feff1 = v2650;
    *(uint8_t*)0x7fff001feff0 = v2651;
    *(uint8_t*)0x7fff001fefef = v5147;
    *(uint8_t*)0x7fff001fefee = v5148;
    *(uint8_t*)0x7fff001fefed = v5149;
    *(uint8_t*)0x7fff001fefec = v5150;
    *(uint8_t*)0x7fff001fefeb = v5151;
    *(uint8_t*)0x7fff001fefea = v5152;
    *(uint8_t*)0x7fff001fefe9 = v5153;
    *(uint128_t*)0x7fff001fefe8 = v5636;
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x0;
    *(uint8_t*)0x7fff001fefe4 = 0x0;
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x0;
    *(uint8_t*)0x7fff001fefe1 = 0x0;
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x0;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x0;
    *(uint128_t*)0x7fff001fefd8 = 0x0;

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t690;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefd7 = v2595;
    *(uint8_t*)0x7fff001fefd6 = v2596;
    *(uint8_t*)0x7fff001fefd5 = v2597;
    *(uint8_t*)0x7fff001fefd4 = v2598;
    *(uint8_t*)0x7fff001fefd3 = v2599;
    *(uint8_t*)0x7fff001fefd2 = v2600;
    *(uint8_t*)0x7fff001fefd1 = v2601;
    *(uint8_t*)0x7fff001fefd0 = v2602;
    *(uint8_t*)0x7fff001fefcf = v2584;
    *(uint8_t*)0x7fff001fefce = v2585;
    *(uint8_t*)0x7fff001fefcd = v2586;
    *(uint8_t*)0x7fff001fefcc = v2587;
    *(uint8_t*)0x7fff001fefcb = v2588;
    *(uint8_t*)0x7fff001fefca = v2589;
    *(uint8_t*)0x7fff001fefc9 = v2590;
    *(uint128_t*)0x7fff001fefc8 = v5697;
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

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t691;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefa7 = v2535;
    *(uint8_t*)0x7fff001fefa6 = v2536;
    *(uint8_t*)0x7fff001fefa5 = v2537;
    *(uint8_t*)0x7fff001fefa4 = v2538;
    *(uint8_t*)0x7fff001fefa3 = v2539;
    *(uint8_t*)0x7fff001fefa2 = v2540;
    *(uint8_t*)0x7fff001fefa1 = v2541;
    *(uint8_t*)0x7fff001fef9f = v2524;
    *(uint8_t*)0x7fff001fef9e = v2525;
    *(uint8_t*)0x7fff001fef9d = v2526;
    *(uint8_t*)0x7fff001fef9c = v2527;
    *(uint8_t*)0x7fff001fef9b = v2528;
    *(uint8_t*)0x7fff001fef9a = v2529;
    *(uint8_t*)0x7fff001fef99 = v2530;
    *(uint128_t*)0x7fff001fef98 = v5788;
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x0;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x0;
    *(uint8_t*)0x7fff001fef89 = 0x0;
    *(uint128_t*)0x7fff001fef88 = 0x0;

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t692;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef87 = v2494;
    *(uint8_t*)0x7fff001fef86 = v2495;
    *(uint8_t*)0x7fff001fef85 = v2496;
    *(uint8_t*)0x7fff001fef84 = v2497;
    *(uint8_t*)0x7fff001fef83 = v2498;
    *(uint8_t*)0x7fff001fef82 = v2499;
    *(uint8_t*)0x7fff001fef81 = v2500;
    *(uint8_t*)0x7fff001fef7f = v2483;
    *(uint8_t*)0x7fff001fef7e = v2484;
    *(uint8_t*)0x7fff001fef7d = v2485;
    *(uint8_t*)0x7fff001fef7c = v2486;
    *(uint8_t*)0x7fff001fef7b = v2487;
    *(uint8_t*)0x7fff001fef7a = v2488;
    *(uint8_t*)0x7fff001fef79 = v2489;
    *(uint128_t*)0x7fff001fef78 = v5849;

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t693;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef77 = v2472;
    *(uint8_t*)0x7fff001fef76 = v2473;
    *(uint8_t*)0x7fff001fef75 = v2474;
    *(uint8_t*)0x7fff001fef74 = v2475;
    *(uint8_t*)0x7fff001fef73 = v2476;
    *(uint8_t*)0x7fff001fef72 = v2477;
    *(uint8_t*)0x7fff001fef71 = v2478;
    *(uint8_t*)0x7fff001fef6f = v5083;
    *(uint8_t*)0x7fff001fef6e = v5084;
    *(uint8_t*)0x7fff001fef6d = v5085;
    *(uint8_t*)0x7fff001fef6c = v5086;
    *(uint8_t*)0x7fff001fef6b = v5087;
    *(uint8_t*)0x7fff001fef6a = v5088;
    *(uint8_t*)0x7fff001fef69 = v5089;
    *(uint128_t*)0x7fff001fef68 = v5880;

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t694;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef67 = v2450;
    *(uint8_t*)0x7fff001fef66 = v2451;
    *(uint8_t*)0x7fff001fef65 = v2452;
    *(uint8_t*)0x7fff001fef64 = v2453;
    *(uint8_t*)0x7fff001fef63 = v2454;
    *(uint8_t*)0x7fff001fef62 = v2455;
    *(uint8_t*)0x7fff001fef61 = v2456;
    *(uint8_t*)0x7fff001fef5f = v2431;
    *(uint8_t*)0x7fff001fef5e = v2432;
    *(uint8_t*)0x7fff001fef5d = v2433;
    *(uint8_t*)0x7fff001fef5c = v2434;
    *(uint8_t*)0x7fff001fef5b = v2435;
    *(uint8_t*)0x7fff001fef5a = v2436;
    *(uint8_t*)0x7fff001fef59 = v2437;
    *(uint128_t*)0x7fff001fef58 = v5911;
    *(uint8_t*)0x7fff001fef57 = 0x0;
    *(uint8_t*)0x7fff001fef56 = 0x0;
    *(uint8_t*)0x7fff001fef55 = 0x0;
    *(uint8_t*)0x7fff001fef54 = 0x0;
    *(uint8_t*)0x7fff001fef53 = 0x0;
    *(uint8_t*)0x7fff001fef52 = 0x0;
    *(uint8_t*)0x7fff001fef51 = 0x0;
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint128_t*)0x7fff001fef48 = 0x0;
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x0;
    *(uint8_t*)0x7fff001fef44 = 0x0;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x0;
    *(uint8_t*)0x7fff001fef41 = 0x0;
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x1;
    *(uint8_t*)0x7fff001fef3b = 0x40;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x3d;
    *(uint128_t*)0x7fff001fef38 = 0x140003dc3;
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint128_t*)0x7fff001fef28 = 0x0;
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x7f;
    *(uint8_t*)0x7fff001fef24 = 0xff;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x1f;
    *(uint8_t*)0x7fff001fef21 = 0xf0;
    *(uint8_t*)0x7fff001fef20 = 0x0;
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint128_t*)0x7fff001fef18 = 0x7fff001ff0000000000000000000;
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
    *(uint128_t*)0x7fff001fef08 = 0x2;

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t695;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef07 = v2233;
    *(uint8_t*)0x7fff001fef06 = v2234;
    *(uint8_t*)0x7fff001fef05 = v2235;
    *(uint8_t*)0x7fff001fef04 = v2236;
    *(uint8_t*)0x7fff001fef03 = v2237;
    *(uint8_t*)0x7fff001fef02 = v2238;
    *(uint8_t*)0x7fff001fef01 = v2239;
    *(uint8_t*)0x7fff001feeff = v2214;
    *(uint8_t*)0x7fff001feefe = v2215;
    *(uint8_t*)0x7fff001feefd = v2216;
    *(uint8_t*)0x7fff001feefc = v2217;
    *(uint8_t*)0x7fff001feefb = v2218;
    *(uint8_t*)0x7fff001feefa = v2219;
    *(uint8_t*)0x7fff001feef9 = v2220;
    *(uint128_t*)0x7fff001feef8 = v6092;
    *(uint8_t*)0x7fff001feef7 = 0x0;
    *(uint8_t*)0x7fff001feef6 = 0x0;
    *(uint8_t*)0x7fff001feef5 = 0x0;
    *(uint8_t*)0x7fff001feef4 = 0x0;
    *(uint8_t*)0x7fff001feef3 = 0x0;
    *(uint8_t*)0x7fff001feef2 = 0x0;
    *(uint8_t*)0x7fff001feef1 = 0x0;
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x0;
    *(uint8_t*)0x7fff001feeec = 0x0;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x0;
    *(uint8_t*)0x7fff001feee9 = 0x0;
    *(uint128_t*)0x7fff001feee8 = 0x0;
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

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t696;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feed7 = v2184;
    *(uint8_t*)0x7fff001feed6 = v2185;
    *(uint8_t*)0x7fff001feed5 = v2186;
    *(uint8_t*)0x7fff001feed4 = v2187;
    *(uint8_t*)0x7fff001feed3 = v2188;
    *(uint8_t*)0x7fff001feed2 = v2189;
    *(uint8_t*)0x7fff001feed1 = v2190;
    *(uint8_t*)0x7fff001feecf = v2165;
    *(uint8_t*)0x7fff001feece = v2166;
    *(uint8_t*)0x7fff001feecd = v2167;
    *(uint8_t*)0x7fff001feecc = v2168;
    *(uint8_t*)0x7fff001feecb = v2169;
    *(uint8_t*)0x7fff001feeca = v2170;
    *(uint8_t*)0x7fff001feec9 = v2171;
    *(uint128_t*)0x7fff001feec8 = v6183;
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x60;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x4;
    *(uint8_t*)0x7fff001feec0 = 0x0;
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint128_t*)0x7fff001feeb8 = 0x6000000004000000000000000000;

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t697;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feeb7 = v2143;
    *(uint8_t*)0x7fff001feeb6 = v2144;
    *(uint8_t*)0x7fff001feeb5 = v2145;
    *(uint8_t*)0x7fff001feeb4 = v2146;
    *(uint8_t*)0x7fff001feeb3 = v2147;
    *(uint8_t*)0x7fff001feeb2 = v2148;
    *(uint8_t*)0x7fff001feeb1 = v2149;
    *(uint8_t*)0x7fff001feeb0 = v2150;
    *(uint8_t*)0x7fff001feeaf = v2124;
    *(uint8_t*)0x7fff001feeae = v2125;
    *(uint8_t*)0x7fff001feead = v2126;
    *(uint8_t*)0x7fff001feeac = v2127;
    *(uint8_t*)0x7fff001feeab = v2128;
    *(uint8_t*)0x7fff001feeaa = v2129;
    *(uint8_t*)0x7fff001feea9 = v2130;
    *(uint128_t*)0x7fff001feea8 = v6244;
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
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x0;
    *(uint8_t*)0x7fff001fee93 = 0x0;
    *(uint8_t*)0x7fff001fee92 = 0x0;
    *(uint8_t*)0x7fff001fee91 = 0x0;
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x0;
    *(uint128_t*)0x7fff001fee88 = 0x0;

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t698;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fee87 = v5052;
    *(uint8_t*)0x7fff001fee86 = v5053;
    *(uint8_t*)0x7fff001fee85 = v5054;
    *(uint8_t*)0x7fff001fee84 = v5055;
    *(uint8_t*)0x7fff001fee83 = v5056;
    *(uint8_t*)0x7fff001fee82 = v5057;
    *(uint8_t*)0x7fff001fee81 = v5058;
    *(uint8_t*)0x7fff001fee7f = v4954;
    *(uint8_t*)0x7fff001fee7e = v4955;
    *(uint8_t*)0x7fff001fee7d = v4956;
    *(uint8_t*)0x7fff001fee7c = v4957;
    *(uint8_t*)0x7fff001fee7b = v4958;
    *(uint8_t*)0x7fff001fee7a = v4959;
    *(uint8_t*)0x7fff001fee79 = v4960;
    *(uint128_t*)0x7fff001fee78 = v6335;

    // 0x140109ee9: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee7f = t699;
    *(uint8_t*)0x7fff001fee7e = t700;
    *(uint8_t*)0x7fff001fee7d = t701;
    *(uint8_t*)0x7fff001fee7c = t702;
    *(uint8_t*)0x7fff001fee7b = t703;
    *(uint8_t*)0x7fff001fee7a = t704;
    *(uint8_t*)0x7fff001fee79 = t705;
    *(uint64_t*)0x7fff001fee78 = v6390;

    // 0x140109efa: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001ff017 = t706;
    *(uint8_t*)0x7fff001ff016 = t707;
    *(uint8_t*)0x7fff001ff015 = t708;
    *(uint8_t*)0x7fff001ff014 = t709;
    *(uint8_t*)0x7fff001ff013 = t710;
    *(uint8_t*)0x7fff001ff012 = t711;
    *(uint8_t*)0x7fff001ff011 = t712;
    *(uint64_t*)0x7fff001ff010 = v6411;

    // 0x141a4257c: push rbp
    *(uint8_t*)0x7fff001fee67 = t713;
    *(uint8_t*)0x7fff001fee66 = t714;
    *(uint8_t*)0x7fff001fee65 = t715;
    *(uint8_t*)0x7fff001fee64 = t716;
    *(uint8_t*)0x7fff001fee63 = t717;
    *(uint8_t*)0x7fff001fee62 = t718;
    *(uint8_t*)0x7fff001fee61 = t719;
    *(uint64_t*)0x7fff001fee60 = v5545;

    // 0x141a425b5: cmp rbx, rax
    *(bytes<0>*)<sym> = t720;

    // 0x141a425c4: mov qword ptr [rbp - 0x88], r10
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x1;
    *(uint8_t*)0x7fff001feddb = 0x40;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x3d;
    *(uint64_t*)0x7fff001fedd8 = v6506;

    // 0x141a4260c: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee5f = t721;
    *(uint8_t*)0x7fff001fee5e = t722;
    *(uint8_t*)0x7fff001fee5d = t723;
    *(uint8_t*)0x7fff001fee5c = t724;
    *(uint8_t*)0x7fff001fee5b = t725;
    *(uint8_t*)0x7fff001fee5a = t726;
    *(uint8_t*)0x7fff001fee59 = t727;
    *(uint64_t*)0x7fff001fee58 = v6580;

    // 0x141a4263a: mov qword ptr [rbp - 0x10], r14
    *(uint8_t*)0x7fff001fee57 = t728;
    *(uint8_t*)0x7fff001fee56 = t729;
    *(uint8_t*)0x7fff001fee55 = t730;
    *(uint8_t*)0x7fff001fee54 = t731;
    *(uint8_t*)0x7fff001fee53 = t732;
    *(uint8_t*)0x7fff001fee52 = t733;
    *(uint8_t*)0x7fff001fee51 = t734;
    *(uint64_t*)0x7fff001fee50 = v6640;

    // 0x141a42648: mov qword ptr [rbp - 0x18], rbx
    *(uint8_t*)0x7fff001fee4f = t735;
    *(uint8_t*)0x7fff001fee4e = t736;
    *(uint8_t*)0x7fff001fee4d = t737;
    *(uint8_t*)0x7fff001fee4c = t738;
    *(uint8_t*)0x7fff001fee4b = t739;
    *(uint8_t*)0x7fff001fee4a = t740;
    *(uint8_t*)0x7fff001fee49 = t741;
    *(uint64_t*)0x7fff001fee48 = v6476;

    // 0x141a42669: mov qword ptr [rbp - 0x78], r9
    *(uint8_t*)0x7fff001fedef = t742;
    *(uint8_t*)0x7fff001fedee = t743;
    *(uint8_t*)0x7fff001feded = t744;
    *(uint8_t*)0x7fff001fedec = t745;
    *(uint8_t*)0x7fff001fedeb = t746;
    *(uint8_t*)0x7fff001fedea = t747;
    *(uint8_t*)0x7fff001fede9 = t748;
    *(uint64_t*)0x7fff001fede8 = v6709;

    // 0x141a4268a: mov qword ptr [rbp - 0x70], rdi
    *(uint8_t*)0x7fff001fedf7 = t749;
    *(uint8_t*)0x7fff001fedf6 = t750;
    *(uint8_t*)0x7fff001fedf5 = t751;
    *(uint8_t*)0x7fff001fedf4 = t752;
    *(uint8_t*)0x7fff001fedf3 = t753;
    *(uint8_t*)0x7fff001fedf2 = t754;
    *(uint8_t*)0x7fff001fedf1 = t755;
    *(uint64_t*)0x7fff001fedf0 = v6747;

    // 0x141a42761: mov qword ptr [rbp - 0x80], r14
    *(uint8_t*)0x7fff001fede7 = t756;
    *(uint8_t*)0x7fff001fede6 = t757;
    *(uint8_t*)0x7fff001fede5 = t758;
    *(uint8_t*)0x7fff001fede4 = t759;
    *(uint8_t*)0x7fff001fede3 = t760;
    *(uint8_t*)0x7fff001fede2 = t761;
    *(uint8_t*)0x7fff001fede1 = t762;
    *(uint64_t*)0x7fff001fede0 = v7002;

    // 0x141a427b0: cmp r10, rcx
    *(bytes<0>*)<sym> = t763;

    // 0x141a427bb: and ecx, ebx
    *(bytes<0>*)<sym> = t764;

    // 0x141a427c0: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee37 = t765;
    *(uint8_t*)0x7fff001fee36 = t766;
    *(uint8_t*)0x7fff001fee35 = t767;
    *(uint8_t*)0x7fff001fee34 = t768;
    *(uint8_t*)0x7fff001fee33 = t769;
    *(uint8_t*)0x7fff001fee32 = t770;
    *(uint8_t*)0x7fff001fee31 = t771;
    *(uint64_t*)0x7fff001fee30 = v7117;

    // 0x141a4287b: and r10d, esi
    *(bytes<0>*)<sym> = t772;

    // 0x141a4287e: mov qword ptr [rbp - 0x38], r10
    *(uint8_t*)0x7fff001fee2f = t773;
    *(uint8_t*)0x7fff001fee2e = t774;
    *(uint8_t*)0x7fff001fee2d = t775;
    *(uint8_t*)0x7fff001fee2c = t776;
    *(uint8_t*)0x7fff001fee2b = t777;
    *(uint8_t*)0x7fff001fee2a = t778;
    *(uint8_t*)0x7fff001fee29 = t779;
    *(uint64_t*)0x7fff001fee28 = v7333;

    // 0x141a428bf: mov qword ptr [rbp - 0x60], r14
    *(uint8_t*)0x7fff001fee07 = t780;
    *(uint8_t*)0x7fff001fee06 = t781;
    *(uint8_t*)0x7fff001fee05 = t782;
    *(uint8_t*)0x7fff001fee04 = t783;
    *(uint8_t*)0x7fff001fee03 = t784;
    *(uint8_t*)0x7fff001fee02 = t785;
    *(uint8_t*)0x7fff001fee01 = t786;
    *(uint64_t*)0x7fff001fee00 = v7181;

    // 0x141a428c6: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001fee0f = t787;
    *(uint8_t*)0x7fff001fee0e = t788;
    *(uint8_t*)0x7fff001fee0d = t789;
    *(uint8_t*)0x7fff001fee0c = t790;
    *(uint8_t*)0x7fff001fee0b = t791;
    *(uint8_t*)0x7fff001fee0a = t792;
    *(uint8_t*)0x7fff001fee09 = t793;
    *(uint64_t*)0x7fff001fee08 = v7425;

    // 0x141a428d5: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedff = t794;
    *(uint8_t*)0x7fff001fedfe = t795;
    *(uint8_t*)0x7fff001fedfd = t796;
    *(uint8_t*)0x7fff001fedfc = t797;
    *(uint8_t*)0x7fff001fedfb = t798;
    *(uint8_t*)0x7fff001fedfa = t799;
    *(uint8_t*)0x7fff001fedf9 = t800;
    *(uint64_t*)0x7fff001fedf8 = v7440;

    // 0x141a428e7: mov qword ptr [rcx + r11], rax
    *(uint8_t*)0x7fff001fedd7 = t801;
    *(uint8_t*)0x7fff001fedd6 = t802;
    *(uint8_t*)0x7fff001fedd5 = t803;
    *(uint8_t*)0x7fff001fedd4 = t804;
    *(uint8_t*)0x7fff001fedd3 = t805;
    *(uint8_t*)0x7fff001fedd2 = t806;
    *(uint8_t*)0x7fff001fedd1 = t807;
    *(uint64_t*)0x7fff001fedd0 = v7455;

    // 0x141a42902: cmp r12, rax
    *(bytes<0>*)<sym> = t808;

    // 0x141a4290d: movzx eax, sil
    *(bytes<0>*)<sym> = t809;
    *(bytes<0>*)<sym> = t810;

    // 0x141a42911: and ecx, eax
    *(bytes<0>*)<sym> = t811;

    // 0x141a42916: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee3f = t812;
    *(uint8_t*)0x7fff001fee3e = t813;
    *(uint8_t*)0x7fff001fee3d = t814;
    *(uint8_t*)0x7fff001fee3c = t815;
    *(uint8_t*)0x7fff001fee3b = t816;
    *(uint8_t*)0x7fff001fee3a = t817;
    *(uint8_t*)0x7fff001fee39 = t818;
    *(uint64_t*)0x7fff001fee38 = v7512;

    // 0x141a42974: cmp r13, rax
    *(bytes<0>*)<sym> = t819;

    // 0x141a42a24: mov esi, r13d
    *(bytes<0>*)<sym> = t820;

    // 0x141a42a37: mov qword ptr [rbp - 0x20], rbx
    *(uint8_t*)0x7fff001fee47 = t821;
    *(uint8_t*)0x7fff001fee46 = t822;
    *(uint8_t*)0x7fff001fee45 = t823;
    *(uint8_t*)0x7fff001fee44 = t824;
    *(uint8_t*)0x7fff001fee43 = t825;
    *(uint8_t*)0x7fff001fee42 = t826;
    *(uint8_t*)0x7fff001fee41 = t827;
    *(uint64_t*)0x7fff001fee40 = v7646;

    // 0x141a42a3b: movzx esi, sil
    *(bytes<0>*)<sym> = t828;
    *(bytes<0>*)<sym> = t829;

    // 0x141a42a3f: mov qword ptr [rbp - 8], rsi
    *(uint8_t*)0x7fff001fee5f = t830;
    *(uint8_t*)0x7fff001fee5e = t831;
    *(uint8_t*)0x7fff001fee5d = t832;
    *(uint8_t*)0x7fff001fee5c = t833;
    *(uint8_t*)0x7fff001fee5b = t834;
    *(uint8_t*)0x7fff001fee5a = t835;
    *(uint8_t*)0x7fff001fee59 = t836;
    *(uint64_t*)0x7fff001fee58 = v7866;

    // 0x141a42a8f: cmp r9, rax
    *(bytes<0>*)<sym> = t837;

    // 0x141a42aa5: mov qword ptr [rbp - 0x48], r10
    *(uint8_t*)0x7fff001fee1f = t838;
    *(uint8_t*)0x7fff001fee1e = t839;
    *(uint8_t*)0x7fff001fee1d = t840;
    *(uint8_t*)0x7fff001fee1c = t841;
    *(uint8_t*)0x7fff001fee1b = t842;
    *(uint8_t*)0x7fff001fee1a = t843;
    *(uint8_t*)0x7fff001fee19 = t844;
    *(uint64_t*)0x7fff001fee18 = v7438;

    // 0x141a42ac1: movzx ecx, sil
    *(bytes<0>*)<sym> = t845;
    *(bytes<0>*)<sym> = t846;

    // 0x141a42ac5: and r11d, ecx
    *(bytes<0>*)<sym> = t847;

    // 0x141a42ac8: mov qword ptr [rbp - 0x50], r11
    *(uint8_t*)0x7fff001fee17 = t848;
    *(uint8_t*)0x7fff001fee16 = t849;
    *(uint8_t*)0x7fff001fee15 = t850;
    *(uint8_t*)0x7fff001fee14 = t851;
    *(uint8_t*)0x7fff001fee13 = t852;
    *(uint8_t*)0x7fff001fee12 = t853;
    *(uint8_t*)0x7fff001fee11 = t854;
    *(uint64_t*)0x7fff001fee10 = v8036;

    // 0x141a42adf: mov qword ptr [rbp - 0x40], r15
    *(uint8_t*)0x7fff001fee27 = t855;
    *(uint8_t*)0x7fff001fee26 = t856;
    *(uint8_t*)0x7fff001fee25 = t857;
    *(uint8_t*)0x7fff001fee24 = t858;
    *(uint8_t*)0x7fff001fee23 = t859;
    *(uint8_t*)0x7fff001fee22 = t860;
    *(uint8_t*)0x7fff001fee21 = t861;
    *(uint64_t*)0x7fff001fee20 = v7883;

    // 0x141a42afe: cmp r13, rax
    *(bytes<0>*)<sym> = t862;

    // 0x141a42b3b: mov qword ptr [rcx + r11], r10
    *(uint8_t*)0x7fff001fedd7 = t838;
    *(uint8_t*)0x7fff001fedd6 = t839;
    *(uint8_t*)0x7fff001fedd5 = t840;
    *(uint8_t*)0x7fff001fedd4 = t841;
    *(uint8_t*)0x7fff001fedd3 = t842;
    *(uint8_t*)0x7fff001fedd2 = t843;
    *(uint8_t*)0x7fff001fedd1 = t844;
    *(uint64_t*)0x7fff001fedd0 = v7438;

    // 0x141a42bbe: mov ecx, r13d
    *(bytes<0>*)<sym> = t820;

    // 0x141a42bc4: mov r10d, r12d
    *(bytes<0>*)<sym> = t863;

    // 0x141a42bdc: movzx ecx, cl
    *(bytes<0>*)<sym> = t864;
    *(bytes<0>*)<sym> = t865;

    // 0x141a42bdf: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee57 = t866;
    *(uint8_t*)0x7fff001fee56 = t867;
    *(uint8_t*)0x7fff001fee55 = t868;
    *(uint8_t*)0x7fff001fee54 = t869;
    *(uint8_t*)0x7fff001fee53 = t870;
    *(uint8_t*)0x7fff001fee52 = t871;
    *(uint8_t*)0x7fff001fee51 = t872;
    *(uint64_t*)0x7fff001fee50 = v8364;

    // 0x141a42c24: mov qword ptr [rcx + r12], r15
    *(uint8_t*)0x7fff001fedd7 = t873;
    *(uint8_t*)0x7fff001fedd6 = t874;
    *(uint8_t*)0x7fff001fedd5 = t875;
    *(uint8_t*)0x7fff001fedd4 = t876;
    *(uint8_t*)0x7fff001fedd3 = t877;
    *(uint8_t*)0x7fff001fedd2 = t878;
    *(uint8_t*)0x7fff001fedd1 = t879;
    *(uint64_t*)0x7fff001fedd0 = v8434;

    // 0x141a42c41: cmp r14, rcx
    *(bytes<0>*)<sym> = t880;

    // 0x141a42c48: movzx eax, al
    *(bytes<0>*)<sym> = t881;
    *(bytes<0>*)<sym> = t882;

    // 0x141a42c4b: and edi, eax
    *(bytes<0>*)<sym> = t883;

    // 0x141a42cbc: mov qword ptr [r12], r11
    *(uint8_t*)0x7fff001fee7f = t884;
    *(uint8_t*)0x7fff001fee7e = t885;
    *(uint8_t*)0x7fff001fee7d = t886;
    *(uint8_t*)0x7fff001fee7c = t887;
    *(uint8_t*)0x7fff001fee7b = t888;
    *(uint8_t*)0x7fff001fee7a = t889;
    *(uint8_t*)0x7fff001fee79 = t890;
    *(uint64_t*)0x7fff001fee78 = v8637;

    // 0x141a42cd6: mov qword ptr [rbp - 8], rsi
    *(uint8_t*)0x7fff001fee5f = t891;
    *(uint8_t*)0x7fff001fee5e = t892;
    *(uint8_t*)0x7fff001fee5d = t893;
    *(uint8_t*)0x7fff001fee5c = t894;
    *(uint8_t*)0x7fff001fee5b = t895;
    *(uint8_t*)0x7fff001fee5a = t896;
    *(uint8_t*)0x7fff001fee59 = t897;
    *(uint64_t*)0x7fff001fee58 = v8674;

    // 0x141a42cfd: mov qword ptr [r12 + 8], rsi
    *(uint8_t*)0x7fff001fee87 = t898;
    *(uint8_t*)0x7fff001fee86 = t899;
    *(uint8_t*)0x7fff001fee85 = t900;
    *(uint8_t*)0x7fff001fee84 = t901;
    *(uint8_t*)0x7fff001fee83 = t902;
    *(uint8_t*)0x7fff001fee82 = t903;
    *(uint8_t*)0x7fff001fee81 = t904;
    *(uint64_t*)0x7fff001fee80 = v8737;

    // 0x141a42d0c: mov qword ptr [r12 + 0xf0], rbx
    *(uint8_t*)0x7fff001fef6f = t905;
    *(uint8_t*)0x7fff001fef6e = t906;
    *(uint8_t*)0x7fff001fef6d = t907;
    *(uint8_t*)0x7fff001fef6c = t908;
    *(uint8_t*)0x7fff001fef6b = t909;
    *(uint8_t*)0x7fff001fef6a = t910;
    *(uint8_t*)0x7fff001fef69 = t911;
    *(uint64_t*)0x7fff001fef68 = v8768;

    // 0x141a42d4c: mov qword ptr [r12 + 0x170], rdx
    *(uint8_t*)0x7fff001fefef = t912;
    *(uint8_t*)0x7fff001fefee = t913;
    *(uint8_t*)0x7fff001fefed = t914;
    *(uint8_t*)0x7fff001fefec = t915;
    *(uint8_t*)0x7fff001fefeb = t916;
    *(uint8_t*)0x7fff001fefea = t917;
    *(uint8_t*)0x7fff001fefe9 = t918;
    *(uint64_t*)0x7fff001fefe8 = v8832;

    // 0x141a42df0: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001ff017 = t919;
    *(uint8_t*)0x7fff001ff016 = t920;
    *(uint8_t*)0x7fff001ff015 = t921;
    *(uint8_t*)0x7fff001ff014 = t922;
    *(uint8_t*)0x7fff001ff013 = t923;
    *(uint8_t*)0x7fff001ff012 = t924;
    *(uint8_t*)0x7fff001ff011 = t925;
    *(uint64_t*)0x7fff001ff010 = v9016;

    // 0x141a42e1e: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001ff01f = t926;
    *(uint8_t*)0x7fff001ff01e = t927;
    *(uint8_t*)0x7fff001ff01d = t928;
    *(uint8_t*)0x7fff001ff01c = t929;
    *(uint8_t*)0x7fff001ff01b = t930;
    *(uint8_t*)0x7fff001ff01a = t931;
    *(uint8_t*)0x7fff001ff019 = t932;
    *(uint64_t*)0x7fff001ff018 = v9075;

    // 0x14047c9f9: call 0x14038d18e
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x1;
    *(uint8_t*)0x7fff001fee73 = 0x40;
    *(uint8_t*)0x7fff001fee72 = 0x47;
    *(uint8_t*)0x7fff001fee71 = 0xc9;
    *(uint64_t*)0x7fff001fee70 = 0x14047c9fe;
```
