# Devirtualized pseudocode — chain driver_1403beb06

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403beb06` |
| seed | `0xc3131d6f037ebf5a` |
| insns_emulated | `3887` |
| expected_insns | `1395` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x8f704458a60cedee` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1346 |
| raw mem_writes | 6074 |
| stmts after lifting | 2704 |
| constant-only writes before fold | 1350 |
| constant-only writes after fold  | 1350 |
| byte-stores coalesced | 118 |
| stmts killed by DCE | 740 |
| CSE duplicate RHS avoided | 51 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 4.07 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0xdc3596107e73cb60
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefb8
   rip = 0x8f704458a60cedf0
```

## CSE common sub-expressions

```
    t1 = (v2822 + v2805)
    t2 = (v2839 - v2829)
    t3 = (v2851 + v2843)
    t4 = (v3005 * v3013)
    t5 = (v3026 + v2053)
    t6 = (v3144 - v3103)
    t7 = (v3156 - v3137)
    t8 = (v3166 + v3158)
    t9 = (v3137 + v3103)
   t10 = zext<?>(v3200)
   t11 = zext<?>(v3203)
   t12 = zext<?>(v3211)
   t13 = zext<?>(v3214)
   t14 = zext<?>(v3222)
   t15 = zext<?>(v3225)
   t16 = zext<?>(v3234)
   t17 = (v3242 >> 0x18)
   t18 = zext<?>(v3251)
   t19 = zext<?>(v3254)
   t20 = concat(0x0, (((~(v3271) & ~(v3275)) == 1) ? 0x1 : 0x0))
   t21 = zext<?>(v3279)
   t22 = zext<?>(v3282)
   t23 = zext<?>(v3298)
   t24 = (v3299 << 0x18)
   t25 = (v3235 | v3309)
   t26 = zext<?>(v3323)
   t27 = (v3331 >> 0x30)
   t28 = concat(0x0, (((~(v3349) & ~(v3353)) == 1) ? 0x1 : 0x0))
   t29 = concat(0x0, ((extract<15:0>(v3355) + extract<15:0>(v3333)) + zext<?>(v3359)))
   t30 = zext<?>(v3374)
   t31 = (v3375 << 0x30)
   t32 = (v3316 & v3384)
   t33 = (v3386 | v3377)
   t34 = (v3422 - v3146)
   t35 = (v3428 + v3415)
   t36 = (v3444 + v3436)
   t37 = (v3492 - v3456)
   t38 = (v3508 + v3500)
   t39 = (v3524 + v2782)
   t40 = (v3589 + 0xffffffffffffff78)
   t41 = -(v3524)
   t42 = (v3611 * v3424)
   t43 = (v3613 - v3641)
   t44 = (v3148 - v3869)
   t45 = (v3884 + v3876)
   t46 = (v3869 + v3628)
   t47 = (v4117 ^ v4102)
   t48 = (v4119 * v4102)
   t49 = (v4130 >> 0x3c)
   t50 = (v4139 >> 0x20)
   t51 = (v4141 >> (zext<64>(extract<7:0>(v4132)) & 0x3f))
   t52 = (v4148 ^ v4126)
   t53 = (v4165 * v4102)
   t54 = (v4178 ^ v4176)
   t55 = (v4180 * v4176)
   t56 = (v4191 >> 0x3c)
   t57 = (v4200 >> 0x20)
   t58 = (v4202 >> (zext<64>(extract<7:0>(v4193)) & 0x3f))
   t59 = (v4209 ^ v4187)
   t60 = (v4216 * v4176)
   t61 = (v4223 ^ v4172)
   t62 = (v4234 ^ v4227)
   t63 = (v4245 ^ v4243)
   t64 = (v4247 * v4243)
   t65 = (v4258 >> 0x3c)
   t66 = (v4267 >> 0x20)
   t67 = (v4269 >> (zext<64>(extract<7:0>(v4260)) & 0x3f))
   t68 = (v4276 ^ v4254)
   t69 = (v4283 * v4243)
   t70 = (v4290 ^ v4172)
   t71 = (v4312 ^ v4305)
   t72 = (v4314 | v4236)
   t73 = concat(0x0, ((v4333 == 1) ? 0x1 : 0x0))
   t74 = (v4115 ^ v4337)
   t75 = (v4339 * v4337)
   t76 = (v4350 >> 0x3c)
   t77 = (v4359 >> 0x20)
   t78 = (v4361 >> (zext<64>(extract<7:0>(v4352)) & 0x3f))
   t79 = (v4368 ^ v4346)
   t80 = (v4375 * v4337)
   t81 = (v4382 ^ v4172)
   t82 = concat(0x0, ((v4401 == 1) ? 0x1 : 0x0))
   t83 = zext<?>(v4407)
   t84 = (v4157 * v4408)
   t85 = (v4415 + v4077)
   t86 = (v4578 * v4419)
   t87 = (v4586 + v4551)
   t88 = (v4760 & v4756)
   t89 = -(v4771)
   t90 = (v4773 & v4756)
   t91 = (v4788 - v4769)
   t92 = (v4798 >> 0x29)
   t93 = (v4769 >> 0x29)
   t94 = (v4790 & v4756)
   t95 = zext<?>(v4840)
   t96 = zext<?>(v4857)
   t97 = zext<?>(v4866)
   t98 = (v4867 << 0x29)
   t99 = (v4875 | v4825)
  t100 = (v4891 ^ v4889)
  t101 = (v4895 * v4889)
  t102 = (v4906 >> 0x3c)
  t103 = (v4915 >> 0x20)
  t104 = (v4917 >> (zext<64>(extract<7:0>(v4908)) & 0x3f))
  t105 = (v4924 ^ v4902)
  t106 = (v4931 * v4889)
  t107 = (v4882 ^ v4944)
  t108 = (v4946 * v4944)
  t109 = (v4957 >> 0x3c)
  t110 = (v4966 >> 0x20)
  t111 = (v4968 >> (zext<64>(extract<7:0>(v4959)) & 0x3f))
  t112 = (v4986 ^ v4982)
  t113 = (v4988 * v4982)
  t114 = (v4999 >> 0x3c)
  t115 = (v5008 >> 0x20)
  t116 = (v5010 >> (zext<64>(extract<7:0>(v5001)) & 0x3f))
  t117 = (v4975 ^ v4953)
  t118 = (v5024 * v4944)
  t119 = (v5017 ^ v4995)
  t120 = (v5035 * v4982)
  t121 = (v5048 ^ v5046)
  t122 = (v5050 * v5046)
  t123 = (v5061 >> 0x3c)
  t124 = (v5070 >> 0x20)
  t125 = (v5072 >> (zext<64>(extract<7:0>(v5063)) & 0x3f))
  t126 = (v5079 ^ v5057)
  t127 = (v5086 * v5046)
  t128 = (v5093 ^ v5042)
  t129 = (v5106 ^ v5104)
  t130 = (v5110 * v5104)
  t131 = (v5121 >> 0x3c)
  t132 = (v5130 >> 0x20)
  t133 = (v5132 >> (zext<64>(extract<7:0>(v5123)) & 0x3f))
  t134 = (v5146 ^ v5097)
  t135 = (v5139 ^ v5117)
  t136 = (v5155 * v5104)
  t137 = (v5162 ^ v5042)
  t138 = (v5173 ^ v5166)
  t139 = (v4942 ^ v5031)
  t140 = (v5200 + v5182)
  t141 = (v5175 | v5148)
  t142 = concat(0x0, ((v5222 == 1) ? 0x1 : 0x0))
  t143 = (v5228 ^ v5226)
  t144 = (v5230 * v5226)
  t145 = (v5241 >> 0x3c)
  t146 = (v5250 >> 0x20)
  t147 = (v5252 >> (zext<64>(extract<7:0>(v5243)) & 0x3f))
  t148 = (v5259 ^ v5237)
  t149 = (v5266 * v5226)
  t150 = (v5273 ^ v5042)
  t151 = concat(0x0, ((v5299 == 1) ? 0x1 : 0x0))
  t152 = (v5307 ^ v5305)
  t153 = (v5309 * v5305)
  t154 = (v5320 >> 0x3c)
  t155 = (v5329 >> 0x20)
  t156 = (v5331 >> (zext<64>(extract<7:0>(v5322)) & 0x3f))
  t157 = zext<?>(v5345)
  t158 = (v5338 ^ v5316)
  t159 = (v5364 * v5305)
  t160 = (v5371 ^ v5031)
  t161 = (v5384 ^ v5382)
  t162 = (v5399 * v5382)
  t163 = (v5410 >> 0x3c)
  t164 = (v5419 >> 0x20)
  t165 = (v5421 >> (zext<64>(extract<7:0>(v5412)) & 0x3f))
  t166 = (v5435 ^ v5375)
  t167 = (v5428 ^ v5406)
  t168 = (v5444 * v5382)
  t169 = (v5451 ^ v5031)
  t170 = (v5462 ^ v5455)
  t171 = (v5464 | v5437)
  t172 = concat(0x0, ((v5483 == 1) ? 0x1 : 0x0))
  t173 = (v5504 ^ v5502)
  t174 = (v5506 * v5502)
  t175 = (v5517 >> 0x3c)
  t176 = (v5526 >> 0x20)
  t177 = (v5528 >> (zext<64>(extract<7:0>(v5519)) & 0x3f))
  t178 = (v5535 ^ v5513)
  t179 = (v5549 * v5502)
  t180 = (v5556 ^ v5031)
  t181 = concat(0x0, ((v5582 == 1) ? 0x1 : 0x0))
  t182 = zext<?>(v5630)
  t183 = (v5796 | v5346)
  t184 = (v5202 * v5798)
  t185 = (v5833 - v5816)
  t186 = (v5845 + v5816)
  t187 = (v6045 - v6037)
  t188 = (v6055 + v6047)
  t189 = (v6288 - v6082)
  t190 = (v6522 - v6082)
  t191 = (v6582 + v6532)
  t192 = (v6892 ^ v6890)
  t193 = (v6894 * v6890)
  t194 = (v6905 >> 0x3c)
  t195 = (v6914 >> 0x20)
  t196 = (v6916 >> (zext<64>(extract<7:0>(v6907)) & 0x3f))
  t197 = (v6923 ^ v6901)
  t198 = (v6930 * v6890)
  t199 = (v6937 ^ v4172)
  t200 = (v6941 - v6082)
  t201 = (v6982 - v6950)
  t202 = (v7017 + v7009)
  t203 = (v6950 + v2792)
  t204 = (v7043 + v7035)
  t205 = -(v7078)
  t206 = (v7078 + v7106)
  t207 = zext<?>(v7122)
  t208 = zext<?>(v7125)
  t209 = zext<?>(v7133)
  t210 = zext<?>(v7142)
  t211 = zext<?>(v7147)
  t212 = zext<?>(v7155)
  t213 = zext<?>(v7164)
  t214 = zext<?>(v7173)
  t215 = zext<?>(v7182)
  t216 = (v7190 >> 0x1c)
  t217 = (v7199 >> 0x1b)
  t218 = zext<?>(v7210)
  t219 = concat(0x0, ((v7227 == 1) ? 0x1 : 0x0))
  t220 = concat(0x0, (((~(v7244) & ~(v7248)) == 1) ? 0x1 : 0x0))
  t221 = zext<?>(v7252)
  t222 = zext<?>(v7263)
  t223 = zext<?>(v7268)
  t224 = zext<?>(v7276)
  t225 = zext<?>(v7285)
  t226 = zext<?>(v7294)
  t227 = (v7286 << 0x1c)
  t228 = (v7183 | v7302)
  t229 = (v7316 >> 0x38)
  t230 = (v7201 >> 0x37)
  t231 = concat(extract<63:8>(v7325), (extract<7:0>(v7325) & 0xd2))
  t232 = concat(0x6541b, ((v7341 == 1) ? 0x1 : 0x0))
  t233 = concat(extract<63:8>(v7253), ((v7354 == 1) ? 0x1 : 0x0))
  t234 = concat(0x0, (((v7227 == 1) ? 0x1 : 0x0) & ((v7354 == 1) ? 0x1 : 0x0)))
  t235 = concat(0x0, ((((v7227 == 1) ? 0x1 : 0x0) & ((v7354 == 1) ? 0x1 : 0x0)) | ((v7341 == 1) ? 0x1 : 0x0)))
  t236 = concat(extract<63:8>(v7295), (((~(v7374) & ~(v7378)) == 1) ? 0x1 : 0x0))
  t237 = zext<?>(v7382)
  t238 = zext<?>(v7390)
  t239 = concat(extract<63:8>(v7269), ((v7404 == 1) ? 0x1 : 0x0))
  t240 = concat(0x0, ((((~(v7244) & ~(v7248)) == 1) ? 0x1 : 0x0) & ((v7404 == 1) ? 0x1 : 0x0)))
  t241 = concat(0x0, (((((~(v7244) & ~(v7248)) == 1) ? 0x1 : 0x0) & ((v7404 == 1) ? 0x1 : 0x0)) | (((~(v7374) & ~(v7378)) == 1) ? 0x1 : 0x0)))
  t242 = concat(0x0, ((((((~(v7244) & ~(v7248)) == 1) ? 0x1 : 0x0) & ((v7404 == 1) ? 0x1 : 0x0)) | (((~(v7374) & ~(v7378)) == 1) ? 0x1 : 0x0)) | (extract<7:0>(v7325) & 0xd2)))
  t243 = concat(0x0, (((((v7227 == 1) ? 0x1 : 0x0) & ((v7354 == 1) ? 0x1 : 0x0)) | ((v7341 == 1) ? 0x1 : 0x0)) + extract<7:0>(v7318)))
  t244 = concat(0x0, ((((((v7227 == 1) ? 0x1 : 0x0) & ((v7354 == 1) ? 0x1 : 0x0)) | ((v7341 == 1) ? 0x1 : 0x0)) + extract<7:0>(v7318)) - ((((((~(v7244) & ~(v7248)) == 1) ? 0x1 : 0x0) & ((v7404 == 1) ? 0x1 : 0x0)) | (((~(v7374) & ~(v7378)) == 1) ? 0x1 : 0x0)) | (extract<7:0>(v7325) & 0xd2))))
  t245 = (v7445 & v7309)
  t246 = concat(0x0, (((((((v7227 == 1) ? 0x1 : 0x0) & ((v7354 == 1) ? 0x1 : 0x0)) | ((v7341 == 1) ? 0x1 : 0x0)) + extract<7:0>(v7318)) - ((((((~(v7244) & ~(v7248)) == 1) ? 0x1 : 0x0) & ((v7404 == 1) ? 0x1 : 0x0)) | (((~(v7374) & ~(v7378)) == 1) ? 0x1 : 0x0)) | (extract<7:0>(v7325) & 0xd2))) + 0x69))
  t247 = zext<?>(v7463)
  t248 = (v7464 << 0x38)
  t249 = (v7447 | v7466)
  t250 = (v7473 - v7110)
  t251 = -(v7513)
  t252 = (v8016 - v8018)
  t253 = (v8083 ^ v8079)
  t254 = (v8085 * v8079)
  t255 = (v8096 >> 0x3c)
  t256 = (v8105 >> 0x20)
  t257 = (v8107 >> (zext<64>(extract<7:0>(v8098)) & 0x3f))
  t258 = (v8081 ^ v8129)
  t259 = (v8131 * v8129)
  t260 = (v8142 >> 0x3c)
  t261 = (v8151 >> 0x20)
  t262 = (v8153 >> (zext<64>(extract<7:0>(v8144)) & 0x3f))
  t263 = (v8114 ^ v8092)
  t264 = (v8167 * v8079)
  t265 = (v8160 ^ v8138)
  t266 = (v8178 * v8129)
  t267 = (v8185 ^ v8174)
  t268 = (v8196 ^ v8189)
  t269 = (v8205 + v8198)
  t270 = (v8219 * v8215)
  t271 = (v8227 * v8225)
  t272 = (v8233 & v8235)
  t273 = (v8207 + v8217)
  t274 = (v8244 & v8235)
  t275 = (v8207 >> 0x29)
  t276 = zext<?>(v8270)
  t277 = (v8271 << 0x29)
  t278 = (v8279 | v8248)
  t279 = (v8293 * v8286)
  t280 = (v8229 + v8225)
  t281 = (v8299 + v8295)
  t282 = (v8307 * v5798)
  t283 = (v8344 * v8217)
  t284 = (v8346 - v8315)
  t285 = (v8225 + v8350)
  t286 = (v8246 * v8370)
  t287 = (v8315 + v8366)
  t288 = (v8372 - v8376)
  t289 = (v8396 ^ v8392)
  t290 = (v8398 * v8392)
  t291 = (v8409 >> 0x3c)
  t292 = (v8418 >> 0x20)
  t293 = (v8420 >> (zext<64>(extract<7:0>(v8411)) & 0x3f))
  t294 = (v8384 + v8370)
  t295 = (v8394 ^ v8442)
  t296 = (v8444 * v8442)
  t297 = (v8455 >> 0x3c)
  t298 = (v8464 >> 0x20)
  t299 = (v8466 >> (zext<64>(extract<7:0>(v8457)) & 0x3f))
  t300 = (v8427 ^ v8405)
  t301 = (v8480 * v8392)
  t302 = (v8473 ^ v8451)
  t303 = (v8491 * v8442)
  t304 = (v8498 ^ v8487)
  t305 = (v8509 ^ v8502)
  t306 = (v8511 + v8350)
  t307 = (v8518 - v8366)
  t308 = (v8548 + v8540)
  t309 = (v8376 + v8221)
  t310 = (v8566 + v8574)
  t311 = (v8827 & v8829)
  t312 = (0x128 + v8825)
  t313 = (v8838 & v8829)
  t314 = (v8847 >> 0x29)
  t315 = zext<?>(v8864)
  t316 = (v8865 << 0x29)
  t317 = (v8873 | v8840)
  t318 = (v8887 * v8880)
  t319 = (v8893 * v8880)
  t320 = (v8895 + v8825)
  t321 = (v8909 | v5631)
  t322 = (v8916 | v8328)
  t323 = (v8937 * v8899)
  t324 = (v8944 + v8889)
  t325 = concat(extract<63:8>(v8948), 0x1)
  t326 = (v9023 * v3424)
  t327 = (v9029 + v3613)
  t328 = (v9107 * v9109)
  t329 = (v9115 * v9109)
  t330 = (v9123 * v9121)
  t331 = (v9125 + v9111)
  t332 = (v9117 * v9105)
  t333 = (v9141 * v9109)
  t334 = (v9143 + v9137)
  t335 = (v9109 * v9395)
  t336 = (v9137 - v9391)
  t337 = (v9401 + v9397)
  t338 = (v9419 - v9391)
  t339 = (v9367 + v3049)
  t340 = (v9129 + v9391)
  t341 = (v9453 - v9391)
  t342 = (v9534 + v5182)
  t343 = (v9536 * v9544)
  t344 = (v9550 - v9546)
  t345 = (v9560 + v9552)
  t346 = (v9584 - v9576)
  t347 = (v9594 + v9586)
  t348 = (v9618 - v9610)
  t349 = (v9610 + v2792)
  t350 = (v9636 + v9628)
  t351 = (v9671 * v9544)
  t352 = (v9677 * v9544)
  t353 = (v9683 + v9679)
  t354 = (v9679 - v9693)
  t355 = (v9705 + v9697)
  t356 = (v9727 + v9719)
  t357 = (v9749 + v9741)
  t358 = (v9771 + v9763)
  t359 = (v9793 + v9785)
  t360 = (v9673 + v3064)
  t361 = (v9807 + v9693)
  t362 = (v9863 + v9855)
  t363 = (v9865 + v9277)
  t364 = (v10037 * v10035)
  t365 = (v10043 >> 0x20)
  t366 = (v10052 >> 0x3c)
  t367 = (v10045 >> (zext<64>(extract<7:0>(v10054)) & 0x3f))
  t368 = (v10061 ^ v10039)
  t369 = (v10068 * v10035)
  t370 = (v10075 ^ v10033)
  t371 = (v10086 * v10079)
  t372 = (v10092 ^ v10033)
  t373 = (v10094 ^ v10088)
  t374 = (v10108 * v10079)
  t375 = (v10114 ^ v10110)
  t376 = (v10123 * v10079)
  t377 = (v10129 - v10125)
  t378 = extract<63:56>(v2048)
  t379 = extract<55:48>(v2048)
  t380 = extract<47:40>(v2048)
  t381 = extract<39:32>(v2048)
  t382 = extract<31:24>(v2048)
  t383 = extract<23:16>(v2048)
  t384 = extract<15:8>(v2048)
  t385 = extract<63:56>(v2050)
  t386 = extract<55:48>(v2050)
  t387 = extract<47:40>(v2050)
  t388 = extract<39:32>(v2050)
  t389 = extract<31:24>(v2050)
  t390 = extract<23:16>(v2050)
  t391 = extract<15:8>(v2050)
  t392 = extract<63:56>(v2054)
  t393 = extract<55:48>(v2054)
  t394 = extract<47:40>(v2054)
  t395 = extract<39:32>(v2054)
  t396 = extract<31:24>(v2054)
  t397 = extract<23:16>(v2054)
  t398 = extract<15:8>(v2054)
  t399 = extract<63:56>(v2058)
  t400 = extract<55:48>(v2058)
  t401 = extract<47:40>(v2058)
  t402 = extract<39:32>(v2058)
  t403 = extract<31:24>(v2058)
  t404 = extract<23:16>(v2058)
  t405 = extract<15:8>(v2058)
  t406 = extract<63:56>(v2056)
  t407 = extract<55:48>(v2056)
  t408 = extract<47:40>(v2056)
  t409 = extract<39:32>(v2056)
  t410 = extract<31:24>(v2056)
  t411 = extract<23:16>(v2056)
  t412 = extract<15:8>(v2056)
  t413 = extract<63:56>(v2051)
  t414 = extract<55:48>(v2051)
  t415 = extract<47:40>(v2051)
  t416 = extract<39:32>(v2051)
  t417 = extract<31:24>(v2051)
  t418 = extract<23:16>(v2051)
  t419 = extract<15:8>(v2051)
  t420 = extract<63:56>(v2053)
  t421 = extract<55:48>(v2053)
  t422 = extract<47:40>(v2053)
  t423 = extract<39:32>(v2053)
  t424 = extract<31:24>(v2053)
  t425 = extract<23:16>(v2053)
  t426 = extract<15:8>(v2053)
  t427 = extract<63:56>(v2055)
  t428 = extract<55:48>(v2055)
  t429 = extract<47:40>(v2055)
  t430 = extract<39:32>(v2055)
  t431 = extract<31:24>(v2055)
  t432 = extract<23:16>(v2055)
  t433 = extract<15:8>(v2055)
  t434 = extract<63:56>(v2057)
  t435 = extract<55:48>(v2057)
  t436 = extract<47:40>(v2057)
  t437 = extract<39:32>(v2057)
  t438 = extract<31:24>(v2057)
  t439 = extract<23:16>(v2057)
  t440 = extract<15:8>(v2057)
  t441 = extract<63:56>(v2403)
  t442 = extract<55:48>(v2403)
  t443 = extract<47:40>(v2403)
  t444 = extract<39:32>(v2403)
  t445 = extract<31:24>(v2403)
  t446 = extract<23:16>(v2403)
  t447 = extract<15:8>(v2403)
  t448 = extract<63:56>(v2059)
  t449 = extract<55:48>(v2059)
  t450 = extract<47:40>(v2059)
  t451 = extract<39:32>(v2059)
  t452 = extract<31:24>(v2059)
  t453 = extract<23:16>(v2059)
  t454 = extract<15:8>(v2059)
  t455 = extract<63:56>(v2049)
  t456 = extract<55:48>(v2049)
  t457 = extract<47:40>(v2049)
  t458 = extract<39:32>(v2049)
  t459 = extract<31:24>(v2049)
  t460 = extract<23:16>(v2049)
  t461 = extract<15:8>(v2049)
  t462 = extract<63:56>(v2805)
  t463 = extract<55:48>(v2805)
  t464 = extract<47:40>(v2805)
  t465 = extract<39:32>(v2805)
  t466 = extract<31:24>(v2805)
  t467 = extract<23:16>(v2805)
  t468 = extract<15:8>(v2805)
  t469 = extract<63:56>(v2935)
  t470 = extract<55:48>(v2935)
  t471 = extract<47:40>(v2935)
  t472 = extract<39:32>(v2935)
  t473 = extract<31:24>(v2935)
  t474 = extract<23:16>(v2935)
  t475 = extract<15:8>(v2935)
  t476 = extract<63:56>(v3013)
  t477 = extract<55:48>(v3013)
  t478 = extract<47:40>(v3013)
  t479 = extract<39:32>(v3013)
  t480 = extract<31:24>(v3013)
  t481 = extract<23:16>(v3013)
  t482 = extract<15:8>(v3013)
  t483 = extract<63:56>(v3030)
  t484 = extract<55:48>(v3030)
  t485 = extract<47:40>(v3030)
  t486 = extract<39:32>(v3030)
  t487 = extract<31:24>(v3030)
  t488 = extract<23:16>(v3030)
  t489 = extract<15:8>(v3030)
  t490 = extract<63:56>(v3049)
  t491 = extract<55:48>(v3049)
  t492 = extract<47:40>(v3049)
  t493 = extract<39:32>(v3049)
  t494 = extract<31:24>(v3049)
  t495 = extract<23:16>(v3049)
  t496 = extract<15:8>(v3049)
  t497 = extract<63:56>(v3090)
  t498 = extract<55:48>(v3090)
  t499 = extract<47:40>(v3090)
  t500 = extract<39:32>(v3090)
  t501 = extract<31:24>(v3090)
  t502 = extract<23:16>(v3090)
  t503 = extract<15:8>(v3090)
  t504 = extract<63:56>(v3105)
  t505 = extract<55:48>(v3105)
  t506 = extract<47:40>(v3105)
  t507 = extract<39:32>(v3105)
  t508 = extract<31:24>(v3105)
  t509 = extract<23:16>(v3105)
  t510 = extract<15:8>(v3105)
  t511 = extract<63:56>(v3118)
  t512 = extract<55:48>(v3118)
  t513 = extract<47:40>(v3118)
  t514 = extract<39:32>(v3118)
  t515 = extract<31:24>(v3118)
  t516 = extract<23:16>(v3118)
  t517 = extract<15:8>(v3118)
  t518 = extract<31:0>(v3180)
  t519 = (v3200 & 0xffffff)
  t520 = extract<31:0>(v3103)
  t521 = (v3211 & 0xffffff)
  t522 = (v3222 + 0x18)
  t523 = (v3225 & 0xffffff)
  t524 = extract<31:0>(v3244)
  t525 = (v3251 & 0xffffff)
  t526 = (v3203 - v3214)
  t527 = extract<31:0>((v3277 + v3244))
  t528 = (v3279 & 0xffffff)
  t529 = (v3234 - v3214)
  t530 = ((extract<31:0>(v3277) + extract<31:0>(v3244)) + zext<?>(v3292))
  t531 = (v3298 & 0xffffff)
  t532 = (v3254 - v3282)
  t533 = (v3323 - v3282)
  t534 = ((extract<15:0>(v3355) + extract<15:0>(v3333)) + zext<?>(v3359))
  t535 = zext<?>(v3373)
  t536 = extract<63:56>(v3393)
  t537 = extract<55:48>(v3393)
  t538 = extract<47:40>(v3393)
  t539 = extract<39:32>(v3393)
  t540 = extract<31:24>(v3393)
  t541 = extract<23:16>(v3393)
  t542 = extract<15:8>(v3393)
  t543 = extract<63:56>(v3613)
  t544 = extract<55:48>(v3613)
  t545 = extract<47:40>(v3613)
  t546 = extract<39:32>(v3613)
  t547 = extract<31:24>(v3613)
  t548 = extract<23:16>(v3613)
  t549 = extract<15:8>(v3613)
  t550 = extract<63:56>(v3424)
  t551 = extract<55:48>(v3424)
  t552 = extract<47:40>(v3424)
  t553 = extract<39:32>(v3424)
  t554 = extract<31:24>(v3424)
  t555 = extract<23:16>(v3424)
  t556 = extract<15:8>(v3424)
  t557 = extract<63:56>(v3655)
  t558 = extract<55:48>(v3655)
  t559 = extract<47:40>(v3655)
  t560 = extract<39:32>(v3655)
  t561 = extract<31:24>(v3655)
  t562 = extract<23:16>(v3655)
  t563 = extract<15:8>(v3655)
  t564 = extract<63:56>(v4172)
  t565 = extract<55:48>(v4172)
  t566 = extract<47:40>(v4172)
  t567 = extract<39:32>(v4172)
  t568 = extract<31:24>(v4172)
  t569 = extract<23:16>(v4172)
  t570 = extract<15:8>(v4172)
  t571 = (v4386 - v4393)
  t572 = (extract<31:0>(v4405) & extract<31:0>(v4335))
  t573 = extract<63:56>(v4408)
  t574 = extract<55:48>(v4408)
  t575 = extract<47:40>(v4408)
  t576 = extract<39:32>(v4408)
  t577 = extract<31:24>(v4407)
  t578 = extract<23:16>(v4407)
  t579 = extract<15:8>(v4407)
  t580 = extract<63:56>(v4800)
  t581 = extract<55:48>(v4800)
  t582 = extract<47:40>(v4800)
  t583 = extract<39:32>(v4800)
  t584 = extract<31:24>(v4800)
  t585 = extract<23:16>(v4800)
  t586 = extract<15:8>(v4800)
  t587 = (v4825 - v4762)
  t588 = (extract<31:0>(v4800) + zext<?>(v4834))
  t589 = (v4781 - 0x1)
  t590 = ((v4840 + 0xffffffff) + zext<?>(v4851))
  t591 = (v4857 - extract<31:0>(v4818))
  t592 = extract<63:56>(v5182)
  t593 = extract<55:48>(v5182)
  t594 = extract<47:40>(v5182)
  t595 = extract<39:32>(v5182)
  t596 = extract<31:24>(v5182)
  t597 = extract<23:16>(v5182)
  t598 = extract<15:8>(v5182)
  t599 = (v5277 - v5284)
  t600 = (extract<31:0>(v5303) & extract<31:0>(v5224))
  t601 = extract<63:56>(v5346)
  t602 = extract<55:48>(v5346)
  t603 = extract<47:40>(v5346)
  t604 = extract<39:32>(v5346)
  t605 = extract<31:24>(v5345)
  t606 = extract<23:16>(v5345)
  t607 = extract<15:8>(v5345)
  t608 = extract<63:56>(v4893)
  t609 = extract<55:48>(v4893)
  t610 = extract<47:40>(v4893)
  t611 = extract<39:32>(v4893)
  t612 = extract<31:24>(v4893)
  t613 = extract<23:16>(v4893)
  t614 = extract<15:8>(v4893)
  t615 = (v5560 - v5567)
  t616 = (extract<31:0>(v5586) & extract<31:0>(v5500))
  t617 = extract<63:56>(v5631)
  t618 = extract<55:48>(v5631)
  t619 = extract<47:40>(v5631)
  t620 = extract<39:32>(v5631)
  t621 = extract<31:24>(v5630)
  t622 = extract<23:16>(v5630)
  t623 = extract<15:8>(v5630)
  t624 = extract<63:56>(v5798)
  t625 = extract<55:48>(v5798)
  t626 = extract<47:40>(v5798)
  t627 = extract<39:32>(v5798)
  t628 = extract<31:24>(v5798)
  t629 = extract<23:16>(v5798)
  t630 = extract<15:8>(v5798)
  t631 = extract<63:56>(v7057)
  t632 = extract<55:48>(v7057)
  t633 = extract<47:40>(v7057)
  t634 = extract<39:32>(v7057)
  t635 = extract<31:24>(v7057)
  t636 = extract<23:16>(v7057)
  t637 = extract<15:8>(v7057)
  t638 = extract<31:0>(v7120)
  t639 = (v7122 & 0x46dfb4)
  t640 = (v7125 + v7125)
  t641 = extract<31:0>((v7120 + v7118))
  t642 = (v7142 & 0xfffffff)
  t643 = -(v7133)
  t644 = (v7155 + extract<31:0>(v7120))
  t645 = (v7164 + 0x46dfb4)
  t646 = (v7173 & 0xfffffff)
  t647 = (extract<31:0>(v7203) & 0xca836f2)
  t648 = (v7147 - 0x46dfb4)
  t649 = (v7182 - v7147)
  t650 = (extract<31:0>(v7192) + extract<31:0>(v7233))
  t651 = extract<31:0>((v7253 + v7261))
  t652 = (v7263 & 0xfffffff)
  t653 = (v7263 - v7210)
  t654 = (v7276 - extract<31:0>(v7250))
  t655 = (0xfffffff & v7285)
  t656 = (v7268 - 0x6541b79)
  t657 = (v7252 & 0xfffffff)
  t658 = (v7294 - v7268)
  t659 = (v7210 | extract<31:0>(v7250))
  t660 = -(v7382)
  t661 = (v7390 & 0xfffffff)
  t662 = (((((((v7227 == 1) ? 0x1 : 0x0) & ((v7354 == 1) ? 0x1 : 0x0)) | ((v7341 == 1) ? 0x1 : 0x0)) + extract<7:0>(v7318)) - ((((((~(v7244) & ~(v7248)) == 1) ? 0x1 : 0x0) & ((v7404 == 1) ? 0x1 : 0x0)) | (((~(v7374) & ~(v7378)) == 1) ? 0x1 : 0x0)) | (extract<7:0>(v7325) & 0xd2))) + 0x69)
  t663 = zext<?>(v7462)
  t664 = extract<63:56>(v7494)
  t665 = extract<55:48>(v7494)
  t666 = extract<47:40>(v7494)
  t667 = extract<39:32>(v7494)
  t668 = extract<31:24>(v7494)
  t669 = extract<23:16>(v7494)
  t670 = extract<15:8>(v7494)
  t671 = (v8248 - v8237)
  t672 = ((extract<31:0>(v8255) + extract<31:0>(v4800)) + zext<?>(v8264))
  t673 = (v8840 - v8831)
  t674 = (extract<31:0>(v8849) + zext<?>(v8858))
  t675 = extract<63:56>(v8948)
  t676 = extract<55:48>(v8948)
  t677 = extract<47:40>(v8948)
  t678 = extract<39:32>(v8948)
  t679 = extract<31:24>(v8948)
  t680 = extract<23:16>(v8948)
  t681 = extract<15:8>(v8948)
  t682 = extract<63:56>(v9277)
  t683 = extract<55:48>(v9277)
  t684 = extract<47:40>(v9277)
  t685 = extract<39:32>(v9277)
  t686 = extract<31:24>(v9277)
  t687 = extract<23:16>(v9277)
  t688 = extract<15:8>(v9277)
  t689 = extract<63:56>(v8121)
  t690 = extract<55:48>(v8121)
  t691 = extract<47:40>(v8121)
  t692 = extract<39:32>(v8121)
  t693 = extract<31:24>(v8121)
  t694 = extract<23:16>(v8121)
  t695 = extract<15:8>(v8121)
  t696 = extract<63:56>(v8590)
  t697 = extract<55:48>(v8590)
  t698 = extract<47:40>(v8590)
  t699 = extract<39:32>(v8590)
  t700 = extract<31:24>(v8590)
  t701 = extract<23:16>(v8590)
  t702 = extract<15:8>(v8590)
  t703 = extract<63:56>(v9323)
  t704 = extract<55:48>(v9323)
  t705 = extract<47:40>(v9323)
  t706 = extract<39:32>(v9323)
  t707 = extract<31:24>(v9323)
  t708 = extract<23:16>(v9323)
  t709 = extract<15:8>(v9323)
  t710 = extract<63:56>(v9033)
  t711 = extract<55:48>(v9033)
  t712 = extract<47:40>(v9033)
  t713 = extract<39:32>(v9033)
  t714 = extract<31:24>(v9033)
  t715 = extract<23:16>(v9033)
  t716 = extract<15:8>(v9033)
  t717 = extract<63:56>(v9101)
  t718 = extract<55:48>(v9101)
  t719 = extract<47:40>(v9101)
  t720 = extract<39:32>(v9101)
  t721 = extract<31:24>(v9101)
  t722 = extract<23:16>(v9101)
  t723 = extract<15:8>(v9101)
  t724 = extract<63:56>(v9515)
  t725 = extract<55:48>(v9515)
  t726 = extract<47:40>(v9515)
  t727 = extract<39:32>(v9515)
  t728 = extract<31:24>(v9515)
  t729 = extract<23:16>(v9515)
  t730 = extract<15:8>(v9515)
  t731 = extract<63:56>(v9652)
  t732 = extract<55:48>(v9652)
  t733 = extract<47:40>(v9652)
  t734 = extract<39:32>(v9652)
  t735 = extract<31:24>(v9652)
  t736 = extract<23:16>(v9652)
  t737 = extract<15:8>(v9652)
  t738 = extract<63:56>(v9929)
  t739 = extract<55:48>(v9929)
  t740 = extract<47:40>(v9929)
  t741 = extract<39:32>(v9929)
  t742 = extract<31:24>(v9929)
  t743 = extract<23:16>(v9929)
  t744 = extract<15:8>(v9929)
  t745 = extract<63:56>(v9961)
  t746 = extract<55:48>(v9961)
  t747 = extract<47:40>(v9961)
  t748 = extract<39:32>(v9961)
  t749 = extract<31:24>(v9961)
  t750 = extract<23:16>(v9961)
  t751 = extract<15:8>(v9961)
  t752 = extract<63:56>(v9959)
  t753 = extract<55:48>(v9959)
  t754 = extract<47:40>(v9959)
  t755 = extract<39:32>(v9959)
  t756 = extract<31:24>(v9959)
  t757 = extract<23:16>(v9959)
  t758 = extract<15:8>(v9959)
  t759 = extract<7:0>(v10125)
  t760 = (0x2 * extract<7:0>(v10125))
  t761 = (0x3 * extract<7:0>(v10125))
  t762 = (0x4 * extract<7:0>(v10125))
  t763 = (0x5 * extract<7:0>(v10125))
  t764 = (0x6 * extract<7:0>(v10125))
  t765 = (0x7 * extract<7:0>(v10125))
  t766 = (0x8 * extract<7:0>(v10125))
  t767 = (0x9 * extract<7:0>(v10125))
  t768 = (0xa * extract<7:0>(v10125))
  t769 = (0xb * extract<7:0>(v10125))
  t770 = (0xc * extract<7:0>(v10125))
  t771 = (0xd * extract<7:0>(v10125))
  t772 = (0xe * extract<7:0>(v10125))
  t773 = (0xf * extract<7:0>(v10125))
  t774 = (0x10 * extract<7:0>(v10125))
  t775 = (0x11 * extract<7:0>(v10125))
  t776 = (0x12 * extract<7:0>(v10125))
  t777 = (0x13 * extract<7:0>(v10125))
  t778 = (0x14 * extract<7:0>(v10125))
  t779 = (0x15 * extract<7:0>(v10125))
  t780 = (0x16 * extract<7:0>(v10125))
  t781 = (0x17 * extract<7:0>(v10125))
  t782 = (0x18 * extract<7:0>(v10125))
  t783 = (0x19 * extract<7:0>(v10125))
  t784 = (0x1a * extract<7:0>(v10125))
  t785 = (0x1b * extract<7:0>(v10125))
  t786 = (0x1c * extract<7:0>(v10125))
  t787 = (0x1d * extract<7:0>(v10125))
  t788 = (0x1e * extract<7:0>(v10125))
  t789 = (0x1f * extract<7:0>(v10125))
  t790 = (0x20 * extract<7:0>(v10125))
  t791 = (0x21 * extract<7:0>(v10125))
  t792 = (0x22 * extract<7:0>(v10125))
  t793 = (0x23 * extract<7:0>(v10125))
  t794 = (0x24 * extract<7:0>(v10125))
  t795 = (0x25 * extract<7:0>(v10125))
  t796 = (0x26 * extract<7:0>(v10125))
  t797 = (0x27 * extract<7:0>(v10125))
  t798 = (0x28 * extract<7:0>(v10125))
  t799 = (0x29 * extract<7:0>(v10125))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140ff9c63: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141b0a7b7: mov rbp, rsp
    rbp = v2770;

    // 0x141b0a7c1: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x141b0a7cc: mov rax, qword ptr [r12 + 0x150]
    rax = v2403;

    // 0x141b0a7d8: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x141b0a7ed: add rdx, rax
    rdx = t1;

    // 0x141b0a7f7: mov rcx, rax
    rcx = v2837;

    // 0x141b0a7fa: mov r10, rax
    r10 = v2837;

    // 0x141b0a7fd: sub rcx, rdx
    rcx = t2;

    // 0x141b0a80a: add rax, rcx
    rax = t3;

    // 0x141b0a84d: mov rcx, qword ptr [r12 + 8]
    rcx = v2048;

    // 0x141b0a870: mov rsi, rcx
    rsi = v2967;

    // 0x141b0a877: add rax, rdx
    rax = v2829;

    // 0x141b0a894: mov rdx, qword ptr [r12 + 0x88]
    rdx = v2058;

    // 0x141b0a8a3: imul rcx, rdx
    rcx = t4;

    // 0x141b0a8a7: add rcx, qword ptr [r12 + 0xf8]
    rcx = t5;

    // 0x141b0a8b3: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2054;

    // 0x141b0a8bf: mov r15, qword ptr [r12 + 0xa8]
    r15 = v2315;

    // 0x141b0a8c7: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x141b0a8d6: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x141b0a8e5: mov rcx, qword ptr [r12 + 0x100]
    rcx = v2055;

    // 0x141b0a8f1: mov r11, qword ptr [r12 + 0x120]
    r11 = v2057;

    // 0x141b0a8f9: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x141b0a908: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x141b0a932: mov r9, r10
    r9 = v2841;

    // 0x141b0a935: mov rdi, r10
    rdi = v2841;

    // 0x141b0a938: sub r9, r11
    r9 = t6;

    // 0x141b0a93b: mov rdx, r9
    rdx = v3148;

    // 0x141b0a93e: sub rdx, r8
    rdx = t7;

    // 0x141b0a94b: add r10, rdx
    r10 = t8;

    // 0x141b0a952: mov rsi, r11
    rsi = v3103;

    // 0x141b0a955: add r8, r11
    r8 = t9;

    // 0x141b0a958: add r8, r10
    r8 = v3182;

    // 0x141b0a960: mov ebx, esi
    rbx = t10;

    // 0x141b0a962: and ebx, ecx
    rbx = t11;

    // 0x141b0a964: lea r10d, [rax + r11]
    r10 = t12;

    // 0x141b0a968: and r10d, ecx
    r10 = t13;

    // 0x141b0a96b: lea edx, [rax + r11]
    rdx = t14;

    // 0x141b0a96f: add edx, 0x18
    rdx = t15;

    // 0x141b0a972: and edx, ecx
    rdx = t16;

    // 0x141b0a974: mov rax, r11
    rax = v3103;

    // 0x141b0a977: shr rax, 0x18
    rax = t17;

    // 0x141b0a97b: mov r11d, eax
    r11 = t18;

    // 0x141b0a97e: and r11d, ecx
    r11 = t19;

    // 0x141b0a987: seta r14b
    r14 = t20;

    // 0x141b0a98b: lea ebx, [r14 + rax]
    rbx = t21;

    // 0x141b0a98f: and ebx, ecx
    rbx = t22;

    // 0x141b0a994: adc r14d, eax
    r14 = t23;

    // 0x141b0a997: mov eax, r14d
    rax = t23;

    // 0x141b0a99a: shl r14, 0x18
    r14 = t24;

    // 0x141b0a99e: or rdx, r14
    rdx = t25;

    // 0x141b0a9a1: and eax, ecx
    rax = t26;

    // 0x141b0a9a3: mov r10, rsi
    r10 = v3180;

    // 0x141b0a9a6: shr r10, 0x30
    r10 = t27;

    // 0x141b0a9b0: seta r14b
    r14 = t28;

    // 0x141b0a9b6: adc r14w, r10w
    r14 = t29;

    // 0x141b0a9ba: movzx r10d, r14w
    r10 = t30;

    // 0x141b0a9be: shl r10, 0x30
    r10 = t31;

    // 0x141b0a9cc: and rdx, rax
    rdx = t32;

    // 0x141b0a9cf: or rdx, r10
    rdx = t33;

    // 0x141b0a9ed: mov r8, rsi
    r8 = v3180;

    // 0x141b0a9f0: mov rcx, rsi
    rcx = v3180;

    // 0x141b0a9f3: mov rax, rdi
    rax = v3146;

    // 0x141b0a9f6: sub r8, rdi
    r8 = t34;

    // 0x141b0a9f9: add r8, rdx
    r8 = t35;

    // 0x141b0aa06: add r10, r8
    r10 = t36;

    // 0x141b0aa09: mov rdi, qword ptr [rbp - 0x18]
    rdi = v2922;

    // 0x141b0aa0d: imul r10, rdi
    r10 = v3446;

    // 0x141b0aa11: mov rbx, r15
    rbx = v3062;

    // 0x141b0aa14: mov rdx, r15
    rdx = v3062;

    // 0x141b0aa2e: sub r8, r10
    r8 = t37;

    // 0x141b0aa3b: add rdx, r8
    rdx = t38;

    // 0x141b0aa3e: mov r11, qword ptr [rbp - 0x10]
    r11 = v2892;

    // 0x141b0aa46: add rdx, r10
    rdx = v3456;

    // 0x141b0aa55: mov r14, r13
    r14 = v2818;

    // 0x141b0aa80: lea r8, [rdx + rbp]
    r8 = t39;

    // 0x141b0aa84: add r8, -0x88
    r8 = t40;

    // 0x141b0aa8b: neg rdx
    rdx = t41;

    // 0x141b0aa9c: imul r10, rcx
    r10 = t42;

    // 0x141b0aaa7: mov r13, rcx
    r13 = v3424;

    // 0x141b0aab1: mov r15, qword ptr [rbp - 0x98]
    r15 = v3049;

    // 0x141b0aab8: sub r10, r15
    r10 = t43;

    // 0x141b0aabf: add r10, r15
    r10 = v3641;

    // 0x141b0aad6: mov r15, rbx
    r15 = v3460;

    // 0x141b0aae9: mov rsi, qword ptr [rbp - 0x20]
    rsi = v2967;

    // 0x141b0aaf1: add r10, rdx
    r10 = v3683;

    // 0x141b0ab12: mov r8, rdx
    r8 = v3727;

    // 0x141b0ab31: or r10, r8
    r10 = v3742;

    // 0x141b0ab36: mov r8, rdx
    r8 = v3727;

    // 0x141b0ab5a: or r10, rax
    r10 = v3844;

    // 0x141b0ab6a: sub r9, rbx
    r9 = t44;

    // 0x141b0ab77: add r8, r9
    r8 = t45;

    // 0x141b0ab81: mov rax, r9
    rax = v3894;

    // 0x141b0ab93: add rbx, r13
    rbx = t46;

    // 0x141b0ab96: add rbx, r8
    rbx = v3925;

    // 0x141b0aba6: mov rax, qword ptr [rbp - 0x28]
    rax = v3464;

    // 0x141b0abba: imul r8, rdi
    r8 = v3962;

    // 0x141b0abe5: mov rdx, r15
    rdx = v3691;

    // 0x141b0abef: mov rax, r9
    rax = v3894;

    // 0x141b0abf5: mov r9, r13
    r9 = v4034;

    // 0x141b0ac04: add rcx, r11
    rcx = v4052;

    // 0x141b0ac0b: sub r9, r11
    r9 = v4044;

    // 0x141b0ac2f: mov rsi, qword ptr [rbp - 0x80]
    rsi = v3030;

    // 0x141b0ac33: mov r12, rsi
    r12 = v4115;

    // 0x141b0ac36: xor r12, r15
    r12 = t47;

    // 0x141b0ac39: imul r12, r15
    r12 = t48;

    // 0x141b0ac3d: mov rcx, r12
    rcx = v4126;

    // 0x141b0ac40: shr rcx, 0x3c
    rcx = t49;

    // 0x141b0ac44: mov rdx, r12
    rdx = v4126;

    // 0x141b0ac47: shr rdx, 0x20
    rdx = t50;

    // 0x141b0ac4b: shr rdx, cl
    rdx = t51;

    // 0x141b0ac5b: xor rdx, r12
    rdx = t52;

    // 0x141b0ac5e: imul rdx, r15
    rdx = t53;

    // 0x141b0ac6c: mov r15, rsi
    r15 = v4115;

    // 0x141b0ac6f: xor r15, r11
    r15 = t54;

    // 0x141b0ac72: imul r15, r11
    r15 = t55;

    // 0x141b0ac76: mov rcx, r15
    rcx = v4187;

    // 0x141b0ac79: shr rcx, 0x3c
    rcx = t56;

    // 0x141b0ac7d: mov r12, r15
    r12 = v4187;

    // 0x141b0ac80: shr r12, 0x20
    r12 = t57;

    // 0x141b0ac84: shr r12, cl
    r12 = t58;

    // 0x141b0ac87: xor r12, r15
    r12 = t59;

    // 0x141b0ac8a: imul r12, r11
    r12 = t60;

    // 0x141b0ac8e: xor r12, rdx
    r12 = t61;

    // 0x141b0ac9b: xor r15, r12
    r15 = t62;

    // 0x141b0aca8: mov rax, rsi
    rax = v4115;

    // 0x141b0acab: xor rax, r11
    rax = t63;

    // 0x141b0acae: imul rax, r11
    rax = t64;

    // 0x141b0acb2: mov rcx, rax
    rcx = v4254;

    // 0x141b0acb5: shr rcx, 0x3c
    rcx = t65;

    // 0x141b0acb9: mov r12, rax
    r12 = v4254;

    // 0x141b0acbc: shr r12, 0x20
    r12 = t66;

    // 0x141b0acc0: shr r12, cl
    r12 = t67;

    // 0x141b0acc3: xor r12, rax
    r12 = t68;

    // 0x141b0acc6: imul r12, r11
    r12 = t69;

    // 0x141b0acce: xor r12, rdx
    r12 = t70;

    // 0x141b0acdb: xor rax, r12
    rax = t71;

    // 0x141b0ace1: or rax, r15
    rax = t72;

    // 0x141b0ace4: sete r11b
    r11 = t73;

    // 0x141b0acf2: xor rsi, rax
    rsi = t74;

    // 0x141b0acf5: imul rsi, rax
    rsi = t75;

    // 0x141b0acf9: mov rcx, rsi
    rcx = v4346;

    // 0x141b0acfc: shr rcx, 0x3c
    rcx = t76;

    // 0x141b0ad00: mov r12, rsi
    r12 = v4346;

    // 0x141b0ad03: shr r12, 0x20
    r12 = t77;

    // 0x141b0ad07: shr r12, cl
    r12 = t78;

    // 0x141b0ad0a: xor r12, rsi
    r12 = t79;

    // 0x141b0ad0d: imul r12, rax
    r12 = t80;

    // 0x141b0ad11: xor r12, rdx
    r12 = t81;

    // 0x141b0ad26: sete al
    rax = t82;

    // 0x141b0ad29: and eax, r11d
    rax = t83;

    // 0x141b0ad2c: imul r8, rax
    r8 = t84;

    // 0x141b0ad30: mov rdx, rax
    rdx = v4408;

    // 0x141b0ad37: add r8, r9
    r8 = t85;

    // 0x141b0ad47: mov rsi, qword ptr [rbp - 0x28]
    rsi = v3464;

    // 0x141b0ad6b: imul rcx, qword ptr [rbp - 0x18]
    rcx = v4461;

    // 0x141b0ad8d: mov r15, qword ptr [rbp - 0x10]
    r15 = v2892;

    // 0x141b0ad95: add rdi, r9
    rdi = v4510;

    // 0x141b0ad9f: sub r13, r9
    r13 = v4518;

    // 0x141b0adc0: imul rcx, rdx
    rcx = t86;

    // 0x141b0adc4: add rcx, r13
    rcx = t87;

    // 0x141b0adc7: mov r11, rcx
    r11 = v4590;

    // 0x141b0ae0c: sub rax, rsi
    rax = v4660;

    // 0x141b0ae23: add rcx, rsi
    rcx = v4686;

    // 0x141b0ae33: mov rcx, qword ptr [rbp - 0x30]
    rcx = v3576;

    // 0x141b0ae3b: add rax, r9
    rax = v4704;

    // 0x141b0ae5b: mov rdi, qword ptr [rbp - 0x90]
    rdi = v3013;

    // 0x141b0ae62: mov rax, rdi
    rax = v4758;

    // 0x141b0ae65: and rax, r11
    rax = t88;

    // 0x141b0ae68: mov rdx, qword ptr [rbp - 0x38]
    rdx = v2805;

    // 0x141b0ae6c: mov rcx, rdx
    rcx = v4769;

    // 0x141b0ae6f: neg rcx
    rcx = t89;

    // 0x141b0ae72: and rcx, r11
    rcx = t90;

    // 0x141b0ae75: mov rsi, rdi
    rsi = v4758;

    // 0x141b0ae78: sub rsi, rdx
    rsi = t91;

    // 0x141b0ae7b: mov r9, rdi
    r9 = v4758;

    // 0x141b0ae7e: shr r9, 0x29
    r9 = t92;

    // 0x141b0ae89: shr rdx, 0x29
    rdx = t93;

    // 0x141b0ae8d: and rsi, r11
    rsi = t94;

    // 0x141b0ae93: adc r9d, 0
    r9 = t95;

    // 0x141b0ae9b: adc r9d, -1
    r9 = t96;

    // 0x141b0ae9f: sub r9d, edx
    r9 = t97;

    // 0x141b0aea2: shl r9, 0x29
    r9 = t98;

    // 0x141b0aea6: or r9, rsi
    r9 = t99;

    // 0x141b0aeb3: mov rsi, r9
    rsi = v4882;

    // 0x141b0aeb6: mov rdx, r9
    rdx = v4882;

    // 0x141b0aeb9: xor rsi, rax
    rsi = t100;

    // 0x141b0aebc: imul rsi, rax
    rsi = t101;

    // 0x141b0aec0: mov rcx, rsi
    rcx = v4902;

    // 0x141b0aec3: shr rcx, 0x3c
    rcx = t102;

    // 0x141b0aec7: mov rdi, rsi
    rdi = v4902;

    // 0x141b0aeca: shr rdi, 0x20
    rdi = t103;

    // 0x141b0aece: shr rdi, cl
    rdi = t104;

    // 0x141b0aed1: xor rdi, rsi
    rdi = t105;

    // 0x141b0aed4: imul rdi, rax
    rdi = t106;

    // 0x141b0aed8: mov r15, rdi
    r15 = v4938;

    // 0x141b0aee5: xor r9, rsi
    r9 = t107;

    // 0x141b0aee8: imul r9, rsi
    r9 = t108;

    // 0x141b0aeec: mov rcx, r9
    rcx = v4953;

    // 0x141b0aeef: shr rcx, 0x3c
    rcx = t109;

    // 0x141b0aef3: mov r14, r9
    r14 = v4953;

    // 0x141b0aef6: shr r14, 0x20
    r14 = t110;

    // 0x141b0aefa: shr r14, cl
    r14 = t111;

    // 0x141b0af07: mov r13, qword ptr [rbp - 0x68]
    r13 = v3090;

    // 0x141b0af0b: mov r11, r13
    r11 = v4984;

    // 0x141b0af0e: xor r11, rax
    r11 = t112;

    // 0x141b0af11: imul r11, rax
    r11 = t113;

    // 0x141b0af15: mov rcx, r11
    rcx = v4995;

    // 0x141b0af18: shr rcx, 0x3c
    rcx = t114;

    // 0x141b0af1c: mov rdi, r11
    rdi = v4995;

    // 0x141b0af1f: shr rdi, 0x20
    rdi = t115;

    // 0x141b0af23: shr rdi, cl
    rdi = t116;

    // 0x141b0af26: xor r14, r9
    r14 = t117;

    // 0x141b0af29: imul r14, rsi
    r14 = t118;

    // 0x141b0af2d: xor rdi, r11
    rdi = t119;

    // 0x141b0af30: imul rdi, rax
    rdi = t120;

    // 0x141b0af3e: mov r9, r13
    r9 = v4984;

    // 0x141b0af41: xor r9, rax
    r9 = t121;

    // 0x141b0af44: imul r9, rax
    r9 = t122;

    // 0x141b0af48: mov rcx, r9
    rcx = v5057;

    // 0x141b0af4b: shr rcx, 0x3c
    rcx = t123;

    // 0x141b0af4f: mov rsi, r9
    rsi = v5057;

    // 0x141b0af52: shr rsi, 0x20
    rsi = t124;

    // 0x141b0af56: shr rsi, cl
    rsi = t125;

    // 0x141b0af59: xor rsi, r9
    rsi = t126;

    // 0x141b0af5c: imul rsi, rax
    rsi = t127;

    // 0x141b0af60: xor rsi, rdi
    rsi = t128;

    // 0x141b0af6d: mov r9, r13
    r9 = v4984;

    // 0x141b0af70: mov r12, r13
    r12 = v4984;

    // 0x141b0af73: xor r9, rax
    r9 = t129;

    // 0x141b0af76: imul r9, rax
    r9 = t130;

    // 0x141b0af7a: mov rcx, r9
    rcx = v5117;

    // 0x141b0af7d: shr rcx, 0x3c
    rcx = t131;

    // 0x141b0af81: mov r11, r9
    r11 = v5117;

    // 0x141b0af84: shr r11, 0x20
    r11 = t132;

    // 0x141b0af88: shr r11, cl
    r11 = t133;

    // 0x141b0af95: xor rcx, rsi
    rcx = t134;

    // 0x141b0af98: xor r11, r9
    r11 = t135;

    // 0x141b0af9b: imul r11, rax
    r11 = t136;

    // 0x141b0af9f: xor r11, rdi
    r11 = t137;

    // 0x141b0afac: xor rax, r11
    rax = t138;

    // 0x141b0afaf: xor r15, r14
    r15 = t139;

    // 0x141b0afc3: add r13, r15
    r13 = t140;

    // 0x141b0afc8: or rax, rcx
    rax = t141;

    // 0x141b0afcb: sete sil
    rsi = t142;

    // 0x141b0afd9: mov r9, r12
    r9 = v5108;

    // 0x141b0afdc: xor r9, rax
    r9 = t143;

    // 0x141b0afdf: imul r9, rax
    r9 = t144;

    // 0x141b0afe3: mov rcx, r9
    rcx = v5237;

    // 0x141b0afe6: shr rcx, 0x3c
    rcx = t145;

    // 0x141b0afea: mov r11, r9
    r11 = v5237;

    // 0x141b0afed: shr r11, 0x20
    r11 = t146;

    // 0x141b0aff1: shr r11, cl
    r11 = t147;

    // 0x141b0aff4: xor r11, r9
    r11 = t148;

    // 0x141b0aff7: imul r11, rax
    r11 = t149;

    // 0x141b0affb: xor r11, rdi
    r11 = t150;

    // 0x141b0b00d: sete cl
    rcx = t151;

    // 0x141b0b010: mov r11, rcx
    r11 = v5301;

    // 0x141b0b01d: mov r9, rdx
    r9 = v4893;

    // 0x141b0b020: xor r9, rax
    r9 = t152;

    // 0x141b0b023: imul r9, rax
    r9 = t153;

    // 0x141b0b027: mov rcx, r9
    rcx = v5316;

    // 0x141b0b02a: shr rcx, 0x3c
    rcx = t154;

    // 0x141b0b02e: mov rdi, r9
    rdi = v5316;

    // 0x141b0b031: shr rdi, 0x20
    rdi = t155;

    // 0x141b0b035: shr rdi, cl
    rdi = t156;

    // 0x141b0b038: and r11d, esi
    r11 = t157;

    // 0x141b0b03f: xor rdi, r9
    rdi = t158;

    // 0x141b0b042: imul rdi, rax
    rdi = t159;

    // 0x141b0b046: xor rdi, r14
    rdi = t160;

    // 0x141b0b053: mov rsi, rdx
    rsi = v4893;

    // 0x141b0b056: mov r15, rdx
    r15 = v4893;

    // 0x141b0b060: xor rsi, rax
    rsi = t161;

    // 0x141b0b063: imul rsi, rax
    rsi = t162;

    // 0x141b0b067: mov rcx, rsi
    rcx = v5406;

    // 0x141b0b06a: shr rcx, 0x3c
    rcx = t163;

    // 0x141b0b06e: mov r9, rsi
    r9 = v5406;

    // 0x141b0b071: shr r9, 0x20
    r9 = t164;

    // 0x141b0b075: shr r9, cl
    r9 = t165;

    // 0x141b0b082: xor rcx, rdi
    rcx = t166;

    // 0x141b0b085: xor r9, rsi
    r9 = t167;

    // 0x141b0b088: imul r9, rax
    r9 = t168;

    // 0x141b0b08c: xor r9, r14
    r9 = t169;

    // 0x141b0b099: xor rax, r9
    rax = t170;

    // 0x141b0b09e: or rax, rcx
    rax = t171;

    // 0x141b0b0a1: mov rax, qword ptr [rbp - 0x50]
    rax = v3906;

    // 0x141b0b0b1: sete dil
    rdi = t172;

    // 0x141b0b0bf: mov rsi, r15
    rsi = v5386;

    // 0x141b0b0c2: xor rsi, rax
    rsi = t173;

    // 0x141b0b0c5: imul rsi, rax
    rsi = t174;

    // 0x141b0b0c9: mov rcx, rsi
    rcx = v5513;

    // 0x141b0b0cc: shr rcx, 0x3c
    rcx = t175;

    // 0x141b0b0d0: mov r9, rsi
    r9 = v5513;

    // 0x141b0b0d3: shr r9, 0x20
    r9 = t176;

    // 0x141b0b0d7: shr r9, cl
    r9 = t177;

    // 0x141b0b0e8: xor r9, rsi
    r9 = t178;

    // 0x141b0b0eb: imul r9, rax
    r9 = t179;

    // 0x141b0b0ef: xor r9, r14
    r9 = t180;

    // 0x141b0b101: sete cl
    rcx = t181;

    // 0x141b0b104: mov r10, rcx
    r10 = v5584;

    // 0x141b0b111: mov r14, qword ptr [rbp - 0x40]
    r14 = v3727;

    // 0x141b0b115: mov rsi, r14
    rsi = v5590;

    // 0x141b0b118: xor rsi, rax
    rsi = v5588;

    // 0x141b0b11f: mov rcx, rsi
    rcx = v5601;

    // 0x141b0b126: mov r9, rsi
    r9 = v5601;

    // 0x141b0b12d: shr r9, cl
    r9 = v5616;

    // 0x141b0b130: and r10d, edi
    r10 = t182;

    // 0x141b0b133: mov rdx, r10
    rdx = v5631;

    // 0x141b0b14e: mov rdi, r14
    rdi = v5590;

    // 0x141b0b151: xor rdi, rsi
    rdi = v5662;

    // 0x141b0b158: mov rcx, rdi
    rcx = v5673;

    // 0x141b0b15f: mov rax, rdi
    rax = v5673;

    // 0x141b0b18a: mov r9, r14
    r9 = v5590;

    // 0x141b0b18d: xor r9, rdi
    r9 = v5729;

    // 0x141b0b194: mov rcx, r9
    rcx = v5740;

    // 0x141b0b19b: mov r10, r9
    r10 = v5740;

    // 0x141b0b1bc: mov rdi, rdx
    rdi = v5638;

    // 0x141b0b1bf: or rdi, r11
    rdi = t183;

    // 0x141b0b1c6: imul r13, rdi
    r13 = t184;

    // 0x141b0b1ca: mov r15, qword ptr [rbp - 0x18]
    r15 = v2922;

    // 0x141b0b1d1: mov r12, qword ptr [rbp - 0x70]
    r12 = v3541;

    // 0x141b0b1e2: sub rdi, r13
    rdi = t185;

    // 0x141b0b1e8: imul rdi, rdx
    rdi = v5835;

    // 0x141b0b1ec: mov rbx, rdx
    rbx = v5843;

    // 0x141b0b204: mov r10, r14
    r10 = v5590;

    // 0x141b0b207: xor r10, r9
    r10 = v5871;

    // 0x141b0b20e: mov rcx, r10
    rcx = v5882;

    // 0x141b0b215: mov r11, r10
    r11 = v5882;

    // 0x141b0b23b: mov rcx, qword ptr [rbp - 0x48]
    rcx = v4058;

    // 0x141b0b246: mov r9, rdx
    r9 = v5957;

    // 0x141b0b253: xor r14, r8
    r14 = v5961;

    // 0x141b0b25a: mov rcx, r14
    rcx = v5970;

    // 0x141b0b261: mov rdx, r14
    rdx = v5970;

    // 0x141b0b283: add rdi, r13
    rdi = t186;

    // 0x141b0b286: mov rax, rdx
    rax = v6019;

    // 0x141b0b289: sub rax, rdi
    rax = t187;

    // 0x141b0b296: add rdx, rax
    rdx = t188;

    // 0x141b0b29d: mov r11, r9
    r11 = v6001;

    // 0x141b0b2a4: add rdx, rdi
    rdx = v6037;

    // 0x141b0b2b1: mov rdi, r10
    rdi = v5955;

    // 0x141b0b2b4: xor rdi, rsi
    rdi = v6090;

    // 0x141b0b2bb: mov rcx, rdi
    rcx = v6101;

    // 0x141b0b2c2: mov rax, rdi
    rax = v6101;

    // 0x141b0b2d6: mov r9, r10
    r9 = v5955;

    // 0x141b0b2d9: mov r15, r10
    r15 = v5955;

    // 0x141b0b2dc: xor r9, r8
    r9 = v6130;

    // 0x141b0b2e3: mov rcx, r9
    rcx = v6143;

    // 0x141b0b2ea: mov r10, r9
    r10 = v6143;

    // 0x141b0b31c: mov r8, r15
    r8 = v6134;

    // 0x141b0b31f: xor r8, rdi
    r8 = v6210;

    // 0x141b0b326: mov rcx, r8
    rcx = v6221;

    // 0x141b0b32d: mov r9, r8
    r9 = v6221;

    // 0x141b0b351: mov r10, qword ptr [rbp - 0x10]
    r10 = v2892;

    // 0x141b0b362: sub r13, rdx
    r13 = t189;

    // 0x141b0b388: mov r8, r15
    r8 = v6134;

    // 0x141b0b38b: xor r8, rdi
    r8 = v6335;

    // 0x141b0b392: mov rcx, r8
    rcx = v6346;

    // 0x141b0b399: mov r9, r8
    r9 = v6346;

    // 0x141b0b3c9: mov r9, rcx
    r9 = v6427;

    // 0x141b0b3d6: mov r8, r15
    r8 = v6134;

    // 0x141b0b3d9: xor r8, rdi
    r8 = v6431;

    // 0x141b0b3e0: mov rcx, r8
    rcx = v6442;

    // 0x141b0b3e7: mov r10, r8
    r10 = v6442;

    // 0x141b0b3f8: mov r14, r9
    r14 = v6473;

    // 0x141b0b410: mov rsi, r10
    rsi = v6504;

    // 0x141b0b413: sub rsi, rdx
    rsi = t190;

    // 0x141b0b416: sub rsi, r13
    rsi = v6524;

    // 0x141b0b423: mov r12, r15
    r12 = v6134;

    // 0x141b0b426: mov r9, r15
    r9 = v6134;

    // 0x141b0b429: xor r9, r8
    r9 = v6540;

    // 0x141b0b430: mov rcx, r9
    rcx = v6553;

    // 0x141b0b437: mov rdi, r9
    rdi = v6553;

    // 0x141b0b43e: shr rdi, cl
    rdi = v6568;

    // 0x141b0b44b: add rax, rsi
    rax = t191;

    // 0x141b0b45f: mov r9, r15
    r9 = v6134;

    // 0x141b0b462: xor r9, r8
    r9 = v6603;

    // 0x141b0b469: mov rcx, r9
    rcx = v6614;

    // 0x141b0b470: mov rsi, r9
    rsi = v6614;

    // 0x141b0b48e: mov r9, r15
    r9 = v6134;

    // 0x141b0b491: xor r9, r8
    r9 = v6661;

    // 0x141b0b498: mov rcx, r9
    rcx = v6672;

    // 0x141b0b49f: mov r10, r9
    r10 = v6672;

    // 0x141b0b4d0: mov r10, rsi
    r10 = v6737;

    // 0x141b0b4e4: mov r8, r15
    r8 = v6134;

    // 0x141b0b4e7: xor r8, rsi
    r8 = v6757;

    // 0x141b0b4ee: mov rcx, r8
    rcx = v6768;

    // 0x141b0b4f5: mov r9, r8
    r9 = v6768;

    // 0x141b0b532: mov rsi, qword ptr [rbp - 0x30]
    rsi = v3576;

    // 0x141b0b538: mov r9, rcx
    r9 = v6861;

    // 0x141b0b53b: mov r10, qword ptr [rbp - 0x20]
    r10 = v4408;

    // 0x141b0b550: mov rdi, qword ptr [rbp - 0x80]
    rdi = v3030;

    // 0x141b0b554: xor rdi, rsi
    rdi = t192;

    // 0x141b0b557: imul rdi, rsi
    rdi = t193;

    // 0x141b0b55b: mov rcx, rdi
    rcx = v6901;

    // 0x141b0b55e: shr rcx, 0x3c
    rcx = t194;

    // 0x141b0b562: mov r8, rdi
    r8 = v6901;

    // 0x141b0b565: shr r8, 0x20
    r8 = t195;

    // 0x141b0b569: shr r8, cl
    r8 = t196;

    // 0x141b0b56c: xor r8, rdi
    r8 = t197;

    // 0x141b0b56f: imul r8, rsi
    r8 = t198;

    // 0x141b0b573: xor r8, qword ptr [rbp - 0x58]
    r8 = t199;

    // 0x141b0b57b: add rcx, rdx
    rcx = v6082;

    // 0x141b0b57e: sub r8, rdx
    r8 = t200;

    // 0x141b0b581: sub r8, r13
    r8 = v6958;

    // 0x141b0b584: sub r8, rax
    r8 = v6966;

    // 0x141b0b591: sub rax, rcx
    rax = t201;

    // 0x141b0b598: mov r13, r9
    r13 = v6868;

    // 0x141b0b59f: sub r8, rax
    r8 = v6974;

    // 0x141b0b5ac: add rdx, r8
    rdx = t202;

    // 0x141b0b5af: add rcx, qword ptr [rbp - 0xa8]
    rcx = t203;

    // 0x141b0b5b6: add rcx, rax
    rcx = v7027;

    // 0x141b0b5c3: add rax, rcx
    rax = t204;

    // 0x141b0b5ca: add rax, rdx
    rax = v7045;

    // 0x141b0b5d1: mov rax, r15
    rax = v6134;

    // 0x141b0b5d4: mov r15, qword ptr [rbp - 0x78]
    r15 = v2935;

    // 0x141b0b5d8: sub rax, r15
    rax = t205;

    // 0x141b0b5db: or r11, rbx
    r11 = v5849;

    // 0x141b0b5e2: imul rax, r11
    rax = v7080;

    // 0x141b0b5e6: add r15, rax
    r15 = t206;

    // 0x141b0b5ee: mov rdi, qword ptr [rbp - 0x68]
    rdi = v3090;

    // 0x141b0b5f2: mov edx, edi
    rdx = t207;

    // 0x141b0b5f4: and edx, esi
    rdx = t208;

    // 0x141b0b5f6: add edx, edx
    rdx = t209;

    // 0x141b0b5f8: lea ebx, [rdi + rsi]
    rbx = t210;

    // 0x141b0b600: and ebx, ecx
    rbx = t211;

    // 0x141b0b602: neg edx
    rdx = t212;

    // 0x141b0b604: add edx, edi
    rdx = t213;

    // 0x141b0b606: add edx, 0x46dfb4
    rdx = t214;

    // 0x141b0b60c: and edx, ecx
    rdx = t215;

    // 0x141b0b60e: mov r9, rdi
    r9 = v7120;

    // 0x141b0b611: shr r9, 0x1c
    r9 = t216;

    // 0x141b0b615: mov r8, rdi
    r8 = v7120;

    // 0x141b0b618: mov r14, rdi
    r14 = v7120;

    // 0x141b0b61b: shr r8, 0x1b
    r8 = t217;

    // 0x141b0b61f: and r8d, 0xca836f2
    r8 = t218;

    // 0x141b0b62a: setb dil
    rdi = t219;

    // 0x141b0b632: seta sil
    rsi = t220;

    // 0x141b0b636: add r9d, edi
    r9 = t221;

    // 0x141b0b63f: lea r10d, [r9 + r11]
    r10 = t222;

    // 0x141b0b643: mov ebx, r10d
    rbx = t222;

    // 0x141b0b646: and ebx, ecx
    rbx = t223;

    // 0x141b0b648: sub r10d, r8d
    r10 = t224;

    // 0x141b0b64b: sub r10d, esi
    r10 = t225;

    // 0x141b0b64e: and ecx, r10d
    rcx = t226;

    // 0x141b0b651: shl r10, 0x1c
    r10 = t227;

    // 0x141b0b655: or rdx, r10
    rdx = t228;

    // 0x141b0b658: mov r10, r14
    r10 = v7201;

    // 0x141b0b65b: shr r10, 0x38
    r10 = t229;

    // 0x141b0b65f: shr r14, 0x37
    r14 = t230;

    // 0x141b0b663: and r14b, 0xd2
    r14 = t231;

    // 0x141b0b66a: setb r11b
    r11 = t232;

    // 0x141b0b675: sete r9b
    r9 = t233;

    // 0x141b0b679: and dil, r9b
    rdi = t234;

    // 0x141b0b67c: or dil, r11b
    rdi = t235;

    // 0x141b0b681: seta cl
    rcx = t236;

    // 0x141b0b684: or r8d, esi
    r8 = t237;

    // 0x141b0b687: neg r8d
    r8 = t238;

    // 0x141b0b691: sete bl
    rbx = t239;

    // 0x141b0b694: and sil, bl
    rsi = t240;

    // 0x141b0b697: or sil, cl
    rsi = t241;

    // 0x141b0b69a: or sil, r14b
    rsi = t242;

    // 0x141b0b69d: add dil, r10b
    rdi = t243;

    // 0x141b0b6a0: sub dil, sil
    rdi = t244;

    // 0x141b0b6ad: and rcx, rdx
    rcx = t245;

    // 0x141b0b6b0: add dil, 0x69
    rdi = t246;

    // 0x141b0b6b4: movzx edx, dil
    rdx = t247;

    // 0x141b0b6b8: shl rdx, 0x38
    rdx = t248;

    // 0x141b0b6bc: or rcx, rdx
    rcx = t249;

    // 0x141b0b6bf: mov rdx, r15
    rdx = v7110;

    // 0x141b0b6c2: sub rcx, r15
    rcx = t250;

    // 0x141b0b6ca: add rdx, rcx
    rdx = v7480;

    // 0x141b0b6d1: add rcx, rax
    rcx = v7106;

    // 0x141b0b6d4: mov rax, r13
    rax = v6996;

    // 0x141b0b6d7: or rax, qword ptr [rbp - 0x10]
    rax = v6473;

    // 0x141b0b6e2: neg rcx
    rcx = t251;

    // 0x141b0b717: mov rdi, r12
    rdi = v6542;

    // 0x141b0b724: mov rax, r12
    rax = v6542;

    // 0x141b0b755: mov r13, r12
    r13 = v6542;

    // 0x141b0b762: mov r9, r12
    r9 = v6542;

    // 0x141b0b7c1: mov rdi, r12
    rdi = v6542;

    // 0x141b0b7fb: btr r11, 0x3f
    r11 = v7888;

    // 0x141b0b800: mov rax, qword ptr [rbp - 0x78]
    rax = v7494;

    // 0x141b0b804: sub r11, rax
    r11 = t252;

    // 0x141b0b807: add rax, rcx
    rax = v8018;

    // 0x141b0b80a: sub r11, rcx
    r11 = v8020;

    // 0x141b0b819: add r11, rcx
    r11 = v8036;

    // 0x141b0b82b: mov r9, qword ptr [rbp - 0xd8]
    r9 = v4893;

    // 0x141b0b832: mov rdi, r9
    rdi = v8081;

    // 0x141b0b835: xor rdi, rdx
    rdi = t253;

    // 0x141b0b838: imul rdi, rdx
    rdi = t254;

    // 0x141b0b83c: mov rcx, rdi
    rcx = v8092;

    // 0x141b0b83f: shr rcx, 0x3c
    rcx = t255;

    // 0x141b0b843: mov rsi, rdi
    rsi = v8092;

    // 0x141b0b846: shr rsi, 0x20
    rsi = t256;

    // 0x141b0b84a: shr rsi, cl
    rsi = t257;

    // 0x141b0b84d: add r11, rax
    r11 = v8028;

    // 0x141b0b85a: xor r9, rax
    r9 = t258;

    // 0x141b0b85d: imul r9, rax
    r9 = t259;

    // 0x141b0b861: mov rcx, r9
    rcx = v8138;

    // 0x141b0b864: shr rcx, 0x3c
    rcx = t260;

    // 0x141b0b868: mov r8, r9
    r8 = v8138;

    // 0x141b0b86b: shr r8, 0x20
    r8 = t261;

    // 0x141b0b86f: shr r8, cl
    r8 = t262;

    // 0x141b0b872: xor rsi, rdi
    rsi = t263;

    // 0x141b0b875: imul rsi, rdx
    rsi = t264;

    // 0x141b0b879: xor r8, r9
    r8 = t265;

    // 0x141b0b87c: imul r8, rax
    r8 = t266;

    // 0x141b0b880: xor r8, rsi
    r8 = t267;

    // 0x141b0b88d: xor rax, r8
    rax = t268;

    // 0x141b0b89a: add rcx, rax
    rcx = t269;

    // 0x141b0b8a7: mov r9, qword ptr [rbp - 0x90]
    r9 = v3013;

    // 0x141b0b8ae: mov rbx, r9
    rbx = v8217;

    // 0x141b0b8b1: imul rbx, rax
    rbx = t270;

    // 0x141b0b8bf: mov rsi, r9
    rsi = v8217;

    // 0x141b0b8c2: imul rsi, rdx
    rsi = t271;

    // 0x141b0b8c6: mov rdi, rcx
    rdi = v8207;

    // 0x141b0b8d3: and rdi, rax
    rdi = t272;

    // 0x141b0b8d6: lea r8, [rcx + r9]
    r8 = t273;

    // 0x141b0b8da: mov r12, r9
    r12 = v8217;

    // 0x141b0b8dd: and r8, rax
    r8 = t274;

    // 0x141b0b8e0: shr rcx, 0x29
    rcx = t275;

    // 0x141b0b8e7: adc ecx, dword ptr [rbp - 0x100]
    rcx = t276;

    // 0x141b0b8ed: shl rcx, 0x29
    rcx = t277;

    // 0x141b0b8f1: or rcx, r8
    rcx = t278;

    // 0x141b0b8fe: imul rdi, rcx
    rdi = t279;

    // 0x141b0b902: add rsi, rdx
    rsi = t280;

    // 0x141b0b905: add rsi, rdi
    rsi = t281;

    // 0x141b0b908: imul rsi, qword ptr [rbp - 0x28]
    rsi = t282;

    // 0x141b0b90d: mov r13, qword ptr [rbp - 0x18]
    r13 = v6298;

    // 0x141b0b911: or r13, qword ptr [rbp - 0x50]
    r13 = v5843;

    // 0x141b0b915: or r13, qword ptr [rbp - 0x48]
    r13 = v8321;

    // 0x141b0b919: mov rcx, r13
    rcx = v8328;

    // 0x141b0b91c: or rcx, qword ptr [rbp - 0x10]
    rcx = v8335;

    // 0x141b0b924: imul rdi, r9
    rdi = t283;

    // 0x141b0b928: sub rdi, rsi
    rdi = t284;

    // 0x141b0b92b: add rdx, rdi
    rdx = t285;

    // 0x141b0b92e: imul rdx, rcx
    rdx = v8358;

    // 0x141b0b93c: imul r12, r14
    r12 = t286;

    // 0x141b0b940: add rsi, rdx
    rsi = t287;

    // 0x141b0b943: sub r12, rsi
    r12 = t288;

    // 0x141b0b950: mov rax, qword ptr [rbp - 0x80]
    rax = v3030;

    // 0x141b0b954: mov r10, rax
    r10 = v8394;

    // 0x141b0b957: xor r10, r8
    r10 = t289;

    // 0x141b0b95a: imul r10, r8
    r10 = t290;

    // 0x141b0b95e: mov rcx, r10
    rcx = v8405;

    // 0x141b0b961: shr rcx, 0x3c
    rcx = t291;

    // 0x141b0b965: mov r9, r10
    r9 = v8405;

    // 0x141b0b968: shr r9, 0x20
    r9 = t292;

    // 0x141b0b96c: shr r9, cl
    r9 = t293;

    // 0x141b0b96f: add r12, r14
    r12 = t294;

    // 0x141b0b97c: xor rax, r14
    rax = t295;

    // 0x141b0b97f: imul rax, r14
    rax = t296;

    // 0x141b0b983: mov rcx, rax
    rcx = v8451;

    // 0x141b0b986: shr rcx, 0x3c
    rcx = t297;

    // 0x141b0b98a: mov r15, rax
    r15 = v8451;

    // 0x141b0b98d: shr r15, 0x20
    r15 = t298;

    // 0x141b0b991: shr r15, cl
    r15 = t299;

    // 0x141b0b994: xor r9, r10
    r9 = t300;

    // 0x141b0b997: imul r9, r8
    r9 = t301;

    // 0x141b0b99b: xor r15, rax
    r15 = t302;

    // 0x141b0b99e: imul r15, r14
    r15 = t303;

    // 0x141b0b9a2: xor r15, r9
    r15 = t304;

    // 0x141b0b9af: xor rcx, r15
    rcx = t305;

    // 0x141b0b9b2: add rcx, rdi
    rcx = t306;

    // 0x141b0b9b5: sub rcx, rdx
    rcx = t307;

    // 0x141b0b9b8: mov r9, qword ptr [rbp - 0x40]
    r9 = v6868;

    // 0x141b0b9c0: sub rcx, r12
    rcx = v8526;

    // 0x141b0b9cd: add rax, rcx
    rax = t308;

    // 0x141b0b9d0: add rsi, rbx
    rsi = t309;

    // 0x141b0b9d3: add rsi, r12
    rsi = v8558;

    // 0x141b0b9e0: add rsi, rcx
    rsi = t310;

    // 0x141b0b9e3: mov r12, qword ptr [rbp - 0x20]
    r12 = v6872;

    // 0x141b0b9eb: add rsi, rax
    rsi = v8576;

    // 0x141b0b9ee: mov r14, qword ptr [rbp - 0xf0]
    r14 = v5487;

    // 0x141b0ba1d: mov rax, r14
    rax = v8657;

    // 0x141b0ba20: mov r8, qword ptr [rbp - 0x140]
    r8 = v3077;

    // 0x141b0ba27: sub rax, r8
    rax = v8664;

    // 0x141b0ba39: mov r15, qword ptr [rbp - 0x70]
    r15 = v3541;

    // 0x141b0ba44: sub rcx, rdx
    rcx = v8684;

    // 0x141b0ba54: mov r10, qword ptr [rbp - 0x10]
    r10 = v6473;

    // 0x141b0ba58: mov rcx, r10
    rcx = v8711;

    // 0x141b0ba5b: or rcx, qword ptr [rbp - 0x18]
    rcx = v6298;

    // 0x141b0ba71: add rax, rdi
    rax = v8722;

    // 0x141b0ba74: sub rcx, rax
    rcx = v8728;

    // 0x141b0ba84: sub rax, rdx
    rax = v8750;

    // 0x141b0ba87: add rdx, rdi
    rdx = v8722;

    // 0x141b0ba8a: sub rax, rdi
    rax = v8757;

    // 0x141b0ba8d: mov rbx, r9
    rbx = v8534;

    // 0x141b0ba94: add rdx, rcx
    rdx = v8783;

    // 0x141b0ba97: sub rax, rcx
    rax = v8773;

    // 0x141b0baab: add rdi, rdx
    rdi = v8787;

    // 0x141b0baae: mov r8, qword ptr [rbp - 0x68]
    r8 = v3090;

    // 0x141b0bab2: mov rax, r8
    rax = v8825;

    // 0x141b0babf: and rax, rdx
    rax = t311;

    // 0x141b0bac2: lea rcx, [r8 + 0x128]
    rcx = t312;

    // 0x141b0bac9: and rcx, rdx
    rcx = t313;

    // 0x141b0bacc: mov rdx, r8
    rdx = v8825;

    // 0x141b0bacf: shr rdx, 0x29
    rdx = t314;

    // 0x141b0bad6: adc edx, 0
    rdx = t315;

    // 0x141b0bad9: shl rdx, 0x29
    rdx = t316;

    // 0x141b0badd: or rdx, rcx
    rdx = t317;

    // 0x141b0baea: imul rax, rdx
    rax = t318;

    // 0x141b0baf8: imul rcx, rdx
    rcx = t319;

    // 0x141b0bafc: add rcx, r8
    rcx = t320;

    // 0x141b0baff: mov rdx, qword ptr [rbp - 0x38]
    rdx = v5346;

    // 0x141b0bb03: or rdx, r12
    rdx = v8907;

    // 0x141b0bb06: or rdx, qword ptr [rbp - 0xf8]
    rdx = t321;

    // 0x141b0bb0d: or rdx, r13
    rdx = t322;

    // 0x141b0bb10: or rdx, rbx
    rdx = v8923;

    // 0x141b0bb13: or rdx, r10
    rdx = v8930;

    // 0x141b0bb16: imul rdx, rcx
    rdx = t323;

    // 0x141b0bb1a: add rdx, rax
    rdx = t324;

    // 0x141b0bb26: mov dl, byte ptr [rbp - 1]
    rdx = t325;

    // 0x141b0bb2b: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v6409;

    // 0x141b0bb40: mov rax, rbx
    rax = v8781;

    // 0x141b0bb43: or rax, r12
    rax = v8584;

    // 0x141b0bb49: or rax, rcx
    rax = v9014;

    // 0x141b0bb56: imul r13, qword ptr [rbp - 0x128]
    r13 = t326;

    // 0x141b0bb5e: imul r13, rax
    r13 = v9025;

    // 0x141b0bb62: add r13, qword ptr [rbp - 0x138]
    r13 = t327;

    // 0x141b0bb76: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v6835;

    // 0x141b0bb7f: mov rax, qword ptr [rbp - 0x148]
    rax = v3551;

    // 0x141b0bb86: or rax, r12
    rax = v9067;

    // 0x141b0bb89: or rax, rcx
    rax = v9069;

    // 0x141b0bb8c: mov rcx, rax
    rcx = v9076;

    // 0x141b0bb99: imul rax, rcx
    rax = v9085;

    // 0x141b0bbaa: imul r10, qword ptr [rbp - 0x150]
    r10 = v3105;

    // 0x141b0bbc0: mov r12, qword ptr [rbp - 0x158]
    r12 = v3118;

    // 0x141b0bbc7: imul rcx, r12
    rcx = t328;

    // 0x141b0bbcb: mov rbx, qword ptr [rbp - 0x28]
    rbx = v5798;

    // 0x141b0bbcf: imul rbx, r12
    rbx = t329;

    // 0x141b0bbdd: mov rdx, rbx
    rdx = v9117;

    // 0x141b0bbe0: imul rdx, r8
    rdx = t330;

    // 0x141b0bbe4: add rdx, rcx
    rdx = t331;

    // 0x141b0bbe7: imul rbx, rax
    rbx = t332;

    // 0x141b0bbef: imul rcx, r12
    rcx = t333;

    // 0x141b0bc17: mov rax, qword ptr [rbp - 0x120]
    rax = v4532;

    // 0x141b0bc1e: mov r15, qword ptr [rbp - 0x60]
    r15 = v4718;

    // 0x141b0bc22: mov r9, qword ptr [rbp - 0x118]
    r9 = v4741;

    // 0x141b0bc36: mov r8, qword ptr [rbp - 0x70]
    r8 = v3541;

    // 0x141b0bc51: mov r15, r8
    r15 = v9251;

    // 0x141b0bc5a: mov r14, qword ptr [rbp - 0x130]
    r14 = v2673;

    // 0x141b0bc61: mov r15, qword ptr [rbp - 0x58]
    r15 = v7057;

    // 0x141b0bc7a: mov rsi, qword ptr [rbp - 0x38]
    rsi = v8948;

    // 0x141b0bc9b: add rcx, rbx
    rcx = t334;

    // 0x141b0bc9e: add rax, rcx
    rax = v9367;

    // 0x141b0bca1: add rax, r8
    rax = v9375;

    // 0x141b0bca4: imul rax, qword ptr [rbp - 0x30]
    rax = v9383;

    // 0x141b0bcb3: imul r12, rsi
    r12 = t335;

    // 0x141b0bcb7: sub rbx, rax
    rbx = t336;

    // 0x141b0bcba: add rbx, r12
    rbx = t337;

    // 0x141b0bcbd: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v6542;

    // 0x141b0bcc4: add rsi, rcx
    rsi = v9367;

    // 0x141b0bcc7: sub rsi, rax
    rsi = t338;

    // 0x141b0bcca: mov r8, qword ptr [rbp - 0x18]
    r8 = v6298;

    // 0x141b0bcd2: sub rbx, rsi
    rbx = v9409;

    // 0x141b0bcdd: add rcx, qword ptr [rbp - 0x98]
    rcx = t339;

    // 0x141b0bce4: add rdx, rax
    rdx = t340;

    // 0x141b0bce7: sub rcx, rax
    rcx = t341;

    // 0x141b0bcea: add rdx, rsi
    rdx = v9461;

    // 0x141b0bced: sub rcx, rsi
    rcx = v9469;

    // 0x141b0bcf0: add rdx, rbx
    rdx = v9477;

    // 0x141b0bcf3: sub rcx, rbx
    rcx = v9485;

    // 0x141b0bcf6: mov rbx, qword ptr [rbp - 0x20]
    rbx = v6872;

    // 0x141b0bcfe: add rcx, rdx
    rcx = v9493;

    // 0x141b0bd12: add rax, qword ptr [rbp - 0x110]
    rax = t342;

    // 0x141b0bd19: mov rsi, qword ptr [rbp - 0x28]
    rsi = v5798;

    // 0x141b0bd1d: imul rax, rsi
    rax = t343;

    // 0x141b0bd21: mov rdx, qword ptr [rbp - 0x108]
    rdx = v6019;

    // 0x141b0bd28: sub rdx, rax
    rdx = t344;

    // 0x141b0bd35: add rcx, rdx
    rcx = t345;

    // 0x141b0bd38: mov rdi, qword ptr [rbp - 0x48]
    rdi = v6001;

    // 0x141b0bd40: add rcx, rax
    rcx = v9546;

    // 0x141b0bd43: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v6504;

    // 0x141b0bd4a: sub rdx, rcx
    rdx = t346;

    // 0x141b0bd57: add rax, rdx
    rax = t347;

    // 0x141b0bd5a: mov r9, qword ptr [rbp - 0x10]
    r9 = v6473;

    // 0x141b0bd62: add rax, rcx
    rax = v9576;

    // 0x141b0bd6f: sub rcx, rax
    rcx = t348;

    // 0x141b0bd72: add rax, qword ptr [rbp - 0xa8]
    rax = t349;

    // 0x141b0bd83: add rdx, rax
    rdx = t350;

    // 0x141b0bd86: mov r10, qword ptr [rbp - 0x40]
    r10 = v6868;

    // 0x141b0bd8e: add rdx, rcx
    rdx = v9638;

    // 0x141b0bda2: imul rax, rsi
    rax = t351;

    // 0x141b0bdb0: imul rdx, rsi
    rdx = t352;

    // 0x141b0bdbe: add rcx, rdx
    rcx = t353;

    // 0x141b0bdc1: imul rcx, qword ptr [rbp - 0x50]
    rcx = v9685;

    // 0x141b0bdc6: sub rdx, rcx
    rdx = t354;

    // 0x141b0bdd3: add rsi, rdx
    rsi = t355;

    // 0x141b0bdda: sub rdx, rsi
    rdx = v9697;

    // 0x141b0bde7: add rdi, rdx
    rdi = t356;

    // 0x141b0bdee: sub rdx, rdi
    rdx = v9719;

    // 0x141b0bdfb: add r8, rdx
    r8 = t357;

    // 0x141b0be02: sub rdx, r8
    rdx = v9741;

    // 0x141b0be0f: add r9, rdx
    r9 = t358;

    // 0x141b0be16: sub rdx, r9
    rdx = v9763;

    // 0x141b0be23: add r10, rdx
    r10 = t359;

    // 0x141b0be2a: add rax, qword ptr [rbp - 0xa0]
    rax = t360;

    // 0x141b0be31: add rax, rcx
    rax = t361;

    // 0x141b0be34: add rax, rsi
    rax = v9815;

    // 0x141b0be37: add rax, rdi
    rax = v9823;

    // 0x141b0be3a: add rax, r8
    rax = v9831;

    // 0x141b0be3d: add rax, r9
    rax = v9839;

    // 0x141b0be40: add rax, r10
    rax = v9847;

    // 0x141b0be4d: add rcx, rax
    rcx = t362;

    // 0x141b0be50: add rcx, r15
    rcx = t363;

    // 0x141b0be53: mov r12, r14
    r12 = v9275;

    // 0x141b0be5d: pop rbp
    rbp = v2057;

    // 0x1403cc091: mov rsp, r12
    rsp = v9881;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8121;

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
    rsi = v8590;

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
    rax = v8817;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v9323;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v9033;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v9101;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v9515;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1401b0885: mov rsi, rdx
    rsi = v9965;

    // 0x1401b0888: mov rdi, rcx
    rdi = v9909;

    // 0x1401b0895: mov rdx, rcx
    rdx = v9909;

    // 0x1401b0898: imul rdx, rax
    rdx = t364;

    // 0x1401b089c: mov rbx, rdx
    rbx = v10039;

    // 0x1401b089f: shr rbx, 0x20
    rbx = t365;

    // 0x1401b08a3: mov rcx, rdx
    rcx = v10039;

    // 0x1401b08a6: shr rcx, 0x3c
    rcx = t366;

    // 0x1401b08aa: shr rbx, cl
    rbx = t367;

    // 0x1401b08ad: xor rbx, rdx
    rbx = t368;

    // 0x1401b08b0: imul rbx, rax
    rbx = t369;

    // 0x1401b08b4: xor rbx, rdi
    rbx = t370;

    // 0x1401b08c1: imul rax, rbx
    rax = t371;

    // 0x1401b08cf: xor rcx, rdi
    rcx = t372;

    // 0x1401b08d2: xor rcx, rax
    rcx = t373;

    // 0x1401b08df: imul rax, rbx
    rax = t374;

    // 0x1401b08ed: xor r8, rax
    r8 = t375;

    // 0x1401b08fa: imul rax, rbx
    rax = t376;

    // 0x1401b0905: sub r9, rax
    r9 = t377;

    // 0x1401b0908: xor edx, edx
    rdx = 0x0;

    // 0x1401b090a: call r9
    rsp = 0x7fff001fefb8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t378;
    *(uint8_t*)0x7fff001fee4e = t379;
    *(uint8_t*)0x7fff001fee4d = t380;
    *(uint8_t*)0x7fff001fee4c = t381;
    *(uint8_t*)0x7fff001fee4b = t382;
    *(uint8_t*)0x7fff001fee4a = t383;
    *(uint8_t*)0x7fff001fee49 = t384;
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
    *(uint8_t*)0x7fff001fee77 = t385;
    *(uint8_t*)0x7fff001fee76 = t386;
    *(uint8_t*)0x7fff001fee75 = t387;
    *(uint8_t*)0x7fff001fee74 = t388;
    *(uint8_t*)0x7fff001fee73 = t389;
    *(uint8_t*)0x7fff001fee72 = t390;
    *(uint8_t*)0x7fff001fee71 = t391;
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
    *(uint8_t*)0x7fff001fee97 = t392;
    *(uint8_t*)0x7fff001fee96 = t393;
    *(uint8_t*)0x7fff001fee95 = t394;
    *(uint8_t*)0x7fff001fee94 = t395;
    *(uint8_t*)0x7fff001fee93 = t396;
    *(uint8_t*)0x7fff001fee92 = t397;
    *(uint8_t*)0x7fff001fee91 = t398;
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
    *(uint8_t*)0x7fff001feecf = t399;
    *(uint8_t*)0x7fff001feece = t400;
    *(uint8_t*)0x7fff001feecd = t401;
    *(uint8_t*)0x7fff001feecc = t402;
    *(uint8_t*)0x7fff001feecb = t403;
    *(uint8_t*)0x7fff001feeca = t404;
    *(uint8_t*)0x7fff001feec9 = t405;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t406;
    *(uint8_t*)0x7fff001fee26 = t407;
    *(uint8_t*)0x7fff001fee25 = t408;
    *(uint8_t*)0x7fff001fee24 = t409;
    *(uint8_t*)0x7fff001fee23 = t410;
    *(uint8_t*)0x7fff001fee22 = t411;
    *(uint8_t*)0x7fff001fee21 = t412;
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
    *(uint8_t*)0x7fff001fef2f = t413;
    *(uint8_t*)0x7fff001fef2e = t414;
    *(uint8_t*)0x7fff001fef2d = t415;
    *(uint8_t*)0x7fff001fef2c = t416;
    *(uint8_t*)0x7fff001fef2b = t417;
    *(uint8_t*)0x7fff001fef2a = t418;
    *(uint8_t*)0x7fff001fef29 = t419;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t420;
    *(uint8_t*)0x7fff001fef3e = t421;
    *(uint8_t*)0x7fff001fef3d = t422;
    *(uint8_t*)0x7fff001fef3c = t423;
    *(uint8_t*)0x7fff001fef3b = t424;
    *(uint8_t*)0x7fff001fef3a = t425;
    *(uint8_t*)0x7fff001fef39 = t426;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t427;
    *(uint8_t*)0x7fff001fef46 = t428;
    *(uint8_t*)0x7fff001fef45 = t429;
    *(uint8_t*)0x7fff001fef44 = t430;
    *(uint8_t*)0x7fff001fef43 = t431;
    *(uint8_t*)0x7fff001fef42 = t432;
    *(uint8_t*)0x7fff001fef41 = t433;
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
    *(uint8_t*)0x7fff001fef67 = t434;
    *(uint8_t*)0x7fff001fef66 = t435;
    *(uint8_t*)0x7fff001fef65 = t436;
    *(uint8_t*)0x7fff001fef64 = t437;
    *(uint8_t*)0x7fff001fef63 = t438;
    *(uint8_t*)0x7fff001fef62 = t439;
    *(uint8_t*)0x7fff001fef61 = t440;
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
    *(uint8_t*)0x7fff001fef97 = t441;
    *(uint8_t*)0x7fff001fef96 = t442;
    *(uint8_t*)0x7fff001fef95 = t443;
    *(uint8_t*)0x7fff001fef94 = t444;
    *(uint8_t*)0x7fff001fef93 = t445;
    *(uint8_t*)0x7fff001fef92 = t446;
    *(uint8_t*)0x7fff001fef91 = t447;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t448;
    *(uint8_t*)0x7fff001fef9e = t449;
    *(uint8_t*)0x7fff001fef9d = t450;
    *(uint8_t*)0x7fff001fef9c = t451;
    *(uint8_t*)0x7fff001fef9b = t452;
    *(uint8_t*)0x7fff001fef9a = t453;
    *(uint8_t*)0x7fff001fef99 = t454;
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
    *(uint8_t*)0x7fff001fefb7 = t455;
    *(uint8_t*)0x7fff001fefb6 = t456;
    *(uint8_t*)0x7fff001fefb5 = t457;
    *(uint8_t*)0x7fff001fefb4 = t458;
    *(uint8_t*)0x7fff001fefb3 = t459;
    *(uint8_t*)0x7fff001fefb2 = t460;
    *(uint8_t*)0x7fff001fefb1 = t461;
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

    // 0x1403beb1d: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140ff9c74: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140ff9c85: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141b0a7b6: push rbp
    *(uint8_t*)0x7fff001fee37 = t434;
    *(uint8_t*)0x7fff001fee36 = t435;
    *(uint8_t*)0x7fff001fee35 = t436;
    *(uint8_t*)0x7fff001fee34 = t437;
    *(uint8_t*)0x7fff001fee33 = t438;
    *(uint8_t*)0x7fff001fee32 = t439;
    *(uint8_t*)0x7fff001fee31 = t440;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141b0a7c5: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x21;
    *(uint8_t*)0x7fff001fed8e = 0xde;
    *(uint8_t*)0x7fff001fed8d = 0x42;
    *(uint8_t*)0x7fff001fed8c = 0x77;
    *(uint8_t*)0x7fff001fed8b = 0x5c;
    *(uint8_t*)0x7fff001fed8a = 0x8b;
    *(uint8_t*)0x7fff001fed89 = 0x9a;
    *(uint64_t*)0x7fff001fed88 = v2792;

    // 0x141b0a7d4: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t462;
    *(uint8_t*)0x7fff001fedfe = t463;
    *(uint8_t*)0x7fff001fedfd = t464;
    *(uint8_t*)0x7fff001fedfc = t465;
    *(uint8_t*)0x7fff001fedfb = t466;
    *(uint8_t*)0x7fff001fedfa = t467;
    *(uint8_t*)0x7fff001fedf9 = t468;
    *(uint64_t*)0x7fff001fedf8 = v2805;

    // 0x141b0a817: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xe341544eb771beef;

    // 0x141b0a81a: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x141b0a82a: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xe341544eb771bef0;

    // 0x141b0a831: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v2892;

    // 0x141b0a842: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x349d38ef7c66dd08;

    // 0x141b0a849: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v2922;

    // 0x141b0a852: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t469;
    *(uint8_t*)0x7fff001fedbe = t470;
    *(uint8_t*)0x7fff001fedbd = t471;
    *(uint8_t*)0x7fff001fedbc = t472;
    *(uint8_t*)0x7fff001fedbb = t473;
    *(uint8_t*)0x7fff001fedba = t474;
    *(uint8_t*)0x7fff001fedb9 = t475;
    *(uint64_t*)0x7fff001fedb8 = v2935;

    // 0x141b0a860: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x349d38ef7c66dd07;

    // 0x141b0a873: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v2967;

    // 0x141b0a89c: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = t476;
    *(uint8_t*)0x7fff001feda6 = t477;
    *(uint8_t*)0x7fff001feda5 = t478;
    *(uint8_t*)0x7fff001feda4 = t479;
    *(uint8_t*)0x7fff001feda3 = t480;
    *(uint8_t*)0x7fff001feda2 = t481;
    *(uint8_t*)0x7fff001feda1 = t482;
    *(uint64_t*)0x7fff001feda0 = v3013;

    // 0x141b0a8af: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t483;
    *(uint8_t*)0x7fff001fedb6 = t484;
    *(uint8_t*)0x7fff001fedb5 = t485;
    *(uint8_t*)0x7fff001fedb4 = t486;
    *(uint8_t*)0x7fff001fedb3 = t487;
    *(uint8_t*)0x7fff001fedb2 = t488;
    *(uint8_t*)0x7fff001fedb1 = t489;
    *(uint64_t*)0x7fff001fedb0 = v3030;

    // 0x141b0a8b8: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t490;
    *(uint8_t*)0x7fff001fed9e = t491;
    *(uint8_t*)0x7fff001fed9d = t492;
    *(uint8_t*)0x7fff001fed9c = t493;
    *(uint8_t*)0x7fff001fed9b = t494;
    *(uint8_t*)0x7fff001fed9a = t495;
    *(uint8_t*)0x7fff001fed99 = t496;
    *(uint64_t*)0x7fff001fed98 = v3049;

    // 0x141b0a8cf: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x1;
    *(uint8_t*)0x7fff001fed93 = 0x40;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x3d;
    *(uint64_t*)0x7fff001fed90 = v3064;

    // 0x141b0a8de: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v3077;

    // 0x141b0a8ed: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t497;
    *(uint8_t*)0x7fff001fedce = t498;
    *(uint8_t*)0x7fff001fedcd = t499;
    *(uint8_t*)0x7fff001fedcc = t500;
    *(uint8_t*)0x7fff001fedcb = t501;
    *(uint8_t*)0x7fff001fedca = t502;
    *(uint8_t*)0x7fff001fedc9 = t503;
    *(uint64_t*)0x7fff001fedc8 = v3090;

    // 0x141b0a901: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = t504;
    *(uint8_t*)0x7fff001fece6 = t505;
    *(uint8_t*)0x7fff001fece5 = t506;
    *(uint8_t*)0x7fff001fece4 = t507;
    *(uint8_t*)0x7fff001fece3 = t508;
    *(uint8_t*)0x7fff001fece2 = t509;
    *(uint8_t*)0x7fff001fece1 = t510;
    *(uint64_t*)0x7fff001fece0 = v3105;

    // 0x141b0a910: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = t511;
    *(uint8_t*)0x7fff001fecde = t512;
    *(uint8_t*)0x7fff001fecdd = t513;
    *(uint8_t*)0x7fff001fecdc = t514;
    *(uint8_t*)0x7fff001fecdb = t515;
    *(uint8_t*)0x7fff001fecda = t516;
    *(uint8_t*)0x7fff001fecd9 = t517;
    *(uint64_t*)0x7fff001fecd8 = v3118;

    // 0x141b0a960: mov ebx, esi
    *(bytes<0>*)<sym> = t518;

    // 0x141b0a962: and ebx, ecx
    *(bytes<0>*)<sym> = t519;

    // 0x141b0a964: lea r10d, [rax + r11]
    *(bytes<0>*)<sym> = t520;

    // 0x141b0a968: and r10d, ecx
    *(bytes<0>*)<sym> = t521;

    // 0x141b0a96b: lea edx, [rax + r11]
    *(bytes<0>*)<sym> = t520;

    // 0x141b0a96f: add edx, 0x18
    *(bytes<0>*)<sym> = t522;

    // 0x141b0a972: and edx, ecx
    *(bytes<0>*)<sym> = t523;

    // 0x141b0a97b: mov r11d, eax
    *(bytes<0>*)<sym> = t524;

    // 0x141b0a97e: and r11d, ecx
    *(bytes<0>*)<sym> = t525;

    // 0x141b0a984: cmp ebx, r10d
    *(bytes<0>*)<sym> = t526;

    // 0x141b0a98b: lea ebx, [r14 + rax]
    *(bytes<0>*)<sym> = t527;

    // 0x141b0a98f: and ebx, ecx
    *(bytes<0>*)<sym> = t528;

    // 0x141b0a991: cmp edx, r10d
    *(bytes<0>*)<sym> = t529;

    // 0x141b0a994: adc r14d, eax
    *(bytes<0>*)<sym> = t530;

    // 0x141b0a9a1: and eax, ecx
    *(bytes<0>*)<sym> = t531;

    // 0x141b0a9ad: cmp r11d, ebx
    *(bytes<0>*)<sym> = t532;

    // 0x141b0a9b4: cmp eax, ebx
    *(bytes<0>*)<sym> = t533;

    // 0x141b0a9ba: movzx r10d, r14w
    *(bytes<0>*)<sym> = t534;
    *(bytes<0>*)<sym> = t535;

    // 0x141b0a9dc: mov qword ptr [r10 + r8], rdx
    *(uint8_t*)0x127 = t536;
    *(uint8_t*)0x126 = t537;
    *(uint8_t*)0x125 = t538;
    *(uint8_t*)0x124 = t539;
    *(uint8_t*)0x123 = t540;
    *(uint8_t*)0x122 = t541;
    *(uint8_t*)0x121 = t542;
    *(uint64_t*)0x120 = v3393;

    // 0x141b0aa1a: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v3464;

    // 0x141b0aa58: cmp r13, r8
    *(bytes<0>*)<sym> = 0x8e9c57e27b5d3c5d;

    // 0x141b0aa5f: mov qword ptr [rbp - 0x148], rsi
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v3551;

    // 0x141b0aa70: cmp r13, r8
    *(bytes<0>*)<sym> = 0x8e9c57e27b5d3c5e;

    // 0x141b0aa7c: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v3576;

    // 0x141b0aaa0: mov qword ptr [rbp - 0x138], r10
    *(uint8_t*)0x7fff001fecff = t543;
    *(uint8_t*)0x7fff001fecfe = t544;
    *(uint8_t*)0x7fff001fecfd = t545;
    *(uint8_t*)0x7fff001fecfc = t546;
    *(uint8_t*)0x7fff001fecfb = t547;
    *(uint8_t*)0x7fff001fecfa = t548;
    *(uint8_t*)0x7fff001fecf9 = t549;
    *(uint64_t*)0x7fff001fecf8 = v3613;

    // 0x141b0aaaa: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = t550;
    *(uint8_t*)0x7fff001fed0e = t551;
    *(uint8_t*)0x7fff001fed0d = t552;
    *(uint8_t*)0x7fff001fed0c = t553;
    *(uint8_t*)0x7fff001fed0b = t554;
    *(uint8_t*)0x7fff001fed0a = t555;
    *(uint8_t*)0x7fff001fed09 = t556;
    *(uint64_t*)0x7fff001fed08 = v3424;

    // 0x141b0aac2: mov qword ptr [rdx + r8], r10
    *(uint8_t*)0x12f = t557;
    *(uint8_t*)0x12e = t558;
    *(uint8_t*)0x12d = t559;
    *(uint8_t*)0x12c = t560;
    *(uint8_t*)0x12b = t561;
    *(uint8_t*)0x12a = t562;
    *(uint8_t*)0x129 = t563;
    *(uint64_t*)0x128 = v3655;

    // 0x141b0ab15: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v3727;

    // 0x141b0ab23: cmp r10d, ebx
    *(bytes<0>*)<sym> = 0x6;

    // 0x141b0ab3d: cmp ebx, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b0ab8b: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v3906;

    // 0x141b0abeb: mov qword ptr [rbp - 0x60], rdx
    *(uint64_t*)0x7fff001fedd0 = v4013;

    // 0x141b0ac07: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v4058;

    // 0x141b0ac28: mov qword ptr [rbp - 0x130], r12
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x7f;
    *(uint8_t*)0x7fff001fed04 = 0xff;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x1f;
    *(uint8_t*)0x7fff001fed01 = 0xee;
    *(uint64_t*)0x7fff001fed00 = v2673;

    // 0x141b0acca: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = t564;
    *(uint8_t*)0x7fff001fedde = t565;
    *(uint8_t*)0x7fff001feddd = t566;
    *(uint8_t*)0x7fff001feddc = t567;
    *(uint8_t*)0x7fff001feddb = t568;
    *(uint8_t*)0x7fff001fedda = t569;
    *(uint8_t*)0x7fff001fedd9 = t570;
    *(uint64_t*)0x7fff001fedd8 = v4172;

    // 0x141b0ad1e: cmp r12, rax
    *(bytes<0>*)<sym> = t571;

    // 0x141b0ad29: and eax, r11d
    *(bytes<0>*)<sym> = t572;

    // 0x141b0ad33: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t573;
    *(uint8_t*)0x7fff001fee16 = t574;
    *(uint8_t*)0x7fff001fee15 = t575;
    *(uint8_t*)0x7fff001fee14 = t576;
    *(uint8_t*)0x7fff001fee13 = t577;
    *(uint8_t*)0x7fff001fee12 = t578;
    *(uint8_t*)0x7fff001fee11 = t579;
    *(uint64_t*)0x7fff001fee10 = v4408;

    // 0x141b0ad98: mov qword ptr [rbp - 0x120], rdi
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x7f;
    *(uint8_t*)0x7fff001fed14 = 0xff;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x1f;
    *(uint8_t*)0x7fff001fed11 = 0xf0;
    *(uint64_t*)0x7fff001fed10 = v4532;

    // 0x141b0ade4: mov qword ptr [rbp - 0x70], r14
    *(uint8_t*)0x7fff001fedc7 = 0x5f;
    *(uint8_t*)0x7fff001fedc6 = 0xed;
    *(uint8_t*)0x7fff001fedc5 = 0xe;
    *(uint8_t*)0x7fff001fedc4 = 0x84;
    *(uint8_t*)0x7fff001fedc3 = 0x11;
    *(uint8_t*)0x7fff001fedc2 = 0x11;
    *(uint8_t*)0x7fff001fedc1 = 0x6a;
    *(uint64_t*)0x7fff001fedc0 = v3541;

    // 0x141b0ae3e: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x1;
    *(uint8_t*)0x7fff001fedd3 = 0x40;
    *(uint8_t*)0x7fff001fedd2 = 0x1b;
    *(uint8_t*)0x7fff001fedd1 = 0x8;
    *(uint64_t*)0x7fff001fedd0 = v4718;

    // 0x141b0ae4a: mov qword ptr [rbp - 0x118], r11
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v4741;

    // 0x141b0ae82: mov qword ptr [rbp - 0x100], r9
    *(uint8_t*)0x7fff001fed37 = t580;
    *(uint8_t*)0x7fff001fed36 = t581;
    *(uint8_t*)0x7fff001fed35 = t582;
    *(uint8_t*)0x7fff001fed34 = t583;
    *(uint8_t*)0x7fff001fed33 = t584;
    *(uint8_t*)0x7fff001fed32 = t585;
    *(uint8_t*)0x7fff001fed31 = t586;
    *(uint64_t*)0x7fff001fed30 = v4800;

    // 0x141b0ae90: cmp rsi, rax
    *(bytes<0>*)<sym> = t587;

    // 0x141b0ae93: adc r9d, 0
    *(bytes<0>*)<sym> = t588;

    // 0x141b0ae97: cmp rcx, 1
    *(bytes<0>*)<sym> = t589;

    // 0x141b0ae9b: adc r9d, -1
    *(bytes<0>*)<sym> = t590;

    // 0x141b0ae9f: sub r9d, edx
    *(bytes<0>*)<sym> = t591;

    // 0x141b0afb2: mov qword ptr [rbp - 0x110], r15
    *(uint8_t*)0x7fff001fed27 = t592;
    *(uint8_t*)0x7fff001fed26 = t593;
    *(uint8_t*)0x7fff001fed25 = t594;
    *(uint8_t*)0x7fff001fed24 = t595;
    *(uint8_t*)0x7fff001fed23 = t596;
    *(uint8_t*)0x7fff001fed22 = t597;
    *(uint8_t*)0x7fff001fed21 = t598;
    *(uint64_t*)0x7fff001fed20 = v5182;

    // 0x141b0b00a: cmp r11, rax
    *(bytes<0>*)<sym> = t599;

    // 0x141b0b038: and r11d, esi
    *(bytes<0>*)<sym> = t600;

    // 0x141b0b03b: mov qword ptr [rbp - 0x38], r11
    *(uint8_t*)0x7fff001fedff = t601;
    *(uint8_t*)0x7fff001fedfe = t602;
    *(uint8_t*)0x7fff001fedfd = t603;
    *(uint8_t*)0x7fff001fedfc = t604;
    *(uint8_t*)0x7fff001fedfb = t605;
    *(uint8_t*)0x7fff001fedfa = t606;
    *(uint8_t*)0x7fff001fedf9 = t607;
    *(uint64_t*)0x7fff001fedf8 = v5346;

    // 0x141b0b059: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = t608;
    *(uint8_t*)0x7fff001fed5e = t609;
    *(uint8_t*)0x7fff001fed5d = t610;
    *(uint8_t*)0x7fff001fed5c = t611;
    *(uint8_t*)0x7fff001fed5b = t612;
    *(uint8_t*)0x7fff001fed5a = t613;
    *(uint8_t*)0x7fff001fed59 = t614;
    *(uint64_t*)0x7fff001fed58 = v4893;

    // 0x141b0b0aa: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v5487;

    // 0x141b0b0e4: mov word ptr [rcx + rbx], dx
    *(uint8_t*)0x131 = 0x0;
    *(uint8_t*)0x130 = 0x0;
    *(uint16_t*)0x130 = 0x0;

    // 0x141b0b0fe: cmp r9, rax
    *(bytes<0>*)<sym> = t615;

    // 0x141b0b130: and r10d, edi
    *(bytes<0>*)<sym> = t616;

    // 0x141b0b136: mov qword ptr [rbp - 0xf8], r10
    *(uint8_t*)0x7fff001fed3f = t617;
    *(uint8_t*)0x7fff001fed3e = t618;
    *(uint8_t*)0x7fff001fed3d = t619;
    *(uint8_t*)0x7fff001fed3c = t620;
    *(uint8_t*)0x7fff001fed3b = t621;
    *(uint8_t*)0x7fff001fed3a = t622;
    *(uint8_t*)0x7fff001fed39 = t623;
    *(uint64_t*)0x7fff001fed38 = v5631;

    // 0x141b0b1c2: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = t624;
    *(uint8_t*)0x7fff001fee0e = t625;
    *(uint8_t*)0x7fff001fee0d = t626;
    *(uint8_t*)0x7fff001fee0c = t627;
    *(uint8_t*)0x7fff001fee0b = t628;
    *(uint8_t*)0x7fff001fee0a = t629;
    *(uint8_t*)0x7fff001fee09 = t630;
    *(uint64_t*)0x7fff001fee08 = v5798;

    // 0x141b0b1ef: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v5843;

    // 0x141b0b238: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xdb18fcf5ce2de963;

    // 0x141b0b27c: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = 0x31;
    *(uint8_t*)0x7fff001fed2e = 0x8e;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0xc1;
    *(uint8_t*)0x7fff001fed2b = 0x88;
    *(uint8_t*)0x7fff001fed2a = 0x78;
    *(uint8_t*)0x7fff001fed29 = 0x47;
    *(uint64_t*)0x7fff001fed28 = v6019;

    // 0x141b0b2a0: mov qword ptr [rbp - 0x48], r9
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6001;

    // 0x141b0b368: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6298;

    // 0x141b0b373: mov qword ptr [rbp - 0xe0], rdi
    *(uint8_t*)0x7fff001fed57 = 0xf6;
    *(uint8_t*)0x7fff001fed56 = 0xff;
    *(uint8_t*)0x7fff001fed55 = 0xcf;
    *(uint8_t*)0x7fff001fed54 = 0xdb;
    *(uint8_t*)0x7fff001fed53 = 0xdf;
    *(uint8_t*)0x7fff001fed52 = 0xbd;
    *(uint8_t*)0x7fff001fed51 = 0xfd;
    *(uint64_t*)0x7fff001fed50 = v6315;

    // 0x141b0b3bf: mov qword ptr [rbp - 0xd0], rdi
    *(uint8_t*)0x7fff001fed67 = 0xee;
    *(uint8_t*)0x7fff001fed66 = 0x8d;
    *(uint8_t*)0x7fff001fed65 = 0xa;
    *(uint8_t*)0x7fff001fed64 = 0xa;
    *(uint8_t*)0x7fff001fed63 = 0x46;
    *(uint8_t*)0x7fff001fed62 = 0x54;
    *(uint8_t*)0x7fff001fed61 = 0xeb;
    *(uint64_t*)0x7fff001fed60 = v6409;

    // 0x141b0b3fb: mov qword ptr [rbp - 0x10], r9
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6473;

    // 0x141b0b409: mov qword ptr [rbp - 0xe8], r10
    *(uint8_t*)0x7fff001fed4f = 0x28;
    *(uint8_t*)0x7fff001fed4e = 0xaa;
    *(uint8_t*)0x7fff001fed4d = 0x37;
    *(uint8_t*)0x7fff001fed4c = 0x2b;
    *(uint8_t*)0x7fff001fed4b = 0xe5;
    *(uint8_t*)0x7fff001fed4a = 0x83;
    *(uint8_t*)0x7fff001fed49 = 0x2b;
    *(uint64_t*)0x7fff001fed48 = v6504;

    // 0x141b0b4d3: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = 0x96;
    *(uint8_t*)0x7fff001fed76 = 0x7f;
    *(uint8_t*)0x7fff001fed75 = 0xff;
    *(uint8_t*)0x7fff001fed74 = 0xff;
    *(uint8_t*)0x7fff001fed73 = 0xf3;
    *(uint8_t*)0x7fff001fed72 = 0xf2;
    *(uint8_t*)0x7fff001fed71 = 0x3f;
    *(uint64_t*)0x7fff001fed70 = v6737;

    // 0x141b0b520: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v6835;

    // 0x141b0b542: mov qword ptr [rbp - 0x20], r10
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6872;

    // 0x141b0b59b: mov qword ptr [rbp - 0x40], r9
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6868;

    // 0x141b0b5cd: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t631;
    *(uint8_t*)0x7fff001fedde = t632;
    *(uint8_t*)0x7fff001feddd = t633;
    *(uint8_t*)0x7fff001feddc = t634;
    *(uint8_t*)0x7fff001feddb = t635;
    *(uint8_t*)0x7fff001fedda = t636;
    *(uint8_t*)0x7fff001fedd9 = t637;
    *(uint64_t*)0x7fff001fedd8 = v7057;

    // 0x141b0b5de: mov qword ptr [rbp - 0x30], r11
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v7088;

    // 0x141b0b5f2: mov edx, edi
    *(bytes<0>*)<sym> = t638;

    // 0x141b0b5f4: and edx, esi
    *(bytes<0>*)<sym> = t639;

    // 0x141b0b5f6: add edx, edx
    *(bytes<0>*)<sym> = t640;

    // 0x141b0b5f8: lea ebx, [rdi + rsi]
    *(bytes<0>*)<sym> = t641;

    // 0x141b0b600: and ebx, ecx
    *(bytes<0>*)<sym> = t642;

    // 0x141b0b602: neg edx
    *(bytes<0>*)<sym> = t643;

    // 0x141b0b604: add edx, edi
    *(bytes<0>*)<sym> = t644;

    // 0x141b0b606: add edx, 0x46dfb4
    *(bytes<0>*)<sym> = t645;

    // 0x141b0b60c: and edx, ecx
    *(bytes<0>*)<sym> = t646;

    // 0x141b0b61f: and r8d, 0xca836f2
    *(bytes<0>*)<sym> = t647;

    // 0x141b0b628: cmp ebx, esi
    *(bytes<0>*)<sym> = t648;

    // 0x141b0b630: cmp edx, ebx
    *(bytes<0>*)<sym> = t649;

    // 0x141b0b636: add r9d, edi
    *(bytes<0>*)<sym> = t650;

    // 0x141b0b63f: lea r10d, [r9 + r11]
    *(bytes<0>*)<sym> = t651;

    // 0x141b0b646: and ebx, ecx
    *(bytes<0>*)<sym> = t652;

    // 0x141b0b648: sub r10d, r8d
    *(bytes<0>*)<sym> = t653;

    // 0x141b0b64b: sub r10d, esi
    *(bytes<0>*)<sym> = t654;

    // 0x141b0b64e: and ecx, r10d
    *(bytes<0>*)<sym> = t655;

    // 0x141b0b667: cmp ebx, r11d
    *(bytes<0>*)<sym> = t656;

    // 0x141b0b66e: test r9d, 0xfffffff
    *(bytes<0>*)<sym> = t657;

    // 0x141b0b67f: cmp ecx, ebx
    *(bytes<0>*)<sym> = t658;

    // 0x141b0b684: or r8d, esi
    *(bytes<0>*)<sym> = t659;

    // 0x141b0b687: neg r8d
    *(bytes<0>*)<sym> = t660;

    // 0x141b0b68a: test r8d, 0xfffffff
    *(bytes<0>*)<sym> = t661;

    // 0x141b0b6b4: movzx edx, dil
    *(bytes<0>*)<sym> = t662;
    *(bytes<0>*)<sym> = t663;

    // 0x141b0b6cd: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = t664;
    *(uint8_t*)0x7fff001fedbe = t665;
    *(uint8_t*)0x7fff001fedbd = t666;
    *(uint8_t*)0x7fff001fedbc = t667;
    *(uint8_t*)0x7fff001fedbb = t668;
    *(uint8_t*)0x7fff001fedba = t669;
    *(uint8_t*)0x7fff001fedb9 = t670;
    *(uint64_t*)0x7fff001fedb8 = v7494;

    // 0x141b0b6db: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v7523;

    // 0x141b0b733: cmp r8d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b0b73a: cmp esi, edx
    *(bytes<0>*)<sym> = 0x6dfb4;

    // 0x141b0b77a: test eax, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b0b789: cmp ebx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b0b791: cmp edi, r11d
    *(bytes<0>*)<sym> = 0xdbc82;

    // 0x141b0b7ba: mov qword ptr [rbp - 0xb0], r12
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v6542;

    // 0x141b0b7d5: cmp r14d, r13d
    *(bytes<0>*)<sym> = 0xffe5a6b0;

    // 0x141b0b7de: cmp r8d, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b0b7f0: test eax, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b0b8e4: cmp r8, rdi
    *(bytes<0>*)<sym> = t671;

    // 0x141b0b8e7: adc ecx, dword ptr [rbp - 0x100]
    *(bytes<0>*)<sym> = t672;

    // 0x141b0ba10: cmp ecx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b0bad3: cmp rcx, rax
    *(bytes<0>*)<sym> = t673;

    // 0x141b0bad6: adc edx, 0
    *(bytes<0>*)<sym> = t674;

    // 0x141b0bb1d: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = t675;
    *(uint8_t*)0x7fff001fedfe = t676;
    *(uint8_t*)0x7fff001fedfd = t677;
    *(uint8_t*)0x7fff001fedfc = t678;
    *(uint8_t*)0x7fff001fedfb = t679;
    *(uint8_t*)0x7fff001fedfa = t680;
    *(uint8_t*)0x7fff001fedf9 = t681;
    *(uint64_t*)0x7fff001fedf8 = v8948;

    // 0x141b0bb6b: cmp qword ptr [rbp - 0xc0], 0
    *(bytes<0>*)<sym> = v6737;

    // 0x141b0bc10: cmp eax, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b0bc29: mov qword ptr [r9 + rax], r15
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1b;
    *(uint8_t*)0x7fff001ff009 = 0x8;
    *(uint64_t*)0x7fff001ff008 = v9201;

    // 0x141b0bc57: cmp r15d, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b0bc65: mov qword ptr [r14], r15
    *(uint8_t*)0x7fff001fee47 = t682;
    *(uint8_t*)0x7fff001fee46 = t683;
    *(uint8_t*)0x7fff001fee45 = t684;
    *(uint8_t*)0x7fff001fee44 = t685;
    *(uint8_t*)0x7fff001fee43 = t686;
    *(uint8_t*)0x7fff001fee42 = t687;
    *(uint8_t*)0x7fff001fee41 = t688;
    *(uint64_t*)0x7fff001fee40 = v9277;

    // 0x141b0bc68: mov qword ptr [r14 + 8], r11
    *(uint8_t*)0x7fff001fee4f = t689;
    *(uint8_t*)0x7fff001fee4e = t690;
    *(uint8_t*)0x7fff001fee4d = t691;
    *(uint8_t*)0x7fff001fee4c = t692;
    *(uint8_t*)0x7fff001fee4b = t693;
    *(uint8_t*)0x7fff001fee4a = t694;
    *(uint8_t*)0x7fff001fee49 = t695;
    *(uint64_t*)0x7fff001fee48 = v8121;

    // 0x141b0bc6c: mov qword ptr [r14 + 0x88], rsi
    *(uint8_t*)0x7fff001feecf = t696;
    *(uint8_t*)0x7fff001feece = t697;
    *(uint8_t*)0x7fff001feecd = t698;
    *(uint8_t*)0x7fff001feecc = t699;
    *(uint8_t*)0x7fff001feecb = t700;
    *(uint8_t*)0x7fff001feeca = t701;
    *(uint8_t*)0x7fff001feec9 = t702;
    *(uint64_t*)0x7fff001feec8 = v8590;

    // 0x141b0bc73: mov qword ptr [r14 + 0xf0], rdi
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v8817;

    // 0x141b0bc7e: mov qword ptr [r14 + 0x100], rsi
    *(uint8_t*)0x7fff001fef47 = t703;
    *(uint8_t*)0x7fff001fef46 = t704;
    *(uint8_t*)0x7fff001fef45 = t705;
    *(uint8_t*)0x7fff001fef44 = t706;
    *(uint8_t*)0x7fff001fef43 = t707;
    *(uint8_t*)0x7fff001fef42 = t708;
    *(uint8_t*)0x7fff001fef41 = t709;
    *(uint64_t*)0x7fff001fef40 = v9323;

    // 0x141b0bc85: mov qword ptr [r14 + 0x120], r13
    *(uint8_t*)0x7fff001fef67 = t710;
    *(uint8_t*)0x7fff001fef66 = t711;
    *(uint8_t*)0x7fff001fef65 = t712;
    *(uint8_t*)0x7fff001fef64 = t713;
    *(uint8_t*)0x7fff001fef63 = t714;
    *(uint8_t*)0x7fff001fef62 = t715;
    *(uint8_t*)0x7fff001fef61 = t716;
    *(uint64_t*)0x7fff001fef60 = v9033;

    // 0x141b0bc8c: mov qword ptr [r14 + 0x158], r10
    *(uint8_t*)0x7fff001fef9f = t717;
    *(uint8_t*)0x7fff001fef9e = t718;
    *(uint8_t*)0x7fff001fef9d = t719;
    *(uint8_t*)0x7fff001fef9c = t720;
    *(uint8_t*)0x7fff001fef9b = t721;
    *(uint8_t*)0x7fff001fef9a = t722;
    *(uint8_t*)0x7fff001fef99 = t723;
    *(uint64_t*)0x7fff001fef98 = v9101;

    // 0x141b0bd01: mov qword ptr [r14 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t724;
    *(uint8_t*)0x7fff001fefb6 = t725;
    *(uint8_t*)0x7fff001fefb5 = t726;
    *(uint8_t*)0x7fff001fefb4 = t727;
    *(uint8_t*)0x7fff001fefb3 = t728;
    *(uint8_t*)0x7fff001fefb2 = t729;
    *(uint8_t*)0x7fff001fefb1 = t730;
    *(uint64_t*)0x7fff001fefb0 = v9515;

    // 0x141b0bd91: mov qword ptr [r14 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t731;
    *(uint8_t*)0x7fff001fefde = t732;
    *(uint8_t*)0x7fff001fefdd = t733;
    *(uint8_t*)0x7fff001fefdc = t734;
    *(uint8_t*)0x7fff001fefdb = t735;
    *(uint8_t*)0x7fff001fefda = t736;
    *(uint8_t*)0x7fff001fefd9 = t737;
    *(uint64_t*)0x7fff001fefd8 = v9652;

    // 0x1403cc094: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0xc0;
    *(uint64_t*)0x7fff001fee38 = 0x1403cc099;

    // 0x1403cc0a1: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3c;
    *(uint8_t*)0x7fff001feff9 = 0xc0;
    *(uint64_t*)0x7fff001feff8 = 0x1403cc0a5;

    // 0x1401b087e: push rsi
    *(uint8_t*)0x7fff001feff7 = t738;
    *(uint8_t*)0x7fff001feff6 = t739;
    *(uint8_t*)0x7fff001feff5 = t740;
    *(uint8_t*)0x7fff001feff4 = t741;
    *(uint8_t*)0x7fff001feff3 = t742;
    *(uint8_t*)0x7fff001feff2 = t743;
    *(uint8_t*)0x7fff001feff1 = t744;
    *(uint64_t*)0x7fff001feff0 = v9929;

    // 0x1401b087f: push rdi
    *(uint8_t*)0x7fff001fefef = t745;
    *(uint8_t*)0x7fff001fefee = t746;
    *(uint8_t*)0x7fff001fefed = t747;
    *(uint8_t*)0x7fff001fefec = t748;
    *(uint8_t*)0x7fff001fefeb = t749;
    *(uint8_t*)0x7fff001fefea = t750;
    *(uint8_t*)0x7fff001fefe9 = t751;
    *(uint64_t*)0x7fff001fefe8 = v9961;

    // 0x1401b0880: push rbx
    *(uint8_t*)0x7fff001fefe7 = t752;
    *(uint8_t*)0x7fff001fefe6 = t753;
    *(uint8_t*)0x7fff001fefe5 = t754;
    *(uint8_t*)0x7fff001fefe4 = t755;
    *(uint8_t*)0x7fff001fefe3 = t756;
    *(uint8_t*)0x7fff001fefe2 = t757;
    *(uint8_t*)0x7fff001fefe1 = t758;
    *(uint64_t*)0x7fff001fefe0 = v9959;

    // 0x1401b090a: call r9
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x1;
    *(uint8_t*)0x7fff001fefbb = 0x40;
    *(uint8_t*)0x7fff001fefba = 0x1b;
    *(uint8_t*)0x7fff001fefb9 = 0x9;
    *(uint64_t*)0x7fff001fefb8 = 0x1401b090d;

    // 0x8f704458a60cdb32: add byte ptr [rax], al
    *(uint8_t*)0x0 = t759;
    *(uint8_t*)0x0 = t759;

    // 0x8f704458a60cdb34: add byte ptr [rax], al
    *(uint8_t*)0x0 = t760;
    *(uint8_t*)0x0 = t760;

    // 0x8f704458a60cdb36: add byte ptr [rax], al
    *(uint8_t*)0x0 = t761;
    *(uint8_t*)0x0 = t761;

    // 0x8f704458a60cdb38: add byte ptr [rax], al
    *(uint8_t*)0x0 = t762;
    *(uint8_t*)0x0 = t762;

    // 0x8f704458a60cdb3a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t763;
    *(uint8_t*)0x0 = t763;

    // 0x8f704458a60cdb3c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t764;
    *(uint8_t*)0x0 = t764;

    // 0x8f704458a60cdb3e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t765;
    *(uint8_t*)0x0 = t765;

    // 0x8f704458a60cdb40: add byte ptr [rax], al
    *(uint8_t*)0x0 = t766;
    *(uint8_t*)0x0 = t766;

    // 0x8f704458a60cdb42: add byte ptr [rax], al
    *(uint8_t*)0x0 = t767;
    *(uint8_t*)0x0 = t767;

    // 0x8f704458a60cdb44: add byte ptr [rax], al
    *(uint8_t*)0x0 = t768;
    *(uint8_t*)0x0 = t768;

    // 0x8f704458a60cdb46: add byte ptr [rax], al
    *(uint8_t*)0x0 = t769;
    *(uint8_t*)0x0 = t769;

    // 0x8f704458a60cdb48: add byte ptr [rax], al
    *(uint8_t*)0x0 = t770;
    *(uint8_t*)0x0 = t770;

    // 0x8f704458a60cdb4a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t771;
    *(uint8_t*)0x0 = t771;

    // 0x8f704458a60cdb4c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t772;
    *(uint8_t*)0x0 = t772;

    // 0x8f704458a60cdb4e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t773;
    *(uint8_t*)0x0 = t773;

    // 0x8f704458a60cdb50: add byte ptr [rax], al
    *(uint8_t*)0x0 = t774;
    *(uint8_t*)0x0 = t774;

    // 0x8f704458a60cdb52: add byte ptr [rax], al
    *(uint8_t*)0x0 = t775;
    *(uint8_t*)0x0 = t775;

    // 0x8f704458a60cdb54: add byte ptr [rax], al
    *(uint8_t*)0x0 = t776;
    *(uint8_t*)0x0 = t776;

    // 0x8f704458a60cdb56: add byte ptr [rax], al
    *(uint8_t*)0x0 = t777;
    *(uint8_t*)0x0 = t777;

    // 0x8f704458a60cdb58: add byte ptr [rax], al
    *(uint8_t*)0x0 = t778;
    *(uint8_t*)0x0 = t778;

    // 0x8f704458a60cdb5a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t779;
    *(uint8_t*)0x0 = t779;

    // 0x8f704458a60cdb5c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t780;
    *(uint8_t*)0x0 = t780;

    // 0x8f704458a60cdb5e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t781;
    *(uint8_t*)0x0 = t781;

    // 0x8f704458a60cdb60: add byte ptr [rax], al
    *(uint8_t*)0x0 = t782;
    *(uint8_t*)0x0 = t782;

    // 0x8f704458a60cdb62: add byte ptr [rax], al
    *(uint8_t*)0x0 = t783;
    *(uint8_t*)0x0 = t783;

    // 0x8f704458a60cdb64: add byte ptr [rax], al
    *(uint8_t*)0x0 = t784;
    *(uint8_t*)0x0 = t784;

    // 0x8f704458a60cdb66: add byte ptr [rax], al
    *(uint8_t*)0x0 = t785;
    *(uint8_t*)0x0 = t785;

    // 0x8f704458a60cdb68: add byte ptr [rax], al
    *(uint8_t*)0x0 = t786;
    *(uint8_t*)0x0 = t786;

    // 0x8f704458a60cdb6a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t787;
    *(uint8_t*)0x0 = t787;

    // 0x8f704458a60cdb6c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t788;
    *(uint8_t*)0x0 = t788;

    // 0x8f704458a60cdb6e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t789;
    *(uint8_t*)0x0 = t789;

    // 0x8f704458a60cdb70: add byte ptr [rax], al
    *(uint8_t*)0x0 = t790;
    *(uint8_t*)0x0 = t790;

    // 0x8f704458a60cdb72: add byte ptr [rax], al
    *(uint8_t*)0x0 = t791;
    *(uint8_t*)0x0 = t791;

    // 0x8f704458a60cdb74: add byte ptr [rax], al
    *(uint8_t*)0x0 = t792;
    *(uint8_t*)0x0 = t792;

    // 0x8f704458a60cdb76: add byte ptr [rax], al
    *(uint8_t*)0x0 = t793;
    *(uint8_t*)0x0 = t793;

    // 0x8f704458a60cdb78: add byte ptr [rax], al
    *(uint8_t*)0x0 = t794;
    *(uint8_t*)0x0 = t794;

    // 0x8f704458a60cdb7a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t795;
    *(uint8_t*)0x0 = t795;

    // 0x8f704458a60cdb7c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t796;
    *(uint8_t*)0x0 = t796;

    // 0x8f704458a60cdb7e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t797;
    *(uint8_t*)0x0 = t797;

    // 0x8f704458a60cdb80: add byte ptr [rax], al
    *(uint8_t*)0x0 = t798;
    *(uint8_t*)0x0 = t798;

    // 0x8f704458a60cdb82: add byte ptr [rax], al
    *(uint8_t*)0x0 = t799;
    *(uint8_t*)0x0 = t799;
```
