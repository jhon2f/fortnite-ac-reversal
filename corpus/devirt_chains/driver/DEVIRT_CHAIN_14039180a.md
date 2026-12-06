# Devirtualized pseudocode — chain driver_14039180a

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14039180a` |
| seed | `0x7dbc2dcca503ed1e` |
| insns_emulated | `1447` |
| expected_insns | `1386` |
| halt_reason | `top_level_ret` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1403a7303` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1236 |
| raw mem_writes | 1885 |
| stmts after lifting | 3121 |
| constant-only writes before fold | 1385 |
| constant-only writes after fold  | 1385 |
| byte-stores coalesced | 189 |
| stmts killed by DCE | 984 |
| CSE duplicate RHS avoided | 12 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.11 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001ff080
   rip = 0x0
```

## CSE common sub-expressions

```
    t1 = (v3983 ^ v3981)
    t2 = (v3985 * v3981)
    t3 = (v3996 >> 0x3c)
    t4 = (v4005 >> 0x20)
    t5 = (v4007 >> (zext<64>(extract<7:0>(v3998)) & 0x3f))
    t6 = (v4014 ^ v3992)
    t7 = (v4030 ^ v4028)
    t8 = (v4032 * v4028)
    t9 = (v4043 >> 0x3c)
   t10 = (v4052 >> 0x20)
   t11 = (v4054 >> (zext<64>(extract<7:0>(v4045)) & 0x3f))
   t12 = (v4021 * v3981)
   t13 = (v4061 ^ v4039)
   t14 = (v4072 * v4028)
   t15 = (v4079 ^ v4068)
   t16 = (v4092 ^ v4090)
   t17 = (v4096 * v4090)
   t18 = (v4107 >> 0x3c)
   t19 = (v4116 >> 0x20)
   t20 = (v4118 >> (zext<64>(extract<7:0>(v4109)) & 0x3f))
   t21 = (v4132 + v4083)
   t22 = (v4125 ^ v4103)
   t23 = (v4142 * v4090)
   t24 = (v4149 ^ v4068)
   t25 = (v4160 ^ v4153)
   t26 = (v4171 ^ v4169)
   t27 = (v4184 * v4169)
   t28 = (v4195 >> 0x3c)
   t29 = (v4204 >> 0x20)
   t30 = (v4206 >> (zext<64>(extract<7:0>(v4197)) & 0x3f))
   t31 = (v4213 ^ v4191)
   t32 = (v4220 * v4169)
   t33 = (v4227 ^ v4068)
   t34 = (v4238 ^ v4231)
   t35 = (v4240 | v4162)
   t36 = concat(0x0, ((v4314 == 1) ? 0x1 : 0x0))
   t37 = (v4094 ^ v4318)
   t38 = (v4320 * v4318)
   t39 = (v4331 >> 0x3c)
   t40 = (v4340 >> 0x20)
   t41 = (v4342 >> (zext<64>(extract<7:0>(v4333)) & 0x3f))
   t42 = (v4349 ^ v4327)
   t43 = (v4356 * v4318)
   t44 = (v4363 ^ v4068)
   t45 = concat(0x0, ((v4382 == 1) ? 0x1 : 0x0))
   t46 = zext<?>(v4388)
   t47 = (v4411 ^ v4407)
   t48 = (v4413 * v4407)
   t49 = (v4424 >> 0x3c)
   t50 = (v4433 >> 0x20)
   t51 = (v4435 >> (zext<64>(extract<7:0>(v4426)) & 0x3f))
   t52 = (v4451 ^ v4449)
   t53 = (v4455 * v4449)
   t54 = (v4466 >> 0x3c)
   t55 = (v4475 >> 0x20)
   t56 = (v4477 >> (zext<64>(extract<7:0>(v4468)) & 0x3f))
   t57 = (v4442 ^ v4420)
   t58 = (v4491 * v4407)
   t59 = (v4484 ^ v4462)
   t60 = (v4502 * v4449)
   t61 = (v4509 ^ v4498)
   t62 = (v4520 ^ v4513)
   t63 = (v4544 ^ v4542)
   t64 = (v4546 * v4542)
   t65 = (v4557 >> 0x3c)
   t66 = (v4566 >> 0x20)
   t67 = (v4568 >> (zext<64>(extract<7:0>(v4559)) & 0x3f))
   t68 = (v4575 ^ v4553)
   t69 = (v4582 * v4542)
   t70 = (v4589 ^ v4498)
   t71 = (v4600 ^ v4593)
   t72 = (v4624 ^ v4622)
   t73 = (v4626 * v4622)
   t74 = (v4637 >> 0x3c)
   t75 = (v4646 >> 0x20)
   t76 = (v4648 >> (zext<64>(extract<7:0>(v4639)) & 0x3f))
   t77 = (v4655 ^ v4633)
   t78 = (v4662 * v4622)
   t79 = (v4669 ^ v4498)
   t80 = (v4680 ^ v4673)
   t81 = (v4134 * v4389)
   t82 = (v4719 - v4702)
   t83 = (v4721 + 0x15afd)
   t84 = (v4754 | v4529)
   t85 = (v4756 | v4689)
   t86 = concat(0x0, ((v4768 == 1) ? 0x1 : 0x0))
   t87 = zext<?>(v4774)
   t88 = (v4797 ^ v4795)
   t89 = (v4799 * v4795)
   t90 = (v4810 >> 0x3c)
   t91 = (v4819 >> 0x20)
   t92 = (v4821 >> (zext<64>(extract<7:0>(v4812)) & 0x3f))
   t93 = (v4828 ^ v4806)
   t94 = (v4835 * v4795)
   t95 = (v4842 ^ v4498)
   t96 = (v4750 + v4702)
   t97 = (v4846 - v4853)
   t98 = (v4926 + v4878)
   t99 = (v4928 * v4782)
  t100 = (v4853 + v5081)
  t101 = (v5100 - v5098)
  t102 = (v5276 - v4853)
  t103 = (v5278 - v5081)
  t104 = (v5286 - v5112)
  t105 = (v5302 + v5294)
  t106 = (v5098 + v3598)
  t107 = (v5312 + v5112)
  t108 = (v5328 + v5320)
  t109 = (v5378 - v5370)
  t110 = (v5388 + v5380)
  t111 = (v5398 | v4737)
  t112 = (v5428 | v5110)
  t113 = (v5430 | v5400)
  t114 = (v5390 * v5444)
  t115 = (v5420 + v5451)
  t116 = -(v5475)
  t117 = (v5492 + v5475)
  t118 = -(v5504)
  t119 = (v5514 + v5504)
  t120 = (v5530 * v5455)
  t121 = (v5538 + v5528)
  t122 = (v5552 | v4602)
  t123 = (v5565 - v5567)
  t124 = concat(extract<63:8>(v5455), 0x0)
  t125 = (v5554 | v4522)
  t126 = concat(extract<63:8>(v5457), ((v5591 == 0) ? 0x1 : 0x0))
  t127 = concat(extract<63:8>(v5457), (((v5591 == 0) ? 0x1 : 0x0) & 0xae))
  t128 = zext<?>(v5686)
  t129 = (v5687 | v5485)
  t130 = (v5689 * v5569)
  t131 = (v5696 + v5567)
  t132 = -(v5719)
  t133 = (v5731 + v5719)
  t134 = -(v5754)
  t135 = (v5764 + v5754)
  t136 = (v5885 * v5887)
  t137 = (v5887 * v5893)
  t138 = (v5901 + v5899)
  t139 = (v5889 + v5846)
  t140 = (v5915 + v5911)
  t141 = (v5931 + v5923)
  t142 = (v5933 + v5342)
  t143 = zext<?>(v6047)
  t144 = zext<?>(v6108)
  t145 = zext<?>(v6199)
  t146 = zext<?>(v6260)
  t147 = zext<?>(v6291)
  t148 = zext<?>(v6322)
  t149 = zext<?>(v6503)
  t150 = zext<?>(v6594)
  t151 = zext<?>(v6655)
  t152 = zext<?>(v6746)
  t153 = (v6799 + v6797)
  t154 = (v6820 + v6797)
  t155 = (v6801 + 0x140003dc3)
  t156 = (v6849 + v6841)
  t157 = (v6887 ^ v6885)
  t158 = concat(0x0, (((~(v6921) & ~(v6925)) == 1) ? 0x1 : 0x0))
  t159 = (v6953 - v6889)
  t160 = (v6980 + v6972)
  t161 = (v6982 * v6938)
  t162 = concat(0x0, (((~(v7005) & ~(v7009)) == 1) ? 0x1 : 0x0))
  t163 = (v7028 ^ v6885)
  t164 = (v7030 - v6889)
  t165 = (v7037 - v6990)
  t166 = (v7053 + v7045)
  t167 = (v7055 * v7013)
  t168 = (v6889 + v6883)
  t169 = (v7067 + v6990)
  t170 = (v7075 + v7063)
  t171 = (v7115 & v7102)
  t172 = (v7026 >> 0x1f)
  t173 = (v7124 & v7102)
  t174 = (v7131 * 0x4f28bb1b)
  t175 = (v7142 << 0x1f)
  t176 = (v7117 * 0x4f28bb1b)
  t177 = (v7144 + v7151)
  t178 = (v7117 * 0x5dfcee5b)
  t179 = (v7178 << 0x1f)
  t180 = (v7180 + v7166)
  t181 = (v7206 & v7208)
  t182 = (v7208 & v7187)
  t183 = zext<?>(v7224)
  t184 = zext<?>(v7227)
  t185 = zext<?>(v7235)
  t186 = zext<?>(v7246)
  t187 = zext<?>(v7251)
  t188 = zext<?>(v7259)
  t189 = zext<?>(v7268)
  t190 = zext<?>(v7271)
  t191 = zext<?>(v7280)
  t192 = (v7288 >> 0x1d)
  t193 = (v7187 >> 0x1c)
  t194 = zext<?>(v7304)
  t195 = concat(0x0, ((v7321 == 1) ? 0x1 : 0x0))
  t196 = concat(0x0, (((~(v7338) & ~(v7342)) == 1) ? 0x1 : 0x0))
  t197 = zext<?>(v7346)
  t198 = zext<?>(v7357)
  t199 = zext<?>(v7362)
  t200 = zext<?>(v7370)
  t201 = zext<?>(v7379)
  t202 = zext<?>(v7388)
  t203 = (v7380 << 0x1d)
  t204 = (v7281 | v7396)
  t205 = concat(extract<63:8>(v7396), ((v7415 == 1) ? 0x1 : 0x0))
  t206 = concat(0x0, (((v7321 == 1) ? 0x1 : 0x0) & ((v7415 == 1) ? 0x1 : 0x0)))
  t207 = concat(extract<63:8>(v7347), ((v7428 == 1) ? 0x1 : 0x0))
  t208 = concat(extract<63:8>(v7347), (((v7428 == 1) ? 0x1 : 0x0) | (((v7321 == 1) ? 0x1 : 0x0) & ((v7415 == 1) ? 0x1 : 0x0))))
  t209 = zext<?>(v7445)
  t210 = zext<?>(v7448)
  t211 = zext<?>(v7456)
  t212 = zext<?>(v7465)
  t213 = (v7443 >> 0x3e)
  t214 = zext<?>(v7481)
  t215 = zext<?>(v7486)
  t216 = zext<?>(v7495)
  t217 = zext<?>(v7500)
  t218 = (v7174 >> 0x1f)
  t219 = zext<?>(v7516)
  t220 = (v7138 >> 0x1f)
  t221 = zext<?>(v7532)
  t222 = (v7541 >> 0x3a)
  t223 = concat(0x0, (((~(v7559) & ~(v7563)) == 1) ? 0x1 : 0x0))
  t224 = zext<?>(v7567)
  t225 = concat(0x0, (((~(v7585) & ~(v7589)) == 1) ? 0x1 : 0x0))
  t226 = zext<?>(v7593)
  t227 = (v7217 >> 0x39)
  t228 = concat(extract<63:8>(v7594), (extract<7:0>(v7593) << 0x5))
  t229 = concat(extract<63:8>(v7602), (extract<7:0>(v7602) | (extract<7:0>(v7593) << 0x5)))
  t230 = concat(extract<63:8>(v7609), (extract<7:0>(v7593) << 0x4))
  t231 = concat(extract<63:8>(v7602), ((extract<7:0>(v7602) | (extract<7:0>(v7593) << 0x5)) & 0x28))
  t232 = concat(extract<63:8>(v7474), (((~(v7641) & ~(v7645)) == 1) ? 0x1 : 0x0))
  t233 = zext<?>(v7649)
  t234 = zext<?>(v7658)
  t235 = concat(extract<63:8>(v7659), ((v7672 == 1) ? 0x1 : 0x0))
  t236 = concat(0x0, ((((~(v7338) & ~(v7342)) == 1) ? 0x1 : 0x0) & ((v7672 == 1) ? 0x1 : 0x0)))
  t237 = concat(0x0, (((((~(v7338) & ~(v7342)) == 1) ? 0x1 : 0x0) & ((v7672 == 1) ? 0x1 : 0x0)) | (((~(v7641) & ~(v7645)) == 1) ? 0x1 : 0x0)))
  t238 = concat(0x0, ((((((~(v7338) & ~(v7342)) == 1) ? 0x1 : 0x0) & ((v7672 == 1) ? 0x1 : 0x0)) | (((~(v7641) & ~(v7645)) == 1) ? 0x1 : 0x0)) | ((extract<7:0>(v7602) | (extract<7:0>(v7593) << 0x5)) & 0x28)))
  t239 = concat(extract<63:8>(v7543), (extract<7:0>(v7543) | (extract<7:0>(v7593) << 0x4)))
  t240 = concat(extract<63:8>(v7543), ((extract<7:0>(v7543) | (extract<7:0>(v7593) << 0x4)) + (((v7428 == 1) ? 0x1 : 0x0) | (((v7321 == 1) ? 0x1 : 0x0) & ((v7415 == 1) ? 0x1 : 0x0)))))
  t241 = concat(extract<63:8>(v7543), (((extract<7:0>(v7543) | (extract<7:0>(v7593) << 0x4)) + (((v7428 == 1) ? 0x1 : 0x0) | (((v7321 == 1) ? 0x1 : 0x0) & ((v7415 == 1) ? 0x1 : 0x0)))) - ((((((~(v7338) & ~(v7342)) == 1) ? 0x1 : 0x0) & ((v7672 == 1) ? 0x1 : 0x0)) | (((~(v7641) & ~(v7645)) == 1) ? 0x1 : 0x0)) | ((extract<7:0>(v7602) | (extract<7:0>(v7593) << 0x5)) & 0x28))))
  t242 = concat(extract<63:8>(v7543), ((((extract<7:0>(v7543) | (extract<7:0>(v7593) << 0x4)) + (((v7428 == 1) ? 0x1 : 0x0) | (((v7321 == 1) ? 0x1 : 0x0) & ((v7415 == 1) ? 0x1 : 0x0)))) - ((((((~(v7338) & ~(v7342)) == 1) ? 0x1 : 0x0) & ((v7672 == 1) ? 0x1 : 0x0)) | (((~(v7641) & ~(v7645)) == 1) ? 0x1 : 0x0)) | ((extract<7:0>(v7602) | (extract<7:0>(v7593) << 0x5)) & 0x28))) + 0x14))
  t243 = zext<?>(v7744)
  t244 = (v7745 << 0x3a)
  t245 = (v7754 & v7403)
  t246 = (v7756 | v7747)
  t247 = (v7770 ^ v7772)
  t248 = (v7774 - v7763)
  t249 = (v7802 + v7781)
  t250 = (v7804 * v7827)
  t251 = (v7829 + v7789)
  t252 = (v7936 ^ v7772)
  t253 = (v7938 + v7949)
  t254 = (v7967 + v7957)
  t255 = (v7977 ^ v7772)
  t256 = (v7979 + v7949)
  t257 = (v7994 + v7986)
  t258 = (v8004 ^ v7772)
  t259 = (v8006 + v7949)
  t260 = (v8021 + v8013)
  t261 = (v8033 ^ v7772)
  t262 = (v8035 + v7965)
  t263 = (v8050 + v8042)
  t264 = (v8062 ^ v7772)
  t265 = (v8064 + v7965)
  t266 = (v8079 + v8071)
  t267 = (v8093 ^ v8091)
  t268 = (v8095 * v8091)
  t269 = (v8106 >> 0x3c)
  t270 = (v8115 >> 0x20)
  t271 = (v8117 >> (zext<64>(extract<7:0>(v8108)) & 0x3f))
  t272 = (v8124 ^ v8102)
  t273 = (v8140 ^ v8138)
  t274 = (v8142 * v8138)
  t275 = (v8153 >> 0x3c)
  t276 = (v8162 >> 0x20)
  t277 = (v8164 >> (zext<64>(extract<7:0>(v8155)) & 0x3f))
  t278 = (v8131 * v8091)
  t279 = (v8171 ^ v8149)
  t280 = (v8182 * v8138)
  t281 = (v8189 ^ v8178)
  t282 = (v8202 ^ v8200)
  t283 = (v8206 * v8200)
  t284 = (v8217 >> 0x3c)
  t285 = (v8226 >> 0x20)
  t286 = (v8228 >> (zext<64>(extract<7:0>(v8219)) & 0x3f))
  t287 = (v8242 + v8193)
  t288 = (v8235 ^ v8213)
  t289 = (v8252 * v8200)
  t290 = (v8259 ^ v8178)
  t291 = (v8270 ^ v8263)
  t292 = (v8281 ^ v8279)
  t293 = (v8294 * v8279)
  t294 = (v8305 >> 0x3c)
  t295 = (v8314 >> 0x20)
  t296 = (v8316 >> (zext<64>(extract<7:0>(v8307)) & 0x3f))
  t297 = (v8323 ^ v8301)
  t298 = (v8330 * v8279)
  t299 = (v8337 ^ v8178)
  t300 = (v8348 ^ v8341)
  t301 = (v7969 * v7827)
  t302 = (v7996 * v7827)
  t303 = (v8031 * v7827)
  t304 = (v8060 * v7827)
  t305 = (v8089 * v7827)
  t306 = (v8350 | v8272)
  t307 = concat(0x0, ((v8424 == 1) ? 0x1 : 0x0))
  t308 = (v8204 ^ v8428)
  t309 = (v8430 * v8428)
  t310 = (v8441 >> 0x3c)
  t311 = (v8450 >> 0x20)
  t312 = (v8452 >> (zext<64>(extract<7:0>(v8443)) & 0x3f))
  t313 = (v8459 ^ v8437)
  t314 = (v8466 * v8428)
  t315 = (v8473 ^ v8178)
  t316 = concat(0x0, ((v8492 == 1) ? 0x1 : 0x0))
  t317 = zext<?>(v8498)
  t318 = (v8521 ^ v8517)
  t319 = (v8523 * v8517)
  t320 = (v8534 >> 0x3c)
  t321 = (v8543 >> 0x20)
  t322 = (v8545 >> (zext<64>(extract<7:0>(v8536)) & 0x3f))
  t323 = (v8561 ^ v8559)
  t324 = (v8565 * v8559)
  t325 = (v8576 >> 0x3c)
  t326 = (v8585 >> 0x20)
  t327 = (v8587 >> (zext<64>(extract<7:0>(v8578)) & 0x3f))
  t328 = (v8552 ^ v8530)
  t329 = (v8601 * v8517)
  t330 = (v8594 ^ v8572)
  t331 = (v8612 * v8559)
  t332 = (v8619 ^ v8608)
  t333 = (v8630 ^ v8623)
  t334 = (v8654 ^ v8652)
  t335 = (v8656 * v8652)
  t336 = (v8667 >> 0x3c)
  t337 = (v8676 >> 0x20)
  t338 = (v8678 >> (zext<64>(extract<7:0>(v8669)) & 0x3f))
  t339 = (v8685 ^ v8663)
  t340 = (v8692 * v8652)
  t341 = (v8699 ^ v8608)
  t342 = (v8710 ^ v8703)
  t343 = (v8734 ^ v8732)
  t344 = (v8736 * v8732)
  t345 = (v8747 >> 0x3c)
  t346 = (v8756 >> 0x20)
  t347 = (v8758 >> (zext<64>(extract<7:0>(v8749)) & 0x3f))
  t348 = (v8765 ^ v8743)
  t349 = (v8772 * v8732)
  t350 = (v8779 ^ v8608)
  t351 = (v8790 ^ v8783)
  t352 = (v8244 * v8499)
  t353 = zext<?>(v8818)
  t354 = concat(extract<63:8>(v8819), ((((~(v6921) & ~(v6925)) == 1) ? 0x1 : 0x0) & extract<7:0>(v8821)))
  t355 = (v8830 - v8812)
  t356 = (v8832 + 0x15afd)
  t357 = zext<?>(v8849)
  t358 = (v8840 * v8850)
  t359 = (v8867 | v8639)
  t360 = (v8869 | v8799)
  t361 = concat(0x0, ((v8881 == 1) ? 0x1 : 0x0))
  t362 = zext<?>(v8887)
  t363 = (v8910 ^ v8908)
  t364 = (v8912 * v8908)
  t365 = (v8923 >> 0x3c)
  t366 = (v8932 >> 0x20)
  t367 = (v8934 >> (zext<64>(extract<7:0>(v8925)) & 0x3f))
  t368 = (v8941 ^ v8919)
  t369 = (v8948 * v8908)
  t370 = (v8955 ^ v8608)
  t371 = (v8863 + v8812)
  t372 = (v8959 - v8966)
  t373 = (v9001 ^ v8999)
  t374 = (v9003 * v8999)
  t375 = (v9014 >> 0x3c)
  t376 = (v9023 >> 0x20)
  t377 = (v9025 >> (zext<64>(extract<7:0>(v9016)) & 0x3f))
  t378 = (v9039 + v8991)
  t379 = (v9032 ^ v9010)
  t380 = (v9049 * v8999)
  t381 = (v9062 ^ v9060)
  t382 = (v9064 * v9060)
  t383 = (v9075 >> 0x3c)
  t384 = (v9084 >> 0x20)
  t385 = (v9086 >> (zext<64>(extract<7:0>(v9077)) & 0x3f))
  t386 = (v9093 ^ v9071)
  t387 = (v9100 * v9060)
  t388 = (v9107 ^ v9056)
  t389 = (v9118 ^ v9111)
  t390 = (v9129 ^ v9127)
  t391 = (v9131 * v9127)
  t392 = (v9142 >> 0x3c)
  t393 = (v9151 >> 0x20)
  t394 = (v9153 >> (zext<64>(extract<7:0>(v9144)) & 0x3f))
  t395 = (v9160 ^ v9138)
  t396 = (v9167 * v9127)
  t397 = (v9174 ^ v9056)
  t398 = (v9185 ^ v9178)
  t399 = (v9041 * v8895)
  t400 = zext<?>(v9200)
  t401 = concat(extract<63:8>(v9201), (extract<7:0>(v9198) & (((~(v7005) & ~(v7009)) == 1) ? 0x1 : 0x0)))
  t402 = (v8966 + v9194)
  t403 = (v9214 - v9212)
  t404 = zext<?>(v9225)
  t405 = (v9216 * v9226)
  t406 = (v9187 | v9120)
  t407 = concat(extract<63:8>(v9201), ((v9237 == 1) ? 0x1 : 0x0))
  t408 = concat(extract<63:8>(v9201), (((v9237 == 1) ? 0x1 : 0x0) & (((~(v7005) & ~(v7009)) == 1) ? 0x1 : 0x0)))
  t409 = (v9250 ^ v9248)
  t410 = (v9252 * v9248)
  t411 = (v9263 >> 0x3c)
  t412 = (v9272 >> 0x20)
  t413 = (v9274 >> (zext<64>(extract<7:0>(v9265)) & 0x3f))
  t414 = (v9281 ^ v9259)
  t415 = (v9288 * v9248)
  t416 = (v9295 ^ v9056)
  t417 = concat(0x0, ((v9321 == 1) ? 0x1 : 0x0))
  t418 = (v9327 ^ v9325)
  t419 = (v9329 * v9325)
  t420 = (v9340 >> 0x3c)
  t421 = (v9349 >> 0x20)
  t422 = (v9351 >> (zext<64>(extract<7:0>(v9342)) & 0x3f))
  t423 = zext<?>(v9366)
  t424 = zext<?>(v9369)
  t425 = (v9358 ^ v9336)
  t426 = (v9377 * v9325)
  t427 = (v9384 ^ v9056)
  t428 = (v9395 - v8966)
  t429 = (v9397 - v9194)
  t430 = (v9405 - v9228)
  t431 = (v9421 + v9413)
  t432 = (v9212 + v7706)
  t433 = (v9431 + v9228)
  t434 = (v9447 + v9439)
  t435 = (v9423 * v9370)
  t436 = (v9449 + v9457)
  t437 = (v9480 ^ v9198)
  t438 = (v9482 + v7856)
  t439 = (v9497 - v9489)
  t440 = (v9507 + v9499)
  t441 = (v9517 | v8850)
  t442 = (v9537 + v9489)
  t443 = (v9547 | v9226)
  t444 = (v9549 | v9519)
  t445 = (v9556 | v9370)
  t446 = (v9509 * v9563)
  t447 = (v9539 + v9570)
  t448 = (v9592 - v9594)
  t449 = (v9226 | v9370)
  t450 = (v9596 * v9604)
  t451 = (v9611 + v9594)
  t452 = (v9588 - v9623)
  t453 = (v9625 * v9604)
  t454 = (v9633 + v9623)
  t455 = (v9645 - v9647)
  t456 = (v9649 * v9574)
  t457 = (v9657 + v9647)
  t458 = (v9671 | v8712)
  t459 = zext<?>(v9680)
  t460 = concat(extract<63:8>(v9681), ~(extract<7:0>(v9198)))
  t461 = concat(extract<63:8>(v9574), ((v6900 == 1) ? 0x1 : 0x0))
  t462 = concat(extract<63:8>(v9681), (~(extract<7:0>(v9198)) | ((v6900 == 1) ? 0x1 : 0x0)))
  t463 = (v9673 | v8632)
  t464 = concat(extract<63:8>(v9576), ((v9711 == 0) ? 0x1 : 0x0))
  t465 = concat(extract<63:8>(v9576), (((v9711 == 0) ? 0x1 : 0x0) | ((v6900 == 1) ? 0x1 : 0x0)))
  t466 = concat(extract<63:8>(v9576), ((((v9711 == 0) ? 0x1 : 0x0) | ((v6900 == 1) ? 0x1 : 0x0)) & (~(extract<7:0>(v9198)) | ((v6900 == 1) ? 0x1 : 0x0))))
  t467 = zext<?>(v9806)
  t468 = (v9807 | v9604)
  t469 = (v9809 * v9689)
  t470 = (v9841 - v9839)
  t471 = (v9843 * v9604)
  t472 = (v9851 + v9839)
  t473 = (v8989 - v9874)
  t474 = (v9876 * v9604)
  t475 = (v9884 + v9874)
  t476 = (v9920 ^ v6885)
  t477 = (v9929 + v9922)
  t478 = (v9950 + v9388)
  t479 = (v9952 * v9370)
  t480 = (v9964 + v9966)
  t481 = (v9976 + v9968)
  t482 = (v9978 + v9960)
  t483 = (v10005 * v10007)
  t484 = (v10007 * v10013)
  t485 = (v10021 + v10019)
  t486 = (v10023 * v9604)
  t487 = (v10009 + v9966)
  t488 = (v10035 + v10031)
  t489 = (v10051 + v10043)
  t490 = (v10053 + v9461)
  t491 = extract<63:56>(v2048)
  t492 = extract<55:48>(v2048)
  t493 = extract<47:40>(v2048)
  t494 = extract<39:32>(v2048)
  t495 = extract<31:24>(v2048)
  t496 = extract<23:16>(v2048)
  t497 = extract<15:8>(v2048)
  t498 = extract<63:56>(v2050)
  t499 = extract<55:48>(v2050)
  t500 = extract<47:40>(v2050)
  t501 = extract<39:32>(v2050)
  t502 = extract<31:24>(v2050)
  t503 = extract<23:16>(v2050)
  t504 = extract<15:8>(v2050)
  t505 = extract<63:56>(v2054)
  t506 = extract<55:48>(v2054)
  t507 = extract<47:40>(v2054)
  t508 = extract<39:32>(v2054)
  t509 = extract<31:24>(v2054)
  t510 = extract<23:16>(v2054)
  t511 = extract<15:8>(v2054)
  t512 = extract<63:56>(v2058)
  t513 = extract<55:48>(v2058)
  t514 = extract<47:40>(v2058)
  t515 = extract<39:32>(v2058)
  t516 = extract<31:24>(v2058)
  t517 = extract<23:16>(v2058)
  t518 = extract<15:8>(v2058)
  t519 = extract<63:56>(v2056)
  t520 = extract<55:48>(v2056)
  t521 = extract<47:40>(v2056)
  t522 = extract<39:32>(v2056)
  t523 = extract<31:24>(v2056)
  t524 = extract<23:16>(v2056)
  t525 = extract<15:8>(v2056)
  t526 = extract<63:56>(v2051)
  t527 = extract<55:48>(v2051)
  t528 = extract<47:40>(v2051)
  t529 = extract<39:32>(v2051)
  t530 = extract<31:24>(v2051)
  t531 = extract<23:16>(v2051)
  t532 = extract<15:8>(v2051)
  t533 = extract<63:56>(v2053)
  t534 = extract<55:48>(v2053)
  t535 = extract<47:40>(v2053)
  t536 = extract<39:32>(v2053)
  t537 = extract<31:24>(v2053)
  t538 = extract<23:16>(v2053)
  t539 = extract<15:8>(v2053)
  t540 = extract<63:56>(v2055)
  t541 = extract<55:48>(v2055)
  t542 = extract<47:40>(v2055)
  t543 = extract<39:32>(v2055)
  t544 = extract<31:24>(v2055)
  t545 = extract<23:16>(v2055)
  t546 = extract<15:8>(v2055)
  t547 = extract<63:56>(v2057)
  t548 = extract<55:48>(v2057)
  t549 = extract<47:40>(v2057)
  t550 = extract<39:32>(v2057)
  t551 = extract<31:24>(v2057)
  t552 = extract<23:16>(v2057)
  t553 = extract<15:8>(v2057)
  t554 = extract<63:56>(v2403)
  t555 = extract<55:48>(v2403)
  t556 = extract<47:40>(v2403)
  t557 = extract<39:32>(v2403)
  t558 = extract<31:24>(v2403)
  t559 = extract<23:16>(v2403)
  t560 = extract<15:8>(v2403)
  t561 = extract<63:56>(v2059)
  t562 = extract<55:48>(v2059)
  t563 = extract<47:40>(v2059)
  t564 = extract<39:32>(v2059)
  t565 = extract<31:24>(v2059)
  t566 = extract<23:16>(v2059)
  t567 = extract<15:8>(v2059)
  t568 = extract<63:56>(v2049)
  t569 = extract<55:48>(v2049)
  t570 = extract<47:40>(v2049)
  t571 = extract<39:32>(v2049)
  t572 = extract<31:24>(v2049)
  t573 = extract<23:16>(v2049)
  t574 = extract<15:8>(v2049)
  t575 = extract<63:56>(v3704)
  t576 = extract<55:48>(v3704)
  t577 = extract<47:40>(v3704)
  t578 = extract<39:32>(v3704)
  t579 = extract<31:24>(v3704)
  t580 = extract<23:16>(v3704)
  t581 = extract<15:8>(v3704)
  t582 = extract<63:56>(v3731)
  t583 = extract<55:48>(v3731)
  t584 = extract<47:40>(v3731)
  t585 = extract<39:32>(v3731)
  t586 = extract<31:24>(v3731)
  t587 = extract<23:16>(v3731)
  t588 = extract<15:8>(v3731)
  t589 = extract<63:56>(v3759)
  t590 = extract<55:48>(v3759)
  t591 = extract<47:40>(v3759)
  t592 = extract<39:32>(v3759)
  t593 = extract<31:24>(v3759)
  t594 = extract<23:16>(v3759)
  t595 = extract<15:8>(v3759)
  t596 = extract<63:56>(v3772)
  t597 = extract<55:48>(v3772)
  t598 = extract<47:40>(v3772)
  t599 = extract<39:32>(v3772)
  t600 = extract<31:24>(v3772)
  t601 = extract<23:16>(v3772)
  t602 = extract<15:8>(v3772)
  t603 = extract<63:56>(v3785)
  t604 = extract<55:48>(v3785)
  t605 = extract<47:40>(v3785)
  t606 = extract<39:32>(v3785)
  t607 = extract<31:24>(v3785)
  t608 = extract<23:16>(v3785)
  t609 = extract<15:8>(v3785)
  t610 = extract<63:56>(v4094)
  t611 = extract<55:48>(v4094)
  t612 = extract<47:40>(v4094)
  t613 = extract<39:32>(v4094)
  t614 = extract<31:24>(v4094)
  t615 = extract<23:16>(v4094)
  t616 = extract<15:8>(v4094)
  t617 = (v4367 - v4374)
  t618 = (extract<31:0>(v4386) & extract<31:0>(v4316))
  t619 = extract<63:56>(v4389)
  t620 = extract<55:48>(v4389)
  t621 = extract<47:40>(v4389)
  t622 = extract<39:32>(v4389)
  t623 = extract<31:24>(v4388)
  t624 = extract<23:16>(v4388)
  t625 = extract<15:8>(v4388)
  t626 = extract<63:56>(v4522)
  t627 = extract<55:48>(v4522)
  t628 = extract<47:40>(v4522)
  t629 = extract<39:32>(v4522)
  t630 = extract<31:24>(v4522)
  t631 = extract<23:16>(v4522)
  t632 = extract<15:8>(v4522)
  t633 = extract<63:56>(v4602)
  t634 = extract<55:48>(v4602)
  t635 = extract<47:40>(v4602)
  t636 = extract<39:32>(v4602)
  t637 = extract<31:24>(v4602)
  t638 = extract<23:16>(v4602)
  t639 = extract<15:8>(v4602)
  t640 = extract<63:56>(v4682)
  t641 = extract<55:48>(v4682)
  t642 = extract<47:40>(v4682)
  t643 = extract<39:32>(v4682)
  t644 = extract<31:24>(v4682)
  t645 = extract<23:16>(v4682)
  t646 = extract<15:8>(v4682)
  t647 = (extract<31:0>(v4772) & 0x1)
  t648 = extract<63:56>(v4775)
  t649 = extract<55:48>(v4775)
  t650 = extract<47:40>(v4775)
  t651 = extract<39:32>(v4775)
  t652 = extract<31:24>(v4774)
  t653 = extract<23:16>(v4774)
  t654 = extract<15:8>(v4774)
  t655 = extract<63:56>(v5342)
  t656 = extract<55:48>(v5342)
  t657 = extract<47:40>(v5342)
  t658 = extract<39:32>(v5342)
  t659 = extract<31:24>(v5342)
  t660 = extract<23:16>(v5342)
  t661 = extract<15:8>(v5342)
  t662 = extract<63:56>(v5400)
  t663 = extract<55:48>(v5400)
  t664 = extract<47:40>(v5400)
  t665 = extract<39:32>(v5400)
  t666 = extract<31:24>(v5400)
  t667 = extract<23:16>(v5400)
  t668 = extract<15:8>(v5400)
  t669 = extract<63:56>(v5610)
  t670 = extract<55:48>(v5610)
  t671 = extract<47:40>(v5610)
  t672 = extract<39:32>(v5610)
  t673 = extract<31:24>(v5610)
  t674 = extract<23:16>(v5610)
  t675 = extract<15:8>(v5610)
  t676 = extract<63:56>(v5457)
  t677 = extract<55:48>(v5457)
  t678 = extract<47:40>(v5457)
  t679 = extract<39:32>(v5457)
  t680 = extract<31:24>(v5457)
  t681 = extract<23:16>(v5457)
  t682 = extract<15:8>(v5457)
  t683 = extract<63:56>(v5496)
  t684 = extract<55:48>(v5496)
  t685 = extract<47:40>(v5496)
  t686 = extract<39:32>(v5496)
  t687 = extract<31:24>(v5496)
  t688 = extract<23:16>(v5496)
  t689 = extract<15:8>(v5496)
  t690 = extract<63:56>(v5518)
  t691 = extract<55:48>(v5518)
  t692 = extract<47:40>(v5518)
  t693 = extract<39:32>(v5518)
  t694 = extract<31:24>(v5518)
  t695 = extract<23:16>(v5518)
  t696 = extract<15:8>(v5518)
  t697 = extract<63:56>(v5550)
  t698 = extract<55:48>(v5550)
  t699 = extract<47:40>(v5550)
  t700 = extract<39:32>(v5550)
  t701 = extract<31:24>(v5550)
  t702 = extract<23:16>(v5550)
  t703 = extract<15:8>(v5550)
  t704 = (((v5591 == 0) ? 0x1 : 0x0) & 0xae)
  t705 = zext<?>(v5685)
  t706 = extract<63:56>(v5700)
  t707 = extract<55:48>(v5700)
  t708 = extract<47:40>(v5700)
  t709 = extract<39:32>(v5700)
  t710 = extract<31:24>(v5700)
  t711 = extract<23:16>(v5700)
  t712 = extract<15:8>(v5700)
  t713 = extract<63:56>(v5735)
  t714 = extract<55:48>(v5735)
  t715 = extract<47:40>(v5735)
  t716 = extract<39:32>(v5735)
  t717 = extract<31:24>(v5735)
  t718 = extract<23:16>(v5735)
  t719 = extract<15:8>(v5735)
  t720 = extract<63:56>(v5768)
  t721 = extract<55:48>(v5768)
  t722 = extract<47:40>(v5768)
  t723 = extract<39:32>(v5768)
  t724 = extract<31:24>(v5768)
  t725 = extract<23:16>(v5768)
  t726 = extract<15:8>(v5768)
  t727 = concat(v2644, v2645, v2646, v2647, v2648, v2649, v2650, v2651, v2625, v2626, v2627, v2628, v2629, v2630, v2631, v2632)
  t728 = concat(v5777, v5778, v5779, v5780, v5781, v5782, v5783, v5784, v5744, v5745, v5746, v5747, v5748, v5749, v5750, v5751)
  t729 = concat(v2535, v2536, v2537, v2538, v2539, v2540, v2541, v2542, v2524, v2525, v2526, v2527, v2528, v2529, v2530, v2531)
  t730 = concat(v2494, v2495, v2496, v2497, v2498, v2499, v2500, v2501, v5709, v5710, v5711, v5712, v5713, v5714, v5715, v5716)
  t731 = concat(v2472, v2473, v2474, v2475, v2476, v2477, v2478, v2479, v5657, v5658, v5659, v5660, v5661, v5662, v5663, v5664)
  t732 = concat(v2450, v2451, v2452, v2453, v2454, v2455, v2456, v2457, v2431, v2432, v2433, v2434, v2435, v2436, v2437, v2438)
  t733 = concat(v5646, v5647, v5648, v5649, v5650, v5651, v5652, v5653, v2214, v2215, v2216, v2217, v2218, v2219, v2220, v2221)
  t734 = concat(v2184, v2185, v2186, v2187, v2188, v2189, v2190, v2191, v5635, v5636, v5637, v5638, v5639, v5640, v5641, v5642)
  t735 = concat(v2143, v2144, v2145, v2146, v2147, v2148, v2149, v2150, v2124, v2125, v2126, v2127, v2128, v2129, v2130, v2131)
  t736 = concat(v5624, v5625, v5626, v5627, v5628, v5629, v5630, v5631, v5613, v5614, v5615, v5616, v5617, v5618, v5619, v5620)
  t737 = extract<63:56>(v6801)
  t738 = extract<55:48>(v6801)
  t739 = extract<47:40>(v6801)
  t740 = extract<39:32>(v6801)
  t741 = extract<31:24>(v6801)
  t742 = extract<23:16>(v6801)
  t743 = extract<15:8>(v6801)
  t744 = extract<63:56>(v6822)
  t745 = extract<55:48>(v6822)
  t746 = extract<47:40>(v6822)
  t747 = extract<39:32>(v6822)
  t748 = extract<31:24>(v6822)
  t749 = extract<23:16>(v6822)
  t750 = extract<15:8>(v6822)
  t751 = extract<63:56>(v5957)
  t752 = extract<55:48>(v5957)
  t753 = extract<47:40>(v5957)
  t754 = extract<39:32>(v5957)
  t755 = extract<31:24>(v5957)
  t756 = extract<23:16>(v5957)
  t757 = extract<15:8>(v5957)
  t758 = (v6885 - v6896)
  t759 = ((v6900 == 1) ? 0x1 : 0x0)
  t760 = (v6885 - v6910)
  t761 = extract<63:56>(v6885)
  t762 = extract<55:48>(v6885)
  t763 = extract<47:40>(v6885)
  t764 = extract<39:32>(v6885)
  t765 = extract<31:24>(v6885)
  t766 = extract<23:16>(v6885)
  t767 = extract<15:8>(v6885)
  t768 = (v6885 - v6994)
  t769 = extract<63:56>(v7083)
  t770 = extract<55:48>(v7083)
  t771 = extract<47:40>(v7083)
  t772 = extract<39:32>(v7083)
  t773 = extract<31:24>(v7083)
  t774 = extract<23:16>(v7083)
  t775 = extract<15:8>(v7083)
  t776 = extract<63:56>(v7026)
  t777 = extract<55:48>(v7026)
  t778 = extract<47:40>(v7026)
  t779 = extract<39:32>(v7026)
  t780 = extract<31:24>(v7026)
  t781 = extract<23:16>(v7026)
  t782 = extract<15:8>(v7026)
  t783 = extract<63:56>(v7151)
  t784 = extract<55:48>(v7151)
  t785 = extract<47:40>(v7151)
  t786 = extract<39:32>(v7151)
  t787 = extract<31:24>(v7151)
  t788 = extract<23:16>(v7151)
  t789 = extract<15:8>(v7151)
  t790 = extract<31:0>(v7187)
  t791 = (v7224 & 0x627a36c)
  t792 = (v7227 + v7227)
  t793 = extract<31:0>((v7187 + v7244))
  t794 = (v7246 & 0x1fffffff)
  t795 = -(v7235)
  t796 = extract<31:0>((v7187 + v7260))
  t797 = (v7268 + 0x1627a36c)
  t798 = (v7271 & 0x1fffffff)
  t799 = (extract<31:0>(v7297) & 0x15a08d09)
  t800 = (v7251 - 0x1627a36c)
  t801 = (v7280 - v7251)
  t802 = (extract<31:0>(v7290) + extract<31:0>(v7327))
  t803 = extract<31:0>((v7347 + v7355))
  t804 = (v7357 & 0x1fffffff)
  t805 = (v7357 - v7304)
  t806 = (v7370 - extract<31:0>(v7344))
  t807 = (0x1fffffff & v7379)
  t808 = (v7346 & 0x1fffffff)
  t809 = (v7362 - 0xad04684)
  t810 = extract<31:0>(v7443)
  t811 = (v7445 << 0x1f)
  t812 = (v7448 - extract<31:0>(v7443))
  t813 = (v7456 - extract<31:0>(v7443))
  t814 = (extract<31:0>(v7474) * 0x4f28bb1b)
  t815 = (v7481 + v7465)
  t816 = (extract<31:0>(v7131) * 0x5dfcee5b)
  t817 = (v7486 + v7495)
  t818 = (extract<31:0>(v7509) + v7500)
  t819 = (extract<31:0>(v7525) + v7516)
  t820 = (v7151 - v7210)
  t821 = (extract<31:0>(v7565) + v7532)
  t822 = (v7210 - v7217)
  t823 = (extract<31:0>(v7591) + v7567)
  t824 = (v7388 - v7362)
  t825 = (v7304 + extract<31:0>(v7344))
  t826 = -(v7649)
  t827 = (v7658 & 0x1fffffff)
  t828 = extract<63:56>(v7706)
  t829 = extract<55:48>(v7706)
  t830 = extract<47:40>(v7706)
  t831 = extract<39:32>(v7706)
  t832 = extract<31:24>(v7706)
  t833 = extract<23:16>(v7706)
  t834 = extract<15:8>(v7706)
  t835 = ((((extract<7:0>(v7543) | (extract<7:0>(v7593) << 0x4)) + (((v7428 == 1) ? 0x1 : 0x0) | (((v7321 == 1) ? 0x1 : 0x0) & ((v7415 == 1) ? 0x1 : 0x0)))) - ((((((~(v7338) & ~(v7342)) == 1) ? 0x1 : 0x0) & ((v7672 == 1) ? 0x1 : 0x0)) | (((~(v7641) & ~(v7645)) == 1) ? 0x1 : 0x0)) | ((extract<7:0>(v7602) | (extract<7:0>(v7593) << 0x5)) & 0x28))) + 0x14)
  t836 = zext<?>(v7743)
  t837 = extract<63:56>(v7763)
  t838 = extract<55:48>(v7763)
  t839 = extract<47:40>(v7763)
  t840 = extract<39:32>(v7763)
  t841 = extract<31:24>(v7763)
  t842 = extract<23:16>(v7763)
  t843 = extract<15:8>(v7763)
  t844 = extract<63:56>(v7814)
  t845 = extract<55:48>(v7814)
  t846 = extract<47:40>(v7814)
  t847 = extract<39:32>(v7814)
  t848 = extract<31:24>(v7814)
  t849 = extract<23:16>(v7814)
  t850 = extract<15:8>(v7814)
  t851 = extract<63:56>(v7841)
  t852 = extract<55:48>(v7841)
  t853 = extract<47:40>(v7841)
  t854 = extract<39:32>(v7841)
  t855 = extract<31:24>(v7841)
  t856 = extract<23:16>(v7841)
  t857 = extract<15:8>(v7841)
  t858 = extract<63:56>(v7869)
  t859 = extract<55:48>(v7869)
  t860 = extract<47:40>(v7869)
  t861 = extract<39:32>(v7869)
  t862 = extract<31:24>(v7869)
  t863 = extract<23:16>(v7869)
  t864 = extract<15:8>(v7869)
  t865 = extract<63:56>(v7882)
  t866 = extract<55:48>(v7882)
  t867 = extract<47:40>(v7882)
  t868 = extract<39:32>(v7882)
  t869 = extract<31:24>(v7882)
  t870 = extract<23:16>(v7882)
  t871 = extract<15:8>(v7882)
  t872 = extract<63:56>(v7895)
  t873 = extract<55:48>(v7895)
  t874 = extract<47:40>(v7895)
  t875 = extract<39:32>(v7895)
  t876 = extract<31:24>(v7895)
  t877 = extract<23:16>(v7895)
  t878 = extract<15:8>(v7895)
  t879 = extract<63:56>(v7833)
  t880 = extract<55:48>(v7833)
  t881 = extract<47:40>(v7833)
  t882 = extract<39:32>(v7833)
  t883 = extract<31:24>(v7833)
  t884 = extract<23:16>(v7833)
  t885 = extract<15:8>(v7833)
  t886 = extract<63:56>(v8204)
  t887 = extract<55:48>(v8204)
  t888 = extract<47:40>(v8204)
  t889 = extract<39:32>(v8204)
  t890 = extract<31:24>(v8204)
  t891 = extract<23:16>(v8204)
  t892 = extract<15:8>(v8204)
  t893 = extract<63:56>(v8365)
  t894 = extract<55:48>(v8365)
  t895 = extract<47:40>(v8365)
  t896 = extract<39:32>(v8365)
  t897 = extract<31:24>(v8365)
  t898 = extract<23:16>(v8365)
  t899 = extract<15:8>(v8365)
  t900 = extract<63:56>(v8380)
  t901 = extract<55:48>(v8380)
  t902 = extract<47:40>(v8380)
  t903 = extract<39:32>(v8380)
  t904 = extract<31:24>(v8380)
  t905 = extract<23:16>(v8380)
  t906 = extract<15:8>(v8380)
  t907 = extract<63:56>(v8395)
  t908 = extract<55:48>(v8395)
  t909 = extract<47:40>(v8395)
  t910 = extract<39:32>(v8395)
  t911 = extract<31:24>(v8395)
  t912 = extract<23:16>(v8395)
  t913 = extract<15:8>(v8395)
  t914 = (v8477 - v8484)
  t915 = (extract<31:0>(v8496) & extract<31:0>(v8426))
  t916 = extract<63:56>(v8499)
  t917 = extract<55:48>(v8499)
  t918 = extract<47:40>(v8499)
  t919 = extract<39:32>(v8499)
  t920 = extract<31:24>(v8498)
  t921 = extract<23:16>(v8498)
  t922 = extract<15:8>(v8498)
  t923 = extract<63:56>(v8632)
  t924 = extract<55:48>(v8632)
  t925 = extract<47:40>(v8632)
  t926 = extract<39:32>(v8632)
  t927 = extract<31:24>(v8632)
  t928 = extract<23:16>(v8632)
  t929 = extract<15:8>(v8632)
  t930 = extract<63:56>(v8712)
  t931 = extract<55:48>(v8712)
  t932 = extract<47:40>(v8712)
  t933 = extract<39:32>(v8712)
  t934 = extract<31:24>(v8712)
  t935 = extract<23:16>(v8712)
  t936 = extract<15:8>(v8712)
  t937 = extract<63:56>(v8792)
  t938 = extract<55:48>(v8792)
  t939 = extract<47:40>(v8792)
  t940 = extract<39:32>(v8792)
  t941 = extract<31:24>(v8792)
  t942 = extract<23:16>(v8792)
  t943 = extract<15:8>(v8792)
  t944 = extract<31:0>(v8816)
  t945 = ((((~(v6921) & ~(v6925)) == 1) ? 0x1 : 0x0) & extract<7:0>(v8821))
  t946 = zext<?>(v8848)
  t947 = extract<63:56>(v8850)
  t948 = extract<55:48>(v8850)
  t949 = extract<47:40>(v8850)
  t950 = extract<39:32>(v8850)
  t951 = extract<31:24>(v8849)
  t952 = extract<23:16>(v8849)
  t953 = extract<15:8>(v8849)
  t954 = (extract<31:0>(v8885) & extract<31:0>(v8816))
  t955 = extract<63:56>(v8888)
  t956 = extract<55:48>(v8888)
  t957 = extract<47:40>(v8888)
  t958 = extract<39:32>(v8888)
  t959 = extract<31:24>(v8887)
  t960 = extract<23:16>(v8887)
  t961 = extract<15:8>(v8887)
  t962 = extract<63:56>(v8976)
  t963 = extract<55:48>(v8976)
  t964 = extract<47:40>(v8976)
  t965 = extract<39:32>(v8976)
  t966 = extract<31:24>(v8976)
  t967 = extract<23:16>(v8976)
  t968 = extract<15:8>(v8976)
  t969 = extract<31:0>(v9198)
  t970 = (extract<7:0>(v9198) & (((~(v7005) & ~(v7009)) == 1) ? 0x1 : 0x0))
  t971 = zext<?>(v9224)
  t972 = (v9299 - v9306)
  t973 = (((v9237 == 1) ? 0x1 : 0x0) & (((~(v7005) & ~(v7009)) == 1) ? 0x1 : 0x0))
  t974 = zext<?>(v9365)
  t975 = (extract<31:0>(v9323) & v9366)
  t976 = extract<63:56>(v9461)
  t977 = extract<55:48>(v9461)
  t978 = extract<47:40>(v9461)
  t979 = extract<39:32>(v9461)
  t980 = extract<31:24>(v9461)
  t981 = extract<23:16>(v9461)
  t982 = extract<15:8>(v9461)
  t983 = extract<63:56>(v9519)
  t984 = extract<55:48>(v9519)
  t985 = extract<47:40>(v9519)
  t986 = extract<39:32>(v9519)
  t987 = extract<31:24>(v9519)
  t988 = extract<23:16>(v9519)
  t989 = extract<15:8>(v9519)
  t990 = extract<63:56>(v9715)
  t991 = extract<55:48>(v9715)
  t992 = extract<47:40>(v9715)
  t993 = extract<39:32>(v9715)
  t994 = extract<31:24>(v9715)
  t995 = extract<23:16>(v9715)
  t996 = extract<15:8>(v9715)
  t997 = extract<63:56>(v9730)
  t998 = extract<55:48>(v9730)
  t999 = extract<47:40>(v9730)
  t1000 = extract<39:32>(v9730)
  t1001 = extract<31:24>(v9730)
  t1002 = extract<23:16>(v9730)
  t1003 = extract<15:8>(v9730)
  t1004 = extract<63:56>(v9576)
  t1005 = extract<55:48>(v9576)
  t1006 = extract<47:40>(v9576)
  t1007 = extract<39:32>(v9576)
  t1008 = extract<31:24>(v9576)
  t1009 = extract<23:16>(v9576)
  t1010 = extract<15:8>(v9576)
  t1011 = extract<63:56>(v9615)
  t1012 = extract<55:48>(v9615)
  t1013 = extract<47:40>(v9615)
  t1014 = extract<39:32>(v9615)
  t1015 = extract<31:24>(v9615)
  t1016 = extract<23:16>(v9615)
  t1017 = extract<15:8>(v9615)
  t1018 = extract<63:56>(v9637)
  t1019 = extract<55:48>(v9637)
  t1020 = extract<47:40>(v9637)
  t1021 = extract<39:32>(v9637)
  t1022 = extract<31:24>(v9637)
  t1023 = extract<23:16>(v9637)
  t1024 = extract<15:8>(v9637)
  t1025 = extract<63:56>(v9669)
  t1026 = extract<55:48>(v9669)
  t1027 = extract<47:40>(v9669)
  t1028 = extract<39:32>(v9669)
  t1029 = extract<31:24>(v9669)
  t1030 = extract<23:16>(v9669)
  t1031 = extract<15:8>(v9669)
  t1032 = ((((v9711 == 0) ? 0x1 : 0x0) | ((v6900 == 1) ? 0x1 : 0x0)) & (~(extract<7:0>(v9198)) | ((v6900 == 1) ? 0x1 : 0x0)))
  t1033 = zext<?>(v9805)
  t1034 = extract<63:56>(v9820)
  t1035 = extract<55:48>(v9820)
  t1036 = extract<47:40>(v9820)
  t1037 = extract<39:32>(v9820)
  t1038 = extract<31:24>(v9820)
  t1039 = extract<23:16>(v9820)
  t1040 = extract<15:8>(v9820)
  t1041 = extract<63:56>(v9855)
  t1042 = extract<55:48>(v9855)
  t1043 = extract<47:40>(v9855)
  t1044 = extract<39:32>(v9855)
  t1045 = extract<31:24>(v9855)
  t1046 = extract<23:16>(v9855)
  t1047 = extract<15:8>(v9855)
  t1048 = extract<63:56>(v9888)
  t1049 = extract<55:48>(v9888)
  t1050 = extract<47:40>(v9888)
  t1051 = extract<39:32>(v9888)
  t1052 = extract<31:24>(v9888)
  t1053 = extract<23:16>(v9888)
  t1054 = extract<15:8>(v9888)
  t1055 = extract<63:56>(v9907)
  t1056 = extract<55:48>(v9907)
  t1057 = extract<47:40>(v9907)
  t1058 = extract<39:32>(v9907)
  t1059 = extract<31:24>(v9907)
  t1060 = extract<23:16>(v9907)
  t1061 = extract<15:8>(v9907)
  t1062 = extract<63:56>(v9931)
  t1063 = extract<55:48>(v9931)
  t1064 = extract<47:40>(v9931)
  t1065 = extract<39:32>(v9931)
  t1066 = extract<31:24>(v9931)
  t1067 = extract<23:16>(v9931)
  t1068 = extract<15:8>(v9931)
  t1069 = extract<63:56>(v9986)
  t1070 = extract<55:48>(v9986)
  t1071 = extract<47:40>(v9986)
  t1072 = extract<39:32>(v9986)
  t1073 = extract<31:24>(v9986)
  t1074 = extract<23:16>(v9986)
  t1075 = extract<15:8>(v9986)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x142b77fb8: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1420d2956: mov rbp, rsp
    rbp = v2783;

    // 0x1420d2960: mov r10, qword ptr [r12 + 0xa8]
    r10 = v2315;

    // 0x1420d2968: mov r9, qword ptr [r12 + 0x1a0]
    r9 = v2744;

    // 0x1420d29c3: imul rcx, rdx
    rcx = v2904;

    // 0x1420d29d9: mov rdi, rdx
    rdi = v2933;

    // 0x1420d29e0: mov r15, qword ptr [r12 + 0xf0]
    r15 = v2406;

    // 0x1420d2a08: imul rdx, rdi
    rdx = v2977;

    // 0x1420d2a22: mov rcx, r15
    rcx = v2948;

    // 0x1420d2a36: mov r14, r8
    r14 = v3060;

    // 0x1420d2a48: add r14, rax
    r14 = v3073;

    // 0x1420d2a52: mov rsi, rdi
    rsi = v3096;

    // 0x1420d2a59: add rsi, r14
    rsi = v3088;

    // 0x1420d2a60: mov r12, r14
    r12 = v3088;

    // 0x1420d2aa0: mov rbx, rsi
    rbx = v3109;

    // 0x1420d2afa: mov rcx, qword ptr [rbp - 0x28]
    rcx = v2948;

    // 0x1420d2b2d: mov rax, rdx
    rax = v3139;

    // 0x1420d2b84: mov rsi, qword ptr [rbp - 0x50]
    rsi = v2673;

    // 0x1420d2b88: mov rcx, qword ptr [rsi]
    rcx = v2710;

    // 0x1420d2bb7: mov rdi, qword ptr [rbp - 0x38]
    rdi = v2807;

    // 0x1420d2bc1: mov rdx, rcx
    rdx = v3653;

    // 0x1420d2bd8: mov rax, rsi
    rax = v3596;

    // 0x1420d2bdb: mov rsi, qword ptr [rsi + 8]
    rsi = v2048;

    // 0x1420d2be6: mov r15, qword ptr [rbp - 0x60]
    r15 = v2933;

    // 0x1420d2bea: imul rcx, r15
    rcx = v3694;

    // 0x1420d2bf1: mov rdx, qword ptr [rax + 0x50]
    rdx = v2054;

    // 0x1420d2bf9: mov r11, qword ptr [rax + 0x88]
    r11 = v2058;

    // 0x1420d2c00: mov rdx, qword ptr [rax + 0xc0]
    rdx = v2390;

    // 0x1420d2c0b: mov rdx, qword ptr [rax + 0x100]
    rdx = v2055;

    // 0x1420d2c19: mov rdx, qword ptr [rax + 0x150]
    rdx = v2403;

    // 0x1420d2c27: mov rdx, qword ptr [rax + 0x158]
    rdx = v2059;

    // 0x1420d2c35: mov rax, qword ptr [rax + 0x198]
    rax = v2729;

    // 0x1420d2c4d: mov rdx, qword ptr [rbp - 0x30]
    rdx = v3005;

    // 0x1420d2c66: mov rsi, qword ptr [rbp - 0x18]
    rsi = v2805;

    // 0x1420d2c70: mov rdx, rsi
    rdx = v3839;

    // 0x1420d2cba: mov r12, rsi
    r12 = v3913;

    // 0x1420d2cda: mov r13, rsi
    r13 = v3942;

    // 0x1420d2cfa: mov rbx, rcx
    rbx = v3971;

    // 0x1420d2d07: mov rdi, r11
    rdi = v3744;

    // 0x1420d2d0a: xor rdi, rax
    rdi = t1;

    // 0x1420d2d0d: imul rdi, rax
    rdi = t2;

    // 0x1420d2d11: mov rcx, rdi
    rcx = v3992;

    // 0x1420d2d14: shr rcx, 0x3c
    rcx = t3;

    // 0x1420d2d18: mov rsi, rdi
    rsi = v3992;

    // 0x1420d2d1b: shr rsi, 0x20
    rsi = t4;

    // 0x1420d2d1f: shr rsi, cl
    rsi = t5;

    // 0x1420d2d22: xor rsi, rdi
    rsi = t6;

    // 0x1420d2d2f: mov r10, r11
    r10 = v3744;

    // 0x1420d2d32: xor r10, r9
    r10 = t7;

    // 0x1420d2d35: imul r10, r9
    r10 = t8;

    // 0x1420d2d39: mov rcx, r10
    rcx = v4039;

    // 0x1420d2d3c: shr rcx, 0x3c
    rcx = t9;

    // 0x1420d2d40: mov rdi, r10
    rdi = v4039;

    // 0x1420d2d43: shr rdi, 0x20
    rdi = t10;

    // 0x1420d2d47: shr rdi, cl
    rdi = t11;

    // 0x1420d2d4a: imul rsi, rax
    rsi = t12;

    // 0x1420d2d4e: xor rdi, r10
    rdi = t13;

    // 0x1420d2d51: imul rdi, r9
    rdi = t14;

    // 0x1420d2d55: xor rdi, rsi
    rdi = t15;

    // 0x1420d2d62: mov r10, r11
    r10 = v3744;

    // 0x1420d2d65: mov rax, r11
    rax = v3744;

    // 0x1420d2d68: xor r10, r9
    r10 = t16;

    // 0x1420d2d6b: imul r10, r9
    r10 = t17;

    // 0x1420d2d6f: mov rcx, r10
    rcx = v4103;

    // 0x1420d2d72: shr rcx, 0x3c
    rcx = t18;

    // 0x1420d2d76: mov r11, r10
    r11 = v4103;

    // 0x1420d2d79: shr r11, 0x20
    r11 = t19;

    // 0x1420d2d7d: shr r11, cl
    r11 = t20;

    // 0x1420d2d8a: add rdx, rdi
    rdx = t21;

    // 0x1420d2d8d: xor r11, r10
    r11 = t22;

    // 0x1420d2d90: imul r11, r9
    r11 = t23;

    // 0x1420d2d94: xor r11, rsi
    r11 = t24;

    // 0x1420d2da1: xor rdi, r11
    rdi = t25;

    // 0x1420d2dae: mov r10, rax
    r10 = v4094;

    // 0x1420d2db8: xor r10, r9
    r10 = t26;

    // 0x1420d2dbb: imul r10, r9
    r10 = t27;

    // 0x1420d2dbf: mov rcx, r10
    rcx = v4191;

    // 0x1420d2dc2: shr rcx, 0x3c
    rcx = t28;

    // 0x1420d2dc6: mov r11, r10
    r11 = v4191;

    // 0x1420d2dc9: shr r11, 0x20
    r11 = t29;

    // 0x1420d2dcd: shr r11, cl
    r11 = t30;

    // 0x1420d2dd0: xor r11, r10
    r11 = t31;

    // 0x1420d2dd3: imul r11, r9
    r11 = t32;

    // 0x1420d2dd7: xor r11, rsi
    r11 = t33;

    // 0x1420d2de4: xor rcx, r11
    rcx = t34;

    // 0x1420d2de7: imul r14, r15
    r14 = v3859;

    // 0x1420d2deb: imul r8, r15
    r8 = v3886;

    // 0x1420d2def: imul r12, r15
    r12 = v3921;

    // 0x1420d2dfa: imul r13, r15
    r13 = v3950;

    // 0x1420d2e05: imul rbx, r15
    rbx = v3979;

    // 0x1420d2e0d: mov r13, r15
    r13 = v3717;

    // 0x1420d2e12: or rcx, rdi
    rcx = t35;

    // 0x1420d2e15: sete bl
    rbx = t36;

    // 0x1420d2e22: xor rax, rdi
    rax = t37;

    // 0x1420d2e25: imul rax, rdi
    rax = t38;

    // 0x1420d2e29: mov rcx, rax
    rcx = v4327;

    // 0x1420d2e2c: shr rcx, 0x3c
    rcx = t39;

    // 0x1420d2e30: mov r10, rax
    r10 = v4327;

    // 0x1420d2e33: shr r10, 0x20
    r10 = t40;

    // 0x1420d2e37: shr r10, cl
    r10 = t41;

    // 0x1420d2e3a: xor r10, rax
    r10 = t42;

    // 0x1420d2e3d: imul r10, rdi
    r10 = t43;

    // 0x1420d2e41: xor r10, rsi
    r10 = t44;

    // 0x1420d2e56: sete al
    rax = t45;

    // 0x1420d2e59: and eax, ebx
    rax = t46;

    // 0x1420d2e69: mov rbx, qword ptr [rbp - 0x48]
    rbx = v3731;

    // 0x1420d2e6d: mov r9, rbx
    r9 = v4409;

    // 0x1420d2e70: xor r9, rsi
    r9 = t47;

    // 0x1420d2e73: imul r9, rsi
    r9 = t48;

    // 0x1420d2e77: mov rcx, r9
    rcx = v4420;

    // 0x1420d2e7a: shr rcx, 0x3c
    rcx = t49;

    // 0x1420d2e7e: mov rdi, r9
    rdi = v4420;

    // 0x1420d2e81: shr rdi, 0x20
    rdi = t50;

    // 0x1420d2e85: shr rdi, cl
    rdi = t51;

    // 0x1420d2e92: mov r11, rbx
    r11 = v4409;

    // 0x1420d2e95: mov r15, rbx
    r15 = v4409;

    // 0x1420d2e98: xor r11, r10
    r11 = t52;

    // 0x1420d2e9b: imul r11, r10
    r11 = t53;

    // 0x1420d2e9f: mov rcx, r11
    rcx = v4462;

    // 0x1420d2ea2: shr rcx, 0x3c
    rcx = t54;

    // 0x1420d2ea6: mov rbx, r11
    rbx = v4462;

    // 0x1420d2ea9: shr rbx, 0x20
    rbx = t55;

    // 0x1420d2ead: shr rbx, cl
    rbx = t56;

    // 0x1420d2eb0: xor rdi, r9
    rdi = t57;

    // 0x1420d2eb3: imul rdi, rsi
    rdi = t58;

    // 0x1420d2eb7: xor rbx, r11
    rbx = t59;

    // 0x1420d2eba: imul rbx, r10
    rbx = t60;

    // 0x1420d2ebe: xor rbx, rdi
    rbx = t61;

    // 0x1420d2ecb: xor rcx, rbx
    rcx = t62;

    // 0x1420d2ece: mov rbx, rcx
    rbx = v4522;

    // 0x1420d2ee2: mov r9, r15
    r9 = v4453;

    // 0x1420d2ee5: xor r9, rsi
    r9 = t63;

    // 0x1420d2ee8: imul r9, rsi
    r9 = t64;

    // 0x1420d2eec: mov rcx, r9
    rcx = v4553;

    // 0x1420d2eef: shr rcx, 0x3c
    rcx = t65;

    // 0x1420d2ef3: mov r10, r9
    r10 = v4553;

    // 0x1420d2ef6: shr r10, 0x20
    r10 = t66;

    // 0x1420d2efa: shr r10, cl
    r10 = t67;

    // 0x1420d2efd: xor r10, r9
    r10 = t68;

    // 0x1420d2f00: imul r10, rsi
    r10 = t69;

    // 0x1420d2f04: xor r10, rdi
    r10 = t70;

    // 0x1420d2f11: xor rcx, r10
    rcx = t71;

    // 0x1420d2f14: mov r12, rcx
    r12 = v4602;

    // 0x1420d2f28: mov r9, r15
    r9 = v4453;

    // 0x1420d2f2b: xor r9, rsi
    r9 = t72;

    // 0x1420d2f2e: imul r9, rsi
    r9 = t73;

    // 0x1420d2f32: mov rcx, r9
    rcx = v4633;

    // 0x1420d2f35: shr rcx, 0x3c
    rcx = t74;

    // 0x1420d2f39: mov r10, r9
    r10 = v4633;

    // 0x1420d2f3c: shr r10, 0x20
    r10 = t75;

    // 0x1420d2f40: shr r10, cl
    r10 = t76;

    // 0x1420d2f43: xor r10, r9
    r10 = t77;

    // 0x1420d2f46: imul r10, rsi
    r10 = t78;

    // 0x1420d2f4a: xor r10, rdi
    r10 = t79;

    // 0x1420d2f57: xor rcx, r10
    rcx = t80;

    // 0x1420d2f5a: mov r10, rcx
    r10 = v4682;

    // 0x1420d2f61: imul rdx, rax
    rdx = t81;

    // 0x1420d2f65: mov r9, qword ptr [rbp - 0x10]
    r9 = v2860;

    // 0x1420d2f6c: mov r11, qword ptr [rbp - 0x38]
    r11 = v2807;

    // 0x1420d2f7d: sub rsi, rdx
    rsi = t82;

    // 0x1420d2f80: add rsi, 0x15afd
    rsi = t83;

    // 0x1420d2f8e: imul rsi, rax
    rsi = v4729;

    // 0x1420d2f92: mov rcx, r12
    rcx = v4609;

    // 0x1420d2f95: or rcx, rbx
    rcx = t84;

    // 0x1420d2f98: or rcx, r10
    rcx = t85;

    // 0x1420d2fa0: sete al
    rax = t86;

    // 0x1420d2fa3: and eax, r9d
    rax = t87;

    // 0x1420d2fa6: mov r12, rax
    r12 = v4775;

    // 0x1420d2fb7: mov r10, r15
    r10 = v4453;

    // 0x1420d2fba: xor r10, r9
    r10 = t88;

    // 0x1420d2fbd: imul r10, r9
    r10 = t89;

    // 0x1420d2fc1: mov rcx, r10
    rcx = v4806;

    // 0x1420d2fc4: shr rcx, 0x3c
    rcx = t90;

    // 0x1420d2fc8: mov rbx, r10
    rbx = v4806;

    // 0x1420d2fcb: shr rbx, 0x20
    rbx = t91;

    // 0x1420d2fcf: shr rbx, cl
    rbx = t92;

    // 0x1420d2fd2: xor rbx, r10
    rbx = t93;

    // 0x1420d2fd5: imul rbx, r9
    rbx = t94;

    // 0x1420d2fd9: xor rbx, rdi
    rbx = t95;

    // 0x1420d2fdc: add rsi, rdx
    rsi = t96;

    // 0x1420d2fef: sub rbx, rsi
    rbx = t97;

    // 0x1420d2ffc: mov r8, r15
    r8 = v4876;

    // 0x1420d2fff: xor r8, rdx
    r8 = v4886;

    // 0x1420d3006: mov rcx, r8
    rcx = v4897;

    // 0x1420d300d: mov rax, r8
    rax = v4897;

    // 0x1420d3021: add rdi, rbx
    rdi = t98;

    // 0x1420d3035: mov r8, r15
    r8 = v4876;

    // 0x1420d3038: xor r8, rdx
    r8 = v4947;

    // 0x1420d303f: mov rcx, r8
    rcx = v4958;

    // 0x1420d3046: mov r9, r8
    r9 = v4958;

    // 0x1420d3071: mov r9, r15
    r9 = v4876;

    // 0x1420d3074: xor r9, r8
    r9 = v5014;

    // 0x1420d307b: mov rcx, r9
    rcx = v5025;

    // 0x1420d3082: mov rbx, r9
    rbx = v5025;

    // 0x1420d3089: shr rbx, cl
    rbx = v5040;

    // 0x1420d30a3: imul rdi, r12
    rdi = t99;

    // 0x1420d30a7: mov r9, r11
    r9 = v4710;

    // 0x1420d30ad: mov r8, r13
    r8 = v4300;

    // 0x1420d30b3: lea r12, [rsi + rdi]
    r12 = t100;

    // 0x1420d30c1: sub r13, r12
    r13 = t101;

    // 0x1420d30c8: imul r13, r14
    r13 = v5102;

    // 0x1420d30df: mov r10, r15
    r10 = v4876;

    // 0x1420d30e2: xor r10, rdx
    r10 = v5132;

    // 0x1420d30e9: mov rcx, r10
    rcx = v5143;

    // 0x1420d30f0: mov r8, r10
    r8 = v5143;

    // 0x1420d30f7: shr r8, cl
    r8 = v5158;

    // 0x1420d3122: mov rdx, r15
    rdx = v4876;

    // 0x1420d3125: xor rdx, r11
    rdx = v5209;

    // 0x1420d312c: mov rcx, rdx
    rcx = v5220;

    // 0x1420d3133: mov r8, rdx
    r8 = v5220;

    // 0x1420d314d: mov rax, r8
    rax = v5269;

    // 0x1420d3150: sub rax, rsi
    rax = t102;

    // 0x1420d3153: sub rax, rdi
    rax = t103;

    // 0x1420d3156: sub rax, r13
    rax = t104;

    // 0x1420d3163: add rdx, rax
    rdx = t105;

    // 0x1420d3166: add r12, qword ptr [rbp - 0x20]
    r12 = t106;

    // 0x1420d316a: add r12, r13
    r12 = t107;

    // 0x1420d3177: add rax, r12
    rax = t108;

    // 0x1420d317e: add rax, rdx
    rax = v5330;

    // 0x1420d3196: mov rax, qword ptr [rbp - 0xb0]
    rax = v3704;

    // 0x1420d319d: sub rax, rdx
    rax = t109;

    // 0x1420d31aa: add rsi, rax
    rsi = t110;

    // 0x1420d31ad: mov rdi, qword ptr [rbp - 0x10]
    rdi = v4775;

    // 0x1420d31b1: or rdi, qword ptr [rbp - 0x68]
    rdi = t111;

    // 0x1420d31c6: mov rcx, qword ptr [rbp - 0x70]
    rcx = v4389;

    // 0x1420d31ca: or rcx, r14
    rcx = t112;

    // 0x1420d31cd: or rcx, rdi
    rcx = t113;

    // 0x1420d31d0: or rcx, r10
    rcx = v5437;

    // 0x1420d31d3: imul rsi, rcx
    rsi = t114;

    // 0x1420d31d7: mov r11, rcx
    r11 = v5444;

    // 0x1420d31da: add rax, rsi
    rax = t115;

    // 0x1420d31e1: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v4255;

    // 0x1420d31ec: mov rcx, qword ptr [rbp - 0x98]
    rcx = v4270;

    // 0x1420d31f7: mov rcx, qword ptr [rbp - 0x48]
    rcx = v3731;

    // 0x1420d31fb: sub rdi, rcx
    rdi = t116;

    // 0x1420d31fe: or r14, r10
    r14 = v5110;

    // 0x1420d3201: imul rdi, r14
    rdi = v5477;

    // 0x1420d3205: add rdi, rcx
    rdi = t117;

    // 0x1420d3208: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v4094;

    // 0x1420d320f: sub rsi, rcx
    rsi = t118;

    // 0x1420d3212: imul rsi, r14
    rsi = v5506;

    // 0x1420d3216: add rsi, rcx
    rsi = t119;

    // 0x1420d3219: mov rdx, qword ptr [rbp - 0x28]
    rdx = v2948;

    // 0x1420d321d: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v3653;

    // 0x1420d3227: imul rdx, r11
    rdx = t120;

    // 0x1420d322b: add rdx, rcx
    rdx = t121;

    // 0x1420d322e: mov r12, rdx
    r12 = v5542;

    // 0x1420d3231: mov r13, qword ptr [rbp - 0x78]
    r13 = v4682;

    // 0x1420d3235: or r13, qword ptr [rbp - 0x88]
    r13 = t122;

    // 0x1420d3241: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v3759;

    // 0x1420d3248: mov r9, qword ptr [rbp - 0xc0]
    r9 = v3798;

    // 0x1420d324f: sub rcx, r9
    rcx = t123;

    // 0x1420d3252: mov r11b, byte ptr [rbp - 1]
    r11 = t124;

    // 0x1420d3259: or r13, qword ptr [rbp - 0x90]
    r13 = t125;

    // 0x1420d3260: mov r13, qword ptr [rbp - 0x30]
    r13 = v4285;

    // 0x1420d326d: mov r13, qword ptr [rbp - 0x50]
    r13 = v2673;

    // 0x1420d3271: mov rbx, qword ptr [rbp - 0x18]
    rbx = v5342;

    // 0x1420d328f: mov r12, r13
    r12 = v5608;

    // 0x1420d3292: setne al
    rax = t126;

    // 0x1420d3295: or al, r11b
    rax = t126;

    // 0x1420d3298: and al, dl
    rax = t127;

    // 0x1420d329a: movzx eax, al
    rax = t128;

    // 0x1420d329d: or rax, r14
    rax = t129;

    // 0x1420d32a0: imul rax, rcx
    rax = t130;

    // 0x1420d32a4: add rax, r9
    rax = t131;

    // 0x1420d32ae: mov rax, qword ptr [rbp - 0xd0]
    rax = v3772;

    // 0x1420d32b5: mov rcx, qword ptr [rbp - 0x80]
    rcx = v4863;

    // 0x1420d32b9: sub rcx, rax
    rcx = t132;

    // 0x1420d32bc: imul rcx, r14
    rcx = v5723;

    // 0x1420d32c0: add rcx, rax
    rcx = t133;

    // 0x1420d32ca: mov rax, qword ptr [rbp - 0xd8]
    rax = v3785;

    // 0x1420d32d1: sub r15, rax
    r15 = t134;

    // 0x1420d32d4: imul r15, r14
    r15 = v5756;

    // 0x1420d32d8: add r15, rax
    r15 = t135;

    // 0x1420d32e2: mov rax, qword ptr [rbp - 0x28]
    rax = v5595;

    // 0x1420d3320: mov rsi, qword ptr [rbp - 0x20]
    rsi = v3598;

    // 0x1420d3324: mov rdi, qword ptr [rbp - 0x58]
    rdi = v3746;

    // 0x1420d3338: add rdx, rax
    rdx = v5858;

    // 0x1420d334c: mov rdx, qword ptr [rbp - 0x10]
    rdx = v5400;

    // 0x1420d3350: imul rax, rdx
    rax = t136;

    // 0x1420d335e: imul rdx, rcx
    rdx = t137;

    // 0x1420d3362: mov rcx, rdx
    rcx = v5895;

    // 0x1420d336f: add rdx, rcx
    rdx = t138;

    // 0x1420d3372: imul rdx, r14
    rdx = v5903;

    // 0x1420d3376: add rax, rdi
    rax = t139;

    // 0x1420d3379: add rax, rdx
    rax = t140;

    // 0x1420d3386: add rdx, rax
    rdx = t141;

    // 0x1420d3389: add rdx, qword ptr [rbp - 0x18]
    rdx = t142;

    // 0x1420d3394: pop rbp
    rbp = v2057;

    // 0x14038d643: mov rax, qword ptr [r12 + 0x1a0]
    rax = v5811;

    // 0x14038d64b: mov rbx, qword ptr [r12 + 0x1a8]
    rbx = v5866;

    // 0x14038d65a: mov rsp, r12
    rsp = v5667;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    zmm0 = t143;
    zmm0 = t144;
    zmm0 = t145;
    zmm0 = t146;
    zmm0 = t147;
    zmm0 = t148;
    zmm0 = t149;
    zmm0 = t150;
    zmm0 = t151;
    zmm0 = t152;

    // 0x14038d691: mov r12, rsp
    r12 = v6769;

    // 0x141056db5: mov rax, qword ptr [r12]
    rax = v5610;

    // 0x141056dc3: add rcx, rax
    rcx = t153;

    // 0x141056dd4: add rdx, rax
    rdx = t154;

    // 0x141056ddf: add rcx, qword ptr [r12 + 0xc0]
    rcx = t155;

    // 0x141056df1: add rax, rcx
    rax = t156;

    // 0x1420d2956: mov rbp, rsp
    rbp = v6861;

    // 0x1420d2968: mov r9, qword ptr [r12 + 0x1a0]
    r9 = v6822;

    // 0x1420d297a: xor r8, r9
    r8 = t157;

    // 0x1420d29a1: seta dl
    rdx = t158;

    // 0x1420d29b3: sub rax, r8
    rax = t159;

    // 0x1420d29c0: add rcx, rax
    rcx = t160;

    // 0x1420d29c3: imul rcx, rdx
    rcx = t161;

    // 0x1420d29d6: seta dl
    rdx = t162;

    // 0x1420d29d9: mov rdi, rdx
    rdi = v7011;

    // 0x1420d29e0: mov r15, qword ptr [r12 + 0xf0]
    r15 = v5550;

    // 0x1420d29f2: xor rax, r9
    rax = t163;

    // 0x1420d29f5: sub rax, r8
    rax = t164;

    // 0x1420d29f8: sub rax, rcx
    rax = t165;

    // 0x1420d2a05: add rdx, rax
    rdx = t166;

    // 0x1420d2a08: imul rdx, rdi
    rdx = t167;

    // 0x1420d2a0c: add r8, r10
    r8 = t168;

    // 0x1420d2a0f: add r8, rcx
    r8 = t169;

    // 0x1420d2a12: add r8, rdx
    r8 = t170;

    // 0x1420d2a22: mov rcx, r15
    rcx = v7026;

    // 0x1420d2a25: and rcx, rax
    rcx = t171;

    // 0x1420d2a28: shr r15, 0x1f
    r15 = t172;

    // 0x1420d2a2c: and r15, rax
    r15 = t173;

    // 0x1420d2a2f: imul r8, r15, 0x4f28bb1b
    r8 = t174;

    // 0x1420d2a36: mov r14, r8
    r14 = v7138;

    // 0x1420d2a39: shl r14, 0x1f
    r14 = t175;

    // 0x1420d2a3d: imul rax, rcx, 0x4f28bb1b
    rax = t176;

    // 0x1420d2a48: add r14, rax
    r14 = t177;

    // 0x1420d2a4b: imul rdi, rcx, 0x5dfcee5b
    rdi = t178;

    // 0x1420d2a52: mov rsi, rdi
    rsi = v7174;

    // 0x1420d2a55: shl rsi, 0x1f
    rsi = t179;

    // 0x1420d2a59: add rsi, r14
    rsi = t180;

    // 0x1420d2a60: mov r12, r14
    r12 = v7166;

    // 0x1420d2a6d: and r12, rdx
    r12 = t181;

    // 0x1420d2a70: and rdx, rsi
    rdx = t182;

    // 0x1420d2a73: mov ecx, esi
    rcx = t183;

    // 0x1420d2a75: and ecx, 0x627a36c
    rcx = t184;

    // 0x1420d2a7b: add ecx, ecx
    rcx = t185;

    // 0x1420d2a83: lea eax, [rsi + r10]
    rax = t186;

    // 0x1420d2a8d: and eax, r9d
    rax = t187;

    // 0x1420d2a90: neg ecx
    rcx = t188;

    // 0x1420d2a92: lea r14d, [rsi + rcx]
    r14 = t189;

    // 0x1420d2a96: add r14d, 0x1627a36c
    r14 = t190;

    // 0x1420d2a9d: and r14d, r9d
    r14 = t191;

    // 0x1420d2aa0: mov rbx, rsi
    rbx = v7187;

    // 0x1420d2aa3: shr rbx, 0x1d
    rbx = t192;

    // 0x1420d2aa7: shr rsi, 0x1c
    rsi = t193;

    // 0x1420d2aab: and esi, 0x15a08d09
    rsi = t194;

    // 0x1420d2ab7: setb r13b
    r13 = t195;

    // 0x1420d2ac1: seta r10b
    r10 = t196;

    // 0x1420d2ac5: add ebx, r13d
    rbx = t197;

    // 0x1420d2acd: lea eax, [rbx + rcx]
    rax = t198;

    // 0x1420d2ad0: mov r11d, eax
    r11 = t198;

    // 0x1420d2ad3: and r11d, r9d
    r11 = t199;

    // 0x1420d2ad6: sub eax, esi
    rax = t200;

    // 0x1420d2ad8: sub eax, r10d
    rax = t201;

    // 0x1420d2adb: and r9d, eax
    r9 = t202;

    // 0x1420d2ade: shl rax, 0x1d
    rax = t203;

    // 0x1420d2ae2: or r14, rax
    r14 = t204;

    // 0x1420d2aeb: sete al
    rax = t205;

    // 0x1420d2aee: and r13b, al
    r13 = t206;

    // 0x1420d2af4: setb bl
    rbx = t207;

    // 0x1420d2af7: or bl, r13b
    rbx = t208;

    // 0x1420d2afa: mov rcx, qword ptr [rbp - 0x28]
    rcx = v7026;

    // 0x1420d2afe: mov eax, ecx
    rax = t209;

    // 0x1420d2b00: shl eax, 0x1f
    rax = t210;

    // 0x1420d2b03: sub eax, ecx
    rax = t211;

    // 0x1420d2b05: sub eax, ecx
    rax = t212;

    // 0x1420d2b07: shr rcx, 0x3e
    rcx = t213;

    // 0x1420d2b0b: imul r13d, ecx, 0x4f28bb1b
    r13 = t214;

    // 0x1420d2b12: add r13d, eax
    r13 = t215;

    // 0x1420d2b15: imul eax, r15d, 0x5dfcee5b
    rax = t216;

    // 0x1420d2b1c: add r13d, eax
    r13 = t217;

    // 0x1420d2b1f: shr rdi, 0x1f
    rdi = t218;

    // 0x1420d2b23: add edi, r13d
    rdi = t219;

    // 0x1420d2b26: shr r8, 0x1f
    r8 = t220;

    // 0x1420d2b2a: add r8d, edi
    r8 = t221;

    // 0x1420d2b2d: mov rax, rdx
    rax = v7217;

    // 0x1420d2b30: shr rax, 0x3a
    rax = t222;

    // 0x1420d2b3a: seta dil
    rdi = t223;

    // 0x1420d2b3e: add edi, r8d
    rdi = t224;

    // 0x1420d2b47: seta r8b
    r8 = t225;

    // 0x1420d2b4b: add r8d, edi
    r8 = t226;

    // 0x1420d2b4e: shr rdx, 0x39
    rdx = t227;

    // 0x1420d2b52: mov edi, r8d
    rdi = t226;

    // 0x1420d2b55: shl r8b, 5
    r8 = t228;

    // 0x1420d2b59: or dl, r8b
    rdx = t229;

    // 0x1420d2b5c: shl dil, 4
    rdi = t230;

    // 0x1420d2b60: and dl, 0x28
    rdx = t231;

    // 0x1420d2b66: seta cl
    rcx = t232;

    // 0x1420d2b69: add esi, r10d
    rsi = t233;

    // 0x1420d2b6c: neg esi
    rsi = t234;

    // 0x1420d2b74: sete sil
    rsi = t235;

    // 0x1420d2b78: and r10b, sil
    r10 = t236;

    // 0x1420d2b7b: or r10b, cl
    r10 = t237;

    // 0x1420d2b7e: or r10b, dl
    r10 = t238;

    // 0x1420d2b81: or al, dil
    rax = t239;

    // 0x1420d2b84: mov rsi, qword ptr [rbp - 0x50]
    rsi = v6778;

    // 0x1420d2b88: mov rcx, qword ptr [rsi]
    rcx = v6801;

    // 0x1420d2b8f: add al, bl
    rax = t240;

    // 0x1420d2b91: sub al, r10b
    rax = t241;

    // 0x1420d2b94: add al, 0x14
    rax = t242;

    // 0x1420d2b96: movzx eax, al
    rax = t243;

    // 0x1420d2b99: shl rax, 0x3a
    rax = t244;

    // 0x1420d2ba7: and rcx, r14
    rcx = t245;

    // 0x1420d2baa: or rcx, rax
    rcx = t246;

    // 0x1420d2bb7: mov rdi, qword ptr [rbp - 0x38]
    rdi = v6885;

    // 0x1420d2bbb: xor rax, rdi
    rax = t247;

    // 0x1420d2bbe: sub rax, rcx
    rax = t248;

    // 0x1420d2bc1: mov rdx, rcx
    rdx = v7763;

    // 0x1420d2bd5: add rcx, rax
    rcx = t249;

    // 0x1420d2bd8: mov rax, rsi
    rax = v7704;

    // 0x1420d2bdb: mov rsi, qword ptr [rsi + 8]
    rsi = v5457;

    // 0x1420d2be6: mov r15, qword ptr [rbp - 0x60]
    r15 = v7011;

    // 0x1420d2bea: imul rcx, r15
    rcx = t250;

    // 0x1420d2bee: add rcx, rdx
    rcx = t251;

    // 0x1420d2bf1: mov rdx, qword ptr [rax + 0x50]
    rdx = v5496;

    // 0x1420d2bf9: mov r11, qword ptr [rax + 0x88]
    r11 = v5518;

    // 0x1420d2c0b: mov rdx, qword ptr [rax + 0x100]
    rdx = v5700;

    // 0x1420d2c19: mov rdx, qword ptr [rax + 0x150]
    rdx = v5735;

    // 0x1420d2c27: mov rdx, qword ptr [rax + 0x158]
    rdx = v5768;

    // 0x1420d2c4d: mov rdx, qword ptr [rbp - 0x30]
    rdx = v7083;

    // 0x1420d2c5f: xor rax, rdi
    rax = t252;

    // 0x1420d2c66: mov rsi, qword ptr [rbp - 0x18]
    rsi = v6883;

    // 0x1420d2c6d: add rax, rsi
    rax = t253;

    // 0x1420d2c70: mov rdx, rsi
    rdx = v7949;

    // 0x1420d2c7d: add r14, rax
    r14 = t254;

    // 0x1420d2c8a: xor rax, rdi
    rax = t255;

    // 0x1420d2c8d: add rax, rsi
    rax = t256;

    // 0x1420d2c9a: add r8, rax
    r8 = t257;

    // 0x1420d2ca7: xor rax, rdi
    rax = t258;

    // 0x1420d2caa: add rax, rsi
    rax = t259;

    // 0x1420d2cb7: add rsi, rax
    rsi = t260;

    // 0x1420d2cba: mov r12, rsi
    r12 = v8023;

    // 0x1420d2cc7: xor rax, rdi
    rax = t261;

    // 0x1420d2cca: add rax, rdx
    rax = t262;

    // 0x1420d2cd7: add rsi, rax
    rsi = t263;

    // 0x1420d2cda: mov r13, rsi
    r13 = v8052;

    // 0x1420d2ce7: xor rax, rdi
    rax = t264;

    // 0x1420d2cea: add rax, rdx
    rax = t265;

    // 0x1420d2cf7: add rcx, rax
    rcx = t266;

    // 0x1420d2cfa: mov rbx, rcx
    rbx = v8081;

    // 0x1420d2d07: mov rdi, r11
    rdi = v7854;

    // 0x1420d2d0a: xor rdi, rax
    rdi = t267;

    // 0x1420d2d0d: imul rdi, rax
    rdi = t268;

    // 0x1420d2d11: mov rcx, rdi
    rcx = v8102;

    // 0x1420d2d14: shr rcx, 0x3c
    rcx = t269;

    // 0x1420d2d18: mov rsi, rdi
    rsi = v8102;

    // 0x1420d2d1b: shr rsi, 0x20
    rsi = t270;

    // 0x1420d2d1f: shr rsi, cl
    rsi = t271;

    // 0x1420d2d22: xor rsi, rdi
    rsi = t272;

    // 0x1420d2d2f: mov r10, r11
    r10 = v7854;

    // 0x1420d2d32: xor r10, r9
    r10 = t273;

    // 0x1420d2d35: imul r10, r9
    r10 = t274;

    // 0x1420d2d39: mov rcx, r10
    rcx = v8149;

    // 0x1420d2d3c: shr rcx, 0x3c
    rcx = t275;

    // 0x1420d2d40: mov rdi, r10
    rdi = v8149;

    // 0x1420d2d43: shr rdi, 0x20
    rdi = t276;

    // 0x1420d2d47: shr rdi, cl
    rdi = t277;

    // 0x1420d2d4a: imul rsi, rax
    rsi = t278;

    // 0x1420d2d4e: xor rdi, r10
    rdi = t279;

    // 0x1420d2d51: imul rdi, r9
    rdi = t280;

    // 0x1420d2d55: xor rdi, rsi
    rdi = t281;

    // 0x1420d2d62: mov r10, r11
    r10 = v7854;

    // 0x1420d2d65: mov rax, r11
    rax = v7854;

    // 0x1420d2d68: xor r10, r9
    r10 = t282;

    // 0x1420d2d6b: imul r10, r9
    r10 = t283;

    // 0x1420d2d6f: mov rcx, r10
    rcx = v8213;

    // 0x1420d2d72: shr rcx, 0x3c
    rcx = t284;

    // 0x1420d2d76: mov r11, r10
    r11 = v8213;

    // 0x1420d2d79: shr r11, 0x20
    r11 = t285;

    // 0x1420d2d7d: shr r11, cl
    r11 = t286;

    // 0x1420d2d8a: add rdx, rdi
    rdx = t287;

    // 0x1420d2d8d: xor r11, r10
    r11 = t288;

    // 0x1420d2d90: imul r11, r9
    r11 = t289;

    // 0x1420d2d94: xor r11, rsi
    r11 = t290;

    // 0x1420d2da1: xor rdi, r11
    rdi = t291;

    // 0x1420d2dae: mov r10, rax
    r10 = v8204;

    // 0x1420d2db8: xor r10, r9
    r10 = t292;

    // 0x1420d2dbb: imul r10, r9
    r10 = t293;

    // 0x1420d2dbf: mov rcx, r10
    rcx = v8301;

    // 0x1420d2dc2: shr rcx, 0x3c
    rcx = t294;

    // 0x1420d2dc6: mov r11, r10
    r11 = v8301;

    // 0x1420d2dc9: shr r11, 0x20
    r11 = t295;

    // 0x1420d2dcd: shr r11, cl
    r11 = t296;

    // 0x1420d2dd0: xor r11, r10
    r11 = t297;

    // 0x1420d2dd3: imul r11, r9
    r11 = t298;

    // 0x1420d2dd7: xor r11, rsi
    r11 = t299;

    // 0x1420d2de4: xor rcx, r11
    rcx = t300;

    // 0x1420d2de7: imul r14, r15
    r14 = t301;

    // 0x1420d2deb: imul r8, r15
    r8 = t302;

    // 0x1420d2def: imul r12, r15
    r12 = t303;

    // 0x1420d2dfa: imul r13, r15
    r13 = t304;

    // 0x1420d2e05: imul rbx, r15
    rbx = t305;

    // 0x1420d2e0d: mov r13, r15
    r13 = v7827;

    // 0x1420d2e12: or rcx, rdi
    rcx = t306;

    // 0x1420d2e15: sete bl
    rbx = t307;

    // 0x1420d2e22: xor rax, rdi
    rax = t308;

    // 0x1420d2e25: imul rax, rdi
    rax = t309;

    // 0x1420d2e29: mov rcx, rax
    rcx = v8437;

    // 0x1420d2e2c: shr rcx, 0x3c
    rcx = t310;

    // 0x1420d2e30: mov r10, rax
    r10 = v8437;

    // 0x1420d2e33: shr r10, 0x20
    r10 = t311;

    // 0x1420d2e37: shr r10, cl
    r10 = t312;

    // 0x1420d2e3a: xor r10, rax
    r10 = t313;

    // 0x1420d2e3d: imul r10, rdi
    r10 = t314;

    // 0x1420d2e41: xor r10, rsi
    r10 = t315;

    // 0x1420d2e56: sete al
    rax = t316;

    // 0x1420d2e59: and eax, ebx
    rax = t317;

    // 0x1420d2e69: mov rbx, qword ptr [rbp - 0x48]
    rbx = v7841;

    // 0x1420d2e6d: mov r9, rbx
    r9 = v8519;

    // 0x1420d2e70: xor r9, rsi
    r9 = t318;

    // 0x1420d2e73: imul r9, rsi
    r9 = t319;

    // 0x1420d2e77: mov rcx, r9
    rcx = v8530;

    // 0x1420d2e7a: shr rcx, 0x3c
    rcx = t320;

    // 0x1420d2e7e: mov rdi, r9
    rdi = v8530;

    // 0x1420d2e81: shr rdi, 0x20
    rdi = t321;

    // 0x1420d2e85: shr rdi, cl
    rdi = t322;

    // 0x1420d2e92: mov r11, rbx
    r11 = v8519;

    // 0x1420d2e95: mov r15, rbx
    r15 = v8519;

    // 0x1420d2e98: xor r11, r10
    r11 = t323;

    // 0x1420d2e9b: imul r11, r10
    r11 = t324;

    // 0x1420d2e9f: mov rcx, r11
    rcx = v8572;

    // 0x1420d2ea2: shr rcx, 0x3c
    rcx = t325;

    // 0x1420d2ea6: mov rbx, r11
    rbx = v8572;

    // 0x1420d2ea9: shr rbx, 0x20
    rbx = t326;

    // 0x1420d2ead: shr rbx, cl
    rbx = t327;

    // 0x1420d2eb0: xor rdi, r9
    rdi = t328;

    // 0x1420d2eb3: imul rdi, rsi
    rdi = t329;

    // 0x1420d2eb7: xor rbx, r11
    rbx = t330;

    // 0x1420d2eba: imul rbx, r10
    rbx = t331;

    // 0x1420d2ebe: xor rbx, rdi
    rbx = t332;

    // 0x1420d2ecb: xor rcx, rbx
    rcx = t333;

    // 0x1420d2ece: mov rbx, rcx
    rbx = v8632;

    // 0x1420d2ee2: mov r9, r15
    r9 = v8563;

    // 0x1420d2ee5: xor r9, rsi
    r9 = t334;

    // 0x1420d2ee8: imul r9, rsi
    r9 = t335;

    // 0x1420d2eec: mov rcx, r9
    rcx = v8663;

    // 0x1420d2eef: shr rcx, 0x3c
    rcx = t336;

    // 0x1420d2ef3: mov r10, r9
    r10 = v8663;

    // 0x1420d2ef6: shr r10, 0x20
    r10 = t337;

    // 0x1420d2efa: shr r10, cl
    r10 = t338;

    // 0x1420d2efd: xor r10, r9
    r10 = t339;

    // 0x1420d2f00: imul r10, rsi
    r10 = t340;

    // 0x1420d2f04: xor r10, rdi
    r10 = t341;

    // 0x1420d2f11: xor rcx, r10
    rcx = t342;

    // 0x1420d2f14: mov r12, rcx
    r12 = v8712;

    // 0x1420d2f28: mov r9, r15
    r9 = v8563;

    // 0x1420d2f2b: xor r9, rsi
    r9 = t343;

    // 0x1420d2f2e: imul r9, rsi
    r9 = t344;

    // 0x1420d2f32: mov rcx, r9
    rcx = v8743;

    // 0x1420d2f35: shr rcx, 0x3c
    rcx = t345;

    // 0x1420d2f39: mov r10, r9
    r10 = v8743;

    // 0x1420d2f3c: shr r10, 0x20
    r10 = t346;

    // 0x1420d2f40: shr r10, cl
    r10 = t347;

    // 0x1420d2f43: xor r10, r9
    r10 = t348;

    // 0x1420d2f46: imul r10, rsi
    r10 = t349;

    // 0x1420d2f4a: xor r10, rdi
    r10 = t350;

    // 0x1420d2f57: xor rcx, r10
    rcx = t351;

    // 0x1420d2f5a: mov r10, rcx
    r10 = v8792;

    // 0x1420d2f61: imul rdx, rax
    rdx = t352;

    // 0x1420d2f65: mov r9, qword ptr [rbp - 0x10]
    r9 = v6938;

    // 0x1420d2f69: mov ecx, r9d
    rcx = t353;

    // 0x1420d2f6c: mov r11, qword ptr [rbp - 0x38]
    r11 = v6885;

    // 0x1420d2f70: and cl, r11b
    rcx = t354;

    // 0x1420d2f7d: sub rsi, rdx
    rsi = t355;

    // 0x1420d2f80: add rsi, 0x15afd
    rsi = t356;

    // 0x1420d2f87: movzx eax, cl
    rax = t357;

    // 0x1420d2f8e: imul rsi, rax
    rsi = t358;

    // 0x1420d2f92: mov rcx, r12
    rcx = v8719;

    // 0x1420d2f95: or rcx, rbx
    rcx = t359;

    // 0x1420d2f98: or rcx, r10
    rcx = t360;

    // 0x1420d2fa0: sete al
    rax = t361;

    // 0x1420d2fa3: and eax, r9d
    rax = t362;

    // 0x1420d2fa6: mov r12, rax
    r12 = v8888;

    // 0x1420d2fb7: mov r10, r15
    r10 = v8563;

    // 0x1420d2fba: xor r10, r9
    r10 = t363;

    // 0x1420d2fbd: imul r10, r9
    r10 = t364;

    // 0x1420d2fc1: mov rcx, r10
    rcx = v8919;

    // 0x1420d2fc4: shr rcx, 0x3c
    rcx = t365;

    // 0x1420d2fc8: mov rbx, r10
    rbx = v8919;

    // 0x1420d2fcb: shr rbx, 0x20
    rbx = t366;

    // 0x1420d2fcf: shr rbx, cl
    rbx = t367;

    // 0x1420d2fd2: xor rbx, r10
    rbx = t368;

    // 0x1420d2fd5: imul rbx, r9
    rbx = t369;

    // 0x1420d2fd9: xor rbx, rdi
    rbx = t370;

    // 0x1420d2fdc: add rsi, rdx
    rsi = t371;

    // 0x1420d2fe3: mov rcx, qword ptr [r14 + rax]
    rcx = v7833;

    // 0x1420d2feb: mov r15, qword ptr [r8 + rax]
    r15 = v7833;

    // 0x1420d2fef: sub rbx, rsi
    rbx = t372;

    // 0x1420d2ffc: mov r8, r15
    r8 = v8989;

    // 0x1420d2fff: xor r8, rdx
    r8 = t373;

    // 0x1420d3002: imul r8, rdx
    r8 = t374;

    // 0x1420d3006: mov rcx, r8
    rcx = v9010;

    // 0x1420d3009: shr rcx, 0x3c
    rcx = t375;

    // 0x1420d300d: mov rax, r8
    rax = v9010;

    // 0x1420d3010: shr rax, 0x20
    rax = t376;

    // 0x1420d3014: shr rax, cl
    rax = t377;

    // 0x1420d3021: add rdi, rbx
    rdi = t378;

    // 0x1420d3024: xor rax, r8
    rax = t379;

    // 0x1420d3027: imul rax, rdx
    rax = t380;

    // 0x1420d3035: mov r8, r15
    r8 = v8989;

    // 0x1420d3038: xor r8, rdx
    r8 = t381;

    // 0x1420d303b: imul r8, rdx
    r8 = t382;

    // 0x1420d303f: mov rcx, r8
    rcx = v9071;

    // 0x1420d3042: shr rcx, 0x3c
    rcx = t383;

    // 0x1420d3046: mov r9, r8
    r9 = v9071;

    // 0x1420d3049: shr r9, 0x20
    r9 = t384;

    // 0x1420d304d: shr r9, cl
    r9 = t385;

    // 0x1420d3050: xor r9, r8
    r9 = t386;

    // 0x1420d3053: imul r9, rdx
    r9 = t387;

    // 0x1420d3057: xor r9, rax
    r9 = t388;

    // 0x1420d3064: xor rdx, r9
    rdx = t389;

    // 0x1420d3071: mov r9, r15
    r9 = v8989;

    // 0x1420d3074: xor r9, r8
    r9 = t390;

    // 0x1420d3077: imul r9, r8
    r9 = t391;

    // 0x1420d307b: mov rcx, r9
    rcx = v9138;

    // 0x1420d307e: shr rcx, 0x3c
    rcx = t392;

    // 0x1420d3082: mov rbx, r9
    rbx = v9138;

    // 0x1420d3085: shr rbx, 0x20
    rbx = t393;

    // 0x1420d3089: shr rbx, cl
    rbx = t394;

    // 0x1420d308c: xor rbx, r9
    rbx = t395;

    // 0x1420d308f: imul rbx, r8
    rbx = t396;

    // 0x1420d3093: xor rbx, rax
    rbx = t397;

    // 0x1420d30a0: xor rcx, rbx
    rcx = t398;

    // 0x1420d30a3: imul rdi, r12
    rdi = t399;

    // 0x1420d30a7: mov r9, r11
    r9 = v8821;

    // 0x1420d30aa: mov ebx, r9d
    rbx = t400;

    // 0x1420d30ad: mov r8, r13
    r8 = v8410;

    // 0x1420d30b0: and bl, r8b
    rbx = t401;

    // 0x1420d30b3: lea r12, [rsi + rdi]
    r12 = t402;

    // 0x1420d30c1: sub r13, r12
    r13 = t403;

    // 0x1420d30c4: movzx r14d, bl
    r14 = t404;

    // 0x1420d30c8: imul r13, r14
    r13 = t405;

    // 0x1420d30cc: or rcx, rdx
    rcx = t406;

    // 0x1420d30cf: sete bl
    rbx = t407;

    // 0x1420d30d2: and bl, r8b
    rbx = t408;

    // 0x1420d30df: mov r10, r15
    r10 = v8989;

    // 0x1420d30e2: xor r10, rdx
    r10 = t409;

    // 0x1420d30e5: imul r10, rdx
    r10 = t410;

    // 0x1420d30e9: mov rcx, r10
    rcx = v9259;

    // 0x1420d30ec: shr rcx, 0x3c
    rcx = t411;

    // 0x1420d30f0: mov r8, r10
    r8 = v9259;

    // 0x1420d30f3: shr r8, 0x20
    r8 = t412;

    // 0x1420d30f7: shr r8, cl
    r8 = t413;

    // 0x1420d30fa: xor r8, r10
    r8 = t414;

    // 0x1420d30fd: imul r8, rdx
    r8 = t415;

    // 0x1420d3101: xor r8, rax
    r8 = t416;

    // 0x1420d3114: sete r10b
    r10 = t417;

    // 0x1420d3122: mov rdx, r15
    rdx = v8989;

    // 0x1420d3125: xor rdx, r11
    rdx = t418;

    // 0x1420d3128: imul rdx, r11
    rdx = t419;

    // 0x1420d312c: mov rcx, rdx
    rcx = v9336;

    // 0x1420d312f: shr rcx, 0x3c
    rcx = t420;

    // 0x1420d3133: mov r8, rdx
    r8 = v9336;

    // 0x1420d3136: shr r8, 0x20
    r8 = t421;

    // 0x1420d313a: shr r8, cl
    r8 = t422;

    // 0x1420d313d: movzx ecx, bl
    rcx = t423;

    // 0x1420d3140: and r10d, ecx
    r10 = t424;

    // 0x1420d3143: xor r8, rdx
    r8 = t425;

    // 0x1420d3146: imul r8, r11
    r8 = t426;

    // 0x1420d314a: xor r8, rax
    r8 = t427;

    // 0x1420d314d: mov rax, r8
    rax = v9388;

    // 0x1420d3150: sub rax, rsi
    rax = t428;

    // 0x1420d3153: sub rax, rdi
    rax = t429;

    // 0x1420d3156: sub rax, r13
    rax = t430;

    // 0x1420d3163: add rdx, rax
    rdx = t431;

    // 0x1420d3166: add r12, qword ptr [rbp - 0x20]
    r12 = t432;

    // 0x1420d316a: add r12, r13
    r12 = t433;

    // 0x1420d3177: add rax, r12
    rax = t434;

    // 0x1420d317a: imul rdx, r10
    rdx = t435;

    // 0x1420d317e: add rax, rdx
    rax = t436;

    // 0x1420d318f: xor rdx, r9
    rdx = t437;

    // 0x1420d3192: add rdx, qword ptr [rbp - 0x58]
    rdx = t438;

    // 0x1420d3196: mov rax, qword ptr [rbp - 0xb0]
    rax = v7814;

    // 0x1420d319d: sub rax, rdx
    rax = t439;

    // 0x1420d31aa: add rsi, rax
    rsi = t440;

    // 0x1420d31ad: mov rdi, qword ptr [rbp - 0x10]
    rdi = v8888;

    // 0x1420d31b1: or rdi, qword ptr [rbp - 0x68]
    rdi = t441;

    // 0x1420d31c3: add rax, rdx
    rax = t442;

    // 0x1420d31c6: mov rcx, qword ptr [rbp - 0x70]
    rcx = v8499;

    // 0x1420d31ca: or rcx, r14
    rcx = t443;

    // 0x1420d31cd: or rcx, rdi
    rcx = t444;

    // 0x1420d31d0: or rcx, r10
    rcx = t445;

    // 0x1420d31d3: imul rsi, rcx
    rsi = t446;

    // 0x1420d31d7: mov r11, rcx
    r11 = v9563;

    // 0x1420d31da: add rax, rsi
    rax = t447;

    // 0x1420d31e1: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v8365;

    // 0x1420d31e8: mov rsi, qword ptr [rcx + rbx]
    rsi = v7833;

    // 0x1420d31ec: mov rcx, qword ptr [rbp - 0x98]
    rcx = v8380;

    // 0x1420d31f3: mov rdi, qword ptr [rcx + rbx]
    rdi = v7833;

    // 0x1420d31f7: mov rcx, qword ptr [rbp - 0x48]
    rcx = v7841;

    // 0x1420d31fb: sub rdi, rcx
    rdi = t448;

    // 0x1420d31fe: or r14, r10
    r14 = t449;

    // 0x1420d3201: imul rdi, r14
    rdi = t450;

    // 0x1420d3205: add rdi, rcx
    rdi = t451;

    // 0x1420d3208: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v8204;

    // 0x1420d320f: sub rsi, rcx
    rsi = t452;

    // 0x1420d3212: imul rsi, r14
    rsi = t453;

    // 0x1420d3216: add rsi, rcx
    rsi = t454;

    // 0x1420d3219: mov rdx, qword ptr [rbp - 0x28]
    rdx = v7026;

    // 0x1420d321d: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v7763;

    // 0x1420d3224: sub rdx, rcx
    rdx = t455;

    // 0x1420d3227: imul rdx, r11
    rdx = t456;

    // 0x1420d322b: add rdx, rcx
    rdx = t457;

    // 0x1420d322e: mov r12, rdx
    r12 = v9661;

    // 0x1420d3231: mov r13, qword ptr [rbp - 0x78]
    r13 = v8792;

    // 0x1420d3235: or r13, qword ptr [rbp - 0x88]
    r13 = t458;

    // 0x1420d323c: mov edx, r9d
    rdx = t459;

    // 0x1420d323f: not dl
    rdx = t460;

    // 0x1420d3241: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v7869;

    // 0x1420d3248: mov r9, qword ptr [rbp - 0xc0]
    r9 = v7908;

    // 0x1420d324f: sub rcx, r9
    rcx = v9685;

    // 0x1420d3252: mov r11b, byte ptr [rbp - 1]
    r11 = t461;

    // 0x1420d3256: or dl, r11b
    rdx = t462;

    // 0x1420d3259: or r13, qword ptr [rbp - 0x90]
    r13 = t463;

    // 0x1420d3260: mov r13, qword ptr [rbp - 0x30]
    r13 = v8395;

    // 0x1420d3264: mov rbx, qword ptr [r13 + rbx]
    rbx = v7833;

    // 0x1420d326d: mov r13, qword ptr [rbp - 0x50]
    r13 = v6778;

    // 0x1420d3271: mov rbx, qword ptr [rbp - 0x18]
    rbx = v9461;

    // 0x1420d328f: mov r12, r13
    r12 = v9728;

    // 0x1420d3292: setne al
    rax = t464;

    // 0x1420d3295: or al, r11b
    rax = t465;

    // 0x1420d3298: and al, dl
    rax = t466;

    // 0x1420d329a: movzx eax, al
    rax = t467;

    // 0x1420d329d: or rax, r14
    rax = t468;

    // 0x1420d32a0: imul rax, rcx
    rax = t469;

    // 0x1420d32a4: add rax, r9
    rax = v9816;

    // 0x1420d32ae: mov rax, qword ptr [rbp - 0xd0]
    rax = v7882;

    // 0x1420d32b5: mov rcx, qword ptr [rbp - 0x80]
    rcx = v8976;

    // 0x1420d32b9: sub rcx, rax
    rcx = t470;

    // 0x1420d32bc: imul rcx, r14
    rcx = t471;

    // 0x1420d32c0: add rcx, rax
    rcx = t472;

    // 0x1420d32ca: mov rax, qword ptr [rbp - 0xd8]
    rax = v7895;

    // 0x1420d32d1: sub r15, rax
    r15 = t473;

    // 0x1420d32d4: imul r15, r14
    r15 = t474;

    // 0x1420d32d8: add r15, rax
    r15 = t475;

    // 0x1420d32e2: mov rax, qword ptr [rbp - 0x28]
    rax = v9715;

    // 0x1420d32f7: xor rax, qword ptr [rbp - 0x38]
    rax = t476;

    // 0x1420d3305: add rdx, rax
    rdx = t477;

    // 0x1420d3319: add rax, r8
    rax = t478;

    // 0x1420d331c: imul rax, r10
    rax = t479;

    // 0x1420d3320: mov rsi, qword ptr [rbp - 0x20]
    rsi = v7706;

    // 0x1420d3324: mov rdi, qword ptr [rbp - 0x58]
    rdi = v7856;

    // 0x1420d3328: add rsi, rdi
    rsi = t480;

    // 0x1420d3335: add rdx, rsi
    rdx = t481;

    // 0x1420d3338: add rdx, rax
    rdx = t482;

    // 0x1420d334c: mov rdx, qword ptr [rbp - 0x10]
    rdx = v9519;

    // 0x1420d3350: imul rax, rdx
    rax = t483;

    // 0x1420d335e: imul rdx, rcx
    rdx = t484;

    // 0x1420d3362: mov rcx, rdx
    rcx = v10015;

    // 0x1420d336f: add rdx, rcx
    rdx = t485;

    // 0x1420d3372: imul rdx, r14
    rdx = t486;

    // 0x1420d3376: add rax, rdi
    rax = t487;

    // 0x1420d3379: add rax, rdx
    rax = t488;

    // 0x1420d3386: add rdx, rax
    rdx = t489;

    // 0x1420d3389: add rdx, qword ptr [rbp - 0x18]
    rdx = t490;

    // 0x1420d3394: pop rbp
    rbp = v5957;

    // 0x1403a72f3: mov rsp, r12
    rsp = v9787;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v9576;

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
    r14 = v9615;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v9637;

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
    rax = v9669;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v9820;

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
    rbx = v9855;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v9888;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v2049;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403a7303: ret
    rsp = 0x7fff001ff080;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t491;
    *(uint8_t*)0x7fff001fee4e = t492;
    *(uint8_t*)0x7fff001fee4d = t493;
    *(uint8_t*)0x7fff001fee4c = t494;
    *(uint8_t*)0x7fff001fee4b = t495;
    *(uint8_t*)0x7fff001fee4a = t496;
    *(uint8_t*)0x7fff001fee49 = t497;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d068: movups xmmword ptr [rsp + 0x18], xmm2
    *(uint128_t*)0x7fff001fee50 = 0x0;

    // 0x14038d06d: movups xmmword ptr [rsp + 0x28], xmm12
    *(uint128_t*)0x7fff001fee60 = 0x0;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t498;
    *(uint8_t*)0x7fff001fee76 = t499;
    *(uint8_t*)0x7fff001fee75 = t500;
    *(uint8_t*)0x7fff001fee74 = t501;
    *(uint8_t*)0x7fff001fee73 = t502;
    *(uint8_t*)0x7fff001fee72 = t503;
    *(uint8_t*)0x7fff001fee71 = t504;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
    *(uint128_t*)0x7fff001fee78 = 0x0;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t505;
    *(uint8_t*)0x7fff001fee96 = t506;
    *(uint8_t*)0x7fff001fee95 = t507;
    *(uint8_t*)0x7fff001fee94 = t508;
    *(uint8_t*)0x7fff001fee93 = t509;
    *(uint8_t*)0x7fff001fee92 = t510;
    *(uint8_t*)0x7fff001fee91 = t511;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d088: movups xmmword ptr [rsp + 0x60], xmm3
    *(uint8_t*)0x7fff001fee9e = 0x0;
    *(uint8_t*)0x7fff001fee9d = 0x0;
    *(uint8_t*)0x7fff001fee9c = 0x0;
    *(uint8_t*)0x7fff001fee9b = 0x0;
    *(uint8_t*)0x7fff001fee9a = 0x0;
    *(uint8_t*)0x7fff001fee99 = 0x0;
    *(uint128_t*)0x7fff001fee98 = 0x0;

    // 0x14038d08d: movups xmmword ptr [rsp + 0x70], xmm8
    *(uint8_t*)0x7fff001feeaf = 0x0;
    *(uint8_t*)0x7fff001feeae = 0x0;
    *(uint8_t*)0x7fff001feead = 0x0;
    *(uint8_t*)0x7fff001feeac = 0x0;
    *(uint8_t*)0x7fff001feeab = 0x0;
    *(uint8_t*)0x7fff001feeaa = 0x0;
    *(uint8_t*)0x7fff001feea9 = 0x0;
    *(uint128_t*)0x7fff001feea8 = 0x0;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t512;
    *(uint8_t*)0x7fff001feece = t513;
    *(uint8_t*)0x7fff001feecd = t514;
    *(uint8_t*)0x7fff001feecc = t515;
    *(uint8_t*)0x7fff001feecb = t516;
    *(uint8_t*)0x7fff001feeca = t517;
    *(uint8_t*)0x7fff001feec9 = t518;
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
    *(uint8_t*)0x7fff001fee27 = t519;
    *(uint8_t*)0x7fff001fee26 = t520;
    *(uint8_t*)0x7fff001fee25 = t521;
    *(uint8_t*)0x7fff001fee24 = t522;
    *(uint8_t*)0x7fff001fee23 = t523;
    *(uint8_t*)0x7fff001fee22 = t524;
    *(uint8_t*)0x7fff001fee21 = t525;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t526;
    *(uint8_t*)0x7fff001fef2e = t527;
    *(uint8_t*)0x7fff001fef2d = t528;
    *(uint8_t*)0x7fff001fef2c = t529;
    *(uint8_t*)0x7fff001fef2b = t530;
    *(uint8_t*)0x7fff001fef2a = t531;
    *(uint8_t*)0x7fff001fef29 = t532;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t533;
    *(uint8_t*)0x7fff001fef3e = t534;
    *(uint8_t*)0x7fff001fef3d = t535;
    *(uint8_t*)0x7fff001fef3c = t536;
    *(uint8_t*)0x7fff001fef3b = t537;
    *(uint8_t*)0x7fff001fef3a = t538;
    *(uint8_t*)0x7fff001fef39 = t539;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t540;
    *(uint8_t*)0x7fff001fef46 = t541;
    *(uint8_t*)0x7fff001fef45 = t542;
    *(uint8_t*)0x7fff001fef44 = t543;
    *(uint8_t*)0x7fff001fef43 = t544;
    *(uint8_t*)0x7fff001fef42 = t545;
    *(uint8_t*)0x7fff001fef41 = t546;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d108: mov qword ptr [rsp + 0x110], r11
    *(uint64_t*)0x7fff001fef48 = 0x0;

    // 0x14038d110: movups xmmword ptr [rsp + 0x118], xmm11
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t547;
    *(uint8_t*)0x7fff001fef66 = t548;
    *(uint8_t*)0x7fff001fef65 = t549;
    *(uint8_t*)0x7fff001fef64 = t550;
    *(uint8_t*)0x7fff001fef63 = t551;
    *(uint8_t*)0x7fff001fef62 = t552;
    *(uint8_t*)0x7fff001fef61 = t553;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d121: mov qword ptr [rsp + 0x130], r10
    *(uint64_t*)0x7fff001fef68 = 0x0;

    // 0x14038d129: movups xmmword ptr [rsp + 0x138], xmm4
    *(uint128_t*)0x7fff001fef70 = 0x0;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t554;
    *(uint8_t*)0x7fff001fef96 = t555;
    *(uint8_t*)0x7fff001fef95 = t556;
    *(uint8_t*)0x7fff001fef94 = t557;
    *(uint8_t*)0x7fff001fef93 = t558;
    *(uint8_t*)0x7fff001fef92 = t559;
    *(uint8_t*)0x7fff001fef91 = t560;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t561;
    *(uint8_t*)0x7fff001fef9e = t562;
    *(uint8_t*)0x7fff001fef9d = t563;
    *(uint8_t*)0x7fff001fef9c = t564;
    *(uint8_t*)0x7fff001fef9b = t565;
    *(uint8_t*)0x7fff001fef9a = t566;
    *(uint8_t*)0x7fff001fef99 = t567;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t568;
    *(uint8_t*)0x7fff001fefb6 = t569;
    *(uint8_t*)0x7fff001fefb5 = t570;
    *(uint8_t*)0x7fff001fefb4 = t571;
    *(uint8_t*)0x7fff001fefb3 = t572;
    *(uint8_t*)0x7fff001fefb2 = t573;
    *(uint8_t*)0x7fff001fefb1 = t574;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x140391821: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x142b77fc9: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x142b77fd7: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x142b77fec: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x1420d2955: push rbp
    *(uint8_t*)0x7fff001fee37 = t547;
    *(uint8_t*)0x7fff001fee36 = t548;
    *(uint8_t*)0x7fff001fee35 = t549;
    *(uint8_t*)0x7fff001fee34 = t550;
    *(uint8_t*)0x7fff001fee33 = t551;
    *(uint8_t*)0x7fff001fee32 = t552;
    *(uint8_t*)0x7fff001fee31 = t553;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1420d2987: cmp r9, rax
    *(bytes<0>*)<sym> = 0x6ca7643e4d789137;

    // 0x1420d299a: cmp r9, rax
    *(bytes<0>*)<sym> = 0x6ca7643e4d789138;

    // 0x1420d299d: mov qword ptr [rbp - 0x38], r9
    *(uint64_t*)0x7fff001fedf8 = v2807;

    // 0x1420d29a4: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v2860;

    // 0x1420d29af: mov qword ptr [rbp - 0x18], r10
    *(uint64_t*)0x7fff001fee18 = v2805;

    // 0x1420d29d3: cmp r9, rax
    *(bytes<0>*)<sym> = 0x2ca5b81234a3bc3a;

    // 0x1420d29dc: mov qword ptr [rbp - 0x60], rdx
    *(uint64_t*)0x7fff001fedd0 = v2933;

    // 0x1420d2a15: mov qword ptr [rbp - 0x30], r8
    *(uint64_t*)0x7fff001fee00 = v3005;

    // 0x1420d2a1e: mov qword ptr [rbp - 0x28], r15
    *(uint64_t*)0x7fff001fee08 = v2948;

    // 0x1420d2a44: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v3073;

    // 0x1420d2a5c: mov qword ptr [rbp - 0x50], r12
    *(uint64_t*)0x7fff001fede0 = v2673;

    // 0x1420d2ab4: cmp eax, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1420d2abe: cmp r14d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1420d2ae5: test ebx, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1420d2af1: cmp r11d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1420d2b36: cmp qword ptr [rbp - 0x20], r12
    *(bytes<0>*)<sym> = v3073;

    // 0x1420d2b44: cmp r12, rdx
    *(bytes<0>*)<sym> = v3132;

    // 0x1420d2b63: cmp r9d, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1420d2b6e: test esi, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1420d2b8b: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v3598;

    // 0x1420d2bc4: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x51;
    *(uint8_t*)0x7fff001fed7e = 0x5a;
    *(uint8_t*)0x7fff001fed7d = 0x8;
    *(uint8_t*)0x7fff001fed7c = 0xd0;
    *(uint8_t*)0x7fff001fed7b = 0x96;
    *(uint8_t*)0x7fff001fed7a = 0x27;
    *(uint8_t*)0x7fff001fed79 = 0xa3;
    *(uint64_t*)0x7fff001fed78 = v3653;

    // 0x1420d2bdf: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = t575;
    *(uint8_t*)0x7fff001fed86 = t576;
    *(uint8_t*)0x7fff001fed85 = t577;
    *(uint8_t*)0x7fff001fed84 = t578;
    *(uint8_t*)0x7fff001fed83 = t579;
    *(uint8_t*)0x7fff001fed82 = t580;
    *(uint8_t*)0x7fff001fed81 = t581;
    *(uint64_t*)0x7fff001fed80 = v3704;

    // 0x1420d2bf5: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = t582;
    *(uint8_t*)0x7fff001fedee = t583;
    *(uint8_t*)0x7fff001feded = t584;
    *(uint8_t*)0x7fff001fedec = t585;
    *(uint8_t*)0x7fff001fedeb = t586;
    *(uint8_t*)0x7fff001fedea = t587;
    *(uint8_t*)0x7fff001fede9 = t588;
    *(uint64_t*)0x7fff001fede8 = v3731;

    // 0x1420d2c07: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v3746;

    // 0x1420d2c12: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = t589;
    *(uint8_t*)0x7fff001fed6e = t590;
    *(uint8_t*)0x7fff001fed6d = t591;
    *(uint8_t*)0x7fff001fed6c = t592;
    *(uint8_t*)0x7fff001fed6b = t593;
    *(uint8_t*)0x7fff001fed6a = t594;
    *(uint8_t*)0x7fff001fed69 = t595;
    *(uint64_t*)0x7fff001fed68 = v3759;

    // 0x1420d2c20: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = t596;
    *(uint8_t*)0x7fff001fed66 = t597;
    *(uint8_t*)0x7fff001fed65 = t598;
    *(uint8_t*)0x7fff001fed64 = t599;
    *(uint8_t*)0x7fff001fed63 = t600;
    *(uint8_t*)0x7fff001fed62 = t601;
    *(uint8_t*)0x7fff001fed61 = t602;
    *(uint64_t*)0x7fff001fed60 = v3772;

    // 0x1420d2c2e: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = t603;
    *(uint8_t*)0x7fff001fed5e = t604;
    *(uint8_t*)0x7fff001fed5d = t605;
    *(uint8_t*)0x7fff001fed5c = t606;
    *(uint8_t*)0x7fff001fed5b = t607;
    *(uint8_t*)0x7fff001fed5a = t608;
    *(uint8_t*)0x7fff001fed59 = t609;
    *(uint64_t*)0x7fff001fed58 = v3785;

    // 0x1420d2c3c: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x1d;
    *(uint8_t*)0x7fff001fed76 = 0x6f;
    *(uint8_t*)0x7fff001fed75 = 0xb7;
    *(uint8_t*)0x7fff001fed74 = 0x13;
    *(uint8_t*)0x7fff001fed73 = 0x1f;
    *(uint8_t*)0x7fff001fed72 = 0xf4;
    *(uint8_t*)0x7fff001fed71 = 0xbd;
    *(uint64_t*)0x7fff001fed70 = v3798;

    // 0x1420d2c51: mov qword ptr [rax + rdx], rcx
    *(uint64_t*)0x7fff001ff048 = v3723;

    // 0x1420d2db1: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t610;
    *(uint8_t*)0x7fff001fed8e = t611;
    *(uint8_t*)0x7fff001fed8d = t612;
    *(uint8_t*)0x7fff001fed8c = t613;
    *(uint8_t*)0x7fff001fed8b = t614;
    *(uint8_t*)0x7fff001fed8a = t615;
    *(uint8_t*)0x7fff001fed89 = t616;
    *(uint64_t*)0x7fff001fed88 = v4094;

    // 0x1420d2df3: mov qword ptr [rbp - 0xa0], r12
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x2;
    *(uint64_t*)0x7fff001fed90 = v4255;

    // 0x1420d2dfe: mov qword ptr [rbp - 0x98], r13
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x2;
    *(uint64_t*)0x7fff001fed98 = v4270;

    // 0x1420d2e09: mov qword ptr [rbp - 0x30], rbx
    *(uint64_t*)0x7fff001fee00 = v4285;

    // 0x1420d2e4e: cmp r10, rcx
    *(bytes<0>*)<sym> = t617;

    // 0x1420d2e59: and eax, ebx
    *(bytes<0>*)<sym> = t618;

    // 0x1420d2e5b: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t619;
    *(uint8_t*)0x7fff001fedc6 = t620;
    *(uint8_t*)0x7fff001fedc5 = t621;
    *(uint8_t*)0x7fff001fedc4 = t622;
    *(uint8_t*)0x7fff001fedc3 = t623;
    *(uint8_t*)0x7fff001fedc2 = t624;
    *(uint8_t*)0x7fff001fedc1 = t625;
    *(uint64_t*)0x7fff001fedc0 = v4389;

    // 0x1420d2ed1: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t626;
    *(uint8_t*)0x7fff001feda6 = t627;
    *(uint8_t*)0x7fff001feda5 = t628;
    *(uint8_t*)0x7fff001feda4 = t629;
    *(uint8_t*)0x7fff001feda3 = t630;
    *(uint8_t*)0x7fff001feda2 = t631;
    *(uint8_t*)0x7fff001feda1 = t632;
    *(uint64_t*)0x7fff001feda0 = v4522;

    // 0x1420d2f17: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t633;
    *(uint8_t*)0x7fff001fedae = t634;
    *(uint8_t*)0x7fff001fedad = t635;
    *(uint8_t*)0x7fff001fedac = t636;
    *(uint8_t*)0x7fff001fedab = t637;
    *(uint8_t*)0x7fff001fedaa = t638;
    *(uint8_t*)0x7fff001feda9 = t639;
    *(uint64_t*)0x7fff001feda8 = v4602;

    // 0x1420d2f5d: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t640;
    *(uint8_t*)0x7fff001fedbe = t641;
    *(uint8_t*)0x7fff001fedbd = t642;
    *(uint8_t*)0x7fff001fedbc = t643;
    *(uint8_t*)0x7fff001fedbb = t644;
    *(uint8_t*)0x7fff001fedba = t645;
    *(uint8_t*)0x7fff001fedb9 = t646;
    *(uint64_t*)0x7fff001fedb8 = v4682;

    // 0x1420d2f8a: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v4737;

    // 0x1420d2fa3: and eax, r9d
    *(bytes<0>*)<sym> = t647;

    // 0x1420d2fa9: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t648;
    *(uint8_t*)0x7fff001fee26 = t649;
    *(uint8_t*)0x7fff001fee25 = t650;
    *(uint8_t*)0x7fff001fee24 = t651;
    *(uint8_t*)0x7fff001fee23 = t652;
    *(uint8_t*)0x7fff001fee22 = t653;
    *(uint8_t*)0x7fff001fee21 = t654;
    *(uint64_t*)0x7fff001fee20 = v4775;

    // 0x1420d2fe7: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v4863;

    // 0x1420d3111: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xcd966ebdf17025f;

    // 0x1420d3181: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t655;
    *(uint8_t*)0x7fff001fee1e = t656;
    *(uint8_t*)0x7fff001fee1d = t657;
    *(uint8_t*)0x7fff001fee1c = t658;
    *(uint8_t*)0x7fff001fee1b = t659;
    *(uint8_t*)0x7fff001fee1a = t660;
    *(uint8_t*)0x7fff001fee19 = t661;
    *(uint64_t*)0x7fff001fee18 = v5342;

    // 0x1420d31b5: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = t662;
    *(uint8_t*)0x7fff001fee26 = t663;
    *(uint8_t*)0x7fff001fee25 = t664;
    *(uint8_t*)0x7fff001fee24 = t665;
    *(uint8_t*)0x7fff001fee23 = t666;
    *(uint8_t*)0x7fff001fee22 = t667;
    *(uint8_t*)0x7fff001fee21 = t668;
    *(uint64_t*)0x7fff001fee20 = v5400;

    // 0x1420d3269: mov qword ptr [rbp - 0x28], rbx
    *(uint64_t*)0x7fff001fee08 = v5595;

    // 0x1420d3275: mov qword ptr [r13], rbx
    *(uint8_t*)0x7fff001fee47 = t669;
    *(uint8_t*)0x7fff001fee46 = t670;
    *(uint8_t*)0x7fff001fee45 = t671;
    *(uint8_t*)0x7fff001fee44 = t672;
    *(uint8_t*)0x7fff001fee43 = t673;
    *(uint8_t*)0x7fff001fee42 = t674;
    *(uint8_t*)0x7fff001fee41 = t675;
    *(uint64_t*)0x7fff001fee40 = v5610;

    // 0x1420d3279: mov qword ptr [r13 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t676;
    *(uint8_t*)0x7fff001fee4e = t677;
    *(uint8_t*)0x7fff001fee4d = t678;
    *(uint8_t*)0x7fff001fee4c = t679;
    *(uint8_t*)0x7fff001fee4b = t680;
    *(uint8_t*)0x7fff001fee4a = t681;
    *(uint8_t*)0x7fff001fee49 = t682;
    *(uint64_t*)0x7fff001fee48 = v5457;

    // 0x1420d327d: mov qword ptr [r13 + 0x50], rdi
    *(uint8_t*)0x7fff001fee97 = t683;
    *(uint8_t*)0x7fff001fee96 = t684;
    *(uint8_t*)0x7fff001fee95 = t685;
    *(uint8_t*)0x7fff001fee94 = t686;
    *(uint8_t*)0x7fff001fee93 = t687;
    *(uint8_t*)0x7fff001fee92 = t688;
    *(uint8_t*)0x7fff001fee91 = t689;
    *(uint64_t*)0x7fff001fee90 = v5496;

    // 0x1420d3281: mov qword ptr [r13 + 0x88], rsi
    *(uint8_t*)0x7fff001feecf = t690;
    *(uint8_t*)0x7fff001feece = t691;
    *(uint8_t*)0x7fff001feecd = t692;
    *(uint8_t*)0x7fff001feecc = t693;
    *(uint8_t*)0x7fff001feecb = t694;
    *(uint8_t*)0x7fff001feeca = t695;
    *(uint8_t*)0x7fff001feec9 = t696;
    *(uint64_t*)0x7fff001feec8 = v5518;

    // 0x1420d3288: mov qword ptr [r13 + 0xf0], r12
    *(uint8_t*)0x7fff001fef37 = t697;
    *(uint8_t*)0x7fff001fef36 = t698;
    *(uint8_t*)0x7fff001fef35 = t699;
    *(uint8_t*)0x7fff001fef34 = t700;
    *(uint8_t*)0x7fff001fef33 = t701;
    *(uint8_t*)0x7fff001fef32 = t702;
    *(uint8_t*)0x7fff001fef31 = t703;
    *(uint64_t*)0x7fff001fef30 = v5550;

    // 0x1420d329a: movzx eax, al
    *(bytes<0>*)<sym> = t704;
    *(bytes<0>*)<sym> = t705;

    // 0x1420d32a7: mov qword ptr [r13 + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = t706;
    *(uint8_t*)0x7fff001fef46 = t707;
    *(uint8_t*)0x7fff001fef45 = t708;
    *(uint8_t*)0x7fff001fef44 = t709;
    *(uint8_t*)0x7fff001fef43 = t710;
    *(uint8_t*)0x7fff001fef42 = t711;
    *(uint8_t*)0x7fff001fef41 = t712;
    *(uint64_t*)0x7fff001fef40 = v5700;

    // 0x1420d32c3: mov qword ptr [r13 + 0x150], rcx
    *(uint8_t*)0x7fff001fef97 = t713;
    *(uint8_t*)0x7fff001fef96 = t714;
    *(uint8_t*)0x7fff001fef95 = t715;
    *(uint8_t*)0x7fff001fef94 = t716;
    *(uint8_t*)0x7fff001fef93 = t717;
    *(uint8_t*)0x7fff001fef92 = t718;
    *(uint8_t*)0x7fff001fef91 = t719;
    *(uint64_t*)0x7fff001fef90 = v5735;

    // 0x1420d32db: mov qword ptr [r13 + 0x158], r15
    *(uint8_t*)0x7fff001fef9f = t720;
    *(uint8_t*)0x7fff001fef9e = t721;
    *(uint8_t*)0x7fff001fef9d = t722;
    *(uint8_t*)0x7fff001fef9c = t723;
    *(uint8_t*)0x7fff001fef9b = t724;
    *(uint8_t*)0x7fff001fef9a = t725;
    *(uint8_t*)0x7fff001fef99 = t726;
    *(uint64_t*)0x7fff001fef98 = v5768;

    // 0x1420d32e6: mov qword ptr [r13 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v5787;

    // 0x1420d3308: mov qword ptr [r13 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v5811;

    // 0x1420d333b: mov qword ptr [r13 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v5866;

    // 0x14038d661: test rax, rax
    *(bytes<0>*)<sym> = v5961;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff04f = 0x0;
    *(uint8_t*)0x7fff001ff04e = 0x0;
    *(uint8_t*)0x7fff001ff04d = 0x0;
    *(uint8_t*)0x7fff001ff04c = 0x0;
    *(uint8_t*)0x7fff001ff04b = 0x0;
    *(uint8_t*)0x7fff001ff04a = 0x0;
    *(uint8_t*)0x7fff001ff049 = 0x0;
    *(uint128_t*)0x7fff001ff048 = 0x0;
    *(uint8_t*)0x7fff001ff047 = 0x0;
    *(uint8_t*)0x7fff001ff046 = 0x0;
    *(uint8_t*)0x7fff001ff045 = 0x0;
    *(uint8_t*)0x7fff001ff044 = 0x0;
    *(uint8_t*)0x7fff001ff043 = 0x0;
    *(uint8_t*)0x7fff001ff042 = 0x0;
    *(uint8_t*)0x7fff001ff041 = 0x0;
    *(uint8_t*)0x7fff001ff040 = 0x0;
    *(uint8_t*)0x7fff001ff03f = 0x0;
    *(uint8_t*)0x7fff001ff03e = 0x0;
    *(uint8_t*)0x7fff001ff03d = 0x0;
    *(uint8_t*)0x7fff001ff03c = 0x0;
    *(uint8_t*)0x7fff001ff03b = 0x0;
    *(uint8_t*)0x7fff001ff03a = 0x0;
    *(uint8_t*)0x7fff001ff039 = 0x0;
    *(uint128_t*)0x7fff001ff038 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t727;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff037 = v2644;
    *(uint8_t*)0x7fff001ff036 = v2645;
    *(uint8_t*)0x7fff001ff035 = v2646;
    *(uint8_t*)0x7fff001ff034 = v2647;
    *(uint8_t*)0x7fff001ff033 = v2648;
    *(uint8_t*)0x7fff001ff032 = v2649;
    *(uint8_t*)0x7fff001ff031 = v2650;
    *(uint8_t*)0x7fff001ff030 = v2651;
    *(uint8_t*)0x7fff001ff02f = v2625;
    *(uint8_t*)0x7fff001ff02e = v2626;
    *(uint8_t*)0x7fff001ff02d = v2627;
    *(uint8_t*)0x7fff001ff02c = v2628;
    *(uint8_t*)0x7fff001ff02b = v2629;
    *(uint8_t*)0x7fff001ff02a = v2630;
    *(uint8_t*)0x7fff001ff029 = v2631;
    *(uint128_t*)0x7fff001ff028 = v6047;
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x0;
    *(uint8_t*)0x7fff001ff024 = 0x0;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x0;
    *(uint8_t*)0x7fff001ff020 = 0x0;
    *(uint8_t*)0x7fff001ff01f = 0x0;
    *(uint8_t*)0x7fff001ff01e = 0x0;
    *(uint8_t*)0x7fff001ff01d = 0x0;
    *(uint8_t*)0x7fff001ff01c = 0x0;
    *(uint8_t*)0x7fff001ff01b = 0x0;
    *(uint8_t*)0x7fff001ff01a = 0x0;
    *(uint8_t*)0x7fff001ff019 = 0x0;
    *(uint128_t*)0x7fff001ff018 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t728;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff017 = v5777;
    *(uint8_t*)0x7fff001ff016 = v5778;
    *(uint8_t*)0x7fff001ff015 = v5779;
    *(uint8_t*)0x7fff001ff014 = v5780;
    *(uint8_t*)0x7fff001ff013 = v5781;
    *(uint8_t*)0x7fff001ff012 = v5782;
    *(uint8_t*)0x7fff001ff011 = v5783;
    *(uint8_t*)0x7fff001ff00f = v5744;
    *(uint8_t*)0x7fff001ff00e = v5745;
    *(uint8_t*)0x7fff001ff00d = v5746;
    *(uint8_t*)0x7fff001ff00c = v5747;
    *(uint8_t*)0x7fff001ff00b = v5748;
    *(uint8_t*)0x7fff001ff00a = v5749;
    *(uint8_t*)0x7fff001ff009 = v5750;
    *(uint128_t*)0x7fff001ff008 = v6108;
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
    *(uint8_t*)0x7fff001feff7 = 0x0;
    *(uint8_t*)0x7fff001feff6 = 0x0;
    *(uint8_t*)0x7fff001feff5 = 0x0;
    *(uint8_t*)0x7fff001feff4 = 0x0;
    *(uint8_t*)0x7fff001feff3 = 0x0;
    *(uint8_t*)0x7fff001feff2 = 0x0;
    *(uint8_t*)0x7fff001feff1 = 0x0;
    *(uint8_t*)0x7fff001feff0 = 0x0;
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x0;
    *(uint8_t*)0x7fff001fefeb = 0x0;
    *(uint8_t*)0x7fff001fefea = 0x0;
    *(uint8_t*)0x7fff001fefe9 = 0x0;
    *(uint128_t*)0x7fff001fefe8 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t729;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefe7 = v2535;
    *(uint8_t*)0x7fff001fefe6 = v2536;
    *(uint8_t*)0x7fff001fefe5 = v2537;
    *(uint8_t*)0x7fff001fefe4 = v2538;
    *(uint8_t*)0x7fff001fefe3 = v2539;
    *(uint8_t*)0x7fff001fefe2 = v2540;
    *(uint8_t*)0x7fff001fefe1 = v2541;
    *(uint8_t*)0x7fff001fefdf = v2524;
    *(uint8_t*)0x7fff001fefde = v2525;
    *(uint8_t*)0x7fff001fefdd = v2526;
    *(uint8_t*)0x7fff001fefdc = v2527;
    *(uint8_t*)0x7fff001fefdb = v2528;
    *(uint8_t*)0x7fff001fefda = v2529;
    *(uint8_t*)0x7fff001fefd9 = v2530;
    *(uint128_t*)0x7fff001fefd8 = v6199;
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

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t730;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefc7 = v2494;
    *(uint8_t*)0x7fff001fefc6 = v2495;
    *(uint8_t*)0x7fff001fefc5 = v2496;
    *(uint8_t*)0x7fff001fefc4 = v2497;
    *(uint8_t*)0x7fff001fefc3 = v2498;
    *(uint8_t*)0x7fff001fefc2 = v2499;
    *(uint8_t*)0x7fff001fefc1 = v2500;
    *(uint8_t*)0x7fff001fefc0 = v2501;
    *(uint8_t*)0x7fff001fefbf = v5709;
    *(uint8_t*)0x7fff001fefbe = v5710;
    *(uint8_t*)0x7fff001fefbd = v5711;
    *(uint8_t*)0x7fff001fefbc = v5712;
    *(uint8_t*)0x7fff001fefbb = v5713;
    *(uint8_t*)0x7fff001fefba = v5714;
    *(uint8_t*)0x7fff001fefb9 = v5715;
    *(uint128_t*)0x7fff001fefb8 = v6260;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t731;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefb7 = v2472;
    *(uint8_t*)0x7fff001fefb6 = v2473;
    *(uint8_t*)0x7fff001fefb5 = v2474;
    *(uint8_t*)0x7fff001fefb4 = v2475;
    *(uint8_t*)0x7fff001fefb3 = v2476;
    *(uint8_t*)0x7fff001fefb2 = v2477;
    *(uint8_t*)0x7fff001fefb1 = v2478;
    *(uint8_t*)0x7fff001fefaf = v5657;
    *(uint8_t*)0x7fff001fefae = v5658;
    *(uint8_t*)0x7fff001fefad = v5659;
    *(uint8_t*)0x7fff001fefac = v5660;
    *(uint8_t*)0x7fff001fefab = v5661;
    *(uint8_t*)0x7fff001fefaa = v5662;
    *(uint8_t*)0x7fff001fefa9 = v5663;
    *(uint128_t*)0x7fff001fefa8 = v6291;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t732;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefa7 = v2450;
    *(uint8_t*)0x7fff001fefa6 = v2451;
    *(uint8_t*)0x7fff001fefa5 = v2452;
    *(uint8_t*)0x7fff001fefa4 = v2453;
    *(uint8_t*)0x7fff001fefa3 = v2454;
    *(uint8_t*)0x7fff001fefa2 = v2455;
    *(uint8_t*)0x7fff001fefa1 = v2456;
    *(uint8_t*)0x7fff001fef9f = v2431;
    *(uint8_t*)0x7fff001fef9e = v2432;
    *(uint8_t*)0x7fff001fef9d = v2433;
    *(uint8_t*)0x7fff001fef9c = v2434;
    *(uint8_t*)0x7fff001fef9b = v2435;
    *(uint8_t*)0x7fff001fef9a = v2436;
    *(uint8_t*)0x7fff001fef99 = v2437;
    *(uint128_t*)0x7fff001fef98 = v6322;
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
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint8_t*)0x7fff001fef7f = 0x0;
    *(uint8_t*)0x7fff001fef7e = 0x0;
    *(uint8_t*)0x7fff001fef7d = 0x0;
    *(uint8_t*)0x7fff001fef7c = 0x1;
    *(uint8_t*)0x7fff001fef7b = 0x40;
    *(uint8_t*)0x7fff001fef7a = 0x0;
    *(uint8_t*)0x7fff001fef79 = 0x3d;
    *(uint128_t*)0x7fff001fef78 = 0x140003dc3;
    *(uint8_t*)0x7fff001fef77 = 0x0;
    *(uint8_t*)0x7fff001fef76 = 0x0;
    *(uint8_t*)0x7fff001fef75 = 0x0;
    *(uint8_t*)0x7fff001fef74 = 0x0;
    *(uint8_t*)0x7fff001fef73 = 0x0;
    *(uint8_t*)0x7fff001fef72 = 0x0;
    *(uint8_t*)0x7fff001fef71 = 0x0;
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint128_t*)0x7fff001fef68 = 0x0;
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x7f;
    *(uint8_t*)0x7fff001fef64 = 0xff;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x1f;
    *(uint8_t*)0x7fff001fef61 = 0xf0;
    *(uint8_t*)0x7fff001fef5f = 0x0;
    *(uint8_t*)0x7fff001fef5e = 0x0;
    *(uint8_t*)0x7fff001fef5d = 0x0;
    *(uint8_t*)0x7fff001fef5c = 0x0;
    *(uint8_t*)0x7fff001fef5b = 0x0;
    *(uint8_t*)0x7fff001fef5a = 0x0;
    *(uint8_t*)0x7fff001fef59 = 0x0;
    *(uint128_t*)0x7fff001fef58 = 0x7fff001ff0000000000000000000;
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
    *(uint128_t*)0x7fff001fef48 = 0x2;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t733;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef47 = v5646;
    *(uint8_t*)0x7fff001fef46 = v5647;
    *(uint8_t*)0x7fff001fef45 = v5648;
    *(uint8_t*)0x7fff001fef44 = v5649;
    *(uint8_t*)0x7fff001fef43 = v5650;
    *(uint8_t*)0x7fff001fef42 = v5651;
    *(uint8_t*)0x7fff001fef41 = v5652;
    *(uint8_t*)0x7fff001fef3f = v2214;
    *(uint8_t*)0x7fff001fef3e = v2215;
    *(uint8_t*)0x7fff001fef3d = v2216;
    *(uint8_t*)0x7fff001fef3c = v2217;
    *(uint8_t*)0x7fff001fef3b = v2218;
    *(uint8_t*)0x7fff001fef3a = v2219;
    *(uint8_t*)0x7fff001fef39 = v2220;
    *(uint128_t*)0x7fff001fef38 = v6503;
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

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t734;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef17 = v2184;
    *(uint8_t*)0x7fff001fef16 = v2185;
    *(uint8_t*)0x7fff001fef15 = v2186;
    *(uint8_t*)0x7fff001fef14 = v2187;
    *(uint8_t*)0x7fff001fef13 = v2188;
    *(uint8_t*)0x7fff001fef12 = v2189;
    *(uint8_t*)0x7fff001fef11 = v2190;
    *(uint8_t*)0x7fff001fef10 = v2191;
    *(uint8_t*)0x7fff001fef0f = v5635;
    *(uint8_t*)0x7fff001fef0e = v5636;
    *(uint8_t*)0x7fff001fef0d = v5637;
    *(uint8_t*)0x7fff001fef0c = v5638;
    *(uint8_t*)0x7fff001fef0b = v5639;
    *(uint8_t*)0x7fff001fef0a = v5640;
    *(uint8_t*)0x7fff001fef09 = v5641;
    *(uint128_t*)0x7fff001fef08 = v6594;
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x60;
    *(uint8_t*)0x7fff001fef04 = 0x0;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x0;
    *(uint8_t*)0x7fff001fef01 = 0x4;
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x0;
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x0;
    *(uint8_t*)0x7fff001feef9 = 0x0;
    *(uint128_t*)0x7fff001feef8 = 0x6000000004000000000000000000;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t735;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feef7 = v2143;
    *(uint8_t*)0x7fff001feef6 = v2144;
    *(uint8_t*)0x7fff001feef5 = v2145;
    *(uint8_t*)0x7fff001feef4 = v2146;
    *(uint8_t*)0x7fff001feef3 = v2147;
    *(uint8_t*)0x7fff001feef2 = v2148;
    *(uint8_t*)0x7fff001feef1 = v2149;
    *(uint8_t*)0x7fff001feeef = v2124;
    *(uint8_t*)0x7fff001feeee = v2125;
    *(uint8_t*)0x7fff001feeed = v2126;
    *(uint8_t*)0x7fff001feeec = v2127;
    *(uint8_t*)0x7fff001feeeb = v2128;
    *(uint8_t*)0x7fff001feeea = v2129;
    *(uint8_t*)0x7fff001feee9 = v2130;
    *(uint128_t*)0x7fff001feee8 = v6655;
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
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint128_t*)0x7fff001feec8 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t736;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feec7 = v5624;
    *(uint8_t*)0x7fff001feec6 = v5625;
    *(uint8_t*)0x7fff001feec5 = v5626;
    *(uint8_t*)0x7fff001feec4 = v5627;
    *(uint8_t*)0x7fff001feec3 = v5628;
    *(uint8_t*)0x7fff001feec2 = v5629;
    *(uint8_t*)0x7fff001feec1 = v5630;
    *(uint8_t*)0x7fff001feebf = v5613;
    *(uint8_t*)0x7fff001feebe = v5614;
    *(uint8_t*)0x7fff001feebd = v5615;
    *(uint8_t*)0x7fff001feebc = v5616;
    *(uint8_t*)0x7fff001feebb = v5617;
    *(uint8_t*)0x7fff001feeba = v5618;
    *(uint8_t*)0x7fff001feeb9 = v5619;
    *(uint128_t*)0x7fff001feeb8 = v6746;

    // 0x141056dc6: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001feebf = t737;
    *(uint8_t*)0x7fff001feebe = t738;
    *(uint8_t*)0x7fff001feebd = t739;
    *(uint8_t*)0x7fff001feebc = t740;
    *(uint8_t*)0x7fff001feebb = t741;
    *(uint8_t*)0x7fff001feeba = t742;
    *(uint8_t*)0x7fff001feeb9 = t743;
    *(uint64_t*)0x7fff001feeb8 = v6801;

    // 0x141056dd7: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001ff05f = t744;
    *(uint8_t*)0x7fff001ff05e = t745;
    *(uint8_t*)0x7fff001ff05d = t746;
    *(uint8_t*)0x7fff001ff05c = t747;
    *(uint8_t*)0x7fff001ff05b = t748;
    *(uint8_t*)0x7fff001ff05a = t749;
    *(uint8_t*)0x7fff001ff059 = t750;
    *(uint64_t*)0x7fff001ff058 = v6822;

    // 0x1420d2955: push rbp
    *(uint8_t*)0x7fff001feea7 = t751;
    *(uint8_t*)0x7fff001feea6 = t752;
    *(uint8_t*)0x7fff001feea5 = t753;
    *(uint8_t*)0x7fff001feea4 = t754;
    *(uint8_t*)0x7fff001feea3 = t755;
    *(uint8_t*)0x7fff001feea2 = t756;
    *(uint8_t*)0x7fff001feea1 = t757;
    *(uint64_t*)0x7fff001feea0 = v5957;

    // 0x1420d2987: cmp r9, rax
    *(bytes<0>*)<sym> = t758;

    // 0x1420d298a: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee9f = t759;
    *(uint8_t*)0x7fff001fee9f = t759;

    // 0x1420d299a: cmp r9, rax
    *(bytes<0>*)<sym> = t760;

    // 0x1420d299d: mov qword ptr [rbp - 0x38], r9
    *(uint8_t*)0x7fff001fee6f = t761;
    *(uint8_t*)0x7fff001fee6e = t762;
    *(uint8_t*)0x7fff001fee6d = t763;
    *(uint8_t*)0x7fff001fee6c = t764;
    *(uint8_t*)0x7fff001fee6b = t765;
    *(uint8_t*)0x7fff001fee6a = t766;
    *(uint8_t*)0x7fff001fee69 = t767;
    *(uint64_t*)0x7fff001fee68 = v6885;

    // 0x1420d29a4: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee90 = v6938;

    // 0x1420d29af: mov qword ptr [rbp - 0x18], r10
    *(uint64_t*)0x7fff001fee88 = v6883;

    // 0x1420d29d3: cmp r9, rax
    *(bytes<0>*)<sym> = t768;

    // 0x1420d29dc: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fee47 = 0x0;
    *(uint8_t*)0x7fff001fee46 = 0x0;
    *(uint8_t*)0x7fff001fee45 = 0x0;
    *(uint8_t*)0x7fff001fee44 = 0x0;
    *(uint8_t*)0x7fff001fee43 = 0x0;
    *(uint8_t*)0x7fff001fee42 = 0x0;
    *(uint8_t*)0x7fff001fee41 = 0x0;
    *(uint64_t*)0x7fff001fee40 = v7011;

    // 0x1420d2a15: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee77 = t769;
    *(uint8_t*)0x7fff001fee76 = t770;
    *(uint8_t*)0x7fff001fee75 = t771;
    *(uint8_t*)0x7fff001fee74 = t772;
    *(uint8_t*)0x7fff001fee73 = t773;
    *(uint8_t*)0x7fff001fee72 = t774;
    *(uint8_t*)0x7fff001fee71 = t775;
    *(uint64_t*)0x7fff001fee70 = v7083;

    // 0x1420d2a1e: mov qword ptr [rbp - 0x28], r15
    *(uint8_t*)0x7fff001fee7f = t776;
    *(uint8_t*)0x7fff001fee7e = t777;
    *(uint8_t*)0x7fff001fee7d = t778;
    *(uint8_t*)0x7fff001fee7c = t779;
    *(uint8_t*)0x7fff001fee7b = t780;
    *(uint8_t*)0x7fff001fee7a = t781;
    *(uint8_t*)0x7fff001fee79 = t782;
    *(uint64_t*)0x7fff001fee78 = v7026;

    // 0x1420d2a44: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee87 = t783;
    *(uint8_t*)0x7fff001fee86 = t784;
    *(uint8_t*)0x7fff001fee85 = t785;
    *(uint8_t*)0x7fff001fee84 = t786;
    *(uint8_t*)0x7fff001fee83 = t787;
    *(uint8_t*)0x7fff001fee82 = t788;
    *(uint8_t*)0x7fff001fee81 = t789;
    *(uint64_t*)0x7fff001fee80 = v7151;

    // 0x1420d2a5c: mov qword ptr [rbp - 0x50], r12
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x7f;
    *(uint8_t*)0x7fff001fee54 = 0xff;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x1f;
    *(uint8_t*)0x7fff001fee51 = 0xee;
    *(uint64_t*)0x7fff001fee50 = v6778;

    // 0x1420d2a73: mov ecx, esi
    *(bytes<0>*)<sym> = t790;

    // 0x1420d2a75: and ecx, 0x627a36c
    *(bytes<0>*)<sym> = t791;

    // 0x1420d2a7b: add ecx, ecx
    *(bytes<0>*)<sym> = t792;

    // 0x1420d2a83: lea eax, [rsi + r10]
    *(bytes<0>*)<sym> = t793;

    // 0x1420d2a8d: and eax, r9d
    *(bytes<0>*)<sym> = t794;

    // 0x1420d2a90: neg ecx
    *(bytes<0>*)<sym> = t795;

    // 0x1420d2a92: lea r14d, [rsi + rcx]
    *(bytes<0>*)<sym> = t796;

    // 0x1420d2a96: add r14d, 0x1627a36c
    *(bytes<0>*)<sym> = t797;

    // 0x1420d2a9d: and r14d, r9d
    *(bytes<0>*)<sym> = t798;

    // 0x1420d2aab: and esi, 0x15a08d09
    *(bytes<0>*)<sym> = t799;

    // 0x1420d2ab4: cmp eax, r10d
    *(bytes<0>*)<sym> = t800;

    // 0x1420d2abe: cmp r14d, eax
    *(bytes<0>*)<sym> = t801;

    // 0x1420d2ac5: add ebx, r13d
    *(bytes<0>*)<sym> = t802;

    // 0x1420d2acd: lea eax, [rbx + rcx]
    *(bytes<0>*)<sym> = t803;

    // 0x1420d2ad3: and r11d, r9d
    *(bytes<0>*)<sym> = t804;

    // 0x1420d2ad6: sub eax, esi
    *(bytes<0>*)<sym> = t805;

    // 0x1420d2ad8: sub eax, r10d
    *(bytes<0>*)<sym> = t806;

    // 0x1420d2adb: and r9d, eax
    *(bytes<0>*)<sym> = t807;

    // 0x1420d2ae5: test ebx, 0x1fffffff
    *(bytes<0>*)<sym> = t808;

    // 0x1420d2af1: cmp r11d, ecx
    *(bytes<0>*)<sym> = t809;

    // 0x1420d2afe: mov eax, ecx
    *(bytes<0>*)<sym> = t810;

    // 0x1420d2b00: shl eax, 0x1f
    *(bytes<0>*)<sym> = t811;

    // 0x1420d2b03: sub eax, ecx
    *(bytes<0>*)<sym> = t812;

    // 0x1420d2b05: sub eax, ecx
    *(bytes<0>*)<sym> = t813;

    // 0x1420d2b0b: imul r13d, ecx, 0x4f28bb1b
    *(bytes<0>*)<sym> = t814;

    // 0x1420d2b12: add r13d, eax
    *(bytes<0>*)<sym> = t815;

    // 0x1420d2b15: imul eax, r15d, 0x5dfcee5b
    *(bytes<0>*)<sym> = t816;

    // 0x1420d2b1c: add r13d, eax
    *(bytes<0>*)<sym> = t817;

    // 0x1420d2b23: add edi, r13d
    *(bytes<0>*)<sym> = t818;

    // 0x1420d2b2a: add r8d, edi
    *(bytes<0>*)<sym> = t819;

    // 0x1420d2b36: cmp qword ptr [rbp - 0x20], r12
    *(bytes<0>*)<sym> = t820;

    // 0x1420d2b3e: add edi, r8d
    *(bytes<0>*)<sym> = t821;

    // 0x1420d2b44: cmp r12, rdx
    *(bytes<0>*)<sym> = t822;

    // 0x1420d2b4b: add r8d, edi
    *(bytes<0>*)<sym> = t823;

    // 0x1420d2b63: cmp r9d, r11d
    *(bytes<0>*)<sym> = t824;

    // 0x1420d2b69: add esi, r10d
    *(bytes<0>*)<sym> = t825;

    // 0x1420d2b6c: neg esi
    *(bytes<0>*)<sym> = t826;

    // 0x1420d2b6e: test esi, 0x1fffffff
    *(bytes<0>*)<sym> = t827;

    // 0x1420d2b8b: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee87 = t828;
    *(uint8_t*)0x7fff001fee86 = t829;
    *(uint8_t*)0x7fff001fee85 = t830;
    *(uint8_t*)0x7fff001fee84 = t831;
    *(uint8_t*)0x7fff001fee83 = t832;
    *(uint8_t*)0x7fff001fee82 = t833;
    *(uint8_t*)0x7fff001fee81 = t834;
    *(uint64_t*)0x7fff001fee80 = v7706;

    // 0x1420d2b96: movzx eax, al
    *(bytes<0>*)<sym> = t835;
    *(bytes<0>*)<sym> = t836;

    // 0x1420d2bc4: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fedef = t837;
    *(uint8_t*)0x7fff001fedee = t838;
    *(uint8_t*)0x7fff001feded = t839;
    *(uint8_t*)0x7fff001fedec = t840;
    *(uint8_t*)0x7fff001fedeb = t841;
    *(uint8_t*)0x7fff001fedea = t842;
    *(uint8_t*)0x7fff001fede9 = t843;
    *(uint64_t*)0x7fff001fede8 = v7763;

    // 0x1420d2bdf: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fedf7 = t844;
    *(uint8_t*)0x7fff001fedf6 = t845;
    *(uint8_t*)0x7fff001fedf5 = t846;
    *(uint8_t*)0x7fff001fedf4 = t847;
    *(uint8_t*)0x7fff001fedf3 = t848;
    *(uint8_t*)0x7fff001fedf2 = t849;
    *(uint8_t*)0x7fff001fedf1 = t850;
    *(uint64_t*)0x7fff001fedf0 = v7814;

    // 0x1420d2bf5: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fee5f = t851;
    *(uint8_t*)0x7fff001fee5e = t852;
    *(uint8_t*)0x7fff001fee5d = t853;
    *(uint8_t*)0x7fff001fee5c = t854;
    *(uint8_t*)0x7fff001fee5b = t855;
    *(uint8_t*)0x7fff001fee5a = t856;
    *(uint8_t*)0x7fff001fee59 = t857;
    *(uint64_t*)0x7fff001fee58 = v7841;

    // 0x1420d2c07: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x1;
    *(uint8_t*)0x7fff001fee4b = 0x40;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x3d;
    *(uint64_t*)0x7fff001fee48 = v7856;

    // 0x1420d2c12: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001feddf = t858;
    *(uint8_t*)0x7fff001fedde = t859;
    *(uint8_t*)0x7fff001feddd = t860;
    *(uint8_t*)0x7fff001feddc = t861;
    *(uint8_t*)0x7fff001feddb = t862;
    *(uint8_t*)0x7fff001fedda = t863;
    *(uint8_t*)0x7fff001fedd9 = t864;
    *(uint64_t*)0x7fff001fedd8 = v7869;

    // 0x1420d2c20: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fedd7 = t865;
    *(uint8_t*)0x7fff001fedd6 = t866;
    *(uint8_t*)0x7fff001fedd5 = t867;
    *(uint8_t*)0x7fff001fedd4 = t868;
    *(uint8_t*)0x7fff001fedd3 = t869;
    *(uint8_t*)0x7fff001fedd2 = t870;
    *(uint8_t*)0x7fff001fedd1 = t871;
    *(uint64_t*)0x7fff001fedd0 = v7882;

    // 0x1420d2c2e: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fedcf = t872;
    *(uint8_t*)0x7fff001fedce = t873;
    *(uint8_t*)0x7fff001fedcd = t874;
    *(uint8_t*)0x7fff001fedcc = t875;
    *(uint8_t*)0x7fff001fedcb = t876;
    *(uint8_t*)0x7fff001fedca = t877;
    *(uint8_t*)0x7fff001fedc9 = t878;
    *(uint64_t*)0x7fff001fedc8 = v7895;

    // 0x1420d2c3c: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v7908;

    // 0x1420d2c51: mov qword ptr [rax + rdx], rcx
    *(uint8_t*)0x7fff001fee67 = t879;
    *(uint8_t*)0x7fff001fee66 = t880;
    *(uint8_t*)0x7fff001fee65 = t881;
    *(uint8_t*)0x7fff001fee64 = t882;
    *(uint8_t*)0x7fff001fee63 = t883;
    *(uint8_t*)0x7fff001fee62 = t884;
    *(uint8_t*)0x7fff001fee61 = t885;
    *(uint64_t*)0x7fff001fee60 = v7833;

    // 0x1420d2db1: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fedff = t886;
    *(uint8_t*)0x7fff001fedfe = t887;
    *(uint8_t*)0x7fff001fedfd = t888;
    *(uint8_t*)0x7fff001fedfc = t889;
    *(uint8_t*)0x7fff001fedfb = t890;
    *(uint8_t*)0x7fff001fedfa = t891;
    *(uint8_t*)0x7fff001fedf9 = t892;
    *(uint64_t*)0x7fff001fedf8 = v8204;

    // 0x1420d2df3: mov qword ptr [rbp - 0xa0], r12
    *(uint8_t*)0x7fff001fee07 = t893;
    *(uint8_t*)0x7fff001fee06 = t894;
    *(uint8_t*)0x7fff001fee05 = t895;
    *(uint8_t*)0x7fff001fee04 = t896;
    *(uint8_t*)0x7fff001fee03 = t897;
    *(uint8_t*)0x7fff001fee02 = t898;
    *(uint8_t*)0x7fff001fee01 = t899;
    *(uint64_t*)0x7fff001fee00 = v8365;

    // 0x1420d2dfe: mov qword ptr [rbp - 0x98], r13
    *(uint8_t*)0x7fff001fee0f = t900;
    *(uint8_t*)0x7fff001fee0e = t901;
    *(uint8_t*)0x7fff001fee0d = t902;
    *(uint8_t*)0x7fff001fee0c = t903;
    *(uint8_t*)0x7fff001fee0b = t904;
    *(uint8_t*)0x7fff001fee0a = t905;
    *(uint8_t*)0x7fff001fee09 = t906;
    *(uint64_t*)0x7fff001fee08 = v8380;

    // 0x1420d2e09: mov qword ptr [rbp - 0x30], rbx
    *(uint8_t*)0x7fff001fee77 = t907;
    *(uint8_t*)0x7fff001fee76 = t908;
    *(uint8_t*)0x7fff001fee75 = t909;
    *(uint8_t*)0x7fff001fee74 = t910;
    *(uint8_t*)0x7fff001fee73 = t911;
    *(uint8_t*)0x7fff001fee72 = t912;
    *(uint8_t*)0x7fff001fee71 = t913;
    *(uint64_t*)0x7fff001fee70 = v8395;

    // 0x1420d2e4e: cmp r10, rcx
    *(bytes<0>*)<sym> = t914;

    // 0x1420d2e59: and eax, ebx
    *(bytes<0>*)<sym> = t915;

    // 0x1420d2e5b: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fee37 = t916;
    *(uint8_t*)0x7fff001fee36 = t917;
    *(uint8_t*)0x7fff001fee35 = t918;
    *(uint8_t*)0x7fff001fee34 = t919;
    *(uint8_t*)0x7fff001fee33 = t920;
    *(uint8_t*)0x7fff001fee32 = t921;
    *(uint8_t*)0x7fff001fee31 = t922;
    *(uint64_t*)0x7fff001fee30 = v8499;

    // 0x1420d2ed1: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001fee17 = t923;
    *(uint8_t*)0x7fff001fee16 = t924;
    *(uint8_t*)0x7fff001fee15 = t925;
    *(uint8_t*)0x7fff001fee14 = t926;
    *(uint8_t*)0x7fff001fee13 = t927;
    *(uint8_t*)0x7fff001fee12 = t928;
    *(uint8_t*)0x7fff001fee11 = t929;
    *(uint64_t*)0x7fff001fee10 = v8632;

    // 0x1420d2f17: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fee1f = t930;
    *(uint8_t*)0x7fff001fee1e = t931;
    *(uint8_t*)0x7fff001fee1d = t932;
    *(uint8_t*)0x7fff001fee1c = t933;
    *(uint8_t*)0x7fff001fee1b = t934;
    *(uint8_t*)0x7fff001fee1a = t935;
    *(uint8_t*)0x7fff001fee19 = t936;
    *(uint64_t*)0x7fff001fee18 = v8712;

    // 0x1420d2f5d: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fee2f = t937;
    *(uint8_t*)0x7fff001fee2e = t938;
    *(uint8_t*)0x7fff001fee2d = t939;
    *(uint8_t*)0x7fff001fee2c = t940;
    *(uint8_t*)0x7fff001fee2b = t941;
    *(uint8_t*)0x7fff001fee2a = t942;
    *(uint8_t*)0x7fff001fee29 = t943;
    *(uint64_t*)0x7fff001fee28 = v8792;

    // 0x1420d2f69: mov ecx, r9d
    *(bytes<0>*)<sym> = t944;

    // 0x1420d2f87: movzx eax, cl
    *(bytes<0>*)<sym> = t945;
    *(bytes<0>*)<sym> = t946;

    // 0x1420d2f8a: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fee3f = t947;
    *(uint8_t*)0x7fff001fee3e = t948;
    *(uint8_t*)0x7fff001fee3d = t949;
    *(uint8_t*)0x7fff001fee3c = t950;
    *(uint8_t*)0x7fff001fee3b = t951;
    *(uint8_t*)0x7fff001fee3a = t952;
    *(uint8_t*)0x7fff001fee39 = t953;
    *(uint64_t*)0x7fff001fee38 = v8850;

    // 0x1420d2fa3: and eax, r9d
    *(bytes<0>*)<sym> = t954;

    // 0x1420d2fa9: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee97 = t955;
    *(uint8_t*)0x7fff001fee96 = t956;
    *(uint8_t*)0x7fff001fee95 = t957;
    *(uint8_t*)0x7fff001fee94 = t958;
    *(uint8_t*)0x7fff001fee93 = t959;
    *(uint8_t*)0x7fff001fee92 = t960;
    *(uint8_t*)0x7fff001fee91 = t961;
    *(uint64_t*)0x7fff001fee90 = v8888;

    // 0x1420d2fe7: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fee27 = t962;
    *(uint8_t*)0x7fff001fee26 = t963;
    *(uint8_t*)0x7fff001fee25 = t964;
    *(uint8_t*)0x7fff001fee24 = t965;
    *(uint8_t*)0x7fff001fee23 = t966;
    *(uint8_t*)0x7fff001fee22 = t967;
    *(uint8_t*)0x7fff001fee21 = t968;
    *(uint64_t*)0x7fff001fee20 = v8976;

    // 0x1420d30aa: mov ebx, r9d
    *(bytes<0>*)<sym> = t969;

    // 0x1420d30c4: movzx r14d, bl
    *(bytes<0>*)<sym> = t970;
    *(bytes<0>*)<sym> = t971;

    // 0x1420d3111: cmp r8, rcx
    *(bytes<0>*)<sym> = t972;

    // 0x1420d313d: movzx ecx, bl
    *(bytes<0>*)<sym> = t973;
    *(bytes<0>*)<sym> = t974;

    // 0x1420d3140: and r10d, ecx
    *(bytes<0>*)<sym> = t975;

    // 0x1420d3181: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee8f = t976;
    *(uint8_t*)0x7fff001fee8e = t977;
    *(uint8_t*)0x7fff001fee8d = t978;
    *(uint8_t*)0x7fff001fee8c = t979;
    *(uint8_t*)0x7fff001fee8b = t980;
    *(uint8_t*)0x7fff001fee8a = t981;
    *(uint8_t*)0x7fff001fee89 = t982;
    *(uint64_t*)0x7fff001fee88 = v9461;

    // 0x1420d31b5: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee97 = t983;
    *(uint8_t*)0x7fff001fee96 = t984;
    *(uint8_t*)0x7fff001fee95 = t985;
    *(uint8_t*)0x7fff001fee94 = t986;
    *(uint8_t*)0x7fff001fee93 = t987;
    *(uint8_t*)0x7fff001fee92 = t988;
    *(uint8_t*)0x7fff001fee91 = t989;
    *(uint64_t*)0x7fff001fee90 = v9519;

    // 0x1420d323c: mov edx, r9d
    *(bytes<0>*)<sym> = t969;

    // 0x1420d3269: mov qword ptr [rbp - 0x28], rbx
    *(uint8_t*)0x7fff001fee7f = t990;
    *(uint8_t*)0x7fff001fee7e = t991;
    *(uint8_t*)0x7fff001fee7d = t992;
    *(uint8_t*)0x7fff001fee7c = t993;
    *(uint8_t*)0x7fff001fee7b = t994;
    *(uint8_t*)0x7fff001fee7a = t995;
    *(uint8_t*)0x7fff001fee79 = t996;
    *(uint64_t*)0x7fff001fee78 = v9715;

    // 0x1420d3275: mov qword ptr [r13], rbx
    *(uint8_t*)0x7fff001feebf = t997;
    *(uint8_t*)0x7fff001feebe = t998;
    *(uint8_t*)0x7fff001feebd = t999;
    *(uint8_t*)0x7fff001feebc = t1000;
    *(uint8_t*)0x7fff001feebb = t1001;
    *(uint8_t*)0x7fff001feeba = t1002;
    *(uint8_t*)0x7fff001feeb9 = t1003;
    *(uint64_t*)0x7fff001feeb8 = v9730;

    // 0x1420d3279: mov qword ptr [r13 + 8], rax
    *(uint8_t*)0x7fff001feec7 = t1004;
    *(uint8_t*)0x7fff001feec6 = t1005;
    *(uint8_t*)0x7fff001feec5 = t1006;
    *(uint8_t*)0x7fff001feec4 = t1007;
    *(uint8_t*)0x7fff001feec3 = t1008;
    *(uint8_t*)0x7fff001feec2 = t1009;
    *(uint8_t*)0x7fff001feec1 = t1010;
    *(uint64_t*)0x7fff001feec0 = v9576;

    // 0x1420d327d: mov qword ptr [r13 + 0x50], rdi
    *(uint8_t*)0x7fff001fef0f = t1011;
    *(uint8_t*)0x7fff001fef0e = t1012;
    *(uint8_t*)0x7fff001fef0d = t1013;
    *(uint8_t*)0x7fff001fef0c = t1014;
    *(uint8_t*)0x7fff001fef0b = t1015;
    *(uint8_t*)0x7fff001fef0a = t1016;
    *(uint8_t*)0x7fff001fef09 = t1017;
    *(uint64_t*)0x7fff001fef08 = v9615;

    // 0x1420d3281: mov qword ptr [r13 + 0x88], rsi
    *(uint8_t*)0x7fff001fef47 = t1018;
    *(uint8_t*)0x7fff001fef46 = t1019;
    *(uint8_t*)0x7fff001fef45 = t1020;
    *(uint8_t*)0x7fff001fef44 = t1021;
    *(uint8_t*)0x7fff001fef43 = t1022;
    *(uint8_t*)0x7fff001fef42 = t1023;
    *(uint8_t*)0x7fff001fef41 = t1024;
    *(uint64_t*)0x7fff001fef40 = v9637;

    // 0x1420d3288: mov qword ptr [r13 + 0xf0], r12
    *(uint8_t*)0x7fff001fefaf = t1025;
    *(uint8_t*)0x7fff001fefae = t1026;
    *(uint8_t*)0x7fff001fefad = t1027;
    *(uint8_t*)0x7fff001fefac = t1028;
    *(uint8_t*)0x7fff001fefab = t1029;
    *(uint8_t*)0x7fff001fefaa = t1030;
    *(uint8_t*)0x7fff001fefa9 = t1031;
    *(uint64_t*)0x7fff001fefa8 = v9669;

    // 0x1420d329a: movzx eax, al
    *(bytes<0>*)<sym> = t1032;
    *(bytes<0>*)<sym> = t1033;

    // 0x1420d32a7: mov qword ptr [r13 + 0x100], rax
    *(uint8_t*)0x7fff001fefbf = t1034;
    *(uint8_t*)0x7fff001fefbe = t1035;
    *(uint8_t*)0x7fff001fefbd = t1036;
    *(uint8_t*)0x7fff001fefbc = t1037;
    *(uint8_t*)0x7fff001fefbb = t1038;
    *(uint8_t*)0x7fff001fefba = t1039;
    *(uint8_t*)0x7fff001fefb9 = t1040;
    *(uint64_t*)0x7fff001fefb8 = v9820;

    // 0x1420d32c3: mov qword ptr [r13 + 0x150], rcx
    *(uint8_t*)0x7fff001ff00f = t1041;
    *(uint8_t*)0x7fff001ff00e = t1042;
    *(uint8_t*)0x7fff001ff00d = t1043;
    *(uint8_t*)0x7fff001ff00c = t1044;
    *(uint8_t*)0x7fff001ff00b = t1045;
    *(uint8_t*)0x7fff001ff00a = t1046;
    *(uint8_t*)0x7fff001ff009 = t1047;
    *(uint64_t*)0x7fff001ff008 = v9855;

    // 0x1420d32db: mov qword ptr [r13 + 0x158], r15
    *(uint8_t*)0x7fff001ff017 = t1048;
    *(uint8_t*)0x7fff001ff016 = t1049;
    *(uint8_t*)0x7fff001ff015 = t1050;
    *(uint8_t*)0x7fff001ff014 = t1051;
    *(uint8_t*)0x7fff001ff013 = t1052;
    *(uint8_t*)0x7fff001ff012 = t1053;
    *(uint8_t*)0x7fff001ff011 = t1054;
    *(uint64_t*)0x7fff001ff010 = v9888;

    // 0x1420d32e6: mov qword ptr [r13 + 0x198], rax
    *(uint8_t*)0x7fff001ff057 = t1055;
    *(uint8_t*)0x7fff001ff056 = t1056;
    *(uint8_t*)0x7fff001ff055 = t1057;
    *(uint8_t*)0x7fff001ff054 = t1058;
    *(uint8_t*)0x7fff001ff053 = t1059;
    *(uint8_t*)0x7fff001ff052 = t1060;
    *(uint8_t*)0x7fff001ff051 = t1061;
    *(uint64_t*)0x7fff001ff050 = v9907;

    // 0x1420d3308: mov qword ptr [r13 + 0x1a0], rdx
    *(uint8_t*)0x7fff001ff05f = t1062;
    *(uint8_t*)0x7fff001ff05e = t1063;
    *(uint8_t*)0x7fff001ff05d = t1064;
    *(uint8_t*)0x7fff001ff05c = t1065;
    *(uint8_t*)0x7fff001ff05b = t1066;
    *(uint8_t*)0x7fff001ff05a = t1067;
    *(uint8_t*)0x7fff001ff059 = t1068;
    *(uint64_t*)0x7fff001ff058 = v9931;

    // 0x1420d333b: mov qword ptr [r13 + 0x1a8], rdx
    *(uint8_t*)0x7fff001ff067 = t1069;
    *(uint8_t*)0x7fff001ff066 = t1070;
    *(uint8_t*)0x7fff001ff065 = t1071;
    *(uint8_t*)0x7fff001ff064 = t1072;
    *(uint8_t*)0x7fff001ff063 = t1073;
    *(uint8_t*)0x7fff001ff062 = t1074;
    *(uint8_t*)0x7fff001ff061 = t1075;
    *(uint64_t*)0x7fff001ff060 = v9986;

    // 0x1403a72f6: call 0x14038d18e
    *(uint8_t*)0x7fff001feeb7 = 0x0;
    *(uint8_t*)0x7fff001feeb6 = 0x0;
    *(uint8_t*)0x7fff001feeb5 = 0x0;
    *(uint8_t*)0x7fff001feeb4 = 0x1;
    *(uint8_t*)0x7fff001feeb3 = 0x40;
    *(uint8_t*)0x7fff001feeb2 = 0x3a;
    *(uint8_t*)0x7fff001feeb1 = 0x72;
    *(uint64_t*)0x7fff001feeb0 = 0x1403a72fb;
```
